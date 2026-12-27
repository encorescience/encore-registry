# baier-2025 · claims · run 52139784593

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; cat tools/claims_check.py
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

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
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper; ls claims | wc -l; wc paper/*.txt; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-025-09241-2.txt",
 "limit": 110,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls papers papers/datasets | head -20; cat papers/datasets/baier-2025.yaml; grep -rl "q2bvq83xc" --include=* . | head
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
[... 381 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-025-09241-2.txt",
 "offset": 110,
 "limit": 200,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-q2bvq83xc.yaml; grep -n -A12 q2bvq83xc targets/dryad.json | cut -c1-3000
```

```
# Whether each paper Dryad:q2bvq83xc names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: q2bvq83xc
date: '2026-12-27'
papers:
- doi: 10.1038/s41586-025-09241-2
  relation: primary_article
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names Dryad:q2bvq83xc and no other dataset.
6542:   "id": "q2bvq83xc",
6543-   "name": "The neural basis of species-specific defensive behaviour in Peromyscus mice",
6544:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.q2bvq83xc",
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 309,420p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 420,535p paper/*.txt | cut -c1-6000; which pdftotext; ls -la paper
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper has the main text and Methods in full. I'm now reading the end of the Methods, the Extended Data legends and the supplement.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-025-09241-2.txt",
 "offset": 322,
 "limit": 100,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR>=422 && !seen[$0]++' paper/*.txt | cut -c1-1500 | head -c 24000; which pdftotext
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 311,322p paper/*.txt; for i in 3 4 5 6; do grep -m1 "^Extended Data Fig. $i " paper/*.txt; echo; done | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for i in 7 8 9 10; do grep -m1 "^Extended Data Fig. $i " paper/*.txt; echo; done; grep -n -i -E "^## (data|code) avail|github|zenodo|dryad|figshare|osf.io" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext mutool; python -c "import pypdf" ; python -c "import fitz"; grep -a -c "/Type */Page[^s]" paper/*.supp.pdf
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper's code sits inside the Dryad deposit itself, which I've been told not to open. I'll see how earlier claims files handled that, and check the supplement PDF.

**Agent calls Bash**

```bash
grep -n -i -E "code.{0,120}(dryad|zenodo|deposit|dataset's files|not (read|opened))" claims/*.yaml | grep -i "yaml:[0-9]*:#" | head -40; cat papers/triage.yaml | grep -n -B2 -A8 q2bvq83xc
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-025-09241-2.supp.pdf",
 "pages": "1-6"
}
```

Result: not kept, because it reads the paper's text.

```
claims/allen-2026.yaml:16:# bioinformatics code and "custom scripts, if any" are in the Dryad deposit itself, which the
claims/alonso-2020.yaml:14:# Code. The paper's only deposit is the dataset itself. Its Data availability says "Code and
claims/anderson-2025.yaml:20:# code reads the lab's raw files and not the NWB files; the raw files are at Zenodo
claims/anderson-2025.yaml:38:# 3B are in none of its scripts. The tracking code and ZebraTrack were not read.
claims/andreassen-2022.yaml:18:# Code read: none. The R code for the statistical analyses and figures is deposited in the same
claims/atanas-2023.yaml:22:# target from them, and where one is mentioned it is said to be the code's. The dataset's files
claims/baker-2024.yaml:18:# experimentcode/ holds the Matlab stimulus programs (not read in detail). No data file was opened.
claims/bech-2026.yaml:32:# pre-computed from the NWB files; the code that made them is the NWB converter, not read.
claims/beinlich-2024.yaml:18:# Code read. The paper's Matlab routines, Zenodo doi:10.5281/zenodo.10629901
claims/bellet-2021.yaml:12:# Code read: github.com/mebellet/PFCSequenceModels, tag v1.2 (commit a799d3e), which Zenodo record
claims/berg-2018.yaml:11:# Code: NOT read. The paper links one source, "Matlab code for model fitting and simulations", in
claims/blackwell-2020.yaml:13:# Code: the Methods and Data availability say the spike data and code are both in the Dryad record.
claims/bonnevie-2013.yaml:13:# (Almog et al.); it is not this paper's code and was not read. Every method below is from the
claims/boran-2019.yaml:29:# method below is settled by code. The dandiset's related resources name the GIN deposit as
claims/bullock-2026.yaml:47:#   became a rate (kernel or bin) is open; the code reads rates computed elsewhere. A deposited
claims/chan-2024.yaml:15:# Code read: the paper cites custom code at Zenodo doi:10.5281/zenodo.8411927, the release of
claims/chandak-2023.yaml:16:# Code read. None. The Code availability statem
[... 34 more lines not kept]
```

**Agent**

Earlier files left code inside the dataset unread, so I'll do the same and record it. There's no PDF renderer here, so I'll extract the supplement's text directly.

**Agent calls Bash**

```bash
cat > $TMPDIR/x.py <<'E'
import re,zlib,sys
d=open(sys.argv[1],'rb').read()
print(len(d))
S=[]
for m in re.finditer(rb'stream\r?\n',d):
    e=d.find(b'endstream',m.end())
    try: S.append(zlib.decompressobj().decompress(d[m.end():e]))
    except Exception: pass
allt=b'\n'.join(S)
print(len(S), set(re.findall(rb'/Subtype */(\w+)',d+allt)))
print(re.findall(rb'/Title *\(([^)]{0,200})',d+allt)[:10], re.findall(rb'/Count (\d+)',d+allt)[:5])
cm={}
for s in S:
    if b'beginbfchar' in s or b'beginbfrange' in s:
        for b in re.findall(rb'beginbfchar(.*?)endbfchar',s,re.S):
            for a,c in re.findall(rb'<(\w+)>\s*<(\w+)>',b):
                cm.setdefault(int(a,16),bytes.fromhex(c.decode()).decode('utf-16-be','ignore'))
        for b in re.findall(rb'beginbfrange(.*?)endbfrange',s,re.S):
            for a,z,c in re.findall(rb'<(\w+)>\s*<(\w+)>\s*<(\w+)>',b):
                for i in range(int(a,16),int(z,16)+1): cm.setdefault(i,chr(int(c,16)+i-int(a,16)) if len(c)<=4 else '?')
def dec(t):
    if t[:1]==b'(':
        return re.sub(rb'\\([()\\])',rb'\1',t[1:-1]).decode('latin-1')
    h=re.sub(rb'\s',b'',t[1:-1]).decode()
    return ''.join(cm.get(int(h[i:i+4],16),'?') for i in range(0,len(h),4)) if h else ''
for s in S:
    if b'BT' not in s or b'Tf' not in s: continue
    out=''
    for m in re.finditer(rb'\[((?:\((?:\\.|[^\\)])*\)|<[^>]*>|[^\]])*)\]\s*TJ|(\((?:\\.|[^\\)])*\)|<[0-9A-Fa-f\s]+>)\s*Tj|(T\*|Td|TD|Tm)\b',s):
        if m.group(3): out+=' ' if not out.endswith(' ') else ''
        else: out+=''.join(dec(t) for t in re.findall(rb'\((?:\\.|[^\\)])*\)|<[0-9A-Fa-f\s]+>',m.group(0)))
    print('=====');print(out)
E
python -I $TMPDIR/x.py paper/*.supp.pdf > $TMPDIR/s.txt; wc $TMPDIR/s.txt; head -c 25000 $TMPDIR/s.txt | tr -cd '\11\12\40-\176'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 10,45p claims/gaucher-2020.yaml; sed -n 10,25p claims/duvelle-2021.yaml; sed -n 8,30p claims/andreassen-2022.yaml
```

```
# Supplement read: "Supplementary statistics for t-tests and ANOVAs described in the main figures",
# called "the supplement" below. It was not under paper/; it was fetched from eLife
# (https://cdn.elifesciences.org/articles/53462/elife-53462-supp1-v2.docx, sha256
# 6c96c03bd53746e26e3eb0d504a31a3d9a5450008e659c19025f2c0a022e7520). It gives means, SDs, ns and
# effect sizes for Figures 2C to 2E, 3A, 3B, 4C and 5D to 5F. Every quote is from the main text.
#
# Code: not read. The paper says its Matlab scripts are on Dryad, inside the dataset itself, and the
# reader may not open the dataset's files. No other repository is named for the analysis. Details
# listed as open below may be settled by those scripts; where they are, the author follows them
# where the Methods are silent, and says so.
# What the reader saw of the dataset: its title, and part of the registry's own listing of its file
# names and sizes (targets/dryad.json), printed by a metadata search. No file was opened.
#
# The data the paper used.
# - Ferret two-photon imaging: 8 female ferrets, right A1, GCaMP6m or GCaMP6f (4 ferrets each), 32
#   imaging fields of 200 x 200 to 300 x 300 um, 3604 neurons, layers 2/3 (176 +- 26.83 um deep),
#   ketamine and medetomidine anesthesia, about 30 frames per s. Pure tones at 0.25 octave spacing,
#   30, 50, 70 and 90 dB SPL, 10 to 20 repetitions. Table 1 gives, per ferret, the duration (100 ms
#   for ferrets 1, 3 and 4, else 500 ms), the repetitions, the interval and the frequency range.
# - Mouse two-photon imaging: 11 female C57BL/6J mice, GCaMP6m, 42 fields, 1962 neurons (Methods) or
[... 55 more lines not kept]
```

**Agent**

The supplement is three scanned pages, so I'll pull the images out and read them.

**Agent calls Bash**

```bash
cat > $TMPDIR/im.py <<'E'
import re,sys,os,zlib
d=open(sys.argv[1],'rb').read(); n=0
for m in re.finditer(rb'<<((?:(?!endobj).){0,800}?/Subtype */Image(?:(?!endobj).){0,800}?)>>\s*stream\r?\n',d,re.S):
    h=m.group(1); print(h[:400])
    e=d.find(b'endstream',m.end()); b=d[m.end():e]
    if b'DCTDecode' in h: ext='jpg'
    else: ext='bin'
    open(f"{os.environ['TMPDIR']}/p{n}.{ext}",'wb').write(b); n+=1
E
python -I $TMPDIR/im.py paper/*.supp.pdf; ls -la $TMPDIR; python -c "import PIL; print('PIL')"; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ob.py <<'E'
import re,sys,zlib
d=open(sys.argv[1],'rb').read()
print(d[:20]); 
for m in re.finditer(rb'(\d+) 0 obj(.{0,300})',d,re.S):
    print(m.start(),m.group(1),re.sub(rb'[^\x20-\x7e]+',b' ',m.group(2))[:220])
for m in re.finditer(rb'stream\r?\n',d):
    if d[m.start()-3:m.start()]==b'end': continue
    e=d.find(b'endstream',m.end())
    try: s=zlib.decompress(d[m.end():e]); print('S',m.start(),e-m.end(),len(s),s[:700] if len(s)<300000 else '')
    except Exception as x: print('S',m.start(),e-m.end(),x)
print(d[-600:])
E
python -I $TMPDIR/ob.py paper/*.supp.pdf | cut -c1-900 | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which gs mutool chromium google-chrome firefox inkscape convert magick qpdf libreoffice node cairosvg; google-chrome --version; python -c "import numpy; print('np')"; python -c "import matplotlib; print('mpl')"; python -V; pip list 2>/dev/null | head -40
```

```
/usr/bin/chromium
/usr/bin/google-chrome
/usr/bin/firefox
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
Google Chrome 159.0.8154.58 
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy; print('np')
    ^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import matplotlib; print('mpl')
    ^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'matplotlib'
Python 3.13.18
Package                   Version
------------------------- ---------
attrs                     26.1.0
fastjsonschema            2.22.3
[... 11 more lines not kept]
```

**Agent**

The pages are text drawn as vector outlines. I'll convert them to SVG and render them with local Chrome.

**Agent calls Bash**

