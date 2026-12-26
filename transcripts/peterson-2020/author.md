# peterson-2020 · author · run 51927539967

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper claims entries docs docs/archives entries/fouke-2025 tools; wc docs/*.md README.md
```

```
Sat Dec 26 09:33:53 UTC 2026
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
paper
papers
pnpm-lock.yaml
protocol.lock
[... 1297 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "claims/peterson-2020.yaml"
}
```

```
1	# Claims for Peterson, Galván, Hernández & Spies (2020), Heliyon 6(3):e03425, "A feasibility
2	# study of a complete low-cost consumer-grade brain-computer interface system", on
3	# OpenNeuro ds003810.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC7056654), in
8	# paper/10.1016-j.heliyon.2020.e03425.txt: abstract, all sections, figure legends (Figures 1 to
9	# 11). The paper has no tables and states that no additional information is available, so there
10	# is no supplement. No PDF was supplied, so the figures could not be read. Values shown only in
11	# figures (per-subject accuracies in Figure 9, maps in Figure 10, KVIQ-10 scores, R and p in
12	# Figure 11) are not known here.
13	#
14	# Code read.
15	# C1 github.com/vpeterson/MI-OpenBCI, commit 57b4c04fd9f3d02bac85380cd86ddbad74973000, the
16	#    repository the paper links. Read: Matlab files (EEG and EMG processing), OpenViBE scenario
17	#    and Lua stimulator, README and general information notes. It also holds raw EEG and EMG
18	#    recordings, which were not opened. It has no code for CSP, PFBCSP, PTFBCSP, the
19	#    cross-validation, the maps or the KVIQ correlation.
20	# C2 The RCSP toolbox of F. Lotte (GPL version, files dated 2010-10-28), which the paper names
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md docs/design.md; cat papers/datasets/peterson-2020.yaml; ls papers questions | head -20; ls papers/author-notes; ls docs/agents; nproc; free -g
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
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml README.md requirements.in; cat ../../attempts/fouke-2025-01.yaml; head -80 omr.py
```

```
<persisted-output>
Output too large (42.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba3bafcc-89b1-4a0e-826d-107edc295337/tool-results/bmx7xt28v.txt

Preview (first 2KB):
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
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for c in nb['cells']:
    print('=====',c['cell_type'],c.get('id'),c['metadata']); s=''.join(c['source']); print(s[:1500])
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'entries/fouke-2025/reproduce_fouke_2025.ipynb'
```

**Agent calls Bash**

```bash
sed -n 1,140p README.md; python tools/entry.py --help; wc -l tools/entry.py
```

```
Exit code 1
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
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
t=open('paper/10.1016-j.heliyon.2020.e03425.txt').read()
i=t.find('Materials'); print(len(t)); print(t[7000:33000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
t=open('paper/10.1016-j.heliyon.2020.e03425.txt').read()
print(t[33000:62000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1,330p attempts/fouke-2025-01.yaml; cat entries/fouke-2025/requirements.in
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
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for c in nb['cells'][:14]+nb['cells'][-3:]:
    print('=====',c['cell_type'],c.get('id'),c['metadata']); s=''.join(c['source']); print(s[:1800])
E
python tools/entry.py --help; wc -l tools/entry.py; cat docs/agents/author.md
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
===== markdown 55a2264c {}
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

[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds003810", tag: "2.0.2") { tag created description { Name DatasetDOI License ReferencesAndLinks HowToAcknowledge Authors } files(recursive: true) { filename size annexed id urls } } dataset(id:"ds003810"){ snapshots{tag created} } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json","user-agent":"python"})
d=json.load(urllib.request.urlopen(r))
d=d['data'];print(d['dataset']);s=d['snapshot'];print(s['description'],s['created'])
json.dump(s['files'],open('files.json','w')) if 0 else None
for f in s['files']: print(f['filename'],f['size'],f['annexed'],f['id'],len(f['urls']))
import re
for f in s['files']:
    if '/' not in f['filename'] and not f['filename'].endswith('CHANGESx'): print('#####',f['filename']); print(urllib.request.urlopen(f['urls'][0]).read().decode()[:4000])
E
python3 $TMPDIR/ls.py
```

```
{'snapshots': [{'tag': '1.0.0', 'created': '2021-08-25T23:37:35.000Z'}, {'tag': '1.0.1', 'created': '2021-11-09T19:10:35.000Z'}, {'tag': '2.0.0', 'created': '2021-11-09T19:10:35.000Z'}, {'tag': '2.0.1', 'created': '2021-11-09T19:10:35.000Z'}, {'tag': '2.0.2', 'created': '2021-11-09T19:10:35.000Z'}]}
{'Name': 'Motor Imagery vs Rest - Low-Cost EEG System', 'DatasetDOI': 'doi:10.18112/openneuro.ds003810.v2.0.2', 'License': 'CC0', 'ReferencesAndLinks': ['https://www.sciencedirect.com/science/article/pii/S240584402030270X'], 'HowToAcknowledge': "@article{peterson2020feasibility, title={A feasibility study of a complete low-cost consumer-grade brain-computer interface system}, author={Peterson, Victoria and Galv{'a}n, Catalina and Hern{'a}ndez, Hugo and Spies, Ruben}, journal={Heliyon}, volume={6}, number={3}, pages={e03425}, year={2020}, publisher={Elsevier} }", 'Authors': ['Victoria Peterson', 'Catalina Maria Galvan', 'Hugo Sacha Hernadez', 'Ruben Spies']} 2021-11-09T19:10:35.000Z
CHANGES 241 False 2f7b037366ec005ecd7f25cf550bb118ffbd6e87 1
README 821 False 7b8bfbb0e96c2cf7b72cffa62a48253a964e814d 1
dataset_description.json 818 False 7ea9b49db3fe1e829c9cd390ffa41b0e462e1847 1
.gitattributes 284 False f4b5faabcd70025b58df65a8077562d51ee70247 1
participants.json 609 False 8c8ee03c4ab866db35f2e4ee91052e31f32840b6 1
participants.tsv 191 False cf96ee5b0f1721c4c787221a2b2648d17ee1333f 1
task-MIvsRest_channels.json 101 False 112754dda71e71016812035aa78d42ae633380df 1
task-MIvsRest_channels.tsv 242 False e75f381c9968dd02cfaa8cf40bcdd24bdcb4863c 1
task-MIvsRest_events.json 423 False d4b263a18f9219a8aa192b6591f764679117ab50 1
sub-12/eeg/sub-12_task-MIvsRest_run-0_channels.tsv 242 False c1cb0b26542ae96df8aec8722d4cd1d5b867dba7 1
sub-12/eeg/sub-12_task-MIvsRest_run-0_eeg.edf 491216 True MD5E-s491216--38249eab605c647420c60ddbf977a6b0.edf 1
sub-12/eeg/sub-12_task-MIvsRest_run-0_eeg.json 386 False ff89a661b8622c624ad4685ad4b3d8d5285ca1b7 1
sub-12/eeg/sub-12_task-MIvsRest_run-1_channel
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; which uv python3; uv venv -q dev --python 3.12 && uv pip install -q --python dev/bin/python mne numpy scipy pandas matplotlib fsspec aiohttp requests nbformat && cat > look.py <<'E'
import json,urllib.request,io
q='{ snapshot(datasetId: "ds003810", tag: "2.0.2") { files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json","user-agent":"python"})
F={f['filename']:f for f in json.load(urllib.request.urlopen(r))['data']['snapshot']['files']}
g=lambda n: urllib.request.urlopen(F[n]['urls'][0]).read()
nb=json.loads(g('Code/Demo_datause.ipynb'))
for c in nb['cells']:
    print('==',c['cell_type']);print(''.join(c['source'])[:1500])
    for o in c.get('outputs',[]): print('  >>',str(o.get('text',o.get('data',{}).get('text/plain')))[:900])
for n in ['sub-02/eeg/sub-02_task-MIvsRest_run-%d_eeg.json'%i for i in range(3)]+['sub-02/eeg/sub-02_task-MIvsRest_run-1_channels.tsv']: print(g(n).decode())
b=g('sub-02/eeg/sub-02_task-MIvsRest_run-1_eeg.edf')
print(F['sub-02/eeg/sub-02_task-MIvsRest_run-1_eeg.edf']['urls'])
print(b[:256]); ns=int(b[252:256]); h=b[256:256+ns*256]
o=0
for nme,w in [('label',16),('trans',80),('dim',8),('pmin',8),('pmax',8),('dmin',8),('dmax',8),('pre',80),('ns',8)]:
    print(nme,[h[o+i*w:o+(i+1)*w].decode().strip() for i in range(ns)]); o+=ns*w
E
dev/bin/python look.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; C=57b4c04fd9f3d02bac85380cd86ddbad74973000; curl -s "https://api.github.com/repos/vpeterson/MI-OpenBCI/git/trees/$C?recursive=1" | python3 -c "
import json,sys
d=json.load(sys.stdin); print(d.get('truncated'))
for t in d['tree']:
    if t['type']=='blob': print(t.get('size'),t['path'])"
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
== markdown
## Example how to use the MIOpenBCI data
== code
import mne
import mne
import matplotlib.pyplot as plt
import os
import pandas as pd
== markdown
### Get the participants' info
== code
DATA_PATH = '../BIDS/'
#get all subject list
participants_info = pd.read_csv(DATA_PATH + 'participants.tsv', sep='\t')
participants = participants_info.participant_id.tolist()
== markdown
### Get the edf file for each participant
#### Here we do it only for one participant
[... 162 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p code; python3 - <<'E'
import urllib.request,urllib.parse
C='57b4c04fd9f3d02bac85380cd86ddbad74973000'
fs="""README.md
EEG data/EEG general info
EEG data/Raw data/Format info
EMG Data/EMG general info
Matlab files/EEG processing/ExtractTrialsMI.m
Matlab files/EEG processing/GenerateData.m
Matlab files/EMG processing/ConvertEMGFiles.m
Matlab files/EMG processing/DetectEMGActivation.m
Matlab files/EMG processing/EMGdetect.m
Matlab files/EMG processing/EnvelopeEMG.m
Matlab files/EMG processing/ExtractRestEMG.m
Matlab files/EMG processing/ExtractTrialsEMG.m
Matlab files/EMG processing/filterRawEMG.m
OpenViBe Scenarios/motor-imagery-bci-graz-stimulator.lua
OpenViBe Scenarios/Channels-names""".split('\n')
for f in fs:
    print('#######',f); print(urllib.request.urlopen('https://raw.githubusercontent.com/vpeterson/MI-OpenBCI/'+C+'/'+urllib.parse.quote(f)).read().decode('latin1'))
for s in ('S02','S13'):
    r=urllib.request.Request('https://raw.githubusercontent.com/vpeterson/MI-OpenBCI/'+C+'/EMG%20Data/'+s+'/OpenBCI-RAW-'+s+'_S1R1.txt',headers={'Range':'bytes=0-1500'})
    print(urllib.request.urlopen(r).read().decode())
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.github.com/repos/vpeterson/gsda/git/trees/ff7c693298c6fa6d40e13fe126e57e0cf6924fc9?recursive=1" | python3 -c "
import json,sys,urllib.request,urllib.parse
d=json.load(sys.stdin)
for t in d['tree']:
    if t['type']=='blob': print(t.get('size'),t['path'])
for t in d['tree']:
    if t['type']=='blob' and (t['path'].endswith('.m') or 'README' in t['path']) and t['size']<20000:
        print('#######',t['path']); print(urllib.request.urlopen('https://raw.githubusercontent.com/vpeterson/gsda/ff7c693298c6fa6d40e13fe126e57e0cf6924fc9/'+urllib.parse.quote(t['path'])).read().decode('latin1'))
" > gsda.txt; head -40 gsda.txt; wc gsda.txt
```

```
####### README.md
# MI-OpenBCI
You will find here the raw EEG and EMG data acquired by using the OpenBCI kit, as well as the  OpenViBE scenarios and the Matlab Codes used for the protocol display and post-processing, respectively.

# Database
The clean database, ready to use for further decoding algorithms can be found [here](https://github.com/ProMABLab/Database-MIOpenBCI).

# Paper Citation
If you use the dataset or any function provided here, please cite the following work:

@article{peterson2020feasibility,
  title={A feasibility study of a complete low-cost consumer-grade brain-computer interface system},
  author={Peterson, Victoria and Galv{\'a}n, Catalina and Hern{\'a}ndez, Hugo and Spies, Ruben},
  journal={Heliyon},
  volume={6},
  number={3},
  pages={e03425},
  year={2020},
  publisher={Elsevier}
}
[... 674 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

The files are all listed. S13's EMG is public in the authors' repository, but its EEG cue times aren't, which matters for the EMG claim. Next I'm reading the GSDA code.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
t=open('gsda.txt').read()
parts=t.split('####### ')
for p in parts:
    n=p.split('\n')[0]
    if n in('BasicLDA.m','BestBeta.m','Example_sda_gsda.m','LDAClassify.m','README.md','gslda.m','kld.m','compare.m','spasm/center.m','spasm/normalize.m','spasm/larsen.m'): print('#######',p)
E
```

```
####### BasicLDA.m
function classmode = BasicLDA(X,label)
% Standard Linear Discriminant Analysis (Training)
%
% X         -- data matrix with samples in rows and features in columns
% label     -- label of each sample in each row  1~n
% classmode -- classifier parameters
% 
% 
% Yu Zhang, RIKEN & ECUST, 2012.01.17
%--------------------------------------------------------------------
% NOTE:
% THIS FUNCTION IS PART OF THE TOOLBOX STASTDAforERP_Demo. 
% you can download the full toolbox from 
%https://www.mathworks.com/matlabcentral/fileexchange/47527-stdaforerp-demo-zip?focused=3832436&tab=function
%---------------------------------------------------------------------

if ~isempty(label(label==-1))
   error('The class lable can not be negative but must be positive');
end
[... 795 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import urllib.request,json
for u in ["https://api.github.com/repos/NiCALab-IMAL/Database-MIOpenBCI/git/trees/HEAD?recursive=1","https://api.github.com/repos/NiCALab-IMAL/Database-MIOpenBCI/commits?per_page=3"]:
    d=json.load(urllib.request.urlopen(u))
    if 'tree' in d: print([ (t['path'],t.get('size')) for t in d['tree']][:80])
    else: print([(c['sha'],c['commit']['author']['date']) for c in d])
print(urllib.request.urlopen('https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/HEAD/README.md').read().decode()[:4000])
E
grep -il kviq paper/* ; cat questions/README.md 2>/dev/null | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > load.py <<'E'
import json,urllib.request,io,re,numpy as np,hashlib,pickle
from concurrent.futures import ThreadPoolExecutor
q='{ snapshot(datasetId: "ds003810", tag: "2.0.2") { files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json","user-agent":"python"})
F={f['filename']:f for f in json.load(urllib.request.urlopen(r))['data']['snapshot']['files']}
g=lambda n: urllib.request.urlopen(F[n]['urls'][0]).read()
def edf(b):
    ns=int(b[252:256]);nr=int(b[236:244]);dur=float(b[244:252]);hl=int(b[184:192]);h=b[256:hl];o=0;H={}
    for n,w in [('label',16),('trans',80),('dim',8),('pmin',8),('pmax',8),('dmin',8),('dmax',8),('pre',80),('ns',8)]:
        H[n]=[h[o+i*w:o+(i+1)*w].decode('latin1').strip() for i in range(ns)];o+=ns*w
    n=np.array(H['ns'],int);rec=n.sum();a=np.frombuffer(b[hl:],'<i2')
    extra=len(a)-nr*rec
    a=a[:nr*rec].reshape(nr,rec);c=np.r_[0,np.cumsum(n)];X=[];ev=[]
    for i,l in enumerate(H['label']):
        s=a[:,c[i]:c[i+1]]
        if 'Annot' in l:
            for k in range(nr):
                for tal in s[k].tobytes().split(b'\x00'):
                    m=re.match(rb'([+-][\d.]+)(?:\x15([\d.]+))?\x14(.*)\x14$',tal,re.S)
                    if m:
                        for x in m[3].split(b'\x14'):
                            ev.append((float(m[1]),m[2],x.decode(),k))
        else:
            pm,pM,dm,dM=[float(H[z][i]) for z in('pmin','pmax','dmin','dmax')]
            X.append((s.ravel()-dm)*(pM-pm)/(dM-dm)+pm)
    return dict(X=np.array(X),ev=ev,ch=[l for l in H['label'] if 'Annot' not in l],fs=n[0]/dur,nr=nr,start=b[168:184].decode(),extra=extra,dims=set(H['dim']),pre=set(H['pre']))
if __name__=='__main__':
    names=sorted(n for n in F if n.endswith('.edf'))
    def go(n):
        b=g(n); assert hashlib.md5(b).hexdigest() in F[n]['id']; return n,edf(b)
    with ThreadPoolExecutor(4) as p: D=dict(p.map(go,names))
    pickle.dump(D,open('D.pkl','wb'))
    from collections import Counter
    for n,d in D.items():
        c=Counter(e[2] for e in d['ev']); x=d['X']
        t=[e[0] for e in d['ev'] if e[2] in('OVTK_GDF_Right','OVTK_GDF_Tongue')]
        gg=np.diff(t)
        print(n[17:22] if 0 else n.split('/')[-1][:27],x.shape,d['fs'],d['start'],d['extra'],'R',c['OVTK_GDF_Right'],'T',c['OVTK_GDF_Tongue'],'first %.2f last %.2f gap %.2f-%.2f'%(t[0],t[-1],gg.min(),gg.max()),'sd %.1f max %.0f'%(np.median(x.std(1)),abs(x).max()), 'nanflat',int((x.std(1)<.01).sum()))
    print(c, d['dims'],d['ch'],d['ev'][:14])
E
dev/bin/python load.py
```

```
sub-02_task-MIvsRest_run-0_ (15, 15625) 125.0 03.11.2108.16.58 0 R 5 T 5 first 23.05 last 111.03 gap 9.01-11.01 sd 12.5 max 508 nanflat 0
sub-02_task-MIvsRest_run-1_ (15, 55875) 125.0 03.11.2108.28.51 0 R 20 T 20 first 33.01 last 433.02 gap 9.00-11.01 sd 8.6 max 173 nanflat 0
sub-02_task-MIvsRest_run-2_ (15, 54625) 125.0 03.11.2108.42.33 0 R 20 T 20 first 32.96 last 423.99 gap 8.98-11.01 sd 8.4 max 286 nanflat 0
sub-02_task-MIvsRest_run-3_ (15, 42375) 125.0 03.11.2108.51.30 0 R 15 T 15 first 33.06 last 329.93 gap 8.85-11.02 sd 38.5 max 1367 nanflat 0
sub-02_task-MIvsRest_run-4_ (15, 53875) 125.0 03.11.2108.59.40 0 R 20 T 20 first 33.00 last 417.03 gap 8.91-11.07 sd 14.4 max 230 nanflat 0
sub-03_task-MIvsRest_run-0_ (15, 16000) 125.0 03.11.2110.23.32 0 R 5 T 5 first 23.09 last 115.01 gap 9.01-11.01 sd 85.3 max 389 nanflat 0
sub-03_task-MIvsRest_run-1_ (15, 53500) 125.0 03.11.2110.31.40 0 R 20 T 20 first 33.05 last 415.08 gap 8.98-11.02 sd 31.3 max 211 nanflat 0
sub-03_task-MIvsRest_run-2_ (15, 55000) 125.0 03.11.2110.42.12 0 R 20 T 20 first 33.00 last 427.00 gap 9.00-11.01 sd 22.3 max 223 nanflat 0
sub-03_task-MIvsRest_run-3_ (15, 55125) 125.0 03.11.2110.49.54 0 R 20 T 20 first 32.99 last 426.99 gap 8.99-11.01 sd 53.6 max 441 nanflat 0
sub-03_task-MIvsRest_run-4_ (15, 55875) 125.0 03.11.2110.57.53 0 R 20 T 20 first 33.00 last 434.01 gap 8.99-11.01 sd 52.5 max 451 nanflat 0
sub-04_task-MIvsRest_run-0_ (15, 15750) 125.0 03.11.2111.01.46 0 R 5 T 5 first 22.99 last 111.00 gap 8.99-11.01 sd 171.4 max 2196 nanflat 0
sub-04_task-MIvsRest_run-1_ (15, 55875) 125.0 03.11.2111.11.30 0 R 20 T 20 first 33.01 last 433.01 gap 9.00-11.01 sd 29.1 max 301 nanflat 0
sub-04_task-MIvsRest_run-2_ (15, 54125) 125.0 03.11.2111.19.04 0 R 20 T 20 first 33.00 last 419.00 gap 8.98-11.02 sd 33.2 max 626 nanflat 0
sub-04_task-MIvsRest_run-3_ (15, 54750) 125.0 03.11.2111.27.02 0 R 20 T 20 first 32.99 last 422.99 gap 8.99-11.02 sd 83.8 max 864 nanflat 0
sub-04_task-MIvsRest_run-4_ (15, 54125) 125.0
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import urllib.request,json,urllib.parse
def get(u,h={}):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers={'user-agent':'python',**h}),timeout=30).read()
    except Exception as e: return ('ERR %s'%e).encode()
print([ (r['name'],r['description']) for r in json.loads(get('https://api.github.com/users/vpeterson/repos?per_page=100'))])
for o in('NiCALab-IMAL','ProMABLab'):
    try: print(o,[ (r['name'],r['description']) for r in json.loads(get(f'https://api.github.com/users/{o}/repos?per_page=100'))])
    except Exception as e: print(o,e)
print(get('http://export.arxiv.org/api/query?search_query=all:%22penalized+time-frequency+band%22&max_results=5').decode()[:3000])
print(get('https://api.openalex.org/works/doi:10.1088/1741-2552/aaf046?select=title,open_access,locations,best_oa_location,abstract_inverted_index').decode()[:3000])
print(get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&query=DOI:10.1088/1741-2552/aaf046').decode()[:1500])
print(get('https://zenodo.org/api/records?size=5&q='+urllib.parse.quote('motor imagery "Peterson" "Ant Neuro"')).decode()[:800])
E
```

```
[('gsda', 'You will find the gslda Matlab codes that have been implemented  in the paper "Generalized sparse discriminant analysis for event related potential classification"'), ('icn', 'a python toolbox for neuromodulation research'), ('MI-OpenBCI', 'You will find here the raw EEG and EMG data acquired by using the OpenBCI kit, as well as the  OpenViBE scenarios and the Matlab Codes used for the protocol display and post-processing, respectively.'), ('mne-python', 'MNE : Magnetoencephalography (MEG) and Electroencephalography (EEG) in Python'), ('otda-mibci', 'Python codes for applying OTDA in MI-BCI'), ('OV-OBCI', 'You can find a brief start guide tutorial about using OpenBCI together with OpenVIBE for P300 speller paradigm, the matlab function to convert ov files to mat files and a function for extract EEG trials from the data ')]
NiCALab-IMAL [('Database-MIOpenBCI', None), ('OpenBeta', None), ('SupportiveBackwardAdaptation', None)]
ProMABLab [('Database-MIOpenBCI', None)]
<?xml version='1.0' encoding='UTF-8'?>
<feed xmlns:opensearch="http://a9.com/-/spec/opensearch/1.1/" xmlns:arxiv="http://arxiv.org/schemas/atom" xmlns="http://www.w3.org/2005/Atom">
  <id>https://arxiv.org/api/Y3edMYtBBakJHdAcBxS3jaW6YGU</id>
  <title>arXiv Query: search_query=all:"penalized time-frequency band"&amp;id_list=&amp;start=0&amp;max_results=5</title>
  <updated>2026-12-26T09:35:34Z</updated>
  <link href="https://arxiv.org/api/query?search_query=all:%22penalized+time-frequency+band%22&amp;start=0&amp;max_results=5&amp;id_list=" type="application/atom+xml"/>
  <opensearch:itemsPerPage>5</opensearch:itemsPerPage>
  <opensearch:totalResults>0</opensearch:totalResults>
  <opensearch:startIndex>0</opensearch:startIndex>
</feed>

{"title":"A penalized time-frequency band feature selection and classification procedure for improved motor intention decoding in multichannel EEG","open_access":{"is_oa":true,"oa_status":"green","oa_url":"http://hdl.handle.net/11336/108838","any_repository_has_f
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q --python dev/bin/python pypdf numba; dev/bin/python - <<'E'
import urllib.request,io,pypdf
S='d3367b617bbc5b15aba87d8e9ac1d61397c59cfe'
b=urllib.request.urlopen(f'https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/{S}/MI_Open_BCI_Dataset_Description.pdf').read()
print('\n'.join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(b)).pages))
import scipy.io,pickle,numpy as np
from scipy.signal import butter,filtfilt
D=pickle.load(open('D.pkl','rb'))
for s in('02','06','10'):
    m=scipy.io.loadmat(io.BytesIO(urllib.request.urlopen(f'https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/{S}/S{s}.mat').read()))
    k=[x for x in m if x[0]!='_'];d=m[k[0]][0,0];print(k,d.dtype.names)
    X=d['x'];y=d['y'].ravel();print(X.shape,np.bincount(y),[c.item()[0] if hasattr(c.item(),'__len__') else c for c in np.ravel(d['c'])][:15])
    b_,a_=butter(5,[1/62.5,40/62.5],'band');i=0
    for r in range(1,5):
        e=D[f'sub-{s}/eeg/sub-{s}_task-MIvsRest_run-{r}_eeg.edf'];Z=filtfilt(b_,a_,e['X']);
        t=sorted((q[0],1 if 'Right' in q[2] else 2) for q in e['ev'] if q[2] in('OVTK_GDF_Right','OVTK_GDF_Tongue'))
        cc=[];ok=0;lag=[]
        for tt,l in t:
            i0=int(round(tt*125));a=X[:,:,i].T; 
            best=max(range(-6,7),key=lambda L:np.corrcoef(Z[13,i0+L:i0+L+501],a[13])[0,1]);lag.append(best)
            q=Z[:,i0+best:i0+best+501];cc.append(np.corrcoef(q.ravel(),a.ravel())[0,1]);sc=np.linalg.lstsq(q.ravel()[:,None],a.ravel(),rcond=None)[0][0];ok+=l==y[i];i+=1
        print(s,r,'labels ok',ok,len(t),'minr',min(cc),'lags',np.unique(lag,return_counts=True),'scale',sc)
E
```

```
Exit code 1
MI-OPENBCI: GRASPING MOVEMENT VS. RELAX EEG
DATASET ACQUIRED WITH CONSUMER-GRADE DEVICES
Victoria Peterson*1, 2, Catalina Galv´an2, Hugo Hern´andez2 and Ruben Spies1, 3
1Instituto de Matem´atica Aplicada del Litoral, IMAL, CONICET-UNL, Santa Fe, Argentina.
2Facultad de Ingenier´ıa, Universidad Nacional de Entre R´ıos, FIUNER, Oro Verde, Entre R´ıos,
Argentina.
3Departamento de Matem´atica, Facultad de Ingenier´ıa Qu´ımica, Universidad Nacional del Litoral,
Santa Fe, Argentina
1 GENERAL INFORMATION
This data set consists of electroencephalography (EEG) signals from 10 healthy subjects (four
females, right-handed, mean age ± SD = 26.1 ± 4.0 years, as described in Table 1) of a study
published in [1]. The participants had no previous brain-computer interface (BCI) experience
and all gave their informed consent. The BCI protocol consisted of two conditions, namely
the kinesthetic imagination of grasping movement of the dominant hand and rest/idle condition.
Each subject participated in one single session, of about 1.5 hours. The session comprised four
(4) runs of forty (40) trials (20 trials per class, randomly presented), yielding a total of 160
trials at the end of the session. A modiﬁed version of the Graz protocol [2] was used for the
EEG data acquisition. The sampling frequency was set to 125 Hz. In order to ensure that the
subject was not making any real hand movement during the motor imagery (MI) trial, surface
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 40 -o h.html -w '%{http_code} %{url_effective} %{size_download}\n' http://hdl.handle.net/11336/108838; grep -oiE 'href="[^"]*bitstream[^"]*"|href="[^"]*\.pdf[^"]*"' h.html | sort -u | head; grep -oiE '<title>.*</title>' h.html | head -2
dev/bin/python - <<'E'
import urllib.request,io
S='d3367b617bbc5b15aba87d8e9ac1d61397c59cfe'
import scipy.io,pickle,numpy as np
from scipy.signal import butter,filtfilt
D=pickle.load(open('D.pkl','rb'))
b_,a_=butter(5,[1/62.5,40/62.5],'band')
for s in('02','03','04','05','06','07','08','09','10','12'):
    m=scipy.io.loadmat(io.BytesIO(urllib.request.urlopen(f'https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/{S}/S{s}.mat').read()))
    k=[x for x in m if x[0]!='_'];d=m[k[0]]
    while d.dtype==object: d=d[0,0]
    while d['x'].dtype==object: d=d['x'][0,0] if d['x'][0,0].dtype.names else {q:d[q][0,0] for q in d.dtype.names}; 
    if isinstance(d,dict): d={q:(v[0,0] if v.dtype==object and v.size==1 else v) for q,v in d.items()}
    X=d['x'];y=np.asarray(d['y']).ravel().astype(int);print(k,X.shape,np.bincount(y),[str(np.ravel(c)[0]) for c in np.ravel(d['c'])])
    i=0
    for r in range(1,5):
        e=D[f'sub-{s}/eeg/sub-{s}_task-MIvsRest_run-{r}_eeg.edf'];Z=filtfilt(b_,a_,e['X']);
        t=sorted((q[0],1 if 'Right' in q[2] else 2) for q in e['ev'] if q[2] in('OVTK_GDF_Right','OVTK_GDF_Tongue'))
        cc=[];ok=0;lag=[]
        for tt,l in t:
            i0=int(round(tt*125));a=X[:,:,i].T; 
            best=max(range(-6,7),key=lambda L:np.corrcoef(Z[13,i0+L:i0+L+501],a[13])[0,1]);lag.append(best)
            q=Z[:,i0+best:i0+best+501];cc.append(np.corrcoef(q.ravel(),a.ravel())[0,1]);sc=np.linalg.lstsq(q.ravel()[:,None],a.ravel(),rcond=None)[0][0];ok+=l==y[i];i+=1
        print(s,r,'labels ok',ok,len(t),'minr %.4f'%min(cc),'lags',dict(zip(*map(list,np.unique(lag,return_counts=True)))),'scale %.4f'%sc)
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > db.py <<'E'
import urllib.request,io,scipy.io,pickle,numpy as np
from scipy.signal import butter,filtfilt,lfilter,welch
S='d3367b617bbc5b15aba87d8e9ac1d61397c59cfe'
D=pickle.load(open('D.pkl','rb'))
def db(s):
    m=scipy.io.loadmat(io.BytesIO(urllib.request.urlopen(f'https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/{S}/S{s}.mat').read()))
    d=m[[x for x in m if x[0]!='_'][0]]
    while d.dtype==object: d=d[0,0]
    g=lambda q:(lambda v:v[0,0] if v.dtype==object and v.size==1 else v)(d[q] if d.dtype.names else d)
    d=d[0,0] if d.shape==(1,1) else d
    return np.asarray(d['x']),np.asarray(d['y']).ravel()
def trials(e): return sorted((q[0],1 if 'Right' in q[2] else 2) for q in e['ev'] if q[2] in('OVTK_GDF_Right','OVTK_GDF_Tongue'))
if __name__=='__main__':
  f=np.arange(0,63)
  for s in('02','05','06','10'):
    X,y=db(s);i=0
    for r in range(1,5):
        e=D[f'sub-{s}/eeg/sub-{s}_task-MIvsRest_run-{r}_eeg.edf'];t=trials(e)
        A=X[:,13,i:i+len(t)].T;i+=len(t)
        R=np.array([e['X'][13,int(round(a*125)):int(round(a*125))+501] for a,_ in t])
        p=lambda q:np.sqrt(welch(q,125,nperseg=125,axis=1)[1].mean(0))
        print(s,r,'ratio amp db/edf @',{k:round(float(p(A)[k]/p(R)[k]),3) for k in(1,2,5,10,20,30,38,40,42,45,48,50,55,60)}, 'corr raw',round(np.corrcoef(A.ravel(),R.ravel())[0,1],4),'50hz edf',round(p(R)[50],2),'10Hz',round(p(R)[10],2))
E
dev/bin/python db.py
```

```
02 1 ratio amp db/edf @ {1: 1.0, 2: 1.0, 5: 1.0, 10: 1.0, 20: 1.0, 30: 1.0, 38: 1.0, 40: 1.0, 42: 1.0, 45: 1.0, 48: 1.0, 50: 1.0, 55: 1.0, 60: 0.997} corr raw 1.0 50hz edf 1.27 10Hz 1.27
02 2 ratio amp db/edf @ {1: 1.0, 2: 1.0, 5: 1.0, 10: 1.0, 20: 1.0, 30: 1.0, 38: 1.0, 40: 1.0, 42: 1.0, 45: 1.0, 48: 1.0, 50: 1.0, 55: 0.999, 60: 1.002} corr raw 1.0 50hz edf 0.79 10Hz 1.38
02 3 ratio amp db/edf @ {1: 1.0, 2: 1.0, 5: 1.0, 10: 1.0, 20: 1.0, 30: 1.0, 38: 1.0, 40: 1.0, 42: 1.0, 45: 1.0, 48: 1.0, 50: 1.0, 55: 1.0, 60: 0.986} corr raw 1.0 50hz edf 0.59 10Hz 1.35
02 4 ratio amp db/edf @ {1: 1.0, 2: 1.0, 5: 1.0, 10: 1.0, 20: 1.0, 30: 1.0, 38: 1.0, 40: 1.0, 42: 1.0, 45: 1.0, 48: 1.0, 50: 1.0, 55: 1.0, 60: 1.0} corr raw 1.0 50hz edf 0.89 10Hz 1.31
05 1 ratio amp db/edf @ {1: 1.0, 2: 1.0, 5: 1.0, 10: 1.0, 20: 1.0, 30: 1.001, 38: 1.0, 40: 1.0, 42: 1.0, 45: 1.0, 48: 1.0, 50: 1.0, 55: 0.999, 60: 0.894} corr raw 1.0 50hz edf 1.86 10Hz 2.23
05 2 ratio amp db/edf @ {1: 1.001, 2: 1.001, 5: 1.001, 10: 1.001, 20: 1.001, 30: 1.001, 38: 1.001, 40: 1.001, 42: 1.001, 45: 1.001, 48: 1.001, 50: 1.001, 55: 0.997, 60: 0.493} corr raw 1.0 50hz edf 2.84 10Hz 2.37
05 3 ratio amp db/edf @ {1: 1.0, 2: 1.0, 5: 1.0, 10: 1.001, 20: 1.0, 30: 1.001, 38: 1.0, 40: 1.0, 42: 1.0, 45: 1.0, 48: 1.0, 50: 1.001, 55: 0.998, 60: 0.699} corr raw 1.0 50hz edf 6.02 10Hz 2.45
05 4 ratio amp db/edf @ {1: 1.0, 2: 1.0, 5: 1.0, 10: 1.0, 20: 1.0, 30: 1.0, 38: 1.0, 40: 1.001, 42: 1.001, 45: 1.001, 48: 1.0, 50: 1.0, 55: 1.0, 60: 0.941} corr raw 0.9972 50hz edf 5.74 10Hz 2.46
06 1 ratio amp db/edf @ {1: 1.0, 2: 1.0, 5: 1.0, 10: 1.0, 20: 1.0, 30: 1.0, 38: 1.0, 40: 1.0, 42: 1.0, 45: 1.0, 48: 1.0, 50: 1.0, 55: 1.0, 60: 0.995} corr raw 1.0 50hz edf 37.14 10Hz 0.81
06 2 ratio amp db/edf @ {1: 1.0, 2: 1.0, 5: 1.0, 10: 1.0, 20: 1.0, 30: 1.0, 38: 1.0, 40: 1.0, 42: 1.0, 45: 1.0, 48: 1.0, 50: 1.0, 55: 1.0, 60: 0.995} corr raw 1.0 50hz edf 22.84 10Hz 0.84
06 3 ratio amp db/edf @ {1: 1.0, 2: 1.0, 5: 1.0, 10: 1.0, 20: 1.0, 30: 1.0, 38: 1
[... 6 more lines not kept]
```

**Agent**

The authors' released "filtered" epochs turn out to be identical to the unfiltered EDF signal, so the EDFs hold the paper's data. Now the EMG claim.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > emg.py <<'E'
import urllib.request,io,numpy as np,pickle
from scipy.signal import butter,filtfilt,sosfiltfilt,iircomb
from concurrent.futures import ThreadPoolExecutor
C='57b4c04fd9f3d02bac85380cd86ddbad74973000'
S='02 03 04 05 06 07 08 09 10 12 13'.split()
def get(s,r):
    t=urllib.request.urlopen(f'https://raw.githubusercontent.com/vpeterson/MI-OpenBCI/{C}/EMG%20Data/S{s}/OpenBCI-RAW-S{s}_S1R{r}.txt').read().decode('latin1')
    rows=[l.split(',') for l in t.splitlines() if l and l[0]!='%']
    n=len(rows);ln=[len(x) for x in rows]
    ok=[x for x in rows if len(x)>=3]
    return (s,r),(np.array([[float(x[1]),float(x[2])] for x in ok]),np.array([int(float(x[0])) for x in ok]),[x[-1].strip() for x in (ok[0],ok[-1])],n-len(ok))
with ThreadPoolExecutor(6) as p: E=dict(p.map(lambda a:get(*a),[(s,r) for s in S for r in range(5)]))
pickle.dump(E,open('E.pkl','wb'))
D=pickle.load(open('D.pkl','rb'))
for (s,r),(x,i,t,b) in sorted(E.items()):
    h=[sum(float(q)*w for q,w in zip(z.split(':'),(3600,60,1))) for z in t]
    d=D.get(f'sub-{s}/eeg/sub-{s}_task-MIvsRest_run-{r}_eeg.edf')
    step=np.diff(i); 
    print(s,r,len(x),'%.1f s'%(len(x)/200),'clock %.1f s'%(h[1]-h[0]),t[0],'eeg %.0f s %s'%(d['X'].shape[1]/125,d['start']) if d else '', 'bad rows',b,'idx jumps',int(((step!=1)&(step!=-step.max()*0-i.max())).sum()),'sd',x.std(0).round(0))
E
dev/bin/python emg.py
```

```
02 0 26207 131.0 s clock 131.0 s 11:02:46.251 eeg 125 s 03.11.2108.16.58 bad rows 0 idx jumps 0 sd [ 4. 19.]
02 1 90139 450.7 s clock 450.7 s 11:10:39.599 eeg 447 s 03.11.2108.28.51 bad rows 0 idx jumps 0 sd [ 3. 10.]
02 2 87709 438.5 s clock 438.5 s 11:24:08.257 eeg 437 s 03.11.2108.42.33 bad rows 0 idx jumps 0 sd [ 3. 16.]
02 3 105319 526.6 s clock 526.7 s 11:54:30.303 eeg 339 s 03.11.2108.51.30 bad rows 0 idx jumps 11 sd [ 3. 14.]
02 4 105757 528.8 s clock 528.8 s 12:06:22.524 eeg 431 s 03.11.2108.59.40 bad rows 0 idx jumps 0 sd [ 5. 17.]
03 0 26612 133.1 s clock 162.3 s 11:01:26.155 eeg 128 s 03.11.2110.23.32 bad rows 0 idx jumps 1 sd [17. 12.]
03 1 94376 471.9 s clock 504.1 s 11:07:21.096 eeg 428 s 03.11.2110.31.40 bad rows 0 idx jumps 1 sd [13. 18.]
03 2 88248 441.2 s clock 441.2 s 11:27:54.175 eeg 440 s 03.11.2110.42.12 bad rows 0 idx jumps 2 sd [10.  6.]
03 3 85162 425.8 s clock 425.8 s 11:37:32.283 eeg 441 s 03.11.2110.49.54 bad rows 0 idx jumps 1 sd [9. 5.]
03 4 89554 447.8 s clock 447.8 s 11:49:42.820 eeg 447 s 03.11.2110.57.53 bad rows 0 idx jumps 0 sd [11.  5.]
04 0 26639 133.2 s clock 133.2 s 15:29:32.561 eeg 126 s 03.11.2111.01.46 bad rows 0 idx jumps 0 sd [13. 40.]
04 1 90143 450.7 s clock 450.7 s 15:34:01.270 eeg 447 s 03.11.2111.11.30 bad rows 0 idx jumps 0 sd [11. 14.]
04 2 87283 436.4 s clock 436.4 s 15:43:23.779 eeg 433 s 03.11.2111.19.04 bad rows 0 idx jumps 0 sd [ 9. 15.]
04 3 88445 442.2 s clock 442.2 s 16:15:37.127 eeg 438 s 03.11.2111.27.02 bad rows 0 idx jumps 0 sd [ 7. 15.]
04 4 87600 438.0 s clock 438.0 s 16:31:43.794 eeg 433 s 03.11.2111.36.19 bad rows 0 idx jumps 1 sd [ 8. 15.]
05 0 26474 132.4 s clock 132.4 s 11:04:32.853 eeg 126 s 03.11.2111.41.00 bad rows 0 idx jumps 0 sd [21. 15.]
05 1 88571 442.9 s clock 442.8 s 11:08:48.479 eeg 432 s 03.11.2111.48.45 bad rows 0 idx jumps 0 sd [ 8. 37.]
05 2 88997 445.0 s clock 445.0 s 11:20:09.263 eeg 444 s 03.11.2111.56.48 bad rows 0 idx jumps 2 sd [8. 4.]
05 3 88724 443.6 s clock 443.6 s 11:30:
[... 37 more lines not kept]
```

**Agent**

EMG recordings are now cached locally for development. Running the detection on them.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > emg2.py <<'E'
import numpy as np,pickle,zlib,time
from scipy.signal import butter,filtfilt,sosfiltfilt,iircomb
E=pickle.load(open('E.pkl','rb'));D=pickle.load(open('D.pkl','rb'))
FS=200
nb,na=iircomb(50,35,ftype='notch',fs=200)
hp=butter(5,10/100,'high',output='sos')
def filt(x): return sosfiltfilt(hp,filtfilt(nb,na,x,axis=0),axis=0)
def env(x,order): 
    x=x-x.mean(0); return sosfiltfilt(butter(order,.4,output='sos'),abs(x),axis=0)
def cues(s,r):
    e=D[f'sub-{s}/eeg/sub-{s}_task-MIvsRest_run-{r}_eeg.edf']
    return np.array(sorted(q[0] for q in e['ev'] if q[2] in('OVTK_GDF_Right','OVTK_GDF_Tongue')))
def active(s,r,order,thr):
    en=env(filt(E[s,r][0]),order); return en
def frac(en,c,thr):
    out=[]
    for t in c:
        i=int(round((t-.5)*FS))
        if i+1000>=len(en): out.append([np.nan]*2);continue
        w=en[i:i+1000].reshape(100,10,2).mean(1); out.append((w>5*thr).sum(0))
    return np.array(out,float)
t0=time.time()
for order in(3,4):
  for s in '02 03 04 05 06 07 08 09 10 12 13'.split():
    thr=env(filt(E[s,0][0])[2040:2090],order).std(0,ddof=1)
    F=[];anyp=[]
    for r in range(1,5):
        en=active(s,r,order,thr)
        if s!='13': F.append(frac(en,cues(s,r),thr))
        else:
            rng=np.random.default_rng(zlib.crc32(b"peterson-2020/emg-one-subject-excluded"))
            c=33+np.r_[0,np.cumsum(7+rng.integers(2,5,39))]
            F.append(frac(en,c,thr))
    F=np.concatenate(F);v=~np.isnan(F[:,0]);G=F[v]
    e=(G>=50);g=(G>50)
    print(order,s,'thr',(5*thr).round(1),'n',v.sum(),'of',len(v),'ch1 %.2f ch2 %.2f either %.2f both %.2f | >50: either %.2f'%(e[:,0].mean(),e[:,1].mean(),e.any(1).mean(),e.all(1).mean(),g.any(1).mean()))
print(time.time()-t0)
E
dev/bin/python emg2.py; date -u
```

```
3 02 thr [ 3.  21.5] n 150 of 150 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
3 03 thr [24.7 22.4] n 159 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
3 04 thr [ 9.9 17. ] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
3 05 thr [1.8 3.8] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
3 06 thr [3.3 5.8] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
3 07 thr [2.8 4.4] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
3 08 thr [4.6 4.1] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
3 09 thr [33.7 15. ] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
3 10 thr [6.2 4.6] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
3 12 thr [ 3.9 12.7] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
3 13 thr [2.3 2.3] n 160 of 160 ch1 0.51 ch2 0.00 either 0.51 both 0.00 | >50: either 0.51
4 02 thr [ 3.  21.7] n 150 of 150 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
4 03 thr [24.8 22.9] n 159 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
4 04 thr [10.  17.2] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
4 05 thr [1.8 3.9] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
4 06 thr [3.4 5.8] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
4 07 thr [2.9 4.5] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
4 08 thr [4.6 4.1] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
4 09 thr [34.  15.3] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
4 10 thr [6.3 4.6] n 160 of 160 ch1 0.00 ch2 0.00 either 0.00 both 0.00 | >50: either 0.00
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > emg3.py <<'E'
exec(open('emg2.py').read().split('t0=time.time()')[0])
def cum(en,thr,ch): # number of active windows for a trial starting at any sample
    a=np.lib.stride_tricks.sliding_window_view(en[:,ch],10).mean(1)>5*thr[ch]
    n=len(en)-1000
    return sum(a[k*10:k*10+n].astype(int) for k in range(100))
trains=[cues(s,r) for s in '03 04 05 06 07 08 09 10 12'.split() for r in range(1,5)]
for order in(3,4):
    thr=env(filt(E['13',0][0])[2040:2090],order).std(0,ddof=1)
    N=[cum(env(filt(E['13',r][0]),order),thr,0) for r in range(1,5)]
    print(order,'share of all positions 32.5-end contaminated, per run',[round((n[6500:]>=50).mean(),3) for n in N])
    rng=np.random.default_rng(1);sh=[];sr=[]
    for k in range(5000):
        t=[];u=[]
        for r in range(4):
            c=33+np.r_[0,np.cumsum(7+rng.integers(2,5,39))];i=np.round((c-.5)*200).astype(int);i=i[i<len(N[r])];t+=list(N[r][i])
            c=trains[rng.integers(len(trains))];i=np.round((c-.5)*200).astype(int);i=i[i<len(N[r])];u+=list(N[r][i])
        sh.append(((np.array(t)>=50).mean(),(np.array(t)>50).mean()));sr.append((np.array(u)>=50).mean())
    sh=np.array(sh);print('sim >=50:',np.percentile(sh[:,0],[0,2.5,50,97.5,100]),'P>.5',(sh[:,0]>.5).mean(),' >50 rule',np.median(sh[:,1]),(sh[:,1]>.5).mean(),'real trains',np.percentile(sr,[2.5,50,97.5]),(np.array(sr)>.5).mean())
# rest segment dependence
for st in (5,8,9,10,10.2,10.5,11,12,15,18):
    a=int(st*200);x=filt(E['13',0][0]);thr=env(x[a:a+50],3).std(0,ddof=1)
    N=[cum(env(filt(E['13',r][0]),3),thr,0) for r in range(1,5)]
    print(st,(5*thr).round(2),[round((n[6500:]>=50).mean(),2) for n in N])
E
dev/bin/python emg3.py
```

```
3 share of all positions 32.5-end contaminated, per run [np.float64(0.742), np.float64(0.322), np.float64(0.398), np.float64(0.374)]
sim >=50: [0.36875 0.40625 0.4625  0.5125  0.55   ] P>.5 0.0628  >50 rule 0.4591194968553459 0.0448 real trains [0.40625 0.4625  0.5125 ] 0.0712
4 share of all positions 32.5-end contaminated, per run [np.float64(0.742), np.float64(0.321), np.float64(0.395), np.float64(0.372)]
sim >=50: [0.36875 0.40625 0.4625  0.5125  0.55   ] P>.5 0.0566  >50 rule 0.45625 0.0386 real trains [0.40251572 0.4625     0.5125    ] 0.0686
5 [3.67 4.19] [np.float64(0.46), np.float64(0.17), np.float64(0.16), np.float64(0.12)]
8 [3.95 3.04] [np.float64(0.43), np.float64(0.14), np.float64(0.13), np.float64(0.09)]
9 [3.51 2.64] [np.float64(0.49), np.float64(0.18), np.float64(0.18), np.float64(0.14)]
10 [3.26 1.97] [np.float64(0.58), np.float64(0.2), np.float64(0.21), np.float64(0.16)]
10.2 [2.4 2.5] [np.float64(0.74), np.float64(0.31), np.float64(0.37), np.float64(0.35)]
10.5 [2.83 3.21] [np.float64(0.69), np.float64(0.25), np.float64(0.28), np.float64(0.23)]
11 [3.51 2.16] [np.float64(0.49), np.float64(0.18), np.float64(0.18), np.float64(0.14)]
12 [3.41 2.31] [np.float64(0.53), np.float64(0.19), np.float64(0.19), np.float64(0.15)]
15 [2.52 2.  ] [np.float64(0.72), np.float64(0.29), np.float64(0.34), np.float64(0.3)]
18 [2.68 2.92] [np.float64(0.71), np.float64(0.27), np.float64(0.3), np.float64(0.26)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > f7.py <<'E'
import pickle,numpy as np
from scipy.signal import butter,filtfilt,welch
D=pickle.load(open('D.pkl','rb'));b,a=butter(5,[1/62.5,40/62.5],'band')
for nper in(125,250,500):
    A=[];B=[];ex=[];T={}
    for n,d in D.items():
        s,r=n[4:6],int(n.split('run-')[1][0]);X=d['X'];Y=filtfilt(b,a,X)
        f,p=welch(X,125,nperseg=nper);f,q=welch(Y,125,nperseg=nper);p=np.sqrt(p);q=np.sqrt(q)
        m=lambda l,h:(f>=l)&(f<=h)
        qa=q.mean(0);A.append(qa[m(49,51)].max()<=qa[m(45,48)].max());B.append(qa[m(49,51)].mean()<qa[m(1,40)].mean())
        ex.append((qa[m(49,51)].max()/qa[m(45,48)].max(),qa[m(49,51)].mean()/qa[m(1,40)].mean()))
        ra=p[:,m(49,51)].max(1)/p[:,m(1,40)].max(1);rb=np.sqrt((p[:,m(49,51)]**2).sum(1)/(p[:,m(1,40)]**2).sum(1))
        T[s,r]=(np.median(ra),np.median(rb))
    ex=np.array(ex);print(nper,'filter (a)',sum(A),'(b)',sum(B),'of',len(A),'max ratio',ex.max(0).round(3),'median',np.median(ex,0).round(3))
    for k in(0,1): print('ab'[k],{s:[round(float(T[s,r][k]),2) for r in range(5)] for s in sorted({x[0] for x in T})}); print('  subjects in 1.8-4.4 runs1-4:',sorted({s for (s,r),v in T.items() if r and 1.8<=v[k]<=4.4}),'above:',sorted({s for (s,r),v in T.items() if r and v[k]>4.4}))
E
dev/bin/python f7.py
```

```
125 filter (a) 34 (b) 50 of 50 max ratio [2.662 0.052] median [0.623 0.009]
a {'02': [0.49, 0.24, 0.21, 0.09, 0.21], '03': [2.34, 6.22, 3.44, 5.02, 5.01], '04': [0.76, 2.09, 0.88, 6.14, 0.44], '05': [0.61, 0.23, 0.11, 0.1, 0.26], '06': [10.82, 6.62, 2.91, 4.89, 4.29], '07': [0.97, 1.05, 0.81, 0.76, 1.39], '08': [1.61, 1.11, 1.42, 1.04, 1.22], '09': [1.86, 1.5, 0.58, 1.21, 1.42], '10': [6.26, 2.85, 2.53, 2.95, 5.07], '12': [10.62, 7.63, 4.74, 2.97, 3.29]}
  subjects in 1.8-4.4 runs1-4: ['03', '04', '06', '10', '12'] above: ['03', '04', '06', '10', '12']
b {'02': [0.35, 0.16, 0.14, 0.09, 0.15], '03': [2.14, 3.51, 2.15, 4.01, 4.08], '04': [0.75, 1.48, 0.74, 5.32, 0.46], '05': [0.57, 0.16, 0.11, 0.11, 0.24], '06': [8.66, 4.07, 1.91, 3.88, 3.58], '07': [0.71, 0.54, 0.48, 0.75, 1.07], '08': [1.33, 0.83, 1.02, 1.01, 1.14], '09': [1.54, 1.22, 0.46, 0.91, 1.05], '10': [4.92, 2.25, 1.81, 2.65, 3.75], '12': [8.07, 4.54, 3.28, 3.1, 3.05]}
  subjects in 1.8-4.4 runs1-4: ['03', '06', '10', '12'] above: ['04', '12']
250 filter (a) 28 (b) 50 of 50 max ratio [3.835 0.047] median [0.929 0.009]
a {'02': [0.6, 0.29, 0.26, 0.1, 0.24], '03': [2.53, 7.39, 4.11, 5.75, 5.46], '04': [0.82, 2.42, 0.97, 6.78, 0.53], '05': [0.74, 0.28, 0.14, 0.12, 0.28], '06': [12.2, 8.31, 3.68, 5.56, 5.15], '07': [1.17, 1.28, 0.97, 1.06, 1.56], '08': [1.85, 1.37, 1.76, 1.19, 1.37], '09': [2.03, 1.66, 0.63, 1.34, 1.56], '10': [6.97, 3.2, 2.85, 3.33, 5.71], '12': [12.49, 8.97, 5.5, 3.1, 3.63]}
  subjects in 1.8-4.4 runs1-4: ['03', '04', '06', '10', '12'] above: ['03', '04', '06', '10', '12']
b {'02': [0.36, 0.16, 0.14, 0.09, 0.16], '03': [2.15, 3.53, 2.17, 4.18, 4.19], '04': [0.8, 1.47, 0.75, 5.62, 0.53], '05': [0.63, 0.16, 0.11, 0.13, 0.23], '06': [8.98, 4.19, 1.93, 4.02, 3.74], '07': [0.75, 0.55, 0.48, 0.93, 1.11], '08': [1.4, 0.84, 1.04, 1.09, 1.2], '09': [1.55, 1.22, 0.46, 0.91, 1.07], '10': [4.93, 2.27, 1.83, 2.84, 3.86], '12': [8.26, 4.63, 3.32, 3.3, 3.34]}
  subjects in 1.8-4.4 runs1-4: ['03', '06', '10',
[... 6 more lines not kept]
```

**Agent**

Both Figure 7 criteria are decidable from the recordings. Now the main part: a compiled implementation of the CSP and GSDA pipeline, so every reading the claims file names can be run.

**Agent calls Bash**

```bash
mkdir -p entries/peterson-2020; cd entries/peterson-2020; cat > mibci.py <<'E'
"""Loading and measures for OpenNeuro ds003810 (Peterson et al. 2020, doi:10.1016/j.heliyon.2020.e03425).

Where each parameter comes from. M1 to M7 and O1 to O7 are the method notes in the opening comment
of claims/peterson-2020.yaml, which cite the paper, the code it links (C1, vpeterson/MI-OpenBCI at
57b4c04), the RCSP toolbox (C2) and the first author's GSDA code (C3, vpeterson/gsda at ff7c693).

- Trials, 4-s epochs, 1 to 40 Hz zero-phase filter on each continuous run: M1 to M3.
- 8 to 30 Hz 5th order Butterworth, 3 pairs of CSP filters: M4, O2 (a).
- 17 sub-bands of 4 Hz, one pair each, window 0.5 to 2.5 s: M5. Five 2-s windows: M6.
- 5th order means butter(5, [low, high]), the call C1 makes in ExtractTrialsMI.m.
- A 2-s window holds 251 samples, both ends included, as C1 cuts its epochs (M3).
- The 0-based first sample of an epoch is round(onset x 125). This reproduces, sample for sample,
  the 4-s epochs the authors released (Database-MIOpenBCI); the notebook shows it.
- Filter padding at segment edges is scipy's default, a standard choice.
- GSDA: C3's gslda.m, BestBeta.m, larsen.m, kld.m and Example_sda_gsda.m, ported below (O5).
"""

import hashlib
import json
import os
import re
import time
import urllib.parse
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

for _name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_name, "1")  # many small fits, run in parallel over folds by numba

import numba as nb
import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt

DATASET = "ds003810"
VERSION = "2.0.2"
DOI = "10.18112/openneuro.ds003810.v2.0.2"
FS = 125
# Order of GenerateData.m (C1): the paper's Subject 1 is sub-02, Subject 2 sub-03, Subject 9 sub-10.
SUBJECTS = ["02", "03", "04", "05", "06", "07", "08", "09", "10", "12"]
MI, REST = "OVTK_GDF_Right", "OVTK_GDF_Tongue"  # codes 770 and 772 of C1 (README of the demo notebook)
WINDOWS = [0.0, 0.5, 1.0, 1.5, 2.0]
SINGLE = 1  # index in WINDOWS of the 0.5 to 2.5 s window
BANDS = [(low, low + 4) for low in range(4, 37, 2)]
O1 = [("cut, then filter", "zero-phase"), ("cut, then filter", "forward"),
      ("filter, then cut", "zero-phase"), ("filter, then cut", "forward")]


def seed(claim, extra=0):
    """The generator seed the protocol fixes for a claim."""
    return zlib.crc32(f"peterson-2020/{claim}".encode()) + extra


# ---------------------------------------------------------------- loading

def fetch(url, tries=4):
    for attempt in range(tries):
        try:
            request = urllib.request.Request(url, headers={"user-agent": "python"})
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except OSError:
            if attempt == tries - 1:
                raise
            time.sleep(3 * (attempt + 1))


def list_files():
    """Files of the pinned snapshot, by name, from OpenNeuro's GraphQL API."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, VERSION))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"content-type": "application/json", "user-agent": "python"})
    with urllib.request.urlopen(request, timeout=120) as response:
        files = json.load(response)["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def read_edf(raw):
    """Signals, annotations and header of an EDF+ file held in memory."""
    n_signals, n_records = int(raw[252:256]), int(raw[236:244])
    record_s, header_bytes = float(raw[244:252]), int(raw[184:192])
    head, pos, fields = raw[256:header_bytes], 0, {}
    for name, width in [("label", 16), ("transducer", 80), ("unit", 8), ("pmin", 8), ("pmax", 8),
                        ("dmin", 8), ("dmax", 8), ("prefilter", 80), ("samples", 8)]:
        fields[name] = [head[pos + i * width:pos + (i + 1) * width].decode("latin1").strip() for i in range(n_signals)]
        pos += n_signals * width
    per = np.array(fields["samples"], int)
    values = np.frombuffer(raw[header_bytes:], "<i2")[:n_records * per.sum()].reshape(n_records, per.sum())
    edges = np.r_[0, np.cumsum(per)]
    signals, events = [], []
    for i, label in enumerate(fields["label"]):
        block = values[:, edges[i]:edges[i + 1]]
        if label == "EDF Annotations":
            for text in block.tobytes().split(b"\x00"):
                match = re.match(rb"([+-][\d.]+)(?:\x15[\d.]+)?\x14(.+)\x14$", text, re.S)
                if match:
                    events += [(float(match[1]), name.decode()) for name in match[2].split(b"\x14")]
        else:
            pmin, pmax, dmin, dmax = (float(fields[k][i]) for k in ("pmin", "pmax", "dmin", "dmax"))
            signals.append((block.ravel() - dmin) * (pmax - pmin) / (dmax - dmin) + pmin)
    keep = [i for i, label in enumerate(fields["label"]) if label != "EDF Annotations"]
    return {"x": np.array(signals), "events": sorted(events), "channels": [fields["label"][i] for i in keep],
            "fs": per[keep[0]] / record_s, "start": raw[168:184].decode(),
            "units": sorted({fields["unit"][i] for i in keep}),
            "prefilter": sorted({fields["prefilter"][i] for i in keep})}


def load_recordings(files):
    """Every EDF of the snapshot, keyed by (subject, run), each checked against the MD5 in its id."""
    names = sorted(n for n in files if n.endswith("_eeg.edf"))

    def load(name):
        raw = fetch(files[name]["urls"][0])
        if hashlib.md5(raw).hexdigest() not in files[name]["id"]:
            raise ValueError(f"checksum of {name} differs")
        subject, run = re.search(r"sub-(\d+)_.*run-(\d)", name).groups()
        return (subject, int(run)), read_edf(raw)

    with ThreadPoolExecutor(6) as pool:
        return dict(pool.map(load, names))


def cues(recording):
    """Onsets (s) of the task period and labels, 1 for imagery and 0 for rest (M1)."""
    found = [(t, int(name == MI)) for t, name in recording["events"] if name in (MI, REST)]
    return np.array([t for t, _ in found]), np.array([label for _, label in found])


def clean(x):
    """The 1 to 40 Hz backward-forward 5th order Butterworth filter of M2."""
    return sosfiltfilt(butter(5, [1, 40], "bandpass", fs=FS, output="sos"), x, axis=-1)


def epochs(recordings, subject, noisy=False):
    """4-s epochs (trials x channels x 501) of RUN1 to RUN4 and their labels (M3)."""
    xs, ys = [], []
    for run in range(1, 5):
        recording = recordings[subject, run]
        x = recording["x"] if noisy else clean(recording["x"])
        onsets, labels = cues(recording)
        starts = np.round(onsets * FS).astype(int)
        xs.append(np.stack([x[:, i:i + 4 * FS + 1] for i in starts]))
        ys.append(labels)
    return np.concatenate(xs), np.concatenate(ys)


# ---------------------------------------------------------------- covariances per band and window

def covariances(x, low, high, starts, reading):
    """Trace-normalised covariance (for CSP) and variance matrix (for features), per window and trial."""
    order, phase = O1[reading]
    sos = butter(5, [low, high], "bandpass", fs=FS, output="sos")
    apply = (lambda z: sosfiltfilt(sos, z, axis=-1)) if phase == "zero-phase" else (lambda z: sosfilt(sos, z, axis=-1))
    whole = apply(x) if order == "filter, then cut" else None
    norm, var = [], []
    for start in starts:
        i = int(np.floor(start * FS + 0.5))
        z = whole[..., i:i + 2 * FS + 1] if whole is not None else apply(x[..., i:i + 2 * FS + 1])
        c = z @ z.transpose(0, 2, 1)
        norm.append(c / np.trace(c, axis1=1, axis2=2)[:, None, None])
        d = z - z.mean(-1, keepdims=True)
        var.append(d @ d.transpose(0, 2, 1) / (z.shape[-1] - 1))
    return np.stack(norm), np.stack(var)


def prepare(x, reading, filter_bank=True):
    """Covariances for CSP (8 to 30 Hz) and, window by window, for the 17 sub-bands."""
    out = {"csp": covariances(x, 8, 30, [WINDOWS[SINGLE]], reading)}
    if filter_bank:
        parts = [covariances(x, low, high, WINDOWS, reading) for low, high in BANDS]
        # order: window, then band, so that the single window is one contiguous block
        out["bank"] = tuple(np.stack([p[k] for p in parts], axis=1).reshape(-1, *parts[0][k].shape[1:]).copy()
                            for k in (0, 1))
    return out


def folds(y, rng, stratified):
    """Fold number of each trial for 10 repetitions of 10 folds (O6), repetitions x trials."""
    out = np.empty((10, len(y)), np.int64)
    for rep in range(10):
        if stratified:
            order = np.concatenate([rng.permutation(np.flatnonzero(y == c)) for c in (1, 0)])
        else:
            order = rng.permutation(len(y))
        out[rep, order] = np.arange(len(y)) % 10
    return out


# ---------------------------------------------------------------- CSP

@nb.njit(cache=True)
def csp(norm, y, train):
    """learnCSP.m (C2): class means of normalised covariances, whitening, eigendecomposition.
    Rows of the result are filters, first those with the largest imagery variance."""
    p = norm.shape[1]
    c1, c0 = np.zeros((p, p)), np.zeros((p, p))
    n1 = n0 = 0
    for t in range(len(y)):
        if train[t]:
            if y[t] == 1:
                c1 += norm[t]
                n1 += 1
            else:
                c0 += norm[t]
                n0 += 1
    c1 /= n1
    c0 /= n0
    values, vectors = np.linalg.eigh(c1 + c0)
    white = (vectors / np.sqrt(values)).T.copy()
    lam, u = np.linalg.eigh(white @ c1 @ white.T)
    return (u.T.copy() @ white)[::-1].copy(), lam[::-1].copy()


@nb.njit(cache=True)
def projected_variance(w, var):
    """Variance of each trial projected on each filter, trials x filters."""
    out = np.empty((var.shape[0], w.shape[0]))
    for t in range(var.shape[0]):
        half = w @ var[t]
        for f in range(w.shape[0]):
            out[t, f] = np.dot(half[f], w[f])
    return out


@nb.njit(cache=True)
def lda_weights(f, y, train):
    """LDA_Train.m (C2): mean of the two class covariances, equal priors."""
    k = f.shape[1]
    mu, cov, n = np.zeros((2, k)), np.zeros((2, k, k)), np.zeros(2)
    for t in range(len(y)):
        if train[t]:
            mu[y[t]] += f[t]
            n[y[t]] += 1
    mu[0] /= n[0]
    mu[1] /= n[1]
    for t in range(len(y)):
        if train[t]:
            d = f[t] - mu[y[t]]
            cov[y[t]] += np.outer(d, d)
    pooled = (cov[0] / (n[0] - 1) + cov[1] / (n[1] - 1)) / 2
    scale = np.sqrt(np.diag(pooled))
    w = np.linalg.solve(pooled / np.outer(scale, scale), (mu[1] - mu[0]) / scale) / scale
    return w, np.dot(w, (mu[0] + mu[1]) / 2)


# ---------------------------------------------------------------- GSDA (C3)

@nb.njit(cache=True)
def symmetric_kld(a, b, bins=100):
    """kld.m and compare.m: histograms over the joint range, bins empty in either class dropped."""
    low, high = min(a.min(), b.min()), max(a.max(), b.max())
    p, q = np.zeros(bins), np.zeros(bins)
    for v in a:
        p[min(int((v - low) / (high - low) * bins), bins - 1)] += 1
    for v in b:
        q[min(int((v - low) / (high - low) * bins), bins - 1)] += 1
    good = (p > 0) & (q > 0)
    if not good.any():
        return 0.0
    p, q = p[good] / p[good].sum(), q[good] / q[good].sum()
    return max(0.0, np.sum((p - q) * np.log(p / q)) / 2)


@nb.njit(cache=True)
def anisotropy(f1, f0):
    """D1 and D2 of Example_sda_gsda.m, as vectors of their diagonals."""
    k = f1.shape[1]
    eps = 2.220446049250313e-16
    kl = np.array([symmetric_kld(f1[:, j], f0[:, j]) for j in range(k)]) + eps
    omega = np.exp(np.mean(np.log(kl))) / kl
    alpha = (omega.max() - omega) / (omega.max() - omega.min())
    return (1 - alpha) + alpha * omega, omega


@nb.njit(cache=True)
def best_beta(gram, xty, yy, d1, d2, deltas, stop):
    """BestBeta.m over larsen.m, on Gram matrices. Returns the coefficients with the smallest residual
    over the l2 weights and the steps of each LARS-EN path. stop > 0 bounds the l1 norm, stop < 0 is
    minus the number of nonzero coefficients."""
    p = len(xty)
    best, best_res = np.zeros(p), np.inf
    for delta in deltas:
        g = gram / np.outer(d1, d1)
        for j in range(p):
            g[j, j] += delta * d2[j] / d1[j] ** 2
        c0 = xty / d1
        b, gb = np.zeros(p), np.zeros(p)
        active = np.empty(p, np.int64)
        is_active = np.zeros(p, np.bool_)
        chol = np.zeros((p, p))  # lower factor of g[active][:, active]
        k, step, dropped, finished = 0, 1, False, False
        while k < p and not finished and step < 8 * p:
            c = c0 - gb
            cmax, best_j = -1.0, -1
            for j in range(p):
                if not is_active[j] and abs(c[j]) > cmax:
                    cmax, best_j = abs(c[j]), j
            if not dropped:
                for i in range(k):
                    s = g[best_j, active[i]]
                    for m in range(i):
                        s -= chol[k, m] * chol[i, m]
                    chol[k, i] = s / chol[i, i]
                s = g[best_j, best_j]
                for m in range(k):
                    s -= chol[k, m] ** 2
                chol[k, k] = np.sqrt(max(s, 1e-300))
                active[k] = best_j
                is_active[best_j] = True
                k += 1
            else:
                dropped = False
            # least squares on the active set
            z = np.empty(k)
            for i in range(k):
                s = c0[active[i]]
                for m in range(i):
                    s -= chol[i, m] * z[m]
                z[i] = s / chol[i, i]
            for i in range(k - 1, -1, -1):
                s = z[i]
                for m in range(i + 1, k):
                    s -= chol[m, i] * z[m]
                z[i] = s / chol[i, i]
            g_ols = np.zeros(p)
            for i in range(k):
                row, coef = g[active[i]], z[i]
                for j in range(p):
                    g_ols[j] += coef * row[j]
            drop_gamma, drop_i = np.inf, -1
            for i in range(k - 1):
                old = b[active[i]]
                if old != z[i]:
                    ratio = old / (old - z[i])
                    if 0 < ratio < drop_gamma:
                        drop_gamma, drop_i = ratio, i
            gamma = 1.0
            if k < p:
                gamma = np.inf
                for j in range(p):
                    if not is_active[j]:
                        cd = g_ols[j] - gb[j]
                        for v in ((c[j] - cmax) / (cd - cmax), (c[j] + cmax) / (cd + cmax)):
                            if 0 < v < gamma:
                                gamma = v
                if gamma == np.inf:
                    break
            if drop_gamma < gamma:
                dropped, gamma = True, drop_gamma
            b_old, gb_old = b.copy(), gb.copy()
            for i in range(k):
                b[active[i]] += gamma * (z[i] - b[active[i]])
            gb += gamma * (g_ols - gb)
            step += 1
            if stop > 0:
                t2 = np.abs(b).sum()
                if t2 >= stop:
                    t1 = np.abs(b_old).sum()
                    s = (stop - t1) / (t2 - t1)
                    b, gb = b_old + s * (b - b_old), gb_old + s * (gb - gb_old)
                    finished = True
            # residual of the back-transformed, rescaled solution on the original data
            beta = b / d1
            fit2 = np.dot(b, gb) - delta * np.sum(d2 * beta ** 2)
            res = yy - 2 * (1 + delta) * np.dot(beta, xty) + (1 + delta) ** 2 * fit2
            if res < best_res:
                best_res, best = res, (1 + delta) * beta
            if dropped:
                j = active[drop_i]
                b[j] = 0.0
                is_active[j] = False
                for i in range(drop_i, k - 1):
                    active[i] = active[i + 1]
                k -= 1
                for r in range(drop_i, k):  # refactor from the removed row on
                    for i in range(r + 1):
                        s = g[active[r], active[i]]
                        for m in range(i):
                            s -= chol[r, m] * chol[i, m]
                        chol[r, i] = np.sqrt(max(s, 1e-300)) if i == r else s / chol[i, i]
            if stop < 0 and k >= -stop:
                finished = True
    return best


@nb.njit(cache=True)
def gsda(f, y, train, setting):
    """Coefficients for features centred and scaled to unit length on the training trials, and the
    decision value of every trial (positive for imagery). setting 0 is O5 (a), 1 is O5 (b).
    With two classes the optimal scores of gslda.m are fixed after its first pass at
    (sqrt(n0/n1), -sqrt(n1/n0)), so one call of BestBeta gives the converged solution."""
    k = f.shape[1]
    tr = np.flatnonzero(train)
    mean, length = np.empty(k), np.empty(k)
    for j in range(k):
        col = f[tr, j]
        mean[j] = col.mean()
        length[j] = np.sqrt(np.sum((col - mean[j]) ** 2))
    x = (f - mean) / length
    xt = x[tr]
    yt = y[tr]
    n1, n0 = float(np.sum(yt == 1)), float(np.sum(yt == 0))
    target = np.where(yt == 1, np.sqrt(n0 / n1), -np.sqrt(n1 / n0))
    d1, d2 = anisotropy(xt[yt == 1], xt[yt == 0])
    if setting == 0:
        deltas, stop = 10.0 ** np.linspace(0, -6, 10), int(np.floor(0.2 * k + 0.5))
    else:
        deltas, stop = np.array([1e-6]), -int(np.ceil(k / 2))
    beta = best_beta(xt.T @ xt, xt.T @ target, np.sum(target ** 2), d1, d2, deltas, stop)
    score = x @ beta
    m1, m0 = score[tr][yt == 1].mean(), score[tr][yt == 0].mean()
    return beta, (score - (m1 + m0) / 2) * np.sign(m1 - m0)


# ---------------------------------------------------------------- cross-validation

@nb.njit(parallel=True, cache=True)
def cv_csp(norm, var, y, fold):
    """Accuracy per repetition and fold for CSP with 3 pairs and LDA, for both features of O3
    (variance, log variance)."""
    acc = np.empty((2, 10, 10))
    for job in nb.prange(100):
        rep, k = job // 10, job % 10
        train = fold[rep] != k
        w, _ = csp(norm, y, train)
        p = w.shape[0]
        keep = np.array([0, 1, 2, p - 3, p - 2, p - 1])
        v = projected_variance(w[keep], var)
        for o3 in range(2):
            f = np.log(v) if o3 else v
            weights, bias = lda_weights(f, y, train)
            right = ((f @ weights > bias) == (y == 1)) & ~train
            acc[o3, rep, k] = right.sum() / (~train).sum()
    return acc


@nb.njit(cache=True)
def bank_features(norm, var, y, train):
    """First and last CSP filter of every band and window: trials x (2 x blocks)."""
    blocks, trials = norm.shape[0], norm.shape[1]
    out = np.empty((trials, 2 * blocks))
    for b in range(blocks):
        w, _ = csp(norm[b], y, train)
        pair = np.stack((w[0], w[-1]))
        out[:, 2 * b:2 * b + 2] = projected_variance(pair, var[b])
    return out


@nb.njit(parallel=True, cache=True)
def cv_bank(norm, var, y, fold, n_bands, single, methods, o3s, o5s):
    """Accuracy per method (0 PFBCSP, 1 PTFBCSP), O3, O5, repetition and fold. Entries not asked for are nan."""
    acc = np.full((2, 2, 2, 10, 10), np.nan)
    for job in nb.prange(100):
        rep, k = job // 10, job % 10
        train = fold[rep] != k
        first, last = single * n_bands, (single + 1) * n_bands
        many = (methods == 1).any()
        v = bank_features(norm if many else norm[first:last], var if many else var[first:last], y, train)
        for method in methods:
            part = v[:, 2 * first:2 * last] if (many and method == 0) else v
            for o3 in o3s:
                f = np.log(part) if o3 else part.copy()
                for o5 in o5s:
                    _, score = gsda(f, y, train, o5)
                    right = ((score > 0) == (y == 1)) & ~train
                    acc[method, o3, o5, rep, k] = right.sum() / (~train).sum()
    return acc
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/peterson-2020')
import mibci as m, numpy as np, resource
t=time.time();F=m.list_files();R=m.load_recordings(F);print('load',time.time()-t); pickle.dump(R,open('R.pkl','wb'))
for s in('02','09'):
    t=time.time();x,y=m.epochs(R,s);P=m.prepare(x,0);print(s,x.shape,y.mean(),'prep',time.time()-t,P['bank'][0].shape)
    rng=np.random.default_rng(1);fo=m.folds(y,rng,True)
    for k in range(2):
        t=time.time();a=m.cv_csp(P['csp'][0][0],P['csp'][1][0],y,fo);print('csp',a.mean((1,2)),time.time()-t)
        t=time.time();a=m.cv_bank(*P['bank'],y,fo,17,1,np.array([0,1]),np.array([0,1]),np.array([0,1]));print(a.mean((3,4)).round(3).tolist(),time.time()-t)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR; dev/bin/python t1.py; date -u
```

```
load 3.5988669395446777
02 (150, 15, 501) 0.5 prep 1.3812601566314697 (85, 150, 15, 15)
csp [0.77066667 0.81133333] 16.28760838508606
[[[0.782, 0.712], [0.796, 0.772]], [[0.759, 0.711], [0.711, 0.695]]] 24.386698246002197
csp [0.77066667 0.81133333] 0.006623029708862305
[[[0.782, 0.712], [0.796, 0.772]], [[0.759, 0.711], [0.711, 0.695]]] 1.1829614639282227
09 (160, 15, 501) 0.5 prep 1.4138832092285156 (85, 160, 15, 15)
csp [0.895    0.895625] 0.006933689117431641
[[[0.864, 0.878], [0.894, 0.9]], [[0.898, 0.888], [0.882, 0.879]]] 1.3540089130401611
csp [0.895    0.895625] 0.006983041763305664
[[[0.864, 0.878], [0.894, 0.9]], [[0.898, 0.888], [0.882, 0.879]]] 1.3551280498504639
1.043644
Sat Dec 26 09:39:57 UTC 2026
Shell cwd was reset to
```

**Agent**

A full grid takes about 2 minutes. Before trusting it, I'm testing the GSDA port against the KKT conditions and a synthetic case, then running the grid on one seed.

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q --python dev/bin/python scikit-learn; cat > kkt.py <<'E'
import sys; sys.path.insert(0,'entries/peterson-2020')
import mibci as m,numpy as np
from sklearn.linear_model import lars_path
rng=np.random.default_rng(0);bad=[]
for p,stop in((34,7),(170,34),(34,-17),(170,-85)):
  for rep in range(6):
    X=rng.standard_normal((144,p))+rng.standard_normal((144,1));X[:, :5]+=np.repeat([.5,-.5],72)[:,None];X-=X.mean(0);X/=np.linalg.norm(X,axis=0);y=np.repeat([1.,-1],72)
    d2=np.exp(rng.normal(size=p)*.5);d1=.5+.5*d2/d2.max()
    for de in((1.,1e-2,1e-6)):
        b=m.best_beta(X.T@X,X.T@y,y@y,d1,d2,np.array([de]),stop)/(1+de)*d1
        A=np.vstack([X,np.diag(np.sqrt(de*d2))])/d1;t=np.r_[y,np.zeros(p)]
        al,_,co=lars_path(A,t,method='lasso'); 
        # reference: evaluate MATLAB rule on sklearn path
        if stop>0:
            l1=abs(co).sum(0);i=np.searchsorted(l1,stop)
            if i<len(l1): s=(stop-l1[i-1])/(l1[i]-l1[i-1]);path=np.c_[co[:,:i],co[:,i-1]+s*(co[:,i]-co[:,i-1])]
            else: path=co
        else:
            nn=(abs(co)>1e-12).sum(0);i=np.argmax(nn>=-stop);path=co[:,:i+1]
        r=((y[:,None]-(1+de)*X@(path/d1[:,None]))**2).sum(0);ref=path[:,1:][:,np.argmin(r[1:])]
        bad.append(abs(b-ref).max()/abs(ref).max())
print('max rel diff to sklearn path',np.max(bad))
E
cat > grid.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/peterson-2020')
import mibci as m,numpy as np
R=pickle.load(open('R.pkl','rb'));A=np.array([0,1]);C=np.zeros((10,4,2,2,10,10));B=np.zeros((10,4,2,2,2,2,10,10));t=time.time()
for i,s in enumerate(m.SUBJECTS):
    x,y=m.epochs(R,s);rng=np.random.default_rng([1,i]);fo=[m.folds(y,rng,True),m.folds(y,rng,False)]
    for o in range(4):
        P=m.prepare(x,o)
        for k in(0,1): C[i,o,k]=m.cv_csp(P['csp'][0][0],P['csp'][1][0],y,fo[k]);B[i,o,k]=m.cv_bank(*P['bank'],y,fo[k],17,1,A,A,A)
print(time.time()-t);np.savez('g.npz',C=C,B=B)
c=100*C.mean((-1,-2));b=100*B.mean((-1,-2))
np.set_printoptions(linewidth=200,precision=1,suppress=True)
print('CSP [o1][o6][o3]\n',c.mean(0));print('PF [o1][o6][o3][o5]\n',b[:,:,:,0].mean(0));print('PTF\n',b[:,:,:,1].mean(0))
print('persub csp o1=0 strat',c[:,0,0].T);print(b[:,0,0,0,1].T);print(b[:,0,0,1,1].T)
E
(time dev/bin/python kkt.py) 2>&1 | grep -v sys; dev/bin/python grid.py
```

```
max rel diff to sklearn path 2.7221493532164487e-14

real	0m2.277s
user	0m2.123s
173.1249599456787
CSP [o1][o6][o3]
 [[[76.1 77.6]
  [75.7 77.1]]

 [[75.3 76.8]
  [75.3 76.8]]

 [[75.8 77.4]
  [75.8 77.3]]

 [[75.3 76.7]
  [75.2 76.8]]]
PF [o1][o6][o3][o5]
 [[[[75.8 74.4]
   [78.1 77.5]]
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; P=entries/peterson-2020/mibci.py
cat > prof.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/peterson-2020')
import mibci as m,numpy as np
R=pickle.load(open('R.pkl','rb'));x,y=m.epochs(R,'05');Q=m.prepare(x,0);fo=m.folds(y,np.random.default_rng(1),True);tr=fo[0]!=0
v=m.bank_features(*Q['bank'],y,tr);[m.gsda(v.copy(),y,tr,k) for k in(0,1)];
for nme,f in(('csp',lambda:m.bank_features(*Q['bank'],y,tr)),('gsda a',lambda:m.gsda(v,y,tr,0)),('gsda b',lambda:m.gsda(v,y,tr,1)),('gsda a pf',lambda:m.gsda(v[:,:34].copy(),y,tr,0))):
    t=time.time();[f() for _ in range(20)];print(nme,(time.time()-t)/20*1e3,'ms')
A=np.array([0,1]);m.cv_bank(*Q['bank'],y,fo,17,1,A,A,A);t=time.time();r=m.cv_bank(*Q['bank'],y,fo,17,1,A,A,A);print('all',time.time()-t,r.mean((3,4)).ravel())
E
dev/bin/python prof.py
sed -i 's/^@nb.njit(cache=True)\ndef best_beta/X/' $P
python3 - <<E
p='$P';s=open(p).read()
s=s.replace('@nb.njit(cache=True)\ndef best_beta','@nb.njit(cache=True, fastmath={"reassoc", "contract", "nsz"})  # lets loops vectorise\ndef best_beta')
open(p,'w').write(s)
E
dev/bin/python prof.py; dev/bin/python kkt.py
```

```
csp 6.781661510467529 ms
gsda a 10.296046733856201 ms
gsda b 1.6307473182678223 ms
gsda a pf 0.15380382537841797 ms
all 1.2131307125091553 [0.850625 0.860625 0.878125 0.889375 0.811875 0.790625 0.869375 0.846875]
csp 6.771647930145264 ms
gsda a 8.404481410980225 ms
gsda b 1.424241065979004 ms
gsda a pf 0.15856027603149414 ms
all 1.0746171474456787 [0.850625 0.860625 0.878125 0.889375 0.811875 0.790625 0.869375 0.846875]
max rel diff to sklearn path 3.12336183794024e-14
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; P=entries/peterson-2020/mibci.py
python3 - <<E
p='$P';s=open(p).read()
s=s.replace('def cv_csp(norm, var, y, fold):','def cv_csp(norm, var, y, fold, filters_on_all=False):')
s=s.replace('''    (variance, log variance)."""
''','''    (variance, log variance). filters_on_all learns the filters on all trials, test trials included,
    which is not cross-validation of the whole pipeline and serves only as a diagnostic."""
''')
s=s.replace('w, _ = csp(norm, y, train)\n        p =','w, _ = csp(norm, y, train | filters_on_all)\n        p =')
s=s.replace('def cv_bank(norm, var, y, fold, n_bands, single, methods, o3s, o5s):','def cv_bank(norm, var, y, fold, n_bands, single, methods, o3s, o5s, filters_on_all=False):')
s=s.replace('var if many else var[first:last], y, train)','var if many else var[first:last], y,\n                          train | filters_on_all)')
s=s.replace('''    """Accuracy per method (0 PFBCSP, 1 PTFBCSP), O3, O5, repetition and fold. Entries not asked for are nan."""''','''    """Accuracy per method (0 PFBCSP, 1 PTFBCSP), O3, O5, repetition and fold. Entries not asked for
    are nan. filters_on_all as in cv_csp."""''')
s+='''

# ---------------------------------------------------------------- Figure 8 and Figure 10

@nb.njit(parallel=True, cache=True)
def held_out_variances(norm, var, y, fold):
    """Variance of the held-out trials on the two filters of each end: repetition x trial x filter.
    Filters 0 and 1 are the last two (largest rest variance in training), 2 and 3 the first two."""
    out = np.empty((10, len(y), 4))
    for job in nb.prange(100):
        rep, k = job // 10, job % 10
        test = np.flatnonzero(fold[rep] == k)
        w, _ = csp(norm, y, fold[rep] != k)
        p = w.shape[0]
        out[rep][test] = projected_variance(w[np.array([p - 1, p - 2, 0, 1])], var[test])
    return out


def top_maps(prepared, y, train, n_bands=len(BANDS)):
    """Most significant filter and pattern of each method on one training set (Figure 10).
    Patterns are the columns of the transposed inverse of the filter matrix (MI detection
    performance, paragraph 1). Returns {(method, O3, choice): (filter, pattern, block)}."""
    out = {}
    norm, var = prepared["csp"][0][0], prepared["csp"][1][0]
    w, lam = csp(norm, y, train)
    patterns = np.linalg.inv(w)
    keep = np.array([0, 1, 2, -3, -2, -1])
    top = int(np.argmax(np.abs(lam - 0.5)))
    v = projected_variance(w[keep], var)
    for o3 in (0, 1):
        out["CSP", o3, "eigenvalue"] = (w[top], patterns[:, top], -1)
        f = np.log(v) if o3 else v
        f = f / f[train].std(0, ddof=1)
        i = keep[int(np.argmax(np.abs(lda_weights(f, y, train)[0])))]
        out["CSP", o3, "LDA weight"] = (w[i], patterns[:, i], -1)
    norm, var = prepared["bank"]
    single = slice(SINGLE * n_bands, (SINGLE + 1) * n_bands)
    for method, blocks in (("PFBCSP", single), ("PTFBCSP", slice(None))):
        v = bank_features(norm[blocks], var[blocks], y, train)
        for o3 in (0, 1):
            for o5 in (0, 1):
                beta, _ = gsda(np.log(v) if o3 else v, y, train, o5)
                j = int(np.argmax(np.abs(beta)))
                w, _ = csp(norm[blocks][j // 2], y, train)
                i = 0 if j % 2 == 0 else -1
                out[method, o3, "GSDA " + "ab"[o5]] = (w[i], np.linalg.inv(w)[:, i], j // 2)
    return out
'''
open(p,'w').write(s)
E
cat > t2.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/peterson-2020')
import mibci as m,numpy as np
from collections import Counter
np.set_printoptions(linewidth=200,precision=2,suppress=True)
g=np.load('g.npz');c=100*g['C'].mean((-1,-2));print('sub-10 csp',c[8].ravel(),'below mcat',np.argwhere(c<56.25)); b=100*g['B'].mean((-1,-2));print('below mcat bank',len(np.argwhere(b<56.25)), 'sub10 bank min',b[8].min())
R=pickle.load(open('R.pkl','rb'));t=time.time();A0=np.array([0]);A=np.array([0,1])
for i,s in enumerate(m.SUBJECTS):
    x,y=m.epochs(R,s);fo=m.folds(y,np.random.default_rng([1,i]),True);line=[]
    for o in range(4):
        n,v=m.prepare(x,o,False)['csp'];h=m.held_out_variances(n[0],v[0],y,fo)
        d=h[:,y==0].mean((0,1))/h[:,y==1].mean((0,1));line.append(d.round(2).tolist())
    P=m.prepare(x,0);xn,_=m.epochs(R,s,True);N=m.prepare(xn,0)
    q=lambda P,l:[100*m.cv_csp(P['csp'][0][0],P['csp'][1][0],y,fo,l).mean((1,2))]+[100*np.nanmean(m.cv_bank(*P['bank'],y,fo,17,1,A,A,A0,l)[:,:,0],(2,3))]
    print(s,'rest/MI var',line,'clean',*[z.round(1).tolist() for z in q(P,False)],'noisy',*[z.round(1).tolist() for z in q(N,False)],'leak',*[z.round(1).tolist() for z in q(P,True)],flush=True)
    if s=='03':
        K=['Pz','Cz','T6','T4','F8','P4','C4','F4','Fz','T5','T3','F7','P3','C3','F3'];cn={}
        for r in range(10):
            for k in range(10):
                for key,(w,a,bl) in m.top_maps(P,y,fo[r]!=k).items(): cn.setdefault(key,Counter())[K[np.argmax(abs(a))]]+=1
        for k_,v_ in cn.items(): print('   ',k_,dict(v_))
print(time.time()-t)
E
dev/bin/python t2.py
```

```
sub-10 csp [59.62 59.31 58.19 57.94 58.19 57.94 57.94 57.44 57.75 58.88 57.63 58.44 58.31 58.44 57.44 58.19] below mcat []
below mcat bank 8 sub10 bank min 56.43749999999999
02 rest/MI var [[1.75, 1.11, 0.62, 0.96], [1.7, 1.1, 0.63, 0.98], [1.74, 1.08, 0.62, 0.97], [1.68, 1.07, 0.64, 1.02]] clean [77.1, 81.1] [[78.2, 79.6], [75.9, 71.1]] noisy [77.4, 80.7] [[77.9, 78.3], [76.5, 71.7]] leak [83.7, 86.3] [[89.0, 91.7], [96.7, 99.5]]
03 rest/MI var [[1.18, 1.07, 0.73, 1.02], [1.17, 1.02, 0.72, 1.03], [1.19, 1.04, 0.72, 1.03], [1.15, 0.92, 0.73, 0.98]] clean [68.2, 72.6] [[69.4, 74.4], [86.1, 89.1]] noisy [67.2, 69.1] [[64.7, 70.1], [84.4, 88.9]] leak [81.0, 82.7] [[85.6, 87.2], [93.5, 96.8]]
    ('CSP', 0, 'eigenvalue') {'T6': 58, 'C4': 25, 'P3': 17}
    ('CSP', 0, 'LDA weight') {'T5': 37, 'T4': 14, 'T6': 16, 'P3': 21, 'C4': 8, 'F7': 4}
    ('CSP', 1, 'eigenvalue') {'T6': 58, 'C4': 25, 'P3': 17}
    ('CSP', 1, 'LDA weight') {'T5': 15, 'T4': 10, 'T6': 39, 'P3': 18, 'C4': 15, 'F7': 3}
    ('PFBCSP', 0, 'GSDA a') {'T6': 39, 'T4': 22, 'C3': 13, 'C4': 5, 'P3': 7, 'Cz': 2, 'Fz': 6, 'P4': 4, 'F7': 1, 'T5': 1}
    ('PFBCSP', 0, 'GSDA b') {'F7': 6, 'P4': 7, 'F4': 2, 'T4': 23, 'C4': 4, 'C3': 10, 'T6': 18, 'Fz': 10, 'T5': 4, 'P3': 14, 'Cz': 2}
    ('PFBCSP', 1, 'GSDA a') {'T6': 48, 'C3': 14, 'T4': 16, 'P4': 4, 'C4': 1, 'P3': 4, 'Fz': 10, 'Cz': 1, 'F8': 1, 'T5': 1}
    ('PFBCSP', 1, 'GSDA b') {'Fz': 10, 'P4': 2, 'C3': 18, 'T4': 16, 'T6': 35, 'C4': 3, 'P3': 8, 'F7': 3, 'T3': 1, 'F8': 2, 'Cz': 1, 'T5': 1}
    ('PTFBCSP', 0, 'GSDA a') {'T5': 80, 'T4': 5, 'T6': 13, 'C3': 2}
    ('PTFBCSP', 0, 'GSDA b') {'T6': 61, 'Fz': 2, 'F8': 5, 'T4': 5, 'T5': 16, 'C3': 4, 'Cz': 2, 'F7': 3, 'T3': 1, 'F3': 1}
    ('PTFBCSP', 1, 'GSDA a') {'T5': 94, 'C3': 2, 'T6': 1, 'F8': 1, 'Fz': 1, 'T4': 1}
    ('PTFBCSP', 1, 'GSDA b') {'T5': 87, 'F8': 2, 'Cz': 2, 'C3': 1, 'T6': 3, 'P3': 1, 'T4': 2, 'Fz': 2}
04 rest/MI var [[1.03, 1.29, 0.28, 0.51], [1.03, 1.26, 0.28, 0.52], [1.02, 1.3, 0.28, 0.51], [1.01, 1.27, 0.
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else {}
def show(d,k='',lvl=0):
    if isinstance(d,dict):
        if 'properties' in d:
            print('  '*lvl+k,'req',d.get('required'),'addl',d.get('additionalProperties'))
            for a,b in d['properties'].items(): show(b,a,lvl+1)
        elif 'items' in d: print('  '*lvl+k,'[]'); show(d['items'],'item',lvl+1)
        else: print('  '*lvl+k,{x:(y if len(str(y))<260 else str(y)[:260]) for x,y in d.items() if x!='description'})
        for x in('allOf','anyOf','oneOf','if','then'): 
            if x in d and 'properties' in d: print('  '*lvl,x,json.dumps(d[x])[:900])
show(s,'attempt')
for a,b in s.get('$defs',{}).items(): show(b,a)
E
sed -n 150,420p tools/entry.py; cat questions/README.md | head -30
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempt req ['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes'] addl False
  schema_version {'const': 3}
  id {'type': 'string', 'pattern': '^[a-z0-9]+(-[a-z0-9]+)*$'}
  datasets []
    item req ['archive', 'id', 'version', 'relation'] addl False
      archive {'type': 'string', 'pattern': '^[a-z][a-z0-9-]*$'}
      id {'type': 'string', 'minLength': 1}
      version {'type': 'string', 'minLength': 1}
      modified {'type': 'string', 'format': 'date-time'}
      doi {'type': 'string', 'pattern': '^10\\.[0-9]{4,9}/.+$'}
      relation {'enum': ['primary', 'reuses']}
     if {"properties": {"archive": {"const": "dandi"}}}
     then {"properties": {"id": {"pattern": "^[0-9]{6}$"}}}
  missing_datasets []
    item req ['why'] addl False
[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import urllib.request,json,urllib.parse
def get(u):
    try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'user-agent':'python'}),timeout=25))
    except Exception as e: return str(e)
for q in ['creators.name:"Peterson, Victoria"','titles.title:"motor imagery" AND (descriptions.description:"Ant Neuro" OR descriptions.description:"eego")']:
    d=get('https://api.datacite.org/dois?page[size]=40&query='+urllib.parse.quote(q))
    if isinstance(d,str): print(d); continue
    print(d['meta']['total']); [print(x['id'],x['attributes']['titles'][0]['title'][:110],x['attributes']['publicationYear']) for x in d['data']]
E
cat > sync.py <<'E'
exec(open('emg2.py').read().split('t0=time.time()')[0])
for s in '02 03 04 05 06 07 08 09 10 12'.split():
    e=D[f'sub-{s}/eeg/sub-{s}_task-MIvsRest_run-0_eeg.edf'];ev=sorted((q[0],q[2]) for q in e['ev'] if q[2] in('OVTK_GDF_Right','OVTK_GDF_Tongue'))
    x=env(filt(E[s,0][0]),3);r=[]
    for t,l in ev:
        i=int(t*200); r.append((l[9]=='R',*(x[i:i+800].mean(0)/np.median(x,0)))) if i+800<len(x) else None
    r=np.array(r,float);print(s,'grasp',r[r[:,0]==1,1:].mean(0).round(1),'rest',r[r[:,0]==0,1:].mean(0).round(1),len(r))
E
dev/bin/python sync.py
```

```
51
10.5281/zenodo.23424727 Mapping Brain–Computer Interface Research in Latin America: A Scientometric Perspective — Data and Code 2026
10.5281/zenodo.25017166 Mapping Brain–Computer Interface Research in Latin America: A Scientometric Perspective — Data and Code 2026
10.3217/978-3-99161-050-2-135 Supporting the user learning process in MI-BCI based on 
 backward adaptation and neurofeedback 2025
10.3217/978-3-99161-050-2-125 Minimal calibration MI-BCIs via inter-subject transfer 
 learning with optimal transport 2025
10.3217/978-3-99161-050-2-104 Can sex be decoded from MI features in deep learning
 based BCIs?: an exploratory analysis 2025
10.3217/978-3-85125-962-9-146 Denoising acoustic-induced vibration artifact in intracranial EEG recordings via a phase-coupling decompositio 2024
10.3217/978-3-85125-962-9-134 Co-adaptive BCI based on supervised domain adaptation: results in motor imagery simulated data 2024
10.5281/zenodo.23425399 Mapping Brain–Computer Interface Research in Latin America: A Scientometric Perspective — Data and Code 2026
10.5281/zenodo.23424728 Mapping Brain–Computer Interface Research in Latin America: A Scientometric Perspective — Data and Code 2026
10.5281/zenodo.19461723 MNE-Python 2026
10.5281/zenodo.592483 MNE-Python 2026
10.5281/zenodo.22712317 MNE-Python 2026
10.5281/zenodo.22711578 MNE-Python 2026
10.5281/zenodo.22680232 MNE-Python 2026
10.5281/zenodo.18720294 Supporting Information: Individual Decision-Making in Coupled Agent-Environment Systems 2026
10.5281/zenodo.18720295 Supporting Information: Individual Decision-Making in Coupled Agent-Environment Systems 2026
[... 38 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/4facc7dea18d8917e9fc519fb907283a/dataviz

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
cd  cat .gitignore; sed -n 420,560p tools/entry.py; grep -n "MAX\|limit\|literal" tools/entry.py | head -30
```

```
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.DS_Store
executed/
site/
paper/
targets/local.json

# The protocol, laid over the checkout from encore-protocol at the version protocol.lock names
# (tools/protocol.sh). A file the protocol adds needs a line here; CI checks that laying it leaves the checkout clean.
/.protocol/
/docs/agents/
/docs/archives.md
/docs/archives/
/docs/author-responses.md
/docs/design.md
/docs/encore.md
/docs/outside-runs.md
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -m12 "slot\|#[0-9a-f]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/4facc7dea18d8917e9fc519fb907283a/dataviz/references/palette.md | cut -c1-260
cd entries/peterson-2020
cat >> mibci.py <<'E'


# ---------------------------------------------------------------- outside inputs

C1 = "https://raw.githubusercontent.com/vpeterson/MI-OpenBCI/57b4c04fd9f3d02bac85380cd86ddbad74973000/"
RELEASED = ("https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/"
            "d3367b617bbc5b15aba87d8e9ac1d61397c59cfe/")
FS_EMG = 200


def load_emg(subjects):
    """The two EMG channels of RUN0 to RUN4 from the "EMG Data" folder of C1, keyed by (subject, run)."""
    def load(key):
        raw = fetch(f"{C1}EMG%20Data/S{key[0]}/OpenBCI-RAW-S{key[0]}_S1R{key[1]}.txt")
        lines = [line for line in raw.split(b"\n") if line.strip() and not line.startswith(b"%")]
        return key, np.array([line.split(b",")[1:3] for line in lines], dtype=float)

    with ThreadPoolExecutor(6) as pool:
        return dict(pool.map(load, [(s, r) for s in subjects for r in range(5)]))


def emg_filtered(x):
    """50 Hz comb notch (Q 35) and 5th order 10 Hz high-pass, both zero phase (filterRawEMG.m, C1)."""
    b, a = iircomb(50, 35, ftype="notch", fs=FS_EMG)
    return sosfiltfilt(butter(5, 10, "highpass", fs=FS_EMG, output="sos"), filtfilt(b, a, x, axis=0), axis=0)


def emg_envelope(x, order=3):
    """Mean removed, rectified, 40 Hz zero-phase low-pass (order 3 in the paper, 4 in EnvelopeEMG.m)."""
    return sosfiltfilt(butter(order, 40, "lowpass", fs=FS_EMG, output="sos"), np.abs(x - x.mean(0)), axis=0)


def emg_limit(run0, order=3, start=10.2):
    """5 x the SD of the envelope of a 0.25-s rest segment of RUN0, cut before the envelope is computed."""
    i = int(round(start * FS_EMG))
    return 5 * emg_envelope(emg_filtered(run0)[i:i + 50], order).std(0, ddof=1)


def active_windows(envelope, limit, onsets, before=0.5, length=5.0):
    """Active 0.05-s windows per trial and channel; trials that run past the end are nan."""
    n = int(round(length * FS_EMG))
    out = np.full((len(onsets), 2), np.nan)
    for t, onset in enumerate(onsets):
        i = int(round((onset - before) * FS_EMG))
        if i + n <= len(envelope):
            out[t] = (envelope[i:i + n].reshape(-1, 10, 2).mean(1) > limit).sum(0)
    return out


def released_epochs(subject):
    """The epochs and labels (1 imagery, 0 rest) the authors released for a subject (Database-MIOpenBCI)."""
    content = scipy.io.loadmat(io.BytesIO(fetch(f"{RELEASED}S{subject}.mat")))
    name = [k for k in content if not k.startswith("_")][0]
    data = content[name]
    while data.dtype == object:
        data = data[0, 0]

    def field(key):
        value = data[key]
        while value.dtype == object:
            value = value[0, 0]
        return value
    return name, field("x").transpose(2, 1, 0), (field("y").ravel() == 1).astype(int)
E
python3 - <<'E'
s=open('mibci.py').read()
s=s.replace("import hashlib\nimport json","import hashlib\nimport io\nimport json").replace("import numpy as np\nfrom scipy.signal import butter, sosfilt, sosfiltfilt","import numpy as np\nimport scipy.io\nfrom scipy.signal import butter, filtfilt, iircomb, sosfilt, sosfiltfilt")
s=s.replace('def top_maps(prepared, y, train, n_bands=len(BANDS)):','def top_maps(prepared, y, train, multiple=True, n_bands=len(BANDS)):')
s=s.replace('''    for method, blocks in (("PFBCSP", single), ("PTFBCSP", slice(None))):''','''    for method, blocks in (("PFBCSP", single), ("PTFBCSP", slice(None)))[:2 if multiple else 1]:''')
s=s.replace("import urllib.parse\n","").replace("(README of the demo notebook)","(named so in Code/Demo_datause.ipynb of the dataset)")
s=s.replace("- GSDA: C3's","- EMG: the criterion of emg-one-subject-excluded, from the paper's section on corrupted trials and\n  C1's EMG code, each cited at the function.\n- GSDA: C3's")
open('mibci.py','w').write(s)
E
printf 'ipykernel\nmatplotlib\nnumba\nnumpy\npandas\nscipy\n' > requirements.in
cat ../fouke-2025/entry.yaml | head -3; ls; head -20 entries/fouke-2025/requirements.lock.txt | grep -i ipyk; grep -n ipykernel tools/entry.py
```

```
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
schema_version: 1
name: fouke-2025
type: reproduction
__pycache__
mibci.py
requirements.in
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
```

**Agent calls Bash**

```bash
cd entries/peterson-2020; sed -i /ipykernel/d requirements.in; grep -n "series-[23]:" /tmp/claude-1001/bundled-skills/2.1.354/4facc7dea18d8917e9fc519fb907283a/dataviz/references/palette.md | head -4
cat > $TMPDIR/build.py <<'PY'
import nbformat as nbf,sys,os
exec(open(os.environ['TMPDIR']+'/texts.py').read())   # RES, SUMMARY, HEADER_TABLE
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags): 
    c=nbf.v4.new_code_cell(s.strip('\n'))
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
md(HEADER)
code('''
import collections
import time
import warnings
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.signal import welch

import mibci as m

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 300)
np.set_printoptions(linewidth=180, suppress=True)
started = time.time()
FILES = m.list_files()
REC = m.load_recordings(FILES)
print(f"{len(REC)} recordings from {m.DATASET} snapshot {m.VERSION}, each matching the MD5 in its id, in {time.time() - started:.0f} s")
''')
md('''
## Data check

Each check of the description against the values is stated under its output.
''')
code('''
rows = []
for (s, r), rec in sorted(REC.items()):
    onsets, labels = m.cues(rec)
    sd = rec["x"].std(1)
    rows.append({"subject": s, "run": r, "channels": len(rec["channels"]), "fs": rec["fs"], "seconds": rec["x"].shape[1] / rec["fs"],
                 "imagery": labels.sum(), "rest": (labels == 0).sum(), "first_cue_s": onsets[0].round(2),
                 "min_gap_s": np.diff(onsets).min().round(2), "max_gap_s": np.diff(onsets).max().round(2),
                 "median_sd": np.median(sd).round(1), "max_sd": sd.max().round(1), "worst": rec["channels"][int(sd.argmax())],
                 "max_abs": np.abs(rec["x"]).max().round(0)})
info = pd.DataFrame(rows)
print(info.to_string(index=False))
print("\\nChannel order identical in all files:", len({tuple(rec["channels"]) for rec in REC.values()}) == 1, REC["02", 1]["channels"])
print("EDF unit field:", sorted({u for rec in REC.values() for u in rec["units"]}), "; prefilter field:",
      sorted({u for rec in REC.values() for u in rec["prefilter"]}))
people = pd.read_csv(FILES["participants.tsv"]["urls"][0], sep="\\t")
print("\\n", people.to_string(index=False))
print(f"\\nmean age {people.age.mean():.1f}, SD {people.age.std():.1f}; paper, for 12 subjects: 25.9, 3.7")
''','sanity')
md('''
The dataset holds the 10 subjects the paper analysed, each with RUN0 (5 imagery and 5 rest cues, real
grasping) and RUN1 to RUN4 (20 and 20 cues), 15 channels at 125 Hz, as described. The one exception is
`sub-02` run 3, with 15 and 15 cues. Cues start 33 s into a run and follow each other by 9 to 11 s, which fits
the protocol (20 s of baseline, 7 s trial, random break). The two of the paper's 12 subjects it dropped are not
in the dataset. No unit is written in the EDF files; `channels.tsv` says microvolts, and the medians of the
channel SDs are of the size of scalp EEG with line noise.
''')
code('''
# Recordings deposited twice: equal files, equal cue times, or correlated traces.
keys = sorted(REC)
print("Distinct file checksums:", len({f["id"] for n, f in FILES.items() if n.endswith("_eeg.edf")}), "of", len(keys))
same_cues, correlated = [], []
short = {k: REC[k]["x"][:, 2000:14000] - REC[k]["x"][:, 2000:14000].mean(1, keepdims=True) for k in keys}
for i, a in enumerate(keys):
    for b in keys[i + 1:]:
        ca, cb = m.cues(REC[a])[0], m.cues(REC[b])[0]
        if len(ca) == len(cb) and np.abs(ca - cb).max() < 0.5:
            same_cues.append((a, b))
        r = (short[a] * short[b]).sum(1) / np.sqrt((short[a] ** 2).sum(1) * (short[b] ** 2).sum(1))
        if np.median(np.abs(r)) > 0.5:
            correlated.append((a, b, round(float(np.median(np.abs(r))), 2)))
print("Pairs with the same cue times:", same_cues or "none", "; pairs with correlated traces:", correlated or "none")

# The authors released the 4-s epochs they analysed, by subject, in another repository. Same trials here?
def compare(item):
    k, s = item
    name, x_rel, y_rel = m.released_epochs(s)
    x, y = m.epochs(REC, s, noisy=True)
    x_clean, _ = m.epochs(REC, s)
    c3 = REC[s, 1]["channels"].index("C3")
    r = lambda a: np.median([np.corrcoef(a[t, c3], x_rel[t, c3])[0, 1] for t in range(len(y))])
    return {"released file": f"{name}.mat field" if False else f"S{s}.mat", "its variable": name, "subject here": f"sub-{s}",
            "paper's Subject": k + 1, "trials released": len(y_rel), "trials here": len(y),
            "labels equal": int((y == y_rel).sum()), "r C3, as recorded": round(r(x), 4), "r C3, 1-40 Hz filtered": round(r(x_clean), 4)}

with ThreadPoolExecutor(3) as pool:
    print("\\nReleased epochs against this dataset (median correlation over trials):")
    print(pd.DataFrame(pool.map(compare, enumerate(m.SUBJECTS))).to_string(index=False))
'''.replace('f"{name}.mat field" if False else ',''),'sanity','finding-released-epochs-unfiltered')
md('''
No recording is deposited twice. The epochs the authors released (Database-MIOpenBCI) have the same trials
and labels, in the same order, as the epochs cut here, and name the subjects S01 to S10 in the order used
here, so Subject 1 of the paper is `sub-02` and Subject 9 is `sub-10`. Their traces equal the signal as
recorded, not the filtered one, though that repository describes them as filtered 1 to 40 Hz.

**Clock of the cues.** The cues are annotations in the EDF files, on the clock of the signal. Whether they fit
the signal is checked by decoding imagery against rest with the CSP pipeline of the paper in the 2 s window of
the task (0.5 to 2.5 s) and in one of the same length before the cue (-2.5 to -0.5 s), where the class is not
yet known.
''')
code('''
rng = np.random.default_rng(m.seed("sanity"))
rows = []
for s in m.SUBJECTS:
    before = []
    for r in range(1, 5):
        x = m.clean(REC[s, r]["x"])
        before.append(np.stack([x[:, i:i + 4 * m.FS + 1] for i in np.round((m.cues(REC[s, r])[0] - 3) * m.FS).astype(int)]))
    task, y = m.epochs(REC, s)
    fold = m.folds(y, rng, True)
    acc = {}
    for name, x in (("task", task), ("before cue", np.concatenate(before))):
        norm, var = m.covariances(x, 8, 30, [0.5], 0)
        acc[name] = 100 * m.cv_csp(norm[0], var[0], y, fold)[1].mean()
    rows.append({"subject": s, **acc})
clock = pd.DataFrame(rows).round(1)
print("CSP accuracy (%), log variance features, 10 x 10 folds:")
print(clock.to_string(index=False))
print("mean:", clock[["task", "before cue"]].mean().round(1).to_dict())
''','sanity')
md(CLOCK)
md('''
### Problems found in the files

One cell for each, which can be run after the first cell of the notebook.
''')
code('''
# The short run of the paper's Subject 1 is run 3 here. The paper says it is RUN4.
for r in range(1, 5):
    onsets, labels = m.cues(REC["02", r])
    print(f"sub-02 run-{r}: {len(onsets)} cues, last at {onsets[-1]:.0f} s of {REC['02', r]['x'].shape[1] / m.FS:.0f} s")
''','finding-short-run')
code('''
# No KVIQ-10 scores and no EMG in the snapshot.
import json
print("participants.tsv columns:", list(pd.read_csv(FILES["participants.tsv"]["urls"][0], sep="\\t").columns))
texts = {n: m.fetch(f["urls"][0]).decode() for n, f in FILES.items() if "/" not in n}
print("top-level files that name KVIQ:", [n for n, t in texts.items() if "kviq" in t.lower()] or "none")
print("files that name EMG:", [n for n in FILES if "emg" in n.lower()] or "none")
print("channel types:", sorted(set(pd.read_csv(FILES["task-MIvsRest_channels.tsv"]["urls"][0], sep="\\t")["Type"])))
''','finding-no-kviq-no-emg')
code('''
# Events and filters. There are no events.tsv files; the cues are EDF annotations with other names.
print("events.tsv files:", sum(n.endswith("_events.tsv") for n in FILES))
print("levels in task-MIvsRest_events.json:", json.loads(texts["task-MIvsRest_events.json"])["value"]["Levels"])
print("annotation names:", sorted({name for _, name in REC["03", 1]["events"]}))
side = json.loads(m.fetch(FILES["sub-03/eeg/sub-03_task-MIvsRest_run-1_eeg.json"]["urls"][0]))
print("SoftwareFilters in the sidecar:", side["SoftwareFilters"])
print("README:", texts["README"][texts["README"].index("During acquisition"):].strip())
''','finding-events-and-filters')
code('''
# The start dates in the EDF headers are all one day, in the order of the subjects.
starts = pd.DataFrame([{"subject": s, "run": r, "start": rec["start"]} for (s, r), rec in sorted(REC.items())])
print(starts.pivot(index="subject", columns="run", values="start").to_string())
''','finding-start-times')
md('''
The ten sessions of about 1.5 hours cannot all have been recorded on 3 November 2021 (the paper is from 2020), so the
start dates and times in the headers are not those of the recordings.

## Claims

### mcat-trial-counts

> Subject 1 has 150 trials, because RUN4 has 30 trials instead of 40, and every other subject has 160; the
> minimum classification accuracy threshold (MCAT) is therefore 56.66% for Subject 1 and 56.25% for the others.
''')
code('''
trials = info[info.run > 0].groupby("subject")[["imagery", "rest"]].sum().sum(axis=1)
MCAT = {}
for s, n in trials.items():
    k = int(np.flatnonzero(stats.binom.cdf(np.arange(n + 1), n, 0.5) >= 0.95)[0])
    MCAT[s] = 100 * k / n
    print(f"Subject {m.SUBJECTS.index(s) + 1} (sub-{s}): {n} trials, MCAT {k}/{n} = {MCAT[s]:.4f}%")
print("Trials per run of Subject 1:", info[(info.subject == "02") & (info.run > 0)].set_index("run")[["imagery", "rest"]].sum(axis=1).to_dict())
''','claim:mcat-trial-counts')
md(RES['mcat'])
md('''
### emg-one-subject-excluded

> In one subject more than half of the EEG trials were contaminated by muscle activity, and that subject was excluded.

The EMG is not in the dataset. It is in the repository the paper links (C1), for 11 subjects, S13 among them, whom
C1 names as the one excluded. The cue times come from this dataset; the ones of S13 are in neither place. First,
RUN0 shows whether the EMG, which was started by hand, fits the cues: the subjects grasped in its imagery-cue trials.
''')
code('''
started = time.time()
EMG = m.load_emg(m.SUBJECTS + ["13"])
print(f"{len(EMG)} EMG files in {time.time() - started:.0f} s")
rows = []
for s in m.SUBJECTS:
    onsets, labels = m.cues(REC[s, 0])
    env = m.emg_envelope(m.emg_filtered(EMG[s, 0]))
    level = np.array([env[int(t * 200):int(t * 200) + 800].mean(0) if t * 200 + 800 <= len(env) else [np.nan] * 2 for t in onsets])
    level /= np.median(env, axis=0)
    active = m.active_windows(env, m.emg_limit(EMG[s, 0]), onsets)
    rows.append({"subject": s, "grasp ch1": np.nanmean(level[labels == 1, 0]), "grasp ch2": np.nanmean(level[labels == 1, 1]),
                 "rest ch1": np.nanmean(level[labels == 0, 0]), "rest ch2": np.nanmean(level[labels == 0, 1]),
                 "median active windows of 100, grasp": np.nanmedian(np.nanmax(active[labels == 1], axis=1)),
                 "grasp trials flagged": int((np.nanmax(active[labels == 1], axis=1) >= 50).sum())})
print("RUN0: EMG envelope over the 4-s trial, relative to the median of the run:")
print(pd.DataFrame(rows).round(1).to_string(index=False))
''')
code('''
rows = []
for order in (3, 4):
    for s in m.SUBJECTS:
        limit = m.emg_limit(EMG[s, 0], order)
        n = np.concatenate([m.active_windows(m.emg_envelope(m.emg_filtered(EMG[s, r]), order), limit, m.cues(REC[s, r])[0]) for r in range(1, 5)])
        ok = ~np.isnan(n[:, 0])
        flag = n[ok] >= 50
        rows.append({"low-pass order": order, "subject": s, "trials": int(ok.sum()), "past the end": int((~ok).sum()),
                     "(a) either %": 100 * flag.any(1).mean(), "(b) ch1 %": 100 * flag[:, 0].mean(), "(b) ch2 %": 100 * flag[:, 1].mean(),
                     "either, >50 windows %": 100 * (n[ok] > 50).any(1).mean(), "most active windows": n[ok].max()})
print(pd.DataFrame(rows).round(1).to_string(index=False))

# S13: its cue times are not public. What each run gives under the cue times of the 39 full runs of this dataset,
# all of which follow the same protocol, and the distribution of the total over the four runs (exact, by convolution).
trains = [m.cues(REC[s, r])[0] for s in m.SUBJECTS for r in range(1, 5) if len(m.cues(REC[s, r])[0]) == 40]
print(f"\\nS13 under the cue times of {len(trains)} other runs, contaminated trials of 40 per run:")
for order in (3, 4):
    limit = m.emg_limit(EMG["13", 0], order)
    total = np.ones(1)
    for r in range(1, 5):
        env = m.emg_envelope(m.emg_filtered(EMG["13", r]), order)
        n = np.array([m.active_windows(env, limit, t) for t in trains])
        count = (n >= 50).any(2).sum(1)
        total = np.convolve(total, np.bincount(count, minlength=41) / len(trains))
        print(f"  low-pass order {order}, run {r}: {count.min()} to {count.max()}, median {np.median(count):.0f}; "
              f"channel 2 alone at most {(n[:, :, 1] >= 50).sum(1).max()}; trials past the end at most {np.isnan(n[:, :, 0]).sum(1).max()}")
    support = np.flatnonzero(total > 0)
    print(f"  total of 160: {support.min()} to {support.max()} ({100 * support.min() / 160:.0f} to {100 * support.max() / 160:.0f}%), "
          f"median {100 * np.searchsorted(np.cumsum(total), 0.5) / 160:.0f}%; more than 80 in {100 * total[81:].sum():.0f}% of combinations")
''','claim:emg-one-subject-excluded')
md(RES['emg'])
md('''
### fig7-filter-removes-50hz and fig7-50hz-noise-2-to-4-times

> A 1 to 40 Hz bandpass filter applied after recording removes the 50 Hz noise component from the EEG.

> In some sessions and subjects the 50 Hz noise recorded during acquisition was 2 to 4 times larger than the ongoing EEG.

Amplitude spectra are Welch estimates (Hann window, 2-s segments, half overlapping, a standard choice; 1-s and 4-s
segments are shown too), per channel and run. The readings (a) and (b) are those of each criterion.
''')
code('''
def spectra(seconds):
    rows, curves = [], {}
    for (s, r), rec in sorted(REC.items()):
        n = int(seconds * m.FS)
        f, raw = welch(rec["x"], m.FS, nperseg=n)
        f, filt = welch(m.clean(rec["x"]), m.FS, nperseg=n)
        raw, filt = np.sqrt(raw), np.sqrt(filt)
        line, near, eeg = (f >= 49) & (f <= 51), (f >= 45) & (f <= 48), (f >= 1) & (f <= 40)
        mean = filt.mean(0)
        rows.append({"subject": s, "run": r, "line / 45-48 Hz peak, filtered": mean[line].max() / mean[near].max(),
                     "line / 1-40 Hz mean, filtered": mean[line].mean() / mean[eeg].mean(),
                     "line / 1-40 Hz mean, recorded": raw.mean(0)[line].mean() / raw.mean(0)[eeg].mean(),
                     "ratio a": np.median(raw[:, line].max(1) / raw[:, eeg].max(1)),
                     "ratio b": np.median(np.sqrt((raw[:, line] ** 2).sum(1) / (raw[:, eeg] ** 2).sum(1)))})
        curves[s, r] = (f, raw.mean(0), filt.mean(0))
    return pd.DataFrame(rows), curves

SPEC = {sec: spectra(sec) for sec in (1, 2, 4)}
for sec, (table, _) in SPEC.items():
    a, b = table["line / 45-48 Hz peak, filtered"], table["line / 1-40 Hz mean, filtered"]
    before = table["line / 1-40 Hz mean, recorded"]
    print(f"{sec}-s segments: (a) no peak left in {(a <= 1).sum()} of {len(a)} runs (ratio {a.min():.2f} to {a.max():.2f}); "
          f"(b) line below the 1-40 Hz mean in {(b < 1).sum()} of {len(b)} runs (ratio {b.min():.4f} to {b.max():.3f}; "
          f"before the filter {before.min():.2f} to {before.max():.1f})")
''','claim:fig7-filter-removes-50hz')
code('''
order = SPEC[2][0].set_index(["subject", "run"])["ratio b"].loc[lambda t: t.index.get_level_values("run") > 0]
picks = [("02", 3), order.sub(0.8).abs().idxmin(), order.sub(2).abs().idxmin(), order.idxmax()]
fig, axes = plt.subplots(1, 4, figsize=(13, 3), sharey=True)
for ax, key in zip(axes, picks):
    f, raw, filt = SPEC[2][1][key]
    ax.semilogy(f, raw, color="#257de0", lw=2, label="as recorded")
    ax.semilogy(f, filt, color="#191919", lw=1.5, ls="--", label="after 1 to 40 Hz filter")
    ax.set_title(f"sub-{key[0]} run {key[1]}, ratio (b) {order[key]:.2f}", fontsize=10)
    ax.set_xlabel("frequency (Hz)")
    ax.set_ylim(1e-3, 1e2)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("amplitude (uV / sqrt(Hz))")
axes[0].legend(frameon=False, fontsize=8, loc="lower left")
plt.tight_layout()
plt.show()
for key in picks:
    f, raw, filt = SPEC[2][1][key]
    print(key, f"plotted: recorded {raw.min():.3g} to {raw.max():.3g}, filtered {filt.min():.3g} to {filt.max():.3g}; points below the axis: {(filt < 1e-3).sum()}")
x, y = REC[picks[3]]["x"], m.clean(REC[picks[3]]["x"])
print("Time domain, same run as the last panel: median channel SD", np.median(x.std(1)).round(1), "before and", np.median(y.std(1)).round(1), "after the filter")
''')
md(RES['filter'])
code('''
for sec, (table, _) in SPEC.items():
    imagery = table[table.run > 0]
    for reading in "ab":
        v = imagery[f"ratio {reading}"]
        inside = imagery[(v >= 1.8) & (v <= 4.4)]
        above = imagery[v > 4.4]
        print(f"{sec}-s segments, reading ({reading}): {len(inside)} of {len(v)} runs from 1.8 to 4.4, in subjects {sorted(inside.subject.unique())}; "
              f"{len(above)} above, in {sorted(above.subject.unique())}")
print("\\nRatio of every run, 2-s segments, reading (a) then (b):")
for reading in "ab":
    print(SPEC[2][0].pivot(index="subject", columns="run", values=f"ratio {reading}").round(2).to_string())
''','claim:fig7-50hz-noise-2-to-4-times')
md(RES['ratio'])
md('''
### Classification: shared preparation

Filtering for the four readings of O1, once for all claims below. Each claim then draws its own folds from its own
seed, and again from the seed plus 1000, 2000, 3000 and 4000. The readings are O1, where the bands are filtered and
in which direction; O3, the variance or its logarithm; O5 (a) and (b), the GSDA settings; O6, folds stratified by
class or not. **Adopted reading**, used where a claim needs one: cut the window and then filter it, forward and
backward; variance features; GSDA settings (a); stratified folds. The paper filters "each EEG segment" (MI detection
performance, paragraph 3), names backward-forward filtering for its own processing (Temporal and frequency
information), and takes the features "as the variance" (MI detection performance, paragraph 2). GSDA (a) is the
published example with the algorithm's own parameter search. Stratified folds are the usual practice.
'''.replace('**Adopted reading**','The adopted reading'))
code('''
started = time.time()
EPOCHS = {s: m.epochs(REC, s) for s in m.SUBJECTS}
with ThreadPoolExecutor(4) as pool:
    jobs = {(s, o): pool.submit(m.prepare, EPOCHS[s][0], o) for s in m.SUBJECTS for o in range(4)}
    PREP = {k: job.result() for k, job in jobs.items()}
SHIFTS = (0, 1000, 2000, 3000, 4000)
BOTH = np.array([0, 1])
O1 = ["cut-filter, zero-phase", "cut-filter, forward", "filter-cut, zero-phase", "filter-cut, forward"]
O3, O5, O6 = ["variance", "log variance"], ["GSDA a", "GSDA b"], ["stratified", "random"]
print(f"prepared in {time.time() - started:.0f} s; every trial finite:", all(np.isfinite(p["bank"][0]).all() for p in PREP.values()))


def fold_sets(claim):
    """Folds per seed shift, subject and O6, drawn from the claim's generator."""
    out = {}
    for shift in SHIFTS:
        rng = np.random.default_rng(m.seed(claim, shift))
        for s in m.SUBJECTS:
            for o6 in (0, 1):
                out[shift, s, o6] = m.folds(EPOCHS[s][1], rng, o6 == 0)
    return out


def spreads(acc):
    """O7: (a) mean over subjects of the SD over repetitions, (b) SD over repetitions of the mean, (c) SD over subjects."""
    reps = 100 * acc.mean(-1)  # subject x repetition
    return reps.std(1, ddof=1).mean(), reps.mean(0).std(ddof=1), reps.mean(1).std(ddof=1)


def report(acc, value, tolerance, names):
    """acc: seed x subject x readings... x repetition x fold. Averages over subjects, per reading."""
    mean = 100 * acc.mean((-1, -2)).mean(1)
    rows = []
    for idx in np.ndindex(mean.shape[1:]):
        v = mean[(slice(None), *idx)]
        a, b, c = spreads(acc[(0, slice(None), *idx)])
        rows.append({**{f"r{i}": names[i][j] for i, j in enumerate(idx)}, "claim's seed": v[0], "min of 5 seeds": v.min(), "max of 5 seeds": v.max(),
                     "in tolerance": bool(abs(v[0] - value) <= tolerance), "seeds in": int((np.abs(v - value) <= tolerance).sum()),
                     "SD reps": a, "SD of mean": b, "SD subjects": c})
    table = pd.DataFrame(rows).round(2)
    print(f"Paper {value}, tolerance {tolerance} ({value - tolerance:.2f} to {value + tolerance:.2f})")
    print(table.to_string(index=False))
    return table


def per_subject(acc, idx):
    return 100 * acc[(0, slice(None), *idx)].mean((-1, -2))
''')
md('''
### fig9-csp-accuracy

> With traditional CSP the average accuracy of imagery against rest over the 10 subjects is 73.15%.
''')
code('''
FOLDS = fold_sets("fig9-csp-accuracy")
CSP = np.array([[[[m.cv_csp(PREP[s, o]["csp"][0][0], PREP[s, o]["csp"][1][0], EPOCHS[s][1], FOLDS[shift, s, o6]) for o6 in (0, 1)]
                  for o in range(4)] for s in m.SUBJECTS] for shift in SHIFTS])  # seed, subject, O1, O6, O3, repetition, fold
csp_table = report(CSP, 73.15, 2.12, [O1, O6, O3])
passes = np.abs(100 * CSP.mean((-1, -2)).mean(1) - 73.15) <= 2.12
print("\\nReadings in tolerance per seed:", passes.reshape(5, -1).sum(1).tolist(), "of 16")
print("Per subject, adopted reading, and the same with log variance:")
print(pd.DataFrame({"subject": m.SUBJECTS, "variance": per_subject(CSP, (0, 0, 0)), "log variance": per_subject(CSP, (0, 0, 1))}).round(1).T.to_string(header=False))
''','claim:fig9-csp-accuracy')
md(RES['csp'])
md('''
### fig9-pfbcsp-accuracy

> With the single-window filter-bank method (PFBCSP) the average accuracy over the 10 subjects is 77.21%.
''')
code('''
def bank(claim, method):
    sets, y = fold_sets(claim), {s: EPOCHS[s][1] for s in m.SUBJECTS}
    return np.array([[[[m.cv_bank(*PREP[s, o]["bank"], y[s], sets[shift, s, o6], len(m.BANDS), m.SINGLE, np.array([method]), BOTH, BOTH)[method]
                        for o6 in (0, 1)] for o in range(4)] for s in m.SUBJECTS] for shift in SHIFTS])  # ..., O6, O3, O5, repetition, fold


started = time.time()
PF = bank("fig9-pfbcsp-accuracy", 0)
pf_table = report(PF, 77.21, 1.82, [O1, O6, O3, O5])
print("\\nReadings in tolerance per seed:", (np.abs(100 * PF.mean((-1, -2)).mean(1) - 77.21) <= 1.82).reshape(5, -1).sum(1).tolist(), "of 32")
print("Per subject, adopted reading, and the same with log variance:")
print(pd.DataFrame({"subject": m.SUBJECTS, "variance": per_subject(PF, (0, 0, 0, 0)), "log variance": per_subject(PF, (0, 0, 1, 0))}).round(1).T.to_string(header=False))
print(f"{time.time() - started:.0f} s")
''','claim:fig9-pfbcsp-accuracy')
md(RES['pf'])
md('''
### fig9-ptfbcsp-accuracy

> With the multiple-window filter-bank method (PTFBCSP) the average accuracy over the 10 subjects is 83.80%.
''')
code('''
started = time.time()
PTF = bank("fig9-ptfbcsp-accuracy", 1)
ptf_table = report(PTF, 83.80, 3.08, [O1, O6, O3, O5])
print("\\nReadings in tolerance per seed:", (np.abs(100 * PTF.mean((-1, -2)).mean(1) - 83.80) <= 3.08).reshape(5, -1).sum(1).tolist(), "of 32")
print("Per subject, adopted reading, and the same with log variance:")
print(pd.DataFrame({"subject": m.SUBJECTS, "variance": per_subject(PTF, (0, 0, 0, 0)), "log variance": per_subject(PTF, (0, 0, 1, 0))}).round(1).T.to_string(header=False))
print(f"{time.time() - started:.0f} s")
''','claim:fig9-ptfbcsp-accuracy')
code('''
# Diagnostic, not a reading of the criterion: CSP filters learned on all trials, test trials included. The rest of the
# pipeline (scaling, GSDA, classifier) is still fitted on the training folds. Same folds as the claim, adopted O1 and O6.
sets = fold_sets("fig9-ptfbcsp-accuracy")
rows = []
for s in m.SUBJECTS:
    y, p, fold = EPOCHS[s][1], PREP[s, 0], sets[0, s, 0]
    c = m.cv_csp(p["csp"][0][0], p["csp"][1][0], y, fold, True).mean((1, 2))
    b = m.cv_bank(*p["bank"], y, fold, len(m.BANDS), m.SINGLE, BOTH, BOTH, BOTH[:1], True)[:, :, 0].mean((2, 3))
    rows.append({"subject": s, "CSP var": c[0], "CSP log": c[1], "PFBCSP var": b[0, 0], "PFBCSP log": b[0, 1], "PTFBCSP var": b[1, 0], "PTFBCSP log": b[1, 1]})
leak = pd.DataFrame(rows).set_index("subject") * 100
print("Accuracy (%) with filters learned on all trials:")
print(leak.round(1).to_string())
print("mean:", leak.mean().round(1).to_dict())
''')
code('''
fig, ax = plt.subplots(figsize=(11, 3.6))
where = np.arange(11)
for k, (name, acc, idx, colour) in enumerate([("CSP", CSP, (0, 0, 0), "#257de0"), ("PFBCSP", PF, (0, 0, 0, 0), "#SLOT2"), ("PTFBCSP", PTF, (0, 0, 0, 0), "#SLOT3")]):
    v = per_subject(acc, idx)
    v = np.r_[v, v.mean()]
    ax.bar(where + 0.27 * (k - 1), v, 0.25, color=colour, label=name)
    print(name, "plotted:", v.round(1).tolist())
for i, s in enumerate(m.SUBJECTS):
    ax.plot([i - 0.42, i + 0.42], [MCAT[s]] * 2, color="#191919", lw=1.5, label="MCAT" if i == 0 else None)
ax.set_xticks(where, [f"S{i + 1}\\nsub-{s}" for i, s in enumerate(m.SUBJECTS)] + ["mean"])
ax.set_ylim(0, 100)
ax.set_ylabel("accuracy (%)")
ax.set_title("Accuracy per subject, adopted reading (compare Figure 9)", fontsize=10, loc="left")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, ncol=4, fontsize=8, loc="upper center", bbox_to_anchor=(0.6, 1.17))
plt.tight_layout()
plt.show()
''')
md(RES['ptf'])
md('''
### fig9-time-frequency-improves

> Accuracy is good (above 73%) with traditional CSP and rises to 83% when multiple time and frequency bands are used.

The averages are those of the two claims above, compared with O1, O3 and O6 held equal.
''')
code('''
c = 100 * CSP.mean((-1, -2))[..., None]  # seed, subject, O1, O6, O3, 1
p, t = 100 * PF.mean((-1, -2)), 100 * PTF.mean((-1, -2))
gain = (t - c).mean(1)
rows = []
for idx in np.ndindex(gain.shape[1:]):
    at = (slice(None), *idx)
    rows.append({"O1": O1[idx[0]], "O6": O6[idx[1]], "O3": O3[idx[2]], "O5": O5[idx[3]], "CSP": c.mean(1)[(0, *idx[:3], 0)], "PFBCSP": p.mean(1)[(0, *idx)],
                 "PTFBCSP": t.mean(1)[(0, *idx)], "PTFBCSP - CSP": gain[(0, *idx)], "min seeds": gain[at].min(), "max seeds": gain[at].max(),
                 "subjects up": int((t - c)[(0, slice(None), *idx)].__gt__(0).sum())})
table = pd.DataFrame(rows).round(2)
print(table.to_string(index=False))
print("\\nReadings where PTFBCSP exceeds CSP:", int((gain[0] > 0).sum()), "of 32; per seed", (gain > 0).reshape(5, -1).sum(1).tolist())
for o3 in (0, 1):
    print(f"  {O3[o3]}: {int((gain[0, :, :, o3] > 0).sum())} of 16, difference {gain[0, :, :, o3].min():.2f} to {gain[0, :, :, o3].max():.2f}")
print("Adopted reading, difference per seed:", gain[:, 0, 0, 0, 0].round(2).tolist())
print("CSP average above 73% in", int((c.mean(1)[0] > 73).sum()), "of 16 readings; highest PTFBCSP average", t.mean(1)[0].max().round(2))
''','claim:fig9-time-frequency-improves')
md(RES['improves'])
md('''
### fig9-subject9-below-mcat

> Subject 9 does not reach the minimum classification accuracy threshold when CSP is used.
''')
code('''
nine = m.SUBJECTS.index("10")
acc9 = 100 * CSP.mean((-1, -2))[:, nine]
print("Subject 9 (sub-10), CSP accuracy, claim's seed, O1 x O6 x O3:")
for o in range(4):
    print(f"  {O1[o]}: {acc9[0, o].round(2).tolist()}")
print(f"Range over readings {acc9[0].min():.2f} to {acc9[0].max():.2f}, over the five seeds {acc9.min():.2f} to {acc9.max():.2f}; MCAT {MCAT['10']:.2f}")
print("Readings below the MCAT per seed:", (acc9 < MCAT["10"]).reshape(5, -1).sum(1).tolist(), "of 16")
sd = 100 * CSP[0, nine].mean(-1).std(-1, ddof=1)
print(f"SD over the 10 repetitions {sd.min():.2f} to {sd.max():.2f}; rank of sub-10 among subjects, adopted reading (1 is lowest):",
      int(stats.rankdata(per_subject(CSP, (0, 0, 0)))[nine]))
limit = np.array([MCAT[s] for s in m.SUBJECTS])
for name, acc in (("CSP", CSP), ("PFBCSP", PF), ("PTFBCSP", PTF)):
    v = 100 * acc[0].mean((-1, -2))
    low = v < limit.reshape(-1, *[1] * (v.ndim - 1))
    print(f"{name}: readings below the MCAT, by subject:", {s: int(low[i].sum()) for i, s in enumerate(m.SUBJECTS) if low[i].any()} or "none", "of", low[0].size)
''','claim:fig9-subject9-below-mcat')
md(RES['nine'])
md('''
### fig8-csp-variance-separation

> The CSP projections separate the two conditions by variance. The two filters at one end give larger variance for rest,
> and the two at the other end larger variance for motor imagery.

On held-out trials, mean variance for rest over mean variance for imagery, for the two filters of each end.
''')
code('''
FOLDS8 = fold_sets("fig8-csp-variance-separation")
ratio, ratio_norm = np.empty((5, 10, 4, 2, 4)), np.empty((10, 4, 4))
for a, shift in enumerate(SHIFTS):
    for i, s in enumerate(m.SUBJECTS):
        y = EPOCHS[s][1]
        for o in range(4):
            norm, var = (part[0] for part in PREP[s, o]["csp"])
            for o6 in (0, 1):
                v = m.held_out_variances(norm, var, y, FOLDS8[shift, s, o6])
                ratio[a, i, o, o6] = v[:, y == 0].mean((0, 1)) / v[:, y == 1].mean((0, 1))
                if a == 0 and o6 == 0:  # variant: each trial divided by its total variance, as learnCSP.m does for the filters
                    v = v / np.trace(var, axis1=1, axis2=2)[None, :, None]
                    ratio_norm[i, o] = v[:, y == 0].mean((0, 1)) / v[:, y == 1].mean((0, 1))
holds = lambda q: (q[..., 0] > 1) & (q[..., 1] > 1) & (q[..., 2] < 1) & (q[..., 3] < 1)
names = ["rest end 1", "rest end 2", "imagery end 1", "imagery end 2"]
table = pd.DataFrame(ratio[0, :, 0, 0], index=[f"sub-{s}" for s in m.SUBJECTS], columns=names).round(2)
print("Rest / imagery variance on held-out trials, adopted reading:")
print(table.assign(holds=holds(ratio[0, :, 0, 0])).to_string())
print("\\nSubjects of 10 for whom it holds, O1 by O6 (stratified, random), claim's seed:")
for o in range(4):
    print(f"  {O1[o]}: {holds(ratio[0, :, o]).sum(0).tolist()}; per seed, stratified {holds(ratio[:, :, o, 0]).sum(1).tolist()}, random {holds(ratio[:, :, o, 1]).sum(1).tolist()}")
print("Outermost filter of each end only, adopted reading:", int(((ratio[0, :, 0, 0, 0] > 1) & (ratio[0, :, 0, 0, 2] < 1)).sum()), "of 10")
print("Variant, trials scaled by their total variance, stratified, per O1:", holds(ratio_norm).sum(0).tolist())
''','claim:fig8-csp-variance-separation')
md(RES['fig8'])
md('''
### noisy-signals-same-accuracy

> For the classifier it makes no difference whether the clean or the noisy signals are used.

Clean is the signal after the 1 to 40 Hz filter, noisy the signal as recorded, on the same folds, under the adopted reading.
''')
code('''
FOLDSN = fold_sets("noisy-signals-same-accuracy")
with ThreadPoolExecutor(4) as pool:
    NOISY = dict(zip(m.SUBJECTS, pool.map(lambda s: m.prepare(m.epochs(REC, s, noisy=True)[0], 0), m.SUBJECTS)))
diff = np.empty((5, 10, 3, 2, 2))  # seed, subject, method, O3, (clean, noisy)
for a, shift in enumerate(SHIFTS):
    for i, s in enumerate(m.SUBJECTS):
        y, fold = EPOCHS[s][1], FOLDSN[shift, s, 0]
        for k, p in enumerate((PREP[s, 0], NOISY[s])):
            diff[a, i, 0, :, k] = 100 * m.cv_csp(p["csp"][0][0], p["csp"][1][0], y, fold).mean((1, 2))
            diff[a, i, 1:, :, k] = 100 * m.cv_bank(*p["bank"], y, fold, len(m.BANDS), m.SINGLE, BOTH, BOTH, BOTH[:1])[:, :, 0].mean((2, 3))
change = diff[..., 1] - diff[..., 0]
for o3 in (0, 1):
    print(f"{O3[o3]}{' (adopted)' if o3 == 0 else ' (variant)'}:")
    for k, (name, bound) in enumerate((("CSP", 2.12), ("PFBCSP", 1.82), ("PTFBCSP", 3.08))):
        d = change[:, :, k, o3].mean(1)
        print(f"  {name}: clean {diff[0, :, k, o3, 0].mean():.2f}, noisy {diff[0, :, k, o3, 1].mean():.2f}, difference {d[0]:+.2f} (seeds {d.min():+.2f} to {d.max():+.2f}), "
              f"bound {bound}; paired t-test over subjects p = {stats.ttest_rel(diff[0, :, k, o3, 1], diff[0, :, k, o3, 0]).pvalue:.2f}")
line = SPEC[2][0][SPEC[2][0].run > 0].groupby("subject")["ratio b"].mean()
table = pd.DataFrame(change[0, :, :, 0], index=m.SUBJECTS, columns=["CSP", "PFBCSP", "PTFBCSP"]).round(1)
print("\\nNoisy minus clean, per subject, adopted reading, with the mean 50 Hz ratio (b) of RUN1 to RUN4:")
print(table.assign(ratio=line.round(2)).to_string())
for k, name in enumerate(("CSP", "PFBCSP", "PTFBCSP")):
    r = stats.spearmanr(line.to_numpy(), diff[0, :, k, 0, 0])
    print(f"Variant, {name} accuracy against the 50 Hz ratio over subjects: Spearman {r.statistic:.2f}, p = {r.pvalue:.2f}")
print(f"sub-10, CSP on noisy signals: {diff[0, 8, 0, 0, 1]:.1f}% (seeds {diff[:, 8, 0, 0, 1].min():.1f} to {diff[:, 8, 0, 0, 1].max():.1f})")
''','claim:noisy-signals-same-accuracy')
md(RES['noisy'])
md('''
### fig10-maps-contralateral-motor

> For a right-handed subject (Subject 2), the most relevant spatial filter and pattern of the single-window methods (CSP
> and PFBCSP) point to the motor area, expected over the contralateral sensorimotor cortex around C3.

On each of the 100 training sets of `sub-03`, the electrode with the largest absolute weight.
''')
code('''
started = time.time()
channels = REC["03", 1]["channels"]
near = {"C3": ["C3"], "C3 or neighbour": ["C3", "F3", "T3", "P3", "Cz"]}
y = EPOCHS["03"][1]
TOPS = {}
for shift in SHIFTS:
    rng = np.random.default_rng(m.seed("fig10-maps-contralateral-motor", shift))
    sets = [m.folds(y, rng, True), m.folds(y, rng, False)]
    for o6 in (0, 1):
        for o in range(4):
            for rep in range(10):
                for k in range(10):
                    for key, (w, pattern, block) in m.top_maps(PREP["03", o], y, sets[o6][rep] != k, multiple=shift == 0).items():
                        TOPS.setdefault((shift, o6, o, *key), []).append((channels[np.argmax(np.abs(w))], channels[np.argmax(np.abs(pattern))], block))
rows = []
for (shift, o6, o, method, o3, choice), tops in TOPS.items():
    rows.append({"shift": shift, "O6": O6[o6], "O1": O1[o], "O3": O3[o3], "method": method, "choice": choice,
                 **{f"pattern at {n}": sum(p in e for _, p, _ in tops) for n, e in near.items()},
                 **{f"filter at {n}": sum(w in e for w, _, _ in tops) for n, e in near.items()},
                 "commonest pattern": " ".join(f"{e} {c}" for e, c in collections.Counter(p for _, p, _ in tops).most_common(3))})
maps = pd.DataFrame(rows)
own = maps[maps["shift"] == 0]
print("Training sets of 100 with the largest weight there, claim's seed, adopted O1 and O6:")
print(own[(own.O1 == O1[0]) & (own.O6 == O6[0])].drop(columns=["shift", "O1", "O6"]).to_string(index=False))
print("\\nHighest count over all readings, claim's seed, and over the five seeds:")
columns = [c for c in maps.columns if " at " in c]
print(own.groupby("method")[columns].max().to_string())
print(maps[maps.method != "PTFBCSP"].groupby("method")[columns].max().to_string())
print(f"{time.time() - started:.0f} s")
''','claim:fig10-maps-contralateral-motor')
md(RES['fig10'])
md(BLOCKED)
code('''
print("Averages here (claim's seed) against the clinical-grade averages printed in the paper. A variant that does not test the claim.")
for name, acc, printed, bound in (("CSP", CSP, 77.12, 3.58), ("PFBCSP", PF, 78.29, 3.77), ("PTFBCSP", PTF, 84.84, 5.70)):
    v = 100 * acc[0].mean((-1, -2)).mean(0)
    print(f"  {name}: adopted reading {v.ravel()[0]:.2f}, all readings {v.min():.2f} to {v.max():.2f}; clinical {printed}; "
          f"adopted difference {printed - v.ravel()[0]:.2f}, sum of the printed spreads {bound}")
''')
md(SUMMARY)
import subprocess
out=os.environ['OUT']
for i,c in enumerate(cells): c['id']=f'cell-{i:02d}'
nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
s=nbf.writes(nb).replace('#SLOT2',SLOT2).replace('#SLOT3',SLOT3); open(out,'w').write(s+'\n')
PY
cat > $TMPDIR/texts0.py <<'E'
import collections
RES=collections.defaultdict(lambda:'placeholder');SUMMARY='## Summary\n\nx';HEADER='# x';CLOCK='x';BLOCKED='x';SLOT2='#111111';SLOT3='#222222'
E
cat > entry.yaml <<'E'
schema_version: 1
name: peterson-2020
type: reproduction
title: Motor imagery decoding with a low-cost EEG system (Peterson et al. 2020)
description: Tests the findings of Peterson, Galván, Hernández and Spies (2020) on OpenNeuro ds003810,
  the EEG of 10 subjects who imagined grasping or rested, recorded with OpenBCI boards. It checks the
  trial counts, the 50 Hz noise and its removal, the accuracy of CSP, PFBCSP and PTFBCSP under every
  reading of the method the paper allows, the variance separation and maps of the CSP filters, and
  whether noisy signals change the accuracy. The EMG comes from the repository the paper links.
license: Apache-2.0
notebooks:
- path: reproduce_peterson_2020.ipynb
  title: Reproducing Peterson et al. (2020) from OpenNeuro ds003810
  runtime_minutes: 15
helpers:
- mibci.py
related:
- id: openneuro:ds003810/2.0.2
  relation: uses_data
- id: doi:10.1016/j.heliyon.2020.e03425
  relation: reproduces
E
cp $TMPDIR/texts0.py $TMPDIR/texts.py; OUT=$PWD/reproduce_peterson_2020.ipynb $TMPDIR/dev/bin/python $TMPDIR/build.py && cd ../.. && python tools/entry.py lock entries/peterson-2020; python tools/entry.py check entries/peterson-2020; date -u
```

```
wrote peterson-2020/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Sat Dec 26 09:50:12 UTC 2026
```

**Agent**

Smoke-testing every cell with the slow kernel stubbed out before the full run.

**Agent calls Bash**

```bash
cd entries/peterson-2020; sed -n 18,60p /tmp/claude-1001/bundled-skills/2.1.354/4facc7dea18d8917e9fc519fb907283a/dataviz/references/palette.md | grep -E "series-[1-4]"
cat > $TMPDIR/smoke.py <<'E'
import sys,os,time,nbformat; sys.path.insert(0,os.getcwd())
import matplotlib; matplotlib.use('Agg')
import mibci as m,numpy as np
g=np.random.default_rng(0)
m.cv_bank=lambda n,v,y,f,nb,s,me,a,b,l=False: g.uniform(.6,.9,(2,2,2,10,10))
src=m.top_maps
G={}
for c in nbformat.read('reproduce_peterson_2020.ipynb',4).cells:
    if c.cell_type!='code': continue
    t=time.time(); print('=====',c.id,c.metadata.get('tags'))
    exec(compile(c.source.replace('for k in range(10):\n                    for key','for k in range(1):\n                    for key'),c.id,'exec'),G)
    print('--- %.1f s'%(time.time()-t),flush=True)
E
$TMPDIR/dev/bin/python $TMPDIR/smoke.py > $TMPDIR/smoke.txt 2>&1; tail -c 1500 $TMPDIR/smoke.txt; grep -- '^---' $TMPDIR/smoke.txt | tr '\n' ' '
```

```
--series-1:       #257de0;   /* categorical slot 1 */
    --series-1:       #338ced;
  --series-1:       #338ced;
         0             T5 10

