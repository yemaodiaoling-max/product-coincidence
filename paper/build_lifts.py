"""From this directory run python -B build_lifts.py. Requires XeLaTeX with xeCJK and Fandol."""
import re,subprocess
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
for lang in ('en','zh'):
    for _ in range(2):
        result=subprocess.run(['xelatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','-jobname=lifts-'+lang,(r'\def\Chinese{1}' if lang=='zh' else '')+r'\input{lifts.tex}'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if result.returncode:raise SystemExit(result.stdout.decode(errors='replace')[-1100:])
    log=Path('lifts-'+lang+'.log').read_text(encoding='utf8',errors='replace')
    print('\n'.join(x for x in log.splitlines() if any(s in x for s in ['Overfull','Missing character','Output written','Warning:'])))
