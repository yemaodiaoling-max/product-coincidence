"""Build the two static editions and verify them before deployment."""
import argparse
import yaml
import hashlib
import json
import re
import shutil
import tempfile
import time
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from figure import draw
from verify import check_site

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PUBLIC = "https://yemaodiaoling-max.github.io/product-coincidence/"
SERIES = "10.5281/zenodo.25673501"
ED = json.loads((HERE / "edition.json").read_text("utf-8"))
REPO = ED["repository-code"]
assert REPO == "https://github.com/yemaodiaoling-max/product-coincidence"
assert re.fullmatch(r"\d+\.\d+\.\d+", ED["version"])
SOURCE = f"{REPO}/blob/v{ED['version']}/"
ENV = Environment(loader=FileSystemLoader(HERE / "templates"), autoescape=True,
                  undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)


def read_asset(name, local):
    if local:
        data = (local / name).read_bytes()
    else:
        url = f"{REPO}/releases/download/v{ED['version']}/{name}"
        for attempt in range(4):
            try:
                with urlopen(url, timeout=45) as response:
                    data = response.read()
                break
            except OSError:
                if attempt == 3:
                    raise
                time.sleep(2**attempt)
    if not data.startswith(b"%PDF-") or hashlib.sha256(data).hexdigest() != ED["sha256"][name]:
        raise ValueError(f"Wrong PDF for the pinned edition: {name}")
    return data


def catalog():
    c = yaml.safe_load((ROOT / "CITATION.cff").read_text("utf-8"))
    for field in ("doi", "version", "date-released"):
        assert c[field] == c["preferred-citation"][field], field
    assert re.fullmatch(r"10\.5281/zenodo\.\d+", c["doi"])
    questions = json.loads((HERE / "problems.json").read_text("utf-8"))
    assert len({q["id"] for q in questions}) == len(questions) > 0
    for q in questions:
        assert re.fullmatch(r"[a-z0-9-]+", q["id"])
        for lang in ("en", "zh"):
            assert all(q[lang][k].strip() for k in ("title","known","problem","step"))
    return c, questions


def papers():
    entries = json.loads((HERE / "papers.json").read_text("utf-8"))
    lock = json.loads((HERE / "archive.json").read_text("utf-8"))
    assert set(lock) == {e["article"] for e in entries if e.get("flat")}
    assert any(e["slug"] == "coordinates" for e in entries)
    for entry in entries:
        slug = entry["slug"]
        if not re.fullmatch(r"[a-z0-9-]+", slug):
            raise ValueError(f"Invalid slug: {slug}")
        key = entry["article"]
        assert re.fullmatch(r"[a-z0-9-]+", key)
        base = ROOT / "paper"
        flat = entry.get("flat", False)
        bib = (base / (key+".bib" if flat else key+"/CITATION.bib")).read_text("utf-8")
        fields = dict(re.findall(r"^\s*(\w+) = \{(.+)\},?$", bib, re.M))
        assert fields["title"] == entry["en"]["title"]
        if flat:
            rec = lock[key]
            assert all(rec[f] == fields[f] for f in ("doi", "date", "version")), key
            assert fields["url"] == "https://doi.org/" + fields["doi"]
            for suffix in ("md",) if key == "classification" else ("tex", "md"):
                assert fields["doi"] in (base / f"{key}.{suffix}").read_text("utf-8")
            expected = {f"{key}-{lang}.pdf" for lang in ("en","zh")}
            if key in {"powers", "classification", "strata", "embeddings"}:
                expected.add(f"{key}-source-{fields['version']}.zip")
            assert set(rec["sha256"]) == expected, key
            for name, digest in rec["sha256"].items():
                assert hashlib.sha256((base / name).read_bytes()).hexdigest() == digest, name
            if key in {"powers", "strata", "embeddings"}:
                from zipfile import ZipFile
                with ZipFile(base / f"{key}-source-{fields['version']}.zip") as archive:
                    for name in (f"{key}.bib", f"{key}.tex", f"check_{key}.py", *(["profile_atlas.py"] if key=="strata" else ["build_embeddings.py"] if key=="embeddings" else [])):
                        assert archive.read(name).decode().splitlines() == (base / name).read_text('utf8').splitlines(), name
            if key == "classification":
                from zipfile import ZipFile
                with ZipFile(base / f"{key}-source-{fields['version']}.zip") as archive:
                    assert archive.read("classification.bib").decode().splitlines() == (base / "classification.bib").read_text('utf8').splitlines()
                    assert fields["doi"] in archive.read("core/opening.tex").decode("utf8")
        entry.update(independent=True, date=fields["date"], version=fields["version"],
                     authors=[author.strip("{} ") for author in fields["author"].split(" and ")],
                     doi=fields["doi"], bib=bib)
    return entries


