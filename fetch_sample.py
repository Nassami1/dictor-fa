#!/usr/bin/env python3
"""Download the whisper.cpp JFK sample (en speech) for CLI verification."""
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(HERE, "jfk.wav")
if os.path.isfile(DEST) and os.path.getsize(DEST) > 1000:
    print(f"already present: {DEST} ({os.path.getsize(DEST)} bytes)")
    raise SystemExit(0)
url = "https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav"
req = urllib.request.Request(url, headers={"User-Agent": "dictor-fa-ci"})
with urllib.request.urlopen(req, timeout=120) as r:
    data = r.read()
open(DEST, "wb").write(data)
print(f"downloaded {len(data)} bytes -> {DEST}")
