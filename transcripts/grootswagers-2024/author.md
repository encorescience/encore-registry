# grootswagers-2024 · author · run 52519897952

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R . | grep -v '^./.git' | head -150
```

**Agent calls Bash**

```bash
cat claims/grootswagers-2024.yaml; ls -la paper; cat docs/archives/openneuro.md; nproc; free -g; df -h .
```

**Agent calls Bash**

```bash
cat README.md docs/design.md
```

```
<persisted-output>
Output too large (51.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1c43d12-ac10-4892-9102-6e31c07b6365/tool-results/b5mz138ta.txt

Preview (first 2KB):
Tue Dec 29 12:45:34 UTC 2026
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

```
<persisted-output>
Output too large (63.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1c43d12-ac10-4892-9102-6e31c07b6365/tool-results/bmwmkotid.txt

Preview (first 2KB):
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
[... 9 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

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
 "file_path": "claims/grootswagers-2024.yaml",
 "allow_large": true
}
```

**Agent calls Bash**

```bash
cat README.md docs/design.md
```

```
1	# Claims for Grootswagers, Robinson, Shatek & Carlson (2024), PLoS Computational Biology, tested on
2	# OpenNeuro ds004357.
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-29, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC10798643, JATS), main text, Methods,
7	# Table 1, all figure legends and the captions of S1 to S8 Figs. The two supplementary documents
8	# supplied (s009, s010) are the reviewers' comments and the authors' response, used only as background.
9	# The S1 to S8 image files were not supplied. Figures 2, 3, 4, 5, 6 and the supplementary searchlight
10	# (6.67 Hz) and 20 Hz interaction figures were viewed as the image files in the paper's repository.
11	#
12	# Code read: github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c. It holds
13	# the experiment script, the MATLAB scripts for preprocessing, decoding, statistics and figures, the
14	# raw text of the online triplet task (data_online_triplets/) and the paper's result files (results/).
15	# The result files were not opened. The default of the LDA classifier was read in CoSMoMVPA
16	# (mvpa/cosmo_classify_lda.m, master branch, 2026-12-29). The dataset's data were not looked at.
17	#
18	# Data the paper used. EEG: 16 participants (11 female, 5 male, 18 to 27 years), 128 channels, BrainVision
19	# ActiChamp, online reference FCz, 1000 Hz. 256 gratings, all combinations of 4 orientations (22.5, 67.5,
20	# 112.5, 157.5 degrees), 4 spatial frequencies (2.17, 1.58, 0.98, 0.39 cycles per degree), 4 colours (RGB
[... 1108 more lines not kept]
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 438 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper . entries entries/fouke-2025 tools; cat docs/archives/openneuro.md; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (55.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1c43d12-ac10-4892-9102-6e31c07b6365/tool-results/brcyijs28.txt

Preview (first 2KB):
.:
total 620
drwxr-xr-x  20 runner runner    4096 Dec 29 12:45 .
drwxr-xr-x   4 runner runner    4096 Dec 29 12:45 ..
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 29 12:25 .bash_profile
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 29 12:25 .bashrc
drwxr-xr-x   5 runner runner    4096 Dec 29 12:45 .claude
-rw-r--r--   1 runner runner       0 Dec 29 12:45 .env
-rw-r--r--   1 runner runner       0 Dec 29 12:45 .env.development
-rw-r--r--   1 runner runner       0 Dec 29 12:45 .env.development.local
-rw-r--r--   1 runner runner       0 Dec 29 12:45 .env.local
-rw-r--r--   1 runner runner       0 Dec 29 12:45 .env.production
-rw-r--r--   1 runner runner       0 Dec 29 12:45 .env.production.local
-rw-r--r--   1 runner runner       0 Dec 29 12:45 .env.test
-rw-r--r--   1 runner runner       0 Dec 29 12:45 .env.test.local
drwxr-xr-x  14 runner runner    4096 Dec 29 12:45 .git
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1c43d12-ac10-4892-9102-6e31c07b6365/tool-results/brcyijs28.txt; grep -n "openneuro\|OpenNeuro" $R | head; ls -la paper entries/fouke-2025; wc docs/archives/openneuro.md; nproc; free -g; df -h .
```

```
811:-rw-r--r--  1 runner runner  11391 Dec 26 17:10 build_openneuro_targets.py
854:# OpenNeuro
856:- **Datasets.** An OpenNeuro dataset, named by its accession number:
857:  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
858:  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
859:  and iEEG. The registry's list, `targets/openneuro.json`, is built from
860:  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
861:  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
866:  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
867:  several places, none required: the paper DOI fields of OpenNeuro's metadata
entries/fouke-2025:
total 152
drwxr-xr-x   2 runner runner  4096 Dec 29 12:25 .
drwxr-xr-x 711 runner runner 28672 Dec 29 12:25 ..
-rw-r--r--   1 runner runner  2144 Dec 29 12:25 README.md
-rw-r--r--   1 runner runner   907 Dec 29 12:25 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 29 12:25 omr.py
-rw-r--r--   1 runner runner 79403 Dec 29 12:25 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 29 12:25 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 29 12:25 requirements.lock.txt
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 docs/archives/openneuro.md; ls papers papers/author-notes questions 2>/dev/null | head -40; cat papers/datasets/grootswagers-2024.yaml; which uv python R Rscript octave; python -V
```

```
# OpenNeuro

- **Datasets.** An OpenNeuro dataset, named by its accession number:
  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
  and iEEG. The registry's list, `targets/openneuro.json`, is built from
  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
  records its layout (how many files of each BIDS kind, with their sizes),
  the BIDS validator's errors, whether it has events files and derivatives,
  and its top-level files with their checksums; for now it holds three
  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
  several places, none required: the paper DOI fields of OpenNeuro's metadata
  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
  citations. The builder reads DOIs, PubMed ids and Nature links from all of
  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 9000 attempts/fouke-2025-01.yaml; ls entries/fouke-2025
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
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 22000 attempts/fouke-2025-01.yaml | grep -n "findings:" -A60 | head -120; python - <<'E'
import re
t=open('paper/10.1371-journal.pcbi.1011760.txt').read()
i=[m.start() for m in re.finditer('Methods',t)]
print(len(t),i)
print(t[4000:20000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import json,urllib.request,os
q='{ snapshot(datasetId: "ds004357", tag: "1.0.1") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"python"})
d=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
json.dump(d,open(os.environ["TMPDIR"]+"/w/files.json","w"))
print(d["description"])
for f in d["files"]: print(f["size"],f["annexed"],f["id"][:20],f["filename"])
print(d["files"][5]["urls"])
q='{ dataset(id:"ds004357"){ snapshots { tag created } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"python"})
print(urllib.request.urlopen(r).read())
E
python $TMPDIR/w/ls.py
```

```
{'Name': 'Features-EEG', 'ReferencesAndLinks': [''], 'HowToAcknowledge': 'Grootswagers T., Robinson A.K., Shatek S.M., Carlson T.A. (2024). Mapping the Dynamics of Visual Feature Coding: Insights into Perception and Integration. PLoS Computational Biology, 20(1) e1011760 https://doi.org/10.1371/journal.pcbi.1011760'}
64 False 7d91f0a3f6952411d500 CHANGES
548 False f49a650ee30b92c2858e README
643 False 50558e2be228f407c716 dataset_description.json
385 False 89b38f1fc35f86ddd51e .gitattributes
286 False 89b1f958067fdd473dca participants.json
555 False 94241ae1be7ea8c37505 participants.tsv
213 False e1590dcf18f1ce3ec810 task-rsvp_eeg.json
2051 False 19df72c7d438f4f5272b task-rsvp_events.json
1420449280 True SHA256E-s1420449280- sub-16/eeg/sub-16_task-rsvp_eeg.eeg
21118 True SHA256E-s21118--1dce sub-16/eeg/sub-16_task-rsvp_eeg.vhdr
1288150 True SHA256E-s1288150--66 sub-16/eeg/sub-16_task-rsvp_eeg.vmrk
4501300 True SHA256E-s4501300--73 sub-16/eeg/sub-16_task-rsvp_events.tsv
1343944480 True SHA256E-s1343944480- sub-15/eeg/sub-15_task-rsvp_eeg.eeg
21118 True SHA256E-s21118--7bcf sub-15/eeg/sub-15_task-rsvp_eeg.vhdr
1286689 True SHA256E-s1286689--bc sub-15/eeg/sub-15_task-rsvp_eeg.vmrk
4499619 True SHA256E-s4499619--ee sub-15/eeg/sub-15_task-rsvp_events.tsv
1268201680 True SHA256E-s1268201680- sub-14/eeg/sub-14_task-rsvp_eeg.eeg
21118 True SHA256E-s21118--108e sub-14/eeg/sub-14_task-rsvp_eeg.vhdr
1287124 True SHA256E-s1287124--e6 sub-14/eeg/sub-14_task-rsvp_eeg.vmrk
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
t=open('paper/10.1371-journal.pcbi.1011760.txt').read()
i=t.find('## Methods',40000); print(t[i:i+17500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
import json,urllib.request
d=json.load(open('files.json'))
u={f['filename']:f['urls'][0] for f in d['files']}
g=lambda n,k=None: urllib.request.urlopen(u[n]).read()
for n in ['CHANGES','README','dataset_description.json','participants.json','participants.tsv','task-rsvp_eeg.json','task-rsvp_events.json']: print('=====',n); print(g(n).decode())
b=g('sub-02/eeg/sub-02_task-rsvp_events.tsv').decode(); print(b[:1500]); print(b[-600:])
h=g('sub-02/eeg/sub-02_task-rsvp_eeg.vhdr').decode('utf8','replace'); print(h[:2000]); 
m=g('sub-02/eeg/sub-02_task-rsvp_eeg.vmrk').decode(); print(m[:1500]); print(m[-300:])
E
time curl -s -r 0-300000000 -o /dev/null "$(python -c "
import json;d=json.load(open('files.json'));print([f['urls'][0] for f in d['files'] if f['filename']=='sub-02/eeg/sub-02_task-rsvp_eeg.eeg'][0])")" -w '%{speed_download}\n'
git clone -q --filter=blob:none --no-checkout https://github.com/Tijl/features-eeg code && cd code && git checkout -q dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c -- '*.m' '*.py' ; git ls-tree -r -l dfc05dc | awk '{print $4,$5}' | head -100; date -u
```

```
===== CHANGES
1.0.1 2024-01-10
  - add paper
1.0.0 2023-04-26
  - new version

===== README
Grootswagers T., Robinson A.K., Shatek S.M., Carlson T.A. (2024). Mapping the Dynamics of Visual Feature Coding: Insights into Perception and Integration. PLoS Computational Biology, 20(1) e1011760 https://doi.org/10.1371/journal.pcbi.1011760

Experiment Details
Electroencephalography recordings from 16 subjects to fast streams of gabor-like stimuli.
Images were presented in rapid serial visual presentation streams at 6.67Hz and 20Hz rates. Participants performed an orthogonal fixation colour change detection task.

Experiment length: 1 hour

===== dataset_description.json
{
    "Name": "Features-EEG",
    "BIDSVersion": "1.0.2",
    "License": "CC0",
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/code; for f in run_preprocessing run_decoding run_searchlight_decoding run_decoding_timegen run_decoding_interactions run_decoding_conjunctions run_make_rdm; do echo "##### $f"; cat $f.m; done
```

```
##### run_preprocessing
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
    
    %% get files
    
    contfn = sprintf('data/derivatives/eeglab/sub-%02i_task-rsvp_continuous.set',partid);
    if isfile(contfn)
        fprintf('Using %s\n',contfn)
    	EEG_cont = pop_loadset(contfn);
[... 602 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/code; for f in bayesfactor_R_wrapper stats_decoding stats_timegen stats_decoding_interactions stats_decoding_conjunction plot_decoding_individual fdr; do echo "##### $f"; cat $f.m; done
```

```
##### bayesfactor_R_wrapper
function bf = bayesfactor_R_wrapper(data,varargin)
    %% Function that calls the standard ttestBF function in R from R Bayesfactor Package
    % Requires a working installation of R with the Bayesfactor package installed
    % This function works by writing data to a temporary textfile, creating
    % and calling a temporary R script, and reading in its outputs.
    %
    % @ Tijl Grootswagers, 2020
    %
    % Usage:
    %
    % bf = bayesfactor_R_wrapper(data, ...)
    %
    % Inputs:
    %   data            PxR data for P tests and R observations (subjects)
    % Optional inputs:
    %   'Rpath',p       a string with the path to Rscript. Use 'which Rscript'
    %                   in a unix terminal to find this path. This should
    %                   not be the path to R (default '/usr/local/bin/Rscript')
    %   'returnindex',r which BF to return, can be either 1 or 2 (default 1).
[... 674 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/code; cat plot_RSA.m | head -230; head -75 plot_decoding.m; which R Rscript
```

```
Exit code 1
%%
% addpath('~/Repository/CommonFunctions/matplotlib/')
% addpath('~/Repository/CommonFunctions/tSNE_matlab/')
% addpath('~/Repository/CommonFunctions/CircStat/')

%% load neural data
durations = [150 50];
if exist('results/EEG_RDMs.mat')
    fprintf('loading results/EEG_RDMs.mat')
    load('results/EEG_RDMs.mat')
else
    rdm_cell_all = {};
    for d = 1:2
        for s=1:16
            x=load(sprintf('results/sub-%02i_decoding_rdm_%ims.mat',s,durations(d)));
            rdm = cosmo_average_samples(x.rdm,'split_by',{'target1','target2'});
            stimtable = x.stimtable;
            stimtable.f_colour = stimtable.f_color;
            tv = rdm.a.fdim.values{1};
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; lscpu | grep -E "Model name|Thread|avx512f|L2" | cut -c1-120; grep -o -m1 avx512f /proc/cpuinfo
for f in mvpa/cosmo_classify_lda.m mvpa/cosmo_meeg_chan_neighborhood.m mvpa/cosmo_meeg_find_layout.m; do curl -s https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/$f | grep -v "^ *%" ; done
curl -s https://api.github.com/repos/CoSMoMVPA/CoSMoMVPA/commits/master | grep -m1 sha; curl -s https://api.github.com/repos/fieldtrip/fieldtrip/commits/master | grep -m1 sha
for f in EEG1005.lay elec1005.lay EEG1010.lay acticap-128ch-standard2.mat; do curl -s -o /dev/null -w "$f %{http_code} %{size_download}\n" https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/template/layout/$f; done; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > rs.py <<'E'
import json,time,requests,concurrent.futures as cf
d=json.load(open('files.json')); u={f['filename']:f['urls'][0] for f in d['files']}
url=u['sub-01/eeg/sub-01_task-rsvp_eeg.eeg']
for nw in (8,16):
    s=requests.Session(); t=time.time(); B=8*2**20
    with cf.ThreadPoolExecutor(nw) as ex: n=sum(ex.map(lambda i:len(s.get(url,headers={'Range':f'bytes={i*B}-{(i+1)*B-1}'}).content),range(75)))
    print(nw,n/1e6/(time.time()-t),'MB/s')
E
python -c "import requests" || pip install -q requests; python rs.py
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
ERROR: Could not install packages due to an OSError: [Errno 30] Read-only file system: '/home/runner/.local/bin/idna'

Traceback (most recent call last):
  File "/tmp/claude-1001/w/rs.py", line 1, in <module>
    import json,time,requests,concurrent.futures as cf
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ev.py <<'E'
import json,io,re,hashlib,urllib.request,collections,concurrent.futures as cf
import pandas as pd
d=json.load(open('files.json')); u={f['filename']:f['urls'][0] for f in d['files']}; sz={f['filename']:f['size'] for f in d['files']}
g=lambda n: urllib.request.urlopen(u[n]).read()
def one(s):
    p=f'sub-{s:02d}/eeg/sub-{s:02d}_task-rsvp_'
    ev=pd.read_csv(io.BytesIO(g(p+'events.tsv')),sep='\t'); h=g(p+'eeg.vhdr').decode('utf8','replace'); m=g(p+'eeg.vmrk').decode()
    mk=re.findall(r'^Mk\d+=([^,]*),([^,]*),(\d+)',m,re.M)
    c=collections.Counter((a,b) for a,b,_ in mk)
    e1=[int(x) for a,b,x in mk if b=='E  1']
    chans=re.findall(r'^Ch\d+=([^,]*),([^,]*),([^,]*),(.*)$',h,re.M)
    fs=re.search(r'SamplingInterval=(\S+)',h).group(1); fmt=re.search(r'BinaryFormat=(\S+)',h).group(1); 
    n=sz[p+'eeg.eeg']/4/len(chans)
    q=ev.groupby('sequencenumber').agg(n=('stimnumber','size'),u=('stimnumber','nunique'),soa=('soaduration','first'),t=('istarget','sum'))
    al=len(e1)-len(ev)
    import numpy as np
    off=np.array(e1[al:])-ev['sample'].values if al>=0 else None
    return dict(s=s,nev=len(ev),nseq=len(q),soa=q.soa.value_counts().to_dict(),perseq=q.n.unique(),uniq=q.u.unique(),tgt=(q.t.min(),q.t.max()),mk=dict(c),off=(off.min(),off.max()) if off is not None else None,nch=len(chans),fs=fs,fmt=fmt,ns=n,last=ev['sample'].max(),first=ev['sample'].min(),seqs=(ev.sequencenumber.min(),ev.sequencenumber.max()),chset=hashlib.md5(str([x[0] for x in chans]).encode()).hexdigest()[:6],res=set(x[2] for x in chans),unit=set(x[3] for x in chans),ref=set(x[1] for x in chans)),ev,[x[0] for x in chans],h
with cf.ThreadPoolExecutor(8) as ex: R=list(ex.map(one,range(1,17)))
for r in R: print(r[0])
ev=R[0][1]; print(ev.describe().T.to_string()); print(R[0][2]); print(R[0][3][2500:]) 
for a,b in [('f_ori','feature_ori'),('f_sf','feature_sf'),('f_color','feature_color'),('f_contrast','feature_contrast')]: print(ev.groupby([a,b]).size())
E
python -c "import pandas" 2>/dev/null || pip install -q pandas; python ev.py
```

```
Exit code 1
ERROR: Could not install packages due to an OSError: [Errno 30] Read-only file system: '/home/runner/.local/bin/f2py'

Traceback (most recent call last):
  File "/tmp/claude-1001/w/ev.py", line 2, in <module>
    import pandas as pd
ModuleNotFoundError: No module named 'pandas'
```

**Agent**

The sandbox blocks user-level pip installs, so I'm using a scratch venv.

**Agent calls Bash**

```bash
cd $TMPDIR/w; export UV_CACHE_DIR=$TMPDIR/uvc; uv venv -q ve --python 3.13 && uv pip install -q --python ve/bin/python numpy scipy pandas requests numba h5py fsspec aiohttp matplotlib threadpoolctl nbformat pyyaml jsonschema 2>&1 | tail -3; ve/bin/python rs.py; ve/bin/python ev.py; date -u
```

**Agent calls Bash**

```bash
cat $OLDPWD/entries/fouke-2025/omr.py 2>/dev/null | head -40; cd  sed -n 1,140p tools/entry.py; cat .github/workflows/*check* 2>/dev/null | head -5; ls ~/.cache/uv 2>/dev/null | head; df -h $TMPDIR
```

```
<persisted-output>
Output too large (267.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1c43d12-ac10-4892-9102-6e31c07b6365/tool-results/bop3g00s4.txt

Preview (first 2KB):
8 170.21032806503064 MB/s
16 233.5410653886296 MB/s
{'s': 1, 'nev': 20480, 'nseq': 80, 'soa': {0.05: 40, 0.15: 40}, 'perseq': array([256]), 'uniq': array([256]), 'tgt': (np.int64(2), np.int64(4)), 'mk': {('New Segment', ''): 1, ('Event', 'E  3'): 80, ('Event', 'E  1'): 20480, ('Event', 'E  2'): 20480}, 'off': (np.int64(1), np.int64(1)), 'nch': 191, 'fs': '1000', 'fmt': 'IEEE_FLOAT_32', 'ns': 1634855.7068062827, 'last': np.int64(2451233), 'first': np.int64(25576), 'seqs': (np.int64(0), np.int64(79)), 'chset': '3fc55a', 'res': {'12\r\nCh122=1', '-46\r\nCh8=1', '10\r\nCh92=1', '-82\r\nCh82=1', '-45\r\nCh90=1', '-27\r\nCh116=1', '18\r\nCh28=1', '36\r\nCh32=1', '-54\r\nCh34=1', '82\r\n\r\n[Comment]\r\n\r\nBrainVision Recorder Professional   -   V. 1.22.0001\r\n\r\n\r\nA m p l i f i e r  S e t u p\r\n============================\r\nNumber of channels: 127\r\nSampling Rate [Hz]: 1000\r\nSampling Interval [µS]: 1000\r\n\r\nChannels\r\n--------\r\n#     Name      Phys. Chn.    Resolution / Unit   Low Cutoff [s]   High Cutoff [Hz]   Notch [Hz]    Gradient         Offset\r\n1     Fp1         1          0.0488281 µV             DC              280              Off\r\n2     Fz          2          0.0488281 µV             DC              280              Off\r\n3     F3          3          0.0488281 µV             DC              280              Off\r\n4     F7          4          0.0488281 µV             DC              280              Off\r\n5     FT9         5          0.0488281 µV             DC              280              Off\r\n6     FC5         6          0.0488281 µV             DC              280              Off\r\n7     FC1         7          0.0488281 µV             DC              280              Off\r\n8     C3          8        
[... 3 more lines not kept]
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
[... 127 more lines not kept]
```

**Agent**

Parallel range reads reach about 200 MB/s, and the headers turn out to include electrode coordinates. I'm fixing the header parsing (CRLF) and surveying every recording.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/h=g(p+'eeg.vhdr').decode('utf8','replace')/h=g(p+'eeg.vhdr').decode('utf8','replace').replace('\\\\r','')/; s/m=g(p+'eeg.vmrk').decode()/m=g(p+'eeg.vmrk').decode().replace('\\\\r','')/" ev.py
python - <<'E'
s=open('ev.py').read()
s=s.replace("chans=re.findall(r'^Ch\\d+=([^,]*),([^,]*),([^,]*),(.*)$',h,re.M)","chans=re.findall(r'^Ch\\d+=([^,\\n]*),([^,\\n]*),([^,\\n]*),(.*)$',h.split('[Channel Infos]')[1].split('\\n[')[0],re.M)")
s=s.replace("print(R[0][3][2500:]) ","open('h1.txt','w').write(R[0][3]); import pickle; pickle.dump(R,open('ev.pkl','wb'))")
s=s.replace("for r in R: print(r[0])","for r in R: print({k:v for k,v in r[0].items()})")
open('ev.py','w').write(s)
E
ve/bin/python ev.py; grep -n "Coordinates" -A135 h1.txt | cut -c1-40 | paste -sd' ' | cut -c1-4500; sed -n '/Comment/,$p' h1.txt | sed -n '145,420p' | cut -c1-110 | head -60
```

```
{'s': 1, 'nev': 20480, 'nseq': 80, 'soa': {0.05: 40, 0.15: 40}, 'perseq': array([256]), 'uniq': array([256]), 'tgt': (np.int64(2), np.int64(4)), 'mk': {('New Segment', ''): 1, ('Event', 'E  3'): 80, ('Event', 'E  1'): 20480, ('Event', 'E  2'): 20480}, 'off': (np.int64(1), np.int64(1)), 'nch': 127, 'fs': '1000', 'fmt': 'IEEE_FLOAT_32', 'ns': 2458720.0, 'last': np.int64(2451233), 'first': np.int64(25576), 'seqs': (np.int64(0), np.int64(79)), 'chset': '1a3f30', 'res': {'0.0488281'}, 'unit': {'µV'}, 'ref': {''}}
{'s': 2, 'nev': 15324, 'nseq': 60, 'soa': {0.15: 31, 0.05: 29}, 'perseq': array([256, 220]), 'uniq': array([256, 220]), 'tgt': (np.int64(2), np.int64(4)), 'mk': {('New Segment', ''): 1, ('Event', 'E  2'): 15581, ('Event', 'E  1'): 15580, ('Event', 'E  3'): 60}, 'off': (np.int64(15168), np.int64(42202)), 'nch': 127, 'fs': '1000', 'fmt': 'IEEE_FLOAT_32', 'ns': 1707940.0, 'last': np.int64(1687434), 'first': np.int64(144), 'seqs': (np.int64(0), np.int64(59)), 'chset': '1a3f30', 'res': {'0.0488281'}, 'unit': {'µV'}, 'ref': {''}}
{'s': 3, 'nev': 20480, 'nseq': 80, 'soa': {0.15: 40, 0.05: 40}, 'perseq': array([256]), 'uniq': array([256]), 'tgt': (np.int64(2), np.int64(4)), 'mk': {('New Segment', ''): 1, ('Event', 'E  3'): 80, ('Event', 'E  1'): 20480, ('Event', 'E  2'): 20480}, 'off': (np.int64(1), np.int64(1)), 'nch': 127, 'fs': '1000', 'fmt': 'IEEE_FLOAT_32', 'ns': 2635340.0, 'last': np.int64(2621824), 'first': np.int64(115832), 'seqs': (np.int64(0), np.int64(79)), 'chset': '1a3f30', 'res': {'0.0488281'}, 'unit': {'µV'}, 'ref': {''}}
{'s': 4, 'nev': 20480, 'nseq': 80, 'soa': {0.15: 40, 0.05: 40}, 'perseq': array([256]), 'uniq': array([256]), 'tgt': (np.int64(2), np.int64(4)), 'mk': {('New Segment', ''): 1, ('Event', 'E  3'): 80, ('Event', 'E  1'): 20480, ('Event', 'E  2'): 20480}, 'off': (np.int64(1), np.int64(1)), 'nch': 127, 'fs': '1000', 'fmt': 'IEEE_FLOAT_32', 'ns': 2419300.0, 'last': np.int64(2410117), 'first': np.int64(25143), 'seqs': (np.int64(0), np.int64(79)
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > s2.py <<'E'
import json,io,re,urllib.request,numpy as np,pandas as pd,fsspec,h5py
d=json.load(open('files.json')); u={f['filename']:f['urls'][0] for f in d['files']}
g=lambda n: urllib.request.urlopen(u[n]).read()
p='sub-02/eeg/sub-02_task-rsvp_'
ev=pd.read_csv(io.BytesIO(g(p+'events.tsv')),sep='\t'); m=g(p+'eeg.vmrk').decode()
mk=re.findall(r'^Mk\d+=([^,]*),([^,]*),(\d+)',m,re.M)
e1=np.array([int(x) for a,b,x in mk if b=='E  1']); e3=np.array([int(x) for a,b,x in mk if b=='E  3'])
print('n',len(e1),len(e3),'first e3',e3[:4],'last',e3[-3:])
br=np.r_[0,np.where(np.diff(e1)>400)[0]+1,len(e1)]
print('marker runs',np.diff(br)); print('marker soa',[int(np.median(np.diff(e1[a:b]))) for a,b in zip(br[:-1],br[1:])])
q=ev.groupby('sequencenumber',sort=False).agg(n=('soaduration','size'),soa=('soaduration','first'),bs=('blocksequencenumber','first'),s0=('sample','min'),t0=('time_stimon','min'),e0=('eventnumber','min'))
print(q.T.to_string())
print('is TSV sample in e1-1:',np.isin(ev['sample']+1,e1).mean(), 'e1 idx of first row',np.where(e1-1==ev['sample'].iloc[0]))
dt=np.diff(ev.time_stimon)*1000
for lag in range(0,len(e1)-len(ev)+1,1):
    dd=np.diff(e1[lag:lag+len(ev)]); 
    r=np.median(abs(dd-dt)); bad=np.mean(abs(dd-dt)>8)
    if bad<0.02 or lag in(0,220,256): print('lag',lag,'median',r,'bad',bad,'max',abs(dd-dt).max())
f=fsspec.open(u['derivatives/cosmomvpa/sub-02_task-rsvp_cosmomvpa.mat'],block_size=2**20,cache_type='readahead').open()
h=h5py.File(f)
def walk(n,o):
    if isinstance(o,h5py.Dataset) and not n.startswith('#'): print(n,o.shape,o.dtype,o.chunks,o.compression)
h['ds'].visititems(walk)
S={k:h['ds/sa'][k][()].ravel() for k in ['stimnumber','sequencenumber','soaduration','blocksequencenumber','time_stimon','eventnumber'] if k in h['ds/sa']}
S=pd.DataFrame(S); print(len(S)); print(S.groupby('sequencenumber').agg(n=('soaduration','size'),soa=('soaduration','first')).T.to_string())
print('same rows as TSV', len(S)==len(ev) and (S.stimnumber.values==ev.stimnumber.values).all())
E
ve/bin/python s2.py
```

```
n 15580 60 first e3 [ 34596  75497  90714 106448] last [1658435 1673685 1689202]
marker runs [220 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256
 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256
 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256 256
 256 256 256 256 256 256 256]
marker soa [150, 150, 50, 50, 50, 50, 150, 150, 150, 50, 50, 150, 50, 150, 150, 150, 150, 50, 50, 150, 150, 50, 50, 150, 150, 150, 50, 150, 50, 150, 50, 50, 50, 50, 50, 150, 50, 150, 150, 50, 150, 50, 50, 150, 150, 150, 50, 150, 50, 150, 50, 50, 50, 150, 150, 50, 150, 150, 50, 50, 50]
sequencenumber          0             1             2            3              4              5              6              7              8              9              10             11            12             13             14             15             16             17             18             19             20             21             22             23             24             25             26             27             28             29             30             31             32             33             34             35            36            37            38            39            40            41            42            43            44            45            46            47            48            49            50            51            52            53            54            55            56            57            58            59
n               256.000000    256.000000    256.000000    256.00000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.00000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000     256.000000   
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/grootswagers-2024; cat > entries/grootswagers-2024/features_eeg.py <<'E'
"""Loading and measures for OpenNeuro ds004357 (Grootswagers et al. 2024, features EEG).

Everything is streamed from snapshot 1.0.1 of the dataset into memory. Where a parameter comes from:

- Filters, resampling, epochs: Methods, "EEG recording and preprocessing" (0.1 Hz high pass and 100 Hz low
  pass, EEGLAB default Hamming windowed sinc FIR, zero phase; epochs -100 to 600 ms; 250 Hz), in the order of
  run_preprocessing.m (github.com/Tijl/features-eeg at dfc05dc). The filter lengths are EEGLAB's defaults
  (pop_eegfiltnew: transition band 0.1 Hz for the high pass and 25 Hz for the low pass, order 3.3/(df/fs);
  pop_resample: Kaiser window, beta 5, cutoff 0.9 and transition 0.2 of the new Nyquist frequency). They are
  checked against the authors' own epochs in derivatives/cosmomvpa.
- LDA: CoSMoMVPA's cosmo_classify_lda, the classifier of run_decoding.m, with its default regularisation 0.01
  (the within-class covariance plus 0.01 times its mean variance on the diagonal).
- Folds: leave one sequence out (Methods, "Stimulus feature decoding"); two folds for the variant of the time
  generalisation (run_decoding_timegen.m) and for pairwise decoding (run_make_rdm.m).
- Bayes factors: ttestBF of the R package BayesFactor as called by stats_decoding.m, stats_timegen.m and
  stats_decoding_interactions.m: Cauchy prior of scale sqrt(2)/2 and the complement of a null interval.
- Onset, peak and jackknife: Methods, "Statistical inference", and stats_decoding.m.
"""
import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")   # numba threads run the loops, each with single-threaded BLAS

import concurrent.futures as cf
import ctypes
import io
import itertools
import json
import re
import time

import fsspec
import h5py
import numba as nb
import numpy as np
import pandas as pd
import requests
import scipy.fft
import scipy.linalg.cython_blas  # noqa: F401
import scipy.linalg.cython_lapack  # noqa: F401
from numba.extending import get_cython_function_address
from scipy.special import gammaln

DATASET, VERSION = "ds004357", "1.0.1"
GRAPHQL = "https://openneuro.org/crn/graphql"
SUBJECTS = list(range(1, 17))
FEATURES = ["ori", "sf", "color", "contrast"]
NAMES = {"ori": "orientation", "sf": "spatial frequency", "color": "colour", "contrast": "contrast"}
RATES = {"6.67 Hz": 0.15, "20 Hz": 0.05}
FS_RAW, FS = 1000, 250
PRE, POST = 25, 150                              # samples before and after onset at 250 Hz
TIMES = np.arange(-PRE, POST) * 4                # -100 to 596 ms
LAMBDA = 0.01
_session = requests.Session()
_session.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=32, max_retries=5))


# ---------------------------------------------------------------- files
def list_files(tag=VERSION):
    """The snapshot's files: name -> dict(size, id, url)."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
    r = _session.post(GRAPHQL, json={"query": q % (DATASET, tag)}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"]}


def _get(url, byte_range=None):
    headers = {"Range": f"bytes={byte_range[0]}-{byte_range[1]}"} if byte_range else {}
    for attempt in range(6):
        try:
            r = _session.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            if byte_range and len(r.content) != byte_range[1] - byte_range[0] + 1:
                raise OSError("short read")
            return r.content
        except (requests.RequestException, OSError):
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)


def read_text(files, name):
    return _get(files[name]["url"]).decode("utf-8", "replace").replace("\r", "")


def eeg_name(sub, suffix):
    return f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-rsvp_{suffix}"


def read_header(files, sub):
    """Channel names, sampling rate, resolution and electrode coordinates of the BrainVision header."""
    h = read_text(files, eeg_name(sub, "eeg.vhdr"))
    part = lambda name: h.split(f"[{name}]")[1].split("\n[")[0]
    ch = re.findall(r"^Ch\d+=([^,\n]*),([^,\n]*),([^,\n]*),(.*)$", part("Channel Infos"), re.M)
    xyz = np.array([[float(v) for v in m] for m in re.findall(r"^Ch\d+=(.*),(.*),(.*)$", part("Coordinates"), re.M)])
    th, ph = np.deg2rad(xyz[:, 1]), np.deg2rad(xyz[:, 2])
    pos = np.c_[np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)]   # x right, y front, z up
    return dict(names=[c[0] for c in ch], resolution=sorted({float(c[2]) for c in ch}), unit=sorted({c[3] for c in ch}),
                reference=sorted({c[1] for c in ch}), format=re.search(r"BinaryFormat=(\S+)", h).group(1),
                orientation=re.search(r"DataOrientation=(\S+)", h).group(1),
                fs=1e6 / float(re.search(r"SamplingInterval=(\S+)", h).group(1)), pos=pos, theta_phi=xyz[:, 1:])


def read_markers(files, sub):
    """Sample (from 0) of each marker, by its description."""
    m = re.findall(r"^Mk\d+=[^,]*,([^,]*),(\d+)", read_text(files, eeg_name(sub, "eeg.vmrk")), re.M)
    out = {}
    for name, pos in m:
        out.setdefault(name, []).append(int(pos) - 1)
    return {k: np.array(v) for k, v in out.items()}


def read_events_tsv(files, sub):
    return pd.read_csv(io.StringIO(read_text(files, eeg_name(sub, "events.tsv"))), sep="\t")


def open_derivative(files, sub):
    """The authors' epochs (CoSMoMVPA, MATLAB v7.3), opened for reading by ranges."""
    name = f"derivatives/cosmomvpa/sub-{sub:02d}_task-rsvp_cosmomvpa.mat"
    return h5py.File(fsspec.open(files[name]["url"], block_size=2 ** 20, cache_type="readahead").open(), "r")


def derivative_events(h):
    cols = ["stimnumber", "sequencenumber", "soaduration", "f_ori", "f_sf", "f_color", "f_contrast", "time_stimon"]
    d = pd.DataFrame({c: h["ds/sa"][c][()].ravel() for c in cols})
    return d.astype({c: int for c in cols if c.startswith("f_") or c.endswith("number")})


def load_events(files, sub):
    """One row per stimulus that is analysed, with the sample of its onset marker ("E  1").

    sub-02's recording started late: it holds the last 60 of the 80 sequences and part of the one before.
    run_preprocessing.m keeps the last 60. The deposited events.tsv of sub-02 lists the first 60 instead, so its
    rows are the wrong ones; the rows for the recorded sequences are taken from the authors' derivative."""
    onsets = read_markers(files, sub)["E  1"]
    if sub == 2:
        ev = derivative_events(open_derivative(files, sub))
    else:
        ev = read_events_tsv(files, sub)
        assert len(ev) == len(onsets)
    ev = ev.reset_index(drop=True)
    ev["marker"] = onsets[-len(ev):]
    return ev


# ---------------------------------------------------------------- preprocessing
def download_raw(files, sub, nchan=127, workers=12):
    """The whole recording in memory as float32 (channel, sample), in the file's units (0.0488281 uV)."""
    f = files[eeg_name(sub, "eeg.eeg")]
    frame = 4 * nchan
    n = f["size"] // frame
    assert n * frame == f["size"]
    raw = np.empty((nchan, n), np.float32)
    step = 2 ** 23 // frame

    def part(a):
        b = min(a + step, n)
        raw[:, a:b] = np.frombuffer(_get(f["url"], (a * frame, b * frame - 1)), "<f4").reshape(-1, nchan).T

    with cf.ThreadPoolExecutor(workers) as ex:
        list(ex.map(part, range(0, n, step)))
    return raw


def _firws(order, fc, window):
    """Windowed sinc low pass, cutoff fc in cycles per sample, unit gain at 0 Hz (firfilt's firws)."""
    k = np.arange(order + 1) - order / 2
    b = 2 * fc * np.sinc(2 * fc * k) * window
    return b / b.sum()


def preprocessing_kernel():
    """The three filters of run_preprocessing.m as one zero-phase kernel at 1000 Hz."""
    order_hp = int(np.ceil(3.3 / (0.1 / FS_RAW) / 2) * 2)          # pop_eegfiltnew(EEG, 0.1, [])
    hp = -_firws(order_hp, 0.05 / FS_RAW, np.hamming(order_hp + 1))
    hp[order_hp // 2] += 1
    order_lp = int(np.ceil(3.3 / (25 / FS_RAW) / 2) * 2)           # pop_eegfiltnew(EEG, [], 100)
    lp = _firws(order_lp, 112.5 / FS_RAW, np.hamming(order_lp + 1))
    nyq = 1 / 4                                                    # pop_resample(EEG, 250)
    order_aa = int(np.ceil((-20 * np.log10(0.002) - 7.95) / (14.36 * 0.2 * nyq / 2) / 2) * 2)
    aa = _firws(order_aa, 0.9 * nyq / 2, np.kaiser(order_aa + 1, 5))
    return np.convolve(np.convolve(hp, lp), aa), (order_hp, order_lp, order_aa)


def preprocess(raw, workers=4):
    """Filter, zero phase, and take every fourth sample. The ends are padded with the first and last value, as
    EEGLAB's firfilt does."""
    kernel, _ = preprocessing_kernel()
    half = len(kernel) // 2
    n = raw.shape[1]
    L = scipy.fft.next_fast_len(n + 2 * half + len(kernel), real=True)
    K = scipy.fft.rfft(kernel, L)
    out = np.empty((raw.shape[0], (n + 3) // 4), np.float32)

    def one(c):
        x = np.pad(raw[c].astype(np.float64), half, mode="edge")
        out[c] = scipy.fft.irfft(scipy.fft.rfft(x, L) * K, L)[2 * half:2 * half + n:4]

    with cf.ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, range(raw.shape[0])))
    return out


def epochs(cont, ev, soa):
    """Epochs of one rate as (time, sequence, stimulus, channel), stimuli in the order of their number.

    The event is at the 250 Hz sample at or before the marker, as EEGLAB's epoch() rounds down."""
    e = ev[np.isclose(ev.soaduration, soa)].sort_values(["sequencenumber", "stimnumber"])
    seqs = e.sequencenumber.unique()
    assert len(e) == 256 * len(seqs) and (e.stimnumber.values.reshape(-1, 256) == np.arange(256)).all()
    start = e.marker.values // 4
    X = np.empty((len(TIMES), len(seqs), 256, cont.shape[0]), np.float32)
    _fill(cont.T.copy(), start, X)
    return X, seqs


@nb.njit(parallel=True, cache=False)
def _fill(cT, start, X):
    T, S, N, C = X.shape
    for t in nb.prange(T):
        for s in range(S):
            for i in range(N):
                X[t, s, i] = cT[start[s * N + i] + t - PRE]


def recordings(files, subjects=SUBJECTS):
    """Yield (subject, events, continuous 250 Hz data), downloading the next recording while one is analysed."""
    with cf.ThreadPoolExecutor(1) as ex:
        fetch = lambda s: (load_events(files, s), download_raw(files, s))
        nxt = ex.submit(fetch, subjects[0])
        for i, s in enumerate(subjects):
            ev, raw = nxt.result()
            nxt = None
            cont = preprocess(raw)
            n_raw = raw.shape[1]
            del raw
            if i + 1 < len(subjects):
                nxt = ex.submit(fetch, subjects[i + 1])
            yield s, ev, cont, n_raw


# ---------------------------------------------------------------- linear discriminant analysis
_ptr = ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_float)
_sposv = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 8)(
    get_cython_function_address("scipy.linalg.cython_lapack", "sposv"))
_ssyrk = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 10)(
    get_cython_function_address("scipy.linalg.cython_blas", "ssyrk"))


@nb.njit
def _solve(A, B, ip):
    """Solve A x = B in place for a symmetric A (row-major lower triangle used); rows of B are right-hand sides."""
    ip[0] = A.shape[0]
    ip[1] = B.shape[0]
    ip[2] = 0
    ip[3] = 85     # 'U' in column-major order is the lower triangle in row-major order
    _sposv(ip[3:].ctypes.data, ip[0:].ctypes.data, ip[1:].ctypes.data, A.ctypes.data, ip[0:].ctypes.data,
           B.ctypes.data, ip[0:].ctypes.data, ip[2:].ctypes.data)
    return ip[2]


@nb.njit
def _gram(Z, G, ip, fp):
    """Lower triangle (row-major) of Z'Z."""
    ip[0] = Z.shape[1]
    ip[1] = Z.shape[0]
    ip[3] = 85
    ip[4] = 78
    fp[0] = 1
    fp[1] = 0
    _ssyrk(ip[3:].ctypes.data, ip[4:].ctypes.data, ip[0:].ctypes.data, ip[1:].ctypes.data, fp[0:].ctypes.data,
           Z.ctypes.data, ip[0:].ctypes.data, fp[1:].ctypes.data, G.ctypes.data, ip[0:].ctypes.data)


@nb.njit
def _within(Gtrain, M, n_per_class, W):
    """Within-class covariance of the training set (lower triangle) from its scatter and class means."""
    C = W.shape[0]
    K = M.shape[0]
    ntrain = np.float32(n_per_class * K)
    npc = np.float32(n_per_class)
    tr = np.float32(0)
    for a in range(C):
        for b in range(a + 1):
            W[a, b] = Gtrain[a, b]
        for k in range(K):
            v = npc * M[k, a]
            for b in range(a + 1):
                W[a, b] -= v * M[k, b]
        for b in range(a + 1):
            W[a, b] /= ntrain
        tr += W[a, a]
    return tr


@nb.njit(parallel=True)
def decode(X, stim, labels, K, fold, weights, neighbours, sl_from, sl_to, lam=LAMBDA):
    """Cross-validated LDA at each time point.

    X (time, sequence, stimulus, channel); stim (set, n) the stimuli of each set; labels (set, target, n) their
    classes, balanced; fold (sequence) the fold each sequence is the test set of. weights, when its first
    dimension is not 0, receives (target, fold, time, class, channel + 1), the last entry the offset, for set 0.
    neighbours (map, channel, 5) and the time points sl_from to sl_to give the channel searchlights, for set 0.
    Returns accuracy (set, target, time) and searchlight accuracy (map, target, time, channel)."""
    T, S, _, C = X.shape
    nset, Q, n = labels.shape
    F = fold.max() + 1
    acc = np.zeros((nset, Q, T))
    nmap, _, nn = neighbours.shape
    sl = np.zeros((nmap, Q, max(sl_to - sl_from, 0), C))
    for t in nb.prange(T):
        ip = np.zeros(8, np.int32)
        fp = np.zeros(2, np.float32)
        G = np.zeros((F, C, C), np.float32)
        W = np.empty((C, C), np.float32)
        A = np.empty((C, C), np.float32)
        Z = np.empty((S * n, C), np.float32)
        first = np.zeros(F + 1, np.int64)
        order = np.argsort(fold)                       # sequences grouped by fold
        for s in range(S):
            first[fold[s] + 1] += n
        first = np.cumsum(first)
        for m in range(nset):
            for i in range(S):
                for j in range(n):
                    Z[i * n + j] = X[t, order[i], stim[m, j]]
            for c in range(C):                         # a constant per channel does not change the classifier
                Z[:, c] -= Z[:, c].mean()
            Gt = np.zeros((C, C), np.float32)
            for f in range(F):
                _gram(Z[first[f]:first[f + 1]], G[f], ip, fp)
                Gt += G[f]
            for q in range(Q):
                sums = np.zeros((F, K, C), np.float32)
                for f in range(F):
                    for r in range(first[f], first[f + 1]):
                        sums[f, labels[m, q, r % n]] += Z[r]
                tot = np.zeros((K, C), np.float32)
                for f in range(F):
                    tot += sums[f]
                hits = 0
                slhits = np.zeros((nmap, C))
                for f in range(F):
                    ntest = first[f + 1] - first[f]
                    npc = (S * n - ntest) // K
                    M = (tot - sums[f]) / np.float32(npc)
                    tr = _within(Gt - G[f], M, npc, W)
                    A[:] = W
                    for a in range(C):
                        A[a, a] += np.float32(lam) * tr / C
                    B = M.copy()
                    if _solve(A, B, ip) != 0:
                        raise ValueError("covariance not positive definite")
                    off = np.zeros(K, np.float32)
                    for k in range(K):
                        off[k] = np.float32(0.5) * (B[k] * M[k]).sum()
                    if m == 0 and weights.shape[0]:
                        for k in range(K):
                            weights[q, f, t, k, :C] = B[k]
                            weights[q, f, t, k, C] = off[k]
                            for c in range(C):         # offset for the data as they are, not centred
                                weights[q, f, t, k, C] += B[k, c] * (X[t, :, :, c].mean())
                    P = np.dot(Z[first[f]:first[f + 1]], B.T)
                    for r in range(ntest):
                        best = 0
                        for k in range(1, K):
                            if P[r, k] - off[k] > P[r, best] - off[best]:
                                best = k
                        hits += best == labels[m, q, r % n]
                    if m == 0 and sl_from <= t < sl_to:
                        for v in range(nmap):
                            for c in range(C):
                                slhits[v, c] += _small(Z, first[f], first[f + 1], n, labels[m, q], W, M,
                                                       neighbours[v, c], lam)
                acc[m, q, t] = hits / (S * n)
                if m == 0 and sl_from <= t < sl_to:
                    sl[:, q, t - sl_from] = slhits / (S * n)
    return acc, sl


@nb.njit(fastmath=True)
def _small(Z, r0, r1, n, lab, W, M, ch, lam):
    """Correct predictions of an LDA on a few channels, from the full covariance."""
    p, K = len(ch), M.shape[0]
    L = np.empty((p, p))
    tr = 0.0
    for a in range(p):
        for b in range(a + 1):
            i, j = ch[a], ch[b]
            L[a, b] = W[i, j] if i >= j else W[j, i]
        tr += L[a, a]
    for a in range(p):
        L[a, a] += lam * tr / p
    for a in range(p):                                  # Cholesky
        for b in range(a + 1):
            v = L[a, b]
            for k in range(b):
                v -= L[a, k] * L[b, k]
            L[a, b] = np.sqrt(v) if a == b else v / L[b, b]
    w = np.empty((K, p), np.float32)
    off = np.empty(K, np.float32)
    y = np.empty(p)
    for k in range(K):
        for a in range(p):
            v = float(M[k, ch[a]])
            for b in range(a):
                v -= L[a, b] * y[b]
            y[a] = v / L[a, a]
        for a in range(p - 1, -1, -1):
            v = y[a]
            for b in range(a + 1, p):
                v -= L[b, a] * y[b]
            y[a] = v / L[a, a]
        o = 0.0
        for a in range(p):
            w[k, a] = y[a]
            o += 0.5 * y[a] * M[k, ch[a]]
        off[k] = o
    hits = 0
    for r in range(r0, r1):
        best, top = 0, np.float32(-np.inf)
        for k in range(K):
            v = -off[k]
            for a in range(p):
                v += w[k, a] * Z[r, ch[a]]
            if v > top:
                best, top = k, v
        hits += best == lab[r % n]
    return hits


@nb.njit(parallel=True)
def generalise(X, fold, labels, weights):
    """Accuracy (target, training time, test time) of the classifiers in weights on the left-out sequences."""
    T, S, N, C = X.shape
    Q, F, _, K, _ = weights.shape
    hits = np.zeros((S, Q, T, T))
    for s in nb.prange(S):
        Z = np.empty((T * N, C), np.float32)
        for t in range(T):
            Z[t * N:(t + 1) * N] = X[t, s]
        for u in range(T):
            B = np.empty((Q * K, C), np.float32)
            for q in range(Q):
                for k in range(K):
                    B[q * K + k] = weights[q, fold[s], u, k, :C]
            P = np.dot(Z, B.T)
            for q in range(Q):
                for r in range(T * N):
                    best, top = 0, np.float32(-np.inf)
                    for k in range(K):
                        v = P[r, q * K + k] - weights[q, fold[s], u, k, C]
                        if v > top:
                            best, top = k, v
                    hits[s, q, u, r // N] += best == labels[q, r % N]
    return hits.sum(0) / (S * N)


@nb.njit(parallel=True)
def decode_conjunctions(X, cells, combos, lam=LAMBDA):
    """Two-class LDA of conjunctions, leave one sequence out.

    cells (pair, 16, 16) the stimuli with each combination of levels of two features; combos (36, 4) the cells
    of each contrast, the first two class 1 and the last two class 2. Returns accuracy (pair, contrast, time)."""
    T, S, N, C = X.shape
    acc = np.zeros((len(cells), len(combos), T))
    for t in nb.prange(T):
        ip = np.zeros(8, np.int32)
        fp = np.zeros(2, np.float32)
        Z = np.empty((16, S, 16, C), np.float32)        # cell, sequence, stimulus, channel
        Gt = np.empty((16, C, C), np.float32)
        G = np.empty((C, C), np.float32)
        D = np.empty((16, C, C), np.float32)
        W = np.empty((C, C), np.float32)
        sums = np.empty((16, S, C), np.float32)
        for p in range(len(cells)):
            for c in range(C):
                mean = X[t, :, :, c].mean()
                for g in range(16):
                    for s in range(S):
                        for i in range(16):
                            Z[g, s, i, c] = X[t, s, cells[p, g, i], c] - mean
            for g in range(16):
                _gram(Z[g].reshape(S * 16, C), Gt[g], ip, fp)
                for s in range(S):
                    for c in range(C):
                        v = np.float32(0)
                        for i in range(16):
                            v += Z[g, s, i, c]
                        sums[g, s, c] = v
            tot = np.zeros((16, C), np.float32)
            for g in range(16):
                for s in range(S):
                    tot[g] += sums[g, s]
            npc = (S - 1) * 32
            for s in range(S):
                for g in range(16):
                    _gram(Z[g, s], G, ip, fp)
                    for a in range(C):
                        for b in range(a + 1):
                            D[g, a, b] = Gt[g, a, b] - G[a, b]
                for q in range(len(combos)):
                    g0, g1, g2, g3 = combos[q]
                    M = np.empty((2, C), np.float32)
                    for c in range(C):
                        M[0, c] = (tot[g0, c] - sums[g0, s, c] + tot[g1, c] - sums[g1, s, c]) / npc
                        M[1, c] = (tot[g2, c] - sums[g2, s, c] + tot[g3, c] - sums[g3, s, c]) / npc
                    for a in range(C):
                        for b in range(a + 1):
                            G[a, b] = D[g0, a, b] + D[g1, a, b] + D[g2, a, b] + D[g3, a, b]
                    tr = _within(G, M, npc, W)
                    for a in range(C):
                        W[a, a] += np.float32(lam) * tr / C
                    w = np.empty((1, C), np.float32)
                    off = np.float32(0)
                    for c in range(C):
                        w[0, c] = M[0, c] - M[1, c]
                    if _solve(W, w, ip) != 0:
                        raise ValueError("covariance not positive definite")
                    for c in range(C):
                        off += np.float32(0.5) * w[0, c] * (M[0, c] + M[1, c])
                    hits = 0
                    for h in range(4):
                        y = np.dot(Z[combos[q, h], s], w[0])
                        for i in range(16):
                            hits += (y[i] >= off) == (h < 2)
                    acc[p, q, t] += hits / (64.0 * S)
    return acc


# ---------------------------------------------------------------- designs
def stimulus_levels(ev):
    """Levels (256, 4) of orientation, spatial frequency, colour and contrast by stimulus number."""
    t = ev.groupby("stimnumber")[["f_" + f for f in FEATURES]].agg(["min", "max"])
    lo, hi = t.xs("min", axis=1, level=1), t.xs("max", axis=1, level=1)
    assert (lo.values == hi.values).all() and len(t) == 256
    return lo.values.astype(np.int64)


def interaction_design(levels):
    """The 12 subsets (feature, level) and in each the labels of the three other features."""
    keys, stim, labels = [], [], []
    for by in range(4):
        for lev in range(4):
            idx = np.where(levels[:, by] == lev)[0]
            others = [f for f in range(4) if f != by]
            keys.append((by, lev, others))
            stim.append(idx)
            labels.append(levels[idx][:, others].T)
    return keys, np.array(stim), np.array(labels)


PAIRS = [(2, 3), (1, 3), (1, 2), (0, 3), (0, 2), (0, 1)]        # the order of Table 1
PAIR_NAMES = ["colour x contrast", "SF x contrast", "SF x colour", "orientation x contrast", "orientation x colour",
              "orientation x SF"]


def conjunction_design(levels):
    """Stimuli of the 16 cells of each feature pair, and the 36 contrasts: levels a/c and b/d against b/c and a/d
    (Methods, Feature conjunctions; run_decoding_conjunctions.m)."""
    cells = np.array([[np.where((levels[:, f] == i) & (levels[:, g] == j))[0] for i in range(4) for j in range(4)]
                      for f, g in PAIRS])
    two = list(itertools.combinations(range(4), 2))
    combos = np.array([[4 * a + c, 4 * b + d, 4 * b + c, 4 * a + d] for a, b in two for c, d in two])
    return cells, combos


def nearest_channels(pos, count=4, flat=False):
    """Each channel and its `count` nearest neighbours, from the header's electrode directions; flat measures
    distance on the azimuthal equidistant projection, as on a layout."""
    if flat:
        th = np.arccos(np.clip(pos[:, 2], -1, 1))
        az = np.arctan2(pos[:, 1], pos[:, 0])
        pos = np.c_[th * np.cos(az), th * np.sin(az)]
    d = np.linalg.norm(pos[:, None] - pos[None], axis=2)
    np.fill_diagonal(d, -1)
    return np.argsort(d, axis=1, kind="stable")[:, :count + 1]


# ---------------------------------------------------------------- statistics
_bf_tables = {}


def _bf_table(n, interval):
    """log BF against the point null as a function of t, for a Cauchy prior (scale sqrt(2)/2) limited to effect
    sizes outside `interval`, or not limited (None). Numerical integration of the noncentral t likelihood."""
    key = (n, interval)
    if key not in _bf_tables:
        nu, r = n - 1, np.sqrt(2) / 2
        ts = np.concatenate([np.arange(-40, -8, 0.1), np.arange(-8, 12, 0.02), np.arange(12, 80.1, 0.1)])
        lo, hi = interval if interval else (0.0, 0.0)
        # effect size on a grid uniform in the prior's quantiles would miss narrow likelihoods: use a sinh grid
        u = np.linspace(0, np.arcsinh(400.0), 6001)
        pieces = [hi + np.sinh(u)] + ([] if np.isinf(lo) else [lo - np.sinh(u)])
        y = np.linspace(0, 60, 3001)
        num, mass = np.zeros(len(ts)), 0.0
        z = np.linspace(-60, 60, 12001)                  # log of integral over y as a function of its centre
        logI = np.array([_log_int(c, nu, y) for c in z])
        logI0 = np.interp(0.0, z, logI)
        for d in pieces:
            w = np.abs(np.gradient(d))
            w[[0, -1]] *= 0.5 if False else 1.0
            prior = 1 / (np.pi * r * (1 + (d / r) ** 2))
            mu = d * np.sqrt(n)
            for i, t in enumerate(ts):
                c = mu * t / np.sqrt(t * t + nu)
                lr = -nu * mu ** 2 / (2 * (t * t + nu)) + np.interp(c, z, logI, left=-np.inf) - logI0
                ok = c <= 60
                f = np.where(ok, np.exp(np.minimum(lr, 700)) * prior, 0)
                num[i] += np.trapezoid(f, d) if d[-1] > d[0] else -np.trapezoid(f, d)
            mass += 0.5 - np.arctan(abs(d[0]) / r) / np.pi if (d[0] >= 0) == (d[-1] > d[0]) else \
                0.5 + np.arctan(abs(d[0]) / r) / np.pi
        _bf_tables[key] = ts, np.log(np.maximum(num / mass, 1e-300))
    return _bf_tables[key]


def _log_int(c, nu, y):
    g = nu * np.log(np.maximum(y, 1e-300)) - 0.5 * (y - c) ** 2
    m = g.max()
    return m + np.log(np.trapezoid(np.exp(g - m), y))


def bayes_factor(x, mu, interval):
    """ttestBF(x, mu, rscale="medium", nullInterval=interval)[2], over the first axis (participants)."""
    x = np.asarray(x, float)
    n = x.shape[0]
    sd = x.std(0, ddof=1)
    t = (x.mean(0) - mu) / np.where(sd > 0, sd, np.nan) * np.sqrt(n)
    ts, lb = _bf_table(n, interval)
    return np.exp(np.interp(t, ts, lb))


ABOVE = (-np.inf, 0.5)        # stats_decoding.m: the alternative is an effect size above 0.5
TWO_SIDED = (-0.5, 0.5)       # stats_timegen.m, stats_decoding_interactions.m


def onset_index(bf):
    """Index of the first of the first three consecutive time points with BF > 10; -1 when there is none."""
    ok = np.asarray(bf) > 10
    run = ok[:-2] & ok[1:-1] & ok[2:]
    return int(np.argmax(run)) if run.any() else -1


def last_run_end(bf):
    """Index of the last point of the last run of three consecutive points with BF > 10; -1 when none."""
    ok = np.asarray(bf) > 10
    run = ok[:-2] & ok[1:-1] & ok[2:]
    return int(np.where(run)[0][-1] + 2) if run.any() else -1


def _matlab_percentile(v, p):
    v = np.sort(np.asarray(v, float))
    return np.interp(p / 100 * len(v) + 0.5, np.arange(1, len(v) + 1), v)


def timing(acc, mu, percentiles=(5, 95)):
    """Group curve, Bayes factors, onset and peak in ms, and their leave-two-participants-out intervals.

    acc (participant, time). Intervals as in stats_decoding.m: percentiles of the 120 indices, onsets rounded
    outwards and peaks to the nearest time point. Subsets without an onset are left out, as in
    stats_decoding_conjunction.m."""
    n = len(acc)
    bf = bayes_factor(acc, mu, ABOVE)
    i = onset_index(bf)
    subsets = [np.delete(np.arange(n), c) for c in itertools.combinations(range(n), 2)]
    on = np.array([onset_index(bayes_factor(acc[k], mu, ABOVE)) for k in subsets])
    pk = np.array([acc[k].mean(0).argmax() for k in subsets])
    out = dict(mean=acc.mean(0), bf=bf, onset=float(TIMES[i]) if i >= 0 else np.nan,
               peak=float(TIMES[acc.mean(0).argmax()]), onset_jk=np.where(on >= 0, TIMES[on], np.nan), peak_jk=TIMES[pk])
    for name, (a, b) in {"": percentiles, "_95": (2.5, 97.5)}.items():
        v = on[on >= 0]
        out["onset_ci" + name] = (np.nan, np.nan) if len(v) == 0 else tuple(
            float(TIMES[int(j)]) for j in (np.floor(_matlab_percentile(v, a)), np.ceil(_matlab_percentile(v, b))))
        out["peak_ci" + name] = tuple(float(TIMES[int(np.floor(_matlab_percentile(pk, q) + 0.5))]) for q in (a, b))
    return out


# ---------------------------------------------------------------- pairwise decoding (representational dissimilarity)
B = 16                        # pairs solved together, one per vector lane


@nb.njit(parallel=True, fastmath=True)
def pairwise(X, half, lam=LAMBDA):
    """Accuracy of the LDA of every pair of stimuli, train on one half of the sequences and test on the other,
    averaged over the two directions (run_make_rdm.m).

    X (time, sequence, stimulus, channel); half (sequence) 0 or 1. Returns (time, pair), pairs (i, j), i > j, row by
    row. With fewer training trials than channels the classifier is solved in the space of the trials: for the
    residuals R of the training trials, (R'R/n + g I)^-1 d = (d - R'(n g I + R R')^-1 R d)/g."""
    T, S, N, C = X.shape
    out = np.zeros((T, N * (N - 1) // 2), np.float32)
    for t in nb.prange(T):
        for direction in range(2):
            tr = np.where(half == direction)[0]
            te = np.where(half != direction)[0]
            n, k = len(tr), len(te)
            R = np.empty((N, n, C), np.float32)
            Y = np.empty((N, k, C), np.float32)
            M = np.zeros((N, C), np.float32)
            for i in range(N):
                for a in range(n):
                    M[i] += X[t, tr[a], i]
                M[i] /= n
                for a in range(n):
                    R[i, a] = X[t, tr[a], i] - M[i]
                for a in range(k):
                    Y[i, a] = X[t, te[a], i]
            trace = np.empty(N, np.float32)
            own = np.empty((N, n, n), np.float32)
            for i in range(N):
                own[i] = np.dot(R[i], R[i].T)
                trace[i] = 0
                for a in range(n):
                    trace[i] += own[i, a, a]
            RM = np.empty((N, n, N), np.float32)        # residuals on class means
            for i in range(N):
                RM[i] = np.dot(R[i], M.T)
            m = 2 * n
            L = np.empty((m, m, B), np.float32)
            v = np.empty((m, B), np.float32)
            g = np.empty(B, np.float32)
            w = np.empty(C, np.float32)
            RT = np.empty((N, C, n), np.float32)
            for i in range(N):
                RT[i] = R[i].T
            for i in range(1, N):
                for j0 in range(0, i, B):
                    nb_ = min(B, i - j0)
                    for b in range(B):
                        j = j0 + min(b, nb_ - 1)
                        cross = np.dot(R[j], RT[i])
                        reg = np.float32(lam) * (trace[i] + trace[j]) / (m * C)
                        g[b] = reg
                        for a in range(n):
                            for c in range(a + 1):
                                L[a, c, b] = own[i, a, c]
                                L[n + a, n + c, b] = own[j, a, c]
                            for c in range(n):
                                L[n + a, c, b] = cross[a, c]
                            v[a, b] = RM[i, a, i] - RM[i, a, j]
                            v[n + a, b] = RM[j, a, i] - RM[j, a, j]
                        for a in range(m):
                            L[a, a, b] += m * reg
                    _batch_solve(L, v, m)
                    for b in range(nb_):
                        j = j0 + b
                        for c in range(C):
                            w[c] = M[i, c] - M[j, c]
                        for a in range(n):
                            va, vb = v[a, b], v[n + a, b]
                            for c in range(C):
                                w[c] -= va * R[i, a, c] + vb * R[j, a, c]
                        off = np.float32(0)
                        for c in range(C):
                            off += w[c] * (M[i, c] + M[j, c])
                        off *= np.float32(0.5)
                        hits = 0
                        for a in range(k):
                            p, q = np.float32(0), np.float32(0)
                            for c in range(C):
                                p += w[c] * Y[i, a, c]
                                q += w[c] * Y[j, a, c]
                            hits += (p > off) + (q < off)
                        out[t, i * (i - 1) // 2 + j] += np.float32(hits / (4.0 * k))
    return out


@nb.njit(fastmath=True)
def _batch_solve(L, v, m):
    """Cholesky solution of B systems at once; L (m, m, B) lower triangles, v (m, B) right-hand sides in place."""
    acc = np.empty(B, np.float32)
    for a in range(m):
        for c in range(a + 1):
            for b in range(B):
                acc[b] = L[a, c, b]
            for k in range(c):
                for b in range(B):
                    acc[b] -= L[a, k, b] * L[c, k, b]
            if a == c:
                for b in range(B):
                    L[a, a, b] = np.float32(1) / np.sqrt(acc[b])      # the reciprocal of the diagonal is kept
            else:
                for b in range(B):
                    L[a, c, b] = acc[b] * L[c, c, b]
    for a in range(m):
        for k in range(a):
            for b in range(B):
                v[a, b] -= L[a, k, b] * v[k, b]
        for b in range(B):
            v[a, b] *= L[a, a, b]
    for a in range(m - 1, -1, -1):
        for b in range(B):
            v[a, b] *= L[a, a, b]
        for k in range(a):
            for b in range(B):
                v[k, b] -= L[a, k, b] * v[a, b]


# ---------------------------------------------------------------- behaviour
BEHAVIOUR_REPO = "Tijl/features-eeg"
BEHAVIOUR_COMMIT = "dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c"
BEHAVIOUR_FILES = ["jatos_results_20210616150001.txt", "jatos_results_20210817095644.txt"]


def load_triplets():
    """The odd-one-out trials of the online experiment, from the paper's repository at a fixed commit."""
    rows, person = [], 0
    for name in BEHAVIOUR_FILES:
        url = f"https://raw.githubusercontent.com/{BEHAVIOUR_REPO}/{BEHAVIOUR_COMMIT}/data_online_triplets/{name}"
        for line in _get(url).decode("utf-8").splitlines():
            if not line.strip():
                continue
            person += 1
            for t in json.loads(line):
                if "test_part" in t:
                    rows.append((person, t["stim0"], t["stim1"], t["stim2"], t["button_pressed"]))
    return pd.DataFrame(rows, columns=["participant", "stim0", "stim1", "stim2", "choice"])


def lower_triangle(m):
    i, j = np.tril_indices(256, -1)
    return m[i, j]


def behaviour_dissimilarity(T):
    """1 minus the share of trials with a pair in which neither was chosen as the odd one out (plot_RSA.m)."""
    num = lambda c: T[c].str.extract(r"stim(\d+)_")[0].astype(int).values
    trip = np.c_[num("stim0"), num("stim1"), num("stim2")]
    choice = T.choice.astype(int).values
    together, kept = np.zeros((256, 256)), np.zeros((256, 256))
    for a, b, other in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        for x, y in ((a, b), (b, a)):
            np.add.at(together, (trip[:, x], trip[:, y]), 1)
            np.add.at(kept, (trip[:, x], trip[:, y]), choice == other)
    return 1 - kept / np.where(together > 0, together, np.nan), together


def feature_models(levels):
    """Model dissimilarity (256, 256) of each feature: difference in level, circular for orientation."""
    out = {}
    for k, f in enumerate(FEATURES):
        d = np.abs(levels[:, k][:, None] - levels[:, k][None])
        out[f] = np.minimum(d, 4 - d) if f == "ori" else d
    return out
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
print(fe.preprocessing_kernel()[1])
x=np.array([0.7,-1.6,-.2,-1.2,-.1,3.4,3.7,.8,0,2])-np.array([1.9,.8,1.1,.1,-.1,4.4,5.5,1.6,4.6,3.4])
t0=time.time()
for iv in (None,(-np.inf,0.0),fe.ABOVE,fe.TWO_SIDED): print(iv,fe.bayes_factor(x[:,None],0,iv), time.time()-t0)
print('expected 17.25888 (none), 0.1008246 for !(-Inf,0)')
E
time $TMPDIR/w/ve/bin/python $TMPDIR/w/t1.py; date -u
```

```
(33000, 132, 130)
None [17.25881153] 0.7517435550689697
(-inf, 0.0) [0.10082493] 1.3374204635620117
(-inf, 0.5) [0.00060449] 1.9167447090148926
(-0.5, 0.5) [26.05093529] 2.6686418056488037
expected 17.25888 (none), 0.1008246 for !(-Inf,0)

real	0m4.331s
user	0m4.356s
sys	0m0.157s
Tue Dec 29 12:53:43 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/grootswagers-2024/features_eeg.py'; s=open(p).read()
a=s.index("        for d in pieces:\n"); b=s.index("            prior = 1 / (np.pi")
s=s[:a]+"        for d in pieces:\n"+s[b:]
a=s.index("            mass += 0.5 - np.arctan"); b=s.index("        _bf_tables[key] = ts")
s=s[:a]+"            mass += 0.5 - np.arctan(abs(d[0]) / r) / np.pi          # prior mass of the tail beyond d[0]\n"+s[b:]
s=s.replace("        # effect size on a grid uniform in the prior's quantiles would miss narrow likelihoods: use a sinh grid\n","")
open(p,'w').write(s)
E
cat > $TMPDIR/w/t2.py <<'E'
import sys,time,resource; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, features_eeg as fe
rss=lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
sub=int(sys.argv[1]); files=fe.list_files(); hd=fe.read_header(files,sub)
t=time.time(); ev=fe.load_events(files,sub); raw=fe.download_raw(files,sub); print('dl',time.time()-t,raw.shape,rss())
t=time.time(); cont=fe.preprocess(raw); print('prep',time.time()-t,rss()); del raw
np.save(f"{sys.argv[2]}/cont{sub}.npy",cont); ev.to_pickle(f"{sys.argv[2]}/ev{sub}.pkl")
h=fe.open_derivative(files,sub); de=fe.derivative_events(h)
print('labels equal',len(de)==len(ev) and (de.stimnumber.values==ev.stimnumber.values).all() and (de.sequencenumber.values==ev.sequencenumber.values).all())
fc=h['ds/fa/chan'][()].ravel().astype(int)-1; ft=h['ds/fa/time'][()].ravel().astype(int)-1; print('order',fc[:3],ft[[0,127]])
st=ev.marker.values//4
for c,tt in ((0,0),(16,50),(16,174),(100,75)):
    k=np.where((fc==c)&(ft==tt))[0][0]; y=h['ds/samples'][k]
    for lag in (-1,0,1):
        x=cont[c,np.minimum(st+tt-25+lag,cont.shape[1]-1)]; print(hd['names'][c],fe.TIMES[tt],'lag',lag,'r %.6f slope %.4f maxdiff %.4f sd %.2f'%(np.corrcoef(x,y)[0,1],np.polyfit(x,y,1)[0],abs(x-y).max(),y.std()))
print(time.time()-t)
E
export NUMBA_NUM_THREADS=4; for s in 1 2; do $TMPDIR/w/ve/bin/python $TMPDIR/w/t2.py $s $TMPDIR/w; done; date -u
```

```
dl 5.517433166503906 (127, 2458720) 1.70848
prep 5.019042253494263 2.417664
labels equal True
order [0 1 2] [0 1]
Fp1 -100 lag -1 r 0.930671 slope 0.0454 maxdiff 19128.9981 sd 27.95
Fp1 -100 lag 0 r 0.999981 slope 0.0489 maxdiff 19488.5020 sd 27.95
Fp1 -100 lag 1 r 0.931399 slope 0.0454 maxdiff 19052.5430 sd 27.95
Oz 100 lag -1 r 0.724466 slope 0.0360 maxdiff 1412.2270 sd 16.32
Oz 100 lag 0 r 0.999999 slope 0.0488 maxdiff 1516.5188 sd 16.32
Oz 100 lag 1 r 0.727649 slope 0.0351 maxdiff 1671.4025 sd 16.32
Oz 596 lag -1 r 0.724883 slope 0.0359 maxdiff 1432.9754 sd 16.35
Oz 596 lag 0 r 0.999999 slope 0.0488 maxdiff 1444.2481 sd 16.35
Oz 596 lag 1 r 0.725778 slope 0.0351 maxdiff 1595.7632 sd 16.35
FCC1h 200 lag -1 r 0.989756 slope 0.0483 maxdiff 999.5253 sd 11.48
FCC1h 200 lag 0 r 0.999999 slope 0.0488 maxdiff 933.4733 sd 11.48
FCC1h 200 lag 1 r 0.989446 slope 0.0483 maxdiff 933.7312 sd 11.48
10.741856813430786
dl 7.102103233337402 (127, 1707940) 1.197928
prep 3.4773337841033936 1.670288
labels equal True
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t3.py <<'E'
import sys,time,resource; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, pandas as pd, features_eeg as fe
W=sys.argv[1]; rss=lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
cont=np.load(W+'/cont1.npy'); ev=pd.read_pickle(W+'/ev1.pkl'); lev=fe.stimulus_levels(ev)
t=time.time(); X,seqs=fe.epochs(cont,ev,.15); print('epochs',time.time()-t,X.shape,rss())
S=len(seqs); fold=np.arange(S); half=seqs%2
def ref(Xtr,ytr,Xte):
    cl=np.unique(ytr); M=np.array([Xtr[ytr==c].mean(0) for c in cl]); R=Xtr-M[np.searchsorted(cl,ytr)]; C=R.T@R/len(R)
    C+=np.eye(len(C))*np.trace(C)/len(C)*.01; w=np.linalg.solve(C,M.T).T; return cl[(Xte@w.T-.5*(w*M).sum(1)).argmax(1)]
def refacc(x,y,g): # x (n,C)
    return np.mean([ (ref(x[g!=f],y[g!=f],x[g==f])==y[g==f]).mean() for f in np.unique(g)])
from features_eeg import *
hd=read_header(list_files(),1); nn_=np.array([nearest_channels(hd['pos']),nearest_channels(hd['pos'],flat=True)]); 
for c in ('Oz','POz','O9','Cz'): i=hd['names'].index(c); print([[hd['names'][k] for k in m[i]] for m in nn_])
stim=np.arange(256)[None]; lab=lev.T[None].copy()
no=np.zeros((0,0,0,0,0),np.float32)
def run(name,f,*a,scale=1):
    f(*[x for x in a]) if False else None
    t=time.time(); r=f(*a); t1=time.time()-t; t=time.time(); r=f(*a); print(name,'first %.1f second %.2f s -> per rec %.1f s'%(t1,time.time()-t,(time.time()-t)*scale),rss()); return r
sel=X[40:60]; w=np.zeros((4,S,20,4,128),np.float32)
a,sl=run('main+sl',decode,sel,stim,lab,4,fold,w,nn_,4,12,scale=175/20)
x=X[53].reshape(-1,127).astype(float); g=np.repeat(fold,256)
print('ref',[refacc(x,np.tile(lev[:,k],S),g) for k in range(4)],'fast',a[0,:,13])
i=nn_[0][16]; print('sl ref',refacc(x[:,i] if False else X[48].reshape(-1,127)[:,i].astype(float),np.tile(lev[:,1],S),g),sl[0,1,4,16])
gen=run('timegen',generalise,sel,fold,lab[0],w,scale=(175/20)**2)
print('diag equal',abs(np.array([np.diag(q) for q in gen])-a[0]).max())
keys,ist,ilab=interaction_design(lev)
ia,_=run('inter',decode,X[45:57],ist,ilab,4,fold,no,nn_[:0],0,0)
by,l,oth=keys[6]; xx=X[53][:,ist[6]].reshape(-1,127).astype(float); print('ref',refacc(xx,np.tile(ilab[6,1],S),np.repeat(fold,64)),ia[6,1,8])
cells,combos=conjunction_design(lev)
c=run('conj',decode_conjunctions,X[50:54],cells,combos,scale=175/4)
p,q=2,7; idx=cells[p][combos[q]].ravel(); y=np.repeat([0,0,1,1],16); print('ref',refacc(X[53][:,idx].reshape(-1,127).astype(float),np.tile(y,S),np.repeat(fold,64)),c[p,q,3])
E
$TMPDIR/w/ve/bin/python $TMPDIR/w/t3.py $TMPDIR/w; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t4.py <<'E'
import sys,time,resource; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, pandas as pd
from features_eeg import *
W=sys.argv[1]
cont=np.load(W+'/cont1.npy'); ev=pd.read_pickle(W+'/ev1.pkl')
X,seqs=epochs(cont,ev,.15); half=(seqs%2).astype(np.int64)
pairwise(X[52:53,:,:20],half); t=time.time(); r=pairwise(X[50:54],half); print('4 times',time.time()-t,'per rec',(time.time()-t)*175/4)
def ref(Xtr,ytr,Xte):
    M=np.array([Xtr[ytr==c].mean(0) for c in (0,1)]); R=Xtr-M[ytr]; C=R.T@R/len(R)
    C+=np.eye(len(C))*np.trace(C)/len(C)*.01; w=np.linalg.solve(C,M.T).T; return (Xte@w.T-.5*(w*M).sum(1)).argmax(1)
rng=np.random.default_rng(0); d=[]
for _ in range(300):
    i,j=sorted(rng.choice(256,2,False))[::-1]; x=X[53][:,[i,j]].astype(float); a=[]
    for h in (0,1):
        tr=x[half==h].reshape(-1,127); te=x[half!=h].reshape(-1,127); a.append((ref(tr,np.tile([0,1],len(tr)//2),te)==np.tile([0,1],len(te)//2)).mean())
    d.append(np.mean(a)-r[3,i*(i-1)//2+j])
print('diff vs ref max',np.abs(d).max(),'n nonzero',np.sum(np.abs(d)>1e-6),np.bincount(half))
E
$TMPDIR/w/ve/bin/python $TMPDIR/w/t4.py $TMPDIR/w; date -u
```

```
/tmp/claude-1001/w/ve/lib/python3.13/site-packages/numba/parfors/parfor.py:2479: NumbaPerformanceWarning: 
prange or pndindex loop will not be executed in parallel due to there being more than one entry to or exit from the loop (e.g., an assertion).

File "entries/grootswagers-2024/features_eeg.py", line 312:
def decode(X, stim, labels, K, fold, weights, neighbours, sl_from, sl_to, lam=LAMBDA):
    <source elided>
    sl = np.zeros((nmap, Q, max(sl_to - sl_from, 0), C))
    for t in nb.prange(T):
    ^

  warnings.warn(
/tmp/claude-1001/w/ve/lib/python3.13/site-packages/numba/parfors/parfor.py:2479: NumbaPerformanceWarning: 
prange or pndindex loop will not be executed in parallel due to there being more than one entry to or exit from the loop (e.g., an assertion).

File "entries/grootswagers-2024/features_eeg.py", line 468:
def decode_conjunctions(X, cells, combos, lam=LAMBDA):
    <source elided>
    acc = np.zeros((len(cells), len(combos), T))
    for t in nb.prange(T):
    ^
[... 17 more lines not kept]
```

```
4 times 8.893871784210205 per rec 389.10699486732483
diff vs ref max 4.768371586472142e-08 n nonzero 0 [20 20]
Tue Dec 29 12:56:34 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/grootswagers-2024/features_eeg.py'; s=open(p).read()
# parallel-safe failure reporting in decode
s=s.replace("""    sl = np.zeros((nmap, Q, max(sl_to - sl_from, 0), C))
    for t in nb.prange(T):
""","""    sl = np.zeros((nmap, Q, max(sl_to - sl_from, 0), C))
    failed = np.zeros(T, np.int64)
    for t in nb.prange(T):
""")
s=s.replace("""                    if _solve(A, B, ip) != 0:
                        raise ValueError("covariance not positive definite")
                    off = np.zeros(K""","""                    failed[t] += _solve(A, B, ip) != 0
                    off = np.zeros(K""")
s=s.replace("""                    sl[:, q, t - sl_from] = slhits / (S * n)
    return acc, sl""","""                    sl[:, q, t - sl_from] = slhits / (S * n)
    if failed.sum():
        raise ValueError("covariance not positive definite")
    return acc, sl""")
# conjunctions, batched
a=s.index("@nb.njit(parallel=True)\ndef decode_conjunctions"); b=s.index("# ---------------------------------------------------------------- designs")
conj='''LANES = 16                    # systems solved together, one per vector lane


@nb.njit(fastmath=True, error_model="numpy")
def _batch_solve(L, v):
    """Cholesky solution of LANES systems at once, in place.

    L (m, m, lane) holds lower triangles, v (m, lane) one right-hand side each. A matrix that is not positive
    definite gives NaN."""
    m = L.shape[0]
    acc = np.empty(LANES, np.float32)
    for a in range(m):
        for c in range(a + 1):
            for b in range(LANES):
                acc[b] = L[a, c, b]
            for k in range(c):
                for b in range(LANES):
                    acc[b] -= L[a, k, b] * L[c, k, b]
            if a == c:
                for b in range(LANES):
                    L[a, a, b] = np.float32(1) / np.sqrt(acc[b])      # the reciprocal of the diagonal is kept
            else:
                for b in range(LANES):
                    L[a, c, b] = acc[b] * L[c, c, b]
    for a in range(m):
        for k in range(a):
            for b in range(LANES):
                v[a, b] -= L[a, k, b] * v[k, b]
        for b in range(LANES):
            v[a, b] *= L[a, a, b]
    for a in range(m - 1, -1, -1):
        for b in range(LANES):
            v[a, b] *= L[a, a, b]
        for k in range(a):
            for b in range(LANES):
                v[k, b] -= L[a, k, b] * v[a, b]


@nb.njit(fastmath=True, error_model="numpy")
def _conjunction_systems(D, g, M1, M2, npc, lam, L, v):
    """Regularised within-class covariances and mean differences of LANES contrasts.

    D (m, m, 16) training scatter of each cell; g (4, lane) the cells of each contrast; M1, M2 (m, lane) means."""
    C = L.shape[0]
    n = np.float32(npc)
    inv = np.float32(1) / (np.float32(2) * n)
    tr = np.zeros(LANES, np.float32)
    for a in range(C):
        for c in range(a + 1):
            for b in range(LANES):
                L[a, c, b] = D[a, c, g[0, b]] + D[a, c, g[1, b]] + D[a, c, g[2, b]] + D[a, c, g[3, b]]
            for b in range(LANES):
                L[a, c, b] = (L[a, c, b] - n * (M1[a, b] * M1[c, b] + M2[a, b] * M2[c, b])) * inv
        for b in range(LANES):
            tr[b] += L[a, a, b]
            v[a, b] = M1[a, b] - M2[a, b]
    for a in range(C):
        for b in range(LANES):
            L[a, a, b] += np.float32(lam) * tr[b] / C


@nb.njit(parallel=True)
def decode_conjunctions(X, cells, combos, lam=LAMBDA):
    """Two-class LDA of conjunctions, leave one sequence out.

    cells (pair, 16, 16) the stimuli with each combination of levels of two features; combos (36, 4) the cells
    of each contrast, the first two class 1 and the last two class 2. Returns accuracy (pair, contrast, time)."""
    T, S, N, C = X.shape
    nq = len(combos)
    acc = np.zeros((len(cells), nq, T))
    failed = np.zeros(T, np.int64)
    for t in nb.prange(T):
        ip = np.zeros(8, np.int32)
        fp = np.zeros(2, np.float32)
        Z = np.empty((16, S, 16, C), np.float32)        # cell, sequence, stimulus, channel
        Gt = np.empty((16, C, C), np.float32)
        G = np.empty((16, C, C), np.float32)
        D = np.empty((C, C, 16), np.float32)
        L = np.empty((C, C, LANES), np.float32)
        v = np.empty((C, LANES), np.float32)
        M1, M2 = np.empty((C, LANES), np.float32), np.empty((C, LANES), np.float32)
        g = np.empty((4, LANES), np.int64)
        w = np.empty(C, np.float32)
        sums = np.empty((16, S, C), np.float32)
        npc = (S - 1) * 32
        for p in range(len(cells)):
            mean = np.zeros(C, np.float32)
            for c in range(C):
                mean[c] = X[t, :, :, c].mean()
            for h in range(16):
                for s in range(S):
                    for i in range(16):
                        Z[h, s, i] = X[t, s, cells[p, h, i]] - mean
                    for c in range(C):
                        sums[h, s, c] = Z[h, s, :, c].sum()
                _gram(Z[h].copy().reshape(S * 16, C), Gt[h], ip, fp)
            tot = np.zeros((16, C), np.float32)
            for h in range(16):
                for s in range(S):
                    tot[h] += sums[h, s]
            for s in range(S):
                for h in range(16):
                    _gram(Z[h, s], G[h], ip, fp)
                for a in range(C):
                    for c in range(a + 1):
                        for h in range(16):
                            D[a, c, h] = Gt[h, a, c] - G[h, a, c]
                for q0 in range(0, nq, LANES):
                    for b in range(LANES):
                        for h in range(4):
                            g[h, b] = combos[min(q0 + b, nq - 1), h]
                    for c in range(C):
                        for b in range(LANES):
                            M1[c, b] = (tot[g[0, b], c] - sums[g[0, b], s, c]
                                        + tot[g[1, b], c] - sums[g[1, b], s, c]) / npc
                            M2[c, b] = (tot[g[2, b], c] - sums[g[2, b], s, c]
                                        + tot[g[3, b], c] - sums[g[3, b], s, c]) / npc
                    _conjunction_systems(D, g, M1, M2, npc, lam, L, v)
                    _batch_solve(L, v)
                    for b in range(min(LANES, nq - q0)):
                        off = np.float32(0)
                        for c in range(C):
                            w[c] = v[c, b]
                            off += np.float32(0.5) * w[c] * (M1[c, b] + M2[c, b])
                        failed[t] += not np.isfinite(off)
                        hits = 0
                        for h in range(4):
                            y = np.dot(Z[g[h, b], s], w)
                            for i in range(16):
                                hits += (y[i] >= off) == (h < 2)
                        acc[p, q0 + b, t] += hits / (64.0 * S)
    if failed.sum():
        raise ValueError("covariance not positive definite")
    return acc


'''
s=s[:a]+conj+s[b:]
a=s.index("B = 16                        # pairs"); b=s.index("# ---------------------------------------------------------------- behaviour")
pw='''@nb.njit(fastmath=True, error_model="numpy")
def _pair_systems(cross, di, dj, g, ri, rj, S, x, y):
    """Solve [[Di + g, X'], [X, Dj + g]] [x; y] = [ri; rj] for LANES pairs, by the Schur complement of Di + g.

    cross (r, r, lane) is X; di (r) and dj (r, lane) the eigenvalues; ri, rj (r, lane) the right-hand sides."""
    r = len(di)
    e = np.empty((r, LANES), np.float32)
    acc = np.empty(LANES, np.float32)
    for k in range(r):
        for b in range(LANES):
            e[k, b] = np.float32(1) / (di[k] + g[b])
    for a in range(r):
        for c in range(a + 1):
            for b in range(LANES):
                acc[b] = 0
            for k in range(r):
                for b in range(LANES):
                    acc[b] -= cross[a, k, b] * cross[c, k, b] * e[k, b]
            for b in range(LANES):
                S[a, c, b] = acc[b]
        for b in range(LANES):
            S[a, a, b] += dj[a, b] + g[b]
            y[a, b] = rj[a, b]
        for k in range(r):
            for b in range(LANES):
                y[a, b] -= cross[a, k, b] * e[k, b] * ri[k, b]
    _batch_solve(S, y)
    for k in range(r):
        for b in range(LANES):
            acc[b] = ri[k, b]
        for a in range(r):
            for b in range(LANES):
                acc[b] -= cross[a, k, b] * y[a, b]
        for b in range(LANES):
            x[k, b] = acc[b] * e[k, b]


@nb.njit(parallel=True, fastmath=True)
def pairwise(X, half, lam=LAMBDA):
    """Accuracy of the LDA of every pair of stimuli, trained on one half of the sequences and tested on the
    other, averaged over the two directions (run_make_rdm.m).

    X (time, sequence, stimulus, channel); half (sequence) 0 or 1. Returns (time, pair), pairs (i, j), i > j, row
    by row. There are fewer training trials than channels, so each classifier is solved in the space of the
    trials: with R the residuals of the training trials and g the regularisation times their number,
    (R'R + g I)^-1 d = (d - R'(R R' + g I)^-1 R d)/g. Each stimulus's residuals are first rotated to their
    principal axes, which leaves R'R as it is and makes its own block of R R' diagonal."""
    T, S, N, C = X.shape
    out = np.zeros((T, N * (N - 1) // 2), np.float32)
    for t in nb.prange(T):
        for direction in range(2):
            tr = np.where(half == direction)[0]
            te = np.where(half != direction)[0]
            n, k = len(tr), len(te)
            r = n - 1
            R = np.empty((N * r, C), np.float32)
            Y = np.empty((N, k, C), np.float32)
            M = np.zeros((N, C), np.float32)
            D = np.empty((N, r), np.float32)
            trace = np.zeros(N, np.float32)
            for i in range(N):
                Q = np.empty((n, C))
                for a in range(n):
                    Q[a] = X[t, tr[a], i]
                mean = np.zeros(C)
                for a in range(n):
                    mean += Q[a]
                mean /= n
                Q -= mean
                M[i] = mean.astype(np.float32)
                val, vec = np.linalg.eigh(np.dot(Q, Q.T))
                R[i * r:(i + 1) * r] = np.dot(vec[:, 1:].copy().T, Q).astype(np.float32)   # the first is 0
                D[i] = val[1:].astype(np.float32)
                trace[i] = val[1:].sum()
                for a in range(k):
                    Y[i, a] = X[t, te[a], i]
            RM = np.dot(R, M.T)                             # residual axes on class means
            cross = np.empty((r, r, LANES), np.float32)
            schur = np.empty((r, r, LANES), np.float32)
            dj, ri, rj = np.empty((r, LANES), np.float32), np.empty((r, LANES), np.float32), np.empty((r, LANES), np.float32)
            x, y = np.empty((r, LANES), np.float32), np.empty((r, LANES), np.float32)
            g = np.empty(LANES, np.float32)
            for i in range(1, N):
                Ri = R[i * r:(i + 1) * r]
                K = np.dot(R[:i * r], Ri.T)                 # (j, axis of j) by axis of i
                A = np.empty((i, r), np.float32)
                E = np.empty((i, r), np.float32)
                for j0 in range(0, i, LANES):
                    for b in range(LANES):
                        j = min(j0 + b, i - 1)
                        g[b] = np.float32(lam) * (trace[i] + trace[j]) / C
                        for a in range(r):
                            for c in range(r):
                                cross[a, c, b] = K[j * r + a, c]
                            dj[a, b] = D[j, a]
                            ri[a, b] = RM[i * r + a, i] - RM[i * r + a, j]
                            rj[a, b] = RM[j * r + a, i] - RM[j * r + a, j]
                    _pair_systems(cross, D[i], dj, g, ri, rj, schur, x, y)
                    for b in range(min(LANES, i - j0)):
                        for a in range(r):
                            A[j0 + b, a] = x[a, b]
                            E[j0 + b, a] = y[a, b]
                w = M[i] - M[:i] - np.dot(A, Ri)
                for j in range(i):
                    for a in range(r):
                        e = E[j, a]
                        for c in range(C):
                            w[j, c] -= e * R[j * r + a, c]
                P = np.dot(w, Y[i].T)
                for j in range(i):
                    off = np.float32(0)
                    for c in range(C):
                        off += w[j, c] * (M[i, c] + M[j, c])
                    off *= np.float32(0.5)
                    hits = 0
                    for a in range(k):
                        q = np.float32(0)
                        for c in range(C):
                            q += w[j, c] * Y[j, a, c]
                        hits += (P[j, a] > off) + (q < off)
                    out[t, i * (i - 1) // 2 + j] += np.float32(hits / (4.0 * k))
    return out


'''
s=s[:a]+pw+s[b:]
open(p,'w').write(s)
E
cd $TMPDIR/w; sed -i "s/^from features_eeg import \*$/from features_eeg import *; import warnings/" t3.py; cd - >/dev/null
$TMPDIR/w/ve/bin/python $TMPDIR/w/t4.py $TMPDIR/w;  $TMPDIR/w/ve/bin/python $TMPDIR/w/t3.py $TMPDIR/w 2>&1 | grep -v "^\[\["; date -u
```

```
4 times 9.354818344116211 per rec 409.27339643239975
diff vs ref max 4.768371586472142e-08 n nonzero 0 [20 20]
epochs 2.9974894523620605 (175, 40, 256, 127) 1.815196
main+sl first 25.1 second 7.34 s -> per rec 64.2 s 1.849428
ref [np.float64(0.2884765625), np.float64(0.4685546875), np.float64(0.40078125), np.float64(0.36767578125)] fast [0.28847656 0.46855469 0.40078125 0.36767578]
sl ref 0.31220703125 0.31220703125
timegen first 5.1 second 0.14 s -> per rec 10.6 s 1.849428
diag equal 0.0
inter first 0.9 second 0.90 s -> per rec 0.9 s 1.849428
ref 0.434765625 0.434765625
conj first 12.3 second 3.20 s -> per rec 140.1 s 1.849428
ref 0.5921875 0.5921875000000001
Tue Dec 29 12:59:14 UTC 2026
```

**Agent**

Results are still exact, but it's no faster, which suggests the inner loops aren't being vectorised. I'll microbenchmark the batched solver.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/b.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, numba as nb, time, sys
def mk(style):
    @nb.njit(fastmath=True,error_model="numpy",boundscheck=False)
    def f(L,v):
        m=L.shape[0]; B=L.shape[2] if style!=0 else 16
        Lf=L.reshape(m*m*B); acc=np.empty(B,np.float32)
        for a in range(m):
            for c in range(a+1):
                if style==2:
                    pa=a*m*B; pc=c*m*B; pe=pa+c*B
                    for k in range(c):
                        qa=pa+k*B; qc=pc+k*B
                        for b in range(B): Lf[pe+b]-=Lf[qa+b]*Lf[qc+b]
                elif style==3:
                    ra=L[a]; rc=L[c]; e=ra[c]
                    for b in range(B): acc[b]=e[b]
                    for k in range(c):
                        x=ra[k]; y=rc[k]
                        for b in range(B): acc[b]-=x[b]*y[b]
                    for b in range(B): e[b]=acc[b]
                else:
                    for b in range(B): acc[b]=L[a,c,b]
                    for k in range(c):
                        for b in range(B): acc[b]-=L[a,k,b]*L[c,k,b]
                    for b in range(B): L[a,c,b]=acc[b]
                if a==c:
                    for b in range(B): L[a,a,b]=np.float32(1)/np.sqrt(L[a,a,b])
                else:
                    for b in range(B): L[a,c,b]*=L[c,c,b]
    return f
# right-looking blocked: 4-k unrolled, accumulate over k in one statement
@nb.njit(fastmath=True,error_model="numpy")
def f4(L,v):
    m=L.shape[0]; B=L.shape[2]
    acc=np.empty(B,np.float32)
    for a in range(m):
        for c in range(a+1):
            ra=L[a]; rc=L[c]; e=ra[c]
            for b in range(B): acc[b]=e[b]
            k=0
            while k+8<=c:
                x=ra[k:k+8]; y=rc[k:k+8]
                for b in range(B):
                    acc[b]-=x[0,b]*y[0,b]+x[1,b]*y[1,b]+x[2,b]*y[2,b]+x[3,b]*y[3,b]+x[4,b]*y[4,b]+x[5,b]*y[5,b]+x[6,b]*y[6,b]+x[7,b]*y[7,b]
                k+=8
            while k<c:
                for b in range(B): acc[b]-=ra[k,b]*rc[k,b]
                k+=1
            if a==c:
                for b in range(B): e[b]=np.float32(1)/np.sqrt(acc[b])
            else:
                d=rc[c]
                for b in range(B): e[b]=acc[b]*d[b]
for m in (19,127):
  for name,f,B in [('const',mk(0),16),('dyn',mk(1),16),('flat',mk(2),16),('views',mk(3),16),('unr8',f4,16),('unr8-32',f4,32),('unr8-64',f4,64),('dyn64',mk(1),64)]:
    A=np.random.randn(m,2*m,B).astype('f4'); L0=np.einsum('akb,ckb->acb',A,A).astype('f4'); v=np.zeros((m,B),'f4')
    L=L0.copy(); f(L,v); n=20 if m>50 else 500; tt=0
    for _ in range(n): L[:]=L0; t=time.perf_counter(); f(L,v); tt+=time.perf_counter()-t
    print(m,name,'%.2f us per system'%(tt/n/B*1e6), end=' | ')
  import scipy.linalg.lapack as lp
  a=L0[:,:,0].copy(order='F'); t=time.perf_counter(); [lp.spotrf(a) for _ in range(500)]; print('spotrf %.1f'%((time.perf_counter()-t)/500*1e6))
E
$TMPDIR/w/ve/bin/python $TMPDIR/w/b.py
```

```
19 const 0.54 us per system | 19 dyn 0.38 us per system | 19 flat 1.37 us per system | 19 views 0.39 us per system | 19 unr8 0.41 us per system | 19 unr8-32 0.30 us per system | 19 unr8-64 0.18 us per system | 19 dyn64 0.18 us per system | spotrf 1.7
127 const 114.95 us per system | 127 dyn 78.70 us per system | 127 flat 382.30 us per system | 127 views 80.45 us per system | 127 unr8 68.87 us per system | 127 unr8-32 52.74 us per system | 127 unr8-64 35.90 us per system | 127 dyn64 40.77 us per system | spotrf 51.0
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/grootswagers-2024/features_eeg.py'; s=open(p).read()
# --- conjunctions: PCG
a=s.index('@nb.njit(fastmath=True, error_model="numpy")\ndef _conjunction_systems'); b=s.index("# ---------------------------------------------------------------- designs")
conj='''_spotri = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 5)(
    get_cython_function_address("scipy.linalg.cython_lapack", "spotri"))
_spotrf = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 5)(
    get_cython_function_address("scipy.linalg.cython_lapack", "spotrf"))


@nb.njit
def _inverse(A, ip):
    """Inverse of a symmetric positive definite matrix, in place (row-major lower triangle read)."""
    C = A.shape[0]
    ip[0] = C
    ip[2] = 0
    ip[3] = 85
    _spotrf(ip[3:].ctypes.data, ip[0:].ctypes.data, A.ctypes.data, ip[0:].ctypes.data, ip[2:].ctypes.data)
    bad = ip[2]
    _spotri(ip[3:].ctypes.data, ip[0:].ctypes.data, A.ctypes.data, ip[0:].ctypes.data, ip[2:].ctypes.data)
    for a in range(C):
        for c in range(a):
            A[c, a] = A[a, c]
    return bad


@nb.njit(fastmath=True)
def _loso_weights(Z, Gt, sums, S, lam, ip):
    """Two-class LDA weights with each sequence left out, by conjugate gradients.

    Z (sequence, 64, channel): the first 32 trials of a sequence are class 1. Gt their total scatter (full
    matrix). sums (sequence, 2, channel). The scatter of a training set is Gt - Z_s'Z_s less its class means, so
    the product with a vector needs no matrix per fold; the inverse for all sequences together, scaled, is the
    preconditioner. Stops when the residual has fallen by 3e-5 in its norm. Returns weights, class means and the
    number of iterations (-1 when it did not converge)."""
    C = Gt.shape[0]
    npc = np.float32((S - 1) * 32)
    tot = np.zeros((2, C), np.float32)
    for s in range(S):
        tot += sums[s]
    M = np.empty((S, 2, C), np.float32)
    g = np.empty(S, np.float32)
    trace = np.float32(0)
    for c in range(C):
        trace += Gt[c, c]
    for s in range(S):
        q = np.float32(0)
        for k in range(2):
            for c in range(C):
                M[s, k, c] = (tot[k, c] - sums[s, k, c]) / npc
                q += npc * M[s, k, c] * M[s, k, c]
        z = Z[s].copy().reshape(-1)
        g[s] = np.float32(lam) * (trace - np.dot(z, z) - q) / C
    P = np.empty((C, C), np.float32)
    f = np.float32((S - 1) / S)
    ntot = np.float32(S * 32)
    for a in range(C):
        for c in range(a + 1):
            P[a, c] = f * (Gt[a, c] - (tot[0, a] * tot[0, c] + tot[1, a] * tot[1, c]) / ntot)
        P[a, a] += g.mean()
    bad = _inverse(P, ip)
    R = np.empty((S, C), np.float32)
    for s in range(S):
        for c in range(C):
            R[s, c] = M[s, 0, c] - M[s, 1, c]
    W = np.zeros((S, C), np.float32)
    Y = np.dot(R, P)
    V = Y.copy()
    rho = np.empty(S, np.float32)
    for s in range(S):
        rho[s] = np.dot(R[s], Y[s])
    start = rho.copy()
    for it in range(1, 101):
        Q = np.dot(V, Gt)
        for s in range(S):
            v = V[s]
            u = np.dot(Z[s], v)
            h = np.dot(u, Z[s])
            m0, m1 = npc * np.dot(M[s, 0], v), npc * np.dot(M[s, 1], v)
            vq = np.float32(0)
            for c in range(C):
                Q[s, c] += g[s] * v[c] - h[c] - m0 * M[s, 0, c] - m1 * M[s, 1, c]
                vq += v[c] * Q[s, c]
            alpha = rho[s] / vq if rho[s] > 0 else np.float32(0)
            for c in range(C):
                W[s, c] += alpha * v[c]
                R[s, c] -= alpha * Q[s, c]
        Y = np.dot(R, P)
        worst = np.float32(0)
        for s in range(S):
            new = np.dot(R[s], Y[s])
            beta = new / rho[s] if rho[s] > 0 else np.float32(0)
            rho[s] = new
            worst = max(worst, new / start[s])
            for c in range(C):
                V[s, c] = Y[s, c] + beta * V[s, c]
        if worst < 1e-9:
            return W, M, it if bad == 0 else -1
    return W, M, -1


@nb.njit(parallel=True)
def decode_conjunctions(X, cells, combos, lam=LAMBDA):
    """Two-class LDA of conjunctions, leave one sequence out.

    cells (pair, 16, 16) the stimuli with each combination of levels of two features; combos (36, 4) the cells
    of each contrast, the first two class 1 and the last two class 2. Returns accuracy (pair, contrast, time) and
    the largest number of iterations used at each time point."""
    T, S, N, C = X.shape
    acc = np.zeros((len(cells), len(combos), T))
    iterations = np.zeros(T, np.int64)
    failed = np.zeros(T, np.int64)
    for t in nb.prange(T):
        ip = np.zeros(8, np.int32)
        fp = np.zeros(2, np.float32)
        Zc = np.empty((16, S, 16, C), np.float32)       # cell, sequence, stimulus, channel
        Z = np.empty((S, 64, C), np.float32)
        G = np.empty((16, C, C), np.float32)
        cs = np.empty((16, S, C), np.float32)
        sums = np.empty((S, 2, C), np.float32)
        mean = np.empty(C, np.float32)
        for c in range(C):
            mean[c] = X[t, :, :, c].mean()
        for p in range(len(cells)):
            for h in range(16):
                for s in range(S):
                    cs[h, s] = 0
                    for i in range(16):
                        for c in range(C):
                            Zc[h, s, i, c] = X[t, s, cells[p, h, i], c] - mean[c]
                            cs[h, s, c] += Zc[h, s, i, c]
                _gram(Zc[h].copy().reshape(S * 16, C), G[h], ip, fp)
            for q in range(len(combos)):
                g0, g1, g2, g3 = combos[q]
                Gt = G[g0] + G[g1] + G[g2] + G[g3]
                for a in range(C):
                    for c in range(a):
                        Gt[c, a] = Gt[a, c]
                for s in range(S):
                    for h in range(4):
                        Z[s, 16 * h:16 * (h + 1)] = Zc[combos[q, h], s]
                    sums[s, 0] = cs[g0, s] + cs[g1, s]
                    sums[s, 1] = cs[g2, s] + cs[g3, s]
                W, M, it = _loso_weights(Z, Gt, sums, S, lam, ip)
                failed[t] += it < 0
                iterations[t] = max(iterations[t], it)
                hits = 0
                for s in range(S):
                    off = np.float32(0.5) * (np.dot(W[s], M[s, 0]) + np.dot(W[s], M[s, 1]))
                    y = np.dot(Z[s], W[s])
                    for i in range(64):
                        hits += (y[i] >= off) == (i < 32)
                acc[p, q, t] = hits / (64.0 * S)
    if failed.sum():
        raise ValueError("a classifier did not converge")
    return acc, iterations


'''
s=s[:a]+conj+s[b:]
s=s.replace("LANES = 16                    # systems solved together, one per vector lane","LANES = 64                    # systems solved together, in the lanes of vector instructions")
# --- searchlight
a=s.index("@nb.njit(fastmath=True)\ndef _small"); b=s.index("@nb.njit(parallel=True)\ndef generalise")
small='''@nb.njit(fastmath=True, error_model="numpy")
def _small(Zt, r0, r1, n, lab, W, M, ch, lam, L, w, off, y, score, top, best):
    """Correct predictions of an LDA on a few channels, from the full covariance. Zt (channel, trial); the last
    seven arguments are work space."""
    p, K = len(ch), M.shape[0]
    tr = 0.0
    for a in range(p):
        for b in range(a + 1):
            i, j = ch[a], ch[b]
            L[a, b] = W[i, j] if i >= j else W[j, i]
        tr += L[a, a]
    for a in range(p):
        L[a, a] += lam * tr / p
    for a in range(p):                                  # Cholesky
        for b in range(a + 1):
            v = L[a, b]
            for k in range(b):
                v -= L[a, k] * L[b, k]
            L[a, b] = np.sqrt(v) if a == b else v / L[b, b]
    for k in range(K):
        for a in range(p):
            v = float(M[k, ch[a]])
            for b in range(a):
                v -= L[a, b] * y[b]
            y[a] = v / L[a, a]
        for a in range(p - 1, -1, -1):
            v = y[a]
            for b in range(a + 1, p):
                v -= L[b, a] * y[b]
            y[a] = v / L[a, a]
        o = 0.0
        for a in range(p):
            w[k, a] = y[a]
            o += 0.5 * y[a] * M[k, ch[a]]
        off[k] = o
    m = r1 - r0
    for k in range(K):
        for r in range(m):
            score[r] = -off[k]
        for a in range(p):
            z = Zt[ch[a], r0:r1]
            u = w[k, a]
            for r in range(m):
                score[r] += u * z[r]
        for r in range(m):
            if k == 0 or score[r] > top[r]:
                top[r] = score[r]
                best[r] = k
    hits = 0
    for r in range(m):
        hits += best[r] == lab[r % n]
    return hits


'''
s=s[:a]+small+s[b:]
s=s.replace("""                                slhits[v, c] += _small(Z, first[f], first[f + 1], n, labels[m, q], W, M,
                                                       neighbours[v, c], lam)""","""                                slhits[v, c] += _small(Zt, first[f], first[f + 1], n, labels[m, q], W, M,
                                                       neighbours[v, c], lam, *work)""")
s=s.replace("""            Gt = np.zeros((C, C), np.float32)
            for f in range(F):
                _gram(""","""            searchlight = m == 0 and sl_from <= t < sl_to
            Zt = Z.T.copy() if searchlight else np.empty((1, 1), np.float32)
            Gt = np.zeros((C, C), np.float32)
            for f in range(F):
                _gram(""")
s=s.replace("if m == 0 and sl_from <= t < sl_to:","if searchlight:")
s=s.replace("""        Z = np.empty((S * n, C), np.float32)
        first =""","""        Z = np.empty((S * n, C), np.float32)
        work = (np.empty((nn, nn)), np.empty((K, nn), np.float32), np.empty(K, np.float32), np.empty(nn),
                np.empty(S * n, np.float32), np.empty(S * n, np.float32), np.empty(S * n, np.int32))
        first =""")
open(p,'w').write(s)
E
cd $TMPDIR/w; python - <<'E'
s=open('t3.py').read()
s=s.replace("c=run('conj'","c,its=run('conj'").replace("print('ref',refacc(X[53][:,idx]","print('its',its); print('ref',refacc(X[53][:,idx]")
s=s.replace("sel=X[40:60]","import time as _t\nsel=X[40:60]").replace("i=nn_[0][16]","t=time.time(); decode(X[45:53],stim,lab,4,fold,no,nn_[:1],0,8); t1=time.time()-t; t=time.time(); decode(X[45:53],stim,lab,4,fold,no,nn_[:1],0,0); print('8 times with sl',t1,'without',time.time()-t)\ni=nn_[0][16]")
s+='''
bad=0
for _ in range(40):
    p,q,tt=np.random.default_rng(_).integers([6,36,4]); idx=cells[p][combos[q]].ravel(); bad=max(bad,abs(refacc(X[50+tt][:,idx].reshape(-1,127).astype(float),np.tile(y,S),np.repeat(fold,64))-c[p,q,tt]))
print('conj max diff over 40',bad)
'''
open('t3.py','w').write(s)
E
cd - >/dev/null; $TMPDIR/w/ve/bin/python $TMPDIR/w/t4.py $TMPDIR/w;  $TMPDIR/w/ve/bin/python $TMPDIR/w/t3.py $TMPDIR/w 2>&1 | grep -v "^\[\["; date -u
```

```
4 times 10.098008394241333 per rec 441.78796112537384
diff vs ref max 4.768371586472142e-08 n nonzero 0 [20 20]
epochs 3.072235584259033 (175, 40, 256, 127) 1.815144
main+sl first 28.3 second 7.44 s -> per rec 65.1 s 1.848396
ref [np.float64(0.2884765625), np.float64(0.4685546875), np.float64(0.40078125), np.float64(0.36767578125)] fast [0.28847656 0.46855469 0.40078125 0.36767578]
8 times with sl 0.24259591102600098 without 0.08004236221313477
sl ref 0.31220703125 0.31220703125
timegen first 5.6 second 0.14 s -> per rec 10.4 s 1.848396
diag equal 0.0
inter first 0.9 second 0.92 s -> per rec 0.9 s 1.848396
ref 0.434765625 0.434765625
conj first 13.8 second 0.43 s -> per rec 19.0 s 1.861876
its [8 8 8 7]
ref 0.5921875 0.5921875
conj max diff over 40 0
Tue Dec 29 13:02:32 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/grootswagers-2024/features_eeg.py'; s=open(p).read()
s=s.replace("""            for c in range(C):                         # a constant per channel does not change the classifier
                Z[:, c] -= Z[:, c].mean()
""","""            for c in range(C):                         # a constant per channel does not change the classifier
                mean[c] = Z[:, c].mean()
                Z[:, c] -= mean[c]
""")
s=s.replace("weights[q, f, t, k, C] += B[k, c] * (X[t, :, :, c].mean())","weights[q, f, t, k, C] += B[k, c] * mean[c]")
s=s.replace("        G = np.zeros((F, C, C), np.float32)\n","        G = np.zeros((F, C, C), np.float32)\n        mean = np.empty(C, np.float32)\n",1)
open(p,'w').write(s)
q='/tmp/claude-1001/w/t4.py'; import os; q=os.environ['TMPDIR']+'/w/t4.py'; t=open(q).read()
t=t.replace("pairwise(X[52:53,:,:20],half); t=time.time()","pairwise(X[50:51],half); t=time.time()"); open(q,'w').write(t)
E
$TMPDIR/w/ve/bin/python $TMPDIR/w/t4.py $TMPDIR/w;  $TMPDIR/w/ve/bin/python $TMPDIR/w/t3.py $TMPDIR/w 2>&1 | grep -E "main|equal|ref"; date -u
```

```
4 times 0.45879507064819336 per rec 20.072399079799652
diff vs ref max 4.768371586472142e-08 n nonzero 0 [20 20]
main+sl first 20.2 second 0.48 s -> per rec 4.2 s 1.84838
ref [np.float64(0.2884765625), np.float64(0.4685546875), np.float64(0.40078125), np.float64(0.36767578125)] fast [0.28847656 0.46855469 0.40078125 0.36767578]
sl ref 0.31220703125 0.31220703125
diag equal 0.0
ref 0.434765625 0.434765625
ref 0.5921875 0.5921875
Tue Dec 29 13:03:55 UTC 2026
```

**Agent calls Bash**

```bash
cat >> entries/grootswagers-2024/features_eeg.py <<'E'


# ---------------------------------------------------------------- one recording
SEARCHLIGHT = (int(np.argmax(TIMES == 80)), int(np.argmax(TIMES == 224)))      # 80 to 220 ms
WINDOWS = (int(np.argmax(TIMES == 88)), int(np.argmax(TIMES == 136)))          # 88 to 132 ms, all peak windows
_none = np.zeros((0, 0, 0, 0, 0), np.float32)


def analyse_decoding(cont, ev, neighbours):
    """Every decoding result of one recording, by rate: main (feature, time); searchlight (map, feature, time,
    channel) from 80 to 220 ms; interactions {(feature, by, level): time} from 88 to 132 ms; conjunctions
    (pair, contrast, time); and at 6.67 Hz the time generalisation (feature, training time, test time) with one
    sequence left out and with two folds (odd and even sequences in order of presentation)."""
    levels = stimulus_levels(ev)
    all_stim, all_labels = np.arange(256)[None], levels.T[None].copy()
    keys, istim, ilab = interaction_design(levels)
    cells, combos = conjunction_design(levels)
    out = {}
    for rate, soa in RATES.items():
        X, seqs = epochs(cont, ev, soa)
        S = len(seqs)
        slow = rate == "6.67 Hz"
        r = {"n_sequences": S}
        for name, fold in (("loso", np.arange(S)), ("two", np.arange(S) % 2)):
            if name == "two" and not slow:
                continue
            w = np.zeros((4, fold.max() + 1, len(TIMES), 4, X.shape[3] + 1), np.float32) if slow else _none
            window = SEARCHLIGHT if name == "loso" else (0, 0)
            acc, sl = decode(X, all_stim, all_labels, 4, fold, w, neighbours, *window)
            if name == "loso":
                r["main"], r["searchlight"] = acc[0], sl.astype(np.float32)
            if slow:
                r["generalisation_" + name] = generalise(X, fold, all_labels[0], w).astype(np.float32)
        a, _ = decode(X[WINDOWS[0]:WINDOWS[1]], istim, ilab, 4, np.arange(S), _none, neighbours[:0], 0, 0)
        r["interactions"] = {(f, by, lev): a[m, q] for m, (by, lev, others) in enumerate(keys)
                             for q, f in enumerate(others)}
        r["conjunctions"], r["iterations"] = decode_conjunctions(X, cells, combos)
        out[rate] = r
    return out


def analyse_similarity(cont, ev, models):
    """Spearman correlation (model, time) of the pairwise decoding accuracies with each model, by rate."""
    from scipy.stats import rankdata
    R = np.array([rankdata(m) for m in models])
    R = (R - R.mean(1, keepdims=True)) / R.std(1, keepdims=True)
    out = {}
    for rate, soa in RATES.items():
        X, seqs = epochs(cont, ev, soa)
        d = pairwise(X, (seqs % 2).astype(np.int64))
        q = rankdata(d, axis=1)
        q = (q - q.mean(1, keepdims=True)) / q.std(1, keepdims=True)
        out[rate] = dict(r=R @ q.T / R.shape[1], mean=d.mean(1), halves=np.bincount(seqs % 2))
    return out
E
cat > $TMPDIR/w/dev.py <<'E'
import sys,time,pickle,resource,os; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, pandas as pd
from features_eeg import *
W=os.environ['TMPDIR']+'/w'; subs=[int(x) for x in sys.argv[1].split(',')]
files=list_files(); hd=read_header(files,1); nb_=np.array([nearest_channels(hd['pos']),nearest_channels(hd['pos'],flat=True)])
if not os.path.exists(W+'/beh.pkl'):
    t=time.time(); T=load_triplets(); print('triplets',len(T),T.participant.nunique(),T.groupby('participant').size().value_counts().to_dict(),time.time()-t); print(T.head(3).to_string()); print(T.choice.value_counts().to_dict())
    pickle.dump(T,open(W+'/beh.pkl','wb'))
T=pickle.load(open(W+'/beh.pkl','rb')); D,tog=behaviour_dissimilarity(T); b=lower_triangle(D); print('pairs without trials',np.isnan(b).sum(),'trials per pair',np.percentile(lower_triangle(tog),[0,50,100]))
for s,ev,cont,n in recordings(files,subs):
    t=[time.time()]; lev=stimulus_levels(ev); M=[lower_triangle(m) for m in feature_models(lev).values()]+[b]
    d=analyse_decoding(cont,ev,nb_); t.append(time.time()); r=analyse_similarity(cont,ev,M); t.append(time.time())
    h=open_derivative(files,s); de=derivative_events(h); y=h['ds/samples'][17*0+127*50+16]; x=cont[16,ev.marker.values//4+25]
    chk=dict(rows=len(de)==len(ev) and bool((de.stimnumber.values==ev.stimnumber.values).all() and (de.sequencenumber.values==ev.sequencenumber.values).all()),r=np.corrcoef(x,y)[0,1],slope=np.polyfit(x,y,1)[0],chunks=str(h['ds/samples'].chunks),opts=str((h['ds/samples'].compression_opts,h['ds/samples'].id.get_storage_size()/1e9)),dt=str(h['ds/samples'].dtype))
    t.append(time.time()); pickle.dump((d,r,chk),open(f'{W}/res{s}.pkl','wb'))
    print(s,np.diff(t).round(1),chk,'peaks',{k:[(int(TIMES[v['main'][f].argmax()]),round(v['main'][f].max(),3)) for f in range(4)] for k,v in d.items()},'conj it',d['20 Hz']['iterations'].max(),d['6.67 Hz']['iterations'].max(),'beh r max',[round(v['r'][4].max(),3) for v in r.values()],'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,flush=True)
E
time $TMPDIR/w/ve/bin/python $TMPDIR/w/dev.py 7,2; date -u
```

```
triplets 265000 530 {500: 530} 4.711984157562256
   participant                                                stim0                                                stim1                                                stim2  choice
0            1  stimuli_small/stim064_ori0_sf0_color0_contrast1.png  stimuli_small/stim220_ori3_sf0_color1_contrast3.png  stimuli_small/stim255_ori3_sf3_color3_contrast3.png       2
1            1  stimuli_small/stim107_ori2_sf3_color2_contrast1.png  stimuli_small/stim135_ori1_sf3_color0_contrast2.png  stimuli_small/stim218_ori2_sf2_color1_contrast3.png       0
2            1  stimuli_small/stim007_ori1_sf3_color0_contrast0.png  stimuli_small/stim020_ori1_sf0_color1_contrast0.png  stimuli_small/stim184_ori2_sf0_color3_contrast2.png       0
{0: 94895, 2: 92243, 1: 77862}
pairs without trials 0 trials per pair [ 7. 24. 50.]
7 [124.1  54.8 290. ] {'rows': True, 'r': np.float64(-0.11109602348460589), 'slope': np.float64(-0.004816331069185121), 'chunks': '(1, 6826)', 'opts': '(3, 2.087967756)', 'dt': 'float64'} peaks {'6.67 Hz': [(252, np.float64(0.269)), (104, np.float64(0.377)), (116, np.float64(0.321)), (92, np.float64(0.311))], '20 Hz': [(156, np.float64(0.268)), (104, np.float64(0.333)), (116, np.float64(0.304)), (96, np.float64(0.294))]} conj it 13 9 beh r max [np.float64(0.221), np.float64(0.1)] rss 4.532324
2 [59.  24.1 90.7] {'rows': True, 'r': np.float64(0.9999990643999469), 'slope': np.float64(0.04882352765384983), 'chunks': '(1, 7680)', 'opts': '(3, 1.554595181)', 'dt': 'float64'} peaks {'6.67 Hz': [(168, np.float64(0.27)), (100, np.float64(0.351)), (116, np.float64(0.355)), (104, np.float64(0.333))], '20 Hz': [(296, np.float64(0.264)), (100, np.float64(0.335)), (120, np.float64(0.325)), (104, np.float64(0.306))]} conj it 10 10 beh r max [np.float64(0.155), np.float64(0.096)] rss 4.532324

real	11m5.938s
user	14m12.940s
sys	0m21.208s
Tue Dec 29 13:15:38 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/s7.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, collections
from features_eeg import *
W=os.environ['TMPDIR']+'/w'; files=list_files()
for s in (7,8):
    t=time.time(); h=open_derivative(files,s); print(s,h['ds/samples'].shape,round(time.time()-t,1))
    fc=h['ds/fa/chan'][()].ravel().astype(int)-1; ft=h['ds/fa/time'][()].ravel().astype(int)-1; print('nchan',fc.max()+1,'ntime',ft.max()+1,round(time.time()-t,1))
    vals=h['ds/a/fdim/values'][()].ravel(); 
    lab=[''.join(map(chr,h[x][()].ravel())) for x in h[vals[0]][()].ravel()]; tv=h[vals[1]][()].ravel(); print(lab, tv[:3],tv[-2:],round(time.time()-t,1))
    n1=read_header(files,s)['names']; print('missing',[c for c in n1 if c not in lab],'same order',lab==[c for c in n1 if c in lab],round(time.time()-t,1))
    if s==7:
        ev=load_events(files,7); raw=download_raw(files,7); print('raw',round(time.time()-t,1)); cont=preprocess(raw); np.save(W+'/cont7.npy',cont)
        for c in ('Oz','POz','Fz'):
            if c in lab:
                k=np.where((fc==lab.index(c))&(ft==50))[0][0]; y=h['ds/samples'][k]; x=cont[n1.index(c),ev.marker.values//4+25]; print(c,np.corrcoef(x,y)[0,1],np.polyfit(x,y,1)[0],round(time.time()-t,1))
E
timeout 400 $TMPDIR/w/ve/bin/python $TMPDIR/w/s7.py; date -u
```

```
7 (22400, 20480) 1.2
nchan 128 ntime 175 1.4
['Fp1', 'Fz', 'F3', 'F7', 'FT9', 'FC5', 'FC1', 'C3', 'T7', 'TP9', 'CP5', 'CP1', 'Pz', 'P3', 'P7', 'O1', 'Oz', 'O2', 'P4', 'P8', 'TP10', 'CP6', 'CP2', 'Cz', 'C4', 'T8', 'FT10', 'FC6', 'FC2', 'F4', 'F8', 'Fp2', 'AF7', 'AF3', 'AFz', 'F1', 'F5', 'FT7', 'FC3', 'C1', 'C5', 'TP7', 'CP3', 'P1', 'P5', 'PO7', 'PO3', 'POz', 'PO4', 'PO8', 'P6', 'P2', 'CPz', 'CP4', 'TP8', 'C6', 'C2', 'FC4', 'FT8', 'F6', 'AF8', 'AF4', 'F2', 'F9', 'AFF1h', 'FFC1h', 'FFC5h', 'FTT7h', 'FCC3h', 'CCP1h', 'CCP5h', 'TPP7h', 'P9', 'PPO9h', 'PO9', 'O9', 'OI1h', 'PPO1h', 'CPP3h', 'CPP4h', 'PPO2h', 'OI2h', 'O10', 'PO10', 'PPO10h', 'P10', 'TPP8h', 'CCP6h', 'CCP2h', 'FCC4h', 'FTT8h', 'FFC6h', 'FFC2h', 'AFF2h', 'F10', 'AFp1', 'AFF5h', 'FFT9h', 'FFT7h', 'FFC3h', 'FCC1h', 'FCC5h', 'FTT9h', 'TTP7h', 'CCP3h', 'CPP1h', 'CPP5h', 'TPP9h', 'POO9h', 'PPO5h', 'POO1', 'POO2', 'PPO6h', 'POO10h', 'TPP10h', 'CPP6h', 'CPP2h', 'CCP4h', 'TTP8h', 'FTT10h', 'FCC6h', 'FCC2h', 'FFC4h', 'FFT8h', 'FFT10h', 'AFF6h', 'AFp2', 'Cz'] [-100.  -96.  -92.] [592. 596.] 1.7
missing [] same order False 1.9
raw 8.4
Oz 0.9068032464410826 0.04013581144306393 14.3
POz 0.6337252293297985 0.022916816045184786 14.6
Fz 0.5258543117293756 0.02810489918452228 14.9
8 (22400, 20480) 0.7
nchan 128 ntime 175 1.1
['Fp1', 'Fz', 'F3', 'F7', 'FT9', 'FC5', 'FC1', 'C3', 'T7', 'TP9', 'CP5', 'CP1', 'Pz', 'P3', 'P7', 'O1', 'Oz', 'O2', 'P4', 'P8', 'TP10', 'CP6', 'CP2', 'Cz', 'C4', 'T8', 'FT10', 'FC6', 'FC2', 'F4', 'F8', 'Fp2', 'AF7', 'AF3', 'AFz', 'F1', 'F5', 'FT7', 'FC3', 'C1', 'C5', 'TP7', 'CP3', 'P1', 'P5', 'PO7', 'PO3', 'POz', 'PO4', 'PO8', 'P6', 'P2', 'CPz', 'CP4', 'TP8', 'C6', 'C2', 'FC4', 'FT8', 'F6', 'AF8', 'AF4', 'F2', 'F9', 'AFF1h', 'FFC1h', 'FFC5h', 'FTT7h', 'FCC3h', 'CCP1h', 'CCP5h', 'TPP7h', 'P9', 'PPO9h', 'PO9', 'O9', 'OI1h', 'PPO1h', 'CPP3h', 'CPP4h', 'PPO2h', 'OI2h', 'O10', 'PO10', 'PPO10h', 'P10', 'TPP8h', 'CCP6h', 'CCP2h', 'FCC4h', 'FTT8h', 'FFC6h', 'FFC2h', 'AFF2h', 'F10', 'AFp1', 'AFF5h', 'FFT9h', 'FFT7
[... 2 more lines not kept]
```

**Agent**

The derivatives aren't uniform: sub-07 and sub-08 have 128 channels, including a second "Cz", which suggests an undocumented re-reference. I'm checking all 16 files against the raw data.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/s8.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, concurrent.futures as cf
from features_eeg import *
W=os.environ['TMPDIR']+'/w'; files=list_files()
for s in range(1,17):
    h=open_derivative(files,s); sh=h['ds/samples'].shape; print(s,sh,sh[0]/175,h['ds/samples'].chunks,h['ds/samples'].id.get_storage_size()/1e9,end=' | ')
    n=sh[0]//175; k=np.arange(16,18)+0; 
    y=h['ds/samples'][n*50+16]; c0=h['ds/samples'][n*50+n-1]; print('last chan sd',c0.std().round(2),'Oz sd',y.std().round(2), 'first vals',y[:3])
E
timeout 600 $TMPDIR/w/ve/bin/python $TMPDIR/w/s8.py
cat > $TMPDIR/w/s9.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np
from features_eeg import *
W=os.environ['TMPDIR']+'/w'; files=list_files(); cont=np.load(W+'/cont7.npy'); ev=load_events(files,7); st=ev.marker.values//4+25
h=open_derivative(files,7); Y=np.array([h['ds/samples'][128*50+c] for c in (16,1,20,23,127)]); x=cont[:,st]*0.0488281
print('means',Y.mean(1)); 
A=np.c_[x.T,np.ones(len(st))]
for i,c in enumerate((16,1,20,23,127)):
    b,res,_,_=np.linalg.lstsq(A,Y[i],rcond=None); p=A@b; print(c,'R2',1-((Y[i]-p)**2).sum()/((Y[i]-Y[i].mean())**2).sum(),'own coef',b[c] if c<127 else None,'median other',np.median(np.delete(b[:127],c) if c<127 else b[:127]),'range',np.percentile(b[:127],[0,2,98,100]).round(4))
for ref,name in ((x.sum(0)/128,'avg128'),(x[23],'Cz'),(x.mean(0),'avg127')):
    print(name,[np.corrcoef((x[c] if c<127 else 0)-ref,Y[i])[0,1].round(6) for i,c in enumerate((16,1,20,23,127))])
E
timeout 300 $TMPDIR/w/ve/bin/python $TMPDIR/w/s9.py; date -u
```

```
/tmp/claude-1001/w/ve/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3037: RuntimeWarning: invalid value encountered in divide
  c /= stddev[:, None]
/tmp/claude-1001/w/ve/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3038: RuntimeWarning: invalid value encountered in divide
  c /= stddev[None, :]
means [-3.79679901  0.82343467 -0.26804018 -0.04501157  0.66546173]
16 R2 0.9999977844873694 own coef 0.9922875692777405 median other -0.007825612988721767 range [-0.0093 -0.0089 -0.0065  0.9923]
1 R2 0.9999975721280667 own coef 0.9922023774348976 median other -0.007811984663346275 range [-0.0084 -0.008  -0.0075  0.9922]
20 R2 0.9999966283463152 own coef 0.9922679370736224 median other -0.007818428062063728 range [-0.0093 -0.0084 -0.007   0.9923]
23 R2 0.9999967832857197 own coef 0.9921594784215227 median other -0.007832975187123293 range [-0.0091 -0.0086 -0.007   0.9922]
127 R2 0.9999972825529446 own coef None median other -0.007814825848371941 range [-0.0086 -0.0081 -0.0073 -0.007 ]
avg128 [np.float64(0.999999), np.float64(0.999999), np.float64(0.999998), np.float64(0.999998), np.float64(0.999998)]
Cz [np.float64(0.840432), np.float64(0.365604), np.float64(0.757075), np.float64(nan), np.float64(0.131896)]
avg127 [np.float64(0.999992), np.float64(0.99998), np.float64(0.999987), np.float64(0.999989), np.float64(0.999998)]
Tue Dec 29 13:26:27 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/s8.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, concurrent.futures as cf
from features_eeg import *
files=list_files()
for s in range(1,17):
    t=time.time(); h=open_derivative(files,s); d=h['ds/samples']; n=d.shape[0]//175; ev=derivative_events(h)
    last=d[n*50+n-1]; allch=None
    print(s,d.shape,n,d.chunks,'last sd %.2f'%last.std(),files[f'derivatives/cosmomvpa/sub-{s:02d}_task-rsvp_cosmomvpa.mat']['size']/1e9,round(time.time()-t,1),flush=True)
E
timeout 170 $TMPDIR/w/ve/bin/python $TMPDIR/w/s8.py; date -u
```

```
1 (22225, 20480) 127 (1, 6826) last sd 11.95 3.566066897 3.5
2 (22225, 15360) 127 (1, 7680) last sd 21.97 1.577645799 2.5
3 (22225, 20480) 127 (1, 6826) last sd 32.09 3.560575172 3.0
4 (22225, 20480) 127 (1, 6826) last sd 25.39 3.564274045 3.7
5 (22225, 20480) 127 (1, 6826) last sd 18.56 3.568349392 3.6
6 (22225, 20480) 127 (1, 6826) last sd 29.43 3.556605249 3.3
7 (22400, 20480) 128 (1, 6826) last sd 13.10 2.123128174 3.0
8 (22400, 20480) 128 (1, 6826) last sd 40.21 3.585630024 3.8
9 (22400, 20480) 128 (1, 6826) last sd 48.69 3.592977543 2.9
10 (22400, 20480) 128 (1, 6826) last sd 13.05 3.592666522 2.9
11 (22400, 20480) 128 (1, 6826) last sd 14.03 3.590906086 3.0
12 (22400, 20480) 128 (1, 6826) last sd 12.19 3.592310682 3.5
13 (22400, 20480) 128 (1, 6826) last sd 9.32 3.597975663 3.0
14 (22400, 20480) 128 (1, 6826) last sd 8.08 3.601785797 3.3
15 (22400, 20480) 128 (1, 6826) last sd 16.46 3.595250241 3.5
16 (22400, 20480) 128 (1, 6826) last sd 5.92 3.604038494 3.0
Tue Dec 29 13:27:32 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p='entries/grootswagers-2024/features_eeg.py'; s=open(p).read()
s=s.replace("    sl = np.zeros((nmap, Q, max(sl_to - sl_from, 0), C))\n","    centres = neighbours.shape[1]\n    sl = np.zeros((nmap, Q, max(sl_to - sl_from, 0), centres))\n")
s=s.replace("slhits = np.zeros((nmap, C))","slhits = np.zeros((nmap, centres))")
s=s.replace("""                        for v in range(nmap):
                            for c in range(C):
""","""                        for v in range(nmap):
                            for c in range(centres):
""")
s=s.replace("""def epochs(cont, ev, soa):""","""AVERAGE_REFERENCED = range(7, 17)   # participants whose deposited epochs (derivatives) have 128 channels


def average_reference(cont):
    \"\"\"The online reference added back as a channel of zeros, and the mean of the 128 channels subtracted: how the
    authors' deposited epochs of sub-07 to sub-16 differ from the recordings. A variant; the paper does not
    mention it.\"\"\"
    out = np.concatenate([cont, np.zeros((1, cont.shape[1]), np.float32)])
    return out - cont.sum(0, dtype=np.float64).astype(np.float32) / 128


def epochs(cont, ev, soa):""")
open(p,'w').write(s)
q=os.environ['TMPDIR']+'/w/dev.py'; t=open(q).read()
a=t.index("    d=analyse_decoding"); b=t.index("    print(s,np.diff(t)")
t=t[:a]+'''    d=analyse_decoding(cont,ev,nb_); r=analyse_similarity(cont,ev,M); t.append(time.time())
    v=vr=None; ar=average_reference(cont)
    if s in AVERAGE_REFERENCED: v=analyse_decoding(ar,ev,nb_); vr=analyse_similarity(ar,ev,M)
    t.append(time.time())
    h=open_derivative(files,s); de=derivative_events(h); nc=h['ds/samples'].shape[0]//175; y=h['ds/samples'][nc*50+16]; k=ev.marker.values//4+25
    chk=dict(nchan=nc,rows=len(de)==len(ev) and bool((de.stimnumber.values==ev.stimnumber.values).all() and (de.sequencenumber.values==ev.sequencenumber.values).all()),r=np.corrcoef(cont[16,k],y)[0,1],r_avg=np.corrcoef(ar[16,k],y)[0,1])
    t.append(time.time()); pickle.dump((d,r,v,vr,chk,ev.shape),open(f'{W}/res{s}.pkl','wb'))
'''+t[b:]
open(q,'w').write(t)
E
time $TMPDIR/w/ve/bin/python $TMPDIR/w/dev.py 1,2,3,4,5,6 2>&1 | cut -c1-900; date -u
```

**Agent calls Bash**

```bash
time $TMPDIR/w/ve/bin/python $TMPDIR/w/dev.py 7,8,9,10,11 2>&1 | cut -c1-900; date -u
```

**Agent calls Bash**

```bash
time $TMPDIR/w/ve/bin/python $TMPDIR/w/dev.py 12,13,14,15,16 2>&1 | cut -c1-900; date -u
```

```
pairs without trials 0 trials per pair [ 7. 24. 50.]
1 [1.7e+02 1.0e-01 3.6e+00] {'nchan': 127, 'rows': True, 'r': np.float64(0.9999991779689495), 'r_avg': np.float64(0.8799248092070009)} peaks {'6.67 Hz': [(112, np.float64(0.288)), (116, np.float64(0.474)), (112, np.float64(0.401)), (96, np.float64(0.434))], '20 Hz': [(120, np.float64(0.275)), (116, np.float64(0.434)), (112, np.float64(0.363)), (96, np.float64(0.386))]} conj it 7 8 beh r max [np.float64(0.308), np.float64(0.23)] rss 4.48938
2 [84.4  0.1  3.2] {'nchan': 127, 'rows': True, 'r': np.float64(0.9999990643999469), 'r_avg': np.float64(0.5386779421143865)} peaks {'6.67 Hz': [(168, np.float64(0.27)), (100, np.float64(0.351)), (116, np.float64(0.355)), (104, np.float64(0.333))], '20 Hz': [(296, np.float64(0.264)), (100, np.float64(0.335)), (120, np.float64(0.325)), (104, np.float64(0.306))]} conj it 10 10 beh r max [np.float64(0.155), np.float64(0.096)] rss 4.86058
3 [1.144e+02 1.000e-01 3.700e+00] {'nchan': 127, 'rows': True, 'r': np.float64(0.9999986624307869), 'r_avg': np.float64(0.8261156921092576)} peaks {'6.67 Hz': [(176, np.float64(0.273)), (128, np.float64(0.415)), (120, np.float64(0.338)), (96, np.float64(0.361))], '20 Hz': [(124, np.float64(0.266)), (116, np.float64(0.407)), (112, np.float64(0.33)), (100, np.float64(0.363))]} conj it 10 7 beh r max [np.float64(0.248), np.float64(0.222)] rss 5.309312
4 [1.192e+02 1.000e-01 3.500e+00] {'nchan': 127, 'rows': True, 'r': np.float64(0.999999067492037), 'r_avg': np.float64(0.8414344770429517)} peaks {'6.67 Hz': [(516, np.float64(0.266)), (104, np.float64(0.416)), (104, np.float64(0.31)), (116, np.float64(0.344))], '20 Hz': [(140, np.float64(0.264)), (112, np.float64(0.387)), (104, np.float64(0.307)), (96, np.float64(0.31))]} conj it 12 9 beh r max [np.float64(0.272), np.float64(0.207)] rss 5.548324
ZeroDivisionError: division by zero

The above exception was the direct cause of the following exception:

SystemError: <function _numba_unpickle at 0x7efe77c0e
[... 19 more lines not kept]
```

```
pairs without trials 0 trials per pair [ 7. 24. 50.]
7 [183.1 116.6   3.4] {'nchan': 128, 'rows': True, 'r': np.float64(0.9068032464410826), 'r_avg': np.float64(0.9999986104266739)} peaks {'6.67 Hz': [(252, np.float64(0.269)), (104, np.float64(0.377)), (116, np.float64(0.321)), (92, np.float64(0.311))], '20 Hz': [(156, np.float64(0.268)), (104, np.float64(0.333)), (116, np.float64(0.304)), (96, np.float64(0.294))]} conj it 13 9 beh r max [np.float64(0.221), np.float64(0.1)] rss 5.3873
8 [125.3 120.8   3.5] {'nchan': 128, 'rows': True, 'r': np.float64(0.8345284409349555), 'r_avg': np.float64(0.9999989648611255)} peaks {'6.67 Hz': [(188, np.float64(0.259)), (112, np.float64(0.391)), (116, np.float64(0.35)), (100, np.float64(0.379))], '20 Hz': [(92, np.float64(0.261)), (108, np.float64(0.348)), (112, np.float64(0.321)), (104, np.float64(0.328))]} conj it 10 13 beh r max [np.float64(0.239), np.float64(0.146)] rss 5.763668
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 12, in <module>
    d=analyse_decoding(cont,ev,nb_); r=analyse_similarity(cont,ev,M); t.append(time.time())
  File "entries/grootswagers-2024/features_eeg.py", line 1025, in analyse_decoding
    r["conjunctions"], r["iterations"] = decode_conjunctions(X, cells, combos)
                                         ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "entries/grootswagers-2024/features_eeg.py", line 671, in decode_conjunctions
    raise ValueError("a classifier did not converge")
ValueError: a classifier did not converge

real	10m17.042s
user	34m40.660s
sys	0m39.572s
Tue Dec 29 13:48:07 UTC 2026
```

```
pairs without trials 0 trials per pair [ 7. 24. 50.]
12 [185.  119.2   3.3] {'nchan': 128, 'rows': True, 'r': np.float64(0.8442460048941584), 'r_avg': np.float64(0.9999990749223653)} peaks {'6.67 Hz': [(124, np.float64(0.268)), (120, np.float64(0.362)), (112, np.float64(0.361)), (100, np.float64(0.341))], '20 Hz': [(388, np.float64(0.262)), (120, np.float64(0.327)), (112, np.float64(0.338)), (104, np.float64(0.297))]} conj it 15 10 beh r max [np.float64(0.194), np.float64(0.121)] rss 5.209388
13 [124.6 118.9   3.4] {'nchan': 128, 'rows': True, 'r': np.float64(0.870740238254338), 'r_avg': np.float64(0.9999995047170729)} peaks {'6.67 Hz': [(116, np.float64(0.275)), (112, np.float64(0.438)), (104, np.float64(0.353)), (92, np.float64(0.358))], '20 Hz': [(120, np.float64(0.279)), (112, np.float64(0.386)), (108, np.float64(0.332)), (96, np.float64(0.317))]} conj it 10 14 beh r max [np.float64(0.277), np.float64(0.2)] rss 5.29454
ZeroDivisionError: division by zero

The above exception was the direct cause of the following exception:

SystemError: <function _numba_unpickle at 0x7faba140e5c0> returned a result with an exception set

The above exception was the direct cause of the following exception:

SystemError: <function _numba_unpickle at 0x7faba140e5c0> returned a result with an exception set

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 12, in <module>
    d=analyse_decoding(cont,ev,nb_); r=analyse_similarity(cont,ev,M); t.append(time.time())
  File "entries/grootswagers-2024/features_eeg.py", line 1025, in analyse_decoding
    r["conjunctions"], r["iterations"] = decode_conjunctions(X, cells, combos)
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p='entries/grootswagers-2024/features_eeg.py'; s=open(p).read()
s=s.replace('''@nb.njit(fastmath=True)
def _loso_weights''','''@nb.njit(error_model="numpy")
def _loso_weights''')
s=s.replace('''preconditioner. Stops when the residual has fallen by 3e-5 in its norm. Returns weights, class means and the
    number of iterations (-1 when it did not converge)."""''','''preconditioner. A fold is done when its residual has fallen by 3e-5 in the preconditioner's norm; one that is
    not after 30 iterations (a sequence with large artefacts) is solved directly by Cholesky. Returns weights,
    class means, and the number of folds solved directly (-1 when one could not be solved)."""''')
a=s.index("    start = rho.copy()\n    for it in range(1, 101):"); b=s.index("@nb.njit(parallel=True)\ndef decode_conjunctions")
s=s[:a]+'''    start = rho.copy()
    done = np.zeros(S, np.bool_)
    if bad == 0:
        for it in range(30):
            Q = np.dot(V, Gt)
            for s in range(S):
                if done[s]:
                    continue
                v = V[s]
                h = np.dot(np.dot(Z[s], v), Z[s])
                m0, m1 = npc * np.dot(M[s, 0], v), npc * np.dot(M[s, 1], v)
                vq = np.float32(0)
                for c in range(C):
                    Q[s, c] += g[s] * v[c] - h[c] - m0 * M[s, 0, c] - m1 * M[s, 1, c]
                    vq += v[c] * Q[s, c]
                alpha = rho[s] / vq
                for c in range(C):
                    W[s, c] += alpha * v[c]
                    R[s, c] -= alpha * Q[s, c]
            Y = np.dot(R, P)
            for s in range(S):
                if done[s]:
                    continue
                new = np.dot(R[s], Y[s])
                beta = new / rho[s]
                rho[s] = new
                done[s] = 0 <= new < 1e-9 * start[s]
                for c in range(C):
                    V[s, c] = Y[s, c] + beta * V[s, c]
            if done.all():
                break
    direct = 0
    for s in range(S):
        if not done[s]:
            direct += 1
            A = Gt - np.dot(Z[s].T.copy(), Z[s])
            for k in range(2):
                for a in range(C):
                    for c in range(C):
                        A[a, c] -= npc * M[s, k, a] * M[s, k, c]
            for a in range(C):
                A[a, a] += g[s]
            w = (M[s, 0] - M[s, 1]).reshape(1, C).copy()
            if _solve(A, w, ip) != 0 or not np.isfinite(w.sum()):
                return W, M, -1
            W[s] = w[0]
    return W, M, direct


'''+s[b:]
s=s.replace("""Returns accuracy (pair, contrast, time) and
    the largest number of iterations used at each time point.""","""Returns accuracy (pair, contrast, time) and
    the number of classifiers solved directly at each time point (_loso_weights).""")
s=s.replace("    iterations = np.zeros(T, np.int64)\n","    direct = np.zeros(T, np.int64)\n").replace("                W, M, it = _loso_weights(","                W, M, k = _loso_weights(").replace("failed[t] += it < 0\n                iterations[t] = max(iterations[t], it)","failed[t] += k < 0\n                direct[t] += k")
s=s.replace('raise ValueError("a classifier did not converge")\n    return acc, iterations','raise ValueError("a classifier could not be solved")\n    return acc, direct')
s=s.replace('r["conjunctions"], r["iterations"]','r["conjunctions"], r["direct"]')
open(p,'w').write(s)
q=os.environ['TMPDIR']+'/w/dev.py'; t=open(q).read(); t=t.replace("['iterations'].max()","['direct'].sum()"); open(q,'w').write(t)
E
cat > $TMPDIR/w/t5.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, pandas as pd, pickle
from features_eeg import *
W=os.environ['TMPDIR']+'/w'; files=list_files()
def ref(Xtr,ytr,Xte):
    M=np.array([Xtr[ytr==c].mean(0) for c in (0,1)]); R=Xtr-M[ytr]; C=R.T@R/len(R)
    C+=np.eye(len(C))*np.trace(C)/len(C)*.01; w=np.linalg.solve(C,M.T).T; return (Xte@w.T-.5*(w*M).sum(1)).argmax(1)
for s,ev,cont,n in recordings(files,[5,9,14]):
    lev=stimulus_levels(ev); cells,combos=conjunction_design(lev)
    for soa in (.15,.05):
        X,seqs=epochs(cont,ev,soa); S=len(seqs); sub=X[5::20].copy(); 
        if s==5 and soa==.15: decode_conjunctions(sub[:1],cells,combos)
        t=time.time(); c,d=decode_conjunctions(sub,cells,combos); el=time.time()-t; diffs=[]
        rng=np.random.default_rng(0)
        for _ in range(12):
            p,q,tt=rng.integers([6,36,len(sub)]); idx=cells[p][combos[q]].ravel(); x=sub[tt][:,idx].astype(float); x-=x.mean((0,1)); y=np.repeat([0,0,1,1],16); ok=0
            for f in range(S): k=np.arange(S)!=f; ok+=(ref(x[k].reshape(-1,127),np.tile(y,S-1),x[f])==y).sum()
            diffs.append(c[p,q,tt]-ok/(64*S))
        print(s,soa,'sec per rec %.0f'%(el*175/len(sub)),'direct',d,'max diff',np.abs(diffs).max(),'sd range',(X[25].std((0,1))/20.5).min().round(1),(X[25].std((0,1))/20.5).max().round(1),flush=True)
E
$TMPDIR/w/ve/bin/python $TMPDIR/w/t5.py; date -u
```

```
5 0.15 sec per rec 21 direct [0 0 0 0 0 0 0 0 0] max diff 0.0003906249999999778 sd range 4.6 39.5
5 0.05 sec per rec 26 direct [0 0 0 0 0 0 0 0 0] max diff 0.0 sd range 4.8 222.7
9 0.15 sec per rec 33 direct [216 216 216 216 216 216 216 216 216] max diff 0.0003906250000000333 sd range 7.5 4925.7
9 0.05 sec per rec 27 direct [0 0 0 0 0 0 0 0 0] max diff 0.0 sd range 7.5 6812.2
14 0.15 sec per rec 21 direct [0 0 0 0 0 0 0 0 0] max diff 0.0 sd range 4.6 39.5
14 0.05 sec per rec 24 direct [0 0 0 0 0 0 0 0 0] max diff 0.0003906249999999778 sd range 5.5 119.4
Tue Dec 29 14:00:26 UTC 2026
```

**Agent calls Bash**

```bash
$TMPDIR/w/ve/bin/python $TMPDIR/w/dev.py 5,6,9,10 2>&1 | cut -c1-700; date -u
```

**Agent calls Bash**

```bash
$TMPDIR/w/ve/bin/python $TMPDIR/w/dev.py 11,14,15,16 2>&1 | cut -c1-700; date -u
```

```
pairs without trials 0 trials per pair [ 7. 24. 50.]
5 [1.769e+02 1.000e-01 4.000e+00] {'nchan': 127, 'rows': True, 'r': np.float64(0.999992707689892), 'r_avg': np.float64(0.8017686290657131)} peaks {'6.67 Hz': [(180, np.float64(0.263)), (104, np.float64(0.396)), (108, np.float64(0.326)), (96, np.float64(0.325))], '20 Hz': [(116, np.float64(0.269)), (108, np.float64(0.329)), (112, np.float64(0.309)), (96, np.float64(0.301))]} conj it 0 0 beh r max [np.float64(0.213), np.float64(0.107)] rss 5.099964
6 [1.183e+02 1.000e-01 3.400e+00] {'nchan': 127, 'rows': True, 'r': np.float64(0.9999992918121503), 'r_avg': np.float64(0.5900763906209453)} peaks {'6.67 Hz': [(164, np.float64(0.268)), (108, np.float64(0.377)), (100, np.float64(0.371)), (92, np.float64(0.336))], '20 Hz': [(112, np.float64(0.275)), (108, np.float64(0.343)), (104, np.float64(0.338)), (92, np.float64(0.31))]} conj it 0 0 beh r max [np.float64(0.217), np.float64(0.131)] rss 5.817076
9 [127.  120.6   3.3] {'nchan': 128, 'rows': True, 'r': np.float64(0.1885999471848841), 'r_avg': np.float64(0.9999915370739023)} peaks {'6.67 Hz': [(100, np.float64(0.266)), (104, np.float64(0.347)), (120, np.float64(0.303)), (100, np.float64(0.316))], '20 Hz': [(104, np.float64(0.26)), (108, np.float64(0.31)), (112, np.float64(0.283)), (100, np.float64(0.283))]} conj it 0 37800 beh r max [np.float64(0.245), np.float64(0.13)] rss 5.817076
10 [118.4 115.3   3.3] {'nchan': 128, 'rows': True, 'r': np.float64(0.9627517805216866), 'r_avg': np.float64(0.9999960102706613)} peaks {'6.67 Hz': [(88, np.float64(0.259)), (168, np.float64(0.349)), (112, np.float64(0.366)), (96, np.float64(0.336))], '20 Hz': [(16, np.float64(0.259)), (108, np.float64(0.313)), (112, np.float64(0.337)), (100, np.float64(0.311))]} conj it 0 0 beh r max [np.float64(0.159), np.float64(0.12)] rss 5.817076
Tue Dec 29 14:14:19 UTC 2026
```

```
pairs without trials 0 trials per pair [ 7. 24. 50.]
11 [179.8 113.9   3.4] {'nchan': 128, 'rows': True, 'r': np.float64(0.9734379273788223), 'r_avg': np.float64(0.9999947211439153)} peaks {'6.67 Hz': [(108, np.float64(0.292)), (104, np.float64(0.379)), (108, np.float64(0.369)), (96, np.float64(0.379))], '20 Hz': [(108, np.float64(0.266)), (116, np.float64(0.33)), (108, np.float64(0.347)), (96, np.float64(0.317))]} conj it 0 0 beh r max [np.float64(0.18), np.float64(0.113)] rss 5.330092
14 [118.6 116.3   3.4] {'nchan': 128, 'rows': True, 'r': np.float64(0.8912984513512051), 'r_avg': np.float64(0.9999937034514862)} peaks {'6.67 Hz': [(116, np.float64(0.268)), (108, np.float64(0.401)), (116, np.float64(0.358)), (92, np.float64(0.362))], '20 Hz': [(124, np.float64(0.267)), (112, np.float64(0.37)), (104, np.float64(0.323)), (96, np.float64(0.323))]} conj it 0 0 beh r max [np.float64(0.221), np.float64(0.16)] rss 5.490028
15 [120.5 115.1   3.3] {'nchan': 128, 'rows': True, 'r': np.float64(0.7200115087412062), 'r_avg': np.float64(0.9999928830955879)} peaks {'6.67 Hz': [(100, np.float64(0.269)), (112, np.float64(0.348)), (104, np.float64(0.35)), (96, np.float64(0.359))], '20 Hz': [(116, np.float64(0.27)), (116, np.float64(0.326)), (108, np.float64(0.324)), (100, np.float64(0.316))]} conj it 0 0 beh r max [np.float64(0.184), np.float64(0.123)] rss 5.625728
16 [119.4 119.2   3.5] {'nchan': 128, 'rows': True, 'r': np.float64(0.888383528790162), 'r_avg': np.float64(0.9999988608410453)} peaks {'6.67 Hz': [(92, np.float64(0.303)), (104, np.float64(0.46)), (108, np.float64(0.396)), (96, np.float64(0.401))], '20 Hz': [(120, np.float64(0.28)), (108, np.float64(0.396)), (108, np.float64(0.373)), (96, np.float64(0.35))]} conj it 0 0 beh r max [np.float64(0.282), np.float64(0.201)] rss 5.625728
Tue Dec 29 14:31:48 UTC 2026
```

**Agent calls Skill**

```json
{
 "skill": "dataviz",
 "args": "static matplotlib line charts in a notebook, 4 categorical series; small multiples heatmaps with diverging scale"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/91edb5bfc7453e287c39598776480c0f/dataviz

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

static matplotlib line charts in a notebook, 4 categorical series; small multiples heatmaps with diverging scale

**Agent calls Bash**

```bash
cat > $TMPDIR/w/look.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np
from features_eeg import *
W=os.environ['TMPDIR']+'/w'; R={s:pickle.load(open(f'{W}/res{s}.pkl','rb')) for s in SUBJECTS}
f1=lambda x:' '.join(f'{v:6.0f}' for v in x)
for lab in ('recorded','deposited'):
    get=lambda s:(R[s][2] if lab=='deposited' and R[s][2] is not None else R[s][0]); gr=lambda s:(R[s][3] if lab=='deposited' and R[s][3] is not None else R[s][1])
    print('=====',lab)
    for rate in RATES:
        for k in range(4):
            t=timing(np.array([get(s)[rate]['main'][k] for s in SUBJECTS]),.25); print(rate,FEATURES[k],'on',t['onset'],t['onset_ci'],'pk',t['peak'],t['peak_ci'],'acc %.4f'%t['mean'].max(),'n>10',(t['bf']>10).sum(),'end',TIMES[last_run_end(t['bf'])],'pre',(t['bf'][:25]>10).sum())
        for k in range(6):
            t=timing(np.array([get(s)[rate]['conjunctions'][k].mean(0) for s in SUBJECTS]),.5); print(rate,PAIR_NAMES[k],'on',t['onset'],t['onset_ci'],'pk',t['peak'],t['peak_ci'],'acc %.4f'%t['mean'].max(),'n>10',(t['bf']>10).sum(),'end',TIMES[last_run_end(t['bf'])])
        t=timing(np.array([gr(s)[rate]['r'][4] for s in SUBJECTS]),0); print(rate,'beh on',t['onset'],t['onset_ci'],'pk',t['peak'],t['peak_ci'],'%.3f'%t['mean'].max(),'end',TIMES[last_run_end(t['bf'])])
E
$TMPDIR/w/ve/bin/python $TMPDIR/w/look.py
```

```
===== recorded
6.67 Hz ori on 92.0 (88.0, 92.0) pk 124.0 (124.0, 124.0) acc 0.2659 n>10 49 end 264 pre 0
6.67 Hz sf on 68.0 (68.0, 72.0) pk 112.0 (108.0, 112.0) acc 0.3810 n>10 111 end 496 pre 3
6.67 Hz color on 72.0 (64.0, 80.0) pk 112.0 (108.0, 112.0) acc 0.3426 n>10 72 end 328 pre 0
6.67 Hz contrast on 72.0 (72.0, 72.0) pk 96.0 (96.0, 96.0) acc 0.3496 n>10 103 end 476 pre 0
6.67 Hz colour x contrast on 88.0 (88.0, 88.0) pk 148.0 (100.0, 148.0) acc 0.5101 n>10 38 end 228
6.67 Hz SF x contrast on 84.0 (84.0, 84.0) pk 172.0 (92.0, 176.0) acc 0.5142 n>10 49 end 288
6.67 Hz SF x colour on 80.0 (80.0, 80.0) pk 120.0 (120.0, 124.0) acc 0.5351 n>10 45 end 272
6.67 Hz orientation x contrast on nan (nan, nan) pk 100.0 (96.0, 124.0) acc 0.5015 n>10 0 end 596
6.67 Hz orientation x colour on nan (88.0, 156.0) pk 168.0 (168.0, 168.0) acc 0.5031 n>10 2 end 596
6.67 Hz orientation x SF on 104.0 (104.0, 124.0) pk 136.0 (136.0, 184.0) acc 0.5051 n>10 28 end 224
6.67 Hz beh on 80.0 (80.0, 84.0) pk 108.0 (108.0, 108.0) 0.216 end 348
20 Hz ori on 96.0 (80.0, 100.0) pk 120.0 (120.0, 120.0) acc 0.2627 n>10 20 end 200 pre 0
20 Hz sf on 72.0 (72.0, 80.0) pk 112.0 (112.0, 112.0) acc 0.3484 n>10 52 end 276 pre 0
20 Hz color on 80.0 (80.0, 80.0) pk 112.0 (108.0, 112.0) acc 0.3211 n>10 39 end 232 pre 0
20 Hz contrast on 80.0 (76.0, 84.0) pk 96.0 (96.0, 100.0) acc 0.3139 n>10 46 end 240 pre 0
20 Hz colour x contrast on 96.0 (96.0, 96.0) pk 100.0 (100.0, 100.0) acc 0.5103 n>10 17 end 160
20 Hz SF x contrast on 88.0 (88.0, 88.0) pk 104.0 (104.0, 104.0) acc 0.5141 n>10 25 end 188
20 Hz SF x colour on 96.0 (84.0, 100.0) pk 124.0 (124.0, 124.0) acc 0.5318 n>10 29 end 200
20 Hz orientation x contrast on 128.0 (88.0, 160.0) pk 116.0 (116.0, 328.0) acc 0.5035 n>10 19 end 336
[... 26 more lines not kept]
```

**Agent**

The group results match the paper's Table 1 almost value for value, under both referencing choices. Now the palette, then the notebooks.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/91edb5bfc7453e287c39598776480c0f/dataviz/references; grep -n "#[0-9a-fA-F]\{6\}" palette.md | head -60
```

```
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
38:  --series-1:       #338ced;
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
60:| 7 | violet | `#6a4ce2` | `#9887ef` |
61:| 8 | red | `#ec4647` | `#eb6263` |
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'],nb['nbformat_minor'])
for c in nb['cells'][:9]+nb['cells'][-2:]: print('---',c['cell_type'],c.get('metadata')); print(''.join(c['source'])[:1300])
E
grep -n "install\|Colab\|tags\|conclusion" tools/entry.py | head -40; cat schemas/attempt.schema.json | python -c "
import json,sys; d=json.load(sys.stdin); print(json.dumps(d.get('properties'))[:200]); print(json.dumps(d.get('\$defs',{}).get('finding') or d['properties']['findings'])[:3500])"; sed -n '/^findings:/,/^[a-z_]*:$/p' attempts/fouke-2025-01.yaml | head -40; cat questions/README.md | head -30
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 5
--- markdown {}
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

[... 215 more lines not kept]
```

**Agent**

Now I'm writing the first notebook (decoding) as a cell script, so I can test every cell against the cached results before the full clean run.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/nb; cat > $TMPDIR/w/nb/a.py <<'EOF'
#%% md
@@HEADER_A@@
#%% code
import re
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import features_eeg as fe
from features_eeg import FEATURES, NAMES, PAIR_NAMES, PAIRS, RATES, SUBJECTS, TIMES

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
warnings.filterwarnings("ignore", message=".*prange or pndindex.*")
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#c2c2c2",
                     "xtick.color": "#666666", "ytick.color": "#666666", "axes.labelcolor": "#666666",
                     "legend.frameon": False, "font.size": 9})
COLOUR = dict(zip(FEATURES, ["#257de0", "#f47230", "#00b894", "#f2a600"]))

started = time.time()
files = fe.list_files()
print(f"{fe.DATASET} snapshot {fe.VERSION}: {len(files)} files, {sum(f['size'] for f in files.values()) / 1e9:.1f} GB")
print("\nFiles read, with their checksums (annex key or git blob):")
for name, f in files.items():
    if name.startswith("sub-") or "/" not in name:
        print(f"{f['size']:>11}  {name:45s} {f['id']}")
#%% md
## Data check

What the files hold, each quantity checked against its description.
#%% code sanity
header = {s: fe.read_header(files, s) for s in SUBJECTS}
events = {s: fe.load_events(files, s) for s in SUBJECTS}
names = header[1]["names"]
rows = []
for s in SUBJECTS:
    ev, h, m = events[s], header[s], fe.read_markers(files, s)
    seq = ev.groupby("sequencenumber").agg(n=("stimnumber", "size"), unique=("stimnumber", "nunique"), soa=("soaduration", "first"))
    d = np.abs(np.diff(ev.marker) - np.diff(ev.time_stimon) * 1000)
    inside = np.diff(ev.sequencenumber) == 0
    soa = np.diff(ev.marker)[inside]
    listed = ev.soaduration.values[1:][inside] * 1000
    rows.append({"sub": s, "channels": len(h["names"]), "same names": h["names"] == names, "Hz": h["fs"],
                 "minutes": files[fe.eeg_name(s, "eeg.eeg")]["size"] / 4 / len(h["names"]) / 60000,
                 "onset markers": len(m["E  1"]), "events used": len(ev), "6.67 Hz seq": (seq.soa == 0.15).sum(),
                 "20 Hz seq": (seq.soa == 0.05).sum(), "all 256 once": bool((seq.n == 256).all() and (seq.unique == 256).all()),
                 "SOA error max ms": np.abs(soa - listed).max(), "marker-log interval diff, 99.9% ms": np.percentile(d, 99.9)})
print(pd.DataFrame(rows).round(2).to_string(index=False))
levels = fe.stimulus_levels(events[1])
print("\nStimulus levels identical in every recording:", all((fe.stimulus_levels(events[s]) == levels).all() for s in SUBJECTS))
tsv1 = fe.read_events_tsv(files, 1)
for f in FEATURES:
    print(f"{NAMES[f]:18s}", tsv1.groupby("f_" + f)["feature_" + f].unique().map(lambda v: v[0]).to_dict())
print("Targets per sequence (sub-01):", tsv1.groupby("sequencenumber").istarget.sum().value_counts().to_dict())
people = pd.read_csv(__import__("io").StringIO(fe.read_text(files, "participants.tsv")), sep="\t")
print("\nParticipants:", len(people), people.Gender.value_counts().to_dict(), "age", people.Age.min(), "to", people.Age.max())
print("Channel resolution", header[1]["resolution"], header[1]["unit"], "| format", header[1]["format"], "| FCz recorded:", "FCz" in names,
      "| Cz recorded:", "Cz" in names)
print("Checksums of the 16 recordings all different:", len({files[fe.eeg_name(s, 'eeg.eeg')]["id"] for s in SUBJECTS}) == 16)
#%% md
@@CHECK@@
#%% code finding-sub02-events
# sub-02: the rate of each sequence as the markers show it, as events.tsv lists it, and as the authors' epochs have it.
tsv, onset = fe.read_events_tsv(files, 2), fe.read_markers(files, 2)["E  1"]
runs = np.split(onset, np.where(np.diff(onset) > 400)[0] + 1)
marker_soa = [int(np.median(np.diff(r))) for r in runs]
listed = tsv.groupby("sequencenumber").soaduration.first().mul(1000).astype(int)
epochs2 = events[2].groupby("sequencenumber").soaduration.first().mul(1000).round().astype(int)
print("onset markers:", len(onset), "in", len(runs), "sequences; the first has", len(runs[0]), "of 256; rows of events.tsv:", len(tsv))
print("sequences listed in events.tsv:", listed.index.min(), "to", listed.index.max(), "| in the authors' epochs:", epochs2.index.min(), "to", epochs2.index.max())
print("SOA by markers, last 60 sequences:", marker_soa[1:])
print("SOA in the authors' epochs:       ", epochs2.tolist())
print("SOA in events.tsv:                ", listed.tolist())
print("agreement with the markers: authors' epochs", np.mean(np.array(marker_soa[1:]) == epochs2.values),
      "| events.tsv, its 60 sequences against the last 60 recorded", round(np.mean(np.array(marker_soa[1:]) == listed.values), 2),
      "| against the first 60 recorded", round(np.mean(np.array(marker_soa[:60]) == listed.values), 2))
at = np.searchsorted(onset, tsv["sample"])
gap = np.r_[np.diff(onset), 0][at]
ok = gap < 400
print(f"rows of events.tsv whose own sample is followed by the next stimulus at the listed SOA: "
      f"{np.mean(np.abs(gap[ok] - tsv.soaduration[ok] * 1000) <= 5):.2f}")

# Decoding with the two sets of labels (four classes, chance 0.25), 60 to 200 ms, all 256-stimulus sequences.
cont2 = fe.preprocess(fe.download_raw(files, 2))
wrong = tsv[tsv.sequencenumber < 59].assign(marker=lambda e: e["sample"])
window = slice(int(np.argmax(TIMES == 60)), int(np.argmax(TIMES == 204)))
for label, ev in (("events.tsv", wrong), ("authors' epochs", events[2])):
    for rate, soa in RATES.items():
        X, seqs = fe.epochs(cont2, ev, soa)
        acc, _ = fe.decode(X[window], np.arange(256)[None], levels.T[None].copy(), 4, np.arange(len(seqs)), fe._none,
                           np.zeros((0, 127, 5), np.int64), 0, 0)
        print(f"labels of {label:16s} {rate:8s} highest accuracy", dict(zip(FEATURES, acc[0].max(1).round(3))))
del cont2, X
#%% code finding-derivative-reference
# The authors' epochs (derivatives/cosmomvpa): channels, and correlation of Oz at 100 ms with the epochs made here
# from the recording as it is and after adding the reference channel and subtracting the mean of 128 channels.
# The correlations are filled in from the main loop below, which has each recording in memory.
channels, oz = {}, {}
for s in SUBJECTS:
    d = fe.open_derivative(files, s)
    channels[s] = d["ds/samples"].shape[0] // 175
    oz[s] = d["ds/samples"][channels[s] * 50 + names.index("Oz")]
print("channels in the deposited epochs:", channels)
d = fe.open_derivative(files, 7)
label = ["".join(map(chr, d[r][()].ravel())) for r in d[d["ds/a/fdim/values"][()].ravel()[0]][()].ravel()]
print("sub-07: channels named more than once:", {c for c in label if label.count(c) > 1}, "| last channel:", label[-1])
ev7 = events[7]
cont7 = fe.preprocess(fe.download_raw(files, 7))
at = ev7.marker.values // 4 + 25
for name, x in (("as recorded", cont7), ("average reference", fe.average_reference(cont7))):
    print(f"sub-07, Oz at 100 ms, {name:18s} r = {np.corrcoef(x[names.index('Oz'), at], oz[7])[0, 1]:.6f}")
del cont7
#%% code finding-sidecars
import json
side = json.loads(fe.read_text(files, "task-rsvp_eeg.json"))
print("task-rsvp_eeg.json: EEGChannelCount", side["EEGChannelCount"], "| EEGReference", side["EEGReference"])
print("recordings: channels", sorted({len(h["names"]) for h in header.values()}), "| Cz is a recorded channel:", "Cz" in names)
print("events.tsv, duration column:", sorted(tsv1.duration.unique()), "for stimuli of", round(tsv1.stimdur.median(), 4), "s; BIDS durations are in seconds")
print("events.tsv, first onset", tsv1.onset.iloc[0], "s, sample", tsv1["sample"].iloc[0], "| described in the sidecar:", "sample" in json.loads(fe.read_text(files, "task-rsvp_events.json")))
print("channels.tsv or electrodes.tsv files:", sum(n.endswith(("channels.tsv", "electrodes.tsv")) for n in files))
print("sourcedata event logs for:", sorted(int(n[27:29]) for n in files if n.startswith("sourcedata/eventscsv/sub-")))
#%% md
## Analysis of every recording

Preprocessing, then all decoding for one recording at a time. `recorded` is the main analysis: the data as
recorded, against the online reference, since the Methods and the code name no other reference. `deposited` is
the variant found above: sub-07 to sub-16 with the average reference of the authors' deposited epochs, sub-01
to sub-06 as recorded. The paper's decoding scripts read the deposited epochs.
#%% code sanity
near = fe.nearest_channels(header[1]["pos"])
flat = fe.nearest_channels(header[1]["pos"], flat=True)
print("Searchlight neighbours, e.g.", {names[c]: [names[k] for k in near[c][1:]] for c in (names.index("Oz"), names.index("Cz"), names.index("O9"))})
kernel, orders = fe.preprocessing_kernel()
print("Filter orders (high pass, low pass, resampling):", orders)
D = {"recorded": {}, "deposited": {}}
rows = []
for s, ev, cont, n in fe.recordings(files):
    t0 = time.time()
    D["recorded"][s] = fe.analyse_decoding(cont, ev, np.array([near, flat]))
    rereferenced = fe.average_reference(cont)
    D["deposited"][s] = fe.analyse_decoding(rereferenced, ev, np.array([near, flat])) if s in fe.AVERAGE_REFERENCED else D["recorded"][s]
    at, c = ev.marker.values // 4 + 25, names.index("Oz")
    sd = cont.std(1) * 0.0488281
    rows.append({"sub": s, "epochs 6.67 Hz": D["recorded"][s]["6.67 Hz"]["n_sequences"] * 256, "epochs 20 Hz": D["recorded"][s]["20 Hz"]["n_sequences"] * 256,
                 "channel SD uV, median": np.median(sd), "max": sd.max(), "channel": names[sd.argmax()], "channels > 200 uV": (sd > 200).sum(),
                 "deposited channels": channels[s], "r as recorded": np.corrcoef(cont[c, at], oz[s])[0, 1],
                 "r average ref.": np.corrcoef(rereferenced[c, at], oz[s])[0, 1], "s": time.time() - t0})
    del cont, rereferenced
print(pd.DataFrame(rows).round({"channel SD uV, median": 1, "max": 1, "r as recorded": 6, "r average ref.": 6, "s": 0}).to_string(index=False))
print(f"\n{time.time() - started:.0f} s so far")
#%% md
@@REFNOTE@@
#%% code sanity
def stack(ref, rate, key, k):
    """(participant, time) accuracy of feature k, or of conjunction k averaged over its 36 contrasts."""
    x = [D[ref][s][rate][key][k] for s in SUBJECTS]
    return np.array([v.mean(0) for v in x] if key == "conjunctions" else x)


G = {ref: {(rate, f): fe.timing(stack(ref, rate, "main", k), 0.25) for rate in RATES for k, f in enumerate(FEATURES)} for ref in D}
J = {ref: {(rate, p): fe.timing(stack(ref, rate, "conjunctions", k), 0.5) for rate in RATES for k, p in enumerate(PAIR_NAMES)} for ref in D}


def show_timing(T, keys):
    for ref in T:
        t = pd.DataFrame([{"rate": r, "": NAMES.get(k, k), "onset": T[ref][r, k]["onset"], "onset interval": T[ref][r, k]["onset_ci"],
                           "peak": T[ref][r, k]["peak"], "peak interval": T[ref][r, k]["peak_ci"], "peak accuracy": T[ref][r, k]["mean"].max(),
                           "points BF > 10": (T[ref][r, k]["bf"] > 10).sum(), "of these before 0 ms": (T[ref][r, k]["bf"][TIMES < 0] > 10).sum(),
                           "subsets without onset": np.isnan(T[ref][r, k]["onset_jk"]).sum()} for r in RATES for k in keys])
        print(f"\n{ref}\n" + t.round(4).to_string(index=False))


print("Bayes factor code against the values documented for BayesFactor::ttestBF (sleep data): 17.2589 and 0.100825")
extra = np.array([-1.2, -2.4, -1.3, -1.3, 0.0, -1.0, -1.8, -0.8, -4.6, -1.4])
print(fe.bayes_factor(extra[:, None], 0, None).round(4), fe.bayes_factor(extra[:, None], 0, (-np.inf, 0.0)).round(6))
print("\nParticipants' own peak at 6.67 Hz, accuracy and time (ms), as recorded:")
print(pd.DataFrame({NAMES[f]: [f"{x.max():.3f} at {TIMES[x.argmax()]}" for x in stack("recorded", "6.67 Hz", "main", k)] for k, f in enumerate(FEATURES)},
                   index=pd.Index(SUBJECTS, name="sub")).to_string())
#%% md
Every recording decodes the features with a peak near 100 ms after its own markers, which shows that the event
rows and the EEG share a clock in each of them (spatial frequency, colour and contrast; orientation is too weak
to show it alone in some). The Bayes factor code gives the two values documented for the R package.

## Single features (Figure 2A, Table 1)
#%% code
fig, ax = plt.subplots(2, 2, figsize=(10, 5.6), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
for i, rate in enumerate(RATES):
    for f in FEATURES:
        g = G["recorded"][rate, f]
        ax[0, i].plot(TIMES, g["mean"], color=COLOUR[f], lw=2, label=NAMES[f])
        ax[1, i].plot(TIMES, np.log10(g["bf"]), color=COLOUR[f], lw=1.5)
    ax[0, i].axhline(0.25, color="#c2c2c2", lw=1)
    ax[1, i].axhline(1, color="#666666", lw=1, ls=":")
    ax[0, i].set(title=rate, ylim=(0.24, 0.39))
    ax[1, i].set(ylim=(-4, 12), xlabel="time from onset (ms)")
ax[0, 0].set_ylabel("accuracy (chance 0.25)")
ax[1, 0].set_ylabel("log10 BF (dotted: 10)")
ax[0, 1].legend()
fig.tight_layout()
plt.show()
for rate in RATES:
    m = np.array([G["recorded"][rate, f]["mean"] for f in FEATURES])
    b = np.log10(np.array([G["recorded"][rate, f]["bf"] for f in FEATURES]))
    print(f"{rate}: accuracy {m.min():.4f} to {m.max():.4f}; log10 BF {b.min():.2f} to {b.max():.2f}, points outside the BF axis: {((b < -4) | (b > 12)).sum()}")
show_timing(G, FEATURES)
#%% md
### Claim fig2a-features-decodable

> Orientation, spatial frequency, colour and contrast can each be decoded from the EEG at both 6.67 Hz and 20 Hz,
> from early stages of processing (below about 90 ms).
#%% code claim:fig2a-features-decodable
TABLE1_ONSET = {("6.67 Hz", "ori"): (92, 4), ("6.67 Hz", "sf"): (72, 4), ("6.67 Hz", "color"): (72, 8), ("6.67 Hz", "contrast"): (72, 4),
                ("20 Hz", "ori"): (96, 16), ("20 Hz", "sf"): (72, 8), ("20 Hz", "color"): (80, 4), ("20 Hz", "contrast"): (80, 4)}
for ref in G:
    on = {k: v["onset"] for k, v in G[ref].items()}
    decodable = all(v > 0 for v in on.values())
    a = all(v < 90 for v in on.values())
    b = all(v < 90 for (r, f), v in on.items() if f != "ori") and all(abs(on[r, "ori"] - TABLE1_ONSET[r, "ori"][0]) <= TABLE1_ONSET[r, "ori"][1] for r in RATES)
    print(f"{ref:9s} onsets {[int(v) for v in on.values()]} | all eight after 0 ms: {decodable} | reading (a) all below 90 ms: {a} | reading (b): {b}")
    print("          highest log10 BF:", [round(float(np.log10(v["bf"].max())), 1) for v in G[ref].values()])
#%% md
@@fig2a-features-decodable@@
#%% md
### Claim table1-feature-onsets

> Decoding onsets are 92, 72, 72 and 72 ms for orientation, spatial frequency, colour and contrast at 6.67 Hz, and
> 96, 72, 80 and 80 ms at 20 Hz.
#%% code claim:table1-feature-onsets
def compare(T, expected, what):
    for ref in T:
        t = pd.DataFrame([{"rate": r, "": NAMES.get(k, k), "paper": v, "tolerance": tol, "here": T[ref][r, k][what],
                           "within": bool(abs(T[ref][r, k][what] - v) <= tol), "interval 5-95": T[ref][r, k][what + "_ci"],
                           "interval 2.5-97.5": T[ref][r, k][what + "_ci_95"]} for (r, k), (v, tol) in expected.items()])
        print(f"\n{ref}: {t.within.sum()} of {len(t)} within tolerance\n" + t.to_string(index=False))


compare(G, TABLE1_ONSET, "onset")
sf = G["recorded"]["6.67 Hz", "sf"]
print("\nBayes factors of spatial frequency at 6.67 Hz, 60 to 80 ms:", dict(zip(TIMES[40:46].tolist(), sf["bf"][40:46].round(1).tolist())))
#%% md
@@table1-feature-onsets@@
#%% md
### Claim table1-feature-peaks

> Decoding peaks at 124, 112, 112 and 96 ms for orientation, spatial frequency, colour and contrast at 6.67 Hz, and
> at 120, 112, 112 and 100 ms at 20 Hz.
#%% code claim:table1-feature-peaks
TABLE1_PEAK = {(r, f): (v, 4) for r, vs in (("6.67 Hz", (124, 112, 112, 96)), ("20 Hz", (120, 112, 112, 100))) for f, v in zip(FEATURES, vs)}
compare(G, TABLE1_PEAK, "peak")
#%% md
@@table1-feature-peaks@@
#%% md
### Claim fig2a-peak-order

> Contrast coding peaks earliest, followed by spatial frequency and colour, and then orientation.
#%% code claim:fig2a-peak-order
for ref in G:
    for r in RATES:
        p = {f: G[ref][r, f]["peak"] for f in FEATURES}
        jk = {f: G[ref][r, f]["peak_jk"] for f in FEATURES}
        order = lambda q: (q["contrast"] < np.minimum(q["sf"], q["color"])) & (np.maximum(q["sf"], q["color"]) < q["ori"])
        print(f"{ref:9s} {r:8s} peaks {p} | order holds: {bool(order(p))} | in {order(jk).sum()} of 120 leave-two-out subsets")
#%% md
@@fig2a-peak-order@@
#%% md
### Claim fig2a-orientation-weakest

> Orientation coding is lower overall than that of the other features and has a later onset, while still being
> decodable in parallel with them.
#%% code claim:fig2a-orientation-weakest
for ref in G:
    for r in RATES:
        g = {f: G[ref][r, f] for f in FEATURES}
        lower = all(g["ori"]["mean"].max() < g[f]["mean"].max() for f in FEATURES[1:])
        later = all(g["ori"]["onset"] > g[f]["onset"] for f in FEATURES[1:])
        both = np.all([g[f]["bf"] > 10 for f in FEATURES], axis=0)
        k = SUBJECTS and [sum(D[ref][s][r]["main"][0].max() < D[ref][s][r]["main"][j].max() for s in SUBJECTS) for j in (1, 2, 3)]
        print(f"{ref:9s} {r:8s} peak accuracy {[round(float(g[f]['mean'].max()), 4) for f in FEATURES]} lower: {lower} | onsets "
              f"{[int(g[f]['onset']) for f in FEATURES]} later: {later} | points with BF > 10 for all four: {both.sum()} "
              f"({TIMES[both].min()} to {TIMES[both].max()} ms) | participants with a lower orientation peak than SF, colour, contrast: {k}")
#%% md
@@fig2a-orientation-weakest@@
#%% md
### Claim fig2a-onset-overlap

> At 6.67 Hz the onset intervals of spatial frequency, colour and contrast are similar, so the coding of these
> features overlaps in time.
#%% code claim:fig2a-onset-overlap
for ref in G:
    for name, key in (("5 to 95 (code)", "onset_ci"), ("2.5 to 97.5", "onset_ci_95")):
        ci = {f: G[ref]["6.67 Hz", f][key] for f in FEATURES[1:]}
        lo, hi = max(c[0] for c in ci.values()), min(c[1] for c in ci.values())
        print(f"{ref:9s} percentiles {name:15s} {ci} | shared: {f'{lo:.0f} to {hi:.0f} ms' if lo <= hi else 'none'}")
#%% md
@@fig2a-onset-overlap@@
#%% md
### Claim fig2a-20hz-later-onset

> Onsets of colour and contrast decoding are slightly later at 20 Hz than at 6.67 Hz.
#%% code claim:fig2a-20hz-later-onset
for ref in G:
    for f in ("color", "contrast"):
        a, b = G[ref]["6.67 Hz", f], G[ref]["20 Hz", f]
        print(f"{ref:9s} {NAMES[f]:9s} {a['onset']:.0f} ms at 6.67 Hz, {b['onset']:.0f} ms at 20 Hz, difference {b['onset'] - a['onset']:+.0f} ms | "
              f"later in {(b['onset_jk'] > a['onset_jk']).sum()} of 120 subsets")
#%% md
@@fig2a-20hz-later-onset@@
#%% md
### Claim fig2a-peaks-same-across-rates

> Peak decoding times of each feature are nearly identical at the two presentation rates.
#%% code claim:fig2a-peaks-same-across-rates
for ref in G:
    d = {NAMES[f]: G[ref]["20 Hz", f]["peak"] - G[ref]["6.67 Hz", f]["peak"] for f in FEATURES}
    print(f"{ref:9s} peak at 20 Hz minus 6.67 Hz (ms): {d} | within 4 ms: {sum(abs(v) <= 4 for v in d.values())} of 4")
#%% md
@@fig2a-peaks-same-across-rates@@
#%% md
### Claim fig2a-higher-accuracy-667

> Classification accuracy is numerically higher at 6.67 Hz than at 20 Hz.
#%% code claim:fig2a-higher-accuracy-667
for ref in G:
    for f in FEATURES:
        k = FEATURES.index(f)
        a, b = stack(ref, "6.67 Hz", "main", k), stack(ref, "20 Hz", "main", k)
        post = TIMES >= 0
        print(f"{ref:9s} {NAMES[f]:18s} (a) peak {a.mean(0).max():.4f} against {b.mean(0).max():.4f} | (b) mean from 0 ms {a[:, post].mean():.4f} against "
              f"{b[:, post].mean():.4f} | (b) higher at 6.67 Hz in {(a[:, post].mean(1) > b[:, post].mean(1)).sum()} of 16 participants")
#%% md
@@fig2a-higher-accuracy-667@@
#%% md
### Claim fig2a-central-occipital

> Central occipital sensors contain the most feature information, both at the peak of decoding and at the second
> peak.

Neighbours are the four channels nearest to each channel by the electrode directions in the recordings' headers
(the paper's code uses a FieldTrip layout of the same system); distances on a flat projection of them are the
variant.
#%% code claim:fig2a-central-occipital
central = [c for c in names if re.fullmatch(r"(O|PO|POO|OI|I)(z|[1-4])h?", c)]
occipital = [c for c in names if re.fullmatch(r"(O|PO|POO|OI|I)(z|\d+)h?", c)]
print("set (a):", central, "\nset (b):", occipital)
second = (TIMES >= 160) & (TIMES <= 200)
sl0 = fe.SEARCHLIGHT[0]
for ref in G:
    for v, neighbours in enumerate(("nearest in space", "nearest on a flat layout")):
        rows = []
        for r in RATES:
            for k, f in enumerate(FEATURES):
                m = G[ref][r, f]["mean"]
                maps = np.mean([D[ref][s][r]["searchlight"][v, k] for s in SUBJECTS], axis=0)
                for label, t in (("first", TIMES[m.argmax()]), ("second", TIMES[second][m[second].argmax()]), ("180 ms", 180)):
                    x = maps[int(np.argmax(TIMES == t)) - sl0]
                    top = np.argsort(-x)[:4]
                    rows.append({"rate": r, "feature": NAMES[f], "peak": label, "ms": t, "best": names[top[0]], "accuracy": x[top[0]], "next": [names[c] for c in top[1:]],
                                 "in (a)": names[top[0]] in central, "in (b)": names[top[0]] in occipital, "best in (a)": x[[names.index(c) for c in central]].max()})
        t = pd.DataFrame(rows)
        q = t[t.peak != "180 ms"]
        first = q[(q.peak == "first") & (q.rate == "6.67 Hz")]
        print(f"\n{ref}, {neighbours}: best channel in (a) {q['in (a)'].sum()} of 16, in (b) {q['in (b)'].sum()} of 16; first peak at 6.67 Hz (a) "
              f"{first['in (a)'].sum()} (b) {first['in (b)'].sum()} of 4; variant at 180 ms (a) {t[t.peak == '180 ms']['in (a)'].sum()} (b) {t[t.peak == '180 ms']['in (b)'].sum()} of 8")
        print(t.round(4).to_string(index=False) if v == 0 else q[~q["in (b)"]].round(4).to_string(index=False))
#%% md
@@fig2a-central-occipital@@
#%% md
### Claim fig2a-double-peak

> Coding of each feature has two peaks, the first at about 90 to 130 ms and a smaller second one at about 160 to
> 200 ms.
#%% code claim:fig2a-double-peak
def local_max(m, lo, hi):
    i = np.arange(1, len(m) - 1)
    i = i[(m[i] > m[i - 1]) & (m[i] >= m[i + 1]) & (TIMES[i] >= lo) & (TIMES[i] <= hi)]
    return i[m[i].argmax()] if len(i) else None


for ref in G:
    for r in RATES:
        count = 0
        for f in FEATURES:
            m = G[ref][r, f]["mean"]
            a, b = local_max(m, 81, 143), local_max(m, 144, 220)
            dip = m[a:b + 1].min() if a is not None and b is not None else np.nan
            ok = a is not None and b is not None and m[b] < m[a] and dip < m[b]
            count += ok
            show = lambda i: "none" if i is None else f"{m[i]:.4f} at {TIMES[i]} ms"
            print(f"{ref:9s} {r:8s} {NAMES[f]:18s} first {show(a)} | second {show(b)} | lowest between {dip:.4f} | pattern: {ok}")
        print(f"{ref:9s} {r:8s} features with the pattern: {count} of 4")
#%% md
@@fig2a-double-peak@@
#%% md
## Time generalisation (Figure 2B)

### Claim fig2b-two-stages

> Time generalisation shows two stages of processing per feature, with above-chance generalisation within a stage
> and below-chance decoding from one stage to the other.
#%% code
from matplotlib.colors import LinearSegmentedColormap
diverging = LinearSegmentedColormap.from_list("d", ["#0f4a96", "#6aabf1", "#efefef", "#f18a59", "#a3301f"])
TG = {(ref, fold): {f: np.array([D[ref][s]["6.67 Hz"]["generalisation_" + fold][k] for s in SUBJECTS], float) for k, f in enumerate(FEATURES)}
      for ref in D for fold in ("loso", "two")}
fig, ax = plt.subplots(1, 4, figsize=(13, 3.5), sharey=True)
for a, f in zip(ax, FEATURES):
    m = TG["recorded", "loso"][f].mean(0) - 0.25
    lim = 0.03 if f == "ori" else 0.12
    im = a.imshow(m, origin="lower", extent=[-102, 598, -102, 598], cmap=diverging, vmin=-lim, vmax=lim)
    a.set(title=NAMES[f], xlabel="test time (ms)")
    fig.colorbar(im, ax=a, shrink=0.75)
    print(f"{NAMES[f]:18s} accuracy minus chance {m.min():.4f} to {m.max():.4f}; colour limits {-lim} to {lim}, points beyond: {(np.abs(m) > lim).sum()} of {m.size}")
ax[0].set_ylabel("training time (ms)")
plt.show()
#%% code claim:fig2b-two-stages
stage = {1: (TIMES >= 90) & (TIMES <= 130), 2: (TIMES >= 160) & (TIMES <= 200)}
for (ref, fold), tg in TG.items():
    rows = []
    for f in FEATURES:
        for i in (1, 2):
            for j in (1, 2):
                x = tg[f][:, stage[i]][:, :, stage[j]]
                sign = 1 if i == j else -1
                block = x.mean((1, 2))
                bf = float(fe.bayes_factor(block[:, None], 0.25, fe.TWO_SIDED)[0])
                pts = fe.bayes_factor(x.reshape(16, -1), 0.25, fe.TWO_SIDED)
                side = np.sign(x.mean(0).ravel() - 0.25) == sign
                rows.append({"feature": NAMES[f], "train": i, "test": j, "mean": block.mean(), "BF": bf, "expected": "above" if sign > 0 else "below",
                             "(a)": bool(np.sign(block.mean() - 0.25) == sign and bf > 10), "points BF > 10 on that side": int((side & (pts > 10)).sum()),
                             "of": len(pts), "participants on that side": int((np.sign(block - 0.25) == sign).sum())})
                rows[-1]["(b)"] = bool(np.sign(block.mean() - 0.25) == sign and rows[-1]["points BF > 10 on that side"] > 0)
    t = pd.DataFrame(rows)
    print(f"\n{ref}, {'one sequence left out' if fold == 'loso' else 'two folds'}")
    if ref == "recorded":
        print(t.round(4).to_string(index=False))
    for c in ("(a)", "(b)"):
        full = t.groupby("feature", sort=False)[c].all()
        within = t[t.train == t.test].groupby("feature")[c].all().all()
        between = [bool(t[(t.train == i) & (t.test == 3 - i)][c].all()) for i in (1, 2)]
        print(f"reading {c}: features with the whole pattern {full.sum()} of 4 {full[full].index.tolist()} | within-stage blocks hold for all: {within} | "
              f"train 1 test 2 holds for all: {between[0]} | train 2 test 1: {between[1]}")
#%% md
@@fig2b-two-stages@@
#%% md
## Individual participants (Figure 3)

### Claim fig3-individual-subjects

> The feature coding seen in the group is found in each individual participant, with similar temporal dynamics.
#%% code
fig, ax = plt.subplots(4, 4, figsize=(12, 8), sharex=True, sharey=True)
for a, s in zip(ax.ravel(), SUBJECTS):
    for k, f in enumerate(FEATURES):
        a.plot(TIMES, D["recorded"][s]["6.67 Hz"]["main"][k], color=COLOUR[f], lw=1.2, label=NAMES[f])
    a.axhline(0.25, color="#c2c2c2", lw=0.8)
    a.set_title(f"sub-{s:02d}", fontsize=9)
ax[0, 0].legend(fontsize=7)
ax[0, 0].set_ylim(0.22, 0.48)
fig.supxlabel("time from onset (ms)")
fig.supylabel("accuracy, 6.67 Hz")
fig.tight_layout()
plt.show()
x = np.array([D["recorded"][s]["6.67 Hz"]["main"] for s in SUBJECTS])
print(f"accuracy {x.min():.3f} to {x.max():.3f}; points outside the axis: {((x < 0.22) | (x > 0.48)).sum()}")
#%% code claim:fig3-individual-subjects
def marked_legend(x):
    base = x[TIMES < 0]
    return np.array([(base < v).mean() >= 0.95 for v in x])


def marked_code(x):
    """plot_decoding_individual.m: share of the points up to 50 ms at or above the value, below its FDR threshold."""
    p = np.array([(v <= x[TIMES <= 50]).mean() for v in x])
    q = np.sort(p)
    line = np.arange(1, len(q) + 1) * 0.05 / len(q)
    thr = q[q <= line].max() if (q <= line).any() else 0
    if thr == 0 and (q <= line).any():
        thr = line[q <= line].max()
    return p < thr


def shows(mark):
    run = mark[:-2] & mark[1:-1] & mark[2:]
    hit = np.zeros(len(mark), bool)
    for i in np.where(run)[0]:
        hit[i:i + 3] = True
    return bool((hit & (TIMES >= 90) & (TIMES <= 130)).any())


for ref in D:
    for label, rule in (("legend: before the stimulus, 95%", marked_legend), ("code: up to 50 ms, FDR", marked_code)):
        ok = pd.DataFrame({NAMES[f]: [shows(rule(D[ref][s]["6.67 Hz"]["main"][k])) for s in SUBJECTS] for k, f in enumerate(FEATURES)}, index=SUBJECTS)
        n = ok.sum()
        others = n[["spatial frequency", "colour", "contrast"]]
        print(f"{ref:9s} {label:34s} participants showing each feature {n.to_dict()} | (a) {bool((n == 16).all())} | (b) {bool((others == 16).all() and n['orientation'] > 8)} | "
              f"at least 12 for the three: {bool((others >= 12).all())} | missing: { {c: ok.index[~ok[c]].tolist() for c in ok if not ok[c].all()} }")
base = pd.DataFrame({NAMES[f]: [np.mean(marked_legend(D["recorded"][s]["6.67 Hz"]["main"][k])[TIMES > 400]) for s in SUBJECTS] for k, f in enumerate(FEATURES)})
print("\nshare of points after 400 ms marked by the legend's rule, mean over participants:", base.mean().round(2).to_dict())
r = {NAMES[f]: [np.corrcoef(D["recorded"][s]["6.67 Hz"]["main"][k][TIMES >= 0], np.mean([D["recorded"][o]["6.67 Hz"]["main"][k] for o in SUBJECTS if o != s], 0)[TIMES >= 0])[0, 1]
                for s in SUBJECTS] for k, f in enumerate(FEATURES)}
print("correlation of each participant's time course from 0 ms with the mean of the others, lowest and median:", {k: (round(min(v), 2), round(float(np.median(v)), 2)) for k, v in r.items()})
#%% md
@@fig3-individual-subjects@@
#%% md
### Claim disc-prolonged-decoding

> Spatial frequency and contrast can be decoded for prolonged periods, from about 70 to 500 ms at 6.67 Hz and about
> 100 to 300 ms at 20 Hz.
#%% code claim:disc-prolonged-decoding
STATED = {"6.67 Hz": (70, 500, 77, 450, 550), "20 Hz": (100, 300, 110, 270, 330)}
for ref in G:
    for r, (t0, t1, latest, e0, e1) in STATED.items():
        for f in ("sf", "contrast"):
            g = G[ref][r, f]
            end_a, end_b = TIMES[fe.last_run_end(g["bf"])], TIMES[np.where(g["bf"] > 10)[0][-1]]
            inside = (TIMES >= t0) & (TIMES <= t1)
            share = (g["bf"][inside] > 10).mean()
            start = g["onset"] <= latest
            print(f"{ref:9s} {r:8s} {NAMES[f]:18s} onset {g['onset']:.0f} | (a) end {end_a}: {bool(start and e0 <= end_a <= e1)} | (b) end {end_b}: "
                  f"{bool(start and e0 <= end_b <= e1)} | (c) {share:.2f} of the points from {t0} to {t1} ms: {bool(share > 0.5)}")
#%% md
@@disc-prolonged-decoding@@
#%% md
## Interactions between features (Figure 4)

Decoding of each feature within each level of another, averaged per participant over the five time points centred
on the feature's peak.
#%% code
CENTRE = {"6.67 Hz": dict(zip(FEATURES, (120, 112, 112, 96))), "20 Hz": dict(zip(FEATURES, (120, 112, 112, 100)))}


def window_means(ref, rate, f, by, centre=None):
    """(participant, level) mean accuracy over the 20 ms window."""
    c = int(np.argmax(TIMES == (centre or CENTRE[rate][f]))) - fe.WINDOWS[0]
    return np.array([[D[ref][s][rate]["interactions"][FEATURES.index(f), FEATURES.index(by), l][c - 2:c + 3].mean() for l in range(4)] for s in SUBJECTS])


LEVEL_PAIRS = [(a, b) for a in range(4) for b in range(a + 1, 4)]


def pair_bf(x):
    return {(a + 1, b + 1): float(fe.bayes_factor((x[:, a] - x[:, b])[:, None], 0, fe.TWO_SIDED)[0]) for a, b in LEVEL_PAIRS}


def describe(ref, rate, f, by, centre=None):
    x = window_means(ref, rate, f, by, centre)
    bf = pair_bf(x)
    print(f"{ref:9s} {rate:8s} {NAMES[f]} by {NAMES[by]}: means {x.mean(0).round(4).tolist()} | BF " + ", ".join(f"{a}-{b} {v:.3g}" for (a, b), v in bf.items()))
    return x.mean(0), bf


fig, ax = plt.subplots(4, 3, figsize=(9, 9))
for i, f in enumerate(FEATURES):
    for a, by in zip(ax[i], [g for g in FEATURES if g != f]):
        x = window_means("recorded", "6.67 Hz", f, by)
        a.bar(range(1, 5), x.mean(0) - 0.25, bottom=0.25, width=0.6, color=COLOUR[f])
        a.errorbar(range(1, 5), x.mean(0), x.std(0, ddof=1) / 4, fmt="none", ecolor="#191919", lw=1)
        a.set(title=f"{NAMES[f]} by {NAMES[by]}", xticks=range(1, 5), ylim=(0.25, [0.28, 0.5, 0.42, 0.42][i]))
        a.title.set_fontsize(9)
fig.supylabel("accuracy in the peak window, 6.67 Hz (axis starts at chance)")
fig.supxlabel("level of the other feature")
fig.tight_layout()
plt.show()
allx = {(f, by): window_means("recorded", "6.67 Hz", f, by).mean(0) for f in FEATURES for by in FEATURES if by != f}
print("range of the bars per row:", {NAMES[f]: (round(min(v.min() for (g, _), v in allx.items() if g == f), 4), round(max(v.max() for (g, _), v in allx.items() if g == f), 4)) for f in FEATURES})
#%% md
### Claim fig4-colour-contrast-by-sf

> Colour and contrast decoding decrease as spatial frequency decreases.
#%% code claim:fig4-colour-contrast-by-sf
for ref in D:
    full, part = [], []
    for f in ("color", "contrast"):
        m, bf = describe(ref, "6.67 Hz", f, "sf")
        skip = [(1, 2)] if f == "contrast" else []
        falls = all(m[i] > m[i + 1] for i in range(3) if (i + 1, i + 2) not in skip) and (not skip or min(m[0], m[1]) > m[2])
        marked = all(v > 10 for p, v in bf.items() if p not in skip)
        full.append(falls and marked)
        part.append(bool(m[3] < m[0] and bf[1, 4] > 10))
        x = window_means(ref, "6.67 Hz", f, "sf")
        print(f"          falls: {bool(falls)} | pairs marked in the figure all BF > 10: {marked} | level 4 below level 1 with BF > 10: {part[-1]}, in {(x[:, 3] < x[:, 0]).sum()} of 16 participants")
    print(f"{ref:9s} full pattern for both: {all(full)} | level 1 against 4 for both: {all(part)}")
#%% md
@@fig4-colour-contrast-by-sf@@
#%% md
### Claim fig4-sf-contrast-by-colour

> Spatial frequency and contrast decoding depend on the colour of the stimuli, and are higher for the bluer/redder
> than for the greener/purpler stimuli.
#%% code claim:fig4-sf-contrast-by-colour
for ref in D:
    full, part = [], []
    for f in ("sf", "contrast"):
        m, bf = describe(ref, "6.67 Hz", f, "color")
        cross = [(a, b) for a in (1, 2) for b in (3, 4)]
        need = [p for p in cross if not (f == "contrast" and p == (2, 4))]
        higher = min(m[2], m[3]) > max(m[0], m[1])
        full.append(bool(higher and all(bf[p] > 10 for p in need)))
        part.append(bool(m[2:].mean() > m[:2].mean() and any(bf[p] > 10 and m[p[1] - 1] > m[p[0] - 1] for p in cross)))
        x = window_means(ref, "6.67 Hz", f, "color")
        print(f"          levels 3 and 4 above 1 and 2: {bool(higher)} | needed pairs BF > 10: {[p for p in need if bf[p] > 10]} of {need} | mean of 3 and 4 higher in "
              f"{(x[:, 2:].mean(1) > x[:, :2].mean(1)).sum()} of 16 participants")
    print(f"{ref:9s} full pattern for both: {all(full)} | partial pattern for both: {all(part)}")
#%% md
@@fig4-sf-contrast-by-colour@@
#%% md
### Claim fig4-sf-by-contrast

> Spatial frequency decoding varies with contrast and is highest at the highest contrast.
#%% code claim:fig4-sf-by-contrast
for ref in D:
    m, bf = describe(ref, "6.67 Hz", "sf", "contrast")
    x = window_means(ref, "6.67 Hz", "sf", "contrast")
    print(f"          level 1 highest: {bool(m.argmax() == 0)} | BF > 10 against levels 3 and 4: {bf[1, 3] > 10 and bf[1, 4] > 10} | level 1 above level 4 in {(x[:, 0] > x[:, 3]).sum()} of 16 participants")
#%% md
@@fig4-sf-by-contrast@@
#%% md
### Claim fig4-colour-not-by-contrast

> Colour decoding does not vary with contrast.
#%% code claim:fig4-colour-not-by-contrast
for ref in D:
    m, bf = describe(ref, "6.67 Hz", "color", "contrast")
    print(f"          pairs with BF > 10: {[p for p, v in bf.items() if v > 10]} | largest BF {max(bf.values()):.3g} | largest difference of means {m.max() - m.min():.4f}")
#%% md
@@fig4-colour-not-by-contrast@@
#%% md
### Claim fig4-no-orientation-interactions

> Decoding of spatial frequency, colour and contrast does not vary consistently with orientation, and orientation
> decoding does not vary reliably with the levels of the other features.
#%% code claim:fig4-no-orientation-interactions
COMBOS = [(f, "ori") for f in FEATURES[1:]] + [("ori", by) for by in FEATURES[1:]]
for ref in D:
    for centre in (120, 124):
        hits, spread = [], []
        for f, by in COMBOS:
            c = centre if f == "ori" else None
            if ref == "recorded" and centre == 120:
                m, bf = describe(ref, "6.67 Hz", f, by, c)
            else:
                x = window_means(ref, "6.67 Hz", f, by, c)
                m, bf = x.mean(0), pair_bf(x)
            hits += [(NAMES[f], "by " + NAMES[by], p, round(v, 1), round(float(m[p[0] - 1] - m[p[1] - 1]), 4)) for p, v in bf.items() if v > 10]
            spread.append(round(float(m.max() - m.min()), 4))
        print(f"{ref:9s} orientation window at {centre} ms: pairs with BF > 10: {len(hits)} of 36 {hits} | largest difference of means per combination {spread}")
#%% md
@@fig4-no-orientation-interactions@@
#%% md
### Claim fig4-orientation-above-chance

> Orientation decoding is low but above chance within every level of the other features.
#%% code claim:fig4-orientation-above-chance
for ref in D:
    x = np.concatenate([window_means(ref, "6.67 Hz", "ori", by) for by in FEATURES[1:]], axis=1)
    bf = fe.bayes_factor(x, 0.25, fe.ABOVE)
    t = pd.DataFrame({"subset": [f"{NAMES[by]} {l}" for by in FEATURES[1:] for l in range(1, 5)], "mean": x.mean(0), "BF": bf, "participants above": (x > 0.25).sum(0)})
    print(f"\n{ref}: (a) mean above 0.25 in {(x.mean(0) > 0.25).sum()} of 12 | (b) BF > 10 in {(bf > 10).sum()} of 12\n" + t.round(4).to_string(index=False))
#%% md
@@fig4-orientation-above-chance@@
#%% md
### Claim s6-interactions-20hz

> The interactions between features show the same trend at 20 Hz as at 6.67 Hz.
#%% code claim:s6-interactions-20hz
for ref in D:
    for centre in (100, 96):
        res = {}
        for f, by in (("color", "sf"), ("contrast", "sf"), ("sf", "color"), ("contrast", "color"), ("sf", "contrast")):
            c = centre if f == "contrast" else None
            if centre == 100:
                m, bf = describe(ref, "20 Hz", f, by, c)
            else:
                x = window_means(ref, "20 Hz", f, by, c)
                m, bf = x.mean(0), pair_bf(x)
            direction = m[2:].mean() > m[:2].mean() and min(m[2:]) > max(m[:2]) if by == "color" else m[0] > m[3]
            res[f"{NAMES[f]} by {NAMES[by]}"] = (bool(direction), bool(bf[1, 4] > 10))
        print(f"{ref:9s} contrast window at {centre} ms: direction, BF(1-4) > 10: {res}\n          all directions: {all(v[0] for v in res.values())} | all BF > 10: {all(v[1] for v in res.values())}")
print("\nThe absences reported at 6.67 Hz, at 20 Hz (they do not decide):")
for f, by in [("color", "contrast")] + COMBOS:
    m, bf = describe("recorded", "20 Hz", f, by)
#%% md
@@s6-interactions-20hz@@
#%% md
## Conjunctions of features (Figure 5B, Table 1)
#%% code
fig, ax = plt.subplots(2, 6, figsize=(14, 4.8), sharex=True, sharey=True)
for i, r in enumerate(RATES):
    for a, p in zip(ax[i], PAIR_NAMES):
        g = J["recorded"][r, p]
        a.plot(TIMES, g["mean"], color="#257de0", lw=1.5)
        a.plot(TIMES[g["bf"] > 10], np.full((g["bf"] > 10).sum(), 0.4965), "s", ms=2.5, color="#191919")
        a.axhline(0.5, color="#c2c2c2", lw=0.8)
        a.set_title(f"{p}, {r}", fontsize=8)
ax[0, 0].set_ylim(0.495, 0.54)
fig.supxlabel("time from onset (ms); squares: BF > 10")
fig.supylabel("accuracy (chance 0.5)")
fig.tight_layout()
plt.show()
m = np.array([v["mean"] for v in J["recorded"].values()])
print(f"accuracy {m.min():.4f} to {m.max():.4f}, points outside the axis: {((m < 0.495) | (m > 0.54)).sum()}")
print("classifiers solved directly and not by conjugate gradients, by participant:", {s: int(sum(D["recorded"][s][r]["direct"].sum() for r in RATES)) for s in SUBJECTS if sum(D["recorded"][s][r]["direct"].sum() for r in RATES)})
show_timing(J, PAIR_NAMES)
#%% md
### Claim fig5b-conjunctions-reliable

> Conjunctions of colour and contrast, spatial frequency and contrast, spatial frequency and colour, and orientation
> and spatial frequency are reliably decoded at 6.67 Hz.
#%% code claim:fig5b-conjunctions-reliable
FOUR = ["colour x contrast", "SF x contrast", "SF x colour", "orientation x SF"]
for ref in J:
    for p in FOUR:
        g = J[ref]["6.67 Hz", p]
        x = stack(ref, "6.67 Hz", "conjunctions", PAIR_NAMES.index(p))[:, (TIMES >= 80) & (TIMES <= 200)].mean(1)
        print(f"{ref:9s} {p:20s} onset {g['onset']:.0f} ms | points BF > 10: {(g['bf'] > 10).sum()} | highest BF {g['bf'].max():.3g} | highest mean {g['mean'].max():.4f} | "
              f"participants above 0.5 on average from 80 to 200 ms: {(x > 0.5).sum()} of 16")
#%% md
@@fig5b-conjunctions-reliable@@
#%% md
### Claim fig5b-orientation-conjunctions-absent

> Conjunctions of orientation with contrast and with colour are not reliably decoded above chance for any prolonged
> time at 6.67 Hz.
#%% code claim:fig5b-orientation-conjunctions-absent
for ref in J:
    for p in ("orientation x contrast", "orientation x colour"):
        g = J[ref]["6.67 Hz", p]
        late = g["bf"][TIMES > 90]
        print(f"{ref:9s} {p:22s} three consecutive points BF > 10: {not np.isnan(g['onset'])} | single points {TIMES[g['bf'] > 10].tolist()} | highest mean {g['mean'].max():.4f} | "
              f"after 90 ms, BF between 0.1 and 10: {((late > 0.1) & (late < 10)).sum()} of {len(late)}, below 0.1: {(late <= 0.1).sum()} | subsets with an onset {np.isfinite(g['onset_jk']).sum()} of 120")
#%% md
@@fig5b-orientation-conjunctions-absent@@
#%% md
### Claim table1-conjunction-onsets

> Conjunction decoding begins at 88 ms (colour x contrast), 84 ms (SF x contrast), 80 ms (SF x colour) and 104 ms
> (orientation x SF) at 6.67 Hz, and at 96, 88, 96 and 120 ms at 20 Hz, where orientation x contrast has an onset at
> 128 ms.
#%% code claim:table1-conjunction-onsets
CONJ_ONSET = {("6.67 Hz", "colour x contrast"): (88, 4), ("6.67 Hz", "SF x contrast"): (84, 4), ("6.67 Hz", "SF x colour"): (80, 4), ("6.67 Hz", "orientation x SF"): (104, 20),
              ("20 Hz", "colour x contrast"): (96, 4), ("20 Hz", "SF x contrast"): (88, 4), ("20 Hz", "SF x colour"): (96, 12), ("20 Hz", "orientation x contrast"): (128, 40),
              ("20 Hz", "orientation x SF"): (120, 20)}
compare(J, CONJ_ONSET, "onset")
for ref in J:
    empty = {k: J[ref][k]["onset"] for k in (("6.67 Hz", "orientation x contrast"), ("6.67 Hz", "orientation x colour"), ("20 Hz", "orientation x colour"))}
    print(f"{ref}: cells empty in Table 1, onset here:", empty)
#%% md
@@table1-conjunction-onsets@@
#%% md
### Claim table1-conjunction-peaks

> Conjunction decoding peaks at 148, 172, 120, 100, 168 and 136 ms at 6.67 Hz and at 100, 104, 124, 116, 108 and
> 112 ms at 20 Hz (colour x contrast, SF x contrast, SF x colour, orientation x contrast, orientation x colour,
> orientation x SF).
#%% code claim:table1-conjunction-peaks
CONJ_PEAK = {("6.67 Hz", p): v for p, v in zip(PAIR_NAMES, ((148, 48), (172, 80), (120, 4), (100, 24), (168, 4), (136, 48)))}
CONJ_PEAK |= {("20 Hz", p): v for p, v in zip(PAIR_NAMES, ((100, 4), (104, 4), (124, 4), (116, 212), (108, 84), (112, 8)))}
compare(J, CONJ_PEAK, "peak")
for ref in J:
    print(f"{ref}: of the eight peaks that decide (the four reliable conjunctions), within tolerance: "
          f"{sum(abs(J[ref][k]['peak'] - v) <= tol for k, (v, tol) in CONJ_PEAK.items() if k[1] in FOUR)}")
#%% md
@@table1-conjunction-peaks@@
#%% md
### Claim fig5b-onset-progression

> Conjunction coding begins in the order SF x colour, SF x contrast, colour x contrast, orientation x SF.
#%% code claim:fig5b-onset-progression
ORDER = ["SF x colour", "SF x contrast", "colour x contrast", "orientation x SF"]
for ref in J:
    for r in RATES:
        on = [J[ref][r, p]["onset"] for p in ORDER]
        jk = np.array([J[ref][r, p]["onset_jk"] for p in ORDER])
        print(f"{ref:9s} {r:8s} onsets {on} | strictly increasing: {bool(np.all(np.diff(on) > 0))} | in {np.all(np.diff(jk, axis=0) > 0, axis=0).sum()} of 120 subsets, "
              f"not decreasing in {np.all(np.diff(jk, axis=0) >= 0, axis=0).sum()}")
#%% md
@@fig5b-onset-progression@@
#%% md
### Claim fig5b-conjunction-onset-later

> Each conjunction is coded later than both of its individual features, by at least 8 ms.
#%% code claim:fig5b-conjunction-onset-later
def features_of(p):
    return [FEATURES[k] for k in PAIRS[PAIR_NAMES.index(p)]]


for ref in J:
    for r in RATES:
        d = {p: J[ref][r, p]["onset"] - max(G[ref][r, f]["onset"] for f in features_of(p)) for p in FOUR}
        print(f"{ref:9s} {r:8s} conjunction onset minus the later feature onset (ms): {d} | at least 8 ms: {sum(v >= 8 for v in d.values())} of 4 | above 0: {sum(v > 0 for v in d.values())} of 4")
#%% md
@@fig5b-conjunction-onset-later@@
#%% md
### Claim fig5b-sf-colour-peak-later

> The conjunction of spatial frequency and colour peaks at least 8 ms later than either feature alone.
#%% code claim:fig5b-sf-colour-peak-later
for ref in J:
    for r in RATES:
        p, f1, f2 = J[ref][r, "SF x colour"], G[ref][r, "sf"], G[ref][r, "color"]
        d = p["peak_jk"] - np.maximum(f1["peak_jk"], f2["peak_jk"])
        print(f"{ref:9s} {r:8s} SF x colour {p['peak']:.0f} ms, SF {f1['peak']:.0f}, colour {f2['peak']:.0f}: difference {p['peak'] - max(f1['peak'], f2['peak']):+.0f} ms | "
              f"at least 8 ms in {(d >= 8).sum()} of 120 subsets")
#%% md
@@fig5b-sf-colour-peak-later@@
#%% md
### Claim disc-conjunction-shorter

> Conjunction coding lasts for a shorter time than individual feature coding, which is maintained while conjunctions
> are coded.
#%% code claim:disc-conjunction-shorter
def durations(g):
    after = g["bf"][TIMES > 0] > 10
    return int(after.sum()), float(TIMES[fe.last_run_end(g["bf"])] - g["onset"])


for ref in J:
    shorter, kept = {"(a)": [], "(b)": []}, []
    for p in FOUR:
        c, fs = J[ref]["6.67 Hz", p], [G[ref]["6.67 Hz", f] for f in features_of(p)]
        on = (c["bf"] > 10) & (TIMES > 0)
        share = [float((f["bf"][on] > 10).mean()) for f in fs]
        dc, df = durations(c), [durations(f) for f in fs]
        for i, k in enumerate(shorter):
            shorter[k].append(all(dc[i] < d[i] for d in df))
        kept.append(all(v > 0.5 for v in share))
        print(f"{ref:9s} {p:20s} (a) points {dc[0]} against {[d[0] for d in df]} | (b) ms {dc[1]:.0f} against {[int(d[1]) for d in df]} | share of its points with both features' BF > 10: {np.round(share, 2).tolist()}")
    print(f"{ref:9s} shorter than both features: { {k: f'{sum(v)} of 4' for k, v in shorter.items()} } | features maintained: {sum(kept)} of 4")
#%% md
@@disc-conjunction-shorter@@
#%% code
print(f"notebook time: {(time.time() - started) / 60:.1f} min")
#%% md
@@SUMMARY_A@@
EOF
cat > $TMPDIR/w/nb/build.py <<'EOF'
import sys,re,nbformat,os
W=os.environ['TMPDIR']+'/w/nb/'
def cells(name):
    out=[]
    for part in re.split(r'^#%% ',open(W+name).read(),flags=re.M)[1:]:
        head,body=part.split('\n',1); k=head.split(); out.append((k[0],k[1:],body.strip('\n')))
    return out
def build(name,out):
    txt={}
    if os.path.exists(W+'text.md'):
        for p in re.split(r'^@@',open(W+'text.md').read(),flags=re.M)[1:]:
            k,b=p.split('\n',1); txt[k.strip()]=b.strip('\n')
    nb=nbformat.v4.new_notebook(); nb.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}
    miss=[]
    for i,(kind,tags,body) in enumerate(cells(name)):
        if kind=='md':
            m=re.fullmatch(r'@@(.*)@@',body.strip())
            if m: body=txt.get(m[1]) or miss.append(m[1]) or ('TODO '+m[1])
            c=nbformat.v4.new_markdown_cell(body)
        else:
            c=nbformat.v4.new_code_cell(body); 
            if tags: c.metadata['tags']=tags
        c['id']=f'c{i:03d}'; nb.cells.append(c)
    nbformat.write(nb,out); print(out,len(nb.cells),'missing',miss)
if __name__=='__main__':
    build('a.py','entries/grootswagers-2024/reproduce_decoding.ipynb'); build('b.py','entries/grootswagers-2024/reproduce_similarity.ipynb') if os.path.exists(W+'b.py') else None
EOF
cat > $TMPDIR/w/nb/dev.py <<'EOF'
# run a cell script on cached results
import sys,os,pickle; sys.path[:0]=['entries/grootswagers-2024',os.environ['TMPDIR']+'/w/nb']
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, build
W=os.environ['TMPDIR']+'/w'; name=sys.argv[1]; skip=sys.argv[2:]; ns={'__name__':'x'}; n=0
def show():
    global n; n+=1; plt.savefig(f'{W}/nb/{name[0]}{n}.png',dpi=60); plt.close('all')
plt.show=show
R={s:pickle.load(open(f'{W}/res{s}.pkl','rb')) for s in range(1,17)}
for kind,tags,body in build.cells(name):
    if kind!='code': continue
    if any(t in skip for t in tags): print('SKIP',tags); continue
    if 'for s, ev, cont, n in fe.recordings(files)' in body:
        print('CACHED'); i={'a.py':(0,2),'b.py':(1,3)}[name]
        ns['D']={'recorded':{s:R[s][i[0]] for s in R},'deposited':{s:R[s][i[1]] or R[s][i[0]] for s in R}}
        for s in R:
            if name=='a.py':
                for ref in ns['D']:
                    for v in ns['D'][ref][s].values(): v.setdefault('direct',v.get('iterations')*0 if 'iterations' in v else None)
        continue
    print('\n#### ',tags or body[:50]); exec(compile(body,'cell '+str(tags),'exec'),ns)
EOF
$TMPDIR/w/ve/bin/python $TMPDIR/w/nb/dev.py a.py finding-derivative-reference > $TMPDIR/w/nb/a.out 2>&1; wc $TMPDIR/w/nb/a.out; tail -5 $TMPDIR/w/nb/a.out; date -u
```

```
139   984 16587 /tmp/claude-1001/w/nb/a.out
    print('\n#### ',tags or body[:50]); exec(compile(body,'cell '+str(tags),'exec'),ns)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell ['finding-sidecars']", line 8, in <module>
  File "cell ['finding-sidecars']", line 8, in <genexpr>
ValueError: invalid literal for int() with base 10: '_t'
Tue Dec 29 14:36:08 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python - <<'E'
s=open('a.py').read()
s=s.replace('sorted(int(n[27:29]) for n in files if n.startswith("sourcedata/eventscsv/sub-"))','sorted(re.search(r"sub-\\d+", n)[0] for n in files if n.startswith("sourcedata/eventscsv/"))')
open('a.py','w').write(s)
E
sed -n '110,139p' a.out | head -0; grep -n "####" a.out; awk '/finding|sanity/{p=1} p' a.out | grep -v "eeg/sub" | cut -c1-420 | head -75
cd - >/dev/null; $TMPDIR/w/ve/bin/python $TMPDIR/w/nb/dev.py a.py finding-derivative-reference finding-sub02-events > $TMPDIR/w/nb/a2.out 2>&1; tail -3 $TMPDIR/w/nb/a2.out | cut -c1-300; date -u
```

```
2:####  import re
83:####  ['sanity']
113:####  ['finding-sub02-events']
127:####  ['finding-sidecars']
135:    print('\n#### ',tags or body[:50]); exec(compile(body,'cell '+str(tags),'exec'),ns)
####  ['sanity']
 sub  channels  same names     Hz  minutes  onset markers  events used  6.67 Hz seq  20 Hz seq  all 256 once  SOA error max ms  marker-log interval diff, 99.9% ms
   1       127        True 1000.0    40.98          20480        20480           40         40          True               1.0                                1.00
   2       127        True 1000.0    28.47          15580        15360           29         31          True               1.0                                1.00
   3       127        True 1000.0    43.92          20480        20480           40         40          True               1.0                                1.00
   4       127        True 1000.0    40.32          20480        20480           40         40          True               1.0                                1.00
   5       127        True 1000.0    45.82          20480        20480           40         40          True               1.0                                1.00
   6       127        True 1000.0    41.59          20480        20480           40         40          True               1.0                                1.00
   7       127        True 1000.0    43.07          20480        20480           40         40          True               1.0                                1.00
   8       127        True 1000.0    43.59          20480        20480           40         40          True               1.0                                1.00
   9       127        True 1000.0    54.01          20480        20480           40         40          True               1.0                                1.00
  10       127        True 1000.0    41.61          20480        20480           40         40          True               1.0                               
[... 49 more lines not kept]
```

**Agent**

The sub-02 finding is confirmed. With the labels in `events.tsv`, its decoding stays at chance (0.26). With the authors' own rows it reaches 0.35. Reading all the claim outputs now.

**Agent calls Bash**

```bash
sed -n '/Bayes factor code/,$p' $TMPDIR/w/nb/a2.out | sed -n '1,215p' | cut -c1-330
```

```
Bayes factor code against the values documented for BayesFactor::ttestBF (sleep data): 17.2589 and 0.100825
[17.2588] [0.100825]

Participants' own peak at 6.67 Hz, accuracy and time (ms), as recorded:
      orientation spatial frequency        colour      contrast
sub                                                            
1    0.288 at 112      0.474 at 116  0.401 at 112   0.434 at 96
2    0.270 at 168      0.351 at 100  0.355 at 116  0.333 at 104
3    0.273 at 176      0.415 at 128  0.338 at 120   0.361 at 96
4    0.266 at 516      0.416 at 104  0.310 at 104  0.344 at 116
5    0.263 at 180      0.396 at 104  0.326 at 108   0.325 at 96
6    0.268 at 164      0.377 at 108  0.371 at 100   0.336 at 92
7    0.269 at 252      0.377 at 104  0.321 at 116   0.311 at 92
8    0.259 at 188      0.391 at 112  0.350 at 116  0.379 at 100
9    0.266 at 100      0.347 at 104  0.303 at 120  0.316 at 100
10    0.259 at 88      0.349 at 168  0.366 at 112   0.336 at 96
11   0.292 at 108      0.379 at 104  0.369 at 108   0.379 at 96
12   0.268 at 124      0.362 at 120  0.361 at 112  0.341 at 100
13   0.275 at 116      0.438 at 112  0.353 at 104   0.358 at 92
14   0.268 at 116      0.401 at 108  0.358 at 116   0.362 at 92
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/Bayes factor code/,$p' $TMPDIR/w/nb/a2.out | sed -n '216,520p' | cut -c1-420; cat > $TMPDIR/w/v0.py <<'E'
import sys; sys.path.insert(0,'entries/grootswagers-2024')
import features_eeg as fe
a,b=fe.list_files('1.0.0'),fe.list_files('1.0.1')
print('1.0.0 vs 1.0.1: added',sorted(set(b)-set(a))[:5],'removed',sorted(set(a)-set(b))[:5],'changed',[k for k in a if k in b and a[k]['id']!=b[k]['id']])
E
$TMPDIR/w/ve/bin/python $TMPDIR/w/v0.py
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1c43d12-ac10-4892-9102-6e31c07b6365/tool-results/b1zvkfd83.txt

Preview (first 2KB):
recorded  6.67 Hz  contrast           first 0.3496 at 96 ms | second 0.3011 at 168 ms | lowest between 0.2764 | pattern: True
recorded  6.67 Hz  features with the pattern: 4 of 4
recorded  20 Hz    orientation        first 0.2627 at 120 ms | second 0.2558 at 156 ms | lowest between 0.2536 | pattern: True
recorded  20 Hz    spatial frequency  first 0.3484 at 112 ms | second 0.2946 at 160 ms | lowest between 0.2801 | pattern: True
recorded  20 Hz    colour             first 0.3211 at 112 ms | second 0.2804 at 176 ms | lowest between 0.2707 | pattern: True
recorded  20 Hz    contrast           first 0.3139 at 96 ms | second 0.2798 at 148 ms | lowest between 0.2692 | pattern: True
recorded  20 Hz    features with the pattern: 4 of 4
deposited 6.67 Hz  orientation        first 0.2653 at 124 ms | second 0.2625 at 168 ms | lowest between 0.2557 | pattern: True
deposited 6.67 Hz  spatial frequency  first 0.3820 at 112 ms | second 0.3453 at 172 ms | lowest between 0.2904 | pattern: True
deposited 6.67 Hz  colour             first 0.3432 at 112 ms | second 0.2895 at 164 ms | lowest between 0.2838 | pattern: True
deposited 6.67 Hz  contrast           first 0.3499 at 96 ms | second 0.3017 at 168 ms | lowest between 0.2766 | pattern: True
deposited 6.67 Hz  features with the pattern: 4 of 4
deposited 20 Hz    orientation        first 0.2626 at 120 ms | second 0.2559 at 156 ms | lowest between 0.2534 | pattern: True
deposited 20 Hz    spatial frequency  first 0.3486 at 112 ms | second 0.2944 at 160 ms | lowest between 0.2802 | pattern: True
deposited 20 Hz    colour             first 0.3216 at 112 ms | second 0.2811 at 176 ms | lowest between 0.2709 | pattern: True
deposited 20 Hz    contrast           first 0.3144 at 100 ms | second 0.2798 at 152 ms
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1c43d12-ac10-4892-9102-6e31c07b6365/tool-results/b1zvkfd83.txt; sed -n '19,150p' $F | cut -c1-560 | head -c 24000
```

```
####  from matplotlib.colors import LinearSegmentedColor
orientation        accuracy minus chance -0.0069 to 0.0159; colour limits -0.03 to 0.03, points beyond: 0 of 30625
spatial frequency  accuracy minus chance -0.0555 to 0.1310; colour limits -0.12 to 0.12, points beyond: 14 of 30625
colour             accuracy minus chance -0.0325 to 0.0937; colour limits -0.12 to 0.12, points beyond: 0 of 30625
contrast           accuracy minus chance -0.0452 to 0.0996; colour limits -0.12 to 0.12, points beyond: 0 of 30625

####  ['claim:fig2b-two-stages']

recorded, one sequence left out
          feature  train  test   mean           BF expected   (a)  points BF > 10 on that side  of  participants on that side  (b)
      orientation      1     1 0.2581 1.835777e+02    above  True                           64 100                         13 True
      orientation      1     2 0.2484 4.510000e-01    below False                           15 110                          9 True
      orientation      2     1 0.2475 1.276000e+00    below False                           26 110                         12 True
      orientation      2     2 0.2572 1.227126e+03    above  True                          107 121                         15 True
spatial frequency      1     1 0.3433 6.219226e+06    above  True                          100 100                         16 True
spatial frequency      1     2 0.2211 5.222284e+05    below  True                          110 110                         16 True
spatial frequency      2     1 0.2087 6.366706e+06    below  True                          110 110                         16 True
spatial frequency      2     2 0.3215 8.136683e+04    above  True                          121 121                         16 True
           colour      1     1 0.3026 1.315426e+07    above  True                           94 100                         16 True
           colour      1     2 0.2436 8.178800e+00    below False                           23 110       
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1c43d12-ac10-4892-9102-6e31c07b6365/tool-results/b1zvkfd83.txt; sed -n '19,400p' $F | cut -c1-560 | tail -c +24001
```

```
84.0) 172.0  (92.0, 176.0)         0.5141              50                     0                      0
6.67 Hz            SF x colour   80.0   (80.0, 80.0) 120.0 (120.0, 124.0)         0.5349              45                     0                      0
6.67 Hz orientation x contrast    NaN     (nan, nan) 100.0  (96.0, 116.0)         0.5018               0                     0                    120
6.67 Hz   orientation x colour    NaN  (92.0, 156.0) 168.0 (168.0, 168.0)         0.5032               2                     0                    118
6.67 Hz       orientation x SF  104.0 (104.0, 124.0) 136.0 (136.0, 184.0)         0.5051              27                     0                      0
  20 Hz      colour x contrast   96.0   (96.0, 96.0) 100.0 (100.0, 100.0)         0.5103              18                     0                      0
  20 Hz          SF x contrast   88.0   (88.0, 88.0) 104.0 (104.0, 104.0)         0.5142              25                     0                      0
  20 Hz            SF x colour   88.0  (84.0, 100.0) 124.0 (124.0, 124.0)         0.5321              30                     0                      0
  20 Hz orientation x contrast  128.0  (88.0, 168.0) 116.0 (116.0, 328.0)         0.5034              15                     0                     42
  20 Hz   orientation x colour    NaN     (nan, nan) 108.0 (108.0, 108.0)         0.5019               0                     0                    120
  20 Hz       orientation x SF  104.0  (96.0, 120.0) 112.0 (112.0, 124.0)         0.5038               6                     0                     75

####  ['claim:fig5b-conjunctions-reliable']
recorded  colour x contrast    onset 88 ms | points BF > 10: 38 | highest BF 8.69e+03 | highest mean 0.5101 | participants above 0.5 on average from 80 to 200 ms: 14 of 16
recorded  SF x contrast        onset 84 ms | points BF > 10: 49 | highest BF 6.39e+04 | highest mean 0.5142 | participants above 0.5 on average from 80 to 200 ms: 16 of 16
recorded
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
A=$TMPDIR/w/nb/a2.out; sed -n "/claim:fig4-orientation-above/,/claim:fig5b-conjunctions-reliable/p" $A | cut -c1-400 | grep -v "^deposited 20\|^recorded: *$" | head -75; sed -n "/claim:fig5b-onset-progression/,\$p" $A | cut -c1-400; grep "of the eight" $A
```

```
####  ['claim:fig4-orientation-above-chance']

recorded: (a) mean above 0.25 in 12 of 12 | (b) BF > 10 in 9 of 12
             subset   mean        BF  participants above
spatial frequency 1 0.2592    2.1562                  10
spatial frequency 2 0.2631   61.7123                  15
spatial frequency 3 0.2662 1708.2892                  15
spatial frequency 4 0.2573  181.9138                  14
           colour 1 0.2606   68.3190                  12
           colour 2 0.2610 1121.1879                  14
           colour 3 0.2594  229.6631                  13
           colour 4 0.2613  273.1936                  13
         contrast 1 0.2611  118.5217                  14
         contrast 2 0.2584    3.1818                  11
         contrast 3 0.2586   10.0214                  13
         contrast 4 0.2558    7.6866                  11

deposited: (a) mean above 0.25 in 12 of 12 | (b) BF > 10 in 9 of 12
             subset   mean        BF  participants above
spatial frequency 1 0.2595    2.6215                  10
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; ls *.png; ../ve/bin/python - <<'E'
import matplotlib.image as m, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f,a=plt.subplots(3,2,figsize=(20,20))
for i,x in enumerate(a.ravel()):
    x.axis('off')
    if i<5: x.imshow(m.imread(f'a{i+1}.png'))
f.tight_layout(); f.savefig('all.png',dpi=65)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/all.png"
}
```

```
a1.png
a2.png
a3.png
a4.png
a5.png
Shell cwd was reset to
```

Result: no output.

**Agent**

All 27 decoding claims reproduce, and the figures read well. Next, the second notebook (behaviour and representational similarity).

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb/b.py <<'EOF'
#%% md
@@HEADER_B@@
#%% code
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

import features_eeg as fe
from features_eeg import FEATURES, NAMES, RATES, SUBJECTS, TIMES

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
warnings.filterwarnings("ignore", message=".*prange or pndindex.*")
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#c2c2c2",
                     "xtick.color": "#666666", "ytick.color": "#666666", "axes.labelcolor": "#666666",
                     "legend.frameon": False, "font.size": 9})

started = time.time()
files = fe.list_files()
print(f"{fe.DATASET} snapshot {fe.VERSION}: {len(files)} files. Files read, with their checksums:")
for name, f in files.items():
    if name.startswith("sub-") and not (name.startswith("sub-02") and name.endswith("events.tsv")) or name.endswith("sub-02_task-rsvp_cosmomvpa.mat"):
        print(f"{f['size']:>11}  {name:60s} {f['id']}")
#%% md
## Data check
#%% code sanity
levels = fe.stimulus_levels(fe.load_events(files, 1))
print("stimuli:", len(levels), "| combinations of levels:", len(np.unique(levels, axis=0)), "| levels:", {NAMES[f]: np.unique(levels[:, k]).tolist() for k, f in enumerate(FEATURES)})

T = fe.load_triplets()
per = T.groupby("participant").size()
print(f"\ntriplet trials: {len(T)} from {T.participant.nunique()} participants, {per.min()} to {per.max()} each")
print("choices:", T.choice.astype(int).value_counts().sort_index().to_dict(), "| trials with a repeated stimulus:",
      int(((T.stim0 == T.stim1) | (T.stim0 == T.stim2) | (T.stim1 == T.stim2)).sum()))
# The behavioural files name a stimulus by number and levels; the EEG event tables give levels by stimulus number.
used = pd.unique(T[["stim0", "stim1", "stim2"]].values.ravel())
part = pd.Series(used).str.extract(r"stim(\d+)_ori(\d)_sf(\d)_color(\d)_contrast(\d)").astype(int).values
print(f"stimuli in the behavioural files: {len(part)}; levels equal to those of the EEG event tables: {(levels[part[:, 0]] == part[:, 1:]).all(1).sum()}")
behaviour, together = fe.behaviour_dissimilarity(T)
b, n = fe.lower_triangle(behaviour), fe.lower_triangle(together)
print(f"pairs: {len(b)}; trials per pair {n.min():.0f} to {n.max():.0f}, median {np.median(n):.0f}; dissimilarity {b.min():.2f} to {b.max():.2f}, mean {b.mean():.3f}")
#%% md
The behavioural files hold the 530 participants and 500 trials each that the paper gives, and their stimulus
numbers carry the same feature levels as the EEG event tables, so the two can be joined by stimulus number.

## Feature models and behaviour (Figure 6A and B)

### Claim methods-models-orthogonal

> The four feature models are orthogonal, with r = -.008 (p = .171) between orientation and each other model and
> r = -.007 (p = .189) between the others.
#%% code claim:methods-models-orthogonal
models = {f: fe.lower_triangle(m) for f, m in fe.feature_models(levels).items()}
print("model values:", {NAMES[f]: np.unique(m).tolist() for f, m in models.items()}, "| pairs", len(models["ori"]))
for i, f in enumerate(FEATURES):
    for g in FEATURES[i + 1:]:
        r, p = spearmanr(models[f], models[g])
        paper, tol = (-0.008, 0.0008) if f == "ori" else (-0.007, 0.0007)
        print(f"{NAMES[f]:18s} {NAMES[g]:18s} r = {r:.5f} p = {p:.3f} | paper {paper} | within 10%: {abs(r - paper) <= tol} | p < 0.05: {p < 0.05}")
#%% md
@@methods-models-orthogonal@@
#%% md
### Claim fig6b-behaviour-feature-models

> Perceptual dissimilarity correlates with the models of all four features, strongly for spatial frequency
> (r = .567) and colour (r = .497), and less for contrast (r = .118) and orientation (r = .054).

The data of this claim are in the paper's code repository, not in the OpenNeuro dataset.
#%% code claim:fig6b-behaviour-feature-models
PAPER_R = {"sf": 0.567, "color": 0.497, "contrast": 0.118, "ori": 0.054}
for f, paper in PAPER_R.items():
    r, p = spearmanr(b, models[f])
    print(f"{NAMES[f]:18s} r = {r:.4f}, p = {p:.2g} | paper {paper} | within 10%: {abs(r - paper) <= 0.1 * paper}")
half = [fe.lower_triangle(fe.behaviour_dissimilarity(T[T.participant % 2 == k])[0]) for k in (0, 1)]
print("in the odd and the even participants alone:", {NAMES[f]: [round(float(spearmanr(h, models[f], nan_policy="omit")[0]), 3) for h in half] for f in PAPER_R})
#%% md
@@fig6b-behaviour-feature-models@@
#%% md
## Neural dissimilarity and behaviour (Figure 6D, Table 1)

All 32640 pairs of stimuli are decoded at each time point, for each participant and rate, and the accuracies are
correlated with the behavioural dissimilarity. `recorded` is the main analysis, with the data as recorded;
`deposited` has the average reference of the authors' deposited epochs for sub-07 to sub-16 (see
`reproduce_decoding.ipynb`, cell `finding-derivative-reference`).
#%% code sanity
vectors = [models[f] for f in FEATURES] + [b]
D = {"recorded": {}, "deposited": {}}
for s, ev, cont, n_raw in fe.recordings(files):
    t0 = time.time()
    D["recorded"][s] = fe.analyse_similarity(cont, ev, vectors)
    D["deposited"][s] = fe.analyse_similarity(fe.average_reference(cont), ev, vectors) if s in fe.AVERAGE_REFERENCED else D["recorded"][s]
    x = D["recorded"][s]
    print(f"sub-{s:02d} sequences with an even and an odd number " + ", ".join(f"{r}: {v['halves'].tolist()}" for r, v in x.items()) +
          " | highest mean pairwise accuracy " + ", ".join(f"{v['mean'].max():.3f} at {TIMES[v['mean'].argmax()]} ms" for v in x.values()) + f" | {time.time() - t0:.0f} s")
    del cont
#%% md
The folds are the odd and even sequence numbers, as in run_make_rdm.m. Within one rate they are not always of
equal size, as the counts above show; the two directions of the test are averaged with equal weight, as the code
does.
#%% code
Q = {ref: {r: fe.timing(np.array([D[ref][s][r]["r"][4] for s in SUBJECTS]), 0) for r in RATES} for ref in D}
fig, ax = plt.subplots(2, 2, figsize=(10, 5), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
for i, r in enumerate(RATES):
    x = np.array([D["recorded"][s][r]["r"][4] for s in SUBJECTS])
    ax[0, i].plot(TIMES, x.T, color="#c2c2c2", lw=0.7)
    ax[0, i].plot(TIMES, x.mean(0), color="#257de0", lw=2)
    ax[0, i].set(title=f"{r} (grey: participants)", ylim=(-0.06, 0.34))
    ax[1, i].plot(TIMES, np.log10(Q["recorded"][r]["bf"]), color="#257de0", lw=1.5)
    ax[1, i].axhline(1, color="#666666", lw=1, ls=":")
    ax[1, i].set(ylim=(-5, 10), xlabel="time from onset (ms)")
    lb = np.log10(Q["recorded"][r]["bf"])
    print(f"{r}: participants' correlations {x.min():.3f} to {x.max():.3f}; log10 BF {lb.min():.2f} to {lb.max():.2f}; points outside the axes "
          f"{((x < -0.06) | (x > 0.34)).sum()} and {((lb < -5) | (lb > 10)).sum()}")
ax[0, 0].set_ylabel("Spearman r with behaviour")
ax[1, 0].set_ylabel("log10 BF (dotted: 10)")
fig.tight_layout()
plt.show()
#%% md
### Claim fig6d-neural-behaviour-timing

> Neural dissimilarity correlates with perceptual dissimilarity from very early stages, with onset at 80 ms and peak
> at 108 ms at 6.67 Hz, and the same trend at 20 Hz (84 and 112 ms).
#%% code claim:fig6d-neural-behaviour-timing
PAPER_T = {("6.67 Hz", "onset"): 80, ("20 Hz", "onset"): 84, ("6.67 Hz", "peak"): 108, ("20 Hz", "peak"): 112}
for ref in Q:
    for (r, what), v in PAPER_T.items():
        q = Q[ref][r]
        print(f"{ref:9s} {r:8s} {what:5s} paper {v} | here {q[what]:.0f} ms | within 4 ms: {abs(q[what] - v) <= 4} | interval {q[what + '_ci']}, central 95% {q[what + '_ci_95']}")
    print(f"{ref:9s} highest mean correlation: " + ", ".join(f"{r} {Q[ref][r]['mean'].max():.3f}" for r in RATES))
x = {r: np.array([D["recorded"][s][r]["r"][4] for s in SUBJECTS]) for r in RATES}
print("\neach participant's highest correlation and its time:")
print(pd.DataFrame({r: [f"{v.max():.3f} at {TIMES[v.argmax()]}" for v in x[r]] for r in RATES}, index=pd.Index(SUBJECTS, name="sub")).T.to_string())
#%% md
@@fig6d-neural-behaviour-timing@@
#%% md
### Claim fig6d-neural-behaviour-sustained

> The correlation between neural and perceptual dissimilarity remains for hundreds of milliseconds.
#%% code claim:fig6d-neural-behaviour-sustained
for ref in Q:
    for r in RATES:
        q = Q[ref][r]
        end = TIMES[fe.last_run_end(q["bf"])]
        inside = (TIMES >= q["onset"]) & (TIMES <= end)
        print(f"{ref:9s} {r:8s} onset {q['onset']:.0f} ms, last run of three points with BF > 10 ends at {end} ms: duration {end - q['onset']:.0f} ms, at least 200 ms: {bool(end - q['onset'] >= 200)} | "
              f"share of the points between with BF > 10: {(q['bf'][inside] > 10).mean():.2f} | points with BF > 10 after 0 ms: {(q['bf'][TIMES > 0] > 10).sum()}")
#%% md
@@fig6d-neural-behaviour-sustained@@
#%% code
print(f"notebook time: {(time.time() - started) / 60:.1f} min")
#%% md
@@SUMMARY_B@@
EOF
$TMPDIR/w/ve/bin/python $TMPDIR/w/nb/dev.py b.py 2>&1 | grep -v "eeg/sub-\|####" | cut -c1-350; date -u
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json')); o=d['properties']['outcomes']['items']['properties']; print(list(o)); print(d['required'])
print(list(json.load(open('schemas/entry.schema.json'))['properties']))
E
sed -n '/^inputs:/,/^outcomes:/p' attempts/fouke-2025-01.yaml | head -5; cat transcripts/README.md 2>/dev/null | head -5
```

```
import warnings

import matplotlib.pyp
ds004357 snapshot 1.0.1: 100 files. Files read, with their checksums:
 1577645799  derivatives/cosmomvpa/sub-02_task-rsvp_cosmomvpa.mat         SHA256E-s1577645799--0d2d393f691ea545f5dabf6bf19f8e00abf77a82f3dc4eed2e05f4048274e2e3.mat

stimuli: 256 | combinations of levels: 256 | levels: {'orientation': [0, 1, 2, 3], 'spatial frequency': [0, 1, 2, 3], 'colour': [0, 1, 2, 3], 'contrast': [0, 1, 2, 3]}

triplet trials: 265000 from 530 participants, 500 to 500 each
choices: {0: 94895, 1: 77862, 2: 92243} | trials with a repeated stimulus: 0
stimuli in the behavioural files: 256; levels equal to those of the EEG event tables: 256
pairs: 32640; trials per pair 7 to 50, median 24; dissimilarity 0.00 to 1.00, mean 0.667

model values: {'orientation': [0, 1, 2], 'spatial frequency': [0, 1, 2, 3], 'colour': [0, 1, 2, 3], 'contrast': [0, 1, 2, 3]} | pairs 32640
orientation        spatial frequency  r = -0.00757 p = 0.171 | paper -0.008 | within 10%: True | p < 0.05: False
orientation        colour             r = -0.00757 p = 0.171 | paper -0.008 | within 10%: True | p < 0.05: False
orientation        contrast           r = -0.00757 p = 0.171 | paper -0.008 | within 10%: True | p < 0.05: False
spatial frequency  colour             r = -0.00727 p = 0.189 | paper -0.007 | within 10%: True | p < 0.05: False
spatial frequency  contrast           r = -0.00727 p = 0.189 | paper -0.007 | within 10%: True | p < 0.05: False
colour             contrast           r = -0.00727 p = 0.189 | paper -0.007 | within 10%: True | p < 0.05: False
[... 50 more lines not kept]
```

```
['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
['schema_version', 'name', 'type', 'title', 'description', 'license', 'python', 'notebooks', 'helpers', 'related']
inputs:
- what: Names of the stimulus codes (the conversion of stimulus names to codes, its printed list of
    codes, and its own labels for codes 9 to 13), the trial processing parameters, the spatial
    scale of 10 pixels per mm, the per-stimulus medians it printed, used as reference values
    for the link claim, and the DC pairs its printed Tukey test for Figure 1D finds significant,
# Transcripts of agent runs

One folder per dandiset. Each run of an agent on an attempt (the author, each
verification round, each revision) leaves its transcript, `<role>.md`, and its
final report, `<role>-report.md`. The roles and their order are in
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t6.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/grootswagers-2024')
import numpy as np, pandas as pd
from features_eeg import *
from scipy.stats import rankdata
W=os.environ['TMPDIR']+'/w'; cont=np.load(W+'/cont7.npy'); files=list_files(); ev=load_events(files,7); lev=stimulus_levels(ev)
t=time.time(); X,seqs=epochs(cont,ev,.15); print('epochs (compile)',time.time()-t); t=time.time(); X,seqs=epochs(cont,ev,.15); print('epochs',time.time()-t)
h=(seqs%2).astype(np.int64); pairwise(X[:1],h); print(nb.get_num_threads())
for sl in (slice(50,54),slice(0,16),slice(0,48)):
    t=time.time(); d=pairwise(X[sl],h); e=time.time()-t; print(sl,'pairwise %.1f per rec %.0f'%(e,e*175/len(X[sl])))
t=time.time(); q=rankdata(d,axis=1); print('rank per rec',(time.time()-t)*175/48)
cells,combos=conjunction_design(lev); decode_conjunctions(X[:1],cells,combos)
t=time.time(); decode_conjunctions(X[60:76],cells,combos); print('conj per rec',(time.time()-t)*175/16)
E
$TMPDIR/w/ve/bin/python $TMPDIR/w/t6.py; uptime; date -u
```

```
epochs (compile) 2.9248270988464355
epochs 0.23233652114868164
4
slice(50, 54, None) pairwise 0.4 per rec 18
slice(0, 16, None) pairwise 1.7 per rec 19
slice(0, 48, None) pairwise 5.0 per rec 18
rank per rec 0.37531542281309765
conj per rec 17.138659954071045
 15:19:39 up  2:54,  0 users,  load average: 3.48, 6.01, 6.53
Tue Dec 29 15:19:39 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p='entries/grootswagers-2024/features_eeg.py'; s=open(p).read()
s=s.replace("from scipy.special import gammaln\n","from threadpoolctl import threadpool_limits\n")
s=s.replace('DATASET, VERSION = "ds004357"','threadpool_limits(1, user_api="blas")     # also when scipy was imported before this module\n\nDATASET, VERSION = "ds004357"',1)
open(p,'w').write(s)
W=os.environ['TMPDIR']+'/w/nb/'
a=open(W+'a.py').read()
a=a.replace("ax[1, i].set(ylim=(-4, 12)","ax[1, i].set(ylim=(-5, 12)").replace("((b < -4) | (b > 12))","((b < -5) | (b > 12))")
a=a.replace("        k = SUBJECTS and [sum(","        k = [int(sum(").replace("for s in SUBJECTS) for j in (1, 2, 3)]\n        print(f\"{ref:9s} {r:8s} peak accuracy","for s in SUBJECTS)) for j in (1, 2, 3)]\n        print(f\"{ref:9s} {r:8s} peak accuracy")
a=a.replace('dict(zip(FEATURES, acc[0].max(1).round(3))))','dict(zip(FEATURES, acc[0].max(1).round(3).tolist())))')
a=a.replace("(round(min(v), 2), round(float(np.median(v)), 2))","(round(float(min(v)), 2), round(float(np.median(v)), 2))").replace("(round(min(v.min() for","(round(float(min(v.min() for").replace("for (g, _), v in allx.items() if g == f), 4), round(max(v.max()","for (g, _), v in allx.items() if g == f)), 4), round(float(max(v.max()").replace("if g == f), 4)) for f in FEATURES})","if g == f)), 4)) for f in FEATURES})")
a=a.replace('''print("\\nFiles read, with''','''older = fe.list_files("1.0.0")
print("files that differ from snapshot 1.0.0, the only other one:", [n for n in files if n not in older or older[n]["id"] != files[n]["id"]],
      "| removed:", [n for n in older if n not in files])
print("\\nFiles read, with''')
a=a.replace('''# The correlations are filled in from the main loop below, which has each recording in memory.
''','''# Here for sub-07; the table under "Analysis of every recording" gives both correlations for all 16.
''')
open(W+'a.py','w').write(a)
b=open(W+'b.py').read(); b=b.replace("ylim=(-5, 10)","ylim=(-5, 12)").replace("(lb > 10)","(lb > 12)"); open(W+'b.py','w').write(b)
E
cat > entries/grootswagers-2024/requirements.in <<'E'
aiohttp
fsspec
h5py
matplotlib
numba
numpy
pandas
requests
scipy
threadpoolctl
E
cat > entries/grootswagers-2024/entry.yaml <<'E'
schema_version: 1
name: grootswagers-2024
type: reproduction
title: Dynamics of visual feature coding in EEG (Grootswagers et al. 2024)
description: Tests the findings of Grootswagers, Robinson, Shatek and Carlson (2024) on OpenNeuro
  ds004357, EEG of 16 people viewing rapid streams of 256 gratings that vary in orientation, spatial
  frequency, colour and contrast. From the raw recordings it repeats the decoding of each feature,
  the time generalisation, the channel searchlight, the interactions and conjunctions of features,
  and the comparison of pairwise decoding with perceptual similarity judgements.
license: Apache-2.0
notebooks:
- path: reproduce_decoding.ipynb
  title: Decoding of features, their interactions and conjunctions (Figures 2 to 5, Table 1)
  runtime_minutes: 35
- path: reproduce_similarity.ipynb
  title: Feature models, behaviour and neural dissimilarity (Figure 6, Table 1)
  runtime_minutes: 25
helpers:
- features_eeg.py
related:
- id: openneuro:ds004357/1.0.1
  relation: uses_data
- id: doi:10.1371/journal.pcbi.1011760
  relation: reproduces
E
cat > $TMPDIR/w/nb/text.md <<'E'
@@HEADER_A
# Reproducing Grootswagers et al. (2024) from ds004357: decoding

**Paper.** Grootswagers T, Robinson AK, Shatek SM, Carlson TA (2024). Mapping the dynamics of visual feature
coding: Insights into perception and integration. *PLoS Computational Biology* 20(1): e1011760.
[doi:10.1371/journal.pcbi.1011760](https://doi.org/10.1371/journal.pcbi.1011760). The claims file was written
from the version of record (main text, Methods, Table 1, legends) and the paper's code,
[Tijl/features-eeg](https://github.com/Tijl/features-eeg) at commit `dfc05dc`.

**Dataset.** [OpenNeuro ds004357](https://openneuro.org/datasets/ds004357/versions/1.0.1), snapshot 1.0.1,
doi:10.18112/openneuro.ds004357.v1.0.1. The paper names the dataset and no version. 1.0.1 is the most recent
snapshot; it differs from the only other one, 1.0.0, in three text files that now name the paper (shown below).

**What it holds.** Raw EEG of all 16 participants, 127 channels at 1000 Hz, event tables, and the authors' epochs
(`derivatives/cosmomvpa`). Everything here is computed from the raw recordings. The deposited epochs serve to check
the preprocessing, and give the event rows of sub-02, whose event table is wrong (cell `finding-sub02-events`).

**Method.** As the claims file gives it: 0.1 to 100 Hz, 250 Hz, epochs from -100 to 600 ms, regularised LDA on all
channels with one sequence left out, Bayes factors over participants, onset as the first of three consecutive time
points with BF > 10. `features_eeg.py` says where each parameter comes from. No step draws random numbers.

This notebook tests 27 claims. The other four are in `reproduce_similarity.ipynb`.

| Claims | Data | Status |
|---|---|---|
| fig2a (8 claims), table1-feature-onsets, table1-feature-peaks, disc-prolonged-decoding | dataset | tested here |
| fig2b-two-stages, fig3-individual-subjects | dataset | tested here |
| fig4 (6 claims), s6-interactions-20hz | dataset | tested here |
| fig5b (5 claims), table1-conjunction-onsets, table1-conjunction-peaks, disc-conjunction-shorter | dataset | tested here |
| methods-models-orthogonal | dataset | tested in `reproduce_similarity.ipynb` |
| fig6b-behaviour-feature-models | elsewhere | tested in `reproduce_similarity.ipynb` |
| fig6d-neural-behaviour-timing, fig6d-neural-behaviour-sustained | with inputs | tested in `reproduce_similarity.ipynb` |

No claim is blocked.
@@CHECK
The files agree with the paper on the participants (16, 11 female, 18 to 27 years), the sampling rate, the feature
levels, the two rates and the 2 to 4 targets per sequence. The header has 127 channels, without FCz, which fits 128
electrodes with FCz as the online reference. Spatial frequency is listed as 0.055 to 0.01 without a clear unit;
taken as cycles per pixel, with the paper's 256 pixels over 6.5 degrees, 0.055 is 2.17 cycles per degree.

The spacing of the onset markers equals the listed stimulus onset asynchrony to within 1 ms in 15 recordings, and to
within 27 ms in sub-11. 99.9% of the marker intervals agree with the stimulus computer's own log to 1 ms, so the
event rows used here and the EEG share a clock. For sub-02 the rows are not those of its `events.tsv`: that table
does not belong to the recording, as the next cell shows. sub-02 has 60 whole sequences (29 at 6.67 Hz and 31 at
20 Hz) in place of 80.
@@REFNOTE
The epochs made here from the raw recordings equal the authors' deposited ones for sub-01 to sub-06 (the column "r as
recorded"), which confirms the filters, resampling and event times. For sub-07 to sub-16 they are equal only after
the online reference is added as a channel and the average of 128 channels subtracted ("r average ref."). The paper
and its preprocessing script mention no such step. sub-09 has a channel with a standard deviation of thousands of
microvolts. As in the paper, no channel or trial is left out.
@@fig2a-features-decodable
**Result: reproduced.** All eight combinations of feature and rate have an onset, with highest group Bayes factors
above 1000. Reading (b) holds: spatial frequency, colour and contrast start at 68 to 80 ms, and orientation at 92 and
96 ms, equal to Table 1. Reading (a) does not hold, here or in the paper's own Table 1, as orientation starts after 90 ms.
The deposited referencing gives the same outcome.
@@table1-feature-onsets
**Result: reproduced.** All eight onsets are within tolerance, and seven are equal to Table 1. Spatial frequency at 6.67 Hz
starts at 68 ms and not 72, where the Bayes factor is 10.3, just over the threshold. With the deposited referencing
all eight are also within tolerance.
@@table1-feature-peaks
**Result: reproduced.** All eight peaks are within tolerance, and seven are equal to Table 1. Contrast at 20 Hz peaks at 96 ms
and not 100. With the deposited referencing all eight are equal to Table 1.
@@fig2a-peak-order
**Result: reproduced.** At both rates contrast peaks first (96 ms), then spatial frequency and colour (112 ms), then
orientation (124 and 120 ms). The order holds in all 120 leave-two-out subsets at each rate.
@@fig2a-orientation-weakest
**Result: reproduced.** At both rates orientation has the lowest peak accuracy (0.266 and 0.263, against 0.314 or more for the
others) and the latest onset, and all four features have BF > 10 together at 49 time points at 6.67 Hz and 20 at 20 Hz. The peak
is lower than that of each other feature in all 16 participants.
@@fig2a-onset-overlap
**Result: reproduced.** The intervals of spatial frequency (68 to 72 ms), colour (64 to 80 ms) and contrast (72 to 72 ms) share
72 ms. With percentiles 2.5 and 97.5 they share 68 to 72 ms.
@@fig2a-20hz-later-onset
**Result: reproduced.** Both onsets are 72 ms at 6.67 Hz and 80 ms at 20 Hz. The delay is present in all 120 leave-two-out subsets for
contrast and in 87 for colour, so for colour it depends more on who is included.
@@fig2a-peaks-same-across-rates
**Result: reproduced.** Peak times differ by 4 ms for orientation and by nothing for the other three features.
@@fig2a-higher-accuracy-667
**Result: reproduced.** Accuracy is higher at 6.67 Hz for all four features under both readings. By reading (b) this holds in 16 of 16
participants for spatial frequency and contrast, 14 for colour and 11 for orientation.
@@fig2a-central-occipital
**Result: reproduced.** Under reading (b), all channels with occipital labels, the best channel is in the set for every feature, peak and
rate. Under reading (a), the channels near the midline, it is in the set for 15 of 16; the exception is the second peak of orientation at
20 Hz (O9), where accuracy is 0.257 at most. The most frequent best channels are POO2 and PO4. Neighbours taken on a flat layout and
the deposited referencing give the same counts.
@@fig2a-double-peak
**Result: reproduced.** At 6.67 Hz (reading a) and at both rates (reading b) every feature has a first maximum at 96 to 124 ms, a lower second
one at 148 to 176 ms, and lower accuracy between them. At 20 Hz the second maxima of orientation (156 ms) and contrast (148 ms) are
earlier than the paper's 160 to 200 ms and are inside its range only as the criterion widens it.
@@fig2b-two-stages
**Result: reproduced.** Under reading (b) all four features have above-chance accuracy within both stages and below-chance accuracy from
each stage to the other, each block with points at BF > 10. Under reading (a), a test of the block means, this holds for spatial
frequency and contrast. For colour the block trained on the first stage and tested on the second has a mean below chance with BF 8.2, and for
orientation neither block between the stages passes (BF 0.45 and 1.3). So below-chance generalisation is clear for two or
three features and weak for orientation. Two folds, as in the paper's code, give the same counts.
@@fig3-individual-subjects
**Result: reproduced.** By the legend's rule all 16 participants show spatial frequency, colour and contrast, and 15 show orientation (not sub-08), so
reading (b) holds and reading (a), all 16 for all four, does not. The code's rule gives 14 for orientation. The time
courses of single participants correlate with the mean of the others at a median of 0.88 to 0.93 for the three strong features and
0.60 for orientation. The legend's rule is lenient: it also marks 17% to 46% of the points after 400 ms.
@@disc-prolonged-decoding
**Result: reproduced.** Reading (c) holds for both features at both rates: 93% of the points from 70 to 500 ms at 6.67 Hz, and 88% and 76% of those from 100
to 300 ms at 20 Hz, have BF > 10. Reading (a) fails for contrast at 20 Hz, which ends at 240 ms, and reading (b) for
spatial frequency at 6.67 Hz, whose last single point is at 560 ms. The onsets at 20 Hz are 72 and 80 ms, as in Table 1, and
not about 100 ms.
@@fig4-colour-contrast-by-sf
**Result: reproduced.** Colour decoding falls from 0.392 to 0.293 and contrast decoding from 0.357 to 0.293 from the highest to the lowest
spatial frequency. Every pair marked in the figure has BF > 10, and levels 1 and 2 of contrast do not differ (BF 0.013). Level 4 is
below level 1 in all 16 participants for both features.
@@fig4-sf-contrast-by-colour
**Result: reproduced.** For both features colour levels 3 and 4 have higher accuracy than levels 1 and 2, and all the pairs the figure marks between them have
BF > 10. For contrast, levels 2 and 4 have BF 4.7, which the figure does not mark either. The mean of levels 3 and 4 is
higher in all 16 participants for both features.
@@fig4-sf-by-contrast
**Result: reproduced.** Spatial frequency decoding is highest at contrast 0.9 (0.385) and lowest at 0.3 (0.331). Level 1 differs from level 3 (BF 16) and
level 4 (BF above 10000), and not from level 2 (BF 0.03).
@@fig4-colour-not-by-contrast
**Result: reproduced.** No pair of contrast levels differs in colour decoding at 6.67 Hz: the largest BF is 0.18, and the means differ by 0.007 at most.
At 20 Hz it does vary with contrast (0.318 at level 1 and 0.297 at level 4, BF 54), as the output of s6-interactions-20hz shows. The claim is
about the 6.67 Hz results of Figure 4.
@@fig4-no-orientation-interactions
**Result: reproduced, on an assumption about the reference.** With the data as recorded none of the 36 pairs has BF > 10, with the orientation window at 120 or 124 ms.
The largest is spatial frequency decoding between orientations 2 and 4, BF 6.9, a difference of 0.0095. With the average reference of the deposited
epochs that pair has BF 12.6 (a difference of 0.010), and the claim would not be reproduced. The paper names no
reference but the online one, so the data as recorded are used. The effect is small either way. At 20 Hz, which does not
decide, three of the 36 pairs have BF > 10.
@@fig4-orientation-above-chance
**Result: reproduced.** Under reading (a) the mean is above 0.25 in all 12 subsets (0.256 to 0.266). Under reading (b) the Bayes factor is above 10 in 9 of 12; it is 2.2 for
the highest spatial frequency and 3.2 and 7.7 for contrast levels 2 and 4. The sign is what the bars of Figure 4 show;
the evidence is not strong in every subset.
@@s6-interactions-20hz
**Result: reproduced.** At 20 Hz all five interactions have the direction seen at 6.67 Hz, each with BF > 10 between levels 1 and 4, with the
contrast window at 100 or 96 ms. Not all of the absences carry over: at 20 Hz colour decoding varies with contrast (three pairs with BF > 10), and three
pairs that involve orientation have BF > 10.
@@fig5b-conjunctions-reliable
**Result: reproduced.** All four conjunctions have an onset at 6.67 Hz, at 80 to 104 ms, with highest Bayes factors above 1000. The accuracies are small, from 0.505 to
0.535 at their highest against 0.5. Between 80 and 200 ms the mean is above 0.5 in 14 to 16 of the 16 participants.
@@fig5b-orientation-conjunctions-absent
**Result: reproduced.** Neither conjunction has three consecutive points with BF > 10 at 6.67 Hz. Orientation x contrast has no such point and a highest accuracy of
0.5015. Orientation x colour has two single points (168 and 244 ms) and a highest accuracy of 0.5031. After 90 ms, 9 and 52 of 127 points have a BF between 0.1 and 10.
@@table1-conjunction-onsets
**Result: reproduced.** All nine onsets are equal to Table 1, and the three empty cells have none. With the deposited referencing all
nine are within tolerance, but two differ from the table (88 ms for SF x colour and 104 ms for orientation x SF at 20 Hz).
@@table1-conjunction-peaks
**Result: reproduced.** All twelve peaks are equal to Table 1, among them the eight that decide.
@@fig5b-onset-progression
**Result: reproduced.** The onsets at 6.67 Hz are 80, 84, 88 and 104 ms in the stated order, which 117 of 120 leave-two-out subsets keep. At 20 Hz the order does not
hold (96, 88, 96 and 120 ms), and it does not in Table 1.
@@fig5b-conjunction-onset-later
**Result: reproduced.** At 6.67 Hz the four conjunctions start 16, 12, 8 and 12 ms after the later of their two features. At 20 Hz they start 8 to 24 ms after it.
@@fig5b-sf-colour-peak-later
**Result: reproduced.** SF x colour peaks at 120 ms, 8 ms after spatial frequency and colour (both 112 ms), in all 120 leave-two-out subsets. At 20 Hz the difference is 12 ms.
@@disc-conjunction-shorter
**Result: reproduced.** Under both readings each conjunction is shorter than both of its features, for example 38 time points for colour x contrast against 72 and 103.
At 98% or more of the points at which a conjunction has BF > 10, each of its features has too.
@@SUMMARY_A
## Summary

| Claim | Outcome |
|---|---|
| fig2a-features-decodable | reproduced |
| table1-feature-onsets | reproduced |
| table1-feature-peaks | reproduced |
| fig2a-peak-order | reproduced |
| fig2a-orientation-weakest | reproduced |
| fig2a-onset-overlap | reproduced |
| fig2a-20hz-later-onset | reproduced |
| fig2a-peaks-same-across-rates | reproduced |
| fig2a-higher-accuracy-667 | reproduced |
| fig2a-central-occipital | reproduced |
| fig2a-double-peak | reproduced |
| fig2b-two-stages | reproduced |
| fig3-individual-subjects | reproduced |
| disc-prolonged-decoding | reproduced |
| fig4-colour-contrast-by-sf | reproduced |
| fig4-sf-contrast-by-colour | reproduced |
| fig4-sf-by-contrast | reproduced |
| fig4-colour-not-by-contrast | reproduced |
| fig4-no-orientation-interactions | reproduced, on an assumption about the reference |
| fig4-orientation-above-chance | reproduced |
| s6-interactions-20hz | reproduced |
| fig5b-conjunctions-reliable | reproduced |
| fig5b-orientation-conjunctions-absent | reproduced |
| table1-conjunction-onsets | reproduced |
| table1-conjunction-peaks | reproduced |
| fig5b-onset-progression | reproduced |
| fig5b-conjunction-onset-later | reproduced |
| fig5b-sf-colour-peak-later | reproduced |
| disc-conjunction-shorter | reproduced |

**How the analysis differs from the paper's.** The preprocessing and the classifier are written in Python after
EEGLAB and CoSMoMVPA. The epochs agree with the authors' deposited ones, and the Bayes factors with values documented for
the R package. The data are used as recorded for every participant, while the authors' deposited epochs, which
their decoding scripts read, have an average reference for ten of the sixteen. Both were run. They give the same outcome for every claim
here except fig4-no-orientation-interactions. Searchlight neighbours come from the electrode
directions in the recordings' headers and not from a FieldTrip layout.

**What was found about the dataset.** The event table of sub-02 lists the wrong sequences (cell `finding-sub02-events`): with its
labels nothing can be decoded from that recording. The deposited epochs of sub-07 to sub-16 have an average reference and a second channel
called Cz that nothing documents (cell `finding-derivative-reference`). The EEG sidecar gives 63 channels and a Cz reference
(cell `finding-sidecars`).
@@HEADER_B
# Reproducing Grootswagers et al. (2024) from ds004357: behaviour and neural dissimilarity

**Paper.** Grootswagers T, Robinson AK, Shatek SM, Carlson TA (2024). Mapping the dynamics of visual feature
coding: Insights into perception and integration. *PLoS Computational Biology* 20(1): e1011760.
[doi:10.1371/journal.pcbi.1011760](https://doi.org/10.1371/journal.pcbi.1011760). The claims file was written
from the version of record and the paper's code, [Tijl/features-eeg](https://github.com/Tijl/features-eeg) at commit
`dfc05dc`.

**Dataset.** [OpenNeuro ds004357](https://openneuro.org/datasets/ds004357/versions/1.0.1), snapshot 1.0.1,
doi:10.18112/openneuro.ds004357.v1.0.1, the most recent one; the paper names no version (see the header of
`reproduce_decoding.ipynb`, which also has the checks of the recordings).

**Outside input.** The similarity judgements of the 530 online participants are not in the dataset. They are in the
paper's code repository, `data_online_triplets/`, read at commit `dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c`.

| Claim | Data | Status |
|---|---|---|
| methods-models-orthogonal | dataset | tested here |
| fig6b-behaviour-feature-models | elsewhere (the paper's repository) | tested here |
| fig6d-neural-behaviour-timing | with inputs | tested here |
| fig6d-neural-behaviour-sustained | with inputs | tested here |
| the other 29 claims | dataset | tested in `reproduce_decoding.ipynb` |

No step draws random numbers.
@@methods-models-orthogonal
**Result: reproduced.** The three correlations with the orientation model are -0.0076 (p = .171) and the other three -0.0073 (p = .189), as printed
in the paper.
@@fig6b-behaviour-feature-models
**Result: reproduced.** The correlations are 0.567 for spatial frequency, 0.497 for colour, 0.118 for contrast and 0.054 for orientation, equal to the
paper's to three decimals, all with p < .001. The order is the same in each half of the participants.
@@fig6d-neural-behaviour-timing
**Result: reproduced.** Onsets (80 and 84 ms) and peaks (108 and 112 ms) are equal to Table 1 at both rates, also with the deposited
referencing. The highest mean correlation is 0.216 at 6.67 Hz and 0.144 at 20 Hz, and every participant's own peak is between 104 and 124 ms. The
behavioural side of the correlation comes from the paper's repository, and it gives the paper's own values in fig6b-behaviour-feature-models.
@@fig6d-neural-behaviour-sustained
**Result: reproduced.** At 6.67 Hz, the rate of the 80 ms onset the paper quotes (reading a), the correlation lasts 268 ms, from 80 to 348 ms, with BF > 10 at 94% of
the points between. At 20 Hz it lasts 104 ms, so reading (b), both rates, does not hold.
@@SUMMARY_B
## Summary

| Claim | Data | Outcome |
|---|---|---|
| methods-models-orthogonal | dataset | reproduced |
| fig6b-behaviour-feature-models | elsewhere | reproduced |
| fig6d-neural-behaviour-timing | with inputs | reproduced |
| fig6d-neural-behaviour-sustained | with inputs | reproduced |

**How the analysis differs from the paper's.** The pairwise classifiers are the same regularised LDA, solved in the space
of the trials. The data are used as recorded; the authors' deposited epochs have an average reference for sub-07 to sub-16, and that variant gives the
same onsets, peaks and durations.

**What was found about the dataset.** The dataset does not hold the behavioural judgements; the paper points to its code repository for supplementary
material. The findings about the recordings are in `reproduce_decoding.ipynb`.
E
grep -c "^- id:" claims/grootswagers-2024.yaml; grep "^- id:" claims/grootswagers-2024.yaml | awk '{print $3}' | while read c; do grep -q "claim:$c\$" $TMPDIR/w/nb/a.py $TMPDIR/w/nb/b.py || echo MISSING $c; done
python $TMPDIR/w/nb/build.py; python tools/entry.py lock entries/grootswagers-2024 2>&1 | tail -3; python tools/entry.py check entries/grootswagers-2024 2>&1 | tail -12; date -u; grep -n "max-minutes" tools/entry.py | head -4
```

```
33
entries/grootswagers-2024/reproduce_decoding.ipynb 109 missing []
entries/grootswagers-2024/reproduce_similarity.ipynb 22 missing []
wrote grootswagers-2024/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Tue Dec 29 15:21:24 UTC 2026
29:that takes longer than --max-minutes fails, even if it ran without error.
740:    parser.add_argument("--max-minutes", type=float, default=60,
```

**Agent**

The lock and checks pass. The file holds 33 claims, so I'm correcting the header's count, writing the README (it's part of the entry's hash), and then doing the full clean run.

**Agent calls Bash**

```bash
sed -i 's/This notebook tests 27 claims/This notebook tests 29 claims/; s/| fig2a (8 claims)/| fig2a (9 claims)/' $TMPDIR/w/nb/text.md
cat > entries/grootswagers-2024/README.md <<'E'
# Grootswagers, Robinson, Shatek & Carlson (2024) from ds004357

Tests the findings of [Grootswagers et al. (2024)](https://doi.org/10.1371/journal.pcbi.1011760) on
[OpenNeuro ds004357](https://openneuro.org/datasets/ds004357/versions/1.0.1), snapshot 1.0.1: EEG of 16
people viewing streams of 256 gratings at 6.67 and 20 Hz. Everything is computed from the raw recordings.

| Claims | Outcome |
|---|---|
| Decoding of orientation, spatial frequency, colour and contrast: onsets, peaks, their order, both rates, sensors, double peak, duration, single participants (12) | Reproduced |
| Two stages in the time generalisation | Reproduced; weak for orientation |
| Interactions between features (7) | Reproduced; one of them, no variation with orientation, rests on an assumption about the EEG reference |
| Conjunctions of features: which are decoded, onsets, peaks, order, duration (9) | Reproduced |
| Feature models are orthogonal | Reproduced |
| Behaviour against the feature models (data in the paper's repository) | Reproduced |
| Neural dissimilarity against behaviour: timing and duration (2, with the repository's data) | Reproduced |

Found about the dataset: the event table of sub-02 lists the wrong sequences, so its labels are wrong for
the recording; the deposited epochs of sub-07 to sub-16 have an average reference that nothing documents;
and the EEG sidecar gives a wrong channel count and reference.

Checks made that passed: marker times against the stimulus log, stimulus levels and counts in every
recording, sampling rate, channel names, participants, and the preprocessing against the authors' epochs.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/grootswagers-2024-01.yaml`](../../attempts/grootswagers-2024-01.yaml).

- `reproduce_decoding.ipynb`: Figures 2 to 5 and Table 1.
- `reproduce_similarity.ipynb`: Figure 6 and the behaviour row of Table 1.
- `features_eeg.py`: streaming, preprocessing, classifiers and Bayes factors. Other notebooks on this
  dataset can import it. `load_events` gives the right event rows for sub-02.
E
python $TMPDIR/w/nb/build.py && time python tools/entry.py all entries/grootswagers-2024 2>&1 | tail -30; date -u
```

```
entries/grootswagers-2024/reproduce_decoding.ipynb 109 missing []
entries/grootswagers-2024/reproduce_similarity.ipynb 22 missing []
Installed kernelspec registry-grootswagers-2024 in executed/grootswagers-2024/.venv/share/jupyter/kernels/registry-grootswagers-2024
0 error(s)
pass  reproduce_decoding.ipynb  (2242 s)
pass  reproduce_similarity.ipynb  (1113 s)

real	56m14.305s
user	198m9.281s
sys	5m45.987s
Tue Dec 29 16:17:56 UTC 2026
```

**Agent**

The clean run passed (37 and 19 minutes). Before recording anything, I'm comparing the executed numbers with the ones the conclusions were written from.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ex.py <<'E'
import nbformat,os,re
W=os.environ['TMPDIR']+'/w/nb/'
def grab(nbn):
    o={}
    for c in nbformat.read(f'executed/grootswagers-2024/{nbn}.ipynb',4).cells:
        if c.cell_type=='code':
            t=c.metadata.get('tags') or ['-']; o.setdefault(t[0],'') ; o[t[0]]+=''.join(x.get('text','') for x in c.outputs if x.output_type=='stream')
    return o
def dev(f):
    o={}
    for p in re.split(r'^####  ',open(W+f).read(),flags=re.M)[1:]:
        h,b=p.split('\n',1); m=re.match(r"\['(.*?)'\]",h); o.setdefault(m[1] if m else '-',''); o[m[1] if m else '-']+=b
    return o
E1=grab('reproduce_decoding'); d=dev('a2.out')
n=lambda s:re.sub(r'np\.(float64|int64)\(([^)]*)\)',r'\2',s).split()
for k in E1:
    if k.startswith('claim'): 
        a,b=n(E1[k]),n(d[k]); df=[(x,y) for x,y in zip(a,b) if x!=y]; 
        if df or len(a)!=len(b): print(k,len(a),len(b),df[:6])
print(E1['sanity'][-5200:][:200]); 
for k in ('finding-derivative-reference','finding-sidecars'): print('##',k,E1[k])
s=E1['sanity']; i=s.find('Searchlight neigh'); print(s[i:i+3600])
print([l for l in E1['-'].split('\n') if 'differ from' in l or 'notebook time' in l or 'outside' in l])
E2=grab('reproduce_similarity'); [print('##',k,v[:1500]) for k,v in E2.items() if k.startswith('claim')]
for f in ('reproduce_decoding','reproduce_similarity'):
    print(f,[x.output_type for c in nbformat.read(f'executed/grootswagers-2024/{f}.ipynb',4).cells if c.cell_type=='code' for x in c.outputs if x.output_type=='error' or x.get('name')=='stderr'])
E
$TMPDIR/w/ve/bin/python $TMPDIR/w/ex.py | cut -c1-330
```

```
claim:fig5b-conjunctions-reliable 280 280 [('8.74e+03', '8.69e+03'), ('6.41e+04', '6.39e+04'), ('5.88e+06', '5.89e+06'), ('6.38e+03', '6.45e+03'), ('9.84e+03', '9.77e+03'), ('7.76e+04', '7.73e+04')]
  40          True               1.0                                1.00
  15       127        True 1000.0    44.09          20480        20480           40         40          True               1.0 
## finding-derivative-reference channels in the deposited epochs: {1: 127, 2: 127, 3: 127, 4: 127, 5: 127, 6: 127, 7: 128, 8: 128, 9: 128, 10: 128, 11: 128, 12: 128, 13: 128, 14: 128, 15: 128, 16: 128}
sub-07: channels named more than once: {'Cz'} | last channel: Cz
sub-07, Oz at 100 ms, as recorded        r = 0.906803
sub-07, Oz at 100 ms, average reference  r = 0.999999

## finding-sidecars task-rsvp_eeg.json: EEGChannelCount 63 | EEGReference Cz
recordings: channels [127] | Cz is a recorded channel: True
events.tsv, duration column: [np.int64(16), np.int64(17)] for stimuli of 0.0167 s; BIDS durations are in seconds
events.tsv, first onset 25.576 s, sample 25576 | described in the sidecar: False
channels.tsv or electrodes.tsv files: 0
sourcedata event logs for: ['sub-06', 'sub-07', 'sub-08', 'sub-09', 'sub-10', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-15', 'sub-16']

Searchlight neighbours, e.g. {'Oz': ['POO2', 'POO1', 'OI2h', 'OI1h'], 'Cz': ['CCP1h', 'CCP2h', 'FCC1h', 'FCC2h'], 'O9': ['OI1h', 'POO9h', 'PO9', 'O1']}
Filter orders (high pass, low pass, resampling): (33000, 132, 130)
 sub  epochs 6.67 Hz  epochs 20 Hz  channel SD uV, median          max channel  channels > 200 uV  deposited channels  r as recorded  r average ref.     s
   1           10240         10240              17.100000   109.900002     Fp1                  0                 127       0.999999        0.879925 101.0
   2            7424          7936              19.000000   910.400024   AFF1h                  4                 127       0.999999        0.538678  59.0
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'EOF'
import yaml
A,B="reproduce_decoding.ipynb","reproduce_similarity.ipynb"
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
outs=[]
def o(claim,notes,dev=(),measured=None,nb=A,assumed=False):
    d=dict(claim=claim,outcome="reproduced",notebook=nb,output="claim:"+claim)
    if measured: d["measured"]=measured
    if assumed: d["assumed"]=True
    d["notes"]=notes
    if dev: d["deviations"]=list(dev)
    outs.append(d)
REF=("The paper (Methods, EEG recording and preprocessing) and run_preprocessing.m name no reference but the online one, FCz, so the data "
     "are used as recorded. The authors' deposited epochs, which their decoding scripts read, have an average reference for sub-07 to sub-16; "
     "that variant was run and gives the same outcome.")
SW=("Preprocessing and LDA are written in Python after EEGLAB's defaults and cosmo_classify_lda (regularisation 0.01). The epochs correlate at "
    "0.99999 or more with the authors' deposited ones under the matching reference.")
S2=("sub-02 has 60 whole sequences (29 at 6.67 Hz, 31 at 20 Hz) and not 80. Its event rows come from the authors' deposited epochs, since its "
    "events.tsv lists other sequences.")
base=[SW,REF,S2]
short=["Rests on the timing results of the main analysis, with the same differences (see table1-feature-onsets)."]
o("fig2a-features-decodable","Onsets at 6.67 Hz are 92, 68, 72 and 72 ms and at 20 Hz 96, 72, 80 and 80 ms (orientation, spatial frequency, colour, contrast). Reading (b) holds. Reading (a), every onset below 90 ms, does not, because of orientation, as in the paper's Table 1. The highest group Bayes factor is above 1000 for each of the eight.",base+["The text says below 90 ms and Table 1 gives 92 and 96 ms for orientation; both readings of the criterion are shown."])
o("table1-feature-onsets","All eight onsets are within tolerance and seven equal Table 1. Spatial frequency at 6.67 Hz starts at 68 ms, where BF is 10.3, against 72 in the paper. With the deposited referencing the onsets are 92, 68, 64, 72, 84, 72, 80 and 80 ms, all within tolerance.",base,[92,68,72,72,96,72,80,80])
o("table1-feature-peaks","All eight peaks are within tolerance and seven equal Table 1. Contrast at 20 Hz peaks at 96 ms, against 100 in the paper; with the deposited referencing it peaks at 100 ms and all eight are equal.",base,[124,112,112,96,120,112,112,96])
o("fig2a-peak-order","Contrast 96 ms, spatial frequency and colour 112 ms, orientation 124 ms (6.67 Hz) and 120 ms (20 Hz). The order holds in all 120 leave-two-out subsets at each rate.",short)
o("fig2a-orientation-weakest","Peak accuracy of orientation is 0.266 at 6.67 Hz and 0.263 at 20 Hz, against 0.343 to 0.381 and 0.314 to 0.348 for the others. Its onset is the latest at both rates. All four features have BF > 10 together at 49 and 20 time points. The orientation peak is lower than each other feature's in all 16 participants.",short)
o("fig2a-onset-overlap","Intervals 68 to 72 ms (spatial frequency), 64 to 80 ms (colour) and 72 to 72 ms (contrast) share 72 ms. With percentiles 2.5 and 97.5 they share 68 to 72 ms.",short+["The paper calls the intervals 95% while its code takes the 5th and 95th percentiles; both were run and agree."])
o("fig2a-20hz-later-onset","Colour and contrast start at 72 ms at 6.67 Hz and 80 ms at 20 Hz. The delay is present in 120 of 120 leave-two-out subsets for contrast and 87 for colour.",short)
o("fig2a-peaks-same-across-rates","The peak at 20 Hz differs from that at 6.67 Hz by -4 ms for orientation and 0 ms for the other three.",short)
o("fig2a-higher-accuracy-667","Peak accuracy 0.266, 0.381, 0.343 and 0.350 at 6.67 Hz against 0.263, 0.348, 0.321 and 0.314 at 20 Hz. The mean from 0 ms is also higher at 6.67 Hz for all four, in 11 (orientation), 16, 14 and 16 of 16 participants.",base)
o("fig2a-central-occipital","Under reading (b) the best channel is in the set for all 16 maps (four features, two peaks, two rates). Under reading (a) it is for 15; at the second peak of orientation at 20 Hz it is O9 (accuracy 0.257). At 180 ms, the code's time, 7 of 8 are in set (a) and 8 of 8 in set (b).",base+["The Methods say the nearest 4 neighbouring channels (Stimulus feature decoding) and not from which positions. The electrode directions in the recordings' headers are used, in space and, as a variant, on a flat projection; the code uses a FieldTrip layout. Both give the same counts."])
o("fig2a-double-peak","At 6.67 Hz the maxima are at 124 and 168 ms (orientation), 112 and 172 (spatial frequency), 112 and 164 (colour), 96 and 168 (contrast), the second always lower, with lower accuracy between. At 20 Hz all four show the pattern too, with second maxima at 156, 160, 176 and 148 ms, two of them before 160 ms and inside the range only as the criterion widens it.",base)
o("fig2b-two-stages","Under reading (b) all four features show the whole pattern. Under reading (a) spatial frequency and contrast do. The blocks between the stages have means of 0.248 and 0.248 for orientation (BF 0.45 and 1.3), 0.221 and 0.209 for spatial frequency, 0.244 and 0.232 for colour (BF 8.2 and 440) and 0.236 and 0.223 for contrast. Below-chance generalisation is weak for orientation. Two folds, as in run_decoding_timegen.m, give the same counts.",base+["The Methods imply one sequence left out and the code uses two folds. cosmo_chunkize decides the code's two folds; here they are the odd and even sequences in order of presentation, a standard choice for a variant that agrees with the main result."])
o("fig3-individual-subjects","By the legend's rule all 16 participants show spatial frequency, colour and contrast, and 15 show orientation (not sub-08), so reading (b) holds and (a) does not. By the code's rule 14 show orientation. The legend's rule also marks 17% to 46% of the points after 400 ms. A participant's time course correlates with the mean of the others at a median of 0.60 (orientation) to 0.93 (spatial frequency); the lowest is 0.03, for orientation.",base)
o("disc-prolonged-decoding","Reading (c) holds for both features and rates; the share of points with BF > 10 is 0.93 and 0.93 from 70 to 500 ms at 6.67 Hz and 0.88 and 0.76 from 100 to 300 ms at 20 Hz (spatial frequency, contrast). Reading (a) gives ends at 496, 476, 276 and 240 ms and fails for contrast at 20 Hz. Reading (b) gives 560, 536, 276 and 324 ms and fails for spatial frequency at 6.67 Hz. The 20 Hz onsets are 72 and 80 ms and not about 100.",base)
o("fig4-colour-contrast-by-sf","Colour decoding is 0.392, 0.366, 0.326 and 0.293 and contrast decoding 0.357, 0.357, 0.338 and 0.293 at spatial frequency levels 1 to 4. All pairs marked in Figure 4 have BF > 10 (lowest 136), and levels 1 and 2 of contrast decoding have BF 0.013. Level 4 is below level 1 in 16 of 16 participants for both.",base)
o("fig4-sf-contrast-by-colour","Spatial frequency decoding is 0.321, 0.350, 0.421 and 0.415 and contrast decoding 0.307, 0.326, 0.356 and 0.336 at colour levels 1 to 4. The pairs the criterion names have BF > 10; levels 2 and 4 of contrast decoding have BF 4.7. The mean of levels 3 and 4 is higher in 16 of 16 participants for both.",base)
o("fig4-sf-by-contrast","Spatial frequency decoding is 0.385, 0.382, 0.371 and 0.331 at contrast levels 1 to 4. BF 16 for levels 1 and 3 and above 10000 for 1 and 4. Levels 1 and 2 do not differ (BF 0.03).",base)
o("fig4-colour-not-by-contrast","No pair has BF > 10; the largest is 0.18 and the means differ by 0.007 at most. At 20 Hz, which does not decide, colour decoding does vary with contrast (0.318 to 0.297, three pairs with BF > 10).",base)
o("fig4-no-orientation-interactions","As recorded, none of the 36 pairs has BF > 10, with the orientation window at 120 or 124 ms. The largest is spatial frequency decoding between orientation levels 2 and 4, BF 6.9, difference 0.0095. With the average reference of the deposited epochs (sub-07 to sub-16) that pair has BF 12.6, difference 0.010, and the claim would be not reproduced. At 20 Hz, which does not decide, three pairs have BF > 10. Question for the paper's authors. Which reference did the reported analyses use for sub-07 to sub-16? The Methods say data were online referenced to FCz and name no other; the deposited epochs of those participants have an average reference.",
  [SW,S2,"Assumption. The data are used against the online reference for all participants. The Methods (EEG recording and preprocessing) and run_preprocessing.m name no re-reference, and the results as recorded are at least as close to the paper's Table 1. The average reference found in the deposited epochs of sub-07 to sub-16 is the other reading; it was run and gives the other outcome."],assumed=True)
o("fig4-orientation-above-chance","Reading (a) holds; the mean is above 0.25 in 12 of 12 subsets (0.256 to 0.266). Reading (b) holds in 9 of 12; the others have BF 2.2 (spatial frequency level 1), 3.2 and 7.7 (contrast levels 2 and 4). Between 10 and 15 of 16 participants are above 0.25 in each subset.",base)
o("s6-interactions-20hz","All five interactions have the same direction at 20 Hz and BF > 10 between levels 1 and 4, with the contrast window at 100 or 96 ms. Of the absences reported at 6.67 Hz, colour by contrast is not absent at 20 Hz (three pairs with BF > 10), and three of the 36 pairs with orientation have BF > 10. These do not decide.",base)
o("fig5b-conjunctions-reliable","Onsets at 88 ms (colour x contrast), 84 (SF x contrast), 80 (SF x colour) and 104 (orientation x SF), with 38, 49, 45 and 28 points at BF > 10. The highest mean accuracies are 0.510, 0.514, 0.535 and 0.505. The mean from 80 to 200 ms is above 0.5 in 14, 16, 16 and 14 of 16 participants.",base)
o("fig5b-orientation-conjunctions-absent","Neither conjunction has three consecutive points with BF > 10. Orientation x contrast has no single such point and a highest accuracy of 0.5015. Orientation x colour has two (168 and 244 ms) and 0.5031. After 90 ms, 9 and 52 of 127 points have a BF between 0.1 and 10.",base)
o("table1-conjunction-onsets","All nine onsets equal Table 1 and the three empty cells have none. With the deposited referencing two differ, within tolerance (SF x colour 88 ms and orientation x SF 104 ms at 20 Hz).",base,[88,84,80,104,96,88,96,128,120])
o("table1-conjunction-peaks","All twelve peaks equal Table 1, the eight that decide included. With the deposited referencing colour x contrast at 6.67 Hz peaks at 100 ms, within tolerance.",base,[148,172,120,100,168,136,100,104,124,116,108,112])
o("fig5b-onset-progression","80, 84, 88 and 104 ms at 6.67 Hz, strictly increasing, in 117 of 120 leave-two-out subsets. At 20 Hz (96, 88, 96 and 120 ms) the order does not hold, as in Table 1.",["Rests on table1-conjunction-onsets, with the same differences."])
o("fig5b-conjunction-onset-later","At 6.67 Hz the conjunction starts 16 ms (colour x contrast), 12 (SF x contrast), 8 (SF x colour) and 12 (orientation x SF) after the later of its features. At 20 Hz the differences are 16, 8, 16 and 24 ms.",["Rests on table1-feature-onsets and table1-conjunction-onsets, with the same differences."])
o("fig5b-sf-colour-peak-later","SF x colour peaks at 120 ms and both features at 112 ms, a difference of 8 ms, in 120 of 120 leave-two-out subsets. At 20 Hz the difference is 12 ms.",["Rests on table1-feature-peaks and table1-conjunction-peaks, with the same differences."])
o("disc-conjunction-shorter","Points with BF > 10 (reading a) are 38, 49, 45 and 28 for the conjunctions, against at least 72, 103, 72 and 49 for the shorter of their features. Durations (reading b) are 140, 204, 192 and 120 ms against at least 256, 404, 256 and 172 ms. Both features have BF > 10 at 98% or more of each conjunction's points.",base)
o("methods-models-orthogonal","r = -0.0076 (p = .171) between orientation and each other model and -0.0073 (p = .189) between the others.",(),[-0.0076,-0.0073],nb=B)
o("fig6b-behaviour-feature-models","r = 0.567, 0.497, 0.118 and 0.054, each p < .001, equal to the paper to three decimals. 530 participants with 500 trials each; every pair of stimuli was judged 7 to 50 times. The order is the same in each half of the participants. The data are in the paper's repository, not in the dataset.",(),[0.567,0.497,0.118,0.054],nb=B)
o("fig6d-neural-behaviour-timing","All four times equal Table 1, also with the deposited referencing. The highest mean correlation is 0.216 at 6.67 Hz and 0.144 at 20 Hz. Each participant's own peak is between 104 and 124 ms. The behavioural input gives the paper's own correlations with the feature models (fig6b-behaviour-feature-models), and its stimulus numbers and levels match the dataset's for all 256 stimuli.",base+["Folds are odd and even sequence numbers, as in run_make_rdm.m. Within a rate they are unequal in most participants (down to 11 against 18 sequences in sub-02), and the two directions are averaged with equal weight as in the code."],[80,84,108,112],nb=B)
o("fig6d-neural-behaviour-sustained","At 6.67 Hz the correlation lasts 268 ms (80 to 348 ms), with BF > 10 at 94% of the points between, so reading (a) holds. At 20 Hz it lasts 104 ms, so reading (b), both rates, does not.",base,nb=B)
F=[
dict(kind="metadata_error",severity="critical",versions=["1.0.0","1.0.1"],notebook=A,output="finding-sub02-events",statement="The events.tsv of sub-02 lists the wrong stimuli for its recording. The recording started late and holds sequences 20 to 79 of the experiment, with the last 220 stimuli of the sequence before them, while the table lists sequences 0 to 59. The stimulus rate it gives agrees with the spacing of the onset markers for 55% of its rows. With its labels no feature can be decoded from sub-02 (highest accuracy 0.265, chance 0.25), and with the rows of the authors' deposited epochs for the same recording decoding reaches 0.355. The right rows are in derivatives/cosmomvpa/sub-02_task-rsvp_cosmomvpa.mat (ds.sa), for the last 15360 onset markers. The files are the same in 1.0.0 and 1.0.1."),
dict(kind="metadata_insufficient",severity="major",versions=["1.0.0","1.0.1"],notebook=A,output="finding-derivative-reference",statement="The deposited epochs (derivatives/cosmomvpa) are not referenced alike. Those of sub-01 to sub-06 have the 127 channels as recorded. Those of sub-07 to sub-16 have 128, with the online reference added as a second channel named Cz (Cz is also a recorded electrode) and the average of the 128 subtracted. Nothing in the dataset, the paper or its preprocessing script says so. Oz of sub-07 at 100 ms correlates at 0.907 with the epochs made from the recording as it is and at 0.999999 after the average reference."),
dict(kind="metadata_error",severity="minor",versions=["1.0.0","1.0.1"],notebook=A,output="finding-sidecars",statement="task-rsvp_eeg.json gives 63 EEG channels and a Cz reference. The recordings have 127 channels, Cz is one of them, and the paper names FCz as the online reference. The duration column of the events tables is in milliseconds (16 or 17) where BIDS has seconds, and its sample column is not described. There are no channels.tsv or electrodes.tsv files; the electrode positions are only in the BrainVision headers."),
dict(kind="data_missing",severity="minor",versions=["1.0.0","1.0.1"],notebook=A,output="finding-sidecars",statement="The stimulus logs under sourcedata/eventscsv are there for sub-06 to sub-16 only. The log of sub-02, which would settle its event table, is among the five that are missing."),
dict(kind="data_missing",severity="minor",versions=["1.0.0","1.0.1"],notebook=A,output="finding-sub02-events",statement="sub-02 has 60 whole sequences (29 at 6.67 Hz and 31 at 20 Hz) of the 80 the paper describes for each participant. Neither the paper nor the dataset says so."),
dict(kind="methods_unavailable",statement="Question for the authors. Which EEG reference did the reported analyses use? The Methods and the preprocessing script name the online reference FCz and no re-reference, while the deposited epochs of sub-07 to sub-16, which the decoding scripts read, have an average reference. The choice changes one outcome, whether spatial frequency decoding varies with orientation (largest BF 6.9 as recorded, 12.6 with the average reference)."),
dict(kind="paper_inconsistency",statement="The Results say that all four features are discriminated from below 90 ms, while Table 1 gives orientation onsets of 92 and 96 ms. The Discussion says that decoding at 20 Hz lasts from about 100 ms, while Table 1 gives onsets of 72 and 80 ms for the two features it names."),
dict(kind="code_mismatch",statement="The code differs from the Methods in places. run_decoding_timegen.m uses two folds where the Methods say the same approach as the main decoding, which leaves one of 40 sequences out, and stats_decoding_interactions.m compares the time-resolved accuracy of the interactions with 0.5 where chance is 0.25. No outcome here depends on either."),
]
rec=dict(schema_version=3,id="grootswagers-2024-01",datasets=[dict(archive="openneuro",id="ds004357",version="1.0.1",doi="10.18112/openneuro.ds004357.v1.0.1",relation="primary")],
 paper="doi:10.1371/journal.pcbi.1011760",date="@@DATE",entry="grootswagers-2024",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52519897952")),
 inputs=[dict(what="The odd-one-out judgements of the online experiment (530 participants, 500 trials each), data_online_triplets/jatos_results_20210616150001.txt and jatos_results_20210817095644.txt, from the paper's code repository. Used by fig6b-behaviour-feature-models and the two fig6d claims.",source="https://github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c")],
 outcomes=outs,findings=F)
t=yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True).replace("'@@DATE'","2026-12-29")
open("attempts/grootswagers-2024-01.yaml","w").write(t); print(len(outs),"outcomes")
EOF
$TMPDIR/w/ve/bin/python $TMPDIR/w/rec.py; grep -n '^date\|@@' attempts/grootswagers-2024-01.yaml; ls entries/grootswagers-2024
grep -n "—\|–\|rather" attempts/grootswagers-2024-01.yaml entries/grootswagers-2024/{README.md,entry.yaml,features_eeg.py} $TMPDIR/w/nb/text.md
python tools/entry.py check entries/grootswagers-2024 | tail; python tools/entry.py all entries/grootswagers-2024 2>&1 | tail -4; python tools/entry.py handover entries/grootswagers-2024 | tail -5
grep "rows of events.tsv whose" -r executed/grootswagers-2024/reproduce_decoding.ipynb | head -2; git status --short | head; date -u
```

**Agent calls Bash**

```bash
grep -n "15-40\|res_searchlight.sa.d\|sa.d==\|\.d==\|tidx" $TMPDIR/w/code/code/plot_decoding.m; grep -o "'labels of events.tsv[^\\\\]*" executed/grootswagers-2024/reproduce_decoding.ipynb | head; grep -o "labels of [^\\\\]*" executed/grootswagers-2024/reproduce_decoding.ipynb | head -8
```

```
33 outcomes
11:date: 2026-12-29
README.md
__pycache__
entry.yaml
features_eeg.py
reproduce_decoding.ipynb
reproduce_similarity.ipynb
requirements.in
requirements.lock.txt
error: attempts/grootswagers-2024-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
wrote executed/grootswagers-2024/handover
[... 13 more lines not kept]
```

```
16:res_searchlight.sa.d = 1+ (res_searchlight.sa.soaduration>0.1);
75:        [~,tidx] = max(s.mu);
76:        x = res_searchlight.samples(res_searchlight.sa.targetfeature==t & res_searchlight.sa.d==d,res_searchlight.fa.time==tidx);
93:        cfg.xlim = tv([tidx tidx+1]);
labels of events.tsv       6.67 Hz  highest accuracy {'ori': 0.265, 'sf': 0.26, 'color': 0.26, 'contrast': 0.259}
labels of events.tsv       20 Hz    highest accuracy {'ori': 0.259, 'sf': 0.255, 'color': 0.265, 'contrast': 0.261}
labels of authors' epochs  6.67 Hz  highest accuracy {'ori': 0.27, 'sf': 0.351, 'color': 0.355, 'contrast': 0.333}
labels of authors' epochs  20 Hz    highest accuracy {'ori': 0.262, 'sf': 0.335, 'color': 0.325, 'contrast': 0.306}
labels of {label:16s} {rate:8s} highest accuracy
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
1. **Primary Request and Intent**

I am the **author** of a reproduction attempt in the reproduction registry (repo checked out at ` branch `attempt/grootswagers-2024`). Follow `docs/protocol.md` (version `pilot-20`) exactly: steps 1 to 5 of the Author section, then `python tools/entry.py handover entries/<name>` (step 6). Target: doi:10.1371/journal.pcbi.1011760 on OPENNEURO:ds004357, pinned snapshot 1.0.1 (DOI 10.18112/openneuro.ds004357.v1.0.1), claims in `claims/grootswagers-2024.yaml` (33 claims; must not be changed). Do not verify own work. Provenance fields required: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52519897952"; date 2026-12-29.
Final message = concise report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked to a reader (none); (3) every point where the protocol was unclear/wrong/missing, numbered, each with what I did; (4) runtime and anything that failed.

Time: run started 12:26 UTC, hard stop 17:26 UTC; at 16:41 UTC stop analysing and finish. Last clock reading: 16:17:56 UTC, just after the clean run.

2. **Key Technical Concepts**
- BIDS/BrainVision EEG streamed by HTTP ranges; EEGLAB FIR filters reproduced; CoSMoMVPA LDA (reg 0.01), leave-one-sequence-out; BayesFactor ttestBF with null interval (-Inf,0.5) or (-0.5,0.5); onset = first of 3 consecutive points BF>10; leave-two-out jackknife; RSA pairwise decoding.
- numba kernels, preconditioned conjugate gradients with direct Cholesky fallback, batched Schur solves.
- Two referencings: `recorded` (main) and `deposited` (sub-07 to 16 average-referenced with 128 channels, as in the authors' deposited epochs).
- No random draws anywhere, so no seeds / `seed_sensitive`.

3. **Files and Code Sections** (all created by me unless noted)
- `entries/grootswagers-2024/features_eeg.py` (helper), `entry.yaml` (runtime_minutes 35 and 25; actual 37 and 19), `requirements.in`, `requirements.lock.txt`, `README.md` (already links to `attempts/grootswagers-2024-01.yaml`), `reproduce_decoding.ipynb` (109 cells, 29 claims), `reproduce_similarity.ipynb` (22 cells, 4 claims: methods-models-orthogonal, fig6b-behaviour-feature-models, fig6d-neural-behaviour-timing, fig6d-neural-behaviour-sustained).
- Finding cell tags in `reproduce_decoding.ipynb`: `finding-sub02-events`, `finding-derivative-reference`, `finding-sidecars`. Claim cells are tagged `claim:<id>`.
- Executed copies in `executed/grootswagers-2024/` (git-ignored). **Any edit to entry files invalidates the stamp and needs a new ~56 min run, for which there is no time: do not edit the entry directory.**
- Scratch in `$TMPDIR/w` (`nb/a.py`, `nb/b.py`, `nb/text.md`, `nb/build.py` build the notebooks; `nb/a2.out` dev output; `ex.py` compares executed with dev; venv `ve/bin/python`; authors' code clone at `w/code`).
- **NOT YET WRITTEN: `attempts/grootswagers-2024-01.yaml`.** Format (schema_version 3, see `attempts/fouke-2025-01.yaml`): `id`, `datasets: [{archive: openneuro, id: ds004357, version: "1.0.1", doi: 10.18112/openneuro.ds004357.v1.0.1, relation: primary}]`, `paper: doi:10.1371/journal.pcbi.1011760`, `date`, `entry: grootswagers-2024`, `provenance: {kind: agent, accountable: {name}, agent: {harness, model, protocol}, runner: {platform, url}}`, `inputs: [{what, source}]`, `outcomes`, `findings`. Outcome fields allowed: claim, outcome, blocked_by, notes, notebook, output, measured, deviations, assumed, seed_sensitive, proposed. Finding fields: kind, statement, about, severity, versions, fixed_in, notebook, output. Schema in `schemas/attempt.schema.json`.

**Outcomes: all 33 `reproduced`, none blocked; `assumed: true` on `fig4-no-orientation-interactions` only.** Notes/measured (recorded; order as in the claims' `expected`):
- fig2a-features-decodable: onsets ori/sf/colour/contrast 92, 68, 72, 72 (6.67 Hz), 96, 72, 80, 80 (20 Hz); reading (b) holds, (a) not (orientation above 90 ms, as in Table 1).
- table1-feature-onsets measured [92,68,72,72,96,72,80,80], 8/8 within tolerance (SF 68 vs 72, BF 10.3 at 68 ms); deposited [92,68,64,72,84,72,80,80].
- table1-feature-peaks measured [124,112,112,96,120,112,112,96] 8/8 (contrast 20 Hz 96 vs 100); deposited equals Table 1.
- fig2a-peak-order: holds both rates, 120/120 subsets. fig2a-orientation-weakest: peaks 0.266/0.263 vs at least 0.314; BF>10 for all four at 49 and 20 points; lower in 16/16 participants.
- fig2a-onset-overlap: 68-72, 64-80, 72-72 share 72 ms (2.5/97.5: share 68-72). fig2a-20hz-later-onset: 72 to 80 for both; 87/120 (colour), 120/120 (contrast) subsets. fig2a-peaks-same-across-rates: differences 4,0,0,0 ms.
- fig2a-higher-accuracy-667: both readings, all four features; participants (b) 11, 16, 14, 16 (ori, sf, colour, contrast).
- fig2a-central-occipital: reading (b) 16/16, (a) 15/16 (exception O9, orientation second peak, 20 Hz, 0.257); neighbours from header electrode directions, flat layout variant same counts; 180 ms variant (a) 7/8, (b) 8/8.
- fig2a-double-peak: all four features at both rates; second maxima 148-176 ms. fig2b-two-stages: reading (b) 4/4, reading (a) 2/4 (SF, contrast); colour 1 to 2 BF 8.2, orientation between-stage BF 0.45 and 1.3; two-fold variant same counts.
- fig3-individual-subjects: legend rule 15/16/16/16 (sub-08 lacks orientation), reading (b); code rule orientation 14 (sub-05, sub-08); legend rule marks 17-46% of points after 400 ms.
- disc-prolonged-decoding: reading (c) shares 0.93, 0.93, 0.88, 0.76; (a) fails for contrast 20 Hz (end 240); (b) fails for SF 6.67 Hz (end 560).
- fig4-colour-contrast-by-sf: colour 0.392 to 0.293, contrast 0.357 to 0.293, all marked pairs BF>10, contrast 1-2 BF 0.013, 16/16. fig4-sf-contrast-by-colour: full pattern, contrast 2-4 BF 4.7, 16/16. fig4-sf-by-contrast: means 0.385, 0.382, 0.371, 0.331; BF 1-3 16.3, 1-4 3.2e4, 1-2 0.028.
- fig4-colour-not-by-contrast: largest BF 0.18, largest difference 0.007 (at 20 Hz it does vary, BF 1-4 54). fig4-no-orientation-interactions: 0/36 recorded (largest BF 6.87, SF by orientation 2-4, difference 0.0095; same with 124 ms window); deposited 1/36 (BF 12.6, difference 0.010) would be not reproduced; 3 of 36 at 20 Hz. fig4-orientation-above-chance: (a) 12/12 (0.256-0.266), (b) 9/12 (BF 2.2 SF level 1, 3.2 and 7.7 contrast levels 2 and 4).
- s6-interactions-20hz: all five directions and all BF(1-4)>10, contrast window 100 or 96 ms.
- fig5b-conjunctions-reliable: onsets 88, 84, 80, 104 ms; highest means 0.510, 0.514, 0.535, 0.505; participants 14, 16, 16, 14. fig5b-orientation-conjunctions-absent: ori x contrast 0 points, ori x colour single points 168 and 244 ms; BF 0.1-10 after 90 ms at 9 and 52 of 127 points.
- table1-conjunction-onsets measured [88,84,80,104,96,88,96,128,120] all equal, three empty cells empty (deposited: 88 for SF x colour and 104 for ori x SF at 20 Hz, still within tolerance). table1-conjunction-peaks measured [148,172,120,100,168,136,100,104,124,116,108,112] all equal; 8/8 deciding.
- fig5b-onset-progression: 80,84,88,104, 117/120 subsets; does not hold at 20 Hz (nor in Table 1). fig5b-conjunction-onset-later: +16,+12,+8,+12 ms (colour x contrast, SF x contrast, SF x colour, ori x SF); 20 Hz +16,+8,+16,+24. fig5b-sf-colour-peak-later: +8 ms, 120/120 (20 Hz +12). disc-conjunction-shorter: shorter than both features 4/4 under both readings; maintained at 98%+ of points.
- methods-models-orthogonal measured [-0.00757, -0.00727], p .171/.189. fig6b-behaviour-feature-models measured [0.5671,0.4968,0.1178,0.0539], all p<.001. fig6d timing measured [80,84,108,112]; highest mean r 0.216/0.144; deposited same. fig6d sustained: 268 ms at 6.67 Hz (80-348), 104 ms at 20 Hz; reading (a).

**Deviations to record**: Python reimplementation of EEGLAB/CoSMoMVPA, checked against deposited epochs; sub-02 labels taken from `derivatives/cosmomvpa` because events.tsv is wrong (code drops first sequences, keeps last 60; 29 at 6.67 Hz, 31 at 20 Hz); data used as recorded while authors' deposited epochs (read by run_decoding.m etc.) are average-referenced for sub-07 to 16, both run; searchlight neighbours from header directions, not FieldTrip layout (Methods "nearest 4 neighbouring channels"); two-fold timegen variant uses alternating sequences in order (cosmo_chunkize's own assignment not reproduced); RSA folds = sequencenumber mod 2, unequal sizes within a rate; readings per claim; Methods passages: "EEG recording and preprocessing" ("Data were online referenced to FCz...").

**Inputs**: triplet data `data_online_triplets/` (jatos_results_20210616150001.txt, jatos_results_20210817095644.txt), https://github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c.

**Findings planned**:
 1. metadata_error, critical, versions ["1.0.0","1.0.1"], cell finding-sub02-events: sub-02 events.tsv lists sequences 0-59 (15,324 rows) while the recording holds 20-79 plus 220 trials of the one before (15,580 markers); listed SOA matches 55% of its own rows; accuracy with its labels at most 0.265 vs 0.351/0.355 with rows from the authors' epochs.
 2. metadata_insufficient, major, cell finding-derivative-reference: deposited epochs of sub-07 to 16 have 128 channels (second "Cz") and an average reference, undocumented; sub-01 to 06 as recorded (127). Correlations with my epochs at Oz 0.99999+ in the matching reference.
 3. metadata_error, minor, cell finding-sidecars: EEGChannelCount 63 and EEGReference Cz, vs 127 channels with Cz recorded and paper's FCz.
 4. metadata_insufficient or metadata_error, minor, same cell: event duration in ms (16/17) where BIDS uses seconds, `sample` column undescribed, no channels.tsv/electrodes.tsv.
 5. data_missing, minor, same cell: sourcedata event logs only for sub-06 to 16 (so sub-02's cannot be recovered there).
 6. data_missing, minor, cell finding-sub02-events: sub-02 has 60 whole sequences of 80; paper does not say so.
 7. methods_unavailable (paper): question to the authors: which EEG reference did the analyses use, and why are deposited epochs average-referenced for ten participants; bears on fig4-no-orientation-interactions; results as recorded are closer to Table 1.
 8. paper_inconsistency: Results "<90ms" vs Table 1 orientation 92/96 ms; Discussion's ~100 ms start at 20 Hz vs 72/80; text cites Fig 6C for panel D.
 9. code_mismatch: run_decoding_timegen.m two folds vs Methods' same approach; stats_decoding_interactions.m tests against 0.5, not 0.25; plot_decoding.m indexes searchlight rates in the opposite order.
 Optional observation: some recordings have channels with very large SD (e.g. sub-06 PPO10h 12,154 uV, sub-09 TP9 7,594 uV), nothing excluded, as in the paper.

4. **Errors and fixes**
- User-level pip install blocked by sandbox: used a venv in `$TMPDIR`.
- numba prange disabled by `raise` in loop; BLAS mean recomputed in inner loop; 16-lane loops not vectorised: all fixed.
- Conjugate gradients failed on sub-05, 09, 14: converged folds frozen, unconverged solved directly; retested on those three, within one trial of the float64 reference.
- s8.py first timed out (storage-size call walks file); removed the call.
- `finding-sidecars` regex bug fixed. b.py dev run missed the cache hook and ran in full (41 min; same results).
- scipy imported before the BLAS thread limit caused oversubscription: `threadpool_limits(1)` in the helper.

5. **Problem Solving / checks run and results**
- Bayes factor code vs BayesFactor documentation: 17.2588 (17.2589) and 0.100825: pass.
- LDA routines vs double-precision reference: main, searchlight, interactions exact; 300 pairwise pairs exact; 40 conjunction samples exact; noisy recordings max difference 1 trial in 2560: pass.
- Epochs vs authors' deposited epochs, all 16: r above 0.9999 in the matching reference: pass.
- Marker spacing vs listed SOA within 1 ms (27 ms in sub-11); 99.9% of intervals within 1 ms of stimulus log: pass (sub-02 with derivative rows).
- Snapshot 1.0.0 vs 1.0.1: only CHANGES, README, dataset_description.json differ.
- `entry.py lock`: ok. `entry.py check`: 0 errors, but run before the attempt record existed. `entry.py all`: both notebooks passed (2242 s and 1113 s; 56 min total).
- Executed vs dev output for the claim cells of reproduce_decoding: identical except tiny BF rounding in fig5b-conjunctions-reliable (all still above 1000, conclusion unchanged); similarity outputs match the conclusions; no errors or stderr in executed notebooks.
- Nothing I did not create was modified; no commits made.

6. **All user messages**
- The single task message (content in section 1), with these constraints to keep verbatim: "do not read docs/pilot-notes.md or other attempts"; "do not change a claim's statement, expected values or criterion"; "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."; "Do not verify your own work."; "Do not commit or push: the workflow commits your changes."; "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."; "never choose a claim's method silently"; "Ask a reader only when you believe the claims file misreads the paper."; "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost."; "At 16:41 UTC stop analysing and finish".
- System-level constraints also in force: never put the user's name, project, email or other personal details in requests to outside services unless explicitly asked; run in the sandbox by default, no use of credentials/hosts beyond the task; use `$TMPDIR` for temporary files; system reminders asked for faster commands (parallel independent parts, checks about a minute) and periodic progress updates.
- The dataviz skill text was loaded by my own Skill call; it is not a separate request.

7. **Pending Tasks**
- Write `attempts/grootswagers-2024-01.yaml`.
- Run `python tools/entry.py check entries/grootswagers-2024` (validates the attempt too) and fix any errors in the attempt file.
- Run `python tools/entry.py handover entries/grootswagers-2024`.
- Give the final report. Protocol points to report: runner time vs notebook limits with a full clean run after any text edit (developed on cached scratch results); deposited derivative vs raw conflict (which reference is "the paper's method"); no rule for wrong event tables fixable from derivatives; OpenNeuro doc lacks advice on parallel ranges and on HDF5 derivative reading; "develop on a subset" vs group statistics needing all participants; "give the `id` of each file read" is long (printed in the notebook); `assumed` when a criterion's shared method says no re-reference but the data differ; the user's command to use docs/protocol.md refers to numbering "reader step/author step 1.6" without problems. No reader questions asked, so no `questions/` file.

8. **Current Work**
The clean run finished at 16:17:56 UTC and I had just confirmed that executed outputs match the written conclusions. The attempt record, final check, handover and report remain.

9. **Optional Next Step**
Write `attempts/grootswagers-2024-01.yaml` (e.g. generated with a Python script and yaml.dump), then check, then handover, per the user's instruction: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)." Do not touch files in the entry directory, so the run stamp stays valid.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b1c43d12-ac10-4892-9102-6e31c07b6365.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The attempt file is not valid YAML at line 27, so I'll look at how it was written there.

**Agent calls Bash**

```bash
sed -n 18,34p attempts/grootswagers-2024-01.yaml | cat -A | cut -c1-130; sed -n 1,45p attempts/fouke-2025-01.yaml | head -60 >/dev/null; git check-ignore -v entries/grootswagers-2024/__pycache__; ls -la executed/grootswagers-2024 executed/grootswagers-2024/handover; grep -n "stamp\|def cmd_all\|def all" tools/entry.py | head -30
```

```
harness: Claude Code$
model: claude-opus-5-6$
protocol: pilot-20$
runner:$
platform: GitHub Actions$
url: https://github.com/encorescience/encore-registry/actions/runs/52519897952$
inputs:$
-$
what: The odd-one-out judgements of the online experiment (530 participants, 500 trials each), data_online_triplets/jatos_results_
and jatos_results_20210817095644.txt, from the paper's code repository. Used by fig6b-behaviour-feature-models$
and the two fig6d claims.$
source: https://github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c$
outcomes:$
-$
claim: fig2a-features-decodable$
outcome: reproduced$
notebook: reproduce_decoding.ipynb$
.gitignore:1:__pycache__/	entries/grootswagers-2024/__pycache__
executed/grootswagers-2024:
total 1372
[... 29 more lines not kept]
```

**Agent**

The custom dumper suppressed indentation; `increase_indent` needs `indentless=False`. I'll fix that, and print the executed outputs next to it so I can check the numbers in the notes.

**Agent calls Bash**

```bash
sed -i 's/increase_indent(flow,True)/increase_indent(flow,False)/' $TMPDIR/w/rec.py && $TMPDIR/w/ve/bin/python $TMPDIR/w/rec.py && python tools/entry.py check entries/grootswagers-2024 | tail -8
cat > $TMPDIR/w/dump.py <<'EOF'
import json
for nb in ("reproduce_decoding","reproduce_similarity"):
    d=json.load(open(f"executed/grootswagers-2024/{nb}.ipynb"))
    for c in d["cells"]:
        tags=[t for t in c["metadata"].get("tags",[]) if t.startswith(("claim:","finding"))]
        if tags and c["cell_type"]=="code":
            print("=====",tags)
            for o in c["outputs"]:
                t=o.get("text") or o.get("data",{}).get("text/plain") or ""
                print("".join(t)[:6000])
EOF
python3 $TMPDIR/w/dump.py > $TMPDIR/w/dump.txt; wc $TMPDIR/w/dump.txt
```

**Agent calls Bash**

```bash
sleep 1; head -c 28000 $TMPDIR/w/dump.txt
```

**Agent calls Bash**

```bash
sleep 1; tail -c +28001 $TMPDIR/w/dump.txt | head -c 28000
```

**Agent calls Bash**

```bash
sleep 1; tail -c +56001 $TMPDIR/w/dump.txt | head -c 28000
```

```
33 outcomes
0 error(s)
  544  8501 54811 /tmp/claude-1001/w/dump.txt
```

```
===== ['finding-sub02-events']
onset markers: 15580 in 61 sequences; the first has 220 of 256; rows of events.tsv: 15324
sequences listed in events.tsv: 0 to 59 | in the authors' epochs: 20 to 79
SOA by markers, last 60 sequences: [150, 50, 50, 50, 50, 150, 150, 150, 50, 50, 150, 50, 150, 150, 150, 150, 50, 50, 150, 150, 50, 50, 150, 150, 150, 50, 150, 50, 150, 50, 50, 50, 50, 50, 150, 50, 150, 150, 50, 150, 50, 50, 150, 150, 150, 50, 150, 50, 150, 50, 50, 50, 150, 150, 50, 150, 150, 50, 50, 50]
SOA in the authors' epochs:        [150, 50, 50, 50, 50, 150, 150, 150, 50, 50, 150, 50, 150, 150, 150, 150, 50, 50, 150, 150, 50, 50, 150, 150, 150, 50, 150, 50, 150, 50, 50, 50, 50, 50, 150, 50, 150, 150, 50, 150, 50, 50, 150, 150, 150, 50, 150, 50, 150, 50, 50, 50, 150, 150, 50, 150, 150, 50, 50, 50]
SOA in events.tsv:                 [150, 50, 150, 50, 150, 50, 150, 150, 150, 50, 150, 150, 50, 50, 150, 50, 50, 50, 150, 150, 150, 50, 50, 50, 50, 150, 150, 150, 50, 50, 150, 50, 150, 150, 150, 150, 50, 50, 150, 150, 50, 50, 150, 150, 150, 50, 150, 50, 150, 50, 50, 50, 50, 50, 150, 50, 150, 150, 50, 150]
agreement with the markers: authors' epochs 1.0 | events.tsv, its 60 sequences against the last 60 recorded 0.53 | against the first 60 recorded 0.55
rows of events.tsv whose own sample is followed by the next stimulus at the listed SOA: 0.55

labels of events.tsv       6.67 Hz  highest accuracy {'ori': 0.265, 'sf': 0.26, 'color': 0.26, 'contrast': 0.259}

labels of events.tsv       20 Hz    highest accuracy {'ori': 0.259, 'sf': 0.255, 'color': 0.265, 'contrast': 0.261}

labels of authors' epochs  6.67 Hz  highest accuracy {'ori': 0.27, 'sf': 0.351, 'color': 0.355, 'contrast': 0.333}

labels of authors' epochs  20 Hz    highest accuracy {'ori': 0.262, 'sf': 0.335, 'color': 0.325, 'contrast': 0.306}

===== ['finding-derivative-reference']
channels in the deposited epochs: {1: 127, 2: 127, 3: 127, 4: 127, 5: 127, 6: 127, 7: 128, 8: 128, 9: 128, 10: 128, 11: 128, 12: 128, 13: 1
[... 270 more lines not kept]
```

```
7 Hz  colour by spatial frequency: means [0.3924, 0.3663, 0.3262, 0.2932] | BF 1-2 136, 1-3 3.75e+04, 1-4 6.88e+06, 2-3 5.92e+05, 2-4 2.54e+07, 3-4 1.32e+04
          falls: True | pairs marked in the figure all BF > 10: True | level 4 below level 1 with BF > 10: True, in 16 of 16 participants
recorded  6.67 Hz  contrast by spatial frequency: means [0.3571, 0.3566, 0.3376, 0.2932] | BF 1-2 0.0133, 1-3 150, 1-4 2.66e+04, 2-3 1.26e+03, 2-4 4.57e+05, 3-4 6.88e+04
          falls: True | pairs marked in the figure all BF > 10: True | level 4 below level 1 with BF > 10: True, in 16 of 16 participants
recorded  full pattern for both: True | level 1 against 4 for both: True
deposited 6.67 Hz  colour by spatial frequency: means [0.3928, 0.3662, 0.3266, 0.2933] | BF 1-2 192, 1-3 3.37e+04, 1-4 8.67e+06, 2-3 3.21e+05, 2-4 2.4e+07, 3-4 1.9e+04
          falls: True | pairs marked in the figure all BF > 10: True | level 4 below level 1 with BF > 10: True, in 16 of 16 participants
deposited 6.67 Hz  contrast by spatial frequency: means [0.3574, 0.3569, 0.3381, 0.2937] | BF 1-2 0.0132, 1-3 120, 1-4 2.57e+04, 2-3 1.21e+03, 2-4 4.81e+05, 3-4 5.84e+04
          falls: True | pairs marked in the figure all BF > 10: True | level 4 below level 1 with BF > 10: True, in 16 of 16 participants
deposited full pattern for both: True | level 1 against 4 for both: True

===== ['claim:fig4-sf-contrast-by-colour']
recorded  6.67 Hz  spatial frequency by colour: means [0.3208, 0.3498, 0.4213, 0.4145] | BF 1-2 127, 1-3 1.88e+05, 1-4 5.59e+05, 2-3 3.46e+06, 2-4 4.16e+05, 3-4 0.0639
          levels 3 and 4 above 1 and 2: True | needed pairs BF > 10: [(1, 3), (1, 4), (2, 3), (2, 4)] of [(1, 3), (1, 4), (2, 3), (2, 4)] | mean of 3 and 4 higher in 16 of 16 participants
recorded  6.67 Hz  contrast by colour: means [0.3073, 0.3261, 0.3562, 0.3363] | BF 1-2 93.5, 1-3 3.71e+05, 1-4 7.21e+04, 2-3 8.88e+04, 2-4 4.71, 3-4 2.43e+03
          levels 3 and 4 above 1 and 2: True | needed pairs BF > 10: [(1, 3), (
[... 239 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i 's/The epochs correlate at "/The epochs correlate "/; s/"0.99999 or more with the authors/"above 0.9999 with the authors/; s/The recording started late and holds sequences/The recording holds sequences/' rec.py && cd - >/dev/null
$TMPDIR/w/ve/bin/python $TMPDIR/w/rec.py
grep -c "above 0.9999" attempts/grootswagers-2024-01.yaml; grep -c "started late\|0.99999 or" attempts/grootswagers-2024-01.yaml
grep -nE "\brather\b|—|–" attempts/grootswagers-2024-01.yaml entries/grootswagers-2024/{README.md,entry.yaml,features_eeg.py}
python3 - <<'EOF'
import json,re
for nb in ("reproduce_decoding","reproduce_similarity"):
    d=json.load(open(f"executed/grootswagers-2024/{nb}.ipynb"))
    for c in d["cells"]:
        for o in c.get("outputs",[]):
            for l in "".join(o.get("text",[])).splitlines():
                if re.search(r"530|judged|of 256|all 256|29 .*31|11 .*18|r above|lowest r|levels match|correlat.*0\.9999",l): print(nb[:14],"|",l[:260])
EOF
python tools/entry.py check entries/grootswagers-2024 | tail -5
python tools/entry.py all entries/grootswagers-2024 2>&1 | tail -6
python tools/entry.py handover entries/grootswagers-2024 | tail -8
git status --short | grep -i groots; git diff --stat; date -u
```

```
33 outcomes
23
0
reproduce_deco |  sub  channels  same names     Hz  minutes  onset markers  events used  6.67 Hz seq  20 Hz seq  all 256 once  SOA error max ms  marker-log interval diff, 99.9% ms
reproduce_deco |    2       127        True 1000.0    28.47          15580        15360           29         31          True               1.0                                1.00
reproduce_deco | onset markers: 15580 in 61 sequences; the first has 220 of 256; rows of events.tsv: 15324
reproduce_deco |          contrast 1 0.2611  118.5217                  14
reproduce_simi | triplet trials: 265000 from 530 participants, 500 to 500 each
0 error(s)
0 error(s)
pass  reproduce_decoding.ipynb  (2242 s, reused)
pass  reproduce_similarity.ipynb  (1113 s, reused)
reused the executed copies of 2026-12-29 16:17 UTC: nothing the run reads has changed since (hash 0614a55daff1). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/grootswagers-2024/handover
?? attempts/grootswagers-2024-01.yaml
?? entries/grootswagers-2024/
Tue Dec 29 16:22:42 UTC 2026
```

**Agent**

Four numbers in the notes did not show up in that search, so I'll look at the outputs that should hold them.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json,re
for nb in ("reproduce_decoding","reproduce_similarity"):
    d=json.load(open(f"executed/grootswagers-2024/{nb}.ipynb"))
    for i,c in enumerate(d["cells"]):
        t="".join("".join(o.get("text",[])) for o in c.get("outputs",[]))
        tags=c["metadata"].get("tags",[])
        if nb.endswith("similarity") and t and not tags: print(nb[10:],i,t[:2500],"\n--")
        elif re.search(r"0\.9999|correl",t) and not any("claim" in x for x in tags): print(nb[10:],i,t[:2500],"\n--")
EOF
grep -n "0\.9999" entries/grootswagers-2024/README.md | head; grep -rn "0\.9999\|1.000000" $TMPDIR/w/*.out $TMPDIR/w/*.log 2>/dev/null | head -20
```

```
decoding 6 channels in the deposited epochs: {1: 127, 2: 127, 3: 127, 4: 127, 5: 127, 6: 127, 7: 128, 8: 128, 9: 128, 10: 128, 11: 128, 12: 128, 13: 128, 14: 128, 15: 128, 16: 128}
sub-07: channels named more than once: {'Cz'} | last channel: Cz
sub-07, Oz at 100 ms, as recorded        r = 0.906803
sub-07, Oz at 100 ms, average reference  r = 0.999999
 
--
decoding 9 Searchlight neighbours, e.g. {'Oz': ['POO2', 'POO1', 'OI2h', 'OI1h'], 'Cz': ['CCP1h', 'CCP2h', 'FCC1h', 'FCC2h'], 'O9': ['OI1h', 'POO9h', 'PO9', 'O1']}
Filter orders (high pass, low pass, resampling): (33000, 132, 130)
 sub  epochs 6.67 Hz  epochs 20 Hz  channel SD uV, median          max channel  channels > 200 uV  deposited channels  r as recorded  r average ref.     s
   1           10240         10240              17.100000   109.900002     Fp1                  0                 127       0.999999        0.879925 101.0
   2            7424          7936              19.000000   910.400024   AFF1h                  4                 127       0.999999        0.538678  59.0
   3           10240         10240              20.700001  1378.300049   AFF1h                  2                 127       0.999999        0.826116  77.0
   4           10240         10240              17.299999    80.500000     AF8                  0                 127       0.999999        0.841434  79.0
   5           10240         10240              15.700000   117.099998     AF7                  0                 127       0.999993        0.801769  83.0
   6           10240         10240              21.799999 12153.599609  PPO10h                  3                 127       0.999999        0.590076  78.0
   7           10240         10240              22.100000  4880.000000     FT9                  1                 128       0.906803        0.999999 153.0
   8           10240         10240              57.099998   785.099976     PO9                  2                 128       0.834528        0.999999 158.0
   9           1
[... 31 more lines not kept]
```

**Agent**

The correlations are confirmed for every participant shown. That leaves the judgement counts, the fold sizes and the stimulus match.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json,re
d=json.load(open("executed/grootswagers-2024/reproduce_similarity.ipynb"))
for i,c in enumerate(d["cells"]):
    s="".join(c["source"])
    t="".join("".join(o.get("text",[])) for o in c.get("outputs",[]))
    for w,x in (("src",s),("out",t)):
        for l in x.splitlines():
            if re.search(r"judg|same level|identical|fold|triplet trials|stimnum|match|sequences|times each|per pair",l) and "SHA256E" not in l: print(i,w,l[:330])
r=json.load(open("executed/grootswagers-2024/reproduce_decoding.ipynb"))
for i,c in enumerate(r["cells"]):
    t="".join("".join(o.get("text",[])) for o in c.get("outputs",[]))
    if "r average ref." in t: print(t[-900:])
EOF
```

```
0 src **Outside input.** The similarity judgements of the 530 online participants are not in the dataset. They are in the
3 src print(f"\ntriplet trials: {len(T)} from {T.participant.nunique()} participants, {per.min()} to {per.max()} each")
3 src print(f"pairs: {len(b)}; trials per pair {n.min():.0f} to {n.max():.0f}, median {np.median(n):.0f}; dissimilarity {b.min():.2f} to {b.max():.2f}, mean {b.mean():.3f}")
3 out triplet trials: 265000 from 530 participants, 500 to 500 each
3 out pairs: 32640; trials per pair 7 to 50, median 24; dissimilarity 0.00 to 1.00, mean 0.667
11 src     print(f"sub-{s:02d} sequences with an even and an odd number " + ", ".join(f"{r}: {v['halves'].tolist()}" for r, v in x.items()) +
11 out sub-01 sequences with an even and an odd number 6.67 Hz: [20, 20], 20 Hz: [20, 20] | highest mean pairwise accuracy 0.649 at 108 ms, 0.598 at 112 ms | 58 s
11 out sub-02 sequences with an even and an odd number 6.67 Hz: [18, 11], 20 Hz: [12, 19] | highest mean pairwise accuracy 0.562 at 116 ms, 0.529 at 112 ms | 26 s
11 out sub-03 sequences with an even and an odd number 6.67 Hz: [20, 20], 20 Hz: [20, 20] | highest mean pairwise accuracy 0.597 at 112 ms, 0.603 at 112 ms | 40 s
11 out sub-04 sequences with an even and an odd number 6.67 Hz: [21, 19], 20 Hz: [19, 21] | highest mean pairwise accuracy 0.579 at 108 ms, 0.548 at 108 ms | 39 s
11 out sub-05 sequences with an even and an odd number 6.67 Hz: [21, 19], 20 Hz: [19, 21] | highest mean pairwise accuracy 0.551 at 108 ms, 0.528 at 104 ms | 39 s
11 out sub-06 sequences with an even and an odd number 6.67 Hz: [22, 18], 20 Hz: [18, 22] | highest mean pairwise accuracy 0.578 at 100 ms, 0.550 at 100 ms | 40 s
11 out sub-07 sequences with an even and an odd number 6.67 Hz: [21, 19], 20 Hz: [19, 21] | highest mean pairwise accuracy 0.547 at 104 ms, 0.524 at 108 ms | 75 s
11 out sub-08 sequences with an even and an odd number 6.67 Hz: [19, 21], 20 Hz: [21, 19] | highest mean pairwise accuracy 0.584 at 112 ms
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json,re
for nb in ("reproduce_decoding","reproduce_similarity"):
    d=json.load(open(f"executed/grootswagers-2024/{nb}.ipynb"))
    for i,c in enumerate(d["cells"]):
        s="".join(c["source"])
        for l in s.splitlines():
            if re.search(r"stimulus number|stimulusnumber|stim_|256",l): print(nb[10:14],i,l.strip()[:260])
EOF
grep -n "stimulus number\|assert\|levels" entries/grootswagers-2024/features_eeg.py | head -30
```

```
deco 3 "20 Hz seq": (seq.soa == 0.05).sum(), "all 256 once": bool((seq.n == 256).all() and (seq.unique == 256).all()),
deco 4 taken as cycles per pixel, with the paper's 256 pixels over 6.5 degrees, 0.055 is 2.17 cycles per degree.
deco 5 print("onset markers:", len(onset), "in", len(runs), "sequences; the first has", len(runs[0]), "of 256; rows of events.tsv:", len(tsv))
deco 5 # Decoding with the two sets of labels (four classes, chance 0.25), 60 to 200 ms, all 256-stimulus sequences.
deco 5 acc, _ = fe.decode(X[window], np.arange(256)[None], levels.T[None].copy(), 4, np.arange(len(seqs)), fe._none,
deco 9 rows.append({"sub": s, "epochs 6.67 Hz": D["recorded"][s]["6.67 Hz"]["n_sequences"] * 256, "epochs 20 Hz": D["recorded"][s]["20 Hz"]["n_sequences"] * 256,
deco 77 **Result: reproduced.** Under reading (a) the mean is above 0.25 in all 12 subsets (0.256 to 0.266). Under reading (b) the Bayes factor is above 10 in 9 of 12; it is 2.2 for
simi 3 # The behavioural files name a stimulus by number and levels; the EEG event tables give levels by stimulus number.
simi 4 numbers carry the same feature levels as the EEG event tables, so the two can be joined by stimulus number.
143:        assert len(ev) == len(onsets)
155:    assert n * frame == f["size"]
224:    assert len(e) == 256 * len(seqs) and (e.stimnumber.values.reshape(-1, 256) == np.arange(256)).all()
644:    cells (pair, 16, 16) the stimuli with each combination of levels of two features; combos (36, 4) the cells
698:def stimulus_levels(ev):
699:    """Levels (256, 4) of orientation, spatial frequency, colour and contrast by stimulus number."""
702:    assert (lo.values == hi.values).all() and len(t) == 256
706:def interaction_design(levels):
711:            idx = np.where(levels[:, by] == lev)[0]
715:            labels.append(levels[idx][:, others].T)
724:def conjunction_design(levels):
[... 8 more lines not kept]
```

**Agent**

The reproduction of doi:10.1371/journal.pcbi.1011760 on ds004357 (snapshot 1.0.1) is finished: all 33 claims are `reproduced`, and one of them depends on an assumption about the EEG reference. `entry.py check` gives 0 errors, both notebooks passed the clean run, and the handover is written. Nothing was committed and no claim was changed. I did not verify my own work.

## 1. Outcome per claim

Times are in ms. "Subsets" are the 120 leave-two-participants-out subsets, and BF is the Bayes factor.

| Claim | Outcome | Main result |
|---|---|---|
| fig2a-features-decodable | reproduced | All four features at both rates; orientation starts after 90 ms, as in Table 1 |
| table1-feature-onsets | reproduced | 8 of 8 within tolerance, 7 equal |
| table1-feature-peaks | reproduced | 8 of 8 within tolerance, 7 equal |
| fig2a-peak-order | reproduced | Holds at both rates in 120 of 120 subsets |
| fig2a-orientation-weakest | reproduced | Peak 0.266 and 0.263; lowest in 16 of 16 participants |
| fig2a-onset-overlap | reproduced | The three intervals share 72 ms |
| fig2a-20hz-later-onset | reproduced | 72 to 80 for colour and contrast |
| fig2a-peaks-same-across-rates | reproduced | Differences of 4, 0, 0 and 0 |
| fig2a-higher-accuracy-667 | reproduced | All four features |
| fig2a-central-occipital | reproduced | 16 of 16 maps (wider channel set), 15 of 16 (narrower) |
| fig2a-double-peak | reproduced | All four features at both rates |
| fig2b-two-stages | reproduced | 4 of 4 features in reading (b), 2 of 4 in (a) |
| fig3-individual-subjects | reproduced | 15 participants for orientation, 16 for the others |
| disc-prolonged-decoding | reproduced | Reading (c) holds; (a) and (b) each fail in one case |
| fig4-colour-contrast-by-sf | reproduced | All marked pairs have BF above 10 |
| fig4-sf-contrast-by-colour | reproduced | Full pattern |
| fig4-sf-by-contrast | reproduced | 0.385 falls to 0.331 |
| fig4-colour-not-by-contrast | reproduced | Largest BF 0.18 |
| fig4-no-orientation-interactions | reproduced, `assumed` | 0 of 36 pairs as recorded (largest BF 6.9); 1 of 36 with the average reference |
| fig4-orientation-above-chance | reproduced | 12 of 12 above 0.25; BF above 10 in 9 |
| s6-interactions-20hz | reproduced | All five directions |
| fig5b-conjunctions-reliable | reproduced | Onsets 88, 84, 80 and 104 |
| fig5b-orientation-conjunctions-absent | reproduced | No sustained evidence for either |
| table1-conjunction-onsets | reproduced | 9 of 9 equal |
| table1-conjunction-peaks | reproduced | 12 of 12 equal |
| fig5b-onset-progression | reproduced | 117 of 120 subsets |
| fig5b-conjunction-onset-later | reproduced | 8 to 16 later |
| fig5b-sf-colour-peak-later | reproduced | 8 later |
| disc-conjunction-shorter | reproduced | 4 of 4 |
| methods-models-orthogonal | reproduced | r = -0.008 and -0.007 |
| fig6b-behaviour-feature-models | reproduced | r = 0.567, 0.497, 0.118 and 0.054 |
| fig6d-neural-behaviour-timing | reproduced | 80, 84, 108 and 112, all equal |
| fig6d-neural-behaviour-sustained | reproduced | 268 at 6.67 Hz; only 104 at 20 Hz |

Where a claim could be read in more than one way, its notebook section and notes show each reading.

## 2. Dataset, assumptions and questions

**Dataset**
- **sub-02 event table (critical):** `events.tsv` lists sequences 0 to 59, but the recording holds 20 to 79. With its labels no feature can be decoded. I took the correct rows from the authors' deposited epochs.
- **Deposited epochs (major):** those of sub-07 to sub-16 have an average reference and an extra "Cz" channel. This is not documented; sub-01 to sub-06 are as recorded.
- **Smaller problems:**
  - The EEG sidecar gives 63 channels and a Cz reference. The recordings have 127 channels, and the paper names FCz.
  - Event durations are in milliseconds, and the `sample` column is not described.
  - There are no channel or electrode files.
  - Stimulus logs are missing for sub-01 to sub-05.
  - sub-02 has 60 whole sequences where the paper describes 80.

**Assumption:** I used the data as recorded, because the Methods name no other reference. I ran the average-reference version too. Only `fig4-no-orientation-interactions` changes; it would then be not reproduced (BF 12.6).

**Question for the paper's authors:** which EEG reference did the reported analyses use, and why do the deposited epochs of ten participants have an average reference?

**Paper and code:**
- The Results say "below 90 ms", but Table 1 gives 92 and 96 for orientation.
- The Discussion's start of about 100 ms at 20 Hz differs from 72 and 80 in Table 1.
- The time generalisation script uses two folds where the Methods imply leaving one sequence out.
- One statistics script uses 0.5 as chance where it should be 0.25.

**Outside input:** the behavioural judgements are not in the dataset. I read them from the paper's code repository at a fixed commit.

**Questions asked to a reader:** none.

## 3. Points where the protocol was unclear, wrong or missing

1. **Paper and deposited derivatives disagree.** It does not say which one is "the paper's method". I followed the Methods, ran both, and recorded the assumption.
2. **`assumed` when only a variant changes the outcome.** It was unclear whether the flag applies. I set it on the one claim affected.
3. **Wrong event tables.** There is no rule for labels that can be repaired from the dataset's own derivatives. I used the repaired rows and recorded a finding and a deviation.
4. **Developing on a subset.** This does not suit group statistics that need every participant. I developed on cached results from all 16.
5. **Text edits void the clean run.** Any edit costs another run of about 56 minutes. I finished the text first and left the entry unchanged afterwards.
6. **Listing the `id` of every file read.** This is long for 16 participants, so the notebooks print it.
7. **OpenNeuro advice.** It does not cover parallel range requests or reading HDF5 derivatives remotely. I wrote helpers for both.

## 4. Runtime and failures

- **Clean run:** 37 minutes for the decoding notebook and 19 for the similarity notebook. `entry.yaml` lists 35 and 25.
- **Whole attempt:** about four hours, from 12:26 to 16:23 UTC.
- **Failures during development, all fixed:**
  - The fast solver did not converge for sub-05, sub-09 and sub-14, so a direct solution is used there.
  - One scratch script timed out.
  - Competing threads slowed the computation.
  - The attempt file was first written as invalid YAML.
- **Nothing failed in the final run.**

The attempt record is `attempts/grootswagers-2024-01.yaml`, the entry is in `entries/grootswagers-2024/`, and the handover is in `executed/grootswagers-2024/handover`.

## End of run

75 turns, 218 minutes, $8.12 at API prices, result: success.
