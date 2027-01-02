# hemmerling-2023 · claims-check · run 53177425724

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt; python tools/claims_check.py claims/hemmerling-2023.yaml paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/hemmerling-2023.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Hemmerling, Hoggarth, Sandhu, Parrish & Bright (2023), Human Brain Mapping, "Spatial
2	# distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance
3	# imaging", doi:10.1002/hbm.26458, with data in OPENNEURO:ds004616.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-21.
6	#
7	# Text read: the article as served by PubMed Central (PMC10619382, JATS XML flattened to text), in
8	# paper/10.1002-hbm.26458.txt (main text, Methods, main figure legends), and the supplement as a PDF
9	# (Tables S1 and S2, Figures S1 to S11), in paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf. The
10	# supplement's figures were read as images. The main figures were not supplied, so values printed
11	# only in Figures 2 to 7 (such as the percentages on the bars of Figure 4) are not recorded here.
12	#
13	# Code: the paper links none. Its physiological and task scripts are called bespoke or custom MATLAB
14	# and are not given. The Data Availability Statement cites the dataset's version 1.0.0
15	# (doi:10.18112/openneuro.ds004616.v1.0.0). The archive gives the dataset this paper's title, and a
16	# later snapshot, 1.1.1, existed when this file was written. Nothing else about the dataset was read.
17	#
18	# Data the paper used, as it reports them.
19	# - 30 healthy adults scanned, 4 excluded (image artifacts, an incidental finding, technical issues
20	#   with force recordings), 26 analysed (25.8 +/- 4.5 years, 9 M). Two sessions each, S1 before and
[... 686 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "Reader",
 "path": "docs/protocol.md",
 "output_mode": "content",
 "-A": 60
}
```

```
15:  it against the paper. Readers never see the dataset's data.
16-- The **author** tests the claims on the dataset. It reads the paper to
17-  understand the claims, but the claims file binds it: it cannot change a
18-  claim's statement, expected values or criterion. A method detail the file
19-  lacks it takes from the paper, citing the passage, and it asks a reader
20-  only when it believes the file misreads the paper.
21-- The **verifier** checks the author's work and must not be the author.
22-
23-So every claim, the values it must match and how it is judged are fixed from
24-the paper before anyone analyses the data, and every method the analysis uses
25-comes from the paper. Where the paper leaves a method open, the choice made is
26-stated as an assumption, and the outcome is marked as resting on it.
27-
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29-workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30-write the claims file. The other runs are made with the
31-[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32-`author`, `author-answers` when a reader answered a question on the claims
33-file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34-when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 103,330p docs/protocol.md; ls -la paper
```

```
better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
     interval, or the stated spread); otherwise 10% of the reported value.
     For a reported range ("2 to 13%"), the claim holds inside the range
     widened by 10% of each bound. Give the reason for any other tolerance.
   - `criterion`: how the claim will be judged, for any claim that is not
     settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
   - Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,110p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 111,252p paper/*.txt | cut -c1-6000 | head -c 60000; which pdftotext pdftoppm; python -c "import fitz"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 139,186p paper/*.txt | awk '!s[$0]++' | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 187,216p paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm mutool gs; python -c "import fitz" ; python -c "import pypdf"; python -c "import pdfplumber"; git status --short | head
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf",
 "pages": "1-15"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 127,138p paper/*.txt | awk '!s[$0]++'; echo ------; sed -n 217,252p paper/*.txt | cut -c1-900 | head -40; python3 -c "
import re,zlib
d=open('paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf','rb').read()
print(len(re.findall(rb'/Type\s*/Page\b',d)), d[:20])
for m in re.finditer(rb'(\d+) 0 obj\s*<<(.{0,400}?)>>\s*stream\r?\n',d,re.S):
    print(m.group(1),m.group(2)[:200].replace(b'\n',b' '))
