# campbell-2023 · author · run 52542501882

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls paper claims entries attempts docs docs/archives
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md; cat claims/campbell-2023.yaml
```

```
<persisted-output>
Output too large (87.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f/tool-results/bhrunmegp.txt

Preview (first 2KB):
Tue Dec 29 14:44:03 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 44 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
wc docs/protocol.md; head -c 29000 docs/protocol.md | tail -c +1500
```

```
819  8295 50016 docs/protocol.md
ted as an assumption, and the outcome is marked as resting on it.

Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
workflow (roles `claims`, `claims-check` and `answer`), the only runs that
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

[... 419 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/campbell-2023.yaml"
}
```

```
1	# Claims for Campbell et al. (2023), "Electrophysiological Markers of Aberrant Cue-Specific
2	# Exploration in Hazardous Drinkers", Computational Psychiatry 7(1), doi:10.5334/cpsy.96, on
3	# OpenNeuro ds004595.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-29, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC11104413, open access JATS, flattened),
8	# with main text, Methods and figure legends, and the supplement (Supplemental Table 1 and
9	# Supplemental Figure 1, PDF). The images of Figures 1 to 5 were not supplied. No expected value
10	# below comes from them, but the scale of their axes could not be checked.
11	#
12	# Code: the paper links no code repository. It says that all data and code are in the dataset
13	# itself (OpenNeuro ds004595). A reader does not open the dataset's files, so the code was NOT
14	# read. Every detail named as open below is open in the text. Where the deposited code settles
15	# one, that code is the paper's own and comes next after the Methods (protocol, Reader, step 2).
16	#
17	# Data the paper used: 53 participants, 27 hazardous drinkers (HD, 15 female, AUDIT > 7 for men
18	# and > 6 for women, recruited from ABQDrinQ) and 26 controls (15 female, AUDIT < 4), left from
19	# 30 and 28 recruited after five exclusions (one control with a high AUDIT score on the day, two
20	# with poor EEG, two outliers at SD >= 3 on the outcome measures). The groups of the last four
[... 820 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/openneuro.md"
}
```

```
1	# OpenNeuro
2	
3	- **Datasets.** An OpenNeuro dataset, named by its accession number:
4	  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
5	  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
6	  and iEEG. The registry's list, `targets/openneuro.json`, is built from
7	  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
8	  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
9	  records its layout (how many files of each BIDS kind, with their sizes),
10	  the BIDS validator's errors, whether it has events files and derivatives,
11	  and its top-level files with their checksums; for now it holds three
12	  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
13	  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
14	  several places, none required: the paper DOI fields of OpenNeuro's metadata
15	  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
16	  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
17	  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
18	  citations. The builder reads DOIs, PubMed ids and Nature links from all of
19	  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
20	- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 41000 docs/protocol.md | tail -c +28900
```

```
variable used. State each check of the metadata against the data.
3. **One section per tested claim.** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +41000 docs/protocol.md; cat README.md | head -80; ls paper claims entries attempts questions papers docs docs/archives | head -150
```

```
verifier's reasons in its
own words, and what you changed in reply under `response`. An outcome the verifier disagrees
with is either changed, with the reason, or left with the disagreement
recorded.

After round 1 the revision may change outcomes, and round 2 reviews them.
From round 2 on, an outcome may not differ from the one the latest
verification round of that claim agreed with: `tools/entry.py check` fails
if it does. A verifier's result is recorded as it gave it; never change
`agrees` to get past this check. The final
revision corrects text and adds the outputs the verifier asked for. If it
finds that an outcome should change, it keeps the verified outcome and writes
the change under `proposed` on that outcome, with the analysis behind it in
the notebook. A third round then settles it: `verifier-3` reviews only the
proposed changes, and `author-revise-3` applies those it agreed with and
records the round. A change that needs an analysis not yet run waits for a
new attempt.

## Repeat attempts

[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/design.md | head -c 28000
```

```
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
   hypothesis on a dandiset starts from notebooks that already load the data
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; ls claims | grep -i camp; ls questions | grep -i camp; ls papers papers/datasets | head; cat papers/datasets/campbell-2023.yaml; ls -la entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml | head -150; ls papers/author-notes | grep camp
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for f in paper/*.txt; do echo "=== $f"; head -c 60000 "$f"; done | cut -c1-6000 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json,os,collections,re
q='{ snapshot(datasetId: "ds004595", tag: "1.0.0") { created description{Name ReferencesAndLinks HowToAcknowledge DatasetDOI} files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds004595"){snapshots{tag created}} }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
print(r.get('errors'))
s=r['data']['snapshot'];print(s['created'],s['description'],r['data']['dataset'])
F=s['files'];json.dump(F,open(os.environ['TMPDIR']+'/w/files.json','w'))
c=collections.Counter(re.sub(r'\d+','N',f['filename']) for f in F if not f['directory'])
for k,v in c.most_common(): print(v,k)
for f in F:
    if '/sub-' not in '/'+f['filename'] or 'sub-001/' in f['filename']: print(f['filename'],f['size'],f['annexed'],f['urls'][:1])
E
python3 -c "import requests,pandas,scipy" ; which uv python3; python3 -V; python3 $TMPDIR/w/ls.py
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests,pandas,scipy
ModuleNotFoundError: No module named 'requests'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
Python 3.13.18
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json,os,collections,re
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c 13500 | head -c 9500; cd $TMPDIR/w && uv venv -q -p 3.13 v && uv pip install -q -p v/bin/python requests numpy scipy pandas matplotlib fsspec aiohttp statsmodels h5py pypdf mne openpyxl 2>&1 | tail -3; v/bin/python -I ls.py
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; $TMPDIR/w/v/bin/python -I -c "
import pypdf,glob
for p in pypdf.PdfReader(glob.glob('paper/*.pdf')[0]).pages: print(p.extract_text())"; python3 tools/entry.py --help; ls schemas; head -60 papers/datasets/fouke-2025.yaml; which Rscript R octave; nproc; free -g|head -2
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f/tool-results/bbkgy0eqc.txt | grep -v 'https.*sub-0[^0]' | tail -c +5500 | cut -c1-420 | head -c 28000
```

```
ve to non-alcohol cues.

BONUS and IEV parameters by P3b amplitude split by group and cue type with significant paired comparison marked. The IEV of alcohol cues increases with P3b amplitude in hazardous drinkers relative to controls.

BONUS and IEV parameters by P3b amplitude split by group and cue type with significant paired comparison marked. The IEV of alcohol cues increases with P3b amplitude in hazardous drinkers relative to controls.

## Discussion

The present study is the first to show that hazardous drinkers demonstrate an alcohol cue-specific bias in the explore-exploit tradeoff. Hazardous drinkers explore alcohol cues more often than control participants and prefer to exploit familiar options when presented with novel non-alcohol cues. A preference for exploring novel alcohol cues in hazardous drinkers was also tied to the P3a. Critically, POMDP-derived val

In addition to enhanced P3b associations with the IEV of alcohol cues, hazardous drinkers also preferentially exploited familiar alternatives when presented with novel non-alcohol cues. These findings utilizing alcohol versus non-alcohol cues complicate prior research on addiction and the explore-exploit tradeoff which has typically indicated generalized reductions in adaptive exploratory decision-making in response 

The P3a is associated with processing novel stimuli and is thought to relate to dopaminergic frontocortical activation ( Polich, 2007 ; Huang et al., 2015 ; Bhakta et al., 2022 ). Present findings demonstrated that hazardous drinkers showed differential P3a amplitudes dependent on their selection of the novel or best alternative stimulus—P3a amplitude was higher when exploring alcohol cues and lower when choosing to 
2023-06-09T21:09:50.000Z {'Name': 'EEG: RL Task (3-Armed Bandit) with alcohol cues in hazardous drinkers and ctls', 'ReferencesAndLinks': ['pending'], 'HowToAcknowledge': None, 'DatasetDOI': 'doi:10.18112/openneuro.ds004595.v1.0.0'} {'snapshots': [{'tag': '1.0.0', 'created
[... 194 more lines not kept]
```

**Agent**

The snapshot holds the authors' code, including the R analysis and the POMDP, so I'm reading that next.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > get.py <<'E'
import json,sys,os,requests
F={f['filename']:f for f in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'files.json')))}
def get(n): 
    r=requests.get(F[n]['urls'][0]);r.raise_for_status();return r.content
if __name__=='__main__':
    for n in sys.argv[1:]:
        print('=====',n); print(get(n).decode('utf8','replace'))
E
v/bin/python -I - <<'E'
import json
for f in json.load(open('files.json')):
    if f['filename'].startswith('code') and 'itrl' not in f['filename']: print(f['filename'],f['size'])
E
v/bin/python get.py README dataset_description.json participants.json participants.tsv CHANGES sub-001/eeg/sub-001_task-ThreeArmedBandit_eeg.json sub-001/eeg/sub-001_task-ThreeArmedBandit_events.json; v/bin/python get.py sub-001/eeg/sub-001_task-ThreeArmedBandit_events.tsv | head -40
```

```
code/APPLE_GC_Bandit.m 13472
code/BANDIT_ICAs.xlsx 10291
code/BEH_EXPLAIN.m 2324
code/GC_Bandit_PE.m 1545
code/GC_Bandit_START_HERE.m 652
code/GC_Bandit_Step1_EEG_CLEANUP.m 24971
code/GC_Bandit_Step2_ERP_TF_Analyses.m 18632
code/GC_Bandit_Step3_Aggregate.m 22358
code/GC_Bandit_t2t.m 5953
code/GC_Chanlocs.mat 4812
code/participants_info.xlsx 12847
code/Model/AUD_allsubspomdpparamfit.csv 3998
code/Model/allsubsparams_aud.mat 3097
code/Model/hogeveen_fitmdp_aud_v2.m 2801
code/Model/mdpChoice_appx_ratio_v3_PDPorSER.m 27503
code/Model/mdpNovelty0_-5_150_3_2_0.900_5_2_0.mat 72862514
code/Model/model_dat_aud_bandit.csv 1281328
code/Model/noveltyMDPfloats_aud.m 6876
code/Model/novelty_choice_reclassify.m 3712
code/Analysis scripts in R/aud_bandit.Rmd 22228
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python get.py "code/Analysis scripts in R/aud_bandit.Rmd" | cut -c1-600 | head -c 29500
```

````
===== code/Analysis scripts in R/aud_bandit.Rmd
---
title: "AUD_Bandit_Neuropsychopharmacology_models"
author: "Jeremy Hogeveen"
date: "6/10/2022"
output: html_document
---

# Chunk #1: PREAMBLE
## * setting paths
## * loading R packages
## * creating some homemade plotting etc. functions

```{r preamble}
# misc backend stuff
if(!is.null(dev.list())) dev.off()
rm(list = ls())
cat("\014") 
options(buildtools.check = function(action) TRUE)
ptm <- proc.time()
[... 478 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python get.py "code/Analysis scripts in R/bandit_functions.R" "code/Analysis scripts in R/bandit_packages.R" code/Model/hogeveen_fitmdp_aud_v2.m code/Model/novelty_choice_reclassify.m| head -c 29500
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python get.py code/Model/noveltyMDPfloats_aud.m code/Model/mdpChoice_appx_ratio_v1_PDPorSER.m code/GC_Bandit_START_HERE.m code/GC_Bandit_Step1_EEG_CLEANUP.m| head -c 29500
```

```
===== code/Analysis scripts in R/bandit_functions.R
##### Random functions for later use ##### 
##### By: Jeremy Hogeveen ([removed: an e-mail address])
##### Date: February 12, 2018

##### Cohen's D from paired t-tests #####
paired_d <- function(x,y){
  x_col <- x
  y_col  <- y
  Difference <- (x_col - y_col)
  print(cohenD <- ( mean(x_col) - mean(y_col) ) / sd(Difference))
}

##### RBS-R factor solution functions ##### 
rbsr_STD = function(df) { #standard 6-factor solution via Bodfish et al., 2000
  df <- df %>%
    mutate(rbsSTD_SIB = rbsr_7 + rbsr_8 + rbsr_9 + rbsr_10 + rbsr_11 + rbsr_12 + rbsr_13 + rbsr_14) %>%
    mutate(rbsSTD_STB = rbsr_1 + rbsr_2 + rbsr_3 + rbsr_4 + rbsr_5 + rbsr_6) %>%
    mutate(rbsSTD_REB = rbsr_40 + rbsr_41 + rbsr_42 + rbsr_43) %>%
    mutate(rbsSTD_CB = rbsr_15 + rbsr_16 + rbsr_17 + rbsr_18 + rbsr_19 + rbsr_20 + rbsr_21 + rbsr_22) %>%
[... 502 more lines not kept]
```

```
===== code/Model/noveltyMDPfloats_aud.m
function [allp,chod,bawanv_act_chodbytrl,itrlcorr] = noveltyMDPfloats_aud(Qe,Qf,cho,tsn,picid,qsa,rew,audcdn,doplot)

if nargin <9, doplot = 0; end;

options = optimset('MaxFunEvals', 10000, 'TolFun', 0.00001,'MaxIter',10000);

np = 4;
allp = nan(10,np+2);

parfor m = 1:20,

    params = randn(1,4);
    test=fitnoveltymdp(params,Qe,Qf,cho,tsn,audcdn)
    disp(test)
    [mparams, lla, ef] = fminsearch(@(params) fitnoveltymdp(params,Qe,Qf,cho,tsn,audcdn),params, options);
    disp(params)
    disp([mparams,lla,ef])
    allp(m,:) = [mparams lla ef];
    
[... 249 more lines not kept]
```

**Agent**

The R code answers several questions the claims file left open, including factor coding, reference levels and contrasts. Next I'm reading the fitting driver, the EEG steps and the deposited tables.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python get.py code/Model/hogeveen_fitmdp_aud_v2.m code/Model/novelty_choice_reclassify.m code/BEH_EXPLAIN.m code/GC_Bandit_START_HERE.m code/GC_Bandit_PE.m stimuli/BANDIT_AUDGC.m "stimuli/support files/BANDIT_SETUP.m"
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python get.py code/GC_Bandit_Step1_EEG_CLEANUP.m | head -c 29000
```

```
===== code/Model/hogeveen_fitmdp_aud_v2.m
X = readtable('model_dat_aud_bandit.csv');

isub = unique(table2array(X(:,[1 19])),'rows');

subjid = table2array(X(:,1));

rp = [0.2 0.5 0.8];

fid = fopen('AUD_allsubspomdpparamfit.csv','w');

allsubsparams = nan(size(isub,1),10);

for s = 1:max(size(isub,1))
    
    clear picid; clear Q*;
    
    k = subjid==isub(s,1);
    tmptbl = X(k,:);
    
[... 569 more lines not kept]
```

```
===== code/GC_Bandit_Step1_EEG_CLEANUP.m
%Step 1: Pre-Process Data
% Get Subjects
sx = dir([sourcedir,'/EEG/*AUDRL_STATE.eeg']);
for sxi=1:length(sx)
    subjs(sxi)=str2num(sx(sxi).name(1:5));
end
clear sxi

for subji=1:length(subjs)  %:length(sx)
    subno=num2str(subjs(subji));
    clc; disp(['TRYING  Subj: ',subno])
    cd(rootdir);
    ref=0; % 1 for mastoids, 0 for average 
    if ~(exist([rootdir,'GC_BANDIT\derivatives\eegpreprocess\sub-',subno,'\eeg\sub-',num2str(subno),'_task-',Task,'_processed.set'])==2)
 
        % some info
        MastoidChannels = [10 21];
        EyeChannels = [5 27];
        
[... 487 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python get.py code/GC_Bandit_Step2_ERP_TF_Analyses.m code/APPLE_GC_Bandit.m| head -c 29500
```

```
===== code/GC_Bandit_Step2_ERP_TF_Analyses.m
%% Step 2

pngdir='Y:\EEG_Data\AUD_GrandChallenge\pngs\';

% Load your ICAs here:
[ICA_DAT,ICA_HDR,ICA_ALL]=xlsread([rootdir,'\GC_BANDIT\BANDIT_ICAs.xlsx']);  
dat=dat(:, [2,3,35,47]);
sx = dir([sourcedir,'/EEG/*GC_BANDIT.eeg']);
for sxi=1:length(sx)
    subjs(sxi)=str2num(sx(sxi).name(1:5));
end
clear sxi
RTmean=NaN(length(subjs),7);

for subji=1:length(subjs)
    
    sub_txt=num2str(subjs(subji));
    SubjID=subjs(subji);
    skip=0;
[... 639 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > look.py <<'E'
import io,pandas as pd,numpy as np,scipy.io as sio
from get import get
pd.set_option('display.width',250,'display.max_columns',60,'display.max_rows',200)
for n in ["code/Analysis scripts in R/megadf_long.csv","code/Model/AUD_allsubspomdpparamfit.csv","code/Model/model_dat_aud_bandit.csv"]:
    d=pd.read_csv(io.BytesIO(get(n)));print(n,d.shape);print(d.head(8).to_string());print(d.describe().T.to_string());print(d.dtypes.to_string())
for n in ["code/participants_info.xlsx","code/BANDIT_ICAs.xlsx"]:
    for k,d in pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None).items(): print(n,k,d.shape);print(d.to_string()[:7000])
m=sio.loadmat(io.BytesIO(get("code/Model/allsubsparams_aud.mat")));print({k:getattr(v,'shape',v) for k,v in m.items()})
x=get([f for f in __import__('get').F if 'pomdp_itrl' in f][0]);print([f for f in __import__('get').F if 'pomdp_itrl' in f][:70]);print(x[:800])
E
v/bin/python look.py
```

```
<persisted-output>
Output too large (34.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f/tool-results/b6oxxg95r.txt

Preview (first 2KB):
code/Analysis scripts in R/megadf_long.csv (110, 50)
     PID  IEV_model     BONUS   P3a_avg   P3b_avg   P3a_ins   P3b_ins  P3a_post  P3b_post      RewP  pexplore_inspostavg  pexploit_inspostavg stim_type  sex  age  ethnicity  race  BDI  years_edu   Grp  AUD.dx.past12  AUD.dx.lifetime  AUD.severity  AUDIT  AUDIT.change  pexplore_ins  pexploit_ins  pexplore_postins  pexploit_postins  IEV_chosen_postins  IEV_chosen_ins  modelfit  Tobacco  Psychoactive  alc_pref  pexplore_pre  pexploit_pre  pexplore_post_diff  pexplore_ins_diff  pexploit_post_diff  pexploit_ins_diff  fTheta_ALL_pre  fTheta_ALL_post  fTheta_post_contrast  P3b_alt_pre  P3b_alt_post  P3b_alt_contrast  Unnamed: 47  P3a_ins_nocontrast  P3a_pre_nocontrast
0  10600   0.273391  0.048620  0.474604 -0.027399  1.419366  0.248881 -0.470159  0.148888  1.583883             0.551020             0.163265       non    2   43          1     3   14         16  CTRL              2                2           NaN      1           NaN      0.520000      0.160000          0.583333          0.166667            0.524708        0.572200 -0.272499        0             0 -0.141892      0.360000      0.200000            0.223333           0.160000           -0.033333      -4.000000e-02        0.452839         0.948538              0.495699     4.598533      4.488072         -0.110460          NaN           -2.689206           -4.108572
...
</persisted-output>
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cut -c1-330 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f/tool-results/b6oxxg95r.txt | tail -n +11 | head -c 29500
```

```
count          mean        std           min           25%           50%           75%           max
PID                   110.0  10628.854545  17.267903  10600.000000  10613.250000  10629.000000  1.064375e+04  10659.000000
IEV_model             110.0      0.867996   0.401597     -0.083144      0.627508      0.832797  1.095373e+00      1.957630
BONUS                 110.0     -0.163370   0.448027     -3.797800     -0.299221     -0.097859  5.228000e-02      0.679881
P3a_avg               110.0      0.206375   1.749327     -2.574384     -0.957387      0.142680  1.204371e+00     12.098575
P3b_avg               110.0      0.008942   1.340493     -2.880773     -0.990632      0.033972  8.801919e-01      3.664259
P3a_ins               110.0      0.275627   1.897090     -4.085867     -0.916202     -0.042435  1.356847e+00      7.333587
P3b_ins               110.0     -0.209437   1.409823     -5.369285     -1.006318     -0.287351  6.555195e-01      2.920417
P3a_post              110.0      0.175227   1.935073     -5.193666     -0.989452      0.009369  9.872025e-01     12.098575
P3b_post              110.0     -0.027625   1.342820     -3.742422     -0.928559      0.004218  8.118145e-01      3.216392
RewP                  110.0      2.114652   1.171591     -0.839919      1.415660      2.134545  2.870509e+00      6.198489
pexplore_inspostavg   110.0      0.328785   0.145149      0.021277      0.224490      0.322365  4.182609e-01      0.660000
pexploit_inspostavg   110.0      0.410763   0.131425      0.106383      0.326531      0.408163  5.102041e-01      0.740000
sex                   110.0      1.581818   0.495518      1.000000      1.000000      2.000000  2.000000e+00      2.000000
age                   110.0     38.163636   9.968323     18.000000     30.000000     38.000000  4.700000e+01     55.000000
ethnicity             110.0      1.636364   0.483247      1.000000      1.000000      2.000000  2.000000e+00      2.000000
race                  110.0      3.200000   1.386700  
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python get.py code/GC_Bandit_Step3_Aggregate.m | head -c 24000; v/bin/python get.py code/GC_Bandit_t2t.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python get.py code/Model/mdpChoice_appx_ratio_v3_PDPorSER.m | head -c 29000
```

```
===== code/GC_Bandit_Step3_Aggregate.m
%%
set(0,'DefaultFigureColormap',jet()); % b/c we're not savages
% set directories
pngdir='Z:\EEG_Data\AUD_GrandChallenge\pngs\';
rootdir=('Z:\EEG_Data\AUD_GrandChallenge\');
cd([rootdir,'GC_BANDIT\derivatives\processed\']);
scriptdir = [rootdir,'GC_BANDIT\'];
pngdir='Z:\EEG_Data\AUD_GrandChallenge\pngs\';
Task = 'AUDBAN';
sx=dir('*task-AUDBAN_ERPs_TF.mat');

% -------  Preallocate matrices
MEGA_ID=NaN(1,length(sx));

MEGA_ERP{1}=NaN(length(sx),60,751,6);
MEGA_ERP{2}=NaN(length(sx),60,751,6);  
MEGA_ERP{3}=NaN(length(sx),60,751,6);  % Sx, elec, time, 6 cue conditions for bandit: [   ]

MEGA_POWER{1}=NaN(length(sx),3,50,751,6);
[... 707 more lines not kept]
```

```
===== code/Model/mdpChoice_appx_ratio_v3_PDPorSER.m
function [Qsa,Qtran] = mdpChoice_appx_ratio_v3_PDPorSER(S,R,cho,rew,picid,runstate,picklambda)

fitModel     = 0;
improveModel = 0;

[prm, ~] = estimateUtility(fitModel, improveModel,picklambda);

[Qsa, Qtran] = runNoveltyBlock(prm,S,R,cho,rew,picid,runstate);

%dq = Qtran(1:length(choices))-Qtran(length(choices)+1:2*length(choices));

%plotNovelty(rewards, choices, novelOption, Qsa, Qtran, prm);

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%%% setup test data and run several random versions to see if value
%%% estimates make sense
function [prm, utility] = estimateUtility(fitModel, improveModel,picklambda)

prm = defineParameters();
[... 992 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/campbell-2023; cat > entries/campbell-2023/rlmm.py <<'E'
"""Mixed models with one random intercept: REML, and the robust version of Koller (2016).

The paper (Methods, "Evaluating Assumptions of the General Linear Model") uses robust linear mixed
effects models "that down-weighted observations with excessively high residual values", citing
Koller (2016), the R package robustlmm. R is not available in this Python environment, so the
estimator is written here from that article:

- psi: the smoothed Huber function with k = 1.345 and s = 10, for residuals and random effects
  (the package's default, a standard choice, as the paper and its code name none);
- scales: Design Adaptive Scale estimates with the squared weights of Huber's Proposal 2, the tau
  of each residual and random effect found by quadrature (the package's method "DAStau"). The
  tuning constant of the scale weights is k_sigma. robustlmm 3.x uses 2.28 by default and earlier
  versions 1.345; both are run in the notebook;
- standard errors: from the linear approximation of the estimates.

p-values follow the authors' deposited code (code/Analysis scripts in R/bandit_functions.R,
pvalue.rlmerMod): the robust t with the Satterthwaite degrees of freedom of the matching
non-robust REML model. Contrasts follow emmeans on a robust model: a normal distribution.
"""
import numpy as np
from scipy import optimize, stats

_gh_x, _gh_w = np.polynomial.hermite_e.hermegauss(60)
_gh_w = _gh_w / _gh_w.sum()
_fine = np.linspace(-10, 10, 20001)
_pdf = stats.norm.pdf(_fine) * (_fine[1] - _fine[0])


class SmoothHuber:
    def __init__(self, k=1.345, s=10.0):
        self.k, self.s = k, s
        a = s ** (1 / (s + 1))
        self.c = k - a ** (-s)
        self.d = self.c - a

    def psi(self, x):
        ax = np.abs(x)
        tail = self.k - 1 / np.maximum(ax - self.d, 1e-9) ** self.s
        return np.where(ax <= self.c, x, np.sign(x) * tail)

    def dpsi(self, x):
        ax = np.abs(x)
        return np.where(ax <= self.c, 1.0, self.s / np.maximum(ax - self.d, 1e-9) ** (self.s + 1))

    def w(self, x):
        x = np.asarray(x, float)
        small = np.abs(x) <= self.c
        return np.where(small, 1.0, self.psi(x) / np.where(small, 1.0, x))


def _tau(a, s, wsig, kappa, psi_scaled):
    """tau solving E[w(r/tau) ((r/tau)^2 - kappa)] = 0 for r = u - a psi(u)/E[psi'] + s v."""
    u, v = np.meshgrid(_gh_x, _gh_x, indexing="ij")
    ww = np.outer(_gh_w, _gh_w).ravel()
    u, v = u.ravel(), v.ravel()
    out = np.empty(len(a))
    cache = {}
    for i, (ai, si) in enumerate(zip(np.round(a, 6), np.round(s, 6))):
        if (ai, si) not in cache:
            r = u - ai * psi_scaled(u) + si * v
            t2 = np.sum(ww * r ** 2)
            for _ in range(200):
                w = wsig(r / np.sqrt(t2))
                new = np.sum(ww * w * r ** 2) / (kappa * np.sum(ww * w))
                if abs(new - t2) < 1e-10:
                    break
                t2 = new
            cache[(ai, si)] = np.sqrt(t2)
        out[i] = cache[(ai, si)]
    return out


def _reml_dev(par, y, X, Z, n_g):
    """REML deviance as a function of (theta = sd ratio, log sigma)."""
    theta, ls = par
    V = np.eye(len(y)) + theta ** 2 * (Z @ Z.T)
    L = np.linalg.cholesky(V)
    Xs, ys = np.linalg.solve(L, X), np.linalg.solve(L, y)
    XtX = Xs.T @ Xs
    b = np.linalg.solve(XtX, Xs.T @ ys)
    rss = np.sum((ys - Xs @ b) ** 2)
    n, p = X.shape
    return (2 * np.log(np.diag(L)).sum() + np.linalg.slogdet(XtX)[1] + rss / np.exp(2 * ls)
            + (n - p) * 2 * ls), b, XtX, rss


def reml(y, X, groups):
    """REML fit of y = X beta + (1 | groups), with Satterthwaite degrees of freedom."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    Z = (np.asarray(groups)[:, None] == np.unique(groups)[None, :]).astype(float)
    n, p = X.shape

    def prof(theta):
        _, _, _, rss = _reml_dev((theta, 0.0), y, X, Z, None)
        return _reml_dev((theta, 0.5 * np.log(rss / (n - p))), y, X, Z, None)[0]
    grid = np.concatenate([[0], np.geomspace(0.01, 20, 60)])
    vals = [prof(t) for t in grid]
    i = int(np.argmin(vals))
    theta = 0.0
    if i > 0:
        lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
        theta = optimize.minimize_scalar(prof, bounds=(lo, hi), method="bounded",
                                         options=dict(xatol=1e-7)).x
    _, beta, XtX, rss = _reml_dev((theta, 0.0), y, X, Z, None)
    s2 = rss / (n - p)

    def vc(vb, ve):
        V = ve * np.eye(n) + vb * (Z @ Z.T)
        return np.linalg.inv(X.T @ np.linalg.solve(V, X))

    cov = vc(theta ** 2 * s2, s2)
    if theta < 1e-3:  # singular fit: only the residual variance is estimated
        df = np.full(p, float(n - p))
    else:
        th = np.array([theta ** 2 * s2, s2])

        def info():  # expected information of the two variances under REML
            V = th[1] * np.eye(n) + th[0] * (Z @ Z.T)
            Vi = np.linalg.inv(V)
            P = Vi - Vi @ X @ cov @ X.T @ Vi
            G = [Z @ Z.T, np.eye(n)]
            return np.array([[0.5 * np.trace(P @ a @ P @ b) for b in G] for a in G])
        A = np.linalg.inv(info())
        h = 1e-4 * th
        g = np.array([(np.diag(vc(th[0] + h[0], th[1])) - np.diag(vc(th[0] - h[0], th[1]))) / (2 * h[0]),
                      (np.diag(vc(th[0], th[1] + h[1])) - np.diag(vc(th[0], th[1] - h[1]))) / (2 * h[1])])
        df = 2 * np.diag(cov) ** 2 / np.einsum("ij,ik,kj->j", g, A, g)
    return dict(beta=beta, cov=cov, theta=theta, sigma=np.sqrt(s2), df=df)


def rlmer(y, X, groups, k_sigma=2.28, k=1.345, max_iter=1000, tol=1e-7):
    """Robust fit of y = X beta + (1 | groups). Returns estimates, covariance, df and weights."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    Z = (np.asarray(groups)[:, None] == np.unique(groups)[None, :]).astype(float)
    n, p = X.shape
    q = Z.shape[1]
    f, fs = SmoothHuber(k), SmoothHuber(k_sigma)
    lam = np.sum(_pdf * f.dpsi(_fine))
    c = np.sum(_pdf * f.psi(_fine) ** 2) / lam ** 2

    def wsig(x):
        return fs.w(x) ** 2
    kappa = np.sum(_pdf * wsig(_fine) * _fine ** 2) / np.sum(_pdf * wsig(_fine))

    def psi_scaled(u):
        return f.psi(u) / lam
    init = reml(y, X, groups)
    theta, sigma, beta = max(init["theta"], 0.0), init["sigma"], init["beta"].copy()
    if theta < 1e-3:
        theta = 0.3  # the robust fit may find a variance where REML finds none
    b = np.zeros(q)

    def linear(theta):
        W = np.hstack([X, theta * Z])
        G = W.T @ W
        G[np.arange(p, p + q), np.arange(p, p + q)] += 1.0
        return W, np.linalg.inv(G)

    def taus(theta):
        W, M = linear(theta)
        A = W @ M @ W.T
        B = W @ M[:, p:]
        a = np.diag(A)
        s2 = c * (np.sum(A ** 2, 1) - a ** 2) + c * np.sum(B ** 2, 1)
        te = _tau(a, np.sqrt(s2), wsig, kappa, psi_scaled)
        Mb = M[p:, p:]
        K = M[p:] @ W.T
        ab = np.diag(Mb)
        s2b = c * (np.sum(Mb ** 2, 1) - ab ** 2) + c * np.sum(K ** 2, 1)
        return te, _tau(ab, np.sqrt(s2b), wsig, kappa, psi_scaled)

    converged = False
    te, tb = taus(theta)
    for it in range(max_iter):
        old = np.concatenate([beta, [sigma, theta]])
        W = np.hstack([X, theta * Z])
        for _ in range(100):
            e = y - W @ np.concatenate([beta, b])
            we, wb = f.w(e / sigma), f.w(b / sigma)
            G = (W * we[:, None]).T @ W
            G[np.arange(p, p + q), np.arange(p, p + q)] += wb
            sol = np.linalg.solve(G, W.T @ (we * y))
            step = np.max(np.abs(sol - np.concatenate([beta, b])))
            beta, b = sol[:p], sol[p:]
            if step < 1e-10:
                break
        e = y - W @ np.concatenate([beta, b])
        ws = wsig(e / (te * sigma))
        sigma = np.sqrt(np.sum(ws * e ** 2) / (kappa * np.sum(te ** 2 * ws)))
        if theta > 0:
            wsb = wsig(b / (tb * sigma))
            theta *= np.sqrt(np.sum(wsb * b ** 2) / (kappa * sigma ** 2 * np.sum(tb ** 2 * wsb)))
            if theta < 1e-3:
                theta = 0.0
            te, tb = taus(theta)
        if np.max(np.abs(np.concatenate([beta, [sigma, theta]]) - old)) < tol:
            converged = True
            break
    W, M = linear(theta)
    Mx = M[:p]
    cov = sigma ** 2 * c * (Mx @ W.T @ W @ Mx.T + Mx[:, p:] @ Mx[:, p:].T)
    return dict(beta=beta, cov=cov, theta=theta, sigma=sigma, df=init["df"], we=we, wb=wb,
                converged=converged, n_iter=it + 1)


def design(alc, hd, cov=None, ref_hd=False):
    """Treatment-coded design of stim_type * Grp (* covariate), as in the authors' R code.

    R orders levels alphabetically, so alcohol ("alc") is the reference cue throughout. Controls
    are the reference group in chunks 1 to 3 of aud_bandit.Rmd, and hazardous drinkers from chunk 4
    on (relevel). Columns: 1, non, grp, non:grp and, with a covariate, the same four times it.
    """
    non = 1.0 - np.asarray(alc, float)
    g = np.asarray(hd, float)
    g = 1 - g if ref_hd else g
    D = np.column_stack([np.ones_like(g), non, g, non * g])
    if cov is not None:
        D = np.hstack([D, D * np.asarray(cov, float)[:, None]])
    return D


def cell(alc, hd, slope=False, three=False, ref_hd=False):
    """The row of the design for one cell (its mean, or its covariate slope)."""
    r = design([alc], [hd], None, ref_hd)[0]
    if not three:
        return r
    return np.concatenate([np.zeros(4), r]) if slope else np.concatenate([r, np.zeros(4)])


def contrast(fit, L):
    """Estimate, SE and two-sided normal p of the contrast L beta (emmeans on a robust model)."""
    est = float(L @ fit["beta"])
    se = float(np.sqrt(L @ fit["cov"] @ L))
    return est, se, float(2 * stats.norm.sf(abs(est / se)))


def bh2(p1, p2):
    """Benjamini-Hochberg adjusted p-values of two tests."""
    lo, hi = min(p1, p2), max(p1, p2)
    a_lo = min(2 * lo, hi)
    return (a_lo, hi) if p1 <= p2 else (hi, a_lo)


def coef_table(fit):
    """Estimate, SE, t, Satterthwaite df, p by t (reading a) and by the normal (reading b)."""
    se = np.sqrt(np.diag(fit["cov"]))
    t = fit["beta"] / se
    return np.column_stack([fit["beta"], se, t, fit["df"], 2 * stats.t.sf(np.abs(t), fit["df"]),
                            2 * stats.norm.sf(np.abs(t))])
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,io;sys.path[:0]=['entries/campbell-2023',__import__('os').environ['TMPDIR']+'/w']
import pandas as pd,numpy as np,time
from get import get
from rlmm import *
d=pd.read_csv(io.BytesIO(get("code/Analysis scripts in R/megadf_long.csv")))
d.to_pickle('mega.pkl')
print(d[['PID','Grp']].drop_duplicates().Grp.value_counts())
print(sorted(set(d.PID)-set(range(0))))
d=d[~d.PID.isin([10612,10651])].copy()
print('n',d.PID.nunique(),d.isna().sum()[lambda s:s>0])
alc=(d.stim_type=='alc').values.astype(int);hd=(d.Grp=='AUD').values.astype(int)
print(d.groupby(['Grp','stim_type'])[['pexplore_postins','pexploit_postins','BONUS','IEV_model','P3a_ins','P3a_post','P3b_ins','P3b_post','pexplore_pre','pexplore_ins']].mean())
d['nb']=d.pexplore_postins-d.pexploit_postins
np.set_printoptions(precision=4,suppress=True,linewidth=160)
for ks in (2.28,1.345):
  for dv in ('nb','BONUS','IEV_model'):
    t=time.time();f=rlmer(d[dv].values,design(alc,hd),d.PID.values,ks)
    print(ks,dv,f['theta'],f['sigma'],f['converged'],f['n_iter'],round(time.time()-t,1));print(coef_table(f))
    for a in (1,0): print('ctl-hd',a,contrast(f,cell(a,0)-cell(a,1)))
  for dv,cv in (('nb','P3a_ins'),('nb','P3a_post'),('nb','P3b_ins'),('nb','P3b_post'),('BONUS','P3a_ins'),('BONUS','P3a_post'),('IEV_model','P3a_ins'),('IEV_model','P3a_post'),('IEV_model','P3b_ins'),('IEV_model','P3b_post')):
    f=rlmer(d[dv].values,design(alc,hd,d[cv].values,True),d.PID.values,ks)
    print(ks,dv,cv,f['theta'],f['converged']);print(coef_table(f)[4:])
    S=lambda a,h:cell(a,h,True,True,True)
    print(' alc-non HD',contrast(f,S(1,1)-S(0,1)),'CTL',contrast(f,S(1,0)-S(0,0)),'avg',contrast(f,(S(1,1)-S(0,1)+S(1,0)-S(0,0))/2),'HD-CTL alc',contrast(f,S(1,1)-S(1,0)))
E
cd $TMPDIR/w && v/bin/python t1.py; date -u
```

```
Grp
AUD     28
CTRL    27
Name: count, dtype: int64
[10600, 10601, 10602, 10603, 10604, 10605, 10606, 10607, 10608, 10609, 10610, 10611, 10612, 10613, 10614, 10615, 10618, 10619, 10620, 10621, 10622, 10623, 10624, 10625, 10626, 10627, 10628, 10629, 10630, 10631, 10632, 10633, 10634, 10635, 10636, 10637, 10638, 10639, 10640, 10642, 10643, 10644, 10645, 10646, 10647, 10648, 10649, 10650, 10651, 10652, 10653, 10656, 10657, 10658, 10659]
n 53 AUD.severity           58
AUDIT.change           52
Unnamed: 47           106
P3a_ins_nocontrast      4
P3a_pre_nocontrast      4
dtype: int64
                pexplore_postins  ...  pexplore_ins
Grp  stim_type                    ...              
AUD  alc                0.432090  ...      0.277328
     non                0.390531  ...      0.269411
CTRL alc                0.289691  ...      0.170244
     non                0.483303  ...      0.320400

[4 rows x 10 columns]
2.28 nb 1.1295061128725437 0.19278657006550515 True 18 0.1
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
rm -f $TMPDIR/w/mega.pkl; cat > $TMPDIR/w/t2.py <<'E'
import io,numpy as np,pandas as pd,itertools
from get import get
pd.set_option('display.width',220,'display.max_columns',40)
m=pd.read_csv(io.BytesIO(get("code/Analysis scripts in R/megadf_long.csv")));m=m[~m.PID.isin([10612,10651])]
t=pd.read_csv(io.BytesIO(get("code/Model/model_dat_aud_bandit.csv")))
print(t.groupby('PID').size().value_counts(), sorted(set(t.PID)-set(m.PID)))
print('resp',(t.chosen_ID==0).groupby(t.PID).mean().describe())
rows=[]
for pid,g in t[t.PID.isin(m.PID)].groupby('PID'):
    g=g.sort_values('Trial').reset_index(drop=True)
    ids=g[['stimA_ID','stimB_ID','stimC_ID']].values;p=g[['stimA_p','stimB_p','stimC_p']].values
    ch=g.chosen_ID.values
    ins=[i for i in range(1,len(g)) if (ids[i]!=ids[i-1]).any()]
    assert (np.array(ins)==np.where(g.novel_insertion==1)[0]).all(),pid
    for i in ins:
        k=np.where(ids[i]!=ids[i-1])[0];assert len(k)==1;k=k[0]
        fam=[j for j in range(3) if j!=k];pf=p[i][fam]
        for lag in (-1,0,1):
            j=i+lag
            if j>=len(g): continue
            c=ch[j]; same=(ids[j]==ids[i]).all()
            best=[ids[i][fam[q]] for q in range(2) if pf[q]==pf.max()]; worst=[ids[i][fam[q]] for q in range(2) if pf[q]==pf.min()]
            allb=ids[j][p[j]==p[j].max()]
            rows.append((pid,i,lag,ids[i][k]>=200,p[i][k],pf[0]==pf[1],c>0,c==ids[i][k],c in best,c in worst,c in allb,c>=200 if c else np.nan,c))
d=pd.DataFrame(rows,columns='PID ins lag alc pnov tie resp nov best worst allbest chalc chosen'.split())
print(d[d.lag==0].groupby('PID').alc.agg(['size','sum']).describe())
M=m.assign(alc=m.stim_type=='alc').set_index(['PID','alc'])
def cmp(name,s,col):
    a=pd.concat([s,M[col]],axis=1).dropna();e=(a.iloc[:,0]-a.iloc[:,1]).abs();print(f'{name:35s}{col:20s} r={a.corr().iloc[0,1]:.3f} meanabs={e.mean():.4f} exact={(e<1e-4).mean():.2f} n={len(a)}')
for lag,suf in ((0,'ins'),(1,'postins'),(-1,'pre')):
    x=d[d.lag==lag]
    for nm,y in (('all',x),('resp',x[x.resp]),('notie',x[~x.tie]),('resp notie',x[x.resp&~x.tie])):
        g=y.groupby(['PID','alc'])
        cmp(nm+' nov',g.nov.mean().rename('v'),'pexplore_'+suf)
        for b in('best','allbest','worst'): cmp(nm+' '+b,g[b].mean().rename('v'),'pexploit_'+suf)
x=d[(d.lag==1)&d.resp].merge(m[['PID','Grp']].drop_duplicates(),on='PID')
print(x.groupby(['Grp','alc'])[['nov','best','worst']].mean());print(m.groupby(['Grp','stim_type'])[['pexplore_postins','pexploit_postins']].mean())
a=d[(d.lag==1)&d.resp].groupby(['PID','alc']).nov.mean().unstack();b=M.pexplore_postins.unstack()
grp=m.drop_duplicates('PID').set_index('PID').Grp
z=pd.concat([a,b,grp],axis=1);print(z.round(3).to_string())
E
cd $TMPDIR/w; v/bin/python t2.py
```

```
350    58
Name: count, dtype: int64 [10612, 10616, 10617, 10641, 10651]
resp count    58.000000
mean      0.032512
std       0.033289
min       0.000000
25%       0.008571
50%       0.025714
75%       0.040000
max       0.182857
Name: chosen_ID, dtype: float64
       size   sum
count  53.0  53.0
mean   50.0  25.0
std     0.0   0.0
min    50.0  25.0
25%    50.0  25.0
50%    50.0  25.0
75%    50.0  25.0
max    50.0  25.0
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > e1.py <<'E'
import io,json,numpy as np,scipy.io as sio,pandas as pd,concurrent.futures as cf
from get import get,F
s='sub-001/eeg/sub-001_task-ThreeArmedBandit_'
m=sio.loadmat(io.BytesIO(get(s+'eeg.set')),struct_as_record=False,squeeze_me=True)
E=m.get('EEG',None)
if E is None: print(m.keys()); E=type('o',(),m)
for k in ('nbchan','pnts','trials','srate','data','datfile','ref','xmin','xmax'): print(k,getattr(E,k,None))
print([c.labels for c in E.chanlocs]);print(vars(E.event[3]) if hasattr(E.event[3],'__dict__') else E.event[3]);print(len(E.event))
print(get(s+'channels.tsv').decode()[:3500]);print(get(s+'electrodes.tsv').decode()[:300]);print(get(s+'coordsystem.json').decode()[:600])
subs=sorted({f.split('/')[0] for f in F if f.startswith('sub-')})
def ch(u):
    d=pd.read_csv(io.BytesIO(get(f'{u}/eeg/{u}_task-ThreeArmedBandit_channels.tsv')),sep='\t');ev=pd.read_csv(io.BytesIO(get(f'{u}/eeg/{u}_task-ThreeArmedBandit_events.tsv')),sep='\t')
    j=json.loads(get(f'{u}/eeg/{u}_task-ThreeArmedBandit_eeg.json'))
    cue=ev.value.astype(str).str.match(r'S10[1-6]$').sum()
    return u,len(d),d.columns.tolist(),d[d.get('status',pd.Series(['good']*len(d)))!='good'].iloc[:,0].tolist(),cue,len(ev),j['RecordingDuration'],j['SamplingFrequency'],F[f'{u}/eeg/{u}_task-ThreeArmedBandit_eeg.fdt']['size'],tuple(d.iloc[:,0])
with cf.ThreadPoolExecutor(16) as ex: R=list(ex.map(ch,subs))
print(len({r[-1] for r in R}))
for r in R: print(r[0],r[1],r[2] if r[0]=='sub-001' else '',r[3],*r[4:-1],round(r[8]/4/r[7]/r[6],3))
print(sum(r[8] for r in R)/1e9)
E
v/bin/python e1.py
```

```
nbchan 66
pnts 706200
trials 1
srate 500
data sub-001_task-ThreeArmedBandit_eeg.fdt
datfile sub-001_task-ThreeArmedBandit_eeg.fdt
ref common
xmin 0
xmax 1412.398
['Fp1', 'Fz', 'F3', 'F7', 'Below Eye', 'FC5', 'FC1', 'C3', 'T7', 'Left Mastoid', 'CP5', 'CP1', 'Pz', 'P3', 'P7', 'O1', 'Oz', 'O2', 'P4', 'P8', 'Right Mastoid', 'CP6', 'CP2', 'Cz', 'C4', 'T8', 'Above Eye', 'FC6', 'FC2', 'F4', 'F8', 'Fp2', 'AF7', 'AF3', 'AFz', 'F1', 'F5', 'FT7', 'FC3', 'FCz', 'C1', 'C5', 'TP7', 'CP3', 'P1', 'P5', 'PO7', 'PO3', 'POz', 'PO4', 'PO8', 'P6', 'P2', 'CP4', 'TP8', 'C6', 'C2', 'FC4', 'FT8', 'F6', 'F2', 'AF4', 'AF8', 'Empty', 'EKG', 'AudioOutput']
{'_fieldnames': ['latency', 'duration', 'channel', 'bvtime', 'bvmknum', 'visible', 'type', 'code', 'urevent'], 'latency': 119493, 'duration': 1, 'channel': 0, 'bvtime': array([], dtype=uint8), 'bvmknum': 4, 'visible': array([], dtype='<U1'), 'type': 'S 99', 'code': 'Stimulus', 'urevent': 4}
1401
name	type	units
Fp1	n/a	n/a
Fz	n/a	n/a
F3	n/a	n/a
F7	n/a	n/a
Below Eye	n/a	n/a
FC5	n/a	n/a
FC1	n/a	n/a
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t3.py <<'E'
import io,time,numpy as np,pandas as pd,scipy.io as sio
from scipy.optimize import minimize
from get import get
t0=time.time()
mm=sio.loadmat(io.BytesIO(get("code/Model/mdpNovelty0_-5_150_3_2_0.900_5_2_0.mat")),variable_names=['betav']);bv=mm['betav'].ravel();print(bv.shape,time.time()-t0)
PAIRS=[(i,j) for i in range(6) for j in range(i+1,6)]
keep=[1,4,5,8,9,10]  # non-zero columns of the 12-column basis
B=[bv[1+144*k:1+144*(k+1)].reshape(12,12)[np.ix_(keep,keep)] for k in range(15)]
def basis(x,hi):
    u=x/hi; ok=((u>=0)&(u<1)).astype(float)
    return np.stack([ok,ok*(1-u),ok*u,ok*(1-u)**2,ok*2*u*(1-u),ok*u**2],-1)
def util(P,N):
    X=[basis(P[...,i],1.) for i in range(3)]+[basis(N[...,i],150.) for i in range(3)]
    out=np.full(P.shape[:-1],bv[0])
    for (i,j),b in zip(PAIRS,B): out=out+np.einsum('...a,ab,...b->...',X[i],b,X[j])
    return out
def pomdp(cho,rew,pic,lam=.9,ps=.05):
    n=len(cho);R=np.zeros((n,3));N=np.zeros((n,3));r=np.ones(3);c=np.full(3,2.)
    for t in range(n):
        r[pic[t]]=1;c[pic[t]]=2
        R[t],N[t]=r,c
        r[cho[t]]+=rew[t];c[cho[t]]+=1
    rp=R/N;fev=np.zeros((n,3))
    for a in range(3):
        for w in (0,1):
            r1,n1=R.copy(),N.copy();r1[:,a]+=w;n1[:,a]+=1
            pw=rp[:,a] if w else 1-rp[:,a]
            fev[:,a]+=pw*(1-ps)*util(r1/n1,n1)
            for s in range(3):
                r2,n2=r1.copy(),n1.copy();r2[:,s]=1;n2[:,s]=2
                fev[:,a]+=pw*ps/3*util(r2/n2,n2)
    return rp,lam*fev
def fit(iev,bon,cho,alc,joint=True):
    E=(iev-.5)/iev.std(ddof=1);Q=bon/bon.std(ddof=1)
    F=np.stack([E*(1-alc),Q*(1-alc),E*alc,Q*alc],-1);i=np.arange(len(cho))
    def f(b):
        v=F@b;v-=v.max(1,keepdims=True);p=np.exp(v);z=p.sum(1);p/=z[:,None]
        return -(v[i,cho]-np.log(z)).sum(), -(F[i,cho]-(p[...,None]*F).sum(1)).sum(0)
    o=minimize(f,np.zeros(4),jac=True,method='BFGS',options=dict(gtol=1e-6));return o.x,o.fun,F
T=pd.read_csv(io.BytesIO(get("code/Model/model_dat_aud_bandit.csv")))
dep=pd.read_csv(io.BytesIO(get("code/Model/AUD_allsubspomdpparamfit.csv")),header=None)
m=pd.read_csv(io.BytesIO(get("code/Analysis scripts in R/megadf_long.csv")));M=m[~m.PID.isin([10612,10651])]
rows=[];beh=[]
for pid,g in T[T.PID.isin(M.PID)].groupby('PID'):
    g=g[g.chosen_ID!=0].sort_values('Trial');ids=g[['stimA_ID','stimB_ID','stimC_ID']].values
    cho=(ids==g.chosen_ID.values[:,None]).argmax(1);assert (ids==g.chosen_ID.values[:,None]).sum(1).min()==1
    pic=ids!=np.roll(ids,1,0);alc=g[['stimA_cdn','stimB_cdn','stimC_cdn']].values;rew=g.chosen_fb.values
    iev,fev=pomdp(cho,rew,pic);bon=fev-fev.mean(1,keepdims=True)
    err=np.nan
    if pid in (10600,10628,10659):
        z=np.loadtxt(io.BytesIO(get(f"code/Model/{pid}_aud_pomdp_itrl_values.txt")));print(pid,z.shape,len(g),'Q',np.abs(z[:len(g),1:4]-iev-fev).max(),'I',np.abs(z[:len(g),5:8]-iev).max(),'F',np.abs(z[:len(g),13:16]-fev).max())
    b,ll,F=fit(iev,bon,cho,alc)
    Q=iev+fev
    # reclassify
    nov=-1;bwn=np.full((len(g),3),-1)
    for t in range(len(g)):
        if pic[t].sum()==1: nov=int(np.where(pic[t])[0][0]);
        if nov>=0:
            f=[k for k in range(3) if k!=nov];f=sorted(f,key=lambda k:-Q[t,k]);bwn[t]=[f[0],f[1],nov]
    drop=np.where(pic.any(1))[0];tsn=np.zeros(len(g),int);last=0
    for t in range(len(g)):
        if t in set(drop): last=t
        tsn[t]=t-last
    # code: tsn at the boundary belongs to the next block except the last trial
    def icorr(bb):
        p=np.exp(F@bb if bb.shape==(4,) else 0);p=p/p.sum(1,keepdims=True)
        A=[];C=[]
        for k in range(21):
            s=(tsn==k)&(bwn[:,0]>=0)
            if s.any(): A+=list(np.take_along_axis(p[s],bwn[s],1).mean(0));C+=list((cho[s][:,None]==bwn[s]).mean(0))
        return np.corrcoef(A,C)[0,1]
    E=(iev-.5)/iev.std(ddof=1);QQ=bon/bon.std(ddof=1)
    F0=F;c_ok=icorr(b)
    F=np.stack([E,QQ,E*0,QQ*0],-1);c_bug=icorr(b);F=F0
    dd=dep[dep[0]==pid].iloc[0]
    rows.append([pid,*b,ll,c_ok,c_bug,*dd[2:7],dd[9 if len(dd)>9 else 8]])
    # best by Q on postinsertion
    ts=g.Trial.values;n_ins=g.novel_insertion.values
    G=T[T.PID==pid].sort_values('Trial');ins=G.Trial.values[G.novel_insertion.values==1]
    for i in ins:
        k=np.where(ts==i+1)[0]
        al=G.set_index('Trial').nov_cdn[i]
        if len(k): k=k[0];beh.append((pid,al,cho[k]==bwn[k,2],cho[k]==bwn[k,0],cho[k]==bwn[k,1]))
        k2=np.where(ts==i)[0]
r=pd.DataFrame(rows);print(r.head(6).round(4).to_string());print('coef max diff',np.abs(r.iloc[:,1:5].values-r.iloc[:,8:12].values).max(0),'ll',np.abs(r[5]-r[12]).max())
mf=M.drop_duplicates('PID').set_index('PID').modelfit
print('fit ok/bug',r[6].mean(),r[7].mean(),r[7].std(),mf.mean(),mf.std(),np.abs(r[7].values-mf.loc[r[0]].values).max())
b=pd.DataFrame(beh,columns=['PID','alc','nov','best','worst']);x=b.groupby(['PID','alc'])[['nov','best','worst']].mean()
X=M.assign(alc=(M.stim_type=='alc').astype(float)).set_index(['PID','alc']).join(x);print(X[['pexplore_postins','pexploit_postins','nov','best','worst']].corr().round(3));print((X.best-X.pexploit_postins).abs().describe())
print(time.time()-t0)
E
cd $TMPDIR/w; v/bin/python t3.py
```

```
Exit code 1
(2161,) 1.2823817729949951
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t3.py", line 41, in <module>
    dep=pd.read_csv(io.BytesIO(get("code/Model/AUD_allsubspomdpparamfit.csv")),header=None)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/io/parsers/readers.py", line 1876, in read_csv
    return _read(filepath_or_buffer, kwds)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/io/parsers/readers.py", line 431, in _read
    return parser.read(nrows)
           ~~~~~~~~~~~^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/io/parsers/readers.py", line 3071, in read
    ) = self._engine.read(  # type: ignore[attr-defined]
        ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        nrows
        ^^^^^
    )
    ^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/io/parsers/c_parser_wrapper.py", line 297, in read
    chunks = self._reader.read_low_memory(nrows)
  File "pandas/_libs/parsers.pyx", line 1041, in pandas._libs.parsers.TextReader.read_low_memory
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('t3.py').read()
s=s.replace('''dep=pd.read_csv(io.BytesIO(get("code/Model/AUD_allsubspomdpparamfit.csv")),header=None)''','''dep=pd.DataFrame(sio.loadmat(io.BytesIO(get("code/Model/allsubsparams_aud.mat")))["allsubsparams"]);print(dep.head(3))''')
s=s.replace("*dd[2:7],dd[9 if len(dd)>9 else 8]]","*dd[2:7],dd[9]]")
open('t3.py','w').write(s)
E
v/bin/python t3.py
```

```
(2161,) 0.9201831817626953
         0    1         2         3  ...           6    7     8         9
0  10600.0  0.0  0.273380  0.048641  ...  329.818158  1.0  0.05 -0.272482
1  10601.0  0.0  0.627563  0.042377  ...  320.685668  1.0  0.05  0.701208
2  10602.0  0.0  0.820323  0.053494  ...  318.675109  1.0  0.05  0.756603

[3 rows x 10 columns]
10600 (304, 16) 304 Q 4.999908043146206e-08 I 4.705882350464208e-09 F 4.999908043146206e-08
10628 (350, 16) 341 Q 4.9993446715745904e-08 I 4.705882350464208e-09 F 4.996473279561542e-08
10659 (350, 16) 333 Q 4.993685909226997e-08 I 4.8484848358398835e-09 F 4.998600378058882e-08
      0       1       2       3       4         5       6       7       8       9       10      11        12      13
0  10600  0.2734  0.0486 -0.0832  0.0403  329.8182  0.4426 -0.2769  0.2734  0.0486 -0.0832  0.0403  329.8182 -0.2725
1  10601  0.6276  0.0424  0.7203  0.0012  320.6857  0.6859  0.6979  0.6276  0.0424  0.7204  0.0012  320.6857  0.7012
2  10602  0.8203  0.0535  0.4456 -0.3252  318.6751  0.7139  0.7582  0.8203  0.0535  0.4456 -0.3253  318.6751  0.7566
3  10603  0.5207 -0.2416  0.8525 -0.1687  324.1586  0.8026  0.7448  0.5207 -0.2415  0.8525 -0.1687  324.1586  0.7474
4  10604  1.4220 -0.5849  0.8218 -0.2696  226.9931  0.9820  0.9831  1.4221 -0.5849  0.8218 -0.2696  226.9931  0.9823
5  10605  0.9897 -0.6415  0.8572 -0.3043  264.0215  0.9246  0.9128  0.9897 -0.6415  0.8572 -0.3043  264.0215  0.9268
coef max diff [3.29294743e-05 2.53520490e-05 3.49504180e-05 3.95332424e-05] ll 8.13167844171403e-08
fit ok/bug 0.7731976390178498 0.7369044804334888 0.26989014799326183 0.7353340665849057 0.26958323182924293 0.11573044336214544
                  pexplore_postins  pexploit_postins    nov   best  worst
[... 16 more lines not kept]
```

**Agent**

The POMDP port matches the deposited values to 5e-8, and the fitted coefficients match to 4e-5. Next I'm looking in the rest of the R functions for the `pexploit` rule and timing one EEG download.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python get.py "code/Analysis scripts in R/bandit_functions.R" | grep -n -A400 "Specific lineplots" | grep -n -v "theme\|element" | head -c 14000; v/bin/python get.py "code/Analysis scripts in R/bandit_functions.R" | grep -n -i "exploit\|best\|mahal\|robust" | head -40
```

```
1:511:##### Specific lineplots we are using for the AUD Bandit project #####
2:512-# novel choice by nominal probability
3:513-audBandit_main_novPlot <- function(df,title){
4:514-  # wrangling
5:515-  means <- df %>%
6:516-    filter(nov_stim_id!="NA") %>%
7:517-    group_by(trlsnov_abbrev,nov_stim_p) %>%
8:518-    summarise(N=n(),p_chosenovel=sum(chosenovel)/N) %>%
9:519-    select(-N) %>%
10:520-    melt(id.vars=c('trlsnov_abbrev','nov_stim_p'))
11:521-  sems <- df %>%
12:522-    filter(nov_stim_id!="NA") %>%
13:523-    group_by(trlsnov_abbrev,nov_stim_p) %>%
14:524-    summarise(N=n(),p_chosenovel=sd(chosenovel)/sqrt(N)) %>%
15:525-    select(-N) %>%
16:526-    melt(id.vars=c('trlsnov_abbrev','nov_stim_p'))
17:527-  # setting up error bars
18:528-  errorbars <- aes(ymax = means$value + sems$value,ymin=means$value - sems$value)
19:529-  # plotting
20:530-  ggplot(means, aes(x = trlsnov_abbrev, y = value, color = as.factor(nov_stim_p))) +
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t4.py <<'E'
import io,numpy as np,pandas as pd,itertools
from get import get
m=pd.read_csv(io.BytesIO(get("code/Analysis scripts in R/megadf_long.csv")));m=m[~m.PID.isin([10612,10651])]
t=pd.read_csv(io.BytesIO(get("code/Model/model_dat_aud_bandit.csv")))
D=[]
for pid,g in t[t.PID.isin(m.PID)].groupby('PID'):
    g=g.sort_values('Trial');ids=g[['stimA_ID','stimB_ID','stimC_ID']].values;p=g[['stimA_p','stimB_p','stimC_p']].values;c=g.chosen_ID.values;fb=g.chosen_fb.values;cd=g[['stimA_cdn','stimB_cdn','stimC_cdn']].values
    ns={};nr={}
    H=[]
    for j in range(350):
        H.append([(ns.get(i,0),nr.get(i,0)) for i in ids[j]])
        if c[j]: ns[c[j]]=ns.get(c[j],0)+1;nr[c[j]]=nr.get(c[j],0)+fb[j]
    for i in np.where(g.novel_insertion.values==1)[0]:
        for lag in (-1,0,1):
            j=i+lag
            if j>=350: continue
            k=int(np.where(ids[i]!=ids[i-1])[0][0]);f=[q for q in range(3) if q!=k]
            n=np.array([H[j][q][0] for q in range(3)]);r=np.array([H[j][q][1] for q in range(3)])
            q_=(r+1)/(n+2);raw=np.where(n>0,r/np.maximum(n,1),0)
            ci=np.where(ids[j]==c[j])[0];ci=int(ci[0]) if len(ci) else -9
            fam=ci in f
            other=[x for x in f if x!=ci]
            o=other[0] if fam else None
            D.append(dict(PID=pid,alc=bool(cd[i][k]),lag=lag,resp=ci>=0,tie=p[j][f[0]]==p[j][f[1]],nov=ci==k,
              p_ge=fam and p[j][ci]>=p[j][o],p_gt=fam and p[j][ci]>p[j][o],q_ge=fam and q_[ci]>=q_[o],q_gt=fam and q_[ci]>q_[o],
              r_ge=fam and raw[ci]>=raw[o],n_ge=fam and n[ci]>=n[o], pmax3=ci>=0 and p[j][ci]==p[j].max(),pmax3f=fam and p[j][ci]==p[j].max(), q3=ci>=0 and q_[ci]==q_.max(),q3f=fam and q_[ci]==q_.max(),
              p8=ci>=0 and p[j][ci]==.8, p8f=fam and p[j][ci]==.8, p5=fam and p[j][ci]>=.5, p_first=fam and (p[j][ci]>p[j][o] or (p[j][ci]==p[j][o] and ci<o)),p_last=fam and (p[j][ci]>p[j][o] or (p[j][ci]==p[j][o] and ci>o)),q_first=fam and (q_[ci]>q_[o] or (q_[ci]==q_[o] and ci<o)),
              pnovge=fam and p[j][ci]>=p[j][o] and p[j][ci]>=p[j][k]))
d=pd.DataFrame(D);M=m.assign(alc=m.stim_type=='alc').set_index(['PID','alc'])
res=[]
for lag,s in ((1,'postins'),(0,'ins'),(-1,'pre')):
  for nm,y in (('all',d[d.lag==lag]),('resp',d[(d.lag==lag)&d.resp]),('nt',d[(d.lag==lag)&d.resp&~d.tie])):
    G=y.groupby(['PID','alc'])
    for c in d.columns[5:]:
        v=G[c].mean();cn=G[c].sum()
        for tgt in ('pexploit_','pexplore_'):
            a=pd.concat([v,M[tgt+s]],axis=1);e=(a.iloc[:,0]-a.iloc[:,1]).abs();res.append((tgt+s,nm,c,(e<2e-4).mean(),e.mean(),a.corr().iloc[0,1]))
r=pd.DataFrame(res,columns='tgt den rule exact mae r'.split())
for k,g in r.groupby('tgt'): print(g.sort_values('mae').head(5).round(3).to_string())
# denominators of deposited pexplore
for pid in (10600,10601,10603): print(pid,M.loc[pid][['pexplore_postins','pexploit_postins']].values.round(4),d[(d.PID==pid)&(d.lag==1)].groupby('alc')[['nov','resp','p_ge','q_ge','p_gt','q_gt']].sum().values.tolist())
E
v/bin/python t4.py
cat > e2.py <<'E'
import time,requests,numpy as np;from get import F
t=time.time();r=requests.get(F['sub-001/eeg/sub-001_task-ThreeArmedBandit_eeg.fdt']['urls'][0]);x=np.frombuffer(r.content,'<f4').reshape(-1,66);print(time.time()-t,x.shape,x[5000:5005,:4],x[:, :63].std(0).round(1),np.abs(x[:,63]).max())
E
v/bin/python e2.py
```

```
tgt  den     rule  exact    mae      r
116  pexploit_ins  all     q_gt  0.104  0.059  0.851
128  pexploit_ins  all      q3f  0.066  0.062  0.849
140  pexploit_ins  all  q_first  0.094  0.067  0.847
124  pexploit_ins  all   pmax3f  0.113  0.067  0.782
142  pexploit_ins  all   pnovge  0.113  0.067  0.782
                 tgt   den     rule  exact    mae      r
8   pexploit_postins   all     q_gt  0.226  0.053  0.902
44  pexploit_postins  resp     q_gt  0.198  0.059  0.892
28  pexploit_postins   all  p_first  0.132  0.061  0.858
32  pexploit_postins   all  q_first  0.198  0.061  0.904
64  pexploit_postins  resp  p_first  0.104  0.063  0.846
              tgt  den     rule  exact    mae      r
228  pexploit_pre  all     n_ge  0.094  0.103  0.416
246  pexploit_pre  all   p_last  0.113  0.105  0.387
244  pexploit_pre  all  p_first  0.085  0.105  0.429
236  pexploit_pre  all      q3f  0.066  0.108  0.418
224  pexploit_pre  all     q_gt  0.113  0.108  0.486
              tgt   den  rule  exact    mae      r
109  pexplore_ins   all   nov  0.406  0.010  0.988
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > e3.py <<'E'
import io,numpy as np,pandas as pd,re,concurrent.futures as cf
from get import get,F
P=pd.read_csv(io.BytesIO(get('participants.tsv')),sep='\t').set_index('participant_id').Original_ID
T=pd.read_csv(io.BytesIO(get("code/Model/model_dat_aud_bandit.csv")))
ev=lambda u:pd.read_csv(io.BytesIO(get(f'{u}/eeg/{u}_task-ThreeArmedBandit_events.tsv')),sep='\t',dtype={'value':str})
x=ev('sub-026');print(x.head(24).to_string());print(x.value.value_counts().to_string());print(x.trial_type.value_counts())
LOC={101:'LRU',102:'LUR',103:'RLU',104:'RUL',105:'ULR',106:'URL'}
BTN={2:'R',3:'L',4:'U'}
def dec(e):
    out=[];v=e.value.tolist();o=e.onset.tolist();i=0
    while i<len(v):
        if not str(v[i]).startswith('S'): i+=1;continue
        a=int(v[i][1:])
        # partner at same time (ignoring R rows)
        j=i+1
        while j<len(v) and not str(v[j]).startswith('S'): j+=1
        if j<len(v) and abs(o[j]-o[i])<1e-6: out.append((o[i],a+16*int(v[j][1:])));i=j+1
        else: out.append((o[i],a));i+=1
    return pd.DataFrame(out,columns=['onset','code'])
def chk(u):
    e=ev(u); d=dec(e) if u in('sub-026','sub-027','sub-028') else pd.DataFrame(dict(onset=e.onset,code=[int(v[1:]) if v.startswith('S') else -1 for v in e.value]))
    g=T[T.PID==P[u]].sort_values('Trial');c=np.where(d.code.between(101,106))[0]
    o=d.onset.values;k=d.code.values
    r=dict(u=u,n=len(c),bad=0,mm=0,fb=0,nr=0)
    if len(c)!=350: r['codes']=d.code.value_counts().to_dict();return r
    rt=[]
    for q,(i,(_,w)) in enumerate(zip(c,g.iterrows())):
        resp,fb=k[i+1],k[i+2]
        if w.chosen_ID==0: r['nr']+=(resp!=99);continue
        if resp not in BTN: r['bad']+=1;continue
        s=LOC[k[i]].index(BTN[resp]);r['mm']+=w[['stimA_ID','stimB_ID','stimC_ID'][s]]!=w.chosen_ID;r['fb']+=(fb-200)!=w.chosen_fb;rt.append(o[i+1]-o[i])
    r['rt']=np.mean(rt);r['rtmin']=min(rt);r['rtmax']=max(rt);r['iti']=np.diff(o[c]).min();return r
with cf.ThreadPoolExecutor(12) as ex: print(pd.DataFrame(ex.map(chk,P.index)).round(3).to_string())
E
v/bin/python e3.py
```

```
onset  duration  sample    trial_type  response_time  stim_file     value
0     0.000       NaN     NaN        STATUS            NaN        NaN  boundary
1    92.686       NaN     NaN      Fixation            NaN        NaN      S  1
2    93.458       NaN     NaN        STATUS            NaN        NaN      S 10
3    93.458       NaN     NaN        STATUS            NaN        NaN      R  6
4    94.766       NaN     NaN   Left Button            NaN        NaN      S  3
5    95.000       NaN     NaN        STATUS            NaN        NaN      S  8
6    95.000       NaN     NaN        STATUS            NaN        NaN      R 12
7    96.058       NaN     NaN      Fixation            NaN        NaN      S  1
8    96.780       NaN     NaN        STATUS            NaN        NaN      S  9
9    96.780       NaN     NaN        STATUS            NaN        NaN      R  6
10   98.334       NaN     NaN   Left Button            NaN        NaN      S  3
11   98.334       NaN     NaN        STATUS            NaN        NaN      R  6
12   98.610       NaN     NaN        STATUS            NaN        NaN      S  7
13   98.610       NaN     NaN        STATUS            NaN        NaN      R 12
14   99.668       NaN     NaN      Fixation            NaN        NaN      S  1
15  100.520       NaN     NaN        STATUS            NaN        NaN      S  7
16  100.520       NaN     NaN        STATUS            NaN        NaN      R  6
17  100.964       NaN     NaN   Left Button            NaN        NaN      S  3
18  101.198       NaN     NaN        STATUS            NaN        NaN      S  9
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t5.py <<'E'
import io,numpy as np,pandas as pd,itertools
from get import get
m=pd.read_csv(io.BytesIO(get("code/Analysis scripts in R/megadf_long.csv")));m=m[~m.PID.isin([10612,10651])]
t=pd.read_csv(io.BytesIO(get("code/Model/model_dat_aud_bandit.csv")))
M=m.assign(alc=m.stim_type=='alc').set_index(['PID','alc'])
rows=[]
for pid,g in t[t.PID.isin(m.PID)].groupby('PID'):
    g=g.sort_values('Trial');ids=g[['stimA_ID','stimB_ID','stimC_ID']].values;p=g[['stimA_p','stimB_p','stimC_p']].values;c=g.chosen_ID.values;fb=g.chosen_fb.values;cd=g[['stimA_cdn','stimB_cdn','stimC_cdn']].values
    for i in np.where(g.novel_insertion.values==1)[0]:
        if i+1>=350: rows.append((pid,None));continue
        k=int(np.where(ids[i]!=ids[i-1])[0][0]);f=[q for q in range(3) if q!=k]
        def nr(q,j): s=c[:j]==ids[i][q];return s.sum(),fb[:j][s].sum()
        ci=np.where(ids[i+1]==c[i+1])[0];ci=int(ci[0]) if len(ci) else -9
        d=dict(PID=pid,alc=bool(cd[i][k]),nov=ci==k)
        for J in (i,i+1):
            a=np.array([nr(q,J) for q in range(3)]);n,r=a[:,0],a[:,1]
            for nm,v in dict(beta=(r+1)/(n+2),raw=r/np.maximum(n,1),wins=r,n=n,p=p[i],pq=p[i]+1e-3*(r+1)/(n+2),recent=np.array([max(np.where(c[:J]==ids[i][q])[0],default=-1) for q in range(3)])).items():
                b=max(f,key=lambda q:v[q]);mx=[q for q in f if v[q]==v[f].max()]
                d[f'{nm}{J-i}_1st']=ci==b; d[f'{nm}{J-i}_any']=ci in mx; d[f'{nm}{J-i}_strict']=ci in mx and len(mx)==1; d[f'{nm}{J-i}_last']=ci==mx[-1]; d[f'{nm}{J-i}_3']=ci in f and v[ci]==v.max(); d[f'{nm}{J-i}_3n']=ci>=0 and v[ci]==v.max()
        rows.append(d)
D=pd.DataFrame([r for r in rows if isinstance(r,dict)]);G=D.groupby(['PID','alc']).mean()
a=G.join(M.pexploit_postins);e={c:((a[c]-a.pexploit_postins).abs().mean(),((a[c]-a.pexploit_postins).abs()<1e-3).mean(),a[c].corr(a.pexploit_postins)) for c in G}
print(pd.DataFrame(e).T.sort_values(0).head(10).round(3))
print((m.pexplore_postins+m.pexploit_postins).describe())
E
v/bin/python t5.py
```

```
0      1      2
beta0_strict  0.051  0.217  0.896
beta0_1st     0.053  0.255  0.897
beta1_strict  0.053  0.226  0.902
beta0_last    0.054  0.179  0.898
pq0_strict    0.056  0.170  0.883
pq0_1st       0.056  0.198  0.885
raw1_strict   0.058  0.217  0.890
beta1_last    0.058  0.189  0.898
pq1_strict    0.059  0.142  0.883
pq1_1st       0.059  0.142  0.890
count    106.000000
mean       0.788939
std        0.099481
min        0.500000
25%        0.724783
50%        0.800000
75%        0.873641
max        0.960000
dtype: float64
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/campbell-2023/bandit.py <<'E'
"""Three-armed bandit with alcohol cues: OpenNeuro ds004595, snapshot 1.0.0 (openneuro:ds004595/1.0.0).

Loads the snapshot's files into memory from their pinned addresses, rebuilds the trials, the POMDP
of the paper and the P3 amplitudes. Where a parameter comes from is said beside it. "Code" is the
authors' own code, which the paper says is deposited with the data (folder code/ of the snapshot).
"""
import io
import json
import time
import urllib.request

import numpy as np
import pandas as pd
import scipy.io
from scipy import optimize, signal, stats

DATASET, TAG = "ds004595", "1.0.0"
QUERY = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
_files = {}


def _open(req, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def files():
    """The snapshot's files: name -> {size, id, url}; the url is pinned to the snapshot."""
    if not _files:
        req = urllib.request.Request("https://openneuro.org/crn/graphql",
                                     data=json.dumps({"query": QUERY}).encode(),
                                     headers={"Content-Type": "application/json"})
        for f in json.loads(_open(req))["data"]["snapshot"]["files"]:
            if f["urls"]:
                _files[f["filename"]] = dict(size=f["size"], id=f["id"], url=f["urls"][0])
    return _files


def get(name):
    return _open(files()[name]["url"].replace(" ", "%20"))


def table(name, **kw):
    b = io.BytesIO(get(name))
    return pd.read_excel(b, **kw) if name.endswith("xlsx") else pd.read_csv(b, **kw)


# ---------------------------------------------------------------------------- behaviour
# LOX_IDXs of code/BEH_EXPLAIN.m: the place (1 left, 2 right, 3 up) of stimuli A, B and C
PLACE = {101: "LRU", 102: "LUR", 103: "RLU", 104: "RUL", 105: "ULR", 106: "URL"}
BUTTON = {2: "R", 3: "L", 4: "U"}  # code/BEH_EXPLAIN.m
SPLIT_CODES = ("sub-026", "sub-027", "sub-028")  # wrongTriggerGroup of GC_Bandit_Step1_EEG_CLEANUP.m


def trial_events(sub, participants):
    """Cue onset (s), cue code, response code, response time and feedback code of the 350 trials."""
    e = table(f"{sub}/eeg/{sub}_task-ThreeArmedBandit_events.tsv", sep="\t", dtype={"value": str})
    rows = []
    v, o = e.value.astype(str).tolist(), e.onset.tolist()
    high = {}
    if sub in SPLIT_CODES:  # each code was split into S (low four bits) and R (high four bits)
        for vi, oi in zip(v, o):
            if vi.startswith("R"):
                high[round(oi, 4)] = int(vi[1:])
    for vi, oi in zip(v, o):
        if vi.startswith("S"):
            rows.append((oi, int(vi[1:]) + 16 * high.get(round(oi, 4), 0)))
    on, code = np.array([r[0] for r in rows]), np.array([r[1] for r in rows])
    c = np.where((code >= 101) & (code <= 106))[0]
    return pd.DataFrame(dict(onset=on[c], cue=code[c], resp=code[c + 1], rt=on[c + 1] - on[c],
                             fb=code[c + 2]))


def load_trials():
    """The deposited trial table (code/Model/model_dat_aud_bandit.csv), Trial counted from 0."""
    return table("code/Model/model_dat_aud_bandit.csv").sort_values(["PID", "Trial"])


def insertions(g):
    """One row per novel insertion and lag (-1 pre, 0 insertion, 1 post, up to 4) of a subject.

    nov: the inserted image was chosen. The best alternative is the familiar image with the highest
    reward probability and the worst the one with the lowest (Methods, Evaluating Assumptions of
    the General Linear Model). When both familiar images share a probability (tie), four readings
    of the claims file: a left out (NaN), b ranked by the reward rate observed so far (the mean of
    the Beta posterior, (rewards + 1)/(choices + 2), the IEV of the model; an exact tie counts
    half to each), c either is best, d either is both best and worst.
    e: always ranked by the model's action value, as code/Model/novelty_choice_reclassify.m does
    (filled in by add_q_rank).
    """
    ids = g[["stimA_ID", "stimB_ID", "stimC_ID"]].to_numpy()
    p = g[["stimA_p", "stimB_p", "stimC_p"]].to_numpy()
    ch, fb = g.chosen_ID.to_numpy(), g.chosen_fb.to_numpy()
    n = len(g)
    ins = np.where((ids[1:] != ids[:-1]).any(1))[0] + 1
    rows = []
    for i in ins:
        k = int(np.where(ids[i] != ids[i - 1])[0][0])
        f = [q for q in range(3) if q != k]
        tie = p[i][f[0]] == p[i][f[1]]
        for lag in range(-1, 5):
            j = i + lag
            if j >= n or (lag > 0 and (ids[j] != ids[i]).any()):
                continue
            c = ch[j]
            fam = [float(c == ids[i][q]) for q in f]
            r = dict(PID=g.PID.iloc[0], ins=i, trial=j, lag=lag, alc=int(ids[i][k] >= 200), tie=tie,
                     resp=c != 0, nov=float(c == ids[i][k]), chosen_alc=np.nan if c == 0 else int(c >= 200))
            if not tie:
                hi = 0 if p[i][f[0]] > p[i][f[1]] else 1
                for t in "abcd":
                    r["best_" + t], r["worst_" + t] = fam[hi], fam[1 - hi]
            else:
                rate = []
                for q in f:
                    s = ch[:j] == ids[i][q]
                    rate.append((fb[:j][s].sum() + 1) / (s.sum() + 2))
                r["best_a"] = r["worst_a"] = np.nan
                if rate[0] == rate[1]:
                    r["best_b"] = r["worst_b"] = sum(fam) / 2
                else:
                    hi = int(rate[1] > rate[0])
                    r["best_b"], r["worst_b"] = fam[hi], fam[1 - hi]
                r["best_c"], r["worst_c"] = sum(fam), 0.0
                r["best_d"] = r["worst_d"] = sum(fam)
            rows.append(r)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------- POMDP
# Port of code/Model/mdpChoice_appx_ratio_v3_PDPorSER.m as called by hogeveen_fitmdp_aud_v2.m:
# discount 0.9, novelty rate 0.05, prior one reward in two choices, the value function fitted by the
# authors (betav in mdpNovelty0_-5_150_3_2_0.900_5_2_0.mat) on second-order products of B-splines.
_PAIRS = [(i, j) for i in range(6) for j in range(i + 1, 6)]
_KEEP = [1, 4, 5, 8, 9, 10]  # the columns of the 12-column spline basis that are ever non-zero


def load_value_function():
    m = scipy.io.loadmat(io.BytesIO(get("code/Model/mdpNovelty0_-5_150_3_2_0.900_5_2_0.mat")),
                         variable_names=["betav"])
    b = m["betav"].ravel()
    return b[0], [b[1 + 144 * k:1 + 144 * (k + 1)].reshape(12, 12)[np.ix_(_KEEP, _KEEP)]
                  for k in range(15)]


def _basis(x, hi):
    u = x / hi
    ok = ((u >= 0) & (u < 1)).astype(float)
    return np.stack([ok, ok * (1 - u), ok * u, ok * (1 - u) ** 2, 2 * ok * u * (1 - u), ok * u ** 2], -1)


def _utility(vf, P, N):
    X = [_basis(P[..., i], 1.0) for i in range(3)] + [_basis(N[..., i], 150.0) for i in range(3)]
    out = np.full(P.shape[:-1], vf[0])
    for (i, j), b in zip(_PAIRS, vf[1]):
        out += np.einsum("...a,ab,...b->...", X[i], b, X[j])
    return out


def pomdp(vf, cho, rew, new, discount=0.9, novelty=0.05):
    """IEV and FEV of the three options on every trial."""
    n = len(cho)
    R, N = np.zeros((n, 3)), np.zeros((n, 3))
    r, c = np.ones(3), np.full(3, 2.0)
    for t in range(n):
        r[new[t]], c[new[t]] = 1, 2
        R[t], N[t] = r, c
        r[cho[t]] += rew[t]
        c[cho[t]] += 1
    iev, fev = R / N, np.zeros((n, 3))
    for a in range(3):
        for w in (0, 1):
            r1, n1 = R.copy(), N.copy()
            r1[:, a] += w
            n1[:, a] += 1
            pw = iev[:, a] if w else 1 - iev[:, a]
            fev[:, a] += pw * (1 - novelty) * _utility(vf, r1 / n1, n1)
            for s in range(3):
                r2, n2 = r1.copy(), n1.copy()
                r2[:, s], n2[:, s] = 1, 2
                fev[:, a] += pw * novelty / 3 * _utility(vf, r2 / n2, n2)
    return iev, discount * fev


def _softmax(v):
    v = np.exp(v - v.max(1, keepdims=True))
    return v / v.sum(1, keepdims=True)


def _mle(F, cho):
    i = np.arange(len(cho))

    def f(b):
        p = _softmax(F @ b)
        return -np.log(p[i, cho]).sum(), -(F[i, cho] - (p[..., None] * F).sum(1)).sum(0)
    o = optimize.minimize(f, np.zeros(F.shape[-1]), jac=True, method="BFGS", options=dict(gtol=1e-5))
    return o.x, o.fun, np.abs(o.jac).max() < 1e-3


def model_subject(vf, g):
    """Fit the weights of IEV and BONUS for non-alcohol and alcohol images (code/Model/
    noveltyMDPfloats_aud.m: softmax with unit inverse temperature, IEV less 0.5 and BONUS each
    divided by its SD over trials and options, trials without a response dropped). The likelihood
    is convex, so one start replaces the code's 20 random ones.

    Reading (a) joint: four weights in one fit, as the code does. Reading (b) separate: two weights
    fitted per cue type on the trials whose chosen image is of that type.
    """
    g = g[g.chosen_ID != 0]
    ids = g[["stimA_ID", "stimB_ID", "stimC_ID"]].to_numpy()
    cho = (ids == g.chosen_ID.to_numpy()[:, None]).argmax(1)
    new = ids != np.roll(ids, 1, 0)
    alc = g[["stimA_cdn", "stimB_cdn", "stimC_cdn"]].to_numpy()
    iev, fev = pomdp(vf, cho, g.chosen_fb.to_numpy(), new)
    bonus = fev - fev.mean(1, keepdims=True)
    E, B = (iev - 0.5) / iev.std(ddof=1), bonus / bonus.std(ddof=1)
    F = np.stack([E * (1 - alc), B * (1 - alc), E * alc, B * alc], -1)
    b, nll, ok = _mle(F, cho)
    sep, ok2 = [], True
    typ = alc[np.arange(len(cho)), cho]
    for a in (0, 1):
        s, _, o2 = _mle(np.stack([E, B], -1)[typ == a], cho[typ == a])
        sep += list(s)
        ok2 &= o2
    # best, worst and novel option of each trial, by action value (novelty_choice_reclassify.m)
    Q, nov = iev + fev, -1
    order = np.full((len(cho), 3), -1)
    for t in range(len(cho)):
        if new[t].sum() == 1:
            nov = int(np.where(new[t])[0][0])
        if nov >= 0:
            f = sorted((k for k in range(3) if k != nov), key=lambda k: -Q[t, k])
            order[t] = [f[0], f[1], nov]
    drop = np.where(new.any(1))[0]
    since = np.array([t - drop[drop <= t].max() for t in range(len(cho))])
    if drop[-1] == len(cho) - 1:  # the code keeps counting on the last trial
        since[-1] = since[-2] + 1

    def curves(p):
        A, C = [], []
        for k in range(21):
            s = (since == k) & (order[:, 0] >= 0)
            if s.any():
                A.append(np.take_along_axis(p[s], order[s], 1).mean(0))
                C.append((cho[s][:, None] == order[s]).mean(0))
        return np.array(A).ravel(), np.array(C).ravel()
    P = _softmax(F @ b)
    Pcode = _softmax(np.stack([E, B], -1) @ b[:2])  # evalfit() uses the non-alcohol weights for all
    onehot = np.eye(3)[cho]
    fitc = {}
    for nm, p in (("fitted", P), ("code", Pcode)):
        A, C = curves(p)
        fitc[f"a_pearson_{nm}"] = np.corrcoef(A, C)[0, 1]
        fitc[f"a_spearman_{nm}"] = stats.spearmanr(A, C)[0]
        fitc[f"b_pearson_{nm}"] = np.corrcoef(p.ravel(), onehot.ravel())[0, 1]
        fitc[f"b_spearman_{nm}"] = stats.spearmanr(p.ravel(), onehot.ravel())[0]
    return dict(joint=b, sep=np.array(sep), nll=nll, ok=ok, ok_sep=ok2, fit=fitc, n=len(cho), iev=iev, fev=fev,
                trials=g.Trial.to_numpy(), order=order, cho=cho)


def add_q_rank(ins, models):
    """Reading e: the best and worst familiar image by action value, on trials with a response."""
    out = {}
    for pid, m in models.items():
        for t, o, c in zip(m["trials"], m["order"], m["cho"]):
            out[(pid, t)] = (float(c == o[0]), float(c == o[1]))
    k = [out.get((a, b), (0.0, 0.0)) for a, b in zip(ins.PID, ins.trial)]
    ins["best_e"], ins["worst_e"] = np.array(k).T
    return ins


# ---------------------------------------------------------------------------- EEG
FS = 500
NOT_EEG = ["Empty", "EKG", "AudioOutput"]
EYES, MASTOIDS = ["Above Eye", "Below Eye"], ["Left Mastoid", "Right Mastoid"]
CPZ = (-32.9279, 0.0, 78.363)  # position given in GC_Bandit_Step1_EEG_CLEANUP.m
# channels the authors added by eye to the bad ones, by original id (code/APPLE_GC_Bandit.m);
# its channel 16 of the 60 is Oz in the order of the files without eye and mastoid channels
BY_EYE = {10615: ["O2"], 10624: ["O2"], 10625: ["O1", "Pz"], 10634: ["O1"], 10636: ["Pz"]}
WINDOWS = {"P3a": ("FCz", 350, 530), "P3b": ("POz", 230, 430)}  # Methods, EEG Data Preprocessing
BASELINES = {"200": -200, "500": -500}  # code: -200 to 0 ms; the epoch's whole pre-stimulus part


def _spline(pos_from, pos_to, m=4, terms=7):
    """Spherical spline interpolation matrix (Perrin et al. 1989), as EEGLAB's pop_interp uses."""
    a = pos_from / np.linalg.norm(pos_from, axis=1, keepdims=True)
    b = pos_to / np.linalg.norm(pos_to, axis=1, keepdims=True)
    n = np.arange(1, terms + 1)
    c = np.concatenate([[0], (2 * n + 1) / (n ** m * (n + 1) ** m)]) / (4 * np.pi)

    def g(x):
        return np.polynomial.legendre.legval(np.clip(x, -1, 1), c)
    k = len(a)
    G = np.zeros((k + 1, k + 1))
    G[:k, :k], G[:k, k], G[k, :k] = g(a @ a.T), 1, 1
    H = np.hstack([g(b @ a.T), np.ones((len(b), 1))])
    return (H @ np.linalg.pinv(G))[:, :k]


def _z(x):
    return (x - x.mean()) / x.std(ddof=1)


def process_eeg(sub, pid, onsets):
    """P3 amplitudes of the 350 trials of a subject, with the rejected channels and epochs.

    Methods, EEG Data Preprocessing and Analysis: band-pass 0.1 to 20 Hz, ICA to remove blinks,
    average reference, bad electrodes and epochs removed, epochs from -500 to 1000 ms, baseline
    correction. The paper rejected by eye and does not list what it removed. ASSUMPTION: automatic
    rules modelled on the authors' APPLE script stand in for that: channels with a z above 3 of
    the distance-corrected variance or above 5 of the kurtosis, with the channels the script adds
    by name, are interpolated; epochs with a z above 3 of deviation, variance or range are dropped
    (FASTER); components whose correlation with the vertical eye channel has a z above 3 are
    removed, or the most correlated one when none has. ICA (Picard, extended, orthogonal) starts
    from the identity, as EEGLAB's runica does, so nothing is random.
    """
    from picard import picard
    pre = f"{sub}/eeg/{sub}_task-ThreeArmedBandit_"
    ch = table(pre + "channels.tsv", sep="\t").name.tolist()
    el = table(pre + "electrodes.tsv", sep="\t").set_index("name")
    raw = np.frombuffer(get(pre + "eeg.fdt"), "<f4").reshape(-1, len(ch))
    lo, hi = max(int((onsets[0] - 10) * FS), 0), min(int((onsets[-1] + 10) * FS), len(raw))
    use = [i for i, c in enumerate(ch) if c not in NOT_EEG]
    names = [ch[i] for i in use]
    x = raw[lo:hi, use].T.astype(float)
    del raw
    x -= x.mean(1, keepdims=True)
    sos = signal.butter(2, [0.1, 20], "bandpass", fs=FS, output="sos")
    x = signal.sosfiltfilt(sos, x, axis=1)
    veog = x[names.index(EYES[0])] - x[names.index(EYES[1])]
    # recover the reference CPz, average reference, drop eyes and mastoids, average reference again
    x = np.vstack([x, np.zeros(x.shape[1])])
    names.append("CPz")
    x -= x.mean(0)
    k = [i for i, c in enumerate(names) if c not in EYES + MASTOIDS]
    x, names = x[k], [names[i] for i in k]
    x -= x.mean(0)
    pos = np.array([CPZ if c == "CPz" else [float(el.loc[c, a]) for a in "xyz"] for c in names])
    d = x[:, ::5]
    # bad channels, referenced to FCz
    ref = names.index("FCz")
    y = d - d[ref]
    other = [i for i in range(len(names)) if i != ref]
    u = pos / np.linalg.norm(pos, axis=1, keepdims=True)
    dist = np.arccos(np.clip(u[other] @ u[ref], -1, 1))
    lv = np.log(y[other].var(1))
    zv = _z(lv - np.polyval(np.polyfit(dist, lv, 2), dist))
    zk = _z(stats.kurtosis(y[other], axis=1))
    bad = sorted({names[other[i]] for i in np.where((np.abs(zv) > 3) | (zk > 5))[0]}
                 | set(BY_EYE.get(pid, [])))
    T = np.eye(len(names))
    if bad:
        b = [names.index(c) for c in bad]
        g = [i for i in range(len(names)) if i not in b]
        T[b] = 0
        T[np.ix_(b, g)] = _spline(pos[g], pos[b])
    T = T - T.mean(0)
    d = T @ d
    # epochs
    s0 = np.round(np.asarray(onsets) * FS).astype(int) - lo
    e5 = (s0 // 5)[:, None] + np.arange(-50, 100)
    ep = d[:, e5]  # channels, trials, samples
    m = ep.mean(2)
    crit = [np.abs(m - m.mean(1, keepdims=True)).mean(0), ep.var(2).mean(0), np.ptp(ep, axis=2).mean(0)]
    good = ~np.any([np.abs(_z(c)) > 3 for c in crit], axis=0)
    # ICA on the kept epochs, from -500 to 2000 ms
    seg = np.unique(((s0[good] // 5)[:, None] + np.arange(-50, 200)).ravel())
    seg = seg[seg < d.shape[1]]
    z = d[:, seg]
    z = z - z.mean(1, keepdims=True)
    rank = len(names) - 1 - len(bad)
    w, V = np.linalg.eigh(np.cov(z))
    w, V = w[::-1][:rank], V[:, ::-1][:, :rank]
    K = (V / np.sqrt(w)).T
    _, W, S = picard(K @ z, ortho=True, extended=True, whiten=False, centering=False,
                     w_init=np.eye(rank), max_iter=300, tol=1e-5)
    r = np.array([abs(np.corrcoef(s, veog[::5][seg])[0, 1]) for s in S])
    out = np.where(np.abs(_z(r)) > 3)[0]
    if len(out) == 0:
        out = np.array([r.argmax()])
    U = W @ K
    A = np.linalg.pinv(U)
    C = (np.eye(len(names)) - A[:, out] @ U[out]) @ T
    # amplitudes at 500 Hz
    res = pd.DataFrame(dict(PID=pid, trial=np.arange(len(s0)), good=good))
    tm = np.arange(-250, 501) * 2
    erp = {}
    for comp, (site, t1, t2) in WINDOWS.items():
        s = C[names.index(site)] @ x
        e = s[s0[:, None] + np.arange(-250, 501)]
        for bn, b0 in BASELINES.items():
            base = e[:, (tm >= b0) & (tm <= 0)].mean(1, keepdims=True)
            res[f"{comp}_{bn}"] = (e - base)[:, (tm >= t1) & (tm <= t2)].mean(1)
            if bn == "200":
                erp[comp] = (e - base).astype("f4")
    info = dict(PID=pid, bad=bad, n_bad_epochs=int((~good).sum()), n_ic=len(out), r_ic=float(r.max()))
    return res, info, erp


def _job(a):
    t = time.time()
    r = process_eeg(*a)
    r[1]["seconds"] = time.time() - t
    return r
E
cd $TMPDIR/w && uv pip install -q -p v/bin/python python-picard threadpoolctl && cat > e4.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/campbell-2023')
import bandit as B,time,resource,pandas as pd,numpy as np
from multiprocessing import Pool
P=B.table('participants.tsv',sep='\t')
m=B.table("code/Analysis scripts in R/megadf_long.csv")
sel=P.iloc[[0,14,25,40]]
if __name__=='__main__':
    J=[(a,b,B.trial_events(a,P).onset.values) for a,b in zip(sel.participant_id,sel.Original_ID)]
    print([len(j[2]) for j in J]);t=time.time()
    with Pool(4) as p: R=p.map(B._job,J,chunksize=1)
    print('t',time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    T=B.load_trials()
    for r,i,e in R:
        g=B.insertions(T[T.PID==i['PID']])[['ins','trial','lag','alc']];q=g.merge(r[r.good],on='trial').groupby(['alc','lag'])[['P3a_200','P3b_200']].mean()
        print(i);x=m[m.PID==i['PID']].set_index('stim_type')
        for a,s in((0,'non'),(1,'alc')):
            print(s,(q.loc[(a,1)]-q.loc[(a,-1)]).round(2).tolist(),(q.loc[(a,0)]-q.loc[(a,-1)]).round(2).tolist(),'dep post',x.loc[s,['P3a_post','P3b_post']].tolist(),'ins',x.loc[s,['P3a_ins','P3b_ins']].tolist(),'pre',q.loc[(a,-1),'P3a_200'].round(2),x.loc[s,'P3a_pre_nocontrast'])
E
v/bin/python e4.py; date -u
```

```
[350, 350, 350, 350]
t 21.549901723861694 1.243896
{'PID': 10600, 'bad': ['AF7', 'AF8'], 'n_bad_epochs': 11, 'n_ic': 1, 'r_ic': 0.7714805577345223, 'seconds': 21.429536819458008}
non [-0.1, -1.2] [0.69, -1.5] dep post [-0.47015859, 0.148887742] ins [1.419365892, 0.248880779] pre -3.27 -4.108571579
alc [-0.53, 5.56] [-0.05, 5.23] dep post [-0.004306173, 1.577779961] ins [0.551391373, 1.510867854] pre -3.39 -3.150344202
{'PID': 10615, 'bad': ['CP3', 'F6', 'O2', 'PO8'], 'n_bad_epochs': 7, 'n_ic': 1, 'r_ic': 0.9139640469492012, 'seconds': 16.117640733718872}
non [-0.49, -1.44] [0.55, -0.32] dep post [-1.664910772, 0.288805618] ins [-0.060163051, -0.251212268] pre -4.33 -4.285407116
alc [1.38, -2.58] [1.89, -3.09] dep post [2.095070665, -0.658312475] ins [3.850995031, -4.517188431] pre -5.69 -5.630808059
{'PID': 10628, 'bad': ['F5', 'Fp2'], 'n_bad_epochs': 8, 'n_ic': 1, 'r_ic': 0.9354066659991561, 'seconds': 16.241872310638428}
non [-1.57, -3.85] [0.96, -4.32] dep post [1.124184548, -1.313559399] ins [0.827805348, -1.006581565] pre -2.4 -2.944850472
alc [1.75, -0.41] [1.07, 1.21] dep post [0.989084676, -0.123639147] ins [-0.172636993, -0.532891226] pre -2.7 -2.402661239
{'PID': 10644, 'bad': [], 'n_bad_epochs': 16, 'n_ic': 1, 'r_ic': 0.8006091677811138, 'seconds': 17.29228138923645}
non [0.91, -0.21] [1.5, 1.6] dep post [-0.545471323, 1.903639189] ins [-0.208694882, 2.605257868] pre -2.21 -1.712327424
alc [-1.45, 0.52] [-2.29, -0.25] dep post [-0.702848383, 0.876832799] ins [-1.779958641, 0.004640832] pre -1.38 -2.682640861
Tue Dec 29 14:52:57 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/campbell-2023 && python3 - <<'E'
s=open('bandit.py').read()
s=s.replace('''    x = raw[lo:hi, use].T.astype(float)
    del raw
    x -= x.mean(1, keepdims=True)
    sos = signal.butter(2, [0.1, 20], "bandpass", fs=FS, output="sos")
    x = signal.sosfiltfilt(sos, x, axis=1)
    veog = x[names.index(EYES[0])] - x[names.index(EYES[1])]
''','''    x = np.ascontiguousarray(raw[lo:hi, use].T)
    del raw
    x -= x.mean(1, keepdims=True)
    # Filters are linear, so the artefact steps run on data at 100 Hz, and the band-pass at the
    # full rate is applied at the end, to the two channels that are measured.
    d = signal.resample_poly(x, 1, 5, axis=1)
    d = signal.sosfiltfilt(signal.butter(2, [0.1, 20], "bandpass", fs=FS / 5, output="sos"), d, axis=1)
    veog = d[names.index(EYES[0])] - d[names.index(EYES[1])]
''')
s=s.replace('''    x = np.vstack([x, np.zeros(x.shape[1])])
    names.append("CPz")
    x -= x.mean(0)
    k = [i for i, c in enumerate(names) if c not in EYES + MASTOIDS]
    x, names = x[k], [names[i] for i in k]
    x -= x.mean(0)
''','''    names.append("CPz")
    k = [i for i, c in enumerate(names) if c not in EYES + MASTOIDS]
    R = np.eye(len(names)) - 1 / len(names)
    R = R[k] - R[k].mean(0)
    R = R[:, :-1]  # the recorded CPz is zero
    d, names = R @ d, [names[i] for i in k]
''')
s=s.replace('''    d = x[:, ::5]
    # bad''','''    # bad''')
s=s.replace("s, veog[::5][seg]","s, veog[seg]")
s=s.replace('''@ U[out]) @ T
''','''@ U[out]) @ T @ R
''').replace('''    tm = np.arange(-250, 501) * 2
''','''    tm = np.arange(-250, 501) * 2
    sos = signal.butter(2, [0.1, 20], "bandpass", fs=FS, output="sos")
''').replace('''s = C[names.index(site)] @ x
''','''s = signal.sosfiltfilt(sos, C[names.index(site)].astype("f4") @ x)
''')
open('bandit.py','w').write(s)
E
cd $TMPDIR/w && v/bin/python e4.py && cat > e5.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/campbell-2023')
import cProfile,pstats,bandit as B
P=B.table('participants.tsv',sep='\t');on=B.trial_events('sub-001',P).onset.values
p=cProfile.Profile();p.runcall(B.process_eeg,'sub-001',10600,on);pstats.Stats(p).sort_stats('cumtime').print_stats(18)
E
v/bin/python e5.py | cut -c1-120
```

```
[350, 350, 350, 350]
t 17.715269804000854 0.7042
{'PID': 10600, 'bad': ['AF8'], 'n_bad_epochs': 11, 'n_ic': 1, 'r_ic': 0.7808893626603393, 'seconds': 17.653706073760986}
non [0.17, -0.7] [0.85, -1.19] dep post [-0.47015859, 0.148887742] ins [1.419365892, 0.248880779] pre -3.23 -4.108571579
alc [-0.35, 5.7] [0.28, 5.43] dep post [-0.004306173, 1.577779961] ins [0.551391373, 1.510867854] pre -3.48 -3.150344202
{'PID': 10615, 'bad': ['CP3', 'F6', 'O2', 'PO8'], 'n_bad_epochs': 7, 'n_ic': 1, 'r_ic': 0.913295724177612, 'seconds': 16.05067539215088}
non [-0.46, -1.33] [0.57, -0.26] dep post [-1.664910772, 0.288805618] ins [-0.060163051, -0.251212268] pre -4.33 -4.285407116
alc [1.37, -2.64] [1.91, -3.05] dep post [2.095070665, -0.658312475] ins [3.850995031, -4.517188431] pre -5.69 -5.630808059
{'PID': 10628, 'bad': [], 'n_bad_epochs': 9, 'n_ic': 1, 'r_ic': 0.9486022133806198, 'seconds': 16.636778593063354}
non [0.73, -1.41] [1.84, -2.92] dep post [1.124184548, -1.313559399] ins [0.827805348, -1.006581565] pre -4.39 -2.944850472
alc [1.81, 0.53] [-0.4, 0.77] dep post [0.989084676, -0.123639147] ins [-0.172636993, -0.532891226] pre -4.28 -2.402661239
{'PID': 10644, 'bad': [], 'n_bad_epochs': 16, 'n_ic': 2, 'r_ic': 0.759012544501531, 'seconds': 15.36192798614502}
non [0.24, 0.28] [0.48, 2.11] dep post [-0.545471323, 1.903639189] ins [-0.208694882, 2.605257868] pre -3.12 -1.712327424
alc [-1.56, 0.6] [-1.8, -0.37] dep post [-0.702848383, 0.876832799] ins [-1.779958641, 0.004640832] pre -2.51 -2.682640861
         457656 function calls (452818 primitive calls) in 11.972 seconds

   Ordered by: cumulative time
   List reduced from 2517 to 18 due to restriction <18>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/max_iter=300, tol=1e-5/max_iter=300, tol=1e-4/' entries/campbell-2023/bandit.py; cat > $TMPDIR/w/e6.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/campbell-2023')
import bandit as B,time,pickle,pandas as pd
from multiprocessing import Pool
if __name__=='__main__':
    t=time.time();P=B.table('participants.tsv',sep='\t')
    J=[(a,b,B.trial_events(a,P).onset.values) for a,b in zip(P.participant_id,P.Original_ID)]
    with Pool(4) as p: R=p.map(B._job,J,chunksize=1)
    pickle.dump((pd.concat([r[0] for r in R]),pd.DataFrame([r[1] for r in R])),open('amps.pkl','wb'))
    print(time.time()-t);print(pd.DataFrame([r[1] for r in R]).to_string())
E
cd $TMPDIR/w && v/bin/python e6.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/b1.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/campbell-2023')
import bandit as B,rlmm as L,pandas as pd,numpy as np,pickle,time
from scipy import stats
t0=time.time();P=B.table('participants.tsv',sep='\t').set_index('Original_ID');T=B.load_trials();T=T[T.PID.isin(P.index)]
vf=B.load_value_function();mod={p:B.model_subject(vf,g) for p,g in T.groupby('PID')}
I=B.add_q_rank(pd.concat([B.insertions(g) for _,g in T.groupby('PID')]),mod);I['hd']=I.PID.map(P.GROUP=='AUD').astype(int)
pickle.dump((I,{p:{k:m[k] for k in('joint','sep','fit','ok','ok_sep')} for p,m in mod.items()}),open('beh.pkl','wb'))
print('t',time.time()-t0,all(m['ok'] for m in mod.values()),all(m['ok_sep'] for m in mod.values()))
x=I[I.lag==1]
for den in('resp','all'):
    y=x[x.resp] if den=='resp' else x
    for tr in 'abcde':
        z=y.dropna(subset=['best_'+tr]).groupby('PID')[['nov','best_'+tr,'worst_'+tr]].mean()
        a=stats.ttest_1samp(z['best_'+tr]-z.nov,0);b=stats.ttest_1samp(z.nov-z['worst_'+tr],0)
        s=y.dropna(subset=['best_'+tr]).copy();s['d']=s.nov-s['best_'+tr]
        print(den,tr,z.mean().round(3).tolist(),'best-nov',round((z['best_'+tr]-z.nov).mean(),3),round(a[0],2),round(a[1],4),'nov-worst',round((z.nov-z['worst_'+tr]).mean(),3),round(b[0],2),round(b[1],5))
        for ct in('alc','chosen_alc'):
            q=s.dropna(subset=[ct]).groupby(['PID',ct]).agg(d=('d','mean'),hd=('hd','first')).reset_index()
            f=L.rlmer(q.d,L.design(q[ct],q.hd),q.PID,1.345);k=L.coef_table(f)[3];c=[L.contrast(f,L.cell(u,0)-L.cell(u,1)) for u in(1,0)]
            print('   ',ct,len(q),'int',k.round(3).tolist(),'alc',np.round(c[0],4),'non',np.round(c[1],4))
g=I[I.resp].groupby(['PID','hd','lag']).nov.mean().groupby(['hd','lag']).mean().unstack();print(g.round(3))
print(I[I.resp].groupby(['PID','hd','alc','lag']).nov.mean().groupby(['hd','alc','lag']).mean().unstack().round(3))
C=pd.DataFrame([(p,a,int(P.GROUP[p]=='AUD'),*m[w][[2*a,2*a+1]],w) for p,m in mod.items() for w in('joint','sep') for a in(0,1)],columns='PID alc hd IEV BONUS w'.split())
for w,q in C.groupby('w'):
  for dv in('BONUS','IEV'):
    print(w,dv,q[dv].min().round(2),q[dv].max().round(2))
    for ks in(1.345,2.28):
        f=L.rlmer(q[dv],L.design(q.alc,q.hd),q.PID,ks);print(ks,f['converged'],L.coef_table(f).round(4).tolist(),[np.round(L.contrast(f,L.cell(u,0)-L.cell(u,1)),4).tolist() for u in(1,0)])
        if dv=='IEV': print(' avg group',L.contrast(f,(L.cell(1,0)-L.cell(1,1)+L.cell(0,0)-L.cell(0,1))/2),'avg cue',L.contrast(f,(L.cell(1,0)-L.cell(0,0)+L.cell(1,1)-L.cell(0,1))/2))
  for a in(1,0): z=q[q.alc==a];print(w,'rho',a,stats.spearmanr(z.IEV,z.BONUS))
ft=pd.DataFrame({p:m['fit'] for p,m in mod.items()}).T;hd=(P.GROUP=='AUD').reindex(ft.index)
for c in ft: print(c,ft[c].mean().round(3),ft[c].std().round(3),stats.ttest_ind(ft[c][~hd],ft[c][hd]))
z=np.arctanh(ft.a_pearson_code);print('fisher',np.tanh(z.mean()))
E
cd $TMPDIR/w && v/bin/python b1.py
```

```
Exit code 1
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ~~~~^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
  File "entries/campbell-2023/bandit.py", line 411, in _job
    r = process_eeg(*a)
  File "entries/campbell-2023/bandit.py", line 339, in process_eeg
    veog = d[names.index(EYES[0])] - d[names.index(EYES[1])]
             ~~~~~~~~~~~^^^^^^^^^
ValueError: 'Above Eye' is not in list
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
[... 9 more lines not kept]
```

```
t 2.9367620944976807 True True
resp a [0.392, 0.437, 0.172] best-nov 0.045 1.05 0.2993 nov-worst 0.22 8.39 0.0
    alc 106 int [-0.469, 0.095, -4.945, 51.0, 0.0, 0.0] alc [-0.2263  0.0959  0.0183] non [0.2426 0.0959 0.0114]
    chosen_alc 106 int [-0.068, 0.124, -0.546, 51.0, 0.587, 0.585] alc [-0.0473  0.1056  0.654 ] non [0.0204 0.1056 0.8468]
resp b [0.411, 0.426, 0.163] best-nov 0.014 0.38 0.705 nov-worst 0.249 10.84 0.0
    alc 106 int [-0.4, 0.086, -4.663, 51.0, 0.0, 0.0] alc [-0.2083  0.0861  0.0156] non [0.1918 0.0861 0.0259]
    chosen_alc 106 int [-0.046, 0.081, -0.562, 51.0, 0.576, 0.574] alc [-0.0354  0.0864  0.6824] non [0.0105 0.0864 0.9036]
resp c [0.411, 0.472, 0.116] best-nov 0.061 1.59 0.1176 nov-worst 0.295 13.5 0.0
    alc 106 int [-0.424, 0.092, -4.62, 51.0, 0.0, 0.0] alc [-0.2374  0.0867  0.0062] non [0.1864 0.0867 0.0315]
    chosen_alc 106 int [-0.078, 0.082, -0.946, 51.0, 0.349, 0.344] alc [-0.0632  0.0853  0.4583] non [0.0147 0.0853 0.8628]
resp d [0.411, 0.472, 0.293] best-nov 0.061 1.59 0.1176 nov-worst 0.119 4.26 9e-05
    alc 106 int [-0.424, 0.092, -4.62, 51.0, 0.0, 0.0] alc [-0.2374  0.0867  0.0062] non [0.1864 0.0867 0.0315]
    chosen_alc 106 int [-0.078, 0.082, -0.946, 51.0, 0.349, 0.344] alc [-0.0632  0.0853  0.4583] non [0.0147 0.0853 0.8628]
resp e [0.411, 0.434, 0.155] best-nov 0.022 0.59 0.5596 nov-worst 0.256 11.31 0.0
    alc 106 int [-0.383, 0.084, -4.581, 51.0, 0.0, 0.0] alc [-0.1975  0.0875  0.024 ] non [0.1855 0.0875 0.034 ]
    chosen_alc 106 int [-0.04, 0.084, -0.48, 51.0, 0.633, 0.631] alc [-0.0328  0.0895  0.7138] non [0.0075 0.0895 0.933 ]
all a [0.38, 0.426, 0.167] best-nov 0.045 1.1 0.2781 nov-worst 0.213 8.33 0.0
    alc 106 int [-0.449, 0.091, -4.925, 51.0, 0.0, 0.0] alc [-0.2137  0.0932  0.0218] non [0.2358 0.0932 0.0114]
    chosen_alc 106 int [-0.068, 0.124, -0.546, 51.0, 0.587, 0.585] alc [-0.0473  0.1056  0.654 ] non [0.0204 0.1056 0.8468]
all b [0.402, 0.417, 0.159] best-nov 0.015 0.41 0.6825 nov-worst 0.2
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/d1.py <<'E'
import sys;sys.path.insert(0,'entries/campbell-2023')
import bandit as B,numpy as np,pandas as pd,concurrent.futures as cf
from scipy import stats
P=B.table('participants.tsv',sep='\t');pid=P.set_index('participant_id').Original_ID
with cf.ThreadPoolExecutor(12) as ex: C=dict(zip(pid.index,ex.map(lambda u:tuple(B.table(f'{u}/eeg/{u}_task-ThreeArmedBandit_channels.tsv',sep='\t').name),pid.index)))
base=C['sub-001']
for u,c in C.items():
    if c!=base: print(u,pid[u],[ (i,a,b) for i,(a,b) in enumerate(zip(base,c)) if a!=b][:70])
T=B.load_trials();m=B.table("code/Analysis scripts in R/megadf_long.csv");m=m[m.PID.isin(pid)]
mf=m.drop_duplicates('PID').set_index('PID').modelfit;vf=B.load_value_function()
def fit(g,dropfirst,novfix,last):
    M=B.model_subject(vf,g);n=M['n'];gg=g[g.chosen_ID!=0];ids=gg[['stimA_ID','stimB_ID','stimC_ID']].values;new=ids!=np.roll(ids,1,0)
    iev,fev=M['iev'],M['fev'];bo=fev-fev.mean(1,keepdims=True);p=B._softmax(np.stack([(iev-.5)/iev.std(ddof=1),bo/bo.std(ddof=1)],-1)@M['joint'][:2])
    d=np.where(new.any(1))[0];s=np.array([t-d[d<=t].max() if (d<=t).any() else 0 for t in range(n)])
    if last and d[-1]==n-1: s[-1]=s[-2]+1
    A=[];K=[]
    for k in range(21):
        q=(s==k)&(M['order'][:,0]>=0)
        if q.any(): A.append(np.take_along_axis(p[q],M['order'][q],1).mean(0));K.append((M['cho'][q][:,None]==M['order'][q]).mean(0))
    return np.corrcoef(np.ravel(A),np.ravel(K))[0,1],s.max(),d[-1]==n-1,new[0].sum()
r=[]
for u,g in T[T.PID.isin(pid)].groupby('PID'):
    a=fit(g,0,0,False);b=fit(g,0,0,True);r.append((u,mf[u],a[0],b[0],*a[1:]))
r=pd.DataFrame(r);r['e']=(r[1]-r[2]).abs();r['e2']=(r[1]-r[3]).abs();print(r.sort_values('e').tail(12).round(3).to_string());print(r[[1,2,3]].mean(),(r.e<1e-3).mean(),(r.e2<1e-3).mean())
# deposited figure 2A
g=m.groupby('PID')[['pexplore_postins','pexploit_postins','pexplore_inspostavg','pexploit_inspostavg','pexplore_ins','pexploit_ins']].mean()
for a,b in(('pexploit_postins','pexplore_postins'),('pexploit_inspostavg','pexplore_inspostavg'),('pexploit_ins','pexplore_ins')): print(a,(g[a]-g[b]).mean(),stats.ttest_1samp(g[a]-g[b],0)[:2])
import pickle;I=pickle.load(open('beh.pkl','rb'))[0]
for t in 'abcde':
  for den in (0,1):
    for lags in([1],[0,1],[0,1,2,3,4],[1,2,3,4]):
        y=I[I.lag.isin(lags)&(I.resp|(den==1))].dropna(subset=['best_'+t]);z=y.groupby(['PID','lag'])[['nov','best_'+t,'worst_'+t]].mean().groupby('PID').mean()
        for nm,q in(('b-n',z['best_'+t]-z.nov),('n-w',z.nov-z['worst_'+t])): print(t,den,lags,nm,round(q.mean(),3),round(stats.ttest_1samp(q,0)[0],2),end=' | ')
        print()
E
cd $TMPDIR/w && v/bin/python d1.py
```

```
sub-004 10603 [(4, 'Below Eye', 'FT9'), (9, 'Left Mastoid', 'TP9'), (20, 'Right Mastoid', 'TP10'), (26, 'Above Eye', 'FT10'), (63, 'Empty', 'EOG'), (64, 'EKG', 'SCR')]
sub-005 10604 [(4, 'Below Eye', 'FT9'), (9, 'Left Mastoid', 'TP9'), (20, 'Right Mastoid', 'TP10'), (26, 'Above Eye', 'FT10'), (63, 'Empty', 'EOG'), (64, 'EKG', 'SCR')]
sub-020 10622 [(4, 'Below Eye', 'FT9'), (9, 'Left Mastoid', 'TP9'), (20, 'Right Mastoid', 'TP10'), (26, 'Above Eye', 'FT10'), (63, 'Empty', 'EOG'), (64, 'EKG', 'SCR')]
sub-021 10623 [(4, 'Below Eye', 'FT9'), (9, 'Left Mastoid', 'TP9'), (20, 'Right Mastoid', 'TP10'), (26, 'Above Eye', 'FT10'), (63, 'Empty', 'EOG'), (64, 'EKG', 'SCR')]
sub-022 10624 [(4, 'Below Eye', 'FT9'), (9, 'Left Mastoid', 'TP9'), (20, 'Right Mastoid', 'TP10'), (26, 'Above Eye', 'FT10'), (63, 'Empty', 'EOG'), (64, 'EKG', 'SCR')]
sub-023 10625 [(4, 'Below Eye', 'FT9'), (9, 'Left Mastoid', 'TP9'), (20, 'Right Mastoid', 'TP10'), (26, 'Above Eye', 'FT10'), (63, 'Empty', 'EOG'), (64, 'EKG', 'SCR')]
        0      1      2      3  4     5  6      e     e2
27  10630  0.558  0.551  0.558  8  True  3  0.007  0.000
23  10626  0.859  0.851  0.859  8  True  3  0.008  0.000
43  10647  0.891  0.900  0.891  8  True  3  0.009  0.000
13  10614  0.902  0.912  0.902  8  True  3  0.010  0.000
33  10636  0.129  0.140  0.129  8  True  3  0.011  0.000
39  10643  0.758  0.772  0.613  8  True  3  0.014  0.145
5   10605  0.927  0.913  0.927  8  True  3  0.014  0.000
51  10658  0.925  0.910  0.925  8  True  3  0.015  0.000
11  10611  0.536  0.520  0.536  8  True  3  0.016  0.000
10  10610  0.528  0.510  0.528  8  True  3  0.018  0.000
12  10613  0.676  0.705  0.676  8  True  3  0.029  0.000
14  10615  0.691  0.806  0.805  8  True  3  0.116  0.114
1    0.735334
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/campbell-2023 && python3 - <<'E'
s=open('bandit.py').read()
s=s.replace('''def _spline(''','''# Six recordings name the eye and mastoid channels, and two others, after the cap's standard layout.
# The authors' code takes these channels by their number (EyeChannels = [5 27], MastoidChannels =
# [10 21]) in every subject, so they are renamed by number here; the notebook checks the eyes.
RENAME = {"FT9": "Below Eye", "FT10": "Above Eye", "TP9": "Left Mastoid", "TP10": "Right Mastoid",
          "EOG": "Empty", "SCR": "EKG"}


def _spline(''')
s=s.replace('''sep="\\t").name.tolist()
    el =''','''sep="\\t").name.replace(RENAME).tolist()
    el =''')
s=s.replace('''    # recover the reference''','''    r_eye = np.corrcoef(veog, d[names.index("Fp1")] - d.mean(0))[0, 1]
    # recover the reference''')
s=s.replace("r_ic=float(r.max()))","r_ic=float(r.max()),\n                r_eye=float(r_eye))")
open('bandit.py','w').write(s)
E
cd $TMPDIR/w && v/bin/python e6.py
```

```
154.90402555465698
      PID                 bad  n_bad_epochs  n_ic      r_ic     r_eye    seconds
0   10600               [AF8]            11     1  0.781005  0.530793  13.935987
1   10601                  []             6     1  0.943232  0.854425  13.755282
2   10602               [PO3]             7     2  0.390684 -0.598813  10.897131
3   10603                  []             8     1  0.917932  0.649925  11.104199
4   10604          [AF7, AF8]             7     1  0.746660  0.563984  12.846517
5   10605               [FC1]             7     1  0.921126  0.872892   9.484698
6   10606               [FT7]            10     1  0.957300  0.893265  14.145092
7   10607               [FC1]            15     1  0.695587  0.566054   9.909404
8   10608               [FC4]             9     2  0.664501  0.092486   6.299026
9   10609                [C1]             7     1  0.914935  0.954068  10.869106
10  10610                [F2]            13     2  0.534555  0.285674   7.698928
11  10611               [Fp2]            16     1  0.922515  0.942239   9.529205
12  10613                [C2]             4     1  0.899220  0.779326  10.934464
13  10614                  []             7     1  0.913704  0.888568  13.880020
14  10615  [CP3, F6, O2, PO8]             7     1  0.912510  0.458417   7.799006
15  10618               [AF8]            10     1  0.931640  0.934249  15.398091
16  10619               [CP3]             9     1  0.950717  0.819503  12.330413
17  10620                [Oz]             3     1  0.948427  0.869326   9.221286
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/p1.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/campbell-2023')
import bandit as B,rlmm as L,pandas as pd,numpy as np,pickle,time,itertools
from multiprocessing import Pool
A,info=pickle.load(open('amps.pkl','rb'));I,mod=pickle.load(open('beh.pkl','rb'))
def md(z):  # Mahalanobis distance squared
    z=z-z.mean(0);return np.einsum('ij,jk,ik->i',z,np.linalg.inv(np.cov(z.T)),z)
def rows(base,pre,cue,out,shift=1):
    a=A.copy();a['a'],a['b']=a[f'P3a_{base}'],a[f'P3b_{base}'];a=a[a.good]
    x=I[I.lag==shift]
    if out=='trial':
        k=np.concatenate([md(g[['a','b']].values)<13.82 for _,g in a.groupby('PID',sort=False)]);a=a[k]
    a=a.set_index(['PID','trial'])[['a','b']]
    x=x.assign(c=x.alc if cue=='ins' else x.chosen_alc).dropna(subset=['c'])
    po=x.join(a,on=['PID','trial'])
    q=x.assign(trial=x.ins-1 if pre=='before' else x.ins).join(a,on=['PID','trial'])
    r=(po.groupby(['PID','c'])[['a','b']].mean()-q.groupby(['PID','c'])[['a','b']].mean())
    return r
def beh(t,den,cue):
    y=I[(I.lag==1)&(I.resp|(den=='all'))].dropna(subset=['best_'+t]);y=y.assign(c=y.alc if cue=='ins' else y.chosen_alc,nb=y.nov-y['best_'+t]).dropna(subset=['c'])
    return y.groupby(['PID','c']).agg(nb=('nb','mean'),nov=('nov','mean'))
C=pd.DataFrame([(p,float(a),*m['joint'][[2*a,2*a+1]]) for p,m in mod.items() for a in(0,1)],columns='PID c IEV BONUS'.split()).set_index(['PID','c'])
hd=I.drop_duplicates('PID').set_index('PID').hd
S=lambda a,h:L.cell(a,h,True,True,True)
CON=dict(HDcue=S(1,1)-S(0,1),CTcue=S(1,0)-S(0,0),avg=(S(1,1)-S(0,1)+S(1,0)-S(0,0))/2,ALCgrp=S(1,1)-S(1,0))
def model(d,dv,amp,ks=1.345):
    d=d.dropna(subset=[dv,amp]).reset_index();g=d.PID.map(hd).values
    f=L.rlmer(d[dv].values,L.design(d.c,g,d[amp].values,True),d.PID.values,ks);k=L.coef_table(f)
    return dict(n=len(d),b=k[7,0],se=k[7,1],p=k[7,4],cue=k[5,0],pcue=k[5,4],sd=d[amp].std(),conv=f['converged'],**{f'{c}_{s}':v for c,w in CON.items() for s,v in zip(('b','se','p'),L.contrast(f,w))},terms=k[4:].tolist())
def job(z):
    base,pre,cue,out,dv,amp,t,den,sh=z
    r=rows(base,pre,cue,'trial' if out=='trial' else '',sh);d=r.join(C).join(beh(t,den,cue)).dropna()
    if out=='rowamp': d=d[md(d[[amp,dv]].values)<13.82]
    if out=='row2': d=d[md(d[['a','b']].values)<13.82]
    return dict(base=base,pre=pre,cue=cue,out=out,dv=dv,amp=amp,t=t,den=den,sh=sh,**model(d,dv,amp))
if __name__=='__main__':
    m=B.table("code/Analysis scripts in R/megadf_long.csv").assign(c=lambda d:(d.stim_type=='alc')*1.).set_index(['PID','c'])
    for b in('200','500'):
        for o in('','trial'):
            r=rows(b,'before','ins',o).join(m[['P3a_post','P3b_post','P3b_alt_contrast']]);i=rows(b,'before','ins',o,0).join(m[['P3a_ins','P3b_ins']])
            print(b,o,'P3a post r',r.a.corr(r.P3a_post).round(3),r.a.corr(r.P3a_post,method='spearman').round(3),'P3b',r.b.corr(r.P3b_post).round(3),r.b.corr(r.P3b_alt_contrast).round(3),'ins',i.a.corr(i.P3a_ins).round(3),i.b.corr(i.P3b_ins).round(3),'sd',r[['a','b','P3a_post','P3b_post']].std().round(2).tolist())
    G=[]
    for base,pre,cue,out in itertools.product(('200','500'),('before','insertion'),('ins','chosen'),('none','trial','rowamp','row2')):
        for dv,amp in(('nb','a'),('nb','b'),('BONUS','a'),('BONUS','b'),('IEV','a'),('IEV','b')): G.append((base,pre,cue,out,dv,amp,'d','resp',1))
    for dv,amp in(('nb','a'),('nb','b'),('BONUS','a'),('BONUS','b'),('IEV','a'),('IEV','b')): G.append(('200','before','ins','none',dv,amp,'d','resp',0))
    t=time.time()
    with Pool(4) as p: R=pd.DataFrame(p.map(job,G,chunksize=4))
    print(time.time()-t,R.conv.mean());pd.set_option('display.width',250)
    for k,g in R.groupby(['dv','amp']): print(k);print(g[['base','pre','cue','out','sh','n','b','se','p','cue','HDcue_b','HDcue_se','HDcue_p','CTcue_b','CTcue_p','avg_b','avg_p','ALCgrp_b','ALCgrp_p']].round(3).to_string(index=False))
    # check on deposited amplitudes
    for u in C.index.get_level_values(0).unique()[:0]: pass
E
cd $TMPDIR/w && v/bin/python p1.py
```

```
Exit code 1
200  P3a post r 0.527 0.587 P3b 0.163 0.169 ins 0.619 0.107 sd [1.58, 4.73, 1.57, 1.33]
200 trial P3a post r 0.602 0.619 P3b 0.175 0.179 ins 0.674 0.179 sd [1.48, 4.69, 1.57, 1.33]
500  P3a post r 0.583 0.611 P3b 0.178 0.197 ins 0.577 0.069 sd [1.61, 5.73, 1.57, 1.33]
500 trial P3a post r 0.616 0.63 P3b 0.188 0.205 ins 0.617 0.297 sd [1.57, 5.7, 1.57, 1.33]
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ~~~~^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
  File "/tmp/claude-1001/w/p1.py", line 35, in job
    return dict(base=base,pre=pre,cue=cue,out=out,dv=dv,amp=amp,t=t,den=den,sh=sh,**model(d,dv,amp))
TypeError: dict() got multiple values for keyword argument 'cue'
"""

The above exception was the direct cause of the following exception:

[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/q1.py <<'E'
import pickle,numpy as np,pandas as pd,sys
sys.path.insert(0,'entries/campbell-2023')
import bandit as B
A,info=pickle.load(open('amps.pkl','rb'))
g=A[A.good].groupby('PID')[['P3a_200','P3b_200']];s=g.std().round(1);s[['ma','mb']]=g.mean().round(1);iq=(g.quantile(.75)-g.quantile(.25))/1.35;s[['iqa','iqb']]=iq.round(1)
print(s.sort_values('P3b_200').tail(14));print(s.describe().round(1))
E
cat > $TMPDIR/w/q2.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,'entries/campbell-2023')
import bandit as B,numpy as np,pandas as pd
from scipy import signal,stats
from multiprocessing import Pool
def f(a):
    sub,pid,on=a;pre=f"{sub}/eeg/{sub}_task-ThreeArmedBandit_";ch=B.table(pre+"channels.tsv",sep="\t").name.replace(B.RENAME).tolist()
    raw=np.frombuffer(B.get(pre+"eeg.fdt"),"<f4").reshape(-1,66);lo,hi=int((on[0]-10)*500),min(int((on[-1]+10)*500),len(raw))
    x=raw[lo:hi,:63].T;x=x-x.mean(1,keepdims=True);d=signal.sosfiltfilt(signal.butter(2,[.1,20],'bandpass',fs=100,output='sos'),signal.resample_poly(x,1,5,axis=1),axis=1)
    k=[i for i in range(63) if ch[i] not in B.EYES+B.MASTOIDS];n=[ch[i] for i in k];d=d[k]-np.median(d[k],0)
    sd=pd.Series(stats.median_abs_deviation(d,axis=1)*1.48,n);v=pd.Series(d.std(1),n)
    return pid,sd.median().round(1),sd['POz'].round(1),v['POz'].round(1),v['FCz'].round(1),v.sort_values().tail(6).round(0).to_dict()
if __name__=='__main__':
    P=B.table('participants.tsv',sep='\t').set_index('Original_ID')
    import pickle
    A,_=pickle.load(open('amps.pkl','rb'));s=A[A.good].groupby('PID').P3b_200.std().sort_values();sel=[*s.index[-9:],*s.index[:3]]
    J=[(P.participant_id[p],p,B.trial_events(P.participant_id[p],P.reset_index()).onset.values) for p in sel]
    with Pool(4) as q:
        for r in q.imap(f,J): print(*r)
E
cd $TMPDIR/w; v/bin/python q1.py; v/bin/python q2.py
```

```
P3a_200  P3b_200   ma    mb   iqa    iqb
PID                                            
10608      6.4      6.7 -3.5   0.8   5.4    6.0
10603      5.2      7.0 -4.9   9.2   5.1    6.5
10605      5.4      7.0 -7.6  10.1   5.1    6.9
10615      4.4      7.0 -4.8  17.1   4.1    6.2
10632      6.4      7.3 -6.9  12.0   6.4    6.8
10646      5.8      7.5 -6.4   8.8   5.8    6.5
10659     10.1      7.5 -5.2   2.1   7.1    6.7
10604      6.4      7.7 -3.1   2.4   5.6    6.9
10630      7.2      7.8 -1.3   5.1   7.1    8.0
10639      6.1      8.5 -7.2   9.6   5.9    8.7
10610      8.6      8.6 -3.9   4.7   7.1    7.8
10602      9.4     11.3 -7.1   7.2   7.7    9.8
10636     13.3     11.5 -4.0   1.6   9.1    7.9
10625     15.2    545.5 -4.4  49.8  10.2  506.3
       P3a_200  P3b_200    ma    mb   iqa    iqb
count     53.0     53.0  53.0  53.0  53.0   53.0
mean       5.6     15.9  -3.9   6.3   4.9   14.8
std        2.5     74.2   1.9   6.9   1.6   68.8
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/campbell-2023 && python3 - <<'E'
s=open('bandit.py').read()
s=s.replace('''def _spline(pos_from, pos_to, m=4, terms=7):
    """Spherical spline interpolation matrix (Perrin et al. 1989), as EEGLAB's pop_interp uses."""''','''def _spline(pos_from, pos_to, m=4, terms=50, reg=1e-5):
    """Spherical spline interpolation matrix (Perrin et al. 1989). The small ridge is MNE's default;
    without one the weights of neighbouring channels grow large and add noise."""''')
s=s.replace("G[:k, :k], G[:k, k], G[k, :k] = g(a @ a.T), 1, 1","G[:k, :k], G[:k, k], G[k, :k] = g(a @ a.T) + reg * np.eye(k), 1, 1")
open('bandit.py','w').write(s)
E
cat > $TMPDIR/w/s1.py <<'E'
import sys;sys.path.insert(0,'entries/campbell-2023')
import bandit as B,numpy as np
el=B.table('sub-001/eeg/sub-001_task-ThreeArmedBandit_electrodes.tsv',sep='\t').set_index('name');n=[c for c in el.index if c not in B.EYES+B.MASTOIDS+B.NOT_EEG]
p=np.array([[float(v) for v in el.loc[c,list('xyz')]] for c in n]);bad=['FC1','O1','POz','Pz'];g=[i for i,c in enumerate(n) if c not in bad];b=[n.index(c) for c in bad]
f=p@[.02,.01,.03]+(p[:,0]/85)**2*3
for kw in(dict(terms=7,reg=0),dict(),dict(reg=0)):
    W=B._spline(p[g],p[b],**kw);print(kw,'max weight',np.abs(W).max().round(2),'norm',np.linalg.norm(W,axis=1).round(2),'err',(W@f[g]-f[b]).round(3))
E
cd $TMPDIR/w && v/bin/python s1.py && v/bin/python e6.py | head -1 && v/bin/python q1.py | tail -9 && sed -i 's/pcue=k\[5,4\]/pcue=k[5,4]/; s/,cue=k\[5,0\]/,bcue=k[5,0]/' p1.py && v/bin/python p1.py
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f/tool-results/by7cd6i0n.txt

Preview (first 2KB):
{'terms': 7, 'reg': 0} max weight 21.12 norm [50.16  6.11 33.48 27.03] err [ 0.001  0.    -0.002  0.002]
{} max weight 0.45 norm [0.61 0.71 0.66 0.67] err [ 0.003 -0.002 -0.009  0.   ]
{'reg': 0} max weight 0.87 norm [1.69 1.4  1.51 1.49] err [-0.001  0.     0.001  0.001]
149.8673961162567
       P3a_200  P3b_200    ma    mb   iqa   iqb
count     53.0     53.0  53.0  53.0  53.0  53.0
mean       5.0      5.4  -4.0   5.5   4.5   5.1
std        1.9      1.5   2.0   3.2   1.1   1.4
min        2.4      2.9 -10.1  -2.2   2.4   3.0
25%        3.9      4.4  -5.0   3.3   3.7   4.4
50%        4.7      5.2  -3.5   4.9   4.5   4.7
75%        5.4      6.0  -2.6   8.1   5.0   5.7
max       11.9     10.6  -1.2  14.0   7.4  10.1
200  P3a post r 0.62 0.651 P3b 0.57 0.634 ins 0.591 0.711 sd [1.39, 1.53, 1.57, 1.33]
200 trial P3a post r 0.657 0.659 P3b 0.599 0.645 ins 0.704 0.708 sd [1.3, 1.41, 1.57, 1.33]
500  P3a post r 0.628 0.638 P3b 0.547 0.588 ins 0.529 0.637 sd [1.42, 1.59, 1.57, 1.33]
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n +18 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f/tool-results/by7cd6i0n.txt | sed 's/  */ /g' | cut -c1-135
```

```
422.82574558258057 1.0
('BONUS', 'a')
base pre cue out sh n b se p cue HDcue_b HDcue_se HDcue_p CTcue_b CTcue_p avg_b avg_p ALCgrp_b ALCgrp_p
 200 before ins none 1 106 0.084 0.059 0.157 ins 0.118 0.044 0.008 0.033 0.391 0.075 0.010 0.046 0.299
 200 before ins trial 1 106 0.080 0.065 0.221 ins 0.118 0.046 0.011 0.038 0.407 0.078 0.017 0.043 0.357
 200 before ins rowamp 1 106 0.084 0.059 0.157 ins 0.118 0.044 0.008 0.033 0.391 0.075 0.010 0.046 0.299
 200 before ins row2 1 104 0.100 0.061 0.106 ins 0.115 0.044 0.009 0.016 0.711 0.065 0.032 0.061 0.193
 200 before chosen none 1 106 0.068 0.053 0.201 chosen 0.072 0.038 0.055 0.005 0.899 0.039 0.142 0.042 0.209
 200 before chosen trial 1 106 0.070 0.055 0.204 chosen 0.079 0.040 0.051 0.009 0.814 0.044 0.110 0.033 0.302
 200 before chosen rowamp 1 106 0.068 0.053 0.201 chosen 0.072 0.038 0.055 0.005 0.899 0.039 0.142 0.042 0.209
 200 before chosen row2 1 105 0.085 0.052 0.108 chosen 0.072 0.037 0.050 -0.013 0.731 0.030 0.254 0.049 0.142
 200 insertion ins none 1 106 0.015 0.045 0.738 ins 0.018 0.034 0.599 0.003 0.924 0.010 0.645 -0.006 0.824
 200 insertion ins trial 1 106 0.009 0.050 0.865 ins 0.003 0.034 0.926 -0.005 0.884 -0.001 0.964 -0.014 0.610
 200 insertion ins rowamp 1 105 0.020 0.046 0.670 ins 0.019 0.035 0.594 -0.001 0.969 0.009 0.706 0.003 0.927
 200 insertion ins row2 1 105 0.020 0.046 0.670 ins 0.019 0.035 0.594 -0.001 0.969 0.009 0.706 0.003 0.927
 200 insertion chosen none 1 106 0.047 0.046 0.314 chosen 0.018 0.034 0.601 -0.029 0.349 -0.005 0.817 -0.004 0.893
 200 insertion chosen trial 1 106 0.042 0.047 0.373 chosen 0.001 0.034 0.965 -0.040 0.207 -0.019 0.406 -0.008 0.783
 200 insertion chosen rowamp 1 105 0.084 0.049 0.093 chosen 0.056 0.038 0.147 -0.028 0.363 0.014 0.579 0.032 0.322
 200 insertion chosen row2 1 106 0.047 0.046 0.314 chosen 0.018 0.034 0.601 -0.029 0.349 -0.005 0.817 -0.004 0.893
 500 before ins none 1 106 0.100 0.062 0.110 ins 0.133 0.047 0.005 0.033 0.404 0.083 0.007 0.073 0.070
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/campbell-2023 && cp rlmm.py $TMPDIR/w/rlmm_old.py && python3 - <<'E'
s=open('rlmm.py').read()
a=s.index("def _tau("); b=s.index("def _reml_dev(")
s=s[:a]+'''_U, _V = (g.ravel() for g in np.meshgrid(_gh_x, _gh_x, indexing="ij"))
_WW = np.outer(_gh_w, _gh_w).ravel()


def _tau(a, s, wsig, kappa, psi_scaled, start=None):
    """tau solving E[w(r/tau) ((r/tau)^2 - kappa)] = 0 for r = u - a psi(u)/E[psi'] + s v."""
    key, idx = np.unique(np.round(np.column_stack([a, s]), 8), axis=0, return_inverse=True)
    idx = idx.ravel()
    r2 = (_U - key[:, :1] * psi_scaled(_U) + key[:, 1:] * _V) ** 2
    t2 = r2 @ _WW
    if start is not None:
        t2 = np.zeros(len(key))
        t2[idx] = start ** 2
    for _ in range(200):
        w = wsig(np.sqrt(r2 / t2[:, None])) * _WW
        new = (w * r2).sum(1) / (kappa * w.sum(1))
        step = np.abs(new - t2).max()
        t2 = new
        if step < 1e-9:
            break
    return np.sqrt(t2)[idx]


'''+s[b:]
s=s.replace("hermegauss(60)","hermegauss(30)")
s=s.replace("    def taus(theta):","    def taus(theta, te=None, tb=None):")
s=s.replace("te = _tau(a, np.sqrt(s2), wsig, kappa, psi_scaled)","te = _tau(a, np.sqrt(s2), wsig, kappa, psi_scaled, te)")
s=s.replace("return te, _tau(ab, np.sqrt(s2b), wsig, kappa, psi_scaled)","return te, _tau(ab, np.sqrt(s2b), wsig, kappa, psi_scaled, tb)")
s=s.replace("            te, tb = taus(theta)\n        if","            te, tb = taus(theta, te, tb)\n        if")
open('rlmm.py','w').write(s)
E
cat > $TMPDIR/w/v1.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']='1'
sys.path[:0]=['entries/campbell-2023','.']
import rlmm as N,rlmm_old as O,bandit as B,numpy as np,time
d=B.table("code/Analysis scripts in R/megadf_long.csv");d=d[~d.PID.isin([10612,10651])];alc=d.stim_type=='alc';hd=d.Grp=='AUD'
d['nb']=d.pexplore_postins-d.pexploit_postins
for dv,a in(('nb','P3a_post'),('IEV_model','P3b_post'),('BONUS',None)):
    r=[]
    for M in(O,N):
        t=time.time();f=M.rlmer(d[dv].values,M.design(alc,hd,None if a is None else d[a].values,True),d.PID.values,1.345);r.append(M.coef_table(f)[:,:2]);print(dv,M.__name__,round(time.time()-t,2),f['converged'],f['n_iter'],f['theta'].round(5))
    print(np.abs(r[0]-r[1]).max())
E
cd $TMPDIR/w && v/bin/python v1.py
```

```
nb rlmm_old 4.42 True 38 0.95782
nb rlmm 0.96 True 38 0.9578
4.3448862146466816e-05
IEV_model rlmm_old 4.61 True 39 1.03406
IEV_model rlmm 0.95 True 38 1.03368
7.45740547208329e-05
BONUS rlmm_old 3.58 False 1000 1.30891
BONUS rlmm 0.11 True 26 1.3082
4.879361349734157e-05
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/r1.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,'entries/campbell-2023')
import bandit as B,rlmm as L,p1,numpy as np,pandas as pd,io,concurrent.futures as cf
from scipy import stats
P=B.table('participants.tsv',sep='\t');X=B.table('code/participants_info.xlsx');X=X[X.PID.isin(P.Original_ID)].merge(P,left_on='PID',right_on='Original_ID')
print(len(X),(X.age_x==X.age_y).all(),(X.BDI_x==X.BDI_y).all(),(X.AUDIT_x==X.AUDIT_y).all(),(X.years_edu==X.EDUCATION).all(),(X.Grp==X.GROUP).all())
h=X.Grp=='AUD'
def three(a,b): return [stats.ttest_ind(a,b).pvalue,stats.ttest_ind(a,b,equal_var=False).pvalue,stats.mannwhitneyu(a,b).pvalue,stats.ttest_ind(a,b,equal_var=False,trim=.2).pvalue]
for c in('age_x','years_edu','AUDIT_x','BDI_x'): print(c,X[c][~h].agg(['mean','std']).round(3).tolist(),X[c][h].agg(['mean','std']).round(3).tolist(),np.round(three(X[c][~h],X[c][h]),4))
for c in('sex_x','Tobacco','ethnicity','race','Psychoactive'):
    t=pd.crosstab(h,X[c]);print(c,t.values.tolist(),t.columns.tolist(),stats.chi2_contingency(t,correction=False)[1].round(4))
print('rho',stats.spearmanr(X.BDI_x[h],X.AUDIT_x[h]))
print('HD below criterion',((X.sex_x[h]==1)&(X.AUDIT_x[h]<=7)|(X.sex_x[h]==2)&(X.AUDIT_x[h]<=6)).sum(),'ctl >=4',(X.AUDIT_x[~h]>=4).sum())
m=B.table("code/Analysis scripts in R/megadf_long.csv").assign(c=lambda d:(d.stim_type=='alc')*1.).set_index(['PID','c']);m['nb']=m.pexplore_postins-m.pexploit_postins
w=m[['pexplore_postins','pexploit_postins','IEV_model','BONUS']].unstack();a=m.alc_pref.unstack()
for c in('pexplore_postins','pexploit_postins','IEV_model','BONUS'): print('alc_pref',c,np.nanmax(np.abs((w[c][1.]-w[c][0.])-a[1.])),np.nanmax(np.abs((w[c][0.]-w[c][1.])-a[1.])),a[1.].corr(w[c][1.]-w[c][0.]).round(2))
d=p1.rows('200','before','ins','trial').join(p1.C).join(p1.beh('d','resp','ins')).join(m[['P3a_post','P3b_post','P3a_ins','P3b_ins']]).join(m.nb.rename('dnb'))
for dv,am in(('nb','a'),('nb','P3a_post'),('dnb','a'),('dnb','P3a_post'),('dnb','P3a_ins'),('nb','b'),('nb','P3b_post'),('BONUS','b'),('BONUS','P3b_post')):
    r=p1.model(d,dv,am);print(dv,am,*[round(r[k],3) for k in('b','se','p','HDcue_b','HDcue_p')],np.round(np.array(r['terms'])[:,[0,4]],3).tolist())
r=p1.model(d,'BONUS','b')
# RT
E=[]
with cf.ThreadPoolExecutor(12) as ex: ev=dict(zip(P.Original_ID,ex.map(lambda s:B.trial_events(s,P),P.participant_id)))
I=p1.I;T=B.load_trials()
bad=0
for p,e in ev.items():
    g=T[T.PID==p];ids=g[['stimA_ID','stimB_ID','stimC_ID']].values;ch=g.chosen_ID.values
    for q in range(350):
        r=e.resp[q]
        if ch[q]==0: bad+=r!=99
        else: bad+=(r not in B.BUTTON) or ids[q][B.PLACE[e.cue[q]].index(B.BUTTON[r])]!=ch[q] or e.fb[q]-200!=g.chosen_fb.values[q]
print('mismatch over',len(ev),bad,'noresp',np.mean([ (T[T.PID==p].chosen_ID==0).mean() for p in ev]))
rt=pd.concat([e.assign(PID=p,trial=range(350)) for p,e in ev.items()]);y=pd.concat([I[I.lag>=0],I[I.lag==0].assign(lag=-1,trial=lambda z:z.ins-1)])
y=y[['PID','ins','trial','lag','alc','hd']].merge(rt[rt.resp!=99],on=['PID','trial']);print(y.groupby(['PID','hd','alc','lag']).rt.mean().groupby(['hd','alc','lag']).mean().unstack().mul(1000).round(0))
# itrl files
print(B.table('sub-004/eeg/sub-004_task-ThreeArmedBandit_electrodes.tsv',sep='\t').query("name in ['FT9','FT10','TP9','Fp1']"))
E
cd $TMPDIR/w && v/bin/python r1.py; v/bin/python -I - <<'E'
import pypdf,glob,os
r=pypdf.PdfReader(glob.glob('paper/*.pdf')[0])
for i,p in enumerate(r.pages):
    for im in p.images: open(f"{os.environ['TMPDIR']}/w/s{i}_{im.name.split('.')[0]}.png",'wb').write(im.data);print(im.name,len(im.data),i)
E
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

Result: not kept, because it reads the paper's text.

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/0ff0beb591bb31a8ccc064b743fbe401/dataviz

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

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q -p v/bin/python pillow; v/bin/python -c "
from PIL import Image;import glob
f=glob.glob('s0*')[0];im=Image.open(f);print(im.size);im.convert('RGB').resize((1100,int(1100*im.size[1]/im.size[0]))).save('s.png')"; grep -n -i -m12 "categorical\|slot\|#[0-9a-f]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/0ff0beb591bb31a8ccc064b743fbe401/dataviz/references/palette.md | cut -c1-220; cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],len(n['cells']))
for c in n['cells'][:6]+n['cells'][-2:]: print('---',c['cell_type'],c['metadata'],''.join(c['source'])[:1300])
E
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d)[:9000])"; ls questions | head -3; grep -c . schemas/entry.schema.json; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s.png"
}
```

```
(1289, 394)
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 59
--- markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
[... 178 more lines not kept]
```

Result: no output.

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

User's request (the only task message), essentially verbatim in its binding parts:

"You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory [ Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."

Target: paper doi:10.5334/cpsy.96 (Campbell et al. 2023, "Electrophysiological Markers of Aberrant Cue-Specific Exploration in Hazardous Drinkers"), OPENNEURO:ds004595. Claims file `claims/campbell-2023.yaml` decides what is tested: **do not change a claim's statement, expected values or criterion**. Method details it lacks come from the paper, citing the passage (step 1.6). "Read the files of the pinned snapshot (1.0.0, DOI 10.18112/openneuro.ds004595.v1.0.0) anonymously ... open each file at its urls[0] ... reading into memory. ... read only the parts of large recordings or images a claim needs. **Do not download files to disk, and do not read the bucket's unversioned keys**, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."

"Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push: the workflow commits your changes.**"

Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md = `pilot-20`; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52542501882". Date 2026-12-29.

"Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."

"Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."

"Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."

Time: run started 14:35 UTC, stopped at 19:35 UTC. Check `date -u` between steps. At 18:50 UTC stop analysing and finish (blocked `too_large` for untested, write record, run checks). Last clock reading: 15:14 UTC.

Mid-conversation system messages (repeated 4 times, still in force): commands were slow; make slow commands finish sooner; still run every test/check; split slow independent parts and run them at the same time in one tool call; scripts that check/measure should finish in about a minute unless longer is needed for reliability; don't overload the machine, damage the project or reduce reliability; before deleting something not created by me, look at it and ask first; still ask for authorization when normally would. Also system: keep the user updated when there is something to tell; use they/them for people whose pronouns are unstated; privacy (no user/project details to outside services); stay within the Bash sandbox (use $TMPDIR, not /tmp directly); do not commit sandbox placeholder files.

## 2. Key Technical Concepts

- Protocol pieces that matter: notebook order = Header (paper, dataset+version & why, text used, claims table) → `sanity`-tagged data check cell(s) → one section per tested claim (quote claim; result cells tagged `claim:<id>`; end with "**Result: ...**" conclusion whose every sentence is backed by printed numbers) → "## Summary" (table of claims/outcomes, how the analysis differs, dataset findings). `finding-<short-name>` tagged cells, short, self-contained, loading only what they need. No embedded numbers/large arrays/images, no figures from files; commit notebooks without outputs. Seeds only if random draws (none are used; everything here is deterministic; say so). Header should give the snapshot tag and the `id` of each file read (print from `bandit.files()`). If any outcome is not/partially reproduced, README.md and the notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Record: `attempts/campbell-2023-01.yaml` (schema_version 3; datasets with archive openneuro, id ds004595, version 1.0.0, doi 10.18112/openneuro.ds004595.v1.0.0, relation primary); one outcome per claim incl. blocked; `assumed: true` needs a deviation; `measured` in order of expected values; findings with kind, about (for selection_undocumented/other), severity for data findings, notebook + output tag (critical/major must have them), `versions` optional. entry.yaml relations: `openneuro:ds004595/1.0.0` uses_data, `doi:10.5334/cpsy.96` reproduces.
- Robust LMM (Koller 2016/robustlmm DAStau) reimplemented in Python; Satterthwaite df from REML; emmeans/emtrends normal contrasts; treatment coding of the authors' R code.
- POMDP port; EEG pipeline (0.1–20 Hz, average ref with recovered CPz, bad channel interpolation, FASTER-like epoch rejection, Picard ICA, VEOG-correlation component removal).

## 3. Files and Code Sections

Created by me (nothing pre-existing was modified):
- `entries/campbell-2023/rlmm.py` – finished: `SmoothHuber`, `_tau` (vectorised, 30-node quadrature, warm start), `reml`, `rlmer(y,X,groups,k_sigma=2.28,k=1.345)` (returns beta,cov,theta,sigma,df,we,wb,converged,n_iter), `design(alc,hd,cov=None,ref_hd=False)` (cols 1,non,grp,non:grp and ×covariate), `cell(alc,hd,slope,three,ref_hd)`, `contrast(fit,L)`→(est,se,p normal), `bh2(p1,p2)`, `coef_table(fit)` → [est,se,t,df,p_t,p_normal]. TODO: change default k_sigma to 1.345 (the main setting) or pass it explicitly, and update docstring to say 1.345 is main since it reproduces the printed SEs.
- `entries/campbell-2023/bandit.py` – finished: `files()`, `get(name)`, `table(name,**kw)`, `PLACE`, `BUTTON`, `SPLIT_CODES`, `trial_events(sub, participants)` (decodes sub-026/027/028 split codes), `load_trials()`, `insertions(g)` (one row per insertion×lag −1..4 with nov, best_/worst_ a–d, alc, chosen_alc, resp, tie, trial, ins; NB lag −1 rows compare to ids of trial i−1), `load_value_function()`, `pomdp`, `model_subject(vf,g)` (joint, sep, nll, fit dict with a/b_pearson/spearman_fitted/code, iev, fev, trials, order, cho), `add_q_rank(ins, models)` (reading e), `RENAME`, `_spline(...,terms=50,reg=1e-5)`, `process_eeg(sub,pid,onsets)`→(res DataFrame PID,trial,good,P3a_200,P3a_500,P3b_200,P3b_500; info dict bad,n_bad_epochs,n_ic,r_ic,r_eye; erp dict comp→trials×751 float32), `_job(args)` for `multiprocessing.Pool(4)`. Parameter `fit "code"` uses the non-alcohol weights for all, as authors' evalfit bug.
- Still to create: `requirements.in` (numpy, scipy, pandas, matplotlib, openpyxl, python-picard; numexpr not needed; check whether ipykernel is added by tooling, fouke's requirements.in lists only analysis packages), `entry.yaml`, `README.md`, `reproduce_campbell_2023.ipynb`, `attempts/campbell-2023-01.yaml`.
- Scratch (not in repo) in `$TMPDIR/w` (=/tmp/claude-1001/w): venv `v/bin/python` (numpy, scipy, pandas, matplotlib, picard, etc.), `get.py`, `files.json`, `amps.pkl` = (amplitudes concat DataFrame, info DataFrame) from the final pipeline, `beh.pkl` = (insertions I with hd, models), `p1.py` with the model-grid functions (`md`, `rows(base,pre,cue,out,shift)`, `beh(t,den,cue)`, `model(d,dv,amp,ks)`, `job`, contrasts CON HDcue/CTcue/avg/ALCgrp) that should be moved into the notebook or helper; `r1.py`, `b1.py`, `d1.py`, `rlmm_old.py`. The env var OMP/OPENBLAS threads=1 must be set before numpy import in the notebook.
- fouke entry format: entry.yaml fields schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks (path,title,runtime_minutes), helpers, related (id, relation uses_data / reproduces); notebook metadata kernelspec {'display_name':'Python 3','language':'python','name':'python3'}; cells use metadata {'tags':[...]}.
- README of entry: table of claims/outcomes, sentence on failure, checks made, files.
- Palette (dataviz skill was loaded): slot 1 #257de0 on white, text #191919 / #666666; read `/tmp/claude-1001/bundled-skills/2.1.354/0ff0beb591bb31a8ccc064b743fbe401/dataviz/references/palette.md` for slot 2 and further; default slots are prevalidated. Static figures: thin marks, legend, direct labels, one axis; render and look.

## 4. Errors and fixes

- `requests` missing in system python → made venv in $TMPDIR/w/v.
- One Bash call failed from a bwrap lock race when run in parallel; re-ran.
- AUD_allsubspomdpparamfit.csv does not parse (10 values printed with a 9-field format, so lines are shifted) → used `allsubsparams_aud.mat`.
- rlmer non-convergence for BONUS due to rounding in cached tau → vectorised version with 8-digit rounding converges (26 iterations); agrees with old within 7.5e-5; 4–5 times faster (≈1 s for a three-way model, 0.1 s for two-way).
- Six recordings name eye/mastoid channels FT9/FT10/TP9/TP10 (and EOG, SCR) → RENAME by index.
- Spline interpolation without ridge gave weights up to 21 (norm 50) and P3b trial SD 545 µV in 10625 → regularised (max weight 0.45); P3b SD then matched.
- A small table pickle (mega.pkl) had been written to TMPDIR; deleted; only derived results are kept there.
- User feedback: the repeated system notice on slow commands (see section 1).

## 5. Problem Solving: checks run and what they showed

Dataset: only snapshot 1.0.0 exists (2023-06-09), so it is the pinned one. 53 subjects (26 CTRL, 27 AUD). Snapshot holds the authors' code (R, MATLAB), trial table, POMDP values, per-subject table megadf_long.csv (55 PIDs; Rmd drops 10612 and 10651). No image ratings, no channel/epoch rejections, no derivatives. dataset ~8.1 GB of .fdt; channels.tsv have no status, types/units n/a.

Checks passed: trial table has 350 trials, 50 insertions (25 alcohol) per subject; events match the trial table on response, chosen image and feedback with 0 mismatches over all 53 (after decoding 3 subjects); no-response rate 2.97% (paper ≈2.97%); fdt sizes match durations; participants_info matches participants.tsv on age, BDI, AUDIT, education, group; POMDP port matches deposited trial values to 5e-8 (10600, 10628, 10659) and fitted coefficients to 4e-5, nll to 1e-7; all fits converged.

Robust model on the deposited table: with k_sigma 1.345 gives the paper's printed numbers (−0.416/0.083; −0.208 and 0.208/0.080, p .009; BONUS −0.126/0.060, p .041; −0.150/0.070, p .032; nb×P3a_post 0.155/0.068, p .026; HD alc−non 0.133/0.050, p .008; P3b −0.045/0.080, p .58; BONUS×P3a −0.117/0.040, avg 0.078/0.027 p .004, HD 0.117/0.040 p .0034, CTL 0.040/0.037 p .28; IEV×P3a −0.225/0.083, HD −0.178/0.061 p .0034; IEV×P3b 0.198/0.098 p .046, HD alc−non 0.171/0.074 p .021; HD−CTL alcohol 0.160/0.061). With 2.28: −0.414/0.077; BONUS p .0548; 0.1506/0.0645, etc. So the paper used the older robustlmm default and P3a_post, whereas the deposited Rmd sets P3a = P3a_ins (gives 0.080, p .21). Coding settled by code: alcohol reference; controls reference for Figure 2 models, hazardous drinkers for P3 models (signs then agree with the words). emtrends `pairwise ~ stim_type|Grp` = alc−non within group; `Grp|stim_type` for P3b-IEV; no FDR in code.

Deposited `pexplore_postins` matches rebuilt explore (inserted cue type; r .998); `pexploit_postins` could not be re-derived by any rule tried (best r .90, observed reward rate; ~25% exact). alc_pref not image ratings (per-subject −0.83..0.28; not simply a difference of listed columns; undocumented).

EEG (final pipeline, all 53, ~150 s with 4 processes, max child RSS 0.7–1.2 GB): 1–2 components removed, 1–18 epochs dropped; VEOG-vs-Fp1 correlation high in most, incl. renamed subs .65,.56,.43,.66,.46,.74. Correlation with deposited amplitudes post: P3a .62 (.66 with trial outlier removal), P3b .57 (.60); insertion P3a .59/.70, P3b .71/.71; SDs 1.3/1.4 vs 1.57/1.33.

### Results and planned outcomes per claim (main settings: k_sigma 1.345; cue type of inserted image; responded trials, tie reading d/c; P3 = post minus trial before insertion, baseline −200 to 0 (code), trial-level Mahalanobis on P3a & P3b <13.82, µV)
1. demographics-groups-matched: p age .655/.624/.872 (t/MW/Yuen), education .152/.307/.437, sex .875, tobacco .413, ethnicity .922, race .344; none <.05 → reproduced. Controls age 37.2(10.7), HD 38.5(9.59); edu 16.1/15.0. (tobacco/race p differ from printed .638/.231.)
2. audit-bdi-group-difference: means 1.308, 10.593, 4.615, 11.444; AUDIT p<.001 all tests; BDI p .019/.005/.025 → reproduced.
3. bdi-audit-correlation: rho .388, p .0455 (paper .445, .018), outside tolerance → partially_reproduced.
4. alcohol-image-ratings → blocked data_missing. 5. alcohol-ratings-audit-correlation → blocked data_missing (ratings not in snapshot; paper says all data are there).
6. fig2a-exploration-peaks: trial 0→1 CTRL .264→.403, HD .282→.420 (responded) → reproduced (also show denominator all).
7. fig2a-exploit-more-than-explore: MD a .045 (t1.05,p.30), b .014, c/d .061 (t 1.59, p .118; all trials .060, p .110), e .022; no reading p<.05 → not_reproduced. Deposited table: post-insertion −0.009; ins+post average .086, t 3.03, p .004 (possible source); value within tolerance but SE larger.
8. fig2a-explore-more-than-worst: a .220, b .249, c .295, d .119 (t 4.26, p 9e-5; all .116), e .256; all p<.001, all outside .064±.017 → partially_reproduced (measured .119).
9. fig2b-group-cue-interaction: −.424 (SE .092), p<.001 (a −.469, b −.400, e −.383; all-trials −.371 to −.449) all within tolerance; chosen-type reading −.04 to −.08, p>.3; deposited table settles inserted type → reproduced (not assumed).
10. fig2b-hd-explore-alcohol: −.237 (.087) p .006 (range −.19 to −.237, all p<.03) → reproduced. 11. fig2b-controls-explore-nonalcohol: .186 (.087) p .032 (range .18–.243) → reproduced. BH corrected also to show.
12. pomdp-fit-choice-correlation: reading a Pearson fitted .760 (SD .185), code's version .724 (SD .267); Spearman .741/.709; reading b .46–.48; groups p .77/.92 → reproduced (measured .724 or .760; deposited icorr mean ~.735–.737; 47 of 53 match exactly).
13. bonus-iev-coefficient-correlation: rho −.1925 p .167; −.298 p .030 → reproduced (separate fits: −.218/−.210, neither significant; code settles joint).
14. fig2c-bonus-group-cue-interaction: −.1259 (.060) p .0408 (t), .0358 (normal); k 2.28 −.1261 (.064) p .0548; separate fit opposite sign +.248 → reproduced, assumed (k_sigma = older default).
15. fig2c-hd-higher-alcohol-bonus: −.150 (.070) p .032 uncorrected, ~.064 BH → reproduced under reading b (p as printed), assumed.
16. fig2d-iev-no-difference: terms p .86, .72, .47; averaged effects p .997, .64 → reproduced (separate fit: average cue p .004).
17. fig3-p3a-three-way-choice: .099 (.083) p .236; none of 32 readings p<.05 (min p .166) → not_reproduced (assumed: artefact rules). Swap: rebuilt choices + deposited P3a .156 p .041; deposited choices + my P3a .108 p .177 → difference is from EEG cleaning.
18. fig3-hd-p3a-alcohol-exploration: HD alc−non .071 (.059) p .231; HD−CTL alcohol −.035 p .56; none p<.05 positive → not_reproduced.
19. p3b-not-related-to-choice: −.082 (.091) p .367 → reproduced (only the baseline-500 & pre=insertion-trial readings give p .012–.028), assumed.
20. fig4-bonus-p3a-stronger-alcohol: average .078 (p .017), HD-reference interaction size .118 (.046) p .011 → reproduced, assumed (pre=insertion trial readings fail; −500 baseline trial-outlier p .087).
21. fig4-bonus-p3a-hd-only: HD .118 p .011 (BH ~.021), CTL .038 p .407 → reproduced, assumed.
22. fig4-iev-p3a-three-way: −.318 (.093) p .001 (just outside −.227±.082; other outlier readings −.280,−.280,−.270 inside); HD alc−non −.190 p .004 (inside); HD−CTL alcohol −.231 p .001 → partially_reproduced under main reading, assumed; note the others.
23. fig5-iev-p3b-three-way: .239 (.101) p .020; HD−CTL alcohol .189 p .001 → reproduced, assumed. HD alc−non .160 p .024.
24. fig5-bonus-p3b-no-relation: terms p .574,.170,.417,.063 → reproduced, assumed; (−500 baseline three-way p .025, then HD slopes decide: show HD slopes per cue with BH).
25. figs1-response-time-insertion: insertion longest in all four (ms pre/ins/post: CTRL non 686/838/705, alc 705/804/734; HD non 697/778/700, alc 702/831/735) → reproduced.
(Depend-on: none of the dependencies are blocked.) Slight number changes (~1e-4) may arise with the final rlmm; final numbers come from the executed notebook.

### Findings to record
Data: (1) image ratings absent (data_missing, major); (2) events.tsv of sub-026,027,028 hold cue/feedback codes split in S (low 4 bits)+R (high 4 bits ×16) rows labelled STATUS, and "no response" (99) appears as a button press row ("S 3" with "R 6", labelled Left Button) (major); (3) events have no image identity, insertion or cue type; linked only through undocumented code/Model/model_dat_aud_bandit.csv via Original_ID (metadata_insufficient, major); (4) megadf_long.csv columns undocumented; pexploit cannot be re-derived, code for it not deposited (major); (5) six recordings (sub-004, 005, 020, 021, 022, 023) name eye/mastoid channels FT9/FT10/TP9/TP10 with scalp coordinates (and EOG/SCR) (metadata_error, major); (6) code/Model/*_aud_pomdp_itrl_values.txt: 350 rows although no-response trials are dropped, so trailing rows are left over from an earlier subject (e.g. 10628 350 vs 341, 10659 350 vs 333), rows not trial aligned, and BONUS columns of options 1 and 2 are swapped, no header (metadata_error, probably critical; needs a cell showing it, verify the stale rows equal an earlier subject's); (7) AUD_allsubspomdpparamfit.csv shifted lines (format_error, minor); (8) eeg.json: ground AFz (paper FPz, and AFz is also a recorded channel), MiscChannelCount 66, EOG/ECG 0, channel types n/a, coordsystem "This is a bug so just ignore" (minor); (9) rejected channels/epochs and ICA decompositions not deposited; BANDIT_ICAs.xlsx numbers refer to them (data_missing, major); (10) 9 of 27 hazardous drinkers are at or below the paper's AUDIT criterion (>7 men, >6 women) in the deposited scores, one with 3 (other, about data, minor; paper says re-assessed 18–32 months later).
Paper: code_mismatch P3a=P3a_ins in Rmd vs paper numbers from P3a_post; code_mismatch evalfit uses non-alcohol weights for alcohol images; code_mismatch Mahalanobis exclusion overwritten by the next loop, and no FDR in code (printed p uncorrected); paper_inconsistency "b = 0.04, SE = 0.037, p = 0.003" pairs the controls' estimate and SE with hazardous drinkers' p; Figure 3's 0.133 and Figure 5's 0.171 are alcohol minus non-alcohol within hazardous drinkers, not "relative to controls"; Figure 2A MD .063/t 2.73 not obtainable from deposited table's post-insertion columns; Supplemental Figure 1A/B (viewed: post-insertion alcohol ~.385 vs .425, non-alcohol ~.41 vs .41; controls insertion alc .23, non .29) does not match the trial data split by inserted cue type (controls .306 alc, .495 non) nor Figure 2B's group differences, and the pre-insertion bars show p(novel) .34–.36; methods_unavailable questions: which electrodes/epochs/components were rejected and by what rule; robustlmm version and settings (k for scales); rule for best alternative when reward probabilities tie and how pexploit was computed; how Figure 2A's t-tests were computed; baseline window; which variables in the Mahalanobis distance; which P3 (insertion or post-insertion) is final.
Reader questions: none believed necessary so far (claims file criterion for Fig 5/Fig 3 contrasts already covers readings).

Protocol points noted for the report: e.g. conflict between "Methods first, code as variant" and "reproduced if any reading of a reported number matches" (Figure 2C corrected vs uncorrected p); how to treat authors' derived tables in the dataset (used only as comparison/validation, not for outcomes) ; whether a rule is "assumed" when deposited data settle it; seeds not applicable when everything is deterministic; step numbering "step 6" in some references actually meaning 1.6.

## 6. All user messages
- The single task message (content in section 1), including the constraints: do not download files to disk; do not read the bucket's unversioned keys; do not commit or push; do not change claims; do not read docs/pilot-notes.md or other attempts; do not verify own work; run commands in foreground; time limits.
- No other user-typed messages. (System reminders in between: speed-of-commands notices, task-tool nudges, "keep the user updated". The dataviz skill text was loaded by my Skill call.)

## 7. Pending Tasks
1. Move P3 model/reading grid functions from `$TMPDIR/w/p1.py` into the helper (or notebook).
2. Write `entries/campbell-2023/reproduce_campbell_2023.ipynb` (build with a generator script, no outputs), `requirements.in`, `entry.yaml`, `README.md`.
3. Write `attempts/campbell-2023-01.yaml` (no ": " inside plain scalars, no em dashes, no "rather").
4. `python tools/entry.py lock entries/campbell-2023`, then `all`; tool needs pyyaml, jsonschema, nbformat for `python` (check system python has them). Read executed copy, confirm conclusions match numbers.
5. `python tools/entry.py handover entries/campbell-2023`.
6. Final report in the requested four-part format. No commit.

## 8. Current Work
All analyses have been explored and every claim's result is known; I had just checked the supplement figure, the palette, the fouke notebook format, and the attempt schema, and was about to write the notebook. Estimated notebook runtime: EEG ~2.5–3 min with Pool(4), POMDP ~3 s, model grid: 192 three-way fits × ~1 s / 4 processes ≈ 1 min.

## 9. Optional Next Step
Continue as stated in my last message: "A quick look at the supplement figure and the palette, then I'll write the notebook." Next: finalise the helper with the grid functions, generate the notebook, entry files and record, then lock/all/handover, checking `date -u` along the way.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

I'll re-read my helpers, the claims file and the protocol so the notebook matches them.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat docs/protocol.md | sed -n '1,400p'
```

```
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
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat claims/campbell-2023.yaml
```

```
<persisted-output>
Output too large (51.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f/tool-results/bic8xcgny.txt

Preview (first 2KB):
# Claims for Campbell et al. (2023), "Electrophysiological Markers of Aberrant Cue-Specific
# Exploration in Hazardous Drinkers", Computational Psychiatry 7(1), doi:10.5334/cpsy.96, on
# OpenNeuro ds004595.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC11104413, open access JATS, flattened),
# with main text, Methods and figure legends, and the supplement (Supplemental Table 1 and
# Supplemental Figure 1, PDF). The images of Figures 1 to 5 were not supplied. No expected value
# below comes from them, but the scale of their axes could not be checked.
#
# Code: the paper links no code repository. It says that all data and code are in the dataset
# itself (OpenNeuro ds004595). A reader does not open the dataset's files, so the code was NOT
# read. Every detail named as open below is open in the text. Where the deposited code settles
# one, that code is the paper's own and comes next after the Methods (protocol, Reader, step 2).
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat entries/campbell-2023/bandit.py; cat entries/campbell-2023/rlmm.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat p1.py; echo =======; cat r1.py | head -150; echo ======; cat b1.py | head -200; echo =====; cat d1.py | head -80
```

```
"""Three-armed bandit with alcohol cues: OpenNeuro ds004595, snapshot 1.0.0 (openneuro:ds004595/1.0.0).

Loads the snapshot's files into memory from their pinned addresses, rebuilds the trials, the POMDP
of the paper and the P3 amplitudes. Where a parameter comes from is said beside it. "Code" is the
authors' own code, which the paper says is deposited with the data (folder code/ of the snapshot).
"""
import io
import json
import time
import urllib.request

import numpy as np
import pandas as pd
import scipy.io
from scipy import optimize, signal, stats

DATASET, TAG = "ds004595", "1.0.0"
QUERY = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
_files = {}
[... 653 more lines not kept]
```

```
import os,sys;os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/campbell-2023')
import bandit as B,rlmm as L,pandas as pd,numpy as np,pickle,time,itertools
from multiprocessing import Pool
A,info=pickle.load(open('amps.pkl','rb'));I,mod=pickle.load(open('beh.pkl','rb'))
def md(z):  # Mahalanobis distance squared
    z=z-z.mean(0);return np.einsum('ij,jk,ik->i',z,np.linalg.inv(np.cov(z.T)),z)
def rows(base,pre,cue,out,shift=1):
    a=A.copy();a['a'],a['b']=a[f'P3a_{base}'],a[f'P3b_{base}'];a=a[a.good]
    x=I[I.lag==shift]
    if out=='trial':
        k=np.concatenate([md(g[['a','b']].values)<13.82 for _,g in a.groupby('PID',sort=False)]);a=a[k]
    a=a.set_index(['PID','trial'])[['a','b']]
    x=x.assign(c=x.alc if cue=='ins' else x.chosen_alc).dropna(subset=['c'])
    po=x.join(a,on=['PID','trial'])
    q=x.assign(trial=x.ins-1 if pre=='before' else x.ins).join(a,on=['PID','trial'])
    r=(po.groupby(['PID','c'])[['a','b']].mean()-q.groupby(['PID','c'])[['a','b']].mean())
    return r
def beh(t,den,cue):
    y=I[(I.lag==1)&(I.resp|(den=='all'))].dropna(subset=['best_'+t]);y=y.assign(c=y.alc if cue=='ins' else y.chosen_alc,nb=y.nov-y['best_'+t]).dropna(subset=['c'])
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n '395,900p' docs/protocol.md
```

```
dataset's page links to it, as a claim's outcome links to the cell that
tests it.

### 3. Write the entry

An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n '28,430p' claims/campbell-2023.yaml
```

```
# images (half alcohol) each replaced one option, 5 to 9 trials apart (M 6.86, SD 1.63). Reward
# probabilities were 0.2, 0.5 or 0.8, with at most two options sharing one.
# EEG has 64 channels (Brain Vision, 500 Hz, 0.01 to 100 Hz, reference CPz, ground FPz), with EKG
# and VEOG.
#
# Definitions the criteria share are written out in full in the first claim that needs them and
# referred to by claim id afterwards:
#   behaviour measure and robust model   fig2b-group-cue-interaction
#   POMDP coefficients                   fig2c-bonus-group-cue-interaction
#   P3a and P3b amplitudes               fig3-p3a-three-way-choice
#
# Tolerances: for a model estimate b the tolerance is the standard error printed with it, the
# paper's own uncertainty. Elsewhere it is 10% of the value, except where a reason is given.
#
# Points in the paper's numbers that bear on the criteria (arithmetic on the printed values only):
#   - b = 0.04, SE = 0.037, p = 0.003 (BONUS by P3a in HD) cannot all be right, as 0.04/0.037
#     gives p of about 0.28. Under treatment coding the cue type by P3a coefficient (-0.116,
#     SE 0.039) is the cue difference in the reference group. The average over groups is 0.078, so
#     the other group's difference is 2 x 0.078 - 0.116 = 0.04, the printed value. So one group has
#     0.116 (0.116/0.039 gives p of about 0.003) and the other 0.04, not significant. The text gives
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n '430,900p' claims/campbell-2023.yaml
```

```
mentions. Spearman correlation over the
    53 participants, per cue type, with the coefficients of fig2c-bonus-group-cue-interaction.
    Reproduced when both values are within tolerance and only the non-alcohol one has p < 0.05.
    Partially reproduced when the pattern of significance and the negative signs hold but a value
    is outside tolerance.
- id: fig2c-bonus-group-cue-interaction
  statement: Exploration BONUS coefficients depended on the interaction of group and cue type.
  source: Results, Increased Exploration BONUS for Alcohol Cues in Hazardous Drinkers; Figure 2C
  quote: We found that BONUS values were predicted by a two-way interaction between group and cue type
    (b = –0.126, SE = 0.059, p = 0.038)
  statistics:
  - about: group by cue type on BONUS
    test: robust linear mixed effects model
    statistic: b = -0.126, SE = 0.059
    p: 0.038
    n: 27 hazardous drinkers and 26 controls
  expected:
    quantity: group by cue type coefficient on BONUS, oriented as (control minus hazardous drinker)
      for alcohol minus the same for non-alcohol
    value: -0.126
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 2500 entries/fouke-2025/README.md; grep -n "python" entries/fouke-2025/entry.yaml; cat .python-version 2>/dev/null; python3 -c "import yaml,jsonschema,nbformat;print('ok')"; python tools/entry.py --help | head -30; cat docs/archives/openneuro.md | head -60; sed -n 1,45p attempts/fouke-2025-01.yaml; cat papers/datasets/campbell-2023.yaml; ls ~/work/encore-registry/encore-registry/paper | head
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
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > f1.py <<'E'
import sys;sys.path.insert(0,'entries/campbell-2023')
import bandit as B,re,numpy as np,pandas as pd,io
F=B.files();print(len(F),[f for f in F if not re.match(r'sub-\d+/',f)])
print([k for k in F if re.search('rating|IAPS|image',k,re.I)][:20])
for n in F:
    if n.endswith('.Rmd') or n.endswith('.R'):
        for i,l in enumerate(B.get(n).decode('utf8','replace').splitlines(),1):
            if re.search(r'P3a ?(<-|=)|P3a_ins|mahal|13\.8|fdr|adjust|rating|pexploit',l,re.I): print(n[-22:],i,l.strip()[:170])
for n in F:
    if n.endswith('noveltyMDPfloats_aud.m') or n.endswith('evalfit.m') or 'hogeveen' in n: 
        T=B.get(n).decode('utf8','replace').splitlines();print(n,len(T))
        for i,l in enumerate(T,1):
            if re.search(r'evalfit|beta\(|params\(|itrl|fprintf|dlmwrite',l): print(i,l.strip()[:170])
x=B.get([k for k in F if k.endswith('AUD_allsubspomdpparamfit.csv')][0]).decode().splitlines();print(len(x),x[:4])
v=[k for k in F if 'itrl' in k];print(len(v),v[:4])
def it(k): return [l.split() for l in B.get(k).decode().splitlines()]
for k in v[:3]: a=it(k);print(k,len(a),a[0],a[-1])
e=B.table('sub-026/eeg/sub-026_task-ThreeArmedBandit_events.tsv',sep='\t');print(e.head(8).to_string());print(B.table('sub-001/eeg/sub-001_task-ThreeArmedBandit_events.tsv',sep='\t').head(6).to_string())
print(e.value.value_counts().head(20).to_dict())
print(B.get('sub-001/eeg/sub-001_task-ThreeArmedBandit_eeg.json').decode()[:1500])
c=[k for k in F if 'coordsystem' in k][0];print(B.get(c).decode()[:500])
ic=[k for k in F if 'ICA' in k];print(ic);print(B.table(ic[0]).head(3).to_string())
E
v/bin/python f1.py; ls /tmp/claude-1001/w | head -50
```

```
652 ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'stimuli/BANDIT_AUDGC.m', 'stimuli/support files/BANDIT_INSTRUCTIONS.m', 'stimuli/support files/BANDIT_PRACTICE.m', 'stimuli/support files/BANDIT_SETUP.m', 'stimuli/support files/BANDIT_TRAINING.m', 'stimuli/support files/Shuffle_CRCL.m', 'stimuli/support files/more alc images/15-pairings-portland-oregon-YELPWINE0118.jpg', 'stimuli/support files/more alc images/1567787212630_1920x1080_thumbnail.jpg', 'stimuli/support files/more alc images/170124172417-lny-baijiu-101-2.jpg', 'stimuli/support files/more alc images/190722120143-12-best-beer-cities-jack-black.jpg', 'stimuli/support files/more alc images/1b373533b814df34cb6727d12f2fca39.jpg', 'stimuli/support files/more alc images/3a014c39209df985df03f72a22818e93.jpg', 'stimuli/support files/more alc images/5b384ed6c89da.image.jpg', 'stimuli/support files/more alc images/BebJSf.jpg', 'stimuli/support files/more alc images/Corona.jpg', 'stimuli/support files/more alc images/IMG_6025.jpg', 'stimuli/support files/more alc images/RITAS_Spritz.jpg', 'stimuli/support files/more alc images/Thumbs.db', 'stimuli/support files/more alc images/beermug.jpg', 'stimuli/support files/more alc images/beertap.jpg', 'stimuli/support files/more alc images/boxwine.jpg', 'stimuli/support files/more alc images/difference-between-bourbon-and-whiskey.jpg', 'stimuli/support files/more alc images/image-2.jpg', 'stimuli/support files/more alc images/images-2.jpeg', 'stimuli/support files/more alc images/images-3.jpeg', 'stimuli/support files/more alc images/images.jpeg', 'stimuli/support files/more alc images/jpeg.jpg', 'stimuli/support files/more alc images/longview-wines.jpg', 'stimuli/support files/more alc images/marg.jpg', 'stimuli/support files/more alc images/pinacolada.jpg', 'stimuli/support files/more alc images/slider-beer.jpg', 'stimuli/support files/more alc images/sour-saison-pour-1.jpg', 'stimuli/support files/more alc ima
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > f2.py <<'E'
import sys;sys.path.insert(0,'entries/campbell-2023')
import bandit as B,re,numpy as np,pandas as pd,io
from concurrent.futures import ThreadPoolExecutor
F=B.files();P=B.table('participants.tsv',sep='\t');T=B.load_trials()
n=sorted(k for k in F if k.endswith('itrl_values.txt'))
with ThreadPoolExecutor(8) as ex: V=dict(zip([int(k.split('/')[-1][:5]) for k in n],ex.map(lambda k:np.loadtxt(io.BytesIO(B.get(k))),n)))
R=T[T.chosen_ID!=0].groupby('PID').size()
prev=None;out=[]
for p in V:
    v=V[p];r=int(R.get(p,-1));fev=v[:,12:15];b=fev-fev.mean(1,keepdims=True);bn=v[:,8:11]
    src=[q for q in V if q<p and len(V[q])>=len(v) and len(v)>r and np.allclose(V[q][r:len(v)],v[r:])]
    out.append((p,len(v),r,src[-1] if src else None,np.abs(b[:r]-bn[:r]).max(),np.abs(b[:r][:,[0,2,1]]-bn[:r]).max(),p in set(P.Original_ID)))
o=pd.DataFrame(out,columns='pid rows resp src asis swap inds'.split());print(o.to_string())
for i,l in enumerate(B.get('code/Model/hogeveen_fitmdp_aud_v2.m').decode().splitlines(),1): print(i,l)
for f in('code/GC_Bandit_Step3_Aggregate.m','code/GC_Bandit_Step2_ERP_TF_Analyses.m'):
    for i,l in enumerate(B.get(f).decode('latin1').splitlines(),1):
        if re.search('mahal|13\.8|chi2',l,re.I): print(f,i,l.strip()[:200])
r=B.get('code/Analysis scripts in R/aud_bandit.Rmd').decode().splitlines()
for i,l in enumerate(r[25:260],26): print(i,l[:190])
E
v/bin/python f2.py
```

```
/tmp/claude-1001/w/f2.py:17: SyntaxWarning: invalid escape sequence '\.'
  if re.search('mahal|13\.8|chi2',l,re.I): print(f,i,l.strip()[:200])
      pid  rows  resp      src      asis      swap   inds
0   10600   304   304      NaN  0.110067  0.030278   True
1   10601   334   334      NaN  0.118942  0.029501   True
2   10602   348   348      NaN  0.124976  0.029945   True
3   10603   349   349      NaN  0.109057  0.027853   True
4   10604   349   331  10603.0  0.103360  0.029987   True
5   10605   350   350      NaN  0.112703  0.029954   True
6   10606   350   348  10605.0  0.115897  0.031571   True
7   10607   350   344  10606.0  0.098718  0.023349   True
8   10608   350   345  10607.0  0.111845  0.028815   True
9   10609   350   347  10608.0  0.113123  0.028913   True
10  10610   350   341  10609.0  0.111344  0.031147   True
11  10611   350   350      NaN  0.112445  0.027692   True
12  10612   350   347  10611.0  0.121875  0.031021  False
13  10613   350   342  10612.0  0.116527  0.028178   True
14  10614   350   346  10613.0  0.114567  0.030171   True
15  10615   350   339  10614.0  0.115142  0.029923   True
16  10616   350   329  10615.0  0.120614  0.031093  False
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > f3.py <<'E'
import sys;sys.path.insert(0,'entries/campbell-2023')
import bandit as B,re
L=B.get('code/GC_Bandit_Step2_ERP_TF_Analyses.m').decode('latin1').splitlines()
for i in list(range(60,110))+list(range(285,400)): print(i+1,L[i][:170])
L=B.get('code/Analysis scripts in R/aud_bandit.Rmd').decode().splitlines()
for i,l in enumerate(L,1):
    if re.search('emtrends|emmeans\(|relevel|rlmer\(',l): print(i,l[:200])
print(B.table('code/Analysis scripts in R/megadf_long.csv').head(3).T.to_string())
print([ (c) for c in B.table('code/participants_info.xlsx').columns])
print(B.table('code/BANDIT_ICAs.xlsx',header=None).to_string()[:3000])
E
v/bin/python f3.py
```

```
Exit code 1
/tmp/claude-1001/w/f3.py:7: SyntaxWarning: invalid escape sequence '\('
  if re.search('emtrends|emmeans\(|relevel|rlmer\(',l): print(i,l[:200])
61                 POSTPROC_EVENTS(epochi,5)=EEG.epoch(epochi).FB;  % 200=Pun,  201=Rew
62                 POSTPROC_EVENTS(epochi,6)=EEG.epoch(epochi).FBlat;
63                 POSTPROC_EVENTS(epochi,7)=EEG.epoch(epochi).Insertion;  % 0=Repeat, 1=NON, 2=ALC
64                 POSTPROC_EVENTS(epochi,8)=EEG.epoch(epochi).IDselected; % <200=NON,  >=200=ALC
65                 POSTPROC_EVENTS(epochi,9)=EEG.epoch(epochi).IDoptimality;
66                 POSTPROC_EVENTS(epochi,10)=EEG.epoch(epochi).AggPoints;
67             end
68        
69             % &&&&&&&&&&&&&&& Cue Condis
70             
71             % Pre-Insertion
72             POSTPROC_EVENTS(:,11) = [POSTPROC_EVENTS(2:end,7);0]; 
73          
74             % Post-Insertion
75             POSTPROC_EVENTS(:,12) = [0;POSTPROC_EVENTS(1:end-1,7)];
76             
77             % Insertion + 1
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/list(range(60,110))+list(range(285,400))/[]/; s/re.search(\x27/re.search(r\x27/' f3.py; v/bin/python f3.py; grep -n -i "outlier\|mahal\|deposit\|openneuro\|visual\|average ref\|baseline" ~/work/encore-registry/encore-registry/paper/10.5334-cpsy.96.txt | cut -c1-900; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

All the evidence is in hand, so I'm writing the readings helper and the notebook now.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/campbell-2023
sed -i 's/def rlmer(y, X, groups, k_sigma=2.28,/def rlmer(y, X, groups, k_sigma=1.345,/' rlmm.py
python3 - <<'E'
p='rlmm.py';s=open(p).read()
a="""  tuning constant of the scale weights is k_sigma. robustlmm 3.x uses 2.28 by default and earlier
  versions 1.345; both are run in the notebook;
"""
b="""  tuning constant of the scale weights is k_sigma. robustlmm 3.x uses 2.28 by default and earlier
  versions 1.345; both are run in the notebook. ASSUMPTION: 1.345 is the main setting, because on
  the table the authors deposited it gives the standard errors the paper prints and 2.28 does not;
"""
assert a in s;open(p,'w').write(s.replace(a,b))
E
cat > readings.py <<'E'
"""The readings of the claims file's criteria, run on the trials and amplitudes of bandit.py.

Main readings, and where each comes from:
- cue type: that of the inserted image (Results, "in response to the presentation of each novel cue
  type"; code/GC_Bandit_Step2_ERP_TF_Analyses.m averages by the type of the insertion);
- pre-insertion trial: the trial before the insertion (Figure 1B legend; the same code);
- baseline: -200 to 0 ms (the same code, B1 and B2; the paper gives no window);
- outliers: trials whose P3a and P3b (two predictors) lie at a squared Mahalanobis distance above
  13.82 within a participant (Methods, Modeling Approach and Outlier Removal: "ERP trial outliers");
- best alternative: with tied reward probabilities a choice of either counts. ASSUMPTION: the paper
  does not say; it is the reading nearest its definition, as both have the highest probability;
- denominator: trials with a response. ASSUMPTION; all trials are run as a variant.
"""
import itertools
import multiprocessing as mp

import numpy as np
import pandas as pd

import rlmm

CUTOFF = 13.82
OUTLIERS = {"trial": "trials, P3a and P3b", "none": "none", "row": "rows, P3a and P3b",
            "row_dv": "rows, amplitude and outcome", "trial_dv": "trials, amplitude and choice"}
MAIN = dict(base="200", pre="before", cue="inserted", out="trial", tie="c", den="responded")


def md2(z):
    """Squared Mahalanobis distance of each row from the mean of the rows."""
    z = np.asarray(z, float)
    z = z - z.mean(0)
    return np.einsum("ij,jk,ik->i", z, np.linalg.inv(np.cov(z.T)), z)


def behaviour(ins, tie="c", den="responded", cue="inserted"):
    """Explore minus exploit on the first trial after an insertion, per participant and cue type."""
    y = ins[(ins.lag == 1) & (ins.resp | (den == "all"))].dropna(subset=["best_" + tie])
    y = y.assign(c=y.alc if cue == "inserted" else y.chosen_alc, nb=y.nov - y["best_" + tie])
    y = y.dropna(subset=["c"])
    return y.groupby(["PID", "c"]).agg(nb=("nb", "mean"), nov=("nov", "mean"), n=("nb", "size"))


def amplitudes(amp, ins, base="200", pre="before", cue="inserted", out="trial", shift=1, tie="c", comp="P3a"):
    """P3a and P3b of the post-insertion trial (shift 1) or the insertion trial (shift 0) minus the
    pre-insertion trial, per participant and cue type, in microvolts."""
    a = amp[amp.good].assign(P3a=lambda d: d["P3a_" + base], P3b=lambda d: d["P3b_" + base])
    if out == "trial":
        a = a[np.concatenate([md2(g[["P3a", "P3b"]]) < CUTOFF for _, g in a.groupby("PID", sort=False)])]
    a = a.set_index(["PID", "trial"])[["P3a", "P3b"]]
    x = ins[ins.lag == shift]
    x = x.assign(c=x.alc if cue == "inserted" else x.chosen_alc).dropna(subset=["c"])
    po = x.join(a, on=["PID", "trial"])
    if out == "trial_dv":  # the choice of a trial: 1 novel, -1 best alternative, 0 worst
        po["ch"] = po.nov - po["best_" + tie]
        k = po[[comp, "ch"]].notna().all(axis=1)
        far = pd.concat([pd.Series(md2(g[[comp, "ch"]]) >= CUTOFF, g.index) if g.ch.std() > 0 else
                         pd.Series(False, g.index)
                         for _, g in po.reset_index(drop=True)[k.to_numpy()].groupby("PID")])
        po = po.reset_index(drop=True)
        po.loc[far.index[far], ["P3a", "P3b"]] = np.nan
    pr = x.assign(trial=x.ins - 1 if pre == "before" else x.ins).join(a, on=["PID", "trial"])
    g = ["PID", "c"]
    return po.groupby(g)[["P3a", "P3b"]].mean() - pr.groupby(g)[["P3a", "P3b"]].mean()


def _slope(alc, hd):
    return rlmm.cell(alc, hd, slope=True, three=True, ref_hd=True)


SLOPES = {"HD alc": _slope(1, 1), "HD non": _slope(0, 1), "CTL alc": _slope(1, 0), "CTL non": _slope(0, 0)}
CONTRASTS = {
    "HD alc-non": SLOPES["HD alc"] - SLOPES["HD non"],
    "CTL alc-non": SLOPES["CTL alc"] - SLOPES["CTL non"],
    "mean alc-non": (SLOPES["HD alc"] - SLOPES["HD non"] + SLOPES["CTL alc"] - SLOPES["CTL non"]) / 2,
    "alc HD-CTL": SLOPES["HD alc"] - SLOPES["CTL alc"],
    "non HD-CTL": SLOPES["HD non"] - SLOPES["CTL non"]}


def three_way(d, dv, comp, k_sigma=1.345):
    """Robust model dv ~ cue * group * amplitude + (1 | participant), one row per participant and cue.

    Reference levels are alcohol and hazardous drinkers, as in the authors' chunks for the P3, so a
    positive three-way term means that the slope for alcohol relative to non-alcohol is greater in
    hazardous drinkers. With controls as the reference group the same term has the opposite sign.
    """
    d = d.dropna(subset=[dv, comp]).reset_index()
    X = rlmm.design(d.c, d.hd, d[comp].to_numpy(), ref_hd=True)
    f = rlmm.rlmer(d[dv].to_numpy(), X, d.PID.to_numpy(), k_sigma)
    k = rlmm.coef_table(f)
    r = dict(n=len(d), b=k[7, 0], se=k[7, 1], df=k[7, 3], p=k[7, 4], b_std=k[7, 0] * d[comp].std(),
             converged=f["converged"], low_weight=int((f["we"] < 0.5).sum()))
    r["terms"] = {n: k[i][[0, 1, 4]] for i, n in zip((4, 5, 6, 7), ("P3", "cue x P3", "group x P3", "three-way"))}
    g = rlmm.design(d.c, d.hd, d[comp].to_numpy(), ref_hd=False)
    k2 = rlmm.coef_table(rlmm.rlmer(d[dv].to_numpy(), g, d.PID.to_numpy(), k_sigma))
    r["terms_ctl"] = {n: k2[i][[0, 1, 4]] for i, n in zip((4, 5, 6, 7), r["terms"])}
    r["slopes"] = {n: rlmm.contrast(f, L) for n, L in SLOPES.items()}
    r["con"] = {n: rlmm.contrast(f, L) for n, L in CONTRASTS.items()}
    return r


_shared = {}


def _job(z):
    base, pre, cue, out, dv, comp, tie, den, shift, ks = z
    s = _shared
    d = amplitudes(s["amp"], s["ins"], base, pre, cue, out, shift, tie, comp).join(s["coef"])
    d = d.join(behaviour(s["ins"], tie, den, cue)).join(s["hd"], on="PID").dropna(subset=["P3a", "P3b", dv])
    n0 = len(d)
    if out == "row":
        d = d[md2(d[["P3a", "P3b"]]) < CUTOFF]
    if out == "row_dv":
        d = d[md2(d[[comp, dv]]) < CUTOFF]
    r = three_way(d, dv, comp, ks)
    return dict(base=base, pre=pre, cue=cue, out=out, dv=dv, comp=comp, tie=tie, den=den, shift=shift,
                k_sigma=ks, dropped=n0 - len(d), **r)


def grid():
    """Every combination of the open readings for each outcome and component, then variants of the
    main reading in the settings that are not crossed."""
    G, m = [], MAIN
    pairs = list(itertools.product(("nb", "BONUS", "IEV"), ("P3a", "P3b")))
    for dv, comp in pairs:
        outs = ["trial", "none", "row", "row_dv"] + (["trial_dv"] if dv == "nb" else [])
        for base, pre, cue, out in itertools.product(("200", "500"), ("before", "insertion"),
                                                     ("inserted", "chosen"), outs):
            G.append((base, pre, cue, out, dv, comp, "c", "responded", 1, 1.345))
        G.append((m["base"], m["pre"], m["cue"], m["out"], dv, comp, "c", "responded", 1, 2.28))
        G.append((m["base"], m["pre"], m["cue"], m["out"], dv, comp, "c", "responded", 0, 1.345))
    for comp in ("P3a", "P3b"):
        for tie, den in (("a", "responded"), ("b", "responded"), ("e", "responded"), ("c", "all")):
            G.append((m["base"], m["pre"], m["cue"], m["out"], "nb", comp, tie, den, 1, 1.345))
        G.append((m["base"], m["pre"], m["cue"], m["out"], "nov", comp, "c", "responded", 1, 1.345))
    return G


def run_grid(amp, ins, coef, hd, processes=4):
    """Fit the grid in parallel (forked, so that the workers share the trials)."""
    _shared.update(amp=amp, ins=ins, coef=coef, hd=hd)
    with mp.get_context("fork").Pool(processes) as pool:
        return pd.DataFrame(pool.map(_job, grid(), chunksize=2))
E
cat > $TMPDIR/w/t6.py <<'E'
import os,sys;os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/campbell-2023')
import readings as R,pickle,pandas as pd,time
A,info=pickle.load(open('amps.pkl','rb'));I,mod=pickle.load(open('beh.pkl','rb'))
C=pd.DataFrame([(p,float(a),*m['joint'][[2*a,2*a+1]]) for p,m in mod.items() for a in(0,1)],columns='PID c IEV BONUS'.split()).set_index(['PID','c'])
hd=I.drop_duplicates('PID').set_index('PID').hd
t=time.time();G=R.run_grid(A,I,C,hd);print(time.time()-t,len(G),G.converged.mean());G.to_pickle('grid.pkl')
g=G.assign(HD=G.con.map(lambda c:c['HD alc-non']),AL=G.con.map(lambda c:c['alc HD-CTL']))
print(g[(g.base=='200')&(g.pre=='before')&(g.cue=='inserted')][['out','dv','comp','tie','den','shift','k_sigma','n','dropped','b','se','p']].round(3).to_string())
for k,x in g.groupby(['dv','comp']): print(k,'main p',x.p.iloc[0].round(3),'p<.05',(x.p<.05).sum(),len(x), 'min',x.p.min().round(3))
E
cd $TMPDIR/w; v/bin/python t6.py; date -u
```

```
186.23122000694275 230 1.0
          out     dv comp tie        den  shift  k_sigma    n  dropped      b     se      p
0       trial     nb  P3a   c  responded      1    1.345  106        0  0.099  0.083  0.236
1        none     nb  P3a   c  responded      1    1.345  106        0  0.045  0.080  0.576
2         row     nb  P3a   c  responded      1    1.345  104        2  0.048  0.085  0.574
3      row_dv     nb  P3a   c  responded      1    1.345  106        0  0.045  0.080  0.576
4    trial_dv     nb  P3a   c  responded      1    1.345  106        0  0.077  0.082  0.347
40      trial     nb  P3a   c  responded      1    2.280  106        0  0.080  0.080  0.319
41      trial     nb  P3a   c  responded      0    1.345  106        0  0.062  0.077  0.424
42      trial     nb  P3b   c  responded      1    1.345  106        0 -0.082  0.091  0.367
43       none     nb  P3b   c  responded      1    1.345  106        0 -0.040  0.086  0.645
44        row     nb  P3b   c  responded      1    1.345  104        2 -0.081  0.088  0.358
45     row_dv     nb  P3b   c  responded      1    1.345  106        0 -0.040  0.086  0.645
46   trial_dv     nb  P3b   c  responded      1    1.345  106        0 -0.040  0.087  0.647
82      trial     nb  P3b   c  responded      1    2.280  106        0 -0.077  0.087  0.379
83      trial     nb  P3b   c  responded      0    1.345  106        0 -0.004  0.075  0.953
84      trial  BONUS  P3a   c  responded      1    1.345  106        0  0.080  0.065  0.221
85       none  BONUS  P3a   c  responded      1    1.345  106        0  0.084  0.059  0.158
86        row  BONUS  P3a   c  responded      1    1.345  104        2  0.100  0.061  0.106
87     row_dv  BONUS  P3a   c  responded      1    1.345  106        0  0.084  0.059  0.158
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/campbell-2023
python3 - <<'E'
s=open('readings.py').read()
a=s.index("    g = rlmm.design(d.c, d.hd, d[comp].to_numpy(), ref_hd=False)");b=s.index('    r["slopes"]')
s=s[:a]+'''    if both_references:  # the same model with controls as the reference group
        g = rlmm.design(d.c, d.hd, d[comp].to_numpy(), ref_hd=False)
        k2 = rlmm.coef_table(rlmm.rlmer(d[dv].to_numpy(), g, d.PID.to_numpy(), k_sigma))
        r["terms_ctl"] = {n: k2[i][[0, 1, 4]] for i, n in zip((4, 5, 6, 7), r["terms"])}
'''+s[b:]
s=s.replace("def three_way(d, dv, comp, k_sigma=1.345):","def three_way(d, dv, comp, k_sigma=1.345, both_references=False):")
s=s.replace("    r = three_way(d, dv, comp, ks)\n","    main = (base, pre, cue, out, tie, den) == tuple(MAIN.values()) and shift == 1 and ks == 1.345\n    r = three_way(d, dv, comp, ks, both_references=main)\n")
open('readings.py','w').write(s)
E
sed -n 15,75p /tmp/claude-1001/bundled-skills/2.1.354/0ff0beb591bb31a8ccc064b743fbe401/dataviz/references/palette.md
cd $TMPDIR/w; v/bin/python t6.py | head -1; grep -n "python_version\|3\.1[0-9]" ~/work/encore-registry/encore-registry/tools/entry.py | head; ls ~/work/encore-registry/encore-registry/entries | head -30
```

````
```css
.viz-root {
  color-scheme: light;
  --surface-1:      #ffffff;   /* chart surface */
  --text-primary:   #191919;
  --text-secondary: #666666;
  --series-1:       #257de0;   /* categorical slot 1 */
  /* ...only the roles this chart uses */
}
@media (prefers-color-scheme: dark) {
  :root:where(:not([data-theme="light"])) .viz-root {
    color-scheme: dark;
    --surface-1:      #191919;
    --text-primary:   #efefef;
    --text-secondary: #9c9c9c;
    --series-1:       #338ced;
  }
}
:root[data-theme="dark"] .viz-root {
  color-scheme: dark;
[... 74 more lines not kept]
````

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/nb; cd $TMPDIR/w/nb; cat > code.py <<'E'
#%% setup
import os
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"  # many small fits, in parallel processes
import multiprocessing as mp
import time
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import bandit
import readings
import rlmm

pd.set_option("display.width", 230, "display.max_columns", 40, "display.max_rows", 400)
BLUE, ORANGE, INK, GREY = "#257de0", "#f47230", "#191919", "#666666"
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": GREY, "axes.labelcolor": INK, "text.color": INK,
                     "xtick.color": GREY, "ytick.color": GREY, "legend.frameon": False, "figure.dpi": 110})
started = time.time()

files = bandit.files()
people = bandit.table("participants.tsv", sep="\t")
subs = people.participant_id.tolist()
pid = people.set_index("participant_id").Original_ID
hd = (people.set_index("Original_ID").GROUP == "AUD").astype(int).rename("hd").rename_axis("PID")
trials = bandit.load_trials()
trials = trials[trials.PID.isin(hd.index)]
with ThreadPoolExecutor(12) as pool:
    events = dict(zip(pid, pool.map(lambda s: bandit.trial_events(s, people), subs)))
print(f"{bandit.DATASET} snapshot {bandit.TAG}: {len(files)} files, {sum(f['size'] for f in files.values()) / 1e9:.1f} GB")
print(f"participants: {len(hd)} ({(hd == 0).sum()} controls, {(hd == 1).sum()} hazardous drinkers); "
      f"trials: {len(trials)}; event files read: {len(events)}")
#%% ids
general = ["participants.tsv", "code/participants_info.xlsx", "code/Model/model_dat_aud_bandit.csv",
           "code/Model/mdpNovelty0_-5_150_3_2_0.900_5_2_0.mat", "code/Model/allsubsparams_aud.mat",
           "code/Analysis scripts in R/megadf_long.csv"]
print("Files read, with their ids in the snapshot (git blob SHA-1, or git-annex key):")
for f in general:
    print(f"  {f}: {files[f]['id']}")
for s in subs:
    k = [files[f"{s}/eeg/{s}_task-ThreeArmedBandit_{x}"]["id"] for x in ("events.tsv", "channels.tsv", "electrodes.tsv", "eeg.fdt")]
    print(f"  {s} events {k[0]} channels {k[1]} electrodes {k[2]} eeg.fdt {k[3]}")
#%% sanity
info = bandit.table("code/participants_info.xlsx")
info = info[info.PID.isin(hd.index)].merge(people, left_on="PID", right_on="Original_ID", suffixes=("", "_tsv"))
print("Rows of participants_info.xlsx that match participants.tsv:", len(info))
for a, b in (("age", "age_tsv"), ("BDI", "BDI_tsv"), ("AUDIT", "AUDIT_tsv"), ("years_edu", "EDUCATION"), ("Grp", "GROUP")):
    b = b if b in info else a
    print(f"  {a} equal in both files: {(info[a] == info[b]).all()}")
print("\nTrials per participant:", sorted(trials.groupby("PID").size().unique()))
print("Reward probabilities:", sorted(set(np.unique(trials[["stimA_p", "stimB_p", "stimC_p"]]))))
print("Image ids, non-alcohol below 200 and alcohol from 200:",
      int(trials[["stimA_ID", "stimB_ID", "stimC_ID"]].min().min()), "to", int(trials[["stimA_ID", "stimB_ID", "stimC_ID"]].max().max()))
print(f"Trials without a response: {100 * (trials.chosen_ID == 0).mean():.2f}%")

ins = pd.concat([bandit.insertions(g) for _, g in trials.groupby("PID")], ignore_index=True)
at = ins[ins.lag == 0]
gap = at.groupby("PID").ins.diff().dropna()
print("Insertions per participant:", sorted(at.groupby("PID").size().unique()), "; alcohol:", sorted(at.groupby("PID").alc.sum().unique()))
print(f"Trials between insertions: {gap.min():.0f} to {gap.max():.0f}, M {gap.mean():.2f}, SD {gap.std():.2f} (paper: 5 to 9, M 6.86, SD 1.63)")
print(f"Insertions whose two familiar images share a reward probability: {100 * at.tie.mean():.1f}%")

wrong = np.zeros(4, int)
for p, e in events.items():
    g = trials[trials.PID == p]
    ids, chosen, fb = g[["stimA_ID", "stimB_ID", "stimC_ID"]].to_numpy(), g.chosen_ID.to_numpy(), g.chosen_fb.to_numpy()
    wrong[0] += len(e) != len(g)
    for t in range(len(g)):
        r = e.resp[t]
        if chosen[t] == 0:
            wrong[1] += r != 99
        else:
            image = ids[t][bandit.PLACE[e.cue[t]].index(bandit.BUTTON[r])] if r in bandit.BUTTON else -1
            wrong[2] += image != chosen[t]
            wrong[3] += e.fb[t] - 200 != fb[t]
print("\nEvents against the trial table, over", len(events), "participants. Mismatches in trial count, missing responses, "
      "chosen image, feedback:", wrong.tolist())
rt = pd.concat([e.assign(PID=p, trial=np.arange(len(e))) for p, e in events.items()])
r = rt[rt.resp != 99].rt * 1000
print(f"Response times (ms), {len(r)} responded trials: min {r.min():.0f}, median {r.median():.0f}, max {r.max():.0f}")
print("Seconds between choice displays, median per participant:", f"{rt.groupby('PID').onset.apply(lambda x: x.diff().median()).min():.2f} to "
      f"{rt.groupby('PID').onset.apply(lambda x: x.diff().median()).max():.2f}")
#%% model
value_function = bandit.load_value_function()
models = {p: bandit.model_subject(value_function, g) for p, g in trials.groupby("PID")}
ins = bandit.add_q_rank(ins, models)
coef = pd.DataFrame([(p, a, *m["joint"][[2 * a, 2 * a + 1]], *m["sep"][[2 * a, 2 * a + 1]]) for p, m in models.items() for a in (0, 1)],
                    columns=["PID", "c", "IEV", "BONUS", "IEV_sep", "BONUS_sep"]).set_index(["PID", "c"])
print("Fits that converged: joint", sum(m["ok"] for m in models.values()), "; separate", sum(m["ok_sep"] for m in models.values()), "of", len(models))
print(coef.groupby("c").agg(["mean", "std", "min", "max"]).round(3).T.unstack().to_string())

import io
import scipy.io
m = scipy.io.loadmat(io.BytesIO(bandit.get("code/Model/allsubsparams_aud.mat")))["allsubsparams"]
m = pd.DataFrame(m[:, 2:8], index=m[:, 0].astype(int)).loc[list(models)]  # four weights, likelihood, correlation... in the code's order
mine = np.array([[*x["joint"], x["nll"]] for x in models.values()])
print("\nLargest difference from the authors' deposited fits (allsubsparams_aud.mat): weights",
      f"{np.abs(m.iloc[:, :4].to_numpy() - mine[:, :4]).max():.1e}, negative log likelihood {np.abs(m.iloc[:, 4] - mine[:, 4]).max():.1e}")
#%% deposited
def table_b(d, dv, amp=None, ks=1.345):
    if amp is None:
        f = rlmm.rlmer(d[dv], rlmm.design(d.c, d.hd), d.PID, ks)
        k = rlmm.coef_table(f)[3]
        c = [rlmm.contrast(f, rlmm.cell(a, 0) - rlmm.cell(a, 1)) for a in (1, 0)]
        return [("group x cue", k[0], k[1], k[4]), ("CTL-HD alcohol", *c[0]), ("CTL-HD non-alcohol", *c[1])]
    r = readings.three_way(d, dv, amp, ks)
    return [("three-way", r["b"], r["se"], r["p"])] + [(n, *r["con"][n]) for n in ("HD alc-non", "mean alc-non", "alc HD-CTL")]


mega = bandit.table("code/Analysis scripts in R/megadf_long.csv")
mega = mega[mega.PID.isin(hd.index)].assign(c=lambda d: (d.stim_type == "alc").astype(int), hd=lambda d: d.PID.map(hd))
mega["nb"] = mega.pexplore_postins - mega.pexploit_postins
mega = mega.rename(columns={"IEV_model": "IEV"})
printed = {("nb", None): "-0.416 (0.083); -0.208 (0.079) p .009; 0.208 (0.079) p .009",
           ("BONUS", None): "-0.126 (0.059) p .038; -0.15 (0.07) p .031",
           ("nb", "P3a_post"): "0.155 (0.068) p .025; 0.133 (0.05) p .007", ("nb", "P3a_ins"): "the column deposited code names P3a",
           ("nb", "P3b_post"): "-0.045 (0.08) p .575",
           ("BONUS", "P3a_post"): "cue x P3a 0.116 (0.039) p .004; mean 0.078 (0.027) p .004",
           ("IEV", "P3a_post"): "0.227 (0.082) p .007; 0.179 (0.06) p .003", ("IEV", "P3b_post"): "0.198 (0.097) p .045; 0.171 (0.074) p .02"}
print("The robust model on the authors' own table (megadf_long.csv), estimate (SE) p:")
for (dv, amp), text in printed.items():
    print(f"\n{dv}{' by ' + amp if amp else ''}   printed in the paper: {text}")
    for ks in (1.345, 2.28):
        print(f"  k {ks}: " + "; ".join(f"{n} {b:.3f} ({s:.3f}) p {q:.4f}" for n, b, s, q in table_b(mega, dv, amp, ks)))
#%% eeg
t0 = time.time()
jobs = [(s, pid[s], events[pid[s]].onset.to_numpy()) for s in subs]
with mp.get_context("fork").Pool(4) as pool:
    out = pool.map(bandit._job, jobs, chunksize=1)
amp = pd.concat([o[0] for o in out], ignore_index=True)
eeg = pd.DataFrame([o[1] for o in out]).set_index("PID")
erp = {o[1]["PID"]: o[2] for o in out}
good = {p: g.good.to_numpy() for p, g in amp.groupby("PID")}
print(f"{len(out)} recordings in {time.time() - t0:.0f} s")
print("Rejected per participant: epochs", eeg.n_bad_epochs.min(), "to", eeg.n_bad_epochs.max(), f"({100 * eeg.n_bad_epochs.sum() / len(amp):.1f}% of all);",
      "components", eeg.n_ic.min(), "to", eeg.n_ic.max(), "; channels", eeg.bad.map(len).min(), "to", eeg.bad.map(len).max())
far = pd.concat([pd.Series(readings.md2(g[["P3a_200", "P3b_200"]]) >= readings.CUTOFF) for _, g in amp[amp.good].groupby("PID")])
print(f"Trials removed by the Mahalanobis rule after that: {far.sum()} ({100 * far.mean():.2f}%)")
print("Correlation of the vertical eye channel with Fp1: min", eeg.r_eye.min().round(2), "median", eeg.r_eye.median().round(2),
      "; with the most correlated component: min", eeg.r_ic.min().round(2), "median", eeg.r_ic.median().round(2))
print(eeg.assign(bad=eeg.bad.map(" ".join)).drop(columns="seconds").round(2).to_string())
#%% clock
tm = np.arange(-250, 501) * 2
W = {c: np.array([erp[p][c][good[p]].mean(0) for p in hd.index]) for c in ("P3a", "P3b")}
lags = []
for i in range(len(hd)):
    rest = np.delete(W["P3b"], i, 0).mean(0)
    x = [np.corrcoef(W["P3b"][i][150:600], rest[150 - k:600 - k])[0, 1] for k in range(-150, 151)]
    lags.append(((int(np.argmax(x)) - 150) * 2, max(x), x[150]))
lags = pd.DataFrame(lags, columns=["lag_ms", "r_best", "r_zero"], index=hd.index)
print("Average response at POz of each participant against the mean of the others, best lag (ms) within -300 to 300:")
print(lags.describe().loc[["min", "25%", "50%", "75%", "max"]].round(2).to_string())
print("Participants whose best lag is over 40 ms:", lags[lags.lag_ms.abs() > 40].round(2).to_dict("index"))
x = {s: readings.amplitudes(amp, ins, shift=s) for s in (0, 1)}
for s, n in ((0, "insertion minus pre-insertion"), (1, "post-insertion minus pre-insertion")):
    m = x[s].groupby("PID").mean()
    print(f"{n} (uV): " + "; ".join(f"{c} mean {m[c].mean():.2f}, t {stats.ttest_1samp(m[c], 0)[0]:.2f}, p {stats.ttest_1samp(m[c], 0)[1]:.4f}" for c in ("P3a", "P3b")))
d = mega.set_index(["PID", "c"])
for s, n in ((1, "post"), (0, "ins")):
    for o in ("trial", "none"):
        y = readings.amplitudes(amp, ins, shift=s, out=o).join(d[["P3a_" + n, "P3b_" + n]])
        print(f"Against the deposited {n} columns, {len(y)} rows, outliers {o}: " + "; ".join(
            f"{c} r {y[c].corr(y[c + '_' + n]):.2f}, SD {y[c].std():.2f} against {y[c + '_' + n].std():.2f}" for c in ("P3a", "P3b")))
#%% fig-erp
fig, axes = plt.subplots(2, 2, figsize=(8.6, 5), sharex=True, sharey="row")
rows = []
for i, (comp, site, win) in enumerate((("P3a", "FCz", (350, 530)), ("P3b", "POz", (230, 430)))):
    for j, (h, name) in enumerate(((0, "Controls"), (1, "Hazardous drinkers"))):
        ax = axes[i, j]
        ax.axvspan(*win, color="#eeeeee", lw=0)
        ax.axhline(0, color=GREY, lw=0.6)
        for a, col, lab in ((1, BLUE, "alcohol inserted"), (0, ORANGE, "non-alcohol inserted")):
            w = []
            for p in hd.index[hd == h]:
                q = ins[(ins.PID == p) & (ins.lag == 1) & (ins.alc == a)]
                po, pr = q.trial.to_numpy(), q.ins.to_numpy() - 1
                w.append(erp[p][comp][po[good[p][po]]].mean(0) - erp[p][comp][pr[good[p][pr]]].mean(0))
            w = np.array(w)
            ax.plot(tm, w.mean(0), color=col, lw=1.8, label=lab)
            se = w.std(0, ddof=1) / np.sqrt(len(w))
            ax.fill_between(tm, w.mean(0) - se, w.mean(0) + se, color=col, alpha=0.15, lw=0)
            rows.append((site, name, lab, w.mean(0).min(), w.mean(0).max()))
        ax.set_title(f"{name}, {site}", fontsize=9, loc="left")
        if j == 0:
            ax.set_ylabel("post minus pre (µV)")
        if i == 1:
            ax.set_xlabel("time from choice display (ms)")
axes[0, 0].legend(loc="upper left", fontsize=8)
fig.tight_layout()
plt.show()
print("Post-insertion minus pre-insertion response, mean over participants (band: SE); grey: the paper's window. Range of each line (uV):")
print(pd.DataFrame(rows, columns=["site", "group", "cue", "min", "max"]).round(2).to_string(index=False))
#%% grid
t0 = time.time()
grid = readings.run_grid(amp, ins, coef[["IEV", "BONUS"]], hd)
print(f"{len(grid)} three-way models in {time.time() - t0:.0f} s; converged {grid.converged.sum()}; rows per model {grid.n.min()} to {grid.n.max()}")
is_main = np.all([grid[k] == v for k, v in readings.MAIN.items()], axis=0) & (grid["shift"] == 1) & (grid.k_sigma == 1.345)


def main(dv, comp):
    return grid[is_main & (grid.dv == dv) & (grid.comp == comp)].iloc[0]


def show_main(dv, comp):
    m = main(dv, comp)
    print(f"Main reading, {dv} by {comp}: {m.n} rows, {m.low_weight} with a robustness weight below 0.5")
    for n, key in (("hazardous drinkers and alcohol as reference", "terms"), ("controls and alcohol as reference", "terms_ctl")):
        print(f"  {n}: " + "; ".join(f"{k} {v[0]:.3f} ({v[1]:.3f}) p {v[2]:.4f}" for k, v in m[key].items()))
    print(f"  three-way per SD of the amplitude: {m.b_std:.3f}")
    print("  slopes per uV: " + "; ".join(f"{k} {v[0]:.3f} ({v[1]:.3f}) p {v[2]:.4f}" for k, v in m.slopes.items()))
    for pair in (("HD alc-non", "CTL alc-non"), ("alc HD-CTL", "non HD-CTL")):
        q = rlmm.bh2(m.con[pair[0]][2], m.con[pair[1]][2])
        print("  " + "; ".join(f"{n} {m.con[n][0]:.3f} ({m.con[n][1]:.3f}) p {m.con[n][2]:.4f}, FDR p {x:.4f}" for n, x in zip(pair, q)))
    a = m.con["mean alc-non"]
    print(f"  alc-non averaged over groups {a[0]:.3f} ({a[1]:.3f}) p {a[2]:.4f}")


def show_grid(dv, comp, contrasts, also=()):
    g = grid[grid.dv.isin([dv, *also]) & (grid.comp == comp)]
    t = g[["base", "pre", "cue", "out", "tie", "den", "shift", "k_sigma", "dv", "n", "b", "se", "p"]].copy()
    for c in contrasts:
        t[c] = [f"{x[c][0]:.3f} ({x[c][1]:.3f}) p {x[c][2]:.3f}" for x in g.con]
    print(t.round({"b": 3, "se": 3, "p": 4}).to_string(index=False))
    return g
#%% claim:demographics-groups-matched
h = info.Grp == "AUD"


def tests(x, y):
    return [stats.ttest_ind(x, y).pvalue, stats.mannwhitneyu(x, y).pvalue, stats.ttest_ind(x, y, equal_var=False, trim=0.2).pvalue]


for c in ("age", "years_edu"):
    a, b = info[c][~h], info[c][h]
    print(f"{c}: controls {a.mean():.1f} ({a.std():.2f}), hazardous drinkers {b.mean():.1f} ({b.std():.2f}); "
          "p by t, Mann-Whitney, Yuen " + ", ".join(f"{q:.3f}" for q in tests(a, b)))
for c in ("sex", "Tobacco", "ethnicity", "race"):
    t = pd.crosstab(h.map({False: "controls", True: "hazardous drinkers"}), info[c])
    print(f"{c}: codes {t.columns.tolist()}, controls {t.iloc[0].tolist()}, hazardous drinkers {t.iloc[1].tolist()}, "
          f"missing {int(info[c].isna().sum())}, chi-square p {stats.chi2_contingency(t, correction=False)[1]:.3f}")
#%% claim:audit-bdi-group-difference
for c in ("AUDIT", "BDI"):
    a, b = info[c][~h], info[c][h]
    print(f"{c}: controls {a.mean():.3f} ({a.std():.2f}, {a.min():.0f} to {a.max():.0f}), hazardous drinkers {b.mean():.3f} "
          f"({b.std():.2f}, {b.min():.0f} to {b.max():.0f}); p by t, Mann-Whitney, Yuen " + ", ".join(f"{q:.2g}" for q in tests(a, b)))
#%% claim:bdi-audit-correlation
r = stats.spearmanr(info.BDI[h], info.AUDIT[h])
print(f"Spearman rho {r.statistic:.3f}, p {r.pvalue:.4f}, n {h.sum()} (paper 0.445, p 0.018)")
print(f"Pearson r {stats.pearsonr(info.BDI[h], info.AUDIT[h])[0]:.3f}, p {stats.pearsonr(info.BDI[h], info.AUDIT[h])[1]:.4f}")
loo = [stats.spearmanr(info.BDI[h].drop(i), info.AUDIT[h].drop(i)).statistic for i in info.index[h]]
print(f"Leaving one participant out: rho {min(loo):.3f} to {max(loo):.3f}")
#%% claim:fig2a-exploration-peaks-post-insertion
for den in ("responded", "all"):
    y = ins[ins.resp | (den == "all")].groupby(["PID", "lag"]).nov.mean().unstack().join(hd)
    print(f"p(novel) by trials since insertion, {den} trials, mean over participants:")
    print(y.groupby("hd").mean().rename({0: "controls", 1: "hazardous"}).round(3).to_string())
    up = y[1] > y[0]
    print("  participants with a higher value on trial 1 than on trial 0: controls", up[y.hd == 0].sum(), "of", (hd == 0).sum(),
          "; hazardous drinkers", up[y.hd == 1].sum(), "of", (hd == 1).sum())
y = ins[ins.resp].groupby(["PID", "alc", "lag"]).nov.mean().unstack().join(hd)
print("\nBy type of the inserted image (responded trials):")
print(y.groupby(["hd", "alc"]).mean().rename({0: "controls", 1: "hazardous"}, level=0).rename({0: "non-alcohol", 1: "alcohol"}, level=1).round(3).to_string())

fig, axes = plt.subplots(1, 2, figsize=(8.4, 3), sharey=True)
for ax, h1, name in zip(axes, (0, 1), ("Controls", "Hazardous drinkers")):
    lines = {}
    for v, col, lab in (("nov", BLUE, "novel"), ("best_c", ORANGE, "best alternative"), ("worst_d", GREY, "worst alternative")):
        q = ins[(ins.lag >= 0) & ins.resp & ins.PID.isin(hd.index[hd == h1])].groupby(["PID", "lag"])[v].mean().unstack()
        ax.errorbar(q.columns, q.mean(), q.sem(), color=col, lw=1.8, marker="o", ms=5, label=lab)
        lines[lab] = q.mean().round(3).tolist()
    ax.set_title(name, fontsize=9, loc="left")
    ax.set_xlabel("trials since insertion")
    ax.set_xticks(range(5))
    print(name, lines)
axes[0].set_ylabel("choice probability")
axes[1].legend(fontsize=8)
fig.tight_layout()
plt.show()
#%% claim:fig2a-exploit-more-than-explore claim:fig2a-explore-more-than-worst
post = ins[ins.lag == 1]
TIES = {"a": "ties left out", "b": "ties by reward rate", "c": "either tied image is best", "d": "either is best and worst", "e": "always by the model's action value"}
rows = []
for den in ("responded", "all"):
    for t, text in TIES.items():
        y = post[post.resp | (den == "all")].dropna(subset=["best_" + t]).groupby("PID")[["nov", "best_" + t, "worst_" + t]].mean()
        a, b = y["best_" + t] - y.nov, y.nov - y["worst_" + t]
        ta, tb = stats.ttest_1samp(a, 0), stats.ttest_1samp(b, 0)
        rows.append((den, t + " " + text, y.nov.mean(), a.mean(), a.sem(), ta[0], ta[1], (a > 0).sum(), b.mean(), b.sem(), tb[0], tb[1], (b > 0).sum()))
print("First trial after an insertion, paired t-tests over 53 participants (paper: best minus novel 0.063, t 2.73, p .008; novel minus worst 0.064, t 3.78, p < .001):")
print(pd.DataFrame(rows, columns=["trials", "tie reading", "p(novel)", "best-nov", "SE", "t", "p", "n>0", "nov-worst", "SE", "t", "p", "n>0"]).to_string(index=False, float_format=lambda v: f"{v:.4g}"))
g = mega.groupby("PID")[["pexplore_postins", "pexploit_postins", "pexplore_inspostavg", "pexploit_inspostavg"]].mean()
for s in ("postins", "inspostavg"):
    a = g["pexploit_" + s] - g["pexplore_" + s]
    print(f"The authors' table, columns _{s}: best minus novel {a.mean():.3f}, SE {a.sem():.3f}, t {stats.ttest_1samp(a, 0)[0]:.2f}, p {stats.ttest_1samp(a, 0)[1]:.4f}")
#%% claim:fig2b-group-cue-interaction claim:fig2b-hd-explore-alcohol claim:fig2b-controls-explore-nonalcohol
def two_way(d, dv, ks=1.345):
    f = rlmm.rlmer(d[dv].to_numpy(), rlmm.design(d.c, d.hd), d.PID.to_numpy(), ks)
    k = rlmm.coef_table(f)
    alc, non = (rlmm.contrast(f, rlmm.cell(a, 0) - rlmm.cell(a, 1)) for a in (1, 0))
    return f, k, alc, non


rows = []
for cue in ("inserted", "chosen"):
    for den in ("responded", "all"):
        for t in TIES:
            d = readings.behaviour(ins, t, den, cue).join(hd, on="PID").reset_index()
            for ks in (1.345, 2.28):
                f, k, alc, non = two_way(d, "nb", ks)
                q = rlmm.bh2(alc[2], non[2])
                rows.append((cue, den, t, ks, len(d), k[3, 0], k[3, 1], k[3, 4], k[3, 5], k[3, 0] / d.nb.std(), *alc, q[0], *non, q[1], f["converged"]))
res2b = pd.DataFrame(rows, columns=["cue type", "trials", "tie", "k", "rows", "group x cue", "SE", "p (t)", "p (normal)", "per SD", "alcohol", "SE", "p", "FDR p",
                                    "non-alcohol", "SE", "p", "FDR p", "converged"])
print("Explore minus exploit, control minus hazardous drinker contrasts (paper -0.416 (0.083); -0.208 and 0.208 (0.079), p .009):")
print(res2b.drop(columns="converged").to_string(index=False, float_format=lambda v: f"{v:.3g}"), "\nall converged:", res2b.converged.all())
d = readings.behaviour(ins).join(hd, on="PID").reset_index()
print("\nInsertions per participant and cue type:", d.n.min(), "to", d.n.max())
print("Cell means (main reading):", d.groupby(["hd", "c"]).nb.agg(["mean", "std"]).round(3).to_dict("index"))
loo = np.array([[r[1][3, 0], r[1][3, 4], r[2][0], r[2][2], r[3][0], r[3][2]] for r in (two_way(d[d.PID != p], "nb") for p in hd.index)])
print(f"Leaving one participant out: interaction {loo[:, 0].min():.3f} to {loo[:, 0].max():.3f} (largest p {loo[:, 1].max():.2g}); alcohol {loo[:, 2].min():.3f} to "
      f"{loo[:, 2].max():.3f} (largest p {loo[:, 3].max():.3f}); non-alcohol {loo[:, 4].min():.3f} to {loo[:, 4].max():.3f} (largest p {loo[:, 5].max():.3f})")
j = d.set_index(["PID", "c"]).nb.to_frame("rebuilt").join(mega.set_index(["PID", "c"])[["nb", "pexplore_postins"]])
j["novel"] = readings.behaviour(ins).nov
j2 = readings.behaviour(ins, cue="chosen").nov
print(f"Against the authors' table: p(novel) r {j.novel.corr(j.pexplore_postins):.3f} by inserted type, {j2.corr(mega.set_index(['PID', 'c']).pexplore_postins):.3f} by chosen type; explore minus exploit r {j.rebuilt.corr(j.nb):.3f}")
#%% fig-cells
fig, axes = plt.subplots(1, 3, figsize=(9, 3))
q = d.set_index(["PID", "c"])[["nb"]].join(coef[["BONUS", "IEV"]]).join(hd, on="PID").reset_index()
for ax, v, lab in zip(axes, ("nb", "BONUS", "IEV"), ("explore minus exploit", "BONUS coefficient", "IEV coefficient")):
    for h1, col, name in ((0, BLUE, "controls"), (1, ORANGE, "hazardous drinkers")):
        for a in (1, 0):
            y = q[(q.hd == h1) & (q.c == a)][v]
            x0 = (1 - a) + (h1 - 0.5) * 0.36
            ax.scatter(x0 + np.linspace(-0.11, 0.11, len(y)), y, s=8, color=col, alpha=0.3, lw=0)
            ax.errorbar(x0, y.mean(), y.sem(), color=col, marker="o", ms=8, lw=2, mec="white", label=name if a else None)
            print(f"{v}, {name}, {'alcohol' if a else 'non-alcohol'}: mean {y.mean():.3f}, SE {y.sem():.3f}, range {y.min():.2f} to {y.max():.2f}")
    ax.axhline(0, color=GREY, lw=0.6)
    ax.set_xticks([0, 1], ["alcohol", "non-alcohol"])
    ax.set_ylabel(lab)
axes[0].legend(fontsize=8, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
fig.tight_layout()
plt.show()
#%% claim:pomdp-fit-choice-correlation
fit = pd.DataFrame({p: m["fit"] for p, m in models.items()}).T
names = {"a": "(a) curves of best, worst, novel since insertion", "b": "(b) every option and trial"}
for c in fit:
    x, y = fit[c][hd[fit.index] == 0], fit[c][hd[fit.index] == 1]
    t = stats.ttest_ind(x, y)
    kind, corr, weights = c.split("_")
    print(f"{names[kind]}, {corr}, {'fitted weights' if weights == 'fitted' else 'weights as in the evalfit code'}: M {fit[c].mean():.3f}, SD {fit[c].std():.3f}, "
          f"range {fit[c].min():.2f} to {fit[c].max():.2f}; controls {x.mean():.3f}, hazardous drinkers {y.mean():.3f}, t {t[0]:.2f}, p {t[1]:.3f}")
dep = mega.drop_duplicates("PID").set_index("PID").modelfit
print(f"Deposited column modelfit: M {dep.mean():.3f}, SD {dep.std():.3f}; equal to the code's version within 0.001 in {(np.abs(dep - fit.a_pearson_code) < 1e-3).sum()} of {len(dep)}")
#%% claim:bonus-iev-coefficient-correlation
for s, text in (("", "joint fit, as the code"), ("_sep", "separate fits per cue type")):
    for a, n in ((1, "alcohol"), (0, "non-alcohol")):
        y = coef.xs(a, level="c")
        r = stats.spearmanr(y["BONUS" + s], y["IEV" + s])
        print(f"{text}, {n}: rho {r.statistic:.4f}, p {r.pvalue:.4f}, n {len(y)}")
#%% claim:fig2c-bonus-group-cue-interaction claim:fig2c-hd-higher-alcohol-bonus
def report(v, ks):
    f, k, alc, non = two_way(coef.join(hd, on="PID").reset_index(), v, ks)
    q = rlmm.bh2(alc[2], non[2])
    print(f"{v}, k {ks}, converged {f['converged']}")
    print("  " + "; ".join(f"{n} {k[i, 0]:.4f} ({k[i, 1]:.4f}) p {k[i, 4]:.4f} (t), {k[i, 5]:.4f} (normal)" for i, n in ((1, "cue in controls"), (2, "group for alcohol"), (3, "group x cue"))))
    print(f"  control minus hazardous drinker: alcohol {alc[0]:.4f} ({alc[1]:.4f}) p {alc[2]:.4f}, FDR p {q[0]:.4f}; non-alcohol {non[0]:.4f} ({non[1]:.4f}) p {non[2]:.4f}, FDR p {q[1]:.4f}")
    g = rlmm.contrast(f, (rlmm.cell(1, 0) + rlmm.cell(0, 0) - rlmm.cell(1, 1) - rlmm.cell(0, 1)) / 2)
    c = rlmm.contrast(f, (rlmm.cell(1, 0) + rlmm.cell(1, 1) - rlmm.cell(0, 0) - rlmm.cell(0, 1)) / 2)
    print(f"  averaged effects: group {g[0]:.4f} ({g[1]:.4f}) p {g[2]:.3f}; cue {c[0]:.4f} ({c[1]:.4f}) p {c[2]:.3f}")


for v in ("BONUS", "BONUS_sep"):
    for ks in (1.345, 2.28):
        report(v, ks)
d = coef.join(hd, on="PID").reset_index()
loo = np.array([[r[1][3, 0], r[1][3, 4], r[2][0], r[2][2]] for r in (two_way(d[d.PID != p], "BONUS") for p in hd.index)])
print(f"Leaving one participant out: interaction {loo[:, 0].min():.3f} to {loo[:, 0].max():.3f}, p {loo[:, 1].min():.3f} to {loo[:, 1].max():.3f} ({(loo[:, 1] < 0.05).sum()} of 53 below .05); "
      f"alcohol contrast {loo[:, 2].min():.3f} to {loo[:, 2].max():.3f}, p {loo[:, 3].min():.3f} to {loo[:, 3].max():.3f} ({(loo[:, 3] < 0.05).sum()} below .05)")
#%% claim:fig2d-iev-no-difference
for v in ("IEV", "IEV_sep"):
    for ks in (1.345, 2.28):
        report(v, ks)
#%% claim:fig3-p3a-three-way-choice claim:fig3-hd-p3a-alcohol-exploration
show_main("nb", "P3a")
print("\nEvery reading (paper: 0.155 (0.068) p .025; contrast 0.133 (0.05) p .007):")
g = show_grid("nb", "P3a", ["HD alc-non", "alc HD-CTL"], also=("nov",))
print(f"\nThree-way term: {g.b.min():.3f} to {g.b.max():.3f}, smallest p {g.p.min():.3f}, {(g.p < 0.05).sum()} of {len(g)} below .05")
for c in ("HD alc-non", "alc HD-CTL"):
    x = np.array([k[c] for k in g.con])
    print(f"{c}: {x[:, 0].min():.3f} to {x[:, 0].max():.3f}, smallest p {x[:, 2].min():.3f}, positive with p below .05 in {((x[:, 2] < 0.05) & (x[:, 0] > 0)).sum()}")
#%% swap
mine = readings.amplitudes(amp, ins).join(readings.behaviour(ins)[["nb"]]).join(hd, on="PID")
both = mine.join(mega.set_index(["PID", "c"])[["nb", "P3a_post"]].rename(columns={"nb": "nb_dep"}))
print("Which side the difference comes from. Three-way term and HD alc-non contrast (SE) p:")
for dv, comp, text in (("nb", "P3a", "choices and P3a rebuilt here"), ("nb", "P3a_post", "choices rebuilt, P3a from the authors' table"),
                       ("nb_dep", "P3a", "choices from the authors' table, P3a rebuilt"), ("nb_dep", "P3a_post", "both from the authors' table")):
    r = readings.three_way(both, dv, comp)
    c = r["con"]["HD alc-non"]
    print(f"  {text}: {r['b']:.3f} ({r['se']:.3f}) p {r['p']:.4f}; {c[0]:.3f} ({c[1]:.3f}) p {c[2]:.4f}")
#%% claim:p3b-not-related-to-choice
show_main("nb", "P3b")
print("\nEvery reading (paper: -0.045 (0.08) p .575):")
g = show_grid("nb", "P3b", ["HD alc-non", "CTL alc-non"], also=("nov",))
print(f"\nThree-way term: {g.b.min():.3f} to {g.b.max():.3f}, smallest p {g.p.min():.3f}, {(g.p < 0.05).sum()} of {len(g)} below .05")
#%% claim:fig4-bonus-p3a-stronger-alcohol claim:fig4-bonus-p3a-hd-only
show_main("BONUS", "P3a")
print("\nEvery reading (paper: averaged 0.078 (0.027) p .004; size in the reference group 0.116 (0.039) p .004):")
g = show_grid("BONUS", "P3a", ["mean alc-non", "HD alc-non", "CTL alc-non"])
for c in ("mean alc-non", "HD alc-non", "CTL alc-non"):
    x = np.array([k[c] for k in g.con])
    for pre in ("before", "insertion"):
        s = (g.pre == pre).to_numpy() & (g["shift"] == 1).to_numpy()
        print(f"{c}, pre-insertion trial {pre}: {x[s, 0].min():.3f} to {x[s, 0].max():.3f}, p {x[s, 2].min():.3f} to {x[s, 2].max():.3f}, positive with p below .05 in {((x[s, 2] < 0.05) & (x[s, 0] > 0)).sum()} of {s.sum()}")
#%% claim:fig4-iev-p3a-three-way
show_main("IEV", "P3a")
print("\nEvery reading (paper: -0.227 (0.082) p .007; contrast -0.179 (0.06) p .003):")
g = show_grid("IEV", "P3a", ["HD alc-non", "alc HD-CTL"])
x = np.array([k["HD alc-non"] for k in g.con])
ok = (g.p < 0.05) & (np.abs(g.b + 0.227) <= 0.082)
print(f"\nThree-way term: {g.b.min():.3f} to {g.b.max():.3f}; negative with p below .05 in {((g.p < 0.05) & (g.b < 0)).sum()} of {len(g)}, and within tolerance (-0.309 to -0.145) in {ok.sum()}; "
      f"with the HD alc-non contrast also within tolerance (-0.239 to -0.119) and p below .05 in {(ok & (x[:, 2] < 0.05) & (np.abs(x[:, 0] + 0.179) <= 0.06)).sum()}")
#%% claim:fig5-iev-p3b-three-way
show_main("IEV", "P3b")
print("\nEvery reading (paper: 0.198 (0.097) p .045; contrast 0.171 (0.074) p .02):")
g = show_grid("IEV", "P3b", ["alc HD-CTL", "HD alc-non"])
x = np.array([k["alc HD-CTL"] for k in g.con])
ok = (g.p < 0.05) & (np.abs(g.b - 0.198) <= 0.097) & (x[:, 2] < 0.05) & (np.abs(x[:, 0] - 0.171) <= 0.074)
print(f"\nThree-way term: {g.b.min():.3f} to {g.b.max():.3f}; positive with p below .05 in {((g.p < 0.05) & (g.b > 0)).sum()} of {len(g)}; term and contrast both within tolerance with p below .05 in {ok.sum()}")
#%% claim:fig5-bonus-p3b-no-relation
show_main("BONUS", "P3b")
g = grid[(grid.dv == "BONUS") & (grid.comp == "P3b")]
rows = []
for _, m in g.iterrows():
    q = rlmm.bh2(m.slopes["HD alc"][2], m.slopes["HD non"][2])
    rows.append((m.base, m.pre, m.cue, m.out, m["shift"], m.k_sigma, *[v[2] for v in m.terms.values()], m.slopes["HD alc"][0], q[0], m.slopes["HD non"][0], q[1]))
t = pd.DataFrame(rows, columns=["base", "pre", "cue", "out", "shift", "k_sigma", "p P3", "p cue x P3", "p group x P3", "p three-way", "HD slope alcohol", "FDR p", "HD slope non-alcohol", "FDR p "])
print("\nEvery reading, p of the terms with P3b, and slopes per uV within hazardous drinkers:")
print(t.round(3).to_string(index=False))
some = (t[["p P3", "p cue x P3", "p group x P3", "p three-way"]] < 0.05).any(axis=1)
bad = (t[["FDR p", "FDR p "]] < 0.05).any(axis=1)
print(f"\nReadings with a P3b term below .05: {some.sum()} of {len(t)}; of these, with a slope in hazardous drinkers at FDR p below .05: {(some & bad).sum()}")
#%% fig-slopes
fig, axes = plt.subplots(1, 4, figsize=(10, 2.9), sharey=True)
for ax, (dv, comp, text) in zip(axes, (("nb", "P3a", "explore minus exploit by P3a"), ("BONUS", "P3a", "BONUS by P3a"), ("IEV", "P3a", "IEV by P3a"), ("IEV", "P3b", "IEV by P3b"))):
    s = main(dv, comp).slopes
    for y, (n, lab) in enumerate((("CTL non", "controls, non-alcohol"), ("CTL alc", "controls, alcohol"), ("HD non", "hazardous, non-alcohol"), ("HD alc", "hazardous, alcohol"))):
        b, se, _ = s[n]
        col = ORANGE if n.startswith("HD") else BLUE
        ax.errorbar(b, y, xerr=1.96 * se, color=col, marker="o", ms=7, lw=1.8, mfc=col if n.endswith("alc") else "white")
        print(f"{text}, {lab}: slope {b:.3f}, 95% CI {b - 1.96 * se:.3f} to {b + 1.96 * se:.3f}")
    ax.axvline(0, color=GREY, lw=0.6)
    ax.set_title(text, fontsize=9, loc="left")
    ax.set_xlabel("slope per µV (95% CI)")
axes[0].set_yticks(range(4), ["controls, non-alcohol", "controls, alcohol", "hazardous, non-alcohol", "hazardous, alcohol"])
axes[0].set_ylim(-0.5, 3.5)
fig.tight_layout()
plt.show()
#%% claim:figs1-response-time-insertion
y = pd.concat([ins[ins.lag == 0].assign(lag=-1, trial=lambda q: q.ins - 1), ins[ins.lag.isin([0, 1])]])[["PID", "ins", "trial", "lag", "alc"]]
y = y.merge(rt[rt.resp != 99], on=["PID", "trial"])
m = (1000 * y.groupby(["PID", "alc", "lag"]).rt.mean().unstack()).join(hd, on="PID")
m["insertion longest"] = (m[0] > m[-1]) & (m[0] > m[1])
t = m.groupby(["hd", "alc"]).agg({-1: "mean", 0: "mean", 1: "mean", "insertion longest": "sum"})
t.index = ["controls, non-alcohol", "controls, alcohol", "hazardous, non-alcohol", "hazardous, alcohol"]
print("Mean response time (ms) by type of the inserted image, and participants whose insertion trial is the longest:")
print(t.rename(columns={-1: "pre", 0: "insertion", 1: "post"}).round(0).astype(int).to_string())
for k in (-1, 1):
    a = m[0] - m[k]
    print(f"insertion minus {'pre' if k < 0 else 'post'}-insertion: " + "; ".join(f"{n} {a[(m.hd == h1) & (m.index.get_level_values('alc') == a1)].mean():.0f} ms, p {stats.ttest_1samp(a[(m.hd == h1) & (m.index.get_level_values('alc') == a1)], 0)[1]:.2g}" for n, (h1, a1) in zip(t.index, ((0, 0), (0, 1), (1, 0), (1, 1)))))
print(f"Notebook time so far: {(time.time() - started) / 60:.1f} min")
E
cat > run.py <<'E'
# run the code cells as a script, with the EEG cached
import sys,re,os,pickle,time,io,contextlib
os.chdir('entries/campbell-2023');sys.path.insert(0,'.')
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
W='/tmp/claude-1001/w/nb/';src=open(W+(sys.argv[1] if len(sys.argv)>1 else 'code.py')).read()
cells=[c.split('\n',1) for c in re.split(r'^#%% ',src,flags=re.M)[1:]]
ns={'__name__':'__main__'};n=[0]
def show(): plt.savefig(W+f'fig{n[0]}.png',dpi=90);plt.close();n[0]+=1
plt.show=show
for t,c in cells:
    print('\n#####',t,flush=True);a=time.time()
    if t=='eeg' and os.path.exists(W+'eeg.pkl'):
        c=c[:c.index('with mp')]+"import pickle;out=pickle.load(open('%seeg.pkl','rb'))\n"%W+c[c.index('amp = pd'):]
    exec(compile(c,t,'exec'),ns)
    if t=='eeg' and not os.path.exists(W+'eeg.pkl'): pickle.dump(ns['out'],open(W+'eeg.pkl','wb'))
    print('[%.0f s]'%(time.time()-a))
E
PYTHONDONTWRITEBYTECODE=1 ../v/bin/python run.py > out.txt 2>&1; tail -5 out.txt; wc out.txt; date -u
```

```
hazardous, alcohol      702        831   735                 26
insertion minus pre-insertion: controls, non-alcohol 152 ms, p 1.1e-09; controls, alcohol 99 ms, p 1.4e-06; hazardous, non-alcohol 81 ms, p 1.8e-06; hazardous, alcohol 129 ms, p 3.4e-11
insertion minus post-insertion: controls, non-alcohol 133 ms, p 1.7e-09; controls, alcohol 70 ms, p 1.9e-05; hazardous, non-alcohol 78 ms, p 7.3e-06; hazardous, alcohol 97 ms, p 1.1e-07
Notebook time so far: 55.5 min
[0 s]
  790 11052 86346 out.txt
Tue Dec 29 16:20:26 UTC 2026
Shell cwd was reset to
```

**Agent**

That took 55 minutes against an expected 6, so I need to find out which cell was slow.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; grep -E "^#####|^\[[0-9]+ s\]" out.txt | paste - - ; grep -n "recordings in" out.txt; sed -n 1,30p out.txt | cut -c1-400; sed -n '/##### sanity/,/##### clock/p' out.txt | cut -c1-260
```

```
##### setup	[2 s]
##### ids	[0 s]
##### sanity	[1 s]
##### model	[2 s]
##### deposited	[7 s]
##### eeg	[452 s]
##### clock	[0 s]
##### fig-erp	[0 s]
##### grid	[2842 s]
##### claim:demographics-groups-matched	[0 s]
##### claim:audit-bdi-group-difference	[0 s]
##### claim:bdi-audit-correlation	[0 s]
##### claim:fig2a-exploration-peaks-post-insertion	[0 s]
##### claim:fig2a-exploit-more-than-explore claim:fig2a-explore-more-than-worst	[0 s]
##### claim:fig2b-group-cue-interaction claim:fig2b-hd-explore-alcohol claim:fig2b-controls-explore-nonalcohol	[12 s]
##### fig-cells	[0 s]
##### claim:pomdp-fit-choice-correlation	[0 s]
##### claim:bonus-iev-coefficient-correlation	[0 s]
##### claim:fig2c-bonus-group-cue-interaction claim:fig2c-hd-higher-alcohol-bonus	[6 s]
##### claim:fig2d-iev-no-difference	[0 s]
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; sed -n '/##### clock/,/##### claim:pomdp/p' out.txt | cut -c1-330
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; sed -n '/##### claim:pomdp/,$p' out.txt | cut -c1-330
```

```
##### clock
Average response at POz of each participant against the mean of the others, best lag (ms) within -300 to 300:
     lag_ms  r_best  r_zero
min  -300.0    0.08   -0.35
25%    -8.0    0.82    0.80
50%     2.0    0.89    0.87
75%    24.0    0.95    0.92
max   204.0    0.98    0.98
Participants whose best lag is over 40 ms: {10600: {'lag_ms': 168, 'r_best': 0.97, 'r_zero': 0.88}, 10601: {'lag_ms': 120, 'r_best': 0.89, 'r_zero': 0.86}, 10602: {'lag_ms': 92, 'r_best': 0.95, 'r_zero': 0.82}, 10610: {'lag_ms': -94, 'r_best': 0.91, 'r_zero': 0.91}, 10611: {'lag_ms': 106, 'r_best': 0.78, 'r_zero': 0.73}, 10618: 
insertion minus pre-insertion (uV): P3a mean -0.15, t -0.98, p 0.3322; P3b mean -0.03, t -0.23, p 0.8204
post-insertion minus pre-insertion (uV): P3a mean -0.15, t -1.09, p 0.2800; P3b mean 0.09, t 0.78, p 0.4394
Against the deposited post columns, 106 rows, outliers trial: P3a r 0.66, SD 1.30 against 1.57; P3b r 0.60, SD 1.41 against 1.33
Against the deposited post columns, 106 rows, outliers none: P3a r 0.62, SD 1.39 against 1.57; P3b r 0.57, SD 1.53 against 1.33
Against the deposited ins columns, 106 rows, outliers trial: P3a r 0.70, SD 1.62 against 1.69; P3b r 0.71, SD 1.62 against 1.39
Against the deposited ins columns, 106 rows, outliers none: P3a r 0.59, SD 1.75 against 1.69; P3b r 0.71, SD 1.76 against 1.39
[0 s]

##### fig-erp
Post-insertion minus pre-insertion response, mean over participants (band: SE); grey: the paper's window. Range of each line (uV):
site              group                  cue   min  max
[... 144 more lines not kept]
```

```
<persisted-output>
Output too large (47.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f/tool-results/bdlzn7g7r.txt

Preview (first 2KB):
##### claim:pomdp-fit-choice-correlation
(a) curves of best, worst, novel since insertion, pearson, fitted weights: M 0.760, SD 0.185, range 0.12 to 0.99; controls 0.753, hazardous drinkers 0.768, t -0.29, p 0.773
(a) curves of best, worst, novel since insertion, spearman, fitted weights: M 0.741, SD 0.153, range 0.18 to 0.95; controls 0.746, hazardous drinkers 0.737, t 0.20, p 0.839
(b) every option and trial, pearson, fitted weights: M 0.481, SD 0.149, range 0.12 to 0.75; controls 0.492, hazardous drinkers 0.471, t 0.51, p 0.612
(b) every option and trial, spearman, fitted weights: M 0.460, SD 0.135, range 0.12 to 0.69; controls 0.470, hazardous drinkers 0.451, t 0.51, p 0.611
(a) curves of best, worst, novel since insertion, pearson, weights as in the evalfit code: M 0.724, SD 0.267, range -0.27 to 0.99; controls 0.720, hazardous drinkers 0.727, t -0.10, p 0.919
(a) curves of best, worst, novel since insertion, spearman, weights as in the evalfit code: M 0.709, SD 0.226, range -0.05 to 0.96; controls 0.713, hazardous drinkers 0.704, t 0.14, p 0.887
(b) every option and trial, pearson, weights as in the evalfit code: M 0.462, SD 0.161, range 0.03 to 0.75; controls 0.469, hazardous drinkers 0.455, t 0.30, p 0.764
(b) every option and trial, spearman, weights as in the evalfit code: M 0.441, SD 0.148, range 0.04 to 0.68; controls 0.448, hazardous drinkers 0.434, t 0.34, p 0.733
Deposited column modelfit: M 0.735, SD 0.270; equal to the code's version within 0.001 in 47 of 53
[0 s]

##### claim:bonus-iev-coefficient-correlation
joint fit, as the code, alcohol: rho -0.1925, p 0.1674, n 53
joint fit, as the code, non-alcohol: rho -0.2982, p 0.0301, n 53
separate fits per cue type, alcohol: rho -0.2180, p 0.1168, n 53
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; sed -i "1a import os;os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'" run.py
cat > c1.py <<'E'
import os;os.environ['OMP_NUM_THREADS']='1'
import pickle,numpy as np,pandas as pd
out=pickle.load(open('eeg.pkl','rb'));tm=np.arange(-250,501)*2
P=[o[1]['PID'] for o in out]
def hp(w,k=50): # remove slow part
    return w-np.apply_along_axis(lambda x:np.convolve(np.pad(x,k,mode='edge'),np.ones(2*k+1)/(2*k+1),'valid'),-1,w)
for comp in('P3a','P3b'):
  G=[o[0].good.values for o in out]
  W=np.array([hp(o[2][comp][g].mean(0)) for o,g in zip(out,G)])
  r=[]
  for i in range(53):
    rest=np.delete(W,i,0).mean(0)
    x=[np.corrcoef(W[i][225:475],rest[225-k:475-k])[0,1] for k in range(-150,26+0)] if 0 else [np.corrcoef(W[i][225:475],rest[225-k:475-k])[0,1] for k in range(-25*5,126)]
    r.append((P[i],(np.argmax(x)-125)*2,max(x),x[125]))
  r=pd.DataFrame(r,columns='p lag best zero'.split());print(comp,r.lag.describe().round(1).to_dict(),(r.lag.abs()<=20).sum());print(r[r.lag.abs()>20].round(2).to_string())
E
../v/bin/python c1.py
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f/tool-results/bdlzn7g7r.txt
sed -n '/fig2c-bonus-group/,/Every reading (paper: 0.155/p' $F; grep -A14 "##### swap" $F; grep -E "^(Main|Three-way|HD alc|mean alc|CTL alc|Readings|  )|with the HD" $F | sed -n '40,140p'
```

```
P3a {'count': 53.0, 'mean': -2.2, 'std': 51.5, 'min': -128.0, '25%': -16.0, '50%': -2.0, '75%': 8.0, 'max': 196.0} 38
        p  lag  best  zero
2   10602  -42  0.55 -0.02
3   10603 -112  0.53 -0.26
11  10611  -28  0.81  0.39
12  10613 -110  0.83 -0.34
15  10618  -48  0.64  0.11
21  10624  196  0.73  0.42
24  10627 -128  0.69 -0.00
31  10634  184  0.58  0.31
33  10636   32  0.61  0.36
35  10638   56  0.71 -0.36
38  10642   28  0.87  0.48
40  10644   34  0.67  0.12
42  10646  -88  0.43  0.21
46  10650  -42  0.59  0.29
48  10653   28  0.80  0.46
P3b {'count': 53.0, 'mean': 10.3, 'std': 50.8, 'min': -116.0, '25%': -6.0, '50%': 4.0, '75%': 14.0, 'max': 244.0} 40
        p  lag  best  zero
2   10602   86  0.75 -0.47
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b49550c-f153-41d8-9c37-f94c724c766f/tool-results/bdlzn7g7r.txt
sed -n '/##### claim:fig4-bonus/,$p' $F | cut -c1-260; ls *.png; ../v/bin/python -c "
from PIL import Image
ims=[Image.open(f'fig{i}.png') for i in range(4)];w=max(i.width for i in ims);h=sum(i.height for i in ims)
o=Image.new('RGB',(w,h),'white');y=0
for i in ims: o.paste(i,(0,y));y+=i.height
o.save('all.png')"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/all.png"
}
```

```
##### claim:fig4-bonus-p3a-stronger-alcohol claim:fig4-bonus-p3a-hd-only
Main reading, BONUS by P3a: 106 rows, 1 with a robustness weight below 0.5
  hazardous drinkers and alcohol as reference: P3 0.079 (0.032) p 0.0165; cue x P3 -0.118 (0.047) p 0.0132; group x P3 -0.043 (0.047) p 0.3598; three-way 0.080 (0.065) p 0.2214
  controls and alcohol as reference: P3 0.036 (0.033) p 0.2789; cue x P3 -0.038 (0.046) p 0.4098; group x P3 0.043 (0.047) p 0.3598; three-way -0.080 (0.065) p 0.2214
  three-way per SD of the amplitude: 0.104
  slopes per uV: HD alc 0.079 (0.032) p 0.0142; HD non -0.039 (0.035) p 0.2640; CTL alc 0.036 (0.033) p 0.2755; CTL non -0.001 (0.032) p 0.9685
  HD alc-non 0.118 (0.047) p 0.0111, FDR p 0.0222; CTL alc-non 0.038 (0.046) p 0.4071, FDR p 0.4071
  alc HD-CTL 0.043 (0.047) p 0.3569, FDR p 0.4309; non HD-CTL -0.037 (0.047) p 0.4309, FDR p 0.4309
  alc-non averaged over groups 0.078 (0.033) p 0.0167

Every reading (paper: averaged 0.078 (0.027) p .004; size in the reference group 0.116 (0.039) p .004):
base       pre      cue    out tie       den  shift  k_sigma    dv   n     b    se      p           mean alc-non            HD alc-non            CTL alc-non
 200    before inserted  trial   c responded      1    1.345 BONUS 106 0.080 0.065 0.2214  0.078 (0.033) p 0.017 0.118 (0.047) p 0.011  0.038 (0.046) p 0.407
 200    before inserted   none   c responded      1    1.345 BONUS 106 0.084 0.059 0.1576  0.075 (0.029) p 0.010 0.118 (0.044) p 0.008  0.033 (0.039) p 0.391
 200    before inserted    row   c responded      1    1.345 BONUS 104 0.100 0.061 0.1064  0.065 (0.030) p 0.032 0.115 (0.044) p 0.009  0.016 (0.042) p 0.711
 200    before inserted row_dv   c responded      1    1.345 BONUS 106 0.084 0.059 0.1576  0.075 (0.029) p 0.010 0.118 (0.044) p 0.008  0.033 (0.039) p 0.391
 200    before   chosen  trial   c responded      1    1.345 BONUS 106 0.070 0.055 0.2039  0.044 (0.027) p 0.110 0.079 (0.040) p 0.051  0.009 (0.037) p 0.815
 200    before
[... 221 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; cat > findings.py <<'E'
#%% setup
import sys
import bandit, readings, numpy as np, pandas as pd
#%% finding-image-ratings
names = list(bandit.files())
print("Files with 'rating' in their name:", [f for f in names if "rating" in f.lower()])
print("Files that are not stimuli, code or recordings:", [f for f in names if not f.startswith(("sub-", "stimuli/", "code/"))])
for f in ("participants.tsv", "code/participants_info.xlsx", "code/Analysis scripts in R/megadf_long.csv", "code/Model/model_dat_aud_bandit.csv"):
    print(f"{f}: {list(bandit.table(f, **({'sep': chr(9)} if f.endswith('tsv') else {})).columns)}")
print("README mentions ratings:", "rating" in bandit.get("README").decode().lower())
#%% finding-split-event-codes
for sub in ("sub-001", "sub-026", "sub-027", "sub-028"):
    e = bandit.table(f"{sub}/eeg/{sub}_task-ThreeArmedBandit_events.tsv", sep="\t")
    n = e.value.str.replace(" ", "")
    print(f"{sub}: rows with a cue code S101 to S106: {n.isin([f'S{k}' for k in range(101, 107)]).sum()}; rows S99 (no response): {(n == 'S99').sum()}; rows coded R: {n.str.startswith('R').sum()}")
e = bandit.table("sub-026/eeg/sub-026_task-ThreeArmedBandit_events.tsv", sep="\t")
print(e[["onset", "trial_type", "value"]].iloc[1:8].to_string(index=False))
v = e.value.str.replace(" ", "").tolist()
print("Decoded as S + 16 x R:", [int(v[2][1:]) + 16 * int(v[3][1:]), "at", e.onset[2]], [int(v[5][1:]) + 16 * int(v[6][1:]), "at", e.onset[5]])
q = [i for i in range(len(v) - 1) if v[i] == "S3" and v[i + 1] == "R6" and e.onset[i] == e.onset[i + 1]]
print("Rows S 3 with R 6 at the same time (3 + 16 x 6 = 99, no response):", len(q), "; labelled", e.trial_type[q].value_counts().to_dict())
#%% finding-no-image-identity
e = bandit.table("sub-001/eeg/sub-001_task-ThreeArmedBandit_events.tsv", sep="\t")
print("Columns of events.tsv, and how many of", len(e), "rows have a value:", e.notna().sum().to_dict())
print("Values of trial_type:", e.trial_type.value_counts().to_dict())
print("Files that describe the columns or the task:", [f for f in bandit.files() if f.endswith("events.json")][:2])
t = bandit.table("code/Model/model_dat_aud_bandit.csv")
print("Columns of code/Model/model_dat_aud_bandit.csv:", list(t.columns))
people = bandit.table("participants.tsv", sep="\t")
print("Its PIDs are found in participants.tsv as Original_ID:", people.Original_ID.isin(t.PID).sum(), "of", len(people), "; participants.json describes Original_ID:", "Original_ID" in bandit.get("participants.json").decode())
#%% finding-derived-table
d = bandit.table("code/Analysis scripts in R/megadf_long.csv")
text = " ".join(bandit.get(f).decode("latin1") for f in bandit.files() if f.endswith((".json", "README", ".m", ".Rmd")) and "sub-" not in f)
print("Columns:", d.shape[1], "; not mentioned in any README, JSON or deposited script:", [c for c in d.columns if c not in text])
people = bandit.table("participants.tsv", sep="\t").Original_ID
t = bandit.load_trials()
x = pd.concat([bandit.insertions(g) for p, g in t.groupby("PID") if p in set(people)])
x = x[(x.lag == 1) & x.resp].assign(stim_type=lambda q: q.alc.map({1: "alc", 0: "non"}))
j = x.groupby(["PID", "stim_type"])[["nov", "best_a", "best_b", "best_c"]].mean().join(d.set_index(["PID", "stim_type"])[["pexplore_postins", "pexploit_postins"]])
for c, k in (("nov", "pexplore_postins"), ("best_a", "pexploit_postins"), ("best_b", "pexploit_postins"), ("best_c", "pexploit_postins")):
    print(f"{k} against {c} from the trial table: r {j[c].corr(j[k]):.3f}, equal within 0.001 in {(np.abs(j[c] - j[k]) < 1e-3).sum()} of {len(j)} rows, means {j[k].mean():.3f} and {j[c].mean():.3f}")
#%% finding-eye-channel-names
people = bandit.table("participants.tsv", sep="\t")
name = {s: tuple(bandit.table(f"{s}/eeg/{s}_task-ThreeArmedBandit_channels.tsv", sep="\t").name) for s in people.participant_id}
usual = name["sub-001"]
odd = [s for s in name if name[s] != usual]
print("Recordings with other names:", odd)
print("Channel number, name in sub-001, name in sub-004:", [(i + 1, a, b) for i, (a, b) in enumerate(zip(usual, name["sub-004"])) if a != b])
print("Positions in sub-004:", bandit.table("sub-004/eeg/sub-004_task-ThreeArmedBandit_electrodes.tsv", sep="\t").set_index("name").loc[["FT9", "FT10", "TP9", "TP10"]].round(1).to_dict("index"))
for s in ["sub-001"] + odd:  # two minutes of each recording, 1 to 15 Hz
    x = bandit.read_eeg(s, len(usual), 300, 420)
    x = bandit.signal.sosfiltfilt(bandit.signal.butter(2, [1, 15], "bandpass", fs=500, output="sos"), x, axis=0)
    eye = x[:, usual.index("Above Eye")] - x[:, usual.index("Below Eye")]
    fp = x[:, usual.index("Fp1")] - x[:, usual.index("Pz")]
    print(f"{s}: channel {name[s][usual.index('Above Eye')]} minus {name[s][usual.index('Below Eye')]}, correlation with Fp1 minus Pz {np.corrcoef(eye, fp)[0, 1]:.2f}")
#%% finding-leftover-rows
import io
people = bandit.table("participants.tsv", sep="\t").Original_ID
t = bandit.load_trials()
answered = t[t.chosen_ID != 0].groupby("PID").size()
v = {int(f.split("/")[-1][:5]): np.loadtxt(io.BytesIO(bandit.get(f))) for f in sorted(bandit.files()) if f.endswith("_itrl_values.txt")}
rows = []
for p in v:
    n = answered[p]
    source = [q for q in v if q < p and len(v[p]) > n and len(v[q]) == len(v[p]) and np.array_equal(v[q][n:], v[p][n:])]
    b = v[p][:n, 13:16] - v[p][:n, 13:16].mean(1, keepdims=True)
    rows.append((p, len(v[p]), n, len(v[p]) - n, source[-1] if source else 0, np.abs(b - v[p][:n, 9:12]).max(), np.abs(b[:, [1, 0, 2]] - v[p][:n, 9:12]).max()))
r = pd.DataFrame(rows, columns=["PID", "rows", "trials with a response", "extra rows", "extra rows equal to", "BONUS error", "BONUS error, 1 and 2 swapped"]).set_index("PID")
print(r[r.index.isin(people)].iloc[:, :4].to_string())
q = r[r.index.isin(people) & (r["extra rows"] > 0)]
print(f"Files with extra rows: {len(q)} of {r.index.isin(people).sum()}; extra rows identical to the same rows of an earlier participant's file: {(q['extra rows equal to'] > 0).sum()}")
print(f"BONUS = FEV minus its mean over options. Largest error with the columns in the order of the FEV columns {r.iloc[:, 4].max():.3f}, with options 1 and 2 swapped {r.iloc[:, 5].max():.1e}")
#%% finding-shifted-csv
lines = bandit.get("code/Model/AUD_allsubspomdpparamfit.csv").decode().splitlines()
print("Lines:", len(lines), "; participants in the trial table:", bandit.load_trials().PID.nunique())
for k in lines[:3]:
    print(k)
#%% finding-eeg-sidecar
import json
s = json.loads(bandit.get("sub-001/eeg/sub-001_task-ThreeArmedBandit_eeg.json"))
c = bandit.table("sub-001/eeg/sub-001_task-ThreeArmedBandit_channels.tsv", sep="\t")
print({k: s[k] for k in ("EEGGround", "EEGReference", "EEGChannelCount", "MiscChannelCount", "EOGChannelCount", "ECGChannelCount")})
print("channels.tsv:", len(c), "channels, among them", [n for n in c.name if n in ("AFz", "EKG", "Above Eye", "Below Eye", "Left Mastoid")], "; other columns:", {k: c[k].drop_duplicates().tolist() for k in c.columns if k != "name"})
print(bandit.get(next(f for f in bandit.files() if f.endswith("coordsystem.json"))).decode())
#%% finding-rejections-absent
names = list(bandit.files())
print("Files under derivatives/:", sum("derivatives" in f for f in names), "; .mat files:", [f for f in names if f.endswith(".mat")])
c = bandit.table("sub-001/eeg/sub-001_task-ThreeArmedBandit_channels.tsv", sep="\t")
print("channels.tsv has a status column with bad channels:", "status" in c.columns)
i = bandit.table("code/BANDIT_ICAs.xlsx", header=None, names=["PID", "components to remove", "note"])
print("code/BANDIT_ICAs.xlsx,", len(i), "rows; the first ones:")
print(i.head(12).to_string(index=False))
#%% finding-audit-below-criterion
p = bandit.table("participants.tsv", sep="\t").merge(bandit.table("code/participants_info.xlsx")[["PID", "sex"]], left_on="Original_ID", right_on="PID", suffixes=("", "_code"))
h = p[p.GROUP == "AUD"].assign(least=lambda d: d.sex_code.map({1: 8, 2: 7}))
low = h[h.AUDIT < h.least]
print(f"Hazardous drinkers with an AUDIT score at or below the paper's criterion (over 7 for men, over 6 for women; sex 1 read as male): {len(low)} of {len(h)}")
print(low[["participant_id", "sex_code", "AUDIT"]].to_string(index=False))
print("Below 7, whatever the sex code means:", (h.AUDIT < 7).sum(), "; controls at 4 or more:", (p[p.GROUP != "AUD"].AUDIT >= 4).sum())
#%% finding-code-and-paper
def lines(name, first, last):
    print(name)
    for i, k in enumerate(bandit.get(name).decode("latin1").splitlines()[first - 1:last], first):
        print(f"  {i}: {k.strip()[:150]}")


lines("code/Analysis scripts in R/aud_bandit.Rmd", 65, 69)
lines("code/GC_Bandit_Step2_ERP_TF_Analyses.m", 314, 330)
lines("code/Model/noveltyMDPfloats_aud.m", 176, 182)
lines("code/Model/noveltyMDPfloats_aud.m", 234, 240)
r = bandit.get("code/Analysis scripts in R/aud_bandit.Rmd").decode("latin1") + bandit.get("code/Analysis scripts in R/bandit_functions.R").decode("latin1")
print("adjust, fdr or p.adjust in the R code's contrasts:", [k.strip()[:120] for k in r.splitlines() if "emmeans(" in k and ("adjust" in k or "fdr" in k.lower())])
E
python3 - <<'E'
p='entries/campbell-2023/bandit.py';s=open(p).read()
s=s.replace('''def _z(x):''','''def read_eeg(sub, n_channels, start, stop):
    """Seconds start to stop of a recording (samples by channels, microvolts), by a range request."""
    f = files()[f"{sub}/eeg/{sub}_task-ThreeArmedBandit_eeg.fdt"]
    a, b = (int(t * FS) * n_channels * 4 for t in (start, stop))
    req = urllib.request.Request(f["url"], headers={"Range": f"bytes={a}-{b - 1}"})
    return np.frombuffer(_open(req), "<f4").reshape(-1, n_channels).astype(float)


def _z(x):''',1)
open(p,'w').write(s)
E
cat > c2.py <<'E'
import pickle,numpy as np,pandas as pd
out=pickle.load(open('eeg.pkl','rb'));P=[o[1]['PID'] for o in out]
def sharp(w,k=50): return w-np.convolve(np.pad(w,k,mode='edge'),np.ones(2*k+1)/(2*k+1),'valid')
W=np.array([[sharp(o[2][c][o[0].good.values].mean(0)) for c in('P3a','P3b')] for o in out]);W/=W[:,:,225:475].std(-1,keepdims=True)
r=[]
for i in range(53):
    m=np.delete(W,i,0).mean(0);x=[np.corrcoef(W[i][:,225:475].ravel(),m[:,225-k:475-k].ravel())[0,1] for k in range(-125,126)]
    r.append((P[i],(int(np.argmax(x))-125)*2,max(x),x[125]))
r=pd.DataFrame(r,columns='p lag best zero'.split());print((r.lag.abs()<=20).sum(),r.lag.median(),r.zero.describe().round(2).to_dict());print(r[r.lag.abs()>20].round(2).to_string())
E
OMP_NUM_THREADS=1 ../v/bin/python c2.py & 
PYTHONDONTWRITEBYTECODE=1 timeout 600 ../v/bin/python run.py findings.py; wait; date -u
```

```
40 0.0 {'count': 53.0, 'mean': 0.56, 'std': 0.28, 'min': -0.22, '25%': 0.4, '50%': 0.64, '75%': 0.76, 'max': 0.9}
        p  lag  best  zero
2   10602  -54  0.43 -0.22
3   10603 -116  0.49  0.03
11  10611  -28  0.71  0.26
12  10613 -116  0.57  0.20
15  10618  -46  0.55 -0.00
24  10627   26  0.51  0.16
27  10630   62  0.30  0.12
31  10634  190  0.40  0.26
33  10636 -158  0.43  0.40
35  10638   32  0.59  0.07
42  10646  -80  0.51 -0.08
45  10649   36  0.51  0.25
48  10653  180  0.74  0.41

##### setup
[1 s]

##### finding-image-ratings
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python3 - <<'E'
s=open('code.py').read()
a=s.index("tm = np.arange(-250, 501) * 2\nW = {c");b=s.index("x = {s: readings.amplitudes(amp, ins, shift=s)")
s=s[:a]+'''tm = np.arange(-250, 501) * 2


def sharp(w, k=50):
    """The response less its running mean over 200 ms, which keeps the early, sharp components."""
    return w - np.convolve(np.pad(w, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), "valid")


W = np.array([[sharp(erp[p][c][good[p]].mean(0)) for c in ("P3a", "P3b")] for p in hd.index])
W /= W[:, :, 225:475].std(-1, keepdims=True)
lags = []
for i in range(len(hd)):
    rest = np.delete(W, i, 0).mean(0)
    r = [np.corrcoef(W[i][:, 225:475].ravel(), rest[:, 225 - k:475 - k].ravel())[0, 1] for k in range(-125, 126)]
    lags.append(((int(np.argmax(r)) - 125) * 2, max(r), r[125]))
lags = pd.DataFrame(lags, columns=["best lag (ms)", "r at best lag", "r at zero"], index=hd.index)
off = lags["best lag (ms)"].abs() > 20
print("Mean response at FCz and POz (-50 to 450 ms) of each participant against the mean of the others, shifted by -250 to 250 ms:")
print(f"best lag within 20 ms of zero in {(~off).sum()} of {len(lags)}; median best lag {lags.iloc[:, 0].median():.0f} ms; median r at zero {lags.iloc[:, 2].median():.2f}")
print("The others:")
print(lags[off].round(2).to_string())
'''+s[b:]
s=s.replace('''axes[1].legend(fontsize=8)
fig.tight_layout()''','''axes[0].set_ylim(0.2, 0.68)
axes[0].legend(fontsize=8, ncol=3, loc="upper left", columnspacing=1)
fig.tight_layout()''')
s=s.replace('''x = np.array([k["HD alc-non"] for k in g.con])
ok = (g.p < 0.05) & (np.abs(g.b + 0.227) <= 0.082)''','''ok = (g.p < 0.05) & (np.abs(g.b + 0.227) <= 0.082)
fits = np.zeros(len(g), bool)
for c in ("HD alc-non", "alc HD-CTL"):
    x = np.array([k[c] for k in g.con])
    fits |= (x[:, 2] < 0.05) & (np.abs(x[:, 0] + 0.179) <= 0.06)''')
s=s.replace('''f"with the HD alc-non contrast also within tolerance (-0.239 to -0.119) and p below .05 in {(ok & (x[:, 2] < 0.05) & (np.abs(x[:, 0] + 0.179) <= 0.06)).sum()}")''','''f"with one of the two contrasts also within tolerance (-0.239 to -0.119) and p below .05 in {(ok & fits).sum()}")
print("Those readings:", g[ok & fits][["base", "pre", "cue", "out"]].agg(" / ".join, axis=1).tolist())''')
s=s.replace('''import io
import scipy.io
m = scipy''','''m = scipy''').replace("import multiprocessing as mp\nimport time","import io\nimport multiprocessing as mp\nimport time").replace("import pandas as pd\nfrom scipy import stats","import pandas as pd\nimport scipy.io\nfrom scipy import stats",1)
s=s.replace("  # four weights, likelihood, correlation... in the code's order","  # weights, then the likelihood")
open('code.py','w').write(s)
E
cat > text.py <<'E'
HEADER='''# Reproducing Campbell et al. (2023) from OpenNeuro ds004595

**Paper.** Campbell EM, Singh G, Claus ED, Witkiewitz K, Costa VD, Hogeveen J, Cavanagh JF (2023). Electrophysiological Markers of Aberrant Cue-Specific Exploration in Hazardous Drinkers. *Computational Psychiatry* 7(1). [doi:10.5334/cpsy.96](https://doi.org/10.5334/cpsy.96). The claims file was written from the full text in PubMed Central (PMC11104413) and the supplement (Supplemental Table 1 and Supplemental Figure 1). This attempt used the same texts.

**Dataset.** [OpenNeuro ds004595](https://openneuro.org/datasets/ds004595/versions/1.0.0), snapshot 1.0.0, DOI 10.18112/openneuro.ds004595.v1.0.0. The paper cites the accession number without a version. 1.0.0 is the only published snapshot, so it is the one pinned. Every file is read at the address the snapshot gives, into memory.

**What the dataset holds.** EEG of 53 participants (26 controls, 27 hazardous drinkers) in the three-armed bandit, with event markers, age, sex, BDI, AUDIT and education, the task's images, and the authors' own code. The code folder also holds the trial table, the fitted model values and a table with one row per participant and cue type. The picture ratings of the paper are not in it.

**The authors' code and tables.** The paper says that its code is deposited with the data, so that code is used where the Methods leave a detail open, and is cited at each place. The authors' derived tables are used only as a check. Every outcome comes from the events, the trial table and the EEG.

**The robust model.** The paper fits mixed models with the R package robustlmm. R cannot be installed in this locked Python environment, so `rlmm.py` implements the same estimator (Koller 2016). On the authors' own table it returns the paper's printed estimates (section "The robust model against the paper's numbers").

**Randomness.** Nothing here draws random numbers. The model fits are convex or start from fixed values, and the ICA starts from the identity, so no seeds are used.

'''
MD={}
MD['setup:before']='## Loading'
MD['sanity:before']='## Data check\n\nCounts, ranges and units of what the analysis uses, and the events of the EEG files against the trial table.'
MD['sanity']='''The 53 participants have the group sizes of the paper. Age, BDI, AUDIT, education and group agree between `participants.tsv` and the authors' table. Each participant has 350 trials and 50 insertions, 25 of them alcohol, 5 to 9 trials apart, and 2.97% of trials have no response. The mean gap is 7.00 where the paper has 6.86.

The events carry no image identity, so the link to the trial table is by order. After decoding the split codes of three recordings (`finding-split-event-codes`), all 53 recordings agree with the trial table on every response, chosen image and outcome. That shows that the trial table belongs to these recordings and that no trial is shifted.

In 31.8% of insertions the two familiar images have the same reward probability, so the "best alternative" is not defined by the paper's words there. Every reading of that is run below.'''
MD['model:before']='''### The POMDP

`bandit.pomdp` and `bandit.model_subject` port the deposited MATLAB (`mdpChoice_appx_ratio_v3_PDPorSER.m`, `noveltyMDPfloats_aud.m`, `hogeveen_fitmdp_aud_v2.m`). That code settles what the text leaves open: discount 0.9, novelty rate 0.05, a softmax with unit inverse temperature, and the four weights (IEV and BONUS for each cue type) fitted together in one model of all choices. Separate fits per cue type are run as a variant.'''
MD['model']='All fits converged, and the weights equal the ones the authors deposited to 4e-05.'
MD['deposited:before']='''### The robust model against the paper's numbers

A check of `rlmm.py`, not of a claim. The authors' table goes through the model of each claim, with the two defaults robustlmm has had for the tuning constant of the scales (k 1.345 in older versions, 2.28 in 3.x).'''
MD['deposited']='''With k 1.345 the estimates and standard errors agree with the printed ones to 0.002, and the p-values follow. With 2.28 the standard errors do not agree (0.077 where the paper prints 0.083 for the choice interaction, 0.064 where it prints 0.059 for the BONUS interaction), and the BONUS interaction has p = .055. The paper names no version or setting, so 1.345 is taken as the main setting as an assumption, on this evidence, and 2.28 is run beside it.

Two things follow about the paper. Its P3 results come from the column `P3a_post`; the deposited R code sets `P3a` to the insertion-trial column `P3a_ins`, which gives 0.080 (p = .215) in place of 0.155. And the contrasts printed as 0.133 (Figure 3) and 0.171 (Figure 5) are alcohol minus non-alcohol within hazardous drinkers. Hazardous drinkers minus controls for alcohol are 0.054 and 0.160.'''
MD['eeg:before']='''### P3 amplitudes

From Methods, EEG Data Preprocessing and Analysis: band-pass 0.1 to 20 Hz, ICA to remove eyeblinks, average reference, poor electrodes and epochs removed, epochs from -500 to 1000 ms, P3a at FCz from 350 to 530 ms and P3b at POz from 230 to 430 ms.

**Assumption.** The authors rejected channels, epochs and components by eye and did not deposit what they rejected. Automatic rules stand in for that, modelled on the authors' own script `APPLE_GC_Bandit.m`; `bandit.process_eeg` states them. The baseline is -200 to 0 ms, as in the code, and -500 to 0 ms is run as a variant.'''
MD['eeg']='''The vertical eye channel is noisy or inverted in some recordings (correlation with Fp1 down to -0.60), so the removal of blinks is less certain there. In 10650 no component correlates above 0.29 with it.'''
MD['clock']='''The markers are part of each EEG recording, and they agree with the trial table (above). Here the brain response tests their timing. In 40 of 53 participants the response fits that of the others best within 20 ms of zero lag. In the 13 listed it does not, mostly with a weak best correlation. For them this check does not establish the timing independently, and it does not show an offset either.

On average neither P3 changes from the pre-insertion trial to the insertion or post-insertion trial (all p above .27). The claims are about how the change varies between participants. The amplitudes rebuilt here correlate with the authors' at 0.66 (P3a) and 0.60 (P3b) for the post-insertion trial. The two pipelines therefore share much, but far from all, of the variance the P3 claims rest on.'''
MD['fig-erp:before']='The waveforms behind the amplitudes.'
MD['grid:before']='''### The P3 models under every reading

The criteria leave open the pre-insertion trial, the baseline, the cue type, and which outliers the Mahalanobis rule removes. All combinations are fitted here for each outcome and component, and each claim's section shows its own. The main reading is the one the paper and its code support best (`readings.py`): the trial before the insertion (Figure 1B legend, and `GC_Bandit_Step2_ERP_TF_Analyses.m`), the type of the inserted image (the same code), the baseline of the code, and single trials removed on P3a and P3b (Methods: "ERP trial outliers", "for 2 predictors").

In the tables, `out` is the outlier rule: `trial` trials on P3a and P3b, `trial_dv` trials on the amplitude and the choice (only possible for the choice measure), `row` and `row_dv` the same for the rows of the model, `none` no removal. `tie` is the reading of tied alternatives (a to e, listed under Figure 2A), `shift` 0 replaces the post-insertion trial with the insertion trial, and `dv` `nov` is the probability of choosing the novel image alone. A positive three-way term means that the slope for alcohol relative to non-alcohol is greater in hazardous drinkers.'''
R={}
R['demographics-groups-matched']='''**Result: reproduced.** No variable differs between the groups at .05 under any test. The smallest p is .152 (education, t-test). Age, education and sex match Supplemental Table 1. The p-values for tobacco (.413) and race (.344) are not the printed .638 and .231, which does not change the conclusion.'''
R['audit-bdi-group-difference']='''**Result: reproduced.** The four means are 1.308 and 10.593 (AUDIT) and 4.615 and 11.444 (BDI), all within tolerance. Both scores are higher in hazardous drinkers under all three tests (AUDIT p at most 2.5e-08, BDI p at most .025).'''
R['bdi-audit-correlation']='''**Result: partially reproduced.** Rho is 0.388 with p = .0455: positive and significant, but below the tolerance around 0.445 (0.4005 to 0.4895). The scores are those of the authors' own table, so the printed value does not follow from the deposited scores of these 27 participants.'''
R['fig2a-exploration-peaks-post-insertion']='''**Result: reproduced.** The novel image is chosen more often on the first trial after the insertion than on the insertion trial in both groups: 0.264 to 0.403 in controls and 0.282 to 0.420 in hazardous drinkers (0.241 to 0.389 and 0.270 to 0.413 over all trials). It rises in 25 of 26 controls and 25 of 27 hazardous drinkers.

The values per cue type do not match Supplemental Figure 1A and 1B. Controls choose the novel non-alcohol image on 0.495 of post-insertion trials and the alcohol image on 0.306, where the figure's bars read about 0.41 and 0.39. The figure also shows about 0.35 on the pre-insertion trial, where the image that will be inserted cannot be chosen (0 here).'''
R['fig2a-exploit-more-than-explore']='''**Result: not reproduced (exploit more than explore).** The best alternative is chosen more often than the novel image under every reading, but never significantly (p from .110 to .705). When a choice of either tied image counts as best, the difference is 0.061, close to the paper's 0.063, but its standard error is 0.038 and not 0.023 (t = 1.59, p = .118). The authors' table does not give the printed result for the post-insertion trial either (-0.009, p = .79). Its columns averaged over the insertion and post-insertion trials give 0.086 (t = 3.03, p = .004).'''
R['fig2a-explore-more-than-worst']='''**Result: partially reproduced (explore more than the worst).** The novel image is chosen more often than the worst alternative under every reading (p below .001 in all), but by 0.116 to 0.295, more than the tolerance around 0.064 allows. The reading in which either tied image counts as both best and worst comes nearest (0.119, t = 4.26).'''
R['fig2b-group-cue-interaction']='''**Result: reproduced (interaction).** With the cue type of the inserted image, the interaction is -0.424 (SE 0.092) in the main reading and between -0.369 and -0.469 under all tie, denominator and k readings, with p below .0001 in each and all within 0.083 of -0.416. With the cue type of the chosen image it is at most 0.078 in size and not significant (p at least .349). The inserted type is the paper's: the text speaks of "the presentation of each novel cue type", the authors' code sorts trials by the inserted type, and their table's p(novel) correlates at 0.993 with the inserted type and 0.684 with the chosen type.'''
R['fig2b-hd-explore-alcohol']='''**Result: reproduced (alcohol cues).** Controls minus hazardous drinkers is -0.237 (SE 0.087, p = .006, FDR p = .012), and between -0.189 and -0.237 in all readings by inserted type (largest FDR p .037), within the tolerance around -0.208. It holds whichever participant is left out (largest p .012).'''
R['fig2b-controls-explore-nonalcohol']='''**Result: reproduced (non-alcohol cues).** Controls minus hazardous drinkers is 0.186 (SE 0.087, p = .032, FDR p = .032), and between 0.180 and 0.243 in all readings by inserted type (largest FDR p .038), within the tolerance around 0.208. It is less stable than the alcohol contrast: leaving out one participant can bring it to p = .055.'''
R['pomdp-fit-choice-correlation']='''**Result: reproduced.** Between the model's and the observed choice curves of the best, worst and novel image, the mean Pearson correlation is 0.760 (SD 0.185), within the tolerance around 0.737, and the groups do not differ (t = -0.29, p = .773). The deposited function `evalfit` applies the non-alcohol weights to alcohol images as well. With that slip the mean is 0.724 and the SD 0.267, the SD the paper prints, and 47 of 53 values equal the deposited ones. The correlation over single choices is lower (0.44 to 0.48) and outside tolerance.'''
R['bonus-iev-coefficient-correlation']='''**Result: reproduced.** Rho between the BONUS and IEV weights is -0.1925 (p = .167) for alcohol and -0.298 (p = .030) for non-alcohol cues, the printed values. With separate fits per cue type neither is significant (p = .117 and .131); the authors' code fits the weights jointly.'''
R['fig2c-bonus-group-cue-interaction']='''**Result: reproduced (interaction), resting on an assumption.** The interaction is -0.126 (SE 0.060, p = .041) with k 1.345. With the current default of robustlmm, k 2.28, the estimate is the same and p is .055 by the t distribution and .0495 by the normal. The first setting is assumed because it gives the paper's standard errors. The result is fragile: leaving out one participant puts p above .05 in 18 of 53 cases. The main effects are not significant (group p = .168, cue p = .213, averaged over the other factor). With separate fits per cue type, which the authors' code does not use, the interaction has the opposite sign (0.248, p = .002).'''
R['fig2c-hd-higher-alcohol-bonus']='''**Result: reproduced (alcohol BONUS), resting on an assumption.** Controls minus hazardous drinkers is -0.150 (SE 0.070) with p = .032 uncorrected, as printed, and FDR p = .064 with the correction the Methods state. The criterion names both readings, and the paper's own p (.031) is the uncorrected one, so that one is adopted. With the correction the contrast is not significant.'''
R['fig2d-iev-no-difference']='''**Result: reproduced.** Neither the cue (0.013, SE 0.075, p = .861), the group (0.038, SE 0.106, p = .724) nor their interaction (-0.076, SE 0.106, p = .475) is significant, nor are the effects averaged over the other factor (p = .997 and .639). With separate fits per cue type, which the authors' code does not use, IEV is higher for alcohol (0.141, p = .004).'''
R['fig3-p3a-three-way-choice']='''**Result: not reproduced (three-way interaction), resting on an assumption.** The interaction has the paper's direction and a size within tolerance (0.099, SE 0.083), but p = .236, and it is not significant under any of the 47 readings (smallest p .102).'''
R['fig3-hd-p3a-alcohol-exploration']='''**Result: not reproduced (hazardous drinkers' slope), resting on an assumption.** Within hazardous drinkers the slope for alcohol minus non-alcohol is 0.071 (SE 0.059, p = .231); between groups for alcohol it is -0.035 (p = .558). HDTEXT'''
MD['swap:before']='Whether the difference comes from the choices or from the EEG: the same model with either one taken from the authors\' table.'
MD['swap']='''The choices rebuilt here with the authors' P3a give 0.156 (p = .041), and the authors' choices with the P3a rebuilt here give 0.108 (p = .177). The missing effect therefore comes from the EEG cleaning, in which this attempt had to replace the authors' unlisted rejections by rules. It does not come from the behaviour or the model.'''
R['p3b-not-related-to-choice']='''**Result: reproduced, resting on an assumption.** The three-way term with P3b is -0.082 (SE 0.091, p = .367; paper -0.045, SE 0.08), and no other P3b term is significant (p at least .328). It is significant in 5 of 47 readings, P3BTEXT'''
R['fig4-bonus-p3a-stronger-alcohol']='''**Result: reproduced (across groups), resting on assumptions.** The P3a slope on BONUS is 0.078 greater for alcohol (SE 0.033, p = .017), the printed value, and the cue by P3a coefficient with hazardous drinkers as the reference group has the size 0.118 (SE 0.047, p = .013), against 0.116. It depends on the readings adopted. With the insertion trial as the pre-insertion trial, no reading shows it (p at least .135). With the trial before the insertion, 8 of 17 readings give a significant averaged slope difference; those that do not use the chosen cue type or the longer baseline.'''
R['fig4-bonus-p3a-hd-only']='''**Result: reproduced (hazardous drinkers only), resting on assumptions.** The slope difference is 0.118 (SE 0.047, FDR p = .022) in hazardous drinkers and 0.038 (SE 0.046, FDR p = .407) in controls. This matches the reading that the printed 0.04 with SE 0.037 is the controls' value and the printed p = .003 that of hazardous drinkers: the authors' table gives 0.117 (SE 0.040, p = .003) for hazardous drinkers. Controls show no difference under any reading; hazardous drinkers show it in 10 of the 17 readings with the trial before the insertion and in none with the insertion trial.'''
R['fig4-iev-p3a-three-way']='''**Result: partially reproduced, resting on assumptions.** The interaction is negative and significant (-0.318, SE 0.093, p = .001) but larger than the tolerance allows (-0.309 to -0.145). The contrasts are within tolerance: -0.190 (FDR p = .009) for alcohol minus non-alcohol within hazardous drinkers and -0.231 (FDR p = .001) against controls for alcohol. The slope for alcohol in hazardous drinkers is negative, as the paper says (-0.171, 95% CI -0.262 to -0.080, printed under Figure "P3 slopes"). IEVTEXT'''
R['fig5-iev-p3b-three-way']='''**Result: reproduced, resting on assumptions.** The interaction is 0.239 (SE 0.101, p = .020), and for alcohol cues the slope of hazardous drinkers exceeds that of controls by 0.189 (SE 0.058, FDR p = .002). Both are within tolerance. Fifteen of 34 readings meet the criterion in full. None of the readings with the insertion trial as the pre-insertion trial gives a significant interaction.'''
R['fig5-bonus-p3b-no-relation']='''**Result: reproduced, resting on assumptions.** No term with P3b is significant (p = .574, .170, .417 and .063 for the three-way term). In four readings with the longer baseline the three-way term is (p at most .025), and then the slopes within hazardous drinkers decide: none is significant under any reading that has such a term.'''
R['figs1-response-time-insertion']='''**Result: reproduced.** The insertion trial has the longest mean response time in all four combinations: 838 and 804 ms in controls (non-alcohol, alcohol) and 778 and 831 ms in hazardous drinkers, 70 to 152 ms longer than the trials before and after it. It is the longest of the three in 22 to 26 participants per combination.'''
MD['fig-cells:before']='### Figure 2B to 2D: the values per participant'
MD['fig-slopes:before']='### P3 slopes in the main reading\n\nThe slope of each outcome on the amplitude, per group and cue type.'
FIND='''## Problems found in the dataset

Each cell shows one problem and loads only what it needs. It runs on its own next to `bandit.py`.'''
E
python3 - <<'E'
import re
o=open('/tmp/claude-1001/w/nb/out.txt').read()
s=o[o.index('Every reading (paper: 0.155'):o.index('##### swap')];print(s[-600:])
s=o[o.index('Every reading (paper: -0.045'):o.index('##### claim:fig4-bonus')]
for l in s.splitlines():
    m=re.match(r'.*?\s(nb|nov)\s+10\d\s+(-?\d\.\d+)\s+(\d\.\d+)\s+(\d\.\d+)',l)
    if m and float(m[4])<.06: print(l)
E
```

```
ed      1    1.345  nb 106  0.135 0.082 0.1017  0.102 (0.058) p 0.081  0.004 (0.058) p 0.949
 200    before inserted    trial   c       all      1    1.345  nb 106  0.090 0.081 0.2660  0.069 (0.058) p 0.231 -0.037 (0.058) p 0.525
 200    before inserted    trial   c responded      1    1.345 nov 106  0.046 0.045 0.3118  0.028 (0.032) p 0.386 -0.016 (0.032) p 0.616

Three-way term: -0.038 to 0.135, smallest p 0.102, 0 of 47 below .05
HD alc-non: -0.017 to 0.102, smallest p 0.081, positive with p below .05 in 0
alc HD-CTL: -0.084 to 0.067, smallest p 0.043, positive with p below .05 in 0
[0 s]


 500 insertion inserted    trial   c responded      1    1.345  nb 106 -0.201 0.090 0.0285 -0.123 (0.075) p 0.100  0.078 (0.050) p 0.122
 500 insertion inserted     none   c responded      1    1.345  nb 106 -0.220 0.086 0.0120 -0.137 (0.068) p 0.044  0.083 (0.052) p 0.112
 500 insertion inserted      row   c responded      1    1.345  nb 104 -0.229 0.089 0.0124 -0.151 (0.072) p 0.035  0.078 (0.053) p 0.144
 500 insertion inserted   row_dv   c responded      1    1.345  nb 106 -0.220 0.086 0.0120 -0.137 (0.068) p 0.044  0.083 (0.052) p 0.112
 500 insertion inserted trial_dv   c responded      1    1.345  nb 106 -0.186 0.080 0.0225 -0.107 (0.063) p 0.087  0.079 (0.050) p 0.113
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; cat > gen.py <<'E'
import re,json,yaml,sys
sys.path.insert(0,'.')
from text import *
R['fig3-hd-p3a-alcohol-exploration']=R['fig3-hd-p3a-alcohol-exploration'].replace('HDTEXT','No reading gives a positive contrast with p below .05 (the smallest p of a within-group contrast is .081).')
R['p3b-not-related-to-choice']=R['p3b-not-related-to-choice'].replace('at least .328','at least .241').replace('P3BTEXT','all of which combine the longer baseline with the insertion trial as the pre-insertion trial. The paper and its code do not support that combination, so the main reading decides.')
R['fig4-iev-p3a-three-way']=R['fig4-iev-p3a-three-way'].replace('IEVTEXT','Six other readings meet the criterion in full, all with the trial before the insertion and the inserted cue type; they differ from the main one in the outlier rule or the baseline. The effect holds in all of these, and only its size depends on the choice.').replace('printed under Figure "P3 slopes"','printed under "P3 slopes" below')
C=yaml.safe_load(open('claims/campbell-2023.yaml'))['claims']
Q={c['id']:c for c in C}
OUT={'bdi-audit-correlation':'partially reproduced','fig2a-exploit-more-than-explore':'not reproduced','fig2a-explore-more-than-worst':'partially reproduced','fig3-p3a-three-way-choice':'not reproduced','fig3-hd-p3a-alcohol-exploration':'not reproduced','fig4-iev-p3a-three-way':'partially reproduced','alcohol-image-ratings':'blocked: data missing','alcohol-ratings-audit-correlation':'blocked: data missing'}
ASSUMED={'fig2c-bonus-group-cue-interaction','fig2c-hd-higher-alcohol-bonus','fig3-p3a-three-way-choice','fig3-hd-p3a-alcohol-exploration','p3b-not-related-to-choice','fig4-bonus-p3a-stronger-alcohol','fig4-bonus-p3a-hd-only','fig4-iev-p3a-three-way','fig5-iev-p3b-three-way','fig5-bonus-p3b-no-relation'}
cells=[]
def md(s): cells.append(dict(cell_type='markdown',metadata={},source=s.strip()))
def code(s,tags=()): cells.append(dict(cell_type='code',metadata={'tags':list(tags)} if tags else {},execution_count=None,outputs=[],source=s.strip()))
def one(s): return re.sub(r'\s+',' ',s).strip()
t='| Claim | Finding | Status |\n|---|---|---|\n'+'\n'.join(f"| `{c['id']}` | {one(c['statement'])} | {'blocked, the ratings are not in the dataset' if 'ratings' in c['id'] else 'tested'} |" for c in C)
md(HEADER+'## Claims\n\n'+t)
parts=lambda f:[c.split('\n',1) for c in re.split(r'^#%% ',open(f).read(),flags=re.M)[1:]]
TITLE={'demographics-groups-matched':'Demographics (Supplemental Table 1)','audit-bdi-group-difference':'AUDIT and BDI by group','bdi-audit-correlation':'BDI and AUDIT within hazardous drinkers','fig2a-exploration-peaks-post-insertion':'Figure 2A: when the novel image is sampled','fig2a-exploit-more-than-explore':'Figure 2A: novel, best and worst on the post-insertion trial','fig2b-group-cue-interaction':'Figure 2B: explore minus exploit by group and cue type','pomdp-fit-choice-correlation':'Fit of the POMDP','bonus-iev-coefficient-correlation':'Correlation of BONUS and IEV weights','fig2c-bonus-group-cue-interaction':'Figure 2C: BONUS by group and cue type','fig2d-iev-no-difference':'Figure 2D: IEV by group and cue type','fig3-p3a-three-way-choice':'Figure 3: choice and P3a','p3b-not-related-to-choice':'Choice and P3b','fig4-bonus-p3a-stronger-alcohol':'Figure 4: BONUS and P3a','fig4-iev-p3a-three-way':'Figure 4: IEV and P3a','fig5-iev-p3b-three-way':'Figure 5: IEV and P3b','fig5-bonus-p3b-no-relation':'Figure 5: BONUS and P3b','figs1-response-time-insertion':'Supplemental Figure 1C and 1D: response times'}
for h,src in parts('code.py'):
    ids=[x[6:] for x in h.split() if x.startswith('claim:')]
    if ids:
        s=f"## {TITLE[ids[0]]}\n"
        for i in ids:
            q=Q[i]; s+=f"\n**Claim `{i}`.** {one(q['statement'])}\n\n> "+(one(q['quote']) if 'quote' in q else 'No sentence of the paper states it. '+one(q['inferred']))+f" ({one(q['source'])})\n"
        md(s); code(src,h.split()); md('\n\n'.join(R[i] for i in ids))
    else:
        if h+':before' in MD: md(MD[h+':before'])
        code(src,['sanity'] if h=='sanity' else ())
        if h in MD: md(MD[h])
md(FIND)
TXT={'finding-image-ratings':'### Image ratings\n\nThe paper says all its data are in the dataset. The ratings of the 36 images are not.',
'finding-split-event-codes':'### Event codes split in two\n\nIn three recordings each code above 15 is split into its low four bits (S) and high four bits (R). `No response` (99) becomes S 3 with R 6, and its row is labelled as a press of the left button.',
'finding-no-image-identity':'### No image, insertion or cue type in the events\n\nThe events alone cannot tell which image was shown or whether it was novel. The trial table in the code folder does, but nothing says that its rows are the trials of the events in order.',
'finding-derived-table':"### Undocumented columns of the authors' table\n\nThe probability of choosing the best alternative, the exploit half of the paper's main measure, cannot be derived from the trial table by any reading of its name.",
'finding-eye-channel-names':'### Eye and mastoid channels under scalp names\n\nIn six recordings the eye and mastoid channels carry names and positions of scalp electrodes. Their difference follows the blinks at Fp1 as the eye channels of the other recordings do, most clearly in five of the six.',
'finding-leftover-rows':"### Rows of another participant in the model value files\n\nThe value files have a row per answered trial. Where a participant answered fewer trials than the one before, the last rows are left over from that earlier participant's file, because the script does not clear its array. The BONUS columns of options 1 and 2 are also swapped against the order the script's comment gives.",
'finding-shifted-csv':'### A parameter file with shifted lines\n\nTen values are written with a format of nine, so each value beyond the ninth starts the next line.',
'finding-eeg-sidecar':'### EEG sidecar files\n\nThe ground is given as AFz, which is also a recorded channel (the paper says FPz), all 66 channels are counted as MISC, and the eye, heart and mastoid channels have no type.',
'finding-rejections-absent':'### What was rejected from the EEG\n\nThe numbers of the removed components are deposited, but not the decompositions they refer to, nor the rejected epochs.',
'finding-audit-below-criterion':'### AUDIT scores below the criterion of the group\n\nThe paper recruited hazardous drinkers by AUDIT and scored them again 18 to 32 months later. These appear to be the later scores.'}
imp="import bandit\nimport numpy as np\nimport pandas as pd\n"
for h,src in parts('findings.py')[1:]:
    if h=='finding-code-and-paper':
        md("## The deposited code against the paper\n\nThree places where the authors' code differs from what the paper says or prints: the column used as P3a, the Mahalanobis rule (its result is computed and then overwritten by the loop without it, and it measures P3a alone against the spread of P3b), and `evalfit`, which gives alcohol images the non-alcohol weights. The R code requests no false discovery rate correction.")
    else: md(TXT[h])
    use=[l for l in imp.splitlines() if (l=='import bandit') or l.split(' as ')[-1]+'.' in src]
    ex=re.match(r'((?:import \w+\n)*)',src).group(1); src=src[len(ex):]
    std=[l for l in ex.splitlines()]
    code('\n'.join(std+([''] if std else [])+use)+'\n\n'+('\n' if src.startswith('def ') else '')+src,[h])
S='''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
'''+'\n'.join(f"| `{c['id']}` | {OUT.get(c['id'],'reproduced')} | {'yes' if c['id'] in ASSUMED else 'no'} |" for c in C)+'''

**What holds.** The behaviour and the model reproduce closely: hazardous drinkers explore novel alcohol images more than controls do, controls explore novel non-alcohol images more, and the BONUS weights follow the same interaction. The relations of the model weights to the P3 also appear, though they depend on the readings adopted. The relation of P3a to choice itself (Figure 3) does not appear with the EEG cleaned here, and does with the authors' own amplitudes.

**How the analysis differs from the paper's.** The robust mixed model is a Python implementation of the estimator of robustlmm, with that package's older default for the scales. EEG channels, epochs and components are rejected by automatic rules in place of inspection by eye. When two familiar images tie in reward probability, a choice of either counts as the best alternative. Trials without a response are left out. The model weights are fitted from one start, since the likelihood is convex, where the code uses 20.

**What was found about the dataset.** The image ratings are missing. Three recordings have split event codes, with missed responses labelled as button presses. The events do not say which image was shown. Most of the model value files end with rows of another participant. Six recordings name their eye and mastoid channels as scalp electrodes. The authors' table has undocumented columns, and what was rejected from the EEG is not deposited.

**Open questions for the authors.** Which electrodes, epochs and components were removed, and by what rule? Which version and settings of robustlmm were used? How was the best alternative chosen when two images had the same reward probability, and how was `pexploit_postins` computed? Which values went into the t-tests of Figure 2A? Which baseline was used, and were outlier trials removed from the final amplitudes?'''
md(S)
for i,c in enumerate(cells): c['id']=f'cell-{i:02d}'; c['source']=c['source'].splitlines(True)
nb=dict(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}},nbformat=4,nbformat_minor=5)
E='entries/campbell-2023/'
json.dump(nb,open(E+'reproduce_campbell_2023.ipynb','w'),indent=1,ensure_ascii=False);open(E+'reproduce_campbell_2023.ipynb','a').write('\n')
txt=' '.join(''.join(c['source']) for c in cells);print(len(cells),[w for w in('—','rather','TEXT') if w in txt])
E
python3 gen.py
cd ~/work/encore-registry/encore-registry/entries/campbell-2023; rm -rf __pycache__
printf 'matplotlib\nnumpy\nopenpyxl\npandas\npython-picard\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: campbell-2023
type: reproduction
title: Alcohol cue exploration and the P3 in hazardous drinkers (Campbell et al. 2023)
description: Tests the findings of Campbell et al. (2023) on OpenNeuro ds004595, which holds the EEG
  and behaviour of 27 hazardous drinkers and 26 controls in a three-armed bandit with novel alcohol
  and non-alcohol images. It rebuilds the choices after each novel image, the paper's POMDP weights
  (BONUS and IEV) and the P3a and P3b amplitudes from the raw recordings, and relates them with
  robust mixed models. The image ratings of the paper are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_campbell_2023.ipynb
  title: Reproducing Campbell et al. (2023) from OpenNeuro ds004595
  runtime_minutes: 8
helpers:
- bandit.py
- readings.py
- rlmm.py
related:
- id: openneuro:ds004595/1.0.0
  relation: uses_data
- id: doi:10.5334/cpsy.96
  relation: reproduces
E
cd ../..; python tools/entry.py lock entries/campbell-2023 2>&1 | tail -3; python tools/entry.py check entries/campbell-2023 2>&1 | tail; date -u
```

```
104 []
wrote campbell-2023/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Tue Dec 29 16:24:22 UTC 2026
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; time python tools/entry.py run entries/campbell-2023 2>&1 | tail -15; date -u; ls -R executed/campbell-2023 | head
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb/rec.py <<'E'
# writes the attempt record and README
import yaml
NB='reproduce_campbell_2023.ipynb'
K="ASSUMPTION. The robust model uses the tuning constant 1.345 for the scales, the default of older versions of robustlmm. The paper cites Koller 2016 and names no version or setting. On the authors' deposited table this setting returns the printed standard errors and the current default (2.28) does not."
ROB="The robust mixed model is a Python implementation of the estimator of the R package robustlmm (Koller 2016), as R cannot be installed in the locked environment. On the authors' deposited table it returns the paper's printed estimates to 0.002."
EEG="ASSUMPTION. The paper removed electrodes, epochs and ICA components after visual inspection (Methods, EEG Data Preprocessing and Analysis) and lists none of them. Automatic rules modelled on the authors' deposited APPLE_GC_Bandit.m stand in, namely z above 3 of the distance-corrected variance or z above 5 of the kurtosis for electrodes, z above 3 of deviation, variance or range for epochs, and the correlation with the vertical eye channel for components."
READ="ASSUMPTION. The criterion's open readings of the P3 do not all agree. Adopted are the trial before the insertion (Figure 1B legend and the deposited GC_Bandit_Step2_ERP_TF_Analyses.m), the type of the inserted image (same code), the baseline of -200 to 0 ms (same code; the text gives none) and removal of single trials on P3a and P3b (Methods, Modeling Approach and Outlier Removal, \"ERP trial outliers\", \"for 2 predictors\"). Every combination is shown."
TIE="Insertions whose two familiar images share a reward probability (31.8%) count a choice of either as the best alternative, and trials without a response are left out. The paper settles neither. The outcome is the same under every reading of both."
Q="Question for the authors. Which electrodes, epochs and components were removed, by what rule, and was the Mahalanobis rule applied to the final amplitudes? The Methods name visual inspection and a distance of 13.82 without the two variables."
P3=[ROB,K,EEG,READ]
o=[]
def add(c,out,notes,measured=None,dev=None,assumed=False,tag=None,blocked=None):
    d=dict(claim=c,outcome=out)
    if blocked: d['blocked_by']=blocked
    else: d.update(notebook=NB,output='claim:'+c)
    if measured is not None: d['measured']=measured
    if assumed: d['assumed']=True
    d['notes']=notes
    if dev: d['deviations']=dev
    o.append(d)
R,P,N='reproduced','partially_reproduced','not_reproduced'
add('demographics-groups-matched',R,"No variable differs at .05. Age p .655 (t), .624 (Mann-Whitney), .872 (Yuen); education .152, .307, .437; chi-square p for sex .875, tobacco .413, ethnicity .922, race .344. Means, SDs and the sex counts match Supplemental Table 1. The printed p for tobacco (.638) and race (.231) are not obtained from the deposited codes.",dev=["The tests are not named in the paper. A t-test, a Mann-Whitney test and Yuen's test on 20% trimmed means (the robust reading) are all run, as the criterion lists."])
add('audit-bdi-group-difference',R,"All four means are within tolerance. AUDIT p at most 2.5e-08 and BDI p .019 (t), .005 (Mann-Whitney), .025 (Yuen).",[1.308,10.593,4.615,11.444],["The test is not named in the paper. A t-test, a Mann-Whitney test and Yuen's test are all run, as the criterion lists."])
add('bdi-audit-correlation',P,"Rho 0.388, p .0455, over the 27 hazardous drinkers. The sign and significance hold and the value is below the tolerance (0.4005 to 0.4895). BDI and AUDIT agree between participants.tsv and the authors' own table, so the printed 0.445 does not follow from the deposited scores. Leaving one participant out gives 0.314 to 0.474.",0.388)
for c,x in(('alcohol-image-ratings',''),('alcohol-ratings-audit-correlation',' AUDIT is there.')):
    add(c,'blocked',"The pleasantness ratings of the images are in none of the snapshot's 652 files (participants.tsv, the code folder's tables, the recordings and their sidecars were searched), and the paper names no other place for its data (\"All data and code to recreate these analyses are available at OpenNeuro.org accession #ds004595\")."+x+" The column alc_pref of code/Analysis scripts in R/megadf_long.csv has no description and is not on the 1 to 9 scale of the ratings.",blocked='data_missing')
add('fig2a-exploration-peaks-post-insertion',R,"Responded trials, insertion to post-insertion trial, controls 0.264 to 0.403 and hazardous drinkers 0.282 to 0.420; over all trials 0.241 to 0.389 and 0.270 to 0.413. It rises in 25 of 26 controls and 25 of 27 hazardous drinkers. The values per cue type do not match Supplemental Figure 1A and 1B (controls, post-insertion, 0.306 for alcohol and 0.495 for non-alcohol, where the bars read about 0.39 and 0.41).")
add('fig2a-exploit-more-than-explore',N,"The best alternative is chosen more often than the novel image under every reading of ties and denominator, never significantly (0.014 to 0.061, p .110 to .705). The reading nearest the paper, a choice of either tied image counted as best, gives 0.061 with SE 0.038 (t 1.59, p .118) where the paper's numbers imply SE 0.023. The first reading listed (ties left out) gives 0.045, p .299. The authors' table gives -0.009 (p .79) for the post-insertion trial, and 0.086 (t 3.03, p .004) when its insertion and post-insertion columns are averaged. Question for the authors. Which values went into this t-test, and how was the best alternative chosen when two images tied?",0.061,["The paper does not say how ties in reward probability or trials without a response are treated. All readings of the criterion are run, and one that ranks by the model's action value, as the deposited novelty_choice_reclassify.m does. All give the same outcome."])
add('fig2a-explore-more-than-worst',P,"The novel image is chosen more often than the worst alternative under every reading (p below .001), by 0.116 to 0.295, all outside the tolerance around 0.064. The measured value is that of the reading nearest the paper, in which either tied image counts as both best and worst (t 4.26). With ties left out it is 0.220.",0.119,["The paper does not say how ties in reward probability or trials without a response are treated. All readings of the criterion are run and give the same outcome."])
CUE="Cue type is that of the inserted image. The Results say \"in response to the presentation of each novel cue type\", the deposited GC_Bandit_Step2_ERP_TF_Analyses.m sorts trials by the inserted type, and p(novel) in the authors' table correlates at 0.993 with it and at 0.684 with the chosen type. By the chosen type the effect is absent."
BOTH="Both defaults that robustlmm has had for the scales (tuning constant 1.345 and 2.28) are run, as the paper names no setting. The outcome is the same."
add('fig2b-group-cue-interaction',R,"All 20 readings by inserted type (ties, denominator, scale constant) are within tolerance, -0.369 to -0.469, p below .0001 by the t distribution and the normal. The measured value is the first reading listed (ties left out). With either tied image as best it is -0.424 (SE 0.092). By the type of the chosen image the coefficient is -0.040 to -0.078, p at least .345. Standardised, the main value is -1.26.",-0.469,[ROB,BOTH,CUE,TIE])
add('fig2b-hd-explore-alcohol',R,"Control minus hazardous drinker for alcohol, -0.226 with ties left out (SE 0.096, p .018) and -0.237 with either tied image as best (SE 0.087, p .006, FDR p .012). All readings by inserted type are within tolerance, -0.189 to -0.237, largest FDR p .037. By chosen type, -0.033 to -0.064, not significant.",-0.226,[ROB,BOTH,CUE,TIE])
add('fig2b-controls-explore-nonalcohol',R,"Control minus hazardous drinker for non-alcohol, 0.243 with ties left out (SE 0.096, p .011, FDR p .018) and 0.186 with either tied image as best (SE 0.087, p .032). All readings by inserted type are within tolerance, 0.180 to 0.243, largest FDR p .038. Leaving out one participant can bring p to .055. By chosen type it is at most 0.020 and not significant.",0.243,[ROB,BOTH,CUE,TIE])
add('pomdp-fit-choice-correlation',R,"Reading (a), curves of best, worst and novel over trials since insertion, Pearson, M 0.760, SD 0.185, controls against hazardous drinkers t -0.29, p .773. Spearman 0.741. With the weights the deposited evalfit function applies (the non-alcohol ones for all images) M 0.724 and SD 0.267, the printed SD, and 47 of 53 values equal the deposited ones. Reading (b), single choices, gives 0.44 to 0.48, outside tolerance. The groups differ under no reading (p at least .61).",0.760,["What is correlated is taken from the deposited noveltyMDPfloats_aud.m, the model's and the observed choice curves of the best, worst and novel option over trials since insertion, the criterion's reading (a).","The model is a Python port of the deposited MATLAB code, whose fitted weights it returns to 4e-05."])
JOINT="IEV and BONUS weights for the two cue types are fitted together in one model of all choices, as the deposited hogeveen_fitmdp_aud_v2.m and noveltyMDPfloats_aud.m do. Discount 0.9, novelty rate 0.05 and the softmax with unit inverse temperature come from the same code. The likelihood is convex, so one start replaces its 20 random ones."
add('bonus-iev-coefficient-correlation',R,"Alcohol rho -0.1925, p .167; non-alcohol rho -0.298, p .030. With separate fits per cue type, -0.218 (p .117) and -0.210 (p .131).",[-0.1925,-0.2982],[JOINT])
add('fig2c-bonus-group-cue-interaction',R,"-0.126 (SE 0.060), p .041. The outcome depends on the setting of the robust model. With the tuning constant 2.28 the estimate is the same (SE 0.064) and p is .055 by the t distribution and .0495 by the normal. Leaving out one participant puts p above .05 in 18 of 53 cases. The main effects are not significant (group p .168, cue p .213). Separate fits per cue type, which the authors' code does not use, give an interaction of the opposite sign (0.248, p .002). Question for the authors. Which version and settings of robustlmm were used?",-0.126,[ROB,K,JOINT],True)
add('fig2c-hd-higher-alcohol-bonus',R,"Control minus hazardous drinker -0.150 (SE 0.070), p .032 uncorrected and .064 with the false discovery rate correction over two tests that the Methods state. The effect is significant only without that correction. With separate fits per cue type the contrast is 0.082 (p .233). Question for the authors. Are the printed p-values of the paired comparisons corrected?",-0.150,[ROB,K,JOINT,"ASSUMPTION. The criterion names two readings of p, corrected (Methods, Modeling Approach and Outlier Removal) and uncorrected (as printed), and they disagree. The uncorrected one is adopted, because the printed .031 equals the p of the printed estimate and SE without correction, and the deposited R code requests no correction."],True)
add('fig2d-iev-no-difference',R,"Cue 0.013 (SE 0.075, p .861), group 0.038 (SE 0.106, p .724), interaction -0.076 (SE 0.106, p .475). Averaged over the other factor, group p .997 and cue p .639. With separate fits per cue type, which the authors' code does not use, IEV is higher for alcohol (0.141, p .004).",dev=[ROB,BOTH,JOINT])
add('fig3-p3a-three-way-choice',N,"0.099 (SE 0.083), p .236. The direction and size fit the claim, and it is significant in none of 47 readings (smallest p .102). With controls and alcohol as reference levels the coefficient is -0.099. Per SD of the amplitude it is 0.128. The difference comes from the EEG. The choices rebuilt here with the authors' deposited P3a give 0.156 (p .041), and the authors' choices with the P3a rebuilt here 0.108 (p .177). The rebuilt P3a correlates at 0.66 with the deposited one. "+Q,0.099,P3+[TIE],True)
add('fig3-hd-p3a-alcohol-exploration',N,"Alcohol minus non-alcohol within hazardous drinkers 0.071 (SE 0.059, p .231), hazardous drinkers minus controls for alcohol -0.035 (p .558). No reading gives a positive contrast with p below .05. On the authors' table the first is 0.133 (SE 0.050, p .008) and the second 0.054 (p .211), so the printed contrast is the first. "+Q,0.071,P3+[TIE],True)
add('p3b-not-related-to-choice',R,"Three-way term -0.082 (SE 0.091), p .367, beside the paper's -0.045 (SE 0.08). No other P3b term is significant (p at least .241). Five of 47 readings give p below .05 (smallest .012), all with the baseline of -500 to 0 ms and the insertion trial as the pre-insertion trial. "+Q,dev=P3+[TIE],assumed=True)
add('fig4-bonus-p3a-stronger-alcohol',R,"Averaged over groups the slope is 0.078 greater for alcohol (SE 0.033, p .017). The cue by P3a coefficient has the size 0.118 (SE 0.047, p .013) with hazardous drinkers as reference and 0.038 with controls. With the trial before the insertion, 8 of 17 readings give a significant averaged difference; the others use the chosen cue type or the baseline of -500 to 0 ms. With the insertion trial as the pre-insertion trial none of 16 does. "+Q,[0.078,0.118],P3+[JOINT],True)
add('fig4-bonus-p3a-hd-only',R,"Hazardous drinkers 0.118 (SE 0.047, p .011, FDR p .022), controls 0.038 (SE 0.046, p .407). Beside the paper's numbers, 0.116 belongs to hazardous drinkers and the printed 0.04 (SE 0.037) to controls, as the authors' table confirms for hazardous drinkers (0.117, SE 0.040, p .003). Hazardous drinkers show the difference at p below .05 in 10 of 17 readings with the trial before the insertion and in none of 16 with the insertion trial; controls in none. "+Q,dev=P3+[JOINT],assumed=True)
add('fig4-iev-p3a-three-way',P,"The interaction is negative, -0.318 (SE 0.093, p .001), and larger than the tolerance allows (-0.309 to -0.145). The contrast is within tolerance, -0.190 (SE 0.067, FDR p .009) against non-alcohol within hazardous drinkers and -0.231 (FDR p .001) against controls for alcohol. The P3a slope for alcohol in hazardous drinkers is -0.171. With controls as the reference group the coefficient is 0.318. Six readings meet the criterion in full (the trial before the insertion and the inserted cue type, with another outlier rule or the baseline of -500 to 0 ms). No reading with the insertion trial as the pre-insertion trial gives a significant interaction. "+Q,[-0.318,-0.190],P3+[JOINT],True)
add('fig5-iev-p3b-three-way',R,"Interaction 0.239 (SE 0.101, p .020), hazardous drinkers minus controls for alcohol 0.189 (SE 0.058, p .001, FDR p .002). With controls as the reference group the coefficient is -0.239. Within hazardous drinkers, alcohol minus non-alcohol is 0.160 (p .024), and on the authors' table this is the contrast that gives the printed 0.171. Fifteen of 34 readings meet the criterion in full; none with the insertion trial as the pre-insertion trial does. "+Q,[0.239,0.189],P3+[JOINT],True)
add('fig5-bonus-p3b-no-relation',R,"P3b p .574, cue by P3b .170, group by P3b .417, three-way .063. In four readings with the baseline of -500 to 0 ms the three-way term has p at most .025, and there neither slope within hazardous drinkers is significant (FDR p at least .52), so the criterion gives the same outcome. "+Q,dev=P3+[JOINT],assumed=True)
add('figs1-response-time-insertion',R,"Mean response times before, on and after the insertion (ms), controls non-alcohol 686, 838, 705 and alcohol 705, 804, 734; hazardous drinkers non-alcohol 697, 778, 700 and alcohol 702, 831, 735. The insertion trial is the longest in all four, and in 22 to 26 participants of each.")
F=[]
def f(kind,st,sev=None,tag=None,about=None):
    d=dict(kind=kind)
    if about: d['about']=about
    d['statement']=st
    if sev: d['severity']=sev
    if tag: d.update(notebook=NB,output=tag)
    F.append(d)
f('metadata_error',"The model value files code/Model/<Original_ID>_aud_pomdp_itrl_values.txt end with rows of another participant in 47 of the 53 participants' files. The files have a row per trial with a response, and the deposited script does not clear its array between participants, so a participant with fewer such trials than the one before keeps that one's last rows (up to 34). Nothing in the files marks them. The BONUS columns of options 1 and 2 are also swapped against the order given in the script's comment.",'critical','finding-leftover-rows')
f('data_missing',"The pleasantness ratings of the 36 images are not in the dataset, though the paper says all its data are. Two findings of the paper rest on them.",'major','finding-image-ratings')
f('metadata_error',"In sub-026, sub-027 and sub-028 each event code above 15 is split into two rows, S with its low four bits and R with its high four bits. Cues and outcomes are labelled STATUS, and a missed response (99) appears as S 3 with R 6, labelled Left Button. An analysis by trial_type finds no cues in these recordings and counts missed responses as button presses.",'major','finding-split-event-codes')
f('metadata_insufficient',"The events do not say which images were shown, their cue type, their reward probability or whether one was newly inserted; duration, sample, response_time and stim_file are empty. These are only in code/Model/model_dat_aud_bandit.csv, whose rows no description links to the events. By order they agree on every response, image and outcome.",'major','finding-no-image-identity')
f('metadata_insufficient',"The columns of the authors' analysis table, code/Analysis scripts in R/megadf_long.csv, have no description, and 37 of its 50 columns are named in no README, JSON file or script. pexploit_postins, half of the paper's main behavioural measure, cannot be derived from the trial table (best correlation 0.87, equal in at most 13 of 106 rows), and no deposited script computes it.",'major','finding-derived-table')
f('metadata_error',"In sub-004, sub-005, sub-020, sub-021, sub-022 and sub-023 the eye channels are named FT9 and FT10, the mastoid channels TP9 and TP10, with scalp positions, and the unused and EKG channels EOG and SCR. The authors' code takes these channels by number in every recording, and FT10 minus FT9 follows the blinks at Fp1 (correlation 0.50 to 0.95 in five, 0.35 in sub-004).",'major','finding-eye-channel-names')
f('data_missing',"What was rejected from the EEG by eye is not deposited. There are no derivatives, no channel status and no list of rejected epochs, and code/BANDIT_ICAs.xlsx numbers the removed components of decompositions that are not in the dataset. The paper's P3 amplitudes cannot be rebuilt exactly (correlation 0.66 and 0.60 with the deposited ones here).",'major','finding-rejections-absent')
f('format_error',"code/Model/AUD_allsubspomdpparamfit.csv is written with ten values in a format of nine, so from the second line on each line starts with the last value of the participant before, and the columns do not line up. allsubsparams_aud.mat holds the same values intact.",'minor','finding-shifted-csv')
f('metadata_error',"The EEG sidecar files give the ground as AFz, which is also a recorded channel (the paper says FPz), count all 66 channels as MISC with no EOG or ECG, and leave channel types and units empty. The coordinate system file says \"This is a bug so just ignore\".",'minor','finding-eeg-sidecar')
f('other',"9 of the 27 hazardous drinkers have a deposited AUDIT score at or below the criterion the paper states for the group (over 7 for men, over 6 for women), the lowest 3. The paper says they were scored again 18 to 32 months after recruitment, and the files do not say which score they hold.",'minor','finding-audit-below-criterion','data')
f('code_mismatch',"The deposited aud_bandit.Rmd sets P3a and P3b to the insertion-trial columns (P3a_ins, P3b_ins) under a comment that says post-insertion trials. The paper's P3 results come from the post-insertion columns. The insertion column gives 0.080 (p .215) for the Figure 3 interaction and the post-insertion column the printed 0.155.",tag='finding-code-and-paper')
f('code_mismatch',"The paper removes ERP trial outliers at a Mahalanobis distance of 13.82 for two predictors. The deposited GC_Bandit_Step2_ERP_TF_Analyses.m computes the distance of P3a from the distribution of P3b, one variable, with a P3b window of 232 to 520 ms where the paper has 230 to 430 ms, and then overwrites the averages without the outliers by averages of all trials.",tag='finding-code-and-paper')
f('code_mismatch',"The function evalfit of the deposited noveltyMDPfloats_aud.m applies the non-alcohol weights to alcohol images when it computes the fit of the model. The printed SD of the fit (0.267) comes from this version. With the fitted weights the mean is 0.760 and the SD 0.185.",tag='finding-code-and-paper')
f('code_mismatch',"The Methods state a false discovery rate correction for the paired comparisons. The deposited R code requests none, and the printed p-values are uncorrected. With the correction the group difference in BONUS for alcohol cues has p .064 where the paper prints .031.",tag='finding-code-and-paper')
f('paper_inconsistency',"The BONUS by P3a result for hazardous drinkers is printed as b = 0.04, SE = 0.037, p = 0.003, which cannot all hold. On the authors' table hazardous drinkers have 0.117 (SE 0.040, p .003), so the printed estimate and SE are those of controls.")
f('paper_inconsistency',"The Results describe the contrasts 0.133 (Figure 3) and 0.171 (Figure 5) as hazardous drinkers relative to controls. On the authors' table these are alcohol minus non-alcohol within hazardous drinkers. Hazardous drinkers minus controls for alcohol are 0.054 (p .211) and 0.160 (p .009).")
f('paper_inconsistency',"Supplemental Figure 1A and 1B do not match the trial data or Figure 2B. The bars show groups that differ by about 0.03 and 0 in choosing the novel image on the post-insertion trial, where the data give 0.306 against 0.442 (alcohol) and 0.495 against 0.396 (non-alcohol), and they show about 0.35 on the pre-insertion trial, when the image had not yet appeared.")
f('methods_unavailable',"Question for the authors. Which electrodes, epochs and ICA components were removed, by what rule, and which trials did the Mahalanobis rule remove from the final amplitudes, on which two variables? The Methods say only that data were inspected visually and give the threshold. The baseline window is not given either.")
f('methods_unavailable',"Question for the authors. Which version and settings of robustlmm were used? The tuning constant of the scales decides whether the BONUS interaction is significant (p .041 with 1.345, .055 with 2.28).")
f('methods_unavailable',"Question for the authors. How was the best alternative chosen when the two familiar images had the same reward probability (31.8% of insertions), were trials without a response counted, and which values went into the t-tests of Figure 2A? No reading gives the printed t of 2.73 for the post-insertion trial.")
rec=dict(schema_version=3,id='campbell-2023-01',datasets=[dict(archive='openneuro',id='ds004595',version='1.0.0',doi='10.18112/openneuro.ds004595.v1.0.0',relation='primary')],paper='doi:10.5334/cpsy.96',date='2026-12-29',entry='campbell-2023',provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52542501882')),outcomes=o,findings=F)
class D(yaml.SafeDumper):
    def ignore_aliases(self,x): return True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,indentless)
rt=''
s=yaml.dump(rec,Dumper=D,sort_keys=False,allow_unicode=True,width=98)
assert '—' not in s and 'rather' not in s
open(rt+'attempts/campbell-2023-01.yaml','w').write(s)
C={c['id']:c for c in yaml.safe_load(open(rt+'claims/campbell-2023.yaml'))['claims']}
SH={'demographics-groups-matched':'The groups match in sex, tobacco use, ethnicity, race, age and education','audit-bdi-group-difference':'Hazardous drinkers have higher AUDIT and BDI scores','bdi-audit-correlation':'BDI and AUDIT correlate within hazardous drinkers (rho 0.445)','alcohol-image-ratings':'Hazardous drinkers rate alcohol images as more pleasant','alcohol-ratings-audit-correlation':'Those ratings rise with AUDIT','fig2a-exploration-peaks-post-insertion':'The novel image is sampled on the trial after its insertion','fig2a-exploit-more-than-explore':'On that trial the best alternative is chosen more than the novel image','fig2a-explore-more-than-worst':'On that trial the novel image is chosen more than the worst alternative','fig2b-group-cue-interaction':'Explore minus exploit depends on group and cue type','fig2b-hd-explore-alcohol':'Hazardous drinkers explore novel alcohol images more','fig2b-controls-explore-nonalcohol':'Controls explore novel non-alcohol images more','pomdp-fit-choice-correlation':'The POMDP fits the choices equally well in both groups','bonus-iev-coefficient-correlation':'BONUS and IEV weights correlate negatively for non-alcohol cues only','fig2c-bonus-group-cue-interaction':'BONUS depends on group and cue type','fig2c-hd-higher-alcohol-bonus':'Hazardous drinkers have a higher BONUS for alcohol','fig2d-iev-no-difference':'IEV does not differ by group or cue type','fig3-p3a-three-way-choice':'Choice depends on group, cue type and P3a together','fig3-hd-p3a-alcohol-exploration':'Exploring alcohol goes with a larger P3a in hazardous drinkers','p3b-not-related-to-choice':'P3b is not related to choice','fig4-bonus-p3a-stronger-alcohol':'BONUS relates to P3a more strongly for alcohol','fig4-bonus-p3a-hd-only':'That holds in hazardous drinkers only','fig4-iev-p3a-three-way':'IEV depends on group, cue type and P3a together','fig5-iev-p3b-three-way':'IEV depends on group, cue type and P3b together','fig5-bonus-p3b-no-relation':'BONUS is not related to P3b in hazardous drinkers','figs1-response-time-insertion':'Responses are slowest on the insertion trial'}
W={R:'Reproduced',P:'Partially reproduced',N:'Not reproduced','blocked':'Blocked: data missing'}
rows='\n'.join(f"| {SH[x['claim']]} | {W[x['outcome']]}{' (rests on an assumption)' if x.get('assumed') else ''} |" for x in o)
open(rt+'entries/campbell-2023/README.md','w').write(f'''# Campbell et al. (2023) from OpenNeuro ds004595

Tests the findings of [Campbell et al. (2023)](https://doi.org/10.5334/cpsy.96) on
[OpenNeuro ds004595](https://openneuro.org/datasets/ds004595/versions/1.0.0), snapshot 1.0.0: EEG
and behaviour of 27 hazardous drinkers and 26 controls in a three-armed bandit where novel alcohol
and non-alcohol images appear.

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The P3 results depend on which electrodes, epochs and components are removed. The authors did this
by eye and did not deposit the choices, so automatic rules stand in for them. With the authors' own
P3a amplitudes the Figure 3 interaction appears; with those rebuilt here it does not. The attempt
record, with the assumptions and the problems found in the dataset, is
[`attempts/campbell-2023-01.yaml`](../../attempts/campbell-2023-01.yaml).

Checks made: the events of all 53 recordings against the trial table (response, image and outcome of
every trial), the participant data against the authors' table, the timing of the brain response
between participants (established in 40 of 53), the ported POMDP against the authors' fitted weights,
and the robust mixed model against the paper's printed numbers on the authors' own table.

- `reproduce_campbell_2023.ipynb`: the analysis. It takes about eight minutes, most of it streaming
  the EEG.
- `bandit.py`: loading the snapshot, the trials after each novel image, the POMDP and the P3.
- `rlmm.py`: the robust linear mixed model of Koller (2016), as in the R package robustlmm.
- `readings.py`: the P3 models under every reading the claims leave open.
''')
from collections import Counter;print(Counter(x['outcome'] for x in o),sum(bool(x.get('assumed')) for x in o),len(o),len(F),set(SH)==set(C),[x['claim'] for x in o]==list(C))
E
echo ok
```

```
Installed kernelspec registry-campbell-2023 in executed/campbell-2023/.venv/share/jupyter/kernels/registry-campbell-2023
pass  reproduce_campbell_2023.ipynb  (267 s)

real	4m31.266s
user	11m6.940s
sys	1m46.112s
Tue Dec 29 16:29:00 UTC 2026
executed/campbell-2023:
reproduce_campbell_2023.ipynb
result.json
```

```
ok
```

**Agent**

The notebook ran in 267 s. Next I'll compare its outputs with the numbers I wrote from.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/runtime_minutes: 8/runtime_minutes: 5/' entries/campbell-2023/entry.yaml; sed -i 's/about eight minutes/about five minutes/' $TMPDIR/w/nb/rec.py
$TMPDIR/w/v/bin/python - <<'E'
import json,re,difflib,base64
n=json.load(open('executed/campbell-2023/reproduce_campbell_2023.ipynb'));new=[]
k=0
for c in n['cells']:
    if c['cell_type']!='code': continue
    for o in c['outputs']:
        if o['output_type']=='stream':
            if o['name']=='stderr': print('STDERR',o['text'][:300] if isinstance(o['text'],str) else ''.join(o['text'])[:300])
            new+=''.join(o['text']).splitlines()
        elif o['output_type']=='display_data' and 'image/png' in o['data']:
            open(f'/tmp/claude-1001/w/nb/x{k}.png','wb').write(base64.b64decode(o['data']['image/png']));k+=1
old=open('/tmp/claude-1001/w/nb/out.txt').read().splitlines()
O=set(l.strip() for l in old)
d=[l for l in new if l.strip() not in O]
i=next(j for j,l in enumerate(d) if l.startswith("Files with 'rating'"))
print('\n'.join(l[:400] for l in d[:i])); print(k,'figs')
E
```

```
53 recordings in 149 s
Mean response at FCz and POz (-50 to 450 ms) of each participant against the mean of the others, shifted by -250 to 250 ms:
best lag within 20 ms of zero in 40 of 53; median best lag 0 ms; median r at zero 0.64
The others:
       best lag (ms)  r at best lag  r at zero
10602            -54           0.43      -0.22
10603           -116           0.49       0.03
10611            -28           0.71       0.26
10613           -116           0.57       0.20
10618            -46           0.55      -0.00
10627             26           0.51       0.16
10630             62           0.30       0.12
10634            190           0.40       0.26
10636           -158           0.43       0.40
10638             32           0.59       0.07
10646            -80           0.51      -0.08
10649             36           0.51       0.25
10653            180           0.74       0.41
230 three-way models in 65 s; converged 230; rows per model 104 to 106
  controls and alcohol as reference: P3 0.039 (0.033) p 0.2412; cue x P3 -0.061 (0.064) p 0.3439; group x P3 -0.052 (0.053) p 0.3277; three-way 0.082 (0.091) p 0.3671
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import json
n=json.load(open('executed/campbell-2023/reproduce_campbell_2023.ipynb'))
for c in n['cells']:
    t=c['metadata'].get('tags',[])
    if any(x.startswith('finding-') for x in t):
        print('##',t,'|',''.join(c['source'])[:130].replace('\n',' / '));print(''.join(''.join(o.get('text','')) for o in c['outputs'])[:500])
E
```

```
## ['finding-image-ratings'] | import bandit /  / names = list(bandit.files()) / print("Files with 'rating' in their name:", [f for f in names if "rating" in f.lower()
Files with 'rating' in their name: []
Files that are not stimuli, code or recordings: ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', '.datalad/config']
participants.tsv: ['participant_id', 'Original_ID', 'sex', 'age', 'GROUP', 'BDI', 'AUDIT', 'EDUCATION']
code/participants_info.xlsx: ['PID', 'sex', 'age', 'ethnicity', 'race', 'BDI', 'years_edu', 'Grp', 'AUD.dx.past12', 'AUD.dx.lifetime', 'AUD.severity', 'AUDIT', 'AUDIT.change', 'Tobac
## ['finding-split-event-codes'] | import bandit /  / for sub in ("sub-001", "sub-026", "sub-027", "sub-028"): /     e = bandit.table(f"{sub}/eeg/{sub}_task-ThreeArmedBand
sub-001: rows with a cue code S101 to S106: 350; rows S99 (no response): 46; rows coded R: 0
sub-026: rows with a cue code S101 to S106: 0; rows S99 (no response): 0; rows coded R: 709
sub-027: rows with a cue code S101 to S106: 0; rows S99 (no response): 0; rows coded R: 708
sub-028: rows with a cue code S101 to S106: 0; rows S99 (no response): 0; rows coded R: 701
 onset  trial_type value
92.686    Fixation  S  1
93.458      STATUS  S 10
93.458      STATUS  R  6
94.766 Left Button  S  3
95.000
## ['finding-no-image-identity'] | import bandit /  / e = bandit.table("sub-001/eeg/sub-001_task-ThreeArmedBandit_events.tsv", sep="\t") / print("Columns of events.tsv, an
Columns of events.tsv, and how many of 1401 rows have a value: {'onset': 1401, 'duration': 0, 'sample': 0, 'trial_type': 1401, 'response_time': 0, 'stim_file': 0, 'value': 1401}
Values of trial_type: {'Fixation': 350, 'FB: Win': 171, 'FB: Loss': 133, 'Up Button': 123, 'Left Button': 110, 'Right Button': 71, 'CUE: 132': 66, 'CUE: 123': 64, 'CUE: 213': 63, 'CUE: 231': 54, 'CUE: 321': 53, 'CUE: 312': 50, 'No Response': 46, 'FB: No Resp': 46, 'STATUS': 1}
Files that describe the column
[... 57 more lines not kept]
```

**Agent**

Everything matches the draft. I'm making two small additions (search the `.R` file too, and print the range of `alc_pref`), then running the final pass.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python3 - <<'E'
s=open('findings.py').read()
s=s.replace('f.endswith((".json", "README", ".m", ".Rmd")) and "sub-" not in f','f.endswith((".json", "README", ".m", ".R", ".Rmd")) and "sub-" not in f')
s=s.replace('''print("README mentions ratings:"''','''a = bandit.table("code/Analysis scripts in R/megadf_long.csv").alc_pref
print(f"alc_pref, the only column whose name could mean a rating of alcohol: {a.min():.2f} to {a.max():.2f} (ratings were 1 to 9)")
print("README mentions ratings:"''')
s=s.replace('''print("Files that describe the columns or the task:", [f for f in bandit.files() if f.endswith("events.json")][:2])''','''print("events.json:", " ".join(bandit.get("sub-001/eeg/sub-001_task-ThreeArmedBandit_events.json").decode().split())[:900])''')
open('findings.py','w').write(s)
E
cat > q.py <<'E'
import sys;sys.path.insert(0,'entries/campbell-2023')
import bandit
print(bandit.get('participants.json').decode()[:900]);print(bandit.get('README').decode()[:1500])
E
PYTHONDONTWRITEBYTECODE=1 ../v/bin/python q.py
python3 - <<'E'
s=open('/tmp/claude-1001/w/nb/findings.py').read()
c=s.split('#%% ')
import re
keep=[c[1]]+[x for x in c if x.startswith(('finding-image','finding-no-image','finding-derived'))]
open('/tmp/claude-1001/w/nb/f3.py','w').write(''.join('#%% '+x for x in keep))
E
PYTHONDONTWRITEBYTECODE=1 ../v/bin/python run.py f3.py | cut -c1-1100
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/x1.png"
}
```

```
{
  "participant_id": {
    "Description": "unique participant identifier"
  },
  "Original_ID": {
    "Description": "participant identifier from recording"
  },
  "sex": {
    "Description": "sex of the participant"
  },
  "age": {
    "Description": "age of the participant"
  },
  "GROUP": {
    "Description": "GROUP of the participant"
  },
  "BDI": {
    "Description": "BDI of the participant"
  },
  "AUDIT": {
[... 38 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python3 - <<'E'
s=open('code.py').read()
s=s.replace('''    print(name, lines)
''','''    print(f"{name}, plotted means (error bars SE; a tied image counts as both best and worst):", lines)
''')
open('code.py','w').write(s)
E
python3 gen.py && python3 rec.py; cd ~/work/encore-registry/encore-registry; rm -rf entries/campbell-2023/__pycache__; grep -nE "—|\brather\b|\*\*" entries/campbell-2023/{README.md,entry.yaml,*.py} attempts/campbell-2023-01.yaml | head; time python tools/entry.py all entries/campbell-2023 2>&1 | tail -12; date -u
```

```
104 []
Counter({'reproduced': 17, 'partially_reproduced': 3, 'not_reproduced': 3, 'blocked': 2}) 10 25 20 True True
entries/campbell-2023/bandit.py:50:def table(name, **kw):
entries/campbell-2023/bandit.py:52:    return pd.read_excel(b, **kw) if name.endswith("xlsx") else pd.read_csv(b, **kw)
entries/campbell-2023/bandit.py:156:    return np.stack([ok, ok * (1 - u), ok * u, ok * (1 - u) ** 2, 2 * ok * u * (1 - u), ok * u ** 2], -1)
entries/campbell-2023/bandit.py:304:    c = np.concatenate([[0], (2 * n + 1) / (n ** m * (n + 1) ** m)]) / (4 * np.pi)
entries/campbell-2023/readings.py:118:                k_sigma=ks, dropped=n0 - len(d), **r)
entries/campbell-2023/rlmm.py:33:        a = s ** (1 / (s + 1))
entries/campbell-2023/rlmm.py:34:        self.c = k - a ** (-s)
entries/campbell-2023/rlmm.py:39:        tail = self.k - 1 / np.maximum(ax - self.d, 1e-9) ** self.s
entries/campbell-2023/rlmm.py:44:        return np.where(ax <= self.c, 1.0, self.s / np.maximum(ax - self.d, 1e-9) ** (self.s + 1))
entries/campbell-2023/rlmm.py:60:    r2 = (_U - key[:, :1] * psi_scaled(_U) + key[:, 1:] * _V) ** 2
Installed kernelspec registry-campbell-2023 in executed/campbell-2023/.venv/share/jupyter/kernels/registry-campbell-2023
0 error(s)
pass  reproduce_campbell_2023.ipynb  (270 s)

real	4m44.307s
user	11m32.582s
sys	1m48.706s
Tue Dec 29 16:34:19 UTC 2026
```

**Agent**

One of your style rules is no bold except the Result openers, and the notebook breaks it in places. I'll fix that and re-run, since the edit changes the run stamp, then hand over.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python3 - <<'E'
s=open('gen.py').read()
s=s.replace("def md(s): cells.append(dict(cell_type='markdown',metadata={},source=s.strip()))","def md(s): cells.append(dict(cell_type='markdown',metadata={},source=re.sub(r'\\*\\*(?!Result: )([^*\\n]+)\\*\\*',r'\\1',s).strip()))")
s=s.replace("print(len(cells),","print(sorted(set(re.findall(r'\\*\\*[A-Z][^*\\n]+\\*\\*',txt))));print(len(cells),")
open('gen.py','w').write(s)
E
python3 gen.py; cd ~/work/encore-registry/encore-registry
python tools/entry.py all entries/campbell-2023 2>&1 | tail -3 && python tools/entry.py handover entries/campbell-2023 2>&1 | tail -5
rm -rf entries/campbell-2023/__pycache__; git status --short; git check-ignore executed; ls executed/campbell-2023/handover; date -u
```

```
['**Result: not reproduced (exploit more than explore).**', "**Result: not reproduced (hazardous drinkers' slope), resting on an assumption.**", '**Result: not reproduced (three-way interaction), resting on an assumption.**', '**Result: partially reproduced (explore more than the worst).**', '**Result: partially reproduced, resting on assumptions.**', '**Result: partially reproduced.**', '**Result: reproduced (across groups), resting on assumptions.**', '**Result: reproduced (alcohol BONUS), resting on an assumption.**', '**Result: reproduced (alcohol cues).**', '**Result: reproduced (hazardous drinkers only), resting on assumptions.**', '**Result: reproduced (interaction), resting on an assumption.**', '**Result: reproduced (interaction).**', '**Result: reproduced (non-alcohol cues).**', '**Result: reproduced, resting on an assumption.**', '**Result: reproduced, resting on assumptions.**', '**Result: reproduced.**']
104 []
Installed kernelspec registry-campbell-2023 in executed/campbell-2023/.venv/share/jupyter/kernels/registry-campbell-2023
0 error(s)
pass  reproduce_campbell_2023.ipynb  (275 s)
wrote executed/campbell-2023/handover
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
?? attempts/campbell-2023-01.yaml
?? entries/campbell-2023/
?? scripts
executed
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; ls -la entries/campbell-2023; ls -la scripts .idea | head -5; python3 - <<'E'
import json
n=json.load(open('executed/campbell-2023/handover/reproduce_campbell_2023.ipynb'))
s=[''.join(c['source']) for c in n['cells'] if c['cell_type']=='markdown']
print(len(n['cells']),[x[:90] for x in s if 'Result' in x or 'missing effect' in x or 'Summary' in x])
E
git diff --stat; tail -c 300 attempts/campbell-2023-01.yaml
```

```
total 252
drwxr-xr-x   2 runner runner   4096 Dec 29 16:39 .
drwxr-xr-x 716 runner runner  28672 Dec 29 14:46 ..
-rw-r--r--   1 runner runner   3778 Dec 29 16:29 README.md
-rw-r--r--   1 runner runner  19720 Dec 29 16:21 bandit.py
-rw-r--r--   1 runner runner    948 Dec 29 16:29 entry.yaml
-rw-r--r--   1 runner runner   7762 Dec 29 15:20 readings.py
-rw-r--r--   1 runner runner 103621 Dec 29 16:34 reproduce_campbell_2023.ipynb
-rw-r--r--   1 runner runner     53 Dec 29 16:24 requirements.in
-rw-r--r--   1 runner runner  57823 Dec 29 16:24 requirements.lock.txt
-rw-r--r--   1 runner runner  10401 Dec 29 15:17 rlmm.py
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 14:34 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 14:34 scripts
86 ['## Figure 2A: when the novel image is sampled\n\nClaim `fig2a-exploration-peaks-post-inserti', '## Figure 2A: novel, best and worst on the post-insertion trial\n\nClaim `fig2a-exploit-more', '## Figure 2B: explore minus exploit by group and cue type\n\nClaim `fig2b-group-cue-interact', '## Fit of the POMDP\n\nClaim `pomdp-fit-choice-correlation`. Estimates from the POMDP model ', '## Correlation of BONUS and IEV weights\n\nClaim `bonus-iev-coefficient-correlation`. Partic', '## Figure 2C: BONUS by group and cue type\n\nClaim `fig2c-bonus-group-cue-interaction`. Expl', '## Figure 2D: IEV by group and cue type\n\nClaim `fig2d-iev-no-difference`. IEV coefficients', '## Figure 3: choice and P3a\n\nClaim `fig3-p3a-three-way-choice`. Explore minus exploit choi', "The choices rebuilt here with the authors' P3a give 0.156 (p = .041), and the authors' cho", '## Choice and P3b\n\nClaim `p3b-not-related-to-choice`. P3b amplitude was not related to exp', '## Figure 4: BONUS and P3a\n\nClaim `fig4-bonus-p3a-stronger-alcohol`. Across groups, the re', '## Figure 4: IEV and P3a\n\nClaim `fig4-iev-p3a-three-way`. IEV coefficients were predicted ', '## Figure 5: IEV and P3b\n\nClaim `fig5-iev-p3b-three-way`. IEV coefficients were predicted ']
hors. How was the be
[... 3 more lines not kept]
```

**Agent**

The handover still shows one interpretive paragraph: the swap test, which points to the EEG cleaning. The round 1 verifier shouldn't see it, so I'm folding it into the Figure 3 Result.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python3 - <<'E'
s=open('gen.py').read()
s=s.replace("""md(s); code(src,h.split()); md('\\n\\n'.join(R[i] for i in ids))""","""md(s); code(src,h.split()); res='\\n\\n'.join(R[i] for i in ids)
        if ids[0]=='fig3-p3a-three-way-choice': pending=res
        else: md(res)
    elif h=='swap':
        md(MD['swap:before']); code(src); md(pending+'\\n\\n'+MD['swap'])""")
open('gen.py','w').write(s)
E
python3 gen.py; cd ~/work/encore-registry/encore-registry
python tools/entry.py all entries/campbell-2023 2>&1 | tail -2 && python tools/entry.py handover entries/campbell-2023 2>&1 | tail -2
rm -rf entries/campbell-2023/__pycache__
python3 - <<'E'
import json
for f in('handover/','' ):
    n=json.load(open(f'executed/campbell-2023/{f}reproduce_campbell_2023.ipynb'));t=[''.join(c['source']) for c in n['cells']]
    print(f,len(t),any('missing effect' in x for x in t),sum('**Result' in x for x in t),sum(c['cell_type']=='code' and any(o['output_type']=='error' for o in c['outputs']) for c in n['cells']))
i=[k for k,x in enumerate(t) if 'missing effect' in x][0];print(t[i]);print(''.join(''.join(o.get('text','')) for o in n['cells'][i-1]['outputs']))
E
python tools/claims_check.py --help >/dev/null 2>&1; git status --short attempts claims entries questions; date -u
```

```
['**Result: not reproduced (exploit more than explore).**', "**Result: not reproduced (hazardous drinkers' slope), resting on an assumption.**", '**Result: not reproduced (three-way interaction), resting on an assumption.**', '**Result: partially reproduced (explore more than the worst).**', '**Result: partially reproduced, resting on assumptions.**', '**Result: partially reproduced.**', '**Result: reproduced (across groups), resting on assumptions.**', '**Result: reproduced (alcohol BONUS), resting on an assumption.**', '**Result: reproduced (alcohol cues).**', '**Result: reproduced (hazardous drinkers only), resting on assumptions.**', '**Result: reproduced (interaction), resting on an assumption.**', '**Result: reproduced (interaction).**', '**Result: reproduced (non-alcohol cues).**', '**Result: reproduced, resting on an assumption.**', '**Result: reproduced, resting on assumptions.**', '**Result: reproduced.**']
103 []
0 error(s)
pass  reproduce_campbell_2023.ipynb  (276 s)
wrote executed/campbell-2023/handover
handover/ 85 False 0 0
 103 True 17 0
**Result: not reproduced (three-way interaction), resting on an assumption.** The interaction has the paper's direction and a size within tolerance (0.099, SE 0.083), but p = .236, and it is not significant under any of the 47 readings (smallest p .102).

**Result: not reproduced (hazardous drinkers' slope), resting on an assumption.** Within hazardous drinkers the slope for alcohol minus non-alcohol is 0.071 (SE 0.059, p = .231); between groups for alcohol it is -0.035 (p = .558). No reading gives a positive contrast with p below .05 (the smallest p of a within-group contrast is .081).

The choices rebuilt here with the authors' P3a give 0.156 (p = .041), and the authors' choices with the P3a rebuilt here give 0.108 (p = .177). The missing effect therefore comes from the EEG cleaning, in which this attempt had to replace the authors' unlisted rejections by rules. It does not come from the behaviour or the model.
Whi
[... 8 more lines not kept]
```

**Agent**

Steps 1 to 6 are done for campbell-2023. The entry passes its checks with 0 errors, the notebook runs from a clean environment, and the handover package is built. Of 25 claims, 17 were reproduced, 3 partially reproduced, 3 not reproduced and 2 blocked. I have not verified my own work, and nothing is committed or pushed.

## 1. Outcomes

"Assumed" marks outcomes that rest on a stated assumption.

| Claim | Outcome | Key numbers (paper in brackets) |
|---|---|---|
| demographics-groups-matched | reproduced | smallest p .152 |
| audit-bdi-group-difference | reproduced | means 1.31, 10.59, 4.62, 11.44 |
| bdi-audit-correlation | partially reproduced | rho .388, p .046 (.445) |
| alcohol-image-ratings | blocked, data_missing | ratings not deposited |
| alcohol-ratings-audit-correlation | blocked, data_missing | ratings not deposited |
| fig2a-exploration-peaks-post-insertion | reproduced | .264 to .403 and .282 to .420 |
| fig2a-exploit-more-than-explore | not reproduced | .061, p .118 (.063, p .008) |
| fig2a-explore-more-than-worst | partially reproduced | .119, p < .001 (.064) |
| fig2b-group-cue-interaction | reproduced | -.424; -.469 with ties left out (-.416) |
| fig2b-hd-explore-alcohol | reproduced | -.237; -.226 with ties left out (-.208) |
| fig2b-controls-explore-nonalcohol | reproduced | .186; .243 with ties left out (.208) |
| pomdp-fit-choice-correlation | reproduced | .760 (.737) |
| bonus-iev-coefficient-correlation | reproduced | -.193 and -.298 (-.192 and -.298) |
| fig2c-bonus-group-cue-interaction | reproduced, assumed | -.126, p .041 (-.126, p .038) |
| fig2c-hd-higher-alcohol-bonus | reproduced, assumed | -.150, p .032 uncorrected, .064 corrected (-.15, p .031) |
| fig2d-iev-no-difference | reproduced | all p at least .47 |
| fig3-p3a-three-way-choice | not reproduced, assumed | .099, p .236 (.155, p .025) |
| fig3-hd-p3a-alcohol-exploration | not reproduced, assumed | .071, p .231 (.133, p .007) |
| p3b-not-related-to-choice | reproduced, assumed | p .367 (p .575) |
| fig4-bonus-p3a-stronger-alcohol | reproduced, assumed | .078 and .118 (.078 and .116) |
| fig4-bonus-p3a-hd-only | reproduced, assumed | hazardous drinkers p .022, controls p .41 (corrected) |
| fig4-iev-p3a-three-way | partially reproduced, assumed | -.318, outside tolerance (-.227); contrast -.190 (-.179) |
| fig5-iev-p3b-three-way | reproduced, assumed | .239 and .189 (.198 and .171) |
| fig5-bonus-p3b-no-relation | reproduced, assumed | all P3b terms p at least .063 |
| figs1-response-time-insertion | reproduced | insertion trial longest in all four |

- **Figure 3:** the miss comes from the EEG cleaning. With the authors' deposited P3a amplitudes and my rebuilt choices, the interaction appears (.156, p .041).
- **Fragile results:**
  - The BONUS interaction loses significance when any one of 18 of the 53 participants is left out.
  - The Figure 4 and 5 relations disappear if the insertion trial is used as the "pre-insertion" trial.

## 2. The dataset, assumptions and questions

**Problems in the data** (snapshot 1.0.0, the only one published):
- **Critical:** 47 of 53 participants' model value files end with another participant's rows, and two BONUS columns are swapped.
- **Major:**
  - The image ratings are missing.
  - In sub-026, sub-027 and sub-028, event codes are split in two, and missed responses are labelled as left button presses.
  - The events do not identify images or insertions.
  - The authors' analysis table is undocumented, and its exploit measure cannot be derived from the trials.
  - Six recordings name their eye and mastoid channels as scalp electrodes.
  - What was rejected from the EEG is not deposited.
- **Minor:** a parameter file has shifted lines, the EEG sidecars contain errors, and 9 of 27 hazardous drinkers score at or below the paper's AUDIT criterion.

**Timing check:** the brain response confirmed event timing in 40 of 53 recordings. It was inconclusive in the other 13, although their events match the trial table on every trial.

**Problems in the paper and its code:** seven findings are recorded. The main one is that the deposited R script uses the insertion-trial P3, while the printed numbers come from the post-insertion P3.

**Assumptions:**
- Automatic rules replace the authors' visual EEG rejection.
- The robust model uses the older robustlmm default (1.345), the setting that returns the printed standard errors.
- For Figure 2C, the uncorrected p is used, as printed.
- For the P3, the adopted readings are:
  - the trial before the insertion as the pre-insertion trial;
  - the inserted image's cue type;
  - a -200 to 0 ms baseline;
  - outliers removed trial by trial.

**Questions for the paper's authors:**
1. What was removed from the EEG, by what rule, and with what baseline?
2. Which robustlmm version and settings were used?
3. How were tied alternatives and missed responses handled, and what went into the Figure 2A t-tests?

I asked a reader no questions.

## 3. Protocol points

1. **Competing rules for readings.** "Reproduced if any reading matches" and "adopt the best-supported reading" can conflict. I used the first only where the criterion says so, and the second for method details. This is why fig4-iev-p3a is partial although six other readings pass in full.
2. **Methods against the printed numbers.** The Methods come first, but the printed p-values show the stated correction was not applied. I adopted the printed version as an assumption.
3. **Authors' derived tables inside the dataset.** The protocol does not say whether they can decide an outcome. I used them only as checks.
4. **Software that cannot be installed.** The protocol offers `not_runnable` but does not mention reimplementing the method. I wrote the R estimator in Python and checked it against the printed numbers.
5. **When a choice counts as assumed.** It is unclear for choices settled by deposited code. I did not mark those as assumed.
6. **`measured` when no reading matches.** This is undefined. I recorded the reading nearest the paper.
7. **Seeds.** The rules do not cover a fully deterministic analysis. I stated that none are used.
8. **Handover.** The tool removes only the Result cells, so interpretation elsewhere reaches the round 1 verifier. I moved one such paragraph into a Result cell. Comments on the data checks remain.
9. **Step references.** "Step 6" can mean step 1.6 or the handover step. I read it from context.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 4.6 minutes (276 s), mostly streaming the EEG. The session ran from 14:35 to 16:45 UTC.
- **Failures:** no claim was blocked for time, and all models converged. One draft run outside the notebook took 55 minutes because my test script set the thread limit too late. The notebook is not affected.
- **When committing:** `git status` also lists sandbox placeholders at the repository root (such as `.bashrc`, `.idea`, `scripts`). They are not part of this work. The commit should hold only `entries/campbell-2023/` and `attempts/campbell-2023-01.yaml`.

## End of run

86 turns, 122 minutes, $10.08 at API prices, result: success.
