# moerel-2025 · author · run 53340420353

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R paper entries claims attempts | head -80
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md; cat claims/moerel-2025.yaml
```

```
<persisted-output>
Output too large (54.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/11ea54da-5d6c-4b04-b98b-620819ae2aee/tool-results/bg3h4h78q.txt

Preview (first 2KB):
Sat Jan  2 18:56:20 UTC 2027
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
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
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/moerel-2025.yaml",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Encore Science: the registry
2	
3	Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
4	
5	Agents, and people, try to reproduce the key findings of papers from the open
6	data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
7	here: the notebooks when it works, and the reason when it does not.
8	
9	- **For the archive:** evidence of whether each dandiset is complete and
10	  accurate enough to support the findings of its paper.
11	- **For analysts:** working notebooks to build new analyses on.
12	
13	Status: pilot. All eight pilot targets have been attempted and checked by an
14	independent agent.
15	
16	**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
17	
18	## Reading the outcomes
19	
20	An outcome says what one attempt could recover from the data in a dandiset,
[... 139 more lines not kept]
```

```
1	# Claims for Moerel et al. (2025), "Neural decoding of competitive decision-making in
2	# Rock-Paper-Scissors", doi:10.1093/scan/nsaf101. Data: OPENNEURO ds006761,
3	# version 1.0.0 (the version the paper cites, Data availability).
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2027-01-02, protocol as stated in docs/protocol.md. No data of the dataset were looked at.
7	#
8	# TEXT READ. The full text as served by PubMed Central (PMC12628313, JATS flattened), with main text,
9	# Methods and figure legends. It names no supplement. No PDF was supplied. The figures were read from
10	# the authors' own PNG files in the OSF project below (figures/Figure1.png to Figure3.png).
11	#
12	# CODE READ. OSF project yjxkn (doi:10.17605/OSF.IO/YJXKN), folder code/, files dated 2025-01-10. OSF
13	# has no commits, so the first 12 characters of each sha256 are given. Called [S1] and so on below.
14	#   [S1]  step1_preprocessing.m      897eddd1d3cc   epoching, channel repair, down-sampling
15	#   [S2a] step2a_decoding.m          04da3c1d1144   baseline, time bins, decoding, searchlight
16	#   [S2b] step2b_markovchain.m       8dad11fbfa3c   Markov chain
17	#   [S3a] step3a_plot_Fig1.m         10699e7e94bf   behavioural measures and Figure 1
18	#   [S3b] step3b_plot_Fig2_Fig3.m    d77b10794a23   Bayes factors, Figures 2 and 3
19	#   [BF]  helper_files/bayesfactor_R_wrapper.m  a8a7f97f9bb5   call to ttestBF in R
20	# The project also holds example data and derivatives of pair 1. They were not opened.
[... 394 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/design.md"
}
```

```
1	# Reproduction registry: design
2	
3	Status: draft for discussion. "Reproduction registry" is a working name.
4	
5	## Goal
6	
7	Agents work through the dandisets on the DANDI Archive that have an associated
8	paper. For each one, an agent tries to reproduce the paper's key findings and
9	figures from the open data, writes the analysis as a notebook, and registers it
10	here. People can deposit too, but most deposits are expected to come from
11	agents.
12	
13	This serves two purposes:
14	
15	1. **Check the data.** A finding that can be reproduced shows the dandiset is
16	   complete and accurate enough to support it. A finding that cannot be
17	   reproduced, with the reason, tells the data owner and the archive what is
18	   missing.
19	2. **Give analysts a starting point.** Someone who wants to test a new
20	   hypothesis on a dandiset starts from notebooks that already load the data
[... 281 more lines not kept]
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

**Agent calls Glob**

```json
{
 "pattern": "{paper,entries,claims,attempts,tools}/**/*"
}
```

```
tools/author_notes.py
tools/build_dryad_targets.py
tools/claims_check.py
tools/stage_files.py
tools/entry.py
tools/paper_keys.py
tools/progress.py
tools/blind.sh
tools/build_openneuro_targets.py
tools/papers_manifest.py
tools/paper_records.py
tools/build_physionet_targets.py
tools/build_zenodo_targets.py
tools/datasets.py
tools/paper_match.py
tools/build_osf_targets.py
tools/submission.py
tools/build_figshare_targets.py
tools/archive_transcripts.sh
tools/agent_run.py
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la paper entries/fouke-2025; wc paper/*; cat papers/datasets/moerel-2025.yaml; ls papers/author-notes | grep moerel; ls questions | grep moerel; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat attempts/fouke-2025-01.yaml | head -c 14000; python - <<'E'
import json,glob
for f in glob.glob('entries/fouke-2025/*.ipynb'):
    nb=json.load(open(f)); print(f,nb['metadata'])
    for c in nb['cells'][:6]+nb['cells'][-3:]: print('---',c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:1800])
E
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
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR; python - <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds006761", tag: "1.0.0") { created description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds006761"){snapshots{tag created}} }'
r=urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'Content-Type':'application/json','User-Agent':'registry-client'})
d=json.load(urllib.request.urlopen(r))['data']
print(d['dataset'],d['snapshot']['description'],d['snapshot']['created'])
fs=[f for f in d['snapshot']['files'] if not f['directory']]
print(len(fs),sum(f['size'] for f in fs)/1e9)
for f in fs[:40]+fs[-25:]: print(f['filename'],f['size'],f['annexed'],f['id'],f['urls'][0][:140])
for n in ['dataset_description.json','README','README.md','participants.tsv','participants.json']:
    for f in fs:
        if f['filename']==n: print('=====',n); print(urllib.request.urlopen(f['urls'][0]).read().decode())
E
```

```
{'snapshots': [{'tag': '1.0.0', 'created': '2025-10-08T06:16:05.000Z'}]} {'Name': 'Neural decoding of competitive decision-making in Rock-Paper-Scissors', 'ReferencesAndLinks': ['https://doi.org/10.17605/OSF.IO/YJXKN', 'https://doi.org/10.1093/scan/nsaf101'], 'HowToAcknowledge': 'Moerel, D., Grootswagers, T., Chin, J. L., Ciardo, F., Nijhuis, P., Quek, G. L., Smit, S. & Varlet, M. (2025). Neural decoding of competitive decision-making in Rock-Paper-Scissors. Social Cognitive And Affective Neuroscience, nsaf101. doi: https://doi.org/10.1093/scan/nsaf101'} 2025-10-08T06:16:05.000Z
150 83.755269687
CHANGES 33 False 19750cbcfb239e21c40e2ae107b4fb029015efa0 https://s3.amazonaws.com/openneuro.org/ds006761/CHANGES?versionId=8Y1fgm36OlUiMHYaD9kBgV7T4yKtHse5
dataset_description.json 1031 False acc94298d1896288baa103e364080ac75033acb3 https://s3.amazonaws.com/openneuro.org/ds006761/dataset_description.json?versionId=nY.jVkMQwJO9CwSIPmCMx9clwyr1bLGG
.gitattributes 538 False 1ed102cce16c6f092838606d7ecf8ab699ed8284 https://s3.amazonaws.com/openneuro.org/ds006761/.gitattributes?versionId=R4aJu3mwsprg6BzpyA.t99TFV2nzhVuO
README.txt 613 False 0ee673cc357aba5d18f0113849c4e85f250fffa0 https://s3.amazonaws.com/openneuro.org/ds006761/README.txt?versionId=dS1zX5eyol7AOSBWG9TR2Tdq_0pjrFJ7
participants.json 1606 False 5658f4739a663eef3dfb7721c7940c3f41b029ec https://s3.amazonaws.com/openneuro.org/ds006761/participants.json?versionId=eu.hZ89cTDvc6PhmWodLLMcmALqwJDsQ
participants.tsv 1464 False 2a8fb10cff8028c670f4d4726cb05f795831a27c https://s3.amazonaws.com/openneuro.org/ds006761/participants.tsv?versionId=Avu5x4VsDVhmlpzeJlp1jWkLZBu5dvxz
sub-34/.DS_Store 6148 True SHA256E-s6148--3ff250a8ee2ad81f58237d307cbb9fc8cf704fbb57afd2b702e7cd63166b2c00.DS_Store https://s3.amazonaws.com/openneuro.org/ds006761/sub-34/.DS_Store?versionId=mHeo_BD8KcAqIKYj6BA9vKEUXwZzbwmN
sub-34/eeg/sub-34_task-RPS_eeg.bdf 2064693760 True SHA256E-s2064693760--ea467af3b2c6c0d501bb696571beb7b330443281051ac9527c3c04bbb23
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat paper/*.txt | cut -c1-6000 | head -90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/meta.py <<'E'
import json,urllib.request,io,pandas as pd,numpy as np,pickle,os
q='{ snapshot(datasetId: "ds006761", tag: "1.0.0") { files(recursive: true) { filename size directory id urls } } }'
r=urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'Content-Type':'application/json','User-Agent':'registry-client'})
fs={f['filename']:f for f in json.load(urllib.request.urlopen(r))['data']['snapshot']['files']}
get=lambda n: urllib.request.urlopen(fs[n]['urls'][0]).read()
print(get('README.txt').decode(),get('sub-34/eeg/sub-34_task-RPS_eeg.json').decode(),get('sub-34/eeg/sub-34_task-RPS_events.json').decode(),get('CHANGES').decode())
subs=sorted({k[:6] for k in fs if k.startswith('sub-')}); print(len(subs),subs)
for s in subs:
    e=pd.read_csv(io.BytesIO(get(f'{s}/eeg/{s}_task-RPS_events.tsv')),sep='\t')
    if s=='sub-01': print(e.head(8).to_string(),e.dtypes)
    h=urllib.request.urlopen(urllib.request.Request(fs[f'{s}/eeg/{s}_task-RPS_eeg.bdf']['urls'][0],headers={'Range':'bytes=0-99999'})).read()
    nch=int(h[252:256]); labs=[h[256+16*i:272+16*i].decode().strip() for i in range(nch)]
    sp=256+nch*216; spr=[int(h[sp+8*i:sp+8*i+8]) for i in range(nch)]
    print(s,len(e),nch,set(spr),int(h[236:244]),float(h[244:252]),labs[0],labs[64:66],labs[-20:] if s=='sub-01' else '',h[168:184], {c:sorted(e[c].unique().tolist())[:6] if e[c].nunique()<7 else (e[c].min(),e[c].max()) for c in e.columns[1:]} if 1 else '')
E
python $TMPDIR/meta.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/meta.py", line 1, in <module>
    import json,urllib.request,io,pandas as pd,numpy as np,pickle,os
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd  sed -n '/## Methods/,/## Discussion/p' paper/*.txt | head -c 28000; uv venv -q $TMPDIR/v --python 3.12 && uv pip install -q --python $TMPDIR/v/bin/python numpy scipy pandas matplotlib mne threadpoolctl numba fsspec aiohttp requests ipykernel nbformat; df -h $TMPDIR
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p osf && python3 - <<'E'
import json,urllib.request
def g(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'registry-client'})))
def walk(u,p=''):
    while u:
        d=g(u)
        for x in d['data']:
            a=x['attributes']
            if a['kind']=='folder': walk(x['relationships']['files']['links']['related']['href'],p+a['name']+'/')
            else:
                print(p+a['name'],a['size'],x['links']['download'])
                if p.startswith('code/') and a['size']<200000:
                    open('osf/'+a['name'],'wb').write(urllib.request.urlopen(x['links']['download']).read())
        u=d['links'].get('next')
walk('https://api.osf.io/v2/nodes/yjxkn/files/osfstorage/')
E
sha256sum osf/*; cat osf/step1*.m osf/step2a*.m
```

Result: not kept, because it reads the paper's text.

```
code/step1_preprocessing.m 6899 https://osf.io/download/5dq83/
code/step2a_decoding.m 10343 https://osf.io/download/nvdpt/
code/step2b_markovchain.m 10064 https://osf.io/download/5c9xt/
code/step3a_plot_Fig1.m 12529 https://osf.io/download/4b6ef/
code/step3b_plot_Fig2_Fig3.m 18161 https://osf.io/download/vw4dg/
code/helper_files/bayesfactor_R_wrapper.m 4800 https://osf.io/download/p9tkr/
code/helper_files/biosemi64.mat 875 https://osf.io/download/xekwy/
example_data/sub-01/eeg/sub-01_task-RPS_eeg.bdf 3223590912 https://osf.io/download/qsef8/
example_data/sub-01/eeg/sub-01_task-RPS_eeg.json 618 https://osf.io/download/tmub7/
example_data/sub-01/eeg/sub-01_task-RPS_events.tsv 22754 https://osf.io/download/8vtrb/
example_data/sub-01/eeg/sub-01_task-RPS_events.json 1220 https://osf.io/download/gm7dy/
example_data/derivatives/pair-01_player-1_task-RPS_eeg.mat 315008849 https://osf.io/download/sb4ce/
example_data/derivatives/pair-01_player-1_task-RPS_decoding.mat 26593 https://osf.io/download/2ur4d/
example_data/derivatives/pair-01_player-2_task-RPS_eeg.mat 302745240 https://osf.io/download/yk6zf/
example_data/derivatives/pair-01_player-2_task-RPS_decoding.mat 26850 https://osf.io/download/jycsx/
figures/Figure1.png 4083520 https://osf.io/download/grvtf/
figures/Figure2.png 3475633 https://osf.io/download/qh2bn/
figures/Figure3.png 3030698 https://osf.io/download/5wh6e/
a8a7f97f9bb56dc637018e164b75816645a3aa91fe7188b8322d818c6513cf7a  osf/bayesfactor_R_wrapper.m
a2f17d458f3249238e11b2396dd0dd60f08b19e50235e7b7b715d04d13446a10  osf/biosemi64.mat
[... 418 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat step2b*.m bayes*.m; sed -n 1,330p step3a*.m
```

```
%% RPS markov chain
% 
% Predict the response of the player based on N previous trials. We use the
% accuracy as a measure of predictability of the player. We use different
% window sizes of 5 - 100 previous trials.
%
% Toolboxes needed: n/a
%
% Notes:
%   - We excluded pair 10 (major CMS issues for ppt 2), 23 (no triggers),
%   and 24 (major CMS issues for ppt 2 - first 32 trials only)

clearvars; clc;

%% Set the path
path_to_data = '../data';

%% Set parameters
pair_ids = [1:9,11:22,25:34];   % Pair IDs (Pair 10 (major CMS issues for ppt 2), 23 (no triggers), and 24 (major CMS issues for ppt 2 - first 32 trials only) were excluded)
num_pairs = size(pair_ids,2);   % Number of pairs
[... 644 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat step3b*.m | head -230
```

```
%% Plot decoding
%
% Toolboxes needed: fieldtrip (we used version 20240110 here), cosmomvpa,
% bayesfactor wrapper (included, see https://github.com/LinaTeichmann1/BFF_repo).
%
% Notes:
%   - We excluded pair 10 (major CMS issues for ppt 2), 23 (no triggers),
%   and 24 (major CMS issues for ppt 2 - first 32 trials only)

clearvars; clc;

%% Set the path
path_to_data = '../data';
if ~exist(fullfile(path_to_data,'derivatives','plots'),'dir')
    mkdir(fullfile(path_to_data,'derivatives'),'plots');
end

%% Set parameters
pair_ids = [1:9,11:22,25:34];   % Pair IDs (Pair 10 (major CMS issues for ppt 2), 23 (no triggers), and 24 (major CMS issues for ppt 2 - first 32 trials only) were excluded)
num_pairs = size(pair_ids,2);   % Number of pairs
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
s=open('meta.py').read()
a,b=s.split("for s in subs:\n",1)
b="def one(s):\n"+b.replace("    print(s,len(e)","    return (s,len(e)")
b=b.rstrip()
b+="\nfrom concurrent.futures import ThreadPoolExecutor\nfor r in ThreadPoolExecutor(12).map(one,subs): print(*r)\n"
open('meta.py','w').write(a+b)
E
time v/bin/python -I meta.py
v/bin/python -I - <<'E'
import scipy.io,mne,numpy as np,os
m=scipy.io.loadmat(os.environ['TMPDIR']+'/osf/biosemi64.mat'); k=[x for x in m if x[0]!='_']; b=m[k[0]]; print(k,b.shape,b[:3],np.linalg.norm(b,axis=1)[:5])
mo=mne.channels.make_standard_montage('biosemi64'); print(mo.ch_names)
p=np.array(list(mo.get_positions()['ch_pos'].values())); p=p/np.linalg.norm(p,axis=1)[:,None]; print(p[:3]); 
for R in (b/np.linalg.norm(b,axis=1)[:,None],):
  d=lambda q:np.linalg.norm(q[:,None]-q[None],axis=-1)
  print('max dist diff',abs(d(R)-d(p)).max())
E
nproc; (time curl -s -o /dev/null -r 0-400000000 "https://s3.amazonaws.com/openneuro.org/ds006761/sub-01/eeg/sub-01_task-RPS_eeg.bdf?versionId=caPZYCM6pWHW6A7TJUHxc9VJua4osxTu") 2>&1
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in cosmo_average_samples cosmo_chunkize cosmo_classify_lda cosmo_randperm cosmo_rand cosmo_sample_unique cosmo_meeg_chan_neighborhood cosmo_meeg_chan_neighbors cosmo_neighborhood cosmo_crossvalidate cosmo_independent_samples_partitioner; do echo "##### $f"; curl -s https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/v1.1.0/mvpa/$f.m | grep -vE '^\s*%' ; done | head -1400
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; git ls-remote --tags https://github.com/CoSMoMVPA/CoSMoMVPA.git; mkdir -p cosmo; for f in cosmo_average_samples cosmo_chunkize cosmo_classify_lda cosmo_randperm cosmo_rand cosmo_sample_unique cosmo_meeg_chan_neighborhood cosmo_meeg_chan_neighbors cosmo_neighborhood cosmo_crossvalidate cosmo_index_unique cosmo_independent_samples_partitioner; do (curl -s https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/$f.m -o cosmo/$f.m) & done; wait; wc -l cosmo/*; for f in cosmo_average_samples cosmo_chunkize cosmo_classify_lda cosmo_randperm cosmo_rand cosmo_sample_unique cosmo_meeg_chan_neighborhood; do echo "##### $f"; grep -vE '^\s*%|^\s*$' cosmo/$f.m; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -vE '^\s*$' cosmo/cosmo_meeg_chan_neighbors.m | sed -n 1,400p; v/bin/python -I - <<'E'
import scipy.io,mne,numpy as np,os
b=scipy.io.loadmat(os.environ['TMPDIR']+'/osf/biosemi64.mat')['biosemi64']
mo=mne.channels.make_standard_montage('biosemi64');n=mo.ch_names
p=np.array(list(mo.get_positions()['ch_pos'].values())); p=p/np.linalg.norm(p,axis=1)[:,None]
d=lambda q:np.linalg.norm(q[:,None]-q[None],axis=-1)
A,B=d(b)<=.5,d(p)<=.5
i,j=np.where(A!=B); print([(n[a],n[c],d(b)[a,c],d(p)[a,c]) for a,c in zip(i,j) if a<c])
print([(n[k],np.round(np.linalg.norm(b[k]-p[k]),3)) for k in np.argsort(-np.linalg.norm(b-p,axis=1))[:6]])
E
```

```
function neighbors = cosmo_meeg_chan_neighbors(ds, varargin)
    % find neighbors of MEEG channels
    %
    % neighbors=cosmo_meeg_chan_neighbors(ds, ...)
    %
    % Inputs:
    %   ds                  MEEG dataset struct
    %   'label', lab        Labels to return in output, one of:
    %                       'layout'    : determine neighbors based on layout
    %                                     associated with ds (default). All
    %                                     labels in the layout are used as
    %                                     center labels.
    %                       'dataset'   : determine neighbors based on labels
    %                                     present in ds. Only labels present in
    %                                     ds are used as center labels
    %                       {x1,...,xn} : use labels x1 ... xn
    %   'chantype', tp      (optional) channel type of neighbors, can be one of
    %                       'eeg', 'meg_planar', 'meg_axial', or
    %                       'meg_combined_from_planar'.
    %                       Use 'all' to use all channel types associated with
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p c11 ft; C=https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/v.1.1.0/mvpa; F=https://raw.githubusercontent.com/fieldtrip/fieldtrip/20240110
for f in cosmo_average_samples cosmo_chunkize cosmo_classify_lda cosmo_rand cosmo_sample_unique cosmo_meeg_chan_neighborhood cosmo_meeg_chan_neighbors cosmo_index_unique cosmo_meeg_find_layout; do curl -s $C/$f.m -o c11/$f.m & done
curl -s $F/ft_resampledata.m -o ft/ft_resampledata.m & curl -s $F/ft_channelrepair.m -o ft/ft_channelrepair.m & curl -s $F/template/layout/biosemi64.lay -o ft/biosemi64.lay & wait
wc -l c11/* ft/*; for f in c11/*; do b=$(basename $f); [ -f cosmo/$b ] && { echo "== $b"; diff -wB <(grep -vE '^\s*%' $f | tr -d ' \n' | fold -w 200) <(grep -vE '^\s*%' cosmo/$b| tr -d ' \n' | fold -w 200) | head -12; }; done
grep -n -A25 'function.*nearest_neighbors_from_distance' c11/cosmo_meeg_chan_neighbors.m; sed -n '/^% Determine\|^% set the defaults/,$p' ft/ft_resampledata.m | grep -vE '^\s*$' | sed -n 1,230p; cat ft/biosemi64.lay | head -70
```

```
316 c11/cosmo_average_samples.m
   274 c11/cosmo_chunkize.m
   188 c11/cosmo_classify_lda.m
   187 c11/cosmo_index_unique.m
   277 c11/cosmo_meeg_chan_neighborhood.m
   578 c11/cosmo_meeg_chan_neighbors.m
   250 c11/cosmo_meeg_find_layout.m
   213 c11/cosmo_rand.m
   108 c11/cosmo_sample_unique.m
    66 ft/biosemi64.lay
   488 ft/ft_channelrepair.m
   443 ft/ft_resampledata.m
  3388 total
== cosmo_average_samples.m
4,15c4,15
< :),1);slice_ids(row)=sample_ids(1);endendds_avg=cosmo_slice(ds,slice_ids,1,false);ds_avg.samples=mu;functionsplit_idxs=get_split_indices(ds,opt)persistentcached_sa;persistentcached_opt;persistentcache
< d_split_idxs;if~(isstruct(ds)&&...isfield(ds,'samples')&&...isfield(ds,'sa'))error(['Firstargumentmustbeadatasetstructfieldfields'...'samplesandsa']);endif~(isequal(cached_opt,opt)&&...isequal(cached_
< sa,ds.sa))split_by=opt.split_by;if~iscellstr(split_by)error('''split_by''mustbeacellwithstrings');endn_dim=numel(split_by);ifn_dim==0cached_split_idxs={(1:size(ds.samples,1))'};elsevalues=cell(n_dim,1
< );fork=1:numel(split_by)key=split_by{k};if~isfield(ds.sa,key)error('Missingfield''%s''in.sa',key);endvalues{k}=ds.sa.(key);endcached_split_idxs=cosmo_index_unique(values);endcached_sa=ds.sa;cached_opt
< =opt;endsplit_idxs=cached_split_idxs;function[idx,value]=get_mutually_exclusive_param(opt,names,...default_idx,default_value)idx=[];value=[];n=numel(names);fork=1:nkey=names{k};ifisfield(opt,key)value
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/weighted/,$p' ft/ft_channelrepair.m | grep -vE '^\s*$|^%' | sed -n 1,200p; for i in 2ur4d jycsx; do curl -sL https://osf.io/download/$i/ -o osf/dec_$i.mat; done; ls -la osf; v/bin/python -I - <<'E'
import scipy.io,os,numpy as np
for i in ('2ur4d','jycsx'):
    m=scipy.io.loadmat(os.environ['TMPDIR']+f'/osf/dec_{i}.mat',simplify_cells=True)
    for t in range(4):
        d=m['decoding_accuracy'][t]; print(i,t,d['sa'],np.round(d['samples'],4)); s=m['searchlight_acc'][t]
    print(s['samples'].shape, s['a']['fdim'], {k:np.shape(v) for k,v in s['fa'].items()})
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  mkdir -p entries/moerel-2025; cat > entries/moerel-2025/rps.py <<'E'
"""Loading and measures for OPENNEURO:ds006761 (Moerel et al. 2025, Rock-Paper-Scissors EEG).

Where the parameters come from. "[S1]", "[S2a]", "[S2b]", "[S3a]", "[S3b]" and "[BF]" are the
scripts of the paper's code (OSF yjxkn), as named in the header of claims/moerel-2025.yaml, and
"Methods" is the paper. FieldTrip is release 20240110 (Methods) and CoSMoMVPA release 1.1.0
(Methods); their rules were read in the source of those releases.

Reading
- Epoch of -410 to +10240 samples around `onset_sample`, counted from 1 (Methods, EEG acquisition
  and pre-processing; [S1], TRL).
- Player 1 is the channels 2-A1 to 2-B32 and player 2 is 1-A1 to 1-B32 ([S1]: the numbering of
  the EEG file does not match that of the behaviour).
- The channel names are those of the BioSemi 64 layout, in the order A1 to A32, B1 to B32 ([S1]).

Temporal steps (linear, the same for every channel, so they are one matrix, `temporal_weights`)
- Down-sampling to 256 Hz (Methods) as ft_resampledata does it: the epoch mean is removed, MATLAB's
  `resample` (a Kaiser window with beta 5, 10 samples each side at the low rate) is applied, and
  the mean is put back.
- Baseline of -200 to 0 ms before each of the three screens, at 0, 2 and 4 s (Methods).
- Means in 250 ms bins without samples on the edges (Methods; [S2a]).

Spatial steps (`spatial_matrix`)
- Common average over the 64 channels, then repair of the noisy channels listed in
  participants.tsv (order of the Methods); the order of the code, [S1] and [S2a], is repair first.
- Repair as ft_channelrepair does it: the mean of the good channels within 0.5 (unit sphere),
  weighted by the inverse of the distance ([S1]; 'weighted' is the function's default).
- Electrode positions: the BioSemi 64 template of MNE, scaled to a unit sphere. The dataset has
  none. The file the code loads (biosemi64.mat) has the same positions to 0.001, except P9 and P10,
  which differ by 0.06. Standard choice.

Decoding (`Decoder`)
- The first game of every block is left out ([S2a]). Games in which the decoded response is missing
  are left out (Methods).
- 10 folds: the trials of each response are dealt to the folds in turn (cosmo_chunkize, [S2a]).
- 20 pseudo-trials per fold and response, each the mean of 4 trials (Methods), drawn by the rule of
  cosmo_average_samples. Its generator is the Mersenne Twister, seeded as numpy's RandomState
  is, so seed 1 gives the draws of the code.
- LDA with regularisation 0.01 times the mean of the diagonal of the covariance (Methods;
  cosmo_classify_lda).
- Searchlight clusters: the 4 nearest channels in the 2D sensor layout, and a fifth when it is as
  near as the fourth (criterion of fig2-topographies); the variant holds 4 channels with the
  centre, as the toolbox counts them.

Bayes factors (`BayesFactor`): the JZS t-test of the R package BayesFactor with a Cauchy prior of
scale sqrt(2)/2 cut to an interval, against d = 0 ([S3b], [BF]), computed by numerical integration.
"""
import io
import json
import time
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
from numba import njit
from scipy import signal, stats

DATASET_ID = "ds006761"
SNAPSHOT = "1.0.0"
PAPER_KEY = "moerel-2025"
AGENT = {"User-Agent": "encore-registry"}

FS = 2048
PRE, POST = 410, 10240          # samples before and after the Decision screen [S1]
N_EPOCH = PRE + POST + 1
N_GAMES, GAMES_PER_BLOCK = 480, 40
PHASES = {"Decision": range(0, 8), "Response": range(8, 16), "Feedback": range(16, 20)}
ANALYSES = ["own", "opponent", "own previous", "opponent previous"]
BIN_CENTRES = np.arange(20) * 0.25 + 0.125
RPS = ["Rock", "Paper", "Scissors"]
CHANCE = 1 / 3


# ---------------------------------------------------------------- reading
def _open(request, tries=5):
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def list_files():
    """The files of the pinned snapshot: {path: {size, id, urls}}."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET_ID, SNAPSHOT))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json", **AGENT})
    files = json.loads(_open(request))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def read_bytes(files, path, first=None, last=None):
    headers = dict(AGENT)
    if first is not None:
        headers["Range"] = f"bytes={first}-{last}"
    data = _open(urllib.request.Request(files[path]["urls"][0], headers=headers))
    if first is not None and len(data) != last - first + 1:
        raise IOError(f"{path}: asked for {last - first + 1} bytes, got {len(data)}")
    return data


def read_tsv(files, path):
    return pd.read_csv(io.BytesIO(read_bytes(files, path)), sep="\t")


def pairs_of(files):
    return sorted({p[:6] for p in files if p.startswith("sub-")})


def load_behaviour(files):
    """Events of every pair, {pair: DataFrame}, and the participants table."""
    names = pairs_of(files)
    with ThreadPoolExecutor(8) as pool:
        tables = list(pool.map(lambda p: read_tsv(files, f"{p}/eeg/{p}_task-RPS_events.tsv"), names))
    return dict(zip(names, tables)), read_tsv(files, "participants.tsv").set_index("participant_id")


def noisy_channels(participants, pair, player):
    value = participants.loc[pair, f"player{player}_pre_processing_channels_fixed"]
    return [] if pd.isna(value) else [c.strip() for c in str(value).split(",")]


def bdf_header(files, pair):
    path = f"{pair}/eeg/{pair}_task-RPS_eeg.bdf"
    fixed = read_bytes(files, path, 0, 255)
    n = int(fixed[252:256])
    h = read_bytes(files, path, 256, 256 + n * 256 - 1)
    text = lambda start, width: [h[start * n + width * i:start * n + width * (i + 1)].decode("latin1").strip()
                                 for i in range(n)]
    number = lambda start: np.array([float(x) for x in text(start, 8)])
    gain = (number(112) - number(104)) / (number(128) - number(120))
    return {"path": path, "n_channels": n, "labels": text(0, 16), "units": text(96, 8), "gain": gain,
            "samples_per_record": text(216, 8), "n_records": int(fixed[236:244]),
            "record_s": float(fixed[244:252]), "date": fixed[168:176].decode(), "offset": 256 * (n + 1)}


@njit(cache=False, nogil=True)
def _decode(buf, n_channels, channels, first, n, out):
    """24-bit little-endian samples of some channels; `first` counts from the start of buf."""
    for j in range(channels.size):
        base = channels[j] * FS * 3
        for s in range(n):
            t = first + s
            p = (t // FS) * n_channels * FS * 3 + base + (t % FS) * 3
            v = int(buf[p]) | (int(buf[p + 1]) << 8) | (int(buf[p + 2]) << 16)
            out[j, s] = v - (1 << 24) if v >= (1 << 23) else v


@njit(cache=False, nogil=True)
def _status_changes(buf, n_channels, n_records):
    """(sample, value) wherever the low 16 bits of the last channel change."""
    found = []
    last = -1
    for r in range(n_records):
        base = (r * n_channels + n_channels - 1) * FS * 3
        for s in range(FS):
            v = int(buf[base + 3 * s]) | (int(buf[base + 3 * s + 1]) << 8)
            if v != last:
                found.append((r * FS + s, v))
                last = v
    return found


def _resample(x):
    """ft_resampledata from 2048 to 256 Hz, along the first axis."""
    mean = x.mean(0)
    return signal.resample_poly(x - mean, 1, 8, axis=0, window=("kaiser", 5.0)) + mean


def time_axis():
    """Times of the 256 Hz samples as ft_resampledata gives them (s from the Decision screen)."""
    n = int(np.ceil(N_EPOCH / 8))
    return np.arange(n) / 256 + ((POST - PRE) / 2 / FS - (n - 1) / 2 / 256)


def temporal_weights():
    """(epoch samples, 20): raw epoch -> baseline-corrected 250 ms bins."""
    t = time_axis()
    low = np.zeros((20, t.size))
    for onset, bins in ((0, PHASES["Decision"]), (2, PHASES["Response"]), (4, PHASES["Feedback"])):
        nearest = lambda x: int(np.argmin(np.abs(t - x)))
        first, last = nearest(onset - 0.2), nearest(onset)
        for k, b in enumerate(bins):
            inside = (t > onset + k * 0.25) & (t < onset + (k + 1) * 0.25)
            low[b, inside] = 1 / inside.sum()
            low[b, first:last + 1] -= 1 / (last - first + 1)
    out = np.empty((N_EPOCH, 20))
    for start in range(0, N_EPOCH, 1000):   # the matrix of a linear operation, by unit impulses
        stop = min(start + 1000, N_EPOCH)
        impulses = np.zeros((N_EPOCH, stop - start))
        impulses[np.arange(start, stop), np.arange(stop - start)] = 1
        out[start:stop] = (low @ _resample(impulses)).T
    return out


def eeg_channels(labels, player):
    """File indices of a player's 64 channels, in the order A1 to A32, B1 to B32 [S1]."""
    box = {1: "2", 2: "1"}[player]
    return np.array([labels.index(f"{box}-{bank}{i}") for bank in "AB" for i in range(1, 33)])


def load_pair(args):
    """Stream one recording. Returns the 250 ms bins of every game (microvolt, before the spatial
    steps), the mean epoch at 256 Hz, the standard deviation of each channel, and the triggers."""
    files, pair, onsets, weights = args
    header = bdf_header(files, pair)
    channels = np.concatenate([eeg_channels(header["labels"], p) for p in (1, 2)])
    gain = header["gain"][channels][:, None]
    record_bytes = header["n_channels"] * FS * 3
    starts = np.asarray(onsets) - 1 - PRE
    bins = np.empty((N_GAMES, 128, 20), np.float32)
    total = np.zeros((128, N_EPOCH))
    spread = np.empty((N_GAMES, 128), np.float32)
    raw = np.empty((128, N_EPOCH), np.float32)
    triggers, game = [], 0
    per_read = max(1, int(8e7 // (5 * record_bytes)))
    complete = np.ones(N_GAMES, bool)
    while game < N_GAMES:
        stop = min(game + per_read, N_GAMES)
        r0 = int(starts[game]) // FS
        r1 = min((int(starts[stop - 1]) + N_EPOCH - 1) // FS, header["n_records"] - 1)
        first = header["offset"] + r0 * record_bytes
        buf = np.frombuffer(read_bytes(files, header["path"], first, first + (r1 - r0 + 1) * record_bytes - 1), np.uint8)
        triggers += [(s + r0 * FS, v) for s, v in _status_changes(buf, header["n_channels"], r1 - r0 + 1)]
        for g in range(game, stop):
            _decode(buf, header["n_channels"], channels, int(starts[g]) - r0 * FS, N_EPOCH, raw)
            x = raw * gain.astype(np.float32)
            bins[g] = (x - x[:, :1]) @ weights.astype(np.float32)   # the weights of a bin sum to 0
            total += x
            spread[g] = x.std(1)
        game = stop
        del buf
    return {"pair": pair, "bins": bins.reshape(N_GAMES, 2, 64, 20), "mean_epoch": _resample((total / N_GAMES).T).T.reshape(2, 64, -1).astype(np.float32),
            "spread": spread.reshape(N_GAMES, 2, 64), "triggers": np.array(triggers), "complete": complete,
            "header": {k: header[k] for k in ("n_channels", "n_records", "record_s", "date")}
            | {"units": sorted({header["units"][c] for c in channels}), "gain": sorted(set(header["gain"][channels])),
               "rate": sorted(set(header["samples_per_record"]))}}


def load_eeg(files, events, workers=4, pairs=None, log=print):
    weights = temporal_weights()
    jobs = [(files, p, events[p].onset_sample.to_numpy(), weights) for p in (pairs or events)]
    out, began = {}, time.time()
    with ProcessPoolExecutor(workers) as pool:
        for result in pool.map(load_pair, jobs):
            out[result["pair"]] = result
            log(f"{result['pair']} {time.time() - began:.0f} s", end="; ")
    return out


# ---------------------------------------------------------------- spatial steps
def montage():
    """Names and unit-sphere positions of the BioSemi 64 channels, in the order of the amplifier."""
    import mne
    m = mne.channels.make_standard_montage("biosemi64")
    xyz = np.array([m.get_positions()["ch_pos"][c] for c in m.ch_names])
    return list(m.ch_names), xyz / np.linalg.norm(xyz, axis=1)[:, None]


def layout_2d(xyz):
    """Azimuthal equidistant projection of the sphere, the projection of FieldTrip's biosemi64
    layout. The vertex is at 0 and the radius is the angle from it in units of 90 degrees."""
    angle = np.arccos(np.clip(xyz[:, 2], -1, 1)) / (np.pi / 2)
    azimuth = np.arctan2(xyz[:, 1], xyz[:, 0])
    return np.c_[angle * np.cos(azimuth), angle * np.sin(azimuth)]


def spatial_matrix(names, xyz, bad, order="methods"):
    """(64, 64) matrix of the average reference and the channel repair."""
    average = np.eye(64) - 1 / 64
    repair = np.eye(64)
    distance = np.linalg.norm(xyz[:, None] - xyz[None], axis=-1)
    bad_index = [names.index(b) for b in bad]
    for k in bad_index:
        near = [j for j in range(64) if distance[k, j] <= 0.5 and j not in bad_index]
        weight = 1 / distance[k, near]
        repair[k] = 0
        repair[k, near] = weight / weight.sum()
    return repair @ average if order == "methods" else average @ repair


def clusters(xy, n_neighbours=4, tie=0.01):
    """Each channel with its n nearest, and any other within `tie` (relative) of the n-th."""
    d = np.linalg.norm(xy[:, None] - xy[None], axis=-1)
    out = []
    for k in range(len(xy)):
        order = np.argsort(d[k], kind="stable")
        cut = d[k, order[n_neighbours]] * (1 + tie)
        out.append(np.flatnonzero(d[k] <= cut))
    return out


# ---------------------------------------------------------------- decoding
def claim_seed(claim):
    """The registry's seed of a claim (docs/protocol.md, Author, step 3)."""
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode())


def draw_samples(n, seed, size=4, count=20):
    """cosmo_sample_unique: `count` sets of `size` different trials out of n, used evenly."""
    values = np.random.RandomState(seed).random_sample(n * (count + 1)).reshape(count + 1, n)
    queue = np.argsort(values, axis=1, kind="stable").ravel()
    used = np.zeros(queue.size, bool)
    sets = np.empty((count, size), int)
    first = 0
    for c in range(count):
        taken, pos = set(), first
        for r in range(size):
            while used[pos] or queue[pos] in taken:
                pos += 1
            taken.add(queue[pos])
            used[pos] = True
            sets[c, r] = queue[pos]
        while used[first]:
            first += 1
    return sets


def targets_of(events, player):
    """(480, 4): own, opponent's, own previous and opponent's previous response; 0 is missing."""
    own = events[f"player{player}_resp"].to_numpy()
    other = events[f"player{3 - player}_resp"].to_numpy()
    before = lambda x: np.r_[0, x[:-1]]
    return np.c_[own, other, before(own), before(other)]


def pseudo_trials(x, target, seed):
    """(bins, response, fold, 20, channels) from x (games, channels, bins)."""
    keep = np.flatnonzero((np.arange(N_GAMES) % GAMES_PER_BLOCK != 0) & (target > 0))
    fold = np.empty(keep.size, int)
    dealt = 0
    for response in (1, 2, 3):              # cosmo_chunkize: the count runs on across responses
        rows = np.flatnonzero(target[keep] == response)
        fold[rows] = (dealt + np.arange(rows.size)) % 10
        dealt += rows.size
    out = np.empty((3, 10, 20, x.shape[1], x.shape[2]))
    cache = {}
    for r in range(3):
        for f in range(10):
            rows = keep[(target[keep] == r + 1) & (fold == f)]
            if rows.size not in cache:
                cache[rows.size] = draw_samples(rows.size, seed)
            out[r, f] = x[rows[cache[rows.size]]].mean(1)
    return out.transpose(4, 0, 1, 2, 3)


def _fit_parts(p):
    """Training means (bins, folds, 3, channels) and covariances (bins, folds, channels, channels)."""
    sums = p.sum(3)                                         # bins, response, fold, channels
    products = np.matmul(p.transpose(0, 1, 2, 4, 3), p).sum(1)  # bins, fold, channels, channels
    n = p.shape[3] * 9
    means = ((sums.sum(2, keepdims=True) - sums) / n).transpose(0, 2, 1, 3)
    scatter = products.sum(1, keepdims=True) - products - n * np.matmul(means.transpose(0, 1, 3, 2), means)
    return means, scatter / (3 * n)


def _accuracy(means, covariance, tests):
    """means (..., 3, c), covariance (..., c, c), tests (..., 3, n, c) -> accuracy (...)."""
    c = covariance.shape[-1]
    trace = np.trace(covariance, axis1=-2, axis2=-1)[..., None, None]
    regular = covariance + 0.01 * trace / c * np.eye(c)
    w = np.linalg.solve(regular, np.swapaxes(means, -1, -2))            # ..., c, 3
    offset = np.einsum("...kc,...ck->...k", means, w)
    score = np.matmul(tests, w[..., None, :, :]) - 0.5 * offset[..., None, None, :]
    return (score.argmax(-1) == np.arange(3)[:, None]).mean((-1, -2))


def decode(x, target, seed, chan_clusters=None):
    """Accuracy per bin (20,), and per channel cluster and bin (64, 20) when clusters are given."""
    p = pseudo_trials(x, target, seed)
    p = p - p.mean((1, 2, 3), keepdims=True)                # for numerical precision only
    means, cov = _fit_parts(p)
    tests = p.transpose(0, 2, 1, 3, 4)                       # bins, fold, response, 20, channels
    whole = _accuracy(means, cov, tests).mean(1)
    if chan_clusters is None:
        return whole
    light = np.empty((64, 20))
    for k, c in enumerate(chan_clusters):
        light[k] = _accuracy(means[..., c], cov[..., c[:, None], c], tests[..., c]).mean(1)
    return whole, light


_shared = {}


def _start(data):
    from threadpoolctl import threadpool_limits
    _shared["limit"] = threadpool_limits(1)
    _shared["data"] = data


def _job(job):
    who, analysis, seed, chan_clusters = job
    x, targets = _shared["data"][who]
    return decode(x, targets[:, analysis], seed, chan_clusters)


def decode_all(data, analyses=range(4), seed=1, chan_clusters=None, workers=4, pool=None):
    """data: list of (bins (games, channels, 20), targets). (participants, analyses, 20), and the
    searchlight (participants, analyses, 64, 20) when clusters are given."""
    jobs = [(w, a, seed, chan_clusters) for w in range(len(data)) for a in analyses]
    own = pool is None
    pool = pool or decoder_pool(data, workers)
    results = list(pool.map(_job, jobs, chunksize=8))
    if own:
        pool.shutdown()
    shape = (len(data), len(list(analyses)))
    if chan_clusters is None:
        return np.array(results).reshape(*shape, 20)
    return (np.array([r[0] for r in results]).reshape(*shape, 20),
            np.array([r[1] for r in results]).reshape(*shape, 64, 20))


def decoder_pool(data, workers=4):
    return ProcessPoolExecutor(workers, initializer=_start, initargs=(data,))


# ---------------------------------------------------------------- Bayes factors
class BayesFactor:
    """Evidence for an effect size in `interval` (or outside it) against d = 0, one-sample t-test."""
    scale = np.sqrt(2) / 2

    def __init__(self, n, parts=((0.5, np.inf),)):
        self.n = n
        self.grid = np.linspace(-20, 20, 2001)
        nodes, weights = np.polynomial.legendre.leggauss(60)
        prior = stats.cauchy(scale=self.scale)
        null = stats.t.logpdf(self.grid, n - 1)
        numerator, mass = np.zeros(self.grid.size), 0
        for low, high in parts:
            a, b = prior.cdf(low), prior.cdf(high)
            # pieces in d, fine where the likelihood is narrow; beyond d = 6 the likelihood of |t| < 20 is 0
            edges = np.unique(np.clip(np.linspace(-6, 6, 49), max(low, -6), min(high, 6)))
            for u, v in zip(edges[:-1], edges[1:]):
                d = (u + v) / 2 + (v - u) / 2 * nodes
                like = np.array([stats.nct.pdf(self.grid, n - 1, x * np.sqrt(n)) for x in d])
                like = np.nan_to_num(like)
                numerator += ((v - u) / 2 * weights * prior.pdf(d)) @ like
            mass += b - a
        self.log = np.log(np.maximum(numerator / mass, 1e-300)) - null

    def __call__(self, x):
        """x: (participants, ...) differences from the null value."""
        x = np.asarray(x)
        t = x.mean(0) / (x.std(0, ddof=1) / np.sqrt(self.n))
        return np.exp(np.interp(t, self.grid, self.log))


# ---------------------------------------------------------------- behaviour
def markov_accuracy(resp, windows=range(5, 101)):
    """Accuracy of the Markov chain of [S2b] for each window, over games 3 to 480."""
    return np.array([_markov(np.asarray(resp, np.int64), w) for w in windows])


@njit(cache=False)
def _markov(resp, window):
    n = resp.size
    follow = np.zeros((n, 3, 3))            # counts up to and including game i
    played = np.zeros((n, 3))
    follow[0] = 1
    played[0] = 3
    for i in range(1, n):
        follow[i] = follow[i - 1]
        played[i] = played[i - 1]
        if resp[i - 1] > 0:
            played[i, resp[i - 1] - 1] += 1
            follow[i, resp[i - 1] - 1, resp[i] - 1 if resp[i] in (1, 2) else 2] += 1
    right, counted = 0, 0
    predicted = 0                           # an unset prediction stays what it was, as in the code
    for i in range(2, n):
        if i + 1 < window + 1:
            f, m = follow[i - 1], played[i - 1]
        else:
            f, m = follow[i - 1] - follow[i - window], played[i - 1] - played[i - window]
        last = 0
        if resp[i - 1] > 0:
            last = resp[i - 1]
        elif resp[i - 2] > 0:
            last = resp[i - 2]
        elif i >= 3:
            last = resp[i - 3]
        if last > 0:
            row = f[last - 1] / m[last - 1] if m[last - 1] > 0 else np.ones(3) / 3
            predicted = np.argmax(row) + 1
        else:
            predicted = 0
        if predicted > 0:
            counted += 1
            right += predicted == resp[i]
    return right / counted
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import mne,os,glob,numpy as np
d=os.path.dirname(mne.__file__); print(glob.glob(d+'/channels/data/layouts/*'))
for f in glob.glob(d+'/channels/data/layouts/*iosemi*'): print(f); print(open(f).read()[:900])
E
python3 - <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds006761", tag: "1.0.0") { files(recursive: true) { filename } } }'
E
cat > t1.py <<'E'
import sys,os,time; sys.path.insert(0,'entries/moerel-2025')
import rps,numpy as np,scipy.io,pickle,resource
files=rps.list_files(); ev,part=rps.load_behaviour(files)
t=time.time(); W=rps.temporal_weights(); print('W',time.time()-t,abs(W.sum(0)).max())
t=time.time(); r=rps.load_pair((files,'sub-01',ev['sub-01'].onset_sample.to_numpy(),W)); print('load',time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(r,open(os.environ['TMPDIR']+'/p1.pkl','wb'))
print(r['header'],r['triggers'][:30],len(r['triggers']))
E
time v/bin/python t1.py
```

```
['/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/GeodesicHeadWeb-280.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/Vectorview-grad_norm.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/Vectorview-grad.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/KIT-125.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/KIT-157.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/EEG1005.lay', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/EGI256.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/Vectorview-all.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/KIT-UMD-3.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/magnesWH3600.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/Neuromag_122.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/CTF151.lay', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/biosemi.lay', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/CTF275.lay', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/KIT-160.lay', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/KIT-AS-2008.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/GeodesicHeadWeb-130.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/KIT-AD.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/CTF-275.lout', '/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/Vectorview-mag.lout']
/tmp/claude-1001/v/lib/python3.12/site-packages/mne/channels/data/layouts/biosemi.lay
1	-0.496189	1.527114	0.290000	0.230000	Fp1
2	-0
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t2.py <<'E'
import sys,os,time; sys.path.insert(0,'entries/moerel-2025')
import rps,numpy as np,scipy.io,pickle,mne
r=pickle.load(open('p1.pkl','rb')); files=rps.list_files()
ev=rps.read_tsv(files,'sub-01/eeg/sub-01_task-RPS_events.tsv'); part=rps.read_tsv(files,'participants.tsv').set_index('participant_id')
names,xyz=rps.montage()
ft=np.array([[float(x) for x in l.split()[1:3]] for l in open('ft/biosemi64.lay')][:64])
lay=mne.channels.read_layout('biosemi',scale=False); print(lay.names[:3]); xy=lay.pos[:64,:2]*[.28025,.2491]; print('layout diff',abs(xy-xy[47]-(ft-ft[47])).max(0))
cA=rps.clusters(ft,4,1e-9); cB=rps.clusters(xy,4,.001); cC=rps.clusters(ft,4,.01)
print('sizes',[len(c) for c in cA],[len(c) for c in cB],[len(c) for c in cC]); print(sum(set(a)!=set(b) for a,b in zip(cA,cB)))
V=rps.clusters(ft,3,1e-9); print('variant sizes',[len(c) for c in V])
M=[scipy.io.loadmat(f'osf/dec_{i}.mat',simplify_cells=True) for i in ('2ur4d','jycsx')]
for order in ('code','methods'):
  for pl in (1,2):
    S=rps.spatial_matrix(names,xyz,rps.noisy_channels(part,'sub-01',pl),order)
    x=np.einsum('ij,gjb->gib',S,r['bins'][:,pl-1].astype(float)); T=rps.targets_of(ev,pl)
    for a in range(4):
        t=time.time(); acc,sl=rps.decode(x,T[:,a],1,V); dt=time.time()-t
        ref=M[pl-1]['decoding_accuracy'][a]['samples']; s=M[pl-1]['searchlight_acc'][a]
        rs=np.zeros((64,20)); rs[np.array(s['fa']['chan'])-1,np.array(s['fa']['time'])-1]=s['samples']
        print(order,pl,a,round(dt,2),'max diff',abs(acc-ref).max().round(4),'n equal',(abs(acc-ref)<1e-9).sum(),'SL max',abs(sl-rs).max().round(4),'eq',(abs(sl-rs)<1e-9).mean().round(3))
t=time.time(); print(rps.decode(x,T[:,0],1)[:3],time.time()-t)
E
v/bin/python t2.py
```

```
['Fp1', 'AF7', 'AF3']
layout diff [1.75975e-06 2.41661e-05]
sizes [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5] [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5] [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]
0
variant sizes [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 4, 4, 4, 4, 5, 5, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4]
code 1 0 0.07 max diff 0.0 n equal 20 SL max 0.0517 eq 0.94
code 1 1 0.07 max diff 0.0 n equal 20 SL max 0.06 eq 0.939
code 1 2 0.06 max diff 0.0 n equal 20 SL max 0.0817 eq 0.938
code 1 3 0.06 max diff 0.0 n equal 20 SL max 0.075 eq 0.938
code 2 0 0.07 max diff 0.0 n equal 20 SL max 0.095 eq 0.93
code 2 1 0.06 max diff 0.0 n equal 20 SL max 0.0817 eq 0.936
code 2 2 0.06 max diff 0.0 n equal 20 SL max 0.1083 eq 0.936
code 2 3 0.06 max diff 0.0 n equal 20 SL max 0.0883 eq 0.937
methods 1 0 0.07 max diff 0.0 n equal 20 SL max 0.0517 eq 0.94
methods 1 1 0.06 max diff 0.0 n equal 20 SL max 0.06 eq 0.939
methods 1 2 0.06 max diff 0.0 n equal 20 SL max 0.0817 eq 0.938
methods 1 3 0.06 max diff 0.0 n equal 20 SL max 0.075 eq 0.938
methods 2 0 0.06 max diff 0.01 n equal 2 SL max 0.095 eq 0.32
methods 2 1 0.06 max diff 0.0183 n equal 3 SL max 0.0817 eq 0.287
methods 2 2 0.06 max diff 0.005 n equal 5 SL max 0.1133 eq 0.306
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t3.py <<'E'
import sys,os,time; sys.path.insert(0,'entries/moerel-2025')
import rps,numpy as np,scipy.io,pickle,itertools
r=pickle.load(open('p1.pkl','rb')); files=rps.list_files()
ev=rps.read_tsv(files,'sub-01/eeg/sub-01_task-RPS_events.tsv')
names,xyz=rps.montage(); ft=np.array([[float(x) for x in l.split()[1:3]] for l in open('ft/biosemi64.lay')][:64])
V=rps.clusters(ft,3,1e-9); M=scipy.io.loadmat('osf/dec_2ur4d.mat',simplify_cells=True)
x=np.einsum('ij,gjb->gib',rps.spatial_matrix(names,xyz,[],'code'),r['bins'][:,0].astype(float)); T=rps.targets_of(ev,1)
s=M['searchlight_acc'][0]; rs=np.zeros((64,20)); rs[np.array(s['fa']['chan'])-1,np.array(s['fa']['time'])-1]=s['samples']
_,sl=rps.decode(x,T[:,0],1,V)
d=np.linalg.norm(ft[:,None]-ft[None],axis=-1)
for k in np.flatnonzero((abs(sl-rs)>1e-9).any(1)):
    o=np.argsort(d[k])[:8]; print(names[k],[names[j] for j in V[k]],[(names[j],round(d[k,j],7)) for j in o[1:]])
    near=[j for j in o[1:]]
    for m in (2,3,4,5):
        for c in itertools.combinations(near,m):
            c=np.array(sorted([k,*c])); a=rps.decode(x,T[:,0],1,[c]+[c]*0 if 0 else [c]*64)[1][0] if False else None
    p=rps.pseudo_trials(x,T[:,0],1); p-=p.mean((1,2,3),keepdims=True); me,co=rps._fit_parts(p); te=p.transpose(0,2,1,3,4)
    for m in (2,3,4,5):
        for c in itertools.combinations(near,m):
            c=np.array(sorted([k,*c])); a=rps._accuracy(me[...,c],co[...,c[:,None],c],te[...,c]).mean(1)
            if abs(a-rs[k]).max()<1e-9: print('   match',[names[j] for j in c])
E
cat > load.py <<'E'
import sys,os,time; sys.path.insert(0,'entries/moerel-2025')
import rps,pickle
if __name__=='__main__':
    t=time.time(); files=rps.list_files(); ev,part=rps.load_behaviour(files)
    d=rps.load_eeg(files,ev); pickle.dump((ev,part,d),open('all.pkl','wb')); print('\ntotal',time.time()-t)
E
(OPENBLAS_NUM_THREADS=1 v/bin/python load.py > load.log 2>&1) & 
OPENBLAS_NUM_THREADS=1 v/bin/python t3.py; wait; cat load.log; date -u
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/entry.py; grep -n "def \|MAX\|limit" tools/entry.py | head -90; ls schemas; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d)[:6000])" 2>/dev/null
```

```
C1 ['FC1', 'C1', 'C3', 'CP1', 'Cz'] [('CP1', np.float64(0.0983969)), ('FC1', np.float64(0.0983969)), ('C3', np.float64(0.1125)), ('Cz', np.float64(0.1125)), ('FC3', np.float64(0.1453116)), ('CP3', np.float64(0.1453116)), ('CPz', np.float64(0.1505199))]
   match ['FC1', 'C1', 'CP1', 'Cz']
O1 ['PO7', 'PO3', 'O1', 'Oz'] [('PO3', np.float64(0.0899097)), ('PO7', np.float64(0.1377113)), ('Oz', np.float64(0.1404294)), ('POz', np.float64(0.1606388)), ('Iz', np.float64(0.1834013)), ('P3', np.float64(0.1834543)), ('P1', np.float64(0.185045))]
Pz ['P1', 'POz', 'Pz', 'CPz', 'P2'] [('P1', np.float64(0.0916293)), ('P2', np.float64(0.0916293)), ('CPz', np.float64(0.1)), ('POz', np.float64(0.1)), ('CP1', np.float64(0.1502539)), ('CP2', np.float64(0.1502539)), ('PO3', np.float64(0.1782951))]
   match ['P1', 'Pz', 'CPz', 'P2']
Fz ['F1', 'AFz', 'Fz', 'F2', 'FCz'] [('F1', np.float64(0.0916293)), ('F2', np.float64(0.0916293)), ('AFz', np.float64(0.1)), ('FCz', np.float64(0.1)), ('FC1', np.float64(0.1502539)), ('FC2', np.float64(0.1502539)), ('AF3', np.float64(0.1782951))]
   match ['F1', 'Fz', 'F2', 'FCz']
C2 ['FC2', 'Cz', 'C2', 'C4', 'CP2'] [('CP2', np.float64(0.0983969)), ('FC2', np.float64(0.0983969)), ('Cz', np.float64(0.1125)), ('C4', np.float64(0.1125)), ('FC4', np.float64(0.1453116)), ('CP4', np.float64(0.1453116)), ('CPz', np.float64(0.1505199))]
   match ['FC2', 'Cz', 'C2', 'CP2']
sub-01 58 s; sub-02 58 s; sub-03 58 s; sub-04 58 s; sub-05 93 s; sub-06 106 s; sub-07 107 s; sub-08 108 s; sub-09 141 s; sub-11 206 s; sub-12 206 s; sub-13 206 s; sub-14 206 s; sub-15 206 s; sub-16 280 s; sub-17 280 s; sub-18 280 s; sub-19 280 s; sub-20 280 s; sub-21 286 s; sub-22 293 s; sub-25 318 s; sub-26 323 s; sub-27 328 s; sub-28 336 s; sub-29 361 s; sub-30 366 s; sub-31 371 s; sub-32 379 s; sub-33 403 s; sub-34 409 s; 
total 412.6002628803253
Sat Jan  2 19:09:09 UTC 2027
Shell cwd was reset to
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
[... 100 more lines not kept]
```

**Agent**

All 31 recordings loaded in 7 minutes with nothing dropped. Now I'm running the full analysis, plus a check of the Bayes factor integration against a published example from the R package.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > an.py <<'E'
import sys,os,time; sys.path.insert(0,'entries/moerel-2025')
import rps,numpy as np,pandas as pd,pickle
if __name__=='__main__':
    t0=time.time()
    b=rps.BayesFactor(10,((-np.inf,np.inf),)); bn=rps.BayesFactor(10,((-np.inf,0),))
    x=np.array([.7,-1.6,-.2,-1.2,-.1,3.4,3.7,.8,0,2])-np.array([1.9,.8,1.1,.1,-.1,4.4,5.5,1.6,4.6,3.4])
    print('sleep BF expect 17.259, 34.417:',b(x),bn(x),time.time()-t0)
    ev,part,d=pickle.load(open('all.pkl','rb')); names,xyz=rps.montage(); pairs=list(d)
    def data(order,swap=False):
        out=[]
        for p in pairs:
            for pl in (1,2):
                S=rps.spatial_matrix(names,xyz,rps.noisy_channels(part,p,pl),order)
                y=d[p]['bins'][:,(2-pl) if swap else pl-1].astype(float)
                out.append((np.einsum('ij,gjb->gib',S,y),rps.targets_of(ev[p],pl)))
        return out
    wins=np.array([[(ev[p].outcome==2).sum(),(ev[p].outcome==3).sum()] for p in pairs]); print('ties',(wins[:,0]==wins[:,1]).sum())
    win=wins.argmax(1); W=np.arange(31)*2+win; L=np.arange(31)*2+1-win
    B62,B31=rps.BayesFactor(62),rps.BayesFactor(31); D=rps.BayesFactor(31,((-np.inf,-.5),(.5,np.inf)))
    np.set_printoptions(linewidth=220,suppress=True)
    def show(acc,full=True):
        for a in range(4):
            e=acc[:,a]-1/3
            f=lambda v:' '.join(f'{z:.3g}' for z in v)
            if full: print(rps.ANALYSES[a],'acc',np.round(acc[:,a].mean(0)*100,1)); print('  all',f(B62(e))); print('  win',f(B31(e[W]))); print('  los',f(B31(e[L]))); print('  dif',f(D(e[W]-e[L])))
            else:
                g=lambda v:' | '.join(f'{v[list(r)].max():.3g}' for r in rps.PHASES.values()); print('  ',rps.ANALYSES[a],'ALL',g(B62(e)),' WIN',g(B31(e[W])),' LOS',g(B31(e[L])),' dif max',f'{D(e[W]-e[L]).max():.2f}','<1:',(D(e[W]-e[L])<1).sum())
    res={}
    for order in ('methods','code'):
        dd=data(order); pool=rps.decoder_pool(dd)
        for s in ([1,1001,2001,3001,4001] if order=='methods' else [1]):
            t=time.time(); acc=rps.decode_all(dd,seed=s,pool=pool); res[order,s]=acc; print('#####',order,s,round(time.time()-t,1)); show(acc,s==1)
        pool.shutdown()
    acc=rps.decode_all(data('methods',True)); print('##### swapped'); show(acc,False); res['swap']=acc
    pickle.dump(res,open('res.pkl','wb')); print(time.time()-t0)
E
OPENBLAS_NUM_THREADS=1 v/bin/python an.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > beh.py <<'E'
import sys,os,time; sys.path.insert(0,'entries/moerel-2025')
import rps,numpy as np,pandas as pd,pickle
from scipy import stats
ev,part,d=pickle.load(open('all.pkl','rb')); pairs=list(d); np.set_printoptions(linewidth=200,suppress=True,precision=2)
# checks
for p in pairs:
    e=ev[p]; a,b,o=[e[c].to_numpy() for c in ('player1_resp','player2_resp','outcome')]
    exp=np.where((a>0)&(b>0),np.select([(a-b)%3==0,(a-b)%3==1],[1,2],3),np.where((a>0),2,np.where(b>0,3,1)))
    tr=d[p]['triggers']; on=e.onset_sample.to_numpy()-1
    v=tr[:,1]; up=tr[1:][(np.diff(v)>0),0]; 
    lag=np.array([up[np.argmin(abs(up-s))]-s for s in on]) if len(up) else None
    iti=np.diff(on)/2048; gaps=np.flatnonzero(iti>5.5)+1
    print(p,d[p]['header']['date'],part.loc[p,'date'],'bad outcome',(exp!=o).sum(),'miss',(a==0).sum(),(b==0).sum(),'both',((a==0)&(b==0)).sum(),'ndraw/both outcome',np.unique(o[(a==0)&(b==0)]),'trig lag',np.unique(lag,return_counts=True) if lag is not None else None,'nup',len(up),'vals',np.unique(v)[:8],'iti',iti[iti<5.5].min().round(3),iti[iti<5.5].max().round(3),'gaps at',gaps.tolist() if (gaps.tolist()!=list(range(40,480,40))) else 'blocks', 'on',abs(e.onset*2048-e.onset_sample).max().round(3),'rt0',((a==0)!=(e.player1_rt==100)).sum(),((b==0)!=(e.player2_rt==100)).sum())
E
v/bin/python beh.py
```

```
sleep BF expect 17.259, 34.417: 17.25885253664417 34.41687723876836 31.759511470794678
ties 0
##### methods 1 2.4
own acc [34.1 35.4 35.7 35.4 34.6 33.8 33.6 33.6 35.7 38.6 37.5 36.3 35.9 35.6 35.6 35.1 34.4 36.1 36.8 35.7]
  all 0.00546 16 64.4 3.42 0.162 0.000242 6.47e-05 5.4e-05 68.7 1.23e+06 9.62e+04 376 38.3 13.5 8.68 0.725 0.0197 265 1.8e+04 66.8
  win 0.0437 1.15 6.02 1.14 0.223 0.00464 0.000976 0.000725 3.58 1.07e+03 7.1 0.743 0.13 0.0405 0.111 0.0109 0.00843 0.616 16.3 3.89
  los 0.0178 2.89 2.47 0.557 0.111 0.00582 0.00831 0.00924 4.55 688 5.89e+03 229 96 96.2 18.3 13.8 0.767 103 353 3.93
  dif 0.00116 0.00144 0.00123 0.00193 0.00148 0.00114 0.00245 0.00335 0.00121 0.0073 0.206 0.0102 0.0575 0.153 0.0177 0.109 0.00478 0.0368 0.00911 0.00113
opponent acc [32.5 32.3 33.  32.4 32.7 32.8 32.8 33.3 33.2 33.3 33.9 33.9 33.9 33.1 33.8 33.5 35.3 37.6 36.3 35.4]
  all 4.12e-08 7.38e-09 1.3e-06 2.68e-08 2.32e-07 7.51e-07 6.65e-07 1.02e-05 6.57e-06 8.09e-06 0.00068 0.000888 0.000652 2.62e-06 0.000378 3.76e-05 21.9 8.84e+04 1.61e+03 1.98
  win 4.33e-05 5.17e-06 0.00252 4.78e-05 0.00012 0.00074 0.000321 0.000252 0.00456 0.00115 0.00273 0.00181 0.0277 0.000266 0.00547 0.000793 232 184 918 22.5
  los 7.98e-05 0.000128 3.85e-05 4.41e-05 0.000162 0.0001 0.000182 0.00477 0.000162 0.000705 0.0211 0.0324 0.00437 0.000882 0.00776 0.00462 0.0208 168 0.496 0.024
  dif 0.00152 0.00656 0.0131 0.00117 0.00111 0.0029 0.00118 0.00406 0.00617 0.0012 0.00451 0.0112 0.00136 0.00163 0.00122 0.00219 5.48 0.00164 0.339 0.0574
own previous acc [34.3 34.6 34.6 34.4 35.1 34.3 34.2 35.  33.2 34.7 35.5 35.  35.4 35.  34.4 34.8 33.1 33.8 33.7 34.7]
  all 0.0053 0.0308 0.044 0.0423 5.43 0.016 0.0203 7.59 4.72e-06 0.306 9.42 0.685 5.02 0.997 0.0251 0.851 2.62e-06 0.000282 0.000103 0.231
  win 0.509 0.151 0.143 0.478 1.39 0.0376 0.0408 1.57 0.0104 0.226 0.913 0.459 0.347 0.0151 0.0163 0.0284 0.000251 0.00302 0.0108 0.0432
  los 0.000482 0.0248 0.0473 0.0106 0.757 0.0583 0.068 1.03 5e-05 0.28 2.05 0
[... 54 more lines not kept]
```

```
sub-01 09.11.21 9/11/2021 bad outcome 0 miss 0 2 both 0 ndraw/both outcome [] trig lag (array([0]), array([480])) nup 505 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 0 0
sub-02 16.11.21 16/11/2021 bad outcome 0 miss 8 23 both 0 ndraw/both outcome [] trig lag (array([0]), array([480])) nup 492 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 1 0
sub-03 23.11.21 23/11/2021 bad outcome 0 miss 2 3 both 0 ndraw/both outcome [] trig lag (array([0]), array([480])) nup 505 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 0 0
sub-04 23.11.21 23/11/2021 bad outcome 0 miss 6 5 both 1 ndraw/both outcome [1] trig lag (array([0]), array([480])) nup 505 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 0 2
sub-05 24.11.21 24/11/2021 bad outcome 0 miss 3 1 both 0 ndraw/both outcome [] trig lag (array([0]), array([480])) nup 505 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 0 0
sub-06 01.12.21 1/12/2021 bad outcome 0 miss 1 3 both 0 ndraw/both outcome [] trig lag (array([0]), array([480])) nup 505 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 0 0
sub-07 07.12.21 7/12/2021 bad outcome 0 miss 2 8 both 0 ndraw/both outcome [] trig lag (array([0]), array([480])) nup 505 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 0 0
sub-08 07.12.21 7/12/2021 bad outcome 0 miss 0 4 both 0 ndraw/both outcome [] trig lag (array([0]), array([480])) nup 505 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 0 1
sub-09 14.12.21 14/12/2021 bad outcome 0 miss 1 2 both 0 ndraw/both outcome [] trig lag (array([0]), array([480])) nup 505 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 0 0
sub-11 15.12.21 15/12/2021 bad outcome 0 miss 4 15 both 1 ndraw/both outcome [1] trig lag (array([0]), array([480])) nup 532 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 0 0
sub-12 15.12.21 15/12/2021 bad outcome 0 miss 11 2 both 0 ndraw/both outcome [] trig lag (array([0]), array([480])) nup 505 vals [255 511] iti 4.991 5.0 gaps at blocks on 0.0 rt0 0
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > b2.py <<'E'
import sys,os,time; sys.path.insert(0,'entries/moerel-2025')
import rps,numpy as np,pandas as pd,pickle
from scipy import stats
ev,part,d=pickle.load(open('all.pkl','rb')); pairs=list(d); np.set_printoptions(linewidth=200,suppress=True,precision=2)
for both in (True,False):
    O=[];C=[]
    for p in pairs:
        e=ev[p]; w=int((e.outcome==2).sum()<(e.outcome==3).sum())
        k=e[(e.player1_resp>0)&(e.player2_resp>0)] if both else e
        v=[(k.outcome==i).mean()*100 for i in (1,2,3)]; O.append([v[1+w],v[2-w],v[0]])
        for pl in (1,2):
            r=k[f'player{pl}_resp']; r=r[r>0]; C.append([(r==i).sum() for i in (1,2,3)])
    O=np.array(O);C=np.array(C); P=C/C.sum(1,keepdims=True)*100
    o=np.argsort(-C,axis=1,kind='stable'); s=-np.sort(-P,1)
    print(both,'outcome med',np.median(O,0),'diff',np.sort(O[:,0]-O[:,1]).round(1)); print(' most',np.bincount(o[:,0]),'mid',np.bincount(o[:,1]),'least',np.bincount(o[:,2]),'med',np.median(s,0),'range',s[:,0].min(),s[:,0].max(),'ties most',(np.sort(C,1)[:,2]==np.sort(C,1)[:,1]).sum(),'ties low',(np.sort(C,1)[:,0]==np.sort(C,1)[:,1]).sum())
R=[];M=[]
for p in pairs:
    e=ev[p]; a=e[['player1_resp','player2_resp']].to_numpy(); ok=(a>0).all(1); u=np.arange(480)%40!=0; use=u&ok&np.r_[False,ok[:-1]]; o=np.r_[0,e.outcome[:-1]]
    for pl in (0,1):
        ch=a[:,pl]!=np.r_[0,a[:-1,pl]]; R.append([ch[use&(o==c)].mean()*100 for c in ((2,3,1) if pl==0 else (3,2,1))]); M.append(rps.markov_accuracy(a[:,pl])*100)
R=np.array(R);M=np.array(M); print('change',np.median(R,0),(R>200/3).sum(0))
m=M.mean(0);ci=M.std(0,ddof=1)/62**.5*stats.t.ppf(.975,61); print('markov',m[0],m[-1],'min lower',(m-ci).min(),'n above every window min',(M>100/3).sum(0).min(),'avg',(M.mean(1)>100/3).sum(),'w100',(M[:,-1]>100/3).sum(),'always',(M>100/3).all(1).sum())
print(pd.concat([part.player1_gender,part.player2_gender]).value_counts().to_dict(),pd.concat([part.player1_handedness,part.player2_handedness]).value_counts().to_dict(),pd.concat([part.player1_age,part.player2_age]).agg(['mean','std','min','max']).round(2).to_dict())
rt=pd.concat([ev[p][[f'player{i}_resp',f'player{i}_rt']].set_axis(['r','t'],axis=1).assign(p=p,pl=i) for p in pairs for i in (1,2)])
print('resp given but rt 100\n',rt[(rt.r>0)&(rt.t>=100)],'\nno resp but rt\n',rt[(rt.r==0)&(rt.t<100)]); print('rt<.1',(rt.t<.1).sum(),'rt<.02',(rt.t<.02).sum(),'max',rt.t[rt.t<100].max(),(rt.t[rt.t<100]>2).sum())
# noisy
names,_=rps.montage(); q=[]
for p in pairs:
    sd=np.log10(np.median(d[p]['spread'],0)); z=(sd-np.median(sd,1,keepdims=True))/(1.4826*np.median(abs(sd-np.median(sd,1,keepdims=True)),1,keepdims=True))
    for pl in (1,2):
        for c in rps.noisy_channels(part,p,pl):
            k=names.index(c); q.append((p,pl,c,z[pl-1,k],z[2-pl,k]))
q=pd.DataFrame(q,columns='pair pl ch z_mapped z_other'.split()); print(q.round(1).to_string()); print((q.z_mapped>q.z_other).sum(),len(q))
# evoked
t=rps.time_axis(); g=np.array([[ (x-x.mean(0)).std(0) for x in (d[p]['mean_epoch'][k]-d[p]['mean_epoch'][k][:,(t>-.2)&(t<0)].mean(1,keepdims=True) for k in (0,1))] for p in pairs]).reshape(62,-1); gg=np.median(g,0)
for lo in np.arange(-.2,4.95,.1).round(2): print(lo,gg[(t>=lo)&(t<lo+.1)].mean().round(2),end='; ')
# dup
B=np.stack([d[p]['bins'][:,:,:,:].reshape(480,2,-1) for p in pairs]); f=B[:,:,0,::37].reshape(62,-1) if 0 else None
v=np.stack([d[p]['mean_epoch'][k].ravel() for p in pairs for k in (0,1)]); v=v-v.mean(1,keepdims=True); c=np.corrcoef(v); np.fill_diagonal(c,0); print('\nmax corr between recs',c.max())
z=np.stack([d[p]['bins'][:,k,::8,::5].ravel() for p in pairs for k in (0,1)]); c=np.corrcoef(z); np.fill_diagonal(c,0); print('bins corr',abs(c).max(),'beh identical',max((ev[a].player1_resp.to_numpy()==ev[b].player1_resp.to_numpy()).mean() for a in pairs for b in pairs if a<b))
E
v/bin/python b2.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > sl.py <<'E'
import sys,os,time; sys.path.insert(0,'entries/moerel-2025')
import rps,numpy as np,pickle,scipy.io,mne
if __name__=='__main__':
    ev,part,d=pickle.load(open('all.pkl','rb')); names,xyz=rps.montage(); pairs=list(d)
    np.set_printoptions(linewidth=200,suppress=True,precision=3)
    lay=mne.channels.read_layout('biosemi',scale=False).pos[:64,:2]*[1.125,1]
    def data(order,pos=xyz):
        return [(np.einsum('ij,gjb->gib',rps.spatial_matrix(names,pos,rps.noisy_channels(part,p,pl),order),d[p]['bins'][:,pl-1].astype(float)),rps.targets_of(ev[p],pl)) for p in pairs for pl in (1,2)]
    mat=scipy.io.loadmat('osf/biosemi64.mat')['biosemi64']
    B=rps.BayesFactor(62); a=rps.decode_all(data('code',mat),seed=1)
    print('code order, .mat positions', [[round(float(B(a[:,k]-1/3)[list(r)].max()),2) for r in rps.PHASES.values()] for k in range(4)])
    dd=data('methods')
    for nm,cl in (('main',rps.clusters(lay,4)),('variant',rps.clusters(lay,3,1e-3))):
        t=time.time(); _,s=rps.decode_all(dd,seed=1,chan_clusters=cl); print(nm,time.time()-t)
        m=s.mean(0).reshape(4,64,5,4).mean(-1)*100
        pickle.dump(s,open(f'sl_{nm}.pkl','wb'))
        for lab,pre in (('a',('P','O','I')),('b',('PO','O','I'))):
            po=np.array([n.startswith(pre) for n in names]); print(lab,po.sum(),'\n',m[:,po].mean(1)-m[:,~po].mean(1))
        print(m.min(),m.max())
E
OPENBLAS_NUM_THREADS=1 v/bin/python sl.py
```

```
True outcome med [35.07 31.72 33.48] diff [-1.3 -1.1  0.   0.6  1.   1.3  1.3  1.7  1.7  1.9  2.3  2.3  2.4  2.9  2.9  3.2  3.4  3.4  3.6  4.   4.   4.   4.2  4.9  5.7  6.5  7.1  9.7 10.9 11.  14.5]
 most [32 21  9] mid [15 21 26] least [15 20 27] med [35.65 33.61 30.74] range 33.630289532293986 45.744680851063826 ties most 2 ties low 1
False outcome med [35.62 31.67 32.71] diff [ 0.2  0.4  0.6  0.6  1.2  1.2  1.5  2.1  2.1  2.5  2.7  2.7  2.9  3.3  3.5  3.7  3.7  3.8  4.   4.2  4.4  4.6  6.   6.5  6.7  8.1  9.2  9.2 10.6 11.  14.2]
 most [32 21  9] mid [15 21 26] least [15 20 27] med [35.64 33.47 30.75] range 33.82045929018789 45.68421052631579 ties most 4 ties low 1
change [75.48 72.69 72.88] [47 41 41]
markov 35.49643430436041 39.59299458163665 min lower 34.10962508899644 n above every window min 36 avg 58 w100 54 always 27
{'F': 38, 'M': 22, 'NB': 2} {'R': 55, 'L': 6, 'A': 1} {'mean': 27.85, 'std': 6.73, 'min': 18.0, 'max': 47.0}
resp given but rt 100
      r      t       p  pl
299  1  100.0  sub-02   1
85   2  100.0  sub-04   2
218  3  100.0  sub-04   2
50   1  100.0  sub-08   2
22   1  100.0  sub-18   2
37   3  100.0  sub-18   2
205  1  100.0  sub-20   2
0    3  100.0  sub-22   1
119  1  100.0  sub-26   1
113  1  100.0  sub-27   1
349  3  100.0  sub-27   1
[... 66 more lines not kept]
```

```
code order, .mat positions [[57.22, 729735.52, 16097.69], [0.0, 0.0, 87847.33], [8.18, 4.48, 0.07], [16658.78, 0.01, 0.25]]
main 7.063450813293457
a 20 
 [[-0.063 -0.221 -1.386 -0.077  0.302]
 [ 0.014  0.091 -0.105  0.125  0.39 ]
 [-0.568 -0.616  0.083 -0.089  0.268]
 [-0.662 -0.622 -0.157 -0.126 -0.041]]
b 9 
 [[-0.233 -0.439 -1.454  0.023  0.486]
 [-0.118 -0.037 -0.101  0.149  0.35 ]
 [-0.515 -0.773  0.087 -0.005  0.523]
 [-0.773 -0.58  -0.005 -0.043 -0.113]]
32.223790322580655 37.67002688172043
variant 6.567644834518433
a 20 
 [[ 0.025 -0.242 -1.459 -0.101  0.318]
 [-0.017  0.058 -0.052  0.168  0.386]
 [-0.555 -0.574  0.06  -0.194  0.203]
 [-0.601 -0.523 -0.24  -0.203 -0.167]]
b 9 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/moerel-2025/rps.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''- Electrode positions: the BioSemi 64 template of MNE, scaled to a unit sphere. The dataset has
  none. The file the code loads (biosemi64.mat) has the same positions to 0.001, except P9 and P10,
  which differ by 0.06. Standard choice.
''','''- Electrode positions: the file the code loads for this step, biosemi64.mat ([S1]), read from the
  paper's OSF project and checked against its sha256. The dataset has no positions. The BioSemi 64
  template of MNE has the same positions to 0.001, except P9 and P10, which differ by 0.06.
''')
rep('''- Searchlight clusters: the 4 nearest channels in the 2D sensor layout, and a fifth when it is as
  near as the fourth (criterion of fig2-topographies); the variant holds 4 channels with the
  centre, as the toolbox counts them.
''','''- Searchlight clusters: the 4 nearest channels in the 2D sensor layout, and a fifth when it is as
  near as the fourth (criterion of fig2-topographies); the variant holds 4 channels with the
  centre, as the toolbox counts them. The layout is FieldTrip's biosemi64.lay, which is the BioSemi
  layout that MNE carries with its horizontal axis stretched by 1.125.
''')
i=s.index('def montage():'); j=s.index('def spatial_matrix')
s=s[:i]+'''def osf_file(key):
    """A file of the paper's OSF project, read into memory and checked against its sha256."""
    url, sha = OSF[key]
    data = _open(urllib.request.Request(url, headers=AGENT))
    if hashlib.sha256(data).hexdigest() != sha:
        raise IOError(f"{key} on OSF is not the file this entry was written for")
    return loadmat(io.BytesIO(data), simplify_cells=True)


def sensors():
    """Names, unit-sphere positions (biosemi64.mat of [S1]) and 2D layout of the 64 channels, in the
    order A1 to A32, B1 to B32."""
    import mne
    layout = mne.channels.read_layout("biosemi", scale=False)
    return list(layout.names[:64]), osf_file("biosemi64.mat")["biosemi64"], layout.pos[:64, :2] * [1.125, 1]


'''+s[j:]
rep('import io\nimport json\n','import hashlib\nimport io\nimport json\n')
rep('from scipy import signal, stats\n','from scipy import signal, stats\nfrom scipy.interpolate import CubicSpline\nfrom scipy.io import loadmat\n')
import hashlib,os
t=os.environ['TMPDIR']+'/osf/'; h=lambda f:hashlib.sha256(open(t+f,'rb').read()).hexdigest()
rep('FS = 2048\n',f'''# Files of the paper's OSF project (doi:10.17605/OSF.IO/YJXKN): address and sha256
OSF = {{
    "biosemi64.mat": ("https://osf.io/download/xekwy/",
                      "{h('biosemi64.mat')}"),
    "pair-01_player-1": ("https://osf.io/download/2ur4d/",
                         "{h('dec_2ur4d.mat')}"),
    "pair-01_player-2": ("https://osf.io/download/jycsx/",
                         "{h('dec_jycsx.mat')}"),
}}

FS = 2048
''')
rep('"triggers": np.array(triggers), "complete": complete,','"triggers": np.array(triggers),')
rep('    complete = np.ones(N_GAMES, bool)\n','')
rep('self.grid = np.linspace(-20, 20, 2001)','self.grid = np.linspace(-20, 20, 1001)')
rep('leggauss(60)','leggauss(20)')
rep('self.log = np.log(np.maximum(numerator / mass, 1e-300)) - null','self.log = CubicSpline(self.grid, np.log(np.maximum(numerator / mass, 1e-300)) - null)')
rep('return np.exp(np.interp(t, self.grid, self.log))','return np.exp(self.log(np.clip(t, -20, 20)))')
i=s.index('# ---------------------------------------------------------------- behaviour')
s=s[:i]+'''# ---------------------------------------------------------------- the criteria of Figures 2 and 3
LOW, HIGH = 4.5, 7.5                    # the two readings of the cut ([CUT] in the claims file)


class Evidence:
    """All Bayes factors of one decoding run. `winner` is 0 or 1 per pair, the player who won more."""

    def __init__(self, accuracy, winner, tests):
        rows = np.arange(len(winner)) * 2
        self.accuracy = accuracy
        self.w, self.l = accuracy[rows + winner], accuracy[rows + 1 - winner]
        everyone, group, difference = tests
        self.all = everyone(accuracy - CHANCE)           # analyses, bins
        self.win, self.lose = group(self.w - CHANCE), group(self.l - CHANCE)
        self.diff = difference(self.w - self.l)

    def top(self, who, analysis, *phases):
        bins = [b for p in (phases or PHASES) for b in PHASES[p]]
        return float(getattr(self, who)[ANALYSES.index(analysis)][bins].max())


def _by_cut(rule):
    """Apply a rule at both cuts; where they differ the low cut is adopted ([CUT])."""
    low, high = rule(LOW), rule(HIGH)
    return {"outcome": low, "low": low, "high": high, "assumed": low != high}


def _single(outcome):
    return {"outcome": outcome, "low": outcome, "high": outcome, "assumed": False}


def judge(claim, e):
    """The criterion of a claim on Figure 2 (except the maps) or 3, applied to an Evidence."""
    yes, part, no = "reproduced", "partially_reproduced", "not_reproduced"
    present = {"fig2a-own-response-decision": ("own", "Decision"),
               "fig2a-own-response-response": ("own", "Response"),
               "fig2a-own-response-feedback": ("own", "Feedback"),
               "fig2b-opponent-response-feedback": ("opponent", "Feedback"),
               "fig2c-own-previous-decision": ("own previous", "Decision"),
               "fig2d-opponent-previous-decision": ("opponent previous", "Decision")}
    only_losers = {"fig3c-own-previous-losers-only": ("own previous", "Response"),
                   "fig3d-opponent-previous-losers-only": ("opponent previous", "Decision")}
    if claim in present:
        top = e.top("all", *present[claim])
        return {"top": top, **_by_cut(lambda cut: yes if top >= cut else no)}
    if claim == "fig2b-opponent-response-absent-before-feedback":
        top = e.top("all", "opponent", "Decision", "Response")
        return {"top": top, **_single(no if top >= LOW else yes)}
    if claim == "fig2c-own-previous-response-anecdotal":
        top = e.top("all", "own previous", "Response")
        return {"top": top, **_single(no if top <= 1 else part if top >= HIGH else yes)}
    if claim == "fig3a-own-response-both-groups":
        tops = [e.top(g, "own", p) for g in ("win", "lose") for p in ("Response", "Feedback")]
        def rule(cut):
            passing = sum(t >= cut for t in tops)
            return yes if passing == 4 else part if passing else no
        return {"top": tops, **_by_cut(rule)}
    if claim == "fig3b-opponent-response-feedback-only":
        tops = [(e.top(g, "opponent", "Feedback"), e.top(g, "opponent", "Decision", "Response")) for g in ("win", "lose")]
        return {"top": tops, **_by_cut(lambda cut: [no, part, yes][sum(a >= cut and b < cut for a, b in tops)])}
    if claim in only_losers:
        analysis, phase = only_losers[claim]
        losers, winners = e.top("lose", analysis, phase), e.top("win", analysis, phase)
        # winners without any passing bin implies none in this phase, so reading (i) covers (ii)
        return {"top": [losers, winners, e.top("win", analysis)],
                **_by_cut(lambda cut: no if losers < cut else part if winners >= cut else yes)}
    if claim == "fig3-no-group-difference":
        top, below = float(e.diff.max()), int((e.diff < 1).sum())
        return {"top": [top, below], **_single(yes if top < LOW and below > 40 else no)}
    raise KeyError(claim)


'''+s[i:]
open(p,'w').write(s)
E
cat > $TMPDIR/m.py <<'E'
import sys,os,time; sys.path.insert(0,'entries/moerel-2025')
import rps,numpy as np,pickle,collections
C=[l.split('id: ')[1].strip() for l in open('claims/moerel-2025.yaml') if l.startswith('- id: fig2') or l.startswith('- id: fig3')]; C.remove('fig2-topographies')
if __name__=='__main__':
    t0=time.time(); ev,part,d=pickle.load(open('all.pkl','rb')); names,xyz,xy=rps.sensors(); pairs=list(d)
    x=np.array([.7,-1.6,-.2,-1.2,-.1,3.4,3.7,.8,0,2])-np.array([1.9,.8,1.1,.1,-.1,4.4,5.5,1.6,4.6,3.4]); print(rps.BayesFactor(10,((-np.inf,np.inf),))(x),rps.BayesFactor(10,((-np.inf,0),))(x))
    T=(rps.BayesFactor(62),rps.BayesFactor(31),rps.BayesFactor(31,((-np.inf,-.5),(.5,np.inf)))); print('bf',time.time()-t0)
    win=np.array([int((ev[p].outcome==2).sum()<(ev[p].outcome==3).sum()) for p in pairs])
    res={}
    for order,seeds in (('code',[1,1001,2001,3001,4001]),('methods',[1,1001,2001,3001,4001]+list(range(2,16)))):
        dd=[(np.einsum('ij,gjb->gib',rps.spatial_matrix(names,xyz,rps.noisy_channels(part,p,pl),order),d[p]['bins'][:,pl-1].astype(float)),rps.targets_of(ev[p],pl)) for p in pairs for pl in (1,2)]
        pool=rps.decoder_pool(dd); E={s:rps.Evidence(rps.decode_all(dd,seed=s,pool=pool),win,T) for s in seeds}; pool.shutdown(); res[order]=E
        print('#####',order)
        for c in C:
            j={s:rps.judge(c,E[s]) for s in seeds}; fm=lambda v: np.round(np.ravel(v),2).tolist()
            print(c,j[1]['outcome'],'assumed',j[1]['assumed'],'high:',j[1]['high'],fm(j[1]['top']),'| 5 seeds',[(j[s]['outcome'][:4],fm(j[s]['top'])) for s in seeds[1:5]],'|',collections.Counter(v['outcome'] for v in j.values()))
    print(time.time()-t0)
E
cd $TMPDIR; OPENBLAS_NUM_THREADS=1 v/bin/python m.py
```

```
17.258880261487757 34.41693596140825
bf 21.076178550720215
##### code
fig2a-own-response-decision reproduced assumed False high: reproduced [57.22] | 5 seeds [('repr', [16.35]), ('repr', [40.16]), ('repr', [9.87]), ('repr', [19.62])] | Counter({'reproduced': 5})
fig2a-own-response-response reproduced assumed False high: reproduced [729735.21] | 5 seeds [('repr', [53910.94]), ('repr', [115467.92]), ('repr', [473143.56]), ('repr', [24918.32])] | Counter({'reproduced': 5})
fig2a-own-response-feedback reproduced assumed False high: reproduced [16097.7] | 5 seeds [('repr', [3138.49]), ('repr', [3601.74]), ('repr', [8792.2]), ('repr', [1644.09])] | Counter({'reproduced': 5})
fig2b-opponent-response-absent-before-feedback reproduced assumed False high: reproduced [0.0] | 5 seeds [('repr', [0.0]), ('repr', [0.02]), ('repr', [0.22]), ('repr', [0.01])] | Counter({'reproduced': 5})
fig2b-opponent-response-feedback reproduced assumed False high: reproduced [87847.3] | 5 seeds [('repr', [61579.31]), ('repr', [69213.01]), ('repr', [33766.86]), ('repr', [23940.71])] | Counter({'reproduced': 5})
fig2c-own-previous-decision reproduced assumed False high: reproduced [8.18] | 5 seeds [('repr', [5.92]), ('repr', [675.61]), ('repr', [75.71]), ('repr', [24.46])] | Counter({'reproduced': 5})
fig2c-own-previous-response-anecdotal reproduced assumed False high: reproduced [4.48] | 5 seeds [('part', [12.97]), ('part', [8.2]), ('part', [53.61]), ('part', [37.36])] | Counter({'partially_reproduced': 4, 'reproduced': 1})
fig2d-opponent-previous-decision reproduced assumed False high: reproduced [16658.81] | 5 seeds [('repr', [445367.24]), ('repr', [6556.14]), ('repr', [10378.48]), ('repr', [36339.95])] | Counter({'reproduced': 5})
fig3a-own-response-both-groups reproduced assumed False high: reproduced [572.67, 17.9, 3337.49, 287.67] | 5 seeds [('repr', [212.83, 6.12, 1138.69, 167.06]), ('part', [240.95, 2.69, 752.78, 894.15]), ('repr', [357.05, 17.93, 907.73, 179.57]), ('part', [20.95, 4.32, 2
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > entries/moerel-2025/requirements.in <<'E'
matplotlib
mne
numba
numpy
pandas
scipy
threadpoolctl
E
cat > $TMPDIR/build.py <<'E'
import nbformat as nbf, yaml, os, json
R=''
claims={c['id']:c for c in yaml.safe_load(open(R+'claims/moerel-2025.yaml'))['claims']}
T=json.load(open(os.environ['TMPDIR']+'/texts.json')) if os.path.exists(os.environ['TMPDIR']+'/texts.json') else {}
cells=[]
md=lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s,tag=None):
    c=nbf.v4.new_code_cell(s.strip()); 
    if tag: c.metadata['tags']=[tag]
    cells.append(c)
def claim(i,src):
    c=claims[i]; md(f"### {i}\n\n> {c['statement']}\n\n{c['source']}. \"{c['quote']}\"")
    code(src,f'claim:{i}'); md('**Result: '+T.get(i,'TODO.**'))
md(T.get('header','HEADER'))
code('''
import collections
import time
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import rps

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 100)
BLUE, ORANGE, GREEN, GREY, PINK = "#0072B2", "#D55E00", "#009E73", "#777777", "#CC79A7"

