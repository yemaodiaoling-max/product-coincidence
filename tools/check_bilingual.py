"""Check paired pages, formulas and links in the English and Chinese editions."""
from collections import Counter
from pathlib import Path
import re

# Only the text inside a formula can be translated. Keep this list explicit.
LABELS = {
    '行': 'row',
    '其余为': 'all other entries are',
    '对一切': 'for all',
    '所有': 'all',
    '为对角阵': 'is diagonal',
    '对角': 'diagonal',
    '对角阵': 'diagonal matrix',
    '只检验至多两列非零的': 'the test holds for every',
    '即全部通过': 'with at most two nonzero columns',
    '若': 'if',
    '乘法封闭': 'closure under multiplication',
    '各非零': 'each nonzero',
    '均为一维，且这些直线的和为直和。': 'is a line, and these lines form a direct sum.',
    '有单位': 'unital',
    '每个': 'each',
    '对每个': 'for each',
    '或': 'or',
    '可逆': 'invertible',
    '对所有顶点集': 'for every vertex set',
    '一般一对一': 'is generically one-to-one',
    '为奇数': 'odd',
    '为偶数且': 'even and',
    '同一终点': 'same endpoint',
    '甲选': 'player A chooses',
    '且乙选': 'and player B chooses',
    '至少': 'at least',
    '隐藏': 'hidden',
    '对所有': 'for all',
    '且每条边': 'and for every edge',
    '实补全': 'real completions',
    '补法不唯一': 'the completion is not unique',
    '非对角全非零且双边补法不唯一': 'all off-diagonal entries nonzero, two-sided completion nonunique',
    '普通': 'ordinary',
    '一般': 'gen',
    '重合': 'coinc',
    '整且': 'is integral and',
    '非常值': 'nonconstant',
    '是独立集': 'is independent',
    '互异': 'pairwise distinct',
    '个顶点': ' vertices',
    '条边': ' edges',
    '为偶数': 'even',
    '每行、每列恰有': 'binary arrays with exactly',
    '个一的': 'ones per row and column and size',
    '零一表': '',
    '满足这些超平面': 'lies on these hyperplanes',
    '当': 'when',
    '光滑': 'smooth',
    '是整个': 'is a singular point of the full variety',
    '的奇异点': '',
    '且接近': 'and close to',
    '局部解析分支数': 'number of local analytic branches',
    '维数': 'dimension',
    '通过': 'passing',
    '二分连通分量': 'bipartite component',
    '二分': 'bipartite',
    '双线性': 'bilinear',
    '的一个仿射函数': 'as arguments of an affine function',
    '从第一色指向第二色': 'from the first color to the second',
    '反向': 'in the reverse direction',
    '给出其切平面': 'defines its tangent plane',
    '与': 'independent of',
    '无关': '',
}
CJK = re.compile(r"[\u3400-\u9fff，。]+")
MATH = re.compile(r"\$\$.*?\$\$|\$[^\n$]+\$", re.S)
LINK = re.compile(r"\]\(([^)\s]+)\)")


def translate_labels(s):
    s = s.replace(r'\text{每行、每列恰有 }k\text{ 个一的 }n\times n\text{ 零一表}', r'\text{binary }n\times n\text{ matrices with }k\text{ ones per row and column}')
    s = s.replace(r"\text{所有 }p_j,n_j\ (j\in Z_0)\text{ 的一个仿射函数}",
                  r"\text{an affine function of all }p_j,n_j\ (j\in Z_0)")
    s = CJK.sub(lambda m: LABELS.get(m[0], m[0]), s)
    return s.replace(r"{\rm bipartite component}", r"\text{bipartite component}").replace(r"\text{}", "")


def check_parallel_text(root):
    en, zh = root / "docs", root / "docs-zh"
    def pages(folder):
        return {f.relative_to(folder) for f in folder.rglob("*.md")}

    def normalized_links(text):
        return Counter(u.replace("README.zh-CN.md", "README.md") for u in LINK.findall(text)
                       if not re.match(r"(?:\.\./)+docs(?:-zh)?/", u))

    if not (pages(en) and pages(en) == pages(zh)):
        raise SystemExit(f"Missing counterparts: {pages(en) ^ pages(zh)}")
    errors, inline, display = [], 0, 0
    for file in sorted(pages(en)):
        a, b = ((folder / file).read_text(encoding="utf-8") for folder in (en, zh))
        m, n = MATH.findall(a), list(map(translate_labels, MATH.findall(b)))
        if Counter(m) != Counter(n) or a.count("$") != sum(t.count("$") for t in m):
            for diff in (Counter(m) - Counter(n), Counter(n) - Counter(m)):
                errors.append(f"{file}: formulas {str(list(diff)[:2])[:165]}")
        inline += sum(not t.startswith("$$") for t in m)
        display += sum(t.startswith("$$") for t in m)
        if normalized_links(a) != normalized_links(b):
            errors.append(f"{file}: link destinations differ")
        if re.findall("^#+ ", a, re.M) != re.findall("^#+ ", b, re.M):
            errors.append(f"{file}: heading structure differs")
        for doc, folder in [(a, "docs-zh"), (b, "docs")]:
            target = "../" * len(file.parts) + folder + "/" + file.as_posix()
            if target not in LINK.findall(doc):
                errors.append(f"{file}: missing {target}")
        if re.search(r"[\u3400-\u9fff]", a.replace("[中文对照]", "")):
            errors.append(f"{file}: untranslated text in English edition")
        if [t for t in m if t.startswith("$$")] != [t for t in n if t.startswith("$$")]:
            errors.append(f"{file}: display formula order differs")
        # Within each paragraph, allow the order of inline formulas to vary.
        def formulas_by_paragraph(s):
            return [Counter(map(translate_labels, MATH.findall(p)))
                    for p in re.split(r"\n\s*\n", s) if MATH.search(p)]
        if formulas_by_paragraph(a) != formulas_by_paragraph(b):
            errors.append(f"{file}: formula moved between paragraphs")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"PASS {len(pages(en))} bilingual pairs, {display} display formulas, {inline} inline formulas")


if __name__ == "__main__":
    check_parallel_text(Path(__file__).resolve().parents[1])
