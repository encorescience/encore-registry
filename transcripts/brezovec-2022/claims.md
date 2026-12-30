# brezovec-2022 · claims · run 52405766573

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims tools docs; cat docs/protocol.md; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; head -c 1500 paper/*.txt; grep -n '^#' docs/protocol.md; ls claims | grep brez; cat schemas/claims.schema.json; cat tools/run_entry.py | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc docs/protocol.md; awk '/^#+ .*[Rr]eader/{p=1;print;next} /^## /{if(p&&!/[Rr]eader/)p=0} p' docs/protocol.md
```

```
819  8295 50016 docs/protocol.md
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,190p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets | grep -i brez; cat papers/datasets/brezovec-2022.yaml queue/*brez* 2>/dev/null; grep -rl brezovec --include=*.yaml --include=*.md --include=*.json . --exclude-dir=node_modules | head; grep -n "^#\|github\|zenodo\|Figure S\|Data S\|Table S" paper/*.txt | cut -c1-220
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2023.12.063.txt",
 "offset": 20,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2023.12.063.txt",
 "offset": 110,
 "limit": 340
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 450,717p paper/*.txt | cut -c1-300 | head -150; git clone --depth 50 https://github.com/lukebrez/brezovec_topography $TMPDIR/code/brez 2>&1 | tail -3; cd $TMPDIR/code/brez && git log | head -5; git ls-files | head -100; wc -c $(git ls-files | grep -E 'py$|ipynb$|md$')
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/brez; cat README.md correlation_analysis.py load_behavior_fictrac.py preprocessing_neural_data.py supervoxel_creation.py deconvolution.py find_temporal_break_point.py
```

```
# brezovec_topography

[![DOI](https://zenodo.org/badge/679333196.svg)](https://zenodo.org/badge/latestdoi/679333196)

Custom code associated with:

Mapping the neural dynamics of locomotion across the Drosophila brain

Luke E. Brezovec, Andrew B. Berger, Yukun A. Hao, Feng Chen, Shaul Druckmann, Tom R. Clandinin*

*author for correspondence trc@ stanford.edu

Fairchild D200 299 W. Campus Drive Department of Neurobiology Stanford University Stanford, CA 94305

Please note that this code base was designed to run on our custom compute clusters and as such is not runnable out of the box on arbirary systems. However, any additional information required to reanalyze the data reported in this paper is available from the lead contact upon request. Please email [removed: an e-mail address] or [removed: an e-mail address] with questions.
#######################
### Import Packages ###
#######################

import os
[... 494 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/brez; cat instantaneous_glm_unique.py cross_correlation_analysis.py; diff linear_filters.py cross_correlation_analysis.py && echo same
```

```
#######################
### Import Packages ###
#######################

import os
import sys
import numpy as np
import argparse
import subprocess
import json
import time
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import interp1d
from sklearn.cluster import AgglomerativeClustering
from sklearn.feature_extraction.image import grid_to_graph
from sklearn.linear_model import RidgeCV

import scipy
import nibabel as nib
import bigbadbrain as bbb
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/brez; cat connectome_connectivity_across_distance_bins.py connectome_enriched_for_DNs.py connectome_identify_neural_network.py; head -c 6000 adjacency_matrix.py
```

```
#######################
### Import Packages ###
#######################

import numpy as np
import os
import nibabel as nib
import ants
import brainsss
import matplotlib.pyplot as plt
import psutil
from sklearn.cluster import AgglomerativeClustering
from sklearn.feature_extraction.image import grid_to_graph
import time
import scipy
import itertools
import random
import h5py
from mpl_toolkits.axes_grid1 import ImageGrid

[... 688 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 575,717p paper/*.txt; pip list 2>/dev/null | grep -i -E "mupdf|pdf"; which pdftoppm; curl -s https://api.dandiarchive.org/api/dandisets/000727/versions/draft/ | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['name'],d.get('description'))"
```

Result: the fetched text is not kept.

**Agent**

The full text, Methods and supplement are all present. The linked code is read at commit bc5b65c. Next I'll look at the supplementary figures the text can't convey.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2023.12.063.supp.pdf",
 "pages": "3-9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftoppm mutool gs; python3 -c "import fitz" ; python3 - <<'E'
import re,glob
t=open(glob.glob('paper/*.txt')[0]).read()
s=t[t.index('Turning Network \nForward'):t.index('Table S1. Names and')]
L=[l.strip() for l in s.splitlines() if l.strip()][6:]
ids=[(L[i],L[i+1]) for i in range(0,len(L)-1,2)]
print(len(ids),ids[:4],ids[-12:])
n=[b for a,b in ids]
for p in ['MBON','PPL','CRE','SMP','LH','DN','OA','APL','DPM']: print(p,[x for x in n if x.startswith(p)])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/img; python3 -m venv $TMPDIR/v 2>&1 | tail -1; $TMPDIR/v/bin/pip -q install pymupdf 2>&1 | tail -2
$TMPDIR/v/bin/python - <<E
import fitz,glob,os
d=fitz.open(glob.glob('paper/*.pdf')[0]);print(len(d))
for i in range(min(10,len(d))):
    d[i].get_pixmap(dpi=130).save(os.environ['TMPDIR']+f'/img/p{i+1}.png')
E
ls $TMPDIR/img; echo $TMPDIR
python3 - <<'E'
import re,glob
t=open(glob.glob('paper/*.txt')[0]).read()
s=t[t.index('Turning Network \nForward'):t.index('Table S1. Names and')]
L=[l.strip() for l in s.splitlines() if l.strip()][6:]
ids=[(L[i],L[i+1]) for i in range(0,len(L)-1,2)]
f=[ids[i] for i in range(1,108,2)]; tn=[ids[i] for i in range(0,108,2)]+ids[108:]
print(len(f),len(tn)); 
strip=lambda b: re.sub(r'\(.*|_[LR]$','',b)
print(len({strip(b) for a,b in f}),len({strip(b) for a,b in tn}),len({b for a,b in tn}),sorted({strip(b) for a,b in tn}))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p2.png"
}
```

Result: no output.

**Agent**

Everything a claim needs is in the text, except the main figures' images (only legends were supplied). Next I'm writing the claims file.

**Agent calls Bash**

```bash
cat > claims/brezovec-2022.yaml <<'EOF'
# Claims for Brezovec, Berger, Hao, Chen, Druckmann & Clandinin, "Mapping the neural dynamics of
# locomotion across the Drosophila brain" (Current Biology, doi:10.1016/j.cub.2023.12.063), on
# dandiset 000727.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-28, protocol as stated in docs/protocol.md.
#
# Text read: the author manuscript in PubMed Central (PMC13747254), full text with STAR Methods,
# and its supplement (NIHMS1956144-supplement-2.pdf: Figures S1 to S7 and Table S1). The version of
# record was not read. The images of the main Figures 1 to 7 were not supplied, only their legends;
# no number below was read from a main figure. Figures S2 to S7 were viewed as images.
#
# Code read: https://github.com/lukebrez/brezovec_topography, commit bc5b65c (2023-08-16). It holds
# scripts for preprocessing, supervoxels, correlation, linear models, cross-correlation filters,
# deconvolution, and the connectome analyses. It holds no script for the peak time or width of a
# filter, the category map of Figure 1D, the functional regions of Figure 5B to 5E, or the NBLAST
# comparison of Figure S7E to S7H. It holds no data.
#
# Seen of the dataset: its title and description on the archive only. No data and no file list.
#
# The data the paper used, as it reports them:
#   Subjects: nine mated female Drosophila, 3 to 4 days post-eclosion, genotype
#     w+/w+;UAS-myr::tdTomato/UAS-GCaMP6f;nSyb-Gal4/+. The code names them fly_087, 089, 094, 097,
#     098, 099, 100, 101 and 105, and drops a tenth, fly_095, for not passing quality control.
#   Session: one 30 min recording per fly, in darkness, walking on an air-suspended 9 mm ball.
#   Functional imaging: GCaMP6f and tdTomato, 1.8 Hz volumes, 256 x 128 x 49 voxels (XYZ) of
#     2.6 x 2.6 x 5 um, 3384 volumes per fly (30456 over nine flies), with a time stamp per slice.
#   Anatomical scan: tdTomato, 1024 x 512 x 241 voxels of 0.6 x 0.6 x 1 um, 100 volumes averaged.
#   Behavior: FicTrac at 50 Hz. The code takes forward velocity from dRotLabY and rotational
#     velocity from dRotLabZ, clipped into positive and negative parts. Its scripts order these as
#     forward, left turn (positive dRotLabZ), right turn (negative dRotLabZ); Figure 1B instead
#     calls clockwise turns positive. The sign is to be checked, not assumed.
#   Common space: the Functional Drosophila Atlas (FDA), reached with BIFROST.
# Outside data the paper relies on: the neuropil atlas of Ito et al.
#   (github.com/VirtualFlyBrain/DrosAdultHalfBRAINdomains), the JRC2018 templates (Janelia), the FDA
#   and its registration (BIFROST), and the hemibrain connectome (neuPrint; hemibrain:v1.2.1 in the
#   code). Claims about named neuropils or neurons are marked with_inputs for that reason.
#
# Where the Methods and the code disagree (the Methods are followed, the code is a variant):
#   - High-pass filter: a Gaussian of 2 min sigma truncated at 1 sigma; the code uses 200 volumes,
#     which is 111 s at 1.8 Hz.
#   - Linear models: "Leave-One-Out cross-validated"; the code fits scikit-learn's RidgeCV with its
#     defaults, where leave-one-out only chooses the penalty, and scores on the fitted data.
#   - Cross-correlation: all 49 slices; the code computes the filters for slices 9 to 39 only.
#   - Network connectivity: the average number of synapses with the pool; the code divides by each
#     cell's total synapses.
# Inconsistencies inside the paper:
#   - The text describes the Nodulus with Figure 2G; the legend of 2G names the Ellipsoid Body.
#   - The text counts 48 cells in the turning network; Table S1 lists 59 (and 54 forward cells, as
#     in the text).
# The stars in Figure 5C mark p-values whose test is named nowhere and which could not be read, so
# they are not recorded.
schema_version: 2
dataset:
  archive: dandi
  id: "000727"
paper: doi:10.1016/j.cub.2023.12.063
claims:
- id: figs1e-walking-bouts
  statement: >-
    In darkness, tethered flies walk spontaneously in bouts, separated by periods without walking
    that last tens of seconds.
  source: Results, Neural encoding of velocity space is widespread across the brain, paragraph 1; Figure S1D and S1E
  quote: >-
    In darkness, tethered flies naturally initiate walking bouts, which include changes in angular
    velocity and forward velocity, and are interspersed between periods of quiescence and grooming
    (lasting tens of seconds)
  criterion: >-
    Ball velocity smoothed with a Savitzky-Golay filter of 500 ms (25 samples), order 3 (Methods,
    Behavior Tracking; the code agrees). Moving is defined by the paper's threshold, 1.8 mm/s for
    forward and 60 degrees/s for rotational velocity (Figure 5B legend). The paper gives no rule for
    joining samples into bouts. The readings are (a) a sample is moving when either velocity exceeds
    its threshold, with no joining; (b) the same, with gaps under 1 s joined. The 1 s is this
    reader's choice. Reproduced when, under either reading, every one of the nine flies has both
    moving periods and at least one non-moving period of 10 s or longer. Grooming cannot be told from
    quiescence by ball velocity and is not judged.
- id: fig3-movement-threshold-sd
  statement: >-
    A threshold of 0.75 standard deviations of the behavior corresponds to 1.8 mm/s for forward
    velocity and 60 degrees/s for rotational velocity.
  source: Results, The temporal relationship between neural activity and behavior varies across brain regions, last paragraph
  quote: thresholding behavior to 0.75 s.d. (1.8 mm/sec for V F and 60 °/sec for V R )
  expected:
  - quantity: 0.75 s.d. of forward velocity
    value: 1.8
    tolerance: 0.18
    unit: mm/s
  - quantity: 0.75 s.d. of rotational velocity
    value: 60
    tolerance: 6
    unit: degrees/s
  criterion: >-
    Velocities smoothed as in the Methods (Savitzky-Golay, 500 ms, order 3), at 50 Hz, forward
    velocity from the 9 mm ball diameter (Methods, Behavior Tracking). The paper does not say over
    what the standard deviation is taken. The readings are (a) all flies pooled; (b) the mean of the
    nine flies' own standard deviations; each with (i) the signed velocity or (ii) the velocity
    clipped at zero, as the code clips it for the filters and models. Reproduced when one reading
    puts both values within tolerance; partially reproduced when only one of the two values can be
    matched.
- id: fig1c-39-percent-correlated
  statement: >-
    Signals related to walking are widespread. 39% of the brain volume correlates with at least one
    of forward velocity, left and right rotational velocity.
  source: Results, Neural encoding of velocity space is widespread across the brain, paragraph 1; Figure 1C and 1D
  quote: >-
    signals were widespread, with 39% of the brain volume correlating with at least one of the three
    behavioral variables (p<0.001, Bonferroni Corrected)
  expected:
    quantity: brain volume correlated with at least one velocity component
    value: 39
    tolerance: 3.9
    unit: "%"
  criterion: >-
    Methods, Data Preprocessing, Supervoxel Creation and Correlation Analysis. GCaMP6f after motion
    correction, high-pass filtering (minus a Gaussian of 2 min sigma truncated at 1 sigma) and
    z-scoring per voxel, in the common space, nine flies concatenated in time; 2000 supervoxels per
    slice by Ward clustering with a spatial connectivity constraint; Pearson correlation with the
    instantaneous velocity, smoothed (Savitzky-Golay, 500 ms, order 3) and interpolated to each
    slice's time stamps (code, correlation_analysis.py). The velocities are not scaled per fly (the
    scaling is commented out in that script). Significant at p = 0.001 with Bonferroni correction
    over 2000 x 49 comparisons. Three details are open. Map, (a) the supervoxel map at the corrected
    threshold, which the sentence describes; (b) the voxel map at p = 1e-4, which Figure 1C and 1D
    show. Forward velocity, (a) signed ('Y' in the code); (b) clipped at zero ('Y_pos', which the
    code's filters and models use). Sign, (a) any significant correlation; (b) positive ones only.
    The denominator, the brain volume, is not defined; the readings are (a) voxels inside the
    neuropil atlas ROIs; (b) voxels inside a mask of the mean brain. Reproduced when one combination
    of these readings is within tolerance; all are shown. The reading the text best supports is the
    supervoxel map with any significant correlation.
- id: fig1d-tuning-category-volumes
  statement: >-
    Of the brain volume, 15% correlates with forward velocity only, 20% with several variables, and
    4% with turning only, so that most voxels tuned to turning are also tuned to forward velocity.
  source: Results, Neural encoding of velocity space is widespread across the brain, paragraph 1; Figure 1D
  quote: >-
    voxels that correlated only to V F (15% brain volume) as well as voxels that correlated with
    multiple variables (20% brain volume) ... Most voxels that correlated with V R or V L also
    correlated with V F (20% brain volume), with relatively few correlating only with turning (4%
    brain volume)
  expected:
  - quantity: brain volume correlated with forward velocity only
    value: 15
    tolerance: 1.5
    unit: "%"
  - quantity: brain volume correlated with forward velocity and turning
    value: 20
    tolerance: 2
    unit: "%"
  - quantity: brain volume correlated with turning only
    value: 4
    tolerance: 0.4
    unit: "%"
  criterion: >-
    Each voxel is assigned to the set of velocity components with which it is significantly
    correlated (Figure 1D legend), on the maps and with the open readings of
    fig1c-39-percent-correlated. The voxel map at p = 1e-4 is the one Figure 1C and 1D show.
    Reproduced when, under one combination, all three values are within tolerance. Partially
    reproduced when no combination matches all three but, on the voxel map, the order holds
    (turning only is the smallest) and more than half of the voxels correlated with left or right
    turning are also correlated with forward velocity.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig1d-tuning-preference
  statement: >-
    90% of the voxels correlated with behavior prefer some velocity components over others, and only
    10% respond to all three.
  source: Results, Neural encoding of velocity space is widespread across the brain, paragraph 1; Figure 1D
  quote: >-
    90% of brain voxels that correlated with behavior displayed a tuning preference in velocity
    space, with only 10% of voxels responding indiscriminately to all velocity components
  expected:
  - quantity: behavior-correlated voxels correlated with all three components
    value: 10
    tolerance: 1
    unit: "%"
  - quantity: behavior-correlated voxels with a tuning preference
    value: 90
    tolerance: 9
    unit: "%"
  criterion: >-
    The share of voxels significantly correlated with all three components (white in Figure 1D),
    among voxels correlated with at least one, with the readings of fig1c-39-percent-correlated.
    Reproduced when the 10% is within tolerance under one of them. The 90% is its complement and
    does not decide the outcome.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig1-forward-mirror-symmetric
  statement: The map of correlations with forward velocity is strongly mirror symmetric across the midline.
  source: Results, Neural encoding of velocity space is widespread across the brain, paragraph 1; Figure 1C and 1E
  quote: correlations exhibited strong mirror symmetry across the midline
  criterion: >-
    Judged on the voxel correlation maps of fig1c-39-percent-correlated. The paper gives no measure
    of symmetry, so one is fixed here, and that is an assumption. It is the Pearson correlation,
    over brain voxels, between a map and its reflection across the midline of the common space.
    Reproduced when it is above 0.5 for the forward map and higher than for either rotational map.
    Partially reproduced when only the second part holds.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig1-turning-ipsilateral
  statement: >-
    Correlations with turning are anti-symmetric. Right turns correlate with activity in the right
    hemisphere and left turns with activity in the left, with fewer correlated voxels on the
    contralateral side.
  source: Results, Neural encoding of velocity space is widespread across the brain, paragraph 1; Figure 1C and 1D
  quote: >-
    correlations were anti-symmetric, with high levels of correlation on the side of the brain that
    is ipsilateral to the direction of the turn, with significantly fewer correlated voxels on the
    contralateral side
  criterion: >-
    From the voxel maps of fig1c-39-percent-correlated (p = 1e-4), the number of voxels
    significantly and positively correlated with each turn direction in each hemisphere. The paper
    says "significantly fewer" but names no test. The readings are (a) a comparison of the counts in
    the pooled map; (b) the same counts per fly, compared by a two-sided Wilcoxon signed-rank test
    over the nine flies at p < 0.05, a standard choice the paper does not make. Reproduced when the
    ipsilateral count is higher for both directions under (a); (b) is reported beside it. Partially
    reproduced when it is higher for one direction only.
  depends_on:
  - fig1c-39-percent-correlated
- id: figs2-almost-all-neuropils
  statement: >-
    Almost all neuropils contain signals correlated with behavior, with velocity preferences that
    differ strongly between regions.
  source: Results, Neural encoding of velocity space is widespread across the brain, paragraph 3; Figure S2A to S2D
  quote: >-
    Although almost all neuropils contained signals that were correlated with behavior, their
    velocity preferences were highly non-uniform across brain regions
  data: with_inputs
  criterion: >-
    For each neuropil of the atlas in the common space, the percent of its volume in each category of
    fig1d-tuning-category-volumes (Figure S2 legend). "Almost all" is given no number and no minimum
    volume. The readings are (a) any significant voxel; (b) at least 1% of the volume; (c) at least 5%
    of the volume. The two percentages are this reader's. Reproduced when at least 90% of the
    neuropils of Figure S2 pass under (a) and under (b), and the forward-only share of correlated
    voxels ranges over at least a factor of two between regions. The result under (c) is reported.
    Partially reproduced when only one of the two parts holds.
  depends_on:
  - fig1d-tuning-category-volumes
- id: figs2b-turning-only-regions
  statement: >-
    The voxels tuned to turning only, which are rare, take up a significant fraction of the Inferior
    Posterior Slope (IPS), the Anterior Optic Tubercle (AOTU) and the Vest (VES).
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 1; Figure S2B
  quote: >-
    the Inferior Posterior Slope (IPS), the Anterior Optic Tubercle (AOTU) and the Vest (VES) have a
    significant fraction of their volumes occupied by the relatively rare signals associated only
    with angular velocity
  data: with_inputs
  criterion: >-
    The percent of each neuropil's volume in the turning-only category, both hemispheres averaged,
    from the map of fig1d-tuning-category-volumes. "Significant fraction" is not defined and no test
    is given. The readings are (a) above the whole-brain value of that category; (b) among the ten
    highest neuropils of Figure S2B. The rank of ten is this reader's. Reproduced when all three
    regions pass both; partially reproduced when all three pass (a) only, or two pass both.
  depends_on:
  - fig1d-tuning-category-volumes
- id: figs2c-mb-lal-forward-and-turning
  statement: >-
    The Mushroom Body (MB) and the Lateral Accessory Lobe (LAL) are dominated by voxels tuned to
    forward velocity and turning together.
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 1; Figure S2C
  quote: >-
    the Mushroom Body (MB) and Lateral Accessory Lobe (LAL) are dominated by the forward-and-turning
    type
  data: with_inputs
  criterion: >-
    Percent of region volume per category, from the map of fig1d-tuning-category-volumes. The
    forward-and-turning type is (a) forward velocity and one turn direction (Figure S2C); or (b) that
    plus the voxels tuned to all three (Figure S2C and S2D). The Mushroom Body is divided in Figure
    S2 into peduncle, vertical lobe, medial lobe and calyx; it is judged on the four pooled, and each
    is shown. Reproduced when, under one reading, this type is the largest of the categories
    (forward only, turning only, forward and turning) in both regions; partially reproduced for one.
  depends_on:
  - fig1d-tuning-category-volumes
- id: figs2a-smp-sip-forward-only
  statement: >-
    The Superior Medial Protocerebrum (SMP) and the Superior Intermediate Protocerebrum (SIP) contain
    mostly voxels tuned to forward velocity only.
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 1; Figure S2A
  quote: >-
    the Superior Medial Protocerebrum (SMP) and the Superior Intermediate Protocerebrum (SIP) had
    mostly the forward-only type
  data: with_inputs
  criterion: >-
    Percent of region volume per category, from the map of fig1d-tuning-category-volumes. "Mostly" is
    (a) the largest single category; or (b) more than half of the region's correlated voxels.
    Reproduced when one reading holds for both regions; partially reproduced when it holds for one.
  depends_on:
  - fig1d-tuning-category-volumes
- id: fig2-contralateral-subregions
  statement: >-
    As exceptions to the ipsilateral rule, subregions of the Inferior Posterior Slope (IPS) and the
    Lateral Accessory Lobe (LAL) are correlated with turns to the opposite side.
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 1; Figure 2B and 2H
  quote: >-
    there were also notable exceptions, most obviously within subregions of the Inferior Posterior
    Slope (IPS) and Lateral Accessory Lobe (LAL), in which contralateral signals were correlated with
    their respective turn direction
  data: with_inputs
  criterion: >-
    In the voxel maps of fig1c-39-percent-correlated (p = 1e-4), the voxels of each region that are
    positively correlated with the contralateral turn, and not with the ipsilateral one. The paper
    gives no size for a subregion; a connected cluster of at least 10 voxels is asked here, as this
    reader's choice, since scattered voxels do not make one. Reproduced when both regions hold such a
    cluster in both hemispheres; partially reproduced when one region does.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig2a-plp-column
  statement: >-
    The Posterior Lateral Protocerebrum (PLP) contains a column about 15 um wide, running dorsal to
    ventral, that correlates uniformly with forward velocity and ipsilateral turning.
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 2; Figure 2A
  quote: >-
    contained an approximately 15μm diameter column of voxels running along the dorsal-ventral axis
    which uniformly correlated with both forward and ipsilateral turning velocities
  data: with_inputs
  expected:
    quantity: diameter of the PLP column
    value: 15
    tolerance: 2.6
    unit: um
  criterion: >-
    In the voxel maps of fig1c-39-percent-correlated, the largest connected cluster of PLP voxels
    significant for both forward velocity and ipsilateral turning. The paper does not say how the
    diameter was measured. The readings are (a) the diameter of a circle with the cluster's mean
    cross-section perpendicular to the dorsal-ventral axis; (b) its mean medial-lateral width.
    Reproduced when, in both hemispheres, the cluster is longest along the dorsal-ventral axis and
    one reading is within tolerance. Partially reproduced when the shape holds and the width does
    not. The tolerance is one voxel in plane (2.6 um), as the width cannot be resolved more finely.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig2b-ips-compartments
  statement: >-
    The Inferior Posterior Slope (IPS) contains discrete compartments correlated with either left or
    right turns, arranged anti-symmetrically between the hemispheres.
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 2; Figure 2B
  quote: >-
    contained discrete compartments correlating with either left or right turns, and were
    anti-symmetric between hemispheres
  data: with_inputs
  criterion: >-
    In the voxel maps of fig1c-39-percent-correlated, over IPS voxels, the difference between the
    correlations with left and right turning. The paper shows this by slices and gives no measure, so
    one is fixed here, as an assumption. Reproduced when each hemisphere has connected clusters of
    at least 10 voxels of each preference and the difference map correlates negatively with its
    reflection across the midline. Partially reproduced when one part holds.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig2c-lobula-bands
  statement: >-
    The Lobula (LO) shows segregated bands of correlation with mixed selectivity for forward velocity
    and ipsilateral turning.
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 2; Figure 2C
  quote: >-
    displayed segregated bands of correlation, consistent with known anatomy, that had mixed
    selectivity for forward velocity and ipsilateral turning
  data: with_inputs
  criterion: >-
    From the voxel maps of fig1c-39-percent-correlated. The paper shows slices and defines no
    measure of a band. Fixed here, as an assumption, is the profile of the mean forward and
    ipsilateral correlation against depth across the Lobula's layers (the axis of the ROI's smallest
    extent). Reproduced when, in both hemispheres, each profile has at least two peaks separated by
    a trough below half of the lower peak, and voxels significant for forward and ipsilateral
    turning together are present in the peaks. The slices are shown beside it.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig2d-lateral-horn-split
  statement: >-
    The Lateral Horn (LH) is split into a dorsal half correlated with forward velocity and a ventral
    half correlated with both forward velocity and ipsilateral turning.
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 2; Figure 2D
  quote: >-
    contained a dorsal-ventral split, with the dorsal half correlating with forward velocity, and the
    ventral half correlating with both forward velocity and ipsilateral turning
  data: with_inputs
  criterion: >-
    In the voxel maps of fig1c-39-percent-correlated, the LH of each side is cut into halves of equal
    volume along the dorsal-ventral axis of the common space (the text says "half" and gives no other
    border). Reproduced when, on both sides, most correlated voxels in both halves are significant
    for forward velocity, and the share significant for ipsilateral turning is larger ventrally.
    Partially reproduced when this holds on one side.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig2e-fsb-layers
  statement: >-
    The Fan-shaped Body (FB) contains two distinct layers with the same tuning, to forward velocity
    and ipsilateral turning.
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 2; Figure 2E
  quote: >-
    contained two distinct layers with identical velocity correlations (forward velocity and
    ipsilateral turning)
  data: with_inputs
  criterion: >-
    From the voxel maps of fig1c-39-percent-correlated. The paper shows slices and gives no measure
    of a layer. Fixed here, as an assumption, is the mean correlation with forward velocity and with
    ipsilateral turning (each half of the FB against its own side) as a function of dorsal-ventral
    depth. Reproduced when both profiles have two peaks at the same depths, within one voxel, with a
    trough between them. Partially reproduced when only the forward profile has two peaks.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig2f-protocerebral-bridge
  statement: >-
    The whole Protocerebral Bridge (PB) correlates with forward velocity, with an alternating pattern
    of left and right turning correlations laid over it.
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 2; Figure 2F
  quote: >-
    correlated with forward velocity, in addition to an overlaid alternating pattern of left and right
    turning correlations, matching known functional connectivity
  data: with_inputs
  criterion: >-
    From the voxel maps of fig1c-39-percent-correlated. "Entire" is read as (a) every PB voxel, or
    (b) at least 90% of them, significant for forward velocity. The alternation is judged on the
    difference between left and right turning correlations along the medial-lateral axis of the PB; no
    measure is given in the paper, and at least three changes of sign between runs of two or more
    voxels are asked here, as an assumption. Reproduced when forward tuning holds under (a) or (b)
    and the alternation is present; partially reproduced when one of the two holds.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig2g-nodulus
  statement: >-
    The Nodulus (NO) is uniformly correlated with forward velocity and contains distinct glomeruli
    correlated with contralateral turning.
  source: >-
    Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph
    2; Figure 2G as cited in the text (the legend of 2G names the Ellipsoid Body); Figure S4, Nodulus
  quote: >-
    was uniformly correlated with forward velocity, but contained distinct glomeruli that correlate
    with contralateral turning
  data: with_inputs
  criterion: >-
    In the voxel maps of fig1c-39-percent-correlated, over the NO of both sides. "Uniformly" is read
    as (a) every voxel, or (b) at least 90%, significant for forward velocity. Glomeruli have no
    borders given in the paper; a connected cluster significant for contralateral and not ipsilateral
    turning is asked on each side, of at least 3 voxels given the size of the region (this reader's
    choice). Reproduced when both parts hold; partially reproduced when one does.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig2h-lal-compartments
  statement: >-
    The Lateral Accessory Lobe (LAL) correlates with forward velocity throughout, with its medial
    portion correlated with ipsilateral turns and a lateral portion with contralateral turns.
  source: Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 2; Figure 2H
  quote: >-
    contained distinct compartments, all correlated with forward velocity, but with the medial portion
    of the neuropil correlated with ipsilateral turns, and a lateral portion correlated with
    contralateral turns
  data: with_inputs
  criterion: >-
    In the voxel maps of fig1c-39-percent-correlated, for the LAL of each side, the ipsilateral minus
    contralateral turning correlation against medial-lateral position. No border between the portions
    is given. The readings are (a) two halves of equal volume; (b) the medial and lateral thirds.
    Reproduced when, under one reading and on both sides, the mean difference is positive medially
    and negative laterally and the mean forward correlation is positive in both portions. Partially
    reproduced when the difference only falls from medial to lateral without changing sign.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig3-peak-time-range
  statement: >-
    Across the brain, the times of peak correlation between activity and behavior run from about 300
    ms before a change in velocity to more than 1 s after it.
  source: Results, The temporal relationship between neural activity and behavior varies across brain regions, paragraph 1; Figure 3A to 3D
  quote: >-
    the earliest peak correlations between neural activity and behavior emerged in specific neuropils
    approximately 300 milliseconds before the change in behavior, with the latest peak correlations
    emerging more than 1 second after the change in behavior
  data: with_inputs
  expected:
    quantity: earliest peak correlation relative to the change in behavior
    value: -300
    tolerance: 40
    unit: ms
  criterion: >-
    Filters as in the Methods, Cross-Correlation Analysis and GCaMP6f Deconvolution. For each
    supervoxel, behavior in a window of 5 s before to 5 s after each neural sample, in 20 ms steps,
    taken at the slice's own time stamps, is weighted by the z-scored activity and summed over the
    dataset; forward velocity and each turn direction are clipped at zero (code,
    cross_correlation_analysis.py). The 1.8 Hz peak is removed with a notch filter, and the filter is
    deconvolved by least squares with the impulse response (1-exp(-t/4))*exp(-t/8). The Methods give
    no unit for t; the code counts it in 20 ms steps, over 50 steps, and then smooths the result with
    a Gaussian of 3 steps. The time stamps are those of the slice the voxels came from before
    warping, as in the code. Only the strongest 40% of filters are used. Negative times mean that
    activity comes first. Open details follow. The notch filter's width is given nowhere; quality
    factors of 2, 10 and 30 are run. "Strongest" is (a) by filter peak, or (b) by absolute
    instantaneous correlation. The peak time is that of the filter's maximum. The "earliest" peak in
    a neuropil is (a) the mode of the volume-weighted distribution of Figure 3B in the earliest
    region; (b) its median there; (c) the 5th percentile over all supervoxels kept. The "latest" is
    read in the same three ways (the 95th percentile for c). Reproduced when, under one combination,
    the earliest time is within tolerance and the latest is above 1000 ms. Partially reproduced when
    the earliest time precedes behavior by more than 100 ms and the latest is above 1000 ms, without
    the match. The tolerance is the filters' effective precision, 25 Hz, stated in the Methods.
    Variants shown are slices 9 to 39 only, as in the code, and no deconvolution.
- id: figs3c-width-grows-with-lag
  statement: >-
    The later a supervoxel's correlation peaks, the broader its temporal filter (R = 0.49).
  source: Results, The temporal relationship between neural activity and behavior varies across brain regions, paragraph 1; Figure S3C (the value is printed in the panel)
  quote: >-
    we observed a positive correlation between the time of peak correlation and the width of the
    temporal kernel, i.e. supervoxels that contain delayed information about behavior displayed a broad
    temporal kernel
  expected:
    quantity: Pearson correlation of peak time and full width at half maximum
    value: 0.49
    tolerance: 0.049
  criterion: >-
    Peak time and full width at half maximum of the filters of fig3-peak-time-range (Figure S3C
    legend). The paper does not say which behavior variable the panel uses or whether the filters
    are deconvolved. The readings are (a) forward velocity; (b) all three variables pooled; each with
    (i) deconvolved filters or (ii) filters before deconvolution. Reproduced when one reading is
    within tolerance. Partially reproduced when the correlation is positive, with p < 0.05, under
    every reading without a match.
  depends_on:
  - fig3-peak-time-range
- id: fig3b-forward-early-regions
  statement: >-
    For forward velocity, the earliest peak correlations are in the Lateral Horn (LH), the Superior
    Intermediate Protocerebrum (SIP), the Mushroom Body (MB) and the Antennal Lobe (AL), ahead of the
    change in velocity.
  source: Results, The temporal relationship between neural activity and behavior varies across brain regions, paragraph 2; Figure 3B
  quote: >-
    For changes in forward velocity, the earliest peak correlations appeared simultaneously in the
    Lateral Horn (LH), the Superior Inferior Protocerebrum (SIP), the Mushroom Body (MB), and the
    Antennal Lobe (AL)
  data: with_inputs
  criterion: >-
    Peak times of the forward filters of fig3-peak-time-range, both hemispheres together (Figure 3A
    legend), as a volume-weighted distribution per neuropil (Figure 3B legend). The text expands SIP
    as "Superior Inferior Protocerebrum"; elsewhere it is the Superior Intermediate Protocerebrum,
    which is used. A region's time is (a) the mode of its distribution, from a Gaussian kernel density
    (Figure 3B overlays one; the bandwidth is not given and Scott's rule is a standard choice);
    (b) its median; (c) its 10th percentile, for the first supervoxels to peak. Reproduced when,
    under one reading, all four regions peak before 0 ms and all are in the earliest third of the
    neuropils. Partially reproduced when three of the four are.
  depends_on:
  - fig3-peak-time-range
- id: fig3b-forward-sequence
  statement: >-
    For forward velocity, the Gnathal Ganglion (GNG) and the Saddle (SAD) follow the earliest regions,
    the Central Complex spans the start of movement, and the optic lobes (Medulla, Lobula, Lobula
    Plate) peak only after the change in velocity.
  source: Results, The temporal relationship between neural activity and behavior varies across brain regions, paragraph 2; Figure 3B
  quote: >-
    Soon afterward, specific areas associated with extensive descending neuron innervation, such as
    the Gnathal Ganglion (GNG) and the Saddle (SAD) also display peak correlations with future changes
    in forward velocity ... emerged only after the change in velocity, and persisted in some cases for
    more than a second
  data: with_inputs
  criterion: >-
    Per-region distributions of peak time as in fig3b-forward-early-regions, with its three readings
    of a region's time. Judged in three parts. (1) GNG and SAD each have supervoxels that peak before
    0 ms, and a region time later than the mean of LH, SIP, MB and AL. (2) PB, FB, EB and NO together
    have supervoxels peaking both before and after 0 ms. (3) In the Medulla, Lobula and Lobula Plate,
    peaks come after 0 ms; "only" is read as (i) all supervoxels, or (ii) at least 95% of them.
    Reproduced when all three parts hold under one reading; partially reproduced when two do.
  depends_on:
  - fig3-peak-time-range
- id: fig3cd-angular-motor-regions-lead
  statement: >-
    For angular velocity, activity in olfactory regions, the mushroom body and a distinct set of motor
    areas, the Inferior Posterior Slope (IPS), Gorget (GOR) and Vest (VES), correlates with future
    movement.
  source: Results, The temporal relationship between neural activity and behavior varies across brain regions, paragraph 3; Figure 3C and 3D
  quote: >-
    including the Inferior Posterior Slope (IPS) the Gorget (GOR), and the Vest (VES), were also
    correlated with future movements
  data: with_inputs
  criterion: >-
    Peak times of the turning filters of fig3-peak-time-range, per neuropil and hemisphere (Figure 3C
    and 3D legends), for the ipsilateral turn. The olfactory regions are the AL and LH, as named in
    the Results. A region leads when (a) its mode, (b) its median, or (c) its 10th percentile is
    below 0 ms. Reproduced when, under one reading, IPS, GOR, VES, AL, LH and MB lead in both
    hemispheres; partially reproduced when at least four of the six do. The result for the
    contralateral turn is reported.
  depends_on:
  - fig3-peak-time-range
- id: fig3cd-navigation-and-optic-lag
  statement: >-
    For angular velocity, the navigation centers (Protocerebral Bridge, Fan-shaped Body, Ellipsoid
    Body, Noduli) lag the change in velocity, and the optic lobes lag it substantially.
  source: Results, The temporal relationship between neural activity and behavior varies across brain regions, paragraph 3; Figure 3C and 3D
  quote: >-
    the Fan-shaped Body (FB), the Ellipsoid Body (EB) and the Noduli (NO), lagged changes in velocity
    ... the Medulla (MED), the Lobula (LO) and the Lobula Plate (LP), substantially lagged the
    correlated change in angular velocity
  data: with_inputs
  criterion: >-
    Peak times as in fig3cd-angular-motor-regions-lead, both turn directions. A region's time is (a)
    the mode or (b) the median of its distribution. "Substantially" has no number; it is read as later
    than the navigation centers, on average. Reproduced when, under one reading, all seven regions
    have times after 0 ms and the mean of the three optic regions is later than that of the four
    navigation regions. Partially reproduced when all seven lag without that order.
  depends_on:
  - fig3-peak-time-range
- id: fig3cd-ipsilateral-first
  statement: >-
    In nearly all brain regions, the peak correlation with angular velocity comes earlier in the
    hemisphere ipsilateral to the turn than in the contralateral one.
  source: Results, The temporal relationship between neural activity and behavior varies across brain regions, paragraph 3; Figure 3C and 3D
  quote: >-
    across nearly all brain regions, the time of peak correlation with angular velocity emerged first
    in the ipsilateral hemisphere relative to the contralateral hemisphere
  data: with_inputs
  criterion: >-
    For each paired neuropil with filters kept on both sides, the ipsilateral minus contralateral time
    of peak correlation, averaged over left and right turns, from fig3-peak-time-range. A region's
    time is (a) the mode or (b) the median of its distribution. "Nearly all" is read as at least 80%
    of the regions, this reader's number. Reproduced when one reading reaches it; partially
    reproduced when more than half of the regions show the order under both.
  depends_on:
  - fig3-peak-time-range
- id: figs3d-acceleration-same-pattern
  statement: >-
    Correlations with acceleration and deceleration show nearly the same temporal pattern as those
    with velocity.
  source: Results, The temporal relationship between neural activity and behavior varies across brain regions, paragraph 3; Figure S3D
  quote: >-
    maps of the correlations between neural activity and acceleration and deceleration show nearly
    identical temporal patterns to those seen using velocity
  criterion: >-
    Filters as in fig3-peak-time-range with acceleration and deceleration in place of velocity.
    Acceleration is the difference of the velocity interpolated at 10 ms, smoothed (Savitzky-Golay, 25
    samples, order 3) and clipped into positive and negative parts, as in the code
    (correlation_analysis.py). The panel shows a right turn; its legend says "peak cross-correlation
    values", the text says temporal patterns. The readings are (a) maps of peak time; (b) maps of peak
    value. No measure of likeness is given; the Pearson correlation across supervoxels between the
    velocity map and each of the other two is used here, as an assumption. Reproduced when, under one
    reading, both are above 0.8; partially reproduced when both are above 0.5.
  depends_on:
  - fig3-peak-time-range
- id: figs3b-velocity-above-acceleration
  statement: >-
    Supervoxels correlate, at the same instant, more with forward velocity than with acceleration
    (mean correlation 0.038 against 0.028).
  source: Figure S3B (the means are printed in the panel)
  quote: >-
    Histograms of instantaneous correlation between neural activity of supervoxels and forward
    velocity or acceleration
  expected:
  - quantity: mean supervoxel correlation with forward velocity
    value: 0.038
    tolerance: 0.0038
  - quantity: mean supervoxel correlation with forward acceleration
    value: 0.028
    tolerance: 0.0028
  criterion: >-
    Supervoxel correlations as in fig1c-39-percent-correlated; acceleration as in
    figs3d-acceleration-same-pattern. The histograms start near zero, and the paper does not say
    whether signs were dropped. The readings are (a) absolute correlations; (b) signed ones; (c)
    positive ones only; each with forward velocity (i) signed or (ii) clipped at zero. Which
    supervoxels are counted is not said either; (x) all 98000, or (y) those inside the brain.
    Reproduced when one combination puts both means within tolerance; partially reproduced when none
    does and the mean for velocity is higher under all of them.
  depends_on:
  - fig1c-39-percent-correlated
- id: fig3-threshold-little-effect
  statement: >-
    The temporal filters are dominated by real walking bouts. Thresholding behavior at 0.75 standard
    deviations changes them little.
  source: Results, The temporal relationship between neural activity and behavior varies across brain regions, last paragraph
  quote: >-
    these temporal kernels are dominated by bonafide walking bouts, rather than small ball movements,
    as thresholding behavior to 0.75 s.d. ... had little effect on the observed filters
  criterion: >-
    Filters of fig3-peak-time-range computed again with thresholded behavior, 1.8 mm/s for forward and
    60 degrees/s for rotational velocity. How the threshold was applied is not said. The readings are
    (a) samples below it are set to zero; (b) samples below it are left out. "Little effect" has no
    measure; the median over the kept supervoxels of the Pearson correlation between the two versions
    of the filter is used here, with the median absolute shift of the peak, as an assumption.
    Reproduced when, under one reading and for all three variables, the median correlation is above
    0.9 and the median shift is at most 40 ms (the filters' stated precision). Partially reproduced
    when one of the two measures passes.
  depends_on:
  - fig3-peak-time-range
- id: fig4a-lh-dorsal-before-ventral
  statement: >-
    In the Lateral Horn (LH), the dorsal region correlates with forward velocity earlier than the
    ventral region does.
  source: Results, Individual brain regions display spatiotemporally structured patterns of engagement; Figure 4A
  quote: >-
    For forward velocity, this functional division corresponds to a temporal separation, with the
    dorsal region being correlated with behavior before the ventral region
  data: with_inputs
  criterion: >-
    Peak times of the forward filters of fig3-peak-time-range for LH supervoxels, in the dorsal and
    ventral halves of fig2d-lateral-horn-split. The paper names no test. Reproduced when the
    volume-weighted median peak time is earlier in the dorsal half in both hemispheres; partially
    reproduced when it is in one.
  depends_on:
  - fig3-peak-time-range
  - fig2d-lateral-horn-split
- id: fig4a-lh-angular-gradient
  statement: >-
    For angular velocity, most of the ipsilateral Lateral Horn (LH) correlates early with the change
    in velocity, while in the contralateral one the peak times progress along the medial-lateral axis.
  source: Results, Individual brain regions display spatiotemporally structured patterns of engagement; Figure 4A
  quote: >-
    on the ipsilateral side, most of the Lateral Horn (LH) displayed early correlations with the
    change in velocity, while on the contralateral side, peak correlation times gradually progressed
    along the medial-lateral axis
  data: with_inputs
  criterion: >-
    Peak times of the turning filters of fig3-peak-time-range for LH supervoxels. "Early" is not
    defined; it is read as (a) before 0 ms, or (b) before the median of the contralateral LH. The
    direction of the gradient is not stated, so either is accepted if it is the same, relative to the
    midline, for both turn directions. Reproduced when more than half of the ipsilateral LH is early
    under one reading, and on the contralateral side peak time and medial-lateral position are
    correlated (Spearman, p < 0.05, a standard choice as the paper names no test) for both turn
    directions. Partially reproduced when one part holds.
  depends_on:
  - fig3-peak-time-range
- id: fig4-temporal-gradients-widespread
  statement: >-
    Spatial gradients of peak correlation time are widespread, and appear in the Inferior Posterior
    Slope (IPS), Superior Medial Protocerebrum (SMP), Superior Intermediate Protocerebrum (SIP) and
    Fan-shaped Body (FB).
  source: Results, Individual brain regions display spatiotemporally structured patterns of engagement; Figure 4B to 4E
  quote: >-
    such temporal gradients were widespread across brain regions, across different axes, and
    correlated with either forward or angular velocity, being apparent in the Inferior Posterior Slope
    (IPS), Superior Medial Protocerebrum (SMP), the Superior Intermediate Protocerebrum (SIP), and the
    Fan-Shaped Body (FB)
  data: with_inputs
  criterion: >-
    Per region and hemisphere, a linear fit of the supervoxels' peak times (filters of
    fig3-peak-time-range) on their position along the three axes. The paper shows maps and gives no
    measure, so this is an assumption. The fit's R2 is compared with fits after 1000 shuffles of peak
    times over position, at p < 0.05. Neighboring supervoxels are not independent, so R2 is reported
    beside it. Reproduced when each of the four regions has a gradient for at least one velocity
    component in both hemispheres (the FB is taken whole); partially reproduced for two or three.
  depends_on:
  - fig3-peak-time-range
- id: fig4-uniform-forward-ipsi-first-turning
  statement: >-
    In the Lateral Accessory Lobe (LAL), the Mushroom Body Medial Lobe (MB-ML) and the Posterior
    Lateral Protocerebrum (PLP), peak times for forward velocity are uniform across the structure,
    while for angular velocity ipsilateral signals precede contralateral ones.
  source: Results, Individual brain regions display spatiotemporally structured patterns of engagement; Figure 4F to 4H
  quote: >-
    the timing of peak correlations with forward velocity were uniformly distributed across the
    structure, while the timing of peak correlations with angular velocity displayed the
    characteristic temporal order of ipsilateral signals preceding contralateral signals
  data: with_inputs
  criterion: >-
    From the peak times of fig3-peak-time-range. Uniformity is a claim of absence for which the paper
    names no test. The readings are (a) no gradient by the fit of fig4-temporal-gradients-widespread;
    (b) an R2 of that fit below the smallest found in IPS, SMP, SIP and FB for forward velocity.
    Both are assumptions, and a test over many supervoxels may find a trivial gradient, so (b) is
    the one the text best supports. The order for turning is judged on the median peak time of each
    side, for both turn directions. Reproduced when all three regions pass both parts; partially
    reproduced when all three pass the turning part only, or two pass both.
  depends_on:
  - fig3-peak-time-range
  - fig4-temporal-gradients-widespread
- id: fig4ij-optic-lobe-order
  statement: >-
    In the optic lobe, for angular velocity, ipsilateral signals lead and contralateral signals lag,
    and peak times follow distinct input layers.
  source: Results, Individual brain regions display spatiotemporally structured patterns of engagement; Figure 4I and 4J
  quote: >-
    the temporal order of activation captured the ipsi-leading, contra-lagging pattern for angular
    velocity, and mapped onto distinct “input” layers
  data: with_inputs
  criterion: >-
    From the turning filters of fig3-peak-time-range, in the Medulla and Lobula (Figure 4I and 4J).
    The median peak time is compared between the two sides for each turn direction. "Leading" is
    relative to the other side, since the Results say the optic lobes lag behavior. The layers are
    not defined in the paper and no measure is given; peak time against depth across the layers is
    shown and does not decide the outcome. Reproduced when the ipsilateral side is earlier in both
    regions for both turn directions; partially reproduced when it is in at least two of the four
    comparisons.
  depends_on:
  - fig3-peak-time-range
- id: fig5a-unique-maps-sparser
  statement: >-
    The unique contribution of each behavioral variable, over and above the other three, is found in
    fewer voxels than the variable explains when used alone.
  source: Results, Demixing the unique contribution of each velocity component to neural activity, paragraph 2; Figure 5A
  quote: >-
    the brain-wide maps of unique contributions identified sparser subsets of voxels than the single
    variable models
  criterion: >-
    Methods, Unique Variance Explained Modeling. For each supervoxel (2000 per slice, nine flies
    concatenated), ridge regression predicts activity from forward velocity, left and right
    rotational velocity and a binary walking variable; from each alone; and from all but one. Accuracy
    is the square root of the coefficient of determination, and the unique contribution is the full
    model's accuracy minus that of the model without the variable. From the code
    (instantaneous_glm_unique.py), velocities are divided by their standard deviation per fly and
    slice and clipped at zero, taken at the time stamps of the voxels' original slice, and the penalty
    is chosen among 0.1, 1 and 10. Accuracy is (a) on held-out data, as the Methods say
    (leave-one-out; over single time points, or over flies, as the Methods do not say what is left
    out); (b) on the fitted data, as the code does. The walking variable has no definition in the
    Methods. The readings are (a) the code as it runs, absolute forward velocity above 0.2 standard
    deviations (its call to np.sqrt with two arguments ignores rotation); (b) the combined speed above
    0.2, which the code seems to intend; (c) either velocity above the movement threshold of Figure
    5B. A voxel counts when its value is at least 0.01, the threshold of the behavior mask (Results,
    Registering functional signals to the connectome; code). Reproduced when, for all four variables,
    fewer supervoxels pass for the unique contribution than for the single-variable model, under
    each reading of accuracy that can be computed.
- id: fig5a-state-not-unique
  statement: >-
    Locomotor state (walking or stopped) is not encoded uniquely anywhere in the brain, while forward
    velocity is encoded by a spatially organized subset of voxels.
  source: Results, Demixing the unique contribution of each velocity component to neural activity, paragraph 2; Figure 5A
  quote: >-
    forward velocity was encoded by a spatially organized subset of voxels, while locomotor state was
    not encoded uniquely anywhere in the brain
  criterion: >-
    Unique contributions as in fig5a-unique-maps-sparser, with its readings of accuracy and of the
    walking variable. A claim of absence, for which the paper names no test; its only threshold for
    such a map is 0.01 (Results, Registering functional signals to the connectome; code). "Anywhere"
    is read as (a) no supervoxel in the brain at or above 0.01; (b) fewer than 1% of them, the
    percentage being this reader's. Reproduced when the walking variable passes under (a) or (b) while
    forward velocity has more than 1% of supervoxels at or above 0.01. Not reproduced otherwise. The
    largest unique value for walking is reported either way.
  depends_on:
  - fig5a-unique-maps-sparser
- id: fig5a-forward-state-similar
  statement: >-
    Used alone, forward velocity and locomotor state give very similar maps.
  source: Results, Demixing the unique contribution of each velocity component to neural activity, paragraph 2; Figure 5A
  quote: >-
    the single variable forward walking and locomotor state (stopped versus walking) maps were very
    similar
  criterion: >-
    The single-variable maps of fig5a-unique-maps-sparser. The paper gives no measure of likeness; the
    Pearson correlation across supervoxels between the two maps is used here, as an assumption.
    Reproduced when it is above 0.8 and higher than that between the forward map and either
    rotational map; partially reproduced when it is only higher than those.
  depends_on:
  - fig5a-unique-maps-sparser
- id: fig5c-correlated-when-stopped
  statement: >-
    Below the movement threshold, the activity of all three functional regions (forward, left turn,
    right turn) is highly correlated with velocity, which suggests a brain-wide rise in activity at
    the start of movement.
  source: Results, Demixing the unique contribution of each velocity component to neural activity, paragraph 3; Figure 5B and 5C
  quote: >-
    we found that all three regions were highly correlated when the fly was stopped (below the
    threshold), strongly arguing for a wide-spread increase in neural activity associated with the
    initiation of movement
  criterion: >-
    The functional regions are the voxels with a unique contribution (fig5a-unique-maps-sparser) of
    forward, left or right velocity; the threshold is not given for Figure 5, and the 0.01 of the
    behavior mask (Results, connectome section; code) is used. Activity is averaged over each region,
    and its Pearson correlation with each velocity component is taken below that component's threshold,
    1.8 mm/s or 60 degrees/s (Figure 5B and 5C legends). The code has no script for this. Open are (a)
    time points pooled over flies, or (b) a correlation per fly, averaged. "Highly" has no number.
    Reproduced when, under one reading, all nine correlations (three regions, three components) are
    positive with p < 0.05 and, for each region, their mean is above that of the correlations with the
    two components that are not its own above the threshold. Partially reproduced when all nine are
    positive and significant only. The test in Figure 5C is not named.
  depends_on:
  - fig5a-unique-maps-sparser
- id: fig5c-one-component-when-moving
  statement: >-
    Above the movement threshold, each functional region is strongly correlated with one velocity
    component only.
  source: Results, Demixing the unique contribution of each velocity component to neural activity, paragraph 3; Figure 5C
  quote: >-
    when moving (above the threshold), each brain region had a different response to each of the three
    velocity variables, and as expected, each region had strong correlations with only one behavioral
    velocity component
  criterion: >-
    Regions, averages, readings (a) and (b) and thresholds as in fig5c-correlated-when-stopped, for
    time points above each component's threshold (Figure 5B and 5C legends). "Strong" has no number.
    Reproduced when, under one reading, each region's largest correlation is with its own component
    and is at least twice the next largest (this reader's factor). Partially reproduced when its own
    component is the largest in all three regions without that factor.
  depends_on:
  - fig5a-unique-maps-sparser
- id: figs6a-turning-voxels-connected
  statement: >-
    Clusters of voxels correlated with ipsilateral angular velocity are more strongly connected by
    synapses than expected by chance at the same distance (6.33 against 0.71 at 5 um, and 0.18 against
    0.01 at 100 um).
  source: Results, Registering functional signals to the connectome, paragraph 2; Figure S6A
  quote: >-
    voxels that were 5μm apart displayed an average normalized connection strength of 0.71, while
    voxels that are 100um apart have an average normalized connection strength of 0.01 ... they
    displayed a much higher connection strength of 6.33 and 0.18, respectively
  data: with_inputs
  expected:
  - quantity: normalized connectivity at 5 um, all clusters
    value: 0.71
    tolerance: 0.071
  - quantity: normalized connectivity at 100 um, all clusters
    value: 0.01
    tolerance: 0.001
  - quantity: normalized connectivity at 5 um, angular velocity r above 0.2
    value: 6.33
    tolerance: 0.633
  - quantity: normalized connectivity at 100 um, angular velocity r above 0.2
    value: 0.18
    tolerance: 0.018
  criterion: >-
    Methods, Parcellation of Functional Data and Connectivity of Functional Regions. 5000
    three-dimensional clusters (Ward, spatial constraint) from one fly's data, restricted to voxels
    with hemibrain synapses; cluster-averaged activity over nine flies correlated with ipsilateral
    turning; clusters above r = 0.2 kept (0.1 and 0.15 also shown). Connectivity of a pair is the
    product of pre-synapses in one and post-synapses in the other, summed over neurons, divided by
    the sum of the two volumes. Pairs are binned by centroid distance, in 10 um bins from 0 to 150
    (code, connectome_connectivity_across_distance_bins.py), and the null is 1000 bootstrap samples of
    as many pairs from all clusters. Open details follow. The one fly is not named; each of the nine is
    tried, or as many as can be run. The unit of volume is (a) voxels, as in the code, or (b) um3.
    "5 um" is the 0 to 10 bin; "100 um" is (a) the 90 to 100 bin or (b) the 100 to 110 bin. The code
    scales all three axes of a centroid by 2.6 um, where z is 5 um; true distances are used and the
    code's are a variant. Reproduced when, under one reading, connectivity exceeds the 97.5th
    percentile of the null at both distances and the four values are within tolerance. Partially
    reproduced when it exceeds the null at both without the values. The percentile is a standard
    choice, as the paper gives none.
- id: figs6b-forward-voxels-connected
  statement: >-
    Clusters of voxels correlated with forward velocity are also more strongly connected than expected
    by chance, over a wide range of distances.
  source: Results, Registering functional signals to the connectome, paragraph 2; Figure S6B
  quote: >-
    A similar pattern was seen when we selected for voxels that were significantly correlated with
    forward velocity, and was maintained across a wide range of distance bins
  data: with_inputs
  criterion: >-
    As figs6a-turning-voxels-connected, with forward velocity and the thresholds 0.1, 0.15 and 0.2
    (Methods; Figure S6B legend). "Wide range" has no number; it is read as at least half of the 15
    distance bins, this reader's choice. Reproduced when, at each threshold, connectivity exceeds the
    97.5th percentile of the null in at least 8 bins; partially reproduced when it does at one or two
    thresholds.
  depends_on:
  - figs6a-turning-voxels-connected
- id: fig6ab-dna02-overlap
  statement: >-
    The descending neuron DNa02, known to control turning, overlaps the ipsilateral turning map far
    more than most neurons do. Its Sorensen-Dice score is 0.0931, against a mean of 0.0043, and ranks
    6th of 24,691 hemibrain neurons.
  source: Results, Registering functional signals to the connectome, paragraph 3; Figure 6A and 6B
  quote: >-
    We calculated the Sørensen–Dice coefficient of overlap between these two masks as 0.0931, compared
    to an average of 0.0043 for randomly selected neurons ... DNa02 was the 6 th highest scoring neuron
    in the dataset
  data: with_inputs
  expected:
  - quantity: Dice score of DNa02
    value: 0.0931
    tolerance: 0.00931
  - quantity: mean Dice score of randomly selected neurons
    value: 0.0043
    tolerance: 0.00043
  - quantity: rank of DNa02 among 24,691 neurons
    value: 6
    tolerance: 1
  criterion: >-
    The behavior mask is the unique contribution of ipsilateral turning at or above 0.01 (Results;
    code, connectome_identify_neural_network.py), from fig5a-unique-maps-sparser. The neuron mask is
    the voxels of the common space holding at least one of its synapses (Results; the code's threshold
    is 1). Synapses are from hemibrain v1.2.1, moved to the FDA by JRC2018F and BIFROST (Methods). The
    Dice score is twice the intersection over the sum of the two masks. The mean for "randomly selected
    neurons" is (a) over all neurons, or (b) over the bootstrap samples of figs6c-dns-enriched. The
    code's mask is cropped to the hemibrain; whether it is also cut at the midline for single neurons
    is not said, and the code does so only for networks; both are shown. Reproduced when both scores
    and the rank are within tolerance. Partially reproduced when DNa02 is in the top 0.1% of neurons
    without the values. The tolerance on the rank is 10%, rounded up to a whole rank.
  depends_on:
  - fig5a-unique-maps-sparser
- id: fig6b-other-dns-high-rank
  statement: >-
    DNa04, DNa03 and DNb01 also overlap the ipsilateral turning map strongly, ranking 21st, 24th and
    31st of 24,691 neurons.
  source: Results, Registering functional signals to the connectome, paragraph 3; Figure 6B
  quote: >-
    with particularly high Sørensen-Dice scores associated with DNa04, DNa03, and DNb01, corresponding
    to ranks 21, 24, and 31 out of 24691 neurons respectively
  data: with_inputs
  expected:
  - quantity: rank of DNa04
    value: 21
    tolerance: 3
  - quantity: rank of DNa03
    value: 24
    tolerance: 3
  - quantity: rank of DNb01
    value: 31
    tolerance: 4
  criterion: >-
    Dice scores as in fig6ab-dna02-overlap. Table S1 holds two cells named DNb01_R; the rank is read
    as that of (a) the higher, or (b) the lower of them. Reproduced when all three ranks are within
    tolerance under one reading. Partially reproduced when all three neurons are in the top 1%. The
    tolerance is 10%, rounded up to a whole rank.
  depends_on:
  - fig6ab-dna02-overlap
- id: figs6c-dns-enriched
  statement: >-
    Descending neurons as a population overlap the turning map far more than random sets of neurons.
  source: Figure S6C legend; Results, Registering functional signals to the connectome, paragraph 3
  quote: >-
    Red line indicates the Sorenson Dice score for the Descending Neuron population, which greatly
    exceeds the null distribution (p<0.0001)
  statistics:
  - test: bootstrap distribution of the mean Dice score of random samples of neurons
    p: 0.0001
    p_relation: "<"
  data: with_inputs
  criterion: >-
    From the code (connectome_enriched_for_DNs.py), the mean Dice score (fig6ab-dna02-overlap) of the
    hemibrain neurons of types DNa, DNb, DNd, DNg, DNp, DNES, Giant_Fiber and MDN, against 10,000
    random samples of as many neurons. Reproduced when no sample reaches the descending neurons' mean
    (p < 0.0001); partially reproduced when p < 0.05.
  depends_on:
  - fig6ab-dna02-overlap
- id: fig6d-network-sizes
  statement: >-
    The search for networks behind the maps yields 48 cells for ipsilateral turning and 54 cells for
    forward velocity.
  source: Results, Identification of neural networks associated with walking, paragraph 2; Table S1; Figure 6D
  quote: >-
    We then imbedded the 48 cells in the ipsilateral turning network and the 54 cells in the forward
    velocity network within the same force-directed spring graph
  data: with_inputs
  expected:
  - quantity: cells in the ipsilateral turning network
    value: 48
    tolerance: 4.8
  - quantity: cells in the forward velocity network
    value: 54
    tolerance: 5.4
  criterion: >-
    Methods, Identification of Neural Networks Underlying Functional Signals. Neurons are pooled by a
    threshold on (1) the fraction of their synapses in the behavior mask and (2) their Dice score, each
    pool is pruned by connectivity, the networks inside the chosen contours of cell number and Dice
    score are merged, and the results of (1) and (2) are intersected. The threshold grids are in the
    code (connectome_identify_neural_network.py). The contours are chosen "at the inflection point",
    with no rule. The code has fewer than 50 cells and Dice above 0.25, for one of the four searches
    (mask index 1, synapse fraction); the others are given nowhere. The readings are (a) the code's two
    numbers for all four searches; (b) contours read from Figure S7A to S7D, right panels.
    Connectivity is (i) the average number of synapses with the pool (Methods), or (ii) that divided by
    each cell's total synapses (code). The turning count is 48 in the text and 59 in Table S1; a match
    to 59 within 10% counts as a second reading of the number. Reproduced when both networks match
    under one combination. In any case, the share of the Table S1 cells recovered is reported;
    partially reproduced when it is above half for both networks.
  depends_on:
  - fig5a-unique-maps-sparser
  - fig6ab-dna02-overlap
- id: fig6d-two-turning-subnetworks
  statement: >-
    The turning network consists of two subnetworks bridged by a single forward velocity network. One
    spans motor regions and contains five descending neurons; the other covers the Lateral Horn and
    contains none.
  source: Results, Identification of neural networks associated with walking, paragraph 2; Figure 6D and Figure S6E
  quote: >-
    We found the turning subnetwork comprised two distinct subnetworks that was bridged by a single
    forward velocity subnetwork ... and contained five DNs, while the other turning subnetwork covered a
    sensory processing and association region, the LH, and contained no DNs
  data: with_inputs
  criterion: >-
    The paper shows this in a force-directed layout and gives no rule for the division. Cells are those
    of Table S1, or the networks of fig6d-network-sizes; both are readings. Edges are hemibrain synapse
    counts. A division is found with Louvain communities at resolution 1 (a standard choice and an
    assumption, as the paper names no method). Reproduced when the turning cells fall mainly (at least
    80%) into two communities, one with all five descending neurons (DNa02, DNa03, DNa04 and two
    DNb01) and one made mainly of LH cells with none, and each has more synapses with the forward
    network than with the other. Partially reproduced when the division holds without the bridging.
  depends_on:
  - fig6d-network-sizes
- id: fig6d-networks-interconnected
  statement: >-
    The turning and forward velocity networks, though they lie in largely different regions of the
    brain, are highly interconnected by synapses.
  source: Results, Identification of neural networks associated with walking, paragraph 2; Figure 6D
  quote: >-
    although the turning and forward networks extend over substantially different regions of the brain
    ... the two networks are nonetheless highly interconnected
  data: with_inputs
  criterion: >-
    The number of hemibrain synapses between the turning and forward cells (Table S1, or the networks
    of fig6d-network-sizes; both are readings). The paper gives no number and no comparison. The
    readings of "highly" are (a) more than between random sets of hemibrain neurons of the same sizes;
    (b) more than between random sets matched for total synapses per cell. Each uses 1000 samples and
    the 97.5th percentile, as an assumption. Reproduced when both hold; partially reproduced when only
    (a) does.
  depends_on:
  - fig6d-network-sizes
- id: fig6e-forward-network-composition
  statement: >-
    The forward velocity network centers on the mushroom body. It holds 13 output neurons (MBONs), four
    dopaminergic neurons, five Crepine, five SMP and three Lateral Horn neurons, and the octopaminergic
    neuron OA-VPM3.
  source: Results, Identifying specific candidate neurons for circuit dissection, paragraph 1; Figure 6E; Table S1
  quote: >-
    The forward velocity network contained 13 Mushroom-Body Output-Neurons (MBONs), four dopaminergic
    neurons (DANs), five Crepine neurons (CRE), five SMP neurons (SMP), and three Lateral Horn neurons
  data: with_inputs
  expected:
  - quantity: mushroom body output neurons
    value: 13
    tolerance: 1.3
  - quantity: dopaminergic neurons
    value: 4
    tolerance: 0.4
  - quantity: Crepine neurons
    value: 5
    tolerance: 0.5
  - quantity: SMP neurons
    value: 5
    tolerance: 0.5
  - quantity: Lateral Horn neurons
    value: 3
    tolerance: 0.3
  criterion: >-
    Counted in the forward network of fig6d-network-sizes. The counts are of (a) cell types, both
    sides together, which is what the forward list of Table S1 gives (13, 4, 5, 5 and 3); or (b)
    cells, for which that list gives 15, 7, 7, 7 and 4. Reproduced when all five numbers match under
    (a), computed from the data; a count in Table S1 alone tests the paper's bookkeeping and does not
    reproduce the claim. Partially reproduced when MBONs are the largest group of the recovered
    network and dopaminergic PPL1 neurons are present.
  depends_on:
  - fig6d-network-sizes
- id: fig6e-forward-network-no-dns
  statement: The forward velocity network contains no descending neurons, unlike the turning network.
  source: Discussion, Bridging brain-wide activity to networks and neurons, paragraph 3; Table S1
  quote: >-
    In contrast to the rotational velocity network, the forward velocity network contained no DNs
  data: with_inputs
  criterion: >-
    The number of descending neurons (types as in figs6c-dns-enriched) in each network of
    fig6d-network-sizes. A claim of absence settled by a count. Reproduced when the forward network has
    none and the turning network has at least one, under the reading adopted there; not reproduced
    otherwise. The count under each reading is shown.
  depends_on:
  - fig6d-network-sizes
- id: fig6f-three-dns-receive-network-input
  statement: >-
    Three descending neurons of the turning network, DNa02, DNa03 and DNa04, receive hundreds of
    synapses from many cells of the network, with substantial overlap in their inputs.
  source: Results, Identifying specific candidate neurons for circuit dissection, paragraph 2; Figure 6F
  quote: >-
    we focused on the three with substantial connectivity with other neurons in the network: DNa02,
    DNa03, and DNa04 ... These DNs receive hundreds of synaptic inputs from many cells in the network,
    with substantial overlap in their synaptic inputs
  data: with_inputs
  criterion: >-
    Hemibrain synapses onto each of the three from the other turning cells (Table S1, or the network of
    fig6d-network-sizes; both are readings). "Hundreds" is read as at least 200 synapses in total per
    descending neuron. "Many" and "substantial" have no numbers; at least 10 input cells each, and at
    least one third of the input cells of each pair shared (of the smaller set), are this reader's.
    No minimum synapse count for an input is given; (a) 1 and (b) 5 synapses are run. Reproduced when all
    three parts hold under one reading; partially reproduced when the first does.
  depends_on:
  - fig6d-network-sizes
- id: figs7-candidates-not-replaceable
  statement: >-
    Replacing a neuron of the turning network by the neuron most similar in shape lowers the overlap
    with the turning map and the number of synapses with the network.
  source: Discussion, Bridging brain-wide activity to networks and neurons, paragraph 2; Figure S7E to S7H
  quote: >-
    an NBLAST-based analysis demonstrated that these neurons cannot be replaced by alternative neurons
    with similar morphology without a reduction in Sorenson-Dice and network synapse counts
  data: with_inputs
  criterion: >-
    Methods, Comparing Identified Neural Network with Next Most Similar Candidates. Each turning cell is
    replaced by the hemibrain neuron with the highest pairwise NBLAST score that is not in the network
    or already used, and the differences in Dice score and in synapses with the original network are
    taken (new minus original). The paper names no test, and Figure S7E and S7F show some positive
    differences, so the claim is read as one about the group. Reproduced when the median of both
    differences is below zero and more than half of the cells have a reduction in each; partially
    reproduced for one of the two. The order in which cells are replaced, which can decide which neuron
    is already used, is not given; the order of Table S1 is taken as a standard choice.
  depends_on:
  - fig6d-network-sizes
  - fig6ab-dna02-overlap
EOF
python tools/claims_check.py claims/brezovec-2022.yaml paper/10.1016-j.cub.2023.12.063.txt
grep -nE "—|–" claims/brezovec-2022.yaml; grep -niw rather claims/brezovec-2022.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/brezovec-2022.yaml'))['claims'];ids={c['id'] for c in d}
print(len(d),*[ (k,sum(k in c for c in d)) for k in('quote','statistics','criterion','expected')])
print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
print(sum(c.get('data')=='with_inputs' for c in d))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/brezovec-2022.yaml';s=open(p).read()
s=s.replace("Sørensen–Dice","Sørensen-Dice")
a="""    these temporal kernels are dominated by bonafide walking bouts, rather than small ball movements,
    as thresholding behavior to 0.75 s.d. ... had little effect on the observed filters"""
assert a in s
s=s.replace(a,"""    these temporal kernels are dominated by bonafide walking bouts ... as thresholding behavior to 0.75
    s.d. ... had little effect on the observed filters""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/brezovec-2022.yaml paper/10.1016-j.cub.2023.12.063.txt
grep -nE "—|–" claims/brezovec-2022.yaml; grep -niw rather claims/brezovec-2022.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/brezovec-2022.yaml` with 52 claims. It passes `claims_check.py` with 0 problems, and nothing is committed.

**Text read**
- **Paper:** the PubMed Central author manuscript (PMC13747254), full text with STAR Methods. I did not read the version of record.
- **Supplement:** Figures S1 to S7 and Table S1. I viewed S2 to S7 as images.
- **Code:** `lukebrez/brezovec_topography` at commit bc5b65c.
- **Dataset:** only its archive title and description. `attempts/brezovec-2022-01.yaml` already exists; I did not open it.

**Counts**

| Item | Claims |
|---|---|
| Quote | 52 |
| Criterion | 52 |
| Expected values | 13 |
| Statistics | 1 (descending-neuron enrichment, p < 0.0001) |
| Need outside data (neuropil atlas or hemibrain connectome) | 36 |

**Details the paper leaves open, with the readings named**
- **Correlation maps:**
  - supervoxel or voxel map
  - forward velocity signed or clipped at zero
  - any significant correlation or positive only
  - brain volume as atlas regions or a brain mask
- **Movement threshold (0.75 s.d.):** pooled over flies or averaged per fly, signed or clipped.
- **Temporal filters:**
  - notch width is not given, so three are run
  - "strongest 40%" by filter peak or by instantaneous correlation
  - a region's time as mode, median or an early percentile
- **Linear models:**
  - held-out accuracy (Methods) or fitted accuracy (code)
  - what is left out: time points or flies
  - three definitions of "walking"; the code's line ignores rotation
- **Connectome clusters:** which fly was used, volume in voxels or µm³, and which distance bin "100 µm" means.
- **Networks:** the contour rule is not stated, so either the code's cut-offs (given for one of four searches) or the contours in Figure S7. Connectivity is raw or normalized.
- **Qualitative wording:** "strong", "nearly all", "layers", "gradients" and similar have no measure in the paper. The cut-offs there are mine, and most are marked in the criteria as assumptions or as this reader's choice. The second reader should look at these first.

**Inconsistencies in the paper, noted in the file**
- The text gives 48 turning cells; Table S1 lists 59.
- The text cites Figure 2G for the Nodulus; its legend says Ellipsoid Body.
- The forward-network counts (13 output neurons and so on) match Table S1 by cell type, not by cell.

**Missing**
- **Main figures:** the images of Figures 1 to 7 were not supplied, only their legends. No values were read from them, and the Figure 5C significance stars, whose test is unnamed, are not recorded.
- **Code:** the repository has no script for peak times and filter widths, the Figure 1D categories, the Figure 5B to 5E regions or the NBLAST comparison.

## End of run

26 turns, 5 minutes, $2.14 at API prices, result: success.