started = time.time()
files = rps.list_files()
events, participants = rps.load_behaviour(files)
pairs = list(events)
names, xyz, layout = rps.sensors()
eeg = rps.load_eeg(files, events)
print(f"\\nloaded {len(eeg)} recordings of OPENNEURO:{rps.DATASET_ID} snapshot {rps.SNAPSHOT} in {time.time() - started:.0f} s")
''')
md('''## Data check

What was loaded, and each description checked against the values.''')
code('''
print("Files read, with their ids in the snapshot (git-annex key or git blob):")
for p in pairs:
    for end in ("eeg.bdf", "events.tsv"):
        path = f"{p}/eeg/{p}_task-RPS_{end}"
        print(f"  {path}  {files[path]['size']:>10}  {files[path]['id']}")
print("  participants.tsv ", files["participants.tsv"]["id"])

rows = []
for p in pairs:
    e, h = events[p], eeg[p]["header"]
    a, b = e.player1_resp.to_numpy(), e.player2_resp.to_numpy()
    rule = np.where((a > 0) & (b > 0), np.select([a == b, (a - b) % 3 == 1], [1, 2], 3), np.where(a > 0, 2, np.where(b > 0, 3, 1)))
    onset = e.onset_sample.to_numpy() - 1
    t, v = eeg[p]["triggers"].T
    rises = t[1:][np.diff(v) > 0]
    gap = np.diff(onset) / rps.FS
    long = (np.flatnonzero(gap > 5.5) + 1).tolist()
    rows.append({"pair": p, "games": len(e), "no_resp_p1": (a == 0).sum(), "no_resp_p2": (b == 0).sum(), "both": ((a == 0) & (b == 0)).sum(),
                 "outcome_wrong": (rule != e.outcome).sum(), "onset_on_trigger": np.isin(onset, rises).sum(),
                 "onset_x_2048_ok": bool(np.allclose(e.onset * rps.FS, e.onset_sample, atol=0.01)),
                 "breaks_every_40": long == list(range(40, 480, 40)), "game_s_min": gap[gap < 5.5].min(), "game_s_max": gap[gap < 5.5].max(),
                 "rate": h["rate"][0], "unit": h["units"][0], "channels": h["n_channels"], "median_sd_uV": np.median(eeg[p]["spread"])})
