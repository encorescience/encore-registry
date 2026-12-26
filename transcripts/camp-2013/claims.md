# camp-2013 · claims · run 51919475156

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools
```

```
<persisted-output>
Output too large (90.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cffee99f-da8e-4ca1-85dd-27206adf3e24/tool-results/b6t9v3wjn.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*.txt; cat paper/*.txt | head -c 90000; grep -rl "695021" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,420p paper/*v1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 421,951p paper/*v1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -la paper claims tools
```

```
<persisted-output>
Output too large (52.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cffee99f-da8e-4ca1-85dd-27206adf3e24/tool-results/bopuc92i3.txt

Preview (first 2KB):
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl "695021" . --exclude-dir=.git | head; sed -n 1,80p tools/claims_check.py
```

```
grep: ./.ripgreprc: Permission denied
grep: ./scripts: Permission denied
grep: ./.bashrc: Permission denied
grep: ./.profile: Permission denied
grep: ./.gitconfig: Permission denied
grep: ./.mcp.json: Permission denied
grep: ./.vscode: Permission denied
grep: ./.bash_profile: Permission denied
grep: ./.zshrc: Permission denied
grep: ./.idea: Permission denied
grep: ./.zprofile: Permission denied
./targets/figshare.json
./paper/10.12688-f1000research.2-127.v1.txt
./paper/10.12688-f1000research.2-127.v1.pdf
./papers/datasets/camp-2013.yaml
./papers/match/figshare-695021.yaml
./papers/manifest.yaml
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 446,660p paper/*v1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 660,951p paper/*v1.txt | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 55,135p docs/protocol.md
```

```
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
variant. When more sources disagree (the Methods, the analysis code, the
stimulus software), the Methods come first, then the paper's analysis code,
then other software.

### 3. Write the claims file

Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
says which text was read (the version of record or a preprint version, and the
supplement), and describes the data the paper used: the subjects, sessions,
conditions and measured variables, as the paper reports them, so that the
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 135,198p docs/protocol.md; cat papers/datasets/camp-2013.yaml papers/match/figshare-695021.yaml; grep -n -A25 695021 targets/figshare.json papers/manifest.yaml; ls paper claims | head -50; ls schemas
```

```
(author, step 1.6), with every result shown. An outcome that rests on a
     choice the paper does not make is marked as resting on an assumption.
   - For a claim of absence ("no difference", "did not change"), the
     criterion names the test and threshold the paper used. The claim is
     reproduced when that test does not find the effect and not reproduced
     when it does; give the size of the effect either way. The rule for
     several readings does not apply: absence is judged on the paper's test
     alone, as written, even when the test mixes in a condition that does
     not belong (show the cleaner test as a variant).
   - If a criterion turns out unable to decide (two candidates tied), break
     the tie as the paper's methods or code imply, record it as a deviation,
     and show the other result.
   - `data`: what the paper's test of the finding uses, from the paper:
     `dataset` (the default: the data the paper describes recording),
     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
     4). Whether the dataset holds those data is the author's to find.
   - `depends_on`: the claims whose result this one uses, such as the cells
     another claim selects.
   - `datasets`: only when the paper is tested on more than one dataset (its
     `papers/datasets/<paper>.yaml` lists several): the folder names of the
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; sed -n 80,200p tools/claims_check.py
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 366 more lines not kept]
```

**Agent**

I'll read the table and figure pages in the PDF: the second "Antisynchrony (s), Synchrony (l)" heading in Table 1 looks mislabelled.

**Agent calls Read**

```json
{
 "file_path": "paper/10.12688-f1000research.2-127.v1.pdf",
 "pages": "7-13"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import fitz,os
d=fitz.open('paper/10.12688-f1000research.2-127.v1.pdf')
for i in (7,8,9,11,12):
  d[i].get_pixmap(dpi=130).save(os.environ['TMPDIR']+f'/p{i+1}.png')
"; echo $TMPDIR; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which mutool gs magick convert qpdf uv pip chromium google-chrome firefox; python3 -c "import pypdf" ; python3 -c "import pypdfium2"; python3 -c "import pdfplumber"; mkdir -p $TMPDIR/venv; python3 -m pip install --target $TMPDIR/venv pymupdf 2>&1 | tail -2
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/chromium
/usr/bin/google-chrome
/usr/bin/firefox
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'

Successfully installed flatbuffers-26.12.11 networkx-3.7 numpy-2.5.5 onnxruntime-1.32.0 packaging-26.4 protobuf-7.37.1 psutil-7.2.2 pymupdf-2.3 pymupdf-layout-2.3 pymupdf4llm-2.3 pyyaml-6.0.5 tabulate-0.10.0
```

**Agent calls Bash**

```bash
cd $TMPDIR && PYTHONPATH=$TMPDIR/venv python3 -c "
import pymupdf
d=pymupdf.open('paper/10.12688-f1000research.2-127.v1.pdf')
for i in (7,8,9,11,12):
  d[i].get_pixmap(dpi=130).save(f'/tmp/claude-1001/p{i+1}.png')
"; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p13.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/f.py <<'E'
import sys; sys.path.insert(0,'/tmp/claude-1001/venv')
import numpy as np, itertools, math
def rk(f,N=400):
    k=int(round(f*N)); r=np.empty(N); r[k:]=(N-k+1)/2; r[:k]=np.arange(N-k+1,N+1); return r
def rho(f,g):
    return np.corrcoef(rk(f),rk(g))[0,1]
gr=np.arange(0.01,1.0001,0.01)
R=np.corrcoef(np.array([rk(f) for f in gr]))
print('min rho over all fractions',R.min(), 'min with longest', R[-1].min())
T={'90127ri':(5,{(4,5):.18,(1,3):.3,(1,5):.36,(1,2):-.44,(2,5):-.71,(3,5):-.16,(2,4):-.58,(2,3):.08,(1,4):-.1,(3,4):-.33}),
'90120ri':(4,{(1,2):.31,(1,4):.36,(3,4):-.56,(2,3):-.59,(1,3):-.75,(2,4):-.006}),
'80108ri':(5,{(2,3):.54,(1,4):.42,(2,5):.56,(3,5):.28,(1,3):-.5,(4,5):-.47,(1,5):-.36,(2,4):-.65,(3,4):-.75,(1,2):-.48}),
'90122ri':(3,{(1,3):.11,(2,3):-.67,(1,2):-.12})}
rng=np.random.default_rng(0)
for n,(u,d) in T.items():
  best=(9,)
  for longest in range(u):
    for s in range(60):
      x=rng.integers(0,100,u); x[longest]=99
      cost=lambda x:max(abs(R[x[a-1],x[b-1]]-v) for (a,b),v in d.items())+sum((R[x[a-1],x[b-1]]-v)**2 for (a,b),v in d.items())
      c=cost(x);imp=True
      while imp:
        imp=False
        for i in range(u):
          if i==longest: continue
          for j in range(100):
            y=x.copy();y[i]=j;q=cost(y)
            if q<c-1e-12:c,x,imp=q,y,True
      if c<best[0]:best=(c,x.copy())
  x=best[1]
  print(n,'fractions',gr[x],'maxerr',max(abs(R[x[a-1],x[b-1]]-v) for (a,b),v in d.items()))
  print({k:(v,round(R[x[k[0]-1],x[k[1]-1]],2)) for k,v in d.items()})
# n implied by p (log10 p via large-t asymptotic)
def lp(r,n):
    v=n-2;t=abs(r)*math.sqrt(v/(1-r*r))
    # integrate t pdf tail on log scale
    x=t+np.linspace(0,1,20001)**2*60*max(1,t/10)
    g=-(v+1)/2*np.log1p(x*x/v); m=g[0]
    I=np.trapezoid(np.exp(g-m),x)
    c=math.lgamma((v+1)/2)-math.lgamma(v/2)-.5*math.log(v*math.pi)
    return (math.log(2)+c+m+math.log(I))/math.log(10)
def ninv(r,l):
    a,b=4,200000
    while b-a>1:
        m=(a+b)//2
        if lp(r,m)>l:a=m
        else:b=m
    return b
L=lambda m,e:math.log10(m)+e
S={'90127ri s':[(.18,L(8,-8)),(.3,L(2,-20)),(.36,L(1.6,-29)),(-.44,L(2.5,-44)),(-.71,L(9.6,-144)),(-.16,L(10,-7)),(-.58,L(5.2,-85)),(.08,-2),(-.1,L(3,-3)),(-.33,L(4.7,-25))],
'90120ri s':[(.31,L(6.9,-107)),(.36,L(3.16,-146))],
'80108ri s':[(.42,L(1.39,-237)),(.28,L(2.18,-101)),(-.47,L(1.17,-300)),(-.36,L(3.29,-168)),(-.48,L(2.9,-310))],
'90122ri s':[(.11,L(1.8,-3)),(-.67,L(2.2,-110)),(-.12,L(7.7,-4))],
'90127ble s':[(-.53,L(2.77,-293))],
'90127ri l':[(-.23,L(6,-3)),(-.57,L(4.2,-13)),(.56,L(1.5,-12)),(-.63,L(2.8,-16))],
'90120ri l':[(.78,L(4.5,-45)),(-.84,L(3.6,-56)),(-.72,L(4.68,-35)),(-.77,L(2.66,-43)),(.31,L(4.44,-6))],
'80108ri l':[(.18,L(2.5,-5)),(-.27,L(7,-11)),(-.54,L(8.28,-43)),(.56,L(7.1,-47)),(-.66,L(1.29,-68))],
'90122ri l':[(-.3,L(1.6,-10)),(.26,L(1.1,-8)),(.14,L(3,-3))],
'90127ble l':[(-.61,L(5.1,-26))],'90122bri l':[(-.23,L(5,-6))],'90127le l':[(-.1,L(3,-1))]}
for k,v in S.items(): print(k,[ninv(abs(r),l) for r,l in v])
E
python3 $TMPDIR/w/f.py
```

```
min rho over all fractions -0.7510133126567141 min with longest -0.7510133126567141
90127ri fractions [0.64 1.   0.81 0.13 0.45] maxerr 0.010023268702766597
{(4, 5): (0.18, np.float64(0.17)), (1, 3): (0.3, np.float64(0.31)), (1, 5): (0.36, np.float64(0.36)), (1, 2): (-0.44, np.float64(-0.44)), (2, 5): (-0.71, np.float64(-0.71)), (3, 5): (-0.16, np.float64(-0.15)), (2, 4): (-0.58, np.float64(-0.58)), (2, 3): (0.08, np.float64(0.07)), (1, 4): (-0.1, np.float64(-0.1)), (3, 4): (-0.33, np.float64(-0.32))}
90120ri fractions [0.38 0.14 1.   0.58] maxerr 0.0041847641200105645
{(1, 2): (0.31, np.float64(0.31)), (1, 4): (0.36, np.float64(0.36)), (3, 4): (-0.56, np.float64(-0.56)), (2, 3): (-0.59, np.float64(-0.59)), (1, 3): (-0.75, np.float64(-0.75)), (2, 4): (-0.006, np.float64(-0.01))}
80108ri fractions [0.89 0.17 0.31 1.   0.08] maxerr 0.018576227195836292
{(2, 3): (0.54, np.float64(0.53)), (1, 4): (0.42, np.float64(0.41)), (2, 5): (0.56, np.float64(0.58)), (3, 5): (0.28, np.float64(0.29)), (1, 3): (-0.5, np.float64(-0.5)), (4, 5): (-0.47, np.float64(-0.47)), (1, 5): (-0.36, np.float64(-0.36)), (2, 4): (-0.65, np.float64(-0.64)), (3, 4): (-0.75, np.float64(-0.75)), (1, 2): (-0.48, np.float64(-0.47))}
90122ri fractions [0.82 0.49 1.  ] maxerr 0.009236542197900183
{(1, 3): (0.11, np.float64(0.11)), (2, 3): (-0.67, np.float64(-0.68)), (1, 2): (-0.12, np.float64(-0.11))}
90127ri s [878, 913, 920, 910, 932, 926, 934, 1036, 879, 930]
90120ri s [4776, 4780]
80108ri s [5585, 5600, 5506, 5509, 5417]
90122ri s [803, 839, 783]
90127ble s [4065]
90127ri l [142, 137, 136, 135]
90120ri l [215, 207, 212, 215, 211]
80108ri l [542, 565, 549, 552, 539]
90122ri l [437, 470, 448]
90127ble l [242]
90122bri l [386]
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/gen.py <<'E'
import re,textwrap
T="""N90120ri u1u2 0.31 6.9e-107 0.78 4.5e-45
N80108ri u2u3 0.54 0 0.18 2.5e-05
N90127ri u4u5 0.18 8.0e-08 -0.23 0.006
N90127ri u1u3 0.3 2.0e-20 -0.57 4.2e-13
N90127ri u1u5 0.36 1.6e-29 -0.25 0.003
N90120ri u1u4 0.36 3.16e-146 -0.84 3.6e-56
N80108ri u1u4 0.42 1.39e-237 -0.27 7.0e-11
N80108ri u2u5 0.56 0 -0.18 1.6e-05
N80108ri u3u5 0.28 2.18e-101 -0.54 8.28e-43
N90127ri u1u2 -0.44 2.5e-44 0.56 1.5e-12
N90127ri u2u5 -0.71 9.6e-144 0.19 0.024
N90127ri u3u5 -0.16 1.0e-06 0.23 0.007
N90120ri u3u4 -0.56 0 0.31 4.44e-06
N80108ri u1u3 -0.5 0 0.18 2.64e-05
N80108ri u4u5 -0.47 1.17e-300 0.56 7.1e-47
N90127ble u1u2 -0.53 2.77e-293 -0.61 5.1e-26
N90127ri u2u4 -0.58 5.2e-85 -0.42 3.0e-07
N90122bri u1u2 -0.59 0 -0.23 5.0e-06
N90120ri u2u3 -0.59 0 -0.72 4.68e-35
N90120ri u1u3 -0.75 0 -0.42 2.3e-10
N80108ri u1u5 -0.36 3.29e-168 -0.45 3.66e-28
N80108ri u2u4 -0.65 0 -0.45 1.29e-28
N80108ri u3u4 -0.75 0 -0.66 1.29e-68
N90127ri u2u3 0.08 0.01 -0.63 2.8e-16
N90127ri u1u4 -0.1 0.003 -0.34 5.0e-05
N90120ri u2u4 -0.006 0.67 -0.77 2.66e-43
N90122ri u1u3 0.11 0.0018 -0.3 1.6e-10
N90127ri u3u4 -0.33 4.7e-25 0.07 0.45
N90127le u1u2 -0.75 0 -0.1 0.3
N90122ri u2u3 -0.67 2.2e-110 0.14 0.003
N80108ri u1u2 -0.48 2.9e-310 -0.1 0.019
N90122ri u1u2 -0.12 7.7e-04 0.26 1.1e-08""".splitlines()
T=[l.split() for l in T]; assert len(T)==32
def cls(v):
    v=float(v); return 0 if abs(v)<.15 else (1 if v>0 else -1)
from collections import Counter
print(Counter((cls(r[2]),cls(r[4])) for r in T), sum(float(r[2])<0 for r in T), sum(float(r[4])<0 for r in T))
def tab(which):
    i=2 if which=='s' else 4
    e="  expected:\n"; s="  statistics:\n"
    for r in T:
        tol=max(abs(float(r[i]))*.1,.01)
        e+=f"  - quantity: {r[0]} {r[1]}, Spearman's rho, {'unbinned' if which=='s' else '1 s bins'}\n    value: {r[i]}\n    tolerance: {tol:.3g}\n"
        s+=f"  - about: {r[0]} {r[1]}\n    test: Spearman's Rho\n    statistic: rho = {r[i]}\n    p: {r[i+1]}\n"
    return s+e
src=open('/tmp/claude-1001/w/body.txt').read()
src=src.replace('@@S\n',tab('s')).replace('@@L\n',tab('l'))
out=[]
for line in src.split('\n'):
    if line.startswith('  ') and len(line)>100 and not line.startswith('  - '):
        out+=textwrap.wrap(line,98,initial_indent='',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
    else: out.append(line)
open('claims/camp-2013.yaml','w').write('\n'.join(out))
E
cat > $TMPDIR/w/body.txt <<'E'
# Claims for de Camp (2013), F1000Research 2:127, doi:10.12688/f1000research.2-127.v1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The data were not looked at.
#
# Text read: the version of record, version 1 (PDF text, with pages 8, 9, 10, 12 and 13 viewed for
# Table 1 and Figures 5, 6, 7, 9, 10 and 11). The paper has no supplement and links no analysis code.
# It names two deposits: the Spike2 recordings (figshare 695021) and the confocal images (figshare
# 695020).
#
# Data the paper describes. Seven forager honeybees (Apis mellifera). Single-electrode intracellular
# recordings at the lateral margin of the alpha lobe, 20 000 Hz, Spike2 and CED Micro 1401, with
# Neurobiotin filling. Seven recordings of dye-coupled Protocerebro Calycal Tract (PCT) neurons are
# analysed, named by bee and hemisphere (ri right, le left). Units and total time from Figure 5:
#   A n90127ble 2 units, 238 s; B n90122bri 2 units, 381 s; C n90127le 2 units, 184 s;
#   D n90122ri 3 units, time not printed; E n90120ri 4 units, time not printed;
#   F n90127ri 5 units, 136 s; G n80108 (N80108ri in Table 1) 5 units, 546 s.
# An eighth recording is of one singly stained PCT neuron without calycal arborizations (Figures 2
# and 11). Stimuli: odours and light for 4 s, touch and sugar water on the antennae; the order in each
# recording is in the legend of Figure 5.
#
# Method shared by the claims (Methods, Spike sorting and statistics):
# - Filter: high pass 220 Hz, transition gap 150 Hz, "in most cases"; the legends of Figures 6 and 7
#   give 100 Hz and 50 for n90127le and n90127ri, which are to be used for those two. Which other
#   recordings depart from 220 Hz is not said.
# - Sorting: a continuous threshold and spike sorting in Spike2; only clusters separated in the 3D
#   space of a principal component analysis are units. Thresholds and templates are not given. The
#   paper's results are those of its own sorting, so sorted units stored with the recordings are used
#   where they exist. A new sorting follows the steps above and its result rests on an assumption.
# - Unit numbers: (a) the order of the stored unit codes, or (b) where that does not give the paper's
#   numbers, the rows of Figure 5 matched by their time course. Not by the correlations to be tested.
# - Long timescale (l): spike times in 1 s bins. The bin origin is not given; the start of the
#   recording is the standard choice.
# - Short timescale (s): "original (unbinned) spike times" of the two units. The paper does not say how
#   two lists of different length are paired. Readings:
#   (s1) the spike times of the recording's units as columns of one matrix, each padded at its end with
#        zeros to the length of the unit with the most spikes, and Spearman's Rho between columns;
#   (s2) presence or absence of a spike of each unit in bins of 1 ms, from the words "simultaneous
#        spiking on the millisecond timescale" (Methods).
#   Cutting both lists to equal length is not a reading: two increasing lists always give rho = 1.
#   Table 1 itself supports s1. The reader checked this from the printed numbers alone. Under s1 rho
#   depends only on the units' spike counts. One set of counts per recording gives all 29 printed values
#   of the four recordings with 3 to 5 units within 0.02; the lowest rho possible is -0.75, which is
#   the lowest printed (three times); and the printed p-values imply one sample size per recording
#   (about 920 for N90127ri, 4800 for N90120ri, 5500 for N80108ri, 800 for N90122ri), far below the
#   number of 1 ms bins. This is an inference of the reader, not a statement of the paper. s1 is
#   the reading the paper best supports; s2 is run and shown. If s1 is what was done, the short
#   timescale values measure differences in spike count and not simultaneous spiking, which the
#   notebook should say.
# - Classes in Table 1: "no tendency" is not defined. It is not significance, as pairs with p = 0.0018
#   are in it. In both columns every value up to 0.14 in size is "no tendency" and every value from 0.16
#   is a tendency, so a limit of 0.15 on the absolute value of rho reproduces the table.
# - Table 1 heads two rows "Antisynchrony (s), Synchrony (l)". The second (8 pairs) lists only
#   negative values on both scales, and the Results call them antisynchronous on both: a misprint.
# - Responses to stimuli are judged in the paper by eye from peri stimulus time histograms; no test,
#   window or threshold is given. The figures show 2 s before to 6 s after onset in 0.1 s bins, and
#   stimuli last 4 s (Methods), so the rate before is taken from -2 to 0 s. Readings of the rate during:
#   (r1) 0 to 4 s, the whole stimulus; (r2) the first 0.5 s, the phasic period the Introduction cites
#   from earlier work on these neurons.
#
# The proposal that gap junctions cause these patterns is the paper's interpretation and has no claim.
schema_version: 2
paper: doi:10.12688/f1000research.2-127.v1
claims:
- id: fig3-dye-coupling
  statement: Every successful Neurobiotin injection into PCT neurons stained a group of coupled cells, except for one anatomically exceptional PCT neuron with no arborizations in the calyces.
  source: Results, paragraph 1; Figures 2 and 3
  quote: Dye coupling of the recorded PCT neurons occurred in every successful Neurobiotin injection (Figure 3A–F, for examples) except one anatomically exceptional PCT neuron, with no arborizations in the calycal region of the mushroom body neuropile
  data: elsewhere
  where: figshare doi:10.6084/m9.figshare.695020 (confocal images)
  criterion: Judged on the confocal image stacks of the recorded bees. Reproduced when each injected brain shows more than one stained PCT soma or neurite, except the one neuron of Figure 2, which is stained alone. The paper gives no count of injections and no counting rule.
- id: fig8-gaba-colocalization
  statement: Most PCT neurons colocalize with GABA and GAD immunostaining; at least one intracellularly labelled cell was colocalized in four of five immunostained cases.
  source: Results, paragraph 3; Figure 8
  quote: Most PCT neurons can be colocalized with GABA and GAD 67GAD65 immunostaining, as seen in Figure 8 (at least one intracellulary labelled cell was colocalized within each immunostaining in four out of five cases
  data: elsewhere
  where: figshare doi:10.6084/m9.figshare.695020 (confocal images)
  expected:
  - quantity: immunostained cases with at least one colocalized labelled cell, of five
    value: 4
    tolerance: 0
  criterion: The count of cases must be exact, as 10% of it is less than one case. The paper gives no intensity threshold for colocalization, so the outcome rests on an assumption.
- id: fig5-multiple-units
  statement: Each single-electrode recording of dye-coupled PCT neurons contains several units with different spike shapes and amplitudes, 2 to 5 per recording and 23 in all.
  source: Results, paragraphs 1 and 3; Figure 5 and its legend
  quote: Multiple spike or spikelet shapes as well as antisynchronous activity patterns of these units were visible in all recorded, dye coupled units
  expected:
  - quantity: units in n90127ble
    value: 2
    tolerance: 0
  - quantity: units in n90122bri
    value: 2
    tolerance: 0
  - quantity: units in n90127le
    value: 2
    tolerance: 0
  - quantity: units in n90122ri
    value: 3
    tolerance: 0
  - quantity: units in n90120ri
    value: 4
    tolerance: 0
  - quantity: units in n90127ri
    value: 5
    tolerance: 0
  - quantity: units in n80108
    value: 5
    tolerance: 0
  - quantity: units in all dye-coupled recordings
    value: 23
    tolerance: 0
  criterion: Units as in the opening comment (Methods, Spike sorting and statistics). Counts must be exact, as 10% of each is less than one unit or, for the total, follows from the others. Reproduced when all seven recordings have the count of Figure 5; partially reproduced when all have at least two units but some counts differ. The text assigns the 23 units to "five" dye-coupled recordings, while Figure 5 shows seven whose units sum to 23; the seven are used.
- id: fig5-antisynchrony-every-recording
  statement: Antisynchronous activity between units is present in every recording of dye-coupled PCT neurons.
  source: Results, paragraph 1; Figure 5; Table 1
  quote: antisynchronous activity patterns of these units were visible in all recorded, dye coupled units
  criterion: Pairwise Spearman's Rho on both timescales, as in the opening comment. Antisynchrony is a negative coefficient (Results, paragraph 2) beyond the 0.15 limit read from Table 1. Reproduced when each of the seven recordings has at least one antisynchronous pair on at least one timescale; partially reproduced when four to six do. The paper says the effect can be seen by eye only on the 1 s scale (Methods), so the count on that scale alone is shown too; in Table 1 it is six of seven, N90127le having rho = -0.1 there. The short timescale is run under readings s1 and s2.
  depends_on:
  - fig5-multiple-units
- id: table1-long-timescale-rho
  statement: With spike times in 1 s bins, the pairwise Spearman correlations between units of a recording range from -0.84 to 0.78 with the values listed in Table 1, most of them negative.
  source: Table 1, values marked l
  inferred: The values are only in Table 1; no sentence of the paper states them.
@@L
  criterion: Spearman's Rho between the 1 s binned spike counts of each pair of units over the whole recording (Methods, Spike sorting and statistics; Figure 5). Tolerance is 10% of the value, and at least 0.01 as values are printed to two decimals. The bin origin is open; the start of the recording is used. Reproduced when all 32 values are within tolerance; partially reproduced when at least 17 of the 32 (more than half) are within tolerance. The number of pairs with the printed sign is reported either way.
  depends_on:
  - fig5-multiple-units
- id: table1-short-timescale-rho
  statement: With original, unbinned spike times, the pairwise Spearman correlations between units of a recording range from -0.75 to 0.56 with the values listed in Table 1.
  source: Table 1, values marked s
  inferred: The values are only in Table 1; no sentence of the paper states them.
@@S
  criterion: Spearman's Rho between the unbinned spike times of each pair of units (Methods, Spike sorting and statistics). How lists of different length are paired is open; the readings are s1 (columns padded with zeros to the longest unit of the recording) and s2 (presence in 1 ms bins), as in the opening comment, which gives the evidence in Table 1 for s1. Tolerance is 10% of the value, and at least 0.01 as values are printed to two decimals. Under a reading, reproduced when all 32 values are within tolerance and partially reproduced when at least 17 of the 32 (more than half) are. If s1 and s2 differ, s1 is adopted as an assumption.
  depends_on:
  - fig5-multiple-units
- id: table1-short-antisynchrony-rule
  statement: On the short timescale a negative correlation between units is the rule; 18 of the 32 pairs in Table 1 are antisynchronous there, and 9 are synchronous.
  source: Methods, Spike sorting and statistics; Table 1
  quote: A negative coefficient of correlation on the short timescale is the rule
  expected:
  - quantity: pairs classed as antisynchronous on the short timescale, of 32
    value: 18
    tolerance: 1.8
  - quantity: pairs classed as synchronous on the short timescale, of 32
    value: 9
    tolerance: 0.9
  criterion: Classes with the 0.15 limit read from Table 1. The counts are sums over its rows (6, 8 and 4; 2 and 7). Reproduced when both counts are within tolerance; partially reproduced when only the majority holds (more than 16 of the 32 coefficients negative; 21 in Table 1). Run under readings s1 and s2; if they differ, s1 is adopted as an assumption.
  depends_on:
  - table1-short-timescale-rho
- id: table1-antisynchrony-both-most-frequent
  statement: Antisynchrony on both the short and the 1 s timescale is the most frequent pattern among unit pairs, found in eight pairs.
  source: Results, paragraph 2; Table 1, fourth row
  quote: Antisynchrony (negative coefficient of correlation) on both timescales occurred the most often (eight unit pairs)
  expected:
  - quantity: unit pairs antisynchronous on both timescales, of 32
    value: 8
    tolerance: 0.8
  criterion: Each pair is classed on each timescale with the 0.15 limit read from Table 1, and the pairs in each of the table's seven combinations are counted. Reproduced when eight pairs are antisynchronous on both and no other combination has as many; partially reproduced when it is the most frequent with another count. The Results also give eight pairs with antisynchrony on one scale and no trend on the other, which Table 1 splits into two rows of four; they are compared as the table splits them. Run under readings s1 and s2; if they differ, s1 is adopted as an assumption.
  depends_on:
  - table1-long-timescale-rho
  - table1-short-timescale-rho
- id: table1-opposite-signs
  statement: Many unit pairs change sign between timescales; seven are synchronous on the short and antisynchronous on the 1 s timescale, and six are the reverse.
  source: Results, paragraph 2; Table 1, second and third rows
  quote: Seven unit pairs are synchronous (positive coefficient of correlation) on the short timescale (original spike times) but antisynchronous on the larger timescale (1 s bins) ... Antisynchrony on the short but synchrony on the large time scale occurred in six cases
  expected:
  - quantity: unit pairs synchronous (s) and antisynchronous (l), of 32
    value: 7
    tolerance: 0.7
  - quantity: unit pairs antisynchronous (s) and synchronous (l), of 32
    value: 6
    tolerance: 0.6
  criterion: Classes and counts as in table1-antisynchrony-both-most-frequent. Reproduced when both counts match; partially reproduced when one does. Run under readings s1 and s2; if they differ, s1 is adopted as an assumption.
  depends_on:
  - table1-long-timescale-rho
  - table1-short-timescale-rho
- id: table1-one-timescale-only
  statement: Eight unit pairs are antisynchronous on one timescale with no trend on the other (four on each), and one is synchronous on the 1 s timescale only.
  source: Results, paragraph 2; Table 1, last three rows
  quote: In eight cases, antisynchronous spiking for the short or long time scale is observed without a trend on the other timescale ... In one case synchrony on the longer time scale occurred with no tendency for the short time scale
  expected:
  - quantity: unit pairs with no tendency (s) and antisynchrony (l), of 32
    value: 4
    tolerance: 0.4
  - quantity: unit pairs with antisynchrony (s) and no tendency (l), of 32
    value: 4
    tolerance: 0.4
  - quantity: unit pairs with no tendency (s) and synchrony (l), of 32
    value: 1
    tolerance: 0.1
  criterion: Classes and counts as in table1-antisynchrony-both-most-frequent. Reproduced when all three counts match; partially reproduced when one or two do. Run under readings s1 and s2; if they differ, s1 is adopted as an assumption.
  depends_on:
  - table1-long-timescale-rho
  - table1-short-timescale-rho
- id: table1-synchrony-both-rare
  statement: Synchrony on both timescales is rare, found in two unit pairs.
  source: Results, paragraph 2; Table 1, first row
  quote: In two cases, synchronous unit pairs were observed on both the short and the longer timescale
  expected:
  - quantity: unit pairs synchronous on both timescales, of 32
    value: 2
    tolerance: 0.2
  criterion: Classes and counts as in table1-antisynchrony-both-most-frequent. Reproduced when the count matches. Run under readings s1 and s2; if they differ, s1 is adopted as an assumption.
  depends_on:
  - table1-long-timescale-rho
  - table1-short-timescale-rho
- id: fig6-7-11-spikelet-amplitude
  statement: Spikes in dye-coupled PCT neurons are small (about 10 mV, called spikelets), and much smaller than the spikes of the singly stained PCT neuron.
  source: Results, paragraph 1; Figures 6C, 7F and 11C and the legend of Figure 11
  quote: In comparison to the single stained PCT neuron, mentioned beforehand, the spike amplitudes of dye-coupled PCT neurons were ... low (about 10 mV, Figures 6, 7) and therefore called “spikelets”
  criterion: Amplitude is not defined. The figures show it on the unfiltered recording (black traces of Figures 6C, 7F and 11C), so it is the peak minus the baseline just before the spike on that trace, as the median over the spikes of a unit; peak to trough is the second reading. "About 10 mV" can be read as (a) the typical value over the units of n90127le and n90127ri, the recordings cited, within 9 to 11 mV, or (b) an order of size, as Figure 6C with its 2 mV scale bar shows spikelets below 10 mV. Reproduced when every dye-coupled unit has a smaller amplitude than the singly stained neuron and (a) or (b) holds, with (b) met when no dye-coupled unit's median exceeds 20 mV, a limit the paper does not give and so an assumption. Without the recording of the singly stained neuron only the 10 mV part can be tested, and at most partially reproduced. The amplifier gain is not stated in the paper; amplitudes need the calibration stored with the recordings, checked against the scale bars.
  depends_on:
  - fig5-multiple-units
- id: fig11-single-neuron-one-unit
  statement: The singly stained PCT neuron, sorted in the same way, yields one neuronal unit with uniform spikes; the second sorted unit is noise from cell penetration at the beginning of the recording.
  source: Results, last paragraph; Figure 11 and its legend
  quote: The spike sorting revealed two well separated units (Figure 11A). The blue unit occurs only at the very beginning of the recording, due to tickle induced noise, which is confirmed by a principal component analysis
  criterion: The recording of the singly stained neuron, filtered and sorted as in the opening comment. Reproduced when it has one unit that fires through the recording, and any other unit is confined to its beginning. The end of "the very beginning" is not given; Figure 11A shows the blue unit mainly in the first 50 s, with some events near 130 s, of about 650 s, so its events are to lie within the first 150 s.
- id: fig6-no-odour-response
  statement: Neither unit of the left-hemisphere recording of bee n90127 responds clearly to linalool, alone or with white light.
  source: Results, paragraph 4; Figure 6A and 6B and legend
  quote: Neither unit1 (panel A) nor unit2 (panel B) show clear alterations in the spike rate due to the stimulation
  criterion: A claim of absence for which the paper names no test; it is judged by eye from the histograms over five trials (three linalool, two linalool with white light), -2 to 6 s in 0.1 s bins. The histograms are drawn for both units. As an assumption, reproduced when, for both units, the mean rate during the stimulus lies within the range of the five single-trial rates before it (-2 to 0 s), under both r1 (0 to 4 s) and r2 (0 to 0.5 s); not reproduced when either unit falls outside under both. The change in rate is reported either way.
  depends_on:
  - fig5-multiple-units
- id: fig6-unit2-rate-increases
  statement: Unit 2 of the left-hemisphere recording of bee n90127 raises its spontaneous spike rate continuously over the five stimulation trials.
  source: Results, paragraph 4; Figure 6B
  quote: Unit2 in panel B increases its spontaneous spike rate continuously over stimulation trials
  criterion: The spontaneous rate of each trial is that in the 2 s before stimulus onset, the span shown in Figure 6B. Reproduced when it rises from each trial to the next over the five trials; partially reproduced when trial 5 exceeds trial 1 without a rise at every step. The paper names no test. The 1 s binned rate over the recording (Figure 5C) is shown as well.
  depends_on:
  - fig5-multiple-units
- id: fig7-units-respond-differently
  statement: Of the five units in the right hemisphere of bee n90127, units 1, 2 and 5 raise their firing rate during linalool, unit 3 lowers it, and unit 4 does not respond.
  source: Results, paragraph 5; Figure 7A to 7E and legend
  quote: Unit1 (Figure 7A), unit2 (Figure 7B) and unit5 (Figure 7E) increased their firing rate during the odor stimulation (5× linalool) ... The response of unit3 to linalool stimulation is seen as a decrease in spike rate ... Unit4 did not respond to the odor presentations
  criterion: Rate during the stimulus minus rate from -2 to 0 s, averaged over the five linalool trials, under r1 (0 to 4 s) and r2 (0 to 0.5 s). Reproduced when, under one reading, the change is positive for units 1, 2 and 5 and negative for unit 3, and unit 4 has no spikes during the stimulus; partially reproduced when three or four of the five units behave as stated. Unit 4 is judged on absence of spikes because the paper contradicts itself ("did not respond", then "Unit4 activity decreases after the onset") and Figure 7D shows spikes only before onset, in one trial. The paper names no test.
  depends_on:
  - fig5-multiple-units
- id: fig7-response-trends-over-trials
  statement: Over the five linalool trials in the right hemisphere of bee n90127, the response of unit 1 weakens, that of unit 2 stays about constant, and that of unit 5 grows.
  source: Results, paragraph 5; Figure 7A, 7B and 7E and legend
  quote: The unit1 response, with a phasic and a tonic component, decreases from trial 1–5 (Figure 7A). Unit2 also had a phasic and tonic component but the response strength was more or less constant along trials with an additional peak in spike rate for the offset of stimulation (Figure 7B). Unit5’s response increased in strength from trial 1-5 and is purely phasic
  criterion: Response strength per trial is not defined; the readings are the spike rate during the stimulus, and that rate minus the rate from -2 to 0 s, each under r1 (0 to 4 s) and r2 (0 to 0.5 s). The trend is the slope of a line through the five trials relative to the unit's mean response. Reproduced when, under one reading, the slope is negative for unit 1 and positive for unit 5, and that of unit 2 is smaller in size than both; partially reproduced when only the signs for units 1 and 5 hold. The paper names no test or trend measure, so the outcome rests on an assumption. The peak of unit 2 after offset (4 to 5 s in Figure 7B) is reported.
  depends_on:
  - fig7-units-respond-differently
- id: fig7c-unit3-suppression
  statement: The linalool-evoked decrease of unit 3 becomes more pronounced from trial 1 to 5 because its spontaneous rate around the stimulus rises, and it is silent during the first 2 s of the odour.
  source: Results, paragraph 5; Figure 7C and legend
  quote: This becomes more pronounced from trial 1–5, because the spontaneous spike rate before and after the stimulation increases (Figure 7C) ... Unit3 activity increases from trials 1–5, but no spikes occur during the first 2 seconds of linalool stimulation
  criterion: Per trial, the rate from -2 to 0 s and from 4 to 6 s (the spans before and after the 4 s stimulus in Figure 7C), and the rate from 0 to 2 s. Reproduced when the rate outside the stimulus is higher in trial 5 than in trial 1 with a positive slope over the five trials, and the 0 to 2 s rate is near zero; partially reproduced when one of the two holds. "No spikes" can be read (a) strictly, or (b) as after the response latency, since Figure 7C itself shows spikes up to about 0.5 s and a few between 1 and 1.5 s; (b) is met when the 0.5 to 2 s rate is below 10% of the rate from -2 to 0 s, a limit that is an assumption.
  depends_on:
  - fig7-units-respond-differently
- id: fig9-antagonistic-linalool
  statement: The two units in the left hemisphere of bee n90127b respond to linalool in opposite directions.
  source: Results, paragraph 4; Figure 9 and legend
  quote: The two units in Figure 9 are responding antagonistically towards the presentation of linalool and octanone ... A decrease in the firing rate of unit2 to linalool stimulation (the first 4 trials) is accompanied by an increase in unit1
  criterion: Rate during the stimulus minus rate from -2 to 0 s, averaged over the four linalool trials, under r1 (0 to 4 s) and r2 (0 to 0.5 s). Reproduced when, under one reading, unit 1 increases and unit 2 decreases, as the legend says; partially reproduced when the signs are opposite the other way round, which fits "antagonistically" but not the legend. The histogram of unit 2 over all trials (Figure 9B) shows a strong increase after onset, so the direction in the legend may be in error or the unit numbers exchanged; both unit orders are shown. The paper names no test.
  depends_on:
  - fig5-multiple-units
- id: fig9-other-odours
  statement: In the same two units of bee n90127b, both decrease their rate to heptanal and both change in a similar way to hexanol; for octanone the paper describes the responses both as antagonistic and as similar.
  source: Results, paragraph 4; legend of Figure 9
  quote: In the case of heptanal presentation, both units decrease their spike rate ... Interestingly both units change their firing rate in a similar way in response to octanone and hexanol stimulation
  criterion: Changes in rate as in fig9-antagonistic-linalool, for two octanone, two heptanal and one hexanol trials. Reproduced when, under r1 or r2, both units decrease to heptanal and change with the same sign to hexanol; partially reproduced when one of the two holds. The octanone result is reported and not judged, because the Results say antagonistic and the legend says similar. The legend also says unit 1 was silent during the hexanol trial; if it has no spikes from -2 to 6 s, hexanol cannot be judged and the claim rests on heptanal.
  depends_on:
  - fig5-multiple-units
- id: fig9-unit2-lower-baseline-higher-peak
  statement: Unit 2 of bee n90127b has a lower baseline firing rate than unit 1 and reaches higher peak rates on stimulation.
  source: Legend of Figure 9
  quote: Unit2 (B) has a lower baseline firing rate and reaches higher peak spike rates due to stimulation
  criterion: From the histograms over all odour trials, -2 to 6 s in 0.1 s bins as in Figure 9. Baseline is the mean rate from -2 to 0 s and peak the highest bin from 0 to 4 s. Reproduced when unit 2 has the lower baseline and the higher peak; partially reproduced when one holds.
  depends_on:
  - fig5-multiple-units
- id: fig10-unit2-multisensory
  statement: Unit 2 of bee n90122b is multisensory, responding to light, sugar, odour and tactile stimuli.
  source: Results, paragraph 6; Figure 10B and legend
  quote: Unit2 (B) spike rate increases over trials, responding to light, sugar, odor and tactile stimuli
  criterion: Traces 1 to 18 in the order of the legend, grouped as sugar water (1 to 3), touch (4), odour (5 to 13), odour with light (14 and 15, shown apart) and light (16 to 18 as the legend counts them, though it names only two light trials, so the list has 17 stimuli; the group is the trials with light alone). Rate during the stimulus minus rate from -2 to 0 s, averaged within a group, under r1 (0 to 4 s) and r2 (0 to 0.5 s); the legend notes variable latencies. Reproduced when, under one reading, the rate rises in all four groups; partially reproduced when it rises in two or three. The paper names no test, and touch has one trial.
  depends_on:
  - fig5-multiple-units
- id: fig10-unit1-first-sugar-only
  statement: Unit 1 of bee n90122b responds only to the first sugar water stimulation of the ipsilateral antenna and fires very sparsely afterwards.
  source: Results, paragraph 6; Figure 10A and legend
  quote: Unit1 (A) is responding to the first ipsiantennal stimulation with sugar water. Subsequent unit1 spikes are very sparse
  criterion: Spikes of unit 1 from -2 to 6 s around each stimulus. Reproduced when its rate rises from before (-2 to 0 s) to during the first sugar stimulus, under r1 (0 to 4 s) or r2 (0 to 0.5 s), and the first trial has more spikes than any later one; partially reproduced when one holds. "Very sparse" is given no number; the rate in later trials is reported. Figure 10A also shows spikes before onset in the second trial. The end of the recording, where Figure 5B shows unit 1 firing at a high rate, lies outside the trials and is reported.
  depends_on:
  - fig5-multiple-units
- id: fig10-opposite-rate-trends
  statement: Over the recording of bee n90122b the activity of the two units changes in opposite directions, one rising over trials while the other falls.
  source: Results, paragraph 6; Figure 10 and legend
  quote: Spontaneous activity as well as response to stimuli increased in unit1 but decreased in unit2
  criterion: Per trial, the rate from -2 to 0 s (spontaneous) and from 0 to 4 s (stimulus), and the slope of each over the trials. The paper contradicts itself on which unit rises. The Results say unit 1, while the legend of Figure 10 says the rate of unit 2 increases over trials and later unit 1 spikes are sparse, and Figures 5B and 10 show that. The readings are (a) unit 1 rises and unit 2 falls, and (b) unit 2 rises and unit 1 falls. Reproduced when both rates have slopes of opposite sign in the two units under (a) or (b), and the notes say which; partially reproduced when only one of the two rates does. The paper names no test.
  depends_on:
  - fig5-multiple-units
- id: fig9-10-oscillatory-activity
  statement: PCT units show oscillatory spiking after sensory stimulation, as in the second linalool trial of unit 2 of bee n90127b and in bee n90122b.
  source: Legends of Figures 9 and 10
  quote: Oscillatory response characteristics are seen in panel B, unit2, second trace, after linalool presentation. The oscillatory pattern is characterized by undulatory spiking activity after one sensory stimulation (raster plots) ... Oscillatory activity patterns are visible as well as variable latencies
  criterion: The paper judges this by eye from raster plots and gives no frequency, measure or test, and its text allows no particular one. The raster of the named trial and those of Figure 10 are to be drawn from -2 to 6 s. No outcome can be decided from the paper's methods, so the claim is one for methods_underspecified unless the author finds a defensible measure and marks it as an assumption.
  depends_on:
  - fig5-multiple-units
E
python3 $TMPDIR/w/gen.py && python tools/claims_check.py claims/camp-2013.yaml paper/10.12688-f1000research.2-127.v1.txt; grep -nE '—|\brather\b' claims/camp-2013.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/Results, paragraph 6; Figure 10/Results, paragraph 5 (its end, page 10); Figure 10/' $TMPDIR/w/body.txt && python3 $TMPDIR/w/gen.py && python tools/claims_check.py claims/camp-2013.yaml paper/10.12688-f1000research.2-127.v1.txt; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/camp-2013.yaml'))['claims']
print(len(d),*(sum(k in c for c in d) for k in('quote','inferred','statistics','expected','criterion')))
print([type(s['p']) for c in d for s in c.get('statistics',[]) if not isinstance(s['p'],(int,float))])
ids={c['id'] for c in d};print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
sed -n 85,135p claims/camp-2013.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/camp-2013.yaml` is written and passes the quote checker with 0 problems. Nothing was committed.

**Text read:** the version of record, version 1 (15 May 2013), full text with Methods. I viewed the PDF for Table 1 and Figures 5, 6, 7, 9, 10 and 11. The paper has no supplement and links no analysis code.

**Counts**

| | Claims |
|---|---|
| Total | 25 |
| With quotes | 23 |
| Marked `inferred` (the two sets of Table 1 values) | 2 |
| With statistics (32 correlation p-values each) | 2 |
| With expected values | 9 |
| With criteria | 25 |

Two claims, on dye coupling and GABA staining, rest on the confocal images in figshare 695020 and are marked `elsewhere`.

**Details the paper leaves open, and the readings named**
- **Unbinned Spearman correlation:** the paper does not say how spike lists of different length are paired.
  - s1: spike-time columns padded with zeros to the longest unit.
  - s2: spike presence in 1 ms bins.
  - From the printed numbers alone, s1 fits all 29 values in the recordings with 3 to 5 units to within 0.02, so it is preferred. This is my inference, not the paper's statement. If s1 is right, these values reflect differences in spike count, not simultaneous spiking.
- **"No tendency" class:** no limit is given. A limit of 0.15 on the size of rho reproduces the table.
- **Spike sorting:** thresholds are not given, and the filter is 220 Hz only "in most cases". Stored units come first; a new sorting rests on an assumption.
- **Unit numbering:** either the stored code order or a match to the rows of Figure 5.
- **Stimulus responses:** these were judged by eye, with no test. The rate is read over 0 to 4 s or 0 to 0.5 s, against the 2 s before onset.
- **Response strength and spikelet amplitude:** neither is defined; the readings are in the criteria.
- **Numeric limits:** a few limits the paper does not give are marked as assumptions. The limits for partial reproduction are also my choice, and most are not marked.
- **Oscillatory activity:** no measure is given, so this claim is likely `methods_underspecified`.

**Contradictions in the paper, noted in the file**
- Table 1's second "Antisynchrony (s), Synchrony (l)" row lists pairs that are antisynchronous on both timescales.
- The text says 23 units came from five recordings; Figure 5 shows seven.
- Text, legend and figure disagree on the odour responses in Figure 9 and on which unit's rate rises in Figure 10.
- The Figure 10 legend says 18 traces but lists 17 stimuli.

**Missing from the paper:** the amplifier gain, the number of injections, and the total time of two recordings (n90122ri and n90120ri).

**Exposure to the dataset:** a search of the repository's own metadata showed me the archive listing for 695021, with two file names and their sizes. I opened no data and used neither in the claims.

## End of run

25 turns, 4 minutes, $1.38 at API prices, result: success.
