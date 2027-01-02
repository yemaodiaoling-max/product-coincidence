from pathlib import Path
import subprocess, sys, os
os.chdir(Path(__file__).resolve().parent)
for lang in ['en','zh']:
 for _ in range(2):
  cmd=['xelatex','-halt-on-error','-interaction=nonstopmode','-jobname=embeddings-'+lang,(r'\def\Chinese{1}' if lang=='zh' else '')+r'\input{embeddings.tex}']
  r=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  if r.returncode:print(r.stdout.decode(errors='ignore')[-1300:]);sys.exit(1)
 log=Path('embeddings-'+lang+'.log').read_text(encoding='utf8',errors='replace')
 print('\n'.join(l for l in log.splitlines() if 'Overfull' in l or 'Missing character' in l or 'Output written' in l or 'hyperref Warning' in l)[:1000])