check = pd.DataFrame(rows)
print("\\n", check.round(3).to_string(index=False))

ages = pd.concat([participants.player1_age, participants.player2_age])
both = lambda c: pd.concat([participants[f"player1_{c}"], participants[f"player2_{c}"]]).value_counts().to_dict()
print(f"\\n{2 * len(pairs)} participants, {both('gender')}, {both('handedness')}, age {ages.mean():.2f} SD {ages.std():.2f}, {ages.min()} to {ages.max()}")
print("Paper: 62 participants, 38 F, 22 M, 2 NB, 55 right, 6 left, 1 ambidextrous, age 27.85 SD 6.73, 18 to 47")

epochs = np.stack([eeg[p]["bins"][:, k, ::8, ::5].ravel() for p in pairs for k in (0, 1)])
same = np.corrcoef(epochs) - np.eye(len(epochs))
print(f"\\nLargest correlation between the EEG of two players, game by game: {np.abs(same).max():.2f} (a recording stored twice would give 1)")
agree = max((events[a].player1_resp.to_numpy() == events[b].player1_resp.to_numpy()).mean() for i, a in enumerate(pairs) for b in pairs[:i])
print(f"Largest share of equal responses of player 1 in two pairs: {agree:.2f} (chance about 0.33)")
''','sanity')
md(T.get('sanity1','S1'))
code('''
# Clock of the three screens. Only the Decision onset is in the events, so the Response and Feedback
# screens are taken at 2 and 4 s (Methods; [S2a]). The EEG should respond just after each.
t = rps.time_axis()
field = []
for p in pairs:
    for k in (0, 1):
        x = eeg[p]["mean_epoch"][k].astype(float)
        x = x - x.mean(0)
        field.append([(x[:, (t > on + lag) & (t <= on + lag + 0.05)].mean(1) - x[:, (t > on - 0.1) & (t <= on)].mean(1)).std()
                      for on in (0, 2, 4) for lag in np.arange(-0.1, 0.6, 0.05)])
