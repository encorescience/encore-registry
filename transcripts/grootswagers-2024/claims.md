# grootswagers-2024 · claims · run 52511281089

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat schemas/claims.schema.json; ls claims | grep -i groot; grep -rl ds004357 --include=* . 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1011760.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/grootswagers-2024.yaml papers/match/openneuro-ds004357.yaml; mkdir -p $TMPDIR/s9 $TMPDIR/s10; cd paper; unzip -qo *s009.docx -d $TMPDIR/s9; unzip -qo *s010.docx -d $TMPDIR/s10; for i in s9 s10; do echo "== $i"; ls $TMPDIR/$i/word/media; sed 's/<\/w:p>/\n/g;s/<[^>]*>//g' $TMPDIR/$i/word/document.xml; done
```

```
<persisted-output>
Output too large (72.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32d1933c-80bb-4c0a-8273-1698035c00d7/tool-results/bi9rcrw2p.txt

Preview (first 2KB):
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pcbi.1011760
title: 'Mapping the dynamics of visual feature coding: Insights into perception and integration'
datasets:
- archive: openneuro
  id: ds004357
  relation: primary
# Whether each paper OpenNeuro:ds004357 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds004357
date: '2026-12-29'
papers:
- doi: 10.1371/journal.pcbi.1011760
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; sed 's/<\/w:p>/\n/g;s/<[^>]*>//g' $TMPDIR/s10/word/document.xml | cut -c1-3000 | head -c 45000; ls -la $TMPDIR/s10/word/media
```

```
<persisted-output>
Output too large (44.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32d1933c-80bb-4c0a-8273-1698035c00d7/tool-results/b5awlsu8q.txt

Preview (first 2KB):
We thank the Reviewers for their well-considered feedback. We have made substantial changes to the manuscript to address the comments and believe the manuscript is considerably stronger as a result. Our responses to each of the comments are listed below and changes in the manuscript are highlighted in yellow.

Reviewer 1

In this study the authors show the time-resolved decoding of four important visual features and their interactions. They show that each feature (contrast, orientation, spatial frequency and color) can be decoded from the EEG after ~90ms with some notable differences between features. They further perform interesting analyses regarding interactions and conjunctions, time-generalization and even perceptual similarity. They inspired interesting new questions for me, both on a methodological, and brain-conceptual level. I think their study is well executed, well powered and well written and I thoroughly enjoyed reading it.
The authors provide both data and code, thanks very much for this. The data was incredibly easy to use! I did not perform a direct replication, but used a partial implementation of back2back regression, to check their results for robustness. I could replicate the double peak (for color and contrast, surprisingly not for SF), the lack of orientation decoding and replicated the interactions (relating to the compound analysis here – but as encoding-model style multiplicative interactions). Further details in the analysis are outside the scope of the current peer-review (I ran out of time 😉), but if the author is interested I am happy to share. I did not perform a full replication of the study, thus I cannot claim fully checking for reproducibility.
Thank you, we are happy to hear you found it easy to use th
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git clone https://github.com/Tijl/features-eeg $TMPDIR/code/features-eeg 2>&1 | tail -3; cd $TMPDIR/code/features-eeg && git log -3 --format='%H %ad %s' && git ls-files | head -100
```

```
Cloning into '/tmp/claude-1001/code/features-eeg'...
Updating files:  12% (85/665)
Updating files:  13% (87/665)
Updating files:  14% (94/665)
Updating files:  15% (100/665)
Updating files:  16% (107/665)
Updating files:  17% (114/665)
Updating files:  18% (120/665)
Updating files:  19% (127/665)
Updating files:  20% (133/665)
Updating files:  20% (135/665)
Updating files:  21% (140/665)
Updating files:  22% (147/665)
Updating files:  23% (153/665)
Updating files:  24% (160/665)
Updating files:  25% (167/665)
Updating files:  26% (173/665)
Updating files:  27% (180/665)
Updating files:  28% (187/665)
Updating files:  29% (193/665)
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/features-eeg; cat README.md; cd code; for f in run_preprocessing run_decoding run_decoding_conjunctions run_decoding_interactions; do echo "=== $f"; cat $f.m; done
```

```
# features-eeg

code repository for:

Grootswagers T., Robinson A.K., Shatek S.M., Carlson T.A. (2024). Mapping the Dynamics of Visual Feature Coding: Insights into Perception and Integration. PLoS Computational Biology, 20(1) e1011760 https://doi.org/10.1371/journal.pcbi.1011760

data is publicly available here: https://openneuro.org/datasets/ds004357
=== run_preprocessing
function run_preprocessing(partid)

    %% eeglab
    if ~ismac
        addpath('../CoSMoMVPA/mvpa')
        addpath('../eeglab')
    else
        addpath('~/CoSMoMVPA/mvpa')
        addpath('~/PHD/Matlabtoolboxes/eeglab')
    end
    eeglab
    pop_editoptions('option_savetwofiles', 0);
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/features-eeg/code; for f in stats_decoding stats_decoding_conjunction stats_decoding_interactions bayesfactor_R_wrapper; do echo "=== $f"; cat $f.m; done
```

```
=== stats_decoding
function stats_decoding()

% analyses for individual features in fast features experiment:
% features: orientation, spatial frequency, contrast and colour
% calculate group (N=16) means, se, bayes factors for each feature above chance
% calculate onsets and peaks of decoding using leave-two-participants-out jackknife

if isempty(which('cosmo_wtf'))
    addpath('~/CoSMoMVPA/mvpa')
end

%% stack results
fprintf('Loading data\n')
files = dir('results/sub-*_decoding.mat');
res_cell={};
cc = clock();mm='';
for f=1:length(files)
    fn = sprintf('results/%s',files(f).name);
    load(fn,'res');
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/features-eeg/code; for f in run_make_rdm plot_RSA run_decoding_timegen stats_timegen run_searchlight_decoding; do echo "=== $f"; cat $f.m; done
```

```
=== run_make_rdm
function run_make_rdm(subjectnr)
    
    %%
    if ismac
        if isempty(which('cosmo_wtf'))
            addpath('~/CoSMoMVPA/mvpa')
        end
        nproc = 1;
    else %on HPC
        addpath('../CoSMoMVPA/mvpa');
        % start cluster, give it a unique directory
        % starting a pool can fail when 2 procs are requesting simultaneous
        % thus try again after a second until success
        pool=[];
        while isempty(pool) 
            try
                pc = parcluster('local');
                pc.JobStorageLocation=tempdir;
                pool=parpool(pc);
[... 746 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/features-eeg/code; for f in tabulate_onsets_peaks plot_peaks_interactions plot_decoding_individual plot_timegen plot_searchlight_maps; do echo "=== $f"; cat $f.m; done
```

```
=== tabulate_onsets_peaks
%% tabulate onsets and peaks

durations = {'soa150','soa50'};h=[];
targetlabels = {'ori','sf','color','contrast'};
% combs = combnk(1:16,14); %leave-2-out

allinfo=struct();

%% get onsets and peaks for individual feature decoding
load('results/stats_decoding.mat')

x=0;
for d = 1:2
    for t=1:4
        s = stats.(durations{d}).(targetlabels{t});

        x=x+1;
        allinfo.SOA{x,1} = durations{d};
        allinfo.Condition{x,1} = targetlabels{t};
[... 392 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32d1933c-80bb-4c0a-8273-1698035c00d7/tool-results/b5awlsu8q.txt"
}
```

```
1	
2	We thank the Reviewers for their well-considered feedback. We have made substantial changes to the manuscript to address the comments and believe the manuscript is considerably stronger as a result. Our responses to each of the comments are listed below and changes in the manuscript are highlighted in yellow.
3	
4	Reviewer 1
5	
6	In this study the authors show the time-resolved decoding of four important visual features and their interactions. They show that each feature (contrast, orientation, spatial frequency and color) can be decoded from the EEG after ~90ms with some notable differences between features. They further perform interesting analyses regarding interactions and conjunctions, time-generalization and even perceptual similarity. They inspired interesting new questions for me, both on a methodological, and brain-conceptual level. I think their study is well executed, well powered and well written and I thoroughly enjoyed reading it.
7	The authors provide both data and code, thanks very much for this. The data was incredibly easy to use! I did not perform a direct replication, but used a partial implementation of back2back regression, to check their results for robustness. I could replicate the double peak (for color and contrast, surprisingly not for SF), the lack of orientation decoding and replicated the interactions (relating to the compound analysis here – but as encoding-model style multiplicative interactions). Further details in the analysis are outside the scope of the current peer-review (I ran out of time 😉), but if the author is interested I am happy to share. I did not perform a full replication of the study, thus I cannot claim fully checking for reproducibility.
8	Thank you, we are happy to hear you found it easy to use the data. We found a recent preprint that used the current open data for a new analysis too, and we are glad that the dataset seems useful for studying new research questions (https://doi.org/10.1101/2023.07.09.548296).
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/features-eeg; mkdir -p $TMPDIR/fig; python3 -c "
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
import sys
for n in ['Figure2','Figure4_decoding_interaction_peaksoa150','Figure5_soa150','Figure6','Supp_decoding_interaction_peaksoa50','Supp_conjunction_soa50','Figure_timegen','Figure_individual_decoding','SuppFigure_searchlight_soa150','Supp_interactions_soa150']:
    im=Image.open('figures/%s.png'%n).convert('RGB'); im.thumbnail((1500,1500)); im.save('$TMPDIR/fig/%s.png'%n)
"; ls $TMPDIR/fig; cat eeg_experiment/runexperiment_fastfeatures.py; echo; echo $TMPDIR; curl -sL https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/cosmo_classify_lda.m | head -130
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/features-eeg/code; cat plot_decoding.m | head -230; grep -n "bf\|level" plot_decoding_interactions.m | head -40; head -40 plot_design.m
```

```
%% add paths
addpath('~/Repository/CommonFunctions/matplotlib/')
addpath('~/CoSMoMVPA/mvpa/')
addpath('~/fieldtrip');

ft_defaults;

%% collate searchlight results

res_cell = {};
for s=1:16
    x=load(sprintf('./results/sub-%02i_decoding_searchlight.mat',s));
    res_cell{s} = x.res;
end
res_searchlight = cosmo_fx(cosmo_stack(res_cell),@mean,{'soaduration','targetfeature'});
res_searchlight.sa.d = 1+ (res_searchlight.sa.soaduration>0.1);

%% get layout
layout=cosmo_meeg_find_layout(res_searchlight,'label_threshold',.80);

[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/features-eeg/figures; ls -la *.png; file *.png | cut -c1-140; which convert magick gm ffmpeg vips; python3 -c "import cv2" ; python3 -c "import matplotlib"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/features-eeg/figures/Figure4_decoding_interaction_peaksoa150.png"
}
```

```
Exit code 1
-rw-r--r-- 1 runner runner 1344007 Dec 29 11:46 Figure2.png
-rwxr-xr-x 1 runner runner 3928984 Dec 29 11:46 Figure4_decoding_interaction_peaksoa150.png
-rw-r--r-- 1 runner runner 1293348 Dec 29 11:46 Figure5_soa150.png
-rwxr-xr-x 1 runner runner 1856455 Dec 29 11:46 Figure6.png
-rw-r--r-- 1 runner runner 1087268 Dec 29 11:46 Figure_individual_decoding.png
-rw-r--r-- 1 runner runner  601024 Dec 29 11:46 Figure_timegen.png
-rw-r--r-- 1 runner runner 1484526 Dec 29 11:46 SuppFigure_searchlight_soa150.png
-rw-r--r-- 1 runner runner 1395223 Dec 29 11:46 SuppFigure_searchlight_soa50.png
-rw-r--r-- 1 runner runner 3105236 Dec 29 11:46 Supp_conjlevels_soa150.png
-rw-r--r-- 1 runner runner 2968512 Dec 29 11:46 Supp_conjlevels_soa50.png
-rw-r--r-- 1 runner runner 1168265 Dec 29 11:46 Supp_conjunction_soa50.png
-rw-r--r-- 1 runner runner  558746 Dec 29 11:46 Supp_decoding_interaction_peaksoa50.png
-rw-r--r-- 1 runner runner  995208 Dec 29 11:46 Supp_interactions_soa150.png
-rw-r--r-- 1 runner runner  920771 Dec 29 11:46 Supp_interactions_soa50.png
Figure2.png:                                 PNG image data, 4740 x 5292, 8-bit/color RGB, non-interlaced
Figure4_decoding_interaction_peaksoa150.png: PNG image data, 5993 x 5145, 8-bit/color RGBA, non-interlaced
Figure5_soa150.png:                          PNG image data, 6994 x 5147, 8-bit/color RGB, non-interlaced
Figure6.png:                                 PNG image data, 4787 x 5005, 8-bit/color RGB, non-interlaced
Figure_individual_decoding.png:              PNG image data, 5628 x 4298, 8-bit/color RGB, non-interlaced
[... 17 more lines not kept]
```

Result: no output.

## Prompt

[Image: original 5993x5145, displayed at 2000x1717. Multiply coordinates by 3.00 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/features-eeg/figures/Figure2.png"
}
```

Result: no output.

**Message**

[Image: original 4740x5292, displayed at 1791x2000. Multiply coordinates by 2.65 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/features-eeg/figures/Figure6.png"
}
```

Result: no output.

**Message**

[Image: original 4787x5005, displayed at 1876x1961. Multiply coordinates by 2.55 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/features-eeg/figures/Figure5_soa150.png"
}
```

Result: no output.

**Message**

[Image: original 6994x5147, displayed at 2000x1472. Multiply coordinates by 3.50 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/features-eeg/figures/Figure_individual_decoding.png"
}
```

Result: no output.

**Message**

[Image: original 5628x4298, displayed at 2000x1527. Multiply coordinates by 2.81 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/features-eeg/figures/Supp_decoding_interaction_peaksoa50.png"
}
```

Result: no output.

**Message**

[Image: original 5985x5142, displayed at 2000x1718. Multiply coordinates by 2.99 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/features-eeg/figures/SuppFigure_searchlight_soa150.png"
}
```

Result: no output.

**Message**

[Image: original 6783x3788, displayed at 2000x1117. Multiply coordinates by 3.39 to map to original image.]

**Agent calls Bash**

```bash
cat $TMPDIR/code/features-eeg/code/fdr.m | head -60; tail -45 claims/abramson-2023.yaml; grep -lE "^  data: (elsewhere|with_inputs)" claims/*.yaml | head -4; grep -h -A1 "where:.*[Gg]it[Hh]ub" claims/*.yaml | head; grep -L "^dataset:" claims/*.yaml | wc -l
```

```
function varargout = fdr(varargin)
% Computes the FDR-threshold for a vector of p-values.
%
% Usage:
% [pthr,pcor,padj] = fdr(pvals)
%                    fdr(pval,q)
%                    fdr(pval,q,cV)
%
% Inputs:
% pvals  = Vector of p-values.
% q      = Allowed proportion of false positives (q-value).
%          Default = 0.05.
% cV     = If 0, uses an harmonic sum for c(V). Otherwise uses c(V)=1.
%          Default = 1.
%
% Outputs:
% pthr   = FDR threshold.
% pcor   = FDR corrected p-values.
% padj   = FDR adjusted p-values.
%
[... 100 more lines not kept]
```

**Agent**

The code and figures settle almost everything the claims need, so I'm writing the claims file now.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/gen.py <<'EOF'
import yaml, sys
HEAD='''# Claims for Grootswagers, Robinson, Shatek & Carlson (2024), PLoS Computational Biology, tested on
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
# 66,10,104; 147,38,103; 221,81,58; 252,165,10, each with its complement) and 4 contrasts (0.9, 0.7, 0.5,
# 0.3). Each sequence shows all 256 stimuli once; 80 sequences, 40 at 6.67 Hz (soaduration 0.15 s in the
# code) and 40 at 20 Hz (0.05 s), so 10240 events per rate. In the code the levels are f_ori, f_sf,
# f_color and f_contrast, 0 to 3, in the order given above; "level 1 to 4" below is that order, so
# spatial frequency and contrast fall from level 1 to level 4. Behaviour: 530 other participants, 500
# odd-one-out triplets each.
#
# Method shared by the EEG claims (each criterion names what it adds):
# - Preprocessing (Methods, EEG recording and preprocessing; run_preprocessing.m): 0.1 Hz high pass, then
#   100 Hz low pass, EEGLAB default Hamming windowed sinc FIR, zero phase; downsampled to 250 Hz (the code
#   does this before epoching); epochs from -100 to 600 ms; all events, target events included, no
#   interpolation or artefact rejection. Neither text nor code applies a baseline correction or a new
#   reference. Where a recording has fewer sequences than the event list, the code drops the first ones.
# - Decoding (Methods, Stimulus feature decoding; run_decoding.m): per participant, rate and time point,
#   regularised LDA on all channels, leave-one-sequence-out (40 folds), accuracy over test trials. The
#   Methods do not give the regularisation; the code uses the CoSMoMVPA default, 0.01.
# - Bayes factors (Methods, Statistical inference; stats_decoding.m): one-sample ttestBF of the BayesFactor
#   R package over the 16 participants against chance, Cauchy prior of medium width, alternative limited to
#   effect sizes above 0.5 (the Methods say "small effect sizes to infinity"; the code sets 0.5, by
#   nullInterval=c(-Inf,0.5) and the complementary Bayes factor).
# - Onset (Methods; Table 1): the first of the first three consecutive time points with BF > 10. The code
#   searches the whole epoch from -100 ms. Peak: the time of the highest group mean.
# - Confidence intervals: leave-two-participants-out, 120 subsets. The paper calls them 95%; the code takes
#   the 5th and 95th percentiles of the 120 values. They are recorded as the paper names them.
#
# Tolerance of the times in Table 1: the distance from the value to the further bound of the paper's
# interval, or 4 ms where that is smaller. Many printed intervals have no width, and the paper states a
# temporal resolution of 4 ms, so no time can be known better than one sample.
#
# Where the paper disagrees with itself: (1) the Results say all four features are discriminated from
# "<90ms", while Table 1 gives orientation 92 ms (6.67 Hz) and 96 ms (20 Hz); (2) the Discussion says
# 20 Hz decoding of spatial frequency and contrast lasts from about 100 ms, while Table 1 gives onsets of
# 72 and 80 ms; (3) the Methods centre the orientation window of the interaction analysis on 120 ms, while
# Table 1 gives its 6.67 Hz peak as 124 ms; (4) the Methods say time generalisation used the same decoding
# approach, while run_decoding_timegen.m uses two folds. The claims concerned say how each is handled.
#
# Not made into claims: the 2-dimensional embedding (Figure 6C) and the correlations of conjunction models
# with behaviour (Figure 6B, right), which the text does not interpret; the correlations of neural with
# feature models, named in the Methods with no result reported; the statement that about three stimuli are
# held at once, which is drawn from the durations; and "slightly different patterns of generalisation"
# between features, for which the paper gives no measure.
'''
REPO='GitHub Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c, data_online_triplets/'
T={ # onset667, onset20, peak667, peak20
'orientation':((92,88,92),(96,80,100),(124,124,124),(120,120,120)),
'spatial frequency':((72,68,72),(72,68,80),(112,108,112),(112,112,112)),
'colour':((72,64,80),(80,80,80),(112,108,112),(112,108,112)),
'contrast':((72,72,72),(80,76,84),(96,96,96),(100,96,100)),
'colour x contrast':((88,88,88),(96,96,96),(148,100,148),(100,100,100)),
'SF x contrast':((84,84,84),(88,88,88),(172,92,176),(104,104,104)),
'SF x colour':((80,80,80),(96,84,100),(120,120,124),(124,124,124)),
'orientation x contrast':(None,(128,88,164),(100,96,124),(116,116,328)),
'orientation x colour':(None,None,(168,168,168),(108,80,192)),
'orientation x SF':((104,104,124),(120,100,120),(136,136,184),(112,112,120)),
'behaviour':((80,80,84),(84,80,88),(108,108,108),(112,112,112))}
F=list(T)[:4]; C=list(T)[4:10]
def tab(names,cols):
    ex,st=[],[]
    for c in cols:
        for n in names:
            v=T[n][c]
            if not v: continue
            q=f"{n}, {'onset' if c<2 else 'peak'}, {'6.67 Hz' if c%2==0 else '20 Hz'}"
            ex.append(dict(quantity=q,value=v[0],tolerance=max(4,v[0]-v[1],v[2]-v[0]),unit='ms'))
            st.append(dict(about=q,test='leave-two-participants-out jackknife',
              ci=dict(level=.95,low=v[1],high=v[2],unit='ms'),n='120 leave-two-out subsets of 16 participants'))
    return dict(statistics=st,expected=ex)
L=[]
def c(id,statement,source,criterion,quote=None,inferred=None,**k):
    d=dict(id=id,statement=statement,source=source)
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    for x in('data','where','depends_on','statistics','expected'):
        if x in k:d[x]=k[x]
    d['criterion']=criterion; L.append(d)
R1='Results, Dynamic visual feature coding in the EEG signal, paragraph 1'
R2='Results, Interactions and conjunctions of feature coding, paragraph '
R3='Results, Representations of visual features and their relationship to behaviour, paragraph '
D='Discussion, '
dec='fig2a-features-decodable'; on='table1-feature-onsets'; pk='table1-feature-peaks'
con='fig5b-conjunctions-reliable'; cont='table1-conjunction-onsets'; inte='fig4-colour-contrast-by-sf'
BFN='The paper reports Bayes factors only in the figure.'

c(dec,'Orientation, spatial frequency, colour and contrast can each be decoded from the EEG at both 6.67 Hz and 20 Hz, from early stages of processing (below about 90 ms).',
 R1+'; Figure 2A','Four-class decoding of each feature against chance 0.25, with the shared method in the header (Methods, Stimulus feature decoding and Statistical inference). Decodable means that an onset exists after 0 ms by the paper\'s rule, three consecutive time points with BF > 10. The text says below 90 ms for all four features, but Table 1 gives orientation 92 and 96 ms. The readings of "<90ms" are (a) every onset is below 90 ms; (b) the onsets of spatial frequency, colour and contrast are below 90 ms and that of orientation is within the tolerance of its Table 1 value. Reproduced when all eight feature and rate pairs are decodable and one reading holds; partially reproduced when all eight are decodable and neither reading holds; not reproduced when any pair has no onset.',
 quote='all four features could be discriminated in the neural signal beginning from <90ms, at very early stages of processing')
c(on,'Decoding onsets are 92, 72, 72 and 72 ms for orientation, spatial frequency, colour and contrast at 6.67 Hz, and 96, 72, 80 and 80 ms at 20 Hz.',
 'Table 1, Individual, onset time columns','Onset by the three-consecutive-points rule on the group Bayes factors (Methods, Statistical inference; stats_decoding.m). Reproduced when all eight onsets are within tolerance; partially reproduced when five to seven are; not reproduced otherwise. An onset before 0 ms, which the code\'s search from -100 ms would allow, is reported and counts as outside. The jackknife intervals are shown and do not decide.',
 inferred='Numbers from Table 1; no sentence states them.',depends_on=[dec],**tab(F,(0,1)))
c(pk,'Decoding peaks at 124, 112, 112 and 96 ms for orientation, spatial frequency, colour and contrast at 6.67 Hz, and at 120, 112, 112 and 100 ms at 20 Hz.',
 'Table 1, Individual, peak time columns','Peak is the time of the highest group mean accuracy in the epoch (stats_decoding.m). Reproduced when all eight peaks are within tolerance; partially reproduced when five to seven are; not reproduced otherwise. The jackknife intervals are shown and do not decide.',
 inferred='Numbers from Table 1; no sentence states them.',depends_on=[dec],**tab(F,(2,3)))
c('fig2a-peak-order','Contrast coding peaks earliest, followed by spatial frequency and colour, and then orientation.',
 R1+'; Figure 2A; Table 1','Group peak times as in table1-feature-peaks. Reproduced when, at both rates, the contrast peak is earlier than those of spatial frequency and colour, and both of these are earlier than that of orientation; partially reproduced when this holds at one rate. The order of spatial frequency and colour is not judged, as Table 1 gives them the same time.',
 quote='Contrast information peaked earliest, followed by spatial frequency and colour, and then orientation.',depends_on=[pk])
c('fig2a-orientation-weakest','Orientation coding is lower overall than that of the other features and has a later onset, while still being decodable in parallel with them.',
 R1+'; Figure 2A; Table 1','Reproduced when, at both rates, the peak group mean accuracy of orientation is below that of each other feature, its onset is later than each of theirs, and at least one time point has BF > 10 for all four features. Partially reproduced when the accuracy part holds and the onset part does not, or when all hold at one rate only. The paper gives no test of the difference in accuracy, so the means are compared as in Figure 2A.',
 quote='Orientation coding was lower overall, and that corresponded with a later onset of decoding, but it was still decodable in parallel with the other features.',depends_on=[on])
c('fig2a-onset-overlap','At 6.67 Hz the onset intervals of spatial frequency, colour and contrast are similar, so the coding of these features overlaps in time.',
 R1+'; Figure 2A; Table 1','Onset intervals from the leave-two-participants-out jackknife (Methods, Statistical inference), with the percentiles of stats_decoding.m (5th rounded down and 95th rounded up to a time point). Percentiles 2.5 and 97.5, a central 95% interval, are shown as a variant. "Similar" is read from Table 1, where the intervals share a time point. Reproduced when the three intervals have a time point in common; not reproduced otherwise.',
 quote='95% confidence intervals of the onset times for the 6.67 Hz frequency were similar for spatial frequency, colour and contrast, indicating highly overlapping coding of these features in time',depends_on=[on])
c('fig2a-20hz-later-onset','Onsets of colour and contrast decoding are slightly later at 20 Hz than at 6.67 Hz.',
 R1+'; Table 1','Reproduced when the group onsets of colour and of contrast are both later at 20 Hz than at 6.67 Hz; partially reproduced when one is. Table 1 gives 72 against 80 ms for both. The paper reports no test of the difference.',
 quote='Onset times were slightly later for colour and contrast in the 20Hz condition relative to the 6.67Hz condition',depends_on=[on])
c('fig2a-peaks-same-across-rates','Peak decoding times of each feature are nearly identical at the two presentation rates.',
 R1+'; Table 1','A claim of similarity for which the paper reports no test. "Nearly identical" is read from Table 1, where the largest difference between rates is 4 ms, one time point. Reproduced when the group peak times at the two rates differ by at most 4 ms for all four features; partially reproduced when they do for three; not reproduced otherwise.',
 quote='peak times for decoding of each feature were nearly identical for the two presentation conditions, suggesting that feature processing was not affected by masking',depends_on=[pk])
c('fig2a-higher-accuracy-667','Classification accuracy is numerically higher at 6.67 Hz than at 20 Hz.',
 'Figure 2A legend','A numerical comparison, as the legend says, with no test reported. The readings are (a) the peak group mean accuracy; (b) the group mean accuracy averaged from 0 ms to the end of the epoch. Reproduced when, under one reading, it is higher at 6.67 Hz for all four features; partially reproduced when it is for three.',
 quote='The dynamics of feature coding were very similar regardless of presentation rate, though there was numerically higher classification accuracy for 6.67Hz compared to 20Hz.',depends_on=[dec])
c('fig2a-central-occipital','Central occipital sensors contain the most feature information, both at the peak of decoding and at the second peak.',
 R1+'; Figure 2A head maps; S1 and S2 Figs','Channel searchlight (Methods, Stimulus feature decoding; run_searchlight_decoding.m): for each channel, itself and its 4 nearest neighbours, the same leave-one-sequence-out LDA, accuracy stored at the centre channel, averaged over participants. The code renames O9 and O10 to I1 and I2 to find neighbours. The maps are taken at each feature\'s peak (plot_decoding.m) and at the second peak. The time of the second peak is not given for the maps; it is the highest group mean from 160 to 200 ms (Discussion, The time course of multiple simple features, paragraph 2), and the code\'s map at 180 ms is the variant. The paper does not name the sensors. The readings are (a) channels labelled O, PO, POO, OI or I with z or a number from 1 to 4, with or without h; (b) all channels with those letters. Reproduced when, under one reading, the channel with the highest accuracy is in the set for all four features at both peaks and both rates; partially reproduced when this holds for all four features at the first peak at 6.67 Hz.',
 quote='sensor searchlight analyses showed central occipital sensors contained the most feature information not only at the peak of decoding ( Fig 2A ), but also for the second peak',depends_on=[dec])
c('fig2a-double-peak','Coding of each feature has two peaks, the first at about 90 to 130 ms and a smaller second one at about 160 to 200 ms.',
 D+'The time course of multiple simple features, paragraph 2; Figure 2A','On the group mean accuracy, a feature shows the pattern when it has a local maximum in the first range and one in the second, each range widened by 10% of its bounds (81 to 143 ms and 144 to 220 ms), the second maximum is lower than the first, and the accuracy between them falls below both. The paper gives no test for a peak, so no smoothing or threshold is added. The text does not say which rate is meant. The readings are (a) 6.67 Hz, the rate of the time generalisation maps (Figure 2B) that the sentence compares with; (b) both rates. Reproduced when all four features show the pattern under one reading; partially reproduced when three do.',
 quote='Coding of each feature exhibited a pronounced double-peak response, with the first peak around 90-130ms and a smaller second peak around 160-200ms',depends_on=[dec])
c('fig2b-two-stages','Time generalisation shows two stages of processing per feature, with above-chance generalisation within a stage and below-chance decoding from one stage to the other.',
 R1+'; Figure 2B','A classifier trained at each time point is tested at all time points, at 6.67 Hz. Folds: the Methods say the same approach as the main decoding, so leave-one-sequence-out is the main result; run_decoding_timegen.m uses two folds of sequences, shown as a variant. Bayes factors against 0.25 are two-sided, null interval -0.5 to 0.5 (stats_timegen.m), and Figure 2B shows only points with BF > 10 (plot_decoding.m). The stages are taken as 90 to 130 ms and 160 to 200 ms, the two peaks which the Discussion says correspond to the two stages. The paper does not say how a stage is judged from the map. The readings are (a) accuracy averaged over a block of training and test times, tested across participants with the same Bayes factor; (b) the block mean lies on the expected side of 0.25 and the block holds at least one point on that side with BF > 10. The pattern is above chance in both within-stage blocks and below chance in both between-stage blocks. Reproduced when all four features show it under one reading; partially reproduced when at least two features do, or when all four show it with only one of the two between-stage blocks; not reproduced otherwise.',
 quote='Time generalisation results revealed two pronounced stages of processing per feature ( Fig 2B ), with above-chance generalisation for training and testing on similar time points, and below-chance decoding for generalisation from one stage to the other')
c('fig3-individual-subjects','The feature coding seen in the group is found in each individual participant, with similar temporal dynamics.',
 'Figure 3 and its legend; '+R1,'Per participant and feature, at 6.67 Hz (plot_decoding_individual.m plots this rate). A time point is marked when its accuracy exceeds 95% of the participant\'s baseline accuracies. The baseline is the pre-stimulus period in the legend (main result); the code uses all points up to 50 ms and an FDR threshold (q 0.05) on the share of baseline points at or above the value (variant). The paper gives no count or rule for "highly reliable". A participant is taken to show a feature when three consecutive marked points, the paper\'s own onset rule, lie at least partly within 90 to 130 ms, its range for the first peak. The readings are (a) all 16 participants for all four features; (b) all 16 for spatial frequency, colour and contrast and more than half for orientation, which the paper calls lower overall. Reproduced when one reading holds; partially reproduced when at least 12 of 16 show each of spatial frequency, colour and contrast. These counts are the registry\'s.',
 quote='The individual plots show that feature coding observed at the group level ( Fig 2A ) is highly reliable and replicable at the individual subject level, with similar temporal dynamics overall.')
c('disc-prolonged-decoding','Spatial frequency and contrast can be decoded for prolonged periods, from about 70 to 500 ms at 6.67 Hz and about 100 to 300 ms at 20 Hz.',
 D+'Prolonged feature coding and cascading processes in early visual regions, paragraph 1; Figure 2A','From the group Bayes factors of fig2a-features-decodable. The paper does not say how the ends were read, and Table 1 puts the 20 Hz onsets at 72 and 80 ms, not 100. The readings are (a) the interval runs from the Table 1 onset rule to the last point of the last run of three consecutive points with BF > 10; (b) the same with the last single point with BF > 10; (c) the feature is decodable through the stated range, more than half of its time points having BF > 10. For (a) and (b) the start must be at most 77 ms at 6.67 Hz and at most 110 ms at 20 Hz, and the end 450 to 550 ms and 270 to 330 ms (10%); an earlier start at 20 Hz is accepted because Table 1 reports one. Reproduced when one reading holds for both features at both rates; partially reproduced when one holds for both features at one rate.',
 quote='spatial frequency and contrast could be decoded from ~70–500 ms in the 6.67Hz condition and from ~100–300 in the 20Hz condition',depends_on=[dec])

W='Decoding of each feature within each level of another (Methods, Feature interactions; run_decoding_interactions.m), four classes, leave-one-sequence-out, a quarter of the trials. Per participant, accuracy is averaged over the 20 ms window (5 time points) centred on the time the Methods give (120 ms orientation, 112 ms spatial frequency, 112 ms colour, 96 ms contrast). Pairs of levels are compared by a Bayes factor on the paired differences, two-sided, null interval -0.5 to 0.5, medium prior (stats_decoding_interactions.m); a pair differs when BF > 10 (Figure 4 legend). '
W2='Windows and pairwise Bayes factors as in fig4-colour-contrast-by-sf. '
c(inte,'Colour and contrast decoding decrease as spatial frequency decreases.',R2+'1; Figure 4, rows 3 and 4, SF column',
 W+'At 6.67 Hz. Figure 4 marks all six pairs for colour, and all but levels 1 and 2 for contrast. Reproduced when, for both features, mean accuracy falls from level 1 to level 4 without a rise (levels 1 and 2 of contrast may be in either order, as the figure marks no difference) and the pairs marked in the figure have BF > 10; partially reproduced when, for both, level 4 is lower than level 1 with BF > 10 but the rest does not hold.',
 quote='Notably, colour and contrast decoding decreased as spatial frequency decreased.')
c('fig4-sf-contrast-by-colour','Spatial frequency and contrast decoding depend on the colour of the stimuli, and are higher for the bluer/redder than for the greener/purpler stimuli.',R2+'1; Figure 4, rows 2 and 4, Colour column',
 W2+'At 6.67 Hz. The example stimuli in Figure 4 show which colours are meant: levels 3 and 4 (RGB 221,81,58 and 252,165,10 with their blue complements) are bluer/redder, levels 1 and 2 (66,10,104 and 147,38,103 with their green complements) greener/purpler. Reproduced when, for both features, levels 3 and 4 each have a higher mean than levels 1 and 2 and these pairs have BF > 10, except contrast levels 2 and 4, which the figure does not mark; partially reproduced when, for both features, the mean of levels 3 and 4 is above that of levels 1 and 2 and at least one such pair has BF > 10.',
 quote='spatial frequency and contrast decoding varied considerably depending on the colour of the stimuli, with higher decoding for the bluer/redder versus greener/purpler stimuli')
c('fig4-sf-by-contrast','Spatial frequency decoding varies with contrast and is highest at the highest contrast.',R2+'1; Figure 4, row 2, Contrast column',
 W2+'At 6.67 Hz. Figure 4 marks every pair except levels 1 and 2. Reproduced when level 1 (contrast 0.9) has the highest mean and differs from levels 3 and 4 with BF > 10; partially reproduced when level 1 differs from level 4 with BF > 10 and is higher, but the rest does not hold.',
 quote='Spatial frequency, but not colour, varied by contrast, such that the highest contrast resulted in the highest decoding accuracy.')
c('fig4-colour-not-by-contrast','Colour decoding does not vary with contrast.',R2+'1; Figure 4, row 3, Contrast column; '+D+'Reliable coding of feature interactions, paragraph 1',
 W2+'At 6.67 Hz. A claim of absence, judged on the paper\'s test. Reproduced when none of the six pairs of contrast levels has BF > 10; not reproduced when any has. The Bayes factors and differences are given either way, as BF below 10 is not by itself evidence for the null.',
 quote='contrast coding varied across colour, but colour decoding was not influenced by contrast, a result that indicates a difference in the modulatory role of each feature')
c('fig4-no-orientation-interactions','Decoding of spatial frequency, colour and contrast does not vary consistently with orientation, and orientation decoding does not vary reliably with the levels of the other features.',R2+'1; Figure 4, row 1 and Orientation column',
 W2+'At 6.67 Hz. The orientation window is centred on 120 ms as the Methods and code have it; 124 ms, the Table 1 peak, is a variant. A claim of absence, judged on the paper\'s test. Reproduced when none of the 36 pairs (six feature and level combinations, six pairs each) has BF > 10, as Figure 4 marks none; not reproduced when any has. The number and size of any differences are given.',
 quote='Classification of each feature did not vary consistently as a function of orientation, and orientation coding did not vary reliably across the levels of the other features.')
c('fig4-orientation-above-chance','Orientation decoding is low but above chance within every level of the other features.',R2+'1; Figure 4, top row',
 W2+'At 6.67 Hz, 12 subsets (four levels of three features). The paper reports no test for this sentence. The readings are (a) the mean accuracy in the window is above 0.25, as the bars of Figure 4 show; (b) the group Bayes factor of the window means against 0.25, with the prior of the main decoding, is above 10. Reproduced when one reading holds for all 12; partially reproduced when (a) holds for at least 10. The time-resolved Bayes factors in stats_decoding_interactions.m are computed against 0.5, not the 0.25 the Methods state; 0.25 is used.',
 quote='classification appeared above chance for each subset, showing that orientation information was reliably present in the neural responses despite its low signal')
c('s6-interactions-20hz','The interactions between features show the same trend at 20 Hz as at 6.67 Hz.',R2+'1; S4 to S6 Figs',
 W2+'At 20 Hz the windows are centred on 120, 112, 112 and 100 ms in stats_decoding_interactions.m; the Methods name only 96 ms for contrast, which is a variant. The trend is that of the interactions reported in Figure 4: colour and contrast decoding fall from the highest to the lowest spatial frequency, spatial frequency and contrast decoding are higher for colour levels 3 and 4 than for 1 and 2, and spatial frequency decoding is higher at contrast level 1 than at level 4. Reproduced when all five have the same direction at 20 Hz and the extreme pair of each (levels 1 and 4) has BF > 10; partially reproduced when all five have the same direction only.',
 quote='Although Fig 4 shows only 6.67Hz results, the same trend in results was seen for 20Hz presentation')

c(con,'Conjunctions of colour and contrast, spatial frequency and contrast, spatial frequency and colour, and orientation and spatial frequency are reliably decoded at 6.67 Hz.',R2+'3; Figure 5B',
 'Conjunction decoding (Methods, Feature conjunctions; run_decoding_conjunctions.m): for a pair of features, two levels of each; class 1 holds the stimuli with levels a/c and b/d, class 2 those with b/c and a/d, over all levels of the other two features. LDA, leave-one-sequence-out (from the code, the Methods do not say). Accuracy is averaged over the 36 level combinations per participant and compared with 0.5 by the Bayes factor of the main decoding (stats_decoding_conjunction.m). Reliable means that an onset exists after 0 ms, three consecutive points with BF > 10. Reproduced when all four conjunctions are reliable; partially reproduced when two or three are.',
 quote='These analyses showed reliable decoding for colour × contrast, spatial frequency × contrast, spatial frequency × colour and orientation × spatial frequency, reflecting specific neural processes for binding of these feature combinations.')
c('fig5b-orientation-conjunctions-absent','Conjunctions of orientation with contrast and with colour are not reliably decoded above chance for any prolonged time at 6.67 Hz.',R2+'3; Figure 5B; Table 1',
 'Decoding and Bayes factors as in fig5b-conjunctions-reliable. A claim of absence, judged on the paper\'s test: "prolonged" is its onset rule, three consecutive points with BF > 10, for which Table 1 gives no value. Reproduced when neither conjunction has such a run after 0 ms at 6.67 Hz; not reproduced when either has. The number of single points with BF > 10 and the points after 90 ms with BF between 0.1 and 10, which the paper calls uncertain evidence, are reported.',
 quote='Orientation × contrast, and orientation × colour did not show reliable above-chance decoding for any prolonged amount of time')
c(cont,'Conjunction decoding begins at 88 ms (colour x contrast), 84 ms (SF x contrast), 80 ms (SF x colour) and 104 ms (orientation x SF) at 6.67 Hz, and at 96, 88, 96 and 120 ms at 20 Hz, where orientation x contrast has an onset at 128 ms.',
 'Table 1, Interactions, onset time columns','Onsets by the rule of table1-feature-onsets on the Bayes factors of fig5b-conjunctions-reliable (stats_decoding_conjunction.m). Orientation x colour has no onset at either rate and orientation x contrast none at 6.67 Hz. Reproduced when all nine onsets are within tolerance and the three empty cells have no onset; partially reproduced when at least seven of the twelve cells agree; not reproduced otherwise.',
 inferred='Numbers from Table 1; no sentence states them.',depends_on=[con],**tab(C,(0,1)))
c('table1-conjunction-peaks','Conjunction decoding peaks at 148, 172, 120, 100, 168 and 136 ms at 6.67 Hz and at 100, 104, 124, 116, 108 and 112 ms at 20 Hz (colour x contrast, SF x contrast, SF x colour, orientation x contrast, orientation x colour, orientation x SF).',
 'Table 1, Interactions, peak time columns','Peak is the time of the highest group mean accuracy (stats_decoding_conjunction.m). Some intervals are wide and the tolerances with them. The two conjunctions without a reliable onset (orientation with contrast and with colour) are compared but do not decide, as their peak is the maximum of a curve the paper does not call reliable. Reproduced when the eight peaks of the other four conjunctions are within tolerance; partially reproduced when five to seven are; not reproduced otherwise.',
 inferred='Numbers from Table 1; no sentence states them.',depends_on=[con],**tab(C,(2,3)))
c('fig5b-onset-progression','Conjunction coding begins in the order SF x colour, SF x contrast, colour x contrast, orientation x SF.',R2+'3; Figure 5B; Table 1',
 'Group onsets at 6.67 Hz from table1-conjunction-onsets. Reproduced when the four onsets are in strictly increasing order; partially reproduced when SF x colour is earliest or tied for it and orientation x SF is latest. The share of the 120 jackknife subsets that keep the order is reported, as "reliable" is not defined.',
 quote='There was a reliable progression in interaction coding onset, with the earliest coding for SF × colour, then SF × contrast then colour × contrast and finally orientation × SF.',depends_on=[cont])
c('fig5b-conjunction-onset-later','Each conjunction is coded later than both of its individual features, by at least 8 ms.',R2+'3; Figure 5B; Table 1',
 'At 6.67 Hz, for the four reliable conjunctions, the group onset minus the later of the onsets of its two features. Reproduced when the difference is at least 8 ms for all four; partially reproduced when it is above 0 for all four, or at least 8 ms for three.',
 quote='these onset times were later than coding of their respective individual features, indicating that feature binding was a subsequent stage of processing after individual feature coding, at least 8ms later',depends_on=[on,cont])
c('fig5b-sf-colour-peak-later','The conjunction of spatial frequency and colour peaks at least 8 ms later than either feature alone.',R2+'3; Figure 5B; Table 1',
 'At 6.67 Hz, the group peak time of SF x colour minus the later of the peak times of spatial frequency and colour. Reproduced when it is at least 8 ms; partially reproduced when it is 4 ms, one time point; not reproduced otherwise.',
 quote='it was particularly evident for colour × SF that the peak occurred at least 8ms later than the peak of information for each feature alone',depends_on=[pk,'table1-conjunction-peaks'])
c('disc-conjunction-shorter','Conjunction coding lasts for a shorter time than individual feature coding, which is maintained while conjunctions are coded.',D+'Separable neural processes for conjunction coding, paragraph 2; Figures 2A and 5B',
 'At 6.67 Hz, for the four reliable conjunctions against their two features. The paper does not say how duration was measured. The readings are (a) the number of time points after 0 ms with BF > 10; (b) the time from the onset to the last point of the last run of three consecutive points with BF > 10. Maintained means that both features have BF > 10 at more than half of the points with BF > 10 for the conjunction (the paper gives no threshold). Reproduced when, under one reading, each conjunction is shorter than both of its features and both features are maintained; partially reproduced when one of the two parts holds for all four.',
 quote='Conjunction coding was shorter than that for individual features, which could signify a transitory phase to processing conjunctions of more than two features. Crucially, individual feature coding was maintained during conjunction coding',depends_on=[dec,con])

c('methods-models-orthogonal','The four feature models are orthogonal, with r = -.008 (p = .171) between orientation and each other model and r = -.007 (p = .189) between the others.','Methods, Representational similarity analysis, paragraph 1; Figure 6A',
 'Models over the 32640 pairs of the 256 stimuli: difference in level for spatial frequency, colour and contrast (0 to 3), circular distance for orientation (0 to 2), as the Methods define them. Spearman correlation between models (Methods; plot_RSA.m). They follow from the stimulus design alone. Tolerance is 10%. Reproduced when all six correlations are within tolerance and none has p < 0.05; partially reproduced when none has p < 0.05 but a value is outside.',
 quote='each of the four feature models were orthogonal (orientation versus other models r = -.008, p = .171; the others r = -.007, p = .189)',
 statistics=[dict(about='orientation model against each other model',test='Spearman correlation',statistic='r = -.008',p=.171,n='32640 stimulus pairs'),dict(about='other pairs of models',test='Spearman correlation',statistic='r = -.007',p=.189,n='32640 stimulus pairs')],
 expected=[dict(quantity='correlation of the orientation model with each other model',value=-.008,tolerance=.0008),dict(quantity='correlation between the other models',value=-.007,tolerance=.0007)])
rs=[('spatial frequency',.567),('colour',.497),('contrast',.118),('orientation',.054)]
BR='Behavioural dissimilarity (Methods, Online behavioural experiment; plot_RSA.m): for each pair, 1 minus the number of trials with the pair shown together and neither chosen as odd one out, over all trials with the pair. '
c('fig6b-behaviour-feature-models','Perceptual dissimilarity correlates with the models of all four features, strongly for spatial frequency (r = .567) and colour (r = .497), and less for contrast (r = .118) and orientation (r = .054).',R3+'2; Figure 6B',
 BR+'Spearman correlation with each feature model over the 32640 pairs. The triplet data are in the paper\'s code repository; the paper does not say that the EEG dataset holds them. Tolerance is 10%. Reproduced when all four correlations are within tolerance, positive and with p < .001; partially reproduced when all are positive with p < .001 and in the same order but a value is outside.',
 quote='There were particularly high correlations between behaviour and models of spatial frequency ( r = .567, p < .001) and colour ( r = .497, p < .001). Lower, but still reliable correlations were observed between behaviour and contrast, ( r = .118, p < .001), and behaviour and orientation, ( r = .054, p < .001)',
 data='elsewhere',where=REPO,
 statistics=[dict(about='behaviour against the %s model'%n,test='Spearman correlation',statistic='r = '+('%.3f'%r)[1:],p=.001,p_relation='<',n='32640 stimulus pairs; 530 participants, 265,000 judgements') for n,r in rs],
 expected=[dict(quantity='correlation of behaviour with the %s model'%n,value=r,tolerance=round(r*.1,4)) for n,r in rs])
c('fig6d-neural-behaviour-timing','Neural dissimilarity correlates with perceptual dissimilarity from very early stages, with onset at 80 ms and peak at 108 ms at 6.67 Hz, and the same trend at 20 Hz (84 and 112 ms).',R3+'2; Figure 6D; Table 1, Behaviour',
 'Neural dissimilarity is the accuracy of pairwise LDA decoding of all 32640 stimulus pairs, per participant, rate and time point (Methods, Representational similarity analysis). The Methods do not give the folds; run_make_rdm.m uses two, odd and even sequence numbers, each trained on the other, and averages them. '+BR+'The behavioural data come from the paper\'s repository (data_online_triplets/). Spearman correlation over the pairs per participant, Bayes factors against 0 with the prior of the main decoding, onset and peak as in Table 1 (plot_RSA.m). Reproduced when all four times are within tolerance; partially reproduced when both rates have an onset below 100 ms but a time is outside. The bound of 100 ms for "very early" is the registry\'s.',
 quote='There were high correlations between neural and perceptual similarity from very early stages of processing (onset = 80ms), indicating that early visual responses, rather than purely high-level representations, were relevant for behaviour. The same trend was observed for the 6.67 Hz and 20 Hz presentation rates.',
 data='with_inputs',**tab(['behaviour'],(0,1,2,3)))
c('fig6d-neural-behaviour-sustained','The correlation between neural and perceptual dissimilarity remains for hundreds of milliseconds.',R3+'2; Figure 6D',
 'Correlations and Bayes factors as in fig6d-neural-behaviour-timing. The time from the onset to the last point of the last run of three consecutive points with BF > 10. "Hundreds of milliseconds" is taken as at least 200 ms. The text does not say which rate is meant. The readings are (a) 6.67 Hz, the rate of the 80 ms onset the paragraph quotes; (b) both rates. Reproduced when the duration is at least 200 ms under one reading; not reproduced otherwise. Both durations are reported.',
 quote='the neural-perceptual correlation remained for hundreds of milliseconds, suggesting that prolonged neural feature representations are useful and important for perception',
 data='with_inputs',depends_on=['fig6d-neural-behaviour-timing'])
doc=dict(schema_version=2,paper='doi:10.1371/journal.pcbi.1011760',claims=L)
class Dm(yaml.SafeDumper):
    def ignore_aliases(self,x):return True
    def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,indentless)
s=HEAD+yaml.dump(doc,Dumper=Dm,sort_keys=False,allow_unicode=True,width=98)
open('claims/grootswagers-2024.yaml','w').write(s)
print(len(L),sum('quote' in x for x in L),sum('statistics' in x for x in L),sum('expected' in x for x in L),sum('criterion' in x for x in L))
ids={x['id'] for x in L}; assert all(d in ids for x in L for d in x.get('depends_on',[]))
q=''.join(x.get('quote','') for x in L)
print('dash',s.count('—'),'rather outside quotes',s.lower().replace(q.lower(),'').count('rather'),q.count('rather'))
EOF
python3 $TMPDIR/w/gen.py; python3 tools/claims_check.py claims/grootswagers-2024.yaml paper/10.1371-journal.pcbi.1011760.txt; grep -n "rather\|: >\|^    [a-z]*: '" claims/grootswagers-2024.yaml; sed -n 75,125p claims/grootswagers-2024.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

One quote contains the banned word, so I'm cutting it with an ellipsis and re-checking.

**Agent calls Bash**

```bash
sed -i 's/early visual responses, rather than purely high-level representations, were relevant/early visual responses ... were relevant/' $TMPDIR/w/gen.py && python3 $TMPDIR/w/gen.py && python3 tools/claims_check.py claims/grootswagers-2024.yaml paper/10.1371-journal.pcbi.1011760.txt; grep -nic "rather" claims/grootswagers-2024.yaml; grep -nE "^  [a-z]+: ['\"]" claims/grootswagers-2024.yaml; tail -75 claims/grootswagers-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/grootswagers-2024.yaml` with 33 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- **Paper:** the version of record from PubMed Central (PMC10798643), covering the main text, Methods, Table 1 and all legends.
- **Supplement:** only the captions of S1 to S8 Figs are in the text. The two supplied `.docx` files are the reviewers' comments and the authors' response.
- **Code:** `Tijl/features-eeg` at commit `dfc05dc`, plus the LDA classifier source in the CoSMoMVPA toolbox. I viewed five main figures and two supplementary ones as image files in that repository. I did not open its `results/` files or the dataset.

**Counts**

| Claims with | Number |
|---|---|
| Quote | 29 |
| `inferred` note (Table 1 numbers only) | 4 |
| Statistics | 7 |
| Expected values | 7 |
| Criterion | 33 |

- **Data used:** the behaviour-only claim is `elsewhere`, because the triplet data are in the GitHub repository. The two claims linking EEG to behaviour are `with_inputs`.
- **Tolerances for Table 1 times:** I used the further bound of the paper's interval, with a 4 ms minimum. Many printed intervals have zero width, and 4 ms is the stated time resolution.

**Open details with readings named**
- **Onset "<90ms":** all four features, or all but orientation. Table 1 gives orientation 92 and 96 ms.
- **Higher accuracy at 6.67 Hz:** at the peak, or averaged over the epoch.
- **"Central occipital" sensors:** a narrow or a broad set of channel labels.
- **Double peak and sustained EEG–behaviour correlation:** 6.67 Hz only, or both rates.
- **Two stages in time generalisation:** a block-mean test, or the block mean's sign plus at least one point with BF > 10.
- **Individual participants:** all four features in all 16, or a majority for orientation.
- **How long decoding lasts:** three readings for single features, two for conjunctions.
- **Orientation above chance in every subset:** by the means, or by Bayes factor.

Some cut-offs have no source in the paper, such as participant counts, "more than half" of time points, 100 ms for "very early" and most partial-reproduction limits. Only some are labelled in the file as the registry's, so the second reader should check them.

**Settled from the code where the Methods are silent**
- LDA regularisation is 0.01.
- The Bayes factor null interval ends at an effect size of 0.5.
- Neural dissimilarity uses two folds, odd and even sequences.
- Conjunction decoding leaves one sequence out.

**Where the paper and code disagree**
- **Time generalisation:** the code uses two folds, but the Methods imply leave-one-sequence-out. The Methods are followed and the code is a variant.
- **Confidence intervals:** the "95%" intervals are the 5th and 95th percentiles in the code.
- **Interaction time courses:** the code tests them against 0.5, not the stated chance level of 0.25. The claim uses 0.25.

**Missing from the paper**
- The S1 to S8 image files were not supplied. I did not view S2, S3, S4, S5, S7 or S8.
- The Methods mention correlations between neural and feature models but report no result, so there is no claim for them.

## End of run

37 turns, 4 minutes, $2.14 at API prices, result: success.