Highest count over all readings, claim's seed, and over the five seeds:
         pattern at C3  pattern at C3 or neighbour  filter at C3  filter at C3 or neighbour
method                                                                                     
CSP                  0                           4             4                          4
PFBCSP               8                           9             2                          3
PTFBCSP              1                           1             1                          3
        pattern at C3  pattern at C3 or neighbour  filter at C3  filter at C3 or neighbour
method                                                                                    
CSP                 0                           5             5                          5
PFBCSP              9                           9             4                          4
13 s
--- 13.2 s
===== cell-56 None
Averages here (claim's seed) against the clinical-grade averages printed in the paper. A variant that does not test the claim.
  CSP: adopted reading 75.59, all readings 75.32 to 77.95; clinical 77.12; adopted difference 1.53, sum of the printed spreads 3.58
[... 4 more lines not kept]
```

**Agent**

All cells run. Starting the real run (about 13 minutes, since the claim seed plus four more are required), and reading the deterministic sections in the meantime.

**Agent calls Bash**

```bash
grep -n -iE "slot ?[23]|\| ?[23] ?\|" /tmp/claude-1001/bundled-skills/2.1.354/4facc7dea18d8917e9fc519fb907283a/dataviz/references/palette.md | head -8 | cut -c1-200; awk '/===== cell-02/,/===== cell-3[0-9] /' $TMPDIR/smoke.txt | cut -c1-230 | head -330
```

```
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
```

**Agent calls Bash**

```bash
cd  time python tools/entry.py run entries/peterson-2020 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-peterson-2020 in executed/peterson-2020/.venv/share/jupyter/kernels/registry-peterson-2020
pass  reproduce_peterson_2020.ipynb  (1645 s)

real	27m31.618s
user	102m45.748s
sys	0m11.426s
Sat Dec 26 10:19:42 UTC 2026
```

**Agent**

The run passed but took 27 minutes, more than I want. Checking the numbers and where the time went.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/show.py <<'E'
import nbformat,sys
nb=nbformat.read('executed/peterson-2020/reproduce_peterson_2020.ipynb',4)
a,b=map(int,sys.argv[1:3])
for i,c in enumerate(nb.cells):
    if c.cell_type=='code' and a<=i<b:
        print('=====',i,c.metadata.get('tags'))
        for o in c.outputs: print(o.get('text') or (o.get('data',{}).get('text/plain') if o.output_type!='error' else o.evalue))
E
python3 $TMPDIR/show.py 0 31 | cut -c1-260
```

```
===== 1 None
50 recordings from ds003810 snapshot 2.0.2, each matching the MD5 in its id, in 4 s

===== 3 ['sanity']
subject  run  channels    fs  seconds  imagery  rest  first_cue_s  min_gap_s  max_gap_s  median_sd  max_sd worst  max_abs
     02    0        15 125.0    125.0        5     5        23.05       9.01      11.01       12.5   163.0    T5    508.0
     02    1        15 125.0    447.0       20    20        33.01       9.00      11.01        8.6    12.8    F7    173.0
     02    2        15 125.0    437.0       20    20        32.96       8.98      11.01        8.4    14.5    F7    286.0
     02    3        15 125.0    339.0       15    15        33.06       8.85      11.02       38.5   138.4    F7   1367.0
     02    4        15 125.0    431.0       20    20        33.00       8.91      11.07       14.4    23.9    F7    230.0
     03    0        15 125.0    128.0        5     5        23.09       9.01      11.01       85.3    96.7    F7    389.0
     03    1        15 125.0    428.0       20    20        33.05       8.98      11.02       31.3    34.2    F8    211.0
     03    2        15 125.0    440.0       20    20        33.00       9.00      11.01       22.3    27.6    F8    223.0
     03    3        15 125.0    441.0       20    20        32.99       8.99      11.01       53.6    65.2    F8    441.0
     03    4        15 125.0    447.0       20    20        33.00       8.99      11.01       52.5    60.5    F8    451.0
     04    0        15 125.0    126.0        5     5        22.99       8.99      11.01      171.4   172.6    F7   2196.0
     04    1        15 125.0    447.0       20    20        33.01       9.00      11.01       29.1    32.9    F7    301.0
     04    2        15 125.0    433.0       20    20        33.00       8.98      11.02       33.2    39.7    F7    626.0
     04    3        15 125.0    438.0       20    20        32.99       8.99      11.02       83.8    95.7    F8    864.0
     04    4        15 125.0    433.0       20    20 
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/show.py 31 44 | cut -c1-260
```

```
===== 33 ['claim:fig9-pfbcsp-accuracy']
Paper 77.21, tolerance 1.82 (75.39 to 79.03)
                    r0         r1           r2     r3  claim's seed  min of 5 seeds  max of 5 seeds  in tolerance  seeds in  SD reps  SD of mean  SD subjects
cut-filter, zero-phase stratified     variance GSDA a         75.65           75.59           76.24          True         5     2.13        0.71         9.21
cut-filter, zero-phase stratified     variance GSDA b         74.59           74.35           75.04         False         0     2.38        0.87         8.77
cut-filter, zero-phase stratified log variance GSDA a         77.21           77.21           77.99          True         5     2.37        0.82         9.19
cut-filter, zero-phase stratified log variance GSDA b         77.21           77.09           77.47          True         5     2.60        0.71         8.69
cut-filter, zero-phase     random     variance GSDA a         75.48           75.46           75.70          True         5     2.21        0.41         9.19
cut-filter, zero-phase     random     variance GSDA b         74.42           74.30           74.51         False         0     2.24        0.77         9.21
cut-filter, zero-phase     random log variance GSDA a         77.37           77.28           77.95          True         5     2.10        0.51         9.50
cut-filter, zero-phase     random log variance GSDA b         77.14           76.97           77.46          True         5     2.35        0.83         9.53
   cut-filter, forward stratified     variance GSDA a         75.63           75.44           75.63          True         5     1.98        0.91         8.07
   cut-filter, forward stratified     variance GSDA b         74.11           73.71           74.37         False         0     2.12        0.62         8.94
   cut-filter, forward stratified log variance GSDA a         77.20           77.20           77.74          True         5     2.03        0.82         9.45
   cut-filter, forw
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/show.py 44 70 | cut -c1-330; python3 - <<'E'
import nbformat
from datetime import datetime as D
nb=nbformat.read('executed/peterson-2020/reproduce_peterson_2020.ipynb',4)
for i,c in enumerate(nb.cells):
    e=c.metadata.get('execution')
    if e and 'iopub.status.idle' in e:
        f=lambda s:D.fromisoformat(s.replace('Z','+00:00'));t=(f(e['iopub.status.idle'])-f(e['iopub.status.busy'])).total_seconds()
        if t>5: print(i,round(t),c.metadata.get('tags'))
E
```

```
===== 44 ['claim:fig9-subject9-below-mcat']
Subject 9 (sub-10), CSP accuracy, claim's seed, O1 x O6 x O3:
  cut-filter, zero-phase: [[60.06, 59.75], [59.5, 60.06]]
  cut-filter, forward: [[60.25, 59.69], [57.75, 57.75]]
  filter-cut, zero-phase: [[58.94, 59.5], [57.63, 58.56]]
  filter-cut, forward: [[60.81, 60.94], [57.5, 57.5]]
Range over readings 57.50 to 60.94, over the five seeds 56.06 to 61.06; MCAT 56.25
Readings below the MCAT per seed: [0, 0, 0, 0, 1] of 16
SD over the 10 repetitions 1.14 to 3.51; rank of sub-10 among subjects, adopted reading (1 is lowest): 1
CSP: readings below the MCAT, by subject: none of 16
PFBCSP: readings below the MCAT, by subject: none of 32
PTFBCSP: readings below the MCAT, by subject: {'08': 6} of 32

===== 47 ['claim:fig8-csp-variance-separation']
Rest / imagery variance on held-out trials, adopted reading:
        rest end 1  rest end 2  imagery end 1  imagery end 2  holds
sub-02        1.74        1.14           0.62           0.93   True
sub-03        1.19        1.07           0.72           1.00  False
sub-04        1.04        1.28           0.28           0.51   True
sub-05        2.11        1.73           0.73           1.07  False
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > c1.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/peterson-2020')
import mibci as m,numpy as np
from concurrent.futures import ThreadPoolExecutor
R=pickle.load(open('R.pkl','rb'));K=R['03',1]['channels'];N=['C3','F3','T3','P3','Cz']
x,y=m.epochs(R,'03')
P=[m.prepare(x,o) for o in range(4)]
A=np.array([0,1]);t=time.time();rng=np.random.default_rng(1);f=m.folds(y,rng,True);m.cv_bank(*P[0]['bank'],y,f,17,1,A[1:],A,A);t=time.time();m.cv_bank(*P[0]['bank'],y,f,17,1,A[1:],A,A);print('PTF call',time.time()-t)
for sh in(0,1000,2000,3000,4000):
    rng=np.random.default_rng(m.seed('fig10-maps-contralateral-motor',sh));S=[m.folds(y,rng,True),m.folds(y,rng,False)];res=[]
    for o6 in(0,1):
        for o in range(4):
            T={}
            for r in range(10):
                for k in range(10):
                    for key,(w,p,b) in m.top_maps(P[o],y,S[o6][r]!=k,multiple=False).items(): T.setdefault(key,[]).append(K[np.argmax(abs(p))])
            for key,v in T.items():
                if key[0]=='PFBCSP': res.append((sum(e in N for e in v),v.count('C3'),o6,o,key[1:]))
    res.sort(reverse=True);print(sh,res[:3],'n>50 near',sum(q[0]>50 for q in res),'C3',sum(q[1]>50 for q in res))
E
dev/bin/python c1.py
cat > dup.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/peterson-2020')
import mibci as m,numpy as np
R=pickle.load(open('R.pkl','rb'));k=sorted(R);S={}
for a in k:
    z=m.clean(R[a]['x'])[:,2000:14000];S[a]=z/np.linalg.norm(z,axis=1,keepdims=True)
v=sorted(((np.median(abs((S[a]*S[b]).sum(1))),a,b) for i,a in enumerate(k) for b in k[i+1:]),reverse=True);print(v[:3])
E
dev/bin/python dup.py
```

```
PTF call 0.933983325958252
0 [(70, 57, 1, 2, (0, 'GSDA b')), (69, 55, 0, 2, (0, 'GSDA b')), (64, 50, 1, 2, (0, 'GSDA a'))] n>50 near 6 C3 4
1000 [(71, 54, 0, 2, (0, 'GSDA a')), (67, 61, 0, 2, (1, 'GSDA b')), (67, 57, 0, 2, (0, 'GSDA b'))] n>50 near 6 C3 5
2000 [(66, 60, 0, 2, (0, 'GSDA b')), (62, 56, 0, 2, (1, 'GSDA b')), (62, 55, 0, 2, (0, 'GSDA a'))] n>50 near 6 C3 4
3000 [(62, 55, 0, 2, (1, 'GSDA b')), (62, 52, 0, 2, (0, 'GSDA b')), (60, 51, 0, 2, (0, 'GSDA a'))] n>50 near 5 C3 4
4000 [(70, 56, 0, 2, (0, 'GSDA b')), (63, 50, 0, 2, (0, 'GSDA a')), (60, 47, 1, 2, (0, 'GSDA a'))] n>50 near 6 C3 4
[(np.float64(0.7970911827048243), ('10', 0), ('10', 3)), (np.float64(0.7856226612786114), ('03', 0), ('09', 1)), (np.float64(0.7786249121532408), ('10', 0), ('10', 2))]
Shell cwd was reset to
```

**Agent**

Filtering made some cross-subject correlations higher (0.79 between sub-03 run 0 and sub-09 run 1). That would matter if data were shared, so I'm finding out what those traces have in common.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dup2.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/peterson-2020')
import mibci as m,numpy as np
from scipy.signal import butter,sosfiltfilt,csd,welch
R=pickle.load(open('R.pkl','rb'));k=sorted(R)
for lo,hi in((1,40),(2,30),(3,20),(1,4),(30,40)):
    S={}
    for a in k:
        z=sosfiltfilt(butter(5,[lo,hi],'band',fs=125,output='sos'),R[a]['x'])[:,2000:14000];S[a]=z/np.linalg.norm(z,axis=1,keepdims=True)
    v=sorted(((round(float(np.median(abs((S[a]*S[b]).sum(1)))),3),a,b) for i,a in enumerate(k) for b in k[i+1:]),reverse=True);print(lo,hi,v[:4])
