"""Check public research coverage and release downloads. No login required.

Run python tools/check_public_releases.py to compare this checkout with GitHub.
Use --inventory PATH to check an offline inventory containing tag and assets
records, including name, browser_download_url, size and digest for each asset.
"""
from argparse import ArgumentParser
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import unquote
import json
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
SITE = "https://github.com/hbanks87/praycg-open"
API = "https://api.github.com/repos/hbanks87/praycg-open"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def live(path):
    with urlopen(Request(API + path, headers={"User-Agent": "PRAYCG-public-catalog-check"}), timeout=60) as r:
        return json.load(r)


def releases():
    result = []
    page = 1
    while True:
        rows = live(f"/releases?per_page=100&page={page}")
        result.extend(dict(tag=r["tag_name"], assets=r["assets"]) for r in rows if not r["draft"])
        if len(rows) < 100:
            return result
        page += 1


def check(rows, latest):
    issues = []
    catalog = json.loads(read("research/publications/CATALOG.json"))
    edition = json.loads(read("docs/release-history/current-releases.json"))
    software = edition["workbench_tag"]
    if latest != edition.get("latest_tag", software):
        issues.append("Latest release differs from the release index")
    # Research editions can be Latest while installation and updates use the software tag.
    if not any(r["tag"] == software for r in rows):
        issues.append("Missing current Workbench release")
    downloads = {(r["tag"], f["name"]): f for r in rows for f in r["assets"]}
    tags = {r["tag"] for r in rows}
    recorded = set()
    for p in [*catalog["papers"], *catalog.get("theory_and_commentary", [])]:
        for f in [p["pdf"], *p.get("supplements", [])]:
            key = (p["tag"], f["name"])
            recorded.add(key)
            if key not in downloads or any(downloads[key].get(k) != f[k] for k in
                                            ("size", "digest", "browser_download_url")):
                issues.append("Paper or supplement changed " + str(key))
    if "reading_edition" in catalog:
        reading = catalog["reading_edition"]
        bundle = reading["bundle"]
        attached = downloads.get((reading["tag"], bundle["name"]), {})
        if any(attached.get(k) != bundle[k] for k in ("size", "digest", "browser_download_url")):
            issues.append("Missing or changed collection ZIP")
        for p in catalog["papers"]:
            original = p["original"]
            for document in [original["pdf"], *original["supplements"]]:
                asset = downloads.get((original["tag"], document["name"]), {})
                if any(asset.get(k) != document[k] for k in ("size", "digest", "browser_download_url")):
                    issues.append("Missing or changed original " + document["name"])
    for key, meta in downloads.items():
        if key[1].lower().endswith(".pdf") and key not in recorded:
            digest = catalog["earlier_pdfs"].get(key[0] + "/" + key[1], {})
            if not digest.get("reason") or digest.get("digest") != meta.get("digest"):
                issues.append("Review new or changed paper " + str(key))
    app = edition["workbench_zip"]
    for suffix in ("", ".sha256", ".update.json"):
        if (software, app + suffix) not in downloads:
            issues.append("Missing Workbench download " + suffix)
    if downloads.get((software, app), {}).get("digest") != "sha256:" + edition["workbench_sha256"]:
        issues.append("Workbench archive digest differs")
    tracked = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z", "--", "*.md"])
    count = 0
    for name in tracked.decode("utf8").split("\0"):
        if not name:
            continue
        for kind, ref in re.findall(re.escape(SITE) + r"/releases/(tag|download)/([^)\s<>\"#?]+)", read(name)):
            ref = unquote(ref).rstrip(".,;")
            count += 1
            if kind == "download" and tuple(ref.split("/", 1)) not in downloads:
                issues.append(name + " missing attachment " + ref)
            if kind == "tag" and ref not in tags:
                issues.append(name + " missing tag " + ref)
    print(f"Checked {len(rows)} releases, {len(downloads)} attachments and {count} release references")
    return issues


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inventory", type=Path)
    args = p.parse_args()
    if args.inventory:
        rows = json.loads(args.inventory.read_text(encoding="utf-8-sig"))
        latest = rows[0]["tag"]
    else:
        rows, latest = releases(), live("/releases/latest")["tag_name"]
    errors = check(rows, latest)
    for e in errors:
        print(e)
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
