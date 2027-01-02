# ntoumanis-2024 · claims · run 53243907690

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -40; wc paper/*; grep -n "^#" docs/protocol.md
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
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
cut -c1-100000 paper/*.txt | head -c 32000; which pdftotext mutool; python -c "import fitz" ; python -c "import pypdf"; cat papers/datasets/ntoumanis-2024.yaml; ls papers | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +32001 paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper; which pdftotext mutool; python -c "import fitz"; python -c "import pypdf"; cat papers/datasets/ntoumanis-2024.yaml; cat schemas/claims.schema.json | head -c 9000
```

```
10.1073-pnas.2401317121.supp-pnas.2401317121.sapp.pdf
10.1073-pnas.2401317121.txt
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1073/pnas.2401317121
title: Deciphering the neural responses to a naturalistic persuasive message
datasets:
- archive: openneuro
  id: ds005518
  relation: primary
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
[... 290 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2401317121.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2401317121.supp-pnas.2401317121.sapp.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is present only as a PDF, and no PDF reader is installed. I'll put one in the temp directory, and fetch the paper's code.

**Agent calls Bash**

```bash
cd "$TMPDIR" && mkdir -p py code && pip install -q --target py pymupdf 2>&1 | tail -2; PYTHONPATH=py python -c "
import fitz,glob
d=fitz.open(glob.glob('paper/*.pdf')[0])
t=''
for i,p in enumerate(d): t+=f'\n=== page {i+1}\n'+p.get_text()
open('supp.txt','w').write(t);print(len(d),len(t))"
GIT_CONFIG_GLOBAL=/dev/null git clone -q https://github.com/intoumanis/fMRI_persuasion code/repo 2>&1 | tail -2; cd code/repo && git log -1 --format='%H %ad' && git ls-files | head -80 && du -sh . ; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,420p $TMPDIR/supp.txt
```

```
=== page 1
 
 
1 
 
 
 
 
 
 
Supporting Information for 
Deciphering the neural responses to a naturalistic persuasive message. 
 
 
Ioannis Ntoumanis*, Julia Sheronova, Alina Davydova, Maria Dolgaleva, Iiro P 
Jääskeläinen, Vladimir Kosonogov, Anna N Shestakova, Vasily Klucharev 
 
 
* Ioannis Ntoumanis 
Email: [removed: an e-mail address] 
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat README.md */readme; cat Behavioral/*.R
```

```
This repository contains code and behavioral data for the following manuscript:

Ntoumanis I, Sheronova J, Davydova A, Dolgaleva M, Jääskeläinen IP, Kosonogov V, Shestakova AN, Klucharev V. (under review) "Deciphering the neural responses to a naturalistic persuasive message".

Upon publication, the neuroimaging data of this project will be uploaded to OpenNeuro and a link to the dataset will be added here.

## Abstract
Effective health promotion may benefit from understanding how persuasion emerges. While earlier research has identified brain regions implicated in persuasion, these studies often relied on event-related analyses and frequently simplified persuasive communications. The present study investigates the neural basis of valuation change induced by a persuasive healthy eating call, employing naturalistic stimuli. Fifty healthy participants performed two blocks of a bidding task, in which they had to bid on sugar-containing, sugar-free and non-edible products, during functional magnetic resonance imaging (fMRI). In-between the two blocks, they listened to a persuasive healthy eating call that influenced their bidding behavior. Intriguingly, participants who resisted persuasion exhibited increased synchronization of brain activity in several regions, including default mode network structures. Additionally, functional connectivity among these brain regions was found to be weaker in persuaded individuals. These results emphasize the individualized nature of processing persuasive messages, challenging conventional interpretations of synchronized neural activity. Our findings support the emerging practice of tailoring persuasive messages in health promotion campaigns.

## Acknowledgements
This repository uses functions from nilearn (https://nilearn.github.io/stable/index.html) and nltools (https://github.com/cosanlab/nltools).
The "behavioral_analysis.R" performs the main statistical analysis of the behavioral data, which can be found in "Dataset.csv".

The "con
[... 498 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo/fMRI analysis"; python - <<'E'
import json
nb=json.load(open('fMRI analysis.ipynb'))
for i,c in enumerate(nb['cells']): print(f'--[{i} {c["cell_type"]}]'); print(''.join(c['source']))
E
```

```
--[0 markdown]
# Basic setup
--[1 code]
import os
import glob
import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import colors, cm
import seaborn as sns
from nltools.data import Brain_Data, Adjacency
from nltools.mask import expand_mask, roi_to_brain
from nltools.stats import isc, isc_group, isfc, isps, fdr, threshold, phase_randomize, circle_shift, matrix_permutation
from nltools.plotting import plot_brain
from nilearn.plotting import plot_glass_brain, view_img_on_surf, view_img, plot_stat_map, plot_roi, find_parcellation_cut_coords, plot_connectome
from nilearn import image as nimg
from sklearn.metrics import pairwise_distances
from scipy.stats import ttest_1samp, rankdata, stats, spearmanr, kendalltau, pearsonr
import nibabel as nib
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo/fMRI analysis"; python - <<'E'
import json
nb=json.load(open('GLM_2nd_level_ROI.ipynb'))
for i,c in enumerate(nb['cells']): print(f'--[{i} {c["cell_type"]}]'); print(''.join(c['source']))
E
cat GLM_first_level.sh glm_1st_level.py
```

```
--[0 code]
import glob
from nilearn import image as img
import os
from nilearn import plotting
import pandas as pd
import numpy as np
from nilearn.input_data import NiftiLabelsMasker
from nilearn.glm import first_level
from nilearn.mass_univariate import permuted_ols
import nibabel as nib
import csv
from nltools.data import Brain_Data
from nltools.mask import expand_mask, roi_to_brain
from scipy.stats import norm
--[1 code]
data_dir = 'D:/fmri_sugar/GLM_contrasts/'
beta_sugar = glob.glob(os.path.join(data_dir, '*sugar_beta_map.nii.gz'))
beta_sugarfree = glob.glob(os.path.join(data_dir, '*sugarfree_beta_map.nii.gz'))
beta_nonedible = glob.glob(os.path.join(data_dir, '*nonedible_beta_map.nii.gz'))
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo/fMRI preprocessing"; for f in *.R *.py *.sh; do echo "##### $f"; cat "$f"; done
```

```
##### check_movements.R

library(ggplot2)
library(ggrepel)

# Load the confound data
setwd('D:/fmri_sugar/other/movements')
Nsubs = length(dir(pattern='.tsv'))

fd = c()

for(i in 1:Nsubs){
  
  thisFile = read.table(paste('sub-',i,'_task-narrative_desc-confounds_timeseries.tsv', sep=''), header = T)[-1,]  # Slow
  thisFD = as.numeric(thisFile$framewise_displacement)
  fd = c(fd, mean(thisFD))
  
}

df = data.frame(fd, 'id'=paste('sub', 1:Nsubs, sep=''))
[... 398 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1200p $TMPDIR/supp.txt | grep -v '^ *$' | head -230; cd $TMPDIR; PYTHONPATH=py python -W ignore -c "
import fitz,glob
d=fitz.open(glob.glob('paper/*.pdf')[0])
for i in (1,2,3,4,5): d[i].get_pixmap(dpi=110).save(f'p{i+1}.png')"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rn "claims_check" .github docs --include=* | head; grep -liE "AAL|atlas" claims/*.yaml | wc -l; grep -l "fMRIPrep\|fMRIprep" claims/*.yaml | head -12; grep -hi -B2 -A12 "github" claims/*.yaml | grep -iE "data: (with_inputs|elsewhere)|where:.*github" | sort | uniq -c | sort -rn | head; grep -rhiE "^# .*(behaviou?ral data|repository).*github" claims/*.yaml | head
```

```
docs/agents/claims-check.md:5:1. Run `python tools/claims_check.py {claims} paper/<text>.txt`: it validates the file and checks every quote word for word and every recorded p-value and interval against the text.
docs/agents/claims.md:7:Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.
docs/agents/answer.md:5:For each question not yet answered: check the claim against the paper and decide whether the claims file misreads it. Where it does, amend the claim (its statement, source, quote, expected values or criterion, as the paper shows), and say in the question's `answer` what changed and why, quoting the passage briefly. Where it does not, leave the claim as it is and say in `answer` why it stands. A question that only asks for a method detail the claims file lacks is not yours to settle: the author takes such details from the paper (Author, step 1.6); say so in `answer` and change nothing. Set `answered: {date}` on each question. Check quotes with `python tools/claims_check.py`.
docs/pilot-notes/bardsley-2018-01.md:100:`claims_check.py` reports seven p-values as not found that the claims file's
docs/pilot-notes/agarwal-2018-01.md:51:failed on a second image layout, both fixed, and `tools/claims_check.py`
docs/pilot-notes/cserpan-2021-01.md:57:NCBI, and `tools/claims_check.py` printed only its usage text in the author's
docs/protocol.md:177:quote is word for word (the quote checker, `tools/claims_check.py`, does this
122
claims/bierlich-2024.yaml
claims/fajardo-valdez-2024.yaml
claims/keles-2024.yaml
claims/wyngaarden-2026.yaml
    301   data: elsewhere
     24   where: GitHub BUNPC/OCTBesselStall
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && mkdir -p nlt && cd nlt && curl -sfL https://raw.githubusercontent.com/cosanlab/nltools/v0.4.7/nltools/stats.py -o stats.py || curl -sfL https://raw.githubusercontent.com/cosanlab/nltools/master/nltools/stats.py -o stats.py; wc -l stats.py; grep -n "^def " stats.py | grep -iE "isc|isfc|boot|perm"; python - <<'E'
import re
s=open('stats.py').read()
for f in ['_compute_isc_group','isc_group','_bootstrap_isc','isc','_permute_isc_group','isfc','_calc_pvalue']:
    m=re.search(r'^def '+f+r'\(.*?(?=^def |^class |\Z)',s,re.S|re.M)
    print(m.group(0) if m else 'NO '+f)
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/nlt"; for v in v0.5.0 v0.5.1 main master; do curl -sfL https://raw.githubusercontent.com/cosanlab/nltools/$v/nltools/stats.py -o s_$v.py && echo "$v $(grep -c isc_group s_$v.py)"; done; f=$(grep -l "def isc_group" s_*.py | head -1); echo $f; python - $f <<'E'
import re,sys
s=open(sys.argv[1]).read()
for f in ['_compute_isc_group','_permute_isc_group','isc_group','_calc_pvalue','_compute_isc','_bootstrap_isc']:
    m=re.search(r'^def '+f+r'\(.*?(?=^def |^class |\Z)',s,re.S|re.M)
    print(m.group(0) if m else 'NO '+f)
E
```

**Agent calls Bash**

```bash
grep -n -iE "atlas|data: |^#" claims/keles-2024.yaml claims/wyngaarden-2026.yaml claims/bierlich-2024.yaml | cut -c1-220 | head -120
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p2.png"
}
```

Result: the fetched text is not kept.

Result: no output.

```
claims/keles-2024.yaml:1:# Claims for Keles et al. (2024), Sci Data 11, 214, "Multimodal single-neuron, intracranial EEG,
claims/keles-2024.yaml:2:# and fMRI brain responses during movie watching in human patients", on dandiset 000623.
claims/keles-2024.yaml:3:# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-23,
claims/keles-2024.yaml:4:# protocol pilot-10 as stated in docs/protocol.md (Reader).
claims/keles-2024.yaml:5:#
claims/keles-2024.yaml:6:# Text read. The version of record (open access, CC BY 4.0) as served by Europe PMC
claims/keles-2024.yaml:7:# (paper/10.1038-s41597-024-03029-1.txt): Background and Summary, Methods, Data Records,
claims/keles-2024.yaml:8:# Technical Validation, Usage Notes, Code availability, Table 1 and the legends of Figures 1 to 7.
claims/keles-2024.yaml:9:# The paper is a Data Descriptor and has no supplement. No PDF was available and no figure was
claims/keles-2024.yaml:10:# opened; numbers shown only in figures (the per-area neuron counts of Fig. 2h) are read from the
claims/keles-2024.yaml:11:# text as noted under `inferred`.
claims/keles-2024.yaml:12:#
claims/keles-2024.yaml:13:# Code read. github.com/rutishauserlab/bmovie-release-NWB-BIDS at commit 8c35290 (2024-02-27),
claims/keles-2024.yaml:14:# linked under Code availability. It holds: gen_table1_subj_info.py (Table 1, with the ages and
claims/keles-2024.yaml:15:# sexes of the four fMRI-only participants entered by hand); ephys_qc/gen_figure2ah_singleunitQC.py
claims/keles-2024.yaml:16:# (spike-sorting metrics, Fig. 2a-h); gen_figure3_eyetracking.py (gaze heatmap correlations and
claims/keles-2024.yaml:17:# missing gaze, Fig. 3a); gen_figure3_recogtask_roc.py (ROC, AUC and the confidence-accuracy
claims/keles-2024.yaml:18:# t-test, Fig. 3b,c); ephys_utills.py (AUC, d', confidence split, inclusion rule, gaze binning and
claims/keles-2024.yaml:19:# heatmaps); singleneuron/examine_neurons_recognitiontask.py and examine_neurons_scenecuts.py
c
[... 100 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo/fMRI analysis"; cat roi_visualization.R; grep -rn "tSNR\|tsnr" --include=*.py --include=*.R .. | head; python - <<'E'
import json
for f in ['fMRI analysis.ipynb','GLM_2nd_level_ROI.ipynb']:
    nb=json.load(open(f))
    print(f,nb['metadata'].get('language_info',{}).get('version'),sum(bool(c.get('outputs')) for c in nb['cells']))
E
```

```
library(rstatix)
library(ggplot2)
library(ggpubr)
library(openxlsx)
library(dplyr)
library(RColorBrewer)
library(wesanderson)
library(lme4)
library(nparLD)
library(lmerTest)
library(jtools)
library(readxl)

options("scipen"=100, "digits"=4)

# Load the data and fix the order of the columns
data_sugarfree = read_excel('D:/fmri_sugar/results/glm_roi/avgbeta_sugarfree.xlsx')[,-1]
#data_sugarfree = data_sugarfree[,-which(colnames(data_sugarfree)=='subject-sub-0')]
data_nonedible = read_excel('D:/fmri_sugar/results/glm_roi/avgbeta_nonedible.xlsx')[,-1]
#data_nonedible = data_nonedible[,-which(colnames(data_nonedible)=='subject-sub-0')]
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p claims/wyngaarden-2026.yaml; grep -n -A3 "^checks" claims/wyngaarden-2026.yaml; python - <<'E'
import json
print(json.dumps(json.load(open('schemas/claims.schema.json'))['$defs']['statistic'],indent=0)[:3500])
E
```

```
# Claims for Wyngaarden, Nambiar, Dennison, Alloy, Fareri, Jarcho & Smith, "Trait reward
# sensitivity and behavioral motivation are associated with connectivity between the default mode
# network and the striatum during reward anticipation", doi:10.3758/s13415-025-01396-9, on
# OPENNEURO:ds004920.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# TEXT READ. The full text as served by PubMed Central (PMC13059662, JATS flattened), in
# paper/10.3758-s13415-025-01396-9.txt, and the supplement (MOESM1, docx) with Supplementary
# Methods SM1 to SM3, Supplementary Tables 1 and 2 and the images of Supplementary Figures 1 and 2.
# No PDF and no images of the main figures were supplied, so Figures 1 to 4 were read from their
# legends. The pre-registration (aspredicted.org/PQA_WPB) was not opened.
#
# CODE READ. https://github.com/DVS-Lab/istart-mid-clean at commit
# e546e42c7f30e50c6e9a97d669fb35f4d2de2f18, the repository the paper links. It holds the FSL scripts
# and templates (code/L1stats.sh, L2stats.sh, gen_zstats.sh, templates/), the RT notebooks
# (code/generate_RTs.ipynb, Behave_pub.ipynb, Behave_update.ipynb), exclusions.ipynb,
# composite_scores.m, the group models (code/istart-MID-plots.R, H2.ipynb) and the network maps
# (masks/networkmasks). It does not hold the ventral striatum mask (seed-VS.nii.gz).
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo/fMRI analysis"; python - <<'E'
import json
nb=json.load(open('fMRI analysis.ipynb'))
for i,c in enumerate(nb['cells']):
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if t: print(f'--[{i}]',t[:3500])
E
```

```
--[7] <IPython.core.display.SVG object>
--[13] <Figure size 950x260 with 6 Axes>
--[14]                      ROI       ISC  BH-correctd p-value
14        Temporal_Sup_R  0.111413             0.002766
13        Temporal_Sup_L  0.087407             0.002766
16   Temporal_Pole_Sup_R  0.037841             0.002766
15   Temporal_Pole_Sup_L  0.039829             0.002766
18        Temporal_Mid_R  0.036268             0.007545
17        Temporal_Mid_L  0.081851             0.002766
10           Precuneus_R  0.026368             0.019219
9            Precuneus_L  0.021186             0.015622
6         Parietal_Inf_R  0.025650             0.008938
12              Heschl_R  0.042296             0.005533
11              Heschl_L  0.024747             0.005533
3   Frontal_Sup_Medial_R  0.019631             0.015492
2   Frontal_Sup_Medial_L  0.020908             0.008299
5      Frontal_Med_Orb_R  0.016959             0.015561
4      Frontal_Med_Orb_L  0.024354             0.002766
1    Frontal_Inf_Orb_2_R  0.017608             0.018443
0    Frontal_Inf_Orb_2_L  0.019491             0.033197
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; pip install -q --target py scipy 2>&1|tail -1; PYTHONPATH=py python - <<'E'
import numpy as np
from scipy import stats
T=np.array([[3.4717381 , 1.56629018, 3.33267484, 2.12316488, 1.2616064 ],[1.72511488, 3.25639978, 1.29540077, 1.50161254, 2.58856127],[2.92642661, 1.24641091, 5.05316908, 4.93667302, 3.39275189],[1.24016703, 0.95789731, 3.96121016, 5.12480513, 2.6927486 ],[1.82933828, 2.71456159, 3.39114483, 3.77190118, 4.41229327]])
n=['ROL','vmPFC','SMG','PCu','ACC']
for df in(48,98):
  p=2*stats.t.sf(T,df)
  print(df,'holm-first',25*p.min())
p=2*stats.t.sf(T,48)
print('BH25\n',np.round(stats.false_discovery_control(p.ravel()).reshape(5,5),4))
off=~np.eye(5,dtype=bool)
q=np.full((5,5),np.nan);q[off]=stats.false_discovery_control(p[off]);print('BH20\n',np.round(q,4))
print(2*stats.t.sf(1.725,98),2*stats.t.sf(1.725,48))
for r,N in((.042,9000),(.005,9000),(.023,4500),(.008,4500)): 
  t=r*np.sqrt((N-2)/(1-r*r));print(r,N,2*stats.t.sf(t,N-2))
E
cd - >/dev/null; grep -n -iE "atlas|parcellation|schaefer|harvard" claims/*.yaml | grep -iE "input|pinned|with_inputs|standard tool" | cut -c1-260 | head -15
git ls-files papers | grep -i ntoum
```

```
WARNING: Target directory /tmp/claude-1001/py/bin already exists. Specify --upgrade to force replacement.
48 holm-first 0.0001315805936084309
98 holm-first 3.740545392588262e-05
BH25
 [[3.900e-03 1.630e-01 4.200e-03 6.080e-02 2.301e-01]
 [1.263e-01 4.700e-03 2.301e-01 1.747e-01 2.120e-02]
 [1.090e-02 2.301e-01 1.000e-04 1.000e-04 3.900e-03]
 [2.301e-01 3.429e-01 1.200e-03 1.000e-04 1.740e-02]
 [1.082e-01 1.740e-02 3.900e-03 1.900e-03 4.000e-04]]
BH20
 [[      nan 1.769e-01 5.500e-03 7.080e-02 2.326e-01]
 [1.399e-01       nan 2.326e-01 1.863e-01 2.540e-02]
 [1.490e-02 2.326e-01       nan 2.000e-04 5.500e-03]
 [2.326e-01 3.429e-01 2.500e-03       nan 2.160e-02]
 [1.226e-01 2.160e-02 5.500e-03 3.000e-03       nan]]
0.08767982604192544 0.09096170971778579
0.042 9000 6.728855591339555e-05
0.005 9000 0.6353011583431122
0.023 4500 0.12291272813597445
0.008 4500 0.5916021130021177
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 140,160p claims/wyngaarden-2026.yaml; grep "data:" claims/wyngaarden-2026.yaml claims/fajardo-valdez-2024.yaml| sort | uniq -c; sed -n 36,48p claims/o-connor-2022.yaml; grep -n -i "atlas" claims/fajardo-valdez-2024.yaml | head -5; for f in $(grep -liE "AAL|Schaefer|Harvard-Oxford|Desikan" claims/*.yaml); do echo "$f $(grep -c 'data: with_inputs' $f) $(grep -c '^- id' $f)"; done | head -40
```

```
# Group models are ordinary least squares with main effects and the product term (istart-MID-plots.R).
# For the three-contrast imaging families the corrected threshold is p < 0.0167 (SM2).
# Where a shared method lists several readings, the outcome is the one they all give; when they
# differ, the protocol's rule for an assumption applies.
#
# OUTSIDE INPUTS. Every VS claim needs the atlas mask, and every connectivity claim also the Smith
# et al. (2009) network maps, so these claims are with_inputs. Whether the dataset holds the
# questionnaire scores is for the author to find; the code repository has questionnaire files.
schema_version: 2
paper: doi:10.3758/s13415-025-01396-9
claims:
- id: rt-condition-effect
  statement: Reaction times in the MID task differ between the five incentive conditions.
  source: Results, Anticipatory pleasure moderates the relationship between reward sensitivity and
    behavioral motivation, paragraph 1; Figure 2B
  quote: A repeated-measures ANOVA revealed a significant effect of condition on RTs, F (4,180) = 5.022,
    p < 0.001
  statistics:
  - test: repeated-measures ANOVA, effect of condition
    statistic: F(4, 180) = 5.022
[... 58 more lines not kept]
```

**Agent**

Checked: the off-diagonal cells in the authors' own ISFC output carry other t values than the ones the paper prints for those pairs. Now writing the claims file.

**Agent calls Bash**

```bash
cat > claims/ntoumanis-2024.yaml <<'EOF'
# Claims for Ntoumanis, Sheronova, Davydova, Dolgaleva, Jaaskelainen, Kosonogov, Shestakova &
# Klucharev (2024), "Deciphering the neural responses to a naturalistic persuasive message", PNAS,
# doi:10.1073/pnas.2401317121, on OPENNEURO:ds005518.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-02, protocol as stated in docs/protocol.md.
#
# TEXT READ. The full text as served by PubMed Central (PMC11513929, JATS flattened), in
# paper/10.1073-pnas.2401317121.txt, and the SI Appendix (PDF; Figures S1 to S5, Tables S1 to S7).
# The images of Figures S1 to S3 were opened. No PDF of the main text was supplied, so Figures 1 to
# 6 were read from their legends. Statistics taken from the SI (Table S1, Figure S1) are not in the
# main text file, so the quote checker finds them only when it is also given the text of the SI.
#
# CODE READ. https://github.com/intoumanis/fMRI_persuasion at commit
# c7b0b80caa4aa7414710247c009785e3e9ea3bf1 (2024-01-15), the repository the paper links. It holds
# the behavioral statistics (Behavioral/behavioral_analysis.R), the group comparisons of Table 2
# (Behavioral/control_analysis.R), the preprocessing (fMRI preprocessing/), the ISC, ISC contrast,
# ISFC and post hoc correlations (fMRI analysis/fMRI analysis.ipynb) and the GLM
# (glm_1st_level.py, GLM_2nd_level_ROI.ipynb, roi_visualization.R). It has no code for the ISRSA,
# the spatial ISC, the regression to the mean model, the correlations of WTP with activity, the
# correlation of BMI with ISC, or the tSNR. The functions isc, isc_group and isfc are those of
# nltools, read in its versions 0.4.7 and 0.5.0 (isc_group exists from 0.5.0).
# What the reader saw beyond code: the result tables printed in fMRI analysis.ipynb (cells 14, 20,
# 24, 36 to 38). The repository's data files were not opened. Of the dataset only the identifier
# was used.
#
# DATA THE PAPER USED. 50 participants (25 female, 25 male, 18 to 32 y, mean 21.4), one fMRI session
# each, about 1,239 volumes (41 min), TR 2 s, 2 mm voxels, 44 slices, and a T1 image. One
# continuous scan ("task-narrative" in the code) holds bidding block 1 (90 trials), the healthy
# eating call (7 min audio) and bidding block 2 (the same 90 products). Trial: product image 4 s,
# up to 10 s to bid, fixation 2 to 6 s. Products: 30 sugar-containing, 30 sugar-free, 30 nonedible.
# Per trial: willingness to pay (WTP), 0 to 150 MU in steps of 10, 0 when no response. Per product
# and participant, before the scan: tastiness, sweetness and familiarity (1 to 7). Per participant:
# age, sex, weight, height, education, and scores of conformity, susceptibility to interpersonal
# influence and five personality traits.
# Where the data are: the paper gives openneuro.org/datasets/ds005518/versions/1.0.0. The code
# repository also holds behavioral data: Behavioral/Dataset.xlsx (trial table with bids, ratings and
# traits, by its use in the code), Behavioral/traits/*.csv, Behavioral/movements/*.tsv (fMRIPrep
# confounds of each participant) and fMRI analysis/deltas.csv (corrected dWTP of each participant,
# without an identifier column in the code that writes it). Whether the dataset holds the bids,
# ratings and questionnaires is the author's to find.
# The ROIs are those of the AAL3v1 atlas (ref. 98; the notebook gives neurovault.org/images/395092).
# It is a published anatomical parcellation and brings in no measurements, so claims that use it are
# left as `dataset`; the author pins it.
#
# INCONSISTENCIES, in the paper and between the paper and its code.
#  I1 ISFC statistics. The text prints t(98) for 50 participants in two groups. The notebook's test
#     (cell 35) is an independent-samples t test on one value per participant, df 48, and its
#     printed adjusted P-values agree with df 48. The four t and P-values of the text occur in the
#     printed matrices of cells 36 and 37 (order ROL, vmPFC, SMG, precuneus, ACC; row is the
#     participant's region, column the group average's), but in other cells than the text says.
#     4.412 is the diagonal cell of ACC, 5.125 the diagonal cell of precuneus, 3.772 is ACC by
#     precuneus (the text gives it for ACC and SMG), 1.725 is vmPFC by ROL and P = 0.021 is the
#     diagonal cell of ROL (the text gives both for SMG and ROL; t = 1.725 by itself would give P =
#     0.09). For the pairs the text names, cell 36 has: ACC and precuneus 3.772 and 2.693, ACC and
#     SMG 3.391 and 3.393, precuneus and SMG 3.961 and 4.937, SMG and ROL 2.926 and 3.333. The set
#     of significant pairs is the same.
#  I2 ISFC correction. The paper says Benjamini-Hochberg (BH). The notebook calls R's p.adjust with
#     no method, which is Holm, over all 25 cells. Applied to the t-values of cell 36 with df 48,
#     BH also makes vmPFC and ACC significant (adjusted P about 0.02 in both directions).
#  I3 ISRSA model. The Methods define behavioral similarity as min(dWTP_i, dWTP_j), which is high for
#     two persuaded participants. The legend of Figure 4 says the model assigns low similarity to
#     pairs who were persuaded. See G.
#  I4 Linear mixed models. The Methods list healthiness, tastiness and familiarity as regressors.
#     Table 1, the Procedure and the code have tastiness, sweetness and familiarity, used here.
#  I5 Order of participants. fMRI analysis.ipynb sorts file names as text (sub-1, sub-10, sub-11,
#     ...) and pairs them by position with the rows of deltas.csv, which has no identifier.
#     roi_visualization.R does the same. If those rows are in numerical order, the code gave most
#     participants another participant's dWTP. Whether they are was not checked, as it needs the
#     data. See C.
#  I6 Event labels. Both create_events scripts write the product categories of block 1 for the
#     trials of block 2 as well. If the order of products differed between blocks, the block 2
#     labels are wrong in files written by them. See H.
#  I7 The Wilcoxon statistics of Table 2 are garbled ("0.340" for age and "349" for head motion).
#     With groups of 24 and 26, W = 340 fits the printed P = 0.596.
#
# SHARED METHODS, cited by letter in the criteria.
#
# B. CHANGE IN WTP. Results, Behavioral Results, paragraph 1: WTP of a product in block 2 minus its
#    WTP in block 1. behavioral_analysis.R averages the bids per participant, block and condition
#    and takes block 2 minus block 1, one value per participant and condition. Missing responses are
#    0 (Bidding Task). The corrected dWTP is the sugar-free (or sugar-containing) value minus the
#    nonedible value. Paired t tests are two-sided with BH over the three comparisons (Methods,
#    Behavioral Data Analysis; pairwise_t_test in the code). Cohen's d is the mean of the paired
#    differences over their SD (rstatix cohens_d, paired).
#
# P. PREPROCESSING (Methods, FMRI Data Preprocessing; step4_fmriprep.sh). fMRIPrep 22.0.2, slice
#    timing to the middle of the TR, motion correction, MNI152NLin6Asym at 2 mm, ICA-AROMA
#    (non-aggressive), smoothing 6 mm FWHM (the code uses the smoothAROMAnonaggr output and adds no
#    other smoothing). Then nilearn clean_img: the 6 motion parameters, their squares, derivatives
#    and squared derivatives regressed out, linear detrending, unit variance, over the whole scan.
#    Variant from post_fmriprep.py, which disagrees with the Methods: also CSF and white matter
#    signals with their derivatives and squares, and every motion_outlier column. Methods first;
#    the code's choice is shown where it can be run.
#
# T. NARRATIVE WINDOW AND ROIS. Methods, Temporal ISC: the scan from the onset of the healthy eating
#    call, without the first 5 TRs and the last TR. crop.py takes the onset volume of the event
#    "narrative" (1-based, from create_events_in_volumes.R, the first volume whose middle is after
#    the onset) plus 5 volumes, and keeps 207 volumes. The length is open. Readings are (T1) 207
#    volumes (crop.py); (T2) 208 volumes (Methods, Spatial ISC, two halves of 104 TRs); (T3) 204
#    volumes (7 min is 210 TRs, less 6). T1 is the main reading, as the code settles it. The
#    author must establish whether the dataset's event onsets are in volumes or seconds, since the
#    code has a script for each. ROI signal is the mean over the voxels of each of the 166 regions
#    of AAL3v1. Code names of the five ROIs: Precuneus_L (left precuneus), SupraMarginal_R (right
#    supramarginal gyrus, SMG), Frontal_Med_Orb_L (left vmPFC), ACC_pre_R (right pregenual ACC),
#    Rolandic_Oper_R (right rolandic operculum, ROL).
#
# C. GROUPS. Methods, Temporal ISC, paragraph 2: persuaded when the corrected sugar-free dWTP is
#    above its median, 3.0, else unpersuaded. Each participant has their own dWTP. Variant for
#    diagnosis (I5): dWTP in numerical order of participants paired with scans in text order.
#
# D. ISC. Pearson correlation of the ROI signal between every pair of participants; the mean over
#    pairs after Fisher z, transformed back (nltools, metric "mean"). Methods, paragraph 1 says only
#    "mean" for the whole-sample ISC; the code applies Fisher z there too. Whole sample: 10,000
#    bootstraps of participants, pairs of the same participant left out, one-tailed P = (1 + number
#    of bootstrapped ISC minus observed ISC at or above the observed ISC) / 10,001. Groups: ISC of
#    the persuaded pairs and of the unpersuaded pairs, their difference, and a two-tailed
#    permutation of participants between groups, 10,000 permutations (number from the code, not in
#    the paper). Both BH corrected over the 166 ROIs, threshold 0.05.
#
# E. SUBJECT-LEVEL ISC. Results, Persuasion Modulates Neural Responses, paragraph 2, and cells 46 to
#    51: for each participant the median of its pairwise correlations with all 49 others.
#
# F. ISFC. Methods, ISFC; cells 30 to 37. The five ROIs of T. For each participant, the correlation
#    of each ROI's signal with each ROI's signal averaged over the remaining participants. The
#    Methods do not say of which group; the code uses the participant's own group, and is followed.
#    It gives an asymmetric 5 by 5 matrix per participant. An independent-samples t test (equal
#    variances, unpersuaded minus persuaded) per cell. How the two directions of a pair enter the
#    test, and the family corrected, are open, as the text's df (98) and the code's (48) disagree.
#    Readings are (F1) each direction tested alone on 50 values, BH over the 25 cells, a pair
#    significant when either direction is (the rule of cell 38); (F2) both directions of a pair
#    pooled, 100 values, which gives df 98, BH over the 10 pairs; (F3) each participant's matrix made
#    symmetric by averaging, 50 values, BH over the 10 pairs. Holm over 25 cells (the code, I2) is a
#    variant.
#
# G. ISRSA. Methods, ISRSA; not in the code. Spearman correlation, over the 1,225 pairs, of the
#    pairwise ISC of an ROI with the behavioral similarity. P is the share of 10,000 permutations of
#    participants (rows and columns of the behavioral matrix together) whose correlation exceeds the
#    observed one (one-sided). Open: the direction of the model (I3) and the dWTP used. Readings of
#    the direction are (G1) the legend's, similarity low for persuaded pairs, as the minimum of the
#    two values of minus dWTP; (G2) the formula as printed, the minimum of the two dWTP. Each is run
#    with (a) the corrected sugar-free dWTP, which defines the groups and the post hoc tests, and
#    (b) the uncorrected sugar-free dWTP, as the words of this section have it.
#
# H. EVENT-RELATED GLM. Methods, Event-Related Analysis; glm_1st_level.py; roi_visualization.R.
#    First level on the fMRIPrep preprocessed (not AROMA) image in MNI152NLin6Asym, 6 mm smoothing,
#    events of 4 s at product onset in six conditions (category by block) and the narrative (425 s),
#    nilearn defaults (Glover HRF, cosine drift, AR(1) noise), confounds the 6 motion parameters,
#    CSF, white matter and framewise displacement. Contrast per category: block 2 minus block 1,
#    effect size averaged over the voxels of the ROI. The Methods do not give the hemisphere; the
#    code uses the left ROI of each (Frontal_Med_Orb_L for vmPFC, N_Acc_L for NAcc, Occipital_Sup_L
#    for SOG) and is followed. Block 2 trials take the category of the product shown. Where the
#    event files cannot be checked or are wrong (I6), the labels as the code writes them are a
#    variant. Groups as in C.
#
# J. ACTIVITY BY TRIAL. Results, Neural Responses to Food Images, paragraph 3. Correlation over all
#    participants, conditions and blocks; the printed r and P fit about 9,000 points for WTP (50
#    participants, 180 trials) and about 4,500 for dWTP (50 participants, 90 products). This
#    was inferred from r and P; the paper gives no n. Not in the code, so how activity was
#    estimated per trial is open. Readings are (J1) one GLM per participant with a
#    regressor for every trial (least squares all); (J2) one GLM per trial with the other trials as
#    one regressor (least squares separate). All other settings, ROIs included, as in H. The
#    coefficient is open as well: Pearson (used for the other correlation with dWTP in the Results)
#    or Spearman. For dWTP, activity is open too: (Ja) block 2 minus block 1 of the product's
#    activity; (Jb) the block 2 activity.
#
# K. SPATIAL ISC. Methods, Spatial ISC; not in the code. Per ROI, a shared response model with 100
#    features fitted over all 50 participants on one half of the narrative (104 TRs) and applied to
#    the other half, and the reverse, then the halves joined. At each TR, the correlation between
#    participants of the spatial pattern, averaged over TRs for the average test. Open: (K1) pairwise
#    correlations within each group averaged, as for the temporal ISC (D); (K2) each participant
#    with the mean of the others of the group (the leave-one-out form of ref. 39). The implementation
#    of the shared response model is open: probabilistic (ref. 40, the standard choice) is used and
#    deterministic is a variant. With window T1 (207 volumes) the second half has 103. Group test:
#    two-tailed permutation of participants, 5,000 permutations, BH over the five ROIs.
#
# TOLERANCES. 10% of the reported value, except where the paper gives a confidence interval or
# standard error for the number: then half the interval, or the standard error. Counts of
# participants have tolerance 0. Where a shared method or criterion lists several readings, the
# protocol's rules for readings apply (Reader, step 3), and absence is judged on the paper's test.
schema_version: 2
paper: doi:10.1073/pnas.2401317121
claims:
- id: fig1-condition-effect
  statement: The change in willingness to pay (dWTP) after the healthy eating call differs between
    sugar-containing, sugar-free and nonedible products.
  source: Results, Behavioral Results, paragraph 1; Figure 1
  quote: This revealed a statistically significant effect of Condition on the ΔWTP (F(2,98) = 15.89, P <
    0.0001, generalized eta-squared = 0.15
  statistics:
  - test: one-way repeated measures ANOVA, effect of Condition
    statistic: F(2,98) = 15.89
    p: 0.0001
    p_relation: "<"
    n: 50 participants
  expected:
  - quantity: F statistic of Condition
    value: 15.89
    tolerance: 1.589
  - quantity: generalized eta-squared
    value: 0.15
    tolerance: 0.015
  criterion: dWTP per participant and condition as in B. One-way repeated measures ANOVA with
    Condition within participants (Methods, Behavioral Data Analysis; anova_test in
    behavioral_analysis.R, which applies the Greenhouse-Geisser correction to the degrees of freedom
    when sphericity fails; the printed 2 and 98 are uncorrected). Reproduced when the effect has P <
    0.05 and both values are within tolerance; partially reproduced when only P < 0.05 holds.
- id: fig1-sugarfree-above-containing
  statement: dWTP is higher for sugar-free than for sugar-containing products.
  source: Results, Behavioral Results, paragraph 1; Figure 1
  quote: participants’ ΔWTP for sugar-free products was higher than for sugar-containing products (t(49)
    = 4.87, P < 0.0001, Cohen’s d = 0.689)
  statistics:
  - test: post hoc paired-samples t test
    statistic: t(49) = 4.87
    p: 0.0001
    p_relation: "<"
    corrected: Benjamini-Hochberg
    n: 50 participants
  expected:
  - quantity: t statistic, sugar-free minus sugar-containing
    value: 4.87
    tolerance: 0.487
  - quantity: Cohen's d
    value: 0.689
    tolerance: 0.069
  criterion: Paired t test as in B. Reproduced when the corrected P < 0.05 with sugar-free higher and
    both values are within tolerance; partially reproduced when only the test holds.
- id: fig1-sugarfree-above-nonedible
  statement: dWTP is higher for sugar-free than for nonedible products, so the call raised the
    valuation of sugar-free food relative to the control condition.
  source: Results, Behavioral Results, paragraph 1; Figure 1
  quote: and for nonedible products (t(49) = 4.12, P = 0.0002, Cohen’s d = 0.58)
  statistics:
  - test: post hoc paired-samples t test
    statistic: t(49) = 4.12
    p: 0.0002
    corrected: Benjamini-Hochberg
    n: 50 participants
  expected:
  - quantity: t statistic, sugar-free minus nonedible
    value: 4.12
    tolerance: 0.412
  - quantity: Cohen's d
    value: 0.58
    tolerance: 0.058
  criterion: Paired t test as in B. Reproduced when the corrected P < 0.05 with sugar-free higher and
    both values are within tolerance; partially reproduced when only the test holds.
- id: fig1-containing-nonedible-same
  statement: dWTP does not differ between sugar-containing and nonedible products.
  source: Results, Behavioral Results, paragraph 1; Figure 1
  quote: ΔWTP for sugar-containing products and nonedible products did not differ (t(49) = 1.72, P =
    0.092, Cohen’s d = 0.24)
  statistics:
  - test: post hoc paired-samples t test
    statistic: t(49) = 1.72
    p: 0.092
    corrected: Benjamini-Hochberg
    n: 50 participants
  criterion: A claim of absence, judged on the paper's paired t test as in B. Reproduced when the
    corrected P is 0.05 or more, not reproduced when it is below. The t, its sign and Cohen's d
    (paper 1.72 and 0.24) are reported either way.
- id: tables1-effect-survives-rtm
  statement: After controlling for regression to the mean, WTP in block 2 remains higher for
    sugar-free than for nonedible products (estimate 9.180), and sugar-containing products do not
    differ from nonedible ones (estimate -0.367).
  source: SI Appendix, Table S1; Results, Behavioral Results, paragraph 1
  quote: Our behavioral results remained statistically significant after controlling for the RTM
  statistics:
  - about: sugar-free against nonedible, WTP in block 2
    test: ANCOVA, coefficient of Condition sugar-free
    statistic: estimate 9.180, SE 1.594
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: 6.030
      high: 12.330
  - about: sugar-containing against nonedible, WTP in block 2
    test: ANCOVA, coefficient of Condition sugar-containing
    statistic: estimate -0.367, SE 1.594
    p: 0.818
    ci:
      level: 0.95
      low: -3.516
      high: 2.783
  expected:
  - quantity: coefficient of sugar-free against nonedible
    value: 9.180
    tolerance: 3.15
    unit: MU
  - quantity: coefficient of sugar-containing against nonedible
    value: -0.367
    tolerance: 3.15
    unit: MU
  criterion: The model of Table S1, WTP in Block 2 ~ Condition + Adjusted WTP in Block 1, where the
    adjusted value is the block 1 WTP minus the average block 1 WTP, by ordinary least squares with
    nonedible as the reference. Not in the code. The unit of analysis is not stated; the mean per
    participant and condition (150 rows) is used, as the printed intervals have the width of a t
    with about 146 degrees of freedom. The average that is subtracted is open. Readings are (a) the
    mean over all participants and conditions; (b) the mean within each condition. Reproduced when,
    under one reading, the sugar-free coefficient is positive with P < 0.05, the sugar-containing
    one has P of 0.05 or more, and both are within tolerance (half of the printed intervals).
    Partially reproduced when the two tests hold but a value is outside.
- id: table1-sugarfree-tasty-nonsweet
  statement: For sugar-free products, dWTP increases with perceived tastiness (1.096) and decreases
    with perceived sweetness (-1.214).
  source: Table 1; Results, Behavioral Results, paragraph 2
  quote: after listening to the healthy eating call, participants increased their WTP, especially for
    sugar-free products perceived as tasty and nonsweet
  statistics:
  - about: coefficient of tastiness, sugar-free products
    test: linear mixed effects model
    statistic: estimate 1.096, SE 0.397
    p: 0.01
    p_relation: "<"
  - about: coefficient of sweetness, sugar-free products
    test: linear mixed effects model
    statistic: estimate -1.214, SE 0.433
    p: 0.01
    p_relation: "<"
  expected:
  - quantity: coefficient of tastiness, sugar-free products
    value: 1.096
    tolerance: 0.397
    unit: MU per rating point
  - quantity: coefficient of sweetness, sugar-free products
    value: -1.214
    tolerance: 0.433
    unit: MU per rating point
  criterion: One value per participant and product, the block 2 bid minus the block 1 bid. Linear
    mixed model dWTP ~ tastiness + familiarity + sweetness with a random intercept per participant,
    sugar-free products only, fitted with lmer and its default REML (behavioral_analysis.R, model2;
    the Methods name healthiness in place of sweetness, see I4). Two-sided tests of the coefficients
    as lmerTest gives them. Reproduced when both coefficients have the printed sign, P < 0.05 and a
    value within one printed standard error; partially reproduced when that holds for one of them.
    The familiarity coefficient (paper 0.222, SE 0.329, not marked significant) is reported.
- id: table1-sugarcontaining-no-moderation
  statement: Perceived tastiness, sweetness and familiarity do not modulate the dWTP for
    sugar-containing products.
  source: Table 1; Results, Behavioral Results, paragraph 2
  quote: However, such product characteristics did not modulate the effect of the healthy eating call on
    the WTP for sugar-containing products
  criterion: A claim of absence. The model of table1-sugarfree-tasty-nonsweet on the sugar-containing
    products (behavioral_analysis.R, model1). Reproduced when none of the three coefficients has P <
    0.05, not reproduced when any does. The coefficients are reported against the paper's (tastiness
    0.222, SE 0.348; sweetness -0.385, SE 0.433; familiarity -0.182, SE 0.322). The paper marks none
    as significant and prints no P-value for them.
- id: tables2-no-trait-moderation
  statement: Neither the corrected dWTP for sugar-free food nor that for sugar-containing food
    correlates with age, BMI, conformity, susceptibility to influence or the five personality traits.
  source: SI Appendix, Table S2; Results, Behavioral Results, paragraph 2
  quote: an exploratory correlation analysis showed that the efficiency of expert persuasion was not
    moderated by participant’s demographic characteristics or personality traits
  criterion: A claim of absence. Spearman correlation over the 50 participants of each of the nine
    characteristics with each of the two corrected dWTP values (B), P-values BH corrected over the
    18 tests (Methods, Behavioral Data Analysis, paragraph 3; Table S2; behavioral_analysis.R).
    Reproduced when no corrected P is below 0.05, not reproduced when any is. The coefficients are
    reported next to those of Table S2, where the largest is conscientiousness with sugar-containing
    food (r = .390, corrected p = .094). The note to Table S2 adds no difference between sexes (t
    tests, p = .608 and .705) or education levels (ANOVA, p = .126 and .272), reported as well.
- id: median-split-groups
  statement: A median split of the corrected sugar-free dWTP at 3.0 gives 24 persuaded and 26
    unpersuaded participants.
  source: Methods, Temporal ISC, paragraph 2
  quote: participants with the corrected ΔWTP > 3.0 were thought to belong to the persuaded group (n =
    24), whereas participants with corrected ΔWTP ≤ 3.0 were thought to belong to the unpersuaded
    group (n = 26)
  expected:
  - quantity: median of the corrected sugar-free dWTP
    value: 3.0
    tolerance: 0.3
    unit: MU
  - quantity: persuaded participants
    value: 24
    tolerance: 0
  - quantity: unpersuaded participants
    value: 26
    tolerance: 0
  criterion: Corrected sugar-free dWTP as in B, groups as in C. Reproduced when the median is within
    tolerance and the two counts are exact. Partially reproduced when the median is within tolerance
    and a count differs. Cell 20 of the notebook prints a median of 3.0 for the sugar-containing
    score with its sign reversed, not for the sugar-free score, so both medians are reported.
- id: fig2-auditory-isc-highest
  statement: During the call the intersubject correlation (ISC) is highest in the auditory and
    temporal cortex (superior and middle temporal gyrus, temporal pole and Heschl's gyrus).
  source: Figure 2; SI Appendix, Table S3; Results, Listening to a Healthy Eating Call Evokes
    Widespread Neural Synchrony, paragraph 1
  quote: the highest ISC was observed in the auditory cortex and especially in the superior and middle
    temporal gyrus, in the temporal pole, and in Heschl’s gyrus
  expected:
  - quantity: ISC, right superior temporal gyrus
    value: 0.111
    tolerance: 0.0111
  - quantity: ISC, left superior temporal gyrus
    value: 0.087
    tolerance: 0.0087
  - quantity: ISC, left middle temporal gyrus
    value: 0.082
    tolerance: 0.0082
  - quantity: ISC, right middle temporal gyrus
    value: 0.036
    tolerance: 0.0036
  - quantity: ISC, left temporal pole
    value: 0.040
    tolerance: 0.004
  - quantity: ISC, right temporal pole
    value: 0.038
    tolerance: 0.0038
  - quantity: ISC, right Heschl's gyrus
    value: 0.042
    tolerance: 0.0042
  - quantity: ISC, left Heschl's gyrus
    value: 0.025
    tolerance: 0.0025
  criterion: Preprocessing P, window and ROIs T, whole-sample ISC D. Code names Temporal_Sup,
    Temporal_Mid, Temporal_Pole_Sup and Heschl, left and right (notebook, cell 14). In Table S3
    seven of these eight ROIs hold the seven highest values (left Heschl's gyrus, .025, is below the
    left angular gyrus, .032, and two others). Reproduced when all eight have BH-corrected P < 0.05,
    the highest ISC of the 166 ROIs is in the superior temporal gyrus, and at least seven of the
    eight values are within tolerance. Partially reproduced when the first two hold and fewer values
    are within tolerance. Not reproduced otherwise.
- id: fig2-higher-order-isc
  statement: The call also evokes significant ISC in higher-order regions, the precuneus, vmPFC and
    ACC.
  source: Figure 2; SI Appendix, Table S3; Results, Listening to a Healthy Eating Call Evokes
    Widespread Neural Synchrony, paragraph 1
  quote: Moreover, a significant ISC was found in the precuneus, vmPFC, and ACC
  expected:
  - quantity: ISC, right precuneus
    value: 0.026
    tolerance: 0.0026
  - quantity: ISC, left precuneus
    value: 0.021
    tolerance: 0.0021
  - quantity: ISC, right vmPFC
    value: 0.017
    tolerance: 0.0017
  - quantity: ISC, left vmPFC
    value: 0.024
    tolerance: 0.0024
  - quantity: ISC, right ACC
    value: 0.013
    tolerance: 0.0013
  - quantity: ISC, left ACC
    value: 0.023
    tolerance: 0.0023
  criterion: As in fig2-auditory-isc-highest. By their values in cell 14 of the notebook the ROIs of
    Table S3 are Precuneus_R, Precuneus_L, Frontal_Med_Orb_R, Frontal_Med_Orb_L, ACC_sup_R (right
    ACC) and ACC_pre_L (left ACC). Reproduced when all six have BH-corrected P < 0.05 (Table S3
    gives .009, .013, .019, .003, .027 and .006) and the values are within tolerance. Partially
    reproduced when precuneus, vmPFC and ACC each have at least one significant ROI but the rest
    does not hold.
- id: tables3-significant-rois
  statement: Twenty ROIs have significant ISC during the call, among them the angular gyrus and the
    superior frontal, inferior frontal and right inferior parietal gyri besides the temporal regions,
    precuneus, vmPFC and ACC.
  source: SI Appendix, Table S3
  quote: SI Appendix , Table S3 summarizes all the brain areas with statistically significant ISC
  criterion: As in fig2-auditory-isc-highest, BH over 166 ROIs (note to Table S3). The ROIs are the
    fourteen of the two claims above with Parietal_Inf_R, Frontal_Sup_Medial_R and _L,
    Frontal_Inf_Orb_2_R, Angular_R and Angular_L. The notebook prints two more as significant
    (Frontal_Inf_Orb_2_L, P 0.033, and ACC_sup_L, P 0.043) that the table leaves out, so these two
    count neither way. Reproduced when all twenty have positive ISC with corrected P < 0.05.
    Partially reproduced when more than half do. The other ROIs found significant are listed.
- id: fig3-unpersuaded-more-synchronized
  statement: Five regions are more synchronized among unpersuaded than among persuaded participants,
    the left precuneus, right supramarginal gyrus, left vmPFC, right pregenual ACC and right
    rolandic operculum.
  source: Figure 3; Results, Persuasion Modulates Neural Responses to the Healthy Eating Call,
    paragraph 1
  quote: Several brain regions emerged as being significantly more synchronized in the unpersuaded group
    relative to the persuaded group, including the left precuneus (ISC difference = 0.033,
    BH-corrected P = 0.003), the right supramarginal gyrus (ISC difference = 0.032, P = 0.003), the
    left vmPFC (ISC difference = 0.026, P = 0.003), the right pregenual ACC (ISC difference = 0.026,
    P = 0.003) and the right rolandic operculum (ISC difference = 0.026, P = 0.003)
  statistics:
  - about: left precuneus, unpersuaded minus persuaded
    test: two-tailed subject-wise permutation test
    statistic: ISC difference = 0.033
    p: 0.003
    corrected: Benjamini-Hochberg
    n: 26 unpersuaded and 24 persuaded participants
  - about: right supramarginal gyrus, unpersuaded minus persuaded
    test: two-tailed subject-wise permutation test
    statistic: ISC difference = 0.032
    p: 0.003
    corrected: Benjamini-Hochberg
  - about: left vmPFC, unpersuaded minus persuaded
    test: two-tailed subject-wise permutation test
    statistic: ISC difference = 0.026
    p: 0.003
    corrected: Benjamini-Hochberg
  - about: right pregenual ACC, unpersuaded minus persuaded
    test: two-tailed subject-wise permutation test
    statistic: ISC difference = 0.026
    p: 0.003
    corrected: Benjamini-Hochberg
  - about: right rolandic operculum, unpersuaded minus persuaded
    test: two-tailed subject-wise permutation test
    statistic: ISC difference = 0.026
    p: 0.003
    corrected: Benjamini-Hochberg
  depends_on:
  - median-split-groups
  expected:
  - quantity: ISC difference, left precuneus
    value: 0.033
    tolerance: 0.0033
  - quantity: ISC difference, right supramarginal gyrus
    value: 0.032
    tolerance: 0.0032
  - quantity: ISC difference, left vmPFC
    value: 0.026
    tolerance: 0.0026
  - quantity: ISC difference, right pregenual ACC
    value: 0.026
    tolerance: 0.0026
  - quantity: ISC difference, right rolandic operculum
    value: 0.026
    tolerance: 0.0026
  criterion: Preprocessing P, window and ROIs T, groups C, group ISC D. Reproduced when all five ROIs
    have higher ISC in the unpersuaded group with BH-corrected P < 0.05 and all five differences are
    within tolerance. Partially reproduced when at least one of the five is significant in that
    direction. Not reproduced when none is. The word "including" leaves open whether the five are all
    the significant ROIs; cell 24 of the notebook prints only these five, and any others found are
    listed. The pairing of dWTP and scans by position in the code (I5, C) is run as a variant.
- id: fig3-none-higher-in-persuaded
  statement: No region is significantly more synchronized in the persuaded than in the unpersuaded
    group.
  source: Results, Persuasion Modulates Neural Responses to the Healthy Eating Call, paragraph 1;
    Figure 3
  quote: There were no brain regions where the persuaded group exhibited significantly higher ISC than
    the unpersuaded group
  depends_on:
  - median-split-groups
  criterion: A claim of absence, judged on the test of fig3-unpersuaded-more-synchronized over the 166
    ROIs. Reproduced when no ROI has higher ISC in the persuaded group with BH-corrected P < 0.05,
    not reproduced when any does. The largest difference in that direction and its P are reported.
- id: figs1-isc-negative-correlation
  statement: Across participants, the median ISC with all others correlates negatively with the
    corrected sugar-free dWTP in the precuneus (r = -0.394), vmPFC (r = -0.391) and supramarginal
    gyrus (r = -0.372).
  source: SI Appendix, Figure S1A to S1C; Results, Persuasion Modulates Neural Responses to the
    Healthy Eating Call, paragraph 2
  quote: For all ROIs, there was a negative correlation between ISC and persuasion, but this was
    statistically significant only for the precuneus ( r = −0.394, P = 0.005), the vmPFC ( r =
    −0.391, P = 0.005), and the supramarginal gyrus ( r = −0.372, P = 0.008
  statistics:
  - about: precuneus
    test: Pearson's correlation
    statistic: r = -0.394
    p: 0.005
    n: 50 participants
  - about: vmPFC
    test: Pearson's correlation
    statistic: r = -0.391
    p: 0.005
    n: 50 participants
  - about: supramarginal gyrus
    test: Pearson's correlation
    statistic: r = -0.372
    p: 0.008
    n: 50 participants
  expected:
  - quantity: Pearson r, precuneus
    value: -0.394
    tolerance: 0.0394
  - quantity: Pearson r, vmPFC
    value: -0.391
    tolerance: 0.0391
  - quantity: Pearson r, supramarginal gyrus
    value: -0.372
    tolerance: 0.0372
  criterion: Subject-level ISC E in Precuneus_L, Frontal_Med_Orb_L and SupraMarginal_R, with P and T,
    against the corrected sugar-free dWTP (B) by Pearson's correlation, two-sided, uncorrected
    (pearsonr in cells 47, 48 and 50). Reproduced when all three are negative with P < 0.05 and
    within tolerance. Partially reproduced when at least one is negative with P < 0.05. The pairing
    by position (I5, C) is run as a variant.
- id: figs1-acc-rol-not-significant
  statement: The same correlation is negative but not significant in the pregenual ACC (r = -0.213)
    and the rolandic operculum (r = -0.190).
  source: SI Appendix, Figure S1D and S1E; Results, Persuasion Modulates Neural Responses to the
    Healthy Eating Call, paragraph 2
  quote: For all ROIs, there was a negative correlation between ISC and persuasion, but this was
    statistically significant only for the precuneus
  statistics:
  - about: ACC (printed in Figure S1D)
    test: Pearson's correlation
    statistic: r = -0.213
    p: 0.137
    n: 50 participants
  - about: rolandic operculum (printed in Figure S1E)
    test: Pearson's correlation
    statistic: r = -0.190
    p: 0.185
    n: 50 participants
  criterion: A claim of absence, judged on the test of figs1-isc-negative-correlation in ACC_pre_R and
    Rolandic_Oper_R (cells 49 and 51). Reproduced when both have P of 0.05 or more, not reproduced
    when either is below. The coefficients and their signs are reported either way.
- id: fig4-anna-karenina
  statement: Neural similarity follows an Anna Karenina model in which unpersuaded participants are
    alike and persuaded ones differ, in the vmPFC (r = 0.096), precuneus (r = 0.087) and
    supramarginal gyrus (r = 0.080).
  source: Figure 4; Results, Persuasion Modulates Neural Responses to the Healthy Eating Call,
    paragraph 3
  quote: Results showed a statistically significant Anna Karenina effect in the vmPFC ( r = 0.096, P =
    0.011), the precuneus ( r = 0.087, P = 0.019), and the supramarginal gyrus ( r = 0.080, P =
    0.022
  statistics:
  - about: vmPFC
    test: ISRSA, Spearman correlation with permutation test
    statistic: r = 0.096
    p: 0.011
    n: 50 participants
  - about: precuneus
    test: ISRSA, Spearman correlation with permutation test
    statistic: r = 0.087
    p: 0.019
    n: 50 participants
  - about: supramarginal gyrus
    test: ISRSA, Spearman correlation with permutation test
    statistic: r = 0.080
    p: 0.022
    n: 50 participants
  expected:
  - quantity: ISRSA Spearman r, vmPFC
    value: 0.096
    tolerance: 0.0096
  - quantity: ISRSA Spearman r, precuneus
    value: 0.087
    tolerance: 0.0087
  - quantity: ISRSA Spearman r, supramarginal gyrus
    value: 0.080
    tolerance: 0.008
  criterion: ISRSA G with the pairwise ISC of Frontal_Med_Orb_L, Precuneus_L and SupraMarginal_R (P, T,
    D), under G1 and G2, each with the corrected (a) and the uncorrected (b) dWTP. Reproduced when,
    under G1 with (a) or (b), all three correlations are positive with P < 0.05 and within
    tolerance. Partially reproduced when, under G1, at least one is positive with P < 0.05. A match
    under G2 alone is also at most partially reproduced, since a positive correlation with the
    printed formula means that persuaded pairs are the more alike, the opposite of the statement.
    The ACC and rolandic operculum, for which the paper names no effect, are reported.
- id: spatial-isc-no-group-difference
  statement: The spatial ISC, averaged over the call after functional alignment, does not differ
    between the groups in any of the five ROIs.
  source: Results, Persuasion Modulates Neural Responses to the Healthy Eating Call, paragraph 4
  quote: However, there were no significant differences between the groups in any ROI (all r < 0.004, all
    P > 0.170)
  statistics:
  - about: persuaded against unpersuaded, each of five ROIs
    test: two-tailed subject-wise permutation test
    statistic: all r < 0.004
    p: 0.17
    p_relation: ">"
    corrected: Benjamini-Hochberg
  depends_on:
  - median-split-groups
  criterion: A claim of absence. Spatial ISC K in the five ROIs of T, with P and groups C. Reproduced
    when no ROI has a corrected P below 0.05, not reproduced when any does. K1 follows the paper's
    words for the temporal ISC and decides; K2 is shown. The differences are reported against the
    paper's bound of 0.004.
- id: figs2-dynamic-spatial-isc-isolated
  statement: At single time points the spatial ISC differs between the groups only at a few isolated
    moments, and in both directions.
  source: SI Appendix, Figure S2; Results, Persuasion Modulates Neural Responses to the Healthy Eating
    Call, paragraph 4
  quote: This analysis revealed some statistically significant results, however, these were temporally
    isolated and bidirectional
  depends_on:
  - median-split-groups
  criterion: Spatial ISC K tested at each TR of the call in each of the five ROIs (Methods, Spatial
    ISC). The family corrected by BH is open. Readings are (a) the TRs of one ROI; (b) all TRs and
    ROIs; (c) the five ROIs at each TR. Figure S2 shows eleven stars in all, seven above zero
    (unpersuaded higher) and four below, and no two adjacent in one ROI. Reproduced when, under one
    reading, some TRs are significant, both directions occur over the five ROIs, and no ROI has
    significant TRs next to each other. Partially reproduced when TRs are significant but only one of
    the other two conditions holds.
- id: figs5-alignment-improves-spatial-isc
  statement: Functional alignment with a shared response model improves the spatial ISC across all
    participants, most in the temporal lobes.
  source: SI Appendix, Figure S5 and its legend; Methods, Spatial ISC
  quote: demonstrates how functional alignment improved the spatial ISC in our data
  criterion: Spatial ISC over all 50 participants, averaged over the TRs of the call, without
    alignment and with the alignment of K, for the 166 ROIs (Figure S5 maps the whole brain). The
    paper names no test. Reproduced when the mean over ROIs is higher with alignment and the mean
    increase of the temporal ROIs (Heschl, Temporal_Sup, Temporal_Pole_Sup, Temporal_Mid,
    Temporal_Pole_Mid, Temporal_Inf, left and right) exceeds that of the other ROIs. Partially
    reproduced when only the first holds. AAL3 regions with fewer than 100 voxels cannot hold 100
    features and are left out and counted. Grouping the ROIs by these names is a reading of "temporal
    lobes", not the paper's list.
- id: fig5-unpersuaded-stronger-isfc
  statement: Intersubject functional connectivity is stronger in the unpersuaded than in the persuaded
    group between ACC and precuneus, ACC and supramarginal gyrus, precuneus and supramarginal gyrus,
    and supramarginal gyrus and rolandic operculum.
  source: Figure 5; Results, Persuasion Modulates Functional Connectivity between Higher-Order Brain
    Regions, paragraph 1
  quote: This phenomenon was statistically significant in the functional connectivity between the
    following pairs of brain regions ... ACC and precuneus (t(98) = 4.412, P = 0.001), ACC and
    supramarginal gyrus (t(98) = 3.772, P = 0.009), precuneus and supramarginal gyrus (t(98) = 5.125,
    P = 0.001), supramarginal gyrus and rolandic operculum (t(98) = 1.725, P = 0.021)
  statistics:
  - about: ACC and precuneus, unpersuaded against persuaded
    test: independent-samples t test
    statistic: t(98) = 4.412
    p: 0.001
    corrected: Benjamini-Hochberg
  - about: ACC and supramarginal gyrus, unpersuaded against persuaded
    test: independent-samples t test
    statistic: t(98) = 3.772
    p: 0.009
    corrected: Benjamini-Hochberg
  - about: precuneus and supramarginal gyrus, unpersuaded against persuaded
    test: independent-samples t test
    statistic: t(98) = 5.125
    p: 0.001
    corrected: Benjamini-Hochberg
  - about: supramarginal gyrus and rolandic operculum, unpersuaded against persuaded
    test: independent-samples t test
    statistic: t(98) = 1.725
    p: 0.021
    corrected: Benjamini-Hochberg
  depends_on:
  - median-split-groups
  criterion: ISFC F with P, T and C, under readings F1, F2 and F3. Reproduced when, under one reading,
    all four pairs have stronger ISFC in the unpersuaded group with BH-corrected P < 0.05. Partially
    reproduced when one to three do. The printed t-values are not set as expected values, since in
    the paper's own notebook they belong to other cells than the pairs named (I1). The full matrix
    of t-values is shown beside both the text's values and those of cell 36. The pairing by position
    (I5, C) is run as a variant.
- id: isfc-vmpfc-no-group-difference
  statement: The functional connectivity between the vmPFC and the other four regions does not differ
    significantly between persuaded and unpersuaded participants.
  source: Discussion, paragraph 9; Figure 5
  quote: In our data, the connectivity between vmPFC and other regions was not significantly different
    between the persuaded and the unpersuaded participants
  depends_on:
  - median-split-groups
  criterion: A claim of absence, judged on the paper's test, independent-samples t tests per pair with
    BH correction (Methods, ISFC, paragraph 2), for vmPFC with precuneus, supramarginal gyrus, ACC
    and rolandic operculum. Reproduced when none of the four pairs has corrected P < 0.05, not
    reproduced when any does. F1, the form in the code, decides; F2, F3 and Holm (the correction in
    the code, I2) are shown. The choice matters, as BH on the notebook's own t-values makes vmPFC
    with ACC significant (I2).
- id: figs3-no-group-effect-food-images
  statement: The change in the response to food images after the call does not differ between persuaded
    and unpersuaded participants in any condition or ROI (vmPFC, NAcc, SOG).
  source: SI Appendix, Figure S3; Results, Neural Responses to Food Images Were Not Affected by
    Persuasion, paragraph 2
  quote: The three-way interaction between Group, Condition, and ROI was not statistically significant
    (F(4,192) = 0.428, P = 0.788) ... Overall, there were no significant differences between the
    persuaded and the unpersuaded participants in any condition or ROI
  statistics:
  - about: interaction of Group, Condition and ROI
    test: three-way mixed ANOVA
    statistic: F(4,192) = 0.428
    p: 0.788
    n: 50 participants
  depends_on:
  - median-split-groups
  criterion: A claim of absence. GLM H, then a three-way mixed ANOVA on the ROI betas with Group between
    and Condition and ROI within participants (Methods, Event-Related Analysis, paragraph 2;
    anova_test in roi_visualization.R). Reproduced when the main effect of Group and each of its
    interactions (Condition, ROI, both) have P of 0.05 or more, as the legend of Figure S3 says that
    the only significant result was Condition by ROI. Not reproduced when any is below.
- id: glm-condition-roi-interaction
  statement: The change in response to product images depends on Condition and ROI, with larger betas in
    the vmPFC and NAcc than in the SOG for sugar-containing and sugar-free products only.
  source: Results, Neural Responses to Food Images Were Not Affected by Persuasion, paragraph 2
  quote: There was a significant two-way interaction between Condition and ROI (F(4,192) = 7.245, P <
    0.0001), with the beta coefficients being greater for the vmPFC and NAcc, compared to the SOG, but
    only for the sugar-containing and sugar-free condition (all corrected P s < 0.031)
  statistics:
  - about: interaction of Condition and ROI
    test: three-way mixed ANOVA
    statistic: F(4,192) = 7.245
    p: 0.0001
    p_relation: "<"
    n: 50 participants
  - about: vmPFC and NAcc against SOG, sugar-containing and sugar-free
    test: post hoc comparisons
    p: 0.031
    p_relation: "<"
    corrected: "yes, method not named in the text (Benjamini-Hochberg in the code)"
  depends_on:
  - median-split-groups
  expected:
  - quantity: F statistic, Condition by ROI
    value: 7.245
    tolerance: 0.7245
  criterion: The ANOVA of figs3-no-group-effect-food-images. Post hoc paired t tests between ROIs
    within each condition, two-sided, BH over the three ROI pairs. Whether the groups are pooled is
    open. Readings are (a) within each group (roi_visualization.R); (b) over all 50 participants.
    Reproduced when the interaction has P < 0.05 with F within tolerance and, under one reading,
    vmPFC and NAcc exceed SOG with corrected P < 0.05 in both sugar conditions and not both do so for
    nonedible products. Partially reproduced when the interaction has P < 0.05 but the rest does not
    all hold.
- id: glm-sog-habituation
  statement: Activity in the superior occipital gyrus (SOG) in response to product images is lower after
    the call than before it.
  source: Results, Neural Responses to Food Images Were Not Affected by Persuasion, paragraph 3
  quote: This confirmed that activity in SOG decreased after listening to the healthy eating call (t(149)
    = −8.9, P < 0.0001)
  statistics:
  - test: one-sample t test
    statistic: t(149) = -8.9
    p: 0.0001
    p_relation: "<"
    n: 50 participants by three conditions, pooled
  expected:
    quantity: t statistic of the SOG betas against zero
    value: -8.9
    tolerance: 0.89
  criterion: Betas of Occipital_Sup_L from GLM H, block 2 minus block 1, pooled over participants and
    conditions (150 values), one-sample two-sided t test against 0 (roi_visualization.R, "control").
    Reproduced when t is negative with P < 0.05 and within tolerance; partially reproduced when it is
    negative with P < 0.05 only. The test treats the three values of a participant as independent, so
    the same test on participant means is shown as a variant.
- id: glm-wtp-correlates-vmpfc
  statement: WTP amounts correlate positively, though weakly, with activity in the vmPFC in response to
    product images (r = 0.042).
  source: Results, Neural Responses to Food Images Were Not Affected by Persuasion, paragraph 3
  quote: participants’ WTP amounts correlated significantly with activity in the vmPFC ( r = 0.042, P <
    0.0001)
  statistics:
  - test: correlation of WTP with vmPFC activity
    statistic: r = 0.042
    p: 0.0001
    p_relation: "<"
  expected:
    quantity: correlation of WTP with vmPFC activity
    value: 0.042
    tolerance: 0.0042
  criterion: Activity by trial J in Frontal_Med_Orb_L against the bid of the same trial, over all
    participants, conditions and blocks, without removing participant means (the paper mentions no
    such step). Readings J1 and J2, each with Pearson and Spearman. Reproduced when, under one of
    them, r is positive with P < 0.05 and within tolerance. Partially reproduced when r is positive
    with P < 0.05 but outside tolerance under every reading. The correlation within participants is
    shown as a variant.
- id: glm-wtp-nacc-none
  statement: WTP amounts do not correlate with activity in the NAcc (r = 0.005).
  source: Results, Neural Responses to Food Images Were Not Affected by Persuasion, paragraph 3
  quote: but not with activity in the NAcc ( r = 0.005, P = 0.594)
  statistics:
  - test: correlation of WTP with NAcc activity
    statistic: r = 0.005
    p: 0.594
  criterion: A claim of absence, judged on the test of glm-wtp-correlates-vmpfc with N_Acc_L.
    Reproduced when P is 0.05 or more, not reproduced when it is below. As the paper does not fix how
    activity per trial was estimated, all readings of J are run; J1 with Pearson decides as an
    assumption when they differ.
- id: glm-dwtp-no-correlation
  statement: The change in WTP after the call does not correlate with activity in the vmPFC (r = 0.023)
    or NAcc (r = 0.008).
  source: Results, Neural Responses to Food Images Were Not Affected by Persuasion, paragraph 3
  quote: we did not find a statistically significant correlation between ΔWTP and activity in the vmPFC (
    r = 0.023, P = 0.109) or NAcc ( r = 0.008, P = 0.565)
  statistics:
  - about: vmPFC
    test: correlation of dWTP with activity
    statistic: r = 0.023
    p: 0.109
  - about: NAcc
    test: correlation of dWTP with activity
    statistic: r = 0.008
    p: 0.565
  criterion: A claim of absence. dWTP per participant and product against activity J in
    Frontal_Med_Orb_L and N_Acc_L. Reproduced when both P-values are 0.05 or more, not reproduced when
    either is below. Readings Ja and Jb, with J1 and J2, Pearson and Spearman, are all run; Ja with J1
    and Pearson decides as an assumption when they differ, as the GLM of the same section contrasts
    block 2 with block 1.
- id: table2-groups-matched
  statement: Persuaded and unpersuaded participants do not differ in age, sex, education, BMI,
    conformity, susceptibility to influence, the five personality traits, head motion or tSNR.
  source: Table 2; Results, Effects Are Specific to Persuasion, paragraph 1
  quote: However, none of these variables differed significantly between the two groups
  statistics:
  - about: age
    test: Wilcoxon test
    p: 0.596
  - about: sex
    test: chi-squared test
    statistic: "0"
    p: 1
  - about: education
    test: chi-squared test
    statistic: "3.696"
    p: 0.296
  - about: BMI
    test: independent-samples t test
    statistic: t = 0.347
    p: 0.730
  - about: social conformity
    test: independent-samples t test
    statistic: t = 0.460
    p: 0.647
  - about: susceptibility to social influence
    test: independent-samples t test
    statistic: t = 0.787
    p: 0.435
  - about: extraversion
    test: independent-samples t test
    statistic: t = 0.410
    p: 0.684
  - about: agreeableness
    test: independent-samples t test
    statistic: t = 0.739
    p: 0.463
  - about: openness
    test: independent-samples t test
    statistic: t = 0.830
    p: 0.411
  - about: conscientiousness
    test: independent-samples t test
    statistic: t = 0.658
    p: 0.514
  - about: neuroticism
    test: independent-samples t test
    statistic: t = 0.203
    p: 0.840
  - about: head motion (mean FD)
    test: Wilcoxon test
    statistic: "349"
    p: 0.482
  - about: average tSNR
    test: independent-samples t test
    statistic: t = 0.236
    p: 0.814
  depends_on:
  - median-split-groups
  criterion: A claim of absence. Groups C; the tests of Table 2, uncorrected and two-sided, as in
    control_analysis.R (Welch's t test for BMI, traits and tSNR; Wilcoxon rank-sum test for age and
    mean FD; chi-squared test for sex and education, with R's continuity correction for sex). Mean FD
    leaves out the first volume. tSNR as in tsnr-level. Reproduced when none of the variables tested
    has P < 0.05, not reproduced when any does. Variables that are not available are named, and the
    claim is then partially reproduced at most.
- id: bmi-isc-no-correlation
  statement: BMI does not correlate with the ISC in any of the ROIs.
  source: Results, Effects Are Specific to Persuasion, paragraph 1
  quote: there was no significant correlation between the BMI and the ISC in any of the ROIs (all P s >
    0.659)
  statistics:
  - test: correlation of BMI with ISC
    p: 0.659
    p_relation: ">"
  criterion: A claim of absence; not in the code. Subject-level ISC E against BMI over the 50
    participants. The ROIs are read as the five of T, those of the correlation with dWTP; all 166 are
    a variant. The coefficient is open, Pearson (as for dWTP) or Spearman (as for BMI in Table S2), as
    is a correction of the P-values. Reproduced when no uncorrected Pearson P is below 0.05 in the
    five ROIs, not reproduced when any is; Spearman is shown.
- id: figs4a-head-motion-low
  statement: Every participant has a mean framewise displacement (FD) below 0.5 mm, and the average over
    participants is 0.12 mm.
  source: SI Appendix, Figure S4A; Methods, Technical Validation of the fMRI Data, paragraph 1
  quote: All participants in our dataset had a mean FD less than 0.5 mm, and the average FD across all
    participants was 0.12
  expected:
    quantity: mean over participants of the mean FD
    value: 0.12
    tolerance: 0.012
    unit: mm
  criterion: FD as fMRIPrep computes it, the sum of the absolute changes of the six realignment
    parameters between volumes (Methods; fMRIPrep converts rotations to mm on a 50 mm sphere), over
    the whole scan, without the first volume (check_movements.R). Reproduced when all participants are
    below 0.5 mm and the average is within tolerance; partially reproduced when only one of the two
    holds.
- id: tsnr-level
  statement: The mean whole-brain temporal signal-to-noise ratio (tSNR) over participants is 95.39.
  source: Methods, Technical Validation of the fMRI Data, paragraph 2; SI Appendix, Figure S4B
  quote: The mean whole-brain tSNR across subjects was 95.39
  expected:
    quantity: mean over participants of the whole-brain tSNR
    value: 95.39
    tolerance: 9.539
  criterion: Per voxel, the mean over time divided by the SD, in MNI 2 mm space, on the "preprocessed
    data before standardizing" (Methods), then the mean over brain voxels per participant
    (control_analysis.R averages a voxel table per participant) and over participants. The image is
    open. Readings are (a) the smoothed AROMA output of fMRIPrep; (b) that image after the
    regression of P with the voxel mean kept; (c) the fMRIPrep preprocessed image without AROMA or
    smoothing. The brain mask is not named; fMRIPrep's own is used as the standard choice. Reproduced
    when the value is within tolerance under one reading.
- id: figs4c-tsnr-dorsal-ventral
  statement: tSNR is higher in dorsal than in ventral brain areas.
  source: SI Appendix, Figure S4C; Methods, Technical Validation of the fMRI Data, paragraph 2
  quote: As expected, tSNR was higher in dorsal areas and lower in ventral areas
  criterion: The tSNR map of tsnr-level averaged over participants. The paper shows a map and names no
    test. Reproduced when the mean tSNR of brain voxels above the median MNI z coordinate of the brain
    mask exceeds that of the voxels below it, under every reading of tsnr-level. The cut at the median
    is a choice made here to put the map into numbers; the profile of tSNR over z is shown.
EOF
python tools/claims_check.py claims/ntoumanis-2024.yaml paper/*.txt; python tools/claims_check.py claims/ntoumanis-2024.yaml paper/*.txt $TMPDIR/supp.txt
grep -nE "—|–|\brather\b" claims/ntoumanis-2024.yaml; awk 'length>104' claims/ntoumanis-2024.yaml; git status --short
python -c "
import yaml;d=yaml.safe_load(open('claims/ntoumanis-2024.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])"
cat docs/agents/claims.md | tail -5; sed -n 217,236p paper/*.txt | cut -c1-60
```

Result: not kept, because it reads the paper's text.

**Agent**

Two corrections are needed: my star count for Figure S2 (8 up, 3 down), and the Table S2 and S3 P-values, which belong in `statistics`.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/ntoumanis-2024.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("seven above zero\n    (unpersuaded higher) and four below","eight above zero\n    (unpersuaded higher) and three below")
def st(rows):
    o="  statistics:\n"
    for a,v,q in rows:
        o+=f"  - about: {a}\n    test: one-tailed bootstrap of participants, ISC above 0\n    statistic: ISC = {v}\n    p: {q}\n    corrected: Benjamini-Hochberg\n    n: 50 participants\n"
    return o
A=[("right superior temporal gyrus",".111",.002),("left superior temporal gyrus",".087",.002),("right middle temporal gyrus",".036",.002),("left middle temporal gyrus",".082",.002),("right temporal pole",".038",.002),("left temporal pole",".040",.002),("right Heschl's gyrus",".042",.003),("left Heschl's gyrus",".025",.002)]
B=[("right precuneus",".026",.009),("left precuneus",".021",.013),("right vmPFC",".017",.019),("left vmPFC",".024",.003),("right ACC",".013",.027),("left ACC",".023",.006)]
a="    temporal gyrus, in the temporal pole, and in Heschl’s gyrus\n"; r(a,a+st(A))
a="  quote: Moreover, a significant ISC was found in the precuneus, vmPFC, and ACC\n"; r(a,a+st(B))
a="    moderated by participant’s demographic characteristics or personality traits\n"
r(a,a+"""  statistics:
  - about: conscientiousness with the corrected dWTP for sugar-containing food, the smallest of the 18
      P-values in Table S2
    test: Spearman's correlation
    statistic: r = .390
    p: 0.094
    corrected: Benjamini-Hochberg
    n: 50 participants
""")
r("are not in the\n# main text file, so the quote checker finds them only when it is also given the text of the SI.","are not in the\n# main text file, so the quote checker finds them only when it is also given the text of the SI.\n# P = 0.137 and 0.185 are printed inside the image of Figure S1 and were read there.")
r("Statistics taken from the SI (Table S1, Figure S1)","Statistics taken from the SI (Tables S1 to S3, Figure S1)")
open(p,'w').write(s)
E
python tools/claims_check.py claims/ntoumanis-2024.yaml paper/*.txt; python tools/claims_check.py claims/ntoumanis-2024.yaml paper/*.txt $TMPDIR/supp.txt
python -c "
import yaml;d=yaml.safe_load(open('claims/ntoumanis-2024.yaml'))['claims']
ids={c['id'] for c in d};assert all(x in ids for c in d for x in c.get('depends_on',[]))
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/ntoumanis-2024.yaml` with 33 claims. It is valid against the schema, and the checker finds every quote word for word.

## Text and code read
- **Main text:** the PubMed Central full text (PMC11513929), including the Methods.
- **Supplement:** the SI Appendix PDF (Figures S1 to S5, Tables S1 to S7). I extracted its text and opened the images of S1 to S3.
- **Code:** the linked repository `intoumanis/fMRI_persuasion` at commit `c7b0b80`, including the result tables printed in its notebook. I did not open its data files or anything from the dataset.

## Counts

| | Claims |
|---|---|
| Total | 33 |
| With a quote | 33 |
| With statistics | 23 |
| With a criterion | 33 |
| With expected values | 16 |

**Checker result:** given only the main text, the checker lists 18 statistical values as not found, because they are printed in the supplement. With the supplement's text added, two remain (P = 0.137 and 0.185). They are printed inside the image of Figure S1, where I read them.

## Problems in the paper and its code
- **Functional connectivity (ISFC):** the four t-values in the text are in the authors' notebook, but three of them belong to other cells than the pairs named. Only 3.772 is a pair the text lists, and the text gives it to a different one.
    - The same four pairs are significant in the notebook, so I judge the claim on significance and direction, not on the t-values.
    - The text's t(98) should be 48 by the code.
    - The code corrects with Holm, not Benjamini-Hochberg (BH). With BH, its own t-values also make vmPFC with ACC significant, against a claim of the paper.
- **Participant order:** the code sorts scans as text (sub-1, sub-10, ...) and pairs them by position with the change in willingness to pay (dWTP). If those rows are in numerical order, most participants got someone else's value. I could not check this without the data, so the claims on the group ISC contrast, its correlations with dWTP and the ISFC pairs run it as a variant.
- **Event labels:** the scripts give block 2 trials the product categories of block 1.
- **Similarity model (ISRSA):** the printed formula and the legend of Figure 4 point in opposite directions.

## Details left open, with the readings named
- **Narrative window:** 207, 208 or 204 volumes.
- **ISFC test:** each direction alone, both pooled, or averaged per participant.
- **ISRSA:** the legend's direction or the formula's, each with corrected or uncorrected dWTP.
- **Regression to the mean:** block 1 average taken overall or within condition.
- **Spatial ISC:**
    - pairwise or leave-one-out;
    - probabilistic or deterministic shared response model;
    - three correction families for the time-point test.
- **Activity per trial:**
    - one model with all trials, or one model per trial;
    - Pearson or Spearman;
    - for dWTP, block 2 minus block 1, or block 2 alone.
- **Region comparisons after the GLM:** within each group or pooled.
- **BMI with ISC:** five or 166 regions, Pearson or Spearman.
- **tSNR:** three candidate images.

## Missing
- There is no main-text PDF, so Figures 1 to 6 were read from their legends.
- There is no code for the ISRSA, spatial ISC, regression to the mean model, WTP and activity correlations, BMI correlation or tSNR.
- The paper does not give the number of permutations for the group ISC contrast (10,000 comes from the code) or the n of the WTP and activity correlations.
- The AAL3v1 atlas has to be pinned from outside. I kept those claims as `dataset`, because the atlas adds no measurements; the second reader may prefer `with_inputs`.

## End of run

31 turns, 6 minutes, $2.54 at API prices, result: success.
