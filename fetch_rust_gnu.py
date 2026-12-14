#!/usr/bin/env python3
"""Fetch stable-x86_64-pc-windows-gnu rustup components via Python HTTPS
(rustup's downloader fails DNS in some sandboxes) and unpack into
.rustup-local/toolchains/stable-x86_64-pc-windows-gnu/. Idempotent."""
import io
import os
import sys
import tarfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLCHAIN = os.path.join(
    HERE, ".rustup-local", "toolchains", "stable-x86_64-pc-windows-gnu"
)
RUSTC = os.path.join(TOOLCHAIN, "bin", "rustc.exe")
if os.path.isfile(RUSTC):
    print(f"already present: {RUSTC}")
    raise SystemExit(0)

DATE = "2026-11-27"
VER = "1.100.1"
BASE = f"https://static.rust-lang.org/dist/{DATE}"
COMPONENTS = [
    f"rustc-{VER}-x86_64-pc-windows-gnu",
    f"cargo-{VER}-x86_64-pc-windows-gnu",
    f"rust-std-{VER}-x86_64-pc-windows-gnu",
    f"rustfmt-{VER}-x86_64-pc-windows-gnu",
    f"clippy-{VER}-x86_64-pc-windows-gnu",
]


def fetch(url):
    for attempt in (1, 2, 3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "dictor-fa-ci"})
            return urllib.request.urlopen(req, timeout=600).read()
        except Exception as e:
            print(f"  retry {attempt} {url}: {e}", flush=True)
            if attempt == 3:
                raise


os.makedirs(TOOLCHAIN, exist_ok=True)
for stem in COMPONENTS:
    url = f"{BASE}/{stem}.tar.xz"
    print(f"[{stem}] downloading...", flush=True)
    data = fetch(url)
    print(f"  {len(data)} bytes; unpacking...", flush=True)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:xz") as tf:
        for m in tf.getmembers():
            parts = m.name.split("/")
            if len(parts) < 3 or parts[0] != stem:
                continue
            rel = "/".join(parts[2:])
            if not rel:
                continue
            m.name = rel
            tf.extract(m, TOOLCHAIN)

print(f"ready: {RUSTC}, exists={os.path.isfile(RUSTC)}")
if not os.path.isfile(RUSTC):
    sys.exit(1)