a,b=('03',0),('09',1)
A,B=(m.clean(R[q]['x'])[13,2000:14000] for q in(a,b))
f,P=csd(A,B,125,nperseg=1250);i=np.argsort(-abs(P))[:8];print('freqs of shared power',f[i],abs(P[i]).round(2))
print('C3 sd clean',A.std(),B.std());f,p=welch(R[a]['x'][13],125,nperseg=1250);j=np.argsort(-p)[:6];print(f[j],np.sqrt(p[j]).round(1))
f,p=welch(A,125,nperseg=1250);j=np.argsort(-p)[:8];print(f[j],np.sqrt(p[j]).round(1))
E
dev/bin/python dup2.py
```

```
1 40 [(0.797, ('10', 0), ('10', 3)), (0.786, ('03', 0), ('09', 1)), (0.779, ('10', 0), ('10', 2)), (0.765, ('03', 0), ('09', 2))]
2 30 [(0.534, ('03', 0), ('10', 4)), (0.418, ('10', 0), ('10', 3)), (0.415, ('03', 0), ('09', 1)), (0.411, ('10', 0), ('10', 2))]
3 20 [(0.135, ('06', 4), ('08', 2)), (0.11, ('06', 3), ('08', 2)), (0.101, ('08', 0), ('08', 1)), (0.075, ('08', 2), ('08', 4))]
1 4 [(0.243, ('04', 4), ('05', 1)), (0.233, ('03', 1), ('03', 3)), (0.228, ('05', 1), ('08', 1)), (0.187, ('05', 1), ('08', 2))]
30 40 [(0.993, ('09', 0), ('09', 3)), (0.993, ('03', 0), ('09', 4)), (0.992, ('10', 0), ('10', 3)), (0.992, ('09', 3), ('10', 3))]
freqs of shared power [31.2 31.3 31.1 31.4  1.3  1.8  1.7  1.5] [2883.64 2880.06  117.07  115.05   10.82   10.12    8.45    7.16]
C3 sd clean 33.93165063849465 20.95405242750007
[50.1 50.2 31.3 31.2 50.  50.3] [169.4 157.2  73.   71.7  54.3  40. ]
[31.2 31.3 31.1 31.4  1.3  1.2  1.4  1.1] [72.3 72.3 14.6 14.6  4.7  4.5  4.4  4.3]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > line.py <<'E'
import sys,pickle,time; sys.path.insert(0,'entries/peterson-2020')
import mibci as m,numpy as np,pandas as pd
from scipy.signal import welch,iirnotch,filtfilt
R=pickle.load(open('R.pkl','rb'));rows=[]
for (s,r),d in sorted(R.items()):
    f,p=welch(d['x'],125,nperseg=1250);p=p.mean(0);t=(f>=31)&(f<=31.5);n=((f>=28)&(f<=30))|((f>=32.5)&(f<=34.5));e=(f>=1)&(f<=30)
    rows.append((s,r,np.sqrt(np.trapezoid(p[t],f[t])),np.sqrt(np.trapezoid(p[e],f[e])),p[t].max()/np.median(p[n]),f[t][p[t].argmax()]))