def check_reading_links(collection, entries):
    """Check repository entry points against the two independent citation sources."""
    article = next(p for p in entries if p["slug"] == "coordinates")
    record = article["doi"].split("zenodo.")[-1]
    for name in ("README.md", "README.en.md", "README.zh-CN.md", "CITING.md"):
        text = (ROOT / name).read_text("utf-8")
        expected = ["https://doi.org/" + collection["doi"],
                    "https://zenodo.org/records/" + record, "paper/coordinates.bib"]
        if name != "CITING.md":
            prefix = PUBLIC + ("zh/" if name == "README.zh-CN.md" else "")
            expected.extend([prefix + "coordinates/", prefix + "problems/"])
        for link in expected:
            if f"]({link})" not in text:
                raise ValueError(f"{name} needs the current link {link}")
        if article["doi"] not in text:
            raise ValueError(f"{name} needs the current preprint DOI in the link label")

        for pub in entries:
            if pub["slug"] not in {"classification", "powers", "strata", "embeddings"}:
                continue
            key = pub["article"]
            if f"](paper/{key}.md)" not in text:
                raise ValueError(f"{name} needs the stable guide for {key}")
            if name == "CITING.md":
                record = pub["doi"].split("zenodo.")[-1]
                assert f"](https://zenodo.org/records/{record})" in text and pub["doi"] in text, key
                assert f"](paper/{key}.bib)" in text, key
    assert len({p["doi"] for p in entries}) == len(entries)
    assert all(p["doi"] != collection["doi"] for p in entries)


