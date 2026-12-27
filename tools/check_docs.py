"""Check local destinations, chapter reachability, portable paths and math delimiters."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re

from check_bilingual import check_parallel_text

ROOT = Path(__file__).resolve().parents[1]
links = re.compile(r'\]\(([^)\s]+)\)|\b(?:src|href)="([^"]+)"')
files = set()
for folder in ["docs", "docs-zh", "demos", "data", "paper"]:
    files.update(f for f in (ROOT / folder).rglob("*") if f.suffix in {".md", ".html"})
files.update(ROOT.glob("*.md"))
seen = set()
stack = [ROOT / "README.md"]
errors = []
while stack:
    doc = stack.pop()
    if doc in seen:
        continue
    seen.add(doc)
    text = doc.read_text(encoding="utf-8")
    if doc.suffix == ".md" and (text.count("$$") % 2 or text.count("$") % 2):
        errors.append(f"math delimiters: {doc.name}")
    if re.search(r'file:[/]{3}|(?:[A-Za-z]:[\\/])(?:Users|app)[\\/]', text, re.I):
        errors.append(f"machine-specific path: {doc.name}")
    for ref in links.finditer(text):
        loc = ref[1] or ref[2]
        url = urlsplit(loc)
        if url.scheme or url.netloc or not url.path:
            continue
        path = (doc.parent / unquote(url.path)).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            errors.append(f"{doc.name} -> {loc}")
            continue
        if path in files:
            stack.append(path)
for item in sorted(files-seen):
    errors.append(f"unreachable: {item.relative_to(ROOT)}")
if errors:
    raise SystemExit("\n".join(errors))
check_parallel_text(ROOT)
print(f"PASS {len(files)} linked Markdown and HTML documents")
