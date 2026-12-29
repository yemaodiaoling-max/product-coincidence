"""Reject cross-language links, broken files, conflicting metadata and staging URLs."""
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree as ET
import json
import re


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.strings = []
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag,dict(attrs)))

    def handle_data(self, text):
        self.strings.append(text)

    def get(self, tag):
        return [a for t,a in self.tags if t == tag]


def check_site(output, base, urls):
    sitemap = ET.parse(output / "sitemap.xml")
    assert {e.text for e in sitemap.findall(".//{*}loc")} == urls
    def path(u):
        assert u.startswith(base), u
        return output / u[len(base):].split("#")[0]

    documents = {}
    for url in urls:
        raw = (path(url) / "index.html").read_text("utf8")
        assert not re.search(r"noindex|localhost|127\.0\.0\.1|file:///|[A-Z]:\\", raw, re.I)
        html = Page(raw)
        documents[url] = html
        en = not url.startswith(base + "zh/")
        assert html.get("html")[0]["lang"] == ("en" if en else "zh-Hans")
        assert len(html.get("h1")) == 1 and len(html.get("title")) == 1
        if en:
            assert not re.search(r"[\u3400-\u9fff]",raw), f"Chinese in English edition {url}"
        else:
            assert any(re.search(r"[\u3400-\u9fff]",s) for s in html.strings)
        canonical = [e["href"] for e in html.get("link") if e.get("rel") == "canonical"]
        assert canonical == [url]
        alt = {e["hreflang"]: e["href"] for e in html.get("link") if e.get("rel") == "alternate"}
        assert alt["en"] == alt["x-default"] and alt["zh-Hans"] == base+"zh/"+alt["en"][len(base):]
        assert alt["en" if en else "zh-Hans"] == url and set(alt.values()) <= urls
        switch, = [e for e in html.get("a") if e.get("id") == "lang"]
        assert urljoin(url, switch["href"]) == alt["zh-Hans" if en else "en"]
        obj = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',raw,re.S)[1])
        assert obj["url"] == url
        meta = {e.get("name"): e.get("content") for e in html.get("meta")}
        assert meta["description"]
        if obj["@type"] == "ScholarlyArticle":
            assert len(obj["abstract"]) > 70
            assert [e["content"] for e in html.get("meta") if e.get("name") == "citation_author"] == [
                author["name"] for author in obj["author"]]
            assert meta["citation_title"] == obj["headline"]
            assert meta["citation_publication_date"] == obj["datePublished"].replace("-","/")
            assert len([e for e in html.get("meta") if e.get("name")=="citation_pdf_url"]) == 1
            pdf = meta["citation_pdf_url"]
            assert pdf.startswith(url) and pdf.endswith("-en.pdf" if en else "-zh.pdf")
            assert path(pdf).read_bytes().startswith(b"%PDF-") and path(pdf).stat().st_size < 5_000_000
            assert ("citation_doi" in meta) == ("identifier" in obj)
    for url,html in documents.items():
        for tag,e in html.tags:
            link = e.get("href") or e.get("src")
            if not link:
                continue
            addr = urljoin(url,link)
            if not addr.startswith(base):
                assert addr.startswith("https://"), addr
                continue
            parsed = urlsplit(addr)
            u = addr.split("#")[0]
            if u in urls:
                if tag == "a" and e.get("id") != "lang":
                    assert u.startswith(base+"zh/") == url.startswith(base+"zh/"), (url, u)
                if parsed.fragment and not re.fullmatch(r"d[3-6]-[0-9a-f]+",parsed.fragment):
                    assert any(a.get("id")==parsed.fragment for _,a in documents[u].tags), addr
            else:
                assert path(u).is_file(), (url,link)
    print(f"PASS {len(urls)} static pages, languages, metadata, PDFs, sitemap and links")
