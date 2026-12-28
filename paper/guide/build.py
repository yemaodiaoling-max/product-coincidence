"""Build from digest.md and digest.zh.md. Requires XeLaTeX, reportlab and pypdf."""
from pathlib import Path
from tempfile import TemporaryDirectory
import re, subprocess
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
base=Path(__file__).resolve().parent
preamble=r"""
\documentclass[11pt]{article}
\usepackage[paperwidth=190mm,paperheight=261mm,left=18mm,right=18mm,top=21mm,bottom=19mm]{geometry}
\usepackage{amsmath,amssymb,newpxmath}
\usepackage[no-math]{fontspec}
\usepackage{xeCJK,xcolor}
\setmainfont{texgyrepagella-regular.otf}[BoldFont=texgyrepagella-bold.otf,ItalicFont=texgyrepagella-italic.otf,Ligatures=TeX]
\setsansfont{texgyreheros-regular.otf}[BoldFont=texgyreheros-bold.otf]
\setCJKmainfont{FandolSong-Regular.otf}[BoldFont=FandolHei-Bold.otf]
\setCJKsansfont{FandolHei-Regular.otf}[BoldFont=FandolHei-Bold.otf]
\definecolor{ink}{HTML}{182F42}
\definecolor{teal}{HTML}{006D68}
\definecolor{note}{HTML}{516777}
\pagestyle{empty}
\setlength{\parindent}{0pt}\setlength{\parskip}{6pt}
\setlength{\emergencystretch}{2em}
\newcommand{\tagword}[1]{{\sffamily\bfseries\color{teal}#1}}
\begin{document}\color{ink}\raggedbottom
"""
titles=[]
pages=[]
refs=['Partners   /   Column kernels and powers','Geometry   /   Classification and deletion','Sections   /   Research outline','Completion   /   Two counts and a projection outline','Real feasibility   /   Research outline','Elimination   /   Research outline']
for lang in ['digest.md','digest.zh.md']:
    zh='.zh.' in lang
    sections=(base/lang).read_text(encoding='utf8').split('\n## ')[1:]
    assert len(sections)==6
    for j,sec in enumerate(sections):
        title,txt=sec.split('\n',1)
        titles.append(title)
        text=re.sub(r'\n\[[^\n]+\]\(sources\.md#.*?\)', '',txt).strip()
        text=re.sub(r'\*\*(.*?)\*\*',r'\\tagword{\1}',text)
        text=re.sub(r'\$\$\n([\s\S]*?)\n\$\$',lambda m:r'{\color{ink}\['+m[1]+r'\]}',text)
        text=text.replace('\n\n{\\color','\n{\\color').replace('\\]}\n\n','\\]}\n')
        text=text.replace(r'\mathbf1_',r'\mathbf{1}_')
        fs,leading=(12.7,20.8) if zh else (12,17.35)
        pages.append(r'{\fontsize{21}{26}\selectfont\sffamily\bfseries '+title+r'\par}\vspace{4pt}'+'\n'+
                   rf'\fontsize{{{fs}}}{{{leading}}}\selectfont\abovedisplayskip=8pt\belowdisplayskip=10pt\abovedisplayshortskip=7pt\belowdisplayshortskip=9pt'+'\n'+text+'\n')
with TemporaryDirectory(dir=base) as dr:
    p=Path(dr)
    (p/'body.tex').write_text(preamble+'\n\\clearpage\n'.join(pages)+r'\end{document}',encoding='utf8')
    result=subprocess.run(['xelatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','body.tex'],cwd=dr,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    log=(p/'body.log').read_text(encoding='utf8',errors='replace')
    for l in log.splitlines():
        if 'Overfull' in l or 'Missing character' in l:print(l)
    if result.returncode:raise ValueError(log[-1900:])
    body=PdfReader(p/'body.pdf')
    print('pages',len(body.pages))
    assert len(body.pages)==12
    w,h=map(float,[body.pages[0].mediabox.width,body.pages[0].mediabox.height])
    c=canvas.Canvas(str(p/'nav.pdf'),pagesize=(w,h))
    ink=HexColor('#182F42')
    teal=HexColor('#006D68')
    slate=HexColor('#516777')
    faint=HexColor('#DCE7E6')
    for i in range(12):
        j=i%6
        c.setFillColor(ink);c.setFont('Helvetica-Bold',9)
        c.drawString(51,h-34,'PRODUCT COINCIDENCE')
        c.setFillColor(slate);c.setFont('Helvetica',8)
        c.drawString(174,h-34,'RESEARCH DIGEST    /    WORKING NOTES')
        for k in range(6):
            c.setFillColor(teal if j==k else slate);c.setFont('Helvetica-Bold' if j==k else 'Helvetica',9)
            c.drawRightString(w-51-21*(5-k),h-34,'0'+str(k+1))
            c.setFillColor(teal if j==k else faint)
            c.rect(51+(w-100)/6*k,h-46,(w-100)/6-2,2.1,fill=1,stroke=0)
        c.setStrokeColor(faint);c.setLineWidth(0.6);c.line(51,44,w-51,44)
        c.setFillColor(slate);c.setFont('Helvetica',8.6);c.drawString(51,28,refs[j])
        c.setFillColor(teal);c.setFont('Helvetica-Bold',8.6)
        c.drawRightString(w-95,28,'ZH   /   '+str(i+7).zfill(2) if i<6 else 'EN   /   '+str(i-5).zfill(2))
        c.setFillColor(ink);c.drawRightString(w-51,28,str(i+1).zfill(2)+'   /   12')
        c.showPage()
    c.save()
    nav=PdfReader(p/'nav.pdf')
    writer=PdfWriter()
    for i,pg in enumerate(body.pages):
        page=writer.add_page(pg)
        page.merge_page(nav.pages[i])
    for i,t in enumerate(titles):
        if i%6==0: parent=writer.add_outline_item('Product coincidence' if i==0 else '双积重合方程',i)
        writer.add_outline_item(t,i,parent=parent)
        for k in range(6):
            x=w-51-21*(5-k)
            writer.add_annotation(i,Link(rect=(x-13,h-40,x+3,h-22),target_page_index=i//6*6+k))
        writer.add_annotation(i,Link(rect=(w-150,19,w-90,40),target_page_index=(i+6)%12))
    writer.add_metadata({'/Title':'Product coincidence | 双积重合方程','/Subject':'Bilingual research digest, six topics. Working summaries.'})
    writer.add_metadata({'/Author':'yemaodiaoling-max','/Keywords':'https://github.com/yemaodiaoling-max/product-coincidence/tree/main/paper/guide'})
    writer.write(base/'coincidence.pdf')
    print('wrote',base/'coincidence.pdf')
