"""Pin a published edition. Run after DOI registration, from the repository root."""
import argparse
import hashlib
import json
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def pin(folder):
    cff = yaml.safe_load((ROOT / "CITATION.cff").read_text("utf-8"))
    version = cff["version"]
    if not cff.get("doi") or cff["doi"] != cff["preferred-citation"].get("doi"):
        raise ValueError("Register and verify the edition DOI before pinning it.")
    sums = dict(line.split()[::-1] for line in (folder / "SHA256SUMS.txt").read_text().splitlines() if line)
    names = [f"product-coincidence-{version}-{lang}.pdf" for lang in ("en", "zh")]
    names.extend(["dual-en.pdf", "dual-zh.pdf"])
    for name in names:
        data = (folder / name).read_bytes()
        if not data.startswith(b"%PDF-") or hashlib.sha256(data).hexdigest() != sums[name]:
            raise ValueError(f"File mismatch: {name}")
        if name.startswith("dual-") and data != (ROOT / "paper" / "dual" / name).read_bytes():
            raise ValueError(f"Update the committed brief before pinning {name}")
    item = {key: cff[key] for key in ("title", "version", "date-released", "doi", "repository-code")}
    item["authors"] = [a.get("name") or (a["given-names"] + " " + a["family-names"]) for a in cff["authors"]]
    item["sha256"] = {name: sums[name] for name in names}
    (HERE / "edition.json").write_text(json.dumps(item, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Pinned v{version} ({item['doi']})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Local folder of the verified GitHub Release assets")
    pin(parser.parse_args().folder)