field = np.median(np.array(field), 0).reshape(3, -1)
lags = np.arange(-0.1, 0.6, 0.05) + 0.025
print("Median global field power over 62 participants (microvolt), against the 100 ms before each screen")
print(pd.DataFrame(field, index=["Decision (0 s)", "Response (2 s)", "Feedback (4 s)"], columns=(lags * 1000).round().astype(int)).round(2).to_string())
plt.figure(figsize=(6, 3))
for row, name, c in zip(field, rps.PHASES, (BLUE, ORANGE, GREEN)):
    plt.plot(lags * 1000, row, "o-", color=c, label=name)
plt.axvline(0, color="k", lw=0.8)
plt.xlabel("Time from the assumed screen onset (ms)"); plt.ylabel("Global field power (µV)")
plt.title("The EEG responds after each assumed screen onset"); plt.legend(); plt.tight_layout(); plt.show()
''','sanity')
md(T.get('sanity2','S2'))
md('''### Problems found in the dataset''')
code('''
# The players are numbered the other way round in the EEG files than in the events and participants files.
# Decode each player's response from the EEG whose channel labels carry the same number ("1-A1" for player 1),
# and from the EEG with the other number. In the Response phase a brain should hold its own player's response.
average = np.eye(64) - 1 / 64
boxes = []                                       # bins[:, 0] is labelled "2-", bins[:, 1] is labelled "1-"
for p in pairs:
    for box in (1, 2):
        x = np.einsum("ij,gjb->gib", average, eeg[p]["bins"][:, 2 - box].astype(float))
        boxes.append((x, rps.targets_of(events[p], box)))
acc = rps.decode_all(boxes, analyses=(0, 1), seed=1) * 100
late = acc[:, :, 8:16].mean(-1)
bf = rps.BayesFactor(62)
for k, label in enumerate(["player with the same number as the EEG label", "player with the other number"]):
    print(f"Response of the {label}: Response phase {late[:, k].mean():.2f}% (chance 33.33), largest Bayes factor {bf(acc[:, k, 8:16] / 100 - 1 / 3).max():.3g}")
print(f"Other number higher in {(late[:, 1] > late[:, 0]).sum()} of {len(late)} participants, paired t = {stats.ttest_rel(late[:, 1], late[:, 0]).statistic:.2f}, p = {stats.ttest_rel(late[:, 1], late[:, 0]).pvalue:.2g}")

listed = []                                      # noisy channels listed per player in participants.tsv: are they odd in that player's EEG?
for p in pairs:
    sd = np.log10(np.median(eeg[p]["spread"], 0) + 1e-3)
    centre = np.median(sd, 1, keepdims=True)
    z = (sd - centre) / (1.4826 * np.median(np.abs(sd - centre), 1, keepdims=True))
    for player in (1, 2):
        for ch in rps.noisy_channels(participants, p, player):
            k = names.index(ch)
            listed.append((p, player, ch, z[player - 1, k], z[2 - player, k]))
listed = pd.DataFrame(listed, columns=["pair", "player", "channel", "z_other_number", "z_same_number"])
print(f"\\nListed noisy channels with a spread more than 3.5 robust SD from the other channels, of {len(listed)}: "
      f"{(listed.z_same_number.abs() > 3.5).sum()} in the EEG with the same number, {(listed.z_other_number.abs() > 3.5).sum()} in the EEG with the other number")
print(listed[(listed.z_same_number.abs() > 3.5) | (listed.z_other_number.abs() > 3.5)].round(1).to_string(index=False))

fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
for k, (label, c) in enumerate([("same number as the EEG label (as the files read)", GREY), ("other number (the paper's code)", ORANGE)]):
    m, half = acc[:, k].mean(0), stats.t.ppf(0.975, 61) * acc[:, k].std(0, ddof=1) / 62 ** 0.5
    ax[0].fill_between(rps.BIN_CENTRES, m - half, m + half, color=c, alpha=0.25, lw=0)
    ax[0].plot(rps.BIN_CENTRES, m, "o-", color=c, label=label)
ax[0].axhline(100 / 3, color="k", ls="--", lw=0.8)
for edge in (2, 4): ax[0].axvline(edge, color="k", lw=0.5)
ax[0].set(xlabel="Time from the Decision screen (s)", ylabel="Accuracy (%)", title="Decoding player N's response: whose EEG is it?")
ax[0].legend(fontsize=8)
ax[1].scatter(late[:, 0], late[:, 1], color=ORANGE, s=18)
lim = [late.min() - 1, late.max() + 1]
ax[1].plot(lim, lim, "k--", lw=0.8); ax[1].set(xlim=lim, ylim=lim, xlabel="From the EEG with the same number (%)", ylabel="From the EEG with the other number (%)",
          title="Response phase, one dot per participant")
plt.tight_layout(); plt.show()
''','finding-player-numbers')
code('''
# Channel names. The files name channels by amplifier and socket; participants.tsv names them by the 10-20 system.
# There is no channels.tsv or electrodes.tsv, and the sidecar gives 64 channels. (A list of names needs no plot.)
import json
print("Files that describe channels or electrodes:", [f for f in files if "channels" in f or "electrodes" in f or "coordsystem" in f])
print("EEGChannelCount in the sidecar:", json.loads(rps.read_bytes(files, "sub-01/eeg/sub-01_task-RPS_eeg.json"))["EEGChannelCount"])
print("Channels per file:", dict(sorted(collections.Counter(eeg[p]["header"]["n_channels"] for p in pairs).items())))
header = rps.bdf_header(files, "sub-01")["labels"]
print("First and last labels of sub-01:", header[:3], header[-3:], "; listed as noisy in participants.tsv:", rps.noisy_channels(participants, "sub-02", 1), "(sub-02, player 1)")
''','finding-channel-names')
code('''
# Recording date in participants.tsv against the date in the header of the BDF file. (Two dates need no plot.)
for p in pairs:
    table = tuple(int(v) for v in participants.loc[p, "date"].split("/"))
    d, m, y = (int(v) for v in eeg[p]["header"]["date"].split("."))
    if table != (d, m, 2000 + y):
        print(p, "participants.tsv", participants.loc[p, "date"], "; BDF header", eeg[p]["header"]["date"])
''','finding-date')
code('''
# events.json: a response time of 100 s means no response. Games where it is 100 and a response is recorded:
for p in pairs:
    for k in (1, 2):
        e = events[p]
        odd = e[(e[f"player{k}_resp"] > 0) & (e[f"player{k}_rt"] >= 100)]
        for _, r in odd.iterrows():
            print(f"{p} player {k} game {int(r.trial_num)}: response {int(r[f'player{k}_resp'])}, rt {r[f'player{k}_rt']}")
times = np.concatenate([events[p][[f"player{k}_rt"]].to_numpy().ravel() for p in pairs for k in (1, 2)])
times = times[times < 100]
print(f"Other response times: {times.min():.3f} to {times.max():.3f} s, {(times < 0.1).sum()} of {times.size} below 0.1 s")
''','finding-rt-100')
code('''
# The three screens of a game. The events give one row per game and the trigger channel one value, at the
# Decision screen. Neither says when the Response and Feedback screens come. (A missing entry needs no plot.)
print("Columns of the events:", list(events["sub-01"].columns), "; durations:", sorted({int(v) for p in pairs for v in events[p].duration.unique()}))
print("Trigger values during the games, all files:", sorted({int(v) for p in pairs for v in eeg[p]["triggers"][:, 1]}))
readme = rps.read_bytes(files, "README.txt").decode()
sidecar = rps.read_bytes(files, "sub-01/eeg/sub-01_task-RPS_events.json").decode()
print({w: w.lower() in (readme + sidecar).lower() for w in ("Decision screen", "Response screen", "Feedback")})
''','finding-phases')
md(T.get('findings','F'))
md('''## Behaviour (Figure 1)''')
code('''
def strip(ax, columns, labels, expected, tolerance, chance, colors, seed):
    """One dot per pair or participant, the median here, and the paper's median with its tolerance."""
    rng = np.random.default_rng(zlib.crc32(seed.encode()))     # sideways jitter of the dots only
    for k, (v, c) in enumerate(zip(columns, colors)):
        ax.scatter(k + rng.uniform(-0.18, 0.18, len(v)), v, s=12, color=c, alpha=0.6)
        ax.plot([k - 0.3, k + 0.3], [np.median(v)] * 2, color="k", lw=2, label="median here" if k == 0 else None)
        ax.errorbar(k + 0.38, expected[k], yerr=tolerance, fmt="D", color=PINK, ms=5, capsize=3, label="paper's median and tolerance" if k == 0 else None)
    ax.axhline(chance, color="k", ls="--", lw=0.8)
    ax.set_xticks(range(len(labels)), labels); ax.legend(fontsize=8)

wins = np.array([[(events[p].outcome == 2).sum(), (events[p].outcome == 3).sum()] for p in pairs])
winner = wins.argmax(1)                                        # 0 for player 1, 1 for player 2
print("Pairs with equal wins over the 480 games:", int((wins[:, 0] == wins[:, 1]).sum()))
outcomes, counts = {}, {}
for reading in ("both responded", "all games"):
    o, c = [], []
    for p, w in zip(pairs, winner):
        e = events[p]
        k = e[(e.player1_resp > 0) & (e.player2_resp > 0)] if reading == "both responded" else e
        o.append([(k.outcome == 2 + w).mean() * 100, (k.outcome == 3 - w).mean() * 100, (k.outcome == 1).mean() * 100])
        c += [[(k[f"player{n}_resp"] == r).sum() for r in (1, 2, 3)] for n in (1, 2)]
    outcomes[reading], counts[reading] = np.array(o), np.array(c)
''')
claim('fig1c-winner-loser-close','''
paper = np.array([35.1, 31.7, 33.5])
for reading, o in outcomes.items():
    m = np.median(o, 0)
    print(f"{reading}: medians winner {m[0]:.2f}, loser {m[1]:.2f}, draw {m[2]:.2f}; within 0.5 of the paper's {paper.tolist()}: {(np.abs(m - paper) <= 0.5).tolist()}")
o = outcomes["both responded"]
gap = pd.Series(o[:, 0] - o[:, 1], index=pairs).sort_values()
print("\\nWinner minus loser, points, per pair:\\n", gap.round(1).to_dict())
print(f"Median {gap.median():.1f}; below 2 points in {(gap < 2).sum()} pairs, below 4 in {(gap < 4).sum()}, 7 or more in {(gap >= 7).sum()}, of {len(gap)}; range of all plotted percentages {o.min():.1f} to {o.max():.1f}")
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
strip(ax[0], o.T, ["Winner wins", "Loser wins", "Draw"], paper, 0.5, 100 / 3, (BLUE, ORANGE, GREY), "moerel-2025/fig1c-winner-loser-close")
ax[0].set(ylabel="Games (%)", title="Outcomes of the 31 pairs")
ax[1].bar(range(len(gap)), gap, color=BLUE); ax[1].set(xlabel="Pair, sorted", ylabel="Winner minus loser (points)", title="Margin of the overall winner"); plt.tight_layout(); plt.show()
''')
claim('fig1d-rock-most-played','''
paper = np.array([51.61, 33.87, 14.52])
ranks = {}
for reading, c in counts.items():
    order = np.argsort(-c, axis=1, kind="stable")              # ties go to the first of Rock, Paper, Scissors [S3a]
    ranks[reading] = np.array([np.bincount(order[:, k], minlength=3) for k in range(3)])
    most = ranks[reading][0]
    share = most / 62 * 100
    s = np.sort(c, 1)
    print(f"{reading}: most played Rock {most[0]}, Paper {most[1]}, Scissors {most[2]} of 62 = {share.round(2).tolist()}%; within 10%: {(np.abs(share - paper) <= 0.1 * paper).tolist()}; "
          f"ties for most played: {(s[:, 2] == s[:, 1]).sum()}")
    for who in np.flatnonzero(s[:, 2] == s[:, 1]):
        print(f"   tie: {pairs[who // 2]} player {who % 2 + 1}, counts {c[who].tolist()}")
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.bar(np.arange(3) - 0.2, ranks["both responded"][0] / 62 * 100, 0.38, color=BLUE, label="here")
ax.bar(np.arange(3) + 0.2, paper, 0.38, color=PINK, yerr=0.1 * paper, capsize=3, label="paper and tolerance")
ax.axhline(100 / 3, color="k", ls="--", lw=0.8); ax.set_xticks(range(3), rps.RPS); ax.set(ylabel="Participants (%)", title="Most played response"); ax.legend(); plt.tight_layout(); plt.show()
''')
claim('fig1d-response-bias-spread','''
paper = np.array([35.7, 33.6, 30.7])
for reading, c in counts.items():
    s = -np.sort(-c / c.sum(1, keepdims=True) * 100, axis=1)
    m = np.median(s, 0)
    print(f"{reading}: medians most {m[0]:.2f}, mid {m[1]:.2f}, least {m[2]:.2f}; within 0.5: {(np.abs(m - paper) <= 0.5).tolist()}; most played ranges {s[:, 0].min():.1f} to {s[:, 0].max():.1f} (figure: about 34 to 46), least {s[:, 2].min():.1f} to {s[:, 2].max():.1f}")
    if reading == "both responded":
        shown = s
print(f"Quartiles of the most played percentage: {np.percentile(shown[:, 0], [25, 75]).round(1).tolist()}")
fig, ax = plt.subplots(figsize=(6, 3.4))
strip(ax, shown.T, ["Most played", "Mid", "Least played"], paper, 0.5, 100 / 3, (BLUE, GREY, ORANGE), "moerel-2025/fig1d-response-bias-spread")
ax.set(ylabel="Games (%)", title="Response bias, 62 participants"); plt.tight_layout(); plt.show()
''')
claim('fig1d-scissors-under-selected','''
for reading, r in ranks.items():
    print(f"\\n{reading}: participants for whom the response is the most, mid and least played")
    print(pd.DataFrame(r, index=["most", "mid", "least"], columns=rps.RPS).to_string())
    print("Scissors smallest in most played:", r[0].argmin() == 2, "; Scissors largest in least played:", r[2].argmax() == 2)
c = counts["both responded"]
share = c / c.sum(1, keepdims=True) * 100
print("\\nMean share of games, Rock, Paper, Scissors:", share.mean(0).round(2).tolist())
fig, ax = plt.subplots(figsize=(6, 3.2))
for k, (name, color) in enumerate(zip(rps.RPS, (BLUE, GREY, ORANGE))):
    ax.bar(np.arange(3) + 0.27 * (k - 1), ranks["both responded"][:, k], 0.25, color=color, label=name)
ax.axhline(62 / 3, color="k", ls="--", lw=0.8); ax.set_xticks(range(3), ["Most played", "Mid", "Least played"]); ax.set(ylabel="Participants (of 62)", title="Which response holds each rank"); ax.legend(); plt.tight_layout(); plt.show()
''')
claim('fig1e-bias-to-change','''
paper = np.array([75.5, 72.7, 72.9])
change, used = [], []
for p in pairs:
    a, o = events[p][["player1_resp", "player2_resp"]].to_numpy(), events[p].outcome.to_numpy()
    valid = (a > 0).all(1)
    use = (np.arange(480) % 40 != 0) & valid & np.r_[False, valid[:-1]]
    before = np.r_[0, o[:-1]]
    used.append(use.sum())
    for k, codes in ((0, (2, 3, 1)), (1, (3, 2, 1))):          # outcome before: won, lost, drawn by this player
        moved = a[:, k] != np.r_[0, a[:-1, k]]
        change.append([moved[use & (before == c)].mean() * 100 for c in codes])
change = np.array(change)
m = np.median(change, 0)
print(f"Median change after win {m[0]:.2f}, loss {m[1]:.2f}, draw {m[2]:.2f}%; within 1 of the paper's {paper.tolist()}: {(np.abs(m - paper) <= 1).tolist()}")
print("Participants above 66.7%:", (change > 200 / 3).sum(0).tolist(), "of 62; above it after all three outcomes:", int((change > 200 / 3).all(1).sum()))
print(f"Pairs of games used: {min(used)} to {max(used)} of 468 per pair; range {change.min():.1f} to {change.max():.1f}%")
fig, ax = plt.subplots(figsize=(6, 3.4))
strip(ax, change.T, ["After a win", "After a loss", "After a draw"], paper, 1, 200 / 3, (BLUE, ORANGE, GREY), "moerel-2025/fig1e-bias-to-change")
ax.set(ylabel="Response changed (%)", title="Changing the response, 62 participants (dashed: chance)"); plt.tight_layout(); plt.show()
''')
claim('fig1f-markov-above-chance','''
windows = np.arange(5, 101)
markov = np.array([rps.markov_accuracy(events[p][f"player{k}_resp"], windows) for p in pairs for k in (1, 2)]) * 100
m = markov.mean(0)
half = stats.t.ppf(0.975, 61) * markov.std(0, ddof=1) / 62 ** 0.5
print(f"Mean accuracy, window 5: {m[0]:.2f}% (paper 35.5), window 100: {m[-1]:.2f}% (paper 39.7)")
print(f"Lowest lower bound of the 95% interval over windows: {(m - half).min():.2f}% (chance 33.33)")
above = markov > 100 / 3
print(f"Participants above chance of 62: (a) at every window, fewest {above.sum(0).min()}; (b) averaged over windows {(markov.mean(1) > 100 / 3).sum()}; (c) window 100 {above[:, -1].sum()}")
print(f"Range plotted {markov.min():.1f} to {markov.max():.1f}%")
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.plot(windows, markov.T, color=GREY, lw=0.6, alpha=0.35)
ax.fill_between(windows, m - half, m + half, color=BLUE, alpha=0.3, lw=0); ax.plot(windows, m, color=BLUE, lw=2.5, label="mean and 95% interval")
ax.errorbar([5, 100], [35.5, 39.7], yerr=1, fmt="D", color=PINK, capsize=3, label="paper's mean and tolerance", zorder=5)
ax.axhline(100 / 3, color="k", ls="--", lw=0.8); ax.set(xlabel="Window (previous games)", ylabel="Accuracy (%)", title="Markov chain prediction, one line per participant"); ax.legend(fontsize=8); plt.tight_layout(); plt.show()
''')
md(T.get('decoding','D'))
code('''
def prepare(order):
    return [(np.einsum("ij,gjb->gib", rps.spatial_matrix(names, xyz, rps.noisy_channels(participants, p, k), order), eeg[p]["bins"][:, k - 1].astype(float)),
             rps.targets_of(events[p], k)) for p in pairs for k in (1, 2)]

data, data_code = prepare("methods"), prepare("code")

# The implementation against the paper's own output: the accuracies of pair 1 on OSF, made with the code's order and seed 1.
near4 = rps.clusters(layout, 3, 1e-3)                          # 4 channels with the centre, more on ties
for k in (1, 2):
    stored = rps.osf_file(f"pair-01_player-{k}")
    whole, maps = [], []
    for a in range(4):
        acc, light = rps.decode(data_code[k - 1][0], data_code[k - 1][1][:, a], 1, near4)
        whole.append(np.abs(acc - stored["decoding_accuracy"][a]["samples"]) < 1e-9)
        s = stored["searchlight_acc"][a]
        grid = np.empty((64, 20)); grid[np.array(s["fa"]["chan"]) - 1, np.array(s["fa"]["time"]) - 1] = s["samples"]
        maps.append(np.abs(light - grid) < 1e-9)
    print(f"sub-01 player {k}: {np.sum(whole)} of {np.size(whole)} decoding accuracies equal to the stored ones; searchlight {np.mean(maps):.1%} equal, all bins equal for {int(np.all(maps, axis=(0, 2)).sum())} of 64 channels")
print("Bayes factor check, R's documented example (sleep data): 17.259 expected,",
      rps.BayesFactor(10, ((-np.inf, np.inf),))(np.array([-1.2, -2.4, -1.3, -1.3, 0, -1.0, -1.8, -0.8, -4.6, -1.4])).round(3))

# Games left per participant and analysis, and the smallest fold
left = np.array([[((np.arange(480) % 40 != 0) & (t[:, a] > 0)).sum() for a in range(4)] for _, t in data])
smallest = min(np.bincount(t[(np.arange(480) % 40 != 0), a].astype(int), minlength=4)[1:].min() // 10 for _, t in data for a in range(4))
print(f"\\nGames used: {left.min()} to {left.max()} of 480 (12 first games of a block left out, and games without the decoded response); smallest fold {smallest} trials of a response")
print("Channels repaired:", sum(len(rps.noisy_channels(participants, p, k)) for p in pairs for k in (1, 2)), "in", sum(bool(rps.noisy_channels(participants, p, k)) for p in pairs for k in (1, 2)), "participants")
''','sanity')
code('''
CLAIMS = ["fig2a-own-response-decision", "fig2a-own-response-response", "fig2a-own-response-feedback",
          "fig2b-opponent-response-absent-before-feedback", "fig2b-opponent-response-feedback", "fig2c-own-previous-decision",
          "fig2c-own-previous-response-anecdotal", "fig2d-opponent-previous-decision", "fig3a-own-response-both-groups",
          "fig3b-opponent-response-feedback-only", "fig3c-own-previous-losers-only", "fig3d-opponent-previous-losers-only", "fig3-no-group-difference"]
began = time.time()
tests = (rps.BayesFactor(62), rps.BayesFactor(31), rps.BayesFactor(31, ((-np.inf, -0.5), (0.5, np.inf))))
evidence = lambda acc: rps.Evidence(acc, winner, tests)
FIVE = [1, 1001, 2001, 3001, 4001]                             # the seed of the claims file, and four more
with rps.decoder_pool(data) as pool:
    accuracy = {s: rps.decode_all(data, seed=s, pool=pool) for s in sorted({*FIVE, *range(1, 101)})}
    own_seed = {c: evidence(rps.decode_all(data, seed=rps.claim_seed(c), pool=pool)) for c in CLAIMS}
with rps.decoder_pool(data_code) as pool:
    by_code = {s: evidence(rps.decode_all(data_code, seed=s, pool=pool)) for s in FIVE}
runs = {s: evidence(a) for s, a in accuracy.items()}
main = runs[1]
average = evidence(np.mean([accuracy[s] for s in range(1, 101)], 0))
print(f"{len(runs) + len(own_seed) + len(by_code)} decoding runs of 62 participants in {time.time() - began:.0f} s")

PRINTED = [("own", "Decision", "all", 57), ("own", "Response", "all", 729735), ("own", "Feedback", "all", 16028), ("opponent", "Feedback", "all", 87847),
           ("own previous", "Decision", "all", 8), ("own previous", "Response", "all", 4), ("opponent previous", "Decision", "all", 16659),
           ("own", "Response", "win", 573), ("own", "Response", "lose", 3337), ("own previous", "Response", "lose", 11), ("opponent previous", "Decision", "lose", 2382)]
five = lambda a, p, w: [runs[s].top(w, a, p) for s in range(1, 101)]
print("\\nLargest Bayes factor per phase, beside the paper's")
print(pd.DataFrame([{"decoded": a, "phase": p, "participants": w, "paper": v, "code order": f"{by_code[1].top(w, a, p):.2f}", "Methods order (main)": f"{main.top(w, a, p):.2f}",
                     "100 seeds, 5th": f"{np.percentile(five(a, p, w), 5):.3g}", "median": f"{np.median(five(a, p, w)):.3g}", "95th": f"{np.percentile(five(a, p, w), 95):.3g}"} for a, p, w, v in PRINTED]).to_string(index=False))

def report(claim):
    """The criterion at both cuts, for the main result, the other seeds and the code's order."""
    fmt = lambda j: f"{j['outcome']:<21} low cut {j['low']:<21} high cut {j['high']:<21} largest BF {np.round(np.ravel(j['top']).astype(float), 3).tolist()}"
    print("main result, seed 1:   ", fmt(rps.judge(claim, main)))
    for s in FIVE[1:]:
        print(f"seed {s}:             ", fmt(rps.judge(claim, runs[s])))
    print("registry's claim seed: ", fmt(rps.judge(claim, own_seed[claim])))
    print("code's order, seed 1:  ", fmt(rps.judge(claim, by_code[1])))
    print("mean over 100 seeds:   ", fmt(rps.judge(claim, average)))
    print("outcomes of seeds 1 to 100:", dict(collections.Counter(rps.judge(claim, runs[s])["outcome"] for s in range(1, 101))))

def table(analysis, groups=("all",)):
    k = rps.ANALYSES.index(analysis)
    rows = {}
    for g in groups:
        acc = {"all": main.accuracy, "win": main.w, "lose": main.l}[g][:, k] * 100
        rows[f"{g} accuracy %"] = acc.mean(0).round(2)
        rows[f"{g} above chance"] = (acc > 100 / 3).sum(0)
        rows[f"{g} BF"] = [f"{v:.3g}" for v in getattr(main, g)[k]]
    print(pd.DataFrame(rows, index=[f"{b * 0.25:.2f}-{(b + 1) * 0.25:.2f} s" for b in range(20)]).T.to_string())

def plot(analysis, phase, groups=("all",), printed=None):
    k = rps.ANALYSES.index(analysis)
    look = {"all": ("62 participants", BLUE), "win": ("31 winners", GREEN), "lose": ("31 losers", ORANGE)}
    fig, ax = plt.subplots(1, 3, figsize=(14, 3.8))
    for i, g in enumerate(groups):
        acc = {"all": main.accuracy, "win": main.w, "lose": main.l}[g][:, k] * 100
        name, c = look[g]
        m, half = acc.mean(0), stats.t.ppf(0.975, len(acc) - 1) * acc.std(0, ddof=1) / len(acc) ** 0.5
        shift = 0.05 * (i - (len(groups) - 1) / 2)
        ax[0].scatter(np.repeat(rps.BIN_CENTRES + shift, len(acc)), acc.T.ravel(), s=3, color=c, alpha=0.25)
        ax[0].errorbar(rps.BIN_CENTRES + shift, m, yerr=half, color=c, marker="o", ms=4, label=name)
        ax[1].plot(rps.BIN_CENTRES, getattr(main, g)[k], "o-", color=c, label=name)
        tops = np.log10([runs[s].top(g, analysis, phase) for s in range(1, 101)])
        ax[2].hist(tops, bins=20, color=c, alpha=0.5, label=f"{name}, 100 seeds")
        ax[2].axvline(np.log10(main.top(g, analysis, phase)), color=c, lw=2, label=f"{name}, seed 1")
        if printed and printed.get(g):
            ax[2].axvline(np.log10(printed[g]), color=PINK, lw=2, ls=":", label=f"printed in the paper ({printed[g]:,})")
    ax[0].axhline(100 / 3, color="k", ls="--", lw=0.8)
    ax[0].set(ylabel="Accuracy (%)", title=f"Decoding: {analysis} response (dots: participants)")
    ax[1].set(yscale="log", ylabel="Bayes factor", title="Evidence for d > 0.5 against d = 0")
    ax[1].axhline(1, color="k", lw=0.5); ax[1].axhspan(rps.LOW, rps.HIGH, color=GREY, alpha=0.4, label="cuts, 4.5 to 7.5")
    b = rps.PHASES[phase]
    for q in ax[:2]:
        q.set_xlabel("Time from the Decision screen (s)")
        for edge in (2, 4): q.axvline(edge, color="k", lw=0.5)
        q.axvspan(b[0] * 0.25, (b[-1] + 1) * 0.25, color="#F0E442", alpha=0.2, lw=0)
        q.legend(fontsize=7)
    ax[2].axvspan(np.log10(rps.LOW), np.log10(rps.HIGH), color=GREY, alpha=0.4)
    ax[2].set(xlabel=f"log10 of the largest BF in the {phase} phase", ylabel="Seeds", title="How much the random draw matters"); ax[2].legend(fontsize=7)
    plt.tight_layout(); plt.show()
''')
md(T.get('decoding2','D2'))
two='("win", "lose")'
for i,a,ph,g,pr in [('fig2a-own-response-decision','own','Decision',None,'{"all": 57}'),('fig2a-own-response-response','own','Response',None,'{"all": 729735}'),('fig2a-own-response-feedback','own','Feedback',None,'{"all": 16028}'),
   ('fig2b-opponent-response-absent-before-feedback','opponent','Response',None,None),('fig2b-opponent-response-feedback','opponent','Feedback',None,'{"all": 87847}'),
   ('fig2c-own-previous-decision','own previous','Decision',None,'{"all": 8}'),('fig2c-own-previous-response-anecdotal','own previous','Response',None,'{"all": 4}'),('fig2d-opponent-previous-decision','opponent previous','Decision',None,'{"all": 16659}')]:
    src=f'report("{i}")\n'
    if i in('fig2a-own-response-decision','fig2b-opponent-response-absent-before-feedback','fig2c-own-previous-decision','fig2d-opponent-previous-decision'): src+=f'print()\ntable("{a}")\n'
    if 'absent' in i: src+='print(f"\\nBins of the 16 with a Bayes factor below 1: {(main.all[1, :16] < 1).sum()}; highest mean accuracy {main.accuracy[:, 1, :16].mean(0).max() * 100:.2f}%")\n'
    src+=f'plot("{a}", "{ph}"'+(f', printed={pr}' if pr else '')+')'
    claim(i,src)
