# fayat-2024 · claims-check · run 50973060746

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat docs/protocol.md; for f in paper/*.txt; do python tools/claims_check.py claims/fayat-2024.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/fayat-2024.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Fayat, Sarraudy, Lena, Popa, Latouche & Dugue, "DISSeCT", on EBRAINS 8ATR-V87.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the version of record (PLoS Biol 23(10) e3003431, 9 October 2025), which is what the
6	# stored text and PDF of doi:10.1101/2024.09.20.613901 hold although their header says preprint;
7	# its title differs from the preprint's. Main text, Methods, S1 Text (supporting methods) and S1 to
8	# S6 Tables read in full. Figures 1 to 8 were read in the PDF. S1 to S14 Figs were not
9	# supplied; their legends, in the main text, were read. S1 and S2 Data (csv behind Figs 3E and
10	# 7C to 7E) were not supplied either.
11	#
12	# Code read: github.com/rfayat/DISSeCT v0.0.1, commit 0503c3f (Zenodo 17077913). It holds the
13	# Kalman filter, change-point detection, feature extraction, outlier rule, PCA, the final mixture
14	# model, the UMAP embedding and plotting helpers. It has no code for the model selection grids, the
15	# sniffing score, the hidden Markov model, Keypoint-MoSeq, the mouse analysis or the statistics of
16	# Figs 2 to 8. Notebook sources were read without their outputs. Its data_example folder
17	# (example recordings, features, summary table) was not opened. INSpECT (Zenodo 17077911), the
18	# labeling interface, was not read.
19	#
20	# When these criteria were written the reader had not looked at the dataset's files.
[... 1171 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/fayat-2024.yaml paper/10.1101-2024.09.20.613901.txt; echo "exit $?"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^### 3. Write the claims file/{p=1} /^## Author/{p=0} p' docs/protocol.md
```

```
### 3. Write the claims file

Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
says which text was read (the version of record or a preprint version, and the
supplement), and describes the data the paper used: the subjects, sessions,
conditions and measured variables, as the paper reports them, so that the
author can find them in the dataset.

   - One claim per finding, at the level of a figure panel or a reported
     number when the full text is available. Cover the paper's main findings,
     including those the dataset cannot test.
   - `statement`: the finding in words. `source`: where the paper shows it,
     precise enough to find without searching: a figure panel, or a section
     and paragraph ("Results, Place fields, paragraph 3").
   - `quote`: the sentence at `source` that states the finding, copied word
     for word from the full text, cut with "..." where it runs long. It lets a
     reader check the statement against the paper without opening it. For a
     finding shown only in a figure, quote the legend or the sentence of the
     Results that cites the panel.
   - `inferred`: every finding has a quote or, when no sentence of the paper
[... 109 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "offset": 701,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "offset": 1400,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^=== " paper/*.txt | awk -F: '$1>1400' ; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "offset": 1984,
 "limit": 760
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "offset": 2744,
 "limit": 500
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftoppm; python -c "import fitz; print(fitz.__doc__)"; ls claims | head; git log --oneline | head -3; ls -d */; which gh; grep -n "checks" -A40 schemas/claims.schema.json | head -80; grep -ln "^checks" claims/*.yaml | head -3
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz; print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
a11eb900 Agent run on fayat-2024: claims (success)
attempts/
claims/
docs/
entries/
[... 56 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.pdf",
 "pages": "4,7,9,10,11"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.pdf",
 "pages": "13-19"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import re
L=open('paper/10.1101-2024.09.20.613901.txt').read().split('\n')[2873:3230]
cat=None;rows=[];i=0
names={'Locomotion':'loc','Immobility':'idle','Grooming':'gro','Rearing':'rea'}
toks=[l.strip() for l in L]
# rows: cluster int, seg x.x, dur x.x
idx=[k for k in range(len(toks)-2) if re.fullmatch(r'\d+',toks[k]) and re.fullmatch(r'\d+\.\d',toks[k+1]) and re.fullmatch(r'\d+\.\d',toks[k+2])]
heads={k:t for k,t in enumerate(toks) if t.startswith('% ') }
for a,b in zip(idx,idx[1:]+[len(toks)-1]):
    c=[t for k,t in heads.items() if k<a][-1]
    pur=[t for t in toks[a+3:b] if re.fullmatch(r'\d+|100 100',t)][-1].split()[-1]
    rows.append((c,int(toks[a]),float(toks[a+1]),float(toks[a+2]),int(pur)))
from collections import defaultdict
d=defaultdict(lambda:[0,0,0])
for c,n,s,t,p in rows: d[c][0]+=1;d[c][1]+=s;d[c][2]+=t
print(dict(d),len(rows)); print(sum(r[4]>80 for r in rows),sum(r[4]>=80 for r in rows),min(r[4] for r in rows))
print([r[1] for r in rows if r[3]>=5], sum(r[2] for r in rows),sum(r[3] for r in rows))
E
python -I $TMPDIR/t.py; mkdir -p $TMPDIR/code && git clone -q https://github.com/rfayat/DISSeCT $TMPDIR/code/D && cd $TMPDIR/code/D && git log --oneline | head -3 && git ls-files | head -60
```

Result: not kept, because it reads the paper's text.

**Agent**

S6 Table sums agree with the claimed category shares and purity count. Next I need to render the PDF figures, and read the paper's code without opening the data files in it.

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/py pymupdf 2>&1 | tail -2; mkdir -p $TMPDIR/fig; cat > $TMPDIR/r.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/py')
import fitz
d=fitz.open('paper/10.1101-2024.09.20.613901.pdf')
for p in [4,7,9,11,13,15,18,19]:
    d[p-1].get_pixmap(dpi=170).save(f'{sys.argv[1]}/fig/p{p}.png')
E
python -I $TMPDIR/r.py $TMPDIR; ls $TMPDIR/fig; echo $TMPDIR
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/D; git checkout -q 0503c3f; cat dissect/changepoint_detection.py dissect/imu_feature_extraction.py dissect/time_frequency.py dissect/angles.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/D; python -I - <<'E'
import json
for n in ['00_preprocessing','01_changepoint','02_features','03_clustering']:
    print('#####',n)
    for c in json.load(open(f'notebooks/{n}.ipynb'))['cells']:
        print('--',c['cell_type']); print(''.join(c['source']))
E
```

Result: not kept, because it reads the paper's text.

```
"""Parallel computation of changepoints and  segmentation quality metrics.

Author: Romain FAYAT, April 2022
"""
import numpy as np
import ruptures as rpt
from scipy.spatial.distance import pdist
from joblib import Parallel, delayed
from sklearn.metrics import adjusted_rand_score


def chpt_to_label(bkps):
    """Return the segment index each sample belongs to.

    Example:
    -------
    >>> chpt_to_label([4, 10])
    array([0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

    """
[... 590 more lines not kept]
```

```
##### 00_preprocessing
-- markdown
# Preprocessing of IMU

In this notebook, we detail how to preprocess IMU data for the DISSeCT pipeline and in particular how to obtain attitude estimate and manipulate the results.

N.B. This data was already offset-subtracted and the recording axes flipped to match our head reference frame convention (x towards the snout, y to the left of the head, z to the top of the head).
-- markdown
## Imports and data loading
-- code
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial.transform import Rotation as R
from cycler import cycler

try:
    from ahrs_cython.filters import EKF
except (ModuleNotFoundError, ImportError):
[... 505 more lines not kept]
```

**Agent**

Code matches what the criteria cite. Now the figures.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p18.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p19.png"
}
```

Result: no output.

**Agent**

Most criteria hold up against the figures. A few need a closer look: the outlier bar in Fig 1C, the modes in Fig 3F, the harmonic in Fig 5C and the points in Fig 2B.

**Agent calls Bash**

```bash
cat > $TMPDIR/z.py <<'E'
import sys; T=sys.argv[1]; sys.path.insert(0,T+'/py')
import pymupdf as f
d=f.open('paper/10.1101-2024.09.20.613901.pdf')
s=72/170
for n,p,b in [('outl',4,(900,1030,1020,1200)),('f3',9,(700,1250,1370,1550)),('f5',13,(470,1020,720,1310)),('f2b',7,(570,180,900,500))]:
    d[p-1].get_pixmap(dpi=700,clip=f.Rect(*[x*s for x in b])).save(f'{T}/fig/{n}.png')
E
python -I $TMPDIR/z.py $TMPDIR
python - <<'E'
import math
P=[(153,42.7),(185,43.5),(177,37),(203,38),(219,40),(223,44.5),(245,46),(257,38.5),(246,37),(232,30),(281,50.5),(284,36),(305,48),(305,39),(316,39.5),(315,35),(291,63),(300,62.3)]
def r(a):
    n=len(a);mx=sum(x for x,_ in a)/n;my=sum(y for _,y in a)/n
    sx=sum((x-mx)**2 for x,_ in a);sy=sum((y-my)**2 for _,y in a)
    return n,round(my,1),round(math.sqrt(sy/(n-1)),1),round(sum((x-mx)*(y-my) for x,y in a)/math.sqrt(sx*sy),3)
print(r(P),r(P[:16]))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

Worth noting: by eye-read points from Fig 2B, the printed mean of 42.8±8.8 comes from all 18 clusters, while r = 0.033 comes from the 16 left after the exception.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/outl.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f3.png"
}
```

Result: no output.

## Prompt

[Image: original 2760x1236, displayed at 2000x896. Multiply coordinates by 1.38 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f2b.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import re,textwrap,yaml
P='claims/fayat-2024.yaml'; t=open(P).read(); old=yaml.safe_load(t)
def crit(t,cid,a,b):
    i=t.index(f'- id: {cid}\n'); j=t.find('\n- id: ',i); j=len(t) if j<0 else j+1
    blk=t[i:j]; k=blk.index('  criterion: ')
    c=re.sub(r'\s+',' ',blk[k+13:]).strip()
    assert c.count(a)==1,(cid,a,c.count(a)); c=c.replace(a,b)
    assert ': ' not in c and ' #' not in c
    w=textwrap.fill('criterion: '+c,100,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
    return t[:i]+blk[:k]+w+'\n'+t[j:]
E=[]
def add(cid,a,b): 
    global t; t=crit(t,cid,a,b)
add('fig1c-outliers-wet-dog-shakes','All outlier segments were examined','The rightmost bar of Fig 1C disagrees with the Methods; read from the figure, it shows about 8% long immobility, 9% vigorous movements and 82% wet dog shakes. The Methods percentages are the expected values; a match to the bar instead is reported and counts as partially reproduced. All outlier segments were examined')
add('fig2b-constant-rotation-angle','both are readings, with 16 favored by the exception stated in the sentence.','both are readings. Points read by eye from Fig 2B give 42.8 with an SD of 8.7 over the 18 clusters (40.3 and 5.3 over the 16), and r of about 0.02 over the 16 (0.27 over the 18), so the printed mean fits all 18 and the printed r fits the 16. The test of absence is therefore judged on the 16, and the mean may match under either reading.')
log=' The legend says log-magnitude, while the axes of the figure run from 0 on a linear scale; readings, the average of the magnitudes or of their logarithms.'
for c in ['fig3c-rapid-locomotion-step-rhythm','fig3d-sniffing-locomotion-10hz','fig5c-body-licking-4hz']:
    add(c,'(Fig 3C legend).','(Fig 3C legend).'+log)
add('fig3f-roll-bimodal-in-rapid-locomotion','Partially reproduced when the modes','Fig 3F draws the modes near -4 and 8 degrees, so its left mode lies just outside the range in the text; modes within 1 degree of the drawn ones also count as reproduced, and the notes say which source they match. Partially reproduced when the modes')
for c in ['fig7c-susm-similar-before-ldopa','fig7c-susm-falls-after-ldopa','fig7d-rotations-track-susm','fig7e-pre-treatment-susm-predicts-rotations']:
    add(c,'trained on the other three (Methods, Score under a sham model).','trained on the other three, and PD mice, before and under L-DOPA, with the single model trained on all sham mice (Methods, Score under a sham model).')
add('fig7c-susm-falls-after-ldopa','The bins with asterisks','The value before injection in the paired test is taken as the bin from 10 to 0 min before it, the only bin before injection in these sessions. The bins with asterisks')
add('s2-cpd-beats-fixed-windows','Reproduced when the change-point strategy','The two excluded shares check the ablation and are reported against their tolerances; the comparison of likelihoods decides the outcome. Reproduced when the change-point strategy')
t=t.replace('''# eight sniffing clusters, r and p of Fig 7D and p of Fig 7E, and the direction in Fig 7C, left.
''','''# eight sniffing clusters, r and p of Fig 7D and p of Fig 7E, and the direction in Fig 7C, left.
# Added at the check: the outlier percentages (Methods against Fig 1C) and the left roll mode (text
# against Fig 3F). The text also cites Fig 6D2 for rearing and locomotion and 6D3 for lifting the head;
# the figure draws them the other way round.
''')
t=t.rstrip('\n')+'''
- id: s12g-category-purity
  statement: At the level of behavioral categories, DISSeCT has purity scores comparable to or higher
    than those of Keypoint-MoSeq for idle, grooming and orienting.
  source: Results, Comparison with video-based behavioral analysis, paragraph 2; S12G Fig
  quote: with DISSeCT achieving comparable or higher scores than KpMS for the “idle”, “grooming”, and
    “orienting” categories (S12G Fig)
  depends_on:
  - cluster-identity-link
  - s12b-kpms-fewer-syllables
  criterion: Each category takes the clusters or syllables whose dominant label among their top 100
    is that category, and its purity is computed on the pooled labels of these segments or instances,
    from the top 100 per cluster or syllable and from the random selection (S12G legend). Reproduced
    when, for all three categories and in both selections, DISSeCT is higher or lower by no more than
    10%, the deviation drawn in S12E; partially when this holds for two categories or one selection.
    Comparable has no value in the paper, so the 10% is an assumption. Needs the observer's labels of
    clusters and syllables, or the videos.
- id: s12-category-granularity
  statement: DISSeCT divides idle, grooming, rearing and orienting into more clusters than Keypoint-MoSeq
    has syllables for them, while Keypoint-MoSeq finds more locomotion syllables.
  source: Results, Comparison with video-based behavioral analysis, paragraph 2; S12C and S12D Fig
  quote: DISSeCT subdivided the “idle”, “grooming”, “rearing”, and “orienting” categories into more
    clusters, whereas KpMS identified a greater number of “locomotion” syllables
  depends_on:
  - cluster-identity-link
  - s12b-kpms-fewer-syllables
  criterion: The category of a cluster or syllable is the dominant label among its top 100 segments
    or instances (S12G legend), for syllables above 5% of the recording time (Methods, Inspection and
    labeling). S6 Table gives 3 idle, 14 grooming, 12 rearing, 12 orienting and 4 locomotion clusters;
    the text gives no counts of syllables. Reproduced when DISSeCT has more in the first four categories
    and fewer in locomotion, partially when locomotion and at least two of the four hold. Needs the
    observer's labels of the syllables, or the videos.
'''
t+='''checks:
- date: '2026-12-22'
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
'''
L=['fig1c-outliers-wet-dog-shakes, criterion, added that the outlier bar of Fig 1C (about 8% immobility and 9% vigorous, read by eye) disagrees with the 17% and 21% of the Methods, and how a match to the bar is judged.',
'fig2b-constant-rotation-angle, criterion, the file favored 16 clusters for both numbers; points read by eye from Fig 2B show the mean of 42.8 fits all 18 and r = 0.033 fits the 16, so the test of absence is judged on the 16.',
'fig3c-rapid-locomotion-step-rhythm, fig3d-sniffing-locomotion-10hz and fig5c-body-licking-4hz, criterion, the legend says log-magnitude and the file did not; both averages are now readings because the drawn axes look linear.',
'fig3f-roll-bimodal-in-rapid-locomotion, criterion, Fig 3F draws the left mode near -4 degrees, outside the 5 to 10 of the text, so the paper\'s own figure would have failed; modes at the drawn places now count too. The 1 degree margin is the checker\'s.',
'fig7c-susm-similar-before-ldopa, fig7c-susm-falls-after-ldopa, fig7d-rotations-track-susm and fig7e-pre-treatment-susm-predicts-rotations, criterion, added that PD mice are scored with the single model trained on all sham mice (Methods, Score under a sham model); only the scoring of sham mice was given.',
'fig7c-susm-falls-after-ldopa, criterion, named the bin that serves as the value before injection, which was left unsaid.',
's2-cpd-beats-fixed-windows, criterion, said what the two expected shares are for, as the rule for the outcome did not use them.',
's12g-category-purity and s12-category-granularity, new claims, two comparisons with Keypoint-MoSeq stated in the Results had no claim.',
'Header, added the inconsistencies found at the check.',
'Checker message on fig7d-rotations-track-susm, confirmed by reading; the text prints p = 9.0×10–5 and the checker looks for 9×10-5.',
'Not settled, S1 to S14 Figs and S1 and S2 Data were not supplied, so claims on them were checked against legends and text only.',
'Not settled, which outlier percentages are right (Methods or Fig 1C), whether seven or eight clusters have a high sniffing score, and the direction of the small SUSM difference before L-DOPA (text against Fig 7C).',
'Not settled, whether data_example in the code release covers all recordings; it was not opened, and the claims on numbered clusters rest on it.']
for l in L:
    assert ': ' not in l
    t+=textwrap.fill('- '+l,100,initial_indent='  ',subsequent_indent='    ',break_on_hyphens=False)+'\n'
open(P,'w').write(t)
new=yaml.safe_load(t); o={c['id']:c for c in old['claims']}
for c in new['claims']:
    if c!=o.get(c['id']): print(c['id'],[k for k in c if c[k]!=o.get(c['id'],{}).get(k)])
E
python $TMPDIR/edit.py; python tools/claims_check.py claims/fayat-2024.yaml paper/10.1101-2024.09.20.613901.txt; grep -n -i "\brather\b\|—" claims/fayat-2024.yaml; git diff --stat; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked `claims/fayat-2024.yaml` against the paper, corrected it, and marked it **ready for an attempt**.

**Checker result:** `56 claims, 55 quotes, 11 statistical values, 1 problems` (exit code 1). The one problem is a false alarm. The checker looks for `9×10-5` in `fig7d-rotations-track-susm`, but the paper prints "p = 9.0×10–5", which I confirmed by reading.

I compared the claims with the text, the supplement, Figs 1 to 8 and the released code. I did not open the dataset's data or the code's `data_example` files. Values read from figures are by eye.

**Changes to criteria** (no ids, statements, quotes or expected values changed)
- **`fig1c-outliers-wet-dog-shakes`**: the Methods give 17% immobility and 21% vigorous movements, but the bar in Fig 1C shows about 8% and 9%. The conflict is now stated, and a match to the bar counts as partial.
- **`fig2b-constant-rotation-angle`**: the file favored 16 clusters for both numbers. Points read from Fig 2B show the mean of 42.8 fits all 18, and r = 0.033 fits the 16. The test is now judged on the 16.
- **`fig3c-rapid-locomotion-step-rhythm`, `fig3d-sniffing-locomotion-10hz`, `fig5c-body-licking-4hz`**: the legend says log-magnitude, but the axes look linear. Both are now readings.
- **`fig3f-roll-bimodal-in-rapid-locomotion`**: Fig 3F draws the left mode near -4 degrees, outside the text's 5 to 10. Modes at the drawn positions now also count, within a 1 degree margin that is my choice.
- **The four claims using the score under the sham model (SUSM)**: I added that PD mice are scored with the single model trained on all sham mice.
- **`fig7c-susm-falls-after-ldopa`**: it now also names the bin used as the value before injection.
- **`s2-cpd-beats-fixed-windows`**: the two excluded shares are now described as checks; the likelihood comparison decides the outcome.

**New claims:** `s12g-category-purity` and `s12-category-granularity` cover two comparisons with Keypoint-MoSeq that the Results state and no claim covered. The 10% margin for "comparable" in the first is marked as an assumption.

**Still open**
- S1 to S14 Figs and S1 and S2 Data were not supplied, so claims on them were checked only against legends and text.
- The paper contradicts itself on three points:
  - the outlier percentages;
  - whether seven or eight clusters have a high sniffing score;
  - the direction of the small SUSM difference before L-DOPA.
- Claims on numbered clusters depend on `data_example` covering all recordings, which is unknown.
- Several claims need the observer's labels or the videos.

Nothing was committed or pushed.

## End of run

33 turns, 3 minutes, $2.15 at API prices, result: success.
