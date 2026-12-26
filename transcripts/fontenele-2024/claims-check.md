# fontenele-2024 · claims-check · run 51913691107

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt claims/fontenele-2024.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/fontenele-2024.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/fontenele-2024.yaml"
}
```

```
1	# Claims for Fontenele, Sooter, Norman, Gautam & Shew (2024), Science Advances, eadj9303, on
2	# Figshare 25451788.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. paper/10.1126-sciadv.adj9303.txt, the version of record from PubMed Central
7	# (PMC11051676), with main text, legends and Materials and Methods. That file names the supplement
8	# but does not hold it. The supplement (sciadv.adj9303_sm.pdf, 22 pages, md5
9	# a9918d40131da1dea2396a4248d808bb, Supplementary Text, Figs. S1 to S7, Table S1) and Figures 1 to 4
10	# were fetched in this run from the PubMed Central open access bucket
11	# (https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/) and read. They are not under paper/, so
12	# every quote below is from the main text, and what comes only from the supplement is marked so.
13	#
14	# Code. The paper links two deposits. (1) Figshare 24530434 version 1, one file, mhpSim.m (md5
15	# d06a51eb06b7ef7c26e953974cac5d10), read. It simulates the Hawkes process and returns spike times
16	# and unit numbers; it holds no avalanche analysis. Its local-connectivity option calls getLocCon,
17	# which is not in the deposit. (2) The analysis code, which the paper says is on Figshare 25451788
18	# with the spike data. It was NOT read, because a reader may not open the dataset's files. The
19	# author should read it first. Where it settles a detail named as open below, it is the paper's
20	# code and decides the reading (docs/protocol.md, Reader, steps 2 and 3).
[... 720 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +48001 paper/*.txt | head -c 19000; ls docs/agents; grep -ln "^checks:" claims/*.yaml | head -3; mkdir -p $TMPDIR/s; cd $TMPDIR/s; curl -sSI -m 60 https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/sciadv.adj9303_sm.pdf | head; curl -sS -m 60 "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC11051676.1/" | head -c 3000
```

Result: the fetched text is not kept.

**Agent**

The supplement is public and the md5 matches the one recorded. I will fetch it, the figures and the model code.

**Agent calls Bash**

```bash
cat docs/agents/claims-check.md; cd $TMPDIR/s; b=https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1; for f in sciadv.adj9303_sm.pdf sciadv.adj9303-f1.jpg sciadv.adj9303-f2.jpg sciadv.adj9303-f3.jpg sciadv.adj9303-f4.jpg; do curl -sS -m 120 -O $b/$f; done; md5sum *; which pdftotext pdftoppm; pdftotext -layout sciadv.adj9303_sm.pdf sm.txt && cat sm.txt; curl -sS -m 60 https://api.figshare.com/v2/articles/24530434/versions/1 | head -c 2500; pwd
```

**Agent calls Bash**

```bash
cd  for f in aimon-2019 aksenov-2026; do sed -n '/^checks:/,$p' claims/$f.yaml | head -30; done; git status --short
```

Result: the fetched text is not kept.

```
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header. It said S1 Data was not supplied; the xlsx is under paper/ and was read, so the header now says so and the claims point to its sheets.
  - s2-psf-resolution. The where field now points to the S1 Data file under paper/. The criterion now says that the expected bounds are judged as a range widened by 10% of each bound (protocol, expected), since the per-bound tolerances alone would fail the paper's own S1 Data (20x axial 6.7 to 31.1 um against 6 and 35 um). The S1 Data ranges are given.
  - fig2c-stimulus-regions. Added a pointer to the per-fly values in S1 Data (sheet Figure S7). They fit the criterion (light OL median 0.090, the largest; odor LH, MB, AL and SNP 0.13 to 0.19, all above OL 0.004).
  - s9-calcium-voltage-similar and s23-arclight-components-similar. The ArcLight sign flip is now applied once, as the preprocessing does (Methods, Analysis, paragraph 2), so preprocessed data are not flipped twice.
  - s23-arclight-components-similar. "In the median fly" was unclear; it now reads as a median over flies above zero, as S23 Fig plots medians. Added a pointer to S1 Data (sheet Figure S23).
  - th-walk-locked. Part (3) used R2 > 0.1 and said the 0.1 was the S14 Fig B threshold, but S14 Fig B thresholds the correlation coefficient (the square root of R2, S14 Fig C legend). It now uses the correlation coefficient.
  - s22-component-counts. The statement said "fewer per brain region"; the paper says "typically smaller" and S1 Data shows ArcLight above GCaMP6 in MB (median 19 against 16), so "typically" was added. The criterion now gives the S22 Fig totals for the five GCaMP6 flies with stimuli (mean 131) and the six ArcLight flies (mean 52.5).
  - s14-stimulus-components and s14c-pn-components. Added pointers to S1 Data (sheets FigureS14B and Figure S14C); the S14B medians (MB, LH, AL the top three for odor, OL for light) fit the criterion.
  - s28-fast-activity. 
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; for m in fitz pypdf PyPDF2 pdfplumber pdfminer PIL; do python -c "import $m" 2>/dev/null && echo $m; done; which pip uv mutool gs convert; curl -sSL -m 60 -o mhpSim.m https://ndownloader.figshare.com/files/43089007; md5sum mhpSim.m; cat mhpSim.m; pip install --target $TMPDIR/pylib pymupdf 2>&1 | tail -2
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/sciadv.adj9303-f2.jpg"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/s; PYTHONPATH=$TMPDIR/pylib python - <<'E'
import fitz
d=fitz.open('sciadv.adj9303_sm.pdf')
print(len(d))
for i,p in enumerate(d):
    print('=== PAGE',i+1); print(p.get_text())
    if i<18: p.get_pixmap(dpi=110).save(f'p{i+1}.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/sciadv.adj9303-f1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/sciadv.adj9303-f3.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/sciadv.adj9303-f4.jpg"
}
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ab23dd81-398d-4454-b990-d054f7eaa78d/tool-results/bs5740sc8.txt

Preview (first 2KB):
/tmp/claude-1001/pylib/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
22
=== PAGE 1
Supplementary Materials for
Low-dimensional criticality embedded in high-dimensional awake 
brain dynamics
Antonio J. Fontenele et al.
Corresponding author: Woodrow L. Shew, [removed: an e-mail address]
Sci. Adv. 17, eadj9303 (2024)
DOI: 10.1126/sciadv.adj9303
This PDF file includes:
Supplementary Text
Figs. S1 to S7
Table S1
References
[... 24 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
sed -n '20,420p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ab23dd81-398d-4454-b990-d054f7eaa78d/tool-results/bs5740sc8.txt
```

```
Long term (~30 min) stability of critical subspace 
In the main text, we described a cross-validation analysis to assess whether the critical subspace is 
stable over the duration of our recordings.  The results of this analysis are shown in Fig S1. 
Temporal coarse-graining reveals power-laws 
In the main text, we presented power-law distributed avalanches after sufficient temporal coarse-
graining and claimed that avalanche distributions without coarse-graining were not power laws.  
In Fig S5 we directly support this claim, quantitatively showing that when ΔT is too small, the 
avalanche distributions are better fit by an exponential distribution than a power-law.   We 
compared the quality of the maximum likelihood exponential fit (𝑃𝑃𝑝𝑝𝑒𝑒𝑝𝑝(S) ∝ e−S/a, fitting 
parameter a) to that of the maximum likelihood power-law fit (
(S) ∝ S−τ, fitting parameter 
τ) using the Akaike information criterion (AIC) (49).   
𝐴𝐴𝐴𝐴𝐴𝐴≔2𝑘𝑘−𝑙𝑙̂ + 2𝑘𝑘2 + 2𝑘𝑘
𝑁𝑁−𝑘𝑘−1
where k = 1 is the number of fitting parameters, N is the number of samples, and 𝑙𝑙̂ is the log-
likelihood at its maximum. Unlike in the power-law fitting algorithm used in the main text, here 
we included all observed avalanches in the fit, without imposing an upper or lower cutoff. Smaller 
AIC means a better fit, so Δ ≔𝐴𝐴𝐴𝐴𝐶𝐶𝑝𝑝𝑝𝑝−𝐴𝐴𝐴𝐴𝐶𝐶𝑒𝑒𝑒𝑒𝑒𝑒 is greater than zero when the exponential fit is 
better than the power-law fit, and less than zero when the reverse is true.  As shown in Fig S5, the 
exponential was a better fit for all experiments except 1 when ΔT=〈𝐼𝐼𝐼𝐼𝐼𝐼〉 and the power-law was a 
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '420,640p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ab23dd81-398d-4454-b990-d054f7eaa78d/tool-results/bs5740sc8.txt
```

```
Univ. Press, 1999).  
61. J. M. Beggs, D. Plenz, Neuronal avalanches in neocortical circuits. J. Neurosci. 23, 11167–
77 (2003).  
62. F. Y. K. Kossio, S. Goedeke, B. Van Den Akker, B. Ibarz, R. M. Memmesheimer, Growing 
critical: Self-organized criticality in a developing neural system. Phys. Rev. Lett. 121, 58301 
(2018).  
63. D. Notarmuzi, C. Castellano, A. Flammini, D. Mazzilli, F. Radicchi, Percolation theory of 
self-exciting temporal processes. Phys. Rev. E. 103, L020302 (2021).  
64. J. Marro, R. Dickman, Nonequilibrium Phase Transitions in Lattice Models (Cambridge 
Univ. Press, 2005).  
65. A. Levina, V. Priesemann, Subsampling scaling. Nat. Commun. 8, 1–9 (2017).  
66. A. Levina, V. Priesemann, J. Zierenberg, Tackling the subsampling problem to infer 
collective properties from limited data. Nat. Rev. Phys. 4, 770–784 (2022).  

=== PAGE 19
67. T. T. A. Carvalho, A. J. Fontenele, M. Girardi-Schappo, T. Feliciano, L. A. A. Aguiar, T. P. 
L. Silva, N. A. P. de Vasconcelos, P. V. Carelli, M. Copelli, Subsampled directed-percolation 
models explain scaling relations experimentally observed in the brain. Front. Neural Circuits. 
14, 1–13 (2021).  
68. W. L. Shew, W. P. Clawson, J. Pobst, Y. Karimipanah, N. C. Wright, R. Wessel, Adaptation 
[... 75 more lines not kept]
```

**Agent**

Now the supplementary figure pages.

**Agent calls Bash**

```bash
cd $TMPDIR/s; PYTHONPATH=$TMPDIR/pylib python -W ignore - <<'E'
import fitz
d=fitz.open('sciadv.adj9303_sm.pdf')
for i in (3,4,5,6,7,8,9,10): d[i].get_pixmap(dpi=140).save(f'p{i+1}.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p5.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p7.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p9.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p10.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p11.png"
}
```

Result: no output.

**Agent**

The supplement and model code match the recorded md5s. A few criteria may fail on the paper's own figures, so I am measuring those panels.

**Agent calls Bash**

```bash
cd $TMPDIR/s; pip install --target $TMPDIR/pylib pillow 2>&1 | tail -1; PYTHONPATH=$TMPDIR/pylib python -W ignore - <<'E'
import fitz
from PIL import Image
d=fitz.open('sciadv.adj9303_sm.pdf')
def crop(pg,box,out,dpi=500):
    r=fitz.Rect(*[b*72/140 for b in box]); d[pg-1].get_pixmap(dpi=dpi,clip=r).save(out)
crop(4,(80,470,400,730),'c1.png',500)
crop(5,(75,400,1000,780),'c2.png',220)
crop(8,(95,225,440,460),'c5.png',500)
crop(8,(445,225,785,460),'c5r.png',500)
im=Image.open('sciadv.adj9303-f2.jpg'); print(im.size)
im.crop((545,390,795,585)).resize((1250,975),3).save('f2j.png')
im=Image.open('sciadv.adj9303-f1.jpg'); print(im.size); im.crop((510,590,745,795)).resize((1175,1025),3).save('f1jk.png'); 
im=Image.open('sciadv.adj9303-f4.jpg'); im.crop((550,195,795,395)).resize((1225,1000),3).save('f4f.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/c1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/c2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/c5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/c5r.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/f2j.png"
}
```

```
Successfully installed pillow-13.0.0
(794, 585)
(745, 797)
Shell cwd was reset to
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/f1jk.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/f4f.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/s; PYTHONPATH=$TMPDIR/pylib python -W ignore - <<'E'
import numpy as np
from math import erfc
from PIL import Image
f=-np.array([122,64,95,69,128,73,58,60,242,235,233,229,230,166,164,178,187,188.])
P=dict(size_range=[145,128,132,104,161,147,132,140,165,150,158,114,203,180,158,124,158,206],
dur_range=[464,458,422,423,437,471,458,483,486,475,489,452,482,477,493,455,497,499],
tau=[199,196,157,185,147,183,184,175,194,187,200,184,153,157,154,192,211,151],
taut=[428,481,447,467,436,462,460,447,470,462,486,462,442,443,437,468,499,428])
rng=np.random.default_rng(0)
for k,v in P.items():
    v=-np.array(v,float); r=np.corrcoef(f,v)[0,1]
    p=np.mean([abs(np.corrcoef(f,rng.permutation(v))[0,1])>=abs(r)-1e-12 for _ in range(20000)])
    print(k,round(r,2),'t=',round(r*np.sqrt(16/(1-r*r)),2),'perm p',p)
m=np.array([(562,650),(600,653),(616,668),(616,676),(628,687),(645,701),(651,706),(647,706),(653,690),(670,700),(657,706),(649,711),(665,673),(655,697),(654,710),(622,735),(695,697),(684,772)],float)
v=1+(827-m)/278.4
d=abs(v[:,0]-v[:,1])/v[:,0]; print('2J >10ms mean rel diff',d.mean(), d.round(2))
im=Image.open('sciadv.adj9303-f1.jpg'); im.crop((520,395,745,600)).resize((1350,1230),3).save('f1j.png')
im=Image.open('sciadv.adj9303-f2.jpg'); im.crop((520,195,794,390)).resize((1370,975),3).save('f2g.png')
E
cd  grep -n "where\|with_inputs" tools/claims_check.py | head; grep -rn "with_inputs" -A3 claims/a*.yaml | head -12
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/f1j.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/f2g.png"
}
```

```
size_range 0.47 t= 2.13 perm p 0.05075
dur_range 0.49 t= 2.23 perm p 0.0413
tau 0.04 t= 0.16 perm p 0.8765
taut 0.11 t= 0.46 perm p 0.6494
2J >10ms mean rel diff 0.11496536769171756 [0.16 0.1  0.11 0.12 0.12 0.12 0.12 0.13 0.08 0.07 0.11 0.14 0.02 0.09
 0.12 0.23 0.   0.21]
claims/adams-2017.yaml:314:  data: with_inputs
claims/adams-2017.yaml-315-  depends_on:
claims/adams-2017.yaml-316-  - table3-analysis-subset
claims/adams-2017.yaml-317-  - group-b-subset
--
claims/adams-2017.yaml:350:  data: with_inputs
claims/adams-2017.yaml-351-  depends_on:
claims/adams-2017.yaml-352-  - table8-fig8-group-b
claims/adams-2017.yaml-353-  expected:
--
claims/adams-2017.yaml:370:  data: with_inputs
claims/adams-2017.yaml-371-  depends_on:
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
p='claims/fontenele-2024.yaml'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r('''#     one-dimensional when removing PC1 alone takes it below 1.5 (Figure 3I), which fixes this.
''','''#     one-dimensional when removing PC1 alone takes it below 1.5 (Figure 3I), which fixes this.
#     Open, with readings, as the range need not fall steadily. dc is the smallest number of removed
#     PCs (a) at which the range is first below 1.5, the wording taken literally, or (b) from which it
#     stays below 1.5 for every larger number removed. In Figure 1J the example drops below 1.5
#     after two or three PCs and then returns to about 1.5 near a cutoff of 4 or 5, while the Fig. S3
#     legend gives dc = 5 for that recording, which fits (b) better. Claims that use dc take the reading
#     that gives 5 for the 208-unit recording, or (a) if neither or both do, and show the other.
''')
r('''    power-law avalanche statistics and the scaling law of the original.''','''    power-law avalanche statistics and the scaling law of the original.''')
r('''  criterion: Per recording, [A], [C], [D] and [E] on the full population sum at 50 ms and 8%.
    Compared are the fitted 1/(sigma nu z) and (tau_t - 1)/(tau - 1), the two lines of Figure 1G.
    The paper gives no number for agreement; the registry's default of 10% of the fitted value is
    used. Reproduced when the mean over recordings of the second is within 10% of the mean of the
    first, under either reading of [E]. The example recording (208 units) is reported if found.
''','''  criterion: Per recording, [A], [C], [D] and [E] on the full population sum at 50 ms and 8%.
    Compared are the measured and predicted tau and tau_t, the comparison the Methods define
    (Crackling noise scaling law), averaged over recordings. The paper gives no number for agreement;
    15% of the measured value is used, for the reason given in fig2gj-scaling-law-above-10-ms.
    Reproduced when both exponents agree within 15% under either reading of [E], partially reproduced
    when one does. The fitted 1/(sigma nu z) and (tau_t - 1)/(tau - 1), the two lines of Figure 1G, are
    reported for each recording, and for the example recording (208 units) if found. They do not
    decide, since the ratio magnifies small errors when tau is near 1.
''')
r('''than half of the recordings, the weakest reading, and the count above 3 is reported; Figure 4F
    also plots several recordings above 3. Reproduced when the largest dc is within tolerance and
    fewer than half exceed 3.''','''than half of the recordings, the weakest reading, and the count above 3 is reported; the bars of
    Figure 1K above 3 add to 7 of 19, as read from the figure. Reproduced when, under either reading
    of [F], the largest dc is within tolerance and fewer than half exceed 3.''')
r('''no number and is read as at least 17 of 19 (90%), the reader's cut-off. Reproduced when one
    combination reaches it, partially reproduced when one has more than half of the recordings
    above 0.9. In Fig. S1D several 50 ms points lie visibly below 0.9, so the
    sentence and the figure do not fully agree; the count is reported for every combination.
''','''no number and is read as at least 17 of 19 (89%), the reader's cut-off. Reproduced when one
    combination reaches it, partially reproduced when one has more than half of the recordings
    above 0.9. The sentence and the figure do not fully agree. Read from Fig. S1D, about 14 of 19
    recordings are above 0.9 at 500 ms and 12 or 13 at 50 ms. The count is reported for every
    combination, and the notes say when it matches the figure and not the sentence.
''')
r('''    only measure of association the paper uses, relates the fraction to each of the four. The test at
    p < 0.05, two-sided and uncorrected, is a convention and not the paper's, so the outcome rests on
    an assumption. Reproduced when none of the four is significant, not reproduced when any is. All
    four correlations are given.''','''    only measure of association the paper uses, relates the fraction to each of the four. The test is
    two-sided at p < 0.05, Bonferroni-corrected for the four (p < 0.0125 each). It is a convention and
    not the paper's, so the outcome rests on an assumption. Reproduced when none of the four is
    significant, not reproduced when any is. All four correlations and uncorrected p-values are
    given. Values read from Fig. S2D to S2G give r of about 0.47 (size range), 0.49 (duration range),
    0.04 (tau) and 0.11 (tau_t), the first two with uncorrected p near 0.05, so an uncorrected test
    would turn on the paper's own values, and a weak relation with the ranges is to be reported.''')
r('''default of 10% of the measured value is used. Compared is the mean, over dT, of the absolute
    difference of the two mean curves relative to the measured one. Reproduced when for both tau
    and tau_t it is at most 10% for dT above 10 ms and above 10% for dT below 10 ms.''','''default of 10% was considered, but the paper's own tau_t curves in Figure 2J, which it calls in good
    agreement, differ by about 12% on average above 10 ms (read from the figure) and by far more
    below. The cut-off is therefore 15% of the measured value, the reader's. Compared is the mean,
    over dT, of the absolute difference of the two mean curves relative to the measured one.
    Reproduced when for both tau and tau_t it is at most 15% for dT above 10 ms and above 15% for dT
    below 10 ms.''')
r('''The paper gives no number for agreement, so the registry's
    default''','''The paper gives no number for agreement. The registry's
    default''')
r('''A recording
    counts when both size and duration favour the exponential, the white area of Fig. S5; the counts
    for each are reported. 18 is all 19 "except 1".''','''What
    makes a recording count is open, as the text says only "a better fit for all experiments except 1";
    readings are that the exponential is favoured for (c) both size and duration, the white area of
    Fig. S5, (d) size, or (e) duration. In Fig. S5 more than one circle lies at or below zero for size,
    so (c) may not give the paper's own count. Reproduced when one reading is within tolerance; every
    count is reported. 18 is all 19 "except 1".''')
r('durations in all recordings (17 or more of 19, 10%) at one','durations in all recordings (18 or more of 19, within 10%) at one')
r('''- id: fig3i-model-one-dimensional
''','''- id: fig3gh-experiments-match-near-critical-model
  statement: The power-law ranges of the recordings, as a function of the time bin in mean interspike
    intervals, agree best with the near-critical model (0.99), and not with the subcritical one (0.9).
  source: Figure 3G and 3H and legend; Results, Theory of critical dynamics confirms experimental
    results, paragraph 3
  quote: Individual experiments (gray) and mean across experiments (black) agree best with a model with
    Λ = 0.99
  data: with_inputs
  criterion: Size and duration ranges [D] for dT of 0.5 to 100 <ISI>, for the recordings (as
    fig3gh-experiments-in-isi-units) and for the model [I] at L of 0.99 and 0.9 with 200 units (as
    fig3dg-model-power-law-near-criticality), simulated with Figshare 24530434. The paper gives no
    measure of agreement; the one used is the absolute difference between the mean over recordings
    and the model, averaged over dT, which is the reader's, so the outcome rests on an assumption.
    Reproduced when it is smaller for 0.99 than for 0.9 for both ranges, partially reproduced for one.
    The number of single recordings closer to 0.99 is reported.
- id: fig3i-model-one-dimensional
''')
r('''  criterion: From Table S1, the bin and the verdict of each of the 23 rows. Reproduced when 10 cases are
    positive and each has a bin above 10 ms. The rows shaded as poor evidence and the text's count of
    negative cases (13) are compared, since the shading as read here does not plainly give 13. The
    table was not made from the recordings, and checking it against the cited studies is outside this
    claim.
''','''  criterion: From Table S1, the bin and the verdict of each of the 23 rows. Which rows are the 10
    positive cases is open. Readings are (a) the rows not from references 30 to 35, which the
    Introduction names as the source of the 13 negative cases, and (b) the rows not shaded as poor
    evidence (Table S1 legend). As read here, (a) gives 10 rows, among them Fontenele et al. 2019 with a
    bin of 3 ms and Hahn et al. 2017 (14 to 31 ms), which is shaded, and (b) gives 12 rows, all with bins of
    16 ms or more, with 10 shaded yellow and Fontenele et al. 2019 in another colour that the legend does
    not explain. Reproduced when one reading gives 10 cases that all have bins above 10 ms, partially
    reproduced when one gives 10 cases or has every bin above 10 ms, but not both. The table was not
    made from the recordings, and checking it against the cited studies is outside this claim.
''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Sources checked. The supplement and Figures 1 to 4 were fetched again from the PubMed Central open access bucket (the supplement's md5 matches the header) and read, and mhpSim.m was read (md5 matches). The analysis code on Figshare 25451788 was not opened, as it sits with the dataset. Values said to be read from a figure were measured by eye on enlarged images and are approximate.
  - Header, [F]. Added two readings of dc (first drop below 1.5 decades, or the number from which the range stays below). In Figure 1J the example's range drops below 1.5 and then returns to about 1.5, and the Fig. S3 legend gives dc = 5 for that recording, which the first-drop rule alone does not appear to give. The 208-unit recording now decides which reading the dependent claims use.
  - fig1k-critical-dimension, criterion. Judged under either reading of [F]. The count above 3 in Figure 1K (7 of 19) is given in place of the pointer to Figure 4F.
  - fig2gj-scaling-law-above-10-ms, criterion. The 10% cut-off for agreement was the registry's default, not the paper's, and the tau_t curves of Figure 2J that the paper calls in good agreement differ by about 12% above 10 ms. Now 15%, which still separates them from the curves below 10 ms.
  - fig1g-crackling-noise, criterion. It compared 1/(sigma nu z) with (tau_t - 1)/(tau - 1) over recordings at 10%. The Methods compare measured with predicted exponents, and the ratio is unstable for tau near 1 (the mean curves of Figure 2G and 2J at 50 ms give a ratio near 2 against a slope near 1.3). It now compares exponents at 15%, and the two slopes are reported.
  - figs2-unrelated-to-running, criterion. Any one of four uncorrected tests at p < 0.05 would have refuted the claim, and the paper's own values in Fig. S2 give p near 0.05 for the size and duration ranges. The four tests are now Bonferroni-corrected, and the approximate correlations from the figure are given.
  - figs5-exponential-without-coarse-graining, criterion. Counting only recordings where both size and duration favour the exponential was one reading of "all experiments except 1", and Fig. S5 shows more than one circle at or below zero for size. Size alone and duration alone added as readings.
  - figs5-lognormal, criterion. 10% of 19 is 1.9, so "all recordings" within 10% is 18 or more, not 17.
  - figs1-subspace-stable, criterion. 17 of 19 is 89%, not 90%. The mismatch with Fig. S1D holds at 500 ms too (about 14 of 19 above 0.9), not only at 50 ms, and the counts are now given.
  - tables1-previous-studies, criterion. The positive cases can be read two ways and neither gives 10 cases with bins above 10 ms. Both readings and their counts are stated, and a rule for partial reproduction added.
  - fig3gh-experiments-match-near-critical-model. New claim. The agreement of the recordings' power-law ranges with the model at 0.99 (Figure 3G and 3H legend) is a main finding of the model section and had no claim.
  - Open. The paper's sentence on figs1-subspace-stable ("nearly every recording") is stronger than its Fig. S1D. The cut-off keeps to the sentence, so an attempt that matches the figure would be partially reproduced.
  - Open. Several cut-offs are the reader's because the paper gives none (majority of recordings, 15% agreement, 20% and 10% of units in fig2b, skewness 0.5, wheel correlation 0.1, consistency and agreement measures for Figure 3G and 3H, the spread in figs6). Each is labelled in its criterion or in the header.
  - Open. The likelihood used in the power-law fit, the least number of avalanches, the dT grid, the filter type, the model's threshold and the unit of mu are not in the paper. The analysis code on Figshare 25451788 may settle those on the recordings, and the author should read it first.
'''
open(p,'w',encoding='utf-8').write(s)
E
python $TMPDIR/edit.py && python tools/claims_check.py claims/fontenele-2024.yaml paper/10.1126-sciadv.adj9303.txt; git diff --stat; grep -nE "—|\brather\b" claims/fontenele-2024.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/fontenele-2024.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes'] if not isinstance(c,str)])"; git diff | grep '^[-+]' | sed -n '1,60p'
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/fontenele-2024.yaml` is fit for an attempt: I corrected ten criteria, added one missing claim, and set `ready: true`.

**Checker:** `claims/fontenele-2024.yaml: 44 claims, 42 quotes, 0 statistical values, 0 problems`

The supplement is not under `paper/`, so I fetched it and Figures 1 to 4 from PubMed Central. The supplement and the model code (`mhpSim.m`) both match the md5s in the header. I did not open the dataset or its analysis code. Values below marked "read from the figure" were measured by eye and are approximate.

**Changes, by claim**
- **Header, critical dimension (dc):** the file had one rule, the first drop below 1.5 decades. In Figure 1J the example drops below and then returns to about 1.5, and the Fig. S3 legend gives dc = 5 for that recording. I added a second reading, the number of removed PCs from which the range stays below 1.5. The 208-unit recording decides which reading the dependent claims use.
- **`fig1k-critical-dimension`:** it is now judged under either reading of dc. It also gives the Figure 1K count above 3 dimensions (7 of 19, read from the figure).
- **`fig2gj-scaling-law-above-10-ms`:** the agreement cut-off goes from 10% to 15%. The Figure 2J curves the paper calls in good agreement differ by about 12%, read from the figure.
- **`fig1g-crackling-noise`:** it now compares measured with predicted exponents, as the Methods do, at 15%. The slope ratio it used before is unstable when tau is near 1.
- **`figs2-unrelated-to-running`:** the four tests are now Bonferroni-corrected. The values read from Fig. S2 give p near 0.05 for the two power-law ranges, so an uncorrected test could reject the claim on the paper's own data.
- **`figs5-exponential-without-coarse-graining`:** I added size alone and duration alone as readings of "all experiments except 1".
- **`figs5-lognormal`:** "all recordings" within 10% is 18 of 19, not 17.
- **`figs1-subspace-stable`:** 17 of 19 is 89%, not 90%. The counts from Fig. S1D are now stated.
- **`tables1-previous-studies`:** I added two readings of the "10 positive cases", with their counts, and a rule for partial reproduction. Neither reading gives 10 cases that all have bins above 10 ms.
- **`fig3gh-experiments-match-near-critical-model` (new):** the recordings' power-law ranges agree best with the model at 0.99. This is a main finding that had no claim.

**What remains open**
- The sentence "nearly every recording" above 0.9 is stronger than Fig. S1D, which shows about 14 of 19 at 500 ms and 12 or 13 at 50 ms. The criterion keeps to the sentence, so an attempt that matches the figure would be only partially reproduced.
- Several cut-offs are the reader's because the paper gives none. They are labelled as such in the criteria or the header.
- The paper does not give the fit likelihood, the minimum number of avalanches, the bin grid, the filter type, the model's threshold or the unit of mu. The author should read the analysis code on Figshare 25451788 first, as it may settle some of these.

## End of run

38 turns, 4 minutes, $1.95 at API prices, result: success.
