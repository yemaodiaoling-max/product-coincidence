"""Check citation, release links and the partitioned license notices."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import urllib.request
import urllib.error
import time

import yaml

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/yemaodiaoling-max/product-coincidence"
SCHEMA = "https://raw.githubusercontent.com/citation-file-format/citation-file-format/1.2.0/schema.json"
EXPECTED = "0b8d22140da702d766df318dcff3a91af2f39521298dcf36d76315fd99cc169b"


def read(file):
    return (ROOT / file).read_text(encoding="utf-8")


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def validate_schema(data, name):
    import jsonschema

    if name == "official":
        for delay in (1, 3, 0):
            try:
                with urllib.request.urlopen(SCHEMA, timeout=30) as response:
                    source = response.read()
                break
            except (urllib.error.URLError, TimeoutError) as exc:
                if not delay or getattr(exc, "code", None) not in (None, 429, 500, 502, 503, 504):
                    raise
                time.sleep(delay)
    else:
        source = Path(name).read_bytes()
    require(hashlib.sha256(source).hexdigest() == EXPECTED, "Unexpected CFF schema digest")
    jsonschema.validate(data, json.loads(source), format_checker=jsonschema.FormatChecker())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", help="compare the intended tag with the citation")
    parser.add_argument("--schema", help="local CFF 1.2.0 schema path, or official to fetch it")
    args = parser.parse_args()
    cff = yaml.safe_load(read("CITATION.cff"))
    if args.schema:
        validate_schema(cff, args.schema)
    preferred = cff["preferred-citation"]
    version = cff["version"]
    date = cff["date-released"]
    year = dt.date.fromisoformat(date).year
    tag = "v" + version
    require(re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", version), "Bad version")
    require(not args.tag or args.tag == tag, "Tag and citation disagree")
    require(cff["repository-code"] == REPO, "Repository URL mismatch")
    require(cff["license-url"] == f"{REPO}/blob/{tag}/LICENSE", "License link mismatch")
    require(cff["url"] == f"{REPO}/tree/{tag}", "Expected a versioned URL")
    for field in ["title", "authors", "version", "url", "date-released"]:
        require(cff[field] == preferred[field], f"preferred-citation mismatch: {field}")
    require(preferred["year"] == year and tag in preferred["notes"], "Check preferred citation")
    changes = re.findall(r"^## (v\S+) · (\d{4}-\d\d-\d\d)$", read("CHANGELOG.md"), re.M)
    require(changes and changes[0] == (tag, date), "Check latest CHANGELOG entry")
    ordering = [tuple(map(int, t[1:].split("."))) for t, _ in changes]
    require(ordering == sorted(set(ordering), reverse=True), "Version order or duplicate")
    bib = read("CITATION.bib")
    require(bib.startswith("@unpublished{productCoincidence_v" + version.replace(".", "_") + ","),
            "Check BibTeX key and type")
    author = " and ".join("{" + a["name"] + "}" if "name" in a else
                          a["family-names"] + ", " + a.get("given-names", "") for a in cff["authors"])
    for field, value in dict(author=author, title="{"+cff["title"]+"}", year=year,
                             version=version, date=date, note=preferred["notes"], url=cff["url"]).items():
        require(f"{field} = {{{value}}}" in bib, f"Check BibTeX {field}")
    doi = cff.get("doi")
    require(doi == preferred.get("doi"), "Preferred citation DOI mismatch")
    bib_dois = re.findall(r"^\s*doi\s*=\s*\{([^}]+)\}", bib, re.M | re.I)
    require(bib_dois == ([doi] if doi else []), "BibTeX DOI mismatch")
    if doi:
        require(re.fullmatch(r"10\.5281/zenodo\.\d+", doi), "Expected a Zenodo DOI")
        require(doi != "10.5281/zenodo.25673501", "Use a version DOI for the working paper")
    entries = re.split(r"^## v\S+ · \d{4}-\d\d-\d\d$", read("CHANGELOG.md"), flags=re.M)
    if doi:
        require(f"https://doi.org/{doi})" in entries[1], "Check release DOI in change log")
        require(all(doi not in entry for entry in entries[2:]), "Reused an older release DOI")
    for page in ("README.md", "README.en.md", "README.zh-CN.md", "CITING.md"):
        text = read(page)
        require(f"{REPO}/releases/tag/{tag}" in text or cff["url"] in text, f"Stale version: {page}")
        links = set(re.findall(r"\(https://doi\.org/(10\.5281/zenodo\.\d+)\)", text))
        links.discard("10.5281/zenodo.25673501")
        require(links == ({doi} if doi else set()), f"Check version DOI: {page}")
        if page == "CITING.md":
            require(date in text and cff["title"] in text, "Stale example")
            versions = re.findall(re.escape(REPO) + r"/(?:blob|tree)/(v[\d.]+)", text)
            require(set(versions) == {tag}, "Mixed versions in citation examples")
    for name in ("CC-BY-4.0", "MIT", "CC0-1.0"):
        file = "LICENSES/" + name + ".txt"
        require(file in read("LICENSE") and len(read(file)) > 1000, f"Check {file}")
    print(f"PASS {tag} ({date}), CFF, BibTeX, release links, license map")


if __name__ == "__main__":
    main()
