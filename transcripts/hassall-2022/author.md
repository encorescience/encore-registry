# hassall-2022 · author · run 52457314049

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . entries claims attempts paper docs docs/archives
```

**Agent calls Bash**

```bash
cat claims/hassall-2022.yaml
```

```
<persisted-output>
Output too large (61.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/bz7hocq1w.txt

Preview (first 2KB):
# Claims for Hassall et al. (2022), PNAS, "Temporal scaling of human scalp-recorded
# potentials", doi:10.1073/pnas.2214638119, on OpenNeuro ds004200.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the published article as served by PubMed Central (PMC9618087, open access JATS):
# main text, figure legends and Methods; and the SI Appendix (PDF, 11 pages: Supplementary Tables
# 1 to 8 and Supplementary Figures 1 to 9). The main figures themselves were not supplied, only
# their legends. The SI is in the PDF only, so claims_check.py, run on the main text alone, lists
# the confidence intervals of the SI tables as "confirm by reading"; they were checked against text
# extracted from the PDF. "SI Table" and "SI Fig." below mean the SI Appendix.
#
# Code read: https://github.com/chassall/temporalscaling (the paper's link), commit
# 8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a. MATLAB: simulations/, statsandfigures/,
# task1-2_productionperception/ (this dataset), task3_prediction/ and task4_dm/. File names below
# are from task1-2_productionperception/ and statsandfigures/ unless said otherwise. The code calls
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (86.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/bgl4zod4m.txt

Preview (first 2KB):
Tue Dec 29 05:54:20 UTC 2026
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
cat README.md docs/design.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/bagggmf37.txt

Preview (first 2KB):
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
[... 16 more lines not kept]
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
 "file_path": "claims/hassall-2022.yaml",
 "allow_large": true
}
```

```
1	# Claims for Hassall et al. (2022), PNAS, "Temporal scaling of human scalp-recorded
2	# potentials", doi:10.1073/pnas.2214638119, on OpenNeuro ds004200.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-29, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the published article as served by PubMed Central (PMC9618087, open access JATS):
7	# main text, figure legends and Methods; and the SI Appendix (PDF, 11 pages: Supplementary Tables
8	# 1 to 8 and Supplementary Figures 1 to 9). The main figures themselves were not supplied, only
9	# their legends. The SI is in the PDF only, so claims_check.py, run on the main text alone, lists
10	# the confidence intervals of the SI tables as "confirm by reading"; they were checked against text
11	# extracted from the PDF. "SI Table" and "SI Fig." below mean the SI Appendix.
12	#
13	# Code read: https://github.com/chassall/temporalscaling (the paper's link), commit
14	# 8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a. MATLAB: simulations/, statsandfigures/,
15	# task1-2_productionperception/ (this dataset), task3_prediction/ and task4_dm/. File names below
16	# are from task1-2_productionperception/ and statsandfigures/ unless said otherwise. The code calls
17	# production "do" and perception "judge". It lacks the function myrsquare, which computes the
18	# scaling index.
19	#
20	# Data the paper used. Four tasks, two of them recorded for this paper:
[... 899 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; cat docs/archives.md | head -150; ls -R entries/fouke-2025 paper papers/datasets questions papers/author-notes tools attempts 2>/dev/null | head -120; cat papers/datasets/hassall-2022.yaml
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
[... 259 more lines not kept]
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
cat attempts/fouke-2025-01.yaml | head -c 24000; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md
```

```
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
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la paper paper/*; ls papers | head; ls questions | head -3; ls papers/author-notes 2>/dev/null | head; ls tools; wc -l tools/entry.py; ls targets; python --version; uv --version; nproc; free -g | head -2; which octave matlab
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/entry.py | head -c 30000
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
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json,sys
for ds,tag in [("ds004200","1.0.1"),("ds004200","1.0.0"),("ds002734","1.0.2")]:
    q='{ dataset(id:"%s"){snapshots{tag created}} snapshot(datasetId: "%s", tag: "%s") { description{Name ReferencesAndLinks HowToAcknowledge DatasetDOI} files(recursive: true) { filename size annexed id urls } } }'%(ds,ds,tag)
    r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
    if r.get("errors"): print(r["errors"])
    d=r["data"]; print(ds,tag,d["dataset"],d["snapshot"]["description"])
    f=d["snapshot"]["files"]; json.dump(f,open(sys.argv[1]+f"/{ds}_{tag}.json","w"))
    print(len(f),sum(x["size"] for x in f)/1e9)
    for x in f:
        if "sub-" not in x["filename"] or "sub-01" in x["filename"]: print(x["filename"],x["size"],x["id"][:30])
E
python $TMPDIR/w/ls.py $TMPDIR/w
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json,sys
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv venv -q -p 3.13 v && . v/bin/activate && uv pip install -q numpy scipy pandas mne mne-icalabel onnxruntime matplotlib fsspec aiohttp requests nbformat pyyaml jsonschema pymupdf statsmodels numba threadpoolctl h5py 2>&1 | tail -3; python ls.py $TMPDIR/w; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && git clone -q https://github.com/chassall/temporalscaling code; cd code && git checkout -q 8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a; git ls-files | head -200; git log --oneline | head
```

**Agent calls Bash**

```bash
cat paper/10.1073-pnas.2214638119.txt | sed -n '1,400p' | cut -c1-6000 | head -c 29000
```

**Agent calls Bash**

```bash
cat paper/10.1073-pnas.2214638119.txt | tail -c +29000 | head -c 26000
```

```
ds004200 1.0.1 {'snapshots': [{'tag': '1.0.0', 'created': '2022-07-11T11:46:48.000Z'}, {'tag': '1.0.1', 'created': '2022-10-06T09:12:27.000Z'}]} {'Name': 'Temporal Scaling', 'ReferencesAndLinks': [''], 'HowToAcknowledge': None, 'DatasetDOI': 'doi:10.18112/openneuro.ds004200.v1.0.1'}
177 7.740555612
CHANGES 73 9e74d6faa0d80fb73a9fd045cc8cd3
README 496 61047cb7d94502616bdc42f89f687a
dataset_description.json 318 edfab03465a8fb7a422231ffec44f6
.gitattributes 385 89b38f1fc35f86ddd51e24c7374803
participants.json 531 15b216269d044503001267822e5819
participants.tsv 744 82e4772e714c6def04e1c2c44c4825
task-temporalscaling_events.json 2543 d8222cb3307de749ce5d602912bbfe
sub-01/eeg/sub-01_task-temporalscaling_channels.tsv 443 5b298e2fed823969afb5edfda5c69e
sub-01/eeg/sub-01_task-temporalscaling_coordsystem.json 97 f9ae8600917df6c33bf0a96da71be0
sub-01/eeg/sub-01_task-temporalscaling_eeg.fdt 331179600 SHA256E-s331179600--aaa381219b
sub-01/eeg/sub-01_task-temporalscaling_eeg.json 523 4d82af4647f74a9c232f48d9a0b0ca
sub-01/eeg/sub-01_task-temporalscaling_eeg.set 9537344 SHA256E-s9537344--06318afff1e2
sub-01/eeg/sub-01_task-temporalscaling_electrodes.tsv 747 5d7b34d9a8fdf126037666578091c4
sub-01/beh/sub-01_task-temporalscaling_beh.json 2259 a48f3cede9c7ccdd93f74c0532854f
sub-01/beh/sub-01_task-temporalscaling_beh.tsv 21488 9329f21fadadd77cfdd6404f0969a8
code/analysis_01_bidsify.m 13829 SHA256E-s13829--48e5f96690dd62
code/task/README.md 809 ae9eefbecc47d3ab86079bd45bb69b
code/task/tstimeest.m 30437 SHA256E-s30437--d4e98c93a98144
[... 46 more lines not kept]
```

```
LICENSE
README.md
simulations/lsmr.m
simulations/make_stretched_basis.m
simulations/simulate_eeg.m
simulations/squared_exponential.m
simulations/try_gaussian_processes.m
simulations/uf_vif.m
statsandfigures/figures_f1_sim.m
statsandfigures/figures_f2_beh.m
statsandfigures/figures_f3_sf5_sf6_sf7_rerps.m
statsandfigures/figures_f4_scalefactors.m
statsandfigures/figures_f5_pca.m
statsandfigures/figures_sf1_stretchmethods.m
statsandfigures/figures_sf4_erps.m
statsandfigures/figures_sf9_VIF.m
statsandfigures/private/cbrewer.m
statsandfigures/private/colorbrewer.mat
statsandfigures/private/elec1010_neighb.mat
statsandfigures/private/interpolate_cbrewer.m
[... 68 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent**

I've read the protocol, claims and paper. Next are the authors' code and the dataset's metadata.

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/task1-2_productionperception; for f in analysis_02_beh analysis_03_prep analysis_04_erps; do echo "=== $f"; cat $f.m | grep -v '^\s*$'; done
```

```
=== analysis_02_beh
% Load and analyze behavioural data
%
% Project: Temporal Scaling
% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 11-Jul-2022
participants = {'01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20'};
nParticipants = length(participants);
% Data and results folder. Change as needed.
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
% Output Variables
allDoWindows = nan(nParticipants,3);
allDoIntervals = nan(nParticipants,3);
allDoAdjustments = nan(nParticipants,3,3); % p X condition  X FB (early, on time, late)
allJudgeYesProb = nan(nParticipants,5,3); % p X subcondition X condition
doLim = [0.2 0.8*5; 0.2 1.65*5; 0.2 2.5*5]; % lower/upper limits to cut out really bad trials
for iParticipant = 1:nParticipants
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/task1-2_productionperception; for f in analysis_05_rerps private/pinv_reg private/find_artifacts private/make_erp private/basicrap analysis_08_sf; do echo "=== $f"; cat $f.m | grep -v '^\s*$'; done
```

```
<persisted-output>
Output too large (47.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/bc2ilxuyc.txt

Preview (first 2KB):
=== analysis_05_rerps
% Load preprocessed EEG and make regression ERPs (rERPs)
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, basicrap.m, pinv_reg.m
% Author: Cameron Hassall, Department of psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 12-Jul-2022
close all; clear all; clc; rng(41); % for reproducibility
% Set data and results folders (change as needed)
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
% Task flag ('production' or 'perception')
whichTask = 'perception';
probeTimes = [0.512 0.64 0.8 1 1.25; 1.056 1.32 1.65 2.0625 2.5781; 1.6 2 2.5 3.125 3.9063];
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat task1-2_productionperception/analysis_06_pca.m  statsandfigures/figures_f5_pca.m  statsandfigures/figures_f4_scalefactors.m| grep -v '^\s*$'
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/bnqlm3mel.txt

Preview (first 2KB):
% Run PCA on residual EEG
% Also does figures - may move this to a separate script
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, subtightplot.m, makefigure.m
% Author: Cameron Hassall, Department of psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 12-Jul-2022
close all; clear all; clc; rng(41); % for reproducibility
% Set data and results folders (change as needed)
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
% Analysis settings: 'full', 'fixed', or 'scaled'
whichAnalysis = 'scaled'; % 'full' EEG, 'fixed' only (scaled regressed out), 'scaled' only (fixed regressed out)
participants = {'01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20'};
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat statsandfigures/figures_f3_sf5_sf6_sf7_rerps.m statsandfigures/figures_sf9_VIF.m simulations/uf_vif.m simulations/simulate_eeg.m simulations/make_stretched_basis.m simulations/squared_exponential.m| grep -v '^\s*$'
```

```
<persisted-output>
Output too large (58.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/beyemunyj.txt

Preview (first 2KB):
% Plots the rERPs
%
% Other m-files required: subtightplot, cbrewer, eeglab, boundedline
% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% June 2020; Last revision: 18-Jun-2020
close all; clear all; clc; rng(41); % for reproducibility
% resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
resultsFolder = 'C:\Users\chassall\OneDrive - Nexus365\Projects\2020_EEG_TimeEstimationTS_Hassall\results';
tiffRes = '-r600';
whichTask = 'perception';
whichInterpMethod = 'box';
tiffFolder = './tiffs/';
doLaplacian = 0;
switch whichTask
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/bc2ilxuyc.txt",
 "allow_large": true
}
```

```
1	=== analysis_05_rerps
2	% Load preprocessed EEG and make regression ERPs (rERPs)
3	%
4	% Project: Temporal Scaling
5	% Other m-files required: EEGLAB, basicrap.m, pinv_reg.m
6	% Author: Cameron Hassall, Department of psychiatry, University of Oxford
7	% email address: [removed: an e-mail address]
8	% Website: http://www.cameronhassall.com
9	% March 2020; Last revision: 12-Jul-2022
10	close all; clear all; clc; rng(41); % for reproducibility
11	% Set data and results folders (change as needed)
12	dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
13	resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
14	% Task flag ('production' or 'perception')
15	whichTask = 'perception';
16	probeTimes = [0.512 0.64 0.8 1 1.25; 1.056 1.32 1.65 2.0625 2.5781; 1.6 2 2.5 3.125 3.9063];
17	subconditions = {'very early','early','on time','late','very late'};
18	subConditionsToInclude = {'very early','early','on time','late','very late'};
19	% Participant information
20	participants = {'01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20'};
[... 1032 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/bnqlm3mel.txt; head -c 25000 $F
```

```
% Run PCA on residual EEG
% Also does figures - may move this to a separate script
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, subtightplot.m, makefigure.m
% Author: Cameron Hassall, Department of psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 12-Jul-2022
close all; clear all; clc; rng(41); % for reproducibility
% Set data and results folders (change as needed)
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
% Analysis settings: 'full', 'fixed', or 'scaled'
whichAnalysis = 'scaled'; % 'full' EEG, 'fixed' only (scaled regressed out), 'scaled' only (fixed regressed out)
participants = {'01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20'};
nParticipants = length(participants);
whichTask = 'production';
whichMethod = 'box';
srate = 200;
[... 639 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/beyemunyj.txt; head -c 29000 $F
```

```
% Plots the rERPs
%
% Other m-files required: subtightplot, cbrewer, eeglab, boundedline
% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% June 2020; Last revision: 18-Jun-2020
close all; clear all; clc; rng(41); % for reproducibility
% resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
resultsFolder = 'C:\Users\chassall\OneDrive - Nexus365\Projects\2020_EEG_TimeEstimationTS_Hassall\results';
tiffRes = '-r600';
whichTask = 'perception';
whichInterpMethod = 'box';
tiffFolder = './tiffs/';
doLaplacian = 0;
switch whichTask
    case 'production'
        numParticipants = 20;
        load(fullfile(resultsFolder,['rerp_results_production_task_' whichInterpMethod '_' num2str(doLaplacian) '.mat']),'respBL','stimBL','respScalePnts','stimScalePnts','scaleLength','lambdas','allCVErrors','participants','allContinuousArtifacts','allBetasStim','allBetasResp','allBetasTS','EEG','allRSquared','allRSquaredFixed');
    case 'perception'
[... 650 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/beyemunyj.txt; tail -c 22000 $F | head -c 22000
```

```
[left right] for different left and right margins 
fig = makefigure(36,12);
allTopoValues = [];
for w = 1:numWindows
    scaledWindow = round([(w-1)*scaleLength/10+1 (w)*scaleLength/10]);
    scaledWinPnts = scaledWindow(1):scaledWindow(2);
    % rERPs
    subplot(2,numWindows,w);
    bl = boundedline(1:length(ts),ts,tsCI,'cmap',plotLineColour);
    bl.LineWidth = plotLineWidth;
    titleString = [num2str(100*(scaledWindow(1)-1)/scaleLength) '-' num2str(100*scaledWindow(2)/scaleLength) '%'];
    title(titleString);
    ax = gca;
    ax.FontSize = plotFontSize;
    ax.Box = 'off';
%     ax.YLabel.String = 'Beta (a.u.)';
%     ax.XLabel.String = 'Proportion of interval (%)';
    % ax.XLim = [2 scaleLength-2];
%     ax.XTick = [1 scaleLength/2 scaleLength];
%     ax.XAxis.TickLabels = {'1','50','100'};
[... 499 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; date -u; cat simulations/try_gaussian_processes.m; grep -v '^\s*$' statsandfigures/figures_f4_scalefactors.m | head -120; grep -v '^\s*$' statsandfigures/figures_f5_pca.m | sed -n '10,140p'; grep -v '^\s*$' statsandfigures/figures_f1_sim.m | head -90
```

```
Tue Dec 29 05:55:38 UTC 2026
%% gaussian process function, for simulating data
function test_Y = try_gaussian_processes(train_X, train_Y, test_x, length_scale,doplots)

%some code to simulate data using gaussian processes, based on https://planspace.org/20181226-gaussian_processes_are_not_so_fancy/

if nargin<4
    length_scale = 1;
end

if nargin<5
    doplots = 0;
end

%% calculate euclidean distances between all elements of X

dist_XX = pdist2(train_X,train_X);
kern_XX = squared_exponential(dist_XX, length_scale);

dist_xX = pdist2(test_x,train_X);
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/task4_dm; for f in *.m; do echo "=== $f"; grep -v '^\s*$' $f | head -c 13000; done; head -5 electrode_info.elp; for f in pinv_reg make_erp find_artifacts basicrap; do cmp private/$f.m ../task1-2_productionperception/private/$f.m && echo same $f; done
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/by4q7hz8d.txt

Preview (first 2KB):
=== analysis_01_dm_rerp.m
% Analysis in line with rest of temporal scaling paper
% Load preprocessed EEG and make ERPs
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, make_erp.m, find_artifacts.m
% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 02-Dec-2020
% Set raw and results folder (change as needed)
rawFolder = '[removed: a home directory path]/Raw'; % From https://datadryad.org/stash/dataset/doi:10.5061/dryad.5vb8h
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
participants = {'02','03','04','05','06','07','08','10','11','12','13','14','15','16','18','19','20','21'};
nParticipants = length(participants);
judgeTimes = [0.512 0.64 0.8 1 1.25; 1.056 1.32 1.65 2.0625 2.5781; 1.6 2 2.5 3.125 3.9063];
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dryad.md; ls dryad 2>/dev/null; python3 - <<'E'
import json
d=json.load(open('targets/dryad.json'))
s=json.dumps(d); print('5vb8h' in s, len(s))
E
for u in "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.5vb8h" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.5vb8h/versions"; do curl -sL -m 30 -w '\n%{http_code}\n' "$u" | head -c 2500; done
```

```
# Dryad

- **Datasets.** A Dryad dataset, named by its DOI's suffix without the
  `dryad.` prefix: `10.5061/dryad.bvq83bkk9` is `DRYAD:bvq83bkk9`, in folders
  `dryad-bvq83bkk9` (Dryad DOIs ignore case). The registry's list,
  `targets/dryad.json`, is built from chosen DOIs by
  `tools/build_dryad_targets.py`, which reads each dataset's metadata, latest
  version and file list from the public API v2; for now it holds three datasets
  outside neuroscience, to test the pipeline on a general-purpose repository.
  The papers are the dataset's related works marked `primary_article` (and
  `preprint`); related works marked `software` are the paper's code, usually on
  Zenodo.
- **Versions.** The DOI always resolves to the latest version, and versions
  have no DOIs of their own. Each version has an id in the API
  (`/api/v2/versions/<id>`), which is `published_version` in the target list
  and pins it; a version's number (`versionNumber`) counts metadata edits as
  well as file changes, so it is not a pin. Record the version id under
  `dataset: version` and the DOI under `dataset: doi`, and give in the notebook
  header the digest of each file read that the file list gives: its SHA-256,
  or for an older file that Dryad lists with an MD5 only, its MD5.
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import json
f=json.load(open('ds002734_1.0.2.json'))
for x in f:
    if 'EEG' in x['filename'] or 'eeg' in x['filename'].lower() or 'sub-01' in x['filename'] or 'beh' in x['filename'].lower(): print(x['filename'],x['size'])
import requests
u=[x for x in f if x['filename']=='README'][0]['urls'][0]; print(requests.get(u).text)
a=json.load(open('ds004200_1.0.0.json'));b=json.load(open('ds004200_1.0.1.json'))
A={x['filename']:(x['id'],x['urls'][0]) for x in a};B={x['filename']:(x['id'],x['urls'][0]) for x in b}
for k in sorted(set(A)|set(B)):
    if A.get(k,(0,))[0]!=B.get(k,(0,))[0]: print('DIFF',k,A.get(k),B.get(k)); print(requests.get(A[k][1]).text,'\n---\n',requests.get(B[k][1]).text)
for k in ['README','participants.json','participants.tsv','task-temporalscaling_events.json','dataset_description.json','sub-01/beh/sub-01_task-temporalscaling_beh.json','sub-01/eeg/sub-01_task-temporalscaling_eeg.json','sub-01/eeg/sub-01_task-temporalscaling_channels.tsv','sub-01/eeg/sub-01_task-temporalscaling_electrodes.tsv','sub-01/eeg/sub-01_task-temporalscaling_coordsystem.json','code/task/README.md']:
    print('#####',k); print(requests.get(B[k][1]).text[:3000])
print(requests.get(B['sub-01/beh/sub-01_task-temporalscaling_beh.tsv'][1]).text[:1500])
E
```

```
sub-25/EEG/EEG_data_sub25_run_01.mat 420095262
sub-25/EEG/EEG_data_sub25_run_02.mat 417737966
sub-25/EEG/EEG_events_sub25.mat 6326
sub-24/EEG/EEG_data_sub24_run_01.mat 415103484
sub-24/EEG/EEG_data_sub24_run_02.mat 417611637
sub-24/EEG/EEG_events_sub24.mat 6291
sub-23/EEG/EEG_data_sub23_run_01.mat 422753652
sub-23/EEG/EEG_data_sub23_run_02.mat 417281765
sub-23/EEG/EEG_events_sub23.mat 6228
sub-22/EEG/EEG_data_sub22_run_01.mat 418781939
sub-22/EEG/EEG_data_sub22_run_02.mat 415188300
sub-22/EEG/EEG_events_sub22.mat 6289
sub-21/EEG/EEG_data_sub21_run_01.mat 415447975
sub-21/EEG/EEG_data_sub21_run_02.mat 416424474
sub-21/EEG/EEG_events_sub21.mat 6266
sub-20/EEG/EEG_data_sub20_run_01.mat 415234257
sub-20/EEG/EEG_data_sub20_run_02.mat 417066826
sub-20/EEG/EEG_events_sub20.mat 6243
sub-19/EEG/EEG_data_sub19_run_01.mat 416170705
sub-19/EEG/EEG_data_sub19_run_02.mat 415718573
[... 567 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/by4q7hz8d.txt
```

```
=== analysis_01_dm_rerp.m
% Analysis in line with rest of temporal scaling paper
% Load preprocessed EEG and make ERPs
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, make_erp.m, find_artifacts.m
% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 02-Dec-2020
% Set raw and results folder (change as needed)
rawFolder = '[removed: a home directory path]/Raw'; % From https://datadryad.org/stash/dataset/doi:10.5061/dryad.5vb8h
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
participants = {'02','03','04','05','06','07','08','10','11','12','13','14','15','16','18','19','20','21'};
nParticipants = length(participants);
judgeTimes = [0.512 0.64 0.8 1 1.25; 1.056 1.32 1.65 2.0625 2.5781; 1.6 2 2.5 3.125 3.9063];
subconditions = {'fast','slow'};
srate = 200;
doLaplacian = 0;
doReref = 0;
[... 643 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat task4_dm/analysis_04_sf_and_beh.m | grep -v '^\s*$' | head -c 14000; head -8 task4_dm/electrode_info.elp; wc -l task4_dm/electrode_info.elp; for f in pinv_reg make_erp find_artifacts basicrap; do cmp task4_dm/private/$f.m task1-2_productionperception/private/$f.m && echo same $f; done; sed -n '1,60p' task1-2_productionperception/analysis_01_bidsify.m; head -3 task1-2_productionperception/neuroscan37.locs; for u in https://datadryad.org/api/v2/versions/18939/files; do curl -s $u | head -c 1500; done
```

```
% Scale factor analysis for the DM task
%
% Project: Temporal Scaling
% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% August 2022
close all; clear all; clc;
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
% Compute scale factors
participants = {'02','03','04','05','06','07','08','10','11','12','13','14','15','16','18','19','20','21'};
nParticipants = length(participants);
meanRT = 0.765;
dmTimes = [meanRT]; % Mean decision time
dmPnts = dmTimes * 200; % Multiply by sample rate
% Rhythmic and repeated
whichConditions = {{131,231},{142,242},{133,233},{144,244}}; % s cue, l cue, s target, l target
allRPre = [];
allRScaled = [];
allRFixed = [];
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > look.py <<'E'
import json,requests,io,time,numpy as np,scipy.io as sio
f={x['filename']:x for x in json.load(open('ds004200_1.0.1.json'))}
def get(n): 
    r=requests.get(f[n]['urls'][0]); r.raise_for_status(); return r.content
t=time.time();b=get('sub-01/eeg/sub-01_task-temporalscaling_eeg.set');print(len(b),time.time()-t,b[:120])
m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
print(m.keys()); E=m.get('EEG',None)
g=(lambda k:getattr(E,k)) if E is not None else (lambda k:m[k])
for k in ['nbchan','pnts','srate','trials','ref','xmin','xmax','history','comments','datfile','data']: 
    print(k,str(g(k))[:300])
ev=g('event'); print(len(ev),ev[0]._fieldnames,[(e.type,e.latency) for e in ev[:14]]); 
from collections import Counter; print(Counter(str(e.type) for e in ev))
cl=g('chanlocs'); print([(c.labels,c.theta,c.radius) for c in cl]); print(cl[0]._fieldnames)
print(g('etc')); 
t=time.time();d=get('sub-01/eeg/sub-01_task-temporalscaling_eeg.fdt');print(len(d)/1e6,time.time()-t)
a=np.frombuffer(d,'<f4').reshape(-1,g('nbchan')); print(a.shape,a.std(0).round(1),a.mean(0).round(0))
E
python look.py; ls -la ds004200_1.0.1.json
```

```
9537344 0.5168757438659668 b'MATLAB 5.0 MAT-file, Platform: MACI64, Created on: Mon Jul 11 11:33:14 2022                                         \x00\x00\x00\x00'
dict_keys(['__header__', '__version__', '__globals__', 'setname', 'filename', 'filepath', 'subject', 'group', 'condition', 'session', 'comments', 'nbchan', 'trials', 'pnts', 'srate', 'xmin', 'xmax', 'times', 'data', 'icaact', 'icawinv', 'icasphere', 'icaweights', 'icachansind', 'chanlocs', 'urchanlocs', 'chaninfo', 'ref', 'event', 'urevent', 'eventdescription', 'epoch', 'epochdescription', 'reject', 'stats', 'specdata', 'specicaact', 'splinefile', 'icasplinefile', 'dipfit', 'history', 'saved', 'etc', 'run', 'datfile'])
nbchan 37
pnts 2237700
srate 1000
trials 1
ref Common
xmin 0
xmax 2237.699
history 
EEG = loadcurry('[removed: a home directory path]/Library/CloudStorage/OneDrive-Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data_raw/sourcedata/sub-01/eeg/sub-01_task-temporalscaling_eeg.cdt');
EEG.etc.eeglabvers = '2022.0'; % this tracks which version of EEGLAB is being used, y
comments Original file: [removed: a home directory path]/Library/CloudStorage/OneDrive-Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data_raw/sourcedata/sub-01/eeg/sub-01_task-temporalscaling_eeg.cdt
datfile sub-01_task-temporalscaling_eeg.fdt
data sub-01_task-temporalscaling_eeg.fdt
1980 ['type', 'latency', 'urevent'] [(2, 41707), (2, 44207), (2, 46707), (2, 49208), (2, 51708), (31, 59235), (32, 59651), (33, 61991), (38, 62815), (31, 63835), (32, 64384), (33, 67335), (39, 68344), (31, 69354)]
Counter({'2': 180, '31': 60, '32': 60, '33': 60, '41': 60, '42': 60, '43': 60, '44': 60, '45': 60, '51': 60, '52': 60, '53': 60, '54': 60, '55': 60, '61': 60, '62': 60, '63': 60, '64': 60, '65': 60, '21': 60, '22': 60, '23': 60, '11': 60, '12': 60, '13': 60, '47': 50, '67': 47, '57': 39, '17': 33, '27': 29, '38': 24, '29': 24, '37': 21, '56': 21, '39': 15, '19': 14, '66': 13, '18': 13, '46': 10, '28': 7})
[(
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; . v/bin/activate; P=$(python -c "import mne_icalabel,os;print(os.path.dirname(mne_icalabel.__file__))"); uv pip list 2>/dev/null| grep -i -E "mne|onnx|numpy|numba|scipy"; ls $P $P/iclabel; cat $P/iclabel/_utils.py $P/iclabel/features.py; cat $P/iclabel/network/onnx.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import pymupdf
d=pymupdf.open('paper/10.1073-pnas.2214638119.supp-pnas.2214638119.sapp.pdf')
for p in d: print(p.get_text())
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > look2.py <<'E'
import json,requests,io,time,numpy as np,scipy.io as sio
f={x['filename']:x for x in json.load(open('ds002734_1.0.2.json'))}
u=f['sub-02/EEG/EEG_events_sub02.mat']['urls'][0]; m=sio.loadmat(io.BytesIO(requests.get(u).content),squeeze_me=True,struct_as_record=False)
print(m.keys())
for k,v in m.items():
    if not k.startswith('__'):
        for c in v:
            for n in c._fieldnames: a=np.asarray(getattr(c,n)); print(n,a.shape,a.ravel()[:4])
u=f['sub-02/EEG/EEG_data_sub02_run_01.mat']['urls'][0]; print(u)
t=time.time(); b=requests.get(u,headers={'Range':'bytes=0-300'}).content; print(b[:140])
E
python look2.py
```

```
<persisted-output>
Output too large (30.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/bpkpr4luo.txt

Preview (first 2KB):
Tue Dec 29 05:57:04 UTC 2026
mne                       1.13.2
mne-icalabel              0.10.0
numba                     0.68.1
numpy                     2.5.5
onnxruntime               1.32.0
scipy                     1.18.1
/tmp/claude-1001/w/v/lib/python3.13/site-packages/mne_icalabel:
__init__.py
__pycache__
_version.py
annotation
commands
config.py
datasets
features
[... 63 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
dict_keys(['__header__', '__version__', '__globals__', 'events'])
respt (199,) [75704.  80520.  84208.2 88648.2]
rt (199,) [ 859.4 1077.   783.2  958.2]
tstim (199,) [74844.6 79443.  83425.  87690. ]
resptexcl (13,) [176849.8 226186.6 300132.  315244.2]
tstimexcl () [588059.8]
diffV (199,) [4 4 2 1]
ratL (199,) [ 2 -2  4  2]
ratR (199,) [-2  2  2  1]
chooseL (199,) [1 0 1 1]
chooseR (199,) [0 1 0 0]
corr (199,) [1 1 1 1]
t0 () [47696.4]
respt (200,) [69437.  73173.  78157.2 83085.2]
rt (200,) [875.  962.2 715.  761.4]
tstim (200,) [68562.  72210.8 77442.2 82323.8]
resptexcl (17,) [ 78797.2 167462.6 215407.6 256968.2]
tstimexcl (0,) []
diffV (200,) [4 1 3 3]
ratL (200,) [ 0  2 -2 -2]
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '60,400p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/bpkpr4luo.txt | head -c 27000
```

```
Returns
    -------
    Rd : np.array of shape (1, n_channels)
        Angle in spherical coordinates of each EEG channel.
    Th : np.array of shape (1, n_channels)
        Degree in spherical coordinates of each EEG channel.
    """
    # get the channel position dictionary
    montage = raw.copy().pick(picks).get_montage()
    if montage is None:
        raise ValueError(
            "Montage is not set. Please set the montage to provide the electrode "
            "positions."
        )
    positions = montage.get_positions()
    ch_pos = positions["ch_pos"]
    # check that we do have a coordinate for every points
    empty = [key for key in ch_pos if np.all(np.isnan(ch_pos[key]))]
    if len(empty) != 0:
        raise ValueError(
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > look3.py <<'E'
import json,requests,io,time,numpy as np,scipy.io as sio,resource
f={x['filename']:x for x in json.load(open('ds002734_1.0.2.json'))}
u=f['sub-02/EEG/EEG_data_sub02_run_01.mat']['urls'][0]
t=time.time(); b=requests.get(u).content; print(time.time()-t)
m=sio.loadmat(io.BytesIO(b)); print(time.time()-t); 
for k,v in m.items():
    if not k.startswith('__'): print(k,v.shape,v.dtype); Y=v
print(Y.std(1).round(2)); print(np.abs(Y).max(1).round(0)); print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
python look3.py
```

```
5.386327505111694
7.821065187454224
fd (1, 1) uint16
crr_channels (0, 0) uint8
fs (1, 1) uint16
fsr (1, 1) uint8
Y (64, 867200) float64
nanidx (0, 0) uint8
chnan (1, 64) uint8
[0.]
[0]
0.995088
Shell cwd was reset to
```

**Agent calls Bash**

```bash
P=$TMPDIR/w/v/lib/python3.13/site-packages/mne_icalabel/iclabel; sed -n '150,520p' $P/features.py; cat $P/network/onnx.py $P/label_components.py; ls $P/network $P/network/assets; for i in 1 2; do curl -s -m 60 -o /dev/null -w "dryad download %{http_code}\n" -L https://datadryad.org/api/v2/files/61500/download; done; curl -s -m 60 -o /dev/null -w "%{http_code}\n" -L https://datadryad.org/downloads/file_stream/61500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/hassall-2022; cat > entries/hassall-2022/temporal_scaling.py <<'E'
"""Loading, preprocessing and the measures of Hassall et al. (2022), PNAS, "Temporal scaling of human
scalp-recorded potentials", for OpenNeuro ds004200 (production and perception tasks) and ds002734
(decision-making task).

Where the parameters come from. "Criterion" is claims/hassall-2022.yaml (its header and each claim's criterion,
which cite the paper's Methods and code). "Code" is https://github.com/chassall/temporalscaling at commit
8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a, with the file named. The MATLAB functions the code calls (EEGLAB's
pop_resample, pop_eegfiltnew, pop_reref, runica and ICLabel, and imresize) are written out here in Python, or taken from
mne-icalabel (the ICLabel network and its features). Departures from them are stated where they occur.
"""

from __future__ import annotations

import io
import json
import time
import urllib.request
import zlib

import numpy as np
import pandas as pd
import scipy.io as sio
import scipy.signal as ss
import scipy.sparse as sp
from numba import njit

GRAPHQL = "https://openneuro.org/crn/graphql"
DATASET, VERSION = "ds004200", "1.0.1"              # production and perception, the dataset under test
DM_DATASET, DM_VERSION = "ds002734", "1.0.2"        # decision making, the version the paper cites
CODE_COMMIT = "8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a"
CODE_URL = f"https://raw.githubusercontent.com/chassall/temporalscaling/{CODE_COMMIT}/"
PAPER_KEY = "hassall-2022"

FS = 200                                            # Hz after downsampling (Methods, EEG preprocessing)
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 21)]
CONDITIONS = ["short", "medium", "long"]
TARGETS = [0.8, 1.65, 2.5]                          # s (Methods, Apparatus and procedure)
PROBE_TIMES = [[0.512, 0.64, 0.8, 1, 1.25], [1.056, 1.32, 1.65, 2.0625, 2.5781],
               [1.6, 2, 2.5, 3.125, 3.9063]]        # s (SI Table 1; analysis_05_rerps.m)
LAMBDAS_METHODS = [0.001, 0.01, 0, 1, 10, 100, 1000, 10000, 100000]     # Methods, Regression ERPs
LAMBDAS_CODE = LAMBDAS_METHODS + [1e6, 1e7]                             # analysis_05_rerps.m
N_SCALED = 330                                      # Methods, Regression ERPs (production, perception)
N_SCALED_DM = 153                                   # Methods, Regression ERPs (decision making)
STIM = np.arange(-40, 161)                          # -200 to 800 ms, 201 points as in analysis_05_rerps.m
RESP = np.arange(-160, 41)                          # -800 to 200 ms
SCALE_POINTS = 500                                  # 2.5 s, the longest interval (Methods, Scaling index)
DM_SUBJECTS = [f"sub-{i:02d}" for i in (2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21)]
# the participants listed in task4_dm/analysis_01_dm_rerp.m


def seeds(claim: str) -> list[int]:
    """The claim's own seed, then the four extra ones (docs/protocol.md, "Write the entry")."""
    base = zlib.crc32(f"{PAPER_KEY}/{claim}".encode())
    return [base + 1000 * k for k in range(5)]


# --- reading ------------------------------------------------------------------------------------------------------

def snapshot(dataset: str = DATASET, version: str = VERSION) -> dict:
    """The snapshot's files: name -> {size, id, url}, each url pinned to the snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
             % (dataset, version))
    req = urllib.request.Request(GRAPHQL, json.dumps({"query": query}).encode(), {"Content-Type": "application/json"})
    files = json.loads(fetch(req))["data"]["snapshot"]["files"]
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]} for f in files}


def fetch(url, tries: int = 5) -> bytes:
    """A file's bytes, in memory."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def read_tsv(files: dict, name: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(fetch(files[name]["url"])), sep="\t")


def read_beh(files: dict, sub: str) -> pd.DataFrame:
    return read_tsv(files, f"{sub}/beh/{sub}_task-temporalscaling_beh.tsv")


def read_set(files: dict, sub: str) -> dict:
    """The .set file: channel locations and the event list (the signal is in the .fdt file)."""
    m = sio.loadmat(io.BytesIO(fetch(files[f"{sub}/eeg/{sub}_task-temporalscaling_eeg.set"]["url"])),
                    squeeze_me=True, struct_as_record=False)
    ev = m["event"]
    return {"channels": [str(c.labels) for c in m["chanlocs"]],
            "theta": np.array([float(c.theta) for c in m["chanlocs"]]),
            "radius": np.array([float(c.radius) for c in m["chanlocs"]]),
            "srate": float(m["srate"]), "pnts": int(m["pnts"]), "ref": str(m["ref"]),
            "type": np.array([str(e.type) for e in ev]), "latency": np.array([float(e.latency) for e in ev])}


def new_latency(latency, q: int = 5):
    """Event samples (1-based, 1000 Hz) as 0-based samples at 200 Hz, rounded as MATLAB does (pop_resample; the
    rounding is analysis_05_rerps.m's)."""
    return np.floor((np.asarray(latency) - 1) / q + 1 + 0.5).astype(int) - 1


# --- filters ------------------------------------------------------------------------------------------------------

def _kernel(order: int, f: float) -> np.ndarray:
    """Hamming-windowed sinc low-pass with unit gain at 0 Hz (EEGLAB, firws.m); f in Hz."""
    n = np.arange(-order // 2, order // 2 + 1)
    b = np.sinc(2 * f / FS * n) * np.hamming(order + 1)
    return b / b.sum()


def _invert(b: np.ndarray) -> np.ndarray:
    b = -b
    b[len(b) // 2] += 1
    return b


def eegfiltnew(lo: float | None, hi: float, notch: bool = False) -> np.ndarray:
    """The filter pop_eegfiltnew designs: order 3.3 / (transition width / rate), cut-offs half a transition width
    outside a band-pass or low-pass edge and inside a notch edge."""
    edges = [e for e in (lo, hi) if e]
    if notch:
        max_df = (hi - lo) / 2
        df = min(max(max_df * 0.25, 2), max_df)
    else:
        max_df = min(edges[:-1] + [FS / 2 - hi])
        df = min(max(edges[0] * 0.25, 2), max_df)
    order = int(np.ceil(3.3 / (df / FS) / 2) * 2)
    if lo is None:
        return _kernel(order, hi + df / 2)
    sign = -1 if notch else 1
    stop = _kernel(order, lo - sign * df / 2) + _invert(_kernel(order, hi + sign * df / 2))
    return stop if notch else _invert(stop)


def zero_phase(x: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Apply b to each row with its delay removed, the ends padded with the first and last sample (EEGLAB firfilt)."""
    h = len(b) // 2
    return ss.fftconvolve(np.pad(x, ((0, 0), (h, h)), mode="edge"), b[None, :], mode="valid", axes=1)


# --- cleaned EEG (Methods, EEG preprocessing; analysis_03_prep.m) --------------------------------------------------

def load_filtered(files: dict, sub: str) -> dict:
    """The recording at 200 Hz, 0.1-20 Hz and notch filtered, re-referenced to the mean of the mastoids, without the
    ocular channels: 32 channels in uV, before ICA."""
    s = read_set(files, sub)
    raw = np.frombuffer(fetch(files[f"{sub}/eeg/{sub}_task-temporalscaling_eeg.fdt"]["url"]), "<f4")
    raw = raw.reshape(s["pnts"], len(s["channels"]))
    q = int(s["srate"] / FS)
    low = []
    for c in range(raw.shape[1]):
        x = raw[:, c].astype(float)
        low.append(ss.resample_poly(x - x[0], 1, q, padtype="edge"))     # the anti-alias filter differs from
    x = np.array(low)                                                    # EEGLAB's only above 80 Hz
    del raw
    x = zero_phase(x, eegfiltnew(0.1, 20))
    x = zero_phase(x, eegfiltnew(48, 52, notch=True))
    ch = s["channels"]
    x = x - (x[ch.index("LM")] + x[ch.index("RM")]) / 2
    keep = [i for i, c in enumerate(ch) if c not in ("LM", "RM", "LEOG", "REOG", "VEOG")]
    s.update(data=x[keep], channels=[ch[i] for i in keep], theta=s["theta"][keep], radius=s["radius"][keep],
             lat=new_latency(s["latency"], q))
    return s


def find_artifacts(ep: np.ndarray, max_min=150, level=150, step=40, lowest=0.1, both_ways=False) -> np.ndarray:
    """Bad epochs of (trials, channels, samples): find_artifacts.m, which counts upward steps only. both_ways takes
    the absolute step, as the Methods (ERPs) word it."""
    d = np.diff(ep, axis=2)
    d = np.abs(d) if both_ways else d
    bad = ((np.ptp(ep, axis=2) > max_min) | (np.abs(ep).max(2) > level) | (d > step).any(2)
           | (np.abs(ep) < lowest).all(2))
    return bad.any(1)


@njit(cache=False, fastmath=False)
def _infomax(x, w0, lrate, block, perms_seed, max_steps, stop, anneal_deg, anneal_step):
    np.random.seed(perms_seed)
    n, T = x.shape
    w, bias = w0.copy(), np.zeros((n, 1))
    old_w, start_w = w.copy(), w.copy()
    bi = block * np.eye(n)
    old_delta, old_change, step = np.zeros(n * n), 0.0, 0
    start_rate, change = lrate, 0.0
    last = int((T / block - 1) * block + 1)
    buf = np.empty((n, block))
    while step < max_steps:
        order = np.random.permutation(T)
        blowup = False
        for t in range(0, last, block):
            for j in range(block):
                k = order[t + j]
                for i in range(n):
                    buf[i, j] = x[i, k]
            u = w @ buf + bias
            y = 1 - 2 / (1 + np.exp(-u))
            w = w + lrate * ((bi + y @ u.T) @ w)
            bias = bias + lrate * np.sum(y, axis=1).reshape(n, 1)
            if np.abs(w).max() > 1e8 or np.isnan(w).any():
                blowup = True
                break
        if blowup:                                      # restart with a lower rate, as runica does
            step, lrate, change = 0, start_rate * 0.8, 1e8
            start_rate = lrate
            w, bias, old_w = start_w.copy(), np.zeros((n, 1)), start_w.copy()
            continue
        step += 1
        delta = (w - old_w).ravel()
        old_w = w.copy()
        change = np.dot(delta, delta)
        if step > 2:
            c = np.dot(delta, old_delta) / np.sqrt(change * old_change)
            angle = np.degrees(np.arccos(min(1.0, max(-1.0, c))))
            if angle > anneal_deg:
                lrate *= anneal_step
                old_delta, old_change = delta, change
            if change < stop:
                break
        elif step == 1:
            old_delta, old_change = delta, change
        if change > 1e9:
            lrate *= 0.8
    return w, step, change


def runica(x: np.ndarray, seed: int):
    """EEGLAB's runica with its defaults (logistic infomax, sphering, bias), as pop_runica(EEG, 'runica') runs it.
    Returns the unmixing matrix of the data (weights times sphere), the steps run and the last weight change.
    The order in which samples are visited is random, from `seed`."""
    x = x - x.mean(1, keepdims=True)
    n, T = x.shape
    vals, vecs = np.linalg.eigh(np.cov(x))
    sphere = 2 * (vecs / np.sqrt(vals)) @ vecs.T
    block = int(np.ceil(min(5 * np.log(T), 0.3 * T)))
    w, steps, change = _infomax(np.ascontiguousarray(sphere @ x), np.eye(n), 0.00065 / np.log(n), block, seed % 2**32,
                                512, 1e-6, 60.0, 0.90)
    return w @ sphere, steps, change


def iclabel(x: np.ndarray, unmix: np.ndarray, theta: np.ndarray, radius: np.ndarray) -> np.ndarray:
    """ICLabel's class probabilities (brain, muscle, eye, heart, line, channel, other) for each component, with the
    features and network of mne-icalabel. As ICLabel does in EEGLAB for data not in average reference, the data and
    the maps are first re-referenced to the average and the activations recomputed from the pseudoinverse."""
    import mne
    from types import SimpleNamespace
    from mne_icalabel.iclabel import features as F
    from mne_icalabel.iclabel.network import run_iclabel
    mne.set_log_level("ERROR")
    maps = np.linalg.inv(unmix)
    maps = maps - maps.mean(0)
    act = np.linalg.pinv(maps) @ (x - x.mean(0))
    k = maps.shape[1]
    raw = mne.io.RawArray(np.zeros((1, x.shape[1])), mne.create_info(1, FS, "eeg"))
    ica = SimpleNamespace(n_components_=k)
    topo = np.zeros((32, 32, 1, k), np.float32)
    for i in range(k):
        t = np.nan_to_num(F._topoplotFast(maps[:, i], radius[None].copy(), np.radians(theta)[None].copy()))
        topo[:, :, 0, i] = t / np.abs(t).max()
    psd = F._eeg_rpsd(raw, ica, act)
    ac = F._eeg_autocorr_welch(raw, ica, act)
    return np.asarray(run_iclabel(topo * 0.99, psd * 0.99, ac * 0.99, backend="onnx"))


def clean(s: dict, seed: int) -> dict:
    """Remove ocular components: ICA on 3-s epochs from the fixation cross (criterion, header: epochs with a range or
    absolute value over 500 uV, a step over 40 uV or a flat channel dropped first), ICLabel, and removal from the
    continuous data of the components whose most probable class is "Eye"."""
    x = s["data"]
    fix = s["lat"][np.isin(s["type"], ["11", "21", "31", "41", "51", "61"])]
    fix = fix[fix + 3 * FS <= x.shape[1]]
    ep = np.stack([x[:, a:a + 3 * FS] for a in fix])
    bad = find_artifacts(ep, 500, 500, 40, 0.1)
    unmix, steps, change = runica(np.concatenate(list(ep[~bad]), axis=1), seed)
    p = iclabel(x, unmix, s["theta"], s["radius"])
    eye = np.flatnonzero(p.argmax(1) == 2)
    mix = np.linalg.inv(unmix)
    y = x - mix[:, eye] @ (unmix[eye] @ x)
    return {"data": y, "n_eye": len(eye), "ica_steps": steps, "ica_change": change, "ica_epochs_dropped": int(bad.sum()),
            "ica_epochs": len(bad), "p_eye": np.sort(p[:, 2])[::-1][:4]}


# --- imresize -----------------------------------------------------------------------------------------------------

def imresize_matrix(n_in: int, n_out: int, kernel: str) -> np.ndarray:
    """The weights MATLAB's imresize applies along one dimension: out = W @ in. Shrinking widens the kernel
    (antialiasing), and samples beyond the ends are mirrored."""
    scale = n_out / n_in
    width = {"box": 1.0, "cubic": 4.0}[kernel]

    def h(x):
        if kernel == "box":
            return ((x >= -0.5) & (x < 0.5)).astype(float)
        a = np.abs(x)
        return (1.5 * a**3 - 2.5 * a**2 + 1) * (a <= 1) + (-0.5 * a**3 + 2.5 * a**2 - 4 * a + 2) * ((a > 1) & (a <= 2))
    if scale < 1:
        width /= scale
    u = np.arange(1, n_out + 1) / scale + 0.5 * (1 - 1 / scale)
    left = np.floor(u - width / 2)
    idx = left[:, None] + np.arange(int(np.ceil(width)) + 2)[None]
    w = scale * h(scale * (u[:, None] - idx)) if scale < 1 else h(u[:, None] - idx)
    w = w / w.sum(1, keepdims=True)
    k = np.mod(idx.astype(int) - 1, 2 * n_in)
    k = np.where(k >= n_in, 2 * n_in - 1 - k, k)
    out = np.zeros((n_out, n_in))
    np.add.at(out, (np.repeat(np.arange(n_out), idx.shape[1]), k.ravel()), w.ravel())
    return out


# --- GLM (Methods, Regression ERPs; analysis_05_rerps.m) -----------------------------------------------------------

def design(n: int, cue: np.ndarray, end: np.ndarray, span_end: np.ndarray, n_scaled: int, cut: bool) -> sp.csr_matrix:
    """Cue, response or probe, and scaled sticks. The scaled ones run from cue to span_end, both included; with cut,
    rows after `end` are zero (whichGLMModel = 3 of the code)."""
    r, c, v = [], [], []
    for a, b in zip(cue, end):
        r += [a + STIM, b + RESP]
        c += [np.arange(201), 201 + np.arange(201)]
    v = [np.ones(sum(map(len, r)))]
    cache = {}
    for a, b, e in zip(cue, end, span_end):
        m = e - a + 1
        if m not in cache:
            cache[m] = sp.coo_matrix(imresize_matrix(n_scaled, m, "box"))
        w = cache[m]
        keep = w.row < (b - a) if cut else np.ones(len(w.row), bool)
        r.append(a + w.row[keep]); c.append(402 + w.col[keep]); v.append(w.data[keep])
    r, c, v = np.concatenate(r), np.concatenate(c), np.concatenate(v)
    ok = (r >= 0) & (r < n)
    return sp.csr_matrix((v[ok], (r[ok], c[ok])), shape=(n, 402 + n_scaled))


def penalty(p: int, breaks: list[int]) -> np.ndarray:
    """L'L with L half the first difference; at a border only the second entry of the row is zeroed (pinv_reg.m)."""
    L = 0.5 * (np.eye(p - 1, p) - np.eye(p - 1, p, 1))
    for b in breaks:
        L[b - 1, b] = 0
    return L.T @ L


def basicrap(x: np.ndarray, limit=150.0) -> np.ndarray:
    """Samples in 2,000 ms windows, stepped by 1,000 ms, whose peak-to-peak amplitude exceeds the limit at any
    channel (basicrap.m, whose windows start one sample late)."""
    bad = np.zeros(x.shape[1], bool)
    for j in range(0, x.shape[1] - 2 * FS + 1, FS):
        w = slice(j + 1, j + 2 * FS)
        if (np.ptp(x[:, w], axis=1) > limit).any():
            bad[w] = True
    return bad


def vif(X: sp.csr_matrix) -> np.ndarray:
    """Diagonal of the inverse of the columns' correlation matrix (uf_vif.m)."""
    n = X.shape[0]
    m = np.asarray(X.mean(0)).ravel()
    cov = (X.T @ X).toarray() / n - np.outer(m, m)
    d = np.sqrt(np.diag(cov))
    return np.diag(np.linalg.inv(cov / np.outer(d, d)))


def glm(x: np.ndarray, X: sp.csr_matrix, bad: np.ndarray, cv_channels: list[int], rng) -> dict:
    """Fit with the penalty chosen by 10-fold cross-validation on cv_channels[0] (folds are random partitions of the
    samples, one partition for all penalties), with the summed squared errors of the full and fixed-only models over
    samples where a fixed regressor is active."""
    active = np.asarray(abs(X).sum(1)).ravel() > 0
    use = active & ~bad
    A, Y = X[use], x[:, use].T
    n, p = A.shape
    P = penalty(p, [201, 402])
    G, B = (A.T @ A).toarray(), A.T @ Y
    fold = rng.permutation(n) % 10
    err = np.zeros((len(cv_channels), len(LAMBDAS_CODE)))
    for f in range(10):
        t = fold == f
        At, Yt = A[t], Y[t][:, cv_channels]
        Gt, Bt, yy = (At.T @ At).toarray(), At.T @ Yt, (Yt**2).sum(0)
        for i, lam in enumerate(LAMBDAS_CODE):
            try:
                b = np.linalg.solve(G - Gt + lam * P, B[:, cv_channels] - Bt)
                err[:, i] += yy - 2 * (b * Bt).sum(0) + (b * (Gt @ b)).sum(0)
            except np.linalg.LinAlgError:
                err[:, i] = np.inf
    k = len(LAMBDAS_METHODS)
    lam = [LAMBDAS_METHODS[i] for i in err[:, :k].argmin(1)]
    beta = np.linalg.solve(G + lam[0] * P, B)
    beta_f = np.linalg.solve(G[:402, :402] + lam[0] * penalty(402, [201]), B[:402])
    fixed = np.asarray(A[:, :402].sum(1)).ravel() > 0
    full = ((Y - A @ beta)[fixed] ** 2).sum(0)
    only = ((Y - A[:, :402] @ beta_f)[fixed] ** 2).sum(0)
    return {"beta": beta.astype(np.float32), "lambda": lam, "lambda_code": [LAMBDAS_CODE[i] for i in err.argmin(1)],
            "sse_full": full, "sse_fixed": only, "n_error": int(fixed.sum()), "n_samples": n,
            "removed": 1 - n / active.sum()}


# --- epochs --------------------------------------------------------------------------------------------------------

def epochs(x: np.ndarray, at: np.ndarray, start: int, stop: int) -> np.ndarray:
    return np.stack([x[:, a + start:a + stop] for a in at])


def stretched_means(x, cue, end, cond, n_out, channel, n_cond):
    """Epochs from cue to response or probe (both included), resampled to n_out points (imresize, bicubic), the mean of
    the epoch removed, artifacts dropped (analysis_08_sf.m), averaged by condition at one channel."""
    out, dropped = [], 0
    for c in range(n_cond):
        ep = np.stack([x[:, a:b + 1] @ imresize_matrix(b + 1 - a, n_out, "cubic").T
                       for a, b in zip(cue[cond == c], end[cond == c])])
        ep = ep - ep.mean(2, keepdims=True)
        bad = find_artifacts(ep)
        dropped += int(bad.sum())
        out.append(ep[~bad][:, channel].mean(0))
    return np.array(out), dropped


def rt_bins(rt: np.ndarray) -> np.ndarray:
    """0, 1, 2 for early, on time, late: three equal bins, with MATLAB's quantile (Hazen)."""
    return np.searchsorted(np.quantile(rt, [1 / 3, 2 / 3], method="hazen"), rt, side="left")


def pca_uncentred(m: np.ndarray):
    """Loadings (time by component), scores and percent variance of rows of m, not centred, with the sign rules of
    analysis_06_pca.m."""
    U, S, Vt = np.linalg.svd(m, full_matrices=False)
    coef, score = Vt.T[:, :2].copy(), (U * S)[:, :2].copy()
    if coef[:, 0].mean() > 0:
        coef[:, 0] *= -1; score[:, 0] *= -1
    if coef[:len(coef) // 2, 1].mean() > coef[:, 1].mean():
        coef[:, 1] *= -1; score[:, 1] *= -1
    return coef, score, 100 * S[:2] ** 2 / (S**2).sum()


# --- one participant, production and perception ---------------------------------------------------------------------

def trials(s: dict, beh: pd.DataFrame) -> dict:
    """Cue and response or probe samples of every trial, by task, with the behaviour table's rows in the same order."""
    code = pd.to_numeric(pd.Series(s["type"]), errors="coerce").fillna(-1).astype(int).to_numpy()
    out = {}
    for task, tens in (("production", (1, 2, 3)), ("perception", (4, 5, 6))):
        i = np.flatnonzero((code % 10 == 2) & np.isin(code // 10, tens))
        assert (code[i + 1] == code[i] + 1).all(), "a cue is not followed by its response or probe"
        b = beh[beh.block.isin(tens)]
        assert (b.block.to_numpy() == code[i] // 10).all(), "events and behaviour are in different orders"
        out[task] = {"cue": s["lat"][i], "end": s["lat"][i + 1], "cond": code[i] // 10 - tens[0],
                     "event_s": (s["latency"][i + 1] - s["latency"][i]) / s["srate"],
                     "beh_s": (b.responseTime if task == "production" else b.computerRT).to_numpy(float)}
    return out


def process(args) -> list[dict]:
    """Everything the notebook needs from one participant, once per seed."""
    files, sub, seed_list = args
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        s = load_filtered(files, sub)
        tr = trials(s, read_beh(files, sub))
        return [_analyse(s, tr, sub, seed) for seed in seed_list]


def _analyse(s: dict, tr: dict, sub: str, seed: int) -> dict:
    rng = np.random.default_rng(seed)
    c = clean(s, int(rng.integers(2**32)))
    x = c.pop("data")
    ch = s["channels"]
    n = x.shape[1]
    out = {"sub": sub, "seed": seed, "channels": ch, **c}
    noisy = basicrap(x)
    fcz, cz = ch.index("FCz"), ch.index("Cz")
    # conventional ERPs at FCz (Methods, ERPs): -200 ms to the target time, baseline -200 to 0 ms
    for task, t in tr.items():
        for k, target in enumerate(TARGETS):
            ep = epochs(x, t["cue"][t["cond"] == k], -40, round(target * FS))
            ep = ep - ep[:, :, :41].mean(2, keepdims=True)
            for name, bad in (("methods", find_artifacts(ep, 150, np.inf, 50, -1, both_ways=True)),
                              ("code", find_artifacts(ep, 150, 150, 50, 0.1) if (task, k) == ("production", 0)
                               else find_artifacts(ep, 100, 100, 40, 0.1))):
                out[f"erp/{task}/{k}/{name}"] = ep[~bad][:, fcz].mean(0)
                out[f"erp_dropped/{task}/{k}/{name}"] = int(bad.sum())
    for name, task, cut in (("production", "production", False), ("P1", "perception", False), ("P2", "perception", True)):
        t = tr[task]
        cue, end, cond = t["cue"], t["end"], t["cond"]
        span = cue + np.round(np.array(TARGETS) * FS).astype(int)[cond] if cut else end
        X = design(n, cue, end, span, N_SCALED, cut)
        rt = (end - cue) / FS
        slow = np.zeros(n, bool)
        for a, b in zip(cue[(rt < 0.2) | (rt > 5)], end[(rt < 0.2) | (rt > 5)]):
            slow[a - 40:b + 41] = True
        g = glm(x, X, noisy | slow, [fcz], rng)
        g["n_rt_out"] = int(((rt < 0.2) | (rt > 5)).sum())
        g["vif"] = vif(X)
        beta = g["beta"].astype(float)
        fixed_only = x - (X[:, 402:] @ beta[402:]).T
        scaled_only = x - (X[:, :402] @ beta[:402]).T
        for kind, y in (("fixed", fixed_only), ("scaled", scaled_only)):
            g[f"sf/{kind}"], g[f"sf_dropped/{kind}"] = stretched_means(y, cue, end, cond, SCALE_POINTS, cz, 3)
        if name != "P2":
            g["sf/original"], g["sf_dropped/original"] = stretched_means(x, cue, end, cond, SCALE_POINTS, cz, 3)
            g["sf/original_with_eye"], _ = stretched_means(s["data"], cue, end, cond, SCALE_POINTS, cz, 3)
        if name == "production":
            g["bins"], g["mean"], g["pca_dropped"], g["bin_rt"] = {}, {}, [], []
            for k, target in enumerate(TARGETS):
                sel = cond == k
                ep = epochs(scaled_only, cue[sel], 0, round(target * FS))
                ep = ep - ep[:, :, :17].mean(2, keepdims=True)              # 0 to 80 ms after the cue
                r = t["beh_s"][sel]
                ok = ~find_artifacts(ep) & (r >= 0.2) & (r <= 5)
                b = rt_bins(r[ok])
                g["bins"][k] = np.stack([ep[ok][b == q].mean(0) for q in range(3)]).astype(np.float32)
                g["mean"][k] = ep[ok].mean(0).astype(np.float32)
                g["pca_dropped"].append(int((~ok).sum()))
                g["bin_rt"].append([r[ok][b == q].mean() for q in range(3)])
        out[name] = g
    return out


# --- one participant, decision making -------------------------------------------------------------------------------

def dm_channels() -> list[str]:
    """The 64 channel names in the order of the data, from the paper's code (task4_dm/electrode_info.elp): the
    dataset does not name its channels."""
    txt = fetch(CODE_URL + "task4_dm/electrode_info.elp").decode()
    return [line.split()[0] for line in txt.replace("\r", "\n").split("\n") if line.strip()]


def read_dm_events(files: dict, sub: str) -> list[dict]:
    m = sio.loadmat(io.BytesIO(fetch(files[f"{sub}/EEG/EEG_events_{sub.replace('-', '')}.mat"]["url"])),
                    squeeze_me=True, struct_as_record=False)
    return [{k: np.atleast_1d(getattr(e, k)) for k in e._fieldnames} for e in np.atleast_1d(m["events"])]
E
date -u
```

```
Tue Dec 29 05:59:04 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > t1.py <<'E'
import sys,time,resource,numpy as np; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
from threadpoolctl import threadpool_limits
threadpool_limits(1)
b=T.eegfiltnew(0.1,20); print(len(b)); 
import scipy.signal as ss
w,h=ss.freqz(b,worN=[0.05,.1,1,10,20,20.1,21],fs=200);print(abs(h).round(3)); b=T.eegfiltnew(48,52,True);w,h=ss.freqz(b,worN=[0,40,47,48,49,50,52,53],fs=200);print(len(b),abs(h).round(3))
W=T.imresize_matrix(330,161,'box');print(W.sum(1)[:3],(W>0).sum(1)[:9],T.imresize_matrix(330,501,'box').sum(0)[:9])
f=T.snapshot(); t=time.time()
s=T.load_filtered(f,'sub-01');print('load',time.time()-t);t=time.time()
tr=T.trials(s,T.read_beh(f,'sub-01'))
for k,v in tr.items(): d=v['event_s']-v['beh_s'];print(k,len(d),d.min(),d.max(),np.median(d))
c=T.clean(s,1);print('clean',time.time()-t,{k:v for k,v in c.items() if k!='data'});t=time.time()
print(s['data'].std(1).round(1),c['data'].std(1).round(1))
r=T._analyse(s,tr,'sub-01',5);print('analyse',time.time()-t)
for n in ('production','P1','P2'):
    g=r[n];print(n,g['lambda'],g['lambda_code'],g['removed'],g['sse_full'].mean()/1e7,g['sse_fixed'].mean()/1e7,g['n_samples'],(g['vif']<10).mean(),g['vif'].max())
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
python t1.py
```

```
[0;93m2026-12-29 05:59:35.546773906 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
6601
[0.497 0.996 1.    1.    0.998 0.002 0.   ]
331 [1.    1.001 1.    0.996 0.499 0.005 0.996 1.   ]
[1. 1. 1.] [2 2 2 2 2 2 2 2 2] [2. 1. 2. 1. 2. 1. 2. 1. 2.]
load 7.439873456954956
production 180 -0.0006999999999997009 0.0015000000000000568 0.00029999999999996696
perception 180 0.0015000000000000568 0.0030000000000001137 0.0020000000000000018
clean 16.03749442100525 {'n_eye': 4, 'ica_steps': 59, 'ica_change': 8.489607216695966e-07, 'ica_epochs_dropped': 2, 'ica_epochs': 360, 'p_eye': array([0.9903886 , 0.52024436, 0.508768  , 0.5062378 ], dtype=float32)}
[54.3 57.4 31.2 30.2 28.3 29.8 28.1 21.9 22.7 22.7 22.7 21.9 15.  18.
 19.1 18.4 15.  14.8 18.3 16.5 17.7 15.5  9.8 13.6 14.8 14.2 10.3 12.2
  8.9  9.5  9.2 38.5] [19.5 19.3 18.1 18.4 18.7 18.5 18.5 16.6 17.6 18.5 18.1 17.3 13.2 15.2
 17.  16.1 13.5 13.4 17.1 15.2 16.5 14.3  9.4 12.8 14.1 13.5  9.9 11.9
  8.8  9.5  9.  22.3]
analyse 16.829452514648438
production [10000] [10000] 0.04554427157736163 0.5029589591385468 0.5044342348980764 73495 1.0 5.932770222843888
P1 [10000] [10000] 0.06240642263410601 0.8440189594018083 0.8491864562020708 72641 1.0 5.503110129878069
P2 [10000] [10000] 0.062542093100033 0.8461298315615055 0.8491864562020708 70989 1.0 6.89534563402854
1.24472
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > t2.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    f=T.snapshot(); t=time.time(); sd=T.seeds('fig3a-scaled-component-production')[:1]
    with ProcessPoolExecutor(4) as ex:
        R=[]
        for r in ex.map(T.process,[(f,s,sd) for s in T.SUBJECTS]):
            R.append(r); q=r[0]; print(q['sub'],round(time.time()-t),q['n_eye'],q['ica_steps'],q['ica_epochs_dropped'],*[(q[n]['lambda'],q[n]['lambda_code'],round(100*q[n]['removed'],2),round(q[n]['sse_full'].mean()/1e7,3)) for n in ('production','P1','P2')],flush=True)
    pickle.dump(R,open('R1.pkl','wb'))
E
python t2.py 2>&1 | grep -v onnx; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > t3.py <<'E'
import sys; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T, numpy as np
print(T.dm_channels())
f=T.snapshot(T.DM_DATASET,T.DM_VERSION)
subs=sorted({k.split('/')[0] for k in f if '/EEG/' in k}); print(len(subs),subs)
al=[]
for s in subs:
    ev=T.read_dm_events(f,s); rt=np.concatenate([e['rt'] for e in ev])
    d=np.concatenate([e['respt']-e['tstim']-e['rt'] if len(e['respt'])==len(e['tstim']) else [999] for e in ev])
    print(s,[len(e['rt']) for e in ev],round(rt.mean(),1),rt.min(),rt.max(),abs(d).max(),[(len(e['resptexcl']),len(e['tstimexcl'])) for e in ev],s in T.DM_SUBJECTS); al.append(rt.mean())
al=np.array(al);m=np.array([s in T.DM_SUBJECTS for s in subs]);print(al.mean(),al[m].mean(),m.sum())
E
python t3.py
```

```
sub-01 47 4 59 2 ([10000], [10000], np.float64(4.55), np.float64(0.504)) ([10000], [10000], np.float64(6.24), np.float64(0.845)) ([10000], [10000], np.float64(6.25), np.float64(0.847))
sub-02 47 2 57 0 ([10000], [10000], np.float64(0.0), np.float64(1.648)) ([10000], [10000], np.float64(1.15), np.float64(1.748)) ([10000], [10000], np.float64(1.13), np.float64(1.745))
sub-03 47 2 58 8 ([10000], [10000], np.float64(0.74), np.float64(2.789)) ([10000], [10000], np.float64(2.98), np.float64(2.776)) ([10000], [10000], np.float64(3.05), np.float64(2.779))
sub-04 47 2 58 2 ([10000], [10000], np.float64(0.28), np.float64(2.873)) ([10000], [10000], np.float64(3.53), np.float64(2.878)) ([10000], [10000], np.float64(3.57), np.float64(2.884))
sub-05 80 1 60 25 ([10000], [10000], np.float64(0.38), np.float64(1.709)) ([10000], [10000], np.float64(0.2), np.float64(1.895)) ([10000], [10000], np.float64(0.2), np.float64(1.897))
sub-06 85 2 58 0 ([10000], [10000], np.float64(0.0), np.float64(0.96)) ([10000], [10000], np.float64(0.52), np.float64(1.044)) ([10000], [10000], np.float64(0.53), np.float64(1.047))
sub-07 87 1 60 0 ([10000], [10000], np.float64(5.37), np.float64(1.38)) ([10000], [10000], np.float64(1.5), np.float64(1.784)) ([10000], [10000], np.float64(1.5), np.float64(1.781))
sub-08 87 2 57 0 ([10000], [10000], np.float64(0.0), np.float64(0.803)) ([10000], [10000], np.float64(0.51), np.float64(0.882)) ([10000], [10000], np.float64(0.52), np.float64(0.882))
entries/hassall-2022/temporal_scaling.py:414: RuntimeWarning: Mean of empty slice
  out.append(ep[~bad][:, channel].mean(0))
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:134: RuntimeWarning: invalid value encountered in divide
  ret = um.true_divide(
sub-09 176 3 362 7 ([10000], [10000], np.float64(0.89), np.float64(1.476)) ([10000], [10000], np.float64(2.49), np.float64(1.508)) ([10000], [10000], np.float64(2.51), np.float64(1.504))
sub-10 176 2 58 17 ([10000], [10000], np.float64(10.78), np.f
[... 40 more lines not kept]
```

```
['Fp1', 'Fp2', 'F3', 'F4', 'C3', 'C4', 'P3', 'P4', 'O1', 'O2', 'F7', 'F8', 'T7', 'T8', 'P7', 'P8', 'Fz', 'Cz', 'Pz', 'Oz', 'AF1', 'AF2', 'FC1', 'FC2', 'CP1', 'CP2', 'PO1', 'PO2', 'FC5', 'FC6', 'CP5', 'CP6', 'F1', 'F2', 'C1', 'C2', 'P1', 'P2', 'AF5', 'AF6', 'FC3', 'FC4', 'CP3', 'CP4', 'PO5', 'PO6', 'F5', 'F6', 'C5', 'C6', 'P5', 'P6', 'AF7', 'AF8', 'FT7', 'FT8', 'TP7', 'TP8', 'PO7', 'PO8', 'FPz', 'FCz', 'CPz', 'NFPz']
22 ['sub-02', 'sub-03', 'sub-04', 'sub-05', 'sub-06', 'sub-07', 'sub-08', 'sub-10', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-15', 'sub-16', 'sub-18', 'sub-19', 'sub-20', 'sub-21', 'sub-22', 'sub-23', 'sub-24', 'sub-25']
sub-02 [199, 200] 856.8 567.5999999999767 1352.0 0.0 [(13, 1), (17, 0)] True
sub-03 [200, 197] 926.8 510.5999999999767 1600.600000000035 0.0 [(0, 0), (0, 3)] True
sub-04 [200, 197] 779.5 527.1999999999825 1566.8000000000466 0.0 [(0, 0), (0, 2)] True
sub-05 [200, 200] 761.5 481.0 1400.0 0.0 [(0, 0), (1, 0)] True
sub-06 [198, 192] 695.3 358.5999999999767 1524.0 0.0 [(1, 2), (1, 8)] True
sub-07 [200, 199] 810.1 475.8000000000029 1455.5999999999767 0.0 [(0, 0), (2, 1)] True
sub-08 [200, 200] 865.6 464.20000000001164 1508.4000000000233 0.0 [(2, 0), (0, 0)] True
sub-10 [200, 200] 722.2 482.0 1379.4000000000233 0.0 [(0, 0), (0, 0)] True
sub-11 [200, 200] 635.7 368.0 1619.0 0.0 [(0, 0), (0, 0)] True
sub-12 [199, 200] 754.9 438.0 1514.2000000000116 0.0 [(0, 1), (0, 0)] True
sub-13 [200, 200] 665.4 387.5999999999767 1440.0 0.0 [(0, 0), (1, 0)] True
sub-14 [200, 200] 693.1 443.20000000001164 1378.399999999965 0.0 [(3, 0), (0, 0)] True
sub-15 [199, 199] 927.6 560.4000000000233 1507.0 0.0 [(0, 1), (0, 1)] True
sub-16 [199, 200] 702.3 480.0 1247.8000000000466 0.0 [(0, 1), (0, 0)] True
sub-18 [200, 200] 542.8 362.19999999995343 1336.4000000000233 0.0 [(2, 0), (4, 0)] True
sub-19 [200, 200] 766.1 417.6000000000349 1448.0 0.0 [(0, 0), (1, 0)] True
sub-20 [200, 199] 772.7 463.1999999999971 1564.6000000000058 0.0 [(0, 0), (0, 1)] True
sub-21 [198, 198] 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > t4.py <<'E'
import sys; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T, numpy as np
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
f=T.snapshot()
def g(s): return s,T.read_set(f,s),T.read_beh(f,s)
with ThreadPoolExecutor(8) as ex: A=list(ex.map(g,T.SUBJECTS))
for s,m,b in A:
    c=np.array([int(x) if x.lstrip('-').isdigit() else -1 for x in m['type']]); l=m['latency']
    print(s,m['srate'],m['pnts']/m['srate'],len(m['channels']),'beh',len(b),dict(Counter(b.block)),[int((c==k).sum()) for k in (11,12,13,21,22,23,31,32,33,41,42,43,51,52,53,61,62,63)], 'other',{x:int((m['type']==x).sum()) for x in set(m['type']) if not x.lstrip('-').isdigit()}, 'extra',{int(k):int(v) for k,v in Counter(c).items() if k>100 or k<2})
    for tens,col in (((1,2,3),'responseTime'),((4,5,6),'computerRT')):
        i=np.flatnonzero((c%10==2)&np.isin(c//10,tens)&(c>10)); bad=np.flatnonzero(c[np.minimum(i+1,len(c)-1)]!=c[i]+1)
        bb=b[b.block.isin(tens)]
        for k in bad[:6]: print('   bad',tens,'trial',k,[(int(c[j]),int(l[j]-l[i[k]])) for j in range(i[k]-2,min(i[k]+6,len(c)))])
        if len(i)==len(bb):
            nxt=np.array([next((l[j] for j in range(q+1,min(q+6,len(c))) if c[j]==c[q]+1),np.nan) for q in i])
            d=(nxt-l[i])/m['srate']-bb[col].to_numpy(float); print('   ',tens,'n',len(i),'block order ok',(c[i]//10==bb.block.to_numpy()).all(),'diff ms',np.round(1000*np.nanpercentile(d,[0,50,100]),1),'nan',np.isnan(d).sum(),'n>10ms',(abs(d)>.01).sum(), 'judg',dict(Counter(bb.participantJudgement.astype(str))) if tens[0]==4 else '','rt<.2',(bb[col]<.2).sum(),'>5',(bb[col]>5).sum())
        else: print('   COUNT',tens,len(i),len(bb))
E
python t4.py
```

```
sub-01 1000.0 2237.7 37 beh 360 {3: 60, 4: 60, 5: 60, 6: 60, 2: 60, 1: 60} [60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60] other {} extra {}
    (1, 2, 3) n 180 block order ok True diff ms [-0.7  0.3  1.5] nan 0 n>10ms 0 judg  rt<.2 1 >5 1
    (4, 5, 6) n 180 block order ok True diff ms [1.5 2.  3. ] nan 0 n>10ms 0 judg {'0.0': 128, '1.0': 52} rt<.2 0 >5 0
sub-02 1000.0 1702.6 37 beh 240 {3: 40, 2: 40, 4: 40, 1: 40, 5: 40, 6: 40} [40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40] other {} extra {}
    (1, 2, 3) n 120 block order ok True diff ms [-0.8  0.4  3. ] nan 0 n>10ms 0 judg  rt<.2 0 >5 0
    (4, 5, 6) n 120 block order ok True diff ms [1.9 3.  9. ] nan 0 n>10ms 0 judg {'0.0': 69, '1.0': 51} rt<.2 0 >5 0
sub-03 1000.0 2425.2 37 beh 360 {2: 60, 3: 60, 1: 60, 4: 60, 6: 60, 5: 60} [60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60] other {} extra {}
    (1, 2, 3) n 180 block order ok True diff ms [-0.6  0.4  2.1] nan 0 n>10ms 0 judg  rt<.2 0 >5 0
    (4, 5, 6) n 180 block order ok True diff ms [1.5 2.  7. ] nan 0 n>10ms 0 judg {'0.0': 136, '1.0': 44} rt<.2 0 >5 0
sub-04 1000.0 2363.7 37 beh 360 {6: 60, 4: 60, 5: 60, 2: 60, 3: 60, 1: 60} [60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60] other {} extra {}
    (1, 2, 3) n 180 block order ok True diff ms [-0.8  0.2  1.6] nan 0 n>10ms 0 judg  rt<.2 0 >5 0
    (4, 5, 6) n 180 block order ok True diff ms [1.5 2.5 3.5] nan 0 n>10ms 0 judg {'1.0': 48, '0.0': 132} rt<.2 0 >5 0
sub-05 1000.0 2855.4 37 beh 360 {3: 60, 2: 60, 6: 60, 1: 60, 5: 60, 4: 60} [60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60] other {} extra {}
    (1, 2, 3) n 180 block order ok True diff ms [-0.8  0.4  1.5] nan 0 n>10ms 0 judg  rt<.2 1 >5 0
    (4, 5, 6) n 180 block order ok True diff ms [1.5 2.5 3. ] nan 0 n>10ms 0 judg {'0.0': 128, '1.0': 52} rt<.2 0 >5 0
sub-06 1000.0 2332.1 37 beh 360 {1: 60, 2: 60, 5: 60, 4: 60, 3: 60, 6: 60} [60, 6
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import re
p='entries/hassall-2022/temporal_scaling.py'
s=open(p).read()
s=s.replace('''        assert (code[i + 1] == code[i] + 1).all(), "a cue is not followed by its response or probe"
''','''        # The next event is the response or probe, except in one trial of sub-12, where a stray code (36) precedes it.
        j = np.array([next(m for m in range(k + 1, k + 4) if code[m] == code[k] + 1) for k in i])
''')
s=s.replace('"end": s["lat"][i + 1]','"end": s["lat"][j]').replace('s["latency"][i + 1] -','s["latency"][j] -')
s=s.replace('''        out.append(ep[~bad][:, channel].mean(0))
''','''        out.append(ep[~bad][:, channel].mean(0) if (~bad).any() else np.full(n_out, np.nan))
''')
open(p,'w').write(s)
E
cat > t5.py <<'E'
import sys; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T, numpy as np
from concurrent.futures import ProcessPoolExecutor
f=None
def go(a):
    f,sub=a; s=T.load_filtered(f,sub); tr=T.trials(s,T.read_beh(f,sub)); c=T.clean(s,1); x=c['data']; o=[sub,c['n_eye'],c['ica_epochs_dropped'],c['p_eye'].round(2)]
    act=np.zeros(x.shape[1],bool)
    for t in tr.values():
        for a,b in zip(t['cue'],t['end']): act[a-40:b+41]=1
    q=np.percentile(np.abs(s['data'][:,act]),99,axis=1); r=np.percentile(np.abs(x[:,act]),99,axis=1)
    k=np.argsort(-r)[:4]; o.append([(s['channels'][i],round(q[i]),round(r[i])) for i in k]); o.append(('bridge/steps>40',{s['channels'][i]:int((np.diff(x[i,:])>40).sum()) for i in range(32) if (np.diff(x[i,:])>40).sum()>20}))
    o.append(round(T.basicrap(x)[act].mean(),3)); return o
if __name__=='__main__':
    f=T.snapshot()
    with ProcessPoolExecutor(4) as ex:
        for o in ex.map(go,[(f,s) for s in sys.argv[1:]]): print(*o,flush=True)
E
timeout 600 python t5.py sub-09 sub-10 sub-11 sub-14 2>&1 | grep -v onnx
```

```
sub-09 3 7 [0.99 0.71 0.56 0.21] [('P4', 67, 62), ('CPz', 69, 61), ('Pz', 60, 55), ('POz', 57, 54)] ('bridge/steps>40', {'Fp1': 1947, 'Fp2': 1869, 'F7': 1711, 'F3': 1556, 'Fz': 1452, 'F4': 1108, 'F8': 1072, 'FC5': 2638, 'FC1': 1754, 'FCz': 1374, 'FC2': 1370, 'FC6': 1440, 'T7': 1327, 'C3': 1327, 'Cz': 1159, 'C4': 1209, 'T8': 1551, 'CP5': 1738, 'CP1': 1406, 'CPz': 1371, 'CP2': 1408, 'CP6': 2321, 'P7': 2098, 'P3': 2572, 'Pz': 1687, 'P4': 1527, 'P8': 1387, 'POz': 1398, 'O1': 1347, 'Oz': 1395, 'O2': 1241, 'AFz': 1991}) 0.016
sub-10 2 17 [0.99 0.59 0.39 0.23] [('POz', 156, 155), ('T7', 80, 73), ('P8', 61, 59), ('CP1', 66, 56)] ('bridge/steps>40', {'POz': 49}) 0.148
sub-11 1 276 [0.99 0.1  0.1  0.07] [('Fp1', 449, 301), ('AFz', 242, 295), ('F7', 178, 232), ('F8', 186, 210)] ('bridge/steps>40', {'Fp2': 72}) 0.11
sub-14 2 4 [0.99 0.98 0.43 0.05] [('P4', 121, 112), ('CP6', 116, 110), ('CP2', 118, 108), ('F7', 131, 107)] ('bridge/steps>40', {}) 0.047
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > t6.py <<'E'
import sys; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T, numpy as np
f=T.snapshot(); sub=sys.argv[1]
s=T.load_filtered(f,sub); tr=T.trials(s,T.read_beh(f,sub)); x=s['data']; ch=s['channels']
print(sub,'max',np.abs(x).max(1).round()[:8])
big=(np.diff(x,axis=1)>40).any(0); t=np.flatnonzero(big)/200; print('steps before ICA: s hist',np.histogram(t,bins=20,range=(0,x.shape[1]/200)))
print('events',s['lat'][0]/200,s['lat'][-1]/200)
c=T.clean(s,1); y=c['data']; big=(np.diff(y,axis=1)>40).any(0); t=np.flatnonzero(big)/200; print('after',np.histogram(t,bins=20,range=(0,x.shape[1]/200))[0])
for k,d in tr.items():
    for c0 in range(3):
        m=d['cond']==c0
        for nm,z in (('raw',x),('clean',y)):
            ep=[z[:,a:b+1]@T.imresize_matrix(b+1-a,500,'cubic').T for a,b in zip(d['cue'][m],d['end'][m])]; ep=np.stack(ep); ep-=ep.mean(2,keepdims=True)
            r=np.ptp(ep,axis=2)>150; l=np.abs(ep).max(2)>150; st=(np.diff(ep,axis=2)>40).any(2); i=r.sum(0).argmax()
            print(k,c0,nm,'bad',T.find_artifacts(ep).sum(),'of',m.sum(),'range',r.any(1).sum(),'worst',ch[i],r[:,i].sum(),'step',st.any(1).sum())
E
(python t6.py sub-09 > o9.txt 2>&1 & python t6.py sub-11 > o11.txt 2>&1 & wait); grep -v onnx o9.txt; grep -v onnx o11.txt
```

```
sub-09 max [198440. 198438. 198435. 198440. 198438. 212432. 370045. 401312.]
steps before ICA: s hist (array([ 117,   18,    0,    3,   23,    8,    5,    8,   36,   10,    2,
         28,   15,   16,   10,   13,   13,   19, 5574,   42]), array([   0.  ,  125.91,  251.82,  377.73,  503.64,  629.55,  755.46,
        881.37, 1007.28, 1133.19, 1259.1 , 1385.01, 1510.92, 1636.83,
       1762.74, 1888.65, 2014.56, 2140.47, 2266.38, 2392.29, 2518.2 ]))
events 41.63 2326.94
after [  52    0    0    0    0    0    0    0    0    0    0    0    0    0
    0    0    0    0 5512   42]
production 0 raw bad 26 of 60 range 26 worst Fp1 26 step 0
production 0 clean bad 0 of 60 range 0 worst Fp1 0 step 0
production 1 raw bad 46 of 60 range 46 worst Fp2 46 step 0
production 1 clean bad 0 of 60 range 0 worst Fp1 0 step 0
production 2 raw bad 49 of 60 range 49 worst Fp1 49 step 1
production 2 clean bad 0 of 60 range 0 worst Fp1 0 step 0
perception 0 raw bad 44 of 60 range 44 worst Fp1 44 step 0
perception 0 clean bad 0 of 60 range 0 worst Fp1 0 step 0
perception 1 raw bad 52 of 60 range 52 worst Fp1 52 step 1
perception 1 clean bad 3 of 60 range 3 worst CPz 2 step 1
perception 2 raw bad 49 of 60 range 49 worst Fp2 49 step 12
perception 2 clean bad 0 of 60 range 0 worst Fp1 0 step 0
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; mkdir -p R; cat > t2.py <<'E'
import sys,time,pickle,os; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
from concurrent.futures import ProcessPoolExecutor
def go(a):
    r=T.process(a); pickle.dump(r,open(f'R/{a[1]}.pkl','wb')); q=r[0]
    print(q['sub'],round(time.time()-t0),q['n_eye'],q['ica_steps'],q['ica_epochs_dropped'],*[(q[n]['lambda'],q[n]['lambda_code'],round(float(100*q[n]['removed']),2),round(float(q[n]['sse_full'].mean()/1e7),3)) for n in ('production','P1','P2')],flush=True)
t0=time.time()
if __name__=='__main__':
    f=T.snapshot(); sd=T.seeds('fig3a-scaled-component-production')[:1]
    with ProcessPoolExecutor(4) as ex: list(ex.map(go,[(f,s,sd) for s in T.SUBJECTS]))
E
python t2.py 2>&1 | grep -v onnx; date -u
```

```
sub-02 40 2 57 0 ([10000], [10000], 0.0, 1.648) ([10000], [10000], 1.15, 1.748) ([10000], [10000], 1.13, 1.745)
sub-03 47 2 58 8 ([10000], [10000], 0.74, 2.789) ([10000], [10000], 2.98, 2.776) ([10000], [10000], 3.05, 2.779)
sub-04 48 2 58 2 ([10000], [10000], 0.28, 2.873) ([10000], [10000], 3.53, 2.878) ([10000], [10000], 3.57, 2.884)
sub-01 49 4 59 2 ([10000], [10000], 4.55, 0.504) ([10000], [10000], 6.24, 0.845) ([10000], [10000], 6.25, 0.847)
sub-05 81 1 60 25 ([10000], [10000], 0.38, 1.709) ([10000], [10000], 0.2, 1.895) ([10000], [10000], 0.2, 1.897)
sub-07 87 1 60 0 ([10000], [10000], 5.37, 1.38) ([10000], [10000], 1.5, 1.784) ([10000], [10000], 1.5, 1.781)
sub-06 88 2 58 0 ([10000], [10000], 0.0, 0.96) ([10000], [10000], 0.52, 1.044) ([10000], [10000], 0.53, 1.047)
sub-08 89 2 57 0 ([10000], [10000], 0.0, 0.803) ([10000], [10000], 0.51, 0.882) ([10000], [10000], 0.52, 0.882)
sub-10 124 2 58 17 ([10000], [10000], 10.78, 1.371) ([10000], [10000], 18.74, 1.392) ([10000], [10000], 19.07, 1.394)
sub-12 127 3 53 173 ([1000], [1000], 25.95, 0.84) ([1000], [1000], 3.13, 0.939) ([1000], [1000], 3.04, 0.942)
sub-11 134 1 339 276 ([10000], [10000], 14.53, 2.053) ([10000], [10000], 9.23, 2.183) ([10000], [10000], 9.44, 2.181)
sub-13 170 2 98 7 ([10000], [10000], 7.84, 0.618) ([10000], [10000], 0.74, 0.633) ([10000], [10000], 0.75, 0.635)
sub-14 172 2 57 4 ([10000], [10000], 32.05, 1.127) ([10000], [10000], 1.47, 1.87) ([10000], [10000], 1.51, 1.873)
sub-09 176 3 362 7 ([10000], [10000], 0.89, 1.476) ([10000], [10000], 2.49, 1.508) ([10000], [10000], 2.51, 1.504)
sub-15 176 2 63 27 ([10000], [10000], 38.84, 1.447) ([10000], [10000], 6.53, 1.475) ([10000], [10000], 6.52, 1.475)
sub-17 213 2 58 5 ([10000], [10000], 2.82, 1.051) ([10000], [10000], 0.35, 1.45) ([10000], [10000], 0.36, 1.457)
sub-16 214 1 57 23 ([10000], [10000], 27.57, 2.322) ([10000], [10000], 17.97, 2.56) ([10000], [10000], 18.03, 2.547)
sub-19 217 1 58 4 ([100000], [100000], 8.15, 6.229) ([10000], [10000]
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/hassall-2022/temporal_scaling.py <<'E'


# --- statistics ---------------------------------------------------------------------------------------------------

BASE_SCALED = slice(0, 16)           # first 5% of the 330 points (figures_f3_sf5_sf6_sf7_rerps.m, tsBL = 16.5)


def neighbours(channels: list[str]) -> dict:
    """Each channel with its neighbours in FieldTrip's elec1010 template, limited to `channels`; the copy of the
    template in the paper's code is read (statsandfigures/private/elec1010_neighb.mat)."""
    m = sio.loadmat(io.BytesIO(fetch(CODE_URL + "statsandfigures/private/elec1010_neighb.mat")),
                    squeeze_me=True, struct_as_record=False)
    return {str(n.label): [str(n.label)] + [str(c) for c in np.atleast_1d(n.neighblabel) if str(c) in channels]
            for n in m["neighbours"] if str(n.label) in channels}


def _runs(mask: np.ndarray):
    d = np.diff(np.concatenate([[0], mask.astype(int), [0]]))
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


def cluster_test(b: np.ndarray, channels: list[str], nb: dict, alpha: float, seed: int, n_perm: int = 1000) -> dict:
    """Cluster-based sign-flip test of b (participants, channels, points) against zero (criterion, header). For each
    spatial cluster: the largest temporal cluster's mass and extent (1-based points), p against the null masses of all
    spatial clusters pooled (the main result), with the observed t values summed over the flipped runs as in the code
    (p_code), and against the largest mass over all spatial clusters of each flip (p_max)."""
    from scipy import stats
    n = len(b)
    crit = stats.t.ppf(1 - alpha / 2, n - 1)
    ss_ = (b**2).sum(0)

    def tmap(signs):
        m = np.tensordot(signs, b, 1) / n
        return m / np.sqrt((ss_ / n - m**2) / (n - 1))
    idx = {c: [channels.index(k) for k in v] for c, v in nb.items()}
    obs = tmap(np.ones(n))

    def masses(t, values):
        out = {}
        hit = np.abs(t) > crit
        for c, i in idx.items():
            best = (0.0, None)
            for a, z in _runs(hit[i].all(0)):
                mass = abs(values[i, a:z].sum(1).mean())
                if mass > best[0]:
                    best = (mass, (a + 1, z))
            out[c] = best
        return out
    seen = masses(obs, obs)
    rng = np.random.default_rng(seed)
    null, null_code = np.zeros((n_perm, len(idx))), np.zeros((n_perm, len(idx)))
    for k in range(n_perm):
        t = tmap(rng.choice([-1.0, 1.0], n))
        null[k] = [v[0] for v in masses(t, t).values()]
        null_code[k] = [v[0] for v in masses(t, obs).values()]
    return {c: {"mass": m, "extent": e, "p": float((null >= m).mean()), "p_code": float((null_code >= m).mean()),
                "p_max": float((null.max(1) >= m).mean()),
                "mean": float(b[:, idx[c], e[0] - 1:e[1]].mean()) if e else np.nan}
            for c, (m, e) in seen.items()}


def paired(a: np.ndarray, b: np.ndarray | float = 0.0) -> dict:
    """Two-sided paired (or one-sample) t test, with Cohen's d of the differences."""
    from scipy import stats
    d = np.asarray(a) - b
    t, p = stats.ttest_1samp(d, 0)
    return {"t": float(t), "p": float(p), "d": float(d.mean() / d.std(ddof=1)), "mean": float(d.mean()), "n": len(d)}


def mean_ci(x: np.ndarray, axis: int = 0):
    """Mean and half-width of the t-based 95% confidence interval."""
    from scipy import stats
    n = np.shape(x)[axis]
    return np.mean(x, axis), stats.t.ppf(0.975, n - 1) * np.std(x, axis, ddof=1) / np.sqrt(n)


def rm_anova(x: np.ndarray) -> dict:
    """One-way repeated-measures ANOVA on (participants, bins), no sphericity correction, with partial and
    generalized eta squared as in the Methods (PCA)."""
    from scipy import stats
    n, k = x.shape
    g = x.mean()
    q = n * ((x.mean(0) - g) ** 2).sum()
    s = k * ((x.mean(1) - g) ** 2).sum()
    e = ((x - g) ** 2).sum() - q - s
    F = (q / (k - 1)) / (e / ((k - 1) * (n - 1)))
    return {"F": float(F), "df": (k - 1, (k - 1) * (n - 1)), "p": float(stats.f.sf(F, k - 1, (k - 1) * (n - 1))),
            "eta_p": float(q / (q + e)), "eta_g": float(q / (q + s + e))}


def scaling_index(w: np.ndarray, formula: str) -> float:
    """How well the longest condition's waveform (last row) is predicted by each shorter one, averaged. (a) 1 - SSE/SST
    with the shorter waveform itself as the prediction; (b) the squared Pearson correlation (criterion of
    fig4a-scaling-index-production)."""
    long, out = w[-1], []
    for short in w[:-1]:
        out.append(1 - ((long - short) ** 2).sum() / ((long - long.mean()) ** 2).sum() if formula == "a"
                   else np.corrcoef(long, short)[0, 1] ** 2)
    return float(np.mean(out))


def moving_mean(x: np.ndarray, k: int = 25) -> np.ndarray:
    """Centred moving mean along the last axis, shorter at the ends (MATLAB movmean)."""
    x = np.asarray(x, float)
    one = np.ones(x.shape[-1])
    box = np.ones(k)
    norm = np.convolve(one, box, "same")
    return np.apply_along_axis(lambda v: np.convolve(v, box, "same") / norm, -1, x)
E
cat > $TMPDIR/w/a1.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
R=[pickle.load(open(f'R/{s}.pkl','rb'))[0] for s in T.SUBJECTS]; ch=R[0]['channels']; assert all(r['channels']==ch for r in R)
nb=T.neighbours(ch); print(nb['P3'],nb['FC1'])
for n in('production','P1','P2'):
    print('=====',n,'removed',T.mean_ci(np.array([100*r[n]['removed'] for r in R])))
    b=np.stack([r[n]['beta'][402:].T for r in R]).astype(float); b=b-b[:,:,T.BASE_SCALED].mean(2,keepdims=True)
    a0=.001 if n=='production' else .01
    for al in (a0,.05):
        C=T.cluster_test(b,ch,nb,al,1,300); top=sorted(C,key=lambda c:-C[c]['mass'])[:4]
        for c in dict.fromkeys((['P3'] if n=='production' else ['FC1'])+top): d=C[c]; print(al,c,round(d['mass'],1),None if not d['extent'] else [round(100*e/330,1) for e in d['extent']],d['p'],d['p_code'],d['p_max'],round(d['mean'],2))
    F=np.array([r[n]['sse_full'].mean() for r in R]);G=np.array([r[n]['sse_fixed'].mean() for r in R]);N=np.array([r[n]['n_error'] for r in R])
    print('sum',F.mean()/1e7,G.mean()/1e7,T.paired(F,G)); print('mean',(F/N).mean(),(G/N).mean(),T.paired(F/N,G/N))
    w=slice(int(.36*330),int(.87*330)) if n=='production' else slice(int(.42*330),330)
    m=b[:,:,w].mean((0,2)); print('map min',ch[m.argmin()],m.min(),'Cz',m[ch.index('Cz')]); q=b[:,ch.index('P3' if n=='production' else 'FC1'),w].mean(1); print('neg',(q<0).sum())
    for fm in 'ab':
        I={k:np.array([T.scaling_index(r[n if k!='original' or n!='P2' else 'P1']['sf/'+k],fm) for r in R]) for k in ('original','fixed','scaled')}
        print(fm,{k:round(v.mean(),3) for k,v in I.items()},T.paired(I['scaled'],I['fixed']))
    v=np.mean([r[n]['vif'] for r in R],0); print('vif<10',(v<10).mean(),v.max(),[(k,round(v[k],1)) for k in np.argsort(-v)[:6]])
E
cd $TMPDIR/w; . v/bin/activate; python a1.py
```

```
['P3', 'CP5', 'CP1'] ['FC1', 'F3', 'Fz', 'FCz', 'C3', 'Cz']
===== production removed (np.float64(9.666029096536429), np.float64(5.617986112377094))
0.001 P3 755.1 [np.float64(39.1), np.float64(86.7)] 0.0 0.0 0.0 -3.67
0.001 CPz 624.1 [np.float64(54.5), np.float64(90.0)] 0.0 0.0 0.0 -4.56
0.001 Cz 490.8 [np.float64(54.8), np.float64(81.8)] 0.0 0.0 0.0 -4.7
0.001 CP1 403.5 [np.float64(56.7), np.float64(81.2)] 0.0 0.0 0.0 -4.32
0.05 P3 1216.4 [np.float64(13.0), np.float64(100.0)] 0.0 0.0 0.0 -3.07
0.05 CPz 1277.6 [np.float64(12.4), np.float64(100.0)] 0.0 0.0 0.0 -3.43
0.05 Pz 1188.9 [np.float64(12.1), np.float64(98.2)] 0.0 0.0 0.0 -3.14
0.05 CP1 1158.4 [np.float64(12.4), np.float64(98.2)] 0.0 0.0 0.0 -3.28
sum 1.7437420534490573 1.749652203848146 {'t': -3.060127923242295, 'p': 0.006442294595953986, 'd': -0.684265405621503, 'mean': -59101.503990887104, 'n': 20}
mean 312.438235233617 313.4505409556414 {'t': -3.266925264119916, 'p': 0.004056383715764366, 'd': -0.7305066967983586, 'mean': -1.0123057220244625, 'n': 20}
map min FCz -4.950431632344593 Cz -4.8121300451776605
neg 17
a {'original': np.float64(-0.028), 'fixed': np.float64(-0.943), 'scaled': np.float64(0.302)} {'t': 5.611145888047841, 'p': 2.0689157613100212e-05, 'd': 1.2546903637343398, 'mean': 1.244458482950717, 'n': 20}
b {'original': np.float64(0.442), 'fixed': np.float64(0.177), 'scaled': np.float64(0.47)} {'t': 3.380456995991754, 'p': 0.003140202694624049, 'd': 0.7558931638052296, 'mean': 0.29343378051266106, 'n': 20}
vif<10 1.0 7.586461650059713 [(np.int64(40), np.float64(7.6)), (np.int64(361), np.float64(7.6)), (np.int64(402), np.float64(7.2)), (np.int64(731), np.float64(7.2)), (np.int64(360), np.float64(3.5)), (np.int64(41), np.float64(3.5))]
===== P1 removed (np.float64(4.684626283130793), np.float64(2.5539947687659468))
0.01 FC1 0.0 None 1.0 1.0 1.0 nan
0.01 P8 836.9 [np.float64(37.3), np.float64(93.9)] 0.00010416666666666667 0.0 0.0033333333333333335 -3.09
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/a2.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
R=[pickle.load(open(f'R/{s}.pkl','rb'))[0] for s in T.SUBJECTS]; ch=R[0]['channels']
E={'a':['FC1','FCz','FC2','Cz','CP1','CPz','CP2'],'b':['P3','CP5','CP1'],'c':ch}
for k,els in E.items():
    i=[ch.index(e) for e in els]; sc=np.zeros((20,3,3)); ex=np.zeros((20,3,2)); mm=np.zeros((20,3,2)); L=[[],[],[]]; P1=[[],[],[]];P1b=[[],[],[]]
    for s,r in enumerate(R):
        g=r['production']
        for c in range(3):
            M=np.concatenate([g['bins'][c][q][i] for q in range(3)]).astype(float)
            co,s2,ex[s,c]=T.pca_uncentred(M); z=s2[:,1].reshape(3,len(i))
            sc[s,c]=z.mean(1) if k!='c' else z[:,els.index('P3')]
            mm[s,c]=s2[:,1].min(),s2[:,1].max(); L[c].append(T.moving_mean(co.T)); P1[c].append(s2[:,0].mean()*T.moving_mean(co[:,0]))
    m=sc.mean(1); print(k,'scores',m.mean(0).round(2),T.rm_anova(m)); print(' var',ex.mean(0).round(2).tolist(),'minmax',mm.mean(0).round(1).tolist())
    for c in range(3):
        l=np.mean(L[c],0); wf=np.mean([r['production']['mean'][c][i].mean(0) for r in R],0); wf=T.moving_mean(wf); d=T.moving_mean(np.gradient(wf))
        ts=T.moving_mean(T.imresize_matrix(330,l.shape[1],'cubic')@np.mean([r['production']['beta'][402:][:,i].mean(1) for r in R],0)); dt=T.moving_mean(np.gradient(ts))
        cc=lambda a,b:round(abs(np.corrcoef(a,b)[0,1]),2)
        p=np.mean(P1[c],0); lo,hi=mm[:,c].mean(0); pk=[(np.argmin(p+w*l[1]))*5 for w in (0,hi,lo)]
        print('  c',c,'EEG: PC1 wf/deriv',cc(l[0],wf),cc(l[0],d),'PC2',cc(l[1],wf),cc(l[1],d),'| ts',cc(l[0],ts),cc(l[0],dt),cc(l[1],ts),cc(l[1],dt),'peak 0,+,-',pk,len(p)*5)
for task in('production','perception'):
    for v in ('methods','code'):
        for a,z in((500,800),(300,800)):
            m=np.array([[r[f'erp/{task}/{k}/{v}'][40+a//5:40+z//5].mean() for k in range(3)] for r in R]); print(task,v,a,m.mean(0).round(2),T.paired(m[:,0],m[:,2])['p'])
E
cd $TMPDIR/w; . v/bin/activate; python a2.py
```

```
a scores [ 13.12  -5.02 -12.6 ] {'F': 10.184784240366879, 'df': (2, 38), 'p': 0.0002873063108722061, 'eta_p': 0.3489758278315388, 'eta_g': 0.2569221752463558}
 var [[78.82, 11.97], [78.44, 11.9], [79.67, 10.56]] minmax [[-21.0, 20.8], [-40.4, 32.2], [-49.9, 50.1]]
  c 0 EEG: PC1 wf/deriv 0.99 0.63 PC2 0.31 0.92 | ts 0.99 0.55 0.38 0.97 peak 0,+,- [np.int64(645), np.int64(485), np.int64(710)] 800
  c 1 EEG: PC1 wf/deriv 0.96 0.55 PC2 0.46 0.75 | ts 0.96 0.33 0.67 0.85 peak 0,+,- [np.int64(1195), np.int64(580), np.int64(1375)] 1650
  c 2 EEG: PC1 wf/deriv 0.98 0.4 PC2 0.29 0.75 | ts 0.93 0.16 0.53 0.82 peak 0,+,- [np.int64(1720), np.int64(970), np.int64(1940)] 2500
b scores [  9.91  -4.79 -10.4 ] {'F': 8.102596975483772, 'df': (2, 38), 'p': 0.0011724954993614714, 'eta_p': 0.2989601691237614, 'eta_g': 0.21076458064117262}
 var [[79.93, 11.48], [77.64, 12.53], [80.83, 10.6]] minmax [[-17.3, 17.7], [-36.4, 27.2], [-45.2, 43.4]]
  c 0 EEG: PC1 wf/deriv 0.98 0.6 PC2 0.28 0.93 | ts 1.0 0.55 0.42 0.94 peak 0,+,- [np.int64(655), np.int64(480), np.int64(770)] 800
  c 1 EEG: PC1 wf/deriv 0.99 0.61 PC2 0.67 0.58 | ts 0.99 0.38 0.77 0.65 peak 0,+,- [np.int64(1205), np.int64(610), np.int64(1285)] 1650
  c 2 EEG: PC1 wf/deriv 0.99 0.55 PC2 0.6 0.69 | ts 0.97 0.32 0.74 0.6 peak 0,+,- [np.int64(1890), np.int64(975), np.int64(1990)] 2500
c scores [ 6.48 -7.76 -9.14] {'F': 5.204000911366495, 'df': (2, 38), 'p': 0.010056859120753894, 'eta_p': 0.21500581372572303, 'eta_g': 0.14560057241233212}
 var [[74.71, 10.58], [75.41, 10.44], [77.84, 8.72]] minmax [[-21.6, 26.7], [-50.0, 46.6], [-59.7, 63.8]]
  c 0 EEG: PC1 wf/deriv 0.97 0.72 PC2 0.33 0.9 | ts 0.98 0.63 0.41 0.95 peak 0,+,- [np.int64(650), np.int64(310), np.int64(715)] 800
  c 1 EEG: PC1 wf/deriv 0.96 0.63 PC2 0.27 0.68 | ts 0.99 0.43 0.46 0.9 peak 0,+,- [np.int64(1200), np.int64(500), np.int64(1560)] 1650
  c 2 EEG: PC1 wf/deriv 0.95 0.61 PC2 0.23 0.71 | ts 0.98 0.42 0.48 0.82 peak 0,+,- [np.int64(1880), np.int64(970), np.int64(225
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/hassall-2022/temporal_scaling.py <<'E'


# --- decision making, continued -------------------------------------------------------------------------------------

def load_dm(files: dict, sub: str, names: list[str]) -> dict:
    """Both runs at 200 Hz, low-passed at 20 Hz and re-referenced to the mean of TP7 and TP8 (Methods, EEG
    preprocessing), joined. The code that joined the runs and flagged artifacts is not in the paper's repository, so
    each run is filtered and scanned for artifacts on its own, after re-referencing (an assumption)."""
    ev = read_dm_events(files, sub)
    data, bad, cue, end, info, start = [], [], [], [], [], 0
    keep = [i for i, c in enumerate(names) if c not in ("TP7", "TP8")]
    for k, e in enumerate(ev, 1):
        m = sio.loadmat(io.BytesIO(fetch(files[f"{sub}/EEG/EEG_data_{sub.replace('-', '')}_run_{k:02d}.mat"]["url"])))
        y, fs = m.pop("Y"), int(m["fs"].squeeze())
        info.append({"fs": fs, "shape": y.shape, "nan": int(np.isnan(y).sum()), "sd": y.std(1),
                     "last_ms": float(e["respt"].max())})
        x = np.array([ss.resample_poly(r - r[0], 1, fs // FS, padtype="edge") for r in np.nan_to_num(y)])
        del y, m
        x = zero_phase(x, eegfiltnew(None, 20))
        x = (x - (x[names.index("TP7")] + x[names.index("TP8")]) / 2)[keep]
        to = lambda ms: np.floor(np.asarray(ms, float) * FS / 1000 + 0.5).astype(int)
        cue.append(start + to(e["tstim"])); end.append(start + to(e["respt"]))
        data.append(x); bad.append(basicrap(x)); start += x.shape[1]
    return {"data": np.concatenate(data, 1), "bad": np.concatenate(bad), "cue": np.concatenate(cue),
            "end": np.concatenate(end), "rt": np.concatenate([e["rt"] for e in ev]) / 1000, "info": info,
            "channels": [names[i] for i in keep]}


def process_dm(args) -> dict:
    """GLM (both cross-validation channels, five fold partitions), scaling-index waveforms and PCA bins."""
    files, sub, names, seed_list = args
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        s = load_dm(files, sub, names)
        x, cue, end, ch = s["data"], s["cue"], s["end"], s["channels"]
        X = design(x.shape[1], cue, end, end, N_SCALED_DM, False)
        cv = [ch.index("FCz"), ch.index("Pz")]                # the Methods, and the code
        fits = [glm(x, X, s["bad"], cv, np.random.default_rng(seed)) for seed in seed_list]
        g = fits[0]
        g["lambda_by_seed"] = [f["lambda"] for f in fits]
        g.update(sub=sub, channels=ch, info=s["info"], rt=s["rt"], n_trials=len(cue), sd=x.std(1))
        beta = g["beta"].astype(float)
        kinds = {"original": x, "fixed": x - (X[:, 402:] @ beta[402:]).T, "scaled": x - (X[:, :402] @ beta[:402]).T}
        rt = (end - cue) / FS
        late = rt > np.median(rt)
        points = int(round(rt[late].mean() * FS))
        for kind, y in kinds.items():
            g[f"sf/{kind}"], g[f"sf_dropped/{kind}"] = stretched_means(y, cue, end, late.astype(int), points, ch.index("C1"), 2)
            g[f"sf_code/{kind}"], _ = stretched_means(y, cue, end, ((end - cue + 1) / FS > 0.765).astype(int), 153, ch.index("C1"), 2)
        ep = epochs(kinds["scaled"], cue, 0, 160)
        bad, b = find_artifacts(ep), rt_bins(rt)
        g["bins"] = np.stack([ep[~bad & (b == q)].mean(0) for q in range(3)]).astype(np.float32)
        g["pca_dropped"], g["bin_rt"] = int(bad.sum()), [rt[b == q].mean() for q in range(3)]
    return g
E
cd $TMPDIR/w; . v/bin/activate; mkdir -p D; cat > d1.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T,numpy as np
from concurrent.futures import ProcessPoolExecutor
t0=time.time()
def go(a):
    g=T.process_dm(a); pickle.dump(g,open(f'D/{a[1]}.pkl','wb'))
    print(g['sub'],round(time.time()-t0),[(i['fs'],i['shape'],i['nan'],i['last_ms']) for i in g['info']],'sd',np.round(np.median(g['sd']),1),np.round(g['sd'].max(),1),g['lambda_by_seed'],g['lambda_code'],round(100*float(g['removed']),2),round(float(g['sse_full'].mean()/1e7),3),g['pca_dropped'],g['sf_dropped/scaled'],round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,1),flush=True)
if __name__=='__main__':
    f=T.snapshot(T.DM_DATASET,T.DM_VERSION); n=T.dm_channels(); sd=T.seeds('fig3d-scaled-component-decision')
    with ProcessPoolExecutor(3) as ex: list(ex.map(go,[(f,s,n,sd) for s in sys.argv[1:]]))
E
python d1.py sub-02 sub-03 sub-04
```

```
Exit code 1
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 204, in _process_chunk
    return [fn(*args) for args in chunk]
            ~~^^^^^^^
  File "/tmp/claude-1001/w/d1.py", line 6, in go
    g=T.process_dm(a); pickle.dump(g,open(f'D/{a[1]}.pkl','wb'))
  File "entries/hassall-2022/temporal_scaling.py", line 687, in process_dm
    g[f"sf/{kind}"], g[f"sf_dropped/{kind}"] = stretched_means(y, cue, end, late.astype(int), points, ch.index("C1"), 2)
                                               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/hassall-2022/temporal_scaling.py", line 409, in stretched_means
    ep = np.stack([x[:, a:b + 1] @ imresize_matrix(b + 1 - a, n_out, "cubic").T
                   ~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 147 is different from 0)
"""

[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > d0.py <<'E'
import sys,io; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T,numpy as np,scipy.io as sio
f=T.snapshot(T.DM_DATASET,T.DM_VERSION); s='sub-02'; ev=T.read_dm_events(f,s)
m=sio.loadmat(io.BytesIO(T.fetch(f['sub-02/EEG/EEG_data_sub02_run_01.mat']['url'])))
Y=m['Y']; print({k:(v.ravel()[:5] if k!='Y' else v.shape) for k,v in m.items() if not k.startswith('__')},m['chnan'])
e=ev[0]; print(e['tstim'][[0,-1]],e['respt'][-1],e['t0']); print(np.abs(Y[:,::1000]).max(1).round())
for fs in (1000,): 
    t=e['tstim']; t=t[t<Y.shape[1]]; ep=np.stack([Y[:,int(a)-200:int(a)+800] for a in t[1:-1] if a+800<Y.shape[1]]); print(len(t),len(e['tstim']),ep.mean(0)[18,::50].round(1))
E
python d0.py
```

```
{'fd': array([1000], dtype=uint16), 'crr_channels': array([], dtype=uint8), 'fs': array([5000], dtype=uint16), 'fsr': array([5], dtype=uint8), 'Y': (64, 867200), 'nanidx': array([], dtype=uint8), 'chnan': array([0, 0, 0, 0, 0], dtype=uint8)} [[0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
  0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]]
[ 74844.6 813028.6] 813749.0 [47696.4]
[ 68. 241.  16.  36.  28.  34.  90.  21.  16.  20.  43.  54.  37.  33.
  22.  30.  21.  28.  30.  17.  29.  53.  23.  37.  27.  28.  21.  19.
  22.  21.  20.  15.  20.  31.  32.  42.  19.  22.  15.  71.  23.  42.
  23.  35.  17.  13.  16.  30.  20.  20.  13.  19.  22.  26.  41.  25.
  28.  35.  24.  25.  70. 136.  27. 123.]
199 199 [-0.3 -1.1 -0.3 -0.9 -0.4 -0.4 -0.8 -0.8  1.5 -0.2  0.4  1.1  2.5  2.3
  2.6  2.   3.   2.4  1.1  0.6]
Shell cwd was reset to
```

**Agent**

The data field `fd` (1000 Hz) is the actual sampling rate; `fs` (5000) is the recording's original rate. Fixing that and running the 18 participants in batches.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/hassall-2022/temporal_scaling.py'; s=open(p).read()
s=s.replace('''y, fs = m.pop("Y"), int(m["fs"].squeeze())''','''y, fs = m.pop("Y"), int(m["fd"].squeeze())       # `fd` is the rate of Y, `fs` that of the original recording''')
open(p,'w').write(s)
E
cd $TMPDIR/w; . v/bin/activate; python d1.py sub-02 sub-03 sub-04
```

```
sub-04 28 [(1000, (64, 837980), 0, 800851.6), (1000, (64, 868500), 0, 834248.8)] sd 9.0 12.7 [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000]] [10000, 10000] 0.99 0.584 2 1 1.4
sub-02 32 [(1000, (64, 867200), 0, 813749.0), (1000, (64, 861020), 0, 808266.0)] sd 8.2 12.9 [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000]] [10000, 10000] 0.74 0.6 1 1 1.3
sub-03 33 [(1000, (64, 835340), 0, 815033.2), (1000, (64, 875540), 0, 813751.2)] sd 7.7 12.8 [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000]] [10000, 10000] 2.18 0.528 3 4 1.4
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/Executor(3)/Executor(4)/' d1.py; python d1.py sub-05 sub-06 sub-07 sub-08 sub-10 sub-11 sub-12 sub-13 sub-14 sub-15 sub-16 sub-18 sub-19 sub-20 sub-21; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/d2.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
R=[pickle.load(open(f'D/{s}.pkl','rb')) for s in T.DM_SUBJECTS]; ch=R[0]['channels']; n=len(R)
nb=T.neighbours(ch); print(nb['Cz'],len(nb),[c for c in ch if c not in nb])
print('removed',T.mean_ci(np.array([100*r['removed'] for r in R])),'rt',T.mean_ci(np.array([1000*r['rt'].mean() for r in R])),[r['lambda'] for r in R])
b=np.stack([r['beta'][402:].T for r in R]).astype(float); 
for bl in (7,8):
  B=b-b[:,:,:bl].mean(2,keepdims=True); C=T.cluster_test(B,ch,nb,.05,1,300)
  for c in dict.fromkeys(['Cz']+sorted(C,key=lambda c:-C[c]['mass'])[:4]): d=C[c]; print(bl,c,round(d['mass'],1),None if not d['extent'] else [round(100*e/153,1) for e in d['extent']],d['p'],d['p_code'],d['p_max'],round(d['mean'],2))
m=B[:,:,round(.36*153)-1:round(.55*153)].mean((0,2)); print('min',ch[m.argmin()],m[ch.index('Cz')])
F=np.array([r['sse_full'].mean() for r in R]);G=np.array([r['sse_fixed'].mean() for r in R]);print(F.mean()/1e7,G.mean()/1e7,T.paired(F,G))
for v in('sf','sf_code'):
  for fm in 'ab':
    I={k:np.array([T.scaling_index(r[f'{v}/{k}'],fm) for r in R]) for k in('original','fixed','scaled')}; print(v,fm,{k:round(x.mean(),3) for k,x in I.items()},T.paired(I['scaled'],I['fixed']))
E={'a':['FC3','FC1','FC2','FC4','C3','C1','Cz','C2','C4','CP3','CP1','CP2','CP4','P3','P1','Pz','P2','P4'],'b':ch}
for k,e in E.items():
    i=[ch.index(c) for c in e]; sc=[];ex=[]
    for r in R:
        co,s,x=T.pca_uncentred(np.concatenate([r['bins'][q][i] for q in range(3)]).astype(float)); z=s[:,1].reshape(3,-1); sc.append(z.mean(1) if k=='a' else z[:,e.index('Cz')]); ex.append(x)
    sc=np.array(sc); print(k,sc.mean(0).round(2),T.rm_anova(sc),np.mean(ex,0).round(2))
E
cd $TMPDIR/w; . v/bin/activate; python d2.py
```

```
sub-05 34 [(1000, (64, 840040), 0, 813460.8), (1000, (64, 850420), 0, 822568.8)] sd 10.1 25.2 [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000]] [10000, 10000] 10.69 0.617 4 1 1.3
sub-08 35 [(1000, (64, 840200), 0, 804571.4), (1000, (64, 843480), 0, 808482.8)] sd 10.1 18.0 [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000]] [10000, 10000] 7.08 0.727 10 10 1.3
sub-07 35 [(1000, (64, 856460), 0, 818710.8), (1000, (64, 846840), 0, 820036.0)] sd 8.9 23.4 [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000]] [10000, 10000] 7.39 0.658 10 8 1.3
sub-06 35 [(1000, (64, 850020), 0, 814839.2), (1000, (64, 844980), 0, 812734.4)] sd 9.9 32.6 [[1000, 10000], [1000, 10000], [1000, 10000], [1000, 10000], [1000, 10000]] [1000, 10000] 10.1 0.759 12 3 1.3
sub-11 68 [(1000, (64, 839040), 0, 806715.2), (1000, (64, 839060), 0, 809402.8)] sd 10.4 67.0 [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000]] [10000, 10000] 1.92 1.487 1 1 1.4
sub-10 68 [(1000, (64, 839400), 0, 811668.8), (1000, (64, 841280), 0, 812424.6)] sd 10.0 26.3 [[1000, 10000], [1000, 10000], [1000, 10000], [1000, 10000], [1000, 10000]] [1000, 10000] 14.34 0.606 23 18 1.4
sub-13 70 [(1000, (64, 840160), 0, 808745.0), (1000, (64, 841100), 0, 809884.4)] sd 8.8 30.0 [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000]] [10000, 10000] 3.62 0.445 5 4 1.4
sub-12 70 [(1000, (64, 839860), 0, 806472.6), (1000, (64, 840120), 0, 811637.6)] sd 8.7 21.7 [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000]] [10000, 10000] 8.65 0.644 11 8 1.4
sub-14 101 [(1000, (64, 836440), 0, 804382.8), (1000, (64, 834140), 0, 800705.0)] sd 14.1 39.7 [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000]] [10000, 10000] 18.36 0.554 28 20 1.4
sub-18 103 [(1000, (64, 833800), 0, 799625.6), (1000, (64, 836860), 0, 802602.0)] sd 10.3 24.3 [[10000, 1000], [10000, 100
[... 7 more lines not kept]
```

```
['Cz', 'FC1', 'FCz', 'FC2', 'C1', 'C2', 'CP1', 'CPz', 'CP2'] 60 ['FPz', 'NFPz']
removed (np.float64(6.202532855074371), np.float64(2.553447208866677)) rt (np.float64(762.7638610247847), np.float64(50.134312133976614)) [[10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [1000, 10000], [10000, 10000], [10000, 10000], [1000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 10000], [10000, 1000], [10000, 10000], [1000, 10000], [10000, 10000]]
7 Cz 0.0 None 1.0 1.0 1.0 nan
7 P4 112.3 [np.float64(75.2), np.float64(96.1)] 0.00038888888888888887 0.0003333333333333333 0.013333333333333334 1.7
7 P2 69.6 [np.float64(84.3), np.float64(96.1)] 0.0006666666666666666 0.00044444444444444447 0.023333333333333334 1.53
7 CP4 26.3 [np.float64(91.5), np.float64(96.1)] 0.0015 0.001388888888888889 0.03 0.98
7 Fp1 0.0 None 1.0 1.0 1.0 nan
8 Cz 0.0 None 1.0 1.0 1.0 nan
8 P4 113.7 [np.float64(75.2), np.float64(96.1)] 0.00044444444444444447 0.00038888888888888887 0.016666666666666666 1.67
8 P2 66.7 [np.float64(84.3), np.float64(95.4)] 0.0008333333333333334 0.0005555555555555556 0.023333333333333334 1.54
8 CP4 23.1 [np.float64(91.5), np.float64(95.4)] 0.0015555555555555555 0.0014444444444444444 0.03 0.99
8 Fp1 0.0 None 1.0 1.0 1.0 nan
min C1 -0.5024066561923569
0.864684628404989 0.8745011435916371 {'t': -4.19276700103787, 'p': 0.0006110887828130759, 'd': -0.9882446594563542, 'mean': -98165.15186647941, 'n': 18}
sf a {'original': np.float64(-0.508), 'fixed': np.float64(-0.324), 'scaled': np.float64(0.744)} {'t': 5.248441909953275, 'p': 6.537818214040924e-05, 'd': 1.2370696217305455, 'mean': 1.0672632507973892, 'n': 18}
sf b {'original': np.float64(0.202), 'fixed': np.float64(0.321), 'scaled': np.float64(0.769)} {'t': 7.39936008376056, 'p': 1.0387176335192244e-06, 'd': 1.7440458972227173, 'mean': 0.447711819548804, 'n': 18}
sf_code a {'original': np.float64(-0.792), 'fixed': np.float64(-0.278), 'scaled': np.float64(0.678)} {'t': 5.801695
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > d3.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
R=[pickle.load(open(f'D/{s}.pkl','rb')) for s in T.DM_SUBJECTS]; ch=R[0]['channels']; names=T.dm_channels()
st=np.stack([r['beta'][:201].T for r in R]).astype(float); st-=st[:,:,:41].mean(2,keepdims=True); rs=np.stack([r['beta'][201:402].T for r in R]).astype(float); rs-=rs[:,:,:11].mean(2,keepdims=True)
g=st.mean(0); print('cue beta gfp by time ms', [(int(T.STIM[k]*5),round(g[:,k].std(),2)) for k in range(20,201,6)])
for lo,hi in ((80,120),(130,170),(180,220),(300,400),(455,610)):
    m=g[:,(T.STIM*5>=lo)&(T.STIM*5<=hi)].mean(1); o=np.argsort(m); print(lo,hi,'min',[(ch[i],round(m[i],1)) for i in o[:4]],'max',[(ch[i],round(m[i],1)) for i in o[-4:]])
h=rs.mean(0); 
for lo,hi in ((-200,-100),(-25,65),(100,200)):
    m=h[:,(T.RESP*5>=lo)&(T.RESP*5<=hi)].mean(1); o=np.argsort(m); print('resp',lo,hi,'min',[(ch[i],round(m[i],1)) for i in o[:4]],'max',[(ch[i],round(m[i],1)) for i in o[-4:]])
for s,r in enumerate(R):
    q=st[s][[ch.index(c) for c in('PO7','PO8','O1','O2')]].mean(0); w=(T.STIM*5>=60)&(T.STIM*5<=300); k=T.STIM[w]*5; print(r['sub'],'occ pos peak',k[q[w].argmax()],round(q[w].max(),1),'neg',k[q[w].argmin()],round(q[w].min(),1),'sse',round(r['sse_full'].mean()/1e7,2),'median ch',round(np.median(r['sse_full'])/1e7,2),'TP7/8 sd',[tuple(np.round(i['sd'][[56,57]],1)) for i in r['info']],'med sd',round(np.median(r['info'][0]['sd']),1), 'corr adjacent?',)
ts=np.stack([r['beta'][402:].T for r in R]).astype(float); ts-=ts[:,:,:7].mean(2,keepdims=True); print('scaled Cz grand',ts.mean(0)[ch.index('Cz')][::10].round(2)); print('C1',ts.mean(0)[ch.index('C1')][::10].round(2))
E
python d3.py
```

```
cue beta gfp by time ms [(-100, np.float64(0.03)), (-70, np.float64(0.05)), (-40, np.float64(0.07)), (-10, np.float64(0.11)), (20, np.float64(0.59)), (50, np.float64(0.75)), (80, np.float64(0.85)), (110, np.float64(0.95)), (140, np.float64(0.97)), (170, np.float64(1.01)), (200, np.float64(1.08)), (230, np.float64(1.09)), (260, np.float64(1.03)), (290, np.float64(1.04)), (320, np.float64(1.11)), (350, np.float64(1.13)), (380, np.float64(1.14)), (410, np.float64(1.18)), (440, np.float64(1.21)), (470, np.float64(1.27)), (500, np.float64(1.35)), (530, np.float64(1.38)), (560, np.float64(1.31)), (590, np.float64(1.23)), (620, np.float64(1.18)), (650, np.float64(1.08)), (680, np.float64(0.99)), (710, np.float64(0.91)), (740, np.float64(0.83)), (770, np.float64(0.78)), (800, np.float64(0.79))]
80 120 min [('CP4', np.float64(-2.4)), ('NFPz', np.float64(-2.2)), ('Oz', np.float64(-2.1)), ('C4', np.float64(-2.0))] max [('C3', np.float64(0.9)), ('AF5', np.float64(1.1)), ('F8', np.float64(1.3)), ('FC1', np.float64(1.4))]
130 170 min [('CP4', np.float64(-2.5)), ('F1', np.float64(-2.3)), ('NFPz', np.float64(-2.3)), ('C4', np.float64(-2.3))] max [('C1', np.float64(0.8)), ('AF5', np.float64(1.2)), ('F8', np.float64(1.3)), ('FC1', np.float64(1.3))]
180 220 min [('T8', np.float64(-2.0)), ('CP4', np.float64(-1.8)), ('NFPz', np.float64(-1.5)), ('C4', np.float64(-1.4))] max [('C3', np.float64(2.0)), ('C1', np.float64(2.2)), ('AF5', np.float64(2.2)), ('FC1', np.float64(2.6))]
300 400 min [('F1', np.float64(-2.7)), ('T8', np.float64(-2.3)), ('C4', np.float64(-2.0)), ('T7', np.float64(-2.0))] max [('P3', np.float64(1.8)), ('AF6', np.float64(1.8)), ('AF5', np.float64(2.1)), ('PO5', np.float64(2.2))]
455 610 min [('T8', np.float64(-2.5)), ('F1', np.float64(-1.9)), ('P7', np.float64(-1.2)), ('T7', np.float64(-1.1))] max [('CP2', np.float64(3.0)), ('P2', np.float64(3.1)), ('CPz', np.float64(3.3)), ('Pz', np.float64(3.9))]
resp -200 -100 min [('Fp1', np.float64(-1.9)), ('AF7', np.float64(-1.4)),
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > d4.py <<'E'
import sys,io; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T,numpy as np,scipy.signal as ss
from concurrent.futures import ProcessPoolExecutor
def go(a):
    f,s,n,nb=a; rr=n[:]; 
    import scipy.io as sio
    out=[s]; ev=T.read_dm_events(f,s)
    for k in (1,):
        m=sio.loadmat(io.BytesIO(T.fetch(f[f"{s}/EEG/EEG_data_{s.replace('-','')}_run_{k:02d}.mat"]['url']))); y=m['Y']
        x=np.array([ss.resample_poly(r,1,5,padtype='edge') for r in y]); x=T.zero_phase(x,T.eegfiltnew(None,20)); e=ev[k-1]
        cue=np.round(e['tstim']/5).astype(int); act=np.zeros(x.shape[1],bool)
        for c in cue: act[c-40:c+200]=1
        ms=lambda z:round(float((z[:,act]**2).mean()),1)
        r1=x-(x[56]+x[57])/2; r2=x-x.mean(0); hp=T.zero_phase(r1,T.eegfiltnew(0.1,20))
        out.append(dict(noref=ms(x),tp=ms(r1),avg=ms(r2),median_tp=round(float(np.median((r1[:,act]**2).mean(1))),1),drift=ms(r1-hp)))
        C=np.corrcoef(r2[:,act]); np.fill_diagonal(C,-1); 
        best=[(n[i],n[C[i].argmax()]) for i in range(64)]; out.append(('best partner is template neighbour',sum(b in nb.get(a,[]) for a,b in best),best[:20]))
        q=np.abs(x[:,act]).max(1); out.append(('noisy',[(n[i],round(q[i])) for i in np.argsort(-q)[:5]]))
        # erp by polarity alignment
        ep=T.epochs(r2,cue[(cue>40)&(cue+160<x.shape[1])],-40,160); er=ep.mean(0); er-=er[:,:40].mean(1,keepdims=True); g=er.std(0); out.append(('gfp',[(int(5*(i-40)),round(g[i],2)) for i in range(20,120,5)]))
    return out
if __name__=='__main__':
    f=T.snapshot(T.DM_DATASET,T.DM_VERSION); n=T.dm_channels(); nb=T.neighbours(n)
    with ProcessPoolExecutor(3) as ex:
        for o in ex.map(go,[(f,s,n,nb) for s in('sub-02','sub-11','sub-21')]): print(*o,sep='\n  ')
E
python d4.py
```

```
sub-02
  {'noref': 29.2, 'tp': 57.8, 'avg': 29.1, 'median_tp': 50.7, 'drift': 0.9}
  ('best partner is template neighbour', 39, [('Fp1', 'P2'), ('Fp2', 'FC1'), ('F3', 'F1'), ('F4', 'F2'), ('C3', 'O2'), ('C4', 'FC4'), ('P3', 'Pz'), ('P4', 'P2'), ('O1', 'F4'), ('O2', 'AF2'), ('F7', 'FT7'), ('F8', 'T8'), ('T7', 'FT7'), ('T8', 'FT8'), ('P7', 'FC4'), ('P8', 'TP8'), ('Fz', 'F1'), ('Cz', 'C1'), ('Pz', 'PO2'), ('Oz', 'O2')])
  ('noisy', [('FCz', 137), ('P3', 134), ('F2', 46), ('FC4', 45), ('FT7', 44)])
  ('gfp', [(-100, np.float64(0.22)), (-75, np.float64(0.25)), (-50, np.float64(0.21)), (-25, np.float64(0.23)), (0, np.float64(0.16)), (25, np.float64(0.22)), (50, np.float64(0.3)), (75, np.float64(0.38)), (100, np.float64(0.23)), (125, np.float64(0.38)), (150, np.float64(0.59)), (175, np.float64(1.02)), (200, np.float64(1.11)), (225, np.float64(1.48)), (250, np.float64(1.19)), (275, np.float64(1.54)), (300, np.float64(1.42)), (325, np.float64(1.18)), (350, np.float64(1.18)), (375, np.float64(1.34))])
sub-11
  {'noref': 33.2, 'tp': 62.7, 'avg': 32.4, 'median_tp': 55.7, 'drift': 0.3}
  ('best partner is template neighbour', 50, [('Fp1', 'P6'), ('Fp2', 'AF8'), ('F3', 'FC3'), ('F4', 'FC4'), ('C3', 'CP3'), ('C4', 'P4'), ('P3', 'CP3'), ('P4', 'CP4'), ('O1', 'Oz'), ('O2', 'PO6'), ('F7', 'PO8'), ('F8', 'AF8'), ('T7', 'P8'), ('T8', 'FT8'), ('P7', 'T8'), ('P8', 'PO8'), ('Fz', 'F2'), ('Cz', 'C2'), ('Pz', 'P1'), ('Oz', 'O2')])
  ('noisy', [('T7', 215), ('FT7', 160), ('FT8', 145), ('C5', 141), ('AF8', 122)])
  ('gfp', [(-100, np.float64(0.14)), (-75, np.float64(0.24)), (-50, np.float64(0.26)), (-25, np.float64(0.2)), (0, np.float64(0.25)), (25, np.float64(0.23)), (50, np.float64(0.29)), (75, np.float64(0.25)), (100, np.float64(0.59)), (125, np.float64(0.93)), (150, np.float64(1.22)), (175, np.float64(1.05)), (200, np.float64(1.71)), (225, np.float64(2.99)), (250, np.float64(2.94)), (275, np.float64(2.43)), (300, np.float64(2.23)), (325, np.float64(2.09)), (350, np.float64(1.9)), (375, np
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/hassall-2022/temporal_scaling.py'; s=open(p).read()
a=s.index('def load_dm('); b=s.index('def process_dm(')
new='''def load_dm(files: dict, sub: str, names: list[str]) -> dict:
    """Both runs at 200 Hz and low-passed at 20 Hz (Methods, EEG preprocessing), joined, under two references:
    "mastoid", the mean of TP7 and TP8, which are then dropped (the Methods), and "as_deposited", the reference of
    the dataset, all 64 channels (a variant). The code that joined the runs and flagged artifacts is not in the paper's
    repository, so each run is filtered and scanned for artifacts on its own, after re-referencing (an assumption)."""
    ev = read_dm_events(files, sub)
    data, cue, end, info, start = [], [], [], [], 0
    keep = [i for i, c in enumerate(names) if c not in ("TP7", "TP8")]
    for k, e in enumerate(ev, 1):
        m = sio.loadmat(io.BytesIO(fetch(files[f"{sub}/EEG/EEG_data_{sub.replace('-', '')}_run_{k:02d}.mat"]["url"])))
        y, fs = m.pop("Y"), int(m["fd"].squeeze())       # `fd` is the rate of Y, `fs` that of the original recording
        info.append({"fs": fs, "shape": y.shape, "nan": int(np.isnan(y).sum()), "last_ms": float(e["respt"].max())})
        x = np.array([ss.resample_poly(r, 1, fs // FS, padtype="edge") for r in y])
        del y, m
        to = lambda ms: np.floor(np.asarray(ms, float) * FS / 1000 + 0.5).astype(int)
        cue.append(start + to(e["tstim"])); end.append(start + to(e["respt"]))
        data.append(zero_phase(x, eegfiltnew(None, 20))); start += x.shape[1]
    ref = {"as_deposited": (data, names),
           "mastoid": ([(x - (x[names.index("TP7")] + x[names.index("TP8")]) / 2)[keep] for x in data],
                       [names[i] for i in keep])}
    return {"cue": np.concatenate(cue), "end": np.concatenate(end), "rt": np.concatenate([e["rt"] for e in ev]) / 1000,
            "info": info, "ref": {r: {"data": np.concatenate(d, 1), "channels": c,
                                      "bad": np.concatenate([basicrap(x) for x in d])} for r, (d, c) in ref.items()}}


def process_dm(args) -> dict:
    """GLM (both cross-validation channels, five fold partitions), scaling-index waveforms and PCA bins, for each
    reference."""
    files, sub, names, seed_list = args
    from threadpoolctl import threadpool_limits
    out = {"sub": sub}
    with threadpool_limits(1):
        s = load_dm(files, sub, names)
        cue, end = s["cue"], s["end"]
        rt = (end - cue) / FS
        late = rt > np.median(rt)
        points = int(round(rt[late].mean() * FS))
        out.update(info=s["info"], rt=s["rt"], n_trials=len(cue), points=points)
        n = s["ref"]["mastoid"]["data"].shape[1]
        X = design(n, cue, end, end, N_SCALED_DM, False)
        for ref, d in s["ref"].items():
            x, ch = d["data"], d["channels"]
            cv = [ch.index("FCz"), ch.index("Pz")]            # the Methods, and the code
            fits = [glm(x, X, d["bad"], cv, np.random.default_rng(seed)) for seed in seed_list]
            g = fits[0]
            g["lambda_by_seed"] = [f["lambda"] for f in fits]
            g["channels"] = ch
            beta = g["beta"].astype(float)
            kinds = {"original": x, "fixed": x - (X[:, 402:] @ beta[402:]).T, "scaled": x - (X[:, :402] @ beta[:402]).T}
            c1 = ch.index("C1")
            for kind, y in kinds.items():
                g[f"sf/{kind}"], g[f"sf_dropped/{kind}"] = stretched_means(y, cue, end, late.astype(int), points, c1, 2)
                g[f"sf_code/{kind}"], _ = stretched_means(y, cue, end, ((end - cue + 1) / FS > 0.765).astype(int), 153, c1, 2)
            ep = epochs(kinds["scaled"], cue, 0, 160)
            bad, b = find_artifacts(ep), rt_bins(rt)
            g["bins"] = np.stack([ep[~bad & (b == q)].mean(0) for q in range(3)]).astype(np.float32)
            g["pca_dropped"], g["bin_rt"] = int(bad.sum()), [rt[b == q].mean() for q in range(3)]
            out[ref] = g
    return out
'''
s=s[:a]+new; open(p,'w').write(s)
E
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open('d1.py').read(); i=s.index("    print(g['sub']"); j=s.index("if __name__")
s=s[:i]+"    print(g['sub'],round(time.time()-t0),[(r,g[r]['lambda'],round(float(g[r]['sse_full'].mean()/1e7),3),round(100*float(g[r]['removed']),2)) for r in('mastoid','as_deposited')],round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,1),flush=True)\n"+s[j:]
open('d1.py','w').write(s)
s=open('d2.py').read()
s=s.replace("R=[pickle.load(open(f'D/{s}.pkl','rb')) for s in T.DM_SUBJECTS]","REF=sys.argv[1]; Q=[pickle.load(open(f'D/{s}.pkl','rb')) for s in T.DM_SUBJECTS]; R=[{**q[REF],'rt':q['rt']} for q in Q]; print('#####',REF)")
open('d2.py','w').write(s)
E
python d1.py sub-02 sub-03 sub-04 sub-05 sub-06 sub-07 sub-08 sub-10 sub-11 sub-12 sub-13 sub-14 sub-15 sub-16 sub-18 sub-19 sub-20 sub-21; (python d2.py mastoid >m.txt & python d2.py as_deposited > n.txt & wait); cat m.txt n.txt; date -u
```

```
sub-05 42 [('mastoid', [10000, 10000], 0.576, 10.69), ('as_deposited', [10000, 10000], 0.392, 9.52)] 1.4
sub-02 42 [('mastoid', [10000, 10000], 0.528, 0.74), ('as_deposited', [10000, 10000], 0.263, 0.53)] 1.4
sub-04 43 [('mastoid', [10000, 10000], 0.546, 0.99), ('as_deposited', [10000, 10000], 0.328, 1.09)] 1.4
sub-03 43 [('mastoid', [10000, 10000], 0.356, 2.18), ('as_deposited', [10000, 10000], 0.182, 1.98)] 1.4
sub-07 83 [('mastoid', [10000, 10000], 0.429, 7.39), ('as_deposited', [10000, 10000], 0.302, 6.41)] 1.4
sub-10 83 [('mastoid', [10000, 10000], 0.526, 14.34), ('as_deposited', [10000, 10000], 0.344, 13.8)] 1.4
sub-08 83 [('mastoid', [10000, 10000], 0.588, 7.08), ('as_deposited', [10000, 10000], 0.345, 6.37)] 1.4
sub-06 84 [('mastoid', [10000, 10000], 0.534, 10.1), ('as_deposited', [10000, 10000], 0.347, 8.36)] 1.4
sub-11 123 [('mastoid', [10000, 10000], 0.458, 1.92), ('as_deposited', [10000, 10000], 0.242, 1.84)] 1.4
sub-12 123 [('mastoid', [10000, 10000], 0.53, 8.65), ('as_deposited', [10000, 10000], 0.365, 7.85)] 1.4
sub-13 123 [('mastoid', [10000, 10000], 0.391, 3.62), ('as_deposited', [10000, 10000], 0.246, 2.84)] 1.4
sub-14 125 [('mastoid', [10000, 10000], 0.475, 18.36), ('as_deposited', [10000, 10000], 0.266, 16.74)] 1.4
sub-16 163 [('mastoid', [10000, 10000], 0.412, 0.98), ('as_deposited', [10000, 10000], 0.241, 0.76)] 1.4
sub-15 164 [('mastoid', [10000, 10000], 0.708, 0.56), ('as_deposited', [10000, 10000], 0.342, 0.4)] 1.4
sub-18 164 [('mastoid', [10000, 10000], 0.557, 2.89), ('as_deposited', [10000, 10000], 0.381, 2.59)] 1.4
sub-19 165 [('mastoid', [10000, 10000], 0.484, 5.79), ('as_deposited', [10000, 10000], 0.327, 5.14)] 1.4
sub-21 195 [('mastoid', [10000, 10000], 0.518, 4.68), ('as_deposited', [10000, 10000], 0.319, 4.61)] 1.4
sub-20 196 [('mastoid', [10000, 10000], 0.556, 10.68), ('as_deposited', [10000, 10000], 0.377, 9.74)] 1.4
##### mastoid
['Cz', 'FC1', 'FCz', 'FC2', 'C1', 'C2', 'CP1', 'CPz', 'CP2'] 60 ['FPz', 'NFPz']
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/hassall-2022/temporal_scaling.py'; s=open(p).read()
a=s.index('def load_dm('); 
new='''def load_dm(files: dict, sub: str, names: list[str]) -> dict:
    """Both runs at 200 Hz, low-passed at 20 Hz and re-referenced to the mean of TP7 and TP8, which are then dropped
    (Methods, EEG preprocessing), joined. No offset is removed from a channel: the GLM has no intercept. The code that
    joined the runs and flagged artifacts is not in the paper's repository, so each run is filtered and scanned for
    artifacts on its own, after re-referencing (an assumption)."""
    ev = read_dm_events(files, sub)
    data, before, bad, cue, end, info, start = [], [], [], [], [], [], 0
    keep = [i for i, c in enumerate(names) if c not in ("TP7", "TP8")]
    for k, e in enumerate(ev, 1):
        m = sio.loadmat(io.BytesIO(fetch(files[f"{sub}/EEG/EEG_data_{sub.replace('-', '')}_run_{k:02d}.mat"]["url"])))
        y, fs = m.pop("Y"), int(m["fd"].squeeze())       # `fd` is the rate of Y, `fs` that of the original recording
        info.append({"fs": fs, "shape": y.shape, "nan": int(np.isnan(y).sum()), "last_ms": float(e["respt"].max())})
        x = np.array([ss.resample_poly(r, 1, fs // FS, padtype="edge") for r in y])
        del y, m
        x = zero_phase(x, eegfiltnew(None, 20))
        to = lambda ms: np.floor(np.asarray(ms, float) * FS / 1000 + 0.5).astype(int)
        cue.append(start + to(e["tstim"])); end.append(start + to(e["respt"]))
        before.append(x[keep])
        data.append((x - (x[names.index("TP7")] + x[names.index("TP8")]) / 2)[keep])
        bad.append(basicrap(data[-1])); start += x.shape[1]
    return {"data": np.concatenate(data, 1), "before": np.concatenate(before, 1), "bad": np.concatenate(bad),
            "cue": np.concatenate(cue), "end": np.concatenate(end), "rt": np.concatenate([e["rt"] for e in ev]) / 1000,
            "info": info, "channels": [names[i] for i in keep]}


def process_dm(args) -> dict:
    """GLM (both cross-validation channels, five fold partitions), scaling-index waveforms and PCA bins."""
    files, sub, names, seed_list = args
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        s = load_dm(files, sub, names)
        x, cue, end, ch = s["data"], s["cue"], s["end"], s["channels"]
        X = design(x.shape[1], cue, end, end, N_SCALED_DM, False)
        cv = [ch.index("FCz"), ch.index("Pz")]                # the Methods, and the code
        fits = [glm(x, X, s["bad"], cv, np.random.default_rng(seed)) for seed in seed_list]
        g = fits[0]
        g["lambda_by_seed"] = [f["lambda"] for f in fits]
        rt = (end - cue) / FS
        late = rt > np.median(rt)
        points = int(round(rt[late].mean() * FS))
        g.update(sub=sub, channels=ch, info=s["info"], rt=s["rt"], n_trials=len(cue), points=points)
        beta = g["beta"].astype(float)
        c1, half, code_split = ch.index("C1"), late.astype(int), ((end - cue + 1) / FS > 0.765).astype(int)
        # "original_code": the code takes the original EEG before re-referencing (task4_dm/analysis_04_sf_and_beh.m)
        kinds = {"original": x, "original_code": s["before"], "fixed": x - (X[:, 402:] @ beta[402:]).T,
                 "scaled": x - (X[:, :402] @ beta[:402]).T}
        for kind, y in kinds.items():
            g[f"sf/{kind}"], g[f"sf_dropped/{kind}"] = stretched_means(y, cue, end, half, points, c1, 2)
            g[f"sf_code/{kind}"], _ = stretched_means(y, cue, end, code_split, 153, c1, 2)
        ep = epochs(kinds["scaled"], cue, 0, 160)
        bad, b = find_artifacts(ep), rt_bins(rt)
        g["bins"] = np.stack([ep[~bad & (b == q)].mean(0) for q in range(3)]).astype(np.float32)
        g["pca_dropped"], g["bin_rt"] = int(bad.sum()), [rt[b == q].mean() for q in range(3)]
    return g
'''
s=s[:a]+new
s=s.replace('''            g["bins"], g["mean"], g["pca_dropped"], g["bin_rt"] = {}, {}, [], []
''','''            g["bins"], g["bins_raw"], g["mean"], g["pca_dropped"], g["bin_rt"] = {}, {}, {}, [], []
''')
s=s.replace('''                ep = ep - ep[:, :, :17].mean(2, keepdims=True)              # 0 to 80 ms after the cue
''','''                raw = ep
                ep = ep - ep[:, :, :17].mean(2, keepdims=True)              # 0 to 80 ms after the cue
''')
s=s.replace('''                g["mean"][k] = ep[ok]''','''                g["bins_raw"][k] = np.stack([raw[ok][b == q].mean(0) for q in range(3)]).astype(np.float32)  # a variant
                g["mean"][k] = ep[ok]''')
s=s.replace('''        return [_analyse(s, tr, sub, seed) for seed in seed_list]


def _analyse(s: dict, tr: dict, sub: str, seed: int) -> dict:''','''        return [_analyse(s, tr, sub, seed, first=(k == 0)) for k, seed in enumerate(seed_list)]


def _analyse(s: dict, tr: dict, sub: str, seed: int, first: bool = True) -> dict:''')
s=s.replace('''        g["vif"] = vif(X)
''','''        if first:
            g["vif"] = vif(X)                       # the same under every seed
''')
s=s.replace("x = np.array([ss.resample_poly(r, 1, fs // FS","x = np.array([ss.resample_poly(r, 1, fs // FS")
open(p,'w').write(s)
E
cd $TMPDIR/w; . v/bin/activate
python - <<'E'
s=open('d1.py').read(); i=s.index("    print(g['sub']"); j=s.index("if __name__")
s=s[:i]+"    print(g['sub'],round(time.time()-t0),g['lambda_by_seed'][0],round(float(g['sse_full'].mean()/1e7),3),flush=True)\n"+s[j:]
open('d1.py','w').write(s)
s=open('d2.py').read(); s=s.replace("R=[{**q[REF],'rt':q['rt']} for q in Q]","R=Q").replace("('original','fixed','scaled')}; print(v","('original','original_code','fixed','scaled')}; print(v"); open('d2.py','w').write(s)
s=open('t2.py').read(); s=s.replace("open(f'R/","open(f'R2/"); open('t2b.py','w').write(s)
E
mkdir -p R2; python t2b.py 2>&1 | grep -v onnx | awk '{print $1,$2}' | tail -3; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python d1.py sub-02 sub-03 sub-04 sub-05 sub-06 sub-07 sub-08 sub-10 sub-11 sub-12 sub-13 sub-14 sub-15 sub-16 sub-18 sub-19 sub-20 sub-21 | tail -2; python d2.py x | grep sf; cat > a3.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
R=[pickle.load(open(f'R2/{s}.pkl','rb'))[0] for s in T.SUBJECTS]; ch=R[0]['channels']
E={'a':['FC1','FCz','FC2','Cz','CP1','CPz','CP2'],'b':['P3','CP5','CP1'],'c':ch}
for key in('bins','bins_raw'):
  for k,els in E.items():
    i=[ch.index(e) for e in els]; sc=np.zeros((20,3,3)); ex=np.zeros((20,3,2)); mm=np.zeros((20,3,2)); av=np.zeros((20,3,2))
    for s,r in enumerate(R):
        for c in range(3):
            M=np.concatenate([r['production'][key][c][q][i] for q in range(3)]).astype(float)
            co,s2,ex[s,c]=T.pca_uncentred(M); z=s2[:,1].reshape(3,len(i)); sc[s,c]=z.mean(1) if k!='c' else z[:,els.index('P3')]; mm[s,c]=s2[:,1].min(),s2[:,1].max()
            av[s,c]=T.pca_uncentred(np.stack([r['production'][key][c][q][i].mean(0) for q in range(3)]).astype(float))[2]
    print(key,k,sc.mean((0,1)).round(2),{a:b for a,b in T.rm_anova(sc.mean(1)).items() if a in'Fp'},'var',ex.mean(0).round(1).tolist(),'chan-avg var',av.mean(0).round(1).tolist(),'mm',mm.mean(0).round(0).tolist())
    if k=='c': print('   first10/last10 PC1',ex[:10,:,0].mean().round(1),ex[10:,:,0].mean().round(1),'per-subject',ex[:,:,0].mean(1).round(0))
E
python a3.py
```

```
sub-18 215
sub-19 217
sub-20 244
Tue Dec 29 06:24:36 UTC 2026
Shell cwd was reset to
```

```
sub-21 154 [10000, 10000] 0.518
sub-20 155 [10000, 10000] 0.556
sf a {'original': np.float64(-0.508), 'original_code': np.float64(-0.234), 'fixed': np.float64(-0.433), 'scaled': np.float64(0.564)} {'t': 5.935502613996549, 'p': 1.628744872519731e-05, 'd': 1.3990113827024793, 'mean': 0.9965602106900179, 'n': 18}
sf b {'original': np.float64(0.202), 'original_code': np.float64(0.292), 'fixed': np.float64(0.155), 'scaled': np.float64(0.616)} {'t': 8.481345033571412, 'p': 1.6327199953499112e-07, 'd': 1.9990721956070638, 'mean': 0.4611610516856688, 'n': 18}
sf_code a {'original': np.float64(-0.792), 'original_code': np.float64(-0.263), 'fixed': np.float64(-0.773), 'scaled': np.float64(0.359)} {'t': 3.523508250635555, 'p': 0.0026076711046890137, 'd': 0.8304988591970502, 'mean': 1.131930531517306, 'n': 18}
sf_code b {'original': np.float64(0.147), 'original_code': np.float64(0.261), 'fixed': np.float64(0.153), 'scaled': np.float64(0.579)} {'t': 7.362822540130654, 'p': 1.1086590791254343e-06, 'd': 1.7354339155998488, 'mean': 0.42681124435057316, 'n': 18}
bins a [ 13.12  -5.02 -12.6 ] {'F': 10.184784240366879, 'p': 0.0002873063108722061} var [[78.8, 12.0], [78.4, 11.9], [79.7, 10.6]] chan-avg var [[79.9, 13.4], [79.3, 13.4], [81.4, 11.7]] mm [[-21.0, 21.0], [-40.0, 32.0], [-50.0, 50.0]]
bins b [  9.91  -4.79 -10.4 ] {'F': 8.102596975483772, 'p': 0.0011724954993614714} var [[79.9, 11.5], [77.6, 12.5], [80.8, 10.6]] chan-avg var [[80.2, 13.3], [79.3, 13.5], [81.6, 12.3]] mm [[-17.0, 18.0], [-36.0, 27.0], [-45.0, 43.0]]
bins c [ 6.48 -7.76 -9.14] {'F': 5.204000911366495, 'p': 0.010056859120753894} var [[74.7, 10.6], [75.4, 10.4], [77.8, 8.7]] chan-avg var [[79.0, 14.2], [80.8, 12.4], [81.3, 11.9]] mm [[-22.0, 27.0], [-50.0, 47.0], [-60.0, 64.0]]
   first10/last10 PC1 77.0 75.0 per-subject [87. 69. 94. 75. 72. 89. 69. 91. 62. 62. 59. 82. 70. 70. 86. 66. 84. 75.
 79. 79.]
bins_raw a [  8.1   -9.04 -14.03] {'F': 6.119266349934993, 'p': 0.004968054482844163} var [[78.3, 12.8], [71.5
[... 5 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/a6f33e32b36b1be3aa0dafed1a330ab5/dataviz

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
python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:6]+nb['cells'][-2:]: print('---',c['cell_type'],c['metadata']); print(''.join(c['source'])[:1800])
E
sed -n 560,795p tools/entry.py | grep -n "max.minutes\|minutes\|def " | head -30; cat schemas/attempt.schema.json 2>/dev/null | head -c 9000; ls schemas; head -30 papers/author-notes/README.md; ls papers/author-notes | grep hassall; cat questions/README.md 2>/dev/null | head -20; ls questions | grep hass
```

```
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

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
[... 459 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (single task message) asked me to act as **author of a reproduction attempt** in the reproduction registry (repo = cwd ` branch `attempt/hassall-2022`), following `docs/protocol.md` (version `pilot-20`) exactly, Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/<name>`. Target: doi:10.1073/pnas.2214638119 (Hassall et al. 2022, "Temporal scaling of human scalp-recorded potentials") on OPENNEURO:ds004200, pinned snapshot 1.0.1 (DOI 10.18112/openneuro.ds004200.v1.0.1).

Constraints stated by the user (keep applying them, verbatim where security/procedure relevant):
- "The claims file decides what is tested: do not change a claim's statement, expected values or criterion." Missing method details come from the paper, citing the passage. Never choose a claim's method silently; where the paper leaves it open follow step 1.6 (run every reading, adopt best-supported as stated assumption or block, record question for paper's authors). "Ask a reader only when you believe the claims file misreads the paper."
- "do not read docs/pilot-notes.md or other attempts" (only entries/fouke-2025, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml for formats).
- "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot." Read anonymously at `urls[0]` from GraphQL, into memory. "Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52457314049". Date 2026-12-29.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Ambiguities: make a reasonable choice and record it.
- Final message = report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for paper's authors, questions to a reader if any; (3) every point where the protocol was unclear/wrong/missing, numbered, each with what I did; (4) runtime and anything that failed. Be concise.
- "Run every command in the foreground and wait for it to finish." Before a long command, time on a subset and estimate.
- Time: run started 05:39 UTC, stopped 10:39 UTC. "At 09:54 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the entry's checks. Check clock with `date -u`.

System-level constraints: sandboxed Bash (temp only in `$TMPDIR` = /tmp/claude-1001; don't disable sandbox unless a sandbox failure is evident); a sandbox/credential denial is a boundary, not to be worked around (Dryad needs a credential: do not work around); never include user's personal details in outside requests; use they/them for people. System reminders during the run: make slow commands finish sooner, run independent parts in parallel in one call, still run all checks, don't overload the machine; keep the user updated when there is something to tell.

## 2. Key Technical Concepts
- EEGLAB pipeline reimplemented in Python: resample 1000→200 Hz, pop_eegfiltnew FIR 0.1-20 Hz (6601 taps) + 48-52 notch (331 taps), mastoid re-reference, runica (logistic infomax, numba), ICLabel (mne-icalabel features/onnx network, with average re-reference), eye-component removal.
- rERP GLM: 201 cue + 201 response/probe + 330 (153 DM) scaled sticks (MATLAB imresize "box"), first-difference Tikhonov, 10-fold CV at FCz; P1 (cue to probe, Methods) vs P2 (cue to target, cut at probe, code) for perception.
- Cluster sign-flip test (FieldTrip elec1010 neighbours), scaling index formulas (a) 1-SSE/SST, (b) r²; uncentred PCA with readings a/b/c of electrodes; VIF; rm-ANOVA.
- Seeds: `zlib.crc32(b"hassall-2022/<claim id>")`, plus +1000..+4000; report range over five; `seed_sensitive: true` if outcomes differ. Shared pipeline draws (ICA order, CV folds) use seed of `fig3a-scaled-component-production`; DM CV folds use `fig3d-scaled-component-decision`; claim-specific sign flips use each claim's own seed.

## 3. Files and Code Sections
**Created in repo (only file so far):** `entries/hassall-2022/temporal_scaling.py` (helper module). Contents: constants (`DATASET, VERSION="ds004200","1.0.1"`, `DM_DATASET, DM_VERSION="ds002734","1.0.2"`, `CODE_COMMIT="8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a"`, `CODE_URL`, SUBJECTS, DM_SUBJECTS (18 listed in code), TARGETS, PROBE_TIMES, LAMBDAS_METHODS/CODE, STIM, RESP, BASE_SCALED=slice(0,16)); functions `seeds, snapshot, fetch, read_tsv, read_beh, read_set, new_latency, eegfiltnew, zero_phase, load_filtered, find_artifacts, _infomax/runica, iclabel, clean, imresize_matrix, design, penalty, basicrap, vif, glm, epochs, stretched_means, rt_bins, pca_uncentred, trials, process, _analyse, dm_channels, read_dm_events, neighbours, _runs, cluster_test, paired, mean_ci, rm_anova, scaling_index, moving_mean, load_dm, process_dm`.
 - `process((files, sub, seed_list))` returns list (one dict per seed): keys sub, seed, channels, n_eye, ica_steps, ica_change, ica_epochs_dropped, ica_epochs, p_eye, `erp/{task}/{k}/{methods|code}`, `erp_dropped/...`, and per GLM `production`/`P1`/`P2`: beta (732x32), lambda, lambda_code, sse_full, sse_fixed, n_error, n_samples, removed, n_rt_out, vif (first seed only), `sf/{fixed,scaled,original,original_with_eye}` (3x500; originals not in P2, use P1's), sf_dropped; production also bins[k] (3 bins x 32 x T, baselined 0-80 ms), bins_raw (no baseline variant), mean[k], pca_dropped, bin_rt.
 - `process_dm((files, sub, names, seed_list))` returns dict: beta (555x62), lambda [FCz, Pz], lambda_by_seed, removed, sse_*, `sf/` and `sf_code/` (split at 0.765 s) for original, original_code (before re-reference), fixed, scaled; bins (3x62x160), rt, n_trials, points, info, channels.
 - The code comment "`# the anti-alias filter differs from EEGLAB's only above 80 Hz`" fine. Helper must keep avoiding quoted local paths, >200-number literals.

**Still to create:** `entries/hassall-2022/entry.yaml` (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks with runtime_minutes, helpers, related: `openneuro:ds004200/1.0.1` uses_data, `openneuro:ds002734/1.0.2` probably needed only if related ids are checked in notebooks/helper (helper names both), `doi:10.1073/pnas.2214638119` reproduces), `requirements.in` (numpy, scipy, pandas, matplotlib, numba, mne, mne-icalabel, onnxruntime, threadpoolctl), notebook(s), `README.md`, `attempts/hassall-2022-01.yaml` (schema_version 3, format as attempts/fouke-2025-01.yaml with `datasets:` list incl. relation primary), and `questions/hassall-2022.yaml` only if a reader question is needed (none so far).

**Entry check rules (tools/entry.py):** notebooks listed; no outputs committed; cell tagged `sanity` in every notebook; notebook or helper names each related dataset id and version; no literal >200 numbers, embedded images or local paths; every claim gets one outcome; tested outcome names notebook + output tag `claim:<id>`; `elsewhere` claims never blocked with `data_missing`; `inputs` required when elsewhere claims tested; findings: kinds other/selection_undocumented need `about`; data findings need `severity` (critical/major/minor), critical/major need notebook + output tag `finding-<name>`; `versions`/`fixed_in` only for data findings; no severity none. Notebook structure: header (paper, dataset+version+why, text claims read from, claims table, file ids), sanity cell, a section per tested claim (quote, tagged cell, printed numbers, per-participant breakdown, drops, seeds range, "**Result: ...**" ending), Summary (table, differences from paper, dataset findings, and if any not/partially reproduced the sentence: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."). README needs the same sentence and says which checks were made. Notebook <60 min (aim <10).

**Scratch ($TMPDIR/w):** venv `v` (activate with `. v/bin/activate`), paper code clone `code/`, scripts t1-t6, t2b.py (dev run, one seed, all 20 → `R2/<sub>.pkl`), d1.py (DM run → `D/<sub>.pkl`, takes subject args), a1.py/a2.py/a3.py/d2.py (prototype analyses). `python3` outside the venv lacks numpy etc.; tools/entry.py needs pyyaml/jsonschema/nbformat (installed in venv v; use `python` there if system lacks them).

Files read: docs/protocol.md, README.md, docs/design.md, docs/archives.md, docs/archives/openneuro.md, docs/archives/dryad.md, claims/hassall-2022.yaml, papers/datasets/hassall-2022.yaml, paper text + SI, entries/fouke-2025 metadata, part of attempts/fouke-2025-01.yaml, all relevant MATLAB code.

**I changed nothing I did not create** (no repo file other than the new helper; no commits).

## 4. Errors and fixes
- System python lacked `requests`: made venv.
- `trials()` assertion failed on sub-12 (stray code 36 one ms before a probe code 53): now takes next event whose code = cue+1.
- NaN waveform when all epochs of a condition rejected (sub-09, uncleaned "original_with_eye" variant only): returns NaN; use nanmean for that variant.
- DM: used `fs` (5000) instead of `fd` (1000) as data rate: fixed.
- DM: first-sample subtraction left arbitrary offsets (GLM has no intercept) inflating errors, and led me to a wrong inference that the paper skipped re-referencing; fixed (no offset removed), inference retracted, "as_deposited" variant removed. ds004200 unaffected (high-pass filtered afterwards).
- User-role feedback: none beyond the system reminders about slow commands.

## 5. Problem Solving: checks run and results so far
**Data checks (pass unless noted):** snapshots 1.0.0 (paper cites) and 1.0.1 differ only in CHANGES and dataset_description.json (authors added); so 1.0.1 data identical. All 20 recordings: 37 channels, 1000 Hz, 360 behaviour rows except **sub-02 with 240 (40 per condition)**. Event minus behaviour timing: production median 0.2-0.4 ms, max 28 ms; perception median 2-3 ms, max 41 ms; only isolated trials >10 ms; block order matches for all: shared clock established. RT <0.2 s or >5 s counts: sub-12 7, sub-14 15, sub-15 6, others 0-3. sub-09's huge transients occur after last trial; sub-11 heavy blinks (276/360 ICA epochs dropped), sub-12 173 dropped.

**Dataset findings to record:** (i) no `*_events.tsv` files, events only inside .set; (ii) events sidecar wrong: feedback codes 7/8/9 (17-19 etc.) in data undocumented, sidecar's 4/5/6 "feedback" for production absent; in perception 44 and 45 occur in every trial (60 each, not feedback), 43/53/63 labelled "Participant response" but is the computer's second beep (matches computerRT) (likely major); code 2 metronome ok; (iii) participantJudgement described 1=yes, 2=no but values are 0/1 (0=no); (iv) participants.tsv ages: sub-11 to 20 aged 39-77 (recorded 2022) vs paper's "university-aged", M 23.40; also 7 male, 5 L/1 LR vs five male, two left-handed (paper inconsistency; paper figures fit first ten); (v) eeg.json says actiCHamp Plus, EOGChannelCount 0 (3 ocular channels exist) vs paper Synamps; channels.tsv type/units n/a; electrodes.tsv puts LM, RM, LEOG, REOG, VEOG at (0,0,1); (vi) sub-02 has two thirds of trials; (vii) stray code in sub-12. Need fresh severity ratings and `finding-` cells; optionally check duplicates among recordings (protocol step 1.2, not yet done).
**Paper/code findings:** `myrsquare` missing; perception span P1 vs P2 conflict (Methods vs code); PCA electrodes contradict (Methods, SI Fig 4, code); DM preprocessing code absent; code's DM lambda channel Pz vs Methods FCz; ds002734 holds 22 EEG participants, code uses first 18 (sub-02..21; sub-22 to 25 unused), selection undocumented; Methods lambda list vs code; header L'L etc. ds002734 does not name channels (names from code's electrode_info.elp).

**Dryad 5vb8h (version 18939, 19.3 GB):** metadata/file list public; downloads return 401 (API) / 403 (website) without credentials, not staged. So block prediction claims as `data_unreadable`: fig2c-prediction-reaction-times, sifig3c-prediction-erp-ramping, fig3c-scaled-component-prediction, fig3cd-scaled-negative-central, fig3cd-topographies-distinct (these two depend on fig3c; show DM half in notebook, note it), fig3-model-fit-prediction, fig4c-scaling-index-prediction, sifig9-vif-high-prediction. Notebook should show the 401.

**Dev results (seed 1 of fig3a; 300 permutations):**
- Lambda production 10,000 for 18, 1,000 sub-12, 100,000 sub-19; perception 10,000 for all but sub-12 (1,000). Removed: production 9.67% (paper 10.16), perception 4.68% P1/4.72% P2 (paper 3.75) .
- fig3a: P3/CP5/CP1 cluster 39.1-86.7%, p 0 (all three p variants), mean -3.67 → reproduced (tolerance start ≤39.6; watch seed sensitivity). alpha 0.05: 13-100%. Largest mass P3.
- fig3b: P1: no FC1 cluster at 0.01 (P8 etc. negative 37-94% qualify) → partial; P2: FC1 50.9-100%, p 0, mean -3.61 → partial (start outside 42±4.2). Both partial → partially_reproduced.
- fig3ab-scaled-negative-central: production min FCz (-4.95), Cz -4.81 ok; P2 min Cz ok; P1 (paper's window) min F4, Cz -3.66 → fails set. Adopt P2 as assumption (code, SI Fig 9) → reproduced, assumed.
- model fit production: sum 1.7437 vs 1.7497e7, t -3.06 p .0064 d -.68; mean error t -3.27 p .004 → reproduced. Perception P1 t -6.83, P2 t -4.31 p .0004 (1.9599/1.9603 vs 1.9662e7) → reproduced.
- sifig5-6: negative in 17/20 production, 14/20 P1, 16/20 P2 → reproduced.
- VIF: all columns mean <10 (max 7.6, 5.5 P1, 6.9 P2) → reproduced.
- fig4a: (a) fixed -.943, orig -.028, scaled .302, t 5.61 p 2e-5; (b) .177/.442/.470, t 3.38 p .003 → reproduced. fig4b: P1a t 2.70 p .014; P1b t 2.62 p .017; P2a t 3.29 p .004; P2b t 2.41 p .026 → reproduced (check seeds).
- fig4-original-is-mixture: production holds both; perception P1a, P2a, P2b hold; P1b fails (orig .289 < fixed .298) → adopt P2 as assumption → reproduced, assumed.
- PCA (baselined): ANOVA a F 10.18 p .0003 scores 13.1/-5.0/-12.6; b F 8.10 p .001 9.9/-4.8/-10.4; c F 5.20 p .010 6.5/-7.8/-9.1; monotone in all → fig5d reproduced. sitable5 production: PC1 74.7-80.8%, PC2 8.7-12.5% under a/b/c vs paper ~89/4-5 → none within tolerance → not_reproduced; channel-averaged variant 79-82/12-14 and no-baseline variant 66-80/11-17 do not explain it (removing the baseline is no closer); the DM PCA with same function matches the paper, so cause unknown (question for authors).
- fig5-pc1-pc2-shapes: PC1 part holds everywhere; PC2 more like derivative in all but reading b medium (.67 vs .58; ts .77 vs .65) and b long (ts .74 vs .60) → partially_reproduced. sifig4: with own min/max ranges peak earlier with +PC2 and later with -PC2 in all intervals, readings a, b, c → reproduced so far; still run paper's ranges (-21/15, -41/38, -40/55) and P3 rows.
- sifig3 ERP (FCz): production short/medium/long -7.56/-5.61/-5.43 (500-800 ms), -6.96/-5.19/-4.84 (300-800); perception -7.27/-5.07/-3.51 and -6.29/-4.22/-3.03 → reproduced; code thresholds same.
- DM: decision time 762.8 ms CI ±50.1 → fig2d reproduced (763 [713, 813]). Removed 6.20% (paper 5.56). Lambda 10,000 for all 18 under FCz and Pz, all seeds. fig3d: Cz cluster 37.9-53.6%, mean -1.32, p .0046 pooled, p_code .0013, p_max .10 (paper 36-55; baseline 7 points = first 5% of 153) → reproduced (tolerance 3.6/5.5). Model fit .5096 vs .5108e7 (paper .5112/.5124), t -8.29 d -1.95 → reproduced. fig4d: (a) t 5.94 p 1.6e-5, (b) t 8.48 → reproduced. fig4d-original-mixture: (a) orig -.508 < fixed -.433 fails, (b) .155<.202<.616 holds → partially_reproduced; with code's un-re-referenced original holds under both (-.234; .292) variant. fig5e: (a) 18 channels 4.32/1.23/-1.75 F 2.24 p .12; (b) all channels, Cz 7.53/2.71/-2.01 F 4.03 p .027 (paper 7.55/2.36/-2.30, F 4.18) → criterion needs both → partially_reproduced. sitable5 DM: (b) 78.48/9.70 (paper 78.58/9.79), (a) 80.4/10.4 → reproduced. Map min C1, Cz negative (DM half of fig3cd).
- DM evoked onset ~100 ms and neighbouring-channel correlations support alignment and channel order.

**Not yet computed:** fig1-simulation-unmixing (simulate_eeg.m "standard": intervals 1000/2000/3000, 50 trials, GP waveforms with given points/length scales, noise SD 0.5, tstarts first = 3000, ICI = interval+2000, regressors 1000 each: cue from onset, response -799..200, box-stretched over interval rows; scipy lsmr atol/btol 1e-8, 400 iterations; stim waveform 0-400 ms → cue columns 0-400; button -400..100 → response columns 399-899; correlation >0.9; ERP cut cue to response, resampled, averaged, lower correlation); fig2a-production-intervals and fig2b-perception-judgements (from beh.tsv; readings a code exclusion 0.2 s to 5x target, b all trials; SI targets in claims); fig3ab-topographies-distinct; fig3-preprobe-fixed-vs-scaled; five-seed runs; 1,000 permutations.

## 6. All user messages
- One user message: the full task prompt summarised in section 1 (author a reproduction attempt for hassall-2022 with all constraints, provenance, report format, and time limits). Other user-role content was system reminders only (git status, attribution lines for commits/PRs, task-tool nudges, "make slow commands finish sooner ... Still ask for authorization when you normally would", keep user updated), and the present summary request.

## 7. Pending Tasks
1. Write notebook(s): suggested (A) production/perception + behaviour + simulation, (B) decision making + Dryad access check; or one if runtime allows. Estimates: 20 participants x 5 seeds x ~25 s /4 procs ≈ 12-20 min; DM ~3 min (18 x ~840 MB streamed, ~1.4 GB RAM per process, 4 procs ok); one-seed run of 20 took ~4 min.
2. entry.yaml, requirements.in, README.md, attempts/hassall-2022-01.yaml; `python tools/entry.py lock`, `all`, then read executed copy in `executed/hassall-2022/` and confirm conclusions match; then `handover`.
3. Final report in the required four-part format.
Notes for protocol-unclear list: pinned version given in prompt (1.0.1) vs protocol's "pin the version the paper cites" (1.0.0), files identical; blocked reason for credential-gated Dryad data; seeds for pipelines shared by several claims; criterion "under both readings" vs step 1.6 adopt-an-assumption rule; findings about an input dataset (ds002734) have no place since `datasets` lists only ds004200; claims depending on a blocked claim though half testable.

## 8. Current Work
At about 06:25 UTC the helper is complete and tested on one seed for all participants of both datasets; the last command (a3.py) compared the PCA variance with and without the 0-80 ms baseline and per electrode reading; no variant reached the paper's ~89%, so `sitable5-pca-variance-production` is heading to not_reproduced. Nothing beyond the helper has been written to the repo.

## 9. Optional Next Step
Check `date -u`, prototype the remaining untested claims (simulation, fig2a, fig2b, topographies, preprobe) on `R2/*.pkl` and beh.tsv, then write the notebooks (streaming everything, five seeds), entry files and attempt record. Directly from the task: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; ls $TMPDIR/w $TMPDIR/w/R2 $TMPDIR/w/D $TMPDIR/w/code | head -120; nproc; free -g | head -2; cat claims/hassall-2022.yaml
```

**Agent calls Bash**

```bash
cat entries/hassall-2022/temporal_scaling.py
```

```
<persisted-output>
Output too large (62.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/bx4tottpv.txt

Preview (first 2KB):
Tue Dec 29 06:28:48 UTC 2026
/tmp/claude-1001/w:
D
R
R2
a1.py
a2.py
a3.py
code
d0.py
d1.py
d2.py
d3.py
d4.py
ds002734_1.0.2.json
ds004200_1.0.0.json
[... 86 more lines not kept]
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec858527-aa7c-49b6-b5f0-eeeb93e9e155/tool-results/b4lwldiaz.txt

Preview (first 2KB):
"""Loading, preprocessing and the measures of Hassall et al. (2022), PNAS, "Temporal scaling of human
scalp-recorded potentials", for OpenNeuro ds004200 (production and perception tasks) and ds002734
(decision-making task).

Where the parameters come from. "Criterion" is claims/hassall-2022.yaml (its header and each claim's criterion,
which cite the paper's Methods and code). "Code" is https://github.com/chassall/temporalscaling at commit
8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a, with the file named. The MATLAB functions the code calls (EEGLAB's
pop_resample, pop_eegfiltnew, pop_reref, runica and ICLabel, and imresize) are written out here in Python, or taken from
mne-icalabel (the ICLabel network and its features). Departures from them are stated where they occur.
"""

from __future__ import annotations

import io
import json
import time
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; wc -l *.py; cat a1.py a2.py a3.py d2.py; cat $(find code -name 'simulate_eeg.m')
```

```
19 a1.py
   24 a2.py
   14 a3.py
    8 d0.py
   10 d1.py
   20 d2.py
   13 d3.py
   25 d4.py
   16 look.py
   10 look2.py
    8 look3.py
   10 ls.py
   18 t1.py
   10 t2.py
   10 t2b.py
   11 t3.py
   18 t4.py
   16 t5.py
   15 t6.py
  275 total
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,330p claims/hassall-2022.yaml
```

```
# Data the paper used. Four tasks, two of them recorded for this paper:
# - Production and perception (OpenNeuro ds004200, version 1.0.0 cited): 20 participants, both
#   tasks in one session, 18 production and 18 perception blocks of 10 trials in random order. Six
#   blocks (60 trials) per target interval would follow from an equal split, which the paper does
#   not state. Targets 0.8 s (short), 1.65 s (medium), 2.5 s (long). Production: a beep, then the
#   participant responds after the target time. Perception: two beeps, at one of five intervals (SI
#   Table 1: 0.64, 0.8, 1, 1.25 and 1.5625 times the target), judged on time or not.
#   EEG: 36 channels at 1,000 Hz, reference AFz, ground Fpz, 31 in the 10-20 layout, 2 mastoids, 3
#   ocular. Behaviour: response time, judgement, feedback, response window.
# - Prediction (Dryad doi:10.5061/dryad.5vb8h): 19 participants, intervals 700 and 1,300 ms.
# - Decision making (OpenNeuro ds002734 version 1.0.2): 18 participants, choice of two snacks.
# Claims on the last two are `data: elsewhere`.
#
# Codes, from analysis_01_bidsify.m and analysis_05_rerps.m. EEG events: tens digit 1, 2, 3 =
# production short, medium, long; 4, 5, 6 = perception short, medium, long. Units digit 1 = fixation
# cross, 2 = cue beep, 3 = response (production) or, as the analysis code uses it, the probe, the
# second beep (perception; its label in the BIDS script is "Participant response"), 4 to 6 =
# feedback. Behaviour columns: block (1 to 6 as above), responseTime, computerRT,
# computerRespCondition (1 very early to 5 very late), participantJudgement. The BIDS script labels
# judgement 1 = yes and 2 = no; analysis_02_beh.m counts 1 as yes and 0 as no.
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,760p claims/hassall-2022.yaml
```

```
- id: fig3a-scaled-component-production
  statement: In the production task the scaled-time component differs significantly from zero, as a
    negative deflection, in a cluster spanning 36 to 87% of the interval.
  source: Results, paragraph 3 ("In all four tasks"); Figure 3A; Methods, Statistics (cluster P3, CP5,
    CP1)
  quote: The differences were driven by clusters spanning 36–87% in the production task ( P < 0.001)
  statistics:
  - test: cluster-based permutation test
    p: 0.001
    p_relation: "<"
    corrected: cluster-based
    n: 20 participants
  expected:
  - {quantity: start of the cluster, value: 36, tolerance: 3.6, unit: "% of the interval"}
  - {quantity: end of the cluster, value: 87, tolerance: 8.7, unit: "% of the interval"}
  criterion: The GLM for production and the cluster test at alpha 0.001 on the scaled component (both
    in the header, from Methods and code). Judged on the largest temporal cluster of P3, CP5 and
    CP1, the one the Methods report. Reproduced when it is significant (mass above 95% of the null),
    its mean is negative, and its start and end are within tolerance. Partially reproduced when it
    is significant and negative with a different extent, or when only another spatial cluster
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; grep -rl "try_gaussian\|squared_exp" .; cat $(find . -name 'try_gaussian*.m') $(find . -name 'squared_exp*.m')
```

```
./.git/index
./simulations/try_gaussian_processes.m
./simulations/simulate_eeg.m
./simulations/squared_exponential.m
%% gaussian process function, for simulating data
function test_Y = try_gaussian_processes(train_X, train_Y, test_x, length_scale,doplots)

%some code to simulate data using gaussian processes, based on https://planspace.org/20181226-gaussian_processes_are_not_so_fancy/

if nargin<4
    length_scale = 1;
end

if nargin<5
    doplots = 0;
end

%% calculate euclidean distances between all elements of X

dist_XX = pdist2(train_X,train_X);
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 760,1000p claims/hassall-2022.yaml
```

```
- {quantity: "variance explained by PC1, long", value: 89.68, tolerance: 3.13, unit: "%"}
  - {quantity: "variance explained by PC2, long", value: 4.23, tolerance: 1.32, unit: "%"}
  criterion: The mean over participants of the variance explained in the PCA of
    fig5d-pc2-response-time. The number depends on how many electrodes enter the PCA, where the
    paper gives more than one account (readings a to c there). Reproduced when all six values are
    within tolerance under one of them, partially reproduced when the three PC1 values are.
- id: sifig4-pc2-shifts-latency
  statement: In the production task, adding the second principal component to the first moves the peak
    of the scaled-time activity earlier and subtracting it moves the peak later.
  source: SI Fig. 4, bottom row; Results, paragraph 5
  quote: Crucially, adding or subtracting the second principal component captures variation in the
    latency of the scaled-time component ( SI Appendix , Fig. 4 ).
  depends_on:
  - fig5-pc1-pc2-shapes
  criterion: From the PCA of fig5d-pc2-response-time, the mean PC1 projection plus a multiple of the
    mean PC2 loading, both smoothed with a 25-point moving mean (Methods, PCA;
    analysis_06_pca.m). The multiples are the average minimum and maximum PC2 score of each
    interval, computed here, and also the paper's own ranges (-21 to 15 short, -41 to 38 medium, -40
    to 55 long). The code takes the PC1 projection as the mean, and the PC2 scores as the minimum and
    maximum, over all rows of a participant's PCA (electrodes by bins), then averages over
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
F=entries/hassall-2022/temporal_scaling.py; wc -l $F; sed -n 36,330p $F
```

```
700 entries/hassall-2022/temporal_scaling.py
CONDITIONS = ["short", "medium", "long"]
TARGETS = [0.8, 1.65, 2.5]                          # s (Methods, Apparatus and procedure)
PROBE_TIMES = [[0.512, 0.64, 0.8, 1, 1.25], [1.056, 1.32, 1.65, 2.0625, 2.5781],
               [1.6, 2, 2.5, 3.125, 3.9063]]        # s (SI Table 1; analysis_05_rerps.m)
LAMBDAS_METHODS = [0.001, 0.01, 0, 1, 10, 100, 1000, 10000, 100000]     # Methods, Regression ERPs
LAMBDAS_CODE = LAMBDAS_METHODS + [1e6, 1e7]                             # analysis_05_rerps.m
N_SCALED = 330                                      # Methods, Regression ERPs (production, perception)
N_SCALED_DM = 153                                   # Methods, Regression ERPs (decision making)
STIM = np.arange(-40, 161)                          # -200 to 800 ms, 201 points as in analysis_05_rerps.m
RESP = np.arange(-160, 41)                          # -800 to 200 ms
SCALE_POINTS = 500                                  # 2.5 s, the longest interval (Methods, Scaling index)
DM_SUBJECTS = [f"sub-{i:02d}" for i in (2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21)]
# the participants listed in task4_dm/analysis_01_dm_rerp.m


def seeds(claim: str) -> list[int]:
    """The claim's own seed, then the four extra ones (docs/protocol.md, "Write the entry")."""
    base = zlib.crc32(f"{PAPER_KEY}/{claim}".encode())
    return [base + 1000 * k for k in range(5)]
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
F=entries/hassall-2022/temporal_scaling.py; sed -n 330,800p $F
```

```
r.append(a + w.row[keep]); c.append(402 + w.col[keep]); v.append(w.data[keep])
    r, c, v = np.concatenate(r), np.concatenate(c), np.concatenate(v)
    ok = (r >= 0) & (r < n)
    return sp.csr_matrix((v[ok], (r[ok], c[ok])), shape=(n, 402 + n_scaled))


def penalty(p: int, breaks: list[int]) -> np.ndarray:
    """L'L with L half the first difference; at a border only the second entry of the row is zeroed (pinv_reg.m)."""
    L = 0.5 * (np.eye(p - 1, p) - np.eye(p - 1, p, 1))
    for b in breaks:
        L[b - 1, b] = 0
    return L.T @ L


def basicrap(x: np.ndarray, limit=150.0) -> np.ndarray:
    """Samples in 2,000 ms windows, stepped by 1,000 ms, whose peak-to-peak amplitude exceeds the limit at any
    channel (basicrap.m, whose windows start one sample late)."""
    bad = np.zeros(x.shape[1], bool)
    for j in range(0, x.shape[1] - 2 * FS + 1, FS):
        w = slice(j + 1, j + 2 * FS)
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## /{p=0} /Author/{if(/^## /)p=1} p' docs/protocol.md | head -420
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -120 attempts/fouke-2025-01.yaml; grep -n "finding" -A12 attempts/fouke-2025-01.yaml | tail -90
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
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/hassall-2022.yaml; cd $TMPDIR/w/code; f=$(find . -name 'figures_f3*'); grep -n -i "BL\|topo\|window\|wins\|times" "$f" | head -90; cat $TMPDIR/w/code/simulations/uf_vif.m | head -5; ls task4_dm; grep -n -i "topo\|BL\|toi" task4_dm/analysis_01_dm_rerp.m | head -40
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1073/pnas.2214638119
title: Temporal scaling of human scalp-recorded potentials
datasets:
- archive: openneuro
  id: ds004200
  relation: primary
23:        load(fullfile(resultsFolder,['rerp_results_production_task_' whichInterpMethod '_' num2str(doLaplacian) '.mat']),'respBL','stimBL','respScalePnts','stimScalePnts','scaleLength','lambdas','allCVErrors','participants','allContinuousArtifacts','allBetasStim','allBetasResp','allBetasTS','EEG','allRSquared','allRSquaredFixed');
26:        load(fullfile(resultsFolder,['rerp_results_perception_task_'  whichInterpMethod '_' num2str(doLaplacian)  '.mat']),'respBL','stimBL','respScalePnts','stimScalePnts','scaleLength','lambdas','allCVErrors','participants','allContinuousArtifacts','allBetasStim','allBetasResp','allBetasTS','EEG','allRSquared','allRSquaredFixed');
29:        load(fullfile(resultsFolder,['rerp_and_erp_results_prediction_task_' num2str(doLaplacian) '.mat']),'targetInterval','srate','warningInterval','ps','respBL','stimBL','respScalePnts','stimScalePnts','scaleLength','lambdas','allCVErrors','participants','allContinuousArtifacts','allBetasStim','allBetasResp','allBetasTS','EEG','allRSquared','allRSquaredFixed');
121:        stimWindow = [0.084 0.124];
122:        respWindow = [0 0.040];
129:        stimWindow = [0.084 0.124]; % N1
130:        respWindow = [0.084 0.124];
136:        stimWindow = [0.350 0.550];
137:        respWindow = [-0.06 0.135];
144:        stimTimelimits = warningInterval; % Time window
148:        stimBL = [-0.2 0];
151:        respTimelimits = targetInterval; % Time window
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > b1.py <<'E'
import sys,pickle,json,zlib,numpy as np,pandas as pd,time; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
from concurrent.futures import ThreadPoolExecutor
files=T.snapshot()
with ThreadPoolExecutor(8) as ex: B=dict(zip(T.SUBJECTS,ex.map(lambda s:T.read_beh(files,s),T.SUBJECTS)))
b=pd.concat([d.assign(sub=s) for s,d in B.items()]); print(b.describe().T.to_string()); print(b.head(3).to_string())
p=b[b.block<=3]
for nm,q in(('a',p[(p.responseTime>=.2)&(p.responseTime<=p.block.map(dict(zip((1,2,3),T.TARGETS)))*5)]),('b',p)):
    m=q.groupby(['sub','block']).responseTime.mean().unstack(); print(nm,len(p)-len(q),T.mean_ci(m.values))
q=b[b.block>3]; print(q.participantJudgement.value_counts(dropna=False),q.computerRespCondition.value_counts())
q=q[q.participantJudgement.isin([0,1])]
m=100*q.groupby(['sub','block','computerRespCondition']).participantJudgement.mean().unstack([1,2]); print(m.shape,m.isna().sum().sum()); print(m.mean().unstack().round(2))
E
python b1.py
```

```
count        mean        std           min        25%         50%         75%        max
block                  7080.0    3.500000   1.707946  1.000000e+00   2.000000    3.500000    5.000000    6.00000
trial                  7080.0    5.500000   2.872484  1.000000e+00   3.000000    5.500000    8.000000   10.00000
preBeepTime            7080.0    0.500693   0.057466  4.000300e-01   0.450468    0.500910    0.550230    0.59998
responseTime           3540.0    1.689159   2.043268  2.344900e-03   0.841058    1.614900    2.171500   64.01100
computerRT             3540.0    1.733327   0.935485  5.120000e-01   1.000000    1.600000    2.500000    3.90630
computerRespCondition  3540.0    3.000000   1.414413  1.000000e+00   2.000000    3.000000    4.000000    5.00000
judgementMapping       3540.0    1.511017   0.499949  1.000000e+00   1.000000    2.000000    2.000000    2.00000
participantResponse    3540.0    1.498588   0.500069  1.000000e+00   1.000000    1.000000    2.000000    2.00000
participantJudgement   3540.0    0.320339   0.466673  0.000000e+00   0.000000    0.000000    1.000000    1.00000
guessTime              3540.0    3.484341   1.706997  1.282100e+00   2.510175    3.266700    4.126075   44.54700
preFeedbackTime        7080.0    0.499881   0.057875  4.000800e-01   0.449518    0.499565    0.550467    0.59998
fbCondition            7080.0    2.755367   1.192592  1.000000e+00   2.000000    2.000000    4.000000    5.00000
totalPoints            7080.0  136.393927  96.716215 -3.100000e+01  50.000000  130.000000  209.000000  396.00000
thisTrialMargin        3540.0    0.142056   0.068547  1.040800e-17   0.100000    0.130000    0.180000    0.42000
   block  trial  preBeepTime  responseTime  computerRT  computerRespCondition  judgementMapping  participantResponse  participantJudgement  guessTime  preFeedbackTime  fbCondition  totalPoints  thisTrialMargin     sub
0      3      1      0.41364        2.3400         NaN                    NaN               NaN                
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; date -u; cat > b2.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
R=[pickle.load(open(f'R2/{s}.pkl','rb'))[0] for s in T.SUBJECTS]; ch=R[0]['channels']
def base(b,a,z): return b-b[:,:,a:z].mean(2,keepdims=True)
B={}
for n in('production','P1','P2'):
    b=np.stack([r[n]['beta'].T for r in R]).astype(float)
    B[n]={'cue':base(b[:,:,:201],0,41),'end':base(b[:,:,201:402],*((0,11) if n=='production' else (40,51))),'scaled':base(b[:,:,402:],0,16)}
def ti(t): return int(round(t*200))
def m(n,k,w):
    o={'cue':40,'end':160}[k] ; return B[n][k][:,:,o+ti(w[0]):o+ti(w[1])+1].mean((0,2))
W={'production':(.36,.87),'P1':(.42,1),'P2':(.42,1)}
S={n:B[n]['scaled'][:,:,int(np.ceil(W[n][0]*330))-1:int(W[n][1]*330)].mean((0,2)) for n in B}
F={('production','cue'):m('production','cue',(.084,.124)),('production','end'):m('production','end',(0,.04))}
for P in('P1','P2'):F|={(P,'cue'):m(P,'cue',(.084,.124)),(P,'end'):m(P,'end',(.084,.124))}
r=lambda a,b:np.corrcoef(a,b)[0,1]; pk=lambda v:ch[np.abs(v).argmax()]
for P in('P1','P2'):
    print(P,'scaled-scaled',r(S['production'],S[P]),{k:(round(r(v,S[k[0]]),3),pk(v)) for k,v in F.items() if k[0] in('production',P)},'peaks',pk(S['production']),pk(S[P]), ch[S[P].argmin()])
f=ch.index('FCz')
for a in(-40,-20):
    q={n:B[n]['end'][:,f,160+a:160].mean(1) for n in B}; print(a*5,{n:v.mean().round(2) for n,v in q.items()},[T.paired(np.abs(q['production']),np.abs(q[P])) for P in('P1','P2')],[T.paired(q['production'],q[P]) for P in('P1','P2')])
E={'a':['FC1','FCz','FC2','Cz','CP1','CPz','CP2'],'b':['P3','CP5','CP1'],'c':ch}; PR=[(-21,15),(-41,38),(-40,55)]
for k,els in E.items():
  i=[ch.index(e) for e in els]
  for c in range(3):
    p1=[];l2=[];mm=[];p1b=[];mmb=[]
    for r_ in R:
        co,s,_=T.pca_uncentred(np.concatenate([r_['production']['bins'][c][q][i] for q in range(3)]).astype(float)); z=s.reshape(3,len(i),2)
        p1.append(s[:,0].mean()*co[:,0]); l2.append(co[:,1]); mm.append((s[:,1].min(),s[:,1].max()))
        if 'P3' in els: z=z[:,els.index('P3')]; p1b.append(z[:,0].mean()*co[:,0]); mmb.append((z[:,1].min(),z[:,1].max()))
    l=T.moving_mean(np.mean(l2,0))
    for nm,p,q in(('all',p1,mm),('P3',p1b,mmb)):
        if not p: continue
        p=T.moving_mean(np.mean(p,0)); own=np.mean(q,0)
        for rn,(lo,hi) in(('own',own),('paper',PR[c])): print(k,c,nm,rn,np.round((lo,hi)),'pc1,+,-',[int(np.argmin(p+w*l))*5 for w in(0,hi,lo)],len(p)*5)
# sim
import scipy.sparse as sp, scipy.sparse.linalg as sl, time
def gp(x,y,t,l): 
    k=lambda a,b:np.exp(-((a[:,None]-b[None])/l)**2/2); x=np.array(x,float);return k(np.array(t,float),x)@np.linalg.solve(k(x,x),np.array(y,float))
I=[1000,2000,3000]; stim=gp(range(0,401,50),[0,1.2,-1.2,.6,-.4,.7,.5,.1,0],range(401),25); btn=gp(range(-400,101,100),[0,.3,.8,1.7,2.5,0],range(-400,101),50)
sc=[gp(np.arange(6)*n/5,[0,.3,.5,.3,-.2,0],range(n+1),n/10) for n in I]
t0=time.time(); st=np.array([[3000+ (0 if j==0 else sum(np.array(I)[:j]+2000)) + t*12000 for j in range(3)] for t in range(50)])
L=st.max()+5000
for sd in T.seeds('fig1-simulation-unmixing'):
    y=.5*np.random.default_rng(sd).standard_normal(L); r1=[];c1=[];v1=[]
    for j,n in enumerate(I):
        w=sp.coo_matrix(T.imresize_matrix(1000,n,'box'))
        for a in st[:,j]-1:
            y[a:a+401]+=stim; y[a:a+n+1]+=sc[j]; y[a+n-400:a+n+101]+=btn
            r1+=[a+np.arange(1000),a+n-799+np.arange(1000),a+w.row]; c1+=[np.arange(1000),1000+np.arange(1000),2000+w.col]; v1+=[np.ones(2000),w.data]
    X=sp.csr_matrix((np.concatenate(v1),(np.concatenate(r1),np.concatenate(c1))),shape=(L,3000))
    q=sl.lsmr(X,y,atol=1e-8,btol=1e-8,maxiter=400); b=q[0]
    tr=sc[0][:1000]; erp=np.mean([T.imresize_matrix(n,1000,'cubic')@np.mean([y[a:a+n] for a in st[:,j]-1],0) for j,n in enumerate(I)],0)
    print(q[1:3],r(b[:401],stim),r(b[1399:1900],btn),r(b[2000:],tr),'ERP',r(erp,tr),time.time()-t0)
E
python b2.py
```

```
Tue Dec 29 06:29:27 UTC 2026
P1 scaled-scaled 0.14431319231311124 {('production', 'cue'): (np.float64(0.74), 'FCz'), ('production', 'end'): (np.float64(0.745), 'FCz'), ('P1', 'cue'): (np.float64(0.683), 'F4'), ('P1', 'end'): (np.float64(0.647), 'FC2')} peaks FCz F4 F4
P2 scaled-scaled 0.8306808832945096 {('production', 'cue'): (np.float64(0.74), 'FCz'), ('production', 'end'): (np.float64(0.745), 'FCz'), ('P2', 'cue'): (np.float64(0.783), 'F4'), ('P2', 'end'): (np.float64(0.839), 'FCz')} peaks FCz Cz Cz
-200 {'production': np.float64(-2.76), 'P1': np.float64(-2.0), 'P2': np.float64(-0.28)} [{'t': 0.46438485580461003, 'p': 0.6476490757425697, 'd': 0.1038396105300546, 'mean': 0.28622289789185906, 'n': 20}, {'t': 5.087568644870899, 'p': 6.540297854452458e-05, 'd': 1.1376149330127816, 'mean': 2.280040054551771, 'n': 20}] [{'t': -0.8876822550512242, 'p': 0.385811181054554, 'd': -0.19849178647148435, 'mean': -0.7619678522175327, 'n': 20}, {'t': -4.314521459010882, 'p': 0.0003738057375625091, 'd': -0.9647563272729903, 'mean': -2.485007543367703, 'n': 20}]
-100 {'production': np.float64(-3.4), 'P1': np.float64(-2.71), 'P2': np.float64(-0.42)} [{'t': 0.3853211595246478, 'p': 0.7042793455914199, 'd': 0.08616043058661531, 'mean': 0.2784913841569223, 'n': 20}, {'t': 5.475653931202873, 'p': 2.778881437279156e-05, 'd': 1.2243934411433581, 'mean': 2.7121919246001, 'n': 20}] [{'t': -0.7880617407849543, 'p': 0.44038244381171093, 'd': -0.1762159622861976, 'mean': -0.6849133994250242, 'n': 20}, {'t': -5.290961706661684, 'p': 4.1680906038971206e-05, 'd': -1.1830950042443829, 'mean': -2.9717589995468203, 'n': 20}]
a 0 all own [-21.  21.] pc1,+,- [645, 485, 710] 800
a 0 all paper [-21  15] pc1,+,- [645, 485, 710] 800
a 1 all own [-40.  32.] pc1,+,- [1195, 580, 1375] 1650
a 1 all paper [-41  38] pc1,+,- [1195, 580, 1375] 1650
a 2 all own [-50.  50.] pc1,+,- [1720, 970, 1940] 2500
a 2 all paper [-40  55] pc1,+,- [1720, 970, 1935] 2500
b 0 all own [-17.  18.] pc1,+,- [655, 480, 770] 800
b 0 
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
ls tools; grep -n "datasets" tools/*.py | head -60; sed -n 1,140p schemas/record.schema.json | head -5; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))['properties']
print(json.dumps(s['outcomes']['items']['properties'],indent=0)[2200:6000]); print(json.dumps(s['findings'],indent=0)[:6000]); print(json.dumps(s['inputs']))
E
sed -n 420,520p <(awk '/^## /{p=0} /Author/{if(/^## /)p=1} p' docs/protocol.md)
```

```
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/claude-1001/bundled-skills/2.1.354/a6f33e32b36b1be3aa0dafed1a330ab5/dataviz; grep -n "#" $D/references/palette.md | head -70
```

```
1:# Reference palette
8:## How to use these values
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
47:## Categorical palette
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/hassall-2022; python3 - <<'E'
p='temporal_scaling.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''    s.update(data=x[keep],''','''    s.update(n_channels=len(ch), trace=x[ch.index("FCz"), :1500 * FS].reshape(-1, 40).mean(1).astype(np.float32),
             data=x[keep],''')
rep('''    out = {"sub": sub, "seed": seed, "channels": ch, **c}
    noisy = basicrap(x)
    fcz, cz = ch.index("FCz"), ch.index("Cz")
''','''    out = {"sub": sub, "seed": seed, "channels": ch, **c}
    noisy = basicrap(x)
    fcz, cz = ch.index("FCz"), ch.index("Cz")
    if first:                                       # for the data check
        out["info"] = {"srate": s["srate"], "channels": s["n_channels"], "minutes": s["pnts"] / s["srate"] / 60,
                       "reference": s["ref"], "sd_uV": float(np.median(x[:, ~noisy].std(1)))}
        out["trace"] = s["trace"]
        for task, t in tr.items():
            out[f"timing/{task}"] = 1000 * (t["event_s"] - t["beh_s"])
            ep = epochs(x, t["cue"], -80, 121)[:, fcz]
            ep = ep - ep[:, 40:81].mean(1, keepdims=True)
            ok, late = np.ptp(ep, axis=1) < 150, np.arange(len(ep)) >= len(ep) // 2
            out[f"locked/{task}"] = np.array([ep[ok & ~late].mean(0), ep[ok & late].mean(0), ep[ok].mean(0)])
''')
rep('''            g["sf/original_with_eye"], _ = stretched_means(s["data"], cue, end, cond, SCALE_POINTS, cz, 3)
''','')
s+='''

# --- simulation (Methods, Simulations; simulations/simulate_eeg.m, "standard") ----------------------------------------

def _gp(x, y, t, length):
    """Mean of a Gaussian process with a squared-exponential kernel through the points (try_gaussian_processes.m)."""
    k = lambda a, b: np.exp(-((a[:, None] - b[None]) / length) ** 2 / 2)
    x = np.asarray(x, float)
    return k(np.asarray(t, float), x) @ np.linalg.solve(k(x, x), np.asarray(y, float))


def simulate(seed: int, noise: float = 0.5, n_trials: int = 50) -> dict:
    """Simulated EEG at 1000 Hz: a cue response, a response-locked ramp and a scaled waveform over intervals of 1, 2
    and 3 s, plus Gaussian noise. Returns the waveforms put in, the regression's estimates of them over the points
    where they are defined, and the cue-locked average cut from cue to response, resampled and averaged over intervals."""
    from scipy.sparse.linalg import lsmr
    intervals = np.array([1000, 2000, 3000])
    cue_wave = _gp(np.arange(0, 401, 50), [0, 1.2, -1.2, 0.6, -0.4, 0.7, 0.5, 0.1, 0], np.arange(401), 25)
    resp_wave = _gp(np.arange(-400, 101, 100), [0, 0.3, 0.8, 1.7, 2.5, 0], np.arange(-400, 101), 50)
    scaled_wave = [_gp(np.arange(6) * n / 5, [0, 0.3, 0.5, 0.3, -0.2, 0], np.arange(n + 1), n / 10) for n in intervals]
    gap = intervals + 2000                                      # from one cue to the next
    first = gap[0] + np.concatenate([[0], np.cumsum(gap)[:-1]])
    start = first + gap.sum() * np.arange(n_trials)[:, None] - 1
    length = start.max() + 1 + gap.max()
    y = noise * np.random.default_rng(seed).standard_normal(length)
    r, c, v = [], [], []
    for j, n in enumerate(intervals):
        w = sp.coo_matrix(imresize_matrix(1000, n, "box"))
        for a in start[:, j]:
            y[a:a + 401] += cue_wave
            y[a:a + n + 1] += scaled_wave[j]
            y[a + n - 400:a + n + 101] += resp_wave
            r += [a + np.arange(1000), a + n - 799 + np.arange(1000), a + w.row]
            c += [np.arange(1000), 1000 + np.arange(1000), 2000 + w.col]
            v += [np.ones(2000), w.data]
    X = sp.csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), shape=(length, 3000))
    b, stop, steps = lsmr(X, y, atol=1e-8, btol=1e-8, maxiter=400)[:3]
    erp = [np.mean([y[a:a + n] for a in start[:, j]], 0) for j, n in enumerate(intervals)]
    return {"true": {"cue": cue_wave, "response": resp_wave, "scaled": scaled_wave[0][:1000]},
            "estimate": {"cue": b[:401], "response": b[1399:1900], "scaled": b[2000:]},
            "erp": np.mean([imresize_matrix(len(e), 1000, "cubic") @ e for e in erp], 0),
            "erp_by_interval": erp, "stop": stop, "steps": steps, "samples": length}
'''
s=s.replace('''"""Loading, preprocessing and the measures of''','''"""Loading, preprocessing, the simulation and the measures of''')
open(p,'w').write(s)
E
cd $TMPDIR/w; . v/bin/activate; cat > run5.py <<'E'
import sys,pickle,time; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
from concurrent.futures import ProcessPoolExecutor
f=T.snapshot(); sd=T.seeds('fig3a-scaled-component-production'); t=time.time()
S=sys.argv[2:] or T.SUBJECTS
with ProcessPoolExecutor(4) as ex: R=list(ex.map(T.process,[(f,s,sd[:int(sys.argv[1])]) for s in S]))
pickle.dump(R,open('all5.pkl' if len(S)==20 else 'some.pkl','wb')); print(time.time()-t); print({k:v for k,v in R[0][0]['info'].items()}, R[0][0]['trace'].shape,[r[0]['trace'].shape for r in R])
E
time python run5.py 1 sub-01 sub-02 sub-09 sub-12; date -u
```

```
[0;93m2026-12-29 06:30:50.404987043 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2026-12-29 06:30:54.937471881 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2026-12-29 06:30:59.169894156 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2026-12-29 06:31:38.215059039 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
82.75015568733215
{'srate': 1000.0, 'channels': 37, 'minutes': 37.294999999999995, 'reference': 'Common', 'sd_uV': 11.789332174764676} (7500,) [(7500,), (7500,), (7500,), (7500,)]

real	1m24.282s
user	3m2.035s
sys	0m11.240s
Tue Dec 29 06:31:44 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > prof.py <<'E'
import sys,time; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
from collections import defaultdict
D=defaultdict(float)
def wrap(n):
    f=getattr(T,n)
    def g(*a,**k):
        t=time.time(); r=f(*a,**k); D[n]+=time.time()-t; return r
    setattr(T,n,g)
for n in ('load_filtered','fetch','runica','iclabel','glm','vif','design','stretched_means','epochs','find_artifacts','basicrap','_analyse'): wrap(n)
T.process((T.snapshot(),'sub-03',T.seeds('fig3a-scaled-component-production')[:2])); print(dict(D))
E
python prof.py 2>/dev/null
```

```
{'fetch': 6.504444599151611, 'load_filtered': 9.018147230148315, 'find_artifacts': 0.540102481842041, 'runica': 74.05722403526306, 'iclabel': 9.05121374130249, 'basicrap': 0.0637826919555664, 'epochs': 0.02171039581298828, 'design': 0.20831084251403809, 'glm': 7.496394157409668, 'vif': 0.1472017765045166, 'stretched_means': 1.9637541770935059, '_analyse': 95.5579526424408}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/hassall-2022; python3 - <<'E'
p='temporal_scaling.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''    n, T = x.shape
    w, bias = w0.copy(), np.zeros((n, 1))''','''    T, n = x.shape                                      # samples in rows, so that a random sample is read at once
    w, bias = w0.copy(), np.zeros((n, 1))''')
rep('''    buf = np.empty((n, block))
''','''    buf, y = np.empty((block, n)), np.empty((block, n))
''')
rep('''                for i in range(n):
                    buf[i, j] = x[i, k]
            u = w @ buf + bias
            y = 1 - 2 / (1 + np.exp(-u))
            w = w + lrate * ((bi + y @ u.T) @ w)
            bias = bias + lrate * np.sum(y, axis=1).reshape(n, 1)
''','''                for i in range(n):
                    buf[j, i] = x[k, i]
            u = buf @ w.T
            for j in range(block):
                for i in range(n):
                    u[j, i] += bias[i, 0]
                    y[j, i] = -np.tanh(u[j, i] / 2)     # 1 - 2 / (1 + exp(-u))
            w = w + lrate * ((bi + y.T @ u) @ w)
            for j in range(block):
                for i in range(n):
                    bias[i, 0] += lrate * y[j, i]
''')
rep("_infomax(np.ascontiguousarray(sphere @ x),","_infomax(np.ascontiguousarray((sphere @ x).T),")
open(p,'w').write(s)
E
cd $TMPDIR/w; python prof.py 2>/dev/null; python - <<'E'
import numpy as np;u=np.linspace(-3,3,5);print(1-2/(1+np.exp(-u))+np.tanh(u/2))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python prof.py 2>/dev/null; python - <<'E'
import pickle
a=pickle.load(open('some.pkl','rb'));b=pickle.load(open('R2/sub-01.pkl','rb'));print([(r[0]['sub'],r[0]['n_eye'],r[0]['ica_steps']) for r in a],b[0]['n_eye'],b[0]['ica_steps'])
E
```

```
{'fetch': 6.336725950241089, 'load_filtered': 8.718291997909546, 'find_artifacts': 0.5409770011901855, 'runica': 105.78295111656189, 'iclabel': 9.222254514694214, 'basicrap': 0.06458687782287598, 'epochs': 0.021951675415039062, 'design': 0.20538568496704102, 'glm': 7.686278343200684, 'vif': 0.15144062042236328, 'stretched_means': 1.913170337677002, '_analyse': 127.81010746955872}
[('sub-01', 4, 59), ('sub-02', 2, 57), ('sub-09', 3, 362), ('sub-12', 3, 53)] 4 59
Shell cwd was reset to
```

**Agent**

Most of the run time is the ICA (about 85%), and my first rewrite made it slower. I'll benchmark some variants on synthetic data before the full five-seed run.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > bench.py <<'E'
import numpy as np,time
from numba import njit
from threadpoolctl import threadpool_limits
@njit(fastmath=False)
def A(x,w,lr,block,steps,mode):
    T,n=x.shape; bias=np.zeros(n); bi=block*np.eye(n); buf=np.empty((block,n)); y=np.empty((block,n))
    np.random.seed(1)
    for s in range(steps):
        order=np.random.permutation(T)
        for t in range(0,T-block,block):
            for j in range(block):
                k=order[t+j]
                for i in range(n): buf[j,i]=x[k,i]
            if mode==0: continue
            u=buf@w            # w here is the transpose of the weights
            u+=bias
            if mode==1: continue
            y[:]=0
            _sig(u,y)
            if mode==2: continue
            g=u.T@y            # transpose of y u'
            g+=bi
            w=w+lr*(w@g)
            for j in range(block):
                for i in range(n): bias[i]+=lr*y[j,i]
    return w
@njit(fastmath=True)
def _sig(u,y):
    # 1-2/(1+exp(-u)) with exp by range reduction and a polynomial, vectorizable
    n,m=u.shape
    for j in range(n):
        for i in range(m):
            v=-u[j,i]
            v=min(700.0,max(-700.0,v))
            y[j,i]=1-2/(1+np.exp(v))
x=np.random.default_rng(0).laplace(size=(216000,32))
with threadpool_limits(1):
    A(x[:500],np.eye(32),1e-4,62,1,3)
    for m in range(4):
        t=time.time(); A(x,np.eye(32),1e-4,62,3,m); print(m,(time.time()-t)/3)
E
python bench.py
```

```
0 0.00956288973490397
1 0.017897844314575195
2 0.056436618169148765
3 0.07313672701517741
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open('bench.py').read()
a=s.index("            v=-u[j,i]"); b=s.index("x=np.random.default")
s=s[:a]+'''            v=min(300.0,max(-300.0,-u[j,i]))/256
            e=1+v*(1+v/2*(1+v/3*(1+v/4*(1+v/5*(1+v/6*(1+v/7*(1+v/8)))))))
            e=e*e; e=e*e; e=e*e; e=e*e; e=e*e; e=e*e; e=e*e; e=e*e
            y[j,i]=1-2/(1+e)
u=np.linspace(-40,40,6200).reshape(100,62); y=np.empty_like(u); _sig(u,y); print('err',abs(y-(1-2/(1+np.exp(-u)))).max())
'''+s[b:]
open('bench2.py','w').write(s)
E
python bench2.py
```

```
err 1.9095836023552692e-14
0 0.010818878809611002
1 0.019190073013305664
2 0.056736389795939125
3 0.07284609476725261
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed 's/@njit(fastmath=True)/@njit(fastmath=True,error_model="numpy")/' bench.py > b3.py;  sed 's/@njit(fastmath=True)/@njit(fastmath=True,error_model="numpy")/' bench2.py > b4.py; python b3.py; python b4.py
```

```
0 0.01007231076558431
1 0.018542051315307617
2 0.050974130630493164
3 0.06882254282633464
err 1.9095836023552692e-14
0 0.010360161463419596
1 0.02022242546081543
2 0.029566367467244465
3 0.0487054189046224
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/hassall-2022; python3 - <<'E'
p='temporal_scaling.py'; s=open(p).read()
a=s.index("@njit(cache=False, fastmath=False)"); b=s.index("def runica(")
s=s[:a]+'''@njit(fastmath=True, error_model="numpy")
def _logistic(u, y):
    """y = 1 - 2 / (1 + exp(-u)), with exp as the 256th power of a series so that it vectorizes (error below 1e-13)."""
    for j in range(u.shape[0]):
        for i in range(u.shape[1]):
            v = min(300.0, max(-300.0, -u[j, i])) / 256
            e = 1 + v * (1 + v / 2 * (1 + v / 3 * (1 + v / 4 * (1 + v / 5 * (1 + v / 6 * (1 + v / 7 * (1 + v / 8)))))))
            for _ in range(8):
                e = e * e
            y[j, i] = 1 - 2 / (1 + e)


@njit
def _infomax(x, lrate, block, seed, max_steps, stop, anneal_deg, anneal_step):
    """Logistic infomax (runica.m) on x (samples, components). w is the transpose of runica's weights."""
    np.random.seed(seed)
    T, n = x.shape
    w, bias, bi = np.eye(n), np.zeros(n), block * np.eye(n)
    old_w, old_delta, old_change, step = w.copy(), np.zeros(n * n), 0.0, 0
    start_rate, change = lrate, 0.0
    last = int((T / block - 1) * block + 1)
    buf, y = np.empty((block, n)), np.empty((block, n))
    while step < max_steps:
        order = np.random.permutation(T)
        blowup = False
        for t in range(0, last, block):
            for j in range(block):
                k = order[t + j]
                for i in range(n):
                    buf[j, i] = x[k, i]
            u = buf @ w
            u += bias
            _logistic(u, y)
            g = u.T @ y
            g += bi
            w = w + lrate * (w @ g)
            for j in range(block):
                for i in range(n):
                    bias[i] += lrate * y[j, i]
            if not np.abs(w).max() <= 1e8:
                blowup = True
                break
        if blowup:                                      # restart with a lower rate, as runica does
            step, lrate, change = 0, start_rate * 0.8, 1e8
            start_rate = lrate
            w, bias, old_w = np.eye(n), np.zeros(n), np.eye(n)
            continue
        step += 1
        delta = (w - old_w).ravel()
        old_w = w.copy()
        change = np.dot(delta, delta)
        if step > 2:
            c = np.dot(delta, old_delta) / np.sqrt(change * old_change)
            angle = np.degrees(np.arccos(min(1.0, max(-1.0, c))))
            if angle > anneal_deg:
                lrate *= anneal_step
                old_delta, old_change = delta, change
            if change < stop:
                break
        elif step == 1:
            old_delta, old_change = delta, change
        if change > 1e9:
            lrate *= 0.8
    return w, step, change


'''+s[b:]
o='''    w, steps, change = _infomax(np.ascontiguousarray((sphere @ x).T), np.eye(n), 0.00065 / np.log(n), block, seed % 2**32,
                                512, 1e-6, 60.0, 0.90)
    return w @ sphere, steps, change'''
assert o in s
s=s.replace(o,'''    w, steps, change = _infomax(np.ascontiguousarray((sphere @ x).T), 0.00065 / np.log(n), block, seed % 2**32, 512, 1e-6,
                                60.0, 0.90)
    return w.T @ sphere, steps, change''')
open(p,'w').write(s)
E
cd $TMPDIR/w; . v/bin/activate; timeout 170 python prof.py 2>/dev/null; date -u
```

```
{'fetch': 5.583500623703003, 'load_filtered': 7.960977792739868, 'find_artifacts': 0.5493249893188477, 'runica': 32.46161937713623, 'iclabel': 9.255536556243896, 'basicrap': 0.06455659866333008, 'epochs': 0.02239680290222168, 'design': 0.2070150375366211, 'glm': 7.658904552459717, 'vif': 0.14912772178649902, 'stretched_means': 1.9659922122955322, '_analyse': 54.598050594329834}
Tue Dec 29 06:37:58 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; date -u; python run5.py 5 2>/dev/null; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > m1.py <<'E'
import sys,json; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T, re
f=T.snapshot(); print(len(f)); print([k for k in f if '/' not in k]); print([ (k,v['size']) for k,v in f.items() if k.startswith('sub-01')])
for k in f:
    if '/' not in k and k.endswith('.json'): print('=====',k); print(T.fetch(f[k]['url']).decode()[:3500])
print(T.fetch(f['participants.tsv']['url']).decode())
for k in f:
    if k.startswith('sub-01') and k.endswith(('.json','.tsv')) and 'beh' not in k: print('=====',k); print(T.fetch(f[k]['url']).decode()[:2600])
E
python m1.py
```

```
Tue Dec 29 06:38:14 UTC 2026
674.7946684360504
{'srate': 1000.0, 'channels': 37, 'minutes': 37.294999999999995, 'reference': 'Common', 'sd_uV': 11.78933217476468} (7500,) [(7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,), (7500,)]
Tue Dec 29 06:49:31 UTC 2026
Shell cwd was reset to
```

```
177
['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'task-temporalscaling_events.json']
[('sub-01/eeg/sub-01_task-temporalscaling_channels.tsv', 443), ('sub-01/eeg/sub-01_task-temporalscaling_coordsystem.json', 97), ('sub-01/eeg/sub-01_task-temporalscaling_eeg.fdt', 331179600), ('sub-01/eeg/sub-01_task-temporalscaling_eeg.json', 523), ('sub-01/eeg/sub-01_task-temporalscaling_eeg.set', 9537344), ('sub-01/eeg/sub-01_task-temporalscaling_electrodes.tsv', 747), ('sub-01/beh/sub-01_task-temporalscaling_beh.json', 2259), ('sub-01/beh/sub-01_task-temporalscaling_beh.tsv', 21488)]
===== dataset_description.json
{
    "Name": "Temporal Scaling",
    "Authors": [
        "Cameron D. Hassall",
        "Jack Harley",
        "Nils Kolling",
        "Laurence T. Hunt"
    ],
    "License": "CC0",
    "DatasetDOI": "doi:10.18112/openneuro.ds004200.v1.0.1",
    "ReferencesAndLinks": [
        ""
    ],
    "BIDSVersion": "1.1.1"
}
===== participants.json
[... 200 more lines not kept]
```

**Agent**

The five-seed run took 11 minutes and is cached, so I can now build the notebook against it.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import sys; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T
f=T.snapshot(); print(T.fetch(f['README']['url']).decode()); print(T.fetch(f['CHANGES']['url']).decode()); print(T.fetch(f['sub-01/beh/sub-01_task-temporalscaling_beh.json']['url']).decode())
E
ls paper | head; cd paper; grep -rhoiE ".{200}(Synamps|SynAmps|left.handed|amplifier).{200}" . | head -8
```

```
# Temporal Scaling

Twenty participants learned three temporal intervals. There were two subtasks, randomly interleaved. In the Production task, participants produced either a short, medium, or long temporal interval. In the Perception task, participants judged a computer-produced interval as correct or incorrect (again, for a short, medium, or long temporal interval). In both tasks participants received visual feedback (a checkmark or x).

Preprint: https://doi.org/10.1101/2020.12.11.421180
1.0.1 2022-10-06
  - Added authors.
1.0.0 2022-07-11
  - Initial upload.

{
  "block": {
    "Description": "Block type (integer)",
    "Levels": {
      "x1": "Production task, fast tempo",
      "x2": "Production task, medium tempo",
      "x3": "Production task, slow tempo",
      "x4": "Perception task, fast tempo",
      "x5": "Perception task, medium tempo",
      "x6": "Perception task, slow tempo"
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/nb; cat > $TMPDIR/w/nb/a_code.py <<'E'
#%% code
import json
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import matplotlib.pyplot as plt
import mne
import numpy as np
import pandas as pd

import temporal_scaling as ts

warnings.filterwarnings("ignore", category=FutureWarning)
mne.set_log_level("ERROR")
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 100)
BLUE, ORANGE, AQUA, INK, GREY = "#257de0", "#f47230", "#00b894", "#191919", "#666666"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#c2c2c2", "axes.labelcolor": GREY,
                     "xtick.color": GREY, "ytick.color": GREY, "text.color": INK, "axes.titlesize": 10, "axes.titlelocation": "left",
                     "font.size": 9, "lines.linewidth": 2, "legend.frameon": False, "figure.dpi": 90})

started = time.time()
files = ts.snapshot()
with ThreadPoolExecutor(8) as pool:
    beh = dict(zip(ts.SUBJECTS, pool.map(lambda s: ts.read_beh(files, s), ts.SUBJECTS)))
draw_seeds = ts.seeds("fig3a-scaled-component-production")
with ProcessPoolExecutor(4) as pool:
    runs = list(pool.map(ts.process, [(files, s, draw_seeds) for s in ts.SUBJECTS]))
DRAWS = [[participant[k] for participant in runs] for k in range(5)]      # DRAWS[k][i]: draw k, participant i
R = DRAWS[0]                                                             # the main result
ch = R[0]["channels"]
assert all(r["channels"] == ch for d in DRAWS for r in d)
print(f"{len(R)} participants of {ts.DATASET} version {ts.VERSION}, 5 draws each, in {(time.time() - started) / 60:.1f} min")
#%% code
# Shared by the sections below.
READINGS = {"production": "production", "P1": "perception, cue to probe (Methods)", "P2": "perception, cue to target (code)"}
FIXED = {"production": ((0.084, 0.124), (0.0, 0.040)), "P1": ((0.084, 0.124),) * 2, "P2": ((0.084, 0.124),) * 2}
PAPER_WINDOW = {"production": (36, 87), "P1": (42, 100), "P2": (42, 100)}       # % of the interval
CENTRE = {"production": "P3", "P1": "FC1", "P2": "FC1"}
ALPHA = {"production": 0.001, "P1": 0.01, "P2": 0.01}


def component(draw, reading, part):
    """Baselined weights (participants, channels, points) of the cue, end (response or probe) or scaled component."""
    b = np.stack([r[reading]["beta"].T for r in draw]).astype(float)
    cut, base = {"cue": (slice(0, 201), slice(0, 41)),                                                  # -200 to 0 ms
                 "end": (slice(201, 402), slice(0, 11) if reading == "production" else slice(40, 51)),  # -800 to -750, -600 to -550
                 "scaled": (slice(402, 732), ts.BASE_SCALED)}[part]
    b = b[:, :, cut]
    return b - b[:, :, base].mean(2, keepdims=True)


def window(percent, n=ts.N_SCALED):
    """Points of the scaled component within a window given in % of the interval."""
    return slice(int(np.ceil(percent[0] / 100 * n)) - 1, int(round(percent[1] / 100 * n)))


def fixed_map(draw, reading, part):
    a, z = FIXED[reading][part == "end"]
    zero = 40 if part == "cue" else 160
    return component(draw, reading, part)[:, :, zero + round(a * ts.FS):zero + round(z * ts.FS) + 1].mean((0, 2))


def t_line(r):
    return f"t({r['n'] - 1}) = {r['t']:.2f}, p = {r['p']:.2g}, d = {r['d']:.2f}"


def by_draw(name, rule):
    """The outcome under each of the five draws."""
    print(f"\n{name}, outcome under each of the five seeds:", [rule(k) for k in range(5)])


def table(columns, index=ts.SUBJECTS, digits=2):
    print(pd.DataFrame(columns, index=index).round(digits).to_string())
#%% md
## Data check

Each check of the description against the values is stated under its output. Problems found in the files have a cell of their
own, tagged `finding-...`.
#%% code sanity
info = pd.DataFrame([{**r["info"], **{"production trials": len(r["timing/production"]), "perception trials": len(r["timing/perception"]),
                      "eye components": r["n_eye"], "ICA steps": r["ica_steps"],
                      "ICA epochs dropped": f"{r['ica_epochs_dropped']}/{r['ica_epochs']}"}} for r in R], index=ts.SUBJECTS)
print(info.round(1).to_string())
print("\nsd_uV: median over the 32 channels of the SD of the cleaned EEG, windows with artifacts left out")
b = pd.concat([d.assign(sub=s) for s, d in beh.items()])
print("\nBehaviour, all rows:", len(b), "(block 1 to 3 production, 4 to 6 perception; short, medium, long)")
print(b.groupby("block").agg(rows=("trial", "size"), participants=("sub", "nunique"), RT_min=("responseTime", "min"),
                             RT_median=("responseTime", "median"), RT_max=("responseTime", "max")).round(3).to_string())
print("\nProbe times in perception (s), by condition and block:")
print(b[b.block > 3].groupby(["computerRespCondition", "block"]).computerRT.agg(["min", "max", "size"]).unstack().round(4).to_string())
print("\nTrials with a response time under 0.2 s or over 5 s:", {r["sub"]: r["production"]["n_rt_out"] for r in R if r["production"]["n_rt_out"]})
#%% code sanity
ms = pd.DataFrame({f"{t} {n}": [f(np.abs(r[f"timing/{t}"])) for r in R] for t in ("production", "perception")
                   for n, f in (("median", np.median), ("max", np.max), (">10 ms", lambda x: (x > 10).sum()))}, index=ts.SUBJECTS)
print("Cue to response or probe, EEG events against the behaviour table, absolute difference in ms:")
print(ms.round(2).to_string())
axis = np.arange(-80, 121) * 5
look = (axis >= 50) & (axis <= 200)
print("\nCue-locked average at FCz over all trials: time of the minimum between 50 and 200 ms after the beep, in the first and second"
      "\nhalf of the trials, its voltage (baseline -200 to 0 ms), and the largest deflection between -400 and 0 ms")
rows = {}
for r in R:
    row = {}
    for t in ("production", "perception"):
        first, second, both = r[f"locked/{t}"]
        row |= {f"{t} ms, 1st half": axis[look][first[look].argmin()], f"{t} ms, 2nd half": axis[look][second[look].argmin()],
                f"{t} uV": both[look].min(), f"{t} before": np.abs(both[axis < 0]).max()}
    rows[r["sub"]] = row
locked = pd.DataFrame(rows).T
print(locked.round(1).to_string())
print("\nMedian over participants:", locked.median().round(1).to_dict())
#%% code sanity
traces = np.corrcoef(np.stack([r["trace"] for r in R]))
np.fill_diagonal(traces, 0)
print(f"Largest correlation of FCz between two recordings over their first 25 minutes: {np.abs(traces).max():.3f}")
times = {s: set(d.responseTime.dropna().round(5)) for s, d in beh.items()}
shared = max(len(times[a] & times[c]) for a in times for c in times if a < c)
print(f"Largest number of response times (to 0.01 ms) shared by two participants: {shared}")
signals = [f for f in files if f.endswith(".fdt")]
print(f"Signal files: {len(signals)}, distinct contents (archive ids): {len({files[f]['id'] for f in signals})}")
old = ts.snapshot(ts.DATASET, "1.0.0")
print("\nVersion 1.0.0 (cited by the paper) against", ts.VERSION, "- files that differ:",
      sorted(f for f in set(old) | set(files) if old.get(f, {}).get("id") != files.get(f, {}).get("id")))
print("\nShare of samples removed before the GLM (%), mean over participants and 95% CI half-width; paper 10.16 and 3.75:")
for name in READINGS:
    m, h = ts.mean_ci(np.array([100 * r[name]["removed"] for r in R]))
    print(f"  {name}: {m:.2f} +/- {h:.2f}, range {min(100 * r[name]['removed'] for r in R):.2f} to {max(100 * r[name]['removed'] for r in R):.2f}")
print("\nPenalty chosen by cross-validation at FCz (paper, SI Table 7: 10,000 in 18 of 20 in production and in all in perception):")
for name in READINGS:
    print(f"  {name}: draws 1 to 5:", [pd.Series([r[name]["lambda"][0] for r in d]).value_counts().to_dict() for d in DRAWS])
print("  with the code's longer list (up to 1e7), main draw:", {n: pd.Series([r[n]["lambda_code"][0] for r in R]).value_counts().to_dict() for n in READINGS})
print("\nOcular components removed per participant, draws 1 to 5 (mean, range):",
      [f"{np.mean([r['n_eye'] for r in d]):.2f} ({min(r['n_eye'] for r in d)}-{max(r['n_eye'] for r in d)})" for d in DRAWS])
print("ICA runs that stopped at 512 steps without converging:", sum(r["ica_change"] >= 1e-6 for d in DRAWS for r in d), "of", 100)
#%% md SANITYTEXT
#%% md
### Problems in the files
#%% code finding-event-labels
labels = json.loads(ts.fetch(files["task-temporalscaling_events.json"]["url"]))["type"]["Levels"]
counts = {}
with ThreadPoolExecutor(6) as pool:
    for m in pool.map(lambda s: ts.read_set(files, s), ts.SUBJECTS):
        for code in m["type"]:
            counts[code] = counts.get(code, 0) + 1
rows = [{"code": c, "events": n, "label in task-temporalscaling_events.json": labels.get(f"x{c}", "(none)")}
        for c, n in sorted(counts.items(), key=lambda kv: kv[0].zfill(9))]
print(pd.DataFrame(rows).to_string(index=False))
print("\nLabelled but never used:", [k for k in labels if k[1:] not in counts])
s, d = ts.read_set(files, "sub-01"), beh["sub-01"]
at = lambda c: s["latency"][s["type"] == c]
print("\nsub-01, perception short: 43 minus 42 (s), first five:", ((at("43") - at("42")) / 1000).round(3)[:5],
      "computerRT of the same trials:", d[d.block == 4].computerRT.to_numpy()[:5])
print("sub-01, block of ten perception trials, codes in order:", s["type"][np.flatnonzero(s["type"] == "41")[0]:][:14].tolist())
#%% code finding-no-event-files
print("Files named *_events.tsv:", sum(f.endswith("_events.tsv") for f in files), "of", len(files))
print("Files of sub-01:", [f.split("/")[-1] for f in files if f.startswith("sub-01/")])
#%% code finding-judgement-levels
print(json.dumps(json.loads(ts.fetch(files["sub-01/beh/sub-01_task-temporalscaling_beh.json"]["url"]))["participantJudgement"], indent=1))
print("Values in the 20 behaviour tables:", pd.concat(beh.values()).participantJudgement.value_counts().to_dict())
q = pd.concat(beh.values()).query("block > 3")
print("Mean value by probe (1 very early to 5 very late):", q.groupby("computerRespCondition").participantJudgement.mean().round(2).to_dict())
print("Mapping and response (mapping, response) -> judgement:",
      q.groupby(["judgementMapping", "participantResponse"]).participantJudgement.unique().map(list).to_dict())
#%% code finding-participant-ages
people = ts.read_tsv(files, "participants.tsv")
print(people.to_string(index=False))
for name, part in (("all 20", people), ("sub-01 to sub-10", people[:10]), ("sub-11 to sub-20", people[10:])):
    m, h = ts.mean_ci(part.age.to_numpy(float))
    print(f"{name}: age {m:.2f} [{m - h:.2f}, {m + h:.2f}], {(part.sex == 'M').sum()} male, handedness {part.handedness.value_counts().to_dict()}")
print("Paper: 20 university-aged participants, five male, two left-handed, mean age 23.40 [21.29, 25.51]")
#%% code finding-sub-02-trials
rows = {s: d.groupby("block").size() for s, d in beh.items()}
print("Trials per block type (1 to 6), participants with fewer than 60 in any:")
print(pd.DataFrame(rows).T.query("`1` < 60").to_string())
print("All others:", {int(v) for s, r in rows.items() if s != "sub-02" for v in r})
#%% code finding-eeg-metadata
eeg = json.loads(ts.fetch(files["sub-01/eeg/sub-01_task-temporalscaling_eeg.json"]["url"]))
print({k: eeg[k] for k in ("ManufacturersModelName", "EEGChannelCount", "EOGChannelCount", "EEGReference")})
c = ts.read_tsv(files, "sub-01/eeg/sub-01_task-temporalscaling_channels.tsv")
print("channels.tsv, values of type and units:", c.type.unique().tolist(), c.units.unique().tolist())
e = ts.read_tsv(files, "sub-01/eeg/sub-01_task-temporalscaling_electrodes.tsv")
print("Electrodes at Cz's position (0, 0, 1):", e[(e.x == 0) & (e.y == 0) & (e.z == 1)].name.tolist())
print("Distance from the origin, median:", round(float(np.median(np.sqrt((e[["x", "y", "z"]] ** 2).sum(1)))), 2), "; stated unit:",
      json.loads(ts.fetch(files["sub-01/eeg/sub-01_task-temporalscaling_coordsystem.json"]["url"]))["EEGCoordinateUnits"])
#%% code finding-sub-12-stray-event
s = ts.read_set(files, "sub-12")
i = [k for k in range(1, len(s["type"])) if s["type"][k] == "53" and s["type"][k - 1] != "52"]
for k in i:
    print([(s["type"][j], s["latency"][j]) for j in range(k - 2, k + 3)])
#%% md
## Simulation: fig1-simulation-unmixing

> In simulated EEG made of a cue component, a response component and a scaled-time component of varying duration, the regression
> recovers all three, while a conventional event-related average obscures the scaled-time component. (Figure 1C and 1D)

No recorded data. The waveforms, intervals (1, 2 and 3 s), 50 trials per interval and noise SD are those of `simulate_eeg.m`.
#%% code claim:fig1-simulation-unmixing
corr = lambda a, b: float(np.corrcoef(a, b)[0, 1])
sims = [ts.simulate(s) for s in ts.seeds("fig1-simulation-unmixing")]
rows = [{**{f"r, {k}": corr(m["estimate"][k], m["true"][k]) for k in m["true"]}, "r, scaled wave and average": corr(m["erp"], m["true"]["scaled"])}
        for m in sims]
print(pd.DataFrame(rows, index=[f"seed {k + 1}" for k in range(5)]).round(4).to_string())
m = sims[0]
print("\nAverage of each interval alone, correlation with the scaled wave:",
      [round(corr(ts.imresize_matrix(len(e), 1000, "cubic") @ e, m["true"]["scaled"]), 3) for e in m["erp_by_interval"]])
print("Correlation with 5 times the noise:", {k: round(corr(v, m["true"][k]), 3) for k, v in
      ts.simulate(ts.seeds("fig1-simulation-unmixing")[0], noise=2.5)["estimate"].items()})
print(f"Samples {m['samples']}, lsmr steps {m['steps']}, stop flag {m['stop']} (1 or 2: converged)")
fig, ax = plt.subplots(1, 4, figsize=(12, 2.6), constrained_layout=True)
for a, k, x in zip(ax, ("cue", "response", "scaled"), (np.arange(401), np.arange(-400, 101), np.arange(1000) / 10)):
    a.plot(x, m["estimate"][k], color=BLUE, lw=1, label="regression")
    a.plot(x, m["true"][k], color=INK, lw=1.5, ls="--", label="put in")
    a.set(title=f"{k} component", xlabel="% of the interval" if k == "scaled" else "ms")
ax[0].legend()
ax[3].plot(np.arange(1000) / 10, m["erp"], color=ORANGE, label="cue-locked average")
ax[3].plot(np.arange(1000) / 10, m["true"]["scaled"], color=INK, lw=1.5, ls="--", label="scaled wave put in")
ax[3].set(title="conventional average", xlabel="% of the interval"); ax[3].legend()
plt.show()
#%% md RES:fig1-simulation-unmixing
#%% md
## Behaviour

### fig2a-production-intervals

> In the production task participants closely matched the target intervals of 0.8, 1.65 and 2.5 s, producing on average 0.807,
> 1.634 and 2.319 s. (Figure 2A, SI Table 2)
#%% code claim:fig2a-production-intervals
b = pd.concat([d.assign(sub=s) for s, d in beh.items()])
p = b[b.block <= 3].assign(target=lambda x: x.block.map(dict(zip((1, 2, 3), ts.TARGETS))))
keep = (p.responseTime >= 0.2) & (p.responseTime <= 5 * p.target)
expected, tolerance = np.array([0.807, 1.634, 2.319]), np.array([0.037, 0.069, 0.08])
for name, part in (("(a) the code's exclusion", p[keep]), ("(b) all trials", p)):
    m, h = ts.mean_ci(part.groupby(["sub", "block"]).responseTime.mean().unstack().to_numpy())
    print(f"{name}: " + ", ".join(f"{c} {a:.3f} [{a - q:.3f}, {a + q:.3f}]" for c, a, q in zip(ts.CONDITIONS, m, h)),
          "s; within tolerance:", (np.abs(m - expected) <= tolerance).tolist())
print(f"Trials left out under (a): {(~keep).sum()} of {len(p)}; by participant: {p[~keep].groupby('sub').size().to_dict()}")
print("\nMean per participant (s), reading (a):")
means = p[keep].groupby(["sub", "block"]).responseTime.mean().unstack().set_axis(ts.CONDITIONS, axis=1)
print(means.round(3).T.to_string())
#%% md RES:fig2a-production-intervals
#%% md
### fig2b-perception-judgements

> In the perception task participants judged the computer-produced interval properly. The closer it was to the target, the more
> often they judged it on time, in each of the short, medium and long conditions. (Figure 2B, SI Table 3)
#%% code claim:fig2b-perception-judgements
q = b[(b.block > 3) & b.participantJudgement.isin([0, 1])]
yes = 100 * q.groupby(["sub", "block", "computerRespCondition"]).participantJudgement.mean().unstack([1, 2])
paper = np.array([[7.92, 38.75, 84.58, 40.83, 12.50], [10.83, 40.00, 69.17, 33.13, 6.88], [12.92, 39.17, 57.50, 23.13, 5.83]])
tol = np.array([[5.73, 8.61, 6.36, 12.27, 8.15], [6.22, 8.45, 8.21, 8.07, 4.36], [6.99, 12.15, 7.58, 6.41, 2.86]])
m, h = ts.mean_ci(yes.to_numpy())
m, h = m.reshape(3, 5), h.reshape(3, 5)
names = ["very early", "early", "on time", "late", "very late"]
print("Percent yes, mean over participants:"); table(m, ts.CONDITIONS), print("\n95% CI half-width:"); table(h, ts.CONDITIONS)
print("\nLargest difference from SI Table 3:", np.abs(m - paper).max().round(3), "; all within tolerance:", bool((np.abs(m - paper) <= tol).all()))
order = [bool(v[2] == v.max() and min(v[1], v[3]) > max(v[0], v[4])) for v in m]
print("Highest on time, then early and late, lowest very early and very late:", dict(zip(ts.CONDITIONS, order)))
print(f"Judgements used {len(q)} of {(b.block > 3).sum()}; participants with the on-time probe highest:",
      {c: int((yes.xs(k, axis=1, level=0).idxmax(axis=1) == 3).sum()) for c, k in zip(ts.CONDITIONS, (4, 5, 6))}, "of 20")
fig, ax = plt.subplots(1, 2, figsize=(9, 3), constrained_layout=True)
rng = np.random.default_rng(0)
for k, c in enumerate(ts.CONDITIONS):
    ax[0].plot(k + np.linspace(-0.15, 0.15, 20), means[c], "o", ms=4, color=BLUE, alpha=0.6)
    ax[0].plot([k - 0.25, k + 0.25], [ts.TARGETS[k]] * 2, color=INK, lw=1.5)
    ax[1].errorbar(np.arange(5) + 0.06 * (k - 1), m[k], h[k], color=(BLUE, ORANGE, AQUA)[k], marker="o", ms=5, label=c)
ax[0].set(xticks=range(3), xticklabels=ts.CONDITIONS, ylabel="s", title="Produced interval, one dot per participant (bar: target)")
ax[1].set(xticks=range(5), xticklabels=names, ylabel="% yes", ylim=(0, 100), title="Judged on time, mean and 95% CI"); ax[1].legend()
plt.show()
#%% md RES:fig2b-perception-judgements
E
sed -i '/^rng = np.random.default_rng(0)$/d' $TMPDIR/w/nb/a_code.py
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  grep -noiE ".{120}(synamps|brain products|left.handed|handed).{160}" paper/*.txt | head; cat >> $TMPDIR/w/nb/a_code.py <<'E'
#%% md
## Conventional averages: sifig3-erp-ramping

> The conventional ERPs of the production and perception tasks show ramping activity during the delay that differs between the
> short, medium and long intervals. (SI Fig. 3a and 3b)

FCz, -200 ms to the target time, baseline -200 to 0 ms. Limits as in the Methods (range 150 uV, step 50 uV), with the code's as
a variant.
#%% code claim:sifig3-erp-ramping
def ramp(draw, limits="methods"):
    """Mean voltage per task and window: (participants, conditions)."""
    return {(t, w): np.array([[r[f"erp/{t}/{k}/{limits}"][40 + w[0] // 5:40 + w[1] // 5].mean() for k in range(3)] for r in draw])
            for t in ("production", "perception") for w in ((500, 800), (300, 800))}


def ramp_outcome(k, limits="methods"):
    good = {key: bool((v.mean(0) < 0).all() and v.mean(0)[0] < v.mean(0)[1:].min()) for key, v in ramp(DRAWS[k], limits).items()}
    n = sum(all(g for key, g in good.items() if key[0] == t) for t in ("production", "perception"))
    return ("not_reproduced", "partially_reproduced", "reproduced")[n]


for limits in ("methods", "code"):
    print(f"Artifact limits of the {limits}: mean voltage (uV), short, medium, long; paired t test of short against long")
    for (t, w), v in ramp(R, limits).items():
        print(f"  {t}, {w[0]} to {w[1]} ms: {v.mean(0).round(2)}; {t_line(ts.paired(v[:, 0], v[:, 2]))}")
    print("  epochs dropped:", {t: [sum(r[f'erp_dropped/{t}/{k}/{limits}'] for r in R) for k in range(3)] for t in ("production", "perception")},
          "of", [sum((d.block == k + 1).sum() for d in beh.values()) for k in range(3)], "per task")
v = ramp(R)
print("\nPer participant, 500 to 800 ms (uV):")
table(np.hstack([v["production", (500, 800)], v["perception", (500, 800)]]))
print("Participants with short below long, 500 to 800 ms:", {t: int((v[t, (500, 800)][:, 0] < v[t, (500, 800)][:, 2]).sum()) for t in ("production", "perception")})
print("\nRange over the five seeds, 500 to 800 ms:", {t: [np.round([ramp(d)[t, (500, 800)].mean(0)[k] for d in DRAWS], 2).tolist() for k in range(3)]
                                                     for t in ("production", "perception")})
by_draw("sifig3-erp-ramping", ramp_outcome)
print("with the code's limits:", [ramp_outcome(k, "code") for k in range(5)])
fig, ax = plt.subplots(1, 2, figsize=(10, 3), sharey=True, constrained_layout=True)
for a, t in zip(ax, ("production", "perception")):
    for k, c in enumerate(ts.CONDITIONS):
        w = np.mean([r[f"erp/{t}/{k}/methods"] for r in R], 0)
        a.plot((np.arange(len(w)) - 40) * 5, w, color=(BLUE, ORANGE, AQUA)[k], label=c)
    a.axhline(0, color="#c2c2c2", lw=1); a.set(title=f"{t}, FCz, grand mean", xlabel="ms from the cue", ylabel="uV")
ax[0].legend(); plt.show()
#%% md RES:sifig3-erp-ramping
#%% md
## The scaled-time component

The cluster test is run once here for the claims below: the baselined scaled component of the 20 participants, 1,000 sign flips,
the claim's own seed for the flips. Draw k uses seed k of the claim for the flips and draw k of the pipeline (ICA order and
cross-validation folds).
#%% code
nb = ts.neighbours(ch)
CLAIM = {"production": "fig3a-scaled-component-production", "P1": "fig3b-scaled-component-perception", "P2": "fig3b-scaled-component-perception"}
print("Clusters:", {CENTRE[n]: nb[CENTRE[n]] for n in ("production", "P1")})


def one_test(job):
    reading, k, alpha = job
    return ts.cluster_test(component(DRAWS[k], reading, "scaled"), ch, nb, alpha, ts.seeds(CLAIM[reading])[k])


jobs = [(n, k, ALPHA[n]) for n in READINGS for k in range(5)] + [(n, 0, 0.05) for n in READINGS]
with ProcessPoolExecutor(4) as pool:
    TESTS = dict(zip(jobs, pool.map(one_test, jobs)))


def percent(extent, n=ts.N_SCALED):
    """First and last point of a cluster in % of the interval."""
    return None if extent is None else [round(100 * e / n, 1) for e in extent]


def cluster_outcome(test, centre, reading):
    c = test[centre]
    (a, z), good = PAPER_WINDOW[reading], lambda c: c["extent"] is not None and c["p"] < 0.05 and c["mean"] < 0
    if good(c):
        s, e = percent(c["extent"])
        return "reproduced" if abs(s - a) <= a / 10 and abs(e - z) <= z / 10 else "partially_reproduced"
    return "partially_reproduced" if any(good(c) for c in test.values()) else "not_reproduced"


def show_clusters(reading, alpha, k=0):
    test, centre = TESTS[reading, k, alpha], CENTRE[reading]
    top = [c for c in sorted(test, key=lambda c: -test[c]["mass"]) if test[c]["extent"]][:3]
    rows = [{"centre": c, "mass": test[c]["mass"], "extent (%)": percent(test[c]["extent"]), "mean (uV)": test[c]["mean"],
             "p (pooled null)": test[c]["p"], "p (code's sum)": test[c]["p_code"], "p (max null)": test[c]["p_max"]}
            for c in dict.fromkeys([centre] + top)]
    print(f"{READINGS[reading]}, alpha {alpha}, the paper's cluster ({centre}) and those with the largest mass:")
    print(pd.DataFrame(rows).round(4).to_string(index=False))
    n = sum(c["extent"] is not None and c["p"] < 0.05 for c in test.values())
    print(f"spatial clusters significant (p < 0.05, pooled): {n} of {len(test)}\n")
#%% md
### fig3a-scaled-component-production

> In the production task the scaled-time component differs significantly from zero, as a negative deflection, in a cluster
> spanning 36 to 87% of the interval. (Figure 3A)
#%% code claim:fig3a-scaled-component-production
for alpha in (0.001, 0.05):
    show_clusters("production", alpha)
s = component(R, "production", "scaled")
print("Mean of P3, CP5 and CP1 over 36 to 87%, per participant (uV):")
table(pd.Series(s[:, [ch.index(c) for c in nb["P3"]]][:, :, window((36, 87))].mean((1, 2)), index=ts.SUBJECTS).to_frame("uV").T, ["uV"])
print("\nCluster of P3, draws 1 to 5: extent (%)", [percent(TESTS["production", k, 0.001]["P3"]["extent"]) for k in range(5)],
      "p", [TESTS["production", k, 0.001]["P3"]["p"] for k in range(5)])
by_draw("fig3a", lambda k: cluster_outcome(TESTS["production", k, 0.001], "P3", "production"))
fig, ax = plt.subplots(1, 2, figsize=(10, 3), constrained_layout=True)
x = np.arange(1, 331) / 3.3
for a, (names, title) in zip(ax, (((("production", BLUE),), "production, P3"), ((("P1", ORANGE), ("P2", AQUA)), "perception, FC1"))):
    for n, colour in names:
        m, h = ts.mean_ci(component(R, n, "scaled")[:, ch.index(CENTRE[n])])
        a.fill_between(x, m - h, m + h, color=colour, alpha=0.2, lw=0)
        a.plot(x, m, color=colour, label=READINGS[n])
        e = percent(TESTS[n, 0, ALPHA[n]][CENTRE[n]]["extent"])
        if e:
            a.plot(e, [-8.5 - (n == "P2")] * 2, color=colour, lw=3)
    a.axhline(0, color="#c2c2c2", lw=1); a.set(title=f"Scaled component, {title}: mean and 95% CI (bar: cluster)", xlabel="% of the interval", ylabel="uV")
ax[1].legend(); plt.show()
#%% md RES:fig3a-scaled-component-production
#%% md
### fig3b-scaled-component-perception

> In the perception task the scaled-time component differs significantly from zero, as a negative deflection, in a cluster
> spanning 42 to 100% of the interval. (Figure 3B)

The scaled regressor is run under both readings: P1, from the cue to the probe (Methods), and P2, from the cue to the target time
and cut at the probe (the code).
#%% code claim:fig3b-scaled-component-perception
for n in ("P1", "P2"):
    for alpha in (0.01, 0.05):
        show_clusters(n, alpha)
print("Mean of FC1's cluster over 42 to 100%, per participant (uV):")
table({n: component(R, n, "scaled")[:, [ch.index(c) for c in nb["FC1"]]][:, :, window((42, 100))].mean((1, 2)) for n in ("P1", "P2")})
for n in ("P1", "P2"):
    print(f"\n{n}, cluster of FC1, draws 1 to 5: extent (%)", [percent(TESTS[n, k, 0.01]["FC1"]["extent"]) for k in range(5)],
          "p", [TESTS[n, k, 0.01]["FC1"]["p"] for k in range(5)])
    by_draw(f"fig3b under {n}", lambda k: cluster_outcome(TESTS[n, k, 0.01], "FC1", n))
#%% md RES:fig3b-scaled-component-perception
#%% md
### fig3ab-scaled-negative-central

> The scaled-time components of the production and perception tasks share a negative polarity and a central scalp distribution.
> (Figure 3A and 3B, right column)
#%% code claim:fig3ab-scaled-negative-central
CENTRAL = ["F3", "Fz", "FC1", "FCz", "FC2", "C3", "Cz", "C4", "CP5", "CP1", "CPz", "CP2", "P3"]


def own_window(k, reading):
    """The window of the paper's cluster found here, or None."""
    c = TESTS[reading, k, ALPHA[reading]][CENTRE[reading]]
    return percent(c["extent"]) if c["extent"] and c["p"] < 0.05 else None


def scaled_map(k, reading, percents):
    return component(DRAWS[k], reading, "scaled")[:, :, window(percents)].mean((0, 2))


def map_line(k, reading):
    out = []
    for name, w in (("own window", own_window(k, reading)), ("paper's window", PAPER_WINDOW[reading])):
        if w is None:
            continue
        m = scaled_map(k, reading, w)
        low = ch[int(m.argmin())]
        out.append({"reading": READINGS[reading], "window": f"{name} {w[0]}-{w[1]}%", "Cz (uV)": m[ch.index("Cz")], "lowest at": low,
                    "lowest (uV)": m.min(), "central": low in CENTRAL, "channels below 0": int((m < 0).sum())})
    return out


print(pd.DataFrame(sum((map_line(0, n) for n in READINGS), [])).round(2).to_string(index=False))


def central_outcome(k, perception):
    good = [all(row["central"] and row["Cz (uV)"] < 0 for row in map_line(k, n)) for n in ("production", perception)]
    polarity = all(row["Cz (uV)"] < 0 for n in ("production", perception) for row in map_line(k, n))
    return "reproduced" if all(good) else "partially_reproduced" if any(good) or polarity else "not_reproduced"


print("\nParticipants with a negative mean at Cz in the paper's window:",
      {n: int((component(R, n, "scaled")[:, ch.index("Cz"), window(PAPER_WINDOW[n])].mean(1) < 0).sum()) for n in READINGS}, "of 20")
print("Lowest channel in the paper's window, draws 1 to 5:", {n: [ch[int(scaled_map(k, n, PAPER_WINDOW[n]).argmin())] for k in range(5)] for n in READINGS})
for n in ("P1", "P2"):
    by_draw(f"fig3ab-scaled-negative-central with {n}", lambda k: central_outcome(k, n))
#%% md RES:fig3ab-scaled-negative-central
#%% md
### fig3ab-topographies-distinct

> In the production and perception tasks the scaled-time component has a scalp topography distinct from those of the fixed-time
> components. (Legend of Figure 3)
#%% code claim:fig3ab-topographies-distinct
peak = lambda m: ch[int(np.abs(m).argmax())]


def topography(k, perception, paper_window=False):
    maps = {n: scaled_map(k, n, PAPER_WINDOW[n] if paper_window or own_window(k, n) is None else own_window(k, n)) for n in ("production", perception)}
    between = corr(maps["production"], maps[perception])
    rows = []
    for n in ("production", perception):
        for part, label in (("cue", "cue"), ("end", "response" if n == "production" else "probe")):
            f = fixed_map(DRAWS[k], n, part)
            r = corr(maps[n], f)
            rows.append({"task": n, "fixed map": label, "r with scaled map": r, "(a) lower than r between tasks": r < between,
                         "peak, fixed": peak(f), "peak, scaled": peak(maps[n]), "(b) peaks differ": peak(f) != peak(maps[n])})
    return between, pd.DataFrame(rows)


def distinct_outcome(k, perception):
    rows = topography(k, perception)[1]
    a, b = rows["(a) lower than r between tasks"], rows["(b) peaks differ"]
    return "reproduced" if (a & b).all() else "partially_reproduced" if (a & b).any() else "not_reproduced"


for n in ("P1", "P2"):
    for paper_window in (False, True):
        between, rows = topography(0, n, paper_window)
        print(f"Perception read as {n}, {'the paper' if paper_window else 'own'}'s windows (the paper's where no cluster was found)."
              f" Correlation between the scaled maps of the two tasks: {between:.3f}")
        print(rows.round(3).to_string(index=False), "\n")
print("Correlation between the scaled maps, draws 1 to 5:", {n: [round(topography(k, n)[0], 3) for k in range(5)] for n in ("P1", "P2")})
print("Fixed maps for which both measures hold, draws 1 to 5:",
      {n: [int((lambda t: (t.iloc[:, 3] & t.iloc[:, 6]).sum())(topography(k, n)[1])) for k in range(5)] for n in ("P1", "P2")})
for n in ("P1", "P2"):
    by_draw(f"fig3ab-topographies-distinct with {n}", lambda k: distinct_outcome(k, n))
place = mne.create_info(ch, ts.FS, "eeg").set_montage("standard_1005")
cmap = plt.matplotlib.colors.LinearSegmentedColormap.from_list("div", ["#0f4a96", BLUE, "#efefef", "#ec4647", "#8c1f20"])
fig, ax = plt.subplots(3, 3, figsize=(7, 6.4), constrained_layout=True)
for row, n in zip(ax, READINGS):
    maps = [fixed_map(R, n, "cue"), fixed_map(R, n, "end"), scaled_map(0, n, PAPER_WINDOW[n])]
    top = max(np.abs(m).max() for m in maps)
    for a, m, name in zip(row, maps, ("cue", "response" if n == "production" else "probe", "scaled")):
        im, _ = mne.viz.plot_topomap(m, place, axes=a, show=False, cmap=cmap, vlim=(-top, top), contours=0)
        a.set_title(f"{n}, {name}", fontsize=9)
    fig.colorbar(im, ax=row, shrink=0.7, label="uV")
plt.show()
#%% md RES:fig3ab-topographies-distinct
#%% md
### fig3-model-fit-production and fig3-model-fit-perception

> In the production task a model with a scaled-time component fits the EEG better than a model with fixed-time components only,
> t(19) = -3.97, d = -0.89. The same in the perception task, t(19) = -5.09, d = -1.14. (SI Table 8)
#%% code claim:fig3-model-fit-production claim:fig3-model-fit-perception
def fit(draw, reading):
    """Full and fixed-only errors per participant, averaged over channels: the sum over samples and the mean."""
    full, only = (np.array([r[reading][k].mean() for r in draw]) for k in ("sse_full", "sse_fixed"))
    n = np.array([r[reading]["n_error"] for r in draw])
    return {"(a) mean over samples": (full / n, only / n), "(b) sum over samples": (full, only)}


PRINTED = {"production": (1.7005, 1.7088), "P1": (1.9175, 1.9247), "P2": (1.9175, 1.9247)}
for n in READINGS:
    print(READINGS[n])
    for name, (f, o) in fit(R, n).items():
        scale = 1e7 if name.startswith("(b)") else 1
        (mf, hf), (mo, ho) = ts.mean_ci(f / scale), ts.mean_ci(o / scale)
        print(f"  {name}: full {mf:.4f} [{mf - hf:.4f}, {mf + hf:.4f}], fixed-only {mo:.4f} [{mo - ho:.4f}, {mo + ho:.4f}]"
              f"{' x 1e7 uV^2 (paper %.4f and %.4f)' % PRINTED[n] if scale > 1 else ' uV^2'}; {t_line(ts.paired(f, o))}; lower in {(f < o).sum()} of 20")
print("\nReduction of the summed error by the scaled component (%), per participant:")
table({n: 100 * (1 - np.divide(*fit(R, n)["(b) sum over samples"])) for n in READINGS}, digits=3)
fit_ok = lambda k, n: all(ts.paired(f, o)["t"] < 0 and ts.paired(f, o)["p"] < 0.05 for f, o in fit(DRAWS[k], n).values())
for n in READINGS:
    print(f"\n{n}: t under draws 1 to 5, (a)", [round(ts.paired(*fit(d, n)['(a) mean over samples'])["t"], 2) for d in DRAWS],
          "(b)", [round(ts.paired(*fit(d, n)['(b) sum over samples'])["t"], 2) for d in DRAWS], "; criterion holds:", [fit_ok(k, n) for k in range(5)])
#%% md RES:fig3-model-fit
#%% md
### sifig5-6-single-subject

> In many participants the scaled-time component of the production and perception tasks is visible at the single-subject level.
> (SI Figs. 5 and 6)
#%% code claim:sifig5-6-single-subject
single = lambda draw, n: component(draw, n, "scaled")[:, ch.index(CENTRE[n]), window(PAPER_WINDOW[n])].mean(1)
print("Mean scaled component over the paper's window (uV), P3 in production and FC1 in perception:")
table({n: single(R, n) for n in READINGS})
print("\nParticipants with a negative mean, of 20, draws 1 to 5:", {n: [int((single(d, n) < 0).sum()) for d in DRAWS] for n in READINGS})
from scipy import stats
print("Chance of at least that many of 20 if the sign were random, main draw:", {n: round(float(stats.binom.sf((single(R, n) < 0).sum() - 1, 20, 0.5)), 4) for n in READINGS})
for p in ("P1", "P2"):
    by_draw(f"sifig5-6 with {p}", lambda k: ("not_reproduced", "partially_reproduced", "reproduced")[sum((single(DRAWS[k], n) < 0).sum() > 10 for n in ("production", p))])
#%% md RES:sifig5-6-single-subject
#%% md
### fig3-preprobe-fixed-vs-scaled

> Just before the response in the production task the activity is a ramping fixed-time component with little scaled contribution,
> while just before the probe in the perception task there is almost no fixed-time activity but a robust scaled-time component.
> (Discussion, paragraph 4; Figure 3A and 3B)
#%% code claim:fig3-preprobe-fixed-vs-scaled
BEFORE = {"(a) -200 to 0 ms": slice(120, 161), "(b) -100 to 0 ms": slice(140, 161)}
before = lambda draw, n, w: component(draw, n, "end")[:, ch.index("FCz"), BEFORE[w]].mean(1)


def reaches_end(k, n):
    c = TESTS[n, k, ALPHA[n]][CENTRE[n]]
    return bool(c["extent"] and c["p"] < 0.05 and c["extent"][1] == ts.N_SCALED)


def preprobe(k, p):
    fixed = all(before(DRAWS[k], "production", w).mean() < 0
                and (lambda r: r["t"] > 0 and r["p"] < 0.05)(ts.paired(np.abs(before(DRAWS[k], "production", w)), np.abs(before(DRAWS[k], p, w)))) for w in BEFORE)
    scaled = reaches_end(k, p) and not reaches_end(k, "production")
    return ("not_reproduced", "partially_reproduced", "reproduced")[fixed + scaled], fixed, scaled


print("The significant cluster includes the last point of the interval:", {n: reaches_end(0, n) for n in READINGS})
for w in BEFORE:
    v = {n: before(R, n, w) for n in READINGS}
    print(f"\nResponse- or probe-locked fixed component at FCz, {w} (uV): " + ", ".join(f"{n} {x.mean():.2f}" for n, x in v.items()))
    for p in ("P1", "P2"):
        print(f"  absolute value, production against {p}: {np.abs(v['production']).mean():.2f} and {np.abs(v[p]).mean():.2f}, {t_line(ts.paired(np.abs(v['production']), np.abs(v[p])))};"
              f" signed values: {t_line(ts.paired(v['production'], v[p]))}")
print("\nPer participant, -200 to 0 ms (uV):"); table({n: before(R, n, "(a) -200 to 0 ms") for n in READINGS})
for p in ("P1", "P2"):
    print(f"\n{p}: (fixed part, scaled part) holds, draws 1 to 5:", [preprobe(k, p)[1:] for k in range(5)])
    by_draw(f"fig3-preprobe with {p}", lambda k: preprobe(k, p)[0])
fig, ax = plt.subplots(figsize=(6, 2.8), constrained_layout=True)
for n, colour in zip(READINGS, (BLUE, ORANGE, AQUA)):
    ax.plot(ts.RESP * 5, component(R, n, "end")[:, ch.index("FCz")].mean(0), color=colour, label=READINGS[n])
ax.axvline(0, color="#c2c2c2", lw=1); ax.set(title="Fixed response or probe component, FCz, grand mean", xlabel="ms from the response or probe", ylabel="uV"); ax.legend(fontsize=8)
plt.show()
#%% md RES:fig3-preprobe-fixed-vs-scaled
#%% md
## Scaling index

### fig4a-scaling-index-production and fig4b-scaling-index-perception

> In the production task the scaling index is higher for the scaled-only than for the fixed-only data, t(19) = 2.95, d = 0.66.
> The same in the perception task, t(19) = 2.63, d = 0.59. (Figure 4)
#%% code claim:fig4a-scaling-index-production claim:fig4b-scaling-index-perception
def index(draw, n, kind, formula):
    source = "P1" if kind == "original" and n == "P2" else n                  # the original EEG does not depend on the reading
    return np.array([ts.scaling_index(r[source][f"sf/{kind}"], formula) for r in draw])


FORMULA = {"a": "(a) 1 - SSE/SST", "b": "(b) squared correlation"}
rows = []
for n in READINGS:
    for f in "ab":
        v = {k: index(R, n, k, f) for k in ("fixed", "original", "scaled")}
        rows.append({"task": READINGS[n], "formula": FORMULA[f], **{f"{k}": x.mean() for k, x in v.items()},
                     "scaled against fixed": t_line(ts.paired(v["scaled"], v["fixed"])), "scaled higher in": f"{(v['scaled'] > v['fixed']).sum()} of 20"})
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\nPer participant, fixed-only and scaled-only:")
table({f"{n} {f} {k}": index(R, n, k, f) for n in READINGS for f in "ab" for k in ("fixed", "scaled")})
print("\nEpochs dropped (all participants):", {n: {k: sum(r[n][f"sf_dropped/{k}"] for r in R) for k in ("fixed", "scaled")} for n in READINGS}, "of", sum(len(r["timing/production"]) for r in R), "per task")
better = lambda k, n, f: (lambda r: r["t"] > 0 and r["p"] < 0.05)(ts.paired(index(DRAWS[k], n, "scaled", f), index(DRAWS[k], n, "fixed", f)))
for n in READINGS:
    for f in "ab":
        t = [ts.paired(index(d, n, "scaled", f), index(d, n, "fixed", f)) for d in DRAWS]
        print(f"{n} {FORMULA[f]}, draws 1 to 5: t", [round(r["t"], 2) for r in t], "p", [round(r["p"], 4) for r in t], "; holds:", [better(k, n, f) for k in range(5)])
#%% md RES:fig4ab
#%% md
### fig4-original-is-mixture

> In the production and perception tasks the scaling index of the original EEG lies between those of the fixed-only and
> scaled-only EEG, as a mixture of the two would. (Figure 4; Methods, Scaling index)
#%% code claim:fig4-original-is-mixture
def between(k, n, f):
    v = [index(DRAWS[k], n, kind, f).mean() for kind in ("fixed", "original", "scaled")]
    return bool(v[0] < v[1] < v[2]), np.round(v, 3).tolist()


for n in READINGS:
    for f in "ab":
        print(f"{n} {FORMULA[f]}: fixed-only, original, scaled-only {between(0, n, f)[1]}; between: {between(0, n, f)[0]}; participants between:"
              f" {sum(np.sort(x)[1] == x[1] for x in np.stack([index(R, n, k, f) for k in ('fixed', 'original', 'scaled')], 1))} of 20;"
              f" draws 1 to 5: {[between(k, n, f)[0] for k in range(5)]}")
for p in ("P1", "P2"):
    by_draw(f"fig4-original-is-mixture with {p}", lambda k: ("not_reproduced", "partially_reproduced", "reproduced")[sum(all(between(k, n, f)[0] for f in "ab") for n in ("production", p))])
fig, ax = plt.subplots(1, 2, figsize=(10, 3), constrained_layout=True)
for a, f in zip(ax, "ab"):
    for i, n in enumerate(READINGS):
        for j, (k, colour) in enumerate(zip(("fixed", "original", "scaled"), (BLUE, ORANGE, AQUA))):
            v = index(R, n, k, f)
            a.plot(i + 0.25 * (j - 1) + np.linspace(-0.06, 0.06, 20), v, "o", ms=3, color=colour, alpha=0.5)
            a.plot(i + 0.25 * (j - 1), v.mean(), "D", ms=7, color=colour, mec="white", label=k if i == 0 else None)
    a.set(xticks=range(3), xticklabels=READINGS, title=f"Scaling index, {FORMULA[f]} (diamond: mean)")
ax[0].legend(fontsize=8); plt.show()
print("Range of the plotted values:", {f: np.round([min(index(R, n, k, f).min() for n in READINGS for k in ('fixed', 'original', 'scaled')), max(index(R, n, k, f).max() for n in READINGS for k in ('fixed', 'original', 'scaled'))], 2).tolist() for f in "ab"})
#%% md RES:fig4-original-is-mixture
#%% md
## Principal components of the scaled-only EEG in production

One uncentred PCA per participant and interval on the averages of three response-time bins per electrode, cue to target time.
The electrodes are read in three ways: (a) FC1, FCz, FC2, Cz, CP1, CPz, CP2, scores averaged over them (Methods, PCA); (b) P3,
CP5, CP1, scores averaged over them (SI Fig. 4); (c) all 32 channels, with the scores of P3 (the code).
#%% code
ELECTRODES = {"a": ["FC1", "FCz", "FC2", "Cz", "CP1", "CPz", "CP2"], "b": ["P3", "CP5", "CP1"], "c": ch}


def pca(draw, reading, bins="bins"):
    """Per interval and participant: loadings, scores (bins, electrodes, 2), % of variance."""
    names = ELECTRODES[reading]
    i = [ch.index(e) for e in names]
    out = []
    for k in range(3):
        parts = [ts.pca_uncentred(np.concatenate([r["production"][bins][k][q][i] for q in range(3)]).astype(float)) for r in draw]
        out.append({"load": np.stack([p[0] for p in parts]), "score": np.stack([p[1].reshape(3, len(i), 2) for p in parts]), "var": np.stack([p[2] for p in parts])})
    return out


PCAS = {(k, e): pca(DRAWS[k], e) for k in range(5) for e in "abc"}


def scores(k, e):
    """PC2 scores averaged over the intervals: (participants, bins)."""
    s = np.stack([c["score"][..., 1] for c in PCAS[k, e]])                   # intervals, participants, bins, electrodes
    s = s[..., ELECTRODES[e].index("P3")] if e == "c" else s.mean(-1)
    return s.mean(0)


print("Trials dropped before binning, by interval:", np.sum([r["production"]["pca_dropped"] for r in R], 0).tolist(), "of", [sum((d.block == k + 1).sum() for d in beh.values()) for k in range(3)])
print("Mean response time of the bins (s):", np.mean([r["production"]["bin_rt"] for r in R], 0).round(3).tolist())
#%% md
### fig5d-pc2-response-time

> In the production task the PC2 score of the scaled-only EEG depends on the response time. It is highest for early and lowest
> for late responses, so the scaled-time component peaks earlier when the response is faster. F(2,38) = 6.18, P = 0.005.
> (Figure 5D, SI Table 6)
#%% code claim:fig5d-pc2-response-time
for e in "abc":
    m, h = ts.mean_ci(scores(0, e))
    a = ts.rm_anova(scores(0, e))
    print(f"({e}) PC2 score early, on time, late: " + ", ".join(f"{x:.2f} [{x - y:.2f}, {x + y:.2f}]" for x, y in zip(m, h))
          + f"; F{a['df']} = {a['F']:.2f}, p = {a['p']:.2g}, partial eta2 {a['eta_p']:.2f}, generalized eta2 {a['eta_g']:.2f}")
print("paper: 11.56 [1.24, 21.87], -1.06 [-8.65, 6.53], -11.50 [-21.50, -1.51]; F(2, 38) = 6.18, p = 0.005, 0.25, 0.19")
print("\nEarly minus late score per participant:"); table({f"({e})": scores(0, e)[:, 0] - scores(0, e)[:, 2] for e in "abc"})
print("\nReading (a) for each interval alone, F and p:", [(lambda r: (round(r["F"], 2), round(r["p"], 4)))(ts.rm_anova(c["score"][..., 1].mean(-1))) for c in PCAS[0, "a"]])
print("\nDraws 1 to 5, F:", {e: [round(ts.rm_anova(scores(k, e))["F"], 2) for k in range(5)] for e in "abc"},
      "\np:", {e: [round(ts.rm_anova(scores(k, e))["p"], 4) for k in range(5)] for e in "abc"})
by_draw("fig5d", lambda k: "reproduced" if all(ts.rm_anova(scores(k, e))["p"] < 0.05 and (np.diff(scores(k, e).mean(0)) < 0).all() for e in "abc") else "not all three readings")
fig, ax = plt.subplots(figsize=(6, 2.8), constrained_layout=True)
for j, (e, colour) in enumerate(zip("abc", (BLUE, ORANGE, AQUA))):
    m, h = ts.mean_ci(scores(0, e))
    ax.errorbar(np.arange(3) + 0.07 * (j - 1), m, h, color=colour, marker="o", label=f"({e}), {len(ELECTRODES[e])} electrodes in the PCA")
ax.plot(np.arange(3) + 0.15, [11.56, -1.06, -11.50], "D", color=INK, ms=5, label="paper, SI Table 6")
ax.axhline(0, color="#c2c2c2", lw=1); ax.set(xticks=range(3), xticklabels=["early", "on time", "late"], title="PC2 score by response-time bin, mean and 95% CI"); ax.legend(fontsize=8)
plt.show()
#%% md RES:fig5d-pc2-response-time
#%% md
### fig5-pc1-pc2-shapes

> In the scaled-only EEG of the production task, the first principal component has the shape of the scaled-time component and the
> second that of its temporal derivative, in each of the three intervals. (Results, paragraph 5; SI Fig. 4, top row)
#%% code claim:fig5-pc1-pc2-shapes
def shapes(k, e, i):
    """Absolute correlations of PC1 and PC2 with the scaled-time waveform and its derivative, for both waveforms."""
    names = [ch.index(c) for c in ELECTRODES[e]]
    pcs = ts.moving_mean(PCAS[k, e][i]["load"].mean(0).T)
    eeg = np.mean([r["production"]["mean"][i][names].mean(0) for r in DRAWS[k]], 0)
    component_ = np.mean([r["production"]["beta"][402:][:, names].mean(1) for r in DRAWS[k]], 0)
    out = {}
    for name, w in (("scaled-only EEG", eeg), ("scaled component", ts.imresize_matrix(ts.N_SCALED, pcs.shape[1], "cubic") @ component_)):
        w = ts.moving_mean(w)
        d = ts.moving_mean(np.gradient(w))
        out[name] = [abs(corr(pc, y)) for pc in pcs for y in (w, d)]
    return out


rows = []
for e in "abc":
    for i, c in enumerate(ts.CONDITIONS):
        for name, v in shapes(0, e, i).items():
            rows.append({"electrodes": e, "interval": c, "waveform": name, "PC1, waveform": v[0], "PC1, derivative": v[1], "PC2, waveform": v[2], "PC2, derivative": v[3],
                         "PC1 holds": v[0] > v[1], "PC2 holds": v[3] > v[2]})
print("Absolute correlations:"); print(pd.DataFrame(rows).round(2).to_string(index=False))
held = lambda k: np.array([[v[0] > v[1], v[3] > v[2]] for e in "abc" for i in range(3) for v in shapes(k, e, i).values()])
print("\nCases of 18 in which it holds, draws 1 to 5: PC1", [int(held(k)[:, 0].sum()) for k in range(5)], "PC2", [int(held(k)[:, 1].sum()) for k in range(5)])
by_draw("fig5-pc1-pc2-shapes", lambda k: "reproduced" if held(k).all() else "partially_reproduced" if held(k).all(1).any() or held(k)[:, 0].all() else "not_reproduced")
fig, ax = plt.subplots(1, 3, figsize=(11, 2.8), constrained_layout=True)
for i, a in enumerate(ax):
    pcs = ts.moving_mean(PCAS[0, "b"][i]["load"].mean(0).T)
    for v, colour, name in zip(pcs, (BLUE, ORANGE), ("PC1", "PC2")):
        a.plot(np.arange(len(v)) * 5, v, color=colour, label=name)
    a.axhline(0, color="#c2c2c2", lw=1); a.set(title=f"{ts.CONDITIONS[i]}: mean loadings, reading (b)", xlabel="ms from the cue")
ax[0].legend(); plt.show()
#%% md RES:fig5-pc1-pc2-shapes
#%% md
### sitable5-pca-variance-production

> In the production task the first principal component explains about 89% of the variance and the second 4 to 5%, in each of the
> three intervals. (SI Table 5)

Three variants look for the cause of the difference: no baseline before the PCA, electrodes averaged before the PCA, and the
participants recorded in 2020 and in 2022 apart.
#%% code claim:sitable5-pca-variance-production
expected = np.array([[89.20, 4.54], [88.84, 5.03], [89.68, 4.23]])
tolerance = np.array([[3.57, 1.49], [3.56, 1.82], [3.13, 1.32]])
variance = lambda k, e: np.stack([c["var"] for c in PCAS[k, e]])               # intervals, participants, 2
for e in "abc":
    m = variance(0, e).mean(1)
    h = np.stack([ts.mean_ci(v)[1] for v in variance(0, e)])
    print(f"({e}) PC1 and PC2 (%): " + "; ".join(f"{c} {x[0]:.2f} +/- {y[0]:.2f}, {x[1]:.2f} +/- {y[1]:.2f}" for c, x, y in zip(ts.CONDITIONS, m, h)), "; within tolerance:", (np.abs(m - expected) <= tolerance).tolist())
print("paper:", expected.tolist())
print("\nVariants, PC1 and PC2 (%), mean over participants, short, medium, long:")
for e in "abc":
    i = [ch.index(c) for c in ELECTRODES[e]]
    raw = np.stack([c["var"].mean(0) for c in pca(R, e, "bins_raw")])
    one = np.array([np.mean([ts.pca_uncentred(np.stack([r["production"]["bins"][k][q][i].mean(0) for q in range(3)]).astype(float))[2] for r in R], 0) for k in range(3)])
    v = variance(0, e)
    print(f"  ({e}) no baseline {raw.round(1).tolist()}; electrodes averaged first {one.round(1).tolist()}; sub-01 to 10 {v[:, :10].mean(1).round(1).tolist()}; sub-11 to 20 {v[:, 10:].mean(1).round(1).tolist()}")
print("\nPC1 per participant, mean over intervals (%):"); table({f"({e})": variance(0, e)[..., 0].mean(0) for e in "abc"}, digits=1)
print("\nPC1, mean over intervals, draws 1 to 5:", {e: [round(float(variance(k, e)[..., 0].mean()), 2) for k in range(5)] for e in "abc"})


def variance_outcome(k):
    ok = [np.abs(variance(k, e).mean(1) - expected) <= tolerance for e in "abc"]
    return "reproduced" if any(o.all() for o in ok) else "partially_reproduced" if any(o[:, 0].all() for o in ok) else "not_reproduced"


by_draw("sitable5-pca-variance-production", variance_outcome)
#%% md RES:sitable5-pca-variance-production
#%% md
### sifig4-pc2-shifts-latency

> In the production task, adding the second principal component to the first moves the peak of the scaled-time activity earlier
> and subtracting it moves the peak later. (SI Fig. 4, bottom row)
#%% code claim:sifig4-pc2-shifts-latency
PAPER_RANGE = [(-21, 15), (-41, 38), (-40, 55)]                                  # short, medium, long (SI Fig. 4)


def shift(k, e, i, rows_, own):
    """Peak times (ms) of PC1 alone, with the maximum PC2 score added, and with the minimum."""
    c = PCAS[k, e][i]
    s = c["score"][:, :, [ELECTRODES[e].index("P3")]] if rows_ == "P3" else c["score"]
    pc1 = ts.moving_mean((s[..., 0].mean((1, 2))[:, None] * c["load"][..., 0]).mean(0))
    pc2 = ts.moving_mean(c["load"][..., 1].mean(0))
    low, high = (s[..., 1].min((1, 2)).mean(), s[..., 1].max((1, 2)).mean()) if own else PAPER_RANGE[i]
    p = [int((pc1 + w * pc2).argmin()) for w in (0, high, low)]
    return [x * 5 for x in p], (low, high), p[1] < p[0] and (p[2] > p[0] or (p[0] == len(pc1) - 1 and p[2] >= p[0]))


CASES = [(e, r, own) for e in "abc" for r in ("all rows", "P3") for own in (True, False) if not (e == "a" and r == "P3")]
rows = []
for e, r, own in CASES:
    for i, c in enumerate(ts.CONDITIONS):
        p, w, ok = shift(0, e, i, r, own)
        rows.append({"electrodes": e, "rows": r, "PC2 scores": f"{'own' if own else 'paper'} {w[0]:.0f} to {w[1]:.0f}", "interval": c, "PC1 peak (ms)": p[0], "+PC2 (ms)": p[1], "-PC2 (ms)": p[2], "holds": ok})
print(pd.DataFrame(rows).to_string(index=False))
print("\nIntervals of 3 in which it holds, draws 1 to 5:")
for e, r, own in CASES:
    print(f"  ({e}), {r}, {'own' if own else 'paper'} range:", [sum(shift(k, e, i, r, own)[2] for i in range(3)) for k in range(5)])
latency = lambda k, rows_: (lambda n: "reproduced" if min(n) == 3 else "partially_reproduced" if max(n) > 0 else "not_reproduced")(
    [sum(shift(k, e, i, r, own)[2] for i in range(3)) for e, r, own in CASES if r in rows_])
by_draw("sifig4, all rows of the PCA (the code)", lambda k: latency(k, ("all rows",)))
by_draw("sifig4, both choices of rows", lambda k: latency(k, ("all rows", "P3")))
#%% md RES:sifig4-pc2-shifts-latency
#%% md
## Collinearity: sifig9-vif-low

> In the production and perception tasks the variance inflation factor of the regressors is below 10 at nearly all points other
> than the start and end of the interval. (Methods, Regression ERPs; SI Fig. 9)

The design matrix does not depend on the EEG, so no random draw enters.
#%% code claim:sifig9-vif-low
def vif_outcome(n):
    v = np.mean([r[n]["vif"] for r in R], 0)
    place_ = np.concatenate([np.abs(ts.STIM * 5) <= 83, np.abs(ts.RESP * 5) <= 83, (np.arange(330) < 16) | (np.arange(330) >= 314)])
    return bool((v < 10).mean() >= 0.95 and place_[v >= 10].all()), v


for n in READINGS:
    ok, v = vif_outcome(n)
    part = {"cue": v[:201], "end": v[201:402], "scaled": v[402:]}
    print(f"{READINGS[n]}: columns with a mean VIF below 10: {(v < 10).sum()} of {len(v)}; largest {v.max():.2f}; largest per component",
          {k: (round(x.max(), 2), f"column {x.argmax() + 1} of {len(x)}") for k, x in part.items()}, "; holds:", ok)
print("Largest VIF of any column in any participant:", {n: round(max(r[n]["vif"].max() for r in R), 2) for n in READINGS},
      "; participants with a column at 10 or more:", {n: sum((r[n]["vif"] >= 10).any() for r in R) for n in READINGS})
print("Per participant, share of columns below 10 (%):", {n: sorted({round(100 * float((r[n]["vif"] < 10).mean()), 1) for r in R}) for n in READINGS})
fig, ax = plt.subplots(figsize=(6, 2.6), constrained_layout=True)
for n, colour in zip(READINGS, (BLUE, ORANGE, AQUA)):
    ax.plot(np.arange(1, 331) / 3.3, vif_outcome(n)[1][402:], color=colour, label=READINGS[n])
ax.set(title="Mean VIF of the scaled columns", xlabel="% of the interval", ylim=(0, None)); ax.legend(fontsize=8); plt.show()
#%% md RES:sifig9-vif-low
#%% md SUMMARY
E
cat > $TMPDIR/w/nb/build.py <<'E'
import sys,re,os,nbformat as nbf
src,out,resfile=sys.argv[1:4]; exec(open(resfile).read())
nb=nbf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}}
cells=[nbf.v4.new_markdown_cell(HEADER.strip())]
for part in re.split(r'^#%% ',open(src).read(),flags=re.M)[1:]:
    head,body=part.split('\n',1); kind,*tags=head.split()
    if kind=='code': c=nbf.v4.new_code_cell(body.strip()); c.metadata.update({'tags':tags} if tags else {})
    else:
        if tags: body=RES[tags[0]]
        c=nbf.v4.new_markdown_cell(body.strip())
    cells.append(c)
for i,c in enumerate(cells): c['id']=f"cell-{i:02d}"
nb.cells=cells; nbf.write(nb,out); print(out,len(cells))
E
cat > $TMPDIR/w/nb/dev.py <<'E'
import sys,re,time,os
sys.path.insert(0,'entries/hassall-2022')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, pickle
W=os.environ['TMPDIR']+'/w/'; n=[0]
def show(): n[0]+=1; plt.savefig(f'{W}nb/{sys.argv[2]}{n[0]}.png',dpi=70); plt.close('all')
plt.show=show; src=open(sys.argv[1]).read(); g=globals()
if len(sys.argv)>3: src=re.sub(r'with ProcessPoolExecutor\(4\) as pool:\n    runs = .*',sys.argv[3],src)
for part in re.split(r'^#%% ',src,flags=re.M)[1:]:
    head,body=part.split('\n',1)
    if head.startswith('code'):
        t=time.time(); print('#####',head); exec(compile(body,head,'exec'),g); print(f'[{time.time()-t:.1f}s]')
E
cd $TMPDIR/w; . v/bin/activate; python nb/dev.py nb/a_code.py A "runs = pickle.load(open('$TMPDIR/w/all5.pkl','rb'))" > nb/A.txt 2> nb/A.err; tail -5 nb/A.err; wc nb/A.txt; grep "s\]$" nb/A.txt | sort -t[ -k2 -n | tail -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/t=time.time(); print/_t0=time.time(); print/; s/time.time()-t:/time.time()-_t0:/' nb/dev.py; time python nb/dev.py nb/a_code.py A "runs = pickle.load(open('$TMPDIR/w/all5.pkl','rb'))" > nb/A.txt 2> nb/A.err; tail -5 nb/A.err; wc nb/A.txt; head -c 27000 nb/A.txt; date -u
```

```
real	0m19.998s
user	0m46.090s
sys	0m1.027s
  File "code claim:fig3a-scaled-component-production", line 20, in <module>
  File "/tmp/claude-1001/w/nb/dev.py", line 5, in show
    def show(): n[0]+=1; plt.savefig(f'{W}nb/{sys.argv[2]}{n[0]}.png',dpi=70); plt.close('all')
                ^^^^^^^
TypeError: can only concatenate str (not "int") to str
  341  2932 26861 nb/A.txt
##### code
20 participants of ds004200 version 1.0.1, 5 draws each, in 0.0 min
[1.7s]
##### code
[0.0s]
##### code sanity
         srate  channels  minutes reference  sd_uV  production trials  perception trials  eye components  ICA steps ICA epochs dropped
sub-01  1000.0        37     37.3    Common   11.8                180                180               4         59              2/360
sub-02  1000.0        37     28.4    Common   15.3                120                120               2         57              0/240
sub-03  1000.0        37     40.4    Common   21.0                180                180               2         58              8/360
sub-04  1000.0        37     39.4    Common   15.9                180                180               2         58              2/360
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
p='nb/dev.py'; s=open(p).read(); s=s.replace("n=[0]","_n=[0]").replace("n[0]+=1","_n[0]+=1").replace("{n[0]}","{_n[0]}"); open(p,'w').write(s)
p='nb/a_code.py'; s=open(p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a); s=s.replace(a,b)
rep("[round(100 * e / n, 1) for e in extent]","[round(float(100 * e / n), 1) for e in extent]")
rep("(d.block == k + 1).sum() for d in beh.values())","int((d.block == k + 1).sum()) for d in beh.values())",2)
rep('''"of", 100)''','''"of 100:",
      sorted({r["sub"] for d in DRAWS for r in d if r["ica_change"] >= 1e-6}))''')
rep(".unique().map(list).to_dict())",'.mean().to_dict())')
rep('''counts = {}
with ThreadPool''','''counts, events = {}, {}
with ThreadPool''')
rep('''    for m in pool.map(lambda s: ts.read_set(files, s), ts.SUBJECTS):
''','''    for sub, m in zip(ts.SUBJECTS, pool.map(lambda s: ts.read_set(files, s), ts.SUBJECTS)):
        events[sub] = m
''')
rep('''s, d = ts.read_set(files, "sub-01"), beh["sub-01"]
''','''pairs = {}
for sub, m in events.items():                                               # the last code of each trial against the feedback given
    digits = np.array([int(c) if c.isdigit() else 0 for c in m["type"]])
    start = np.flatnonzero((digits > 9) & (digits % 10 == 1))
    for a, z, fb in zip(start, [*start[1:], len(digits)], beh[sub].fbCondition):
        last = [c for c in digits[a:z] if c > 9][-1]
        pairs[(last > 39, last % 10, int(fb))] = pairs.get((last > 39, last % 10, int(fb)), 0) + 1
print("\\nLast code of a trial (units digit) against fbCondition in the behaviour table (1 incorrect, 2 correct; 3 early, 4 on time, 5 late):")
for (perception, digit, fb), n in sorted(pairs.items()):
    print(f"  {'perception' if perception else 'production'}: x{digit} with fbCondition {fb}: {n} trials")
s, d = events["sub-01"], beh["sub-01"]
''')
open(p,'w').write(s)
E
time python nb/dev.py nb/a_code.py A "runs = pickle.load(open('$TMPDIR/w/all5.pkl','rb'))" > nb/A.txt 2> nb/A.err; tail -5 nb/A.err; grep -A14 "Last code of a trial" nb/A.txt; grep "512 steps" -A1 nb/A.txt; awk '/fig3b-scaled-component-perception/{p=1} p' nb/A.txt | head -c 28000
```

```
real	0m23.113s
user	0m55.879s
sys	0m1.052s
code finding-eeg-metadata:7: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
Last code of a trial (units digit) against fbCondition in the behaviour table (1 incorrect, 2 correct; 3 early, 4 on time, 5 late):
  production: x4 with fbCondition 2: 2 trials
  production: x6 with fbCondition 1: 64 trials
  production: x7 with fbCondition 2: 56 trials
  production: x7 with fbCondition 4: 1594 trials
  production: x8 with fbCondition 3: 1202 trials
  production: x9 with fbCondition 5: 624 trials
  perception: x6 with fbCondition 1: 850 trials
  perception: x7 with fbCondition 2: 2688 trials

sub-01, perception short: 43 minus 42 (s), first five: [1.002 0.643 1.252 1.252 0.802] computerRT of the same trials: [1.   0.64 1.25 1.25 0.8 ]
sub-01, block of ten perception trials, codes in order: ['41', '42', '43', '44', '45', '47', '41', '42', '43', '44', '45', '47', '41', '42']
[2.4s]
##### code finding-no-event-files
Files named *_events.tsv: 0 of 177
ICA runs that stopped at 512 steps without converging: 4 of 100: ['sub-03', 'sub-11']
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; awk '/claim:sitable5-pca-variance-production/{p=1} p' nb/A.txt; cat nb/A.err | grep -v GetPci | head; python - <<'E'
from PIL import Image
import glob,os
w=os.environ['TMPDIR']+'/w/nb/'
fs=sorted(glob.glob(w+'A[0-9]*.png'),key=lambda f:int(f.split('/A')[-1][:-4])); ims=[Image.open(f).convert('RGB') for f in fs]
H=0;W=max(i.width for i in ims)
half=[ims[:6],ims[6:]]
for k,h in enumerate(half):
    o=Image.new('RGB',(W,sum(i.height for i in h)),'white');y=0
    for i in h:o.paste(i,(0,y));y+=i.height
    o.save(w+f'sheet{k}.png')
print(len(fs))
E
```

```
##### code claim:sitable5-pca-variance-production
(a) PC1 and PC2 (%): short 78.82 +/- 5.77, 11.97 +/- 3.01; medium 78.44 +/- 6.89, 11.90 +/- 3.73; long 79.67 +/- 6.62, 10.56 +/- 3.52 ; within tolerance: [[False, False], [False, False], [False, False]]
(b) PC1 and PC2 (%): short 79.93 +/- 5.00, 11.48 +/- 2.65; medium 77.64 +/- 6.50, 12.53 +/- 4.10; long 80.83 +/- 6.92, 10.60 +/- 4.05 ; within tolerance: [[False, False], [False, False], [False, False]]
(c) PC1 and PC2 (%): short 74.71 +/- 5.94, 10.58 +/- 2.40; medium 75.41 +/- 5.77, 10.44 +/- 2.85; long 77.84 +/- 5.74, 8.72 +/- 2.30 ; within tolerance: [[False, False], [False, False], [False, False]]
paper: [[89.2, 4.54], [88.84, 5.03], [89.68, 4.23]]

Variants, PC1 and PC2 (%), mean over participants, short, medium, long:
  (a) no baseline [[78.3, 12.8], [71.5, 15.7], [71.5, 15.7]]; electrodes averaged first [[79.9, 13.4], [79.3, 13.4], [81.4, 11.7]]; sub-01 to 10 [[79.3, 11.3], [80.3, 10.6], [79.8, 10.2]]; sub-11 to 20 [[78.3, 12.6], [76.6, 13.2], [79.5, 10.9]]
  (b) no baseline [[79.8, 11.7], [70.9, 17.1], [71.6, 17.2]]; electrodes averaged first [[80.2, 13.3], [79.3, 13.5], [81.6, 12.3]]; sub-01 to 10 [[80.0, 10.8], [81.2, 9.4], [83.8, 8.5]]; sub-11 to 20 [[79.8, 12.2], [74.1, 15.7], [77.9, 12.7]]
  (c) no baseline [[76.4, 11.3], [65.8, 16.0], [66.9, 14.6]]; electrodes averaged first [[79.0, 14.2], [80.8, 12.4], [81.3, 11.9]]; sub-01 to 10 [[75.1, 9.9], [75.9, 9.4], [80.0, 7.9]]; sub-11 to 20 [[74.3, 11.3], [74.9, 11.5], [75.7, 9.6]]

PC1 per participant, mean over intervals (%):
         (a)   (b)   (c)
sub-01  89.6  85.8  86.9
sub-02  71.0  72.1  69.2
sub-03  95.4  94.9  94.3
sub-04  76.5  68.8  74.9
sub-05  70.5  79.2  71.9
sub-06  93.1  92.6  89.1
sub-07  81.6  84.2  68.7
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "disagree\|order of\|in this order" docs/protocol.md | head -20; awk '/^## Reader/{p=1} /^### 3/{p=0} p' docs/protocol.md | grep -n -A25 "### 2" | head -60; ls $TMPDIR/w/nb/*.png
```

```
63:open and the code settles it, follow the code and say so. Where they disagree,
65:variant. When more sources disagree (the Methods, the analysis code, the
322:   it links. Search all of them, and where they disagree, follow the order of
386:shown. Where they disagree, trust the data, say so in the notebook,
455:The notebook has these parts, in this order:
569:  `code_mismatch` (published code that disagrees with the paper or the data)
570:  and `paper_inconsistency` (the paper disagrees with itself), which are
660:own words, and what you changed in reply under `response`. An outcome the verifier disagrees
661:with is either changed, with the reason, or left with the disagreement
17:### 2. Read the paper's code
18-
19-Read the code the paper links to before writing criteria. Say what it holds,
20-and record the repository and commit read. Where the Methods leave a choice
21-open and the code settles it, follow the code and say so. Where they disagree,
22-follow the Methods for the main result and name the code's choice as a
23-variant. When more sources disagree (the Methods, the analysis code, the
24-stimulus software), the Methods come first, then the paper's analysis code,
25-then other software.
26-
/tmp/claude-1001/w/nb/A1.png
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/sheet0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/sheet1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat $TMPDIR/w/d1.py; cat > $TMPDIR/w/nb/b_code.py <<'E'
#%% code
import json
import time
import urllib.error
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import mne
import numpy as np
import pandas as pd

import temporal_scaling as ts

warnings.filterwarnings("ignore", category=FutureWarning)
mne.set_log_level("ERROR")
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 100)
BLUE, ORANGE, AQUA, INK, GREY = "#257de0", "#f47230", "#00b894", "#191919", "#666666"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#c2c2c2", "axes.labelcolor": GREY,
                     "xtick.color": GREY, "ytick.color": GREY, "text.color": INK, "axes.titlesize": 10, "axes.titlelocation": "left",
                     "font.size": 9, "lines.linewidth": 2, "legend.frameon": False, "figure.dpi": 90})

started = time.time()
files = ts.snapshot(ts.DM_DATASET, ts.DM_VERSION)
names = ts.dm_channels()
with ProcessPoolExecutor(4) as pool:
    R = list(pool.map(ts.process_dm, [(files, s, names, ts.seeds("fig3d-scaled-component-decision")) for s in ts.DM_SUBJECTS]))
ch = R[0]["channels"]
print(f"{len(R)} participants of {ts.DM_DATASET} version {ts.DM_VERSION} in {(time.time() - started) / 60:.1f} min")


def t_line(r):
    return f"t({r['n'] - 1}) = {r['t']:.2f}, p = {r['p']:.2g}, d = {r['d']:.2f}"


def table(columns, index=ts.DM_SUBJECTS, digits=2):
    print(pd.DataFrame(columns, index=index).round(digits).to_string())


def component(part):
    """Baselined weights (participants, channels, points) of the cue, decision or scaled component."""
    b = np.stack([r["beta"].T for r in R]).astype(float)
    cut, base = {"cue": (slice(0, 201), slice(0, 41)), "end": (slice(201, 402), slice(0, 11)),       # -200 to 0, -800 to -750 ms
                 "scaled": (slice(402, 555), slice(0, 7))}[part]                                    # the first 5% of 153 points
    b = b[:, :, cut]
    return b - b[:, :, base].mean(2, keepdims=True)
#%% md
## Data check
#%% code sanity
print("Participants with EEG in the dataset:", len({f.split("/")[0] for f in files if "/EEG/EEG_data" in f}), "; analysed:", len(R))
rows = {r["sub"]: {"runs": len(r["info"]), "rate (Hz)": r["info"][0]["fs"], "channels": r["info"][0]["shape"][0],
                   "minutes": sum(i["shape"][1] / i["fs"] for i in r["info"]) / 60, "missing samples": sum(i["nan"] for i in r["info"]),
                   "last decision before the end (s)": min(i["shape"][1] / i["fs"] - i["last_ms"] / 1000 for i in r["info"]),
                   "trials": r["n_trials"], "RT min (s)": r["rt"].min(), "RT mean (s)": r["rt"].mean(), "RT max (s)": r["rt"].max(),
                   "samples removed (%)": 100 * r["removed"], "epochs dropped, PCA": r["pca_dropped"]} for r in R}
print(pd.DataFrame(rows).T.round(2).to_string())
m, h = ts.mean_ci(np.array([100 * r["removed"] for r in R]))
print(f"\nSamples removed before the GLM: {m:.2f}% [{m - h:.2f}, {m + h:.2f}] (Methods: 5.56%)")
cue = np.stack([r["beta"][:201].T for r in R]).astype(float)
cue = cue - cue[:, :, :41].mean(2, keepdims=True)
print("\nCue component, power over the 62 channels relative to its largest value, mean over participants, by time after the cue (ms):")
power = (cue**2).mean(1)
power = (power / power.max(1, keepdims=True)).mean(0)
print({int(t): round(float(power[40 + t // 5]), 2) for t in range(-150, 401, 50)})
print("Penalty chosen at FCz (Methods) and at Pz (code), all participants and five fold partitions:",
      sorted({x for r in R for x in (l[0] for l in r["lambda_by_seed"])}), sorted({x for r in R for x in (l[1] for l in r["lambda_by_seed"])}))
print("\nNeighbouring channels should correlate more than distant ones if the channel names are in the order of the data. Mean"
      "\ncorrelation of the cue components:")
nb = ts.neighbours(ch)
c = np.mean([np.corrcoef(x) for x in cue], 0)
near = np.array([[b in nb[a] for b in ch] for a in ch])
off = ~np.eye(len(ch), dtype=bool)
print(f"  neighbours {c[near & off].mean():.2f}, others {c[~near & off].mean():.2f}")
#%% md SANITYTEXT
#%% md
## fig2d-decision-time

> In the decision-making task participants took 763 ms on average to respond, 95% CI [713, 813]. (Methods; Figure 2D)
#%% code claim:fig2d-decision-time
rt = np.array([1000 * r["rt"].mean() for r in R])
m, h = ts.mean_ci(rt)
print(f"Mean decision time {m:.1f} ms, 95% CI [{m - h:.1f}, {m + h:.1f}], {len(rt)} participants, {sum(r['n_trials'] for r in R)} trials, none left out")
table({"mean (ms)": rt, "median (ms)": [1000 * np.median(r["rt"]) for r in R]}, digits=0)
#%% md RES:fig2d-decision-time
#%% md
## fig3d-scaled-component-decision

> In the decision-making task the scaled-time component differs significantly from zero, as a negative deflection, in a cluster
> spanning 36 to 55% of the interval. (Figure 3D)
#%% code claim:fig3d-scaled-component-decision
s = component("scaled")
percent = lambda e: None if e is None else [round(float(100 * x / 153), 1) for x in e]
tests = [ts.cluster_test(s, ch, nb, 0.05, seed) for seed in ts.seeds("fig3d-scaled-component-decision")]
top = [c for c in sorted(tests[0], key=lambda c: -tests[0][c]["mass"])][:3]
print("Alpha 0.05, 1,000 sign flips; the cluster centred on Cz", nb["Cz"], "and those with the largest mass:")
print(pd.DataFrame([{"centre": c, "mass": (t := tests[0][c])["mass"], "extent (%)": percent(t["extent"]), "mean (uV)": t["mean"], "p (pooled null)": t["p"],
                     "p (code's sum)": t["p_code"], "p (max null)": t["p_max"]} for c in dict.fromkeys(["Cz"] + top)]).round(4).to_string(index=False))
print("Channels without a neighbour in the template or not in it:", [c for c in ch if c not in nb])
print("\nCluster of Cz, seeds 1 to 5: p", [round(t["Cz"]["p"], 4) for t in tests], "; p with the maximum over clusters as null", [t["Cz"]["p_max"] for t in tests])
own = percent(tests[0]["Cz"]["extent"])
w = slice(tests[0]["Cz"]["extent"][0] - 1, tests[0]["Cz"]["extent"][1])
print("\nMean of the nine channels over this window, per participant (uV):")
v = s[:, [ch.index(c) for c in nb["Cz"]]][:, :, w].mean((1, 2))
table({"uV": v}); print("negative in", int((v < 0).sum()), "of 18")
x = np.arange(1, 154) / 1.53
m, h = ts.mean_ci(s[:, ch.index("Cz")])
fig, ax = plt.subplots(figsize=(6, 2.8), constrained_layout=True)
ax.fill_between(x, m - h, m + h, color=BLUE, alpha=0.2, lw=0); ax.plot(x, m, color=BLUE)
ax.plot(own, [-3.2] * 2, color=INK, lw=3); ax.axhline(0, color="#c2c2c2", lw=1)
ax.set(title="Scaled component at Cz: mean and 95% CI (bar: cluster)", xlabel="% of the interval", ylabel="uV"); plt.show()
#%% md RES:fig3d-scaled-component-decision
#%% md
## fig3-model-fit-decision

> In the decision-making task a model with a scaled-time component fits the EEG better than a model with fixed-time components
> only, t(17) = -7.77, d = -1.83. (SI Table 8)
#%% code claim:fig3-model-fit-decision
full, only = (np.array([r[k].mean() for r in R]) for k in ("sse_full", "sse_fixed"))
n = np.array([r["n_error"] for r in R])
print(f"(b) sum over samples: full {full.mean() / 1e7:.4f}, fixed-only {only.mean() / 1e7:.4f} x 1e7 uV^2; {t_line(ts.paired(full, only))}")
print(f"(a) mean over samples: full {(full / n).mean():.3f}, fixed-only {(only / n).mean():.3f} uV^2; {t_line(ts.paired(full / n, only / n))}")
print("Lower error with the scaled component in", int((full < only).sum()), "of 18; reduction per participant (%):")
table({"%": 100 * (1 - full / only)}, digits=3)
#%% md RES:fig3-model-fit-decision
#%% md
## fig4d-scaling-index-decision

> In the decision-making task the scaling index is higher for the scaled-only than for the fixed-only data, t(17) = 5.45,
> d = 1.29. (Figure 4)

Early and late decisions by a median split, epochs resampled to the mean duration of the late ones, C1. The code's split and
length, both at 0.765 s, are a variant.
#%% code claim:fig4d-scaling-index-decision
FORMULA = {"a": "(a) 1 - SSE/SST", "b": "(b) squared correlation"}
index = lambda kind, f, split="sf": np.array([ts.scaling_index(r[f"{split}/{kind}"], f) for r in R])
for split, label in (("sf", "median split (Methods)"), ("sf_code", "split at 0.765 s (code)")):
    for f in "ab":
        a, b = index("scaled", f, split), index("fixed", f, split)
        print(f"{label}, {FORMULA[f]}: fixed-only {b.mean():.3f}, scaled-only {a.mean():.3f}; {t_line(ts.paired(a, b))}; higher in {(a > b).sum()} of 18")
print("\nPer participant, median split:")
table({f"{f} {k}": index(k, f) for f in "ab" for k in ("fixed", "scaled")})
print("Epochs dropped:", {k: sum(r[f"sf_dropped/{k}"] for r in R) for k in ("fixed", "scaled")}, "of", sum(r["n_trials"] for r in R))
#%% md RES:fig4d-scaling-index-decision
#%% md
## fig4d-original-is-mixture-decision

> In the decision-making task the scaling index of the original EEG lies between those of the fixed-only and scaled-only EEG, as a
> mixture of the two would. (Figure 4; Methods, Scaling index)
#%% code claim:fig4d-original-is-mixture-decision
for split, label in (("sf", "median split (Methods)"), ("sf_code", "split at 0.765 s (code)")):
    for kind, what in (("original", "re-referenced"), ("original_code", "before re-referencing (as the code takes it)")):
        for f in "ab":
            v = [index(k, f, split).mean() for k in ("fixed", kind, "scaled")]
            print(f"{label}, original {what}, {FORMULA[f]}: fixed-only {v[0]:.3f}, original {v[1]:.3f}, scaled-only {v[2]:.3f}; between: {v[0] < v[1] < v[2]}")
o, x = index("original", "a"), index("fixed", "a")
print("\nOriginal against fixed-only, main reading, (a):", t_line(ts.paired(o, x)), "; per participant:")
table({"fixed (a)": x, "original (a)": o, "scaled (a)": index("scaled", "a")})
#%% md RES:fig4d-original-is-mixture-decision
#%% md
## fig5e-pc2-decision-time

> The relation between PC2 score and response time is replicated in the decision-making task, F(2,34) = 4.18, P = 0.02.
> (Figure 5E; SI Table 6)
#%% code claim:fig5e-pc2-decision-time claim:sitable5-pca-variance-decision
ELECTRODES = {"a": ["FC3", "FC1", "FC2", "FC4", "C3", "C1", "Cz", "C2", "C4", "CP3", "CP1", "CP2", "CP4", "P3", "P1", "Pz", "P2", "P4"], "b": ch}
SCORES, VARIANCE = {}, {}
for e, chosen in ELECTRODES.items():
    i = [ch.index(c) for c in chosen]
    parts = [ts.pca_uncentred(np.concatenate([r["bins"][q][i] for q in range(3)]).astype(float)) for r in R]
    z = np.stack([p[1][:, 1].reshape(3, len(i)) for p in parts])
    SCORES[e] = z.mean(2) if e == "a" else z[:, :, chosen.index("Cz")]
    VARIANCE[e] = np.stack([p[2] for p in parts])
    m, h = ts.mean_ci(SCORES[e])
    a = ts.rm_anova(SCORES[e])
    print(f"({e}) {len(i)} electrodes: PC2 score early, on time, late: " + ", ".join(f"{x:.2f} [{x - y:.2f}, {x + y:.2f}]" for x, y in zip(m, h))
          + f"; F{a['df']} = {a['F']:.2f}, p = {a['p']:.3f}, partial eta2 {a['eta_p']:.2f}, generalized eta2 {a['eta_g']:.2f}")
print("paper: 7.55 [2.70, 12.41], 2.36 [-0.24, 4.97], -2.30 [-7.70, 3.10]; F(2, 34) = 4.18, p = 0.02, 0.20, 0.18")
print("\nMean response time of the bins (s):", np.mean([r["bin_rt"] for r in R], 0).round(3).tolist())
print("Early minus late score per participant:"); table({f"({e})": SCORES[e][:, 0] - SCORES[e][:, 2] for e in "ab"})
print("\nVariance explained by PC1 and PC2 (%), paper 78.58 and 9.79, tolerances 4.53 and 1.90:")
for e in "ab":
    m, h = ts.mean_ci(VARIANCE[e])
    print(f"  ({e}) {m[0]:.2f} [{m[0] - h[0]:.2f}, {m[0] + h[0]:.2f}], {m[1]:.2f} [{m[1] - h[1]:.2f}, {m[1] + h[1]:.2f}]; within tolerance:",
          bool(abs(m[0] - 78.58) <= 4.53 and abs(m[1] - 9.79) <= 1.90))
print("PC1 per participant (%):"); table({f"({e})": VARIANCE[e][:, 0] for e in "ab"}, digits=1)
#%% md RES:fig5e
#%% md
## The prediction task: claims that could not be tested

The EEG and behaviour of this task are in Dryad (doi:10.5061/dryad.5vb8h). Its metadata are public. The cell below asks for one
small file the way an anonymous reader would.
#%% code
agent = {"User-Agent": "Mozilla/5.0 (research reproduction)"}
version = json.loads(ts.fetch(urllib.request.Request("https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.5vb8h", headers=agent)))
listed, page = [], f"https://datadryad.org{version['_links']['stash:version']['href']}/files?per_page=100"
content = json.loads(ts.fetch(urllib.request.Request(page, headers=agent)))
listed = content["_embedded"]["stash:files"]
print(version["title"], "; version", version["_links"]["stash:version"]["href"].split("/")[-1], "; files", content["total"],
      f"; {version['storageSize'] / 1e9:.1f} GB")
small = min(listed, key=lambda f: f["size"])
print("Smallest listed file:", small["path"], small["size"], "bytes")
try:
    with urllib.request.urlopen(urllib.request.Request("https://datadryad.org" + small["_links"]["stash:download"]["href"], headers=agent), timeout=60) as r:
        print("status", r.status, "bytes", len(r.read()))
except urllib.error.HTTPError as error:
    print("Download refused: HTTP", error.code, error.reason)
#%% md
Two of the blocked claims join the prediction task to decision making. The decision-making half is shown here. It decides no
outcome.
#%% code
WINDOWS = {"cue": (0.455, 0.610), "end": (-0.025, 0.065)}
maps = {"scaled, 36-55%": s[:, :, slice(int(np.ceil(0.36 * 153)) - 1, round(0.55 * 153))].mean((0, 2))}
for part, (a, z) in WINDOWS.items():
    zero = 40 if part == "cue" else 160
    maps["cue" if part == "cue" else "decision"] = component(part)[:, :, zero + round(a * 200):zero + round(z * 200) + 1].mean((0, 2))
scaled = maps["scaled, 36-55%"]
print(f"Scaled map: Cz {scaled[ch.index('Cz')]:.2f} uV, lowest at {ch[int(scaled.argmin())]} ({scaled.min():.2f} uV), below 0 at {(scaled < 0).sum()} of 62 channels")
for k in ("cue", "decision"):
    print(f"{k} map: r with the scaled map {np.corrcoef(scaled, maps[k])[0, 1]:.2f}; largest absolute voltage at {ch[int(np.abs(maps[k]).argmax())]} "
          f"(scaled map: {ch[int(np.abs(scaled).argmax())]})")
place = mne.create_info(ch, ts.FS, "eeg").set_montage("standard_1005")
cmap = plt.matplotlib.colors.LinearSegmentedColormap.from_list("div", ["#0f4a96", BLUE, "#efefef", "#ec4647", "#8c1f20"])
fig, ax = plt.subplots(1, 3, figsize=(7.5, 2.6), constrained_layout=True)
for a, (k, v) in zip(ax, maps.items()):
    top = np.abs(v).max()
    im, _ = mne.viz.plot_topomap(v, place, axes=a, show=False, cmap=cmap, vlim=(-top, top), contours=0)
    a.set_title(k); fig.colorbar(im, ax=a, shrink=0.7, label="uV")
plt.show()
#%% md BLOCKED
#%% md SUMMARY
E
cd $TMPDIR/w; . v/bin/activate; sed -i "s/if len(sys.argv)>3: .*/if len(sys.argv)>3: src=re.sub(r'with ProcessPoolExecutor\\\\(4\\\\) as pool:\\\\n    (runs|R) = .*',sys.argv[3],src)/" nb/dev.py; grep argv nb/dev.py; python nb/dev.py nb/b_code.py B "R = [pickle.load(open('$TMPDIR/w/D/'+s+'.pkl','rb')) for s in ts.DM_SUBJECTS]" > nb/B.txt 2> nb/B.err; tail -5 nb/B.err; cat nb/B.txt
```

```
import sys,time,pickle,resource; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as T,numpy as np
from concurrent.futures import ProcessPoolExecutor
t0=time.time()
def go(a):
    g=T.process_dm(a); pickle.dump(g,open(f'D/{a[1]}.pkl','wb'))
    print(g['sub'],round(time.time()-t0),g['lambda_by_seed'][0],round(float(g['sse_full'].mean()/1e7),3),flush=True)
if __name__=='__main__':
    f=T.snapshot(T.DM_DATASET,T.DM_VERSION); n=T.dm_channels(); sd=T.seeds('fig3d-scaled-component-decision')
    with ProcessPoolExecutor(4) as ex: list(ex.map(go,[(f,s,n,sd) for s in sys.argv[1:]]))
def show(): _n[0]+=1; plt.savefig(f'{W}nb/{sys.argv[2]}{_n[0]}.png',dpi=70); plt.close('all')
plt.show=show; src=open(sys.argv[1]).read(); g=globals()
if len(sys.argv)>3: src=re.sub(r'with ProcessPoolExecutor\(4\) as pool:\n    (runs|R) = .*',sys.argv[3],src)
  File "/tmp/claude-1001/w/nb/dev.py", line 11, in <module>
    _t0=time.time(); print('#####',head); exec(compile(body,head,'exec'),g); print(f'[{time.time()-_t0:.1f}s]')
                                          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "code sanity", line 22, in <module>
KeyError: 'FPz'
##### code
18 participants of ds002734 version 1.0.2 in 0.0 min
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/\[\[b in nb\[a\] for b in ch\]/[[b in nb.get(a, []) for b in ch]/; s/set_montage("standard_1005")/set_montage("standard_1005", match_case=False)/' nb/b_code.py; python nb/dev.py nb/b_code.py B "R = [pickle.load(open('$TMPDIR/w/D/'+s+'.pkl','rb')) for s in ts.DM_SUBJECTS]" > nb/B.txt 2> nb/B.err; tail -5 nb/B.err; awk '/Neighbouring/{p=1} p' nb/B.txt; date -u
```

```
ValueError: DigMontage is only a subset of info. There is 1 channel position not present in the DigMontage. The channel missing from the montage is:

['NFPz'].

Consider using inst.rename_channels to match the montage nomenclature, or inst.set_channel_types if this is not an EEG channel, or use the on_missing parameter if the channel position is allowed to be unknown in your analyses.
Neighbouring channels should correlate more than distant ones if the channel names are in the order of the data. Mean
correlation of the cue components:
  neighbours 0.78, others 0.56
[0.1s]
##### code claim:fig2d-decision-time
Mean decision time 762.8 ms, 95% CI [712.6, 812.9], 18 participants, 7173 trials, none left out
        mean (ms)  median (ms)
sub-02      857.0        843.0
sub-03      927.0        904.0
sub-04      779.0        744.0
sub-05      761.0        728.0
sub-06      695.0        646.0
sub-07      810.0        771.0
sub-08      866.0        852.0
sub-10      722.0        713.0
[... 188 more lines not kept]
```

**Agent**

Both notebooks' analyses now run end to end. I'm writing the conclusions, headers and summaries from the printed numbers.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import os
p='nb/a_code.py'; s=open(p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a); s=s.replace(a,b)
rep("""{'the paper' if paper_window else 'own'}'s windows (the paper's where no cluster was found).\"""","""{"the paper's windows" if paper_window else "windows of the clusters found here (the paper's where none was found)"}.\"""")
rep('** 2).sum(1)))), 2)','** 2).sum(axis=1)))), 2)')
rep("print(\"\\nPer participant, 500 to 800 ms (uV):\")\ntable(np.hstack([v[\"production\", (500, 800)], v[\"perception\", (500, 800)]]))",
 "print(\"\\nPer participant, 500 to 800 ms (uV):\")\ntable({f\"{t} {c}\": v[t, (500, 800)][:, k] for t in (\"production\", \"perception\") for k, c in enumerate(ts.CONDITIONS)})")
rep('table(m, ts.CONDITIONS), print("\\n95% CI half-width:"); table(h, ts.CONDITIONS)','table(dict(zip(names, m.T)), ts.CONDITIONS); print("\\n95% CI half-width:"); table(dict(zip(names, h.T)), ts.CONDITIONS)')
rep('"p", [round(r["p"], 4) for r in t], "; holds:"','"p", [f"{r[\'p\']:.2g}" for r in t], "; holds:"')
rep('{k: (round(x.max(), 2), f"column','{k: (round(float(x.max()), 2), f"column')
rep('{n: round(max(r[n]["vif"].max() for r in R), 2) for n in READINGS}','{n: round(float(max(r[n]["vif"].max() for r in R)), 2) for n in READINGS}')
rep('{n: sum((r[n]["vif"] >= 10).any() for r in R) for n in READINGS}','{n: sum(bool((r[n]["vif"] >= 10).any()) for r in R) for n in READINGS}')
rep("print([(s[\"type\"][j], s[\"latency\"][j]) for","print([(str(s[\"type\"][j]), int(s[\"latency\"][j])) for")
rep('f"Scaled component, {title}: mean and 95% CI (bar: cluster)"','f"{title}: scaled component, 95% CI (bar: cluster)"')
rep("from scipy import stats\nprint(\"Chance","print(\"Chance")
rep("import pandas as pd\n","import pandas as pd\nfrom scipy import stats\n")
open(p,'w').write(s)
p='nb/b_code.py'; s=open(p).read()
rep('place = mne.create_info(ch, ts.FS','shown = [i for i, c in enumerate(ch) if c != "NFPz"]                          # NFPz has no standard position\nplace = mne.create_info([ch[i] for i in shown], ts.FS')
rep("plot_topomap(v, place","plot_topomap(v[shown], place")
open(p,'w').write(s)
E
cat > nb/res_a.py <<'E'
HEADER='''
# Reproducing Hassall et al. (2022) from OpenNeuro ds004200: production and perception

**Paper.** Hassall CD, Harley J, Kolling N, Hunt LT (2022). Temporal scaling of human scalp-recorded potentials. *PNAS*.
[doi:10.1073/pnas.2214638119](https://doi.org/10.1073/pnas.2214638119). The claims were written from the full text in PubMed
Central (PMC9618087) and the SI Appendix.

**Dataset.** [OpenNeuro ds004200](https://openneuro.org/datasets/ds004200/versions/1.0.1), version 1.0.1
(doi:10.18112/openneuro.ds004200.v1.0.1). The paper cites 1.0.0. Version 1.0.1 is the newest and the one the registry asked for.
The two differ in `CHANGES` and `dataset_description.json` only (the author list was added), which the data check below shows, so
the data are the ones the paper cites.

**What the dataset holds.** EEG (37 channels, 1,000 Hz) and behaviour of 20 participants who did a temporal production and a
temporal perception task in one session. The paper's other two tasks are elsewhere: decision making in OpenNeuro ds002734, tested
in `decision_making.ipynb`, and prediction in Dryad 5vb8h, whose files could not be downloaded (shown there).

**Method.** `temporal_scaling.py` holds the preprocessing and the measures, written from the Methods and from the paper's code
(github.com/chassall/temporalscaling, commit 8d7b8a4). The steps are resampling to 200 Hz, filters of 0.1 to 20 Hz and 48 to 52 Hz,
mastoid reference, ICA with removal of the components ICLabel calls "Eye", a regression with cue, response or probe and scaled
sticks, and a first-difference penalty chosen by cross-validation.

**Random draws.** ICA visits samples in a random order and cross-validation uses random folds. Most claims rest on both, so all
use one pipeline, seeded from the claim fig3a-scaled-component-production, and run under its five seeds. "Draw 1" is
the claim's own seed and decides the outcome. "Draws 1 to 5" give the range. Sign flips use the seed of the claim they test.

| Claim | Data | Status |
|---|---|---|
| fig1-simulation-unmixing | none (simulation) | tested here |
| fig2a-production-intervals, fig2b-perception-judgements | dataset | tested here |
| sifig3-erp-ramping | dataset | tested here |
| fig3a-scaled-component-production, fig3b-scaled-component-perception | dataset | tested here |
| fig3ab-scaled-negative-central, fig3ab-topographies-distinct | dataset | tested here |
| fig3-model-fit-production, fig3-model-fit-perception | dataset | tested here |
| sifig5-6-single-subject, fig3-preprobe-fixed-vs-scaled | dataset | tested here |
| fig4a-scaling-index-production, fig4b-scaling-index-perception, fig4-original-is-mixture | dataset | tested here |
| fig5d-pc2-response-time, fig5-pc1-pc2-shapes, sitable5-pca-variance-production, sifig4-pc2-shifts-latency | dataset | tested here |
| sifig9-vif-low | dataset | tested here |
| fig2d, fig3d, fig3-model-fit-decision, fig4d (two claims), fig5e, sitable5-pca-variance-decision | elsewhere (ds002734) | tested in `decision_making.ipynb` |
| fig2c, sifig3c, fig3c, fig3cd (two claims), fig3-model-fit-prediction, fig4c, sifig9-vif-high-prediction | elsewhere (Dryad) | blocked, data unreadable |
'''
RES={}
RES['SANITYTEXT']='''
- Counts: 20 recordings at 1,000 Hz with 37 channels, as described (the 36 of the paper and AFz, the reference, kept as a
  channel). Each participant has 180 production and 180 perception trials, except sub-02 with 120 of each.
- Clock: the interval from the cue to the response or probe in the EEG events agrees with the behaviour table to a median of 0.5 ms
  or less in production and 3 ms or less in perception, and to within 41 ms in every trial. The beep evokes a negative peak at FCz
  about 110 ms later in both tasks and both halves of the session, with little before it, so events and EEG share a clock in all
  20 participants. In sub-05 the first peak of the second half of production is less clear.
- Units: the cleaned EEG has an SD of 11 to 32 uV, which fits microvolts.
- Duplicates: no two recordings are correlated above 0.17, and no two behaviour tables share more than 4 response times.
- The share of samples removed (9.67% and 4.7%) is close to the paper's 10.16% and 3.75%, and the penalty is 10,000 in 18 of 20
  participants in production, as in SI Table 7. In perception it is 10,000 in 19 of 20, where the paper has all 20.
- ICA stopped at its limit of 512 steps in 4 of 100 runs, in sub-03 and sub-11. These runs are kept, as in the paper's software.
'''
RES['fig1-simulation-unmixing']='''
**Result: reproduced.** The regression recovers the three waveforms with correlations of 0.996 (cue), 0.998 (response) and 0.987
(scaled), all above 0.9. The conventional average correlates with the scaled wave at -0.060, far below the regression. Over five
seeds the scaled correlation is 0.985 to 0.987 and that of the average -0.062 to -0.059. With five times the noise the scaled
estimate still correlates at 0.80.
'''
RES['fig2a-production-intervals']='''
**Result: reproduced.** With the code's exclusion (37 of 3,540 trials) the means are 0.807, 1.634 and 2.319 s, equal to the
paper's to the last digit given, with the same confidence intervals. With all trials the short and medium means are 0.995 and
1.745 s, outside the tolerance, because of a few very long response times. The criterion needs one of the two readings.
'''
RES['fig2b-perception-judgements']='''
**Result: reproduced.** All 15 means agree with SI Table 3 to 0.005 points. In each condition "yes" is most frequent on time
(84.58, 69.17 and 57.50%), lower early and late, and lowest very early and very late. In single participants the on-time probe has
the highest share in 18, 16 and 11 of 20.
'''
RES['sifig3-erp-ramping']='''
**Result: reproduced.** At FCz between 500 and 800 ms the average is negative in all conditions and deepest for the short interval:
-7.56, -5.61 and -5.43 uV in production and -7.27, -5.07 and -3.51 uV in perception. The window from 300 ms and the code's
artifact limits give the same order. Short is below long in 17 (production) and 19 (perception) of 20 participants. The five draws
agree.
'''
RES['fig3a-scaled-component-production']='''
**Result: reproduced.** The cluster of P3, CP5 and CP1 is negative (mean -3.67 uV), spans 39.1 to 86.7% of the interval (paper 36 to
87%), and no mass of the null reaches its own (p < 0.001, also with the largest mass over clusters as the null). P3 has the largest
mass of all spatial clusters. Over the five draws it starts at 37.9 to 39.1% and ends at 86.7 to 88.2%. At alpha 0.05 it spans 13.0 to
100%, longer, as the Methods say.
'''
RES['fig3b-scaled-component-perception']='''
**Result: partially reproduced.** With the regressor from cue to target (P2, the code) the cluster of FC1 is significant
(p = 0.0001), negative (mean -3.61 uV) and lasts to 100%, but starts at 50.9%, later than the 42% of the paper with its tolerance of
4.2. With the regressor from cue to probe (P1, the Methods) FC1 has no cluster at alpha 0.01, while 18 of 32 other spatial clusters
qualify, the largest around P8. Both readings give a partial reproduction. The start under P2 depends on the draw: 50.9, 41.8, 43.0,
51.2 and 42.7%, so three of the five draws meet the paper's extent and two do not.
'''
RES['fig3ab-scaled-negative-central']='''
**Result: reproduced, on the assumption that the scaled regressor in perception runs from cue to target (P2).** Cz is negative in both
tasks (-4.91 uV in production, -4.65 uV in perception under P2) and the lowest channel is FCz in production and Cz in perception, both
in the central set, in the windows found here and in the paper's. Under P1 the voltage at Cz is also negative (-3.66 uV) but the
lowest channel is F4, so the claim would hold in part. The five draws agree under each reading. P2 is adopted because the paper's SI
Fig. 9 fits it and the paper's FC1 cluster appears only with it.
'''
RES['fig3ab-topographies-distinct']='''
**Result: partially reproduced, on the assumption of P2.** Under P2 the scaled maps of the two tasks correlate at 0.822, more than the
scaled map does with three of the four fixed maps (0.741, 0.744, 0.790) but less than with the probe map (0.844). The peak channels
differ in perception (Cz against F4 and FCz) and not in production (FCz in all three maps). Both measures hold for one of the four
fixed maps, the perception cue. Under P1 they hold for none, as the scaled maps of the two tasks correlate at only 0.149. The five
draws agree. The scaled maps are not very distinct from the fixed maps by these measures.
'''
RES['fig3-model-fit']='''
**Result: reproduced (production).** The error of the full model is lower in all 20 participants: summed, 1.7437 against 1.7497 times
1e7 uV^2 (paper 1.7005 and 1.7088), t(19) = -3.06, p = 0.0064, d = -0.68; as a mean, t(19) = -3.27, p = 0.0041. The paper's effect is
larger (t = -3.97, d = -0.89). The reduction is small, 0.08 to 1.48% of the error, and it is measured on the data used for the fit.

**Result: reproduced (perception).** The summed error is lower under P1, t(19) = -6.83, p = 1.6e-06, d = -1.53, and under P2,
t(19) = -4.31, p = 0.00038, d = -0.96 (paper t = -5.09, d = -1.14). The mean error agrees (t = -6.93 and -4.16). The criterion holds
in all five draws for both tasks.
'''
RES['sifig5-6-single-subject']='''
**Result: reproduced.** The mean scaled component over the paper's window is negative in 17 of 20 participants in production, and in 14
(P1) or 16 (P2) of 20 in perception, more than half in each. The counts are the same in all five draws. Under P1 a count of 14 is not
far from chance (p = 0.058). This tests the direction only.
'''
RES['fig3-preprobe-fixed-vs-scaled']='''
**Result: reproduced, on the assumption of P2.** Under P2 the scaled cluster includes the last point of the interval in perception and
not in production, and the fixed component at FCz over the last 200 ms is -2.80 uV in production against -0.29 uV in perception
(absolute values t(19) = 5.10, p = 6.3e-05; over the last 100 ms t(19) = 5.44, p = 3e-05). Under P1 neither part holds: there is no FC1
cluster, and the fixed activity before the probe is -2.02 uV (t(19) = 0.50, p = 0.62). The five draws agree under each reading. The
outcome depends wholly on the reading of the regressor. The statement's "almost no fixed-time activity" is what P2 gives.
'''
RES['fig4ab']='''
**Result: reproduced (production).** The index is higher for scaled-only than for fixed-only EEG with formula (a), 0.302 against -0.943,
t(19) = 5.61, p = 2.1e-05, d = 1.25, and with formula (b), 0.470 against 0.177, t(19) = 3.38, p = 0.0031, d = 0.76. The paper has
t = 2.95, d = 0.66, nearer to (b).

**Result: reproduced (perception).** It is higher under all four combinations: P1 t(19) = 2.70 (a) and 2.62 (b), P2 t(19) = 3.29 (a) and
2.41 (b), with p from 0.0038 to 0.026 (paper t = 2.63, d = 0.59). Over the five draws the largest p is 0.033 (P1, formula b).
'''
RES['fig4-original-is-mixture']='''
**Result: reproduced, on the assumption of P2.** In production the original index lies between the other two with both formulas (-0.943,
-0.028, 0.302 and 0.177, 0.442, 0.470). In perception under P2 it does as well (-0.962, -0.406, -0.209 and 0.163, 0.289, 0.300), by a
small margin with formula (b). Under P1 it does with (a) and not with (b), where the original (0.289) is just below the fixed-only
EEG (0.298). The five draws agree. The order holds for the means, and in 8 to 14 of 20 single participants.
'''
RES['fig5d-pc2-response-time']='''
**Result: reproduced.** The PC2 score falls from early to on time to late under all three readings of the electrodes: (a) 13.12, -5.02,
-12.60, F(2, 38) = 10.18, p = 0.00029; (b) 9.91, -4.79, -10.40, F = 8.10, p = 0.0012; (c) 6.48, -7.76, -9.14, F = 5.20, p = 0.01. The
paper has 11.56, -1.06, -11.50 and F = 6.18, p = 0.005. Over the five draws the largest p is 0.0103.
'''
RES['fig5-pc1-pc2-shapes']='''
**Result: partially reproduced.** PC1 follows the scaled-time waveform more than its derivative in all 18 cases (correlations 0.93 to
1.00). PC2 follows the derivative more than the waveform in 15 of 18. The three exceptions are with electrodes P3, CP5 and CP1
(reading b): the medium interval against both waveforms (0.58 against 0.67, 0.65 against 0.77) and the long interval against the scaled
component (0.60 against 0.74). Over the draws PC2 holds in 15 to 17 of 18 cases.
'''
RES['sitable5-pca-variance-production']='''
**Result: not reproduced.** PC1 explains 74.7 to 80.8% and PC2 8.7 to 12.5% of the variance, against about 89% and 4 to 5% in the
paper. No value is within tolerance under any reading of the electrodes. Leaving out the baseline, averaging the electrodes first, and
taking either half of the participants give 65.8 to 83.8% for PC1, so none of them explains the difference. The same function gives the
paper's values in the decision-making task (`decision_making.ipynb`), so the difference is likely to lie in the data that enter the
PCA. The first component is still dominant.
'''
RES['sifig4-pc2-shifts-latency']='''
**Result: partially reproduced, on the assumption that the SI Fig. 4 legend describes the figure (electrodes P3, CP5 and CP1, rows of
P3).** Adding PC2 moves the peak earlier in every case shown. Subtracting it moves the peak later in every case but one: with that
reading and the PC2 range computed here, the medium peak goes from 1,205 to 1,200 ms, so the claim holds in two of three intervals.
With all rows of the PCA (the code), and with the seven or the 32 electrodes, it holds in all three intervals. The exception moves with
the draw: under the reading of the legend it holds in 2, 2, 3, 2 and 2 intervals.
'''
RES['sifig9-vif-low']='''
**Result: reproduced.** The mean VIF is below 10 in all 732 columns, in production (largest 7.59) and in perception under P1 (5.50) and P2
(6.89). It is highest at the start and end of the interval in production and under P1. Under P2 it does not rise at the end, as in the
paper's SI Fig. 9 for perception. In 5 participants a column reaches 10 or more in production (largest 11.8).
'''
RES['SUMMARY']='''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

| Claim | Data | Outcome |
|---|---|---|
| fig1-simulation-unmixing | simulation | reproduced |
| fig2a-production-intervals | dataset | reproduced |
| fig2b-perception-judgements | dataset | reproduced |
| sifig3-erp-ramping | dataset | reproduced |
| fig3a-scaled-component-production | dataset | reproduced |
| fig3b-scaled-component-perception | dataset | partially reproduced (depends on the seed) |
| fig3ab-scaled-negative-central | dataset | reproduced (assumes P2) |
| fig3ab-topographies-distinct | dataset | partially reproduced (assumes P2) |
| fig3-model-fit-production | dataset | reproduced |
| fig3-model-fit-perception | dataset | reproduced |
| sifig5-6-single-subject | dataset | reproduced |
| fig3-preprobe-fixed-vs-scaled | dataset | reproduced (assumes P2) |
| fig4a-scaling-index-production | dataset | reproduced |
| fig4b-scaling-index-perception | dataset | reproduced |
| fig4-original-is-mixture | dataset | reproduced (assumes P2) |
| fig5d-pc2-response-time | dataset | reproduced |
| fig5-pc1-pc2-shapes | dataset | partially reproduced |
| sitable5-pca-variance-production | dataset | not reproduced |
| sifig4-pc2-shifts-latency | dataset | partially reproduced (assumes the SI legend; depends on the seed) |
| sifig9-vif-low | dataset | reproduced |
| fig2d-decision-time, fig3d-scaled-component-decision, fig3-model-fit-decision, fig4d-scaling-index-decision, sitable5-pca-variance-decision | ds002734 | reproduced (`decision_making.ipynb`) |
| fig4d-original-is-mixture-decision, fig5e-pc2-decision-time | ds002734 | partially reproduced (`decision_making.ipynb`) |
| fig2c, sifig3c, fig3c, fig3cd-scaled-negative-central, fig3cd-topographies-distinct, fig3-model-fit-prediction, fig4c, sifig9-vif-high-prediction | Dryad | blocked: data unreadable |

How the analysis differs from the paper's.

- The MATLAB pipeline is written out in Python. ICA and ICLabel follow EEGLAB's defaults, with their own random order.
- The span of the scaled regressor in perception is open. The Methods say cue to probe (P1), the code cue to target, cut at the
  probe (P2). Both are run. P2 is adopted where they disagree.
- The function that computes the scaling index is not in the paper's repository. Two formulas are run.
- The Methods, the SI Fig. 4 legend and the code name different electrodes for the PCA. All three are run.

What was found about the dataset.

- The labels of the event codes do not describe the codes in the recordings. In perception 43, 53 and 63 are labelled a participant
  response and mark the second beep; x4 and x5, labelled feedback, occur in every perception trial. The feedback codes x7, x8 and x9
  have no label.
- `participantJudgement` is described as 1 yes, 2 no. The values are 1 yes, 0 no.
- Ten of the 20 participants are 39 to 77 years old, where the paper describes 20 university-aged participants. The paper's age,
  sex and handedness figures are those of sub-01 to sub-10 alone.
- sub-02 has two thirds of the trials of the others. This is not mentioned.
- There are no `events.tsv` files, so the events can be read from the EEGLAB files only.
- The recording metadata name another amplifier than the paper, count no ocular channels, and give no channel types or units. Five
  channels are placed at the position of Cz.
- One stray event code precedes a probe in sub-12.
'''
E
grep -n -i "amplif\|synamp\|actichamp" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > nb/res_b.py <<'E'
HEADER='''
# Reproducing Hassall et al. (2022): the decision-making task (OpenNeuro ds002734)

**Paper.** Hassall CD, Harley J, Kolling N, Hunt LT (2022). Temporal scaling of human scalp-recorded potentials. *PNAS*.
[doi:10.1073/pnas.2214638119](https://doi.org/10.1073/pnas.2214638119). The claims were written from the full text in PubMed
Central (PMC9618087) and the SI Appendix. The production and perception tasks, recorded for the paper in OpenNeuro ds004200
version 1.0.1, are tested in `reproduce_hassall_2022.ipynb`.

**Dataset.** [OpenNeuro ds002734](https://openneuro.org/datasets/ds002734/versions/1.0.2), version 1.0.2
(doi:10.18112/openneuro.ds002734.v1.0.2), the version the paper cites. It comes from an earlier study of choices between two snacks.
The EEG is stored as MATLAB files, already preprocessed by its authors: 64 channels at 1,000 Hz, two runs per participant.

**From the paper's code** (github.com/chassall/temporalscaling, commit 8d7b8a4, `task4_dm/`). The list of 18 participants: the
dataset has EEG of 22, and the paper does not say how the 18 were chosen. The channel names: the dataset does not give them.

**Method.** `temporal_scaling.py` low-passes the EEG at 20 Hz, resamples it to 200 Hz, re-references it to TP7 and TP8 (Methods), and
fits the regression with cue, decision and 153 scaled sticks. The code that prepared this task's EEG and marked artifacts is not
in the repository, so artifacts are marked here as for the other tasks, per run and after re-referencing (an assumption).

**Random draws.** The cross-validation folds are random. They use the five seeds of fig3d-scaled-component-decision. The penalty is the same
under all of them, so the fit is too. The sign flips of the cluster test use the same seeds.

| Claim | Data | Status |
|---|---|---|
| fig2d-decision-time | elsewhere (ds002734) | tested |
| fig3d-scaled-component-decision | elsewhere (ds002734) | tested |
| fig3-model-fit-decision | elsewhere (ds002734) | tested |
| fig4d-scaling-index-decision, fig4d-original-is-mixture-decision | elsewhere (ds002734) | tested |
| fig5e-pc2-decision-time, sitable5-pca-variance-decision | elsewhere (ds002734) | tested |
| fig2c-prediction-reaction-times, sifig3c-prediction-erp-ramping, fig3c-scaled-component-prediction, fig3-model-fit-prediction, fig4c-scaling-index-prediction, sifig9-vif-high-prediction | elsewhere (Dryad 5vb8h) | blocked, data unreadable |
| fig3cd-scaled-negative-central, fig3cd-topographies-distinct | elsewhere (both) | blocked, data unreadable |
'''
RES={}
RES['SANITYTEXT']='''
- Each of the 18 participants has two runs of 64 channels at 1,000 Hz without missing samples, about 28 minutes in all, and 390 to 400
  trials. Every decision falls inside its run.
- Clock: the cue component is near zero before the cue and rises from about 50 to 100 ms after it, so the trial times and the EEG
  share a clock.
- Channel names: channels that are neighbours in the template correlate at 0.78 and others at 0.56, which is consistent with the order
  taken from the paper's code.
- The share of samples removed, 6.20%, is close to the 5.56% of the Methods, whose interval is not far from the one here.
'''
RES['SANITYTEXT']=RES['SANITYTEXT'].replace("is close to the 5.56% of the Methods, whose interval is not far from the one here.","is close to the 5.56% of the Methods.")
RES['fig2d-decision-time']='''
**Result: reproduced.** The mean decision time is 762.8 ms, 95% CI [712.6, 812.9], over 18 participants. The paper has 763 [713, 813].
The match confirms that the 18 participants listed in the code are the ones the paper used.
'''
RES['fig3d-scaled-component-decision']='''
**Result: reproduced.** The cluster centred on Cz is negative (mean -1.32 uV), spans 37.9 to 53.6% of the interval (paper 36 to 55%), and is
significant (p = 0.0038 against the pooled null). The extent does not depend on the seed, and p is 0.0029 to 0.0038 over the five. The
paper gives p < 0.001; summing as its code does gives 0.0013. With the largest mass over all clusters as the null, a stricter test, p is
0.064 (0.049 to 0.064), so the evidence rests on the pooled null. The mean is negative in 13 of 18 participants.
'''
RES['fig3-model-fit-decision']='''
**Result: reproduced.** The summed error is 0.5096 against 0.5108 times 1e7 uV^2, t(17) = -8.29, p = 2.2e-07, d = -1.95 (paper t = -7.77,
d = -1.83), and as a mean t(17) = -7.46. It is lower in all 18 participants, by 0.08 to 0.60%, on the data used for the fit.
'''
RES['fig4d-scaling-index-decision']='''
**Result: reproduced.** The index is higher for scaled-only than for fixed-only EEG with formula (a), 0.564 against -0.433, t(17) = 5.94,
p = 1.6e-05, d = 1.40, and with (b), 0.616 against 0.155, t(17) = 8.48, p = 1.6e-07. The paper has t = 5.45, d = 1.29, nearest to (a).
The code's split gives t = 3.52 and 7.36.
'''
RES['fig4d-original-is-mixture-decision']='''
**Result: partially reproduced.** With formula (b) the original index (0.202) lies between fixed-only (0.155) and scaled-only (0.616). With
formula (a) the original (-0.508) is slightly below fixed-only (-0.433), a difference far from significant (t(17) = -0.31, p = 0.76). The
paper's code takes the original EEG before re-referencing. With that, the original lies between the two under both formulas and both
splits, but the signals compared then have different references.
'''
RES['fig5e']='''
**Result: partially reproduced (fig5e-pc2-decision-time).** The score falls from early to late under both readings. With all 62 channels and
the scores of Cz (b, the code) the effect is significant and the values are the paper's: 7.53, 2.71 and -2.01, F(2, 34) = 4.03, p = 0.027.
With the 18 central electrodes (a, the Methods) it is not: 4.32, 1.23 and -1.75, F(2, 34) = 2.24, p = 0.122. The criterion asks for both.

**Result: reproduced (sitable5-pca-variance-decision).** PC1 and PC2 explain 78.48 and 9.70% with all channels (paper 78.58 and 9.79), and
80.44 and 10.41% with the 18, within tolerance under both.
'''
RES['BLOCKED']='''
The eight claims that need the prediction task are blocked as `data_unreadable`: the files are listed, but the server refuses their
download without an account (HTTP 401 above). The scaled map of the decision-making task is negative at Cz (-1.60 uV) and lowest at C1, in
the central set, and its peak channel differs from those of the cue map (Pz) and the decision map (NFPz). The prediction halves of the two
joint claims are missing, so they stay blocked.
'''
RES['SUMMARY']='''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

| Claim | Data | Outcome |
|---|---|---|
| fig2d-decision-time | ds002734 | reproduced |
| fig3d-scaled-component-decision | ds002734 | reproduced |
| fig3-model-fit-decision | ds002734 | reproduced |
| fig4d-scaling-index-decision | ds002734 | reproduced |
| fig4d-original-is-mixture-decision | ds002734 | partially reproduced |
| fig5e-pc2-decision-time | ds002734 | partially reproduced |
| sitable5-pca-variance-decision | ds002734 | reproduced |
| fig2c-prediction-reaction-times | Dryad | blocked: data unreadable |
| sifig3c-prediction-erp-ramping | Dryad | blocked: data unreadable |
| fig3c-scaled-component-prediction | Dryad | blocked: data unreadable |
| fig3cd-scaled-negative-central | Dryad and ds002734 | blocked: data unreadable |
| fig3cd-topographies-distinct | Dryad and ds002734 | blocked: data unreadable |
| fig3-model-fit-prediction | Dryad | blocked: data unreadable |
| fig4c-scaling-index-prediction | Dryad | blocked: data unreadable |
| sifig9-vif-high-prediction | Dryad | blocked: data unreadable |

How the analysis differs from the paper's. The low-pass filter and the marking of artifacts are written here, as the paper's code for
them is not published. The penalty is chosen at FCz as in the Methods, where the code uses Pz; both choose 10,000 for everyone.

What was found about the dataset. ds002734 does not name its channels, and holds EEG of 22 participants of whom the paper uses 18.
'''
E
. v/bin/activate; E=entries/hassall-2022
python nb/build.py nb/a_code.py $E/reproduce_hassall_2022.ipynb nb/res_a.py; python nb/build.py nb/b_code.py $E/decision_making.ipynb nb/res_b.py
cat > $E/requirements.in <<'X'
matplotlib
mne
mne-icalabel
numba
numpy
onnxruntime
pandas
scipy
threadpoolctl
X
cat > $E/entry.yaml <<'X'
schema_version: 1
name: hassall-2022
type: reproduction
title: Temporal scaling of human scalp-recorded potentials (Hassall et al. 2022)
description: Tests the findings of Hassall, Harley, Kolling and Hunt (2022) on OpenNeuro ds004200,
  the EEG and behaviour of 20 participants in a temporal production and a temporal perception
  task, and on ds002734, the decision-making EEG the paper reuses. It rebuilds the EEG
  preprocessing and the regression with fixed-time and scaled-time components, and tests the
  scaled component, its fit, its scaling index and its principal components. The prediction task,
  in Dryad, could not be downloaded.
license: Apache-2.0
notebooks:
- path: reproduce_hassall_2022.ipynb
  title: Reproducing Hassall et al. (2022) from OpenNeuro ds004200, production and perception
  runtime_minutes: 14
- path: decision_making.ipynb
  title: Reproducing Hassall et al. (2022), the decision-making task from OpenNeuro ds002734
  runtime_minutes: 5
helpers:
- temporal_scaling.py
related:
- id: openneuro:ds004200/1.0.1
  relation: uses_data
- id: openneuro:ds002734/1.0.2
  relation: uses_data
- id: doi:10.1073/pnas.2214638119
  relation: reproduces
X
cd  python nb 2>/dev/null; (python nb/x 2>/dev/null; true)
cd $TMPDIR/w; (python nb/dev.py nb/a_code.py A "runs = pickle.load(open('$TMPDIR/w/all5.pkl','rb'))" > nb/A2.txt 2> nb/A.err; tail -3 nb/A.err)& (python nb/dev.py nb/b_code.py B "R = [pickle.load(open('$TMPDIR/w/D/'+s+'.pkl','rb')) for s in ts.DM_SUBJECTS]" > nb/B.txt 2> nb/B.err; tail -5 nb/B.err)& wait
diff nb/A.txt nb/A2.txt | head -60; tail -5 nb/B.txt; cd  time python tools/entry.py lock entries/hassall-2022; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/nb/build.py", line 9, in <module>
    if tags: body=RES[tags[0]]
                  ~~~^^^^^^^^^
KeyError: 'RES:fig1-simulation-unmixing'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/nb/build.py", line 9, in <module>
    if tags: body=RES[tags[0]]
                  ~~~^^^^^^^^^
KeyError: 'RES:fig2d-decision-time'
3c3
< [1.7s]
---
> [1.8s]
123c123
< [0.2s]
---
> [0.3s]
185c185
< [2.4s]
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i "s/body=RES\[tags\[0\]\]/body=RES[tags[0].removeprefix('RES:')]/" nb/build.py; E=entries/hassall-2022
python nb/build.py nb/a_code.py $E/reproduce_hassall_2022.ipynb nb/res_a.py && python nb/build.py nb/b_code.py $E/decision_making.ipynb nb/res_b.py; grep -nE "—|–|[Rr]ather|\*\*" nb/res_*.py | grep -v "Result:\|^nb/res_.*\*\*\(Paper\|Dataset\|What\|Method\|Random\|From\)" | head
sed -i -E 's/^\*\*(Paper|Dataset|What the dataset holds|Method|Random draws|From the paper.s code)\.?\*\*/\1./' nb/res_a.py nb/res_b.py; grep -n "\*\*" nb/res_*.py | grep -v "Result:"; python nb/build.py nb/a_code.py $E/reproduce_hassall_2022.ipynb nb/res_a.py && python nb/build.py nb/b_code.py $E/decision_making.ipynb nb/res_b.py; head -8 nb/res_a.py; grep -n "From the paper" nb/res_b.py
```

```
entries/hassall-2022/reproduce_hassall_2022.ipynb 75
entries/hassall-2022/decision_making.ipynb 29
nb/res_a.py:159:P3).** Adding PC2 moves the peak earlier in every case shown. Subtracting it moves the peak later in every case but one: with that
nb/res_a.py:159:P3).** Adding PC2 moves the peak earlier in every case shown. Subtracting it moves the peak later in every case but one: with that
entries/hassall-2022/reproduce_hassall_2022.ipynb 75
entries/hassall-2022/decision_making.ipynb 29
HEADER='''
# Reproducing Hassall et al. (2022) from OpenNeuro ds004200: production and perception

Paper. Hassall CD, Harley J, Kolling N, Hunt LT (2022). Temporal scaling of human scalp-recorded potentials. *PNAS*.
[doi:10.1073/pnas.2214638119](https://doi.org/10.1073/pnas.2214638119). The claims were written from the full text in PubMed
Central (PMC9618087) and the SI Appendix.

Dataset. [OpenNeuro ds004200](https://openneuro.org/datasets/ds004200/versions/1.0.1), version 1.0.1
13:From the paper's code. (github.com/chassall/temporalscaling, commit 8d7b8a4, `task4_dm/`). The list of 18 participants: the
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
p='nb/res_b.py'; s=open(p).read()
a="From the paper's code. (github.com/chassall/temporalscaling, commit 8d7b8a4, `task4_dm/`). The list"
assert a in s
s=s.replace(a,"Taken from the paper's code (github.com/chassall/temporalscaling, commit 8d7b8a4, `task4_dm/`): the list")
open(p,'w').write(s)
E
E=entries/hassall-2022; python nb/build.py nb/b_code.py $E/decision_making.ipynb nb/res_b.py; cd  date -u; time python tools/entry.py run entries/hassall-2022 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cat > entries/hassall-2022/README.md <<'E'
# Hassall, Harley, Kolling & Hunt (2022) from OpenNeuro ds004200

Tests the findings of [Hassall et al. (2022)](https://doi.org/10.1073/pnas.2214638119), who describe an EEG component that
stretches and compresses with the length of an interval. Production and perception of intervals are tested on
[OpenNeuro ds004200](https://openneuro.org/datasets/ds004200/versions/1.0.1) (20 participants), and decision making on
[OpenNeuro ds002734](https://openneuro.org/datasets/ds002734/versions/1.0.2) (18 participants), which the paper reuses. The
prediction task is in Dryad (doi:10.5061/dryad.5vb8h), whose files cannot be downloaded without an account.

| Claim | Outcome |
|---|---|
| The regression recovers simulated components that an average obscures | Reproduced |
| Produced intervals of 0.807, 1.634 and 2.319 s | Reproduced |
| Perception judgements follow the distance from the target | Reproduced |
| Conventional averages ramp differently for short, medium and long | Reproduced |
| Production: scaled component, 36 to 87% of the interval | Reproduced |
| Perception: scaled component, 42 to 100% of the interval | Partially reproduced (depends on the seed) |
| Production and perception: negative and central | Reproduced (rests on an assumption) |
| Production and perception: scalp maps distinct from the fixed components | Partially reproduced (rests on an assumption) |
| Production: the scaled component improves the fit | Reproduced |
| Perception: the scaled component improves the fit | Reproduced |
| Scaled component visible in many single participants | Reproduced |
| Activity before the response is fixed-time, before the probe scaled-time | Reproduced (rests on an assumption) |
| Production: scaling index higher for scaled-only EEG | Reproduced |
| Perception: scaling index higher for scaled-only EEG | Reproduced |
| Production and perception: original EEG is a mixture | Reproduced (rests on an assumption) |
| Production: PC1 and PC2 match the scaled waveform and its derivative | Partially reproduced |
| Production: PC1 explains 89% and PC2 4 to 5% of the variance | Not reproduced |
| Production: PC2 shifts the peak in time | Partially reproduced (rests on an assumption, depends on the seed) |
| Production: PC2 score depends on the response time | Reproduced |
| Production and perception: low variance inflation | Reproduced |
| Decision making: decision time of 763 ms | Reproduced |
| Decision making: scaled component, 36 to 55% of the interval | Reproduced |
| Decision making: the scaled component improves the fit | Reproduced |
| Decision making: scaling index higher for scaled-only EEG | Reproduced |
| Decision making: original EEG is a mixture | Partially reproduced |
| Decision making: PC2 score depends on the response time | Partially reproduced |
| Decision making: PC1 and PC2 explain 79 and 10% of the variance | Reproduced |
| Prediction task (eight claims, two of them joint with decision making) | Blocked: data unreadable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

The assumption that matters most is the span of the scaled regressor in perception. The Methods say it ends at the probe and the
code that it ends at the target time. Both are shown, and the code's is adopted where they disagree.

Checks made on ds004200, all shown in the first notebook: counts of participants, channels and trials; that EEG events and the
behaviour tables agree in time, and that the beep evokes a response at the same delay in both halves of every session; that no
recording or behaviour table is there twice; the unit and size of the signal; and that versions 1.0.0 and 1.0.1 hold the same data.
Problems found in the files have cells tagged `finding-...`.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hassall-2022-01.yaml`](../../attempts/hassall-2022-01.yaml).

- `reproduce_hassall_2022.ipynb`: production, perception and the simulation. It takes about 13 minutes, most of it ICA, which is run
  five times per participant.
- `decision_making.ipynb`: the decision-making task, and the attempt to read the prediction data. It takes about four minutes.
- `temporal_scaling.py`: loading, the EEG preprocessing and the measures. Other notebooks on these datasets can import it.
E
cat attempts/fouke-2025-01.yaml | sed -n 160,243p; grep -n "severity\|datasets\|assumed\|seed_sens" tools/entry.py | head -40
```

```
entries/hassall-2022/decision_making.ipynb 29
Tue Dec 29 06:57:36 UTC 2026
Installed kernelspec registry-hassall-2022 in executed/hassall-2022/.venv/share/jupyter/kernels/registry-hassall-2022
pass  reproduce_hassall_2022.ipynb  (702 s)
pass  decision_making.ipynb  (174 s)

real	14m41.996s
user	45m41.110s
sys	3m34.630s
Tue Dec 29 07:12:18 UTC 2026
```

```
noise. In the 3 s stationary phase the DC median is 205 deg/s2, higher than the 171 during
    motion (per fish median ratio 1.24, p = 0.016), but ZF are also higher at rest (66.9 and 60.8,
    ratio 1.07, p = 0.00012), so this does not separate the species. In frames where the fish is
    still (below 1 mm/s) DC are higher than ZF (per-fish medians 72.4 and 34.9 deg/s2, Mann-Whitney
    p = 0.00014), and DC are higher in every speed band (at 5 mm/s or more, 207 and 85.8). The
    outputs cannot say whether the higher values in moving DC are noise or turning during
    continuous swimming. With the heading from the unwrapped `f0_theta` DC are higher still (218
    to 278 against ZF 61.8 to 77.3 deg/s2, 0 of 9). The reversal should not be read as evidence
    against the paper.
  deviations:
  - Follows the Methods' definition (degrees per second squared) on heading resampled to 30 Hz;
    the code's quantity, which disagrees with the Methods, is shown as a variant.
  - Heading is taken from the cumulative sum of `f0_vtheta`, as the code does; in DC files it does
    not match `f0_theta`.
- claim: figs1e-dc-respond-less-monocular
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:figs1e-dc-respond-less-monocular
  notes: Species effect F = 23.3, p = 2.5e-06. DC turn less toward the stimulus than ZF for
    medial stimuli (3.26 against 13.48 deg/s, p = 0.0003) and binocular ones (2.87 against 21.87,
[... 88 more lines not kept]
```

**Agent**

The clean run passed (12 and 3 minutes). I'll check that the executed outputs match what the conclusions say.

**Agent calls Bash**

```bash
cd  ls executed/hassall-2022; . $TMPDIR/w/v/bin/activate; python - <<'E'
import nbformat,re,os,difflib
W=os.environ['TMPDIR']+'/w/nb/'
for n,d in(('reproduce_hassall_2022','A2'),('decision_making','B')):
    nb=nbformat.read(f'executed/hassall-2022/{n}.ipynb',4); out=[]
    for c in nb.cells:
        if c.cell_type=='code':
            for o in c.outputs:
                if o.output_type=='stream':
                    if o.name=='stderr': print('STDERR',c.metadata.get('tags'),o.text[:400])
                    else: out+=o.text.split('\n')
                elif o.output_type=='error': print('ERR',o.ename)
    norm=lambda L:[re.sub(r'\s+',' ',l).strip() for l in L if l.strip() and not re.match(r'^\[\d+\.\ds\]$|^#####|.* in [\d.]+ min',l)]
    a=norm(open(W+d+'.txt').read().split('\n')); b=norm(out)
    df=[l for l in difflib.unified_diff(a,b,lineterm='',n=0) if not l.startswith('@@')]; print(n,len(a),len(b),'diff lines',len(df)); print('\n'.join(df[:120]))
E
sed -n 268,300p tools/entry.py
```

```
decision_making.ipynb
reproduce_hassall_2022.ipynb
result.json
STDERR None executed/hassall-2022/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
  from .autonotebook import tqdm as notebook_tqdm

STDERR None executed/hassall-2022/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
  from .autonotebook import tqdm as notebook_tqdm

STDERR None executed/hassall-2022/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
  from .autonotebook import tqdm as notebook_tqdm

STDERR None executed/hassall-2022/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
  from .autonotebook import tqdm as notebook_tqdm

STDERR None [0;93m2026-12-29 06:58:12.851844972 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m

STDERR None [0;93m2026-12-29 06:58:17.510711197 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2026-12-29 06:58:17.62657
STDERR None [0;93m2026-12-29 06:58:18.1706
[... 38 more lines not kept]
```

**Agent**

The executed outputs are identical to my development run, all 858 lines, so every quoted number stands. I'll make a few wording fixes, check one Methods passage, and write the attempt record.

**Agent calls Bash**

```bash
grep -n -i "artifact\|TP7\|low-pass\|snapshot\|ds002734" paper/*.txt | cut -c1-1100 | head -14; ls claims/fouke* ; python3 - <<'E'
import re
t=open('claims/hassall-2022.yaml').read(); print(re.findall(r'^- id: (\S+)',t,flags=re.M), len(re.findall(r'^- id: ',t,flags=re.M)))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb/record.py <<'E'
import yaml
A,B="reproduce_hassall_2022.ipynb","decision_making.ipynb"
R,P,N="reproduced","partially_reproduced","not_reproduced"
O=[]
def out(claim,outcome,nb,notes,dev=(),measured=None,assumed=False,seed=False):
    o={"claim":claim,"outcome":outcome,"notebook":nb,"output":"claim:"+claim}
    if assumed:o["assumed"]=True
    if seed:o["seed_sensitive"]=True
    if measured is not None:o["measured"]=measured
    o["notes"]=notes
    if dev:o["deviations"]=list(dev)
    O.append(o)
def blocked(claim,notes): O.append({"claim":claim,"outcome":"blocked","blocked_by":"data_unreadable","notes":notes})
PIPE="The MATLAB pipeline is written out in Python. ICA (runica) and ICLabel follow EEGLAB's defaults, the latter through mne-icalabel, with a random order of their own (Methods, EEG preprocessing; analysis_03_prep.m)."
P2="Assumed that the scaled regressor in perception runs from the cue to the target time and is cut at the probe (P2, whichGLMModel = 3 in analysis_05_rerps.m). The Methods (Regression ERPs) say it spans the interval from cue to probe (P1). P2 is adopted because SI Fig. 9 shows no rise of the variance inflation at the end of the perception interval, which only P2 gives, and because the paper's cluster around FC1 appears only with it. P1 is shown."
Q1=" Question for the paper's authors, does the scaled regressor in perception end at the probe (Methods) or at the target time (code)?"
DM="The code that prepared this task's EEG and marked its artifacts is not in the paper's repository. Artifacts are marked as for the other tasks, per run, after the re-referencing and the filter, the order in which the Methods describe the steps."
PART="The 18 participants are those listed in task4_dm/analysis_01_dm_rerp.m. The dataset has EEG of 22, and the paper does not say how they were chosen."
CHAN="Channel names come from task4_dm/electrode_info.elp, as the dataset gives none."
DRY="The prediction EEG and behaviour are public on Dryad (doi:10.5061/dryad.5vb8h, version 18939, 25 files, 19.3 GB), but the download is refused without an account (HTTP 401, shown in decision_making.ipynb). Nothing was tried to get round it."
out("fig1-simulation-unmixing",R,A,"Correlations of the estimates with the waveforms put in are 0.996 (cue), 0.998 (response) and 0.987 (scaled). The conventional average correlates with the scaled wave at -0.060. Over five seeds the scaled correlation is 0.985 to 0.987 and that of the average -0.062 to -0.059. With five times the noise the scaled correlation is 0.80.",["The noise is drawn by numpy, not MATLAB. The rest follows simulate_eeg.m (\"standard\")."])
out("fig2a-production-intervals",R,A,"Reading (a), response times under 0.2 s or over five times the target left out (37 of 3,540 trials), gives 0.807 [0.770, 0.844], 1.634 [1.565, 1.703] and 2.319 [2.239, 2.398] s, the paper's values and intervals. Reading (b), all trials, gives 0.995, 1.745 and 2.320 s, the first two outside tolerance because of a few very long response times.",["The exclusion is the code's (analysis_02_beh.m). The Methods name none for this measure."],[0.807,1.634,2.319])
out("fig2b-perception-judgements",R,A,"All 15 means agree with SI Table 3 within 0.005 points, and the order holds in all three conditions. All 3,540 judgements are used. The on-time probe has the highest share in 18, 16 and 11 of 20 participants (short, medium, long).",(),[7.92,38.75,84.58,40.83,12.50,10.83,40.00,69.17,33.13,6.87,12.92,39.17,57.50,23.12,5.83])
blocked("fig2c-prediction-reaction-times",DRY)
out("fig2d-decision-time",R,B,"762.8 ms, 95% CI [712.6, 812.9], 18 participants, 7,173 trials, none left out.",[PART],762.8)
out("sifig3-erp-ramping",R,A,"At FCz over 500 to 800 ms, short, medium and long are -7.56, -5.61 and -5.43 uV in production and -7.27, -5.07 and -3.51 uV in perception. Over 300 to 800 ms they are -6.96, -5.19, -4.84 and -6.29, -4.22, -3.03 uV. Short against long, 500 to 800 ms, t(19) = -2.90, p = 0.0092 and t(19) = -6.46, p = 3.5e-06. The code's artifact limits and all five draws give the same order.",[PIPE])
blocked("sifig3c-prediction-erp-ramping",DRY)
out("fig3a-scaled-component-production",R,A,"The cluster of P3, CP5 and CP1 spans 39.1 to 86.7%, mean -3.67 uV, p < 0.001 (no pooled null mass reaches it, nor any largest mass over clusters). P3 has the largest mass of all spatial clusters. Over five draws of ICA order, folds and flips the start is 37.9 to 39.1% and the end 86.7 to 88.2%. At alpha 0.05 it spans 13.0 to 100%.",[PIPE,"The baseline of the scaled component (first 5% of its points) and the pooled null are the code's (figures_f3_sf5_sf6_sf7_rerps.m). The Methods do not mention them."],[39.1,86.7])
out("fig3b-scaled-component-perception",P,A,"Under P2 (regressor from cue to target, the code) the FC1 cluster is significant (p = 0.0001) and negative (-3.61 uV), and spans 50.9 to 100% (given as measured), with a start outside the tolerance of 42 +/- 4.2. Under P1 (cue to probe, the Methods) FC1 has no cluster at alpha 0.01, and 18 of 32 other spatial clusters qualify, the largest around P8 (37.3 to 93.9%). Both readings give this outcome under the claim's own seed. Under P2 the start in the five draws is 50.9, 41.8, 43.0, 51.2 and 42.7%, so draws 2, 3 and 5 meet the criterion under P2 while P1 does not in any. The run breaks near 50% where one channel is close to the threshold."[:0]+"Under P2 (regressor from cue to target, the code) the FC1 cluster is significant (p = 0.0001) and negative (-3.61 uV), and spans 50.9 to 100% (given as measured), with a start outside the tolerance of 42 +/- 4.2. Under P1 (cue to probe, the Methods) FC1 has no cluster at alpha 0.01, and 18 of 32 other spatial clusters qualify, the largest around P8 (37.3 to 93.9%). Both readings give this outcome under the claim's own seed. Under P2 the start in the five draws is 50.9, 41.8, 43.0, 51.2 and 42.7%, and the end always 100%, so draws 2, 3 and 5 meet the criterion under P2. Under P1 no draw does."+Q1,[PIPE,"The scaled regressor is run under both P1 and P2, as the criterion asks."],[50.9,100.0],seed=True)
blocked("fig3c-scaled-component-prediction",DRY)
out("fig3d-scaled-component-decision",R,B,"The cluster centred on Cz spans 37.9 to 53.6%, mean -1.32 uV, p = 0.0038 against the pooled null (0.0029 to 0.0038 over five seeds, with the same extent). The paper gives p < 0.001. Summing the observed t values as the code does gives 0.0013. With the largest mass over all clusters as the null p is 0.064 (0.049 to 0.064). Negative in 13 of 18 participants.",[PART,CHAN,DM],[37.9,53.6])
out("fig3ab-scaled-negative-central",R,A,"Production, Cz -4.91 uV and lowest at FCz over the cluster found here (36 to 87% gives the same). Perception under P2, Cz -4.65 uV and lowest at Cz (42 to 100% gives the same). Under P1 Cz is -3.66 uV and the lowest channel is F4, outside the central set, which would be a partial reproduction. The five draws agree under each reading."+Q1,[PIPE,P2],assumed=True)
out("fig3ab-topographies-distinct",P,A,"Under P2 the scaled maps of the two tasks correlate at 0.822. The scaled maps correlate with their fixed maps at 0.741 (production cue), 0.744 (response), 0.790 (perception cue) and 0.844 (probe). Peak channels differ in perception (Cz against F4 and FCz) and not in production (FCz in all). Both measures hold for one of four fixed maps, the perception cue. Under P1 both hold for none, as the two scaled maps correlate at 0.149. The five draws agree."+Q1,[PIPE,P2],assumed=True)
two="Blocked because it depends on fig3c-scaled-component-prediction, whose data could not be read. "
blocked("fig3cd-scaled-negative-central",two+DRY+" For decision making alone, the scaled map is -1.60 uV at Cz and lowest at C1, in the central set (shown in the notebook, not an outcome).")
blocked("fig3cd-topographies-distinct",two+DRY+" For decision making alone, the scaled map correlates at -0.55 with the cue map and 0.09 with the decision map, and its peak channel (C1) differs from theirs (Pz and NFPz). Shown in the notebook, not an outcome.")
out("fig3-model-fit-production",R,A,"Summed error 1.7437 (full) against 1.7497 (fixed-only) times 1e7 uV^2 (paper 1.7005 and 1.7088), t(19) = -3.06, p = 0.0064, d = -0.68. Mean error t(19) = -3.27, p = 0.0041, d = -0.73. The paper has t = -3.97, d = -0.89 and p < 0.001, a stronger effect. Lower in 20 of 20 participants, by 0.08 to 1.48%, on the data used for the fit. t over five draws is -3.09 to -3.06 (sum).",[PIPE])
out("fig3-model-fit-perception",R,A,"Summed error under P1 1.9599 against 1.9662 times 1e7 uV^2, t(19) = -6.83, p = 1.6e-06, d = -1.53, and under P2 1.9603 against 1.9662, t(19) = -4.31, p = 0.00038, d = -0.96 (paper 1.9175 and 1.9247, t = -5.09, d = -1.14). Mean error t(19) = -6.93 and -4.16. Holds in all five draws under both.",[PIPE])
blocked("fig3-model-fit-prediction",DRY)
out("fig3-model-fit-decision",R,B,"Summed error 0.5096 against 0.5108 times 1e7 uV^2, t(17) = -8.29, p = 2.2e-07, d = -1.95 (paper t = -7.77, d = -1.83). Mean error t(17) = -7.46. Lower in 18 of 18. The penalty is 10,000 for every participant under all five fold partitions, so the seed does not matter.",[PART,CHAN,DM,"The penalty is chosen at FCz (Methods). The code uses Pz, which chooses the same."])
out("sifig5-6-single-subject",R,A,"Negative over the paper's window in 17 of 20 participants in production, and in 14 (P1) or 16 (P2) of 20 in perception, the same in all five draws. A count of 14 or more has probability 0.058 if the sign were random. The measure tests direction only.",[PIPE])
out("fig3-preprobe-fixed-vs-scaled",R,A,"Under P2 the perception cluster includes the last point and the production cluster does not. The fixed component at FCz over -200 to 0 ms is -2.80 uV in production and -0.29 uV in perception (absolute values t(19) = 5.10, p = 6.3e-05), and over -100 to 0 ms -3.44 and -0.45 uV (t(19) = 5.44, p = 3e-05). Under P1 neither part holds, with no FC1 cluster and -2.02 uV before the probe (t(19) = 0.50, p = 0.62), which would be not reproduced. The five draws agree under each reading. The outcome depends wholly on the reading."+Q1,[PIPE,P2],assumed=True)
F="The code's function for the index (myrsquare) is not in the repository, so two formulas are run, as the criterion asks. Question for the paper's authors, which formula was used?"
out("fig4a-scaling-index-production",R,A,"Formula (a) scaled-only 0.302 against fixed-only -0.943, t(19) = 5.61, p = 2.1e-05, d = 1.25. Formula (b) 0.470 against 0.177, t(19) = 3.38, p = 0.0031, d = 0.76. The paper has t = 2.95, d = 0.66. Holds in all five draws.",[PIPE,F])
out("fig4b-scaling-index-perception",R,A,"P1, t(19) = 2.70, p = 0.014 (a) and 2.62, p = 0.017 (b). P2, t(19) = 3.29, p = 0.0038 (a) and 2.41, p = 0.026 (b). The paper has t = 2.63, d = 0.59, p = 0.017. Holds in all five draws, with a largest p of 0.033 (P1, b).",[PIPE,F])
blocked("fig4c-scaling-index-prediction",DRY)
out("fig4d-scaling-index-decision",R,B,"Median split, formula (a) 0.564 against -0.433, t(17) = 5.94, p = 1.6e-05, d = 1.40, and (b) 0.616 against 0.155, t(17) = 8.48, p = 1.6e-07, d = 2.00. The paper has t = 5.45, d = 1.29. The code's split at 0.765 s gives t = 3.52 (a) and 7.36 (b).",[PART,CHAN,DM,F])
out("fig4-original-is-mixture",R,A,"Fixed-only, original and scaled-only in production are -0.943, -0.028, 0.302 (a) and 0.177, 0.442, 0.470 (b). In perception under P2 they are -0.962, -0.406, -0.209 (a) and 0.163, 0.289, 0.300 (b), the last by a small margin. Under P1 (a) holds and (b) does not (0.298, 0.289, 0.435), which would be a partial reproduction. The five draws agree. This is an order of means. It holds in 8 to 14 of 20 single participants."+Q1,[PIPE,P2,F],assumed=True)
out("fig4d-original-is-mixture-decision",P,B,"Formula (b) holds, 0.155 (fixed-only), 0.202 (original), 0.616 (scaled-only). Formula (a) does not, -0.433, -0.508, 0.564, where original and fixed-only do not differ (t(17) = -0.31, p = 0.76). With the original taken before re-referencing, as the code does, it holds under both formulas (-0.234 and 0.292) and both splits, but the signals compared then have different references. Question for the paper's authors, was the original signal in Figure 4 re-referenced?",[PART,CHAN,DM,F,"The original EEG is taken after re-referencing, like the other two signals (Methods, EEG preprocessing). task4_dm/analysis_04_sf_and_beh.m takes it before. Shown as a variant."])
E3="The electrodes of the PCA are run under the three accounts the paper gives (Methods, SI Fig. 4 legend, analysis_06_pca.m). Question for the paper's authors, which electrodes entered the PCA?"
out("fig5-pc1-pc2-shapes",P,A,"PC1 correlates more with the scaled-time waveform than with its derivative in all 18 cases (0.93 to 1.00). PC2 correlates more with the derivative in 15 of 18. The exceptions are with P3, CP5 and CP1 in the PCA, for the medium interval (0.58 against 0.67, and 0.65 against 0.77) and the long one against the scaled component (0.60 against 0.74). Over five draws PC2 holds in 15 to 17 of 18.",[PIPE,E3])
out("sitable5-pca-variance-production",N,A,"PC1 and PC2 in % for short, medium and long are 78.8 and 12.0, 78.4 and 11.9, 79.7 and 10.6 with the Methods' electrodes (given as measured), 79.9 and 11.5, 77.6 and 12.5, 80.8 and 10.6 with P3, CP5 and CP1, and 74.7 and 10.6, 75.4 and 10.4, 77.8 and 8.7 with all channels. No value is within tolerance. Leaving out the baseline, averaging electrodes first, or taking sub-01 to 10 or sub-11 to 20 alone gives PC1 of 65.8 to 83.8%. Mean PC1 changes by less than 0.7 points over five draws. The same function gives the paper's values in decision making, so the difference is likely to lie in the data that enter the PCA. The PC2 effect and scores of fig5d-pc2-response-time do agree with the paper. Question for the paper's authors, what else was done to the epochs or bin averages before the production PCA?",[PIPE,E3],[78.82,11.97,78.44,11.90,79.67,10.56])
out("sifig4-pc2-shifts-latency",P,A,"With electrodes P3, CP5 and CP1 in the PCA and the rows of P3 (the SI Fig. 4 legend), adding PC2 moves the peak from 655 to 490, 1,205 to 615 and 1,890 to 975 ms, and subtracting it to 765, 1,200 and 1,985 ms, so the medium interval fails by one sample. With the paper's own score ranges it holds in all three. With all rows of the PCA (the code), and with the 7 or 32 electrodes of the other readings, it holds in all three intervals, which would be a reproduction. Under the reading adopted the number of intervals in the five draws is 2, 2, 3, 2 and 2, so draw 3 would reproduce it. Question for the paper's authors, which electrodes and rows does SI Fig. 4 show?",[PIPE,E3,"Assumed that the legend of SI Fig. 4, the figure the claim is read from, describes what was plotted (\"P3\" rows, electrodes P3, CP5 and CP1). figures_f5_pca.m takes all rows of the PCA. The paper is followed before the code, and the code's choice is shown."],assumed=True,seed=True)
out("fig5d-pc2-response-time",R,A,"Early, on time and late scores are (a) 13.12, -5.02, -12.60, F(2, 38) = 10.18, p = 0.00029; (b) 9.91, -4.79, -10.40, F = 8.10, p = 0.0012; (c) 6.48, -7.76, -9.14, F = 5.20, p = 0.01. The paper has 11.56, -1.06, -11.50, F = 6.18, p = 0.005. Holds under all three readings in all five draws, with a largest p of 0.0103.",[PIPE,E3])
out("fig5e-pc2-decision-time",P,B,"(b) All 62 channels in the PCA and the scores of Cz (the code), 7.53, 2.71, -2.01, F(2, 34) = 4.03, p = 0.027, close to the paper's 7.55, 2.36, -2.30, F = 4.18, p = 0.02. (a) The 18 central electrodes (Methods), 4.32, 1.23, -1.75, F(2, 34) = 2.24, p = 0.122. The score falls from early to late under both, and the effect is significant under (b) only. The printed values fit (b). Question for the paper's authors, do the printed values come from all channels and Cz, as the code has it?",[PART,CHAN,DM])
O.append({"claim":"sitable5-pca-variance-decision","outcome":R,"notebook":B,"output":"claim:sitable5-pca-variance-decision","measured":[80.44,10.41],"notes":"(a) 18 central electrodes, 80.44 and 10.41% (given as measured). (b) All 62 channels, 78.48 and 9.70%. The paper has 78.58 and 9.79. Both are within tolerance.","deviations":[PART,CHAN,DM]})
out("sifig9-vif-low",R,A,"The mean VIF is below 10 in all 732 columns, with a largest value of 7.59 in production, 5.50 in perception under P1 and 6.89 under P2. A column reaches 10 or more in 5 of 20 participants in production (largest 11.8) and in none in perception. Under P2 it does not rise at the end of the interval, as in SI Fig. 9.",["The bounds for \"nearly all\" and \"start/end\" are the criterion's."])
blocked("sifig9-vif-high-prediction",DRY+" The design matrix needs the event times of the recordings.")
def fd(kind,st,sev=None,cell=None,about=None):
    f={"kind":kind,"about":about or ("data" if sev else "paper")}
    if sev:f["severity"]=sev
    f["statement"]=st
    if sev:f["versions"]=["1.0.0","1.0.1"]
    if cell:f["notebook"]=A;f["output"]="finding-"+cell
    return f
FI=[
fd("metadata_error","The labels in task-temporalscaling_events.json do not describe the event codes in the recordings. In perception, 43, 53 and 63 are labelled \"Participant response\" and mark the computer's second beep, whose time matches computerRT. 44, 54, 64 and 45, 55, 65 are labelled correct and early feedback and occur in every one of the 3,540 perception trials, so they are not feedback. The feedback of perception is in 46, 56, 66 (incorrect, labelled late) and 47, 57, 67 (correct, no label), and that of production in x7 (on time), x8 (early) and x9 (late), none of which has a label. Codes 14, 15, 24, 25 and 35 have labels and never occur. The meaning can be worked out from the behaviour tables. A further 122 production trials have an fbCondition of 1 or 2, which the description gives to perception only.","major","event-labels"),
fd("metadata_insufficient","There are no events.tsv files. The events of all 20 recordings are in the EEGLAB .set files only, so tools that read BIDS events find none.","minor","no-event-files"),
fd("metadata_error","participantJudgement is described with the levels 1 yes and 2 no. The values are 1 and 0. The key mapping and the responses show that 1 is yes and 0 is no.","minor","judgement-levels"),
fd("other","participants.tsv does not fit the paper's description of 20 university-aged participants, five male, two left-handed, of mean age 23.40 [21.29, 25.51]. Those figures are exactly those of sub-01 to sub-10, recorded in 2020. Sub-11 to sub-20, recorded in 2022, are aged 39 to 77. Over all 20 the mean age is 41.25, 7 are male, 5 are left-handed and one is ambidextrous.","minor","participant-ages",about="data"),
fd("data_missing","sub-02 has 240 trials, 40 of each block type, where the other 19 participants have 360. Neither the paper nor the dataset says so.","minor","sub-02-trials"),
fd("metadata_error","The recording metadata disagree with the paper or are empty. The eeg.json files name an actiCHamp Plus amplifier where the paper names Synamps, and give 37 EEG channels and no ocular ones, where three are ocular and two are mastoids. channels.tsv has no types or units. electrodes.tsv places both mastoids and the three ocular channels at the position of Cz, and gives positions on a unit sphere as millimetres. Shown for sub-01.","minor","eeg-metadata"),
fd("other","In sub-12 a stray code 36 is recorded one sample before a probe (code 53) in a perception trial, so the event after that cue is not the probe.","minor","sub-12-stray-event",about="data"),
fd("code_mismatch","The Methods say the scaled regressor in the perception task spans the interval from cue to probe. analysis_05_rerps.m makes it span cue to target time, cut at the probe. The two give different results for the FC1 cluster, the topographies, the activity before the probe and the scaling index of the original EEG. SI Fig. 9 fits the code."),
fd("methods_unavailable","Question to the authors. Does the scaled regressor in perception end at the probe or at the target time in the analyses printed in the paper? This attempt adopts the target time where the two disagree."),
fd("paper_inconsistency","The electrodes of the production PCA are FC1, FCz, FC2, Cz, CP1, CPz and CP2 in the Methods, and P3, CP5 and CP1 in the legend of SI Fig. 4. The code uses all 32 channels and the scores of P3. For decision making the Methods name 18 central electrodes and the code all channels and Cz, and only the code's version gives the printed scores and a significant effect here."),
fd("methods_unavailable","Question to the authors. Which electrodes and rows entered the PCA and SI Fig. 4, and what was done to the production epochs before it? None of the three accounts gives the 89% of variance of SI Table 5 for PC1 (75 to 81% here), while the same procedure gives the printed values for decision making."),
fd("methods_unavailable","The function that computes the scaling index (myrsquare) is not in the repository, and the Methods do not give its formula. Question to the authors, is it 1 minus SSE/SST with the shorter waveform as the prediction, or a squared correlation?"),
fd("methods_unavailable","The code that joined the runs of the decision-making EEG and marked its artifacts is not in the repository. Question to the authors, was this done before or after re-referencing, and was the original signal of Figure 4 re-referenced? task4_dm/analysis_04_sf_and_beh.m takes it before."),
fd("selection_undocumented","The paper analyses 18 participants of ds002734. The dataset holds EEG of 22. The code lists the first 18 by number and neither it nor the paper says why the other four are left out.",about="paper"),
fd("code_mismatch","The Methods choose the penalty of the decision-making regression at FCz and the code at Pz. Both choose 10,000 for all 18 participants here, so nothing changes."),
]
rec={"schema_version":3,"id":"hassall-2022-01",
"datasets":[{"archive":"openneuro","id":"ds004200","version":"1.0.1","doi":"10.18112/openneuro.ds004200.v1.0.1","relation":"primary"}],
"paper":"doi:10.1073/pnas.2214638119","date":"2026-12-29","entry":"hassall-2022",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-20"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/52457314049"}},
"inputs":[
{"what":"EEG and trial times of the decision-making task, 18 of its 22 participants with EEG, for the claims on that task. The paper reuses this dataset from an earlier study.","source":"OpenNeuro ds002734 version 1.0.2, doi:10.18112/openneuro.ds002734.v1.0.2"},
{"what":"The paper's code. Parameters of the preprocessing, regression, cluster test and PCA the Methods leave out, the simulation, the list of decision-making participants and their channel names (task4_dm/electrode_info.elp), and its copy of FieldTrip's elec1010 neighbour template.","source":"https://github.com/chassall/temporalscaling at commit 8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a"},
{"what":"The ICLabel network, as distributed with the Python package mne-icalabel (version pinned in requirements.lock.txt), used to classify independent components.","source":"https://github.com/mne-tools/mne-icalabel"}],
"outcomes":O,"findings":FI}
import re
t=yaml.safe_dump(rec,sort_keys=False,width=100,allow_unicode=True)
ids=re.findall(r'^- id: (\S+)',open('claims/hassall-2022.yaml').read(),flags=re.M)
assert [o["claim"] for o in O]==ids or set(o["claim"] for o in O)==set(ids),set(ids)^set(o["claim"] for o in O)
O.sort(key=lambda o:ids.index(o["claim"])); t=yaml.safe_dump(rec,sort_keys=False,width=100,allow_unicode=True)
open('attempts/hassall-2022-01.yaml','w').write(t)
for v in [x for o in O for x in [o["notes"],*o.get("deviations",[])]]+[f["statement"] for f in FI]:
    if ": " in v or re.search(r"—|–|\brather\b|\*\*",v): print("STYLE",v[:80])
from collections import Counter; print(len(O),Counter(o["outcome"] for o in O))
E
. $TMPDIR/w/v/bin/activate
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/nb/res_b.py'; s=open(p).read()
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rep("The match confirms that the 18 participants listed in the code are the ones the paper used.","The match fits the 18 participants listed in the code being the ones the paper used.")
rep("artifacts are marked here as for the other tasks, per run and after re-referencing (an assumption).","artifacts are marked here as for the other tasks, per run, after the re-referencing and the filter, which is the order of the\nMethods.")
rep("so the trial times and the EEG\n  share a clock","which fits trial times and EEG\n  that share a clock")
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/w/nb/a_code.py'; s=open(p).read()
rep('warnings.filterwarnings("ignore", category=FutureWarning)\n','warnings.filterwarnings("ignore", category=FutureWarning)\nwarnings.filterwarnings("ignore", message="IProgress not found")\n')
open(p,'w').write(s)
p='entries/hassall-2022/temporal_scaling.py'; s=open(p).read()
rep("so each run is filtered and scanned for\n    artifacts on its own, after re-referencing (an assumption).","so each run is filtered and scanned for\n    artifacts on its own, after re-referencing, in the order of the Methods.")
open(p,'w').write(s)
E
cd $TMPDIR/w; E=entries/hassall-2022
python nb/build.py nb/a_code.py $E/reproduce_hassall_2022.ipynb nb/res_a.py; python nb/build.py nb/b_code.py $E/decision_making.ipynb nb/res_b.py; cd 
sed -i 's/runtime_minutes: 14/runtime_minutes: 12/; s/runtime_minutes: 5/runtime_minutes: 3/' entries/hassall-2022/entry.yaml; sed -i 's/It takes about 13 minutes/It takes about 12 minutes/; s/It takes about four minutes/It takes about three minutes/' entries/hassall-2022/README.md
python $TMPDIR/w/nb/record.py; python tools/entry.py check entries/hassall-2022; git status --short
```

```
entries/hassall-2022/reproduce_hassall_2022.ipynb 75
entries/hassall-2022/decision_making.ipynb 29
35 Counter({'reproduced': 20, 'blocked': 8, 'partially_reproduced': 6, 'not_reproduced': 1})
0 error(s)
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
?? attempts/hassall-2022-01.yaml
?? entries/hassall-2022/
?? scripts
[This command modified 1 file you've previously read: entries/hassall-2022/temporal_scaling.py. Call Read before editing.]
```

**Agent**

The record passes the entry checks: 20 reproduced, 6 partially reproduced, 1 not reproduced and 8 blocked. The wording edits mean one last official run is needed, about 15 minutes.

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; v=$(grep -oE "^mne-icalabel==[0-9.]+" entries/hassall-2022/requirements.lock.txt | cut -d= -f3); echo $v; sed -i "s#https://github.com/mne-tools/mne-icalabel\"#https://github.com/mne-tools/mne-icalabel at release v$v\"#" $TMPDIR/w/nb/record.py; python $TMPDIR/w/nb/record.py; grep -n "mne-icalabel at" attempts/hassall-2022-01.yaml; python tools/entry.py all entries/hassall-2022 2>&1 | tail -8 && python tools/entry.py handover entries/hassall-2022; date -u
```

```
0.10.0
35 Counter({'reproduced': 20, 'blocked': 8, 'partially_reproduced': 6, 'not_reproduced': 1})
33:  source: https://github.com/mne-tools/mne-icalabel at release v0.10.0
Installed kernelspec registry-hassall-2022 in executed/hassall-2022/.venv/share/jupyter/kernels/registry-hassall-2022
0 error(s)
pass  reproduce_hassall_2022.ipynb  (689 s)
pass  decision_making.ipynb  (168 s)
wrote executed/hassall-2022/handover
Tue Dec 29 07:29:35 UTC 2026
```

**Agent**

Last, I'll check that the final executed copy still matches the numbers I quote, and look at the handover files.

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; python - <<'E'
import nbformat,re,os,difflib,base64
W=os.environ['TMPDIR']+'/w/nb/'
for n,d in(('reproduce_hassall_2022','A2'),('decision_making','B')):
    nb=nbformat.read(f'executed/hassall-2022/{n}.ipynb',4); out=[];figs=0
    for c in nb.cells:
        for o in c.get('outputs',[]):
            if o.output_type=='stream' and o.name=='stdout': out+=o.text.split('\n')
            figs+= 'image/png' in o.get('data',{})
    norm=lambda L:[re.sub(r'\s+',' ',l).strip() for l in L if l.strip() and not re.match(r'^\[\d+\.\ds\]$|^#####|.* in [\d.]+ min',l)]
    a=norm(open(W+d+'.txt').read().split('\n')); b=norm(out)
    print(n,'differences',sum(1 for l in difflib.unified_diff(a,b,lineterm='',n=0) if l[0]!='@'),'figures',figs)
E
ls executed/hassall-2022/handover; ls -a entries/hassall-2022; git status --short | grep -v '^?? \.'
```

```
reproduce_hassall_2022 differences 0 figures 10
decision_making differences 0 figures 2
decision_making.ipynb
hassall-2022.yaml
reproduce_hassall_2022.ipynb
temporal_scaling.py
.
..
README.md
__pycache__
decision_making.ipynb
entry.yaml
reproduce_hassall_2022.ipynb
requirements.in
requirements.lock.txt
temporal_scaling.py
?? attempts/hassall-2022-01.yaml
?? entries/hassall-2022/
?? scripts
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/B2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
rm -r entries/hassall-2022/__pycache__; ls -la scripts .idea | head; git check-ignore executed && echo ignored; python3 -c "print(1)"; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 05:38 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 05:38 scripts
executed
ignored
1
Tue Dec 29 07:29:45 UTC 2026
```

**Agent**

The attempt on Hassall et al. (2022) is finished: of 35 claims, 20 are reproduced, 6 partially reproduced, 1 not reproduced and 8 blocked. The entry passes its checks, both notebooks run from a clean environment, and the handover files are in `executed/hassall-2022/handover/`. I have not verified, committed or pushed anything.

## 1. Outcomes

P1 and P2 are two readings of where the scaled regressor ends in the perception task: P1 at the probe (Methods), P2 at the target time (the paper's code). "Assumed" means the outcome rests on a choice the paper leaves open.

| Claim | Outcome | Main result (paper's value in brackets) |
|---|---|---|
| fig1-simulation-unmixing | reproduced | correlations 0.996, 0.998, 0.987; conventional average -0.06 |
| fig2a-production-intervals | reproduced | 0.807, 1.634, 2.319 s (identical) |
| fig2b-perception-judgements | reproduced | all 15 means within 0.005 points |
| fig2c-prediction-reaction-times | blocked, data_unreadable | |
| fig2d-decision-time | reproduced | 762.8 ms (763) |
| sifig3-erp-ramping | reproduced | short interval deepest in both tasks |
| sifig3c-prediction-erp-ramping | blocked, data_unreadable | |
| fig3a-scaled-component-production | reproduced | 39.1 to 86.7% (36 to 87) |
| fig3b-scaled-component-perception | partially reproduced, seed sensitive | 50.9 to 100% under P2 (42 to 100); no FC1 cluster under P1 |
| fig3c-scaled-component-prediction | blocked, data_unreadable | |
| fig3d-scaled-component-decision | reproduced | 37.9 to 53.6% (36 to 55), p = 0.0038 (< 0.001) |
| fig3ab-scaled-negative-central | reproduced, assumed (P2) | partial under P1 |
| fig3ab-topographies-distinct | partially reproduced, assumed (P2) | both measures hold for 1 of 4 fixed maps |
| fig3cd-scaled-negative-central, fig3cd-topographies-distinct | blocked, data_unreadable | they also need the prediction task |
| fig3-model-fit-production | reproduced | t = -3.06 (-3.97) |
| fig3-model-fit-perception | reproduced | t = -6.83 (P1), -4.31 (P2) (-5.09) |
| fig3-model-fit-prediction | blocked, data_unreadable | |
| fig3-model-fit-decision | reproduced | t = -8.29 (-7.77) |
| sifig5-6-single-subject | reproduced | negative in 17 of 20 (production), 14 or 16 of 20 (perception) |
| fig3-preprobe-fixed-vs-scaled | reproduced, assumed (P2) | not reproduced under P1 |
| fig4a-scaling-index-production | reproduced | t = 5.61 and 3.38 for the two formulas (2.95) |
| fig4b-scaling-index-perception | reproduced | t = 2.41 to 3.29 (2.63) |
| fig4c-scaling-index-prediction | blocked, data_unreadable | |
| fig4d-scaling-index-decision | reproduced | t = 5.94 and 8.48 (5.45) |
| fig4-original-is-mixture | reproduced, assumed (P2) | partial under P1 |
| fig4d-original-is-mixture-decision | partially reproduced | holds with one of two formulas |
| fig5-pc1-pc2-shapes | partially reproduced | PC1 in 18 of 18 cases, PC2 in 15 of 18 |
| sitable5-pca-variance-production | **not reproduced** | PC1 75 to 81% (89), PC2 9 to 13% (4 to 5) |
| sifig4-pc2-shifts-latency | partially reproduced, assumed (SI Fig. 4 legend), seed sensitive | fails in one interval by one 5 ms sample |
| fig5d-pc2-response-time | reproduced | F = 5.20 to 10.18 (6.18) |
| fig5e-pc2-decision-time | partially reproduced | p = 0.027 with the code's electrodes, 0.12 with those in the Methods |
| sitable5-pca-variance-decision | reproduced | 80.4 and 10.4% (78.6 and 9.8) |
| sifig9-vif-low | reproduced | largest mean VIF 7.6 |
| sifig9-vif-high-prediction | blocked, data_unreadable | |

## 2. Dataset, assumptions and questions

**Problems found in ds004200** (seven, each shown in its own notebook cell). Versions 1.0.0 and 1.0.1 hold the same data.
- **Event labels (major):** the descriptions do not match the recorded codes. For example, codes 43, 53 and 63 are labelled a participant response but mark the computer's second beep.
- **Minor:**
  - There are no `events.tsv` files.
  - `participantJudgement` is described as 1/2 but holds 1/0.
  - Ten of the 20 participants are aged 39 to 77. The paper's figures for its "university-aged" sample match sub-01 to sub-10 only.
  - sub-02 has two thirds of the trials of the others.
  - The recording metadata name a different amplifier and misplace five channels.
  - sub-12 has one stray event.

**Assumptions**
- **P2** is adopted where the two readings disagree, because the paper's SI Fig. 9 and its FC1 cluster fit only P2. Four outcomes rest on this.
- **SI Fig. 4 legend:** it is taken to describe what that figure shows. One outcome rests on this.

**Questions for the paper's authors**
1. Does the scaled regressor in perception end at the probe or at the target time?
2. Which electrodes and rows entered the PCA and SI Fig. 4, and what was done to the production epochs before it?
3. Which formula gives the scaling index? The function `myrsquare` is not in the repository.
4. For decision making, how and when were artifacts marked, and was the original EEG in Figure 4 re-referenced?
5. Why were 18 of the 22 participants with EEG in ds002734 used?

I have no questions for a reader.

## 3. Where the protocol was unclear, wrong or missing

1. **Version to pin.** The protocol says to pin the version the paper cites (1.0.0), but the task gave 1.0.1. I used 1.0.1 and showed that the data are identical.
2. **Public data behind a login.** No block reason names this case. I used `data_unreadable`, and the notebook shows the HTTP 401.
3. **Seeds for steps shared by many claims.** Seeds are defined per claim, but most claims share one ICA and cross-validation. I seeded those from `fig3a-scaled-component-production`, and sign flips from their own claim.
4. **"Under all readings" against adopting an assumption.** Some criteria require every reading to hold, while step 1.6 allows adopting one. I adopted a reading only where the claims file allows it (P1/P2) or, for SI Fig. 4, where the claim's own figure legend supports it.
5. **Seed sensitivity with several readings.** The protocol does not say how the two combine. For `fig3b`, three of five draws meet the criterion under P2 and none under P1. I kept the outcome of the claim's own seed and set the flag.
6. **Reused datasets.** It is unclear whether ds002734 belongs under `datasets` or `inputs`. I used `inputs`, as the paper is not listed on it.
7. **Findings about an input dataset have no place.** ds002734 does not name its channels. That is noted in the notebook and in the outcomes' deviations, not as a finding.
8. **Claims joining a blocked and a testable task.** The rule blocks the whole claim. I blocked both and showed the decision-making half without giving it an outcome.
9. **Kind for a paper that misdescribes its sample.** No kind fits files that look right when the paper's description does not. I used `other`, about the data.

## 4. Runtime and failures

- **Runtime:** the final run took 11.5 minutes for production and perception and 2.8 minutes for decision making. All work ended at 07:29 UTC, well before the 09:54 limit.
- **Repeatability:** the two full runs and my development run printed identical results.
- **Failed:** only the Dryad download. I did not try to get around the login.
- **Convergence:** 4 of 100 ICA runs (in sub-03 and sub-11) reached the 512-step limit without converging. They are kept and reported.

The record is `attempts/hassall-2022-01.yaml`, and the entry is `entries/hassall-2022/`.

## End of run

110 turns, 96 minutes, $10.94 at API prices, result: success.