```bash
cat > $TMPDIR/svg.py <<'E'
import re,sys,zlib,os
T=os.environ['TMPDIR']
d=open(sys.argv[1],'rb').read(); n=0
def mul(a,b): return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3],a[4]*b[0]+a[5]*b[2]+b[4],a[4]*b[1]+a[5]*b[3]+b[5])
from collections import Counter
for m in re.finditer(rb'stream\r?\n',d):
    if d[m.start()-3:m.start()]==b'end': continue
    e=d.find(b'endstream',m.end())
    try:s=zlib.decompress(d[m.end():e])
    except Exception: continue
    if len(s)<1000000: continue
    n+=1; st=[]; ctm=(1,0,0,1,0,0); path=[]; ops=[]; stack=[]; fill='#000';stroke='#000';lw=1; cnt=Counter(); cur=(0,0)
    col=lambda v:'rgb(%s)'%','.join(str(round(255*x)) for x in v)
    for t in s.split():
        try: st.append(float(t)); continue
        except ValueError: pass
        o=t.decode('latin-1'); cnt[o]+=1
        P=lambda x,y:'%.2f %.2f'%(x*ctm[0]+y*ctm[2]+ctm[4],x*ctm[1]+y*ctm[3]+ctm[5])
        if o=='q': stack.append((ctm,fill,stroke,lw))
        elif o=='Q': ctm,fill,stroke,lw=stack.pop()
        elif o=='cm': ctm=mul(st[-6:],ctm)
        elif o=='m': cur=st[-2:];path.append('M'+P(*cur))
        elif o=='l': cur=st[-2:];path.append('L'+P(*cur))
        elif o=='c': a=st[-6:];path.append('C'+' '.join([P(a[0],a[1]),P(a[2],a[3]),P(a[4],a[5])]));cur=a[4:]
        elif o=='v': a=st[-4:];path.append('C'+' '.join([P(*cur),P(a[0],a[1]),P(a[2],a[3])]));cur=a[2:]
        elif o=='y': a=st[-4:];path.append('C'+' '.join([P(a[0],a[1]),P(a[2],a[3]),P(a[2],a[3])]));cur=a[2:]
        elif o=='h': path.append('Z')
        elif o=='re': x,y,w,h=st[-4:];path.append('M%sL%sL%sL%sZ'%(P(x,y),P(x+w,y),P(x+w,y+h),P(x,y+h)))
        elif o=='rg': fill=col(st[-3:])
        elif o=='g': fill=col([st[-1]]*3)
        elif o=='RG': stroke=col(st[-3:])
        elif o=='G': stroke=col([st[-1]]*3)
        elif o=='w': lw=st[-1]
        elif o in('f','F','f*','B','B*','b'): ops.append('<path d="%s" fill="%s"%s/>'%(''.join(path),fill,' fill-rule="evenodd"' if '*' in o else ''));path=[]
        elif o in('S','s'): ops.append('<path d="%s" fill="none" stroke="%s" stroke-width="%.2f"/>'%(''.join(path),stroke,lw*abs(ctm[0] or 1)));path=[]
        elif o=='n': path=[]
        st=[]
    print(n,cnt.most_common(20))
    for half,(y0) in enumerate((0,264,528)):
        open(f'{T}/pg{n}_{half}.html','w').write('<body style="margin:0;background:#fff"><svg width="1530" height="680" viewBox="0 %d 612 272"><g transform="matrix(1 0 0 -1 0 792)">'%y0+''.join(ops)+'</g></svg>')
E
python -I $TMPDIR/svg.py paper/*.supp.pdf
cd $TMPDIR && for p in 1 2 3; do for h in 0 1 2; do timeout 90 google-chrome --headless=new --no-sandbox --disable-gpu --user-data-dir=$TMPDIR/chr --window-size=1530,680 --screenshot=$TMPDIR/pg${p}_$h.png file://$TMPDIR/pg${p}_$h.html 2>&1 | tail -1; done; done; ls -la $TMPDIR/*.png; cd - >/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent**

That rendered cleanly.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg1_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg1_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg1_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg2_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg2_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg2_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg3_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg3_1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
from math import erfc,sqrt
def t(n,a,A,b,B):
    c,d=A-a,B-b;N=A+B;den=A*B*(a+b)*(c+d);D=abs(a*d-b*c)
    p=lambda x:erfc(sqrt(x/2))
    print(n,'plain %.3g yates %.3g'%(p(N*D*D/den),p(N*max(0,D-N/2)**2/den)))
t('32 esc .685',10,27,12,41);t('32 frz .615',16,27,28,41);t('72 esc 2e-7',24,25,6,28);t('100 esc .052',25,27,22,32)
t('hut 4e-4',21,28,6,26);t('nohut 2e-5',17,23,1,20);t('sound esc .005',12,24,1,19);t('sound frz 5e-4',5,24,15,19)
t('into hut .017 (GLM)',7,25,14,22)
for k in range(5,13): t(f'2c .006 Pm froze first {k}/25',k,25,16,22)
E
python $TMPDIR/c.py
```

```
32 esc .685 plain 0.503 yates 0.685
32 frz .615 plain 0.446 yates 0.615
72 esc 2e-7 plain 4.55e-08 yates 2.1e-07
100 esc .052 plain 0.0234 yates 0.0521
hut 4e-4 plain 0.000137 yates 0.000399
nohut 2e-5 plain 4.9e-06 yates 2.05e-05
sound esc .005 plain 0.00151 yates 0.00454
sound frz 5e-4 plain 0.000148 yates 0.00049
into hut .017 (GLM) plain 0.0142 yates 0.0309
2c .006 Pm froze first 5/25 plain 0.000286 yates 0.000856
2c .006 Pm froze first 6/25 plain 0.000836 yates 0.00231
2c .006 Pm froze first 7/25 plain 0.00221 yates 0.00563
2c .006 Pm froze first 8/25 plain 0.00532 yates 0.0126
2c .006 Pm froze first 9/25 plain 0.0118 yates 0.0261
2c .006 Pm froze first 10/25 plain 0.0243 yates 0.0502
2c .006 Pm froze first 11/25 plain 0.0469 yates 0.0907
2c .006 Pm froze first 12/25 plain 0.0848 yates 0.154
```

**Agent calls Bash**

```bash
sed -n 45,140p claims/gaucher-2020.yaml
```

```
#   frequency and level, unsmoothed (smoothing was for visualization); the frequency-response
#   profile is its mean over levels; BF is the profile's peak (Methods, Calculating best frequency).
#   In ferrets only neurons in A1 are analyzed (Figure 4 figure supplement 1 legend); if the dataset
#   holds neurons outside A1, they are left out of every claim.
# P2. FRA class is from the number of separate regions of the profile above 75% of its maximum: one is
#   single-peaked, two double-peaked, more than two complex; BFd is the BF of a double-peaked neuron
#   and peak 2 the best frequency of its other region. For the 17% of neurons where the automatic
#   and the visual classification differed, the visual one was final (Methods). The final class is
#   therefore the paper's own label. If it is not available, the automatic rule alone is a
#   substitute that agrees on 83% of neurons, and an outcome using it rests on an assumption.
# P3. Local BF variance is, per neuron, the absolute difference in octaves between its BF and the
#   central BF of a reference group in the same field, in fields with at least three neurons of each
#   class (Methods, Quantification of local BF variability). The paper describes it in several ways.
#   Reference group: neurons of the same class (Figure 2C legend; Methods, "performed independently
#   on neurons from each of the three FRA classes") or all frequency-sensitive neurons of the field
#   (Results; Figure 5D legend). The neuron itself: left out (Results, Methods) or kept (legends).
#   Center: median (Results, legends) or average (Methods, "the average BF of every other neuron").
#   Unit: octaves (Figure 2C text and legend, Methods) or octaves per mm (Results definition, Figures
#   5D and 5E). How a value is expressed per mm is not stated; the readings are division by the
#   field's side length or by its diagonal (the Results speak of "the diameter of the imaging
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -L -m 60 -A "Mozilla/5.0" -o art.html -w "%{http_code} %{size_download}\n" https://www.nature.com/articles/s41586-025-09241-2; grep -o 'media.springernature.com/[^" ]*Fig[0-9]*_[A-Z]*[^" ]*' art.html | sort -u | head -40; cd - >/dev/null
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 600 art.html; echo; curl -sS -L -m 60 -o e.pdf -w "%{http_code} %{content_type} %{size_download}\n" "https://europepmc.org/articles/PMC12422964?pdf=render"; curl -sS -m 40 -o f.html -w "%{http_code} %{size_download}\n" "https://pmc.ncbi.nlm.nih.gov/articles/PMC12422964/"; head -c 300 e.pdf | strings | head; cd - >/dev/null
```

Result: the fetched text is not kept.

**Agent**

Both publishers block automated downloads, so I'm leaving that there. The file will say those panel P values weren't available. Now writing the claims.

**Agent calls Bash**

