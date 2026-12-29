# trepka-2022 · claims · run 52437960544

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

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
ls -la paper claims tools; wc paper/*.txt; grep -rl x3ffbg7p2 . --include=* | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls tools | head -50; ls papers/datasets/trepka* claims/trepka*; cat papers/datasets/trepka-2022.yaml; tail -60 claims/andreassen-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import glob
for f in glob.glob('paper/*.txt'):
    s=open(f).read(); print(f,len(s)); print(s[:3000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
s=open('paper/10.7554-elife.79322.txt').read(); print(s[5500:34000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
s=open('paper/10.7554-elife.79322.txt').read(); print(s[34000:62500])
E
```

**Agent calls Bash**

```bash
python - <<'E'
s=open('paper/10.7554-elife.79322.txt').read(); print(s[62500:])
E
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py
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

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone --filter=blob:none --no-checkout https://github.com/et22/functional_connections_macaque_v1 r 2>&1 | tail -3; cd r && git log --oneline | head; git ls-tree -r -l HEAD | awk '{print $4,$5}' | head -200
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
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && git diff --stat 39dda9d d842b5e; git show 39dda9d:README.md; for f in config.m run_all.m compute_ccgs.m analysis/analyze_ccgs.m analysis/xcorr_gm.m analysis/jitter.m analysis/get_significant_ccgs.m analysis/ccg_to_attributes.m postprocess.m compute_clusters.m; do echo "=== $f"; git show 39dda9d:$f; done
```

```
README.md | 5 ++++-
 1 file changed, 4 insertions(+), 1 deletion(-)
# Functional Connections Among Neurons within Single Columns of Macaque V1
## Overview
This repository contains code for analyzing cross-correlations between the spikes trains of pairs of neurons in macaque V1 and generating the figures for the paper, [Functional Connections Among Neurons within Single Columns of Macaque V1](https://www.biorxiv.org/content/10.1101/2022.02.18.481095v1).

## Data format 
Here, we include intermediate data files in the `output` directory that can be used to replicate all figures. The intermediate files contain the cross-correlograms for all pairs of neurons and the output of clustering these cross-correlograms. 

## Reproducing figures
To reproduce all figures, clone the repo and run `plot_all.m` in MATLAB and `plot_figures123.ipynb` in Jupyter Notebook or VS code. Note that the boxplots in plot_figure5 require MATLAB 2022a or later, but all other plots work in earlier versions of MATLAB as well. 

## Reproducing all analyses from raw data
Raw data has been deposited as described in the publication, and can be used to reproduce the results.

The main directory contains all scripts necessary to compute, cluster, postprocess, and plot CCGs. The `run_all` function executes each of these scrips in the order in which they should be executed. To reproduce all figures from the raw data, place raw data in a directory named `data` and then run `run_all.m`  Note that the computation of jitter-corrected CCGs can take a substantial amount of time, so CCG analyses were run in parallel on multiple CPUs prior to running the other scripts. 

## Code organization 
Here, we describe each of the scripts in the main directory: 
* `config` stores constants for the analyses
[... 684 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && for f in helpers/prop_test.m helpers/z_prop_test.m helpers/split_layers_at_mean.m helpers/sort_clusters_by_lag.m helpers/w_k.m helpers/within_cluster_ss.m plot_figure4.m plot_figure5.m; do echo "=== $f"; git show 39dda9d:$f; done
```

```
=== helpers/prop_test.m
function [h,p, chi2stat,df] = prop_test(X , N)
    df=1; % 2 samples
    
    % Observed data
    n1 = X(1);
    n2 = X(2);
    N1 = N(1);
    N2 = N(2);
    
    % Pooled estimate of proportion
    p0 = (n1+n2) / (N1+N2);
    
    % Expected counts under H0 (null hypothesis)
    n10 = N1 * p0;
    n20 = N2 * p0;
    observed = [n1 N1-n1 n2 N2-n2];
    expected = [n10 N1-n10 n20 N2-n20];
    
    % Standard Chi-square test
[... 629 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && for f in plot_figures67.m plot_figureS6.m; do echo "=== $f"; git show 39dda9d:$f; done; git show 39dda9d:plot_figures123.ipynb > ../nb.ipynb; python - <<'E'
import json
nb=json.load(open('../nb.ipynb'))
for i,c in enumerate(nb['cells']):
    print('#### cell',i,c['cell_type']); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('  >>OUT',list(o.get('data',{}).keys()),t[:1500])
E
```

```
<persisted-output>
Output too large (57.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d4da89d-2572-452a-9791-337a25835453/tool-results/biv2eh8hj.txt

Preview (first 2KB):
=== plot_figures67.m
%% This script generates plots for figures 6-7 regarding the distribution of clusters across layers.
%% load cluster output
flag = config();

for group_idx = 1:flag.group_cnt
clearvars -except flag group_idx

load(flag.cluster_output(group_idx), 'clust_data');
load(flag.postproc_output(group_idx), 'ccg_data');

if ~exist(flag.figure_dir, 'dir')
    mkdir(flag.figure_dir)
end

flag.figure_dir = flag.figure_dir + "fig67_";
[... 45 more lines not kept]
```

**Agent**

The full text is complete (Methods included) and the paper's code is readable at the archived commit; I'm finishing the code read, then I'll write the claims.

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && git show 39dda9d:plot_figures67.m | sed -n 40,240p
```

```
%overall params
cl_labels = ["2/3", "4a/b", "4c\alpha", "4c\beta", "5", "6", "WM"];
sc_labels = ccg_data.sc_labels;
moe_crit = .95;
chi_crit = .05/24;
lab = 'cl';
% figure 6
%spec params
pre_layers = ["4c\alpha"];
post_layers = ["4c\alpha"];
figpath="4ca + 4ca";
half_sub = true;
plot_subplot(pre_layers, post_layers, figpath, moe_crit, chi_crit, cl_labels, ccg_data, cmap, clust_data, half_sub, final_idx, lab)

%spec params
pre_layers = ["4c\beta"];
post_layers = ["4c\beta"];
figpath="4cb+4cb";
half_sub = true;
plot_subplot(pre_layers, post_layers, figpath, moe_crit, chi_crit, cl_labels, ccg_data, cmap, clust_data, half_sub, final_idx, lab)
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && python - <<'E' | head -c 48000 > nb.txt
import json
nb=json.load(open('nb.ipynb'))
for i,c in enumerate(nb['cells']):
    print('#### cell',i,c['cell_type']); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('  >>OUT',list(o.get('data',{}).keys()),t[:1200])
E
wc -c nb.txt; head -c 26000 nb.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && tail -c +26000 nb.txt
```

```
43890 nb.txt
#### cell 0 markdown
# Functional connections among neurons withing single columns of Macaque V1
This notebook generates the plots for figures 1, 2 and 3 and supplemental figures 1-4 of the manuscript, *Functional connections among neurons withing single columns of Macaque V1*. This notebook plots the relationship between CCG peak and lag and cortical distance and tuning similarity and demonstrates the methods used to compute these metrics. 
#### cell 1 markdown
### Section 1: Setup constants and helper functions
#### cell 2 markdown
First, we import the necessary dependencies. 
#### cell 3 code
import seaborn as sns
import pandas as pd
import numpy as np
import scipy
import matplotlib
import warnings
import statsmodels.api as sm
import matplotlib.pyplot as plt

from scipy.stats import spearmanr, linregress
from scipy import stats
[... 526 more lines not kept]
```

```
elihood:                -22720.
No. Observations:               10246   AIC:                         4.545e+04
Df Residuals:                   10242   BIC:                         4.548e+04
Df Model:                           3                                         
Covariance Type:            nonrobust                                         
==============================================================================
                 coef    std err          t    
#### cell 17 markdown
#### Fit related linear regressions
#### cell 18 code
data = pd.DataFrame({"med. peak": np.squeeze((ccg_curr_half['peaks'])),
              "avg. |time lag| (ms)": np.squeeze(np.abs(ccg_curr_half['peak_lag'])),
              "vert. pair distance ($\mu$m)": np.squeeze(ccg_curr_half['pair_distance']),
              "$r_{ori}$": np.squeeze(ccg_curr_half['r_ori']), "put. cell type": np.squeeze(ccg_curr_half['pre_sc'])})

print("========================No standardization========================")
run_linear_regression(data, "avg. |time lag| (ms)", "vert. pair distance ($\mu$m)", "$r_{ori}$")
run_linear_regression(data, "med. peak", "vert. pair distance ($\mu$m)", "$r_{ori}$", exclude_outliers=True)

print("\n\n========================No Interaction========================")
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && git show 39dda9d:plot_figureS6.m | head -c 6000
```

```
%% This script generates plots for the supplement regarding the distribution of clusters 
% across layers. 

%% load cluster output
flag = config();

for group_idx = 1:flag.group_cnt
    clearvars -except flag group_idx
    
    load(flag.cluster_output(group_idx), 'clust_data');
    load(flag.postproc_output(group_idx), 'ccg_data');
    
    if ~exist(flag.figure_dir, 'dir')
        mkdir(flag.figure_dir)
    end
    
    flag.figure_dir = flag.figure_dir + "figS6_";

    %% subsetting ccg_data based on significance
    ccg_data = ccg_data.ccg;
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && which pdftotext pdftoppm; python -c "import fitz" 2>&1; python -c "import pypdf" 2>&1; python - <<'E'
import json,base64
nb=json.load(open('nb.ipynb'))
import os
os.makedirs('figs',exist_ok=True)
for i in (10,11,14,16,18,20,22):
    n=0
    for o in nb['cells'][i].get('outputs',[]):
        d=o.get('data',{}).get('application/pdf')
        if d:
            open(f'figs/{i}_{n}.pdf','wb').write(base64.b64decode(d if isinstance(d,str) else ''.join(d))); n+=1
    print(i,n)
for i in (16,18):
  for o in nb['cells'][i]['outputs']:
    t=''.join(o.get('text',[]))
    import re
    for l in t.split('\n'):
        if re.match(r'(=====.*[A-Za-z]|.*Linear Reg|const|x\d|.*R-squared|No\. Obs|peak vs|lag vs|\t)|\[',l): print(l)
E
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
10 0
11 0
14 5
16 10
18 0
20 5
22 4
[0.00832735 0.01312494 0.00451195]
[0.00832735 0.01312494 0.00451195]
[1mLinear Regression: avg. |time lag| (ms) = b_0 + b_1*vert. pair distance ($\mu$m) b_2*$r_{ori}$ + interaction [0m
[0.00000000e+000 4.66530066e-198 5.31070261e-030 6.70870812e-001]
Dep. Variable:                      y   R-squared:                       0.191
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && python - <<'E'
import re,zlib,glob
for f in sorted(glob.glob('figs/*.pdf')):
    b=open(f,'rb').read(); out=[]
    for m in re.finditer(rb'stream\r?\n(.*?)\r?\nendstream',b,re.S):
        try: s=zlib.decompress(m.group(1))
        except Exception: s=m.group(1)
        if b' Tj' in s or b' TJ' in s:
            for t in re.findall(rb'\((.*?)\) Tj|\[(.*?)\] TJ',s):
                x=t[0] or b''.join(re.findall(rb'\((.*?)\)',t[1])); out.append(x.decode('latin1').replace('\x00',''))
    print(f,'|'.join(out)[:900])
E
```

```
figs/14_0.pdf "100|0|100|time lag \(ms\|"0.005|0.000|0.005|0.010|0.015|0.020|lag = 0 ms |peak = 0.019
figs/14_1.pdf "100|0|100|time lag \(ms\|"0.005|0.000|0.005|0.010|lag = 3 ms |peak = 0.011
figs/14_2.pdf "100|0|100|time lag \(ms\|0.00|0.02|0.04|0.06|0.08|Uncorrected CCG|Jittered CCG|Corrected CCG|Noise Distribution
figs/14_3.pdf 0|10|20|peak > x std. above noise|0|5000|10000|15000|20000|25000|30000|number of pairs|all, n = 68579||lag|<=10, n = 33519|sig., n = 10246
figs/14_4.pdf "10|"5|0|trough < x std. below noise|0|2500|5000|7500|10000|12500|15000|number of pairs|all, n = 68579||lag|<=10, n = 15783|sig., n = 136
figs/16_0.pdf 0|200|400|600|800|1000|v|e|r|t|.| |p|a|i|r| |d|i|s|t|a|n|c|e| |\(|¼|m|\)|1.0|1.5|2.0|2.5|3.0|3.5|4.0|4.5|avg. |time lag| \(ms\|n|=|1|0|2|4|6|,|r|s|=| |0|.|4|2|,|p|s|=| |0|.|0|0|e|+|0|0|,|b|1|=| |2|.|5|8|e|-|0|3
figs/16_1.pdf "0.2|0.0|0.2|0.4|0.6|0.8|r|o|r|i|1.50|1.75|2.00|2.25|2.50|2.75|3.00|3.25|3.50|avg. |time lag| \(ms\|n|=|1|0|2|4|6|,|r|s|=| |-|0|.|2|2|,|p|s|=| |4|.|2|8|e|-|1|1|5|,|b|1|=| |-|1|.|4|9|e|+|0|0
figs/16_2.pdf 0|200|400|600|800|1000|v|e|r|t|.| |p|a|i|r| |d|i|s|t|a|n|c|e| |\(|¼|m|\)|0.012|0.014|0.016|0.018|0.020|0.022|0.024|med. peak|n|=|1|0|2|4|6|,|r|s|=| |-|0|.|3|4|,|p|s|=| |5|.|4|5|e|-|2|8|0|,|»|=| |4|.|5|1|e|-|0|3
figs/16_3.pdf "0.2|0.0|0.2|0.4|0.6|0.8|r|o|r|i|0.012|0.014|0.016|0.018|0.020|0.022|med. peak|n|=|1|0|2|4|6|,|r|s|=| |0|.|4|4|,|p|s|=| |0|.|0|0|e|+|0|0|,|b|1|=| |8|.|5|1|e|-|0|3
figs/16_4.pdf 0|200|400|600|800|1000|v|e|r|t|.| |p|a|i|r| |d|i|s|t|a|n|c|e| |\(|¼|m|\)|0.15|0.20|0.25|0.30|0.35|0.40|0.45|0.50|0.55|r|o|r|i|n|=|1|0|2|4|6|,|r|s|=| |-|0|.|3|,|p|s|=| |5|.|5|6|e|-|2|1|5|,|b|1|=| |-|1|.|8|5|e|-|0|4
figs/16_5.pdf "0.2|0.0|0.2|0.4|0.6|0.8|r|o|r|i|300|350|400|450|500|v|e|r|t|.| |p|a|i|r| |d|i|s|t|a|n|c|e| |\(|¼|m|\)|n|=|1|0|2|4|6|,|r|s|=| |-|0|.|3|,|p|s|=| |5|.|5|6|e|-|2|1|5|,|b|1|=| |-|2|.|0|1|e|+|0|2
figs/16_6.pdf "500|0|500|v|e|r|t|.| |p|a|i|r| |d|i|s|t|a|n|c|e| |\(|¼|m|\)| |d|i|f|f|.|"0.004|
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml
H = '''# Claims for Trepka, Zhu, Xia, Chen & Moore (2022), eLife, doi:10.7554/elife.79322, "Functional
# interactions among neurons within single columns of macaque V1".
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md. The dataset's data were not looked at.
#
# Text read: the version of record, full text from PubMed Central (PMC9662816, JATS XML flattened),
# with its Results, legends, Methods, Tables 1 and 2 and the legends of the figure supplements
# (2-1 to 2-3, 3-1, 3-2 and 5-1). eLife prints these inside the article, and the text cites no
# other supplement. No PDF or figure image was supplied, so values that appear only as marks in a
# figure (the class percentages of Figure 4c, the bars of Figures 5d, 6 and 7) are not given here.
#
# Code read: https://github.com/et22/functional_connections_macaque_v1 at commit 39dda9d, the
# revision the paper archives (swh:1:rev:39dda9dffab8f6e54069fb6514d2230200412472). MATLAB scripts
# compute the CCGs (compute_ccgs.m, analysis/), their attributes (postprocess.m), the clusters
# (compute_clusters.m) and Figures 4 to 7; plot_figures123.ipynb makes Figures 1 to 3 and holds its
# printed outputs and figures, which were read. The .mat files under output/ are Git LFS pointers
# and were not fetched. File names in the criteria are files of this repository.
#
# Data the paper used: 2 anesthetized adult male rhesus macaques, 5 sessions (M1 sessions 1 to 3,
# opercular V1; M2 sessions 4 and 5, calcarine V1), one Neuropixels 3A probe, 384 contacts,
# Kilosort2 and Phy; 802 visually responsive neurons (115 to 221 per session). Drifting Gabor
# gratings, 36 directions in 10 degree steps, 4 spatial frequencies (0.5, 1, 2, 4 cycles/deg), 1 s
# each, 5 or 10 repeats, 0.25 s blank. The code indexes conditions as 36 directions by 4 spatial
# frequencies by 3 eye conditions (ccg_to_attributes.m), and its trials start 100 ms before the
# stimulus (config.m, start_time 500 for "400 ms after stimulus onset"), in 1 ms bins. Variables:
# spike trains by trial, condition, cell depth, layer, modulation ratio.
#
# Conventions used by several criteria:
# - One CCG per pair. The code computes each pair in both directions; Figures 2 and 3 use one of
#   them (peak lag is taken as its absolute value), Figures 5 to 7 a direction drawn at random
#   (rng(2)), except where a criterion fixes the reference neuron.
# - Direction of lag. By the Methods formula a positive lag means that the reference neuron fires
#   first. analysis/xcorr_gm.m stores lags from +100 to -100 in this sense, and the plotting code
#   draws the stored order on an axis from -100 to 100 (-10 to 10 in plot_figure4.m), so its axis is
#   mirrored. helpers/sort_clusters_by_lag.m orders the classes by mean absolute lag, which does not
#   tell forward from reverse. Criteria on forward and reverse classes follow the Methods and the
#   text (forward means the reference neuron leads); the mirrored labels are shown as a variant.
'''
C=[]
def c(id,statement,source,quote=None,**k):
    d=dict(id=id,statement=statement,source=source)
    if quote: d['quote']=quote
    for f in ('inferred','statistics','expected','criterion','depends_on'):
        if f in k: d[f]=k.pop(f)
    assert not k,k
    C.append(d)
def e(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u: d['unit']=u
    return d
def s(p,rel=None,**k):
    d={x:k[x] for x in('about','test','statistic') if x in k}; d['p']=p
    if rel: d['p_relation']=rel
    d.update({x:k[x] for x in('corrected','n') if x in k}); return d
T5=1e-5
SIG='fig1d-significant-ccgs'; RO='signal-correlation-means'; CL='fig4-four-classes'; SC='simple-complex-counts'; LAY='fig5s1-classes-differ-across-layers'

c('neuron-and-pair-yield','Five sessions (3 in M1, 2 in M2) give 802 visually responsive neurons, 115 to 221 per session, and 68,579 simultaneously recorded pairs, 6,555 to 24,310 per session.',
 'Results, Identifying functional interactions within single columns of visual cortex, paragraphs 1 and 2',
 'In each of the 5 experimental sessions (3 in M1, 2 in M2), we measured the visual responses of 115–221 simultaneously recorded neurons to drifting gratings presented at varying orientations (total = 802 neurons) ... CCGs were computed from the spike trains of 68,579 pairs of simultaneously recorded neurons (6,555–24,310 pairs/session, Methods)',
 expected=[e('neurons, all sessions',802,80.2,'neurons'),e('fewest neurons in a session',115,11.5,'neurons'),e('most neurons in a session',221,22.1,'neurons'),e('pairs, all sessions',68579,6858,'pairs')],
 criterion='Count the included neurons per session and all unordered pairs within a session. Open. The paper says neurons are visually responsive and have a minimum firing rate of 3 spikes/s (Methods, Data acquisition and spike sorting), but gives no test of visual responsiveness and no window for the rate; compute_ccgs.m takes the neurons from a stored flag, data.Cluster_Included. Readings are (a) that flag, if the dataset has it, or all neurons deposited if it holds only the included ones; (b) neurons with a mean rate of at least 3 spikes/s over the stimulus. Reproduced when all four counts are within tolerance under one reading.')
c('fig1b-contacts-per-neuron','The dense contacts give several measurements of each neuron\'s waveform, 4.52 on average.',
 'Results, Identifying functional interactions within single columns of visual cortex, paragraph 1; Figure 1a and 1b',
 'The dense spacing between electrode contacts provided multiple measurements of the waveforms from individual neurons (mean = 4.52 measurements)',
 expected=[e('mean number of waveform measurements per neuron',4.52,0.45,'contacts')],
 criterion='Mean over the included neurons of the number of contacts on which the waveform is measured. Open. Neither the paper nor its code says what amplitude counts as a measurement, and no passage suggests a value, so the claim can be tested only if the dataset stores this count or the contacts of each neuron.',
 depends_on=['neuron-and-pair-yield'])
c(SC,'Of 802 neurons 236 are simple and 566 complex, a ratio of 1 to 2.4.',
 'Results, Identifying functional interactions within single columns of visual cortex, paragraph 1',
 'The ratio of simple to complex neurons, respectively, was 1:2.4; 236/802 neurons were simple, and 566/802 neurons were complex',
 expected=[e('simple neurons',236,23.6,'neurons'),e('complex neurons',566,56.6,'neurons')],
 criterion='Simple when the modulation ratio F1/F0 is above 1, complex otherwise. F1 is the amplitude at the temporal frequency of the grating and F0 the constant component of the response to the preferred orientation, at the preferred spatial frequency (Methods, Single neuron properties). compute_ccgs.m reads the ratio from a stored variable, MI_max, and applies the threshold of 1. Open. The bin width of the response, whether F0 has the baseline removed, whether the 30 ms latency offset given for the mean rate also applies here, and how the preferred condition is chosen across eye conditions. Readings are (a) the stored ratio, if the dataset has it; (b) the ratio computed as the Methods say, on the trial-averaged response in 1 ms bins from 30 ms after onset for the length of the stimulus, no baseline removed. Reproduced when both counts are within tolerance under one reading.',
 depends_on=['neuron-and-pair-yield'])
c(SIG,'Of 68,579 pairs, 10,246 (about 15%) have a significant CCG, 755 to 3,022 per session.',
 'Results, Identifying functional interactions within single columns of visual cortex, paragraph 2; Figure 1d; Discussion, Functional interactions and synaptic connectivity, paragraph 1',
 'Using these criteria, a total of 10,246 significant CCGs were obtained from all recording sessions ( Figure 1d ), with each session yielding 755–3,022 significant CCGs',
 expected=[e('significant CCGs, all sessions',10246,1025,'pairs'),e('significant CCGs as a percentage of pairs',14.94,1.49,'%'),e('fewest significant CCGs in a session',755,75.5,'pairs'),e('most significant CCGs in a session',3022,302,'pairs')],
 criterion='Methods, Cross-correlograms. Spikes 0.4 to 1 s after stimulus onset, all presentations, in 1 ms bins holding 0 or 1 (config.m and analyze_ccgs.m, samples 500 to 1100). The CCG is the count of coincidences at each lag from -100 to 100 ms over the geometric mean of the two neurons\' spike counts in the overlapping bins (xcorr_gm.m, equal to the Methods formula with its triangular correction). The jittered CCG is the same measure on the expected spike trains under a 25 ms jitter window (Harrison and Geman; analysis/jitter.m), and is subtracted. Significant when the maximum over all lags lies within 10 ms of zero and exceeds the mean of the flanks (50 to 100 ms on either side) by more than 7 of their standard deviations, which must be above 0 (get_significant_ccgs.m; its flanks are lags 50 to 100 on one side and 51 to 100 on the other). Reproduced when all expected values are within tolerance. The code notebook prints 755, 3022, 2453, 1690 and 2326 for sessions 1 to 5, for reference.',
 depends_on=['neuron-and-pair-yield'])
c('table2-inhibitory-ccgs-rare','CCGs with significant troughs are far rarer than CCGs with significant peaks. At 7 standard deviations 136 pairs have a trough and 10,246 a peak.',
 'Table 2 and its note; Methods, Cross-correlograms, last paragraph',
 '136 CCGs had troughs that were more than 7 SD below noise whereas 10,246 CCGs had peaks that were more than 7 SD above noise',
 expected=[e('pairs with a peak more than 7 SD above noise',10246,1025,'pairs'),e('pairs with a trough more than 7 SD below noise',136,13.6,'pairs'),e('pairs with a peak more than 5 SD above noise',18739,1874,'pairs'),e('pairs with a trough more than 5 SD below noise',603,60.3,'pairs')],
 criterion='Same CCGs and noise as '+SIG+'. For troughs, the minimum over all lags from -100 to 100 ms must lie within 10 ms of zero and be below the flank mean by more than the stated number of standard deviations (plot_figure1_inhib_ccgs in plot_figures123.ipynb). Reproduced when all four counts are within tolerance; partially reproduced when the peak count at 7 SD is within tolerance and troughs at 7 SD are at least 40 times rarer. The Methods say troughs are "approximately 40x lower", while Table 2 gives a ratio of 75 at 7 SD (52 at 6 SD, 31 at 5 SD), an inconsistency of the paper; the table decides.',
 depends_on=[SIG])
c('double-counted-spikes-rare','Only 7 of the 68,579 pairs share more than 20% overlapping spikes, so spike-sorting artifacts contribute less than 0.5% of the sharply synchronous class.',
 'Methods, Data acquisition and spike sorting',
 'Out of the total 68,579 pairs of neurons included in this current study, we found that only 7 pairs shared more than 20% overlapping spikes',
 expected=[e('pairs sharing more than 20% overlapping spikes',7,1,'pairs')],
 criterion='Overlapping spikes are those of two neurons within 50 um whose peak times differ by at most 5 samples at 30 kHz (0.167 ms) (Methods). Tolerance is one pair, as 10% of 7 is below one. Open. The paper does not say what the 20% is a share of, and the repository has no code for it. Readings are the share of (a) the spikes of the neuron with fewer spikes, (b) the spikes of either neuron, (c) the spikes of both together. Needs spike times at the sampling rate; 1 ms bins cannot test it.',
 depends_on=['neuron-and-pair-yield'])
c('fig2b-lag-grows-with-distance','Among significantly correlated pairs the absolute peak lag grows linearly with vertical distance, by 1.3 ms per 500 um (r = 0.42).',
 'Results, Variation in the synchrony and strength of functional interactions within cortical columns; Figure 2b',
 'This change could be fit with a linear function ( r =0.42; p<10 –5 ) in which the (absolute) peak lag increased at a rate of 1.3 ms / 500 µm of vertical distance',
 statistics=[s(T5,'<',test='correlation of absolute peak lag with vertical distance',statistic='r = 0.42',n='10,246 significantly correlated pairs')],
 expected=[e('slope of absolute peak lag on distance',1.3,0.13,'ms per 500 um'),e('correlation of absolute peak lag with distance',0.42,0.042)],
 criterion='Over all significant CCGs, one per pair, a least-squares line of absolute peak lag on vertical distance (absolute difference of the two depths), no outliers removed (Methods, Statistical analyses). Which correlation r is, the paper does not say; plot_joint in plot_figures123.ipynb uses Spearman, which is followed, with Pearson shown. The fit is to pairs, not to the plotted decile means. Reproduced when both values are within tolerance and p < 1e-5.',
 depends_on=[SIG])
c('fig2c-efficacy-decays-with-distance','Among significantly correlated pairs the peak efficacy decays exponentially with vertical distance, falling by half within 154 um (r = -0.34).',
 'Results, Variation in the synchrony and strength of functional interactions within cortical columns; Figure 2c',
 'This effect could be fit with an exponential decay function ( r =–0.34; p<10 –5 ) in which the peak efficacy decreased by half within 154 µm',
 statistics=[s(T5,'<',test='correlation of peak efficacy with vertical distance',statistic='r = -0.34',n='10,246 significantly correlated pairs')],
 expected=[e('half-decay distance of peak efficacy',154,15.4,'um'),e('correlation of peak efficacy with distance',-0.34,0.034)],
 criterion='Fit y0*exp(-lambda*d) + y1 by minimising the mean absolute error, on significant CCGs whose peak is within 1.5 interquartile ranges of the quartiles (Methods, Statistical analyses). The form with an offset, the start from a least-squares fit and the bounds (0 to 0.1 on each parameter) are those of fit_exponential in plot_figures123.ipynb, which prints lambda = 0.00451 per um. The half-decay distance is ln(2)/lambda, which gives 154 um; it is the distance over which the part above the offset halves. The correlation is Spearman over all significant CCGs, outliers kept (plot_joint). Reproduced when both values are within tolerance and p < 1e-5. The distance at which the fitted curve itself reaches half its value at zero is reported too.',
 depends_on=[SIG])
c('fig2s1-s2-distance-every-session','The growth of peak lag and the decay of peak efficacy with vertical distance are seen in each of the five sessions.',
 'Results, Variation in the synchrony and strength of functional interactions within cortical columns; Figure 2, figure supplements 1 and 2',
 'This pattern of results was observed across all significantly correlated pairs and in all sessions',
 criterion='The measures of fig2b-lag-grows-with-distance and fig2c-efficacy-decays-with-distance within each session. The paper prints no per-session numbers in its text. Reproduced when in all five sessions the correlation is positive for absolute peak lag and negative for peak efficacy, each with p < 0.05; partially reproduced when that holds in three or four sessions. The level 0.05 is the one the paper uses in its legends; it states none here.',
 depends_on=['fig2b-lag-grows-with-distance','fig2c-efficacy-decays-with-distance'])
c('fig2s3-distance-within-and-between-layers','The effects of vertical distance on peak lag and peak efficacy hold both for pairs within one cortical layer and for pairs in different layers.',
 'Results, Variation in the synchrony and strength of functional interactions within cortical columns; Figure 2, figure supplement 3',
 'we confirmed that the effects of vertical distance on both the synchrony and strength of CCGs were independent of whether neuronal pairs were located within the same or different cortical layers',
 criterion='Significant CCGs split by whether both neurons have the same layer label (layers as in '+LAY+'; pairs with a neuron outside the labelled layers count as different, as in plot_supplementk). In each half, the measures of fig2b-lag-grows-with-distance and fig2c-efficacy-decays-with-distance. Reproduced when in both halves absolute peak lag correlates positively and peak efficacy negatively with distance at p < 0.05 (Spearman); partially reproduced when three of the four do. "Independent" is read as the effect holding in each half, which is what the supplement shows, not as equal slopes. For reference, the figures stored in plot_figures123.ipynb print, for 4,048 pairs within and 6,198 between, r = 0.22 and 0.33 for lag and -0.26 and -0.17 for efficacy.',
 depends_on=[SIG,LAY])
c('fig3a-shared-preferred-orientation','Within a recording the neurons\' peak visual responses fall largely at the same stimulus orientation across cortical depth.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraph 1; Figure 3a',
 'this was evident in our recording sessions, where the peak visual responses were largely aligned at the same stimulus orientation across cortical depth',
 criterion='The paper shows a heat map and gives no measure, and the repository has no code for this panel. From the paper come the tuning (mean response to each of 36 directions, as in '+RO+') and the alignment to the "overall preferred orientation shared by neurons recorded from the same session" (legend). Open is how that orientation is found, with readings (a) the peak of the session\'s tuning averaged over neurons after scaling each to its maximum, (b) the most frequent preferred orientation. Set by the reader, not the paper, is the rule that a neuron is aligned when its preferred orientation (direction modulo 180 degrees) is within 30 degrees of the session\'s, where 39% would be by chance (7 of 18 orientations). Reproduced when more than half of the neurons are aligned in every session, partially when this holds over all neurons pooled but not in every session. The outcome rests on that assumption.',
 depends_on=['neuron-and-pair-yield'])
c(RO,'The mean orientation signal correlation is 0.25 over all 68,579 pairs and 0.33 over significantly correlated pairs.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraph 1',
 'Across the total number of neuronal pairs (N=68,579), the mean r ori was 0.25. For the significantly correlated neuronal pairs, the mean r ori was 0.33',
 expected=[e('mean signal correlation, all pairs',0.25,0.025),e('mean signal correlation, significant pairs',0.33,0.033)],
 criterion='Signal correlation is the Pearson correlation of two neurons\' mean responses to the 36 directions (Methods, Signal correlations). Open is which trials and window form the mean. The Methods say the entire 1 s presentation "across all trials with a particular orientation", but under Single neuron properties say that only responses to the preferred spatial frequency were used, with a 30 ms latency offset. Readings are (a) all trials of a direction, over every spatial frequency and eye condition, from stimulus onset to the end of the stored trial, as ccg_to_attributes.m does (samples 100 to the end); (b) all trials, exactly 1 s from onset; (c) trials at each neuron\'s preferred spatial frequency, 1 s from 30 ms after onset. Reproduced when both means are within tolerance under one reading. Reading (a) is used for the claims that depend on this one.',
 depends_on=[SIG])
c('fig3c-lag-falls-with-signal-correlation','Among significantly correlated pairs the absolute peak lag decreases with orientation signal correlation.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraph 1; Figure 3c',
 'we found that both the peak lag and peak efficacy of CCGs for significantly correlated neuronal pairs varied monotonically with tuning similarity across the range of signal correlations',
 expected=[e('slope of absolute peak lag on signal correlation',-1.49,0.149,'ms per unit correlation')],
 criterion='Least-squares line of absolute peak lag on signal correlation over all significant CCGs, no outliers removed (Methods, Statistical analyses). The legend says the slope is shown in the panel; its value is taken from the same panel as stored in plot_figures123.ipynb (b = -1.49, Spearman r = -0.22, n = 10,246). Reproduced when the slope is within tolerance and the Spearman correlation is negative with p < 0.05; partially reproduced when only the sign and significance hold. The means in ten equal-count bins of signal correlation are shown, to judge "monotonically".',
 depends_on=[SIG,RO])
c('fig3d-efficacy-rises-with-signal-correlation','Among significantly correlated pairs the peak efficacy increases with orientation signal correlation.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraph 1; Figure 3d',
 'we found that both the peak lag and peak efficacy of CCGs for significantly correlated neuronal pairs varied monotonically with tuning similarity across the range of signal correlations',
 expected=[e('slope of peak efficacy on signal correlation',0.00851,0.000851,'coincidences/spike per unit correlation')],
 criterion='Line of peak efficacy on signal correlation over significant CCGs whose peak is within 1.5 interquartile ranges of the quartiles. The Methods give mean absolute error as the cost for linear fits of efficacy; plot_joint in plot_figures123.ipynb uses least squares, and the panel stored there prints b = 8.51e-3 (Spearman r = 0.44, outliers kept). Both fits are run, the absolute-error fit as the Methods\' and the least-squares fit as the one behind the printed slope. Reproduced when the slope is within tolerance under either and the Spearman correlation is positive with p < 0.05; partially reproduced when only the sign and significance hold.',
 depends_on=[SIG,RO])
c('fig3cd-half-lag-twice-efficacy','Pairs with the highest signal correlations have half the peak lag and twice the peak efficacy of uncorrelated pairs.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraph 1; Figure 3c and 3d',
 'Neuronal pairs with the highest signal correlations exhibited half the peak lags and twice the peak efficacies of uncorrelated pairs',
 expected=[e('peak lag, highest over uncorrelated',0.5,0.1),e('peak efficacy, highest over uncorrelated',2.0,0.4)],
 criterion='Tolerance is 20%, as the paper gives round words, not values. The legend plots mean absolute peak lag and median peak efficacy in ten equal-count bins of signal correlation, with a fitted line. Open is what stands for "highest" and "uncorrelated". Readings are (a) the top bin over the bin that contains, or is nearest to, a signal correlation of 0; (b) the top bin over the lowest bin; (c) the fitted line at 1 over the line at 0. Reproduced when both ratios are within tolerance under one reading; partially reproduced when one of them is.',
 depends_on=['fig3c-lag-falls-with-signal-correlation','fig3d-efficacy-rises-with-signal-correlation'])
c('fig3s1-s2-tuning-every-session','The dependence of peak lag and peak efficacy on signal correlation is seen in each of the five sessions.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraph 1; Figure 3, figure supplements 1 and 2',
 'This pattern was observed in each of the individual recording sessions',
 criterion='The Spearman correlations of fig3c-lag-falls-with-signal-correlation and fig3d-efficacy-rises-with-signal-correlation within each session. Reproduced when in all five sessions the correlation is negative for absolute peak lag and positive for peak efficacy, each with p < 0.05; partially reproduced when that holds in three or four sessions. The paper states no per-session test; 0.05 is the level of its legends.',
 depends_on=['fig3c-lag-falls-with-signal-correlation','fig3d-efficacy-rises-with-signal-correlation'])
c('distance-matching-is-close','Pairing CCGs by sorted distance matches them closely. Over 99% (5,067 of 5,122) of matched pairs differ by less than 2 um.',
 'Methods, Distance matching',
 'More than 99% (5067/5122) of the distance-matched pairs had a difference in cortical distance of less than 2 µm',
 expected=[e('matched pairs differing by less than 2 um',98.93,0.94,'%')],
 criterion='Sort the significant CCGs by vertical distance and pair the first with the second, the third with the fourth and so on (Methods; construct_matched_data in plot_figures123.ipynb). The paper says "more than 99%", while 5067/5122 is 98.9%; the tolerance spans 98 to 99.9% to cover both. Note that 10,246 CCGs give 5,123 matched pairs, one more than the paper says.',
 depends_on=[SIG])
c('fig3e-matched-lag-vs-signal-correlation','For distance-matched CCGs the difference in peak lag is negatively correlated with the difference in signal correlation.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraph 2; Figure 3e',
 'we found that the differences in peak lags of distance-matched CCGs were negatively correlated with signal correlation',
 expected=[e('slope of lag difference on signal correlation difference',-0.965,0.0965,'ms per unit correlation')],
 criterion='Matched pairs of distance-matching-is-close; differences of absolute peak lag and of signal correlation, taken in the same order; least-squares line, no outliers removed, and Spearman correlation (plot_joint). The slope is the one printed in the panel as stored in plot_figures123.ipynb (b = -0.965, r = -0.14, n = 5,123). Reproduced when the slope is within tolerance and the correlation is negative with p < 0.05; partially reproduced when only the latter holds.',
 depends_on=['distance-matching-is-close',RO])
c('fig3f-matched-efficacy-vs-signal-correlation','For distance-matched CCGs the difference in peak efficacy is positively correlated with the difference in signal correlation.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraph 2; Figure 3f',
 'the differences in peak efficacies of distance-matched CCGs were positively correlated with signal correlation',
 expected=[e('slope of efficacy difference on signal correlation difference',0.00732,0.000732,'coincidences/spike per unit correlation')],
 criterion='As fig3e-matched-lag-vs-signal-correlation, for peak efficacy. The line leaves out differences beyond 1.5 interquartile ranges of the quartiles, and the correlation keeps them (plot_joint with reg_outlier_y). The panel stored in plot_figures123.ipynb prints b = 7.32e-3 from least squares (r = 0.35); a fit by absolute error, the Methods\' cost for efficacy, is run too. Reproduced when the slope is within tolerance under either fit and the correlation is positive with p < 0.05; partially reproduced when only the latter holds.',
 depends_on=['distance-matching-is-close',RO])
c('fig3-matched-correlations-smaller','The correlations of peak lag and peak efficacy with signal correlation are smaller after distance matching than before.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraph 2; Figure 3c to 3f',
 'the distance-matched correlations ( Figure 3e–f ) were smaller than their corresponding unmatched correlations ( Figure 3c–d )',
 criterion='Compare the absolute Spearman correlation of Figure 3e with that of 3c, and of 3f with 3d, computed as in those claims (plot_joint). The paper reports no test of the difference. Reproduced when both matched values are smaller; partially reproduced when one is. For reference the panels stored in plot_figures123.ipynb print -0.14 against -0.22 and 0.35 against 0.44. The slopes are compared as well.',
 depends_on=['fig3c-lag-falls-with-signal-correlation','fig3d-efficacy-rises-with-signal-correlation','fig3e-matched-lag-vs-signal-correlation','fig3f-matched-efficacy-vs-signal-correlation'])
c('glm-peak-lag','In a regression of peak lag on standardized pair distance and signal correlation, distance has nearly three times the weight of signal correlation (0.94 against -0.37 ms per SD), and the model explains 19% of the variance.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraphs 3 and 4',
 'a 1 SD increase in pair distance was associated with a 0.94ms increase in peak lag whereas a 1 SD increase in signal correlation was associated with a 0.37ms decrease in peak lag',
 expected=[e('intercept',2.48,0.248,'ms'),e('coefficient of pair distance',0.94,0.094,'ms per SD'),e('coefficient of signal correlation',-0.37,0.037,'ms per SD'),e('variance explained (R2)',0.191,0.0191)],
 criterion='Ordinary least squares of absolute peak lag on z-scored vertical distance and z-scored signal correlation, no interaction, over significant CCGs. The Results say peak outliers (1.5 interquartile ranges) were removed; the Methods say all significant CCGs enter regressions of lag, and run_linear_regression in plot_figures123.ipynb removes none for lag (n = 10,246). The main result keeps all; removing pairs with an outlying peak efficacy, or an outlying lag, is a second and third reading. Reproduced when all four values are within tolerance under one reading.',
 depends_on=[SIG,RO])
c('glm-peak-efficacy','In a regression of peak efficacy on standardized pair distance and signal correlation, signal correlation has nearly twice the weight of distance (0.0029 against -0.0017 per SD), and the model explains 20% of the variance.',
 'Results, Dependence of synchrony and strength of functional interactions on tuning similarity, paragraphs 3 and 4',
 'for CCG peak efficacy, the coefficient of signal correlation was nearly twice that of pair distance',
 expected=[e('intercept',0.018,0.0018,'coincidences/spike'),e('coefficient of pair distance',-0.0017,0.00017,'coincidences/spike per SD'),e('coefficient of signal correlation',0.0029,0.00029,'coincidences/spike per SD'),e('variance explained (R2)',0.195,0.0195)],
 criterion='As glm-peak-lag, for peak efficacy, after removing CCGs whose peak is beyond 1.5 interquartile ranges of the quartiles (Results, paragraph 3), and standardizing the predictors after the removal (run_linear_regression in plot_figures123.ipynb, n = 9,785). Reproduced when all four values are within tolerance.',
 depends_on=[SIG,RO])
c('fig4a-four-clusters-chosen','The silhouette score of the clustered CCGs peaks at about 3 to 4 clusters, and 4 clusters explain more variance than 3, so four are chosen.',
 'Results, Classification of functional interactions, paragraph 2; Figure 4a',
 'we selected four as the optimal number of clusters given that silhouette score peaked ~3–4 clusters, and 4 clusters explained more variance than 3',
 criterion='Methods, Classification of Cross-correlogram, and compute_clusters.m. Input is every significant CCG in both directions, lags -10 to 10 (21 values), z-scored per CCG; t-SNE to 3 dimensions (MATLAB R2019a tsne, defaults, seed 1); k-means for k = 1 to 10 with 50 replicates and at most 100 iterations; silhouette by evalclusters with defaults, which use squared Euclidean distance; variance explained is (TSS - WCSS)/TSS with squared distances (within_cluster_ss.m). Reproduced when the silhouette is highest at k = 3 or k = 4. That 4 clusters explain more variance than 3 holds for any k-means fit and is reported only. Where MATLAB cannot be run, another t-SNE with MATLAB\'s documented defaults (perplexity 30, exaggeration 4, learning rate 500, Barnes-Hut, Euclidean) is a substitute to be recorded as a deviation.',
 depends_on=[SIG])
c(CL,'Clustering gives four classes, a sharply synchronous class with a narrow peak at zero lag, a broadly synchronous class with a wide peak at zero lag, and a forward and a reverse class whose density lies after and before zero (median 3 ms).',
 'Results, Classification of functional interactions, paragraph 3; Figure 4c',
 'we identified two synchronous classes of functional interactions, a ‘sharply synchronous’ class ( S sync ) with a narrow peak at τ = 0 and a ‘broadly synchronous’ class ( B sync ) with a wide peak at τ = 0 . In addition, two asynchronous classes were identified, a ‘reverse’ class ( R async ) (lagging) and a ‘forward’ class ( F async ) (leading)',
 expected=[e('median absolute peak lag of the asynchronous classes',3,1,'ms')],
 criterion='The k = 4 clusters of fig4a-four-clusters-chosen; each template is the mean of the CCGs in the cluster over lags -10 to 10 (plot_figure4.m). Reproduced when two templates peak at lag 0 with clearly different widths at half height, and the other two peak on opposite sides of 0 with a median absolute lag within tolerance (one 1 ms bin). Partially reproduced when the two asynchronous classes appear with one synchronous class, or the synchronous ones do not differ in width. Naming, used by all later claims. The two clusters with the smallest mean absolute lag are synchronous (sort_clusters_by_lag.m orders them so), the narrower template being sharp; forward is the cluster whose density lies at lags where the reference neuron leads (Methods formula; see the header on the mirrored axis of the code). The t-SNE result depends on its random start, so the class sizes are given for every seed.',
 depends_on=['fig4a-four-clusters-chosen'])
c('class-sizes','The sharply synchronous class holds 1,408 pairs; the asynchronous classes together are about 9% of all pairs tested and the synchronous classes about 6%.',
 'Discussion, Functional interactions and synaptic connectivity, paragraph 2; Methods, Data acquisition and spike sorting',
 'In our data, the asynchronous class amounted to ~9% of the total pairs tested. In contrast, the synchronous classes, particularly the S sync class, which are more likely to reflect pairs with common input ... amounted to ~6% of the total pairs tested',
 expected=[e('pairs in the sharply synchronous class',1408,141,'pairs'),e('asynchronous pairs as a percentage of all pairs',9,0.9,'%'),e('synchronous pairs as a percentage of all pairs',6,0.6,'%')],
 criterion='Counts of pairs in each class, one direction per pair drawn at random (plot_figure5.m), over all 68,579 pairs. Reproduced when all three are within tolerance; partially reproduced when the two percentages are. The 1,408 is from the Methods ("we identified 1408 pairs of neurons in the sharply synchronous class"). The percentages printed in Figure 4c could not be read from the text.',
 depends_on=[CL])
c('class-peak-efficacies','Synchronous classes have higher peak efficacies than asynchronous ones (medians 0.021 sharp, 0.020 broad, 0.015 forward, 0.014 reverse).',
 'Results, Classification of functional interactions, paragraph 3',
 'synchronous classes exhibited higher average peak efficacies than asynchronous classes (median peak efficacy: S sync 0.021, B sync 0.020, F async 0.015, R async 0.014)',
 expected=[e('median peak efficacy, sharply synchronous',0.021,0.0021,'coincidences/spike'),e('median peak efficacy, broadly synchronous',0.020,0.0020,'coincidences/spike'),e('median peak efficacy, forward',0.015,0.0015,'coincidences/spike'),e('median peak efficacy, reverse',0.014,0.0014,'coincidences/spike')],
 criterion='Median peak of the jitter-corrected CCGs in each class. Open is whether both directions of each pair or one enter; the readings are (a) one direction per pair at random, as for the later statistics (Methods, Classification of Cross-correlogram, "only a single neuron in the pair was used as the reference"), and (b) both. Reproduced when all four medians are within tolerance and both synchronous medians exceed both asynchronous ones; partially reproduced when only the order holds.',
 depends_on=[CL])
c('fig5a-async-pairs-farther-apart','Asynchronous pairs (forward and reverse) are separated by larger vertical distances than synchronous pairs (sharp and broad).',
 'Results, Corroboration of putative CCG classes with V1 microcircuitry, paragraph 1; Figure 5a',
 'we found that vertical pair distances were larger and orientation signal correlations were smaller in asynchronous ( F async and R async ) than in synchronous ( S sync and B sync ) classes ( Figure 5a–b ) (significant pairwise comparisons: p<10 –5 )',
 statistics=[s(T5,'<',about='vertical distance, each asynchronous against each synchronous class',test='Wilcoxon rank-sum test',corrected='Bonferroni')],
 criterion='One direction per pair at random (legend). Two-sided Wilcoxon rank-sum tests of vertical distance between classes (plot_figure5.m). The legend marks p < 0.05, Bonferroni corrected; the number of comparisons is not stated, and six, all pairs of four classes, is used. Reproduced when the median is larger in each asynchronous class than in each synchronous class, with all four p < 1e-5; partially reproduced when the medians are so ordered and at least two of the four tests pass the corrected 0.05 level.',
 depends_on=[CL])
c('fig5b-async-pairs-less-similar','Asynchronous pairs have smaller orientation signal correlations than synchronous pairs.',
 'Results, Corroboration of putative CCG classes with V1 microcircuitry, paragraph 1; Figure 5b',
 'we found that vertical pair distances were larger and orientation signal correlations were smaller in asynchronous ( F async and R async ) than in synchronous ( S sync and B sync ) classes ( Figure 5a–b ) (significant pairwise comparisons: p<10 –5 )',
 statistics=[s(T5,'<',about='signal correlation, each asynchronous against each synchronous class',test='Wilcoxon rank-sum test',corrected='Bonferroni')],
 criterion='As fig5a-async-pairs-farther-apart, for signal correlation, with the medians smaller in the asynchronous classes.',
 depends_on=[CL,RO])
c('fig5a-broad-farther-than-sharp','Broadly synchronous pairs are separated by greater vertical distances than sharply synchronous pairs.',
 'Results, Corroboration of putative CCG classes with V1 microcircuitry, paragraph 1; Figure 5a',
 'in spite of exhibiting similar CCG peak lags, B sync pairs were separated by greater vertical distances than S sync ones ( Figure 5a ; p<10 –5 )',
 statistics=[s(T5,'<',test='Wilcoxon rank-sum test')],
 criterion='The test of fig5a-async-pairs-farther-apart between the two synchronous classes. Reproduced when the broad median is larger with p < 1e-5; partially reproduced when it is larger with p < 0.05/6.',
 depends_on=[CL])
c('fig5b-broad-more-similar-than-sharp','Broadly synchronous pairs have higher signal correlations than sharply synchronous pairs, in spite of their greater distance.',
 'Results, Corroboration of putative CCG classes with V1 microcircuitry, paragraph 1; Figure 5b',
 'in spite of being separated by a greater cortical distance, B sync pairs exhibited higher signal correlations than S sync pairs ( Figure 5b ; p<10 –5 )',
 statistics=[s(T5,'<',test='Wilcoxon rank-sum test')],
 criterion='The test of fig5b-async-pairs-less-similar between the two synchronous classes. Reproduced when the broad median is higher with p < 1e-5; partially reproduced when it is higher with p < 0.05/6.',
 depends_on=[CL,RO])
c(LAY,'The four classes are distributed differently across pairings of cortical layers.',
 'Results, Corroboration of putative CCG classes with V1 microcircuitry, paragraph 2; Figure 5, figure supplement 1',
 'we found that different classes were differentially distributed across V1 layers such that one or more of the identified classes was often overrepresented among functional interactions within particular layers ( Figure 5—figure supplement 1 ; p<10 –5 )',
 statistics=[s(T5,'<',test='chi-squared test (Methods, Statistical analyses)')],
 criterion='Layers are 2/3, 4A/B, 4c-alpha, 4c-beta, 5 and 6, with white matter below. The Methods place the border of 4c and 5 by current source density and the others by histology; the resulting depths per session are in helpers/split_layers_at_mean.m (4c split into alpha and beta, and 5/6 into 5 and 6, at their midpoints), and that file is followed, or the dataset\'s own labels if they carry the same six layers. Neurons outside the borders have no label. One direction per pair at random; a chi-squared test of independence on the table of layer pairing by class, pairs with an unlabelled neuron left out, white matter kept and pairings undirected, as in plot_figure5.m. Reproduced when p < 1e-5.',
 depends_on=[CL])
c('fig5c-within-vs-between-layers','Most synchronous pairs, above all the sharp ones, lie within one layer and most asynchronous pairs between layers (proportion within 0.65 sharp, 0.52 broad, 0.29 forward, 0.27 reverse).',
 'Results, Corroboration of putative CCG classes with V1 microcircuitry, paragraph 2; Figure 5c',
 'most of the asynchronous pairs were composed of neurons from different layers, while most of the synchronous pairs, particularly the S sync ones, were composed of neurons from the same layer',
 statistics=[s(T5,'<',about='sharply synchronous, forward and reverse, each against 0.5',test='one proportion z-test'),s(0.022,about='broadly synchronous against 0.5',test='one proportion z-test')],
 expected=[e('proportion within layer, sharply synchronous',0.65,0.065),e('proportion within layer, broadly synchronous',0.52,0.052),e('proportion within layer, forward',0.29,0.029),e('proportion within layer, reverse',0.27,0.027)],
 criterion='One direction per pair at random (legend). Within when both neurons have the same layer label, between otherwise, a pair with an unlabelled neuron counting as between (plot_figure5.m). Two-sided one-proportion z-test against 0.5 with the null variance (z_prop_test.m). Reproduced when all four proportions are within tolerance, with p < 1e-5 for the sharp, forward and reverse classes and p < 0.05 for the broad class; partially reproduced when the first three hold and the broad class does not.',
 depends_on=[CL,LAY])
c('table1-layer-effect-beyond-distance','For pairs 86 to 310 um apart, being in the same layer raises the odds of the broadly synchronous class and lowers those of the asynchronous classes at a given distance, and does not predict the sharply synchronous class.',
 'Results, Corroboration of putative CCG classes with V1 microcircuitry, paragraph 2; Table 1',
 'The location of neuronal pairs within the same or different, nearby layers predicted whether pairs belonged to the B sync class and the asynchronous classes ( F async or R async ), but not the S sync class, when controlling for the effects of vertical distance',
 statistics=[s(0.41,about='same layer, sharply synchronous',test='logistic regression',statistic='coefficient 0.104, SE 0.126'),s(4.11e-3,about='same layer, broadly synchronous',test='logistic regression',statistic='coefficient 0.244, SE 0.085'),s(1.13e-3,about='same layer, forward or reverse',test='logistic regression',statistic='coefficient -0.262, SE 0.0802')],
 expected=[e('coefficient of same layer, sharply synchronous',0.104,0.247),e('coefficient of same layer, broadly synchronous',0.244,0.167),e('coefficient of same layer, forward or reverse',-0.262,0.157)],
 criterion='Tolerances are 1.96 times the standard errors of Table 1. One direction per pair at random. Pairs kept are those farther apart than the 5% quantile of distances between layers and nearer than the 95% quantile within layers (Table 1 note; plot_figure5.m), the quantiles being taken from the data and compared with 86 and 310 um. For each of three outcomes (sharp, broad, forward or reverse) a logistic regression of membership on distance in um and same layer (1) or different (0). Signs are for the log odds of membership, as the text reads the table; mnrfit in the code models the odds of the first category, not being a member, so its raw signs are opposite. Reproduced when the layer coefficient is positive with p < 0.05 for the broad class, negative with p < 0.05 for the asynchronous classes, and has p >= 0.05 for the sharp class; partially reproduced when two of the three hold.',
 depends_on=[CL,LAY])
c('table1-distance-effect','For pairs 86 to 310 um apart, greater distance lowers the odds of the sharply and broadly synchronous classes and raises those of the asynchronous classes, controlling for layer.',
 'Table 1',
 inferred='Coefficients and p-values from Table 1; no sentence of the Results states the direction of the distance effect in this regression.',
 statistics=[s(4.00e-5,about='distance, sharply synchronous',test='logistic regression',statistic='coefficient -0.0043 per um, SE 0.001'),s(9.24e-3,about='distance, broadly synchronous',test='logistic regression',statistic='coefficient -0.0017 per um, SE 0.0007'),s(4.23e-7,about='distance, forward or reverse',test='logistic regression',statistic='coefficient 0.0032 per um, SE 0.0005')],
 expected=[e('coefficient of distance, sharply synchronous',-0.0043,0.002,'per um'),e('coefficient of distance, broadly synchronous',-0.0017,0.0014,'per um'),e('coefficient of distance, forward or reverse',0.0032,0.001,'per um')],
 criterion='The regressions of table1-layer-effect-beyond-distance; tolerances are 1.96 times the standard errors. Reproduced when all three coefficients are within tolerance, with the stated signs and p < 0.05; partially reproduced when the signs hold and at least two are significant.',
 depends_on=['table1-layer-effect-beyond-distance'])
c('cell-type-pairings','Most significant CCGs join two complex cells (complex-complex 63%, simple-complex 31.8%, simple-simple 5.2%).',
 'Results, Corroboration of putative CCG classes with V1 microcircuitry, paragraph 3',
 'Among the significant CCGs, a majority were comprised of pairs of complex cells (S/S=5.2%, C/C=63%; S/C=31.8%; one-proportion z-test: p<10 –5 )',
 statistics=[s(T5,'<',about='complex-complex pairs against 0.5',test='one-proportion z-test')],
 expected=[e('simple-simple pairs',5.2,0.52,'%'),e('complex-complex pairs',63,6.3,'%'),e('simple-complex pairs',31.8,3.18,'%')],
 criterion='Share of significant pairs by the types of '+SC+'; two-sided one-proportion z-test of the complex-complex share against 0.5 (plot_figure5.m, z_prop_test.m). Reproduced when the three shares are within tolerance and p < 1e-5; partially reproduced when only the majority and its test hold.',
 depends_on=[SIG,SC])
c('fig5d-simple-leads-complex','In simple-complex pairs, with the simple cell as reference, forward CCGs outnumber reverse ones, so simple cells tend to lead complex cells.',
 'Results, Corroboration of putative CCG classes with V1 microcircuitry, paragraph 3; Figure 5d',
 'We found that the proportion of forward ( F async ) CCGs was larger than the reverse ( R async ) class (p<10 –5 )',
 statistics=[s(T5,'<',about='forward against reverse',test='chi-squared test or one proportion z-test (Methods, Statistical analyses; the text does not say which)')],
 criterion='Significant pairs of one simple and one complex cell, the CCG taken with the simple cell as reference (legend). Counts of forward and reverse CCGs compared by a chi-squared goodness-of-fit test (plot_figure5.m) with one degree of freedom. Open is the expectation. Readings are (a) equal counts, half of the total each; (b) counts in proportion to the overall sizes of the two classes, which the code also prints. The code\'s "uniform" test sets each expected count to the full total, not half, so it is significant even for equal counts; it is shown as a variant and decides nothing. Reproduced when forward outnumbers reverse with p < 1e-5 under one reading; partially reproduced when it does with p < 0.05. Forward means that the simple cell leads, as the text concludes; the result with the code\'s mirrored axis is shown as a variant.',
 depends_on=[CL,SC])
F6='For each class, the percentage of its CCGs that fall in the pairing, out of all pairings (Figure 6 legend). A chi-squared test of independence of class (4) by in the pairing or not (3 degrees of freedom) over all significant pairs (plot_figures67.m). '
B24='0.05/24, the Bonferroni level of plot_figures67.m'
c('fig6b-sharp-within-input-layers','Among pairs within an input layer (4c-alpha, 4c-beta or 6), sharply synchronous CCGs are much more frequent than the other classes, and broadly synchronous ones are not overrepresented.',
 'Results, Corroboration of different classes with V1 input and local circuitry, paragraph 1; Figure 6b',
 'We found that for the 4cα-4cα, 4cβ-4cβ, and 6–6 pairings, S sync CCGs were observed much more frequently than other CCG classes ( Figure 6b ) (chi-squared test; 4cα-4cα, 4cβ-4cβ: P <10 –5 , 6–6: P <10 –2 )',
 statistics=[s(T5,'<',about='4c-alpha with 4c-alpha, and 4c-beta with 4c-beta',test='chi-squared test'),s(0.01,'<',about='6 with 6',test='chi-squared test')],
 criterion=F6+'Reference neuron at random. Significance at '+B24+'. Reproduced when in all three pairings the sharp class has the highest percentage and the test is significant; partially reproduced when that holds in two. The tests of each class against the highest one (small asterisks) are reported, and with them whether the broad class differs from the sharp one. The paper\'s "P < 10^-2" for layer 6 may lie above the corrected level of 0.0021, although the legend marks corrected tests, so p < 0.01 is accepted for 6 with 6.',
 depends_on=[CL,LAY])
c('fig6c-no-class-dominates-4ca-4cb','Among pairs of one 4c-alpha and one 4c-beta neuron, the four classes occur in statistically indistinguishable proportions.',
 'Results, Corroboration of different classes with V1 input and local circuitry, paragraph 2; Figure 6c',
 'the proportions of each found among pairs composed of one neuron in layer 4cα and one neuron in layer 4cβ were statistically indistinguishable ( Figure 6c ) (chi-squared test; p = 0.20 )',
 statistics=[s(0.20,test='chi-squared test')],
 criterion='A claim of absence. '+F6+'Reference neuron at random, both orders of the two layers counted. Judged at p < 0.05, Bonferroni corrected (Figure 6 legend), that is '+B24+'. Reproduced when the test is not significant at that level, not reproduced when it is. The uncorrected p and the four percentages are given either way.',
 depends_on=[CL,LAY])
c('input-layer-pair-distances','Pairs across 4c-alpha and 4c-beta are about as far apart as pairs within layer 6 (mean 106 against 80 um).',
 'Results, Corroboration of different classes with V1 input and local circuitry, paragraph 2',
 'the average distance between neuronal pairs across 4cα and 4cβ was comparable to the distances between neuronal pairs within V1 input layer 6 (mean distance: 4cα/4cβ = 106 µm; 6/6=80 µm)',
 expected=[e('mean distance, 4c-alpha with 4c-beta',106,10.6,'um'),e('mean distance, 6 with 6',80,8,'um')],
 criterion='Mean vertical distance of the pairs in each pairing. Open is whether the pairs are (a) the significantly correlated ones, as in all analyses ("All analyses presented here involve only significant, jitter-corrected cross-correlograms", Methods), or (b) all recorded pairs; the repository has no code for it. Reproduced when both means are within tolerance under one reading.',
 depends_on=[SIG,LAY])
c('fig6d-layer6-leads-4c','For pairs with a layer 6 reference neuron and a 4c-alpha or 4c-beta target, the forward class is overrepresented and the sharply synchronous class poorly represented.',
 'Results, Corroboration of different classes with V1 input and local circuitry, paragraph 2; Figure 6d',
 'in addition to observing that S sync CCGs were poorly represented, we found that the F async class was significantly overrepresented in these pairs ( Figure 6d ) (6–4cα: p<10 –5 , 6-4cβ: p<10 –3 )',
 statistics=[s(T5,'<',about='6 to 4c-alpha',test='chi-squared test'),s(0.001,'<',about='6 to 4c-beta',test='chi-squared test')],
 criterion=F6+'Every such pair is taken with the layer 6 neuron as reference; other pairs keep their random direction (plot_figures67.m). Significance at '+B24+'. Reproduced when in both pairings the test is significant, the forward class has the highest percentage and the sharp class is below it; partially reproduced when that holds in one. The result with the code\'s mirrored axis is shown as a variant.',
 depends_on=[CL,LAY])
c('fig7b-forward-into-layer23','The forward class is overrepresented among interactions from layers 6, 5, 4c-beta, 4c-alpha and 4A/B to layer 2/3.',
 'Results, Corroboration of different classes with V1 input and local circuitry, paragraph 3; Figure 7b',
 'we found that the forward ( F async ) class was overrepresented among functional interactions from layers 6, 5, 4cβ, 4cα, and 4A/B to layer 2/3 ( Figure 7b ) (chi-squared test; 6: p<10 –5 ; 5: p<10 –5 ; 4cβ: p<10 –3 ; 4cα: p<10 –2 ; 4A/B: p<10 –5 )',
 statistics=[s(T5,'<',about='6 to 2/3, 5 to 2/3, and 4A/B to 2/3',test='chi-squared test'),s(0.001,'<',about='4c-beta to 2/3',test='chi-squared test'),s(0.01,'<',about='4c-alpha to 2/3',test='chi-squared test')],
 criterion=F6+'Every such pair is taken with the layer 2/3 neuron as target (Figure 7 legend). Significance at '+B24+', except for 4c-alpha, where the paper reports only p < 0.01 and that is accepted. Reproduced when in all five pairings the forward class has the highest percentage and the test is significant; partially reproduced when that holds in three or four. The result with the code\'s mirrored axis is shown as a variant.',
 depends_on=[CL,LAY])
c('fig7c-synchronous-within-layer23','Within layer 2/3 both synchronous classes are overrepresented, and equally so, unlike in the input layers.',
 'Results, Corroboration of different classes with V1 input and local circuitry, paragraph 3; Figure 7c',
 'Within layer 2/3, the S sync and B sync CCGs were overrepresented among functional interactions ( Figure 7c ) (chi-squared test: p<10 –4 ), and there was an equal representation of S sync and B sync CCGs among 2/3-2/3 pairings',
 statistics=[s(1e-4,'<',about='four classes, 2/3 with 2/3',test='chi-squared test')],
 criterion=F6+'Reference neuron at random. Reproduced when the test is significant at '+B24+', the sharp and broad percentages each exceed the forward and reverse ones, and the test of sharp against broad (2 by 2, plot_figures67.m) is not significant at that level; partially reproduced when the first two hold and the third does not. The four percentages are shown beside those of fig6b-sharp-within-input-layers for the contrast with the input layers, for which the paper gives no test.',
 depends_on=[CL,LAY])
c('async-ccgs-mostly-narrow','By a criterion from earlier work, that the peak be sharp and narrow (under 5 ms), 86% of asynchronous CCGs are consistent with monosynaptic connections.',
 'Discussion, Functional interactions and synaptic connectivity, paragraph 3',
 'Using this criterion, we found that 86% of our asynchronous CCGs were categorized as consistent with monosynaptic connections',
 expected=[e('asynchronous CCGs with a peak narrower than 5 ms',86,8.6,'%')],
 criterion='Share of forward and reverse CCGs whose peak is narrower than 5 ms. Open. The paper does not define the width beyond citing Hembrook-Short et al. (2019), and no script applies the threshold. The one width in the repository is peak_width in ccg_to_attributes.m, the span around the peak, within lags -10 to 10, over which the corrected CCG stays at or above half its peak. Readings are (a) that width as the code computes it, the last minus the first such bin; (b) the same span counted in bins, one more; (c) the full width at half height with interpolated crossings. Reproduced when the share is within tolerance under one reading.',
 depends_on=[CL])
body=yaml.safe_dump(dict(schema_version=2,paper='doi:10.7554/elife.79322',claims=C),sort_keys=False,allow_unicode=True,width=98)
import re
t=H+body
assert '—' not in t.replace('Figure 5—figure supplement 1',''), 'em dash'
assert not re.search(r'\brather\b',t,re.I)
open('claims/trepka-2022.yaml','w').write(t)
print(len(C),sum('quote' in x for x in C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C))
ids={x['id'] for x in C}
for x in C:
    assert set(x.get('depends_on',[]))<=ids,x['id']
E
python $TMPDIR/gen.py && python tools/claims_check.py claims/trepka-2022.yaml paper/10.7554-elife.79322.txt; sed -n 45,75p claims/trepka-2022.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/trepka-2022.yaml`. All 42 quotes match the text word for word, and the file passes the schema. The quote checker still reports 5 problems. These are all p-values from Table 1, which the paper prints as "4.00*10 –5", a form the checker can't parse. I read each one against the table and they match.

**Text read**
- **Paper:** the version of record from PubMed Central (PMC9662816), with Methods, Tables 1 and 2 and the figure supplement legends. The paper cites no other supplement.
- **Code:** the paper's GitHub repository at its archived commit 39dda9d, including the outputs printed in its figure notebook. I did not fetch its `.mat` result files or look at the dataset's files.

**Counts:** 43 claims. 42 have quotes and 1 is marked inferred (the distance effects in Table 1). 17 have statistics, 26 have expected values and all 43 have criteria.

**Details the paper leaves open, with readings named**

| Detail | Readings |
|---|---|
| Which neurons count as "visually responsive" | stored flag; at least 3 spikes/s |
| Modulation ratio (F1/F0) | stored value; computed from the Methods |
| Trials and window for signal correlation | all trials to trial end (code); all trials, 1 s; preferred spatial frequency only |
| Outlier removal in the peak lag regression | none; by efficacy; by lag |
| "Highest" against "uncorrelated" pairs | top bin over bin nearest zero; top over lowest bin; fitted line |
| CCGs entering the median efficacies | one direction per pair; both |
| Expected counts, simple-complex test | equal; proportional to class size |
| Pairs used for the input layer distances | significant only; all recorded |
| Width for the "under 5 ms" rule | code width; bin count; interpolated |
| What the 20% spike overlap is a share of | the neuron with fewer spikes; either neuron; both together |
| Shared preferred orientation (Fig. 3a) | peak of the averaged tuning; most frequent preference |

- **Rule I set myself:** the paper gives no measure for the Figure 3a alignment, so the 30-degree limit and "more than half of neurons" are mine. The criterion says so.
- **No reading possible:** nothing defines what counts as a waveform measurement (mean 4.52 per neuron). That claim needs stored counts.
- **MATLAB t-SNE:** a substitute, if one is needed, is to be recorded as a deviation.

**Problems in the paper or code, noted in the criteria**
- The code draws the lag axis mirrored relative to the Methods formula, which could swap forward and reverse classes. The criteria follow the Methods and show the mirrored version as a variant.
- One chi-squared test in the code uses doubled expected counts, so it can come out significant even when the counts are equal.
- Troughs are called about 40 times rarer than peaks, but Table 2 gives 75 times.
- The paper reports 5,122 matched pairs, but 10,246 CCGs give 5,123.

**Missing:** no PDF or figure images were supplied. The class percentages in Figure 4c and the bar heights in Figures 5d, 6 and 7 are therefore not used as expected values. The slopes for Figure 3c to 3f come from the panels stored in the code notebook, and each criterion says so.

## End of run

21 turns, 5 minutes, $2.25 at API prices, result: success.
