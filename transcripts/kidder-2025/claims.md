# kidder-2025 · claims · run 52636423022

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; cat docs/protocol.md; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py; ls; grep -rl "ds005648\|kidder" --include=* . 2>/dev/null | grep -v '^./.git/' | head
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

[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; wc docs/protocol.md; grep -n '^#' docs/protocol.md; cat papers/datasets/kidder-2025.yaml papers/match/openneuro-ds005648.yaml; cat schemas/claims.schema.json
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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 22000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +46001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text includes the Methods and mentions no supplement. Next is the linked code.

**Agent calls Bash**

```bash
grep -n -i "supplement" paper/*.txt | cut -c1-300; tail -c 600 paper/*.txt; mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone --depth 1 https://github.com/alexiskidder/ObjectProcessing_RSVP repo 2>&1; cd repo && git log -1 --format='%H %ad' ; git ls-files | head -200; find . -name '*.m' -o -name '*.py' -o -name '*.R' -o -name '*.md' | grep -v .git/ | xargs wc
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat step01*.m step02*.m step03*.m step06*.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat step04*.m step07*.m step08*.m bayes*.m
```

```
%% changed the time points that are being analyzed for object project
% adjusted from original preprocessing script (run_preprocess) - Nov 8,
% 2023 AK

%% set up and set paths 

function shortened_preprocess(subjectnr)

    fprintf('preprocessing sub-%02i\n',subjectnr);tic; % prints in command window "preprocessing subject-##"

% cosmo and fieldtrip locations
    addpath('~/CoSMoMVPA/mvpa/')
    addpath('~/fieldtrip-20231015');
    ft_defaults;

% files and paths

    datapath = '[removed: a home directory path]/Documents/australia/objects_project/analysis_bids/data'; %where raw data is located
    mkdir(sprintf('%s/derivatives/cosmomvpa',datapath)); %makes derivatives folder (bids format)
    
[... 613 more lines not kept]
```

```
%% temporal generalization analysis - objects australia project
% Nov 1, 2023 AK 


%% set up

close all
clear all
addpath('~/CoSMoMVPA/mvpa/')

tic

%% change this for each participant

for pnum = 1:22

disp([' :) Running temp gen for participant ' num2str(pnum)]) 

%% directories and files 
%this should be the only area that needs to be adjusted when running on other computers 
[... 599 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat step09*.m step10*.m; head -330 step05*.m
```

```
%% bayes for difference in temp gen values between binarized and intact stimuli
% AK - 10/17/24

%% Setup
close all;
clearvars;

rootdir = "[removed: a home directory path]/Documents/australia/objects_project/";
tempdir = rootdir + "analysis_bids/data/derivatives/tempgen/";
codedir = rootdir + "code/";
addpath(genpath(rootdir + 'BFF_repo'))
addpath(genpath("private/var/folders/0r/3b_8szpj7dq8tjwhbsdmsf9c0000gn/T/Rtmpz35GJw/downloaded_packages/BayesFactor/"))


% load the stacked temporal generalization files 
tmpcat_bin_file = load(tempdir + "all_p=20_bin_cat");
cat_bin_file = tmpcat_bin_file.catbin_all;

tmpcat_orig_file = load(tempdir + "all_p=20_orig_cat");
cat_orig_file = tmpcat_orig_file.catorig_all;
[... 671 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; sed -n '330,709p' step05*.m | grep -n -i "bayes\|mval\|null\|mu=\|bf\|thresh\|caxis\|clim" | head -60; git fetch --unshallow 2>&1 | tail -1; git log --stat --format='%h %ad %s' | head -40; git branch -a; grep -rn -i "searchlight\|sensor\|cross-dec\|jaccard\|pixel\|regress\|zscore" *.m | grep -v "cosmo_searchlight(dsb" | head -20
```

```
247:    %c = colorbar(); caxis([min(ar_orig_low_high(:,1)), max(ar_orig_low_high(:,2))])
248:    c = colorbar(); caxis([.44, .63])
267:    %c = colorbar(); caxis([min(ar_orig_low_high(:,1)), max(ar_orig_low_high(:,2))])
268:    c = colorbar(); caxis([.44, .63])
289:    %c = colorbar(); caxis([min(anim_orig_low_high(:,1)), max(anim_orig_low_high(:,2))])
290:    c = colorbar(); caxis([.44, .63])
308:    c = colorbar(); caxis([.44, .63])
310:    %c = colorbar(); caxis([min(anim_orig_low_high(:,1)), max(anim_orig_low_high(:,2))])
332:    c = colorbar(); caxis([min(cat_orig_low_high(:,1)), max(cat_orig_low_high(:,2))])
351:    c = colorbar(); caxis([min(cat_orig_low_high(:,1)), max(cat_orig_low_high(:,2))])
604c30b Thu Nov 21 09:45:06 2024 +1100 Add files via upload

 bayesfactor_R_wrapper.m | 123 ++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 123 insertions(+)
4f89b9b Thu Nov 21 09:44:59 2024 +1100 Add files via upload

 step03_stack_decode.m               | 183 ++++++++++
 step04_temporalgeneralization.m     | 203 +++++++++++
 step05_stack_tempgen.m              | 709 ++++++++++++++++++++++++++++++++++++
 step06_modelvsdata_rdm.m            | 159 ++++++++
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat targets/openneuro.json | python3 -c "
import json,sys
d=json.load(sys.stdin)
def f(o):
    if isinstance(o,dict):
        if 'ds005648' in json.dumps(o) and not any(isinstance(v,(dict,list)) and 'ds005648' in json.dumps(v) for v in o.values()): print(json.dumps(o)[:1500])
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)"; grep -il "bayes factor" claims/*.yaml | head; grep -il "decoding" claims/*.yaml | xargs grep -il "eeg" | head
```

```
{"id": "ds005648", "name": "Mapping object space dimensions: new insights from temporal dynamics", "url": "https://openneuro.org/datasets/ds005648/versions/1.0.3", "doi": "10.18112/openneuro.ds005648.v1.0.3", "published_version": "1.0.3", "git_commit": "67f01a648e2fca320416514e1454134a4096e8e2", "versions": 4, "latest": true, "published": "2026-03-30", "license": "CC0", "bids_version": "1.10.0", "modalities": ["eeg"], "subjects": 21, "sessions": [], "tasks": ["task-targets"], "asset_count": 959, "size_gb": 38.113, "snapshot_size_gb": 16.6729, "data_standards": ["BIDS", "BDF", "MATLAB"], "validation": {"errors": 0, "warnings": 699, "codes": ["EVENTS_TSV_MISSING", "JSON_KEY_RECOMMENDED", "SIDECAR_KEY_RECOMMENDED", "TSV_ADDITIONAL_COLUMNS_UNDEFINED"]}, "events": 20, "derivatives": ["cosmomvpa", "decoding", "modelRDMS", "modelrdm", "rdm", "tempgen"], "layout": {"CHANGES": {"files": 1, "size": 148}, "README.txt": {"files": 1, "size": 802}, "dataset_description.json": {"files": 1, "size": 329}, "derivatives/*.mat": {"files": 1, "size": 2211782169}, "derivatives/cosmomvpa/*.mat": {"files": 34, "size": 16323428684}, "derivatives/cosmomvpa/*.tmpf2ssft2o": {"files": 1, "size": 268894208}, "derivatives/cosmomvpa/*.tmpfhxsizx6": {"files": 1, "size": 268763136}, "derivatives/cosmomvpa/*.tmpggv5evi9": {"files": 1, "size": 270204928}, "derivatives/cosmomvpa/*.tmpiufnataf": {"files": 1, "size": 271056896}, "derivatives/cosmomvpa/*.tmpjik0pxyl": {"files": 1, "size": 271319040}, "derivatives/c
claims/ammann-2025.yaml
claims/berg-2018.yaml
claims/bierlich-2024.yaml
claims/carrier-2026.yaml
claims/ciaramelli-2021.yaml
claims/daume-2024-phase.yaml
claims/fuentes-guerra-2026.yaml
claims/grootswagers-2024.yaml
claims/lanfranco-2025.yaml
claims/li-2021.yaml
claims/boran-2019.yaml
claims/boran-2022.yaml
claims/daume-2024-phase.yaml
claims/fuentes-guerra-2026.yaml
claims/grootswagers-2024.yaml
claims/hjortkjr-2018.yaml
claims/holtze-2022.yaml
claims/moerel-2022.yaml
claims/ramirez-haro-2026.
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 claims/grootswagers-2024.yaml; grep -n -i "tolerance\|chance\|BF" claims/grootswagers-2024.yaml claims/robinson-2025.yaml claims/moerel-2022.yaml | cut -c1-260 | head -90
```

```
# Claims for Grootswagers, Robinson, Shatek & Carlson (2024), PLoS Computational Biology, tested on
# OpenNeuro ds004357.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC10798643, JATS), main text, Methods,
# Table 1, all figure legends and the captions of S1 to S8 Figs. The two supplementary documents
# supplied (s009, s010) are the reviewers' comments and the authors' response, used only as background.
# The S1 to S8 image files were not supplied. Figures 2, 3, 4, 5, 6 and the supplementary searchlight
# (6.67 Hz) and 20 Hz interaction figures were viewed as the image files in the paper's repository.
#
# Code read: github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c. It holds
# the experiment script, the MATLAB scripts for preprocessing, decoding, statistics and figures, the
# raw text of the online triplet task (data_online_triplets/) and the paper's result files (results/).
# The result files were not opened. The default of the LDA classifier was read in CoSMoMVPA
# (mvpa/cosmo_classify_lda.m, master branch, 2026-12-29). The dataset's data were not looked at.
#
# Data the paper used. EEG: 16 participants (11 female, 5 male, 18 to 27 years), 128 channels, BrainVision
# ActiChamp, online reference FCz, 1000 Hz. 256 gratings, all combinations of 4 orientations (22.5, 67.5,
# 112.5, 157.5 degrees), 4 spatial frequencies (2.17, 1.58, 0.98, 0.39 cycles per degree), 4 colours (RGB
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; for f in cosmo_classify_lda cosmo_meeg_chan_neighborhood cosmo_nfold_partitioner; do curl -sfL -m 60 https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/$f.m -o $f.m || echo fail $f; done; grep -n -i "regulariz" cosmo_classify_lda.m; grep -n -i "count" cosmo_meeg_chan_neighborhood.m | head -20
grep -n -i "BF > \|convention\|strong evidence" claims/{lanfranco-2025,moerel-2022,robinson-2025}.yaml | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/kidder-2025.yaml <<'EOF'
# Claims for Kidder, Quek & Grootswagers (2025), Imaging Neuroscience, tested on OpenNeuro ds005648.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC12713111, open access JATS), main text, Methods
# and figure legends. The text cites no supplement and none was supplied. No PDF or figure image was
# supplied, so nothing here is read off a plot.
#
# Code read: github.com/alexiskidder/ObjectProcessing_RSVP at commit
# 604c30b8249a13bddffae14139707b0e05aa3057. It holds MATLAB scripts for preprocessing (step01), decoding
# (step02, step03), temporal generalization (step04, step05), Spearman correlation of neural and model
# RDMs (step06, step07) and the Bayes factors of the intact minus silhouette differences (step08 to
# step10), with the R wrapper. It does not hold the sensor searchlight, the cross-decoding, the pairwise
# decoding that makes the neural RDMs, the linear model of Figure 5 (step10 names it, new_linearmodel.m),
# the pixel model, the Bayes factors against chance, or the stimulus list that gives each image its
# category, aspect ratio and animacy (masterlist_YodB.csv). Toolbox defaults were read in CoSMoMVPA
# (master branch, 2026-12-29).
#
# The dataset's data were not opened. Its archive title was read in the registry's target list, whose
# record also shows folder names, among them derivatives folders; nothing here rests on them.
#
# Data the paper used. 22 volunteers, 2 excluded for incomplete recordings, 20 analysed (13 female, mean
# age 23.65 years). 64-channel Biosemi EEG at 2048 Hz. 52 grayscale images (Yargholi & Op de Beeck 2023),
# 13 in each of 4 categories (bodies, faces, manmade objects, natural objects); in each category 6 are
# stubby, 6 spiky and 1 has the median aspect ratio. Each has a silhouette version ("binarized" in the
# code), so 104 stimuli. 200 ms per image without a gap (5 Hz), 208 images per run (4 repeats of each of
# 52), 20 intact and 20 silhouette runs in yoked order, 80 presentations per stimulus, 8320 trials without
# the targets. Targets (triangle or square, 2 to 4 per run) are dropped from the analysis (step02).
# Bodies and faces are animate, manmade and natural objects inanimate.
#
# Method shared by the claims (each criterion names what it adds):
# - Preprocessing (Methods, EEG acquisition and preprocessing): epochs from -100 to 800 ms, downsampled to
#   200 Hz (181 points), baseline -100 to 0 ms subtracted, "No additional preprocessing". The code
#   (step01) also re-references to the mean of the 64 channels, on which the Methods are silent; the code
#   is followed. The code sets a 0.1 Hz high pass, a 100 Hz low pass and a line noise filter, but its
#   comments say of the high and low pass that the data of the paper were not filtered. The main result
#   uses no filter; the filtered version is a variant, and so is one without the re-reference.
# - Decoding (Methods, Classification analysis; step02): per participant, stimulus type and time point, a
#   regularized LDA on all 64 channels, single trials, leave-one-run-out (20 folds, the yoked run number),
#   accuracy over test trials, then the mean over participants. Median aspect ratio images are left out
#   for stubby against spiky. Chance is 0.5 for aspect ratio and animacy, 0.25 for category. The
#   regularization is not in the Methods; the code uses the CoSMoMVPA default, 0.01.
# - Bayes factors (Methods, Statistical analysis; step08 to step10; bayesfactor_R_wrapper.m): at each time
#   point ttestBF of the BayesFactor R package over the 20 participants, against chance or, for intact
#   minus silhouette, against 0; Cauchy prior of medium width (0.707), with effect sizes between -0.5 and
#   0.5 left out of the alternative (nullInterval=c(-0.5,0.5), second Bayes factor). The Methods print the
#   interval for the differences as "d = -0.5 and d = 5"; the code has 0.5, taken as what is meant. The
#   alternative is two-sided, so the sign of the group mean gives the direction.
#
# Details the paper leaves open, with the readings used below:
# - Evidence threshold. The Methods and the Figure 4 legend call BF > 1 evidence for the alternative; no
#   other threshold is given for "above-chance", an onset or an offset, and "strong evidence" is not
#   defined. Readings (T1) BF > 1, the paper's own; (T2) BF > 10, a common convention for strong evidence,
#   which the paper does not name. "Evidence" below means the mean on the stated side and BF over the
#   threshold. A claim of absence is judged on T1 alone.
# - Onset and offset. Neither text nor code defines them. Readings (R1) the first and the last time point
#   after 0 ms with evidence; (R2) the start and the end of the unbroken run of time points with evidence
#   that holds the peak of the group mean (for a claim on a stated period, the run overlapping it most).
#   One combination of T and R must fit all the numbers of a claim.
# - Peak. Taken as the time of the highest group mean. Where the paper describes two peaks, (P1) the
#   highest in the epoch after 0 ms, (P2) the highest between 50 and 150 ms, the period the Results give for
#   the early response (searchlight paragraph).
#
# Tolerances. Times: 10% of the time after stimulus onset (at least 5 ms, one sample at 200 Hz). Times the
# paper gives after stimulus offset are turned into times after onset by adding 200 ms. Accuracies: a
# quarter of the distance from chance, as 10% of the accuracy would nearly reach chance (0.56 less 10% is
# 0.504) and would not separate intact from silhouette stimuli.
#
# Where the paper is unclear or disagrees with itself: (1) the decoding offset of animacy is printed as
# "~525 ms after stimulus offset", those of aspect ratio and category as after stimulus onset; (2) the
# temporal generalization paragraph cites Fig. 4B for category in intact stimuli, which the legend puts in
# panel A, and its sentence on almost no off-diagonal classification names no dimension or stimulus type;
# (3) the pixel model is said to explain silhouette data best from about 150 ms, and also to have weaker
# Bayes factors than aspect ratio and not to explain the data better than the dominant dimension. The
# claims concerned say how each is handled.
#
# The paper reports no p-values, confidence intervals or individual Bayes factor values, so no claim has
# statistics. It gives no rule for a partial result: the counts and cut-offs that separate reproduced,
# partially reproduced and not reproduced are the registry's wherever a criterion does not cite the paper.
schema_version: 2
paper: doi:10.1162/imag.a.1051
claims:
- id: fig2-all-dimensions-decodable
  statement: Aspect ratio, category and animacy can each be decoded above chance from whole-head EEG, for
    intact and for silhouette stimuli.
  source: Results, Decoding analyses, paragraph 2; Figure 2A to 2C
  quote: Each dimension was decodable in both intact and silhouette stimuli, and decoding onset was similar
    across all dimensions for both stimulus types
  criterion: Shared decoding and Bayes factors (header). Reproduced when each of the six time courses (three
    dimensions, two stimulus types) has evidence for above-chance decoding at the time of its highest group
    mean after 0 ms, under T1 and T2; partially reproduced when four or five have.
- id: fig2-onset-similar
  statement: Decoding begins at a similar time for aspect ratio, category and animacy, in both stimulus
    types.
  source: Results, Decoding analyses, paragraph 2; Figure 2A to 2C
  quote: Each dimension was decodable in both intact and silhouette stimuli, and decoding onset was similar
    across all dimensions for both stimulus types
  depends_on:
  - fig2-all-dimensions-decodable
  criterion: The paper prints no onsets and no test of their similarity. Onsets of the six time courses by
    T1 or T2 and R1 or R2 (header). Similar is taken as a spread, latest minus earliest, of at most 25 ms,
    which is less than the 25 to 32 ms the paper reports as a difference between peaks (~93 against ~118
    and ~125 ms); this cut-off is the registry's. Reproduced when the spread is within it under one
    combination; partially reproduced when that holds only within each stimulus type taken alone.
- id: fig2-peak-latency
  statement: Aspect ratio decoding peaks at about 93 ms after stimulus onset, earlier than animacy (about
    118 ms) and category (about 125 ms), in both intact and silhouette stimuli.
  source: Results, Decoding analyses, paragraph 2; Figure 2A to 2C
  quote: In both intact and silhouette stimuli, aspect ratio (stubby vs. spiky) decoding peaked ~93 ms after
    stimulus onset, which was earlier than both animacy and category information (peak decoding at ~118 ms
    and ~125 ms, respectively)
  expected:
  - quantity: time of peak aspect ratio decoding after stimulus onset
    value: 93
    tolerance: 9.3
    unit: ms
  - quantity: time of peak animacy decoding after stimulus onset
    value: 118
    tolerance: 11.8
    unit: ms
  - quantity: time of peak category decoding after stimulus onset
    value: 125
    tolerance: 12.5
    unit: ms
  criterion: Peaks of the group mean accuracy, readings P1 and P2 (header); P2 because the next sentence of
    the Results says that the second peak of animacy and category can be the higher one. The paper prints
    one value per dimension for both stimulus types, so readings are (a) each stimulus type has the value;
    (b) the mean of the two types' peak times has it. Reproduced when, under one combination, all values
    are within tolerance and the aspect ratio peak is the earliest in both stimulus types; partially
    reproduced when only the order holds.
- id: fig2-second-peak
  statement: Every dimension has a second decoding peak in both stimulus types. It is lower than the first
    for aspect ratio, and as high as or higher than the first for animacy and category.
  source: Results, Decoding analyses, paragraph 2; Figure 2A to 2C
  quote: While each dimension had a second decoding peak in both intact and silhouette stimuli, this peak had
    lower accuracy for aspect ratio, whereas the second decoding peak was as accurate or had a higher
    accuracy than the initial decoding peak for both animacy and category
  criterion: The paper gives neither the time of the second peak nor what counts as equal. First peak as P2
    (header). The second is the highest local maximum of the group mean after 150 ms and up to 800 ms. As accurate
    means that the second is not lower than the first by more than the standard error over participants at
    the first peak (the error the Figure 2 legend shades); this margin is the registry's. Reproduced when
    a second peak with evidence (T1) exists in all six time courses, is lower than the first for aspect ratio in
    both stimulus types, and is as accurate or higher for animacy and category in both; partially
    reproduced when four or five of the six comparisons hold.
- id: fig2-decoding-offset
  statement: Above-chance decoding outlasts the stimulus for every dimension, ending at about 500 ms for
    aspect ratio, 525 ms for animacy and 550 ms for category, in both stimulus types.
  source: Results, Decoding analyses, paragraph 2; Figure 2A to 2C
  quote: Above-chance decoding was sustained after stimulus offset for each dimension. In both stimulus types,
    aspect ratio decoding offset occurred ~500 ms after stimulus onset, animacy decoding offset occurred
    ~525 ms after stimulus offset, and category decoding offset occurred ~550 ms after stimulus onset
  depends_on:
  - fig2-all-dimensions-decodable
  expected:
  - quantity: end of above-chance aspect ratio decoding after stimulus onset
    value: 500
    tolerance: 50
    unit: ms
  - quantity: end of above-chance animacy decoding after stimulus onset
    value: 525
    tolerance: 52.5
    unit: ms
  - quantity: end of above-chance category decoding after stimulus onset
    value: 550
    tolerance: 55
    unit: ms
  criterion: Offsets by T1 or T2 and R1 or R2 (header). The text prints the animacy value as after stimulus
    offset. Readings (a) 525 ms after onset, like the two values beside it, as in expected; (b) as printed,
    725 ms after onset, tolerance 72.5 ms. Reproduced when, under one combination, all three values are
    within tolerance in both stimulus types; partially reproduced when all six offsets are later than
    200 ms and at least three of the six values are within tolerance.
- id: fig2a-aspect-stronger-in-silhouettes
  statement: Aspect ratio is decoded more accurately from silhouettes (peak about 63%) than from intact
    stimuli (peak about 57%).
  source: Results, Decoding analyses, paragraph 3; Figure 2A
  quote: Aspect ratio decoding was more accurate for silhouette stimuli (peak decoding ~63%) than for intact
    stimuli (peak decoding ~57%) during stimulus presentation
  expected:
  - quantity: peak aspect ratio decoding accuracy, silhouette stimuli
    value: 63
    tolerance: 3.25
    unit: "%"
  - quantity: peak aspect ratio decoding accuracy, intact stimuli
    value: 57
    tolerance: 1.75
    unit: "%"
  criterion: Highest group mean accuracy between 0 and 200 ms, the stimulus presentation. Reproduced when
    both values are within tolerance and the silhouette peak is the higher; partially reproduced when the
    silhouette peak is higher, with evidence for a negative intact minus silhouette difference (T1) at one
    or more time points in that period, but a value is outside tolerance.
- id: fig2a-aspect-difference-period
  statement: Evidence that aspect ratio decoding differs between intact and silhouette stimuli starts before
    the first decoding peak, at about 65 ms, and lasts until about 145 ms.
  source: Results, Decoding analyses, paragraph 3; Figure 2A
  quote: strong evidence for an above-chance difference in decoding strength began before the initial decoding
    peak at ~65 ms until ~145 ms after stimulus onset
  depends_on:
  - fig2-peak-latency
  expected:
  - quantity: start of evidence for a difference in aspect ratio decoding
    value: 65
    tolerance: 6.5
    unit: ms
  - quantity: end of evidence for a difference in aspect ratio decoding
    value: 145
    tolerance: 14.5
    unit: ms
  criterion: Bayes factors of the per-participant intact minus silhouette accuracy against 0 (Methods,
    Statistical analysis; step08), T1 or T2, with silhouettes higher. Start and end by R1 or R2 (header). Reproduced
    when both times are within tolerance under one combination; partially reproduced when evidence for the
    difference starts before the aspect ratio peak and one of the two times is within tolerance.
- id: fig2bc-intact-stronger
  statement: Animacy and category are decoded more accurately from intact stimuli (about 61.5% and 35.5%)
    than from silhouettes (about 56% and 31%).
  source: Results, Decoding analyses, paragraph 3; Figure 2B and 2C
  quote: Decoding accuracy was higher for both dimensions in intact stimuli (animacy decoding accuracy at
    ~61.5% and category decoding accuracy at ~35.5%) than silhouette stimuli (animacy decoding accuracy at
    ~56% and category decoding accuracy at ~31%)
  expected:
  - quantity: animacy decoding accuracy, intact stimuli
    value: 61.5
    tolerance: 2.875
    unit: "%"
  - quantity: category decoding accuracy, intact stimuli
    value: 35.5
    tolerance: 2.625
    unit: "%"
  - quantity: animacy decoding accuracy, silhouette stimuli
    value: 56
    tolerance: 1.5
    unit: "%"
  - quantity: category decoding accuracy, silhouette stimuli
    value: 31
    tolerance: 1.5
    unit: "%"
  criterion: The sentence does not say at which time the accuracies are taken; the sentence before it on
    aspect ratio gives peaks. Readings of the peak are P1 and P2 (header). Reproduced when, under one
    reading, all four values are within tolerance and intact is higher for both dimensions; partially
    reproduced when intact is higher for both, with evidence for the difference (T1) at one or more time
    points after 0 ms, but a value is outside tolerance.
- id: fig2bc-difference-later-longer
  statement: Evidence that animacy and category decoding differ between intact and silhouette stimuli starts
    later than for aspect ratio, at about 100 ms, and is more sustained, continuing after the stimulus has
    gone.
  source: Results, Decoding analyses, paragraph 3; Figure 2B and 2C
  quote: Evidence for above-chance differences in decoding strength occurred later (both occurring around 100
    ms after stimulus onset) and for a more sustained period of time (including after the stimulus was no
    longer on the screen) for category and animacy when compared with the aspect ratio dimension
  depends_on:
  - fig2a-aspect-difference-period
  expected:
  - quantity: start of evidence for a difference in animacy decoding
    value: 100
    tolerance: 10
    unit: ms
  - quantity: start of evidence for a difference in category decoding
    value: 100
    tolerance: 10
    unit: ms
  criterion: Bayes factors as in fig2a-aspect-difference-period, with intact higher; starts by T1 or T2 and
    R1 or R2 (header). More sustained is read as more time points after 0 ms with evidence for the difference
    than aspect ratio has. Reproduced when, under one combination, both starts are within tolerance and
    later than that of aspect ratio, and both dimensions have more such points than aspect ratio and some
    after 200 ms; partially reproduced when the comparisons with aspect ratio hold but a start is outside
    tolerance.
- id: fig2-searchlight-posterior
  statement: In the sensor searchlight, information on each dimension sits mainly in posterior occipital
    sensors, most of all 50 to 150 ms after onset, and then reaches more sensors, spreading forward along
    occipital and temporal sites.
  source: Results, Decoding analyses, paragraph 4; Figure 2, topographies
  quote: Above-chance decoding was primarily observed in posterior occipital sensors, especially during 50–150
    ms post-stimulus presentation. After the initial decoding peak, information was available over more
    sensors, moving anteriorly along occipital and temporal sensors
  criterion: Searchlight as in the Methods (Sensor searchlight classification analysis), regularized LDA per
    time point on neighborhoods of four sensors, otherwise as the shared decoding, accuracies averaged in
    100 ms bins from -50 ms. The text does not say how the four are chosen; they are taken as the sensor and its three nearest
    in the biosemi64 layout the code loads (step01). The paper judges the maps by eye and gives no measure
    or threshold, so this one is the registry's. Posterior occipital sensors are those whose labels begin
    with O, PO or I. Reproduced when, for each dimension and stimulus type, (i) in the 50 to 150 ms bin
    most of the ten sensors with the highest group mean are posterior occipital, and (ii) in the 150 to
    250 ms bin more sensors outside that set have evidence for above-chance decoding (T1, on the binned
    accuracies) than in the 50 to 150 ms bin; partially reproduced when (i) holds for all six maps and
    (ii) does not.
- id: fig2-searchlight-lower
  statement: Decoding accuracies are lower in the sensor searchlight than in whole-head decoding.
  source: Results, Decoding analyses, paragraph 4; Figure 2
  quote: Overall decoding accuracies were lower in this analysis than in whole-head EEG decoding
  criterion: Searchlight as in fig2-searchlight-posterior. For each dimension and stimulus type, the highest
    group mean accuracy of any sensor against the highest whole-head group mean. The paper shows the
    searchlight in 100 ms bins and whole-head accuracy per time point and does not say which it compares.
    Readings (a) both per time point; (b) both in the 100 ms bins. Reproduced when the searchlight is lower
    in all six comparisons under one reading; partially reproduced when in four or five.
- id: fig2-searchlight-modulated
  statement: In the sensor searchlight too, aspect ratio is decoded better from silhouettes, and category and
    animacy better from intact stimuli.
  source: Results, Decoding analyses, paragraph 4; Figure 2, topographies
  quote: Aspect ratio decoding accuracies were stronger for silhouette stimuli than for intact stimuli, and vice
    versa for category and animacy decoding
  depends_on:
  - fig2-searchlight-posterior
  criterion: Searchlight as in fig2-searchlight-posterior. The paper reports no test on the searchlight.
    Readings of stronger are (a) the higher peak, over sensors and 100 ms bins, of the group mean; (b) the
    higher group mean averaged over all sensors in the 50 to 150 ms bin. Reproduced when all three dimensions
    have the stated direction under one reading; partially reproduced when aspect ratio and one of the
    other two have.
- id: fig2-topography-similar
  statement: The spread of information over the sensors is largely similar for the three dimensions and for
    the two stimulus types.
  source: Results, Decoding analyses, paragraph 4; Figure 2 legend
  quote: Across each dimension, the general distribution of information over the sensors was largely similar
  depends_on:
  - fig2-searchlight-posterior
  criterion: The paper judges this by eye and gives no measure. The registry's measure is the Spearman
    correlation over the 64 sensors between group mean searchlight maps, in the 50 to 150 ms bin that the
    Results single out. Six maps (three dimensions, two stimulus types) give nine pairs that differ in
    dimension only or in stimulus type only. Reproduced when all nine correlations are above 0.5; partially
    reproduced when more than half are. The later bins are reported. The outcome rests on an assumption.
- id: fig2-topography-shift
  statement: For intact stimuli, the topography of animacy and category information shifts at about 200 ms
    towards occipito-temporal sensors, while aspect ratio information stays mainly occipital.
  source: Discussion, paragraph 4; Figure 2, topographies
  quote: In our data, we observed a shift in the topography for animacy and category information in intact
    stimuli around 200 ms. While aspect ratio information primarily seemed to rely on occipital regions,
    animacy and category information suggested a shift to more occipito-temporal pattern
  depends_on:
  - fig2-searchlight-posterior
  criterion: The paper judges this by eye and gives no measure. The registry's measure, for intact stimuli,
    is the group mean above-chance accuracy at lateral occipito-temporal sensors (P7, P8, P9, P10, PO7, PO8,
    TP7, TP8) minus that at midline occipital sensors (Oz, O1, O2, POz, Iz), each divided by the mean over
    all sensors, in the 50 to 150 ms and the 150 to 250 ms bins. Reproduced when the measure rises from the
    first bin to the second for animacy and for category, and is larger for both than for aspect ratio in
    the second; partially reproduced when this holds for one of the two. The outcome rests on an
    assumption.
- id: fig3-cross-decoding-generalizes
  statement: Aspect ratio can be decoded across a change of animacy, and animacy across a change of aspect
    ratio, in both intact and silhouette stimuli.
  source: Results, Cross-decoding analyses, paragraph 2; Figure 3A and 3B
  quote: Both object space dimensions of aspect ratio and animacy were decodable during this cross-decoding
    classification in intact and silhouette stimuli
  criterion: Cross-decoding as in the Methods (Cross-decoding classification analysis). The regularized LDA
    is trained on trials of one class of the other dimension (for example, stubby against spiky in animate
    stimuli) and tested on trials of the other class, then the reverse, and the two accuracies are
    averaged; leave-one-run-out, so training trials come from 19 runs and test trials from the run left
    out; stimulus types apart. The images of median aspect ratio belong to neither class and are left out
    of both analyses, as in the Methods for aspect ratio decoding. Chance 0.5. No code for this analysis is
    in the repository. Reproduced when all four time courses have evidence for above-chance decoding, T1
    and T2, at their highest group mean after 0 ms; partially reproduced when two or three have.
- id: fig3-cross-decoding-modulated
  statement: Cross-decoding of animacy is stronger for intact stimuli, and cross-decoding of aspect ratio is
    stronger for silhouettes.
  source: Results, Cross-decoding analyses, paragraph 2; Figure 3A and 3B
  quote: In line with our decoding results, cross-decoding of animacy was stronger in the intact stimuli whereas
    cross-decoding of aspect ratio was stronger in the silhouette stimuli
  depends_on:
  - fig3-cross-decoding-generalizes
  criterion: Cross-decoding as in fig3-cross-decoding-generalizes; Bayes factors of the intact minus
    silhouette difference (Figure 3 legend). Reproduced when each dimension has its higher peak group mean
    in the stated stimulus type and evidence for a difference in that direction at one or more time points
    after 0 ms, under T1 and T2; partially reproduced when this holds for one dimension.
- id: fig3a-aspect-peak
  statement: Cross-decoding of aspect ratio peaks at about 95 ms after onset, for both intact and silhouette
    stimuli.
  source: Results, Cross-decoding analyses, paragraph 2; Figure 3A
  quote: Aspect ratio decoding peaked around 95 ms post-stimulus onset for both intact and silhouette stimuli,
    and decoding was stronger in silhouette stimuli
  depends_on:
  - fig3-cross-decoding-generalizes
  expected:
  - quantity: time of peak aspect ratio cross-decoding, intact stimuli
    value: 95
    tolerance: 9.5
    unit: ms
  - quantity: time of peak aspect ratio cross-decoding, silhouette stimuli
    value: 95
    tolerance: 9.5
    unit: ms
- id: fig3b-animacy-intact-time-course
  statement: For intact stimuli, cross-decoding of animacy peaks at about 115 ms and stays above chance until
    about 340 ms after the stimulus has gone (540 ms after onset).
  source: Results, Cross-decoding analyses, paragraph 2; Figure 3B
  quote: In intact stimuli, animacy decoding peaked ~115 ms after stimulus onset, and then remained
    significantly above-chance decoding until about 340 ms after the stimulus was no longer on the screen
  depends_on:
  - fig3-cross-decoding-generalizes
  expected:
  - quantity: time of peak animacy cross-decoding, intact stimuli, after stimulus onset
    value: 115
    tolerance: 11.5
    unit: ms
  - quantity: end of above-chance animacy cross-decoding, intact stimuli, after stimulus onset
    value: 540
    tolerance: 54
    unit: ms
  criterion: Peak by P1 or P2 and end by T1 or T2 and R1 or R2 (header). Reproduced when both values are
    within tolerance under one combination; partially reproduced when one is.
- id: fig3b-animacy-silhouette-time-course
  statement: For silhouettes, cross-decoding of animacy is above chance from about 60 ms for the rest of the
    stimulus, but peaks only after it has gone, at about 215 ms.
  source: Results, Cross-decoding analyses, paragraph 2; Figure 3B
  quote: In silhouette stimuli, above-chance decoding occurred for the entirety of the stimulus being on the
    screen, beginning around 60 ms. However, peak decoding did not occur until after the stimulus was off
    the screen (~215 ms post-stimulus onset, or ~15 ms post-stimulus offset)
  depends_on:
  - fig3-cross-decoding-generalizes
  expected:
  - quantity: start of above-chance animacy cross-decoding, silhouette stimuli
    value: 60
    tolerance: 6
    unit: ms
  - quantity: time of peak animacy cross-decoding, silhouette stimuli
    value: 215
    tolerance: 21.5
    unit: ms
  criterion: Peak is the highest group mean after 0 ms (P1). Start by T1 or T2 and R1 or R2 (header).
    Reproduced when, under one combination, both values are within tolerance, the peak is after 200 ms and
    every time point from the start to 200 ms has evidence; partially reproduced when the peak is within
    tolerance and later than 200 ms but the rest does not hold.
- id: fig4a-aspect-intact-transient
  statement: For intact stimuli, aspect ratio hardly generalizes over time, and is not decoded above chance
    at any pair of times after 500 ms.
  source: Results, Temporal generalization analysis, paragraph 2; Figure 4A
  quote: Almost no generalization was found for aspect ratio in intact stimuli, and no above-chance
    classification occurred after 500 ms post-stimulus onset
  criterion: Temporal generalization as in the Methods and step04, the shared LDA trained at each time point
    and tested at every other, train on 19 runs and test on the one left out, averaged over folds and then
    participants; Bayes factors against chance per cell. A claim of absence, judged at T1 (BF > 1, Methods
    and Figure 4 legend) with the mean above chance. The paper has no measure for almost no generalization
    and no correction for the many cells. Off-diagonal cells are those whose training and testing times
    differ, both after 0 ms. Reproduced when (i) intact aspect ratio has a smaller share of off-diagonal
    cells with evidence than intact animacy and intact category, and that share is under 10%, and (ii)
    under 5% of cells with both times after 500 ms have evidence. Not reproduced when (i) fails; partially
    reproduced when only (ii) fails. The 10% and 5% are the registry's. The shares without cells within
    50 ms of the diagonal are a variant.
- id: fig4b-aspect-silhouette-stable
  statement: For silhouettes, aspect ratio generalizes over time from about 86 ms and on past stimulus offset;
    the patterns of 86 to 185 ms generalize to as late as 600 ms after stimulus offset.
  source: Results, Temporal generalization analysis, paragraph 2; Figure 4B
  quote: In silhouette stimuli, above-chance generalization occurred beginning ~86 ms after stimulus onset, and
    remained after stimulus offset. Additionally, there was off-diagonal generalization, in which early time
    points between 86 ms and 185 ms post-stimulus onset generalized through 600 ms after stimulus offset
  expected:
  - quantity: start of above-chance generalization of aspect ratio, silhouette stimuli
    value: 86
    tolerance: 8.6
    unit: ms
  - quantity: latest time after stimulus onset to which the patterns of 86 to 185 ms generalize
    value: 800
    tolerance: 80
    unit: ms
  criterion: Temporal generalization and off-diagonal cells as in fig4a-aspect-intact-transient; evidence by
    T1 or T2. The start is the earliest time after 0 ms that is the earlier member of an off-diagonal cell
    with evidence, read as (a) any such cell, or (b) a time from which at least half of the later times up
    to 200 ms have evidence. The text does not say whether the early times are training or testing times.
    Readings (c) training; (d) testing; (e) both. Reproduced when, under one combination, the start is
    within tolerance, the latest time is within tolerance and, for the times of 86 to 185 ms, at least half
    of the times from 200 ms to 800 ms have evidence when cells are averaged over the early times (the
    half is the registry's); partially reproduced when generalization of the early times past 200 ms has
    evidence but the rest does not hold.
- id: fig4a-animacy-intact-generalizes
  statement: For intact stimuli, animacy generalizes over time, from about 90 ms and again from about 180 ms to
    35 ms after stimulus offset, off the diagonal between about 200 and 550 ms, and weakly between about 300
    and 550 ms after stimulus offset.
  source: Results, Temporal generalization analysis, paragraph 2; Figure 4A
  quote: Above-chance animacy classification began around 90 ms after stimulus onset, and again around 180 ms
    after stimulus onset through to 35 ms after stimulus offset. Small, but above-chance, generalization also
    occurred between ~300 ms and ~550 ms after stimulus offset. Off-diagonal classification was found
    between the time points of ~200 ms and ~550 ms after onset
  criterion: Temporal generalization and off-diagonal cells as in fig4a-aspect-intact-transient; evidence by
    T1 or T2. The text gives periods and not how cells were assigned to them. Four parts are tested. (i) The first off-diagonal cell with
    evidence has its earlier time within 9 ms of 90 ms. (ii) In the block with both times from 180 to 235 ms,
    at least half of the off-diagonal cells have evidence. (iii) In the block with both times from 500 to
    750 ms, some off-diagonal cells have evidence. (iv) Among cells with both times from 200 to 550 ms and
    more than 50 ms apart, some have evidence. For (iii) and (iv), some means more than 5% of the cells. The half, the 5% and the
    50 ms are the registry's. Reproduced when all four hold under T1 or under T2; partially reproduced when
    two or three do.
- id: fig4a-category-intact-generalizes
  statement: For intact stimuli, category generalizes over time in almost the same pattern as animacy, with
    off-diagonal decoding in several periods during and after the stimulus.
  source: Results, Temporal generalization analysis, paragraph 2; Figure 4A (the text cites Fig. 4B)
  quote: Category classification had almost the exact same pattern of generalization, and off-diagonal decoding
    was found for multiple periods of time during and after stimulus presentation in the intact stimuli data
  depends_on:
  - fig4a-animacy-intact-generalizes
  criterion: The four parts of fig4a-animacy-intact-generalizes, computed for category (chance 0.25). The
    paper gives no measure of the likeness of the two patterns. The Spearman correlation of the two group
    mean matrices, over cells with both times after 0 ms, is the registry's. Reproduced when parts (i) to
    (iv) hold for category and the correlation is above 0.5; partially reproduced when the correlation is
    above 0.5 and at least two parts hold.
- id: fig4b-animacy-category-silhouette-little
  statement: For silhouettes, animacy and category show almost no off-diagonal generalization, apart from weak
    classification between about 480 and 600 ms after stimulus offset.
  source: Results, Temporal generalization analysis, paragraph 2; Figure 4B
  quote: There was almost no evidence for above-chance off-diagonal classification, apart from weak
    classification between ~480 ms and 600 ms after stimulus offset
  depends_on:
  - fig4b-aspect-silhouette-stable
  criterion: The sentence names neither the stimulus type nor the dimension. It follows two sentences on
    category and cites no panel. It is read as about silhouettes, because the sentence before it reports off-diagonal decoding
    in intact stimuli and the closing paragraph says aspect ratio is more stable than animacy and category in silhouettes. Readings
    of the dimension are (a) animacy and category; (b) category alone. A claim of absence, judged at T1
    with the mean above chance on the off-diagonal cells of fig4a-aspect-intact-transient, leaving out cells
    with either time from 680 to 800 ms. Reproduced when the share of cells with evidence is under 10% for
    each dimension and below that of aspect ratio in silhouettes, under (a); partially reproduced when that
    holds under (b) alone; not reproduced otherwise. The 10% is the registry's. The share in the period
    left out is reported.
- id: fig4-stability-reverses
  statement: Aspect ratio is more transient than category and animacy for intact stimuli; for silhouettes this
    reverses, and aspect ratio is the more strongly represented and the more stable.
  source: Results, Temporal generalization analysis, paragraph 3; Figure 4A and 4B
  quote: aspect ratio information is more transiently represented than category and animacy information in
    stimuli in which internal details are preserved. However, this pattern is reversed in the silhouette
    stimuli, mirroring the decoding results
  depends_on:
  - fig4a-aspect-intact-transient
  - fig4b-aspect-silhouette-stable
  criterion: The share of off-diagonal cells with evidence for above-chance decoding, defined as in
    fig4a-aspect-intact-transient, compared between dimensions; the paper gives no measure of stability, so the
    share is the registry's. Reproduced when, under T1 and T2, aspect ratio has the smallest share for
    intact stimuli and the largest for silhouettes; partially reproduced when one of the two holds.
- id: fig4c-generalization-differs
  statement: For every dimension there is strong evidence that temporal generalization accuracy differs between
    intact and silhouette stimuli.
  source: Results, Temporal generalization analysis, paragraph 2; Figure 4C
  quote: For all dimensions, evidence for above-chance differences between the temporal generalization accuracies
    in the intact stimuli and the silhouette was observed
  criterion: Per cell, Bayes factors of the per-participant intact minus silhouette accuracy against 0
    (Methods, Statistical analysis; step09). The paper gives no count of cells. Reproduced when, for each
    dimension, the share of cells with both times after 0 ms and BF over the threshold is larger than the
    share among cells with both times before 0 ms, under T1 and T2, with the comparison to the baseline period being the
    registry's guard against chance; partially reproduced when this holds for one or two dimensions. The
    direction of the differences is reported.
- id: fig4-below-chance-at-offset
  statement: Every dimension shows below-chance temporal generalization, mostly and most strongly when the
    training or testing time is near stimulus offset.
  source: Results, Temporal generalization analysis, paragraph 2; Figure 4A and 4B
  quote: Below-chance decoding was observed for temporal generalization of each dimension, primarily and most
    strongly when the training or testing time point was around time of stimulus offset
  criterion: Temporal generalization as in fig4a-aspect-intact-transient; below chance is a group mean under
    chance with evidence, T1 or T2. The width of around stimulus offset is not given. Readings are cells
    whose training or testing time is (a) 150 to 250 ms; (b) 200 to 300 ms, as a response evoked by the
    offset, which the paper suggests as the cause, follows it. The stimulus types are read as (c) each; (d)
    either. Reproduced when, under one combination and for every dimension, below-chance cells exist, the
    lowest group mean lies in the window, and the share of below-chance cells is higher inside it than
    outside (both times after 0 ms); partially reproduced when this holds for one or two dimensions.
- id: fig5-aspect-first
  statement: For both stimulus types the aspect ratio model is the first to explain the neural dissimilarities
    best, from about 70 ms, with a peak at about 95 ms.
  source: Results, Representational similarity analysis, paragraph 2; Figure 5A and 5B
  quote: The aspect ratio model explained the neural data best for both intact and silhouette stimuli beginning
    around 70 ms and peaked around 95 ms after stimulus onset
  data: with_inputs
  expected:
  - quantity: time from which the aspect ratio model explains the data best
    value: 70
    tolerance: 7
    unit: ms
  - quantity: time of the peak beta of the aspect ratio model
    value: 95
    tolerance: 9.5
    unit: ms
  criterion: 'RSA as in the Methods (Representational similarity analysis). Neural RDMs come from pairwise
    LDA decoding of the 52 stimuli at each time point, per participant and stimulus type; the cross-validation
    is not stated and is taken as leave-one-run-out, as in the classification analysis. The 1326 pairs
    below the diagonal are used (step06). Model RDMs are 0 for pairs alike and 1 for pairs that differ. The
    pixel model is the pairwise Jaccard distance between the pixel values of the images, made for each
    stimulus type, and needs the image files, which the paper takes from Yargholi & Op de Beeck (2023). At
    each time point one linear model with an intercept has aspect ratio, category and pixel as predictors.
    Open details, with readings. The median images in the aspect ratio model: (a) a class of their own,
    as the code codes them (step02), with 1326 pairs; (b) left out, as in aspect ratio decoding. Scaling: (c) predictors and
    neural values as they are; (d) both z-scored, which the file names loaded by step10 suggest. The Jaccard
    distance: (e) as in MATLAB pdist, the share of differing values among pixels not zero in both images; (f)
    between object and background masks, pixel overlap being what the Methods say it measures. Bayes factors
    of the betas against 0: the Methods say two-tailed "without an expected null prior value", read as (g)
    the medium Cauchy prior with no interval left out; (h) with -0.5 to 0.5 left out, as for decoding. A
    model explains the data uniquely where its mean beta is positive with evidence (T1 or T2), and best where
    it also has the highest mean beta of the three. Start by R1 or R2 (header). Reproduced when, under one
    combination, both values are within tolerance for both stimulus types; partially reproduced when the
    aspect ratio model is the first to explain the data best in both types but a value is outside
    tolerance.'
- id: fig5a-category-best-intact
  statement: For intact stimuli, the category model explains the neural data best from about 110 ms, through the
    rest of the stimulus, until about 225 ms after its offset (425 ms after onset).
  source: Results, Representational similarity analysis, paragraph 2; Figure 5A
  quote: the category model then best explained the neural data beginning around 110 ms after stimulus onset for
    the rest of the time the stimulus was on the screen until ~225 ms after stimulus offset
  data: with_inputs
  depends_on:
  - fig5-aspect-first
  expected:
  - quantity: time from which the category model explains the intact data best
    value: 110
    tolerance: 11
    unit: ms
  - quantity: time until which the category model explains the intact data best, after stimulus onset
    value: 425
    tolerance: 42.5
    unit: ms
  criterion: Linear model, readings and the meaning of best as in fig5-aspect-first. Start and end by R1 or R2
    (header). Reproduced when both values are within tolerance under one combination; partially reproduced
    when category is the best model at more than half of the time points from 110 to 425 ms.
- id: fig5a-aspect-unique-intact
  statement: For intact stimuli, aspect ratio keeps explaining a unique part of the neural data until about 20
    ms after stimulus offset (220 ms after onset).
  source: Results, Representational similarity analysis, paragraph 2; Figure 5A
  quote: The aspect ratio model uniquely explained the neural data throughout the trial as well until
    approximately 20 ms after stimulus offset
  data: with_inputs
  depends_on:
  - fig5-aspect-first
  expected:
    quantity: end of unique explanation by the aspect ratio model, intact stimuli, after stimulus onset
    value: 220
    tolerance: 22
    unit: ms
  criterion: Linear model, readings and the meaning of unique as in fig5-aspect-first. End by R1 or R2
    (header). Reproduced when the value is within tolerance under one combination and more than half of the
    time points from 70 to 220 ms have evidence; partially reproduced when only the latter holds.
- id: fig5a-pixel-intact
  statement: For intact stimuli, the pixel model explains a unique part of the neural data from about 140 ms to
    about 10 ms after stimulus offset (210 ms after onset).
  source: Results, Representational similarity analysis, paragraph 2; Figure 5A
  quote: The pixel model uniquely explained the neural data in intact stimuli consistently between ~140 ms after
    stimulus onset until ~10 ms after stimulus offset
  data: with_inputs
  depends_on:
  - fig5-aspect-first
  expected:
  - quantity: start of unique explanation by the pixel model, intact stimuli
    value: 140
    tolerance: 14
    unit: ms
  - quantity: end of unique explanation by the pixel model, intact stimuli, after stimulus onset
    value: 210
    tolerance: 21
    unit: ms
  criterion: Linear model, readings and the meaning of unique as in fig5-aspect-first. Start and end by R1 or
    R2 (header). Reproduced when both values are within tolerance under one combination; partially reproduced
    when more than half of the time points from 140 to 210 ms have evidence.
- id: fig5b-category-absent-silhouette
  statement: For silhouettes, there is no evidence that the category model explains the neural data at almost
    any time, except briefly around stimulus offset.
  source: Results, Representational similarity analysis, paragraph 2; Figure 5B
  quote: there was no evidence that the category model explained the neural data for silhouette stimuli at almost
    any point in the trial (briefly for ~25 ms after stimulus offset)
  data: with_inputs
  depends_on:
  - fig5-aspect-first
  criterion: Linear model and its readings as in fig5-aspect-first. A claim of absence, judged at T1 (BF > 1)
    with a positive mean beta. The exception is read as (a) a period of 25 ms following offset, 200 to 225
    ms; (b) a period of about 25 ms at some time after offset. Reproduced when under 10% of the time points from 0
    to 800 ms, leaving out the exception, have evidence, for every reading of the linear model; not
    reproduced when 10% or more have. The 10% is the registry's reading of almost. The mean betas are
    reported.
- id: fig5b-aspect-silhouette
  statement: For silhouettes, the aspect ratio model explains the neural data best until about 120 ms and
    explains a unique part of it until 200 ms after stimulus offset (400 ms after onset).
  source: Results, Representational similarity analysis, paragraph 2; Figure 5B
  quote: Instead, aspect ratio information best explained the neural signal until ~120 ms after stimulus onset,
    and uniquely explained variance in the neural data until 200 ms after stimulus offset
  data: with_inputs
  depends_on:
  - fig5-aspect-first
  expected:
  - quantity: time until which the aspect ratio model explains the silhouette data best
    value: 120
    tolerance: 12
    unit: ms
  - quantity: end of unique explanation by the aspect ratio model, silhouette stimuli, after stimulus onset
    value: 400
    tolerance: 40
    unit: ms
  criterion: Linear model, readings and the meaning of best and unique as in fig5-aspect-first. For the first
    value, the end of the unbroken run of time points, from the one at which the model is first best, at
    which it stays best; for the second, the end by R1 or R2 (header). Reproduced when both values are within
    tolerance under one combination; partially reproduced when one is.
- id: fig5b-pixel-silhouette
  statement: For silhouettes, the pixel model explains neural variance from about 105 ms and is the best model
    from about 150 ms, but its Bayes factors are weaker overall than those of the aspect ratio model.
  source: Results, Representational similarity analysis, paragraph 2; Figure 5B
  quote: The pixel model did explain some of the neural variance in silhouette stimuli as well, beginning ~105 ms
    after stimulus onset. It best explained the data beginning ~150 ms after stimulus onset, however, had
    overall weaker Bayes Factors than the aspect ratio model during and after stimulus presentation
  data: with_inputs
  depends_on:
  - fig5-aspect-first
  expected:
  - quantity: start of explanation by the pixel model, silhouette stimuli
    value: 105
    tolerance: 10.5
    unit: ms
  - quantity: time from which the pixel model explains the silhouette data best
    value: 150
    tolerance: 15
    unit: ms
  criterion: Linear model, readings and the meaning of best as in fig5-aspect-first. The paper calls the pixel
    model best and its Bayes factors weaker, so best is judged on the mean beta. Weaker overall is read as a
    lower median Bayes factor than the aspect ratio model over (a) 0 to 800 ms; (b) 105 to 400 ms, from the
    pixel start to the aspect ratio end. Starts by R1 or R2 (header). Reproduced when, under one
    combination, both values are within tolerance and the Bayes factors are weaker; partially reproduced
    when one of the two values is within tolerance.
- id: fig5-dominant-model
  statement: The category model accounts better for the neural data of intact stimuli, and the aspect ratio model
    better for those of silhouettes.
  source: Figure 5 legend
  quote: The category model better explained the representational structure of the neural data for the intact
    stimuli, and the aspect ratio model better explains the representational structure of the neural data for
    the silhouette stimuli
  data: with_inputs
  depends_on:
  - fig5-aspect-first
  criterion: Linear model and its readings as in fig5-aspect-first. The legend gives no measure over the trial.
    Readings are, between the category and the aspect ratio model after 0 ms, (a) more time points at which
    the model has evidence and the higher mean beta of the two; (b) the higher mean beta averaged over 0 to
    800 ms. Reproduced when category leads for intact stimuli and aspect ratio for silhouettes under one
    reading; partially reproduced when one of the two holds.
- id: fig5-unique-beyond-pixels
  statement: With the pixel model in the linear model, aspect ratio and category still explain unique parts of the
    neural data, so neither can be reduced to pixel information.
  source: Figure 5 legend; Results, Representational similarity analysis, paragraph 3
  quote: even when including the pixel model in the linear model, both aspect ratio (stubby vs. spiky) and
    category information still uniquely explain the neural data during visual object processing
  data: with_inputs
  depends_on:
  - fig5-aspect-first
  criterion: Linear model with the pixel predictor, and its readings, as in fig5-aspect-first. The stimulus
    type is not named; the Results report no category effect for silhouettes, so category is tested for
    intact stimuli and aspect ratio for both types. Reproduced when each of the three has a positive mean
    beta with evidence, under T1 and T2, at one or more time points from 0 to 200 ms; partially reproduced
    when aspect ratio has and category has not, or the reverse.
- id: fig5c-betas-differ
  statement: The betas of all three models differ between intact and silhouette stimuli, mainly early for aspect
    ratio, and later and more consistently, past stimulus offset too, for category and pixel.
  source: Results, Representational similarity analysis, paragraph 3; Figure 5C
  quote: These differences primarily occurred earlier for the aspect ratio model and occurred more consistently
    later in the trial, including after stimulus offset, for the category and pixel models
  data: with_inputs
  depends_on:
  - fig5-aspect-first
  criterion: Linear model and its readings as in fig5-aspect-first; Bayes factors of the per-participant intact
    minus silhouette beta against 0, with -0.5 to 0.5 left out (Methods, Statistical analysis; step10), BF
    over T1 or T2, either sign. The paper gives no times. Earlier is read as a lower median time, over
    time points after 0 ms with evidence. Reproduced when, under one combination, all three models have
    evidence, the median time of aspect ratio is earlier than those of category and pixel, and both of these
    have evidence after 200 ms; partially reproduced when all three have evidence but the order holds
    against one model or none.
- id: fig5-animacy-model-same
  statement: Adding a model of animacy to the linear model leaves the results largely as reported.
  source: Results, Representational similarity analysis, paragraph 1
  quote: We also performed this analysis when including a model representing animacy and the results were largely
    preserved as they are reported here
  data: with_inputs
  depends_on:
  - fig5-aspect-first
  - fig5-dominant-model
  - fig5-unique-beyond-pixels
  criterion: The linear model of fig5-aspect-first with an animacy RDM (0 for pairs of the same animacy, 1 for
    others) as a further predictor. The text does not say whether the pixel model was in it; the model
    files named in step10 hold aspect ratio, animacy and category. Readings (a) added to the three models;
    (b) aspect ratio, animacy and category without pixel. Largely preserved is read, as the paper shows no
    result, as the same outcome for fig5-dominant-model and, under (a), fig5-unique-beyond-pixels, with the
    aspect ratio peak within 9.5 ms of that without animacy. Reproduced when this holds under one reading;
    partially reproduced when only the outcome of fig5-dominant-model is kept.
EOF
python tools/claims_check.py claims/kidder-2025.yaml paper/10.1162-imag.a.1051.txt; grep -n "—\|–\|\brather\b" claims/kidder-2025.yaml; git status --short; awk 'length>125' claims/kidder-2025.yaml | wc -l
python - <<'E'
import yaml;d=yaml.safe_load(open('claims/kidder-2025.yaml'))['claims'];ids={c['id'] for c in d}
print(len(d),sum('quote' in c for c in d),sum('expected' in c for c in d),sum('criterion' in c for c in d),[x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts | head; git status --short --ignored claims docs tools | head
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 23:27 scripts
?? claims/kidder-2025.yaml
!! docs/agents/
!! docs/archives.md
!! docs/archives/
!! docs/author-responses.md
!! docs/design.md
!! docs/encore.md
!! docs/outside-runs.md
!! docs/paper-first.md
!! docs/pipeline.md
```

**Agent**

I wrote `claims/kidder-2025.yaml`. It passes the quote checker with no problems, and nothing was committed. `git status` also lists `scripts` and several dotfiles; `scripts` is a sandbox device placeholder and the dotfiles look like the same, so the workflow should add only the claims file by name.

**Text read**
- I read the PMC open access version (PMC12713111): main text, Methods and figure legends. It cites no supplement.
- No PDF or figure images were supplied, so no value comes from a plot.
- I also read the linked code at commit `604c30b`. It lacks:
  - the searchlight, cross-decoding, pairwise decoding and pixel model;
  - the Figure 5 linear model;
  - the Bayes factors against chance;
  - the stimulus label list (`masterlist_YodB.csv`).

**Counts**

| Item | Number |
|---|---|
| Claims | 38 |
| With quotes | 38 |
| With statistics | 0 (the paper prints no p-values, intervals or Bayes factor values) |
| With expected values | 16 |
| With criteria | 37 (the other, `fig3a-aspect-peak`, rests on its expected values) |

The ten Figure 5 claims are marked `with_inputs`, because the pixel model needs the image files.

**Details the paper leaves open, with the readings named**
- **Evidence threshold:** BF > 1 (the paper's own) or BF > 10 (a common convention the paper does not name). Claims of absence use BF > 1 only.
- **Onset and offset:** first and last time point with evidence, or the unbroken run holding the peak.
- **Peak:** highest in the epoch, or highest between 50 and 150 ms.
- **Animacy decoding offset:** printed as 525 ms "after stimulus offset". It is read as after onset, or as printed (725 ms after onset).
- **Median images in the aspect ratio model:** a class of their own, or left out.
- **Linear model scaling:** raw or z-scored.
- **Jaccard distance:** on pixel values, or on object masks.
- **Prior for the betas:** full Cauchy, or with -0.5 to 0.5 left out.
- **Temporal generalization:**
  - whether the early times are training or testing times;
  - how wide "around stimulus offset" is;
  - which dimension the "almost no evidence" sentence means (I read it as silhouettes).
- **Animacy model check:** with or without the pixel model.

**Choices the checker should look at**
- **Preprocessing:** the main analysis is unfiltered, as the Methods say. The average reference comes from the code. Variants are named for both.
- **Registry's own measures:** the paper gives none for topography, "almost no generalization", pattern similarity or partial results. Those cut-offs are the registry's and are labelled so.
- **Accuracy tolerance:** a quarter of the distance from chance, because 10% of the accuracy would nearly reach chance.
- **Pairwise decoding folds:** not stated in the paper; taken as leave-one-run-out.

**Missing for some claims:** the stimulus images, the label list and the code gaps above. No claim had to be dropped.

**Exposure to the dataset:** I opened no data. While checking the archive title I printed the registry's target record, which also shows the dataset's folder names, file counts and sizes. No claim uses that information.

## End of run

19 turns, 4 minutes, $1.73 at API prices, result: success.