```bash
cat > claims/baier-2025.yaml <<'E'
# Claims for Baier et al. (2025), "The neural basis of species-specific defensive behaviour in
# Peromyscus mice", Nature, doi:10.1038/s41586-025-09241-2. Tested on Dryad doi:10.5061/dryad.q2bvq83xc.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text from PubMed Central (PMC12422964, JATS XML flattened):
# Results, Discussion, Methods, the legends of Figs. 1 to 5 and of Extended Data Figs. 1 to 10. The
# supplement under paper/ is the Nature Reporting Summary (three pages, read as rendered pages); it
# adds no result. Supplementary Videos 1 to 17 were not seen, only their captions. The figure images
# were not available, so a value printed only inside a panel is not recorded. This concerns the
# P-values of Fig. 5j, 5k and 5n and of Extended Data Fig. 7d, which the legends do not give.
#
# Code: not read. The Code availability statement puts the code in the same Dryad deposit as the data,
# and the reader does not open the dataset's files. No other repository is linked. Every method below
# is from the Methods and the legends. The deposited code may settle details named open here; the
# author should read it and say where it does.
# What the reader saw of the dataset: its title, and two lines of the registry's listing
# (targets/dryad.json) with its size and the name of one file, Code.zip. No file was opened. The
# Reporting Summary says the deposit holds "the source data necessary to replicate key panels of
# figures 1-5 together with relevant code", so the Extended Data may be absent.
#
# The data the paper used (Methods, Animal usage, and the legends). Pm is P. maniculatus bairdii, Pp
# is P. polionotus subgriseus, Pl is P. leucopus. Both sexes, two to six months old.
# - Sweep-looming, freely moving: 14 M. musculus (two trials each), 30 Pm, 29 Pp, 36 Pl (one trial
#   each); shown after exclusions: 29 Pm, 26 Pp, 28 Pl.
# - Contrast series (five looms at 32, 55, 72, 86 or 100%; also 45% in Pm and 97% in Pp): 109 Pm and
#   116 Pp, two trials each at different contrasts, about one week apart.
# - Single loom with hut (28 Pm, 26 Pp), without hut (23 Pm, 20 Pp), sound upsweep (24 Pm, 19 Pp),
#   double expansion speed (28 Pm, 29 Pp), dimming (25 Pm, 30 Pp); one trial per mouse.
# - FOS: 25 sets of 5 looms or grey screen. Behaviour in 13 Pm and 38 Pp exposed, 6 Pm and 4 Pp
#   control mice (Fig. 3b); counts in 9 Pm and 15 Pp exposed and 6 control mice per species. smFISH
#   (VGluT2, Gad1, NeuN) with FOS in three exposed mice per species and three controls.
# - Neuropixels, immersive set-up, evoked escape: 6 Pm (10 recordings), 4 Pp (5 recordings); cells
#   Pm/Pp sSC 538/254, dSC 574/413, dPAG 169/143 (Extended Data Fig. 5e). Monitor set-up, spontaneous
#   escape: 4 Pm, 3 Pp.
# - Optogenetics, dPAG: ChR2 7 Pm, 8 Pp; sham 6 Pm, 5 Pp. Chemogenetics: hM4D(Gi) with CNO in 13 mice
#   per species, saline then CNO in 9, mCherry then CNO in 5 per species.
# - Slice patch clamp, dPAG: 52 neurons of 11 Pm, 47 neurons of 10 Pp.
# Variables: speed traces, escape and freezing events with onsets, FOS cell counts per section and
# region, smFISH proportions, single-unit activity with running speed and stimulus traces, trial
# classes with laser power, intrinsic membrane parameters.
#
# Points shared by several criteria.
# P0. Judging. The threshold is P < 0.05 (legends). When a claim has several tests, it is reproduced
#   when every test printed below 0.05 is below 0.05 in the stated direction, every test printed at or
#   above 0.05 is not below it, and the expected values hold; it is partially reproduced when some of
#   these hold and others do not. This rule is the registry's. Where a detail has several readings,
#   the notebook runs each. A claim of absence is judged on the paper's own test alone.
# P1. Freely moving behaviour (Methods, Behaviour experiments, Analysis). Speed is from the centroid at
#   30 frames per s, smoothed with a mean filter of five frames. Escape is a speed of at least 55.74
#   cm/s (17 pixels per frame, Extended Data Fig. 2a legend). Freezing is a continuous period of at
#   most 3.28 cm/s for at least 0.4 s outside the hut. A mouse counts as escaping when it has an
#   escape event during the stimulus. Two details are open.
#   Window. Extended Data Fig. 1e and 1f use the 1 s of expansion. For the other panels the paper does
#   not state the window. Readings for a single stimulus: (a) the 1 s expansion; (b) expansion and the
#   2 s at full size. For five repeats: (a) first onset to the end of the last disc; (b) to the end of
#   the last inter-stimulus period of 0.5 s.
#   Freezing in a mouse that also escapes. Readings: (a) any freezing event counts; (b) a mouse that
#   escapes is not counted as freezing. The printed counts never exceed the cohort when added (16 + 10
#   of 27, 28 + 12 of 41, 5 + 12 of 24, 15 + 1 of 19), which fits (b); the text says that 73% of the Pp
#   that escaped at 100% first froze, which keeps (a) possible.
# P2. The chi-squared test of proportions is two-sided with Yates's continuity correction. The paper
#   does not say so, but its printed counts settle it: the corrected test gives all eight printed
#   P-values that have counts (0.685, 0.615, 2e-7, 0.052, 4e-4, 2e-5, 0.005, 5e-4) and the uncorrected
#   test gives none of them.
# P3. The test of escape onset is the two-sided, two-sample Kolmogorov-Smirnov (KS) test (Fig. 2
#   legend; kstest2, Methods). Which mice enter is not stated. Readings: (a) escaping mice only, as
#   "escape onset distribution" suggests; (b) all mice, those without an escape placed after the last
#   possible onset.
# P4. FOS counts (Methods, FOS immunohistochemistry, Analysis; Fig. 3 and Extended Data Fig. 3
#   legends). A cell is FOS positive when its mean intensity exceeds the mode of the density of mean
#   intensities; objects above 180 square um are removed; dPAG is the dorsomedial and dorsolateral
#   parts. Fig. 3 uses the central sections (grey boxes of Extended Data Fig. 3d, 3f and 3h). The test
#   is a linear mixed-effects model; animal ID is named as the random effect in Extended Data Fig. 3c.
#   The formula of the other models is not given. Readings for control against exposed mice: (a) count
#   on stimulus, species and their interaction over sections, animal as random intercept, with the
#   stimulus contrast within each species by emmeans (the tool the Methods name for smFISH); (b) the
#   same model fitted to each species alone. Readings for regressions among exposed mice: (a) one value
#   per mouse (mean over its sections) in a linear model with additive terms, as the n of Extended
#   Data Fig. 3k implies; (b) sections, with animal as random intercept.
# P5. smFISH (Methods, Single-molecule fluorescence in situ hybridization, Analysis). Per section:
#   percentage of neurons with a transmitter, percentage of transmitter-positive neurons with FOS, and
#   enrichment (the latter divided by the percentage of all neurons with FOS). Mixed-effects linear
#   model, response ~ (variable + species + stimulus + transmitter + brain region)^5 with section ID as
#   the random term, contrasts by emmeans, P adjusted by Benjamini-Hochberg. The exponent is printed
#   as "5" after the bracket and is read as all interactions to fifth order. The set of contrasts
#   adjusted together is open; readings: (a) the contrasts of one variable over both regions and
#   transmitters; (b) all contrasts of the model.
# P6. Estimation statistics: DABEST, unpaired mean difference (Gardner-Altman), 5,000 bootstrap samples
#   (Methods, Statistics; Methods, Analysis of optogenetically induced behaviour). The P is "the
#   likelihood of observing the effect size" under the null, read as DABEST's two-sided permutation
#   P. For the recordings, P-values "were adjusted for multiple comparisons" by an unnamed method.
#   Readings: Benjamini-Hochberg (named for smFISH) or Bonferroni (named in Extended Data Fig. 1), over
#   the comparisons of the panel. A resampling P from 5,000 samples cannot be as small as the 1e-12 of
#   Fig. 4i, so some printed values come from a computation the paper does not name; such claims are
#   judged on the 0.05 threshold and the 95% confidence interval, not on the size of P.
# P7. Evoked recordings (Methods, Neural activity during locomotion; Behavioural selectivity index).
#   Rates in 100 ms bins, z-scored with mean and SD of the 2.5 s before the first loom. Running speed
#   is binned at 100 ms and scaled so that no movement is 0 and the maximum 1; escape onset is a rise
#   of more than 0.2 within 200 ms after a speed below 0.05. Cv is the mean of the three highest
#   Spearman correlations, over trials without escape, of activity with disc diameter from 2.5 s
#   before onset to 1.5 s after the last loom. Cb is the mean over escape trials of the Spearman
#   correlation of speed with residual activity (activity minus the mean of trials without escape),
#   from 2 s before to 2 s after escape onset. BSI = (Cb - Cv)/(Cb + Cv). With a negative Cb the index
#   can leave -1 to 1; the paper does not say what was done. Readings: (a) all cells as computed; (b)
#   only cells with an index within -1 to 1.
# P8. Optogenetic trials (Methods, Analysis of optogenetically induced behaviour). Trials with a mean
#   speed below 10 cm/s in the 0.5 s before the laser are excluded. Acceleration is a sharp forward
#   rise in speed in the 1 s of laser; deceleration is more than 400 ms below 70% of baseline speed;
#   the rest are "other". Both were confirmed by eye and "sharp" has no number, so the paper's own trial
#   labels are needed; without them the class of a trial is not fixed. Percentages are per mouse.
#   Laser power bins are printed as <4, <10 and <25 mW; readings: (a) consecutive bins (0 to 4, 4 to
#   10, 10 to 25); (b) cumulative bins. In Fig. 5h and 5i the two P-values are read as Pm then Pp, the
#   order of the legend of Fig. 5g and the only order that fits the text.
# P9. Chemogenetic trials (Methods, Chemogenetic inhibition experiments; Extended Data Fig. 8n legend).
#   Escape and freezing as in P1, at 60 frames per s. Controls are hM4D(Gi) with saline or mCherry with
#   CNO, first exposures only; CNO trials are hM4D(Gi) with CNO in the first or second session. Methods
#   give three looming trials per session. Whether all three enter is open; readings: (a) all trials,
#   each a row; (b) the first trial of the session. The two-sided, two-sample KS test (Fig. 5 legend)
#   is on the onset times of events, with the readings of P3.
#
# Values of the paper that do not agree with each other, kept as printed: controls in Fig. 3b are 4 Pp
# and in Extended Data Fig. 3b 6 Pp (only mice that escape have a speed during escape); recordings on
# the monitor set-up are from 4 Pm in Methods and 3 Pm in Fig. 4i; the speed index is (behaviour -
# baseline) in Methods and (before - during) in the Extended Data Fig. 9 legend, and only the first
# gives the positive values for acceleration that both describe; Extended Data Fig. 5e says it uses the
# data of Fig. 5, which can only be Fig. 4.
#
# The checker does not know the form "4*10 -5" of the Extended Data legends. The P-values it reports as
# not found are of that form and were confirmed by reading.
#
# Tolerances: 10% of the value; for counts of mice, 10% or one mouse, whichever is larger, since a count
# cannot differ by less than one. No claim was written for Extended Data Figs. 4d, 4e, 6h and 8b to
# 8d, for which the paper states no finding.
schema_version: 2
paper: doi:10.1038/s41586-025-09241-2
claims:
- id: fig1c-mus-decelerate-accelerate
  statement: >-
    Laboratory mice (C57BL/6J) decelerate during the sweeping phase of the sweep-looming stimulus and
    accelerate during its looming phase.
  source: Results, Species-specific defences in Peromyscus, paragraph 1; Fig. 1c
  quote: >-
    In this assay, laboratory mice decelerated during the sweeping phase of the stimulus and accelerated
    during its looming phase (Fig. 1c ), consistent with previous findings
  criterion: >-
    The paper shows a raster of 28 trials (14 mice, two each) and no test. Speed as in P1. The comparison
    is with the speed before the stimulus. Readings of the baseline are the 0.4 s before onset (Fig. 1d
    legend) and the 60 s before onset (Fig. 1e legend). Reproduced when the mean speed over trials is
    below baseline during sweeping and its peak during looming is above baseline; partially reproduced
    when one of the two holds.
- id: fig1e-sweep-decelerate
  statement: >-
    P. maniculatus, P. polionotus and P. leucopus all generally decelerate and stay largely immobile
    during the sweeping phase of the stimulus.
  source: Results, Species-specific defences in Peromyscus, paragraph 1; Fig. 1d, 1e
  quote: >-
    wild-derived, laboratory-born adults of each Peromyscus species generally decelerated and largely
    remained immobile during the sweeping phase of the stimulus
  criterion: >-
    Speed as in P1, mice in the hut at looming onset removed (Methods, Behaviour experiments, Analysis).
    The paper gives no test; its Fig. 1e compares the mean speed with its 95% confidence interval to the
    95% confidence interval of the mean speed over the 60 s before onset. Reproduced when, in each
    species, the mean speed during sweeping falls below that baseline interval; partially reproduced
    when it does in one or two species.
- id: fig1e-loom-species-difference
  statement: >-
    During the looming phase P. maniculatus and P. leucopus accelerate and run (escape), while P.
    polionotus tends to remain immobile (freezing).
  source: Results, Species-specific defences in Peromyscus, paragraph 1; Fig. 1d, 1e
  quote: >-
    Both P. maniculatus and P. leucopus accelerated and ran rapidly across the arena (‘escaping’;
    Extended Data Fig. 1d,e ), often towards the refuge. By contrast, the open field specialist, P.
    polionotus , tended to remain immobile
  criterion: >-
    Speed, baseline and exclusions as in fig1e-sweep-decelerate. The paper reports no test for this
    panel. Reproduced when the mean speed during looming rises above the 95% confidence interval of the
    baseline in P. maniculatus and in P. leucopus and does not in P. polionotus; partially reproduced
    when P. polionotus also rises above it but its peak mean speed is below that of both other species.
    The number of mice with an escape event (P1) is reported per species.
- id: ed1c-no-prestimulus-difference
  statement: >-
    The three Peromyscus species do not differ in behaviour before the onset of the sweep-looming
    stimulus.
  source: Results, Species-specific defences in Peromyscus, paragraph 1; Extended Data Fig. 1c
  quote: >-
    we did not observe any species-specific differences in behaviour before the onset of the
    sweep–looming stimulus
  criterion: >-
    A claim of absence for which the paper names no test. What Extended Data Fig. 1c shows is the mean
    speed over the 60 s before onset with its 95% confidence interval per species. Reproduced when these
    three intervals overlap pairwise; not reproduced when a pair does not. Whether the interval is over
    mice or over time points is open; the readings are both, with mice the one the plotted confidence
    limits suggest.
- id: ed1e-escape-above-baseline
  statement: >-
    With the escape threshold, more P. maniculatus reach escape speed during a single loom than in a
    matched 1 s segment before it, while P. polionotus do not.
  source: Extended Data Fig. 1e legend
  quote: >-
    Based on this threshold, the cumulative proportion of escape during the looming stimulus (highlighted
    by vertical grey bar; solid line) and the pre-stimulus control segment (dashed line) is shown
  statistics:
  - about: P. maniculatus, looming against pre-stimulus
    test: two-sided chi-squared test
    p: 0.003
    n: 28 mice
  - about: P. polionotus, looming against pre-stimulus
    test: two-sided chi-squared test
    p: 0.464
    n: 26 mice
  criterion: >-
    Escape as in P1, within the 1 s expansion, against a 1 s segment 1 to 2 min before the stimulus
    chosen to match the trigger criterion (Methods, Behaviour experiments, Analysis). Chi-squared test
    (P2) per species. Judged by P0. The segments were selected by the authors, so theirs are needed.
- id: ed1f-freezing-above-baseline
  statement: >-
    With the freezing definition, more P. polionotus freeze during a single loom than in a matched 1 s
    segment before it, while for P. maniculatus the difference is not significant.
  source: Extended Data Fig. 1f legend
  quote: >-
    Based on this definition, the cumulative proportion of freezing during the looming stimulus (as in e)
    is shown (right). P. maniculatus , P = 0.056; P. polionotus , P = 4*10 −5
  statistics:
  - about: P. maniculatus, looming against pre-stimulus
    test: two-sided chi-squared test
    p: 0.056
    n: 28 mice
  - about: P. polionotus, looming against pre-stimulus
    test: two-sided chi-squared test
    p: 0.00004
    n: 26 mice
  criterion: >-
    Freezing as in P1, both readings, with the segments of ed1e-escape-above-baseline. Chi-squared test
    (P2) per species. Judged by P0.
- id: ed1g-double-speed
  statement: >-
    A loom of twice the expansion speed (72 degrees per s) reduces the species difference. Escape still
    differs between species and freezing does not.
  source: Methods, Stimuli, paragraph 1; Extended Data Fig. 1g
  quote: >-
    a linear expansion speed of 72° s −1 reduced the species-specific responses
  statistics:
  - about: escape, between species
    test: two-sided chi-squared test
    p: 0.019
    n: 28 P. maniculatus and 29 P. polionotus
  - about: freezing, between species
    test: two-sided chi-squared test
    p: 0.227
    n: 28 P. maniculatus and 29 P. polionotus
  criterion: >-
    Escape and freezing as in P1, chi-squared test between species (P2), judged by P0. The paper has no
    test of the reduction itself; the difference in escape proportion between species is reported next
    to that of the standard loom (fig2d-hut).
- id: ed1h-dimming-no-difference
  statement: >-
    A dimming disc of fixed size evokes no species difference in escape or freezing.
  source: Extended Data Fig. 1h legend
  quote: >-
    cumulative proportion of escape and freezing during dimming stimulus (right). P. maniculatus (n =
    25); P. polionotus (n = 30). Escape, P = 0.669; freezing, P = 0.175
  statistics:
  - about: escape, between species
    test: two-sided chi-squared test
    p: 0.669
    n: 25 P. maniculatus and 30 P. polionotus
  - about: freezing, between species
    test: two-sided chi-squared test
    p: 0.175
    n: 25 P. maniculatus and 30 P. polionotus
  criterion: >-
    A claim of absence, judged on the chi-squared test (P2) at 0.05, with escape and freezing as in P1.
    The stimulus lasts 3 s (1 s of darkening and 2 s black; Methods, Stimuli). Reproduced when neither
    test is significant.
- id: fig2a-low-contrast
  statement: >-
    At 32% contrast most mice of both species freeze and few escape, without a species difference.
  source: Results, Escape thresholds differ between species, paragraph 1; Fig. 2a
  quote: >-
    At low contrast (32%), most individuals of both species froze (16 out of 27 P. maniculatus and 28 out
    of 41 P. polionotus ), and only a few mice escaped (10 out of 27 P. maniculatus and 12 out of 41 P.
    polionotus )
  statistics:
  - about: escape at 32%, between species
    test: two-sided chi-squared test
    p: 0.685
    n: 27 P. maniculatus and 41 P. polionotus
  - about: freezing at 32%, between species
    test: two-sided chi-squared test
    p: 0.615
    n: 27 P. maniculatus and 41 P. polionotus
  expected:
  - {quantity: P. maniculatus freezing of 27, value: 16, tolerance: 1.6, unit: mice}
  - {quantity: P. polionotus freezing of 41, value: 28, tolerance: 2.8, unit: mice}
  - {quantity: P. maniculatus escaping of 27, value: 10, tolerance: 1, unit: mice}
  - {quantity: P. polionotus escaping of 41, value: 12, tolerance: 1.2, unit: mice}
  criterion: >-
    Escape and freezing over the five looms as in P1, chi-squared test between species (P2), judged by
    P0.
- id: fig2a-intermediate-contrast
  statement: >-
    At 72% contrast most P. maniculatus but few P. polionotus escape. Escape also differs between the
    species at 55% and 86%.
  source: Results, Escape thresholds differ between species, paragraph 1; Fig. 2a
  quote: >-
    at intermediate contrast (72%), most P. maniculatus (24 out of 25) but few P. polionotus (6 out of
    28) escaped
  statistics:
  - about: escape at 55%, between species
    test: two-sided chi-squared test
    p: 0.0004
  - about: escape at 72%, between species
    test: two-sided chi-squared test
    p: 0.0000002
    n: 25 P. maniculatus and 28 P. polionotus
  - about: escape at 86%, between species
    test: two-sided chi-squared test
    p: 0.0009
  expected:
  - {quantity: P. maniculatus escaping of 25 at 72%, value: 24, tolerance: 2.4, unit: mice}
  - {quantity: P. polionotus escaping of 28 at 72%, value: 6, tolerance: 1, unit: mice}
  criterion: >-
    Escape over the five looms as in P1, chi-squared test between species at each contrast (P2), with P.
    maniculatus escaping more. Judged by P0.
- id: fig2a-high-contrast
  statement: >-
    At 100% contrast the proportion of mice that escape is not significantly different between the
    species.
  source: Results, Escape thresholds differ between species, paragraph 1; Fig. 2a, 2b
  quote: >-
    at high contrast (100%), the proportion of mice that escaped was not significantly different between
    species (25 out of 27 P. maniculatus and 22 out of 32 P. polionotus )
  statistics:
  - test: two-sided chi-squared test
    p: 0.052
    n: 27 P. maniculatus and 32 P. polionotus
  expected:
  - {quantity: P. maniculatus escaping of 27, value: 25, tolerance: 2.5, unit: mice}
  - {quantity: P. polionotus escaping of 32, value: 22, tolerance: 2.2, unit: mice}
  criterion: >-
    A claim of absence, judged on the chi-squared test with Yates's correction (P2) at 0.05, escape as in
    P1. The uncorrected test on the printed counts gives P = 0.023; it is shown as a variant, since the
    result depends on the correction.
- id: fig2a-freezing-by-contrast
  statement: >-
    P. polionotus freeze in a larger proportion than P. maniculatus at 55%, 72%, 86% and 100% contrast.
  source: Fig. 2a, legend
  quote: >-
    freezing, 32% contrast P = 0.615, 55% contrast P = 4 × 10 −4 , 72% contrast P = 2 × 10 −7 , 86%
    contrast P = 0.002, 100% contrast P = 0.0177
  statistics:
  - {about: 55% contrast, test: two-sided chi-squared test, p: 0.0004}
  - {about: 72% contrast, test: two-sided chi-squared test, p: 0.0000002}
  - {about: 86% contrast, test: two-sided chi-squared test, p: 0.002}
  - {about: 100% contrast, test: two-sided chi-squared test, p: 0.0177}
  criterion: >-
    Freezing over the five looms, both readings of P1, chi-squared test between species at each contrast
    (P2). Judged by P0. The direction is from the text, by which P. maniculatus switch to escape at a
    lower contrast.
- id: fig2a-escape-rises-with-contrast
  statement: >-
    The proportion of mice that escape rises with contrast in both species.
  source: Results, Escape thresholds differ between species, paragraph 1; Fig. 2a
  quote: >-
    As the contrast level increased, the proportion of escaping mice increased in both species, but the
    rate of change differed between the species
  criterion: >-
    The paper reports no test of the trend. Escape as in P1. Reproduced when, in each species, the
    proportion is higher at 72% than at 32% or equal to it, higher at 100% than at 72%, and higher at
    100% than at 32%; for P. maniculatus, already at 24 of 25 at 72%, a value at 100% within 10% of that
    at 72% also counts. The paper's own counts give 29%, 21% and 69% in P. polionotus, so for that
    species the step from 32% to 72% is not required and is reported. The proportions at all contrasts
    are listed.
- id: fig2-threshold-twofold
  statement: >-
    P. maniculatus switch from freezing to escape at an approximately twofold lower threat intensity than
    P. polionotus.
  source: Results, Escape thresholds differ between species, paragraph 1; Fig. 2a
  quote: >-
    P. maniculatus transition to escape behaviour at an approximately twofold lower threat intensity than
    P. polionotus
  expected:
    quantity: ratio of threshold contrast, P. polionotus over P. maniculatus
    value: 2
    tolerance: 0.2
  criterion: >-
    The paper does not say how the threshold or the ratio was obtained. It defines the threshold as the
    threat level at which a species switches from freezing to escape. Readings: (a) the contrast at which
    the proportion escaping crosses the proportion freezing; (b) the contrast at which half of the mice
    escape. Each is found by linear interpolation between the tested contrasts, including 45% in P.
    maniculatus and 97% in P. polionotus (the interpolation is a standard choice, not the paper's).
    Reproduced when the ratio is within tolerance under a reading; partially reproduced when the
    threshold of P. maniculatus is lower but the ratio is outside it.
- id: fig2b-delayed-escape
  statement: >-
    At 100% contrast escape begins later in P. polionotus than in P. maniculatus.
  source: Results, Escape thresholds differ between species, paragraph 1; Fig. 2b
  quote: >-
    even at high contrast, the onset of escape was significantly delayed in P. polionotus
  statistics:
  - about: latency to escape, between species
    test: two-sided Kolmogorov-Smirnov test
    p: 0.009
  criterion: >-
    Onset of the first escape event (P1) from the first loom, KS test with the readings of P3. Reproduced
    when P < 0.05 and the median onset is later in P. polionotus.
- id: fig2c-freeze-before-escape
  statement: >-
    At 100% contrast 73% of the P. polionotus that escape first freeze, a larger share than in P.
    maniculatus.
  source: Results, Escape thresholds differ between species, paragraph 1; Fig. 2c
  quote: >-
    73% of P. polionotus individuals that eventually escaped initially froze at the onset of the stimulus
  statistics:
  - about: share of escaping mice that froze first, between species
    test: two-sided chi-squared test
    p: 0.006
  expected:
    quantity: escaping P. polionotus that froze first
    value: 73
    tolerance: 7.3
    unit: '%'
  criterion: >-
    Among mice with an escape event (P1), those with a freezing event before the first escape. "Initially
    froze at the onset" allows two readings: (a) a freezing event at any time between stimulus onset and
    escape, as the legend has it ("first froze and then transitioned to escape"); (b) one that starts in
    the first loom. Chi-squared test between species (P2). The share in P. maniculatus is not in the
    text; with 25 and 22 escaping mice and 16 P. polionotus that froze, 7 P. maniculatus give P = 0.006.
- id: ed2b-escape-by-repeat
  statement: >-
    Escape accumulates over the five looms. The cumulative proportion differs among repeats at 55% and
    72% contrast in P. maniculatus and at 100% in P. polionotus.
  source: Extended Data Fig. 2b legend
  quote: >-
    Dashed boxes indicate contrast levels with statistically significant differences among all five
    stimulus iterations, and for which the majority of mice had escaped at the end of the last stimulus
    iteration
  statistics:
  - {about: 'P. maniculatus, 55% contrast', test: two-sided chi-squared test, p: 0.023}
  - {about: 'P. maniculatus, 72% contrast', test: two-sided chi-squared test, p: 0.004}
  - {about: 'P. polionotus, 100% contrast', test: two-sided chi-squared test, p: 0.001}
  criterion: >-
    Per species and contrast, the cumulative number of mice that have escaped (P1) by the end of each of
    the five looms, in a five by two table with a chi-squared test (the legend names the test and "among
    all five stimulus iterations"; Yates's correction does not apply to this table). Reproduced when the
    three listed cases have P < 0.05 with more than half of the mice escaped at the end; partially
    reproduced when one or two do. Other cases that meet both conditions are reported.
- id: ed2c-detection
  statement: >-
    The share of mice with a discernible response to the first loom rises with contrast in both species
    and is higher in P. maniculatus.
  source: Results, Escape thresholds differ between species, paragraph 1; Extended Data Fig. 2c
  quote: >-
    the proportion of mice that showed a visible behavioural reaction to the detection of the stimulus
    increased with contrast in both species, and was overall higher in P. maniculatus
  statistics:
  - {about: species, test: generalized linear model, p: 0.000004}
  - {about: contrast level, test: generalized linear model, p: 0.000000005}
  criterion: >-
    The response was scored by two observers from video (Methods, Behaviour experiments, Analysis), so
    their scores are needed. Generalized linear model of response on species and contrast (Extended Data
    Fig. 2 legend); the family is not named, and a yes or no response implies the binomial with a logit
    link. Open are the coding of contrast, with readings numeric or categorical, and the use of the two
    contrasts tested in one species only, with readings included or left out. Judged by P0, with P.
    maniculatus higher and the share rising with contrast.
- id: ed2d-detecting-mice-same
  statement: >-
    The species-specific escape responses are the same when only mice that visibly detected the stimulus
    are considered.
  source: Results, Escape thresholds differ between species, paragraph 1; Extended Data Fig. 2d
  quote: >-
    the species-specific responses were not different in this subset of individuals
  criterion: >-
    A claim of absence for which the paper names no test. The figure compares cumulative proportions of
    escape in all mice and in mice with a discernible response to the first loom (scores of
    ed2c-detection). Readings of "not different": (a) the species difference in escape at each contrast
    (chi-squared test, P2) has the same outcome at 0.05 in the subset as in all mice; (b) within each
    species and contrast, the proportion escaping does not differ between the subset and all mice by the
    same test. The groups in (b) overlap, which the test does not allow for.
- id: ed2e-escape-into-hut
  statement: >-
    Of the mice that escape at 100% contrast, 63.6% of P. polionotus but 28.0% of P. maniculatus run into
    the hut.
  source: Results, Escape thresholds differ between species, paragraph 2; Extended Data Fig. 2e
  quote: >-
    the majority of P. polionotus , but not P. maniculatus , retreated into the hut (63.6% versus 28.0%
  statistics:
  - about: directed against non-directed escape, between species
    test: generalized linear model
    p: 0.017
  expected:
  - {quantity: P. polionotus escaping into the hut, value: 63.6, tolerance: 6.36, unit: '%'}
  - {quantity: P. maniculatus escaping into the hut, value: 28.0, tolerance: 2.8, unit: '%'}
  criterion: >-
    Among mice with an escape event over five looms at 100% (P1), the share whose escape ends in the hut.
    Generalized linear model on species (Extended Data Fig. 2 legend), read as logistic with a Wald test,
    which gives the printed P = 0.017 from the paper's counts (14 of 22 and 7 of 25). How entry into the
    hut was scored is not stated; readings are the first escape event ending in the hut, or any entry
    during the stimulus.
- id: ed2f-ssc-contrast-curves
  statement: >-
    Contrast response curves of single neurons in the superficial superior colliculus do not differ
    between the species.
  source: Results, Escape thresholds differ between species, paragraph 1; Extended Data Fig. 2f to 2h
  quote: >-
    contrast sensitivity curves obtained from single-neuron recordings in the sSC did not differ between
    the two species
  criterion: >-
    A claim of absence for which the paper names no test or P. Curves as in Methods, Contrast response
    curves (100 ms bins, background subtracted, normalized to 0 at no contrast and 1 at the maximum,
    responding cells by the three listed conditions). Extended Data Fig. 2f shows the mean and the 25 to
    75% range. Reproduced when at every contrast each species' mean lies within the other's 25 to 75%
    range; partially reproduced when that fails at one contrast of the nine. This measure is read from
    the figure legend and is not a test the paper ran.
- id: fig2d-hut
  statement: >-
    With a hut present, a single 100% loom makes more P. maniculatus than P. polionotus escape and more
    P. polionotus freeze.
  source: Results, Escape thresholds differ between species, paragraph 2; Fig. 2d
  quote: >-
    escape with hut: 21 out of 28 P. maniculatus and 6 out of 26 P. polionotus
  statistics:
  - about: escape, between species
    test: two-sided chi-squared test
    p: 0.0004
    n: 28 P. maniculatus and 26 P. polionotus
  - about: freezing, between species
    test: two-sided chi-squared test
    p: 0.007
  expected:
  - {quantity: P. maniculatus escaping of 28, value: 21, tolerance: 2.1, unit: mice}
  - {quantity: P. polionotus escaping of 26, value: 6, tolerance: 1, unit: mice}
  criterion: >-
    Escape and freezing as in P1, mice without evidence of detecting the stimulus removed (one per
    species; Methods, Behaviour experiments, Analysis). Chi-squared test (P2), judged by P0.
- id: fig2e-no-hut
  statement: >-
    The species difference persists without a hut. More P. maniculatus escape and more P. polionotus
    freeze.
  source: Results, Escape thresholds differ between species, paragraph 2; Fig. 2e
  quote: >-
    the species-specific responses were recapitulated in the absence of the hut ... escape without hut:
    17 out of 23 P. maniculatus and 1 out of 20 P. polionotus
  statistics:
  - about: escape, between species
    test: two-sided chi-squared test
    p: 0.00002
    n: 23 P. maniculatus and 20 P. polionotus
  - about: freezing, between species
    test: two-sided chi-squared test
    p: 0.009
  expected:
  - {quantity: P. maniculatus escaping of 23, value: 17, tolerance: 1.7, unit: mice}
  - {quantity: P. polionotus escaping of 20, value: 1, tolerance: 1, unit: mice}
  criterion: >-
    As fig2d-hut, with two P. polionotus and no P. maniculatus removed for not detecting the stimulus
    (Methods).
- id: fig2f-sound
  statement: >-
    An ultrasound upsweep evokes the same species difference. Half of P. maniculatus escape, while P.
    polionotus mainly freeze.
  source: Results, Escape thresholds differ between species, paragraph 2; Fig. 2f
  quote: >-
    many P. maniculatus accelerated and some escaped (12 out of 24 escaped and 5 out of 24 froze),
    whereas P. polionotus primarily displayed freezing behaviour (1 out of 19 escaped and 15 out of 19
    froze)
  statistics:
  - about: escape, between species
    test: two-sided chi-squared test
    p: 0.005
    n: 24 P. maniculatus and 19 P. polionotus
  - about: freezing, between species
    test: two-sided chi-squared test
    p: 0.0005
    n: 24 P. maniculatus and 19 P. polionotus
  expected:
  - {quantity: P. maniculatus escaping of 24, value: 12, tolerance: 1.2, unit: mice}
  - {quantity: P. maniculatus freezing of 24, value: 5, tolerance: 1, unit: mice}
  - {quantity: P. polionotus escaping of 19, value: 1, tolerance: 1, unit: mice}
  - {quantity: P. polionotus freezing of 19, value: 15, tolerance: 1.5, unit: mice}
  criterion: >-
    Escape and freezing as in P1 during the sound (five sweeps of 1.3 s; Methods, Stimuli). The gap
    between sweeps is not stated, so the end of the window is open; readings are the end of the fifth
    sweep and the end of the plotted trace. Chi-squared test (P2), judged by P0.
- id: fig3b-escape-speed
  statement: >-
    In the FOS experiment mice exposed to looms run faster during escape than control mice in both
    species.
  source: Results, Differential dPAG activation during escape, paragraph 2; Fig. 3b
  quote: >-
    escaping mice (with more and faster escapes than control mice) could be identified in both species
  statistics:
  - about: P. maniculatus, looming against control
    test: mixed-effects model
    p: 0.001
    n: 13 looming and 6 control mice
  - about: P. polionotus, looming against control
    test: mixed-effects model
    p: 0.001
    n: 38 looming and 4 control mice
  criterion: >-
    Escape events as in P1. The formula of the mixed model is not given. Readings: (a) the speed of each
    escape event on stimulus, mouse as random intercept; (b) one mean per mouse in a linear model.
    "Mean speed during escape" is read as (i) the mean over the frames of an event or (ii) the mean over
    events of the maximum speed, which Methods define as escape speed. Judged by P0, with looming mice
    faster.
- id: ed3b-escape-number
  statement: >-
    Looming mice escape more often than control mice in P. maniculatus, while the difference is not
    significant in P. polionotus.
  source: Extended Data Fig. 3b legend
  quote: >-
    Number of escapes of P. maniculatus (blue) and P. polionotus (gold) ... Statistical significance was
    tested with a linear mixed effects model ( P. maniculatus , P = 0.0; P. polionotus , P = 0.283)
  statistics:
  - {about: 'P. maniculatus, looming against control', test: linear mixed effects model, p: 0}
  - {about: 'P. polionotus, looming against control', test: linear mixed effects model, p: 0.283}
  criterion: >-
    Number of escape events (P1) per mouse. The random term of the model is not given and there is one
    number per mouse. Readings: (a) a linear model on stimulus, species and their interaction with the
    contrast within species; (b) a linear model per species. Which mice enter is also open; readings are
    all mice tested or the mice counted for FOS (filled circles). Judged by P0.
- id: fig3d-dmsc-fos
  statement: >-
    Looming increases the number of FOS-positive cells in the medial deep superior colliculus in both
    species.
  source: Results, Differential dPAG activation during escape, paragraph 2; Fig. 3d
  quote: >-
    in looming-exposed individuals of both species, we found a larger number of FOS + cells, compared
    with control mice, in the medial dSC, but not the lateral dSC
  statistics:
  - about: P. maniculatus, looming against control
    test: mixed-effects model
    p: 0.000002
    n: 9 looming and 6 control mice
  - about: P. polionotus, looming against control
    test: mixed-effects model
    p: 0.003
    n: 15 looming and 6 control mice
  criterion: >-
    Counts and model as in P4, control against exposed mice in each species. Judged by P0, with exposed
    mice higher.
- id: ed3f-dlsc-fos
  statement: >-
    Looming does not increase the number of FOS-positive cells in the lateral deep superior colliculus.
  source: Results, Differential dPAG activation during escape, paragraph 2; Extended Data Fig. 3e, 3f
  quote: >-
    a larger number of FOS + cells, compared with control mice, in the medial dSC, but not the lateral
    dSC, which view the upper and lower visual field, respectively
  criterion: >-
    A claim of absence. The paper prints no P for looming against control in this region; the model of
    the figure is the linear mixed-effects model of P4, used here with the sections marked for the
    lateral region in Extended Data Fig. 3f. Reproduced when the contrast is not significant at 0.05 in
    either species; not reproduced when looming mice are significantly higher in one.
- id: ed3k-dmsc-speed
  statement: >-
    In looming-exposed mice the number of FOS-positive cells in the medial deep superior colliculus rises
    with mean speed during escape and does not depend on species.
  source: Results, Differential dPAG activation during escape, paragraph 2; Extended Data Fig. 3k
  quote: >-
    In the medial dSC, the number of FOS + cells correlated well with mean speed during escape but not
    species identity
  statistics:
  - about: species
    test: linear fixed effects model
    p: 0.064
    n: 9 P. maniculatus and 14 P. polionotus
  - about: mean speed
    test: linear fixed effects model
    p: 0.015
    n: 9 P. maniculatus and 14 P. polionotus
  criterion: >-
    One count per mouse (reading (a) of P4) on species and mean speed during escape (readings of
    fig3b-escape-speed), additive linear model. Whether a species by speed interaction was included is
    not stated; it is shown as a variant. Judged by P0, with a positive slope.
- id: fig3e-dpag-fos
  statement: >-
    Looming increases the number of FOS-positive cells in the dPAG of P. maniculatus but not of P.
    polionotus.
  source: Results, Differential dPAG activation during escape, paragraph 3; Fig. 3e
  quote: >-
    the number of FOS + cells was high in looming-exposed P. maniculatus , but low in P. polionotus
  statistics:
  - about: P. maniculatus, looming against control
    test: mixed-effects model
    p: 0.000006
    n: 9 looming and 6 control mice
  - about: P. polionotus, looming against control
    test: mixed-effects model
    p: 0.213
    n: 15 looming and 6 control mice
  criterion: >-
    As fig3d-dmsc-fos, in the dPAG (P4). Judged by P0.
- id: ed3j-dpag-fos-bins
  statement: >-
    The increase of FOS-positive cells in P. maniculatus holds in all five coronal ranges of the dPAG,
    and P. polionotus show none.
  source: Extended Data Fig. 3i and 3j legends
  quote: >-
    Quantification of c-Fos+ cells for the coronal ranges indicated with dashed lines in i.
  statistics:
  - {about: 'P. maniculatus, 0-20%', test: linear mixed effects model, p: 0.014}
  - {about: 'P. maniculatus, 20-40%', test: linear mixed effects model, p: 0.000003}
  - {about: 'P. maniculatus, 40-60%', test: linear mixed effects model, p: 0.0004}
  - {about: 'P. maniculatus, 60-80%', test: linear mixed effects model, p: 0.000002}
  - {about: 'P. maniculatus, 80-100%', test: linear mixed effects model, p: 0.026}
  - {about: 'P. polionotus, 0-20%', test: linear mixed effects model, p: 0.845}
  - {about: 'P. polionotus, 20-40%', test: linear mixed effects model, p: 0.347}
  - {about: 'P. polionotus, 40-60%', test: linear mixed effects model, p: 0.845}
  - {about: 'P. polionotus, 60-80%', test: linear mixed effects model, p: 0.347}
  - {about: 'P. polionotus, 80-100%', test: linear mixed effects model, p: 0.845}
  criterion: >-
    Cells of each dPAG section are placed in five equal ranges of the coronal section (Extended Data Fig.
    3i, dashed lines). The axis of the ranges is shown only in the figure; readings are medial to lateral
    and dorsal to ventral. Model as in P4 per range, looming against control. The repeated values of P.
    polionotus suggest a correction over ranges that the legend does not name; readings are none and
    Benjamini-Hochberg (the correction named in Methods for smFISH) over the ranges of a species. Judged
    by P0.
- id: fig3f-dpag-vs-dmsc
  statement: >-
    Among looming-exposed mice dPAG activation rises with activation of the medial deep superior
    colliculus, and at a given level is about 1.5-fold higher in P. maniculatus than in P. polionotus.
  source: Results, Differential dPAG activation during escape, paragraph 3; Fig. 3f
  quote: >-
    dPAG activation in P. maniculatus was consistently around 1.5-fold higher compared with P. polionotus
    across dSC activation levels or escape speeds
  statistics:
  - {about: species, test: mixed-effects model, p: 0.007}
  - {about: dmSC count, test: mixed-effects model, p: 0.004}
  expected:
    quantity: dPAG FOS count, P. maniculatus over P. polionotus at equal dmSC count
    value: 1.5
    tolerance: 0.15
  criterion: >-
    dPAG count on species and dmSC count in looming-exposed mice, with the two regression readings of P4.
    How the 1.5-fold was computed is not stated. Readings: (a) the ratio of the fitted values of the two
    species at the mean dmSC count; (b) the range of that ratio over the dmSC counts both species share,
    whose middle must be within tolerance. Judged by P0.
- id: fig3g-dpag-vs-speed
  statement: >-
    Among looming-exposed mice dPAG activation rises with mean speed during escape and is about 1.5-fold
    higher in P. maniculatus at a given speed.
  source: Results, Differential dPAG activation during escape, paragraph 3; Fig. 3g
  quote: >-
    Variation in dPAG activation across looming-exposed mice correlated with dSC activation and mean speed
    during escape, but not with the number of escapes
  statistics:
  - {about: species, test: mixed-effects model, p: 0.0003}
  - {about: mean speed during escape, test: mixed-effects model, p: 0.001}
  expected:
    quantity: dPAG FOS count, P. maniculatus over P. polionotus at equal escape speed
    value: 1.5
    tolerance: 0.15
  criterion: >-
    As fig3f-dpag-vs-dmsc, with mean speed during escape (readings of fig3b-escape-speed) in place of the
    dmSC count.
- id: ed3l-dpag-vs-escape-number
  statement: >-
    dPAG activation does not depend on the number of escapes, but differs between the species.
  source: Extended Data Fig. 3l legend; Results, Differential dPAG activation during escape, paragraph 3
  quote: >-
    Number of c-Fos+ cells in the dPAG as a function of the number of escapes. Statistical significance
    was tested with a linear fixed effects model (species, P = 0.002; number of escapes, P = 0.741)
  statistics:
  - {about: species, test: linear fixed effects model, p: 0.002}
  - {about: number of escapes, test: linear fixed effects model, p: 0.741}
  criterion: >-
    One count per mouse (reading (a) of P4) on species and number of escapes (P1), additive linear model,
    looming-exposed mice. The absence of an effect of escape number is judged on this test at 0.05.
    Judged by P0.
- id: ed3m-same-neuron-types
  statement: >-
    The two species have similar proportions of excitatory (VGluT2) and inhibitory (Gad1) neurons in the
    medial deep superior colliculus and the dPAG.
  source: Results, Differential dPAG activation during escape, paragraph 4; Extended Data Fig. 3m
  quote: >-
    both species possess similar numbers of excitatory and inhibitory neurons in the dSC and dPAG
  criterion: >-
    A claim of absence. Percentage of neurons with each transmitter, contrast of species in the model of
    P5, for two transmitters in two regions. The legend marks significance and prints no P. Reproduced
    when none of the four contrasts is significant at 0.05; not reproduced when one is.
- id: ed3n-dmsc-both-types-active
  statement: >-
    In the medial deep superior colliculus looming raises the proportion of FOS-positive excitatory and
    inhibitory neurons in both species.
  source: Results, Differential dPAG activation during escape, paragraph 4; Extended Data Fig. 3n
  quote: >-
    both classes are activated in the dSC of the same mice during visually evoked escape
  statistics:
  - {about: 'VGluT2, P. maniculatus', test: linear mixed effects model, p: 0.002, corrected: Benjamini-Hochberg}
  - {about: 'VGluT2, P. polionotus', test: linear mixed effects model, p: 0.032, corrected: Benjamini-Hochberg}
  - {about: 'Gad1, P. maniculatus', test: linear mixed effects model, p: 0.006, corrected: Benjamini-Hochberg}
  - {about: 'Gad1, P. polionotus', test: linear mixed effects model, p: 0.039, corrected: Benjamini-Hochberg}
  criterion: >-
    Percentage of transmitter-positive neurons with FOS, looming against control within species, model and
    readings of P5. Judged by P0, with looming higher.
- id: fig3i-dpag-inhibitory
  statement: >-
    In the dPAG looming raises the proportion of FOS-positive excitatory neurons in both species, but of
    inhibitory neurons only in P. maniculatus.
  source: Results, Differential dPAG activation during escape, paragraph 4; Fig. 3i
  quote: >-
    whereas excitatory dPAG neurons were activated in both species, we detected a higher number of FOS +
    inhibitory neurons in the dPAG of looming-exposed P. maniculatus , but not P. polionotus
  statistics:
  - about: VGluT2, P. maniculatus
    test: mixed-effects model
    p: 0.003
    corrected: Benjamini-Hochberg
    n: 6 looming sections; 9 control sections
  - about: VGluT2, P. polionotus
    test: mixed-effects model
    p: 0.014
    corrected: Benjamini-Hochberg
    n: 8 looming sections; 9 control sections
  - about: Gad1, P. maniculatus
    test: mixed-effects model
    p: 0.001
    corrected: Benjamini-Hochberg
    n: 7 looming sections; 9 control sections
  - about: Gad1, P. polionotus
    test: mixed-effects model
    p: 0.228
    corrected: Benjamini-Hochberg
    n: 8 looming sections; 9 control sections
  criterion: >-
    As ed3n-dmsc-both-types-active, in the dPAG (P5). Whether the nine control sections are per species or
    in all is not clear from the legend; the sections labelled as controls of a species are used where
    the label exists, else all nine. Judged by P0.
- id: ed3p-inhibitory-enrichment
  statement: >-
    Relative to dPAG neurons in general, inhibitory neurons of looming-exposed P. maniculatus are
    activated about 1.5-fold more often than expected, unlike in P. polionotus, while excitatory neurons
    do not differ between the species.
  source: Results, Differential dPAG activation during escape, paragraph 4; Extended Data Fig. 3p
  quote: >-
    inhibitory neurons in looming-exposed P. maniculatus were approximately 1.5-fold more frequently
    activated than expected
  statistics:
  - {about: 'VGluT2, dPAG, between species', test: linear mixed effects model, p: 0.255, corrected: Benjamini-Hochberg}
  - {about: 'Gad1, dPAG, between species', test: linear mixed effects model, p: 0.0008, corrected: Benjamini-Hochberg}
  expected:
    quantity: enrichment of FOS in Gad1 neurons, dPAG, P. maniculatus
    value: 1.5
    tolerance: 0.15
  criterion: >-
    Enrichment ratio in looming-exposed mice, contrast of species in the model of P5. The 1.5 is read as
    the model estimate (Methods, emmeans) or the mean over sections. Judged by P0.
- id: ed3o-dmsc-enrichment-same
  statement: >-
    In the medial deep superior colliculus the enrichment of FOS in excitatory and in inhibitory neurons
    does not differ between the species.
  source: Extended Data Fig. 3o legend
  quote: >-
    for excitatory (top) and inhibitory (bottom) neurons in dmSC of looming-exposed mice (VGluT2, P =
    0.773; Gad1, P = 0.939)
  statistics:
  - {about: 'VGluT2, dmSC, between species', test: linear mixed effects model, p: 0.773, corrected: Benjamini-Hochberg}
  - {about: 'Gad1, dmSC, between species', test: linear mixed effects model, p: 0.939, corrected: Benjamini-Hochberg}
  criterion: >-
    A claim of absence, judged on the contrast of species in the model of P5 at 0.05. Reproduced when
    neither is significant.
- id: fig4e-dpag-selectivity-between-species
  statement: >-
    During visually evoked escape dPAG neurons are more selective for behaviour over the visual stimulus
    in P. maniculatus than in P. polionotus.
  source: Results, dPAG neurons encode different properties, paragraph 1; Fig. 4d, 4e
  quote: >-
    the behavioural selectivity of dPAG neurons was greater in P. maniculatus than in P. polionotus during
    escape epochs
  statistics:
  - about: dPAG, between species
    test: two-sided, two-sample Kolmogorov-Smirnov test
    p: 0.0000000003
    n: 169 P. maniculatus and 143 P. polionotus cells (Extended Data Fig. 5e)
  criterion: >-
    BSI of every dPAG cell as in P7, KS test over cells (Fig. 4 legend). Reproduced when P < 0.05 and the
    median is higher in P. maniculatus.
- id: fig4e-selectivity-between-areas
  statement: >-
    Behavioural selectivity is similar in the superficial and deep superior colliculus of each species.
    In P. maniculatus the dPAG differs from both, and in P. polionotus it does not differ from the
    superficial layer.
  source: Fig. 4e legend; Results, dPAG neurons encode different properties, paragraph 1
  quote: >-
    We observed a similar preference for looming stimuli across neurons in the sSC and dSC of both
    species.
  statistics:
  - about: P. maniculatus, sSC against dPAG
    test: two-sided, two-sample Kolmogorov-Smirnov test
    p: 0.012
  - about: P. maniculatus, dSC against dPAG
    test: two-sided, two-sample Kolmogorov-Smirnov test
    p: 0.021
  - about: P. maniculatus, sSC against dSC
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.554
  - about: P. polionotus, sSC against dSC
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.162
  - about: P. polionotus, dPAG against sSC
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.072
  criterion: >-
    BSI as in P7. The legend's grouping of P-values assigns the KS test to the first two comparisons
    (left panel) and the estimation of P6 to the other three (right panel). Judged by P0. The direction
    for P. maniculatus, a higher index in the dPAG, follows the text.
- id: fig4f-escape-cells-visual
  statement: >-
    In the dPAG of P. maniculatus putative escape neurons respond more weakly to a loom without escape
    than other neurons, while in P. polionotus the two groups respond alike.
  source: Results, dPAG neurons encode different properties, paragraph 1; Fig. 4f
  quote: >-
    putative escape neurons in the dPAG of P. maniculatus had weak and delayed visual responses ... in P.
    polionotus , strong visual responses were observed across the sSC, dSC and dPAG, and putative escape
    neurons had similar visual responses to other neurons
  statistics:
  - {about: 'P. maniculatus, escape cells against other cells', test: two-sided Brunner-Munzel test, p: 0.006}
  - {about: 'P. polionotus, escape cells against other cells', test: two-sided Brunner-Munzel test, p: 0.667}
  criterion: >-
    Putative escape cells have Cb > 0 and Cb > Cn, with Cn the Spearman correlation of speed in escape
    trials with activity in trials without escape (Methods, Analysis of escape neurons). How the trials
    are paired for Cn is not fixed ("a shuffled set of trials"); Extended Data Fig. 5b uses activity
    during the first loom. Readings: (a) the mean over all pairs; (b) one random pairing, repeated over
    seeds. The measure is a cell's mean response during the first loom, in trials without escape,
    compared by the Brunner-Munzel test. The first loom is read as the 1 s expansion, or as expansion and
    0.5 s at full size. The legend gives the two P-values without species; the text fixes the order.
    Judged by P0. The delay of the response has no test in the paper and is reported.
- id: ed5d-escape-cells-visual-sc
  statement: >-
    In the superficial superior colliculus putative escape cells and other cells respond alike to the
    first loom in both species. In the deep layers they differ in P. maniculatus only.
  source: Extended Data Fig. 5d legend
  quote: >-
    Statistics compare mean response during first loom. sSC: P. maniculatus P = 0.345; P. polionotus P =
    0.206. dSC: P. maniculatus P = 0.028; P. polionotus P = 0.284
  statistics:
  - {about: 'sSC, P. maniculatus', test: two-sided Brunner-Munzel test, p: 0.345}
  - {about: 'sSC, P. polionotus', test: two-sided Brunner-Munzel test, p: 0.206}
  - {about: 'dSC, P. maniculatus', test: two-sided Brunner-Munzel test, p: 0.028}
  - {about: 'dSC, P. polionotus', test: two-sided Brunner-Munzel test, p: 0.284}
  criterion: >-
    As fig4f-escape-cells-visual, with its readings, in the two collicular regions. Judged by P0; the
    direction of the difference in the dSC of P. maniculatus is not stated and is reported.
- id: ed5e-selectivity-firing-rate
  statement: >-
    A selectivity index from maximum firing rates gives the same species difference in the dPAG.
  source: Results, dPAG neurons encode different properties, paragraph 1; Extended Data Fig. 5e
  quote: >-
    We found similar species differences in analyses of maximum firing rate, and with analyses based on
    linear regression
  statistics:
  - about: dPAG, between species
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.0001
    p_relation: "<"
    n: 169 cells of 6 P. maniculatus and 143 cells of 4 P. polionotus
  - {about: 'P. maniculatus, sSC against dSC', test: two-sided unpaired mean difference Gardner-Altman estimation, p: 0.062}
  - {about: 'P. polionotus, sSC against dSC', test: two-sided unpaired mean difference Gardner-Altman estimation, p: 0.321}
  - {about: 'P. maniculatus, dPAG against sSC', test: two-sided unpaired mean difference Gardner-Altman estimation, p: 0.0001, p_relation: "<"}
  - {about: 'P. polionotus, dPAG against sSC', test: two-sided unpaired mean difference Gardner-Altman estimation, p: 0.004}
  criterion: >-
    (FRb - FRv)/(FRb + FRv), with FRv the maximum rate in the first loom of trials without escape and FRb
    that during escape events (Methods, Behavioural selectivity index). The window of an escape event is
    read as the 2 s on either side of onset used for Cb. Whether the maximum is of the trial average or
    the average of each trial's maximum is open, and both are readings. Estimation as in P6. Judged by
    P0, with a higher dPAG index in P. maniculatus than in P. polionotus.
- id: fig4h-explained-variance
  statement: >-
    In a linear regression of dPAG activity on speed and stimulus the balance of variance explained by
    behaviour and by the stimulus differs between the species.
  source: Fig. 4g, 4h legend; Extended Data Fig. 5h legend
  quote: >-
    Relative explained variance (separate r 2 /combined r 2 ). Density along diagonal represents
    difference of proportion of explained variance (visual − behaviour). P = 3 × 10 −5
  statistics:
  - about: difference of relative explained variance, between species
    test: two-sided, two-sample Kolmogorov-Smirnov test
    p: 0.00003
  - about: difference of running and stimulus weights, between species
    test: two-sided, two-sample Kolmogorov-Smirnov test
    p: 0.00006
  criterion: >-
    Per dPAG cell, linear regression of z-scored spike count in 500 ms bins on z-scored speed and a 0 or 1
    stimulus trace, over the top three visual trials and all escape trials; cells with R2 > 0.1; relative
    explained variance is R2 of each single predictor over the full R2 (Methods, Linear regression
    analysis; Statistics). The legend does not name the area of these cells; the text presents them as
    evidence on the dPAG, and all areas pooled is the other reading. Fig. 4g keeps cells with a positive
    behaviour coefficient; whether Fig. 4h does is open, and both are readings. KS test of the
    difference between species. Reproduced when both tests have P < 0.05 and the shift is toward
    behaviour in P. maniculatus, as the text states for the selectivity analyses. The bins of 1, 1.5 and
    2 s, which the paper says do not change the result, are variants.
- id: ed5-periescape-correlations
  statement: >-
    During evoked escape, activity of putative escape neurons in the dPAG of P. maniculatus correlates
    differently with running speed and with the concurrent stimulus, and in P. polionotus it does not.
    The authors conclude that dPAG activity in P. polionotus stems largely from the stimulus.
  source: Results, dPAG neurons encode different properties, paragraph 1; Extended Data Fig. 5k, 5o, 5s
  quote: >-
    In P. polionotus , dPAG activity instead appears to originate largely from peri-escape exposure to
    visual stimuli
  statistics:
  - {about: 'sSC, P. maniculatus, speed against stimulus', test: two-sided Kolmogorov-Smirnov test, p: 0.00005}
  - {about: 'sSC, P. polionotus, speed against stimulus', test: two-sided Kolmogorov-Smirnov test, p: 0.383}
  - {about: 'dSC, P. maniculatus, speed against stimulus', test: two-sided Kolmogorov-Smirnov test, p: 0.00000000000002}
  - {about: 'dSC, P. polionotus, speed against stimulus', test: two-sided Kolmogorov-Smirnov test, p: 0.0002}
  - {about: 'dPAG, P. maniculatus, speed against stimulus', test: two-sided Kolmogorov-Smirnov test, p: 0.0005}
  - {about: 'dPAG, P. polionotus, speed against stimulus', test: two-sided Kolmogorov-Smirnov test, p: 0.124}
  criterion: >-
    Putative escape cells of fig4f-escape-cells-visual. Per cell, the Spearman correlation of residual
    activity around escape with running speed (Cb) and with the disc diameter over the same 4 s (Cp,
    Extended Data Fig. 5b). KS test of the two distributions within species and area. The legend does not
    say which two distributions its P-values compare; this reading follows the plotted pair. Judged by
    P0, with the dPAG deciding between partially and not reproduced.
- id: fig4i-spontaneous-escape
  statement: >-
    During spontaneous escapes dPAG activity follows running speed in P. maniculatus but not in P.
    polionotus.
  source: Results, dPAG neurons encode different properties, paragraph 2; Fig. 4i
  quote: >-
    we found the neural activity of the dPAG in P. maniculatus , but not in P. polionotus , to closely
    follow the running speed during spontaneous escapes
  statistics:
  - about: P. maniculatus, against a distribution with mean 0
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.000000000001
    n: 217 trials, 3 mice
  - about: P. polionotus, against a distribution with mean 0
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.561
    n: 194 trials, 3 mice
  - about: between species
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.0000000000000007
    n: 217 and 194 trials
  criterion: >-
    Events as in P7 without a stimulus onset in the previous 1 s; rates in 100 ms bins, z-scored with the
    mean of seconds -3 to -1 before onset and the SD of the recording; correlation of speed with activity
    from -2 to 2 s around onset; only trials with z > 2 in the event (Methods, Neural activity during
    locomotion; Spontaneous locomotion-activity correlation). The coefficient is not named for this
    analysis ('corr' in Matlab); readings are Pearson, that function's default, and Spearman, which
    Methods name for 'corr' under Statistics. The unit is open too; readings are each cell and event with
    z > 2, as "n = 217 trials" suggests, and each cell averaged over its events. Each species is compared
    with a Gaussian sample of mean 0 and the same variance, and the species with each other (P6). Judged
    by P0, with a positive mean in P. maniculatus. The threshold z > 4 is a variant that the paper says
    gives the same result.
- id: ed6-visual-responses-similar
  statement: >-
    In the monitor set-up neurons of both species prefer looming over dimming strongly and have similar
    response dynamics to looms of different speed.
  source: Results, dPAG neurons encode different properties, paragraph 2; Extended Data Fig. 6a to 6f
  quote: >-
    Neurons in both P. maniculatus and P. polionotus displayed similar visual responses, with a strong
    preference for looming over dimming stimuli, and similar response dynamics to looming stimuli of
    different expansion speeds
  criterion: >-
    Looming selectivity index (Pl - Pd)/(Pl + Pd) from average peak rates in 20 ms bins at full contrast,
    daylight conditions only (Methods, Looming selectivity index; Visual stimuli monitor set-up). The
    paper prints no number for it, and the legend's KS test comes without a P for this panel. Reproduced
    when the median index is above zero in both species and in every mouse. The KS test between species is
    reported and does not decide. The similarity of response dynamics has no measure in the paper and is
    left out of the outcome.
- id: ed6-spontaneous-stops
  statement: >-
    During spontaneous stops the correlation of activity with speed differs between species in the
    superficial and deep superior colliculus but not in the dPAG, where no clear relation is seen.
  source: Extended Data Fig. 6l, 6o, 6r legends
  quote: >-
    Same as j-l for dPAG neurons. No clear relationship with behaviour is apparent. P. maniculatus P =
    0.001; P. polionotus P = 0.075; across species P = 0.475
  statistics:
  - {about: 'sSC, P. maniculatus', test: two-sided Kolmogorov-Smirnov test, p: 0.02}
  - {about: 'sSC, P. polionotus', test: two-sided Kolmogorov-Smirnov test, p: 0.001}
  - {about: 'sSC, across species', test: two-sided Kolmogorov-Smirnov test, p: 0.000001}
  - {about: 'dSC, P. maniculatus', test: two-sided Kolmogorov-Smirnov test, p: 0.01}
  - {about: 'dSC, P. polionotus', test: two-sided Kolmogorov-Smirnov test, p: 0.01}
  - {about: 'dSC, across species', test: two-sided Kolmogorov-Smirnov test, p: 0.01}
  - {about: 'dPAG, P. maniculatus', test: two-sided Kolmogorov-Smirnov test, p: 0.001}
  - {about: 'dPAG, P. polionotus', test: two-sided Kolmogorov-Smirnov test, p: 0.075}
  - {about: 'dPAG, across species', test: two-sided Kolmogorov-Smirnov test, p: 0.475}
  criterion: >-
    As fig4i-spontaneous-escape, with its readings, for freezing onsets (a fall of more than 0.1 from a
    speed above 0.1 to below 0.05; Methods, Locomotion events). Two-sample KS tests; the sample each
    species is tested against is read as the Gaussian of mean 0 and equal variance of Methods,
    Spontaneous locomotion-activity correlation. Judged by P0.
- id: fig5g-opto-species
  statement: >-
    Optogenetic activation of the dPAG shifts the balance of acceleration over deceleration trials
    differently in the two species, while sham mice do not differ.
  source: Results, Functional manipulation of dPAG neurons, paragraph 1; Fig. 5g
  quote: >-
    the proportion of acceleration and deceleration trials differed between the species
  statistics:
  - about: sham mice, between species
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.788
    n: 6 P. maniculatus and 5 P. polionotus
  - about: ChR2 mice, between species
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.0004
    n: 7 P. maniculatus and 8 P. polionotus
  criterion: >-
    Per mouse, percentage of acceleration trials minus percentage of deceleration trials (P8). The
    denominator is all included trials with "other" (Methods, the three classes); acceleration and
    deceleration trials alone are the second reading. Estimation as in P6. The closing sentence of the
    legend calls the comparison "sham versus ChR", but P-values labelled sham and ChR can only compare
    the species. Judged by P0, with P. maniculatus higher.
- id: fig5h-opto-deceleration
  statement: >-
    Activating the dPAG raises the percentage of deceleration trials over sham in P. polionotus and not
    in P. maniculatus.
  source: Results, Functional manipulation of dPAG neurons, paragraph 1; Fig. 5h
  quote: >-
    P. polionotus displayed more deceleration trials (Fig. 5h ), and P. maniculatus displayed more
    acceleration trials (Fig. 5i ) during optogenetic stimulation, compared with controls
  statistics:
  - about: P. maniculatus, ChR2 against sham
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.933
    n: 7 ChR2 and 6 sham mice
  - about: P. polionotus, ChR2 against sham
    test: two-sided unpaired mean difference Gardner-Altman estimation
    p: 0.006
    n: 8 ChR2 and 5 sham mice
  criterion: >-
    Percentage of deceleration trials per mouse over all included trials (P8), estimation as in P6.
    Judged by P0, with ChR2 higher in P. polionotus.
- id: fig5i-opto-acceleration
  statement: >-
    Activating the dPAG raises the percentage of acceleration trials over sham in P. maniculatus and not
    in P. polionotus. The effect in P. maniculatus appears at laser powers up to 10 mW and not below 4
    mW.
  source: Results, Functional manipulation of dPAG neurons, paragraph 1; Fig. 5i
  quote: >-
    P. maniculatus displayed more acceleration trials (Fig. 5i ) during optogenetic stimulation, compared
    with controls
  statistics:
  - {about: 'all trials, P. maniculatus, ChR2 against sham', test: Gardner-Altman estimation, p: 0.048}
  - {about: 'all trials, P. polionotus, ChR2 against sham', test: Gardner-Altman estimation, p: 0.307}
  - {about: 'below 4 mW, P. maniculatus', test: Gardner-Altman estimation, p: 0.485}
  - {about: 'below 4 mW, P. polionotus', test: Gardner-Altman estimation, p: 0.956}
  - {about: 'below 10 mW, P. maniculatus', test: Gardner-Altman estimation, p: 0.045}
  - {about: 'below 10 mW, P. polionotus', test: Gardner-Altman estimation, p: 0.731}
  - {about: species by group interaction, test: ANOVA, p: 0.01}
  - {about: group, test: ANOVA, p: 0.052}
  - {about: species, test: ANOVA, p: 0.053}
  criterion: >-
    Percentage of acceleration trials per mouse (P8, both readings of the power bins), estimation as in
    P6. The legend calls the ANOVA two-way but lists "other P > 0.6", which a two-way design does not
    have. Readings: (a) species and group on all trials; (b) species, group and power bin. Judged by P0.
- id: fig5jk-laser-power
  statement: >-
    With rising laser power P. maniculatus accelerate more often and faster, while in P. polionotus the
    speed of both acceleration and deceleration events falls.
  source: Results, Functional manipulation of dPAG neurons, paragraph 1; Fig. 5i to 5k; Extended Data Fig. 9e, 9f
  quote: >-
    increasing laser power during optogenetic stimulation triggered more and faster acceleration events in
    P. maniculatus , whereas the speed of both acceleration and deceleration events decreased in P.
    polionotus
  statistics:
  - {about: 'maximum speed, adjSI > 0, <4 against <25 mW, P. maniculatus', test: two-sided Kolmogorov-Smirnov test, p: 0.017}
  - {about: 'maximum speed, adjSI > 0, <4 against <25 mW, P. polionotus', test: two-sided Kolmogorov-Smirnov test, p: 0.009}
  - {about: 'minimum speed, adjSI < 0, <4 against <25 mW, P. maniculatus', test: two-sided Kolmogorov-Smirnov test, p: 0.211}
  - {about: 'minimum speed, adjSI < 0, <4 against <25 mW, P. polionotus', test: two-sided Kolmogorov-Smirnov test, p: 0.000000001}
  criterion: >-
    Maximum speed of acceleration trials and minimum speed of deceleration trials per power bin (P8), KS
    test over trials between the lowest and the highest bin (Fig. 5 legend). The P-values of Fig. 5j and
    5k are not in the text. Those recorded are of Extended Data Fig. 9e and 9f, the same comparison with
    trials split by the sign of adjSI (ed9-adjusted-speed-index). Both splits are run and Fig. 5j and 5k
    decide. Reproduced when the highest bin has faster accelerations than the lowest in P. maniculatus,
    and slower accelerations and lower minimum speeds in P. polionotus, each at P < 0.05; partially
    reproduced when one or two of the three hold.
- id: ed9-adjusted-speed-index
  statement: >-
    The species difference is found again with the adjusted speed index. ChR2 shifts the acceleration
    distribution against sham in P. maniculatus only, and the deceleration distribution in both species.
  source: Results, Functional manipulation of dPAG neurons, paragraph 1; Extended Data Fig. 9a to 9d
  quote: >-
    These species differences in evoked behaviours were robust across different types of behaviour
    parameterization
  statistics:
  - {about: 'adjSI > 0, P. maniculatus, ChR2 against sham', test: two-sided Kolmogorov-Smirnov test, p: 0.024}
  - {about: 'adjSI > 0, P. polionotus, ChR2 against sham', test: two-sided Kolmogorov-Smirnov test, p: 0.237}
  - {about: 'adjSI < 0, P. maniculatus, ChR2 against sham', test: two-sided Kolmogorov-Smirnov test, p: 0.0002}
  - {about: 'adjSI < 0, P. polionotus, ChR2 against sham', test: two-sided Kolmogorov-Smirnov test, p: 0.00000007}
  criterion: >-
    adjSI = (behaviour - baseline)/(behaviour + baseline), behaviour centred on the speed extremum during
    the laser (Methods, Analysis of optogenetically induced behaviour). Baseline readings: (a) the 11
    frames (0.37 s) before the event (Methods); (b) the five frames around the preceding opposite
    extremum (Extended Data Fig. 9a legend). The behaviour window is five frames (same legend). Methods
    come first, so (a) is the main result. KS test over trials, ChR2 against sham. Judged by P0. The
    legend also reports that with the plain speed index acceleration does not differ from sham in either
    species (P = 0.747 and 0.907), and with the slope neither (P = 0.201 and 0.989); these are reported
    as variants, since the text calls the difference robust.
- id: ed8m-acceleration-from-still
  statement: >-
    When mice are still at laser onset, dPAG activation also produces stronger acceleration in P.
    maniculatus than in P. polionotus.
  source: Results, Functional manipulation of dPAG neurons, paragraph 1; Extended Data Fig. 8k to 8m
  quote: >-
    Similar species differences in acceleration could be triggered when mice were still
  statistics:
  - about: adjusted speed index of acceleration trials from still, between species
    test: two-sided, two-sample Kolmogorov-Smirnov test
    p: 0.001
  - about: interaction of species and acceleration, percentage of trials
    test: ANOVA
    p: 0.067
  criterion: >-
    Trials that start from being still, ChR2 mice. The paper does not define "still"; the freezing limit of
    3.28 cm/s and the 10 cm/s exclusion limit of Methods over the 0.5 s before the laser are the readings.
    Adjusted speed index as in ed9-adjusted-speed-index. Reproduced when the KS test has P < 0.05 with
    higher values in P. maniculatus. The ANOVA, which the paper reports as not significant, is
    reported and does not decide.
- id: fig5n-control-species-difference
  statement: >-
    In the chemogenetic experiment control P. maniculatus escape earlier than control P. polionotus.
  source: Results, Functional manipulation of dPAG neurons, paragraph 2; Fig. 5m, 5n
  quote: >-
    saline-injected P. maniculatus escaped earlier and with greater vigour than P. polionotus
  criterion: >-
    Trials and test as in P9, escape onset of control P. maniculatus against control P. polionotus.
    "Saline-injected" allows the hM4D(Gi) mice given saline alone; the legend's control group adds mCherry
    mice given CNO. Both are readings. The text does not print the P (it is only in the panel). Reproduced
    when the KS test has P < 0.05 with earlier escape in P. maniculatus. "Greater vigour" has no test in
    the text; the average speed traces of Fig. 5m are reported.
- id: fig5n-cno-delays-escape
  statement: >-
    Chemogenetic inhibition of the dPAG delays escape in P. maniculatus, so that its cumulative
    proportion of escape can no longer be told apart from that of P. polionotus.
  source: Results, Functional manipulation of dPAG neurons, paragraph 2; Fig. 5n
  quote: >-
    CNO-injected P. maniculatus delayed the onset of escape, such that the cumulative proportion of escape
    in CNO-injected P. maniculatus was no longer distinguishable from that in P. polionotus
  criterion: >-
    Trials and test as in P9. Two parts: the KS test of escape onset between CNO and control P.
    maniculatus has P < 0.05 with later escape under CNO; and the KS test between CNO P. maniculatus and P.
    polionotus has P of at least 0.05. The P. polionotus group is read as (a) control or (b) CNO mice. The
    P-values are only in the panel. Reproduced when both parts hold; partially reproduced when one does.
- id: fig5n-cno-freezing-unchanged
  statement: >-
    Inhibition of the dPAG has little effect on the cumulative proportion of freezing.
  source: Results, Functional manipulation of dPAG neurons, paragraph 2; Fig. 5n
  quote: >-
    inhibition of dPAG neurons had little effect on the cumulative proportion of freezing behaviour
  criterion: >-
    A claim of absence, judged on the KS test of the Fig. 5 legend at 0.05, freezing onset in CNO against
    control trials within each species (P9). The P-values are only in the panel. Reproduced when neither
    species differs; not reproduced when one does.
- id: ed7d-aav-excitatory
  statement: >-
    The AAV2 vector with the CamKII promoter labels predominantly excitatory neurons of the dPAG, to a
    similar extent in both species.
  source: Results, Functional manipulation of dPAG neurons, paragraph 1; Extended Data Fig. 7d
  quote: >-
    in predominantly excitatory neurons, under the control of the CamKII promoter (Fig. 5a and Extended
    Data Figs. 7 – 9 )
  criterion: >-
    Percentage of AAV2-positive cells that express VGluT2 or Gad1, three mice per species, compared
    between species with a linear fixed effects model (Extended Data Fig. 7d legend, which defines "n.s."
    and prints no P). The unit is the mouse or the section, and both are readings. Reproduced when the
    VGluT2 percentage is above the Gad1 percentage in both species and neither differs between species at
    0.05; partially reproduced when only the first holds.
- id: ed10-intrinsic-excitability
  statement: >-
    dPAG neurons of the two species do not differ in input resistance, capacitance, membrane potential,
    rheobase, firing rate sensitivity or firing rate threshold.
  source: Discussion, paragraph 4; Extended Data Fig. 10c to 10i
  quote: >-
    neurons in the dPAG of P. maniculatus and P. polionotus exhibit similar levels of intrinsic
    excitability
  statistics:
  - {about: input resistance, test: 'two-sided, two-sample Kolmogorov-Smirnov test', p: 0.60, n: 52 P. maniculatus and 47 P. polionotus neurons}
  - {about: membrane capacitance, test: 'two-sided, two-sample Kolmogorov-Smirnov test', p: 0.15}
  - {about: membrane potential, test: 'two-sided, two-sample Kolmogorov-Smirnov test', p: 0.88}
  - {about: rheobase, test: 'two-sided, two-sample Kolmogorov-Smirnov test', p: 0.42}
  - {about: firing rate sensitivity, test: 'two-sided, two-sample Kolmogorov-Smirnov test', p: 0.18}
  - {about: firing rate threshold, test: 'two-sided, two-sample Kolmogorov-Smirnov test', p: 0.38}
  criterion: >-
    A claim of absence, judged on the KS test over neurons for each of the six parameters at 0.05 (Extended
    Data Fig. 10 legend). Reproduced when none is significant; not reproduced when one is.
E
python tools/claims_check.py claims/baier-2025.yaml paper/10.1038-s41586-025-09241-2.txt; grep -n -i -w rather claims/baier-2025.yaml; grep -n "—" claims/baier-2025.yaml; awk 'length>112' claims/baier-2025.yaml | wc -l; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import re
p='claims/baier-2025.yaml';s=open(p).read()
i=s.index("- id: fig2a-escape-rises-with-contrast"); j=s.index("  criterion: >-",i); k=s.index("- id: fig2-threshold-twofold")
s=s[:j]+"""  criterion: >-
    The paper reports no test of the trend. Escape as in P1. Reproduced when the proportion escaping is
    higher at 100% than at 32% contrast in both species; partially reproduced when it is in one. This
    comparison of the ends is the registry's, since the printed counts do not rise at every step (10 of
    27, 24 of 25 and 25 of 27 in P. maniculatus, 12 of 41, 6 of 28 and 22 of 32 in P. polionotus at 32,
    72 and 100%). The proportions at all contrasts are listed.
"""+s[k:]
open(p,'w').write(s)
E
python $TMPDIR/fix.py; python tools/claims_check.py claims/baier-2025.yaml paper/10.1038-s41586-025-09241-2.txt | tail -1
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/baier-2025.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','statistics','criterion','expected')],len({x['id'] for x in c}))
E
grep -oE "4\*10 −5|4\*10 −6|5\*10 −9|3\*10 −6|8\*10 −4|6\*10 −5|5\*10 −5|2\*10 −4|7\*10 −8" paper/*.txt | sort | uniq -c; git status --short claims
rm -rf $TMPDIR/pg* $TMPDIR/chr $TMPDIR/*.py $TMPDIR/art.html $TMPDIR/e.pdf $TMPDIR/f.html $TMPDIR/p0.bin $TMPDIR/s.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The command was blocked because of its cleanup `rm` step, so nothing in it ran. The temp files are outside the repo and can stay. I'll make the edit without any deletion.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/baier-2025.yaml",
 "old_string": "    The paper reports no test of the trend. Escape as in P1. Reproduced when, in each species, the\n    proportion is higher at 72% than at 32% or equal to it, higher at 100% than at 72%, and higher at\n    100% than at 32%; for P. maniculatus, already at 24 of 25 at 72%, a value at 100% within 10% of that\n    at 72% also counts. The paper's own counts give 29%, 21% and 69% in P. polionotus, so for that\n    species the step from 32% to 72% is not required and is reported. The proportions at all contrasts\n    are listed.",
 "new_string": "    The paper reports no test of the trend. Escape as in P1. Reproduced when the proportion escaping is\n    higher at 100% than at 32% contrast in both species; partially reproduced when it is in one. This\n    comparison of the ends is the registry's, since the printed counts do not rise at every step (10 of\n    27, 24 of 25 and 25 of 27 in P. maniculatus, 12 of 41, 6 of 28 and 22 of 32 in P. polionotus at 32,\n    72 and 100%). The proportions at all contrasts are listed."
}
```

