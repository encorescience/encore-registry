# rouy-2023 · claims · run 53145020031

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; wc claims/fouke-2025.yaml docs/protocol.md; grep -rl "ds004367\|ds004368" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 400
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
[... 380 more lines not kept]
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
ls -la paper; cat papers/datasets/rouy-2023.yaml papers/match/openneuro-ds00436[78].yaml; ls -t claims | head -3; grep -l "^datasets\|  datasets:" claims/*.yaml | head
```

```
total 220
drwxr-xr-x  2 runner runner   4096 Jan  1 13:59 .
drwxr-xr-x 20 runner runner   4096 Jan  1 13:59 ..
-rw-r--r--  1 runner runner 148510 Jan  1 13:59 10.1038-s41537-023-00333-4.supp-41537_2023_333_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner  64036 Jan  1 13:59 10.1038-s41537-023-00333-4.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41537-023-00333-4
title: Preserved electrophysiological markers of confidence in schizophrenia spectrum disorder
datasets:
- archive: openneuro
  id: ds004367
  relation: primary
- archive: openneuro
  id: ds004368
  relation: primary
# Whether each paper OpenNeuro:ds004367 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 32000 paper/10.1038-s41537-023-00333-4.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +32001 paper/10.1038-s41537-023-00333-4.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41537-023-00333-4.txt",
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41537-023-00333-4.txt",
 "offset": 151
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41537-023-00333-4.supp-41537_2023_333_MOESM1_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && GIT_LFS_SKIP_SMUDGE=1 git clone --filter=blob:none --no-checkout https://gitlab.com/nfaivre/meta_scz_public.git 2>&1 | tail -3; cd meta_scz_public && git log -3 --format='%H %ad %s' && git ls-tree -r -l --full-tree HEAD --name-only | head -150
```

```
Cloning into 'meta_scz_public'...
95875fbd41e4dad87f81d3ec4117be6ba7ff1b48 Tue Feb 21 15:07:15 2023 +0000 Update README.md
0aa58e4722744558f07352c32ff744c93d8264f3 Tue Feb 21 15:58:29 2023 +0100 sharing scripts and data before publication
4abad6f3ae7bf0c268955a807813f9372e1cb1ae Wed Oct 19 11:22:56 2022 +0200 Merge branch 'master' of gitlab.com:nfaivre/meta_scz_public
error: options '--name-only' and '-l' cannot be used together
Shell cwd was reset to
```

**Agent**

The code repository also holds data, so I'll list names only and open scripts only.

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public && git ls-tree -r --name-only HEAD | wc -l; git ls-tree -r --name-only HEAD | sed 's/[0-9]\{2,\}/N/g' | sort | uniq -c | sort -k2 | head -200
```

```
155
      1 .gitignore
      1 Preregistration_final.docx
      1 README.md
      1 behav/.ipynb_checkpoints/Untitled-checkpoint.ipynb
      1 behav/.ipynb_checkpoints/analysis_master-checkpoint.Rmd
      1 behav/.ipynb_checkpoints/behav-checkpoint.Rproj
      1 behav/Untitled.ipynb
      1 behav/analysis_master.Rmd
      1 behav/behav.Rproj
      1 behav/functions/Bayes_metad_group_R.txt
      1 behav/functions/Function_metad_group.R
      1 behav/functions/computeROC.R
      1 behav/functions/loadlibs.R
      1 behav/functions/robust_correlation.stan
      1 behav/functions/sdt.R
      1 behav/subscripts/loaddata.R
      1 behav/subscripts/metaperf.R
      1 behav/subscripts/mouselock.R
      1 behav/subscripts/plot_racemodel.R
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -60; sed -n 1,200p claims/arbabi-2023.yaml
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

[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public && git checkout -q HEAD -- README.md data/readme eeg/readme.txt eeg/analysis/eeg_master.R eeg/analysis/functions eeg/preprocessing behav/analysis_master.Rmd behav/subscripts behav/functions Preregistration_final.docx; cat README.md data/readme eeg/readme.txt eeg/analysis/eeg_master.R; cd eeg/analysis/functions; wc -l *; cat curate_data.R load_data.R myload_set.R house_keeping.R do_analyses.R functions.R
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/eeg/analysis/functions; cat analysis_type1.R analysis_type1_cluster.R analysis_type1_cluster_bayesian.R analysis_confcorrect_cluster.R analysis_confidence_fullmodel_bayesian.R analysis_rt_cluster.R load_analysis.R
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/; wc -l behav/analysis_master.Rmd behav/subscripts/* ; cat behav/subscripts/loaddata.R behav/subscripts/metaperf.R behav/subscripts/mouselock.R
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/; sed -n 1,420p behav/analysis_master.Rmd
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/; wc -l eeg/preprocessing/preprocessing.m; cat eeg/preprocessing/preprocessing.m | head -480
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/; cat eeg/preprocessing/functions/recompute_movonset.m eeg/preprocessing/functions/time_freq_confidence.m; python3 -c "
import zipfile,re
x=zipfile.ZipFile('Preregistration_final.docx').read('word/document.xml').decode()
print(re.sub('<[^>]+>','',x.replace('</w:p>','\n')))"
```

```
<persisted-output>
Output too large (46.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/406e5cf0-92ea-4199-992f-b321d3930fcc/tool-results/by0p4ciry.txt

Preview (first 2KB):
Data and analysis files corresponding to the two following articles: 

+ Faivre, N.*, Roger, M.*, Pereira, M., de Gardelle, V., Vergnaud, JC., Passerieux, C., and Roux, P. (2020). Confidence in perceptual decision-making is preserved in schizophrenia. Journal of Psychiatry and Neuroscience, doi: 10.1503/jpn.200022 

+ Rouy, M., Roger, M., Goueytes, D., Pereira, M., Roux, P., and Faivre, N. (2023). Preserved electrophysiological markers of confidence in schizophrenia spectrum disorder. Schizophrenia, doi: 10.1038/s41537-023-00333-4

Comparison of metacognitive performance between individuals with schizophrenia and matched controls during visual motion discrimination task.  

Preregistration was submitted to https://osf.io/84wqp but the link was erased accidentally. The same file can be found on this repository (./Preregitration_final.docx) or is available here: https://clinicaltrials.gov/show/NCT03140475

**Content** 

data: where behavioral and eeg anonymized data are donwloaded and models are saved

figures: where final figures are saved

[... 16 more lines not kept]
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/406e5cf0-92ea-4199-992f-b321d3930fcc/tool-results/b4ym5jglm.txt

Preview (first 2KB):
cluster <- new_cluster(ncores)
cluster_library(cluster, c('afex','purrr','dplyr'))
gc()

if (do_lmer_type1){
  chans=unique(a$chan);
  times = unique(a$time[a$time<1 & a$time>-0.2]);
  allres=c()
  
  for (c in 1:length(times)) { #
    print(paste('fitting timepoint = ', times[c], 'ms', sep=''))
    allres[[c]] = a %>% 
      filter (time == times[c], com == 0) %>% 
      dplyr::select(amp_bl,cor,cond,suj,chan) %>%
      nest(-chan) %>%
      mutate(lme_out = map(data, ~mixed(amp_bl ~ cor*cond + (1|suj), data = .,method='S',progress=F))) %>%
[... 32 more lines not kept]
```

```
576 behav/analysis_master.Rmd
   41 behav/subscripts/loaddata.R
   48 behav/subscripts/metaperf.R
  184 behav/subscripts/mouselock.R
   66 behav/subscripts/plot_racemodel.R
  310 behav/subscripts/quest_analysis.R
 1225 total
# loop over folds and append to a
folds = list.files(path=here::here('..','..','data'),pattern = 'data_', recursive = TRUE)
folds = folds[c(grep('controls_CES/data/main/',folds),grep('patients_Versailles/data/main',folds))]

a=list() # create empty data frame
for (f in 1:length(folds)) {
  tmp   = readMat(here::here('..','..','data',folds[f]))
  X     = c(); Y = c() # place holds for the mouse
  dat   = tmp$P[,,1] # contains all P
  stim  = dat$rdk[,,1] # contains rdk info
  vas   = dat$VAS[,,1] # contains confidence info
  # prepare list with mouse coordinates
  c=1
[... 261 more lines not kept]
```

````
---
title: "Confidence in perceptual decision-making is preserved in schizophrenia"
output:
  html_document:
    theme: united
    toc: yes
    toc_float: yes
  pdf_document:
    toc: yes
---

Analyze behavioral and mousetracking data from scz patients and controls  
See: https://gitlab.com/nfaivre/meta_scz_public.git

# R setup
(not shown here)
```{r setup, warning=F, message=F, include=FALSE}
rm(list = ls(all = TRUE))
library(plyr); library(here)
# clear workspace
[... 401 more lines not kept]
````

```
279 eeg/preprocessing/preprocessing.m
clear;
close all;

isub      = 1; % choose participant number to analyse
% doplot    = 0; % plot raw data
dorunica  = 1; % run ica

root = 'C:\Users\Martin\Documents\GitHub\meta_scz_public\eeg';
addpath(genpath([root filesep 'preprocessing' filesep 'functions']));

% load eeglab
addpath('C:[removed: a home directory path]/Desktop/Setup/eeglab2021.0')
addpath('C:[removed: a home directory path]/Desktop/Setup/eeglab2021.0/gtecimport')
icatype = 'runica'; % ICA type

eegroot =    'C:[removed: a home directory path]/Documents/GitHub/meta_scz_public/data/eeg';
behavroot = ['C:[removed: a home directory path]/Documents/GitHub/meta_scz_public/data/eeg/behav/'];
file_badChans = [eegroot filesep 'meta_scz_badchannels.xlsx'];

[... 262 more lines not kept]
```

```
<persisted-output>
Output too large (57.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/406e5cf0-92ea-4199-992f-b321d3930fcc/tool-results/bh4j4wgdu.txt

Preview (first 2KB):
function P = recompute_movonset(P, screen)

dt = 1/60; % mouse sampling frequency in Hz
sgwin = 3; % filter width

[b,g] = sgolay(2,sgwin*2+1);

velthr = 0.2; % velocity threshold to detect movement onset

[nb,nt] = size(P.stimonset);

% set the starting threshold on vertical position at 25% of full distance
ythr = P.design.initclick(2)-1/4*(P.design.initclick(2)-P.design.resprectL(4));

method = 'sgolay';
%% loop through blocs and trials
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/; cat data/readme eeg/readme.txt eeg/analysis/eeg_master.R | head -c 14000; cd eeg/analysis/functions; wc -l *
```

```
Anomyzed behavioral data can be downloaded here: https://mycore.core-cloud.net/index.php/s/YcgRnhmR84tzkzx/download and placed in~meta_scz_public/data/behav/

Anomyzed EEG data can be downloaded here: https://openneuro.org/datasets/ds004368/versions/1.0.2 and placed in ~meta_scz_public/data/eeg/

The behavioral data corresponding to the EEG recordings can be downloaded here: https://mycore.core-cloud.net/index.php/s/7qktTRbOtXd6UhH and be placed in ~meta_scz_public/data/eeg/behav/This folder contains the preprocessing and analysis scripts corresponding to the following article: 
Preserved electrophysiological markers of confidence in schizophrenia spectrum disorder
Martin Rouy, Matthieu Roger, Dorian Goueytes, Michael Pereira, Paul Roux, and Nathan Faivre

Article DOI: 10.1038/s41537-023-00333-4

Preprocessing is done under Matlab (eeglab) with preprocessing.m
Preprocessed data can be found here: https://openneuro.org/datasets/ds004368/versions/1.0.2

Statistical analyses of preprocessed data is done under R using analysis/eeg.Rproj

For any request please contact Martin Rouy or Nathan Faivre ([removed: an e-mail address])
rm(list=ls(all = TRUE))
library(here)

#### Source functions
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/eeg/analysis/functions; cat curate_data.R load_data.R myload_set.R house_keeping.R | head -c 29000
```

```
if (do_curate){
  ## LOAD DATA
  source(here::here('functions','load_data.R'))
  
  ###################   CURATE DATA   ####################
  a <- a %>% filter(rm_trial == 0, !is.na(amp)) %>% select(-rm_trial)
  
  ## baseline correction 1 (standard for most analyses)
  a <- left_join(a, a %>%
                   filter(time >= -0.7 & time <= -0.2) %>% 
                   group_by(chan, suj) %>% 
                   summarise(baseline = mean(amp))) 
  a$amp_bl <- a$amp - a$baseline
  a = a %>% select(-baseline)
  
  ## baseline correction 2 (relevant for the exploration of evidence accumulation pattern)
  a <- left_join(a, a %>%
                   filter(time >= -1 & time <= -0.5) %>%
                   group_by(chan, suj) %>%
                   summarise(baseline_ea = mean(amp)))
[... 609 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/eeg/analysis/functions; sed -n 45,400p analysis_type1_cluster.R; echo =======CONFBAYES; cat analysis_type1_cluster_bayesian.R | head -c 14000
```

```
tmp = widestats %>% gather(peffect,ps,names(ps)) 
  longstats$ps = tmp$ps
  longstats = longstats %>% mutate(win = floor(time*10)/10)
  longstats = longstats %>% group_by(effect) %>%
    mutate(psfdr = p.adjust (ps, method='fdr')) # add fdr correction to longstats
  
  p.cor = longstats %>% filter(is.element(effect,c('Finter','Fmain'))) %>%
    ggplot(aes(x=time,y=log(psfdr),color=effect)) + geom_line() +
    geom_hline(yintercept = c(log(0.05),log(0.01),log(0.001)),linetype = 'dashed',alpha=0.5)+
    geom_vline(xintercept = 0,alpha=.2)+
    scale_y_continuous(breaks = c(0, -1 , log(0.05), log(0.01), log(0.001)),
                       labels = c("0", "-1", "log(0.05)", "log(0.01)", "log(0.001)"))+
    labs(subtitle ='log(p) vs. time per channel')+
    theme(legend.position = "bottom")
  
  corerp = a %>%
    filter (chan %in% chans, com == 0) %>% 
    group_by(suj) %>%
    # filter(amp_bl < 0.95 * max_amp) %>%
    group_by(cor,cond, suj,time) %>% 
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/eeg/analysis/functions; head -c 9000 analysis_type1_cluster.R; echo; echo =====CONF; head -c 14000 analysis_confcorrect_cluster.R
```

```
cluster <- new_cluster(ncores)
cluster_library(cluster, c('afex','purrr','dplyr'))
gc()

if (do_lmer_type1_cluster){
  analysis = "type1"
  source(here::here('functions','load_analysis.R'))
  if(effect == "main"){
    chans = electrodes_main
  } else {
    chans = electrodes_inter
  }
  analysis = "type1_cluster"
  times = unique(a$time[a$time<=1 & a$time>=-0.2]);
  allres=c()
  
  for (c in 1:length(times)) { #
    print(paste('fitting timepoint = ', times[c], 'ms', sep=''))
    allres[[c]] = a %>% 
      filter (time == times[c], 
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/eeg/analysis/functions; head -c 15000 analysis_confidence_fullmodel_bayesian.R; echo; echo =====RT; head -c 13000 analysis_rt_cluster.R
```

```
cluster <- new_cluster(ncores)
cluster_library(cluster, c('afex','purrr','dplyr'))

if (do_bayesian_confidence_fullmodel){
  analysis = "confcorrect"
  source(here::here('functions','load_analysis.R'))
  chans = electrodes_main;
  
  sequential = 0
  mean = -.5
  sd = 1
  
  # get_prior(amp ~ zconf*cond*zrt + (1|suj/chan),
  #           data = a, family = "gaussian")

  # Hypothesis Testing
  hconf = c("zconf" = "zconf > 0",
            "cond" = "condp = 0",
            "zconf*cond" = "zconf:condp = 0",
            "zrt" = "zrt < 0",
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/; sed -n 20,220p eeg/preprocessing/functions/time_freq_confidence.m | head -c 10000; diff eeg/preprocessing/functions/time_freq_confidence.m eeg/preprocessing/functions/time_freq_accuracy.m | head -80; cat eeg/preprocessing/functions/extract_chmind.m | head -120
```

```
group = 'controls';
        end
        eegrootproc =  ['C:[removed: a home directory path]/Documents/GitHub/meta_scz/data/eeg/procdata/movelocked/' group] ;
        cd([eegrootproc]);
        % list all subjects
        allSubs = dir ([eegroot 'rawdata/' group '/R*']);

        %% define subject
        sub_patients = [1,2,4:11,14,17:19];
        sub_controls = [1:3,5:15,18:22];
        
        if group == "patients"
            subs = sub_patients;
        else
            subs = sub_controls;
        end
        len = length(subs);

        % Loop on participants
        count = 1;
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/; python3 -c "
import zipfile,re
x=zipfile.ZipFile('Preregistration_final.docx').read('word/document.xml').decode()
t=re.sub('<[^>]+>','',x.replace('</w:p>','\n'))
i=[m.start() for m in re.finditer('(?i)analys|exclu|ERN|bayes',t)]
print(len(t)); print(t[-22000:])"
```

```
48896
fference suggest that a 7-point improvement in the PSP may be clinically meaningful in a clinical trial setting. Initial reliability and validity assessments suggest the PSP may be a useful measure of social functioning in patients with stable schizophrenia.","DOI":"10.1016/j.psychres.2007.11.012","ISSN":"0165-1781","note":"PMID: 18848731","journalAbbreviation":"Psychiatry Res","language":"eng","author":[{"family":"Nasrallah","given":"Henry"},{"family":"Morosini","given":"Pierluigi"},{"family":"Gagnon","given":"Dennis D."}],"issued":{"date-parts":[["2008",11,30]]},"PMID":"18848731"}}],"schema":"https://github.com/citation-style-language/schema/raw/master/csl-citation.json"} 9) for social functioning. 

We will use a Spearman rank-order correlation test with false discovery rate to correct for multiple comparisons.
Analyses of mouse trajectories: geometric features of mouse trajectories  (e.g., motion entropy on the x-axis) will be quantified using the EMOT ADDIN ZOTERO_ITEM CSL_CITATION {"citationID":"sahf99gqc","properties":{"formattedCitation":"{\\rtf \\super 10\\nosupersub{}}","plainCitation":"10"},"citationItems":[{"id":1132,"uris":["http://zotero.org/users/1804431/items/NK7BUPR5"],"uri":["http://zotero.org/users/1804431/items/NK7BUPR5"],"itemData":{"id":1132,"type":"article-journal","title":"Analyzing spatial data from mouse tracker methodology: An entropic approach","container-title":"Behavior Research Methods","source":"CrossRef","URL":"http://link.springer.com/10.3758/s13428-016-0839-5","DOI":"10.3758/s13428-016-0839-5","ISSN":"1554-3528","shortTitle":"Analyzing spatial data from mouse tracker methodology","language":"en","author":[{"family":"Calcagnì","given":"Antonio"},{"family":"Lombardi","given":"Luigi"},{"family":"Sulpizio","given":"Simone"}],"issued":{"date-parts":[["2017",1,11]]},"accessed":{"date-parts":[["2017",2,13]]}}}],"schema":"https://github.com/citation-style-language/schema/raw/master/csl-citation.json"} 10 and Mousetrap packages (Kiesl
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/; git checkout -q HEAD -- "figures/eeg/Figure 2.png" "figures/eeg/Figure 3.png" "figures/eeg/Figure 4.png"; ls -la figures/eeg; pwd; cd eeg/analysis/functions; sed -n 1,357p load_analysis.R | head -c 17000
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/eeg/analysis/functions; head -50 analysis_confcorrect.R; echo ====RT; head -50 analysis_rt.R; echo; echo ===TRIG; cat ../../preprocessing/functions/recreate_trigger.m; sed -n 120,200p ../../preprocessing/functions/extract_chmind.m; cat do_analyses.R
```

```
total 1348
drwxr-xr-x 2 runner runner   4096 Jan  1 14:00 .
drwxr-xr-x 3 runner runner   4096 Jan  1 14:00 ..
-rw-r--r-- 1 runner runner 360617 Jan  1 14:00 Figure 2.png
-rw-r--r-- 1 runner runner 472687 Jan  1 14:00 Figure 3.png
-rw-r--r-- 1 runner runner 531782 Jan  1 14:00 Figure 4.png
/tmp/claude-1001/code/meta_scz_public
## load_analyses 

if (analysis == "type1"){ # Analysis of accuracy
  cluster = 0
  predictor = "cor"
  load(paste(path_models,'lmer_corxcond.RData', sep='/'))
  erp = corerp
  stats = widestats
  stats_l = longstats
  p.plot = p.cor
  electrodes_main = c('Cz','C2','C1')
  electrodes_inter = c('FCz','FC1')#
  
[... 345 more lines not kept]
```

```
## STATS
# run lmer on accuracy only, with group as fixed effect
# parallel computing
cluster <- new_cluster(ncores)
cluster_library(cluster, c('afex','purrr','dplyr'))

if (do_lmer_confcorrect){
  chans=unique(a$chan);
  times = unique(a$time[a$time<1 & a$time>-0.2]);
  allres_confcorrect = c()
  
  for (c in 1:length(times)) { #
    print(paste('fitting timepoint = ', times[c], 'ms', sep=''))
    allres_confcorrect[[c]] = a %>% 
      filter (time == times[c], 
              com == 0, 
              cor == "Correct", 
              beyondChance == 1) %>% 
      dplyr::select(amp_bl, conf, cond, suj, chan) %>%
      nest(-chan) %>%
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; sed -n 60,200p tools/claims_check.py; grep -l "openneuro" claims/*.yaml | head -3; sed -n 420,576p $TMPDIR/code/meta_scz_public/behav/analysis_master.Rmd | grep -n "brm\|hist"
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
[... 390 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/meta_scz_public/figures/eeg/Figure 2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/meta_scz_public/figures/eeg/Figure 3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/meta_scz_public/figures/eeg/Figure 4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/; sed -n 530,576p behav/analysis_master.Rmd; grep -n "history" -r behav/analysis_master.Rmd eeg/analysis | head; cat eeg/preprocessing/functions/check_RTs.m | head -60; which pdftotext; python3 -c "import fitz" ; python3 -c "import pypdf"; grep -n -i "events\|README\|description" transcripts/match/openneuro-ds00436[78]/paper-match-report.md | head -20
```

```
`conf_mean` = 'Confidence',`cor_mean` = 'Accuracy'))) +
  scale_x_discrete(labels=c('False','True'))


## check reaction times in trials with no CoM (same model as m5 above but with chmind==0)
chains=4
iter=10000
warmup = 2000

m5 = brm(conf ~ zrt * cor * group * zsignal + (zrt + cor + zsignal | suj), data =mlock[mlock$sample==0 & mlock$chmind==0,],
         sample_prior=T,save_all_pars = T, chains=chains, iter=iter, cores=chains,warmup = warmup,
         file=here::here('..','data','models','lm_conf-zrt-cor-group-zsignal-noCoM')) # 
summary(m5)

h <- c("zrt" = "zrt  < 0",
       "zrt:cor1" = "zrt:cor1 < 0",
       "group"= "groupSchizophrenia > 0",
       "zrt*group" = "zrt:groupSchizophrenia > 0", 
       "zsignal" = "zsignal<0")

[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/meta_scz_public/; cat behav/functions/sdt.R; cat behav/functions/computeROC.R | head -30; (pip install -q --target $TMPDIR/pylib pypdf 2>&1 | tail -1); PYTHONPATH=$TMPDIR/pylib python3 -c "
import pypdf,sys
r=pypdf.PdfReader('paper/10.1038-s41537-023-00333-4.supp-41537_2023_333_MOESM1_ESM.pdf')
open('$TMPDIR/supp.txt','w').write('\n'.join(p.extract_text() for p in r.pages))"; wc $TMPDIR/supp.txt; cd - >/dev/null; grep -ln "supp" claims/*.yaml | head -3; grep -h -A12 "ds004368\|ds00" claims/aubonnet-2026.yaml | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/rouy-2023.yaml <<'EOF'
# Claims for Rouy, Roger, Goueytes, Pereira, Roux & Faivre (2023), "Preserved electrophysiological
# markers of confidence in schizophrenia spectrum disorder", Schizophrenia,
# doi:10.1038/s41537-023-00333-4, tested on OPENNEURO:ds004367 and OPENNEURO:ds004368.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC9950441, JATS flattened to text), with Methods,
# Results, Table 1 and legends, and its supplement (MOESM1, PDF, 3 pages: confidence history,
# time-frequency analysis, Figures S1 to S3). No PDF of the main article was supplied; Figures 2 to 4
# were looked at as the image files in the code repository (figures/eeg/). Quotes of the
# time-frequency claims, and the confidence-history numbers, are in the supplement only, so the quote
# checker needs the supplement's text as well as the main text.
#
# Code read. gitlab.com/nfaivre/meta_scz_public at commit 95875fb (2023-02-21), linked under Data
# availability. MATLAB preprocessing (eeg/preprocessing/preprocessing.m and functions/), R statistics
# (eeg/analysis/functions/), the behavioural analysis of the earlier paper on the larger cohort
# (behav/analysis_master.Rmd, ref. 21), and the preregistration. The repository holds no data. Not in
# it: a script for the behavioural results on this paper's 33 participants, for the confidence-history
# model, or for Table 1 ("script shared but no data"), and no saved model outputs.
#
# The datasets, from their archive descriptions and the README of the code. ds004367 is the raw EEG
# (the input of preprocessing.m), 40 subjects. ds004368 is the preprocessed EEG, 39 subjects; the code
# names its version 1.0.2 as the input of every EEG statistic (load_data.R). The README puts the
# behavioural files in neither: they are at mycore.core-cloud.net (index.php/s/7qktTRbOtXd6UhH for the
# EEG cohort, with mouse trajectories; index.php/s/YcgRnhmR84tzkzx for ref. 21). According to the code,
# the preprocessed files carry, for each retained trial, cor, rt, trial, signal, dir, conf, rt2, the
# change-of-mind flag (ch.mind), a rejection flag (rm.trial) and the movement onset (movRT). No data
# file was opened here. EEG claims rest on ds004368; preprocessing has manual steps (bad channels and
# epochs by eye), so it cannot be repeated exactly from ds004367. Behavioural claims list both.
#
# Data the paper used, as it reports them.
# - Participants. 20 with schizophrenia spectrum disorder (SSD; 16 male, 4 female) and 22 controls (15
#   male, 7 female) took part; 14 SSD and 19 controls were analysed. Six patients excluded: five for EEG
#   artifacts (one ICA failure, one with 180 trials and 9 electrodes rejected, three with more than 10
#   channels of outlying variance) and one with 208/300 movement onsets under 100 ms. Three controls
#   excluded: a staircase that did not converge, an IQ under 70, and no EEG data. The code
#   (curate_data.R) drops S04, S16 and S17 by hand ("respectively because of age, bad staircase, low
#   QI") plus every subject with more than 10 channels whose SD of amplitude exceeds the mean over
#   subjects by 2 SD. The reason given for S04 differs from the paper's.
# - Task. 300 trials (10 blocks of 30, code). Left or right motion of 100 dots, answered by a mouse
#   movement to one of two targets; 1up/2down staircase on motion; then confidence from 0% (sure
#   incorrect) to 100% (sure correct) on a visual scale.
# - Movement onset. First time at 20% of the trial's maximum mouse velocity, minus five frames (83 ms).
# - EEG. 64-channel g.tec HIamp at 1200 Hz, AFz reference; downsampled to 128 Hz, 0.5 to 45 Hz, epochs
#   -1 to 2 s around movement onset, average reference, ICA with ADJUST, bad channels interpolated.
#
# Method used by the EEG claims ("common EEG method"), from Methods, EEG data analysis, with the code
# where the Methods are silent.
# - Participants. The 14 SSD and 19 controls, by the rule of curate_data.R above.
# - Trials. Movement onset 100 ms to 6 s; changes of mind before the response (com = 1) and trials
#   flagged rm.trial removed. Trials with confidence under 50% are changes of mind after the response
#   and "were excluded" (Methods, Experimental design). The code removes them in the confidence and
#   movement-onset analyses but not in the correctness analysis. The Methods are followed; the code's
#   selection (confidence under 50% kept for correctness) is the variant to show.
# - Amplitude. Minus the mean, per subject and channel over all trials, in -700 to -200 ms. Then trials
#   are dropped per subject when their maximum over channels and time exceeds the 99th percentile of
#   trial maxima or their minimum is below the 1st percentile of trial minima (code, over -1 to 1 s;
#   the Methods say "the first and last percentiles of trials").
# - Standardisation. Confidence and movement onset z-scored within participant (code: before the
#   exclusion of changes of mind).
# - Step 1, electrodes. Per electrode and sample, amplitude ~ predictor * group + (1 | participant),
#   raw predictor; F tests with Satterthwaite degrees of freedom and sum-to-zero contrasts (afex mixed,
#   method "S", code); FDR at 0.05. OPEN, the family of the FDR: (F-a) the code, over samples within
#   each electrode and effect (-0.2 to 1 s; -1 to 1 s for movement onset); (F-b) the Methods' window,
#   over all electrodes and samples in 0 to 500 ms. OPEN, when an electrode "responded": (S-a) one
#   significant sample or more in 0 to 500 ms; (S-b) a significant run longer than 50 ms there, the rule
#   the Methods give for the clusters. The code lists the electrodes by hand. OPEN, the region of
#   interest ("central and fronto-central electrodes"): (I-a) C3, C1, Cz, C2, C4, FC3, FC1, FCz, FC2,
#   FC4, F3, F1, Fz, F2, F4, as the paper's lists include F electrodes; (I-b) the C and FC ones only.
# - Step 2, cluster. Per sample, on the electrodes the paper lists, random intercepts for participant
#   and electrode within participant; same F tests; FDR at 0.05 over samples within each effect (code:
#   -0.2 to 1 s; -1 to 1 s for movement onset); runs of adjacent significant samples longer than 50 ms.
#   The peak is the sample of largest F (code).
# - Effect size. Mean over electrodes and trials per participant, over the peak sample plus or minus 25
#   ms, then the difference of conditions, mean and SD over participants (code, load_analysis.R). The
#   signs follow from the code: incorrect minus correct; "Very sure" minus "Unsure" confidence
#   tertiles; short minus long movement-onset tertiles. Tertiles are within participant.
# - Step 3, Bayesian. brms, Gaussian, four chains of 2000 iterations with 1000 warmup, on the amplitude
#   averaged over the cluster's window, one value per trial and electrode; treatment contrasts with
#   incorrect and control as references (code), so a "main effect" is the effect in controls. Evidence
#   ratio is the posterior odds of the stated direction; BF01 is the Savage-Dickey ratio of the point
#   hypothesis "= 0" (brms hypothesis(), code). Thresholds, from the note to Table 1: above 3 is
#   moderate evidence. The random seed is free (standard choice). In model (4) the code z-scores
#   amplitude within participant, which the paper does not say; in model (5) it is in microvolts.
# - Evidence ratios of 12000 and 16000 cannot come from the 4000 posterior draws the Methods describe, so
#   more iterations were run for some models. Ratios are compared with the threshold, not with the
#   printed value.
#
# Tolerances. A mean printed with an SD gets the 95% uncertainty of the mean that the SD and the number
# of participants imply (1.96 SD / sqrt(n), rounded up); the paper does not say that its "±" in the
# Results is an SD, but the code computes one. An estimate with an interval gets the half width of the
# interval. Latencies get 10%, and at least 25 ms, half of the 50 ms the paper uses as its shortest
# cluster and averaging window (10% of an onset at 10 ms is less than one sample of 7.8 ms).
schema_version: 2
paper: doi:10.1038/s41537-023-00333-4
claims:
- id: table1-groups-matched
  statement: The SSD and control groups have similar age, education level and premorbid IQ.
  source: Results, Demographic and neuropsychological variables, paragraph 1; Table 1
  quote: Participants with SSD and healthy controls had similar age, education level and premorbid IQ
  statistics:
  - about: age
    test: t-test
    statistic: t = 1.33, Bayes factor 0.68
    p: 0.196
    n: 19 controls and 14 SSD
  - about: education level
    test: t-test
    statistic: t = -0.69, Bayes factor 0.43
    p: 0.502
    n: 19 controls and 14 SSD
  - about: premorbid IQ (fNART)
    test: t-test
    statistic: t = 0.80, Bayes factor 0.43
    p: 0.431
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "age, controls", value: 43.8, tolerance: 5.0, unit: years}
  - {quantity: "age, SSD", value: 38.3, tolerance: 6.5, unit: years}
  - {quantity: "education level, controls", value: 12.4, tolerance: 0.4, unit: years}
  - {quantity: "education level, SSD", value: 13.0, tolerance: 1.5, unit: years}
  - {quantity: "premorbid IQ, controls", value: 104.2, tolerance: 4.0}
  - {quantity: "premorbid IQ, SSD", value: 101.8, tolerance: 4.6}
  criterion: >-
    A claim of absence. Two-sided t-test between the 19 controls and 14 SSD for each variable
    (Table 1; the code for ref. 21 uses R's default Welch test, and the preregistration says Student,
    so both are shown). Reproduced when none has p < 0.05, the preregistered threshold. Tolerances are
    the 95% CIs of Table 1. The code says the questionnaire data are not shared, and that age was not
    shared for ref. 21.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: table1-depression-insight
  statement: Participants with SSD are more depressed than controls and have higher cognitive insight
    (BCIS composite), explained by a higher self-reflectiveness score, with no difference in
    self-certainty.
  source: Results, Demographic and neuropsychological variables, paragraph 1; Table 1
  quote: >-
    However, individuals with SSD were more depressed, with higher levels of cognitive insight
    (composite score) than healthy control participants, explained by a higher self-reflectiveness score.
  statistics:
  - about: Calgary Depression Scale
    test: t-test
    statistic: t = -3.01, Bayes factor 17.84
    p: 0.009
    n: 19 controls and 14 SSD
  - about: BCIS composite score
    test: t-test
    statistic: t = -2.81, Bayes factor 9.10
    p: 0.012
    n: 19 controls and 14 SSD
  - about: BCIS self-reflectiveness score
    test: t-test
    statistic: t = -5.33, Bayes factor 3531.51
    p: 0.001
    p_relation: "<"
    n: 19 controls and 14 SSD
  - about: BCIS self-certainty score
    test: t-test
    statistic: t = -0.56, Bayes factor 0.39
    p: 0.585
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "Calgary Depression Scale, controls", value: 0.5, tolerance: 0.5}
  - {quantity: "Calgary Depression Scale, SSD", value: 4.4, tolerance: 2.5}
  - {quantity: "BCIS composite, controls", value: -0.9, tolerance: 1.7}
  - {quantity: "BCIS composite, SSD", value: 5.7, tolerance: 4.3}
  - {quantity: "BCIS self-reflectiveness, controls", value: 8.6, tolerance: 1.3}
  - {quantity: "BCIS self-reflectiveness, SSD", value: 16.0, tolerance: 2.4}
  criterion: >-
    Two-sided t-tests as in table1-groups-matched. Reproduced when depression, composite and
    self-reflectiveness are higher in SSD at p < 0.05 and self-certainty is not different. Tolerances
    are the 95% CIs of Table 1.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: excluded-onsets-more-in-ssd
  statement: More trials have movement onsets that are too early (under 100 ms) or too late (over 6 s)
    in SSD than in controls (15.3% against 6.7%).
  source: Methods, Experimental design, paragraph 3
  quote: >-
    Trials with early (<100 ms) or late (>6 s) mouse movements were excluded (6.7 ± 7.1% and 15.3 ± 9.8%
    of trials in controls and patients, t = −3.06, p < 0.01, BF = 13.2).
  statistics:
  - test: t-test
    statistic: t = -3.06, BF = 13.2
    p: 0.01
    p_relation: "<"
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "trials excluded, controls", value: 6.7, tolerance: 3.2, unit: "%"}
  - {quantity: "trials excluded, SSD", value: 15.3, tolerance: 5.2, unit: "%"}
  criterion: >-
    Per participant, the percentage of the 300 trials with movement onset under 100 ms or over 6 s; the
    two groups compared by a two-sided t-test (Welch and Student shown). Needs every trial before
    rejection. Reproduced when SSD is higher at p < 0.05 and both means are within tolerance. Movement
    onset as the Methods define it, from mouse velocity; recreate_trigger.m rejects onsets of 0.1 s or
    less, and preprocessing.m applies the 6 s limit to the response time, not to the onset, so the late
    limit is shown for both.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: changes-of-mind-similar
  statement: The share of trials with a change of mind, before the response (trajectory) or after it
    (confidence under 50%), does not differ between SSD and controls.
  source: Methods, Experimental design, paragraph 3
  quote: >-
    Changes of mind occurring before the response (i.e., indicated by a change in mouse trajectory, 7.1 ±
    5.4% and 8.3 ± 8.1% of trials in controls and patients, resp., t = 0.52, p = 0.61, BF = 0.36) or
    after the response (i.e., indicated by a confidence lower than 50%, 10.0 ± 12.0% and 10.7 ± 11% of
    trials in controls and patients, resp. t = −0.17, p = 0.87, BF = 0.33) were excluded
  statistics:
  - about: changes of mind before the response
    test: t-test
    statistic: t = 0.52, BF = 0.36
    p: 0.61
    n: 19 controls and 14 SSD
  - about: changes of mind after the response
    test: t-test
    statistic: t = -0.17, BF = 0.33
    p: 0.87
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "changes of mind before the response, controls", value: 7.1, tolerance: 2.5, unit: "%"}
  - {quantity: "changes of mind before the response, SSD", value: 8.3, tolerance: 4.3, unit: "%"}
  - {quantity: "confidence under 50%, controls", value: 10.0, tolerance: 5.4, unit: "%"}
  - {quantity: "confidence under 50%, SSD", value: 10.7, tolerance: 5.8, unit: "%"}
  criterion: >-
    A claim of absence, on a two-sided t-test of the per-participant percentages for each kind; not
    different means p of 0.05 or more for both. Changes of mind before the response are trajectories
    that cross the midline between the targets after 20% of the distance to the target (Methods); the
    code screens them from a third of the distance and confirms each by eye (extract_chmind.m), so its
    stored flag is used where present. The denominator is open. (D-a) All 300 trials; (D-b) the trials
    left after the movement-onset limits; (D-c) the trials left after EEG cleaning. The values are
    compared under each, and the absence is judged under D-a if all trials are available, otherwise
    under D-c.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: accuracy-matched
  statement: Both groups have similar accuracy, near 73 to 74%, as the staircase intended.
  source: Results, Behavioral results, paragraph 1
  quote: >-
    both groups had similar accuracy levels (SSD: Mean = 0.73, SD = 0.03; controls: Mean = 0.74, SD =
    0.02; difference between groups: t = 1.22, p = 0.23, BF = 0.61), which indicated that the staircase
    procedure was successful in adapting perceptual difficulty
  statistics:
  - test: t-test
    statistic: t = 1.22, BF = 0.61
    p: 0.23
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "accuracy, SSD", value: 0.73, tolerance: 0.02}
  - {quantity: "accuracy, controls", value: 0.74, tolerance: 0.01}
  criterion: >-
    Per participant, the proportion correct; two-sided t-test between groups (R default, Welch, as in
    behav/analysis_master.Rmd), with a JZS Bayes factor of scale 0.7 (same code). A claim of absence,
    reproduced when p is 0.05 or more and both means are within tolerance. The trials of the behavioural
    analyses are open, as the paper does not name them for this subset. (T-a) All trials with onset and
    response time within the limits (100 ms to 6 s); (T-b) those without changes of mind of either kind;
    (T-c) the trials kept in the preprocessed EEG. The values may match under any; the same three
    readings serve the other behavioural claims.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: motion-variance-lower-in-ssd
  statement: To reach the same accuracy, participants with SSD are given stimuli of lower motion variance
    than controls (1.53 against 2.04).
  source: Results, Behavioral results, paragraph 1
  quote: >-
    (motion variance among SSD: Mean = 1.53, SD = 0.37; controls: Mean = 2.04, SD = 0.40; difference
    between groups: t = 3.75, p < 0.01, BF = 35.8)
  statistics:
  - test: t-test
    statistic: t = 3.75, BF = 35.8
    p: 0.01
    p_relation: "<"
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "motion variance, SSD", value: 1.53, tolerance: 0.20}
  - {quantity: "motion variance, controls", value: 2.04, tolerance: 0.18}
  criterion: >-
    Per participant, the mean over trials of the staircase variable (rdk.sigref, "signal" in the code);
    two-sided t-test between groups. Reproduced when SSD is lower at p < 0.05 and both means are within
    tolerance under one of the trial readings T-a to T-c of accuracy-matched.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: confidence-level-and-variability-similar
  statement: Mean confidence (0.71 in both groups) and the variability of confidence do not differ
    between groups.
  source: Results, Behavioral results, paragraph 1
  quote: >-
    There was no difference in average confidence between groups (SSD: Mean = 0.71, SD = 0.12; controls:
    Mean = 0.71, SD = 0.14; difference between groups: t = 0.0, p = 1, BF = 0.34), indicating no
    confidence bias, and confidence ratings’ variability was comparable between groups
  statistics:
  - about: mean confidence
    test: t-test
    statistic: t = 0.0, BF = 0.34
    p: 1
    n: 19 controls and 14 SSD
  - about: variability of confidence
    test: t-test
    statistic: t = 0.72, BF = 0.41
    p: 0.48
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "mean confidence, SSD", value: 0.71, tolerance: 0.07}
  - {quantity: "mean confidence, controls", value: 0.71, tolerance: 0.07}
  - {quantity: "confidence variability, SSD", value: 0.14, tolerance: 0.03}
  - {quantity: "confidence variability, controls", value: 0.16, tolerance: 0.03}
  criterion: >-
    Per participant, the mean and the variability of confidence on the 0 to 1 scale; two-sided t-tests
    between groups. A claim of absence, reproduced when p is 0.05 or more for both and the values are
    within tolerance under one of the trial readings T-a to T-c of accuracy-matched. Variability is not
    defined; it is read as (V-a) the within-participant SD or (V-b) the variance, and the values say
    which.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: movement-onset-similar
  statement: Movement onset times do not differ between groups, for correct trials or for incorrect
    trials.
  source: Results, Behavioral results, paragraph 1
  quote: >-
    there was no difference in movement onsets between groups, neither for correct trials (SSD: Mean =
    1.23 s, SD = 0.72; controls: Mean = 1.32 s, SD = 0.66 s, difference between groups: t = 0.38, p =
    0.71, BF = 0.36) nor for incorrect trials (SSD: Mean = 1.38 s, SD = 0.84; controls: Mean = 1.53 s, SD
    = 0.73 s, difference between groups: t = 0.53, p = 0.60, BF = 0.38)
  statistics:
  - about: correct trials
    test: t-test
    statistic: t = 0.38, BF = 0.36
    p: 0.71
    n: 19 controls and 14 SSD
  - about: incorrect trials
    test: t-test
    statistic: t = 0.53, BF = 0.38
    p: 0.60
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "movement onset, correct trials, SSD", value: 1.23, tolerance: 0.38, unit: s}
  - {quantity: "movement onset, correct trials, controls", value: 1.32, tolerance: 0.30, unit: s}
  - {quantity: "movement onset, incorrect trials, SSD", value: 1.38, tolerance: 0.45, unit: s}
  - {quantity: "movement onset, incorrect trials, controls", value: 1.53, tolerance: 0.33, unit: s}
  criterion: >-
    Per participant, the mean movement onset from stimulus onset, for correct and incorrect trials;
    two-sided t-tests between groups. A claim of absence, reproduced when p is 0.05 or more for both and
    the values are within tolerance under one of the trial readings T-a to T-c of accuracy-matched.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: response-side-bias-ssd
  statement: Participants with SSD have a response bias towards the left, which controls do not have,
    although the Bayes factor is inconclusive (2.98).
  source: Results, Behavioral results, paragraph 1
  quote: >-
    there was a response side bias towards the left in patients with SSD, yet with inconclusive evidence
    given the BF < 3 (SSD: Mean = −0.32, SD = 0.32; controls: Mean = 0.02, SD = 0.43; difference between
    groups: t = 2.56, p < 0.05, BF = 2.98)
  statistics:
  - test: t-test
    statistic: t = 2.56, BF = 2.98
    p: 0.05
    p_relation: "<"
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "response criterion, SSD", value: -0.32, tolerance: 0.17}
  - {quantity: "response criterion, controls", value: 0.02, tolerance: 0.20}
  criterion: >-
    The paper does not define the measure. The code for ref. 21 gives a criterion of 0.5 (z(hit) +
    z(false alarm)), with hits the proportion correct on left stimuli minus 0.01 and false alarms one
    minus the proportion correct on right stimuli plus 0.01 (analysis_master.Rmd, sdt.R). As coded, more
    left answers give a positive value, the opposite of the sign printed, so the sign is taken from the
    words (left is negative). Two-sided t-test between groups. Reproduced when SSD are more biased to the
    left at p < 0.05 and both values are within tolerance under one of the trial readings T-a to T-c of
    accuracy-matched. The Bayes factor is shown.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: fig1b-mratio-similar
  statement: Metacognitive efficiency (M-ratio) does not differ between SSD (0.60) and controls (0.55),
    with moderate evidence for no difference.
  source: Results, Behavioral results, paragraph 2; Figure 1B
  quote: >-
    the Bayesian hierarchical model provided moderate evidence for an absence of difference between the
    two groups in terms of M-ratio (SSD: Mean = 0.60, 95% highest posterior density interval [95% HDI] =
    [0.48, 0.74]; controls: Mean = 0.55, 95% HDI = [0.41, 0.70], BF = 0.20)
  statistics:
  - about: M-ratio, SSD (95% HDI)
    test: hierarchical Bayesian model, BF = 0.20 for the group difference
    ci: {level: 0.95, low: 0.48, high: 0.74}
    n: 14 SSD
  - about: M-ratio, controls (95% HDI)
    test: hierarchical Bayesian model, BF = 0.20 for the group difference
    ci: {level: 0.95, low: 0.41, high: 0.70}
    n: 19 controls
  expected:
  - {quantity: "group M-ratio, SSD", value: 0.60, tolerance: 0.13}
  - {quantity: "group M-ratio, controls", value: 0.55, tolerance: 0.15}
  criterion: >-
    HMeta-d, the hierarchical Bayesian estimate of meta-d'/d' (Methods, Behavioral analysis, refs 33 and
    34). From the code for ref. 21 (metaperf.R, analysis_master.Rmd), confidence in quartiles within
    participant, counts by stimulus and response, a separate fit per group with four chains of 10000
    iterations, M-ratio as the exponential of mu_logMratio, and a Bayes factor of the difference of
    mu_logMratio against zero with a normal prior (mean 0.2, SD 1). Reproduced when that Bayes factor for
    a difference is under 0.33 and both values are within tolerance under one of the trial readings T-a to
    T-c of accuracy-matched.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: fig1c-confidence-falls-with-onset
  statement: Confidence is higher after earlier movement onsets, and the slope is steeper for correct
    responses.
  source: Results, Behavioral results, paragraph 3; Figure 1C
  quote: >-
    We found a negative relationship between confidence and standardized movement onset (estimate = −0.04
    [−0.05 to −0.02]; evidence ratio > 4000), indicating that confidence was higher following earlier
    movements. This relationship was modulated by the correctness of the responses (interaction
    correctness × movement onset: estimate = −0.01 [−0.02 to 0.00], evidence ratio = 124) indicating
    steeper slopes for correct responses
  statistics:
  - about: effect of standardized movement onset on confidence
    test: Bayesian mixed-effects regression, evidence ratio > 4000
    ci: {low: -0.05, high: -0.02}
    n: 19 controls and 14 SSD
  - about: interaction of correctness and movement onset
    test: Bayesian mixed-effects regression, evidence ratio = 124
    ci: {low: -0.02, high: 0.00}
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "slope of confidence on standardized movement onset", value: -0.04, tolerance: 0.02}
  - {quantity: "interaction of correctness and movement onset", value: -0.01, tolerance: 0.01}
  criterion: >-
    brms regression of raw confidence (0 to 1), Gaussian, default priors, four chains of 10000 iterations
    with 2000 warmup, treatment contrasts with incorrect and control as references (code for ref. 21,
    analysis_master.Rmd, CONF~RT, where response time is the predictor). The paper gives no formula for
    this subset. Two readings. (M-a) The code's model with movement onset for response time, confidence ~
    z_onset * correctness * group * z_signal + (z_onset + correctness + z_signal | participant); (M-b) the
    factors the Results name, without z_signal. Reproduced when, under one reading with one of the trial
    sets T-a to T-c of accuracy-matched, both estimates are negative and within tolerance and both
    evidence ratios for a negative effect exceed 3. Partially reproduced when only the main effect holds.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: fig1c-onset-less-predictive-in-ssd
  statement: Confidence is less related to movement onset in SSD than in controls, irrespective of
    correctness.
  source: Results, Behavioral results, paragraph 3; Figure 1C
  quote: >-
    and by the group (interaction group × movement onset: estimate = 0.03 [0.01 to 0.05]; evidence ratio =
    67) indicating that confidence ratings were less correlated with movement onset in participants with
    SSD, compared to healthy controls (Fig. 1C ). Yet, the relationship between confidence and movement
    onset did not interact with correctness × group
  statistics:
  - about: interaction of group and movement onset
    test: Bayesian mixed-effects regression, evidence ratio = 67
    ci: {low: 0.01, high: 0.05}
    n: 19 controls and 14 SSD
  - about: interaction of correctness, group and movement onset
    test: Bayesian mixed-effects regression, evidence ratio = 1.83
    ci: {low: -0.02, high: 0.01}
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "interaction of group (SSD) and movement onset", value: 0.03, tolerance: 0.02}
  - {quantity: "interaction of correctness, group and movement onset", value: 0.00, tolerance: 0.02}
  criterion: >-
    The model and readings of fig1c-confidence-falls-with-onset. Reproduced when, under one reading, the
    group interaction is positive and within tolerance with an evidence ratio for a positive effect above
    3, and the triple interaction has an evidence ratio of 3 or less in either direction. The direction
    the paper tested for the triple interaction is not given.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: figs1-confidence-history
  statement: Confidence depends on the confidence of the five preceding trials, but no more in SSD than in
    controls.
  source: Discussion, paragraph 4; Supplementary Information, section 1 and Figure S1
  quote: >-
    we could not find a stronger correlation between confidence and confidence history among patients
    compared to healthy controls, indicating that the result obtained by Zheng and colleagues did not
    extend to our perceptual task
  statistics:
  - about: main effect of confidence history
    test: Bayesian mixed-effects regression, evidence ratio = 16000
    ci: {level: 0.95, low: 0.18, high: 0.32}
    n: 19 controls and 14 SSD
  - about: interaction of confidence history and group
    test: Bayesian mixed-effects regression, BF01 = 11.8
    ci: {level: 0.95, low: -0.09, high: 0.18}
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "effect of confidence history", value: 0.25, tolerance: 0.07}
  - {quantity: "interaction of confidence history and group", value: 0.04, tolerance: 0.14}
  criterion: >-
    The supplement's model, confidence ~ accuracy * group * (RT + confidence history) + (accuracy + RT +
    confidence history | participant), where history is the mean confidence of the five trials before the
    current one. Variables are standardized, as in Figure S1. Reproduced when the effect of history is
    positive with an evidence ratio above 3, the group interaction has BF01 above 3 (Savage-Dickey), and
    both estimates are within tolerance. Two details are open. RT is (R-a) movement onset, which the
    Discussion calls response time, or (R-b) the time of the click. The priors, which BF01 depends on, are
    not given and the script is not in the repository; the readings are normal (mean 0, SD 1), the width
    used in models (4) and (5), and SD 0.5 as a check. BF01 cannot be computed under brms's flat default.
    History needs the order of all trials, so trials rejected from the EEG files would be missing from it.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: correctness-electrodes
  statement: Cz, C1 and C2 are the electrodes whose amplitude depends on response correctness within 500
    ms of movement onset.
  source: Results, Effect of correctness, paragraph 1
  quote: >-
    Electrodes Cz, C1 and C2 responded significantly to response correctness within the 0–500 ms
    post-movement window, and were thus selected for further analyses.
  criterion: >-
    Step 1 of the common EEG method (opening comment), amplitude ~ correctness * group + (1 |
    participant), main effect of correctness. The FDR family (F-a, F-b), the rule for an electrode (S-a,
    S-b) and the region of interest (I-a, I-b) are open and every combination is shown. Reproduced when,
    under one combination, the responsive electrodes of the region are exactly Cz, C1 and C2; partially
    reproduced when at least two of the three are found under one combination, whatever else is found.
  datasets: [openneuro-ds004368]
- id: fig2-correctness-effect
  statement: Over Cz, C1 and C2, amplitude after movement onset is more negative for errors than for
    correct responses (-0.34 µV), from 10 to 330 ms, with a peak at 266 ms, an ERN-like potential.
  source: Results, Effect of correctness, paragraph 1; Figure 2
  quote: >-
    At the cluster level (Cz, C1, C2), there was a main effect of response-correctness (effect of
    correctness = −0.34 ± 0.55 µV, estimate = 0.05 ± 95% CI [0.02, 0.08], evidence ratio = 165) starting
    10 ms and until 330 ms after movement onset (Fig. 2 ). The peak of the effect occurred 266 ms after
    movement onset.
  statistics:
  - about: effect of correctness on cluster amplitude
    test: Bayesian mixed-effects regression, evidence ratio = 165
    ci: {level: 0.95, low: 0.02, high: 0.08}
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "amplitude, incorrect minus correct, 50 ms at the peak", value: -0.34, tolerance: 0.19, unit: µV}
  - {quantity: "model (4) estimate for correctness", value: 0.05, tolerance: 0.03}
  - {quantity: "start of the significant period", value: 10, tolerance: 25, unit: ms}
  - {quantity: "end of the significant period", value: 330, tolerance: 33, unit: ms}
  - {quantity: "time of the peak", value: 266, tolerance: 27, unit: ms}
  criterion: >-
    Common EEG method on Cz, C1, C2. Step 2, model (1), amplitude ~ correctness * group + (1 |
    participant/electrode); step 3, model (4), with random slopes of correctness and the priors of the
    Methods (correctness normal(1, 1), group normal(0, 1), interaction normal(-1, 1)), amplitude z-scored
    within participant (code) over the significant period found. Reproduced when a significant run longer
    than 50 ms with errors more negative overlaps 10 to 330 ms, the evidence ratio for a positive effect
    exceeds 3, and the five values are within tolerance. Partially reproduced when the run and the
    evidence ratio hold but a value is outside tolerance. Variant to show, the code's trial selection,
    which keeps confidence under 50%.
  datasets: [openneuro-ds004368]
- id: fig2-no-blunted-ern
  statement: The effect of correctness on amplitude does not differ between SSD and controls, so the
    ERN-like potential is not blunted in SSD.
  source: Results, Effect of correctness, paragraph 1; Figure 2
  quote: >-
    nor a correctness × group interaction effect (estimate = 0.01 ± 95% CI [−0.05, 0.06], BF 01 = 56.47),
    providing evidence for an absence of blunted ERN in patients
  statistics:
  - about: interaction of correctness and group
    test: Bayesian mixed-effects regression, BF01 = 56.47
    ci: {level: 0.95, low: -0.05, high: 0.06}
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "model (4) estimate for correctness by group", value: 0.01, tolerance: 0.06}
  depends_on: [fig2-correctness-effect]
  criterion: >-
    A claim of absence, judged on model (4) as in fig2-correctness-effect. Reproduced when BF01 for the
    correctness by group coefficient exceeds 3 (the threshold for evidence in the note to Table 1). BF01
    depends on the prior, which the Methods give (normal, mean -1, SD 1). Not reproduced when BF01 is 3 or
    less. The estimate and the interaction F tests of model (1) after FDR are shown.
  datasets: [openneuro-ds004368]
- id: fig2-no-group-effect
  statement: Amplitude in the correctness cluster does not differ between SSD and controls.
  source: Results, Effect of correctness, paragraph 1; Figure 2
  quote: >-
    However, there was no effect of group (estimate = 0.04 ± 95% CI [−0.13, 0.21], BF 01 = 10.81)
  statistics:
  - about: group
    test: Bayesian mixed-effects regression, BF01 = 10.81
    ci: {level: 0.95, low: -0.13, high: 0.21}
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "model (4) estimate for group", value: 0.04, tolerance: 0.17}
  depends_on: [fig2-correctness-effect]
  criterion: >-
    A claim of absence, judged on model (4) as in fig2-correctness-effect, prior for group normal(0, 1).
    Reproduced when BF01 for the group coefficient exceeds 3. With the code's contrasts this is the group
    difference on incorrect trials.
  datasets: [openneuro-ds004368]
- id: correct-trials-share-similar
  statement: The share of trials that are correct, and so enter the confidence analysis, is similar in
    controls (73.7%) and SSD (72.7%).
  source: Results, Effect of confidence, for correct trials only, paragraph 1
  quote: >-
    we analyzed EEG signals as a function of confidence among correct trials only (thus including 73.7% ±
    2.25% of trials in controls and 72.7% ± 2.49% of trials among patients in the analysis, t = −1.10, p =
    0.28, BF 10 = 0.54)
  statistics:
  - test: t-test
    statistic: t = -1.10, BF10 = 0.54
    p: 0.28
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "correct trials, controls", value: 73.7, tolerance: 1.1, unit: "%"}
  - {quantity: "correct trials, SSD", value: 72.7, tolerance: 1.4, unit: "%"}
  criterion: >-
    Per participant, the percentage of correct trials; two-sided t-test between groups. A claim of
    absence, reproduced when p is 0.05 or more and both values are within tolerance. The denominator is
    open. The readings are T-a to T-c of accuracy-matched, and (T-d) the preprocessed trials without
    changes of mind of either kind, those the EEG models use.
  datasets: [openneuro-ds004367, openneuro-ds004368]
- id: confidence-electrodes
  statement: On correct trials, eleven frontal, fronto-central and central electrodes (Cz, C1, C2, FCz,
    FC1, FC2, FC3, Fz, F1, F2, F3) depend on confidence within 500 ms of movement onset.
  source: Results, Effect of confidence, for correct trials only, paragraph 2
  quote: >-
    Electrodes Cz, C1, C2, FCz, FC1, FC2, FC3, Fz, F1, F2, F3 responded significantly to confidence ratings
    within the 0–500 ms post-movement window, and were thus selected for further analyses.
  criterion: >-
    Step 1 of the common EEG method on correct trials with confidence of 50% or more, amplitude ~
    confidence * group + (1 | participant), raw confidence, main effect of confidence. The open choices
    F, S and I are crossed as in correctness-electrodes, except that I-b cannot return the F electrodes
    and is shown only. Reproduced when, under one combination, the responsive electrodes of the region are
    exactly the eleven; partially reproduced when at least six of them are found under one combination.
  datasets: [openneuro-ds004368]
- id: fig3-confidence-effect
  statement: On correct trials, fronto-central amplitude around movement onset is less negative with higher
    confidence (0.41 µV between the top and bottom tertiles), from -40 to 227 ms, with a peak at 102 ms.
  source: Results, Effect of confidence, for correct trials only, paragraph 2; Figure 3
  quote: >-
    At the cluster level, there was a main effect of confidence peaking 102 ms after movement onset
    (effect of confidence = 0.41 ± 0.61 µV, estimate = 0.07 ± 95% CI [−0.01, 0.15], evidence ratio = 12.5)
    and ranging from −40 to 227 ms after movement onset
  statistics:
  - about: effect of standardized confidence on cluster amplitude
    test: Bayesian mixed-effects regression, evidence ratio = 12.5
    ci: {level: 0.95, low: -0.01, high: 0.15}
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "amplitude, Very sure minus Unsure, 50 ms at the peak", value: 0.41, tolerance: 0.21, unit: µV}
  - {quantity: "model (5) estimate for confidence", value: 0.07, tolerance: 0.08}
  - {quantity: "start of the significant period", value: -40, tolerance: 25, unit: ms}
  - {quantity: "end of the significant period", value: 227, tolerance: 25, unit: ms}
  - {quantity: "time of the peak", value: 102, tolerance: 25, unit: ms}
  criterion: >-
    Common EEG method on the eleven electrodes, correct trials with confidence of 50% or more. Step 2,
    model (2), amplitude ~ z_confidence * group + z_onset + (1 | participant/electrode); step 3, model (5),
    amplitude in microvolts (code) ~ z_confidence * group * z_onset + (z_confidence * z_onset |
    participant/electrode), priors of the Methods (confidence normal(0.5, 1), group normal(0, 1),
    confidence by group normal(0.5, 1), onset normal(-1, 1), onset by group normal(0.5, 1)). Reproduced
    when a significant run longer than 50 ms, more positive with confidence, overlaps -40 to 227 ms, the
    evidence ratio for a positive effect exceeds 3, and the five values are within tolerance; partially
    reproduced when the run and the evidence ratio hold but a value is outside. Variant to show, the code
    (analysis_confidence_fullmodel_bayesian.R), with priors normal(1, 1) for confidence and normal(-0.5,
    1) for confidence by group, a fixed window of -40 to 227 ms, and correct trials under 50% confidence
    kept in model (5).
  datasets: [openneuro-ds004368]
- id: fig3-confidence-no-group-interaction
  statement: The effect of confidence on amplitude does not differ between SSD and controls, so there is no
    sign of a compensatory confidence-related potential in SSD.
  source: Results, Effect of confidence, for correct trials only, paragraph 2; Figure 3
  quote: >-
    neither there was an interaction effect between z_confidence and group within this cluster (estimate =
    −0.02 ± 95% CI [−0.16, 0.12], BF 01 = 14.8)
  statistics:
  - about: interaction of confidence and group
    test: Bayesian mixed-effects regression, BF01 = 14.8
    ci: {level: 0.95, low: -0.16, high: 0.12}
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "model (5) estimate for confidence by group", value: -0.02, tolerance: 0.14}
  depends_on: [fig3-confidence-effect]
  criterion: >-
    A claim of absence, judged on model (5) as in fig3-confidence-effect. Reproduced when BF01 for the
    confidence by group coefficient exceeds 3, with the prior of the Methods (normal, mean 0.5, SD 1). The
    code's prior (mean -0.5, SD 1) is a variant. The interaction F tests of model (2) after FDR are shown,
    as the code sets that interaction aside on the strength of the Bayesian result.
  datasets: [openneuro-ds004368]
- id: fig3-confidence-no-group-effect
  statement: Amplitude in the confidence cluster does not differ between SSD and controls.
  source: Results, Effect of confidence, for correct trials only, paragraph 2; Figure 3
  quote: >-
    There was no group difference in voltage amplitude (estimate = 0.02 ± 95% CI [−0.56, 0.61], BF 01 =
    3.68)
  statistics:
  - about: group
    test: Bayesian mixed-effects regression, BF01 = 3.68
    ci: {level: 0.95, low: -0.56, high: 0.61}
    n: 19 controls and 14 SSD
  expected:
  - {quantity: "model (5) estimate for group", value: 0.02, tolerance: 0.59, unit: µV}
  depends_on: [fig3-confidence-effect]
  criterion: >-
    A claim of absence, judged on model (5) as in fig3-confidence-effect, prior for group normal(0, 1).
    Reproduced when BF01 for the group coefficient exceeds 3. The reported value is close to that
    threshold, so the Monte Carlo error of BF01 over several seeds is shown.
  datasets: [openneuro-ds004368]
- id: onset-electrodes
  statement: Ten fronto-central and central electrodes (Cz, C1, C2, C3, FCz, FC1, FC2, FC3, Fz, F1) depend
    on movement onset time.
  source: Results, Effect of movement onset, paragraph 1
  quote: >-
    Electrodes Cz, C1, C2, C3, FCz, FC1, FC2, FC3, Fz, F1 responded significantly to response times and were
    thus selected for further analyses.
  criterion: >-
    Step 1 of the common EEG method, amplitude ~ movementRT * group + (1 | participant), raw movement onset,
    main effect of onset, on correct and incorrect trials with confidence of 50% or more (code,
    analysis_rt.R; the paper does not limit this analysis to correct trials). The baseline is open, as the
    paper disagrees with itself. (B-a) -1 to -0.5 s, the window shaded in Figure 4 and used by the code;
    (B-b) -700 to -200 ms, as the Methods say of all analyses. B, F, S and I are crossed, with I-b shown
    only, as it cannot return Fz and F1. Reproduced when, under one combination, the responsive electrodes
    of the region are exactly the ten; partially reproduced when at least five of them are found under one
    combination.
  datasets: [openneuro-ds004368]
- id: fig4-onset-effect
  statement: Fronto-central amplitude around movement onset is less negative for short than for long
    movement onset times (0.61 µV), from -164 to 742 ms, with a peak at 133 ms.
  source: Results, Effect of movement onset, paragraph 1; Figure 4
  quote: >-
    At the cluster-level, there was a main effect of response times peaking 133 ms after movement onset
    (effect of movement onset = 0.61 ± 0.95 µV, evidence ratio = 12000) and ranging from −164 to 742 ms
    after movement onset
  expected:
  - {quantity: "amplitude, short minus long onsets, 50 ms at the peak", value: 0.61, tolerance: 0.33, unit: µV}
  - {quantity: "start of the significant period", value: -164, tolerance: 25, unit: ms}
  - {quantity: "end of the significant period", value: 742, tolerance: 75, unit: ms}
  - {quantity: "time of the peak", value: 133, tolerance: 25, unit: ms}
  criterion: >-
    Common EEG method on the ten electrodes, trials and baselines B-a and B-b as in onset-electrodes. Step
    2, model (3), amplitude ~ z_onset * group + z_confidence + (1 | participant/electrode). Step 3, the
    evidence ratio for a negative slope of onset in model (5), with the priors of fig3-confidence-effect.
    What model (5) is fitted to is open for the movement-onset results. (Y-a) The code, one model on the
    eleven confidence electrodes, correct trials, baseline -700 to -200 ms, window -40 to 227 ms (the
    confidence evidence ratio of 12.5 is the same in both sections, which suggests this); (Y-b) the
    Methods, the ten electrodes, trials and baseline of step 2, over the significant period found.
    Reproduced when, under one reading, a significant run longer than 50 ms with short onsets less
    negative overlaps -164 to 742 ms, the evidence ratio exceeds 3, and the four values are within
    tolerance; partially reproduced when the run and the ratio hold but a value is outside.
  datasets: [openneuro-ds004368]
- id: fig4-early-interaction
  statement: From -39 to 289 ms, amplitude depends less on movement onset time in SSD (0.33 µV) than in
    controls (0.67 µV).
  source: Results, Effect of movement onset, paragraph 1; Figure 4
  quote: >-
    the first interaction cluster ranged from −39 to 289 ms after movement onset, with moderate evidence
    (evidence ratio = 5.3). This interaction cluster was characterized by a lesser relationship between EEG
    amplitude and movement onset times among individuals with SSD (Effect of movement onset = 0.33 ± 0.76
    µV, see topography in Fig. 4 ), compared to control participants (Effect of movement onset = 0.67 ±
    0.71 µV).
  expected:
  - {quantity: "short minus long onsets, SSD", value: 0.33, tolerance: 0.40, unit: µV}
  - {quantity: "short minus long onsets, controls", value: 0.67, tolerance: 0.32, unit: µV}
  - {quantity: "start of the interaction", value: -39, tolerance: 25, unit: ms}
  - {quantity: "end of the interaction", value: 289, tolerance: 29, unit: ms}
  depends_on: [fig4-onset-effect]
  criterion: >-
    The onset by group term of model (3), as in fig4-onset-effect, with the same readings of the baseline
    and of model (5). Group effects are taken over 50 ms at the largest interaction F between -50 and 150
    ms (code, load_analysis.R). Reproduced when, under one reading, a significant run longer than 50 ms
    overlaps -39 to 289 ms, the effect is smaller in SSD, the evidence ratio for a positive onset by group
    coefficient exceeds 3, and the values are within tolerance; partially reproduced when the run, its
    direction and the evidence ratio hold but a value is outside.
  datasets: [openneuro-ds004368]
- id: fig4-late-interaction
  statement: From 484 to 688 ms the pattern reverses, with amplitude depending more on movement onset time
    in SSD (0.38 µV) than in controls (0.34 µV).
  source: Results, Effect of movement onset, paragraph 1; Figure 4
  quote: >-
    The second interaction cluster ranged from 484 to 688 ms after movement onset, with moderate evidence
    (evidence ratio in favor of the alternative hypothesis = 7.1). This second interaction cluster
    described the opposite pattern compared to the first one
  expected:
  - {quantity: "short minus long onsets, SSD", value: 0.38, tolerance: 0.34, unit: µV}
  - {quantity: "short minus long onsets, controls", value: 0.34, tolerance: 0.34, unit: µV}
  - {quantity: "start of the interaction", value: 484, tolerance: 49, unit: ms}
  - {quantity: "end of the interaction", value: 688, tolerance: 69, unit: ms}
  depends_on: [fig4-onset-effect]
  criterion: >-
    As fig4-early-interaction, with group effects at the largest interaction F after 300 ms (code). The
    code fits model (5) for this cluster over 500 to 750 ms (Y-a); Y-b uses the period found. The direction
    of the "alternative hypothesis" is open. (H-a) A steeper effect in SSD, a negative onset by group
    coefficient, as the text describes the cluster; (H-b) a positive coefficient, the one hypothesis the
    code tests. Both are shown and H-a is judged, as H-b would contradict the finding. Reproduced when,
    under one reading of baseline and model, a significant run longer than 50 ms overlaps 484 to 688 ms,
    the effect is larger in SSD, the evidence ratio under H-a exceeds 3 and the values are within
    tolerance; partially reproduced when the run and its direction hold but the ratio or a value does not.
  datasets: [openneuro-ds004368]
- id: fig4-confidence-covariate
  statement: With movement onset time in the model, confidence still affects fronto-central amplitude, from
    -47 to 133 ms.
  source: Results, Effect of movement onset, paragraph 1; Figure 4
  quote: >-
    in line with the previous analysis on confidence, there was a significant effect of the confidence
    covariate (depicted as light blue line in Fig. 4 ) from −47 to 133 ms (evidence ratio = 12.5)
  expected:
  - {quantity: "start of the confidence effect", value: -47, tolerance: 25, unit: ms}
  - {quantity: "end of the confidence effect", value: 133, tolerance: 25, unit: ms}
  depends_on: [fig4-onset-effect]
  criterion: >-
    The z_confidence term of model (3), as in fig4-onset-effect, FDR over samples. Reproduced when, under
    one reading of the baseline (B-a, B-b) and of model (5) (Y-a, Y-b), a significant run longer than 50 ms
    has its start and end within tolerance and the evidence ratio for a positive effect of confidence
    exceeds 3; partially reproduced when a run overlaps -47 to 133 ms with that evidence but a limit is
    outside.
  datasets: [openneuro-ds004368]
- id: figs2-timefreq-confidence-no-group-difference
  statement: The time-frequency contrast of high against low confidence on correct trials does not differ
    between SSD and controls at any frequency or time.
  source: Supplementary Information, section 2, Analysis of confidence for correct trials; Figure S2
  quote: >-
    We then conducted t-tests to compare the power of each frequency at each time sample between the two
    groups, while applying False-discovery rate (fdr-) correction for multiple comparisons. No effect of
    group resisted this correction with a corrected alpha level of 0.05.
  statistics:
  - test: t-tests between groups per frequency and time
    p: 0.05
    p_relation: ">"
    corrected: FDR
    n: 19 controls and 14 SSD
  criterion: >-
    A claim of absence. Per participant, log power with high minus low confidence, by a median split of
    correct trials; EEGLAB newtimef with Morlet wavelets, 165 linear frequencies from 4 Hz (3 cycles) to 45
    Hz (16.875 cycles), epochs -500 to 1000 ms (supplement). From the code (time_freq_confidence.m),
    channel 30 of the montage, which is Cz in the channel list of preprocessing.m (the supplement names no
    electrode), cycles [3 0.5], padratio 16, the default baseline, changes of mind before the response
    removed, and trials at the median counted as high. Two-sample two-sided t-tests across participants at
    each point and Benjamini-Hochberg FDR over the whole map. Reproduced when no point has an adjusted p
    under 0.05.
  datasets: [openneuro-ds004368]
- id: figs3-timefreq-correctness-no-group-difference
  statement: The time-frequency contrast of correct against incorrect responses does not differ between SSD
    and controls at any frequency or time.
  source: Supplementary Information, section 2, Analysis of correctness; Figure S3
  quote: >-
    We conducted the same time-frequency analysis for the contrast between correct and incorrect responses
    for control participants and patients with SSD but again found no significant differences after
    correcting for multiple comparisons.
  statistics:
  - test: t-tests between groups per frequency and time
    p: 0.05
    p_relation: ">"
    corrected: FDR
    n: 19 controls and 14 SSD
  criterion: >-
    A claim of absence, with the method of figs2-timefreq-confidence-no-group-difference and the contrast
    of correct and incorrect trials. The code (time_freq_accuracy.m) uses all trials of the cleaned file,
    with no exclusion of changes of mind; the supplement says "the same" analysis, so their exclusion is
    the main result and the code's selection the variant. Reproduced when no point has an adjusted p under
    0.05.
  datasets: [openneuro-ds004368]
EOF
P=paper/10.1038-s41537-023-00333-4.txt
echo "-- main text only"; python tools/claims_check.py claims/rouy-2023.yaml $P
echo "-- with supplement"; python tools/claims_check.py claims/rouy-2023.yaml $P $TMPDIR/supp.txt
grep -n "—\|–" claims/rouy-2023.yaml; grep -nwi rather claims/rouy-2023.yaml
python -c "
import yaml;c=yaml.safe_load(open('claims/rouy-2023.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')]);print([d for x in c for d in x.get('depends_on',[]) if d not in ids])"
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/rouy-2023.yaml` with 29 claims. It passes the schema, and all 29 quotes are found word for word, but only when the supplement's text is given to the checker too.

With only `paper/10.1038-s41537-023-00333-4.txt`, the checker reports 3 problems:
- **Two quotes:** the time-frequency claims, which appear only in the supplement PDF.
- **One interval bound:** -0.09, for confidence history.

With text extracted from that PDF added, it reports 0 problems. The workflow should supply that text as well.

**Text read**
- **Article:** the PubMed Central version (PMC9950441), including Methods and Table 1. No main-article PDF was supplied, so I viewed Figures 2 to 4 as images in the code repository.
- **Supplement:** the 3-page PDF.
- **Code:** the GitLab repository at commit 95875fb, plus the preregistration. I opened no data files.

**Counts**

| | Claims |
|---|---|
| Total | 29 |
| With quotes | 29 |
| With statistics | 22 |
| With criteria | 29 |
| With expected values | 24 |

The 14 EEG claims rest on ds004368, which the code names as the input to the EEG statistics. The 15 demographic and behavioural claims list both datasets.

**Details left open, with the readings named**
- **Electrode search:** whether the false discovery rate (FDR) correction runs within each electrode or over all electrodes from 0 to 500 ms; whether one significant sample or a run over 50 ms counts; and whether the region includes frontal electrodes.
- **Movement-onset baseline:** -1 to -0.5 s (Figure 4 and the code) or -700 to -200 ms (Methods).
- **Bayesian model for movement onset:** the code's single model on the confidence electrodes, or a model on the movement-onset cluster. The tested direction for the late interaction is also open.
- **Behavioural trials:** three possible trial sets, plus the denominators for changes of mind and for correct trials.
- **Confidence variability:** SD or variance.
- **Confidence against movement onset:** the model with or without stimulus signal.
- **Confidence history:** movement onset or click time, and the priors.

**Where the code departs from the Methods**
- The code keeps trials with confidence under 50% in the correctness analysis.
- It uses different priors for confidence.
- Its reason for excluding S04 (age) matches none of the paper's.

For the first two, the criteria follow the Methods and name the code's choice as a variant. The S04 mismatch is only noted in the opening comment.

The printed evidence ratios of 12000 and 16000 cannot come from the 4000 draws the Methods describe. Evidence ratios are therefore judged against the threshold of 3, not the printed value.

**Missing from the paper or its code**
- There are no scripts for this cohort's behavioural results or for the confidence-history model.
- The code says the questionnaire data are not shared, so the two Table 1 claims may be blocked.
- The README puts the full behavioural files and mouse trajectories on a separate server (mycore.core-cloud.net). Claims that need every trial before rejection may depend on them.

## End of run

36 turns, 6 minutes, $2.58 at API prices, result: success.
