# fuentes-guerra-2026 · claims · run 52570830799

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper; wc paper/*.txt; ls claims | head -50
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
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper; wc paper/*.txt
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

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +48001 paper/*.txt; cat schemas/claims.schema.json; ls papers papers/datasets | grep -i fuentes; cat papers/datasets/fuentes*
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is complete. Next is the linked OSF code, which should also hold the supplement the Results cite.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/osf; cd $TMPDIR/osf; T=ad6c91039e5f40bc9bebd8d998a27812
curl -sS -m 60 "https://api.osf.io/v2/nodes/e3gxj/?view_only=$T" | head -c 2500; echo; curl -sS -m 60 "https://api.osf.io/v2/nodes/e3gxj/files/osfstorage/?view_only=$T&page%5Bsize%5D=100" | head -c 6000; echo; curl -sS -m 60 "https://api.osf.io/v2/nodes/e3gxj/children/?view_only=$T" | head -c 1500
```

Result: the fetched text is not kept.

**Agent**

Network works. I'll list the whole tree, leaving `behavioral_data.zip` untouched since it is data.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
T="ad6c91039e5f40bc9bebd8d998a27812"
def walk(u):
    while u:
        d=json.load(urllib.request.urlopen(u,timeout=60))
        for f in d["data"]:
            a=f["attributes"]
            print(a["kind"],a["materialized_path"],a["size"],a["date_modified"],f["links"].get("download","").split("?")[0],flush=True)
            if a["kind"]=="folder":
                h=f["relationships"]["files"]["links"]["related"]["href"]
                walk(h.split("?")[0]+f"?view_only={T}&page[size]=100")
        u=d["links"].get("next")
walk(f"https://api.osf.io/v2/nodes/e3gxj/files/osfstorage/?view_only={T}&page[size]=100")
E
python3 -I $TMPDIR/ls.py
```

```
file /behavioral_data.zip 1062022 2025-12-11T09:51:20.062519 https://osf.io/download/up3sj/
folder /TASK/ None None 
file /TASK/myFun.py 4498 2025-12-11T10:33:06.724828 https://osf.io/download/693a9de2f456b0937c438c03/
file /TASK/startExperiment_eeg.py 5321 2025-12-11T10:33:07.811914 https://osf.io/download/693a9de36e2b6feeca8b2b6c/
file /TASK/randomizeDesign_cueds.py 26610 2025-12-11T10:33:07.848823 https://osf.io/download/693a9de37aa2cacd3b8b2d9c/
file /TASK/myMutualInformationFunCarlos.py 4213 2025-12-11T10:33:12.858447 https://osf.io/download/693a9de84f36f80ee8438fee/
file /TASK/prac_maintask.py 15263 2025-12-11T10:33:13.022678 https://osf.io/download/693a9de8185cba7500ca63ab/
file /TASK/run_maintask_eeg_neut.py 16479 2025-12-11T10:33:13.034711 https://osf.io/download/693a9de890e894b8cbca6096/
file /TASK/run_maintask_eeg.py 17799 2025-12-11T10:33:14.778014 https://osf.io/download/693a9dea318520e4bd8b2778/
file /TASK/randomizeDesign_neutrals.py 18483 2025-12-11T10:33:14.954777 https://osf.io/download/693a9deab19dd792f5ca60cb/
file /TASK/designfiles.zip 591456 2025-12-11T10:34:32.334934 https://osf.io/download/693a9e38185cba7500ca63cf/
file /TASK/stimuli.zip 53520591 2025-12-11T10:36:54.946558 https://osf.io/download/693a9ec698496e9d328b27f4/
folder /ANALYSES_SCRIPTS/ None None 
folder /ANALYSES_SCRIPTS/EEG/ None None 
folder /ANALYSES_SCRIPTS/EEG/preprocessing/ None None 
file /ANALYSES_SCRIPTS/EEG/preprocessing/get_3_prs_eeg_usableTrialsEEG_adapted.m 3890 2025-12-11T11:56:54.107569 https://osf.io/download/693ab185aa51bf773bca62b4/
file /ANALYSES_SCRIPTS/EEG/preprocessing/get_3_1_prs_eeg_usableTrialsEEG_adapted_probe.m 3607 2025-12-11T11:56:54.127355 https://osf.io/download/693ab186f2ec766ef3ca63b9/
file /ANALYSES_SCRIPTS/EEG/preprocessing/get_1_prd_eeg_cutOutAndPreprocess_adapted.m 17489 2025-12-11T11:56:54.086040 https://osf.io/download/693ab186162857c187ca6248/
file /ANALYSES_SCRIPTS/EEG/preprocessing/get_1_1_prd_eeg_cutOutAndPreprocess_adapted_probe.m 16849 2
[... 19 more lines not kept]
```

**Agent**

The supplement (one figure) is here. I'm fetching it and the scripts, and skipping the files that hold data: the zips, the JASP files and the `glmms` workspace.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code; T=ad6c91039e5f40bc9bebd8d998a27812
python3 -I $TMPDIR/ls.py | grep '^file' | grep -E '\.(m|py|R|png) ' | while read -r l; do u=${l##* }; p=${l#file /}; n=$(echo "$p" | sed -E 's/\.(m|py|R|png) .*/.\1/; s#.*/##; s/ /_/g'); curl -sSL -m 120 -o "$TMPDIR/code/$n" "$u?view_only=$T"; done
echo $TMPDIR; wc $TMPDIR/code/*; cd $TMPDIR/code; cat get_6_cr_decoding*.m GA_6_cr_decoding*.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat get_prs_eeg_ERP_adapted.m GA_prs_eeg_ERP_adapted.m hddm_model_creation.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat get_6_cr_topo*.m GA_6_cr_topo*.m; cat get_3_prs*.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; head -c 29000 get_1_prd*.m; cat get_2*.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; head -c 24000 Experiment*.R
```

```
/tmp/claude-1001
   489   3268 152064 /tmp/claude-1001/code/Animacy_decoding_run_separately_for_left_and_right_cue_trials_and_averaged_out.png
   895   3304  32269 /tmp/claude-1001/code/Experiment_ExoEEG_behav_neutlat.R
   124    471   4574 /tmp/claude-1001/code/GA_6_cr_decoding_animatevsinanimate_adapted.m
   108    398   3938 /tmp/claude-1001/code/GA_6_cr_topography_decoding_animatevsinanimate_adapted.m
   157    596   5990 /tmp/claude-1001/code/GA_prs_eeg_ERP_adapted.m
   423   1577  16849 /tmp/claude-1001/code/get_1_1_prd_eeg_cutOutAndPreprocess_adapted_probe.m
   455   1698  17489 /tmp/claude-1001/code/get_1_prd_eeg_cutOutAndPreprocess_adapted.m
   114    466   3982 /tmp/claude-1001/code/get_2_prs_eeg_ica_adapted.m
    99    369   3607 /tmp/claude-1001/code/get_3_1_prs_eeg_usableTrialsEEG_adapted_probe.m
   100    373   3890 /tmp/claude-1001/code/get_3_prs_eeg_usableTrialsEEG_adapted.m
   166    640   6610 /tmp/claude-1001/code/get_6_cr_decoding_animatevsinanimate_adapted.m
   248   1070  10547 /tmp/claude-1001/code/get_6_cr_topography_decoding_animatevsinanimate_adapted.m
   205    758   7831 /tmp/claude-1001/code/get_prs_eeg_ERP_adapted.m
   134    472   4580 /tmp/claude-1001/code/hddm_model_creation.py
   109    454   4498 /tmp/claude-1001/code/myFun.py
   120    483   4213 /tmp/claude-1001/code/myMutualInformationFunCarlos.py
   368   1218  15263 /tmp/claude-1001/code/prac_maintask.py
   491   2035  26610 /tmp/claude-1001/code/randomizeDesign_cueds.py
   370   1529  18483 /tmp/claude-1001/code/randomizeDesign_neutrals.py
[... 296 more lines not kept]
```

```
%% EEG ERP Analysis: Congruent vs. Incongruent
% This script is a cleaned and anonymized version for sharing purposes, based on the original script (used for the analyses) adapted in MARCH'25 by Águeda Fuentes-Guerra Toral ([removed: an e-mail address]) from a preexisting script by Freek van Ede ([removed: an e-mail address]).
% Purpose: Processes epoched EEG data to compute and plot Event-Related Potentials (ERPs)
% for congruent and incongruent conditions, including lateralized effects.


%Clean workspace
clc;
clear;
close all;

%% 1. CONFIGURATION & PATHS
% -------------------------------------------------------------------------
% Path setup - Update these to your local environment
data_root       = './data'; 
fieldtrip_path  = './fieldtrip-20201229';
brewer_path     = './DrosteEffect-BrewerMap-3.2.5.0';

addpath(fieldtrip_path);
addpath(brewer_path);
[... 478 more lines not kept]
```

```
%% EEG Decoding Analysis: Animate vs. Inanimate Topography
% This script is a cleaned and anonymized version for sharing purposes, based on the original script (used for the analyses) adapted in April 2025 by Águeda Fuentes-Guerra Toral ([removed: an e-mail address]) from a preexisting script by Freek van Ede.
% Purpose: Performs a leave-one-out decoding analysis using Mahalanobis distance 
% across the scalp to identify spatial topographies of object category decoding.

clc
clear all
close all

%% 1. CONFIGURATION & PATHS
% -------------------------------------------------------------------------
% Replace these paths with your local directories
data_root       = './data'; 
fieldtrip_path  = './fieldtrip-20201229';
brewer_path     = './DrosteEffect-BrewerMap-3.2.5.0';

addpath(fieldtrip_path);
addpath(brewer_path);
ft_defaults; % Initialize FieldTrip

[... 439 more lines not kept]
```

```
% This script was adapted in JAN'25 by Águeda Fuentes-Guerra Toral ([removed: an e-mail address])
% from a preexisting script by Freek van Ede ([removed: an e-mail address]) to analyze exo_EEG experiment.


% Clean workspace and console
clc;
clear all;
close all;

%% --- Configuration & Path Setup (User Must Edit) ---
% Set the base data path. THIS PATH MUST BE EDITED BY THE USER
% to point to the root directory containing 'eeg_data' and 'behavioral_data'.
basedatapath = 'PATH/TO/YOUR/EXPERIMENT/ROOT'; 

% Relative paths to be used within the script
eeg_raw_data_rel_path = 'PATH/TO/YOUR/EXPERIMENT/ROOT/raw_data';
eeg_processed_data_rel_path = 'PATH/TO/YOUR/EXPERIMENT/ROOT/processed_data';
behav_data_rel_path = 'behavioral_data';

% FieldTrip directory. THIS PATH MUST BE EDITED BY THE USER
[... 551 more lines not kept]
```

```
# This script was written by Águeda Fuentes-Guerra Toral ([removed: an e-mail address]) - University of Granada
# Behavioral analyses for the EXO_EEG
# DEC 2025

#############################                          
######    PACKAGES     ######                          
#############################                          
library(tidyverse)                                     
library(reshape2)                                      
library(car)                                           
library(BayesFactor)                                   
library(lsr)                                           
library(rstatix)                                       
library(kableExtra)
library(plotrix)
# library(ggdist)
# library(gghalves)
# source("archive/R_rainclouds.R")

############################                           
[... 610 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; tail -c +24001 Experiment*.R; diff get_1_prd*.m get_1_1*.m | head -80; diff get_3_prs*.m get_3_1*.m
```

```
dv = ACC,                                             
  wid = subject,                                       
  within = c(cueing),
  effect.size = "pes")


clean_ACC_long <- clean_ACC_df %>%                         
  melt(measure.vars = "acc", id.vars = c(               
    "cueing",                                   
    "subject"                                          
  )) %>%                                               
  dcast(subject + cueing ~ ., fun = mean)
names(clean_ACC_long)[ncol(clean_ACC_long)] <- "acc" 

#plot accuracy scores incluing neutrals
library("ggpubr")
p <- ggplot(clean_ACC_long, aes(x = cueing, y = acc, fill = cueing)) +
  scale_fill_manual(
    values = c("#006FAA", "#A3C8DF", "#CC99BB"),
    name = "Retro-cueing",
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -nE "trigger|setData|\+ ?[1236]\b|jitter|leftRight|cueing|congru|image_left|catch" run_maintask_eeg.py | head -90; echo ----; grep -nE "leftRight|cueing|congru|catch|animate|image_left|range\(" randomizeDesign_cueds.py | head -90
```

```
48:    eegtriggers = True  # send triggers to EEG (via parallel port, note: consistent delay of 25 ms in Faraday Cage 2 [FA2] lab)?
50:    if eegtriggers:
51:        trigger_on_time = .01 # keep in mind the sampling rate (recording at 2000 Hz, so triggers should be well registered)
53:    def send_trigger(trigger_code, trigger_on_time):
54:        parallel.setData(trigger_code)
55:        core.wait(trigger_on_time)
56:        parallel.setData(0) # 0 (reset)
57:        print(trigger_code) 
83:                        "cueing",
85:                        "catch",
86:                        "cueing_location",
87:                        "leftRight",
88:                        "image_left",
150:        cueing_list = list(data.cueing)
151:        leftright_list = list(data.leftRight)
153:        catch_list = list(data.catch)
156:        image_left_list = list(data.image_left)
189:            print('------- Starting Trial #' + str(trial+1) + ' out of ' + str(trials_total) + '-------')
193:            cueing = int(cueing_list[trial])
196:            catch = catch_list[trial]
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cp $TMPDIR/code/Animacy*.png $TMPDIR/supp.png; file $TMPDIR/supp.png; ls claims/fuentes* docs/archives.md; cat papers/fuentes-guerra-2026.yaml 2>/dev/null | head -60; git log --stat -1 | head -30
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/Animacy_decoding_run_separately_for_left_and_right_cue_trials_and_averaged_out.png"
}
```

```
/tmp/claude-1001/supp.png: PNG image data, 594 x 587, 8-bit/color RGBA, non-interlaced
ls: cannot access 'claims/fuentes*': No such file or directory
docs/archives.md
commit 7e2060bf4b2549803b4ff88a80665ece9241e367
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Tue Dec 29 12:05:40 2026 -0500

    Paper match for OPENNEURO:ds007180: matched
    
    From attempt/openneuro-ds007180 (docs/pipeline.md, step 1).

 .github/ISSUE_TEMPLATE/author-response.yml         |     88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |     39 +
 .github/ISSUE_TEMPLATE/outside-run.yml             |     22 +
 .github/ISSUE_TEMPLATE/run-request.yml             |     54 +
 .github/workflows/attempt.yml                      |     63 +
 .github/workflows/check.yml                        |    246 +
 .github/workflows/colab.yml                        |     80 +
 .github/workflows/intake.yml                       |    117 +
 .github/workflows/manifest.yml                     |     92 +
[... 13 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 200,300p run_maintask_eeg.py; sed -n 306,445p run_maintask_eeg.py; grep -niE "reref|refchannel|implicit" *.m; sed -n 28,48p randomizeDesign_cueds.py; sed -n 262,420p randomizeDesign_cueds.py | grep -vE '^\s*$' | cut -c1-170
```

```
image_right = image_right_list[trial]
            target = target_list[trial]
            respcorr = respcorr_list[trial]

            # Set color of placeholders and images and assign triggers
            
            if (cueing==0) & (color==0) & (leftright==0):
                image_L.color=[0.3,0.8,0.4] #green
                rect_left.color = [0.3,0.8,0.4] #green
                image_R.color=[0.9,0.5,0] #orange
                rect_right.color=[0.9,0.5,0] #orange

                cuetrig=10
       
            elif (cueing==0) & (color==1) & (leftright==1):
                image_L.color=[0.3,0.8,0.4]
                rect_left.color = [0.3,0.8,0.4] #green
                image_R.color=[0.9,0.5,0]
                rect_right.color=[0.9,0.5,0] #orange

[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 1,75p get_1_1*.m | head -5; sed -n 85,150p get_1_1*.m; grep -n "neutral\|cueing_location\|xCatch" run_maintask_eeg_neut.py | head -20; sha256sum *.m *.R hddm*.py | cut -c1-12,65-
```

```
% This script was adapted in JAN'25 by Águeda Fuentes-Guerra Toral ([removed: an e-mail address])
% from a preexisting script by Freek van Ede ([removed: an e-mail address]) to analyze exo_EEG experiment.


% Clean workspace and console
    hdr = ft_read_header(filename);
    disp('Header Information:');
    disp(hdr);
    
    % Cut out relative to the retrocue
    values2use  = {'S 13', 'S 23', 'S 33', 'S 43', 'S 53', 'S 63', 'S 73', 'S 83', 'S 93', 'S103', 'S113', 'S123'}; % all these triggers correspond with the probe (cued, uncued, neutral)
    prestim = -0.5;
    poststim = 2;
    
    cfg = [];
    cfg.dataset = filename;
    cfg.trialdef.eventtype  = 'Stimulus';
    cfg.trialdef.eventvalue = values2use;
    cfg.trialdef.prestim    = -prestim;
    cfg.trialdef.poststim   = poststim;
[... 69 more lines not kept]
```

**Agent**

I have what I need, so I'm writing the file.

**Agent calls Bash**

```bash
cat > claims/fuentes-guerra-2026.yaml <<'E'
# Claims for Fuentes-Guerra Toral et al. (2026), "Exogenously Driven Neural Reactivation of Spatially
# Matching Visual Working-Memory Contents", eNeuro, doi:10.1523/eneuro.0076-26.2026.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
#
# Text read: the full text served by PubMed Central (PMC13075773, open access JATS), with its
# Methods, legends and Table 1. No PDF was supplied, so Figures 1 to 4 were read through their
# legends only. The paper's "Supplementary Materials" are one figure in its OSF project (animacy
# decoding run separately for left and right cue trials), read there.
#
# Code read: the OSF project the paper links (osf.io/e3gxj, view-only link in the paper; it has no
# commits, files dated 2025-12-11 to 2026-03-04), read 2026-12-29. Files named in the criteria, with
# the start of their SHA-256:
#   get_1_prd_eeg_cutOutAndPreprocess_adapted.m (6fb53357a0f5) and its probe twin get_1_1 (3a3cf90a64bb)
#   get_2_prs_eeg_ica_adapted.m (01a448e08e46)
#   get_3_prs_eeg_usableTrialsEEG_adapted.m (2158e716dfd3) and its probe twin get_3_1 (2ed70003be68)
#   get_6_cr_decoding_animatevsinanimate_adapted.m (0e97287a11bf), GA_6_cr_decoding (7f3d1ff28e1e)
#   get_6_cr_topography_decoding (9ac2771c7726), GA_6_cr_topography_decoding (fd01d23d672a)
#   get_prs_eeg_ERP_adapted.m (65b9b1d34365), GA_prs_eeg_ERP_adapted.m (c7497cda33db)
#   Experiment_ExoEEG_behav_neutlat.R (a4367e290444), hddm_model_creation.py (664217ac38c7)
#   and the task scripts under TASK/. Not opened, as they hold data or results: behavioral_data.zip,
#   the two .jasp files, the R workspace "glmms", designfiles.zip and stimuli.zip.
#
# Data the paper used. 35 volunteers, 25 analysed (18 female, 7 male, mean age 23). Excluded: 1 for
# triggers, 1 for noisy EEG, 8 for accuracy below 60%. The code names the 25 kept as exo_eeg 1, 4, 5,
# 6, 7, 8, 10, 12, 13, 14, 17, 20, 21, 22, 23, 24, 26, 27, 28, 30, 31, 32, 33, 34, 35, and the
# excluded as 3 (triggers), 15 (electrodes) and 2, 9, 11, 16, 18, 19, 25, 29 (behaviour). One session:
# two runs of 299 trials (280 regular, 19 catch) with one placeholder cued, then a neutral run of 206
# trials (200 regular, 6 catch) with both cued. The neutral run is in no analysis below. Trial:
# encoding display 1000 ms (one animate and one inanimate image, one on orange and one on green),
# delay 500 ms, retro-cue 50 ms, 200 to 300 ms, central probe 1200 ms, bimanual response.
# EEG: 63 channels, 500 Hz, online reference Cz, ground Fpz.
#
# Codes, from the paper's scripts. Triggers are a condition (10 to 80) plus 1 at encoding, 2 at the
# retro-cue, 3 at the probe and 6 at a catch probe. Congruent 10, 20, 50, 80; incongruent 30, 40, 60,
# 70; neutral 90 to 120. Cue on the left 10, 40, 60, 80; on the right 20, 30, 50, 70. In the
# behavioural files cueing is 0 congruent, 1 incongruent, 2 neutral; leftRight is the side of the cue
# (0 left, 1 right); the task script fills cueing_location with the side of the probed item, not of
# the cue. Image numbers 1 to 900, 2001 to 2183 and 5001 to 5209 are animate; 901 to 1800, 3001 to
# 3209 and 4001 to 4183 are inanimate. A trial with no response is logged as incorrect, RT 1.2 s.
#
# Left open by the paper and its code for every EEG claim: the ICA components removed and the trials
# rejected were chosen by eye, and the lists are not among the scripts. The criteria name the readings.
schema_version: 2
paper: doi:10.1523/eneuro.0076-26.2026
claims:
- id: fig2ab-rt-cueing-effect
  statement: Participants respond faster when the probe tests the item at the cued location
    (congruent, mean 678 ms) than when it tests the other item (incongruent, 715 ms), a cueing
    effect of -37 ms.
  source: Results, Retrospective selection of spatially matching memories affects performance,
    paragraph 1; Figure 2A and 2B
  quote: participants responded significantly faster on congruent trials ( M = 678 ms; SD = 99 ms)
    compared with incongruent trials ( M = 715 ms; SD = 98 ms; Fig. 2 A , left top panel). The
    average cueing effect (congruent–incongruent trials) was −37 ms (SE = 4.28 ms
  statistics:
  - test: Type 3 Wald chi-square test on a generalized linear mixed model, main effect of cueing
    statistic: χ²(1, N = 25) = 31.21
    p: 0.001
    p_relation: "<"
    n: 25 participants
  expected:
  - quantity: mean RT, congruent trials
    value: 678
    tolerance: 67.8
    unit: ms
  - quantity: mean RT, incongruent trials
    value: 715
    tolerance: 71.5
    unit: ms
  - quantity: mean cueing effect, congruent minus incongruent
    value: -37
    tolerance: 4.28
    unit: ms
  criterion: Regular (noncatch) trials with a correct response, congruent and incongruent only
    (Methods, GLMMs), of the 25 participants kept. The means are taken per participant and condition,
    then over participants, and the effect is the mean of the participants' differences
    (Experiment_ExoEEG_behav_neutlat.R). The test is a Type 3 Wald chi-square on cueing in a mixed
    model of single-trial RT with cueing as fixed effect and random intercepts and cueing slopes for
    participants and for trials (Results; the code's M5, trial being the trial number in the run). The
    family is not in the text; the code uses an inverse Gaussian with identity link and
    sum-to-zero contrasts, and is followed. The paper gives no RT trimming for this analysis and the
    code fits the untrimmed trials; dropping RTs below 200 ms or above 1200 ms, which the script does
    for another table, is a variant. Reproduced when cueing has p < 0.05 with congruent faster and the
    three values are within tolerance; partially reproduced when the test holds and a value does not.
    The tolerance of the effect is its reported SE. The SDs of the means are spreads between
    participants, not uncertainties of the mean, so the means have 10%.
- id: fig2cd-accuracy-no-cueing-effect
  statement: Cueing does not significantly change accuracy, which is high for congruent (0.90) and
    incongruent (0.89) trials.
  source: Results, Retrospective selection of spatially matching memories affects performance,
    paragraph 2; Figure 2C and 2D
  quote: the main effect of cueing on accuracy scores was not statistically significant ( χ 2 (1, N =
    25) = 2.12; p = 0.145) ... participants achieved high accuracy in both conditions
  statistics:
  - test: Type 3 Wald chi-square test on a generalized linear mixed model, main effect of cueing
    statistic: χ²(1, N = 25) = 2.12
    p: 0.145
    n: 25 participants
  expected:
  - quantity: mean accuracy, congruent trials
    value: 0.90
    tolerance: 0.09
    unit: proportion correct
  - quantity: mean accuracy, incongruent trials
    value: 0.89
    tolerance: 0.089
    unit: proportion correct
  - quantity: mean cueing effect on accuracy, congruent minus incongruent
    value: 0.008
    tolerance: 0.004
    unit: proportion correct
  criterion: A claim of absence, judged on the paper's test. Regular (noncatch) congruent and
    incongruent trials of the 25 participants (Methods, GLMMs), a missing response counting as
    incorrect (task script). A mixed model of single-trial accuracy with cueing as fixed effect and a
    random intercept for participants (Results), binomial with logit link (the code's M1_acc; the text
    does not name the family), and a Type 3 Wald chi-square on cueing. The means are over participants'
    values. Reproduced when the test gives p of 0.05 or more and the values are within tolerance;
    partially reproduced when the test finds no effect and a value is out; not reproduced when p < 0.05.
    The tolerance of the effect is its reported SE; the means have 10%, as their SDs are spreads
    between participants. The deposited script runs its last Wald test on an RT model (M2), not
    on an accuracy model; the text is followed.
- id: accuracy-bayes-factor
  statement: The Bayes factor for a cueing effect on accuracy (BF10 = 0.28) is moderate evidence for
    no effect.
  source: Results, Retrospective selection of spatially matching memories affects performance,
    paragraph 2
  quote: we computed the Bayes factor (BF 10 ) derived from the BIC comparison between the experimental
    model and a null model (intercept-only). This yielded a BF 10 = 0.28, which indicates moderate
    evidence in favor of the null hypothesis
  expected:
    quantity: BF10, cueing model against null model, accuracy
    value: 0.28
    tolerance: 0.028
  criterion: BF10 = exp((BIC of the null model minus BIC of the cueing model) / 2), the BIC
    approximation of Wagenmakers (2007) that the Results cite for the RT models, with the accuracy
    model and trials of fig2cd-accuracy-no-cueing-effect. The deposited code has no null model for
    accuracy, and "intercept-only" can be read as (a) cueing removed and the random intercept for
    participants kept, or (b) no predictor and no random effect. Reading (a) is the main one, as it
    differs from the cueing model by cueing alone. The number of observations in the BIC is taken as
    the number of trials, as lme4 does. Reproduced when BF10 is within tolerance under one reading;
    partially reproduced when it is not but lies below 1/3, the usual bound of moderate evidence.
- id: table1-hddm-model-selection
  statement: Of three drift diffusion models, in which cueing changes drift rate and nondecision time,
    drift rate only, or nondecision time only, the authors select the drift-rate-only model, whose DIC
    (-3,806.83) is the closest to zero.
  source: Methods, HDDM, paragraph 3; Table 1; Results, Retrospective selection of spatially matching
    memories affects performance, paragraph 3
  quote: we selected the second model as the most parsimonious model for interpretation ( Table 1 )
    since it was closest to zero
  expected:
  - quantity: DIC, model 1 (drift rate and nondecision time)
    value: -4078.29
    tolerance: 407.829
  - quantity: DIC, model 2 (drift rate only)
    value: -3806.83
    tolerance: 380.683
  - quantity: DIC, model 3 (nondecision time only)
    value: -4079.76
    tolerance: 407.976
  criterion: The three models fitted as in fig2ef-drift-rate. The rule for choosing has two readings.
    (a) The one the Methods state, the DIC closest to zero with differences above 5. (b) The lowest DIC,
    which is what hddm_model_creation.py picks and the usual meaning of a best fit; on the paper's own
    Table 1 it picks model 3, not model 2. The claim is judged on (a), as the Methods come before
    the code, and (b) is shown beside it. Reproduced when the three DICs are within tolerance and model 2
    is above both others by more than 5; partially reproduced when only the order holds. The notes must
    say which model (b) selects, as the 10% tolerances are wider than the differences between models.
    The code writes the DIC of the last of four chains; whether Table 1 holds that or a DIC over all
    chains is not stated, and both are shown.
- id: fig2ef-drift-rate
  statement: Evidence accumulates faster in congruent than in incongruent trials, the drift rate being
    lower for incongruent trials by about 0.31.
  source: Results, Retrospective selection of spatially matching memories affects performance,
    paragraph 3; Figure 2E and 2F
  quote: We found a main effect of cueing ( b = −0.315; 95% HDI = [−0.369, −0.264]; pd = 100%) ... and
    suggesting that evidence accumulation was faster in congruent compared with incongruent trials (
    Fig. 2 E ). The average cueing effect (congruent–incongruent trials) was 0.313 (posterior SD =
    0.028
  statistics:
  - about: effect of cueing on drift rate, incongruent against congruent
    test: hierarchical drift diffusion model, 95% highest density interval
    statistic: b = -0.315, pd = 100%
    ci:
      level: 0.95
      low: -0.369
      high: -0.264
    n: 25 participants
  expected:
  - quantity: effect of cueing on drift rate, incongruent relative to congruent (b)
    value: -0.315
    tolerance: 0.051
  - quantity: mean cueing effect on drift rate, congruent minus incongruent
    value: 0.313
    tolerance: 0.028
  criterion: Regular congruent and incongruent trials, correct and incorrect, RT in seconds, RTs
    below 200 ms excluded (Methods, HDDM). hddm_model_creation.py also drops RTs of 1.2 s or more, which
    are the trials with no response, and is followed; the Methods do not mention it, and keeping them
    is a variant. HDDMRegressor with v ~ C(cueing), congruent as reference, response coded by accuracy,
    p_outlier 0.05, four chains of 10,000 samples, burn-in 1,000, thinning 2 (Methods and code), R-hat
    below 1.05. The effect is the posterior mean of the cueing coefficient over the pooled chains, with
    its 95% highest density interval. Reproduced when the interval excludes zero, drift is lower for
    incongruent trials and both values are within tolerance; partially reproduced when the interval
    excludes zero in that direction and a value is out. Tolerances are the nearer bound of the reported
    interval and the reported posterior SD.
- id: fig3a-animacy-decoding
  statement: After the retro-cue, the animacy of the memorized item at the cued location can be decoded
    above chance from posterior electrodes, in a cluster from 128 to 520 ms after cue onset.
  source: Results, Exogenous retro-cues selectively revive neural traces of spatially matching WM
    content, paragraph 1; Figure 3A
  quote: The cluster-based permutation test revealed a significant positive cluster from 128 to 520 ms
    after cue onset, indicating above-chance animacy decoding over posterior electrodes following cue
    presentation
  statistics:
  - test: cluster-based permutation test, two-sided dependent-sample t test, 10,000 permutations
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 25 participants
  expected:
  - quantity: start of the significant positive cluster after cue onset
    value: 128
    tolerance: 12.8
    unit: ms
  - quantity: end of the significant positive cluster after cue onset
    value: 520
    tolerance: 52
    unit: ms
  criterion: >-
    Preprocessing (Methods, EEG data acquisition and preprocessing, with get_1, get_2 and get_3).
    Epochs of -500 to 1500 ms around the retro-cue, demeaned, 500 to 250 Hz by keeping every second
    sample; noisy channels replaced by the mean of the neighbours that get_1 lists per participant;
    runica (50 components in the code), eyeblink and horizontal eye movement components removed; trials
    of excessive variance rejected on unfiltered, 4 to 7 Hz and 8 to 30 Hz data. No re-referencing is
    mentioned in the text or present in the code, so the Cz reference is kept.
    Decoding (Methods, MVPA, with get_6_cr_decoding). Trials with one placeholder cued, congruent and
    incongruent together. The text does not say whether catch trials are used; the code keeps them, as
    they differ only from the probe on. Class is the animacy of the item at the cued side. Equal numbers
    of trials drawn at random from animate left, animate right, inanimate left and inanimate right. Channels
    Pz, P3, P5, P7, P4, P6, P8, Oz, O1, O2, POz, PO3, PO4, PO7, PO8. Leave one trial out; at each time
    the Mahalanobis distance of the test trial to the mean of the other class minus that to the mean of
    its own class, averaged over trials. The code settles what the text omits, namely the baseline of
    -250 to 0 ms, the 30 Hz low-pass, the covariance over all training trials at that time point with
    1e-6 added to its diagonal, and the 100 ms moving mean over each participant's time course before the
    test.
    Test (Methods, Cluster-based permutation tests, with GA_6_cr_decoding). Participants' time courses
    against zero, dependent-sample t, cluster-forming alpha 0.05, sum of t, 10,000 permutations, over 0
    to 600 ms (the code's window; the text gives none).
    Reproduced when a positive cluster with p < 0.05 has both bounds within tolerance; partially
    reproduced when a positive cluster with p < 0.05 overlaps 128 to 520 ms and a bound is out; not
    reproduced when there is none.
    Open, with the readings to run. (1) Sampling rate of the decoding, 250 Hz (Methods) or a further
    resampling to 128 Hz (code); 250 Hz is the main one, and the reported bounds are multiples of its 4 ms
    step. (2) Components and trials, chosen by eye and not listed. The readings are a selection that
    follows the described steps by a stated rule, aiming at the reported mean of 770 trials left (287
    congruent, 285 incongruent, 198 neutral), which is the main one, and no trial rejection. (3) The
    level of the two-sided cluster test, 0.05 for the positive clusters alone (code, main) or 0.025. The
    random draw of trials is seeded in the code (MATLAB rng(1)); in other software any seed is a
    standard choice, and the spread over several seeds is reported.
- id: fig3a-preprobe-decoding
  statement: Animacy decoding of the cued item is already above chance before the probe, in the mean
    Mahalanobis distance from 0 to 250 ms after the cue.
  source: Results, Exogenous retro-cues selectively revive neural traces of spatially matching WM
    content, paragraph 1
  quote: a one-sample t test on the mean Mahalanobis distance within the preprobe interval (0–250 ms)
    confirmed that animacy decoding was already significantly above chance ( t (24) = 2.174; p =
    0.0398)
  statistics:
  - test: one-sample t test
    statistic: t(24) = 2.174
    p: 0.0398
    n: 25 participants
  criterion: The decoding time courses of fig3a-animacy-decoding, under the readings named there,
    averaged per participant from 0 to 250 ms after the cue and compared with zero by a one-sample t
    test (Results). The text does not give the sides; the reported p is the two-sided one for t(24) =
    2.174, so the test is two-sided. No code for this test is deposited, and the text does not say
    whether the 100 ms moving mean of the group script was applied first. The readings are (a) smoothed
    time courses, those of Figure 3A, and (b) unsmoothed ones. Reading (a) is the main one, but it lets
    samples up to 50 ms after the interval, when a probe can be on the screen, into the mean, so (b)
    must be shown. Reproduced when the mean is above zero with p < 0.05; not reproduced otherwise.
- id: suppl-decoding-by-cue-side
  statement: Animacy decoding holds when it is run separately for left-cue and right-cue trials and then
    averaged, with a significant cluster from 200 to 1,000 ms after the cue, so cue side does not
    account for it.
  source: Results, Exogenous retro-cues selectively revive neural traces of spatially matching WM
    content, paragraph 1; supplementary figure in the OSF project
  quote: the complementary analysis—in which decoding was performed separately for right- and left-cue
    trials within each animacy class and subsequently averaged—also revealed a significant cluster
    between 200 and 1,000 ms
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 25 participants
  expected:
  - quantity: start of the significant positive cluster after cue onset
    value: 200
    tolerance: 20
    unit: ms
  - quantity: end of the significant positive cluster after cue onset
    value: 1000
    tolerance: 100
    unit: ms
  criterion: As fig3a-animacy-decoding, with the same readings, but the leave-one-out decoding is run
    within left-cue trials and within right-cue trials, animate against inanimate, and the two time
    courses are averaged per participant (Methods, MVPA, paragraph 1). No code for it is deposited. The
    average gives each side equal weight, which equals pooling the trials when the four conditions are
    balanced. The cluster test must run beyond the 600 ms of the deposited script to give the reported
    end; the supplementary figure shows 0 to 1000 ms, with the cluster reaching its edge, so 0 to 1000
    ms is the main window. The other reading is 0 ms to the end of the epoch, 1500 ms. The threshold for
    significance is the paper's p < 0.05 (Figure 3A legend). Reproduced when a positive cluster with p <
    0.05 has both bounds within tolerance; partially reproduced when a positive cluster with p < 0.05
    overlaps 200 to 1000 ms and a bound is out; not reproduced when there is none.
- id: suppl-preprobe-decoding-by-cue-side
  statement: With left-cue and right-cue trials decoded separately and averaged, animacy decoding is
    also above chance in the preprobe interval.
  source: Results, Exogenous retro-cues selectively revive neural traces of spatially matching WM
    content, paragraph 1
  quote: the mean Mahalanobis distance remained significantly above chance when focusing specifically on
    the preprobe interval ( t (24) = 2.464; p = 0.0211
  statistics:
  - test: one-sample t test
    statistic: t(24) = 2.464
    p: 0.0211
    n: 25 participants
  criterion: The time courses of suppl-decoding-by-cue-side, averaged and tested as in
    fig3a-preprobe-decoding (0 to 250 ms, two-sided one-sample t test against zero), with the same two
    readings, smoothed (main) and unsmoothed. Reproduced when the mean is above zero with p < 0.05; not
    reproduced otherwise.
- id: fig3b-searchlight-posterior
  statement: In a searchlight over all electrodes, the decoding of the cued item's animacy comes
    predominantly from posterior electrodes.
  source: Results, Exogenous retro-cues selectively revive neural traces of spatially matching WM
    content, paragraph 1; Figure 3B
  quote: The searchlight decoding analysis corroborated a predominantly posterior contribution to this
    decoding ( Fig. 3 B )
  criterion: >-
    The decoding of fig3a-animacy-decoding repeated for each of the 63 electrodes with its immediate
    neighbours, one for electrodes on the edge and two for the others (Methods, MVPA, paragraph 3),
    taken from the neighbour list in get_6_cr_topography_decoding. That list is by channel number, so its
    channel order must be checked against the data's; entries that contradict the Methods (such as P6,
    listed with P4 and itself) are followed as the code has them and named. The code applies a surface
    Laplacian first (ft_scalpcurrentdensity, order 2, before the ICA components are removed) and balances
    animate against inanimate without regard to cue side. The Methods mention no Laplacian and say "the
    same decoding analysis as above", so the main result has no Laplacian and four balanced conditions, and
    the code's choices are a variant. The map is the mean over participants of the continuous distance,
    averaged over the cluster window. The Results, the Figure 3A legend and the code give 128 to 520 ms
    (main); the Figure 3B legend gives 128 to 504 ms (the other reading).
    The paper reports no test and no measure of "predominantly posterior", which is a gap to record as a
    deviation. Two readings follow from what it does define. (a) The mean over the 15 posterior channels of
    interest (Methods) exceeds the mean over the other 48 and is above zero. (b) Of the five electrodes the
    group script prints, those with the highest group-average distance at any time from 128 to 520 ms, at
    least three are among those 15. Reproduced when both hold; partially reproduced when one does; not
    reproduced when neither does. The map is shown either way.
- id: fig4b-early-congruency-erp
  statement: Posterior event-related potentials to the probe are less positive for congruent than for
    incongruent probes in an early cluster, 136 to 284 ms after probe onset.
  source: Results, Congruency effects emerge at early stages following WM probe presentation, paragraph
    1; Figure 4B
  quote: "Two significant clusters emerged: an early cluster between 136 and 284 ms and a later cluster
    between 536 and 756 ms postprobe. Both clusters indicate relatively greater negativity (smaller
    positivity) for congruent probes compared with incongruent probes"
  statistics:
  - test: cluster-based permutation test, two-sided dependent-sample t test, 10,000 permutations
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 25 participants
  expected:
  - quantity: start of the early cluster after probe onset
    value: 136
    tolerance: 13.6
    unit: ms
  - quantity: end of the early cluster after probe onset
    value: 284
    tolerance: 28.4
    unit: ms
  criterion: >-
    Preprocessing as in fig3a-animacy-decoding, on epochs of -500 to 2000 ms around the probe (Methods;
    get_1_1 and get_3_1). Regular trials only, as the code epochs on the probe trigger that catch trials
    lack, congruent against incongruent, correct and incorrect (neither the text nor the code selects on
    accuracy). Baseline -250 to 0 ms, 30 Hz low-pass (Methods, ERPs), mean over trials, then over the 15
    posterior channels of the decoding. GA_prs_eeg_ERP also smooths each participant's average with a
    Gaussian of 10 ms (gsmooth, a function that is not deposited), which the Methods do not mention; it is
    followed, and no smoothing is a variant.
    Test (Methods, Cluster-based permutation tests). Participants' congruent minus incongruent waves
    against zero, dependent-sample t, cluster-forming alpha 0.05, sum of t, 10,000 permutations, over 0 to
    1000 ms (the group script's window; the text gives none).
    Reproduced when a negative cluster with p < 0.05 has both bounds within tolerance; partially
    reproduced when a negative cluster with p < 0.05 overlaps 136 to 284 ms and a bound is out; not
    reproduced when there is none. One cluster spanning this window and that of
    fig4b-late-congruency-erp counts as partial for both.
    Open, with the readings to run. (1) Components and trials, chosen by eye and not listed, with the
    readings of fig3a-animacy-decoding; the reported mean of trials left is 727 (267 congruent, 268
    incongruent, 192 neutral). (2) The level of the two-sided cluster test, 0.05 for the negative clusters
    alone (main) or 0.025. The group script marks only positive clusters, though the reported ones are
    negative in the difference it computes; the text is followed.
- id: fig4b-late-congruency-erp
  statement: A second, later cluster, 536 to 756 ms after probe onset, also shows less positive
    posterior potentials for congruent than for incongruent probes.
  source: Results, Congruency effects emerge at early stages following WM probe presentation, paragraph
    1; Figure 4B
  quote: "a later cluster between 536 and 756 ms postprobe. Both clusters indicate relatively greater
    negativity (smaller positivity) for congruent probes compared with incongruent probes"
  statistics:
  - test: cluster-based permutation test, two-sided dependent-sample t test, 10,000 permutations
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 25 participants
  expected:
  - quantity: start of the late cluster after probe onset
    value: 536
    tolerance: 53.6
    unit: ms
  - quantity: end of the late cluster after probe onset
    value: 756
    tolerance: 75.6
    unit: ms
  criterion: The waves, test and readings of fig4b-early-congruency-erp. Reproduced when a negative
    cluster with p < 0.05 has both bounds within tolerance; partially reproduced when a negative cluster
    with p < 0.05 overlaps 536 to 756 ms and a bound is out; not reproduced when there is none.
E
python tools/claims_check.py claims/fuentes-guerra-2026.yaml paper/10.1523-eneuro.0076-26.2026.txt
grep -nE '—|\brather\b' claims/fuentes-guerra-2026.yaml
python3 -c "
from scipy import stats
print(2*stats.t.sf(2.174,24),2*stats.t.sf(2.464,24))"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import math,re
p='claims/fuentes-guerra-2026.yaml'; s=open(p).read()
a=s.index('- id: suppl-decoding-by-cue-side'); b=s.index('  expected:',a); i=s.index('  statistics:',a)
assert i<b
s=s[:i]+s[b:]; open(p,'w').write(s)
n=24;c=math.gamma((n+1)/2)/math.sqrt(n*math.pi)/math.gamma(n/2)
f=lambda x:c*(1+x*x/n)**(-(n+1)/2)
for t in(2.174,2.464):
    h=1e-4;print(t,2*sum(f(t+(k+.5)*h)*h for k in range(600000)))
E
python tools/claims_check.py claims/fuentes-guerra-2026.yaml paper/10.1523-eneuro.0076-26.2026.txt
sed -n '/^- id: suppl-decoding/,/criterion/p' claims/fuentes-guerra-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/fuentes-guerra-2026.yaml` with 12 claims. The quote checker reports 0 problems. Nothing is committed.

## Text read
- **Paper:** the PubMed Central full text (PMC13075773), with Methods, legends and Table 1. No PDF was supplied, so I read the figures through their legends only.
- **Supplement:** it was not under `paper/`. It is one figure in the paper's OSF project (e3gxj), which I read there.
- **Code:** I read the OSF analysis scripts and relevant parts of the task scripts. I did not open the behavioural data, the JASP files, the saved R workspace or the design and stimulus zips.

## Claims
| | Count |
|---|---|
| Claims | 12 |
| With a quote | 12 |
| With statistics | 8 |
| With expected values | 9 |
| With a criterion | 12 |

They cover reaction time, accuracy (test and Bayes factor), the drift diffusion model (selection and drift rate), animacy decoding (four claims), the searchlight map, and the early and late probe ERP clusters.

## Details left open, with the readings named
- **ICA components and rejected trials:** these were chosen by eye and no list is deposited. Readings: a rule-based selection aiming at the reported trial counts (main), or no trial rejection.
- **Decoding sampling rate:** 250 Hz from the Methods (main), or 128 Hz from the code.
- **Cluster test level:** 0.05 per direction (main), or 0.025.
- **Preprobe t tests:** on smoothed time courses (main) or unsmoothed ones. Smoothing can let probe-period signal into the 0 to 250 ms mean.
- **Left/right-cue decoding:** no code is deposited. The test window is 0 to 1000 ms (main), or to the end of the epoch at 1500 ms.
- **"Predominantly posterior":** the paper gives no measure or test. Readings: posterior mean against the rest, or the top five electrodes. The map window is 128 to 520 ms (main), or 128 to 504 ms from the Figure 3B legend.
- **"Intercept-only" null model for accuracy:** with (main) or without the participant random intercept.
- **DIC values:** taken from the last chain, or from all chains.

## Problems in the paper or its code
- **Model selection:** the paper picks the drift-only model because its DIC is "closest to zero". That is the highest DIC of the three; the usual lowest-DIC rule, which the code uses, picks the nondecision-time model. The claim is judged on the paper's rule, with the other shown beside it.
- **Searchlight:** the code applies a surface Laplacian and balances trials differently from the Methods. Both are recorded as variants.
- **Script errors:** the ERP group script marks only positive clusters, though the reported ones are negative. The final accuracy test runs on a reaction-time model. The text is followed in both cases.

## Missing from the paper
No claim was blocked. The gaps that matter most are the lists of removed components and rejected trials, and the code for the left/right-cue decoding and the preprobe t tests.

## End of run

24 turns, 4 minutes, $1.72 at API prices, result: success.
