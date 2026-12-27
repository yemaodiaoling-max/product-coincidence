"""Check the exact relation between cited sources and chapter links (offline)."""
from pathlib import Path
from collections import defaultdict
import re

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'\]\((https?://[^)\s]+)\)')
LOCAL = re.compile(r'\]\((?!https?:)([^)\s]+\.md)\)')


def key(url):
    # Two contributions in the same IMAGE issue have separate page anchors.
    if "ilasic.org/" in url:
        return url
    url = url.split("#")[0]
    return url.replace("arxiv.org/pdf/", "arxiv.org/abs/")


def locations(docs, book):
    result = defaultdict(set)
    for page in docs.rglob("*.md"):
        if page == book:
            continue
        urls = LINK.findall(page.read_text(encoding="utf-8"))
        for url in urls:
            result[key(url)].add(page.relative_to(docs).as_posix())
    return result


def check(docs):
    book = docs / 'bibliography.md'
    cites = locations(docs, book)
    errors, indexed = [], set()
    count = 0
    for n, row in enumerate(book.read_text(encoding="utf-8").splitlines(), 1):
        if not row.startswith("| "):
            continue
        if row.startswith(("| 资料 ", "| Source ")):
            continue
        count += 1
        fields = row.strip("|").split("|")
        if len(fields) != 2:
            errors.append(f"row {n}: expected two columns")
            continue
        urls = {key(url) for url in LINK.findall(fields[0])}
        dests = set(LOCAL.findall(fields[1]))
        if not dests or not urls or urls & indexed:
            errors.append(f"row {n}: missing link or duplicate source")
        indexed.update(urls)
        wanted = set().union(*(cites.get(u, set()) for u in urls))
        if wanted != dests:
            errors.append(f"row {n}: check backlinks {sorted(wanted ^ dests)}")
    for url in sorted(set(cites) - indexed):
        errors.append(f"source missing in bibliography: {url}")
    for url in sorted(indexed - set(cites)):
        errors.append(f"source not cited: {url}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"PASS {docs.name}: {count} bibliography entries, {len(indexed)} source links, "
          f"{sum(map(len, cites.values()))} source/chapter pairs")


if __name__ == "__main__":
    for directory in ("docs", "docs-zh"):
        check(ROOT / directory)
