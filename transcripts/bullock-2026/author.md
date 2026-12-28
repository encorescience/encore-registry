# bullock-2026 · author · run 51921637219

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R . -I .git -I node_modules -I .venv | head -80
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/979dd18d-e0db-49e0-95b2-5a34f03f5a17/tool-results/blkakx4w1.txt

Preview (first 2KB):
Sat Dec 26 08:51:10 UTC 2026
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/bullock-2026.yaml; ls -la paper; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
 "file_path": "claims/bullock-2026.yaml",
 "allow_large": true
}
```

```
1	# Claims for Bullock, Vissani, Bush et al. (2026), "Independent basal ganglia neural populations
2	# encode speech production and ambient-noise levels", Nature Communications,
3	# doi:10.1038/s41467-026-77937-8.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md.
7	#
8	# TEXT READ. The version of record, full text from PubMed Central (PMC13710957, JATS XML
9	# flattened), with the main text, figure legends and Methods. No PDF was supplied, so no figure was
10	# seen. The Supplementary Information (Supplementary Figs. 1 to 11, Supplementary Tables 1 and 2),
11	# the Source Data files and the peer review file are cited but were not supplied and were not read.
12	# Claims on supplementary figures rest on the sentences and p-values the main text prints for them.
13	# Findings whose numbers are only in the supplement (unit quality in GP against STN, and waveform
14	# shape of INC against DEC units, Supplementary Fig. 7) have no claim.
15	#
16	# CODE READ. github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
17	# 5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320. It holds preprocessing and figure scripts. Those used
18	# below are "A04v5" (20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R, for
19	# LFP and units), "A06" (A06_dpca.m in the same folder) and "B01"
20	# (20210922-beh-lombard-effect-PLB/B01_group_analyze.R). Its README says sections of A04v5 "must be
[... 1048 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la . docs docs/archives paper entries/fouke-2025 attempts claims tools; wc paper/*; cat README.md | head -c 15000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/figshare.md; head -c 9000 docs/design.md; curl -s https://api.figshare.com/v2/articles/32209947/versions/1 | head -c 12000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
ls -la paper entries entries/fouke-2025 attempts claims tools papers questions 2>&1 | grep -v "nobody" | head -150 | cut -c1-140; wc paper/*; ls papers/datasets | grep bull; cat papers/datasets/bullock-2026.yaml; ls papers/author-notes
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -c 14000
```

```
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && uv venv -q v && uv pip install -q --python v/bin/python pandas pyarrow fsspec aiohttp requests numpy scipy statsmodels && cat > look.py <<'E'
import fsspec,io,pandas as pd,json
import pyarrow.parquet as pq
r=json.load(fsspec.open("https://api.figshare.com/v2/articles/32209947/versions/1").open())
for f in r["files"]:
    b=fsspec.open("https://ndownloader.figshare.com/files/%d"%f["id"],block_size=2**20).open().read()
    t=pq.ParquetFile(io.BytesIO(b)); print("=====",f["name"],t.metadata.num_rows,t.metadata.num_row_groups); print(t.schema_arrow)
    d=t.read().to_pandas(); print(d.head(5).to_string()); print(d.describe(include="all").T.to_string())
E
time v/bin/python -I look.py
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/979dd18d-e0db-49e0-95b2-5a34f03f5a17/tool-results/bjob8cp1v.txt

Preview (first 2KB):
===== sub-DM1015_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet 141120 1
macro_Lm: double
macro_Lc: double
macro_L_CA: double
macro_Lm-macro_Lc: double
macro_L_CA-macro_Lc: double
macro_Lm-macro_L_CA: double
macro_Lc-macro_L_CA: double
audioR_s: double
audioR_p: double
audioR_a: double
audioAO_s: double
audio_p: double
envaudio_p: double
audioAEC_p: double
envaudioAEC_p: double
[... 21 more lines not kept]
```

**Agent**

I'll keep commands short from here and run independent parts in parallel. First, reading the rest of the data survey and the paper.

**Agent calls Bash**

```bash
cut -c1-420 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/979dd18d-e0db-49e0-95b2-5a34f03f5a17/tool-results/bjob8cp1v.txt | head -c 48000 | sed -n '60,400p'
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/979dd18d-e0db-49e0-95b2-5a34f03f5a17/tool-results/b9d3n8zvf.txt

Preview (first 2KB):
beh_audio                   141120.0    NaN                                    NaN     NaN          0.304599          0.460239           0.0            0.0               0.0               1.0                 1.0
beh_noise_type              141120.0    NaN                                    NaN     NaN          0.498852               0.5           0.0            0.0               0.0               1.0                 1.0
beh_acoustic_edge_rising    141120.0    NaN                                    NaN     NaN          0.015384          0.123075           0.0            0.0               0.0               0.0                 1.0
acousticspectrum_pitch      140787.0    NaN                                    NaN     NaN         34.563589         60.365591           0.0            0.0               0.0         70.148759          297.667753
acousticspectrum_intensity  140787.0    NaN                                    NaN     NaN          0.105029          0.148147      0.016976       0.031845          0.039457          0.069794            0.992617
trial_id                    141120.0    NaN                                    NaN     NaN         40.384623         23.094231           0.0           20.0              40.0              60.0                80.0
run_id                      141120.0    NaN                                    NaN     NaN               2.5          0.500002           2.0            2.0               2.5               3.0                 3.0
time_t0                     141120.0    NaN                                    NaN     NaN             2.495          2.546122         -1.91           0.29             2.495               4.7                 6.9
time_GTC                    141120.0    NaN                           
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-77937-8.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/entry.py | head -150; nproc; free -g; ls entries/fouke-2025; python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'])
for c in n['cells'][:7]+n['cells'][-2:]: print('---',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
E
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && C=5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320; B=https://raw.githubusercontent.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN/$C; curl -s "https://api.github.com/repos/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN/git/trees/$C?recursive=1" | grep '"path"'; curl -sO $B/20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R; curl -sO $B/20230524-subctx-lfp-group-PLB/A06_dpca.m; wc *
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > load.py <<'E'
import fsspec,io,pandas as pd,json,time
from concurrent.futures import ThreadPoolExecutor
def load():
    r=json.load(fsspec.open("https://api.figshare.com/v2/articles/32209947/versions/1").open())
    def g(f): return f["name"],pd.read_parquet(io.BytesIO(fsspec.open("https://ndownloader.figshare.com/files/%d"%f["id"],block_size=2**20).open().read()))
    with ThreadPoolExecutor(6) as ex: return dict(ex.map(g,r["files"]))
E
cat > s1.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0])))
import numpy as np, pandas as pd
t=time.time()
from load import load
D=load(); print("load s",time.time()-t)
pd.set_option("display.width",220); pd.set_option("display.max_columns",60)
for n,d in D.items():
    print("\n=====",n,d.shape)
    for c in d.columns:
        x=d[c]
        if x.dtype==object or str(x.dtype).startswith(("str","large")): print(f"{c:32s} {x.unique()[:8]}"); continue
        print(f"{c:32s} n={x.notna().sum()} uniq={x.nunique()} min={x.min():.5g} med={x.median():.5g} max={x.max():.5g} sd={x.std():.4g}")
E
time v/bin/python -I s1.py > s1.txt; cat s1.txt | cut -c1-170
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; B=https://raw.githubusercontent.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN/5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320; for f in A01_00_subject-metadata.tsv A01_prepare_subject_TFR.m A02_batch-A01_prepare_subject_TFR_20250723_1459.tsv A02b_compile_group_annot_tables.R; do curl -sO $B/20230524-subctx-lfp-group-PLB/$f & done; wait; curl -s $B/README.md; cat A01_00*; cut -c1-300 A02_batch*; wc *
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/code/A01_prepare_subject_TFR.m"
}
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; pwd; sed -n '1,620p' A04v5*.R
```

```
real	0m4.836s
user	0m1.315s
sys	0m0.201s
load s 4.146291017532349

===== sub-DM1015_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet (141120, 31)
macro_Lm                         n=130536 uniq=130536 min=0.45949 med=4.7322 max=171.25 sd=4.049
macro_Lc                         n=130536 uniq=130536 min=0.43981 med=4.3977 max=146.78 sd=4.062
macro_L_CA                       n=130536 uniq=130536 min=0.25765 med=3.9534 max=158.27 sd=3.962
macro_Lm-macro_Lc                n=130536 uniq=130536 min=0.33782 med=2.2825 max=11.121 sd=0.8052
macro_L_CA-macro_Lc              n=130536 uniq=130536 min=0.084454 med=0.57063 max=2.7802 sd=0.2013
macro_Lm-macro_L_CA              n=130536 uniq=130536 min=0.084454 med=0.57063 max=2.7802 sd=0.2013
macro_Lc-macro_L_CA              n=130536 uniq=130536 min=0.084454 med=0.57063 max=2.7802 sd=0.2013
audioR_s                         n=141120 uniq=141120 min=0.0057344 med=365.44 max=14627 sd=738.8
audioR_p                         n=141120 uniq=141120 min=0.64591 med=80.251 max=3573.7 sd=310.4
audioR_a                         n=141120 uniq=141120 min=0.73837 med=73.21 max=3824.1 sd=304.6
audioAO_s                        n=141120 uniq=141120 min=293.2 med=6.4849e+07 max=1.614e+09 sd=1.016e+08
audio_p                          n=141120 uniq=141120 min=167.13 med=25547 max=1.2034e+06 sd=9.984e+04
envaudio_p                       n=141120 uniq=141120 min=0.22055 med=261.98 max=29888 sd=1421
audioAEC_p                       n=141120 uniq=141120 min=600.36 med=7862.8 max=5.9353e+06 sd=4.525e+05
[... 165 more lines not kept]
```

```
# Independent Basal Ganglia Neural Populations Encode Speech Production and Ambient-Noise Levels

This repository contains analysis code supporting the manuscript:

> *Independent Basal Ganglia Neural Populations Encode Speech Production and Ambient-Noise Levels*  
> by Latané Bullock, Matteo Vissani, Alan Bush, Jackie S. Kim, Lori L. Holt, Julie Fiez, Robert S. Turner, Todd M. Herrington, Jeffrey Schweitzer, Frank H. Guenther, R. Mark Richardson, submitted to *Nature Communications*

You can find the manuscript here: https://www.biorxiv.org/content/10.1101/2025.11.18.689157v1.

This README file was **partially generated by Claude Sonnet 4.6** and subsequently reviewed and edited by the authors.

---

## 1. System Requirements

### Operating systems
The analysis pipeline has been tested on:
- **macOS** (Ventura / Sonoma)
- **Windows 10** (via mapped network drives)

[... 144 more lines not kept]
```

```
File does not exist. Note: your current working directory is
```

```
/tmp/claude-1001/code
# A04v5 need clean start of figures
# A04v5 need clean start of figures--LFPs weren't log(10) in the last run of A04v4

# TODO upgrade pipeline to have an epochSTIMULUS in addition to epochSPEECH
# - co-fitting the time model and the noise model in LFP
# - run full R pipeline (permutation testing) for auditory electrode subset (on turbo) 
# - correlate loudness level with BGA in cortical electrodes which show a NOISExSPEECH effect
# - take subjects with at least one NOISExSPEECH contact and run dPCA on them each individually, or pull them all together
# - we had two main hypotheses about global state changes induced by the lombard effect after discovering that there were few electrode-level changes
# - from Dichter 2018 pitch control... correlate pitch () and intensity() to see if we observe a dLMC

# COMPLETE
# - plot power across all electrodes in periods with NOISE vs periods of QUIET... is the effect a global state-change?
# - co-fitting the time model and the noise model in LFP


# 2025 10 03 goals LFP: A04v5_00_trial-beh-variability_tlock-timewarp_t0.pdf
# produced current onset time densities F2 

[... 603 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; date -u; grep -n -- "----" A04v5*.R | cut -c1-150; sed -n '620,1000p' A04v5*.R
```

```
Sat Dec 26 08:52:50 UTC 2026
22:# Setup ---- 
151:# Load tables ----
223:# -------------- for LFPs
245: # --------------  for SINGLE UNITS 
311:# ------------- end LFP/SU 
338:# Extend data table with further annotations ----
544:# Subset data table for relevant analyses ---- 
653:# Plot time-resolved warped behavioral data ----
690:# Fit a linear model with just global time and intercept ---- 
711:  # --------- update 2025 05 26
734:  # --------- update 2025 05 26
880:# Visualize: Plot gamma over trials or within condition  ----
940:# Validate SU data with visualizations ---- 
1043:# Plot long-term gamma trends over the course of the session   ---- 
1097:# Case study of DM1015 ---- 
1155:# Fit conditions LM: here we take the residuals from the time LM ----
1242:# Plot individual channels over trials, predicted vs actual from conditions LM ---- 
1297:# Permute and fit the condition linear models ----
1544:# Stand-in/dummy/fake rather than running actual permutation test... ----
[... 417 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '1,420p' A06_dpca.m
```

```
%% To do 
% - compare DLPFC with and without loudness
% - scan wider range of lambdas
% - for SU data--can we decode? 
%% Basic setup 
clc;
clear all;
close all;
tStart = tic;

%initialize
bml_defaults;
ft_defaults;
prettify_plots;


%% Config
if ispc
    PATH_SERVER = 'Y:';
elseif ismac
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dpca && cd $TMPDIR/dpca; for f in dpca.m dpca_optimizeLambda.m dpca_classificationAccuracy.m dpca_classificationShuffled.m dpca_explainedVariance.m dpca_marginalize.m dpca_getNoiseCovariance.m dpca_getTestTrials.m dpca_signif.m dpca_signifComponents.m; do curl -s -o $f https://raw.githubusercontent.com/machenslab/dPCA/master/matlab/$f & done; wait; wc *; curl -s "https://api.github.com/repos/machenslab/dPCA/commits/master" | head -3; cat dpca.m dpca_optimizeLambda.m dpca_getTestTrials.m | grep -v '^%'
```

**Agent calls Bash**

```bash
cd $TMPDIR/dpca; cat dpca_classificationAccuracy.m dpca_classificationShuffled.m dpca_explainedVariance.m dpca_marginalize.m dpca_getNoiseCovariance.m | grep -v '^%'
```

Result: the fetched text is not kept.

```
function [accuracy, brier] = dpca_classificationAccuracy(Xfull, Xtrial, numOfTrials, varargin)



options = struct('numComps',       3,                   ...  
                 'lambda',         0,                   ...
                 'numRep',         100,                 ...
                 'verbose',        'yes',               ...
                 'combinedParams', [],                  ...
                 'decodingClasses', [],                 ...
                 'timeSplits',      [],                 ...
                 'timeParameter',  [],                  ...
                 'notToSplit',     [],                  ...
                 'filename',       [],                  ...
                 'simultaneous',   false,               ...
                 'noiseCovType',   'pooled');

optionNames = fieldnames(options);
if mod(length(varargin),2) == 1
	error('Please provide propertyName/propertyValue pairs')
[... 644 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '420,783p' A06_dpca.m; echo =========A01; sed -n '1,330p' A01_prepare_subject_TFR.m | grep -v '^%' | cut -c1-200
```

```
for n = 1:size(X,1)
        for s = 1:size(X,2)
            assert(isempty(find(isnan(X(n,s,:,1:trialNum_all(n,s))), 1)), 'Something is wrong!')
        end
    end
else assert(0, 'X data dims not recognized') 
end

% aa = squeeze(X(n,s,d,:,1:trialNum_all(n,s,d))); 
%% run dPCA
% *** Don't change this if you don't know what you are doing! ***
% firingRates array has [N S D T E] size; herewe ignore the 1st dimension
% (neurons), i.e. we have the following parameters:
%    1 - NOISE/QUIET
%    2 - low3rd/mid3rd/loud3rd
%    3 - time
% There are three pairwise interactions:
%    [1 3] - lombard/time interaction

%    [2 3] - auditory|task/time interaction
[... 598 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '1155,1240p;1297,1480p' A04v5*.R
```

```
# Fit conditions LM: here we take the residuals from the time LM ----
fit_lm_conditions <- function(df, is_quality_control=FALSE) {
  # df <- lmtime_results_channelwise$data[[39]] ℹ In group 27: `subject_id = "DM1015"`, `run_id = 3`, `channel = "micro_m_2"`.
  # browser()
  
  
  # we have to massage the df to ensure that trials don't have more than 2 samples
  # --this interferes with the blockwise shuffle algorithm
  # also ensure here that we have enough trials for statistics
  ngrp_trl <- df %>% group_by(trial_id) %>% summarize(ngrp_trl = n())
  df <- df %>% 
    left_join(ngrp_trl, by = join_by(trial_id)) # %>% 
    # filter(!(ngrp_trl==3 & row_number()==1 & epoch=="BSLN")) %>%
    # filter(!(ngrp_trl==1))
  ngrp_trlepoch <- df %>% group_by(trial_id, epoch) %>% summarize(ngrp_trlepoch = n())
  df <- df %>% 
    left_join(ngrp_trlepoch, by = join_by(trial_id, epoch)) %>% 
    filter(ngrp_trlepoch==1) %>%
    select(-ngrp_trl, -ngrp_trlepoch)
  # now quality control--do we have enough data?
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '1743,1842p;1974,2300p' A04v5*.R
```

```
# Test whether speech channels are spatially aggregated ---- 
# install.packages("rdist"); library(rdist)
channel_subset_name <- "sig_epochSPEECH-STN" # sig_epochSPEECH-INC, sig_noise_typeNOISE-INC, active-INC

# prepare plotting table
data_all <-
  lmcondition_results_channelwise %>%
  separate(channel, into = c('type', 'track', 'unit_idx'), remove = FALSE) %>%
  mutate(modality = MODALITY,
         channel_join = if_else(modality=="LFP", channel, glue('{type}_L{track}'))) %>%
  # select(data, channel_join) %>%
  left_join(electrodes %>% select(subject_id, lombard_run_id, name, target, region_clean, mni_x, mni_y, mni_z),
            by = join_by(subject_id, run_id==lombard_run_id, channel_join==name)) %>%
  # left_join(SUBJECTS_META %>% select(subject_id, target),
  #           by = join_by(subject_id)) %>%
  # mutate(region_clean = target) %>%
  mutate(channel_id = glue('{subject_id}_{run_id}_{channel}')) %>%
  mutate(channel_id = factor(channel_id, levels=channel_levels$channel_id)) %>%
  
  # lmtime_results_channelwise_slttest contains info from t-test INC or DEC type channel
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '2417,2850p' A04v5*.R
```

```
# Plot grand average, color-by=region, facet-by=resp_type  ---- 

# facet_by <- "all"
plot_single_channel_flag <- FALSE  # or FALSE

tmp_plot3 <- 
  tmp_plot2 %>%
  mutate(facet_by = resp_type) %>% # if no split by region
  left_join(. , get_nt_nc_ns_counts(., "facet_by") %>%
              mutate(facet_by_label = glue('{facet_by} ({nt}, {nc}, {ns})')), #region_clean, " (", n, ")")) %>%
            # select(-n), 
            by = join_by(facet_by)) %>%
    # mutate(facet_by_label = fct_relevel(facet_by_label, rev)) %>%
    mutate(
      facet_by_label = fct_relevel(
        facet_by_label,
        function(lvls) {
          # non‑INC first, then INC so it appears on top in facet_grid
          c(lvls[!grepl("^INC", lvls)], lvls[grepl("^INC", lvls)])
        }
[... 415 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '2914,3226p' A04v5*.R
```

```
# Plot sliding window statistics ---- 
channel_subset_name <- "active"
resp_type_filter <- c("INC") # , "DEC", "ns") # "INC", "DEC", "ns"
var_of_interest <- "peak_time" # earliest_time, peak_time, peak_amplitude, 
num_permutations <- 1000 

lmtime_results_channelwise3 <- 
  lmtime_results_channelwise_slttest %>%
  # filter(row_number() %in% sample.int(100, 15)) %>%
  {if (str_detect(channel_subset_name, "active")) 
  { semi_join(., lmcondition_results_channelwise %>% 
                filter(sig!="none"),
              by = join_by(subject_id, run_id, channel)) }
    else if (str_detect(channel_subset_name, "sig_epochSPEECH")) 
    { semi_join(., lmcondition_results_channelwise %>% 
                  filter(sig_epochSPEECH),
                by = join_by(subject_id, run_id, channel)) }
    else if (str_detect(channel_subset_name, "sig_noise_typeNOISE"))
    { semi_join(., lmcondition_results_channelwise %>% 
                  filter(sig_noise_typeNOISE),
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > s2.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0])))
import numpy as np, pandas as pd
from load import load
D=load(); pd.set_option("display.width",230); pd.set_option("display.max_columns",60); pd.set_option("display.max_rows",300)
for n,d in D.items():
    print("\n=====",n)
    mac=[c for c in d if c.startswith("macro") or "micro" in c]
    g=d.groupby(["run_id","trial_id"],sort=True)
    print("samples/trial",g.size().value_counts().to_dict(),"dup rows",d.duplicated(["run_id","trial_id","time_t0"]).sum())
    def f(x):
        x=x.sort_values("time_t0"); t=x.time_t0.values
        o=dict(noise=x.beh_noise_type.mean(),gtc0=round(x.time_GTC.iloc[0],2),dgtc=round(np.median(np.diff(x.time_GTC))*1000,2),maxd=round(np.max(np.diff(x.time_GTC))*1000,2))
        for e in ["itg","audio","sentence"]:
            m=x["beh_"+e].values==1
            s=np.flatnonzero(np.diff(np.r_[0,m.astype(int),0])); 
            o[e]=" ".join(f"{t[a]:.2f}:{t[b-1]:.2f}" for a,b in zip(s[::2],s[1::2]))
        o["non"]=round(t[x.beh_sentence_on.values==1].min(),2) if (x.beh_sentence_on==1).any() else None
        o["ov"]=int(((x.beh_itg+x.beh_audio+x.beh_sentence)>1).sum())
        for c in mac: 
            if "CA" not in c and c.count("macro")<2: o[c[-10:]]=int(x[c].notna().sum())
        return pd.Series(o)
    r=g.apply(f); r.to_pickle if 0 else None
    print(r.to_string() if "TFR" in n and "DM1015" not in n or "FR" in n and "TFR" not in n and "1015" not in n else r.iloc[:100].to_string())
E
v/bin/python -I s2.py > s2.txt; grep -n -A4 ===== s2.txt; wc s2.txt; sed -n '1,175p' s2.txt | cut -c1-230
```

```
<persisted-output>
Output too large (74.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/979dd18d-e0db-49e0-95b2-5a34f03f5a17/tool-results/bd72gd3jd.txt

Preview (first 2KB):
2:===== sub-DM1015_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet
3-samples/trial {869: 5, 834: 4, 848: 3, 889: 3, 917: 3, 893: 3, 895: 3, 854: 3, 871: 3, 913: 2, 853: 2, 877: 2, 937: 2, 855: 2, 876: 2, 881: 2, 832: 2, 863: 2, 914: 2, 815: 2, 952: 2, 892: 2, 806: 2, 807: 2, 901: 2, 843: 2, 920: 2, 974: 2, 918: 2, 958: 2, 932: 2, 866: 2, 846: 2, 256: 1, 718: 1, 941: 1, 786: 1, 862: 1, 1014: 1, 859: 1, 1007: 1, 802: 1, 828: 1, 934: 1, 823: 1, 905: 1, 908: 1, 864: 1, 921: 1, 805: 1, 955: 1, 875: 1, 922: 1, 841: 1, 915: 1, 906: 1, 811: 1, 924: 1, 909: 1, 820: 1, 931: 1, 867: 1, 933: 1, 896: 1, 747: 1, 840: 1, 897: 1, 810: 1, 900: 1, 987: 1, 819: 1, 894: 1, 813: 1, 293: 1, 698: 1, 925: 1, 825: 1, 839: 1, 963: 1, 781: 1, 930: 1, 838: 1, 886: 1, 1021: 1, 706: 1, 857: 1, 964: 1, 929: 1, 824: 1, 899: 1, 821: 1, 961: 1, 847: 1, 966: 1, 800: 1, 926: 1, 860: 1, 939: 1, 946: 1, 888: 1, 902: 1, 940: 1, 816: 1, 830: 1, 943: 1, 868: 1, 907: 1, 851: 1, 935: 1, 794: 1, 977: 1, 882: 1, 912: 1, 878: 1, 856: 1, 849: 1, 759: 1} dup rows 3377
...
</persisted-output>
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > s3.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0])))
import numpy as np, pandas as pd
from load import load
D=load()
def runs(m): 
    s=np.flatnonzero(np.diff(np.r_[0,m.astype(int),0])); return list(zip(s[::2],s[1::2]))
for n,d in D.items():
    N=882 if "TFR" in n else 900
    d=d.reset_index(drop=True); d["ep"]=np.arange(len(d))//N
    print("\n=====",n,"epochs",d.ep.max()+1,"t0 const per epoch:",(d.groupby("ep").time_t0.apply(lambda x:np.allclose(np.diff(x),0.01))).all())
    micro=[c for c in d if "micro" in c or c in("macro_Lm","macro_Lc","macro_Ll","macro_Lp")]
    rows=[]
    for (e,x) in d.groupby("ep"):
        t=x.time_t0.values; o=[e,int(x.run_id.iloc[0]),round(x.time_GTC.iloc[0]+(-t[0]),2)]
        tid=x.trial_id.values; ch=np.flatnonzero(np.diff(tid))
        o.append(" ".join(f"{int(tid[a])}@{t[a]:.2f}" for a in np.r_[0,ch+1]))
        o.append("".join(map(str,sorted(set(x.beh_noise_type.astype(int))))))
        for b in ["beh_itg","beh_audio","beh_sentence"]: o.append(b[4:7]+" "+" ".join(f"{t[a]:.2f}:{t[b1-1]:.2f}" for a,b1 in runs(x[b].values==1)))
        o.append([round(x[c].notna().mean(),2) for c in micro])
        rows.append(o)
    for o in rows[:14] if "1015" in n and "TFR" in n else rows[:26:2]: print(*o,sep=" | ")
    E=pd.DataFrame(rows)
    if "TFR" in n or 1: print("channels",micro); 
E
v/bin/python -I s3.py
```

```
===== sub-DM1015_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet epochs 160 t0 const per epoch: True
0 | 2 | 36003.04 | 0@-1.91 1@-1.02 2@5.28 | 0 | itg 5.28:6.30 | aud 0.00:1.91 6.31:6.90 | sen 3.18:4.99 | [np.float64(1.0), np.float64(1.0)]
1 | 2 | 36009.35 | 1@-1.91 2@-1.03 3@5.59 | 0 | itg -1.03:-0.01 5.59:6.60 | aud 0.00:2.06 6.61:6.90 | sen -1.91:-1.32 3.38:5.16 | [np.float64(1.0), np.float64(1.0)]
2 | 2 | 36015.96 | 2@-1.91 3@-1.03 4@5.25 | 0 | itg -1.03:-0.01 5.25:6.27 | aud 0.00:1.92 6.28:6.90 | sen -1.91:-1.45 3.17:4.98 | [np.float64(1.0), np.float64(1.0)]
3 | 2 | 36022.24 | 3@-1.91 4@-1.03 5@5.84 | 0 | itg -1.03:-0.01 5.84:6.85 | aud 0.00:2.17 6.87:6.90 | sen -1.91:-1.30 3.51:5.52 | [np.float64(1.0), np.float64(1.0)]
4 | 2 | 36029.11 | 4@-1.91 5@-1.03 6@5.55 | 0 | itg -1.03:-0.01 5.55:6.57 | aud 0.00:2.10 6.59:6.90 | sen -1.91:-1.34 3.35:5.23 | [np.float64(1.0), np.float64(1.0)]
5 | 2 | 36035.69 | 5@-1.91 6@-1.03 7@5.51 | 0 | itg -1.03:-0.02 5.51:6.53 | aud 0.00:2.27 6.55:6.90 | sen -1.91:-1.36 3.27:5.14 | [np.float64(1.0), np.float64(1.0)]
6 | 2 | 36042.24 | 6@-1.91 7@-1.04 8@4.53 | 0 | itg -1.04:-0.02 4.53:5.54 | aud 0.00:1.80 5.55:6.90 | sen -1.91:-1.41 2.64:4.27 | [np.float64(1.0), np.float64(1.0)]
7 | 2 | 36047.79 | 7@-1.91 8@-1.02 9@5.09 | 0 | itg -1.02:-0.01 5.09:6.11 | aud 0.00:1.92 6.12:6.90 | sen -1.91:-1.28 3.11:4.75 | [np.float64(1.0), np.float64(1.0)]
8 | 2 | 36053.92 | 8@-1.91 9@-1.03 10@4.83 | 0 | itg -1.03:-0.02 4.83:5.85 | aud 0.00:1.82 5.87:6.90 | sen -1.91:-1.37 2.99:4.47 | [np.float64(1.0), np.float64(1.0)]
9 | 2 | 36059.79 | 9@-1.91 10@-1.04 11@4.63 | 01 | itg -1.04:-0.02 4.63:5.66 | aud 0.00:1.74 5.67:6.90 | sen -1.91:-1.40 2.68:4.35 | [np.float64(1.0), np.float64(1.0)]
10 | 2 | 36065.46 | 10@-1.91 11@-1.04 12@4.28 | 01 | itg -1.04:-0.01 4.28:5.29 | aud 0.00:1.82 5.30:6.90 | sen -1.91:-1.32 2.50:3.94 | [np.float64(1.0), np.float64(1.0)]
11 | 2 | 36070.76 | 11@-1.91 12@-1.03 13@5.60 | 1 | itg -1.03:-0.01 5.60:6.62 | aud 0.00:2.06 6
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; python - <<'E'
import json
s=json.load(open('schemas/claims.schema.json')); print(json.dumps(s,indent=1)[:7000])
E
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s)[:9000])
E
sed -n 150,420p tools/entry.py; ls docs | head -50
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/bullock-2026 && cat > entries/bullock-2026/lombard.py <<'E'
"""Loading and measures for the figshare deposit of Bullock, Vissani, Bush et al. (2026), item 32209947, version 1.

The deposit holds six parquet files of three participants, DM1015, DM1033 and DM1037: one table of LFP broadband
gamma power per participant and one table of unit firing rates per participant and run, all at 100 Hz. Each table is
a stack of windows of 882 (LFP) or 900 (firing rate) samples around each stimulus onset, so neighbouring windows
overlap and one sample can be in the table twice. A trial is one such window here.

Where each parameter comes from. "Methods", "Results" and "legend" are the paper's (doi:10.1038/s41467-026-77937-8).
"A04v5" is A04v5_analyze_all_trials_bandpower_table.R and "A06" is A06_dpca.m, in the folder
20230524-subctx-lfp-group-PLB of github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320. "Criterion" is the claim's criterion in claims/bullock-2026.yaml.
"""
import hashlib
import io
import json
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
from scipy import stats

ARTICLE, VERSION = 32209947, 1          # figshare:32209947/1, doi:10.6084/m9.figshare.32209947.v1
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"
FILES = "https://ndownloader.figshare.com/files/"

# The DBS target of each participant is not in the deposit. It is read from the paper's code repository.
CODE_COMMIT = "5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320"
CODE = f"https://raw.githubusercontent.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN/{CODE_COMMIT}/"
SUBJECT_TABLE = CODE + "20230524-subctx-lfp-group-PLB/A01_00_subject-metadata.tsv"

WARP = np.array([-1.0, 0.0, 2.0, 3.0, 5.3])   # Results; Fig. 1F; A04v5: baseline start, stimulus on/off, speech on/off
MIN_TRIALS = 10                               # Methods, Data selection: trials in each of NOISE and QUIET


def rng_for(claim, extra=0):
    """The claim's generator (docs/protocol.md): crc32 of "<paper>/<claim>", plus an offset for further seeds."""
    return np.random.default_rng(zlib.crc32(f"bullock-2026/{claim}".encode()) + extra)


def load_files():
    """Every file of the pinned version, read into memory, with its MD5 checked against the archive's."""
    with fsspec.open(API) as f:
        meta = json.load(f)

    def get(f):
        with fsspec.open(FILES + str(f["id"]), block_size=2 ** 20) as h:
            raw = h.read()
        return f["name"], pd.read_parquet(io.BytesIO(raw)), hashlib.md5(raw).hexdigest() == f["computed_md5"]

    with ThreadPoolExecutor(6) as pool:
        got = list(pool.map(get, meta["files"]))
    listing = pd.DataFrame([{"file": f["name"], "id": f["id"], "bytes": f["size"], "md5": f["computed_md5"],
                             "md5_ok": ok, "rows": len(d)} for f, (_, d, ok) in zip(meta["files"], got)])
    return {n: d for n, d, _ in got}, listing


def load_targets():
    """subject_id, target and the paper's own counts (nc_LFP and so on), from the paper's repository."""
    return pd.read_csv(SUBJECT_TABLE, sep="\t").set_index("subject_id")


def runs_of(mask):
    edge = np.flatnonzero(np.diff(np.r_[0, np.asarray(mask).astype(int), 0]))
    return list(zip(edge[::2], edge[1::2]))


def windows(d):
    """One row per trial window: its events, in seconds from the annotated stimulus onset, and its rows in the table."""
    n = 900 if len(d) % 882 else 882
    out = []
    t_all, lab = d.time_t0.to_numpy(), d.trial_id.to_numpy()
    itg, aud, sen = (d[c].to_numpy() == 1 for c in ("beh_itg", "beh_audio", "beh_sentence"))
    noise, gtc, run = d.beh_noise_type.to_numpy(), d.time_GTC.to_numpy(), d.run_id.to_numpy()
    for k in range(len(d) // n):
        s = slice(k * n, (k + 1) * n)
        t = t_all[s]
        a = next(((i, j) for i, j in runs_of(aud[s]) if t[i] > -0.2 and t[i] < 0.2), None)
        if a is None:
            continue
        on, off = t[a[0]], t[a[1] - 1] + 0.01
        sp = [(i, j) for i, j in runs_of(sen[s]) if t[i] > off - 0.5]     # speech after this trial's stimulus
        b = [(i, j) for i, j in runs_of(itg[s]) if t[i] < on]             # the gap before this trial's stimulus
        mid = np.argmin(np.abs(t - (on + 0.5)))
        out.append(dict(run=int(run[s][0]), trial=int((run[: k * n: n] == run[k * n]).sum()) + 1, label=int(lab[s][mid]),
                        noise=int(noise[s][mid]), start=k * n, n=n, on=on, off=off - on,
                        bsln=(t[b[-1][0]] - on) if b else np.nan,
                        sp_on=(t[sp[0][0]] - on) if sp else np.nan, sp_off=(t[sp[0][1] - 1] + 0.01 - on) if sp else np.nan,
                        clipped=bool(sp) and sp[0][1] == n, gtc=float(gtc[s][0] - t[0] + on)))
    return pd.DataFrame(out)


def is_site(c):
    """Monopolar macroelectrode contacts and units. The deposit's bipolar and common-average versions of the same
    contacts are left out: the paper's channel counts (nc_LFP in its subject table) are those of the monopolar ones."""
    return (c.startswith("macro_") and "-" not in c and not c.endswith("_CA")) or "_micro_" in c


class Site:
    """One LFP site or unit in one run: Y is trials by samples (log10 power, or spikes/s), t the time from stimulus onset."""

    def __init__(self, subject, target, channel, w, y, kind):
        self.subject, self.region, self.channel, self.kind = subject, {"GPi": "GP", "STN": "STN"}[target], channel, kind
        self.run = int(w.run.iloc[0])
        self.id = f"{subject}_{self.run}_{channel.replace(subject + '_', '')}"
        n = w.n.iloc[0]
        Y = np.stack([y[s:s + n] for s in w.start])
        keep = np.isfinite(Y).mean(1) > 0.5                # artifact trials are already empty in the deposit
        self.dropped = int((~keep).sum())
        w = w[keep].reset_index(drop=True)
        self.w, self.Y = w, Y[keep]
        self.usable = bool(keep.sum()) and all((w.noise == c).sum() >= MIN_TRIALS for c in (0, 1))
        self.t = np.arange(n) * 0.01                       # filled by set_time

    def set_time(self, t0):
        self.t = t0 - self.w.on.to_numpy()[:, None]        # trials by samples, seconds from annotated stimulus onset
        self.gtc = self.w.gtc.to_numpy()[:, None] + self.t
        w = self.w
        self.good = np.isfinite(w.sp_on.to_numpy()) & np.isfinite(w.sp_off.to_numpy())
        # epoch of each sample: 0 baseline, 1 stimulus, 2 PREP, 3 speech, -1 none (Methods; A04v5)
        on, off = w.sp_on.to_numpy()[:, None], w.sp_off.to_numpy()[:, None]
        so = w.off.to_numpy()[:, None]
        t = self.t + 1e-6
        self.epoch = np.select([(t >= -1.0) & (t < 0), (t >= 0) & (t < so), (t >= so) & (t < on), (t >= on) & (t < off)],
                               [0, 1, 2, 3], -1)
        self.ts = self.t - on                              # seconds from speech onset
        self.warp = np.full(self.Y.shape, np.nan)
        for i in np.flatnonzero(self.good):
            ev = np.array([-1.0, 0.0, w.off[i], w.sp_on[i], w.sp_off[i]])
            inside = self.epoch[i] >= 0
            self.warp[i, inside] = np.interp(self.t[i, inside], ev, WARP)
        return self

    def subset(self, keep):
        """The same site with only the trials in keep."""
        import copy
        s = copy.copy(self)
        s.w = self.w[keep].reset_index(drop=True)
        for a in ("Y", "t", "gtc", "epoch", "ts", "warp"):
            setattr(s, a, getattr(self, a)[keep])
        s.good = self.good[keep]
        s.usable = all((s.w.noise == c).sum() >= MIN_TRIALS for c in (0, 1))
        return s

    def code_selection(self):
        """A04v5's further trial exclusions, not in the Methods: the first trial of a run, and trials whose mean lies
        more than 1.5 IQR outside the quartiles."""
        m = np.nanmean(np.where(self.epoch >= 0, self.Y, np.nan), 1)
        first = self.w.trial.to_numpy() == 1
        q1, q3 = np.quantile(m[~first], [0.25, 0.75])
        return self.subset(~first & (m >= q1 - 1.5 * (q3 - q1)) & (m <= q3 + 1.5 * (q3 - q1)))

    def drift_free(self, how):
        """Activity without slow drift, on every sample of the four epochs. "methods": residuals of A ~ 1 + time + time^2
        (Methods, Permutation tests, last paragraph). "code": time, time^2 and NOISE_TYPE fitted together, the time part
        subtracted, then the mean of the QUIET baseline (A04v5, fit_lm_time)."""
        use = (self.epoch >= 0) & np.isfinite(self.Y)
        noise = np.broadcast_to(self.w.noise.to_numpy()[:, None], self.Y.shape)
        x = (self.gtc - self.gtc[use].mean()) / self.gtc[use].std()
        X = np.column_stack([np.ones(use.sum()), x[use], x[use] ** 2, noise[use]])[:, : 3 if how == "methods" else 4]
        b = np.linalg.lstsq(X, self.Y[use], rcond=None)[0]
        R = np.where(use, self.Y - (b[0] + b[1] * x + b[2] * x ** 2), np.nan)
        if how == "code":
            R = R - np.nanmean(R[use & (self.epoch == 0) & (noise == 0)])
        return R


def load_sites(files, targets):
    """Every monopolar LFP site and unit, by run. Sites below the 10-trial rule are returned with usable = False."""
    sites = []
    for name, d in files.items():
        subject = d.subject_id.iloc[0]
        w = windows(d)
        for c in [c for c in d.columns if is_site(c)]:
            y = d[c].to_numpy(dtype=float)
            kind = "unit" if "_micro_" in c else "LFP"
            if kind == "LFP":
                y = np.log10(y)                            # Methods: BGA values were log-transformed; log10 in A04v5
            for r, wr in w.groupby("run"):
                s = Site(subject, targets.target[subject], c, wr.reset_index(drop=True), y, kind)
                sites.append(s.set_time(d.time_t0.to_numpy()[: s.w.n.iloc[0]] if len(s.w) else np.zeros(1)))
    return sites


# ---- channel model (Methods, Permutation tests) ------------------------------------------------------------------

def trial_means(s, code=False):
    """Trial-window means: BSLN and SPEECH per trial. Fig. 3E,F legend: BSLN -0.5 to 0 s from stimulus onset, SPEECH 0
    to 0.5 s from speech onset. code: A04v5's windows, the whole baseline, the first 1 s of speech, and the first 1 s
    of the stimulus as a third epoch."""
    if code:
        masks = [s.epoch == 0, (s.epoch == 3) & (s.ts < 1), (s.epoch == 1) & (s.t < 1)]
    else:
        masks = [(s.epoch == 0) & (s.t >= -0.5), (s.epoch == 3) & (s.ts < 0.5)]
    rows = []
    for e, m in enumerate(masks):
        with np.errstate(invalid="ignore"):
            cnt = (m & np.isfinite(s.Y)).sum(1)
            val = np.where(m, s.Y, 0.0)
            val = np.nansum(val, 1) / np.where(cnt, cnt, np.nan)
            g = np.where(m, s.gtc, 0.0).sum(1) / np.where(m.sum(1), m.sum(1), np.nan)
        rows.append(pd.DataFrame({"y": val, "time": g, "noise": s.w.noise, "epoch": e, "trial": s.w.trial}))
    return pd.concat(rows).dropna().reset_index(drop=True)


def _design(d):
    x = ((d.time - d.time.mean()) / d.time.std()).to_numpy()
    E = [(d.epoch == e).to_numpy(float) for e in range(1, int(d.epoch.max()) + 1)]
    n = d.noise.to_numpy(float)
    base = [np.ones(len(d)), x, x ** 2]
    return base, [n], E, [n * e for e in E]


def _rss(X, Y):
    Q, _ = np.linalg.qr(X)
    return (Y ** 2).sum(0) - ((Q.T @ Y) ** 2).sum(0)


def channel_model(s, rng, n_perm=1000, code=False):
    """A ~ 1 + time + time^2 + NOISE + EPOCH + NOISE:EPOCH, and its residual permutation test. For each factor: the
    coefficient against the 2.5 to 97.5 percentile of its null (reading a), and the sequential ANOVA F against the 95th
    percentile of its null (reading b). The null permutes the residuals of the model without the factor and its
    interaction (A04v5, remove_predictor), within noise blocks and then across blocks (Methods); code: all residuals
    at random. Coefficients use treatment coding with QUIET and BSLN as reference, as A04v5 does."""
    d = trial_means(s, code)
    base, N, E, I = _design(d)
    full = np.column_stack(base + N + E + I)
    y = d.y.to_numpy()
    steps = [np.column_stack(base), np.column_stack(base + N), np.column_stack(base + N + E), full]
    pinv, dof = np.linalg.pinv(full), len(d) - full.shape[1]

    def stat(Y):
        b = pinv @ Y
        r = [_rss(X, Y) for X in steps]
        s2 = r[3] / dof
        return {"NOISE": (b[3], (r[0] - r[1]) / s2), "SPEECH": (b[4], (r[1] - r[2]) / len(E) / s2)}

    obs = stat(y[:, None])
    # blocks of consecutive trials of one condition (10 trials in the task)
    tr = d[["trial", "noise"]].drop_duplicates().sort_values("trial")
    block = dict(zip(tr.trial, (tr.noise.diff().fillna(0) != 0).cumsum()))
    blk = d.trial.map(block).to_numpy()
    order = np.lexsort((d.epoch.to_numpy(), d.trial.to_numpy()))
    by_block = [order[blk[order] == b] for b in np.unique(blk)]
    home = np.concatenate(by_block)
    out = {"site": s.id, "subject": s.subject, "region": s.region, "n_quiet": int((s.w.noise == 0).sum()),
           "n_noise": int((s.w.noise == 1).sum())}
    for name, reduced in (("NOISE", np.column_stack(base + E)), ("SPEECH", np.column_stack(base + N))):
        fit = reduced @ np.linalg.lstsq(reduced, y, rcond=None)[0]
        res = y - fit
        P = np.empty((len(y), n_perm))
        for k in range(n_perm):
            if code:
                P[:, k] = rng.permutation(res)
            else:
                P[home, k] = res[np.concatenate([rng.permutation(by_block[j]) for j in rng.permutation(len(by_block))])]
        null = stat(fit[:, None] + P)[name]
        lo, hi = np.quantile(null[0], [0.025, 0.975])
        c, F = obs[name][0][0], obs[name][1][0]
        out |= {f"{name}_coef": c, f"{name}_F": F, f"{name}_a": bool(c < lo or c > hi),
                f"{name}_b": bool(F > np.quantile(null[1], 0.95)), f"{name}_pF": (1 + (null[1] >= F).sum()) / (1 + n_perm)}
    return out


# ---- sliding-window test (Methods, Determining significant activation; A04v5, find_first_sig) ----------------------

CENTERS = np.round(np.arange(-2, 2.01, 0.1), 2)


def sliding(s, R, reading, lock="speech", ends=CENTERS, boot=None):
    """Unpaired t-test of a 250 ms window ending at each time against the 0.75 s before stimulus onset. reading "s1":
    one mean per trial and window (Methods). "s2": every sample of every trial (A04v5). A window counts when p < 0.01 in
    a run of more than 5 windows of one sign (A04v5). boot: a generator; the test is then the 95% interval of 500
    bootstrapped mean differences (Results, STN and GP are modulated, paragraph 6)."""
    t = s.ts if lock == "speech" else s.t
    base = (s.epoch == 0) & (s.t > -0.75)
    task = s.epoch > 0

    def pool(m):
        if reading == "s2":
            v = R[m]
            return v[np.isfinite(v)]
        c = (m & np.isfinite(R)).sum(1)
        return (np.where(m, np.nan_to_num(R), 0).sum(1) / np.where(c, c, np.nan))[c > 0]

    b = pool(base)
    beta, sig = np.full(len(ends), np.nan), np.zeros(len(ends))
    for i, e in enumerate(ends):
        v = pool(task & (t > e - 0.25 + 1e-9) & (t <= e + 1e-9))
        if len(v) < 3:
            continue
        beta[i] = v.mean() - b.mean()
        if boot is None:
            ok = stats.ttest_ind(v, b).pvalue < 0.01
        else:
            dd = (v[boot.integers(0, len(v), (500, len(v)))].mean(1) - b[boot.integers(0, len(b), (500, len(b)))].mean(1))
            lo, hi = np.quantile(dd, [0.025, 0.975])
            ok = lo > 0 or hi < 0
        sig[i] = np.sign(beta[i]) * ok
    if boot is None:
        for v in (-1, 1):
            for i, j in runs_of(sig == v):
                if j - i <= 5:
                    sig[i:j] = 0
    if not (sig != 0).any():
        return dict(type="ns", peak=np.nan, amp=np.nan, beta=beta, sig=sig)
    k = np.nanargmax(np.where(sig != 0, np.abs(beta), np.nan))
    return dict(type="INC" if beta[k] > 0 else "DEC", peak=ends[k], amp=beta[k], beta=beta, sig=sig)


# ---- time courses ---------------------------------------------------------------------------------------------------

def binned(x, R, edges):
    """Trials by bins: mean of R in bins of x, one trial per row."""
    out = np.full((len(R), len(edges) - 1), np.nan)
    for i in range(len(R)):
        ok = np.isfinite(R[i]) & np.isfinite(x[i])
        k = np.digitize(x[i][ok], edges) - 1
        v = R[i][ok]
        inside = (k >= 0) & (k < len(edges) - 1)
        c = np.bincount(k[inside], minlength=len(edges) - 1)
        out[i] = np.bincount(k[inside], v[inside], len(edges) - 1) / np.where(c, c, np.nan)
    return out


def window_mean(R, m):
    c = (m & np.isfinite(R)).sum(1)
    return np.where(m, np.nan_to_num(R), 0).sum(1) / np.where(c, c, np.nan)


# ---- demixed PCA, after the MATLAB toolbox github.com/machenslab/dPCA (commit 1def5b1), which A06 calls ------------
# Arrays are sites x condition x time (Xavg) and sites x condition x time x trial (X); K holds trials per site and
# condition. Two marginalizations: 0 condition with its interaction with time, 1 time (A06, combinedParams {1,[1 2]},{2}).

def tensor(sites, how, n_bins=100, max_trials=40, min_trials=5):
    """Warped, drift-corrected activity in 100 bins from -1 to 5.3 s, at most 40 trials per condition (A04v5, Convert
    data to tensor format), empty bins filled from the previous and then the next one, sites with 5 trials per condition
    (A06). NOISE is condition 1."""
    edges = np.linspace(-1, 5.3, n_bins + 1)
    X, K, ids = [], [], []
    for s in sites:
        B = binned(s.warp, s.drift_free(how), edges)
        B = pd.DataFrame(B).ffill(axis=1).bfill(axis=1).to_numpy()
        ok = np.isfinite(B).all(1)
        cond = [np.flatnonzero(ok & (s.w.noise.to_numpy() == c))[:max_trials] for c in (0, 1)]
        if min(map(len, cond)) < min_trials:
            continue
        x = np.full((2, n_bins, max_trials), np.nan)
        for c in (0, 1):
            x[c, :, : len(cond[c])] = B[cond[c]].T
        X.append(x), K.append([len(c) for c in cond]), ids.append(s.id)
    X, K = np.array(X), np.array(K)
    return X, K, ids


def _marg(Xc):
    time = Xc.mean(1, keepdims=True)
    return [(Xc - time).reshape(len(Xc), -1), np.broadcast_to(time, Xc.shape).reshape(len(Xc), -1)]


def noise_cov(Xavg, X, K):
    """dpca_getNoiseCovariance, not simultaneous, pooled: a diagonal matrix."""
    ss = np.nansum(X ** 2, 3) - Xavg ** 2 * K[:, :, None]
    return np.diag(ss.sum((1, 2)) / K.mean(1))


def dpca(Xavg, n_comp, lam, C, order=True):
    """dpca.m. n_comp components for each marginalization (a pair) or n_comp each and the best n_comp kept (a number)."""
    flat = Xavg.reshape(len(Xavg), -1)
    flat = flat - flat.mean(1, keepdims=True)
    total = (flat ** 2).sum()
    margs = _marg(flat.reshape(Xavg.shape))
    A = np.linalg.inv(flat @ flat.T + C + (total * lam) ** 2 * np.eye(len(flat)))
    each = (n_comp, n_comp) if np.isscalar(n_comp) else n_comp
    W, V, which = [], [], []
    for m, nc in enumerate(each):
        nc = min(nc, len(flat))
        if nc == 0:
            continue
        D = margs[m] @ flat.T @ A
        M = D @ flat
        val, U = np.linalg.eigh(M @ M.T)
        U = U[:, ::-1][:, :nc]
        W.append((U.T @ D).T), V.append(U), which.extend([m] * nc)
    W, V, which = np.hstack(W), np.hstack(V), np.array(which)
    flip = np.where(np.sign(V).sum(0) < 0, -1, 1)
    W, V = W * flip, V * flip
    if order:
        ev = np.array([1 - ((flat - np.outer(V[:, i], W[:, i] @ flat)) ** 2).sum() / total for i in range(W.shape[1])])
        o = np.argsort(-ev)[: n_comp if np.isscalar(n_comp) else sum(each)]
        return W[:, o], V[:, o], which[o], 100 * ev[o]
    return W, V, which, None


def _held_out(X, Xavg, K, rng):
    """One held-out trial per site and condition, and the training average without it (dpca_getTestTrials)."""
    pick = (rng.random(K.shape) * K).astype(int)
    test = np.take_along_axis(X, pick[:, :, None, None], 3)[..., 0]
    train = (Xavg * K[:, :, None] - test) / (K - 1)[:, :, None]
    ss = np.nansum(X ** 2, 3) - test ** 2 - train ** 2 * (K - 1)[:, :, None]
    return test, train, np.diag(ss.sum((1, 2)) / (K - 1).mean(1))


def optimize_lambda(X, K, rng, lambdas, n_rep=100, n_comp=25):
    """dpca_optimizeLambda, method "training", 25 components for each marginalization by default."""
    Xavg = np.nanmean(X, 3)
    err = np.zeros((len(lambdas), n_rep))
    for r in range(n_rep):
        test, train, C = _held_out(X, Xavg, K, rng)
        tc = test.reshape(len(X), -1)
        tc = tc - tc.mean(1, keepdims=True)
        tr = train.reshape(len(X), -1)
        margs = _marg((tr - tr.mean(1, keepdims=True)).reshape(train.shape))
        norm = sum((m ** 2).sum() for m in margs)
        for i, lam in enumerate(lambdas):
            W, V, which, _ = dpca(train, (n_comp, n_comp), lam, C, order=False)
            err[i, r] = sum(((margs[m] - V[:, which == m] @ (W[:, which == m].T @ tc)) ** 2).sum() for m in (0, 1)) / norm
    return lambdas[np.argmin(err.mean(1))], err.mean(1)


def decode(X, K, lam, rng, n_rep=101):
    """dpca_classificationAccuracy for the first NOISE component: share of held-out pseudo-trials whose projection is
    nearer to their own condition's training mean, at each time bin."""
    Xavg = np.nanmean(X, 3)
    hit = np.zeros(X.shape[2])
    for _ in range(n_rep):
        test, train, C = _held_out(X, Xavg, K, rng)
        W, _, _, _ = dpca(train, (1, 0), lam, C, order=False)
        mu = train.reshape(len(X), -1).mean(1)[:, None, None]
        a, b = np.tensordot(W[:, 0], train - mu, (0, 0)), np.tensordot(W[:, 0], test - mu, (0, 0))
        hit += (np.abs(b[0] - a[0]) <= np.abs(b[0] - a[1])).astype(float) + (np.abs(b[1] - a[1]) < np.abs(b[1] - a[0]))
    return hit / (2 * n_rep)


def shuffle_trials(X, K, rng):
    """dpca_classificationShuffled: whole trials shuffled between conditions within each site, trial counts kept."""
    S = np.full(X.shape, np.nan)
    for i in range(len(X)):
        allx = np.concatenate([X[i, 0, :, : K[i, 0]], X[i, 1, :, : K[i, 1]]], 1)
        allx = allx[:, rng.permutation(allx.shape[1])]
        S[i, 0, :, : K[i, 0]], S[i, 1, :, : K[i, 1]] = allx[:, : K[i, 0]], allx[:, K[i, 0]:]
    return S


# ---- small tests ----------------------------------------------------------------------------------------------------

def barnard(a, b, c, d):
    """One-sided (first p-value of R's barnard.test, the smaller tail) and two-sided Barnard test, pooled statistic, on
    [[a, b], [c, d]] with columns as the two groups."""
    T = np.array([[a, b], [c, d]])
    if (T.sum(0) == 0).any() or (T.sum(1) == 0).any():
        return np.nan, np.nan
    one = min(stats.barnard_exact(T, alternative=h, pooled=True).pvalue for h in ("less", "greater"))
    return one, stats.barnard_exact(T, pooled=True).pvalue
E
cd $TMPDIR/w && uv pip install -q --python v/bin/python matplotlib && cat > t1.py <<'E'
import sys; sys.path.insert(0,"entries/bullock-2026")
import time; t0=time.time()
import lombard as L, numpy as np, pandas as pd
pd.set_option("display.width",220); pd.set_option("display.max_columns",40)
F,lst=L.load_files(); T=L.load_targets(); print(lst.to_string()); 
for n,d in F.items():
    w=L.windows(d); print(n[:30],len(w), "label==trial",(w.label==w.trial).mean(), w[["on","bsln","off","sp_on","sp_off"]].describe().loc[["count","min","50%","max"]].round(2).to_string()); print("clipped",w.clipped.sum(),w.groupby(["run","noise"]).size().to_dict())
    print(w[w.label!=w.trial].head().to_string())
S=L.load_sites(F,T)
for s in S: print(s.id,s.region,s.kind,s.usable,"dropped",s.dropped,"good",s.good.sum(),(s.w.noise==0).sum(),(s.w.noise==1).sum(), "trials", (s.w.trial.min(),s.w.trial.max()) if len(s.w) else None)
print(T.loc[["DM1015","DM1033","DM1037"]].T.to_string()); print(time.time()-t0)
E
v/bin/python -I t1.py
```

```
file        id     bytes                               md5  md5_ok    rows
0       sub-DM1015_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet  64358970  26057745  eafed8a38e1fe0f9c932c3b80308eb45    True  141120
1       sub-DM1033_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet  64358973  17249057  31a3c26a8c13cb229917bfe98c0b663f    True   70560
2       sub-DM1037_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet  64358976  17734014  93db8e521aeea7e74b05efd9281d96a7    True   70560
3  sub-DM1033_ses-intraop_task-lombard_run-3_tlock-stimulus_FR.parquet  64358997   1849981  09bbeb832d2970494cdfe563a30db419    True   72000
4  sub-DM1015_ses-intraop_task-lombard_run-2_tlock-stimulus_FR.parquet  64359000   1402204  73c72157105d9775f87ff258c988f396    True   72000
5  sub-DM1037_ses-intraop_task-lombard_run-1_tlock-stimulus_FR.parquet  64359003   1700776  f59467a8bae5307a399c99a501494655    True   72000
sub-DM1015_ses-intraop_task-lo 160 label==trial 1.0           on    bsln     off   sp_on  sp_off
count  160.0  158.00  160.00  160.00  160.00
min      0.0   -1.05    1.75    2.39    3.95
50%      0.0   -1.03    1.93    3.08    4.85
max      0.0   -1.02    2.28    3.63    6.42
clipped 0 {(2, 0): 40, (2, 1): 40, (3, 0): 40, (3, 1): 40}
Empty DataFrame
Columns: [run, trial, label, noise, start, n, on, off, bsln, sp_on, sp_off, clipped, gtc]
Index: []
sub-DM1033_ses-intraop_task-lo 80 label==trial 0.9875          on   bsln    off  sp_on  sp_off
count  80.0  79.00  80.00  79.00   79.00
min     0.0  -1.05   1.75   2.26    3.33
50%     0.0  -1.03   1.93   2.77    5.15
[... 74 more lines not kept]
```

**Agent**

The link to the paper's subject table is exact for DM1033 and DM1037: 77 and 79 LFP trials, and 59 and 55 unit trials. Next I'm prototyping the analyses, split into parallel parts.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > hdr.py <<'E'
import sys; sys.path.insert(0,"entries/bullock-2026")
import time,warnings; warnings.filterwarnings("ignore"); t0=time.time()
import lombard as L, numpy as np, pandas as pd
from scipy import stats
pd.set_option("display.width",230); pd.set_option("display.max_columns",40)
F,lst=L.load_files(); T=L.load_targets(); S=[s for s in L.load_sites(F,T) if s.usable]
lfp=[s for s in S if s.kind=="LFP"]; su=[s for s in S if s.kind=="unit"]
E
cat > a1.py <<'E'
exec(open(sys.argv[1]).read()) if 0 else None
import sys; exec(open(sys.argv[1]).read())
for nm,ss in (("lfp",lfp),("su",su)):
  for code in (False,True):
    r=L.rng_for("fig3e-lfp-proportions"); t=time.time()
    M=pd.DataFrame([L.channel_model(s.code_selection() if code else s,r,500 if code else 1000,code) for s in ss])
    print(nm,"code" if code else "methods",round(time.time()-t,1)); print(M.drop(columns=["subject"]).round(4).to_string())
E
cat > a2.py <<'E'
import sys; exec(open(sys.argv[1]).read())
for s in S:
  for how in ("methods","code"):
    R=s.drift_free(how); o=[]
    for rd in ("s1","s2"):
        x=L.sliding(s,R,rd); o+= [rd,x["type"],x["peak"],round(x["amp"],3)]
    y=L.sliding(s,R,"s1",boot=np.random.default_rng(0)); o+=["b1",y["type"],y["peak"]]
    for rd in ("s1","s2"):
        x=L.sliding(s,R,rd,lock="stim",ends=np.round(np.arange(.3,2.01,.1),2)); o+=["stim"+rd,x["type"],x["peak"]]
    print(s.id,how,*o)
print(time.time()-t0)
E
cat > a3.py <<'E'
import sys; exec(open(sys.argv[1]).read())
print("load",time.time()-t0)
for nm,ss in (("lfp",lfp),("su",su)):
  for how in ("methods","code"):
    X,K,ids=L.tensor(ss,how); r=np.random.default_rng(1)
    t=time.time(); lam,err=L.optimize_lambda(X,K,r,np.logspace(-7,2,20),n_rep=20); tl=time.time()-t
    W,V,w,ev=L.dpca(np.nanmean(X,3),10,lam,L.noise_cov(np.nanmean(X,3),X,K))
    print(nm,how,X.shape,K.tolist(),"lam",lam,"t",round(tl,1)); print(" marg",w," ev",ev.round(1))
    for l2 in (6.95e-5,0.0483):
        W2,V2,w2,ev2=L.dpca(np.nanmean(X,3),10,l2,L.noise_cov(np.nanmean(X,3),X,K)); print("   lam",l2,w2,ev2.round(1))
    t=time.time(); acc=L.decode(X,K,lam,r); td=time.time()-t
    print(" acc mean",acc.mean().round(3),"min",acc.min().round(3),"t",round(td,2))
    a,b=V[:,w==1][:,0],V[:,w==0][:,0]; print(" kendall",stats.kendalltau(a,b).pvalue,"angle",np.degrees(np.arccos(a@b/np.linalg.norm(a)/np.linalg.norm(b))))
E
export OPENBLAS_NUM_THREADS=1; for i in 1 2 3; do (time v/bin/python -I a$i.py hdr.py) > o$i.txt 2>&1 & done; wait; cat o1.txt o2.txt o3.txt
```

```
lfp methods 0.4
                site region  n_quiet  n_noise  NOISE_coef  NOISE_F  NOISE_a  NOISE_b  NOISE_pF  SPEECH_coef  SPEECH_F  SPEECH_a  SPEECH_b  SPEECH_pF
0  DM1015_2_macro_Lm     GP       34       37      0.0201   0.5681    False    False    0.3506       0.0406    2.3843     False     False     0.1019
1  DM1015_3_macro_Lm     GP       37       40      0.0119   0.0635    False    False    0.8102       0.0452    3.6933     False     False     0.0559
2  DM1015_2_macro_Lc     GP       34       37      0.0324   0.7640    False    False    0.3626       0.0690    4.3690     False      True     0.0410
3  DM1015_3_macro_Lc     GP       37       40      0.0193   0.1752    False    False    0.7443       0.0546    4.6146      True      True     0.0370
4  DM1033_3_macro_Ll    STN       37       40     -0.0009   0.1900    False    False    0.5814       0.0540   42.2390      True      True     0.0010
5  DM1033_3_macro_Lc    STN       37       40      0.0065   2.1940    False    False    0.1499       0.0411   26.2052      True      True     0.0010
6  DM1033_3_macro_Lp    STN       37       40     -0.0036   0.8886    False    False    0.4226       0.0165   11.8847     False      True     0.0010
7  DM1037_1_macro_Lm    STN       40       40      0.0047   0.0462    False    False    0.8521       0.0488   17.1902      True      True     0.0010
8  DM1037_1_macro_Lc    STN       40       40      0.0173   0.1346    False    False    0.5804       0.0511   11.1114      True      True     0.0020
9  DM1037_1_macro_Lp    STN       40       40      0.0122   0.0906    False    False    0.6264       0.0230    3.0714      True     False     0.0979
lfp code 0.1
                site region  n_quiet  n_noise  NOISE_coef  NOISE_F  NOISE_a  NOISE_b  NOISE_pF  SPEECH_coef  SPEECH_F  SPEECH_a  SPEECH_b  SPEECH_pF
0  DM1015_2_macro_Lm     GP       28       35      0.0283   6.1926    False     True    0.0100       0.0415    6.3367     False      True     0.0040
1  DM1015_3_macro_Lm     GP       
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; curl -sL -m 25 -o dabi.html -w "%{http_code} %{url_effective} %{size_download}\n" https://dabi.loni.usc.edu/projects/U01NS117836; sed 's/<[^>]*>/ /g' dabi.html | tr -s ' \n' | head -c 1500; echo; for u in https://dabi.loni.usc.edu/api/projects/U01NS117836 https://dabi.loni.usc.edu/dsi/U01NS117836 https://dabi.loni.usc.edu/data; do curl -sL -m 15 -o /dev/null -w "%{http_code} %{url_effective} %{size_download}\n" $u; done; grep -rl -i "dabi" docs | head
```

**Agent calls WebSearch**

```json
{
 "query": "DABI Data Archive for the Brain Initiative access data request account required download U01NS117836 Cortical-Basal Ganglia Speech Networks"
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > a4.py <<'E'
import sys; exec(open(sys.argv[1]).read())
# link counts after code exclusions
for sub in ("DM1015","DM1033","DM1037"):
    for k in ("LFP","unit"):
        ss=[s for s in L.load_sites(F,T) if s.subject==sub and s.kind==k and len(s.w)]
        full={(s.run,t) for s in ss for t in s.w.trial}; no1={x for x in full if x[1]!=1}
        cs={(s.run,t) for s in ss for t in s.code_selection().w.trial} if ss else set()
        print(sub,k,len(ss),"trials",len(full),"no first",len(no1),"code",len(cs))
for nm,ss in (("lfp",lfp),("su",su)):
  for how in ("methods","code"):
    X,K,ids=L.tensor(ss,how); r=np.random.default_rng(1)
    lam,err=L.optimize_lambda(X,K,r,np.logspace(-7,2,28),n_rep=100); Xa=np.nanmean(X,3); tv=((Xa.reshape(len(X),-1)-Xa.reshape(len(X),-1).mean(1,keepdims=True))**2).sum()
    print(nm,how,"lam",lam,"totalVar",tv,"err",err.round(3)[::4])
    for l2 in (lam,6.95e-5,0.0483):
        W,V,w,ev=L.dpca(Xa,10,l2,0*np.eye(len(X))); a,b=V[:,w==1][:,0],V[:,w==0][:,0]
        p=np.tensordot(W[:,w==0][:,0],Xa,(0,0)); d=p[1]-p[0]
        c=np.tensordot(W[:,w==1][:,0],Xa,(0,0)).mean(0)
        print("   lam %.3g"%l2,w,ev.round(1),"kend %.3g ang %.1f"%(stats.kendalltau(a,b).pvalue,np.degrees(np.arccos(a@b))),"onesign",abs(np.sign(d).sum()),"sd/mean",(d.std()/abs(d.mean())).round(2))
E
v/bin/python -I a4.py hdr.py
```

Result: the fetched text is not kept.

```
DM1015 LFP 4 trials 148 no first 147 code 144
DM1015 unit 0 trials 0 no first 0 code 0
DM1033 LFP 3 trials 77 no first 77 code 77
DM1033 unit 2 trials 60 no first 59 code 59
DM1037 LFP 3 trials 80 no first 79 code 79
DM1037 unit 2 trials 56 no first 55 code 55
lfp methods lam 0.21544346900318823 totalVar 2.757486933357308 err [0.914 0.914 0.914 0.914 0.914 0.916 0.998]
   lam 0.215 [1 0 1 0 1 0 1 0 1 0] [61.7 15.1  5.6  3.5  2.3  2.   1.7  1.3  0.3  0.3] kend 0.0726 ang 156.4 onesign 36.0 sd/mean 1.91
   lam 6.95e-05 [1 0 1 0 1 1 0 0 0 0] [64.7 15.3  9.3  6.4  5.2  4.4  3.7  3.3  2.4  2.2] kend 0.484 ang 137.7 onesign 20.0 sd/mean 2.91
   lam 0.0483 [1 0 1 0 1 0 1 0 0 0] [64.8 15.5  9.1  6.4  5.   4.2  4.2  3.7  1.9  1.5] kend 0.601 ang 138.4 onesign 26.0 sd/mean 2.53
lfp code lam 0.21544346900318823 totalVar 2.759624579728765 err [0.914 0.914 0.914 0.914 0.914 0.916 0.998]
   lam 0.215 [1 0 1 0 1 0 1 0 1 0] [61.6 15.2  5.6  3.5  2.3  2.   1.7  1.3  0.3  0.3] kend 0.0466 ang 156.3 onesign 38.0 sd/mean 1.87
   lam 6.95e-05 [1 0 1 0 1 1 0 0 0 0] [64.6 15.3  9.3  6.5  5.2  4.5  3.7  3.3  2.3  2.2] kend 0.484 ang 137.5 onesign 20.0 sd/mean 2.81
   lam 0.0483 [1 0 1 0 1 0 1 0 0 0] [64.8 15.5  9.1  6.5  5.   4.3  4.2  3.7  1.8  1.5] kend 0.727 ang 138.2 onesign 26.0 sd/mean 2.45
su methods lam 0.004641588833612773 totalVar 22243.810336175717 err [0.914 0.914 0.914 0.913 0.955 1.    1.   ]
   lam 0.00464 [1 0 0 0 1 1 0 1] [57.7  4.7  4.4  2.9  2.5  1.2  0.2  0.1] kend 0.75 ang 76.0 onesign 20.0 sd/mean 88.81
   lam 6.95e-05 [1 0 1 0 0 1 0 1] [71.2 12.9  9.5  9.1  7.6  4.4  3.4  2.2] kend 0.75 ang 84.4 onesign 18.0 sd/mean 223.42
   lam 0.0483 [1 0 0 1 0 1 0 1] [1.8 0.1 0.1 0.  0.  0.  0.  0. ] kend 0.75 ang 41.1 onesign 14.0 sd/mean 23.03
su code lam 0.004641588833612773 totalVar 22808.51532104129 err [0.916 0.916 0.916 0.915 0.957 1.    1.   ]
   lam 0.00464 [1 0 0 0 1 1 0 1] [55.9  5.   5.   2.9  2.6  1.1  0.2  0.1] kend 0.0833 ang 157.7 onesign 22.0 sd/mean 2.89
[... 3 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz",
 "args": "Three small static matplotlib figures in a notebook: line time courses by region (2 series), voice intensity by condition (2 series), dPCA component time course"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/f77cd080b33356c3cd80e5c36a0a075e/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |


## User Request

Three small static matplotlib figures in a notebook: line time courses by region (2 series), voice intensity by condition (2 series), dPCA component time course

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > a5.py <<'E'
import sys; exec(open(sys.argv[1]).read())
W=pd.concat([L.windows(d).assign(subject=d.subject_id.iloc[0]) for n,d in F.items() if "TFR" in n])
W["prep"]=W.sp_on-W.off; W["sp"]=W.sp_off-W.sp_on
print(W.groupby(["subject","run"])[["off","prep","sp"]].agg(["mean","count"]).round(3).to_string()); m=W.groupby(["subject","run"])[["off","prep","sp"]].mean(); print(m.mean(),m.std())
rows=[]
for n,d in F.items():
    if "TFR" not in n: continue
    w=L.windows(d)
    I=d.acousticspectrum_intensity.to_numpy(); P=d.acousticspectrum_pitch.to_numpy(); t=d.time_t0.to_numpy()[:882]
    for r in w.itertuples():
        if not np.isfinite(r.sp_on): continue
        k=(t>=r.sp_on)&(t<r.sp_off); b=(t>=-1)&(t<0); i=I[r.start:r.start+882]; p=P[r.start:r.start+882][k]; p=p[p>0]
        rows.append((d.subject_id.iloc[0],r.run,r.noise,np.nanmean(i[k]),np.nanmean(i[b]),p.mean() if len(p) else np.nan,len(p)/k.sum()))
B=pd.DataFrame(rows,columns="s run noise I Ib f0 voiced".split())
g=B.groupby(["s","noise"])[["I","Ib","f0","voiced"]].mean(); print(g.round(4).to_string())
for v in ("I","f0"):
    q=g[v].unstack(); print(v,stats.ttest_rel(q[1],q[0],alternative="greater"))
for k,x in B.groupby("s"): print(k,stats.ttest_ind(x.I[x.noise==1],x.I[x.noise==0]).pvalue)
# clock: TFR vs FR behaviour on the same GTC; epoch-lag check
for sub in ("DM1015","DM1033","DM1037"):
    a=next(d for n,d in F.items() if sub in n and "TFR" in n); b=next(d for n,d in F.items() if sub in n and "TFR" not in n)
    b=b.dropna(subset=["acousticspectrum_intensity"]).drop_duplicates("time_GTC").sort_values("time_GTC"); a=a[a.run_id==b.run_id.iloc[0]].dropna(subset=["acousticspectrum_intensity"]).drop_duplicates("time_GTC").sort_values("time_GTC")
    for lag in (-.05,-.03,-.01,0,.01,.03,.05):
        y=np.interp(b.time_GTC+lag,a.time_GTC,a.acousticspectrum_intensity); print(sub,lag,round(np.corrcoef(y,b.acousticspectrum_intensity)[0,1],4),end=" ; ")
    print()
# lag
for s in S:
    R=s.drift_free("methods"); cs=[]
    sp=(s.ts>=0)&(s.ts<s.w.sp_off.to_numpy()[:,None]-s.w.sp_on.to_numpy()[:,None])
    Y=s.Y
    for lag in range(-150,151,25):
        A=np.roll(sp,lag,1); ok=np.isfinite(Y)&(s.t>-1.8)&(s.t<6.5)&s.good[:,None]
        cs.append(np.corrcoef(A[ok],Y[ok])[0,1])
    print(s.id,np.round(cs,2))
E
v/bin/python -I a5.py hdr.py
```

```
off         prep           sp      
              mean count   mean count   mean count
subject run                                       
DM1015  2    1.981    80  1.113    80  1.792    80
        3    1.981    80  1.112    80  1.768    80
DM1033  3    1.981    80  0.818    79  2.395    79
DM1037  1    1.981    80  0.950    80  1.916    80
off     1.980969
prep    0.998181
sp      1.967609
dtype: float64 off     0.000063
prep    0.142593
sp      0.292074
dtype: float64
                   I      Ib        f0  voiced
s      noise                                  
DM1015 0      0.2615  0.0305  127.5339  0.8196
       1      0.3481  0.0387  134.3186  0.8390
DM1033 0      0.1041  0.0173   82.5600  0.6226
       1      0.1535  0.0254   87.7256  0.6652
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "slot|surface" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -40; cat > $TMPDIR/w/a6.py <<'E'
import sys; exec(open(sys.argv[1]).read())
from itertools import product
seeds=(0,)
CM={}
for s in lfp: CM[s.id]=L.channel_model(s,np.random.default_rng(3))
R={(s.id,h):s.drift_free(h) for s in S for h in("methods","code")}
SL={(s.id,h,q):L.sliding(s,R[s.id,h],q) for s in S for h in("methods","code") for q in("s1","s2")}
def boot_mean_ci(M,rng,n=500):
    i=rng.integers(0,len(M),(n,len(M))); return np.nanquantile(np.nanmean(M[i],1),[.025,.975],0)
edges=np.arange(0,2.001,.05)
for q,act in product(("s1","s2"),"ab"):
    A=[s for s in lfp if (CM[s.id]["SPEECH_"+act] or CM[s.id]["NOISE_"+act]) and SL[s.id,"methods",q]["type"]=="INC"]
    G=[s for s in A if s.region=="GP"]; N=[s for s in A if s.region=="STN"]
    print(q,act,"GP",len(G),"STN",len(N))
    # speech activation
    def ep(s):
        r=R[s.id,"methods"]; f=(s.warp-3)/2.3
        return [np.nanmean(r[m]) for m in (s.epoch==0,s.epoch==2,(s.epoch==3)&(f<=1/3),(s.epoch==3)&(f>1/3)&(f<=2/3),(s.epoch==3)&(f>2/3))]
    for nm,ss in (("INC",A),("all",lfp)):
        E=np.array([ep(s) for s in ss]); print("  act",nm,(E[:,1:]-E[:,:1]).mean(0).round(4),[round(stats.ttest_rel(E[:,k],E[:,0]).pvalue,4) for k in range(1,5)])
    for nm,ss in (("GP",G),("STN",N)):
        if not ss: continue
        M=np.array([np.nanmean(L.binned(s.warp,R[s.id,"methods"],edges),0)-np.nanmean(R[s.id,"methods"][s.epoch==0]) for s in ss]); lo,hi=boot_mean_ci(M,np.random.default_rng(1)); print("  stim",nm,(lo>0).sum(),"longest",max([j-i for i,j in L.runs_of(lo>0)],default=0),M.mean().round(4))
    if G and N:
        e2=np.arange(-.5,1.501,.05)
        tr=lambda s:np.nanmean(L.binned(s.t-s.w.off.to_numpy()[:,None],np.where(s.epoch>=0,R[s.id,"methods"],np.nan),e2),0)-np.nanmean(R[s.id,"methods"][s.epoch==0])
        g,n=np.array([tr(s) for s in G]),np.array([tr(s) for s in N]); r=np.random.default_rng(2)
        for b in "ab":
            d=g[r.integers(0,len(g),500)]-n[r.integers(0,len(n),500)] if b=="a" else g[r.integers(0,len(g),(500,len(g)))].mean(1)-n[r.integers(0,len(n),(500,len(n)))].mean(1)
            lo,hi=np.quantile(d,[.025,.975],0); k=(e2[:-1]>=-1e-9)&(e2[:-1]<1-1e-9); print("  div",b,"STN>GP bins",(hi[k]<0).sum(),"of",k.sum(),"GP>STN",(lo[k]>0).sum(),np.flatnonzero(hi[k]<0))
        pg=np.array([SL[s.id,"methods",q]["peak"] for s in G]);pn=np.array([SL[s.id,"methods",q]["peak"] for s in N])
        for b in "ab":
            f=(lambda p:p[r.integers(0,len(p),500)]) if b=="a" else (lambda p:p[r.integers(0,len(p),(500,20))].mean(1))
            x,y=f(pn),f(pg); print("  peak",b,"STN",x.mean().round(2),np.quantile(x,[.025,.975]).round(2),"GP",y.mean().round(2),np.quantile(y,[.025,.975]).round(2),"diff",(y-x).mean().round(2),np.quantile(y-x,[.025,.975]).round(2))
print(time.time()-t0)
E
cd $TMPDIR/w; v/bin/python -I a6.py hdr.py
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
77:aqua, yellow, magenta) sit below 3:1 contrast on the light surface: the
79:steps sit in the dark band (OKLCH L ~ 0.48-0.70), clear 3:1 on the dark surface,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
93:once, the second takes the next categorical slot's hue (orange), each as its own
105:to recede toward the surface. For an **ordinal** ramp (discrete ordered marks -
106:funnel stages, tiers - validated with `--ordinal`), the step nearest the surface
119:| role | hex | light-surface contrast | dark-surface contrast |
126:Dark: same four steps - all clear 3:1 on the dark surface (`#191919`), and good
127:is the same green as dark slot 6. On the light surface, warning and
130:deliberately distinct from the categorical slots so a status color never
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/claims_edit.py <<'E'
import re
p="claims/bullock-2026.yaml"; s=open(p).read()
LINK="participant-target-link"
region="""figs5-targets-similar-behavior fig2d-lfp-speech-activation fig2d-stimulus-no-lfp-response fig2d-stn-gp-divergence fig2d-lfp-peak-times fig2d-gp-lfp-peaks-later
fig2e-su-peak-times fig2e-su-peak-no-region-difference fig2f-lfp-not-clustered fig2g-su-clustered fig2g-stn-su-centroid fig2g-gp-su-centroid fig3a-lfp-no-loudness-scaling fig3a-gp-inverted-u
fig3b-su-no-loudness-scaling figs10-gp-loudness-mid-sentence fig3c-gp-noise-baseline fig3c-gp-noise-speech fig3c-stn-no-noise-effect figs11-shuffled-labels-no-effect fig3d-su-no-group-noise-effect""".split()
head,rest=s.split("claims:\n- id: ",1); body,checks=rest.split("\nchecks:\n",1)
cl=("- id: "+body).split("\n- id: "); cl[0]=cl[0][6:]
out=[]
for c in cl:
    i=c.split("\n",1)[0]
    if i in region:
        c=c.rstrip("\n")
        c=c.replace("\n  depends_on:\n",f"\n  data: with_labels\n  depends_on:\n  - {LINK}\n",1) if "\n  depends_on:\n" in c else c+f"\n  data: with_labels\n  depends_on:\n  - {LINK}"
        region.remove(i)
    out.append(c)
assert not region
link=f"""{LINK}
  kind: link
  data: with_labels
  statement: The DBS target of each deposited participant, which the files do not give, can be taken from the
    subject table in the paper's code repository, whose participants and recording counts are those of the deposit.
  source: Registry check, written by the author of attempt 01; A01_00_subject-metadata.tsv in
    20230524-subctx-lfp-group-PLB of the paper's code repository at the commit named in the opening comment
  criterion: Participants are matched by identifier (DM1015, DM1033, DM1037). For each, the deposit's number of
    monopolar LFP channels by run, of runs, of units and of trials, for LFP and units apart, is compared with the
    table (nc, nr and nt). Trials are counted after A04v5's exclusions (the first trial of a run, trials outside
    1.5 IQR), the table's own basis. Reproduced when every participant is in the table with a target, and all the
    LFP counts agree; the unit counts are reported and any that disagree are named. Partially reproduced
    when the identifiers match and only some LFP counts agree."""
out.append(link)
open(p,"w").write(head+"claims:\n- id: "+"\n- id: ".join(out)+"\nchecks:\n"+checks)
E
python $TMPDIR/w/claims_edit.py && git diff --stat && git diff claims | grep '^-' | head; tail -50 claims/bullock-2026.yaml | head -20
cat > $TMPDIR/w/nb.py <<'E'
import nbformat as nbf, json, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from texts import MD
nb=nbf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}}
C=nb.cells
def md(k): C.append(nbf.v4.new_markdown_cell(MD[k].strip()))
def code(src,*tags):
    c=nbf.v4.new_code_cell(src.strip("\n")); 
    if tags: c.metadata["tags"]=list(tags)
    C.append(c)
md("header")
code('''
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"          # many small fits: one linear-algebra thread each
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import signal, stats

import lombard as L

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6",
                     "font.size": 9, "figure.dpi": 110})
BLUE, ORANGE, INK = "#257de0", "#d9622b", "#444444"
OFFSETS = (0, 1000, 2000, 3000, 4000)             # the claim's seed and four more (protocol)

started = time.time()
files, listing = L.load_files()
targets = L.load_targets()
sites = L.load_sites(files, targets)
usable = [s for s in sites if s.usable]
lfp = [s for s in usable if s.kind == "LFP"]
units = [s for s in usable if s.kind == "unit"]
print(f"figshare:{L.ARTICLE}/{L.VERSION}, read in {time.time() - started:.0f} s")
print(listing.to_string(index=False))
''')
md("check")
code('''
tables = {n: L.windows(d).assign(subject=d.subject_id.iloc[0], kind="LFP" if "TFR" in n else "rate") for n, d in files.items()}
W = pd.concat(tables.values(), ignore_index=True)
print("Trial windows by participant, run and condition (0 QUIET, 1 NOISE):")
print(W.groupby(["kind", "subject", "run", "noise"]).size().unstack().to_string())
print("\\nTrials whose own label (trial_id) is not their order in the run:")
print(W[W.label != W.trial][["kind", "subject", "run", "trial", "label"]].to_string(index=False))
print("Trials without annotated speech:", int(W[W.kind == "LFP"].sp_on.isna().sum()), "; with speech cut by the window's end:",
      int(W[W.kind == "LFP"].clipped.sum()))
print("\\nSites and units used (region from the paper's subject table):")
print(pd.DataFrame([{"site": s.id, "region": s.region, "kind": s.kind, "usable": s.usable, "empty_trials": s.dropped,
                     "quiet": int((s.w.noise == 0).sum()), "noise": int((s.w.noise == 1).sum()),
                     "min": np.nanmin(s.Y) if len(s.w) else np.nan, "median": np.nanmedian(s.Y) if len(s.w) else np.nan,
                     "max": np.nanmax(s.Y) if len(s.w) else np.nan} for s in sites]).round(3).to_string(index=False))
print("LFP values are log10 of power, in units the deposit does not give; unit values are spikes/s if the column holds a rate.")
step = pd.concat([d.groupby(np.arange(len(d)) // (900 if len(d) % 882 else 882)).time_GTC.apply(lambda x: np.median(np.diff(x)))
                  for d in files.values()])
print(f"\\nSampling step from time_GTC: {step.min():.4f} to {step.max():.4f} s (Methods: 100 Hz)")
for v in ("acousticspectrum_intensity", "acousticspectrum_pitch"):
    print(v, "range over files:", [tuple(np.round([d[v].min(), d[v].max()], 3)) for d in files.values()])
b = pd.concat(files.values())
print("Samples marked as more than one of gap, stimulus and speech:", int(((b.beh_itg + b.beh_audio + b.beh_sentence) > 1).sum()))
''',"sanity")
code('''
# Do the signals share the clock of the annotations? Voice intensity in the LFP and rate tables at equal time_GTC, and
# the correlation of each site's activity with the annotated speech period when that period is shifted in time.
for sub in ("DM1015", "DM1033", "DM1037"):
    a, b = (next(d for n, d in files.items() if sub in n and ("TFR" in n) == k).drop_duplicates(["run_id", "time_GTC"])
            .dropna(subset=["acousticspectrum_intensity"]).sort_values("time_GTC") for k in (True, False))
    a = a[a.run_id == b.run_id.iloc[0]]
    r = {lag: np.corrcoef(np.interp(b.time_GTC + lag, a.time_GTC, a.acousticspectrum_intensity), b.acousticspectrum_intensity)[0, 1]
         for lag in (-0.03, 0, 0.03)}
    print(sub, "intensity, rate table against LFP table, r at lags -0.03, 0, 0.03 s:", np.round(list(r.values()), 3))
lags = np.arange(-150, 151, 25)
print("\\nCorrelation of activity with the speech annotation shifted by (s):", (lags / 100).tolist())
for s in usable:
    speech = (s.epoch == 3)
    ok = np.isfinite(s.Y) & (s.t > -1.8) & (s.t < 6.5) & s.good[:, None]
    print(f"{s.id:34s}", np.round([np.corrcoef(np.roll(speech, k, 1)[ok], s.Y[ok])[0, 1] for k in lags], 2))
''',"sanity")
md("check2")
code('''
print("Participants in the deposit:", sorted({d.subject_id.iloc[0] for d in files.values()}), "; the paper has 23.")
print("LFP sites by run:", len(lfp), "of the paper's 100 (90 in its channel models); usable units:", len(units), "of 58 (55).")
print(pd.crosstab([s.region for s in usable], [s.kind for s in usable]).to_string())
print("Tables of electrode coordinates, vowel timing, formants, respiration, clinical scores or raw signals: none in the file list.")
''',"finding-three-participants")
code('''
name = next(n for n in files if "DM1015" in n and "_FR" in n)
d = files[name]
print(name)
print("run_id in the table:", d.run_id.unique())
for c in d.columns[["micro" in c for c in d.columns]]:
    print(f"  {c}: {d[c].notna().sum()} values in {len(d)} rows")
''',"finding-empty-units")
code('''
for name, d in files.items():
    on = L.windows(d).on
    print(f"{name[:60]:60s} annotated stimulus onset at time_t0 = {on.min():+.3f} to {on.max():+.3f} s")
''',"finding-time-zero")
code('''
for name, d in files.items():
    n = 900 if len(d) % 882 else 882
    print(f"{name[:40]:40s} rows {len(d)}, windows {len(d) // n}, rows that repeat a (run_id, trial_id, time_t0): "
          f"{d.duplicated(['run_id', 'trial_id', 'time_t0']).sum()}, rows labelled with a neighbouring trial: "
          f"{(d.trial_id.to_numpy() != np.repeat(d.trial_id.to_numpy()[250::n], n)).sum()}")
print("Columns with a description in the files or on the archive: 0 of", len(set().union(*[set(d.columns) for d in files.values()])))
''',"finding-overlapping-windows")
md("link")
code('''
rows = []
for sub in ("DM1015", "DM1033", "DM1037"):
    for kind, k in (("LFP", "LFP"), ("unit", "SU")):
        ss = [s for s in sites if s.subject == sub and s.kind == kind]
        full = [s for s in ss if len(s.w)]
        kept = {(s.run, t) for s in full for t in s.code_selection().w.trial}
        t = targets.loc[sub]
        rows.append({"participant": sub, "target": t.target, "kind": kind, "channels": len(ss), "with_data": len(full), "table_nc": t[f"nc_{k}"],
                     "runs": len({s.run for s in full}), "table_nr": t[f"nr_{k}"], "trials": len(kept), "table_nt": t[f"nt_{k}"]})
link = pd.DataFrame(rows)
print(link.to_string(index=False))
x = link[link.kind == "LFP"]
print("\\nAll LFP counts agree:", bool(((x.with_data == x.table_nc) & (x.runs == x.table_nr) & (x.trials == x.table_nt)).all()))
''',"claim:participant-target-link")
md("link_r")
md("beh")
code('''
rows = []
for name, d in files.items():
    if "TFR" not in name:
        continue
    I, P, t = d.acousticspectrum_intensity.to_numpy(), d.acousticspectrum_pitch.to_numpy(), d.time_t0.to_numpy()[:882]
    for r in tables[name].itertuples():
        if not np.isfinite(r.sp_on):
            continue
        k = (t >= r.on + r.sp_on) & (t < r.on + r.sp_off)
        i, p = I[r.start:r.start + 882], P[r.start:r.start + 882][k]
        rows.append({"subject": r.subject, "run": r.run, "noise": r.noise, "speech": np.nanmean(i[k]),
                     "gap": np.nanmean(i[(t >= -1) & (t < 0)]), "f0": p[p > 0].mean(), "voiced": np.mean(p > 0)})
beh = pd.DataFrame(rows)
mean = beh.groupby(["subject", "noise"])[["speech", "gap", "f0", "voiced"]].mean()
print(mean.round(4).to_string())
x = mean.speech.unstack()
r = stats.ttest_rel(x[1], x[0], alternative="greater")
print(f"\\nVoice intensity, NOISE above QUIET, one-sided paired t-test: t = {r.statistic:.2f}, p = {r.pvalue:.4f}, n = {len(x)} participants")
print("NOISE minus QUIET, speech:", (x[1] - x[0]).round(3).to_dict(), "; in the silent gap:", (mean.gap.unstack()[1] - mean.gap.unstack()[0]).round(4).to_dict())
''',"claim:fig1d-lombard-intensity")
md("fig1d_r")
md("fig1e")
code('''
for by in (["subject"], ["subject", "run"]):
    ok = []
    for k, g in beh.groupby(by):
        a, b = g.speech[g.noise == 1], g.speech[g.noise == 0]
        p = stats.ttest_ind(a, b).pvalue
        ok.append(p < 0.05 and a.mean() > b.mean())
        print("(a) pooled runs" if len(by) == 1 else "(b) single run", k, f"NOISE {a.mean():.3f} (n={len(a)}), QUIET {b.mean():.3f} (n={len(b)}), p = {p:.2g}")
    print(f"   significant increase: {sum(ok)} of {len(ok)} = {100 * np.mean(ok):.0f}%")
''',"claim:fig1e-lombard-every-participant")
md("fig1e_r")
md("f0")
code('''
x = mean.f0.unstack()
r = stats.ttest_rel(x[1], x[0], alternative="greater")
print(x.round(1).rename(columns={0: "QUIET Hz", 1: "NOISE Hz"}).to_string())
print(f"F0 over voiced speech samples, NOISE above QUIET: t = {r.statistic:.2f}, one-sided p = {r.pvalue:.4f}, n = {len(x)} participants")
print("Share of speech samples with a pitch value:", mean.voiced.unstack().round(2).to_dict())
''',"claim:figs1-f0-increase")
md("f0_r")
md("dur")
code('''
w = W[W.kind == "LFP"].assign(prep=lambda d: d.sp_on - d.off, speech=lambda d: d.sp_off - d.sp_on)
run = w.groupby(["subject", "run"])[["off", "prep", "speech"]].mean()
print(run.round(3).to_string())
print("\\nMean over runs:        ", run.mean().round(3).to_dict(), " sd", run.std().round(3).to_dict())
print("Mean over participants:", run.groupby("subject").mean().mean().round(3).to_dict())
for q, v, tol in (("off", 1.97, 0.21), ("prep", 0.97, 0.26), ("speech", 2.3, 0.38)):
    print(f"  {q}: {run[q].mean():.3f} against {v} +/- {tol}: {abs(run[q].mean() - v) <= tol}")
''',"claim:epoch-durations")
md("dur_r")
md("warp")
code('''
def grand(kind, extend, c, h=0.02):
    """Grand average voice intensity (within participant, then over participants) in bins of h s. extend: samples before
    the gap and after the end of speech are kept, with the warp continued at its natural rate; if not, only the samples of
    the four epochs, as A04v5 plots them."""
    edges = np.arange(-1, 6.5 + h / 2, h)
    out = []
    for name, d in files.items():
        if "TFR" not in name:
            continue
        w = tables[name].dropna(subset=["sp_on", "sp_off"])
        w = w[w.noise == c]
        I = np.stack([d.acousticspectrum_intensity.to_numpy()[k:k + 882] for k in w.start])
        t = d.time_t0.to_numpy()[:882][None] - w.on.to_numpy()[:, None]
        if not extend:
            I = np.where((t >= -1) & (t < w.sp_off.to_numpy()[:, None]), I, np.nan)
        if kind == "warped":
            t = np.stack([np.interp(x, [-3, 0, a, b, e, e + 9], [-3, 0, 2, 3, 5.3, 14.3]) for x, a, b, e in zip(t, w.off, w.sp_on, w.sp_off)])
        out.append(np.nanmean(L.binned(t, I, edges), 0))
    return edges[:-1] + h / 2, np.nanmean(out, 0)

mw = W[W.kind == "LFP"]
at = {"stimulus-locked": (mw.sp_on.mean(), mw.sp_off.mean()), "warped": (3.0, 5.3)}
print("Speech onset and offset used as centres (s):", {k: np.round(v, 2).tolist() for k, v in at.items()}, "; slopes searched within 1 s of each")
for extend in (False, True):
    for smooth in (False, True):
        for c in (0, 1):
            res = {}
            for kind in at:
                x, y = grand(kind, extend, c, 0.02 if smooth else 0.05)
                ok = np.isfinite(y)
                x, y = x[ok], y[ok]
                if smooth:
                    y = signal.savgol_filter(y, 51, 3)
                g = np.gradient(y, x)
                on, off = at[kind]
                res[kind] = (g[np.abs(x - on) <= 1].max(), g[np.abs(x - off) <= 1].min())
            a, b = res["stimulus-locked"], res["warped"]
            print(f"samples {'all' if extend else 'epochs only':11s} {'51-point filter' if smooth else '50 ms bins     '} {'NOISE' if c else 'QUIET'}  "
                  f"rise {a[0]:.3f} -> {b[0]:.3f} /s, fall {a[1]:.3f} -> {b[1]:.3f} /s; steeper after warping: rise {b[0] > a[0]}, fall {b[1] < a[1]}")
fig, ax = plt.subplots(1, 2, figsize=(8, 2.6), sharey=True)
for a, kind in zip(ax, at):
    for c, col, lab in ((0, BLUE, "QUIET"), (1, ORANGE, "NOISE")):
        x, y = grand(kind, True, c)
        a.plot(x, y, color=col, lw=2, label=lab)
    for v in ((0, 2, 3, 5.3) if kind == "warped" else (0,)):
        a.axvline(v, color=INK, lw=0.8, ls="--")
    a.set(title=kind, xlabel="time from stimulus onset (s)", xlim=(-1, 6.5))
ax[0].set_ylabel("voice intensity (normalized)"); ax[0].legend(frameon=False)
plt.tight_layout(); plt.show()
''',"claim:fig1f-warping-aligns-intensity")
md("warp_r")
md("cm")
code('''
CM = {}                                            # offset -> channel models of the LFP sites (Methods' settings)
for off in OFFSETS:
    rng = L.rng_for("fig3e-lfp-proportions", off)
    CM[off] = pd.DataFrame([L.channel_model(s, rng) for s in lfp]).set_index("site")
cols = ["region", "n_quiet", "n_noise", "NOISE_coef", "NOISE_F", "NOISE_pF", "NOISE_a", "NOISE_b", "SPEECH_coef", "SPEECH_F", "SPEECH_pF", "SPEECH_a", "SPEECH_b"]
print(CM[0][cols].round(4).to_string())
print("\\nPercent of", len(lfp), "LFP sites (paper: SPEECH 44 +/- 4.4, NOISE 10 +/- 1; 5% expected by chance for each factor)")
for off in OFFSETS:
    print(f"seed +{off:<5d}", "; ".join(f"reading ({k}) SPEECH {100 * CM[off]['SPEECH_' + k].mean():.0f}, NOISE {100 * CM[off]['NOISE_' + k].mean():.0f}" for k in "ab"))
print("By participant, reading (b), seed +0:", CM[0].groupby("subject")[["SPEECH_b", "NOISE_b"]].sum().astype(int).to_dict("index"))
rng = L.rng_for("fig3e-lfp-proportions", 1)
V = pd.DataFrame([L.channel_model(s.code_selection(), rng, 500, True) for s in lfp])
print("Variant, A04v5's settings and trial exclusions:", "; ".join(f"({k}) SPEECH {100 * V['SPEECH_' + k].mean():.0f}, NOISE {100 * V['NOISE_' + k].mean():.0f}" for k in "ab"))
n = len(lfp)
print(f"\\nIf the paper's rates held at these {n} sites: P(no NOISE site) = {stats.binom.pmf(0, n, .1):.2f}, "
      f"P(at least {CM[0].SPEECH_b.sum()} SPEECH sites) = {stats.binom.sf(CM[0].SPEECH_b.sum() - 1, n, .444):.2f}, "
      f"P(both within tolerance) about {stats.binom.pmf(4, n, .444) * stats.binom.pmf(1, n, .1):.2f} (sites taken as independent)")
''',"claim:fig3e-lfp-proportions")
md("cm_r")
md("slide")
code('''
R = {(s.id, h): s.drift_free(h) for s in usable for h in ("methods", "code")}
SL = {(s.id, h, q): L.sliding(s, R[s.id, h], q) for s in usable for h in ("methods", "code") for q in ("s1", "s2")}
def cell(s, h, q):
    x = SL[s.id, h, q]
    return x["type"] if x["type"] == "ns" else f"{x['type']} {x['amp']:+.3f} at {x['peak']:+.1f} s"
print("Type, largest significant coefficient and its time from speech onset:")
print(pd.DataFrame([{"site": s.id, "region": s.region, **{f"{q} {h}": cell(s, h, q) for h in ("methods", "code") for q in ("s1", "s2")}} for s in usable]).to_string(index=False))

def active(k, off=0):
    m = CM[off]
    return [s for s in lfp if m.loc[s.id, "SPEECH_" + k] or m.loc[s.id, "NOISE_" + k]]

def inc(q, k, off=0, h="methods"):
    """INC task-active LFP sites, by region."""
    a = [s for s in active(k, off) if SL[s.id, h, q]["type"] == "INC"]
    return {r: [s for s in a if s.region == r] for r in ("GP", "STN")}

print("\\nTask-active LFP sites that are DEC:")
for off in OFFSETS:
    print(f"seed +{off:<5d}", "; ".join(f"model ({k}), {q}: {sum(SL[s.id, 'methods', q]['type'] == 'DEC' for s in active(k, off))} DEC, "
          f"{sum(SL[s.id, 'methods', q]['type'] == 'INC' for s in active(k, off))} INC of {len(active(k, off))}" for k in "ab" for q in ("s1", "s2")))
print("Most negative coefficient of any task-active site, significant or not:",
      round(min(np.nanmin(SL[s.id, "methods", "s2"]["beta"]) for s in active("b")), 4), "log10 units")
''',"claim:fig2b-lfp-positive-only")
md("slide_r")
md("act")
code('''
def epochs(s, h="methods"):
    r, f = R[s.id, h], (s.warp - 3) / 2.3
    m = (s.epoch == 0, s.epoch == 2, (s.epoch == 3) & (f <= 1 / 3), (s.epoch == 3) & (f > 1 / 3) & (f <= 2 / 3), (s.epoch == 3) & (f > 2 / 3))
    return [np.nanmean(r[k]) for k in m]

def epoch_test(ss, label, h="methods"):
    if len(ss) < 2:
        print(f"{label:52s} n = {len(ss)}, no test"); return
    E = np.array([epochs(s, h) for s in ss])
    print(f"{label:52s} n = {len(ss):2d} " + "  ".join(f"{n} {(E[:, i] - E[:, 0]).mean():+.4f} (p = {stats.ttest_rel(E[:, i], E[:, 0]).pvalue:.4f})"
          for i, n in enumerate(("PREP", "first", "middle", "last"), 1)))

print("Mean minus BSLN, log10 units, paired two-sided t-test over sites")
for h in ("methods", "code"):
    for k in "ab":
        for q in ("s1", "s2"):
            g = inc(q, k, 0, h)
            epoch_test(g["GP"] + g["STN"], f"(a) INC active, model ({k}), {q}, drift {h}", h)
    epoch_test(lfp, f"(b) all fitted sites, drift {h}", h)
for r in ("GP", "STN"):
    epoch_test([s for s in lfp if s.region == r], f"(b) {r} only")
for p in ("DM1015", "DM1033", "DM1037"):
    epoch_test([s for s in lfp if s.subject == p], f"(b) {p} only")
''',"claim:fig2d-lfp-speech-activation")
md("act_r")
md("stim")
code('''
EDGES = np.round(np.arange(0, 2.001, 0.05), 3)
def course(s, x, edges, h="methods"):
    r = R[s.id, h]
    return np.nanmean(L.binned(x, r, edges), 0) - np.nanmean(r[s.epoch == 0])

def above(M, rng, n=500):
    m = np.nanmean(M[rng.integers(0, len(M), (n, len(M)))], 1)
    lo = np.nanquantile(m, 0.025, 0)
    return lo > 0, max([j - i for i, j in L.runs_of(lo > 0)], default=0)

for k in "ab":
    for q in ("s1", "s2"):
        for r in ("GP", "STN"):
            line = []
            for off in OFFSETS:
                ss = inc(q, k, off)[r]
                if len(ss) < 2:
                    line.append(f"n={len(ss)}, no bootstrap"); continue
                up, longest = above(np.array([course(s, s.warp, EDGES) for s in ss]), L.rng_for("fig2d-stimulus-no-lfp-response", off))
                line.append(f"n={len(ss)}: {up.sum()} bins, longest run {longest}" + (f" from {EDGES[max(L.runs_of(up), key=lambda z: z[1] - z[0])[0]]:.2f} s" if up.any() else ""))
            print(f"model ({k}), {q}, {r}: " + " | ".join(line))
print("\\nMean over the STIMULUS epoch minus baseline, log10 units, by site (model (b), s2):")
for r, ss in inc("s2", "b").items():
    for s in ss:
        print(f"  {r} {s.id}: {np.nanmean(course(s, s.warp, EDGES)):+.4f}")
fig, ax = plt.subplots(figsize=(6.5, 2.8))
e = np.round(np.arange(-1, 5.301, 0.05), 3)
lo_y, hi_y = 0, 0
for r, col in (("STN", ORANGE), ("GP", BLUE)):
    M = np.array([course(s, s.warp, e) for s in inc("s2", "b")[r]])
    if len(M):
        ax.plot(e[:-1] + 0.025, M.mean(0), color=col, lw=2, label=f"{r} ({len(M)} sites)")
        lo_y, hi_y = min(lo_y, M.mean(0).min()), max(hi_y, M.mean(0).max())
for v in (0, 2, 3):
    ax.axvline(v, color=INK, lw=0.8, ls="--")
ax.axhline(0, color=INK, lw=0.8)
ax.set(xlabel="warped time (s): stimulus on 0, off 2, speech on 3, off 5.3", ylabel="BGA minus baseline\\n(log10 power)", title="INC task-active LFP sites, model (b), s2")
ax.legend(frameon=False); plt.tight_layout(); plt.show()
print(f"plotted range {lo_y:.3f} to {hi_y:.3f}")
''',"claim:fig2d-stimulus-no-lfp-response")
md("stim_r")
md("div")
code('''
E2 = np.round(np.arange(-0.5, 1.501, 0.05), 3)
first = (E2[:-1] >= -1e-9) & (E2[:-1] < 1 - 1e-9)
def diverge(g, n, x, off, reading):
    rng = L.rng_for("fig2d-stn-gp-divergence", off)
    G, N = (np.array([course(s, x(s), E2) for s in ss]) for ss in (g, n))
    if reading == "a":
        d = G[rng.integers(0, len(G), 500)] - N[rng.integers(0, len(N), 500)]
    else:
        d = G[rng.integers(0, len(G), (500, len(G)))].mean(1) - N[rng.integers(0, len(N), (500, len(N)))].mean(1)
    return np.quantile(d, 0.975, 0) < 0, np.quantile(d, 0.025, 0) > 0

locks = {"stimulus offset": lambda s: s.t - s.w.off.to_numpy()[:, None], "speech onset (variant)": lambda s: s.ts}
for lock, x in locks.items():
    for k in "ab":
        for q in ("s1", "s2"):
            for reading in "ab":
                out = []
                for off in OFFSETS:
                    g = inc(q, k, off)
                    if min(map(len, g.values())) < 2:
                        out.append(f"GP {len(g['GP'])}, STN {len(g['STN'])}: no bootstrap"); continue
                    stn, gp = diverge(g["GP"], g["STN"], x, off, reading)
                    w = np.flatnonzero(stn & first)
                    out.append(f"GP {len(g['GP'])}, STN {len(g['STN'])}: STN above in {len(w)}/20" + (f", first {E2[w[0]]:.2f} s" if len(w) else "") +
                               f", GP above {int((gp & first).sum())}, STN above before 0 {int((stn & (E2[:-1] < -1e-9)).sum())}/10")
                print(f"{lock}, model ({k}), {q}, sample ({reading}):", " | ".join(dict.fromkeys(out)))
''',"claim:fig2d-stn-gp-divergence")
md("div_r")
md("peak")
code('''
def peaks(q, k, off, h="methods"):
    return {r: np.array([SL[s.id, h, q]["peak"] for s in ss]) for r, ss in inc(q, k, off, h).items()}

def boot_peaks(p, off, reading):
    """(a) one site per sample (Methods). (b) the mean of as many sites as the region has, with replacement: A04v5 draws 20
    and notes that the size "should be set according number of channels in each group". (b20) A04v5's 20 as written."""
    rng = L.rng_for("fig2d-lfp-peak-times", off)
    size = {"a": lambda n: 1, "b": lambda n: n, "b20": lambda n: 20}[reading]
    return {r: v[rng.integers(0, len(v), (500, size(len(v))))].mean(1) for r, v in p.items()}

def ci(v):
    return f"{v.mean():.2f} [{np.quantile(v, .025):.2f}, {np.quantile(v, .975):.2f}]"

print("Paper: STN 0.85 [0.58, 1.13], GP 1.3 [1.18, 1.54] s")
PK = {}
for k in "ab":
    for q in ("s1", "s2"):
        p = peaks(q, k, 0)
        print(f"model ({k}), {q}: peak times STN {p['STN'].tolist()}, GP {p['GP'].tolist()}")
        for reading in ("a", "b", "b20"):
            for off in OFFSETS:
                p = peaks(q, k, off)
                if min(map(len, p.values())) >= 2:
                    PK[k, q, reading, off] = boot_peaks(p, off, reading)
            have = [PK.get((k, q, reading, off)) for off in OFFSETS]
            print(f"   sample ({reading}): " + " | ".join("fewer than 2 GP sites" if b is None else f"STN {ci(b['STN'])}, GP {ci(b['GP'])}" for b in have))
''',"claim:fig2d-lfp-peak-times")
md("peak_r")
md("later")
code('''
print("GP minus STN time of peak, s. Paper: 0.52 [0.13, 0.82]; tolerance on the mean 0.35")
for (k, q, reading), g in pd.Series({key: key[3] for key in PK}).groupby(level=[0, 1, 2]):
    print(f"model ({k}), {q}, sample ({reading}): " + " | ".join(f"+{off} {ci(PK[k, q, reading, off]['GP'] - PK[k, q, reading, off]['STN'])}" for off in g))
''',"claim:fig2d-gp-lfp-peaks-later")
md("later_r")
md("sustim")
code('''
ends = np.round(np.arange(0.3, 2.01, 0.1), 2)       # windows of 250 ms lying within 0 to 2 s
for h in ("methods", "code"):
    for q in ("s1", "s2"):
        f = {}
        for name, ss in (("units", units), ("LFP", lfp)):
            t = [L.sliding(s, R[s.id, h], q, "stimulus", ends)["type"] for s in ss]
            f[name] = f"{t.count('INC')} INC, {t.count('DEC')} DEC of {len(t)} ({100 * np.mean([x != 'ns' for x in t]):.0f}%)"
            if name == "units":
                per = dict(zip([s.id for s in ss], t))
        print(f"drift {h}, {q}: units {f['units']}; LFP {f['LFP']}\\n     {per}")
''',"claim:fig2c-su-stimulus-modulation")
md("sustim_r")
md("dpca")
code('''
LAMBDAS = np.logspace(-7, 2, 28)                   # Methods: 1e-7 to 1e2; the number of values is a standard choice
TIME = np.linspace(-1, 5.3, 100)
D = {}
for kind, ss in (("LFP", lfp), ("units", units)):
    for how in ("methods", "code"):
        X, K, ids = L.tensor(ss, how)
        for off in OFFSETS:
            lam, err = L.optimize_lambda(X, K, L.rng_for("fig4-first-component-condition-independent", off), LAMBDAS)
            W_, V_, which, ev = L.dpca(np.nanmean(X, 3), 10, lam, np.zeros((len(X), len(X))))   # A06 passes no noise covariance here
            D[kind, how, off] = dict(X=X, K=K, lam=lam, W=W_, V=V_, which=which, ev=ev, err=err)
        fixed = 6.95e-5 if kind == "units" else 0.0483
        W_, V_, which, ev = L.dpca(np.nanmean(X, 3), 10, fixed, np.zeros((len(X), len(X))))
        D[kind, how, "paper"] = dict(X=X, K=K, lam=fixed, W=W_, V=V_, which=which, ev=ev)
    print(f"{kind}: {len(X)} sites, trials per condition (QUIET, NOISE) {K.tolist()}")
CI, NO = 1, 0                                      # marginalizations: condition-independent, NOISE
print("\\nVariance explained (%), components in order; T condition-independent, N NOISE. Paper: first component T, 26.3 (LFP) and 35.6 (units)")
for (kind, how, off), d in D.items():
    print(f"{kind:5s} drift {how:7s} {'paper lambda' if off == 'paper' else f'seed +{off}':12s} lambda {d['lam']:.3g}: " + " ".join(f"{'TN'[1 - m]}{v:.1f}" for m, v in zip(d["which"], d["ev"])))
e = D["LFP", "methods", 0]["err"]
print("\\nLFP cross-validation error over lambda, seed +0: min", e.min().round(4), "; at 1e-7", e[0].round(4), "; at 1e2", e[-1].round(4))
''',"claim:fig4-first-component-condition-independent")
md("dpca1_r")
md("dpca2")
code('''
def comp(d, m, i=0):
    return d["ev"][d["which"] == m][i]
print("Second and third condition-independent components (%). Paper: LFP 3.0 and 2.1, units 10.4 and 4.6")
for how in ("methods", "code"):
    for off in OFFSETS + ("paper",):
        a, b = D["LFP", how, off], D["units", how, off]
        print(f"drift {how:7s} {off!s:6s} LFP {comp(a, CI, 1):.1f}, {comp(a, CI, 2):.1f}; units {comp(b, CI, 1):.1f}, {comp(b, CI, 2):.1f}; units higher in both: "
              f"{comp(b, CI, 1) > comp(a, CI, 1) and comp(b, CI, 2) > comp(a, CI, 2)}")
''',"claim:fig4-secondary-components")
md("dpca2_r")
md("tc")
code('''
def project(d, m):
    return np.tensordot(d["W"][:, d["which"] == m][:, 0], np.nanmean(d["X"], 3), (0, 0))      # condition by time
for how in ("methods", "code"):
    for off in OFFSETS + ("paper",):
        z = project(D["LFP", how, off], CI).mean(0)
        z = z - z[TIME < 0].mean()
        z = z * np.sign(z[TIME >= 3].mean())
        up = [TIME[i + 1] for i in range(99) if z[i] < 0 <= z[i + 1] and TIME[i + 1] < 3]
        thirds = [z[(TIME >= a) & (TIME <= b)].mean() for a, b in ((3 + 2.3 / 3, 3 + 4.6 / 3), (3 + 4.6 / 3, 5.3))]
        peak = TIME[np.argmax(z)]
        parts = [z[(TIME >= 0) & (TIME < 2)].mean() < 0, bool(up) and 2.25 <= up[-1] <= 2.75, 3 + 2.3 / 3 <= peak <= 3 + 4.6 / 3, thirds[1] < thirds[0]]
        print(f"drift {how:7s} {off!s:6s} (1) stimulus mean {z[(TIME >= 0) & (TIME < 2)].mean() / z.max():+.3f} of peak; (2) last upward crossing "
              f"{f'{up[-1]:.2f} s' if up else 'none'}; (3) peak {peak:.2f} s; (4) middle {thirds[0] / z.max():.2f}, last {thirds[1] / z.max():.2f} of peak; parts met {parts}")
        if how == "methods" and off == 0:
            keep = z
fig, ax = plt.subplots(figsize=(6.5, 2.6))
ax.plot(TIME, keep, color=BLUE, lw=2)
for v in (0, 2, 3):
    ax.axvline(v, color=INK, lw=0.8, ls="--")
ax.axhline(0, color=INK, lw=0.8)
ax.set(xlabel="warped time (s)", ylabel="projection minus\\nits mean before 0", title="First condition-independent LFP component")
plt.tight_layout(); plt.show()
print(f"plotted range {keep.min():.3f} to {keep.max():.3f}")
''',"claim:fig4a-lfp-component-time-course")
md("tc_r")
md("nv")
code('''
print("First NOISE component, % of variance. Paper: LFP 9.8, units 20.4")
for how in ("methods", "code"):
    for off in OFFSETS + ("paper",):
        a, b = comp(D["LFP", how, off], NO), comp(D["units", how, off], NO)
        print(f"drift {how:7s} {off!s:6s} LFP {a:.1f}, units {b:.1f}; units higher: {b > a}")
''',"claim:fig4-noise-component-variance")
md("nv_r")
md("st")
code('''
print("NOISE minus QUIET of the first NOISE component's projection: time bins (of 100) with the majority sign, and sd over time / |mean|")
for how in ("methods", "code"):
    for off in OFFSETS + ("paper",):
        o = []
        for kind in ("LFP", "units"):
            z = project(D[kind, how, off], NO)
            d = z[1] - z[0]
            o.append(f"{kind} {max((d > 0).sum(), (d < 0).sum())}, {d.std() / abs(d.mean()):.2f}")
        print(f"drift {how:7s} {off!s:6s}", "; ".join(o))
''',"claim:fig4-noise-component-stable")
md("st_r")
md("dec")
code('''
def shuffled(job):
    kind, how, off, k = job
    d = D[kind, how, off]
    claim = {"units": "fig4-su-noise-decoding", "LFP": "fig4c-lfp-noise-decoding-weak"}[kind]
    rng = np.random.default_rng([k, int(L.rng_for(claim, off).integers(2 ** 31))])        # one stream per shuffle, from the claim's seed
    return L.decode(L.shuffle_trials(d["X"], d["K"], rng), d["K"], d["lam"], rng)

DEC, t0 = {}, time.time()
jobs = [(kind, how, off, k) for kind in ("units", "LFP") for how in ("methods", "code") for off in OFFSETS for k in range(123)]
import multiprocessing as mp
with ProcessPoolExecutor(4, mp_context=mp.get_context("fork")) as pool:
    null = list(pool.map(shuffled, jobs, chunksize=41))
null = np.array(null).reshape(2, 2, len(OFFSETS), 123, 100)
for i, (kind, claim) in enumerate((("units", "fig4-su-noise-decoding"), ("LFP", "fig4c-lfp-noise-decoding-weak"))):
    for j, how in enumerate(("methods", "code")):
        for m, off in enumerate(OFFSETS):
            d = D[kind, how, off]
            DEC[kind, how, off] = L.decode(d["X"], d["K"], d["lam"], L.rng_for(claim, off)), null[i, j, m]
print(f"{len(jobs)} shuffles of 101 repetitions in {time.time() - t0:.0f} s")

def decoding(kind):
    for (k, how, off), (acc, nul) in DEC.items():
        if k == kind:
            hi, hi95 = np.quantile(nul, 0.975, 0), np.quantile(nul, 0.95, 0)
            print(f"drift {how:7s} seed +{off:<5d} mean accuracy {100 * acc.mean():.1f}% (range {100 * acc.min():.0f} to {100 * acc.max():.0f}); bins above 50%: "
                  f"{(acc > 0.5).sum()}; above the shuffles' 97.5th percentile: {(acc > hi).sum()}, 95th: {(acc > hi95).sum()}; mean of shuffles {100 * nul.mean():.1f}%")
decoding("units")
''',"claim:fig4-su-noise-decoding")
md("dec_r")
md("ldec")
code('decoding("LFP")',"claim:fig4c-lfp-noise-decoding-weak")
md("ldec_r")
md("enc")
code('''
def encoding(kind):
    for how in ("methods", "code"):
        for off in OFFSETS + ("paper",):
            d = D[kind, how, off]
            a, b = d["V"][:, d["which"] == CI][:, 0], d["V"][:, d["which"] == NO][:, 0]
            tau = stats.kendalltau(a, b)
            print(f"drift {how:7s} {off!s:6s} Kendall tau {tau.statistic:+.2f}, p = {tau.pvalue:.4f}; angle {np.degrees(np.arccos(np.clip(a @ b, -1, 1))):.0f} degrees")
encoding("LFP")
''',"claim:fig4e-lfp-encoding-independent")
md("enc_r")
md("blocked")
code('''
print("Smallest two-sided p a paired Wilcoxon test can give, by number of pairs:", {n: 2 / 2 ** n for n in (2, 3, 4, 5, 6)})
print("Smallest two-sided p of a Kendall correlation over 4 units:", round(stats.kendalltau([1, 2, 3, 4], [1, 2, 3, 4]).pvalue, 3))
print("Smallest exact two-sided p of a Spearman correlation over 3 participants:", round(2 / 6, 3))
print("Smallest two-sided p of a rank-sum test of 1 against 2 participants:", stats.mannwhitneyu([1], [2, 3], method="exact").pvalue.round(3))
print("Percentages possible with 4 units:", [25 * i for i in range(5)], "; the paper's ranges: 40.3-49.3, 18.6-22.8, 31.1-37.9 (types); 36.9-45.1 (SPEECH), 27.9-34.1 (NOISE)")
print("NOISE-modulated LFP sites under readings (a), (b):", int(CM[0].NOISE_a.sum()), int(CM[0].NOISE_b.sum()), "; a 2 by 2 table with an empty row has no test:", L.barnard(0, 0, 3, 7))
''',"blocked-power")
code('''
# What the deposit gives for blocked claims. None of this decides an outcome.
rng = L.rng_for("fig3f-su-proportions")
U = pd.DataFrame([L.channel_model(s, rng) for s in units])
print("Units, channel model:"); print(U[["site", "NOISE_coef", "NOISE_pF", "NOISE_a", "NOISE_b", "SPEECH_coef", "SPEECH_pF", "SPEECH_a", "SPEECH_b"]].round(3).to_string(index=False))
print("Unit types around speech:", {q: [SL[s.id, "methods", q]["type"] for s in units] for q in ("s1", "s2")})
rows = []
for s in usable:
    r = R[s.id, "methods"]
    win = {"BSLN": (s.epoch == 0) & (s.t >= -0.5), "3-3.5": (s.warp >= 3) & (s.warp < 3.5), "3.5-4": (s.warp >= 3.5) & (s.warp < 4)}
    v = {n: L.window_mean(r, m) for n, m in win.items()}
    d = files[next(n for n in files if s.subject in n and ("TFR" in n) == (s.kind == "LFP"))]
    I = np.stack([d.acousticspectrum_intensity.to_numpy()[a:a + s.w.n.iloc[0]] for a in s.w.start])
    loud = pd.Series(L.window_mean(I, (s.epoch == 3) & (s.ts < 1)))
    third = np.ceil(3 * loud.rank(pct=True)).to_numpy()
    q = s.w.noise.to_numpy()
    rows.append({"site": s.id, "region": s.region, **{f"NOISE-QUIET {n}": np.nanmean(v[n][q == 1]) - np.nanmean(v[n][q == 0]) for n in ("BSLN", "3-3.5")},
                 **{f"loudness {i} 3-3.5": np.nanmean(v["3-3.5"][third == i]) for i in (1, 2, 3)}, "loud-soft 3.5-4": np.nanmean(v["3.5-4"][third == 3]) - np.nanmean(v["3.5-4"][third == 1])})
print("\\nPer site and run (LFP in log10 units, units in spikes/s; loudness thirds 1 soft to 3 loud):")
print(pd.DataFrame(rows).round(4).to_string(index=False))
print("\\nDuration of the notebook so far:", round(time.time() - started), "s")
''',"blocked-descriptive")
md("blocked_r")
md("summary")
nbf.write(nb,"entries/bullock-2026/reproduce_bullock_2026.ipynb")
E
cat > $TMPDIR/w/texts.py <<'E'
class D(dict):
    def __missing__(s,k): return k
MD=D()
E
cat > entries/bullock-2026/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
pandas
pyarrow
requests
scipy
E
sed -i 's/^requests$//;/^$/d' entries/bullock-2026/requirements.in
python $TMPDIR/w/nb.py && cd $TMPDIR/w && uv pip install -q --python v/bin/python nbconvert ipykernel && (cd entries/bullock-2026 && time $TMPDIR/w/v/bin/python -m nbconvert --to notebook --execute --output-dir $TMPDIR/w --output ex.ipynb reproduce_bullock_2026.ipynb 2>&1 | tail -30)
```

```
claims/bullock-2026.yaml | 64 ++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 64 insertions(+)
--- a/claims/bullock-2026.yaml
    tolerance: 6.7
    unit: degrees
  criterion: A claim of absence. As fig4-su-encoding-independent, on LFP sites. Reproduced when p >= 0.001,
    the paper's threshold. A p between 0.001 and 0.05, as the paper found, is reported as such. The
    angle (67 or, with one axis flipped, 113 degrees) is compared and does not decide.
- id: participant-target-link
  kind: link
  data: with_labels
  statement: The DBS target of each deposited participant, which the files do not give, can be taken from the
    subject table in the paper's code repository, whose participants and recording counts are those of the deposit.
  source: Registry check, written by the author of attempt 01; A01_00_subject-metadata.tsv in
    20230524-subctx-lfp-group-PLB of the paper's code repository at the commit named in the opening comment
  criterion: Participants are matched by identifier (DM1015, DM1033, DM1037). For each, the deposit's number of
    monopolar LFP channels by run, of runs, of units and of trials, for LFP and units apart, is compared with the
    table (nc, nr and nt). Trials are counted after A04v5's exclusions (the first trial of a run, trials outside
    1.5 IQR), the table's own basis. Reproduced when every participant is in the table with a target, and all the
    LFP counts agree; the unit counts are reported and any that disagree are named. Partially reproduced
[... 12 more lines not kept]
```

**Agent**

The whole notebook runs in 54 s, using 4 processes for the shuffles. Reading its outputs.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/show.py <<'E'
import json,sys
n=json.load(open(sys.argv[1]))
for c in n["cells"]:
    if c["cell_type"]!="code": continue
    print("\n#####",c["metadata"].get("tags"))
    for o in c["outputs"]:
        if o["output_type"]=="stream": print("".join(o["text"]) if o["name"]=="stdout" else "ERR "+"".join(o["text"])[:600])
        elif o["output_type"]=="error": print(o["evalue"])
E
cd $TMPDIR/w; python show.py ex.ipynb > out.txt; wc out.txt; head -c 27000 out.txt | cut -c1-900
```

```
543  6622 44985 out.txt

##### None
figshare:32209947/1, read in 4 s
                                                               file       id    bytes                              md5  md5_ok   rows
     sub-DM1015_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet 64358970 26057745 eafed8a38e1fe0f9c932c3b80308eb45    True 141120
     sub-DM1033_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet 64358973 17249057 31a3c26a8c13cb229917bfe98c0b663f    True  70560
     sub-DM1037_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet 64358976 17734014 93db8e521aeea7e74b05efd9281d96a7    True  70560
sub-DM1033_ses-intraop_task-lombard_run-3_tlock-stimulus_FR.parquet 64358997  1849981 09bbeb832d2970494cdfe563a30db419    True  72000
sub-DM1015_ses-intraop_task-lombard_run-2_tlock-stimulus_FR.parquet 64359000  1402204 73c72157105d9775f87ff258c988f396    True  72000
sub-DM1037_ses-intraop_task-lombard_run-1_tlock-stimulus_FR.parquet 64359003  1700776 f59467a8bae5307a399c99a501494655    True  72000


##### ['sanity']
Trial windows by participant, run and condition (0 QUIET, 1 NOISE):
noise              0   1
kind subject run        
LFP  DM1015  2    40  40
             3    40  40
     DM1033  3    40  40
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +27001 out.txt | cut -c1-700
```

```
0] | STN 0.38 [0.30, 0.50], GP 0.81 [0.30, 1.30] | fewer than 2 GP sites | STN 0.38 [0.30, 0.50], GP 0.63 [0.30, 1.30] | STN 0.38 [0.30, 0.50], GP 0.66 [0.30, 1.30]
   sample (b): STN 0.38 [0.30, 0.46], GP 0.77 [0.30, 1.30] | STN 0.38 [0.30, 0.46], GP 0.79 [0.30, 1.30] | fewer than 2 GP sites | STN 0.38 [0.30, 0.46], GP 0.63 [0.30, 1.30] | STN 0.38 [0.30, 0.46], GP 0.63 [0.30, 1.30]
   sample (b20): STN 0.38 [0.34, 0.42], GP 0.80 [0.60, 1.05] | STN 0.38 [0.34, 0.42], GP 0.80 [0.60, 1.00] | fewer than 2 GP sites | STN 0.38 [0.34, 0.42], GP 0.63 [0.45, 0.85] | STN 0.38 [0.34, 0.42], GP 0.62 [0.45, 0.85]


##### ['claim:fig2d-gp-lfp-peaks-later']
GP minus STN time of peak, s. Paper: 0.52 [0.13, 0.82]; tolerance on the mean 0.35
model (b), s2, sample (a): +0 0.38 [-0.20, 1.00] | +1000 0.42 [-0.20, 1.00] | +3000 0.25 [-0.20, 1.00] | +4000 0.28 [-0.20, 1.00]
model (b), s2, sample (b): +0 0.39 [-0.12, 0.98] | +1000 0.41 [-0.16, 0.96] | +3000 0.25 [-0.16, 0.92] | +4000 0.26 [-0.16, 0.92]
model (b), s2, sample (b20): +0 0.42 [0.20, 0.66] | +1000 0.42 [0.21, 0.65] | +3000 0.25 [0.06, 0.47] | +4000 0.24 [0.04, 0.47]


##### ['claim:fig2c-su-stimulus-modulation']
drift methods, s1: units 0 INC, 0 DEC of 4 (0%); LFP 0 INC, 0 DEC of 10 (0%)
     {'DM1033_3_micro_l_run03_unit3251': 'ns', 'DM1033_3_micro_l_run03_unit3217': 'ns', 'DM1037_1_micro_c_run01_unit982': 'ns', 'DM1037_1_micro_m_run01_unit907': 'ns'}

drift methods, s2: units 1 INC, 1 DEC of 4 (50%); LFP 1 INC, 1 DEC of 10 (20%)
     {'DM1033_3_micro_l_run03_unit3251': 'ns', 'DM1033_3_micro_l_run03_unit3217': 'INC', 'DM1037_1_micro_c_run01_unit982': 'ns', 'DM1037_1_micro_m_run01_unit907': 'DEC'}

drift code, s1: units 0 INC, 0 DEC of 4 (0%); LFP 0 INC, 0 DEC of 10 (0%)
[... 184 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

User (automated workflow prompt) asked me to be the **author of a reproduction attempt** in the reproduction registry (repo checked out at ` branch `attempt/bullock-2026`). Follow `docs/protocol.md` exactly (version `pilot-20`; already read in full, plus README/design/figshare doc and the fouke-2025 example). Verbatim key constraints:

- "do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."
- Target: paper doi:10.1038/s41467-026-77937-8 on FIGSHARE:32209947 (version 1, DOI 10.6084/m9.figshare.32209947.v1). "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Read the files of the pinned version anonymously ... stream each from https://ndownloader.figshare.com/files/<file id> ... with fsspec, reading it into memory ... Do not download files to disk. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version stated in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/51921637219". Date 2026-12-26.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Ambiguities: make a reasonable choice and record it; never choose a method silently; where the paper leaves it open run every reading, adopt best-supported as stated assumption or block, and record the question for the paper's authors. "Ask a reader only when you believe the claims file misreads the paper."
- Final message is a concise report with: "(1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
- "Run every command in the foreground and wait for it to finish"; time long commands on a subset first.
- "Time: this run started at 08:35 UTC and is stopped at 13:35 UTC ... Check the clock with `date -u` between steps. At 12:50 UTC stop analysing and finish" (record untested claims as blocked `too_large`, write record, run checks). Last clock reading 08:56:59 UTC (well inside time).

System-role instructions that remain in force: mid-run system message: make slow commands finish sooner, still run every check, split slow commands into independent parts run at the same time in one tool call, measuring scripts about a minute, do not overload the machine or reduce reliability; ask before deleting things I didn't create; keep the user updated when there is something to tell. Security: stay within the sandbox (use `$TMPDIR` = /tmp/claude-1001 for temp files; no `dangerouslyDisableSandbox` unless a sandbox failure is evident); don't use credentials not supplied; don't stage/commit/delete sandbox placeholder files (.bashrc, .mcp.json etc.); never include user's name/project/email in requests to outside services; run Python reading downloaded data with `-I`; use they/them for people whose pronouns are unstated. Attribution lines for commits exist but I must not commit.

## 2. Key Technical Concepts
- Registry entry = `entries/bullock-2026/` (entry.yaml, requirements.in, lock, notebook, helper, README.md) + `attempts/bullock-2026-01.yaml` (schema_version 3) + claims file edits (link claim, depends_on) + optional `questions/<paper>.yaml` (none needed so far).
- Notebook requirements: header; `sanity`-tagged cell; one section per tested claim with cell tag `claim:<id>`; `finding-<name>` cells; a markdown "**Result: ...**" conclusion per tested claim backed by printed numbers; "## Summary" with outcomes table, differences, dataset findings and the sentence: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." (also in README.md). Notebook must be committed without outputs; seeds crc32("bullock-2026/<claim>") plus 1000..4000 (five seeds; `seed_sensitive`).
- Findings about data need `severity` (critical/major/minor), and critical/major need `notebook`+`output` tag; `selection_undocumented`/`other` need `about`. With `with_labels` claims, the attempt must list `inputs` and have a `metadata_insufficient` or `identifier_missing` finding.
- Schema: `assumed: true` needs deviations and not blocked; blocked needs `blocked_by` and `notes`; `measured` for claims with expected values.

## 3. Files and Code Sections

- **`claims/bullock-2026.yaml`** (NOT created by me; I modified it, additions only, 64 lines, `git diff` shows no removed lines): via `$TMPDIR/w/claims_edit.py` added `data: with_labels` and `depends_on: participant-target-link` to 21 region-based claims (figs5-targets-similar-behavior, fig2d ×5 incl. speech-activation, fig2e ×2, fig2f, fig2g ×3, fig3a ×2, fig3b, figs10, fig3c ×3, figs11, fig3d), and appended the new `kind: link` claim `participant-target-link` before `checks:`. Don't run the edit script again. It must be Read before editing with the Edit tool.
- **`entries/bullock-2026/lombard.py`** (created): helper with load_files (MD5 check), load_targets (repo subject table at commit 5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320), windows, Site (set_time, subset, code_selection, drift_free "methods"/"code"), load_sites, trial_means, channel_model (readings a coef / b F, blockwise residual permutation; code variant), sliding (s1 per-trial mean, s2 every sample; lock "speech" or other = stimulus; boot), binned, window_mean, tensor, noise_cov, dpca, optimize_lambda, decode, shuffle_trials, barnard, rng_for, runs_of. dPCA follows machenslab/dPCA commit 1def5b1; main decomposition uses zero noise covariance because A06 passes none. Note `MIN_TRIALS`, `WARP` constants cited in the docstring/comments.
- **`entries/bullock-2026/requirements.in`** (created): aiohttp, fsspec, matplotlib, numpy, pandas, pyarrow, scipy.
- **`entries/bullock-2026/reproduce_bullock_2026.ipynb`** (generated by `$TMPDIR/w/nb.py`, run from repo root with `python $TMPDIR/w/nb.py`): markdown cells currently hold only placeholder keys from `$TMPDIR/w/texts.py` (`MD` dict whose `__missing__` returns the key). Keys to be written in texts.py: header, check, check2, link, link_r, beh, fig1d_r, fig1e, fig1e_r, f0, f0_r, dur, dur_r, warp, warp_r, cm, cm_r, slide, slide_r, act, act_r, stim, stim_r, div, div_r, peak, peak_r, later, later_r, sustim, sustim_r, dpca, dpca1_r, dpca2, dpca2_r, tc, tc_r, nv, nv_r, st, st_r, dec, dec_r, ldec, ldec_r, enc, enc_r, blocked, blocked_r, summary. Cell tags: `sanity`, `finding-three-participants`, `finding-empty-units`, `finding-time-zero`, `finding-overlapping-windows`, `claim:<id>` for each tested claim, `blocked-power`, `blocked-descriptive`.
- **`$TMPDIR/w/ex.ipynb`**: executed dev copy (outputs NOT yet read). `$TMPDIR/w/v/bin/python` is the dev venv; `hdr.py`, `a1..a6.py` prototypes; `$TMPDIR/code/` holds A04v5 R script, A06_dpca.m, A01 table; `$TMPDIR/dpca/` toolbox m-files.
- Not yet created: `entries/bullock-2026/entry.yaml`, `README.md`, `requirements.lock.txt`, `attempts/bullock-2026-01.yaml`. Format examples: entries/fouke-2025/entry.yaml (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks [path,title,runtime_minutes], helpers, related [`figshare:32209947/1` relation uses_data; `doi:10.1038/s41467-026-77937-8` relation reproduces]) and attempts/fouke-2025-01.yaml (schema_version 3, id, datasets, paper, date, entry, provenance, inputs, outcomes, findings).

## 4. Errors and fixes
- First data survey command flagged as slow by a system message; since then commands parallel/short.
- `ls` of papers/author-notes: doesn't exist (no author notes; nothing to list).
- dPCA first used the noise covariance in the main decomposition (variances about 20%); fixed to zero covariance as A06 does.
- Read of `/tmp/claude/code/...` failed (TMPDIR is /tmp/claude-1001); used Bash instead.
- No user corrections.

## 5. Problem Solving / checks run and what they showed

**Dataset facts:** 6 parquet files, all MD5 match (pass). LFP (TFR) tables for DM1015 (runs 2,3), DM1033 (run 3), DM1037 (run 1); FR tables DM1033 run 3, DM1015 run 2, DM1037 run 1. File ids/MD5: 64358970 eafed8a38e1fe0f9c932c3b80308eb45 (DM1015 TFR); 64358973 31a3c26a8c13cb229917bfe98c0b663f (DM1033 TFR); 64358976 93db8e521aeea7e74b05efd9281d96a7 (DM1037 TFR); 64358997 09bbeb832d2970494cdfe563a30db419 (DM1033 FR); 64359000 73c72157105d9775f87ff258c988f396 (DM1015 FR); 64359003 f59467a8bae5307a399c99a501494655 (DM1037 FR). Only one version exists as far as seen (v1). Item description: LFP high-gamma and unit firing rate for 3 subjects; no README.
- 80 trials/run, 40 QUIET/40 NOISE; 10 LFP site-runs (GP: 4, two contacts × 2 runs, one participant; STN: 6), 4 usable units, all STN (trials Q/N: 18/20, 12/10, 10/10, 22/26). 
- Findings: (a) only 3 of 23 participants, no coordinates, vowel timing/formants, respiration, clinical scores, raw LFP (data_missing, major, `finding-three-participants`); (b) DM1015's unit file is run 2 but its two unit columns are named run03 and are entirely empty (0 values/72000), so no GP unit (major, `finding-empty-units`; the code and table place these units in run 3, 31 trials); (c) DBS target absent from files (metadata_insufficient; taken from repo table); (d) rate files' time zero is 0.03 to 0.05 s after annotated stimulus onset, LFP files at 0.00 (minor/major to decide, `finding-time-zero`); (e) windows overlap, rows repeat (run, trial, time) and carry neighbour trial labels, columns undocumented (`finding-overlapping-windows`); DM1033 LFP trial 1 is labelled 0 with no gap annotated; one DM1033 trial has no annotated speech and one has speech cut at window end (6.9 s).
- Link check PASS: trials after A04v5 exclusions 144/77/79 LFP = table; channels 4/3/3, runs 2/1/1 = table; units DM1033 59, DM1037 55 trials = table; DM1015 units 0 against 31 (disagrees).
- Clock check PASS: intensity in rate vs LFP tables at equal time_GTC r = 0.9993 to 0.9997 at lag 0, about 0.87 to 0.89 at ±0.03 s; activity/speech correlation peaks near lag 0 for DM1015, DM1033 sites and unit3251; for DM1037 sites and units weak (max about 0.05), not established.
- DABI (paper's named deposit): anonymous request returns an empty page; data paths redirect; a sister paper by the group (s41467-026-78957-0) describes it as restricted access. So not public: `data_missing` stands. (Repo also has sub-DM1033 produced-sentences-acoustics table, one participant, not used.)

**Prototype results (dev; to be confirmed from executed notebook):**
- fig1d: intensity Q/N DM1015 .2615/.3481, DM1033 .1041/.1535, DM1037 .1473/.2359; one-sided paired t=5.89, p=0.0138, n=3 → reproduced.
- fig1e: 3/3, p 9e-40, 3e-24, 1e-30 → reproduced (runs readings to read).
- F0 over voiced speech samples (substitute for vowels, deviation): 127.5/134.3, 82.6/87.7, 112.5/122.5 Hz, p=0.0179 → reproduced.
- epoch-durations: means over 4 runs 1.981, 0.998, 1.968 s, all within tolerance → reproduced.
- fig1f: outputs not yet read; decide by variants (epochs only/all samples × smoothing).
- fig3e-lfp-proportions: reading (a) SPEECH 6/10, NOISE 0/10; (b) SPEECH 7/10, NOISE 0/10 → not_reproduced (code variant: a 5/10, b 9/10, NOISE b 2/10); some SPEECH p's 0.037 to 0.056, seed check needed.
- fig2b: no DEC under any reading → reproduced.
- fig2d-speech-activation: all sites PREP p=.61, middle .017, last .03 → partially_reproduced.
- fig2d-stimulus-no-response: STN interval above 0 for runs of 5 to 10 bins → not_reproduced.
- fig2d-divergence: s2, model b (GP 2, STN 5): sample (b) STN above in 13/20 bins starting 0.20 s → reproduced under one reading; (a) 7/20.
- fig2d-peak-times: STN about 0.35 to 0.40 s (needs 0.57 to 1.13), → not_reproduced.
- fig2d-gp-later: s2/b mean 0.42; with sample size = number of sites interval includes 0 (expected) → partially_reproduced; with A04v5's 20 draws [0.19,0.65] would be reproduced; adopt group size because A04v5's comment says nsamp "should be set according number of channels in each group"; assumed.
- fig2c-su-stimulus-modulation: s2: 1 INC, 1 DEC of 4 (50%) against LFP 2/10 → reproduced under s2 (adopted because code settles what one observation is; assumed); s1: none.
- dPCA: LFP first comp T 61.7% (exp 26.3), units 57.7 (exp 35.6), both condition-independent → first-component partially_reproduced; secondary LFP 5.6, 2.3 vs units 2.5, 1.2 → not_reproduced (check code/paper-λ readings); NOISE comp LFP 15.1 vs units 4.7 → not_reproduced; NOISE offset not one sign → not_reproduced; decoding accuracy about 52 to 53% → su-decoding likely not_reproduced, LFP decoding to read; LFP encoding Kendall p about 0.07 (code 0.047) ≥ 0.001 → reproduced, angle about 156 (does not match 67/113); time course to read. λ CV curve is flat for LFP. Only 8 components possible with 4 units.

**Blocking rule adopted (state it in notebook/record):** a claim is tested when the deposited data can in principle give each of the criterion's outcomes; otherwise blocked. Blocked `data_missing`: lombard-spl-increase, figs1-vowel-duration-increase, figs1-vowel-space-expansion, figs2-respiration-depth, figs4 ×2 (n=3, scores not in the dataset), figs5, figs7-beta, fig2c-su-inc-dec-counts, fig2e ×2 (no GP units), fig2f, fig2g ×3 (no coordinates), fig3a ×2, fig3b, figs10, fig3c ×3, figs11, fig3d (Wilcoxon with 2 runs or ≤4 GP channels cannot reach p<0.05), fig3f-su-proportions (4 units cannot give the percentages), its dependents noise-coding-more-common-in-units, figs9, fig3f-su-anticorrelated, and fig4-su-encoding-independent (4 units, min Kendall p 0.083 > 0.001). Blocked `other`: fig3e-lfp-independent (no NOISE-modulated site, table has an empty row). Tested: 21 findings + the link claim.

**Adopted readings:** region by DBS target; monopolar contacts only (counts match nc_LFP); model reading (b) and s2 as best supported; Methods drift removal main, code variant.

**Checks run on the build:** dev notebook executed end to end without error in 54 s (nbconvert). NOT yet run: `tools/entry.py lock`, `check`, `run/all`, `handover`.

Possible questions for the paper's authors (as `methods_unavailable` findings): what one observation is in the sliding-window t-test; which statistic (coefficient or F) defines significance; whether bootstrap samples are single channels or means and of what size; whether dPCA variance used a noise covariance/λ; also `code_mismatch`/`paper_inconsistency` items as relevant (code uses 500 unblocked shuffles vs Methods 1000 blockwise; A06 λ grid 1e-4 to 10 vs Methods 1e-7 to 1e2).

## 6. All user messages
- The single initial task prompt (summarized with verbatim constraints in section 1), delivered with system reminders on git status (branch attempt/bullock-2026, main branch main, clean) and commit attribution.
- The skill-load turn for `dataviz` (skill text; request echo "Three small static matplotlib figures in a notebook ..."), triggered by my own Skill call. Relevant points: one axis, 2px lines, legend for ≥2 series, text in ink not series colours, validated default palette slot 1 is `#257de0`; my orange `#d9622b` was a guess, not checked against palette.md or the validator (`node scripts/validate_palette.js "#257de0,<orange>" --mode light` in the skill's base dir /tmp/claude-1001/bundled-skills/2.1.354/f77cd080b33356c3cd80e5c36a0a075e/dataviz); figures should also be rendered and looked at.
- This summary request.

## 7. Pending Tasks
1. Read outputs of `$TMPDIR/w/ex.ipynb`, confirm or correct each outcome, look at the 3 figures, check seeds.
2. Fix the palette (take slot 2 orange from references/palette.md, validate).
3. Write texts.py (all markdown), regenerate the notebook; write entry.yaml, README.md, attempts/bullock-2026-01.yaml (all claims in the file incl. link: one outcome each).
4. `python tools/entry.py lock entries/bullock-2026`, then `all`, read executed copy, verify text against numbers, then `python tools/entry.py handover entries/bullock-2026`.
5. Final concise report in the four requested parts. Do not commit.
Protocol points to report: dependency cascade vs testable LFP half; no rule for a small demo deposit/when a sample is too small (my attainability rule); `depends_on` edits by author for link claims; tension between "matches under any reading" and "adopt best-supported"; dev notebook/time guidance; author can't tell whether restricted archive counts as public.

## 8. Current Work
Built and executed the draft notebook with placeholder markdown (`python $TMPDIR/w/nb.py`, nbconvert to `$TMPDIR/w/ex.ipynb`, 54 s, no errors). Outputs not yet inspected.

## 9. Optional Next Step
Print the text outputs of `$TMPDIR/w/ex.ipynb` cell by cell (and view figures), settle outcomes, then write the texts, entry files and attempt record. This follows the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)." My last statement was: "Next I'm building the notebook, plus the link claim and region labels in the claims file."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/979dd18d-e0db-49e0-95b2-5a34f03f5a17.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

Outputs read; the λ choice for the LFP decomposition changes with the seed, so I need the exact criteria again before settling outcomes.

**Agent calls Bash**

```bash
date -u; cd  wc docs/protocol.md claims/bullock-2026.yaml; git status --short; cut -c1-1500 claims/bullock-2026.yaml
```

```
<persisted-output>
Output too large (65.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/979dd18d-e0db-49e0-95b2-5a34f03f5a17/tool-results/bi4ijrm2g.txt

Preview (first 2KB):
Sat Dec 26 09:02:55 UTC 2026
   819   8295  50016 docs/protocol.md
  1131   9958  66714 claims/bullock-2026.yaml
  1950  18253 116730 total
 M claims/bullock-2026.yaml
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? entries/bullock-2026/
[... 25 more lines not kept]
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

**Agent calls Bash**

```bash
cat $TMPDIR/w/nb.py
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/979dd18d-e0db-49e0-95b2-5a34f03f5a17/tool-results/b0wat84ic.txt

Preview (first 2KB):
import nbformat as nbf, json, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from texts import MD
nb=nbf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}}
C=nb.cells
def md(k): C.append(nbf.v4.new_markdown_cell(MD[k].strip()))
def code(src,*tags):
    c=nbf.v4.new_code_cell(src.strip("\n")); 
    if tags: c.metadata["tags"]=list(tags)
    C.append(c)
md("header")
code('''
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"          # many small fits: one linear-algebra thread each
import time
import warnings
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/fouke-2025-01.yaml entries/fouke-2025/entry.yaml entries/fouke-2025/README.md | cut -c1-900; cat $TMPDIR/w/texts.py | head -30; sed -n 1,80p /tmp/claude-1001/bundled-skills/2.1.354/f77cd080b33356c3cd80e5c36a0a075e/dataviz/references/palette.md
```

```
<persisted-output>
Output too large (42KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/979dd18d-e0db-49e0-95b2-5a34f03f5a17/tool-results/borl1kmt1.txt

Preview (first 2KB):
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/bullock-2026.yaml",
 "allow_large": true
}
```

```
1	# Claims for Bullock, Vissani, Bush et al. (2026), "Independent basal ganglia neural populations
2	# encode speech production and ambient-noise levels", Nature Communications,
3	# doi:10.1038/s41467-026-77937-8.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md.
7	#
8	# TEXT READ. The version of record, full text from PubMed Central (PMC13710957, JATS XML
9	# flattened), with the main text, figure legends and Methods. No PDF was supplied, so no figure was
10	# seen. The Supplementary Information (Supplementary Figs. 1 to 11, Supplementary Tables 1 and 2),
11	# the Source Data files and the peer review file are cited but were not supplied and were not read.
12	# Claims on supplementary figures rest on the sentences and p-values the main text prints for them.
13	# Findings whose numbers are only in the supplement (unit quality in GP against STN, and waveform
14	# shape of INC against DEC units, Supplementary Fig. 7) have no claim.
15	#
16	# CODE READ. github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
17	# 5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320. It holds preprocessing and figure scripts. Those used
18	# below are "A04v5" (20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R, for
19	# LFP and units), "A06" (A06_dpca.m in the same folder) and "B01"
20	# (20210922-beh-lombard-effect-PLB/B01_group_analyze.R). Its README says sections of A04v5 "must be
[... 1112 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb.py",
 "allow_large": true
}
```

```
1	import nbformat as nbf, json, sys, os
2	sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
3	from texts import MD
4	nb=nbf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}}
5	C=nb.cells
6	def md(k): C.append(nbf.v4.new_markdown_cell(MD[k].strip()))
7	def code(src,*tags):
8	    c=nbf.v4.new_code_cell(src.strip("\n")); 
9	    if tags: c.metadata["tags"]=list(tags)
10	    C.append(c)
11	md("header")
12	code('''
13	import os
14	os.environ["OPENBLAS_NUM_THREADS"] = "1"          # many small fits: one linear-algebra thread each
15	import time
16	import warnings
17	from concurrent.futures import ProcessPoolExecutor
18	
19	import matplotlib.pyplot as plt
20	import numpy as np
[... 581 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/entry.yaml | cut -c1-600; grep -n -A12 '^findings' attempts/fouke-2025-01.yaml | cut -c1-300;  head -40 $TMPDIR/w/texts.py; grep -n -i -A14 'categorical' /tmp/claude-1001/bundled-skills/2.1.354/f77cd080b33356c3cd80e5c36a0a075e/dataviz/references/palette.md | head -50; ls schemas schema 2>/dev/null
```

```
Exit code 2
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
[... 88 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bullock-2026/lombard.py",
 "allow_large": true
}
```

```
1	"""Loading and measures for the figshare deposit of Bullock, Vissani, Bush et al. (2026), item 32209947, version 1.
2	
3	The deposit holds six parquet files of three participants, DM1015, DM1033 and DM1037: one table of LFP broadband
4	gamma power per participant and one table of unit firing rates per participant and run, all at 100 Hz. Each table is
5	a stack of windows of 882 (LFP) or 900 (firing rate) samples around each stimulus onset, so neighbouring windows
6	overlap and one sample can be in the table twice. A trial is one such window here.
7	
8	Where each parameter comes from. "Methods", "Results" and "legend" are the paper's (doi:10.1038/s41467-026-77937-8).
9	"A04v5" is A04v5_analyze_all_trials_bandpower_table.R and "A06" is A06_dpca.m, in the folder
10	20230524-subctx-lfp-group-PLB of github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
11	5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320. "Criterion" is the claim's criterion in claims/bullock-2026.yaml.
12	"""
13	import hashlib
14	import io
15	import json
16	import zlib
17	from concurrent.futures import ThreadPoolExecutor
18	
19	import fsspec
20	import numpy as np
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; ls -R . | head; f=$(find . -name 'A04v5*' | head -1); grep -n -i -E 'nsamp|replace *=|slice_sample|sample_n|nboot|n_boot|resampl|bootstrap' "$f" | cut -c1-220 | head -70
```

```
.:
A01_00_subject-metadata.tsv
A01_prepare_subject_TFR.m
A02_batch-A01_prepare_subject_TFR_20250723_1459.tsv
A02b_compile_group_annot_tables.R
A04v5_analyze_all_trials_bandpower_table.R
A06_dpca.m
1403:    random_null_residuals <- sample(null_residuals, length(null_residuals), replace = FALSE)
1448:      # random_null_residuals <- sample(null_residuals, length(null_residuals), replace = FALSE)
1449:      df$random_null_residuals <- sample(df$null_residuals, replace = FALSE)
1790:# Define the bootstrap function to compute mean 
1793:  sample_data <- df[indices, ]  # Resample the data
1798:# # Perform bootstrap resampling
2008:  # # Define the bootstrap function to compute mean difference
2010:  #   sample_data <- df[indices, ]  # Resample the data
2015:  # # Perform bootstrap resampling
2541:bootstrap_diff <- function(df, nboot = num_boot) {
2542:  replicate(nboot, {
2543:    stn <- df %>% filter(region_clean == "STN") %>% pull(value) %>% sample(replace = TRUE)
2544:    gp  <- df %>% filter(region_clean == "GP")  %>% pull(value) %>% sample(replace = TRUE)
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import json,base64
n=json.load(open("ex.ipynb"));i=0
for c in n["cells"]:
    for o in c.get("outputs",[]):
        if "image/png" in o.get("data",{}):
            open(f"fig{i}.png","wb").write(base64.b64decode(o["data"]["image/png"]));i+=1
print(i)
E
cd /tmp/claude-1001/bundled-skills/2.1.354/f77cd080b33356c3cd80e5c36a0a075e/dataviz && node scripts/validate_palette.js "#257de0,#f47230" --mode light
```

```
3

Palette (light, surface #ffffff, categorical): 2 slots
  [PASS] Lightness band         all 2 inside L 0.43–0.78
  [PASS] Chroma floor           all 2 >= 0.1
  [PASS] CVD separation         worst adjacent #f47230↔#257de0 ΔE 26.6 (protan) · tritan 31.8
  [PASS] Normal-vision floor    worst adjacent #f47230↔#257de0 ΔE 35.2 (normal)
  [WARN] Contrast vs surface    below 3:1 — relief required (visible labels or table view): [["#f47230",2.88]]

  → NO CHECK FAILS, but act on each WARN  (CVD in the 6–8 floor band is legal ONLY with secondary encoding: direct labels, gaps, or texture)
  scope: categorical palettes only. For a lone status/text color check text contrast with this script's apca() or contrast(); for a sequential ramp, lightness monotonicity.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  cat schemas/attempt.schema.json | python3 -c "
import json,sys
s=json.load(sys.stdin)
def w(o,p,d=0):
    if d>7: return
    if isinstance(o,dict):
        if 'enum' in o: print(p,o['enum'])
        for k,v in o.items():
            if k in('properties','items','\$defs','definitions','if','then','allOf','anyOf','oneOf','not'): w(v,p+'/'+k[:5],d) if k!='properties' else [w(x,p+'.'+n,d+1) for n,x in v.items()]
            elif k=='required': print(p,'REQ',v)
    elif isinstance(o,list): [w(x,p,d+1) for x in o]
w(s,'')
print(json.dumps(s.get('properties',{}).get('inputs'))[:800])"; cat papers/datasets/bullock-2026.yaml; grep -n 'def \|error(' tools/entry.py | head -80
```

```
REQ ['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
.datasets/items REQ ['archive', 'id', 'version', 'relation']
.datasets/items.relation ['primary', 'reuses']
.missing_datasets/items REQ ['why']
.deprecated REQ ['date', 'reason']
.provenance REQ ['kind', 'accountable']
.provenance.kind ['agent', 'person']
.provenance.accountable REQ ['name']
.provenance.agent REQ ['harness', 'model', 'protocol']
.provenance.runner REQ ['platform']
.outcomes/items REQ ['claim', 'outcome']
.outcomes/items.outcome ['reproduced', 'partially_reproduced', 'not_reproduced', 'blocked']
.outcomes/items.blocked_by ['data_missing', 'metadata_insufficient', 'methods_underspecified', 'data_unreadable', 'dataset_missing', 'too_large', 'not_runnable', 'other']
.outcomes/items.proposed REQ ['outcome', 'reason']
.outcomes/items.proposed.outcome ['reproduced', 'partially_reproduced', 'not_reproduced', 'blocked']
.outcomes/items.proposed.blocked_by ['data_missing', 'metadata_insufficient', 'methods_underspecified', 'data_unreadable', 'dataset_missing', 'too_large', 'not_runnable', 'other']
.outcomes/items/allOf/then REQ ['blocked_by', 'notes']
.outcomes/items/allOf/if REQ ['assumed']
.outcomes/items/allOf/then REQ ['deviations']
.verifications/items REQ ['date', 'kind', 'by', 'results']
[... 113 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  sed -n 405,472p tools/entry.py; sed -n 2985,3012p $TMPDIR/code/A04v5*; grep -n -i 'coeff\|F-stat\|percentile\|bootstrap' paper/10.1038-s41467-026-77937-8.txt | cut -c1-700 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n -i 'lambda' A06_dpca.m | head -20; grep -n -E 'num_permutations *<-|num_boot *<-|num_shuff' A04v5* | head; sed -n 1395,1406p A04v5*; grep -n -i 'mni\|_x\b' A04v5* | head -8; grep -n -i 'lambda\|regulariz' paper/*.txt | cut -c1-900 | head -5; curl -s https://api.github.com/repos/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN/git/trees/5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320?recursive=1 | python3 -c "
import json,sys
t=json.load(sys.stdin); print(t.get('truncated'))
for x in t['tree']:
    if x['path'].lower().endswith(('.tsv','.csv','.mat','.txt','.parquet','.xlsx')): print(x['path'],x.get('size'))"; head -2 A01_00_subject-metadata.tsv
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
c=yaml.safe_load(open("claims/bullock-2026.yaml"))["claims"]
print(len(c)); 
E
sed -n 1,60p entries/fouke-2025/README.md | cut -c1-500; python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print("".join(n["cells"][0]["source"])[:3000]); print("....."); print("".join(n["cells"][-1]["source"])[:2500])
E
```

```
52
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n 'lams' A06_dpca.m | head -4; sed -n 484,500p A06_dpca.m; grep -n 'permute_type *=' A04v5* | head; grep -n -i 'updrs' /dev/null; awk -F'\t' '$1~/DM10(15|33|37)/' A01_00_subject-metadata.tsv
cat > $TMPDIR/w/patch.py <<'E'
import os
p=os.environ["TMPDIR"]+"/w/nb.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r('"#d9622b"','"#f47230"')
r('''print("Tables of electrode coordinates, vowel timing, formants, respiration, clinical scores or raw signals: none in the file list.")
''','''print("Files:", *files, sep="\\\\n  ")
print("\\\\nColumns other than the signals of contacts and units:")
print(sorted({c for d in files.values() for c in d.columns if "macro_" not in c and "micro_" not in c}))
''')
r('''code(\'\'\'
name = next(n for n in files if "DM1015" in n''','''code(\'\'\'
for name, d in files.items():
    print(f"{name[:52]:52s} columns that name a target, nucleus, region or coordinate:",
          [c for c in d.columns if any(k in c.lower() for k in ("target", "stn", "gp", "region", "nucle", "mni", "coord"))])
print("Archive description names a target or region:", any(k in L.description() for k in ("STN", "GP", "subthalamic", "pallid")))
print("From the paper's repository instead:", targets.target[["DM1015", "DM1033", "DM1037"]].to_dict())
\'\'\',"finding-no-region")
code(\'\'\'
name = next(n for n in files if "DM1015" in n''')
r('''print("Columns with a description in the files or on the archive: 0 of", len(set().union(*[set(d.columns) for d in files.values()])))''',
'''print("Columns with a description in the parquet schema, by file:", listing.described.tolist(), "of", listing.columns_.tolist())
print("Description on the archive:", L.description())''')
r('for reading in ("a", "b", "b20"):','for reading in ("a", "b", "b_group"):')
r('''"""(a) one site per sample (Methods). (b) the mean of as many sites as the region has, with replacement: A04v5 draws 20
    and notes that the size "should be set according number of channels in each group". (b20) A04v5's 20 as written."""''',
'''"""(a) one site per sample (Methods). (b) the mean of 20 sites drawn with replacement (A04v5, as the criterion has it).
    (b_group), a variant: as many as the region has. A04v5 notes that its 20 "should be set according number of channels
    in each group"."""''')
r('{"a": lambda n: 1, "b": lambda n: n, "b20": lambda n: 20}','{"a": lambda n: 1, "b": lambda n: 20, "b_group": lambda n: n}')
r('''        print(f"model ({k}), {q}: peak times STN {p['STN'].tolist()}, GP {p['GP'].tolist()}")''',
'''        print(f"model ({k}), {q}: peak times STN {p['STN'].tolist()}, GP {p['GP'].tolist()}; GP sites {[s.id for s in inc(q, k)['GP']]}")''')
open(p,"w").write(s)
p="entries/bullock-2026/lombard.py"; s=open(p).read()
r('import pandas as pd\nfrom scipy','import pandas as pd\nimport pyarrow.parquet as pq\nfrom scipy')
r('''        return f["name"], pd.read_parquet(io.BytesIO(raw)), hashlib.md5(raw).hexdigest() == f["computed_md5"]
''','''        fields = list(pq.read_schema(io.BytesIO(raw)))
        info = {"md5_ok": hashlib.md5(raw).hexdigest() == f["computed_md5"], "columns_": len(fields),
                "described": sum(b"description" in (x.metadata or {}) for x in fields)}
        return f["name"], pd.read_parquet(io.BytesIO(raw)), info
''')
r('''"md5_ok": ok, "rows": len(d)} for f, (_, d, ok) in''','''"rows": len(d), **info} for f, (_, d, info) in''')
r('''def load_targets():''','''def description():
    """The item's description on the archive, without its markup."""
    with fsspec.open(API) as f:
        return re.sub("<[^>]+>", " ", json.load(f)["description"]).strip()


def load_targets():''')
r('import json\nimport zlib','import json\nimport re\nimport zlib')
open(p,"w").write(s)
E
cd  && python3 $TMPDIR/w/patch.py && sed -n 325,345p docs/archives.md | cut -c1-200; date -u
```

```
466:    lams = logspace(-4, 1, 20); % 1e-07 * 1.5.^(0:25)
472:            'lambdas', lams, ...
    explVar = dpca_explainedVariance(Xavg, W, V, ...
        'combinedParams', combinedParams);

    dpca_plot(Xavg, W, V, @dpca_plot_default, ...
        'explainedVar', explVar, ...
        'marginalizationNames', margNames, ...
        'marginalizationColours', margColours, ...
        'whichMarg', whichMarg,                 ...
        'time', time,                        ...
        'timeEvents', timeEvents,               ...
        'timeMarginalization', IDX_TIME_MARG,           ...
        'legendSubplot', 16);
end

exportgraphics(gcf(),fullfile(PATH_FIGUREOUTPUT, ['A06_dpcaplot_' log_hash '.pdf']),'ContentType','vector')

dPCA = struct();
1381:  if (permute_type == "permute_trials") {
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/w/nb.py 2>/dev/null || $TMPDIR/w/v/bin/python $TMPDIR/w/nb.py; cd $TMPDIR/w && cp entries/bullock-2026/{lombard.py,reproduce_bullock_2026.ipynb} . && time v/bin/python -m nbconvert --to notebook --execute reproduce_bullock_2026.ipynb --output ex.ipynb 2>&1 | tail -3
python3 show.py ex.ipynb > out2.txt; diff out.txt out2.txt | cut -c1-900 | head -90
```

```
[NbConvertApp] Converting notebook reproduce_bullock_2026.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 306315 bytes to ex.ipynb

real	0m54.405s
user	2m20.046s
sys	0m0.539s
3,10c3,10
< figshare:32209947/1, read in 4 s
<                                                                file       id    bytes                              md5  md5_ok   rows
<      sub-DM1015_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet 64358970 26057745 eafed8a38e1fe0f9c932c3b80308eb45    True 141120
<      sub-DM1033_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet 64358973 17249057 31a3c26a8c13cb229917bfe98c0b663f    True  70560
<      sub-DM1037_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet 64358976 17734014 93db8e521aeea7e74b05efd9281d96a7    True  70560
< sub-DM1033_ses-intraop_task-lombard_run-3_tlock-stimulus_FR.parquet 64358997  1849981 09bbeb832d2970494cdfe563a30db419    True  72000
< sub-DM1015_ses-intraop_task-lombard_run-2_tlock-stimulus_FR.parquet 64359000  1402204 73c72157105d9775f87ff258c988f396    True  72000
< sub-DM1037_ses-intraop_task-lombard_run-1_tlock-stimulus_FR.parquet 64359003  1700776 f59467a8bae5307a399c99a501494655    True  72000
---
> figshare:32209947/1, read in 5 s
>                                                                file       id    bytes                              md5   rows  md5_ok  columns_  described
>      sub-DM1015_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet 64358970 26057745 eafed8a38e1fe0f9c932c3b80308eb45 141120    True        31          0
[... 78 more lines not kept]
```

**Agent**

Same numbers as before apart from the relabelled peak readings, so the outcomes are settled. Writing the outcome table, the notebook prose, the README and the record from one source.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
R,P,N="reproduced","partially_reproduced","not_reproduced"
COH="Three of the paper's 23 participants (10 LFP site-runs of its 100, 4 units of its 58), the ones deposited."
OBS=("Assumption on the sliding-window test. The Methods compare \"average activity within a 250 ms window\" and do not say what one "
 "observation is. A04v5, which made the figures, takes every 10 ms sample of every trial (reading s2), and this is adopted, as the code settles what "
 "the Methods leave open. Under s1, one mean per trial, ")
MOD=("Assumption on the channel model that selects task-active sites. The Methods judge the coefficient (reading a), the Results, the Fig. 3 legend and A04v5 the F-statistic (reading b). "
 "Reading (b) is adopted. Under (a) ")
DPC=["The paper's lambda values and the code's drift removal are shown as variants. The number of lambda values in the search (28) is a standard choice.",
 "The variance explained is computed as in A06, which passes no noise covariance to dpca. The Methods say only \"standard parameters\".",
 "With 4 units at most 8 components exist, not 10."]
# claim: (label, outcome, flags, measured, notebook result text, notes, deviations)
T={}
def t(k,label,o,meas,res,notes,dev,assumed=False,seed=False,coh=True):
    T[k]=dict(label=label,outcome=o,measured=meas,res=res,notes=notes,dev=([COH] if coh else [])+dev,assumed=assumed,seed=seed)
t("participant-target-link","The DBS targets can be taken from the paper's subject table",R,None,
 "All three identifiers are in the table (DM1015 GPi, DM1033 and DM1037 STN). Every LFP count agrees with it: 4, 3 and 3 channels, 2, 1 and 1 runs, 144, 77 and 79 trials. The unit counts agree for DM1033 (59 trials) and DM1037 (55), and not for DM1015, whose two unit columns are empty where the table has 31 trials.",
 "3 of 3 identifiers match. LFP channels 4, 3, 3, runs 2, 1, 1 and trials 144, 77, 79 all equal the table. Units agree for DM1033 (2 units, 59 trials) and DM1037 (2 units, 55 trials). DM1015 has no unit data in the deposit against 1 run and 31 trials in the table, so no GP unit can be tested.",[],coh=False)
t("fig1d-lombard-intensity","Participants spoke louder in NOISE than in QUIET",R,None,
 "Mean voice intensity rose in each of the three participants (0.262 to 0.348, 0.104 to 0.154, 0.147 to 0.236), one-sided paired t = 5.89, p = 0.014. In the silent gap the difference is 0.004 to 0.008, so leaked babble does not account for the 0.049 to 0.089 found in speech.",
 "One-sided paired t-test t = 5.89, p = 0.0138, n = 3. Means QUIET and NOISE 0.262 and 0.348 (DM1015), 0.104 and 0.154 (DM1033), 0.147 and 0.236 (DM1037), in the deposit's normalized units. The difference in the silent gap is 0.004 to 0.008.",
 ["Voice intensity is the deposited column acousticspectrum_intensity, which has no description. It is used as it is."])
t("fig1e-lombard-every-participant","Every participant showed the increase",R,100,
 "All three participants pass with their runs pooled (largest p = 3e-24), and so do all four runs taken singly (largest p = 3e-24 for a run, DM1033).",
 "100% under both readings. Pooled runs 3 of 3 participants (p = 9e-40, 3e-24, 1e-30), single runs 4 of 4.",
 ["The claim is about 23 of 23 participants. Only 3 can be checked.","Both readings of the criterion, pooled runs and single runs, are shown and agree."])
t("figs1-f0-increase","F0 was higher in NOISE",R,None,
 "F0 rose in all three participants (127.5 to 134.3, 82.6 to 87.7, 112.5 to 122.5 Hz), one-sided paired t = 5.15, p = 0.018. This is F0 over all voiced samples of the speech period, as vowel timing is not in the deposit.",
 "One-sided paired t-test t = 5.15, p = 0.0179, n = 3. Means 127.5 and 134.3, 82.6 and 87.7, 112.5 and 122.5 Hz. 62% to 84% of speech samples have a pitch value.",
 ["Vowel onsets are not deposited, so F0 is averaged over every speech sample with a pitch above 0, voiced consonants included, and not over vowels (criterion, B01)."])
t("epoch-durations","STIMULUS 1.97 s, reaction time 0.97 s, SPEECH 2.3 s",R,[1.981,0.998,1.968],
 "Over the four runs the means are 1.981, 0.998 and 1.968 s, each within the paper's standard deviation of its value. Averaged over participants they are 1.981, 0.960 and 2.030 s.",
 "Means over 4 runs 1.981, 0.998 and 1.968 s. All are within tolerance (0.21, 0.26, 0.38). SPEECH is the furthest off, 0.33 s short. Over participants 1.981, 0.960 and 2.030 s.",
 ["Epochs are read from the deposit's gap, stimulus and speech marks at 10 ms resolution. One DM1033 trial has no marked speech and is left out, and one has speech cut by the end of its window."])
t("fig1f-warping-aligns-intensity","Warping sharpens the intensity rise and fall",R,None,
 "In both conditions the rise at speech onset and the fall at speech offset are steeper after warping, in all eight combinations shown. With 50 ms bins and all samples, QUIET goes from 0.435 to 1.885 per s at onset and from -0.209 to -0.588 per s at offset, NOISE from 0.487 to 2.604 and from -0.408 to -0.974. The smallest gain is at offset in QUIET when only epoch samples are used (-0.548 to -0.579).",
 "Steeper after warping in both conditions, at both events, in every variant. 50 ms bins, all samples, QUIET rise 0.435 to 1.885 and fall -0.209 to -0.588 per s, NOISE rise 0.487 to 2.604 and fall -0.408 to -0.974 per s.",
 ["Slopes are searched within 1 s of the mean event time, and computed with and without the samples outside the four epochs and with 50 ms bins or the 51-point filter. The paper gives none of these choices, and all combinations agree."])
t("fig3e-lfp-proportions","44% of LFP sites modulated by speech, 10% by noise",N,[60,0],
 "Speech modulates 6 of 10 site-runs under reading (a) and 7 of 10 under (b), and noise none under either. Over the five seeds speech is 50% to 60% (a) and 60% to 80% (b), noise always 0%. Neither percentage is within tolerance. The sample is small: at the paper's rates, 10 sites would hold no noise site with probability 0.35, so this does not contradict the paper's rates. With A04v5's own settings reading (b) gives 90% and 20%.",
 "Reading (a) SPEECH 60%, NOISE 0%, reading (b) 70% and 0%, against 44 +/- 4.4 and 10 +/- 1. Over seeds (a) SPEECH 60, 50, 50, 50, 60 and (b) 70, 70, 60, 80, 80, NOISE 0 throughout. Code settings (a) 50% and 0%, (b) 90% and 20%. At the paper's rates, taking the sites as independent, 10 sites give no NOISE site with probability 0.35 and both percentages within tolerance with about 0.09, so the result says little about the cohort.",
 ["Both readings of the statistic are run and neither matches. measured gives reading (a).","The 10 are site-runs. DM1015's two contacts are counted in each of two runs, as the paper counts sites by run."])
t("fig2b-lfp-positive-only","No LFP site decreased around speech",R,None,
 "No task-active site is of decreasing type under any reading or seed. Under model (b) and s2, 7 of 7 are increasing. The most negative coefficient of any task-active site, significant or not, is -0.026 log10 units, against significant increases of 0.033 to 0.168.",
 "0 DEC sites among 5 to 8 task-active ones, under both model readings, s1 and s2, and all five seeds. INC are 2 to 3 under s1 and 4 to 8 under s2. The most negative coefficient is -0.026 log10 units.",[])
t("fig2d-lfp-speech-activation","LFP activity rose before speech and stayed raised",P,None,
 "Over all 10 site-runs (reading b) activity is above baseline in the middle (+0.047, p = 0.017) and last (+0.035, p = 0.030) thirds of speech and not in PREP (+0.003, p = 0.61). Over the increasing sites only (reading a, model b, s2, n = 7) no window but the first third reaches 0.05 (PREP p = 0.12, middle 0.060, last 0.099). By region, PREP is raised in STN (+0.013, p = 0.036) and lowered in GP (-0.013, p = 0.037), and the later thirds are carried by GP, that is by one participant.",
 "Reading (b), n = 10, PREP +0.0027 (p = 0.61), middle +0.047 (p = 0.017), last +0.035 (p = 0.030) log10 units. This meets the criterion for a partial outcome. Reading (a) does not under any model reading. GP (one participant, 4 site-runs) PREP -0.013 (p = 0.037), middle +0.088 (p = 0.039), last +0.066 (p = 0.073). STN PREP +0.013 (p = 0.036), middle +0.019 (p = 0.16), last +0.014 (p = 0.21).",
 ["Two readings of the sites are run. Reading (b), all fitted sites, gives the outcome."])
t("fig2d-stimulus-no-lfp-response","LFP activity did not respond to the stimulus",N,None,
 "The STN interval lies above 0 for 6 consecutive bins from 0.20 s under model (b) and s2 (18 of 40 bins, 5 sites), and for 5 to 10 bins under every other reading and seed, so the test finds a response. It is small: 0.004 to 0.012 log10 units over the epoch, against 0.034 in the first third of speech in STN. GP reaches at most 2 bins in a row where two sites allow a bootstrap.",
 "STN interval above 0 for a longest run of 6 bins from 0.20 s (model b, s2, 5 sites, 18 of 40 bins), 5 to 6 bins (model a, s2), 10 bins (s1, 2 sites), under all seeds. The limit is 5. The mean STN rise over the epoch is 0.004 to 0.012 log10 units by site. GP at most 2 bins in a row (2 to 3 sites), and too few sites for a bootstrap under the other readings. With 5 sites from 2 participants the bootstrap interval is narrow.",
 ["The bootstrap resamples as many sites as the region has (A04v5, bootstrap_diff), 500 times."])
t("fig2d-stn-gp-divergence","STN and GP diverged at stimulus offset for about 1 s",R,None,
 "Under reading (b), STN lies above GP in 15 of the 20 bins of the first second after stimulus offset, starting at 0.20 s, which meets the criterion. Under (a) it does so in 7 of 20. Three points limit this. Only model (b) with s2 leaves two GP sites, and these are one contact in two runs. Under one of the five seeds only one is left and there is no test. STN is also above GP in 3 of the 10 bins before the offset. Locked to speech onset, the variant, STN is above in 2 of 20 bins and GP in 10.",
 "Reading (b) STN above GP in 15 of 20 bins from 0 to 1 s, first at 0.20 s, GP never above. Reading (a) 7 of 20, first at 0.25 s, a partial result. By seed, reading (b) 15, 14, no test, 16 and 15 or 14 of 20 as printed. At seed +2000 one GP site is selected and no bootstrap is possible. STN is above GP in 3 of 10 bins before the offset too. The two GP sites are one contact of one participant (DM1015 Lc) in two runs, against 5 STN sites of 2 participants.",
 [MOD+"no more than one GP site is INC and there is no test.",OBS+"one GP site at most is INC and there is no test.","500 bootstrap samples (Methods for the peak times), A04v5 draws 100 here."],True,True)
t("fig2d-lfp-peak-times","LFP peaked after speech onset, STN 0.85 s, GP 1.3 s",P,[0.38,0.80],
 "Both intervals lie above 0, so activity peaks after speech onset in both nuclei, as the paper says. Both times are earlier than printed and outside tolerance: STN 0.38 s [0.34, 0.42] against 0.85, GP 0.80 s [0.60, 1.05] against 1.3 under reading (b), and 0.39 and 0.77 s under (a). The GP value is the mean of two runs of one contact that peaks at 1.3 s in one and 0.3 s in the other.",
 "Reading (b) STN 0.38 [0.34, 0.42], GP 0.80 [0.60, 1.05] s. Reading (a) STN 0.39 [0.30, 0.50], GP 0.77 [0.30, 1.30] s. Tolerated are 0.57 to 1.13 and 1.12 to 1.48 s. All intervals are above 0. The criterion names no partial outcome. It is partial here because the sentence quoted, that both nuclei peak after speech onset, holds and the two times do not. GP means over seeds 0.80, 0.80, no test, 0.63, 0.62 (b). STN 0.38 in each. GP rests on one contact (DM1015 Lc) in two runs, with peaks at 1.3 and 0.3 s.",
 [MOD+"one GP site at most is INC and there is no test.",OBS+"one GP site at most is INC and there is no test.","measured gives reading (b), the only one for which both means are of A04v5's kind. Both readings fail on the same points.","A variant draws as many sites as each region has. A04v5 notes that its 20 \"should be set according number of channels in each group\"."],True,True)
t("fig2d-gp-lfp-peaks-later","LFP peaked 0.52 s later in GP than in STN",R,0.42,
 "Under reading (b), A04v5's mean of 20 drawn sites, GP peaks 0.42 s after STN [0.20, 0.66], above 0 and within tolerance of 0.52. This meets the criterion and is weak evidence. The two GP values are one contact in two runs, 1.3 and 0.3 s, and drawing 20 from two values makes the interval narrower than two values support. Under reading (a) the interval is [-0.20, 1.00], and with as many draws as sites [-0.12, 0.98]. Both include 0, and either alone would give a partial result.",
 "Reading (b) 0.42 s [0.20, 0.66], tolerated 0.17 to 0.87. Seeds +1000, +3000 and +4000 give 0.42 [0.21, 0.65], 0.25 [0.06, 0.47] and 0.24 [0.04, 0.47], and +2000 leaves one GP site and no test. Reading (a) 0.38 [-0.20, 1.00], a partial result. The variant with as many draws as sites 0.39 [-0.12, 0.98], also partial. The GP sites are one contact (DM1015 Lc) in two runs, peaking at 1.3 and 0.3 s, so the interval of reading (b) reflects 20 draws from two values. The outcome follows the criterion as written and should not be read as good evidence for the finding.",
 [MOD+"one GP site at most is INC and there is no test.",OBS+"one GP site at most is INC and there is no test.","A sample of reading (b) is the mean of 20 sites, as in A04v5 and the criterion, although the deposit has 2 GP and 5 STN sites of this kind."],True,True)
t("fig2c-su-stimulus-modulation","Unit rates rose or fell during the stimulus, unlike LFP",R,None,
 "Under s2 one unit increases (DM1033 unit3217) and one decreases (DM1037 unit907), 2 of 4 units (50%) against 2 of 10 LFP site-runs (20%), which meets the criterion. Under s1 no unit and no LFP site changes. With four units the comparison of shares is one or two units wide.",
 "s2 gives 1 INC and 1 DEC of 4 units (50%) and 1 INC and 1 DEC of 10 LFP site-runs (20%). s1 gives none of either. Both drift removals agree. s2 treats successive 10 ms samples as independent, which makes it liberal.",
 [OBS+"no unit changes and the outcome would be not reproduced.","Windows are those that lie within 0 to 2 s, ending every 100 ms from 0.3 to 2.0 s."],True)
t("fig4-first-component-condition-independent","The top dPCA component is condition-independent (26.3%, 35.6%)",P,[47.0,57.7],
 "The first component is condition-independent in both modalities under every reading and seed. It explains more than in the paper: 47.0% in LFP (61.7% at three of the five seeds, where the search picks a smaller lambda) against 26.3%, and 57.7% in units against 35.6%. With the paper's lambda values it is 64.8% and 71.2%. Fewer sites leave less variance for other components, so higher percentages are expected.",
 "LFP 47.0, 47.0, 61.7, 61.7, 61.7% over the seeds (lambda 0.464 or 0.215) and units 57.7% in each (lambda 0.00464). Code drift removal 47.0 or 61.6 and 55.9%. Paper's lambda 64.8 and 71.2%. The top component is condition-independent throughout. The LFP cross-validation error hardly depends on lambda (0.927 at its minimum, 0.928 at 1e-7).",DPC)
t("fig4-secondary-components","Second and third such components explain more in units",P,[2.1,0.7,2.5,1.2],
 "Under the claim's own seed the second and third condition-independent components explain 2.1% and 0.7% in LFP and 2.5% and 1.2% in units, higher in units as the paper has it and far from its 10.4% and 4.6%. This turns on lambda. At three of the five seeds LFP has 5.6% and 2.3% and the order reverses, and with the paper's lambda values the units are higher in the second only.",
 "LFP 2.1 and 0.7, units 2.5 and 1.2%. Paper 3.0, 2.1, 10.4 and 4.6. Units higher in both at seeds +0 and +1000. At +2000, +3000 and +4000 LFP is 5.6 and 2.3% and units 2.5 and 1.2%, which would be not reproduced. Paper's lambda LFP 9.1 and 5.0, units 9.5 and 4.4%.",DPC,seed=True)
t("fig4a-lfp-component-time-course","LFP component dips, rises 500 ms before speech, peaks mid-speech, declines",P,None,
 "Two of the four parts hold at every seed and reading. The mean during the stimulus is below 0, though only by 2.4% of the peak, and the last third of speech is lower than the middle third (0.61 against 0.72 of the peak). The rise starts 0.12 s before speech and not about 0.5 s, and the peak falls at 4.66 s, just inside the last third (from 4.53 s).",
 "(1) stimulus mean -0.024 of the peak, holds. (2) last upward crossing at 2.88 s, outside 2.25 to 2.75 s. (3) peak at 4.66 s, outside 3.77 to 4.53 s. (4) last third 0.61 and middle third 0.72 of the peak, holds. The same two parts hold under all seeds, both drift removals and the paper's lambda.",DPC[:1])
t("fig4-noise-component-variance","First NOISE component explains twice as much in units",N,[9.9,4.7],
 "The first NOISE component explains 9.9% in LFP (15.1% at three seeds) and 4.7% in units, so the units' share is the lower one under every reading. The LFP value matches the paper's 9.8% at two of the five seeds. The units' value is far below 20.4%.",
 "LFP 9.9, 9.9, 15.1, 15.1, 15.1% over the seeds, units 4.7% in each. Code drift removal 10.0 or 15.2 and 5.0%. Paper's lambda 15.5 and 12.9%. Units are never higher. Four STN units of two participants stand for the paper's 55 from both nuclei.",DPC)
t("fig4-noise-component-stable","First NOISE component is a stable offset",N,None,
 "The NOISE minus QUIET difference changes sign over the trial in both modalities. The majority sign holds in 71 of 100 bins in LFP and 60 in units (68 and 60 at the other seeds), and its standard deviation over time is 1.8 times its mean in LFP and more than 80 times in units.",
 "Bins with the majority sign 71 (LFP) and 60 (units) of 100, 68 and 60 at seeds +2000 to +4000, 63 and 59 with the paper's lambda. Standard deviation over time divided by the mean 1.77 and 88.8. The criterion asks for 100 of 100.",DPC)
t("fig4-su-noise-decoding","NOISE decoded from units throughout, 77% on average",N,52.5,
 "Mean accuracy is 52.5% (52.5% to 53.4% over the seeds) against 77%, and accuracy passes the shuffles' 97.5th percentile in 5 of 100 bins and their 95th in 11, about what chance gives. The shuffles average 49.6%. Four units are far fewer than the paper's 55, and decoding generally improves with more units.",
 "Mean accuracy 52.5, 52.7, 53.1, 52.5 and 53.4% over the seeds. Bins above the 97.5th percentile 5, 6, 8, 5, 7 of 100, above the 95th 11, 9, 18, 6, 13. Code drift removal 51.8 to 52.6%. Shuffles average 49.6 to 50.4%. With 4 units this tests the cohort's result weakly.",
 ["Lambda is the one found for the whole data set, as in A06."]+DPC[:1])
t("fig4c-lfp-noise-decoding-weak","LFP decoding above 50% nearly throughout, rarely significant",P,None,
 "One of two parts holds. Few bins are significant: 4 of 100 pass the 97.5th percentile and 5 the 95th. Accuracy is above 50% in 70 bins (64 to 74 over the seeds) and not in the 90 asked for. The mean is 51.1%.",
 "Bins above 50% 70, 69, 64, 65, 74 of 100 over the seeds (the criterion asks for 90). Bins above the 97.5th percentile 4, 5, 4, 3, 4, above the 95th 5, 9, 9, 5, 10. Mean accuracy 51.1, 51.0, 51.0, 50.6, 52.0%.",
 ["Lambda is the one found for the whole data set, as in A06."])
t("fig4e-lfp-encoding-independent","LFP speech and noise weights not significantly related",R,17,
 "Kendall p = 0.009, above the paper's threshold of 0.001 and, like the paper's 0.01, below 0.05. At three seeds p = 0.073. The angle does not match: 17 degrees, or 156 at those seeds, against 67 or 113. With 10 sites the test has little power, so this is weak support for independence.",
 "Tau 0.64, p = 0.0091, angle 17 degrees at seeds +0 and +1000, tau -0.47, p = 0.073, angle 156 degrees at the others. Code drift removal p = 0.0047 and 0.047. Paper's lambda p = 0.60, angle 138. All are at or above 0.001. The angle is outside 67 +/- 6.7 and its mirror 113, and does not decide.",DPC[:1])

DM="data_missing"
LOOK=" The paper's named deposit (DABI U01NS117836) shows nothing without an account, and its code repository does not hold these data."
WIL="A two-sided paired Wilcoxon test cannot go below p = 0.5 with 2 runs or 0.125 with 4 channel-runs, which is all the deposit has for GP (one participant), so p < 0.05 is out of reach. "
B={}
def b(k,label,why,by=DM): B[k]=dict(label=label,by=by,notes=why)
b("lombard-spl-increase","Speech at 67.6 and 70.9 dB SPL","The echo-cancelled audio and its calibration beeps are not in the deposit. Its intensity column is normalized (0.01 to 0.99), with no dB scale."+LOOK)
b("figs1-vowel-duration-increase","Vowels longer in NOISE","No vowel timing in the deposit. The code repository has a sentence acoustics table of one participant only, and a paired test needs more."+LOOK)
b("figs1-vowel-space-expansion","Larger vowel space in NOISE","No formants or vowel labels in the deposit."+LOOK)
b("figs2-respiration-depth","Deeper breathing in NOISE","No respiration signal in the deposit."+LOOK)
b("figs4-updrs-off-no-correlation","Lombard effect unrelated to UPDRS","A claim of absence that 3 participants cannot test. The smallest exact two-sided p of a Spearman correlation with n = 3 is 0.33, so it could only come out as reproduced. Scores are in the code repository's subject table, the voice data of the other participants are not in the deposit."+LOOK)
b("figs4-updrs-medication-no-correlation","Lombard effect unrelated to UPDRS change","As figs4-updrs-off-no-correlation. 3 participants cannot give p < 0.05."+LOOK)
b("figs5-targets-similar-behavior","Similar behaviour for STN and GP","A claim of absence with 1 GP and 2 STN participants. The smallest rank-sum p is 0.67, so it could only come out as reproduced."+LOOK)
b("figs7-beta-desynchronization","Beta desynchronization","Only high-gamma power is deposited, with no raw LFP and no beta band."+LOOK)
b("fig2c-su-inc-dec-counts","26 INC, 12 DEC, 20 other of 58 units","54 of the paper's 58 units are not in the deposit. With 4, the shares can only be multiples of 25%, none of which is within tolerance. The 4 units are 1 INC and 3 unmodulated under s1, 2 INC, 1 DEC and 1 unmodulated under s2."+LOOK)
b("fig2e-su-peak-times","Unit peaks at 0.33 s (STN), 0.64 s (GP)","There is no GP unit. The two GP unit columns are empty."+LOOK)
b("fig2e-su-peak-no-region-difference","No peak time difference between regions","There is no GP unit to compare with STN. Also depends on fig2e-su-peak-times, blocked."+LOOK)
for k,l in (("fig2f-lfp-not-clustered","Active LFP sites not clustered"),("fig2g-su-clustered","Active units clustered"),("fig2g-stn-su-centroid","Active STN units lateral and dorsal"),("fig2g-gp-su-centroid","Active GP units lateral")):
    b(k,l,"The electrode coordinates are not in the deposit."+LOOK)
b("fig3a-lfp-no-loudness-scaling","LFP does not scale with loudness","A claim of absence. "+WIL+"It could only come out as reproduced."+LOOK)
b("fig3a-gp-inverted-u","GP highest for middle loudness",WIL+"None of the 4 GP channel-runs has the order middle, loud, soft (printed, not decisive)."+LOOK)
b("fig3b-su-no-loudness-scaling","Units do not scale with loudness","There is no GP unit, and 4 STN units cannot give p < 0.05 in a paired Wilcoxon test."+LOOK)
b("figs10-gp-loudness-mid-sentence","GP loudness effect mid-sentence",WIL+"Loud minus soft is positive in all 4 GP channel-runs (0.028 to 0.103 log10 units) and mixed in STN (-0.011 to 0.012), the paper's direction, not tested."+LOOK)
b("fig3c-gp-noise-baseline","GP higher in NOISE at baseline",WIL+"NOISE minus QUIET is positive in all 4 GP channel-runs (0.013 to 0.028 log10 units), the paper's direction, not tested."+LOOK)
b("fig3c-gp-noise-speech","GP higher in NOISE in speech",WIL+"NOISE minus QUIET is at or below 0 in all 4 GP channel-runs (-0.009 to -0.0001 log10 units), not the paper's direction, not tested."+LOOK)
b("fig3c-stn-no-noise-effect","No NOISE effect in STN","A claim of absence judged on run averages. STN has 2 runs, and the smallest p is 0.5, so it could only come out as reproduced."+LOOK)
b("figs11-shuffled-labels-no-effect","Effect gone with shuffled labels","Depends on fig3c-gp-noise-baseline, blocked. "+WIL+"A shuffle could only come out as no effect."+LOOK)
b("fig3d-su-no-group-noise-effect","No group NOISE effect in units","A claim of absence in both regions. There is no GP unit, and 4 STN units cannot give p < 0.05."+LOOK)
b("fig3e-lfp-independent","Speech and noise modulation independent in LFP","Under the claim's own channel model no LFP site is NOISE-modulated (fig3e-lfp-proportions), so one row of the 2 by 2 table is empty and Barnard's test is not defined.","other")
b("fig3f-su-proportions","41% of units modulated by speech, 31% by noise","51 of the paper's 55 units are not in the deposit. With 4, the shares can only be multiples of 25%, none within tolerance. One of the 4 units is SPEECH-modulated and another NOISE-modulated, under both readings."+LOOK)
b("noise-coding-more-common-in-units","NOISE modulates more units than LFP sites","Depends on fig3f-su-proportions, blocked. In the deposit 1 of 4 units and 0 of 10 LFP site-runs are NOISE-modulated under both readings, the paper's direction, resting on one unit."+LOOK)
b("figs9-su-noise-both-signs","Units with either sign of NOISE effect","Depends on fig3f-su-proportions, blocked. One unit is NOISE-modulated (lower rate in NOISE), and two are needed."+LOOK)
b("fig3f-su-anticorrelated","Speech units less often noise units","Depends on fig3f-su-proportions, blocked. 4 units are too few for the test."+LOOK)
b("fig4-su-encoding-independent","Unit speech and noise weights unrelated","A claim of absence at p < 0.001. The smallest Kendall p with 4 units is 0.083, so it could only come out as reproduced."+LOOK)

NB="reproduce_bullock_2026.ipynb"
F=[
 dict(kind="data_missing",severity="major",output="finding-three-participants",statement="The item holds 3 of the paper's 23 participants (1 of 11 GP, 2 of 12 STN), 10 LFP site-runs of 100 and 4 usable units of 58. It has no electrode coordinates, vowel timing, formants, respiration, raw LFP or audio. The archive description says 3 subjects and does not say that this is a part of the paper's data. 29 of 51 findings of the paper cannot be tested for want of data."),
 dict(kind="data_missing",severity="major",output="finding-empty-units",statement="Both unit columns of DM1015's firing-rate file hold no value in any of 72000 rows. The file and its run_id are run 2, and the columns are named run03, the only run for which the paper's code has units of this participant. The units of run 3 appear to have been left out and the wrong run deposited. They are the only GP units, so no finding on GP units can be tested."),
 dict(kind="metadata_insufficient",severity="major",output="finding-no-region",statement="No file, column or description says which nucleus (STN or GP) a participant's contacts and units are in. It can be learned only from a table in the paper's code repository. Every comparison of the two nuclei needs it."),
 dict(kind="metadata_error",severity="minor",output="finding-time-zero",statement="time_t0 is 0 at the annotated stimulus onset in the LFP files. In the firing-rate files, which are named as locked to the stimulus, the annotated onset is at -0.045 to -0.025 s, so their zero is 25 to 45 ms late and varies between trials. The annotation column shows it, and time_GTC is shared by both kinds of file."),
 dict(kind="metadata_insufficient",severity="minor",output="finding-overlapping-windows",statement="No column has a description, including the units of LFP power, whether the rates are smoothed, and what the suffixes of the channel names mean. Each table is a stack of windows around stimulus onsets that overlap, so 1695 to 3377 rows of each file repeat a run, trial and time, and 11042 to 41924 rows of each belong to a neighbouring trial. Grouping by trial_id without knowing this counts samples twice."),
 dict(kind="methods_unavailable",statement="Question for the authors. In the sliding-window t-test, is one observation the mean of a trial's 250 ms window (the Methods' \"average activity within a 250 ms window\") or one 10 ms sample (A04v5)? The second was assumed. It types 7 to 9 of 10 LFP site-runs as increasing against 3 under the first, and decides fig2c-su-stimulus-modulation. Under the first no unit changes during the stimulus."),
 dict(kind="methods_unavailable",statement="Question for the authors. Was a site called significant by its coefficient outside the 2.5 to 97.5 percentile of the null (Methods, Permutation tests) or by its F-statistic above the null (Results, paragraph on Figure 3E, and A04v5)? The second was assumed. The two disagree on 3 of 10 LFP site-runs here and change which sites enter Figure 2D."),
 dict(kind="methods_unavailable",statement="Question for the authors. For the times of peak in Figure 2D, was a bootstrap sample one channel (Methods), or the mean of 20 (A04v5, whose comment says the number \"should be set according number of channels in each group\"), and what number gave the printed intervals? The width of the interval depends on it, and with these data so does whether it includes 0."),
 dict(kind="code_mismatch",statement="The published code differs from the Methods in settings of the tests. The Methods search dPCA's lambda from 1e-7 to 1e2, and A06_dpca.m from 1e-4 to 10, which does not contain the 6.95e-5 the paper reports for units. The Methods permute residuals 1000 times within noise blocks and then across blocks, and A04v5 as published sets 500 permutations for the channel model."),
]
ORDER=list(T)
E
cat > $TMPDIR/w/chk.sh <<'E'
cd $TMPDIR/code; grep -n 'permute_residuals' A04v5* | head; sed -n 1470,1500p A04v5*
E
bash $TMPDIR/w/chk.sh; cd $TMPDIR/w; grep -n 'sample (b): GP 2\|sample (b): GP' out2.txt | cut -c1-600; grep -A11 'Type, largest' out2.txt | cut -c1-140
```

```
1392:  } else if (permute_type == "permute_residuals") {
1406:  } else if (permute_type == "permute_residuals_blockwise") {
1476:permute_type <- "permute_residuals" # permute_trials, permute_blocks, circshift_trials, permute_residuals, permute_residuals_blockwise
1537:#  lmcondition_results_channelwise <- read_tsv(glue('{PATH_FIG}/A04v5_03_channelwise_lm_timeres-trial-speech1s_stat-fstat_mdl-time-joint-fit_permute-permute_residuals_channelwise_202504141618.tsv'))
1539:# lmcondition_results_channelwise <- read_tsv(glue('{PATH_FIG}/A04v5_03_channelwise_lm_timeres-trial-speech1s_stat-fstat_mdl-time-joint-fit_permute-permute_residuals_blockwise_channelwise_202503102040.tsv'))
1540:# lmcondition_results_channelwise <- read_tsv(glue('{PATH_FIG}/A04v5_03_channelwise_lm_timeres-trial-speech1s_stat-fstat_mdl-time-joint-fit_permute-permute_residuals_channelwise_202504141520.tsv'))
3730:permute_type <- "permute_trials" # permute_trials, permute_blocks, circshift_trials, permute_residuals
3937:permute_type1 <- "permute_trials" # permute_trials, permute_blocks, circshift_trials, permute_residuals
3940:permute_type2 <- "permute_residuals" # permute_trials, permute_blocks, circshift_trials, permute_residuals
  fn(val)
}

# Permutation test
set.seed(123)
num_permutations <- 500
permute_type <- "permute_residuals" # permute_trials, permute_blocks, circshift_trials, permute_residuals, permute_residuals_blockwise
# predictors <- c("epochSPEECH", "noise_typeNOISE", "noise_typeNOISE:epochSPEECH")
# predictors <- attr(terms(formula(lmcondition_results_channelwise$model_conditions[[1]])), "term.labels")
var_strs <-           c("noise_type",      "epoch", "noise_type:epoch") #      "noise_type:epoch") # predictor of interest... "stat_noise_type" or "stat_timewin" or "stat_intensity_praat"
var_strs_coeffname <- c("noise_typeNOISE", "epochSPEECH", "noise_typeNOISExepochSPEECH") # "noise_typeNOISExepochSPEECH")
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix.py <<'E'
import os
W=os.environ["TMPDIR"]+"/w/"
def ed(f,prs):
    s=open(W+f).read()
    for a,b in prs:
        assert a in s,a
        s=s.replace(a,b)
    open(W+f,"w").write(s)
ed("nb.py",[('" | ".join(dict.fromkeys(out))','" | ".join(out)')])
ed("rec.py",[
("(largest p = 3e-24 for a run, DM1033)","(largest p = 1e-20)"),
("It types 7 to 9 of 10 LFP site-runs as increasing against 3 under the first","It types 9 of 10 LFP site-runs as increasing against 4 under the first"),
("(68 and 60 at the other seeds)","(68 and 60 at three seeds)"),
("in 5 of 100 bins and their 95th in 11, about what chance gives.","in 5 of 100 bins and their 95th in 11, little more than the 2.5 and 5 that chance gives."),
("By seed, reading (b) 15, 14, no test, 16 and 15 or 14 of 20 as printed.","By seed, reading (b) SEEDS of 20."),
("and the columns are named run03, the only run for which the paper's code has units of this participant. The units of run 3 appear to have been left out and the wrong run deposited.","and the columns are named run03. The paper's subject table has one run of 31 trials for these two units, so the units appear to belong to run 3, whose rates are not deposited."),
('" The paper\'s named deposit (DABI U01NS117836) shows nothing without an account, and its code repository does not hold these data."','" Looked for in the deposit the paper names (DABI U01NS117836), which gives an anonymous request an empty page, and in the paper\'s code repository, which does not hold these data."'),
("Scores are in the code repository's subject table, the voice data of the other participants are not in the deposit.\"+LOOK","The scores are in the code repository's subject table. The voice data of the other participants are not in the deposit, nor open in the one the paper names (DABI U01NS117836), which gives an anonymous request an empty page.\""),
("3 participants cannot give p < 0.05.\"+LOOK","3 participants cannot give p < 0.05, and the others' voice data are not public.\""),
])
E
python3 $TMPDIR/w/fix.py
cat > $TMPDIR/w/texts.py <<'E'
import os,sys,yaml
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rec import *
ROOT=""
C={c["id"]:c for c in yaml.safe_load(open(ROOT+"claims/bullock-2026.yaml"))["claims"]}
assert set(T)|set(B)==set(C) and not set(T)&set(B),(set(C)-set(T)-set(B),set(T)-set(C),set(B)-set(C))
W_={R:"reproduced",P:"partially reproduced",N:"not reproduced"}
def outcome(k):
    x=T[k]; q=[w for w,f in (("rests on an assumption",x["assumed"]),("depends on the seed",x["seed"])) if f]
    return W_[x["outcome"]]+(f" ({', '.join(q)})" if q else "")
def quote(k):
    c=C[k]; q=" ".join((c.get("quote") or c["statement"]).split()); return f"`{k}`. {' '.join(c['statement'].split())}\n\n> {q}\n\n({' '.join(c['source'].split())})"
def sec(title,k,extra): return f"## {title}\n\n{quote(k)}\n\n{extra}"
def res(k): return f"**Result: {W_[T[k]['outcome']]}.** {T[k]['res']}"
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
MD={}
MD["header"]=f"""# Reproducing Bullock, Vissani, Bush et al. (2026) from figshare 32209947

Paper. Bullock, Vissani, Bush et al. (2026). Independent basal ganglia neural populations encode speech production and ambient-noise levels. *Nature Communications*. [doi:10.1038/s41467-026-77937-8](https://doi.org/10.1038/s41467-026-77937-8). The claims file was written from the full text of the version of record (PubMed Central, PMC13710957), without the supplement.

Dataset. [figshare:32209947](https://doi.org/10.6084/m9.figshare.32209947.v1), version 1. The paper does not name this item, so it cites no version. Version 1 is the most recent published version and the only one seen.

What it holds. High-gamma power (BGA) of LFP contacts and firing rates of single units for 3 of the paper's 23 participants, with trial events, voice intensity and pitch. One participant had a GP target and two had STN. There are 10 LFP site-runs of the paper's 100, and 4 units with data of its 58, all in STN.

Outside input. The DBS target of each participant is not in the deposit. It is read from `A01_00_subject-metadata.tsv` in the paper's [code repository](https://github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN) at commit 5172e0b. Claims marked "with labels" use it and depend on the link claim.

Which claims are tested. With so small a part of the data, some tests can give only one answer. A claim is tested here when the deposited data could in principle give each outcome its criterion names as reproduced or not. It is blocked when something it needs is missing, or when no result could reach the paper's threshold or tolerance with the participants, sites or units deposited. This rule is this attempt's own, as the protocol has none. The section on blocked claims shows the limits.

Names. "A04v5" and "A06" are the paper's scripts `A04v5_analyze_all_trials_bandpower_table.R` and `A06_dpca.m`. The claims file names two readings of the channel model, (a) the coefficient and (b) the F-statistic, and two of the sliding-window test, (s1) one mean per trial and (s2) every 10 ms sample. Where they disagree, (b) and s2 are adopted as assumptions: the Results, the Fig. 3 legend and A04v5 use the F-statistic, and A04v5 settles what one observation is, which the Methods leave open. Every reading is printed.

Seeds come from the claim (crc32 of "bullock-2026/" and its id), with four more for each random result.

| Claim | Data | Status |
|---|---|---|
"""+"\n".join(f"| {k} | {'with labels' if C[k].get('data')=='with_labels' else 'dataset'} | {'tested' if k in T else 'blocked: '+B[k]['by'].replace('_',' ')} |" for k in C)
MD["check"]="""## Data check

The first cell prints what was loaded. LFP channels are the monopolar macroelectrode contacts. The deposit also has bipolar and common-average versions of them, which are left out because the paper's channel counts are those of the monopolar ones. The LFP is taken to log10, as in the Methods and A04v5. Trials that are empty in the deposit are dropped, and a site needs 10 trials in each condition (Methods, Data selection).

The second cell asks whether the signals share the clock of the annotations. The intensity trace of the two kinds of table agrees at lag 0 and not at 30 ms. Activity follows the annotated speech most closely near lag 0 for DM1015, for DM1033's LFP and for its unit3251. For DM1037 the correlations are at most about 0.1 in size, with no peak near 0, so its neural clock could not be established this way."""
MD["check2"]="""### Problems found in the data

Each cell below shows one problem and can be run by itself after the first cell."""
MD["link"]=sec("Can the DBS targets be taken from the paper's code repository?","participant-target-link","The table's counts are compared with the deposit's after A04v5's trial exclusions.")
MD["beh"]=sec("Voice intensity in NOISE and QUIET","fig1d-lombard-intensity","Mean of the deposited intensity over each trial's speech period, then over trials. The silent gap is a check for babble leaking into the microphone.")
MD["fig1e"]=sec("The effect in every participant","fig1e-lombard-every-participant","Two-sided unpaired t-tests over trials, with runs pooled (a) or single (b).")
MD["f0"]=sec("Fundamental frequency","figs1-f0-increase","Vowel timing is not deposited, so F0 is averaged over all speech samples with a pitch value.")
MD["dur"]=sec("Epoch durations","epoch-durations","Averaged within run, then over runs.")
MD["warp"]=sec("Time warping","fig1f-warping-aligns-intensity","The largest slope within 1 s of speech onset and offset, before and after warping. The choices the paper leaves open (samples outside the epochs, smoothing) are run in every combination.")
MD["cm"]=sec("Sites modulated by speech and by noise","fig3e-lfp-proportions","One linear model per site and run, with 1000 blockwise residual permutations (Methods). `NOISE_a`, `SPEECH_a` use the coefficient and `NOISE_b`, `SPEECH_b` the F-statistic. This section comes first because later ones use the task-active sites it selects.")
MD["slide"]=sec("Direction of the response around speech","fig2b-lfp-positive-only","The sliding-window test under both readings of an observation and both drift removals. \"ns\" is a site with no significant run of windows.")
MD["act"]=sec("LFP activity before and through speech","fig2d-lfp-speech-activation","Reading (a) takes the increasing task-active sites, (b) all fitted sites.")
MD["stim"]=sec("LFP response to the stimulus","fig2d-stimulus-no-lfp-response","A bootstrap over sites in 50 ms bins of warped time. The claim fails when the interval stays above 0 for 5 bins in a row.")
MD["div"]=sec("STN and GP after the stimulus","fig2d-stn-gp-divergence","Reading (a) draws one site of each region per sample, (b) resamples each region at its own size, as A04v5 does. Each line lists the five seeds in order.")
MD["peak"]=sec("Time of the LFP peak","fig2d-lfp-peak-times","Reading (a) draws one site per sample. Reading (b) averages 20 drawn sites (A04v5). A variant, `b_group`, draws as many as the region has.")
MD["later"]=sec("GP against STN time of peak","fig2d-gp-lfp-peaks-later","The difference between the bootstrap samples of the section above.")
MD["sustim"]=sec("Units during the stimulus","fig2c-su-stimulus-modulation","The sliding-window test locked to stimulus onset, for units and for LFP sites.")
MD["dpca"]=sec("Demixed PCA: the first component","fig4-first-component-condition-independent","dPCA after the authors' toolbox (machenslab/dPCA), with lambda from its cross-validation. The next sections use the same decompositions.")
MD["dpca2"]=sec("Secondary components","fig4-secondary-components","")
MD["tc"]=sec("Time course of the first LFP component","fig4a-lfp-component-time-course","The four parts are those of the criterion.")
MD["nv"]=sec("Variance of the first NOISE component","fig4-noise-component-variance","")
MD["st"]=sec("Is the NOISE component a stable offset?","fig4-noise-component-stable","")
MD["dec"]=sec("Decoding NOISE from units","fig4-su-noise-decoding","101 held-out pseudo-trials, and 123 shuffles, for each seed.")
MD["ldec"]=sec("Decoding NOISE from LFP","fig4c-lfp-noise-decoding-weak","")
MD["enc"]=sec("Speech and noise weights across LFP sites","fig4e-lfp-encoding-independent","")
for a,k in (("link","participant-target-link"),("fig1d","fig1d-lombard-intensity"),("fig1e","fig1e-lombard-every-participant"),("f0","figs1-f0-increase"),("dur","epoch-durations"),("warp","fig1f-warping-aligns-intensity"),("cm","fig3e-lfp-proportions"),("slide","fig2b-lfp-positive-only"),("act","fig2d-lfp-speech-activation"),("stim","fig2d-stimulus-no-lfp-response"),("div","fig2d-stn-gp-divergence"),("peak","fig2d-lfp-peak-times"),("later","fig2d-gp-lfp-peaks-later"),("sustim","fig2c-su-stimulus-modulation"),("dpca1","fig4-first-component-condition-independent"),("dpca2","fig4-secondary-components"),("tc","fig4a-lfp-component-time-course"),("nv","fig4-noise-component-variance"),("st","fig4-noise-component-stable"),("dec","fig4-su-noise-decoding"),("ldec","fig4c-lfp-noise-decoding-weak"),("enc","fig4e-lfp-encoding-independent")):
    MD[a+"_r"]=res(k)
MD["blocked"]="""## Blocked claims

The first cell gives the smallest p-values and the possible percentages with what is deposited. The second prints what the deposit does say about some blocked claims. It decides no outcome."""
MD["blocked_r"]="| Claim | Blocked by | Why |\n|---|---|---|\n"+"\n".join(f"| {k} | {v['by'].replace('_',' ')} | {v['notes'].split(' Looked for in')[0]} |" for k,v in B.items())
n={o:sum(x["outcome"]==o for x in T.values()) for o in (R,P,N)}
DIFF="""How the analysis differs from the paper's.

- It has 3 of 23 participants, and GP is one of them. Every GP result is about one person, and sites within a participant are treated as independent, as in the paper.
- Regions come from the paper's subject table, not from the deposit.
- F0 is averaged over voiced speech, not over vowels.
- Reading (b) of the channel model and s2 of the sliding-window test are assumptions where the readings disagree. Four outcomes rest on one or both.
- Bipolar and common-average channels are not used.
- The main results use the Methods' settings. A04v5's trial exclusions and settings are a variant of the channel model, and its drift removal is a variant of the sliding-window, epoch and dPCA results."""
FOUND="What was found about the dataset.\n\n"+"\n".join(f"- {f['statement']} (cell `{f['output']}`)" for f in F if "severity" in f)
MD["summary"]=f"""## Summary

{FAIL}

{len(T)} of {len(C)} claims were tested, one of them the registry's link claim: {n[R]} reproduced, {n[P]} partially reproduced, {n[N]} not reproduced. {len(B)} are blocked. The behavioural findings hold in the deposited participants. The findings on LFP and units rest on so few sites that neither agreement nor disagreement says much about the cohort. `fig2d-gp-lfp-peaks-later` and `fig2d-stn-gp-divergence` in particular meet their criteria on one GP contact recorded in two runs.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {k} | {outcome(k) if k in T else 'blocked: '+B[k]['by'].replace('_',' ')} |" for k in C)+f"\n\n{DIFF}\n\n{FOUND}"
E
cat > $TMPDIR/w/files.py <<'E'
from texts import *
import yaml
E_=ROOT+"entries/bullock-2026/"
class Dm(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
def dump(o,p): open(p,"w").write(yaml.dump(o,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
import os
py={}
if os.path.exists(E_+"entry.yaml"): py={k:v for k,v in yaml.safe_load(open(E_+"entry.yaml")).items() if k=="python"}
dump({"schema_version":1,"name":"bullock-2026","type":"reproduction","title":"Speech and ambient noise in basal ganglia LFP and units (Bullock et al. 2026)",
"description":"Tests the findings of Bullock, Vissani, Bush et al. (2026) that figshare item 32209947 can test. The item holds high-gamma power and firing rates of 3 of the paper's 23 participants. It covers the Lombard effect, the timing of LFP activity around speech, the share of sites modulated by speech and noise, and demixed PCA with noise decoding. Findings that need coordinates, GP units or more participants are blocked.",
"license":"Apache-2.0",**py,"notebooks":[{"path":NB,"title":"Reproducing Bullock et al. (2026) from figshare 32209947","runtime_minutes":2}],"helpers":["lombard.py"],
"related":[{"id":"figshare:32209947/1","relation":"uses_data"},{"id":"doi:10.1038/s41467-026-77937-8","relation":"reproduces"}]},E_+"entry.yaml")
groups={}
for k,v in B.items(): groups.setdefault(v["by"],[]).append(v["label"])
open(E_+"README.md","w").write(f"""# Bullock, Vissani, Bush et al. (2026) from figshare 32209947

Tests the findings of [Bullock et al. (2026)](https://doi.org/10.1038/s41467-026-77937-8) that can be
tested on [figshare 32209947, version 1](https://doi.org/10.6084/m9.figshare.32209947.v1), which holds
high-gamma LFP power and unit firing rates of 3 of the paper's 23 participants.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {T[k]['label']} | {outcome(k).capitalize()} |" for k in C if k in T)+"\n"+"\n".join(f"| {len(v)} other finding{'s' if len(v)>1 else ''}: {'; '.join(v)} | Blocked: {g.replace('_',' ')} |" for g,v in groups.items())+f"""

{FAIL}

GP is one participant here, and there is no GP unit. The two outcomes on GP timing that meet their
criteria rest on one contact recorded in two runs and are weak evidence.

The nucleus of each participant is not in the files. It comes from the subject table of the paper's
code repository, which the link claim checks. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/bullock-2026-01.yaml`](../../attempts/bullock-2026-01.yaml).

Checks made on the data: MD5 of every file; 80 trials per run, half in each condition; a 100 Hz
sampling step; channel, run and trial counts against the paper's subject table; the voice intensity of
the LFP and rate files against each other in time; and activity against the speech marks, which
could not establish the clock of DM1037's neural signals.

- `{NB}`: the analysis. It takes about one minute.
- `lombard.py`: loading the files, trial events, the channel model, the sliding-window test, and dPCA
  after the MATLAB toolbox the paper used. Other notebooks on this item can import it.
""")
out=[]
for k in C:
    if k in B: out.append({"claim":k,"outcome":"blocked","blocked_by":B[k]["by"],"notes":B[k]["notes"]}); continue
    x=T[k]; o={"claim":k,"outcome":x["outcome"],"notebook":NB,"output":"claim:"+k}
    if x["measured"] is not None: o["measured"]=x["measured"]
    if x["assumed"]: o["assumed"]=True
    if x["seed"]: o["seed_sensitive"]=True
    if x["dev"]: o["deviations"]=x["dev"]
    o["notes"]=x["notes"]; out.append(o)
dump({"schema_version":3,"id":"bullock-2026-01","datasets":[{"archive":"figshare","id":"32209947","version":"1","doi":"10.6084/m9.figshare.32209947.v1","relation":"primary"}],
"paper":"doi:10.1038/s41467-026-77937-8","date":__import__("datetime").date(2026,12,26),"entry":"bullock-2026",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-20"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/51921637219"}},
"inputs":[{"what":"The DBS target (STN or GPi) of each participant, and the counts of channels, runs and trials used to check the link, from 20230524-subctx-lfp-group-PLB/A01_00_subject-metadata.tsv.","source":"https://github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit 5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320"}],
"outcomes":out,"findings":[{"kind":f["kind"],**({"severity":f["severity"],"notebook":NB,"output":f["output"]} if "severity" in f else {}),"statement":f["statement"]} for f in F]},ROOT+"attempts/bullock-2026-01.yaml")
print(n,len(B))
E
cd  PY=$TMPDIR/w/v/bin/python; $PY -c "import yaml" 2>/dev/null || PY=python3; $PY $TMPDIR/w/files.py && ($TMPDIR/w/v/bin/python $TMPDIR/w/nb.py || python3 $TMPDIR/w/nb.py); grep -rn '—\|\brather\b' entries/bullock-2026/README.md attempts/bullock-2026-01.yaml entries/bullock-2026/entry.yaml entries/bullock-2026/lombard.py | head; python3 - <<'E'
import json,re
for c in json.load(open("entries/bullock-2026/reproduce_bullock_2026.ipynb"))["cells"]:
    s="".join(c["source"])
    for l in s.split("\n"):
        if re.search("\u2014|\\brather\\b",l): print(l[:200])
E
grep -n 'version: \|1015:\|SEEDS' attempts/bullock-2026-01.yaml | head; (time python tools/entry.py lock entries/bullock-2026) 2>&1 | tail -6
```

```
{'reproduced': 11, 'partially_reproduced': 6, 'not_reproduced': 5} 30
Traceback (most recent call last):
  File "/tmp/claude-1001/w/nb.py", line 3, in <module>
    from texts import MD
  File "/tmp/claude-1001/w/texts.py", line 1, in <module>
    import os,sys,yaml
ModuleNotFoundError: No module named 'yaml'
1:schema_version: 3
7:version: '1'
211:(a) 7 of 20, first at 0.25 s, a partial result. By seed, reading (b) SEEDS of 20. At seed +2000 one GP
    the Lombard effect, the timing o ... 
    ^

real	0m0.122s
user	0m0.112s
sys	0m0.010s
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json;s=json.load(open("schemas/entry.schema.json"))["properties"];print({k:(v.get("maxLength"),v.get("pattern")) for k,v in s.items()})
E
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/files.py";s=open(p).read()
a=s.index('"description":"')+15;b=s.index('",\n"license"')
s=s[:a]+"Tests the findings of Bullock, Vissani, Bush et al. (2026) on figshare item 32209947, which holds high-gamma power and firing rates of 3 of the paper's 23 participants. Covers the Lombard effect, LFP timing around speech, modulation by speech and noise, and demixed PCA. Findings that need coordinates, GP units or more participants are blocked."+s[b:]
open(p,"w").write(s);print(len(s[a:s.index('",\n"license"')]))
E
python3 $TMPDIR/w/files.py && python3 $TMPDIR/w/nb.py && (time python tools/entry.py lock entries/bullock-2026) 2>&1 | tail -6; cat entries/bullock-2026/entry.yaml
```

```
{'schema_version': (None, None), 'name': (100, '^[a-z0-9]+(-[a-z0-9]+)*$'), 'type': (None, None), 'title': (300, None), 'description': (None, None), 'license': (None, None), 'python': (None, '^3\\.[0-9]+$'), 'notebooks': (None, None), 'helpers': (None, None), 'related': (None, None)}
345
Traceback (most recent call last):
  File "/tmp/claude-1001/w/files.py", line 9, in <module>
    if os.path.exists(E_+"entry.yaml"): py={k:v for k,v in yaml.safe_load(open(E_+"entry.yaml")).items() if k=="python"}
                                                           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 127, in compose_mapping_node
[... 45 more lines not kept]
```

**Agent**

My YAML dumper override broke the indentation. Dropping it and regenerating.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os,re
p=os.environ["TMPDIR"]+"/w/files.py";s=open(p).read()
s=re.sub(r"class Dm.*?\n    def .*?\n","Dm=yaml.SafeDumper\n",s,flags=re.S);open(p,"w").write(s)
E
rm entries/bullock-2026/entry.yaml; python3 $TMPDIR/w/files.py && python3 $TMPDIR/w/nb.py && (time python tools/entry.py lock entries/bullock-2026) 2>&1 | tail -6; tail -12 entries/bullock-2026/entry.yaml
date -u; (time timeout 900 python tools/entry.py all entries/bullock-2026) 2>&1 | tail -15
```

```
{'reproduced': 11, 'partially_reproduced': 6, 'not_reproduced': 5} 30
wrote bullock-2026/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.229s
user	0m0.176s
sys	0m0.036s
python: "3.13"
notebooks:
- path: reproduce_bullock_2026.ipynb
  title: Reproducing Bullock et al. (2026) from figshare 32209947
  runtime_minutes: 2
helpers:
- lombard.py
related:
- id: figshare:32209947/1
  relation: uses_data
- id: doi:10.1038/s41467-026-77937-8
  relation: reproduces
Sat Dec 26 09:09:22 UTC 2026
Installed kernelspec registry-bullock-2026 in executed/bullock-2026/.venv/share/jupyter/kernels/registry-bullock-2026
[... 6 more lines not kept]
```

**Agent**

The checks pass and the clean run finishes in 59 s. Comparing it with the development run and filling in the last per-seed values.

**Agent calls Bash**

```bash
cd  ls executed/bullock-2026; python3 $TMPDIR/w/show.py executed/bullock-2026/reproduce_bullock_2026.ipynb > $TMPDIR/w/out3.txt; cd $TMPDIR/w; diff <(grep -v '^$' out2.txt) <(grep -v '^$' out3.txt) | grep '^>' | cut -c1-1100
```

```
reproduce_bullock_2026.ipynb
result.json
> stimulus offset, model (a), s1, sample (a): GP 0, STN 2: no bootstrap | GP 0, STN 2: no bootstrap | GP 0, STN 2: no bootstrap | GP 0, STN 2: no bootstrap | GP 0, STN 2: no bootstrap
> stimulus offset, model (a), s1, sample (b): GP 0, STN 2: no bootstrap | GP 0, STN 2: no bootstrap | GP 0, STN 2: no bootstrap | GP 0, STN 2: no bootstrap | GP 0, STN 2: no bootstrap
> stimulus offset, model (a), s2, sample (a): GP 1, STN 4: no bootstrap | GP 0, STN 4: no bootstrap | GP 0, STN 4: no bootstrap | GP 0, STN 4: no bootstrap | GP 1, STN 4: no bootstrap
> stimulus offset, model (a), s2, sample (b): GP 1, STN 4: no bootstrap | GP 0, STN 4: no bootstrap | GP 0, STN 4: no bootstrap | GP 0, STN 4: no bootstrap | GP 1, STN 4: no bootstrap
> stimulus offset, model (b), s1, sample (a): GP 1, STN 2: no bootstrap | GP 1, STN 2: no bootstrap | GP 0, STN 2: no bootstrap | GP 1, STN 2: no bootstrap | GP 1, STN 2: no bootstrap
> stimulus offset, model (b), s1, sample (b): GP 1, STN 2: no bootstrap | GP 1, STN 2: no bootstrap | GP 0, STN 2: no bootstrap | GP 1, STN 2: no bootstrap | GP 1, STN 2: no bootstrap
> stimulus offset, model (b), s2, sample (a): GP 2, STN 5: STN above in 7/20, first 0.25 s, GP above 0, STN above before 0 2/10 | GP 2, STN 5: STN above in 7/20, first 0.25 s, GP above 0, STN above before 0 2/10 | GP 1, STN 5: no bootstrap | GP 3, STN 5: STN above in 7/20, first 0.25 s, GP above 0, STN above before 0 2/10 | GP 3, STN 5: STN above in 7/20, first 0.25 s, GP above 0, STN above before 0 2/10
> stimulus offset, model (b), s2, sample (b): GP 2, STN 5: STN above in 15/20, first 0.20 s, GP above 0, STN above before 0 3/10 | GP 2, STN 5: STN above in 14/20, first 0.20 s, GP above 0, STN above before 0 3/10 | GP 1, STN 5: no bootstrap | GP 3, STN 5: STN above in 16/20, first 0.20 s, GP above 0, STN above before 0 3/10 | GP 3, STN 5: STN above in 16/20, first 0.20 s, GP above 0, STN above before 0 3/10
> speech onset (variant), model (a)
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
for c in json.load(open("entries/bullock-2026/reproduce_bullock_2026.ipynb"))["cells"]:
    if c["cell_type"]=="markdown": 
        s="".join(c["source"])
        print(s[:1500] if "Result" not in s[:12] else s[:160]); print("--")
E
git status --short | grep -v '^?? \.'; git check-ignore executed
```

```
# Reproducing Bullock, Vissani, Bush et al. (2026) from figshare 32209947

Paper. Bullock, Vissani, Bush et al. (2026). Independent basal ganglia neural populations encode speech production and ambient-noise levels. *Nature Communications*. [doi:10.1038/s41467-026-77937-8](https://doi.org/10.1038/s41467-026-77937-8). The claims file was written from the full text of the version of record (PubMed Central, PMC13710957), without the supplement.

Dataset. [figshare:32209947](https://doi.org/10.6084/m9.figshare.32209947.v1), version 1. The paper does not name this item, so it cites no version. Version 1 is the most recent published version and the only one seen.

What it holds. High-gamma power (BGA) of LFP contacts and firing rates of single units for 3 of the paper's 23 participants, with trial events, voice intensity and pitch. One participant had a GP target and two had STN. There are 10 LFP site-runs of the paper's 100, and 4 units with data of its 58, all in STN.

Outside input. The DBS target of each participant is not in the deposit. It is read from `A01_00_subject-metadata.tsv` in the paper's [code repository](https://github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN) at commit 5172e0b. Claims marked "with labels" use it and depend on the link claim.

Which claims are tested. With so small a part of the data, some tests can give only one answer. A claim is tested here when the deposited data could in principle give each outcome its criterion names as repr
--
## Data check

The first cell prints what was loaded. LFP channels are the monopolar macroelectrode contacts. The deposit also has bipolar and common-average versions of them, which are left out because the paper's channel counts are those of the monopolar ones. The LFP is taken to log10, as in the Methods and A04v5. Trials that are empty in the deposit are dropped, and a site needs 10 trials in each condition (Methods, Data selection).

The second cell asks whether the signals share the clo
[... 305 more lines not kept]
```

**Agent**

Text matches the numbers. Two small fixes remain: the per-seed values, and the link section, which prints its statement twice. Then one final run and the handover.

**Agent calls Bash**

```bash
cd  ls -la scripts | head -3; python3 - <<'E'
import os
W=os.environ["TMPDIR"]+"/w/"
s=open(W+"rec.py").read(); assert "SEEDS" in s; open(W+"rec.py","w").write(s.replace("reading (b) SEEDS of 20","reading (b) 15, 14, no test, 16 and 16 of 20"))
s=open(W+"texts.py").read()
a='c=C[k]; q=" ".join((c.get("quote") or c["statement"]).split()); return f"`{k}`. {\' \'.join(c[\'statement\'].split())}\\n\\n> {q}\\n\\n('
assert a in s
s=s.replace(a,'c=C[k]; q="> "+" ".join(c["quote"].split())+"\\n\\n" if c.get("quote") else ""; return f"`{k}`. {\' \'.join(c[\'statement\'].split())}\\n\\n{q}(')
open(W+"texts.py","w").write(s)
E
python3 $TMPDIR/w/files.py && python3 $TMPDIR/w/nb.py && (timeout 900 python tools/entry.py all entries/bullock-2026) 2>&1 | tail -4 && python tools/entry.py handover entries/bullock-2026; ls -R executed/bullock-2026 | grep -v venv | head -20; git diff --stat; git diff claims | grep '^-' ; grep -rlE '—|\brather\b' entries/bullock-2026 attempts/bullock-2026-01.yaml; python3 $TMPDIR/w/show.py executed/bullock-2026/reproduce_bullock_2026.ipynb | grep -v '^$' | diff - <(grep -v '^$' $TMPDIR/w/out3.txt) | grep '^[<>]' | cut -c1-200; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 08:34 scripts
{'reproduced': 11, 'partially_reproduced': 6, 'not_reproduced': 5} 30
Installed kernelspec registry-bullock-2026 in executed/bullock-2026/.venv/share/jupyter/kernels/registry-bullock-2026
0 error(s)
pass  reproduce_bullock_2026.ipynb  (57 s)
wrote executed/bullock-2026/handover
executed/bullock-2026:
handover
reproduce_bullock_2026.ipynb
result.json

executed/bullock-2026/handover:
bullock-2026.yaml
lombard.py
reproduce_bullock_2026.ipynb
 claims/bullock-2026.yaml | 64 ++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 64 insertions(+)
--- a/claims/bullock-2026.yaml
< figshare:32209947/1, read in 4 s
> figshare:32209947/1, read in 5 s
[... 5 more lines not kept]
```

**Agent**

The attempt on `bullock-2026` is written, locked, checked (0 errors) and run from a clean environment, and the handover is built. Of 52 claims, I tested 22: 11 reproduced, 6 partially reproduced and 5 not reproduced. The other 30 are blocked. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| participant-target-link (registry check) | reproduced |
| fig1d-lombard-intensity | reproduced |
| fig1e-lombard-every-participant | reproduced |
| figs1-f0-increase | reproduced (F0 over all voiced speech, not vowels) |
| epoch-durations | reproduced |
| fig1f-warping-aligns-intensity | reproduced |
| fig2b-lfp-positive-only | reproduced |
| fig2d-stn-gp-divergence | reproduced (assumed, seed-sensitive) |
| fig2d-gp-lfp-peaks-later | reproduced (assumed, seed-sensitive) |
| fig2c-su-stimulus-modulation | reproduced (assumed) |
| fig4e-lfp-encoding-independent | reproduced (the angle, 17 degrees, does not match) |
| fig2d-lfp-speech-activation | partial |
| fig2d-lfp-peak-times | partial (assumed, seed-sensitive) |
| fig4-first-component-condition-independent | partial |
| fig4-secondary-components | partial (seed-sensitive) |
| fig4a-lfp-component-time-course | partial |
| fig4c-lfp-noise-decoding-weak | partial |
| fig2d-stimulus-no-lfp-response | not reproduced |
| fig3e-lfp-proportions | not reproduced |
| fig4-noise-component-variance | not reproduced |
| fig4-noise-component-stable | not reproduced |
| fig4-su-noise-decoding | not reproduced (52.5% against 77%) |
| 29 others: lombard-spl-increase; figs1 vowel duration and space; figs2; figs4 (2); figs5; figs7; fig2c-su-inc-dec-counts; fig2e (2); fig2f; fig2g (3); fig3a (2); fig3b; figs10; fig3c (3); figs11; fig3d; fig3f (2); noise-coding-more-common-in-units; figs9; fig4-su-encoding-independent | blocked, `data_missing` |
| fig3e-lfp-independent | blocked, `other` (no noise-modulated site, so no test is possible) |

The neural outcomes say little about the full cohort in either direction. `fig2d-gp-lfp-peaks-later` and `fig2d-stn-gp-divergence` meet their criteria on one GP contact recorded in two runs, which is weak evidence.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Small part of the data (major):** the item has 3 of 23 participants, 10 of 100 LFP site-runs and 4 of 58 units. It has no coordinates, vowel timing, respiration or raw signals.
- **Empty unit file (major):** both DM1015 unit columns are empty. The file is run 2, but its columns are named run 3. These are the only GP units.
- **No region label (major):** nothing in the files says whether a participant is STN or GP. I took this from the subject table in the paper's code repository.
- **Late time zero (minor):** in the firing-rate files it falls 25 to 45 ms after the annotated stimulus onset.
- **Overlapping windows (minor):** rows repeat across trial windows, and no column has a description.

I could not establish the clock of DM1037's neural signals.

**Assumptions**
- The F-statistic decides which sites are significant.
- One observation in the sliding-window test is one 10 ms sample.

**Questions for the paper's authors**
1. Is one observation in the sliding-window t-test a trial's window mean or a single sample?
2. Was significance judged on the coefficient or on the F-statistic?
3. How many channels went into each bootstrap sample for the peak times?

I also recorded that the published code differs from the Methods. Its lambda range does not contain the value the paper reports for units, and it runs 500 unblocked permutations where the Methods say 1000 blockwise.

**Questions to a reader:** none.

## 3. Protocol points

1. There is no rule for samples too small to give more than one answer. I blocked a claim when no result could reach its threshold or tolerance, and said so in the notebook.
2. "Reproduced under any reading" conflicts with "adopt the best-supported reading". I used the first where the criterion says "under one reading", and an assumption elsewhere.
3. A criterion can be met on almost no data. I followed it as written and put the weakness in the notes.
4. Some criteria name no partial outcome. For `fig2d-lfp-peak-times` I used the general definition, because both nuclei peak after speech onset but the times do not match.
5. `seed_sensitive` does not cover a seed under which the test cannot run. I set it to true.
6. Authors may add only link claims, yet `data: with_labels` and `depends_on` must then go on existing claims. I added both to 21 claims and changed nothing else in them.
7. It is unclear whether a restricted archive counts as public. The deposit the paper names (DABI) gives an anonymous request an empty page, so I treated it as not public.
8. A claim that depends on a blocked claim is blocked even when part of it could be shown. I printed what the data say without deciding an outcome.

## 4. Runtime and failures

The notebook takes 57 s, and the attempt was finished at 09:12 UTC. No analysis failed in the final run. My first `entry.yaml` was malformed and I regenerated it before locking.

## End of run

70 turns, 21 minutes, $7.79 at API prices, result: success.
