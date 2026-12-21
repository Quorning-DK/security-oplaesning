import glob,os,re,collections
L={'010-linux-basics':'L0 Linux basics','020-introduction':'L1 Introduction','030-network-security':'L2 Network security','040-symmetric-cryptography':'L3 Symmetric crypto','050-asymmetric-cryptography':'L4 Asymmetric crypto','060-secure-channels':'L5 Secure channels','080-authentication-and-access-control':'L7 Authentication & access control','090-frameworks-for-cybersecurity':'L8 Frameworks','100-pentesting-i':'L9 Pentesting I','110-pentest-project-workshop':'L10 Pentest workshop','120-pentesting-ii':'L11 Pentesting II','130-mini-project-presentations':'L13 Mini-project presentations','140-conclusion':'L14 Invited lecture: forensics'}
rows=[]
for d in L:
    for line in open(f'lectures/{d}/terms.tsv'):
        p=line.rstrip('\n').split('\t')
        if len(p)==4: rows.append((p[0].strip(),p[1].strip(),p[2].strip(),p[3].strip(),d))
rows.sort(key=lambda r:(r[0].lower(),r[4]))
o=["# Glossary (lexicon)\n",f"{len(rows)} entries merged from every lecture's `terms.tsv`, sorted A–Z. Columns: definition, where it is on the slides, where the textbook explains it (§ = Berkeley CS161 section; see [book/INDEX.md](book/INDEX.md)), and which lecture.\n"]
letter=None
for t,dfn,s,b,d in rows:
    c=t[0].upper() if t[0].isalpha() else '#'
    if c!=letter: o.append(f"\n## {c}\n\n| Term | Definition | Slides | Textbook | Lecture |\n|---|---|---|---|---|"); letter=c
    esc=lambda x:x.replace('|','\\|')
    o.append(f"| **{esc(t)}** | {esc(dfn)} | {esc(s)} | {esc(b)} | [{L[d]}](lectures/{d}/INDEX.md) |")
open('GLOSSARY.md','w').write('\n'.join(o)+'\n')
# coverage: book chapter -> lectures citing it
cov=collections.defaultdict(set)
for d in L:
    txt=open(f'lectures/{d}/INDEX.md').read()
    for m in re.findall(r'book/(\d\d)-',txt): cov[int(m)].add(d)
idx=open('book/INDEX.md').read().splitlines()
o=["# Textbook ↔ lecture coverage\n","Which lectures link to each textbook chapter (from the lecture INDEX files). Chapters with no lecture are probably outside the pensum, but check the assigned reading in each lecture.\n","| Ch | Title | Lectures |","|---|---|---|"]
for line in idx:
    m=re.match(r'\| (\d+) \| ([^|]+) \|',line)
    if m:
        n=int(m.group(1)); ls=', '.join(f"[{L[d]}](../lectures/{d}/INDEX.md)" for d in sorted(cov[n])) or '—'
        o.append(f"| {n} | [{m.group(2).strip()}]({[x for x in os.listdir('book') if x.startswith(f'{n:02d}-')][0]}) | {ls} |")
open('book/COVERAGE.md','w').write('\n'.join(o)+'\n')
print(len(rows))