claim('fig2-topographies','''
began = time.time()
near5 = rps.clusters(layout, 4)                                # the centre and its 4 nearest, a fifth when as near as the fourth
print("Channels per cluster with the centre:", dict(collections.Counter(len(c) for c in near5)), "; variant, the code's count:", dict(collections.Counter(len(c) for c in near4)))
maps = {name: rps.decode_all(data, seed=1, chan_clusters=c)[1] for name, c in (("main", near5), ("code's clusters", near4))}
maps = {name: m.reshape(62, 4, 64, 5, 4).mean(-1) * 100 for name, m in maps.items()}
readings = {"(a) P, PO, O, I": ("P", "O", "I"), "(b) PO, O, I": ("PO", "O", "I")}
def posterior_gain(m, start):
    back = np.array([n.startswith(start) for n in names])
    return m[..., back, :].mean(-2) - m[..., ~back, :].mean(-2)
seconds = ["Decision 0-1", "Decision 1-2", "Response 2-3", "Response 3-4", "Feedback 4-5"]
for name, m in maps.items():
    for reading, start in readings.items():
        g = posterior_gain(m.mean(0), start)
        feedback = g[:2, 4]
        earlier = np.r_[g[0, :4], g[2, :2], g[3, :2]]
        first, second = (feedback > 0).all(), feedback.min() > earlier.max()
        print(f"\\n{name}, posterior = {reading} ({sum(n.startswith(start) for n in names)} channels): posterior minus other channels, points")
        print(pd.DataFrame(g, index=rps.ANALYSES, columns=seconds).round(3).to_string())
        print(f"above zero in Feedback for own and opponent: {first}; larger than in every earlier bin compared (largest {earlier.max():.3f}): {second} ->",
              "reproduced" if first and second else "partially_reproduced" if first else "not_reproduced")
each = posterior_gain(maps["main"], readings["(a) P, PO, O, I"])
for a in (0, 1):
    v = each[:, a, 4]
    print(f"\\nPer participant, {rps.ANALYSES[a]} response in Feedback: gain above zero in {(v > 0).sum()} of 62, mean {v.mean():.3f}, 95% interval {v.mean() - 2 * v.std(ddof=1) / 62 ** 0.5:.3f} to {v.mean() + 2 * v.std(ddof=1) / 62 ** 0.5:.3f}")
m = maps["main"].mean(0)
for a, k in ((0, 4), (1, 4), (0, 2)):
    print(f"Highest channels, {rps.ANALYSES[a]}, {seconds[k]}:", [f"{names[j]} {m[a, j, k]:.1f}" for j in np.argsort(-m[a, :, k])[:6]])
seeds = []
for s in FIVE[1:]:
    light = rps.decode_all(data, seed=s, chan_clusters=near5)[1].mean(0).reshape(4, 64, 5, 4).mean(-1) * 100
    for reading, start in readings.items():
        g = posterior_gain(light, start); earlier = np.r_[g[0, :4], g[2, :2], g[3, :2]]
        seeds.append((s, reading, g[:2, 4].round(3).tolist(), round(float(earlier.max()), 3), bool((g[:2, 4] > 0).all() and g[:2, 4].min() > earlier.max())))
print("\\nOther seeds (seed, reading, Feedback own and opponent, largest earlier, reproduced):")
for row in seeds: print("  ", *row)
print(f"Range of the maps {m.min():.1f} to {m.max():.1f}%; values outside 33.3 to 36 are shown at the end of the scale ({(m < 100 / 3).mean():.0%} below, {(m > 36).mean():.0%} above)")
fig, ax = plt.subplots(4, 5, figsize=(10, 7.6))
for a in range(4):
    for k in range(5):
        q = ax[a, k]
        dots = q.scatter(layout[:, 0], layout[:, 1], c=m[a, :, k], s=42, cmap="inferno", vmin=100 / 3, vmax=36, edgecolors=GREY, linewidths=0.3)
        q.set_aspect("equal"); q.axis("off")
        if a == 0: q.set_title(seconds[k] + " s", fontsize=9)
        if k == 0: q.text(-0.1, 0.5, rps.ANALYSES[a], transform=q.transAxes, rotation=90, va="center", ha="right", fontsize=9)
fig.colorbar(dots, ax=ax, shrink=0.5, label="Accuracy (%)"); fig.suptitle("Channel searchlight, seen from above, nose up"); plt.show()
print(f"{time.time() - began:.0f} s")
''')
claim('fig3a-own-response-both-groups','''
report("fig3a-own-response-both-groups")
print("(largest BF: winners Response, winners Feedback, losers Response, losers Feedback)")
print(f"Decision phase: winners {main.top('win', 'own', 'Decision'):.2f}, losers {main.top('lose', 'own', 'Decision'):.2f}")
tops = np.array([[runs[s].top(g, "own", p) for g in ("win", "lose") for p in ("Response", "Feedback")] for s in range(1, 101)])
print("Seeds of 100 that pass the low cut, same order:", (tops >= rps.LOW).sum(0).tolist(), "\\n")
table("own", ("win", "lose"))
plot("own", "Feedback", ("win", "lose"))
''')
claim('fig3b-opponent-response-feedback-only','''
report("fig3b-opponent-response-feedback-only")
print("(largest BF: winners Feedback, winners 0 to 4 s, losers Feedback, losers 0 to 4 s)\\n")
table("opponent", ("win", "lose"))
plot("opponent", "Feedback", ("win", "lose"))
''')
claim('fig3c-own-previous-losers-only','''
report("fig3c-own-previous-losers-only")
print("(largest BF: losers Response, winners Response, winners all 20 bins)")
pair_of = np.array([[runs[s].top(g, "own previous", "Response") for g in ("lose", "win")] for s in range(1, 101)])
print(f"Response phase over 100 seeds: losers above winners in {(pair_of[:, 0] > pair_of[:, 1]).sum()}; passing the low cut, losers {(pair_of[:, 0] >= rps.LOW).sum()}, winners {(pair_of[:, 1] >= rps.LOW).sum()}\\n")
table("own previous", ("win", "lose"))
plot("own previous", "Response", ("win", "lose"), {"lose": 11})
''')
claim('fig3d-opponent-previous-losers-only','''
report("fig3d-opponent-previous-losers-only")
print("(largest BF: losers Decision, winners Decision, winners all 20 bins)")
pair_of = np.array([[runs[s].top(g, "opponent previous", "Decision") for g in ("lose", "win")] for s in range(1, 101)])
print(f"Decision phase over 100 seeds: losers above winners in {(pair_of[:, 0] > pair_of[:, 1]).sum()}; winners' largest BF median {np.median(pair_of[:, 1]):.2f}, range {pair_of[:, 1].min():.2f} to {pair_of[:, 1].max():.1f}, at least 4.5 in {(pair_of[:, 1] >= rps.LOW).sum()}, at least 7.5 in {(pair_of[:, 1] >= rps.HIGH).sum()}")
print("Winners' largest BF, code's order, seeds", FIVE, [round(by_code[s].top("win", "opponent previous", "Decision"), 2) for s in FIVE], "\\n")
table("opponent previous", ("win", "lose"))
plot("opponent previous", "Decision", ("win", "lose"), {"lose": 2382})
''')
claim('fig3-no-group-difference','''
report("fig3-no-group-difference")
print("(largest BF of the 80 bins, number of bins below 1)")
d = main.diff
a, b = np.unravel_index(d.argmax(), d.shape)
gap = (main.w - main.l)[:, a, b] * 100
print(f"Largest at {rps.ANALYSES[a]} response, {b * 0.25:.2f} to {(b + 1) * 0.25:.2f} s: winners minus losers {gap.mean():.2f} points, 95% interval {gap.mean() - 2.042 * gap.std(ddof=1) / 31 ** 0.5:.2f} to {gap.mean() + 2.042 * gap.std(ddof=1) / 31 ** 0.5:.2f}, d = {gap.mean() / gap.std(ddof=1):.2f}")
print(f"Bins below 1: {(d < 1).sum()}; below 1/3: {(d < 1 / 3).sum()}; second largest {np.sort(d.ravel())[-2]:.2f}")
print("Largest over seeds 1 to 100: median %.2f, 5th to 95th percentile %.2f to %.2f" % tuple(np.percentile([runs[s].diff.max() for s in range(1, 101)], [50, 5, 95])))
top_bin = collections.Counter((rps.ANALYSES[i // 20], f"{i % 20 * 0.25:.2f} s") for i in [runs[s].diff.argmax() for s in range(1, 101) if runs[s].diff.max() >= rps.LOW])
print("Where the seeds that pass the low cut have their largest bin:", dict(top_bin))

# Variants: no null interval, and independent groups (the two-sample statistic put in the same integral)
plain = rps.BayesFactor(31, ((-np.inf, np.inf),))(main.w - main.l)
t2 = stats.ttest_ind(main.w, main.l).statistic
from scipy.integrate import quad
def unpaired(t, n=31, interval=True):
    df, scale = 2 * n - 2, (n / 2) ** 0.5
    prior = stats.cauchy(scale=2 ** 0.5 / 2)
    f = lambda x: stats.nct.pdf(t, df, x * scale) * prior.pdf(x)
    cut = 0.5 if interval else 0
    return (quad(f, cut, 4)[0] + quad(f, -4, -cut)[0]) / (2 * prior.sf(cut)) / stats.t.pdf(t, df)
free = np.array([[unpaired(v) for v in row] for row in t2])
print(f"Variant, no null interval: largest {plain.max():.2f}, {(plain < 1).sum()} bins below 1; independent groups: largest {free.max():.2f}, {(free < 1).sum()} bins below 1")
fig, ax = plt.subplots(1, 2, figsize=(12, 3.8))
for k, (name, c) in enumerate(zip(rps.ANALYSES, (BLUE, ORANGE, GREEN, GREY))):
    ax[0].plot(rps.BIN_CENTRES, d[k], "o-", color=c, label=name)
ax[0].axhline(1, color="k", lw=0.8); ax[0].axhline(rps.LOW, color="k", ls="--", lw=0.8, label="low cut, 4.5")
ax[0].set(yscale="log", xlabel="Time from the Decision screen (s)", ylabel="Bayes factor", title="Winners against losers, |d| > 0.5 against d = 0 (seed 1)"); ax[0].legend(fontsize=7)
ax[1].hist(np.log10([runs[s].diff.max() for s in range(1, 101)]), bins=20, color=BLUE, alpha=0.6, label="100 seeds")
ax[1].axvline(np.log10(d.max()), color=BLUE, lw=2, label="seed 1"); ax[1].axvline(np.log10(rps.LOW), color="k", ls="--", label="low cut, 4.5")
ax[1].set(xlabel="log10 of the largest of the 80 Bayes factors", ylabel="Seeds", title="How much the random draw matters"); ax[1].legend(fontsize=7); plt.tight_layout(); plt.show()
''')
md('## Summary\n\n'+T.get('summary','SUMMARY'))
nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
for n,c in enumerate(nb.cells): c['id']=f'cell-{n:03d}'
nbf.write(nb,R+'entries/moerel-2025/reproduce_moerel_2025.ipynb')
E
cat > $TMPDIR/dev.py <<'E'
# runs the notebook's code on the cached EEG, for debugging
import json,sys,os,io,contextlib,time,pickle
sys.path.insert(0,'entries/moerel-2025')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, rps
if __name__=='__main__':
    T=os.environ['TMPDIR']; cache=pickle.load(open(T+'/all.pkl','rb'))[2]; rps.load_eeg=lambda *a,**k: cache
    os.makedirs(T+'/fig',exist_ok=True); cur=['x']; n=[0]
    def show(*a,**k): plt.savefig(f'{T}/fig/{cur[0]}.png',dpi=70); plt.close('all')
    plt.show=show
    g={'__name__':'nb'}; nb=json.load(open('entries/moerel-2025/reproduce_moerel_2025.ipynb'))
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        tag=(c['metadata'].get('tags') or ['-'])[0]; cur[0]=f"{i:03d}_{tag.replace(':','_')}"; t=time.time(); print(f'\n======== {i} {tag}',flush=True)
        exec(compile(''.join(c['source']),f'cell{i}','exec'),g); print(f'[{time.time()-t:.1f} s]',flush=True)
