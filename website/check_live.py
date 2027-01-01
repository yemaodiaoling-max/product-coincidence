"""Compare a verified build to the public site after a Pages deployment."""
from concurrent.futures import ThreadPoolExecutor
from time import sleep
from urllib.request import Request, urlopen

from build import PUBLIC, ROOT

BUILD = ROOT / "build/pages"


def compare(file):
    relative = file.relative_to(BUILD).as_posix()
    url = PUBLIC + relative.removesuffix("index.html")
    want = file.read_bytes()
    for i in range(3):
        try:
            with urlopen(Request(url, headers={"Cache-Control": "no-cache"}), timeout=25) as response:
                if response.status != 200 or response.url != url:
                    raise ValueError(f"Unexpected response at {url}")
                flags = " ".join(response.headers.get_all("X-Robots-Tag", [])).lower()
                if any(flag in flags for flag in ("noindex", "nofollow", "none")):
                    raise ValueError(f"Robots restriction at {url}")
                mime = {".pdf": "application/pdf", ".html": "text/html"}.get(file.suffix)
                if mime and response.headers.get_content_type() != mime:
                    raise ValueError(f"Unexpected content type at {url}")
                got = response.read()
                if file.suffix in (".css", ".js", ".svg", ".bib", ".xml", ".html", ".txt"):
                    got = got.replace(b"\r\n", b"\n")
                    want = want.replace(b"\r\n", b"\n")
                if got != want:
                    raise ValueError(f"Different content at {url}")
                return relative
        except (OSError, ValueError):
            if i == 2:
                raise
            sleep(3 * (i + 1))


if __name__ == "__main__":
    if not (BUILD / "sitemap.xml").exists():
        raise SystemExit("Build the site first with python -B website/build.py")
    files = sorted(p for p in BUILD.rglob("*") if p.is_file())
    with ThreadPoolExecutor(max_workers=4) as pool:
        for path in pool.map(compare, files):
            print("OK", path)
    print(f"PASS {len(files)} public files at {PUBLIC}")
