# fuentes-guerra-2026 · author · run 52579832939

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls claims entries attempts paper docs docs/archives | head -80; cat docs/protocol.md
```

```
<persisted-output>
Output too large (50.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32a52a25-4e51-427e-94ac-974e2f416f85/tool-results/bearyo70o.txt

Preview (first 2KB):
Tue Dec 29 18:24:25 UTC 2026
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
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fuentes-guerra-2026.yaml; wc paper/* -c; nproc; free -g
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/fuentes-guerra-2026.yaml"
}
```

```
1	# Claims for Fuentes-Guerra Toral et al. (2026), "Exogenously Driven Neural Reactivation of Spatially
2	# Matching Visual Working-Memory Contents", eNeuro, doi:10.1523/eneuro.0076-26.2026.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
6	#
7	# Text read: the full text served by PubMed Central (PMC13075773, open access JATS), with its
8	# Methods, legends and Table 1. No PDF was supplied, so Figures 1 to 4 were read through their
9	# legends only. The paper's "Supplementary Materials" are one figure in its OSF project (animacy
10	# decoding run separately for left and right cue trials), read there.
11	#
12	# Code read: the OSF project the paper links (osf.io/e3gxj, view-only link in the paper; it has no
13	# commits, files dated 2025-12-11 to 2026-03-04), read 2026-12-29. Files named in the criteria, with
14	# the start of their SHA-256:
15	#   get_1_prd_eeg_cutOutAndPreprocess_adapted.m (6fb53357a0f5) and its probe twin get_1_1 (3a3cf90a64bb)
16	#   get_2_prs_eeg_ica_adapted.m (01a448e08e46)
17	#   get_3_prs_eeg_usableTrialsEEG_adapted.m (2158e716dfd3) and its probe twin get_3_1 (2ed70003be68)
18	#   get_6_cr_decoding_animatevsinanimate_adapted.m (0e97287a11bf), GA_6_cr_decoding (7f3d1ff28e1e)
19	#   get_6_cr_topography_decoding (9ac2771c7726), GA_6_cr_topography_decoding (fd01d23d672a)
20	#   get_prs_eeg_ERP_adapted.m (65b9b1d34365), GA_prs_eeg_ERP_adapted.m (c7497cda33db)
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc -c paper/* README.md docs/design.md docs/archives/openneuro.md; ls entries/fouke-2025; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-eneuro.0076-26.2026.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md | cut -c1-1500
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32a52a25-4e51-427e-94ac-974e2f416f85/tool-results/bydr8ohph.txt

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

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; cat ../../attempts/fouke-2025-01.yaml; ls ../../papers/datasets | grep fuentes; cat ../../papers/datasets/fuentes*; cat ../../questions/fuentes* ../../papers/author-notes/fuentes*; ls ../../schemas ../../tools; which uv Rscript octave docker
```

```
Exit code 1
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
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat omr.py | head -80; python3 - <<'E'
import json
nb=json.load(open('reproduce_fouke_2025.ipynb'))
print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for c in nb['cells']: print('-----',c['cell_type'],c.get('id'),c['metadata']); print(''.join(c['source'])[:900])
E
```

```
<persisted-output>
Output too large (45KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32a52a25-4e51-427e-94ac-974e2f416f85/tool-results/by3vz76ja.txt

Preview (first 2KB):
"""Loading and measures for the freely swimming optomotor data of dandiset 001453.

Fouke, He, Loring & Naumann (2025), Current Biology, doi:10.1016/j.cub.2025.04.027.

Each NWB file holds one fish: x and y position (pixels), heading (`f0_theta`, radians), its
change per frame (`f0_vtheta`; the file says radians/s, the data show radians per frame),
velocity estimates, and per frame the stimulus code and trial number (`stim_index`). Files are
streamed from the archive at the pinned version; nothing is written to disk.

Where the parameters come from:

- Trial processing follows the paper's analysis notebook, Fig1-S1.ipynb, in
  https://gitlab.oit.duke.edu/ean26/danionella_omr_neuralcircuits2025 at commit
  33a5c297ff4ab6ff49f6bdd96139e9fdd867025c (the Methods give none of these): Savitzky-Golay
  smoothing of positions (21 frames, order 2); rejection of trials whose absolute cumulative
  heading change exceeds 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; cat docs/archives/openneuro.md; ls papers/datasets | grep fuentes; cat papers/datasets/fuentes*; ls questions papers/author-notes | grep fuentes; ls schemas tools; which uv Rscript octave docker; python3 --version
```

```
Tue Dec 29 18:24:37 UTC 2026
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
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=$(ls -t /home/runner/.claude/projects/*/*/tool-results/by3vz76ja.txt); grep -n -- '-----' $f | head -60; python3 -c "
s=open('$f').read(); i=s.find('----- '); print(s[i-200:i+9000])"
```

```
82:----- markdown 55a2264c {}
98:----- code c21bb632 {}
121:----- markdown a433eb10 {}
125:----- code e90344d4 {'tags': ['sanity']}
139:----- markdown 3709b11b {}
146:----- code afc98431 {'tags': ['sanity']}
163:----- markdown 0d7b6741 {}
175:----- code b8b59b58 {'tags': ['sanity']}
192:----- markdown c505b783 {}
198:----- code aec3d461 {'tags': ['sanity']}
214:----- markdown a575e88b {}
224:----- code 5edd4c1d {'tags': ['sanity']}
243:----- markdown 9cc406d7 {}
255:----- code 63c61302 {'tags': ['sanity']}
282:----- markdown a25b5479 {}
292:----- markdown 6b925250 {}
297:----- code 8e49b14b {}
310:----- markdown trialsmd {}
320:----- markdown a9645dd2 {}
329:----- code 19ddc92a {'tags': ['claim:stimulus-code-link']}
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
q='{snapshot(datasetId:"ds007180",tag:"1.0.0"){description{Name DatasetDOI} files(recursive:true){filename size annexed id urls}}}'
r=urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'content-type':'application/json','User-Agent':'python'})
d=json.load(urllib.request.urlopen(r))
json.dump(d,open('/tmp/claude/files.json','w')) if False else None
s=d['data']['snapshot'];print(s['description'],len(s['files']))
import os
json.dump(s['files'],open(os.environ['TMPDIR']+'/files.json','w'))
for f in s['files'][:45]: print(f['filename'],f['size'],f['urls'][:1])
import collections
print(collections.Counter(f['filename'].split('_',1)[-1] for f in s['files']))
E
python3 $TMPDIR/ls.py
```

```
{'Name': 'Exo-EEG Experiment', 'DatasetDOI': 'doi:10.18112/openneuro.ds007180.v1.0.0'} 207
CHANGES 34 ['https://s3.amazonaws.com/openneuro.org/ds007180/CHANGES?versionId=INiJZWc0x1mqEHZD717D1QunaN25Zh7Q']
README 108 ['https://s3.amazonaws.com/openneuro.org/ds007180/README?versionId=Uy8ldcqCWOYUC0t8aYYTnqyiHdhL1P4K']
dataset_description.json 1714 ['https://s3.amazonaws.com/openneuro.org/ds007180/dataset_description.json?versionId=GPjc2tK6VkuyBvexBNlRN_eFTQuhHrJ.']
.gitattributes 615 ['https://s3.amazonaws.com/openneuro.org/ds007180/.gitattributes?versionId=rcH_t1A81yCjvcI7jLpU59LrymZ96XFG']
participants.json 286 ['https://s3.amazonaws.com/openneuro.org/ds007180/participants.json?versionId=2kZDtnEwGix_QLgqxvmQfBB0Pjkh0xpV']
participants.tsv 417 ['https://s3.amazonaws.com/openneuro.org/ds007180/participants.tsv?versionId=90_KOa1lRlWV_.y0dgGZvK3I5SxADoNF']
sub-35/sub-35_scans.tsv 45 ['https://s3.amazonaws.com/openneuro.org/ds007180/sub-35/sub-35_scans.tsv?versionId=K5KrMahWTDh6oVyVnZafmpn7AO5.Nzn0']
sub-35/eeg/sub-35_task-exo_run-01_channels.tsv 953 ['https://s3.amazonaws.com/openneuro.org/ds007180/sub-35/eeg/sub-35_task-exo_run-01_channels.tsv?versionId=NxcSHg0YClJBthB1G.gZS0hTQsacQYWJ']
sub-35/eeg/sub-35_task-exo_run-01_eeg.eeg 611679600 ['https://s3.amazonaws.com/openneuro.org/ds007180/sub-35/eeg/sub-35_task-exo_run-01_eeg.eeg?versionId=YD9uvcSSxUJyx.xBo.3RBycLJoNC9v7U']
sub-35/eeg/sub-35_task-exo_run-01_eeg.json 1104 ['https://s3.amazonaws.com/openneuro.org/ds007180/sub-35/eeg/sub-35_task-exo_run-01_eeg.json?versionId=CP13GSrsruby4SMF4ZBbwBVaJ7RoSAV6']
sub-35/eeg/sub-35_task-exo_run-01_eeg.vhdr 1124 ['https://s3.amazonaws.com/openneuro.org/ds007180/sub-35/eeg/sub-35_task-exo_run-01_eeg.vhdr?versionId=GR4xQ_h0gR1QOrzQlLCxdeOypM0Rb_8d']
sub-35/eeg/sub-35_task-exo_run-01_eeg.vmrk 77956 ['https://s3.amazonaws.com/openneuro.org/ds007180/sub-35/eeg/sub-35_task-exo_run-01_eeg.vmrk?versionId=eWGL_l1X5_iNbM771zPO4qOO4WG2SFRl']
sub-35/eeg/sub-35_task-exo_run-01_events.json 33
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/meta.py <<'E'
import json,os,urllib.request,io
import pandas as pd
F={f['filename']:f for f in json.load(open(os.environ['TMPDIR']+'/files.json'))}
def g(n): return urllib.request.urlopen(F[n]['urls'][0]).read().decode('utf-8','replace')
for n in ['CHANGES','README','dataset_description.json','participants.json','participants.tsv','sub-35/sub-35_scans.tsv']: print('##',n);print(g(n))
b='sub-35/eeg/sub-35_task-exo_run-01_'
for s in ['channels.tsv','eeg.json','eeg.vhdr','events.json']: print('##',s);print(g(b+s))
print(g(b+'eeg.vmrk')[:1200])
for s in range(1,36):
    n=f'sub-{s:02d}/eeg/sub-{s:02d}_task-exo_run-01_'
    if n+'events.tsv' in F:
        e=pd.read_csv(io.StringIO(g(n+'events.tsv')),sep='\t')
        if s in(1,35): print(e.head(25)); print(e.iloc[:,-1].value_counts().to_string() if 0 else {c:e[c].nunique() for c in e})
        print(s,len(e),F[n+'eeg.eeg']['size']/63/4/500/60, F[n+'channels.tsv']['id'][:10])
print(e['value'].value_counts().to_string() if 'value' in e else '')
E
python3 -c "import pandas" 2>/dev/null || true; uv run --with pandas python $TMPDIR/meta.py
```

**Agent calls Bash**

```bash
curl -s "https://api.osf.io/v2/nodes/e3gxj/files/osfstorage/?view_only=ad6c91039e5f40bc9bebd8d998a27812" | head -c 3000
```

```
Downloading numpy (15.6MiB)
Downloading pandas (11.4MiB)
 Downloaded pandas
 Downloaded numpy
Installed 4 packages in 13ms
## CHANGES
1.0.0 2026-01-07
  - Errors fixed

## README
Exo-EEG Experiment

Participants: see participants.tsv
Task: exo (see *_eeg.json)
Contact: [removed: an e-mail address]

## dataset_description.json
{
    "Authors": [
        "Águeda Fuentes-Guerra",
[... 318 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

The dataset has no behaviour and no image or animacy labels, only triggers. Both are in the paper's OSF project, so I'm checking that next.

**Agent calls Bash**

```bash
ls docs/archives; sed -n 1,60p docs/archives/osf.md; cat > $TMPDIR/osf.py <<'E'
import json,urllib.request,os,hashlib
V='view_only=ad6c91039e5f40bc9bebd8d998a27812'
out=[]
def walk(u):
    while u:
        d=json.load(urllib.request.urlopen(u))
        for f in d['data']:
            a=f['attributes']
            if a['kind']=='folder': walk(f['relationships']['files']['links']['related']['href'].split('?')[0]+'?'+V)
            else: out.append((a['materialized_path'],a['size'],a['path'],a['current_version'],a['extra']['hashes'].get('sha256'),a['date_modified'][:10]))
        u=d['links'].get('next')
        if u and V not in u: u+='&'+V
walk('https://api.osf.io/v2/nodes/e3gxj/files/osfstorage/?'+V)
D=os.environ['TMPDIR']+'/osf'; os.makedirs(D,exist_ok=True)
for o in out:
    print(o)
    if o[0].rsplit('.')[-1] in('m','R','py','txt') or o[0].endswith('behavioral_data.zip'):
        b=urllib.request.urlopen('https://files.osf.io/v1/resources/e3gxj/providers/osfstorage'+o[2]+'?'+V).read()
        open(D+'/'+os.path.basename(o[0]),'wb').write(b); print('   ',hashlib.sha256(b).hexdigest()[:12])
E
python3 $TMPDIR/osf.py; python3 -c "
import zipfile,os
z=zipfile.ZipFile(os.environ['TMPDIR']+'/osf/behavioral_data.zip')
n=z.namelist();print(len(n),n[:12],n[-12:])
x=[k for k in n if k.endswith('.csv') and 'MACOSX' not in k]
print(z.read(x[0])[:1500].decode()) if x else None"
```

```
crcns.md
dandi.md
dryad.md
ebrains.md
figshare.md
openneuro.md
osf.md
physionet.md
sparc.md
zenodo.md
# OSF

- **Datasets.** A public project, component or registration on OSF
  (`osf.io`), the Open Science Framework of the Center for Open Science, named
  by its GUID: `https://osf.io/qpc2d/` is `OSF:qpc2d`, in folders `osf-qpc2d`.
  GUIDs are five characters and ignore case. A project's DOI, when its owners
  have had one minted, is `10.17605/OSF.IO/<GUID>`; a registration always has
  one. Most public OSF projects hold study materials, preregistrations or
  course pages rather than data, so the registry's list, `targets/osf.json`,
  is built from chosen GUIDs by `tools/build_osf_targets.py`, which reads each
[... 111 more lines not kept]
```

**Agent**

The behaviour and image numbers are all public on OSF. Next I'm reading the paper's scripts.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; sed -n 1,400p get_1_prd_eeg_cutOutAndPreprocess_adapted.m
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
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat get_2*.m get_3_prs*.m; diff get_1_prd*.m get_1_1*.m; diff get_3_prs*.m get_3_1*.m
```

```
% This script was adapted in JAN'25 by Águeda Fuentes-Guerra Toral ([removed: an e-mail address])
% from a preexisting script by Freek van Ede ([removed: an e-mail address]) to analyze exo_EEG experiment.

% Clean workspace and console
clc;
clear;
close all;

%% --- Configuration & Path Setup (User Must Edit) ---
% Set the base data path. THIS PATH MUST BE EDITED BY THE USER
% to point to the root directory containing the 'eeg_data' structure.
basedatapath = 'PATH/TO/YOUR/EXPERIMENT/ROOT'; 

% Relative paths to be used within the script
eeg_processed_data_rel_path = 'PATH/TO/YOUR/EXPERIMENT/ROOT/processed_data';
eeg_ica_save_rel_path = 'PATH/TO/YOUR/EXPERIMENT/ROOT/saved_data_EEG';


% FieldTrip directory. THIS PATH MUST BE EDITED BY THE USER
% to point to their installation of the FieldTrip toolbox.
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat get_6_cr_decoding*.m GA_6_cr_decoding*.m
```

```
%% EEG Decoding Analysis: Animate vs. Inanimate (Posterior Electrodes)
% This script is a cleaned and anonymized version for sharing purposes, based on the original script (used for the analyses) adapted in April 2025 by Águeda Fuentes-Guerra Toral ([removed: an e-mail address]) from a preexisting script by Freek van Ede.
% Purpose: Performs leave-one-out decoding using Mahalanobis distance 
% specifically on posterior channels to identify object category processing.

clc;
clear;
close all;

%% 1. CONFIGURATION & PATHS
% -------------------------------------------------------------------------
% Replace these paths with your local directories
data_root       = './data'; 
fieldtrip_path  = './fieldtrip-20201229';
brewer_path     = './DrosteEffect-BrewerMap-3.2.5.0';

addpath(fieldtrip_path);
addpath(brewer_path);
ft_defaults;

[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat get_6_cr_topo*.m GA_6_cr_topo*.m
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

[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat get_prs_eeg_ERP*.m GA_prs*.m hddm*.py; grep -n -i 'glmer\|Anova\|subset\|filter\|BIC\|contr' Experiment*.R | cut -c1-220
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
[... 544 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/osf; sed -n 400,460p get_1_prd*.m; sed -n 23,175p Experiment*.R; sed -n 425,455p Experiment*.R; sed -n 480,565p Experiment*.R;  sed -n 840,900p Experiment*.R
```

```
Tue Dec 29 18:26:49 UTC 2026
    end
    if ismember(pp, ['exo_eeg31']) % noisy channel TP8
        badchan = ismember(data.label, 'TP8');
        replacechans =  ismember(data.label, {'CP6','P8'});
        for trl = 1:size(data.trial,2)
            data.trial{trl}(badchan,:) = mean(data.trial{trl}(replacechans,:));
        end      
    end
    if ismember(pp, ['exo_eeg31']) % noisy channel PZ
        badchan = ismember(data.label, 'Pz');
        replacechans =  ismember(data.label, {'CPz','P1'});
        for trl = 1:size(data.trial,2)
            data.trial{trl}(badchan,:) = mean(data.trial{trl}(replacechans,:));
        end      
    end
    if ismember(pp, ['exo_eeg32']) % noisy channel Oz
        badchan = ismember(data.label, 'Oz');
        replacechans =  ismember(data.label, {'O1','O2'});
        for trl = 1:size(data.trial,2)
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s,indent=0)[:14000])
c=json.load(open('schemas/claims.schema.json')); print(json.dumps(c,indent=0)[:7000])
E
```

```
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "One attempt at reproducing the claims of a target",
"description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
"type": "object",
"additionalProperties": false,
"required": [
"schema_version",
"id",
"datasets",
"paper",
"date",
"provenance",
"outcomes"
],
"properties": {
"schema_version": {
"const": 3
},
"id": {
[... 919 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^def \|python\b.*3\.\|timeout\|threads\|OMP" tools/entry.py | head -80; cat > $TMPDIR/spd.py <<'E'
import json,os,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
F={f['filename']:f for f in json.load(open(os.environ['TMPDIR']+'/files.json'))}
u=F['sub-35/eeg/sub-35_task-exo_run-01_eeg.eeg']['urls'][0]
def get(i,n=16<<20): 
    r=urllib.request.Request(u,headers={'Range':f'bytes={i*n}-{(i+1)*n-1}'}); return len(urllib.request.urlopen(r).read())
for w in (4,16):
    t=time.time()
    with ThreadPoolExecutor(w) as e: b=sum(e.map(get,range(24)))
    print(w,b/1e6/(time.time()-t),'MB/s')
E
python3 $TMPDIR/spd.py
```

```
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
521:def set_python(entry_dir: Path, version: str) -> None:
535:def lock(entry_dir: Path, version: str | None = None) -> int:
546:def tagged_outputs(notebook: Path) -> dict[str, str]:
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 175,534p tools/entry.py; cat entries/fouke-2025/requirements.lock.txt | head -5; grep -rh "^python" entries/*/entry.yaml | sort | uniq -c
```

```
def code_of(notebook_path: Path) -> str:
    nb = nbformat.read(notebook_path, as_version=4)
    return "\n".join(c.source for c in nb.cells if c.cell_type == "code")


# --- check --------------------------------------------------------------------

def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q --python 3.13 venv 2>&1; time uv pip install -q --python venv/bin/python numpy scipy pandas numba matplotlib python-picard statsmodels mne threadpoolctl 2>&1 | tail -5; venv/bin/python -c "import numba,picard,mne;print(numba.__version__)"; (uv pip download 2>/dev/null; uv pip install --python venv/bin/python --dry-run hddm 2>&1 | tail -15)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/beh.py <<'E'
import zipfile,os,io,pandas as pd,numpy as np
z=zipfile.ZipFile(os.environ['TMPDIR']+'/osf/behavioral_data.zip')
fs=[n for n in z.namelist() if n.endswith('.csv') and 'MACOSX' not in n]
D=[]
for n in fs:
    d=pd.read_csv(io.BytesIO(z.read(n))); 
    s,r=n.split('/')[-1].split('_')[:2]; d['fs']=int(s[7:]); d['fr']=int(r[3:]); D.append(d)
d=pd.concat(D).sort_values(['fs','fr','trial'],kind='stable')
print(d.columns.tolist()); print(d.dtypes)
print((d.subject!=d.fs).sum(),(d.run!=d.fr).sum())
print(d.groupby('fs').size().to_dict()); print(d.groupby(['fr','catch','cueing'],dropna=False).size())
print(d.responseAcc.value_counts(dropna=False)); print(d.response_RT.isna().sum(), (d.response_RT>=1.2).sum(), d.response_RT.describe())
print('acc when RT>=1.2 or nan', d[(d.response_RT.isna())|(d.response_RT>=1.2)].responseAcc.value_counts())
keep=[1,4,5,6,7,8,10,12,13,14,17,20,21,22,23,24,26,27,28,30,31,32,33,34,35]
a=d[d.catch==0].groupby('fs').responseAcc.mean(); c=d[d.catch==1].groupby('fs').responseAcc.mean()
print(pd.DataFrame({'reg':a,'catch':c}).round(3).T.to_string())
k=d[d.fs.isin(keep)&(d.catch==0)&(d.cueing<2)].copy(); k['rt']=k.response_RT*1000
print(len(k)); R=k[k.responseAcc==1]; print('n correct',len(R))
for nm,q in (('all',R),('trim',R[(R.rt>=200)&(R.rt<=1200)])):
    m=q.groupby(['fs','cueing']).rt.mean().unstack(); e=m[0]-m[1]; print(nm,len(q),m.mean().values,m.std().values,e.mean(),e.sem())
m=k.groupby(['fs','cueing']).responseAcc.mean().unstack(); e=m[0]-m[1]; print(m.mean().values,m.std().values,e.mean(),e.sem())
print(k.groupby('fs').agg(age=('age','first'),g=('gender','first')).T.to_string())
print('trial range',k.groupby('fr').trial.agg(['min','max','nunique']))
print(R.rt.min(),R.rt.max(), (R.rt<200).sum())
E
$TMPDIR/venv/bin/python $TMPDIR/beh.py
```

```
real	0m2.464s
user	0m1.558s
sys	0m1.492s
0.68.1
           File "/home/runner/.cache/uv/builds-v0/.tmpx012HK/lib/python3.13/site-packages/setuptools/build_meta.py", line 520, in run_setup
             super().run_setup(setup_script=setup_script)
             ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
           File "/home/runner/.cache/uv/builds-v0/.tmpx012HK/lib/python3.13/site-packages/setuptools/build_meta.py", line 317, in run_setup
             exec(code, locals())  # noqa: S102 # exec is intentional here
             ~~~~^^^^^^^^^^^^^^^^
           File "<string>", line 5, in <module>
         ModuleNotFoundError: No module named 'numpy'

hint: This error likely indicates that `hddm@1.0.1` depends on `numpy`, but doesn't declare it as a build dependency. If `hddm` is a first-party package, consider adding `numpy` to its `build-system.requires`. Otherwise, either add it to your `pyproject.toml` under:

[tool.uv.extra-build-dependencies]
hddm = ["numpy"]

or `uv pip install numpy` into the environment and re-run with `--no-build-isolation`.
Shell cwd was reset to
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/beh.py", line 7, in <module>
    s,r=n.split('/')[-1].split('_')[:2]; d['fs']=int(s[7:]); d['fr']=int(r[3:]); D.append(d)
                                                                     ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: 'ctice.csv'
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i "s/and 'MACOSX' not in n\]/and 'MACOSX' not in n and '_Run' in n]/" beh.py; venv/bin/python - <<'E'
import zipfile,os
z=zipfile.ZipFile(os.environ['TMPDIR']+'/osf/behavioral_data.zip')
print([n for n in z.namelist() if 'MACOSX' not in n and '_Run' not in n])
E
venv/bin/python beh.py
```

```
Exit code 1
['behavioral_data/', 'behavioral_data/Subject32_practice.csv', 'behavioral_data/Subject35_practice.csv', 'behavioral_data/Subject34_practice.csv', 'behavioral_data/Subject33_practice.csv', 'behavioral_data/Subject31_practice.csv']
Traceback (most recent call last):
  File "/tmp/claude-1001/beh.py", line 6, in <module>
    d=pd.read_csv(io.BytesIO(z.read(n)));
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/io/parsers/readers.py", line 1876, in read_csv
    return _read(filepath_or_buffer, kwds)
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/io/parsers/readers.py", line 431, in _read
    return parser.read(nrows)
           ~~~~~~~~~~~^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/io/parsers/readers.py", line 3071, in read
    ) = self._engine.read(  # type: ignore[attr-defined]
        ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        nrows
        ^^^^^
    )
    ^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/io/parsers/c_parser_wrapper.py", line 297, in read
    chunks = self._reader.read_low_memory(nrows)
  File "pandas/_libs/parsers.pyx", line 1041, in pandas._libs.parsers.TextReader.read_low_memory
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for v in 3.8 3.9 3.13; do echo "== $v"; uv pip compile --python-version $v --only-binary :all: - <<< "hddm" 2>&1 | tail -4; echo "pymc<3" | uv pip compile --python-version $v --only-binary :all: - 2>&1 | tail -4; done; uv pip install --python venv/bin/python hddm 2>&1 | head -5; uv pip download x 2>/dev/null; curl -s https://pypi.org/pypi/hddm/json | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['info']['version'],[(k,[f['filename'] for f in v]) for k,v in list(d['releases'].items())[-3:]])"; curl -s https://pypi.org/pypi/pymc/2.3.8/json | python3 -c "
import json,sys;d=json.load(sys.stdin);print([f['filename'] for f in d['urls']])"
```

Result: the fetched text is not kept.

**Agent**

HDDM and PyMC 2 have no wheels, so I'll write the same model with their priors and likelihood. I'm reading their source to match it.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i "s/pd.read_csv(io.BytesIO(z.read(n)))/pd.read_csv(io.BytesIO(z.read(n)),encoding='latin-1')/" beh.py; venv/bin/python beh.py; python3 - <<'E'
import zipfile,os
z=zipfile.ZipFile(os.environ['TMPDIR']+'/osf/behavioral_data.zip')
for n in z.namelist():
    if 'MACOSX' in n or '_Run' not in n: continue
    b=z.read(n)
    try: b.decode()
    except UnicodeDecodeError as e: print(n,b[e.start-60:e.start+30])
E
```

```
['subject', 'age', 'gender', 'run', 'trial', 'cueing', 'color', 'catch', 'cueing_location', 'leftRight', 'image_left', 'image_right', 'target', 'respcorr', 'response', 'responseAcc', 'responseRaw', 'response_RTall', 'response_RT', 'color_green', 'color_orange', 'fs', 'fr']
subject              int64
age                  int64
gender                 str
run                  int64
trial                int64
cueing             float64
color              float64
catch              float64
cueing_location        str
leftRight            int64
image_left         float64
image_right        float64
target             float64
respcorr               str
response               str
responseAcc          int64
responseRaw            str
response_RTall         str
response_RT        float64
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/src; cd $TMPDIR/src; python3 - <<'E'
import json,urllib.request,tarfile,io
for p in('hddm','kabuki'):
    d=json.load(urllib.request.urlopen(f'https://pypi.org/pypi/{p}/json')); u=[f for f in d['urls'] if f['filename'].endswith('gz')][0]
    print(u['filename']); tarfile.open(fileobj=io.BytesIO(urllib.request.urlopen(u['url']).read())).extractall('.',filter='data')
E
ls; grep -n "w_outlier\|p_outlier" -r HDDM*/hddm/models/base.py | head -20; sed -n '/def _create_stochastic_knodes_info/,/return knodes/p' HDDM*/hddm/models/hddm_info.py; cat HDDM*/src/pdf.pxi | sed -n 1,140p; sed -n '/def _create_stochastic_knodes/,/return knodes/p' HDDM*/hddm/models/hddm_regression.py; sed -n '/def _create_family_normal(/,/return/p;/def _create_family_gamma_gamma_hnormal/,/return/p;/def _create_family_normal_normal_hnormal/,/return/p' kabuki*/kabuki/hierarchical.py HDDM*/hddm/models/base.py; grep -n -A25 "def dic\b\|def dic_info" kabuki*/kabuki/hierarchical.py; grep -n -B3 -A40 "def wiener_like_multi" HDDM*/src/wfpt.pyx
```

```
<persisted-output>
Output too large (30.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32a52a25-4e51-427e-94ac-974e2f416f85/tool-results/bwydperd2.txt

Preview (first 2KB):
HDDM-1.0.1.tar.gz
kabuki-0.6.5.tar.gz
HDDM-1.0.1
kabuki-0.6.5
1269:        self, data, bias=False, include=(), wiener_params=None, p_outlier=0.05, **kwargs
1319:                        for param in ("z", "st", "sv", "sz", "p_outlier")
1339:                    + ("p_outlier",)
1343:                    "p_outlier",
1354:                "p_outlier",
1375:                "w_outlier": 0.1,
1380:        self.p_outlier = p_outlier
1441:            wfpt_parents["p_outlier"] = (
1442:                knodes["p_outlier_bottom"]
1443:                if "p_outlier" in self.include
1444:                else self.p_outlier
1446:            wfpt_parents["w_outlier"] = self.w_outlier  # likelihood of an outlier point
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls /home/runner/.claude/projects/*/*/tool-results/bwydperd2.txt); python3 -c "
s=open('$f').read(); i=s.find('if \"sv\" in include'); print(s[i:i+28000])"
```

```
if "sv" in include:
            knodes["sv_bottom"] = Knode(
                pm.HalfNormal, "sv", tau=2**-2, value=1, depends=self.depends["sv"]
            )
        if "sz" in include:
            knodes["sz_bottom"] = Knode(
                pm.Beta, "sz", alpha=1, beta=3, value=0.01, depends=self.depends["sz"]
            )
        if "st" in include:
            knodes["st_bottom"] = Knode(
                pm.HalfNormal,
                "st",
                tau=0.3**-2,
                value=0.001,
                depends=self.depends["st"],
            )
        if "z" in include:
            knodes.update(
                self._create_family_invlogit(
                    "z", value=0.5, g_tau=0.5**-2, std_std=0.05
[... 673 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat >> beh.py <<'E'
print('=====')
print(d[d.subject!=d.fs].groupby(['fs','fr']).subject.agg(['min','max','size']))
g=d.copy()
# authors' rule on the subject column
n=g.groupby('subject').size(); g=g[g.subject.isin(n[n>=804].index)]
ma=g[g.catch==0].groupby('subject').responseAcc.mean(); mc=g[g.catch==1].groupby('subject').responseAcc.mean()
print(n[n!=804]); ok=[s for s in ma.index if ma[s]>=.6 and mc[s]>=.6]; print(len(ok),ok)
def summ(q,key='subject'):
    q=q[(q.catch==0)&(q.cueing<2)]; R=q[q.responseAcc==1]; m=R.groupby([key,'cueing']).response_RT.mean().unstack()*1000;e=m[0]-m[1]
    A=q.groupby([key,'cueing']).responseAcc.mean().unstack();f=A[0]-A[1]
    print(q[key].nunique(),len(q),len(R),m.mean().round(2).values,m.std().round(1).values,round(e.mean(),2),round(e.sem(),2),A.mean().round(4).values,A.std().round(3).values,round(f.mean(),4),round(f.sem(),4))
summ(g[g.subject.isin(ok)]); summ(d[d.fs.isin(keep)],'fs')
for x in [2,9,11,16,18,19,25,29]: 
    for y in keep:
        pass
# which swap gives n=12722?
c=d[(d.catch==0)&(d.cueing<2)&(d.responseAcc==1)].groupby('fs').size(); print(c.to_dict())
E
venv/bin/python beh.py | sed -n '/=====/,$p'; date -u
```

```
=====
       min  max  size
fs fr                
16 1     2    2   299
   2     2    2   299
   3     2    2   206
subject
2    1608
dtype: int64
25 [1, 4, 5, 6, 7, 8, 10, 12, 13, 14, 17, 20, 21, 22, 23, 24, 26, 27, 28, 30, 31, 32, 33, 34, 35]
25 14000 12595 [676.76 714.86] [100.4  99.3] -38.1 4.35 [0.9059 0.895 ] [0.066 0.073] 0.0109 0.0034
25 14000 12595 [676.76 714.86] [100.4  99.3] -38.1 4.35 [0.9059 0.895 ] [0.066 0.073] 0.0109 0.0034
{1: 535, 2: 483, 4: 440, 5: 537, 6: 491, 7: 529, 8: 444, 9: 409, 10: 490, 11: 524, 12: 521, 13: 485, 14: 471, 16: 427, 17: 504, 18: 259, 19: 318, 20: 472, 21: 395, 22: 521, 23: 550, 24: 503, 25: 291, 26: 527, 27: 458, 28: 529, 29: 378, 30: 537, 31: 543, 32: 530, 33: 514, 34: 542, 35: 527}
Tue Dec 29 18:27:52 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat >> beh.py <<'E'
print('#####')
import itertools
allS=sorted(d.fs.unique())
target=dict(n=12722)
for o in [None]+keep:
    for i in [None,2,9,11,16,18,19,25,29]:
        S=[k for k in keep if k!=o]+([i] if i else [])
        n=sum(c[s] for s in S)
        if abs(n-12722)<=16: print(o,i,n); summ(d[d.fs.isin(S)],'fs')
# other definitions
q=d[d.fs.isin(keep)]
print('incl catch correct', len(q[(q.cueing<2)&(q.responseAcc==1)]))
q1=q[(q.catch==0)&(q.cueing<2)]
print('no-resp trials',(q1.response_RT.isna()|(q1.response_RT>=1.2)).sum(), q1[q1.responseAcc==0].response.value_counts().head(12))
print(q1.respcorr.value_counts(), q1.response.value_counts().head(20))
E
venv/bin/python beh.py | sed -n '/#####/,$p'
venv/bin/python -c "
from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM" ; grep -n "group_only_regressors" src/HDDM*/hddm/models/hddm_regression.py | head
```

```
#####
21 11 12724
25 14000 12724 [673.61 710.  ] [99.3 98.4] -36.39 4.61 [0.9154 0.9039] [0.053 0.059] 0.0116 0.0036
incl catch correct 13437
no-resp trials 501 response
ls         290
dk         260
space      230
dkls        37
k           22
l           15
ks          13
dks         12
dkspace     10
lsspace      8
s            7
dj           6
Name: count, dtype: int64
respcorr
dk    7000
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/fuentes-guerra-2026; cat > entries/fuentes-guerra-2026/exo_behav.py <<'E'
"""Behaviour of the exogenous retro-cue experiment of Fuentes-Guerra Toral et al. (2026), eNeuro,
doi:10.1523/eneuro.0076-26.2026: loading, mixed models and the hierarchical drift diffusion model.

OpenNeuro ds007180 holds no behaviour, only EEG and its triggers. The trial tables (image numbers,
responses, response times) are in the paper's OSF project osf.io/e3gxj, file behavioral_data.zip
(version 1), named in the paper's data and code availability statement. It is read into memory and its SHA-256 is checked.

Where the choices come from:

- Participants kept, trial selection, contrasts, model formulas and families: the claims' criteria,
  which cite the Methods and the authors' scripts Experiment_ExoEEG_behav_neutlat.R and
  hddm_model_creation.py.
- `glmm_inverse_gaussian` writes out the objective that lme4::glmer minimises for a family with a
  dispersion parameter (Laplace approximation, nAGQ = 1), because R cannot be installed in the
  registry's locked Python environment. In it the penalty on the random effects is not divided by the
  dispersion, a property of lme4. `penalty="laplace"` divides it, which is the usual Laplace likelihood.
- `fit_hddm` writes out the model of HDDMRegressor in HDDM 1.0.1 (its source was read: hddm_info.py,
  hddm_regression.py, pdf.pxi, wfpt.pyx), because HDDM and PyMC 2 have no installable wheels. Same
  likelihood (Navarro and Fuss series, error 1e-4, outlier density 0.1), same priors, cueing
  coefficients at group level only (HDDM's default group_only_regressors=True). The sampler is an
  adaptive random-walk Metropolis within Gibbs, where HDDM uses slice sampling: both draw from the same posterior.
"""
import hashlib
import io
import math
import urllib.request
import zipfile

import numba as nb
import numpy as np
import pandas as pd
from scipy import linalg, optimize, sparse, special, stats

OSF_URL = ("https://files.osf.io/v1/resources/e3gxj/providers/osfstorage/693a94187ad971dafa438f7d"
           "?version=1&view_only=ad6c91039e5f40bc9bebd8d998a27812")
OSF_SHA256 = "b6384a153453edc835a0ab6cb46427ad44246e1bad8f543c7dfb75adf783aa6b"
KEPT = [1, 4, 5, 6, 7, 8, 10, 12, 13, 14, 17, 20, 21, 22, 23, 24, 26, 27, 28, 30, 31, 32, 33, 34, 35]


def load_behaviour():
    """All trials of all participants, in the order of the experiment. `sub` and `block` come from the file name."""
    with urllib.request.urlopen(OSF_URL) as response:
        raw = response.read()
    assert hashlib.sha256(raw).hexdigest() == OSF_SHA256, "behavioral_data.zip is not the pinned version"
    archive = zipfile.ZipFile(io.BytesIO(raw))
    tables = []
    for name in archive.namelist():
        base = name.split("/")[-1]
        if name.startswith("__MACOSX") or "_Run" not in base:
            continue
        # latin-1: one file holds a Spanish keyboard's n with tilde in that encoding
        table = pd.read_csv(io.BytesIO(archive.read(name)), encoding="latin-1")
        table["sub"] = int(base.split("_")[0].removeprefix("Subject"))
        table["block"] = int(base.split("_")[1].removeprefix("Run"))
        tables.append(table)
    trials = pd.concat(tables).sort_values(["sub", "block", "trial"], kind="stable").reset_index(drop=True)
    trials["position"] = trials.groupby("sub").cumcount()      # 0 to 803, the order of the triggers
    trials["rt_ms"] = trials.response_RT * 1000
    return trials


def analysed(trials):
    """Regular congruent (cueing 0) and incongruent (1) trials of the 25 participants kept."""
    return trials[trials["sub"].isin(KEPT) & (trials.catch == 0) & (trials.cueing < 2)].copy()


def cueing_means(frame, column):
    """Mean per participant and condition, then over participants; the effect is congruent minus incongruent."""
    table = frame.groupby(["sub", "cueing"])[column].mean().unstack()
    effect = table[0.0] - table[1.0]
    return {"congruent": table[0.0].mean(), "incongruent": table[1.0].mean(), "sd_congruent": table[0.0].std(),
            "sd_incongruent": table[1.0].std(), "effect": effect.mean(), "se": effect.sem(), "per_participant": effect}


# --- mixed models --------------------------------------------------------------------------------

def _hessian(fun, x, step):
    k = len(x)
    out = np.zeros((k, k))
    shift = np.diag(step)
    f0 = fun(x)
    for i in range(k):
        out[i, i] = (fun(x + shift[i]) - 2 * f0 + fun(x - shift[i])) / step[i] ** 2
        for j in range(i):
            out[i, j] = out[j, i] = (fun(x + shift[i] + shift[j]) - fun(x + shift[i] - shift[j])
                                     - fun(x - shift[i] + shift[j]) + fun(x - shift[i] - shift[j])) / (4 * step[i] * step[j])
    return out


def glmm_inverse_gaussian(rt, congruent, subject, trial, penalty="lme4"):
    """rt ~ cueing + (1 + cueing | subject) + (1 + cueing | trial), inverse Gaussian, identity link, sum contrasts."""
    y = np.asarray(rt, float)
    n = len(y)
    x = np.where(congruent, 1.0, -1.0)
    s = np.unique(subject, return_inverse=True)[1]
    t = np.unique(trial, return_inverse=True)[1]
    ns, nt = s.max() + 1, t.max() + 1
    rows = np.tile(np.arange(n), 4)
    cols = np.concatenate([2 * s, 2 * s + 1, 2 * ns + 2 * t, 2 * ns + 2 * t + 1])
    z = sparse.csr_matrix((np.concatenate([np.ones(n), x, np.ones(n), x]), (rows, cols)))
    q = z.shape[1]
    state = {"u": np.zeros(q)}
    log_y = np.log(y).sum()

    def deviance(par, detail=False):
        # par: Cholesky factors relative to the residual scale (thousands), then intercept and slope (hundreds, tens of ms)
        th = par[:6] * 1000
        beta0, beta1 = par[6] * 100, par[7] * 10
        lam = sparse.block_diag([sparse.kron(sparse.eye(ns), np.array([[th[0], 0], [th[1], th[2]]])),
                                 sparse.kron(sparse.eye(nt), np.array([[th[3], 0], [th[4], th[5]]]))], format="csr")
        zl = (z @ lam).tocsr()
        fixed = beta0 + beta1 * x
        if fixed.min() <= 0:
            return 1e12
        phi = 1.0
        u = state["u"].copy()
        for outer in range(1 if penalty == "lme4" else 40):
            old_phi = phi
            mu = fixed + zl @ u
            if mu.min() <= 50:
                u = np.zeros(q)
                mu = fixed.copy()
            objective = ((y - mu) ** 2 / (y * mu ** 2)).sum() + u @ u * (1 if penalty == "lme4" else 1 / phi * phi)
            for _ in range(60):
                w = 1 / mu ** 3
                h = (zl.T @ zl.multiply(w[:, None])).toarray()
                h[np.diag_indices(q)] += 1
                chol = linalg.cholesky(h, lower=True, check_finite=False)
                step = linalg.cho_solve((chol, True), zl.T @ (w * (y - mu)) - u, check_finite=False)
                scale = 1.0
                while scale > 1e-6:
                    trial_u = u + scale * step
                    trial_mu = fixed + zl @ trial_u
                    if trial_mu.min() > 50:
                        value = ((y - trial_mu) ** 2 / (y * trial_mu ** 2)).sum() + trial_u @ trial_u
                        if value <= objective * (1 + 1e-13):
                            break
                    scale /= 2
                change = objective - value
                u, mu, objective = trial_u, trial_mu, value
                if change < 1e-11 * objective:
                    break
            break
        w = 1 / mu ** 3
        h = (zl.T @ zl.multiply(w[:, None])).toarray()
        h[np.diag_indices(q)] += 1
        chol = linalg.cholesky(h, lower=True, check_finite=False)
        logdet = 2 * np.log(np.diag(chol)).sum()
        residual = ((y - mu) ** 2 / (y * mu ** 2)).sum()
        state["u"] = u
        if penalty == "lme4":
            total = n * (math.log(2 * math.pi * residual / n) + 1) + 3 * log_y + u @ u + logdet
        else:  # profile the dispersion out of the joint Laplace likelihood
            phi = (residual + u @ u) / n
            total = n * math.log(2 * math.pi * phi) + 3 * log_y + (residual + u @ u) / phi + logdet
        if detail:
            return total, residual, u @ u
        return total

    phi0 = ((y - y.mean()) ** 2 / (y * y.mean() ** 2)).mean()
    sd = np.array([90, 0, 10, 10, 0, 3]) / math.sqrt(phi0) / 1000
    x0 = np.concatenate([sd, [y.mean() / 100, -1.8]])
    scales = np.array([3, 1, 1, 1, 0.5, 0.5, 0.2, 0.3])
    best = optimize.minimize(lambda v: deviance(x0 + v * scales), np.zeros(8), method="L-BFGS-B",
                             options={"eps": 1e-4, "ftol": 1e-13, "gtol": 1e-4, "maxiter": 200})
    polish = optimize.minimize(lambda v: deviance(x0 + v * scales), best.x, method="Nelder-Mead",
                               options={"xatol": 1e-3, "fatol": 1e-4, "maxiter": 400,
                                        "initial_simplex": np.vstack([best.x, best.x + 0.05 * np.eye(8)])})
    v = polish.x if polish.fun < best.fun else best.x
    par = x0 + v * scales
    total, residual, penal = deviance(par, detail=True)
    active = [i for i in range(8) if i in (6, 7) or abs(par[i]) > 1e-3]        # a variance at zero has no curvature
    def restricted(sub):
        full = par.copy()
        full[active] = sub
        return deviance(full)
    hess = _hessian(restricted, par[active], np.array([0.02 if i < 6 else 0.004 if i == 6 else 0.02 for i in active]))
    cov = 2 * np.linalg.inv(hess)
    slope, se = par[7] * 10, math.sqrt(cov[-1, -1]) * 10
    sigma = math.sqrt(residual / n)
    return {"intercept": par[6] * 100, "effect_ms": 2 * slope, "se_ms": 2 * se, "chi2": (slope / se) ** 2,
            "p": stats.chi2.sf((slope / se) ** 2, 1), "minus2logL": total, "AIC": total + 18, "BIC": total + 9 * math.log(n),
            "n": n, "sd_subject": abs(par[0]) * 1000 * sigma, "sd_subject_slope": math.hypot(par[1], par[2]) * 1000 * sigma,
            "sd_trial": abs(par[3]) * 1000 * sigma, "sd_trial_slope": math.hypot(par[4], par[5]) * 1000 * sigma,
            "min_eig_hessian": float(np.linalg.eigvalsh(hess).min())}


def glmm_logit(correct, congruent, subject, cueing=True, random_intercept=True):
    """correct ~ cueing + (1 | subject), binomial with logit link, Laplace approximation (lme4's nAGQ = 1)."""
    s = np.unique(subject, return_inverse=True)[1]
    x = np.where(congruent, 1.0, -1.0)
    # the trials of one participant and condition share their probability, so counts are sufficient
    k = np.zeros((s.max() + 1, 2)); m = np.zeros_like(k)
    c = (x < 0).astype(int)
    np.add.at(k, (s, c), np.asarray(correct, float))
    np.add.at(m, (s, c), 1.0)
    sign = np.array([1.0, -1.0])

    def minus2(par):
        b0, b1 = par[0], (par[1] if cueing else 0.0)
        sd = abs(par[-1]) if random_intercept else 0.0
        u = np.zeros(len(k))
        for _ in range(100):
            eta = b0 + b1 * sign + sd * u[:, None]
            p = special.expit(eta)
            grad = sd * (k - m * p).sum(1) - u
            hess = sd ** 2 * (m * p * (1 - p)).sum(1) + 1
            u = u + grad / hess
            if np.abs(grad).max() < 1e-10:
                break
        eta = b0 + b1 * sign + sd * u[:, None]
        p = special.expit(eta)
        hess = sd ** 2 * (m * p * (1 - p)).sum(1) + 1
        return -2 * (k * eta - m * np.logaddexp(0, eta)).sum() + (u ** 2).sum() + np.log(hess).sum()

    x0 = [2.3] + ([0.05] if cueing else []) + ([0.7] if random_intercept else [])
    fit = optimize.minimize(minus2, x0, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-9, "maxiter": 5000})
    n = int(m.sum())
    out = {"minus2logL": fit.fun, "BIC": fit.fun + len(x0) * math.log(n), "AIC": fit.fun + 2 * len(x0), "n": n,
           "intercept": fit.x[0], "sd_subject": abs(fit.x[-1]) if random_intercept else 0.0}
    if cueing:
        cov = 2 * np.linalg.inv(_hessian(minus2, fit.x, np.full(len(x0), 1e-3)))
        z = fit.x[1] / math.sqrt(cov[1, 1])
        out |= {"log_odds_effect": 2 * fit.x[1], "chi2": z ** 2, "p": stats.chi2.sf(z ** 2, 1)}
    return out


# --- drift diffusion model -----------------------------------------------------------------------

@nb.njit(cache=False, fastmath=False)
def _density(x, v, a, w, err=1e-4):
    """First passage density at the lower bound, as in HDDM's pdf.pxi (Navarro and Fuss, 2009)."""
    if x <= 0:
        return 0.0
    tt = x / a ** 2
    if math.pi * tt * err < 1:
        kl = max(math.sqrt(-2 * math.log(math.pi * tt * err) / (math.pi ** 2 * tt)), 1 / (math.pi * math.sqrt(tt)))
    else:
        kl = 1 / (math.pi * math.sqrt(tt))
    if 2 * math.sqrt(2 * math.pi * tt) * err < 1:
        ks = max(2 + math.sqrt(-2 * tt * math.log(2 * math.sqrt(2 * math.pi * tt) * err)), math.sqrt(tt) + 1)
    else:
        ks = 2.0
    p = 0.0
    if ks < kl:
        terms = math.ceil(ks)
        for k in range(-int(math.floor((terms - 1) / 2)), int(math.ceil((terms - 1) / 2)) + 1):
            p += (w + 2 * k) * math.exp(-(w + 2 * k) ** 2 / 2 / tt)
        p /= math.sqrt(2 * math.pi * tt ** 3)
    else:
        for k in range(1, int(math.ceil(kl)) + 1):
            p += k * math.exp(-k * k * math.pi ** 2 * tt / 2) * math.sin(k * math.pi * w)
        p *= math.pi
    return p * math.exp(-v * a * w - v * v * x / 2) / a ** 2


@nb.njit(cache=False)
def _loglik_subjects(rt, upper, inc, start, a, t, v, bv, bt, out):
    """Log likelihood of each participant's trials (z = 0.5, 5% uniform outliers of density 0.1)."""
    for s in range(len(start) - 1):
        total = 0.0
        for i in range(start[s], start[s + 1]):
            drift = v[s] + bv * inc[i]
            ndt = t[s] + bt * inc[i]
            p = 0.0
            if ndt >= 0 and a[s] > 0 and rt[i] >= ndt:
                p = _density(rt[i] - ndt, -drift if upper[i] else drift, a[s], 0.5)
            total += math.log(p * 0.95 + 0.05 * 0.1)
        out[s] = total


@nb.njit(cache=False)
def _lgamma_pdf(x, mean, sd):
    if x <= 0 or mean <= 0 or sd <= 0:
        return -np.inf
    shape, rate = (mean / sd) ** 2, mean / sd ** 2
    return shape * math.log(rate) - math.lgamma(shape) + (shape - 1) * math.log(x) - rate * x


@nb.njit(cache=False)
def _group_logp(kind, mean, sd, values):
    """Prior of a group mean and SD with the participants' values given them, from hddm_info.py."""
    if sd <= 0:
        return -np.inf
    if kind == 1:                                    # drift: Normal(2, 3), HalfNormal(2)
        lp = -0.5 * ((mean - 2) / 3) ** 2 - 0.5 * (sd / 2) ** 2
        for x in values:
            lp += -math.log(sd) - 0.5 * ((x - mean) / sd) ** 2
        return lp
    g_mean, g_sd, s_sd = (1.5, 0.75, 2.0) if kind == 0 else (0.4, 0.2, 1.0)     # threshold, nondecision time: Gamma
    lp = _lgamma_pdf(mean, g_mean, g_sd) - 0.5 * (sd / s_sd) ** 2
    for x in values:
        lp += _lgamma_pdf(x, mean, sd)
    return lp


@nb.njit(cache=False, nogil=True)
def _sample(rt, upper, inc, start, use_v, use_t, n_samples, burn, thin, seed):
    np.random.seed(seed)
    ns = len(start) - 1
    a = np.full(ns, 1.5); t = np.full(ns, 0.3); v = np.full(ns, 2.0)
    for s in range(ns):
        t[s] = 0.6 * rt[start[s]:start[s + 1]].min()
    group = np.array([1.5, 0.3, 2.0, 0.5, 0.3, 0.1])         # a, a_std, v, v_std, t, t_std
    bv = bt = 0.0
    ll = np.empty(ns); new = np.empty(ns)
    _loglik_subjects(rt, upper, inc, start, a, t, v, bv, bt, ll)
    keep = (n_samples - burn) // thin
    trace = np.empty((keep, 9)); subj = np.empty((keep, 3, ns))
    # participants' (a, v, t) are proposed jointly with a covariance learned during burn-in
    mean = np.zeros((ns, 3)); cov = np.zeros((ns, 3, 3)); scale = np.full(ns, 1.0)
    chol = np.zeros((ns, 3, 3))
    for s in range(ns):
        chol[s] = np.diag(np.array([0.04, 0.12, 0.008]))
    gs = np.array([0.08, 0.08, 0.15, 0.15, 0.02, 0.02]); bs = np.array([0.03, 0.003])
    count = 0; kept = 0
    for it in range(n_samples):
        rate = 0.0 if it >= burn else min(0.2, 5.0 / math.sqrt(it + 1))
        for rep in range(2):
            pa = np.empty(ns); pv = np.empty(ns); pt = np.empty(ns)
            for s in range(ns):
                step = chol[s] @ np.random.standard_normal(3) * scale[s]
                pa[s], pv[s], pt[s] = a[s] + step[0], v[s] + step[1], t[s] + step[2]
            _loglik_subjects(rt, upper, inc, start, pa, pt, pv, bv, bt, new)
            for s in range(ns):
                lr = -np.inf
                if pa[s] > 0 and pt[s] > 0:
                    lr = (new[s] - ll[s] + _lgamma_pdf(pa[s], group[0], group[1]) - _lgamma_pdf(a[s], group[0], group[1])
                          + _lgamma_pdf(pt[s], group[4], group[5]) - _lgamma_pdf(t[s], group[4], group[5])
                          - 0.5 * ((pv[s] - group[2]) / group[3]) ** 2 + 0.5 * ((v[s] - group[2]) / group[3]) ** 2)
                accept = math.log(np.random.random()) < lr
                if accept:
                    a[s], v[s], t[s], ll[s] = pa[s], pv[s], pt[s], new[s]
                scale[s] *= math.exp(rate * ((1.0 if accept else 0.0) - 0.3))
        for j in range(2):
            if not (use_v if j == 0 else use_t):
                continue
            for rep in range(2):
                prop = (bv if j == 0 else bt) + bs[j] * np.random.standard_normal()
                old = bv if j == 0 else bt
                if j == 0:
                    _loglik_subjects(rt, upper, inc, start, a, t, v, prop, bt, new)
                else:
                    _loglik_subjects(rt, upper, inc, start, a, t, v, bv, prop, new)
                lr = new.sum() - ll.sum() - 0.5 * (prop / 15) ** 2 + 0.5 * (old / 15) ** 2
                accept = math.log(np.random.random()) < lr
                if accept:
                    ll[:] = new
                    if j == 0:
                        bv = prop
                    else:
                        bt = prop
                bs[j] *= math.exp(rate * ((1.0 if accept else 0.0) - 0.44))
        for kind in range(3):
            values = a if kind == 0 else v if kind == 1 else t
            for rep in range(4):
                for j in (2 * kind, 2 * kind + 1):
                    old = group[j]
                    before = _group_logp(kind, group[2 * kind], group[2 * kind + 1], values)
                    group[j] = old + gs[j] * np.random.standard_normal()
                    after = _group_logp(kind, group[2 * kind], group[2 * kind + 1], values)
                    accept = math.log(np.random.random()) < after - before
                    if not accept:
                        group[j] = old
                    gs[j] *= math.exp(rate * ((1.0 if accept else 0.0) - 0.44))
        if it < burn:
            if it >= 100:
                count += 1
                for s in range(ns):
                    x = np.array([a[s], v[s], t[s]])
                    d = x - mean[s]
                    mean[s] += d / count
                    cov[s] += np.outer(d, x - mean[s])
                if count >= 200 and count % 100 == 0:
                    for s in range(ns):
                        chol[s] = np.linalg.cholesky(cov[s] / (count - 1) + np.diag(np.array([1e-7, 1e-7, 1e-9])))
                    if count == 200:
                        scale[:] = 1.3
        elif (it - burn) % thin == 0 and kept < keep:
            trace[kept, :6] = group
            trace[kept, 6] = bv; trace[kept, 7] = bt; trace[kept, 8] = -2 * ll.sum()
            subj[kept, 0] = a; subj[kept, 1] = v; subj[kept, 2] = t
            kept += 1
    return trace, subj


def ddm_frame(trials, max_rt=1.2, min_rt=0.2):
    """RTs above 200 ms (Methods, HDDM) and below 1.2 s (hddm_model_creation.py); `max_rt=None` keeps all."""
    frame = analysed(trials)
    keep = frame.response_RT > min_rt
    if max_rt is not None:
        keep &= frame.response_RT < max_rt
    return frame[keep].sort_values("sub", kind="stable")


def ddm_arrays(frame):
    codes = np.unique(frame["sub"], return_inverse=True)[1]
    start = np.concatenate([[0], np.flatnonzero(np.diff(codes)) + 1, [len(codes)]])
    return (frame.response_RT.to_numpy(float), (frame.responseAcc == 1).to_numpy(), (frame.cueing == 1).to_numpy(float), start)


def fit_hddm(arrays, drift, ndt, seeds, samples=10_000, burn=1_000, thin=2, pool=None):
    """One chain per seed. Returns the traces and the DIC of each chain and of all chains together."""
    job = lambda seed: _sample(*arrays, drift, ndt, samples, burn, thin, int(seed) % 2 ** 32)
    chains = list(pool.map(job, seeds)) if pool else [job(s) for s in seeds]
    names = ["a", "a_std", "v", "v_std", "t", "t_std", "b_v", "b_t", "deviance"]

    def dic(traces, subj):
        out = np.empty(subj.shape[2])
        m = subj.mean(0)
        _loglik_subjects(*arrays, m[0], m[2], m[1], traces[:, 6].mean(), traces[:, 7].mean(), out)
        return 2 * traces[:, 8].mean() + 2 * out.sum()       # 2 * mean deviance - deviance at the means (PyMC 2)

    per_chain = [dic(*c) for c in chains]
    pooled = dic(np.concatenate([c[0] for c in chains]), np.concatenate([c[1] for c in chains]))
    traces = np.stack([c[0] for c in chains])
    used = [i for i, name in enumerate(names) if not (name == "b_v" and not drift) and not (name == "b_t" and not ndt)]
    within = traces.var(1, ddof=1).mean(0)
    between = traces.shape[1] * traces.mean(1).var(0, ddof=1)
    n = traces.shape[1]
    with np.errstate(invalid="ignore", divide="ignore"):
        rhat = np.sqrt(((n - 1) / n * within + between / n) / within)      # compute_rhat of hddm_model_creation.py
    subj = np.stack([c[1] for c in chains])
    w = subj.var(1, ddof=1).mean(0); b = n * subj.mean(1).var(0, ddof=1)
    rhat_subj = np.sqrt(((n - 1) / n * w + b / n) / w)
    return {"traces": {k: traces[:, :, i] for i, k in enumerate(names)}, "dic": per_chain, "dic_pooled": pooled,
            "rhat": {names[i]: rhat[i] for i in used}, "rhat_max": float(max(np.nanmax(rhat[used]), rhat_subj.max()))}


def hdi(values, mass=0.95):
    x = np.sort(np.ravel(values))
    k = int(np.floor(mass * len(x)))
    i = np.argmin(x[k:] - x[:len(x) - k])
    return x[i], x[i + k]
E
cat > $TMPDIR/t1.py <<'E'
import sys,time; sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_behav as B, numpy as np
T=B.load_behaviour(); A=B.analysed(T); R=A[A.responseAcc==1]
t=time.time()
f=B.glmm_logit(A.responseAcc,A.cueing==0,A['sub']); print(f)
print(B.glmm_logit(A.responseAcc,A.cueing==0,A['sub'],cueing=False)); print(B.glmm_logit(A.responseAcc,A.cueing==0,A['sub'],cueing=False,random_intercept=False),time.time()-t)
for p in('lme4','laplace'):
    t=time.time(); print(p,B.glmm_inverse_gaussian(R.rt_ms,R.cueing==0,R['sub'],R.trial,p),time.time()-t,flush=True)
E
cat > $TMPDIR/t2.py <<'E'
import sys,time; sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_behav as B, numpy as np
from concurrent.futures import ThreadPoolExecutor
T=B.load_behaviour(); F=B.ddm_frame(T); ar=B.ddm_arrays(F); print(len(F))
B._sample(*ar,True,True,20,10,2,1)
t=time.time(); B._sample(*ar,True,False,200,100,2,1); print('200 it',time.time()-t,flush=True)
with ThreadPoolExecutor(2) as e:
    r=B.fit_hddm(ar,True,False,[1,2],samples=1500,burn=700,pool=e)
print(r['dic'],r['dic_pooled'],r['rhat'],r['rhat_max'],{k:v.mean() for k,v in r['traces'].items()},B.hdi(r['traces']['b_v']),time.time()-t)
E
(OPENBLAS_NUM_THREADS=1 timeout 300 $TMPDIR/venv/bin/python $TMPDIR/t1.py & timeout 200 $TMPDIR/venv/bin/python $TMPDIR/t2.py; wait); date -u
```

```
13499
200 it 0.8664746284484863
[np.float64(-4854.553188106816), np.float64(-4861.512906604456)] -4856.928140646882 {'a': np.float64(0.9988758260257108), 'a_std': np.float64(1.0006205348718247), 'v': np.float64(0.9988447401508672), 'v_std': np.float64(1.0035445764521098), 't': np.float64(1.004793642941491), 't_std': np.float64(1.0097840142208752), 'b_v': np.float64(1.0022926634130116), 'deviance': np.float64(1.013224127151546)} 1.1398306927523743 {'a': np.float64(3.433192603429347), 'a_std': np.float64(2.6043721212052877), 'v': np.float64(3.8304036249868534), 'v_std': np.float64(1.8890130471556181), 't': np.float64(0.284610132655363), 't_std': np.float64(0.21355747674734282), 'b_v': np.float64(-0.32999527787177274), 'b_t': np.float64(0.0), 'deviance': np.float64(-4925.716404672842)} (np.float64(-0.39328772850219645), np.float64(-0.2709119602805111)) 9.003426790237427
{'minus2logL': np.float64(8518.320462645686), 'BIC': np.float64(8546.960900471478), 'AIC': np.float64(8524.320462645686), 'n': 14000, 'intercept': np.float64(2.4139660162853307), 'sd_subject': np.float64(0.7358861605912557), 'log_odds_effect': np.float64(0.12742638572458814), 'chi2': np.float64(4.833524959133516), 'p': np.float64(0.027911508076955603)}
{'minus2logL': np.float64(8523.160495087228), 'BIC': np.float64(8542.254120304422), 'AIC': np.float64(8527.160495087228), 'n': 14000, 'intercept': np.float64(2.4123351983310872), 'sd_subject': np.float64(0.7356170778813734)}
{'minus2logL': np.float64(9075.92795224373), 'BIC': np.float64(9085.474764852328), 'AIC': np.float64(9077.92795224373), 'n': 14000, 'intercept': np.float64(2.201995570659637), 'sd_subject': 0.0} 0.03134799003601074
lme4 {'intercept': np.float64(753.0870889450993), 'effect_ms': np.float64(-39.04544428393271), 'se_ms': 8.125557532094433, 'chi2': np.float64(23.090556426603975), 'p': np.float64(1.545478973108597e-06), 'minus2logL': np.float64(160958.9643196826), 'AIC': np.float64(160976.9643196826), 'BIC': np.float64(161043.93381638167), 
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fuentes-guerra-2026/exo_behav.py'; s=open(p).read()
a=s.index("        phi = 1.0\n        u = state"); b=s.index("        w = 1 / mu ** 3\n        h = (zl.T @ zl.multiply(w[:, None])).toarray()\n        h[np.diag_indices(q)] += 1\n        chol = linalg.cholesky(h, lower=True, check_finite=False)\n        logdet")
new='''        u = state["u"].copy()
        mu = fixed + zl @ u
        if mu.min() <= 50:
            u = np.zeros(q)
            mu = fixed.copy()
        # penalised iteratively reweighted least squares for the mode of the random effects
        objective = ((y - mu) ** 2 / (y * mu ** 2)).sum() + u @ u
        for _ in range(60):
            w = 1 / mu ** 3
            h = (zl.T @ zl.multiply(w[:, None])).toarray()
            h[np.diag_indices(q)] += 1
            chol = linalg.cholesky(h, lower=True, check_finite=False)
            step = linalg.cho_solve((chol, True), zl.T @ (w * (y - mu)) - u, check_finite=False)
            scale = 1.0
            while scale > 1e-6:
                next_u = u + scale * step
                next_mu = fixed + zl @ next_u
                if next_mu.min() > 50:
                    value = ((y - next_mu) ** 2 / (y * next_mu ** 2)).sum() + next_u @ next_u
                    if value <= objective * (1 + 1e-13):
                        break
                scale /= 2
            else:
                break
            change = objective - value
            u, mu, objective = next_u, next_mu, value
            if change < 1e-11 * objective:
                break
'''
s=s[:a]+new+s[b:]; open(p,'w').write(s)
E
cat > $TMPDIR/t3.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_behav as B, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
T=B.load_behaviour(); F=B.ddm_frame(T); ar=B.ddm_arrays(F)
B._sample(*ar,True,True,20,10,2,1)
S=[]
def run(sd): 
    r=B._sample(*ar,True,False,8000,3000,2,sd); return r
t=time.time()
with ThreadPoolExecutor(4) as e: C=list(e.map(run,[1,2,3,4]))
print(time.time()-t)
for tr,s in C: print(tr.mean(0).round(3)); 
subs=F['sub'].unique()
acc=F.groupby('sub').responseAcc.mean(); rt=F.groupby('sub').response_RT.agg(['mean','std','min'])
o=pd.DataFrame({f'{n}{c}':C[c][1].mean(0)[i] for i,n in enumerate('avt') for c in range(4)},index=subs).round(2); o['acc']=acc.round(3); o[['m','sd','min']]=rt.round(2); print(o.to_string())
E
timeout 250 $TMPDIR/venv/bin/python $TMPDIR/t3.py; date -u
```

```
47.96489405632019
[ 3.48300e+00  2.68500e+00  3.86000e+00  1.92200e+00  2.81000e-01
  2.19000e-01 -3.29000e-01  0.00000e+00 -4.93124e+03]
[ 3.488000e+00  2.689000e+00  3.849000e+00  1.929000e+00  2.830000e-01
  2.210000e-01 -3.320000e-01  0.000000e+00 -4.930738e+03]
[ 3.7270e+00  2.8030e+00  4.0380e+00  1.9280e+00  2.5800e-01  2.0900e-01
 -3.3600e-01  0.0000e+00 -4.9624e+03]
[ 3.48600e+00  2.67300e+00  3.88000e+00  1.91600e+00  2.82000e-01
  2.15000e-01 -3.32000e-01  0.00000e+00 -4.93055e+03]
       a0     a1     a2     a3    v0    v1    v2    v3    t0    t1    t2    t3    acc     m    sd   min
1    3.49   3.53   3.54   3.52  4.97  4.98  4.99  4.97  0.25  0.25  0.25  0.25  0.964  0.62  0.14  0.39
4    1.34   1.34   1.34   1.34  1.37  1.38  1.38  1.38  0.35  0.35  0.35  0.35  0.812  0.71  0.18  0.36
5    5.01   4.86   5.00   4.71  5.51  5.46  5.51  5.40  0.20  0.21  0.20  0.22  0.962  0.67  0.13  0.40
6    1.39   1.39   1.39   1.39  2.06  2.06  2.07  2.06  0.31  0.31  0.31  0.31  0.904  0.62  0.16  0.34
7    5.51   5.50   5.52   5.50  4.99  4.97  4.99  4.98  0.06  0.06  0.06  0.06  0.964  0.63  0.16  0.31
8   11.51  11.58  11.58  11.47  6.67  6.66  6.66  6.64  0.05  0.05  0.05  0.05  0.919  0.93  0.14  0.42
10   1.42   1.42   1.42   1.42  1.89  1.89  1.89  1.90  0.33  0.33  0.33  0.33  0.897  0.66  0.19  0.31
12   1.50   1.50   1.50   1.50  2.53  2.54  2.54  2.54  0.31  0.31  0.31  0.31  0.945  0.61  0.18  0.32
13   1.53   1.53   1.53   1.53  1.88  1.88  1.88  1.88  0.33  0.33  0.33  0.33  0.899  0.70  0.19  0.35
14   1.34   1.34   1.34   1.34  2.00  2.00  2.00  2.01  0.51  0.51  0.51  0.50  0.885  0.79  0.16  0.32
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/src; grep -n -A75 "def find_starting_values" kabuki*/kabuki/hierarchical.py; grep -n -A75 "def approximate_map" kabuki*/kabuki/hierarchical.py;  grep -n -A50 "def _partial_optimize" kabuki*/kabuki/hierarchical.py; grep -n -B2 -A40 "def pre_sample" HDDM*/hddm/models/*.py kabuki*/kabuki/hierarchical.py | head -90
```

```
1058:    def find_starting_values(self, *args, **kwargs):
1059-        """Find good starting values for the different parameters by
1060-        optimization.
1061-
1062-        For more options see approximate_map and map. Arguments are forwarded.
1063-        """
1064-        if self.is_group_model:
1065-            self.approximate_map(*args, **kwargs)
1066-        else:
1067-            self.map(*args, **kwargs)
1068-
1069-    def _partial_optimize(
1070-        self,
1071-        optimize_nodes,
1072-        evaluate_nodes,
1073-        fall_to_simplex=True,
1074-        minimizer="Powell",
1075-        use_basin=False,
1076-        debug=False,
1077-        minimizer_kwargs=None,
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/fuentes-guerra-2026/exo_eeg.py <<'E'
"""EEG of the exogenous retro-cue experiment of Fuentes-Guerra Toral et al. (2026), eNeuro,
doi:10.1523/eneuro.0076-26.2026: reading OpenNeuro ds007180, snapshot 1.0.0, and the decoding and ERP measures.

Each participant has one BrainVision recording (63 channels, 500 Hz, 32-bit floats). `process` streams one
recording into memory, cuts the epochs and lets the raw data go; nothing is written to disk.

Where the choices come from (each is in the claims' criteria unless another source is named):

- Epochs, demeaning, every second sample, interpolated channels: Methods, EEG data acquisition and preprocessing,
  and get_1 / get_1_1 (`INTERPOLATE` is their list).
- 50 components fitted on the cue epochs of all 804 trials, after a first rejection of trials: get_2.
- Baseline -250 to 0 ms, 30 Hz low-pass, covariance over the training trials plus 1e-6 on its diagonal: get_6 and
  Methods, ERPs. The low-pass is FieldTrip's default, a sixth-order two-pass Butterworth filter on the epoch.
- Balanced draw of trials, leave-one-out Mahalanobis distances, nonmatching minus matching: Methods, MVPA, and get_6.
- Cluster test: Methods, Cluster-based permutation tests, and GA_6 (sign flips, as the test is against zero).

Assumptions, because the authors chose by eye and the lists are not deposited (claims file, "Left open"):

- Eye components: those whose time course correlates at |r| >= EYE_R with the mean of Fp1 and Fp2 (blinks) or with
  F7 minus F8 (horizontal eye movements).
- Rejected trials: see `reject`; one threshold for all participants, set so that the mean number of trials left is the
  770 the Methods report for the cue epochs, and 727 for the probe epochs.
- Picard fits the likelihood that runica (infomax) climbs, with the same nonlinearity, to a stricter tolerance.
"""
import json
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import numba as nb
import numpy as np
import pandas as pd
from scipy import signal, stats

DATASET, VERSION = "ds007180", "1.0.0"
FS = 250
POSTERIOR = ["Pz", "P3", "P5", "P7", "P4", "P6", "P8", "Oz", "O1", "O2", "POz", "PO3", "PO4", "PO7", "PO8"]
LEFT_CUE, RIGHT_CUE = (10, 40, 60, 80), (20, 30, 50, 70)
CONGRUENT, INCONGRUENT = (10, 20, 50, 80), (30, 40, 60, 70)
EYE_R = 0.6
CUE_WINDOW, PROBE_WINDOW = (-0.5, 1.5), (-0.5, 2.0)

# get_1_prd_eeg_cutOutAndPreprocess_adapted.m, in its order: participant -> (noisy channel, channels averaged)
INTERPOLATE = {
    4: [("P3", ["P1", "P5"])], 5: [("Fz", ["F1", "F2"])], 7: [("TP10", ["TP8", "T8"])],
    10: [("CP3", ["CP5", "CP1"]), ("TP10", ["TP8", "P8"])], 13: [("F4", ["F2", "F6"])],
    14: [("FT7", ["FT9", "FC5"]), ("PO7", ["O1", "P7"])], 20: [("FT10", ["FT8", "F8"])],
    21: [("F5", ["F3", "F7"]), ("C2", ["CPz", "C4"]), ("F2", ["Fz", "F4"])], 22: [("FC5", ["FT7", "FC3"])],
    23: [("TP7", ["TP9", "CP5"]), ("C3", ["C5", "C1"])],
    24: [("POz", ["Pz", "Oz"]), ("CPz", ["CP1", "CP2"]), ("P1", ["P3", "Pz"])], 28: [("FT9", ["FT7", "F7"])],
    31: [("T7", ["FT7", "TP7"]), ("TP9", ["TP7"]), ("TP8", ["CP6", "P8"]), ("Pz", ["CPz", "P1"])],
    32: [("Oz", ["O1", "O2"]), ("T8", ["C6", "TP8"]), ("FT8", ["FC6", "F8"])]}

# get_6_cr_topography_decoding_animatevsinanimate_adapted.m, in channel order (Cz is the reference and has no data)
NEIGHBOURS = """AF3|F1 F2|F1 F5|F5|FT7|FT7 FC3|C1 F1|C5 C1|C5|TP7|TP7 CP3|CP3 CPz|P1 P2|P1 P5|P5|PO3|POz|PO4|P2 P6|P6|TP8|
CP4 TP8|CPz CP4|C2 C6|C6|FT8|FC4 FT8|FC4|F2 F6|F6|AF4|Fp1 F7|Fp1|Fz|F3 Fz|F7 F3|FT9 FC5|FC5 FC1|C3 Cz|T7 C3|TP9 CP5|CP5 CP1|
P3 Pz|P7 P3|O1 P7|O1|Pz Oz|O2|O2 P8|P4 P6|POz CPz|Cz Pz|CP2 CP6|CP6 TP10|C4 T8|Cz C4|FC2 FC6|FC6 FT10|F4 F8|Fp2 F8|Fp2 F4|
Fz F4|FC1 FC2""".replace("\n", "").split("|")


def snapshot():
    """The files of the pinned snapshot: name -> size, id and the address pinned to the snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
             % (DATASET, VERSION))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json", "User-Agent": "python"})
    with urllib.request.urlopen(request) as response:
        files = json.load(response)["data"]["snapshot"]["files"]
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]} for f in files}


def text(files, name):
    with urllib.request.urlopen(files[name]["url"]) as response:
        return response.read().decode()


def stem(sub):
    return f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-exo_run-01_"


def events(files, sub):
    """Sample (from 1) and trigger code of every stimulus marker."""
    table = pd.read_csv(files[stem(sub) + "events.tsv"]["url"], sep="\t")
    table = table[table.trial_type.str.fullmatch(r"S\d+")].copy()
    table["code"] = table.trial_type.str[1:].astype(int)
    return table.reset_index(drop=True)


def channel_names(files, sub):
    return pd.read_csv(files[stem(sub) + "channels.tsv"]["url"], sep="\t").name.tolist()


def _range(url, first, last, tries=5):
    for attempt in range(tries):
        try:
            request = urllib.request.Request(url, headers={"Range": f"bytes={first}-{last}"})
            with urllib.request.urlopen(request, timeout=60) as response:
                data = response.read()
            if len(data) == last - first + 1:
                return data
        except OSError:
            if attempt == tries - 1:
                raise
    raise OSError("short read")


def read_raw(files, sub, connections=6, block=8 << 20):
    """The whole recording, samples by channels, in microvolts (32-bit floats, resolution 1 in the header)."""
    entry = files[stem(sub) + "eeg.eeg"]
    out = np.empty(entry["size"] // 4, np.float32)
    view = memoryview(out).cast("B")

    def fetch(first):
        last = min(first + block, entry["size"]) - 1
        view[first:last + 1] = _range(entry["url"], first, last)

    with ThreadPoolExecutor(connections) as pool:
        list(pool.map(fetch, range(0, entry["size"], block)))
    return out.reshape(-1, 63)


def epochs(raw, samples, window, names, sub):
    """Trials by channels by time at 250 Hz, demeaned, noisy channels replaced. `samples` count from 1."""
    first, last = int(round(window[0] * 500)), int(round(window[1] * 500))
    out = np.empty((len(samples), 63, (last - first + 1) // 2), np.float32)
    for i, s in enumerate(samples):
        piece = raw[s - 1 + first:s - 1 + last].T.astype(np.float64)
        out[i] = (piece - piece.mean(1, keepdims=True))[:, ::2]
    at = {n: i for i, n in enumerate(names)}
    for bad, good in INTERPOLATE.get(sub, []):
        out[:, at[bad]] = out[:, [at[g] for g in good]].mean(1)
    return out, window[0] + np.arange(out.shape[2]) / FS


def lowpass(x, cut=30):
    b, a = signal.butter(6, cut / (FS / 2))
    return signal.filtfilt(b, a, x, axis=-1).astype(np.float32)


def bandpass(x, low, high):
    sos = signal.butter(4, [low / (FS / 2), high / (FS / 2)], "bandpass", output="sos")
    return signal.sosfiltfilt(sos, x, axis=-1).astype(np.float32)


def baseline(x, times, window=(-0.25, 0.0)):
    inside = (times >= window[0] - 1e-9) & (times <= window[1] + 1e-9)
    return x - x[..., inside].mean(-1, keepdims=True)


def outlyingness(x):
    """How far a trial's variance lies above the participant's typical trial: the largest, over channels, of the
    robust z of the log variance (median and 1.4826 MAD over trials, per channel)."""
    v = np.log(x.var(-1) + 1e-12)
    centre = np.median(v, 0)
    spread = 1.4826 * np.median(np.abs(v - centre), 0)
    return ((v - centre) / spread).max(1)
E
date -u
```

```
Tue Dec 29 18:32:20 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fuentes-guerra-2026/exo_behav.py'; s=open(p).read()
s=s.replace("n_samples, burn, thin, seed):\n    np.random.seed(seed)\n    ns = len(start) - 1\n    a = np.full(ns, 1.5); t = np.full(ns, 0.3); v = np.full(ns, 2.0)\n    for s in range(ns):\n        t[s] = 0.6 * rt[start[s]:start[s + 1]].min()\n    group = np.array([1.5, 0.3, 2.0, 0.5, 0.3, 0.1])         # a, a_std, v, v_std, t, t_std",
"n_samples, burn, thin, seed, subj0, group0):\n    np.random.seed(seed)\n    ns = len(start) - 1\n    a = subj0[0].copy(); v = subj0[1].copy(); t = subj0[2].copy()\n    group = group0.copy()                                    # a, a_std, v, v_std, t, t_std")
s=s.replace('''def ddm_frame(''','''def starting_values(arrays, from_high=False):
    """HDDM's find_starting_values (kabuki, approximate_map), which the authors' script calls before sampling: each
    participant's parameters by Powell's method from HDDM's initial values with the group nodes at theirs, then the
    group nodes given the participants. `from_high` starts instead from high thresholds, to reach the other mode."""
    rt, upper, inc, start = arrays
    group = np.array([1.5, 0.1, 2.0, 0.1, 0.4, 0.2])         # initial values in hddm_info.py
    subj = np.empty((3, len(start) - 1))
    out = np.empty(1)
    for s in range(len(start) - 1):
        piece = slice(start[s], start[s + 1])
        ends = np.array([0, start[s + 1] - start[s]])

        def cost(p):
            if p[0] <= 0 or p[2] <= 0:
                return np.inf
            _loglik_subjects(rt[piece], upper[piece], inc[piece], ends, p[:1], p[2:], p[1:2], 0.0, 0.0, out)
            prior = 0.0 if from_high else (_lgamma_pdf(p[0], group[0], group[1]) + _lgamma_pdf(p[2], group[4], group[5])
                                           - 0.5 * ((p[1] - group[2]) / group[3]) ** 2)
            return -out[0] - prior

        first = np.array([6.0, 6.0, 0.1]) if from_high else np.array([1.0, 2.0, 0.001])
        with np.errstate(invalid="ignore"):
            subj[:, s] = optimize.minimize(cost, first, method="Powell").x
    for kind in range(3):
        values = subj[kind]
        with np.errstate(invalid="ignore"):
            fit = optimize.minimize(lambda g: -_group_logp(kind, g[0], g[1], values), [values.mean(), values.std() + 0.01],
                                    method="Nelder-Mead")
        group[2 * kind:2 * kind + 2] = fit.x
    return subj, group


def ddm_frame(''')
s=s.replace("samples=10_000, burn=1_000, thin=2, pool=None):","samples=10_000, burn=1_000, thin=2, pool=None, from_high=False):")
s=s.replace("    job = lambda seed: _sample(*arrays, drift, ndt, samples, burn, thin, int(seed) % 2 ** 32)",
"    subj0, group0 = starting_values(arrays, from_high)\n    job = lambda seed: _sample(*arrays, drift, ndt, samples, burn, thin, int(seed) % 2 ** 32, subj0, group0)")
s=s.replace('''"traces": {k: traces[:, :, i] for i, k in enumerate(names)},''','''"traces": {k: traces[:, :, i] for i, k in enumerate(names)}, "subjects": subj, "start": subj0,''')
open(p,'w').write(s)
E
cat > $TMPDIR/t3.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_behav as B, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
T=B.load_behaviour(); F=B.ddm_frame(T); ar=B.ddm_arrays(F)
dr,nd=[int(c) for c in sys.argv[1]]
with ThreadPoolExecutor(3) as e: r=B.fit_hddm(ar,bool(dr),bool(nd),[1,2,3],samples=int(sys.argv[2]),burn=1000,pool=e,from_high=len(sys.argv)>3)
b=r['traces']['b_v']; print(sys.argv[1:],r['dic'],r['dic_pooled'],r['rhat_max'],{k:np.round(v.mean(1),3).tolist() for k,v in r['traces'].items()},B.hdi(b))
o=pd.DataFrame({f'{n}{c}':r['subjects'][c].mean(0)[i] for i,n in enumerate('avt') for c in range(3)},index=F['sub'].unique()).round(2); o[['a_s','v_s','t_s']]=r['start'].T.round(2); print(o.to_string())
E
time timeout 250 $TMPDIR/venv/bin/python $TMPDIR/t3.py 10 7000; date -u
```

```
['10', '7000'] [np.float64(-4771.161436671525), np.float64(-4768.726212056716), np.float64(-4759.31248463391)] -4788.444428827016 1.5382504661694925 {'a': [3.244, 3.252, 3.166], 'a_std': [2.303, 2.331, 2.283], 'v': [3.711, 3.728, 3.636], 'v_std': [1.802, 1.83, 1.804], 't': [0.297, 0.299, 0.301], 't_std': [0.192, 0.192, 0.185], 'b_v': [-0.342, -0.345, -0.345], 'b_t': [0.0, 0.0, 0.0], 'deviance': [-4827.172, -4829.184, -4827.517]} (np.float64(-0.39698242208278706), np.float64(-0.2874448872396622))
      a0     a1    a2    v0    v1    v2    t0    t1    t2   a_s   v_s   t_s
1   3.44   3.51  3.39  4.94  4.98  4.92  0.26  0.25  0.26  1.39  2.37  0.37
4   1.34   1.34  1.34  1.38  1.39  1.39  0.35  0.35  0.35  1.38  1.50  0.36
5   4.77   4.67  4.61  5.42  5.38  5.35  0.22  0.22  0.23  1.46  2.33  0.41
6   1.39   1.39  1.39  2.07  2.07  2.07  0.31  0.31  0.31  1.41  1.95  0.31
7   5.30   5.28  5.25  4.92  4.91  4.90  0.07  0.07  0.07  1.69  2.21  0.29
8   1.57   1.57  1.57  2.17  2.17  2.17  0.61  0.61  0.61  1.54  1.99  0.62
10  1.42   1.42  1.42  1.90  1.90  1.90  0.33  0.33  0.33  1.44  1.84  0.33
12  1.50   1.50  1.50  2.54  2.55  2.54  0.31  0.31  0.31  1.43  2.15  0.31
13  1.53   1.53  1.53  1.88  1.88  1.89  0.33  0.33  0.33  1.54  1.82  0.33
14  1.33   1.34  1.34  2.00  2.01  2.01  0.51  0.51  0.51  1.35  1.91  0.51
17  9.62  10.34  9.90  6.46  6.77  6.60  0.11  0.09  0.10  1.51  2.26  0.59
20  1.56   1.56  1.56  2.04  2.04  2.04  0.41  0.41  0.41  1.55  1.91  0.41
21  1.11   1.10  1.10  1.21  1.21  1.22  0.53  0.53  0.53  1.16  1.47  0.53
22  1.70   1.70  1.70  2.28  2.29  2.29  0.31  0.31  0.31  1.62  2.03  0.31
23  6.07   6.18  6.04  5.83  5.88  5.82  0.16  0.15  0.16  1.66  2.49  0.40
24  1.51   1.50  1.51  2.51  2.50  2.50  0.42  0.42  0.42  1.44  2.13  0.42
26  3.77   3.35  1.59  4.22  4.04  2.59  0.21  0.23  0.35  1.48  2.16  0.36
27  8.34   8.39  8.34  5.52  5.54  5.54  0.08  0.08  0.08  1.80  2.11  0.47
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/src; grep -n -A75 "^class SliceStep" kabuki*/kabuki/steps.py; grep -n -A22 "slice_widths = {" HDDM*/hddm/models/hddm_info.py HDDM*/hddm/models/base.py; grep -n -A45 "class kNormalNormal" kabuki*/kabuki/steps.py | head -60; grep -n -i "group_only_nodes\|slice_widths" HDDM*/hddm/models/hddm_info.py HDDM*/hddm/models/hddm_regression.py
```

```
grep: kabuki*/kabuki/steps.py: No such file or directory
HDDM-1.0.1/hddm/models/hddm_info.py:125:                self.slice_widths = {
HDDM-1.0.1/hddm/models/hddm_info.py-126-                    param: 0.1 for param in self.model_config["params"]
HDDM-1.0.1/hddm/models/hddm_info.py-127-                }
HDDM-1.0.1/hddm/models/hddm_info.py-128-
HDDM-1.0.1/hddm/models/hddm_info.py-129-            self.slice_widths["p_outlier"] = 1.0
HDDM-1.0.1/hddm/models/hddm_info.py-130-        else:
HDDM-1.0.1/hddm/models/hddm_info.py:131:            self.slice_widths = {
HDDM-1.0.1/hddm/models/hddm_info.py-132-                "a": 1,
HDDM-1.0.1/hddm/models/hddm_info.py-133-                "t": 0.01,
HDDM-1.0.1/hddm/models/hddm_info.py-134-                "a_std": 1,
HDDM-1.0.1/hddm/models/hddm_info.py-135-                "t_std": 0.15,
HDDM-1.0.1/hddm/models/hddm_info.py-136-                "sz": 1.1,
HDDM-1.0.1/hddm/models/hddm_info.py-137-                "v": 1.5,
HDDM-1.0.1/hddm/models/hddm_info.py-138-                "st": 0.1,
HDDM-1.0.1/hddm/models/hddm_info.py-139-                "sv": 3,
HDDM-1.0.1/hddm/models/hddm_info.py-140-                "z_trans": 0.2,
HDDM-1.0.1/hddm/models/hddm_info.py-141-                "z": 0.1,
HDDM-1.0.1/hddm/models/hddm_info.py-142-                "p_outlier": 1.0,
HDDM-1.0.1/hddm/models/hddm_info.py-143-                "v_std": 1,
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/fuentes-guerra-2026/exo_eeg.py <<'E'


def ica(x, components=50, seed=0):
    """Infomax components of trials by channels by time. Returns the unmixing matrix (from channels) and the mixing."""
    from picard import picard
    flat = x.transpose(1, 0, 2).reshape(63, -1).astype(np.float64)
    flat = flat[:, ::2]                                     # 125 Hz is enough to estimate 50 components
    flat -= flat.mean(1, keepdims=True)
    values, vectors = np.linalg.eigh(np.cov(flat))
    order = np.argsort(values)[::-1][:components]
    white = (vectors[:, order] / np.sqrt(values[order])).T
    k, w, _ = picard(white @ flat, ortho=False, extended=False, whiten=False, centering=False, max_iter=300, tol=1e-4,
                     random_state=seed)
    unmix = w @ white
    return unmix, np.linalg.pinv(unmix)


def eye_components(x, unmix, names, threshold=EYE_R):
    """Correlation of each component with the blink and horizontal eye movement proxies, and those over threshold."""
    at = {n: i for i, n in enumerate(names)}
    flat = x.transpose(1, 0, 2).reshape(63, -1).astype(np.float64)
    source = unmix @ flat
    proxies = np.stack([(flat[at["Fp1"]] + flat[at["Fp2"]]) / 2, flat[at["F7"]] - flat[at["F8"]]])
    r = np.abs(np.corrcoef(np.vstack([source, proxies]))[:-2, -2:])
    return r, np.flatnonzero((r >= threshold).any(1))


def remove(x, unmix, mix, parts):
    if len(parts) == 0:
        return x
    clean = np.eye(63) - mix[:, parts] @ unmix[parts]
    return np.einsum("ij,njt->nit", clean.astype(np.float32), x, optimize=True)


@nb.njit(cache=False, fastmath=True)
def _loo_time(d, labels):
    """Leave-one-out Mahalanobis distances of every trial at one time point: to the other class minus to its own.
    The covariance is that of all training trials (class means not removed), as get_6 computes it."""
    n, c = d.shape
    out = np.empty(n)
    total = np.zeros(c); sums = np.zeros((2, c)); counts = np.zeros(2)
    for i in range(n):
        for j in range(c):
            total[j] += d[i, j]
            sums[labels[i], j] += d[i, j]
        counts[labels[i]] += 1
    scatter = np.zeros((c, c))
    grand = total / n
    for i in range(n):
        for j in range(c):
            for k in range(j + 1):
                scatter[j, k] += (d[i, j] - grand[j]) * (d[i, k] - grand[k])
    low = np.empty((c, c))
    for i in range(n):
        own = labels[i]
        f = n / (n - 1.0)
        for j in range(c):
            dj = d[i, j] - grand[j]
            for k in range(j + 1):
                low[j, k] = (scatter[j, k] - f * dj * (d[i, k] - grand[k])) / (n - 2.0)
            low[j, j] += 1e-6
        for j in range(c):                                   # Cholesky factor in place
            for k in range(j + 1):
                s = low[j, k]
                for m in range(k):
                    s -= low[j, m] * low[k, m]
                low[j, k] = np.sqrt(s) if j == k else s / low[k, k]
        dist = np.zeros(2)
        for g in range(2):
            y = np.empty(c)
            for j in range(c):
                centre = (sums[g, j] - (d[i, j] if g == own else 0.0)) / (counts[g] - (1 if g == own else 0))
                s = d[i, j] - centre
                for m in range(j):
                    s -= low[j, m] * y[m]
                y[j] = s / low[j, j]
                dist[g] += y[j] * y[j]
        out[i] = np.sqrt(dist[1 - own]) - np.sqrt(dist[own])
    return out


@nb.njit(cache=False)
def decode(d, labels):
    """Mean over trials of the distance difference, at each time. `d` is trials by channels by time (float64)."""
    out = np.empty(d.shape[2])
    for t in range(d.shape[2]):
        out[t] = _loo_time(d[:, :, t].copy(), labels).mean()
    return out


def balanced(groups, rng):
    """Equal numbers of trials drawn without replacement from each group of trial indices, sorted."""
    n = min(len(g) for g in groups)
    return np.sort(np.concatenate([rng.choice(g, n, replace=False) for g in groups]))


def moving_mean(x, ms=100, fs=FS):
    """MATLAB's smoothdata(..., 'movmean', k): a centred window that shrinks at the edges (GA_6)."""
    k = int(round(ms / (1000 / fs)))
    before, after = k // 2, (k - 1) // 2                     # for even k the window holds one more sample before
    n = x.shape[-1]
    total = np.concatenate([np.zeros(x.shape[:-1] + (1,)), np.cumsum(x, -1)], -1)
    lo, hi = np.maximum(np.arange(n) - before, 0), np.minimum(np.arange(n) + after + 1, n)
    return (total[..., hi] - total[..., lo]) / (hi - lo)


def cluster_test(x, times, window, seed, permutations=10_000, alpha=0.05):
    """Clusters of a one-sample test against zero (participants by time), sum of t, null of the largest cluster
    from sign flips. p is one-sided per tail, (count + 1) / (permutations + 1)."""
    inside = (times >= window[0] - 1e-9) & (times <= window[1] + 1e-9)
    y, at = x[:, inside], times[inside]
    n = len(y)
    limit = stats.t.ppf(1 - alpha / 2, n - 1)
    flips = np.random.default_rng(seed).integers(0, 2, (permutations, n)) * 2.0 - 1
    total = flips @ y
    square = (y ** 2).sum(0)
    t_null = total / n / np.sqrt((square - total ** 2 / n) / (n - 1) / n)
    mass = _largest(t_null, limit)
    t = y.mean(0) / (y.std(0, ddof=1) / np.sqrt(n))
    out = []
    for sign, name in ((1, "positive"), (-1, "negative")):
        over = np.concatenate([[0], (sign * t > limit).astype(int), [0]])
        starts, ends = np.flatnonzero(np.diff(over) == 1), np.flatnonzero(np.diff(over) == -1) - 1
        for i, j in zip(starts, ends):
            m = np.abs(t[i:j + 1].sum())
            out.append({"sign": name, "start_ms": at[i] * 1000, "end_ms": at[j] * 1000, "sum_t": sign * m,
                        "p": ((mass[:, 0 if sign > 0 else 1] >= m).sum() + 1) / (permutations + 1)})
    return pd.DataFrame(out, columns=["sign", "start_ms", "end_ms", "sum_t", "p"]).sort_values("p", ignore_index=True)


@nb.njit(cache=False)
def _largest(t, limit):
    out = np.zeros((len(t), 2))
    for i in range(len(t)):
        run = 0.0; side = 0
        for v in t[i]:
            now = 1 if v > limit else -1 if v < -limit else 0
            run = run + abs(v) if now == side and now != 0 else (abs(v) if now else 0.0)
            side = now
            if now:
                k = 0 if now > 0 else 1
                out[i, k] = max(out[i, k], run)
    return out


def seed_of(claim):
    return zlib.crc32(b"fuentes-guerra-2026/" + claim.encode())
E
cat > $TMPDIR/e1.py <<'E'
import sys,time; sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_eeg as E, exo_behav as B, numpy as np
s=int(sys.argv[1]); t=time.time(); f=E.snapshot(); T=B.load_behaviour(); b=T[T['sub']==s]
ev=E.events(f,s); nm=E.channel_names(f,s); print(f'{time.time()-t:.1f} meta'); t=time.time()
raw=E.read_raw(f,s); print(f'{time.time()-t:.1f} raw',raw.shape,np.abs(raw).mean(0).round(0)[:10],np.isnan(raw).sum()); t=time.time()
c=ev[ev.code%10==2]; p=ev[ev.code%10==3]; e=ev[ev.code%10==1]; k=ev[ev.code%10==6]
print(len(c),len(p),len(e),len(k)); 
x,tm=E.epochs(raw,c['sample'].to_numpy(),E.CUE_WINDOW,nm,s); y,tp=E.epochs(raw,p['sample'].to_numpy(),E.PROBE_WINDOW,nm,s); del raw
print(f'{time.time()-t:.1f} epochs',x.shape,y.shape,x.std()); t=time.time()
cc=c.code.to_numpy()-2
print('side match',np.mean(np.isin(cc[:598],E.RIGHT_CUE)==(b.leftRight.to_numpy()[:598]==1)),'cong match',np.mean(np.isin(cc[:598],E.INCONGRUENT)==(b.cueing.to_numpy()[:598]==1)))
o=E.outlyingness(x); print('outl pct',np.percentile(o,[5,25,50,75,90,95,99]).round(1)); keep=o<8
u,m=E.ica(x[keep]); print(f'{time.time()-t:.1f} ica'); t=time.time()
r,parts=E.eye_components(x,u,nm); i=np.argsort(-r.max(1))[:8]; print(dict(zip(i.tolist(),r[i].round(2).tolist())),parts)
xc=E.remove(x,u,m,parts); print('Fp1 std before/after',x[:,0].std(),xc[:,0].std())
for z in (xc,E.bandpass(xc,4,7),E.bandpass(xc,8,30)): print('outl pct',np.percentile(E.outlyingness(z),[5,25,50,75,90,95,99]).round(1))
print(f'{time.time()-t:.1f} rest'); t=time.time()
z=E.baseline(E.lowpass(xc),tm)
img=np.where(b.leftRight==1,b.image_right,b.image_left); an=((img<=900)|((img>=2001)&(img<=2183))|((img>=5001)&(img<=5209))).astype(int)
ix=np.arange(598); g=[ix[(an[:598]==q)&(b.leftRight.to_numpy()[:598]==w)] for q in(0,1) for w in(0,1)]; print([len(q) for q in g])
sel=E.balanced(g,np.random.default_rng(0)); ch=[nm.index(q) for q in E.POSTERIOR]
d=E.decode(z[sel][:,ch].astype(float),an[sel]); t=time.time(); d=E.decode(z[sel][:,ch].astype(float),an[sel]); print(f'{time.time()-t:.1f} decode',d[::25].round(4)); t=time.time()
# check loo vs direct
from scipy.spatial.distance import mahalanobis
D=z[sel][:,ch,200].astype(float); L=an[sel]; v=[]
for q in range(5):
    tr=np.arange(len(D))!=q; C=np.linalg.inv(np.cov(D[tr].T)+1e-6*np.eye(15)); mm=[D[tr&(L==h)].mean(0) for h in(0,1)]
    v.append(mahalanobis(D[q],mm[1-L[q]],C)-mahalanobis(D[q],mm[L[q]],C))
print(np.allclose(v,E._loo_time(D,L)[:5]))
import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
E
OPENBLAS_NUM_THREADS=2 timeout 280 $TMPDIR/venv/bin/python $TMPDIR/e1.py 1; date -u
```

```
2.2 meta
11.4 raw (2587170, 63) [24100. 13925. 21610. 21476. 18854.  8071.  2647.  4547.  6242. 30894.] 0
804 760 804 44
0.2 epochs (804, 63, 500) (760, 63, 625) 10.436399
side match 1.0 cong match 1.0
outl pct [0.8 1.5 2.  2.8 3.6 4.5 7.3]
15.7 ica
{13: [0.01, 0.87], 27: [0.74, 0.1], 40: [0.37, 0.04], 49: [0.05, 0.26], 7: [0.0, 0.25], 10: [0.21, 0.0], 21: [0.2, 0.02], 38: [0.16, 0.02]} [13 27]
Fp1 std before/after 17.449425 12.553385
outl pct [0.7 1.4 2.  2.7 3.6 4.7 8.5]
outl pct [0.4 1.  1.4 1.9 2.4 2.7 3.2]
outl pct [-0.1  0.7  1.4  2.1  2.8  3.4  4.8]
1.4 rest
[148, 152, 150, 148]
0.3 decode [ 0.0022  0.0002  0.0009  0.0054  0.005  -0.0022 -0.0052 -0.0056  0.0083
 -0.0009 -0.0043  0.0064  0.0028  0.0053  0.0054 -0.007   0.0011 -0.0045
 -0.0042 -0.002 ]
True
1.504992 GB
Tue Dec 29 18:34:42 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/src; grep -rln "class SliceStep\|kNormalNormal" --include=*.py . ; grep -n "import.*steps\|steps" -r --include=*.py HDDM*/hddm/models/hddm_info.py | head -5; f=$(grep -rl "class SliceStep(" --include=*.py . | head -1); echo $f; grep -n -A110 "class SliceStep(" $f
```

```
./HDDM-1.0.1/hddm/models/hddm_transformed.py
./HDDM-1.0.1/hddm/models/hddm_info.py
./kabuki-0.6.5/kabuki/tests/test_step_methods.py
./kabuki-0.6.5/kabuki/step_methods.py
7:import kabuki.step_methods as steps
545:                self.mc.use_step_method(steps.kNormalNormal, node)
553:                    steps.SliceStep,
./kabuki-0.6.5/kabuki/step_methods.py
342:class SliceStep(pm.Gibbs):
343-    """
344-    simple slice sampler
345-    """
346-
347-    def __init__(
348-        self, stochastic, width=2, maxiter=200, left=None, verbose=-1, *args, **kwargs
349-    ):
350-        """
351-        Input:
352-            stochastic - stochastic node
353-            width <float> - the initial width of the interval
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fuentes-guerra-2026/exo_behav.py'; s=open(p).read()
a=s.index("@nb.njit(cache=False, nogil=True)\ndef _sample("); b=s.index("def starting_values(")
new='''@nb.njit(cache=False)
def _one(rt, upper, inc, i0, i1, a, t, v, bv, bt):
    """Log likelihood of trials i0 to i1, one participant's (z = 0.5, 5% uniform outliers of density 0.1)."""
    total = 0.0
    if a <= 0:
        return -np.inf
    for i in range(i0, i1):
        ndt = t + bt * inc[i]
        p = 0.0
        if ndt >= 0 and rt[i] >= ndt:
            drift = v + bv * inc[i]
            p = _density(rt[i] - ndt, -drift if upper[i] else drift, a, 0.5)
        total += math.log(p * 0.95 + 0.05 * 0.1)
    return total


@nb.njit(cache=False)
def _logp(which, s, x, rt, upper, inc, start, a, v, t, group, bv, bt):
    """Log posterior terms that contain one node, at the value x. which: 0 a, 1 v, 2 t of participant s;
    3 to 8 the group nodes a, a_std, v, v_std, t, t_std; 9 and 10 the cueing coefficients of v and t."""
    if which == 0:
        prior = _lgamma_pdf(x, group[0], group[1])
        return prior if prior == -np.inf else prior + _one(rt, upper, inc, start[s], start[s + 1], x, t[s], v[s], bv, bt)
    if which == 1:
        return -0.5 * ((x - group[2]) / group[3]) ** 2 + _one(rt, upper, inc, start[s], start[s + 1], a[s], t[s], x, bv, bt)
    if which == 2:
        prior = _lgamma_pdf(x, group[4], group[5])
        return prior if prior == -np.inf else prior + _one(rt, upper, inc, start[s], start[s + 1], a[s], x, v[s], bv, bt)
    if which <= 8:
        kind, j = (which - 3) // 2, (which - 3) % 2
        values = a if kind == 0 else v if kind == 1 else t
        return _group_logp(kind, x if j == 0 else group[2 * kind], x if j == 1 else group[2 * kind + 1], values)
    total = -0.5 * (x / 15) ** 2
    for r in range(len(start) - 1):
        total += _one(rt, upper, inc, start[r], start[r + 1], a[r], t[r], v[r], x if which == 9 else bv, x if which == 10 else bt)
    return total


@nb.njit(cache=False)
def _slice(which, s, value, width, rt, upper, inc, start, a, v, t, group, bv, bt):
    """One update of kabuki's SliceStep: stepping out by `width`, then shrinking."""
    level = _logp(which, s, value, rt, upper, inc, start, a, v, t, group, bv, bt) - np.random.exponential()
    right = value + width * np.random.random()
    left = right - width
    while _logp(which, s, left, rt, upper, inc, start, a, v, t, group, bv, bt) >= level:
        left -= width
    while _logp(which, s, right, rt, upper, inc, start, a, v, t, group, bv, bt) >= level:
        right += width
    while True:
        x = np.random.random() * (right - left) + left
        if _logp(which, s, x, rt, upper, inc, start, a, v, t, group, bv, bt) >= level:
            return x
        if x > value:
            right = x
        else:
            left = x


@nb.njit(cache=False, nogil=True)
def _sample(rt, upper, inc, start, use_v, use_t, n_samples, burn, thin, seed, subj0, group0):
    np.random.seed(seed)
    ns = len(start) - 1
    a = subj0[0].copy(); v = subj0[1].copy(); t = subj0[2].copy()
    group = group0.copy()                                    # a, a_std, v, v_std, t, t_std
    bv = bt = 0.0
    # slice widths of hddm_info.py; the parameters of a regression get 0.05 (hddm_regression.py)
    wa, wv, wt = 1.0, (0.05 if use_v else 1.5), (0.05 if use_t else 0.01)
    group_width = np.array([1.0, 1.0, 0.0, 1.0, wt, 0.15 if not use_t else 1.0])
    keep = (n_samples - burn) // thin
    trace = np.empty((keep, 9)); subj = np.empty((keep, 3, ns))
    kept = 0
    for it in range(n_samples):
        for j in range(6):
            if j == 2:                                       # the mean drift has a normal conditional (kNormalNormal)
                precision = 1 / 9 + ns / group[3] ** 2
                group[2] = (2 / 9 + v.sum() / group[3] ** 2) / precision + np.random.standard_normal() / math.sqrt(precision)
            else:
                group[j] = _slice(3 + j, 0, group[j], group_width[j], rt, upper, inc, start, a, v, t, group, bv, bt)
        for s in range(ns):
            a[s] = _slice(0, s, a[s], wa, rt, upper, inc, start, a, v, t, group, bv, bt)
            v[s] = _slice(1, s, v[s], wv, rt, upper, inc, start, a, v, t, group, bv, bt)
            t[s] = _slice(2, s, t[s], wt, rt, upper, inc, start, a, v, t, group, bv, bt)
        if use_v:
            bv = _slice(9, 0, bv, 0.05, rt, upper, inc, start, a, v, t, group, bv, bt)
        if use_t:
            bt = _slice(10, 0, bt, 0.05, rt, upper, inc, start, a, v, t, group, bv, bt)
        if it >= burn and (it - burn) % thin == 0 and kept < keep:
            ll = 0.0
            for s in range(ns):
                ll += _one(rt, upper, inc, start[s], start[s + 1], a[s], t[s], v[s], bv, bt)
            trace[kept, :6] = group
            trace[kept, 6] = bv; trace[kept, 7] = bt; trace[kept, 8] = -2 * ll
            subj[kept, 0] = a; subj[kept, 1] = v; subj[kept, 2] = t
            kept += 1
    return trace, subj


'''
s=s[:a]+new+s[b:]
s=s.replace("coefficients at group level only (HDDM's default group_only_regressors=True). The sampler is an\n  adaptive random-walk Metropolis within Gibbs, where HDDM uses slice sampling: both draw from the same posterior.",
"coefficients at group level only (HDDM's default group_only_regressors=True), same starting values\n  (find_starting_values) and same sampler (kabuki's SliceStep and its widths).")
open(p,'w').write(s)
t=open('/tmp/claude-1001/t3.py').read().replace("burn=1000","burn=int(sys.argv[2])//4"); open('/tmp/claude-1001/t3.py','w').write(t)
E
grep -n "coefficients at" entries/fuentes-guerra-2026/exo_behav.py
(time timeout 280 $TMPDIR/venv/bin/python $TMPDIR/t3.py 10 1600) 2>&1; date -u
```

```
20:  coefficients at group level only (HDDM's default group_only_regressors=True), same starting values
['10', '1600'] [np.float64(-4760.002657109193), np.float64(-4752.317854152247), np.float64(-4758.270247177731)] -4755.869255591279 1.2038513760266694 {'a': [3.182, 3.119, 3.175], 'a_std': [2.301, 2.232, 2.283], 'v': [3.659, 3.626, 3.671], 'v_std': [1.853, 1.787, 1.809], 't': [0.303, 0.3, 0.304], 't_std': [0.193, 0.182, 0.191], 'b_v': [-0.345, -0.345, -0.346], 'b_t': [0.0, 0.0, 0.0], 'deviance': [-4828.788, -4821.29, -4827.431]} (np.float64(-0.39948013828386875), np.float64(-0.29128374534092055))
       a0     a1    a2    v0    v1    v2    t0    t1    t2   a_s   v_s   t_s
1    3.44   3.70  3.34  4.95  5.09  4.90  0.26  0.24  0.26  1.39  2.37  0.37
4    1.34   1.34  1.34  1.39  1.39  1.39  0.35  0.35  0.35  1.38  1.50  0.36
5    4.81   4.78  4.74  5.46  5.43  5.39  0.21  0.22  0.22  1.46  2.33  0.41
6    1.39   1.39  1.40  2.08  2.07  2.08  0.31  0.31  0.31  1.41  1.95  0.31
7    5.31   5.29  5.38  4.93  4.91  4.96  0.07  0.07  0.07  1.69  2.21  0.29
8    1.58   1.56  1.57  2.18  2.17  2.18  0.61  0.61  0.61  1.54  1.99  0.62
10   1.42   1.42  1.42  1.91  1.90  1.90  0.33  0.33  0.33  1.44  1.84  0.33
12   1.51   1.50  1.50  2.55  2.55  2.55  0.31  0.31  0.31  1.43  2.15  0.31
13   1.52   1.54  1.53  1.88  1.89  1.89  0.33  0.33  0.33  1.54  1.82  0.33
14   1.34   1.33  1.34  2.01  2.01  2.01  0.51  0.51  0.51  1.35  1.91  0.51
17  10.87  10.15  9.95  6.92  6.69  6.65  0.07  0.09  0.10  1.51  2.26  0.59
20   1.56   1.56  1.56  2.04  2.04  2.05  0.41  0.41  0.41  1.55  1.91  0.41
21   1.11   1.10  1.11  1.22  1.21  1.21  0.53  0.53  0.53  1.16  1.47  0.53
22   1.70   1.69  1.70  2.28  2.28  2.29  0.31  0.31  0.31  1.62  2.03  0.31
23   5.61   5.21  6.01  5.67  5.52  5.81  0.18  0.20  0.16  1.66  2.49  0.40
24   1.51   1.50  1.51  2.51  2.50  2.50  0.42  0.42  0.42  1.44  2.13  0.42
26   1.58   1.58  1.58  2.58  2.58  2.57  0.35  0.35  0.35  1.48  2.16  0.36
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/@nb.njit(cache=False, fastmath=False)/@nb.njit(cache=False, error_model="numpy", inline="always")/; s/^@nb.njit(cache=False)$/@nb.njit(cache=False, error_model="numpy")/' entries/fuentes-guerra-2026/exo_behav.py
sed 's/F=B.ddm_frame(T)/F=B.ddm_frame(T,max_rt=None)/; s/print(o.to_string())/print(len(F),o[["a0","a1","a2"]].T.to_string())/' $TMPDIR/t3.py > $TMPDIR/t4.py
(time timeout 280 $TMPDIR/venv/bin/python $TMPDIR/t4.py 10 1000) 2>&1; date -u
```

```
['10', '1000'] [np.float64(-789.9228710299989), np.float64(-792.7605616456486), np.float64(-791.5075846404858)] -788.5576205657467 1.3800442511944353 {'a': [2.265, 2.283, 2.264], 'a_std': [1.281, 1.284, 1.269], 'v': [2.9, 2.887, 2.94], 'v_std': [1.621, 1.621, 1.621], 't': [0.358, 0.359, 0.361], 't_std': [0.146, 0.146, 0.149], 'b_v': [-0.329, -0.329, -0.329], 'b_t': [0.0, 0.0, 0.0], 'deviance': [-858.183, -850.958, -864.706]} (np.float64(-0.38504226683776954), np.float64(-0.26568633566865957))
14000       1     4     5     6     7     8    10    12    13    14    17    20    21    22    23    24    26    27    28    30    31    32    33    34    35
a0  3.07  1.34  4.19  1.36  4.49  1.35  1.4  1.46  1.48  1.29  1.39  1.44  1.13  1.63  5.88  1.39  1.55  1.49  1.33  2.98  2.58  3.60  1.53  2.51  5.69
a1  3.31  1.34  4.15  1.36  4.73  1.35  1.4  1.45  1.48  1.29  1.40  1.44  1.13  1.64  5.53  1.39  1.55  1.49  1.32  3.79  2.53  2.39  1.53  2.32  5.97
a2  2.99  1.34  3.97  1.36  4.69  1.35  1.4  1.47  1.48  1.29  1.39  1.44  1.13  1.64  4.90  1.39  1.55  1.49  1.33  3.28  2.91  3.91  1.52  2.32  6.06

real	0m49.652s
user	2m1.790s
sys	0m0.133s
Tue Dec 29 18:37:52 UTC 2026
```

**Agent**

Behaviour is settled. Next I'm building the full EEG pass over all 25 recordings, at about 30 s per recording across parallel workers.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fuentes-guerra-2026/exo_eeg.py'; s=open(p).read()
s=s.replace('''def ica(x, components=50, seed=0):''','''def ica(x, components=50):''').replace('''    k, w, _ = picard(white @ flat, ortho=False, extended=False, whiten=False, centering=False, max_iter=300, tol=1e-4,
                     random_state=seed)''','''    _, w, _ = picard(white @ flat, ortho=False, extended=False, whiten=False, centering=False, max_iter=300, tol=1e-4,
                     w_init=np.eye(components))              # starts at the identity, as runica does: no random draw''')
s=s.replace('''@nb.njit(cache=False)
def decode(d, labels):
    """Mean over trials of the distance difference, at each time. `d` is trials by channels by time (float64)."""
    out = np.empty(d.shape[2])
    for t in range(d.shape[2]):''','''@nb.njit(cache=False, parallel=True)
def decode(d, labels):
    """Mean over trials of the distance difference, at each time. `d` is trials by channels by time (float64)."""
    out = np.empty(d.shape[2])
    for t in nb.prange(d.shape[2]):''')
s=s.replace('''def balanced(groups, rng):''','''def laplacian(names, order=2, smoothing=1e-5, terms=20):
    """Surface Laplacian by spherical splines (Perrin et al., 1989), as ft_scalpcurrentdensity computes it with the
    order 2 of get_6_cr_topography. Electrode positions from MNE's easycap-M1 template. Channels by channels."""
    import mne
    place = mne.channels.make_standard_montage("easycap-M1").get_positions()["ch_pos"]
    xyz = np.array([place[n] for n in names])
    xyz = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)
    cosine = np.clip(xyz @ xyz.T, -1, 1)
    k = np.arange(1, terms + 1)
    legendre = np.stack([np.polynomial.legendre.Legendre.basis(n)(cosine) for n in k])
    g = np.tensordot((2 * k + 1) / (k * (k + 1.0)) ** order, legendre, 1) / (4 * np.pi)
    h = np.tensordot((2 * k + 1) / (k * (k + 1.0)) ** (order - 1), legendre, 1) / (4 * np.pi)
    inverse = np.linalg.inv(g + smoothing * np.eye(len(names)))
    ones = inverse.sum(0)
    weights = inverse - np.outer(inverse.sum(1), ones) / ones.sum()
    return (h @ weights).astype(np.float32)


KEEP = (-0.25, 1.5)           # get_6: epoch_lat
MAP = (0.07, 0.58)            # 128 to 520 ms with the 50 ms the moving mean needs on each side
PRE_Z = 6.0                   # first rejection, before the ICA (by eye in get_2): only gross outliers


def process(files, sub, eye=(EYE_R, 0.4, 0.8)):
    """One recording: cleaned epochs reduced to what the claims use, and each trial's outlyingness in the three bands."""
    names, table = channel_names(files, sub), events(files, sub)
    cue, probe = table[table.code % 10 == 2], table[table.code % 10 == 3]
    raw = read_raw(files, sub)
    info = {"sub": sub, "samples": len(raw), "nan": int(np.isnan(raw).sum()), "sd_uV": float(np.median(raw[::50].std(0))),
            "digest": zlib.crc32(raw[100_000:110_000].tobytes())}
    x, times = epochs(raw, cue["sample"].to_numpy(), CUE_WINDOW, names, sub)
    y, ptimes = epochs(raw, probe["sample"].to_numpy(), PROBE_WINDOW, names, sub)
    del raw
    first = outlyingness(x) < PRE_Z
    unmix, mix = ica(x[first])
    r, parts = eye_components(x, unmix, names, eye[0])
    info |= {"ica_trials": int(first.sum()), "r_blink": float(r[:, 0].max()), "r_horizontal": float(r[:, 1].max()),
             "removed": parts.tolist(), "removed_n": len(parts),
             "removed_other": [int((r >= e).any(1).sum()) for e in eye[1:]]}
    single = np.flatnonzero(cue.code.to_numpy() < 90)
    post = [names.index(c) for c in POSTERIOR]
    inside = (times >= KEEP[0] - 1e-9) & (times <= KEEP[1] + 1e-9)
    mapped = (times >= MAP[0] - 1e-9) & (times <= MAP[1] + 1e-9)
    finish = lambda z: baseline(lowpass(z), times)
    out = {"info": info, "cue_code": cue.code.to_numpy() - 2, "probe_code": probe.code.to_numpy() - 3, "names": names,
           "times": times[inside], "map_times": times[mapped], "probe_times": ptimes}
    lap = laplacian(names)
    out["laplacian"] = finish(remove(np.einsum("ij,njt->nit", lap, x[single], optimize=True), unmix, mix, parts))[..., mapped]
    for e in eye[1:]:
        out[f"posterior_eye{e}"] = finish(remove(x[single], unmix, mix, np.flatnonzero((r >= e).any(1)))[:, post])[..., inside]
    x = remove(x, unmix, mix, parts)
    out["out_cue"] = np.stack([outlyingness(x), outlyingness(bandpass(x, 4, 7)), outlyingness(bandpass(x, 8, 30))], 1)
    clean = finish(x[single])
    out["posterior"], out["scalp"] = clean[:, post][..., inside], clean[..., mapped]
    del x, clean
    y = remove(y, unmix, mix, parts)
    out["out_probe"] = np.stack([outlyingness(y), outlyingness(bandpass(y, 4, 7)), outlyingness(bandpass(y, 8, 30))], 1)
    out["probe"] = baseline(lowpass(y[:, post].mean(1)), ptimes)
    return out


def threshold_for(outlying, target):
    """The one threshold, for all participants, at which the mean number of trials left is `target`."""
    worst = [o.max(1) for o in outlying]
    lo, hi = 0.0, 50.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if np.mean([(w < mid).sum() for w in worst]) < target else (lo, mid)
    return hi


def balanced(groups, rng):''')
open(p,'w').write(s)
E
cat > $TMPDIR/e2.py <<'E'
import sys,time,pickle,os; sys.path.insert(0,'entries/fuentes-guerra-2026')
os.environ['OPENBLAS_NUM_THREADS']='1'
import exo_eeg as E, numpy as np
from concurrent.futures import ProcessPoolExecutor
subs=[int(q) for q in sys.argv[1].split(',')]
if __name__=='__main__':
    t=time.time(); f=E.snapshot()
    with ProcessPoolExecutor(4) as ex:
        for o in ex.map(E.process,[f]*len(subs),subs):
            print(o['info'],np.percentile(o['out_cue'].max(1),[50,90,98]).round(1),f'{time.time()-t:.0f}s',flush=True)
E
timeout 280 $TMPDIR/venv/bin/python $TMPDIR/e2.py 1,8,21,31; date -u
```

```
{'sub': 1, 'samples': 2587170, 'nan': 0, 'sd_uV': 38303.57421875, 'digest': 2463660635, 'ica_trials': 788, 'r_blink': 0.7386523208305635, 'r_horizontal': 0.8876148806075606, 'removed': [2, 3], 'removed_n': 2, 'removed_other': [2, 1]} [2.3 3.8 6.4] 42s
{'sub': 8, 'samples': 2372070, 'nan': 0, 'sd_uV': 1427.41259765625, 'digest': 763507731, 'ica_trials': 781, 'r_blink': 0.9764355192149793, 'r_horizontal': 0.7077831026614415, 'removed': [1, 3], 'removed_n': 2, 'removed_other': [2, 1]} [ 2.8  5.  10.7] 45s
{'sub': 21, 'samples': 2630030, 'nan': 0, 'sd_uV': 2133.234619140625, 'digest': 2760215930, 'ica_trials': 732, 'r_blink': 0.26591356150859974, 'r_horizontal': 0.09492156113201712, 'removed': [], 'removed_n': 0, 'removed_other': [0, 0]} [ 2.2  7.2 16.1] 45s
{'sub': 31, 'samples': 2928530, 'nan': 0, 'sd_uV': 6298.126953125, 'digest': 2212692146, 'ica_trials': 740, 'r_blink': 0.22650195173857937, 'r_horizontal': 0.41898658340768097, 'removed': [], 'removed_n': 0, 'removed_other': [1, 0]} [ 2.4  5.1 18. ] 45s
Tue Dec 29 18:39:08 UTC 2026
```

**Agent**

Blink components aren't found for participants 21 and 31, likely because drift or bad trials swamp the proxy. I'm testing a band-limited correlation on clean trials, as MNE does for EOG.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fuentes-guerra-2026/exo_eeg.py'; s=open(p).read()
s=s.replace('''    at = {n: i for i, n in enumerate(names)}
    flat = x.transpose(1, 0, 2).reshape(63, -1).astype(np.float64)
    source''','''    at = {n: i for i, n in enumerate(names)}
    flat = bandpass(x, 1, 10).transpose(1, 0, 2).reshape(63, -1).astype(np.float64)
    source''')
s=s.replace("eye_components(x, unmix, names, eye[0])","eye_components(x[first], unmix, names, eye[0])")
s=s.replace('''  F7 minus F8 (horizontal eye movements).''','''  F7 minus F8 (horizontal eye movements), both filtered at 1 to 10 Hz (the band MNE uses to find eye components),
  over the trials the ICA was fitted on. There is no EOG channel.''')
open(p,'w').write(s)
E
cat > $TMPDIR/e3.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/fuentes-guerra-2026')
os.environ['OPENBLAS_NUM_THREADS']='1'
import exo_eeg as E, numpy as np
from concurrent.futures import ProcessPoolExecutor
def go(f,s):
    nm=E.channel_names(f,s); ev=E.events(f,s); raw=E.read_raw(f,s); x,t=E.epochs(raw,ev[ev.code%10==2]['sample'].to_numpy(),E.CUE_WINDOW,nm,s); del raw
    k=E.outlyingness(x)<E.PRE_Z; u,m=E.ica(x[k]); r,p=E.eye_components(x[k],u,nm); L=[]
    for j in (0,1):
        i=np.argsort(-r[:,j])[:4]; L.append([(int(q),round(float(r[q,j]),2),[nm[c] for c in np.argsort(-abs(m[:,q]))[:3]]) for q in i])
    return s,k.sum(),L
if __name__=='__main__':
    f=E.snapshot(); S=[int(q) for q in sys.argv[1].split(',')]
    with ProcessPoolExecutor(4) as ex:
        for s,k,L in ex.map(go,[f]*len(S),S): print(s,k,'BLINK',L[0],'\n      HOR',L[1],flush=True)
E
timeout 280 $TMPDIR/venv/bin/python $TMPDIR/e3.py 21,31,1,33,12,28,4,17; free -g|sed -n 2p; date -u
```

```
21 732 BLINK [(0, 0.97, ['Fp1', 'Fp2', 'AF8']), (22, 0.14, ['Fp1', 'Fp2', 'F7']), (20, 0.14, ['Fp1', 'Fp2', 'AF7']), (49, 0.14, ['P1', 'POz', 'C1'])] 
      HOR [(2, 0.87, ['AF8', 'F8', 'AF7']), (15, 0.22, ['AF8', 'Fp2', 'F8']), (11, 0.15, ['Fp2', 'AF4', 'Fp1']), (5, 0.13, ['F6', 'AF8', 'AF4'])]
31 740 BLINK [(0, 0.95, ['Fp2', 'AF8', 'Fp1']), (8, 0.21, ['FT9', 'FT10', 'FT8']), (1, 0.19, ['Fp1', 'F3', 'F5']), (48, 0.18, ['FT10', 'FT9', 'TP10'])] 
      HOR [(6, 0.75, ['F8', 'F6', 'F7']), (0, 0.5, ['Fp2', 'AF8', 'Fp1']), (24, 0.21, ['F6', 'F8', 'AF8']), (17, 0.21, ['F7', 'Fp1', 'F3'])]
1 788 BLINK [(3, 0.82, ['Fp1', 'Fp2', 'AF7']), (47, 0.31, ['AFz', 'AF4', 'FT9']), (0, 0.29, ['AF7', 'Fp2', 'TP9']), (9, 0.25, ['FT10', 'FT9', 'F7'])] 
      HOR [(2, 0.93, ['AF7', 'F8', 'FT10']), (23, 0.19, ['C3', 'C4', 'C6']), (6, 0.18, ['CP3', 'C5', 'CP5']), (20, 0.16, ['F8', 'FT10', 'Fp2'])]
33 760 BLINK [(1, 0.57, ['F8', 'FT10', 'F6']), (3, 0.54, ['Fp2', 'FT9', 'Fp1']), (2, 0.49, ['FT9', 'AF7', 'F7']), (8, 0.37, ['TP7', 'TP9', 'T7'])] 
      HOR [(2, 0.7, ['FT9', 'AF7', 'F7']), (1, 0.34, ['F8', 'FT10', 'F6']), (8, 0.25, ['TP7', 'TP9', 'T7']), (10, 0.25, ['F8', 'F6', 'F4'])]
12 796 BLINK [(0, 0.99, ['Fp1', 'Fp2', 'AF7']), (14, 0.23, ['AF3', 'Fp2', 'AF8']), (24, 0.13, ['AF7', 'F7', 'T7']), (10, 0.13, ['P2', 'P7', 'C2'])] 
      HOR [(2, 0.87, ['AF7', 'AF8', 'F7']), (46, 0.42, ['AF7', 'F7', 'AF8']), (37, 0.3, ['F7', 'AF8', 'C3']), (35, 0.27, ['FT8', 'F8', 'AF8'])]
28 724 BLINK [(1, 0.94, ['Fp1', 'Fp2', 'AF7']), (0, 0.38, ['Fp1', 'AF7', 'F7']), (24, 0.12, ['AF7', 'F7', 'F5']), (28, 0.1, ['T7', 'FT7', 'Fp1'])] 
      HOR [(24, 0.54, ['AF7', 'F7', 'F5']), (1, 0.5, ['Fp1', 'Fp2', 'AF7']), (3, 0.42, ['FT10', 'F8', 'AF8']), (27, 0.32, ['F8', 'AF8', 'F4'])]
4 749 BLINK [(0, 0.91, ['Fp1', 'AF7', 'Fp2']), (32, 0.39, ['Fp1', 'Fp2', 'AF3']), (7, 0.15, ['Fp1', 'AF7', 'Fp2']), (47, 0.15, ['F3', 'PO7', 'FC6'])] 
      HOR [(2, 0.66, ['FT9', 'F7', 'FT7']), (42, 0.5, ['AF8', 'F8', 'F6']), (0, 0.48, ['
[... 4 more lines not kept]
```

**Agent**

Eye components now separate cleanly, so I'm fixing the threshold at 0.5 with 0.3 and 0.7 as variants. I'm loading the chart guidance before writing the notebooks.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/b4e0aa0a4ff8967ad49543a9b77ef36d/dataviz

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
cat > $TMPDIR/js.py <<'E'
import sys,json; sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_eeg as E, exo_behav as B
from concurrent.futures import ThreadPoolExecutor
f=E.snapshot()
J=dict(zip(B.KEPT,ThreadPoolExecutor(8).map(lambda s: json.loads(E.text(f,E.stem(s)+'eeg.json')),B.KEPT)))
ref=J[1]
for k in ref:
    v={json.dumps(j.get(k)) for j in J.values()}
    if len(v)>1: print(k,{s:j.get(k) for s,j in J.items()})
for s in B.KEPT:
    d=f[E.stem(s)+'eeg.eeg']['size']/252/500
    if abs(d-J[s]['RecordingDuration'])>1: print(s,d,J[s]['RecordingDuration'])
print(len({f[E.stem(s)+'eeg.eeg']['id'] for s in B.KEPT}), sum('derivatives' in k for k in f))
E
$TMPDIR/venv/bin/python $TMPDIR/js.py
```

```
HeadCircumference {1: 56, 4: 56, 5: 58, 6: 56, 7: 58, 8: 54, 10: 58, 12: 56, 13: 58, 14: 58, 17: 56, 20: 58, 21: 56, 22: 56, 23: 58, 24: 56, 26: 58, 27: 54, 28: 54, 30: 56, 31: 56, 32: 58, 33: 60, 34: 56, 35: 56}
RecordingDuration {1: 5174.34, 4: 5634.44, 5: 4863.1, 6: 5014.86, 7: 4895.9, 8: 4744.14, 10: 4849.56, 12: 4708.5, 13: 4760.16, 14: 5497.04, 17: 4937.36, 20: 5133.62, 21: 5260.06, 22: 4868.14, 23: 4901.78, 24: 5005.36, 26: 4776.34, 27: 5032.76, 28: 5055.56, 30: 4822.42, 31: 5857.06, 32: 4997.4, 33: 4728.32, 34: 4639.3, 35: 4854.6}
25 0
```

**Agent calls Bash**

```bash
D=/tmp/claude-1001/bundled-skills/2.1.354/b4e0aa0a4ff8967ad49543a9b77ef36d/dataviz; grep -n -i "blue\|orange\|diverg\|surface\|grid\|ink\|slot" $D/references/palette.md | head -50
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
77:aqua, yellow, magenta) sit below 3:1 contrast on the light surface: the
79:steps sit in the dark band (OKLCH L ~ 0.48-0.70), clear 3:1 on the dark surface,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
92:Default single hue: **blue**, light->dark. When two sequential contexts appear at
93:once, the second takes the next categorical slot's hue (orange), each as its own
105:to recede toward the surface. For an **ordinal** ramp (discrete ordered marks -
106:funnel stages, tiers - validated with `--ordinal`), the step nearest the surface
111:## Diverging pair
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/^EYE_R = 0.6/EYE_R = 0.5/; s/eye=(EYE_R, 0.4, 0.8)/eye=(EYE_R, 0.3, 0.7)/' entries/fuentes-guerra-2026/exo_eeg.py
python3 - <<'E'
p='claims/fuentes-guerra-2026.yaml'; s=open(p).read()
W="  data: elsewhere\n  where: OSF e3gxj (https://osf.io/e3gxj), behavioral_data.zip version 1, SHA-256 b6384a153453\n"
def add(s,cid,txt):
    i=s.index("- id: "+cid+"\n"); j=s.find("\n- id: ",i+5); k=s.find("\nchecks:",i)
    e=j if j!=-1 and j<k else k
    return s[:e+1]+txt+s[e+1:]
for c in ("fig2ab-rt-cueing-effect","fig2cd-accuracy-no-cueing-effect","accuracy-bayes-factor","table1-hddm-model-selection","fig2ef-drift-rate"): s=add(s,c,W)
L="  data: with_inputs\n  depends_on:\n  - behaviour-eeg-link\n"
for c in ("fig3a-animacy-decoding","fig3a-preprobe-decoding","suppl-decoding-by-cue-side","suppl-preprobe-decoding-by-cue-side","fig3b-searchlight-posterior"): s=add(s,c,L)
for c in ("fig4b-early-congruency-erp","fig4b-late-congruency-erp"): s=add(s,c,"  data: with_labels\n  depends_on:\n  - behaviour-eeg-link\n")
link='''- id: behaviour-eeg-link
  kind: link
  statement: The trial tables in the paper's OSF project describe, trial by trial and in order, the trials
    whose triggers are in the EEG recordings of ds007180.
  source: Methods, Data and code availability; trigger codes in the paper's preprocessing script
    get_1_prd_eeg_cutOutAndPreprocess_adapted.m
  criterion: Written by the author of the attempt. Files are matched by participant number (Subject<n> and
    sub-<nn>) and trials by their order over the three runs. For each of the 25 participants, the 804
    encoding triggers are compared with the 804 rows of the trial tables on what both describe, which is
    cueing (congruent, incongruent, neutral), the side of the cue, the background colour of the probed item,
    and whether the trial is a catch trial (trigger 6 in place of 3). The meaning of the codes is the
    script's. Reproduced when every participant has 804 trials in both and at least 99% of the trials agree on
    all four; partially reproduced when that holds for some participants only; not reproduced otherwise. As a
    control, the agreement with every other participant's table is given.
  data: with_labels
'''
i=s.index("checks:\n- date"); s=s[:i]+link+s[i:]
open(p,'w').write(s)
E
git diff --stat; cat > $TMPDIR/l.py <<'E'
import sys; sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_eeg as E, exo_behav as B, numpy as np, pandas as pd
f=E.snapshot(); T=B.load_behaviour()
e=E.events(f,1); b=T[T['sub']==1]; e1=e[e.code%10==1]; 
d=pd.DataFrame({'c':e1.code.to_numpy()-1,'cueing':b.cueing.to_numpy(),'lr':b.leftRight.to_numpy(),'col':b.color.to_numpy(),'loc':b.cueing_location.to_numpy(),'catch':b.catch.to_numpy()})
print(d.groupby(['c','cueing','lr','col','loc']).size())
E
$TMPDIR/venv/bin/python $TMPDIR/l.py
```

```
claims/fuentes-guerra-2026.yaml | 46 +++++++++++++++++++++++++++++++++++++++++
 1 file changed, 46 insertions(+)
c    cueing  lr  col  loc    
10   0.0     0   0.0  left       75
20   0.0     1   1.0  right      76
30   1.0     1   1.0  left       74
40   1.0     0   0.0  right      74
50   0.0     1   0.0  right      77
60   1.0     0   1.0  right      77
70   1.0     1   0.0  left       73
80   0.0     0   1.0  left       72
90   2.0     0   0.0  neutral    52
100  2.0     1   1.0  neutral    52
110  2.0     1   0.0  neutral    51
120  2.0     0   1.0  neutral    51
dtype: int64
[This command modified 1 file you've previously read: claims/fuentes-guerra-2026.yaml. Call Read before editing.]
```

**Agent**

Claims data fields and the link claim are in place. Now the EEG notebook, which I'll run through once on all participants.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fuentes-guerra-2026/exo_eeg.py'; s=open(p).read()
s+='''

# --- the claims' measures over participants ------------------------------------------------------

ANIMATE = ((1, 900), (2001, 2183), (5001, 5209))


def cued_animacy(rows):
    """1 when the image on the cued side is animate, 0 when inanimate (ranges of get_6), for single-cue trials."""
    image = np.where(rows.leftRight == 1, rows.image_right, rows.image_left)
    return np.any([(image >= a) & (image <= b) for a, b in ANIMATE], 0).astype(np.int64)


def draw(person, keep, rng):
    """Balanced draw over animate or inanimate by left or right cue, among the single-cue trials in `keep`."""
    groups = [np.flatnonzero(keep & (person["animate"] == a) & (person["right"] == r)) for a in (1, 0) for r in (0, 1)]
    return balanced(groups, rng)


def decoding_curves(people, keep, seed, data="posterior", by_side=False, rate=FS):
    """Participants by time, and the times: animacy decoding of the cued item, in units of distance."""
    rng = np.random.default_rng(seed)
    rows = []
    for person, k in zip(people, keep):
        x, times = person[data], person["times"]
        if rate != FS:                                       # get_6 resamples to 128 Hz
            x = signal.resample_poly(x, 64, 125, axis=-1, padtype="line")
            times = times[0] + np.arange(x.shape[-1]) / rate
        chosen = draw(person, k, rng)
        parts = [chosen[person["right"][chosen] == r] for r in (0, 1)] if by_side else [chosen]
        rows.append(np.mean([decode(x[p].astype(np.float64), person["animate"][p]) for p in parts], 0))
    return np.array(rows), times


def searchlight(people, keep, seed, data="scalp", by_side_balance=True):
    """Participants by electrodes by time, with the neighbour list of get_6_cr_topography."""
    rng = np.random.default_rng(seed)
    out = []
    for person, k in zip(people, keep):
        names = person["names"]
        if by_side_balance:
            chosen = draw(person, k, rng)
        else:
            chosen = balanced([np.flatnonzero(k & (person["animate"] == a)) for a in (1, 0)], rng)
        x, y = person[data][chosen].astype(np.float64), person["animate"][chosen]
        if data == "laplacian":                              # the 1e-6 on the diagonal is meant for microvolts
            x = x / x.std()
        rows = []
        for i, name in enumerate(names):
            use = [j for j, other in enumerate(names) if j == i or other in NEIGHBOURS[i].split()]
            rows.append(decode(x[:, use], y))
        out.append(rows)
    return np.array(out)


def best_cluster(table, sign, start, end):
    """The cluster of this sign with the smallest p among those that overlap start to end, or None."""
    hit = table[(table.sign == sign) & (table.end_ms >= start) & (table.start_ms <= end)]
    return None if hit.empty else hit.sort_values("p").iloc[0]


def judge(table, sign, start, end, tol_start, tol_end, level=0.05):
    """The criteria's rule for a cluster claim."""
    c = best_cluster(table, sign, start, end)
    if c is None or c.p >= level:
        return "not_reproduced"
    inside = abs(c.start_ms - start) <= tol_start and abs(c.end_ms - end) <= tol_end
    return "reproduced" if inside else "partially_reproduced"
'''
open(p,'w').write(s)
E
mkdir -p $TMPDIR/build; cat > $TMPDIR/build/eeg.py <<'PYEOF'
import nbformat as nbf, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from text_eeg import T
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s,*tags): cells.append(nbf.v4.new_code_cell(s.strip("\n"),metadata={"tags":list(tags)} if tags else {}))
md(T["header"])
code('''
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import json
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import ndimage, stats

import exo_behav as eb
import exo_eeg as ee

pd.set_option("display.width", 200); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#9c9c9c", "font.size": 9,
                     "text.color": "#191919", "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666"})
BLUE, ORANGE = "#257de0", "#f47230"
SEEDS = (0, 1000, 2000, 3000, 4000)
files = ee.snapshot()
trials = eb.load_behaviour()
tables = {s: ee.events(files, s) for s in eb.KEPT}
print(f"{ee.DATASET} {ee.VERSION}: {len(files)} files; trial tables: {trials['sub'].nunique()} participants, {len(trials)} trials")
''')
md("## Data check\n\nFirst the metadata and the triggers, before the recordings are read.")
code('''
people_tsv = pd.read_csv(files["participants.tsv"]["url"], sep="\\t")
deposited = sorted(int(n[4:6]) for n in files if n.endswith("_eeg.eeg"))
print("Participants with a recording:", deposited)
print("Same as the 25 the authors' code keeps:", deposited == eb.KEPT)
print("Sex:", people_tsv.sex.value_counts().to_dict(), " age mean %.2f, SD %.2f (paper: 18 f, 7 m, mean 23, SD 3.15)" % (people_tsv.age.mean(), people_tsv.age.std()))
own = trials[trials.block == 1].groupby("sub").first().loc[eb.KEPT]
print("Age in participants.tsv equals age in the trial tables:", int((own.age.to_numpy() == people_tsv.age.to_numpy()).sum()), "of 25; sex:",
      int((own.gender.str[0].to_numpy() == people_tsv.sex.to_numpy()).sum()), "of 25")
with ThreadPoolExecutor(8) as pool:
    names = dict(zip(eb.KEPT, pool.map(lambda s: ee.channel_names(files, s), eb.KEPT)))
    side = dict(zip(eb.KEPT, pool.map(lambda s: json.loads(ee.text(files, ee.stem(s) + "eeg.json")), eb.KEPT)))
print("Channel lists identical across participants:", len({tuple(v) for v in names.values()}) == 1, "; channels:", len(names[1]))
print("Sampling rate in the sidecars:", {v["SamplingFrequency"] for v in side.values()}, " reference:", {v["EEGReference"] for v in side.values()})
gap = {s: abs(files[ee.stem(s) + "eeg.eeg"]["size"] / 252 / 500 - side[s]["RecordingDuration"]) for s in eb.KEPT}
print("Largest difference between file length at 500 Hz and RecordingDuration: %.3f s" % max(gap.values()))
print("Distinct checksums of the 25 recordings:", len({files[ee.stem(s) + "eeg.eeg"]["id"] for s in eb.KEPT}))
rows = []
for s, e in tables.items():
    kind = e.code % 10
    t1, t2 = e.onset[kind == 1].to_numpy(), e.onset[kind == 2].to_numpy()
    t3 = e.onset[(kind == 3) | (kind == 6)].to_numpy()
    rows.append({"sub": s, "encoding": len(t1), "cue": len(t2), "probe": int((kind == 3).sum()), "catch": int((kind == 6).sum()),
                 "enc_cue_ms_min": 1000 * (t2 - t1).min(), "enc_cue_ms_max": 1000 * (t2 - t1).max(),
                 "cue_probe_ms_min": 1000 * (t3 - t2).min(), "cue_probe_ms_median": 1000 * np.median(t3 - t2), "cue_probe_ms_max": 1000 * (t3 - t2).max()})
timing = pd.DataFrame(rows)
print("\\nTriggers per participant and intervals (Methods: 1500 ms from encoding to cue, 250 to 350 ms from cue to probe):")
print(timing.round(0).astype(int).to_string(index=False))
print("Distinct sequences of trigger codes:", len({tuple(e.code) for e in tables.values()}), "of 25")
''',"sanity")
md(T["check1"])
code('''
readme = ee.text(files, "README")
print("README:"); print(readme)
print("Description of the trigger column in the events sidecar:")
print(json.loads(ee.text(files, ee.stem(1) + "events.json"))["trial_type"])
print("\\nTrigger codes in sub-01 and their counts:")
print(tables[1].code.value_counts().sort_index().to_dict())
words = ("congruent", "cue", "probe", "catch", "anima", "neutral", "left", "right")
everything = readme + json.dumps(json.loads(ee.text(files, ee.stem(1) + "events.json"))) + json.dumps(side[1])
print("\\nWords on the design found in the README and the sidecars:", [w for w in words if w in everything.lower()])
''',"finding-trigger-codes")
code('''
suffixes = sorted({n.split("_", 1)[1] if n.startswith("sub-") else n for n in files})
print("Kinds of file in the snapshot:", suffixes)
print("Columns of the events files:", pd.read_csv(files[ee.stem(1) + "events.tsv"]["url"], sep="\\t").columns.tolist())
print("Files with 'beh' or 'stim' in the name:", [n for n in files if "beh" in n or "stim" in n])
''',"finding-no-behaviour")
code('''
print("Sidecar of sub-01:", {k: side[1][k] for k in ("ManufacturersModelName", "StimulusPresentation")})
print("The same in all 25:", len({json.dumps([v["ManufacturersModelName"], v["StimulusPresentation"]]) for v in side.values()}) == 1)
print("Methods: BrainVision actiCHamp; stimuli presented with PsychoPy v2021.2.3")
''',"finding-sidecar")
md(T["link_intro"])
code('''
def expected_codes(rows):
    """Tens of the trigger code from the trial table, by the key in get_1 (cueing, side of the cue, colour)."""
    key = {(0, 0, 0): 10, (0, 1, 1): 20, (1, 1, 1): 30, (1, 0, 0): 40, (0, 1, 0): 50, (1, 0, 1): 60, (1, 1, 0): 70, (0, 0, 1): 80,
           (2, 0, 0): (90, 120), (2, 1, 1): (100,), (2, 1, 0): (110,), (2, 0, 1): (120,)}
    return key

def attributes_from_triggers(e):
    first = e[e.code % 10 == 1].code.to_numpy() - 1
    last = e[(e.code % 10 == 3) | (e.code % 10 == 6)].code.to_numpy() % 10
    cueing = np.select([np.isin(first, ee.CONGRUENT), np.isin(first, ee.INCONGRUENT)], [0, 1], 2)
    right = np.isin(first, ee.RIGHT_CUE).astype(int)
    orange = np.isin(first, (20, 30, 60, 80)).astype(int)
    return first, cueing, right, orange, (last == 6).astype(int)

def agreement(s, other):
    first, cueing, right, orange, catch = attributes_from_triggers(tables[s])
    b = trials[trials["sub"] == other]
    regular = b.catch.to_numpy() == 0
    single = b.cueing.to_numpy() < 2
    return {"triggers": len(first), "rows": len(b), "cueing": np.mean(cueing == b.cueing.to_numpy()),
            "cue_side": np.mean((right == b.leftRight.to_numpy())[single]), "colour": np.mean((orange == b.color.to_numpy())[single]),
            "catch": np.mean(catch == b.catch.to_numpy()),
            "all": np.mean((cueing == b.cueing.to_numpy()) & (catch == b.catch.to_numpy()) & (~single | ((right == b.leftRight.to_numpy()) & (orange == b.color.to_numpy()))))}

link = pd.DataFrame([{"sub": s, **agreement(s, s)} for s in eb.KEPT])
print(link.round(4).to_string(index=False))
cross = [agreement(s, o)["all"] for s in eb.KEPT for o in eb.KEPT if o != s]
print("\\nAgreement with the other participants' tables, all attributes: median %.3f, largest %.3f" % (np.median(cross), max(cross)))
other = trials[~trials["sub"].isin(eb.KEPT)]["sub"].unique()
print("Largest agreement with the tables of the excluded participants: %.3f" % max(agreement(s, o)["all"] for s in eb.KEPT for o in other))
print("Participants with 804 trials in both and at least 99%% agreement: %d of 25" % ((link.triggers == 804) & (link.rows == 804) & (link["all"] >= 0.99)).sum())
''',"claim:behaviour-eeg-link")
md(T["link"])
md(T["load"])
code('''
started = time.time()
subs = list(eb.KEPT)
if __name__ == "__main__":
    with ProcessPoolExecutor(3) as pool:
        people = list(pool.map(ee.process, [files] * len(subs), subs))
print(f"25 recordings streamed and reduced in {time.time() - started:.0f} s")
for person in people:
    b = trials[(trials["sub"] == person["info"]["sub"]) & (trials.cueing < 2)]
    person["right"] = b.leftRight.to_numpy().astype(int)
    person["animate"] = ee.cued_animacy(b)
    person["catch"] = b.catch.to_numpy().astype(int)
info = pd.DataFrame([p["info"] for p in people])
print(info.drop(columns=["digest"]).round(2).to_string(index=False))
print("\\nMissing samples:", info.nan.sum(), "; distinct pieces of signal (samples 100000 to 110000):", info.digest.nunique(), "of 25")
print("Components removed per participant: mean %.1f, range %d to %d" % (info.removed_n.mean(), info.removed_n.min(), info.removed_n.max()))
''',"sanity")
md(T["rej"])
code('''
def remaining(kept_cue, kept_probe):
    rows = []
    for person, kc, kp in zip(people, kept_cue, kept_probe):
        c, p = person["cue_code"], person["probe_code"]
        rows.append([sum(kc), *(sum(kc & np.isin(c, g)) for g in (ee.CONGRUENT, ee.INCONGRUENT)), sum(kc & (c >= 90)),
                     sum(kp), *(sum(kp & np.isin(p, g)) for g in (ee.CONGRUENT, ee.INCONGRUENT)), sum(kp & (p >= 90))])
    return pd.DataFrame(rows, index=subs, columns=["cue", "cue_con", "cue_inc", "cue_neu", "probe", "probe_con", "probe_inc", "probe_neu"])

z_cue = ee.threshold_for([p["out_cue"] for p in people], 770)
z_probe = ee.threshold_for([p["out_probe"] for p in people], 727)
keep_cue = [p["out_cue"].max(1) < z_cue for p in people]
keep_probe = [p["out_probe"].max(1) < z_probe for p in people]
left = remaining(keep_cue, keep_probe)
print(f"Threshold on the robust z: cue epochs {z_cue:.2f}, probe epochs {z_probe:.2f}")
print("Mean trials left:", left.mean().round(1).to_dict())
print("Paper:            cue 770 (287, 285, 198); probe 727 (267, 268, 192)")
print("Before rejection:", remaining([np.ones(804, bool)] * 25, [np.ones(len(p["probe_code"]), bool) for p in people]).mean().round(1).to_dict())
print(left.to_string())
main = [k[p["cue_code"] < 90] for k, p in zip(keep_cue, people)]              # the single-cue trials
everyone = [np.ones(len(p["right"]), bool) for p in people]
regular = [k & (p["catch"] == 0) for k, p in zip(main, people)]
counts = pd.DataFrame([[np.sum(k & (p["animate"] == a) & (p["right"] == r)) for a in (1, 0) for r in (0, 1)] for k, p in zip(main, people)],
                      columns=["animate left", "animate right", "inanimate left", "inanimate right"], index=subs)
print("\\nTrials per decoding condition, smallest and largest over participants:", counts.min().to_dict(), counts.max().to_dict())
print("Trials used after balancing: mean %.0f, range %d to %d" % ((4 * counts.min(axis=1)).mean(), 4 * counts.min(axis=1).min(), 4 * counts.min(axis=1).max()))
''',"sanity")
md(T["clock_intro"])
code('''
side_curves = []
for person, k in zip(people, main):
    chosen = ee.draw(person, k, np.random.default_rng(ee.seed_of("behaviour-eeg-link")))
    side_curves.append(ee.decode(person["posterior"][chosen].astype(np.float64), person["right"][chosen].astype(np.int64)))
side_curves, times = np.array(side_curves), people[0]["times"]
bins = [(-200, -100), (-100, 0), (0, 50), (50, 100), (100, 150), (150, 200), (200, 300)]
binned = pd.DataFrame({f"{a} to {b}": side_curves[:, (times * 1000 >= a) & (times * 1000 < b)].mean(1) for a, b in bins}, index=subs)
print("Decoding of the side of the cue (distance difference), group mean per window in ms:"); print(binned.mean().round(4).to_string())
base = side_curves[:, times < 0]
late = side_curves[:, (times >= 0.1) & (times < 0.3)].mean(1)
print("\\nPer participant, 100 to 300 ms after the cue: smallest %.3f, largest %.3f; above the largest value before the cue in %d of 25"
      % (late.min(), late.max(), (late > base.max(1)).sum()))
first = [int(round(times[(times >= 0) & (c > b.max())][0] * 1000)) if (c[times >= 0] > b.max()).any() else -1 for c, b in zip(side_curves, base)]
print("First time after the cue above every value before it (ms):", dict(zip(subs, first)))
''',"sanity")
md(T["clock"])
md(T["fig3a_intro"])
code('''
EXP_A = (128, 520, 12.8, 52)
seed = ee.seed_of("fig3a-animacy-decoding")

def show(label, curves, times, window, expected, cluster_seed):
    table = ee.cluster_test(ee.moving_mean(curves, fs=1 / (times[1] - times[0])), times, window, cluster_seed)
    pos = table[table.sign == "positive"].head(4)
    print(f"{label}: " + ("; ".join(f"{r.start_ms:.0f} to {r.end_ms:.0f} ms, sum t {r.sum_t:.1f}, p {r.p:.4f}" for r in pos.itertuples()) or "no positive cluster"))
    print("    outcome at 0.05: %s; at 0.025: %s" % (ee.judge(table, "positive", *expected), ee.judge(table, "positive", *expected, level=0.025)))
    return table

curves = {}
for add in SEEDS:
    curves["main", add], times = ee.decoding_curves(people, main, seed + add)
    table = show(f"main reading, seed +{add}", curves["main", add], times, (0, 0.6), EXP_A, seed + add + 1)
    if add == 0:
        main_table = table
print("\\nAll clusters of the main reading (claim's seed):"); print(main_table.round(4).to_string(index=False))
''',"claim:fig3a-animacy-decoding")
code('''
print("Other readings, claim's seed:")
curves["none", 0], times = ee.decoding_curves(people, everyone, seed)
show("250 Hz, no trial rejected", curves["none", 0], times, (0, 0.6), EXP_A, seed + 1)
curves["128", 0], t128 = ee.decoding_curves(people, main, seed, rate=128)
show("128 Hz, trials rejected", curves["128", 0], t128, (0, 0.6), EXP_A, seed + 1)
curves["128 none", 0], t128 = ee.decoding_curves(people, everyone, seed, rate=128)
show("128 Hz, no trial rejected", curves["128 none", 0], t128, (0, 0.6), EXP_A, seed + 1)
print("\\nVariants:")
curves["regular", 0], times = ee.decoding_curves(people, regular, seed)
show("regular trials only", curves["regular", 0], times, (0, 0.6), EXP_A, seed + 1)
for e in (0.3, 0.7):
    curves[f"eye {e}", 0], times = ee.decoding_curves(people, main, seed, data=f"posterior_eye{e}")
    show(f"eye components at |r| >= {e}", curves[f"eye {e}", 0], times, (0, 0.6), EXP_A, seed + 1)
show("main reading, test over 0 to 1500 ms", curves["main", 0], times, (0, 1.5), EXP_A, seed + 1)

ms = times * 1000
smooth = ee.moving_mean(curves["main", 0])
inside = (ms >= 128) & (ms <= 520)
window_mean = smooth[:, inside].mean(1)
print("\\nMean over 128 to 520 ms (distance x 100): %.3f, SE %.3f, t(24) = %.2f; above zero in %d of 25" %
      (100 * window_mean.mean(), 100 * stats.sem(window_mean), stats.ttest_1samp(window_mean, 0)[0], (window_mean > 0).sum()))
print("Per participant (x 100):", dict(zip(subs, (100 * window_mean).round(2).tolist())))
''',"claim:fig3a-animacy-decoding")
code('''
def band(ax, x, y, colour, label=None):
    m, se = y.mean(0), stats.sem(y, 0)
    ax.fill_between(x, m - se, m + se, color=colour, alpha=0.2, lw=0)
    ax.plot(x, m, color=colour, lw=2, label=label)

fig, ax = plt.subplots(figsize=(6.5, 3))
band(ax, ms, 100 * smooth, BLUE)
ax.axhline(0, color="#9c9c9c", lw=0.8); ax.axvspan(250, 350, color="#e7e7e7", lw=0)
for c in main_table[(main_table.sign == "positive") & (main_table.p < 0.05)].itertuples():
    ax.plot([c.start_ms, c.end_ms], [ax.get_ylim()[0]] * 2, color=BLUE, lw=4, solid_capstyle="butt")
ax.set_xlim(-200, 1000); ax.set_xlabel("Time from the retro-cue (ms); grey: probe onsets"); ax.set_ylabel("Distance difference x 100")
ax.set_title("Animacy decoding of the cued item, mean and SE over 25 participants", fontsize=9, loc="left")
plt.show()
shown = 100 * smooth.mean(0)[(ms >= -200) & (ms <= 1000)]
print("Range of the plotted mean: %.3f to %.3f" % (shown.min(), shown.max()))
''',"claim:fig3a-animacy-decoding")
md(T["fig3a"])
md(T["pre_intro"])
code('''
def preprobe(label, c, times):
    inside = (times >= -1e-9) & (times <= 0.25 + 1e-9)
    out = []
    for name, y in (("smoothed", ee.moving_mean(c, fs=1 / (times[1] - times[0]))), ("unsmoothed", c)):
        m = y[:, inside].mean(1)
        r = stats.ttest_1samp(m, 0)
        out.append(f"{name}: mean x 100 {100 * m.mean():.3f}, t(24) = {r[0]:.3f}, p = {r[1]:.4f}, {(m > 0).sum()} of 25 above zero")
    print(f"{label}\\n    " + "\\n    ".join(out))

for add in SEEDS:
    preprobe(f"main reading, seed +{add}", curves["main", add], times)
preprobe("no trial rejected", curves["none", 0], times)
preprobe("128 Hz", curves["128", 0], t128)
preprobe("128 Hz, no trial rejected", curves["128 none", 0], t128)
for v in ("regular", "eye 0.3", "eye 0.7"):
    preprobe(f"variant, {v}", curves[v, 0], times)
''',"claim:fig3a-preprobe-decoding")
md(T["pre"])
md(T["suppl_intro"])
code('''
EXP_S = (200, 1000, 20, 100)
seed_s = ee.seed_of("suppl-decoding-by-cue-side")
sided = {}
for add in SEEDS:
    sided["main", add], times = ee.decoding_curves(people, main, seed_s + add, by_side=True)
    show(f"main reading, 0 to 1000 ms, seed +{add}", sided["main", add], times, (0, 1.0), EXP_S, seed_s + add + 1)
print()
show("main reading, 0 to 1500 ms", sided["main", 0], times, (0, 1.5), EXP_S, seed_s + 1)
sided["none", 0], times = ee.decoding_curves(people, everyone, seed_s, by_side=True)
sided["128", 0], t128 = ee.decoding_curves(people, main, seed_s, by_side=True, rate=128)
sided["128 none", 0], t128 = ee.decoding_curves(people, everyone, seed_s, by_side=True, rate=128)
for key, t in (("none", times), ("128", t128), ("128 none", t128)):
    for end in (1.0, 1.5):
        show(f"{key}, 0 to {1000 * end:.0f} ms", sided[key, 0], t, (0, end), EXP_S, seed_s + 1)
s_smooth = ee.moving_mean(sided["main", 0])
m = s_smooth[:, (times >= 0.2) & (times <= 1.0)].mean(1)
print("\\nMean over 200 to 1000 ms (x 100): %.3f, SE %.3f, t(24) = %.2f, above zero in %d of 25" % (100 * m.mean(), 100 * stats.sem(m), stats.ttest_1samp(m, 0)[0], (m > 0).sum()))
''',"claim:suppl-decoding-by-cue-side")
md(T["suppl"])
code('''
for add in SEEDS:
    preprobe(f"by cue side, main reading, seed +{add}", sided["main", add], times)
preprobe("no trial rejected", sided["none", 0], times)
preprobe("128 Hz", sided["128", 0], t128)
preprobe("128 Hz, no trial rejected", sided["128 none", 0], t128)
''',"claim:suppl-preprobe-decoding-by-cue-side")
md(T["suppl_pre"])
md(T["search_intro"])
code('''
layout = people[0]["names"]
print("Channel order equals the order the neighbour list assumes (its comments name channels 1, 13, 17, 47, 52, 63 as Fp1, Pz, Oz, POz, CPz, FCz):",
      [layout[i - 1] for i in (1, 13, 17, 47, 52, 63)])
print("Entries of the list that differ from one or two present neighbours:",
      {n: ee.NEIGHBOURS[i] for i, n in enumerate(layout) if n in ee.NEIGHBOURS[i].split() or any(m not in layout for m in ee.NEIGHBOURS[i].split())})
print("Comments of the list that name another channel than the data: 24 'F4' is", layout[23], "; 51 'Pz' is", layout[50])
seed_t = ee.seed_of("fig3b-searchlight-posterior")
post = np.array([n in ee.POSTERIOR for n in layout])
map_times = people[0]["map_times"]
map_ms = map_times * 1000

def judge_map(label, maps, end=520):
    y = ee.moving_mean(maps)
    inside = (map_ms >= 128 - 1e-6) & (map_ms <= end + 1e-6)
    mean = y[..., inside].mean(-1)
    group = mean.mean(0)
    peak = y.mean(0)[:, inside].max(1)
    top = np.argsort(-peak)[:5]
    diff = mean[:, post].mean(1) - mean[:, ~post].mean(1)
    a = group[post].mean() > group[~post].mean() and group[post].mean() > 0
    b = post[top].sum() >= 3
    print(f"{label}: (a) posterior {1000 * group[post].mean():.3f}, other {1000 * group[~post].mean():.3f} (x 1000) -> {a}; paired t(24) = {stats.ttest_1samp(diff, 0)[0]:.2f}, "
          f"p = {stats.ttest_1samp(diff, 0)[1]:.3f}; (b) top five {[layout[i] for i in top]}, {post[top].sum()} posterior -> {b}"
          f" => {'reproduced' if a and b else 'partially_reproduced' if a or b else 'not_reproduced'}")
    return group

started = time.time()
for add in SEEDS:
    maps = ee.searchlight(people, main, seed_t + add)
    group = judge_map(f"main reading, seed +{add}", maps)
    if add == 0:
        main_map = group
        judge_map("    128 to 504 ms", maps, 504)
judge_map("no trial rejected", ee.searchlight(people, everyone, seed_t))
judge_map("code's choices (Laplacian, balanced on animacy alone)", ee.searchlight(people, main, seed_t, "laplacian", False))
print(f"{time.time() - started:.0f} s")
''',"claim:fig3b-searchlight-posterior")
code('''
import mne
place = mne.channels.make_standard_montage("easycap-M1").get_positions()["ch_pos"]
xy = np.array([[place[n][0], place[n][1]] for n in layout])
from matplotlib.colors import LinearSegmentedColormap
diverging = LinearSegmentedColormap.from_list("d", [BLUE, "#efefef", "#d8403c"])
limit = 1000 * np.abs(main_map).max()
fig, ax = plt.subplots(figsize=(4.4, 4))
dots = ax.scatter(xy[:, 0], xy[:, 1], c=1000 * main_map, cmap=diverging, vmin=-limit, vmax=limit, s=170,
                  edgecolors=np.where(post, "#191919", "#c8c8c8"), linewidths=1.2)
for (x, y), n in zip(xy, layout):
    ax.text(x, y, n, ha="center", va="center", fontsize=5)
ax.set_aspect("equal"); ax.axis("off"); fig.colorbar(dots, shrink=0.7, label="Distance difference x 1000")
ax.set_title("Searchlight, 128 to 520 ms; dark rims: the 15 posterior channels", fontsize=9, loc="left")
plt.show()
print("Range of the map (x 1000): %.3f to %.3f" % (1000 * main_map.min(), 1000 * main_map.max()))
print("Map (x 1000), highest first:", {layout[i]: round(1000 * main_map[i], 2) for i in np.argsort(-main_map)})
''',"claim:fig3b-searchlight-posterior")
md(T["search"])
md(T["erp_intro"])
code('''
EARLY, LATE = (136, 284, 13.6, 28.4), (536, 756, 53.6, 75.6)
pt = people[0]["probe_times"]

def waves(keep):
    con = np.array([p["probe"][k & np.isin(p["probe_code"], ee.CONGRUENT)].mean(0) for p, k in zip(people, keep)])
    inc = np.array([p["probe"][k & np.isin(p["probe_code"], ee.INCONGRUENT)].mean(0) for p, k in zip(people, keep)])
    return con, inc

SMOOTH = {"SD 3 samples": 3.0, "FWHM 3 samples": 3 / 2.3548, "none": 0.0}
def smoothed(y, sd):
    return ndimage.gaussian_filter1d(y, sd, axis=-1, mode="nearest") if sd else y

def erp_test(label, keep, sd, cluster_seed, quiet=False):
    con, inc = waves(keep)
    table = ee.cluster_test(smoothed(con - inc, sd), pt, (0, 1.0), cluster_seed)
    verdict = {n: [ee.judge(table, "negative", *e, level=q) for q in (0.05, 0.025)] for n, e in (("early", EARLY), ("late", LATE))}
    if not quiet:
        neg = table[table.sign == "negative"].head(5)
        print(f"{label}: " + "; ".join(f"{r.start_ms:.0f} to {r.end_ms:.0f} ms, sum t {r.sum_t:.1f}, p {r.p:.4f}" for r in neg.itertuples()))
        print("    early: %s, at 0.025 %s; late: %s, at 0.025 %s" % (*verdict["early"], *verdict["late"]))
    return table

keep_all = [np.ones(len(p["probe_code"]), bool) for p in people]
seed_e, seed_l = ee.seed_of("fig4b-early-congruency-erp"), ee.seed_of("fig4b-late-congruency-erp")
erp_table = erp_test("main reading (SD 3 samples)", keep_probe, 3.0, seed_e)
print("\\nAll clusters of the main reading:"); print(erp_table.round(4).to_string(index=False))
print("\\nOther readings:")
for rejected, k in (("trials rejected", keep_probe), ("no trial rejected", keep_all)):
    for name, sd in SMOOTH.items():
        erp_test(f"{rejected}, smoothing {name}", k, sd, seed_e)
print("\\nSeeds of the permutations (early claim), smallest p of a negative cluster overlapping each window:")
for add in SEEDS:
    t = erp_test("", keep_probe, 3.0, seed_e + add, quiet=True)
    print(f"  +{add}:", {n: (lambda c: None if c is None else [round(c.start_ms), round(c.end_ms), round(c.p, 4)])(ee.best_cluster(t, "negative", a, b)) for n, (a, b, _, _) in (("early", EARLY), ("late", LATE))})
con, inc = waves(keep_probe)
for name, (a, b, _, _) in (("early", EARLY), ("late", LATE)):
    m = (con - inc)[:, (pt * 1000 >= a) & (pt * 1000 <= b)].mean(1)
    print(f"Mean difference {a} to {b} ms: {m.mean():.3f} uV, SE {stats.sem(m):.3f}, t(24) = {stats.ttest_1samp(m, 0)[0]:.2f}, below zero in {(m < 0).sum()} of 25")
''',"claim:fig4b-early-congruency-erp")
code('''
fig, axes = plt.subplots(2, 1, figsize=(6.5, 5), sharex=True)
pms = pt * 1000
band(axes[0], pms, smoothed(con, 3.0), BLUE, "congruent"); band(axes[0], pms, smoothed(inc, 3.0), ORANGE, "incongruent")
axes[0].legend(frameon=False); axes[0].set_ylabel("uV"); axes[0].set_title("Probe-locked potential, 15 posterior channels, mean and SE", fontsize=9, loc="left")
band(axes[1], pms, smoothed(con - inc, 3.0), BLUE)
for c in erp_table[erp_table.p < 0.05].itertuples():
    axes[1].plot([c.start_ms, c.end_ms], [axes[1].get_ylim()[0]] * 2, color=BLUE, lw=4, solid_capstyle="butt")
axes[1].set_title("Congruent minus incongruent; bars: clusters with p < 0.05", fontsize=9, loc="left"); axes[1].set_ylabel("uV")
for ax in axes:
    ax.axhline(0, color="#9c9c9c", lw=0.8); ax.axvline(0, color="#9c9c9c", lw=0.8)
axes[1].set_xlim(-200, 1000); axes[1].set_xlabel("Time from the probe (ms)")
plt.show()
seen = (pms >= -200) & (pms <= 1000)
print("Ranges plotted (uV): congruent %.2f to %.2f, incongruent %.2f to %.2f, difference %.2f to %.2f" % (
    con.mean(0)[seen].min(), con.mean(0)[seen].max(), inc.mean(0)[seen].min(), inc.mean(0)[seen].max(), (con - inc).mean(0)[seen].min(), (con - inc).mean(0)[seen].max()))
''',"claim:fig4b-early-congruency-erp")
md(T["early"])
code('''
print("The waves and the test of the early claim, with this claim's seeds:")
for add in SEEDS:
    erp_test(f"main reading, seed +{add}", keep_probe, 3.0, seed_l + add)
for name, sd in SMOOTH.items():
    erp_test(f"no trial rejected, smoothing {name}", keep_all, sd, seed_l)
''',"claim:fig4b-late-congruency-erp")
md(T["late"])
md(T["summary"])
nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
for i,c in enumerate(nb.cells): c["id"]=f"eeg{i:03d}"
nbf.write(nb,"entries/fuentes-guerra-2026/eeg.ipynb")
PYEOF
cat > $TMPDIR/build/text_eeg.py <<'E'
from collections import defaultdict
T=defaultdict(lambda:"TODO")
E
python3 -c "import nbformat" 2>/dev/null || pip list 2>/dev/null | grep -i nbf
PY=$(python3 -c "import nbformat" 2>/dev/null && echo python3 || echo "$TMPDIR/venv/bin/python"); uv pip install -q --python $TMPDIR/venv/bin/python nbformat nbconvert ipykernel pyyaml jsonschema
$TMPDIR/venv/bin/python $TMPDIR/build/eeg.py && ls entries/fuentes-guerra-2026; date -u
```

```
__pycache__
eeg.ipynb
exo_behav.py
exo_eeg.py
Tue Dec 29 18:43:13 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/runnb.py <<'E'
import sys,os,time,nbformat; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MPLBACKEND"]="Agg"
sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_behav as eb
if len(sys.argv)>2 and sys.argv[2]: eb.KEPT=[int(q) for q in sys.argv[2].split(',')]
nb=nbformat.read(sys.argv[1],4); g={'__name__':'__main__'}
for c in nb.cells:
    if c.cell_type!='code': continue
    t=time.time(); print('\n#### ',c['id'],c.metadata.get('tags'),flush=True)
    exec(compile(c.source,c['id'],'exec'),g); print(f'   [{time.time()-t:.1f}s]',flush=True)
import resource; print('GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
timeout 280 $TMPDIR/venv/bin/python $TMPDIR/runnb.py entries/fuentes-guerra-2026/eeg.ipynb 1,4,5 2>&1 | cut -c1-400; date -u
```

```
####  eeg001 None
ds007180 1.0.0: 207 files; trial tables: 33 participants, 26532 trials
   [7.5s]

####  eeg003 ['sanity']
Participants with a recording: [1, 4, 5, 6, 7, 8, 10, 12, 13, 14, 17, 20, 21, 22, 23, 24, 26, 27, 28, 30, 31, 32, 33, 34, 35]
Same as the 25 the authors' code keeps: False
Sex: {'f': 18, 'm': 7}  age mean 22.88, SD 3.15 (paper: 18 f, 7 m, mean 23, SD 3.15)
Traceback (most recent call last):
  File "/tmp/claude-1001/runnb.py", line 9, in <module>
    exec(compile(c.source,c['id'],'exec'),g); print(f'   [{time.time()-t:.1f}s]',flush=True)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "eeg003", line 7, in <module>
ValueError: operands could not be broadcast together with shapes (3,) (25,) 
Tue Dec 29 18:43:28 UTC 2026
```

**Agent calls Bash**

```bash
sed -i "s/^    exec(compile.*/    try: exec(compile(c.source,c['id'],'exec'),g)\n    except Exception as e: import traceback; traceback.print_exc(limit=-3,file=sys.stdout)\n    print(f'   [{time.time()-t:.1f}s]',flush=True)/" $TMPDIR/runnb.py
timeout 280 $TMPDIR/venv/bin/python $TMPDIR/runnb.py entries/fuentes-guerra-2026/eeg.ipynb 1,4,5 2>&1 | sed -n '/eeg003/,$p' | cut -c1-420; date -u
```

```
####  eeg003 ['sanity']
Participants with a recording: [1, 4, 5, 6, 7, 8, 10, 12, 13, 14, 17, 20, 21, 22, 23, 24, 26, 27, 28, 30, 31, 32, 33, 34, 35]
Same as the 25 the authors' code keeps: False
Sex: {'f': 18, 'm': 7}  age mean 22.88, SD 3.15 (paper: 18 f, 7 m, mean 23, SD 3.15)
Traceback (most recent call last):
  File "/tmp/claude-1001/runnb.py", line 9, in <module>
    try: exec(compile(c.source,c['id'],'exec'),g)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "eeg003", line 7, in <module>
ValueError: operands could not be broadcast together with shapes (3,) (25,) 
   [0.2s]

####  eeg005 ['finding-trigger-codes']
README:
Exo-EEG Experiment

Participants: see participants.tsv
Task: exo (see *_eeg.json)
Contact: [removed: an e-mail address]

[... 298 more lines not kept]
```

**Agent**

The EEG pipeline works end to end on three participants. I'm running all 25 now and speeding up the drift model sampler alongside.

**Agent calls Bash**

```bash
cd $TMPDIR/build && python3 - <<'E'
s=open('eeg.py').read()
s=s.replace("ProcessPoolExecutor(3)","ProcessPoolExecutor(4)")
s=s.replace('''print("Per participant (x 100):", dict(zip(subs, (100 * window_mean).round(2).tolist())))
''','''print("Per participant (x 100):", dict(zip(subs, (100 * window_mean).round(2).tolist())))

# reference: the same decoding with the animacy labels shuffled among each participant's trials
null = []
for i in range(20):
    rng = np.random.default_rng(seed + 2 + i)
    fake = [{**p, "animate": rng.permutation(p["animate"])} for p in people]
    c, _ = ee.decoding_curves(fake, main, seed + 2 + i)
    null.append(ee.moving_mean(c)[:, inside].mean(1).mean())
print("Shuffled labels, 20 draws, group mean over 128 to 520 ms (x 100): mean %.3f, range %.3f to %.3f" % (100 * np.mean(null), 100 * min(null), 100 * max(null)))
''')
s=s.replace('''cross = [agreement''','''for s in link["sub"][link["all"] < 1]:
    e, b = attributes_from_triggers(tables[s]), trials[trials["sub"] == s]
    wrong = np.flatnonzero(e[4] != b.catch.to_numpy())
    print(f"sub-{s:02d}: catch differs in trials", [(int(i), "trigger catch" if e[4][i] else "trigger regular", "table catch" if b.catch.iloc[i] else "table regular") for i in wrong][:12])
cross = [agreement''')
open('eeg.py','w').write(s)
E
cd - >/dev/null; $TMPDIR/venv/bin/python $TMPDIR/build/eeg.py
timeout 1500 $TMPDIR/venv/bin/python $TMPDIR/runnb.py entries/fuentes-guerra-2026/eeg.ipynb > $TMPDIR/eeg_full.txt 2>&1; tail -3 $TMPDIR/eeg_full.txt; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/fuentes-guerra-2026/exo_behav.py'; s=open(p).read()
a=s.index('@nb.njit(cache=False, error_model="numpy")\ndef _one('); b=s.index('@nb.njit(cache=False, error_model="numpy", nogil=True)\ndef _sample(') if '@nb.njit(cache=False, error_model="numpy", nogil=True)\ndef _sample(' in s else s.index('@nb.njit(cache=False, nogil=True)\ndef _sample(')
new='''@nb.njit(cache=False, error_model="numpy")
def _one(rt, upper, inc, i0, i1, a, t, v, bv, bt):
    """Log likelihood of trials i0 to i1, one participant's (z = 0.5, 5% uniform outliers of density 0.1)."""
    total = 0.0
    if a <= 0:
        return -np.inf
    for i in range(i0, i1):
        ndt = t + bt * inc[i]
        p = 0.0
        if ndt >= 0 and rt[i] >= ndt:
            drift = v + bv * inc[i]
            p = _density(rt[i] - ndt, -drift if upper[i] else drift, a, 0.5)
        total += math.log(p * 0.95 + 0.05 * 0.1)
    return total


@nb.njit(cache=False, error_model="numpy")
def _fill(rt, inc, i0, i1, a, t, bt, base, x):
    """The part of the density that does not depend on the drift, and the decision time."""
    for i in range(i0, i1):
        ndt = t + bt * inc[i]
        x[i] = rt[i] - ndt
        base[i] = _density(x[i], 0.0, a, 0.5) if ndt >= 0 and x[i] >= 0 else 0.0


@nb.njit(cache=False, error_model="numpy")
def _drift_only(upper, inc, i0, i1, a, v, bv, base, x):
    """_one from the stored part: density(v) = density(0) * exp(-v a w - v^2 x / 2)."""
    total = 0.0
    for i in range(i0, i1):
        drift = v + bv * inc[i]
        signed = -drift if upper[i] else drift
        total += math.log(base[i] * math.exp(-signed * a * 0.5 - drift * drift * x[i] / 2) * 0.95 + 0.05 * 0.1)
    return total


@nb.njit(cache=False, error_model="numpy")
def _logp(which, s, value, rt, upper, inc, start, a, v, t, group, bv, bt, base, x):
    """Log posterior terms that contain one node, at `value`. which: 0 a, 1 v, 2 t of participant s;
    3 to 8 the group nodes a, a_std, v, v_std, t, t_std; 9 and 10 the cueing coefficients of v and t."""
    if which == 0:
        prior = _lgamma_pdf(value, group[0], group[1])
        return prior if prior == -np.inf else prior + _one(rt, upper, inc, start[s], start[s + 1], value, t[s], v[s], bv, bt)
    if which == 1:
        return (-0.5 * ((value - group[2]) / group[3]) ** 2
                + _drift_only(upper, inc, start[s], start[s + 1], a[s], value, bv, base, x))
    if which == 2:
        prior = _lgamma_pdf(value, group[4], group[5])
        return prior if prior == -np.inf else prior + _one(rt, upper, inc, start[s], start[s + 1], a[s], value, v[s], bv, bt)
    if which <= 8:
        kind, j = (which - 3) // 2, (which - 3) % 2
        values = a if kind == 0 else v if kind == 1 else t
        return _group_logp(kind, value if j == 0 else group[2 * kind], value if j == 1 else group[2 * kind + 1], values)
    total = -0.5 * (value / 15) ** 2
    for r in range(len(start) - 1):
        if which == 9:
            total += _drift_only(upper, inc, start[r], start[r + 1], a[r], v[r], value, base, x)
        else:
            total += _one(rt, upper, inc, start[r], start[r + 1], a[r], t[r], v[r], bv, value)
    return total


@nb.njit(cache=False, error_model="numpy")
def _slice(which, s, value, width, rt, upper, inc, start, a, v, t, group, bv, bt, base, x):
    """One update of kabuki's SliceStep: stepping out by `width`, then shrinking."""
    level = _logp(which, s, value, rt, upper, inc, start, a, v, t, group, bv, bt, base, x) - np.random.exponential()
    right = value + width * np.random.random()
    left = right - width
    while _logp(which, s, left, rt, upper, inc, start, a, v, t, group, bv, bt, base, x) >= level:
        left -= width
    while _logp(which, s, right, rt, upper, inc, start, a, v, t, group, bv, bt, base, x) >= level:
        right += width
    while True:
        new = np.random.random() * (right - left) + left
        if _logp(which, s, new, rt, upper, inc, start, a, v, t, group, bv, bt, base, x) >= level:
            return new
        if new > value:
            right = new
        else:
            left = new


'''
rest=s[b:]
rest=rest.replace("group, bv, bt)","group, bv, bt, base, x)")
rest=rest.replace("            v[s] = _slice(1,","            _fill(rt, inc, start[s], start[s + 1], a[s], t[s], bt, base, x)\n            v[s] = _slice(1,")
rest=rest.replace("        if use_v:\n            bv =","        if use_v:\n            for s in range(ns):\n                _fill(rt, inc, start[s], start[s + 1], a[s], t[s], bt, base, x)\n            bv =")
rest=rest.replace("    kept = 0\n","    base = np.zeros(len(rt)); x = np.zeros(len(rt))\n    kept = 0\n",1)
s=s[:a]+new+rest
s=s.replace("_loglik_subjects(*arrays, m[0], m[2], m[1], traces[:, 6].mean(), traces[:, 7].mean(), out)","_loglik_subjects(*arrays, m[0], m[2], m[1], traces[:, 6].mean(), traces[:, 7].mean(), out)")
open(p,'w').write(s)
E
timeout 250 $TMPDIR/venv/bin/python - <<'E'
import sys,time; sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_behav as B, numpy as np
T=B.load_behaviour(); ar=B.ddm_arrays(B.ddm_frame(T)); s0,g0=B.starting_values(ar)
for m in ((1,0),(1,1),(0,1)):
    B._sample(*ar,bool(m[0]),bool(m[1]),4,2,1,1,s0,g0)
    t=time.time(); tr,_=B._sample(*ar,bool(m[0]),bool(m[1]),500,100,2,1,s0,g0); print(m,(time.time()-t)/500,tr.mean(0).round(3),flush=True)
E
date -u
```

```
early: not_reproduced, at 0.025 not_reproduced; late: not_reproduced, at 0.025 not_reproduced
   [0.3s]
GB 2.654356 1.403296
Tue Dec 29 18:52:34 UTC 2026
```

```
(1, 0) 0.019037632942199706 [ 2.697000e+00  1.691000e+00  3.399000e+00  1.584000e+00  3.260000e-01
  1.320000e-01 -3.440000e-01  0.000000e+00 -4.740338e+03]
(1, 1) 0.027567282676696777 [ 2.748000e+00  1.728000e+00  3.296000e+00  1.595000e+00  3.070000e-01
  1.250000e-01 -2.400000e-02  3.700000e-02 -5.032995e+03]
(0, 1) 0.025470217704772948 [ 2.655000e+00  1.657000e+00  3.138000e+00  1.551000e+00  3.180000e-01
  1.220000e-01  0.000000e+00  3.800000e-02 -5.010253e+03]
Tue Dec 29 18:53:19 UTC 2026
```

**Agent**

The drift models match the paper's ordering: models 1 and 3 sit about 270 DIC below model 2, the same gap as Table 1. Now the EEG results.

**Agent calls Bash**

```bash
sed -n '/eeg003/,$p' $TMPDIR/eeg_full.txt | cut -c1-520 | grep -v "^$" | sed -n '1,400p' | awk '!/^Map/' > $TMPDIR/v.txt; sed -n 1,175p $TMPDIR/v.txt
```

```
####  eeg003 ['sanity']
Participants with a recording: [1, 4, 5, 6, 7, 8, 10, 12, 13, 14, 17, 20, 21, 22, 23, 24, 26, 27, 28, 30, 31, 32, 33, 34, 35]
Same as the 25 the authors' code keeps: True
Sex: {'f': 18, 'm': 7}  age mean 22.88, SD 3.15 (paper: 18 f, 7 m, mean 23, SD 3.15)
Age in participants.tsv equals age in the trial tables: 25 of 25; sex: 25 of 25
Channel lists identical across participants: True ; channels: 63
Sampling rate in the sidecars: {500}  reference: {'Cz'}
Largest difference between file length at 500 Hz and RecordingDuration: 0.000 s
Distinct checksums of the 25 recordings: 25
Triggers per participant and intervals (Methods: 1500 ms from encoding to cue, 250 to 350 ms from cue to probe):
 sub  encoding  cue  probe  catch  enc_cue_ms_min  enc_cue_ms_max  cue_probe_ms_min  cue_probe_ms_median  cue_probe_ms_max
   1       804  804    760     44            1532            1534               268                  316               412
   4       804  804    760     44            1532            1534               268                  320               380
   5       804  804    760     44            1532            1546               268                  320               390
   6       804  804    760     44            1532            1534               268                  320               396
   7       804  804    760     44            1532            1816               268                  320               378
   8       804  804    760     44            1532            1534               268                  317               380
  10       804  804    760     44            1532            1534               268                  320               422
  12       804  804    760     44            1532            1534               268                  320               376
  13       804  804    760     44            1530            1534               268                  320               402
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '176,400p' $TMPDIR/v.txt; grep "^Map" $TMPDIR/eeg_full.txt | sed 's/np.float64//g'
```

```
outcome at 0.05: partially_reproduced; at 0.025: partially_reproduced
main reading, seed +3000: 164 to 508 ms, sum t 238.3, p 0.0018
    outcome at 0.05: partially_reproduced; at 0.025: partially_reproduced
main reading, seed +4000: 168 to 488 ms, sum t 204.7, p 0.0024; 136 to 148 ms, sum t 8.4, p 0.1497
    outcome at 0.05: partially_reproduced; at 0.025: partially_reproduced
All clusters of the main reading (claim's seed):
    sign  start_ms  end_ms    sum_t      p
positive     168.0   520.0 267.5667 0.0009
positive     580.0   600.0  13.3337 0.1099
   [11.2s]
####  eeg020 ['claim:fig3a-animacy-decoding']
Other readings, claim's seed:
250 Hz, no trial rejected: 136 to 520 ms, sum t 282.6, p 0.0012; 580 to 600 ms, sum t 13.1, p 0.1234
    outcome at 0.05: reproduced; at 0.025: reproduced
128 Hz, trials rejected: 174 to 518 ms, sum t 136.0, p 0.0010; 580 to 596 ms, sum t 6.6, p 0.1102
    outcome at 0.05: partially_reproduced; at 0.025: partially_reproduced
128 Hz, no trial rejected: 135 to 518 ms, sum t 145.5, p 0.0012; 580 to 596 ms, sum t 6.5, p 0.1234
    outcome at 0.05: reproduced; at 0.025: reproduced
Variants:
regular trials only: 236 to 504 ms, sum t 170.7, p 0.0063
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/beh.py <<'PYEOF'
import nbformat as nbf, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from text_beh import T
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s,*tags): cells.append(nbf.v4.new_code_cell(s.strip("\n"),metadata={"tags":list(tags)} if tags else {}))
md(T["header"])
code('''
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import exo_behav as eb

pd.set_option("display.width", 200); pd.set_option("display.max_columns", 40)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#9c9c9c", "font.size": 9,
                     "text.color": "#191919", "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666"})
BLUE = "#257de0"
seed_of = lambda claim: zlib.crc32(b"fuentes-guerra-2026/" + claim.encode())
trials = eb.load_behaviour()
data = eb.analysed(trials)
right = data[data.responseAcc == 1]
print(len(trials), "trials of", trials["sub"].nunique(), "participants; analysed:", len(data), "regular congruent and incongruent trials of", data["sub"].nunique())
''')
md("## Data check")
code('''
print("Participants without a table:", sorted(set(range(1, 36)) - set(trials["sub"])))
per_run = trials.groupby(["block", "cueing"]).size().unstack(fill_value=0) / trials["sub"].nunique()
print("Trials per participant by run and cueing (0 congruent, 1 incongruent, 2 neutral):"); print(per_run.round(1).to_string())
print("Regular trials per participant in the single-cue runs:", data.groupby("sub").size().unique(), " by cueing:", data.groupby(["sub", "cueing"]).size().unstack().drop_duplicates().to_numpy().tolist())
print("Values of catch in all tables:", trials.catch.value_counts().to_dict(), "; participants with the value 2:", trials[trials.catch == 2]["sub"].unique().tolist())
print("RT (s), analysed trials: min %.3f, median %.3f, max %.3f; missing %d" % (data.response_RT.min(), data.response_RT.median(), data.response_RT.max(), data.response_RT.isna().sum()))
late = data.response_RT >= 1.2
print("RT of 1.2 s or more: %d trials, of which correct %d; exactly 1.2 s: %d; under 200 ms: %d" % (late.sum(), (data[late].responseAcc == 1).sum(), (data.response_RT == 1.2).sum(), (data.response_RT < 0.2).sum()))
print("Values of responseAcc in the analysed trials:", data.responseAcc.value_counts().to_dict())
same = data.respcorr == data.response
print("responseAcc agrees with response == respcorr in %.4f of trials" % ((data.responseAcc == 1) == same).mean())
regular = trials[trials.catch == 0].groupby("sub").responseAcc.mean()
catch = trials[trials.catch > 0].groupby("sub").responseAcc.mean()
passing = [s for s in regular.index if regular[s] >= 0.6 and catch[s] >= 0.6]
print("Participants at 60%% or more on regular and on catch trials (the script's rule): %d; besides the 25 kept: %s; kept but failing: %s"
      % (len(passing), sorted(set(passing) - set(eb.KEPT)), sorted(set(eb.KEPT) - set(passing))))
mismatch = trials[trials["sub"] != trials.subject].groupby("sub").subject.unique().to_dict()
print("Files whose subject column differs from the file name:", {k: v.tolist() for k, v in mismatch.items()})
''',"sanity")
md(T["check"])
md(T["rt_intro"])
code('''
m = eb.cueing_means(right, "rt_ms")
print("Correct trials: %d (congruent %d, incongruent %d)" % (len(right), (right.cueing == 0).sum(), (right.cueing == 1).sum()))
print("Congruent %.1f ms (SD %.1f), incongruent %.1f ms (SD %.1f); effect %.2f ms, SE %.2f, range over participants %.1f to %.1f; negative in %d of 25" % (
    m["congruent"], m["sd_congruent"], m["incongruent"], m["sd_incongruent"], m["effect"], m["se"], m["per_participant"].min(), m["per_participant"].max(), (m["per_participant"] < 0).sum()))
print("Paper: 678 (99), 715 (98), -37 (SE 4.28)")
t = right[(right.rt_ms >= 200) & (right.rt_ms <= 1200)]
v = eb.cueing_means(t, "rt_ms")
print("Variant, RTs of 200 to 1200 ms (%d trials): %.1f, %.1f, effect %.2f, SE %.2f" % (len(t), v["congruent"], v["incongruent"], v["effect"], v["se"]))
print("Per participant (ms):", m["per_participant"].round(0).astype(int).to_dict())
r = stats.ttest_1samp(m["per_participant"], 0)
print("Reference, paired t test over participants: t(24) = %.2f, p = %.2g" % (r[0], r[1]))
''',"claim:fig2ab-rt-cueing-effect")
code('''
started = time.time()
jobs = {"main: lme4's objective": (right, "lme4"), "variant: usual Laplace likelihood": (right, "laplace"), "variant: RTs of 200 to 1200 ms": (t, "lme4")}
with ThreadPoolExecutor(3) as pool:
    fits = dict(zip(jobs, pool.map(lambda j: eb.glmm_inverse_gaussian(j[0].rt_ms, j[0].cueing == 0, j[0]["sub"], j[0].trial, j[1]), jobs.values())))
for name, f in fits.items():
    print(f"{name}: chi2(1) = {f['chi2']:.2f}, p = {f['p']:.2g}, effect {f['effect_ms']:.2f} ms (SE {f['se_ms']:.2f}), AIC {f['AIC']:.1f}, BIC {f['BIC']:.1f}, n {f['n']}")
    print("    SDs (ms): participants %.1f, their slopes %.1f, trials %.1f, their slopes %.1f; smallest eigenvalue of the Hessian %.2g" % (
        f["sd_subject"], f["sd_subject_slope"], f["sd_trial"], f["sd_trial_slope"], f["min_eig_hessian"]))
print("Paper: chi2 = 31.21, p < 0.001, AIC 162799.36, BIC 162866.42")
n = math.exp((162866.42 - 162799.36) / 9 + 2)
print("Trials implied by the paper's BIC minus AIC with 9 parameters: %.0f (range from rounding %.0f to %.0f); here %d. AIC per trial: paper %.4f, here %.4f" % (
    n, n * math.exp(-0.01 / 9), n * math.exp(0.01 / 9), len(right), 162799.36 / n, fits["main: lme4's objective"]["AIC"] / len(right)))
print(f"{time.time() - started:.0f} s")
''',"claim:fig2ab-rt-cueing-effect")
md(T["rt"])
md(T["acc_intro"])
code('''
a = eb.cueing_means(data, "responseAcc")
print("Accuracy: congruent %.4f (SD %.3f), incongruent %.4f (SD %.3f), effect %.4f, SE %.4f; positive in %d of 25, zero in %d" % (
    a["congruent"], a["sd_congruent"], a["incongruent"], a["sd_incongruent"], a["effect"], a["se"], (a["per_participant"] > 0).sum(), (a["per_participant"] == 0).sum()))
print("Paper: 0.90 (0.06), 0.89 (0.07), effect 0.008 (SE 0.004)")
print("Per participant:", a["per_participant"].round(3).to_dict())
cueing = eb.glmm_logit(data.responseAcc, data.cueing == 0, data["sub"])
print("\\nMixed logit model: chi2(1) = %.2f, p = %.4f, log odds effect %.3f, BIC %.2f, n %d, participants' SD %.2f" % (
    cueing["chi2"], cueing["p"], cueing["log_odds_effect"], cueing["BIC"], cueing["n"], cueing["sd_subject"]))
print("Paper: chi2 = 2.12, p = 0.145, BIC 8995.41")
answered = data[data.response_RT < 1.2]
f = eb.glmm_logit(answered.responseAcc, answered.cueing == 0, answered["sub"])
print("Variant without the %d trials at or past the deadline: chi2 = %.2f, p = %.4f, BIC %.2f" % (len(data) - len(answered), f["chi2"], f["p"], f["BIC"]))
r = stats.ttest_1samp(a["per_participant"], 0)
print("Reference, paired t test over participants: t(24) = %.2f, p = %.4f" % (r[0], r[1]))
drop = [eb.glmm_logit(d.responseAcc, d.cueing == 0, d["sub"])["p"] for d in (data[data["sub"] != s] for s in eb.KEPT)]
print("Leaving out one participant at a time: p from %.3f to %.3f, below 0.05 in %d of 25" % (min(drop), max(drop), sum(p < 0.05 for p in drop)))
print("Accuracy per participant: %.3f to %.3f" % (data.groupby("sub").responseAcc.mean().min(), data.groupby("sub").responseAcc.mean().max()))
''',"claim:fig2cd-accuracy-no-cueing-effect")
md(T["acc"])
md(T["bf_intro"])
code('''
null_a = eb.glmm_logit(data.responseAcc, data.cueing == 0, data["sub"], cueing=False)
null_b = eb.glmm_logit(data.responseAcc, data.cueing == 0, data["sub"], cueing=False, random_intercept=False)
for label, null in (("(a) random intercept kept", null_a), ("(b) no predictor and no random effect", null_b)):
    log_bf = (null["BIC"] - cueing["BIC"]) / 2
    print(f"{label}: BIC null {null['BIC']:.2f}, cueing {cueing['BIC']:.2f}, ln BF10 = {log_bf:.3f}, BF10 = {math.exp(log_bf):.4g}")
print("From the paper's chi2 of 2.12 and 14,000 trials: BF10 near %.3f; the paper reports 0.28" % math.exp((2.12 - math.log(14000)) / 2))
print("Number of observations at which chi2 = 2.12 gives BF10 = 0.28: %.0f" % math.exp(2.12 - 2 * math.log(0.28)))
''',"claim:accuracy-bayes-factor")
md(T["bf"])
md(T["ddm_intro"])
code('''
started = time.time()
frame = eb.ddm_frame(trials)
arrays = eb.ddm_arrays(frame)
print("Trials in the model: %d of %d; errors %d" % (len(frame), len(data), (frame.responseAcc != 1).sum()))
seed_v, seed_m = seed_of("fig2ef-drift-rate"), seed_of("table1-hddm-model-selection")
pool = ThreadPoolExecutor(4)

def describe(name, fit, column):
    b = fit["traces"][column]
    low, high = eb.hdi(b)
    a = fit["subjects"][:, :, 0].mean(1)
    print(f"{name}: {column} = {b.mean():.4f}, 95% HDI {low:.3f} to {high:.3f}, posterior SD {b.std():.4f}, per chain {b.mean(1).round(3).tolist()}")
    print(f"    DIC per chain {np.round(fit['dic'], 1).tolist()}, over all chains {fit['dic_pooled']:.1f}; largest R-hat of {column} {fit['rhat'][column]:.3f}, of any parameter {fit['rhat_max']:.2f}")
    print(f"    participants with a mean threshold above 2.5, per chain: {(a > 2.5).sum(1).tolist()}")

model2 = eb.fit_hddm(arrays, True, False, [seed_v + i for i in range(4)], pool=pool)
describe("Model 2 (cueing on drift)", model2, "b_v")
b = model2["traces"]["b_v"]
print("    share of samples below zero: %.4f; paper: b -0.315, HDI -0.369 to -0.264; average effect 0.313, posterior SD 0.028" % (b < 0).mean())
print(f"{time.time() - started:.0f} s")
''',"claim:fig2ef-drift-rate")
code('''
a, v, t0 = (model2["subjects"][:, :, i].mean(1) for i in range(3))
acc = frame.groupby("sub").responseAcc.mean()
show = pd.DataFrame({"accuracy": acc.round(3), "a chain 1": a[0], "a chain 2": a[1], "a chain 3": a[2], "a chain 4": a[3], "v chain 1": v[0], "t chain 1": t0[0]}).round(2)
show["errors the diffusion predicts"] = (1 / (1 + np.exp(v[0] * a[0]))).round(4)
print("Participants' posterior means:"); print(show.to_string())
''',"claim:fig2ef-drift-rate")
code('''
started = time.time()
print("Model 2 under the claim's seed and four more, 3,000 samples, 1,000 of them burn-in:")
short = {}
for add in (0, 1000, 2000, 3000, 4000):
    short[add] = eb.fit_hddm(arrays, True, False, [seed_v + add + i for i in range(4)], samples=3000, pool=pool)
    describe(f"  seed +{add}", short[add], "b_v")
print("\\nVariants (claim's seed, 3,000 samples):")
describe("  started from high thresholds", eb.fit_hddm(arrays, True, False, [seed_v + i for i in range(4)], samples=3000, pool=pool, from_high=True), "b_v")
everything = eb.ddm_arrays(eb.ddm_frame(trials, max_rt=None))
describe("  RTs of 1.2 s and more kept", eb.fit_hddm(everything, True, False, [seed_v + i for i in range(4)], samples=3000, pool=pool), "b_v")
print(f"{time.time() - started:.0f} s")
''',"claim:fig2ef-drift-rate")
code('''
fig, ax = plt.subplots(figsize=(5.5, 2.6))
values = -b.ravel()
ax.hist(values, 80, color=BLUE, alpha=0.8, density=True)
ax.axvline(0.313, color="#191919", lw=1.2); ax.text(0.312, ax.get_ylim()[1] * 0.95, "paper, 0.313", ha="right", va="top", fontsize=8)
ax.set_xlabel("Effect of cueing on drift rate, congruent minus incongruent"); ax.set_ylabel("Posterior density")
plt.show()
print("Range plotted: %.3f to %.3f" % (values.min(), values.max()))
''',"claim:fig2ef-drift-rate")
md(T["ddm"])
md(T["dic_intro"])
code('''
started = time.time()
model1 = eb.fit_hddm(arrays, True, True, [seed_m + i for i in range(4)], pool=pool)
model3 = eb.fit_hddm(arrays, False, True, [seed_m + 4 + i for i in range(4)], pool=pool)
describe("Model 1 (drift and nondecision time)", model1, "b_v"); describe("Model 1", model1, "b_t"); describe("Model 3 (nondecision time)", model3, "b_t")
print(f"{time.time() - started:.0f} s")

def compare(label, dics):
    d1, d2, d3 = dics
    print(f"{label}: DIC {d1:.1f}, {d2:.1f}, {d3:.1f}; model 2 above model 1 by {d2 - d1:.1f}, above model 3 by {d2 - d3:.1f};"
          f" (a) closest to zero: model {np.argmin(np.abs(dics)) + 1}; (b) lowest: model {np.argmin(dics) + 1}")

compare("Last of the four chains (as the code)", [m["dic"][-1] for m in (model1, model2, model3)])
compare("All chains together", [m["dic_pooled"] for m in (model1, model2, model3)])
compare("Paper", [-4078.29, -3806.83, -4079.76])
''',"claim:table1-hddm-model-selection")
code('''
started = time.time()
print("Under the claim's seed and four more, 3,000 samples per chain (model 2 as above):")
for add in (0, 1000, 2000, 3000, 4000):
    m1 = eb.fit_hddm(arrays, True, True, [seed_m + add + i for i in range(4)], samples=3000, pool=pool)
    m3 = eb.fit_hddm(arrays, False, True, [seed_m + add + 4 + i for i in range(4)], samples=3000, pool=pool)
    compare(f"  seed +{add}, last chain", [m["dic"][-1] for m in (m1, short[add], m3)])
    compare(f"  seed +{add}, all chains", [m["dic_pooled"] for m in (m1, short[add], m3)])
print(f"{time.time() - started:.0f} s")
''',"claim:table1-hddm-model-selection")
md(T["dic"])
md(T["summary"])
nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
for i,c in enumerate(nb.cells): c["id"]=f"beh{i:03d}"
nbf.write(nb,"entries/fuentes-guerra-2026/behaviour.ipynb")
PYEOF
cp $TMPDIR/build/text_eeg.py $TMPDIR/build/text_beh.py
$TMPDIR/venv/bin/python $TMPDIR/build/beh.py
timeout 3000 $TMPDIR/venv/bin/python $TMPDIR/runnb.py entries/fuentes-guerra-2026/behaviour.ipynb > $TMPDIR/beh_full.txt 2>&1; date -u; cat $TMPDIR/beh_full.txt
```

```
Tue Dec 29 19:41:44 UTC 2026

####  beh001 None
26532 trials of 33 participants; analysed: 14000 regular congruent and incongruent trials of 25
   [2.7s]

####  beh003 ['sanity']
Participants without a table: [3, 15]
Trials per participant by run and cueing (0 congruent, 1 incongruent, 2 neutral):
cueing    0.0    1.0    2.0
block                      
1       149.5  149.5    0.0
2       149.5  149.5    0.0
3         0.0    0.0  206.0
Regular trials per participant in the single-cue runs: [560]  by cueing: [[280, 280]]
Values of catch in all tables: {0.0: 25080, 1.0: 1446, 2.0: 6} ; participants with the value 2: [5]
RT (s), analysed trials: min 0.314, median 0.684, max 1.217; missing 0
RT of 1.2 s or more: 501 trials, of which correct 11; exactly 1.2 s: 458; under 200 ms: 0
Values of responseAcc in the analysed trials: {1: 12595, 0: 1404, 11: 1}
responseAcc agrees with response == respcorr in 0.8897 of trials
[... 148 more lines not kept]
```

**Agent**

Behaviour ran, but one trial holds `responseAcc` = 11, which leaked into my accuracy numbers. I'm checking that row and how scoring relates to the stored keys before going on.

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import sys; sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_behav as B, numpy as np, pandas as pd
T=B.load_behaviour(); d=B.analysed(T); pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
print(T[T.responseAcc==11].T.to_string())
q=d[(d.responseAcc==1)&(d.response!=d.respcorr)]; print('correct but keys differ',len(q)); print(q.groupby(['respcorr','response']).size().sort_values(ascending=False).head(10))
q=d[(d.responseAcc!=1)&(d.response==d.respcorr)]; print('wrong but keys same',len(q))
print(d[(d.responseAcc==0)].groupby(['respcorr','response'],dropna=False).size().sort_values(ascending=False).head(12), d.response.isna().sum())
for v in (0,1):
    e=d.copy(); e['responseAcc']=e.responseAcc.replace(11,v); m=B.cueing_means(e,'responseAcc'); f=B.glmm_logit(e.responseAcc,e.cueing==0,e['sub']); n=B.glmm_logit(e.responseAcc,e.cueing==0,e['sub'],cueing=False)
    print(v,m['congruent'],m['incongruent'],m['effect'],m['se'],f,np.exp((n['BIC']-f['BIC'])/2))
E
$TMPDIR/venv/bin/python $TMPDIR/q.py; grep -n "responseAcc\|respcorr" $TMPDIR/osf/run_maintask_eeg.py $TMPDIR/osf/myFun.py | head -20
```

```
19391
subject                                                27
age                                                    23
gender                                             female
run                                                     1
trial                                                  95
cueing                                                0.0
color                                                 0.0
catch                                                 0.0
cueing_location                                     right
leftRight                                               1
image_left                                         1567.0
image_right                                         560.0
target                                              560.0
respcorr                                               ls
response                                               dk
responseAcc                                            11
responseRaw                                    ['d', 'k']
response_RTall   [0.8597295574727468, 0.8598730724188499]
response_RT                                       0.85973
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q2.py <<'E'
import sys; sys.path.insert(0,'entries/fuentes-guerra-2026')
import exo_behav as B, numpy as np, pandas as pd
T=B.load_behaviour(); d=B.analysed(T)
d['same']=d.response==d.respcorr; d['ok']=d.responseAcc==1; d['swap']=d.response.map({'ls':'dk','dk':'ls'})==d.respcorr
print(d.groupby(['sub','block'])[['same','swap','ok']].mean().round(3).unstack().pipe(lambda x:x[(x['same']<x['ok']-.02).any(axis=1)]).to_string())
s=d.groupby('sub')[['same','swap','ok']].mean()
b=d[(d.ok!=d.same)]; print(b.groupby('sub').size().to_dict())
x=d[d['sub']==27]; print(x.groupby(['same','swap','responseAcc']).size())
print(x[['trial','block','color','respcorr','response','responseAcc']].iloc[88:100])
# colour-key mapping
print(d[d.same|d.swap].groupby(['sub','color']).response.agg(lambda q:(q=='dk').mean()).unstack().round(2).T.to_string())
print(d.groupby(['sub','color']).respcorr.agg(lambda q:(q=='dk').mean()).unstack().round(2).T.to_string())
# rescored
for nm,acc in (('file, 11 as 1',d.responseAcc.clip(upper=1)),):
    pass
E
$TMPDIR/venv/bin/python $TMPDIR/q2.py
```

```
same          swap            ok       
block      1      2      1      2      1      2
sub                                            
5      0.018  0.029  0.971  0.943  0.975  0.943
12     0.018  0.011  0.896  0.964  0.896  0.964
27     0.046  0.014  0.764  0.861  0.771  0.864
{5: 550, 12: 529, 27: 465}
same   swap   responseAcc
False  False  0               87
              1                1
       True   0                2
              1              452
              11               1
True   False  0               12
              1                5
dtype: int64
       trial  block  color respcorr response  responseAcc
19391     95      1    0.0       ls       dk           11
19392     96      1    1.0       dk       ls            1
19393     97      1    1.0       dk       ls            1
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
D=os.environ['TMPDIR']+'/build/'
p='entries/fuentes-guerra-2026/exo_behav.py'; s=open(p).read()
s=s.replace('''    trials["rt_ms"] = trials.response_RT * 1000
''','''    trials["rt_ms"] = trials.response_RT * 1000
    # responseAcc is 0 or 1 except for one trial of participant 27 that holds 11, read as a mistyped 1: the response
    # is the one scored correct in that participant's other trials (behaviour.ipynb shows it, with the other readings)
    trials["correct"] = trials.responseAcc.isin([1, 11]).astype(int)
''')
s=s.replace('(frame.responseAcc == 1).to_numpy()','(frame.correct == 1).to_numpy()')
open(p,'w').write(s)
b=open(D+'beh.py').read()
b=b.replace('right = data[data.responseAcc == 1]','right = data[data.correct == 1]')
i=b.index('same = data.respcorr == data.response'); j=b.index('regular = trials[trials.catch == 0]')
b=b[:i]+'''odd = trials[~trials.responseAcc.isin([0, 1])]
print("\\\\nTrials with another value of responseAcc:"); print(odd[["sub", "block", "trial", "cueing", "respcorr", "response", "response_RT", "responseAcc"]].to_string(index=False))
swap = data.response.map({"ls": "dk", "dk": "ls"}) == data.respcorr
keys = data.assign(stored=data.response == data.respcorr, opposite=swap).groupby("sub")[["stored", "opposite", "correct"]].mean()
print("\\\\nShare of trials whose response is the stored correct one, the opposite one, and share scored correct:")
print(keys.round(3).T.to_string())
reversed_map = keys.index[keys.opposite > 0.5].tolist()
print("Participants whose correct responses are the opposite of respcorr:", reversed_map)
one = data[data["sub"].isin(reversed_map)]
print("In these, opposite responses scored wrong: %d; stored responses scored correct: %d" % ((swap[one.index] & (one.correct == 0)).sum(), ((one.response == one.respcorr) & (one.correct == 1)).sum()))
''' .replace('\\\\n','\\n')+b[j:]
b=b.replace('regular = trials[trials.catch == 0].groupby("sub").responseAcc.mean()','regular = trials[trials.catch == 0].groupby("sub").correct.mean()').replace('catch = trials[trials.catch > 0].groupby("sub").responseAcc.mean()','catch = trials[trials.catch > 0].groupby("sub").correct.mean()')
b=b.replace('(data[late].responseAcc == 1)','(data[late].correct == 1)')
i=b.index('a = eb.cueing_means(data, "responseAcc")'); k=b[i:]
k=k.replace('"responseAcc"','"correct"').replace('data.responseAcc','data.correct').replace('answered.responseAcc','answered.correct').replace('d.responseAcc','d.correct').replace('"sub").responseAcc','"sub").correct').replace('frame.responseAcc','frame.correct')
k=k.replace('''r = stats.ttest_1samp(a["per''','''for label, y in (("the value 11 read as 0", (data.responseAcc == 1).astype(int)), ("the value 11 taken as a number", data.responseAcc),
                 ("participants with opposite keys rescored by their keys", data.correct.where(~data["sub"].isin(reversed_map), swap.astype(int)))):
    f = eb.glmm_logit(y, data.cueing == 0, data["sub"])
    e = eb.cueing_means(data.assign(y=y), "y")
    print(f"Variant, {label}: effect {e['effect']:.4f}, chi2 = {f['chi2']:.2f}, p = {f['p']:.4f}")
r = stats.ttest_1samp(a["per''',1)
k=k.replace('for add in (0, 1000, 2000, 3000, 4000):\n    short[add] =','for add in (1000, 2000, 3000, 4000):\n    short[add] =').replace('for add in (0, 1000, 2000, 3000, 4000):\n    m1','for add in (1000, 2000, 3000, 4000):\n    m1')
k=k.replace("samples=3000, pool","samples=1500, burn=500, pool").replace("claim's seed and four more, 3,000 samples, 1,000 of them burn-in","four more seeds, 1,500 samples, 500 of them burn-in").replace("(claim's seed, 3,000 samples)","(claim's seed, 1,500 samples)").replace("Under the claim's seed and four more, 3,000 samples per chain (model 2 as above)","Under four more seeds, 1,500 samples per chain (model 2 as above)")
b=b[:i]+k
b=b.replace('''    a = fit["subjects"][:, :, 0].mean(1)
    print''','''    a = fit["subjects"][:, :, 0].mean(1)
    print''')
open(D+'beh.py','w').write(b)
e=open(D+'eeg.py').read()
i=e.index('def expected_codes'); j=e.index('def attributes_from_triggers'); e=e[:i]+e[j:]
e=e.replace('''[(int(i), "trigger catch" if e[4][i] else "trigger regular", "table catch" if b.catch.iloc[i] else "table regular") for i in wrong][:12])''','''[(int(i), f"trigger {e[4][i]}, table {b.catch.iloc[i]:.0f}") for i in wrong])''')
e=e.replace('''print("Distinct sequences''','''gaps = np.concatenate([1000 * (e.onset[e.code % 10 == 3].to_numpy() - e.onset[(e.code % 10 == 2) & np.isin(e.code.shift(-1) % 10, [3])].to_numpy()) for e in tables.values()])
print("Cue to probe, regular trials: %d intervals; over 350 ms %.1f%%, over 370 ms %.1f%%; under 250 ms %d" % (len(gaps), 100 * (gaps > 350.5).mean(), 100 * (gaps > 370.5).mean(), (gaps < 249.5).sum()))
print("Trigger 255 (not in the script's key): %d in all, per participant" % sum((e.code == 255).sum() for e in tables.values()), sorted({int((e.code == 255).sum()) for e in tables.values()}))
print("Distinct sequences''')
i=e.index('base = side_curves[:, times < 0]'); j=e.index("''',\"sanity\")",i)
e=e[:i]+'''rows = []
for person, k in zip(people, main):
    chosen = ee.draw(person, k, np.random.default_rng(ee.seed_of("behaviour-eeg-link")))
    x, y = person["posterior"][chosen].astype(np.float64), person["right"][chosen].astype(np.int64)
    before = ee.decode_trials(x[..., (times >= -0.2) & (times < 0)], y)
    after = ee.decode_trials(x[..., (times >= 0.1) & (times < 0.3)], y)
    rows.append([*stats.ttest_1samp(before, 0), *stats.ttest_1samp(after, 0)])
clock = pd.DataFrame(rows, index=subs, columns=["t before", "p before", "t after", "p after"])
print("\\nOver each participant's trials, mean distance difference from -200 to 0 ms and from 100 to 300 ms, tested against zero:")
print(clock.round(4).T.to_string())
print("p < 0.05 and positive: before the cue in %d of 25, after it in %d of 25; not after it:" % (((clock["p before"] < 0.05) & (clock["t before"] > 0)).sum(), ((clock["p after"] < 0.05) & (clock["t after"] > 0)).sum()),
      clock.index[~((clock["p after"] < 0.05) & (clock["t after"] > 0))].tolist())
'''+e[j:]
open(D+'eeg.py','w').write(e)
p='entries/fuentes-guerra-2026/exo_eeg.py'; s=open(p).read()
s=s.replace('''def balanced(groups, rng):''','''def decode_trials(d, labels):
    """Each trial's distance difference, averaged over the times given."""
    return np.mean([_loo_time(d[:, :, t].copy(), labels) for t in range(d.shape[2])], 0)


def balanced(groups, rng):''')
open(p,'w').write(s)
E
$TMPDIR/venv/bin/python $TMPDIR/build/eeg.py; $TMPDIR/venv/bin/python $TMPDIR/build/beh.py
# quick checks: behaviour without the drift model, and the EEG data checks on three participants
cat > $TMPDIR/quick.py <<'E'
import sys,nbformat
nb=nbformat.read(sys.argv[1],4); lo,hi=int(sys.argv[2]),int(sys.argv[3])
nb.cells=[c for i,c in enumerate(nb.cells) if i<=1 or lo<=i<=hi]; nbformat.write(nb,sys.argv[4])
E
P=$TMPDIR/venv/bin/python; E=entries/fuentes-guerra-2026
$P $TMPDIR/quick.py $E/behaviour.ipynb 0 6 $TMPDIR/b1.ipynb; $P $TMPDIR/quick.py $E/behaviour.ipynb 2 13 $TMPDIR/b2.ipynb; $P $TMPDIR/quick.py $E/eeg.ipynb 0 16 $TMPDIR/e1.ipynb
sed -i "s/ThreadPoolExecutor(3) as pool:/ThreadPoolExecutor(3) as pool:/" $TMPDIR/b2.ipynb
$P - <<'E'
import nbformat,os
p=os.environ['TMPDIR']+'/b2.ipynb'; nb=nbformat.read(p,4); nb.cells=[c for c in nb.cells if 'glmm_inverse' not in c.source]; nbformat.write(nb,p)
E
(timeout 200 $P $TMPDIR/runnb.py $TMPDIR/b2.ipynb > $TMPDIR/b2.txt 2>&1 & timeout 250 $P $TMPDIR/runnb.py $TMPDIR/e1.ipynb 5,10,24 > $TMPDIR/e1.txt 2>&1; wait); cat $TMPDIR/b2.txt | cut -c1-600; grep -v "^$" $TMPDIR/e1.txt | tail -45 | cut -c1-500; grep -n "Cue to\|255\|catch differs" $TMPDIR/e1.txt; date -u
```

```
####  beh001 None
26532 trials of 33 participants; analysed: 14000 regular congruent and incongruent trials of 25
   [2.8s]

####  beh003 ['sanity']
Traceback (most recent call last):
  File "/tmp/claude-1001/runnb.py", line 9, in <module>
    try: exec(compile(c.source,c['id'],'exec'),g)
              ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "beh003", line 11
    print("
          ^
SyntaxError: unterminated string literal (detected at line 11)
   [0.0s]

####  beh006 ['claim:fig2ab-rt-cueing-effect']
Correct trials: 12596 (congruent 6331, incongruent 6265)
Congruent 676.8 ms (SD 100.4), incongruent 714.9 ms (SD 99.3); effect -38.10 ms, SE 4.35, range over participants -78.0 to -0.0; negative in 25 of 25
Paper: 678 (99), 715 (98), -37 (SE 4.28)
Variant, RTs of 200 to 1200 ms (12585 trials): 676.5, 714.3, effect -37.84, SE 4.29
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; python3 - <<'E'
import re
for f in('beh.py','eeg.py'):
    s=open(f).read(); s=re.sub(r'(?<!\\)\\n(?=[A-Z])',r'\\\\n',s) if False else s.replace('print("\\nTrials with','print("\\\\nTrials with').replace('print("\\nShare','print("\\\\nShare').replace('print("\\nOver each','print("\\\\nOver each'); open(f,'w').write(s)
E
cd - >/dev/null; P=$TMPDIR/venv/bin/python; E=entries/fuentes-guerra-2026; $P $TMPDIR/build/eeg.py; $P $TMPDIR/build/beh.py
$P - <<'E'
import nbformat,ast
for n in('behaviour','eeg'):
    for c in nbformat.read(f'entries/fuentes-guerra-2026/{n}.ipynb',4).cells:
        if c.cell_type=='code': ast.parse(c.source)
E
$P $TMPDIR/quick.py $E/behaviour.ipynb 2 11 $TMPDIR/b2.ipynb; $P $TMPDIR/quick.py $E/eeg.ipynb 2 16 $TMPDIR/e1.ipynb
$P - <<'E'
import nbformat,os
p=os.environ['TMPDIR']+'/b2.ipynb'; nb=nbformat.read(p,4); nb.cells=[c for c in nb.cells if 'glmm_inverse' not in c.source]; nbformat.write(nb,p)
E
(timeout 200 $P $TMPDIR/runnb.py $TMPDIR/b2.ipynb > $TMPDIR/b2.txt 2>&1 & timeout 250 $P $TMPDIR/runnb.py $TMPDIR/e1.ipynb 24,10,33 > $TMPDIR/e1.txt 2>&1; wait); grep -v "^$" $TMPDIR/b2.txt | cut -c1-420; grep -A22 "eeg016" $TMPDIR/e1.txt | cut -c1-500; date -u
```

```
####  beh001 None
26532 trials of 33 participants; analysed: 14000 regular congruent and incongruent trials of 25
   [2.8s]
####  beh003 ['sanity']
Participants without a table: [3, 15]
Trials per participant by run and cueing (0 congruent, 1 incongruent, 2 neutral):
cueing    0.0    1.0    2.0
block                      
1       149.5  149.5    0.0
2       149.5  149.5    0.0
3         0.0    0.0  206.0
Regular trials per participant in the single-cue runs: [560]  by cueing: [[280, 280]]
Values of catch in all tables: {0.0: 25080, 1.0: 1446, 2.0: 6} ; participants with the value 2: [5]
RT (s), analysed trials: min 0.314, median 0.684, max 1.217; missing 0
RT of 1.2 s or more: 501 trials, of which correct 11; exactly 1.2 s: 458; under 200 ms: 0
Values of responseAcc in the analysed trials: {1: 12595, 0: 1404, 11: 1}
Trials with another value of responseAcc:
 sub  block  trial  cueing respcorr response  response_RT  responseAcc
  27      1     95     0.0       ls       dk      0.85973           11
Share of trials whose response is the stored correct one, the opposite one, and share scored correct:
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 596,632p tools/entry.py; cat > $TMPDIR/build/text_beh.py <<'E'
T = {}
T["header"] = """
# Fuentes-Guerra Toral et al. (2026): behaviour and drift diffusion models

**Paper.** Exogenously Driven Neural Reactivation of Spatially Matching Visual Working-Memory Contents. *eNeuro*,
[doi:10.1523/eneuro.0076-26.2026](https://doi.org/10.1523/eneuro.0076-26.2026). The claims file was written from the full text in PubMed
Central (PMC13075773) and the scripts in the paper's OSF project.

**Data.** The paper's dataset, [OpenNeuro ds007180](https://openneuro.org/datasets/ds007180/versions/1.0.0), version 1.0.0
(doi:10.18112/openneuro.ds007180.v1.0.0), is the only published snapshot and the one the paper links; it holds EEG and triggers and no
behaviour (`eeg.ipynb` shows its files). The trial tables are in the paper's OSF project, [osf.io/e3gxj](https://osf.io/e3gxj),
`behavioral_data.zip`, version 1 (2025-12-11), SHA-256 `b6384a153453edc835a0ab6cb46427ad44246e1bad8f543c7dfb75adf783aa6b`, which is
checked on loading. The claims of this notebook are tested on those tables alone.

| Claim | Here |
|---|---|
| `fig2ab-rt-cueing-effect` | tested |
| `fig2cd-accuracy-no-cueing-effect` | tested |
| `accuracy-bayes-factor` | tested |
| `fig2ef-drift-rate` | tested |
| `table1-hddm-model-selection` | tested |
| `behaviour-eeg-link` and the seven EEG claims | tested in `eeg.ipynb` |

No claim is blocked. R and HDDM cannot be installed in the registry's locked Python environment (HDDM and PyMC 2 have no wheels and do
not build here), so `exo_behav.py` writes out their models: the objective of lme4's `glmer`, and HDDM's likelihood, priors, starting values
and slice sampler, taken from the source of HDDM 1.0.1 and kabuki 0.6.5.
"""
T["check"] = """
The tables hold what the Methods describe: 299, 299 and 206 trials, 280 regular trials per participant and condition, and the neutral
trials in the third run. The script's rule for excluding participants, applied to the file numbers, keeps the 25 of the paper and also
participant 2, whom the script lists as excluded for behaviour. The file of participant 16 carries the number 2 in its `subject` column.
Pooled under that number, as the script groups them, the two fall below 60% on catch trials and are excluded together; the last line shows it.

In participants 5, 12 and 27 the keys scored correct are the opposite of the stored correct ones (`respcorr`), so `responseAcc` was
changed after the task ran. One of these values is 11, in participant 27, for a response that is scored 1 in that participant's other
trials. It is read here as a mistyped 1 (`correct` in the helper), and the accuracy claim shows the other readings. No response time is
under 200 ms, and trials past the deadline of 1.2 s are scored as errors except for 11.
"""
T["rt_intro"] = """
## `fig2ab-rt-cueing-effect`

> Participants respond faster when the probe tests the item at the cued location (congruent, mean 678 ms) than when it tests the other
> item (incongruent, 715 ms), a cueing effect of -37 ms.

Correct regular trials, untrimmed. The model is the script's M5, `rt ~ cueing + (1 + cueing | subject) + (1 + cueing | trial)`, inverse
Gaussian with identity link and sum contrasts, and a Wald chi-square on cueing with the variance from the Hessian, as `glmer` gives it.
"""
T["rt"] = """
**Result: reproduced.** Responses take 676.8 ms on congruent and 714.9 ms on incongruent trials, and the effect is -38.1 ms (SE 4.35), all within
tolerance. The mixed model gives chi-square 23.1 (p = 1.5e-06) under lme4's objective, against 31.21 in the paper, and a larger value under the
usual Laplace likelihood. Trimming at 200 and 1200 ms gives -37.8 ms. The paper's AIC and BIC imply about 12,722 trials, and the deposited
tables hold 12,596 correct ones, so the paper's model was fitted on slightly different data.
"""
T["acc_intro"] = """
## `fig2cd-accuracy-no-cueing-effect`

> Cueing does not significantly change accuracy, which is high for congruent (0.90) and incongruent (0.89) trials.

`correct ~ cueing + (1 | subject)`, binomial with logit link, Laplace approximation, Wald chi-square on cueing. A claim of absence, judged on this test.
"""
T["acc"] = """
**Result: reproduced, narrowly.** Accuracy is 0.904 and 0.895, the effect 0.0094 (SE 0.0032), all within tolerance, and the test gives
chi-square 3.63, p = 0.057, against 2.12 and 0.145 in the paper. The result rests on how one trial is read: with the value 11 read as 1 or as 0 the p-value is
0.057 or 0.061, and taken as a number it is 0.028. Rescoring participants 5, 12 and 27 by their keys, which changes a few trials, gives 0.047, and leaving out
one participant gives p below 0.05 in 5 of 25 cases. A paired t test over participants, which is not the paper's test, finds the effect (p = 0.007). A small accuracy
advantage for congruent trials is therefore not excluded by these data.
"""
T["bf_intro"] = """
## `accuracy-bayes-factor`

> The Bayes factor for a cueing effect on accuracy (BF10 = 0.28) is moderate evidence for no effect.

BF10 = exp((BIC of the null model minus BIC of the cueing model) / 2), with the model and trials of the accuracy claim, and two readings of the "intercept-only" null model.
"""
T["bf"] = """
**Result: partially reproduced.** With the random intercept kept in the null model, BF10 is 0.052. It favours the null model, but is not 0.28, and by the usual
convention it is strong evidence (below 1/10), not moderate. With no random effect in the null model, BF10 is astronomically large, as the null model then
lacks the differences between participants. The paper's numbers do not agree with each other either: its chi-square of 2.12 with 14,000 trials gives about 0.024, and
0.28 would follow from about 106 observations.
"""
T["ddm_intro"] = """
## `fig2ef-drift-rate`

> Evidence accumulates faster in congruent than in incongruent trials, the drift rate being lower for incongruent trials by about 0.31.

`v ~ C(cueing)` with congruent as reference, responses coded by accuracy, 5% outliers, RTs above 0.2 s and below 1.2 s, four chains of 10,000 samples, 1,000 of them
burn-in, every second kept. One seed per chain, from the claim's seed upwards.
"""
T["ddm"] = """
**Result: partially reproduced.** The drift rate is lower on incongruent trials by about 0.345, and the 95% interval, about -0.40 to -0.29, excludes zero, as in the paper.
The coefficient is within tolerance of -0.315, and the average effect is just outside 0.313 plus or minus 0.028 under every seed. Keeping the trials at the
deadline gives 0.330, inside both tolerances.

The chains do not converge for every parameter: the largest R-hat is above 1.05, though that of the cueing coefficient is close to 1. For about half of the participants, those with few errors, the
posterior sits at very high thresholds, where the diffusion itself predicts almost no errors and the 5% outlier term accounts for the errors made. For participants 24 and 26 both this and an
ordinary solution hold chains. The coefficient is similar in all of them.
"""
T["dic_intro"] = """
## `table1-hddm-model-selection`

> Of three drift diffusion models, in which cueing changes drift rate and nondecision time, drift rate only, or nondecision time only, the authors select the
> drift-rate-only model, whose DIC (-3,806.83) is the closest to zero.

Models 1 and 3 are fitted as model 2 above. The DIC is PyMC 2's: twice the mean deviance minus the deviance at the posterior means.
"""
T["dic"] = """
**Result: partially reproduced.** The order holds and the values do not. Model 2 has the DIC closest to zero, above the other two by about 180 to 300 under every seed, and by about
270 in the paper. All three DICs lie roughly 950 below the paper's, outside the tolerance.

Reading (b), the usual rule and the one in the authors' script, selects model 1 or model 3, never model 2, here and on the paper's own table: a lower DIC is the better fit. In
model 1, where cueing may change both parameters, the effect on drift is about -0.03 with an interval that includes zero, and nondecision time is about 37 ms longer on incongruent trials. On these data the
statement that cueing acts on the drift rate depends on choosing the model with the worst DIC.
"""
T["summary"] = """
## Summary

| Claim | Outcome |
|---|---|
| `fig2ab-rt-cueing-effect` | reproduced |
| `fig2cd-accuracy-no-cueing-effect` | reproduced (assumes the value 11 is a mistyped 1) |
| `accuracy-bayes-factor` | partially reproduced |
| `fig2ef-drift-rate` | partially reproduced |
| `table1-hddm-model-selection` | partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Differences from the paper's method.** The mixed models and the drift diffusion models are this entry's own code for the models of lme4 and HDDM. The runs under four more seeds use 1,500 samples per chain.

**About the data.** The tables on OSF hold one mistyped accuracy value, one file with another participant's number, and three participants whose stored correct keys are reversed. The paper's AIC and BIC imply more
trials than the tables hold.
"""
E
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build/beh.py'; s=open(p).read()
s=s.replace('''{k: v.tolist() for k, v in mismatch.items()})
''','''{k: v.tolist() for k, v in mismatch.items()})
pooled = trials[trials.subject == 2]
print("Files 2 and 16 alone: catch %.3f, %.3f; pooled under subject 2, as the script groups them: regular %.3f, catch %.3f" % (
    catch[2], catch[16], pooled[pooled.catch == 0].correct.mean(), pooled[pooled.catch > 0].correct.mean()))
''')
open(p,'w').write(s)
E
date -u
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/text_eeg.py <<'E'
T = {}
T["header"] = """
# Fuentes-Guerra Toral et al. (2026): EEG decoding and event-related potentials

**Paper.** Exogenously Driven Neural Reactivation of Spatially Matching Visual Working-Memory Contents. *eNeuro*,
[doi:10.1523/eneuro.0076-26.2026](https://doi.org/10.1523/eneuro.0076-26.2026). The claims file was written from the full text in PubMed
Central (PMC13075773) and the scripts in the paper's OSF project.

**Dataset.** [OpenNeuro ds007180](https://openneuro.org/datasets/ds007180/versions/1.0.0), version 1.0.0,
doi:10.18112/openneuro.ds007180.v1.0.0. The paper cites no version; this is the only published snapshot. The recordings are streamed from the
addresses the snapshot pins, and the checksum (`id`) of each recording read is printed with the data check.

**Outside the dataset.** The dataset does not say which image was where, or what the triggers mean. Both come from the paper's OSF project,
[osf.io/e3gxj](https://osf.io/e3gxj): the trial tables (`behavioral_data.zip`, version 1, SHA-256 `b6384a153453...`, checked on loading) and the key to the codes in the
scripts named in the claims file.

| Claim | Here |
|---|---|
| `behaviour-eeg-link` (added by the author of this attempt) | tested |
| `fig3a-animacy-decoding`, `fig3a-preprobe-decoding` | tested |
| `suppl-decoding-by-cue-side`, `suppl-preprobe-decoding-by-cue-side` | tested |
| `fig3b-searchlight-posterior` | tested |
| `fig4b-early-congruency-erp`, `fig4b-late-congruency-erp` | tested |
| the five behavioural claims | tested in `behaviour.ipynb` |

No claim is blocked. The authors chose the independent components and the trials to remove by eye, and their lists are not deposited. The rules used here in
their place are assumptions, described in `exo_eeg.py` and below, and every EEG outcome rests on them.
"""
T["check1"] = """
The 25 participants, their sex and age, the channels, the sampling rate and the length of the recordings agree with the paper and with the trial tables. Every
participant has the 804 trials of the Methods, and no two recordings or trigger sequences are the same. The intervals are longer than the nominal ones: about 1,532 ms from
encoding to cue (nominal 1,500), and from cue to probe up to 426 ms (nominal 250 to 350). No probe comes earlier than 264 ms after the cue, so the interval of 0 to 250 ms is free of probes.
"""
T["link_intro"] = """
## `behaviour-eeg-link`

> The trial tables in the paper's OSF project describe, trial by trial and in order, the trials whose triggers are in the EEG recordings of ds007180.

This is the registry's check, not a finding of the paper. The tens of a code give cueing, side of the cue and colour, by the key in `get_1`, and a final 6 marks a catch trial. For neutral trials
only cueing and catch are compared, as both sides are cued.
"""
T["link"] = """
**Result: reproduced.** All 25 participants have 804 trials in both. Everything agrees in all trials of 24 participants and in 99.0% of the trials of sub-05, where the table codes six catch trials as 2, four of them at a
catch trigger and two a few trials away from one, all in the neutral run. Agreement with any other participant's table is at most 0.36.
"""
T["load"] = """
## Reading the recordings

`exo_eeg.process` streams each recording, cuts the epochs around the cue (-500 to 1,500 ms) and the probe (-500 to 2,000 ms), takes every second sample, replaces the noisy channels the
authors list, removes the eye components and returns the reduced epochs. Components are removed when their time course correlates at 0.5 or more with a blink proxy (Fp1 and Fp2) or a horizontal eye movement proxy (F7 minus F8).
"""
T["rej"] = """
The values are microvolts: large slow drifts in the raw signal, as expected of a recording from DC, and no missing samples. Between one and three components are removed per participant.

**Trials.** A trial is rejected when its variance, in any channel, lies too far above the participant's typical trial, in the unfiltered, 4 to 7 Hz or 8 to 30 Hz data (the three passes of `get_3`). One threshold for all
participants is set so that the mean number of trials left is the paper's 770 for the cue and 727 for the probe. The split over conditions is not fitted, and can be compared with the paper's.
"""
T["clock_intro"] = """
### Do the triggers and the signal share a clock?

The side of the cue should be decodable from posterior channels after the cue and not before it. The labels come from the triggers, so an offset between triggers and signal would move the rise.
"""
T["clock"] = """
The side of the cue is at chance before the cue and in the first 50 ms, and rises between 50 and 150 ms, the latency of a visual response. The last line lists the participants in whom it is not significant on their own trials; for
those the clock is not shown by this check. For the others the signal and the triggers agree.
"""
T["fig3a_intro"] = """
## `fig3a-animacy-decoding`

> After the retro-cue, the animacy of the memorized item at the cued location can be decoded above chance from posterior electrodes, in a cluster from 128 to 520 ms after cue onset.

Main reading: 250 Hz, trials rejected by the rule above, catch trials kept, 100 ms moving mean, cluster test over 0 to 600 ms. The balanced draw of trials takes the claim's seed and the permutations the seed plus 1.
"""
T["fig3a"] = """
**Result: partially reproduced.** Under the main reading animacy is decoded in a significant cluster from 168 to 520 ms (p = 0.0009). The end is the paper's, and the start is 40 ms later than the 128 ms reported, outside the
tolerance of 12.8 ms. Under four more seeds the cluster starts at 164 to 232 ms and ends at 488 to 508 ms, partial each time. Without trial rejection it runs from 136 to 520 ms, inside both tolerances, so the readings differ. The main
reading is adopted because the Methods say trials were rejected and give their number. Decoding at 128 Hz, other thresholds for eye components and regular trials alone all give a significant cluster that starts
late. The mean over 128 to 520 ms is above that of every one of 20 draws with shuffled labels.
"""
T["pre_intro"] = """
## `fig3a-preprobe-decoding`

> Animacy decoding of the cued item is already above chance before the probe, in the mean Mahalanobis distance from 0 to 250 ms after the cue.

The time courses above, averaged from 0 to 250 ms, two-sided one-sample t test. The paper reports t(24) = 2.174, p = 0.0398.
"""
T["pre"] = """
**Result: not reproduced.** The mean is above zero but not at p < 0.05: t(24) = 1.90, p = 0.070 for the smoothed time courses and p = 0.092 for the unsmoothed ones. The five seeds give p from 0.070 to 0.124. The other readings
give the same outcome, the nearest being no trial rejection (p = 0.051). The effect has the direction and roughly the size the paper's t value implies, so this is a borderline result and not evidence of no effect.
"""
T["suppl_intro"] = """
## `suppl-decoding-by-cue-side`

> Animacy decoding holds when it is run separately for left-cue and right-cue trials and then averaged, with a significant cluster from 200 to 1,000 ms after the cue, so cue side does not account for it.

The same decoding within left-cue and within right-cue trials of a balanced draw, averaged. The main window of the test is 0 to 1,000 ms, the other 0 to 1,500 ms.
"""
T["suppl"] = """
**Result: partially reproduced.** Decoding holds when the two sides are analysed apart, so the side of the cue does not explain it. It appears as three significant clusters, 88 to 504, 636 to 836 and 912 to 1,000 ms, and not as one from
200 to 1,000 ms. The other readings and seeds also give several separate clusters in that range, each time partial.

## `suppl-preprobe-decoding-by-cue-side`

> With left-cue and right-cue trials decoded separately and averaged, animacy decoding is also above chance in the preprobe interval.

The time courses of the previous claim, averaged from 0 to 250 ms. The paper reports t(24) = 2.464, p = 0.0211.
"""
T["suppl_pre"] = """
**Result: reproduced, but it depends on the seed.** With the claim's seed t(24) = 2.26, p = 0.033 (unsmoothed 2.17, p = 0.040), and the other readings agree. Of the four other seeds, which draw other trials for balancing, two give p < 0.05
(0.018, 0.008) and two do not (0.085, 0.068).
"""
T["search_intro"] = """
## `fig3b-searchlight-posterior`

> In a searchlight over all electrodes, the decoding of the cued item's animacy comes predominantly from posterior electrodes.

Each electrode with the neighbours in the authors' list. The criterion's two parts: (a) the mean over the 15 posterior channels is above zero and above that of the other 48; (b) at least three of the five electrodes with the
highest peak are among the 15. Cz, the reference, has no data, so four electrodes with Cz as a neighbour have one neighbour fewer or none added; P6 is listed with itself, as in the authors' list.
"""
T["search"] = """
**Result: reproduced.** The mean over 128 to 520 ms is about three times larger at the 15 posterior channels than elsewhere (1.60 against 0.49, times 1000; paired t(24) = 2.24, p = 0.034), and the five highest electrodes are all posterior. Both parts hold under the five seeds, for the
window to 504 ms and without trial rejection. They also hold with the code's choices, a Laplacian and no balance over cue side, where the difference is not significant over participants. The effects are small everywhere, and some central electrodes (C3, C4) are among the higher values.
"""
T["erp_intro"] = """
## `fig4b-early-congruency-erp` and `fig4b-late-congruency-erp`

> Posterior event-related potentials to the probe are less positive for congruent than for incongruent probes in an early cluster, 136 to 284 ms after probe onset.

> A second, later cluster, 536 to 756 ms after probe onset, also shows less positive posterior potentials for congruent than for incongruent probes.

Regular trials, correct and incorrect, baseline -250 to 0 ms, 30 Hz low-pass, mean of the 15 posterior channels. Components come from the cue epochs. The authors' smoothing function is not deposited: a Gaussian with SD of 3
samples is the main reading, a full width at half maximum of 3 samples the other, and no smoothing a variant.
"""
T["early"] = """
**Result (early cluster): reproduced.** The potential is less positive for congruent probes from 136 to 276 ms (p = 0.017), against 136 to 284 ms in the paper. The mean difference over the paper's window is -0.60 uV, below zero in 20 of 25 participants. The kind of smoothing changes the start
to 144 ms at most, and the permutation seed changes nothing. Without any trial rejection there is no negative cluster at all, so the result needs the rejection that the Methods describe.
"""
T["late"] = """
**Result (late cluster): reproduced.** The second cluster runs from 544 to 768 ms (p = 0.007), against 536 to 756 ms, with a mean difference of -0.74 uV over the paper's window, below zero in 19 of 25 participants. All five seeds agree. As for the early cluster, nothing is found
without trial rejection.
"""
T["summary"] = """
## Summary

| Claim | Outcome |
|---|---|
| `behaviour-eeg-link` | reproduced |
| `fig3a-animacy-decoding` | partially reproduced |
| `fig3a-preprobe-decoding` | not reproduced |
| `suppl-decoding-by-cue-side` | partially reproduced |
| `suppl-preprobe-decoding-by-cue-side` | reproduced (depends on the seed) |
| `fig3b-searchlight-posterior` | reproduced |
| `fig4b-early-congruency-erp` | reproduced |
| `fig4b-late-congruency-erp` | reproduced |

All but the first rest on the rules assumed for eye components and rejected trials.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Differences from the paper's method.** Components and trials are chosen by rule and not by eye. Picard replaces runica, with the same likelihood. The decoding runs at 250 Hz, as in the Methods, with 128 Hz, the code's rate, as a reading.

**About the dataset.** The recordings are complete and match the paper's sample and trial counts. The dataset holds no behaviour and does not say which image was shown where, so the decoding cannot be repeated from it alone. It does not explain its trigger
codes. Its sidecars name another amplifier and other stimulus software than the Methods.
"""
E
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build/eeg.py'; s=open(p).read()
s=s.replace('''print(info.drop(columns=["digest"])''','''print("Checksums:", {s: files[ee.stem(s) + "eeg.eeg"]["id"].split("--")[-1][:12] for s in subs})
print(info.drop(columns=["digest"])''')
open(p,'w').write(s)
E
cd entries/fuentes-guerra-2026; rm -rf __pycache__
printf 'ipykernel\nmatplotlib\nmne\nnumba\nnumpy\npandas\npython-picard\nscipy\n' > requirements.in
cat ../fouke-2025/requirements.in | head -2
cat > entry.yaml <<'E'
schema_version: 1
name: fuentes-guerra-2026
type: reproduction
title: Retro-cues and reactivation of working memory in EEG (Fuentes-Guerra Toral et al. 2026)
description: Tests the findings of Fuentes-Guerra Toral et al. (2026) on OpenNeuro ds007180, 63-channel EEG
  of 25 people in a working memory task with uninformative retro-cues, and on the trial tables in the
  paper's OSF project. It covers the cueing effect on response times and accuracy, drift diffusion
  models, decoding of the animacy of the cued item, a searchlight, and probe-locked potentials.
license: Apache-2.0
notebooks:
- path: behaviour.ipynb
  title: Behaviour and drift diffusion models
  runtime_minutes: 32
- path: eeg.ipynb
  title: Decoding of the cued item and potentials to the probe
  runtime_minutes: 9
helpers:
- exo_behav.py
- exo_eeg.py
related:
- id: openneuro:ds007180/1.0.0
  relation: uses_data
- id: doi:10.1523/eneuro.0076-26.2026
  relation: reproduces
E
cat > README.md <<'E'
# Fuentes-Guerra Toral et al. (2026) from OpenNeuro ds007180

Tests the findings of [Fuentes-Guerra Toral et al. (2026)](https://doi.org/10.1523/eneuro.0076-26.2026) on
[OpenNeuro ds007180](https://openneuro.org/datasets/ds007180/versions/1.0.0), EEG of 25 people who held two images in
memory while an uninformative cue flashed at the place of one of them. The dataset holds the EEG and its triggers only. The
trial tables, with responses and image numbers, are read from the paper's OSF project,
[osf.io/e3gxj](https://osf.io/e3gxj).

| Claim | Outcome |
|---|---|
| The trial tables on OSF match the triggers in the EEG, trial by trial | Reproduced |
| Faster responses when the cued item is probed (678 against 715 ms) | Reproduced |
| No significant effect of cueing on accuracy | Reproduced, narrowly (assumption) |
| Bayes factor of 0.28 for accuracy | Partially reproduced |
| Lower drift rate on incongruent trials, by 0.31 | Partially reproduced |
| The drift-rate-only model has the DIC closest to zero | Partially reproduced |
| Animacy of the cued item decoded from 128 to 520 ms after the cue | Partially reproduced (assumption) |
| Decoding above chance before the probe | Not reproduced (assumption) |
| Decoding holds within each cue side, 200 to 1,000 ms | Partially reproduced (assumption) |
| The same, before the probe | Reproduced, depends on the seed (assumption) |
| Decoding is mostly posterior | Reproduced (assumption) |
| Potentials to the probe differ at 136 to 284 ms | Reproduced (assumption) |
| Potentials to the probe differ at 536 to 756 ms | Reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

The assumptions behind the EEG claims are the rules for choosing eye components and rejected trials, which the authors chose
by eye and did not deposit. Checks made on the data: participants, sex and age, channels, sampling rate, recording length,
trial counts, trigger intervals, duplicated recordings, agreement of triggers and trial tables, and whether the triggers and the signal
share a clock. The record, with reasons, deviations and findings, is
[`attempts/fuentes-guerra-2026-01.yaml`](../../attempts/fuentes-guerra-2026-01.yaml).

- `behaviour.ipynb`: response times, accuracy and drift diffusion models, about half an hour, most of it sampling.
- `eeg.ipynb`: decoding, searchlight and potentials, about ten minutes, most of it streaming the recordings.
- `exo_behav.py`: loading the trial tables, the mixed models of lme4 and the model and sampler of HDDM, in Python.
- `exo_eeg.py`: streaming the recordings, epochs, components, trial rejection, decoding and the cluster test.
E
cd ../..; $TMPDIR/venv/bin/python $TMPDIR/build/eeg.py; $TMPDIR/venv/bin/python $TMPDIR/build/beh.py
grep -c TODO entries/fuentes-guerra-2026/*.ipynb; (python3 -c "import nbformat,yaml,jsonschema" && python3 tools/entry.py lock entries/fuentes-guerra-2026) 2>&1 | tail -5; cat entries/fuentes-guerra-2026/entry.yaml | head -14; date -u
```

```
dandi
h5py
entries/fuentes-guerra-2026/behaviour.ipynb:0
entries/fuentes-guerra-2026/eeg.ipynb:0
wrote fuentes-guerra-2026/requirements.lock.txt (Python 3.13, with hashes)
schema_version: 1
name: fuentes-guerra-2026
type: reproduction
title: Retro-cues and reactivation of working memory in EEG (Fuentes-Guerra Toral et al. 2026)
description: Tests the findings of Fuentes-Guerra Toral et al. (2026) on OpenNeuro ds007180, 63-channel EEG
  of 25 people in a working memory task with uninformative retro-cues, and on the trial tables in the
  paper's OSF project. It covers the cueing effect on response times and accuracy, drift diffusion
  models, decoding of the animacy of the cued item, a searchlight, and probe-locked potentials.
license: Apache-2.0
python: "3.13"
notebooks:
- path: behaviour.ipynb
  title: Behaviour and drift diffusion models
  runtime_minutes: 32
Tue Dec 29 19:46:26 UTC 2026
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

User (only task message; full wording essentials): I am **the author of a reproduction attempt in the reproduction registry**, repo in cwd ` (branch `attempt/fuentes-guerra-2026`). Follow `docs/protocol.md` (version **pilot-20**) exactly; do steps 1 to 5 of its Author section, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify my own work. Lock/check/run with `python tools/entry.py lock|all entries/<name>` (`uv` installed). **Do not commit or push** (the workflow commits).

- Target: paper doi:10.1523/eneuro.0076-26.2026 "Exogenously Driven Neural Reactivation of Spatially Matching Visual Working-Memory Contents", on OPENNEURO:ds007180, snapshot 1.0.0 (DOI 10.18112/openneuro.ds007180.v1.0.0).
- Formats from the newest entry (`entries/fouke-2025/`, `claims/fouke-2025.yaml`, `attempts/fouke-2025-01.yaml`); **do not read docs/pilot-notes.md or other attempts**.
- `claims/fuentes-guerra-2026.yaml` decides what is tested: **do not change a claim's statement, expected values or criterion**. Method details lacking are taken from the paper (cite passage).
- Read files of the pinned snapshot anonymously via GraphQL `urls[0]`; read into memory; **"Do not download files to disk, and do not read the bucket's unversioned keys"**. Record in notebook header why the version was chosen.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol `pilot-20`; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52579832939". Date 2026-12-29.
- Prose: plain; **no em dashes, never the word "rather", no bold except the "**Result: ...**" openers**. YAML plain scalars must not contain ": ".
- Ambiguities: make a reasonable choice and record it; never choose a claim's method silently; where paper leaves it open follow step 1.6 (run every reading, adopt best-supported as stated assumption with `assumed: true`, or block; add a `methods_unavailable` finding asking the paper's authors). Ask a reader (questions/<paper>.yaml) only if the claims file misreads the paper (none so far).
- **Final message = report**: (1) outcome per claim table; (2) what was found about the dataset, assumptions and questions for the paper's authors, questions to a reader if any; (3) numbered list of every point where the protocol was unclear/wrong/missing, each with what I did; (4) runtime and anything that failed. Concise.
- Run every command in the foreground and wait for it. Time long commands on a subset first.
- **Time**: run started 18:02 UTC, hard stop 23:02 UTC; **at 22:17 UTC stop analysing and finish** (block untested claims `too_large` etc., write the record, run the checks). Check `date -u` between steps. Last clock reading: **19:44:51 UTC**.

System-level standing constraints: 
- Mid-conversation system instruction (repeated): "One of your commands was slow. From now on, make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands ... into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention. Still ask for authorization when you normally would, and keep working if the user asked you to." Also: keep the user updated briefly when there is something to tell.
- Privacy: do not include the user's name, project, email or details in requests to outside services (generic User-Agent, e.g. "python").
- Use `$TMPDIR` (/tmp/claude-1001) for temp files; default sandbox; don't bypass unless sandbox failure evident. Never stage/commit placeholder files.
- Use they/them for people whose pronouns aren't stated.
- Attribution lines apply only if committing (not to be done).
- A system reminder: claims/fuentes-guerra-2026.yaml was modified by a command; call Read before using Edit on it.

## 2. Key Technical Concepts
BIDS/OpenNeuro EEG (63 ch, 500 Hz float32 BrainVision); ICA via Picard (infomax likelihood); leave-one-out Mahalanobis decoding; cluster permutation tests (sign flips); inverse-Gaussian GLMM with lme4's Laplace objective; binomial GLMM; HDDM re-implemented in numba with HDDM 1.0.1 priors/likelihood/slice sampler; seeds `zlib.crc32(b"fuentes-guerra-2026/<claim>")` plus 0/1000/2000/3000/4000.

## 3. Files and Code Sections

**Repo files changed/created (all by me unless noted):**
- `claims/fuentes-guerra-2026.yaml` (NOT created by me; I only added fields): `data: elsewhere` + `where: OSF e3gxj (https://osf.io/e3gxj), behavioral_data.zip version 1, SHA-256 b6384a153453` on the 5 behaviour claims; `data: with_inputs` + `depends_on: [behaviour-eeg-link]` on the 4 decoding claims and fig3b; `data: with_labels` + depends_on on the two ERP claims; and a new link claim `behaviour-eeg-link` (kind link, data with_labels) before `checks:`. Statements/expected/criteria untouched. Not yet validated by `entry.py check`.
- `entries/fuentes-guerra-2026/exo_behav.py`: helper: `load_behaviour` (OSF zip in memory, sha check, latin-1; columns sub, block, position, rt_ms, `correct` = responseAcc in {1, 11}), `analysed`, `cueing_means`, `glmm_inverse_gaussian(rt, congruent, subject, trial, penalty="lme4"|"laplace")`, `glmm_logit`, drift model (`_density`, `_one`, `_fill`, `_drift_only`, `_logp`, `_slice`, `_sample`, `starting_values(from_high)`, `ddm_frame(max_rt, min_rt)`, `ddm_arrays`, `fit_hddm`, `hdi`), `KEPT` list. (Docstring sentence about the sampler was changed to say same starting values and kabuki SliceStep widths; check it reads correctly.)
- `entries/fuentes-guerra-2026/exo_eeg.py`: helper: `snapshot`, `text`, `stem`, `events`, `channel_names`, `read_raw`, `epochs`, `lowpass`, `bandpass`, `baseline`, `outlyingness`, `ica`, `eye_components` (1 to 10 Hz correlation with Fp1/Fp2 mean and F7-F8, EYE_R=0.5; variants 0.3, 0.7), `remove`, `laplacian`, `process`, `threshold_for`, `balanced`, `decode`, `decode_trials`, `moving_mean`, `cluster_test`, `seed_of`, `cued_animacy`, `draw`, `decoding_curves`, `searchlight`, `best_cluster`, `judge`; constants PRE_Z=6, INTERPOLATE, NEIGHBOURS, POSTERIOR.
- `entries/fuentes-guerra-2026/eeg.ipynb` and `behaviour.ipynb`: generated by builders; markdown cells are still "TODO" placeholders. A `__pycache__` dir exists in the entry (remove it; I created it).

**Builders (in $TMPDIR/build/)**: `eeg.py`, `beh.py` generate the notebooks (run from repo root with `$TMPDIR/venv/bin/python $TMPDIR/build/eeg.py`); they import text from `text_eeg.py` / `text_beh.py`, each currently `T = defaultdict(lambda: "TODO")`. **Text keys needed**: 
 - eeg: `header`, `check1`, `link_intro`, `link`, `load`, `rej`, `clock_intro`, `clock`, `fig3a_intro`, `fig3a`, `pre_intro`, `pre`, `suppl_intro`, `suppl`, `suppl_pre`, `search_intro`, `search`, `erp_intro`, `early`, `late`, `summary`.
 - beh: `header`, `check`, `rt_intro`, `rt`, `acc_intro`, `acc`, `bf_intro`, `bf`, `ddm_intro`, `ddm`, `dic_intro`, `dic`, `summary`.
 Cell tags: `sanity`, `claim:<id>` for every claim, `finding-trigger-codes`, `finding-no-behaviour`, `finding-sidecar` (eeg notebook). Each claim section must quote the claim and end with "**Result: ...**".
- Dev tools: `$TMPDIR/venv` (Python 3.13 with numpy scipy pandas numba matplotlib python-picard statsmodels mne threadpoolctl nbformat nbconvert ipykernel pyyaml jsonschema); `$TMPDIR/runnb.py <nb> [subset]`; `$TMPDIR/quick.py`; outputs `$TMPDIR/eeg_full.txt`, `$TMPDIR/beh_full.txt` (beh run was before the `correct` fix). OSF scripts/zip copies are in `$TMPDIR/osf` (outside the repo). `$TMPDIR/src` has HDDM/kabuki source.

**Still to create**: `entry.yaml` (schema_version 1, name fuentes-guerra-2026, type reproduction, title, description, license Apache-2.0, notebooks with path/title/runtime_minutes, helpers exo_behav.py and exo_eeg.py, related `openneuro:ds007180/1.0.0` uses_data and `doi:10.1523/eneuro.0076-26.2026` reproduces; `lock` adds `python`), `requirements.in` (matplotlib, mne, numba, numpy, pandas, python-picard, scipy; plus whatever fouke-2025 style needs, e.g. nothing else), `README.md`, `attempts/fuentes-guerra-2026-01.yaml` (schema_version 3). If any outcome is partial/not reproduced, README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

Checker rules to remember (tools/entry.py): no notebook outputs; a `sanity` cell in every notebook; notebook or helper must name ds007180 and 1.0.0; no unseeded `default_rng()`; no local paths; literals limited in length; `with_labels` claims require `inputs` and a finding of kind `metadata_insufficient` or `identifier_missing`; `elsewhere` tested claims need `inputs`; findings about data need `severity`, and critical/major ones need `notebook`+`output` tag; `other`/`selection_undocumented` need `about`; every claim needs exactly one outcome, `assumed: true` needs deviations.

## 4. Errors and fixes
- Blink components missed for subs 21, 31: correlation dominated by drift/bad trials; fixed with 1 to 10 Hz band over clean trials.
- **responseAcc = 11 for one trial (sub 27, run 1, trial 95)** leaked as a number into accuracy; fixed with `correct` column (read as mistyped 1); alternatives shown as variants.
- latin-1 needed for Subject19_Run3; practice files filtered by "_Run".
- HDDM/PyMC2 not installable (no wheels; hddm 1.0.1 build fails), R absent: both re-implemented.
- First DDM sampler (Metropolis) replaced with HDDM's slice sampler and starting values; speed-up by caching drift-independent density.
- `\n` escapes in builder strings fixed; notebooks now parse.
- PY subset runs print "of 25" and shape errors only because of the subset; harmless.

## 5. Checks run and results
**Dataset**: 207 files; 25 recordings, distinct checksums and signals, no NaN; ids equal the authors' 25; 18 f/7 m, age mean 22.88 SD 3.15; age and sex match OSF tables 25/25; channels and 500 Hz consistent; durations match. 804 encoding, 804 cue, 760 probe, 44 catch per participant; encoding to cue about 1532 ms (1516 to 1816), cue to probe min 264, median about 320, max up to 426 ms (paper 250 to 350). Trigger 255 undocumented. Only version 1.0.0 is in CHANGES (used; paper cites no version, says only the openneuro URL). 
**Link claim**: all 25 participants, 804/804, all attributes 1.0 except sub-05 catch 0.990 (table codes catch as 2 in 6 rows of neutral run; trigger/table swaps at trials 735/741 and 767/773); cross-participant agreement at most about 0.35 -> **reproduced**.
**Clock check** (full run): cue-side decoding zero before cue, rises 50 to 100 ms after, 22/25 above baseline max; new trial-level test ran on subs 24, 10, 33 (all p<0.05 after, none before); full-set result pending final run.
**Preprocessing**: ICs removed mean 2.0 (1 to 3); rejection z 7.90 (cue), 7.39 (probe), leaves 770 (285.8/284.9/199.3) and 727 (268.0/266.1/193.0) vs paper 287/285/198, 267/268/192. Trials after balancing mean 533 (388 to 588). EEG full run about 7 min, 2.7 GB main + 1.4 GB per worker.
**EEG outcomes (full 25-participant run, claim seeds)**:
 - fig3a-animacy-decoding: 168 to 520 ms p 0.0009 (seeds start 164 to 232, end 488 to 520; all partial); no trial rejection 136 to 520 (reproduced), 128 Hz 174 to 518 partial, 128 Hz none 135 to 518 reproduced; variants partial. -> **partially_reproduced, assumed**; measured [168, 520]. Mean x100 0.334, t 3.57, 17/25; shuffled mean -0.029 (range -0.175 to 0.131).
 - fig3a-preprobe-decoding: smoothed t 1.896 p 0.0701, unsmoothed 1.754 p 0.0922; seeds p 0.08 to 0.12; none p 0.0509; all readings >0.05 -> **not_reproduced** (assumed for selections).
 - suppl-decoding-by-cue-side: clusters 88 to 504 (p 0.0004), 636 to 836, 912 to 1000; all readings partial -> **partially_reproduced, assumed**; measured [88, 504] is the best cluster.
 - suppl-preprobe: smoothed t 2.260 p 0.0331, unsmoothed p 0.0402; seeds p 0.0331, 0.0854, 0.0182, 0.0682, 0.0081 -> **reproduced, seed_sensitive: true, assumed**.
 - fig3b-searchlight: posterior 1.595 vs other 0.486 (x1000), paired t 2.24 p 0.034, top five P8 O1 PO3 PO8 P6; all readings/seeds reproduced -> **reproduced, assumed**. Neighbour-list oddities: P6 lists itself; Cz absent; comments mislabel ch 24, 51.
 - fig4b-early: 136 to 276 ms p 0.0165 -> **reproduced, assumed**; fig4b-late: 544 to 768 ms p 0.0069 to 0.0075 -> **reproduced, assumed**. All smoothings reproduce; with NO trial rejection there is no negative cluster (few extreme artefacts), so outcome rests on the rejection assumption. Mean differences -0.603 uV (t -3.72, 20/25), -0.741 uV (t -3.27, 19/25).
**Behaviour (after `correct` fix unless noted)**:
 - fig2ab-rt: 676.8, 714.9, -38.10 ms (SE 4.35), 25/25; trimmed -37.84 (SE 4.29); GLMM (pre-fix, one trial fewer) chi2 23.09 p 1.5e-6, usual Laplace chi2 71.95; paper 31.21. Paper's BIC minus AIC implies about 12,722 trials vs 12,596 here -> **reproduced**.
 - fig2cd-accuracy: 0.9044, 0.8950, effect 0.0094 (SE 0.0032), chi2 3.63 p 0.0569, BIC 8580.15 (paper 8995.41) -> **reproduced** (fragile: p 0.061 with 11 as 0, 0.028 with 11 as number, 0.047 with key-based rescoring of subs 5, 12, 27, 0.160 without no-response trials; leave-one-out p<0.05 in 5/25; paired t p 0.007). Consider `assumed: true` for reading 11 as 1.
 - accuracy-bayes-factor: (a) BF10 0.0519, (b) 1.9e119; paper 0.28 -> **partially_reproduced** (below 1/10, strong evidence; paper's own chi2 implies about 0.024; n=106 would give 0.28).
 - fig2ef-drift-rate (pre-fix run): b -0.3458, HDI -0.401 to -0.292, SD 0.0278; |b| 0.346 is outside 0.313+-0.028 though inside -0.315+-0.051 -> **partially_reproduced** (seeds -0.344 to -0.345 same). R-hat of b 1.003 but largest R-hat 1.77 (posterior bimodal for some participants: high threshold with errors absorbed as outliers, 12 to 14 participants). Keeping RT>=1.2 gives -0.330.
 - table1-hddm (pre-fix): last chain DIC -5024.9, -4756.5, -5041.7 (all chains -5042.2, -4859.1, -5051.2); model 2 above others by 268.5/285.3 (paper 271.5/272.9), values outside 10%; (a) picks model 2, (b) lowest picks model 3 (or 1 for some seeds) -> **partially_reproduced**. Notable: in model 1 the drift effect vanishes (b_v -0.026, HDI -0.097 to 0.042) and cueing acts on nondecision time (37 ms), contrary to the paper's interpretation.
- Subs 5, 12, 27: correct responses are opposite of `respcorr`, rescored by hand; 2 and 5 leftovers inconsistent. Subject16 files have subject = 2; subjects 3 and 15 have no tables.

**Planned findings**: data: `metadata_insufficient` major (trigger codes undocumented; tag finding-trigger-codes), `data_missing` major (no behaviour/responses/image identities in ds007180; tag finding-no-behaviour), `metadata_error` minor (sidecar says BrainAmp and Presentation vs actiCHamp and PsychoPy; tag finding-sidecar); optional minor on cue-probe intervals over 350 ms. Paper: `methods_unavailable` (ICA components and rejected trials not listed; "predominantly posterior" unmeasured; gsmooth width; suppl test window), `paper_inconsistency` (BF10 0.28 vs chi2; DIC "closest to zero" vs script's lowest; implied trial count 12,722 and BIC 8995; Fig 3B 504 vs 520), `other` about paper (OSF tables: value 11, catch 2, subject 16 labelled 2, respcorr reversed for 5, 12, 27), DDM model 1 result, `code_mismatch` (final Wald test run on an RT model; searchlight script saves only accuracy).
Inputs to list: OSF e3gxj behavioral_data.zip v1 (full SHA-256 b6384a153453edc835a0ab6cb46427ad44246e1bad8f543c7dfb75adf783aa6b, view-only link in paper), the OSF analysis scripts (hashes in the claims header), MNE easycap-M1 template positions, HDDM 1.0.1/kabuki 0.6.5 source for the model definition. Report that the paper should also be listed on OSF:e3gxj.

Protocol points to report: whether the author may set `data`/`where`/`depends_on` on claims; OSF is both "one of the paper's datasets" and an `elsewhere`/`with_inputs` input; seeds ×5 for long MCMC (used shorter chains); no-disk rule vs development; ICA not reseeded (deterministic start); `assumed` for eye-chosen steps where all readings agree; dual expected values for one quantity in fig2ef.

## 6. All user messages
- The single task message (section 1). No other user-role messages; other interjections were system messages (slow-command instruction, progress-update nudges, task-tool reminders).

## 7. Pending Tasks
1. Write `text_eeg.py`, `text_beh.py` (header with version choice and file ids or how listed, claims table tested/blocked, criteria sources, assumptions, results, summary tables); rebuild notebooks.
2. Create `requirements.in`, `entry.yaml`; delete `__pycache__`; `python tools/entry.py lock entries/fuentes-guerra-2026`.
3. `python tools/entry.py all entries/fuentes-guerra-2026` (about 8 min EEG + estimated 29 min behaviour; foreground, allow long timeout); read executed copies in `executed/fuentes-guerra-2026/`, reconcile text with final numbers (GLMM, DDM and DIC changed by the one-trial fix; clock check over 25).
4. Write `README.md` and `attempts/fuentes-guerra-2026-01.yaml`; run `python tools/entry.py check`-equivalent (`all` reuses the stamp if the entry is unchanged; editing text makes the next run real, so finalize text from known numbers first, or budget a second about 40 min run before 22:17).
5. `python tools/entry.py handover entries/fuentes-guerra-2026`.
6. Final report. No commit/push.

## 8. Current Work
I had just fixed the responseAcc=11 leak and builder string escapes, added clock-check, rescoring variants, key-mapping table and shorter seed chains (1,500 samples, 500 burn-in), rebuilt both notebooks and verified by quick runs (behaviour sanity/RT/accuracy cells pass; EEG clock cell passes on 3 participants) at 19:44:51 UTC. Not yet rerun in full since these edits: HDDM/DIC cells and full EEG.

## 9. Optional Next Step
Write the markdown texts, entry.yaml and requirements.in, lock, then run `python tools/entry.py all entries/fuentes-guerra-2026`, following the request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)." Last statement of where I was: "I'm fixing this in the loader, showing the alternatives and trimming the notebook's runtime."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32a52a25-4e51-427e-94ac-974e2f416f85.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
grep -c "pooled under subject 2" $TMPDIR/build/beh.py; grep -c 'print("Checksums' $TMPDIR/build/eeg.py; grep -n "max.minutes\|add_argument\|add_parser" tools/entry.py | head -30; nproc; free -g | sed -n 2p; git diff claims | head -150; cat attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (45.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32a52a25-4e51-427e-94ac-974e2f416f85/tool-results/blq8lenkx.txt

Preview (first 2KB):
1
1
29:that takes longer than --max-minutes fails, even if it ran without error.
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas* */*.json 2>/dev/null; f=$(ls schemas/*attempt* tools/*attempt* 2>/dev/null | head -1); echo $f; cat $f; grep -n -i "seed_sensitive\|assumed\|questions for\|with_labels\|elsewhere" docs/protocol.md | cut -c1-600
```

```
schemas/attempt.schema.json
schemas/claims.schema.json
schemas/entry.schema.json
schemas/paper-match.schema.json
schemas/record.schema.json
targets/crcns.json
targets/dandisets.json
targets/dryad.json
targets/ebrains.json
targets/figshare.json
targets/openneuro.json
targets/osf.json
targets/physionet.json
targets/reuse_datasets.json
targets/sparc.json
targets/zenodo.json

schemas:
attempt.schema.json
claims.schema.json
[... 870 more lines not kept]
```

**Agent**

Now the full run, in the foreground, while I draft the record in parallel.

**Agent calls Bash**

```bash
date -u; python3 tools/entry.py all entries/fuentes-guerra-2026 > $TMPDIR/all1.txt 2>&1; tail -40 $TMPDIR/all1.txt; date -u
```

**Agent calls Read**

```json
{
 "file_path": "attempts/fouke-2025-01.yaml"
}
```

**Agent calls Bash**

```bash
sed -n 325,360p docs/protocol.md; sed -n 405,640p docs/protocol.md; git diff claims
```

```
Tue Dec 29 19:47:37 UTC 2026
Installed kernelspec registry-fuentes-guerra-2026 in executed/fuentes-guerra-2026/.venv/share/jupyter/kernels/registry-fuentes-guerra-2026
0 error(s)
pass  behaviour.ipynb  (1827 s)
pass  eeg.ipynb  (441 s)
Tue Dec 29 20:25:38 UTC 2026
```

```
1	schema_version: 3
2	id: fouke-2025-01
3	datasets:
4	- archive: dandi
5	  id: "001453"
6	  version: 0.250518.1950
7	  doi: 10.48324/dandi.001453/0.250518.1950
8	  relation: primary
9	paper: doi:10.1016/j.cub.2025.04.027
10	date: 2026-10-14
11	entry: fouke-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code (GitHub Actions)
18	    model: claude-opus-5-5
19	    protocol: pilot-5
20	  runner:
[... 630 more lines not kept]
```

```
the verifier can check it. A detail taken this way never changes the
   claim's statement, expected values or criterion.
   - When the paper allows more than one reading of a detail that could
     change the outcome, run every reading, as for the readings a criterion
     names (reader, step 3). The outcome is the one they all give.
   - When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
[... 386 more lines not kept]
```

**Agent**

Both notebooks pass. Reading the executed numbers against the text.

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for c in nb["cells"]:
    if c["cell_type"]!="code": continue
    t=[]
    for o in c["outputs"]:
        t.append("".join(o.get("text",[]) or o.get("data",{}).get("text/plain",[])))
    print("=====",c["metadata"].get("tags"),"\n"+"".join(t)[:9000])
E
python3 $TMPDIR/show.py executed/fuentes-guerra-2026/behaviour.ipynb > $TMPDIR/beh_final.txt; python3 $TMPDIR/show.py executed/fuentes-guerra-2026/eeg.ipynb > $TMPDIR/eeg_final.txt; wc -c $TMPDIR/*_final.txt; cat $TMPDIR/beh_final.txt
```

**Agent calls Bash**

```bash
head -c 27000 $TMPDIR/eeg_final.txt
```

```
14440 /tmp/claude-1001/beh_final.txt
32772 /tmp/claude-1001/eeg_final.txt
47212 total
===== None 
26532 trials of 33 participants; analysed: 14000 regular congruent and incongruent trials of 25

===== ['sanity'] 
Participants without a table: [3, 15]
Trials per participant by run and cueing (0 congruent, 1 incongruent, 2 neutral):
cueing    0.0    1.0    2.0
block                      
1       149.5  149.5    0.0
2       149.5  149.5    0.0
3         0.0    0.0  206.0
Regular trials per participant in the single-cue runs: [560]  by cueing: [[280, 280]]
Values of catch in all tables: {0.0: 25080, 1.0: 1446, 2.0: 6} ; participants with the value 2: [5]
RT (s), analysed trials: min 0.314, median 0.684, max 1.217; missing 0
RT of 1.2 s or more: 501 trials, of which correct 11; exactly 1.2 s: 458; under 200 ms: 0
Values of responseAcc in the analysed trials: {1: 12595, 0: 1404, 11: 1}

[... 147 more lines not kept]
```

```
===== None 
ds007180 1.0.0: 207 files; trial tables: 33 participants, 26532 trials

===== ['sanity'] 
Participants with a recording: [1, 4, 5, 6, 7, 8, 10, 12, 13, 14, 17, 20, 21, 22, 23, 24, 26, 27, 28, 30, 31, 32, 33, 34, 35]
Same as the 25 the authors' code keeps: True
Sex: {'f': 18, 'm': 7}  age mean 22.88, SD 3.15 (paper: 18 f, 7 m, mean 23, SD 3.15)
Age in participants.tsv equals age in the trial tables: 25 of 25; sex: 25 of 25
Channel lists identical across participants: True ; channels: 63
Sampling rate in the sidecars: {500}  reference: {'Cz'}
Largest difference between file length at 500 Hz and RecordingDuration: 0.000 s
Distinct checksums of the 25 recordings: 25

Triggers per participant and intervals (Methods: 1500 ms from encoding to cue, 250 to 350 ms from cue to probe):
 sub  encoding  cue  probe  catch  enc_cue_ms_min  enc_cue_ms_max  cue_probe_ms_min  cue_probe_ms_median  cue_probe_ms_max
   1       804  804    760     44            1532            1534               268                  316               412
   4       804  804    760     44            1532            1534               268                  320               380
   5       804  804    760     44            1532            1546               268                  320               390
   6       804  804    760     44            1532            1534               268                  320               396
   7       804  804    760     44            1532            1816               268                  320               378
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27001 $TMPDIR/eeg_final.txt
```

```
p.float64(2.33), 'PO3': np.float64(2.33), 'PO8': np.float64(2.29), 'P4': np.float64(1.86), 'PO4': np.float64(1.8), 'O2': np.float64(1.8), 'P6': np.float64(1.75), 'P5': np.float64(1.67), 'C4': np.float64(1.58), 'C3': np.float64(1.5), 'P7': np.float64(1.49), 'Fp2': np.float64(1.41), 'CP6': np.float64(1.39), 'C2': np.float64(1.36), 'TP9': np.float64(1.3), 'CP1': np.float64(1.3), 'TP8': np.float64(1.27), 'TP10': np.float64(1.27), 'C5': np.float64(1.25), 'P1': np.float64(1.16), 'PO7': np.float64(1.13), 'CP3': np.float64(1.08), 'P3': np.float64(1.02), 'POz': np.float64(1.0), 'F7': np.float64(0.99), 'C6': np.float64(0.9), 'T7': np.float64(0.87), 'AF4': np.float64(0.87), 'C1': np.float64(0.78), 'AF7': np.float64(0.76), 'Oz': np.float64(0.74), 'F4': np.float64(0.72), 'FCz': np.float64(0.71), 'TP7': np.float64(0.66), 'T8': np.float64(0.63), 'FC1': np.float64(0.53), 'F2': np.float64(0.45), 'F5': np.float64(0.43), 'F1': np.float64(0.43), 'CP4': np.float64(0.41), 'CP5': np.float64(0.41), 'AF8': np.float64(0.4), 'FC4': np.float64(0.36), 'F6': np.float64(0.32), 'Pz': np.float64(0.3), 'Fz': np.float64(0.22), 'FT7': np.float64(0.13), 'AFz': np.float64(0.09), 'FC2': np.float64(0.0), 'FC6': np.float64(-0.0), 'FT10': np.float64(-0.01), 'FC3': np.float64(-0.05), 'F8': np.float64(-0.1), 'FT9': np.float64(-0.14), 'Fp1': np.float64(-0.16), 'AF3': np.float64(-0.16), 'FC5': np.float64(-0.19), 'FT8': np.float64(-0.43), 'F3': np.float64(-0.57), 'P2': np.float64(-0.59), 'CPz': np.float64(-0.97), 'CP2': np.float64(-1.22)}

===== ['claim:fig4b-early-congruency-erp'] 
main reading (SD 3 samples): 544 to 768 ms, sum t -159.2, p 0.0075; 136 to 276 ms, sum t -123.0, p 0.0165; 848 to 856 ms, sum t -6.3, p 0.2955
    early: reproduced, at 0.025 reproduced; late: reproduced, at 0.025 reproduced

All clusters of the main reading:
    sign  start_ms  end_ms     sum_t      p
negative     544.0   768.0 -159.2170 0.0075
negative     136.0   276.0 -123.0240 0.0165
positive     420.0   436.0   10.8197 0.2516
n
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "threshold\|keep\|none\|float\|smallest p\|kept" $TMPDIR/build/eeg.py | head -80; grep -n "def threshold_for" -A22 entries/fuentes-guerra-2026/exo_eeg.py; cat $TMPDIR/quick.py | head -40
```

```
38:print("Same as the 25 the authors' code keeps:", deposited == eb.KEPT)
144:def remaining(kept_cue, kept_probe):
146:    for person, kc, kp in zip(people, kept_cue, kept_probe):
152:z_cue = ee.threshold_for([p["out_cue"] for p in people], 770)
153:z_probe = ee.threshold_for([p["out_probe"] for p in people], 727)
154:keep_cue = [p["out_cue"].max(1) < z_cue for p in people]
155:keep_probe = [p["out_probe"].max(1) < z_probe for p in people]
156:left = remaining(keep_cue, keep_probe)
162:main = [k[p["cue_code"] < 90] for k, p in zip(keep_cue, people)]              # the single-cue trials
175:    side_curves.append(ee.decode(person["posterior"][chosen].astype(np.float64), person["right"][chosen].astype(np.int64)))
183:    x, y = person["posterior"][chosen].astype(np.float64), person["right"][chosen].astype(np.int64)
216:curves["none", 0], times = ee.decoding_curves(people, everyone, seed)
217:show("250 Hz, no trial rejected", curves["none", 0], times, (0, 0.6), EXP_A, seed + 1)
220:curves["128 none", 0], t128 = ee.decoding_curves(people, everyone, seed, rate=128)
221:show("128 Hz, no trial rejected", curves["128 none", 0], t128, (0, 0.6), EXP_A, seed + 1)
278:preprobe("no trial rejected", curves["none", 0], times)
280:preprobe("128 Hz, no trial rejected", curves["128 none", 0], t128)
295:sided["none", 0], times = ee.decoding_curves(people, everyone, seed_s, by_side=True)
297:sided["128 none", 0], t128 = ee.decoding_curves(people, everyone, seed_s, by_side=True, rate=128)
298:for key, t in (("none", times), ("128", t128), ("128 none", t128)):
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "fig4b\|erp" $TMPDIR/build/eeg.py | head; awk '/erp_intro/{f=1} f' $TMPDIR/build/eeg.py | head -130; sed -n 1,40p entries/fuentes-guerra-2026/exo_behav.py
```

```
372:md(T["erp_intro"])
386:def erp_test(label, keep, sd, cluster_seed, quiet=False):
397:seed_e, seed_l = ee.seed_of("fig4b-early-congruency-erp"), ee.seed_of("fig4b-late-congruency-erp")
398:erp_table = erp_test("main reading (SD 3 samples)", keep_probe, 3.0, seed_e)
399:print("\\nAll clusters of the main reading:"); print(erp_table.round(4).to_string(index=False))
403:        erp_test(f"{rejected}, smoothing {name}", k, sd, seed_e)
406:    t = erp_test("", keep_probe, 3.0, seed_e + add, quiet=True)
412:''',"claim:fig4b-early-congruency-erp")
419:for c in erp_table[erp_table.p < 0.05].itertuples():
429:''',"claim:fig4b-early-congruency-erp")
md(T["erp_intro"])
code('''
EARLY, LATE = (136, 284, 13.6, 28.4), (536, 756, 53.6, 75.6)
pt = people[0]["probe_times"]

def waves(keep):
    con = np.array([p["probe"][k & np.isin(p["probe_code"], ee.CONGRUENT)].mean(0) for p, k in zip(people, keep)])
    inc = np.array([p["probe"][k & np.isin(p["probe_code"], ee.INCONGRUENT)].mean(0) for p, k in zip(people, keep)])
    return con, inc

[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build/eeg.py'; s=open(p).read()
n=0
def r(a,b):
    global s,n
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''print("\\\\nSeeds of the permutations (early claim)''','''print("\\\\nOther rejection thresholds (robust z), smoothing SD 3 samples:")
for z in (5, 6.5, 10, 15, 30, 100):
    k = [p["out_probe"].max(1) < z for p in people]
    left_z = [int(v.sum()) for v in k]
    erp_test(f"z {z}, trials left {np.mean(left_z):.0f} (fewest {min(left_z)})", k, 3.0, seed_e)
for name, k in (("rejected", keep_probe), ("none rejected", keep_all)):
    con, inc = waves(k)
    for a, b in (EARLY[:2], LATE[:2]):
        m = (con - inc)[:, (pt * 1000 >= a) & (pt * 1000 <= b)].mean(1)
        order = np.argsort(-np.abs(m))[:3]
        print(f"{name}, {a} to {b} ms: mean {m.mean():.2f} uV, SE {stats.sem(m):.2f}, median {np.median(m):.2f}, below zero in {(m < 0).sum()}; largest: " + ", ".join(f"sub-{subs[i]:02d} {m[i]:.1f}" for i in order))
print("\\\\nSeeds of the permutations (early claim)''')
r("round(c.p, 4)])(ee","round(float(c.p), 4)])(ee")
r('''print("Triggers''','''print("Triggers''') if s.count('print("Triggers')==1 else None
i=s.index('show("128 Hz, no trial rejected"'); j=s.index("\n",i)
s=s[:j]+'''
for z in (6.5, 10, 15):
    k = [(p["out_cue"].max(1) < z)[p["cue_code"] < 90] for p in people]
    c_z, _ = ee.decoding_curves(people, k, seed)
    show(f"250 Hz, rejection at robust z {z}", c_z, times, (0, 0.6), EXP_A, seed + 1)
    pre = ee.moving_mean(c_z)[:, (times >= 0) & (times <= 0.25)].mean(1)
    print(f"    mean from 0 to 250 ms: t(24) = {stats.ttest_1samp(pre, 0)[0]:.3f}, p = {stats.ttest_1samp(pre, 0)[1]:.4f}")'''+s[j:]
open(p,'w').write(s)
E
sed -n 195,225p $TMPDIR/build/eeg.py; sed -n 262,282p $TMPDIR/build/eeg.py; grep -n "Map (x 1000)" $TMPDIR/build/eeg.py; grep -n "def moving_mean" -A12 entries/fuentes-guerra-2026/exo_eeg.py; cat $TMPDIR/runnb.py
```

```
code('''
EXP_A = (128, 520, 12.8, 52)
seed = ee.seed_of("fig3a-animacy-decoding")

def show(label, curves, times, window, expected, cluster_seed):
    table = ee.cluster_test(ee.moving_mean(curves, fs=1 / (times[1] - times[0])), times, window, cluster_seed)
    pos = table[table.sign == "positive"].head(4)
    print(f"{label}: " + ("; ".join(f"{r.start_ms:.0f} to {r.end_ms:.0f} ms, sum t {r.sum_t:.1f}, p {r.p:.4f}" for r in pos.itertuples()) or "no positive cluster"))
    print("    outcome at 0.05: %s; at 0.025: %s" % (ee.judge(table, "positive", *expected), ee.judge(table, "positive", *expected, level=0.025)))
    return table

curves = {}
for add in SEEDS:
    curves["main", add], times = ee.decoding_curves(people, main, seed + add)
    table = show(f"main reading, seed +{add}", curves["main", add], times, (0, 0.6), EXP_A, seed + add + 1)
    if add == 0:
        main_table = table
print("\\nAll clusters of the main reading (claim's seed):"); print(main_table.round(4).to_string(index=False))
''',"claim:fig3a-animacy-decoding")
code('''
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
p=os.environ['TMPDIR']+'/build/eeg.py'; s=open(p).read()
a=s.index("    c_z, _ = ee.decoding"); b=s.index("\n",s.index("    print(f\"    mean from 0 to 250 ms"))
s=s[:a]+'''    curves[f"z{z}", 0], _ = ee.decoding_curves(people, k, seed)
    show(f"250 Hz, rejection at robust z {z}", curves[f"z{z}", 0], times, (0, 0.6), EXP_A, seed + 1)'''+s[b:]
s=s.replace('''preprobe("no trial rejected", curves["none", 0], times)''','''for z in (6.5, 10, 15):
    preprobe(f"rejection at robust z {z}", curves[f"z{z}", 0], times)
preprobe("no trial rejected", curves["none", 0], times)''')
s=s.replace("round(1000 * main_map[i], 2)","round(float(1000 * main_map[i]), 2)")
open(p,'w').write(s)
E
date -u; $TMPDIR/venv/bin/python $TMPDIR/build/eeg.py && $TMPDIR/venv/bin/python $TMPDIR/runnb.py entries/fuentes-guerra-2026/eeg.ipynb > $TMPDIR/eeg_full.txt 2>&1; grep -n "robust z\|z [0-9.]*, trials\|largest:\|GB\|Error\|threshold" -A2 $TMPDIR/eeg_full.txt; rm -rf entries/fuentes-guerra-2026/__pycache__; date -u
```

**Agent calls Bash**

```bash
ls papers/datasets/fuentes-guerra-2026.yaml papers/author-notes 2>&1 | head; cat papers/datasets/fuentes-guerra-2026.yaml; sed -n 1,60p claims/fuentes-guerra-2026.yaml; sed -n '/^checks:/,$p' claims/fuentes-guerra-2026.yaml; sha256sum $TMPDIR/osf/* 2>/dev/null; grep -n -i "independent component\|visually\|artifact\|artefact\|trials were\|smooth\|1500 ms\|250 and 350\|closest\|predominantly" paper/*.txt | cut -c1-500
```

```
Tue Dec 29 20:26:23 UTC 2026
146:Threshold on the robust z: cue epochs 7.90, probe epochs 7.39
147-Mean trials left: {'cue': 770.0, 'cue_con': 285.8, 'cue_inc': 284.9, 'cue_neu': 199.3, 'probe': 727.0, 'probe_con': 268.0, 'probe_inc': 266.1, 'probe_neu': 193.0}
148-Paper:            cue 770 (287, 285, 198); probe 727 (267, 268, 192)
--
226:250 Hz, rejection at robust z 6.5: 128 to 496 ms, sum t 259.6, p 0.0012
227-    outcome at 0.05: reproduced; at 0.025: reproduced
228:250 Hz, rejection at robust z 10: 208 to 512 ms, sum t 202.7, p 0.0032; 168 to 184 ms, sum t 10.5, p 0.1295; 136 to 148 ms, sum t 8.4, p 0.1357; 600 to 600 ms, sum t 2.1, p 0.1506
229-    outcome at 0.05: partially_reproduced; at 0.025: partially_reproduced
230:250 Hz, rejection at robust z 15: 168 to 524 ms, sum t 262.9, p 0.0014; 584 to 600 ms, sum t 10.8, p 0.1133; 136 to 148 ms, sum t 8.3, p 0.1215; 104 to 104 ms, sum t 2.1, p 0.1342
231-    outcome at 0.05: partially_reproduced; at 0.025: partially_reproduced
232-
--
268:rejection at robust z 6.5
269-    smoothed: mean x 100 0.178, t(24) = 2.033, p = 0.0533, 15 of 25 above zero
270-    unsmoothed: mean x 100 0.167, t(24) = 1.896, p = 0.0701, 14 of 25 above zero
271:rejection at robust z 10
272-    smoothed: mean x 100 0.133, t(24) = 1.704, p = 0.1013, 15 of 25 above zero
273-    unsmoothed: mean x 100 0.124, t(24) = 1.576, p = 0.1281, 14 of 25 above zero
274:rejection at robust z 15
[... 25 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/build && python3 - <<'E'
def sub(f,pairs):
    s=open(f).read()
    for a,b in pairs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(f,'w').write(s)
sub('text_eeg.py',[
("The last line lists the participants in whom it is not significant on their own trials; for\nthose the clock is not shown by this check. For the others the signal and the triggers agree.",
 "Tested over each participant's own trials it is significant\nafter the cue in all 25 (p < 0.05) and positive before it in one, about what chance gives. Signal and triggers therefore share a clock in every recording, to within some tens of milliseconds."),
("tolerance of 12.8 ms. Under four more seeds","tolerance of 12.8 ms. Under four more seeds"),
("Without trial rejection it runs from 136 to 520 ms, inside both tolerances, so the readings differ. The main\nreading is adopted because the Methods say trials were rejected and give their number. Decoding at 128 Hz, other thresholds for eye components and regular trials alone all give a significant cluster that starts\nlate.",
 "Without trial rejection it runs from 136 to 520 ms, and with a stricter threshold (robust z 6.5) from 128 to 496 ms, both inside the\ntolerances, so the readings differ. The main reading is adopted because the Methods say trials were rejected and give their number. Looser thresholds, decoding at 128 Hz with rejection, other thresholds for eye components and regular\ntrials alone all give a significant cluster that starts late. The effect is there in every variant; its first 40 ms depend on the trials used."),
("give the same outcome, the nearest being no trial rejection (p = 0.051). The effect has the direction and roughly the size the paper's t value implies, so this is a borderline result and not evidence of no effect.",
 "and rejection thresholds give the same outcome, the nearest being no trial rejection (p = 0.051). The effect has the paper's direction and t is not far from the paper's 2.17, so this is a borderline result and not evidence of no effect."),
("200 to 1,000 ms. The other readings and seeds also give several separate clusters in that range, each time partial.",
 "200 to 1,000 ms. The other readings and seeds also give separate clusters, each time partial. Which one is strongest depends on the seed: 68 or 88 to about 510 ms under three seeds and about 616 or 644 to 800 ms under two."),
("Cz, the reference, has no data, so four electrodes with Cz as a neighbour have one neighbour fewer or none added; P6 is listed with itself, as in the authors' list.",
 "Cz, the reference, has no data, so C1, C2 and CPz have one neighbour fewer; P6 is listed with itself, as in the authors' list."),
("Without any trial rejection there is no negative cluster at all, so the result needs the rejection that the Methods describe.",
 "It holds at every rejection threshold from 5 to 15 (robust z). When the most extreme trials are kept (30 or more, or no\nrejection) there is no negative cluster, as a few participants, sub-14 above all, then have differences of 10 uV and more. The result needs the rejection the Methods describe, but not a particular threshold."),
("All five seeds agree. As for the early cluster, nothing is found\nwithout trial rejection.","All five seeds and the thresholds from 5 to 15 agree. As for the early cluster, nothing is found\nwhen the most extreme trials are kept."),
])
sub('text_beh.py',[
("the largest R-hat is above 1.05, though that of the cueing coefficient is close to 1.","the largest R-hat is 1.27 and that of the cueing coefficient 1.00."),
("For participants 24 and 26 both this and an\nordinary solution hold chains. The coefficient is similar in all of them.","In participant 26 one chain sits there and three at an\nordinary threshold. The coefficient is the same in all four chains, and 0.350 when the chains start from high thresholds."),
("average effect is just outside 0.313 plus or minus 0.028 under every seed","average effect, 0.344, is just outside 0.313 plus or minus 0.028 (0.341), under every seed"),
("by about 180 to 300 under every seed","by about 220 to 290 under every seed"),
("the effect on drift is about -0.03 with an interval that includes zero","the effect on drift is about -0.02 with an interval that includes zero"),
("so the paper's model was fitted on slightly different data.","so the paper's model was probably fitted on slightly different data."),
])
E
sed -i 's/68 or 88 to about 510 ms under three seeds/68 to 88 ms until about 510 ms under three seeds/' text_eeg.py
grep -n "—\| rather" text_*.py ~+/../../dev/null; cd - >/dev/null
sed -i 's/runtime_minutes: 32/runtime_minutes: 31/' entries/fuentes-guerra-2026/entry.yaml
$TMPDIR/venv/bin/python $TMPDIR/build/eeg.py; $TMPDIR/venv/bin/python $TMPDIR/build/beh.py
grep -rn "—\|\brather\b\|TODO" entries/fuentes-guerra-2026 --include=*.ipynb --include=*.py --include=*.md --include=entry.yaml; ls -a entries/fuentes-guerra-2026
date -u; python3 tools/entry.py all entries/fuentes-guerra-2026 > $TMPDIR/all2.txt 2>&1; tail -8 $TMPDIR/all2.txt; date -u
```

**Agent calls Bash**

```bash
cat > attempts/fuentes-guerra-2026-01.yaml <<'E'
schema_version: 3
id: fuentes-guerra-2026-01
datasets:
- archive: openneuro
  id: ds007180
  version: 1.0.0
  doi: 10.18112/openneuro.ds007180.v1.0.0
  relation: primary
paper: doi:10.1523/eneuro.0076-26.2026
date: 2026-12-29
entry: fuentes-guerra-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/52579832939
inputs:
- what: Trial tables of the task (image numbers, side of the cue, cueing, catch trials, responses, response times,
    age and sex), from behavioral_data.zip, version 1 of 2025-12-11, SHA-256
    b6384a153453edc835a0ab6cb46427ad44246e1bad8f543c7dfb75adf783aa6b. The behavioural claims are tested on them, and
    the decoding claims take the animacy of the cued item from them.
  source: https://osf.io/e3gxj (the paper's OSF project, view-only link in the paper)
- what: Meaning of the trigger codes, noisy channels to replace, list of neighbouring electrodes, trial selection,
    image number ranges for animacy, model formulas and analysis parameters, from the paper's MATLAB, R and Python
    scripts, named with the start of their SHA-256 in the opening comment of claims/fuentes-guerra-2026.yaml.
  source: https://osf.io/e3gxj (the paper's OSF project, scripts dated 2025-12-11 to 2026-03-04)
- what: Definition of the drift diffusion model (likelihood, priors, starting values, slice sampler, DIC), written
    out in exo_behav.py from the source of HDDM 1.0.1 and kabuki 0.6.5, which cannot be installed here.
  source: https://github.com/hddm-devs/hddm, release 1.0.1 as published on PyPI
- what: Template positions of the electrodes (easycap-M1, distributed with MNE-Python), used for the Laplacian variant
    and for drawing the map.
  source: https://github.com/mne-tools/mne-python, the version pinned in requirements.lock.txt
outcomes:
- claim: behaviour-eeg-link
  outcome: reproduced
  notebook: eeg.ipynb
  output: claim:behaviour-eeg-link
  notes: All 25 participants have 804 trials in both. Cueing, side of the cue, colour and catch agree in every trial
    of 24 participants and in 99.0% of the trials of sub-05, where the table codes six catch trials as 2 and two of
    these stand six trials away from their trigger, all in the neutral run. Agreement with any other participant's table
    is at most 0.356.
  deviations:
  - The claim was added by the author of this attempt, as the decoding and potentials claims depend on it. It is not
    a claim of the paper.
- claim: fig2ab-rt-cueing-effect
  outcome: reproduced
  notebook: behaviour.ipynb
  output: claim:fig2ab-rt-cueing-effect
  measured: [676.8, 714.9, -38.1]
  notes: Congruent 676.8 ms, incongruent 714.9 ms, effect -38.10 ms (SE 4.35), negative in 25 of 25 participants.
    Mixed model chi-square 23.18, p = 1.5e-06 (paper 31.21). With the usual Laplace likelihood in place of lme4's objective
    71.94, and with RTs of 200 to 1200 ms only 23.05 and an effect of -37.84 ms. The paper's BIC minus AIC implies about
    12,722 trials, where the tables hold 12,596 correct ones.
  deviations:
  - The mixed model is this entry's own code for the objective of lme4's glmer, as R cannot be installed in the
    locked environment.
- claim: fig2cd-accuracy-no-cueing-effect
  outcome: reproduced
  assumed: true
  notebook: behaviour.ipynb
  output: claim:fig2cd-accuracy-no-cueing-effect
  measured: [0.904, 0.895, 0.0094]
  notes: Accuracy 0.9044 and 0.8950, effect 0.0094 (SE 0.0032), chi-square 3.63, p = 0.0569 (paper 2.12, 0.145), BIC
    8580 (paper 8995). The absence of a significant effect is fragile. Leaving out one participant gives p below 0.05 in 5 of
    25 cases, rescoring participants 5, 12 and 27 by their keys gives 0.047, and leaving out trials at the
    deadline gives 0.160. A paired t test over participants, not the paper's test, gives p = 0.007. Open for the paper's
    authors is what the value 11 of responseAcc means (participant 27, run 1, trial 95). Read as 1 it gives p = 0.057, as 0 0.061, and
    as the number 11 0.028.
  deviations:
  - One trial has the value 11 in responseAcc. It is assumed to be a mistyped 1, because its response (dk) is scored 1 in
    this participant's other trials with that stored key.
  - The mixed model is this entry's own code (Laplace approximation), as R cannot be installed in the locked
    environment.
- claim: accuracy-bayes-factor
  outcome: partially_reproduced
  notebook: behaviour.ipynb
  output: claim:accuracy-bayes-factor
  measured: 0.0519
  notes: With the random intercept kept in the null model (reading a) BF10 is 0.052, which favours the null model but is
    strong evidence by convention (below 1/10), not moderate. With no random effect in the null model (reading b) it is
    1.9e119. The paper's own chi-square of 2.12 with 14,000 trials gives about 0.024, and 0.28 would need about 106
    observations. For the paper's authors, which models, BICs and number of observations gave 0.28?
  deviations:
  - The mixed models are this entry's own code, as for the accuracy claim, with the value 11 read as 1.
- claim: fig2ef-drift-rate
  outcome: partially_reproduced
  notebook: behaviour.ipynb
  output: claim:fig2ef-drift-rate
  measured: [-0.344, 0.344]
  notes: Drift rate is lower on incongruent trials by 0.344 (95% HDI of the coefficient -0.401 to -0.291, posterior SD 0.028). The coefficient
    is within tolerance of -0.315 and the average effect is just outside 0.313 plus or minus 0.028. Under the five
    seeds it is 0.344, 0.345, 0.345, 0.345 and 0.345, the same outcome. Keeping trials at the 1.2 s deadline gives
    0.330, inside both. R-hat is 1.00 for the coefficient and up to 1.27 for other parameters. In 12 or 13 of 25
    participants the posterior sits at very high thresholds, with the errors left to the 5% outlier term.
  deviations:
  - HDDM cannot be installed here, so its model and sampler are written out in Python (exo_behav.py) from the source of
    version 1.0.1.
  - The four more seeds use chains of 1,500 samples, 500 of them burn-in, in place of 10,000 and 1,000.
- claim: table1-hddm-model-selection
  outcome: partially_reproduced
  notebook: behaviour.ipynb
  output: claim:table1-hddm-model-selection
  measured: [-5050.6, -4771.1, -5025.6]
  notes: DIC of the last chain for models 1, 2 and 3, as the script writes it (paper -4078.3, -3806.8, -4079.8); over all
    chains -5013.3, -4785.7 and -5048.6. Model 2 is closest to zero, above the others by 279.5 and 254.5 (paper 271.5 and
    272.9), and by 218 to 292 under the four more seeds, but every value is outside the tolerance. By the usual rule and the
    authors' script (lowest DIC) model 1 is selected with the claim's seed's last chain, model 3 over all its chains and
    under the other seeds, and never model 2. In model 1 the effect on drift is -0.023 (HDI -0.093 to 0.046) and that on
    nondecision time 37 ms (HDI 33 to 42), so the conclusion that cueing acts on drift rests on choosing the model with
    the highest DIC.
  deviations:
  - HDDM's model, sampler and DIC are written out in Python, as for fig2ef-drift-rate.
  - The four more seeds use chains of 1,500 samples, 500 of them burn-in.
- claim: fig3a-animacy-decoding
  outcome: partially_reproduced
  assumed: true
  notebook: eeg.ipynb
  output: claim:fig3a-animacy-decoding
  measured: [168, 520]
  notes: Cluster from 168 to 520 ms, p = 0.0009. The end matches and the start is 40 ms late. Under the four more seeds the
    cluster is 232 to 492, 180 to 504, 164 to 508 and 168 to 488 ms, partial each time. Open for the paper's authors is which components and trials were
    removed (Methods, "removed based on visual inspection" and "ft_rejectvisual function with the summary method"). The readings differ. Without trial
    rejection the cluster is 136 to 520 ms and with a stricter threshold (robust z 6.5) 128 to 496 ms, both reproduced; with
    thresholds of 10 and 15 it is 208 to 512 and 168 to 524 ms, at 128 Hz with rejection 174 to 518 ms, and with regular trials only 236 to 504
    ms, all partial. The mean over 128 to 520 ms is above zero in 17 of 25 participants (t = 3.57) and above all 20 draws with
    shuffled labels.
  deviations: &eegdev
  - Eye components are assumed to be those whose time course (1 to 10 Hz) correlates at 0.5 or more with a blink or a
    horizontal eye movement proxy from the frontal channels. The authors chose them by eye and give no list; 0.3 and 0.7 are shown as variants.
  - Rejected trials are assumed to be those whose variance, unfiltered or at 4 to 7 or 8 to 30 Hz, is most extreme for the
    participant, with one threshold set to leave the paper's mean numbers of trials (770 for the cue, 727 for the
    probe). The authors chose them by eye and give no list.
  - Independent components are computed with Picard, which maximises the likelihood of infomax, in place of runica.
- claim: fig3a-preprobe-decoding
  outcome: not_reproduced
  assumed: true
  notebook: eeg.ipynb
  output: claim:fig3a-preprobe-decoding
  notes: Mean from 0 to 250 ms above zero without significance, t(24) = 1.896, p = 0.0701 smoothed and 1.754, p = 0.0922
    unsmoothed (paper 2.174, 0.0398). Smoothed p under the five seeds is 0.070, 0.124, 0.088, 0.100 and 0.082. No trial rejection gives
    0.051 and thresholds of 6.5, 10 and 15 give 0.053, 0.101 and 0.054. Every reading gives p above 0.05. The direction is
    the paper's and the result is borderline, so it is not evidence that there is no effect. The question for the
    authors is that of fig3a-animacy-decoding.
  deviations: *eegdev
- claim: suppl-decoding-by-cue-side
  outcome: partially_reproduced
  assumed: true
  notebook: eeg.ipynb
  output: claim:suppl-decoding-by-cue-side
  measured: [88, 504]
  notes: Three significant clusters in place of one, 88 to 504 ms (p = 0.0004), 636 to 836 ms (0.0076) and 912 to 1,000 ms (0.0275);
    the first is given as measured. The strongest cluster under the four more seeds is 644 to 808, 80 to 524, 616 to 800 and 68
    to 512 ms, partial each time, as under every other reading and with a test up to 1,500 ms. Decoding within each side holds,
    so the side of the cue does not explain it. Open for the authors, besides the components and trials removed, is the window of the
    cluster test, which the paper does not state.
  deviations: *eegdev
- claim: suppl-preprobe-decoding-by-cue-side
  outcome: reproduced
  assumed: true
  seed_sensitive: true
  notebook: eeg.ipynb
  output: claim:suppl-preprobe-decoding-by-cue-side
  notes: t(24) = 2.260, p = 0.0331 smoothed and 2.170, p = 0.0402 unsmoothed (paper 2.464, 0.0211). The outcome depends on which
    trials are drawn for balancing. Smoothed p under the five seeds is 0.033, 0.085, 0.018, 0.068 and 0.008 (mean x 100 of 0.299,
    0.265, 0.391, 0.279 and 0.392), significant under three. No trial rejection gives 0.013 and 128 Hz 0.033. The question for
    the authors is that of fig3a-animacy-decoding.
  deviations: *eegdev
- claim: fig3b-searchlight-posterior
  outcome: reproduced
  assumed: true
  notebook: eeg.ipynb
  output: claim:fig3b-searchlight-posterior
  notes: Mean over 128 to 520 ms (x 1000) of 1.595 at the 15 posterior channels and 0.486 at the other 48 (paired t(24) = 2.24,
    p = 0.034), and the five highest electrodes (P8, O1, PO3, PO8, P6) are posterior. Both parts hold under the five
    seeds (posterior 1.468 to 1.745, other 0.486 to 0.580), to 504 ms, without trial rejection and with the code's choices
    (Laplacian, no balance over side), where the difference is not significant (p = 0.235). Open for the
    authors is what "predominantly" was judged on, as the paper gives no measure or test.
  deviations: *eegdev
- claim: fig4b-early-congruency-erp
  outcome: reproduced
  assumed: true
  notebook: eeg.ipynb
  output: claim:fig4b-early-congruency-erp
  measured: [136, 276]
  notes: Negative cluster from 136 to 276 ms, p = 0.0165 (p 0.0131 to 0.0165 over the five seeds). Mean difference over 136 to 284 ms
    -0.60 uV, below zero in 20 of 25 participants. The start is 144 ms with less or no smoothing. It holds at rejection
    thresholds from 5 to 15 (robust z). With thresholds of 30 and more or no rejection there is no negative cluster, as single
    participants (sub-14 above all) then have differences of 10 uV and more. Open for the authors are the
    trials removed and the meaning of the width of 3 samples passed to their smoothing function.
  deviations: &erpdev
  - Eye components are assumed to be those that correlate with a blink or eye movement proxy, and rejected trials those of the
    most extreme variance, with a threshold that leaves the paper's mean of 727 trials. The authors chose both by eye and give no list.
  - The smoothing function of the script is not deposited. Its width of 3 samples is taken as the SD of a Gaussian, and as
    its full width at half maximum in a second reading, with the same outcome.
  - Independent components are computed with Picard in place of runica.
- claim: fig4b-late-congruency-erp
  outcome: reproduced
  assumed: true
  notebook: eeg.ipynb
  output: claim:fig4b-late-congruency-erp
  measured: [544, 768]
  notes: Negative cluster from 544 to 768 ms, p = 0.0069 (p 0.0069 to 0.0092 over the five seeds). Mean difference over 536 to 756
    ms -0.74 uV, below zero in 19 of 25 participants. The readings and the dependence on trial rejection are those of the early
    cluster, and the questions for the authors are the same.
  deviations: *erpdev
findings:
- kind: metadata_insufficient
  severity: major
  notebook: eeg.ipynb
  output: finding-trigger-codes
  statement: The trigger codes 11 to 126 in the events files have no key. The README and the sidecars do not say which are
    encoding, cue, probe or catch trials, congruent, incongruent or neutral, or left or right. The key is only in the scripts of
    the paper's OSF project (e3gxj). Code 255, three times per recording, is explained nowhere.
- kind: data_missing
  severity: major
  notebook: eeg.ipynb
  output: finding-no-behaviour
  statement: The dataset holds no responses, response times or accuracy, and does not say which image was shown on which side, so
    neither the behaviour nor the decoding of animacy can be analysed from it alone. The tables are in the paper's OSF project
    (e3gxj, behavioral_data.zip), and match the triggers trial by trial.
- kind: metadata_error
  severity: minor
  notebook: eeg.ipynb
  output: finding-sidecar
  statement: The EEG sidecars of all participants name the amplifier BrainAmp and the stimulus software Presentation. The Methods name an
    actiCHamp and PsychoPy v2021.2.3.
- kind: other
  about: data
  severity: minor
  notebook: eeg.ipynb
  output: sanity
  statement: By the triggers the cue to probe interval is 264 to 426 ms, over 350 ms in 20.5% of regular trials, and the encoding to cue
    interval is about 1,532 ms. The Methods give 250 to 350 ms and 1,500 ms.
- kind: methods_unavailable
  statement: Which independent components and which trials were removed is not deposited, and both were chosen by eye. Could the
    authors share the lists? The start of the decoding cluster (128 to 236 ms) depends on the rule used in their place, and
    the preprobe test comes close to 0.05 under some rules.
- kind: methods_unavailable
  statement: Three details of the EEG analysis are not given. What measure is behind "predominantly" posterior in the searchlight, over which window
    was the cluster test of the supplementary figure run, and what does the width of 3 passed to the smoothing function of
    the potentials script mean, as that function is not deposited?
- kind: paper_inconsistency
  statement: The BF10 of 0.28 for accuracy does not follow from the reported chi-square of 2.12 and 14,000 trials, which give about
    0.024 by the BIC approximation. How was it computed?
- kind: paper_inconsistency
  statement: The paper selects the drift-rate-only model because its DIC is closest to zero, but the DICs are negative, so it is the
    highest and the worst of the three. The authors' script picks the lowest, which in Table 1 is the model with cueing on
    nondecision time only. In this attempt the model with both effects gives no effect on drift (-0.023, HDI -0.093 to 0.046) and
    one of 37 ms on nondecision time.
- kind: paper_inconsistency
  statement: The AIC and BIC reported for the response time model imply about 12,722 correct trials, where the deposited tables hold 12,596
    for the 25 participants, and the BIC reported for accuracy (8995) is higher than the 8580 found here. Were the
    reported models fitted on another version of the tables?
- kind: other
  about: paper
  statement: The trial tables on OSF have irregular values. responseAcc is 11 in one trial of participant 27, catch is 2 in six
    trials of participant 5, the files of participant 16 have the number 2 in the subject column, and in participants 5, 12 and
    27 the stored correct key is the opposite of the responses scored correct, with 7 trials scored the other way. Are these three participants' reversed keys intended?
- kind: code_mismatch
  statement: The deposited R script runs its last Wald test on a response time model (M2) where the text reports accuracy, and the
    participant script of the searchlight does not save the distance that the group script reads. The list of neighbouring
    electrodes gives P6 itself as a neighbour and labels channels 24 (C4) and 51 (P2) as F4 and Pz.
E
grep -n "—\|\brather\b" attempts/fuentes-guerra-2026-01.yaml; python3 -c "
import yaml,json,jsonschema
d=yaml.safe_load(open('attempts/fuentes-guerra-2026-01.yaml')); d['date']=str(d['date'])
jsonschema.validate(d,json.load(open('schemas/attempt.schema.json'))); print(len(d['outcomes']),len(d['findings']))
c=yaml.safe_load(open('claims/fuentes-guerra-2026.yaml')); print({x['id'] for x in c['claims']}^{x['claim'] for x in d['outcomes']})
for x in c['claims']: print(x['id'], [ (e.get('name'),e.get('value')) for e in x.get('expected',[])] )"
```

```
grep: /tmp/claude-1001/build/../../dev/null: No such file or directory
.
..
README.md
behaviour.ipynb
eeg.ipynb
entry.yaml
exo_behav.py
exo_eeg.py
requirements.in
requirements.lock.txt
Tue Dec 29 20:34:11 UTC 2026
Installed kernelspec registry-fuentes-guerra-2026 in executed/fuentes-guerra-2026/.venv/share/jupyter/kernels/registry-fuentes-guerra-2026
0 error(s)
pass  behaviour.ipynb  (1825 s)
pass  eeg.ipynb  (453 s)
Tue Dec 29 21:12:21 UTC 2026
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 6, in <module>
    for x in c['claims']: print(x['id'], [ (e.get('name'),e.get('value')) for e in x.get('expected',[])] )
                                            ^^^^^
AttributeError: 'str' object has no attribute 'get'
13 11
set()
fig2ab-rt-cueing-effect [(None, 678), (None, 715), (None, -37)]
fig2cd-accuracy-no-cueing-effect [(None, 0.9), (None, 0.89), (None, 0.008)]
```

**Agent calls Bash**

```bash
date -u; for n in behaviour eeg; do python3 $TMPDIR/show.py executed/fuentes-guerra-2026/$n.ipynb > $TMPDIR/$n.2; done
diff $TMPDIR/beh_final.txt $TMPDIR/behaviour.2; diff $TMPDIR/eeg_final.txt $TMPDIR/eeg.2 | cut -c1-260
python3 -c "
import yaml
for x in yaml.safe_load(open('claims/fuentes-guerra-2026.yaml'))['claims']: print(x['id'], x.get('expected'))"
python3 tools/entry.py all entries/fuentes-guerra-2026 2>&1 | tail; python3 tools/entry.py check entries/fuentes-guerra-2026 | tail -5; ls -a entries/fuentes-guerra-2026; git status --short
```

**Agent calls Bash**

```bash
sed -n '/^### 6. Hand over/,/^## /p' docs/protocol.md | head -90; $TMPDIR/venv/bin/python - <<'E'
import json,base64,os
for n in ("behaviour","eeg"):
    nb=json.load(open(f"executed/fuentes-guerra-2026/{n}.ipynb")); k=0
    for c in nb["cells"]:
        for o in c.get("outputs",[]):
            if "image/png" in o.get("data",{}):
                k+=1; open(f"{os.environ['TMPDIR']}/{n}{k}.png","wb").write(base64.b64decode(o["data"]["image/png"])); print(n,k)
            if o.get("name")=="stderr": print("STDERR",n,"".join(o["text"])[:300])
E
```

```
Tue Dec 29 21:12:29 UTC 2026
133c133
< 247 s
---
> 248 s
148c148
< 764 s
---
> 761 s
163c163
< 462 s
---
> 461 s
105c105
< 25 recordings streamed and reduced in 299 s
---
> 25 recordings streamed and reduced in 301 s
214a215,220
> 250 Hz, rejection at robust z 6.5: 128 to 496 ms, sum t 259.6, p 0.0012
>     outcome at 0.05: reproduced; at 0.025: reproduced
[... 96 more lines not kept]
```

```
### 6. Hand over for verification

Do not verify your own attempt. Give the verifier:

- the executed notebook with the conclusion cells and the summary removed;
- the helper module;
- the claims file.

`python tools/entry.py handover entries/<name>` builds these in
`executed/<name>/handover/` from the executed copy. The verifier also gets the
paper, under `paper/`, but checks the analysis against the claims file, and a
method detail the author took from the paper against the passage the author
cites. A place where the claims file misreads the paper is reported; the
revision adds it to `questions/<paper>.yaml` as a question for a reader, as in
step 1.6, and does not change the claim. A reader answers it after the
attempt, in an `answer` run started by hand; the claim's outcome stays as
tested on the claims file, and a later attempt takes up any change.

After the first round, fix what it found, re-run, and hand over the full
executed notebook for the second round. Record each round under
[... 23 more lines not kept]
```

**Agent**

Two full runs give identical numbers. A look at the figures, then handover.

**Agent calls Bash**

```bash
rm -rf entries/fuentes-guerra-2026/__pycache__; ls -la scripts | head -5; python3 tools/entry.py handover entries/fuentes-guerra-2026; ls -la executed/fuentes-guerra-2026/handover; grep -c "Result:" executed/fuentes-guerra-2026/handover/*.ipynb; git check-ignore executed; $TMPDIR/venv/bin/python -c "
import os
from PIL import Image
t=os.environ['TMPDIR']; im=[Image.open(f'{t}/{n}.png').convert('RGB') for n in ('behaviour1','eeg1','eeg2','eeg3')]
W=max(i.width for i in im); o=Image.new('RGB',(W,sum(i.height for i in im)),'white'); y=0
for i in im: o.paste(i,(0,y)); y+=i.height
o.save(t+'/figs.png')"; rm -rf entries/fuentes-guerra-2026/__pycache__; python3 tools/entry.py check entries/fuentes-guerra-2026; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs.png"
}
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 17:54 scripts
wrote executed/fuentes-guerra-2026/handover
total 460
drwxr-xr-x 2 runner runner   4096 Dec 29 21:13 .
drwxr-xr-x 4 runner runner   4096 Dec 29 21:12 ..
-rw-r--r-- 1 runner runner  63443 Dec 29 21:12 behaviour.ipynb
-rw-r--r-- 1 runner runner 303123 Dec 29 21:12 eeg.ipynb
-rw-r--r-- 1 runner runner  25524 Dec 29 21:12 exo_behav.py
-rw-r--r-- 1 runner runner  21831 Dec 29 21:12 exo_eeg.py
-rw-r--r-- 1 runner runner  34463 Dec 29 21:13 fuentes-guerra-2026.yaml
executed/fuentes-guerra-2026/handover/behaviour.ipynb:0
executed/fuentes-guerra-2026/handover/eeg.ipynb:0
executed
0 error(s)
Tue Dec 29 21:13:33 UTC 2026
```

Result: no output.

**Agent**

The attempt on Fuentes-Guerra Toral et al. (2026) is finished and handed over. All 13 claims were tested and none is blocked: 7 reproduced, 5 partially reproduced and 1 not reproduced. Both notebooks run cleanly and `entry.py check` gives 0 errors. Nothing was committed or pushed.

## 1. Outcomes

| Claim | Outcome | Result here (paper) |
|---|---|---|
| `behaviour-eeg-link` (added by me) | reproduced | 25 of 25 participants match over 804 trials; sub-05 agrees on 99.0% |
| `fig2ab-rt-cueing-effect` | reproduced | 677 and 715 ms, effect -38.1 ms (-37) |
| `fig2cd-accuracy-no-cueing-effect` | reproduced, assumed, fragile | p = 0.057 (0.145) |
| `accuracy-bayes-factor` | partially reproduced | BF10 0.052 (0.28) |
| `fig2ef-drift-rate` | partially reproduced | 0.344 (0.313 ± 0.028) |
| `table1-hddm-model-selection` | partially reproduced | same order, DICs about 950 lower |
| `fig3a-animacy-decoding` | partially reproduced, assumed | 168 to 520 ms (128 to 520) |
| `fig3a-preprobe-decoding` | not reproduced, assumed | p = 0.070 (0.040) |
| `suppl-decoding-by-cue-side` | partially reproduced, assumed | three clusters between 88 and 1,000 ms (one, 200 to 1,000) |
| `suppl-preprobe-decoding-by-cue-side` | reproduced, assumed, seed-sensitive | p = 0.033 (0.021); significant under 3 of 5 seeds |
| `fig3b-searchlight-posterior` | reproduced, assumed | the five highest electrodes are all posterior |
| `fig4b-early-congruency-erp` | reproduced, assumed | 136 to 276 ms (136 to 284) |
| `fig4b-late-congruency-erp` | reproduced, assumed | 544 to 768 ms (536 to 756) |

## 2. Dataset, assumptions and questions

**Dataset findings (ds007180 1.0.0)**
- **Major:** the trigger codes have no key.
- **Major:** there are no responses and no record of which image was shown where. Both are only in the paper's OSF project (e3gxj), so that project should also be listed as one of the paper's datasets.
- **Minor:** the sidecars name a different amplifier and different stimulus software than the Methods.
- **Minor:** 20.5% of cue-to-probe intervals exceed the stated 350 ms.

**Assumptions**
- **Eye components and rejected trials:** the authors chose both by eye and give no lists, so I used rules. The trial threshold is set to leave the paper's mean trial counts.
    - The start of the decoding cluster depends on this rule. Two of the variants, no rejection and a stricter threshold, would reproduce the claim.
    - Both probe-potential clusters hold at robust z thresholds from 5 to 15. They disappear if the most extreme trials are kept.
- **Accuracy value of 11:** one trial has this value, and I read it as a mistyped 1. Taken as a number it would give p = 0.028.

**Questions for the paper's authors** (all in the record)
- Which components and trials were removed?
- How was "predominantly posterior" judged?
- What was the window of the supplementary cluster test?
- What does the smoothing width of 3 mean?
- How was BF10 = 0.28 computed? The paper's own chi-square gives about 0.024.
- Why choose the model whose DIC is closest to zero? With negative DICs that is the worst fit. In the model with both effects, the drift effect vanishes and cueing acts on nondecision time (37 ms).
- Were the models fitted on another version of the tables? The reported AIC and BIC imply about 12,722 correct trials, and the tables hold 12,596.
- Are the reversed answer keys of participants 5, 12 and 27 intended?

I have no questions for a reader.

## 3. Protocol points

1. **Claim fields:** it is unclear whether the author may set `data`, `where` and `depends_on` in the claims file. I added them and left statements, expected values and criteria untouched.
2. **Link claims:** the author's right to add one is only implied. I added `behaviour-eeg-link` and marked it as mine.
3. **OSF project:** it is both the paper's own data and "outside the dataset". I used `elsewhere` for behaviour, `with_inputs` for decoding and `with_labels` for the potentials.
4. **Five seeds:** the rule does not fit long MCMC runs. The claim's seed got the full 10,000 samples per chain and the other four got 1,500.
5. **Deterministic steps:** the seed rule does not cover them. The ICA has a fixed start, so I did not reseed it.
6. **`assumed` when all readings agree:** step 1.6 can be read as not needing it. I set it wherever an unpublished by-eye choice underlies the result.
7. **Seed-sensitive outcomes:** the claim's own seed decides, even at 3 of 5. I followed that and set the flag.
8. **Two expected values for one quantity:** `fig2ef-drift-rate` has 0.315 and 0.313 with different tolerances, and the outcome turns on the narrower one. I applied it as written.
9. **Several clusters:** the protocol does not say which to give as `measured`. I gave the strongest and listed the rest in the notes.
10. **Software that cannot be installed:** there is no guidance for R or HDDM. I rewrote their models in Python from the published definitions and recorded this as a deviation.
11. **No files on disk:** it is unclear whether this covers development. The entry reads everything into memory, but I kept temporary copies of the OSF scripts and the behaviour zip outside the repo.
12. **Text edits force a full re-run:** correcting notebook prose changes the entry's hash, which cost a second 38-minute run.

## 4. Runtime and failures

- **Runtime:** behaviour takes about 30 minutes, mostly sampling, and EEG about 8. That is over the ten-minute aim and under the sixty-minute limit. Two full runs gave identical results wherever they overlap.
- **Time used:** the work ended at 21:13 UTC, before the 22:17 cut-off.
- **Installation:** HDDM and PyMC 2 would not install, and R is not available.
- **Convergence:** some participant-level drift-model parameters did not fully converge (R-hat up to 1.27). The cueing effect did (1.00).
- **Fixed on the way:** missed blink components in two participants, and the value 11 being counted as a number.

The record is `attempts/fuentes-guerra-2026-01.yaml`, and the verifier's files are in `executed/fuentes-guerra-2026/handover/`.

## End of run

85 turns, 169 minutes, $8.46 at API prices, result: success.