E
uv pip install -q --python $TMPDIR/v/bin/python pyyaml; cd $TMPDIR && v/bin/python build.py && OPENBLAS_NUM_THREADS=1 v/bin/python dev.py > dev.log 2>&1; grep -v "\.bdf\|events.tsv " dev.log | head -c 29000; date -u
```

```
======== 1 -

loaded 31 recordings of OPENNEURO:ds006761 snapshot 1.0.0 in 5 s
[4.8 s]

======== 3 sanity
Files read, with their ids in the snapshot (git-annex key or git blob):
  participants.tsv  2a8fb10cff8028c670f4d4726cb05f795831a27c

   pair  games  no_resp_p1  no_resp_p2  both  outcome_wrong  onset_on_trigger  onset_x_2048_ok  breaks_every_40  game_s_min  game_s_max rate unit  channels  median_sd_uV
sub-01    480           0           2     0              0               480             True             True       4.991         5.0 2048   uV       143     14.856000
sub-02    480           8          23     0              0               480             True             True       4.991         5.0 2048   uV       129     23.864000
sub-03    480           2           3     0              0               480             True             True       4.991         5.0 2048   uV       143     18.035000
sub-04    480           6           5     1              0               480             True             True       4.991         5.0 2048   uV       143     13.324000
sub-05    480           3           1     0              0               480             True             True       4.991         5.0 2048   uV       143     16.386000
sub-06    480           1           3     0              0               480             True             True       4.991         5.0 2048   uV       143     15.997000
sub-07    480           2           8     0              0               480             True             True       4.991         5.0 2048   uV       143     18.173000
sub-08    480           0           4     0              0               480             True             True       4.991         5.0 2048   uV       143     15.698000
sub-09    480           1           2     0              0               480             True             True       4.991         5.0 2048   uV       143     19.566999
sub-11    480           4          15     1              0           
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/63 claim:fig2-topo/,$p' dev.log; ls fig; v/bin/python - <<'E'
from PIL import Image,ImageOps
import glob,os
f=sorted(glob.glob('fig/*.png')); print(len(f))
def sheet(fs,out,cols,w):
    ims=[Image.open(x).convert('RGB') for x in fs]; ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]; h=max(i.height for i in ims)
    S=Image.new('RGB',(w*cols,h*((len(ims)+cols-1)//cols)),'white')
    for k,i in enumerate(ims): S.paste(i,((k%cols)*w,(k//cols)*h))
    S.save(out)
wide=[x for x in f if Image.open(x).width>900]; rest=[x for x in f if x not in wide]
sheet(rest,'s1.png',3,560); sheet(wide[:6],'s2.png',1,980); sheet(wide[6:],'s3.png',1,980); print(rest,wide)
E
```

```
======== 63 claim:fig2-topographies
Channels per cluster with the centre: {5: 61, 6: 3} ; variant, the code's count: {4: 50, 5: 14}

main, posterior = (a) P, PO, O, I (20 channels): posterior minus other channels, points
                   Decision 0-1  Decision 1-2  Response 2-3  Response 3-4  Feedback 4-5
own                      -0.064        -0.222        -1.385        -0.079         0.303
opponent                  0.014         0.090        -0.105         0.125         0.389
own previous             -0.568        -0.615         0.084        -0.090         0.268
opponent previous        -0.660        -0.620        -0.157        -0.128        -0.040
above zero in Feedback for own and opponent: True; larger than in every earlier bin compared (largest -0.064): True -> reproduced

main, posterior = (b) PO, O, I (9 channels): posterior minus other channels, points
                   Decision 0-1  Decision 1-2  Response 2-3  Response 3-4  Feedback 4-5
own                      -0.235        -0.439        -1.453         0.021         0.487
opponent                 -0.118        -0.036        -0.101         0.149         0.351
own previous             -0.515        -0.772         0.087        -0.008         0.522
opponent previous        -0.773        -0.579        -0.005        -0.044        -0.112
above zero in Feedback for own and opponent: True; larger than in every earlier bin compared (largest 0.021): True -> reproduced

code's clusters, posterior = (a) P, PO, O, I (20 channels): posterior minus other channels, points
[... 166 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s3.png"
}
```

Result: no output.

**Agent**

The plots agree with the printed numbers. I'll fix a few legends and overlong titles, then write the conclusions, README, `entry.yaml` and attempt record, and start the real streamed run.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
s=open('build.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('title="Which response holds each rank"); ax.legend();','title="Which response holds each rank", ylim=(0, 46)); ax.legend(ncol=3, loc="upper center");')
rep('title=f"Decoding: {analysis} response (dots: participants)")','title=f"Accuracy, {analysis} response")')
rep('title="How much the random draw matters"); ax[2].legend(fontsize=7)\n    plt','title="How much the random draw matters"); ax[2].margins(y=0.45); ax[2].legend(fontsize=7, loc="upper left")\n    plt')
rep('title="Decoding player N\'s response: whose EEG is it?")\nax[0].legend(fontsize=8)','title="Decoding player N\'s response: whose EEG is it?")\nax[0].set_ylim(31, 42); ax[0].legend(fontsize=8, loc="upper left")')
open('build.py','w').write(s)
E
cat > texts.py <<'E'
import json,os
T={}
T['header']='''# Reproducing Moerel et al. (2025) from OPENNEURO:ds006761

**Paper.** Moerel D, Grootswagers T, Chin JLL, Ciardo F, Nijhuis P, Quek GL, Smit S, Varlet M (2025).
Neural decoding of competitive decision-making in Rock-Paper-Scissors. *Social Cognitive and Affective
Neuroscience*, nsaf101. [doi:10.1093/scan/nsaf101](https://doi.org/10.1093/scan/nsaf101). The claims file was
written from the full text in PubMed Central (PMC12628313), the figures and the code of the paper's OSF project
([doi:10.17605/OSF.IO/YJXKN](https://doi.org/10.17605/OSF.IO/YJXKN)).

**Dataset.** [OPENNEURO:ds006761](https://openneuro.org/datasets/ds006761/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds006761.v1.0.0. The paper cites this version, and it is the only one published. The
first check below prints the `id` of each file read. Everything is streamed from the snapshot's own addresses.

**What it holds.** The 31 pairs (62 participants) the paper analysed, each with one BDF file holding the EEG of
both players, and an events file with both players' responses and the outcome of 480 games. The three pairs the
paper excluded are not in it.

**Outside inputs, all from the paper's OSF project.** The electrode positions that its code uses to repair noisy
channels (`biosemi64.mat`), and the decoding output it stores for pair 1, used only to check this implementation.

**Random draws.** The pseudo-trials are random. The claims file names the seed of the paper's code, 1, and the
generator here repeats its draws, so 1 is the main seed. Every result is also given under 1001, 2001, 3001 and
4001, under seeds 1 to 100, and under the registry's own seed for the claim.

| Claim | Status |
|---|---|
| Figure 1, behaviour: fig1c-winner-loser-close, fig1d-rock-most-played, fig1d-response-bias-spread, fig1d-scissors-under-selected, fig1e-bias-to-change, fig1f-markov-above-chance | tested |
| Figure 2A, B: fig2a-own-response-decision, fig2a-own-response-response, fig2a-own-response-feedback, fig2b-opponent-response-absent-before-feedback, fig2b-opponent-response-feedback | tested |
| Figure 2C, D and maps: fig2c-own-previous-decision, fig2c-own-previous-response-anecdotal, fig2d-opponent-previous-decision, fig2-topographies | tested |
| Figure 3: fig3a-own-response-both-groups, fig3b-opponent-response-feedback-only, fig3c-own-previous-losers-only, fig3d-opponent-previous-losers-only, fig3-no-group-difference | tested |

No claim is blocked.'''
T['sanity1']='''All 31 recordings have 480 games in 12 blocks of 40, at 2048 Hz in microvolts. Every `onset_sample` falls on a
rise of the trigger channel of the same file (counting samples from 1), so the events and the EEG share a clock.
Every outcome follows from the two responses by the rules of the game, with a single missing response lost and
two missing responses a draw. The demographics equal the paper's. No recording or response sequence is stored twice.
A game lasts 4.991 to 5.0 s, so the last samples of the 5 s epoch can reach up to 9 ms into the next game.'''
T['sanity2']='''The field power rises after 0, 2 and 4 s and not before, so the assumed times of the Response and Feedback
screens are consistent with the EEG. The opponent's response, which a player sees only on the Feedback screen, becomes
decodable in the bins after 4 s (fig2b below), which supports the same timing.'''
T['findings']='''**What these cells show.**

- *Player numbers.* The EEG labelled "1-" belongs to player 2 of the events and participants files, and the EEG
  labelled "2-" to player 1. Read by number, a player's response cannot be decoded from "their" EEG in the Response
  phase (33.52%, largest Bayes factor 0.00117); read the other way it can (36.28%, 1.23e+06). Of the 51 listed noisy
  channels, 14 stand out in the EEG with the other number and none in the EEG with the same number. The paper's
  code swaps the players and says so in a comment. Nothing in the dataset does. The evidence is for the group and for
  the pairs with a visibly noisy channel; it does not prove the swap pair by pair.
- *Channel names.* The dataset has no list of channels or electrodes. The files name sockets ("1-A1"), and
  participants.tsv names 10-20 sites. The sidecar gives 64 channels, and the files hold 129 to 285.
- *Date.* The recording date of sub-22 differs by ten days between participants.tsv and its BDF header.
- *Response times.* 15 games have a recorded response with the time that stands for "no response", 100 s.
- *Screens.* Neither the events, their description, the triggers nor the README says that a game has three screens, or when
  the second and third come.

None of the last four changes a result here.'''
T['decoding']='''## Decoding (Figures 2 and 3)

One set of decoding runs serves all the claims. The method is [DECODING] and [BAYES] in the claims file: average
reference, repair of the listed channels, 256 Hz, a baseline before each screen, 250 ms bins, 10 folds, 20
pseudo-trials of 4 trials per fold and response, LDA, and a Bayes factor for d > 0.5 against d = 0. The main result uses
the order of the Methods (reference, then repair). The paper's code repairs first, and is the variant.

The player with the EEG labelled "2-" is player 1, as in the paper's code and as shown above.'''
T['decoding2']='''**The dataset gives the paper's numbers.** With the order and seed of the paper's code, all 160 decoding accuracies
of pair 1 equal the ones the authors stored. Of the eleven Bayes factors printed in the paper, ten equal the ones here
after rounding. The exception is the own response in Feedback, 16,098 here and 16,028 in print.

Two choices move these numbers: the order of reference and repair, which affects the 22 participants with repaired channels,
and the random draw of pseudo-trials. Over 100 seeds the largest Bayes factor of a phase ranges over one to two orders of
magnitude. Strong effects stay far above any cut. Weak ones, and the splits into winners and losers, cross it.

Each claim below is judged by its criterion at both readings of the cut, a Bayes factor of 4.5 and of 7.5. Where the two
differ, the claims file adopts the lower one, and the outcome rests on that assumption.'''
T['fig1c-winner-loser-close']='''reproduced.** With games where both players responded, the medians are 35.07% for the winner, 31.72% for the
loser and 33.48% for draws, all within 0.5 of Figure 1C. The margin is below 4 points in 21 of 31 pairs and 7 points or more
in 5. With all 480 games only the loser's median matches, so the figure leaves out games with a missing response, as the code does. In two
pairs the overall winner won slightly fewer of the games in which both responded.'''
T['fig1d-rock-most-played']='''reproduced.** Rock is the most played response of 32 participants, Paper of 21 and Scissors of 9, the paper's
51.61, 33.87 and 14.52%, under both readings. Two participants (four with all games) have a tie for most played, given to the
first of Rock, Paper, Scissors as in the code.'''
T['fig1d-response-bias-spread']='''reproduced.** The medians of the most, mid and least played responses are 35.65, 33.61 and 30.74%, within 0.5 of
the figure, under both readings. The most played response takes 33.6 to 45.7% of a participant's games.'''
T['fig1d-scissors-under-selected']='''reproduced.** Scissors is the most played response of the fewest participants (9) and the least played of
the most (27), under both readings. In the mean share of games Scissors (32.10%) is barely below Paper (32.56%), and both are below Rock (35.34%). The
paper reports no test.'''
T['fig1e-bias-to-change']='''reproduced.** The median participant changes response after 75.48% of wins, 72.69% of losses and 72.88% of
draws, within 1 point of the figure and above the 66.7% of chance. 47, 41 and 41 of 62 participants are above chance after each outcome,
and 25 after all three.'''
T['fig1f-markov-above-chance']='''reproduced.** Mean accuracy is 35.50% with 5 previous games and 39.59% with 100, within 1 point of the figure.
The lower bound of the 95% interval is at least 34.11% at every window. More than half of the participants are above chance under all three
readings: at least 36 at every window, 58 on average over windows, and 54 at window 100.'''
T['fig2a-own-response-decision']='''reproduced.** The largest Bayes factor in the Decision phase is 64.5, at 0.5 to 0.75 s with 35.73% accuracy, where the
paper has 57. It passes both cuts. The code's order gives 57.2. All five main seeds give the same outcome. Of seeds 1 to 100, 8 stay below
the low cut, so the evidence for this early effect is moderate.'''
T['fig2a-own-response-response']='''reproduced.** The largest Bayes factor is 1.23 million, at 2.25 to 2.5 s with 38.58% accuracy (paper 729,735, which
the code's order gives exactly). All 100 seeds agree.'''
T['fig2a-own-response-feedback']='''reproduced.** The largest Bayes factor is 17,494, at 4.5 to 4.75 s with 36.75% accuracy (paper 16,028; the code's
order gives 16,098). All 100 seeds agree.'''
T['fig2b-opponent-response-absent-before-feedback']='''reproduced.** No bin before the Feedback screen shows the opponent's response. The largest of the 16 Bayes factors is 0.0009, all
16 are below 1, and the highest mean accuracy is 33.94%. All 100 seeds agree.'''
T['fig2b-opponent-response-feedback']='''reproduced.** The largest Bayes factor is 95,107, at 4.25 to 4.5 s with 37.65% accuracy (paper 87,847, which
the code's order gives exactly). All 100 seeds agree.'''
T['fig2c-own-previous-decision']='''reproduced, on the assumption of the low cut.** The largest Bayes factor is 7.44 (paper 8; the code's order gives 8.18). It
passes the low cut and falls just short of the high one, so the outcome rests on the low cut. All five main seeds give the same outcome, with values from
7.21 to 1,053, and 95 of seeds 1 to 100 do. The largest value is at 1.75 to 2 s here and at 1 to 1.25 s in the figure; here that bin has 5.35.'''
T['fig2c-own-previous-response-anecdotal']='''partially reproduced.** The evidence is there and is stronger than the paper reports. The largest Bayes factor is
9.53 (paper 4), which passes both cuts and is no longer anecdotal. The code's order with seed 1 gives 4.48, the paper's value, so the
paper's weaker evidence depends on that order and that draw. The five main seeds give 9.5 to 82.7, and 91 of seeds 1 to 100 give this outcome.'''
T['fig2d-opponent-previous-decision']='''reproduced.** The largest Bayes factor is 38,644, at 0.5 to 0.75 s with 37.10% accuracy (paper 16,659, which the
code's order gives). All 100 seeds agree.'''
T['fig2-topographies']='''reproduced, on an assumed measure.** In Feedback the posterior channels exceed the others by 0.30 points for the own response and 0.39 for the
opponent's. Both are above every earlier bin compared (largest -0.06), and the same holds for the narrower set of posterior channels, for the code's clusters, and for four other
seeds. The effect is small. Per participant it is above zero in 35 and 38 of 62, and both 95% intervals include zero. The
paper compares the maps by eye, so the measure is an assumption. Early in the Response phase the own response is decoded best from frontal channels (F5, F3, F7).'''
T['fig3a-own-response-both-groups']='''reproduced, but it depends on the random draw.** All four cells pass both cuts: winners 1,074 in Response and 15.8 in Feedback, losers 5,889 and
353. The winners' Feedback cell is the weak one. Two of the five main seeds leave it below the low cut (3.27 and 4.04), which makes the claim partially
reproduced, and so do 43 of seeds 1 to 100. The other three cells pass in all 100. In the Decision phase the largest value is 6.02 for winners and 2.85 for losers.'''
T['fig3b-opponent-response-feedback-only']='''reproduced.** In Feedback the largest Bayes factor is 908 for winners and 169 for losers. Before it, no value is above 0.032 in either
group. The five main seeds agree, and 99 of seeds 1 to 100.'''
T['fig3c-own-previous-losers-only']='''reproduced, but it depends on the random draw.** Losers reach 10.5 in the Response phase (paper 11) and winners 0.92, or 1.53 over all 20
bins, so the claim holds at both cuts. The other main seeds give two partial outcomes, in which winners pass as well, one not reproduced, in
which losers fail, and one reproduced. Of seeds 1 to 100, 70 reproduce it. Losers pass the low cut in 99 and winners in 29. Losers have the larger value in
94. The evidence in losers is steady, and "only losers" is not.'''
T['fig3d-opponent-previous-losers-only']='''partially reproduced, on the assumption of the low cut.** Losers reach 3,174 in the Decision phase (paper 2,382). Winners reach 6.59, which passes the
low cut and not the high one, so "only losers" holds at the high cut alone. The code's order with seed 1 gives winners 3.86, below both cuts, and losers 2,382, as in the paper. With
other seeds the winners' value is mostly higher, in either order. Its median over seeds 1 to 100 is 16.66, at least 4.5 in 90 of them and at least 7.5 in 79. The
losers' value is larger than the winners' in all 100.'''
T['fig3-no-group-difference']='''not reproduced under the main seed, and it depends on the random draw.** One of the 80 bins passes the low cut. It is the opponent's response at 4 to
4.25 s, with a Bayes factor of 5.47, where winners exceed losers by 2.56 points (95% interval 0.79 to 4.32, d = 0.53). The criterion allows none. The other 79 bins are below 1, and 76 below 1/3,
so the second half of the claim, that most bins favour no difference, holds. The code's order with seed 1 gives 1.58 in the largest bin and reproduces the claim, as do three of the five main seeds and 83 of
seeds 1 to 100. The outcome comes from one bin near the cut, and is not evidence of a strong difference between the groups.'''
rows=[('fig1c-winner-loser-close','reproduced'),('fig1d-rock-most-played','reproduced'),('fig1d-response-bias-spread','reproduced'),('fig1d-scissors-under-selected','reproduced'),('fig1e-bias-to-change','reproduced'),('fig1f-markov-above-chance','reproduced'),
('fig2a-own-response-decision','reproduced'),('fig2a-own-response-response','reproduced'),('fig2a-own-response-feedback','reproduced'),('fig2b-opponent-response-absent-before-feedback','reproduced'),('fig2b-opponent-response-feedback','reproduced'),
('fig2c-own-previous-decision','reproduced (assumption: low cut)'),('fig2c-own-previous-response-anecdotal','partially reproduced (stronger than in the paper)'),('fig2d-opponent-previous-decision','reproduced'),('fig2-topographies','reproduced (assumption: measure)'),
('fig3a-own-response-both-groups','reproduced, seed sensitive'),('fig3b-opponent-response-feedback-only','reproduced'),('fig3c-own-previous-losers-only','reproduced, seed sensitive'),('fig3d-opponent-previous-losers-only','partially reproduced (assumption: low cut)'),('fig3-no-group-difference','not reproduced, seed sensitive')]
fail='A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper\'s method.'
tab='| Claim | Outcome |\n|---|---|\n'+'\n'.join(f'| {a} | {b} |' for a,b in rows)
T['summary']=fail+'\n\n'+tab+'''

**The dataset supports the paper's numbers.** With the order of steps and the seed of the paper's code, the decoding accuracies stored for pair 1
are repeated exactly, and ten of the eleven printed Bayes factors after rounding. The three claims that are not fully reproduced differ because the main
result follows the order of the Methods. All three are reproduced with the code's order and seed 1.

**What depends on the random draw.** The code fixes one seed for the pseudo-trials. Over 100 seeds the encoding of the own, the opponent's and the previous responses
over all participants is mostly stable. The statements about one group only are less so: winners also show the opponent's previous response in the
Decision phase in 90 of 100 draws.

**How the analysis differs from the paper's.** The main result re-references before the channel repair (Methods), where the code repairs first. The toolboxes are
re-implemented. The searchlight clusters hold the centre and 4 or 5 neighbours (Methods), where the code's hold 4 channels in all. The cut for a Bayes factor that
counts as evidence, and the measure for the maps, are not in the paper.

**What was found about the dataset.**

- The EEG of player 1 is labelled "2-" and that of player 2 "1-", and nothing in the dataset says so.
- There is no list of channels or electrodes, and the sidecar's channel count does not match the files.
- The recording date of sub-22 disagrees with its BDF header.
- In 15 games a response is recorded with the response time that stands for none.
- The Response and Feedback screens are not in the events or their description.'''
json.dump(T,open(os.environ['TMPDIR']+'/texts.json','w'))
R='entries/moerel-2025/'
open(R+'README.md','w').write(f'''# Moerel et al. (2025) from OPENNEURO:ds006761

Tests the findings of [Moerel et al. (2025)](https://doi.org/10.1093/scan/nsaf101) on
[OPENNEURO:ds006761](https://openneuro.org/datasets/ds006761/versions/1.0.0), snapshot 1.0.0: the EEG and the
responses of 31 pairs who played 480 games of Rock-Paper-Scissors.

{tab}

{fail}

With the order of steps and the random seed of the paper's code, the dataset gives ten of the eleven Bayes
factors printed in the paper after rounding, and the decoding accuracies the authors stored for pair 1 exactly. The main result
follows the order of the Methods, which differs from the code's. Some statements about winners or losers
only change with the random draw of pseudo-trials, so each is shown over 100 seeds.

Anyone using the EEG should know that the channels labelled "1-" belong to player 2 of the events file, and "2-" to
player 1.

Checks that passed: event onsets against the trigger channel, outcomes against responses, block structure,
sampling rate, units, demographics against the paper, the timing of the three screens, and a search for recordings stored twice.

- `reproduce_moerel_2025.ipynb`: the analysis. It streams 84 GB and takes about 15 minutes on 4 CPUs.
- `rps.py`: reading the recordings, the preprocessing, the decoding, the Bayes factors and the criteria. Other notebooks on this
  dataset can import it.

The attempt record is [`attempts/moerel-2025-01.yaml`](../../attempts/moerel-2025-01.yaml).
''')
open(R+'entry.yaml','w').write('''schema_version: 1
name: moerel-2025
type: reproduction
title: Decoding decisions in Rock-Paper-Scissors from hyperscanning EEG (Moerel et al. 2025)
description: Tests the findings of Moerel et al. (2025) on OpenNeuro dataset ds006761, the EEG and
  responses of 31 pairs playing Rock-Paper-Scissors. It repeats the behavioural measures, the decoding of
  each player's own, opponent's and previous responses, the channel searchlight and the comparison of
  winners and losers, and shows how the results change with the random draw of pseudo-trials.
license: Apache-2.0
notebooks:
- path: reproduce_moerel_2025.ipynb
  title: Reproducing Moerel et al. (2025) from ds006761
  runtime_minutes: 15
helpers:
- rps.py
related:
- id: openneuro:ds006761/1.0.0
  relation: uses_data
- id: doi:10.1093/scan/nsaf101
  relation: reproduces
''')
E
python3 texts.py && v/bin/python build.py && cd  && python tools/entry.py lock entries/moerel-2025 && python tools/entry.py check entries/moerel-2025; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'))['properties'];print(json.dumps(d['outcomes'])[1500:5000]);print(json.dumps({k:d[k] for k in ('inputs','findings')})[:6000])"; grep -n "^inputs\|^findings" -A12 attempts/fouke-2025-01.yaml | tail -40
```

```
wrote moerel-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
hen the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).", "type": "boolean"}, "seed_sensitive": {"type": "boolean", "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3)."}, "proposed": {"description": "A change of outcome found after the last verification round, held until a further round agrees with it.", "type": "object", "additionalProperties": false, "required": ["outcome", "reason"], "properties": {"outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "reason": {"type": "string", "minLength": 1}}}}, "allOf": [{"if": {"properties": {"outcome": {"const": "blocked"}}}, "then": {"required": ["blocked_by", "notes"]}}, {"if": {"properties": {"assumed": {"const": true}}, "required": ["assumed"]}, "then": {"required": ["deviations"], "properties": {"deviations": {"minItems": 1}, "outcome": {"not": {"const": "blocked"}}}}}]}}
{"inputs": {"description": "Everything the attempt used that is not in the dataset.", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["what", "source"], "properties": {"what": {"type": "string", "minLength": 1}, "source": {"description": "A DOI, or a repository URL with the commit read.", "type": "string", "minLength": 1}}}}, "findings": {"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's
[... 40 more lines not kept]
```

**Agent**

The entry locks and passes its check. I'm starting the real streamed run from a clean environment and writing the attempt record alongside it.

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/moerel-2025 2>&1 | tail -15; date -u; ls -la executed/moerel-2025
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,os
NB='reproduce_moerel_2025.ipynb'
fold=lambda s:' '.join(s.split())
ORDER="Main result in the order of the Methods (EEG acquisition and pre-processing, 'First, we re-referenced the data to the common average', then the channel repair), as the claims file sets; the paper's code ([S1], [S2a]) repairs first and is shown as a variant."
SEED="Main seed 1, the seed of the paper's code named in the claims file ([DECODING] 5); its draws are repeated exactly. The four further seeds are 1001, 2001, 3001 and 4001. The registry's own seed for the claim and seeds 1 to 100 are shown as variants."
TOOL="FieldTrip and CoSMoMVPA steps are re-implemented in Python from the source of the releases the Methods name (20240110 and 1.1.0). With the code's order all 160 decoding accuracies stored by the authors for pair 1 are repeated."
CUT="Assumption: a Bayes factor of 4.5 or more counts as evidence (the low cut). The paper states no cut; the claims file adopts the low one where the two readings differ, because it agrees with the Results on presence and absence in Figures 2 and 3."
base=[ORDER,SEED,TOOL]
O=[]
def o(c,out,notes,dev=None,**k):
    d={'claim':c,'outcome':out,'notebook':NB,'output':'claim:'+c,**k,'notes':fold(notes)}
    if dev: d['deviations']=[fold(x) for x in dev]
    O.append(d)
R,P,N='reproduced','partially_reproduced','not_reproduced'
o('fig1c-winner-loser-close',R,"Medians over 31 pairs with games where both players responded are winner 35.07%, loser 31.72%, draw 33.48%. The margin is below 4 points in 21 pairs and 7 or more in 5 (range -1.3 to 14.5). With all 480 games the medians are 35.62, 31.67 and 32.71, and only the loser's matches.",
  ["Two readings of the games counted were run, as the criterion lists them; the first, the code's, matches Figure 1C."],measured=[35.07,31.72,33.48])
o('fig1d-rock-most-played',R,"Rock 32, Paper 21 and Scissors 9 of 62 participants, the same under both readings of the games counted. Ties for most played, given to the first of Rock, Paper, Scissors, occur in 2 participants (4 with all games).",
  ["The games counted are open in the text; both readings were run and both match."],measured=[51.61,33.87,14.52])
o('fig1d-response-bias-spread',R,"Medians of the most, mid and least played response are 35.65, 33.61 and 30.74% (35.64, 33.47 and 30.75 with all games). The most played response takes 33.6 to 45.7% of games, against about 34 to 46 in the figure.",
  ["The games counted are open in the text; both readings were run and both match."],measured=[35.65,33.61,30.74])
o('fig1d-scissors-under-selected',R,"Scissors is most played in 9 participants (Rock 32, Paper 21) and least played in 27 (Rock 15, Paper 20), under both readings. The mean share of games is Rock 35.34, Paper 32.56 and Scissors 32.10%, so Scissors is barely below Paper on that measure.")
o('fig1e-bias-to-change',R,"Median change after a win 75.48%, a loss 72.69% and a draw 72.88%. Above 66.7% are 47, 41 and 41 of 62 participants, and 25 after all three outcomes.",measured=[75.48,72.69,72.88])
o('fig1f-markov-above-chance',R,"Mean accuracy 35.50% at a window of 5 games and 39.59% at 100. The lower bound of the 95% interval is at least 34.11% at every window. Above chance are (a) at least 36 of 62 at every window, (b) 58 averaged over windows, (c) 54 at window 100.",
  ["The Methods give only the window sizes; the rest of the model follows the paper's code ([S2b]), as the criterion says."],measured=[35.50,39.59])
o('fig2a-own-response-decision',R,"Largest Bayes factor 64.5 at 0.5 to 0.75 s (accuracy 35.73%), past both cuts; paper 57, code's order 57.2. Over the five seeds 64.5, 18.9, 29.2, 15.2 and 14.9, all with this outcome. Of seeds 1 to 100, 92 give it and 8 stay below the low cut.",base)
o('fig2a-own-response-response',R,"Largest Bayes factor 1,228,216 at 2.25 to 2.5 s (accuracy 38.58%); paper 729,735, code's order 729,735. Over the five seeds 81,190 to 1,228,216. All of seeds 1 to 100 give this outcome.",base)
o('fig2a-own-response-feedback',R,"Largest Bayes factor 17,494 at 4.5 to 4.75 s (accuracy 36.75%); paper 16,028, code's order 16,098, the only printed Bayes factor that the code's order and seed do not give after rounding. Over the five seeds 1,925 to 17,494. All of seeds 1 to 100 give this outcome.",base)
o('fig2b-opponent-response-absent-before-feedback',R,"The largest of the 16 Bayes factors is 0.0009 and all 16 are below 1; the highest mean accuracy is 33.94%. Over the five seeds the largest is 0.15. All of seeds 1 to 100 give this outcome.",base)
o('fig2b-opponent-response-feedback',R,"Largest Bayes factor 95,107 at 4.25 to 4.5 s (accuracy 37.65%); paper 87,847, code's order 87,847. Over the five seeds 38,526 to 95,107. All of seeds 1 to 100 give this outcome.",base)
o('fig2c-own-previous-decision',R,"Largest Bayes factor 7.44 at 1.75 to 2 s, past the low cut and just short of the high one; paper 8 at 1 to 1.25 s, where this has 5.35; code's order 8.18. Over the five seeds 7.21 to 1,053, all reproduced at the low cut (two fail the high one). Of seeds 1 to 100, 95 give this outcome. Question for the authors. Which Bayes factor counts as information being present? The legend of Figure 2 says above 1, the Results call 4 anecdotal and 8 evidence.",base+[CUT],assumed=True)
o('fig2c-own-previous-response-anecdotal',P,"The evidence is stronger than reported. Largest Bayes factor 9.53 at 2.5 to 2.75 s (accuracy 35.46%), past both cuts, where the paper has 4. The code's order with seed 1 gives 4.48, and would be reproduced. Over the five seeds 9.53 to 82.7, all with this outcome. Of seeds 1 to 100, 91 give it and 9 are anecdotal as in the paper; the registry's own seed for the claim gives 4.63, also reproduced.",base)
o('fig2d-opponent-previous-decision',R,"Largest Bayes factor 38,644 at 0.5 to 0.75 s (accuracy 37.10%); paper 16,659, code's order 16,659. Over the five seeds 12,027 to 631,643. All of seeds 1 to 100 give this outcome.",base)
o('fig2-topographies',R,"Posterior (P, PO, O, I) minus other channels in Feedback is 0.30 points for the own response and 0.39 for the opponent's, against -0.06 or less in every earlier bin compared. With PO, O and I only it is 0.49 and 0.35 against 0.02. The code's clusters and the four other seeds give the same outcome (Feedback 0.22 to 0.46). The effect is small, above zero in 35 and 38 of 62 participants, and both 95% intervals over participants include zero. The distributed pattern before Feedback is not tested by the criterion; in the maps the own response at 2 to 3 s is highest at frontal channels (F5, F3, F7). Question for the authors. How were the searchlight neighbours chosen, and by what measure were the maps compared?",
  base+["Assumption: the contribution of posterior channels is measured as their mean accuracy minus that of the other channels, the measure of the claims file; the paper compares the maps by eye (Results, Neural decoding of player and opponent decisions, paragraph 1).",
  "Clusters of the centre and its 4 nearest channels in the 2D layout, and a fifth on ties (Methods, Decoding analysis, 'the main channel and 4 or 5 neighbouring channels'). The code's clusters, 4 channels with the centre, are a variant; they match the stored searchlight of pair 1 in about 94% of values, the rest being ties that rounding breaks differently."],assumed=True)
o('fig3a-own-response-both-groups',R,"Largest Bayes factors in Response and Feedback are 1,074 and 15.8 for winners and 5,889 and 353 for losers, past both cuts (paper 573 and 3,337; code's order 573 and 3,337). Winners in Feedback are the weak cell. Over the five seeds it is 15.8, 5.46, 3.27, 27.9 and 4.04, so seeds 2001 and 4001 give partially reproduced. Of seeds 1 to 100, 57 reproduce the claim and 43 partially. The other three cells pass in all. In the Decision phase the largest is 6.02 for winners and 2.85 for losers.",base,seed_sensitive=True)
o('fig3b-opponent-response-feedback-only',R,"Largest Bayes factor in Feedback 908 for winners and 169 for losers; before it 0.029 and 0.032. Over the five seeds winners have 209 to 1,009 and losers 22 to 169, all with this outcome, as do 99 of seeds 1 to 100.",base)
o('fig3c-own-previous-losers-only',R,"Losers 10.5 in the Response phase (paper 11, code's order 11.1); winners 0.92 there and 1.53 over all 20 bins, so the claim holds under both readings and both cuts. Over the five seeds losers and winners in Response are 10.5 and 0.92 (reproduced), 2.99 and 5.04 (not reproduced), 17.7 and 4.85 (partially), 22.5 and 0.62 (reproduced), 5.51 and 22.3 (partially). Of seeds 1 to 100, 70 reproduce it, 29 partially and 1 not. Losers pass the low cut in 99 and winners in 29. That only losers show this is a matter of the draw.",base,seed_sensitive=True)
o('fig3d-opponent-previous-losers-only',P,"Losers 3,174 in the Decision phase (paper 2,382, code's order 2,382). Winners reach 6.59, past the low cut and not the high one, so the claim is reproduced at the high cut alone. In the code's order with seed 1 winners reach 3.86 and the claim is reproduced at both. Over the five seeds winners have 6.59, 32.8, 6.36, 7.59 and 12.4, all partially reproduced. Over seeds 1 to 100 winners have a median of 16.7 (2.91 to 133), at least 4.5 in 90 and at least 7.5 in 79; losers are higher in all 100. Question for the authors. Which Bayes factor counts as information being present, and do winners still show none when the pseudo-trials are drawn again?",base+[CUT],assumed=True)
o('fig3-no-group-difference',N,"One of the 80 bins passes the low cut, the opponent's response at 4 to 4.25 s, with a Bayes factor of 5.47 (winners minus losers 2.56 points, 95% interval 0.79 to 4.32, d = 0.53). The other 79 are below 1 and 76 below 1/3, so that most bins favour no difference does hold. The code's order with seed 1 gives 1.58 as the largest, with 78 bins below 1 as in the figure, and is reproduced. Over the five seeds the largest is 5.47, 0.94, 11.1, 0.23 and 1.74 (not reproduced, reproduced, not reproduced, reproduced, reproduced). Of seeds 1 to 100, 83 reproduce the claim. Averaging accuracies over the 100 draws gives 2.06, also reproduced. The outcome rests on one bin near the cut and is not evidence of a strong group difference. Variants with no null interval and with independent groups have largest values of 6.95 and 1.75.",base,seed_sensitive=True)
def f(kind,st,**k): return {'kind':kind,'statement':fold(st),**k}
cell=lambda t,s:{'severity':s,'notebook':NB,'output':'finding-'+t}
F=[
f('metadata_error',"The players are numbered the other way round in the EEG than in the other files. In every BDF file the channels labelled 1-A1 to 1-B32 belong to player 2 of events.tsv and participants.tsv, and 2-A1 to 2-B32 to player 1. Nothing in the dataset says so; only a comment in the paper's analysis code on OSF does. Taken by number, a player's response cannot be decoded from the EEG in the Response phase (33.52%, largest Bayes factor 0.0012); taken the other way it can (36.28%, 1.2 million). Of 51 channels listed as noisy, 14 stand out in the EEG with the other number and none in the EEG with the same number. The evidence is for the group and for the nine pairs with a visibly noisy channel, not for each pair separately.",**cell('player-numbers','critical')),
f('metadata_insufficient',"The dataset has no channels.tsv or electrodes.tsv. The BDF files name channels by socket (1-A1), while participants.tsv names the noisy ones by 10-20 site (T8), and nothing maps one to the other. The sidecar gives 64 EEG channels, where the files hold 128 EEG channels and more, 129 to 285 in all. The standard BioSemi 64 order is the mapping.",**cell('channel-names','minor')),
f('metadata_error',"The recording date of sub-22 is 15/10/2022 in participants.tsv and 05.10.22 in the header of its BDF file.",**cell('date','minor')),
f('metadata_error',"In 15 games a response is recorded with a response time of 100 s, which events.json defines as no response (sub-02, 04, 08, 18, 20, 22, 26, 27, 28 and 30).",**cell('rt-100','minor')),
f('metadata_insufficient',"The events give one row of 5 s per game and the trigger channel one value, at the Decision screen. Neither they, events.json nor the README says that the Response screen follows at 2 s and the Feedback screen at 4 s, which an analysis of either phase needs from the paper.",**cell('phases','minor')),
f('methods_unavailable',"The paper does not say which Bayes factor counts as information being present. The legend of Figure 2 says above 1, under which winners would encode the opponent's previous response, and the Results call 4 anecdotal and 8 evidence. Question for the authors. What is the cut? It decides fig2c-own-previous-decision and fig3d-opponent-previous-losers-only."),
f('methods_unavailable',"The Methods do not say how the 4 or 5 neighbours of the channel searchlight are chosen, and give no measure for the contribution of posterior channels. The code asks for a count of 4 that includes the centre, so its clusters are smaller than described. Question for the authors. Which clusters were used, and how were the maps compared?"),
f('code_mismatch',"The Methods re-reference to the common average before the noisy channels are repaired; the code repairs first. The printed Bayes factors come from the code's order. The Methods also do not mention that the first game of each block is left out. Question for the authors. Which order was intended? With seed 1 it decides three outcomes, fig2c-own-previous-response-anecdotal, fig3d-opponent-previous-losers-only and fig3-no-group-difference."),
f('other',"The Results rest on one random draw of pseudo-trials (seed 1 in the code), which the paper does not say. Over 100 draws the statements about one group change. Winners also show the opponent's previous response in the Decision phase in 90 (largest Bayes factor at least 4.5) and their own previous response in the Response phase in 29, where the paper finds neither; winners' own response in Feedback is found in 57.",about='paper'),
f('paper_inconsistency',"The Abstract says that losers uniquely represented information about prior trials, while the Results report that the direct comparison of winners and losers mostly favours no difference."),
]
rec={'schema_version':3,'id':'moerel-2025-01','datasets':[{'archive':'openneuro','id':'ds006761','version':'1.0.0','doi':'10.18112/openneuro.ds006761.v1.0.0','relation':'primary'}],
'paper':'doi:10.1093/scan/nsaf101','date':'2027-01-02','entry':'moerel-2025',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-21'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/53340420353'}},
'inputs':[{'what':"Electrode positions biosemi64.mat, which the paper's code uses to repair noisy channels (sha256 a2f17d458f32...).",'source':'https://doi.org/10.17605/OSF.IO/YJXKN (code/helper_files/biosemi64.mat, https://osf.io/download/xekwy/)'},
{'what':"The decoding output the authors stored for pair 1, both players, used only to check this implementation (sha256 checked in rps.py).",'source':'https://doi.org/10.17605/OSF.IO/YJXKN (example_data/derivatives, https://osf.io/download/2ur4d/ and https://osf.io/download/jycsx/)'}],
'outcomes':O,'findings':F}
class D(yaml.SafeDumper): pass
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s))
t=yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
open('attempts/moerel-2025-01.yaml','w').write(t)
assert ': ' not in ' '.join([x['notes'] for x in O]+[x['statement'] for x in F]) and '—' not in t and ' rather' not in t
import collections; print(collections.Counter(x['outcome'] for x in O),len(O))
E
echo
```

```
Sat Jan  2 19:26:58 UTC 2027
Installed kernelspec registry-moerel-2025 in executed/moerel-2025/.venv/share/jupyter/kernels/registry-moerel-2025
0 error(s)
pass  reproduce_moerel_2025.ipynb  (867 s)
Sat Jan  2 19:41:47 UTC 2027
total 2664
drwxr-xr-x 3 runner runner    4096 Jan  2 19:41 .
drwxr-xr-x 3 runner runner    4096 Jan  2 19:27 ..
-rw-r--r-- 1 runner runner     316 Jan  2 19:41 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  2 19:27 .venv
-rw-r--r-- 1 runner runner 2706601 Jan  2 19:41 reproduce_moerel_2025.ipynb
-rw-r--r-- 1 runner runner     170 Jan  2 19:41 result.json
```

```
(Bash completed with no output)
```

**Agent**

The real run passed in 14.5 minutes. I'll compare its output with the debug run line by line, write the record, and extract the plots from the executed copy to look at.

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/rec.py; python - <<'E'
import json,base64,os,re,glob
T=os.environ['TMPDIR']; nb=json.load(open('executed/moerel-2025/reproduce_moerel_2025.ipynb'))
os.makedirs(T+'/fx',exist_ok=True); txt=[]; n=0
for i,c in enumerate(nb['cells']):
    for o in c.get('outputs',[]):
        if o['output_type']=='stream': txt+=''.join(o['text']).split('\n'); 
        if o['output_type']=='stream' and o['name']=='stderr': print('STDERR',i,''.join(o['text'])[:400])
        if 'image/png' in o.get('data',{}):
            n+=1; open(f"{T}/fx/{i:03d}_{(c['metadata'].get('tags') or ['x'])[0].replace(':','_')}.png",'wb').write(base64.b64decode(o['data']['image/png']))
dev=open(T+'/dev.log').read().split('\n'); d=set(x.rstrip() for x in dev); e=set(x.rstrip() for x in txt)
print('images',n,'\nonly in run:'); print('\n'.join(x[:300] for x in txt if x.rstrip() not in d)); print('only in dev:'); print('\n'.join(x[:300] for x in dev if x.rstrip() not in e and not x.startswith(('=====','['))))
for c in nb['cells']:
    if c['cell_type']=='markdown' and 'TODO' in ''.join(c['source']): print('TODO!')
E
python tools/entry.py check entries/moerel-2025; $TMPDIR/v/bin/python - <<'E'
from PIL import Image
import glob,os
os.chdir(os.environ['TMPDIR']); f=sorted(glob.glob('fx/*.png'))
def sheet(fs,out,cols,w):
    ims=[Image.open(x).convert('RGB') for x in fs]; ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]; rows=[ims[k:k+cols] for k in range(0,len(ims),cols)]
    S=Image.new('RGB',(w*cols,sum(max(i.height for i in r) for r in rows)),'white'); y=0
    for r in rows:
        for k,i in enumerate(r): S.paste(i,(k*w,y))
        y+=max(i.height for i in r)
    S.save(out)
wide=[x for x in f if Image.open(x).width>1250]; rest=[x for x in f if x not in wide]; print(len(wide),len(rest))
sheet(rest,'e1.png',2,800); sheet(wide[:6],'e2.png',1,1150); sheet(wide[6:],'e3.png',1,1150)
E
```

```
Counter({'reproduced': 17, 'partially_reproduced': 2, 'not_reproduced': 1}) 20
images 22 
only in run:
sub-01 65 s; sub-02 65 s; sub-03 65 s; sub-04 65 s; 
sub-05 106 s; 
sub-06 113 s; 
sub-07 116 s; 
sub-08 120 s; 
sub-09 157 s; 
sub-11 220 s; sub-12 220 s; sub-13 220 s; sub-14 220 s; sub-15 220 s; 
sub-16 303 s; sub-17 303 s; sub-18 303 s; sub-19 303 s; sub-20 303 s; 
sub-21 313 s; 
sub-22 313 s; 
sub-25 350 s; 
sub-26 352 s; 
sub-27 360 s; 
sub-28 361 s; 
sub-29 399 s; 
sub-30 400 s; 
sub-31 408 s; 
[... 48 more lines not kept]
```

**Agent**

The only differences are rounding-level flips of single predictions between numpy builds. No number I quote changed, and neither did any outcome. Now I'll look at the executed plots.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e1.png"
}
```

Result: no output.

## Prompt

[Image: original 1600x2404, displayed at 1331x2000. Multiply coordinates by 1.20 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  python tools/entry.py handover entries/moerel-2025; ls executed/moerel-2025/handover; git status --short | head; python tools/claims_check.py --help 2>&1 | head -5; grep -c "—" entries/moerel-2025/* attempts/moerel-2025-01.yaml; grep -n -w "rather" entries/moerel-2025/{README.md,rps.py,reproduce_moerel_2025.ipynb} attempts/moerel-2025-01.yaml; date -u
```

```
wrote executed/moerel-2025/handover
moerel-2025.yaml
reproduce_moerel_2025.ipynb
rps.py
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
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
entries/moerel-2025/README.md:0
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/the nine pairs with a visibly/the seven pairs with a visibly/' $TMPDIR/rec.py && python3 $TMPDIR/rec.py; grep -c "seven pairs" $TMPDIR/rec.py; rm -rf entries/moerel-2025/__pycache__; python tools/entry.py check entries/moerel-2025; python tools/entry.py run entries/moerel-2025 2>&1 | tail -3; python tools/entry.py handover entries/moerel-2025; git status --short entries attempts claims questions; date -u
```

```
Counter({'reproduced': 17, 'partially_reproduced': 2, 'not_reproduced': 1}) 20
1
0 error(s)
pass  reproduce_moerel_2025.ipynb  (867 s, reused)
reused the executed copies of 2027-01-02 19:41 UTC: nothing the run reads has changed since (hash 375480d206cd). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/moerel-2025/handover
?? attempts/moerel-2025-01.yaml
?? entries/moerel-2025/
Sat Jan  2 19:44:20 UTC 2027
```

**Agent**

All 20 claims were tested: 17 reproduced, 2 partially reproduced, 1 not reproduced, none blocked. The entry passes its checks and ran from a clean environment in 14.5 minutes. The handover package is built, and nothing is committed.

With the order of steps and random seed in the paper's code, the dataset gives 10 of the 11 printed Bayes factors (BF) after rounding. The exception is 16,098 against a printed 16,028. It also repeats all 160 decoding accuracies the authors stored for pair 1. The main results follow the order in the Methods, as the claims file requires, and that order differs from the code's.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| fig1c-winner-loser-close | reproduced | medians 35.07 / 31.72 / 33.48% |
| fig1d-rock-most-played | reproduced | 32 / 21 / 9 of 62 participants |
| fig1d-response-bias-spread | reproduced | medians 35.65 / 33.61 / 30.74% |
| fig1d-scissors-under-selected | reproduced | most played by 9, least played by 27 |
| fig1e-bias-to-change | reproduced | 75.5 / 72.7 / 72.9% |
| fig1f-markov-above-chance | reproduced | 35.5% (5 games), 39.6% (100 games) |
| fig2a-own-response-decision | reproduced | BF 64.5 (paper 57) |
| fig2a-own-response-response | reproduced | BF 1.23 million (paper 729,735) |
| fig2a-own-response-feedback | reproduced | BF 17,494 (paper 16,028) |
| fig2b-opponent-response-absent-before-feedback | reproduced | largest BF 0.0009 |
| fig2b-opponent-response-feedback | reproduced | BF 95,107 (paper 87,847) |
| fig2c-own-previous-decision | reproduced, assumed | BF 7.44 (paper 8) |
| fig2c-own-previous-response-anecdotal | **partially reproduced** | BF 9.53 (paper 4), so stronger than "anecdotal" |
| fig2d-opponent-previous-decision | reproduced | BF 38,644 (paper 16,659) |
| fig2-topographies | reproduced, assumed | small effect; 95% intervals include zero |
| fig3a-own-response-both-groups | reproduced, seed sensitive | 57 of 100 seeds reproduce it |
| fig3b-opponent-response-feedback-only | reproduced | 99 of 100 seeds |
| fig3c-own-previous-losers-only | reproduced, seed sensitive | 70 of 100 seeds |
| fig3d-opponent-previous-losers-only | **partially reproduced**, assumed | winners also reach BF 6.59 |
| fig3-no-group-difference | **not reproduced**, seed sensitive | one of 80 bins at BF 5.47; 83 of 100 seeds reproduce it |

All three claims that are not fully reproduced are reproduced with the code's order and seed 1.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Critical:** the players are numbered the other way round in the EEG. Channels labelled "1-" belong to player 2 of the events file, and "2-" to player 1. Only a comment in the paper's code says so. The evidence is for the group and for seven pairs with visibly noisy channels, not for every pair.
- **Minor:**
  - There is no channel or electrode file.
  - The sub-22 recording date disagrees with its BDF header.
  - 15 games have a response recorded with the "no response" time of 100 s.
  - The Response and Feedback screens are not described.

**Paper finding:** statements about winners or losers alone depend on the random draw of pseudo-trials. Winners also show the opponent's previous response in 90 of 100 draws.

**Assumptions**
- A Bayes factor of 4.5 or more counts as evidence. This is the claims file's low cut.
- The scalp maps are compared by posterior minus other channels.

**Questions for the paper's authors**
- Which Bayes factor counts as evidence?
- Which order of re-referencing and channel repair was intended?
- How were the searchlight neighbours chosen, and how were the maps compared?
- Do winners still show no encoding of previous responses when the pseudo-trials are redrawn?

I asked a reader no questions.

## 3. Points where the protocol was unclear

1. **Seeds.** The protocol computes a seed from the claim's name, but the claims file names seed 1, the code's own. I used seed 1 as the main seed, plus four offsets, and showed the protocol's seed and seeds 1 to 100 as variants.
2. **Outcome under an unlucky seed.** The outcome must follow the main seed even when most seeds disagree, as in fig3-no-group-difference. I kept the rule, set the seed-sensitive flag and gave the counts.
3. **Methods against code.** The Methods' order is the main result even where the printed numbers clearly come from the code's order. I followed the rule and reported both.
4. **Authors' files as inputs.** The protocol does not say whether their stored output may be used to check an implementation. I used it for that only, and listed it under `inputs` with the electrode positions their code loads.
5. **File ids in the notebook header.** With 62 recordings and event files this is unwieldy, so the first check cell prints them.
6. **Finding cells that load "only what they need".** The player-number finding needs all the EEG, so its cell uses the recordings already loaded.

## 4. Runtime and failures

- The notebook streams from 84 GB of recordings in about 7.5 minutes, and the decoding takes most of the rest.
- No recording failed, and no game was lost in loading.
- My cached debug run and the final run differ by a few single predictions from rounding. No quoted number or outcome changed.

## End of run

49 turns, 48 minutes, $5.29 at API prices, result: success.