def render(output, local):
    entries = papers()
    notes = json.loads((HERE / "notes.json").read_text("utf8"))
    slugs = [n["slug"] for n in notes]
    assert len(slugs) == len(set(slugs))
    for note in notes:
        assert (ROOT / "checks" / (note["check"] + ".py")).is_file()
        for folder in ("docs", "docs-zh"):
            assert (ROOT / folder / "notes" / (note["slug"] + ".md")).is_file()
    collection, questions = catalog()
    # Keep the geometric route together even when a new preprint is appended.
    route = ["classification", "strata", "coordinates", "embeddings"]
    entries.sort(key=lambda p: route.index(p["slug"]) if p["slug"] in route else len(route))
    check_reading_links(collection, entries)
    full = {name: read_asset(name, local) for name in ED["sha256"] if name.startswith("dual-")}
    google_path = HERE / "google-verification.txt"
    google = google_path.read_text("ascii").strip() if google_path.exists() else ""
    if google and not re.fullmatch(r"[\w-]{10,160}", google, re.ASCII):
        raise ValueError("Expected only the public Search Console HTML tag content")
    # Fingerprint the actual bytes so cached assets never mask a new layout or formula.
    assets = {}
    for name in ("logo.svg", "site.css", "count.js", "products.js", "notes.js", "lifting.js"):
        src = HERE / name
        digest = hashlib.sha256(src.read_bytes()).hexdigest()[:12]
        assets[name] = f"{src.stem}-{digest}{src.suffix}"
        shutil.copyfile(src, output / assets[name])
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    pages = ["", "matrix-vs-elementwise", "matrix-square", "components", "dual", "terminal", "lifting", "problems", *slugs, *(p["slug"] for p in entries)]
    urls = set()
    for lang, locale in [("en", "en"), ("zh", "zh-Hans")]:
        en = lang == "en"
        def t(english, chinese):
            return english if en else chinese
        docs = SOURCE + t("docs/", "docs-zh/")
        for p in entries:
            p["kind"] = t("Preprint", "预印本") if p["independent"] else t("Core paper", "核心论文")
        info = {
            "matrix-vs-elementwise": (
                t("Matrix multiplication vs element-wise multiplication | NumPy @ vs *",
                  "矩阵乘法和逐元素相乘有什么区别？用例子看懂 NumPy 的 @ 和 *"),
                t("Compare a row times a column with the Hadamard product. Edit two 2×2 matrices, see each result and find when A @ B equals A * B.",
                  "用两张 2×2 矩阵手算普通乘法和哈达玛积，修改数字比较结果。看懂 NumPy 数组的 @ 和 *、矩阵形状要求，以及两种乘法何时相等。")),
            "matrix-square": (
                t("Is A² the same as squaring every entry? Matrix vs element-wise square",
                  "矩阵的平方等于每个元素的平方吗？二阶矩阵例题与判别方法"),
                t("Compute a matrix square by hand and in NumPy. Find exactly when a 2×2 matrix satisfies A² = A ∘ A and see why the cube can still differ.",
                  "手算 A² 和逐元素平方，比较 NumPy 的 A @ A 与 A ** 2。推导二阶矩阵两种平方相等的条件，再看一个平方相同、立方不同的反例。")),
            "": (t("When does matrix multiplication equal the Hadamard product? | AB = A ∘ B", "普通矩阵乘法何时等于哈达玛积？ | 双积重合方程"),
                 t("When does matrix multiplication equal the Hadamard product? Read the component classification, quadratic coordinates and the real square and cube test for all Hadamard powers.",
                   "普通矩阵乘法与逐项乘法何时相等？阅读不可约分支分类、二次坐标与实矩阵普通幂和哈达玛幂的平方立方判据。")),
            "problems": (t("Open problems in ordinary–Hadamard product coincidence", "双积重合方程的开放问题"),
                         t("Research questions on rationality, matrix completion, root exchanges and orbit closures for AB = A ∘ B.",
                           "从双积重合方程的二次坐标出发，研究有理性、矩阵补全、换根群与轨道闭包。")),
            "components": (t("Counting irreducible components of AB = A ∘ B", "双积重合方程的不可约分支计数"),
                           t("Omit equations in orders three to six and see how the number of irreducible components changes.",
                             "选择三至六阶方阵中的位置，查看删去等式后的不可约分支数、解空间维数与三阶修正项。")),
            "dual": (t("The dual determinant of ordinary–Hadamard product coincidence", "双积重合方程的对偶行列式"),
                     t("Two full-support matrices of order 41 illustrate the difference between kernel dimension and determinant multiplicity.",
                       "两个四十一阶全非零矩阵揭示了核维数与行列式重数的关系。"))
        }
        info["lifting"] = (
            t("Lifting a line of matrix pairs to higher order", "把矩阵对的整条直线提升到高阶"),
            t("Keep the original matrices as corners. How many rows and columns make every point between two solutions of AB = A ∘ B an exact solution?",
              "保留原矩阵作为左上角块。加多少行列，才能让 AB = A ∘ B 的两个解之间的每一点也都成为精确解？"))
        for name in ("lifting", "border-ranks", "chord-chart", "scale-cover", "chord-graph"):
            if not (ROOT / t("docs", "docs-zh") / "notes" / (name + ".md")).is_file():
                raise FileNotFoundError(name)
        info["terminal"] = (
            t("Terminal singularities at invertible solutions", "可逆解处的终端奇点"),
            t("Even when both complex matrices are invertible and every entry is nonzero, one local branch of AB = A ∘ B can have a large tangent space. Explore how it grows with the block sizes.",
              "即使两张复矩阵都可逆、每一格都非零，AB = A ∘ B 的单个局部分支也能有很大的切空间。改变分块大小，观察它怎样增长。"))
        for note in notes:
            info[note["slug"]] = (note[lang]["title"], note[lang]["summary"])
        for slug in pages:
            path = (slug + "/") if slug else ""
            dest = t("", "zh/") + path
            page = output / dest
            page.mkdir(exist_ok=True, parents=True)
            url = PUBLIC + dest
            assert url not in urls
            urls.add(url)
            ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = url
            alt = {"en": PUBLIC + path, "zh-Hans": PUBLIC + "zh/" + path, "x-default": PUBLIC + path}
            root = "../" * dest.count("/") or "./"
            home = "../" if slug else "./"
            other = root + t("zh/", "") + path
            pub = next((p for p in entries if p["slug"] == slug), None)
            obj = pub[lang] if pub else None
            title, summary = (obj["title"], obj["teaser"]) if obj else info[slug]
            schema = {"@context": "https://schema.org", "@type": "ScholarlyArticle" if pub else "WebPage",
                      "name": title, "url": url, "inLanguage": locale, "description": summary}
            note = next((n for n in notes if n["slug"] == slug), None)
            args = dict(notes=notes, note=note, current=REPO + "/blob/main/" + t("docs/", "docs-zh/"))
            if pub:
                independent = pub["independent"]
                fname = f"{slug}-{lang}.pdf"
                if independent:
                    key = pub["article"]
                    data = (ROOT / "paper" / ("" if pub.get("flat") else key) / f"{key}-{lang}.pdf").read_bytes()
                    materials = (REPO + "/blob/main/paper/embeddings.md" if key == "embeddings"
                                 else docs + pub["guide"])
                else:
                    data = full[f"product-coincidence-{ED['version']}-{lang}.pdf"]
                    materials = docs + "core/deletions.md"
                (page / fname).write_bytes(data)
                (page / "citation.bib").write_text(pub["bib"], encoding="utf-8")
                args.update(pub, materials=materials, pdf=fname)
                schema.update(headline=title, abstract=obj["abstract"], datePublished=pub["date"],
                              author=[{"@type":"Person","name":name} for name in pub["authors"]],
                              encoding={"@type":"MediaObject","encodingFormat":"application/pdf","contentUrl":url+fname})
                uri = "https://doi.org/" + pub["doi"]
                if independent:
                    schema["identifier"] = uri
                    schema["version"] = pub["version"]
                else:
                    schema["isPartOf"] = {"@type":"CreativeWork", "url":uri, "name":t(ED["title"],"小代数 · 双积重合方程")}
            if slug == "dual":
                name = f"dual-{lang}.pdf"
                (page / name).write_bytes(full[name])
            args.update(collection=collection, questions=questions, title=title, summary=summary, schema=schema, edition=ED, lang=lang, locale=locale, assets=assets,
                        t=t, en=en, root=root, slug=slug, home=home, url=url, other=other, alternates=alt,
                        source=SOURCE, docs=docs, repo=REPO, series=SERIES, papers=entries, item=obj,
                        google=google if not dest else "", figure=draw(t("The saddle z = xy with two straight lines through one point", "马鞍面上的两条直线交于一点")) if not slug else "")
            name = "paper" if pub else "note" if note else (slug or "home")
            html = ENV.get_template(name+".html").render(**args)
            (page / "index.html").write_text(html, encoding="utf-8")
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(output / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    # Keep a plain-text fallback for crawlers that cannot process the XML feed.
    text_map = output / "sitemap.txt"
    text_map.write_text("".join(u + "\n" for u in sorted(urls)), encoding="utf-8")
    assert text_map.read_text("utf-8").splitlines() == sorted(urls)
    check_site(output, PUBLIC, urls)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-dir", type=Path, help="Use a local GitHub Release asset folder")
    opts = parser.parse_args()
    if not __debug__:
        raise SystemExit("Checks require assertions")
    dest = ROOT / "build/pages"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.is_symlink() or dest.resolve() != ROOT / "build/pages":
        raise SystemExit("Unexpected build destination")
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        render(Path(tmp), opts.pdf_dir)
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(tmp, dest)
