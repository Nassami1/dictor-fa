#!/usr/bin/env python3
"""Download a short Persian speech sample from Wikimedia Commons
('Persian language sample voice by male') for CLI fa verification."""
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(HERE, "fa-sample.mp3")
if os.path.isfile(DEST) and os.path.getsize(DEST) > 1000:
    print(f"already present: {DEST} ({os.path.getsize(DEST)} bytes)")
    raise SystemExit(0)

title = "File:Persian language sample voice by male.mp3"
api = (
    "https://commons.wikimedia.org/w/api.php?action=query&titles="
    + urllib.request.quote(title)
    + "&prop=imageinfo&iiprop=url&format=json"
)
req = urllib.request.Request(api, headers={"User-Agent": "dictor-fa-ci/1.0"})
page = next(iter(json.loads(urllib.request.urlopen(req, timeout=60).read())["query"]["pages"].values()))
url = page["imageinfo"][0]["url"]
print(f"downloading {url}", flush=True)
req = urllib.request.Request(url, headers={"User-Agent": "dictor-fa-ci/1.0"})
data = urllib.request.urlopen(req, timeout=180).read()
open(DEST, "wb").write(data)
print(f"downloaded {len(data)} bytes -> {DEST}")