```
The file claims/baier-2025.yaml has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	# Claims for Baier et al. (2025), "The neural basis of species-specific defensive behaviour in
2	# Peromyscus mice", Nature, doi:10.1038/s41586-025-09241-2. Tested on Dryad doi:10.5061/dryad.q2bvq83xc.
3	#
...
367	    As the contrast level increased, the proportion of escaping mice increased in both species, but the
368	    rate of change differed between the species
369	  criterion: >-
[your edit]
375	- id: fig2-threshold-twofold
376	  statement: >-
377	    P. maniculatus switch from freezing to escape at an approximately twofold lower threat intensity than
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/baier-2025.yaml paper/10.1038-s41586-025-09241-2.txt
python -c "
import yaml
c=yaml.safe_load(open('claims/baier-2025.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','statistics','criterion','expected')],len({x['id'] for x in c}))"
grep -oE "4\*10 −5|4\*10 −6|5\*10 −9|3\*10 −6|8\*10 −4|6\*10 −5|5\*10 −5|2\*10 −4|7\*10 −8" paper/10.1038-s41586-025-09241-2.txt | sort | uniq -c
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/baier-2025.yaml` with 60 claims; it is ready for the second reader's check. All 60 quotes match the paper word for word.

**Text read**
- **Paper:** the version of record (PMC12422964): main text, Methods, and all legends, including Extended Data Figs. 1 to 10.
- **Supplement:** it is only the Nature Reporting Summary, which adds no results.