" | head -150; pip list 2>/dev/null | grep -i -E 'pdf|pillow|numpy'; which uv pip convert magick libreoffice inkscape chromium google-chrome firefox node
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -A3 "data availability" paper/*.txt | cut -c1-700
cat > $TMPDIR/p.py <<'E'
import re,zlib,sys,os
d=open('paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf','rb').read()
out=os.environ['TMPDIR']
objs={}
for m in re.finditer(rb'(?:^|[\r\n])(\d+) 0 obj(.*?)endobj',d,re.S): objs[int(m.group(1))]=m.group(2)
for n,o in sorted(objs.items()):
    i=o.find(b'stream')
    h=o[:i] if i>0 else o
    if b'/Type /Page ' in h or b'/Type /Page\n' in h: print(n,'PAGE',h[:300].replace(b'\n',b' '))
    if i>0 and b'FontFile' not in h:
        s=o[i+6:].lstrip(b'\r\n')
        if b'FlateDecode' in h:
            try: s=zlib.decompressobj().decompress(s)
            except Exception as e: continue
        open(f'{out}/o{n}.bin','wb').write(s)
        if b'Image' in h or len(s)>5000: print(n,h[:220].replace(b'\n',b' '),len(s))
E
python3 -I $TMPDIR/p.py | head -120
python3 - <<'E'
L="""123.2 120.1 120.9 118.3
64.1 65.7 68.5 66.4
60.3 53.5 54.6 53.7
82.8 96.3 78.3 97.8
73.8 70.2 72.9 70.2
112.1 132.1 99.4 121
70.2 72.2 71.8 76.6
87.5 96.5 83.3 95.2
102.9 110 76.7 84.1
66.3 72.5 67.1 70.1
66.1 68.9 63.9 63.2
90.6 109.5 78.4 92.5
47.5 45.5 43.4 47.3
57.9 63.5 60.5 63.7
54.3 60.4 60.4 70.4
76.3 92.4 73.7 80.4
83.8 86 70.7 79.1
78.4 76.2 86.7 71.6
62.8 64.3 44.1 54.5
54.67 65.8 49.5 64.5
39.7 41.97 36.8 36.2
43.2 56.4 36.4 45.7
84.4 100.8 83.6 98.8
61.4 65.8 50.7 53.2
76.2 76.9 46.7 47.6
76.2 77.3 78.5 90.1"""
import statistics as s
r=[list(map(float,l.split())) for l in L.split('\n')]
for a,b,n in((0,2,'L'),(1,3,'R')):
    x=[q[a]-q[b] for q in r];print(n,len(x),s.mean(x),s.stdev(x))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > g.py <<'E'
import os
t=os.environ['TMPDIR']
for n,w,h in((69,305,176),(72,305,180)):
    b=open(f'{t}/o{n}.bin','rb').read()
    print(n)
    px=lambda x,y:tuple(b[3*(y*w+x):3*(y*w+x)+3])
    def runs(seq):
        r=[];
        for v in seq:
            k='W' if min(v)>235 else '%d,%d,%d'%tuple(round(c/24)*24 for c in v)
            if r and r[-1][0]==k: r[-1][1]+=1
            else: r.append([k,1])
        return [x for x in r if x[1]>1]
    print('row',runs([px(x,h//2+10) for x in range(w)]))
    for X in (60,100,200): print('col',X,runs([px(X,y) for y in range(h)]))
    # staircase: left edge per row
    e=[]
    for y in range(h):
        xs=[x for x in range(w) if min(px(x,y))<200]
        e.append(xs[0] if xs else None)
    print(e)
E
python3 -I g.py; head -c 2500 o104.bin; echo; grep -a -c ' re' o104.bin; cd - >/dev/null
```

```
69
row [['W', 2], ['144,168,144', 134], ['W', 30], ['24,48,24', 134], ['W', 2]]
col 60 [['W', 13], ['144,168,144', 137], ['W', 25]]
col 100 [['W', 3], ['144,168,144', 170]]
col 200 [['24,48,24', 172]]
[None, 170, 168, 74, 73, 72, 72, 72, 72, 72, 72, 72, 72, 53, 52, 51, 51, 51, 51, 51, 51, 51, 51, 51, 51, 29, 28, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 16, 15, 15, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 6, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 6, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 14, 14, 16, 26, 26, 26, 26, 26, 26, 26, 26, 26, 27, 27, 29, 49, 49, 49, 49, 49, 49, 49, 49, 49, 50, 50, 53, 71, 71, 71, 71, 71, 71, 71, 71, 71, 72, 74, 95, 95, 95, 95, 95, 95, 95, 95, 95, 95, 96, 97, 170, None]
72
row [['W', 14], ['168,192,216', 273], ['W', 15]]
col 60 [['W', 11], ['48,120,144', 77], ['W', 7], ['192,192,216', 52], ['W', 25]]
col 100 [['48,120,144', 87], ['W', 7], ['192,192,216', 76]]
col 200 [['48,120,144', 87], ['W', 7], ['192,192,216', 76], ['W', 2]]
[None, 75, 73, 73, 72, 72, 72, 72, 72, 72, 72, 52, 51, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 29, 27, 27, 26, 26, 26, 26, 26, 26, 26, 26, 17, 15, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 5, 4, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 4, None, None, None, None, None, None, None, None, 16, 15, 14, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 14, 14, 16, 26, 26, 26, 26, 26, 26, 26, 26, 26, 27, 28, 49, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 52, 72, 72, 72, 72, 72, 72, 72, 72, 72, 73, 95, 96, 96, 96, 96, 96, 96, 96, 96, 96, 96, 96, 97, None, None]
q Q q /Cs1 cs 0 0 0 sc q 0.24 0 0 0.24 14.173 587.987 cm BT 46 0 0 46 1187 99
Tm /TT4 1 Tf (!) Tj ET Q q 0.24 0 0 0.24 14.173 587.987 cm BT -0.0024 Tc 46 0 0
[... 31 more lines not kept]
```

**Agent**

The left/right mask gap in Figure S2 measures 3 voxels, but the dorsal/ventral gap measures only 1. The file assumes 3 for both. Now the S6 bars.

**Agent calls Bash**

```bash
cat > $TMPDIR/s6.py <<'E'
import os,re
s=open(os.environ['TMPDIR']+'/o104.bin','rb').read().decode('latin1')
s=re.sub(r'\((?:\\.|[^\\)])*\)','(x)',s); s=re.sub(r'\[[^\]]*\]','(x)',s)
def mul(a,b): return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3],a[4]*b[0]+a[5]*b[2]+b[4],a[4]*b[1]+a[5]*b[3]+b[5])
M=(1,0,0,1,0,0);f=None;st=[];a=[];p=[];n=0
from collections import Counter
C=Counter()
for t in s.split():
    try: a.append(float(t)); continue
    except ValueError: pass
    if t=='q': st.append((M,f))
    elif t=='Q': M,f=st.pop()
    elif t=='cm': M=mul(a[-6:],M)
    elif t in('sc','scn','rg','g','k'): f=tuple(a)
    elif t=='re':
        x,y,w,h=a[-4:]; p+=[(x,y),(x+w,y+h),(x+w,y),(x,y+h)]
    elif t in 'ml' and len(a)>=2: p.append(tuple(a[-2:]))
    elif t in('f','f*','F','B','B*','S','s','n','b'):
        if p and t!='n':
            q=[(x*M[0]+y*M[2]+M[4],x*M[1]+y*M[3]+M[5]) for x,y in p]
            X=[i[0] for i in q];Y=[i[1] for i in q]
            C[(t,f)]+=1
            if t[0]=='f' and len(p)<=6 and f and len(f)==3 and max(f)-min(f)>.25 and max(X)-min(X)<6:
                print('%.1f %.2f w%.1f h%.2f'%(min(X),min(Y),max(X)-min(X),max(Y)-min(Y)),tuple(round(c,2) for c in f))
        p=[]
    a=[]
print(C.most_common(25))
E
python3 -I $TMPDIR/s6.py | sort -k2,2nr -k1,1n | head -260
```

```
172.2 704.44 w0.0 h0.00 (0.91, 0.74, 0.2)
172.2 658.63 w0.0 h0.00 (0.91, 0.74, 0.2)
120.1 653.98 w0.0 h0.00 (0.91, 0.74, 0.2)
120.1 646.11 w0.0 h0.00 (0.91, 0.74, 0.2)
113.3 318.73 w2.8 h2.77 (0.89, 0.1, 0.11)
121.9 318.73 w2.8 h2.77 (0.22, 0.49, 0.73)
130.4 318.73 w2.8 h2.77 (0.31, 0.68, 0.29)
138.9 318.73 w2.8 h2.77 (0.6, 0.31, 0.64)
226.5 318.73 w2.8 h2.77 (0.89, 0.1, 0.11)
235.0 318.73 w2.8 h2.77 (0.22, 0.49, 0.73)
243.6 318.73 w2.8 h2.77 (0.31, 0.68, 0.29)
252.1 318.73 w2.8 h2.77 (0.6, 0.31, 0.64)
347.9 318.73 w2.8 h2.77 (0.89, 0.1, 0.11)
356.4 318.73 w2.8 h2.77 (0.22, 0.49, 0.73)
365.0 318.73 w2.8 h2.77 (0.31, 0.68, 0.29)
373.5 318.73 w2.8 h2.77 (0.6, 0.31, 0.64)
461.1 318.73 w2.8 h2.77 (0.89, 0.1, 0.11)
469.6 318.73 w2.8 h2.77 (0.22, 0.49, 0.73)
478.2 318.73 w2.8 h2.77 (0.31, 0.68, 0.29)
486.7 318.73 w2.8 h2.77 (0.6, 0.31, 0.64)
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/t\[0\]=='f' and len(p)<=6/t=='B' and len(p)<=6/" $TMPDIR/s6.py; python3 -I $TMPDIR/s6.py | grep -v '^\[' | sort -k1,1n > $TMPDIR/b.txt
python3 - <<'E'
import os,re
names={(0.89,):14,(0.22,):18,(0.3,):22,(0.6,):26}
P={}
for l in open(os.environ['TMPDIR']+'/b.txt'):
    m=re.match(r'([\d.]+) ([\d.]+) w([\d.]+) h([\d.]+) \(([\d.]+)',l)
    x,y,w,h,r=map(float,m.groups())
    P.setdefault(round(y),[]).append((x,w,h,names.get((r,),r)))
for y in sorted(P,reverse=True):
    print('base y',y); print('  ',' | '.join('%.0f n%s h%.1f'%(x,n,h) for x,w,h,n in P[y]))
E
```

```
base y 684
   262 n0.91 h0.0
base y 667
   155 n0.91 h0.0 | 244 n0.91 h0.0
base y 660
   138 n0.91 h0.0
base y 658
   210 n0.91 h0.0
base y 655
   262 n0.91 h0.0
base y 654
   155 n0.91 h0.0
base y 650
   227 n0.91 h0.0
base y 649
   138 n0.91 h0.0 | 244 n0.91 h0.0
base y 647
   227 n0.91 h0.0
base y 646
   210 n0.91 h0.0
[... 12 more lines not kept]
```

**Agent**

The S6 bar heights confirm what the file says about `two-runs-versus-more-subjects`, and they fit the criteria of the other data-quantity claims. Applying the corrections now.

**Agent calls Bash**

```bash
grep -h -A12 '^checks:' claims/a*.yaml | head -30
cat > $TMPDIR/e.py <<'E'
p='claims/hemmerling-2023.yaml'
s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r('''#   cord" mask (around cord and CSF) and a cord mask are drawn by hand in functional space. SCT
''','''#   cord" mask (around cord and CSF) and a cord mask (without the top and bottom slices) are drawn by
#   hand in functional space. SCT
''')
r('''#   prewhitening, high-pass 100 s. Contrasts''','''#   prewhitening, high-pass 100 s, all input regressors demeaned. Contrasts''')
r('''#   (TFCE), 5000 permutations, FWE-corrected p < 0.05. Voxels''','''#   (TFCE), 5000 permutations, FWE-corrected p < 0.05, one-tailed (legend of Figure S2). Voxels''')
r('''#   front to back extent in each slice. Each with a gap of 3 voxels, as for the hemicords.
''','''#   front to back extent in each slice. Each with a gap of 1 template voxel. The text gives no
#   width, but the mask drawings at the top of Figures S2B and S11B show a straight horizontal gap
#   one voxel row high, with 8 rows ventral and 7 dorsal of it, where the hemicord drawing of Figure
#   S2A shows its 3-voxel midline at the same scale. A gap of 3 voxels is a variant that does not decide.
''')
r('''The Ideal and %MVC task regressors are strongly correlated across participants and
    scans, with a Pearson''','''The Ideal and %MVC task regressors are correlated across participants and
    scans, with a Pearson''')
r('''With the Ideal regressor activation is almost wholly in the hemicord''','''With the Ideal regressor activation is primarily in the hemicord''')
r('''With the %MVC regressor activation is almost wholly ipsilateral too,''','''With the %MVC regressor activation is primarily ipsilateral too,''')
r('''Group average temporal signal-to-noise is similar across C5 to C7 and drops in C8, in gray
    matter''','''Group average temporal signal-to-noise decreases substantially in the C8 segment, in gray
    matter''')
r('''has the smallest share of the four segments in at least one contrast of each model ("minimal").''','''has the smallest share of the four segments in at least one contrast of each model (a boundary set by
    the reader for "minimal", which the paper does not define).''')
r('''participants, as in C7, where 14 participants with two runs give more active voxels than 26 with one.''','''participants. The paper's example is C7, for R > 0 in its text, where 14 participants with two runs give
    more active voxels than 26 with one.''')
r('''(Dice coefficient 0.89) and little with that of the Ideal model (0.32),
    which itself overlaps little with the %MVC model (0.34).''','''(Dice coefficient 0.89) and much less with that of the Ideal model (0.32),
    whose overlap with the %MVC model is similarly low (0.34).''')
r('''Each is applied per hand and scan. Reproduced''','''Each is applied per hand and scan, which the paper
    does not state; it says only that the scaling removes differences between individuals and should not
    change the significance of subject-level maps. Reproduced''')
s=s.rstrip('\n')+'''
checks:
- date: 2027-01-01
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header O3 (used by ventral-dorsal-index-ideal, ventral-dorsal-index-mvc and
    unit-mvc-ventral-dorsal-equal), the dorsal-ventral gap is now 1 voxel and not 3. The 3 voxels were
    carried over from the hemicords without a source, and the mask drawings of Figures S2B and S11B show
    a gap one voxel row high.
  - Header M1, added that the hand-drawn cord mask leaves out the top and bottom slices (Registration).
  - Header M4, added that all input regressors were demeaned (Subject-level analysis).
  - Header M5, added that the group test is one-tailed (legend of Figure S2).
  - ideal-mvc-regressor-correlation, statement, removed "strongly", which the paper does not say.
  - laterality-index-ideal and laterality-index-mvc, statements, "almost wholly" became "primarily", the
    paper's word ("primarily constrained to the ipsilateral hemicord").
  - tsnr-drop-c8, statement, now gives the paper's finding, a substantial decrease at C8. That C5 to C7
    are similar is not stated in the paper; the values are unchanged.
  - c8-increase-mvc, criterion, the boundary used for "minimal" is now marked as the reader's.
  - two-runs-versus-more-subjects, statement, now names the contrast the text gives for its example (R > 0).
  - unit-mvc-dice, statement, "little" overlap became "much less", as the paper only compares the
    coefficients. Criterion, scaling per hand and scan is now marked as not stated by the paper.
  - Open, mvc-decrease-after-aih. Text and Table S2 exchange the hands (recomputed from the table, left 5.35
    +/- 9.13 and right 4.95 +/- 9.51). The paper does not settle which is right; both readings stay.
  - Open, ventral-dorsal-index-mvc. The R > L index is 0.202 in the text, but the bars of Figure S2B (50 and
    37%) give 0.15. The text's value stays, and 0.15 is within its tolerance.
  - Open, two-runs-versus-more-subjects. The text says R > 0 but cites panels of L > 0. The bars of Figure S6
    were measured and agree with what the criterion says of its four readings.
  - Open, the main figures were not supplied, so nothing printed only in Figures 2 to 7 could be checked.
  - Open, the paper does not name the HRF, the TFCE setting, the subjects of the smaller samples, or the
    correction of the AIH test. The readings in O1, O2, O4 and aih-minimal-effect are the reader's.
'''
open(p,'w',encoding='utf8').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/hemmerling-2023.yaml paper/10.1002-hbm.26458.txt; grep -n -i 'rather\|—' claims/hemmerling-2023.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/hemmerling-2023.yaml'));c=d['checks'][0];print(type(c['date']),c['ready'],len(c['changes']),all(isinstance(x,str) for x in c['changes']))"; git diff --stat; awk 'length>112' claims/hemmerling-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/hemmerling-2023.yaml';s=open(p,encoding='utf8').read()
s=s.replace("regressors demeaned. Contrasts R > 0, L > 0, R > L, L > R. COPEs warped to PAM50 and\n#   averaged","regressors demeaned. Contrasts\n#   R > 0, L > 0, R > L, L > R. COPEs warped to PAM50 and averaged")
s=s.replace("(legend of Figure S2). Voxels that pass","(legend of Figure S2).\n#   Voxels that pass")
open(p,'w',encoding='utf8').write(s)
E
awk 'length>112' claims/hemmerling-2023.yaml; python tools/claims_check.py claims/hemmerling-2023.yaml paper/10.1002-hbm.26458.txt; sed -n 34,90p claims/hemmerling-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file is **ready for an attempt**, and I've recorded that under `checks`. I checked all 28 claims against the paper and its supplement.

**Checker:** `claims/hemmerling-2023.yaml: 28 claims, 28 quotes, 2 statistical values, 0 problems`

## Changes
No claim id, quote, expected value or tolerance was changed.

- **`ventral-dorsal-index-ideal`, `ventral-dorsal-index-mvc`, `unit-mvc-ventral-dorsal-equal`** (shared detail O3): this is the change most likely to affect outcomes. The dorsal-ventral mask gap is now 1 voxel. The file had 3, carried over from the left-right masks without a source. The Figure S2B mask drawing measures one voxel row, and S11B looks the same. The 3-voxel gap stays as a variant that does not decide.
- **Shared methods:** I added three details the paper gives:
  - The cord mask leaves out the top and bottom slices.
  - All input regressors are demeaned.
  - The group test is one-tailed.
- **`ideal-mvc-regressor-correlation`:** removed "strongly", which the paper does not say.
- **`laterality-index-ideal`, `laterality-index-mvc`:** "almost wholly" is now "primarily", the paper's word.
- **`tsnr-drop-c8`:** the statement now gives the substantial decrease at C8. The paper does not say that C5 to C7 are similar.
- **`c8-increase-mvc`:** the boundary for "minimal" is now marked as the reader's.
- **`two-runs-versus-more-subjects`:** the statement now names R > 0, the contrast the text gives for its example.
- **`unit-mvc-dice`:** "little" overlap is now "much less". Scaling per hand and scan is marked as not stated by the paper.

## Still open
- **`mvc-decrease-after-aih`:** the text and Table S2 swap the hands. Recomputing the table gives left 5.35 ± 9.13 and right 4.95 ± 9.51. Both readings stay.
- **`ventral-dorsal-index-mvc`:** for R > L the text gives 0.202, but the Figure S2B bars give 0.15. The text's value stays, and 0.15 is within tolerance.
- **`two-runs-versus-more-subjects`:** the text says R > 0 but cites panels showing L > 0. I measured the Figure S6 bars, and they match what the criterion says of its four readings.
- **Main figures:** these were not supplied, so values printed only in Figures 2 to 7 could not be checked.
- **Methods the paper leaves out:** it does not name the haemodynamic response function (HRF), the cluster-enhancement (TFCE) setting, which subjects form the smaller samples, or the correction used in the intermittent hypoxia (AIH) test. The file's readings of these are the reader's.

## End of run

19 turns, 2 minutes, $1.43 at API prices, result: success.
