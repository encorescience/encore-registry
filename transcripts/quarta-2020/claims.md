# quarta-2020 · claims · run 50970948385

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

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
cat tools/claims_check.py; grep -rIl -i "C8P7-6X0\|quarta" . --exclude-dir=.git --exclude-dir=paper | head
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
```

```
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
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json; cat papers/datasets/quarta-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; head -c 3000 paper/*.txt; echo; echo ======; python3 - <<'E'
import re
t=open('paper/10.1101-2020.01.20.911412.txt').read()
t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
import os
os.makedirs(os.environ['TMPDIR'],exist_ok=True)
open(os.environ['TMPDIR']+'/c.txt','w').write(t); print(len(t), t.count('\n'),os.environ['TMPDIR'])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "=== page\|supp" c.txt | head -80; head -c 45000 c.txt | tail -c 42000 | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +32000 c.txt | head -c 29500
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/47ff6b34-9964-4bc9-b346-0cb9af87cc0c/tool-results/b4kn2g87d.txt

Preview (first 2KB):
2:Version: preprint, with its supplements
3:Source: PDF supplied by a person
5:Extracted: PyMuPDF, dehyphenated, NFKC; with 1 supplement PDF(s)
7:=== page 1 ===
53:This work was supported by European Union’s Horizon 2020 Research and Innovation Program Grant Agreement
68:=== page 2 ===
174:=== page 3 ===
213:=== page 4 ===
293:=== page 5 ===
344:=== page 6 ===
438:=== page 7 ===
483:=== page 8 ===
559:=== page 9 ===
611:supported at the trial-by-trial level by an increase
653:=== page 10 ===
667:supporting recent work in rodents, where recordings restricted to the posterior parietal cortex recently reported
[... 51 more lines not kept]
```

```
res. When considering all windows together, it is clear that neural
activity for successful RtGs spreads over a wide
portion of the cortical mantle.
When considering unsuccessful RtGs, we
observed a different activation pattern with
respect to successful ones (Fig. 2F,G). In particular, neural activity during errors diverged
from correct trials starting at 0.38 s and is
characterized by low values of DF/F0. In addition, even if activity
originated bilaterally in medial regions as in successful RtGs, the
neural response was shorter and did not spread to the rostro-lateral regions as in successful RtGs.
To characterize the contribution of functional areas across
the neocortex during successful RtG, we parcellated the acquired
image stacks according to the Allen Institute Mouse Brain Atlas
(Fig. 3A, left). The resulting parcellation allowed to extract the
calcium signal for each neocortical area. The increase in the levels of neural activity encompassing the neocortical mantle is
observed also on each hemisphere separately (Fig. 3B). Several
areas displayed a vigorous increase in neural activity levels with
movement execution, including the motor areas and the retrosplenial cortices of both hemispheres, whereas other areas,
such as the SSp-bfd, displayed a more modest increase in
activity (Fig. 3C,D). Overall, the activity levels across homologous areas of both hemispheres, including motor, somatosensory,
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +61500 c.txt | head -c 29500
```

```
uvar IV, Chen MZ, Richman EB, Yang SJ, Chan K, Gradinaru
V, Deverman BE, Luo L, Deisseroth K (2017) Global representations of
goal-directed behavior in distinct cell types of mouse neocortex. Neuron
94:891–907.e6.
Allegra Mascaro AL, Conti E, Lai S, Spalletti C, Alia C, Panarese A, Scaglione
A, Sacconi L, Micera S, Caleo M, Pavone FS (2019) Combined
Rehabilitation Promotes the Recovery of Structural and Functional
Features of Healthy Neuronal Networks after Stroke. Cell Reports
28:3474–3485.e6.
Bansal
AK,
Vargas-Irwin
CE,
Truccolo
W,
Donoghue
JP
(2011)
Relationships among low-frequency local field potentials, spiking activity,
and three-dimensional reach and grasp kinematics in primary motor and
[... 1371 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +3000 c.txt | head -c 29500
```

```
s. By demonstrating that distributed and localized neocortical dynamics for the execution of fine movements coexist in the mouse neocortex during RtG,
we offer an unprecedented view on the neocortical correlates of mammalian motor control.
Introduction
Deciphering how the CNS produces goal-directed movements,
such as the reach-to-grasp (RtG), is crucial for expanding our
understanding of the neural computations underlying motor
ability and animal cognition in general (Bayne et al., 2019). RtG
is known to be dependent on neocortical circuits, and intensive
research has provided detailed insight into how neural activity
from motor areas of the neocortex contributes to the control of
movements (Evarts, 1968; Georgopoulos et al., 1982; Graziano et
al., 2002; Churchland et al., 2012). In rodents, medial prefrontal
regions, such as the secondary motor cortex (also termed medial
agranular cortex, precentral cortex, or frontal orienting field),
have been shown to be critical for movement preparation (N. Li
et al., 2016; Barthas and Kwan, 2017; Chen et al., 2017).
Nevertheless, how neural systems give rise to behavior cannot be
fully comprehended from segregated analysis of its components.
Indeed, parallel to the patterns of neural activity at the local level,
information processing occurring at the corticocortical level is
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import re
s=open('c.txt').read().split('##### Supplement')[1]
L=[l.strip() for l in s.split('\n')]
rows=[]
for i,l in enumerate(L):
    m=re.match(r'(\S+) ([LR]) (\w+) vs (\S+) ([LR]) (\w+)$',l)
    if m: rows.append((m.groups(),L[i+1]))
print(len(rows)); areas=sorted({r[0][0]+r[0][1] for r in rows}|{r[0][3]+r[0][4] for r in rows}); print(len(areas),areas)
d={}
for g,p in rows:
    if g[0]==g[3] and g[1]==g[4]: d.setdefault(g[0]+' '+g[1],{})['/'.join(sorted([g[2],g[5]]))]=p
for k,v in sorted(d.items()): print(k,v)
h={}
for g,p in rows:
    if g[0]==g[3] and g[1]!=g[4] and g[2]==g[5]: h[(g[0],g[2])]=p
print(h)
odd=[l for l in L if l and not re.match(r'(\S+) ([LR]) (\w+) vs',l) and not re.match(r'[\d.e-]+$|[ivxlc]+$|===',l)]
print(odd)
E
```

```
5151
34 ['CFAL', 'CFAR', 'MOpL', 'MOpR', 'MOsL', 'MOsR', 'RFAL', 'RFAR', 'RSPaglL', 'RSPaglR', 'RSPdL', 'RSPdR', 'SSp-bfdL', 'SSp-bfdR', 'SSp-llL', 'SSp-llR', 'SSp-nL', 'SSp-nR', 'SSp-trL', 'SSp-trR', 'SSp-ulL', 'SSp-ulR', 'SSp-unL', 'SSp-unR', 'VISaL', 'VISaR', 'VISamL', 'VISamR', 'VISpL', 'VISpR', 'VISpmL', 'VISpmR', 'VISrlL', 'VISrlR']
CFA L {'move/plan': '0', 'move/rest': '0', 'plan/rest': '2.5e-07'}
CFA R {'move/plan': '0', 'move/rest': '0', 'plan/rest': '1.2e-05'}
MOp L {'move/plan': '0', 'move/rest': '0', 'plan/rest': '1.2e-06'}
MOp R {'move/plan': '0', 'move/rest': '0', 'plan/rest': '9.7e-06'}
MOs L {'move/plan': '0', 'move/rest': '0', 'plan/rest': '0'}
MOs R {'move/plan': '0', 'move/rest': '0', 'plan/rest': '0'}
RFA L {'move/plan': '0', 'move/rest': '0', 'plan/rest': '0'}
RFA R {'move/plan': '0', 'move/rest': '0', 'plan/rest': '0'}
RSPagl L {'move/plan': '5.5e-07', 'move/rest': '0', 'plan/rest': '2.6e-07'}
RSPagl R {'move/plan': '5.9e-09', 'move/rest': '0', 'plan/rest': '1.2e-07'}
RSPd L {'move/plan': '0', 'move/rest': '0', 'plan/rest': '0'}
RSPd R {'move/plan': '0', 'move/rest': '0', 'plan/rest': '0'}
SSp-bfd L {'move/plan': '0.079', 'move/rest': '0', 'plan/rest': '0.53'}
SSp-bfd R {'move/plan': '0.0029', 'move/rest': '0', 'plan/rest': '0.29'}
SSp-ll L {'move/plan': '0', 'move/rest': '0', 'plan/rest': '0'}
SSp-ll R {'move/plan': '0', 'move/rest': '0', 'plan/rest': '0'}
SSp-n L {'move/plan': '0.00012', 'move/rest': '0', 'plan/rest': '0.43'}
SSp-n R {'move/plan': '0.00022', 'move/rest': '0', 'plan/rest': '0.63'}
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "github\|zenodo\|ebrains\|code avail\|data avail\|gitlab\|osf.io\|kg\." $TMPDIR/c.txt | head; python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def f(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'c8p7-6x0' in v.lower() for v in x.values()): print(json.dumps(x,indent=1)[:5000]); return
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
grep -n -i -B2 -A12 "quarta" papers/manifest.yaml | head -40
which pdftoppm; python3 -c "import fitz; print(fitz.__doc__)"; pdftotext -v 2>&1 | head -1
```

```
{
 "id": "c8p7-6x0",
 "kg_id": "8b7de843-2a4e-47dc-a71f-3477aeb74f34",
 "name": "Neocortex-wide fluorescence imaging of neuronal activity during a reach-to-grasp task",
 "url": "https://search.kg.ebrains.eu/instances/8b7de843-2a4e-47dc-a71f-3477aeb74f34",
 "doi": "10.25493/C8P7-6X0",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/C8P7-6X0"
 ],
 "released": "2020-05-12",
 "license": "Creative Commons Attribution 4.0 International",
 "description": "The dataset includes wide-field fluorescence recordings from the dorsal neocortex of both hemispheres of Thy1-GCaMP6f mice (C57BL/6J-Tg(Thy1GCaMP6f)GP5.17Dkim/J; RRID:IMSR_JAX:025393) during a reach-to-grasp task. The GCaMP6f indicator enables visualization of fluctuations in calcium concentration, which is an indirect reporter of neuronal activity, expressed in terms of dF/F0. The behavior of the mouse is recorded via high-speed cameras, synchronized with the fluorescence signal. For selected movements, we provide data about the position of the metacarpus (.csv files), which was extracted from the corresponding .avi file.",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p63ea6-00000_Data-Descriptors_pub/HBP-DataDescriptor_GCaMP_grasping.txt",
 "asset_count": 96,
 "size_gb": 23.4571,
 "data_standards": [
  "CSV",
  "NumPy",
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/beinlich-2024.yaml; grep -n "SD\|± \|spread" claims/*.yaml | grep -i toleran | head -5
```

```
# Claims for Beinlich et al. (2024), "Oxygen imaging of hypoxic pockets in the mouse cerebral
# cortex", Science 383, 1471, doi:10.1126/science.adn1011, tested on DANDI:000891.
#
# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-09, protocol as stated in docs/protocol.md (version pilot-20), Reader steps 1 to 4. The
# reader has not seen the dataset's data; only its archive title and description ("GeNL
# bioluminescence imaging detects the existence of spontaneous transient hypoxic pockets in awake
# behaving mice") and the paper's data statement were read.
#
# Text read. The author manuscript in PubMed Central (PMC11251491), main text and figure legends
# of Figures 1 to 4; the Supplementary Materials PDF from the publisher (Materials and Methods,
# Figs. S1 to S16, Tables S1 and S2); and Data S1 (science.adn1011_data_s1.xlsx), the source data
# and the statistical output for every figure panel. The main-text PDF is not under paper/, so
# the figures of Figures 1 to 4 were not seen; their legends and Data S1 were read instead. Many
# p-values below come from Data S1, as the legends give only asterisks; each such entry names the
# Data S1 sheet, and the quote checker cannot find these values in the text.
#
# Code read. The paper's Matlab routines, Zenodo doi:10.5281/zenodo.10629901
# (github.com/Temp2Spec/OxygenDynamics_Public, tag Science_2024, commit a3f4bee). They hold
# OxygenDynamics_Master.m (detection and tracking of hypoxic pockets, "oxygen sinks"),
[... 125 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2020.01.20.911412.pdf",
 "pages": "5-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for m in pypdf pypdfium2 pdfplumber PIL pdf2image; do python3 -c "import $m;print('$m')" 2>/dev/null; done; which gs mutool convert magick qpdf node; grep -rn "pymupdf\|PyMuPDF\|fitz" --include=*.txt --include=*.toml --include=*.yml --include=*.md --include=*.py . 2>/dev/null | grep -v "^./paper/" | head -5; pip install --target $TMPDIR/pylib pymupdf 2>&1 | tail -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
PYTHONPATH=$TMPDIR/pylib python3 - <<'E'
import fitz,os
T=os.environ['TMPDIR']
d=fitz.open('paper/10.1101-2020.01.20.911412.pdf')
print(len(d))
for p in (4,5,6,7,8,9): d[p].get_pixmap(dpi=170).save(f'{T}/p{p+1}.png')
for i in range(len(d)):
    for l in d[i].get_links():
        u=l.get('uri','')
        if any(k in u for k in('git','ebrains','zenodo','osf')): print(u)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p10.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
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

**Agent calls Bash**

```bash
grep -n -i "allen.*\(atlas\|ccf\)\|atlas" claims/*.yaml | head -30; python3 - <<'E'
import math
def p(r,n=78):
    # t-dist two-sided via numeric integration
    df=n-2; t=abs(r)*math.sqrt(df/(1-r*r))
    c=math.gamma((df+1)/2)/math.sqrt(df*math.pi)/math.gamma(df/2)
    N=20000; hi=60; h=(hi-t)/N
    return 2*h*sum(c*(1+(t+(i+.5)*h)**2/df)**(-(df+1)/2) for i in range(N))
rs=[.54,.51,.49,.47,.46,.43,.43,.41,.41,.40,.39,.39]
for i,r in enumerate(rs,1):
    q=p(r); print(r,i,'raw %.2g'%q,'x44 %.2g'%(q*44),'x44*3*7/rank %.2g'%(q*924/i),'x44*7/.. %.2g'%(q*308/i))
print(44*77*1.89, 43*1.89)
E
```

```
claims/arbabi-2023.yaml:51:#   temperature, no blockers; features from the original authors (github.com/berenslab/mini-atlas).
claims/arbabi-2023.yaml:328:  where: Scala et al. 2021 data, github.com/berenslab/mini-atlas, with the paper's scores in
claims/arbabi-2023.yaml:350:    mini-atlas), with the paper's scores in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2
claims/arbabi-2023.yaml:377:  where: Scala et al. 2021 data, github.com/berenslab/mini-atlas, with the paper's scores in
claims/arbabi-2023.yaml:478:  where: Scala et al. 2021 data, github.com/berenslab/mini-atlas, with the paper's scores in
claims/arbabi-2023.yaml:908:  where: Scala et al. 2021 electrophysiology features, github.com/berenslab/mini-atlas, with the
claims/arsenault-2019.yaml:311:    hemisphere, and they overlap V3d and PITv as defined by the retinotopic atlas (Janssens et
claims/arsenault-2019.yaml:334:    (V1, V2, V3, V4, V4A, PITv, each the localizer map at p < 0.001 intersected with the atlas,
claims/arsenault-2019.yaml:361:    atlas areas V1 to PITv, leave-one-run-out cross-validation; voxel p from 10000 label
claims/arsenault-2019.yaml:579:    medial to the atlas PITv; partially reproduced when the cluster survives elsewhere in visual
claims/arsenault-2019.yaml:593:    boundaries for these regions and names no atlas for them; this is open, and the atlas used
claims/bakalar-2023.yaml:15:# binaries with shell wrappers (CATNIP.sh and one script per step), six atlas versions
claims/bakalar-2023.yaml:16:# (v1 to v3 are single-hemisphere sagittal atlases with 561 labels, matching the 561 regions
claims/bakalar-2023.yaml:29:#   N4 corrected, registered to a customized Allen atlas of 561 regions and segmented by FRST
claims/bakalar-2023.yaml:53:# atlas region volume); whether the 1.5 IQR outlier rule is applied within each genotype or
claims/bakalar-2023.yaml:388:    of the 561-region atlas; white matter tracts, nerves and ventricles, the cerebellum, SPVI
claims/bakalar-2023.yaml:399:  
[... 26 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/quarta-2020.yaml",
 "content": "# Claims for Quarta, Scaglione, Lucchesi, Sacconi, Allegra Mascaro & Pavone, registered under the\n# preprint doi:10.1101/2020.01.20.911412 (\"A distributed neocortical action map associated with\n# reach-to-grasp\"), whose data are in EBRAINS:C8P7-6X0.\n#\n# Provenance. Written by an agent (model \"claude-opus-5-6\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-22, protocol as stated in docs/protocol.md (version pilot-20), Reader steps 1 to 4. The\n# reader has not opened the dataset's data. Its archive title and description were read. Looking\n# them up in targets/ebrains.json also printed the start of the file list (names and sizes for two\n# recordings); nothing below was taken from it.\n#\n# Text read. The text under paper/ is headed \"preprint\", but it is the version of record,\n# \"Distributed and Localized Dynamics Emerge in the Mouse Neocortex during Reach-to-Grasp\n# Behavior\", J Neurosci 42(5):777-788, 2 February 2022, doi:10.1523/JNEUROSCI.0762-20.2021. Main\n# text, Materials and Methods and legends were read in full, with the supplement (Table 1, the\n# post hoc comparisons the paper cites as Extended Data Fig. 4-1). The PDF pages of Figures 2 to 7\n# were read for the panels. The preprint's own text was not supplied, so differences between the\n# versions are not known. Movies 1 to 3 were not supplied; no claim rests on them alone.\n#\n# Code read. None. The paper has no code or data availability statement and links no repository.\n#\n# Data the paper used, as it reports them.\n#   - Mice. 9 mice, 3 to 11 months old. 6 Thy1-GCaMP6f GP5.17 (3 male, 3 female) and 3 Thy1-EGFP\n#     controls (2 female, 1 male). Head-fixed, food-restricted, intact skull.\n#   - Task. Reach-to-grasp (RtG) of a 10 mg chocolate pellet on a turntable with the left forelimb;\n#     tone 200 ms before the rotation; interstimulus interval 6 to 20 s. Blocks of 65 s to 6 min\n#     50 s, several per session; the first 10 days from the first successful RtG were analysed.\n#   - Movements. 78 successful RtGs by GCaMP mice (pellet eaten), error RtGs by GCaMP mice (117 in\n#     the Methods, 113 in the Figure 2G legend), 103 successful RtGs by GFP mice; 298 in total,\n#     which agrees with 117.\n#   - Imaging. Wide-field fluorescence at 25 Hz, 512 x 512 pixels, about 12 x 12 mm; analysed at\n#     200 x 200 pixels. Common hardware trigger with the behaviour camera at each block's start.\n#   - Behaviour video at 200 frames/s. Metacarpus XY tracked by hand in FIJI for the successful RtGs\n#     of GCaMP mice. MoveON is the frame in which the operator saw the metacarpus position change.\n#   - The left hemisphere (_L) is ipsilateral to the moving paw, the right (_R) contralateral.\n#\n# Outside data. The parcellation uses the Allen Institute Mouse Brain Atlas (www.brain-map.org)\n# projected to the plane of imaging. The paper does not name the atlas version or the projection.\n#\n# Shared method, neural signal (Methods, Image processing and data analysis). DF/F0 = (F - F0)/F0\n# with F0 the mean fluorescence over the block. Per animal, DF/F0 from -4 to 6 s around MoveON (250\n# frames) is concatenated over RtGs, each trial offset by its minimum when below 0, and factorized\n# by NMF with 40 components; components judged non-calcium are set to 0. The signal in -2 to -0.5 s\n# is then subtracted and the trace low-pass filtered at 9 Hz. Pixels are averaged in 22 areas per\n# hemisphere (44 in all): MOs, RFA, MOp, CFA, SSp-bfd, SSp-ll, SSp-m, SSp-n, SSp-tr, SSp-ul,\n# SSp-un, SSs, RSPagl, RSPd, VISrl, VISa, VISal, VISam, VISl, VISli, VISp and VISpm. RFA is\n# centred at AP 2.3, ML 0.9 mm and CFA at AP 0.2, ML 1.7 mm. The most medial and most lateral\n# cortex is masked out.\n#   Baseline for the threshold is -2 to -1 s; the threshold is mean + 1.96 SD of the signal in it.\n#   PeakMax is the highest value from -2 to 1.5 s around MoveON. Latency to HalfPeakMax and to\n#   PeakMax are the times at which 50% and 100% of PeakMax are reached. Slope is (90% of PeakMax -\n#   50% of PeakMax) / (time at 90% - time at 50%).\n#   Behavioural windows are rest -2 to -1.5 s, premove (called \"plan\" in Figure 4C and in the\n#   supplement) -0.5 to -0.04 s, and move 0 to 0.5 s. The Results print the first two without the\n#   second minus sign; the Figure 2A legend and panel give it.\n#\n# Details of the shared method the paper leaves open. An analysis runs each reading that applies\n# to it. An outcome resting on one of them is marked as resting on an assumption.\n#   D1. Which NMF components are removed. The three rules (highest activation on the superficial\n#       vasculature; on the mask's edge by the temporal bones; low and widespread) are applied by\n#       eye and no component list is given. Readings (a) the three rules applied by stated,\n#       repeatable measures; (b) as a variant, no component removed (the \"RAW\" signal of Movies 2\n#       and 3). NMF initialisation, solver and seed are not given either.\n#   D2. What is subtracted in -2 to -0.5 s. The paper says \"the DF/F0 in the time window\", read as\n#       its mean per trial and pixel.\n#   D3. The filter type, order and phase of the 9 Hz low-pass. Readings (a) zero phase; (b) causal.\n#       This can shift the latencies.\n#   D4. RFA and CFA radius, and whether their pixels are also counted in MOs, MOp or the SSp areas\n#       they overlap. Figures 1D, 3A and 7A draw small rings. Readings (a) overlapping pixels are\n#       in both; (b) they are left out of the larger area.\n#   D5. Whether threshold crossing, PeakMax and latencies are taken (a) on the trace averaged over\n#       the 78 movements, or (b) on each movement and then averaged. Figure 4B shows one latency\n#       per area on the mean trace (a); Figure 7 plots one value per movement (b).\n#   D6. Pooling. The paper pools movements over mice (n = 78 movements, 6 mice) in every figure.\n#       This is followed; a per-mouse summary is a variant.\n#\n# Disagreements inside the paper, noted at the claims they touch. The number of error RtGs (117 or\n# 113); the post hoc test (Tukey's HSD in the Methods, Bonferroni in the Results); the baseline and\n# onset windows of Figure 5; the cluster of the RFA (sensorimotor in the Results and in the\n# dendrogram, multimodal in the legend); half-peak latencies after MoveON in Figure 4B against\n# \"before movement onset\" in the text; the areas of highest activity in Figure 4A against the\n# text; the distance distribution of Figure 6D against the printed mean; and the ipsilateral areas\n# listed in the Figure 7 legend against its panels.\n#\n# Tolerances. A mean printed with an SD takes that SD (the paper reports mean and SD unless stated).\n# Correlation coefficients take 10% of the reported value. Times read from the sampled traces take\n# one imaging frame (0.04 s), as the claim says.\nschema_version: 2\npaper: doi:10.1101/2020.01.20.911412\nclaims:\n- id: fig1d-motor-cortex-each-rtg\n  statement: >-\n    In an example recording, activity in the right (contralateral) primary motor cortex increases\n    with each reach-to-grasp attempt.\n  source: Figure 1D and its legend\n  quote: >-\n    Increased activity in the selected cortical area is observed for each RtG attempt.\n  criterion: >-\n    The paper shows one example trace, does not name the recording, and reports no test. Judged with\n    the paper's own rule for movement-associated activity (Methods), applied to single attempts in\n    MOp_R. An attempt shows an increase when DF/F0 crosses the mean + 1.96 SD of its baseline (-2 to\n    -1 s from MoveON). The paper does not give the window in which an attempt's increase is looked\n    for; the reading is the PeakMax window of the Methods (up to 1.5 s after MoveON), after the\n    baseline. Reproduced when at least one recording with several attempts has the increase at every\n    attempt. The fraction of attempts with an increase is given for every recording.\n- id: fig2ab-bilateral-increase\n  statement: >-\n    Averaged over all successful RtGs, neural activity increases bilaterally over the neocortical\n    mantle, starting before movement onset and lasting up to 1 s after it.\n  source: Results, Neural activity increases across several areas, paragraph 1; Figure 2A and 2B\n  quote: >-\n    Single-pixel analysis of cortex-wide activity indicates that, on average, for all successful RtG\n    movements (Fig. 2) executed by all subjects, the neural activity increases bilaterally in the\n    neocortical mantle.\n  criterion: >-\n    The average image over the 78 successful RtGs in the four windows of Figure 2A (-2 to -1.5, -0.5\n    to -0.04, 0 to 0.5 and 0.5 to 1 s from MoveON). The paper reports no test for the images.\n    Reproduced when, in each hemisphere, the mean DF/F0 over its pixels is higher in each of the\n    three later windows than in the first. Partially reproduced when this holds for 0 to 0.5 s in\n    both hemispheres but fails in another window. The share of pixels that increase is shown for\n    each hemisphere and window.\n- id: fig2d-premovement-medial-to-lateral\n  statement: >-\n    Premovement activity starts in medial regions of both hemispheres and spreads to lateral\n    regions.\n  source: Results, Neural activity increases across several areas, paragraph 1; Figure 2D\n  quote: >-\n    premovement activity irradiated from medial to lateral regions of both hemispheres\n  criterion: >-\n    Average images of the 78 successful RtGs, -0.24 to -0.04 s from MoveON as in Figure 2D. The paper\n    judges the spread by eye and defines neither \"medial\" nor a measure of it. Readings (a) by area,\n    the medial areas RSPd, RSPagl, MOs and VISpm against the lateral areas SSp-m, SSp-n, SSp-bfd and\n    SSs, comparing the time each group's mean trace first crosses the Methods threshold (mean + 1.96\n    SD of -2 to -1 s); (b) by pixel, the correlation of a pixel's first crossing time with its\n    distance from the midline. Reproduced when, in both hemispheres, medial leads lateral under the\n    readings; not reproduced when it does in neither. The grouping in (a) is the reader's, made from\n    the atlas outlines of Figure 2, and is an assumption.\n- id: fig2e-contralateral-bias\n  statement: >-\n    During successful RtGs the contralateral hemisphere is more active than the ipsilateral one only\n    in a small part of the cortex, around the RFA and around the SSp-ul with part of the CFA and\n    SSp-ll, from 0.36 to 0.56 s after movement onset.\n  source: >-\n    Results, Neural activity increases across several areas, paragraph 1; Figure 2E and its legend\n  quote: >-\n    A pronounced bias toward the contralateral hemisphere emerges around the RFA and around the\n    SSp-ul and part of the CFA and SSp-ll, from 0.36 to 0.56 s after MoveON.\n  criterion: >-\n    The average image of the 78 successful RtGs, the ipsilateral hemisphere mirrored and subtracted\n    from the contralateral one, averaged over 0.36 to 0.56 s (Figure 2E). No test or cut-off is\n    given for a \"pronounced\" bias. Judged on area means. Reproduced when the contralateral minus\n    ipsilateral difference is positive in the RFA, SSp-ul, CFA and SSp-ll and these four hold the\n    largest differences of the 22 areas. Partially reproduced when all four are positive but\n    another area exceeds one of them. The full difference map is shown on the paper's colour scale\n    (-1.5 to 1.5%).\n- id: fig2g-errors-diverge\n  statement: >-\n    Neural activity in error RtGs diverges from that in successful RtGs from 0.38 s after movement\n    onset, and is then lower.\n  source: Results, Neural activity increases across several areas, paragraph 2; Figure 2F and 2G\n  quote: >-\n    neural activity during errors diverged from correct trials starting at 0.38 s and is\n    characterized by low values of DF/F0.\n  expected:\n  - quantity: time from MoveON at which error and successful RtGs diverge\n    value: 0.38\n    tolerance: 0.04\n    unit: s\n  criterion: >-\n    Tolerance is one imaging frame (25 Hz), as 0.38 s is not itself a sample time. Error RtGs are\n    reaches that did not end with the pellet eaten (missed, failed grasp or dropped; Methods). The\n    paper does not say how the divergence was found, or on which signal. Readings, on the\n    whole-cortex mean trace of each group, (a) the first sample after MoveON at which the 95% CIs of\n    the two population means (the interval of the Figure 3 legend) separate and stay apart to the\n    end of the 0.96 s shown in Figure 2G; (b) the first sample after MoveON from which the error\n    mean stays below the successful mean to that end. Reproduced when a reading gives a time within\n    tolerance with the error trace lower afterwards; partially reproduced when errors are lower\n    after a divergence at another time. The number of error RtGs is 117 in the Methods and 113 in\n    the legend.\n- id: fig2g-errors-no-lateral-spread\n  statement: >-\n    In error RtGs activity starts bilaterally in medial regions as in successful ones, but the\n    response is shorter and does not spread to the rostro-lateral regions.\n  source: Results, Neural activity increases across several areas, paragraph 2; Figure 2G\n  quote: >-\n    even if activity originated bilaterally in medial regions as in successful RtGs, the neural\n    response was shorter and did not spread to the rostro-lateral regions as in successful RtGs.\n  criterion: >-\n    Average images of error and successful RtGs in the later phase of the movement (after 0.48 s,\n    the start the Results give for the rostro-lateral increase, to 0.96 s, the end of Figure 2G). No\n    test is reported and the rostro-lateral regions are not listed; read from the outlines of Figure\n    2B as MOp, SSp-ul, SSp-un, SSp-n and SSp-m, which is an assumption. Reproduced when, in both\n    hemispheres, the mean DF/F0 of these areas in that phase is lower in errors than in successes,\n    and the time the whole-cortex mean trace stays above the Methods threshold (mean + 1.96 SD of\n    -2 to -1 s) is shorter in errors. Partially reproduced when one of the two holds.\n- id: fig3cd-vigorous-and-modest-areas\n  statement: >-\n    The motor areas and the retrosplenial cortices of both hemispheres show a vigorous increase in\n    activity with movement, while areas such as the SSp-bfd show a more modest one.\n  source: >-\n    Results, Neural activity increases across several areas, paragraph 3; Figure 3C and 3D\n  quote: >-\n    Several areas displayed a vigorous increase in neural activity levels with movement execution,\n    including the motor areas and the retrosplenial cortices of both hemispheres, whereas other\n    areas, such as the SSp-bfd, displayed a more modest increase in activity\n  statistics:\n  - about: MOs L against SSp-bfd L, move window\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 0\n  - about: MOp L against SSp-bfd L, move window\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 7.0e-08\n  criterion: >-\n    Mean traces over the 78 successful RtGs. The measure behind \"vigorous\" and \"modest\" is not\n    named. Readings (a) mean DF/F0 in the move window (0 to 0.5 s), the measure of the\n    supplement's table; (b) PeakMax. Reproduced when, under one reading and in each hemisphere, MOs,\n    RFA, MOp, CFA and RSPd all exceed SSp-bfd and all increase from rest. Partially reproduced when\n    only some of the five exceed it in each hemisphere. RSPagl is reported too.\n- id: fig3-homologous-areas-comparable\n  statement: >-\n    Activity levels are comparable between homologous areas of the two hemispheres, including motor,\n    somatosensory, retrosplenial and visual areas.\n  source: >-\n    Results, Neural activity increases across several areas, paragraph 3; Figure 3C and 3D;\n    supplement, Table 1\n  quote: >-\n    Overall, the activity levels across homologous areas of both hemispheres, including motor,\n    somatosensory, retrosplenial, and visual areas, appeared comparable.\n  statistics:\n  - about: left against right in the move window, each of the 17 homologous pairs in the table\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 1\n    n: 78 movements\n  depends_on:\n  - fig4c-anova-window-area\n  criterion: >-\n    A claim of absence, judged on the paper's test, the post hoc comparisons of\n    fig4c-anova-window-area at adjusted p < 0.05. The sentence itself cites no test; the\n    supplement's table holds the left against right comparisons, all with adjusted p = 1.\n    Reproduced when none of the 17 pairs of the table (CFA, MOp, MOs, RFA, RSPagl, RSPd, SSp-bfd,\n    SSp-ll, SSp-n, SSp-tr, SSp-ul, SSp-un, VISa, VISam, VISp, VISpm, VISrl) differs in the move\n    window; not reproduced when any does. The size of each difference is given, and the five pairs\n    missing from the table (SSp-m, SSs, VISal, VISl, VISli) are shown apart.\n- id: fig3cd-gfp-control\n  statement: >-\n    In GFP control mice the area signals around successful RtGs show only small fluctuations and lack\n    the increase seen in GCaMP mice.\n  source: Figure 3C and 3D (gray against blue and red traces); Methods, Image processing\n  inferred: >-\n    Read from the gray traces of Figure 3C and 3D. The text only says that fluctuations were present\n    in GFP mice around movement onset and that GFP controls mitigate the non-neuronal contribution;\n    no sentence compares the size of the two signals.\n  criterion: >-\n    Needs the recordings of the 3 GFP mice (103 successful RtGs). Mean traces after the same\n    processing, for the 14 areas of Figure 3C and 3D, with the 95% CI of the population mean as in\n    the legend. No test is reported. Reproduced when, in all 14 areas, the GCaMP mean in the move\n    window (0 to 0.5 s) exceeds the GFP mean with separate 95% CIs. Partially reproduced when this\n    holds for some of the areas.\n- id: fig4a-all-areas-movement-associated\n  statement: >-\n    All 44 neocortical areas are associated with the movement, their activity passing the threshold\n    set from baseline.\n  source: Results, Calcium signals from neocortical areas increase before movement onset, paragraph 1\n  quote: >-\n    Of the areas considered, all (n = 44) emerged as associated with movement (i.e., showed activity\n    levels higher than the set threshold)\n  expected:\n  - quantity: number of movement-associated areas, of 44\n    value: 44\n    tolerance: 0\n  criterion: >-\n    Tolerance is 0 because the finding is that every area passes. From the Methods, an area is\n    associated when its activity at any moment of the time window crosses mean + 1.96 SD of its\n    signal in -2 to -1 s from MoveON. The time window is -2 to 1.5 s (the PeakMax window) or -2 to\n    2 s (the traces of Figures 3 and 4); both are readings. The signal is the trace averaged over\n    the 78 successful RtGs, or single movements (D5 in the header); under the second an area counts\n    when its mean over movements of the crossing statistic passes, and the fraction of movements\n    that cross is shown. Reproduced when all 44 areas pass under a reading. Because baseline samples\n    can cross the threshold by chance, the count restricted to samples after -1 s is shown too.\n- id: fig4a-motor-highest-peakmax\n  statement: >-\n    The primary and secondary motor areas have the highest PeakMax of all areas.\n  source: >-\n    Results, Calcium signals from neocortical areas increase before movement onset, paragraph 1;\n    Figure 4A\n  quote: >-\n    with the primary and secondary motor areas displaying the highest PeakMax and other areas spread\n    across both hemispheres, forming a distributed cortical network associated with RtG movements\n  criterion: >-\n    PeakMax is the highest value from -2 to 1.5 s (Methods), with the two readings of D5 (peak of the\n    mean trace, mean of single-movement peaks). \"Primary and secondary motor areas\" is read as (a)\n    MOp and MOs, or (b) MOp and MOs with the RFA and CFA, which the Discussion calls their\n    subdivisions. Reproduced when, under one reading, the motor areas of both hemispheres hold the\n    top ranks of the 44. Partially reproduced when a motor area has the highest PeakMax but others\n    of the group are outranked by non-motor areas. No test is reported. Figure 4A itself shows its\n    highest values in SSp-ul, SSp-un and SSp-ll, against this sentence; the full ranking is shown.\n- id: fig4b-half-peak-before-onset\n  statement: >-\n    In all responsive areas the calcium signal reaches half of its peak before movement onset.\n  source: >-\n    Results, Calcium signals from neocortical areas increase before movement onset, paragraph 1;\n    Figure 4B, left\n  quote: >-\n    Across all responsive areas, the HalfPeakMax was reached before movement onset, which indicates\n    that the increases in the amplitude levels of the fluorescent signal anticipate the movement\n    onset\n  depends_on:\n  - fig4a-all-areas-movement-associated\n  criterion: >-\n    Latency from MoveON to 50% of PeakMax (Methods). Readings are D5 (mean trace or single\n    movements), D3 (filter phase), and \"across all responsive areas\" as (a) every area, or (b) the\n    mean over areas. Reproduced when, under one reading, the latency is negative. Partially\n    reproduced when it is negative for most areas but not for all and not for the mean. In Figure 4B\n    the lowest-ranked areas (SSp-m and SSp-n among them) have markers after 0, against reading (a);\n    the number of areas with a latency at or after 0 is reported.\n- id: fig4-threshold-crossing-time\n  statement: >-\n    Across responsive areas the signal first passes the threshold well before movement onset, 580 ms\n    (SD 113 ms) ahead of it.\n  source: Results, Calcium signals from neocortical areas increase before movement onset, paragraph 1\n  quote: >-\n    across all responsive areas, we found that the first time point passing the threshold occurred\n    well before movement onset (580 ... 113 ms).\n  depends_on:\n  - fig4a-all-areas-movement-associated\n  expected:\n  - quantity: mean over areas of the time by which the first threshold crossing precedes MoveON\n    value: 580\n    tolerance: 113\n    unit: ms\n  criterion: >-\n    The tolerance is the SD the paper prints. The threshold is mean + 1.96 SD of -2 to -1 s\n    (Methods). The paper does not say from when a crossing is sought, although some baseline samples\n    pass such a threshold by chance. Readings (a) the first crossing after the baseline window, from\n    -1 s on; (b) the start of the crossing that continues without a break to the peak. Each is\n    taken on the mean trace or on single movements (D5). The SD is read as the spread over the 44\n    areas. Reproduced when the mean is within tolerance under one reading.\n- id: fig4b-peak-after-onset\n  statement: >-\n    All areas reach their peak activity after movement onset, and the somatosensory areas and the\n    contralateral CFA reach it later than other areas.\n  source: >-\n    Results, Calcium signals from neocortical areas increase before movement onset, paragraph 1;\n    Figure 4B, right\n  quote: >-\n    the latency to reach PeakMax occurred after the movement onset for all areas and differed across\n    areas (Fig. 4B, right). In particular, somatosensory areas and the contralateral CFA reached the\n    PeakMax later, compared with other areas.\n  depends_on:\n  - fig4a-all-areas-movement-associated\n  criterion: >-\n    Latency from MoveON to PeakMax (Methods), with the readings of D5. No test is reported. The\n    somatosensory areas are read as (a) all SSp areas and SSs, or (b) the SSp areas. Reproduced\n    when, under one reading, the latency is positive in all 44 areas and both the mean latency of\n    the somatosensory areas and the latency of CFA_R exceed the mean of the remaining areas.\n    Partially reproduced when only the first part, or only the second, holds.\n- id: fig4b-latency-variability\n  statement: >-\n    The latency to half of the peak varies little across areas, while the latency to the peak differs\n    across areas.\n  source: >-\n    Results, Calcium signals from neocortical areas increase before movement onset, paragraph 1;\n    Figure 4B\n  quote: >-\n    Moreover, the latency to reach the HalfPeakMax showed low variability across areas. In contrast,\n    the latency to reach PeakMax occurred after the movement onset for all areas and differed across\n    areas\n  depends_on:\n  - fig4a-all-areas-movement-associated\n  criterion: >-\n    The paper gives neither a measure of variability nor a test. It contrasts the two latencies, so\n    they are compared by their SD across the 44 areas, the spread the paper reports by default\n    (Methods, \"mean and SD if not stated otherwise\"). Reproduced when the SD of the latency to\n    HalfPeakMax is smaller than that of the latency to PeakMax under both readings of D5. When the\n    readings differ, the mean trace of Figure 4B is adopted, as an assumption.\n- id: fig4c-anova-window-area\n  statement: >-\n    Activity depends on the behavioural window (rest, premove, move), and the effect of the window\n    differs between areas.\n  source: >-\n    Results, Calcium signals from neocortical areas increase before movement onset, paragraph 1\n    (continued on page 783); Figure 4C\n  quote: >-\n    We found that both the time window and the areas significantly affect the calcium responses\n  statistics:\n  - about: main effect of temporal window\n    test: two-way mixed-model ANOVA\n    statistic: F(1.89, 6392.37) = 2824.784\n    p: 0.0001\n    p_relation: \"<\"\n    n: 78 movements, 44 areas\n  - about: temporal window by area interaction\n    test: two-way mixed-model ANOVA\n    statistic: F(81.13, 6392.37) = 7.786\n    p: 0.0001\n    p_relation: \"<\"\n    n: 78 movements, 44 areas\n  criterion: >-\n    The measure is the mean DF/F0 of each movement and area in each window (supplement, Table 1\n    title), for rest -2 to -1.5 s, premove -0.5 to -0.04 s and move 0 to 0.5 s. The test is a two-way\n    mixed-model ANOVA (Methods). The design is not spelled out, but the printed degrees of freedom\n    fix it within rounding. 81.13/1.89 is 43, so area has 44 levels, and 6392.37/1.89 is close to\n    44 x 77 = 3388, so area is a between-unit factor with each movement and area pair as the unit,\n    window is within unit, and the degrees of freedom carry a sphericity correction (1.89 of 2),\n    whose type is not named and is read as Greenhouse-Geisser. Reproduced when the window effect and\n    the interaction both have p < 0.0001; partially reproduced when only the window effect does. The\n    interaction is printed as p at or below 0.0001. The F values are compared but do not decide. An\n    ANOVA with area and window both within movement is a variant.\n- id: fig4c-rest-to-move-increase\n  statement: >-\n    Activity increases significantly from rest to movement in several areas, including MOs, RFA,\n    MOp, CFA, RSPd, SSp-ul and the visual areas.\n  source: >-\n    Results, Calcium signals from neocortical areas increase before movement onset, paragraph 1\n    (continued on page 783); Figure 4C; supplement, Table 1\n  quote: >-\n    Post hoc pairwise comparisons indicate statistically significant increases from rest to movement\n    for several areas, including the MOs, the RFA, the MOp, the CFA, the RSPd, the SSp-ul, and the\n    visual areas.\n  statistics:\n  - about: rest against move, each hemisphere of MOs, RFA, MOp, CFA, RSPd and SSp-ul\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 0\n    n: 78 movements\n  - about: rest against move, VISrl L, the largest p of the 34 areas in the table\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 2.7e-10\n    n: 78 movements\n  depends_on:\n  - fig4c-anova-window-area\n  criterion: >-\n    Post hoc comparisons of fig4c-anova-window-area, rest against move within an area, at adjusted p\n    < 0.05. The paper names two post hoc procedures, (a) Bonferroni (Results) and (b) Tukey's HSD\n    (Methods). The supplement's table has 5151 comparisons, all pairs of 34 areas by 3 windows; the\n    ANOVA has 44 areas. The family is read as all pairs of the table's 102 cells, or of all 132\n    cells. Reproduced when the increase is significant in both hemispheres for MOs, RFA, MOp, CFA,\n    RSPd, SSp-ul and the visual areas of the table (VISp, VISpm, VISam, VISa, VISrl). Partially\n    reproduced when it is for some of them only.\n- id: fig4c-rest-to-premove-increase\n  statement: >-\n    The increase is already present before movement onset in most areas, among them MOs, RFA, MOp,\n    CFA, RSPd and SSp-ul.\n  source: >-\n    Results, Calcium signals from neocortical areas increase before movement onset, paragraph 1\n    (continued on page 783); supplement, Table 1\n  quote: >-\n    These increases were found to be already present when comparing the rest versus the premove\n    window (e.g., for the MOs, the RFA, the MOp, the CFA, the RSPd, and the SSp-ul)\n  statistics:\n  - about: rest against premove, each hemisphere of MOs, RFA and RSPd\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 0\n    n: 78 movements\n  - about: rest against premove, MOp L\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 1.2e-06\n  - about: rest against premove, MOp R\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 9.7e-06\n  - about: rest against premove, CFA L\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 2.5e-07\n  - about: rest against premove, CFA R\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 1.2e-05\n  - about: rest against premove, SSp-ul L\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 1.2e-05\n  - about: rest against premove, SSp-ul R\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 8.3e-06\n  depends_on:\n  - fig4c-anova-window-area\n  criterion: >-\n    The same post hoc comparisons and readings (Bonferroni or Tukey's HSD; 34 or 44 areas) as\n    fig4c-rest-to-move-increase, rest against premove, at adjusted p < 0.05. Reproduced when the\n    increase is significant in both hemispheres for MOs, RFA, MOp, CFA, RSPd and SSp-ul, and in more\n    than half of the areas tested (\"the majority of them\"). Partially reproduced when one of the two\n    holds, or when only some of the six areas are significant.\n- id: fig4c-no-premove-increase-few-areas\n  statement: >-\n    In a few areas, including the SSp-bfd and several visual areas, activity in the premove window\n    does not differ from rest.\n  source: >-\n    Results, Calcium signals from neocortical areas increase before movement onset, paragraph 1\n    (continued on page 783); supplement, Table 1\n  quote: >-\n    but were found not to be different for few areas, including the SSp-bfd and the several visual\n    areas\n  statistics:\n  - about: rest against premove, SSp-bfd L\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 0.53\n  - about: rest against premove, SSp-bfd R\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 0.29\n  - about: rest against premove, VISp L\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 0.21\n  - about: rest against premove, VISp R\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 0.055\n  - about: rest against premove, VISrl L\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 0.28\n  - about: rest against premove, VISrl R\n    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)\n    p: 0.083\n  depends_on:\n  - fig4c-anova-window-area\n  criterion: >-\n    A claim of absence, judged on the paper's post hoc test, rest against premove, at adjusted p <\n    0.05. The Results name Bonferroni for this test, so it decides; Tukey's HSD (Methods) is a\n    variant. The text does not list the visual areas; the supplement's table fixes them as VISp and\n    VISrl, the only visual areas above 0.05 (VISpm, VISam and VISa are below). Reproduced when none\n    of SSp-bfd, VISp and VISrl differs in either hemisphere; not reproduced when any does. The\n    size of each difference is given. SSp-n (adjusted p 0.43 L and 0.63 R in the table) is\n    shown as well.\n- id: fig5-ward-distance-lowest-at-onset\n  statement: >-\n    Functional connectivity rises transiently around movement onset, the Ward distance of the\n    hierarchical clustering being lowest at -0.28 s for a 0.48 s sliding window.\n  source: Results, Movement onset transiently increases FC, paragraph 1; Figure 5, middle, left inset\n  quote: >-\n    The hierarchical cluster analysis (HCA) revealed that near movement onset there is an increase in\n    FC. Indeed, we found that the Ward distance was lowest around MoveON\n  expected:\n  - quantity: window time at which the Ward distance is lowest, from MoveON\n    value: -0.28\n    tolerance: 0.04\n    unit: s\n  criterion: >-\n    Tolerance is one imaging frame, which is also the gap between the text (-0.28 s) and the legend\n    (onset window from -0.32 s). For each 0.48 s window sliding over the -2 to 2 s epoch,\n    correlations between the 44 areas are computed at the single-trial level and clustered by Ward's\n    linkage (Methods). The Ward distance of a window is the height of the last merge of its\n    dendrogram, as the panels and inset of Figure 5 agree. The time is that of the window's start,\n    as the inset's shading shows; its centre is a variant. Open details that can change the outcome.\n    How trials are combined, (a) the mean of the single-trial correlation matrices, (b) the same\n    after Fisher's z transform. What Ward's linkage is given, (a) the rows of the correlation matrix\n    with Euclidean distance, (b) 1 minus the correlation as the distance between areas. The step of\n    the sliding window is not given and one frame is used. \"Cross-correlation\" is read as the\n    zero-lag Pearson coefficient, the matrices having one r value per pair. Reproduced when the\n    lowest Ward distance between -2 and 1.5 s (the inset's range) falls within tolerance under one\n    reading. Partially reproduced when the minimum falls elsewhere but its window still\n    includes or adjoins MoveON.\n- id: fig5-correlation-rise-and-fall\n  statement: >-\n    Correlations between areas increase overall around movement onset and decrease during movement\n    execution (grasp).\n  source: Results, Movement onset transiently increases FC, paragraph 1; Figure 5, right\n  quote: >-\n    This effect is illustrated by the CCM (Fig. 5, middle, right), indicating an overall increase in\n    the correlation coefficients around MoveON. Conversely, during movement execution\n  criterion: >-\n    The mean of the off-diagonal correlations of the 44 areas in the three windows of Figure 5,\n    combined over trials as in fig5-ward-distance-lowest-at-onset (both readings). The windows, from\n    the shading of the inset and the 0.48 s length, are baseline from -0.76 to -0.28 s, onset\n    from -0.28 to 0.20 s and grasp 0.4 to 0.9 s. The legend prints the first as \"-0.76 to 0.26\" and\n    the second as \"-0.32 to 0.28\"; the windows as printed are the second reading. No test is\n    reported. Reproduced when the mean correlation is higher at onset than at baseline and lower in\n    grasp than at onset. Partially reproduced when one of the two holds.\n- id: fig5-four-clusters-in-grasp\n  statement: >-\n    During grasp four clusters of areas emerge, a caudal visual one; a multimodal one with VISam,\n    VISa, RSPd, RSPagl, several somatosensory areas and the CFA; one of SSp-m and SSp-n; and a\n    sensorimotor one with SSp-ul, SSp-un, MOp, MOs and the RFA.\n  source: Results, Movement onset transiently increases FC, paragraph 1; Figure 5, bottom left\n  quote: >-\n    the FC decreases (Fig. 5, bottom, right), leading to the emergence of four distinct clusters\n    (Fig. 5, bottom, left). The first cluster contained the caudal portion visual areas only and\n    therefore could be regarded as a visual network.\n  expected:\n  - quantity: number of clusters in the grasp window at the common cut-off\n    value: 4\n    tolerance: 0\n  criterion: >-\n    Tolerance is 0 because the number of clusters is the finding. The clustering of\n    fig5-ward-distance-lowest-at-onset (same readings) in the grasp window (0.4 to 0.9 s), cut at\n    the same height in the three windows (legend), which Figure 5 draws at a Ward distance of 4.\n    There it leaves two clusters at baseline, one at onset and four in grasp. The membership in the\n    figure, the same in both hemispheres, is VISp, VISpm, VISl, VISli, VISal and VISrl; CFA,\n    SSp-ll, SSp-tr, SSp-bfd, SSs, VISa, VISam, RSPd and RSPagl; SSp-m and SSp-n; and SSp-ul, SSp-un,\n    MOp, MOs and RFA. The legend puts the RFA in the second group, against the Results and the\n    dendrogram, so its place does not decide. Reproduced when the cut at 4 gives four clusters in\n    grasp with the areas the Results name in each (the statement above) grouped together. Partially\n    reproduced when there are four clusters with other members, or when the named groups appear only\n    at another cut. The numbers of clusters at baseline and onset are reported.\n- id: fig5-snout-anticorrelation\n  statement: >-\n    During grasp the areas representing the snout (SSp-m, SSp-n) tend towards anticorrelation with\n    other areas, while some areas keep highly positive correlations.\n  source: Figure 5 legend; Figure 5, bottom right\n  quote: >-\n    During the grasp phase, some areas maintain highly positive cross-correlation values. A trend\n    toward anticorrelation arises between the areas representing the mouse's snout.\n  criterion: >-\n    The correlation matrix of the grasp window (0.4 to 0.9 s), combined over trials as in\n    fig5-ward-distance-lowest-at-onset. The legend says \"between the areas representing the mouse's\n    snout\", while the matrix shows negative values between the snout areas and the multimodal areas\n    and positive values among the snout areas. Readings (a) the snout areas against other areas; (b)\n    the snout areas among themselves. No test or size is given for the \"trend\". Reproduced when,\n    under one reading, some of these mean correlations are negative in grasp and none of the same\n    pairs is negative at onset. The most negative and the median values are reported.\n- id: fig5-seed-pixel-agrees\n  statement: >-\n    Seed-pixel correlations agree with the clustering, both showing a robust increase in correlation\n    around movement onset.\n  source: Results, Movement onset transiently increases FC, paragraph 2; Figure 5, right insets\n  quote: >-\n    Overall, the seed correlations are in good agreement with the results of the HCA, and both show\n    that the transition from resting to movement execution was associated with a robust increase in\n    the cross-correlations around movement onset\n  criterion: >-\n    Seeds are the contralateral areas of Figure 5, one per cluster, CFA, RFA, VISp and SSp-m. For each\n    window of Figure 5, the seed's trace is correlated with every pixel at the single-trial level and\n    combined over trials as in fig5-ward-distance-lowest-at-onset. The seed is read as (a) the mean\n    of the area, as the outlined regions of the insets suggest, or (b) its central pixel. No\n    measure of agreement is given. Reproduced when, for all four seeds, the mean correlation\n    over the cortex is higher at onset than at baseline. Partially reproduced for some of the seeds\n    only. The maps are shown in the three windows.\n- id: fig6-kinematics\n  statement: >-\n    Successful RtGs cover 54.54 mm (SD 18.81), last 0.71 s (SD 0.26) and have 17.78 speed peaks (SD\n    7.99).\n  source: >-\n    Results, Movement kinematics correlates with neural activity levels, paragraph 1; Figure 6D to 6F\n  quote: >-\n    The movement distance was 54.54 ... 18.81 mm (Fig. 6D), the movements lasted 0.71 ... 0.26 s\n    (Fig. 6E), while the number of speed peaks was 17.78 ... 7.99 (Fig. 6F).\n  expected:\n  - quantity: mean movement distance (arc length)\n    value: 54.54\n    tolerance: 18.81\n    unit: mm\n  - quantity: mean movement duration\n    value: 0.71\n    tolerance: 0.26\n    unit: s\n  - quantity: mean number of speed peaks\n    value: 17.78\n    tolerance: 7.99\n  criterion: >-\n    Tolerances are the SDs the paper prints; whether each mean is within 10% is reported as well.\n    From the metacarpus XY coordinates of the successful RtGs of GCaMP mice (200 frames/s), distance\n    is the arc length of the path, duration its time from MoveON to the end of the tracked movement,\n    and speed peaks are the local maxima of speed above the movement's mean speed (Methods; Figure\n    6C). Open, whether positions or speed are smoothed first, which the number of peaks depends on.\n    Readings (a) no smoothing, as none is described; (b) smoothing, as the smooth profile of Figure\n    6C suggests, with no filter given. If coordinates are in pixels, the scale is not printed;\n    Figure 6A has a 10 mm scale bar. Reproduced when the three means are within tolerance under one\n    reading; partially reproduced for one or two. Figure 6D disagrees with the printed mean, as its\n    distances end near 60 mm, with a median near 40 mm and more than 78 counts, while the\n    pathlengths of Figure 7 run past 100 mm.\n- id: fig7a-only-eight-areas\n  statement: >-\n    Significant correlations between neural activity and kinematics are found in only 8 areas, all\n    sensorimotor, MOp, CFA, SSp-ul and SSp-un on the ipsilateral side and RFA, MOp, CFA and SSp-ll on\n    the contralateral side.\n  source: >-\n    Results, Movement kinematics correlates with neural activity levels, paragraph 2; Figure 7A to 7C\n    and legend\n  quote: >-\n    At variance with the widespread activity associated to RtG movements, only 8 areas were found to\n    have a statistically significant correlation with movement kinematics.\n  depends_on:\n  - fig6-kinematics\n  expected:\n  - quantity: number of areas with at least one significant neuro-kinematic correlation, of 44\n    value: 8\n    tolerance: 0.8\n  criterion: >-\n    One value per movement (n = 78, pooled over mice) of each neural measure and each kinematic\n    parameter, correlated in each of the 44 responsive areas. The kinematic parameters are the seven\n    of the Methods (mean and max speed, duration, pathlength, speed peaks, mean and max\n    acceleration). Open details. (1) The neural measures, (a) the three with reported results,\n    PeakMax, latency to PeakMax and slope; (b) these and the latency to HalfPeakMax, which the\n    Methods also define. (2) The coefficient, printed as rho and never named, (a) Spearman's, which\n    the symbol suggests; (b) Pearson's, which the straight lines drawn in Figure 7 suggest. (3) The\n    correction. The legend sets a Benjamini-Hochberg level of 0.05 \"for the correlation analysis of\n    each pair of parameters\", read as (a) Benjamini-Hochberg over the 44 areas for each pair of a\n    neural measure and a kinematic parameter; (b) Benjamini-Hochberg over all areas and pairs; (c)\n    Bonferroni over the 44 areas for each pair, as the Methods name both procedures and the printed\n    adjusted p-values (0.01 for -0.40, 0.02 for -0.39, below 0.01 for -0.41) are what 44 times the\n    two-sided p of the coefficient at n = 78 gives. Reproduced when, under one reading, the\n    significant areas are the 8 of Figure 7. Partially reproduced when fewer than half of the 44 areas are\n    significant and most of them are among the 8. The legend's list of ipsilateral areas (RFA, MOp,\n    CFA) does not match panels A and B, which are followed.\n- id: fig7b-peakmax-speed-peaks-ipsilateral\n  statement: >-\n    The peak amplitude in the ipsilateral MOp, CFA, SSp-ul and SSp-un correlates negatively with the\n    number of speed peaks.\n  source: >-\n    Results, Movement kinematics correlates with neural activity levels, paragraph 3; Figure 7B\n  quote: >-\n    our analysis revealed a negative correlation between the amplitude of the signal (PeakMax) and\n    movement smoothness in the MOp, the CFA, the SSp-ul, and the SSp-un of the ipsilateral hemisphere\n  statistics:\n  - about: MOp L, PeakMax against speed peaks\n    test: correlation (rho; type not named)\n    statistic: rho = -0.40\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  - about: CFA L, PeakMax against speed peaks\n    test: correlation (rho; type not named)\n    statistic: rho = -0.49\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  - about: SSp-ul L, PeakMax against speed peaks\n    test: correlation (rho; type not named)\n    statistic: rho = -0.41\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  - about: SSp-un L, PeakMax against speed peaks\n    test: correlation (rho; type not named)\n    statistic: rho = -0.39\n    p: 0.02\n    corrected: Benjamini-Hochberg\n  depends_on:\n  - fig6-kinematics\n  expected:\n  - quantity: rho, PeakMax against speed peaks, MOp L\n    value: -0.40\n    tolerance: 0.04\n  - quantity: rho, PeakMax against speed peaks, CFA L\n    value: -0.49\n    tolerance: 0.049\n  - quantity: rho, PeakMax against speed peaks, SSp-ul L\n    value: -0.41\n    tolerance: 0.041\n  - quantity: rho, PeakMax against speed peaks, SSp-un L\n    value: -0.39\n    tolerance: 0.039\n  criterion: >-\n    One value per movement, pooled over mice (78 movements), with the coefficient and correction\n    readings of fig7a-only-eight-areas. Reproduced when, under one reading, all four coefficients are\n    within tolerance with adjusted p < 0.05. Partially reproduced when the correlations are negative\n    with adjusted p < 0.05 in at least one of the areas but the rest is not met. The text prints p\n    < 0.01 for MOp L and Figure 7B prints 0.01. PeakMax is sought from -2 to 1.5 s (Methods); the\n    latencies plotted in Figure 7 stop near 1.1 s, so a search window ending there is a variant for\n    every Figure 7 claim.\n- id: fig7d-peakmax-pathlength-cfa-ipsilateral\n  statement: >-\n    The peak amplitude in the ipsilateral CFA correlates negatively with the movement's pathlength.\n  source: >-\n    Results, Movement kinematics correlates with neural activity levels, paragraph 3; Figure 7D,\n    first panel\n  quote: >-\n    in the ipsilateral CFA, the PeakMax was inversely correlated with the movement pathlength\n  statistics:\n  - test: correlation (rho; type not named)\n    statistic: rho = -0.39\n    p: 0.02\n    corrected: Benjamini-Hochberg\n  depends_on:\n  - fig6-kinematics\n  expected:\n  - quantity: rho, PeakMax against pathlength, CFA L\n    value: -0.39\n    tolerance: 0.039\n  criterion: >-\n    The numbers are printed in Figure 7D only. Method and readings as in\n    fig7b-peakmax-speed-peaks-ipsilateral. Reproduced when, under one reading, the coefficient is\n    within tolerance with adjusted p < 0.05; partially reproduced when it is negative with adjusted p\n    < 0.05 but outside the tolerance.\n- id: fig7cd-slope-rfa-contralateral\n  statement: >-\n    The slope of the neural response in the contralateral RFA correlates negatively with pathlength\n    and with the number of speed peaks.\n  source: >-\n    Results, Movement kinematics correlates with neural activity levels, paragraph 3; Figure 7C,\n    first panel, and 7D, last panel\n  quote: >-\n    In the contralateral RFA, we found that the slope of the neural response was inversely correlated\n    with movement pathlength ... while the slope was inversely correlated with movement smoothness\n  statistics:\n  - about: slope against pathlength\n    test: correlation (rho; type not named)\n    statistic: rho = -0.54\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  - about: slope against speed peaks\n    test: correlation (rho; type not named)\n    statistic: rho = -0.51\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  depends_on:\n  - fig6-kinematics\n  expected:\n  - quantity: rho, slope against pathlength, RFA R\n    value: -0.54\n    tolerance: 0.054\n  - quantity: rho, slope against speed peaks, RFA R\n    value: -0.51\n    tolerance: 0.051\n  criterion: >-\n    Slope per movement as in the Methods, from 50% to 90% of PeakMax. Which crossing is used when the\n    trace passes 50% or 90% more than once is open; readings (a) the first crossing in the search\n    window, (b) the last one before the peak. Coefficient, correction and pooling as in\n    fig7b-peakmax-speed-peaks-ipsilateral. Reproduced when, under one reading, both coefficients are\n    within tolerance with adjusted p < 0.05. Partially reproduced when at least one is negative with\n    adjusted p < 0.05 but the rest is not met.\n- id: fig7d-peak-latency-rfa-contralateral\n  statement: >-\n    The latency to the peak in the contralateral RFA correlates positively with the number of speed\n    peaks and with pathlength.\n  source: >-\n    Results, Movement kinematics correlates with neural activity levels, paragraph 3; Figure 7D,\n    second and third panels\n  quote: >-\n    The latency to reach the PeakMax in the contralateral RFA correlated with both the movement\n    smoothness (\"speed peaks\") and the movement distance (\"pathlength\").\n  statistics:\n  - about: latency to PeakMax against speed peaks\n    test: correlation (rho; type not named)\n    statistic: rho = 0.46\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  - about: latency to PeakMax against pathlength\n    test: correlation (rho; type not named)\n    statistic: rho = 0.43\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  depends_on:\n  - fig6-kinematics\n  expected:\n  - quantity: rho, latency to PeakMax against speed peaks, RFA R\n    value: 0.46\n    tolerance: 0.046\n  - quantity: rho, latency to PeakMax against pathlength, RFA R\n    value: 0.43\n    tolerance: 0.043\n  criterion: >-\n    Latency to PeakMax per movement (Methods). Coefficient, correction, pooling and search window as\n    in fig7b-peakmax-speed-peaks-ipsilateral. Reproduced when, under one reading, both coefficients\n    are within tolerance with adjusted p < 0.05. Partially reproduced when at least one is positive\n    with adjusted p < 0.05 but the rest is not met.\n- id: fig7c-peak-latency-speed-contralateral\n  statement: >-\n    The latency to the peak in the contralateral MOp and CFA correlates negatively with the mean\n    movement speed.\n  source: >-\n    Results, Movement kinematics correlates with neural activity levels, paragraph 3; Figure 7C,\n    second and third panels\n  quote: >-\n    the latency to reach the PeakMax in the contralateral MOp and in the CFA was anticorrelated with\n    respect to movement speed\n  statistics:\n  - about: MOp R, latency to PeakMax against mean speed\n    test: correlation (rho; type not named)\n    statistic: rho = -0.47\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  - about: CFA R, latency to PeakMax against mean speed\n    test: correlation (rho; type not named)\n    statistic: rho = -0.43\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  depends_on:\n  - fig6-kinematics\n  expected:\n  - quantity: rho, latency to PeakMax against mean speed, MOp R\n    value: -0.47\n    tolerance: 0.047\n  - quantity: rho, latency to PeakMax against mean speed, CFA R\n    value: -0.43\n    tolerance: 0.043\n  criterion: >-\n    The speed is the mean speed (axis of Figure 7C). Method and readings as in\n    fig7d-peak-latency-rfa-contralateral. Reproduced when, under one reading, both coefficients are\n    within tolerance with adjusted p < 0.05. Partially reproduced when at least one is negative with\n    adjusted p < 0.05 but the rest is not met.\n- id: fig7c-peak-latency-ssp-ll-contralateral\n  statement: >-\n    The latency to the peak in the contralateral SSp-ll correlates positively with the number of\n    speed peaks.\n  source: >-\n    Results, Movement kinematics correlates with neural activity levels, paragraph 3; Figure 7C, last\n    panel\n  quote: >-\n    the degree of movement smoothness was positively correlated with the latency to reach the PeakMax\n    in the contralateral SSp-ll\n  statistics:\n  - test: correlation (rho; type not named)\n    statistic: rho = 0.41\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  depends_on:\n  - fig6-kinematics\n  expected:\n  - quantity: rho, latency to PeakMax against speed peaks, SSp-ll R\n    value: 0.41\n    tolerance: 0.041\n  criterion: >-\n    Method and readings as in fig7d-peak-latency-rfa-contralateral. Reproduced when, under one\n    reading, the coefficient is within tolerance with adjusted p < 0.05; partially reproduced when it\n    is positive with adjusted p < 0.05 but outside the tolerance.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i "yaml\|jsonschema"; python tools/claims_check.py claims/quarta-2020.yaml paper/10.1101-2020.01.20.911412.txt; grep -n -i "rather\|—\|–" claims/quarta-2020.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/quarta-2020.yaml'));c=d['claims'];ids=[x['id'] for x in c]
print(len(c),*(sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')),len(set(ids)))
print([y for x in c for y in x.get('depends_on',[]) if y not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/quarta-2020.yaml`, and the checker finds 0 problems in it. It has 32 claims: 31 have quotes and 1 is marked `inferred` (the GFP control traces). 12 have statistics, all 32 have criteria, and 13 have expected values.

**Text read**
- **Version:** the file headed "preprint" is actually the version of record (J Neurosci 42(5):777-788, 2022, doi:10.1523/JNEUROSCI.0762-20.2021), under a changed title. I read it in full; the preprint's own text was not supplied.
- **Supplement:** I read Table 1, the post hoc comparisons, and extracted all 5151 rows. It covers 34 of the 44 areas.
- **Figures:** I read PDF pages 5 to 10 (Figures 2 to 7), using PyMuPDF installed in the temp directory.
- **Code:** the paper links no code and has no data or code statement.

**File list seen by accident:** looking up the dataset description in `targets/ebrains.json` also printed file names and sizes for two recordings. I opened no data and used none of this; the file's opening comment records it.

**Details left open, with the readings named**

| Detail | Readings |
|---|---|
| Removal of non-calcium NMF components (done by eye) | the three rules made repeatable; no removal as a variant |
| 9 Hz filter | zero phase; causal |
| RFA and CFA pixels | shared with overlapped areas; excluded from them |
| Threshold, peak and latency | on the mean trace; on single movements |
| Post hoc test | Bonferroni (Results); Tukey (Methods); 34 or 44 areas |
| Functional connectivity | averaging of trials (plain or Fisher z); input to Ward clustering (matrix rows or 1 minus r); window limits |
| Error divergence at 0.38 s | separated 95% CIs; error mean staying lower |
| Speed peaks | no smoothing; smoothing |
| Correlations | Spearman or Pearson; Benjamini-Hochberg per parameter pair or over all; Bonferroni over 44 areas, which fits the printed adjusted p-values |

Some qualitative claims also rest on my own grouping of areas, for example medial against lateral. These are marked as assumptions.

**Conflicts inside the paper, noted at the claims**
- There are 117 error movements in the Methods and 113 in the Figure 2 legend.
- Figure 4A shows the highest activity in somatosensory areas, but the text says motor areas.
- Figure 4B shows some half-peak latencies after movement onset, but the text says all come before it.
- The RFA's cluster differs between the Results and the Figure 5 legend.
- The distances in Figure 6D do not fit the printed mean.

**Missing from the paper**
- Definition of the "divergence" and "spread" measures
- Pixel-to-mm scale as a number
- Atlas version
- List of removed components
- Movies 1 to 3 (not supplied; no claim rests on them alone)

## End of run

26 turns, 5 minutes, $1.90 at API prices, result: success.