T=pd.DataFrame(rows,columns='s r line eeg peak_ratio f'.split())
for c in('line','eeg','peak_ratio'): print(c);print(T.pivot(index='s',columns='r',values=c).round(1).to_string())
print(sorted(set(T.f)))
A=np.array([0,1]);b,a=iirnotch(31.25,30,fs=125);t0=time.time();o=[]
for i,s in enumerate(m.SUBJECTS):
    y=m.epochs(R,s)[1];fo=m.folds(y,np.random.default_rng([7,i]),True);w=[]
    for N in(0,1):
        Q={(s,r):dict(R[s,r],x=filtfilt(b,a,R[s,r]['x'])) if N else R[s,r] for r in range(1,5)}
        P=m.prepare(m.epochs(Q,s)[0],0)
        w+=[*m.cv_csp(P['csp'][0][0],P['csp'][1][0],y,fo).mean((1,2)),*m.cv_bank(*P['bank'],y,fo,17,1,A,A,A[:1])[:,:,0].mean((2,3)).ravel()]
    o.append(w)
o=100*np.array(o);print('cols csp var,log pf var,log ptf var,log');print('plain',o[:,:6].mean(0).round(1),'notched',o[:,6:].mean(0).round(1));print((o[:,6:]-o[:,:6]).round(1));print(time.time()-t0)
E
dev/bin/python line.py
```

```
line
r      0     1     2     3     4
s                               
02   0.4   0.3   0.3   0.3   0.3
03  37.3   0.5   0.5   0.5   0.5
04   0.6   0.7   0.6   0.7   0.8
05   0.2   0.3   0.3   0.3   0.3
06   0.6   0.5   0.5   0.5   0.5
07   0.4   0.4   0.4   0.4   0.4
08   0.5   0.4   0.4   0.4   0.4
09  18.1  17.9  17.5  17.5  17.4
10  18.5  18.0  17.6  17.5  17.4
12   0.9   1.0   0.8   0.9   0.9
eeg
r      0     1     2     3      4
s                                
02   8.4   8.3   8.6  12.1    8.3
03   9.8   9.9  10.5  11.5   11.7
04  40.8  15.9  24.9  14.9  108.8
05  10.1  15.1  29.2  32.9   24.4
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
s=open('build.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
r("import collections\nimport time\nimport warnings\n","import collections\nimport json\nimport os\nimport time\n")
r("from concurrent.futures import ThreadPoolExecutor\n\nimport matplotlib","from concurrent.futures import ThreadPoolExecutor\n\nfor name in (\"OPENBLAS_NUM_THREADS\", \"MKL_NUM_THREADS\", \"OMP_NUM_THREADS\"):\n    os.environ[name] = \"1\"  # before numpy loads; the many small fits run in parallel over folds instead\n\nimport matplotlib")
r("from scipy.signal import welch\n","from scipy.signal import butter, filtfilt, iirnotch, sosfiltfilt, welch\n")
r("# No KVIQ-10 scores and no EMG in the snapshot.\nimport json\n","# No KVIQ-10 scores and no EMG in the snapshot.\n")
r("equal cue times, or correlated traces.","equal cue times, or correlated traces (3 to 20 Hz, clear of the\n# 50 Hz and 31.25 Hz lines, which correlate between any two runs that hold them).")
r('''short = {k: REC[k]["x"][:, 2000:14000] - REC[k]["x"][:, 2000:14000].mean(1, keepdims=True) for k in keys}''','''band = butter(5, [3, 20], "bandpass", fs=m.FS, output="sos")
short = {k: sosfiltfilt(band, REC[k]["x"])[:, 2000:14000] for k in keys}
short = {k: v / np.linalg.norm(v, axis=1, keepdims=True) for k, v in short.items()}
highest = 0''')
r('''        r = (short[a] * short[b]).sum(1) / np.sqrt((short[a] ** 2).sum(1) * (short[b] ** 2).sum(1))
        if np.median(np.abs(r)) > 0.5:
            correlated.append((a, b, round(float(np.median(np.abs(r))), 2)))''','''        r = float(np.median(np.abs((short[a] * short[b]).sum(1))))
        highest = max(highest, r)
        if r > 0.5:
            correlated.append((a, b, round(r, 2)))''')
r('''"; pairs with correlated traces:", correlated or "none")''','''"; pairs with correlated traces:", correlated or "none", f"(highest median |r| {highest:.2f})")''')
r('''    active = m.active_windows(env, m.emg_limit(EMG[s, 0]), onsets)
''','''    active = m.active_windows(env, m.emg_limit(EMG[s, 0]), onsets)[labels == 1].max(1)
    active = active[~np.isnan(active)]
''')
r('''np.nanmedian(np.nanmax(active[labels == 1], axis=1)),''','''np.median(active),''')
r('''int((np.nanmax(active[labels == 1], axis=1) >= 50).sum())})''','''int((active >= 50).sum()), "of": len(active)})''')
r('''print(key, f"plotted''','''print(f"sub-{key[0]} run {key[1]}", f"plotted''')
r('''print(maps[maps.method != "PTFBCSP"].groupby("method")[columns].max().to_string())''','''print(maps[maps.method != "PTFBCSP"].groupby("method")[columns].max().to_string())
print("\\nPFBCSP pattern readings above 50 of 100, claim's seed:")
print(own[(own.method == "PFBCSP") & (own["pattern at C3 or neighbour"] > 50)][["O1", "O6", "O3", "choice", "pattern at C3", "pattern at C3 or neighbour"]].to_string(index=False))
print("Highest count per seed, PFBCSP then CSP, pattern at C3 or neighbour:",
      [maps[(maps.method == k)].groupby("shift")["pattern at C3 or neighbour"].max().tolist() for k in ("PFBCSP", "CSP")])''')
r('''md(\'\'\'
The ten sessions''','''code(\'\'\'
# A narrow line at 31.25 Hz, a quarter of the sampling rate, inside the 1 to 40 Hz band that is kept.
rows = []
for (s, r), rec in sorted(REC.items()):
    f, p = welch(rec["x"], m.FS, nperseg=10 * m.FS)
    p = p.mean(0)
    at, near, eeg = (f >= 31) & (f <= 31.5), ((f >= 28) & (f <= 30)) | ((f >= 32.5) & (f <= 34.5)), (f >= 1) & (f <= 30)
    rows.append({"subject": s, "run": r, "RMS at 31-31.5 Hz (uV)": np.sqrt(np.trapezoid(p[at], f[at])),
                 "RMS at 1-30 Hz (uV)": np.sqrt(np.trapezoid(p[eeg], f[eeg])), "peak power / neighbours": p[at].max() / np.median(p[near])})
line31 = pd.DataFrame(rows)
print(line31[line31["peak power / neighbours"] > 10].round(1).to_string(index=False))
rest = line31[line31["peak power / neighbours"] <= 10]
print(f"other {len(rest)} runs: RMS at most {rest['RMS at 31-31.5 Hz (uV)'].max():.1f} uV, peak at most {rest['peak power / neighbours'].max():.1f} x neighbours")
\'\'\',\'finding-line-at-31hz\')
md(\'\'\'
The ten sessions''')
r('''md(RES['noisy'])''','''code(\'\'\'
# Variant: does the 31.25 Hz line change the accuracies? A notch (Q 30, forward and backward) before the 1 to 40 Hz filter, same folds.
b, a = iirnotch(31.25, 30, fs=m.FS)
rows = []
for i, s in enumerate(m.SUBJECTS):
    notched = {(s, r): {**REC[s, r], "x": filtfilt(b, a, REC[s, r]["x"])} for r in range(1, 5)}
    p, y, fold = m.prepare(m.epochs(notched, s)[0], 0), EPOCHS[s][1], FOLDSN[0, s, 0]
    c = m.cv_csp(p["csp"][0][0], p["csp"][1][0], y, fold).mean((1, 2))
    k = m.cv_bank(*p["bank"], y, fold, len(m.BANDS), m.SINGLE, BOTH, BOTH, BOTH[:1])[:, :, 0].mean((2, 3))
    rows.append(100 * np.stack([c, k[0], k[1]]) - diff[0, i, :, :, 0])
print("Notched minus not notched, mean over subjects, rows CSP, PFBCSP, PTFBCSP, columns variance, log variance:")
print(np.mean(rows, axis=0).round(2))
\'\'\')
md(RES['noisy'])''')
open('build.py','w').write(s)
E
cat > texts.py <<'PY'
SLOT2,SLOT3='#f47230','#00b894'
HEADER='''
# Reproducing Peterson et al. (2020) from OpenNeuro ds003810

**Paper.** Peterson V, Galván C, Hernández H, Spies R (2020). A feasibility study of a complete low-cost
consumer-grade brain-computer interface system. *Heliyon* 6(3), e03425.
[doi:10.1016/j.heliyon.2020.e03425](https://doi.org/10.1016/j.heliyon.2020.e03425). The claims file was written from
the version of record in PubMed Central (PMC7056654).

**Dataset.** [OPENNEURO:ds003810](https://openneuro.org/datasets/ds003810/versions/2.0.2), snapshot 2.0.2,
doi:10.18112/openneuro.ds003810.v2.0.2. The paper cites no version, so the most recent snapshot is pinned. The files
read are the 50 `*_eeg.edf`, `participants.tsv`, `task-MIvsRest_channels.tsv`, `task-MIvsRest_events.json`, one EEG
sidecar and the README. The `id` of each EDF file is a git-annex key that holds its MD5, and the loader checks every
file against it.

**Outside inputs.** The EMG recordings are in the repository the paper links, vpeterson/MI-OpenBCI at commit 57b4c04
(C1 below). The epochs the authors released, NiCALab-IMAL/Database-MIOpenBCI at commit d3367b6, are used only to check
the trials and labels. GSDA follows the first author's code, vpeterson/gsda at commit ff7c693.

M1 to M7 and O1 to O7 are the method notes in the opening comment of `claims/peterson-2020.yaml`. Each random draw
uses the seed the protocol derives from the claim's name.

| Claim | Data | Status |
|---|---|---|
| mcat-trial-counts | dataset | tested |
| emg-one-subject-excluded | elsewhere | run on 11 subjects, blocked: metadata insufficient |
| fig7-filter-removes-50hz | dataset | tested |
| fig7-50hz-noise-2-to-4-times | dataset | tested |
| fig8-csp-variance-separation | dataset | tested |
| fig9-csp-accuracy | dataset | tested |
| fig9-pfbcsp-accuracy | dataset | tested |
| fig9-ptfbcsp-accuracy | dataset | tested |
| fig9-time-frequency-improves | dataset | tested |
| fig9-subject9-below-mcat | dataset | tested |
| comparable-to-clinical-grade | with inputs | blocked: data missing |
| noisy-signals-same-accuracy | dataset | tested |
| fig10-maps-contralateral-motor | dataset | tested |
| fig11-kviq-no-correlation | dataset | blocked: data missing |
| cost-10-to-20-percent | dataset | blocked: data missing |
| unstable-communication | dataset | blocked: data missing |
'''
CLOCK='''
Decoding is at chance before the cue (50.0% on average) and at 77.6% in the task window, so the cues fit the signal. In
`sub-10` the task window gives only 59.8%, so for that subject the fit is weakly supported.
'''
RES={}
RES['mcat']='''
**Result: reproduced.** Subject 1 has 150 trials and the nine others 160, and the thresholds are 56.67% and 56.25%. The short
run of Subject 1 is run 3 in the dataset, not RUN4 as the paper says.
'''
RES['emg']='''
**Result: blocked, metadata insufficient.** In the ten subjects the paper kept, no trial of RUN1 to RUN4 is contaminated, under
either reading and either filter order. The claim then turns on S13, whose cue times are not public. Under the cue times
of other runs, 36 to 56% of its trials are contaminated, with a median of 46%, and the count passes half in 6% of the
combinations. S13 stands far apart from the other ten, as the paper says, but whether it passes 50% cannot be settled. In
RUN0 the EMG rises in the grasp trials of nine of the ten subjects, so there the two clocks agree. In `sub-09` it does not.
The paper's rule flags most of the real grasps of RUN0 in six subjects and none in the other four, so it misses some real movement.
'''
RES['filter']='''
**Result: reproduced.** Under reading (b), after the filter the 49 to 51 Hz amplitude is below the mean at 1 to 40 Hz in all 50
runs (at most 0.047 of it with 2-s segments, against up to 37.6 times it before). Under reading (a) a local peak is left
at 50 Hz in 22 of 50 runs, so the line is strongly reduced but not always gone. The outcome rests on reading (b).
'''
RES['ratio']='''
**Result: reproduced.** With 2-s segments, runs of five subjects under reading (a) and of four under reading (b) have a ratio from 1.8 to
4.4, and at least four subjects do for every segment length shown. Some runs are above the range, up to 8.97 under (a) and
5.62 under (b), and in other subjects the line is weaker than the EEG.
'''
RES['csp']='''
**Result: not reproduced.** The average is 75.59% under the adopted reading and 75.32 to 77.95% over the 16 readings, all above the
upper bound of 75.27%. The nearest reading misses it by 0.05 points. With one of the four other seeds, two readings fall within
tolerance, so the outcome depends on the seed. The accuracy here is higher than the paper's, by 2.4 points under the adopted reading.
'''
RES['pf']='''
**Result: reproduced.** The average is 75.65% under the adopted reading, and 20 of 32 readings are within tolerance under the claim's
seed. The adopted reading is within tolerance under all five seeds. With log variance and the other choices as adopted it is 77.21%.
'''
RES['ptf']='''
**Result: not reproduced.** The average is 74.07% under the adopted reading and 72.84 to 80.34% over the 32 readings, below the lower
bound of 80.72% under every reading and seed. When the CSP filters are learned on all trials, test trials included, the average is
91.6% with variance and 97.0% with log variance. The paper does not say whether its filters were learned within the training folds.
'''
RES['improves']='''
**Result: not reproduced.** PTFBCSP exceeds CSP in 13 of 32 readings, so the readings disagree and the outcome is that of the adopted
one, where PTFBCSP is lower by 1.52 points (1.38 to 1.72 over the seeds). With log variance it is higher in 11 of 16 readings, by
at most 3.45 points. The first part of the claim holds, as the CSP average is above 73% in every reading. No reading reaches 83%.
'''
RES['nine']='''
**Result: not reproduced.** The CSP accuracy of Subject 9 is 57.50 to 60.94% over the 16 readings, above the threshold of 56.25%. It is
the lowest of the ten subjects under the adopted reading, as in the paper. One reading under one of the four other seeds gives
56.06%, below the threshold, so the outcome depends on the seed. PTFBCSP leaves Subject 7 (`sub-08`) below the threshold in 6 of 32 readings.
'''
RES['fig8']='''
**Result: reproduced, narrowly.** The separation holds on held-out trials in 6 of 10 subjects with the forward filter (both orders of
cutting are 6 or 5) and, with random folds, with the zero-phase filter too. Under the adopted reading it holds in 5 of 10, which is
not more than half. For the outermost filter of each end alone it holds in 8 of 10, and with trials scaled by their
total variance all four filters separate in 7 or 8 of 10.
'''
RES['noisy']='''
**Result: reproduced.** Using the signals as recorded changes the average by -0.36 points for CSP, -0.07 for PFBCSP and +0.14 for
PTFBCSP, within the bounds of 2.12, 1.82 and 3.08, and so does every seed. Single subjects change by up to 6.1 points. For Subject 9, CSP
on the noisy signals gives 55.9%, below the threshold of 56.25%. The 31.25 Hz line found above has little effect on the averages.
'''
RES['fig10']='''
**Result: partially reproduced.** For PFBCSP the pattern has its largest weight at C3 or a neighbour in up to 70 of 100 training sets, and
at C3 itself in up to 57, under readings that filter the 4-s epoch before cutting. Some reading passes half under each of the
five seeds. Under the adopted reading it is 25 of 100. For CSP it never passes 30 of 100 under any reading or seed, and T6 is the
commonest electrode under the adopted one.
'''
BLOCKED='''
## Claims not tested

- **comparable-to-clinical-grade**, data missing. The claim needs the Ant Neuro recordings of the paper's reference 26. The paper gives
  no location for them. The first author's GitHub repositories, those of the laboratory, and searches of Zenodo and DataCite showed no copy.
- **fig11-kviq-no-correlation**, data missing. The KVIQ-10 scores are not in the dataset (see the cell above on what is missing), and
  neither the paper nor the linked repositories give them.
- **cost-10-to-20-percent**, data missing. The paper gives no prices and does not name the clinical-grade device it compares with.
- **unstable-communication**, data missing. It is an account of the experimenters' experience, with no log. The only trace in the
  recordings is the run of 30 trials tested in mcat-trial-counts.
'''.replace('- **comparable-to-clinical-grade**','- comparable-to-clinical-grade').replace('- **fig11-kviq-no-correlation**','- fig11-kviq-no-correlation').replace('- **cost-10-to-20-percent**','- cost-10-to-20-percent').replace('- **unstable-communication**','- unstable-communication')
SUMMARY='''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| mcat-trial-counts | reproduced |
| emg-one-subject-excluded | blocked: metadata insufficient |
| fig7-filter-removes-50hz | reproduced (assumption) |
| fig7-50hz-noise-2-to-4-times | reproduced (assumption) |
| fig8-csp-variance-separation | reproduced (assumption) |
| fig9-csp-accuracy | not reproduced (depends on the seed) |
| fig9-pfbcsp-accuracy | reproduced (assumption) |
| fig9-ptfbcsp-accuracy | not reproduced |
| fig9-time-frequency-improves | not reproduced (assumption) |
| fig9-subject9-below-mcat | not reproduced (depends on the seed) |
| comparable-to-clinical-grade | blocked: data missing |
| noisy-signals-same-accuracy | reproduced (assumption) |
| fig10-maps-contralateral-motor | partially reproduced (assumption) |
| fig11-kviq-no-correlation | blocked: data missing |
| cost-10-to-20-percent | blocked: data missing |
| unstable-communication | blocked: data missing |

Motor imagery can be decoded from these recordings with all three methods. CSP does a little better here than in the paper, PFBCSP the
same, and PTFBCSP worse, so the gain the paper reports from several time windows is not found.

**How the analysis differs from the paper's.** The paper leaves open where and in which direction the bands are filtered, whether the
features are variances or their logarithms, the GSDA penalties, how folds are formed, and whether the CSP filters were learned within
the training folds. Every reading named in the claims file was run, with all learning inside the training folds. The settings of GSDA
come from the first author's published code, because the paper that describes PTFBCSP (its reference 26) could not be read.

**What was found about the dataset.**

- The KVIQ-10 scores, the EMG and the two excluded subjects are not in it.
- The run with 30 trials is run 3 of `sub-02`, where the paper says RUN4.
- All runs of `sub-09` and `sub-10`, and run 0 of `sub-03`, hold a narrow line at 31.25 Hz of 17 to 37 uV, inside the band that
  is analysed. Nothing in the files mentions it.
- There are no `events.tsv` files, the EDF files give no unit, and the sidecars say `n/a` for the filter used at acquisition.
- The start dates in the EDF headers are all 3 November 2021, after the paper was published.
- The epochs the authors released elsewhere as filtered 1 to 40 Hz are the signal as recorded.
'''
SUMMARY=SUMMARY.replace("**How the analysis differs from the paper's.**","How the analysis differs from the paper's.").replace("**What was found about the dataset.**","What was found about the dataset:")
HEADER=HEADER.replace('**','')
PY
cd  OUT=$PWD/entries/peterson-2020/reproduce_peterson_2020.ipynb $TMPDIR/dev/bin/python $TMPDIR/build.py && time python tools/entry.py all entries/peterson-2020 2>&1 | tail -5; date -u
```

```
0 error(s)
FAIL  reproduce_peterson_2020.ipynb  (758 s)

real	12m52.936s
user	46m45.652s
sys	0m16.613s
Sat Dec 26 10:35:59 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls -la executed/peterson-2020; python3 - <<'E'
import nbformat
from datetime import datetime as D
nb=nbformat.read('executed/peterson-2020/reproduce_peterson_2020.ipynb',4)
for i,c in enumerate(nb.cells):
    for o in c.get('outputs',[]):
        if o.output_type=='error': print(i,o.ename,o.evalue[:600],c.source[:200])
    e=c.metadata.get('execution')
    if e and 'iopub.status.idle' in e:
        f=lambda s:D.fromisoformat(s.replace('Z','+00:00'));t=(f(e['iopub.status.idle'])-f(e['iopub.status.busy'])).total_seconds()
        if t>20: print(i,round(t),c.metadata.get('tags'))
E
```

```
total 260
drwxr-xr-x 3 runner runner   4096 Dec 26 10:23 .
drwxr-xr-x 3 runner runner   4096 Dec 26 09:52 ..
drwxr-xr-x 5 runner runner   4096 Dec 26 10:23 .venv
-rw-r--r-- 1 runner runner 249197 Dec 26 10:19 reproduce_peterson_2020.ipynb
-rw-r--r-- 1 runner runner   3405 Dec 26 10:35 result.json
33 54 ['claim:fig9-pfbcsp-accuracy']
36 1185 ['claim:fig9-ptfbcsp-accuracy']
37 47 None
50 251 ['claim:noisy-signals-same-accuracy']
53 36 ['claim:fig10-maps-contralateral-motor']
```

**Agent calls Bash**

```bash
cd  cat executed/peterson-2020/result.json | tail -c 2600; sed -n 1,60p <(grep -n "def run\b\|def execute\|errors\|result.json" tools/entry.py)
```

```
neighbour\": [\"C3\", \"F3\", \"T3\", \"P3\", \"Cz\"]}\ny = EPOCHS[\"03\"][1]\nTOPS = {}\nfor shift in SHIFTS:\n    rng = np.random.default_rng(m.seed(\"fig10-maps-contralateral-motor\", shift))\n    sets = [m.folds(y, rng, True), m.folds(y, rng, False)]\n    for o6 in (0, 1):\n        for o in range(4):\n            for rep in range(10):\n                for k in range(10):\n                    for key, (w, pattern, block) in m.top_maps(PREP[\"03\", o], y, sets[o6][rep] != k, multiple=shift == 0).items():\n                        TOPS.setdefault((shift, o6, o, *key), []).append((channels[np.argmax(np.abs(w))], channels[np.argmax(np.abs(pattern))], block))\nrows = []\nfor (shift, o6, o, method, o3, choice), tops in TOPS.items():\n    rows.append({\"shift\": shift, \"O6\": O6[o6], \"O1\": O1[o], \"O3\": O3[o3], \"method\": method, \"choice\": choice,\n                 **{f\"pattern at {n}\": sum(p in e for _, p, _ in tops) for n, e in near.items()},\n                 **{f\"filter at {n}\": sum(w in e for w, _, _ in tops) for n, e in near.items()},\n                 \"commonest pattern\": \" \".join(f\"{e} {c}\" for e, c in collections.Counter(p for _, p, _ in tops).most_common(3))})\nmaps = pd.DataFrame(rows)\nown = maps[maps[\"shift\"] == 0]\nprint(\"Training sets of 100 with the largest weight there, claim's seed, adopted O1 and O6:\")\nprint(own[(own.O1 == O1[0]) & (own.O6 == O6[0])].drop(columns=[\"shift\", \"O1\", \"O6\"]).to_string(index=False))\nprint(\"\\nHighest count over all readings, claim's seed, and over the five seeds:\")\ncolumns = [c for c in maps.columns if \" at \" in c]\nprint(own.groupby(\"method\")[columns].max().to_string())\nprint(maps[maps.method != \"PTFBCSP\"].groupby(\"method\")[columns].max().to_string())\nprint(\"\nPFBCSP pattern readings above 50 of 100, claim's seed:\")\nprint(own[(own.method == \"PFBCSP\") & (own[\"pattern at C3 or neighbour\"] > 50)][[\"O1\", \"O6\", \"O3\", \"choice\", \"pattern at C3\", \"pattern at C3 or neighbour
[... 18 more lines not kept]
```

**Agent**

A string-escape bug in the last analysis cell; every cell before it passed. I'll compile and smoke-test all the cells this time before rerunning, so nothing gets wasted again.

**Agent calls Bash**

```bash
cd entries/peterson-2020; python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build.py';s=open(p).read()
s=s.replace('print("\nPFBCSP pattern','print("\\\\nPFBCSP pattern');open(p,'w').write(s)
E
OUT=$PWD/reproduce_peterson_2020.ipynb $TMPDIR/dev/bin/python $TMPDIR/build.py
python3 -c "
import nbformat
[compile(c.source,c.id,'exec') for c in nbformat.read('reproduce_peterson_2020.ipynb',4).cells if c.cell_type=='code'];print('all compile')"
$TMPDIR/dev/bin/python $TMPDIR/smoke.py > $TMPDIR/smoke.txt 2>&1; tail -28 $TMPDIR/smoke.txt | cut -c1-200; grep -A14 "finding-line-at" $TMPDIR/smoke.txt; grep "Pairs with" $TMPDIR/smoke.txt; grep -A14 "RUN0: EMG" $TMPDIR/smoke.txt
```

```
Traceback (most recent call last):
  File "<string>", line 3, in <module>
    [compile(c.source,c.id,'exec') for c in nbformat.read('reproduce_peterson_2020.ipynb',4).cells if c.cell_type=='code'];print('all compile')
     ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "cell-55", line 29
    print("
          ^
SyntaxError: unterminated string literal (detected at line 29)
04  1.9    -0.4      0.3   2.09
05  0.2     1.6     -2.4   0.16
06 -3.5    -0.7      2.8   3.47
07  0.3     1.2      0.2   0.77
08  1.2    -0.0      0.3   1.04
09 -0.4    -0.5      0.2   0.92
10 -4.1    -1.1      1.0   2.70
12  3.3    -0.6      0.9   3.65
Variant, CSP accuracy against the 50 Hz ratio over subjects: Spearman -0.24, p = 0.51
Variant, PFBCSP accuracy against the 50 Hz ratio over subjects: Spearman -0.08, p = 0.83
Variant, PTFBCSP accuracy against the 50 Hz ratio over subjects: Spearman -0.59, p = 0.07
sub-10, CSP on noisy signals: 55.9% (seeds 54.7 to 56.4)
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/peterson-2020; sed -i 's/print("\\nPFBCSP pattern/print("\\\\nPFBCSP pattern/' $TMPDIR/build.py
OUT=$PWD/reproduce_peterson_2020.ipynb $TMPDIR/dev/bin/python $TMPDIR/build.py
python3 -c "
import nbformat
[compile(c.source,c.id,'exec') for c in nbformat.read('reproduce_peterson_2020.ipynb',4).cells if c.cell_type=='code'];print('all compile')"
cat > $TMPDIR/s55.py <<'E'
# run only what the map cell needs
import sys,os,nbformat;sys.path.insert(0,os.getcwd())
import mibci as m,numpy as np,pandas as pd,pickle,time,collections
REC=pickle.load(open(os.environ['TMPDIR']+'/R.pkl','rb'));EPOCHS={'03':m.epochs(REC,'03')};PREP={('03',o):m.prepare(EPOCHS['03'][0],o) for o in range(4)}
SHIFTS=(0,1000,2000,3000,4000);O1=['a','b','c','d'];O3=['v','l'];O6=['s','r']
exec([c.source for c in nbformat.read('reproduce_peterson_2020.ipynb',4).cells if 'claim:fig10-maps-contralateral-motor' in c.metadata.get('tags',[])][0])
E
$TMPDIR/dev/bin/python $TMPDIR/s55.py | tail -14
cd ../..; time python tools/entry.py all entries/peterson-2020 2>&1 | tail -3; date -u
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/show.py 0 70 > $TMPDIR/final.txt; grep -n "=====" $TMPDIR/final.txt | tail -20; grep -A8 "RMS at 31" $TMPDIR/final.txt | head -3; grep -A5 "Notched minus" $TMPDIR/final.txt; grep -A11 "PFBCSP pattern readings" $TMPDIR/final.txt; grep "Readings in tolerance\|Readings where\|Adopted reading, diff\|Readings below\|highest PTF\|^mean\|mean:\|in tolerance\|seeds -" $TMPDIR/final.txt | cut -c1-220; grep "zero-phase stratified" $TMPDIR/final.txt | cut -c1-140; grep "per seed, strat\|Variant, trials\|total of" $TMPDIR/final.txt
```

```
all compile
method                                                                                    
CSP                 1                          30            29                         30
PFBCSP             61                          71            24                         30

PFBCSP pattern readings above 50 of 100, claim's seed:
O1 O6 O3 choice  pattern at C3  pattern at C3 or neighbour
 c  s  v GSDA a             49                          57
 c  s  v GSDA b             55                          69
 c  s  l GSDA b             51                          55
 c  r  v GSDA a             50                          64
 c  r  v GSDA b             57                          70
 c  r  l GSDA b             51                          58
Highest count per seed, PFBCSP then CSP, pattern at C3 or neighbour: [[70, 71, 66, 62, 70], [29, 24, 23, 24, 30]]
29 s
Installed kernelspec registry-peterson-2020 in executed/peterson-2020/.venv/share/jupyter/kernels/registry-peterson-2020
0 error(s)
pass  reproduce_peterson_2020.ipynb  (790 s)

real	13m24.693s
[... 3 more lines not kept]
```

```
143:===== 14 ['finding-line-at-31hz']
158:===== 16 ['claim:mcat-trial-counts']
171:===== 19 None
186:===== 20 ['claim:emg-one-subject-excluded']
222:===== 23 ['claim:fig7-filter-removes-50hz']
227:===== 24 None
235:===== 26 ['claim:fig7-50hz-noise-2-to-4-times']
269:===== 29 None
272:===== 31 ['claim:fig9-csp-accuracy']
298:===== 34 ['claim:fig9-pfbcsp-accuracy']
341:===== 37 ['claim:fig9-ptfbcsp-accuracy']
384:===== 38 None
400:===== 39 None
406:===== 42 ['claim:fig9-time-frequency-improves']
447:===== 45 ['claim:fig9-subject9-below-mcat']
460:===== 48 ['claim:fig8-csp-variance-separation']
482:===== 51 ['claim:noisy-signals-same-accuracy']
509:===== 52 None
515:===== 55 ['claim:fig10-maps-contralateral-motor']
553:===== 58 None
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/texts.py';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("30 of 100 under any reading or seed, and T6 is the\ncommonest electrode under the adopted one.","30 of 100 under any reading or seed. The commonest\nelectrode there is T6 or T5.")
r("under readings that filter the 4-s epoch before cutting.","when the 4-s epoch is filtered forward and backward before cutting.")
r('''in 6 of 10 subjects with the forward filter (both orders of
cutting are 6 or 5) and, with random folds, with the zero-phase filter too.''','''in 6 of 10 subjects under five of the eight
combinations of O1 and O6, and in 5 of 10 under the other three.''')
r("It is\nthe lowest of the ten subjects under the adopted reading, as in the paper.","It is\nthe lowest of the ten subjects under the adopted reading.")
r("The 31.25 Hz line found above has little effect on the averages.","Removing the 31.25 Hz line found above changes the averages by at most 0.51 points.")
open(p,'w').write(s)
E
sed -i 's/runtime_minutes: 15/runtime_minutes: 14/' entries/peterson-2020/entry.yaml
cat > entries/peterson-2020/README.md <<'E'
# Peterson, Galván, Hernández & Spies (2020) from OpenNeuro ds003810

Tests the findings of [Peterson et al. (2020)](https://doi.org/10.1016/j.heliyon.2020.e03425) on
[OPENNEURO:ds003810](https://openneuro.org/datasets/ds003810/versions/2.0.2), the EEG of the 10
subjects the paper analysed, who imagined grasping or rested while recorded with OpenBCI boards.

| Claim | Outcome |
|---|---|
| Subject 1 has 150 trials, the others 160, thresholds 56.66% and 56.25% | Reproduced |
| One subject has more than half of the trials contaminated by EMG | Blocked: metadata insufficient |
| A 1 to 40 Hz filter removes the 50 Hz noise | Reproduced |
| In some sessions 50 Hz noise is 2 to 4 times the EEG | Reproduced |
| CSP filters separate the conditions by variance | Reproduced |
| CSP accuracy 73.15% | Not reproduced (75.59%) |
| PFBCSP accuracy 77.21% | Reproduced (75.65%) |
| PTFBCSP accuracy 83.80% | Not reproduced (74.07%) |
| Accuracy rises with several time and frequency bands | Not reproduced |
| Subject 9 is below the threshold with CSP | Not reproduced |
| Noisy and clean signals give the same accuracy | Reproduced |
| Maps of Subject 2 point to the area around C3 | Partially reproduced |
| Comparable to a clinical-grade system | Blocked: data missing |
| No correlation with the KVIQ-10 score | Blocked: data missing |
| Cost of 10 to 20% of a clinical-grade device | Blocked: data missing |
| Unstable wireless communication | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper leaves several method details open. The notebook runs every reading the claims file names,
and most outcomes rest on a stated assumption. The CSP accuracy and Subject 9 outcomes change with the
random seed of the folds.

Checks made that found no problem: trial counts against the description, channel order, recordings
deposited twice, the cues against the signal (decoding before and after the cue), and the trials and
labels against the epochs the authors released elsewhere.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/peterson-2020-01.yaml`](../../attempts/peterson-2020-01.yaml).

- `reproduce_peterson_2020.ipynb`: the analysis. It takes about 14 minutes, most of it the
  cross-validation of PTFBCSP under 32 readings and five seeds.
- `mibci.py`: reading the EDF files, the filters, CSP, a port of the first author's GSDA code, the
  cross-validation, and the EMG measures. Other notebooks on this dataset can import it.
E
cat > $TMPDIR/rec.py <<'PY'
import yaml
NB='reproduce_peterson_2020.ipynb'
def o(claim,outcome,notes,dev=(),**k):
    d={'claim':claim,'outcome':outcome}
    if 'blocked_by' in k: d['blocked_by']=k.pop('blocked_by')
    if outcome!='blocked' or k.pop('shown',False): d['notebook']=NB; d['output']='claim:'+claim
    d.update(k); d['notes']=notes
    if dev: d['deviations']=list(dev)
    return d
ADOPT=('Assumed reading. Each 2-s window is cut and then filtered forward and backward (O1), features are variances (O3), folds are '
 'stratified by class (O6). The paper filters "each EEG segment" and obtains features "as the variance of a small number of pairs of '
 'spatial patterns" (MI detection performance, paragraphs 3 and 2), and names a "backward-forward" filter for its own processing '
 '(Temporal and frequency information). Stratified folds are the usual practice. Every other reading was run.')
G=('GSDA settings are not in the paper. Reading (a) of O5, the search over the l2 weight and the l1 bound of the example in the first '
 "author's code (vpeterson/gsda), is assumed, as it is the published use of the algorithm. Reading (b) was run too.")
Q='The question for the authors is in the first finding about the methods.'
out=[
o('mcat-trial-counts','reproduced','Subject 1 (sub-02) has 150 trials and the nine others 160. The thresholds are 85/150 = 56.67% and 90/160 = 56.25%. The run with 30 trials is run 3 in the dataset, where the statement says RUN4, so that part of the statement does not match the files.',measured=[150,160,56.6667,56.25]),
o('emg-one-subject-excluded','blocked','The EMG of S13, the subject the repository names as excluded, is public, but its cue times are not in the dataset or in the repository, so its trials cannot be cut. In the ten kept subjects no trial of RUN1 to RUN4 is contaminated, for either channel alone or together and for low-pass orders 3 and 4. Under the cue times of 39 other runs of the same protocol, S13 has 57 to 90 contaminated trials of 160 (36 to 56%, median 46%), above half in 6% of the combinations. S13 stands apart from the others, but whether it passes 50% cannot be settled without its cue times. In RUN0 the EMG rises in the grasp trials of nine of ten subjects (not sub-09), which supports the alignment of the two recordings.',
 ['Cue times come from the dataset, which holds the same recordings as the repository and also run 3 of S10, which the repository lacks.','One trial of sub-03 runs past the end of the EMG and is left out.'],blocked_by='metadata_insufficient',shown=True),
o('fig7-filter-removes-50hz','reproduced','Reading (b) holds in all 50 runs. After the filter the 49 to 51 Hz amplitude is at most 0.047 of the mean at 1 to 40 Hz (2-s segments), against up to 37.6 times it before. Under reading (a) no peak is left in 28 of 50 runs (34 with 1-s and 17 with 4-s segments). In the run shown the median channel SD falls from 83.8 to 11.3 uV.',
 ["The measure of \"discarded\" is assumed, as the criterion says. Reading (b) decides, since reading (a) does not hold in every run.",'Welch spectra with 2-s Hann segments, a standard choice; 1-s and 4-s segments give the same outcome.'],assumed=True),
o('fig7-50hz-noise-2-to-4-times','reproduced','With 2-s segments, 8 of 40 runs in five subjects have a ratio from 1.8 to 4.4 under reading (a), and 15 of 40 runs in four subjects under reading (b). At least four subjects do for every segment length. Ten runs are above the range under (a), up to 8.97, and two under (b), up to 5.62. RUN0 is shown and not counted.',
 ['The ratio, the median over channels and the count of subjects are assumed, as the criterion says. Both readings give the same outcome.'],assumed=True),
o('fig8-csp-variance-separation','reproduced','On held-out trials the four filters separate the conditions in 6 of 10 subjects under five of the eight combinations of O1 and O6, and in 5 of 10 under the other three, the adopted one among them. The criterion asks for more than half under one reading, so this is a narrow pass. Over the five seeds the count is 4 to 6 per combination, and some combination reaches 6 under each seed. The outermost filter of each end separates in 8 of 10, and with trials scaled by their total variance all four filters do in 7 or 8 of 10.',
 ['Held-out trials and a majority of subjects are assumed, as the criterion says, since the paper shows one example.','The outcome rests on readings other than the one adopted for the accuracy claims, which gives 5 of 10 subjects.'],assumed=True),
o('fig9-csp-accuracy','not_reproduced','75.59% under the adopted reading and 75.32 to 77.95% over the 16 readings, all above the upper bound of 75.27%, the nearest by 0.05 points. Measured value under the adopted reading over the five seeds 75.59 to 76.10. Readings within tolerance per seed 0, 0, 2, 0 and 0 of 16. The accuracy is higher than the paper reports. The spreads for the adopted reading are 1.88 (a), 0.58 (b) and 9.12 (c) points, so the printed 2.12 is close to (a). '+Q,
 [ADOPT,'The classifier after CSP is the linear discriminant of the RCSP toolbox, which the claims file gives as the one available reading (O4).','All learning is inside the training folds, which the paper does not state (M7).'],measured=75.59,assumed=True,seed_sensitive=True),
o('fig9-pfbcsp-accuracy','reproduced','75.65% under the adopted reading (75.59 to 76.24 over the five seeds), within 75.39 to 79.03. Over the 32 readings 73.90 to 80.68, with 20 within tolerance under the claim\'s seed and 20 to 22 over the five. With log variance and the other choices as adopted, 77.21%. The spreads for the adopted reading are 2.13 (a), 0.71 (b) and 9.21 (c) points.',
 [ADOPT,G],measured=75.65,assumed=True),
o('fig9-ptfbcsp-accuracy','not_reproduced','74.07% under the adopted reading (74.07 to 74.54 over the five seeds) and 72.84 to 80.34 over the 32 readings, below the lower bound of 80.72% under every reading and seed. As a diagnostic outside the criterion, learning the CSP filters on all trials, test trials included, gives 91.6% with variance and 97.0% with log variance, so where the filters were learned matters much for this method. The paper does not say. '+Q,
 [ADOPT,G,'All learning is inside the training folds, which the paper does not state (M7).',"The paper follows the methodology of its reference 26 for PTFBCSP. That paper is not open at the publisher, and the repository copy could not be read, so its settings are not used."],measured=74.07,assumed=True),
o('fig9-time-frequency-improves','not_reproduced','PTFBCSP exceeds CSP in 13 of 32 readings, 2 of 16 with variance and 11 of 16 with log variance, by at most 3.45 points. The readings disagree, so the outcome is that of the adopted one, where PTFBCSP is 1.52 points lower (1.38 to 1.72 over the five seeds) and higher in 3 of 10 subjects. PFBCSP is 0.06 points above CSP there. The first part of the statement holds, as CSP is above 73% in every reading. No PTFBCSP average reaches 83%. With log variance and the other choices as adopted, PTFBCSP is 1.15 points higher.',
 [ADOPT,G],assumed=True),
o('fig9-subject9-below-mcat','not_reproduced','Subject 9 (sub-10) reaches 57.50 to 60.94% over the 16 readings, above 56.25%, and is the lowest subject under the adopted reading (60.06%). Over the five seeds the range is 56.06 to 61.06, and one reading under one seed (plus 4000) is below the threshold. On the signals as recorded, without the 1 to 40 Hz filter, CSP gives this subject 55.9% (54.7 to 56.4). Under PTFBCSP Subject 7 (sub-08) is below the threshold in 6 of 32 readings.',
 ['All 16 readings of O1, O3 and O6 were run. None is below the threshold under the claim\'s seed.'],seed_sensitive=True),
o('comparable-to-clinical-grade','blocked','Needs the Ant Neuro recordings of reference 26, for which the paper gives no location. No copy was found in the GitHub repositories of the first author and the laboratory, on Zenodo or through DataCite. As a variant that does not test the claim, the averages here under the adopted reading differ from the printed clinical ones by 1.53 (CSP), 2.64 (PFBCSP) and 10.77 (PTFBCSP) points, against summed spreads of 3.58, 3.77 and 5.70.',blocked_by='data_missing'),
o('noisy-signals-same-accuracy','reproduced','Noisy minus clean is -0.36 points for CSP, -0.07 for PFBCSP and +0.14 for PTFBCSP, within 2.12, 1.82 and 3.08. Over the five seeds -0.66 to -0.36, -0.13 to +0.28 and -0.16 to +0.85. With log variance -0.45, +0.29 and +0.57. Single subjects change by up to 6.1 points. Accuracy does not correlate with the 50 Hz ratio over subjects (Spearman -0.24, -0.45 and -0.22, p at least 0.19).',
 ['The paper names no test. The bounds, and noisy as the signal without the 1 to 40 Hz filter, are assumed, as the criterion says.',ADOPT,G],assumed=True),
o('fig10-maps-contralateral-motor','partially_reproduced','For PFBCSP the pattern has its largest weight at C3 or a neighbour in up to 70 of 100 training sets, and at C3 in up to 57. It passes half in 6 of the 32 combinations of O1, O3, O5 and O6, all with the 4-s epoch filtered forward and backward before cutting. The highest count per seed is 70, 71, 66, 62 and 70. Under the adopted reading it is 25 of 100 (12 at C3). For CSP the highest count is 29 under the claim\'s seed and 30 over the five, with T6 or T5 the commonest electrode. The largest filter weight is at C3 or a neighbour in at most 28 (CSP) and 29 (PFBCSP) of 100, and the PTFBCSP pattern in at most 16.',
 ['The paper does not define the most significant feature or identify the trial shown. The readings and the majority over 100 training sets are those of the criterion and are assumed.','The outcome rests on readings other than the one adopted for the accuracy claims, under which neither method passes half.'],assumed=True),
o('fig11-kviq-no-correlation','blocked','The KVIQ-10 scores are not in the dataset, and neither the paper nor the linked repositories give them. The accuracies they would be compared with are in the notebook.',blocked_by='data_missing'),
o('cost-10-to-20-percent','blocked','The paper gives no prices or price sources and does not name the clinical-grade device it compares with. Recordings cannot test the claim.',blocked_by='data_missing'),
o('unstable-communication','blocked','An account of the experimenters\' experience, with no log or count. The recordings show only the run of 30 trials tested in mcat-trial-counts. The criterion sets no outcome.',blocked_by='data_missing'),
]
def f(kind,st,**k): return {'kind':kind,**{a:b for a,b in k.items() if a!='tag'},**({'notebook':NB,'output':k['tag']} if 'tag' in k else {}),'statement':st}
find=[
f('data_missing','The KVIQ-10 scores, the EMG recordings and the recordings of the two subjects the paper excluded are not in the dataset. The README mentions the EMG and not where it is. The correlation of Figure 11 cannot be tested, and the exclusion of one subject for EMG activity can be tested only in part, from the EMG in the GitHub repository the paper links.',severity='major',tag='finding-no-kviq-no-emg'),
f('other','All five runs of sub-09 and sub-10, and run 0 of sub-03, hold a narrow line at 31.25 Hz, a quarter of the sampling rate, of 17 to 37 uV RMS, larger than the whole 1 to 30 Hz signal in most of them. It is inside the 1 to 40 Hz band the paper keeps, and neither the files nor the paper mention it. Removing it changes the average accuracies by at most 0.51 points.',about='data',severity='minor',tag='finding-line-at-31hz'),
f('other','The run with 30 trials is run 3 of sub-02. The paper says that RUN4 of Subject 1 is the short one. The run 3 file of this subject is also the small one in the GitHub repository.',about='data',severity='minor',tag='finding-short-run'),
f('metadata_insufficient','There are no events.tsv files. The cues are annotations in the EDF files, named OVTK_GDF_Right (imagery) and OVTK_GDF_Tongue (rest), which only task-MIvsRest_events.json and the demo notebook explain. The EDF files give no unit, and the EEG sidecars give SoftwareFilters as n/a, though the README states a 0.5 to 45 Hz filter at acquisition.',severity='minor',tag='finding-events-and-filters'),
f('metadata_error','The start dates in the headers of all 50 EDF files are 3 November 2021, in the order of the subjects, after the paper was published in 2020. They are not the dates of the recordings.',severity='minor',tag='finding-start-times'),
f('methods_unavailable','Questions for the authors on the accuracies of Figure 9. Were the CSP filters learned within the training folds or on all trials? Were the features variances or their logarithms? Were the bands filtered before or after cutting the windows, and in which direction? Which l1 and l2 penalties and which a-priori discriminative information did GSDA use? How were the folds formed? The paper says only "10 x 10-fold cross-validation" and "the variance of a small number of pairs of spatial patterns". Over the readings PTFBCSP gives 72.84 to 80.34% with all learning in the training folds, and 91.6 to 97.0% with the filters learned on all trials, against the printed 83.80%.'),
f('methods_unavailable','Questions for the authors on Figures 7, 8 and 10 and the noisy signals. How was the ratio of 50 Hz noise to EEG measured? Which subject and segments does Figure 8 show? How was the most significant feature of Figure 10 chosen, and from which trial or training set? Which signals were compared for the statement that clean and noisy ones made no difference, and by what test?'),
f('paper_inconsistency','The paper counts 12 subjects and loses two, one for EMG activity and one for a bad wire. The repository it links has identifiers up to S13 and dismisses three, S13 for EMG activity and S01 and S11 for problems at acquisition. Both keep the same 10.'),
f('code_mismatch','The epochs the authors released (Database-MIOpenBCI) are described as filtered 1 to 40 Hz. They equal the signal as recorded in the dataset (median correlation 1.0 at C3 in every subject, against 0.13 to 0.95 with the filtered signal).',notebook=NB,output='finding-released-epochs-unfiltered'),
]
rec={'schema_version':3,'id':'peterson-2020-01','datasets':[{'archive':'openneuro','id':'ds003810','version':'2.0.2','doi':'10.18112/openneuro.ds003810.v2.0.2','relation':'primary'}],
'paper':'doi:10.1016/j.heliyon.2020.e03425','date':'2026-12-26','entry':'peterson-2020',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},
 'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/51927539967'}},
'inputs':[{'what':'EMG recordings of 11 subjects (folder "EMG Data", RUN0 to RUN4) and the EMG and EEG processing code.','source':'https://github.com/vpeterson/MI-OpenBCI at commit 57b4c04fd9f3d02bac85380cd86ddbad74973000'},
{'what':'The 4-s epochs and labels the authors released, used only to check the trials, labels and subject order of the dataset.','source':'https://github.com/NiCALab-IMAL/Database-MIOpenBCI at commit d3367b617bbc5b15aba87d8e9ac1d61397c59cfe'},
{'what':"The first author's GSDA code, ported to Python, for the settings and the algorithm behind PFBCSP and PTFBCSP.",'source':'https://github.com/vpeterson/gsda at commit ff7c693298c6fa6d40e13fe126e57e0cf6924fc9'}],
'outcomes':out,'findings':find}
s=yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=100).replace("date: '2026-12-26'","date: 2026-12-26")
open('attempts/peterson-2020-01.yaml','w').write(s)
assert '—' not in s and 'rather' not in s
PY
$TMPDIR/dev/bin/python -c 1; python3 $TMPDIR/rec.py
OUT=$PWD/entries/peterson-2020/reproduce_peterson_2020.ipynb $TMPDIR/dev/bin/python $TMPDIR/build.py
grep -nE "—|[^a-z]rather[^a-z]" entries/peterson-2020/*.{md,py,ipynb,yaml}; python tools/entry.py check entries/peterson-2020
cp $TMPDIR/final.txt $TMPDIR/prev.txt; time python tools/entry.py run entries/peterson-2020 2>&1 | tail -2
python3 $TMPDIR/show.py 0 70 > $TMPDIR/final.txt; diff <(sed -E 's/[0-9]+ s$//;s/in [0-9]+ s.*//' $TMPDIR/prev.txt) <(sed -E 's/[0-9]+ s$//;s/in [0-9]+ s.*//' $TMPDIR/final.txt) && echo same numbers
python tools/entry.py handover entries/peterson-2020; ls executed/peterson-2020/handover; date -u; git status --short
```

```
0 error(s)
Installed kernelspec registry-peterson-2020 in executed/peterson-2020/.venv/share/jupyter/kernels/registry-peterson-2020
pass  reproduce_peterson_2020.ipynb  (785 s)

real	13m10.509s
user	47m10.300s
sys	0m16.091s
same numbers
wrote executed/peterson-2020/handover
mibci.py
peterson-2020.yaml
reproduce_peterson_2020.ipynb
Sat Dec 26 11:06:16 UTC 2026
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
[... 6 more lines not kept]
```

**Agent**

The final run passed with identical numbers. Last check is a look at the two figures.

**Agent calls Bash**

```bash
cd  python3 -c "
import nbformat,base64,os
n=0
for c in nbformat.read('executed/peterson-2020/reproduce_peterson_2020.ipynb',4).cells:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): open(os.environ['TMPDIR']+f'/fig{n}.png','wb').write(base64.b64decode(o.data['image/png']));n+=1
print(n)"; echo $TMPDIR; rm -rf entries/peterson-2020/__pycache__; ls entries/peterson-2020
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig0.png"
}
```

```
2
/tmp/claude-1001
README.md
entry.yaml
mibci.py
reproduce_peterson_2020.ipynb
requirements.in
requirements.lock.txt
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent**

The attempt on Peterson et al. 2020 is finished. Of 16 claims, 6 were reproduced, 1 partially reproduced, 4 not reproduced and 5 blocked. The entry passes its checks, runs from a clean environment, and the handover package is built. Nothing was committed, and I didn't verify my own work.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| mcat-trial-counts | reproduced | 150 and 160 trials; 56.67% and 56.25% |
| emg-one-subject-excluded | blocked, metadata insufficient | kept subjects 0% contaminated; S13 at 36 to 56%, depending on unpublished cue times |
| fig7-filter-removes-50hz | reproduced, assumed | holds in 50 of 50 runs under reading (b), 28 of 50 under (a) |
| fig7-50hz-noise-2-to-4-times | reproduced, assumed | runs of at least 4 subjects in range |
| fig8-csp-variance-separation | reproduced narrowly, assumed | 6 of 10 subjects; 5 of 10 under the adopted reading |
| fig9-csp-accuracy | not reproduced, assumed, seed-sensitive | 75.59% against 73.15 ± 2.12, so higher than the paper |
| fig9-pfbcsp-accuracy | reproduced, assumed | 75.65% against 77.21 ± 1.82 |
| fig9-ptfbcsp-accuracy | not reproduced, assumed | 74.07% (72.84 to 80.34 over 32 readings) against 83.80 ± 3.08 |
| fig9-time-frequency-improves | not reproduced, assumed | PTFBCSP is 1.52 points below CSP; it is above CSP in 13 of 32 readings |
| fig9-subject9-below-mcat | not reproduced, seed-sensitive | 57.50 to 60.94%, threshold 56.25% |
| comparable-to-clinical-grade | blocked, data missing | no public copy of the clinical recordings found |
| noisy-signals-same-accuracy | reproduced, assumed | differences of -0.36, -0.07 and +0.14 points |
| fig10-maps-contralateral-motor | partially reproduced, assumed | PFBCSP up to 70 of 100 training sets (25 under the adopted reading), CSP at most 30 |
| fig11-kviq-no-correlation | blocked, data missing | KVIQ-10 scores not public |
| cost-10-to-20-percent | blocked, data missing | no prices given |
| unstable-communication | blocked, data missing | no log or count |

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Missing data (major):** the KVIQ-10 scores, the EMG and the two excluded subjects are not in it.
- **Undocumented 31.25 Hz line (minor):** it is in every run of sub-09 and sub-10, and in sub-03 run 0. It lies inside the analysed band, but removing it moves average accuracies by at most 0.51 points.
- **Short run (minor):** the 30-trial run is run 3 of sub-02, not RUN4 as the paper says.
- **Metadata (minor):** there are no `events.tsv` files or EDF units, the acquisition filter is listed as "n/a", and the header dates are all 3 November 2021.

**Problems outside the dataset**
- The epochs the authors released elsewhere as "filtered 1 to 40 Hz" are the unfiltered signal.
- The paper and its linked repository count the excluded subjects differently.

**Assumptions:** the adopted reading cuts each window and then filters it forward and backward. It uses variance features, the example settings from the first author's GSDA code, and stratified folds. The other readings were run too.

**Questions for the paper's authors**
- Were the CSP filters learned inside the training folds? Learning them on all trials gives PTFBCSP 91.6 to 97.0%, so this matters a lot.
- Were features variances or logarithms, what was the filtering order, which GSDA penalties were used, and how were folds formed?
- How were the 50 Hz ratio, the Figure 8 example, the "most significant feature" of Figure 10 and the clean-against-noisy comparison defined?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Reproduced under a non-adopted reading.** Some criteria accept any one reading, while step 1.6 adopts a single one. I followed the criterion and noted where the adopted reading disagrees (Figures 8 and 10).
2. **Seed sensitivity over many readings.** The protocol does not say how it applies. I applied the whole criterion under each seed.
3. **Blocked `elsewhere` claim with a partial analysis.** I blocked the EMG claim as `metadata_insufficient` and kept its results in the notebook.
4. **Claims recordings cannot test (cost, communication).** No blocking reason fits well. I used `data_missing`.
5. **Outside data used only as a check.** The rules cover outside data for claims only. I listed the authors' released epochs under `inputs` and based no outcome on them.
6. **Seeds for data checks.** None is defined. I used the same formula with the name `sanity`.
7. **`assumed` on a not-reproduced outcome.** Its use is unclear when every reading fails. I set it where the recorded value comes from the adopted reading.
8. **Wording edits force a full re-run.** Changing only markdown invalidates the previous run, which cost 13 minutes here.

## 4. Runtime and failures

- **Runtime:** the final notebook takes 13 minutes, over the ten-minute aim but under the limit. Most of that is PTFBCSP under 32 readings and five seeds. The session ran from 09:33 to 11:06 UTC.
- **First full run:** it took 27 minutes because of linear-algebra thread oversubscription, now fixed.
- **Second full run:** it failed on a string error in one cell, also fixed. The last two runs gave identical numbers.
- **Not obtained:** the paper's reference 26, which describes the PTFBCSP settings. The repository page returned no readable copy.

## End of run

59 turns, 93 minutes, $6.07 at API prices, result: success.
