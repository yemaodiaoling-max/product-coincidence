"""Search both editions, or build a standalone HTML search index."""
import argparse
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
REMOTE = "https://github.com/yemaodiaoling-max/product-coincidence/blob/"
TOPICS = [
    ("Components", "分支", "component"),
    ("Partners", "搭档", "partner"),
    ("Corank", "余秩", "corank"),
    ("Quadrics", "二次映射", "quadratic map"),
    ("Cancellation", "抵消", "cancellation"),
    ("Completion", "补全", "completion"),
    ("Singularities", "奇点", "singularit"),
]


def version(root):
    text = (root / "CITATION.cff").read_text(encoding="utf-8-sig")
    match = re.search(r"""^version:\s*["']?(\d+\.\d+\.\d+)["']?\s*$""", text, re.M)
    if not match:
        raise ValueError("CITATION.cff needs a top-level release version")
    return "v" + match[1]


def paragraphs(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    title, section, start, parts, fence = path.stem, "", 0, [], ""
    for number, raw in enumerate(lines + [""], 1):
        line = raw.strip()
        if fence:
            if line.startswith(fence):
                fence = ""
            continue
        heading = re.match(r"^(#{1,6})\s+(.+)", line)
        if line.startswith(("\x60\x60\x60", "~~~")):
            fence = line[:3]
            line = ""
        if not line or heading or line.startswith(("- ", "* ", "| ")):
            if parts:
                yield start, title, section, " ".join(parts)
                parts = []
        if heading:
            if heading[1] == "#":
                title, section = heading[2], ""
            else:
                section = heading[2]
            yield number, title, section, ""
        elif line and not re.fullmatch(r"[-| :]+", line):
            if not parts:
                start = number
            # Retain link labels, never use document URLs as navigation targets.
            line = re.sub(r"\[([^]\n]+)\]\([^)]+\)", r"\1", line)
            parts.append(re.sub(r"\s+", " ", line.replace("**", "")).strip())


def catalog(root):
    files, headings, rows = [], [], []
    for language, directory, digest in [
        ("en", "docs", "digest.md"), ("zh", "docs-zh", "digest.zh.md")
    ]:
        paths = sorted((root / directory).rglob("*.md"))
        guide = root / "paper" / "guide" / digest
        if guide.is_file():
            paths.append(guide)
        for path in paths:
            rel = path.relative_to(root).as_posix()
            file_id = len(files)
            files.append([language, rel, quote(rel, safe="/")])
            previous = None
            for line, title, section, body in paragraphs(path):
                current = [file_id, title, section]
                if previous != current:
                    headings.append(current)
                    previous = current
                rows.append([len(headings)-1, line, body])
    if not rows:
        raise ValueError("No chapters found")
    return dict(files=files, headings=headings, rows=rows, version=version(root),
                topics=TOPICS, remote=REMOTE)


def normalize(text):
    return re.sub(r"\s+", "", text.lower().replace(r"\circ", "∘").replace("◦", "∘"))


def snippet(text, terms, size=180):
    folded = text.lower()
    start = min((folded.find(t) for t in terms if t in folded), default=0)
    start = max(0, start - size // 4)
    return ("…" if start else "") + text[start:start+size] + (
        "…" if len(text) > start+size else "")


def search(data, query, limit, lang):
    terms = [normalize(t) for t in query.split()]
    hits = []
    for idx, line, body in data["rows"]:
        file_id, title, section = data["headings"][idx]
        language, path, _ = data["files"][file_id]
        if lang != "all" and language != lang:
            continue
        head = title + (" / " + section if section else "")
        h, b = normalize(head), normalize(body)
        if not all(t in h or t in b for t in terms):
            continue
        score = sum(3*(t in h) + 2*(t in b) for t in terms) + int(not body)
        hits.append((-score, path, line, head, snippet(body, terms)))
    visited = set()
    for _, path, line, head, body in sorted(hits):
        if (path, head) in visited:
            continue
        visited.add((path, head))
        print(f"{path}:{line}  {head}")
        if body:
            print("  " + body)
        if len(visited) >= limit:
            break
    if not hits:
        print("No matching sections / 没有匹配的章节")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?")
    parser.add_argument("--html", type=Path, help="write a standalone HTML index")
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--lang", choices=["all", "en", "zh"], default="all")
    args = parser.parse_args()
    if bool(args.html) == bool(args.query and args.query.strip()) or args.limit < 1:
        parser.error("supply a nonempty query or --html PATH, and a positive limit")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    data = catalog(ROOT)
    if args.html:
        if args.html.suffix.lower() != ".html":
            parser.error("output must have the .html extension")
        packed = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        args.html.write_text(PAGE.replace("@@DATA@@", packed.replace("<", r"\u003c")),
                             encoding="utf-8")
        print(f"{len(data['files'])} chapters / {len(data['rows'])} entries")
    else:
        search(data, args.query, args.limit, args.lang)


PAGE = r"""<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'">
<title>Ordinary–Hadamard product coincidence · 双积重合研究索引</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:920px;padding:40px 24px;color:#172841;background:#fbfaf6;font:16px/1.6 system-ui,sans-serif}
h1{font:600 clamp(26px,5vw,44px)/1.12 Georgia,serif;letter-spacing:-.025em;margin:12px 0}
header{border-top:4px solid #194a48;padding-top:16px}
small,#status{font:13px/1.6 ui-monospace,monospace;color:#485965}
p{margin:.4em 0}footer{margin-top:24px;color:#485965;font-size:14px}
#bar,nav{display:flex;gap:8px;margin:16px 0}nav{flex-wrap:wrap;margin-top:6px}
input,select,button{font:inherit;background:white;color:#194a48;border:1px solid #aabfbc;border-radius:5px;padding:10px}
input{min-width:0;flex:1}button{cursor:pointer;padding:5px 10px;font-size:14px}
button:hover,button[aria-pressed=true]{background:#194a48;color:white}
a{color:#164e54;text-decoration:none;font-weight:650}a:hover{text-decoration:underline}
:focus-visible{outline:3px solid #af642d;outline-offset:2px}
article{border-top:1px solid #cad4d1;padding:16px 0;overflow-wrap:anywhere}
article p{white-space:pre-wrap}#status{margin-bottom:10px}
@media(max-width:560px){body{padding:20px 14px}#bar{flex-direction:column}input,select{width:100%}}
</style>
<header><small id="edition"></small><h1>Ordinary–Hadamard product coincidence</h1>
<p>Search the proofs · 双积重合方程研究索引</p></header>
<div id="bar"><input id="q" type="search" aria-label="Search / 检索" placeholder="e.g. AB=A∘B, corank, 余秩" autocomplete="off">
<select id="lang" aria-label="Language / 语言"><option value="all">English + 中文</option><option value="en">English</option><option value="zh">中文</option></select></div>
<nav id="topics" aria-label="Topics / 主题"></nav>
<small>Choose a topic to search both languages. Search works offline. Links open the tagged source on GitHub.<br>选主题可同时检索英中两版。检索可离线使用，点击标题可联网查看对应版本的源码。</small>
<div id="status" role="status"></div><main id="results"></main>
<button id="more">Show more · 加载更多</button>
<footer>yemaodiaoling-max · Research text CC BY 4.0 · AI-assisted working paper / AI 辅助研究稿</footer>
<script type="application/json" id="db">@@DATA@@</script>
<script>
"use strict";
const by=id=>document.getElementById(id);
const {files,headings,rows,topics,version,remote}=JSON.parse(by("db").textContent);
by("edition").textContent=version+"  ·  "+files.length+" chapters / 篇";
const norm=s=>s.toLowerCase().replace(/\\circ|◦/g,"∘").replace(/\s+/g,"");
const names=headings.map(([i,t,s])=>t+(s?" / "+s:""));
const labels=names.map(norm),texts=rows.map(row=>norm(row[2]));
const input=by("q"),lang=by("lang"),target=by("results");
let topic=-1,shown=24;
function element(tag,str){const e=document.createElement(tag);e.textContent=str;return e}
topics.forEach(([en,zh],i)=>{
 const btn=element("button",en+" · "+zh);
 btn.onclick=()=>{topic=topic===i?-1:i;input.value="";refresh()};
 by("topics").append(btn)
});
function refresh(){shown=24;render()}
function render(){
 Array.from(by("topics").children).forEach((b,i)=>b.setAttribute("aria-pressed",String(i===topic)));
 const terms=input.value.trim().split(/\s+/).filter(Boolean).map(norm);
 const matches=[];
 rows.forEach(([h,line,body],i)=>{
   const [file,title,section]=headings[h], [language,path]=files[file];
   if(lang.value!=="all"&&lang.value!==language)return;
   const words=topic<0?terms:[norm(topics[topic][language==="zh"?1:2])];
   if(!words.length&&(body||section))return;
   let score=body?0:1;
   for(const w of words){
     const a=labels[h].includes(w), b=texts[i].includes(w);
     if(!a&&!b)return;
     score+=3*a+2*b;
   }
   if(!words.length&&path.includes("/dual/"))score+=path.endsWith("index.md")?3:2;
   matches.push({h,file,line,body,score,words});
 });
 matches.sort((a,b)=>b.score-a.score);
 const seen=new Set(),out=document.createDocumentFragment();
 for(const {h,file,line,body,words} of matches){
   if(seen.has(h))continue;
   seen.add(h);
   if(seen.size>shown)continue;
   const [language,path,url]=files[file],entry=element("article",""),a=element("a",names[h]);
   a.href=remote+version+"/"+url+"#L"+line;a.target="_blank";a.rel="noopener noreferrer";
   entry.append(element("small",language.toUpperCase()+"  ·  "+path+"  L"+line),element("br",""),a);
   if(body){
     const indices=words.map(w=>body.toLowerCase().indexOf(w)).filter(j=>j>=0);
     const start=indices.length?Math.max(0,Math.min(...indices)-72):0;
     entry.append(element("p",(start?"…":"")+body.slice(start,start+300)+(body.length>start+300?"…":"")));
   }
   out.append(entry);
 }
 target.replaceChildren(out);
 by("status").textContent=seen.size?seen.size+" sections · "+Math.min(seen.size,shown)+" shown / 已显示":"No results · 没有匹配结果";
 by("more").hidden=seen.size<=shown;
}
input.oninput=()=>{topic=-1;refresh()};lang.onchange=refresh;
by("more").onclick=()=>{shown+=24;render()};refresh();
</script></html>"""


if __name__ == "__main__":
    main()
