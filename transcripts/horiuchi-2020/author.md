# horiuchi-2020 · author · run 51898420722

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts tools docs docs/archives entries/fouke-2025; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/horiuchi-2020.yaml docs/archives/figshare.md README.md
```

```
<persisted-output>
Output too large (80.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/88462123-d9d7-4558-a996-f4d8512d2191/tool-results/biplbq1y5.txt

Preview (first 2KB):
Sat Dec 26 04:56:52 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 97 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat claims/horiuchi-2020.yaml docs/archives/figshare.md README.md; ls paper docs docs/archives tools entries/fouke-2025; wc docs/*.md
```

```
<persisted-output>
Output too large (49.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/88462123-d9d7-4558-a996-f4d8512d2191/tool-results/by1kmd7ub.txt

Preview (first 2KB):
# Claims for Horiuchi, Agetsuma et al. (2020), Nature Communications, "CMOS-based bio-image sensor
# spatially resolves neural activity-dependent proton dynamics in the living brain", on Figshare
# item 11378433.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record (open access, PMC7002452), as served by Europe PMC, in
# paper/10.1038-s41467-020-14571-y.txt: main text, legends, Methods and Statistics, with the
# Supplementary Information (Supplementary Figs. 1 to 4 and their legends) appended. The text file
# drops Eqs. 1 to 7 of the Methods; they were read from the JATS XML of the same article at
# Europe PMC. No PDF of the main article was supplied, so Figs. 1 to 5 were read from their
# legends and the Results, not from the images. The Peer Review File and the Reporting Summary
# were not supplied; no claim rests on them. The dataset was known by its title only.
#
# Code read: none. The paper links no analysis code (analysis was in MATLAB, Methods) and has no
# code availability statement.
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/horiuchi-2020.yaml"
}
```

```
1	# Claims for Horiuchi, Agetsuma et al. (2020), Nature Communications, "CMOS-based bio-image sensor
2	# spatially resolves neural activity-dependent proton dynamics in the living brain", on Figshare
3	# item 11378433.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record (open access, PMC7002452), as served by Europe PMC, in
8	# paper/10.1038-s41467-020-14571-y.txt: main text, legends, Methods and Statistics, with the
9	# Supplementary Information (Supplementary Figs. 1 to 4 and their legends) appended. The text file
10	# drops Eqs. 1 to 7 of the Methods; they were read from the JATS XML of the same article at
11	# Europe PMC. No PDF of the main article was supplied, so Figs. 1 to 5 were read from their
12	# legends and the Results, not from the images. The Peer Review File and the Reporting Summary
13	# were not supplied; no claim rests on them. The dataset was known by its title only.
14	#
15	# Code read: none. The paper links no analysis code (analysis was in MATLAB, Methods) and has no
16	# code availability statement.
17	#
18	# Data the paper used. A CMOS proton image sensor, 128 x 32 pixels at 23.55 um pitch, 50 frames
19	# per s. Its voltage at each pixel is converted to pH with a voltage to pH standard curve. In vivo:
20	# n = 9 experiments in male C57BL/6 mice of 8 to 10 weeks, sensor inserted in the left V1 to about
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/figshare.md; ls paper docs docs/archives tools entries/fouke-2025 papers questions| head -150; cat papers/datasets/horiuchi-2020.yaml papers/author-notes/horiuchi-2020.yaml questions/horiuchi-2020.yaml; wc docs/design.md README.md paper/* entries/fouke-2025/* attempts/fouke-2025-01.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://api.figshare.com/v2/articles/11378433/versions/1 | python3 -m json.tool; curl -s https://api.figshare.com/v2/articles/11378433/versions
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-020-14571-y.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; head -80 entries/fouke-2025/omr.py; head -200 attempts/fouke-2025-01.yaml; cat docs/design.md | head -290
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/88462123-d9d7-4558-a996-f4d8512d2191/tool-results/bqjnh6bmk.txt

Preview (first 2KB):
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
which python uv; python --version; python -c "import openpyxl,pandas,fsspec,scipy,tifffile,statsmodels"; mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import fsspec,io,openpyxl
b=fsspec.open("https://ndownloader.figshare.com/files/20222829",block_size=2**20).open().read()
wb=openpyxl.load_workbook(io.BytesIO(b))
for ws in wb:
    print("=====",ws.title,ws.dimensions, ws.sheet_state, len(ws._charts))
    for i,r in enumerate(ws.iter_rows(max_row=14,max_col=16,values_only=True)): print(r)
E
uv run --no-project --with openpyxl --with fsspec --with aiohttp --with requests python $TMPDIR/w/ls.py
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Python 3.13.18
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import openpyxl,pandas,fsspec,scipy,tifffile,statsmodels
ModuleNotFoundError: No module named 'openpyxl'
Downloading aiohttp (1.8MiB)
 Downloaded aiohttp
Installed 16 packages in 11ms
===== Fig. 2 A1:JC261 visible 0
('Fig. 2c Change in pH (mouse)', None, None, None, None, None, None, None, None, None, None, None, None, None, None, None)
('angle0', None, None, None, None, None, None, None, None, None, None, None, None, None, None, None)
(-0.00783180456387405, -0.00681060691609942, 0.000713385197939731, 0.00224000664937107, -0.0211797767452995, -0.000162309252452607, -0.0083338316677547, -0.00122040886453303, -0.00665460409630159, -0.028746925472211, 0.000253500818133447, -3.35358168343375e-05, -0.0182563386323842, 0.000571553749272771, 0.000675534537149166, 0.00213558672133685)
(0.000323280100879501, 0.00141617563502284, -0.000647683047550795, -0.00132864343783537, -0.000918149928447886, 0.000185606622386671, 0.000161806988884957, -0.000216326575158498, -0.000152833429065683, 0.000223548027800136, 0.000369082489675602, -0.000562994210763834, -8.74677333307563e-05, 0.000343880117989007, -0.000102148769763742, -0.000320915561334697)
(0.0146721710801774, 0.00237304239924407, 0.000279339365591014, -0.000380978719336558, -0.000223958610053209, 0.000175205266173959, 0.000214842293770571, -5.5351981488554e-05, -0.000322027342129651, 0.000938627439119103, 0.000841950544957004, 0.000305997536637877, -0.00047754269585502, 0.000145960416369089, -5.57715762189368e-05, -1.26323189449107e-06)
(-0.00305442911613037, -0.000836501839623376, -0.000415856747302216, -4.6841013599969e-05, -0.000414431364700449, -0.000143735379527931, -0.000132015083806327, 0.000163359758911319, -0.0001175947560191, -0.000242199085398787, 0.000227204348131197, -0.000131911528447635, 7.47493378981737e-05, 3.81456978523
[... 68 more lines not kept]
```

**Agent**

Small dataset. Now the full layout of every sheet.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ls2.py <<'E'
import fsspec,io,openpyxl
b=fsspec.open("https://ndownloader.figshare.com/files/20222829",block_size=2**20).open().read()
wb=openpyxl.load_workbook(io.BytesIO(b))
print(wb.properties.creator,wb.properties.created,wb.defined_names)
for ws in wb:
    print("=====",ws.title,ws.dimensions)
    n=0
    for r in ws.iter_rows():
        for c in r:
            if isinstance(c.value,str): print(c.coordinate,repr(c.value),end="; ")
            if c.comment: print("COMMENT",c.comment.text)
    print()
    # blocks: runs of rows with numeric
    prev=None
    for i,r in enumerate(ws.iter_rows(values_only=True),1):
        idx=[j for j,v in enumerate(r) if isinstance(v,(int,float))]
        seg=[]
        for j in idx:
            if seg and j==seg[-1][1]+1: seg[-1][1]=j
            else: seg.append([j,j])
        k=str(seg)
        if k!=prev: print(i,seg)
        prev=k
for s in ("Fig. 4","Fig. 5"):
    for r in wb[s].iter_rows(values_only=True): print(r)
ws=wb["Supplementary Figure 1"]
for r in ws.iter_rows(min_row=128,values_only=True): print(r[:5])
E
uv run --no-project --with openpyxl --with fsspec --with aiohttp --with requests python $TMPDIR/w/ls2.py
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/88462123-d9d7-4558-a996-f4d8512d2191/tool-results/bqjnh6bmk.txt | head -330; cat docs/archives.md | head -80; python tools/entry.py --help; ls schemas
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/pdf.py <<'E'
import fitz,sys,glob
d=fitz.open(glob.glob('paper/*.pdf')[0])
for i in range(1,5): d[i].get_pixmap(dpi=110).save(f"{sys.argv[1]}/p{i+1}.png")
E
uv run --no-project --with pymupdf python $TMPDIR/w/pdf.py $TMPDIR/w; echo $TMPDIR
```

```
- 2019-12-05 10:52:28 {}
===== Fig. 2 A1:JC261
A1 'Fig. 2c Change in pH (mouse)'; A2 'angle0'; AH2 'angle45'; BO2 'angle90'; CV2 'angle135'; EC2 'angle180'; FJ2 'angle225'; GQ2 'angle270'; HX2 'angle315'; A132 'Fig. 2d Change in pH (HEPES)'; A133 'angle0'; AH133 'angle45'; BO133 'angle90'; CV133 'angle135'; EC133 'angle180'; FJ133 'angle225'; GQ133 'angle270'; HX133 'angle315'; 
1 []
3 [[0, 31], [33, 64], [66, 97], [99, 130], [132, 163], [165, 196], [198, 229], [231, 262]]
131 []
134 [[0, 31], [33, 64], [66, 97], [99, 130], [132, 163], [165, 196], [198, 229], [231, 262]]
===== Fig. 4 A1:S20
A1 'Fig.4a %pixels'; A2 'Acid'; K2 'Alkali'; B3 'angle0'; C3 'angle45'; D3 'angle90'; E3 'angle135'; F3 'angle180'; G3 'angle225'; H3 'angle270'; I3 'angle315'; L3 'angle0'; M3 'angle45'; N3 'angle90'; O3 'angle135'; P3 'angle180'; Q3 'angle225'; R3 'angle270'; S3 'angle315'; A4 'sample1'; K4 'sample1'; A5 'sample2'; K5 'sample2'; A6 'sample3'; K6 'sample3'; A7 'sample4'; K7 'sample4'; A8 'sample5'; K8 'sample5'; A9 'sample6'; K9 'sample6'; A10 'sample7'; K10 'sample7'; A11 'sample8'; K11 'sample8'; A12 'sample9'; K12 'sample9'; A15 'Fig.4b %pixels'; A16 'Acid'; K16 'Alkali'; B17 'angle0'; C17 'angle45'; D17 'angle90'; E17 'angle135'; F17 'angle180'; G17 'angle225'; H17 'angle270'; I17 'angle315'; L17 'angle0'; M17 'angle45'; N17 'angle90'; O17 'angle135'; P17 'angle180'; Q17 'angle225'; R17 'angle270'; S17 'angle315'; A18 'sample1'; K18 'sample1'; A19 'sample2'; K19 'sample2'; A20 'sample3'; K20 'sample3'; 
1 []
4 [[1, 8], [11, 18]]
13 []
18 [[1, 8], [11, 18]]
===== Fig. 5 A1:I21
A1 'Fig.5b Number of pH changed pixels'; B2 'angle0'; C2 'angle45'; D2 'angle90'; E2 'angle135'; F2 'angle180'; G2 'angle225'; H2 'angle270'; I2 'angle315'; A3 'HEPES1'; A4 'HEPES2'; A5 'HEPES3'; A7 'Mouse1'; A8 'Mouse2'; A9 'Mouse3'; A10 'Mouse4'; A11 'Mouse5'; A12 'Mouse6'; A13 'Mouse7'; A14 'Mouse8'; A15 'Mouse9'; A18 'Fig.5c Number of pH changed pixels'; B19 'angle0'; C19 'angle45'; D19 'angle90'; E
[... 79 more lines not kept]
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 458 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ex.py <<'E'
import fsspec,io,openpyxl,numpy as np
from scipy import stats
np.set_printoptions(precision=4,suppress=True,linewidth=170)
b=fsspec.open("https://ndownloader.figshare.com/files/20222829",block_size=2**20).open().read()
wb=openpyxl.load_workbook(io.BytesIO(b),data_only=True)
G={ws.title:np.array([[v if isinstance(v,(int,float)) else np.nan for v in r] for r in ws.iter_rows(values_only=True)],float) for ws in wb}
A=[0,45,90,135,180,225,270,315]
f=G["Fig. 2"]
M=np.stack([f[2:130,33*k:33*k+32] for k in range(8)]); H=np.stack([f[133:261,33*k:33*k+32] for k in range(8)])
for n,X in(("mouse",M),("hepes",H)):
    print(n,X.shape,np.isnan(X).sum(),"maxabs sum over angles",np.abs(X.sum(0)).max(), "range",X.min(),X.max(),"zeros",(X==0).sum())
    print(" mean",X.mean((1,2))*1e4);print(" med ",np.median(X,(1,2))*1e4);print(" sd",X.std((1,2))*1e4)
lo,hi=np.percentile(H,[2.5,97.5],axis=(1,2)); print("H 95",lo*1e4,hi*1e4)
print("mouse out acid%",(M<lo[:,None,None]).mean((1,2))*100,"alk",(M>hi[:,None,None]).mean((1,2))*100)
m,s=H.mean((1,2)),H.std((1,2))
print("1.96sd mouse acid",(M<(m-1.96*s)[:,None,None]).mean((1,2))*100,(M>(m+1.96*s)[:,None,None]).mean((1,2))*100)
print("1.96sd hepes acid",(H<(m-1.96*s)[:,None,None]).mean((1,2))*100,(H>(m+1.96*s)[:,None,None]).mean((1,2))*100)
print("F4a",G["Fig. 4"][3:12,1:9]);print(G["Fig. 4"][3:12,11:19]);
# row profile
print("row sd mouse (over angles, cols) *1e4", (M.std((0,2))*1e4)); print("hepes",H.std((0,2))*1e4)
print("col sd", M.std((0,1))*1e4)
f5=G["Fig. 5"]; h=f5[2:5,1:9]; mo=f5[6:15,1:9]
print("means match 5c",np.abs(h.mean(0)-f5[19,1:9]).max(),np.abs(mo.mean(0)-f5[20,1:9]).max())
Y=np.r_[h,mo].ravel(); g=np.r_[np.zeros(24),np.ones(72)]; a=np.tile(np.arange(8),12)
def rss(X): 
    return ((Y-X@np.linalg.lstsq(X,Y,rcond=None)[0])**2).sum(), np.linalg.matrix_rank(X)
D=np.eye(8)[a]; one=np.ones((96,1)); G_=g[:,None]
r_a,ka=rss(D); r_g,kg=rss(np.c_[one,G_]); r_ag,kag=rss(np.c_[D,G_]); r_f,kf=rss(np.c_[D,D*G_])
F=lambda r0,k0,r1,k1,re,ke:( (r0-r1)/(k1-k0)/(re/(96-ke)), k1-k0, 96-ke)
for nm,t in (("main add",F(r_a,ka,r_ag,kag,r_ag,kag)),("main int typeII",F(r_a,ka,r_ag,kag,r_f,kf)),("inter",F(r_ag,kag,r_f,kf,r_f,kf))): print(nm,t,stats.f.sf(*t))
# type III
z=np.where(g==1,1,-1.)[:,None]; C=np.eye(8)[a][:,:7]-np.eye(8)[a][:,7:]
r0,k0=rss(np.c_[one,C,C*z]); t=F(r0,k0,r_f,kf,r_f,kf);print("typeIII",t,stats.f.sf(*t))
print("oneway",stats.f_oneway(h.ravel(),mo.ravel()))
print("t72/24",stats.ttest_ind(mo.ravel(),h.ravel()),stats.ttest_ind(mo.ravel(),h.ravel(),equal_var=False))
print("t9/3",stats.ttest_ind(mo.mean(1),h.mean(1)),stats.ttest_ind(mo.mean(1),h.mean(1),equal_var=False))
print("t 8v8",stats.ttest_ind(mo.mean(0),h.mean(0)))
s1=G["Supplementary Figure 1"]; V=np.stack([s1[2:130,33*k:33*k+32] for k in range(3)])
print(V.min((1,2)),V.max((1,2)),V.mean((1,2)),np.median(V,(1,2)),V.std((1,2),ddof=1))
print("mid 5",V[:,62:67,14:18].mean((1,2))); print("rowmed 9.18",np.median(V[0],1)); print(np.median(V[2],1))
sd=s1[133:145,1:4];print("mean",sd.mean(0),"med",np.median(sd,0),"sd",sd.std(0,ddof=1),"first10",sd[:10].mean(0),sd[:10].std(0,ddof=1))
s4=G["Supplementary Figure 4"]; 
for i in (2,14,26): print(s4[i,1:5],s4[i,345:349]); 
for i in (3,15,27):
    X=s4[i:i+9,1:349]; md=np.median(X,0); print(i,np.isnan(X).sum(),X[:,:100].mean(1)*1e4); print((md[::10]*1e4))
    print("91-115",md[88:125]*1e4)
np.savez("/tmp/claude-1001/w/d.npz",M=M,H=H,V=V,s4=s4)
E
uv run --no-project --with openpyxl --with fsspec --with aiohttp --with requests --with scipy python $TMPDIR/w/ex.py
```

```
Downloading scipy (33.7MiB)
 Downloaded scipy
Installed 18 packages in 26ms
mouse (8, 128, 32) 0 maxabs sum over angles 1.5716594692349872e-15 range -0.106705146144284 0.118459237473883 zeros 0
 mean [-0.8928 -0.2735  2.1771  4.3992 -3.2635 -2.8213 -3.8342  4.509 ]
 med  [ 0.5244 -0.922   1.985   0.3625 -0.1662 -0.6394 -0.4766 -0.7066]
 sd [26.3584 27.4198 31.6898 37.7485 29.9306 30.0632 34.3254 36.1671]
hepes (8, 128, 32) 0 maxabs sum over angles 9.347449030083776e-16 range -0.053636590375256 0.0297561907387059 zeros 0
 mean [ 0.5952 -0.1057  0.0337 -0.1247 -0.0712  0.1841 -0.0659 -0.4454]
 med  [ 0.2604 -0.0625  0.0023  0.0124 -0.0814  0.0454 -0.1079 -0.1837]
 sd [6.8439 4.3024 6.2141 5.8462 7.6478 5.205  6.3143 9.6025]
H 95 [-4.6585 -5.6314 -5.0927 -5.2733 -5.4594 -5.1975 -5.5103 -5.7081] [5.5935 5.1298 5.2803 5.4127 5.0786 5.4232 5.0698 4.9809]
mouse out acid% [8.2275 8.7891 5.2734 4.6143 8.4229 9.3506 8.6182 5.957 ] alk [ 8.252   5.8105 17.2119  9.1553  6.0547  4.5654  4.6387  8.667 ]
1.96sd mouse acid [3.125  3.54   2.9297 1.5625 4.126  4.0039 4.1504 0.8301] [2.1973 3.7842 2.9785 4.6631 1.5625 2.0508 1.4404 4.1016]
1.96sd hepes acid [0.0488 0.8057 0.3906 0.3174 0.2441 0.2441 0.2441 0.2686] [0.5615 0.5127 0.2197 0.2686 0.293  0.5127 0.3906 0.0488]
F4a [[ 1.5625  2.5879  0.8301  1.0254  1.5137  1.6357  1.416   0.6592]
 [ 6.2744  2.1484  2.7832  2.2705  0.8301  0.9033  1.0498  1.0742]
 [ 1.7578  1.6357  1.1719  0.5371  0.9766  1.2451  1.9043  0.6592]
 [ 4.4434  8.2275  2.1973  2.9053  4.4434  5.127   4.5654  5.1025]
 [ 2.9053  3.54    5.7617  2.3682  3.8574  8.374   3.4424  2.6855]
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ex2.py <<'E'
import numpy as np, itertools
from scipy import stats
from scipy.optimize import least_squares, nnls
np.set_printoptions(precision=4,suppress=True,linewidth=170)
d=np.load("/tmp/claude-1001/w/d.npz"); M,H,V,s4=d["M"],d["H"],d["V"],d["s4"]
T={"alk":s4[3:12,1:349],"acid":s4[15:24,1:349],"neu":s4[27:36,1:349]}
print("baseline zero crossing: |cumulative mean| by N")
for n,X in T.items():
    c=np.abs(np.cumsum(X,1)/np.arange(1,349)); 
    N=np.arange(70,115); print(n,N[np.argsort(np.median(c[:,69:114],0))[:4]],np.median(c[:,69:114],0).min(), [int(np.argmin(c[i,20:200])+21) for i in range(9)], c[:,84:90].max(0))
# change points on median traces
for n in("alk","acid"):
    md=np.median(T[n],0); j=[abs(md[i:i+5].mean()-md[i-5:i].mean()) for i in range(5,343)]; o=np.argsort(j)[::-1][:12]+5; print(n,"jump frames (0-based idx of first after)",o)
    print(md[80:95]*1e4); print(md[168:182]*1e4)
def fit(t,Y,const):
    # variable projection over grid + refine
    def des(p): 
        c=[1-np.exp(-t/np.exp(q)) for q in p]
        if const: c.append(np.ones_like(t))
        return np.stack(c,1)
    def res(p): 
        X=des(p); b=np.linalg.lstsq(X,Y,rcond=None)[0]; return Y-X@b
    best=None
    for a,b in itertools.product(np.log([.03,.1,.25,.6]),np.log([1.,3,8,20,60])):
        r=least_squares(res,[a,b],bounds=(np.log(1e-3),np.log(1e4)))
        if best is None or r.cost<best.cost: best=r
    X=des(best.x); return np.sort(np.exp(best.x)), np.linalg.lstsq(X,Y,rcond=None)[0]*1e4,best.cost
for rate,on in((43.5,87),(50.,87),(50.,100)):
  for n in("alk","acid"):
    X=T[n]; md=np.median(X,0)
    stim=int(round(2*rate)); 
    pk=on+np.argmax(np.abs(md[on:on+stim]))
    for en,end in(("stim end",on+stim),("peak",pk+1)):
      for first in (0,1):
        t=(np.arange(on,end)-on+first)/rate
        for tr,Y in(("median",md[on:end]),("mean",X.mean(0)[on:end])):
          for c in(0,1):
            print(rate,on,n,en,end-on,"t0=",first,tr,"const" if c else "nocon",*fit(t,Y,c))
E
uv run --no-project --with scipy python $TMPDIR/w/ex2.py
cat > $TMPDIR/w/ex3.py <<'E'
import numpy as np
np.set_printoptions(precision=3,suppress=True,linewidth=170)
d=np.load("/tmp/claude-1001/w/d.npz"); M,H,V=d["M"],d["H"],d["V"]
import fsspec,io,openpyxl
b=fsspec.open("https://ndownloader.figshare.com/files/20222829",block_size=2**20).open().read()
ws=openpyxl.load_workbook(io.BytesIO(b))["Fig. 4"]; g=np.array([[v if isinstance(v,(int,float)) else np.nan for v in r] for r in ws.iter_rows(values_only=True)],float)
br=np.stack([g[3:12,1:9],g[3:12,11:19]]); sa=np.stack([g[17:20,1:9],g[17:20,11:19]])
print("integer counts",np.abs(br*40.96-np.round(br*40.96)).max(),np.abs(sa*40.96-np.round(sa*40.96)).max())
def iv(X,cnt,sign): # threshold interval giving cnt pixels beyond
    out=[]
    for k in range(8):
        v=np.sort((X[k]*sign).ravel())[::-1]; c=int(round(cnt[k]*40.96)); out.append((v[c],v[c-1]))
    return np.array(out)
for h in range(3):
  for m in range(9):
    s=[]
    for q,sg in((0,-1),(1,1)):
        a,b_=iv(H,sa[q,h],sg),iv(M,br[q,m],sg); s.append(np.abs(np.log(a.mean(1)/b_.mean(1))).mean())
    print(h+1,m+1,np.round(s,3),end=" | ")
  print()
tot_b,tot_s=br.sum(0),sa.sum(0)
print("med brain",np.median(tot_b,0),"saline",np.median(tot_s,0)); print("acid",np.median(br[0],0),np.median(sa[0],0)); print("alk",np.median(br[1],0),np.median(sa[1],0))
print("per sample",tot_b.mean(1),tot_s.mean(1))
for nm,sl in(("all",slice(0,128)),("85",slice(43,128)),("70",slice(58,128)),("85 no last 18",slice(43,110)),("top43",slice(0,43))):
    x=M[:,sl]; lo,hi=np.percentile(H,[2.5,97.5],axis=(1,2)); print(nm,"mean",x.mean((1,2))*1e4,"med",np.median(x,(1,2))*1e4,"net",((x>hi[:,None,None]).mean((1,2))-(x<lo[:,None,None]).mean((1,2)))*100,"tot",((x>hi[:,None,None]).mean((1,2))+(x<lo[:,None,None]).mean((1,2)))*100)
E
uv run --no-project --with openpyxl --with fsspec --with aiohttp --with requests --with numpy python $TMPDIR/w/ex3.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/tif.py <<'E'
import fsspec,io,tifffile,numpy as np
from PIL import Image
b=fsspec.open("https://ndownloader.figshare.com/files/20222835",block_size=2**22).open().read()
t=tifffile.TiffFile(io.BytesIO(b)); print(t); 
for p in t.pages: print(p.shape,p.dtype,p.axes); [print("  ",x.name,str(x.value)[:300]) for x in p.tags]
a=t.pages[0].asarray(); print(a.shape,a.min(),a.max(),np.percentile(a,[1,50,99],axis=(0,1) if a.ndim==3 else None))
s=a[::max(1,a.shape[0]//1100),::max(1,a.shape[0]//1100)].astype(float)
lo,hi=np.percentile(s,[.5,99.5]); s=np.clip((s-lo)/(hi-lo),0,1)*255
Image.fromarray(s.astype('uint8')).save("/tmp/claude-1001/w/t.png")
E
time uv run --no-project --with tifffile --with imagecodecs --with pillow --with fsspec --with aiohttp --with requests python $TMPDIR/w/tif.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p4.png"
}
```

```
Installed 2 packages in 25ms
baseline zero crossing: |cumulative mean| by N
alk [84 85 83 87] 4.9317252052168485e-06 [73, 87, 83, 84, 90, 80, 88, 86, 65] [0. 0. 0. 0. 0. 0.]
acid [83 84 85 81] 6.476332444495051e-06 [89, 40, 68, 86, 76, 87, 86, 78, 91] [0. 0. 0. 0. 0. 0.]
neu [111 114 112 104] 2.5572442903339336e-06 [135, 121, 59, 138, 25, 137, 117, 50, 185] [0. 0. 0. 0. 0. 0.]
alk jump frames (0-based idx of first after) [ 87  88  86  89  90  85 174 173 175  84  91 176]
[0.9087 1.4581 1.7178 1.2578 2.0089 1.5385 1.0906 3.9759 3.9825 4.884  4.0438 4.4916 4.3665 4.7806 6.0211]
[6.6646 5.8574 6.2343 6.4941 5.6693 5.9845 4.5982 5.1493 3.9334 4.7595 4.2783 4.5781 4.3724 4.4557]
acid jump frames (0-based idx of first after) [ 87  86  88  89  85 174  90  84 173 175 172 171]
[-1.1662 -1.2303 -1.1781 -1.2062 -0.8554 -0.6003 -1.5571 -4.286  -5.243  -3.8631 -4.783  -4.1131 -4.776  -5.2151 -4.4453]
[-6.3926 -6.2757 -5.9413 -5.9724 -6.0916 -5.9753 -4.4531 -4.4804 -4.7231 -4.2888 -4.0509 -4.3623 -5.368  -5.0245]
43.5 87 alk stim end 87 t0= 0 median nocon [0.009  0.4694] [4.2792 1.9919] 1.495365627440152e-07
43.5 87 alk stim end 87 t0= 0 median const [0.0652 0.497 ] [0.4333 1.9011 3.9483] 7.067673864378525e-08
43.5 87 alk stim end 87 t0= 0 mean nocon [0.0072 0.4598] [4.1564 2.22  ] 1.40244931017701e-07
43.5 87 alk stim end 87 t0= 0 mean const [1.9146 2.4395] [ 48.5812 -52.8602   4.216 ] 5.624081289682894e-08
43.5 87 alk stim end 87 t0= 1 median nocon [0.0092 0.4506] [4.1153 2.1456] 7.098910141655242e-08
43.5 87 alk stim end 87 t0= 1 median const [0.0652 0.497 ] [0.6164 1.991  3.6752] 7.067673860984288e-08
43.5 87 alk stim end 87 t0= 1 mean nocon [0.0069 0.4506] [4.0085 2.3623] 5.9035624363913696e-08
43.5 87 alk stim end 87 t0= 1 mean const [1.9145 2.4396] [ 49.1621 -53.3547   4.1297] 5.62408146022315e-08
43.5 87 alk peak 73 t0= 0 median nocon [0.0102 0.6946] [4.435  2.1311] 1.358964795162836e-07
[... 101 more lines not kept]
```

```
Downloading imagecodecs (26.4MiB)
Downloading pillow (6.8MiB)
 Downloaded pillow
 Downloaded imagecodecs
Installed 18 packages in 26ms
TiffFile 'Unnamed binary stream'  86.87 MiB  big-endian  imagej
(5484, 8303) uint16 YX
   NewSubfileType 0
   ImageWidth 8303
   ImageLength 5484
   BitsPerSample 16
   PhotometricInterpretation 1
   ImageDescription ImageJ=1.49i
unit=micron
min=0.0
max=2274.0
   StripOffsets (21261,)
   SamplesPerPixel 1
   RowsPerStrip 5484
   StripByteCounts (91067304,)
[... 10 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ex4.py <<'E'
import numpy as np, itertools
from scipy.optimize import least_squares
np.set_printoptions(precision=4,suppress=True,linewidth=170)
d=np.load("/tmp/claude-1001/w/d.npz"); s4=d["s4"]; V=d["V"]
T={"alk":s4[3:12,1:349],"acid":s4[15:24,1:349]}
def e2(t,Y,w=1):
    des=lambda p: np.stack([np.exp(p[0]*t),np.exp(p[1]*t)],1)
    res=lambda p: Y-des(p)@np.linalg.lstsq(des(p),Y,rcond=None)[0]
    best=None
    for a,b in itertools.product([-30,-10,-4,-1.5],[-.5,-.1,.05,.3]):
        r=least_squares(res,[a,b]); 
        if best is None or r.cost<best.cost: best=r
    return 1/best.x, np.linalg.lstsq(des(best.x),Y,rcond=None)[0]*1e4,best.cost
for rate in(43.5,50):
 for on in(85,86,87,88):
  for n in T:
    for tr,md in(("median",np.median(T[n],0)),("mean",T[n].mean(0))):
      pk=on+np.argmax(np.abs(md[on:on+87]))
      for en,end in(("stim",174),("peak",pk+1)):
        for f in((0,1) if on==87 else (0,)):
          print(rate,on,n,tr,en,"t0",f,*e2((np.arange(on,end)-on+f)/rate,md[on:end]))
# Supp 1c defective
med=np.median(V,(1,2)); print("med",med)
for w in(.02,.03,.04,.05,.075,.1,.2):
    bad=(np.abs(V-med[:,None,None])>w).any(0); g=V[:,~bad]; print(w,"any-dev share%.2f"%(bad.mean()*100), "dark share per pH",((V<(med-w)[:,None,None]).mean((1,2))*100).round(2), "ranges",g.min(1),g.max(1),"sd",g.std(1))
dv=np.abs(V-med[:,None,None]).max(0).ravel(); k=int(round(.0289*4096)); keep=np.argsort(dv)[:-k]; g=V.reshape(3,-1)[:,keep]; print("drop 2.89% most deviant",g.min(1),g.max(1))
v=V.reshape(3,-1); dark=v.mean(0); keep=np.argsort(dark)[k:]; g=v[:,keep];print("drop 2.89% darkest",g.min(1),g.max(1))
print("pixels per band 9.18 ",[(int((V[0]>a).sum())) for a in(1.25,1.3,1.4)],"6.86<1.25",(V[1]<1.25).sum(),">1.35",(V[1]>1.35).sum(),"4.01<1.35",(V[2]<1.35).sum())
order=(V[0]<V[1])&(V[1]<V[2]); print("pixel order kept",order.mean())
ph=np.array([9.18,6.86,4.01]); sl=np.polyfit(ph,V.reshape(3,-1),1)[0]*1e3; print("slope median pix",np.median(sl),"mean",sl.mean(),np.percentile(sl,[5,95]))
sd=np.array([float(x) for x in "0.004516957 0.005088713 0.005354375 0.008001677 0.006410666 0.005260959 0.007648032 0.007841978 0.007264026 0.005269734 0.005787521 0.006937988".split()]);print(sd.std(ddof=1),sd.std())
E
uv run --no-project --with scipy python $TMPDIR/w/ex4.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t.png"
}
```

```
43.5 85 alk median stim t0 0 [-0.0875 11.5686] [-4.0032  5.3855] 9.301309014305722e-08
43.5 85 alk median peak t0 0 [-0.0685  6.8276] [-3.9093  5.1078] 7.051635869490377e-08
43.5 85 alk mean stim t0 0 [-0.1056 11.6098] [-3.7572  5.4683] 8.576749464068928e-08
43.5 85 alk mean peak t0 0 [-0.0711  6.221 ] [-3.7104  5.098 ] 5.96638951689895e-08
43.5 85 acid median stim t0 0 [-0.0494  8.6449] [ 4.6474 -5.2096] 1.0980665917945687e-07
43.5 85 acid median peak t0 0 [-0.0347  4.0767] [ 4.3783 -4.7404] 6.214738354257709e-08
43.5 85 acid mean stim t0 0 [-0.053   7.4022] [ 4.3147 -5.1285] 7.33095195424053e-08
43.5 85 acid mean peak t0 0 [-0.0385  3.9342] [ 4.0368 -4.6963] 3.6714778960681175e-08
43.5 86 alk median stim t0 0 [-0.071  10.9048] [-3.3478  5.353 ] 9.213571810863765e-08
43.5 86 alk median peak t0 0 [-0.0301  5.9361] [-3.6737  4.9892] 6.55850372702933e-08
43.5 86 alk mean stim t0 0 [-0.1907 19.844 ] [-2.7893  5.7827] 8.509746936943651e-08
43.5 86 alk mean peak t0 0 [-0.0301  5.4326] [-3.4298  4.9726] 5.676647139253163e-08
43.5 86 acid median stim t0 0 [-0.6703 -8.9961] [ 4.1732 -7.9462] 1.0188906581281437e-07
43.5 86 acid median peak t0 0 [-0.0111  3.8645] [ 3.145  -4.7025] 5.3994101042515663e-08
43.5 86 acid mean stim t0 0 [-0.0249  6.8375] [ 3.4271 -5.0615] 7.115246328391998e-08
43.5 86 acid mean peak t0 0 [-0.0152  3.7335] [ 3.1204 -4.6599] 2.9460577953432934e-08
43.5 87 alk median stim t0 0 [-0.8116 -9.2327] [-3.7445  7.9992] 7.070956609425621e-08
43.5 87 alk median stim t0 1 [-0.8116 -9.2327] [-3.8521  8.0192] 7.070956603895402e-08
43.5 87 alk median peak t0 0 [-0.1804  8.5048] [-1.3546  5.3361] 5.622489014367014e-08
43.5 87 alk median peak t0 1 [-0.1804  8.5048] [-1.5386  5.3217] 5.6224890142873574e-08
[... 74 more lines not kept]
```

Result: no output.

## Prompt

[Image: original 2076x1371, displayed at 2000x1321. Multiply coordinates by 1.04 to map to original image.]

**Agent**

The tract is clearly visible. Next I repeat the fit with both components constrained to rise, as the criterion words it, and scan the window end for the `exp2` form.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ex5.py <<'E'
import numpy as np
from scipy.optimize import lsq_linear, least_squares
np.set_printoptions(precision=4,suppress=True,linewidth=170)
d=np.load("/tmp/claude-1001/w/d.npz"); s4=d["s4"]
T={"alk":(1,s4[3:12,1:349]),"acid":(-1,s4[15:24,1:349])}
g=np.exp(np.linspace(np.log(.005),np.log(100),90))
for n,(sg,X) in T.items():
  for tr,md in(("med",sg*np.median(X,0)*1e4),("mean",sg*X.mean(0)*1e4)):
    pk=87+np.argmax(md[87:174])
    for en,end in(("stim",174),("peak",pk+1)):
      Y=md[87:end]; t=np.arange(len(Y))/43.5; E=1-np.exp(-t[:,None]/g[None])
      for c in(0,1):
        L=[]
        for i in range(90):
          for j in range(i,90):
            A=np.c_[E[:,i],E[:,j]]; lb=[0,0]
            if c: A=np.c_[A,np.ones(len(t))]; lb=[0,0,-np.inf]
            r=lsq_linear(A,Y,(lb,np.inf)); L.append((r.cost,g[i],g[j],*r.x))
        L.sort(); b=L[0]; ok=[l for l in L if l[0]<b[0]*1.02]
        print(n,tr,en,len(Y),"const" if c else "zero",np.array(b),"within2%% fast %.3f-%.3f slow %.2f-%.2f"%(min(l[1] for l in ok),max(l[1] for l in ok),min(l[2] for l in ok),max(l[2] for l in ok)))
def e2(t,Y):
    des=lambda p: np.stack([np.exp(p[0]*t),np.exp(p[1]*t)],1)
    res=lambda p: Y-des(p)@np.linalg.lstsq(des(p),Y,rcond=None)[0]
    b=min((least_squares(res,[a,c]) for a in(-20,-4,-1.5) for c in(-.4,-.05,.1)),key=lambda r:r.cost); return 1/b.x
for rate in(43.5,50):
  for end in range(140,176,3):
    print(rate,end,[e2(np.arange(end-87)/rate,f(X)[87:end]*1e4).round(3).tolist() for n,(s,X) in T.items() for f in(lambda x:np.median(x,0),lambda x:x.mean(0))])
E
time uv run --no-project --with scipy python $TMPDIR/w/ex5.py; date -u; nl -ba schemas/attempt.schema.json | sed -n 1,60p; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s)[:9000])
E
```

```
alk med stim 87 zero [14.9548  0.0087  0.479   4.2891  1.9901] within2% fast 0.005-0.017 slow 0.34-0.75
alk med stim 87 const [7.0695 0.0578 0.479  0.3892 1.9353 3.9476] within2% fast 0.005-0.479 slow 0.38-100.00
alk med peak 73 zero [13.5914  0.0097  0.6688  4.4129  2.1279] within2% fast 0.005-0.017 slow 0.43-2.04
alk med peak 73 const [5.6132 0.126  1.8208 1.0482 2.4316 3.9409] within2% fast 0.027-0.343 slow 0.60-100.00
alk mean stim 87 zero [14.0287  0.0078  0.479   4.1931  2.1989] within2% fast 0.005-0.014 slow 0.34-0.67
alk mean stim 87 const [5.9064 0.4286 0.479  1.6199 0.6509 4.096 ] within2% fast 0.005-0.535 slow 0.38-100.00
alk mean peak 73 zero [12.4928  0.0087  0.6688  4.3201  2.3714] within2% fast 0.005-0.015 slow 0.43-1.30
alk mean peak 73 const [4.3657 0.1009 0.7476 0.4349 2.27   4.0422] within2% fast 0.005-0.669 slow 0.54-100.00
acid med stim 87 zero [16.77    0.005   0.5354  4.2841  2.1177] within2% fast 0.005-0.009 slow 0.38-0.75
acid med stim 87 const [7.5455 0.479  0.5354 0.5312 1.595  4.264 ] within2% fast 0.005-0.669 slow 0.43-100.00
acid med peak 61 zero [14.3604  0.005   1.629   4.4966  3.6513] within2% fast 0.005-0.009 slow 0.67-100.00
acid med peak 61 const [  5.1333   0.3431 100.       0.6744 112.9699   4.3961] within2% fast 0.005-3.968 slow 0.84-100.00
acid mean stim 87 zero [12.5203  0.005   0.6688  4.3179  2.2901] within2% fast 0.005-0.009 slow 0.48-0.93
acid mean stim 87 const [4.5684 0.005  0.6688 0.3263 2.2949 3.9878] within2% fast 0.005-0.669 slow 0.60-100.00
acid mean peak 60 zero [10.7865  0.005   4.4347  4.5557  7.9125] within2% fast 0.005-0.010 slow 0.93-100.00
acid mean peak 60 const [2.8425 0.005  3.9677 0.5602 7.2192 3.9858] within2% fast 0.005-0.176 slow 1.46-100.00
43.5 140 [[-0.149, 6.846], [-0.171, 5.246], [-2.558, -2.557], [-0.161, 4.454]]
43.5 143 [[-0.137, 6.195], [-0.168, 5.149], [-2.534, -2.534], [-0.204, 4.836]]
43.5 146 [[-0.164, 7.582], [-0.231, 6.8], [-0.92, 159.68], [-0.17, 4.532]]
43.5 149 [[-0.178, 8.299], [-0.
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/horiuchi-2020
cat > entries/horiuchi-2020/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
openpyxl
pandas
requests
scipy
tifffile
E
cat > entries/horiuchi-2020/entry.yaml <<'E'
schema_version: 1
name: horiuchi-2020
type: reproduction
title: Proton imaging in mouse visual cortex with a CMOS sensor (Horiuchi, Agetsuma et al. 2020)
description: Tests the findings of Horiuchi, Agetsuma et al. (2020) on their Figshare source data, which
  hold one mouse map and one saline map of pH change per grating direction, the pixel counts and
  proportions of nine mouse and three saline experiments, the calibration of the sensor, the median
  time courses of nine mice and one histological section. It repeats the ANOVA and t-test on the
  pixel counts, the comparison with saline, the calibration statistics and the time constant fits.
license: Apache-2.0
notebooks:
- path: reproduce_horiuchi_2020.ipynb
  title: Reproducing Horiuchi, Agetsuma et al. (2020) from FIGSHARE:11378433
  runtime_minutes: 1
helpers:
- protonmaps.py
related:
- id: figshare:11378433/1
  relation: uses_data
- id: doi:10.1038/s41467-020-14571-y
  relation: reproduces
E
cat > entries/horiuchi-2020/protonmaps.py <<'E'
"""Loading and measures for the source data of Horiuchi, Agetsuma et al. (2020), FIGSHARE:11378433.

Nature Communications, doi:10.1038/s41467-020-14571-y. The dataset, version 1
(doi:10.6084/m9.figshare.11378433.v1), is one workbook with five sheets and one TIFF image. Both are
read into memory from Figshare; nothing is written to disk.

Where the parameters come from:

- Thresholds from saline: the "95% confidence interval" of the saline values (Methods, Data analysis
  for pH changes; legends of Figs. 3 and 4). How it is computed is open; `saline_interval` has the
  readings (a), (b) and (c) of the claims file (fig4-more-pixels-beyond-threshold).
- STIM_S = 2 s of grating, with 2 s before and 4 s after it in the time courses (legend of
  Supplementary Fig. 4a; Methods, Visual stimulation).
- Pixels in the brain: the files do not give the border. `BRAIN_ROWS` holds two stand-ins, both
  assumptions: the last 85 rows (2.0 mm of insertion, Results, "Visualized pH changes", paragraph 2,
  over the 23.55 um pitch) and the last 70 rows (about 2240 pixels, read by eye from the pixel axis of
  Supplementary Fig. 4a, which shows the brain pixels of the Fig. 2c mouse). Row 128 is taken as the
  tip, since the defective rows are at the end of the maps, as in Supplementary Fig. 1b.
- The two-component exponential: "a sum of two rising exponentials starting from zero" or the same
  with a free constant (claims file, suppfig4b-time-constants). Rising is taken as both amplitudes
  having the sign of the response. `fit_free` (amplitudes of any sign) and `fit_exp2`
  (a exp(bt) + c exp(dt), MATLAB's two-term exponential model) are variants. The search range for the time
  constants, 5 ms to 100 s, is a standard choice that brackets the printed values.
"""

from __future__ import annotations

import hashlib
import io
import itertools

import fsspec
import numpy as np
import openpyxl
import requests
import tifffile
from scipy import stats
from scipy.optimize import least_squares

ARTICLE, VERSION = 11378433, 1
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"
FILE_URL = "https://ndownloader.figshare.com/files/{}"
WORKBOOK_ID, IMAGE_ID = 20222829, 20222835

ANGLES = [0, 45, 90, 135, 180, 225, 270, 315]
PITCH_UM = 23.55
STIM_S, TRACE_S = 2.0, 8.0
BRAIN_ROWS = {"all pixels": slice(0, 128), "last 85 rows": slice(43, 128), "last 70 rows": slice(58, 128)}


def metadata() -> dict:
    """The archive's record of the pinned version, with its file list."""
    r = requests.get(API, timeout=60)
    r.raise_for_status()
    return r.json()


def read_bytes(file_id: int) -> tuple[bytes, str]:
    """A file's bytes, in memory, and their MD5."""
    with fsspec.open(FILE_URL.format(file_id), block_size=2**22) as f:
        b = f.read()
    return b, hashlib.md5(b).hexdigest()


def workbook(b: bytes) -> dict[str, np.ndarray]:
    """Every sheet as an array of cell values (objects), top left cell first."""
    wb = openpyxl.load_workbook(io.BytesIO(b), data_only=True)
    return {ws.title: np.array(list(ws.iter_rows(values_only=True)), dtype=object) for ws in wb}


def image(b: bytes) -> tuple[np.ndarray, float]:
    """The histology image and its pixel size in micrometers (ImageJ resolution tag)."""
    with tifffile.TiffFile(io.BytesIO(b)) as t:
        page = t.pages[0]
        num, den = page.tags["XResolution"].value
        return page.asarray(), den / num


def _maps(sheet, first_row, n) -> np.ndarray:
    return np.stack([sheet[first_row:first_row + 128, 33 * k:33 * k + 32] for k in range(n)]).astype(float)


def load(sheets) -> dict[str, np.ndarray]:
    """The blocks of the workbook as numeric arrays."""
    f2, f4, f5 = sheets["Fig. 2"], sheets["Fig. 4"], sheets["Fig. 5"]
    s1, s4 = sheets["Supplementary Figure 1"], sheets["Supplementary Figure 4"]
    num = lambda a: a.astype(float)
    return dict(
        mouse=_maps(f2, 2, 8), saline=_maps(f2, 133, 8),                 # direction x row x column
        pct_mouse=np.stack([num(f4[3:12, 1:9]), num(f4[3:12, 11:19])]),  # acid/alkali x exp. x direction
        pct_saline=np.stack([num(f4[17:20, 1:9]), num(f4[17:20, 11:19])]),
        n_saline=num(f5[2:5, 1:9]), n_mouse=num(f5[6:15, 1:9]),          # experiment x direction
        n5c=num(f5[19:21, 1:9]),                                         # HEPES, mouse
        volts=_maps(s1, 2, 3), sd=num(s1[133:145, 1:4]),                 # pH 9.18, 6.86, 4.01
        alkaline=num(s4[3:12, 1:349]), acidic=num(s4[15:24, 1:349]), neutral=num(s4[27:36, 1:349]))


def saline_interval(saline, reading):
    """Lower and upper threshold per direction from a saline map (direction x row x column)."""
    v = saline.reshape(8, -1)
    if reading == "a":                       # central 95% of the pixel values
        return np.percentile(v, [2.5, 97.5], axis=1)
    m, s = v.mean(1), v.std(1, ddof=1)
    if reading == "b":                       # mean +- 1.96 SD
        return np.stack([m - 1.96 * s, m + 1.96 * s])
    if reading == "c":                       # confidence interval of the mean over pixels
        h = stats.t.ppf(0.975, v.shape[1] - 1) * s / np.sqrt(v.shape[1])
        return np.stack([m - h, m + h])
    raise ValueError(reading)


def outside(maps, interval, rows=slice(None)):
    """Percent of pixels below and above the thresholds, per direction."""
    v = maps[:, rows].reshape(8, -1)
    lo, hi = interval
    return 100 * (v < lo[:, None]).mean(1), 100 * (v > hi[:, None]).mean(1)


def two_way(saline, mouse):
    """Two-way ANOVA (group, direction) by comparing least-squares models.

    Returns {effect: (F, df1, df2, p)}: the group effect in the model without an interaction, the group
    effect in the model with it, and the interaction. With every direction in every experiment
    (proportional cells) the group effect is the same for type I, II and III sums of squares.
    """
    y = np.concatenate([saline, mouse]).ravel()
    g = np.repeat(np.r_[np.zeros(len(saline)), np.ones(len(mouse))], 8)[:, None]
    d = np.tile(np.eye(8), (len(saline) + len(mouse), 1))
    rss = lambda x: (((y - x @ np.linalg.lstsq(x, y, rcond=None)[0]) ** 2).sum(), np.linalg.matrix_rank(x))
    (r_d, k_d), (r_dg, k_dg), (r_f, k_f) = rss(d), rss(np.c_[d, g]), rss(np.c_[d, d * g])

    def f(r0, k0, r1, k1, re, ke):
        a, b = int(k1 - k0), int(len(y) - ke)
        v = (r0 - r1) / a / (re / b)
        return float(v), a, b, float(stats.f.sf(v, a, b))
    return {"group, additive model": f(r_d, k_d, r_dg, k_dg, r_dg, k_dg),
            "group, model with interaction": f(r_d, k_d, r_dg, k_dg, r_f, k_f),
            "interaction": f(r_dg, k_dg, r_f, k_f, r_f, k_f)}


def step_frame(trace, lo, hi, w=5):
    """Index of the first frame after the largest step (means of w frames either side) in [lo, hi)."""
    s = [abs(trace[i:i + w].mean() - trace[i - w:i].mean()) for i in range(lo, hi)]
    return lo + int(np.argmax(s))


def fit_rising(t, y, constant, n=400):
    """y = [c +] a1 (1 - exp(-t/T1)) + a2 (1 - exp(-t/T2)), a1, a2 >= 0. y positive in the response.

    Exhaustive over a log grid of (T1, T2) with the amplitudes solved exactly. Returns fast, slow, a1,
    a2, c, residual sum of squares, and the ranges of fast and slow whose fit is within 2% of the best.
    """
    tau = np.exp(np.linspace(np.log(0.005), np.log(100), n))
    e = 1 - np.exp(-t[:, None] / tau[None])
    e0, y0 = (e - e.mean(0), y - y.mean()) if constant else (e, y)
    G, b, yy = e0.T @ e0, e0.T @ y0, y0 @ y0
    dg = np.diag(G)
    single = yy - np.clip(b, 0, None) ** 2 / dg                      # one component only
    det = dg[:, None] * dg[None] - G ** 2
    with np.errstate(divide="ignore", invalid="ignore"):
        a1 = (b[:, None] * dg[None] - b[None] * G) / det
        a2 = (b[None] * dg[:, None] - b[:, None] * G) / det
        both = yy - a1 * b[:, None] - a2 * b[None]
    ok = (a1 >= 0) & (a2 >= 0) & (det > 1e-9 * dg[:, None] * dg[None])
    rss = np.where(ok, both, np.minimum(single[:, None], single[None]))
    rss[np.tril_indices(n)] = np.inf
    i, j = np.unravel_index(np.argmin(rss), rss.shape)
    if ok[i, j]:
        a, c2 = a1[i, j], a2[i, j]
    else:
        a, c2 = (max(b[i], 0) / dg[i], 0.0) if single[i] < single[j] else (0.0, max(b[j], 0) / dg[j])
    c = y.mean() - a * e[:, i].mean() - c2 * e[:, j].mean() if constant else 0.0
    near = np.argwhere(rss <= 1.02 * rss[i, j])
    return dict(fast=tau[i], slow=tau[j], a1=a, a2=c2, c=c, rss=rss[i, j],
                fast_range=(tau[near[:, 0].min()], tau[near[:, 0].max()]),
                slow_range=(tau[near[:, 1].min()], tau[near[:, 1].max()]))


def _varpro(design, y, starts):
    res = lambda p: y - design(p) @ np.linalg.lstsq(design(p), y, rcond=None)[0]
    return min((least_squares(res, s) for s in starts), key=lambda r: r.cost)


def fit_free(t, y, constant):
    """The same sum with amplitudes of any sign; best of 12 starts. Returns fast, slow."""
    def design(p):
        c = [1 - np.exp(-t / np.exp(np.clip(q, -7, 10))) for q in p]
        return np.stack(c + ([np.ones_like(t)] if constant else []), 1)
    r = _varpro(design, y, itertools.product(np.log([.03, .1, .25, .6]), np.log([1.5, 6, 20])))
    return tuple(np.sort(np.exp(np.clip(r.x, -7, 10))))


def fit_exp2(t, y):
    """y = a exp(b t) + c exp(d t); best of 9 starts. Returns -1/b and -1/d, the more negative rate first."""
    r = _varpro(lambda p: np.exp(t[:, None] * np.clip(p, -500, 20)[None]), y,
                itertools.product([-20, -4, -1.5], [-.4, -.05, .1]))
    return tuple(-1 / np.sort(r.x))
E
python tools/entry.py lock entries/horiuchi-2020 | tail -3; ls entries/horiuchi-2020
python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(n['metadata'],n['nbformat_minor'])
for c in n['cells'][:7]: print('----',c['cell_type'],c['metadata'],''.join(c['source'])[:900])
print(''.join(n['cells'][-1]['source'])[:1500])
E
grep -n -A25 '^findings' attempts/fouke-2025-01.yaml | head -40; git diff --no-index /dev/null questions/README.md | head -60
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s['properties']['findings'],indent=0)[:5000])
E
```

```
wrote horiuchi-2020/requirements.lock.txt (Python 3.13, with hashes)
entry.yaml
protonmaps.py
requirements.in
requirements.lock.txt
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 5
---- markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/cells.py <<'E'
# (kind, tags, source); conclusions come from concl.py by key
C=[]
def md(s): C.append(("markdown",[],s.strip("\n")))
def code(tags,s): C.append(("code",tags.split() if tags else [],s.strip("\n")))
def res(k): C.append(("result",[],k))
md("@HEADER")
code("","""
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import protonmaps as pm

np.set_printoptions(precision=3, suppress=True, linewidth=150)
pd.set_option("display.width", 180)
pd.set_option("display.max_columns", 30)
started = time.time()
meta = pm.metadata()
raw_book, md5_book = pm.read_bytes(pm.WORKBOOK_ID)
raw_image, md5_image = pm.read_bytes(pm.IMAGE_ID)
sheets = pm.workbook(raw_book)
D = pm.load(sheets)
section, um_per_px = pm.image(raw_image)
A = pm.ANGLES
print(f"article {pm.ARTICLE} version {meta['version']}, doi {meta['doi']}, loaded in {time.time() - started:.0f} s")
for f in meta["files"]:
    got = {pm.WORKBOOK_ID: md5_book, pm.IMAGE_ID: md5_image}[f["id"]]
    print(f"{f['name']}: {f['size']} bytes, MD5 {got}, matches the archive: {got == f['computed_md5']}")
""")
md("## Data check\n\nEach sheet, what it holds, and the checks of its description against its values.")
code("sanity","""
for name, a in sheets.items():
    labels = [str(v) for v in a.ravel() if isinstance(v, str)]
    print(f"sheet {name!r}: {a.shape[0]} rows x {a.shape[1]} columns; labels: {'; '.join(dict.fromkeys(labels))}")
print(f"image: {section.shape} pixels, {section.dtype}, values {section.min()} to {section.max()}, "
      f"{um_per_px:.3f} um per pixel, {section.shape[1] * um_per_px / 1000:.1f} x {section.shape[0] * um_per_px / 1000:.1f} mm")
print()
for k, unit in [("mouse", "pH, Fig. 2c"), ("saline", "pH, Fig. 2d"), ("pct_mouse", "% of pixels, Fig. 4a"),
                ("pct_saline", "% of pixels, Fig. 4b"), ("n_mouse", "pixels, Fig. 5b"), ("n_saline", "pixels, Fig. 5b"),
                ("volts", "output voltage, Supp. Fig. 1c"), ("sd", "SD of voltage, Supp. Fig. 1d"),
                ("alkaline", "pH, Supp. Fig. 4b"), ("acidic", "pH, Supp. Fig. 4b"), ("neutral", "pH, Supp. Fig. 4b")]:
    v = D[k]
    print(f"{k:10s} {str(v.shape):14s} {unit:30s} missing {int(np.isnan(v).sum())}, range {v.min():.6g} to {v.max():.6g}")
print()
for k in ("mouse", "saline"):
    print(f"{k}: largest |sum of the eight directions| at a pixel {abs(D[k].sum(0)).max():.1e} (ddpH sums to zero by Eq. 6)")
for k in ("pct_mouse", "pct_saline"):
    n = D[k] / 100 * 4096
    print(f"{k}: percentages times 4096 are whole numbers to within {abs(n - n.round()).max():.1e}")
print("Fig. 5c rows equal the means over experiments of the Fig. 5b rows to within",
      f"{max(abs(D['n_saline'].mean(0) - D['n5c'][0]).max(), abs(D['n_mouse'].mean(0) - D['n5c'][1]).max()):.1e}")
""")
md("@CHECK1")
code("sanity finding-frame-rate","""
# The time courses have a frame number and no time. The stimulus lasts 2 s (Methods), so its edges give the rate.
frames = sheets["Supplementary Figure 4"][2, 1:349].astype(int)
on, off = {}, {}
for name in ("alkaline", "acidic"):
    m = np.median(D[name], axis=0)
    on[name], off[name] = pm.step_frame(m, 40, 130), pm.step_frame(m, 140, 230)
    print(f"{name}: largest step up at frame {frames[on[name]]}, largest step back at frame {frames[off[name]]}, "
          f"{off[name] - on[name]} frames apart")
    each = [(pm.step_frame(r, 40, 130), pm.step_frame(r, 140, 230)) for r in D[name]]
    print("   by mouse, frames before the onset and before the offset:", each)
ON, OFF = on["alkaline"], off["alkaline"]
RATE = (OFF - ON) / pm.STIM_S
print(f"frames in a trace: {len(frames)} = {len(frames) / (OFF - ON):.2f} x {OFF - ON}; at 50 frames/s, 8 s would be 400 and 2 s would be 100")
print(f"rate if the stimulus lasts 2 s: {RATE} frames/s; if the trace lasts 8 s: {len(frames) / pm.TRACE_S} frames/s")
""")
md("@CHECK2")
code("sanity finding-aberrant-pixels","""
# Rows at the ends of the maps hold values far from the rest, and no pixel is flagged as defective.
row_sd = {k: 1e4 * D[k].std(axis=(0, 2)) for k in ("mouse", "saline")}
for k, v in row_sd.items():
    print(f"{k}: SD of ddpH within a row (x 1e-4), median row {np.median(v):.1f}; rows above 5 times that:",
          (np.where(v > 5 * np.median(v))[0] + 1).tolist())
med = np.median(D["volts"], axis=(1, 2), keepdims=True)
far = abs(D["volts"] - med) > 0.05
print("calibration sensor, percent of pixels more than 0.05 V from the median, per buffer (pH 9.18, 6.86, 4.01):", 100 * far.mean(axis=(1, 2)))
print("   in any buffer, by blocks of 16 rows:", 100 * far.any(0).reshape(8, 16, 32).mean(axis=(1, 2)))
""")
code("sanity finding-experiment-ids","""
# Are "sample 1-9" of Fig. 4 the "Mouse1-9" of Fig. 5, and are the Fig. 2 maps among them?
total = D["pct_mouse"].sum(0)
rho = np.array([[stats.spearmanr(total[i], D["n_mouse"][j])[0] for j in range(9)] for i in range(9)])
print("Spearman correlation over directions, Fig. 4a sample i with Fig. 5b mouse i:", rho.diagonal())
print("best matching mouse for samples 1 to 9:", (rho.argmax(1) + 1).tolist())

def bracket(m, pct, sign):   # the range of thresholds that leaves exactly this share of pixels outside, per direction
    out = []
    for k in range(8):
        v = np.sort((sign * m[k]).ravel())[::-1]
        n = int(round(pct[k] / 100 * 4096))
        out.append((v[n], v[n - 1]))
    return np.array(out)

best = []
for h in range(3):
    for s in range(9):
        hits = 0
        for q, sign in ((0, -1), (1, 1)):
            a, b = bracket(D["saline"], D["pct_saline"][q, h], sign), bracket(D["mouse"], D["pct_mouse"][q, s], sign)
            hits += int(((a[:, 0] < b[:, 1]) & (b[:, 0] < a[:, 1])).sum())
        best.append((hits, h + 1, s + 1))
print("if the Fig. 2 maps were saline sample h and mouse sample s of Fig. 4, one set of 16 thresholds would give both rows.")
print("most thresholds that agree, over the 27 pairs:", max(best)[0], "of 16")
""")
md("@CHECK3")
code("finding-title-awake","""
print("title:", meta["title"])
print("description mentions anesthesia or urethane:", any(w in meta["description"].lower() for w in ("anesth", "anaesth", "urethane")))
print("Methods, Insertion of the proton image sensor, paragraph 2: 'mice were secured ... and anesthetized using urethane (1.5 g/kg, i.p.)'")
""")
code("finding-not-deposited","""
have = " ".join(str(v) for a in sheets.values() for v in a.ravel() if isinstance(v, str)) + " " + " ".join(f["name"] for f in meta["files"])
for what, word in [("trial values", "trial"), ("pixel maps of significance (Fig. 5a)", "5a"), ("standard curve and voltage maps (Supp. Fig. 1a, 1b)", "1a"),
                   ("light response, brain border (Supp. Fig. 2)", "Figure 2"), ("pixel time courses (Supp. Fig. 4a)", "4a "), ("a brain border", "border")]:
    print(f"{what}: {'named' if word.lower() in have.lower() else 'nothing'} in the files' labels")
print("numeric columns per sheet:", {k: int(sum(any(isinstance(v, (int, float)) for v in c) for c in a.T)) for k, a in sheets.items()})
""")
md("@BLOCKED")

md("""## Sensor dimensions and frame rate (`fig1-sensor-specifications`)

> The insertable proton image sensor has 128 x 32 pixels in its pH-sensing area, a spatial resolution of 23.55 um per pixel and a temporal resolution of 50 frames per second.""")
code("claim:fig1-sensor-specifications","""
print("maps (rows x columns): mouse", D["mouse"].shape[1:], " saline", D["saline"].shape[1:], " calibration", D["volts"].shape[1:])
print(f"frame rate from the 2 s stimulus: {RATE} frames/s (claim 50, tolerance 5: 45 to 55)")
print("rate for an onset or offset misplaced by one frame:", [(OFF - ON + d) / 2 for d in (-1, 1)])
print("labels that give a pixel pitch, a time or a rate:", [v for a in sheets.values() for v in a.ravel() if isinstance(v, str) and any(w in v for w in ("um", "µm", "sec", "Hz"))
      and "Number" not in v])
""")
res("fig1-sensor-specifications")

md("""## pH sensitivity (`suppfig1a-ph-sensitivity`)

> The sensor's pH sensitivity is 51.6 mV per pH unit, above the 32.8 mV per pH unit of the previous 128 x 128 sensor.

The voltages behind Supplementary Fig. 1a (buffers 4.01, 6.86 and 10.01) are not in the dataset. The Supplementary Fig. 1c voltages are a calibration of one sensor in the buffers the Methods name (4.01, 6.86 and 9.18), so both pixel readings are run with those buffers. "Five central pixels" is not located in the paper; three placements are shown.""")
code("claim:suppfig1a-ph-sensitivity finding-sensitivity","""
PH = np.array([9.18, 6.86, 4.01])
V = D["volts"]
slope = lambda v: 1000 * np.polyfit(PH, v, 1)[0]
r, c = 63, 15
sets = {"(a) five central pixels, cross": [(r, c), (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)],
        "(a) five central pixels, along the sensor": [(r + i, c) for i in range(-2, 3)],
        "(a) five central pixels, across the sensor": [(r, c + i) for i in range(-2, 3)]}
central = {}
for name, px in sets.items():
    v = np.array([[V[k][p] for p in px] for k in range(3)])
    central[name] = slope(v.mean(1))
    print(f"{name}: mean voltages {v.mean(1)}, slope {central[name]:.2f} mV/pH, single pixels {np.array([slope(v[:, i]) for i in range(5)])}")
print(f"(b) average over all pixels: mean voltages {V.mean(axis=(1, 2))}, slope {slope(V.mean(axis=(1, 2))):.2f} mV/pH")
print(f"variant, median over all pixels: {np.median(V, axis=(1, 2))}, slope {slope(np.median(V, axis=(1, 2))):.2f} mV/pH")
per_pixel = 1000 * np.polyfit(PH, V.reshape(3, -1), 1)[0]
print("slope of each pixel, percentiles 1, 5, 50, 95, 99:", np.percentile(per_pixel, [1, 5, 50, 95, 99]))
print("claimed 51.6, tolerance 5.16: 46.44 to 56.76. Pixels steeper than 46.44:", f"{100 * (per_pixel < -46.44).mean():.1f}%")
m = np.median(V, axis=(1, 2))
print(f"slope between neighbouring buffers (medians): 9.18 to 6.86 {1000 * (m[0] - m[1]) / 2.32:.1f}, 6.86 to 4.01 {1000 * (m[1] - m[2]) / 2.85:.1f} mV/pH")
""")
res("suppfig1a-ph-sensitivity")

md("""## Voltage at three pH values (`suppfig1c-ph-levels-distinct`)

> Across the pixels of a sensor, the output voltages at the three calibration pH values do not overlap and differ significantly for every pair of pH values.

The paper calls the dark pixels defective (low voltage; Supplementary Fig. 1b legend) and gives no threshold. Reading (b) is run with "dark" cut at several distances below the median, and with the paper's own rate, the darkest 2.89%. A two-sided exclusion, which the paper does not describe, is a variant.""")
code("claim:suppfig1c-ph-levels-distinct","""
flat = V.reshape(3, -1)
names = ["9.18", "6.86", "4.01"]
def report(label, keep):
    g = flat[:, keep]
    f = stats.f_oneway(*g)
    p = stats.tukey_hsd(*g).pvalue[np.triu_indices(3, 1)]
    gap = (g[1].min() - g[0].max(), g[2].min() - g[1].max())
    return {"pixels": label, "left out %": round(100 * (1 - keep.mean()), 2), "F": round(float(f.statistic)), "largest Tukey p": float(p.max()),
            **{f"range {n}": f"{x.min():.3f}-{x.max():.3f}" for n, x in zip(names, g)}, "overlap": bool(min(gap) <= 0)}
everything = np.ones(4096, bool)
base = np.median(flat, axis=1, keepdims=True)
rows = [report("(a) all", everything)]
for w in (0.02, 0.03, 0.05, 0.1, 0.2):
    rows.append(report(f"(b) dark left out, > {w} V below median in any buffer", ~(flat < base - w).any(0)))
k = int(round(0.0289 * 4096))
rows.append(report("(b) darkest 2.89% left out", np.argsort(np.argsort(flat.mean(0))) >= k))
rows.append(report("variant: 2.89% furthest from median left out", np.argsort(np.argsort(-abs(flat - base).max(0))) >= k))
for w in (0.03, 0.05, 0.1):
    rows.append(report(f"variant: > {w} V either side left out", ~(abs(flat - base) > w).any(0)))
print(pd.DataFrame(rows).to_string(index=False))
mid = [(base[0, 0] + base[1, 0]) / 2, (base[1, 0] + base[2, 0]) / 2]
print(f"\\npixels on the wrong side of the midpoints {mid[0]:.3f} and {mid[1]:.3f} V: pH 9.18 {int((flat[0] > mid[0]).sum())}, "
      f"pH 6.86 {int(((flat[1] < mid[0]) | (flat[1] > mid[1])).sum())}, pH 4.01 {int((flat[2] < mid[1]).sum())} of 4096")
print("pixels outside the drawn axis of Supplementary Fig. 1c (1.1 to 1.5 V):", [int(((x < 1.1) | (x > 1.5)).sum()) for x in flat])
print(f"pixels whose own three voltages are in the right order: {100 * ((flat[0] < flat[1]) & (flat[1] < flat[2])).mean():.1f}%")
fig, ax = plt.subplots(figsize=(7, 2.6))
for x, n, col in zip(flat, names, ("tab:blue", "tab:green", "tab:orange")):
    ax.hist(x, bins=np.arange(0, 2.01, 0.01), color=col, alpha=0.7, label=f"pH {n}")
ax.set(xlabel="output voltage (V), full range", ylabel="pixels", yscale="log"); ax.legend(); plt.show()
""")
res("suppfig1c-ph-levels-distinct")

md("""## Inter-pixel variation (`suppfig1d-inter-pixel-variation`)

> Inter-pixel variation of the output voltage is low. Over 12 sensors its SD is 0.0061 at pH 9.18, 0.0037 at pH 6.81 and 0.0171 at pH 4.01, below the SD of 0.027 of an earlier report.

The dataset holds one SD per sensor and buffer, used as given.""")
code("claim:suppfig1d-inter-pixel-variation finding-sd-outliers","""
sd = D["sd"]
want, tol = np.array([0.0061, 0.0037, 0.0171]), np.array([0.0013, 0.0027, 0.0117])
for name, v in (("(a) mean", sd.mean(0)), ("(b) median", np.median(sd, 0))):
    print(f"{name}: {np.array2string(v, precision=5)}, within tolerance {(abs(v - want) <= tol).tolist()}, below 0.027 {(v < 0.027).tolist()}")
print("printed:   ", want, " +-", tol)
print("SD over the 12 sensors (n - 1):", np.array2string(sd.std(0, ddof=1), precision=5))
print("range over sensors: ", [f"{a:.4f} to {b:.4f}" for a, b in zip(sd.min(0), sd.max(0))])
print("sensors above 0.027 at pH 4.01:", [(i + 1, round(float(x), 4)) for i, x in enumerate(sd[:, 2]) if x > 0.027], "(the drawn axis ends at 0.03)")
print("SD over all pixels of the Supplementary Fig. 1c sensor:", V.std(axis=(1, 2), ddof=1), "; pixels within 0.05 V of the median only:",
      flat[:, ~(abs(flat - base) > 0.05).any(0)].std(1, ddof=1))
""")
res("suppfig1d-inter-pixel-variation")

md("""## Histology (`suppfig3-histology-v1`)

> Histology after the recordings shows the sensor's insertion tract within the primary visual cortex.""")
code("claim:suppfig3-histology-v1","""
small = section[::8, ::8]
r0, r1, c0, c1 = 700, 2250, 1100, 2900            # crop around the tract, in image pixels
crop = section[r0:r1:3, c0:c1:3]
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.6, 1]})
ax[0].imshow(small, cmap="gray", vmin=600, vmax=1800, extent=(0, section.shape[1] * um_per_px / 1000, section.shape[0] * um_per_px / 1000, 0))
ax[0].add_patch(plt.Rectangle((c0 * um_per_px / 1000, r0 * um_per_px / 1000), (c1 - c0) * um_per_px / 1000, (r1 - r0) * um_per_px / 1000, fill=False, color="r"))
ax[1].imshow(crop, cmap="gray", vmin=600, vmax=1800, extent=(c0 * um_per_px / 1000, c1 * um_per_px / 1000, r1 * um_per_px / 1000, r0 * um_per_px / 1000))
for a in ax: a.set(xlabel="mm", ylabel="mm")
plt.show()
# The open part of the tract is a bright slit in grey tissue: intensity along rows that cross it.
print("bright slit between columns 1850 and 2100, by row (position in mm, brightness against the tissue on both sides):")
found = []
for y in range(1450, 1900, 50):
    band = section[y - 10:y + 10, 1850:2100].mean(0)
    band = np.convolve(band, np.ones(15) / 15, "same")[10:-10]
    x = int(band.argmax())
    found.append((x + 1860, y))
    print(f"  row {y} ({y * um_per_px / 1000:.2f} mm): column {x + 1860} ({(x + 1860) * um_per_px / 1000:.2f} mm), peak {band.max():.0f}, band median {np.median(band):.0f}")
notch, tip = np.array([1770, 1010]), np.array([2010, 1860])   # read by eye: cortical surface above the tract, lower end of the slit
print(f"surface to lower end of the slit, both read by eye: {np.hypot(*(tip - notch)) * um_per_px / 1000:.2f} mm (the paper gives about 2.0 mm of insertion)")
print(f"caudal end of the cortex (column 640, by eye) to the slit: {(tip[0] - 640) * um_per_px / 1000:.2f} mm")
""")
res("suppfig3-histology-v1")

md("@THRESH")
code("sanity","""
I = {r: pm.saline_interval(D["saline"], r) for r in "abc"}
for r, (lo, hi) in I.items():
    print(f"reading ({r}), x 1e-4 pH: lower {1e4 * lo}\\n                          upper {1e4 * hi}")
def counts(maps, r, rows=slice(None)):
    acid, alk = pm.outside(maps, I[r], rows)
    return acid, alk, acid + alk
share = {}
for r in "abc":
    share[r, "saline"] = counts(D["saline"], r)[2]
    for region, rows in pm.BRAIN_ROWS.items():
        share[r, region] = counts(D["mouse"], r, rows)[2]
table = pd.DataFrame({k: v for k, v in share.items()}, index=A).T
print("\\npercent of pixels outside the thresholds, by direction:")
print(table.round(2).to_string())
inner = slice(24, 110)
print("\\nvariant without the aberrant end rows (rows 25 to 110 of both maps, thresholds from the same rows of saline):")
for r in "abc":
    iv = pm.saline_interval(D["saline"][:, inner], r)
    s, m = sum(pm.outside(D["saline"], iv, inner)), sum(pm.outside(D["mouse"], iv, inner))
    print(f"  ({r}) saline {s}\\n      mouse  {m}, mouse higher in {int((m > s).sum())} of 8")
""")
md("""## Direction-specific maps (`fig2c-direction-specific-patterns`)

> In the mouse V1, each of the eight drifting grating directions induces a distinct spatial pattern of pH change over the sensor's pixels.

Criterion: (a) the maps shift to alkaline for some directions and to acidic for others, and (b) for every direction more pixels of the mouse map than of the saline map are outside the saline interval.""")
code("claim:fig2c-direction-specific-patterns","""
sig = {}
for region, rows in pm.BRAIN_ROWS.items():
    v = D["mouse"][:, rows].reshape(8, -1)
    acid, alk, _ = counts(D["mouse"], "a", rows)
    sig[region] = {"mean": 1e4 * v.mean(1), "median": 1e4 * np.median(v, 1), "alkaline minus acid, %": alk - acid}
print("(a) shift by direction", A)
for region, d in sig.items():
    for k, v in d.items():
        print(f"  {region:13s} {k:24s} {v}  alkaline {int((v > 0).sum())}, acidic {int((v < 0).sum())}")
print("\\n(b) directions with more mouse than saline pixels outside, of 8:")
for r in "abc":
    print(f"  interval ({r}):", {region: int((share[r, region] > share[r, "saline"]).sum()) for region in pm.BRAIN_ROWS})
def split_corr(m):    # how alike the maps of two directions are
    c = np.corrcoef(stats.rankdata(m.reshape(8, -1), axis=1))
    return c[np.triu_indices(8, 1)]
print("\\nrank correlation between the maps of two directions (28 pairs; -1/7 = -0.143 expected for unrelated maps that sum to zero):")
for k in ("mouse", "saline"):
    c = split_corr(D[k]); print(f"  {k}: median {np.median(c):.3f}, range {c.min():.3f} to {c.max():.3f}")
fig, ax = plt.subplots(2, 8, figsize=(11, 7), sharex=True, sharey=True)
for i, k in enumerate(("mouse", "saline")):
    for j in range(8):
        im = ax[i, j].imshow(1e4 * D[k][j], cmap="RdBu_r", vmin=-15, vmax=15, aspect="auto"); ax[i, j].set_title(f"{k} {A[j]}", fontsize=8)
fig.colorbar(im, ax=ax, label="ddpH (x 1e-4)"); plt.show()
print("values outside the colour range (15e-4):", {k: f"{100 * (abs(D[k]) > 15e-4).mean():.1f}%" for k in ("mouse", "saline")})
""")
res("fig2c-direction-specific-patterns")
md("""## No change in saline (`fig2d-no-change-in-saline`)

> The same visual protocol with the sensor in HEPES-buffered saline gives no significant pH changes.

Criterion: no more than 5% of the pixels of the saline experiment pass the one-sample t-test (p < 0.05), over the eight directions together. The trials are not in the dataset, so the test cannot be run here. The Fig. 5b sheet gives the number of pixels that passed the paper's own test, for each of the three saline experiments; those counts are used.""")
code("claim:fig2d-no-change-in-saline finding-counts-below-chance","""
N = 128 * 32
for name, n in (("saline", D["n_saline"]), ("mouse", D["n_mouse"])):
    p = 100 * n / N
    print(f"{name}: percent of 4096 pixels significant, by experiment, over the eight directions: {p.mean(1)}")
    print(f"   by direction (mean over experiments): {p.mean(0)};  largest single value {p.max():.2f}%; mean count {n.mean():.1f}")
print(f"a test at p < 0.05 without any effect passes 5% of pixels: {0.05 * N:.0f} per direction")
# ddpH_trial has the pixel's grand mean removed, which includes the direction itself: the null rate is a little lower.
rng_free = 2 * stats.t.sf(stats.t.ppf(0.975, 29) / np.sqrt(7 / 8), 29)
print(f"   allowing for the direction's own share of the grand mean (variance x 7/8): {100 * rng_free:.1f}%, {rng_free * N:.0f} pixels")
print("counts at or above that:", int((D["n_saline"] >= rng_free * N).sum()), "of 24 saline and", int((D["n_mouse"] >= rng_free * N).sum()), "of 72 mouse")
print("if only the 2240 pixels of 70 rows were counted, percent significant: mouse", (100 * D["n_mouse"] / 2240).mean(1))
print("variant (b), saline pixels outside their own 95% interval, per reading:", {r: share[r, "saline"].mean().round(2) for r in "abc"},
      "%; Fig. 4b (saline against all three experiments):", D["pct_saline"].sum(0).mean(1), "%")
""")
res("fig2d-no-change-in-saline")
md("""## More large changes in the brain (`fig3-more-large-changes-in-brain`)

> In a representative mouse, more pixels show large pH changes than in HEPES-buffered saline, and these changes depend on the grating direction.""")
code("claim:fig3-more-large-changes-in-brain","""
for r in "abc":
    s, m = [np.round(share[r, k] / 100 * N).astype(int) for k in ("saline", "all pixels")]
    print(f"interval ({r}): pixels outside, saline {s} (sum {s.sum()})\\n                              mouse  {m} (sum {m.sum()}), higher in {int((m > s).sum())} of 8 directions, "
          f"ratio of sums {m.sum() / s.sum():.2f}, largest over smallest direction {m.max() / m.min():.2f} (saline {s.max() / s.min():.2f})")
print("for the last 85 and 70 rows, see the percentages in the threshold table above; directions higher than saline:",
      {(r, k): int((share[r, k] > share[r, "saline"]).sum()) for r in "abc" for k in list(pm.BRAIN_ROWS)[1:]})
""")
res("fig3-more-large-changes-in-brain")
md("""## Direction of the shift (`fig3a-direction-of-shift`)

> In a representative mouse, the distribution of pH changes over pixels is shifted towards alkalinity for gratings at 0, 90 and 270 degrees and towards acidity at 45, 135 and 180 degrees.""")
code("claim:fig3a-direction-of-shift","""
stated = {0: 1, 90: 1, 270: 1, 45: -1, 135: -1, 180: -1}
rows_out = []
for region, d in sig.items():
    for k, v in d.items():
        ok = {a: bool(np.sign(v[A.index(a)]) == s) for a, s in stated.items()}
        rows_out.append({"pixels": region, "measure": k, **{str(a): f"{v[i]:+.2f}" for i, a in enumerate(A)}, "agree of 6": sum(ok.values()),
                         "disagree": [a for a, o in ok.items() if not o]})
v = D["mouse"][:, inner].reshape(8, -1)
iv = pm.saline_interval(D["saline"][:, inner], "a")
lo, hi = pm.outside(D["mouse"], iv, inner)
for k, x in (("mean", 1e4 * v.mean(1)), ("median", 1e4 * np.median(v, 1)), ("alkaline minus acid, %", hi - lo)):
    ok = {a: bool(np.sign(x[A.index(a)]) == s) for a, s in stated.items()}
    rows_out.append({"pixels": "rows 25-110", "measure": k, **{str(a): f"{x[i]:+.2f}" for i, a in enumerate(A)}, "agree of 6": sum(ok.values()), "disagree": [a for a, o in ok.items() if not o]})
print("means and medians x 1e-4 pH; counts with interval (a)")
print(pd.DataFrame(rows_out).to_string(index=False))
for r in "bc":
    x = {region: (lambda t: t[1] - t[0])(counts(D["mouse"], r, rows)) for region, rows in pm.BRAIN_ROWS.items()}
    print(f"counts with interval ({r}), agree of 6:", {k: sum(np.sign(q[A.index(a)]) == s for a, s in stated.items()) for k, q in x.items()})
""")
res("fig3a-direction-of-shift")
md("""## No shift in saline (`fig3b-no-shift-in-saline`)

> The direction-dependent shifts of the pH change distributions are not observed in HEPES-buffered saline.""")
code("claim:fig3b-no-shift-in-saline","""
ms, mm = [1e4 * np.median(D[k].reshape(8, -1), axis=1) for k in ("saline", "mouse")]
print("median ddpH x 1e-4, saline:", ms, "\\n                    mouse: ", mm)
print(f"mean |median|: saline {abs(ms).mean():.3f}, mouse {abs(mm).mean():.3f}")
for r in "abc":
    lo, hi = 1e4 * I[r]
    print(f"interval ({r}): saline medians inside for {int(((ms > lo) & (ms < hi)).sum())} of 8, mouse medians inside for {int(((mm > lo) & (mm < hi)).sum())} of 8; narrowest side {min(abs(lo).min(), hi.min()):.3f}")
""")
res("fig3b-no-shift-in-saline")
md("""## Pooled over experiments (`fig4-more-pixels-beyond-threshold`)

> Pooled over experiments, the proportion of pixels whose pH change exceeds the saline 95% interval is higher in mouse brains (n = 9) than in HEPES-buffered saline (n = 3), for the different grating directions.

The proportions are in the dataset and used as given. A pixel counts when it is outside on either side, so the acid and alkali tables are added; each alone is a variant.""")
code("claim:fig4-more-pixels-beyond-threshold","""
tm, ts = D["pct_mouse"].sum(0), D["pct_saline"].sum(0)
for name, m, s in (("acid + alkali", tm, ts), ("acid only", D["pct_mouse"][0], D["pct_saline"][0]), ("alkali only", D["pct_mouse"][1], D["pct_saline"][1])):
    a, b = np.median(m, 0), np.median(s, 0)
    print(f"{name}: median mouse {a}\\n{'':{len(name)}}  median saline {b}, mouse higher in {int((a > b).sum())} of 8")
print("\\nmean over directions, by experiment: mouse", tm.mean(1), " saline", ts.mean(1))
print("mice below the lowest saline experiment:", (np.where(tm.mean(1) < ts.mean(1).min())[0] + 1).tolist())
u = stats.mannwhitneyu(tm.mean(1), ts.mean(1))
print(f"not in the paper, one value per experiment: Mann-Whitney p = {u.pvalue:.3f}")
fig, ax = plt.subplots(figsize=(7, 2.8))
for m, off_, col in ((tm, -0.15, "tab:blue"), (ts, 0.15, "tab:green")):
    for i in range(8): ax.plot(np.full(len(m), i + off_), m[:, i], "o", ms=4, color=col, alpha=0.6)
    ax.plot(np.arange(8) + off_, np.median(m, 0), "_", ms=16, color="k")
ax.set(xticks=range(8), xticklabels=A, xlabel="direction (degrees)", ylabel="% of pixels outside"); plt.show()
print(f"plotted range: mouse {tm.min():.2f} to {tm.max():.2f}, saline {ts.min():.2f} to {ts.max():.2f} (blue mouse, green saline, line median)")
""")
res("fig4-more-pixels-beyond-threshold")
md("""## ANOVA on the number of significant pixels (`fig5b-anova-brain-vs-saline`)

> The number of pixels with statistically significant pH changes, per grating direction, is higher in mouse brains than in HEPES-buffered saline (two-way ANOVA, F(1, 95) = 8.32, p = 0.005).

The counts are used as given. Reading (b) of the groups (inside against outside the brain) needs counts by region, which are not in the dataset.""")
code("claim:fig5b-anova-brain-vs-saline finding-anova-df","""
for label, scale in (("(1) number of pixels", 1), ("(2) relative abundance, % of 4096", 100 / N)):
    print(label)
    for k, (F, a, b, p) in pm.two_way(D["n_saline"] * scale, D["n_mouse"] * scale).items():
        print(f"   {k}: F({a}, {b}) = {F:.3f}, p = {p:.4f}")
print(f"mean count: mouse {D['n_mouse'].mean():.1f}, saline {D['n_saline'].mean():.1f}; 96 values, so 95 is the total degrees of freedom")
print("mean count by mouse:", D["n_mouse"].mean(1), " by saline experiment:", D["n_saline"].mean(1))
print("directions with a higher mean in mice:", int((D["n_mouse"].mean(0) > D["n_saline"].mean(0)).sum()), "of 8")
drop = [pm.two_way(D["n_saline"], np.delete(D["n_mouse"], i, 0))["group, model with interaction"] for i in range(9)]
print("leaving out one mouse at a time, F:", np.array([d[0] for d in drop]), "p:", np.array([d[3] for d in drop]))
""")
res("fig5b-anova-brain-vs-saline")
md("""## Pooled over directions (`fig5c-pooled-brain-vs-saline`)

> Pooled over all grating directions, the number of pixels with significant pH changes is higher in mouse brains than in HEPES-buffered saline (unpaired t-test, p < 0.001).""")
code("claim:fig5c-pooled-brain-vs-saline finding-fig5c-n","""
def tt(label, m, s):
    a, w = stats.ttest_ind(m, s), stats.ttest_ind(m, s, equal_var=False)
    print(f"{label}: {len(m)} against {len(s)}, means {m.mean():.1f} and {s.mean():.1f}; Student t = {a.statistic:.2f}, p = {a.pvalue:.2g}; Welch p = {w.pvalue:.2g}")
nm, ns = D["n_mouse"], D["n_saline"]
tt("(a) one value per experiment and direction", nm.ravel(), ns.ravel())
tt("(b) one value per experiment, mean over directions", nm.mean(1), ns.mean(1))
tt("not in the criterion: one value per direction, mean over experiments, the 'Fig.5c' rows of the workbook", D["n5c"][1], D["n5c"][0])
""")
res("fig5c-pooled-brain-vs-saline")
md("@TAU")
code("claim:suppfig4b-time-constants","""
def traces(name, sign):
    x = sign * 1e4 * D[name]
    return {"(a) median over mice": np.median(x, 0), "(b) all mice together": x.mean(0)}
fits, free = [], []
for name, sign, pf, ps in (("alkaline", 1, 0.2502, 14.19), ("acidic", -1, 0.2310, 6.99)):
    for tr, y in traces(name, sign).items():
        peak = ON + int(np.argmax(y[ON:OFF]))
        for end, stop in (("(a) stimulus end", OFF), ("(b) peak", peak + 1)):
            t, z = np.arange(stop - ON) / RATE, y[ON:stop]
            for const in (False, True):
                f = pm.fit_rising(t, z, const)
                fits.append({"response": name, "end": end, "s": round(t[-1], 2), "trace": tr, "equation": "(b) + constant" if const else "(a) from zero",
                             "fast ms": round(1000 * f["fast"], 1), "slow s": round(f["slow"], 2), "a fast": round(f["a1"], 2), "a slow": round(f["a2"], 2), "c": round(f["c"], 2),
                             "fast ms, fits within 2%": "%.0f-%.0f" % tuple(1000 * np.array(f["fast_range"])), "slow s, within 2%": "%.2f-%.1f" % f["slow_range"],
                             "fast ok": abs(f["fast"] / pf - 1) <= 0.1, "slow ok": abs(f["slow"] / ps - 1) <= 0.1})
                free.append((name, end, tr, "+ constant" if const else "from zero", *np.round(pm.fit_free(t, z, const), 3)))
fits = pd.DataFrame(fits)
print(f"onset at frame {ON + 1}, {RATE} frames/s. Amplitudes in 1e-4 pH.")
print(fits.to_string(index=False))
key = ["end", "trace", "equation"]
print("\\ncombinations with all four constants within tolerance:", int(fits.groupby(key)[["fast ok", "slow ok"]].all().all(axis=1).sum()), "of 8; single constants within tolerance:",
      int(fits["fast ok"].sum()), "fast and", int(fits["slow ok"].sum()), "slow of 16")
print(f"fast constants: {fits['fast ms'].min()} to {fits['fast ms'].max()} ms; below 1 s in {int((fits['fast ms'] < 1000).sum())} of 16. One frame is {1000 / RATE:.0f} ms.")
print(f"fast constants shorter than one frame: {int((fits['fast ms'] < 1000 / RATE).sum())} of 16. Slow constants: {fits['slow s'].min()} to {fits['slow s'].max()} s")
print(f"at 50 frames/s every constant is {RATE / 50:.2f} times these: fast up to {fits['fast ms'].max() * RATE / 50:.0f} ms")
""")
code("claim:suppfig4b-time-constants","""
print("variant, amplitudes of any sign (fast s, slow s; values near 0.001 or 22026 are the limits of the search):")
for f in free: print("  ", *f)
print("fast below 1 s in", sum(f[4] < 1 for f in free), "of", len(free))
print("\\nvariant, a exp(-t/T1) + c exp(-t/T2), any sign (a negative constant means growth):")
for name, sign in (("alkaline", 1), ("acidic", -1)):
    for tr, y in traces(name, sign).items():
        peak = ON + int(np.argmax(y[ON:OFF]))
        for end, stop in (("stimulus end", OFF), ("peak", peak + 1)):
            print(f"   {name}, {tr}, {end}: T1 {pm.fit_exp2(np.arange(stop - ON) / RATE, y[ON:stop])[0]:.3f} s, T2 {pm.fit_exp2(np.arange(stop - ON) / RATE, y[ON:stop])[1]:.2f} s")
print("\\nwithout a fit, how fast the response rises (share of the mean over the last 0.5 s of the stimulus):")
for name, sign in (("alkaline", 1), ("acidic", -1)):
    y = np.median(sign * 1e4 * D[name], 0); top = y[OFF - 22:OFF].mean()
    print(f"   {name}: last frame before onset {y[ON - 1] / top:.2f}, frames 1-5 (to {5 / RATE * 1000:.0f} ms) {y[ON:ON + 5].mean() / top:.2f}, 0.5 s {y[ON + 20:ON + 25].mean() / top:.2f}, 1 s {y[ON + 42:ON + 47].mean() / top:.2f}")
    r = sign * 1e4 * D[name]
    print(f"     by mouse, mean over the first 5 frames {r[:, ON:ON + 5].mean(1)}, over the stimulus {r[:, ON:OFF].mean(1)}")
print("neutral, mean over the stimulus by mouse (x 1e-4):", 1e4 * D["neutral"][:, ON:OFF].mean(1))
fig, ax = plt.subplots(figsize=(8, 3))
tt_ = (np.arange(348) - ON) / RATE
for name, col in (("alkaline", "r"), ("neutral", "gray"), ("acidic", "b")):
    ax.plot(tt_, 1e4 * np.median(D[name], 0), color=col, lw=0.8, label=name)
for x in (0, 2): ax.axvline(x, color="k", ls="--", lw=0.7)
ax.set(xlabel="time (s)", ylabel="ddpH (x 1e-4), median of 9 mice"); ax.legend(); plt.show()
print(f"total notebook time so far {time.time() - started:.0f} s")
""")
res("suppfig4b-time-constants")
md("@SUMMARY")
E
cat > $TMPDIR/w/build.py <<'E'
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import nbformat as nf
from cells import C
try: from concl import R
except ImportError: R={}
nb=nf.v4.new_notebook(); nb.metadata["kernelspec"]={"display_name":"Python 3","language":"python","name":"python3"}
for i,(k,t,s) in enumerate(C):
    if k=="code": c=nf.v4.new_code_cell(s,metadata={"tags":t} if t else {})
    elif k=="result": c=nf.v4.new_markdown_cell(R.get(s,"**Result: pending.** "+s).strip("\n"))
    else: c=nf.v4.new_markdown_cell(R.get(s,s).strip("\n") if s.startswith("@") else s)
    c["id"]=f"c{i:03d}"; nb.cells.append(c)
nf.write(nb,"entries/horiuchi-2020/reproduce_horiuchi_2020.ipynb")
E
python $TMPDIR/w/build.py && time python tools/entry.py run entries/horiuchi-2020 | tail -30
cat > $TMPDIR/w/show.py <<'E'
import json
n=json.load(open('executed/horiuchi-2020/reproduce_horiuchi_2020.ipynb'))
for c in n['cells']:
    if c['cell_type']=='code':
        print('#####',c['metadata'].get('tags'))
        for o in c['outputs']:
            if 'text' in o: print(''.join(o['text']))
            elif o['output_type']=='error': print('\n'.join(o['traceback'])[-1500:])
            else: print('[fig]')
E
python $TMPDIR/w/show.py
```

```
Installed kernelspec registry-horiuchi-2020 in executed/horiuchi-2020/.venv/share/jupyter/kernels/registry-horiuchi-2020
pass  reproduce_horiuchi_2020.ipynb  (17 s)

real	0m21.171s
user	0m15.852s
sys	0m2.902s
##### None
article 11378433 version 1, doi 10.6084/m9.figshare.11378433.v1, loaded in 7 s
Source data_Supplementary Figure 3.tif: 91088565 bytes, MD5 439c0b23103eac86ddaedc52a7db60a4, matches the archive: True
Source Data.xlsx: 1260087 bytes, MD5 6ddd819fedac2db39f55e0117eb5c7ca, matches the archive: True

##### ['sanity']
sheet 'Fig. 2': 261 rows x 263 columns; labels: Fig. 2c Change in pH (mouse); angle0; angle45; angle90; angle135; angle180; angle225; angle270; angle315; Fig. 2d Change in pH (HEPES)
sheet 'Fig. 4': 20 rows x 19 columns; labels: Fig.4a %pixels; Acid; Alkali; angle0; angle45; angle90; angle135; angle180; angle225; angle270; angle315; sample1; sample2; sample3; sample4; sample5; sample6; sample7; sample8; sample9; Fig.4b %pixels
sheet 'Fig. 5': 21 rows x 9 columns; labels: Fig.5b Number of pH changed pixels; angle0; angle45; angle90; angle135; angle180; angle225; angle270; angle315; HEPES1; HEPES2; HEPES3; Mouse1; Mouse2; Mouse3; Mouse4; Mouse5; Mouse6; Mouse7; Mouse8; Mouse9; Fig.5c Number of pH changed pixels; HEPES; Mouse
sheet 'Supplementary Figure 1': 145 rows x 98 columns; labels: Supplementary Figure 1c (Output voltage); pH9.18; pH6.86; pH4.01; Supplementary Figure 1d Inter-pixel variation (SD); pH 9.18; pH 6.86; pH 4.01; sensor1; sensor2; sensor3; sensor4; sensor5; sensor6; sensor7; sensor8; sensor9; sensor10; sensor11; sensor12
sheet 'Supplementary Figure 4': 36 rows x 349 columns; labels: Supplementary Figure4b Change in pH; alkaline response (red); frame; mouse1; mouse2; mouse3; mouse4; mouse5; mouse6; mouse7; mouse8; mouse9; acidic response (blue); neutral response (gray)
image: (5484, 8303) pixels, uint16, values 0 to 2871, 1.246 um per pixel, 10.3 x 6.8 mm

mouse      (8, 128, 32)   pH, Fig. 2c                    missing 0, range 
[... 311 more lines not kept]
```

**Agent**

All cells run, in 17 s. Next I fix one weak check (the "4a" label match), then write the conclusions, README and attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch.py <<'E'
import re,os
p=os.environ["TMPDIR"]+"/w/cells.py"; s=open(p).read()
a=s.index('have = " ".join('); b=s.index('print("numeric columns per sheet:"')
s=s[:a]+'''import re
text = " ".join([str(v) for a in sheets.values() for v in a.ravel() if isinstance(v, str)] + [f["name"] for f in meta["files"]])
print("panels named in the files:", sorted(set(re.findall(r"(?:Supplementary Figure|Fig\\\\.) ?\\\\d+[a-d]?", text))))
print("labels with 'trial', 'border', 'surface', 'light' or 'p value':", [w for w in ("trial", "border", "surface", "light", "p value") if w in text.lower()])
'''+s[b:]
s=s.replace('print("printed:   ", want, " +-", tol)','print("printed:   ", want.tolist(), " +-", tol.tolist())')
s=s.replace('''s for a, s in stated.items()) for k, q in x.items()})''','''s for a, s in stated.items()).item() for k, q in x.items()})''')
s=s.replace('{r: share[r, "saline"].mean().round(2) for r in "abc"}','{r: round(float(share[r, "saline"].mean()), 2) for r in "abc"}')
open(p,"w").write(s)
E
python $TMPDIR/w/patch.py
cat > $TMPDIR/w/concl.py <<'E'
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
R={}
R["@HEADER"]="""
# Reproducing Horiuchi, Agetsuma et al. (2020) from FIGSHARE:11378433

**Paper.** Horiuchi H, Agetsuma M, Ishida J, Nakamura Y, Cheung DL, Nanasaki S, Kimura Y, Iwata T, Takahashi K, Sawada K, Nabekura J (2020). CMOS-based bio-image sensor spatially resolves neural activity-dependent proton dynamics in the living brain. *Nature Communications*. [doi:10.1038/s41467-020-14571-y](https://doi.org/10.1038/s41467-020-14571-y). The claims file was written from the version of record (PMC7002452) and its Supplementary Information.

**Dataset.** [FIGSHARE:11378433](https://doi.org/10.6084/m9.figshare.11378433.v1), version 1. The paper links the item by a private share address and names no version. Version 1 is the only published one. It holds two files, read into memory:

| File | id | MD5 |
|---|---|---|
| Source Data.xlsx | 20222829 | 6ddd819fedac2db39f55e0117eb5c7ca |
| Source data_Supplementary Figure 3.tif | 20222835 | 439c0b23103eac86ddaedc52a7db60a4 |

These are the source data of the figures: values after the paper's processing, without recordings or trials. Several claims are therefore tested from the paper's own intermediate values (pixel counts, proportions, SDs), and the steps before them are not checked.

| Claim | Tested or blocked |
|---|---|
| fig1-sensor-specifications | tested, without the pixel pitch |
| suppfig1a-ph-sensitivity | tested on the calibration of Supplementary Fig. 1c |
| suppfig1b-defective-pixels | blocked, data missing |
| suppfig1c-ph-levels-distinct | tested |
| suppfig1d-inter-pixel-variation | tested from the SDs given |
| suppfig2-insertion-depth | blocked, data missing |
| suppfig3-histology-v1 | tested by eye |
| fig2c-direction-specific-patterns | tested |
| fig2d-no-change-in-saline | tested from the counts of Fig. 5b |
| fig3-more-large-changes-in-brain | tested |
| fig3a-direction-of-shift | tested |
| fig3b-no-shift-in-saline | tested |
| fig4-more-pixels-beyond-threshold | tested from the proportions given |
| fig5a-significant-pixels-differ-by-direction | blocked, data missing |
| fig5b-anova-brain-vs-saline | tested from the counts given |
| fig5c-pooled-brain-vs-saline | tested from the counts given |
| suppfig4a-three-response-types | blocked, data missing |
| suppfig4b-time-constants | tested |

No result here uses random draws, so there are no seeds.
"""
R["@CHECK1"]="""
The sheets hold what the item's description lists: eight directions, nine mice, three saline experiments, 12 sensors, 128 x 32 pixels. Nothing is missing. The maps sum to zero over directions, as Eq. 6 implies. The percentages of Fig. 4 are whole counts out of 4096, so they are shares of the whole sensing area, not of the brain part. pH changes are of the order of 1e-4 pH. No sheet states a unit, a time or a definition beyond these labels.
"""
R["@CHECK2"]="""
The time courses carry frame numbers only. The response starts at frame 88 and steps back at frame 175 in both median traces. The 87 frames between them are the 2 s of the stimulus, and the trace is exactly four times that, the 8 s of Supplementary Fig. 4 (2 s before, 2 s stimulus, 4 s after). The deposited traces therefore run at 43.5 frames/s, not the 50 frames/s of the paper. The edges are less clear in some single mice. The time axis below uses 43.5 frames/s.
"""
R["@CHECK3"]="""
The first rows and the last rows of the mouse map vary 5 or more times as much as a typical row, and the calibration sensor has its aberrant pixels in the same places (13.7% of the first 16 rows and 67.0% of the last 16). These are probably the defective pixels the paper mentions. The files do not flag them. The analysis keeps them where the claim uses all pixels and shows variants without them.

Fig. 4 numbers its brain experiments "sample1" to "sample9" and Fig. 5 "Mouse1" to "Mouse9". The numbering is consistent with being the same for most (seven of nine samples correlate best with the mouse of the same number), but this is not shown. No single set of thresholds makes the two maps of Fig. 2 give the proportions of any pair of Fig. 4 rows, so which experiments the maps come from, or how the thresholds were computed, cannot be recovered.
"""
R["@BLOCKED"]="""
### Blocked claims

- `suppfig1b-defective-pixels`: the voltage maps of the 12 sensors, and the one of Supplementary Fig. 1b, are not in the dataset. The one calibration map there is (Supplementary Fig. 1c) is of another recording (about 1.42 V at pH 4.01, where Supplementary Fig. 1a shows 2.30 V). The paper gives no threshold for a defective pixel either.
- `suppfig2-insertion-depth`: the voltages under white light are not in the dataset, nor is the brain border.
- `fig5a-significant-pixels-differ-by-direction`: needs the 30 trial values, or the significance map, of each pixel and direction. Only counts per experiment are given, without sign or position. The criterion holds under one of four readings of the test, and none can be run.
- `suppfig4a-three-response-types`: needs trial values, or the pixel time courses, of the representative experiment. Only medians per mouse and response type are given, without the number of pixels in each.

The paper says that data other than the source data are "available from the author upon request" (Data availability). They are in no public archive that the paper names.
"""
R["fig1-sensor-specifications"]="""
**Result: partially reproduced.** The maps of the mouse, the saline and the calibration all have 128 x 32 pixels. The time courses run at 43.5 frames/s if the stimulus lasts 2 s, which is outside 45 to 55; moving an edge by one frame gives 43.0 or 44.0. The dataset holds nothing that gives the pixel pitch, so that part is not tested. The rate is that of the deposited traces; whether the sensor itself recorded at 50 frames/s cannot be seen from them.
"""
R["suppfig1a-ph-sensitivity"]="""
**Result: not reproduced on the calibration that is deposited.** The five central pixels give 43.4 to 45.0 mV/pH and the average of all pixels 38.9 mV/pH, below the 46.44 the tolerance allows. The median of all pixels gives 43.2, and 7.1% of the pixels are steeper than 46.44. This is a different recording from the one behind 51.6 mV/pH, whose voltages are not deposited, so the result says that the value does not hold for this sensor, not that it was computed wrongly. The two readings with a pH 10.01 buffer cannot be run. The central pixels are still above the 32.8 mV/pH of the previous sensor.
"""
R["suppfig1c-ph-levels-distinct"]="""
**Result: partially reproduced.** The ANOVA and all three Tukey comparisons are significant (largest p 5.7e-12 or lower in every version). The ranges overlap with all pixels, and also when the dark pixels are left out at any of the thresholds shown, because other pixels read far too high (up to 1.86 V at pH 9.18). At the midpoints between the levels, 460, 425 and 107 of 4096 pixels are on the wrong side. The three levels separate completely only when pixels more than 0.05 V from the median on either side are left out, 14.0% of the sensor, an exclusion the paper does not describe. Within a pixel the three voltages are in the right order for 97.0%.
"""
R["suppfig1d-inter-pixel-variation"]="""
**Result: reproduced.** The mean SDs are 0.0063, 0.0046 and 0.0214, and the medians 0.0061, 0.0037 and 0.0171, which are the printed values. Both readings are within tolerance and below 0.027. The printed ± matches the SD over the 12 sensors (0.0012, 0.0027, 0.0117). Two sensors have an SD of 0.0407 and 0.0497 at pH 4.01, above 0.027; they lie beyond the axis of Supplementary Fig. 1d, which ends at 0.03, although its legend says that the whiskers show the minimum and maximum. The SD over all pixels of the one sensor with a map is 0.11 to 0.13, so the SDs given here must leave out aberrant pixels in a way the paper does not describe.
"""
R["suppfig3-histology-v1"]="""
**Result: reproduced, judged by eye.** The section shows a narrow tract from the dorsal surface of the posterior cortex down to the white matter above the hippocampus. Its lower part is an open slit, brighter than the tissue beside it from about 1.9 to 2.3 mm on the image's vertical axis. It lies 1.7 mm in front of the caudal end of the cortex, above the posterior hippocampus, where the primary visual cortex is in a sagittal section. The section has no landmark, atlas plate or lateral coordinate, so the area is an assumption. The tract is about 1.1 mm long from surface to tip, against the 2.0 mm of insertion the paper gives; the plane of the section and shrinkage could account for part of this.
"""
R["@THRESH"]="""
## Thresholds from saline

Four claims use the "95% confidence interval" of the saline values. The paper computes it from three saline experiments; the dataset holds the map of one, so the interval is taken from that map, per direction. The readings are (a) the range that holds the central 95% of the pixels, (b) the mean plus and minus 1.96 SD and (c) the confidence interval of the mean over pixels. Averaging or pooling the three experiments, and the interval over experiments, cannot be run. With reading (a), 5% of the saline pixels are outside by construction.

The brain border is not in the dataset. All pixels are used, and the last 85 rows (2.0 mm) or 70 rows (the number of brain pixels in Supplementary Fig. 4a) stand in for the brain.
"""
R["fig2c-direction-specific-patterns"]="""
**Result: reproduced, on an assumption.** (a) The mouse map shifts to alkaline for 3 or 4 directions and to acidic for the others, by mean, median or counts. (b) More pixels are outside the saline interval in the mouse than in saline for all eight directions, under all three intervals and all three pixel sets. The paper gives no measure of how distinct the maps are. The rule is weak, since (a) must hold for values that sum to zero over directions. A direct comparison does not separate the mouse from saline: maps of two directions are about as unlike each other in saline (median rank correlation -0.131) as in the mouse (-0.137), both near the -0.143 of unrelated maps.
"""
R["fig2d-no-change-in-saline"]="""
**Result: reproduced, on an assumption.** By the paper's own counts, 0.47% to 0.66% of the pixels of each saline experiment are significant, far below the limit of 5%. The outcome does not depend on which of the three is the representative one. The limit does not separate saline from brain, as all nine mice are below it too (0.48% to 1.46%). The counts are also far below what the test described would pass by chance, 152 to 205 pixels per direction: none of the 24 saline counts and 2 of the 72 mouse counts reach 152. The test behind the counts must be stricter than p < 0.05 at each pixel over independent trials, or the trial values must be far from independent. The paper mentions no correction.
"""
R["fig3-more-large-changes-in-brain"]="""
**Result: reproduced, on an assumption.** With interval (a), 543 to 921 pixels of the mouse map are outside, against 206 of the saline map, for every direction. With (b) and (c) the mouse is also higher in all eight, though with (c) nearly every pixel of both maps is outside. The same holds for the last 85 and 70 rows and without the aberrant end rows. The count depends on direction (largest over smallest 1.70 with (a)), with most at 90 degrees. The interval comes from one saline map, the same one it is compared with.
"""
R["fig3a-direction-of-shift"]="""
**Result: partially reproduced, on an assumption.** By the median, and by which threshold of interval (a) more pixels pass, four of the six directions have the stated sign: 0 and 90 degrees are alkaline, 45 and 180 acidic. At 0 degrees over all pixels the count is a near tie (+0.02%). The other two are reversed: 135 degrees is alkaline and 270 acidic. This holds in the last 85 and 70 rows and without the end rows. By the mean over all pixels, which the aberrant end rows dominate, only three agree; without those rows the mean gives four. Counts with intervals (b) and (c) give two to four. No reading gives all six. If the mouse of Fig. 3a is not that of Fig. 2c, this map does not test the claim.
"""
R["fig3b-no-shift-in-saline"]="""
**Result: reproduced, on an assumption.** The saline medians are at most 0.26e-4 pH from zero and inside interval (a) for all eight directions. This is a lenient limit: the mouse medians are inside it for all eight directions too. The saline medians are smaller (mean size 0.094e-4 against 0.723e-4). Interval (b) gives the same; with interval (c), one saline median is outside.
"""
R["fig4-more-pixels-beyond-threshold"]="""
**Result: reproduced, on an assumption.** The median proportion is 5.9% to 8.4% in the mice and 3.6% to 4.6% in saline, higher in the mice for all eight directions. For the alkaline side alone it is higher in all eight, for the acid side in seven. Mice 1 and 3 are below every saline experiment. With one value per experiment, nine against three, the difference is not significant (Mann-Whitney p = 0.28, a test the paper does not report).
"""
R["fig5b-anova-brain-vs-saline"]="""
**Result: reproduced.** The group effect in a two-way ANOVA with an interaction term is F = 8.32, p = 0.0050, the printed values, with a mean of 44.1 pixels in mice and 23.6 in saline. The degrees of freedom are 1 and 80, not 1 and 95, which is the total. The effect is the main effect of the group and not the interaction the Results name, which is F(7, 80) = 0.18, p = 0.99: how much higher the brain counts are does not depend on direction. Without the interaction term F is 8.91, also within tolerance. Leaving out any one mouse keeps p at 0.01 or below. The eight directions of one experiment are treated as independent; see the next claim for one value per experiment.
"""
R["fig5c-pooled-brain-vs-saline"]="""
**Result: partially reproduced.** The brain counts are higher, with p = 0.0034 over 72 against 24 values and p = 0.032 over 9 against 3 experiments, so p < 0.05 holds and p < 0.001 does not. Welch's version gives p = 3e-06 and 0.0025. The workbook's own Fig. 5c rows hold neither: they are eight means over experiments, one per direction. A t-test on those gives p = 3.5e-05, which would explain the printed p < 0.001. It treats directions as the replicates, where the legend gives n = 9 and 3.
"""
R["@TAU"]="""
## Time constants (`suppfig4b-time-constants`)

> Over all pixels in the brain, directions and animals, brain pH changes on a sub-second order during visual stimulation, with fast time constants of 250.2 ms (alkaline) and 231.0 ms (acidic) and slow ones of 14.19 s and 6.99 s.

The deposited traces are one per mouse and response type. The eight combinations of the criterion are run: the end of the fitted phase, the trace, and the equation. The trace for all mice together is their mean, which gives the same least-squares fit as the nine traces together. "Rising" is taken to mean that both components go in the direction of the response. Time zero is the first frame of the stimulus.
"""
R["suppfig4b-time-constants"]="""
**Result: partially reproduced, on an assumption.** No combination gives the printed constants, and none of the 32 single values is within tolerance. The fast constant is below 1 s in all 16 fits (5 to 332 ms), so the response is of sub-second order. In 12 of the 16 it is shorter than one frame (23 ms), where the fit only says that the trace jumps, and it often sits at the lower limit of the search. The slow constant is 0.45 to 100 s and poorly constrained. Without a fit, about 70% of the final level is reached within 115 ms. When the two components may go in opposite directions, 3 of 16 fits have a fast constant above 1 s, so the outcome rests on reading "rising" as above. A sum of two plain exponentials fitted up to the peak gives 0.13 to 0.38 s, and slow constants of 4 to 15 s, near the printed ones but not within tolerance.

The response types were chosen by comparing the 2 s before with the 2 s of the stimulus in the same trials. That choice alone can give noise a sharp step at both edges of the stimulus, so the step is not independent evidence of a fast pH change. This was not tested here.
"""
R["@SUMMARY"]=f"""
## Summary

{SENT}

| Claim | Outcome |
|---|---|
| fig1-sensor-specifications | partially reproduced |
| suppfig1a-ph-sensitivity | not reproduced |
| suppfig1b-defective-pixels | blocked: data missing |
| suppfig1c-ph-levels-distinct | partially reproduced (assumption) |
| suppfig1d-inter-pixel-variation | reproduced |
| suppfig2-insertion-depth | blocked: data missing |
| suppfig3-histology-v1 | reproduced (assumption) |
| fig2c-direction-specific-patterns | reproduced (assumption) |
| fig2d-no-change-in-saline | reproduced (assumption) |
| fig3-more-large-changes-in-brain | reproduced (assumption) |
| fig3a-direction-of-shift | partially reproduced (assumption) |
| fig3b-no-shift-in-saline | reproduced (assumption) |
| fig4-more-pixels-beyond-threshold | reproduced (assumption) |
| fig5a-significant-pixels-differ-by-direction | blocked: data missing |
| fig5b-anova-brain-vs-saline | reproduced |
| fig5c-pooled-brain-vs-saline | partially reproduced |
| suppfig4a-three-response-types | blocked: data missing |
| suppfig4b-time-constants | partially reproduced (assumption) |

**How the analysis differs from the paper's.** It starts from the source data of the figures, so conversion to pH, averaging over trials and the test at each pixel are not repeated. The saline thresholds come from one saline map, not three. The brain part of the sensor is approximated by rows. The sensitivity is computed from another calibration than the paper's.

**What was found about the dataset.** The time courses have no time axis and run at 43.5 frames/s where the paper says 50. Trial values, significance maps, the brain border and three calibration and light recordings are not deposited. Aberrant pixels are not flagged. The numbering of experiments is not tied between sheets, and the maps of Fig. 2 are not identified. The title says "awake brain", while the mice were under urethane.

**What was found about the paper.** The ANOVA's degrees of freedom and the name of its effect do not fit the data. The p < 0.001 of Fig. 5c appears only with directions as replicates. Supplementary Fig. 1d leaves out two sensors. The voltages of Supplementary Fig. 1c give a lower sensitivity than Supplementary Fig. 1a. The counts of significant pixels are below the chance level of the test described.
"""
E
cat > entries/horiuchi-2020/README.md <<'E'
# Horiuchi, Agetsuma et al. (2020) from Figshare item 11378433

Tests the findings of [Horiuchi, Agetsuma et al. (2020)](https://doi.org/10.1038/s41467-020-14571-y)
on [FIGSHARE:11378433](https://doi.org/10.6084/m9.figshare.11378433.v1), version 1, the source data
of the paper's figures: pH changes in mouse visual cortex measured with an implanted 128 x 32 pixel
proton image sensor during drifting gratings, and the same in saline.

| Claim | Outcome |
|---|---|
| Sensor of 128 x 32 pixels, 23.55 um, 50 frames/s | Partially reproduced |
| pH sensitivity of 51.6 mV/pH | Not reproduced |
| 2.89% of pixels are defective | Blocked: data missing |
| Voltages at three pH values are distinct and do not overlap | Partially reproduced (assumption) |
| Low inter-pixel variation over 12 sensors | Reproduced |
| Sensor inserted to about 2.0 mm | Blocked: data missing |
| Insertion tract in V1 | Reproduced (assumption) |
| Distinct maps for the eight directions | Reproduced (assumption) |
| No significant change in saline | Reproduced (assumption) |
| More pixels with large changes in the mouse than in saline | Reproduced (assumption) |
| Alkaline shift at 0, 90, 270 and acidic at 45, 135, 180 degrees | Partially reproduced (assumption) |
| No such shift in saline | Reproduced (assumption) |
| Higher proportion of pixels beyond threshold, 9 mice against 3 saline | Reproduced (assumption) |
| Significant pixels differ by direction (Figure 5a) | Blocked: data missing |
| Two-way ANOVA, brain against saline, F = 8.32 | Reproduced |
| Pooled t-test, brain against saline, p < 0.001 | Partially reproduced |
| Alkaline, acidic and neutral pixels in one experiment | Blocked: data missing |
| Time constants of the pH change | Partially reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset holds processed values, not recordings or trials, so the steps before them are not
checked. The pH sensitivity is tested on a different calibration from the paper's, whose voltages are
not deposited.

Checks made on the data: file MD5s, counts of mice, saline experiments, sensors, pixels and
directions, missing values, that the maps sum to zero over directions, that the percentages are whole
counts of 4096 pixels, that the Fig. 5c rows are the means of the Fig. 5b rows, and the frame rate from
the edges of the stimulus. The last one failed: the time courses run at 43.5 frames/s, not 50.

The attempt record is [`attempts/horiuchi-2020-01.yaml`](../../attempts/horiuchi-2020-01.yaml).

- `reproduce_horiuchi_2020.ipynb`: the analysis, under a minute.
- `protonmaps.py`: loading the workbook and image, the saline thresholds, the two-way ANOVA and the
  exponential fits. Other notebooks on this dataset can import it.
E
cat > $TMPDIR/w/rec.py <<'E'
import yaml
NB="reproduce_horiuchi_2020.ipynb"
O=[]
def o(claim,outcome,notes,dev=None,measured=None,assumed=False,blocked=None):
    d=dict(claim=claim,outcome=outcome)
    if blocked: d["blocked_by"]=blocked
    else: d.update(notebook=NB,output="claim:"+claim)
    if measured is not None: d["measured"]=measured
    if assumed: d["assumed"]=True
    d["notes"]=notes
    if dev: d["deviations"]=dev
    O.append(d)
ONE="The saline interval comes from the one saline map in the dataset (Fig. 2d); the paper computes it from three saline experiments (Fig. 3 legend). Averaging or pooling the three, and the interval over experiments, could not be run."
BR="The brain border is not in the dataset. All pixels are used, with the last 85 rows (2.0 mm, Results, Visualized pH changes, paragraph 2) and the last 70 rows (about the number of brain pixels drawn in Supplementary Fig. 4a) as stand-ins for the brain."
o("fig1-sensor-specifications","partially_reproduced","All maps are 128 x 32 pixels. The time courses of Supplementary Fig. 4b have 348 frames, with the stimulus edges 87 frames apart. With a 2 s stimulus this is 43.5 frames/s (43.0 or 44.0 if an edge is off by one frame), outside 45 to 55, and the whole trace is then the 8 s the legend describes. The pixel pitch is not in the files and is not tested. The rate is that of the deposited traces; the sensor's own rate cannot be seen from them.",
  ["The frame rate is inferred from the 2 s stimulus (Methods, Visual stimulation: 'a 2 s presentation of one of the drifting gratings') and the 2, 2 and 4 s windows (Methods, Data analysis, last paragraph), as the traces have no time axis.","The pixel pitch is not tested."])
o("suppfig1a-ph-sensitivity","not_reproduced","On the calibration of Supplementary Fig. 1c (pH 4.01, 6.86, 9.18), five central pixels give 43.9 mV/pH (43.4 to 45.0 over three placements) and the average of all pixels 38.9, both below 46.44. The median of all pixels gives 43.2. The voltages behind the printed 51.6 (Supplementary Fig. 1a) are not deposited. They are from another recording, 2.30 V at pH 4.01 against 1.42 V here. The result says that 51.6 does not hold for the sensor deposited, not that it was computed wrongly. The readings with a pH 10.01 buffer could not be run. The central pixels are above the 32.8 mV/pH of the previous sensor.",
  ["Tested on the calibration of Supplementary Fig. 1c, not on that of Supplementary Fig. 1a.","The paper does not say which five central pixels are meant; three placements at the center are shown and give the same outcome.","Only the buffers of the Methods (reading (a)) are in the dataset."],43.9)
o("suppfig1b-defective-pixels","blocked","Neither the voltage maps of the 12 sensors nor that of Supplementary Fig. 1b is in the dataset, which was searched sheet by sheet. The one calibration map there is (Supplementary Fig. 1c) is of another recording. The paper also gives no threshold for a dark pixel, a second reason (methods underspecified). Question for the authors: how was a defective pixel defined, and over which sensors was 2.89% averaged?",blocked="data_missing")
o("suppfig1c-ph-levels-distinct","partially_reproduced","The ANOVA and all Tukey pairs have p < 0.001 in every version. The ranges overlap with all pixels (0.016-1.863, 0.017-1.898 and 0.020-1.990 V) and with dark pixels left out at five thresholds from 0.02 to 0.2 V below the median, or as the darkest 2.89%, because other pixels read too high. At the midpoints between levels, 460, 425 and 107 of 4096 pixels are on the wrong side. The levels separate only when pixels more than 0.05 V from the median on either side are left out, 14.0% of the sensor. Question for the authors: were pixels left out of Supplementary Fig. 1c, and by what rule?",
  ["Assumed that a defective pixel is one that reads low, from 'The dark pixels at the bottom mean defective pixels' (Supplementary Fig. 1b legend). No threshold is given; several are run and agree. Leaving out pixels that read high as well, which the paper does not describe, would change the outcome to reproduced."],assumed=True)
o("suppfig1d-inter-pixel-variation","reproduced","Means 0.0063, 0.0046 and 0.0214; medians 0.0061, 0.0037 and 0.0171, which are the printed values. Both readings match and are below 0.027. The printed ± matches the SD over 12 sensors (0.0012, 0.0027, 0.0117). Two of 12 sensors are above 0.027 at pH 4.01 (0.0407 and 0.0497).",
  ["The SD of each sensor is used as given, as the voltages of the 12 sensors are not in the dataset. The one voltage map there is has an SD of 0.11 to 0.13 over all pixels, so the SDs given must leave out aberrant pixels by a rule the paper does not state.","The paper does not say whether the central value is a mean or a median; both are shown and both match."],[0.0063,0.0046,0.0214])
o("suppfig2-insertion-depth","blocked","The voltages before and during white light are not in the dataset, nor is the brain border drawn in Figs. 2c and 5a. The paper names no public archive for them (Data availability, 'available from the author upon request').",blocked="data_missing")
o("suppfig3-histology-v1","reproduced","Judged by eye on the deposited image. A narrow tract runs from the dorsal surface of the posterior cortex to the white matter above the hippocampus, 1.7 mm in front of the caudal end of the cortex; its lower part is a slit brighter than the tissue beside it. The tract is about 1.1 mm long from surface to tip, against 2.0 mm of insertion in the paper; the plane of the section and shrinkage could account for part of this. Question for the authors: how was the area identified as V1 on this section?",
  ["Assumed that this part of the posterior dorsal cortex, above the posterior hippocampus, is V1. The image has no landmark or atlas plate; the craniotomy was centered 3.0 mm posterior and 2.5 mm lateral to Bregma (Methods, Insertion of the proton image sensor, paragraph 2)."],assumed=True)
o("fig2c-direction-specific-patterns","reproduced","Both parts hold. The mouse map shifts to alkaline for 3 or 4 directions and to acidic for the others, by mean, median or counts. More mouse than saline pixels are outside the interval for all eight directions, under intervals (a), (b) and (c) and three pixel sets; with (a), 13.3% to 22.5% against 5.0%. The rule is weak, as values that sum to zero must shift both ways. The maps of two directions are about as unlike each other in saline (median rank correlation -0.131) as in the mouse (-0.137). Question for the authors: how was it judged that the patterns are distinct?",
  ["Assumed that the two parts of the criterion stand for 'distinct', as the paper gives no measure.",ONE,BR],assumed=True)
o("fig2d-no-change-in-saline","reproduced","By the counts of Fig. 5b, 0.60%, 0.66% and 0.47% of the pixels of the three saline experiments are significant, so the outcome is the same whichever is the representative one. By direction the mean is 0.49% to 0.64%. The 5% limit does not separate saline from brain, as all nine mice are below it (0.48% to 1.46%). The counts are far below the 152 to 205 pixels per direction that the test described would pass by chance; see the finding on this. Variant (b), saline pixels outside their own interval, gives 5.0% with (a) and 0.7% with (b).",
  ["The trials are not in the dataset, so the t-test was not run; the paper's own counts of significant pixels (Fig. 5b sheet) are used. That sheet's test is the one of Fig. 5a (Fig. 5 legend).","Assumed, as the criterion states, that the t-test decides and that 5% of pixels is the limit."],assumed=True)
o("fig3-more-large-changes-in-brain","reproduced","With interval (a), 543 to 921 mouse pixels are outside against 206 saline pixels, higher for all eight directions (ratio of sums 3.07). Also higher for all eight with (b) (ratio 8.76) and (c) (ratio 1.03, where nearly all pixels of both maps are outside), in the last 85 and 70 rows, and without the aberrant end rows. The largest count is at 90 degrees, 1.70 times the smallest.",
  [ONE+" With reading (a), 5% of the saline pixels are outside by construction.",BR,"Assumed that the mouse and saline maps of Fig. 2 are the representative experiments of Fig. 3."],assumed=True)
o("fig3a-direction-of-shift","partially_reproduced","By the median and by counts with interval (a), four of six directions agree (0 and 90 alkaline, 45 and 180 acidic) and two are reversed (135 alkaline, 270 acidic), for all pixels, the last 85 and 70 rows and without the end rows. At 0 degrees over all pixels the count is a near tie (+0.02%). The mean over all pixels gives three of six, and four without the end rows. Counts with interval (b) give two and with (c) three or four. No reading gives six. Question for the authors: how was the shift judged, and is the mouse of Fig. 3a that of Fig. 2c?",
  ["Assumed that the median, or the counts with interval (a), measure the shift. The mean over all pixels, which would give not reproduced, is dominated by the aberrant rows at the ends of the sensor; interval (b) is widened by the same pixels.","Assumed that the mouse of Fig. 3a is that of Fig. 2c, the only mouse map in the dataset; the paper calls both representative.",ONE,BR],assumed=True)
o("fig3b-no-shift-in-saline","reproduced","The saline medians are at most 0.26e-4 pH from zero and inside interval (a) for all eight directions (narrowest side 4.66e-4). The limit is lenient, as the mouse medians are inside it too. Mean size of the median 0.094e-4 in saline and 0.723e-4 in the mouse. All eight inside with (b), seven with (c).",
  ["Assumed, as the criterion states, that the median is the center and the interval its limit.",ONE],assumed=True)
o("fig4-more-pixels-beyond-threshold","reproduced","Median proportions 5.9% to 8.4% in mice and 3.6% to 4.6% in saline, higher in mice for all eight directions; for the alkaline side alone in eight, for the acid side in seven. Mice 1 and 3 are below every saline experiment. With one value per experiment the difference is not significant (Mann-Whitney p = 0.28; the paper reports no test).",
  ["The proportions are used as given; how the interval was computed is not checked.","The acid and alkaline tables are added, as a pixel counts when it exceeds the interval on either side (Fig. 4 legend).","Assumed, as the criterion states, that a higher median for every direction is what the figure shows."],assumed=True)
o("fig5a-significant-pixels-differ-by-direction","blocked","The trial values and the significance map are not in the dataset. The Fig. 5b sheet gives counts per experiment without sign or position. Those counts are below 5% of the sensor for every mouse (0.48% to 1.46%), so the first part of the criterion would fail for the test the paper used if the count is over the whole sensor, but the other readings of the test cannot be run. Question for the authors: what was each pixel compared with, and was the test corrected?",blocked="data_missing")
o("fig5b-anova-brain-vs-saline","reproduced","Group effect F(1, 80) = 8.32, p = 0.0050 with an interaction term, and F(1, 87) = 8.91, p = 0.0037 without; mean count 44.1 in mice and 23.6 in saline. The printed 95 is the total degrees of freedom. The interaction is F(7, 80) = 0.18, p = 0.99. Relative abundance gives the same F. Leaving out one mouse gives F from 6.99 to 10.48 and p of 0.01 or below.",
  ["The counts are used as given.","Several readings are open (model, effect, measure). The group effect matches in both models; the interaction the Results name does not. Inside against outside the brain cannot be run, as counts by region are not in the dataset."],8.32)
o("fig5c-pooled-brain-vs-saline","partially_reproduced","Student's t-test gives p = 0.0034 over 72 against 24 values and p = 0.032 over 9 against 3 experiments, with the brain higher (44.1 against 23.6). Welch's version gives 3e-06 and 0.0025. The workbook's Fig. 5c rows are means over experiments, one per direction; a t-test of those 8 against 8 gives p = 3.5e-05, which would explain the printed p < 0.001. It is not a reading of the criterion, and it takes directions as the replicates where the legend gives n = 9 and 3.",
  ["The counts are used as given.","Pooling is open in the paper; both readings of the criterion give the same outcome."])
o("suppfig4a-three-response-types","blocked","The trial values and pixel time courses of the representative experiment are not in the dataset. The Supplementary Fig. 4b sheet has one median trace per mouse and response type, all present for the nine mice, without the number of pixels in each.",blocked="data_missing")
o("suppfig4b-time-constants","partially_reproduced","No combination of the criterion's readings gives the four constants, and none of the 32 single values is within tolerance. The fast constant is below 1 s in all 16 fits (5 to 332 ms), and shorter than one frame (23 ms) in 12. The slow one is 0.45 to 100 s and poorly constrained. The values given are for the first combination (stimulus end, median over mice, from zero); the acidic fast value is the lower limit of the search. About 70% of the final level is reached within 115 ms. At 50 frames/s all constants would be 0.87 times these. With amplitudes of either sign, 3 of 16 fits have a fast constant above 1 s, which would give not reproduced. Two plain exponentials fitted up to the peak give 0.13 to 0.38 s, with slow constants of 4 to 15 s. The response types were selected on the same trials, which can by itself give a step at the stimulus edges; not tested. Question for the authors: what were the exact equation, the fitted interval, the trace and the frame rate?",
  ["Assumed that both components of 'a sum of two rising exponentials' go in the direction of the response.","Time is set at 43.5 frames/s from the 2 s stimulus (Methods, Visual stimulation), not the 50 frames/s of the paper.","The search range of the constants, 5 ms to 100 s, is a standard choice."],[9.1,0.47,5.0,0.52],assumed=True)
F=[]
def f(kind,st,sev=None,out=None,about=None):
    d=dict(kind=kind)
    if about: d["about"]=about
    if sev: d["severity"]=sev
    d["statement"]=st
    if out: d.update(notebook=NB,output=out)
    F.append(d)
f("metadata_insufficient","The time courses of Supplementary Fig. 4b have a frame number and no time or frame rate. The edges of the 2 s stimulus are 87 frames apart and the 8 s trace has 348 frames, so they run at 43.5 frames/s, where the paper gives 50. Taking 50 makes every time constant 13% too short and puts the stimulus onset 13 frames late.","major","finding-frame-rate")
f("data_missing","The item holds processed source data only. Trial values, the significance map of Fig. 5a, the brain border, the voltages of Supplementary Figs. 1a and 1b, the light response of Supplementary Fig. 2 and the pixel time courses of Supplementary Fig. 4a are not in it, and the paper offers them on request. Four claims cannot be tested and the pixel statistics cannot be repeated.","major","finding-not-deposited")
f("metadata_error","The item's title says the data were measured 'in the awake brain', and its description does not mention anesthesia. The paper says that the mice were anesthetized with urethane for the recordings (Methods, Insertion of the proton image sensor, paragraph 2).","major","finding-title-awake")
f("metadata_insufficient","Aberrant pixels are not flagged. In the mouse map of Fig. 2c, 10 of the first 29 rows and 13 of the last 17 vary more than 5 times as much as a typical row, and in the calibration map 9% to 12.5% of pixels are more than 0.05 V from the median. They decide the sign of the mean pH change for one direction. The paper reports 2.89% of defective pixels without a rule.","minor","finding-aberrant-pixels")
f("identifier_missing","Experiments are 'sample1' to 'sample9' in Fig. 4 and 'Mouse1' to 'Mouse9' in Fig. 5 with nothing that ties them, and the experiments of the Fig. 2 maps are not named. No set of thresholds makes the Fig. 2 maps give any pair of Fig. 4 rows.","minor","finding-experiment-ids")
f("paper_inconsistency","The ANOVA of Fig. 5b is printed as an interaction with F(1, 95) = 8.32. The source data give F = 8.32 for the main effect of brain against saline, with 1 and 80 degrees of freedom; 95 is the total. The interaction is F(7, 80) = 0.18, p = 0.99. The Results also describe the groups as inside and outside the brain, where the data and legend have mice and saline.",out="finding-anova-df")
f("paper_inconsistency","The p < 0.001 of Fig. 5c is not reached with experiments, or with experiments and directions, as the values (Student p = 0.032 and 0.0034). It is reached with the eight means per direction that the workbook gives for this panel (p = 3.5e-05), which are not the n = 9 and 3 of the legend.",out="finding-fig5c-n")
f("paper_inconsistency","Supplementary Fig. 1d is said to show the minimum and maximum over 12 sensors, but its axis ends at 0.03 and two sensors have an SD of 0.0407 and 0.0497 at pH 4.01, above the 0.027 the paper compares with. The printed central values are medians, which the text does not say.",out="finding-sd-outliers")
f("paper_inconsistency","The voltages of Supplementary Fig. 1c give 43 to 45 mV/pH at the center of the sensor, while Supplementary Fig. 1a and the text give 51.6 mV/pH. The two panels are from different recordings, with outputs near 1.4 and 2.3 V at pH 4.01, and the paper does not say how representative either is.",out="finding-sensitivity")
f("methods_unavailable","The counts of significant pixels in Fig. 5b (mean 24 in saline, 44 in mice, of 4096) are far below the 152 to 205 per direction that a one-sample t-test at p < 0.05 would pass by chance over independent trials. Question for the authors: which reference and which trial values were used, was there a correction for multiple comparisons or a minimum size, and which pixels were counted?",out="finding-counts-below-chance")
f("methods_unavailable","The 95% confidence interval from saline that sets the thresholds of Figs. 3 and 4 is not defined. Question for the authors: is it the range of the central 95% of pixels, the mean plus and minus 1.96 SD, or the interval of the mean; are the three saline experiments averaged or pooled; how were the shifts of Fig. 3a and the distinct patterns of Fig. 2c judged; and is the mouse of Fig. 3a that of Fig. 2c?")
f("methods_unavailable","The two-component exponential fit of Supplementary Fig. 4b is not specified, and the printed constants were not recovered under eight combinations. Question for the authors: what were the equation and the signs of its components, the fitted interval, the trace and the frame rate?",out="claim:suppfig4b-time-constants")
f("methods_unavailable","The rule for a defective pixel is not given, nor whether such pixels were left out of Supplementary Fig. 1c and 1d. Question for the authors: what was the rule, and which panels and analyses leave them out?",out="claim:suppfig1c-ph-levels-distinct")
f("methods_unavailable","The paper does not say how the tract in Supplementary Fig. 3 was placed in the primary visual cortex. Question for the authors: which atlas plate or landmark was used?",out="claim:suppfig3-histology-v1")
rec=dict(schema_version=3,id="horiuchi-2020-01",datasets=[dict(archive="figshare",id="11378433",version="1",doi="10.6084/m9.figshare.11378433.v1",relation="primary")],
 paper="doi:10.1038/s41467-020-14571-y",date="2026-12-26",entry="horiuchi-2020",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/51898420722")),
 outcomes=O,findings=F)
s=yaml.safe_dump(rec,sort_keys=False,width=100,allow_unicode=True).replace("date: '2026-12-26'","date: 2026-12-26")
open("attempts/horiuchi-2020-01.yaml","w").write(s)
order=[c["id"] for c in yaml.safe_load(open("claims/horiuchi-2020.yaml"))["claims"]]; assert order==[x["claim"] for x in O]
E
python $TMPDIR/w/build.py && python $TMPDIR/w/rec.py && python tools/entry.py all entries/horiuchi-2020 2>&1 | tail -30 && python $TMPDIR/w/show.py > $TMPDIR/w/out.txt; grep -n -A3 -E "panels named|labels with|^printed|counts with interval|variant \(b\)" $TMPDIR/w/out.txt
grep -nE "—|\brather\b" entries/horiuchi-2020/* attempts/horiuchi-2020-01.yaml | grep -v lock | cut -c1-150; git status --short; date -u
```

```
Installed kernelspec registry-horiuchi-2020 in executed/horiuchi-2020/.venv/share/jupyter/kernels/registry-horiuchi-2020
0 error(s)
pass  reproduce_horiuchi_2020.ipynb  (16 s)
58:panels named in the files: ['Fig. 2c', 'Fig. 2d', 'Fig.4a', 'Fig.4b', 'Fig.5b', 'Fig.5c', 'Supplementary Figure 1c', 'Supplementary Figure 1d', 'Supplementary Figure 3', 'Supplementary Figure4b']
59:labels with 'trial', 'border', 'surface', 'light' or 'p value': []
60-numeric columns per sheet: {'Fig. 2': 256, 'Fig. 4': 16, 'Fig. 5': 8, 'Supplementary Figure 1': 96, 'Supplementary Figure 4': 348}
61-
62-##### ['claim:fig1-sensor-specifications']
--
100:printed:    [0.0061, 0.0037, 0.0171]  +- [0.0013, 0.0027, 0.0117]
101-SD over the 12 sensors (n - 1): [0.00122 0.00274 0.0117 ]
102-range over sensors:  ['0.0045 to 0.0080', '0.0017 to 0.0101', '0.0112 to 0.0497']
103-sensors above 0.027 at pH 4.01: [(11, 0.0407), (12, 0.0497)] (the drawn axis ends at 0.03)
--
185:variant (b), saline pixels outside their own 95% interval, per reading: {'a': 5.03, 'b': 0.67, 'c': 92.34} %; Fig. 4b (saline against all three experiments): [5.63  3.464 3.903] %
186-
187-##### ['claim:fig3-more-large-changes-in-brain']
188-interval (a): pixels outside, saline [206 206 206 206 206 206 206 206] (sum 1648)
--
197:means and medians x 1e-4 pH; counts with interval (a)
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i 's/They decide the sign of the mean pH change for one direction\./They decide the sign of the mean pH change for two directions (0 and 315 degrees)./' rec.py && sed -i 's/the brain border and three calibration and light recordings are not deposited/the brain border, two calibration recordings and the light response are not deposited/' concl.py; cd - >/dev/null
python $TMPDIR/w/build.py && python $TMPDIR/w/rec.py && python tools/entry.py all entries/horiuchi-2020 2>&1 | tail -4 && python tools/entry.py handover entries/horiuchi-2020
rm -rf entries/horiuchi-2020/__pycache__; ls -a entries/horiuchi-2020 executed/horiuchi-2020/handover
python - <<'E'
import json,base64,os
n=json.load(open('executed/horiuchi-2020/reproduce_horiuchi_2020.ipynb'))
for c in n['cells']:
    if 'claim:suppfig3-histology-v1' in c['metadata'].get('tags',[]):
        for o in c['outputs']:
            if 'data' in o and 'image/png' in o['data']: open(os.environ['TMPDIR']+'/w/h.png','wb').write(base64.b64decode(o['data']['image/png']))
E
git status --short attempts entries claims questions; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/h.png"
}
```

```
Installed kernelspec registry-horiuchi-2020 in executed/horiuchi-2020/.venv/share/jupyter/kernels/registry-horiuchi-2020
0 error(s)
pass  reproduce_horiuchi_2020.ipynb  (16 s)
wrote executed/horiuchi-2020/handover
entries/horiuchi-2020:
.
..
README.md
entry.yaml
protonmaps.py
reproduce_horiuchi_2020.ipynb
requirements.in
requirements.lock.txt

executed/horiuchi-2020/handover:
.
..
horiuchi-2020.yaml
protonmaps.py
reproduce_horiuchi_2020.ipynb
[... 3 more lines not kept]
```

Result: no output.

**Agent**

The attempt is recorded: 9 claims reproduced, 4 partially reproduced, 1 not reproduced and 4 blocked. The entry passes its checks with 0 errors, runs cleanly, and the handover package is built. I have not verified my own work, committed or pushed anything.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| fig1-sensor-specifications | partially reproduced | 128 x 32 pixels hold; traces run at 43.5 frames/s, not 50; pixel pitch not in the files |
| suppfig1a-ph-sensitivity | not reproduced | 43.9 mV/pH against 51.6, on a different calibration (the paper's is not deposited) |
| suppfig1b-defective-pixels | blocked, data missing | no maps of the 12 sensors, and no threshold given |
| suppfig1c-ph-levels-distinct | partially reproduced* | all p < 0.001, but the voltage ranges overlap |
| suppfig1d-inter-pixel-variation | reproduced | medians equal the printed values |
| suppfig2-insertion-depth | blocked, data missing | no light response |
| suppfig3-histology-v1 | reproduced* | tract visible; placing it in V1 is an assumption |
| fig2c-direction-specific-patterns | reproduced* | mouse above saline in 8 of 8 directions |
| fig2d-no-change-in-saline | reproduced* | 0.47 to 0.66% of pixels significant, limit 5% |
| fig3-more-large-changes-in-brain | reproduced* | 8 of 8 directions |
| fig3a-direction-of-shift | partially reproduced* | 4 of 6 directions; 135 and 270 degrees are reversed |
| fig3b-no-shift-in-saline | reproduced* | all medians inside the interval, a lenient limit |
| fig4-more-pixels-beyond-threshold | reproduced* | 8 of 8 directions |
| fig5a-significant-pixels-differ-by-direction | blocked, data missing | no trials or significance map |
| fig5b-anova-brain-vs-saline | reproduced | F = 8.32, p = 0.0050 |
| fig5c-pooled-brain-vs-saline | partially reproduced | p = 0.0034 or 0.032, not < 0.001 |
| suppfig4a-three-response-types | blocked, data missing | no pixel time courses |
| suppfig4b-time-constants | partially reproduced* | fast constants are below 1 s, but none match the printed values |

\* Rests on a stated assumption.

## 2. Findings, assumptions and questions

**Dataset**
- **Processed values only:** trials, significance maps, the brain border and several calibration recordings are missing.
- **No time axis:** the Supplementary Fig. 4b traces only have frame numbers, and the stimulus edges imply 43.5 frames/s.
- **Title:** it says "awake brain", but the mice were under urethane.
- **Labelling:** aberrant pixels are not flagged, and experiment numbers are not tied between sheets.

**Paper**
- **Fig. 5b:** the F value is the main effect of brain against saline with 1 and 80 degrees of freedom, not an interaction with 1 and 95.
- **Fig. 5c:** p < 0.001 appears only when the eight directions are treated as the replicates.
- **Supplementary Fig. 1d:** the axis cuts off two sensors that exceed the 0.027 comparison value.
- **Supplementary Fig. 1a and 1c:** the two panels imply different sensitivities.
- **Significant-pixel counts:** they are far below what the described test would pass by chance.

**Main assumptions**
- "Defective" means pixels that read low.
- The mouse in Fig. 3a is the one in Fig. 2c.
- The shift is judged by the median, or by counts with the central 95% interval.
- Both exponential components go in the direction of the response.

**Questions for the paper's authors**
- How was the 95% interval defined, and how were shifts and distinct patterns judged?
- What was the pixel test's reference, and was it corrected?
- What were the exact fit equation and fitted interval?
- What was the rule for a defective pixel?
- How was V1 identified on the section?

I asked a reader no questions.

## 3. Protocol points

1. **Source data instead of recordings.** The protocol does not say whether the paper's own intermediate values count as a test. I used them where the claim's test starts from them, and recorded that as a deviation.
2. **Another recording of the same quantity.** It is unclear whether the 51.6 mV/pH claim should be blocked or tested on the other calibration. I tested it and stated the limit; a verifier may prefer blocked.
3. **A reading found only in the data.** The workbook's Fig. 5c rows show how p < 0.001 probably arose, but the criterion does not list that reading. I kept the criterion's outcome and reported it as a finding.
4. **`measured` with an untestable value.** It needs one number per expected value. I left it out for the sensor specifications.
5. **Criteria that do not discriminate.** The limits for fig2d and fig3b are also met by the mouse data. I applied them as written and said so.
6. **Partial outcomes "under every combination".** The time-constant criterion depends on what "rising" means. I ran both meanings and adopted one as an assumption.
7. **Claims judged by eye.** There is no guidance on evidence, so I show the image and measured positions.
8. **`methods_unavailable` with several claims.** The protocol asks for a finding per open question. I grouped related questions into five findings.
9. **An error in the claims file's reasoning.** It says the ± at pH 4.01 cannot be an SD over sensors, but the data show it is. This does not affect the outcome, so I did not raise it as a question.

## 4. Runtime and failures

The notebook takes about 16 s, and the work ran from 04:56 to 05:08 UTC. No analysis failed. One early shell command hit a sandbox error and worked when repeated. An exploratory fit took 36 s, so I replaced it with a faster exact version in the entry.

The new files are `entries/horiuchi-2020/` and `attempts/horiuchi-2020-01.yaml`. Untracked dotfiles such as `.bashrc` and `.mcp.json` in the checkout look like sandbox placeholders and should not be committed. An untracked `scripts` also shows in git status; I did not create or inspect it.

## End of run

30 turns, 12 minutes, $3.42 at API prices, result: success.
