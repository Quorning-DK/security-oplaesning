import os, re, subprocess, sys, shutil, glob
SRC=sys.argv[1]; REPO=sys.argv[2]
def slug(s): return re.sub(r'[^a-z0-9]+','-',os.path.splitext(s)[0].lower()).strip('-')
def pdf2md(pdf, out, title, label="Page"):
    n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout).group(1))
    raw=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout.split('\f')
    o=[f"# {title}\n",f"> Raw text extracted from `{os.path.basename(pdf)}` ({n} pages). Images/diagrams are not included; if a {label.lower()} looks empty it was mostly a picture.\n"]
    for i in range(n):
        t=raw[i] if i<len(raw) else ''
        t='\n'.join(l.rstrip() for l in t.splitlines()).strip('\n')
        o.append(f"\n## {label} {i+1}\n\n```text\n{t}\n```" if t.strip() else f"\n## {label} {i+1}\n\n_(no extractable text)_")
    open(out,'w').write('\n'.join(o)+'\n')
for d in sorted(glob.glob(f'{SRC}/[0-9][0-9][0-9]-*')):
    name=os.path.basename(d); od=f'{REPO}/lectures/{name}'; os.makedirs(f'{od}/sources',exist_ok=True)
    if os.path.exists(f'{d}/README.md'): shutil.copy(f'{d}/README.md', f'{od}/course-README.md')
    if name=='000-about': continue  # textbook + Stallings handled separately
    for p in sorted(glob.glob(f'{d}/*.pdf')):
        b=os.path.basename(p)
        lab='Slide' if re.search(r'slides|lecture\d|intro26|aac24|SEC22|Frameworks',b) else 'Page'
        pdf2md(p, f'{od}/sources/{slug(b)}.md', b, lab)
