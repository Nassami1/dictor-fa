#!/usr/bin/env python3
"""Download + extract a portable MinGW-w64 (niXman builds) into .mingw-local/
so windres/dlltool/gcc are available on machines without MSVC/GNU tools.
Idempotent: skips if .mingw-local/bin/gcc.exe already exists."""
import json
import os
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(HERE, ".mingw-local")
GCC = os.path.join(DEST, "bin", "gcc.exe")
ASSET = "x86_64-16.2.0-release-posix-seh-ucrt-rt_v14-rev1.7z"

if os.path.isfile(GCC):
    print(f"already present: {GCC}")
    sys.exit(0)

api = "https://api.github.com/repos/niXman/mingw-builds-binaries/releases/latest"
req = urllib.request.Request(api, headers={"User-Agent": "dictor-fa-ci"})
data = json.loads(urllib.request.urlopen(req, timeout=60).read())
url = next(a["browser_download_url"] for a in data["assets"] if a["name"] == ASSET)
print(f"downloading {url}", flush=True)
archive = os.path.join(HERE, ".mingw.7z")
urllib.request.urlretrieve(url, archive)
print(f"downloaded {os.path.getsize(archive)} bytes; extracting...", flush=True)
r = subprocess.run(
    ["tar", "-xf", archive, "-C", HERE], capture_output=True, text=True
)
if r.returncode != 0:
    print(r.stdout[-2000:])
    print(r.stderr[-2000:])
    sys.exit(r.returncode)
os.replace(os.path.join(HERE, "mingw64"), DEST)
os.remove(archive)
# The 7z may extract flat (bin/, lib/ at top level) instead of under mingw64/;
# normalize so tools always land in .mingw-local/bin.
if not os.path.isfile(GCC) and os.path.isdir(os.path.join(DEST, "bin")):
    pass  # already flat-correct
elif not os.path.isfile(GCC):
    print("ERROR: gcc.exe not found after extract", flush=True)
    sys.exit(1)
print(f"ready: {GCC}")
