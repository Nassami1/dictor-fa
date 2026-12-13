#!/usr/bin/env python3
"""Vendor locked crates.io deps for offline builds (cargo TLS is broken on
some machines; Python HTTPS works). Idempotent: skips crates already
vendored + verified against Cargo.lock checksums.

Usage: python fetch_and_vendor.py
Then point cargo at vendor-deps/ via a local source replacement, e.g.
in .cargo/config.toml:
    [source.crates-io]
    replace-with = "vendored-sources"
    [source.vendored-sources]
    directory = "vendor-deps"
and build with: cargo check --offline
"""
import hashlib
import os
import re
import sys
import tarfile
import urllib.request

REPO = os.path.dirname(os.path.abspath(__file__))
VENDOR = os.path.join(REPO, "vendor-deps")
os.makedirs(VENDOR, exist_ok=True)

text = open(os.path.join(REPO, "Cargo.lock"), encoding="utf-8").read()
blocks = text.split("[[package]]")
pkgs = []
for b in blocks[1:]:
    name = re.search(r'^name = "([^"]+)"', b, re.M).group(1)
    ver = re.search(r'^version = "([^"]+)"', b, re.M).group(1)
    src = re.search(r'^source = "([^"]+)"', b, re.M)
    cks = re.search(r'^checksum = "([^"]+)"', b, re.M)
    if src and "crates.io" in src.group(1):
        pkgs.append((name, ver, cks.group(1) if cks else None))

print(f"registry packages in lock: {len(pkgs)}", flush=True)


def vendored_ok(name, ver, sha):
    d = os.path.join(VENDOR, f"{name}-{ver}")
    f = os.path.join(d, ".cargo-checksum.json")
    if not os.path.isfile(f):
        return False
    try:
        return f'"{sha}"' in open(f, encoding="utf-8").read()
    except OSError:
        return False


def fetch(url, dest, expect_sha=None):
    tmp = dest + ".tmp"
    for attempt in (1, 2, 3):
        try:
            urllib.request.urlretrieve(url, tmp)
            break
        except Exception as e:
            print(f"  retry {attempt} {url}: {e}", flush=True)
            if attempt == 3:
                raise
    h = hashlib.sha256()
    with open(tmp, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    if expect_sha and h.hexdigest() != expect_sha:
        raise SystemExit(f"CHECKSUM MISMATCH {url}: got {h.hexdigest()} want {expect_sha}")
    os.replace(tmp, dest)
    return h.hexdigest()


done, skipped = 0, 0
for name, ver, sha in pkgs:
    if vendored_ok(name, ver, sha):
        skipped += 1
        continue
    url = f"https://static.crates.io/crates/{name}/{name}-{ver}.crate"
    dest = os.path.join(VENDOR, f"{name}-{ver}.crate")
    print(f"[{done + skipped + 1}/{len(pkgs)}] {name}-{ver}", flush=True)
    digest = fetch(url, dest, sha)
    target = os.path.join(VENDOR, f"{name}-{ver}")
    # unpack, stripping the top-level dir
    with tarfile.open(dest, "r:gz") as tf:
        members = tf.getmembers()
        for m in members:
            parts = m.name.split("/", 1)
            if len(parts) == 1:
                continue
            m.name = parts[1]
            tf.extract(m, target)
    with open(os.path.join(target, ".cargo-checksum.json"), "w", encoding="utf-8") as fh:
        fh.write(f'{{"files":{{}},"package":"{digest}"}}')
    os.remove(dest)
    done += 1

print(f"vendored: {done} new, {skipped} already ok", flush=True)
