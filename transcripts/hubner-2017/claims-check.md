# hubner-2017 · claims-check · run 52097536754

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; ls paper/*.txt | while read f; do python tools/claims_check.py claims/hubner-2017.yaml "$f"; wc "$f"; done; cat claims/hubner-2017.yaml
```

**Agent calls Grep**

```json
{
 "pattern": "Reader|claims",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

Result: not kept, because it reads the paper's text.

```
13:- The **reader** reads the paper and writes the claims file: every finding,
15:  it against the paper. Readers never see the dataset's data.
16:- The **author** tests the claims on the dataset. It reads the paper to
17:  understand the claims, but the claims file binds it: it cannot change a
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29:workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30:write the claims file. The other runs are made with the
32:`author`, `author-answers` when a reader answered a question on the claims
43:## Reader
51:write no claims, and end with a report that names what is missing, so that it
52:can be supplied. Never write claims from the abstract. Do not copy figures.
69:### 3. Write the claims file
71:Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
151:   - `depends_on`: the claims whose result this one uses, such as the cells
159:     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
162:     are public and blocked as `data_missing` when not; the claims the
175:A second reader, in a separate run, checks the claims file against the paper:
177:quote is word for word (the quote checker, `tools/claims_check.py`, does this
183:the end of the file. A claims file is ready for an attempt when its last check
188:A reader is asked only when the author or a verifier believes the claims file
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/hubner-2017.yaml"
}
```

```
1	# Claims for Hübner, Verhoeven, Schmid, Müller, Tangermann & Kindermans (2017), PLoS ONE 12(4)
2	# e0175856, on Zenodo 5831826 ("Raw EEG Data for: Learning from Label Proportions in
3	# Brain-Computer Interfaces", version 1.0.0).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
6	#
7	# Text read: the version of record as served by Europe PMC (PMC5391120, open access JATS), full
8	# text with Methods, Results, legends, Table 1 and Discussion
9	# (paper/10.1371-journal.pone.0175856.txt). The article has no supplement. The stored text drops
10	# the equations and the figures (among them the mixing matrices and noise amplification factors
11	# printed inside Figure 2), and no PDF was supplied, so the equations and Figures 2 to 7 were read
12	# from the publisher's open access copy of the same article (journals.plos.org, 2026-12-27).
13	# Values said below to be "read from the figure" are readings by eye, except for Figure 6, whose
14	# coloured squares were counted from the image by a script.
15	#
16	# Data: the paper cites Zenodo 10.5281/zenodo.192684, which its description says holds the
17	# preprocessed, epoched data of the online study (N = 13), the auditory and visual offline data
18	# used for the simulations (N = 5), and sequence.mat, "Sequence data necessary for applying LLP to
19	# the online study". By its description Zenodo 5831826 holds only the raw EEG of the online study
20	# (BrainVision files, one per group of 7 characters). Only the titles and descriptions of the two
[... 497 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; for f in paper/*.txt; do python tools/claims_check.py claims/hubner-2017.yaml "$f"; wc "$f"; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0175856.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -40; cd $TMPDIR; for i in 1 2 3 4 5 6 7; do curl -sSL -m 60 -o g$i.png "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0175856.g00$i"; done; curl -sSL -m 60 -o p.pdf "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0175856&type=printable"; file *; which pdftotext
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/hub && cd $TMPDIR/hub && for i in 1 2 3 4 5 6 7; do curl -sSL -m 60 -o g$i.png "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0175856.g00$i"; done; curl -sSL -m 60 -o p.pdf "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0175856&type=printable"; file ./*; which pdftotext; pwd; python -c "import PIL,numpy;print('ok')"
```

Result: the fetched text is not kept.

**Agent**

Figures are available from the publisher. I'll view them.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/hub/g2.png"
}
```

Result: no output.

## Prompt

[Image: original 4000x1157, displayed at 2000x579. Multiply coordinates by 2.00 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/hub/g3.png"
}
```

Result: no output.

**Message**

[Image: original 3000x3011, displayed at 1925x1932. Multiply coordinates by 1.56 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/hub/g4.png"
}
```

Result: no output.

**Message**

[Image: original 3000x1264, displayed at 2000x843. Multiply coordinates by 1.50 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/hub/g5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/hub/g6.png"
}
```

Result: no output.

**Message**

[Image: original 3000x1382, displayed at 2000x921. Multiply coordinates by 1.50 to map to original image.]

Result: no output.

**Message**

[Image: original 3000x1996, displayed at 2000x1331. Multiply coordinates by 1.50 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/hub/g7.png"
}
```

Result: no output.

**Message**

[Image: original 3000x1250, displayed at 2000x833. Multiply coordinates by 1.50 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/hub/p.pdf",
 "pages": "4-7"
}
```

```
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
```

**Agent calls Bash**

```bash
cat > $TMPDIR/naf.py <<'E'
def naf(P):
    a=sum(r[0]**2 for r in P);b=sum(r[0]*r[1] for r in P);d=sum(r[1]**2 for r in P)
    D=a*d-b*b
    c=[[(d*r[0]-b*r[1])/D for r in P],[(-b*r[0]+a*r[1])/D for r in P]]
    return len(P)*sum(x*x for q in c for x in q),c
A=[3/8,5/8];B=[2/18,16/18];C=[.2,.8]
for P in ([A,[0,1]],[A,B],[A,C,B],[C,B]): print(naf(P))
import statistics as s
t="""-9.76 150 2.72 340 98.85
-11.11 150 1.48 400 98.73
-5.63 170 1.94 500 98.06
-9.48 160 -.25 500 99.82
-7.59 160 1.15 410 97.05
-12.17 170 .65 470 97.12
-7.79 150 1.13 450 99.92
-3.57 180 3.87 360 91.69
-13.25 140 .11 380 99.56
-12.01 140 3.67 380 99.72
-2.93 180 1.31 300 89.18
-4.35 150 3.49 370 98.89
-4.10 160 3.57 370 98.45"""
print([s.mean(map(float,c)) for c in zip(*[l.split() for l in t.splitlines()])])
E
python $TMPDIR/naf.py; tail -60 tools/claims_check.py
```

```
(21.77777777777778, [[2.6666666666666665, -1.6666666666666667], [0.0, 1.0]])
(38.304709141274245, [[3.368421052631579, -2.368421052631579], [-0.4210526315789473, 1.4210526315789473]])
(55.85204736767013, [[3.462976173491225, -0.28071051505207606, -2.1822656584391495], [-0.5946640034241689, 0.5154087601655016, 1.0792552432586673]])
(375.25000000000017, [[10.0, -9.000000000000004], [-1.2500000000000009, 2.2500000000000004]])
[-7.9799999999999995, 158.46153846153845, 1.9107692307692308, 402.3076923076923, 97.46461538461539]
        for f in frags:
            i = text.find(f, pos)
            if i < 0:
                break
            pos = i + len(f)
        else:
            return True
    return False


def printed_forms(v: float) -> set[str]:
    """Ways a paper prints a number: 0.002, .002, 2 × 10-5, 2e-5, 0.00002, 10-10."""
    out = {f"{v:g}", f"{v:g}".lstrip("0") if abs(v) < 1 else f"{v:g}"}
    if 0 < abs(v) < 1:
        m, e = f"{v:.3e}".split("e")
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cnt.py <<'E'
import zlib,struct,sys
d=open(sys.argv[1],'rb').read();p=8;z=b''
while p<len(d):
    n,=struct.unpack('>I',d[p:p+4]);t=d[p+4:p+8]
    if t==b'IHDR': W,H=struct.unpack('>II',d[p+8:p+16])
    if t==b'IDAT': z+=d[p+8:p+8+n]
    p+=n+12
r=zlib.decompress(z);S=W*3;prev=bytearray(S);R=[]
for y in range(H):
    f=r[y*(S+1)];l=bytearray(r[y*(S+1)+1:(y+1)*(S+1)])
    for i in range(S):
        a=l[i-3] if i>2 else 0;b=prev[i];c=prev[i-3] if i>2 else 0
        if f==1:l[i]=(l[i]+a)&255
        elif f==2:l[i]=(l[i]+b)&255
        elif f==3:l[i]=(l[i]+(a+b)//2)&255
        elif f==4:
            q=a+b-c;pa,pb,pc=abs(q-a),abs(q-b),abs(q-c)
            l[i]=(l[i]+(a if pa<=pb and pa<=pc else b if pb<=pc else c))&255
    R.append(l);prev=l
    if y>900:break
def col(x,y):
    v=R[y][3*x:3*x+3]
    return 1 if v[2]>150 and v[0]<100 else 0 if v[0]>150 and v[2]<100 else None
def grid(x0,x1):
    # find extents
    xs=[x for x in range(x0,x1) if sum(col(x,y) is not None for y in range(100,890,7))>60]
    ys=[y for y in range(80,900) if sum(col(x,y) is not None for x in range(xs[0],xs[-1],9))>60]
    a,b,c,e=xs[0],xs[-1]+1,ys[0],ys[-1]+1;print(a,b,c,e)
    return [[col(int(a+(b-a)*(k+.5)/63),int(c+(e-c)*(j+.5)/39)) for k in range(63)] for j in range(39)]
A=grid(180,1480);B=grid(1700,2995)
print('None',sum(v is None for g in(A,B) for r in g for v in r))
m=lambda g,k0=0,k1=63:100*sum(sum(r[k0:k1]) for r in g)/(39*(k1-k0))
print(m(A),m(B),[ (k,round(m(A,k),2)) for k in(5,6,7,8,9)],'first7',m(A,0,7))
for s in range(13): print('S%d'%(s+1),round(100*sum(map(sum,A[3*s:3*s+3]))/189,1),189-sum(map(sum,B[3*s:3*s+3])))
w=[(j,k) for j in range(39) for k in range(63) if not A[j][k]]
print(len(w),sum(B[j][k] for j,k in w)/len(w),sum(A[j][k] and not B[j][k] for j in range(39) for k in range(63)))
print('last char differ',[j for j in range(39) if A[j][62]!=B[j][62]],'last5',[sum(A[j][k]!=B[j][k] for j in range(39)) for k in range(55,63)])
E
python $TMPDIR/cnt.py $TMPDIR/hub/g6.png
cd $TMPDIR/hub; B=https://raw.githubusercontent.com/bbci/bbci_public/2e6fe9481537dcfee702e74544191dcf737f02ce
curl -sSL -m 60 -o tree.json "https://api.github.com/repos/bbci/bbci_public/git/trees/2e6fe9481537dcfee702e74544191dcf737f02ce?recursive=1"
for f in $(grep -oE '"path": "[^"]*(proc_jumpingMeans|clsutil_shrinkage|train_RLDAshrink|sample_chronKFold|bbci_calibrate_ERPSpeller|/crossvalidation|file_readBV)\.m"' tree.json | cut -d'"' -f4); do echo "== $f"; curl -sSL -m 60 -o $(basename $f) $B/$f; done
grep -nE "cheby|filt" bbci_calibrate_ERPSpeller.m file_readBV.m; grep -nE "Target|Gamma|mean" clsutil_shrinkage.m | head -30; grep -vE "^%" train_RLDAshrink.m | head -90; grep -vE "^%" proc_jumpingMeans.m | tail -40
curl -sSL -m 60 -o em.xml "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0033758&type=manuscript"; sed 's/<[^>]*>/ /g' em.xml | grep -iE "initiali|pairs|iterations|likelihood|cap|bias" | cut -c1-1500 | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'E'
s=open('cnt.py').read()
s=s.replace("return [[col(int(a+(b-a)*(k+.5)/63),int(c+(e-c)*(j+.5)/39)) for k in range(63)] for j in range(39)]",
"""def maj(k,j):
        X=a+(b-a)*(k+.5)/63;Y=c+(e-c)*(j+.5)/39
        v=[col(int(X+dx),int(Y+dy)) for dx in range(-6,7,2) for dy in range(-6,7,2)]
        o=v.count(1);z=v.count(0)
        if min(o,z)>8: print('ambig',k,j,o,z)
        return int(o>z) if o+z else None
    return [[maj(k,j) for k in range(63)] for j in range(39)]""")
open('cnt.py','w').write(s)
E
python cnt.py hub/g6.png; sed -n 70,95p hub/clsutil_shrinkage.m; grep -vE "^%" hub/sample_chronKFold.m|tail -30; grep -nE "mean|loss" hub/crossvalidation.m | tail -20
sed -n 95,110p hub/bbci_calibrate_ERPSpeller.m; grep -c sampleUnit hub/tree.json; grep -oE '"path": "[^"]*(ERP|erp|speller)[^"]*"' hub/tree.json | head -20
```

```
202 1463 98 891
ambig 23 0 14 28
ambig 24 0 28 14
ambig 26 0 14 28
ambig 28 0 21 14
ambig 37 0 28 14
ambig 38 0 14 35
ambig 23 1 14 28
ambig 24 1 28 14
ambig 23 6 14 28
ambig 24 6 28 14
ambig 27 6 14 28
ambig 29 6 21 21
ambig 27 7 14 28
ambig 28 7 21 14
ambig 32 8 21 21
ambig 33 8 21 28
ambig 34 8 28 14
ambig 35 8 14 21
ambig 36 8 28 14
[... 225 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > c2.py <<'E'
src=open('cnt.py').read().split("def grid")[0]
exec(src)
def lines(ax,lo,hi,s0,s1):
    o=[]
    for t in range(lo,hi):
        n=sum((col(t,s) if ax=='x' else col(s,t)) is None for s in range(s0,s1,3))
        o.append(n/len(range(s0,s1,3)))
    segs=[];st=None
    for i,v in enumerate(o):
        if v<.5 and st is None: st=i
        if v>=.5 and st is not None: segs.append((st+lo,i+lo)); st=None
    if st is not None: segs.append((st+lo,hi))
    return segs
def g(x0,x1):
    X=lines('x',x0,x1,105,885);Y=lines('y',85,900,x0+30,x1-30)
    print(len(X),len(Y),[b-a for a,b in X],[b-a for a,b in Y],X[0],X[-1])
    return [[col((a+b)//2,(c+e)//2) for a,b in X] for c,e in Y]
A=g(195,1470);B=g(1710,2985)
if len(A)==39:
  n=len(A[0]);print('None',sum(v is None for G in(A,B) for r in G for v in r))
  m=lambda G,k0=0,k1=None:100*sum(sum(r[k0:k1]) for r in G)/sum(len(r[k0:k1]) for r in G)
  print(m(A),m(B),[(k,round(m(A,k),2)) for k in(5,6,7,8,9)],'first7',m(A,0,7))
  for s in range(13): print('S%d'%(s+1),round(m(A[3*s:3*s+3]),1),sum(r.count(0) for r in B[3*s:3*s+3]))
  w=[(j,k) for j in range(39) for k in range(n) if not A[j][k]]
  print(len(w),sum(B[j][k] for j,k in w)/len(w),sum(A[j][k] and not B[j][k] for j in range(39) for k in range(n)))
  print([sum(A[j][k]!=B[j][k] for j in range(39)) for k in range(n)])
E
python c2.py hub/g6.png; grep -n "cheby2\|proc_filt\|order" hub/bbci_calibrate_ERPSpeller.m | head
```

```
62 39 [19, 18, 18, 19, 18, 18, 18, 17, 19, 18, 18, 19, 19, 17, 17, 18, 19, 19, 19, 19, 18, 17, 19, 19, 19, 19, 19, 18, 18, 20, 19, 19, 19, 19, 18, 18, 20, 19, 19, 19, 19, 18, 17, 18, 19, 19, 19, 18, 17, 18, 19, 19, 18, 18, 19, 17, 17, 19, 19, 19, 19, 18] [18, 19, 17, 18, 18, 17, 18, 18, 17, 18, 19, 17, 18, 18, 18, 17, 19, 18, 17, 19, 18, 18, 19, 18, 18, 19, 17, 18, 19, 17, 18, 19, 17, 17, 19, 18, 17, 18, 19] (202, 221) (1445, 1463)
62 39 [19, 19, 19, 19, 19, 19, 18, 18, 19, 19, 20, 19, 19, 17, 18, 19, 19, 19, 19, 19, 18, 17, 19, 19, 18, 19, 19, 17, 18, 18, 18, 19, 19, 19, 17, 17, 19, 19, 18, 19, 18, 18, 18, 18, 19, 19, 19, 20, 17, 18, 19, 19, 19, 19, 19, 18, 18, 19, 19, 19, 19, 19] [18, 19, 17, 18, 18, 17, 18, 19, 17, 18, 19, 17, 18, 18, 18, 17, 19, 18, 17, 19, 18, 18, 19, 18, 18, 19, 17, 18, 19, 17, 18, 19, 17, 17, 19, 18, 17, 19, 19] (1718, 1737) (2960, 2979)
None 0
84.24317617866005 94.99586435070306 [(5, 89.2), (6, 89.84), (7, 90.07), (8, 90.36), (9, 90.47)] first7 38.46153846153846
S1 86.6 0
S2 94.6 1
S3 83.3 7
S4 94.6 0
S5 87.1 1
S6 95.2 1
S7 90.9 0
S8 72.6 17
S9 93.5 0
S10 93.0 0
S11 29.0 94
S12 89.8 0
S13 84.9 0
381 0.6981627296587927 6
[36, 30, 27, 18, 26, 15, 6, 9, 6, 7, 5, 4, 9, 2, 4, 1, 4, 5, 4, 2, 4, 4, 2, 6, 2, 1, 4, 2, 1, 0, 3, 3, 1, 1, 3, 1, 2, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0]
104:  [filt_b,filt_a]= cheby2(5, 20, opt.band/data.cnt.fs*2);
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/hubner-2017.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""# coloured squares were counted from the image by a script.
""","""# coloured squares were counted from the image by a script. Figure 6 draws 62 columns, not 63, in
# both panels, so one of the 63 characters is not shown; counts from it are over 2418 characters
# (62 for each of 39 sentences) and the figure does not say which character is missing.
""")
r("""(online/calibration/bbci_calibrate_ERPSpeller.m, cheby2 with 20 dB);""","""(online/calibration/bbci_calibrate_ERPSpeller.m, cheby2 with 20 dB, but of order 5 where
#    the Methods say third order, which is followed);""")
r("""  statement: The class-wise responses are the same for the two stimulation sequences in all but one
    of 26 tests. The one significant difference is in the target responses of S4.
""","""  statement: The bootstrapping test finds a significant difference between the two stimulation
    sequences in only one of 26 tests (13 subjects, targets and non-targets), the target responses
    of S4.
""")
r("""Partially reproduced when only the distance part holds. The distance measure is the
    registry's, as the paper shows scalp maps only.
""","""Partially reproduced when only the distance part holds. The distance measure is the
    registry's, as the paper shows scalp maps only. The same sentence of the paper says that frontal
    and central activity jumps between negative and positive during the first 10 symbols; the values
    at those channels are reported for each number of characters and not judged, as the paper gives
    no measure.
""")
r("""The
    squares counted in Figure 6A give 90.2% when the first 7 characters are left out (89.9% for 6
    and 90.4% for 8), which settles "around 7". Reproduced""",""""Around
    7" is read as the first 7 characters left out. The 62 columns drawn in Figure 6A give 90.1% when
    the first 7 are left out (89.8% for 6 and 90.4% for 8). If the character not drawn is the last
    and was right in 38 of 39 sentences, the figure gives both of the paper's numbers, 84.5% in all
    and 90.2% after 7. Accuracies with 6 and 8 left out are reported. Reproduced""")
r("""    supervised AUC (89.18%) and the lack of a class-discriminative N150, and not with a violation of
    homogeneity.
""","""    supervised AUC (89.18%) and the lack of a class-discriminative N150. No explicit violation of
    homogeneity was observed in the data of S11.
""")
r("""Open are the features given to
    EM. The readings are (a) the 174 features of LLP, as a fair comparison on the same data
    implies, and (b) the same with a bias term.""","""Open are the features given to
    EM. The readings are (a) the 174 features of LLP, as a fair comparison on the same data
    implies, and (b) the same with a bias term, which is best supported, since reference 22 adds a
    bias term to the data in its preprocessing and counts it as a feature.""")
r("""- id: fig6b-post-hoc
""","""- id: s4-performs-well-despite-violation
  statement: S4, the one subject whose target responses differed significantly between the
    sequences, nevertheless performed well.
  source: Results, Homogeneity, paragraph 1; Conclusion, paragraph 2; Figure 6A
  quote: We will later see that subject S4 nevertheless performed well
  depends_on:
  - homogeneity-bootstrap
  - fig6a-online-accuracy
  criterion: The paper gives no accuracy that counts as performing well, so the limit is the
    registry's. Reproduced when, in the selections of fig6a-online-accuracy, the share of
    characters of S4 spelled correctly is at least the average over the 13 subjects. The squares
    counted in Figure 6A give S4 about 95% against 84% on average. The post hoc errors of S4 (none in
    Figure 6B) are reported, and whether S4 is the significant subject in homogeneity-bootstrap is
    stated beside the outcome.
- id: fig6b-post-hoc
""")
r("""- id: optical-markers-improve-auc
""","""- id: fig7a-llp-and-em-lead-at-different-times
  statement: LLP and EM each outperform the other during different parts of a sentence. LLP is
    highly competitive on small unlabelled data sets but converges more slowly than EM when there
    is more data.
  source: Discussion, Possible extensions, paragraph 1; Conclusion, paragraph 3; Figure 7A
  quote: This is based on the observation that both classifiers outperform each-other during
    different parts of the experiment
  depends_on:
  - fig7a-llp-steady-improvement
  - fig7a-em-dichotomous
  criterion: The average AUC curves over the 39 sentences of the two comparison claims. The paper
    does not say at which characters each leads. In Figure 7A the LLP average is above the EM average
    over the first characters, the two meet at about 5, and EM is above from about 7 on.
    Reproduced when the LLP average is above the EM average over characters 1 to 3 together and the
    EM average is above the LLP average after 63 characters. Partially reproduced when only one of
    the two holds. The characters chosen are the registry's, set from the figure. For EM, judged
    over the random seeds, as in fig7b-after-five-characters.
- id: optical-markers-improve-auc
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, text read. Added that Figure 6 draws 62 columns and not 63 (recounted by script from the publisher's image), so counts from it are over 2418 characters.
  - Header, preprocessing. The toolbox speller script cited for the 20 dB filter uses order 5, not the third order of the Methods; now said, with the Methods followed.
  - homogeneity-bootstrap. The statement said the responses "are the same"; the paper reports one significant difference in 26 tests, and the statement now says that.
  - fig5c-mean-convergence. The criterion left out the jumps in frontal and central channels that the quoted sentence goes on to describe; they are now reported, not judged.
  - fig6a-accuracy-after-ramp-up. The criterion said the squares of Figure 6A give 90.2% after 7 characters (89.9% after 6) and settle "around 7". A recount gives 90.1% and 89.8% over the 62 columns drawn, and the count does not settle it alone; corrected, with the condition under which figure and text agree.
  - s11-low-snr. The statement said the low performance goes "not with a violation of homogeneity"; the paper says only that no explicit violation was observed. Reworded.
  - fig7a-em-dichotomous. Reading (b), with a bias term, is now marked best supported, since the preprocessing of reference 22 adds a bias term and counts it as a feature.
  - s4-performs-well-despite-violation. Added. The paper states twice (Homogeneity; Conclusion, paragraph 2) that performance was good despite the violation, and no claim covered it.
  - fig7a-llp-and-em-lead-at-different-times. Added. The Discussion and Conclusion state that each algorithm leads in a different part of the experiment, and no claim covered it.
  - Open. Which of the 63 characters Figure 6 leaves out is not stated. The total of 84.5% fits a last character right in nearly all sentences.
  - Open. The paper does not say whether the bootstrapping T-test is paired, nor which channels "all channels" means; the criterion runs all four combinations.
  - Open. The stop-band attenuation and direction of the filter, and the classifier that decodes each character online, are not given; the header names the readings.
  - Open. Limits for findings the paper judges by eye or in words (correlations of 0.9, 95% for "almost perfect", 50% for S11) are the registry's, and each criterion says so.
"""
open(p,'w').write(s)
E
python $TMPDIR/ed.py && python tools/claims_check.py claims/hubner-2017.yaml paper/*.txt; grep -nE "—|rather" claims/hubner-2017.yaml; git status --short; python -c "
import yaml;d=yaml.safe_load(open('claims/hubner-2017.yaml'));print([type(x).__name__ for x in d['checks'][0]['changes']], d['checks'][0]['date'])"
```

Result: not kept, because it reads the paper's text.

**Agent**

**`claims/hubner-2017.yaml` is ready for an attempt (`ready: true`).** The checker's final result was `25 claims, 25 quotes, 1 statistical values, 0 problems`. It started at 23 claims, also with 0 problems.

I checked every claim against the text, viewed Figures 2 to 7 on the publisher's site, and recomputed the noise amplification factors and the Table 1 means. They match the expected values. I also recounted Figure 6 by script, and read the toolbox files and reference 22 behind the main method details.

**Changes**
- **Header:**
  - Figure 6 draws 62 columns, not 63, so counts from it cover 2418 characters.
  - The toolbox script cited for the 20 dB filter uses order 5, while the Methods say third order. The Methods are followed.
- **`homogeneity-bootstrap`:** the statement said the responses "are the same". It now says one of 26 tests found a significant difference.
- **`fig5c-mean-convergence`:** the jumps in frontal and central channels, from the same sentence of the paper, are now reported but not judged.
- **`fig6a-accuracy-after-ramp-up`:** the figure counts were slightly off. They are now 90.1% with 7 characters left out and 89.8% with 6. The claim that the figure settles "around 7" is removed. The expected 90.2% is unchanged.
- **`s11-low-snr`:** now says no explicit homogeneity violation was observed, which is all the paper says.
- **`fig7a-em-dichotomous`:** the reading with a bias term is marked best supported, because reference 22 adds one.
- **Added `s4-performs-well-despite-violation`:** S4 performed well despite the violation. The paper says this twice.
- **Added `fig7a-llp-and-em-lead-at-different-times`:** each algorithm leads in a different part of the experiment (Discussion and Conclusion).

**Still open (recorded in the file)**
- The paper does not say which character Figure 6 leaves out. A last character spelled correctly in nearly all sentences would fit both 84.5% and 90.2%.
- It does not say whether the bootstrapping t-test is paired, or which channels "all channels" means. All four combinations are run.
- It does not give the filter's attenuation and direction, or which classifier decodes each character online. The readings are named in the header.
- Where the paper judges by eye or in words, the limits are the registry's and are labelled so.

I did not check what the header says about the two Zenodo records. Nothing was committed or pushed.

## End of run

27 turns, 3 minutes, $1.25 at API prices, result: success.
