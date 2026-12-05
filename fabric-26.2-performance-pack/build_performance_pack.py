#!/usr/bin/env python3
"""Builds "Fabric 26.2 Performance Pack.mrpack" (Minecraft 26.2, Fabric loader 0.20.1).

Needs Python 3.8+ and internet access. No other packages.
Run:  python build_performance_pack.py
Every file URL, hash and size is read live from the Modrinth API by version ID,
so nothing is typed by hand. Import the resulting .mrpack in Modrinth App,
Prism Launcher, or any launcher that supports .mrpack.
"""
import json
import urllib.parse
import urllib.request
import zipfile

PACK_NAME = "Fabric 26.2 Performance Pack"
PACK_VERSION = "1.0.0"
MC_VERSION = "26.2"
LOADER_VERSION = "0.20.1"
OUT = "Fabric 26.2 Performance Pack.mrpack"

# (label, Modrinth version ID, client env, server env)
MODS = [
    ("Fabric API 0.161.1",        "cSTVVyPF", "required",    "required"),
    ("Sodium 0.9.2",              "xJZxADzI", "required",    "unsupported"),
    ("Sodium Extra 0.9.5",        "GJjGKm2A", "required",    "unsupported"),
    ("Reese's Sodium Options 2.2.6", "py1X8ZGN", "required", "unsupported"),
    ("Lithium 0.25.3",            "f7vZ0VWU", "required",    "required"),
    ("Krypton 0.3.1",             "5WeL0Nkz", "required",    "required"),
    ("FerriteCore 9.0.0",         "d5ddUdiB", "required",    "required"),
    ("ScalableLux 0.2.1",         "FuGn0NlI", "required",    "required"),
    ("ImmediatelyFast 1.16.5",    "pMWERcSu", "required",    "unsupported"),
    ("Entity Culling 1.12.2",     "M8qoBSI5", "required",    "unsupported"),
    ("Dynamic FPS 3.11.9",        "pC2JjFw1", "required",    "unsupported"),
    ("BadOptimizations 3.0.1",    "J0NMnnFn", "required",    "unsupported"),
    ("Cloth Config 26.2.155",     "Nv3xnWXd", "required",    "optional"),
    ("MoreCulling 1.8.2",         "Qc7V2eKG", "required",    "unsupported"),
]

HEADERS = {"User-Agent": "fabric-26.2-performance-pack-builder/1.0"}


def get_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    ids = [m[1] for m in MODS]
    url = "https://api.modrinth.com/v2/versions?ids=" + urllib.parse.quote(json.dumps(ids))
    versions = {v["id"]: v for v in get_json(url)}

    files = []
    for label, vid, client, server in MODS:
        v = versions.get(vid)
        if v is None:
            raise SystemExit("Version %s (%s) not returned by Modrinth" % (vid, label))
        if "26.2" not in v["game_versions"] or "fabric" not in v["loaders"]:
            raise SystemExit("%s is not a Fabric 26.2 build" % label)
        f = next((x for x in v["files"] if x.get("primary")), v["files"][0])
        files.append({
            "path": "mods/" + f["filename"],
            "hashes": {"sha1": f["hashes"]["sha1"], "sha512": f["hashes"]["sha512"]},
            "env": {"client": client, "server": server},
            "downloads": [f["url"]],
            "fileSize": f["size"],
        })
        print("ok  %-30s %s" % (label, f["filename"]))

    index = {
        "formatVersion": 1,
        "game": "minecraft",
        "versionId": PACK_VERSION,
        "name": PACK_NAME,
        "summary": "Performance mods only, no cheats or hacked clients. Fabric 26.2.",
        "files": files,
        "dependencies": {"minecraft": MC_VERSION, "fabric-loader": LOADER_VERSION},
    }
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("modrinth.index.json", json.dumps(index, indent=2))
    print("\nWrote", OUT)


if __name__ == "__main__":
    main()
