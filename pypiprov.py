#!/usr/bin/env python3
"""How many popular PyPI packages publish provenance (PEP 740) for their latest release?

usage: pypiprov.py top-pypi-packages.min.json out.json [sample_size] [seed]
"""
import json, random, sys, time, urllib.request


def get(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": "pypiprov-sample", "Accept": accept})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def classify(latest_names, simple_files):
    """'all', 'some', 'none' or 'no-files': how many latest-release files carry a provenance URL."""
    prov = [bool(f.get("provenance")) for f in simple_files if f["filename"] in latest_names]
    if not prov:
        return "no-files"
    return "all" if all(prov) else "some" if any(prov) else "none"


def main():
    top_file, out = sys.argv[1:3]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 400
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 20261202
    with open(top_file) as fh:
        top = json.load(fh)
    names = [r["project"] for r in top["rows"]]
    picked = random.Random(seed).sample(range(len(names)), n)
    rows = []
    for i in picked:
        name = names[i]
        try:
            meta = get(f"https://pypi.org/pypi/{name}/json")
            simple = get(f"https://pypi.org/simple/{name}/", "application/vnd.pypi.simple.v1+json")
            latest = {u["filename"] for u in meta["urls"]}
            times = [u["upload_time_iso_8601"] for u in meta["urls"]]
            rows.append({"name": name, "rank": i + 1, "version": meta["info"]["version"],
                         "uploaded": max(times) if times else None,
                         "class": classify(latest, simple["files"])})
        except Exception as err:
            rows.append({"name": name, "rank": i + 1, "class": "error", "error": str(err)})
        time.sleep(0.3)
    with open(out, "w") as fh:
        json.dump({"list_updated": top.get("last_update"), "list_size": len(names), "seed": seed, "rows": rows}, fh)


if __name__ == "__main__":
    main()
