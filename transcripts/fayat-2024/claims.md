# fayat-2024 · claims · run 50969274723

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la . paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1,400p' tools/claims_check.py; git status --short | head; ls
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

[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '43,198p' docs/protocol.md; ls -la paper; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls claims | head -80; grep -rl "8ATR" --include=* targets papers queue questions 2>/dev/null | head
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
[... 416 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "limit": 1000,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "offset": 1001,
 "limit": 1000,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.20.613901.txt",
 "offset": 2001,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/ebrains-8atr-v87.yaml; ls papers papers/datasets | grep -i fayat; cat papers/datasets/fayat-2024.yaml; cd paper; for i in 1 2 3 4 5 6 7; do echo "=== $i"; pdftotext -layout 10.1101-2024.09.20.613901.supp$i.pdf - | head -150; done
```

```
# Whether each paper EBRAINS:8atr-v87 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: 8atr-v87
date: '2026-12-22'
papers:
- doi: 10.1101/2024.09.20.613901
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: false
    names_this: true
    names_others:
    - Zenodo:17077913
    - Zenodo:17077911
  verdict: partial
  by: agent
  reason: The dataset holds the paper's rat recordings (head inertial signals and 3D pose from four Long-Evans rats), on which the pipeline's development, validation and comparison with Keypoint-MoSeq rest. The archive metadata describe no recordings from the sixteen mice behind the Parkinson's disease and levodopa findings (Figs 7 and 8), and the paper names no other deposit for them. The stored text is the published version (PLoS Biology, 10.1371/journal.pbio.3003431), which carries a new title; the Zenodo records it names are software.
  evidence:
[... 34 more lines not kept]
```

**Agent**

The full text, Methods and supplements are here. Next, the code.

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/code; cd $TMPDIR/code; for i in 17077913 17077911; do curl -sSL -m 60 https://zenodo.org/api/records/$i | python3 -I -c "
import json,sys
d=json.load(sys.stdin);print(d['metadata']['title'],d['metadata'].get('version'),d['metadata'].get('related_identifiers'),d['doi']);print(d['metadata'].get('description','')[:1500])
for f in d['files']:print(f['key'],f['size'],f['links']['self'])"; done; pwd
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; curl -sSL -m 900 -o d.zip https://zenodo.org/api/records/17077913/files/rfayat/DISSeCT-v0.0.1.zip/content; ls -l d.zip; unzip -z d.zip | head -3; unzip -l d.zip | awk '{print $1,$4}' | head -200; git ls-remote https://github.com/rfayat/DISSeCT | head
```

Result: the fetched text is not kept.

**Agent**

I'll extract only the code and notebooks, not `data_example/`, which holds recordings. I'll read the notebook sources without their outputs.

**Agent calls Bash**

```bash
cd $TMPDIR/code; mkdir -p x; unzip -q -o d.zip '*/README.md' '*/dissect/*' '*/notebooks/*' '*/dissect_env.yml' -d x; cd x/rfayat*; cat README.md dissect/angles.py dissect/changepoint_detection.py dissect/data_loading.py dissect/utils.py dissect/time_frequency.py dissect/imu_feature_extraction.py; grep -iE "ruptures|scikit|umap|numpy|scipy|hmm|r-|python=" dissect_env.yml
```

````
# DISSeCT
Decomposition of Inertial Sequences by Segmentation and Clustering in Tandem.

Companion code for [Fayat et al. 2024. (preprint)](https://www.biorxiv.org/content/10.1101/2024.09.20.613901v1), doi:[10.1101/2024.09.20.613901](https://doi.org/10.1101/2024.09.20.613901). If you use parts of this code in a scientific publication, please be kind enough to include a citation of the original paper.

## Installation

### Basic installation
Create a virtual environment and install the requirements using conda:
```bash
$ conda env create -f dissect_env.yml
```

Alternatively you can create the environment as follows:
```bash
$ conda create -c conda-forge --name dissect python=3.7.6 cython=0.29.17 ipython=7.13.0 ipykernel=5.1.4 jupyter=1.0.0 matplotlib=3.1.3 notebook=6.0.3 numpy=1.21.5 pandas=1.3.5 scikit-learn=0.23.2 scipy=1.7.3 seaborn=0.12.2 umap-learn=0.5.2
$ conda activate dissect
$ pip install ahrs==0.3.0 distinctipy==1.2.2 ruptures==1.1.6 ssqueezepy==0.6.3
```

[... 772 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code/x/rfayat*/notebooks; python3 -I -c "
import json,sys
for f in sys.argv[1:]:
    print('#### '+f)
    for c in json.load(open(f))['cells']: print('['+c['cell_type']+']');print(''.join(c['source'])[:5000])
" 0*.ipynb
```

```
#### 00_preprocessing.ipynb
[markdown]
# Preprocessing of IMU

In this notebook, we detail how to preprocess IMU data for the DISSeCT pipeline and in particular how to obtain attitude estimate and manipulate the results.

N.B. This data was already offset-subtracted and the recording axes flipped to match our head reference frame convention (x towards the snout, y to the left of the head, z to the top of the head).
[markdown]
## Imports and data loading
[code]
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial.transform import Rotation as R
from cycler import cycler

try:
    from ahrs_cython.filters import EKF
except (ModuleNotFoundError, ImportError):
[... 677 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "import fitz" 2>&1 || pip install -q --target $TMPDIR/py pymupdf 2>&1 | tail -1
cat > $TMPDIR/r.py <<'E'
import sys,os
sys.path.insert(0,os.environ['TMPDIR']+'/py')
import fitz
d=fitz.open('paper/10.1101-2024.09.20.613901.pdf')
for p in (4,7,9,11,13,15,18,19):
    d[p-1].get_pixmap(dpi=130).save(f"{os.environ['TMPDIR']}/p{p}.png")
E
python3 $TMPDIR/r.py; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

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
 "file_path": "/tmp/claude-1001/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p11.png"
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

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p18.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p19.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/r2.py <<'E'
import sys,os
sys.path.insert(0,os.environ['TMPDIR']+'/py')
import fitz
d=fitz.open('paper/10.1101-2024.09.20.613901.pdf')
p=d[28]; r=p.rect
p.get_pixmap(dpi=170,clip=fitz.Rect(150,r.height*.12,r.width,r.height*.62)).save(os.environ['TMPDIR']+'/eq.png')
E
python3 $TMPDIR/r2.py 2>/dev/null; grep -l "with_inputs" claims/*.yaml | wc -l; grep -h -A12 "kind: link" claims/*.yaml | grep -A3 "data: with_inputs" | head; grep -c "" schemas/claims.schema.json; ls claims | grep fayat
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/eq.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml, sys
L='cluster-identity-link'
C=[]
def c(id, statement, source, quote=None, **k):
    d={'id':id}
    for x in ('kind',):
        if x in k: d[x]=k.pop(x)
    d['statement']=statement; d['source']=source
    if quote: d['quote']=quote
    for x in ('inferred','statistics','data','where','depends_on','expected','criterion'):
        if x in k: d[x]=k.pop(x)
    assert not k,k
    C.append(d)
def e(q,v,t,u=None):
    d={'quantity':q,'value':v,'tolerance':t}
    if u: d['unit']=u
    return d
IDC=("Clusters and their categories are those of cluster-identity-link (S6 Table for the category of each "
     "cluster). ")

c(L,"The segments and the 48 clusters computed from the dataset's rat recordings are those of the paper, so that "
 "the cluster numbers and behavioral categories of Fig 1C and S6 Table can be given to them.",
 "S6 Table; Fig 1C; code (DISSeCT v0.0.1), notebooks 02_features and 03_clustering and data_example",
 kind='link', data='with_inputs',
 criterion="A check added by the registry, not a finding. GMM component numbers are arbitrary, so any claim on a "
 "numbered or named cluster needs this link. The code release holds data_example/features.pickle and "
 "summary_table.pickle; notebook 03_clustering describes the first as the pre-computed features, one row per segment, "
 "with a window ID of the form YYYYMMDD_session-animal-block-iloc_start-iloc_end, and builds the second as posterior "
 "probabilities, outlier flag, cluster and UMAP coordinates per segment. The reader has not opened either. Part 1, "
 "segments are matched to the dataset's recordings by the date, session, animal and block in the window ID, and "
 "the features duration and mean aG recomputed on the matched samples agree with the deposited ones. Part 2, the "
 "share of segments and of recording time of each deposited cluster number agrees with S6 Table to its printed "
 "precision (0.1 percentage points) for the 45 clusters it lists; 31, 35 and 36 are the sparse clusters (Fig 1C). "
 "Reproduced when both parts hold for all recordings and clusters, partially when they hold for most. Clusters of a "
 "model refitted here are named by the deposited cluster with which they share the most segment time. The "
 "dependent claims are then judged under two readings, (a) the deposited assignment applied to the dataset's signals and "
 "(b) the refitted model with clusters so named; the paper's own result is (a).")

c('segmentation-durations',"Change-point detection parses 8 h 38 min of rat IMU recordings at 300 Hz into 44 322 segments with a "
 "median duration of 377 ms, a mean of 701 ms and quartiles of 203 and 820 ms.",
 "Results, Pipeline architecture, paragraph 2; Methods, Change-point detection",
 "Using this methodology, our dataset, totaling 8 h and 38 min of IMU recordings sampled at 300 Hz, was parsed into 44 322 "
 "segments (median duration: 377 ms, average duration: 701 ms, q25 = 203ms, q75 = 820ms)",
 expected=[e('total duration of the rat IMU recordings',518,51.8,'min'),e('number of segments',44322,4432),
  e('median segment duration',377,37.7,'ms'),e('mean segment duration',701,70.1,'ms'),
  e('25th percentile of segment duration',203,20.3,'ms'),e('75th percentile of segment duration',820,82,'ms')],
 criterion="Reproduced when every value is within tolerance, partially when the median and the number of segments are. "
 "Gravitational acceleration from the extended Kalman filter with varacc 0.002 and vargyr 0.75 (Methods, Estimation of head "
 "tilt; frame ENU in the code). Then PELT with a Gaussian kernel on z-scored aG and angular velocity, penalty 14 "
 "(Methods), minimum segment 10 samples, on 1 min blocks run independently (S1 Text 1.1 and 1.2). In the code "
 "(changepoint_detection.py) the end of a block is not itself a change point. Kernel bandwidth, S1 Text 1.1 names the "
 "median heuristic on a subset of 10,000; the code uses the inverse of the median squared distance between 10,000 random "
 "samples, which is followed, and the formula as printed in S1 Text (inverse median inner product) is a variant. Open, "
 "the code's notebook 01 says the mean, the SD and the bandwidth were computed on one recording and used for all, "
 "and nothing says which recording. Readings, (a) each recording in turn as the reference, (b) values computed on all "
 "recordings pooled.")

c('pca-30-components',"Cross-validation gives 30 principal components as the best dimension for the 240 standardized segment features.",
 "Results, Pipeline architecture, paragraph 3; S4A Fig",
 "standardized feature data were subjected to principal component analysis, retaining the first 30 principal components (PCs) as "
 "determined optimally by cross-validation",
 depends_on=['segmentation-durations'],
 expected=[e('number of principal components',30,3)],
 criterion="Features as in S1 Text section 2 (240 per segment), outliers removed and features z-scored (Methods, "
 "Gaussian mixture model clustering). The number is the minimum of the cross-validation error from estim_ncp of FactoMineR "
 "(S1 Text 3.1). Open, the arguments given to estim_ncp (largest number of components tried, method) are not stated; the "
 "readings are its two methods, generalized cross-validation (the default) and smooth. The wavelet features were "
 "computed with the R package WaveletComp (S1 Text 2.7); the code's Python version is said there to differ slightly.")

c('gmm-48-clusters',"The Bayesian information criterion selects a Gaussian mixture of 48 components with full covariance matrices for the rat segments.",
 "Results, Pipeline architecture, paragraph 3; Methods, Gaussian mixture model clustering; S4B Fig",
 "considering a grid over the number of clusters and computing BIC for each GMM fit [76], we obtained 48 mixture components",
 depends_on=['segmentation-durations'],
 expected=[e('number of mixture components',48,4.8)],
 criterion="Reproduced when the BIC is best for full covariance and at a number of components within tolerance. Outlier "
 "segments excluded, features z-scored, first 30 PCs, scikit-learn GaussianMixture, k-means initialization, 5 to 100 "
 "components, covariance full, diagonal, tied and spherical, ten initializations per setting (Methods; S1 Text 4.2 and 4.3). "
 "BIC as in S1 Text equation 3 (larger is better; scikit-learn returns the opposite sign), the best of the ten fits "
 "taken at each setting (S4B legend). Open, the step of the grid is not stated; every integer is the plain reading, and "
 "a coarser grid is only acceptable if refined to every integer around its optimum. The code fits only the final model "
 "(48 components, random state 48).")

c('outlier-segments-share',"Outlier removal excludes 1.7% of the rat segments, 3.7% of the recording time.",
 "Methods, Segment clustering, Outlier removal",
 "This curation procedure resulted in the exclusion of 1.7% of all segments, representing 3.7% of the total recording duration.",
 depends_on=['segmentation-durations'],
 expected=[e('share of segments excluded',1.7,.17,'%'),e('share of recording duration excluded',3.7,.37,'%')],
 criterion="A segment is an outlier when any feature, after subtracting the median and dividing by the interquartile range, "
 "exceeds 35 in absolute value; segments immediately before and after wet dog shakes are excluded too (Methods). The "
 "Methods do not give the rule that marks a shake; the code (notebook 03) uses an outlier with mean gyroscope norm above 600, "
 "gyroscope energy (sum of the norm) above 20000 and duration below 1 s, and is followed. Both values must be within "
 "tolerance for reproduced, one for partially reproduced.")

c('fig1c-outliers-wet-dog-shakes',"The outlier segments are long immobility (17%), vigorous movements (21%) and, for the most part, wet dog shakes.",
 "Methods, Segment clustering, Outlier removal; Fig 1C, rightmost bar; Results, Comparison with video-based behavioral analysis, paragraph 4",
 "These outliers consisted of extended periods of immobility (17%) and high magnitude events corresponding either to vigorous movements "
 "(21%, typically > 1g of non-gravitational acceleration and > 500○/s of angular speed) or to wet dog shakes",
 depends_on=['outlier-segments-share'],
 expected=[e('outliers that are extended immobility',17,1.7,'%'),e('outliers that are vigorous movements',21,2.1,'%')],
 criterion="Reproduced when both values are within tolerance and wet dog shakes are the largest class, partially when only the last holds. "
 "All outlier segments were examined on video (Fig 1C legend). Without video, the classes are taken from the kinematic "
 "descriptions in the Methods, shakes with the norms of anG and angular velocity exceeding 2 g and 1000 degrees/s, "
 "vigorous movements above 1 g and 500 degrees/s, the rest immobility; the outcome then rests on that substitution. Open, "
 "whether the percentages count the neighbors of shakes (readings, counted or left out), and whether the norms "
 "are the segment's maximum or mean (both are readings).")

c('sparse-clusters-share',"The three clusters with the most dispersed mixture components hold 2.1% of the segments and 1.0% of the recording time.",
 "Methods, Segment clustering, Sparse clusters; S7A Fig",
 "Clusters associated with the three mixtures exhibiting the highest trace values were considered as sparse clusters (S7A Fig). "
 "Collectively, these clusters accounted for 2.1% of the total number of segments and for 1.0% of the total recording duration.",
 data='with_inputs',depends_on=[L],
 expected=[e('share of segments in the three sparse clusters',2.1,.21,'%'),e('share of recording duration in the three sparse clusters',1.0,.1,'%')],
 criterion="The three clusters with the largest trace of the component's covariance matrix in the space of 30 PCs (Methods). "
 "Fig 1C numbers them 31, 35 and 36. Both values within tolerance for reproduced, one for partially reproduced.")

c('s2-cpd-beats-fixed-windows',"With immobility removed, mixture models explain segments from change-point detection better than fixed 700 ms windows; "
 "with immobility kept, the fixed windows have the higher log-likelihood.",
 "Results, Pipeline architecture, paragraph 4; S2D and S2E Fig",
 "After ablating periods of immobility prior to modeling (see Methods), the CPD-based strategy significantly outperformed the "
 "fixed-length approach (S2D and S2E Fig)",
 depends_on=['segmentation-durations'],
 expected=[e('fixed windows excluded as immobility',7.3,.73,'%'),e('change-point segments removed to match the excluded duration',2.05,.205,'%')],
 criterion="Non-overlapping windows of 210 samples against change-point segments, the same feature extraction, PCA and mixture "
 "modeling with the hyperparameters of the main analysis (30 PCs, full covariance), ten independent fits per number of "
 "components (Results; Methods, Ablation of immobility periods). Windows are immobile when the SD of the gyroscope norm is "
 "below 12 degrees/s; segments are removed in increasing order of that SD until their total duration matches (2255 s in the "
 "paper). Measure, the average log-likelihood per segment, best of the ten fits (S2E legend). No test is named "
 "for significantly; the legend shows only the range over the ten fits, so better means non-overlapping "
 "ranges. Reproduced when the change-point strategy is better after ablation and the fixed windows are better before it, "
 "partially when only the first holds. Open, the numbers of components tried, with readings 48 (the value of the main "
 "analysis) and the grid 5 to 100 of the Methods, where the ordering must hold at most values; and whether outlier "
 "segments were removed first, with both readings.")

c('s3-gaussian-kernel-isolates-shakes',"Gaussian kernel change-point detection isolates wet dog shakes more accurately than detection with a linear kernel.",
 "Results, Pipeline architecture, paragraph 2; S3C and S3D Fig; S5 Fig",
 "this method outperformed a more traditional linear-kernel-based CPD approach in accurately isolating wet dog shake events (S3 and S5 Figs)",
 depends_on=['outlier-segments-share'],
 criterion="S3 legend, linear kernel on the z-scored short-time Fourier transform of the gyroscope (DPSS window of 1 s, "
 "half-bandwidth 125 ms as printed, frequencies up to 30 Hz) against the Gaussian kernel on the z-scored gyroscope signals. "
 "The paper shows one example recording, does not say which, and gives no measure of accurate isolation, nor the "
 "penalties used in the example. Readings for the event, (a) one example shake, (b) every shake found by the code's rule. "
 "Reading for the penalties, those giving both methods the same average segment duration (S3A). Reproduced when, for the "
 "events used, the Gaussian segmentation places its boundaries closer to the start and end of the high-amplitude 16 to 20 Hz "
 "oscillation (Methods, Outlier removal) than the linear one. That measure is not the paper's, and an outcome resting "
 "on it is marked as an assumption.")

c('s2c-parallel-cpd-equivalent',"Running change-point detection in parallel on windows of at least 5 minutes gives nearly the same segmentation as running it on a full 30-minute recording.",
 "S2C Fig legend",
 "parallel CPD, which is computationally faster, produces nearly identical segmentations to the fullrecording approach when window sizes are at least 5 minutes",
 criterion="Adjusted Rand index between the sample labels of the two segmentations of a 30-minute recording, windows "
 "non-overlapping (S2C legend; randindex_adjusted in the code), other settings as in segmentation-durations. Nearly "
 "identical is not given a value in the text, and the figure was not supplied, so the index is reported for windows of 1 min and "
 "5 min and above, and an index near 1 from 5 min on supports the claim. Open, which recording was used; each 30-minute stretch is a reading.")

c('fig1f-cluster-purity',"Every non-sparse cluster has a purity score of at least 0.5 and two-thirds of them have scores above 0.8.",
 "Results, Primary behavioral categories, paragraph 1; Fig 1C and 1F; S6 Table",
 "With the exception of three sparse clusters, ... all clusters exhibited a purity score of at least 0.5 (with two-thirds of them displaying scores above 0.8, Fig 1F)",
 depends_on=[L],
 expected=[e('share of clusters with purity above 0.8',.667,.067)],
 criterion="Purity is the share of the 100 inspected video snippets, those with the highest posterior probability for the "
 "cluster, given its most frequent category; snippets of at least 7 video frames, non-outlier, within video chunks "
 "(Methods, Inspection and labeling). Reproduced when the share is within tolerance and the lowest purity is at least 0.5. The "
 "test needs the observer's label of each snippet or the videos. Recomputing the share from the purities printed in S6 "
 "Table only checks the paper's arithmetic and is not a test. Open, whether the share is out of 45 or 48 clusters; the text's "
 "exception favors 45, and both are readings.")

c('fig1c-categories-split',"Each main behavioral category is divided into several clusters, with at least 12 each for orienting, rearing and grooming.",
 "Results, Primary behavioral categories, paragraph 1; Fig 1C; S6 Table",
 "each behavioral category was subdivided into several clusters, with three of them (“orienting”, “rearing”, and “grooming”) comprising no fewer than 12 clusters each (Fig 1C)",
 depends_on=[L],
 criterion="The category of a cluster is the most frequent label among its 100 most representative snippets (Methods, Inspection "
 "and labeling). S6 Table lists 12 orienting, 12 rearing, 14 grooming, 4 locomotion and 3 idle clusters. Reproduced when "
 "orienting, rearing and grooming have at least 12 clusters each and the other two more than one. As for fig1f-cluster-purity, a "
 "test needs the snippet labels or the videos; counting rows of S6 Table is not one.")

c('fig1d-category-shares',"Locomotion and idle clusters hold 18% of the segments and 36% of the recording time, and the 14 grooming clusters 19% and 23%.",
 "Results, Locomotion splits into different regimes, paragraph 1, and The main types of grooming activities, paragraph 1; Fig 1D",
 "the “locomotion” and “idle” categories, which accounted for 18% of all segments and 36% of the total recording duration ... the 14 clusters "
 "assigned to the “grooming” category during segment inspection (Fig 1C), which accounted for 19% of all segments and 23% of the total recording duration",
 data='with_inputs',depends_on=[L],
 expected=[e('locomotion and idle, share of segments',18,1.8,'%'),e('locomotion and idle, share of duration',36,3.6,'%'),
  e('grooming, share of segments',19,1.9,'%'),e('grooming, share of duration',23,2.3,'%')],
 criterion=IDC+"Shares are of all segments and of the total recording time (Fig 1D legend). Reproduced when all four are within tolerance, partially when at least two are.")

c('s12c-random-selection-purity',"Purity tends to fall when snippets are drawn at random instead of taken nearest the mixture centers, yet 19 of the 45 non-sparse clusters keep a similar purity.",
 "Results, Primary behavioral categories, paragraph 1; S12C and S12E Fig",
 "Purity scores tended to decrease when labeling was performed on randomly-selected segments (S12C Fig) ... A significant fraction of clusters (19 out of the 45 "
 "non-sparse clusters), however, displayed similar purity scores irrespective of the segment selection method (S12E Fig)",
 depends_on=[L],
 expected=[e('clusters with similar purity under both selections',19,1.9)],
 criterion="Similar means within 10% between the two selections, the dashed lines of S12E (legend). The random sample is 10% of the "
 "eligible segments (Methods). Reproduced when the count is within tolerance and purity is lower in the random sample for most "
 "clusters. Needs the observer's labels of both samples or the videos.")

NAS=("Net angular speed is the net head angular displacement from segment start to finish divided by its duration (Results), and a cluster's value "
 "is the median over its segments (Fig 2A legend). ")
c('fig2a-rapid-rotation-clusters',"The per-cluster net angular speed is bimodal with a cutoff near 150 degrees/s. The upper half holds 18 clusters of brief (179 ms) "
 "head rotations, 37% of the segments and 11% of the recording time.",
 "Results, Identification of clusters mapping rapid changes in head orientation, paragraph 1; Fig 2A",
 "exhibited a bimodal pattern, with a cutoff of about 150○/s (Fig 2A). The upper half of this distribution contained 18 clusters representing brief "
 "(179±45ms) head rotations associated with the “orienting”, “rearing”, and “grooming” categories (Fig 2A and 2B), and accounting for 37% of all segments (11% of total recording duration)",
 data='with_inputs',depends_on=[L],
 expected=[e('clusters above 150 degrees/s',18,1.8),e('duration of the segments of these clusters',179,45,'ms'),
  e('share of segments in these clusters',37,3.7,'%'),e('share of recording duration in these clusters',11,1.1,'%')],
 criterion=NAS+"Open, which angle is meant. Readings, (a) the angle between the first and last 3D heading (S1 Text 2.5; azimuth3d_speed in the "
 "code), (b) the angle of the full rotation between the first and last head orientation. The change in head tilt alone is excluded, as Fig 2 "
 "includes pure azimuthal turns. The duration's 45 ms, used as tolerance, may be a spread over clusters or over segments; both means are "
 "computed. Bimodality has no test in the paper and is read on a histogram of the clusters with the 25 degrees/s bins of Fig 2A, "
 "as a trough near 150. Reproduced when all four values are within tolerance under one reading and there is such a trough, "
 "partially when at least two values are.")

c('fig2b-constant-rotation-angle',"The rapid rotations have net angles of 30 to 50 degrees (mean 42.8), whatever their net angular speed, except in the rearing termination phase.",
 "Results, Identification of clusters mapping rapid changes in head orientation, paragraph 1; Fig 2B",
 "With the exception of the rearing termination phase, all these clusters corresponded to rotations of 30–50° (mean: 42.8±8.8°, Fig 2B), regardless of the net angular speed (r = 0.033, p = 0.90).",
 statistics=[{'about':'net rotation angle against net angular speed, per cluster','test':'correlation','statistic':'r = 0.033','p':.9,'n':'clusters above 150 degrees/s, 18 or 16 without the two rearing termination clusters'}],
 data='with_inputs',depends_on=['fig2a-rapid-rotation-clusters'],
 expected=[e('mean net rotation angle over the clusters',42.8,8.8,'degrees')],
 criterion="A claim of absence for the correlation. "+NAS+"The angle is that of the reading used in fig2a-rapid-rotation-clusters. Reproduced when the "
 "correlation over the clusters above 150 degrees/s has p of 0.05 or more and the mean is within tolerance (the paper's 8.8); not reproduced when "
 "the correlation is significant. The correlation is not named; r is taken as Pearson's. Open, whether r and the mean are over all 18 "
 "clusters or the 16 left without the two rearing termination clusters circled in Fig 2B; both are readings, with 16 "
 "favored by the exception stated in the sentence. The number of clusters between 27 and 55 degrees (the range widened by 10%) is reported.")

c('fig2b-duration-falls-with-speed',"Among the rapid rotation clusters, average segment duration decreases as net angular speed increases (r = -0.86).",
 "Results, Identification of clusters mapping rapid changes in head orientation, paragraph 1",
 "the average segment duration decreased as a function of the average net angular speed (r = –0.86,p = 1.6×10–5)",
 statistics=[{'test':'correlation','statistic':'r = -0.86','p':1.6e-5,'n':'clusters above 150 degrees/s; the count is not stated'}],
 data='with_inputs',depends_on=['fig2a-rapid-rotation-clusters'],
 expected=[e('correlation between average duration and net angular speed',-.86,.086)],
 criterion="Pearson correlation (the paper prints r and names no type) across the clusters above 150 degrees/s, between average segment duration and net "
 "angular speed. Open, 18 clusters or the 16 without the rearing termination phase; the printed p fits r = -0.86 with 16 points better "
 "than with 18. Reproduced when r is within tolerance and p < 0.05 under one reading, partially when r is negative and significant only.")

c('fig2c-pitch-separates-categories',"Rapid rotations separate by head pitch: grooming ones occur with the head below -45 degrees and little change in azimuth, rearing ones above 0, and orienting ones mostly in between.".replace('pitch: ','pitch. ').replace('pitch. grooming','pitch. Grooming'),
 "Results, Identification of clusters mapping rapid changes in head orientation, paragraph 2; Fig 2C",
 "Grooming-associated rotations, ... occurred with the head pitched downward (< –45°) and showed limited change in azimuth. Rearing-associated rotations, ... "
 "took place with the head pitched upward (> 0°). “Orienting” movements predominantly fell within an intermediate range of pitch angles",
 data='with_inputs',depends_on=['fig2a-rapid-rotation-clusters'],
 criterion=IDC+"For the clusters above 150 degrees/s, the median over segments of the per-segment pitch (von Mises-Fisher centroid of aG, pitch = -arctan2(-mu_x, "
 "sqrt(mu_y^2 + mu_z^2)); Methods, Ad hoc metrics) and of the net azimuthal speed (S1 Text 2.4). Reproduced when all grooming clusters are below -45, "
 "all rearing clusters above 0, most orienting clusters between, and the grooming clusters have smaller absolute azimuthal speeds than "
 "the median orienting cluster (limited has no value in the paper). Partially reproduced when the order grooming, orienting, rearing "
 "holds for the category medians only.")

SP=("Open, how speed is computed from the 30 Hz tail base positions (differencing, smoothing) is not stated; readings, (a) frame-to-frame horizontal displacement times "
 "the frame rate with no further smoothing, as positions are already median filtered (S2 Table), (b) the same smoothed as the angular speed is (Gaussian, 100 ms).")
c('fig3a-fastest-clusters',"Three locomotion clusters (13, 37 and 46) have the highest displacement speed and account for 68% of the time spent above a speed of 15.",
 "Results, Locomotion splits into different regimes, paragraph 1; Fig 3A",
 "three of the “locomotion” clusters emerged as those associated with the highest speed (Fig 3A), representing 68% of the time when the animal’s speed exceeded 15○/s",
 data='with_inputs',depends_on=[L],
 expected=[e('share of the time above 15 cm/s spent in the three clusters',68,6.8,'%')],
 criterion=IDC+"Horizontal tail base speed from the 3D pose, averaged per segment, then the median per cluster (Fig 3A and 3B legends). The threshold is printed in "
 "degrees/s, but the sentence is on displacement and Fig 3A gives speed in cm/s, so it is read as 15 cm/s. Reproduced when 13, 37 and 46 rank "
 "first to third and the share is within tolerance, partially when only the ranking holds. "+SP)

c('fig3a-idle-clusters-immobile',"Two idle clusters have the largest fraction of time immobile. Cluster 6 is true immobility and cluster 38 has longer segments with small head movements.",
 "Results, Locomotion splits into different regimes, paragraph 1; Fig 3A and 3B",
 "Two of the “idle” clusters emerged as those with the maximal fraction of time spent immobile ... One of these (cluster 6) corresponded to true periods of immobility, "
 "while the other (cluster 38) contained longer duration segments during which the animal was nearly immobile but exhibited small head movements",
 data='with_inputs',depends_on=[L],
 criterion=IDC+"Immobile samples have a gyroscope norm, smoothed with a Gaussian of SD 100 ms, below 20 degrees/s (Methods, Detection of immobility); the "
 "fraction is taken per segment and its median per cluster (Fig 3A legend). Reproduced when 6 and 38 have the two highest fractions, 6 above 38, and 38 the "
 "longer average duration; partially when they have the two highest fractions only.")

CW=("Continuous wavelet transform with Morlet wavelets, 1 to 20 Hz, 20 sub-octaves, computed with WaveletComp (S1 Text 2.7); per segment the median magnitude over "
 "time, then the average over the cluster's segments (Fig 3C legend). ")
c('fig3c-rapid-locomotion-step-rhythm',"Rapid locomotion (clusters 46 and 13) carries a 5 to 7 Hz oscillation in the vertical non-gravitational head acceleration, matching the step cycle.",
 "Results, Locomotion splits into different regimes, paragraph 2; Fig 3C",
 "Two clusters (46 and 13), corresponding to second-scale fast locomotion bouts, were notably characterized by sawtooth-like patterns in the z component of nongravitational acceleration ... "
 "this oscillatory regime took place in the 5–7 Hz band",
 data='with_inputs',depends_on=[L],
 criterion=IDC+CW+"Reproduced when in both clusters the spectrum of anG,z peaks inside 5 to 7 Hz widened by 10% (4.5 to 7.7 Hz) and is the largest of the three anG axes "
 "at its peak, as in Fig 3C; partially when that holds for cluster 46 only, the one the figure shows.")

c('fig3d-sniffing-locomotion-10hz',"Cluster 37 is a slow locomotor regime with power near 10 Hz in fore-aft non-gravitational acceleration and pitch angular velocity, the known signature of sniffing.",
 "Results, Locomotion splits into different regimes, paragraph 3; Fig 3D",
 "The third cluster (37) corresponded to a strikingly different locomotor regime in which most of the power was concentrated around 10 Hz in the x and y axes of non-gravitational acceleration and angular velocity, respectively (Fig 3D).",
 data='with_inputs',depends_on=[L],
 expected=[e('peak frequency of anG,x in cluster 37',10,1,'Hz'),e('peak frequency of pitch angular velocity in cluster 37',10,1,'Hz')],
 criterion=IDC+CW+"Reproduced when both peaks are within tolerance and these axes have the largest peak of their sensor, partially when one is.")

c('fig3e-sniffing-locomotion-pitch',"In mobile olfactory exploration (cluster 37) the head is pitched down by about 40 degrees, more than in the two other locomotion clusters.",
 "Results, Locomotion splits into different regimes, paragraph 3; Fig 3E; S1 Data",
 "Compared to the other two “locomotion” clusters, this locomotor regime was also characterized by a larger downward head pitch angle of about 40° (Fig 3E).",
 data='with_inputs',depends_on=[L],
 expected=[e('head pitch in cluster 37',-40,4,'degrees')],
 criterion=IDC+"Per-segment pitch as in fig2c-pitch-separates-categories. Open, whether the angle is the mean or the median over segments (the violin plots mark a median); both are "
 "readings. Reproduced when the value is within tolerance and lower than those of clusters 46 and 13.")

c('fig3f-roll-bimodal-in-rapid-locomotion',"Head roll is bimodal during rapid locomotion, peaking 5 to 10 degrees to the left and to the right, and unimodal during mobile olfactory exploration. Both orientations occur in the same animal and session.",
 "Results, Locomotion splits into different regimes, paragraph 4; Fig 3F",
 "While the distribution of head roll was unimodal in the first case, it appeared to be bimodal in the second (Fig 3F), peaking at 5–10° toward the left and right sides. This phenomenon did not result from "
 "variability in IMU placement on the head, as segments from the same animal, and even from the same session, showed both orientations.",
 data='with_inputs',depends_on=[L],
 criterion=IDC+"Per-segment average roll (roll = -arctan2(mu_y, mu_z), Methods) for clusters 46 and 13 pooled and for cluster 37 (Fig 3F). No test of bimodality is named; the claim is read from "
 "2D histograms of pitch and roll. Open, bin width and smoothing; readings, (a) modes of the smoothed 2D histogram, (b) modes of a kernel density of roll alone with a standard bandwidth. "
 "Reproduced when the first group has one mode on each side at 4.5 to 11 degrees (the range widened by 10%), cluster 37 has one mode, and "
 "single sessions hold segments of both signs. Partially reproduced when the modes lie elsewhere on both sides.")

c('locomotion-roll-follows-turning',"During rapid locomotion head roll correlates weakly with net azimuthal speed (r = 0.15), the head tilting toward the inside of the curve.",
 "Results, Locomotion splits into different regimes, paragraph 4",
 "During rapid locomotion, per-segment average roll angles showed a weak correlation with net azimuthal speed (r = 0.15, p < 1×10–4).",
 statistics=[{'test':'correlation','statistic':'r = 0.15','p':1e-4,'p_relation':'<','n':'segments of the rapid locomotion clusters; the count is not stated'}],
 data='with_inputs',depends_on=[L],
 expected=[e('correlation between segment roll and net azimuthal speed',.15,.015)],
 criterion=IDC+"Pearson correlation (the type is not named) over the segments of clusters 46 and 13, between average roll (Methods) and net azimuthal speed (S1 Text 2.4). Reproduced when r is within "
 "tolerance with p < 0.0001, partially when r is significant and its sign means a tilt to the inside of the curve. The sign follows the axes of the code (x to the snout, y left, z up) and "
 "the Methods' definition of roll; if the dataset's axes differ this is corrected first.")

SN=("Sniffing score per segment as in the Methods, alpha times (W of anG,x + W of omega_y, both 8.5 to 11 Hz) over (W of omega_x at 1 to 20 Hz + W of anG,x below 6 Hz + W of anG,x above "
 "14 Hz + W of anG,y and of anG,z at 1 to 20 Hz + 100), alpha = 1/(1 + eta) times 1/(1 + absolute roll in radians), eta the heading change rate in degrees/s. Open, the unit of the acceleration, which matters "
 "because of the constant 100 (readings, g as in the code, or mg, which the axis values of Fig 3D and 5C suggest), whether W is squared "
 "or plain magnitude (power in the text, coefficients in the figures), and how W is reduced over time in a segment (readings, the maximum over frequency of the per-segment median, or the maximum over both). ")
c('fig4b-high-sniffing-clusters',"Besides cluster 37, six orienting and rearing clusters have a high sniffing score, three of them orienting clusters (7, 16 and 40) with slow head rotations of 35 to 60 degrees/s.",
 "Results, The vigor of olfactory exploration, paragraph 2; Fig 4B",
 "In addition to cluster 37, associated with the slow locomotor regime identified in Fig 3D, this approach revealed six clusters exhibiting a high sniffing score (Fig 4B) and associated with the “orienting” and “rearing” categories. "
 "The strongest scores were observed for three “orienting” clusters ... displaying net angular speed values in the 35–60 °/s range",
 data='with_inputs',depends_on=[L],
 criterion=IDC+SN+"The paper gives no cutoff for a high score, so the ranking of the cluster medians is tested. Fig 4B gives the order 37, 16, 40, 7, 14, 24, 9. Reproduced when "
 "these are the top seven, with 37 first and 16, 40 and 7 next in any order, and the net angular speeds of the last three lie in 31.5 to 66 degrees/s (the range widened "
 "by 10%); partially when at least five of the seven are in the top seven.")

c('fig4c-sniffing-pitch-bimodal',"Head pitch in the clusters with high sniffing scores is bimodal, so robust sniffing occurs mostly when the rat explores the floor or rears.",
 "Results, The vigor of olfactory exploration, paragraph 2; Fig 4B, inset",
 "along with the bimodal distribution of average head pitch angles associated with these clusters (Fig 4C), suggest that animals preferentially engaged in robust sniffing either when investigating the floor or during rearing",
 data='with_inputs',depends_on=[L],
 criterion=IDC+"Density of the per-segment median pitch over the segments of clusters 37, 16, 40, 7, 14, 24 and 9, against all other clusters (Fig 4B legend; the text cites Fig 4C). No test is "
 "named. Reproduced when a kernel density with a standard bandwidth has one mode below and one above the resting pitch (the median over all segments, Fig 3F legend) for the seven "
 "clusters and a single main mode for the others.")

c('sniffing-peak-frequencies',"In the clusters with high sniffing scores the average peak frequency is 9.1 Hz for fore-aft acceleration and 8.2 Hz for pitch angular velocity.",
 "Results, The vigor of olfactory exploration, paragraph 3",
 "The average peak frequencies observed for these eight clusters with high sniffing score (9.1 ± 2.1 Hz and 8.2 ± 1.7 Hz for fore-aft non-gravitational acceleration and pitch angular velocity, respectively)",
 data='with_inputs',depends_on=[L],
 expected=[e('average peak frequency of anG,x',9.1,2.1,'Hz'),e('average peak frequency of pitch angular velocity',8.2,1.7,'Hz')],
 criterion=IDC+"Wavelet transform of S1 Text 2.7; tolerances are the paper's spreads. The text says eight clusters here, but one plus six in the paragraph before and seven in Fig 4B. "
 "Readings, the seven of Fig 4B, or these with the eighth in rank. Open, whether peaks are averaged over segments or clusters; both are readings. Reproduced when both values are within tolerance.")

c('fig5a-roll-yaw-coupling',"Across non-grooming clusters the correlation of roll and yaw angular velocity rises linearly with head pitch (r = 0.95), and grooming clusters deviate from this line.",
 "Results, The main types of grooming activities, paragraph 2; Fig 5A, middle",
 "their most distinctive feature was a clear deviation from a linear relationship observed for all other clusters between the correlation of x and z-axes gyroscope measurements and the head pitch angle (r = 0.95, p = 2.2×10–16; Fig 5A)",
 statistics=[{'about':'gyroscope x and z correlation against head pitch, clusters other than grooming','test':'correlation','statistic':'r = 0.95','p':2.2e-16,'n':'non-grooming clusters; the count is not stated'}],
 data='with_inputs',depends_on=[L],
 expected=[e('correlation across non-grooming clusters',.95,.095)],
 criterion=IDC+"Per segment, the correlation of omega_x and omega_z and the average pitch, then cluster medians (Fig 5A legend; S1 Text 2.3). Pearson correlation (type not named) across the "
 "non-grooming clusters. Open, with or without the three sparse clusters (34 or 31); both are readings. The paper gives no test of the deviation. Reproduced when r is within tolerance "
 "and the grooming clusters have a larger median absolute residual from the fitted line than the others; partially when only r is.")

c('fig5a-body-licking-tilt',"Body licking clusters stand out by a particular combination of head pitch and roll.",
 "Results, The main types of grooming activities, paragraph 2; Fig 5A, left",
 "the less ambiguous ones (corresponding to body licking) exhibiting a unique combination of head pitch and roll angles (see cluster 17 in Fig 5A)",
 data='with_inputs',depends_on=[L],
 criterion=IDC+"Cluster medians of per-segment average pitch and roll (Methods; Fig 5A legend). The paper gives no measure of unique. Fig 5A shows clusters 17, 26 and 0 with the head pitched down and "
 "the largest rolls. Reproduced when these three have the three largest absolute rolls with negative pitch, partially when 17 and 0 do.")

c('fig5b-grooming-components',"Six grooming clusters each match one grooming action in more than 85% of inspected segments (body licking for 0, 17 and 26, facial grooming for 43, head and neck scratching for 45, hindpaw licking for 30).",
 "Results, The main types of grooming activities, paragraph 3; Fig 5B; S6 Table",
 "The less ambiguous clusters (where more than 85% of inspected segments received the same label) corresponded to body licking (clusters 0, 17, and 26), facial grooming (cluster 43), head and neck scratching (cluster 45), and hindpaw licking (cluster 30)",
 depends_on=[L],
 criterion="Share of the most frequent secondary label among the 100 segments of highest posterior probability in each cluster (Methods, Inspection and labeling), above 85% for all six. Needs the "
 "observer's labels or the videos; S6 Table prints the result and is not a test.")

c('fig5c-body-licking-4hz',"Body licking has a rhythm near 4 Hz with a harmonic near 8 Hz, one of the spectral signatures that distinguish the grooming clusters.",
 "Methods, Ad hoc metrics, Sniffing score; Results, The main types of grooming activities, paragraph 3; Fig 5C",
 "substantial roll angles are linked to body grooming, an activity with a typical ≈4Hz pattern that may manifest a notable harmonic at about 8 Hz",
 data='with_inputs',depends_on=[L],
 expected=[e('main peak frequency of anG in cluster 17',4,.4,'Hz')],
 criterion=IDC+CW+"Cluster 17 is the paper's example. Reproduced when its anG,x spectrum peaks within tolerance and a second, smaller peak lies at 7.2 to 8.8 Hz; partially when only the first holds. The "
 "text calls the signatures of clusters 17, 43, 45 and 30 characteristic without a measure; their peaks are reported.")

c('fig6a-hmm-16-states',"A categorical hidden Markov model of the cluster sequence is best with 16 states.",
 "Results, Behavioral patterns can be unveiled from cluster sequences, paragraph 1; Methods, Post hoc categorical HMM",
 "Hyperparameter optimization resulted in 16 states, each associated with a vector of emission probabilities for the different clusters",
 data='with_inputs',depends_on=[L],
 expected=[e('number of hidden states',16,1.6)],
 criterion="hmmlearn categorical HMM on the sequence of cluster labels, outliers as one more label; 1 to 30 states, ten fits each, 100 iterations, start and transition rows drawn from Dirichlet(1/S), emissions "
 "uniform then normalized; the number with the highest BIC of S1 Text 5.5. S1 Text 5.4 describes Viterbi (hard) training while hmmlearn's own fitting is Baum-Welch; the "
 "S1 Text comes first and the library's fitting is a variant. Open, whether recordings were joined into one sequence or given as separate ones; the equations of S1 Text 5.1 "
 "describe one, and both are readings. The code release has no HMM code.")

HM=("The model is that of fig6a-hmm-16-states. State numbers are arbitrary, so states are named by the clusters with their highest emission probabilities (Fig 6A), ")
c('fig6b-transitions-within-categories',"The most likely state transitions stay within rearing, grooming or orienting, and rearing and grooming states almost never follow one another.",
 "Results, Behavioral patterns can be unveiled from cluster sequences, paragraph 2; Fig 6B",
 "the most likely transitions occurred within the “rearing”, “grooming”, and “orienting” categories (Fig 6B) ... States associated with the “rearing” and “grooming” categories, in particular, almost never transitioned to one another",
 data='with_inputs',depends_on=[L,'fig6a-hmm-16-states'],
 criterion=HM+"each state taking the category of its highest emissions, and the state holding outliers and sparse clusters (12 in the paper) left out. Transition matrix without self transitions, whose "
 "diagonal is blank in Fig 6B; whether rows were renormalized is not stated, and both readings are run. Reproduced when for the rearing, grooming and orienting states most of the largest outgoing transitions stay in "
 "the category and the mean probability between rearing and grooming is the lowest of the category pairs. Almost never has no value in the paper; the probabilities are reported.")

c('fig6c-characteristic-sequences',"Characteristic sequences are an alternation of scratching or hindpaw licking with brief reorientations, a three-state rearing chain, an alternation of rearing and locomotion, and a three-state chain of lifting the head and turning.",
 "Results, Behavioral patterns can be unveiled from cluster sequences, paragraph 3; Fig 6C and 6D",
 "Characteristic intra-category sequences included back-and-forth switching between states 1 and 3, ... and a 3-state chain (states 5, 8, and 10) representing rearing episodes (Fig 6C). Prominent inter-category sequences included an "
 "alternation between rearing episodes and locomotion bouts (Figs 6C, 6D2, and S10A), and a 3-state sequence (states 6, 2, and 7)",
 data='with_inputs',depends_on=[L,'fig6a-hmm-16-states'],
 criterion=HM+"1 (clusters 30, 45), 3 (29, 19), 5 (10, 2, 15), 8 (9, 14, 22, 41), 10 (18, 28), 4 (46, 13), 6 (23, 4), 2 (12, 24), 7 (27, 42, 11). A transition belongs to a sequence when its probability exceeds "
 "0.25, the cutoff of Fig 6C. Reproduced when the transitions 1 to 3, 3 to 1, 5 to 8, 8 to 10, 10 to 4, 4 to 5, 6 to 2 and 2 to 7 all exceed it, partially when at least two of the four sequences are complete.")

c('s8-hmm-groups-left-right',"Hidden states often group clusters that are the same movement made to the left and to the right.",
 "Results, Behavioral patterns can be unveiled from cluster sequences, paragraph 1; S8 Fig",
 "states often appropriately gathered clusters corresponding to the same movement executed in opposite leftward and rightward directions (S8 Fig)",
 data='with_inputs',depends_on=[L,'fig6a-hmm-16-states'],
 criterion="S8 shows four pairs that its legend does not number, and the figure was not supplied. S6 Table labels as leftward and rightward versions of one movement the pairs 28 and 18 (rearing end), 40 and 7 (turn, head down), and 17 and 0 (body licking), "
 "and labels 1, 27 and 34 left and 42, 44 and 39 right head turns. Reproduced when at least four opposite clusters pairs with the same label share the state for which each has its highest P(state given cluster), partially when two or three do.")

c('s11-hmm-splits-mixed-clusters',"The hidden Markov model splits clusters that mix behaviors. Cluster 12 divides into rearing and head raising with the paws down, and cluster 19 into reorientations between scratching bouts and single grooming strokes.",
 "Results, Behavioral patterns can be unveiled from cluster sequences, paragraph 4; S11 Fig",
 "Cluster 12 was parsed into rearing segments (linked with state 8) and segments during which the head was pitched-up but the front paws remained on or near the ground (linked with state 2), as shown in S11B Fig. Cluster 19 was parsed into brief orienting movements",
 data='with_inputs',depends_on=[L,'fig6a-hmm-16-states'],
 criterion=HM+"8 (9, 14), 2 (12, 24), 3 (29, 19) and 11 (the grooming state with many clusters, including 32, 33 and 8). P(state given cluster) as in S11A. Reproduced when clusters 12 and 19 each have their two highest probabilities in the paper's two states. "
 "That the halves are different behaviors rests on labels of the top 100 segments per state (S11B and S11C), which needs the labels or videos; the height of the forepaws and snout in the 3D pose "
 "is a possible substitute for cluster 12, to be marked as an assumption. Open, how a segment's state posterior is computed (smoothed or Viterbi); both are readings.")

KP=("Keypoint-MoSeq 0.5.2 on the 3D pose with the settings of S3 Table (10 keypoints without the tail, 8 PCs, kappa 3e5 then 3e4, 50 and 500 iterations), six models, the one with the best expected marginal likelihood kept (Methods). ")
c('s12b-kpms-fewer-syllables',"Keypoint-MoSeq on the 3D pose finds fewer behavioral units than DISSeCT, 23 syllables against 36 clusters for 95% of the recording time and 23 against 43 for 95% of instances.",
 "Results, Comparison with video-based behavioral analysis, paragraph 2; S12B Fig legend",
 "A minimum of 23 KpMS syllables (vertical orange dashed line) and 36 DISSeCT clusters (vertical blue dashed line) were required to account for at least 95% of the total recording time ... At least 23 KpMS syllables and 43 DISSeCT clusters were needed to account for 95% of all instances and segments, respectively.",
 data='with_inputs',depends_on=[L],
 expected=[e('syllables for 95% of time',23,2.3),e('clusters for 95% of time',36,3.6),e('syllables for 95% of instances',23,2.3),e('clusters for 95% of segments',43,4.3)],
 criterion=KP+"Clusters or syllables are sorted by decreasing contribution and counted until 95% (S12B legend). Reproduced when all four are within tolerance, partially when there are fewer syllables than clusters on both counts.")

c('s12a-kpms-instance-durations',"With median durations matched, Keypoint-MoSeq yields larger proportions of short (under 0.2 s) and intermediate (0.5 to 2 s) instances than DISSeCT.",
 "Results, Comparison with video-based behavioral analysis, paragraph 2; S12A Fig",
 "it produced a greater proportion of short (< 0.2s) and intermediate (0.5–2 s) instances (S12A Fig)",
 depends_on=['s12b-kpms-fewer-syllables','segmentation-durations'],
 expected=[e('median syllable duration',367,36.7,'ms')],
 criterion=KP+"Proportions of instances and of segments in the two ranges. Reproduced when both are greater for Keypoint-MoSeq and the median is within tolerance, partially when one is. No test is named.")

c('s12f-syllable-purity-robust',"Purity falls less under random selection for Keypoint-MoSeq syllables than for DISSeCT clusters.",
 "Results, Comparison with video-based behavioral analysis, paragraph 2; S12F Fig",
 "Syllable-wise purity scores were less affected than cluster-wise scores (S12F Fig).",
 depends_on=[L,'s12b-kpms-fewer-syllables'],
 criterion="Purity from the top 100 and from the random sample (10% of eligible instances), syllables above 5% of the recording time only (Methods, Inspection and labeling). Reproduced when the mean fall is smaller for syllables than for non-sparse clusters. "
 "Needs the observer's labels of clusters and syllables, or the videos.")

c('s13-agreement-by-category',"DISSeCT and Keypoint-MoSeq agree broadly on idle, grooming and rearing and less on locomoting and orienting.",
 "Results, Comparison with video-based behavioral analysis, paragraph 3; S13B and S13D Fig",
 "DISSeCT and KpMS showed broad agreement on the “idle”, “grooming”, and “rearing” categories, but less consensus on “locomoting” and “orienting”",
 data='with_inputs',depends_on=[L,'s12b-kpms-fewer-syllables'],
 criterion="Contingency matrix of video frames matched to IMU samples by the trigger pulses (Methods), grouped by category and normalized by row and by column. S13 legend excludes clusters and syllables under 5% of the recording time, outliers and sparse clusters. "
 "Taken literally that leaves few clusters (S6 Table has five above 5%), while S13 is described as showing them by category; readings, the 5% rule applied to both, or to syllables only as in the Results. "
 "Reproduced when the diagonal is larger for idle, grooming and rearing than for locomoting and orienting in both normalizations, partially in one. The category of each syllable comes from the observer's labels, "
 "which the paper does not tabulate; without them the claim lacks an input.")

c('dissect-kpms-rand-index',"The two clusterings overlap little, with an adjusted Rand index of 0.19.",
 "Results, Comparison with video-based behavioral analysis, paragraph 5",
 "the Adjusted Rand Index comparing the two clusterings was 0.19 (excluding DISSeCT’s outlier segments), indicating limited structural overlap",
 data='with_inputs',depends_on=[L,'s12b-kpms-fewer-syllables'],
 expected=[e('adjusted Rand index',.19,.019)],
 criterion="Adjusted Rand index over video frames, each with the syllable and the cluster of the IMU sample at its trigger pulse (Methods, Keypoint-MoSeq analysis), outlier segments left out. Open, whether the exclusions of S13 also apply; the "
 "text names outliers only, and both are readings.")

c('kpms-misses-fine-motifs',"Keypoint-MoSeq separates body licking from facial grooming but does not isolate scratching, hindpaw licking or wet dog shakes, which DISSeCT does.",
 "Results, Comparison with video-based behavioral analysis, paragraph 4; S12H Fig",
 "while KpMS successfully differentiated body licking from facial grooming, it failed to isolate scratching and hindpaw licking as distinct syllables (compare Figs 5B and S12H). KpMS also did not isolate wet dog shake events",
 data='with_inputs',depends_on=[L,'s12b-kpms-fewer-syllables'],
 criterion="The paper judges this on labels of the top 100 instances of each grooming syllable (S12H), which need the labels or videos. A test on the clusters of the paper is a substitute and an assumption, asking whether any syllable has most of "
 "its frames in cluster 45 (scratching), cluster 30 (hindpaw licking) or the shakes of the outlier segments. Reproduced when none does while clusters 17, 0 and 26 (body licking) and 43 (facial grooming) fall mostly in different syllables.")

c('dissect-faster-than-kpms',"DISSeCT on CPU runs about five times faster than Keypoint-MoSeq on GPU for the rat dataset (28 min 48 s against 2 h 21 min 18 s).",
 "Results, Comparison with video-based behavioral analysis, paragraph 6; S4 and S5 Tables",
 "Despite the higher IMU sampling rate, DISSeCT—which is CPU-based—ran five times faster than the GPU-based version of KpMS (see S4 and S5 Tables)",
 expected=[e('ratio of Keypoint-MoSeq to DISSeCT run time',5,.5)],
 criterion="Total run times without data loading (S4 and S5 Table legends), for one run of each on the rat dataset, with 50 and 500 iterations of Keypoint-MoSeq. The paper's machine was a Dell Precision 5820 with an NVIDIA Quadro RTX 6000 (24 GB). The ratio depends on the "
 "hardware, so a run on other hardware is reported with it and cannot refute the claim by itself.")

# mice
MM=("Mouse pipeline of the Methods (Mapping of healthy and pathological mouse behavior), penalty 9, features and outlier rule as for rats, scaling, PCA and mixture fitted on sham recordings before L-DOPA. ")
SU=("SUSM is the mean log-likelihood of an animal's segments under the sham mixture; each sham mouse is scored with a model trained on the other three (Methods, Score under a sham model). ")
c('mouse-gmm-33-clusters',"In mice the pipeline fitted on sham recordings gives 33 clusters with full covariance, after excluding 0.7% of segments that cover 10.6% of the recording time.",
 "Methods, Mapping of healthy and pathological mouse behavior, paragraphs 1 and 2",
 "leading to the exclusion of 0.7% of all segments from the clustering step. These segments primarily consisted of extended periods of immobility and accounted for 10.6% of the total recording duration. ... Hyperparameter optimization based on BIC maximization yielded 33 clusters with full covariance matrices.",
 expected=[e('number of clusters',33,3.3),e('share of segments excluded',.7,.07,'%'),e('share of recording duration excluded',10.6,1.06,'%')],
 criterion=MM+"Grid and BIC as in gmm-48-clusters. Reproduced when all three are within tolerance, partially when the number of clusters is. Open, the number of PCs for mice is not stated; readings, 30 as for rats, or the number cross-validation gives on the sham data. The "
 "sampling rate is 200 Hz; whether the minimum of 10 samples was kept is not stated either (readings, 10 samples or 33.3 ms).")

c('fig7b-new-regions-under-ldopa',"In a joint embedding, sham and untreated PD mice occupy similar regions, while PD mice under L-DOPA occupy new ones, also in unsupervised embeddings.",
 "Results, Unsupervised analysis of behavioral alterations, paragraph 2; Fig 7B; S14 Fig",
 "revealed a similar global structure for sham and PD mice, while entirely new regions emerged for PD mice during the LID phase (Fig 7B). These novel regions were also clearly visible in fully unsupervised embeddings based solely on kinematic features (S14 Fig)",
 depends_on=['mouse-gmm-33-clusters'],
 criterion="Supervised UMAP on z-scored features with the sham clusters as labels, 8 neighbors, target weight 1e-9, minimum distance 1e-3, fitted on one segment in three; unsupervised UMAP and t-SNE with the settings of S14 legend. The paper judges by eye and gives no measure. "
 "On the 500 by 500 grid of Methods, Overlay of behavioral maps, the share of each group's segments in bins with no sham segment is computed. Reproduced when it is clearly larger for PD mice under L-DOPA than for untreated PD mice in all three embeddings. This measure is not the paper's, and the outcome is marked as resting on it.")

c('fig7c-susm-similar-before-ldopa',"Before L-DOPA the score under the sham model is only slightly lower in PD mice than in sham mice.",
 "Results, Unsupervised analysis of behavioral alterations, paragraph 3; Fig 7C, left",
 "This “score under sham model” (SUSM) was only slightly lower in PD mice compared to sham mice before L-DOPA administration (Fig 7C).",
 depends_on=['mouse-gmm-33-clusters'],
 criterion=SU+"Weeks 2 to 4, sham (n = 4) against PD (n = 12). The test of the legend, an unpaired t-test with Bonferroni correction, has no asterisk for this comparison in Fig 7C. Reproduced when it is not significant at 0.05 and the PD mean or median is below the sham one; "
 "partially when it is not significant but PD is not lower. In the drawn box plot the PD median looks higher than the sham median, against the text, so the direction is reported in full. The S2 Data file of the paper prints each animal's SUSM.")

c('fig7c-susm-falls-after-ldopa',"L-DOPA lowers the score under the sham model of PD mice well below its value before injection and below that of sham mice.",
 "Results, Unsupervised analysis of behavioral alterations, paragraph 3; Fig 7C, right",
 "After L-DOPA injection, the SUSM of PD mice decreased substantially (Fig 7C), indicating that the shamGMM poorly explained their behavior during the LID phase.",
 statistics=[
  {'about':'PD mice before against after injection, the four 10-min bins from 10 to 50 min','test':'paired pairwise t-test','p':.01,'p_relation':'<','corrected':'Bonferroni','n':'12 PD mice'},
  {'about':'PD mice before against after injection, bin 50 to 60 min','test':'paired pairwise t-test','p':.05,'p_relation':'<','corrected':'Bonferroni','n':'12 PD mice'},
  {'about':'PD against sham mice, bin 20 to 30 min','test':'unpaired pairwise t-test','p':.01,'p_relation':'<','corrected':'Bonferroni','n':'12 PD and 4 sham mice'},
  {'about':'PD against sham mice, the bins from 10 to 20 and from 30 to 60 min','test':'unpaired pairwise t-test','p':.05,'p_relation':'<','corrected':'Bonferroni','n':'12 PD and 4 sham mice'}],
 depends_on=['mouse-gmm-33-clusters'],
 criterion=SU+"SUSM per 10-min bin, from 10 min before to 60 min after injection, weeks 5 and 6 (Fig 7 legend). The bins with asterisks are read from Fig 7C. Reproduced when both tests are significant after Bonferroni correction at 0.05 with PD lower in all five bins from 10 to 60 min, partially when in at least three. "
 "Open, the number of comparisons in the correction (readings, six bins after injection, or all seven) and whether weeks 5 and 6 are pooled before or after averaging (both are readings).")

TU=("Turns per minute from the Earth-vertical component of angular velocity (S1 Text 2.4), positive for contraversive turns (Fig 7D legend; the lesion is on the left). ")
c('pd-ipsiversive-rotations',"Before L-DOPA, PD mice turn mildly toward the lesion side (-1.73 turns per minute against -0.12 in sham mice).",
 "Results, Unsupervised analysis of behavioral alterations, paragraph 3; Fig 7D",
 "PD mice displayed mild but significant ipsiversive rotations relative to the lesion side (–1.73±0.80 turns per minute, vs. –0.12±0.10 for sham mice; p = 1.1×10–3, Wilcoxon test) before L-DOPA injection",
 statistics=[{'about':'PD against sham mice before L-DOPA','test':'Wilcoxon test','p':1.1e-3,'n':'12 PD and 4 sham mice'}],
 expected=[e('PD mice, turns per minute',-1.73,.8,'turns/min'),e('sham mice, turns per minute',-.12,.1,'turns/min')],
 criterion=TU+"Per mouse, over the recordings before L-DOPA. The Wilcoxon test is between the two groups (rank-sum), as the comparison is unpaired. Tolerances are the paper's spreads, whose type is not stated. Reproduced when both values are within tolerance and p < 0.05, partially when only the "
 "difference is significant in this direction. Open, whether turns are net azimuth or whole turns counted, which the paper leaves to its reference 42; both are readings. Before means weeks 2 to 4 (S2 Data legend).")

c('lid-contraversive-rotations',"After L-DOPA, PD mice circle strongly in the opposite direction, at 17 turns per minute.",
 "Results, Unsupervised analysis of behavioral alterations, paragraph 3; Fig 7D",
 "and a pronounced circling behavior in the opposite direction after injection (17±9 turns per minute)",
 expected=[e('PD mice after L-DOPA, turns per minute',17,9,'turns/min')],
 criterion=TU+"Per mouse, over 10 to 60 min after injection (Fig 7D legend). Tolerance is the paper's spread. Reproduced when the mean is within tolerance and positive in most mice.")

c('fig7d-rotations-track-susm',"During the L-DOPA phase, mice that turn more have a lower score under the sham model (r = -0.89).",
 "Results, Unsupervised analysis of behavioral alterations, paragraph 3; Fig 7D",
 "Rotations during the LID phase negatively correlated with the SUSM (r = –0.89,p = 9.0×10–5; Fig 7D)",
 statistics=[{'test':'linear regression','statistic':'r = -0.89','p':9e-5,'n':'12 PD mice'}],
 depends_on=['mouse-gmm-33-clusters','lid-contraversive-rotations'],
 expected=[e('correlation of turns per minute and SUSM',-.89,.089)],
 criterion=SU+TU+"Pearson correlation of the linear regression over the 12 PD mice, 10 to 60 min after injection (Fig 7D legend). Fig 7D itself prints r = -0.88 and p = 1.5e-4, which is within tolerance of the text's value. Reproduced when r is within tolerance and p < 0.05, partially when r is negative and significant.")

c('fig7e-pre-treatment-susm-predicts-rotations',"The score under the sham model before treatment predicts how much PD mice turn under L-DOPA (r = -0.71).",
 "Results, Unsupervised analysis of behavioral alterations, paragraph 3; Fig 7E",
 "these rotations also negatively correlated with the SUSM measured before injection (r = –0.71,p = 9.5×10–3; Fig 7E), suggesting that changes occurring in the PD state are predictive of the overall response to L-DOPA",
 statistics=[{'test':'linear regression','statistic':'r = -0.71','p':9.5e-3,'n':'12 PD mice'}],
 depends_on=['mouse-gmm-33-clusters','lid-contraversive-rotations'],
 expected=[e('correlation of SUSM in weeks 2 to 4 and turns per minute after L-DOPA',-.71,.071)],
 criterion=SU+TU+"Pearson correlation over the 12 PD mice between SUSM in weeks 2 to 4 and turns 10 to 60 min after injection (Fig 7E legend). Fig 7E prints p = 9.9e-3. Reproduced when r is within tolerance and p < 0.05, partially when r is negative and significant.")

c('fig8a-overused-clusters',"PD mice overuse two clusters before L-DOPA, immobility and slow sniffing locomotion with ipsiversive turns, and five others under L-DOPA, all with contraversive movements.",
 "Results, Unsupervised analysis of behavioral alterations, paragraph 4; Fig 8A to 8C",
 "Before L-DOPA injections, PD mice predominantly employed two clusters: one corresponding to episodes of immobility and the other to slow, mobile olfactory exploration with ipsiversive turns. During the LID phase, cluster usage shifted to a series of five clusters, all associated with contraversive movements",
 depends_on=['mouse-gmm-33-clusters'],
 expected=[e('clusters overused by PD mice before L-DOPA',2,0),e('clusters overused by PD mice under L-DOPA',5,.5)],
 criterion="Per mouse, the percentage use of each sham cluster; overused means more than 5% above sham mice (Fig 8A legend), read as percentage points on the axis of the figure. Reproduced when the counts match (the small counts leave no room for 10%), one of the two is mostly immobile and the other shows "
 "ipsiversive azimuth change, and all five show contraversive azimuth change (S1 Text 2.4). Partially reproduced when the counts differ and the directions hold. Open, whether use is a share of segments or of time; both are readings.")

c('fig8e-upward-movement-roll-bias',"Upward pitch movements of PD mice are slightly rolled toward the lesion side before L-DOPA and toward the other side under it.",
 "Results, Unsupervised analysis of behavioral alterations, paragraph 4; Fig 8D and 8E",
 "This rearrangement corresponded to a mild ipsiversive bias of upward pitch movements in PD mice, which reversed to the opposite side under",
 depends_on=['mouse-gmm-33-clusters'],
 criterion="The sham cluster of upward head movements (cluster 0 in Fig 8), found in a refitted model as the cluster with upward pitch rotation whose use changes little between groups. Measure, the median over segments of the per-segment median of aG along the interaural axis, negative toward the lesion side (Fig 8E legend). "
 "No test is named. Reproduced when the median is below the sham one before L-DOPA and above it under L-DOPA, with opposite signs in the two phases; partially when only one shift holds.")

HEAD='''# Claims for Fayat, Sarraudy, Lena, Popa, Latouche & Dugue, "DISSeCT", on EBRAINS 8ATR-V87.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PLoS Biol 23(10) e3003431, 9 October 2025), which is what the
# stored text and PDF of doi:10.1101/2024.09.20.613901 hold although their header says preprint;
# its title differs from the preprint's. Main text, Methods, S1 Text (supporting methods) and S1 to
# S6 Tables read in full. Figures 1 to 8 were read in the PDF. S1 to S14 Figs were not
# supplied; their legends, in the main text, were read. S1 and S2 Data (csv behind Figs 3E and
# 7C to 7E) were not supplied either.
#
# Code read: github.com/rfayat/DISSeCT v0.0.1, commit 0503c3f (Zenodo 17077913). It holds the
# Kalman filter, change-point detection, feature extraction, outlier rule, PCA, the final mixture
# model, the UMAP embedding and plotting helpers. It has no code for the model selection grids, the
# sniffing score, the hidden Markov model, Keypoint-MoSeq, the mouse analysis or the statistics of
# Figs 2 to 8. Notebook sources were read without their outputs. Its data_example folder
# (example recordings, features, summary table) was not opened. INSpECT (Zenodo 17077911), the
# labeling interface, was not read.
#
# When these criteria were written the reader had not looked at the dataset's files.
#
# Data the paper used.
# Rats: four adult male Long-Evans rats in a 70 x 70 cm arena with a wired head IMU (accelerometer
# and gyroscope, 300 Hz, ranges 2 g and 1000 degrees/s), 8 h 38 min in total, with five-camera video
# at 30 Hz in one-minute chunks of 1800 frames separated by 3 s, and 3D pose of 12 keypoints from
# DeepLabCut and Anipose (8 h 15 min, 891 052 frames). Trigger pulses in the IMU stream time the frames.
# An observer labeled video snippets by category (orienting, rearing, grooming, locomoting, idle,
# other) and by a free label. Signals are aG (gravitational), anG (non-gravitational) and omega,
# with x toward the snout, y to the left and z up.
# Mice: sixteen CD-1 mice (eight of each sex), 12 with a 6-OHDA lesion of the left medial forebrain
# bundle (PD) and 4 sham, in a 30 x 35 cm arena with a wireless head IMU at 200 Hz. Three 30-min
# sessions before L-DOPA (days 10, 17, 24) and two (days 31, 38) from 10 min before to 60 min after
# an injection.
# The archive describes the rat recordings; the paper names no other deposit for the mice.
#
# Data field: claims on numbered clusters are with_inputs, because the paper's cluster numbers come
# from the code release and their categories from S6 Table. Claims judged on the observer's labels
# or on the mice are left as the paper's own data; whether the dataset holds them is for the author.
#
# Printed inconsistencies noted in the claims: the speed threshold in degrees/s for Fig 3A, seven or
# eight sniffing clusters, r and p of Fig 7D and p of Fig 7E, and the direction in Fig 7C, left.
'''
def walk(x):
    if isinstance(x,str): 
        yield x
    elif isinstance(x,dict):
        for v in x.values(): yield from walk(v)
    elif isinstance(x,list):
        for v in x: yield from walk(v)
import re
for d in C:
    for k,v in d.items():
        for s in walk(v):
            if re.search(r'\brather\b',s,re.I): print('RATHER',d['id'],k)
            if k!='quote' and '—' in s: print('EMDASH',d['id'],k)
            if k!='quote' and ': ' in s: print('COLON',d['id'],k,s[:80])
ids=[d['id'] for d in C]; assert len(set(ids))==len(ids)
for d in C:
    for x in d.get('depends_on',[]): assert x in ids,x
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
open('claims/fayat-2024.yaml','w').write(HEAD+yaml.dump({'schema_version':2,'paper':'doi:10.1101/2024.09.20.613901','claims':C},Dumper=D,sort_keys=False,allow_unicode=True,width=98))
print(len(C),'claims',sum('quote' in d for d in C),'quotes',sum('statistics' in d for d in C),'stats',sum('criterion' in d for d in C),'criteria',sum('expected' in d for d in C),'expected')
E
python3 $TMPDIR/gen.py && python3 tools/claims_check.py claims/fayat-2024.yaml paper/10.1101-2024.09.20.613901.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Two quotes break at page boundaries, and I need to check my Fig 6B reading at higher resolution.

**Agent calls Bash**

```bash
cat > $TMPDIR/r3.py <<'E'
import sys,os
sys.path.insert(0,os.environ['TMPDIR']+'/py')
import fitz
d=fitz.open('paper/10.1101-2024.09.20.613901.pdf')
p=d[14]; r=p.rect
p.get_pixmap(dpi=260,clip=fitz.Rect(135,75,r.width-30,415)).save(os.environ['TMPDIR']+'/f6.png')
p=d[17]
p.get_pixmap(dpi=260,clip=fitz.Rect(25,335,260,525)).save(os.environ['TMPDIR']+'/f7.png')
E
python3 $TMPDIR/r3.py 2>/dev/null
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f6.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f7.png"
}
```

Result: no output.

**Agent**

Fig 6B does include self transitions, so my criterion was wrong there. I'll fix that and the two quotes.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("when labeling was performed on randomly-selected","when labeling was performed ... on randomly-selected")
r("(states 5, 8, and 10) representing rearing episodes (Fig 6C). Prominent","(states 5, 8, and ... 10) representing rearing episodes (Fig 6C). Prominent")
r('which reversed to the opposite side under",','which reversed to the opposite side under ... L-DOPA (Fig 8E)",')
r("Transition matrix without self transitions, whose \"\n \"diagonal is blank in Fig 6B; whether rows were renormalized is not stated, and both readings are run. Reproduced when for the rearing, grooming and orienting states most of the largest outgoing transitions stay in \"\n \"the category and the mean probability between rearing and grooming is the lowest of the category pairs.",
"The transition matrix is \"\n \"that of the fitted model, self transitions included as in Fig 6B. Reproduced when, in each of the three categories, most states have their largest outgoing transition (self included) within \"\n \"the category, and the mean probability between rearing and grooming states is below those between rearing and locomoting and between rearing and orienting states, the pairs the text says are related. Partially reproduced when one of the two parts holds. A variant without self transitions is reported.")
r("opposite clusters pairs with the same label","pairs of clusters with opposite directions of the same labeled movement")
open(p,'w').write(s)
E
python3 $TMPDIR/fix.py && python3 $TMPDIR/gen.py; python3 tools/claims_check.py claims/fayat-2024.yaml paper/10.1101-2024.09.20.613901.txt; git status --short | grep -v '^?? \.'; grep -n "9.0×10" paper/*.txt; grep -n -A3 "pitch. Gr\|statement: Rapid rot" claims/fayat-2024.yaml; sed -n 55,110p claims/fayat-2024.yaml; ls tests | grep -i claim
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts | head; git status --short --ignored claims; grep -c "—" claims/fayat-2024.yaml; grep -n "—" claims/fayat-2024.yaml; grep -nwi rather claims/fayat-2024.yaml; awk 'length>125' claims/fayat-2024.yaml | wc -l
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 03:57 scripts
?? claims/fayat-2024.yaml
1
955:  quote: Despite the higher IMU sampling rate, DISSeCT—which is CPU-based—ran five times faster than
0
```

**Agent**

I've written `claims/fayat-2024.yaml` with 54 claims. The quote checker finds every quote and leaves one item to confirm by reading. It can't match p = 9e-5 (Fig 7D) because the paper prints "9.0×10–5"; I confirmed it in Results, on page 17. Nothing is committed.

**Text read**
- **Version:** the stored text is the version of record (PLoS Biol 23(10) e3003431, 2025), though its header says "preprint". It has a new title.
- **Coverage:** I read the main text, Methods, S1 Text, S1 to S6 Tables, and Figs 1 to 8 in the PDF.
- **Code:** DISSeCT v0.0.1, commit 0503c3f. It covers preprocessing, segmentation, features, outliers, PCA, the final mixture model and UMAP. It has nothing for the model-selection grids, sniffing score, hidden Markov model (HMM), Keypoint-MoSeq, mice or the figure statistics.
- **Not opened:** the release's `data_example` folder, which holds recordings and precomputed features, and the notebook outputs.

**Counts**

| Item | Claims |
|---|---|
| Findings, each with a quote | 53 |
| Registry link check (no quote) | 1 |
| With statistics | 8 (11 entries) |
| With expected values | 31 |
| With a criterion | 54 |

The link check ties cluster numbers and behavior names to the paper through the code release and S6 Table. Most rat claims depend on it.

**Details the paper leaves open, with the readings named**
- **Segmentation:** which recording set the scaling and kernel bandwidth. Readings are each recording in turn, or all pooled.
- **Model selection:** the `estim_ncp` options and the step of the grid over cluster numbers.
- **Outliers:** whether percentages count the neighbors of wet dog shakes, and maximum or mean signal norms.
- **Fixed-window comparison:** which cluster numbers were compared, whether outliers were removed, and what "significantly" means, since no test is named.
- **Rapid rotations:** heading angle or full rotation, and 18 or 16 clusters.
- **Speed:** how it was computed from the pose, and smoothing.
- **Sniffing score:** acceleration units, power or magnitude, how it is reduced over time, and seven or eight clusters.
- **Grooming correlation:** with or without the three sparse clusters.
- **HMM:** one sequence or one per recording.
- **Keypoint-MoSeq comparison:** which exclusions apply.
- **Mice:** number of principal components, minimum segment length, correction count, how turns are counted, and cluster use by segments or time.
- **No measure given in the paper:** shake isolation with the two kernels, and new embedding regions under L-DOPA. My substitutes are marked as assumptions.

**Inconsistencies in the paper, noted in the claims**
- The speed threshold is printed in degrees/s, but Fig 3A uses cm/s.
- Fig 7D prints r = -0.88 and p = 1.5e-4, against -0.89 and 9.0e-5 in the text.
- Fig 7E prints p = 9.9e-3, against 9.5e-3 in the text.
- The text says PD mice score slightly lower than sham mice before L-DOPA, but the Fig 7C box plot looks slightly higher.

**Missing**
- The images of S1 to S14 Figs (I read only their legends) and the S1 and S2 Data files were not supplied. I didn't stop for these, because the text and legends state the findings.
- The observer's snippet labels are not in the supplied text or tables. The claims on purity, category counts, grooming labels and category agreement with Keypoint-MoSeq need them or the videos.
- The archive describes only the rat recordings, and the paper names no other deposit for the mice (Figs 7 and 8).

## End of run

32 turns, 7 minutes, $2.94 at API prices, result: success.