**Counts**

| | Claims |
|---|---|
| With a quote | 60 |
| With a criterion | 60 |
| With statistics (136 values) | 45 |
| With expected values | 12 |

The checker exits with 10 "value not found" reports and no other problems. All ten are P values printed as `4*10 −5` in the Extended Data legends, a form it does not recognise. I confirmed each by reading.

**Settled from the paper's own numbers**
- **Chi-squared tests:** they use Yates's correction, which the paper never says. The corrected test gives all eight P values that have printed counts; the uncorrected test gives none.
- **Escape into the hut:** a logistic Wald test gives the printed P = 0.017.

**Details the paper leaves open, with the readings named**
- **Escape and freezing:**
  - the time window: expansion only or the whole stimulus
  - whether a mouse that escapes can also count as freezing
  - which mice enter the onset tests: those that escaped or all
- **Twofold threshold:** where escape crosses freezing, or where half the mice escape.
- **FOS models:** the formula, the unit (section or mouse), how the 1.5-fold was computed, and the axis and correction for the dPAG ranges.
- **smFISH:** which contrasts are adjusted together.
- **Recordings:**
  - selectivity indices outside −1 to 1
  - the shuffled pairing for escape cells
  - the unnamed multiple-comparison correction
  - for spontaneous escape, Pearson or Spearman, and cell-event or cell as the unit
- **Optogenetics:** separate or cumulative laser power bins, the ANOVA design, the speed index baseline and the definition of "still". Trials were classed partly by eye, so the authors' labels are needed.
- **Chemogenetics:** all trials or the first only, and which control group.

**Missing or not read**
- **Code:** it exists only inside the Dryad deposit, which I was told not to open. It may settle several open details, so the author should read it.
- **Figure images:** they were not supplied, and downloads from Nature and PubMed Central were blocked. P values for Fig. 5j, 5k and 5n and Extended Data Fig. 7d are not in the text. Those claims are judged on the paper's named test at 0.05.
- **Extended Data:** the Reporting Summary says the deposit covers "key panels of figures 1-5", so data for the Extended Data claims may be absent.

One command was denied because it included deleting temporary files. I made its edit and checks separately, and the files remain in the temp directory outside the repository.

## End of run

39 turns, 6 minutes, $2.86 at API prices, result: success.
