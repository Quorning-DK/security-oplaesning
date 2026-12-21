import re, os, subprocess, sys, shutil
BOOK=sys.argv[1]; SRC=sys.argv[2]; REPO=sys.argv[3]
chap=[(0,"Introduction and Security Principles intro",1,"Intro"),
(1,"Security Principles",2,"Security Principles"),
(2,"x86 Assembly and Call Stack",10,"Memory Safety"),
(3,"Memory Safety Vulnerabilities",25,"Memory Safety"),
(4,"Mitigating Memory-Safety Vulnerabilities",39,"Memory Safety"),
(5,"Introduction to Cryptography",47,"Cryptography"),
(6,"Symmetric-Key Cryptography",53,"Cryptography"),
(7,"Cryptographic Hashes",66,"Cryptography"),
(8,"Message Authentication Codes (MACs)",70,"Cryptography"),
(9,"Pseudorandom Number Generators",76,"Cryptography"),
(10,"Diffie-Hellman Key Exchange",81,"Cryptography"),
(11,"Public-Key Encryption",86,"Cryptography"),
(12,"Digital Signatures",90,"Cryptography"),
(13,"Certificates",94,"Cryptography"),
(14,"Passwords",101,"Cryptography"),
(15,"Case Studies",108,"Cryptography"),
(16,"Bitcoin",109,"Cryptography"),
(17,"SQL Injection",114,"Web Security"),
(18,"Introduction to the Web",119,"Web Security"),
(19,"Same-Origin Policy",123,"Web Security"),
(20,"Cookies and Session Management",125,"Web Security"),
(21,"Cross-Site Request Forgery (CSRF)",127,"Web Security"),
(22,"Cross-Site Scripting (XSS)",129,"Web Security"),
(23,"UI Attacks (Clickjacking)",131,"Web Security"),
(24,"CAPTCHAs",133,"Web Security"),
(25,"Introduction to Networking",134,"Network Security"),
(26,"ARP (Wired Local Networks)",140,"Network Security"),
(27,"DHCP",142,"Network Security"),
(28,"WPA2 (Wireless Local Networks)",144,"Network Security"),
(29,"BGP (IP Routing)",148,"Network Security"),
(30,"TCP and UDP (Transport Layer)",150,"Network Security"),
(31,"TLS",155,"Network Security"),
(32,"DNS",161,"Network Security"),
(33,"DNSSEC",169,"Network Security"),
(34,"Denial-of-Service (DoS)",179,"Network Security"),
(35,"Firewalls",181,"Network Security"),
(36,"Intrusion Detection",187,"Network Security"),
(37,"Abusing Intrusion Detection",192,"Network Security"),
(38,"Malware",194,"Network Security"),
(39,"Anonymity and Tor",197,"Network Security")]
# chapter 1 really is pages 2-9; 0 is page 1
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def pdftext(path,f,l,layout=False):
    a=['pdftotext']+(['-layout'] if layout else [])+['-f',str(f),'-l',str(l),path,'-']
    return subprocess.run(a,capture_output=True,text=True).stdout
os.makedirs(f'{REPO}/book',exist_ok=True)
idx=["# Textbook index (UC Berkeley CS161 *Computer Security* notes, 199-page PDF)\n",
"Each chapter is a Markdown file extracted from `textbook_full.pdf`. PDF page numbers are given so figures can be looked up in the original.\n",
"| Ch | Title | Part | PDF pages | File | Sections |","|---|---|---|---|---|---|"]
for i,(n,t,start,part) in enumerate(chap):
    end = chap[i+1][2]-1 if i+1<len(chap) else 199
    if n==0: end=1
    if n==1: start=2
    raw=pdftext(BOOK,start,end)
    pages=raw.split('\f')
    out=[f"# Chapter {n}: {t}\n",f"> Source: Berkeley CS161 textbook, part **{part}**, PDF pages {start}–{end}. Online: https://textbook.cs161.org/\n"]
    secs=[]
    for pi,pg in enumerate(pages):
        if not pg.strip(): continue
        out.append(f"\n<!-- pdf page {start+pi} -->\n")
        for line in pg.splitlines():
            s=line.strip()
            if re.fullmatch(r'\d{1,3}',s): continue  # page number
            m=re.match(r'^(\d+)\.(\d+)\.(\d+)?\.? ?(.+)$',s)
            m2=re.match(r'^(\d+)\.(\d+)\. (\S.{0,80})$',s)
            m3=re.match(r'^(\d+)\.(\d+)\.(\d+)\. (\S.{0,80})$',s)
            if m3 and int(m3.group(1))==n:
                out.append(f"\n#### {s}\n"); secs.append(f"{m3.group(1)}.{m3.group(2)}.{m3.group(3)}"); continue
            if m2 and int(m2.group(1))==n and not s.endswith('.') :
                out.append(f"\n### {s}\n"); secs.append(s); continue
            out.append(line)
    fn=f"{n:02d}-{slug(t)}.md"
    open(f'{REPO}/book/{fn}','w').write('\n'.join(out)+'\n')
    secl='; '.join(x for x in secs if not re.match(r'^\d+\.\d+\.\d+$',x))
    idx.append(f"| {n} | {t} | {part} | {start}–{end} | [{fn}]({fn}) | {secl} |")
open(f'{REPO}/book/INDEX.md','w').write('\n'.join(idx)+'\n')
