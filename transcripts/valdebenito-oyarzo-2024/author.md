# valdebenito-oyarzo-2024 · author · run 53209763642

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs docs/archives entries attempts claims paper tools; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/valdebenito-oyarzo-2024.yaml; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (97KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98192805-ae69-43c5-b577-6c1c97ed8ab7/tool-results/bqa6y2z2n.txt

Preview (first 2KB):
Fri Jan  1 22:52:55 UTC 2027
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
[... 97 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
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
 "file_path": "claims/valdebenito-oyarzo-2024.yaml"
}
```

```
1	# Claims for Valdebenito-Oyarzo et al. (2024) PLOS Biology, "The parietal cortex has a causal role
2	# in ambiguity computations in humans", doi:10.1371/journal.pbio.3002452.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record as served by PubMed Central (PMC10824459, JATS flattened),
8	# main text, Methods and legends; S1 Table (fMRI behavioural models), S2 Table (fMRI clusters),
9	# S3 Table (TMS behavioural models); the two peer review response files (s007, s008). The flattened
10	# text drops Eqs 4, 6, 8 and 10 to 19; they were read from the publisher's XML of the same article.
11	# Figures 2, 5 and 6 were viewed on the publisher's site for signs, windows and printed p values.
12	# S1 to S3 Figs were read from their legends only.
13	#
14	# Code read: OSF zd3g7, component yptue "Scripts for Behavior" (files dated 2023-04-04):
15	# fmri_paper_V2_OSF.R, plots_.R, HDIofMCMC.r and the JAGS models Modelo_logic_bayesiano.txt,
16	# Modelo_cognitivo_bayesiano_tau_null / _tau_ih_bi / _tau_ih_bi_bias_l / _tau_ih_bi_bias_rew.txt.
17	# It covers the behaviour of the fMRI sample only and predates the revision: it has no script for
18	# the prediction error model, the discount model, the simulations, the replication sample, the TMS
19	# behaviour, the fMRI or the EEG. The workspace file (model_fMRI_23082022.RData) and the raw data
20	# components were not opened. The paper also names github.com/neurocics; that account holds the
[... 1544 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "claims/valdebenito-oyarzo-2024.yaml",
 "offset": 1564
}
```

```
1564	    ci:
1565	      level: 0.95
1566	      low: 0.01
1567	      high: 0.72
1568	  expected:
1569	  - quantity: PPC TMS effect on tau_i
1570	    value: 0.62
1571	    tolerance: 0.605
1572	  - quantity: IPS TMS effect on tau_i
1573	    value: 0.33
1574	    tolerance: 0.355
1575	  criterion: 'Trials are the last 20 of each 40-trial run of one TMS site (Results, Parietal inhibition
1576	    increased the assignment of ambiguous probability; the response to reviewer 1, A.1.2, gives 20
1577	    ambiguity and 20 no-ambiguity trials per participant and site). Parietal pools IPS and PPC against
1578	    the vertex. One tau_i model with separate PPC and IPS terms on tau_i against the vertex (response
1579	    to reviewer 2, A.2.1). Hierarchical prospect theory model of Eqs 1 to 18: v(x) = x^alpha, the
1580	    weighting function of Eq 6 with gamma, a logistic choice rule with beta_0 and beta_1, participant
1581	    parameters normal (tau_i, gamma and alpha positive), group means uniform(0.01, 100) for alpha,
1582	    tau_i and gamma and normal(0, 100) for Wr and beta, group SDs uniform(0.001, 100). Rewards are
1583	    on the 0 to 1 scale with the right option 1 minus the left, and the visible probability is the
[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la paper papers papers/datasets/valdeb* entries/fouke-2025 questions | head -60; cat papers/datasets/valdeb*; cat README.md | head -150; free -g; nproc; which jags R Rscript
```

```
Exit code 1
Fri Jan  1 22:53:04 UTC 2027
-rw-r--r-- 1 runner runner 267 Jan  1 22:31 papers/datasets/valdebenito-oyarzo-2024.yaml

entries/fouke-2025:
total 156
drwxr-xr-x   2 runner runner  4096 Jan  1 22:31 .
drwxr-xr-x 800 runner runner 32768 Jan  1 22:31 ..
-rw-r--r--   1 runner runner  2144 Jan  1 22:31 README.md
-rw-r--r--   1 runner runner   907 Jan  1 22:31 entry.yaml
-rw-r--r--   1 runner runner 16218 Jan  1 22:31 omr.py
-rw-r--r--   1 runner runner 79403 Jan  1 22:31 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Jan  1 22:31 requirements.in
-rw-r--r--   1 runner runner  5989 Jan  1 22:31 requirements.lock.txt

paper:
total 3636
drwxr-xr-x  2 runner runner    4096 Jan  1 22:52 .
drwxr-xr-x 20 runner runner    4096 Jan  1 22:53 ..
-rw-r--r--  1 runner runner   48968 Jan  1 22:52 10.1371-journal.pbio.3002452.supp-pbio.3002452.s004.pdf
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json,os,collections
q='{ snapshot(datasetId: "ds004917", tag: "1.0.1") { created description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds004917"){snapshots{tag created}} }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=120).json()
s=r['data']['snapshot'];print(s['description'],s['created'],r['data']['dataset'],r.get('errors'))
json.dump(s['files'],open(os.environ['TMPDIR']+'/files.json','w'))
f=[x for x in s['files'] if not x['directory']]
print(len(f),sum(x['size'] for x in f)/1e9)
c=collections.Counter()
import re
for x in f:c[re.sub(r'sub-[^/_]+','sub-X',x['filename'])]+=1
for k,v in sorted(c.items()):print(v,k)
print(f[0],[x for x in f if 'bold.nii' in x['filename']][:1])
E
python3 -I $TMPDIR/ls.py || pip list | head -50
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,os,collections
ModuleNotFoundError: No module named 'requests'
Package                   Version
------------------------- ---------
attrs                     26.2.0
fastjsonschema            2.22.3
jsonschema                4.26.0
jsonschema-specifications 2025.9.1
jupyter_core              5.9.1
nbformat                  5.11.1
pip                       26.3.1
platformdirs              4.16.0
PyYAML                    6.0.5
referencing               0.37.0
rpds-py                   2026.12.2
traitlets                 5.16.1
uv                        0.14.0
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/env && cd $TMPDIR && uv venv -q --python 3.12 env/v && uv pip install -q --python env/v/bin/python requests pandas fsspec aiohttp nibabel mne matplotlib scipy numba jax numpyro nilearn statsmodels arviz nbformat pyyaml jsonschema 2>&1 | tail -5; env/v/bin/python ls.py; pip download pyjags --no-deps --no-binary none -d pj 2>&1 | tail -3; pip index versions pyjags | head -3
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3002452.txt",
 "allow_large": true
}
```

```
{'Name': 'Probability Decision-making Task with ambiguity', 'ReferencesAndLinks': ['GitHub repository: https://github.com/neurocics/LAN_current', 'OSF repository: https://osf.io/zd3g7/', 'Valdebenito-Oyarzo et al. (2024) Plos Biology:  https://doi:10.1371/journal.pbio.3002452'], 'HowToAcknowledge': 'If using this dataset, please cite the following papers: Valdebenito-Oyarzo et al. (2024) Plos Biology, doi:10.1371/journal.pbio.3002452', 'DatasetDOI': 'doi:10.18112/openneuro.ds004917.v1.0.1'} 2024-05-23T13:40:26.000Z {'snapshots': [{'tag': '1.0.0', 'created': '2024-01-04T23:25:53.000Z'}, {'tag': '1.0.1', 'created': '2024-05-23T13:40:26.000Z'}]} None
876 40.213447491
1 .datalad/config
1 .gitattributes
1 CHANGES
1 README
1 dataset_description.json
1 participants.json
1 participants.tsv
52 sub-X/anat/sub-X_T1w.json
52 sub-X/anat/sub-X_T1w.nii.gz
52 sub-X/anat/sub-X_T2w.json
52 sub-X/anat/sub-X_T2w.nii.gz
45 sub-X/dwi/sub-X_dwi.bval
45 sub-X/dwi/sub-X_dwi.bvec
45 sub-X/dwi/sub-X_dwi.json
45 sub-X/dwi/sub-X_dwi.nii.gz
24 sub-X/eeg/sub-X_task-pdm_channels.tsv
22 sub-X/eeg/sub-X_task-pdm_coordsystem.json
24 sub-X/eeg/sub-X_task-pdm_eeg.eeg
[... 19 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > look.py <<'E'
import json,os,requests,pandas as pd,io
F={x['filename']:x for x in json.load(open(os.environ['TMPDIR']+'/files.json'))}
g=lambda n:requests.get(F[n]['urls'][0]).text
for n in ['README','CHANGES','dataset_description.json','participants.json','participants.tsv','task-pdm_events.json','sub-45/func/sub-45_task-pdm_bold.json']:print('=====',n);print(g(n))
t=g('sub-45/func/sub-45_task-pdm_events.tsv');print(t[:3500])
e=[n for n in F if n.endswith('eeg/'+n.split('/')[-1]) and n.endswith('events.tsv')]
print(e[0]);t=g(e[0]);print(t[:3500])
E
env/v/bin/python look.py
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml; python3 -c "
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:6]:print('-----',c['cell_type'],c['metadata']);print(''.join(c['source'])[:2500])"
```

**Agent calls Bash**

```bash
cd paper; which pdftotext; for i in 4 5 6; do pdftotext -layout *s00$i.pdf - 2>/dev/null || (uv pip install -q --python $TMPDIR/env/v/bin/python pypdf; $TMPDIR/env/v/bin/python -c "
import pypdf,glob
r=pypdf.PdfReader(glob.glob('*s00$i.pdf')[0])
for p in r.pages:print(p.extract_text(extraction_mode='layout'))"); done; cd ..; grep -n "def check\|BANNED\|banned\|em dash\|colon" tools/entry.py | head -40
```

```
===== README
Summary

This dataset forms part of a study supported by the Social Neuroscience and Neuromodulation Laboratory of Universidad del Desarrollo, Chile.
The full dataset is described in a submission to Scientific Data.

Abstract

In our daily lives, we frequently encounter decisions where the potential outcomes are unclear, leading to a state of heightened uncertainty. The complete or partial lack of knowledge regarding the probability of outcomes is called ambiguity and presents significant challenges for individuals. While recent studies have associated the level of ambiguity in decision-making with neural activity in the parietal cortex, the precise role of this brain region and its interactions with other brain regions during decision-making processes are not well known. Here, we present a comprehensive dataset detailing human decision-making under conditions of risk and ambiguity. This dataset includes data from 53 healthy volunteers aged between 18 and 31 years, consisting of structural magnetic resonance imaging (MRI: T1w, T2w, and DWI) and functional MRI (fMRI) acquired during task performance, as well as concurrent electrophysiological (EEG) recordings during inhibitory transcranial magnetic stimulation (TMS) applied over two parietal regions and the vertex. This dataset offers an opportunity to delve into the neurobiological mechanisms of decision-making in detail, highlighting the role of the parietal cortex.

Additional Usage Notes

- All code related to this dataset can be found on GitHub (https://github.com/neurocics/LAN_current) and and the additional data set of study are available in the free and open repository of OSF (https://osf.io/zd3g7/) (DOI: 10.17605/OSF.IO/ZD3G7). This includes sourcedata for the scanner tasks and also stimulus presentation scripts.



===== CHANGES
1.0.1 2024-05-23
  - - fix .json files 
1.0.0 2024-01-04
[... 443 more lines not kept]
```

```
<persisted-output>
Output too large (45.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98192805-ae69-43c5-b577-6c1c97ed8ab7/tool-results/b2kl21htg.txt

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

```
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98192805-ae69-43c5-b577-6c1c97ed8ab7/tool-results/bd9xozqse.txt

Preview (first 2KB):
Ignoring wrong pointing object 6 0 (offset 0)
Ignoring wrong pointing object 8 0 (offset 0)
Ignoring wrong pointing object 10 0 (offset 0)
Supplementary Table 1
fMRI behavioral Models

MODEL: Logit
               Lower95            Median         Upper95        Mean            SD             Mode           psrf
beta0                     -3,531         -3,074         -2,583         -3,074           0,244         -3,055          1,074
beta1 PV                   5,789          6,775          7,764          6,790           0,508          6,745          1,077
beta2 Rw                   0,819          1,282          1,785          1,289           0,248          1,269          1,014
beta3 PV*AM               -4,637         -3,929         -3,126         -3,908           0,399         -3,947          1,081
beta4 Rw*AM               -0,396         -0,168          0,074         -0,166           0,123         -0,167          1,018
beta5 AM                   1,445          1,855          2,231          1,844           0,204          1,900          1,080
deviance              1.408,430      1.437,135      1.470,610       1.437,823         15,727      1.437,550           1,009

[... 13 more lines not kept]
```

**Agent**

OpenNeuro's EEG events already look wrong: `response` repeats the reaction time, and there is no reward column. Next I'll check every events file, then the authors' OSF deposit.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ev.py <<'E'
import json,os,requests,pandas as pd,io,numpy as np
from concurrent.futures import ThreadPoolExecutor
F={x['filename']:x for x in json.load(open(os.environ['TMPDIR']+'/files.json'))}
E=sorted(n for n in F if n.endswith('events.tsv'))
def g(n): return pd.read_csv(io.StringIO(requests.get(F[n]['urls'][0]).text),sep='\t')
D=dict(zip(E,ThreadPoolExecutor(8).map(g,E)))
pd.to_pickle(D,'ev.pkl')
for n,d in D.items():
    t=d[d.value==10]; f=d[d.value.isin([30,31])]
    eq=(pd.to_numeric(t.response)==pd.to_numeric(t.rt)).mean()
    print(n.split('/')[-1][:6],n.split('/')[1],len(t),len(f),'resp',sorted(t.response.unique())[:4],'eq%.2f'%eq,'amb',(t.a>0).sum(),sorted(t.a.round(2).unique()),'pv.5',(t.pv==.5).sum(),'codes',dict(d.value.value_counts()),list(d.columns)[6:9] if 'eeg' in n else '', 'good0',(d.good==0).sum(), 'nan',t[['a','p','pv']].isna().sum().sum())
E
env/v/bin/python ev.py
cat > osf.py <<'E'
import requests
def ls(u,ind=0):
    while u:
        r=requests.get(u).json()
        if 'data' not in r: print(r);return
        for x in r['data']:
            a=x['attributes']
            if a['kind']=='folder':
                print(' '*ind+a['name']+'/')
                ls(x['relationships']['files']['links']['related']['href'],ind+2)
            else: print(' '*ind,a['name'],a['size'],a['date_modified'][:10],x['id'],x['links']['download'],a['extra']['hashes'].get('md5'),a['current_version'])
        u=r['links'].get('next')
for c in ['zd3g7','43ya7','yptue','68mtw','86r3g','r24wt','g2ea3']:
    r=requests.get(f'https://api.osf.io/v2/nodes/{c}/').json()
    print('=======',c,r.get('data',{}).get('attributes',{}).get('title'),r.get('errors'))
    if 'data' in r: ls(f'https://api.osf.io/v2/nodes/{c}/files/osfstorage/')
E
env/v/bin/python osf.py
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98192805-ae69-43c5-b577-6c1c97ed8ab7/tool-results/bd9xozqse.txt | sed -n 20,400p | cut -c1-170 | grep -v '^\s*$' | head -330
```

```
sub-01 func 40 40 resp [np.int64(1), np.int64(2)] eq0.00 amb 20 [np.float64(0.0), np.float64(0.4), np.float64(0.5), np.float64(0.6), np.float64(0.7), np.float64(0.8)] pv.5 1 codes {9: np.int64(40), 10: np.int64(40), 20: np.int64(40), 31: np.int64(22), 40: np.int64(20), 30: np.int64(18)}  good0 0 nan 0
sub-02 eeg 240 240 resp [np.float64(403.3), np.float64(436.3), np.float64(460.5), np.float64(499.8)] eq1.00 amb 120 [np.float64(0.0), np.float64(0.4), np.float64(0.5), np.float64(0.6), np.float64(0.7), np.float64(0.8)] pv.5 17 codes {80: np.int64(480), 10: np.int64(240), 20: np.int64(240), 31: np.int64(145), 40: np.int64(120), 30: np.int64(95)} ['TMSips', 'TMSppc', 'TMSvertex'] good0 0 nan 0
sub-03 func 40 40 resp [np.int64(1), np.int64(2)] eq0.00 amb 20 [np.float64(0.0), np.float64(0.4), np.float64(0.5), np.float64(0.6), np.float64(0.7), np.float64(0.8)] pv.5 0 codes {9: np.int64(40), 10: np.int64(40), 20: np.int64(40), 31: np.int64(24), 40: np.int64(20), 30: np.int64(16)}  good0 0 nan 0
sub-04 eeg 240 240 resp [np.float64(452.6), np.float64(465.1), np.float64(465.6), np.float64(499.7)] eq1.00 amb 120 [np.float64(0.0), np.float64(0.4), np.float64(0.5), np.float64(0.6), np.float64(0.7), np.float64(0.8)] pv.5 12 codes {80: np.int64(480), 10: np.int64(240), 20: np.int64(240), 31: np.int64(128), 40: np.int64(120), 30: np.int64(112)} ['TMSips', 'TMSppc', 'TMSvertex'] good0 0 nan 0
sub-05 eeg 240 240 resp [np.float64(547.6), np.float64(589.6), np.float64(639.0), np.float64(640.0)] eq1.00 amb 120 [np.float64(0.0), np.float64(0.4), np.float64(0.5), np.float64(0.6), np.float64(0.7), np.float64(0.8)] pv.5 11 codes {80: np.int64(480), 10: np.int64(240), 20: np.int64(240), 31: np.int64(129), 40: np.int64(120), 30: np.int64(111)} ['TMSips', 'TMSppc', 'TMSvertex'] good0 0 nan 0
sub-05 func 40 40 resp [np.int64(1), np.int64(2)] eq0.00 amb 20 [np.float64(0.0), np.float64(0.4), np.float64(0.5), np.float64(0.6), np.float64(0.7), np.float64(0.8)] pv.5 3 codes {9: np.int64(40), 10: np.in
[... 74 more lines not kept]
```

```
gamma                      1,802          2,522          3,374          2,549           0,408          2,485          1,006
beta_0                    -0,043          0,088          0,215          0,086           0,068          0,085          1,003
beat_1                     6,454         10,426         15,155         10,652           2,231        10,014           1,019
deviance              1.599,340      1.626,300      1.657,740       1.626,962         14,966      1.625,050           1,004
MODEL: tau_i
               Lower95            Median         Upper95        Mean            SD             Mode           psrf
tau_i                      1,250          1,819          2,478          1,848           0,322          1,794          1,002
alpha                      0,699          1,115          1,678          1,133           0,252          1,089          1,002
gamma                      2,552          3,890          5,475          3,900           0,729          3,923          1,010
beta_0                     0,012          0,150          0,282          0,148           0,068          0,145          1,006
beta_1                   11,750          22,486         42,344         24,469           8,264        20,948           1,011
deviance              1.330,300      1.363,900      1.396,900       1.364,200         17,092      1.363,400           1,001
MODEL: tau_i + tau_b
               Lower95            Median         Upper95        Mean            SD             Mode           psrf
tau_b                      0,468          0,507          0,547          0,507           0,021          0,507          1,001
tau_i                      0,989          1,451          1,971          1,474           0,259          1,403          1,002
alpha                      0,608          1,097          1,791          1,151           0,313          1,015          1,010
gamma                      2,113          3,661          5,552          3,765           0,883          3,475          1,007

[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p osf; for i in qut7d kytws vmycg mb9d2 k7w6c 2fkx8 rbphy; do curl -sL https://osf.io/download/$i/ -o osf/$i; done; cat osf/qut7d; for i in vmycg mb9d2 k7w6c 2fkx8 rbphy; do echo "=== $i"; cat osf/$i; done
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > v.py <<'E'
import json,os,requests,re,collections
F={x['filename']:x for x in json.load(open(os.environ['TMPDIR']+'/files.json'))}
for s in ['53','44','42','02','39']:
    for e in ['vhdr','vmrk']:
        t=requests.get(F[f'sub-{s}/eeg/sub-{s}_task-pdm_eeg.{e}']['urls'][0]).text
        if e=='vhdr' : print(s,t[:1500] if s in('53','42') else t[:300])
        else:
            c=collections.Counter(','.join(l.split('=')[1].split(',')[:2]) for l in t.splitlines() if l.startswith('Mk'))
            print(s,c);print('\n'.join(t.splitlines()[:30]))
E
env/v/bin/python v.py; uv pip install -q --python env/v/bin/python rdata 2>&1|tail -1; curl -sL https://osf.io/download/vmz4r/ | wc -c
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

EEG choices are missing for 23 of 24 participants, in both the events and marker files. Now I'll see whether the OSF workspace supplies the fMRI rewards, and check the clock.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; curl -sL https://osf.io/download/vmz4r/ -o osf/m.RData; md5sum osf/m.RData; head -c 6 osf/m.RData | xxd; cat > rd.py <<'E'
import gzip,bz2,lzma,struct,sys,time,numpy as np,os
t0=time.time()
raw=open('osf/m.RData','rb').read()
b=gzip.decompress(raw) if raw[:2]==b'\x1f\x8b' else bz2.decompress(raw) if raw[:3]==b'BZh' else lzma.decompress(raw)
print(len(b)/1e6,b[:20],time.time()-t0)
open('osf/m.bin','wb').write(b)
import re
for k in [b'pv_new',b'pv2_mayor',b'a_bin',b'MayorP',b'DATA',b'o_eq']:
    print(k,[m.start() for m in re.finditer(re.escape(k),b)][:10])
i=b.find(b'pv_new'); print(b[i-400:i+200])
E
env/v/bin/python rd.py; date -u
```

**Agent calls Bash**

```bash
sed -n 1,60p entries/fouke-2025/omr.py; sed -n '/^def check/,/^def /p' tools/entry.py | head -220; sed -n 1,140p attempts/fouke-2025-01.yaml
```

Result: the fetched text is not kept.

```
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
  whose mean speed exceeds 100 mm/s; measures from 3 s to 35 s after the first tracked frame;
  10 pixels per mm (the code divides pixels per second by 10 to give mm/s); per fish the median
  over trials. The 3 s stationary phase and the 32 s of motion are in the Methods.
- The names of the stimulus codes combine the protocol file sevenrep_twentyonestim.hdf of the
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > rd2.py <<'E'
import rdata,time,pickle,numpy as np,pandas as pd,sys
sys.setrecursionlimit(100000)
t=time.time()
p=rdata.parser.parse_file('osf/m.RData')
print('parsed',time.time()-t)
# walk the top-level pairlist
o=p.object; names=[];objs={}
T=rdata.parser.RObjectType
while o is not None and o.info.type==T.LIST:
    n=o.tag.referenced_object.value.value if o.tag.referenced_object is not None else o.tag.value.value
    n=n.decode() if isinstance(n,bytes) else n
    objs[n]=o.value[0]; o=o.value[1]
for n,v in objs.items():
    try: L=len(v.value)
    except Exception: L=None
    print(n,v.info.type.name,L)
def attrs(v):
    d={};a=v.attributes
    while a is not None and a.info.type==T.LIST:
        tg=a.tag.referenced_object if a.tag.referenced_object is not None else a.tag
        d[tg.value.value.decode()]=a.value[0];a=a.value[1]
    return d
D=objs['DATA'];A=attrs(D);cn=[c.value.decode() for c in A['names'].value];print(cn)
df={}
for c,v in zip(cn,D.value):
    try: df[c]=np.asarray(v.value) if v.info.type!=T.STR else [s.value.decode() if s.value else None for s in v.value]
    except Exception as e: print(c,e)
df=pd.DataFrame(df);print(df.shape);print(df.head(12).to_string());print(df.describe().T.to_string())
df.to_pickle('osfdata.pkl')
E
env/v/bin/python rd2.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/rd2.py", line 4, in <module>
    p=rdata.parser.parse_file('osf/m.RData')
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/rdata/parser/_parser.py", line 1146, in parse_file
    return parse_data(
           ^^^^^^^^^^^
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/rdata/parser/_parser.py", line 1287, in parse_data
    return parse_function(
           ^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/rdata/parser/_parser.py", line 1287, in parse_data
    return parse_function(
           ^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/rdata/parser/_parser.py", line 1328, in parse_rdata_binary
    r_data = parser.parse_all()
             ^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/rdata/parser/_parser.py", line 655, in parse_all
    obj = self.parse_R_object()
          ^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/rdata/parser/_parser.py", line 837, in parse_R_object
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > rd3.py <<'E'
import struct,numpy as np,pandas as pd
b=open('osf/m.bin','rb').read()
import re
i=b.find(b'DATA',62931335-4)
print(b[i-12:i+40])
pos=i+4
def I():
    global pos
    v=struct.unpack('>i',b[pos:pos+4])[0];pos+=4;return v
def item():
    global pos
    f=I();t=f&255
    hasattr_=f&0x200;hastag=f&0x400
    if t==254: return None
    if t==255: return ('ref',f>>8 or I())
    if t==1: return ('sym',item())
    if t==9:
        n=I()
        if n==-1:return None
        s=b[pos:pos+n].decode('latin1');pos+=n;return s
    if t==2:
        at=item() if hasattr_ else None
        out=[]
        tag=item() if hastag else None
        car=item();cdr=item()
        return [(tag,car)]+(cdr or [])
    if t in(10,13):
        n=I();v=np.frombuffer(b,'>i4',n,pos).astype(int);pos+=4*n
    elif t==14:
        n=I();v=np.frombuffer(b,'>f8',n,pos).astype(float);pos+=8*n
    elif t in(16,19):
        n=I();v=[item() for _ in range(n)]
    else: raise ValueError(t)
    if hasattr_: return ('attr',v,item())
    return v
d=item()
names=[v for k,v in d[2] if isinstance(v,list) and len(v)==len(d[1])][0]
print([(k,type(v)) for k,v in d[2]],names)
df=pd.DataFrame({n:(c[1] if isinstance(c,tuple) else c) for n,c in zip(names,d[1])})
print(df.shape);print(df.head(8).to_string());print(df.describe().T.to_string())
df.to_pickle('osfdata.pkl')
E
env/v/bin/python rd3.py
```

```
Exit code 1
b'\x00\x00\x00\x01\x00\x04\x00\t\x00\x00\x00\x04DATA\x00\x00\x04\x02\x00\x00\x97\xff\x00\x00\x00\x01\x00\x04\x00\t\x00\x00\x00\x08binomial\x00\x00\x00\xfe\x00\x00\x04\x02'
Traceback (most recent call last):
  File "/tmp/claude-1001/rd3.py", line 37, in <module>
    names=[v for k,v in d[2] if isinstance(v,list) and len(v)==len(d[1])][0]
                        ~^^^
IndexError: list index out of range
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > rd4.py <<'E'
import re
b=open('osf/m.bin','rb').read()
for m in re.finditer(rb'pv2_mayor|"Rw"|"RW"|MayorP|ronda|\x00\x00\x00\x01o\x00',b):
    s=b[max(0,m.start()-60):m.end()+60]
    print(m.start(),m.group(),re.sub(rb'[^\x20-\x7e]+',b'.',s))
E
env/v/bin/python rd4.py | head -80
```

```
7363003 b'"Rw"' b', 38, 38, 38, 38, 38, 38, 38, 38, 38, 38, 38)."Nsubj" <- 38."Rw" <- c(0.5, 0.1, 0.5, 0.7, 0.6, 0.9, 0.1, 0.9, 0.6, 0.9, 0.5,'
7393103 b'pv2_mayor' b' 0, 0, 0.5, 0.6, 0.6, 0.8, 0, 0, 0, 0, 0.4, 0.4, 0.5, 0.8)."pv2_mayor" <- c(0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1,'
7617701 b'pv2_mayor' b'cia la opcion con probabilidad visible mayor .#tau_m[i] <- (pv2_mayor[i])*(1-tau_b[idSub[i]])+ (1-pv2_mayor[i])*(tau_b[idSub[i]])'
7617739 b'pv2_mayor' b' mayor .#tau_m[i] <- (pv2_mayor[i])*(1-tau_b[idSub[i]])+ (1-pv2_mayor[i])*(tau_b[idSub[i]]).p[i] <- 1 /(1 + exp(-(t0[idSub[i]]  +'
7629248 b'"Rw"' b', 38, 38, 38, 38, 38, 38, 38, 38, 38, 38, 38)."Nsubj" <- 38."Rw" <- c(0.5, 0.1, 0.5, 0.7, 0.6, 0.9, 0.1, 0.9, 0.6, 0.9, 0.5,'
7659348 b'pv2_mayor' b' 0, 0, 0.5, 0.6, 0.6, 0.8, 0, 0, 0, 0, 0.4, 0.4, 0.5, 0.8)."pv2_mayor" <- c(0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1,'
7876465 b'"Rw"' b', 38, 38, 38, 38, 38, 38, 38, 38, 38, 38, 38)."Nsubj" <- 38."Rw" <- c(0.5, 0.1, 0.5, 0.7, 0.6, 0.9, 0.1, 0.9, 0.6, 0.9, 0.5,'
7906565 b'pv2_mayor' b' 0, 0, 0.5, 0.6, 0.6, 0.8, 0, 0, 0, 0, 0.4, 0.4, 0.5, 0.8)."pv2_mayor" <- c(0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1,'
8201432 b'pv2_mayor' b'acia la opcion con probabilidad visible mayor .tau_m[i] <- (pv2_mayor[i])*(1-tau_b[idSub[i]])+ (1-pv2_mayor[i])*(tau_b[idSub[i]])'
8201470 b'pv2_mayor' b'e mayor .tau_m[i] <- (pv2_mayor[i])*(1-tau_b[idSub[i]])+ (1-pv2_mayor[i])*(tau_b[idSub[i]]).p[i] <- 1 /(1 + exp(-(t0[idSub[i]]  +'
8212980 b'"Rw"' b', 38, 38, 38, 38, 38, 38, 38, 38, 38, 38, 38)."Nsubj" <- 38."Rw" <- c(0.5, 0.1, 0.5, 0.7, 0.6, 0.9, 0.1, 0.9, 0.6, 0.9, 0.5,'
8243080 b'pv2_mayor' b' 0, 0, 0.5, 0.6, 0.6, 0.8, 0, 0, 0, 0, 0.4, 0.4, 0.5, 0.8)."pv2_mayor" <- c(0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1,'
15738962 b'"Rw"' b', 38, 38, 38, 38, 38, 38, 38, 38, 38, 38, 38)."Nsubj" <- 38."Rw" <- c(0.5, 0.1, 0.5, 0.7, 0.6, 0.9, 0.1, 0.9, 0.6, 0.9, 0.5,'
15769062 b'pv2_mayor' b' 0, 0, 0.5, 0.6, 0.6, 0
[... 67 more lines not kept]
```

**Agent**

The workspace has the exact JAGS input, including each trial's left reward. Linking it to the BIDS participants comes next.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > link.py <<'E'
import re,numpy as np,pandas as pd,os
b=open('osf/m.bin','rb').read()
def block(start):
    out={}
    for k in ['y','idSub','Rw','PV','Am']:
        m=re.compile(rb'"%s" <- c\(([^)]*)\)'%k.encode()).search(b,start)
        out[k]=np.array([float(x) for x in m.group(1).replace(b'L',b'').split(b',')]);
    return out,m.start()
i=b.find(b'"y" <- c('); print(i)
# all distinct blocks
sigs={}
for m in re.finditer(rb'"y" <- c\(',b):
    j=b.find(b'"Nsubj"',m.start());k=b.find(b'"Rw"',m.start())
    if k-m.start()>60000: continue
    o,_=block(m.start()); sigs.setdefault(tuple(len(v) for v in o.values())+(o['y'].sum(),o['Rw'].sum(),o['PV'].sum()),[]).append(m.start())
print(sigs)
O=pd.DataFrame(block(next(iter(sigs.values()))[0])[0]);O.to_pickle('osf.pkl')
print(O.groupby('idSub').size().unique(),O.Rw.value_counts().sort_index().to_dict())
D=pd.read_pickle('ev.pkl')
res=[]
ev={n[4:6]:d for n,d in D.items() if 'func' in n}
for s,g in O.groupby('idSub'):
    pv=np.where(g.Am<1,g.PV/(1-g.Am),0).round(3);best=[]
    for n,d in ev.items():
        t=d[d.value==10]
        ok=(np.abs(t.a.values-g.Am.values)<1e-3)&(np.abs(t.pv.values-pv)<2e-3)
        best.append((ok.sum(),n,((t.response.values==1)==(g.y.values==1)).sum(),((t.response.values==2)==(g.y.values==1)).sum()))
    best.sort(reverse=True);res.append((int(s),)+best[0]+best[1][:2])
for r in res:print(r)
m={r[0]:r[2] for r in res}
# rewards relation
g=O;pv=g.PV/(1-g.Am)
print('sign mis-aligned',(np.sign(pv-.5)*np.sign(g.Rw-.5)>0).sum(),(g.Rw==.5).sum(),((abs(pv-.5)<1e-9)).sum(), np.corrcoef(pv,g.Rw))
na=g[g.Am==0];print(pd.crosstab(na.PV.round(2),na.Rw))
E
env/v/bin/python link.py
```

```
7352670
{(1520, 1520, 1520, 1520, 1520, np.float64(760.0), np.float64(808.3), np.float64(493.8284841642948)): [7352670, 7618915, 7866132, 8202647, 15728629, 24063364, 39425346, 54916450, 62524682, 71246224, 74108060, 74531609, 74832442, 75291026, 90749856, 98537545, 106145671, 106360807, 106745659, 124738263, 125098879, 132561487, 140199659], (1520, 1520, 1520, 1520, 1520, np.float64(760.0), np.float64(808.3), np.float64(493.8284841642949)): [24311190]}
[40] {0.1: 208, 0.2: 140, 0.3: 125, 0.4: 112, 0.5: 143, 0.6: 185, 0.7: 179, 0.8: 158, 0.9: 270}
(1, np.int64(40), '14', np.int64(40), np.int64(0), np.int64(6), '21')
(2, np.int64(40), '18', np.int64(40), np.int64(0), np.int64(5), '27')
(3, np.int64(40), '36', np.int64(40), np.int64(0), np.int64(6), '38')
(4, np.int64(40), '25', np.int64(40), np.int64(0), np.int64(4), '41')
(5, np.int64(40), '29', np.int64(40), np.int64(0), np.int64(6), '12')
(6, np.int64(40), '15', np.int64(40), np.int64(0), np.int64(5), '45')
(7, np.int64(40), '28', np.int64(40), np.int64(0), np.int64(4), '40')
(8, np.int64(40), '32', np.int64(40), np.int64(0), np.int64(6), '09')
(9, np.int64(40), '38', np.int64(40), np.int64(0), np.int64(6), '36')
(10, np.int64(40), '10', np.int64(40), np.int64(0), np.int64(7), '40')
(11, np.int64(40), '13', np.int64(40), np.int64(0), np.int64(5), '22')
(12, np.int64(40), '21', np.int64(40), np.int64(0), np.int64(7), '34')
(13, np.int64(40), '43', np.int64(40), np.int64(0), np.int64(4), '21')
(14, np.int64(40), '06', np.int64(40), np.int64(0), np.int64(5), '41')
(15, np.int64(40), '41', np.int64(40), np.int64(0), np.int64(8), '31')
(16, np.int64(40), '30', np.int64(40), np.int64(0), np.int64(7), '31')
(17, np.int64(40), '26', np.int64(40), np.int64(0), np.int64(6), '09')
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; cat > v100.py <<'E'
import requests,json,os
q='{ snapshot(datasetId: "ds004917", tag: "1.0.0") { files(recursive: true) { filename size id directory urls } } }'
A={x['filename']:x for x in requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()['data']['snapshot']['files'] if not x['directory']}
B={x['filename']:x for x in json.load(open('files.json')) if not x['directory']}
ch=[n for n in B if n in A and A[n]['id']!=B[n]['id']]
print(len(A),len(B),'only old',[n for n in A if n not in B][:20],'only new',[n for n in B if n not in A][:20]);print('changed',len(ch),ch[:60])
print('events changed',[n for n in ch if 'events' in n])
E
env/v/bin/python v100.py
uv pip install -q --python env/v/bin/python pyjags antspyx 2>&1|tail -2
cat > jt.py <<'E'
import pyjags,numpy as np,pandas as pd,time
O=pd.read_pickle('osf.pkl')
code=open('osf/k7w6c').read()
d=dict(y=O.y.astype(int).values,Ntotal=1520,idSub=O.idSub.astype(int).values,Nsubj=38,Rw=O.Rw.values,PV=O.PV.values,Am=O.Am.values)
t=time.time()
m=pyjags.Model(code,data=d,chains=1,adapt=100,init=[dict(**{'mu.tau_i':.5,'mu.alph':.51,'mu.gamma':.7,'mu.t0':.5,'mu.t1':5.,'.RNG.name':'base::Mersenne-Twister','.RNG.seed':1})],progress_bar=False)
print('compile+100',time.time()-t,pyjags.__version__);t=time.time()
m.sample(200,vars=[]);print('200 it',time.time()-t)
E
timeout 300 env/v/bin/python jt.py
env/v/bin/python -c "import ants;print(ants.__version__)"; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > hd.py <<'E'
import json,requests,nibabel as nib,fsspec,gzip,io
from concurrent.futures import ThreadPoolExecutor
F={x['filename']:x for x in json.load(open('files.json'))}
fs=sorted(n for n in F if n.endswith('bold.nii.gz'))
def h(n):
    u=F[n]['urls'][0]
    r=requests.get(u,headers={'Range':'bytes=0-200000'}).content
    import zlib
    raw=zlib.decompressobj(31).decompress(r)
    hd=nib.Nifti1Header.from_fileobj(io.BytesIO(raw[:352]))
    j=requests.get(F[n.replace('.nii.gz','.json')]['urls'][0]).text
    import re
    tr=re.search(r'RepetitionTime"\s*:\s*([\d.]+)',j).group(1)
    pe=re.search(r'PhaseEncodingDirection"\s*:\s*"([^"]+)',j)
    return n[:6],hd.get_data_shape(),hd.get_zooms(),tr,pe and pe.group(1),F[n]['size']//10**6, F.get(n.split('/')[0]+'/anat/'+n.split('/')[0]+'_T1w.nii.gz',{}).get('size',0)//10**6
for r in ThreadPoolExecutor(12).map(h,fs): print(*r)
E
env/v/bin/python hd.py
for u in https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz https://www.nitrc.org/frs/download.php/12096/Juelich.tgz "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz"  https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-HOCPAL_desc-th25_dseg.nii.gz; do curl -sIL -m 20 "$u" | grep -iE "^HTTP|length|version"; done
```

```
Fri Jan  1 22:56:14 UTC 2027
875 876 only old [] only new ['README']
changed 65 ['CHANGES', 'dataset_description.json', 'task-pdm_events.json', 'sub-53/eeg/sub-53_task-pdm_events.tsv', 'sub-52/eeg/sub-52_task-pdm_events.tsv', 'sub-51/eeg/sub-51_task-pdm_events.tsv', 'sub-50/eeg/sub-50_task-pdm_events.tsv', 'sub-49/eeg/sub-49_task-pdm_events.tsv', 'sub-48/eeg/sub-48_task-pdm_events.tsv', 'sub-47/eeg/sub-47_task-pdm_events.tsv', 'sub-46/eeg/sub-46_task-pdm_events.tsv', 'sub-45/func/sub-45_task-pdm_events.tsv', 'sub-44/func/sub-44_task-pdm_events.tsv', 'sub-44/eeg/sub-44_task-pdm_events.tsv', 'sub-43/func/sub-43_task-pdm_events.tsv', 'sub-42/eeg/sub-42_task-pdm_events.tsv', 'sub-41/func/sub-41_task-pdm_events.tsv', 'sub-40/func/sub-40_task-pdm_events.tsv', 'sub-39/eeg/sub-39_task-pdm_events.tsv', 'sub-38/func/sub-38_task-pdm_events.tsv', 'sub-37/func/sub-37_task-pdm_events.tsv', 'sub-37/eeg/sub-37_task-pdm_events.tsv', 'sub-36/func/sub-36_task-pdm_events.tsv', 'sub-36/eeg/sub-36_task-pdm_events.tsv', 'sub-35/func/sub-35_task-pdm_events.tsv', 'sub-34/func/sub-34_task-pdm_events.tsv', 'sub-33/func/sub-33_task-pdm_events.tsv', 'sub-32/func/sub-32_task-pdm_events.tsv', 'sub-31/func/sub-31_task-pdm_events.tsv', 'sub-30/func/sub-30_task-pdm_events.tsv', 'sub-30/eeg/sub-30_task-pdm_events.tsv', 'sub-29/func/sub-29_task-pdm_events.tsv', 'sub-28/func/sub-28_task-pdm_events.tsv', 'sub-27/func/sub-27_task-pdm_events.tsv', 'sub-26/func/sub-26_task-pdm_events.tsv', 'sub-25/func/sub-25_task-pdm_events.tsv', 'sub-24/func/sub-24_task-pdm_events.tsv', 'sub-24/eeg/sub-24_task-pdm_events.tsv', 'sub-23/func/sub-23_task-pdm_events.tsv', 'sub-23/eeg/sub-23_task-pdm_events.tsv', 'sub-22/func/sub-22_task-pdm_events.tsv', 'sub-21/func/sub-21_task-pdm_events.tsv', 'sub-21/eeg/sub-21_task-pdm_events.tsv', 'sub-20/func/sub-20_task-pdm_events.tsv', 'sub-19/eeg/sub-19_task-pdm_events.tsv', 'sub-18/func/sub-18_task-pdm_events.tsv', 'sub-17/eeg/sub-17_task-pdm_events.tsv', 'sub-16/func/sub-16_task-pd
[... 6 more lines not kept]
```

```
sub-01 (74, 74, 38, 216) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 51 11
sub-03 (74, 74, 38, 224) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 52 10
sub-05 (74, 74, 38, 217) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 53 11
sub-06 (74, 74, 38, 226) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 53 11
sub-08 (74, 74, 38, 213) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 49 10
sub-09 (74, 74, 38, 228) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 54 10
sub-10 (74, 74, 38, 221) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 54 11
sub-11 (74, 74, 38, 225) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 54 10
sub-12 (74, 74, 38, 220) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 52 9
sub-13 (74, 74, 38, 233) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 57 11
sub-14 (74, 74, 38, 258) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 62 11
sub-15 (74, 74, 38, 245) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 55 10
sub-16 (74, 74, 38, 220) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 53 11
sub-18 (74, 74, 38, 241) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 60 11
sub-20 (74, 74, 38, 224) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.02), np.float32(2.21)) 2.210 i- 53 10
sub-21 (74, 74, 38, 221) (np.float32(2.9729729), np.float32(2.9729729), np.float32(4.0200005), np.float32(2.21)) 2.210 i- 55 11
sub-22 (74, 74, 38, 219) (np
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > v100b.py <<'E'
import requests,pandas as pd,io,numpy as np
from concurrent.futures import ThreadPoolExecutor
q='{ snapshot(datasetId: "ds004917", tag: "1.0.0") { files(recursive: true) { filename size id directory urls } } }'
A={x['filename']:x for x in requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()['data']['snapshot']['files'] if not x['directory']}
D=pd.read_pickle('ev.pkl')
E=sorted(D)
g=lambda n:requests.get(A[n]['urls'][0]).text
T=dict(zip(E,ThreadPoolExecutor(12).map(g,E)))
print(T['sub-53/eeg/sub-53_task-pdm_events.tsv'][:900]);print(T['sub-45/func/sub-45_task-pdm_events.tsv'][:400])
print(g('task-pdm_events.json')[:1500])
for n in E:
    a=pd.read_csv(io.StringIO(T[n]),sep='\t');b=D[n]
    if 'eeg' in n:
        r=a[a.iloc[:,2].astype(str)=='10']
        print(n[:6],list(a.columns)==list(b.columns),a.shape,b.shape,r.response.astype(str).unique()[:4])
E
env/v/bin/python v100b.py
python3 - <<'E'
import pandas
E
grep -n "REGISTRY_PYTHON\|python_version\|\"3\.1" tools/entry.py | head
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/&max-keys=300" | grep -o "<Key>[^<]*" | grep -E "res-02|json" | head -60; for a in 9902/HarvardOxford 12096/Juelich; do curl -sL https://www.nitrc.org/frs/download.php/$a.tgz | tar tzv | grep -v "1mm" ; done; sed -n 1,80p schemas/attempt.schema.json 2>/dev/null; ls schemas
```

```
onset	duration	value	responce	rt	good	TMSips	TMSppc	TMSvertex	a	bias	delta	fixed	p	pv	ronda
65.012	1	10	5317.6	5317.6	1	1	0	0	0	0	0	0	0.7	0.7	1
70.345	1	20	n/a	n/a	1	n/a	n/a	n/a	n/a	n/a	-0.1	0	n/a	n/a	n/a
71.912	1	80	n/a	n/a	1	n/a	n/a	n/a	n/a	n/a	0	0	n/a	n/a	n/a
72.012	1	80	n/a	n/a	1	n/a	n/a	n/a	n/a	n/a	0	0	n/a	n/a	n/a
72.2282	1	31	n/a	n/a	1	n/a	n/a	n/a	n/a	n/a	-1.4552e-11	0	n/a	n/a	n/a
74.2448	1	10	2884.6	2884.6	1	1	0	0	0	0	2.9104e-11	0	0.2	0.2	2
77.1446	1	20	n/a	n/a	1	n/a	n/a	n/a	n/a	n/a	-0.1	0	n/a	n/a	n/a
78.2536	1	80	n/a	n/a	1	n/a	n/a	n/a	n/a	n/a	0	0	n/a	n/a	n/a
78.3536	1	80	n/a	n/a	1	n/a	n/a	n/a	n/a	n/a	0	0	n/a	n/a	n/a
78.5612	1	31	n/a	n/a	1	n/a	n/a	n/a	n/a	n/a	1.4552e-11	0	n/a	n/a	n/a
80.5778	1	10	1175.5	1175.5	1	1	0	0	0	0	0.1	0	0.2	0.2	3
81.761	1	20	n/a	n/a	1	n/a	n/a	n/a	n/a	n/a	-0.1	0	n/a	n/a	n/a
83.624	1	80	n/a	n/a	1	n/a	n/a	n/a	n/a	n/a	0	0	n/a	n/a	n/a
83.724	1	80	n/a	n/a	1	n/a	
onset	duration	value	responce	rt	good	a	bias	p	pv	ronda
2.5537	1	9	-99	-99	1	n/a	n/a	n/a	n/a	n/a
3.5693	1	10	1	1719.7	1	0	0	0.3	0.3	1
5.3008	1	20	-99	-99	1	n/a	n/a	n/a	n/a	n/a
7.9647	1	30	-99	-99	1	n/a	n/a	n/a	n/a	n/a
[... 69 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL https://www.nitrc.org/frs/download.php/12096/Juelich.tgz | head -c 300; echo; for u in "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/tags" "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/tree?path=Juelich&per_page=50" "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/tree?per_page=50"; do curl -s -m 20 "$u" | head -c 1500; echo; done; curl -sIL -m 20 https://www.nitrc.org/frs/download.php/12096/Juelich.tgz | head -20
cd  grep -n "3\.1[0-9]\|def lock" tools/entry.py | head; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d,indent=0)[:9000])"; grep -n "data_\|where\|kind" schemas/claims.schema.json | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; uv venv -q --python 3.13 env/w && uv pip install -q --python env/w/bin/python requests pandas nibabel matplotlib scipy numba pyjags antspyx ipykernel nbformat nbclient pyyaml jsonschema 2>&1|tail -3
env/w/bin/python -c "import ants,pyjags,numpy;print(ants.__version__,numpy.__version__)"
cat > jt2.py <<'E'
import pyjags,numpy as np,pandas as pd,time,sys
O=pd.read_pickle('osf.pkl')
code='''model {
for (S in 1:Nsubj) {
 tau_i[S] ~ dnorm(mu.tau_i,1/sigma.tau_i^2)T(0,)
 alpha[S] ~ dnorm(mu.alph,1/sigma.alph^2)T(0,)
 gamma[S] ~ dnorm(mu.gamma,1/sigma.gamma^2)T(0,)
 t0[S] ~ dnorm(mu.t0,1/sigma.t0^2)
 t1[S] ~ dnorm(mu.t1,1/sigma.t1^2)
}
for (i in 1:Ntotal) {
 nu[i] <- (PV[i] + Am[i]*0.5*tau_i[idSub[i]])/(1-Am[i]+tau_i[idSub[i]]*Am[i])
 U[i] <- (Rw[i]^alpha[idSub[i]]*nu[i]^gamma[idSub[i]] - (1-Rw[i])^alpha[idSub[i]]*(1-nu[i])^gamma[idSub[i]])/((nu[i]^gamma[idSub[i]]+(1-nu[i])^gamma[idSub[i]])^(1/gamma[idSub[i]]))
 y[i] ~ dbern(ilogit(t1[idSub[i]]*(U[i]-t0[idSub[i]])))
}
mu.tau_i ~ dunif(0.01,100)
sigma.tau_i ~ dunif(0.001,100)
mu.alph ~ dunif(0.01,100)
sigma.alph ~ dunif(0.001,100)
mu.gamma ~ dunif(0.01,100)
sigma.gamma ~ dunif(0.001,100)
mu.t1 ~ dnorm(0,0.0001)
sigma.t1 ~ dunif(0.001,100)
mu.t0 ~ dnorm(0,0.0001)
sigma.t0 ~ dunif(0.001,100)
}'''
d=dict(y=O.y.astype(int).values,Ntotal=1520,idSub=O.idSub.astype(int).values,Nsubj=38,Rw=O.Rw.values,PV=O.PV.values,Am=O.Am.values)
init={'mu.tau_i':.5,'mu.alph':.51,'mu.gamma':.7,'mu.t0':.0,'mu.t1':5.,'.RNG.name':'base::Mersenne-Twister','.RNG.seed':1}
for nm,c in [('mine',code),('code',open('osf/k7w6c').read())]:
    t=time.time();m=pyjags.Model(c,data=d,chains=1,adapt=1000,init=[init],progress_bar=False)
    a=time.time()-t;t=time.time();s=m.sample(1000,vars=['mu.tau_i','mu.alph','mu.gamma','mu.t0','mu.t1']);print(nm,'adapt1000',round(a,1),'1000it',round(time.time()-t,1),{k:v.mean().round(2) for k,v in s.items()},flush=True)
E
timeout 200 env/w/bin/python jt2.py
.  /dev/null; grep -n "theta\|β 0\|Eq 8" paper/*.txt | head -5; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002452&type=manuscript" -o eq.xml -m 60; python3 - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/eq.xml').read()
print(len(t))
for m in re.finditer(r'<disp-formula.*?</disp-formula>',t,re.S):
    print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group()))[:260])
E
for f in "Juelich.xml" "HarvardOxford-Cortical.xml" "HarvardOxford-Subcortical.xml" ; do curl -s -m 30 "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/2103.0/$f" | sed 's/<[^>]*>/ /g' | head -130 | paste -sd';' | cut -c1-5500; done
curl -s "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/tree?path=HarvardOxford&per_page=50&ref=2103.0" | grep -o '"path":"[^"]*2mm[^"]*'; curl -s "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_standard/repository/tags" | grep -o '"name":"[^"]*' ; curl -s "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_standard/repository/tree?per_page=100" | grep -o '"path":"[^"]*2mm[^"]*'
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -A "Mozilla/5.0" -m 60 "https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002452&type=manuscript" -o eq.xml; python3 - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/eq.xml').read()
print(len(t))
for m in re.finditer(r'<disp-formula.*?</disp-formula>',t,re.S):
    print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group()))[:260])
E
sed -n 535,580p tools/entry.py
(timeout 100 env/v/bin/python jt2.py) ; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > onesub.py <<'E'
import json,os,requests,nibabel as nib,numpy as np,time,gzip,io,sys
F={x['filename']:x for x in json.load(open('files.json'))}
s=sys.argv[1]
def get(n):
    return nib.Nifti1Image.from_bytes(gzip.decompress(requests.get(F[n]['urls'][0]).content))
t=time.time()
b=get(f'sub-{s}/func/sub-{s}_task-pdm_bold.nii.gz');a=get(f'sub-{s}/anat/sub-{s}_T1w.nii.gz')
print('dl',time.time()-t);print(b.affine,a.shape,a.affine,nib.aff2axcodes(b.affine),nib.aff2axcodes(a.affine))
d=np.asarray(b.dataobj);print(d.dtype,d.shape,d.min(),d.max(),[round(float(x),1) for x in d.mean((0,1,2))[:6]])
np.savez('s%s.npz'%s,d=d.astype('f4'),ba=b.affine,a=np.asarray(a.dataobj).astype('f4'),aa=a.affine)
E
for s in 01 40; do env/v/bin/python onesub.py $s & done; wait
```

Result: the fetched text is not kept.

```
Traceback (most recent call last):
  File "/tmp/claude-1001/onesub.py", line 7, in <module>
    b=get(f'sub-{s}/func/sub-{s}_task-pdm_bold.nii.gz');a=get(f'sub-{s}/anat/sub-{s}_T1w.nii.gz')
                                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/onesub.py", line 5, in get
    return nib.Nifti1Image.from_bytes(gzip.decompress(requests.get(F[n]['urls'][0]).content))
                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/gzip.py", line 644, in decompress
    if _read_gzip_header(fp) is None:
       ^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/gzip.py", line 473, in _read_gzip_header
    raise BadGzipFile('Not a gzipped file (%r)' % magic)
gzip.BadGzipFile: Not a gzipped file (b'<?')
Traceback (most recent call last):
  File "/tmp/claude-1001/onesub.py", line 7, in <module>
    b=get(f'sub-{s}/func/sub-{s}_task-pdm_bold.nii.gz');a=get(f'sub-{s}/anat/sub-{s}_T1w.nii.gz')
                                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/onesub.py", line 5, in get
    return nib.Nifti1Image.from_bytes(gzip.decompress(requests.get(F[n]['urls'][0]).content))
                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 7 more lines not kept]
```

**Agent**

The pinned T1w URL returned XML where the image should be. I'll check how many files that affects.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t1.py <<'E'
import json,requests
from concurrent.futures import ThreadPoolExecutor
F={x['filename']:x for x in json.load(open('files.json')) if not x['directory']}
n='sub-01/anat/sub-01_T1w.nii.gz';print(F[n]);r=requests.get(F[n]['urls'][0]);print(r.status_code,r.text[:500])
def c(n):
    r=requests.get(F[n]['urls'][0],headers={'Range':'bytes=0-3'},stream=True);k=r.status_code;h=r.raw.read(4).hex();r.close();return n,k,h
import collections
C=collections.defaultdict(list)
for n,k,h in ThreadPoolExecutor(24).map(c,sorted(F)): C[(n.split('/')[1] if '/' in n else 'top',n.split('_')[-1],k)].append(n)
for k,v in sorted(C.items()):print(k,len(v),v[0])
print([ (x['urls']) for x in F.values() if len(x['urls'])>1][:3])
E
env/v/bin/python t1.py
```

```
{'filename': 'sub-01/anat/sub-01_T1w.nii.gz', 'size': 11061732, 'annexed': True, 'directory': False, 'id': 'SHA256E-s11061732--e1e617d678546b97aea58040ed215d767fcf0ad016543d943cc1f5093731c4ca.nii.gz', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004917/sub-01/anat/sub-01_T1w.nii.gz?versionId=YNnQ44d5EGYgDlFunLI8oAzM6Au9r51a']}
404 <?xml version="1.0" encoding="UTF-8"?>
<Error><Code>NoSuchVersion</Code><Message>The specified version does not exist.</Message><Key>ds004917/sub-01/anat/sub-01_T1w.nii.gz</Key><VersionId>YNnQ44d5EGYgDlFunLI8oAzM6Au9r51a</VersionId><RequestId>Q3NAK93D4YVBB2KH</RequestId><HostId>sgdylwCCtyso80SatDuDLhbsAdIK35cD9hqXUdyfjpi04RegSkBug53kY89EyhaW8wIyMAUPnTLpWrMm2m5Lit4il/GCtJn9</HostId></Error>
('anat', 'T1w.json', 206) 52 sub-01/anat/sub-01_T1w.json
('anat', 'T1w.nii.gz', 404) 52 sub-01/anat/sub-01_T1w.nii.gz
('anat', 'T2w.json', 206) 52 sub-01/anat/sub-01_T2w.json
('anat', 'T2w.nii.gz', 404) 52 sub-01/anat/sub-01_T2w.nii.gz
('config', '.datalad/config', 206) 1 .datalad/config
('dwi', 'dwi.bval', 206) 45 sub-01/dwi/sub-01_dwi.bval
('dwi', 'dwi.bvec', 206) 45 sub-01/dwi/sub-01_dwi.bvec
('dwi', 'dwi.json', 206) 45 sub-01/dwi/sub-01_dwi.json
('dwi', 'dwi.nii.gz', 206) 45 sub-01/dwi/sub-01_dwi.nii.gz
('eeg', 'channels.tsv', 206) 24 sub-02/eeg/sub-02_task-pdm_channels.tsv
('eeg', 'coordsystem.json', 206) 22 sub-02/eeg/sub-02_task-pdm_coordsystem.json
('eeg', 'eeg.eeg', 206) 24 sub-02/eeg/sub-02_task-pdm_eeg.eeg
('eeg', 'eeg.vhdr', 206) 24 sub-02/eeg/sub-02_task-pdm_eeg.vhdr
('eeg', 'eeg.vmrk', 206) 24 sub-02/eeg/sub-02_task-pdm_eeg.vmrk
('eeg', 'electrodes.tsv', 206) 22 sub-02/eeg/sub-02_task-pdm_electrodes.tsv
('eeg', 'events.tsv', 206) 24 sub-02/eeg/sub-02_task-pdm_events.tsv
('fmap', 'magnitude1.nii.gz', 206) 50 sub-01/fmap/sub-01_magnitude1.nii.gz
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t0.py <<'E'
import requests
from concurrent.futures import ThreadPoolExecutor
q='{ snapshot(datasetId: "ds004917", tag: "1.0.0") { files(recursive: true) { filename size id directory urls } } }'
A=[x for x in requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()['data']['snapshot']['files'] if x['filename'].endswith(('T1w.nii.gz','T2w.nii.gz'))]
def c(x):
    r=requests.get(x['urls'][0],headers={'Range':'bytes=0-3'},stream=True);k=r.status_code;r.close();return k
import collections;print(len(A),collections.Counter(ThreadPoolExecutor(24).map(c,A)),A[0])
E
env/v/bin/python t0.py
sed -i "s/;a=get(f'sub-{s}\/anat\/sub-{s}_T1w.nii.gz')//; s/a.shape,a.affine,//; s/,nib.aff2axcodes(a.affine)//; s/,a=np.asarray(a.dataobj).astype('f4'),aa=a.affine//" onesub.py
for s in 01 40; do env/v/bin/python onesub.py $s & done; wait
mkdir -p std; B=https://git.fmrib.ox.ac.uk/fsl
for f in MNI152_T1_2mm_b0 MNI152_T1_2mm_brain_mask MNI152_T1_2mm_brain; do curl -s -m 60 $B/data_standard/-/raw/2208.0/$f.nii.gz -o std/$f.nii.gz; done
for f in HarvardOxford/HarvardOxford-cort-maxprob-thr25-2mm HarvardOxford/HarvardOxford-sub-maxprob-thr25-2mm Juelich/Juelich-maxprob-thr25-2mm; do curl -s -m 60 $B/data_atlases/-/raw/2103.0/$f.nii.gz -o std/$(basename $f).nii.gz; done; ls -la std
env/v/bin/python - <<'E'
import nibabel as nib,glob,numpy as np
for f in sorted(glob.glob('std/*')):
    i=nib.load(f);d=i.get_fdata();print(f,i.shape,i.affine[:,3],d.max(),(d>0).sum())
E
```

```
104 Counter({404: 104}) {'filename': 'sub-53/anat/sub-53_T1w.nii.gz', 'size': 12154800, 'id': 'SHA256E-s12154800--4c904b133b479da70de36b1d2b67d5fec94868972de45110c044434382ec6982.nii.gz', 'directory': False, 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004917/sub-53/anat/sub-53_T1w.nii.gz?versionId=oz61EM41Qv0SoTFc0.f9rPVXm14r9IJY']}
dl 1.9615795612335205
[[-2.96290183e+00 -4.58207689e-02  3.24752003e-01  1.11643303e+02]
 [-1.68334872e-01  2.50024223e+00 -2.16307664e+00 -5.78760071e+01]
 [ 1.77324593e-01  1.60787344e+00  3.37283778e+00 -1.30411957e+02]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.00000000e+00]] ('L', 'A', 'S')
int16 (74, 74, 38, 167) 0 2163 [206.3, 205.3, 205.7, 206.3, 207.0, 207.2]
dl 2.2484753131866455
[[-2.96810555e+00  4.81811762e-02  2.20514491e-01  1.05293022e+02]
 [-2.86844540e-02  2.66842723e+00 -1.77194703e+00 -8.26819687e+01]
 [ 1.67612284e-01  1.30986345e+00  3.60166311e+00 -1.24467476e+02]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.00000000e+00]] ('L', 'A', 'S')
int16 (74, 74, 38, 216) 0 2183 [191.7, 191.3, 191.5, 191.7, 191.6, 191.5]
total 532
drwxr-xr-x  2 runner runner   4096 Jan  1 23:00 .
drwx------ 10 runner runner   4096 Jan  1 23:00 ..
-rw-r--r--  1 runner runner  27867 Jan  1 23:00 HarvardOxford-cort-maxprob-thr25-2mm.nii.gz
-rw-r--r--  1 runner runner  36627 Jan  1 23:00 HarvardOxford-sub-maxprob-thr25-2mm.nii.gz
-rw-r--r--  1 runner runner  28217 Jan  1 23:00 Juelich-maxprob-thr25-2mm.nii.gz
-rw-r--r--  1 runner runner   7089 Jan  1 23:00 MNI152_T1_2mm_b0.nii.gz
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://templateflow.s3.amazonaws.com/?versions&prefix=tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_desc&max-keys=100" | sed 's/<Version>/\n/g' | grep -E "boldref|brain_T1w|brain_mask" | sed 's/<[^>]*>/ /g' | cut -c1-200
T=https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_desc
curl -s ${T}-fMRIPrep_boldref.nii.gz -o std/boldref.nii.gz; curl -s ${T}-brain_T1w.nii.gz -o std/t1c.nii.gz;curl -s ${T}-brain_mask.nii.gz -o std/maskc.nii.gz; ls -la std | grep -E "bold|c.nii"
for s in 03 20 31; do env/v/bin/python onesub.py $s >/dev/null & done; wait
cat > reg.py <<'E'
import ants,numpy as np,time,sys,os
from scipy import ndimage as ndi
os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS']='1'
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
def toants(d,a):
    z=np.sqrt((a[:3,:3]**2).sum(0));R=a[:3,:3]/z;f=np.diag([-1,-1,1])
    return ants.from_numpy(d.astype('f4'),origin=list(f@a[:3,3]),spacing=list(z),direction=f@R)
s=sys.argv[1];x=np.load(f's{s}.npz');m=x['d'].mean(3)
t=time.time()
def epimask(m):
    sm=ndi.gaussian_filter(m,1);v=np.sort(sm.ravel());lo,hi=int(.2*len(v)),int(.9*len(v))
    g=np.diff(v[lo:hi]);k=np.argmax(g[:]);th=.5*(v[lo+k]+v[lo+k+1]) 
    # otsu
    h,e=np.histogram(sm,256);c=(e[1:]+e[:-1])/2;w=np.cumsum(h);mu=np.cumsum(h*c);T=mu[-1];W=w[-1]
    b=(T*w-mu*W)**2/(w*(W-w)+1e-9);th=c[np.argmax(b)]*.8
    M=ndi.binary_opening(sm>th,iterations=2);l,n=ndi.label(M);M=l==1+np.argmax(ndi.sum(M,l,range(1,n+1)))
    return ndi.binary_fill_holes(ndi.binary_closing(np.pad(M,4),iterations=3)[4:-4,4:-4,4:-4])
M=epimask(m);print(s,'maskvol cc',M.sum()*2.973**2*4.02/1000)
n4=ants.n4_bias_field_correction(toants(m*M,x['ba']),mask=toants(M.astype('f4'),x['ba']),shrink_factor=2)
fix=ants.image_read('std/boldref.nii.gz');fm=ants.image_read('std/maskc.nii.gz')
print('boldref outside mask',fix.numpy()[fm.numpy()<.5].max(),fix.shape,time.time()-t)
r=ants.registration(fix*fm,n4,type_of_transform='SyN',syn_metric='CC',syn_sampling=3,reg_iterations=(60,30,10),random_seed=1)
print('reg',time.time()-t)
w=r['warpedmovout'].numpy();f=(fix*fm).numpy();mm=fm.numpy()>.5
print('corr',np.corrcoef(w[mm],f[mm])[0,1],'cover',(w[mm]>0).mean())
fig,ax=plt.subplots(2,4,figsize=(14,7))
for j,(a,b) in enumerate([(w[:,:,k].T,f[:,:,k].T) for k in (25,38,52,62)]):
    ax[0,j].imshow(a,origin='lower',cmap='gray');ax[0,j].contour(mm[:,:,(25,38,52,62)[j]].T,[.5],colors='r',linewidths=.6);ax[1,j].imshow(b,origin='lower',cmap='gray')
plt.savefig(f'reg{s}.png',dpi=55)
E
for s in 01 03 20 31; do ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 env/v/bin/python reg.py $s & done; wait; date -u
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reg01.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -e "s/fm=ants.image_read('std\/maskc.nii.gz')/fm=ants.image_read('std\/maskc.nii.gz');F2=ants.resample_image(fix*fm,(3,3,3),False,0)/" -e "s/r=ants.registration.*/MET,IT=sys.argv[2],eval(sys.argv[3]);r=ants.registration(F2,n4,type_of_transform='SyN',syn_metric=MET,syn_sampling=(2 if MET=='CC' else 32),reg_iterations=IT,aff_iterations=(500,250,100,0),aff_shrink_factors=(6,4,2,1),aff_smoothing_sigmas=(3,2,1,0),random_seed=1);print(MET,'pure reg',time.time()-t);r['warpedmovout']=ants.apply_transforms(fix,n4,r['fwdtransforms'])/" -e "s/savefig(f'reg{s}/savefig(f'regf{s}{MET}/" reg.py > reg2.py
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1
timeout 170 env/v/bin/python reg2.py 01 CC "(40,20,10)" & timeout 170 env/v/bin/python reg2.py 01 mattes "(40,20,10)" & timeout 170 env/v/bin/python reg2.py 20 CC "(40,20,0)" & timeout 170 env/v/bin/python reg2.py 20 CC "(40,20,10)" & wait; date -u
```

```
01 maskvol cc 1712.0234472161396
boldref outside mask 1082.7324 (97, 115, 97) 4.9279844760894775
mattes pure reg 21.878721952438354
reg 22.084457874298096
corr 0.8417047975197425 cover 0.9918249660786974
20 maskvol cc 1633.9603230118796
boldref outside mask 1082.7324 (97, 115, 97) 4.772852897644043
CC pure reg 22.130386352539062
reg 22.347509384155273
corr 0.8120672974147343 cover 0.9839594640434193
20 maskvol cc 1633.9603230118796
boldref outside mask 1082.7324 (97, 115, 97) 4.788745403289795
CC pure reg 60.07529592514038
reg 60.2357816696167
corr 0.8662573045896965 cover 0.987080223880597
01 maskvol cc 1712.0234472161396
boldref outside mask 1082.7324 (97, 115, 97) 4.919297218322754
CC pure reg 60.531495094299316
reg 60.69146466255188
corr 0.8648654393144993 cover 0.9890264586160109
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/valdebenito-oyarzo-2024; cd entries/valdebenito-oyarzo-2024; cat > pdm.py <<'E'
"""Loading, mixed models and cognitive models for OPENNEURO:ds004917 (behaviour).

Valdebenito-Oyarzo et al. (2024), PLOS Biology, doi:10.1371/journal.pbio.3002452.

The BIDS events give, per trial, the hidden proportion `a`, the visible share of the left option
`pv`, the choice (`response`, 1 left and 2 right, fMRI files only), the reaction time and the
feedback. They do not give the rewards. The rewards come from the authors' own R workspace,
model_fMRI_23082022.RData (OSF component yptue), which stores the data they passed to JAGS. It is
read into memory and checked against its MD5.

Where the methods come from:

- Simple measures and mixed models: fmri_paper_V2_OSF.R (OSF yptue, file qut7d, 2023-04-04), as the
  claims file gives them. `fit_glmm` maximises the Laplace approximation of the likelihood, which is
  what lme4's glmer does by default. Standard errors come from the Hessian of the deviance, as in
  glmer.
- Cognitive models: Eqs 1 to 18 of the paper ("methods" form) and the deposited JAGS files ("code"
  form). Eq 8 is a logistic of beta_1 * (U - beta_0), the code's of beta_0 + beta_1 * U.
- Sampling: JAGS through pyjags, 3 chains, burn-in 10,000, 10,000 samples per chain thinned by 10
  (Methods, Statistical analysis of the behavior). The 1,000 steps of adaptation before the burn-in
  are the default of run.jags.
- DIC is the mean deviance plus half its variance (fmri_paper_V2_OSF.R). LOOIC is Pareto smoothed
  importance sampling as in the loo package, written out in `looic`.

Assumptions (the paper and its code leave these open; the claims file lists the readings):

- Prediction error model: tau_i on a trial is the participant's tau_i plus beta_valency * win and
  beta_ppe * PPE of the preceding trial, floored at zero, since a negative share of the hidden area
  has no meaning in Eqs 1 to 3.
- Discount model: the probability of each option is its objective value, visible part plus half the
  hidden part, minus delta * Pa / 2 (Levy et al. 2010, SV = (p - beta * A / 2) * v^alpha), kept
  inside 0 and 1. delta can be negative, so its group mean has the prior of Wr and beta.
"""

from __future__ import annotations

import gzip
import hashlib
import io
import os
import re
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import optimize, stats

DATASET, VERSION = "ds004917", "1.0.1"
API = "https://openneuro.org/crn/graphql"
OSF_RDATA = "https://osf.io/download/vmz4r/"
OSF_MD5 = "e21460357ed87b8864a784eef348ca41"
KEY = "valdebenito-oyarzo-2024"


def seed_of(claim: str) -> int:
    return zlib.crc32(f"{KEY}/{claim}".encode())


# ---------------------------------------------------------------- loading

def list_files(version: str = VERSION) -> dict:
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size id directory urls } } }' % (DATASET, version))
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def fetch(f: dict, tries: int = 4) -> bytes:
    for k in range(tries):
        try:
            r = requests.get(f["urls"][0], timeout=180)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise


def load_events(files: dict) -> dict:
    """{(subject, 'func' or 'eeg'): events table} for every events.tsv of a snapshot."""
    names = sorted(n for n in files if n.endswith("_events.tsv"))
    with ThreadPoolExecutor(8) as ex:
        raw = list(ex.map(lambda n: fetch(files[n]), names))
    return {(n[4:6], n.split("/")[1]): pd.read_csv(io.BytesIO(b), sep="\t") for n, b in zip(names, raw)}


def trials_of(ev: pd.DataFrame) -> pd.DataFrame:
    """One row per trial: the options (code 10), the waiting time (20) and the feedback (30 or 31)."""
    t = ev[ev.value == 10].reset_index(drop=True)
    fb = ev[ev.value.isin([30, 31])].reset_index(drop=True)
    j = np.searchsorted(fb.onset.values, t.onset.values)
    nxt = np.append(t.onset.values[1:], np.inf)
    ok = (j < len(fb)) & (fb.onset.values[np.minimum(j, len(fb) - 1)] < nxt)
    j = np.minimum(j, len(fb) - 1)
    return pd.DataFrame(dict(onset=t.onset, rt=pd.to_numeric(t.rt) / 1000, response=pd.to_numeric(t.response),
                             a=t.a.astype(float), pv=t.pv.astype(float), p=t.p.astype(float),
                             fb_onset=np.where(ok, fb.onset.values[j], np.nan),
                             win=np.where(ok, (fb.value.values[j] == 31).astype(float), np.nan)))


def load_osf() -> pd.DataFrame:
    """The data the authors gave to JAGS: y (left = 1), idSub, Rw (left reward), PV = pv * (1 - a), Am = a."""
    raw = requests.get(OSF_RDATA, timeout=600).content
    md5 = hashlib.md5(raw).hexdigest()
    if md5 != OSF_MD5:
        raise ValueError(f"the OSF workspace has changed: md5 {md5}")
    b = gzip.decompress(raw)
    at = b.find(b'"y" <- c(')
    out = {}
    for k in ("y", "idSub", "Rw", "PV", "Am"):
        m = re.compile(rb'"%s" <- c\(([^)]*)\)' % k.encode()).search(b, at)
        out[k] = np.array([float(x) for x in m.group(1).replace(b"L", b"").split(b",")])
    return pd.DataFrame(out)


def link(osf: pd.DataFrame, events: dict) -> pd.DataFrame:
    """Match each participant of the workspace to a BIDS subject by the sequence of (a, pv)."""
    func = {s: trials_of(e) for (s, k), e in events.items() if k == "func"}
    rows = []
    for i, g in osf.groupby("idSub"):
        pv = g.PV.values / (1 - g.Am.values)
        n = {s: int(((np.abs(t.a.values - g.Am.values) < 1e-3) & (np.abs(t.pv.values - pv) < 2e-3)).sum())
             for s, t in func.items()}
        best, second = sorted(n, key=n.get)[::-1][:2]
        same = int(((func[best].response.values == 1) == (g.y.values == 1)).sum())
        rows.append((int(i), best, n[best], n[second], same, len(g)))
    return pd.DataFrame(rows, columns=["osf_id", "subject", "match", "next_best", "same_choice", "n"])


def fmri_table(events: dict, osf: pd.DataFrame | None = None, links: pd.DataFrame | None = None) -> pd.DataFrame:
    """All trials of the fMRI session. `o` is the left reward, from the workspace through the link."""
    out = []
    for (s, k), e in sorted(events.items()):
        if k != "func":
            continue
        t = trials_of(e)
        t.insert(0, "sub", s)
        t["trial"] = np.arange(len(t))
        if osf is not None:
            i = links.osf_id[links.subject == s].iloc[0]
            t["o"] = osf.Rw.values[osf.idSub.values == i]
        out.append(t)
    d = pd.concat(out, ignore_index=True)
    d["y"] = (d.response == 1).astype(int)
    d["amb"] = (d.a > 0).astype(int)
    d["major"] = (((d.pv > .5) & (d.y == 1)) | ((d.pv < .5) & (d.y == 0))).astype(int)   # MayorP of the code
    d["tie"] = np.isclose(d.pv, .5)                                                      # equal visible shares
    d["s"] = d["sub"].astype("category").cat.codes
    return d


# ---------------------------------------------------------------- mixed logit model

def fit_glmm(y, X, group, Z=None, names=None, starts=2):
    """Binomial (logit) mixed model with correlated random effects Z by group, Laplace approximation (glmer)."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    Z = X if Z is None else np.asarray(Z, float)
    g = pd.factorize(np.asarray(group))[0]
    G, p, q = g.max() + 1, X.shape[1], Z.shape[1]
    n = np.bincount(g).max()
    pos = np.concatenate([np.arange(c) for c in np.bincount(g)])
    order = np.argsort(g, kind="stable")
    Y, W = np.zeros((G, n)), np.zeros((G, n))
    XX, ZZ = np.zeros((G, n, p)), np.zeros((G, n, q))
    gi = g[order]
    Y[gi, pos], W[gi, pos], XX[gi, pos], ZZ[gi, pos] = y[order], 1, X[order], Z[order]
    tri = np.tril_indices(q)
    state = {"u": np.zeros((G, q))}

    def dev(par, keep=True):
        L = np.zeros((q, q))
        L[tri] = par[p:]
        A = ZZ @ L
        off = XX @ par[:p]
        u = state["u"]

        def pen(u):
            eta = off + np.einsum("gnq,gq->gn", A, u)
            return eta, (-2 * W * (Y * eta - np.logaddexp(0, eta))).sum(1) + (u ** 2).sum(1)
        eta, f = pen(u)
        for _ in range(60):
            mu = 1 / (1 + np.exp(-eta))
            grad = np.einsum("gnq,gn->gq", A, W * (Y - mu)) - u
            H = np.einsum("gnq,gn,gnr->gqr", A, W * mu * (1 - mu), A) + np.eye(q)
            step = np.linalg.solve(H, grad[..., None])[..., 0]
            s = np.ones(G)
            for _ in range(12):
                e2, f2 = pen(u + s[:, None] * step)
                bad = f2 > f + 1e-10
                if not bad.any():
                    break
                s[bad] /= 2
            s[f2 > f + 1e-10] = 0
            u = u + s[:, None] * step
            eta, f = pen(u)
            if np.abs(s[:, None] * step).max() < 1e-9:
                break
        mu = 1 / (1 + np.exp(-eta))
        H = np.einsum("gnq,gn,gnr->gqr", A, W * mu * (1 - mu), A) + np.eye(q)
        if keep:
            state["u"] = u
        return f.sum() + np.linalg.slogdet(H)[1].sum(), u, L

    fun = lambda par: dev(par)[0]
    b0 = np.zeros(p)
    for _ in range(25):                                     # fixed-effects logit as the start
        mu = 1 / (1 + np.exp(-X @ b0))
        b0 = b0 + np.linalg.solve((X * (mu * (1 - mu))[:, None]).T @ X + 1e-8 * np.eye(p), X.T @ (y - mu))
    best = None
    for k in range(starts):
        state["u"] = np.zeros((G, q))
        L0 = np.eye(q) * (1.0 if k == 0 else .3)
        r = optimize.minimize(fun, np.r_[b0, L0[tri]], method="L-BFGS-B",
                              options=dict(maxiter=600, maxfun=200000, ftol=1e-12, gtol=1e-5))
        r = optimize.minimize(fun, r.x, method="BFGS", options=dict(maxiter=200, gtol=1e-4))
        if best is None or r.fun < best.fun:
            best = r
    d, u, L = dev(best.x)
    m = len(best.x)                                         # Hessian by central differences
    h = 1e-3 * np.maximum(1, np.abs(best.x))
    E = np.diag(h)
    H = np.zeros((m, m))
    f0 = fun(best.x)
    for i in range(m):
        H[i, i] = (fun(best.x + E[i]) - 2 * f0 + fun(best.x - E[i])) / h[i] ** 2
        for j in range(i):
            H[i, j] = H[j, i] = (fun(best.x + E[i] + E[j]) - fun(best.x + E[i] - E[j])
                                 - fun(best.x - E[i] + E[j]) + fun(best.x - E[i] - E[j])) / (4 * h[i] * h[j])
    V = np.linalg.pinv(H / 2, rcond=1e-9, hermitian=True)[:p, :p]
    L_ = np.zeros((q, q)); L_[tri] = best.x[p:]             # fixed-effects information given theta (RX in lme4)
    eta = XX @ best.x[:p] + np.einsum("gnq,gq->gn", ZZ @ L_, u)
    w = W / (1 + np.exp(-eta)) / (1 + np.exp(eta))
    A = ZZ @ L_
    I = np.einsum("gnp,gn,gnr->pr", XX, w, XX)
    B = np.einsum("gnq,gn,gnp->gqp", A, w, XX)
    C = np.einsum("gnq,gn,gnr->gqr", A, w, A) + np.eye(q)
    Vrx = np.linalg.inv(I - np.einsum("gqp,gqr->pr", B, np.linalg.solve(C, B)))
    se, se_rx = np.sqrt(np.clip(np.diag(V), 0, None)), np.sqrt(np.diag(Vrx))
    beta = best.x[:p]
    with np.errstate(divide="ignore", invalid="ignore"):
        z = beta / se
    sv = np.linalg.svd(L_, compute_uv=False)
    tab = pd.DataFrame(dict(beta=beta, se=se, z=z, p=2 * stats.norm.sf(np.abs(z)), se_rx=se_rx,
                            p_rx=2 * stats.norm.sf(np.abs(beta / se_rx))), index=names or range(p))
    return dict(table=tab, loglik=-d / 2, df_resid=len(y) - m, ranef=u @ L_.T, singular=bool(sv.min() < 1e-3),
                aic=d + 2 * m, groups=pd.unique(np.asarray(group)[order]))


def wilcoxon(x):
    """Wilcoxon signed-rank test as R's wilcox.test does with ties or zeros: zeros dropped, normal
    approximation with continuity correction."""
    x = np.asarray(x, float)
    x = x[np.abs(x) > 1e-12]
    r = stats.rankdata(np.round(np.abs(x), 10))
    n, V = len(x), r[x > 0].sum()
    _, c = np.unique(r, return_counts=True)
    sd = np.sqrt(n * (n + 1) * (2 * n + 1) / 24 - (c ** 3 - c).sum() / 48)
    d = V - n * (n + 1) / 4
    return 2 * stats.norm.sf(np.abs(d - np.sign(d) * .5) / sd), V, n


# ---------------------------------------------------------------- cognitive models

_PRI = {"methods": {"tau": "dunif(0.01,100)", "alpha": ("dunif(0.01,100)", "dunif(0.001,100)"), "gamma": "dunif(0.01,100)",
                    "T": "T(0,)", "kappa": "dunif(0.001,100)"},
        "code": {"tau": "dunif(0,100)", "alpha": ("dunif(0.1,5)", "dunif(0.001,1)"), "gamma": "dunif(0.1,10)",
                 "T": "", "kappa": "dunif(0.001,30)"}}
MODELS = ("logit", "null", "tau", "tau_b", "Wr", "pe_ac", "pe_ad", "pe_bc", "pe_bd", "disc_a", "disc_b")


def jags_code(model: str, form: str = "methods"):
    """The JAGS text of a model and its participant-level parameters. pe_xy: x is the tau_i used in the
    prediction error (a the participant's, b one), y the preceding trial (c any, d ambiguity only)."""
    if model == "logit":                                    # Modelo_logic_bayesiano.txt
        pr = "\n".join(f" b{k}[S] ~ dnorm(mu.b{k},1/sigma.b{k}^2)" for k in range(6))
        hy = "\n".join(f"mu.b{k} ~ dnorm(0,{'0.001' if k < 2 else '0.0001'})\nsigma.b{k} ~ dunif(0.0001,100)" for k in range(6))
        return ("model {\nfor (S in 1:Nsubj) {\n" + pr + "\n}\nfor (i in 1:Ntotal) {\n"
                " y[i] ~ dbern(ilogit(b0[id[i]] + b1[id[i]]*pv[i] + b2[id[i]]*RwZ[i] + b3[id[i]]*pv[i]*AmZ[i]"
                " + b4[id[i]]*RwZ[i]*AmZ[i] + b5[id[i]]*AmZ[i]))\n}\n" + hy + "\n}"), [f"b{k}" for k in range(6)]
    P, T = _PRI[form], _PRI[form]["T"]
    par, pri, hyp = [], [], []

    def add(name, trunc, mu, sd="dunif(0.001,100)"):
        par.append(name)
        pri.append(f" {name}[S] ~ dnorm(mu.{name},1/sigma.{name}^2){trunc}")
        hyp.extend([f"mu.{name} ~ {mu}", f"sigma.{name} ~ {sd}"])
    N = "dnorm(0,0.0001)"
    wr_code = model == "Wr" and form == "code"
    if model in ("tau", "tau_b", "Wr") or model.startswith("pe"):
        add("tau", T, P["tau"])
    add("alpha", T, "dunif(0.8,1.2)" if wr_code else P["alpha"][0], P["alpha"][1])
    if model != "disc_b":
        add("gamma", "T(0.001,100)" if wr_code else T, P["gamma"])
    add("t0", "", N)
    add("t1", "", N)
    body = []
    tb = "0.5"
    if model == "tau_b":
        par.append("taub")
        pri.append(" taub[S] ~ dbeta(mu.taub*k.taub,(1-mu.taub)*k.taub)")
        hyp.extend(["mu.taub ~ dbeta(1,1)", f"k.taub ~ {P['kappa']}"])
        tb = "taub[id[i]]"
    eL = eR = "alpha[id[i]]"
    if model == "Wr":                                       # Eq 7; the code weights Wr by Pa
        add("Wr", "", N)
        w = "Am[i]" if form == "code" else "amb[i]"
        eL, eR = f"(alpha[id[i]]+{w}*big[i]*Wr[id[i]])", f"(alpha[id[i]]+{w}*(1-big[i])*Wr[id[i]])"
    tau = "tau[id[i]]"
    if model.startswith("pe"):
        add("bv", "", N)
        add("bp", "", N)
        if model[3] == "a":
            body += [" q[i] <- (pPV[i]+pAm[i]*0.5*tau[id[i]])/(1-pAm[i]+tau[id[i]]*pAm[i])",
                     " ppe[i] <- abs(pwin[i] - (py[i]*q[i]+(1-py[i])*(1-q[i])))"]
            e = "ppe[i]"
        else:
            e = "ppe1[i]"
        body.append(f" tt[i] <- max(0, tau[id[i]] + use[i]*(bv[id[i]]*pwin[i] + bp[id[i]]*{e}))")
        tau = "tt[i]"
    if model == "null":
        body.append(" nu[i] <- PV[i]/(1-Am[i])")
    elif model.startswith("disc"):
        add("delta", "", N)
        body += [" nL[i] <- min(max(PV[i]+Am[i]/2-delta[id[i]]*Am[i]/2,0.000001),0.999999)",
                 " nR[i] <- min(max(1-PV[i]-Am[i]/2-delta[id[i]]*Am[i]/2,0.000001),0.999999)"]
    else:
        body.append(f" nu[i] <- (PV[i]+Am[i]*{tb}*{tau})/(1-Am[i]+{tau}*Am[i])")
    g = "gamma[id[i]]"
    if model == "disc_a":
        U = (f"Rw[i]^{eL}*nL[i]^{g}/((nL[i]^{g}+(1-nL[i])^{g})^(1/{g})) - "
             f"(1-Rw[i])^{eR}*nR[i]^{g}/((nR[i]^{g}+(1-nR[i])^{g})^(1/{g}))")
    elif model == "disc_b":
        U = f"Rw[i]^{eL}*nL[i] - (1-Rw[i])^{eR}*nR[i]"
    else:
        U = f"(Rw[i]^{eL}*nu[i]^{g} - (1-Rw[i])^{eR}*(1-nu[i])^{g})/((nu[i]^{g}+(1-nu[i])^{g})^(1/{g}))"
    if form == "methods":
        lin = "t1[id[i]]*(U[i]-t0[id[i]])"                  # Eq 8
    else:
        lin = "t1[id[i]]*U[i]" if model == "tau_b" else "t0[id[i]]+t1[id[i]]*U[i]"
    return ("model {\nfor (S in 1:Nsubj) {\n" + "\n".join(pri) + "\n}\nfor (i in 1:Ntotal) {\n" + "\n".join(body)
            + f"\n U[i] <- {U}\n y[i] ~ dbern(ilogit({lin}))\n}}\n" + "\n".join(hyp) + "\n}"), par


def jags_data(d: pd.DataFrame, y=None) -> dict:
    """Arrays for the models, with the preceding trial's outcome for the prediction error models."""
    y = d.y.values if y is None else np.asarray(y)
    z = lambda x: (x - x.mean()) / x.std(ddof=1)
    PV = d.pv.values * (1 - d.a.values)
    prev = np.r_[-1, np.arange(len(d) - 1)]
    first = np.r_[True, d.s.values[1:] != d.s.values[:-1]]
    prev[first] = np.flatnonzero(first)                     # the first trial of a run gets no adjustment
    nu1 = PV + d.a.values / 2
    ch1 = np.where(y == 1, nu1, 1 - nu1)
    win = d.win.values
    return dict(y=y.astype(int), id=d.s.values + 1, pv=d.pv.values, PV=PV, Am=d.a.values, amb=(d.a.values > 0).astype(float),
                Rw=d.o.values, RwZ=z(d.o.values), AmZ=z(d.a.values), big=(d.o.values >= .5).astype(float),
                pPV=PV[prev], pAm=d.a.values[prev], pwin=win[prev], py=y[prev].astype(float),
                ppe1=np.abs(win - ch1)[prev], use_c=(~first).astype(float),
                use_d=((~first) & (d.a.values[prev] > 0)).astype(float))


def _chain(job):
    import pyjags
    code, data, par, form, seed, chain, adapt, burn, n, thin = job
    r = np.random.default_rng([seed, chain])
    init = {".RNG.name": ["base::Super-Duper", "base::Wichmann-Hill", "base::Mersenne-Twister"][chain % 3],
            ".RNG.seed": int(r.integers(1, 2 ** 30))}
    for k, lo, hi in (("tau", .4, 1.2), ("alpha", .81, 1.1), ("gamma", .7, 1.5), ("t1", 4, 10), ("taub", .4, .6)):
        if k in par:
            init[f"mu.{k}"] = float(r.uniform(lo, hi))
    mon = [f"mu.{k}" for k in par] + par
    m = pyjags.Model(code, data=data, chains=1, adapt=adapt, init=[init], progress_bar=False)
    m.sample(burn, vars=[])
    s = m.sample(n, vars=mon, thin=thin)
    return {k: v[..., 0] for k, v in s.items()}


def run_jobs(jobs: dict, workers: int = 4, chains: int = 3) -> dict:
    """jobs: {key: (model, form, data, seed, short)}. Returns {key: {parameter: array (chains, draws[, participants])}}.
    `short` fits (burn-in 4,000, 6,000 samples thinned by 6) serve only to show how much the seed matters."""
    flat, where = [], []
    for key, (model, form, data, seed, short) in jobs.items():
        code, par = jags_code(model, form)
        dd = dict(data)
        if model.startswith("pe"):
            dd["use"] = dd["use_" + model[4]]
        dd = {k: v for k, v in dd.items() if re.search(rf"\b{k}\[", code)}
        dd.update(Ntotal=len(data["y"]), Nsubj=int(data["id"].max()))
        for c in range(chains):
            flat.append((code, dd, par, form, seed, c, 1000) + ((4000, 6000, 6) if short else (10000, 10000, 10)))
            where.append((key, c))
    out = {k: [None] * chains for k in jobs}
    with ProcessPoolExecutor(workers) as ex:
        for (key, c), s in zip(where, ex.map(_chain, flat, chunksize=1)):
            out[key][c] = s
    res = {}
    for key, ch in out.items():
        res[key] = {k: np.stack([c[k] if k.startswith("mu.") is False else c[k][0] for c in ch]) for k in ch[0]}
        for k in res[key]:                                  # participants last
            if not k.startswith("mu."):
                res[key][k] = np.moveaxis(res[key][k], 1, 2)
    return res


def predict(model: str, form: str, s: dict, data: dict):
    """P(left) per draw and trial, from the participant-level draws."""
    i = data["id"] - 1
    g = lambda k: s[k].reshape(-1, s[k].shape[-1])[:, i]
    if model == "logit":
        pv, R, A = data["pv"], data["RwZ"], data["AmZ"]
        eta = g("b0") + g("b1") * pv + g("b2") * R + g("b3") * pv * A + g("b4") * R * A + g("b5") * A
        return 1 / (1 + np.exp(-eta))
    PV, Am, R, amb, big = (data[k] for k in ("PV", "Am", "Rw", "amb", "big"))
    eL = eR = g("alpha")
    if model == "Wr":
        w = Am if form == "code" else amb
        eL, eR = eL + w * big * g("Wr"), eR + w * (1 - big) * g("Wr")
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        if model.startswith("disc"):
            dl = g("delta") * Am / 2
            nL, nR = np.clip(PV + Am / 2 - dl, 1e-6, 1 - 1e-6), np.clip(1 - PV - Am / 2 - dl, 1e-6, 1 - 1e-6)
        else:
            t = 0 if model == "null" else g("tau")
            if model.startswith("pe"):
                if model[3] == "a":
                    q = (data["pPV"] + data["pAm"] * .5 * t) / (1 - data["pAm"] + t * data["pAm"])
                    e = np.abs(data["pwin"] - np.where(data["py"] == 1, q, 1 - q))
                else:
                    e = data["ppe1"]
                t = np.maximum(0, t + data["use_" + model[4]] * (g("bv") * data["pwin"] + g("bp") * e))
            tb = g("taub") if model == "tau_b" else .5
            nL = (PV + Am * tb * t) / (1 - Am + t * Am)
            nR = 1 - nL
        if model == "disc_b":
            pL, pR = nL, nR
        else:
            gm = g("gamma")
            pi = lambda n: n ** gm / (n ** gm + (1 - n) ** gm) ** (1 / gm)
            pL, pR = pi(nL), pi(nR)
        U = R ** eL * pL - (1 - R) ** eR * pR
    if form == "methods":
        eta = g("t1") * (U - g("t0"))
    else:
        eta = g("t1") * U + (0 if model == "tau_b" else g("t0"))
    return 1 / (1 + np.exp(-np.clip(eta, -700, 700)))


def loglik(model, form, s, data):
    p = np.clip(predict(model, form, s, data), 1e-300, 1 - 1e-16)
    return np.where(data["y"] == 1, np.log(p), np.log1p(-p))


def _gpd(x):
    """Generalised Pareto fit of Zhang and Stephens (2009), as in the loo package. x sorted, positive."""
    n, prior = len(x), 3
    m = 30 + int(np.sqrt(n))
    b = (1 - np.sqrt(m / (np.arange(1, m + 1) - .5))) / (prior * x[int(n / 4 + .5) - 1]) + 1 / x[-1]
    k = np.log1p(-b[:, None] * x).mean(1)
    L = n * (np.log(-b / k) - k - 1)
    w = 1 / np.exp(L - L[:, None]).sum(1)
    bm = (b * w).sum() / w.sum()
    k = np.log1p(-bm * x).mean()
    return (k * n + 5) / (n + 10), -k / bm


def looic(ll):
    """PSIS-LOO information criterion from a (draws, trials) matrix; also how many trials have Pareto k > 0.7."""
    S, n = ll.shape
    M = int(np.ceil(min(.2 * S, 3 * np.sqrt(S))))
    el, high = 0., 0
    for j in range(n):
        lw = -ll[:, j]
        lw = lw - lw.max()
        o = np.argsort(lw)
        cut = lw[o[-M - 1]]
        x = np.exp(lw[o[-M:]]) - np.exp(cut)
        if x[-1] > 1e-12 and x[0] >= 0:
            x = np.maximum(x, 1e-300)
            k, sig = _gpd(x)
            pr = (np.arange(1, M + 1) - .5) / M
            q = sig * (-np.log1p(-pr)) if abs(k) < 1e-12 else sig * np.expm1(-k * np.log1p(-pr)) / k
            lw = lw.copy()
            lw[o[-M:]] = np.minimum(np.log(q + np.exp(cut)), 0)
            high += k > .7
        a = lw - lw.max()
        el += np.log((np.exp(a) * np.exp(ll[:, j])).sum() / np.exp(a).sum())
    return -2 * el, int(high)


def fit_stats(model, form, s, data):
    ll = loglik(model, form, s, data)
    D = -2 * ll.sum(1)
    l, k = looic(ll)
    return dict(DIC=D.mean() + D.var(ddof=1) / 2, LOOIC=l, deviance=D.mean(), sd=D.std(ddof=1), high_k=k)


def hdi(x, mass=.95):
    """Shortest interval (HDIofMCMC.r)."""
    x = np.sort(np.ravel(x))
    n = int(np.ceil(mass * len(x)))
    w = x[n:] - x[:-n]
    i = np.argmin(w)
    return x[i], x[i + n]


def p_mcmc(x, ref=0.):
    x = np.ravel(x)
    return min(1., 2 * min((x > ref).mean(), (x < ref).mean()))


def rhat(x):
    """Gelman-Rubin statistic of (chains, draws)."""
    n = x.shape[1]
    W, B = x.var(1, ddof=1).mean(), n * x.mean(1).var(ddof=1)
    return np.sqrt(((n - 1) / n * W + B / n) / W)


def summ(x, ref=0.):
    lo, hi = hdi(x)
    return dict(mean=x.mean(), lo=lo, hi=hi, p=p_mcmc(x, ref), rhat=rhat(x))
E
cat > $TMPDIR/tb.py <<'E'
import sys,time,os;sys.path.insert(0,'entries/valdebenito-oyarzo-2024')
for v in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):os.environ[v]='1'
import pdm,numpy as np,pandas as pd
ev=pdm.load_events(pdm.list_files());o=pdm.load_osf();L=pdm.link(o,ev);d=pdm.fmri_table(ev,o,L);d.to_pickle('d.pkl')
e=d[~d.tie];one=np.ones(len(e));print(len(d),len(e),d.win.isna().sum())
r=e.groupby(['amb','sub']).major.mean().unstack(0);r2=d.groupby(['amb','sub']).major.mean().unstack(0)
print(r.mean().values,r2.mean().values,pdm.wilcoxon(r2[0]-.5)[0],pdm.wilcoxon(r2[1]-.5)[0],pdm.wilcoxon(r2[1]-r2[0])[0])
def sh(nm,f,t): print(nm,round(time.time()-t,1),'s ll',round(f['loglik'],1),'df',f['df_resid'],'sing',f['singular']);print(f['table'].round(4).to_string(),flush=True)
t=time.time();f=pdm.fit_glmm(e.major,np.c_[one,e.amb],e['sub'],names=['1','amb']);sh('Pm (-868.6)',f,t)
t=time.time();f=pdm.fit_glmm(e.major,np.c_[one,e.amb,e.a],e['sub'],names=['1','amb','a']);sh('P2 (-851.8)',f,t)
t=time.time();f=pdm.fit_glmm(e.major,np.c_[one,e.a],e['sub'],names=['1','a']);sh('P3 (-854.4)',f,t)
one=np.ones(len(d));t=time.time();f=pdm.fit_glmm(d.y,np.c_[one,d.pv,d.a,d.o,d.pv*d.a,d.o*d.a],d['sub'],names=['1','pv','a','o','pv:a','o:a']);sh('m1 (-745.4)',f,t)
E
cd $TMPDIR; time env/v/bin/python tb.py; date -u
```

```
1520 1449 0
[0.72782293 0.51052632] [0.65526316 0.51052632] 3.084148013030734e-05 0.7217379797159171 8.658474924080785e-05
Pm (-868.6) 0.1 s ll -868.6 df 1444 sing False
      beta      se       z    p   se_rx  p_rx
1    1.172  0.1909  6.1393  0.0  0.1859   0.0
amb -1.125  0.1584 -7.1025  0.0  0.1519   0.0
P2 (-851.8) 0.9 s ll -851.8 df 1440 sing True
       beta      se       z      p   se_rx    p_rx
1    1.1748  0.1926  6.0997  0.000  0.1875  0.0000
amb  0.8558  0.3919  2.1835  0.029  0.3762  0.0229
a   -3.2961  0.6591 -5.0010  0.000  0.6398  0.0000
P3 (-854.4) 0.1 s ll -854.4 df 1444 sing False
     beta      se       z    p   se_rx  p_rx
1  1.2424  0.1976  6.2869  0.0  0.1929   0.0
a -2.0464  0.2700 -7.5797  0.0  0.2609   0.0
m1 (-745.4) 18.8 s ll -744.9 df 1493 sing True
         beta      se       z       p   se_rx    p_rx
1     -9.6411  1.3150 -7.3315  0.0000  1.2148  0.0000
pv    13.2590  1.5747  8.4201  0.0000  1.4348  0.0000
a      9.3439  1.8372  5.0860  0.0000  1.6405  0.0000
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/tj.py <<'E'
import sys,time,os;sys.path.insert(0,'entries/valdebenito-oyarzo-2024')
for v in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):os.environ[v]='1'
import pdm,numpy as np,pandas as pd
pdm_chain=pdm._chain
d=pd.read_pickle('d.pkl');D=pdm.jags_data(d)
# short runs for the smoke test
def ch(job): return pdm_chain(job[:6]+(500,500,500,5))
pdm._chain=ch
J={(m,f):(m,f,D,1,True) for m in pdm.MODELS for f in('methods','code') if not(m=='logit' and f=='code')}
t=time.time();R=pdm.run_jobs(J);print('all',time.time()-t)
for k,s in R.items():
    st=pdm.fit_stats(k[0],k[1],s,D)
    print(k,{a:round(float(b),1) for a,b in st.items()},{q[3:]:round(float(v.mean()),2) for q,v in s.items() if q.startswith('mu.')},flush=True)
E
cd $TMPDIR; time timeout 280 env/v/bin/python tj.py; date -u
```

```
all 249.03341221809387
('logit', 'methods') {'DIC': 1557.5, 'LOOIC': 1516.2, 'deviance': 1444.7, 'sd': 15.0, 'high_k': 0.0} {'b0': -3.08, 'b1': 6.79, 'b2': 1.29, 'b3': -3.87, 'b4': -0.17, 'b5': 1.84}
('null', 'methods') {'DIC': 1749.8, 'LOOIC': 1704.8, 'deviance': 1627.8, 'sd': 15.6, 'high_k': 10.0} {'alpha': 1.16, 'gamma': 2.02, 't0': -0.01, 't1': 9.6}
('null', 'code') {'DIC': 1720.2, 'LOOIC': 1699.7, 'deviance': 1627.3, 'sd': 13.6, 'high_k': 7.0} {'alpha': 1.54, 'gamma': 2.45, 't0': 0.06, 't1': 9.82}
('tau', 'methods') {'DIC': 1494.2, 'LOOIC': 1444.3, 'deviance': 1348.6, 'sd': 17.1, 'high_k': 54.0} {'alpha': 0.56, 'gamma': 2.5, 't0': -0.01, 't1': 21.84, 'tau': 1.09}
('tau', 'code') {'DIC': 1517.7, 'LOOIC': 1447.9, 'deviance': 1362.3, 'sd': 17.6, 'high_k': 37.0} {'alpha': 1.19, 'gamma': 3.99, 't0': 0.13, 't1': 26.73, 'tau': 1.88}
('tau_b', 'methods') {'DIC': 1487.2, 'LOOIC': 1446.5, 'deviance': 1339.3, 'sd': 17.2, 'high_k': 31.0} {'alpha': 0.53, 'gamma': 2.2, 't0': -0.01, 't1': 18.69, 'tau': 1.01, 'taub': 0.49}
('tau_b', 'code') {'DIC': 1522.1, 'LOOIC': 1462.3, 'deviance': 1361.6, 'sd': 17.9, 'high_k': 29.0} {'alpha': 1.09, 'gamma': 3.49, 't0': -2.71, 't1': 20.07, 'tau': 1.33, 'taub': 0.51}
('Wr', 'methods') {'DIC': 1519.1, 'LOOIC': 1453.8, 'deviance': 1349.2, 'sd': 18.4, 'high_k': 48.0} {'Wr': 0.33, 'alpha': 0.64, 'gamma': 2.91, 't0': -0.01, 't1': 23.5, 'tau': 1.33}
('Wr', 'code') {'DIC': 1508.0, 'LOOIC': 1448.3, 'deviance': 1357.1, 'sd': 17.4, 'high_k': 45.0} {'Wr': 0.51, 'alpha': 1.0, 'gamma': 2.7, 't0': 0.15, 't1': 21.31, 'tau': 1.72}
('pe_ac', 'methods') {'DIC': 1573.0, 'LOOIC': 1429.5, 'deviance': 1315.7, 'sd': 22.7, 'high_k': 84.0} {'alpha': 0.62, 'bp': -2.5, 'bv': -0.15, 'gamma': 2.89, 't0': -0.01, 't1': 24.96, 'tau': 3.02}
('pe_ac', 'code') {'DIC': 1523.8, 'LOOIC': 1422.5, 'deviance': 1312.4, 'sd': 20.6, 'high_k': 136.0} {'alpha': 1.51, 'bp': -2.71, 'bv': -0.34, 'gamma': 4.77, 't0': 0.15, 't1': 47.04, 'tau': 3.69}
('pe_ad', 'methods') {'DIC': 1547.0, 'LOOI
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/valdebenito-oyarzo-2024; python3 - <<'E'
s=open('pdm.py').read()
a=s.index('    return ("model {\\nfor (S in 1:Nsubj) {\\n" + "\\n".join(pri) + "\\n}\\nfor (i in 1:Ntotal)')
b=s.index('def jags_data')
new='''    # Trials are sorted with the ambiguous ones first (jags_data gives the order), and the others get their own loop
    # without the ambiguity parameters: the same likelihood, without evaluating terms that Pa = 0 cancels.
    def loop(rng, lines, u):
        return f"for (i in {rng}) {{\\n" + "\\n".join(lines) + f"\\n U[i] <- {u}\\n y[i] ~ dbern(ilogit({lin}))\\n}}\\n"
    Un = f"(Rw[i]^alpha[id[i]]*wn[i] - (1-Rw[i])^alpha[id[i]]*(1-wn[i]))" if model == "disc_b" else \\
         f"(Rw[i]^alpha[id[i]]*PV[i]^{g} - (1-Rw[i])^alpha[id[i]]*(1-PV[i])^{g})/((PV[i]^{g}+(1-PV[i])^{g})^(1/{g}))"
    Un = Un.replace("wn[i]", "PV[i]")
    return ("model {\\nfor (S in 1:Nsubj) {\\n" + "\\n".join(pri) + "\\n}\\n" + loop("1:Namb", body, U)
            + loop("(Namb+1):Ntotal", [], Un) + "\\n".join(hyp) + "\\n}"), par


'''
s=s[:a]+new+s[b:]
s=s.replace('''        dd = {k: v for k, v in dd.items() if re.search(rf"\\b{k}\\[", code)}
        dd.update(Ntotal=len(data["y"]), Nsubj=int(data["id"].max()))''','''        order = np.argsort(data["Am"] == 0, kind="stable")          # ambiguous trials first
        dd = {k: v[order] for k, v in dd.items() if re.search(rf"\\b{k}\\[", code)}
        dd.update(Ntotal=len(data["y"]), Nsubj=int(data["id"].max()))
        if model != "logit":
            dd["Namb"] = int((data["Am"] > 0).sum())''')
open('pdm.py','w').write(s)
E
cat > $TMPDIR/tj2.py <<'E'
import sys,time,os;sys.path.insert(0,'entries/valdebenito-oyarzo-2024')
os.environ['OPENBLAS_NUM_THREADS']='1'
import pdm,numpy as np,pandas as pd
c0=pdm._chain
d=pd.read_pickle('d.pkl');D=pdm.jags_data(d)
def ch(job):
    t=time.time();r=c0(job[:6]+(500,300,300,3));r['mu.time']=np.full((1,2,1),(time.time()-t)/1100*1000);return r
pdm._chain=ch
J={(m,'methods'):(m,'methods',D,1,True) for m in pdm.MODELS}
t=time.time();R=pdm.run_jobs(J,chains=1);print('all',time.time()-t)
for k,s in R.items():
    ll=pdm.loglik(k[0],k[1],s,D)
    print(k[0],'ms/it',round(float(s['mu.time'].mean()),2),'dev',round(-2*ll.sum(1).mean(),1),{q[3:]:round(float(v.mean()),2) for q,v in s.items() if q.startswith('mu.') and q!='mu.time'},flush=True)
E
cd $TMPDIR; timeout 280 env/v/bin/python tj2.py; date -u
```

```
all 24.222957372665405
logit ms/it 4.53 dev 1448.4 {'b0': -2.98, 'b1': 6.56, 'b2': 1.2, 'b3': -4.05, 'b4': -0.23, 'b5': 1.89}
null ms/it 5.21 dev 1619.0 {'alpha': 1.08, 'gamma': 1.77, 't0': -0.01, 't1': 10.11}
tau ms/it 6.36 dev 1348.5 {'alpha': 0.6, 'gamma': 2.29, 't0': -0.01, 't1': 19.46, 'tau': 1.1}
tau_b ms/it 7.81 dev 1339.8 {'alpha': 0.52, 'gamma': 1.73, 't0': -0.01, 't1': 17.36, 'tau': 1.12, 'taub': 0.48}
Wr ms/it 6.95 dev 1348.1 {'Wr': 0.24, 'alpha': 0.57, 'gamma': 2.55, 't0': -0.01, 't1': 18.83, 'tau': 1.12}
pe_ac ms/it 10.83 dev 1336.3 {'alpha': 0.49, 'bp': -3.01, 'bv': -0.18, 'gamma': 1.92, 't0': -0.01, 't1': 16.16, 'tau': 3.48}
pe_ad ms/it 10.88 dev 1309.0 {'alpha': 0.56, 'bp': 1.56, 'bv': -0.16, 'gamma': 3.89, 't0': -0.01, 't1': 31.87, 'tau': 1.54}
pe_bc ms/it 10.12 dev 1332.5 {'alpha': 0.53, 'bp': -5.64, 'bv': -0.64, 'gamma': 2.33, 't0': -0.01, 't1': 19.39, 'tau': 5.12}
pe_bd ms/it 9.32 dev 1312.8 {'alpha': 0.51, 'bp': 1.29, 'bv': -0.08, 'gamma': 2.65, 't0': -0.01, 't1': 19.58, 'tau': 1.25}
disc_a ms/it 5.94 dev 1344.6 {'alpha': 0.63, 'delta': 0.37, 'gamma': 1.74, 't0': -0.0, 't1': 18.25}
disc_b ms/it 2.24 dev 1335.8 {'alpha': 0.17, 'delta': 0.18, 't0': -0.01, 't1': 9.78}
Fri Jan  1 23:18:01 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/valdebenito-oyarzo-2024; python3 - <<'E'
s=open('pdm.py').read()
s=s.replace('''    """jobs: {key: (model, form, data, seed, short)}. Returns {key: {parameter: array (chains, draws[, participants])}}.
    `short` fits (burn-in 4,000, 6,000 samples thinned by 6) serve only to show how much the seed matters."""''','''    """jobs: {key: (model, form, data, seed, short)}. Returns {key: {parameter: array (chains, draws[, participants])}}.
    `short` fits (one chain, burn-in 2,000, 6,000 samples thinned by 6) serve only to show how much the seed
    matters, and as the variant of the recovery test."""''')
s=s.replace("        for c in range(chains):\n            flat","        for c in range(1 if short else chains):\n            flat")
s=s.replace("((4000, 6000, 6) if short","((2000, 6000, 6) if short")
s=s.replace("out = {k: [None] * chains for k in jobs}","out = {k: [None] * (1 if j[4] else chains) for k, j in jobs.items()}")
s=s.replace("    n = x.shape[1]\n    W, B","    n = x.shape[1]\n    if x.shape[0] == 1:\n        return float(\"nan\")\n    W, B")
open('pdm.py','w').write(s)
E
cat > pdm_fmri.py <<'E'
"""fMRI of OPENNEURO:ds004917: preprocessing, first-level and group models, cluster inference.

Valdebenito-Oyarzo et al. (2024), PLOS Biology, doi:10.1371/journal.pbio.3002452. The paper used FSL
(Methods, Functional MRI data), which cannot be installed from a Python lock file. This module follows
the steps of FSL's FEAT with its defaults, as the claims file assumes: rigid motion correction to the
middle volume, 5 mm smoothing, 100 s high-pass filter, double gamma response, prewhitened first
level, FLAME 1 at the group level, and clusters at Z > 3.1 with Gaussian random field p-values.

Departures from FEAT, all stated in the attempt record:

- Registration. Every T1w and T2w image of the snapshot is unreadable, so the mean EPI is registered
  straight to an EPI template (fMRIPrep's boldref in MNI152NLin2009cAsym, TemplateFlow) with ANTs SyN,
  and on to FSL's MNI152 2 mm brain with one template-to-template SyN. The paper registered to the
  2 mm standard with FSL's nonlinear algorithm.
- Prewhitening is AR(1) per voxel (coefficients in steps of 0.05), not FILM's Tukey taper.
- Smoothing is a Gaussian within the brain mask, not SUSAN. Motion correction is a least-squares
  rigid alignment written here, not MCFLIRT.
- The brain mask is a threshold (Otsu) with morphology, not BET.

Model structure. Eqs 20 and 21 list every regressor of the decision models. "literal" enters exactly
those, with raw values, and orthogonalizes convolved regressors by projection. "modulated" is the
common parametric design: it adds a constant regressor for the decisions and one for the feedback of
all trials and centres each modulator over the trials it applies to. The paper does not say which.
"""

from __future__ import annotations

import gzip
import io
import os
import tempfile
from concurrent.futures import ProcessPoolExecutor

import nibabel as nib
import numpy as np
import requests
from scipy import ndimage as ndi
from scipy import special, stats

TR = 2.21
T_FLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_desc-"
STD = {  # templates and atlases, at fixed versions
    "boldref": T_FLOW + "fMRIPrep_boldref.nii.gz?versionId=0orJ9YHWLoY_yShoiJpqabAK0J9YMfNn",
    "brain_c": T_FLOW + "brain_T1w.nii.gz?versionId=uE91Qb9mXdCS_gNsrX6MM_GK9BaTmagP",
    "mask_c": T_FLOW + "brain_mask.nii.gz?versionId=BwC.I2PVm_9ELJ1ZwIJJhJjHRZ5VhX6A",
    "brain": "https://git.fmrib.ox.ac.uk/fsl/data_standard/-/raw/2208.0/MNI152_T1_2mm_brain.nii.gz",
    "mask": "https://git.fmrib.ox.ac.uk/fsl/data_standard/-/raw/2208.0/MNI152_T1_2mm_brain_mask.nii.gz",
    "cort": "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/2103.0/HarvardOxford/HarvardOxford-cort-maxprob-thr25-2mm.nii.gz",
    "sub": "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/2103.0/HarvardOxford/HarvardOxford-sub-maxprob-thr25-2mm.nii.gz",
    "juelich": "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/2103.0/Juelich/Juelich-maxprob-thr25-2mm.nii.gz",
}


def nifti(content: bytes):
    return nib.Nifti1Image.from_bytes(gzip.decompress(content))


def load_standard() -> dict:
    out = {}
    for k, u in STD.items():
        for attempt in range(4):
            r = requests.get(u, timeout=120)
            if r.ok and r.content[:2] == b"\x1f\x8b":
                break
        out[k] = nifti(r.content)
    return out


# ---------------------------------------------------------------- preprocessing of one participant

def rigid_align(d, affine, ref):
    """Rigid motion correction by inverse compositional least squares on brain voxels; cubic resampling.
    Returns the corrected series and six parameters per volume (mm and radians)."""
    sm = lambda v: ndi.gaussian_filter(v, [1.2, 1.2, .9])
    R = sm(ref)
    th = R.max() * .15
    pts = np.argwhere(R > th)[::3]
    vox = pts.T.astype(float)
    grad = np.stack([ndi.map_coordinates(g, vox, order=1) for g in np.gradient(R)], 1)
    Ai = np.linalg.inv(affine)
    gw = grad @ Ai[:3, :3]                                  # gradient per mm in world axes
    c = nib.affines.apply_affine(affine, pts).mean(0)
    w = nib.affines.apply_affine(affine, pts) - c
    J = np.c_[gw, np.cross(w, gw)]                          # translations, then rotations about the centre
    r0 = R[tuple(pts.T)]
    J1 = np.c_[J, r0]                                       # the last column lets the intensity scale vary
    H = np.linalg.inv(J1.T @ J1)
    out, par = np.empty_like(d), np.zeros((d.shape[3], 6))
    grid = np.indices(d.shape[:3]).reshape(3, -1)
    gw_ = affine[:3, :3] @ grid + affine[:3, 3:] - c[:, None]
    M0 = np.eye(4)
    for t in range(d.shape[3]):
        v = sm(d[..., t])
        M = M0.copy()
        for _ in range(12):
            q = Ai[:3, :3] @ (M[:3, :3] @ w.T + M[:3, 3:] + c[:, None]) + Ai[:3, 3:]
            e = ndi.map_coordinates(v, q, order=1, mode="nearest") - r0
            dp = H @ (J1.T @ e)
            a = dp[3:6]
            K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
            U, _, Vt = np.linalg.svd(np.eye(3) + K)
            D = np.eye(4)
            D[:3, :3], D[:3, 3] = U @ Vt, dp[:3]
            M = M @ np.linalg.inv(D)
            if np.abs(dp[:3]).max() < 1e-3 and np.abs(a).max() < 2e-5:
                break
        M0 = M
        q = Ai[:3, :3] @ (M[:3, :3] @ gw_ + M[:3, 3:] + c[:, None]) + Ai[:3, 3:]
        out[..., t] = ndi.map_coordinates(d[..., t], q, order=3, mode="nearest").reshape(d.shape[:3])
        rot = M[:3, :3]
        par[t] = [*M[:3, 3], np.arctan2(rot[2, 1], rot[2, 2]), -np.arcsin(np.clip(rot[2, 0], -1, 1)), np.arctan2(rot[1, 0], rot[0, 0])]
    return out, par


def brain_mask(m):
    s = ndi.gaussian_filter(m, 1)
    h, e = np.histogram(s, 256)
    c = (e[1:] + e[:-1]) / 2
    w, mu = np.cumsum(h), np.cumsum(h * c)
    b = (mu[-1] * w - mu * w[-1]) ** 2 / (w * (w[-1] - w) + 1e-9)
    M = ndi.binary_opening(s > .8 * c[np.argmax(b)], iterations=2)
    lab, n = ndi.label(M)
    M = lab == 1 + np.argmax(ndi.sum(M, lab, range(1, n + 1)))
    return ndi.binary_fill_holes(ndi.binary_closing(np.pad(M, 4), iterations=3)[4:-4, 4:-4, 4:-4])


def _ants(d, a):
    import ants
    z = np.sqrt((a[:3, :3] ** 2).sum(0))
    f = np.diag([-1., -1, 1])
    return ants.from_numpy(np.asarray(d, "f4"), origin=list(f @ a[:3, 3]), spacing=list(z), direction=f @ (a[:3, :3] / z))


def _points(pts_ras, transforms):
    import ants
    import pandas as pd
    p = pd.DataFrame(pts_ras * [-1, -1, 1], columns=["x", "y", "z"])
    q = ants.apply_transforms_to_points(3, p, transforms)
    return q[["x", "y", "z"]].values * [-1, -1, 1]


def standard_to_template(std):
    """Coordinates in MNI152NLin2009cAsym (mm) of every voxel of FSL's 2 mm brain mask."""
    import ants
    fixed = _ants(std["brain"].get_fdata(), std["brain"].affine)
    moving = _ants(std["brain_c"].get_fdata(), std["brain_c"].affine)
    with tempfile.TemporaryDirectory() as tmp:
        r = ants.registration(fixed, moving, "SyN", syn_metric="mattes", reg_iterations=(40, 20, 5), random_seed=1,
                              outprefix=os.path.join(tmp, "t"))
        ijk = np.argwhere(std["mask"].get_fdata() > 0)
        mm = nib.affines.apply_affine(std["mask"].affine, ijk)
        return ijk, _points(mm, r["fwdtransforms"])


def highpass(T, tr=TR, cutoff=100.):
    """FSL's Gaussian-weighted straight-line filter as a matrix: I minus the local linear fit."""
    sig = cutoff / (2 * tr)
    t = np.arange(T)
    S = np.zeros((T, T))
    for i in range(T):
        w = np.exp(-.5 * ((t - i) / sig) ** 2)
        x = t - i
        s0, s1, s2 = w.sum(), (w * x).sum(), (w * x * x).sum()
        S[i] = w * (s2 - s1 * x) / (s0 * s2 - s1 ** 2)
    return np.eye(T) - S


def preprocess(job):
    """One participant: returns brain voxels (float32, time by voxel, grand mean 10,000, smoothed, not yet
    filtered), the mask, motion parameters and, for each voxel of the standard brain, its native position."""
    import ants
    os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"
    name, url, std, tmm, iters = job
    for k in range(4):
        r = requests.get(url, timeout=300)
        if r.ok:
            break
    img = nifti(r.content)
    d = np.asarray(img.dataobj).astype("f4")
    d, par = rigid_align(d, img.affine, d[..., d.shape[3] // 2])
    m = d.mean(3)
    M = brain_mask(m)
    tsnr = float(np.median(m[M] / d[M].std(1)))
    a_img = _ants(m * M, img.affine)
    n4 = ants.n4_bias_field_correction(a_img, mask=_ants(M, img.affine), shrink_factor=2)
    fixed = _ants(std["boldref"].get_fdata() * (std["mask_c"].get_fdata() > 0), std["boldref"].affine)
    fixed3 = ants.resample_image(fixed, (3, 3, 3), False, 0)
    with tempfile.TemporaryDirectory() as tmp:
        g = ants.registration(fixed3, n4, "SyN", syn_metric="CC", syn_sampling=2, reg_iterations=iters, random_seed=1,
                              aff_iterations=(500, 250, 100, 0), aff_shrink_factors=(6, 4, 2, 1),
                              aff_smoothing_sigmas=(3, 2, 1, 0), outprefix=os.path.join(tmp, "r"))
        native = _points(tmm, g["fwdtransforms"])
    vox = nib.affines.apply_affine(np.linalg.inv(img.affine), native).astype("f4")
    zoom = np.sqrt((img.affine[:3, :3] ** 2).sum(0))
    s = 5 / 2.3548 / zoom
    Mi = ndi.binary_dilation(M)
    w = ndi.gaussian_filter(Mi.astype("f4"), s)
    Y = np.empty((d.shape[3], int(Mi.sum())), "f4")
    for t in range(d.shape[3]):
        Y[t] = (ndi.gaussian_filter(d[..., t] * Mi, s) / np.maximum(w, 1e-3))[Mi]
    Y *= 10000 / np.median(Y.mean(0)[M[Mi]])
    mean_w = warp(m[Mi], Mi, vox)
    return name, dict(Y=Y, mask=Mi, brain=M, par=par, vox=vox, mean=mean_w, tsnr=tsnr)


def warp(x, mask, vox, order=1):
    """Values at native brain voxels taken to the standard brain's voxels."""
    v = np.zeros(mask.shape, "f4")
    v[mask] = x
    return ndi.map_coordinates(v, vox.T, order=order, cval=0)


# ---------------------------------------------------------------- first level

def hrf(dt):
    """FSL's double gamma: a gamma of lag 6 s and sd 2.449 s minus a sixth of one of lag 16 s and sd 4 s."""
    t = np.arange(0, 32, dt)
    g = lambda m, s: stats.gamma.pdf(t, (m / s) ** 2, scale=s ** 2 / m)
    h = g(6, 2.449) - g(16, 4) / 6
    return h / h.sum()


def convolve(onsets, durations, amps, T, dt=.05):
    """Events of given duration (s) and amplitude, convolved and sampled at the middle of each volume."""
    n = int(np.ceil(T * TR / dt)) + 1
    x = np.zeros(n)
    for o, du, a in zip(onsets, durations, amps):
        i = int(round(o / dt))
        x[i:min(n, i + max(1, int(round(du / dt))))] += a
    c = np.convolve(x, hrf(dt))[:n]
    return c[np.minimum(((np.arange(T) + .5) * TR / dt).astype(int), n - 1)]


def glm(Y, X, K, contrasts, rho_step=.05):
    """AR(1) prewhitened regression. Y time by voxel. Returns {name: (estimate, variance)} per contrast."""
    X, Y = K @ X, K.astype("f4") @ Y
    X = X / np.maximum(np.abs(X).max(0), 1e-12)
    scale = None
    P = np.linalg.pinv(X)
    R = Y - (X @ (P @ Y)).astype("f4")
    rho = (R[1:] * R[:-1]).sum(0) / np.maximum((R ** 2).sum(0), 1e-12)
    b = np.round(np.clip(rho, -.3, .9) / rho_step).astype(int)
    out = {k: (np.zeros(Y.shape[1], "f4"), np.zeros(Y.shape[1], "f4")) for k in contrasts}
    dof = len(Y) - np.linalg.matrix_rank(X)
    for v in np.unique(b):
        i = np.flatnonzero(b == v)
        r = v * rho_step
        wh = lambda A: np.concatenate([A[:1] * np.sqrt(1 - r * r), A[1:] - r * A[:-1]])
        Xw, Yw = wh(X), wh(Y[:, i])
        G = np.linalg.pinv(Xw.T @ Xw, hermitian=True)
        B = G @ (Xw.T @ Yw)
        s2 = ((Yw - Xw @ B) ** 2).sum(0) / dof
        for k, c in contrasts.items():
            out[k][0][i], out[k][1][i] = c @ B, s2 * (c @ G @ c)
    return out


def design(cols: dict, par):
    """Matrix from named regressors plus motion and a constant, with each regressor's peak kept for rescaling."""
    names = list(cols)
    X = np.c_[np.stack([cols[n] for n in names], 1), par - par.mean(0), np.ones(len(par))]
    return names, X


def fit_subject(S, cols, want):
    """Fit one design to one participant and take each contrast to standard space. Contrasts are in units of
    the regressors as given: `glm` scales columns to a peak of 1, and this undoes it."""
    names, X = design(cols, S["par"])
    K = S["K"]
    peak = np.maximum(np.abs(K @ X).max(0), 1e-12)
    cons = {}
    for k, w in want.items():
        c = np.zeros(X.shape[1])
        for n, v in w.items():
            c[names.index(n)] = v / peak[names.index(n)]
        cons[k] = c
    fit = glm(S["Y"], X, K, cons)
    res = {}
    for k, (b, v) in fit.items():
        res[k] = (warp(b, S["mask"], S["vox"]), np.maximum(warp(v, S["mask"], S["vox"]), 1e-12))
    return res


# ---------------------------------------------------------------- group level

def flame1(B, V):
    """Mixed-effects group mean with between-subject variance at its marginal mode, as FLAME 1. B, V: subjects by
    voxel. Returns Z (from t with n - 1 degrees of freedom) and the standardized residuals."""
    n = len(B)
    sc = B.var(0, ddof=1) + 1e-20
    b, v = B / np.sqrt(sc), V / sc

    def nlp(l):
        w = 1 / (v + np.exp(l))
        m = (w * b).sum(0) / w.sum(0)
        return -.5 * np.log(w).sum(0) + .5 * np.log(w.sum(0)) + .5 * (w * (b - m) ** 2).sum(0)
    g = np.linspace(-9, 1.5, 15)
    f = np.stack([nlp(x) for x in g])
    k = np.clip(f.argmin(0), 1, len(g) - 2)
    lo, hi = g[k - 1], g[k + 1]
    for _ in range(18):                                     # golden section, per voxel
        d = .381966 * (hi - lo)
        a, c = lo + d, hi - d
        left = nlp(a) < nlp(c)
        hi, lo = np.where(left, c, hi), np.where(left, lo, a)
    s2 = np.exp((lo + hi) / 2)
    s2[f.argmin(0) == 0] = np.exp(g[0])
    w = 1 / (v + s2)
    m = (w * b).sum(0) / w.sum(0)
    t = m * np.sqrt(w.sum(0))
    z = np.sign(t) * -stats.norm.ppf(np.maximum(stats.t.sf(np.abs(t), n - 1), 1e-300))
    return z, (b - m) * np.sqrt(w)


def smoothness(R, ijk, shape):
    """Roughness |Lambda|^(1/2) of standardized residuals, as FSL's smoothest, and the FWHM in voxels."""
    R = R - R.mean(0)
    R = R / np.maximum(np.sqrt((R ** 2).sum(0)), 1e-12)
    idx = -np.ones(shape, int)
    idx[tuple(ijk.T)] = np.arange(len(ijk))
    s2 = []
    for ax in range(3):
        nb = ijk.copy()
        nb[:, ax] += 1
        ok = nb[:, ax] < shape[ax]
        j = np.where(ok, idx[tuple(np.minimum(nb, np.array(shape) - 1).T)], -1)
        i = np.flatnonzero(j >= 0)
        r = (R[:, i] * R[:, j[i]]).sum() / (.5 * (R[:, i] ** 2 + R[:, j[i]] ** 2).sum())
        s2.append(-1 / (4 * np.log(r)))
    s2 = np.array(s2)
    return np.prod(s2) ** -.5 / np.sqrt(8), np.sqrt(8 * np.log(2) * s2)


def cluster_p(k, z, V, dlh):
    """Gaussian random field p-value of a cluster of k voxels at threshold z (FSL's cluster, Friston et al. 1994)."""
    Em = V * dlh * (2 * np.pi) ** -2 * (z * z - 1) * np.exp(-z * z / 2)
    beta = (special.gamma(2.5) * Em / (V * stats.norm.sf(z))) ** (2 / 3)
    return -np.expm1(-Em * np.exp(-beta * np.asarray(k, float) ** (2 / 3)))


def group(B, V, ijk, shape, affine, z0=3.1, alpha=.05):
    """FLAME 1 then clusters of both signs. Returns the Z values and a list of significant clusters."""
    z, R = flame1(B, V)
    dlh, fwhm = smoothness(R, ijk, shape)
    out = dict(z=z, fwhm=fwhm, dlh=dlh, clusters=[])
    vol = np.zeros(shape, "f4")
    vol[tuple(ijk.T)] = z
    idx = -np.ones(shape, int)
    idx[tuple(ijk.T)] = np.arange(len(ijk))
    for sign in (1, -1):
        lab, n = ndi.label(sign * vol > z0, structure=np.ones((3, 3, 3)))
        sizes = np.bincount(lab.ravel())[1:]
        for c in range(n):
            p = float(cluster_p(sizes[c], z0, len(ijk), dlh))
            if p < alpha:
                w = np.argwhere(lab == c + 1)
                pk = w[np.argmax(sign * vol[tuple(w.T)])]
                out["clusters"].append(dict(sign=sign, voxels=int(sizes[c]), p=p, zmax=float(sign * vol[tuple(pk)]),
                                            peak=tuple(int(x) for x in nib.affines.apply_affine(affine, pk)),
                                            index=idx[tuple(w.T)]))
    out["clusters"].sort(key=lambda c: -c["voxels"])
    ks = np.arange(1, 3000)
    out["k_min"] = int(ks[cluster_p(ks, z0, len(ijk), dlh) < alpha][0])
    return out
E
cat > $TMPDIR/tf.py <<'E'
import sys,time,os,pickle;sys.path.insert(0,'entries/valdebenito-oyarzo-2024')
for v in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS'):os.environ[v]='1'
import pdm,pdm_fmri as pf,numpy as np,resource
from concurrent.futures import ProcessPoolExecutor
t=time.time();std=pf.load_standard();ijk,tmm=pf.standard_to_template(std);print('std',time.time()-t,len(ijk))
F=pdm.list_files();subs=sys.argv[1].split(',')
jobs=[(s,F[f'sub-{s}/func/sub-{s}_task-pdm_bold.nii.gz']['urls'][0],std,tmm,(40,20,10)) for s in subs]
with ProcessPoolExecutor(4) as ex:
    R=dict(ex.map(pf.preprocess,jobs))
print('pre',time.time()-t)
for s,r in R.items():print(s,r['Y'].shape,'tsnr',round(r['tsnr'],1),'max motion',np.abs(r['par']).max(0).round(3),'cover',(r['mean']>0).mean().round(3))
b=std['brain'].get_fdata()[tuple(ijk.T)]
pickle.dump((ijk,tmm,R),open('pre.pkl','wb'))
print(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
cd $TMPDIR; timeout 400 env/v/bin/python tf.py 01,10,20,31; date -u
```

```
std 26.656673192977905 228483
pre 133.62111854553223
01 (216, 54579) tsnr 61.7 max motion [0.061 0.153 0.193 0.005 0.003 0.004] cover 0.998
10 (221, 53545) tsnr 56.9 max motion [0.05  0.177 0.22  0.006 0.002 0.003] cover 0.997
20 (224, 52170) tsnr 62.0 max motion [0.06  0.14  0.157 0.005 0.001 0.001] cover 0.996
31 (227, 48175) tsnr 63.0 max motion [0.033 0.126 0.215 0.003 0.001 0.001] cover 0.996
0.850164
Fri Jan  1 23:21:37 UTC 2027
Shell cwd was reset to
```

**Agent**

Preprocessing runs at about 17 minutes for all 38 participants. I'll write the model designs and time them on these four before committing to the full run.

**Agent calls Bash**

```bash
cd entries/valdebenito-oyarzo-2024; cat >> pdm_fmri.py <<'E'


# ---------------------------------------------------------------- the paper's designs

DURATIONS, STRUCTURES = ("long", "brief"), ("literal", "modulated")


def trial_values(t, tau):
    """Per trial, what the models use. P_all of the chosen option by Eqs 1 to 3 with tau_b = 0.5, for the
    participant's tau_i, for 0 and for 1; the chosen reward; the prediction errors at feedback."""
    a, pv = t.a.values, t.pv.values * (1 - t.a.values)
    left = t.y.values == 1

    def pall(tt):
        q = (pv + a * .5 * tt) / (1 - a + tt * a)
        return np.where(left, q, 1 - q)
    r = np.where(left, t.o.values, 1 - t.o.values)
    w = t.win.values
    P = pall(tau)
    return dict(on=t.onset.values, rt=t.rt.values, fb=t.fb_onset.values, a=a, amb=(a > 0).astype(float), P=P,
                P0=pall(0.), P1=pall(1.), r=r, win=w, got=w * r, u=np.abs(w - P), ur_c=np.abs(w * r - P * r), ur_d=np.abs(w * r - r))


def _proj(x, z):
    """x with its projection on z removed, both centred in time, as FEAT orthogonalizes."""
    zc = z - z.mean()
    return x - zc * ((x - x.mean()) @ zc) / (zc @ zc)


def _center(x, on):
    return np.where(on > 0, x - x[on > 0].mean(), 0.)


def _resid(x, z, on):
    i = on > 0
    A = np.c_[np.ones(i.sum()), z[i]]
    out = np.zeros(len(x))
    out[i] = x[i] - A @ np.linalg.lstsq(A, x[i], rcond=None)[0]
    return out


def designs(v, T):
    """{(model, duration, structure): (regressors, contrasts)} for one participant."""
    out = {}
    n, one = len(v["on"]), np.ones(len(v["on"]))
    A, N = v["amb"], 1 - v["amb"]
    for dur in DURATIONS:
        d_dec = v["rt"] if dur == "long" else np.full(n, .05)
        d_fb = np.full(n, 3. if dur == "long" else .05)
        D = lambda amp: convolve(v["on"], d_dec, amp, T)
        F = lambda amp: convolve(v["fb"], d_fb, amp, T)
        for st in STRUCTURES:
            lit = st == "literal"
            if lit:
                base = {"Pa": D(v["a"]), "Rw": D(v["r"]), "RT": D(v["rt"]), "Am": D(A)}
                m1 = {"PA": _proj(D(v["P"] * A), base["Pa"]), "PN": _proj(D(v["P"] * N), base["Pa"])}
                p0, p1 = D(v["P0"]), D(v["P1"])
                p0o, p1o = _proj(p0, p1), _proj(p1, p0)
                fx, fc = {}, F
            else:
                base = {"Pa": D(_center(v["a"], A)), "Rw": D(_center(v["r"], one)), "RT": D(_center(v["rt"], one)),
                        "Am": D(A), "dec": D(one), "fb": F(one)}
                m1 = {"PA": D(_resid(v["P"], v["a"], A)), "PN": D(_center(v["P"], N))}
                nA = _center(v["P0"], N)
                p0, p1 = D(_center(v["P0"], A) + nA), D(_center(v["P1"], A) + nA)
                p0o, p1o = D(_resid(v["P0"], v["P1"], A) + nA), D(_resid(v["P1"], v["P0"], A) + nA)
                fx, fc = {"dec": D(one), "fb": F(one)}, None
            out["M1", dur, st] = ({**m1, **base}, {"Rw": {"Rw": 1}, "Pa": {"Pa": 1}, "PA-PN": {"PA": 1, "PN": -1}, "Am": {"Am": 1}})
            out["M2c0", dur, st] = ({"P0": p0o, **base}, {"P0": {"P0": 1}})
            out["M2c1", dur, st] = ({"P1": p1o, **base}, {"P1": {"P1": 1}})
            out["M2d", dur, st] = ({"P0": p0, "P1": p1, **base}, {"P0": {"P0": 1}, "P1": {"P1": 1}})
            for q in ("c", "d"):
                ur = v["ur_" + q]
                if lit:
                    c = {"win": F(v["win"]), "got": F(v["got"]), "uA": F(v["u"] * A), "uN": F(v["u"] * N), "uR": F(ur)}
                else:
                    c = {"win": F(_center(v["win"], one)), "got": F(_center(v["got"], one)), "uA": F(_center(v["u"], A)),
                         "uN": F(_center(v["u"], N)), "uR": F(_center(ur, one)), **fx}
                out["FB" + q, dur, st] = (c, {"win": {"win": 1}, "uA": {"uA": 1}, "uN": {"uN": 1}, "uA-uN": {"uA": 1, "uN": -1},
                                              "uR": {"uR": 1}} if q == "c" else {"uR": {"uR": 1}})
    return out


def first_level(job):
    """All designs for one participant, in standard space (float16 after scaling by 1 keeps memory small)."""
    name, S, v = job
    S = dict(S, K=highpass(len(S["Y"])))
    return name, {(key, c): r for key, (cols, want) in designs(v, len(S["Y"])).items()
                  for c, r in fit_subject(S, cols, want).items()}
E
cat > $TMPDIR/tg.py <<'E'
import sys,time,os,pickle;sys.path.insert(0,'entries/valdebenito-oyarzo-2024')
os.environ['OPENBLAS_NUM_THREADS']='1'
import pdm_fmri as pf,numpy as np,pandas as pd
ijk,tmm,R=pickle.load(open('pre.pkl','rb'));d=pd.read_pickle('d.pkl')
t=time.time();s='01';v=pf.trial_values(d[d['sub']==s],1.5)
n,r=pf.first_level((s,R[s],v));print(len(r),time.time()-t)
X=pf.designs(v,216)
for k in X: 
    c=np.stack(list(X[k][0].values()),1);c=pf.highpass(216)@c;c/=np.abs(c).max(0);print(k,list(X[k][0]),'cond',round(np.linalg.cond(c),1))
for k,(b,w) in r.items():print(k,'max|t|',np.abs(b/np.sqrt(w)).max().round(1))
# clock
import nibabel as nib
std=pf.load_standard();j=std['juelich'].get_fdata()[tuple(ijk.T)];V1=np.isin(j,[81,82]);print('V1 n',V1.sum())
for s in R:
    S=R[s];T=len(S['Y']);K=pf.highpass(T);e=d[d['sub']==s]
    ts=np.array([pf.warp(y,S['mask'],S['vox'][V1]).mean() for y in S['Y']]);ts=K@ts
    out=[]
    for sh in np.arange(-10,10.1,1):
        x=K@np.c_[pf.convolve(e.onset-1+sh,np.full(40,1.),np.ones(40),T),pf.convolve(e.onset+sh,e.rt,np.ones(40),T),pf.convolve(e.fb_onset+sh,np.full(40,3.),np.ones(40),T)]
        b=np.linalg.lstsq(x,ts,rcond=None)[0];out.append(1-((ts-x@b)**2).sum()/(ts**2).sum())
    print(s,np.round(out,2),np.arange(-10,11)[np.argmax(out)])
E
cd $TMPDIR; timeout 250 env/v/bin/python tg.py; date -u
```

```
56 9.204066038131714
('M1', 'long', 'literal') ['PA', 'PN', 'Pa', 'Rw', 'RT', 'Am'] cond 27.7
('M2c0', 'long', 'literal') ['P0', 'Pa', 'Rw', 'RT', 'Am'] cond 10.4
('M2c1', 'long', 'literal') ['P1', 'Pa', 'Rw', 'RT', 'Am'] cond 10.5
('M2d', 'long', 'literal') ['P0', 'P1', 'Pa', 'Rw', 'RT', 'Am'] cond 13.7
('FBc', 'long', 'literal') ['win', 'got', 'uA', 'uN', 'uR'] cond 6.4
('FBd', 'long', 'literal') ['win', 'got', 'uA', 'uN', 'uR'] cond 4.8
('M1', 'long', 'modulated') ['PA', 'PN', 'Pa', 'Rw', 'RT', 'Am', 'dec', 'fb'] cond 7.5
('M2c0', 'long', 'modulated') ['P0', 'Pa', 'Rw', 'RT', 'Am', 'dec', 'fb'] cond 5.3
('M2c1', 'long', 'modulated') ['P1', 'Pa', 'Rw', 'RT', 'Am', 'dec', 'fb'] cond 5.2
('M2d', 'long', 'modulated') ['P0', 'P1', 'Pa', 'Rw', 'RT', 'Am', 'dec', 'fb'] cond 7.1
('FBc', 'long', 'modulated') ['win', 'got', 'uA', 'uN', 'uR', 'dec', 'fb'] cond 12.2
('FBd', 'long', 'modulated') ['win', 'got', 'uA', 'uN', 'uR', 'dec', 'fb'] cond 11.7
('M1', 'brief', 'literal') ['PA', 'PN', 'Pa', 'Rw', 'RT', 'Am'] cond 26.7
('M2c0', 'brief', 'literal') ['P0', 'Pa', 'Rw', 'RT', 'Am'] cond 9.9
('M2c1', 'brief', 'literal') ['P1', 'Pa', 'Rw', 'RT', 'Am'] cond 9.9
('M2d', 'brief', 'literal') ['P0', 'P1', 'Pa', 'Rw', 'RT', 'Am'] cond 12.2
('FBc', 'brief', 'literal') ['win', 'got', 'uA', 'uN', 'uR'] cond 6.6
('FBd', 'brief', 'literal') ['win', 'got', 'uA', 'uN', 'uR'] cond 4.8
('M1', 'brief', 'modulated') ['PA', 'PN', 'Pa', 'Rw', 'RT', 'Am', 'dec', 'fb'] cond 8.1
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -e "s/subs=sys.argv\[1\].split(',')/subs=sorted({n[4:6] for n in F if n.endswith('bold.nii.gz')})/" -e "s/pre.pkl/preall.pkl/" -e "s/^for s,r in R.items():print.*/for s,r in R.items():print(s,r['Y'].shape,round(r['tsnr'],1),np.abs(r['par']).max(0).round(2)[:3],(r['mean']>0).mean().round(3))/" tf.py > tfa.py; env/v/bin/python tfa.py; date -u; free -g | head -2
```

```
std 26.437275409698486 228483
pre 1046.1550934314728
01 (216, 54579) 61.7 [0.06 0.15 0.19] 0.998
03 (224, 46592) 45.9 [0.14 0.77 0.76] 0.998
05 (217, 50807) 49.8 [0.11 0.37 1.08] 0.994
06 (226, 44268) 58.9 [0.05 0.16 0.26] 0.997
08 (213, 41465) 54.8 [0.13 0.72 0.36] 0.998
09 (228, 48312) 59.8 [0.07 0.13 0.76] 0.997
10 (221, 53545) 56.9 [0.05 0.18 0.22] 0.997
11 (225, 47779) 49.3 [0.18 0.45 1.55] 0.998
12 (220, 45548) 47.4 [0.1  0.3  0.52] 0.998
13 (233, 52435) 52.0 [0.08 0.32 0.42] 0.995
14 (258, 47311) 46.1 [0.17 0.48 1.71] 0.997
15 (245, 38310) 28.5 [0.43 2.42 0.8 ] 0.997
16 (220, 52411) 57.5 [0.07 0.11 0.3 ] 0.997
18 (241, 50698) 59.2 [0.05 0.22 0.32] 0.997
20 (224, 52170) 62.0 [0.06 0.14 0.16] 0.996
21 (221, 57139) 59.6 [0.08 0.15 0.35] 0.997
22 (219, 40940) 57.2 [0.36 0.34 0.53] 0.998
23 (225, 45878) 67.6 [0.05 0.16 0.2 ] 0.998
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/valdebenito-oyarzo-2024; cat >> pdm_fmri.py <<'E'


# ---------------------------------------------------------------- regions and judging

def regions(std, ijk):
    """Masks over the standard brain voxels, from the Harvard-Oxford and Juelich maximum probability maps (25%).
    The atlases have no midcingulate label: it is taken as Harvard-Oxford cingulate and paracingulate cortex with
    y from -22 to 30 and z above 20 mm, which contains the paper's peak (-8, 18, 44). That is a choice of this entry."""
    at = lambda k: np.rint(std[k].get_fdata()[tuple(ijk.T)]).astype(int)
    c, s, j = at("cort"), at("sub"), at("juelich")
    x, y, z = nib.affines.apply_affine(std["mask"].affine, ijk).T
    L, R = x < 0, x > 0
    ips, spl = np.isin(j, range(1, 7)), (c == 18) | np.isin(j, [69, 70, 73, 74, 77, 78, 79, 80])
    par = ips | spl | np.isin(c, [18, 19, 20, 21])
    r = {"accumbens L": s == 11, "accumbens R": s == 21, "IPS L": ips & L, "IPS R": ips & R, "dPPC L": spl & L, "dPPC R": spl & R,
         "IPS or SPL L": (ips | spl) & L, "IPS or SPL R": (ips | spl) & R, "parietal L": par & L, "parietal R": par & R,
         "S1 L": (c == 17) & L, "SMA": c == 26, "MCC": np.isin(c, [28, 29, 30]) & (y >= -22) & (y <= 30) & (z > 20),
         "striatum L": np.isin(s, [5, 6, 11]), "striatum R": np.isin(s, [16, 17, 21]), "V1": np.isin(j, [81, 82])}
    r["striatum"] = r["striatum L"] | r["striatum R"]
    r["dPPC"] = spl
    return r


def reaches(res, region, peaks=(), sign=1, coords=None):
    """Voxels of significant clusters of one sign inside a region, and whether one covers a listed peak (mm)."""
    n = sum(int(region[c["index"]].sum()) for c in res["clusters"] if c["sign"] == sign)
    hit = any((np.abs(coords[c["index"]] - p).max(1) < 1.5).any() for c in res["clusters"] if c["sign"] == sign for p in peaks)
    return n, hit
E
cat > $TMPDIR/grp.py <<'E'
import sys,time,os,pickle;sys.path.insert(0,'entries/valdebenito-oyarzo-2024')
os.environ['OPENBLAS_NUM_THREADS']='1'
import pdm,pdm_fmri as pf,numpy as np,pandas as pd,nibabel as nib,warnings
warnings.filterwarnings('ignore')
from concurrent.futures import ProcessPoolExecutor
t0=time.time();d=pd.read_pickle('d.pkl');D=pdm.jags_data(d)
if not os.path.exists('tau.pkl'):
    sd=pdm.seed_of('fig2d-tau-i-above-one')
    R=pdm.run_jobs({f:('tau',f,D,sd,False) for f in('methods','code')});pickle.dump(R,open('tau.pkl','wb'))
R=pickle.load(open('tau.pkl','rb'))
for f in R:print(f,{k:round(float(v),3) for k,v in pdm.summ(R[f]['mu.tau'],1.).items()},'part mean',R[f]['tau'].mean().round(2),pdm.fit_stats('tau',f,R[f],D))
tau=np.median(R['methods']['tau'],(0,1));print('tau',np.sort(tau).round(2),time.time()-t0)
ijk,tmm,S=pickle.load(open('preall.pkl','rb'));std=pf.load_standard()
subs=sorted(S)
for i,s in enumerate(subs):
    e=d[d['sub']==s];T=len(S[s]['Y'])*pf.TR
    if e.fb_onset.max()+3>T:print('beyond scan',s,T,e.onset.max(),(e.onset>T).sum())
def FL(i):
    s=subs[i];return pf.first_level((s,S[s],pf.trial_values(d[d['sub']==s],tau[i])))
with ProcessPoolExecutor(4) as ex: L=dict(ex.map(FL,range(38)))
print('first level',time.time()-t0)
cover=np.stack([S[s]['mean']>0 for s in subs]).all(0);print('group mask',cover.sum(),cover.mean())
iv=ijk[cover];aff=std['mask'].affine;shape=std['mask'].shape
def G(k):
    return k,pf.group(np.stack([L[s][k][0][cover] for s in subs]),np.stack([L[s][k][1][cover] for s in subs]),iv,shape,aff)
keys=list(L[subs[0]])
with ProcessPoolExecutor(4) as ex: RES=dict(ex.map(G,keys))
print('group',time.time()-t0)
reg={k:v[cover] for k,v in pf.regions(std,ijk).items()}
pickle.dump((RES,cover,reg),open('res.pkl','wb'))
for k in keys:
    r=RES[k];print(k,'fwhm',r['fwhm'].round(1),'kmin',r['k_min'],'zrange',r['z'].min().round(1),r['z'].max().round(1))
    for c in r['clusters'][:7]:
        print('   ','+-'[c['sign']<0],c['voxels'],'p%.1e'%c['p'],round(c['zmax'],2),c['peak'],{n:int(m[c['index']].sum()) for n,m in reg.items() if m[c['index']].sum()>0 and n not in('parietal L','parietal R','V1','dPPC','striatum')})
E
cd $TMPDIR; env/v/bin/python grp.py > grp.log 2>&1; date -u; wc -c grp.log; head -c 24000 grp.log
```

```
Fri Jan  1 23:40:38 UTC 2027
2086 grp.log
Traceback (most recent call last):
  File "/tmp/claude-1001/grp.py", line 3, in <module>
    import pdm,pdm_fmri as pf,numpy as np,pandas as pd,nibabel as nib,warnings
  File "entries/valdebenito-oyarzo-2024/pdm.py", line 46, in <module>
    import pandas as pd
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/pandas/__init__.py", line 46, in <module>
    from pandas.core.api import (
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/pandas/core/api.py", line 46, in <module>
    from pandas.core.groupby import (
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/pandas/core/groupby/__init__.py", line 1, in <module>
    from pandas.core.groupby.generic import (
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/pandas/core/groupby/generic.py", line 62, in <module>
    from pandas.core.frame import DataFrame
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/pandas/core/frame.py", line 150, in <module>
    from pandas.core.generic import NDFrame
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/pandas/core/generic.py", line 123, in <module>
    from pandas.core.methods.describe import describe_ndframe
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/pandas/core/methods/describe.py", line 38, in <module>
[... 12 more lines not kept]
```

**Agent**

The script name clashed with Python's built-in `grp` module. I'll rename it and rerun.

**Agent calls Bash**

```bash
cd $TMPDIR; mv grp.py grpan.py; env/v/bin/python grpan.py > grp.log 2>&1; date -u; wc -c grp.log; head -c 26000 grp.log
```

```
Fri Jan  1 23:50:01 UTC 2027
11543 grp.log
methods {'mean': 1.209, 'lo': 0.011, 'hi': 2.219, 'p': 0.747, 'rhat': 1.001} part mean 2.06 {'DIC': np.float64(1494.867025179004), 'LOOIC': np.float64(1448.7703067206305), 'deviance': np.float64(1351.157993123997), 'sd': np.float64(16.953408628061037), 'high_k': 12}
code {'mean': 1.819, 'lo': 1.247, 'hi': 2.481, 'p': 0.001, 'rhat': 1.008} part mean 1.82 {'DIC': np.float64(1512.007293669365), 'LOOIC': np.float64(1453.2322778633816), 'deviance': np.float64(1363.5400990567002), 'sd': np.float64(17.231784272829366), 'high_k': 16}
tau [0.17 0.49 0.95 0.96 1.09 1.1  1.1  1.22 1.3  1.31 1.41 1.42 1.47 1.5
 1.56 1.59 1.61 1.64 1.66 1.67 1.74 1.85 1.87 1.96 1.96 2.17 2.26 2.31
 2.37 2.44 2.47 2.79 2.85 2.87 2.91 3.11 3.17 3.19] 183.57320284843445
beyond scan 40 369.07 455.0414 8
first level 339.94641399383545
group mask 225554 0.9871806655199731
group 558.9815981388092
(('M1', 'long', 'literal'), 'Rw') fwhm [4.  3.9 3.8] kmin 87 zrange -3.5 5.7
    + 3172 p4.9e-30 4.77 (26, -72, -10) {}
    + 2743 p3.4e-27 5.31 (-24, 0, 48) {'IPS L': 278, 'dPPC L': 237, 'IPS or SPL L': 439, 'S1 L': 858}
    + 1337 p1.5e-16 5.09 (0, 22, 48) {'SMA': 380, 'MCC': 652}
    + 776 p2.8e-11 4.79 (34, 4, 58) {}
    + 666 p4.1e-10 5.68 (-12, 12, 2) {'accumbens L': 47, 'striatum L': 482}
    + 583 p3.4e-09 4.46 (52, -18, 36) {'IPS R': 128, 'dPPC R': 293, 'IPS or SPL R': 315}
    + 494 p3.8e-08 4.92 (12, 14, -2) {'accumbens R': 26, 'striatum R': 330}
(('M1', 'long', 'literal'), 'Pa') fwhm [4.1 4.  3.9] kmin 91 zrange -3.2 3.6
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/valdebenito-oyarzo-2024; python3 - <<'E'
s=open('pdm_fmri.py').read()
s=s.replace('''common parametric design: it adds a constant regressor for the decisions and one for the feedback of
all trials and centres each modulator over the trials it applies to. The paper does not say which.
"""''','''common parametric design: it adds a constant regressor for the decisions and one for the feedback of
all trials and centres each modulator over the trials it applies to. "joint" enters the raw decision
regressors of Eq 20 (or 21) and the raw feedback regressors in one fit, so that each phase is estimated
with the other accounted for. The paper does not say which. Adopted: "literal" for the decision models,
whose equations are printed in full, and "joint" for the feedback model, of which the Methods list only
"regressors of interest" and whose events follow the decisions by a few seconds.
"""''')
s=s.replace('DURATIONS, STRUCTURES = ("long", "brief"), ("literal", "modulated")','DURATIONS, STRUCTURES = ("long", "brief"), ("literal", "modulated", "joint")')
s=s.replace('''            lit = st == "literal"
''','''            lit = st != "modulated"
''')
a=s.index('            out["M1", dur, st] = (');b=s.index('    return out\n\n\ndef first_level')
s=s[:a]+'''            fb = {}
            for q in ("c", "d"):
                ur = v["ur_" + q]
                if lit:
                    fb[q] = {"win": F(v["win"]), "got": F(v["got"]), "uA": F(v["u"] * A), "uN": F(v["u"] * N), "uR": F(ur)}
                else:
                    fb[q] = {"win": F(_center(v["win"], one)), "got": F(_center(v["got"], one)), "uA": F(_center(v["u"], A)),
                             "uN": F(_center(v["u"], N)), "uR": F(_center(ur, one)), **fx}
            add = fb["c"] if st == "joint" else {}
            dec = {**m1, **base} if st == "joint" else {}
            out["M1", dur, st] = ({**m1, **base, **add}, {"Rw": {"Rw": 1}, "Pa": {"Pa": 1}, "PA-PN": {"PA": 1, "PN": -1}, "Am": {"Am": 1}})
            out["M2c0", dur, st] = ({"P0": p0o, **base, **add}, {"P0": {"P0": 1}})
            out["M2c1", dur, st] = ({"P1": p1o, **base, **add}, {"P1": {"P1": 1}})
            out["M2d", dur, st] = ({"P0": p0, "P1": p1, **base, **add}, {"P0": {"P0": 1}, "P1": {"P1": 1}})
            out["FBc", dur, st] = ({**fb["c"], **dec}, {"win": {"win": 1}, "uA": {"uA": 1}, "uN": {"uN": 1},
                                                        "uA-uN": {"uA": 1, "uN": -1}, "uR": {"uR": 1}})
            out["FBd", dur, st] = ({**fb["d"], **dec}, {"uR": {"uR": 1}})
'''+s[b:]
s=s.replace("                fx, fc = {}, F\n","                fx = {}\n").replace('fx, fc = {"dec": D(one), "fb": F(one)}, None','fx = {"dec": D(one), "fb": F(one)}')
s=s.replace('in standard space (float16 after scaling by 1 keeps memory small)','in standard space')
s+='''

# ---------------------------------------------------------------- connectivity and trial signals

def sphere(centre, coords, radius=8.):
    return ((coords - np.asarray(centre, float)) ** 2).sum(1) <= radius ** 2


def roi_series(S, region):
    """High-pass filtered mean signal of a region given over the standard brain's voxels, in percent of the mean."""
    vox = S["vox"][region]
    vol = np.zeros(S["mask"].shape, "f4")
    ts = np.zeros(len(S["Y"]))
    for t, y in enumerate(S["Y"]):
        vol[S["mask"]] = y
        ts[t] = ndi.map_coordinates(vol, vox.T, order=1).mean()
    return highpass(len(ts)) @ ts / ts.mean() * 100


def deconvolve(ts, dt=.1, ridge=.1):
    """Ridge estimate of the neural signal behind a BOLD series on a cosine basis (after Gitelman et al. 2003)."""
    T = len(ts)
    n = int(np.ceil(T * TR / dt))
    k = np.arange(T)
    C = np.cos(np.pi * (np.arange(n)[:, None] + .5) * k / n)
    H = np.apply_along_axis(lambda c: np.convolve(c, hrf(dt))[:n], 0, C)
    at = np.minimum(((np.arange(T) + .5) * TR / dt).astype(int), n - 1)
    X = H[at]
    w = np.linalg.solve(X.T @ X + ridge * np.trace(X.T @ X) / T * np.eye(T), X.T @ (ts - ts.mean()))
    return C @ w, dt


def ppi(job):
    """Interaction of a seed's signal with ambiguity minus no ambiguity at feedback, added to the seed and the
    regressors of the joint feedback model. Readings: seed, raw or deconvolved signal, feedback duration."""
    name, S, v, seeds = job
    T = len(S["Y"])
    S = dict(S, K=highpass(T))
    D = designs(v, T)
    out = {}
    sgn = 2 * v["amb"] - 1
    for sd, region in seeds.items():
        ts = roi_series(S, region)
        ne, dt = deconvolve(ts)
        for dur in DURATIONS:
            d_fb = np.full(len(sgn), 3. if dur == "long" else .05)
            cols = dict(D["FBc", dur, "joint"][0])
            psy = convolve(v["fb"], d_fb, sgn, T)
            box = np.zeros(len(ne))
            for o, du, a in zip(v["fb"], np.maximum(d_fb, dt), sgn):
                i = int(round(o / dt))
                box[i:i + max(1, int(round(du / dt)))] = a
            at = np.minimum(((np.arange(T) + .5) * TR / dt).astype(int), len(ne) - 1)
            inter = {"raw": (ts - ts.mean()) * psy, "deconvolved": np.convolve(ne * box, hrf(dt))[:len(ne)][at]}
            for how, x in inter.items():
                out[sd, how, dur] = fit_subject(S, {"ppi": x, "seed": ts, "psy": psy, **cols}, {"ppi": {"ppi": 1}})["ppi"]
    return name, out


def trial_signals(job):
    """A region's signal at each decision: (a) one GLM with a regressor per decision and one for all feedback;
    (b) the mean signal from 4 to 6 s after the options' onset. Trials that the scan does not cover are NaN."""
    name, S, v, rois = job
    T = len(S["Y"])
    K = highpass(T)
    n = len(v["on"])
    X = np.stack([convolve(v["on"][i:i + 1], v["rt"][i:i + 1], [1.], T) for i in range(n)]
                 + [convolve(v["fb"], np.full(n, 3.), np.ones(n), T)], 1)
    X = K @ np.c_[X, S["par"] - S["par"].mean(0), np.ones(T)]
    inside = v["on"] + 6 < T * TR
    out = {}
    for r, region in rois.items():
        ts = roi_series(S, region)
        b = np.linalg.lstsq(X[:, np.abs(X).max(0) > 1e-9], ts, rcond=None)[0]
        full = np.zeros(X.shape[1])
        full[np.abs(X).max(0) > 1e-9] = b
        tt = (np.arange(T) + .5) * TR
        w = np.array([np.interp(o + np.arange(4, 6.01, .25), tt, ts).mean() for o in v["on"]])
        out[r, "a"], out[r, "b"] = np.where(inside, full[:n], np.nan), np.where(inside, w, np.nan)
    return name, out
'''
open('pdm_fmri.py','w').write(s)
E
cat > $TMPDIR/g2.py <<'E'
import sys,time,os,pickle;sys.path.insert(0,'entries/valdebenito-oyarzo-2024')
os.environ['OPENBLAS_NUM_THREADS']='1'
import pdm,pdm_fmri as pf,numpy as np,pandas as pd,nibabel as nib,warnings
warnings.filterwarnings('ignore')
from concurrent.futures import ProcessPoolExecutor
t0=time.time();d=pd.read_pickle('d.pkl')
tau=np.median(pickle.load(open('tau.pkl','rb'))['methods']['tau'],(0,1))
ijk,tmm,S=pickle.load(open('preall.pkl','rb'));std=pf.load_standard();subs=sorted(S)
_,cover,reg=pickle.load(open('res.pkl','rb'));iv=ijk[cover];aff=std['mask'].affine;shape=std['mask'].shape
xyz=nib.affines.apply_affine(aff,ijk)
V={s:pf.trial_values(d[d['sub']==s],tau[i]) for i,s in enumerate(subs)}
D0=pf.designs
def only(v,T):return {k:x for k,x in D0(v,T).items() if k[2]=='joint'}
seeds={'h':pf.sphere((30,-44,40),xyz),'g':pf.sphere((30,-44,40),xyz)&pf.sphere((32,-44,42),xyz)}
rois={'parietal':pf.sphere((14,-66,58),xyz)|pf.sphere((32,-44,42),xyz),'MCC':pf.sphere((-8,18,44),xyz)}
def one(s):
    pf.designs=only;a=pf.first_level((s,S[s],V[s]))[1];pf.designs=D0
    return s,a,pf.ppi((s,S[s],V[s],seeds))[1],pf.trial_signals((s,S[s],V[s],rois))[1]
with ProcessPoolExecutor(4) as ex: L=list(ex.map(one,subs))
print('fits',time.time()-t0);A={}
for s,a,p,t in L:
    for k,v in {**a,**{('PPI',)+k:v for k,v in p.items()}}.items():A.setdefault(k,[]).append((v[0][cover],v[1][cover]))
def G(k):return k,pf.group(np.stack([x[0] for x in A[k]]),np.stack([x[1] for x in A[k]]),iv,shape,aff)
with ProcessPoolExecutor(4) as ex: RES=dict(ex.map(G,list(A)))
print('group',time.time()-t0)
for k,r in RES.items():
    print(k,'kmin',r['k_min'],r['z'].min().round(1),r['z'].max().round(1))
    for c in r['clusters'][:8]:
        print('   ','+-'[c['sign']<0],c['voxels'],'p%.1e'%c['p'],round(c['zmax'],2),c['peak'],{n:int(m[c['index']].sum()) for n,m in reg.items() if m[c['index']].sum()>0 and n not in('parietal L','parietal R','V1','dPPC','striatum')})
pickle.dump({s:t for s,a,p,t in L},open('sig.pkl','wb'))
for roi in rois:
  for h in 'ab':
    e=d.copy();e['b']=np.concatenate([t[roi,h] for s,a,p,t in L]);e['b']=e.groupby('sub').b.transform(lambda x:(x-x.mean())/x.std())
    e=e[~e.tie&e.b.notna()];o=np.ones(len(e))
    for re_,Z in (('c',np.c_[o]),('d',np.c_[o,e.amb])):
        f=pdm.fit_glmm(e.major,np.c_[o,e.amb,e.b,e.b*e.amb],e['sub'],Z=Z,names=['1','amb','b','b:amb']);g=pdm.fit_glmm(e.major,np.c_[o,e.amb,e.b],e['sub'],Z=Z)
        print(roi,h,re_,f['df_resid'],f['table'][['beta','se','p']].round(3).values.tolist(),'LR',round(2*(f['loglik']-g['loglik']),2))
E
cd $TMPDIR; env/v/bin/python g2.py > g2.log 2>&1; date -u; head -c 22000 g2.log
```

```
Fri Jan  1 23:55:49 UTC 2027
fits 139.05782413482666
group 283.43002939224243
(('M1', 'long', 'joint'), 'Rw') kmin 80 -3.8 5.6
    + 946 p7.1e-14 4.91 (-46, -24, 38) {'IPS L': 285, 'dPPC L': 302, 'IPS or SPL L': 481, 'S1 L': 250}
    + 667 p8.0e-11 4.62 (2, 22, 42) {'SMA': 122, 'MCC': 427}
    + 639 p1.7e-10 5.58 (-26, -4, 50) {'S1 L': 106}
    + 501 p8.3e-09 4.91 (34, 2, 58) {}
    + 350 p9.2e-07 4.53 (52, -66, 0) {}
    + 334 p1.6e-06 4.92 (-12, 12, 0) {'accumbens L': 25, 'striatum L': 241}
    + 296 p5.8e-06 4.19 (34, -42, 58) {'IPS R': 92, 'dPPC R': 261, 'IPS or SPL R': 270}
    + 228 p7.0e-05 4.35 (56, 12, 10) {}
(('M1', 'long', 'joint'), 'Pa') kmin 88 -3.2 3.6
(('M1', 'long', 'joint'), 'PA-PN') kmin 85 -3.6 3.0
(('M1', 'long', 'joint'), 'Am') kmin 90 -3.5 3.4
(('M2c0', 'long', 'joint'), 'P0') kmin 76 -2.7 3.4
(('M2c1', 'long', 'joint'), 'P1') kmin 77 -3.3 3.2
(('M2d', 'long', 'joint'), 'P0') kmin 75 -2.8 3.2
(('M2d', 'long', 'joint'), 'P1') kmin 78 -3.9 4.7
    + 1195 p8.2e-17 4.66 (-22, -66, 46) {'IPS L': 84, 'dPPC L': 646, 'IPS or SPL L': 662, 'S1 L': 45}
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/clk.py <<'E'
import sys,os,pickle;sys.path.insert(0,'entries/valdebenito-oyarzo-2024')
os.environ['OPENBLAS_NUM_THREADS']='1'
import pdm_fmri as pf,numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor
d=pd.read_pickle('d.pkl');ijk,tmm,S=pickle.load(open('preall.pkl','rb'));std=pf.load_standard();subs=sorted(S)
j=np.rint(std['juelich'].get_fdata()[tuple(ijk.T)]).astype(int);z=ijk[:,2]*2-72
M={'V1':np.isin(j,[81,82]),'M1L':np.isin(j,[47,49])&(z>35)&(z<65),'M1R':np.isin(j,[48,50])&(z>35)&(z<65)}
sh=np.arange(-9,9.1,.75)
def f(s):
    e=d[d['sub']==s];T=len(S[s]['Y']);K=pf.highpass(T);o={}
    R={k:pf.roi_series(S[s],m) for k,m in M.items()}
    one=np.ones(40)
    def r2(y,cols):
        x=K@np.stack(cols,1);b=np.linalg.lstsq(x,y,rcond=None)[0];return 1-((y-x@b)**2).sum()/(y**2).sum()
    o['V1']=[r2(R['V1'],[pf.convolve(e.onset-1+q,e.rt+1,one,T),pf.convolve(e.fb_onset+q,3*one,one,T)]) for q in sh]
    o['M1L']=[r2(R['M1L'],[pf.convolve(e.onset+e.rt+q,.1*one,one,T)]) for q in sh]
    w=(2*e.y-1).values
    lat=R['M1R']-R['M1L'];o['lat']=[];o['latb']=[]
    for q in sh:
        x=K@pf.convolve(e.onset+e.rt+q,.1*one,w,T);o['lat'].append(np.corrcoef(x,lat)[0,1])
    return [o['V1'],o['M1L'],o['lat']]
with ProcessPoolExecutor(4) as ex: A=np.array(list(ex.map(f,subs)))
for i,n in enumerate(['V1 R2','M1L R2','M1 R-L x choice r']):
    m=A[:,i].mean(0);print(n);print(dict(zip(sh.round(2).tolist(),m.round(3).tolist())));print(' peak at',sh[m.argmax()],' per subject',np.sort(sh[A[:,i].argmax(1)]))
i0=np.argmin(abs(sh));l=A[:,2,i0];print('lat at 0: mean r',l.mean(),'n>0',(l>0).sum())
E
cd $TMPDIR; env/v/bin/python clk.py; date -u
```

```
V1 R2
{-9.0: 0.055, -8.25: 0.061, -7.5: 0.066, -6.75: 0.066, -6.0: 0.064, -5.25: 0.06, -4.5: 0.057, -3.75: 0.058, -3.0: 0.064, -2.25: 0.074, -1.5: 0.087, -0.75: 0.095, 0.0: 0.096, 0.75: 0.089, 1.5: 0.076, 2.25: 0.064, 3.0: 0.057, 3.75: 0.058, 4.5: 0.067, 5.25: 0.079, 6.0: 0.088, 6.75: 0.091, 7.5: 0.086, 8.25: 0.075, 9.0: 0.064}
 peak at 0.0  per subject [-9.   -7.5  -5.25 -5.25 -3.75 -3.   -3.   -2.25 -1.5  -1.5  -0.75 -0.75
 -0.75 -0.75  0.    0.    0.    0.75  0.75  0.75  0.75  1.5   3.    3.
  3.75  4.5   5.25  5.25  6.75  6.75  6.75  6.75  6.75  7.5   8.25  8.25
  9.    9.  ]
M1L R2
{-9.0: 0.021, -8.25: 0.023, -7.5: 0.025, -6.75: 0.026, -6.0: 0.025, -5.25: 0.022, -4.5: 0.02, -3.75: 0.021, -3.0: 0.027, -2.25: 0.035, -1.5: 0.041, -0.75: 0.043, 0.0: 0.041, 0.75: 0.035, 1.5: 0.029, 2.25: 0.027, 3.0: 0.031, 3.75: 0.041, 4.5: 0.05, 5.25: 0.052, 6.0: 0.047, 6.75: 0.037, 7.5: 0.026, 8.25: 0.018, 9.0: 0.016}
 peak at 5.25  per subject [-9.   -5.25 -4.5  -3.   -3.   -2.25 -1.5  -1.5  -0.75  0.    0.    0.75
  0.75  0.75  0.75  2.25  2.25  3.    3.    3.    3.    3.75  3.75  3.75
  4.5   4.5   5.25  5.25  5.25  5.25  5.25  5.25  6.    6.75  7.5   7.5
  7.5   9.  ]
M1 R-L x choice r
{-9.0: 0.01, -8.25: 0.008, -7.5: 0.007, -6.75: 0.007, -6.0: 0.007, -5.25: 0.004, -4.5: 0.006, -3.75: 0.008, -3.0: 0.013, -2.25: 0.018, -1.5: 0.024, -0.75: 0.031, 0.0: 0.037, 0.75: 0.042, 1.5: 0.046, 2.25: 0.047, 3.0: 0.045, 3.75: 0.041, 4.5: 0.035, 5.25: 0.029, 6.0: 0.023, 6.75: 0.017, 7.5: 0.013, 8.25: 0.009, 9.0: 0.006}
 peak at 2.25  per subject [-9.   -9.   -9.   -9.   -9.   -8.25 -8.25 -8.25 -6.   -6.   -5.25 -4.5
 -2.25  0.    0.    0.75  0.75  1.5   1.5   1.5   2.25  2.25  3.75  3.75
  3.75  5.25  5.25  6.    6.75  6.75  6.75  7.5   8.25  9.    9.    9.
  9.    9.  ]
lat at 0: mean r 0.0368951277457786 n>0 24
Fri Jan  1 23:56:22 UTC 2027
[... 1 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

User message (verbatim essentials; the single task message):

> You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory. Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough.
>
> Target: paper doi:10.1371/journal.pbio.3002452, "The parietal cortex has a causal role in ambiguity computations in humans", on OPENNEURO:ds004917. A reader has written the claims file in `claims/valdebenito-oyarzo-2024.yaml` from the paper, and a second reader has checked it. The paper's full text is under `paper/`: read it to understand the claims. The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.0.1, DOI 10.18112/openneuro.ds004917.v1.0.1) anonymously, as docs/archives/openneuro.md says: list them by POSTing to https://openneuro.org/crn/graphql the query snapshot(datasetId: "ds004917", tag: "1.0.1") { files(recursive: true) { filename size annexed id urls } }, and open each file at its urls[0], which is pinned to that snapshot, with pandas (sep="\t" for TSV) or fsspec, reading into memory. The dataset is BIDS: start from dataset_description.json, README, participants.tsv and the *_events.tsv files and JSON sidecars, and read only the parts of large recordings or images a claim needs. **Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot.** Use a pinned published version of each dataset and record in the notebook header why you chose it.
>
> Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. **Do not commit or push: the workflow commits your changes.**
>
> Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53209763642". Date 2027-01-01.
>
> Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper.
>
> Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise.
>
> Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset").
>
> Time: this run started at 22:32 UTC and is stopped at 03:32 UTC, 5 h 00 min after it started; work not recorded by then is lost. Check the clock with `date -u` between steps. At 02:47 UTC stop analysing and finish, as docs/protocol.md says under "Author", "Time": record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks.

Repeated system-side instruction during the run (system turns, not user): make slow commands finish sooner, run independent slow parts in parallel in one tool call, still run every check, don't overload the machine or make results less reliable; keep the user updated with short progress notes; don't delete things not created without looking; ask authorization when normally needed.

Other standing constraints (system prompt): default to the sandbox; use `$TMPDIR` (=/tmp/claude-1001) for temp files, not /tmp directly; do not use `dangerouslyDisableSandbox` unless a sandbox failure is evident; never include user's name/project/email in requests to outside services; use they/them for people; untrusted downloads in own dir; no git commits. Do not put Claude's own writing speed into reports except if estimating own time.

## 2. Key Technical Concepts / protocol points to satisfy
- Protocol version **pilot-21**. Entry = `entries/valdebenito-oyarzo-2024/` with `entry.yaml`, `requirements.in`, lock, notebooks (no outputs), helpers, `README.md`. Record = `attempts/valdebenito-oyarzo-2024-01.yaml` (schema_version 3; see fouke-2025-01 format: id, datasets[archive,id,version,doi,relation], paper, date, entry, provenance, inputs[what,source], outcomes[claim,outcome,blocked_by,notebook,output,measured,notes,deviations,assumed,seed_sensitive], findings[kind,about,severity,statement?,notebook,output,versions...]). CHECK exact findings field names in schemas/attempt.schema.json and the end of attempts/fouke-2025-01.yaml.
- entry.yaml format (fouke): schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[path,title,runtime_minutes], helpers[], related[{id: openneuro:ds004917/1.0.1, relation: uses_data},{id: doi:10.1371/journal.pbio.3002452, relation: reproduces}], `python` recorded by lock. **Needs Python 3.12** (antspyx has no cp313 wheel; set `python: "3.12"` in entry.yaml before `lock`; lock uses `python_of(entry_dir)`, default 3.13).
- Notebook parts: header (paper, dataset+version+why pinned, text claims came from, file `id`s read, claims table), `sanity`-tagged data-check cell, `finding-<name>` tagged cells (with plots for critical/major), one section per tested claim with cells tagged `claim:<id>`, quoting the claim, numbers printed, plot, breakdown by participant, dropped counts, short conclusion starting "**Result: ...**", summary table. Checker requires dataset id and version named in notebook or helper; notebooks without outputs; a `sanity` cell in every notebook; every claim has exactly one outcome.
- If any outcome is not/partially reproduced, README and notebook summary must include: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Seeds: `zlib.crc32(b"valdebenito-oyarzo-2024/<claim id>")`, plus +1000,+2000,+3000,+4000; notes give range; `seed_sensitive: true` if outcomes differ.
- Each notebook < 60 min; runner 16 GB, 4 CPUs. Set OPENBLAS threads to 1. Protocol says if OPENBLAS_CORETYPE set, also OPENBLAS_L2_SIZE="2048" (I do not set coretype).
- Author may only add `kind: link` claims to the claims file (and decides what comes from outside: I planned to set `data: with_inputs` on claims that need the OSF rewards, without changing statement/expected/criterion; report this). Questions to readers go to `questions/valdebenito-oyarzo-2024.yaml` (see questions/README.md and an example for format).

## 3. Files and Code Sections

### Created in the repo (by me)
- `entries/valdebenito-oyarzo-2024/pdm.py` (behaviour helper, working): `list_files(version)`, `fetch`, `load_events(files)` → {(sub,'func'|'eeg'): df}, `trials_of(ev)`, `load_osf()` (reads RData in memory, MD5 check), `link(osf, events)`, `fmri_table(events, osf, links)` → df with sub,onset,rt,response,a,pv,p,fb_onset,win,trial,o,y,amb,major,tie,s; `fit_glmm(y,X,group,Z,names,starts)` → table(beta,se,z,p,se_rx,p_rx), loglik, df_resid, ranef, singular, aic, groups; `wilcoxon(x)`→(p,V,n); `jags_code(model, form)`, `MODELS=(logit,null,tau,tau_b,Wr,pe_ac,pe_ad,pe_bc,pe_bd,disc_a,disc_b)`, forms "methods"/"code"; `jags_data(d, y=None)`; `run_jobs({key:(model,form,data,seed,short)}, workers=4, chains=3)` (short = 1 chain, burn 2000, 6000 samples thin 6; full = 3 chains, adapt 1000, burn 10000, 10000 thin 10) returning `mu.<par>` arrays (chains,draws) and participant arrays (chains,draws,subj); `predict`, `loglik`, `looic`, `fit_stats` (DIC, LOOIC, deviance, sd, high_k), `hdi`, `p_mcmc`, `rhat`, `summ`; `seed_of(claim)`.
  - Methods form: logistic of t1*(U−t0), truncation T(0,), mu uniform(0.01,100); code form: t0+t1*U, no truncation, mu.alpha U(0.1,5), sigma.alpha U(0.001,1), mu.gamma U(0.1,10), mu.tau U(0,100); tau_b code form omits beta_0, kappa≤30; Wr code form multiplies by Pa, mu.alpha U(0.8,1.2).
- `entries/valdebenito-oyarzo-2024/pdm_fmri.py` (fMRI helper, working): `load_standard()`, `standard_to_template(std)`→(ijk,tmm) (~26 s), `preprocess((sub,url,std,tmm,(40,20,10)))`, `warp`, `highpass`, `hrf`, `convolve`, `glm` (AR1), `fit_subject`, `flame1`, `smoothness`, `cluster_p`, `group(B,V,ijk,shape,affine)`, `trial_values(t,tau)`, `designs(v,T)` keys (model M1/M2c0/M2c1/M2d/FBc/FBd, duration long/brief, structure literal/modulated/joint), `first_level((sub,S,v))`, `regions(std,ijk)`, `reaches(res,region,peaks,sign,coords)`, `sphere`, `roi_series`, `deconvolve`, `ppi((sub,S,v,seeds))`, `trial_signals((sub,S,v,rois))`. Docstring lists departures from FEAT and adopted structures. STD urls use TemplateFlow versionIds and FSL gitlab tags (data_standard 2208.0, data_atlases 2103.0). `glm` has an unused `scale = None` line (could be removed).
- Nothing pre-existing in the repo was modified. No claims/attempts/questions file written yet.

### Temp/dev files in $TMPDIR (/tmp/claude-1001)
env/v (py3.12 venv: requests pandas nibabel scipy numba jax numpyro nilearn statsmodels arviz mne matplotlib pyjags 2.4.0 antspyx 0.6.3 nbformat pyyaml jsonschema), files.json, ev.pkl, d.pkl (fMRI trial table), osf/ (scripts, m.RData), preall.pkl (ijk,tmm,S for all 38 subjects preprocessed), tau.pkl (tau fits methods+code, seed of fig2d-tau-i-above-one), res.pkl (RES for literal/modulated, cover, reg), sig.pkl, grp.log, g2.log, scripts grpan.py and g2.py (templates for the fMRI notebook). These are dev caches only; the notebook must stream everything itself.

### requirements.in needs
requests, pandas, numpy, scipy, matplotlib, nibabel, antspyx, pyjags, ipykernel (check fouke's requirements.in for what the runner needs).

## 4. Errors and fixes
- pyproject: antspyx build fails on 3.13 → use Python 3.12.
- RData not parseable by `rdata` → regex on JAGS text dump inside the decompressed workspace (in pdm.load_osf).
- All T1w/T2w URLs 404 (NoSuchVersion) in 1.0.1 and in 1.0.0 → I did NOT look for other versions or unversioned keys (user forbade; images possibly withdrawn for privacy); EPI normalised directly to fMRIPrep boldref template. FSL MNI152_T1_2mm_b0 is only a mask, so not usable.
- SyN at 2 mm took 7 min → 3 mm target, CC radius 2, (40,20,10): 60 s, r≈0.865 with template.
- NITRC atlas downloads blocked by bot page → FSL gitlab raw files.
- Script named grp.py shadowed stdlib → renamed grpan.py.
- A Bash sandbox glitch once (`config.worktree.lock`), simply retried.

## 5. Checks run and results
**Dataset facts (1.0.1, 876 files, 40.2 GB; newest version; 1.0.0 is the other):** 53 participants; 38 func (paper 39 scanned, n=38 behaviour), 24 EEG, 9 both (05,14,21,23,24,30,36,37,44, as paper); ages 18 to 31 (paper 18 to 45); func events 40 trials each (20 ambiguity; sub-32 has no Pa 0.8 trial); 71 equal-share trials (1449 non-tied of 1520, matching code's df). BOLD 74x74x38, 2.97x2.97x4.02 mm (paper says 3x3x3), TR 2.21 s, 167 (sub-40) to 258 volumes.
Findings so far:
1. EEG `response` column holds the reaction time (equal to rt in all trials) in 23 of 24 EEG participants; only sub-44 has 1/2 choices; .vmrk markers have no choice code. Same in 1.0.0 (column "responce"; verified by eye for sub-53, loop to verify all crashed on column name). Critical or major (labels: column described as choice but holds RT; blocks all TMS behaviour/EEG claims) with a plot.
2. Rewards (payoffs) are in no events file (code 9 marks payoff screen but no values). Major.
3. All 52 T1w + 52 T2w NIfTIs unreadable in both snapshots (404 NoSuchVersion). Major.
4. sub-40 BOLD ends at 369 s while the last decision is at 455 s; 8 trials after the scan's end. Major/minor.
5. EEG missing trials: sub-39 234 trials (235 feedback), sub-44 191 trials, sub-48 200 trials (paper 240 each). EEG rt −99 in some trials of sub-37, sub-42.
6. events.json: response levels listed "{0, 1}" but values 1/2; code 40 not described in Levels, EEG code 80 undocumented; duration "milliseconds" but value 1. README says "submission to Scientific Data". README OSF links: OSF raw-data components 43ya7 (BEHAVIOR), 68mtw (EEG), 86r3g (MRI), r24wt are empty (so replication sample data are not public); claims file's OSF DOI "G2EA3" resolves to an unrelated node title "Differences in cortical processing of facial emotions in broader autism phenotype" (README gives 10.17605/OSF.IO/ZD3G7): paper/claims DOI issue worth reporting; 2 EEG participants lack electrodes/coordsystem; sub-42 has no MRI. Channels 31/32 unnamed in vhdr.
OSF yptue has scripts + model_fMRI_23082022.RData (osf.io/download/vmz4r, md5 e21460357ed87b8864a784eef348ca41).

**Link check:** all 38 workspace participants match one BIDS subject with 40/40 trials on (a,pv) and 40/40 on choice (next best ≤8). Rewards always opposed to visible share.

**Behaviour (validated vs loglik printed in authors' script):**
- rates: no ambiguity 0.655 (ties kept) / 0.728 (ties excluded); ambiguity 0.511; Wilcoxon p 3.1e-5, 0.72, 8.7e-5.
- Pm: LL −868.6 (match), df 1444, intercept 1.172 (se .191), amb −1.125 (z −7.10).
- P2: LL −851.8 (match), df 1440, a −3.296 (se .659, z −5.0); P3: LL −854.4 (match), a −2.046.
- glm.model1: LL −744.9 (authors −745.4), df 1493; pv 13.26 (1.57), o 6.54 (1.27), pv:a −16.00 (2.32), o:a −3.21 (1.60) p=.045 (paper −2.9, p .06; se_rx p .021) → fig2d-ambiguity-spares-reward-weight: mixed model finds it, Bayesian does not (b4 ≈ −0.17) → partially_reproduced by the criterion; note the better optimum.
- Spearman fig2b not yet computed (rates per participant × degree>0, ties excluded; expected −0.25, df 187).
**JAGS (short smoke test, all models ran; predict gives deviances consistent with S1):** logit 6.79/1.29/−3.87/−0.17/1.84, DIC 1557 LOOIC 1516; null methods DIC 1750 LOOIC 1705; code tau_b 0.51, Wr code 0.51; PE: bp negative (≈ −2 to −5) under preceding-any-trial readings (ac, bc) and positive (≈ +1.3 to 1.6) under ambiguity-only (ad, bd) → readings differ; adopted ac (participant's tau_i, any preceding trial; "in the subsequent trial", Methods uPE-P_all with participant tau_i); discount models fit as well or better (disc_b DIC ~1462, LOOIC ~1431; disc_a DIC ~1500–1505) so tau-i-beats-discount-model likely not reproduced.
**Full fits of tau model:** methods form mu.tau 1.209, HDI 0.011 to 2.219, p .747, rhat 1.001, participants' mean 2.06, DIC 1494.9, LOOIC 1448.8; code form 1.819, HDI 1.247 to 2.481, p .001, DIC 1512.0 (paper 1510), LOOIC 1453.2 (paper 1453.3). Criterion makes Methods form primary → fig2d-tau-i-above-one not_reproduced under it, code variant reproduces printed values exactly. Plan: apply criterion as written, show code variant, record `code_mismatch` finding (Methods' truncation/priors vs deposited code; published values come from code form) + question for authors, and add a reader question in questions/ for fig2d-tau-i-above-one (S1 Table values stem from the code form, which the claims file makes a variant).
**JAGS speed (ms/iter):** logit 4.5, null 5.2, tau 6.4, tau_b 7.8, Wr 7.0, pe_* 10–11, disc_a 5.9, disc_b 2.2; full fit ≈ ms×21000×3 chains core-time.

**fMRI (38 subjects, tau_i = participants' posterior medians from the methods form):** preprocessing 17.5 min total on 4 procs, ~1 GB/proc, tSNR 28–68, motion max 2.4 mm (sub-15, sub-43), coverage ≥0.994, group mask 225,554 voxels (98.7%); first level ~2.6 min, group ~3.7 min; joint+PPI+signals fits 139 s, group 144 s. Cluster minimum 76–98 voxels (S2 Table ≈ 89). Clock check with V1 on 4 subjects: best shift −2, 4, 1, −1 s (noisy; do group average in notebook).
Group results (positive clusters unless noted):
- Rw, literal long (adopted): (−12,12,2) 666 vox with accumbens L 47 and (12,14,−2) 494 vox accumbens R 26 → ventral striatum bilateral, reproduced; brief literal: none in striatum; modulated: none; joint long: L only ( −12,12,0; accumbens L 25; more clusters may exist beyond the 8 printed).
- Pa: no positive cluster under any reading (Am positive in right dPPC under modulated) → not reproduced.
- P_all[A>nA]: no cluster under any reading → not reproduced.
- P0 (tau=0): none under any reading → underestimated-uncertainty not reproduced.
- P1 (tau=1): literal long joint-entry (M2d) clusters: L parietal/S1 L (797 IPS/SPL, 505 S1) and R parietal (28,−64,46; 279 SPL R), no SMA/MCC/striatum seen in first 7; M2c1: none; brief: none; joint long M2d: L and R parietal, S1 L → objective-uncertainty: at most 2 of 5 regions → not reproduced; right-parietal-only-underestimation not reproduced.
- Feedback (adopted structure: joint, fixed before seeing its results): Win: no positive striatal cluster under any reading (literal negative) → not reproduced. uA: positive only in parietal (12,−62,62), (−26,−60,66), (38,−42,52), none in MCC → not reproduced; uN none; uA−uN positive large bilateral parietal, MCC? (check MCC counts; none shown for joint) → prediction-error-mcc-both-conditions: contrast none in MCC but neither condition has a cluster (criterion gap: "partially when contrast none and one condition lacks the cluster"; both lack → treat as not reproduced, note it).
- uR (claim of absence, reading c decides): joint long has negative clusters (286 vox etc.), joint brief none for c; modulated long none; → not reproduced under adopted long, differs by duration reading.
- PPI (seeds: 8 mm spheres at S2 peaks since no cluster found; h = (30,−44,40), g = intersection with (32,−44,42)): no positive clusters under any of 8 readings (negative MCC/striatum L for raw long) → not reproduced.
- Parietal BOLD × ambiguity (ROI spheres (14,−66,58)+(32,−44,42)): a/c 0.079 p .54, a/d .079, b/c −.034, b/d −.035; LR ≤0.38 → not reproduced (ambiguity −1.09, parietal alone n.s.). df 1435 (8 sub-40 trials dropped).
- MCC (sphere (−8,18,44)): interaction 0.04–0.05, p .68–.75 in all readings → reproduced (absence).

## 6. All user messages
- Only the one task message quoted in section 1 (with its constraints). No later user messages.

## 7. Pending Tasks / planned outcomes
60 claims in claims file (plus a link claim to add, e.g. `osf-reward-link`, kind: link, data with_inputs; check claims schema for link fields). Planned:
- Tested from dataset alone: fig2a ×3, fig2b.
- Tested with OSF rewards (add `data: with_inputs`, depends_on the link claim): logit-probability-and-reward-weights, fig2d-ambiguity-lowers-probability-weight, fig2d-ambiguity-spares-reward-weight, fig2c-tau-i-model-fits-best, fig2d-tau-i-above-one, fig2e, fig2d-no-laterality-bias, fig2d-no-reward-bias, fig2d-prediction-error-lowers-tau-i, feedback-valency-no-effect-on-tau-i, tau-i-beats-discount-model, figs2-tau-i-recovery, figs3-simulated-tau-i-consequences, and all fMRI claims (fig3a ×6 incl. right-parietal-only and objective-uncertainty, fig3b-win, fig3b-prediction-error-mcc, prediction-error-mcc-both-conditions, no-reward-prediction-error-activity, fig3b-ips-connectivity, parietal-bold-attenuates-shift, mcc-bold-no-effect-on-shift).
- Blocked data_missing: figs1-replication-* (7; OSF component 43ya7 empty; could stay `elsewhere` in claims file but data are not public), all TMS behaviour/model claims (choices missing in 23/24; fig4b ×2, parietal-tms-ambiguity-degree, ips-ppc-tms-no-difference-behavior, ips-and-ppc-tms-each-modulate, parietal-tms-lowers-probability-weight, parietal-tms-spares-reward-weight, parietal-tms-no-change-in-earnings (win half can be shown with GLMM on last 20 trials per run, claim stays blocked as reward missing), fig4c, tms-tau-i-model-fits-best, tms-spares-other-parameters, ips-and-ppc-tms-each-raise-tau-i, ips-ppc-tms-no-difference-tau-i, tms-spares-feedback-influence), all EEG claims fig5a ×2, fig5b, fig5c, fig6a ×2, fig6b, fig6c (regressors need chosen option and reward; FEM/Brainstorm sources also need T1).

Steps:
1. Build notebooks (suggested): `behavior.ipynb` (data checks, findings, link claim, GLMMs, logit Bayes, null/tau/tau_b/Wr, blocked list), a models notebook for PE + discount, a recovery/simulation notebook (grid 0,0.5,1,1.5,2,3; other parameters at posterior means; readings a/b of success; PPE/RPE readings), `fmri.ipynb`. CPU-wall estimates: main methods fits 21 min, code variants (null,tau,tau_b,Wr,pe_ac,disc_a,disc_b) 12 min, 4 extra seeds as single short chains 12 min, recovery 10+6+1.5+2 min, fMRI ~30 min; total ≈95–100 min, so the full `entry.py all` must start by about 00:55 UTC (latest finish 02:47). Any edit to the entry triggers a full rerun, so dry-run each notebook first with shortened settings (monkeypatched, e.g. short chains, cached preall.pkl).
2. Cut further if short of time (fewer variants/seeds), recording it.
3. Write entry.yaml, requirements.in, README.md, attempts/valdebenito-oyarzo-2024-01.yaml, questions/valdebenito-oyarzo-2024.yaml, edit claims file (link claim + `data` fields only).
4. `python tools/entry.py lock entries/valdebenito-oyarzo-2024`, then `all`, inspect executed notebooks in `executed/valdebenito-oyarzo-2024/`, extract each plot to $TMPDIR and view it, confirm conclusions vs numbers, then `python tools/entry.py handover entries/valdebenito-oyarzo-2024`.
5. `methods_unavailable` findings (about paper) asking authors: PE model equation and preceding-trial definition; discount model formulation; fMRI smoothing/event durations/GLM structure/baseline; PPI seed; BOLD trial signal extraction. `paper_inconsistency` findings from claims header (S2 PPI list identical to Win; S3 0.497 vs 0.66; etc.). docs/design.md not yet read (protocol asked for context; README partially read).
6. Final report in the format requested.

Protocol-unclear points noted so far for the report: author's right to set `data:` when rewards come from the authors' OSF workspace; five-seed rule for MCMC is costly, handled with short single chains; Methods-form vs code-form when expected values come from the code; criterion gap when both conditions lack an MCC cluster; fallback ROI/seed when the group map has no cluster; "no files to disk" vs ANTs temp transforms; unreadable files in a pinned snapshot; lock's default Python 3.13 vs package wheels.

## 8. Current Work
Just finished (23:55:49 UTC) the dev run of g2.py (joint structure, PPI, trial-signal GLMMs) with results above. All helper functions work end to end; next was writing the notebooks.

## 9. Optional Next Step
Check `date -u`, then write the notebooks (generator script producing .ipynb with nbformat), dry-run them quickly with shortened settings, then lock and run. Directly in line with the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)... Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98192805-ae69-43c5-b577-6c1c97ed8ab7.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The scanner clock holds: V1's group-average response peaks at a shift of 0 s. Next I'm re-reading the formats so I can write the notebooks.

**Agent calls Bash**

```bash
date -u; wc -c claims/valdebenito-oyarzo-2024.yaml docs/protocol.md; cat entries/valdebenito-oyarzo-2024/pdm.py
```

```
Fri Jan  1 23:57:45 UTC 2027
131615 claims/valdebenito-oyarzo-2024.yaml
 53984 docs/protocol.md
185599 total
"""Loading, mixed models and cognitive models for OPENNEURO:ds004917 (behaviour).

Valdebenito-Oyarzo et al. (2024), PLOS Biology, doi:10.1371/journal.pbio.3002452.

The BIDS events give, per trial, the hidden proportion `a`, the visible share of the left option
`pv`, the choice (`response`, 1 left and 2 right, fMRI files only), the reaction time and the
feedback. They do not give the rewards. The rewards come from the authors' own R workspace,
model_fMRI_23082022.RData (OSF component yptue), which stores the data they passed to JAGS. It is
read into memory and checked against its MD5.

Where the methods come from:

- Simple measures and mixed models: fmri_paper_V2_OSF.R (OSF yptue, file qut7d, 2023-04-04), as the
  claims file gives them. `fit_glmm` maximises the Laplace approximation of the likelihood, which is
  what lme4's glmer does by default. Standard errors come from the Hessian of the deviance, as in
  glmer.
[... 520 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/valdebenito-oyarzo-2024/pdm_fmri.py; cat $TMPDIR/grpan.py $TMPDIR/g2.py
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98192805-ae69-43c5-b577-6c1c97ed8ab7/tool-results/bn769mvm1.txt

Preview (first 2KB):
"""fMRI of OPENNEURO:ds004917: preprocessing, first-level and group models, cluster inference.

Valdebenito-Oyarzo et al. (2024), PLOS Biology, doi:10.1371/journal.pbio.3002452. The paper used FSL
(Methods, Functional MRI data), which cannot be installed from a Python lock file. This module follows
the steps of FSL's FEAT with its defaults, as the claims file assumes: rigid motion correction to the
middle volume, 5 mm smoothing, 100 s high-pass filter, double gamma response, prewhitened first
level, FLAME 1 at the group level, and clusters at Z > 3.1 with Gaussian random field p-values.

Departures from FEAT, all stated in the attempt record:

- Registration. Every T1w and T2w image of the snapshot is unreadable, so the mean EPI is registered
  straight to an EPI template (fMRIPrep's boldref in MNI152NLin2009cAsym, TemplateFlow) with ANTs SyN,
  and on to FSL's MNI152 2 mm brain with one template-to-template SyN. The paper registered to the
  2 mm standard with FSL's nonlinear algorithm.
- Prewhitening is AR(1) per voxel (coefficients in steps of 0.05), not FILM's Tukey taper.
- Smoothing is a Gaussian within the brain mask, not SUSAN. Motion correction is a least-squares
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/valdebenito-oyarzo-2024.yaml | head -c 60000
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98192805-ae69-43c5-b577-6c1c97ed8ab7/tool-results/btwss7yb4.txt

Preview (first 2KB):
# Claims for Valdebenito-Oyarzo et al. (2024) PLOS Biology, "The parietal cortex has a causal role
# in ambiguity computations in humans", doi:10.1371/journal.pbio.3002452.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC10824459, JATS flattened),
# main text, Methods and legends; S1 Table (fMRI behavioural models), S2 Table (fMRI clusters),
# S3 Table (TMS behavioural models); the two peer review response files (s007, s008). The flattened
# text drops Eqs 4, 6, 8 and 10 to 19; they were read from the publisher's XML of the same article.
# Figures 2, 5 and 6 were viewed on the publisher's site for signs, windows and printed p values.
# S1 to S3 Figs were read from their legends only.
#
# Code read: OSF zd3g7, component yptue "Scripts for Behavior" (files dated 2023-04-04):
# fmri_paper_V2_OSF.R, plots_.R, HDIofMCMC.r and the JAGS models Modelo_logic_bayesiano.txt,
# Modelo_cognitivo_bayesiano_tau_null / _tau_ih_bi / _tau_ih_bi_bias_l / _tau_ih_bi_bias_rew.txt.
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s)[:14000])
E
ls schemas entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; tail -c 5000 attempts/fouke-2025-01.yaml; head -c 5000 attempts/fouke-2025-01.yaml
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import yaml,sys
c=yaml.safe_load(open('claims/valdebenito-oyarzo-2024.yaml'))
print({k:v for k,v in c.items() if k!='claims'})
for q in c['claims']:
    if sys.argv[1]=='list': print(q['id'],q.get('data'),q.get('kind'),sorted(set(q)-{'id','statement','criterion'}))
    elif q['id'] in sys.argv[2:]:
        print('=====',q['id']);[print(' ',k,':',v) for k,v in q.items() if k!='id']
E
cat $TMPDIR/cl.py 2>/dev/null; P=$TMPDIR/env/v/bin/python; $P $TMPDIR/show.py list
```

```
{'schema_version': 2, 'paper': 'doi:10.1371/journal.pbio.3002452', 'checks': [{'date': datetime.date(2027, 1, 1), 'kind': 'agent', 'model': 'claude-opus-5-6', 'ready': True, 'changes': ['Read against the full text, S1 to S3 Tables, both response files, the OSF scripts and models (yptue), the publisher\'s equations and Figures 2, 5 and 6. The one value the checker does not find, 5e-7, is printed "5-e7" in the Results.', 'Opening comment, added the titles of the other OSF components, which hold raw data of the paper, and three more places where the paper disagrees with itself.', 'logit-probability-and-reward-weights, the note on the misprint in Eq 19 named the wrong missing term; it is Rw:Pa.', 'fig2d-no-reward-bias, S1 Table lists the parameter as Er and has another row called Wr whose interval excludes zero; noted, so that the wrong row is not compared.', "fig3a-objective-uncertainty-regions, the p < 1e-10 is the legend's for four regions and not for the midcingulate cortex or the striatum; said so under about.", 'fig3b-ips-connectivity, the legend of Figure 3 gives a different seed from the Results; added as a reading.', 'parietal-bold-attenuates-shift and mcc-bold-no-effect-on-shift, the treatment of equal-share trials was not given; added from the code, and the printed d.f. fit it.', 'parietal-tms-ambiguity-degree, ips-ppc-tms-no-difference-behavior and ips-and-ppc-tms-each-modulate, added that the printed d.f. support excluding equal-share trials.', 'figs1-replication-ambiguity-degree, the criterion followed the fMRI sample in excluding equal-share trials, but the printed d.f. imply all 3,000 trials; both are now readings.', 'parietal-tms-lowers-probability-weight and parietal-tms-spares-reward-weight, the criterion used a two-sided p_MCMC, but the means and SDs in S3 Table show one-sided values for this model; the one-sided value now decides. The scaling of the regressors was not named as open; added with readings.', 'parietal-tms-spares-reward-weight, a signif
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
P=$TMPDIR/env/v/bin/python; $P $TMPDIR/show.py s fig2a-choose-higher-probability-no-ambiguity fig2a-chance-under-ambiguity fig2a-lower-under-ambiguity fig2b-rate-falls-with-ambiguity logit-probability-and-reward-weights fig2d-ambiguity-lowers-probability-weight fig2d-ambiguity-spares-reward-weight fig2c-tau-i-model-fits-best fig2d-tau-i-above-one fig2d-no-laterality-bias fig2d-no-reward-bias | head -c 28000; sed -n 1,20p claims/fouke-2025.yaml; grep -n -B2 -A25 "kind: link" claims/fouke-2025.yaml | head -50; grep -n -A8 '"data"\|with_inputs\|depends_on' schemas/claims.schema.json | head -60
```

```
{'schema_version': 2, 'paper': 'doi:10.1371/journal.pbio.3002452', 'checks': [{'date': datetime.date(2027, 1, 1), 'kind': 'agent', 'model': 'claude-opus-5-6', 'ready': True, 'changes': ['Read against the full text, S1 to S3 Tables, both response files, the OSF scripts and models (yptue), the publisher\'s equations and Figures 2, 5 and 6. The one value the checker does not find, 5e-7, is printed "5-e7" in the Results.', 'Opening comment, added the titles of the other OSF components, which hold raw data of the paper, and three more places where the paper disagrees with itself.', 'logit-probability-and-reward-weights, the note on the misprint in Eq 19 named the wrong missing term; it is Rw:Pa.', 'fig2d-no-reward-bias, S1 Table lists the parameter as Er and has another row called Wr whose interval excludes zero; noted, so that the wrong row is not compared.', "fig3a-objective-uncertainty-regions, the p < 1e-10 is the legend's for four regions and not for the midcingulate cortex or the striatum; said so under about.", 'fig3b-ips-connectivity, the legend of Figure 3 gives a different seed from the Results; added as a reading.', 'parietal-bold-attenuates-shift and mcc-bold-no-effect-on-shift, the treatment of equal-share trials was not given; added from the code, and the printed d.f. fit it.', 'parietal-tms-ambiguity-degree, ips-ppc-tms-no-difference-behavior and ips-and-ppc-tms-each-modulate, added that the printed d.f. support excluding equal-share trials.', 'figs1-replication-ambiguity-degree, the criterion followed the fMRI sample in excluding equal-share trials, but the printed d.f. imply all 3,000 trials; both are now readings.', 'parietal-tms-lowers-probability-weight and parietal-tms-spares-reward-weight, the criterion used a two-sided p_MCMC, but the means and SDs in S3 Table show one-sided values for this model; the one-sided value now decides. The scaling of the regressors was not named as open; added with readings.', 'parietal-tms-spares-reward-weight, a signif
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
P=$TMPDIR/env/v/bin/python; $P $TMPDIR/show.py s fig2e-weights-correlate-with-tau-i fig2e fig2d-prediction-error-lowers-tau-i feedback-valency-no-effect-on-tau-i tau-i-beats-discount-model figs2-tau-i-recovery figs3-simulated-tau-i-consequences | head -c 29000
```

```
{'schema_version': 2, 'paper': 'doi:10.1371/journal.pbio.3002452', 'checks': [{'date': datetime.date(2027, 1, 1), 'kind': 'agent', 'model': 'claude-opus-5-6', 'ready': True, 'changes': ['Read against the full text, S1 to S3 Tables, both response files, the OSF scripts and models (yptue), the publisher\'s equations and Figures 2, 5 and 6. The one value the checker does not find, 5e-7, is printed "5-e7" in the Results.', 'Opening comment, added the titles of the other OSF components, which hold raw data of the paper, and three more places where the paper disagrees with itself.', 'logit-probability-and-reward-weights, the note on the misprint in Eq 19 named the wrong missing term; it is Rw:Pa.', 'fig2d-no-reward-bias, S1 Table lists the parameter as Er and has another row called Wr whose interval excludes zero; noted, so that the wrong row is not compared.', "fig3a-objective-uncertainty-regions, the p < 1e-10 is the legend's for four regions and not for the midcingulate cortex or the striatum; said so under about.", 'fig3b-ips-connectivity, the legend of Figure 3 gives a different seed from the Results; added as a reading.', 'parietal-bold-attenuates-shift and mcc-bold-no-effect-on-shift, the treatment of equal-share trials was not given; added from the code, and the printed d.f. fit it.', 'parietal-tms-ambiguity-degree, ips-ppc-tms-no-difference-behavior and ips-and-ppc-tms-each-modulate, added that the printed d.f. support excluding equal-share trials.', 'figs1-replication-ambiguity-degree, the criterion followed the fMRI sample in excluding equal-share trials, but the printed d.f. imply all 3,000 trials; both are now readings.', 'parietal-tms-lowers-probability-weight and parietal-tms-spares-reward-weight, the criterion used a two-sided p_MCMC, but the means and SDs in S3 Table show one-sided values for this model; the one-sided value now decides. The scaling of the regressors was not named as open; added with readings.', 'parietal-tms-spares-reward-weight, a signif
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#\|^- \*\*\|Plots\|finding-\|seed" docs/protocol.md | head -120
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
127:     If it cannot change the outcome (a plotting bin, a random seed), use a
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
346:     plotting bin, a random seed) takes a standard choice, said to be one.
374:### 2. Check the data against its description
391:`finding-<short-name>`, that loads only what it needs and prints the values
398:Where a plot can show the problem, draw one in the same cell ("Plots",
402:### 3. Write the entry
408:- **Stream the data** from the archive, at a pinned version of the dataset
411:- **Compute every result from the data.** No embedded numbers, arrays or
413:- **Take every random seed from the claim.** Do not choose one. The seed of a
416:  second generator for the same claim adds 1 to the seed, a third adds 2. Two
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 320,372p docs/protocol.md; sed -n 374,700p docs/protocol.md
```

```
a window, a threshold, what a measure is compared with), take it from the
   paper: the main text, the Methods, the legends, the supplement or the code
   it links. Search all of them, and where they disagree, follow the order of
   reader, step 2. Record each detail taken as a deviation that quotes or
   cites the passage, and cite it too in the notebook or the helper, so that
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
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
P=$TMPDIR/env/v/bin/python; cat > $TMPDIR/show2.py <<'E'
import yaml,sys,re
c=yaml.safe_load(open('claims/valdebenito-oyarzo-2024.yaml'))
ids=[q['id'] for q in c['claims']]
a,b=int(sys.argv[1]),int(sys.argv[2])
for q in c['claims'][a:b]:
    t=q['criterion']
    print('=====',q['id'],'| dep',q.get('depends_on'));print(' S:',q['statement']);print(' Q:',q.get('quote'));print(' E:',q.get('expected'));print(' C:',t[:int(sys.argv[3])])
E
$P $TMPDIR/show2.py 0 4 2500; $P $TMPDIR/show2.py 23 29 3500
```

```
===== fig2a-no-ambiguity-prefers-probability | dep None
 S: Without ambiguity, participants chose the option with the highest objective probability more often than chance (rate 0.65).
 Q: participants favored the option with the highest objective probability without ambiguity (no-ambiguity condition, rate = 0.65; Wilcoxon test, n = 38, p = 3e-5
 E: [{'quantity': 'mean rate of choosing the highest probability, no ambiguity', 'value': 0.65, 'tolerance': 0.065}, {'quantity': 'logit mixed model intercept', 'value': 1.17, 'tolerance': 0.35}]
 C: A choice counts as the highest probability when the chosen side has the larger visible share (MayorP in fmri_paper_V2_OSF.R). Trials whose two options have equal visible shares are not addressed in the text. The readings are (a) as the code's per-condition rates do, kept and counted as not choosing the highest probability; (b) excluded, as the code does for its mixed models and its rates per ambiguity degree. Rate per participant over no-ambiguity trials, averaged over participants; Wilcoxon signed-rank test of the rates against 0.5 (code). Mixed model: MayorP ~ ambiguity dummy + (1 + ambiguity dummy | participant), binomial, equal-share trials excluded (simpleModel_Pm in the code, d.f. 1444). Reproduced when the rate is within tolerance under one reading, the Wilcoxon test has p < 0.05 with the rate above 0.5, and the intercept is positive with p < 0.05 and within tolerance. Partially reproduced when both tests hold and a value is outside tolerance.
===== fig2a-ambiguity-no-preference | dep None
 S: Under ambiguity the preference for the highest objective probability disappeared (rate 0.51, not different from chance).
 Q: This preference disappeared in the ambiguity condition (rate = 0.51, Wilcoxon test, n = 38, p = 0.6)
 E: [{'quantity': 'mean rate of choosing the highest probability, ambiguity', 'value': 0.51, 'tolerance': 0.051}]
 C: A choice counts as the highest probability when the chosen side has the larger visible share 
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
P=$TMPDIR/env/v/bin/python; $P $TMPDIR/show2.py 29 36 3500; $P $TMPDIR/show2.py 17 23 250; $P $TMPDIR/show2.py 36 60 300
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98192805-ae69-43c5-b577-6c1c97ed8ab7/tool-results/bz04ayoog.txt

Preview (first 2KB):
===== fig3b-win-ventral-striatum | dep ['fig2d-tau-i-above-one']
 S: Winning raised activity at feedback in the bilateral ventral striatum.
 Q: winning (positive feedback) elicited activity in several brain regions, with a peak in the bilateral ventral striatum
 E: None
 C: Volumes registered to the 2 mm standard image with FSL's nonlinear algorithm, regressors convolved with a double gamma function, motion parameters included (Methods, Functional MRI data); group maps thresholded at Z = 3.1 with cluster correction (Figure 3 legend), cluster p < 0.05. The paper does not give the smoothing, the high-pass filter, the group model or the cluster null. As FSL is the named package, its defaults (5 mm, 100 s, FLAME 1, Gaussian random field) are a standard choice, stated as an assumption. Feedback model (Methods, Functional MRI data): win dummy, Rw obtained, uPE-P_all[A], uPE-P_all[nA] and uPE-Rw. uPE-P_all is the unsigned difference between winning (1 or 0) and P_all of the chosen option. The event duration is not given; the readings are (a) the 3 s of the feedback and (b) a brief event at its onset. The paper names regions without an atlas. A region counts as found when a significant cluster (e) covers the peak or local maximum S2 Table lists for it, or (f) overlaps the region in the Harvard-Oxford or Juelich atlas supplied with FSL. The S2 Table peaks are (16, 16, 0) and (-20, 12, 0). Reproduced when the positive win contrast has significant clusters in the ventral striatum of both hemispheres; partially reproduced for one.
===== fig3b-prediction-error-mcc | dep ['fig2d-tau-i-above-one']
 S: Under ambiguity, activity in the midcingulate cortex at feedback rose with the unsigned probability prediction error.
 Q: The probability prediction dur
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/grpan.py $TMPDIR/g2.py; sed -n 30,140p entries/valdebenito-oyarzo-2024/pdm_fmri.py; grep -n "^def \|^class \|^[A-Z_]* = " entries/valdebenito-oyarzo-2024/pdm_fmri.py
```

```
import sys,time,os,pickle;sys.path.insert(0,'entries/valdebenito-oyarzo-2024')
os.environ['OPENBLAS_NUM_THREADS']='1'
import pdm,pdm_fmri as pf,numpy as np,pandas as pd,nibabel as nib,warnings
warnings.filterwarnings('ignore')
from concurrent.futures import ProcessPoolExecutor
t0=time.time();d=pd.read_pickle('d.pkl');D=pdm.jags_data(d)
if not os.path.exists('tau.pkl'):
    sd=pdm.seed_of('fig2d-tau-i-above-one')
    R=pdm.run_jobs({f:('tau',f,D,sd,False) for f in('methods','code')});pickle.dump(R,open('tau.pkl','wb'))
R=pickle.load(open('tau.pkl','rb'))
for f in R:print(f,{k:round(float(v),3) for k,v in pdm.summ(R[f]['mu.tau'],1.).items()},'part mean',R[f]['tau'].mean().round(2),pdm.fit_stats('tau',f,R[f],D))
tau=np.median(R['methods']['tau'],(0,1));print('tau',np.sort(tau).round(2),time.time()-t0)
ijk,tmm,S=pickle.load(open('preall.pkl','rb'));std=pf.load_standard()
subs=sorted(S)
for i,s in enumerate(subs):
    e=d[d['sub']==s];T=len(S[s]['Y'])*pf.TR
    if e.fb_onset.max()+3>T:print('beyond scan',s,T,e.onset.max(),(e.onset>T).sum())
def FL(i):
    s=subs[i];return pf.first_level((s,S[s],pf.trial_values(d[d['sub']==s],tau[i])))
with ProcessPoolExecutor(4) as ex: L=dict(ex.map(FL,range(38)))
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 395,760p entries/valdebenito-oyarzo-2024/pdm_fmri.py; date -u; nproc; free -g|head -2; ls questions | head; sed -n 1,60p questions/README.md
```

```
return x - zc * ((x - x.mean()) @ zc) / (zc @ zc)


def _center(x, on):
    return np.where(on > 0, x - x[on > 0].mean(), 0.)


def _resid(x, z, on):
    i = on > 0
    A = np.c_[np.ones(i.sum()), z[i]]
    out = np.zeros(len(x))
    out[i] = x[i] - A @ np.linalg.lstsq(A, x[i], rcond=None)[0]
    return out


def designs(v, T):
    """{(model, duration, structure): (regressors, contrasts)} for one participant."""
    out = {}
    n, one = len(v["on"]), np.ones(len(v["on"]))
    A, N = v["amb"], 1 - v["amb"]
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
P=$TMPDIR/env/v/bin/python; $P - <<'E'
import yaml,re
c=yaml.safe_load(open('claims/valdebenito-oyarzo-2024.yaml'))['claims']
for q in c[30:36]:
    t=q['criterion'];i=t.find('Feedback model (M')
    print('=====',q['id'],q.get('depends_on'));print(' S:',q['statement'],'\n Q:',q['quote'],'\n E:',q.get('expected'),q.get('statistics'));print(' C:',t[max(i,0):])
for q in c[36:]:
    print('==',q['id'],'|',q['statement'])
for q in c[17:23]: print('==',q['id'],q['where'],'|',q['statement'])
E
```

```
===== fig3b-prediction-error-mcc ['fig2d-tau-i-above-one']
 S: Under ambiguity, activity in the midcingulate cortex at feedback rose with the unsigned probability prediction error. 
 Q: The probability prediction during ambiguity (uPE-P all [A], red) correlated with activity in the MCC (CTD Z = 3.1, cluster corrected p -value < 1e-5) 
 E: None [{'test': 'cluster threshold detection, Z = 3.1', 'p': 1e-05, 'p_relation': '<', 'corrected': 'cluster'}]
 C: Feedback model (Methods, Functional MRI data): win dummy, Rw obtained, uPE-P_all[A], uPE-P_all[nA] and uPE-Rw. uPE-P_all is the unsigned difference between winning (1 or 0) and P_all of the chosen option. The event duration is not given; the readings are (a) the 3 s of the feedback and (b) a brief event at its onset. The paper names regions without an atlas. A region counts as found when a significant cluster (e) covers the peak or local maximum S2 Table lists for it, or (f) overlaps the region in the Harvard-Oxford or Juelich atlas supplied with FSL. P_all uses each participant's tau_i. The S2 Table cluster has 337 voxels, peak (-8, 18, 44). Reproduced when the positive uPE-P_all[A] contrast has a significant cluster in the MCC.
===== prediction-error-mcc-both-conditions ['fig3b-prediction-error-mcc']
 S: The midcingulate correlate of the probability prediction error was present in both conditions and did not differ between them. 
 Q: For ambiguity and no-ambiguity decisions, uPE-P all showed correlated activity in the MCC with no significant difference between the conditions 
 E: None None
 C: Feedback model (Methods, Functional MRI data): win dummy, Rw obtained, uPE-P_all[A], uPE-P_all[nA] and uPE-Rw. uPE-P_all is the unsigned difference between winning (1 or 0) and P_all of the chosen option. The event duration is not given; the readings are (a) the 3 s of the feedback and (b) a brief event at its onset. Reproduced when uPE-P_all[A] and uPE-P_all[nA] each have a significant positive cluster in the MCC and the contr
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p entries/fouke-2025/README.md; cat papers/datasets/valdebenito-oyarzo-2024.yaml 2>/dev/null; cat questions/adams-2017.yaml | head -30; ls $TMPDIR; python3 tools/entry.py --help | head -30; grep -n "FINDING\|def check" -n tools/entry.py | head -30; date -u
```

```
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
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^def \|stamp\|Result" tools/entry.py | head -120; grep -n -i "parallel\|workers" tools/entry.py | head
```

```
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
37:markdown cell that begins "**Result:" and everything from the "## Summary"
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
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 590,731p tools/entry.py; sed -n 182,475p tools/entry.py
```

```
print(f"  {d}", file=sys.stderr)
        return 1
    print(f"{entry_dir.name}: every claim prints the same on Python {version}; entry.yaml and the lock now use it")
    return 0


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
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
P=$TMPDIR/env/v/bin/python; $P - <<'E'
import yaml
c=yaml.safe_load(open('claims/valdebenito-oyarzo-2024.yaml'))['claims']
q=[q for q in c if q['id']=='fig2e-tau-i-predicts-shift'][0];print(q)
E
cat $TMPDIR/link.py | head -30; $P - <<'E'
import os,sys
sys.path.insert(0,'entries/valdebenito-oyarzo-2024')
import pickle
ev=pickle.load(open(os.environ['TMPDIR']+'/ev.pkl','rb'))
e=ev['44','eeg'];print(e.head(8).to_string());print(ev['01','func'].head(6).to_string());print(e.value.value_counts())
E
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Exit code 1
{'id': 'fig2e-tau-i-predicts-shift', 'statement': 'Participants with a higher tau_i shifted more away from the highest probability under ambiguity.', 'source': 'Results, Cognitive modeling of behavior, paragraph 4; Figure 2E', 'quote': 'A correlation was observed between the τ i value of each participant and the behavioral shift between ambiguity and no-ambiguity conditions (rho = −0.76, p = 3e-7, df = 36; Linear regression correct for all the other model parameters, beta = −0.24, s.e. = 0.02, t-value = −9.7, p = 4e-11, d.f. = 32', 'statistics': [{'test': 'Spearman correlation', 'statistic': 'rho = -0.76, df = 36', 'p': 3e-07}, {'test': 'linear regression with the other model parameters', 'statistic': 'beta = -0.24, s.e. = 0.02, t = -9.7, d.f. = 32', 'p': 4e-11}], 'depends_on': ['fig2d-tau-i-above-one'], 'expected': [{'quantity': 'Spearman rho, tau_i against decision shift', 'value': -0.76, 'tolerance': 0.076}], 'criterion': "tau_i per participant is the median of its posterior (code). The decision shift can be read as (a) the difference in the rate of choosing the highest probability, ambiguity minus no ambiguity (Figure 2E legend), or (b) the participant's random slope of ambiguity in the mixed model MayorP ~ ambiguity dummy + (1 + ambiguity dummy | participant) (code). Spearman correlation over participants, and a linear regression of the shift on z-scored tau_i, beta_1, gamma, alpha and beta_0 (code). Reproduced when, under one reading, rho is within tolerance and both tests have p < 0.05 with a negative sign; partially reproduced when the signs and tests hold only. The regression's -0.24 is in units of reading (b) and is reported, not required."}
import re,numpy as np,pandas as pd,os
b=open('osf/m.bin','rb').read()
def block(start):
    out={}
    for k in ['y','idSub','Rw','PV','Am']:
        m=re.compile(rb'"%s" <- c\(([^)]*)\)'%k.encode()).search(b,start)
        out[k]=np.array([float(x) for x in m.group(1).replace(b'L',b'').split(b',')]);
    r
[... 25 more lines not kept]
```

```
Launching skill: dataviz
```

**Message**

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/ed4231d77717839e449feb11172dbc53/dataviz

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
grep -n -i "categorical\|slot\|#" /tmp/claude-1001/bundled-skills/2.1.354/ed4231d77717839e449feb11172dbc53/dataviz/references/palette.md | head -40; date -u; P=$TMPDIR/env/v/bin/python; $P - <<'E'
import pandas as pd,os
ev=pd.read_pickle(os.environ['TMPDIR']+'/ev.pkl');print(list(ev)[:3],list(ev)[-1])
k=[x for x in ev if '44' in str(x) and 'eeg' in str(x)][0];print(ev[k].head(8).to_string());
k=[x for x in ev if 'func' in str(x)][0];print(ev[k].head(6).to_string())
E
```

```
1:# Reference palette
8:## How to use these values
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
38:  --series-1:       #338ced;
47:## Categorical palette
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/gen; E=entries/valdebenito-oyarzo-2024
python3 - <<'E'
p='entries/valdebenito-oyarzo-2024/pdm_fmri.py';s=open(p).read();import re
n=s.count('scale = None');s=re.sub(r'\n[ ]*scale = None[^\n]*','',s);open(p,'w').write(s);print(n)
p='entries/valdebenito-oyarzo-2024/pdm.py';s=open(p).read()
# burn-in per model, as the claims file gives it
s=s.replace('((2000, 6000, 6) if short else (10000, 10000, 10)))','((2000, 6000, 6) if short else (BURN.get(model, 10000), 10000, 10)))')
s=s.replace('def jags_code(','BURN = {"logit": 20000, "tau_b": 20000}                      # fmri_paper_V2_OSF.R; the others 10,000\n\n\ndef jags_code(',1)
s=s.replace('# ---------------------------------------------------------------- loading','''BLUE, ORANGE, AQUA, GREY = "#257de0", "#f47230", "#00b894", "#9c9c9c"


def style():
    import matplotlib.pyplot as plt
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#9c9c9c", "font.size": 9,
                         "axes.labelcolor": "#191919", "xtick.color": "#666666", "ytick.color": "#666666", "axes.titlesize": 10,
                         "legend.frameon": False, "axes.grid": True, "grid.color": "#efefef", "axes.axisbelow": True,
                         "figure.constrained_layout.use": True})
    return plt


# ---------------------------------------------------------------- loading''',1)
open(p,'w').write(s)
E
cat > $TMPDIR/gen/lib.py <<'E'
import nbformat as nbf,yaml,os
ROOT=''
C={q['id']:q for q in yaml.safe_load(open(ROOT+'claims/valdebenito-oyarzo-2024.yaml'))['claims']}
try:
    import concl;R=concl.R
except ImportError: R={}
class NB:
    def __init__(s): s.c=[]
    def md(s,t): s.c.append(nbf.v4.new_markdown_cell(t.strip()))
    def code(s,t,*tags): s.c.append(nbf.v4.new_code_cell(t.strip('\n'),metadata={'tags':list(tags)} if tags else {}))
    def claim(s,i,title,extra=''):
        s.md(f"## {title}\n\nClaim `{i}`: {C[i]['statement']}\n\n> {C[i].get('quote','(a link, not a claim of the paper)')}\n\n{extra}")
    def result(s,i): s.md('**Result: '+R.get(i,'TODO**'))
    def save(s,p):
        nb=nbf.v4.new_notebook(cells=s.c,metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},'language_info':{'name':'python'}})
        for k,c in enumerate(nb.cells): c['id']=f'c{k:03d}'
        nbf.write(nb,ROOT+'entries/valdebenito-oyarzo-2024/'+p)
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
VERS="""Dataset: OpenNeuro ds004917, version 1.0.1 (doi:10.18112/openneuro.ds004917.v1.0.1), the newest of its two published
versions (1.0.0 and 1.0.1) on 2027-01-01. It is pinned because a published snapshot does not change, and every file is read
at the address the archive gives for that snapshot."""
TEXT="""The claims come from `claims/valdebenito-oyarzo-2024.yaml`, written from the version of record (PMC10824459), its
supplementary tables and the authors' deposited behaviour scripts (OSF zd3g7, component yptue)."""
def table(ids,status): return "| Claim | Status |\n|---|---|\n"+"\n".join(f"| `{i}` | {status.get(i,'tested') if isinstance(status,dict) else status} |" for i in ids)
E
cat > $TMPDIR/gen/beh.py <<'E'
from lib import *
n=NB()
T=['osf-reward-link','fig2a-no-ambiguity-prefers-probability','fig2a-ambiguity-no-preference','fig2a-ambiguity-lowers-probability-choice','fig2b-ambiguity-degree','logit-probability-and-reward-weights','fig2d-ambiguity-lowers-probability-weight','fig2d-ambiguity-spares-reward-weight','fig2c-tau-i-model-fits-best','fig2d-tau-i-above-one','fig2e-tau-i-predicts-shift','fig2d-no-laterality-bias','fig2d-no-reward-bias']
OTHER={'models.ipynb':['fig2d-prediction-error-lowers-tau-i','feedback-valency-no-effect-on-tau-i','tau-i-beats-discount-model','figs2-tau-i-recovery','figs3-simulated-tau-i-consequences'],
'fmri.ipynb':[i for i in C if i.startswith('fig3')]+['prediction-error-mcc-both-conditions','no-reward-prediction-error-activity','parietal-bold-attenuates-shift','mcc-bold-no-effect-on-shift']}
B=[i for i in C if i not in T+sum(OTHER.values(),[])]
n.md(f"""# Valdebenito-Oyarzo et al. (2024): behaviour and the tau_i model

Paper: Valdebenito-Oyarzo G, Martínez-Molina MP, Soto-Icaza P, Zamorano F, Figueroa-Vargas A, Larraín-Valenzuela J, et al.
(2024) The parietal cortex has a causal role in ambiguity computations in humans. PLOS Biology 22(1): e3002452,
doi:10.1371/journal.pbio.3002452.

{VERS} Files read here: every `sub-*/func/*_events.tsv` and `sub-*/eeg/*_events.tsv`, `participants.tsv`,
`task-pdm_events.json`, and the first bytes of every BOLD file.

{TEXT}

**One input is not in the dataset.** The events files hold no reward values, so the left option's reward comes from the
authors' own R workspace on OSF (`model_fMRI_23082022.RData`, osf.io/download/vmz4r, MD5 checked). Claims that use it depend on
the link tested below.

This notebook holds the data checks and the first set of claims; `models.ipynb` has the prediction error model, the discount
model and the simulations; `fmri.ipynb` has the imaging.

{table(T,'tested here')}
"""+"\n".join(f"| `{i}` | tested in `{k}` |" for k,v in OTHER.items() for i in v)+"\n"+"\n".join(f"| `{i}` | blocked, see the end |" for i in B))
n.code('''
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import io, json, zlib, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests
from scipy import stats
import pdm
from pdm import BLUE, ORANGE, AQUA, GREY
warnings.filterwarnings("ignore")
pd.set_option("display.width", 160, "display.max_columns", 30)
plt = pdm.style()
print("dataset", pdm.DATASET, "version", pdm.VERSION)
files = pdm.list_files()
events = pdm.load_events(files)
osf = pdm.load_osf()
links = pdm.link(osf, events)
d = pdm.fmri_table(events, osf, links)
D = pdm.jags_data(d)
''')
n.md("""## Data check

Counts, ranges and units of every variable used, set against the README, the JSON sidecar and the paper.""")
n.code('''
part = pd.read_csv(io.BytesIO(pdm.fetch(files["participants.tsv"])), sep="\\t")
func = sorted(s for s, k in events if k == "func"); eeg = sorted(s for s, k in events if k == "eeg")
print(f"{len(files)} files, {sum(int(f['size']) for f in files.values())/1e9:.1f} GB; {len(part)} participants in participants.tsv")
print(f"fMRI session: {len(func)} participants (paper: 39 scanned, n = 38 in the tests). EEG/TMS session: {len(eeg)}. Both: {sorted(set(func) & set(eeg))}")
age = pd.to_numeric(part[[c for c in part.columns if "age" in c.lower()][0]], errors="coerce")
print(f"age {age.min():.0f} to {age.max():.0f} (the paper says 18 to 45)")
n_tr = d.groupby("sub").size(); n_am = d.groupby("sub").amb.sum()
print("fMRI trials per participant:", n_tr.unique(), "| with ambiguity:", n_am.unique())
print("choices:", d.response.value_counts().to_dict(), "(1 left, 2 right); reaction time %.2f to %.2f s, median %.2f" % (d.rt.min(), d.rt.max(), d.rt.median()))
print("hidden proportion Pa:", sorted(d.a.unique()), "| visible share of the left option:", sorted(d.pv.unique()))
print("trials with equal visible shares:", int(d.tie.sum()), "of", len(d), "-> not tied:", int((~d.tie).sum()))
print("feedback: win rate %.3f, missing %d; onset after the choice %.2f to %.2f s" % (d.win.mean(), d.win.isna().sum(), (d.fb_onset-d.onset-d.rt).min(), (d.fb_onset-d.onset-d.rt).max()))
print("left reward (OSF workspace, 0 to 1 scale):", sorted(np.round(d.o.unique(), 3)))
lack = [s for s, g in d[d.amb == 1].groupby("sub") if g.a.nunique() < d[d.amb == 1].a.nunique()]
print("participants without every degree of ambiguity:", lack)
# does the win follow the option shown? higher visible share of the chosen side should win more often without ambiguity
q = d[d.amb == 0].assign(pc=lambda x: np.where(x.y == 1, x.pv, 1 - x.pv))
r = stats.spearmanr(q.pc, q.win); print("no ambiguity: win against the chosen side's share, Spearman rho = %.2f, p = %.1e (the sides and the choice codes agree)" % r)
print(q.groupby(q.pc.round(1)).win.agg(["mean", "size"]).round(2).T.to_string())
''','sanity')
n.md("""### Problems found in the dataset

Each cell below shows one problem. The `response` column of the EEG session is the one that matters most: it blocks every
claim about the effect of stimulation on choices.""")
n.code('''
# The EEG session's `response` column holds the reaction time, not the choice, in all participants but one.
rows = []
for (s, k), e in sorted(events.items()):
    t = e[e.value == 10]
    r, rt = pd.to_numeric(t.response, errors="coerce"), pd.to_numeric(t.rt, errors="coerce")
    rows.append((k, s, len(t), int((r == rt).sum()), int(r.isin([1, 2]).sum())))
tab = pd.DataFrame(rows, columns=["session", "sub", "trials", "response_equals_rt", "response_is_1_or_2"])
print(tab[tab.session == "eeg"].to_string(index=False))
bad = tab[(tab.session == "eeg") & (tab.response_equals_rt > 0)]
print(f"EEG: response equals rt in {len(bad)} of {(tab.session == 'eeg').sum()} participants; fMRI: {(tab[tab.session == 'func'].response_equals_rt > 0).sum()} of {(tab.session == 'func').sum()}")
print("sidecar:", json.loads(pdm.fetch(files["task-pdm_events.json"]))["response"])
old = pdm.list_files("1.0.0")
same = []
for s in eeg:
    e = pd.read_csv(io.BytesIO(pdm.fetch(old[f"sub-{s}/eeg/sub-{s}_task-pdm_events.tsv"])), sep="\\t")
    c = [c for c in e.columns if c.startswith("respon")][0]; t = e[e.value == 10]
    same.append((pd.to_numeric(t[c], errors="coerce") == pd.to_numeric(t.rt, errors="coerce")).mean() > .5)
print(f"version 1.0.0: response equals rt in {sum(same)} of {len(same)} EEG participants")
fig, ax = plt.subplots(1, 2, figsize=(8, 3.2))
for a, (k, s, title) in zip(ax, [("eeg", bad["sub"].iloc[0], "EEG session, sub-%s: response = rt"), ("func", func[0], "fMRI session, sub-%s: response = 1 or 2")]):
    t = events[s, k]; t = t[t.value == 10]
    a.scatter(pd.to_numeric(t.rt), pd.to_numeric(t.response), s=14, color=ORANGE if k == "eeg" else BLUE, edgecolor="white", lw=.4)
    a.set(title=title % s, xlabel="rt column (ms)", ylabel="response column")
ax[1].set_yticks([1, 2], ["1 (left)", "2 (right)"])
plt.show()
''','finding-eeg-response-is-rt')
n.code('''
# No events file gives the rewards at stake or obtained. (A missing column: no plot.)
cols = sorted({c for e in events.values() for c in e.columns})
print("columns of the 62 events files:" if len(events) == 62 else f"columns of {len(events)} events files:", cols)
e = events[func[0], "func"]
print("the payoff screen, code 9, as stored:"); print(e[e.value == 9].head(3).to_string(index=False))
print("files whose name mentions reward or payoff:", [f for f in files if "rew" in f.lower() or "pay" in f.lower()])
''','finding-rewards-missing')
n.code('''
# None of the anatomical images can be read at the address of its snapshot. (Missing files: no plot.)
def status(f):
    return requests.head(f["urls"][0], timeout=60, allow_redirects=True).status_code
for v, fs in (("1.0.1", files), ("1.0.0", old)):
    anat = [f for f in fs if f.endswith(("T1w.nii.gz", "T2w.nii.gz"))]
    with ThreadPoolExecutor(8) as ex:
        st = list(ex.map(lambda f: status(fs[f]), anat))
    print(v, "anatomical images:", len(anat), "| HTTP status:", dict(pd.Series(st).value_counts()))
bold = [f for f in files if f.endswith("_bold.nii.gz")]
with ThreadPoolExecutor(8) as ex:
    print("1.0.1 BOLD images:", len(bold), "| HTTP status:", dict(pd.Series(list(ex.map(lambda f: status(files[f]), bold))).value_counts()))
print("example:", requests.get(files[[f for f in files if f.endswith("T1w.nii.gz")][0]]["urls"][0], timeout=60).text[:160])
''','finding-anatomicals-unreadable')
n.code('''
# The BOLD run of sub-40 stops before its task does.
import struct
def header(f):
    b = requests.get(files[f]["urls"][0], headers={"Range": "bytes=0-20000"}, timeout=60).content
    h = zlib.decompressobj(31).decompress(b)[:348]
    return f[4:6], struct.unpack("<8h", h[40:56])[4], struct.unpack("<8f", h[76:108])
with ThreadPoolExecutor(8) as ex:
    hd = sorted(ex.map(header, bold))
print("voxel size (mm) and repetition time (s):", {tuple(np.round(h[2][1:5], 2)) for h in hd}, "(the paper gives 3 x 3 x 3 mm)")
scan = pd.DataFrame([(s, v, v * p[4]) for s, v, p in hd], columns=["sub", "volumes", "scan_end"]).set_index("sub")
scan["last_decision"] = d.groupby("sub").onset.max(); scan["lost"] = [int((d[d["sub"] == s].onset > scan.scan_end[s]).sum()) for s in scan.index]
print(scan[["volumes", "scan_end", "last_decision", "lost"]].describe().loc[["min", "max"]].round(1)); print(scan[scan.lost > 0].round(1))
fig, ax = plt.subplots(figsize=(7, 3))
x = np.arange(len(scan))
ax.scatter(x, scan.scan_end, color=BLUE, s=22, label="end of the scan"); ax.scatter(x, scan.last_decision, color=ORANGE, marker="D", s=18, label="last decision")
i = list(scan.index).index("40"); ax.annotate("sub-40", (i, scan.scan_end["40"]), xytext=(i - 6, scan.scan_end["40"]), arrowprops=dict(arrowstyle="-", color=GREY))
ax.set(xticks=x[::3], xticklabels=scan.index[::3], xlabel="participant", ylabel="time from the first volume (s)", title="The scan covers the task in every participant but sub-40"); ax.legend()
plt.show()
''','finding-sub-40-scan-short')
n.code('''
# Trials missing from three EEG recordings, reaction times of -99, and labels that the sidecar lacks or gets wrong.
t = tab[tab.session == "eeg"].set_index("sub").trials
print("EEG trials (the paper: 240 each); fewer in", t[t < 240].to_dict())
print("EEG trials with rt = -99:", {s: int((pd.to_numeric(events[s, "eeg"].query("value == 10").rt) < 0).sum()) for s in eeg if (pd.to_numeric(events[s, "eeg"].query("value == 10").rt) < 0).any()})
js = json.loads(pdm.fetch(files["task-pdm_events.json"]))
print("sidecar, duration:", js.get("duration"), "| stored values:", sorted({x for e in events.values() for x in e.duration.unique()}))
print("sidecar, value:", js.get("value"))
print("event codes, fMRI:", sorted({int(x) for (s, k), e in events.items() if k == "func" for x in e.value.unique()}), "| EEG:", sorted({int(x) for (s, k), e in events.items() if k == "eeg" for x in e.value.unique()}))
''','finding-events-labels')
n.claim('osf-reward-link','Link between the rewards on OSF and the dataset',"The workspace numbers its participants 1 to 38 and holds no BIDS label. Each is matched to the subject whose 40 trials have the same hidden proportion and visible share; the choices, which the match does not use, then test it.")
n.code('''
print(links.to_string(index=False))
ok = (links.match == links.n) & (links.same_choice == links.n)
print(f"\\nmatched on all 40 trials: {(links.match == links.n).sum()} of {len(links)}; same choices on all trials: {(links.same_choice == links.n).sum()}; distinct subjects: {links.subject.nunique()}; "
      f"next best subject matches at most {links.next_best.max()} trials")
q = d[~d.tie]; print("trials where the larger visible share has the larger reward:", int(((q.pv > .5) == (q.o > .5)).sum()), "of", len(q))
fig, ax = plt.subplots(figsize=(7, 2.8))
ax.scatter(links.osf_id, links.match, color=BLUE, s=24, label="matched subject"); ax.scatter(links.osf_id, links.next_best, color=ORANGE, marker="D", s=20, label="next best subject")
ax.axhline(40, color=GREY, lw=.8); ax.set(xlabel="participant number in the OSF workspace", ylabel="trials that agree (of 40)", title="Each OSF participant matches one BIDS subject on every trial", ylim=(0, 43)); ax.legend(loc="center right")
plt.show()
''','claim:osf-reward-link')
n.result('osf-reward-link')
n.md("""## Choosing the highest probability

A choice counts as the highest probability when the chosen side has the larger visible share (`MayorP` in
`fmri_paper_V2_OSF.R`). Trials with equal shares are (a) kept and counted as not choosing it, or (b) excluded. Mixed models
exclude them, as the code does, and use the Laplace approximation as `glmer` does.""")
n.code('''
def rates(x): return x.groupby(["sub", "amb"]).major.mean().unstack()
ra, rb = rates(d), rates(d[~d.tie])
k = d[~d.tie]; o = np.ones(len(k))
Pm = pdm.fit_glmm(k.major, np.c_[o, k.amb], k["sub"], names=["intercept", "ambiguity"])
for name, r in (("(a) equal shares kept", ra), ("(b) equal shares excluded", rb)):
    print(f"{name}: no ambiguity {r[0].mean():.3f} (Wilcoxon against 0.5, p = {pdm.wilcoxon(r[0]-.5)[0]:.2g}); ambiguity {r[1].mean():.3f} (p = {pdm.wilcoxon(r[1]-.5)[0]:.2g}); paired difference {(r[1]-r[0]).mean():.3f} (p = {pdm.wilcoxon(r[1]-r[0])[0]:.2g}), lower in {(r[1] < r[0]).sum()} of {len(r)}")
print("\\nMayorP ~ ambiguity + (1 + ambiguity | participant):", len(k), "trials, residual d.f.", Pm["df_resid"], ", log likelihood %.1f" % Pm["loglik"], ", singular:", Pm["singular"])
print(Pm["table"].round(4).to_string())
''')
def strip(r,lab): return
n.claim('fig2a-no-ambiguity-prefers-probability','Without ambiguity, the highest probability is preferred')
n.code('''
def dots(ax, vals, labels, paper, title):
    rng = np.random.default_rng(zlib.crc32(b"valdebenito-oyarzo-2024/fig2a-no-ambiguity-prefers-probability"))
    for i, v in enumerate(vals):
        ax.scatter(i + rng.uniform(-.13, .13, len(v)), v, s=16, color=BLUE, alpha=.7, edgecolor="white", lw=.4, label="participants" if i == 0 else None)
        ax.plot([i - .25, i + .25], [np.mean(v)] * 2, color="#191919", lw=2, label="mean" if i == 0 else None)
    ax.axhspan(paper[0] - paper[1], paper[0] + paper[1], color=ORANGE, alpha=.25, lw=0, label="paper's value and tolerance")
    ax.axhline(.5, color=GREY, lw=1, ls="--", label="chance")
    ax.set(xticks=range(len(vals)), xticklabels=labels, ylabel="rate of choosing the highest probability", title=title, ylim=(-.03, 1.03)); ax.legend(fontsize=7, loc="lower left")
print("rates: (a) %.3f, (b) %.3f; expected 0.65 within 0.065 | intercept %.3f, p = %.1e; expected 1.17 within 0.35" % (ra[0].mean(), rb[0].mean(), *Pm["table"].loc["intercept", ["beta", "p"]]))
print("by participant, (a):", ra[0].round(2).tolist())
fig, ax = plt.subplots(figsize=(5.5, 3.4)); dots(ax, [ra[0], rb[0]], ["(a) ties kept", "(b) ties excluded"], (.65, .065), "No ambiguity, 38 participants"); plt.show()
''','claim:fig2a-no-ambiguity-prefers-probability')
n.result('fig2a-no-ambiguity-prefers-probability')
n.claim('fig2a-ambiguity-no-preference','Under ambiguity the preference disappears')
n.code('''
print("ties kept (criterion): mean %.3f, Wilcoxon p = %.2g; ties excluded (variant): mean %.3f, p = %.2g; expected 0.51 within 0.051" % (ra[1].mean(), pdm.wilcoxon(ra[1]-.5)[0], rb[1].mean(), pdm.wilcoxon(rb[1]-.5)[0]))
b = stats.bootstrap((ra[1].values,), np.mean, rng=np.random.default_rng(pdm.seed_of("fig2a-ambiguity-no-preference"))).confidence_interval
print("95%% bootstrap interval of the mean: %.3f to %.3f" % b); print("by participant:", ra[1].round(2).tolist())
fig, ax = plt.subplots(figsize=(5.5, 3.4)); dots(ax, [ra[1], rb[1]], ["ties kept", "ties excluded"], (.51, .051), "Ambiguity, 38 participants"); plt.show()
''','claim:fig2a-ambiguity-no-preference')
n.result('fig2a-ambiguity-no-preference')
n.claim('fig2a-ambiguity-lowers-probability-choice','Ambiguity lowers the choice of the highest probability')
n.code('''
t = Pm["table"].loc["ambiguity"]
for name, r in (("(a)", ra), ("(b)", rb)):
    p, V, m = pdm.wilcoxon(r[1] - r[0]); print(f"{name} paired Wilcoxon: V = {V:.1f}, n = {m} (non-zero), p = {p:.2g}, mean difference {(r[1]-r[0]).mean():.3f}")
print("ambiguity coefficient %.3f, s.e. %.3f, z = %.2f, p = %.1e; expected -1.12 within 0.112" % (t.beta, t.se, t.z, t.p))
fig, ax = plt.subplots(figsize=(4.2, 3.6))
for s in ra.index: ax.plot([0, 1], ra.loc[s, [0, 1]], color=BLUE if ra.loc[s, 1] < ra.loc[s, 0] else GREY, lw=.9, alpha=.7)
ax.plot([0, 1], ra[[0, 1]].mean(), color="#191919", lw=3, marker="o"); ax.axhline(.5, color=GREY, ls="--", lw=1)
ax.set(xticks=[0, 1], xticklabels=["no ambiguity", "ambiguity"], ylabel="rate of choosing the highest probability", title="Each line a participant (blue: falls); black: mean"); plt.show()
''','claim:fig2a-ambiguity-lowers-probability-choice')
n.result('fig2a-ambiguity-lowers-probability-choice')
n.claim('fig2b-ambiguity-degree','The more is hidden, the fewer choices of the highest probability')
n.code('''
g = k[k.amb == 1].groupby(["sub", "a"]).major.mean().reset_index()
rho, p = stats.spearmanr(g.a, g.major)
print(f"Spearman over {len(g)} participant-by-degree points (d.f. {len(g)-2}): rho = {rho:.3f}, p = {p:.2g}; expected -0.25 within 0.025")
g0 = k.groupby(["sub", "a"]).major.mean().reset_index(); print("variant with the no-ambiguity condition as degree 0: rho = %.3f, p = %.2g" % stats.spearmanr(g0.a, g0.major))
P2 = pdm.fit_glmm(k.major, np.c_[o, k.amb, k.a], k["sub"], names=["intercept", "ambiguity", "Pa"])
P3 = pdm.fit_glmm(k.major, np.c_[o, k.a], k["sub"], names=["intercept", "Pa"])
print("\\nambiguity dummy + Pa (criterion), d.f. %d, log likelihood %.1f, singular: %s; expected Pa -3.2 within 1.18" % (P2["df_resid"], P2["loglik"], P2["singular"])); print(P2["table"].round(4).to_string())
print("\\nPa alone (variant), d.f. %d, log likelihood %.1f" % (P3["df_resid"], P3["loglik"])); print(P3["table"].round(4).to_string())
per = g.groupby("sub").apply(lambda x: stats.spearmanr(x.a, x.major)[0]); print("\\nwithin participants: rho below zero in %d of %d, undefined in %d" % ((per < 0).sum(), len(per), per.isna().sum()))
fig, ax = plt.subplots(figsize=(5.5, 3.4)); rng = np.random.default_rng(pdm.seed_of("fig2b-ambiguity-degree"))
ax.scatter(g.a + rng.uniform(-.02, .02, len(g)), g.major + rng.uniform(-.015, .015, len(g)), s=12, color=BLUE, alpha=.5, lw=0, label="participant (jittered)")
m = g.groupby("a").major.mean(); ax.plot(m.index, m, color="#191919", marker="o", lw=2, label="mean"); ax.axhline(.5, color=GREY, ls="--", lw=1)
ax.set(xlabel="hidden proportion Pa", ylabel="rate of choosing the highest probability", title=f"Ambiguity trials, rho = {rho:.2f} (paper -0.25)"); ax.legend(fontsize=7); plt.show()
''','claim:fig2b-ambiguity-degree')
n.result('fig2b-ambiguity-degree')
n.md("""## Weights of probability and reward

Mixed model: left choice ~ P + P:Pa + Rw + Rw:Pa + Pa with the same random slopes by participant (`glm.model1`). Bayesian
model: `Modelo_logic_bayesiano.txt`, Rw and Pa z-scored. The Hessian standard errors are glmer's default; `se_rx` are those
given the variance components. The cell after this one runs every fit of this notebook: the models in the Methods' form and in
the form of the deposited code, and under four more seeds (one shorter chain each) to show how much the sampling matters.""")
n.code('''
o1 = np.ones(len(d)); nm = ["intercept", "P", "P:Pa", "Rw", "Rw:Pa", "Pa"]
M1 = pdm.fit_glmm(d.y, np.c_[o1, d.pv, d.pv * d.a, d.o, d.o * d.a, d.a], d["sub"], names=nm)
print(f"{len(d)} trials, d.f. {M1['df_resid']}, log likelihood {M1['loglik']:.1f} (the authors' script prints -745.4), singular: {M1['singular']}"); print(M1["table"].round(4).to_string())
CL = {"logit": "logit-probability-and-reward-weights", "null": "fig2c-tau-i-model-fits-best", "tau": "fig2d-tau-i-above-one", "tau_b": "fig2d-no-laterality-bias", "Wr": "fig2d-no-reward-bias"}
jobs = {(m, f, 0): (m, f, D, pdm.seed_of(c), False) for m, c in CL.items() for f in (("methods",) if m == "logit" else ("methods", "code"))}
jobs.update({(m, "methods", j): (m, "methods", D, pdm.seed_of(c) + j, True) for m, c in CL.items() for j in (1000, 2000, 3000, 4000)})
fits = pdm.run_jobs(jobs)
''')
n.code('''
S = {q: pdm.fit_stats(q[0], q[1], fits[q], D) for q in fits}
print("main fits: 3 chains, 1,000 samples kept of each"); print(pd.DataFrame({q: S[q] for q in S if q[2] == 0}).T.round(1).to_string())
print("\\nlargest Gelman-Rubin statistic of the group means:", {f"{q[0]} {q[1]}": round(max(pdm.rhat(v) for n_, v in fits[q].items() if n_.startswith("mu.")), 3) for q in fits if q[2] == 0})
B = pd.DataFrame({n_: pdm.summ(fits["logit", "methods", 0]["mu." + b]) for n_, b in zip(["intercept", "P", "Rw", "P:Pa", "Rw:Pa", "Pa"], ["b0", "b1", "b2", "b3", "b4", "b5"])}).T
print("\\nBayesian logit model, group means"); print(B.round(3).to_string())
def seeds(model, par, ref=0.):
    out = [pdm.summ(fits[model, "methods", j]["mu." + par], ref) for j in (0, 1000, 2000, 3000, 4000)]
    print(f"  {model} mu.{par} under the five seeds: mean", [round(float(x["mean"]), 3) for x in out], "p", [round(float(x["p"]), 3) for x in out])
def post(ax, x, ref, paper, title, xlabel, lim=None):
    x = np.ravel(x); lo, hi = pdm.hdi(x); ax.hist(x, 60, color=BLUE, range=lim); y = ax.get_ylim()[1]
    ax.axvline(ref, color="#191919", ls="--", lw=1); ax.plot([lo, hi], [y * .03] * 2, color="#191919", lw=3)
    if paper: ax.axvspan(paper[0], paper[1], ymin=.9, color=ORANGE, alpha=.5, lw=0)
    out = 0 if lim is None else ((x < lim[0]) | (x > lim[1])).sum(); ax.set(title=title, xlabel=xlabel + (f" ({out} draws outside)" if out else ""), yticks=[])
''')
n.claim('logit-probability-and-reward-weights','Probability and reward both weigh on the choice without ambiguity')
n.code('''
t = M1["table"]
for c, e in (("P", "12.8 within 2.94"), ("Rw", "6.2 within 2.35")): print(f"mixed model {c}: beta {t.beta[c]:.2f}, s.e. {t.se[c]:.2f}, z = {t.z[c]:.1f}, p = {t.p[c]:.1e}; expected {e}")
for c, e in (("P", "6.7 within 1.0"), ("Rw", "1.2 within 0.45")): print(f"Bayesian {c}: mean {B['mean'][c]:.2f}, HDI {B.lo[c]:.2f} to {B.hi[c]:.2f}, p_MCMC {B.p[c]:.3f} (0 means below {2/3000:.4f}); expected {e}")
seeds("logit", "b1"); seeds("logit", "b2")
fig, ax = plt.subplots(1, 2, figsize=(7.5, 2.8)); q = d[d.amb == 0]
post(ax[0], fits["logit", "methods", 0]["mu.b1"], 0, (5.7, 7.7), "Probability weight", "mu.b1"); post(ax[1], fits["logit", "methods", 0]["mu.b2"], 0, (.8, 1.7), "Reward weight", "mu.b2")
fig.suptitle("Posterior; bar: 95% HDI; orange: paper's HDI; dashed: zero", fontsize=9); plt.show()
''','claim:logit-probability-and-reward-weights')
n.result('logit-probability-and-reward-weights')
n.claim('fig2d-ambiguity-lowers-probability-weight','Ambiguity lowers the weight of probability')
n.code('''
print(f"mixed model P:Pa: beta {t.beta['P:Pa']:.2f}, s.e. {t.se['P:Pa']:.2f}, z = {t.z['P:Pa']:.1f}, p = {t.p['P:Pa']:.1e}; expected -15.5 within 4.1")
print(f"Bayesian P:Pa: mean {B['mean']['P:Pa']:.2f}, HDI {B.lo['P:Pa']:.2f} to {B.hi['P:Pa']:.2f}, p_MCMC {B.p['P:Pa']:.3f}; expected -3.9 within 0.75"); seeds("logit", "b3")
pm = fits["logit", "methods", 0]["b3"].mean((0, 1)); print(f"participants with a negative posterior mean: {(pm < 0).sum()} of {len(pm)}")
fig, ax = plt.subplots(1, 2, figsize=(7.5, 2.9)); post(ax[0], fits["logit", "methods", 0]["mu.b3"], 0, (-4.6, -3.1), "P:Pa, group mean (orange: paper's HDI)", "mu.b3")
for a_, c_, l_ in ((0, BLUE, "no ambiguity"), (1, ORANGE, "ambiguity")):
    m = d[d.amb == a_].groupby("pv").y.mean(); ax[1].plot(m.index, m, color=c_, marker="o", ms=4, label=l_)
ax[1].set(xlabel="visible share of the left option", ylabel="rate of left choices", title="Choices follow the share less under ambiguity"); ax[1].legend(); plt.show()
''','claim:fig2d-ambiguity-lowers-probability-weight')
n.result('fig2d-ambiguity-lowers-probability-weight')
n.claim('fig2d-ambiguity-spares-reward-weight','Ambiguity does not change the weight of reward',"A claim of absence, judged on the paper's two tests.")
n.code('''
c = "Rw:Pa"
print(f"mixed model {c}: beta {t.beta[c]:.2f}, s.e. {t.se[c]:.2f}, z = {t.z[c]:.2f}, p = {t.p[c]:.3f} (with se_rx {t.se_rx[c]:.2f}, p = {t.p_rx[c]:.3f}); the paper: -2.9, s.e. 1.5, p = 0.06")
print(f"Bayesian {c}: mean {B['mean'][c]:.2f}, HDI {B.lo[c]:.2f} to {B.hi[c]:.2f}, p_MCMC {B.p[c]:.3f}; the paper: -0.16, HDI -0.3 to 0.07, p = 0.18"); seeds("logit", "b4")
fig, ax = plt.subplots(1, 2, figsize=(7.5, 2.9)); post(ax[0], fits["logit", "methods", 0]["mu.b4"], 0, (-.3, .07), "Rw:Pa, Bayesian (orange: paper's HDI)", "mu.b4")
for i, (v, s_, l_, c_) in enumerate(((t.beta[c], t.se[c], "here", BLUE), (-2.9, 1.5, "paper", ORANGE))): ax[1].errorbar(v, i, xerr=1.96 * s_, fmt="o", color=c_, capsize=3)
ax[1].axvline(0, color="#191919", ls="--", lw=1); ax[1].set(yticks=[0, 1], yticklabels=["here", "paper"], ylim=(-.6, 1.6), xlabel="Rw:Pa coefficient, 95% interval", title="Mixed model: the interval touches zero"); plt.show()
''','claim:fig2d-ambiguity-spares-reward-weight')
n.result('fig2d-ambiguity-spares-reward-weight')
n.md("""## The cognitive models

Prospect theory with tau_i, the share of the hidden area taken into the decision (Eqs 1 to 18). Two forms are fitted. The
**Methods form** is the one the criteria name: a logistic rule beta_1 (U - beta_0), participants' tau_i, alpha and gamma
truncated at zero, wide uniform priors. The **code form** follows the deposited JAGS files: no truncation, narrower priors,
beta_0 + beta_1 U.""".replace('**Methods form**','Methods form').replace('**code form**','code form'))
n.claim('fig2c-tau-i-model-fits-best','The tau_i model fits best')
n.code('''
order = ["null", "logit", "tau_b", "tau", "Wr"]; paperD = dict(null=1739, logit=1561, tau_b=1527, tau=1510, Wr=1507)
rows = {(f, m): S[(m, f if m != "logit" else "methods", 0)] for f in ("methods", "code") for m in order}
T = pd.DataFrame(rows).T; T["paper DIC"] = [paperD[m] for _, m in T.index]; print(T.round(1).to_string())
for f in ("methods", "code"):
    for cr in ("DIC", "LOOIC"):
        x = {m: T.loc[(f, m), cr] - T.loc[(f, "tau"), cr] for m in ("null", "logit", "tau_b", "Wr")}; print(f"{f:8s}{cr:6s} minus tau_i:", {m: round(float(v), 1) for m, v in x.items()}, "| tau_i lowest of the deciding four:", all(x[m] > 0 for m in ("null", "logit", "tau_b")))
for j in (1000, 2000, 3000, 4000): print(f"seed +{j} (one short chain) DIC, LOOIC minus tau_i:", {m: (round(S[m, "methods", j]["DIC"] - S["tau", "methods", j]["DIC"], 1), round(S[m, "methods", j]["LOOIC"] - S["tau", "methods", j]["LOOIC"], 1)) for m in ("null", "logit", "tau_b")})
fig, ax = plt.subplots(1, 2, figsize=(8, 3), sharey=True)
for a, cr in zip(ax, ("DIC", "LOOIC")):
    for f, c_, mk in (("methods", BLUE, "o"), ("code", AQUA, "s")): a.scatter(T.loc[f, cr], range(5), color=c_, marker=mk, s=40, label=f"{f} form", zorder=3)
    if cr == "DIC": a.scatter([paperD[m] for m in order], range(5), color=ORANGE, marker="D", s=26, label="paper", zorder=3)
    a.set(xlabel=cr + " (lower is better)", yticks=range(5), yticklabels=order)
ax[0].legend(fontsize=7); fig.suptitle("Fit of the models", fontsize=10); plt.show()
''','claim:fig2c-tau-i-model-fits-best')
n.result('fig2c-tau-i-model-fits-best')
n.claim('fig2d-tau-i-above-one','tau_i is above 1')
n.code('''
for f in ("methods", "code"):
    q = fits["tau", f, 0]; x = pdm.summ(q["mu.tau"], 1.); pmn = q["tau"].mean((0, 1)); med = np.median(q["tau"], (0, 1))
    print(f"{f} form: mu.tau_i mean {x['mean']:.3f}, HDI {x['lo']:.3f} to {x['hi']:.3f}, p_MCMC against 1 {x['p']:.3f}, rhat {x['rhat']:.3f}; sigma: see below")
    print(f"   participants: mean of posterior means {pmn.mean():.2f}, medians {med.min():.2f} to {med.max():.2f}, above 1 in {(med > 1).sum()} of 38")
    g_ = np.mean(q["tau"], -1); print(f"   mean of the 38 participants' tau_i, per draw: {g_.mean():.2f}, HDI {pdm.hdi(g_)[0]:.2f} to {pdm.hdi(g_)[1]:.2f}, p_MCMC against 1 {pdm.p_mcmc(g_, 1.):.3f}")
print("expected 1.8 within 0.6; S1 Table and the Results: HDI 1.2 to 2.4, p = 0.001"); seeds("tau", "tau", 1.)
fig, ax = plt.subplots(1, 2, figsize=(8, 3))
for f, c_ in (("methods", BLUE), ("code", AQUA)):
    ax[0].hist(np.ravel(fits["tau", f, 0]["mu.tau"]), 60, range=(0, 4), histtype="step", lw=2, color=c_, label=f"{f} form")
    ax[1].plot(np.sort(np.median(fits["tau", f, 0]["tau"], (0, 1))), np.arange(1, 39), ".", color=c_, label=f"{f} form")
ax[0].axvspan(1.2, 2.4, ymin=.92, color=ORANGE, alpha=.5, lw=0, label="paper's HDI"); ax[0].set(xlabel="group parameter mu.tau_i (range shown 0 to 4)", yticks=[], title="Group mean of tau_i"); ax[1].set(xlabel="participant's tau_i (posterior median)", ylabel="participants, sorted", title="tau_i by participant")
for a in ax: a.axvline(1, color="#191919", ls="--", lw=1); a.legend(fontsize=7)
plt.show()
''','claim:fig2d-tau-i-above-one')
n.result('fig2d-tau-i-above-one')
n.claim('fig2e-tau-i-predicts-shift','A higher tau_i goes with a larger shift',"Two readings of the shift: (a) the difference in rates, ambiguity minus no ambiguity; (b) the participant's random slope of ambiguity in the mixed model above.")
n.code('''
import itertools
z = lambda x: (x - x.mean()) / x.std(ddof=1)
sh = {"(a) rate difference": (ra[1] - ra[0]).values, "(a) without ties": (rb[1] - rb[0]).values, "(b) random slope": Pm["ranef"][np.argsort(Pm["groups"]), 1]}
subs = list(ra.index); res = {}
for f in ("methods", "code"):
    q = fits["tau", f, 0]; med = {v: np.median(q[v], (0, 1)) for v in ("tau", "t1", "gamma", "alpha", "t0")}
    X = np.c_[np.ones(38), *[z(med[v]) for v in ("tau", "t1", "gamma", "alpha", "t0")]]
    for name, y in sh.items():
        rho, p = stats.spearmanr(med["tau"], y); b, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ b; df_ = 38 - 6; se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * (e @ e) / df_)
        res[f, name] = (rho, p, b[1], se[1], b[1] / se[1], 2 * stats.t.sf(abs(b[1] / se[1]), df_))
print(pd.DataFrame(res, index=["rho", "p", "beta tau_i", "s.e.", "t", "p (regression)"]).T.round(5).to_string()); print("expected rho -0.76 within 0.076; regression beta -0.24, t = -9.7, d.f. 32")
for j in (1000, 2000, 3000, 4000):
    m_ = np.median(fits["tau", "methods", j]["tau"], (0, 1)); print(f"seed +{j}: rho", {n_: round(float(stats.spearmanr(m_, y)[0]), 3) for n_, y in sh.items()})
fig, ax = plt.subplots(1, 2, figsize=(7.5, 3)); m_ = np.median(fits["tau", "methods", 0]["tau"], (0, 1))
for a, n_ in zip(ax, ("(a) rate difference", "(b) random slope")): a.scatter(m_, sh[n_], s=20, color=BLUE, edgecolor="white", lw=.4); a.set(xlabel="tau_i (posterior median, Methods form)", ylabel="shift", title=f"{n_}: rho = {res['methods', n_][0]:.2f} (paper -0.76)"); a.axhline(0, color=GREY, lw=.8)
plt.show()
''','claim:fig2e-tau-i-predicts-shift')
n.result('fig2e-tau-i-predicts-shift')
n.claim('fig2d-no-laterality-bias','No laterality bias')
n.code('''
for f in ("methods", "code"):
    x = pdm.summ(fits["tau_b", f, 0]["mu.taub"], .5); print(f"{f} form: mu.tau_b mean {x['mean']:.3f}, HDI {x['lo']:.3f} to {x['hi']:.3f}, p_MCMC against 0.5 {x['p']:.3f}, rhat {x['rhat']:.3f}")
print("expected 0.5 within 0.04; HDI 0.46 to 0.54, p = 0.75"); seeds("tau_b", "taub", .5)
fig, ax = plt.subplots(figsize=(4.8, 2.8)); post(ax, fits["tau_b", "methods", 0]["mu.taub"], .5, (.46, .54), "tau_b, group mean (orange: paper's HDI)", "mu.tau_b (1 = all to the left)"); plt.show()
''','claim:fig2d-no-laterality-bias')
n.result('fig2d-no-laterality-bias')
n.claim('fig2d-no-reward-bias','No bias towards the greater reward')
n.code('''
for f in ("methods", "code"):
    x = pdm.summ(fits["Wr", f, 0]["mu.Wr"]); print(f"{f} form: mu.Wr mean {x['mean']:.3f}, HDI {x['lo']:.3f} to {x['hi']:.3f}, p_MCMC against 0 {x['p']:.3f}, rhat {x['rhat']:.3f}")
print("the paper: 0.5, HDI -0.05 to 1.3, p = 0.08"); seeds("Wr", "Wr")
fig, ax = plt.subplots(figsize=(5.2, 2.8))
for f, c_ in (("methods", BLUE), ("code", AQUA)): ax.hist(np.ravel(fits["Wr", f, 0]["mu.Wr"]), 60, range=(-3, 3), histtype="step", lw=2, color=c_, label=f"{f} form")
ax.axvline(0, color="#191919", ls="--", lw=1); ax.axvspan(-.05, 1.3, ymin=.92, color=ORANGE, alpha=.5, lw=0, label="paper's HDI"); ax.set(xlabel="mu.Wr (range shown -3 to 3)", yticks=[], title="Bias towards the greater reward under ambiguity"); ax.legend(fontsize=7); plt.show()
''','claim:fig2d-no-reward-bias')
n.result('fig2d-no-reward-bias')
n.md("""## Claims that could not be tested

- The stimulation and EEG claims (Figures 4, 5 and 6) need each trial's choice. The EEG files store the reaction time in its
  place for 23 of 24 participants (see the finding above), and the markers of the recordings hold no choice either. The reward
  is missing as well, and the OSF workspace covers the fMRI sample only.
- The replication sample (S1 Fig) is not in the dataset. The paper points to OSF, where the component for the raw behaviour,
  43ya7, lists no files.""")
n.md("## Summary\n\n"+R.get('summary-beh','TODO')+"\n\n"+SENT)
n.save('behavior.ipynb')
E
cd $TMPDIR/gen && ../env/v/bin/python beh.py 2>&1 | tail -3; date -u
```

```
1
    s.md(f"## {title}\n\nClaim `{i}`: {C[i]['statement']}\n\n> {C[i].get('quote','(a link, not a claim of the paper)')}\n\n{extra}")
                                       ~^^^
KeyError: 'osf-reward-link'
Sat Jan  2 00:01:24 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen/addlink.py <<'E'
import re,yaml
p='claims/valdebenito-oyarzo-2024.yaml';s=open(p).read();orig=yaml.safe_load(s)
if 'osf-reward-link' not in s:
    link='''- id: osf-reward-link
  kind: link
  statement: The rewards in the authors' R workspace on OSF can be linked to the participants and trials
    of the dataset's fMRI session.
  source: Data Availability Statement; OSF zd3g7, component yptue, model_fMRI_23082022.RData
  data: with_inputs
  criterion: Added by the author of attempt 01, before any claim that uses the rewards was judged. The
    events files hold no reward. The workspace holds, by trial, the reward of the left option with the
    hidden proportion, the visible probability and the choice, for participants numbered 1 to 38
    without a BIDS label. Each is matched to the BIDS subject that agrees with it on the most trials in
    hidden proportion and visible share. The link holds (reproduced) when every participant matches a
    different subject on all 40 trials, no other subject matches on more than half of them, and the
    choices, which the match does not use, agree on all trials. It is partially reproduced when that
    is so for at least 30 of the 38 participants, and not reproduced below that.
'''
    s=s.replace('\nclaims:\n','\nclaims:\n'+link,1)
use=['logit-probability-and-reward-weights','fig2d-ambiguity-lowers-probability-weight','fig2d-ambiguity-spares-reward-weight','fig2c-tau-i-model-fits-best','fig2d-tau-i-above-one','fig2e-tau-i-predicts-shift','fig2d-no-laterality-bias','fig2d-no-reward-bias','fig2d-prediction-error-lowers-tau-i','feedback-valency-no-effect-on-tau-i','tau-i-beats-discount-model','figs2-tau-i-recovery','figs3-simulated-tau-i-consequences','prediction-error-mcc-both-conditions','no-reward-prediction-error-activity','parietal-bold-attenuates-shift','mcc-bold-no-effect-on-shift']+[q['id'] for q in orig['claims'] if q['id'].startswith('fig3')]
parts=re.split(r'(?m)^(?=- id: )',s)
for k,b in enumerate(parts):
    m=re.match(r'- id: (\S+)',b)
    if m and m[1] in use and not re.search(r'(?m)^  data:',b):
        b=re.sub(r'(?m)^  criterion:','  data: with_inputs\n  criterion:',b,count=1)
        if re.search(r'(?m)^  depends_on:\n',b): b=re.sub(r'(?m)^  depends_on:\n(\s*)- ',r'  depends_on:\n\1- osf-reward-link\n\1- ',b,count=1)
        elif re.search(r'(?m)^  depends_on: \[',b): b=re.sub(r'(?m)^  depends_on: \[','  depends_on: [osf-reward-link, ',b,count=1)
        else: b=b.replace('  data: with_inputs\n','  depends_on:\n  - osf-reward-link\n  data: with_inputs\n',1)
        parts[k]=b
s=''.join(parts);new=yaml.safe_load(s);n={q['id']:q for q in new['claims']}
for q in orig['claims']:
    for k in ('statement','criterion','expected','quote','source','statistics'): assert n[q['id']].get(k)==q.get(k),q['id']
    if q['id'] in use: assert n[q['id']]['data']=='with_inputs' and 'osf-reward-link' in n[q['id']]['depends_on']
open(p,'w').write(s)
E
$TMPDIR/env/v/bin/python $TMPDIR/gen/addlink.py && git diff --stat && cd $TMPDIR/gen && ../env/v/bin/python beh.py; cd -; grep -n "source\|links" $TMPDIR/gen/beh.py | grep -n "data.*elsewhere" ; date -u
```

```
claims/valdebenito-oyarzo-2024.yaml | 77 +++++++++++++++++++++++++++++++++++++
 1 file changed, 77 insertions(+)

Sat Jan  2 00:01:40 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR; env/v/bin/python - <<'E'
import pandas as pd,numpy as np
d=pd.read_pickle('d.pkl');print(d.columns.tolist())
d['obj']=d.pv*(1-d.a)+d.a/2
print(d.groupby(['a','pv','p']).size().unstack().fillna(0).astype(int).iloc[:30].to_string())
print(d.groupby('amb').apply(lambda x:pd.Series(dict(p_pv=(x.p-x.pv).abs().max(),p_obj=(x.p-x.obj).abs().max()))))
pc=np.where(d.y==1,d.p,1-d.p);po=np.where(d.y==1,d.obj,1-d.obj)
for a in(0,1):
    i=d.amb==a;print(a,np.corrcoef(d.win[i],pc[i])[0,1],np.corrcoef(d.win[i],po[i])[0,1],d.win[i].mean(),pc[i].mean(),po[i].mean())
E
```

```
['sub', 'onset', 'rt', 'response', 'a', 'pv', 'p', 'fb_onset', 'win', 'trial', 'o', 'y', 'amb', 'major', 'tie', 's']
p             0.1  0.2  0.3  0.4  0.5  0.6  0.7  0.8  0.9
a   pv                                                   
0.0 0.100000  132    0    0    0    0    0    0    0    0
    0.200000    0   81    0    0    0    0    0    0    0
    0.300000    0    0   68    0    0    0    0    0    0
    0.400000    0    0    0   95    0    0    0    0    0
    0.500000    0    0    0    0   71    0    0    0    0
    0.600000    0    0    0    0    0   75    0    0    0
    0.700000    0    0    0    0    0    0   80    0    0
    0.800000    0    0    0    0    0    0    0   86    0
    0.900000    0    0    0    0    0    0    0    0   72
0.4 0.020833    8    2    0    0    0    0    0    0    0
    0.023098    0    1    0    0    0    0    0    0    0
    0.026437    0    0    1    0    0    0    0    0    0
    0.027526    1    0    0    0    0    0    0    0    0
    0.031362    1    0    0    0    0    0    0    0    0
    0.036233    0    0    0    1    0    0    0    0    0
    0.036595    1    0    0    0    0    0    0    0    0
    0.039402    1    0    0    0    0    0    0    0    0
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev.py <<'E'
"""dev.py nb [dry]  : executes the cells, caching JAGS fits and the preprocessing; figures to fig/"""
import sys,os,hashlib,pickle,time,traceback
T=os.environ['TMPDIR'];ROOT='entries/valdebenito-oyarzo-2024'
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,ROOT);os.chdir(ROOT);sys.dont_write_bytecode=True
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt,nbformat,pdm,numpy as np
name=sys.argv[1];dry=len(sys.argv)>2
os.makedirs(T+'/fig',exist_ok=True);os.makedirs(T+'/jc',exist_ok=True)
real=pdm.run_jobs;rc=pdm._chain
if dry:
    def _chain(j): return rc(j[:6]+(100,100,400,4))
    _chain.__module__='pdm';_chain.__qualname__='_chain';pdm._chain=_chain
def cached(jobs,**k):
    def key(j): return ('dry' if dry else 'full')+hashlib.md5(pickle.dumps((pdm.jags_code(j[0],j[1]),{a:np.asarray(b).tobytes() for a,b in sorted(j[2].items())},j[0],j[1],j[3],j[4]))).hexdigest()
    todo={q:j for q,j in jobs.items() if not os.path.exists(f'{T}/jc/{key(j)}')}
    t=time.time()
    if todo:
        for q,v in real(todo,**k).items(): pickle.dump(v,open(f'{T}/jc/{key(jobs[q])}','wb'))
        print(f'[jags {len(todo)} jobs {time.time()-t:.0f} s]',flush=True)
    return {q:pickle.load(open(f'{T}/jc/{key(j)}','rb')) for q,j in jobs.items()}
pdm.run_jobs=cached
if name.startswith('fmri'):
    import pdm_fmri as pf
    c=pickle.load(open(T+'/preall.pkl','rb'))
    pf.standard_to_template=lambda std:(c[0],c[1]);pf.preprocess_all=None
    pre=lambda job:(job[0],c[2][job[0]]);pre.__module__='pdm_fmri';pre.__qualname__='preprocess';pf.preprocess=pre
nb=nbformat.read(name,as_version=4);ns={'__name__':'__main__'};tag=['cell']
def show():
    for i in plt.get_fignums(): plt.figure(i).savefig(f"{T}/fig/{name[:4]}-{tag[0].replace(':','_')}.png",dpi=80)
    plt.close('all')
plt.show=show
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tag[0]=(c.metadata.get('tags') or [f'cell{i}'])[0];t=time.time();print(f'\n######## {i} {tag[0]}',flush=True)
    try: exec(compile(c.source,tag[0],'exec'),ns)
    except Exception: traceback.print_exc(limit=-3,file=sys.stdout)
    print(f'[{time.time()-t:.1f} s]',flush=True)
E
cd $TMPDIR && time env/v/bin/python dev.py behavior.ipynb dry 2>&1 | tee beh.dry
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98192805-ae69-43c5-b577-6c1c97ed8ab7/tool-results/bm4svxi7x.txt

Preview (first 2KB):
######## 1 cell1
dataset ds004917 version 1.0.1
[8.6 s]

######## 3 sanity
876 files, 40.2 GB; 53 participants in participants.tsv
fMRI session: 38 participants (paper: 39 scanned, n = 38 in the tests). EEG/TMS session: 24. Both: ['05', '14', '21', '23', '24', '30', '36', '37', '44']
age 18 to 31 (the paper says 18 to 45)
fMRI trials per participant: [40] | with ambiguity: [20]
choices: {2: 760, 1: 760} (1 left, 2 right); reaction time 0.24 to 9.62 s, median 1.72
hidden proportion Pa: [np.float64(0.0), np.float64(0.4), np.float64(0.5), np.float64(0.6), np.float64(0.7), np.float64(0.8)] | visible share of the left option: [np.float64(0.020833), np.float64(0.023098), np.float64(0.025), np.float64(0.026437), np.float64(0.027526), np.float64(0.03125), np.float64(0.031362), np.float64(0.036233), np.float64(0.036595), np.float64(0.036783), np.float64(0.039402), np.float64(0.040372), np.float64(0.040548), np.float64(0.040863), np.float64(0.041314), np.float64(0.041319), np.float64(0.041667), np.float64(0.042396), np.float64(0.044992), np.float64(0.046316), np.float64(0.049873), np.float64(0.050292), np.float64(0.051311), np.float64(0.052086), np.float64(0.052396), np.float64(0.05263), np.float64(0.052995), np.float64(0.055823), np.float64(0.058517), np.float64(0.058831), np.float64(0.058867), np.float64(0.059393), np.float64(0.059744), np.float64(0.059775), np.float64(0.060804), np.float64(0.062149), np.float64(0.0625), np.float64(0.06323), np.float64(0.063964), np.float64(0.066106), np.float64(0.066114), np.float64(0.067032), np.float64(0.067063), np.float64(0.067305), np.float64(0.067666), np.float64(0.070254), np.float64(0.071729), np.float64(0.076683), np.float64(0.078485), np.float64(0.080666), np.float64(0.080843), np.float64(0.080929), 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 15,400p $TMPDIR/beh.dry | cut -c1-420; date -u
```

```
left reward (OSF workspace, 0 to 1 scale): [np.float64(0.1), np.float64(0.2), np.float64(0.3), np.float64(0.4), np.float64(0.5), np.float64(0.6), np.float64(0.7), np.float64(0.8), np.float64(0.9)]
participants without every degree of ambiguity: ['32']
no ambiguity: win against the chosen side's share, Spearman rho = 0.49, p = 1.2e-46 (the sides and the choice codes agree)
pc      0.1    0.2    0.3    0.4    0.5    0.6    0.7    0.8    0.9
mean   0.07   0.25   0.31   0.35   0.46   0.54   0.68    0.8    0.9
size  27.00  32.00  52.00  80.00  71.00  90.00  96.00  135.0  177.0
[0.3 s]

######## 5 finding-eeg-response-is-rt
session sub  trials  response_equals_rt  response_is_1_or_2
    eeg  02     240                 240                   0
    eeg  04     240                 240                   0
    eeg  05     240                 240                   0
    eeg  07     240                 240                   0
    eeg  14     240                 240                   0
    eeg  17     240                 240                   0
    eeg  19     240                 240                   0
    eeg  21     240                 240                   0
    eeg  23     240                 240                   0
    eeg  24     240                 240                   0
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gen; python3 - <<'E'
s=open('beh.py').read()
s=s.replace('''"| visible share of the left option:", sorted(d.pv.unique()))''','''"| visible share of the left option: %.3f to %.3f" % (d.pv.min(), d.pv.max()))''')
s=s.replace('''print("hidden proportion Pa:", sorted(d.a.unique()),''','''print("hidden proportion Pa:", d.a.round(2).value_counts().sort_index().to_dict(),''')
s=s.replace('''sorted(np.round(d.o.unique(), 3)))''','''sorted(np.round(d.o.unique(), 3).tolist()))''')
s=s.replace(''', rhat {x['rhat']:.3f}; sigma: see below")''',''', rhat {x['rhat']:.3f}")''')
s=s.replace('''sorted({x for e in events.values() for x in e.duration.unique()}))''','''sorted({int(x) for e in events.values() for x in e.duration.unique()}))''')
s=s.replace('dict(pd.Series(st).value_counts())','pd.Series(st).value_counts().to_dict()').replace('dict(pd.Series(list(ex.map(lambda f: status(files[f]), bold))).value_counts())','pd.Series(list(ex.map(lambda f: status(files[f]), bold))).value_counts().to_dict()')
s=s.replace('{tuple(np.round(h[2][1:5], 2)) for h in hd}','{tuple(round(float(x), 2) for x in h[2][1:5]) for h in hd}')
s=s.replace('(round(S[m, "methods", j]["DIC"] - S["tau", "methods", j]["DIC"], 1), round(S[m, "methods", j]["LOOIC"] - S["tau", "methods", j]["LOOIC"], 1))','tuple(round(float(S[m, "methods", j][q] - S["tau", "methods", j][q]), 1) for q in ("DIC", "LOOIC"))')
s=s.replace('{f"{q[0]} {q[1]}": round(max(','{f"{q[0]} {q[1]}": round(float(max(').replace('if n_.startswith("mu.")), 3) for q in fits','if n_.startswith("mu."))), 3) for q in fits')
open('beh.py','w').write(s)
E
cat > mod.py <<'E'
from lib import *
n=NB()
T=['fig2d-prediction-error-lowers-tau-i','feedback-valency-no-effect-on-tau-i','tau-i-beats-discount-model','figs2-tau-i-recovery','figs3-simulated-tau-i-consequences']
n.md(f"""# Valdebenito-Oyarzo et al. (2024): prediction errors, the discount model and simulations

Paper: doi:10.1371/journal.pbio.3002452, "The parietal cortex has a causal role in ambiguity computations in humans".

{VERS} Files read here: every `sub-*/func/*_events.tsv`.

{TEXT} The rewards come from the authors' workspace on OSF, linked to the dataset in `behavior.ipynb`
(claim `osf-reward-link`), where the other claims on behaviour and the data checks are.

{table(T,'tested here')}

Neither the prediction error model nor the discount model has a printed equation or a deposited script. Their form here follows
the readings in the claims file; the parts the text leaves open are run in each reading.""")
n.code('''
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import warnings
import numpy as np, pandas as pd
from scipy import stats
import pdm
from pdm import BLUE, ORANGE, AQUA, GREY
warnings.filterwarnings("ignore")
pd.set_option("display.width", 160, "display.max_columns", 30)
plt = pdm.style()
print("dataset", pdm.DATASET, "version", pdm.VERSION)
files = pdm.list_files(); files = {k: v for k, v in files.items() if "/func/" in k}
events = pdm.load_events(files); osf = pdm.load_osf(); links = pdm.link(osf, events)
d = pdm.fmri_table(events, osf, links); D = pdm.jags_data(d)
''')
n.md("## Data check")
n.code('''
print(d["sub"].nunique(), "participants,", len(d), "trials,", int(d.amb.sum()), "with ambiguity; OSF link holds on all trials:", bool(((links.match == 40) & (links.same_choice == 40)).all()))
print("left reward %.1f to %.1f; visible share %.3f to %.3f; Pa %s; win rate %.3f; feedback missing in %d trials" % (d.o.min(), d.o.max(), d.pv.min(), d.pv.max(), sorted(d.a.round(2).unique().tolist()), d.win.mean(), d.win.isna().sum()))
print("trials with a preceding trial in the run:", int(D["use_c"].sum()), "| whose preceding trial had ambiguity:", int(D["use_d"].sum()))
print("preceding PPE computed with tau_i = 1: %.2f to %.2f" % (D["ppe1"][D["use_c"] > 0].min(), D["ppe1"][D["use_c"] > 0].max()))
''','sanity')
n.md("""## Fits

The readings of the prediction error model are `pe_ac`, `pe_ad`, `pe_bc` and `pe_bd`: P_all in the prediction error uses (a) the
participant's tau_i or (b) tau_i = 1, and the preceding trial is (c) any trial or (d) an ambiguity trial only. Those of the discount
model are `disc_a`, with the paper's probability weighting, and `disc_b`, the formulation of Levy et al. (2010) without it. All are
in the Methods' form with 3 chains. Fits in the form of the deposited code, and under four more seeds, use one shorter chain.
The two parameters of the prediction error model are judged on the same fits, which start from the seed of the first claim.""")
n.code('''
sp, sd, st_ = (pdm.seed_of(c) for c in ("fig2d-prediction-error-lowers-tau-i", "tau-i-beats-discount-model", "fig2d-tau-i-above-one"))
PE, DISC = ("pe_ac", "pe_ad", "pe_bc", "pe_bd"), ("disc_a", "disc_b")
jobs = {(m, "methods", 0): (m, "methods", D, sp, False) for m in PE}
jobs.update({(m, "methods", 0): (m, "methods", D, sd, False) for m in DISC}); jobs["tau", "methods", 0] = ("tau", "methods", D, st_, False)
jobs.update({(m, "code", 0): (m, "code", D, sp if m in PE else sd, True) for m in ("pe_ac", "tau") + DISC})
jobs.update({(m, "methods", j): (m, "methods", D, (sp if m in PE else sd) + j, True) for m in ("pe_ac", "tau") + DISC for j in (1000, 2000, 3000, 4000)})
fits = pdm.run_jobs(jobs)
S = {q: pdm.fit_stats(q[0], q[1], fits[q], D) for q in fits}
print(pd.DataFrame({q: S[q] for q in S if q[2] == 0}).T.round(1).to_string())
print("\\nlargest Gelman-Rubin statistic of the group means:", {q[0]: round(float(max(pdm.rhat(v) for n_, v in fits[q].items() if n_.startswith("mu."))), 3) for q in fits if q[1:] == ("methods", 0)})
''')
def pe(i,par,title,tail,paper,conf):
    n.claim(i,title,tail)
    n.code(f'''
rows = {{}}
for m, f in [(m, "methods") for m in PE] + [("pe_ac", "code")]:
    rows[f"{{m[3]}}, {{m[4]}} ({{f}} form)"] = pdm.summ(fits[m, f, 0]["mu.{par}"])
R_ = pd.DataFrame(rows).T; print(R_.round(3).to_string()); print("{paper}")
x = [pdm.summ(fits["pe_ac", "methods", j]["mu.{par}"]) for j in (0, 1000, 2000, 3000, 4000)]
print("reading a, c under the five seeds: mean", [round(float(v["mean"]), 2) for v in x], "p", [round(float(v["p"]), 3) for v in x])
pm = fits["pe_ac", "methods", 0]["{par}"].mean((0, 1)); print(f"reading a, c, participants' posterior means: {{pm.min():.2f}} to {{pm.max():.2f}}, below zero in {{(pm < 0).sum()}} of 38")
fig, ax = plt.subplots(figsize=(6, 2.8))
for i, (k, r) in enumerate(R_.iloc[:4].iterrows()): ax.plot([r.lo, r.hi], [i, i], color=BLUE, lw=3); ax.plot(r["mean"], i, "o", color=BLUE, ms=8, mec="white")
ax.plot({conf[1]}, [4, 4], color=ORANGE, lw=3); ax.plot({conf[0]}, 4, "D", color=ORANGE, ms=7, mec="white")
ax.axvline(0, color="#191919", ls="--", lw=1); ax.set(yticks=range(5), yticklabels=list(R_.index[:4]) + ["paper"], xlabel="group mean of beta, with 95% HDI", title="{conf[2]}"); ax.invert_yaxis(); plt.show()
''',f'claim:{i}')
    n.result(i)
pe(T[0],'bp','A larger prediction error lowers tau_i on the next trial',"Adopted where the readings differ: (a, c). The Methods compute uPE-P_all with each participant's tau_i, and the Results say \"in the subsequent trial\" without limiting it to ambiguity.","the paper: -0.87, HDI -1.5 to -0.21, p < 0.001; expected within 0.645",("-.87","[-1.5, -.21]","Effect of the prediction error on the next tau_i"))
pe(T[1],'bv','Winning does not change tau_i',"The same fits; a claim of absence.","the paper: -0.1, HDI -0.31 to 0.09, p = 0.3",("-.1","[-.31, .09]","Effect of a win on the next tau_i"))
n.claim(T[2],'The tau_i model against a discount model')
n.code('''
def diff(m, f, j): return {c: float(S[m, f, j][c] - S["tau", f, j][c]) for c in ("DIC", "LOOIC")}
T = pd.DataFrame({(m, f): diff(m, f, 0) for f in ("methods", "code") for m in DISC}).T
print("discount model minus tau_i model (positive favours tau_i); expected DIC 19.5 within 1.95, LOOIC 50.2 within 5.02"); print(T.round(1).to_string())
for m in DISC: print(m, "under seeds +1000 to +4000 (DIC, LOOIC):", [tuple(round(v, 1) for v in diff(m, "methods", j).values()) for j in (1000, 2000, 3000, 4000)])
for m in DISC: print(m, "delta, group mean:", {k: round(float(v), 3) for k, v in pdm.summ(fits[m, "methods", 0]["mu.delta"]).items()})
lt, per = pdm.loglik("tau", "methods", fits["tau", "methods", 0], D).mean(0), {}
for m in DISC: per[m] = pd.Series(2 * (lt - pdm.loglik(m, "methods", fits[m, "methods", 0], D).mean(0))).groupby(d["sub"].values).sum(); print(f"{m}: mean deviance lower under tau_i in {(per[m] > 0).sum()} of 38 participants; sum {per[m].sum():.1f}")
fig, ax = plt.subplots(1, 2, figsize=(8, 3))
for i, c in enumerate(("DIC", "LOOIC")):
    for k, m in enumerate(DISC): ax[0].barh(i + (k - .5) * .36, T.loc[(m, "methods"), c], .32, color=(BLUE, AQUA)[k], label=f"discount model {m[-1]}" if i == 0 else None)
    ax[0].plot((19.5, 50.2)[i], i, "D", color=ORANGE, ms=8, label="paper" if i == 0 else None)
ax[0].axvline(0, color="#191919", lw=1); ax[0].set(yticks=[0, 1], yticklabels=["DIC", "LOOIC"], xlabel="discount minus tau_i", title="Positive favours the tau_i model"); ax[0].legend(fontsize=7)
for k, m in enumerate(DISC): ax[1].plot(np.sort(per[m]), np.arange(38), ".", color=(BLUE, AQUA)[k], label=f"discount model {m[-1]}")
ax[1].axvline(0, color="#191919", lw=1, ls="--"); ax[1].set(xlabel="difference in mean deviance", ylabel="participants, sorted", title="By participant"); ax[1].legend(fontsize=7); plt.show()
''',f'claim:{T[2]}')
n.result(T[2])
n.md("""## Simulations

Every participant meets the trials they met. Their alpha, gamma, beta_0 and beta_1 are fixed at the posterior means of the tau_i
model above, and everyone gets the same generative tau_i. The grid of generative values, 0, 0.5, 1, 1.5, 2 and 3, is a choice: the
paper does not give its own.""")
n.claim(T[3],'Recovery of tau_i')
n.code('''
GRID = (0., .5, 1., 1.5, 2., 3.)
base = {k: fits["tau", "methods", 0][k].mean((0, 1))[None, None] for k in ("alpha", "gamma", "t0", "t1")}
def p_left(tau): return pdm.predict("tau", "methods", {**base, "tau": np.full((1, 1, 38), float(tau))}, D)[0]
sr = pdm.seed_of("figs2-tau-i-recovery"); jobs = {}
for j in (0, 1000, 2000, 3000, 4000):
    rng = np.random.default_rng(sr + j)
    for g in GRID: jobs[g, j] = ("tau", "methods", pdm.jags_data(d, y=(rng.random(len(d)) < p_left(g)).astype(int)), sr + j, j > 0)
rec = pdm.run_jobs(jobs)
def judge(j):
    rows = []
    for g in GRID:
        q = rec[g, j]; x = pdm.summ(q["mu.tau"], g); pop = q["tau"].mean(-1); lo, hi = pdm.hdi(pop)
        rows.append((g, x["mean"], x["lo"], x["hi"], x["lo"] <= g <= x["hi"], pop.mean(), lo, hi, lo <= g <= hi, x["rhat"]))
    return pd.DataFrame(rows, columns=["generative", "mu.tau_i", "lo", "hi", "inside", "mean of participants", "lo ", "hi ", "inside ", "rhat"])
R0 = judge(0); print(R0.round(3).to_string(index=False))
print("(the prior of mu.tau_i starts at 0.01, so a generative value of 0 can never lie inside its HDI)")
for j in (0, 1000, 2000, 3000, 4000):
    r = judge(j); a = r.inside | ((r.generative == 0) & (r.lo < .05)); print(f"seed +{j}: inside the HDI: {int(r.inside.sum())} of 6 ({int(a.sum())} of 6 when an HDI that starts below 0.05 counts for 0); recovered means {r['mu.tau_i'].round(2).tolist()}, in order: {bool(np.all(np.diff(r['mu.tau_i']) > 0))}; participants' means in order: {bool(np.all(np.diff(r['mean of participants']) > 0))}")
fig, ax = plt.subplots(figsize=(5, 3.8)); ax.plot([0, 3], [0, 3], color="#191919", ls="--", lw=1, label="perfect recovery")
for c, l, h, c_, lab, dx in (("mu.tau_i", "lo", "hi", BLUE, "group parameter mu.tau_i", -.03), ("mean of participants", "lo ", "hi ", AQUA, "mean of participants' tau_i", .03)):
    ax.vlines(R0.generative + dx, R0[l], R0[h], color=c_, lw=2.5); ax.plot(R0.generative + dx, R0[c], "o", color=c_, ms=7, mec="white", label=lab)
ax.set(xlabel="generative tau_i", ylabel="recovered, posterior mean and 95% HDI", title="Recovery of tau_i from simulated choices"); ax.legend(fontsize=7); plt.show()
''',f'claim:{T[3]}')
n.result(T[3])
n.claim(T[4],'What a higher tau_i does in simulations',"Wins are drawn from the objective probability, the visible part plus half the hidden part, and 200 simulated sessions are averaged for each tau_i. The PPE uses the generative tau_i in P_all; a variant uses tau_i = 1.")
n.code('''
PV, Am, r_ = D["PV"], D["Am"], D["Rw"]; obj = PV + Am / 2; tie = np.isclose(d.pv, .5).astype(bool)
def simulate(seed, grid, runs=200):
    rng = np.random.default_rng(seed); out = []
    for g in grid:
        left = rng.random((runs, len(d))) < p_left(g); win = rng.random((runs, len(d))) < np.where(left, obj, 1 - obj)
        pall = (PV + Am * .5 * g) / (1 - Am + g * Am); pc, p1, rc = np.where(left, pall, 1 - pall), np.where(left, obj, 1 - obj), np.where(left, r_, 1 - r_)
        got = win * rc; out.append(dict(tau=g, reward=got.mean(), win=win.mean(), probable=np.where(left, PV > 1 - Am - PV, PV < 1 - Am - PV)[:, ~tie].mean(), richer=(rc > .5)[:, ~np.isclose(r_, .5)].mean(),
                   PPE=np.abs(win - pc).mean(), RPE_a=np.abs(got - pc * rc).mean(), RPE_b=np.abs(got - rc).mean(), PPE_tau1=np.abs(win - p1).mean()))
    return pd.DataFrame(out).set_index("tau")
s3 = pdm.seed_of("figs3-simulated-tau-i-consequences"); W = simulate(s3, GRID); fine = simulate(s3 + 1, np.arange(0, 3.01, .125))
print(W.round(4).to_string())
def judge3(W):
    rho = {c: float(stats.spearmanr(W.index, W[c])[0]) for c in W}
    return {"reward rises": rho["reward"] > 0, "RPE rises (a)": rho["RPE_a"] > 0, "RPE rises (b)": rho["RPE_b"] > 0, "winning falls": rho["win"] < 0, "probable choices fall": rho["probable"] < 0, "PPE peak in 0.5 to 1.5": .5 <= W.PPE.idxmax() <= 1.5}, {k: round(v, 2) for k, v in rho.items()}
ok, rho = judge3(W); print("Spearman over the grid:", rho); print({k: bool(v) for k, v in ok.items()}); print("PPE maximum at tau_i =", W.PPE.idxmax(), "| on a grid of 0.125:", fine.PPE.idxmax(), "| PPE with tau_i = 1 in P_all, maximum at", fine.PPE_tau1.idxmax())
for j in (1000, 2000, 3000, 4000): w = simulate(s3 + j, GRID); print(f"seed +{j}:", {k: bool(v) for k, v in judge3(w)[0].items()}, "PPE maximum at", w.PPE.idxmax())
fig, ax = plt.subplots(1, 5, figsize=(12, 2.6))
for a, (c, t_) in zip(ax, (("reward", "mean reward"), ("win", "rate of winning"), ("probable", "choice of the more probable"), ("PPE", "mean PPE"), ("RPE_a", "mean RPE"))):
    a.plot(fine.index, fine[c], color=BLUE, lw=2); a.plot(W.index, W[c], "o", color=BLUE, ms=6, mec="white"); a.set(title=t_, xlabel="generative tau_i")
    if c == "PPE": a.axvspan(.5, 1.5, color=ORANGE, alpha=.2, lw=0)
    if c == "RPE_a": a.plot(fine.index, fine.RPE_b, color=AQUA, lw=2); a.annotate("(a)", (2.6, fine.RPE_a.iloc[-4])); a.annotate("(b)", (2.6, fine.RPE_b.iloc[-4]))
fig.suptitle("Simulated sessions; orange: the band in which the PPE should peak", fontsize=9); plt.show()
''',f'claim:{T[4]}')
n.result(T[4])
n.md("## Summary\n\n"+R.get('summary-mod','TODO')+"\n\n"+SENT)
n.save('models.ipynb')
E
../env/v/bin/python beh.py && ../env/v/bin/python mod.py; cd $TMPDIR && env/v/bin/python dev.py models.ipynb dry 2>&1 | cut -c1-600; date -u
```

```
######## 1 cell1
dataset ds004917 version 1.0.1
[6.5 s]

######## 3 sanity
38 participants, 1520 trials, 760 with ambiguity; OSF link holds on all trials: True
left reward 0.1 to 0.9; visible share 0.021 to 0.979; Pa [0.0, 0.4, 0.5, 0.6, 0.7, 0.8]; win rate 0.562; feedback missing in 0 trials
trials with a preceding trial in the run: 1482 | whose preceding trial had ambiguity: 722
preceding PPE computed with tau_i = 1: 0.10 to 0.90
[0.0 s]

######## 5 cell5
[jags 26 jobs 49 s]
                     DIC   LOOIC  deviance    sd  high_k
pe_ac  methods 0  1604.9  1455.6    1323.9  23.7   119.0
pe_ad  methods 0  1520.4  1435.9    1310.8  20.5    77.0
pe_bc  methods 0  1504.7  1435.0    1314.1  19.5    98.0
pe_bd  methods 0  1815.2  1448.4    1318.2  31.5   111.0
disc_a methods 0  1499.5  1441.7    1334.9  18.1    53.0
disc_b methods 0  1473.3  1432.5    1336.2  16.6    24.0
[... 84 more lines not kept]
```

**Agent**

Both behaviour notebooks run. Now the imaging notebook.

**Agent calls Bash**

```bash
cd $TMPDIR/gen; python3 - <<'E'
p='entries/valdebenito-oyarzo-2024/pdm_fmri.py';s=open(p).read()
s=s.replace('''def first_level(job):
    """All designs for one participant, in standard space."""
    name, S, v = job''','''def first_level(job):
    """The designs of one structure for one participant, in standard space."""
    name, S, v, structure = job''')
s=s.replace('''for key, (cols, want) in designs(v, len(S["Y"])).items()
''','''for key, (cols, want) in designs(v, len(S["Y"])).items() if key[2] == structure
''')
s+='''

# ---------------------------------------------------------------- clock check and plots

def clock_check(job):
    """How well the signal follows the task when the events are shifted in time. V1: R2 of decision and feedback
    periods. Hand area: correlation of right minus left motor cortex with the side chosen, at the response."""
    S, v, side, masks, shifts = job
    T = len(S["Y"])
    K = highpass(T)
    n = np.ones(len(side))
    y, lat = roi_series(S, masks["V1"]), roi_series(S, masks["M1 R"]) - roi_series(S, masks["M1 L"])
    out = []
    for q in shifts:
        x = K @ np.stack([convolve(v["on"] + q, v["rt"], n, T), convolve(v["fb"] + q, 3 * n, n, T)], 1)
        b = np.linalg.lstsq(x, y, rcond=None)[0]
        out.append((1 - ((y - x @ b) ** 2).sum() / (y ** 2).sum(),
                    np.corrcoef(K @ convolve(v["on"] + v["rt"] + q, .1 * n, side, T), lat)[0, 1]))
    return np.array(out)


def motor_masks(std, ijk):
    """V1, and the hand area as Juelich areas 4a and 4p between z = 35 and 65 mm (a standard choice)."""
    j, z = np.rint(std["juelich"].get_fdata()[tuple(ijk.T)]).astype(int), ijk[:, 2] * 2 - 72
    hand = (z > 35) & (z < 65)
    return {"V1": np.isin(j, [81, 82]), "M1 L": np.isin(j, [47, 49]) & hand, "M1 R": np.isin(j, [48, 50]) & hand}


def projection(axes, res, ijk, shape, affine, peaks=(), vmax=6.):
    """Largest |Z| along each axis, its sign kept, with the outline of the significant clusters and the paper's peaks."""
    V, C = np.zeros(shape), np.zeros(shape, bool)
    V[tuple(ijk.T)] = res["z"]
    for c in res["clusters"]:
        C[tuple(ijk[c["index"]].T)] = True
    B = np.zeros(shape, bool)
    B[tuple(ijk.T)] = True
    im = None
    for ax, (k, names) in zip(axes, ((0, "yz"), (1, "xz"), (2, "xy"))):
        i, j = [q for q in range(3) if q != k]
        m = np.take_along_axis(V, np.abs(V).argmax(k, keepdims=True), k).squeeze(k)
        e = [affine[i, 3] + affine[i, i] * q for q in (-.5, shape[i] - .5)] + [affine[j, 3] + affine[j, j] * q for q in (-.5, shape[j] - .5)]
        im = ax.imshow(np.where(B.any(k), m, np.nan).T, origin="lower", extent=e, cmap="RdBu_r", vmin=-vmax, vmax=vmax)
        g = [affine[q, 3] + affine[q, q] * np.arange(shape[q]) for q in (i, j)]
        if C.any():
            ax.contour(g[0], g[1], C.any(k).T.astype(float), [.5], colors="k", linewidths=.9)
        for p in peaks:
            ax.plot(p[i], p[j], "o", ms=9, mfc="none", mec="#00b894", mew=2)
        ax.set(xticks=[], yticks=[], xlabel=names[0] + " (mm)", ylabel=names[1] + " (mm)")
        ax.set(xlim=(-100, 100) if k else (-110, 80), ylim=(-60, 85) if k < 2 else (-110, 80))
        ax.grid(False)
    return im
'''
open(p,'w').write(s)
E
cat > fm.py <<'E'
from lib import *
n=NB()
T=['fig3a-reward-ventral-striatum','fig3a-ambiguity-degree-parietal','fig3a-chosen-probability-right-ips','fig3a-underestimated-uncertainty-parietal','fig3a-right-parietal-only-underestimation','fig3a-objective-uncertainty-regions','fig3b-win-ventral-striatum','fig3b-prediction-error-mcc','prediction-error-mcc-both-conditions','no-reward-prediction-error-activity','fig3b-ips-connectivity','parietal-bold-attenuates-shift','mcc-bold-no-effect-on-shift']
n.md(f"""# Valdebenito-Oyarzo et al. (2024): fMRI

Paper: doi:10.1371/journal.pbio.3002452, "The parietal cortex has a causal role in ambiguity computations in humans".

{VERS} Files read here: every `sub-*/func/*_bold.nii.gz` and `sub-*/func/*_events.tsv`.

{TEXT} The rewards come from the authors' workspace on OSF, linked to the dataset in `behavior.ipynb`
(claim `osf-reward-link`).

{table(T,'tested here')}

The paper used FSL, which a Python lock file cannot install. `pdm_fmri.py` follows FEAT's steps and defaults, and its opening
comment lists each departure. The largest is registration: none of the anatomical images can be read, so each mean EPI goes
straight to an EPI template. The images used from outside the dataset are templates and atlases (TemplateFlow, FSL).

What the paper leaves open is run in every reading. Duration: `long` (onset to response, and the 3 s of feedback) or `brief`.
Structure: `literal`, exactly the regressors the paper lists; `modulated`, with a constant regressor for each phase and centred
modulators; `joint`, decision and feedback regressors in one fit. Adopted: `long` with `literal` for the decision models, since
Eqs 20 and 21 list every regressor, and `long` with `joint` for feedback, so that the decision just before it is accounted for.""")
n.code('''
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import time, warnings
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, nibabel as nib
from scipy import stats
import pdm, pdm_fmri as pf
from pdm import BLUE, ORANGE, AQUA, GREY
warnings.filterwarnings("ignore")
pd.set_option("display.width", 190, "display.max_columns", 30)
plt = pdm.style(); clock = time.time()
print("dataset", pdm.DATASET, "version", pdm.VERSION)
allf = pdm.list_files(); files = {k: v for k, v in allf.items() if "/func/" in k}
events = pdm.load_events(files); osf = pdm.load_osf(); links = pdm.link(osf, events)
d = pdm.fmri_table(events, osf, links); D = pdm.jags_data(d); subs = sorted(d["sub"].unique())
q = pdm.run_jobs({"tau": ("tau", "methods", D, pdm.seed_of("fig2d-tau-i-above-one"), False)})["tau"]
tau = np.median(q["tau"], (0, 1)); print("each participant's tau_i (posterior median, the fit of behavior.ipynb): %.2f to %.2f" % (tau.min(), tau.max()))
''')
n.code('''
std = pf.load_standard(); ijk, tmm = pf.standard_to_template(std)
url = {k[4:6]: v["urls"][0] for k, v in files.items() if k.endswith("_bold.nii.gz")}
with ProcessPoolExecutor(4) as ex:
    S = dict(ex.map(pf.preprocess, [(s, url[s], std, tmm, (40, 20, 10)) for s in subs]))
V = {s: pf.trial_values(d[d["sub"] == s], tau[i]) for i, s in enumerate(subs)}
cover = np.stack([S[s]["mean"] > 0 for s in subs]).all(0); iv = ijk[cover]; aff, shape = std["mask"].affine, std["mask"].shape
xyz_all = nib.affines.apply_affine(aff, ijk); xyz = xyz_all[cover]; reg = {k: v[cover] for k, v in pf.regions(std, ijk).items()}
print(f"preprocessed {len(S)} participants, {(time.time() - clock) / 60:.0f} min")
''')
n.md("""## Data check

The scanner's clock is tested against the event times: the visual cortex should follow the decision and feedback periods, and the
motor cortex opposite to the chosen side should respond at the choice, best when the events are not shifted.""")
n.code('''
n_ = pd.Series({s: len(S[s]["Y"]) for s in subs}); mot = pd.Series({s: np.abs(S[s]["par"][:, :3]).max() for s in subs})
print("volumes per run %d to %d; repetition time %.2f s; voxels in all participants: %d of %d in the standard brain (%.1f%%)" % (n_.min(), n_.max(), pf.TR, cover.sum(), len(cover), 100 * cover.mean()))
print("largest translation, mm: median %.2f, max %.2f (sub-%s)" % (mot.median(), mot.max(), mot.idxmax()))
late = {s: int((V[s]["on"] > n_[s] * pf.TR).sum()) for s in subs}; print("decisions after the end of the scan:", {s: k for s, k in late.items() if k})
print("region sizes in voxels:", {k: int(v.sum()) for k, v in reg.items()})
shifts = np.arange(-9, 9.1, 1.); mm = pf.motor_masks(std, ijk)
with ProcessPoolExecutor(4) as ex:
    CK = np.array(list(ex.map(pf.clock_check, [(S[s], V[s], np.where(d[d["sub"] == s].y == 1, 1., -1.), mm, shifts) for s in subs])))
M_ = CK.mean(0); print(pd.DataFrame(M_, index=shifts, columns=["V1 R2", "motor r"]).T.round(3).to_string())
print("best shift of the average: V1 %.0f s, motor %.0f s" % tuple(shifts[M_.argmax(0)])); b = shifts[CK[:, :, 0].argmax(1)]; print("by participant, V1: best shift within 2 s of zero in %d of %d; the others: %s" % ((np.abs(b) <= 2).sum(), len(b), {s: int(x) for s, x in zip(subs, b) if abs(x) > 2}))
print("motor contrast at zero shift: mean r %.3f, above zero in %d of %d, t test p = %.3g" % (CK[:, 9, 1].mean(), (CK[:, 9, 1] > 0).sum(), len(subs), stats.ttest_1samp(CK[:, 9, 1], 0).pvalue))
fig, ax = plt.subplots(1, 2, figsize=(7.5, 2.7))
for k, (a, t_) in enumerate(zip(ax, ("Visual cortex, variance explained", "Motor cortex, right minus left, by side"))): a.plot(shifts, M_[:, k], color=BLUE, lw=2, marker="o", ms=4); a.axvline(0, color="#191919", ls="--", lw=1); a.set(title=t_, xlabel="shift of the events (s)")
ax[0].set_ylabel("mean R2"); ax[1].set_ylabel("mean correlation"); plt.show()
''','sanity')
n.md("""## First-level and group models

Each reading is fitted in every participant (AR(1) prewhitening, 100 s high-pass filter, six motion parameters) and combined with
FLAME 1. Clusters are formed at |Z| > 3.1 and kept at p < 0.05 by random field theory, per direction. For the breakdown by participant,
the mean effect within 8 mm of each peak of S2 Table is kept as well.""")
n.code('''
PEAKS = {"reward R": (16, 18, 10), "reward L": (-12, 6, 0), "Pa": (-16, -64, 50), "A>nA": (30, -44, 40), "tau0 dPPC": (14, -66, 58), "tau0 IPS": (32, -44, 42),
         "tau1 S1": (-54, -20, 42), "tau1 parietal": (-16, -70, 52), "tau1 striatum L": (-14, 14, 0), "tau1 striatum R": (14, 16, 2), "win R": (16, 16, 0), "win L": (-20, 12, 0), "MCC": (-8, 18, 44)}
balls = {k: pf.sphere(p, xyz) for k, p in PEAKS.items()}; RES, ROI = {}, {}
def level1(a): return pf.first_level((a[0], S[a[0]], V[a[0]], a[1]))[1]
def level2(k): return k, pf.group(np.stack([x[0] for x in A[k]]), np.stack([x[1] for x in A[k]]), iv, shape, aff)
def combine(maps):
    global A
    A = {k: [(m[k][0][cover], m[k][1][cover]) for m in maps] for k in maps[0]}
    with ProcessPoolExecutor(4) as ex: RES.update(ex.map(level2, list(A)))
    for k in A: ROI[k] = {n_: np.array([x[0][m].mean() for x in A[k]]) for n_, m in balls.items()}
    A = {}
for st in ("literal", "modulated", "joint"):
    with ProcessPoolExecutor(4) as ex: maps = list(ex.map(level1, [(s, st) for s in subs]))
    combine(maps); del maps
print(len(RES), "group maps; smoothness (FWHM, mm) %.1f to %.1f; smallest significant cluster %d to %d voxels (S2 Table's smallest: about 89)" % (min(r["fwhm"].mean() for r in RES.values()), max(r["fwhm"].mean() for r in RES.values()), min(r["k_min"] for r in RES.values()), max(r["k_min"] for r in RES.values())))
READ = [(du, st) for st in ("literal", "modulated", "joint") for du in ("long", "brief")]
def table(model, con, regions, peaks=(), sign=1, first=("long", "literal")):
    rows = {}
    for du, st in sorted(READ, key=lambda r: r != first):
        r = RES[(model, du, st), con]; cl = [c for c in r["clusters"] if c["sign"] == sign]
        row = {"clusters": len(cl), "largest": max([c["voxels"] for c in cl], default=0), "max Z": round(float((sign * r["z"]).max()), 2)}
        for g in regions: row["in " + g] = pf.reaches(r, reg[g], (), sign, xyz)[0]
        for p in peaks: row[f"covers {p}"] = pf.reaches(r, reg["V1"], [np.array(p)], sign, xyz)[1]
        rows[f"{du}, {st}" + (" (adopted)" if (du, st) == first else "")] = row
    print(f"{model} {con}, {'positive' if sign > 0 else 'negative'} clusters (voxels inside each region)"); print(pd.DataFrame(rows).T.to_string())
def clusters(key, con, k=8):
    for c in RES[key, con]["clusters"][:k]: print("   %s %5d voxels, p = %.1e, Z = %.2f at %s; %s" % ("+" if c["sign"] > 0 else "-", c["voxels"], c["p"], c["zmax"], tuple(int(x) for x in c["peak"]), {n_: int(m[c["index"]].sum()) for n_, m in reg.items() if m[c["index"]].sum() and n_ not in ("parietal L", "parietal R", "striatum", "dPPC", "IPS or SPL L", "IPS or SPL R")}))
    if not RES[key, con]["clusters"]: print("   no significant cluster in either direction")
def at_peaks(key, con, names):
    for n_ in names: x = ROI[key, con][n_]; t_ = stats.ttest_1samp(x, 0); print(f"   within 8 mm of {PEAKS[n_]} ({n_}): t(37) = {t_.statistic:.2f}, p = {t_.pvalue:.3f}, positive in {(x > 0).sum()} of 38 participants")
def figure(key, con, names, title):
    fig = plt.figure(figsize=(9.5, 2.7)); ax = fig.subplots(1, 4, width_ratios=[1, 1, 1, .9])
    im = pf.projection(ax[:3], RES[key, con], iv, shape, aff, [PEAKS[n_] for n_ in names]); fig.colorbar(im, ax=ax[2], shrink=.8, label="Z, largest in depth")
    for i, n_ in enumerate(names):
        x = ROI[key, con][n_]; x = x / x.std(); ax[3].plot(i + np.linspace(-.25, .25, 38), np.sort(x), ".", color=BLUE, ms=4); ax[3].plot([i - .3, i + .3], [x.mean()] * 2, color="#191919", lw=2)
    ax[3].axhline(0, color=GREY, lw=.8); ax[3].set(xticks=range(len(names)), xticklabels=[str(PEAKS[n_]) for n_ in names], title="participants (SD units)"); ax[3].tick_params(axis="x", labelsize=7)
    fig.suptitle(title + "; black outline: significant clusters, green rings: the paper's peaks", fontsize=9); plt.show()
LL, LJ = ("long", "literal"), ("long", "joint")
''')
def cl(i,title,extra,code): n.claim(i,title,extra); n.code(code,'claim:'+i); n.result(i)
cl(T[0],'Reward of the chosen option and the ventral striatum',"The ventral striatum is the accumbens label of the Harvard-Oxford atlas.",'''
table("M1", "Rw", ["accumbens L", "accumbens R", "striatum L", "striatum R"], [PEAKS["reward R"], PEAKS["reward L"]])
print("adopted reading:"); clusters(("M1", *LL), "Rw"); at_peaks(("M1", *LL), "Rw", ["reward L", "reward R"]); figure(("M1", *LL), "Rw", ["reward L", "reward R"], "Reward of the chosen option")
''')
cl(T[1],'Degree of ambiguity and the parietal cortex',"",'''
table("M1", "Pa", ["IPS or SPL L", "IPS or SPL R"], [PEAKS["Pa"]]); table("M1", "Pa", ["IPS or SPL L", "IPS or SPL R"], sign=-1)
print("adopted reading:"); clusters(("M1", *LL), "Pa"); at_peaks(("M1", *LL), "Pa", ["Pa"])
print("for reference, the ambiguity dummy of the same model:"); table("M1", "Am", ["IPS or SPL L", "IPS or SPL R"]); print("correlation of Pa and the dummy over trials: %.2f" % np.corrcoef(d.a, d.amb)[0, 1])
figure(("M1", *LL), "Pa", ["Pa"], "Degree of ambiguity Pa")
''')
cl(T[2],'Probability of the chosen option, ambiguity against no ambiguity',"",'''
table("M1", "PA-PN", ["IPS R"], [PEAKS["A>nA"]]); print("adopted reading:"); clusters(("M1", *LL), "PA-PN"); at_peaks(("M1", *LL), "PA-PN", ["A>nA"])
figure(("M1", *LL), "PA-PN", ["A>nA"], "P_all of the chosen option, ambiguity > no ambiguity")
''')
cl(T[3],'Probability computed with tau_i = 0',"The two probability regressors are made orthogonal (c) by entering each alone after removing the other (`M2c0`), or (d) by entering both (`M2d`).",'''
for m in ("M2c0", "M2d"): table(m, "P0", ["IPS R", "IPS L", "dPPC L", "dPPC R"], [PEAKS["tau0 dPPC"], PEAKS["tau0 IPS"]])
for m in ("M2c0", "M2d"): print(m, "adopted reading:"); clusters((m, *LL), "P0"); at_peaks((m, *LL), "P0", ["tau0 dPPC", "tau0 IPS"])
figure(("M2c0", *LL), "P0", ["tau0 dPPC", "tau0 IPS"], "P_all with tau_i = 0")
''')
cl(T[5],'Probability computed with tau_i = 1',"The same models, for the other regressor.",'''
R5 = ["IPS or SPL L", "S1 L", "SMA", "MCC", "striatum"]
for m in ("M2c1", "M2d"): table(m, "P1", R5, [PEAKS["tau1 S1"], PEAKS["tau1 parietal"], PEAKS["tau1 striatum L"], PEAKS["tau1 striatum R"]])
for m in ("M2c1", "M2d"):
    for du, st in READ: print(f"{m} {du}, {st}: regions reached of the five:", sum(pf.reaches(RES[(m, du, st), "P1"], reg[g], (), 1, xyz)[0] > 0 for g in R5))
print("adopted reading, both entered together:"); clusters(("M2d", *LL), "P1"); at_peaks(("M2d", *LL), "P1", ["tau1 S1", "tau1 parietal", "tau1 striatum L", "tau1 striatum R"])
figure(("M2d", *LL), "P1", ["tau1 S1", "tau1 parietal", "tau1 striatum L"], "P_all with tau_i = 1")
''')
cl(T[4],'Right parietal cortex follows tau_i = 0 only',"Read from the two claims above.",'''
rows = {}
for (m0, m1), lab in ((("M2c0", "M2c1"), "c"), (("M2d", "M2d"), "d")):
    for du, st in READ: rows[f"{lab}, {du}, {st}"] = {f"{c} {h}": pf.reaches(RES[(m, du, st), c], reg["parietal " + h], (), 1, xyz)[0] for c, m in (("P0", m0), ("P1", m1)) for h in "RL"}
T_ = pd.DataFrame(rows).T; T_["right side holds"] = (T_["P0 R"] > 0) & (T_["P1 R"] == 0); print("voxels of significant positive clusters in the parietal cortex"); print(T_.to_string())
fig = plt.figure(figsize=(8, 4.6)); ax = fig.subplots(2, 3)
for r, c in enumerate(("P0", "P1")): im = pf.projection(ax[r], RES[("M2d", *LL), c], iv, shape, aff, [PEAKS["tau0 dPPC"], PEAKS["tau0 IPS"]] if r == 0 else [PEAKS["tau1 parietal"]]); ax[r, 0].set_title(f"tau_i = {r}")
fig.colorbar(im, ax=ax, shrink=.6, label="Z"); fig.suptitle("Both regressors in one fit; black: significant clusters, green rings: the paper's peaks", fontsize=9); plt.show()
''')
cl(T[6],'Winning and the ventral striatum',"",'''
table("FBc", "win", ["accumbens L", "accumbens R", "striatum L", "striatum R"], [PEAKS["win R"], PEAKS["win L"]], first=LJ); table("FBc", "win", ["accumbens L", "accumbens R"], sign=-1, first=LJ)
print("adopted reading:"); clusters(("FBc", *LJ), "win"); at_peaks(("FBc", *LJ), "win", ["win L", "win R"]); f_ = d.assign(got=d.win * np.where(d.y == 1, d.o, 1 - d.o)); print("correlation over trials of the win dummy and the reward obtained, which share the model: %.2f" % f_[["win", "got"]].corr().iloc[0, 1])
figure(("FBc", *LJ), "win", ["win L", "win R"], "Win")
''')
cl(T[7],'Probability prediction error and the midcingulate cortex',"The atlases have no midcingulate label; `pdm_fmri.regions` says how it is taken.",'''
table("FBc", "uA", ["MCC", "IPS or SPL L", "IPS or SPL R"], [PEAKS["MCC"]], first=LJ); print("adopted reading:"); clusters(("FBc", *LJ), "uA"); at_peaks(("FBc", *LJ), "uA", ["MCC"])
figure(("FBc", *LJ), "uA", ["MCC"], "Unsigned prediction error, ambiguity")
''')
cl(T[8],'The prediction error signal in both conditions',"",'''
for c in ("uA", "uN", "uA-uN"): table("FBc", c, ["MCC"], first=LJ)
table("FBc", "uA-uN", ["MCC"], sign=-1, first=LJ); print("adopted reading, no ambiguity:"); clusters(("FBc", *LJ), "uN"); print("adopted reading, difference:"); clusters(("FBc", *LJ), "uA-uN"); at_peaks(("FBc", *LJ), "uA", ["MCC"]); at_peaks(("FBc", *LJ), "uN", ["MCC"]); at_peaks(("FBc", *LJ), "uA-uN", ["MCC"])
fig = plt.figure(figsize=(8, 6.4)); ax = fig.subplots(3, 3)
for r, c in enumerate(("uA", "uN", "uA-uN")): im = pf.projection(ax[r], RES[("FBc", *LJ), c], iv, shape, aff, [PEAKS["MCC"]]); ax[r, 0].set_title({"uA": "ambiguity", "uN": "no ambiguity", "uA-uN": "difference"}[c])
fig.colorbar(im, ax=ax, shrink=.5, label="Z"); fig.suptitle("Unsigned prediction error; black: significant clusters, green ring: the paper's peak", fontsize=9); plt.show()
''')
cl(T[9],'No activity for the reward prediction error',"Reading (c) decides: reward obtained against P_all times the chosen reward. Reading (d), against the chosen reward, is a variant.",'''
for m, l_ in (("FBc", "(c)"), ("FBd", "(d)")): print("reading", l_); table(m, "uR", ["parietal L", "parietal R", "MCC", "striatum"], first=LJ); table(m, "uR", ["parietal L", "parietal R", "MCC", "striatum"], sign=-1, first=LJ)
print("reading (c), adopted:"); clusters(("FBc", *LJ), "uR"); print("reading (c), brief, joint:"); clusters(("FBc", "brief", "joint"), "uR")
figure(("FBc", *LJ), "uR", ["MCC"], "Unsigned reward prediction error")
''')
n.claim(T[10],'Connectivity of the intraparietal sulcus at feedback',"""The seed should be (g) the overlap of the P_all[A > nA] and P_all(tau_i = 0) maps in the right IPS, or (h) the cluster of the first alone. When
the maps have no such cluster, the seed is taken from the paper's peaks: 8 mm spheres at (30, -44, 40) for h, and its overlap
with the sphere at (32, -44, 42) for g.""")
n.code('''
print("right IPS voxels in significant clusters, adopted reading: A > nA", pf.reaches(RES[("M1", *LL), "PA-PN"], reg["IPS R"], (), 1, xyz)[0], ", tau_i = 0", pf.reaches(RES[("M2c0", *LL), "P0"], reg["IPS R"], (), 1, xyz)[0])
h_, t0_ = pf.sphere(PEAKS["A>nA"], xyz_all), pf.sphere(PEAKS["tau0 IPS"], xyz_all); seeds_ = {"h": h_, "g": h_ & t0_}; print("seed voxels:", {k: int(v.sum()) for k, v in seeds_.items()})
rois = {"parietal": pf.sphere(PEAKS["tau0 dPPC"], xyz_all) | t0_, "MCC": pf.sphere(PEAKS["MCC"], xyz_all)}
def conn(s): return pf.ppi((s, S[s], V[s], seeds_))[1], pf.trial_signals((s, S[s], V[s], rois))[1]
with ProcessPoolExecutor(4) as ex: both = list(ex.map(conn, subs))
SIG = {s: b[1] for s, b in zip(subs, both)}; combine([{("PPI", *k): v for k, v in b[0].items()} for b in both]); del both
rows = {}
for k in [k for k in RES if k[0] == "PPI"]:
    r = RES[k]; rows[", ".join(k[1:])] = {f"{g} {n_}": pf.reaches(r, reg[g], (), s_, xyz)[0] for g in ("MCC", "striatum") for s_, n_ in ((1, "+"), (-1, "-"))} | {"clusters +": sum(c["sign"] > 0 for c in r["clusters"]), "clusters -": sum(c["sign"] < 0 for c in r["clusters"]), "max Z": round(float(r["z"].max()), 2)}
print("interaction of the seed with ambiguity at feedback: voxels of significant clusters"); print(pd.DataFrame(rows).T.to_string())
k = ("PPI", "h", "deconvolved", "long"); x = ROI[k]["MCC"]; t_ = stats.ttest_1samp(x, 0); print(f"seed h, deconvolved, long: within 8 mm of {PEAKS['MCC']}, t(37) = {t_.statistic:.2f}, p = {t_.pvalue:.3f}, positive in {(x > 0).sum()} of 38")
fig = plt.figure(figsize=(8, 2.7)); ax = fig.subplots(1, 3); im = pf.projection(ax, RES[k], iv, shape, aff, [PEAKS["MCC"]]); fig.colorbar(im, ax=ax, shrink=.8, label="Z"); fig.suptitle("Interaction, seed h, deconvolved, 3 s feedback; black: significant clusters, green ring: the paper's MCC peak", fontsize=9); plt.show()
''','claim:'+T[10])
n.result(T[10])
n.md("""## Trial-by-trial signal and the shift

The region should be a cluster of this analysis. Where no such cluster exists, 8 mm spheres at the peaks of S2 Table stand in. The signal is (a) a
single-trial estimate or (b) the mean from 4 to 6 s after the options' onset, z-scored within participant; the random effects are (c) the intercept
or (d) intercept and ambiguity.""")
n.code('''
def models(roi):
    rows, fit = {}, {}
    for h, hn in (("a", "single-trial estimate"), ("b", "4 to 6 s")):
        e = d.copy(); e["b"] = np.concatenate([SIG[s][roi, h] for s in subs]); e["b"] = e.groupby("sub").b.transform(lambda x: (x - x.mean()) / x.std()); lost = int((e.b.isna() & ~e.tie).sum())
        e = e[~e.tie & e.b.notna()]; o = np.ones(len(e))
        for re_, Z in (("c", np.c_[o]), ("d", np.c_[o, e.amb])):
            f = pdm.fit_glmm(e.major, np.c_[o, e.amb, e.b, e.b * e.amb], e["sub"], Z=Z, names=["1", "amb", "b", "b:amb"]); g = pdm.fit_glmm(e.major, np.c_[o, e.amb, e.b], e["sub"], Z=Z); lr = max(0., 2 * (f["loglik"] - g["loglik"])); t_ = f["table"]
            rows[f"{h}, {re_}"] = {"interaction": t_.beta["b:amb"], "s.e.": t_.se["b:amb"], "p": t_.p["b:amb"], "LR": lr, "p (LR)": stats.chi2.sf(lr, 1), "region alone": t_.beta["b"], "p (region)": t_.p["b"], "ambiguity": t_.beta["amb"], "d.f.": f["df_resid"], "deviance": -2 * f["loglik"]}; fit[h, re_] = f
    print(f"{roi}: {lost} untied trials without a signal"); R_ = pd.DataFrame(rows).T; print(R_.round(3).to_string()); return R_, e
def forest(R_, paper, title):
    fig, ax = plt.subplots(figsize=(6, 2.6))
    for i, (k, r) in enumerate(R_.iterrows()): ax.errorbar(r.interaction, i, xerr=1.96 * r["s.e."], fmt="o", color=BLUE, capsize=3)
    ax.errorbar(paper[0], 4, xerr=1.96 * paper[1], fmt="D", color=ORANGE, capsize=3); ax.axvline(0, color="#191919", ls="--", lw=1); ax.set(yticks=range(5), yticklabels=list(R_.index) + ["paper"], xlabel="signal by ambiguity coefficient, 95% interval", title=title); ax.invert_yaxis(); plt.show()
''')
cl(T[11],'Parietal signal and the shift',"",'''
RP, e_ = models("parietal"); print("expected interaction 0.27 within 0.24, positive with p < 0.05"); by = e_.assign(hi=e_.b > 0).groupby(["amb", "hi"]).major.mean().unstack(); print("rate of choosing the highest probability, by signal (4 to 6 s) below or above the participant's mean:"); print(by.round(3).to_string())
forest(RP, (.27, .12), "Parietal signal by ambiguity")
''')
cl(T[12],'Midcingulate signal and the shift',"A claim of absence.",'''
RM, e_ = models("MCC"); print("the paper: 0.15, s.e. 0.11, p = 0.19"); print("deviance, parietal minus MCC model:", (RP.deviance - RM.deviance).round(2).to_dict()); forest(RM, (.15, .11), "Midcingulate signal by ambiguity"); print(f"{(time.time() - clock) / 60:.0f} min in all")
''')
n.md("## Summary\n\n"+R.get('summary-fm','TODO')+"\n\n"+SENT)
n.save('fmri.ipynb')
E
../env/v/bin/python fm.py && cd $TMPDIR && grep -n "def group" -A30 $OLDPWD/../nothing 2>/dev/null; date -u
```

```
Sat Jan  2 00:08:22 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && env/v/bin/python dev.py fmri.ipynb > fm.dev 2>&1; cut -c1-500 fm.dev; date -u
```

```
######## 1 cell1
dataset ds004917 version 1.0.1
[jags 1 jobs 101 s]
each participant's tau_i (posterior median, the fit of behavior.ipynb): 0.17 to 3.19
[108.0 s]

######## 2 cell2
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 36, in <module>
    try: exec(compile(c.source,tag[0],'exec'),ns)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell2", line 1, in <module>
  File "/tmp/claude-1001/dev.py", line 26, in <lambda>
    pf.standard_to_template=lambda std:(c[0],c[1]);pf.preprocess_all=None
                                        ~^^^
KeyError: 0
[6.4 s]

######## 4 sanity
Traceback (most recent call last):
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i "s/c=pickle.load(open(T+'\/preall/pre_=pickle.load(open(T+'\/preall/; s/(c\[0\],c\[1\])/(pre_[0],pre_[1])/; s/c\[2\]\[job/pre_[2][job/" dev.py && env/v/bin/python dev.py fmri.ipynb > fm.dev 2>&1; cut -c1-330 fm.dev; date -u
```

```
######## 1 cell1
dataset ds004917 version 1.0.1
each participant's tau_i (posterior median, the fit of behavior.ipynb): 0.17 to 3.19
[6.2 s]

######## 2 cell2
preprocessed 38 participants, 0 min
[9.8 s]

######## 4 sanity
volumes per run 167 to 258; repetition time 2.21 s; voxels in all participants: 225554 of 228483 in the standard brain (98.7%)
largest translation, mm: median 0.39, max 2.43 (sub-43)
decisions after the end of the scan: {'40': 8}
region sizes in voxels: {'accumbens L': 89, 'accumbens R': 84, 'IPS L': 1001, 'IPS R': 716, 'dPPC L': 3621, 'dPPC R': 3410, 'IPS or SPL L': 4357, 'IPS or SPL R': 3901, 'parietal L': 7065, 'parietal R': 7159, 'S1 L': 3591, 'SMA': 1484, 'MCC': 2842, 'striatum L': 1375, 'striatum R': 1391, 'V1': 4069, 'striatum': 2766, 'dPPC': 7105
          -9.0   -8.0   -7.0   -6.0   -5.0   -4.0   -3.0   -2.0   -1.0    0.0    1.0    2.0    3.0    4.0    5.0    6.0    7.0    8.0    9.0
V1 R2    0.053  0.061  0.063  0.060  0.057  0.059  0.069  0.083  0.093  0.093  0.081  0.066  0.059  0.063  0.073  0.080  0.077  0.064  0.051
motor r  0.010  0.008  0.007  0.007  0.005  0.007  0.013  0.020  0.029  0.037  0.043  0.047  0.045  0.039  0.031  0.023  0.016  0.011  0.006
best shift of the average: V1 -1 s, motor 2 s
by participant, V1: best shift within 2 s of zero in 17 of 38; the others: {'06': -6, '09': 3, '10': -3, '11': 9, '12': -5, '14': 9, '15': -9, '16': -5, '18': -3, '22': 5, '24': 7, '25': -3, '26': 7, '29': -9, '30': -4, '32': 5, '33': 8, '35': 6, '37': 6, '41': 7, '43': -8}
motor contrast at zero shift: mean r 0.037, above zero in 24 of 38, t test p = 0.00852
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('dev.py').read()
i=s.index("nb=nbformat.read(name");s=s[:i]+'''
def main():
    ns=sys.modules['__main__'].__dict__;tag=['cell'];bad=0
    def show():
        for i in plt.get_fignums(): plt.figure(i).savefig(f"{os.environ['TMPDIR']}/fig/{name_[:4]}-{tag[0].replace(':','_')}.png",dpi=80)
        plt.close('all')
    plt.show=show;name_=name
    for i,c in enumerate(nbformat.read(name,as_version=4).cells):
        if c.cell_type!='code': continue
        tag[0]=(c.metadata.get('tags') or [f'cell{i}'])[0];t=time.time();print(f'\\n######## {i} {tag[0]}',flush=True)
        try: exec(compile(c.source,tag[0],'exec'),ns)
        except Exception:
            traceback.print_exc(limit=-3,file=sys.stdout);bad+=1
            if 'claim' not in tag[0]: return
        print(f'[{time.time()-t:.1f} s]',flush=True)
main()
'''
# protect closure globals used by cached/preprocess
s=s.replace("def key(j)","def key(j,hashlib=hashlib,pickle=pickle,np=np,pdm=pdm)")
s=s.replace('{T}/jc','{TT}/jc').replace("T=os.environ['TMPDIR']","TT=T=os.environ['TMPDIR']")
open('dev.py','w').write(s)
E
env/v/bin/python dev.py fmri.ipynb > fm.dev 2>&1; cut -c1-400 fm.dev | sed -n '/cell6/,$p'; date -u
```

```
######## 6 cell6
84 group maps; smoothness (FWHM, mm) 3.7 to 4.1; smallest significant cluster 75 to 98 voxels (S2 Table's smallest: about 89)
[586.2 s]

######## 8 claim:fig3a-reward-ventral-striatum
M1 Rw, positive clusters (voxels inside each region)
                        clusters largest max Z in accumbens L in accumbens R in striatum L in striatum R covers (16, 18, 10) covers (-12, 6, 0)
long, literal (adopted)       14    3172  5.68             47             26           482           330                True               True
brief, literal                 3     142  4.12              0              0             0             0               False              False
long, modulated                0       0  3.43              0              0             0             0               False              False
brief, modulated               1      90  4.17              0              0             0             0               False              False
long, joint                   13     946  5.58             25              6           241           132                True               True
brief, joint                   0       0  3.96              0              0             0             0               False              False
adopted reading:
   +  3172 voxels, p = 4.9e-30, Z = 4.77 at (26, -72, -10); {'V1': 636}
   +  2743 voxels, p = 3.4e-27, Z = 5.31 at (-24, 0, 48); {'IPS L': 278, 'dPPC L': 237, 'S1 L': 858}
   +  1337 voxels, p = 1.5e-16, Z = 5.09 at (0, 22, 48); {'SMA': 380, 'MCC': 652}
   +   776 voxels, p = 2.8e-11, Z = 4.79 at (34, 4, 58); {}
   +   666 voxels, p = 4.1e-10, Z = 5.68 at (-12, 12, 2); {'accumbens L': 47, 'striatum L': 482}
   +   583 voxels, p = 3.4e-09, Z = 4.46 at (52, -18, 36); {'IPS R': 128, 'dPPC R': 293}
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && env/v/bin/python - <<'E'
import glob,os
from PIL import Image
fs=sorted(glob.glob('fig/fmri-*.png'),key=os.path.getmtime);ims=[Image.open(f).convert('RGB') for f in fs];print(len(fs),fs)
for k in range(0,len(ims),7):
    g=ims[k:k+7];W=max(i.width for i in g);H=sum(i.height for i in g);o=Image.new('RGB',(W,H),'white');y=0
    for i in g:o.paste(i,(0,y));y+=i.height
    o.save(f'fig/sheet{k//7}.png')
E
ls -la fig/sheet*; date -u
```

```
14 ['fig/fmri-sanity.png', 'fig/fmri-claim_fig3a-reward-ventral-striatum.png', 'fig/fmri-claim_fig3a-ambiguity-degree-parietal.png', 'fig/fmri-claim_fig3a-chosen-probability-right-ips.png', 'fig/fmri-claim_fig3a-underestimated-uncertainty-parietal.png', 'fig/fmri-claim_fig3a-objective-uncertainty-regions.png', 'fig/fmri-claim_fig3a-right-parietal-only-underestimation.png', 'fig/fmri-claim_fig3b-win-ventral-striatum.png', 'fig/fmri-claim_fig3b-prediction-error-mcc.png', 'fig/fmri-claim_prediction-error-mcc-both-conditions.png', 'fig/fmri-claim_no-reward-prediction-error-activity.png', 'fig/fmri-claim_fig3b-ips-connectivity.png', 'fig/fmri-claim_parietal-bold-attenuates-shift.png', 'fig/fmri-claim_mcc-bold-no-effect-on-shift.png']
-rw-r--r-- 1 runner runner 673272 Jan  2 00:22 fig/sheet0.png
-rw-r--r-- 1 runner runner 632674 Jan  2 00:22 fig/sheet1.png
Sat Jan  2 00:22:55 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && env/v/bin/python dev.py behavior.ipynb > beh.dev 2>&1; grep -n "jags\|Error" beh.dev; date -u; env/v/bin/python dev.py models.ipynb > mod.dev 2>&1; grep -n "jags\|Error" mod.dev; date -u
```

```
69:<Error><Code>NoSuchVersion</Code><Message>The specified version does not exist.</Message><Key>ds004917/sub-53/anat/sub-53
189:[jags 28 jobs 1144 s]
Sat Jan  2 00:43:01 UTC 2027
14:[jags 26 jobs 1174 s]
71:[jags 30 jobs 861 s]
Sat Jan  2 01:17:18 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/cell28/,$p' beh.dev | cut -c1-400; echo; echo =====MOD; sed -n '/cell5/,$p' mod.dev | cut -c1-500
```

```
######## 28 cell28
1520 trials, d.f. 1493, log likelihood -744.9 (the authors' script prints -745.4), singular: True
              beta      se       z       p   se_rx    p_rx
intercept  -9.6412  1.3150 -7.3315  0.0000  1.2148  0.0000
P          13.2591  1.5747  8.4200  0.0000  1.4348  0.0000
P:Pa      -16.0008  2.3150 -6.9118  0.0000  2.0953  0.0000
Rw          6.5376  1.2663  5.1627  0.0000  1.2019  0.0000
Rw:Pa      -3.2095  1.6024 -2.0029  0.0452  1.3900  0.0209
Pa          9.3440  1.8372  5.0860  0.0000  1.6405  0.0000
[jags 28 jobs 1144 s]
[1161.3 s]

######## 29 cell29
main fits: 3 chains, 1,000 samples kept of each
                    DIC   LOOIC  deviance    sd  high_k
logit methods 0  1562.1  1512.9    1437.2  15.8     0.0
null  methods 0  1738.1  1701.2    1626.1  15.0     5.0
      code    0  1736.2  1699.9    1626.8  14.8     4.0
tau   methods 0  1494.9  1448.8    1351.2  17.0    12.0
      code    0  1512.0  1453.2    1363.5  17.2    16.0
[... 194 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/sheet0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/sheet1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && env/v/bin/python - <<'E'
import glob,os
from PIL import Image
for p in('beha','mode'):
    fs=sorted(glob.glob(f'fig/{p}-*.png'),key=os.path.getmtime);ims=[Image.open(f).convert('RGB') for f in fs];print(len(fs),[f[9:] for f in fs])
    cols=3 if p=='beha' else 2;rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
    W=max(sum(i.width for i in r) for r in rows);H=sum(max(i.height for i in r) for r in rows);o=Image.new('RGB',(W,H),'white');y=0
    for r in rows:
        x=0
        for i in r:o.paste(i,(x,y));x+=i.width
        y+=max(i.height for i in r)
    o.save(f'fig/sheet-{p}.png');print(o.size)
E
```

```
15 ['finding-eeg-response-is-rt.png', 'finding-sub-40-scan-short.png', 'claim_osf-reward-link.png', 'claim_fig2a-no-ambiguity-prefers-probability.png', 'claim_fig2a-ambiguity-no-preference.png', 'claim_fig2a-ambiguity-lowers-probability-choice.png', 'claim_fig2b-ambiguity-degree.png', 'claim_logit-probability-and-reward-weights.png', 'claim_fig2d-ambiguity-lowers-probability-weight.png', 'claim_fig2d-ambiguity-spares-reward-weight.png', 'claim_fig2c-tau-i-model-fits-best.png', 'claim_fig2d-tau-i-above-one.png', 'claim_fig2e-tau-i-predicts-shift.png', 'claim_fig2d-no-laterality-bias.png', 'claim_fig2d-no-reward-bias.png']
(1880, 1296)
5 ['claim_fig2d-prediction-error-lowers-tau-i.png', 'claim_feedback-valency-no-effect-on-tau-i.png', 'claim_tau-i-beats-discount-model.png', 'claim_figs2-tau-i-recovery.png', 'claim_figs3-simulated-tau-i-consequences.png']
(1040, 736)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/sheet-beha.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/sheet-mode.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
date -u; python3 -c "
import re;s=open('paper/10.1371-journal.pbio.3002452.txt').read()
for k in ['subsequent','orthogonal','FSL','discount','PPI','psychophysiol','truncat','uniform','double gamma','smooth','0.02, d.f','simulat']:
    for m in list(re.finditer(k,s))[:3]: print(k,'::',s[max(0,m.start()-160):m.end()+160].replace('\n',' '));print()
" | cut -c1-420; cat entries/fouke-2025/requirements.in; ls entries/valdebenito-oyarzo-2024
```

Result: not kept, because it reads the paper's text.

**Agent**

The full sampling is done and consistent. Two small plots need fixing. I'm adding a cell that shows why some claims are blocked, writing the conclusions, and then starting the clean run.

**Agent calls Bash**

```bash
cd $TMPDIR/gen && cat > concl.py <<'E'
R={
'osf-reward-link':"""reproduced.** Each of the 38 participants of the workspace matches a different BIDS subject on all 40 trials; the next best
subject agrees on at most 8. The choices, which the match does not use, agree on every trial. The rewards can be joined to the dataset.""",
'fig2a-no-ambiguity-prefers-probability':"""reproduced.** With equal shares kept, the rate is 0.655 (Wilcoxon against 0.5, p = 3.1e-05) against the paper's 0.65, and the
intercept is 1.172 (p = 8.3e-10) against 1.17. With equal shares excluded the rate is 0.728, outside the tolerance but still above chance.""",
'fig2a-ambiguity-no-preference':"""reproduced.** The mean rate under ambiguity is 0.511 and does not differ from 0.5 (p = 0.72). No ambiguity trial has equal shares, so the
variant gives the same numbers.""",
'fig2a-ambiguity-lowers-probability-choice':"""reproduced.** The rate falls by 0.145 (paired Wilcoxon, p = 8.7e-05) and is lower in 30 of 38 participants. The ambiguity
coefficient is -1.125 (z = -7.10) against the paper's -1.12.""",
'fig2b-ambiguity-degree':"""reproduced.** rho = -0.249 over 189 points (p = 0.00054) and the coefficient of Pa is -3.30 (s.e. 0.66), both within tolerance. With Pa alone
the coefficient is -2.05. The model with both terms is a singular fit: its random effects are not fully determined.""",
'logit-probability-and-reward-weights':"""reproduced.** All four weights are positive with p < 0.05 and within tolerance: 13.26 and 6.54 in the mixed model, 6.83 and 1.30 in the
Bayesian one. The five seeds agree.""",
'fig2d-ambiguity-lowers-probability-weight':"""reproduced.** The interaction is -16.00 in the mixed model and -3.89 (HDI -4.58 to -3.22) in the Bayesian one, both within
tolerance. The five seeds agree.""",
'fig2d-ambiguity-spares-reward-weight':"""partially reproduced.** The Bayesian test finds no effect (mean -0.16, p = 0.199, as in the paper). The mixed model finds one just under
0.05: -3.21, p = 0.045, where the paper has -2.9, p = 0.06. The fit here has a slightly higher likelihood than the one the authors' script
prints (-744.9 against -745.4), so the two sit on either side of the threshold for a numerical reason, not because the data differ.""",
'fig2c-tau-i-model-fits-best':"""reproduced.** The tau_i model has the lowest DIC and LOOIC of the four models that decide, in both forms and under all five seeds. Its
lead over the model with tau_b is small in the Methods' form: 3.4 in DIC and 3.8 in LOOIC. In the code's form it is 18.0 and 15.0, and the DICs
there are within 5 of the paper's.""",
'fig2d-tau-i-above-one':"""not reproduced.** In the Methods' form, which the criterion names, mu.tau_i has mean 1.209, within the tolerance, but its interval runs from
0.011 to 2.219 and p against 1 is 0.747. The five seeds agree. The form of the deposited code gives the printed values: 1.819, HDI 1.247 to
2.481, p = 0.001. The difference lies in what the parameter means. With the truncation at zero that the Methods state, mu.tau_i is the location of a cut
distribution, and no longer its mean. The mean of the 38 participants' tau_i is above 1 in both forms (2.06, HDI 1.38 to 2.81, and 1.82, HDI 1.31 to
2.48), and 34 and 37 of the 38 medians are. The data support the paper's conclusion; the test the Methods describe does not show it.""",
'fig2e-tau-i-predicts-shift':"""reproduced.** rho is -0.745 for the difference in rates and -0.736 for the random slope, both within 0.076 of -0.76, and tau_i has a negative
coefficient with the other parameters in the regression (p < 0.001; -0.237 for the random slope, where the paper has -0.24). The five seeds give
rho from -0.745 to -0.722 for the difference in rates. tau_i is estimated from the same choices that define the shift, so a relation is expected.""",
'fig2d-no-laterality-bias':"""reproduced.** mu.tau_b is 0.485 (HDI 0.450 to 0.518, p = 0.382), and 0.507 in the code's form (p = 0.740). No seed gives p < 0.05.""",
'fig2d-no-reward-bias':"""reproduced.** mu.Wr is 0.328 (HDI -0.092 to 0.825, p = 0.105), and 0.502 in the code's form (p = 0.125), against the paper's 0.5. The
smallest p over the seeds is 0.056, so the absence is not a strong one.""",
'fig2d-prediction-error-lowers-tau-i':"""not reproduced.** No reading gives an effect: the mean is -1.77 and -1.65 when any trial counts as the preceding one and 1.21 and 1.13 when only
ambiguity trials do, and every interval holds zero (p from 0.284 to 0.499). The five seeds agree. The intervals here are about five times as wide as
the paper's. One shorter chain in the code's form gives -3.29 with p = 0.042, which is outside the tolerance.""",
'feedback-valency-no-effect-on-tau-i':"""reproduced.** The group mean is between -0.13 and -0.03 in the four readings, with p from 0.791 to 0.914. The intervals reach
about 2 on both sides, so the data would not show a moderate effect either.""",
'tau-i-beats-discount-model':"""not reproduced.** The readings differ. Reading (b), the formulation of the reference the paper cites for the model, is adopted: it fits better
than the tau_i model, by 21.9 in DIC and 12.9 in LOOIC, and does so under every seed. Under reading (a) the tau_i model is ahead by 6.6 and
0.2, which would be partially reproduced. Neither comes near the paper's LOOIC difference of 50.2.""",
'figs2-tau-i-recovery':"""partially reproduced.** The recovered means rise with the generative values, and five of the six values lie in their intervals. The sixth is 0,
which cannot, since the prior starts at 0.01; its interval is 0.010 to 0.051. So recovery works, and the criterion fails on that value alone. Under
seed +4000 the group parameter is out of order between 1.5 and 2, while the participants' mean is in order under every seed.""",
'figs3-simulated-tau-i-consequences':"""partially reproduced.** Four of the five parts hold, under every seed and for both readings of the reward prediction error: reward and that error
rise, winning and the more probable choices fall. The probability prediction error does not peak near 1. It keeps rising, to 0.417 at tau_i = 3, the
end of the grid. With tau_i = 1 in P_all it is almost flat (0.4065 to 0.4070).""",
'fig3a-reward-ventral-striatum':"""reproduced.** In the adopted reading the reward of the chosen option has clusters in the accumbens of both sides (666 voxels at (-12, 12, 2) and 494
at (12, 14, -2)), and both cover the paper's peaks. This rests on the reading: the long `joint` model also reaches both sides, and the brief events
and the centred models reach neither.""",
'fig3a-ambiguity-degree-parietal':"""not reproduced.** No reading gives a positive cluster for Pa anywhere. At the paper's peak the effect is t(37) = 0.82. Pa and the ambiguity dummy of
the same model correlate at 0.95, which leaves Pa little variance of its own. The dummy itself has a right parietal cluster in the centred models
(260 and 933 voxels in IPS or SPL), and none in the others.""",
'fig3a-chosen-probability-right-ips':"""not reproduced.** No reading gives a cluster in the right IPS or elsewhere. At the paper's peak, t(37) = 0.60, p = 0.55, positive in
22 of 38 participants.""",
'fig3a-underestimated-uncertainty-parietal':"""not reproduced.** None of the twelve readings gives a cluster. Reading (c) has a weak effect in the paper's direction at the IPS peak
(t(37) = 2.25, p = 0.031, uncorrected), which is gone when both regressors are entered together.""",
'fig3a-right-parietal-only-underestimation':"""not reproduced.** The tau_i = 0 regressor reaches neither side in any reading. Where the tau_i = 1 regressor reaches the parietal cortex, in the
two long `d` readings, it does so on both sides, the right included (279 and 439 voxels).""",
'fig3a-objective-uncertainty-regions':"""not reproduced.** At most two of the five regions are reached: left parietal and left somatosensory cortex, in the two long readings with both
regressors in one fit, with clusters that cover the paper's two cortical peaks. The supplementary motor area, the midcingulate cortex and the striatum are
not reached, and the other ten readings have no cluster in any of the five.""",
'fig3b-win-ventral-striatum':"""not reproduced.** No reading gives a positive cluster in the accumbens. The closest is 9 voxels of the right striatum in one reading. At the paper's
peaks the effect is negative in the adopted model (t(37) = -1.35 and -1.89). The win dummy and the reward obtained, which share the model, correlate at
0.72, so the dummy is the effect of winning beyond the amount won.""",
'fig3b-prediction-error-mcc':"""not reproduced.** No reading gives a cluster in the midcingulate cortex. At the paper's peak, t(37) = 0.27. The adopted model does have positive
clusters, in the parietal cortex of both sides.""",
'prediction-error-mcc-both-conditions':"""not reproduced.** Neither condition has a midcingulate cluster in any reading. The difference between them has none there either, but without a
signal in either condition that is no support for the claim.""",
'no-reward-prediction-error-activity':"""not reproduced.** In the adopted reading the contrast has seven negative clusters, the largest of 286 voxels in the left somatosensory cortex. This
rests on the reading: with brief events in the same model, and in the long centred model, there is none, and the claim would hold.""",
'fig3b-ips-connectivity':"""not reproduced.** None of the eight readings has a positive cluster anywhere. With the raw seed signal and 3 s events the interaction is negative in the
midcingulate cortex and the striatum. The seeds are spheres at the paper's peaks, as the maps that should define them have no cluster here.""",
'parietal-bold-attenuates-shift':"""not reproduced.** The interaction is 0.079 (p = 0.54) with single-trial estimates and -0.03 (p = 0.79) with the 4 to 6 s mean, where the paper has
0.27 (p = 0.02). The random effects make no difference. The ambiguity coefficient (-1.09) matches the paper's -1.08.""",
'mcc-bold-no-effect-on-shift':"""reproduced.** The interaction is between 0.039 and 0.052 in the four readings, with p from 0.68 to 0.75. The interval reaches about 0.3, so the
paper's own estimate of 0.15 is not excluded.""",
}
def tab(rows): return "| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {a} | {b} |" for a,b in rows)
OUT={k:('partially reproduced' if v.startswith('partially') else 'not reproduced' if v.startswith('not') else 'reproduced') for k,v in R.items()}
def rows(f): return tab([(f"`{k}`",OUT[k]) for k in OUT if f(k)])
MODS={'fig2d-prediction-error-lowers-tau-i','feedback-valency-no-effect-on-tau-i','tau-i-beats-discount-model','figs2-tau-i-recovery','figs3-simulated-tau-i-consequences'}
FM=lambda k:k.startswith('fig3') or k in('prediction-error-mcc-both-conditions','no-reward-prediction-error-activity','parietal-bold-attenuates-shift','mcc-bold-no-effect-on-shift')
R['summary-beh']=rows(lambda k:k not in MODS and not FM(k))+"""
| 21 claims on the stimulation and EEG sessions | blocked, data missing |
| 6 claims on the replication sample | blocked, dataset missing |

**Differences from the paper.** The rewards come from the authors' OSF workspace. The mixed models maximise the same likelihood as glmer with other code.
The models are run in the form the Methods give, and in that of the deposited code as a variant; the paper's printed values come from the second.

**The dataset.** In 23 of 24 EEG participants the `response` column holds the reaction time. No events file has the rewards. None of the 104
anatomical images can be read. The scan of sub-40 ends eight decisions early. Three EEG recordings have fewer than 240 trials, and the event codes 40 and 80
have no description."""
R['summary-mod']=rows(lambda k:k in MODS)+"""

**Differences from the paper.** The paper prints no equation for the prediction error model or the discount model, so their form is a reading of its text. The
grid of the simulations and the number of simulated sessions are choices. **The dataset.** See `behavior.ipynb`."""
R['summary-fm']=rows(FM)+"""

**Differences from the paper.** FSL is not used: the steps of FEAT are written in Python, registration goes straight to an EPI template because no anatomical
image can be read, and prewhitening is AR(1). The smoothing, filter, event durations and model structure are not in the paper. The reward effect in the
ventral striatum, which covers the paper's peaks, and the group average of the clock check show that the pipeline can find a known effect in these
data. They do not show that it is as sensitive as the paper's.

**The dataset.** The event clock fits the scans in the group average. It could not be confirmed for each participant: the best shift of the visual response
lies more than 2 s from zero in 21 of 38, which says more about how weak the test is in one run than about the clocks."""
E
python3 - <<'E'
s=open('beh.py').read()
s=s.replace('''m = d[d.amb == a_].groupby("pv").y.mean()''','''q_ = d[d.amb == a_]; m = q_.groupby((q_.pv * 5).round() / 5).y.mean()''').replace('xlabel="visible share of the left option", ylabel="rate of left choices"','xlabel="visible share of the left option (bins of 0.2)", ylabel="rate of left choices"')
s=s.replace("Mixed model: the interval touches zero","Mixed model, here and in the paper")
s=s.replace('''  43ya7, lists no files.""")''','''  43ya7, lists no files.""")
n.code(\'\'\'
from collections import Counter
def markers(s):
    t = pdm.fetch(files[[f for f in files if f.startswith(f"sub-{s}/eeg/") and f.endswith(".vmrk")][0]]).decode("latin-1")
    return Counter(l.split("=", 1)[1].split(",")[1].strip() for l in t.splitlines() if l.startswith("Mk"))
with ThreadPoolExecutor(8) as ex: mk = list(ex.map(markers, eeg))
tot = sum(mk, Counter()); print("marker descriptions in the 24 EEG recordings:", dict(sorted(tot.items())))
for c, t_ in (("43ya7", "BEHAVIOR Raw Data"), ("68mtw", "EEG Raw Data"), ("86r3g", "MRI Raw Data"), ("yptue", "scripts for behaviour")):
    r = requests.get(f"https://api.osf.io/v2/nodes/{c}/files/osfstorage/", timeout=60).json(); print(f"OSF component {c} ({t_}): {len(r.get('data', []))} files or folders")
\'\'\', 'blocked-claims')''')
open('beh.py','w').write(s)
s=open('fm.py').read()
s=s.replace('p = {t_.pvalue:.3f}','p = {t_.pvalue:.2g}').replace('ax[3].tick_params(axis="x", labelsize=7)','ax[3].tick_params(axis="x", labelsize=6, rotation=12)')
open('fm.py','w').write(s)
E
sed -i 's/21 claims on the stim/NSTIM claims on the stim/' concl.py
../env/v/bin/python - <<'E'
import sys;sys.path.insert(0,'.')
from lib import C;import concl
b=[k for k in C if k not in concl.R];r=[k for k in b if k.startswith('figs1')];print(len(C),len(b),len(r),[k for k in concl.R if k not in C])
s=open('concl.py').read().replace('NSTIM',str(len(b)-len(r)));open('concl.py','w').write(s)
E
for f in beh mod fm; do ../env/v/bin/python $f.py || exit; done
cd ..; (env/v/bin/python dev.py behavior.ipynb > beh.dev 2>&1; grep -n -A12 "blocked-claims\|Traceback" beh.dev | cut -c1-900); grep -c TODO entries/valdebenito-oyarzo-2024/*.ipynb; date -u
```

**Agent calls Bash**

```bash
cd entries/valdebenito-oyarzo-2024 && rm -rf __pycache__ && printf 'antspyx\nipykernel\nmatplotlib\nnibabel\nnumpy\npandas\npyjags\nrequests\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: valdebenito-oyarzo-2024
type: reproduction
title: Ambiguity, tau_i and the parietal cortex (Valdebenito-Oyarzo et al. 2024)
description: Tests the behavioural, modelling and fMRI findings of Valdebenito-Oyarzo et al. (2024) on
  OpenNeuro ds004917, a choice task between lotteries with partly hidden probabilities. It fits the
  paper's mixed models and Bayesian models of choice, runs its simulations, and maps the decision and
  feedback regressors of 38 participants. The rewards come from the authors' workspace on OSF. The
  stimulation and EEG claims are blocked, as the EEG events hold no choices.
license: Apache-2.0
notebooks:
- path: behavior.ipynb
  title: Behaviour, the tau_i model and the data checks
  runtime_minutes: 22
- path: models.ipynb
  title: Prediction errors, the discount model and simulations
  runtime_minutes: 36
- path: fmri.ipynb
  title: fMRI of the decision and the feedback
  runtime_minutes: 33
helpers:
- pdm.py
- pdm_fmri.py
related:
- id: openneuro:ds004917/1.0.1
  relation: uses_data
- id: doi:10.1371/journal.pbio.3002452
  relation: reproduces
python: "3.12"
E
cd ../..; python tools/entry.py lock entries/valdebenito-oyarzo-2024 2>&1 | tail -5; grep -n "^numpy\|^pyjags\|^antspyx\|^scipy\|^pandas" entries/valdebenito-oyarzo-2024/requirements.lock.txt; $TMPDIR/env/v/bin/python -c "
import numpy,pandas,scipy,nibabel;print(numpy.__version__,pandas.__version__,scipy.__version__)"; grep python entries/valdebenito-oyarzo-2024/entry.yaml; date -u
```

```
59 28 6 ['summary-beh', 'summary-mod', 'summary-fm']
300:######## 56 blocked-claims
301-marker descriptions in the 24 EEG recordings: {'': 48, 'R128': 11330, 'S  9': 192, 'S 10': 5668, 'S 18': 124, 'S 20': 5666, 'S 30': 2223, 'S 31': 3444, 'S 40': 2835, 'S 80': 3732, 'S 82': 5742, 'S 84': 1860, 'Sync On': 7546}
302-OSF component 43ya7 (BEHAVIOR Raw Data): 0 files or folders
303-OSF component 68mtw (EEG Raw Data): 0 files or folders
304-OSF component 86r3g (MRI Raw Data): 0 files or folders
305-OSF component yptue (scripts for behaviour): 9 files or folders
306-[3.0 s]
entries/valdebenito-oyarzo-2024/behavior.ipynb:0
entries/valdebenito-oyarzo-2024/fmri.ipynb:0
entries/valdebenito-oyarzo-2024/models.ipynb:0
Sat Jan  2 01:19:46 UTC 2027
Shell cwd was reset to
```

```
wrote valdebenito-oyarzo-2024/requirements.lock.txt (Python 3.12, with hashes)
3:antspyx==0.6.3 \
726:numpy==2.3.5 \
830:pandas==3.1.2 \
1039:pyjags==2.4.0 \
1279:scipy==1.15.3 \
2.3.5 3.1.2 1.15.3
python: "3.12"
Sat Jan  2 01:19:47 UTC 2027
```

**Agent calls Bash**

```bash
grep -o -i ".\{120\}G2EA3.\{60\}" paper/*.txt | head -3; cat > entries/valdebenito-oyarzo-2024/README.md <<'E'
# Valdebenito-Oyarzo et al. (2024) from OpenNeuro ds004917

Tests the findings of [Valdebenito-Oyarzo et al. (2024)](https://doi.org/10.1371/journal.pbio.3002452) on
[OpenNeuro ds004917](https://openneuro.org/datasets/ds004917/versions/1.0.1), version 1.0.1. Participants chose between two
lotteries, and in half of the trials part of the probability was hidden. The paper models the share of the hidden probability
that people take into account, tau_i, and looks for its computation in the parietal cortex.

| Claims | Outcome |
|---|---|
| The rewards on OSF can be linked to the dataset's trials | Reproduced |
| Without ambiguity the more probable option is preferred; with it the preference goes, more so the more is hidden (four claims) | Reproduced |
| Probability and reward weigh on the choice; ambiguity lowers the weight of probability | Reproduced |
| Ambiguity spares the weight of reward | Partially reproduced |
| The tau_i model fits best; tau_i predicts the shift; no side bias; no reward bias | Reproduced |
| The group mean of tau_i is above 1 | Not reproduced in the form the Methods give; the form of the deposited code gives the paper's values |
| A prediction error lowers the next tau_i | Not reproduced |
| Winning does not change the next tau_i | Reproduced |
| The tau_i model beats a discount model | Not reproduced |
| tau_i is recovered from simulated choices; what a higher tau_i does in simulations | Partially reproduced |
| fMRI, reward of the chosen option in the ventral striatum | Reproduced |
| fMRI, midcingulate signal does not change the shift | Reproduced |
| fMRI, the other eleven claims (parietal, midcingulate, win, connectivity) | Not reproduced |
| Stimulation and EEG (22 claims) | Blocked: data missing |
| Replication sample (6 claims) | Blocked: dataset missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Three things about the dataset matter to anyone who uses it. In 23 of 24 EEG participants the `response` column of the events
holds the reaction time, so the choices under stimulation are lost. No events file holds the rewards; here they come from the
authors' R workspace on OSF. None of the anatomical images can be read at the addresses of the published snapshots.

Checks made on the data: counts of participants, sessions and trials; codes and ranges of every events column used; the sides and the choice codes, through the
win rate by chosen share; the length and resolution of the scans; the scanner's clock against the events, through the visual and motor cortex, which
holds in the group average and could not be confirmed in each participant.

- `behavior.ipynb`: data checks, problems found in the dataset, the link to the rewards, mixed models, and the tau_i model with its rivals.
- `models.ipynb`: the prediction error model, the discount model, and the simulations.
- `fmri.ipynb`: preprocessing, first-level and group models, connectivity, and trial-by-trial signals of 38 participants.
- `pdm.py`: loading, mixed models, and the Bayesian models in JAGS. `pdm_fmri.py`: the fMRI analysis, in Python, after the steps of FSL's FEAT.

The three notebooks take about 90 minutes together. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/valdebenito-oyarzo-2024-01.yaml`](../../attempts/valdebenito-oyarzo-2024-01.yaml).
E
cat > $TMPDIR/gen/rec.py <<'E'
import yaml,sys,datetime;sys.path.insert(0,'.')
from lib import C;import concl
OUT=concl.OUT
B,M,F='behavior.ipynb','models.ipynb','fmri.ipynb'
REW="The left option's reward comes from the authors' R workspace on OSF, as no events file holds it (claim osf-reward-link)."
GLM="The mixed model is fitted with code written for this entry, which maximises the same Laplace approximation as glmer; its log likelihoods match those printed in fmri_paper_V2_OSF.R within 0.5."
SEED="The four extra seeds use one shorter chain each (burn-in 2,000, 1,000 samples kept)."
FSL="FSL is replaced by Python code that follows FEAT with its defaults (5 mm, 100 s, FLAME 1, Gaussian random field), an assumption the claims file makes as the Methods name only FSL. The mean EPI goes straight to an EPI template with ANTs, since every anatomical image is unreadable; prewhitening is AR(1); the brain mask and motion correction are this entry's."
ADL="Assumed for Eqs 20 and 21 that the model holds exactly the regressors they list, with raw values, and that a decision lasts from the options' onset to the response, because the equations list every regressor and include the reaction time. Brief events, centred regressors with a constant for each phase, and decision and feedback in one fit are shown beside it."
ADJ="Assumed for the feedback model that the decision regressors are in the same fit and that feedback lasts its 3 s, as the decision ends shortly before the feedback (Methods, Functional MRI data, gives neither). The other five readings are shown."
Q4="Asked of the paper's authors, in finding {}."
o={}
def put(k,notes,dev=(),meas=None,assumed=False,seed=False,nb=B):
    d=dict(claim=k,outcome=OUT[k].replace(' ','_'),notebook=nb,output='claim:'+k)
    if meas is not None: d['measured']=meas
    d['notes']=notes
    if dev: d['deviations']=list(dev)
    if assumed: d['assumed']=True
    if seed: d['seed_sensitive']=True
    o[k]=d
put('osf-reward-link',"Each of the 38 participants of the workspace matches a different BIDS subject on 40 of 40 trials in hidden proportion and visible share; the next best subject matches at most 8. The choices, not used in the match, agree on all 40 trials for all 38.")
put('fig2a-no-ambiguity-prefers-probability',"Rate 0.655 with equal shares kept (Wilcoxon p = 3.1e-05) and 0.728 with them excluded (p = 5e-06); only the first is within tolerance, and the criterion asks for one. Intercept 1.172, p = 8.3e-10.",[GLM],[.655,1.172])
put('fig2a-ambiguity-no-preference',"Mean rate 0.511, Wilcoxon p = 0.72, bootstrap 95% interval 0.439 to 0.578. No ambiguity trial has equal shares, so the variant is the same.",(),.511)
put('fig2a-ambiguity-lowers-probability-choice',"Mean difference -0.145 (paired Wilcoxon p = 8.7e-05), lower in 30 of 38; with equal shares excluded -0.217 (p = 2.3e-06). Ambiguity coefficient -1.125, s.e. 0.158, z = -7.10, p = 1.2e-12, 1,444 d.f.",[GLM],-1.125)
put('fig2b-ambiguity-degree',"rho = -0.249 over 189 points, p = 0.00054. Coefficient of Pa -3.296, s.e. 0.659, z = -5.0, 1,440 d.f.; the fit is singular. With Pa alone -2.046. One participant has no trial at the degree 0.8.",[GLM],[-.249,-3.296])
put('logit-probability-and-reward-weights',"Mixed model 13.26 (s.e. 1.57) and 6.54 (s.e. 1.27). Bayesian means 6.83 (HDI 5.99 to 7.62) and 1.30 (0.79 to 1.76), p_MCMC below 0.0007. Over the five seeds 6.79 to 7.20 and 1.30 to 1.37.",[REW,GLM,SEED],[13.26,6.54,6.83,1.30])
put('fig2d-ambiguity-lowers-probability-weight',"Mixed model -16.00 (s.e. 2.31, p = 4.8e-12). Bayesian mean -3.89, HDI -4.58 to -3.22, negative in 38 of 38 participants. Over the five seeds -4.15 to -3.85. The largest Gelman-Rubin statistic of this model is 1.088, for this term.",[REW,GLM,SEED],[-16.0,-3.89])
put('fig2d-ambiguity-spares-reward-weight',"Mixed model -3.21, s.e. 1.60, p = 0.045 (paper -2.9, p = 0.06). Bayesian mean -0.16, HDI -0.39 to 0.09, p = 0.199; over the five seeds -0.20 to -0.14, p 0.096 to 0.296. The log likelihood is -744.9 here and -745.4 in the authors' script, so the two fits fall on either side of 0.05 for a numerical reason.",[REW,GLM,SEED])
put('fig2c-tau-i-model-fits-best',"Methods form, DIC and LOOIC minus tau_i: null 243.2 and 252.4, logit 67.3 and 64.2, tau_b 3.4 and 3.8. Code form: 224.2 and 246.7, 50.1 and 59.7, 18.0 and 15.0. The tau_i + Wr model, which does not decide, is 4.8 and 2.8 above it in the Methods form and 1.0 below in DIC in the code form. tau_i is lowest under all five seeds (DIC lead over tau_b 0.3 to 27.1).".replace(': ',', '),[REW,SEED,"The models follow the Methods; the deposited code's priors, lack of truncation and form of the choice rule are the variant."])
put('fig2d-tau-i-above-one',"Methods form, mu.tau_i mean 1.209, HDI 0.011 to 2.219, p_MCMC 0.747; over the five seeds 1.15 to 1.23, p 0.708 to 0.838. Code form 1.819, HDI 1.247 to 2.481, p = 0.001, the paper's values. With the truncation at zero of the Methods, mu.tau_i is the location of the distribution and not its mean. The mean of the participants' tau_i is 2.06 (HDI 1.38 to 2.81) in the Methods form and 1.82 (1.31 to 2.48) in the code form, above 1 with p below 0.001 in both, so the data support the statement although the criterion's test does not. Asked of a reader (questions/valdebenito-oyarzo-2024.yaml) and of the paper's authors, in finding 7.",[REW,SEED,"The code form, which the claims file makes a variant, is shown beside the Methods form and does not decide."],1.209)
put('fig2e-tau-i-predicts-shift',"Reading (a) rho = -0.745, (b) -0.736. Regression coefficient of tau_i -0.150 (t = -8.2) and -0.237 (t = -9.7), 32 d.f. In the code form rho is -0.745 and -0.757. Over the five seeds (a) runs from -0.745 to -0.722. tau_i and the shift come from the same choices.",[REW,GLM,SEED],-.745)
put('fig2d-no-laterality-bias',"Mean 0.485, HDI 0.450 to 0.518, p = 0.382; code form 0.507, p = 0.740. Over the five seeds 0.482 to 0.487, p 0.318 to 0.460.",[REW,SEED],.485)
put('fig2d-no-reward-bias',"Mean 0.328, HDI -0.092 to 0.825, p = 0.105; code form 0.502, HDI -0.189 to 1.271, p = 0.125. Over the five seeds 0.304 to 0.413, p 0.056 to 0.120.",[REW,SEED])
PE="Assumed that the effect is added to the participant's tau_i and the sum is floored at zero, since Eqs 1 to 3 have no meaning for a negative share; the paper prints no equation."
put('fig2d-prediction-error-lowers-tau-i',"Readings a,c and b,c (any preceding trial) -1.77 (HDI -5.19 to 1.69, p = 0.349) and -1.65 (p = 0.284). Readings a,d and b,d (ambiguity trials only) 1.21 (p = 0.499) and 1.13 (p = 0.466). None is significant. Over the five seeds reading a,c runs from -3.35 to -1.17, p 0.140 to 0.458. One short chain in the code form gives -3.29, p = 0.042, outside the tolerance. The model has a higher DIC than the tau_i model (1531.5 to 1550.2 against 1494.9) and a lower LOOIC. Open in the paper are the equation, the tau_i used in the prediction error and which trial precedes; asked in finding 8.",[REW,SEED,PE],-1.77,True,nb=M)
put('feedback-valency-no-effect-on-tau-i',"Means -0.03, -0.09, -0.13 and -0.09 in the readings a,c, a,d, b,c and b,d, p 0.791 to 0.914; HDI of a,c -1.70 to 1.78. Over the five seeds -0.18 to -0.02, p 0.802 to 0.950. The interval is about nine times as wide as the paper's. The open points are those of fig2d-prediction-error-lowers-tau-i (finding 8).",[REW,SEED,PE,"Judged on the same fits as the prediction error, so the seed is that claim's."],None,True,nb=M)
put('tau-i-beats-discount-model',"Discount minus tau_i, DIC and LOOIC. Reading (b) -21.9 and -12.9, over the extra seeds -40.4 to -10.5 and -12.0 to -6.2. Reading (a) 6.6 and 0.2, over the extra seeds 2.1 to 30.9 and 1.1 to 9.0. Under (a) alone the claim would be partially reproduced. Which formulation the paper fitted is asked in finding 9.",[REW,SEED,"Assumed reading (b), the formulation of reference 28 without a weighting function, because the paper points to that reference for the detailed formulation (\"see [28,29] for detailed formulations\"). Each option's probability is its visible part plus half the hidden part, minus delta times Pa / 2."],[-21.9,-12.9],True,nb=M)
put('figs2-tau-i-recovery',"Recovered mu.tau_i 0.02, 0.34, 0.92, 1.87, 1.94 and 2.63 for generative 0, 0.5, 1, 1.5, 2 and 3. Order holds (reading b). Five of six values lie in their HDI (reading a); 0 cannot, as the prior starts at 0.01 (HDI 0.010 to 0.051). The five seeds all give five of six. Under seed +4000 the order fails between 1.5 and 2 (1.80 and 1.60), which would be not reproduced; the participants' mean is in order under all seeds.",[REW,SEED,"The grid 0, 0.5, 1, 1.5, 2, 3 is a choice; the paper does not give its values."],None,False,True,nb=M)
put('figs3-simulated-tau-i-consequences',"From tau_i 0 to 3 the mean reward rises from 0.223 to 0.245, winning falls from 0.614 to 0.570, the more probable choice from 0.757 to 0.573, and the reward prediction error rises from 0.167 to 0.221 (a) and 0.195 to 0.262 (b). The probability prediction error rises throughout, 0.382 to 0.417, with its maximum at 3 and not between 0.5 and 1.5. The same under all five seeds. With tau_i = 1 in P_all it is flat (0.4065 to 0.4070).",[REW,"Wins are drawn from the visible part plus half the hidden part, and 200 sessions are averaged per tau_i; the paper gives neither. P_all in the prediction error uses the generative tau_i (Methods, Functional MRI data)."],nb=M)
put('fig3a-reward-ventral-striatum',"Adopted reading, clusters of 666 voxels at (-12, 12, 2), p = 4.1e-10, and 494 at (12, 14, -2), p = 3.8e-08, with 47 and 26 voxels in the accumbens labels; both cover the peaks of S2 Table. The long fit with both phases also reaches both sides (25 and 6 voxels). Brief events and centred regressors reach neither. Event duration and model structure are asked in finding 10.",[REW,FSL,ADL],None,True,nb=F)
put('fig3a-ambiguity-degree-parietal',"No positive cluster for Pa in any of six readings. At (-16, -64, 50) t(37) = 0.82, p = 0.41. Pa and the ambiguity dummy correlate at 0.95. The dummy has a right parietal cluster in the centred models only. Finding 10 asks for the settings.",[REW,FSL,ADL],None,True,nb=F)
put('fig3a-chosen-probability-right-ips',"No cluster in either direction in the adopted reading, and no positive cluster in any of six. At (30, -44, 40) t(37) = 0.60, p = 0.55, positive in 22 of 38. Finding 10 asks for the settings.",[REW,FSL,ADL],None,True,nb=F)
put('fig3a-underestimated-uncertainty-parietal',"No positive cluster in any of twelve readings. With each regressor entered alone after removing the other, t(37) = 1.34 at (14, -66, 58) and 2.25 (p = 0.031, uncorrected) at (32, -44, 42); with both entered, 0.16 and 0.51. Finding 10 asks for the settings.",[REW,FSL,ADL],None,True,nb=F)
put('fig3a-right-parietal-only-underestimation',"No parietal cluster for tau_i = 0 on either side in any reading. For tau_i = 1, clusters on both sides in the two long readings with both regressors entered (right 279 and 439 voxels, left 862 and 698), none in the other ten. Finding 10 asks for the settings.",[REW,FSL,ADL],None,True,nb=F)
put('fig3a-objective-uncertainty-regions',"With both regressors entered and long events, two of five regions, left parietal (797 voxels) and left somatosensory (505), whose clusters cover the peaks (-54, -20, 42) and (-16, -70, 52). None of five in the other ten readings. No cluster in the supplementary motor area, midcingulate cortex or striatum. Finding 10 asks for the settings.",[REW,FSL,ADL],None,True,nb=F)
put('fig3b-win-ventral-striatum',"No positive cluster in the accumbens in any of six readings; one reading has 9 voxels of a cluster in the right striatum. At (-20, 12, 0) and (16, 16, 0) t(37) = -1.35 and -1.89. The win dummy and the reward obtained correlate at 0.72. Finding 10 asks for the settings.",[REW,FSL,ADJ],None,True,nb=F)
MCC="The midcingulate cortex is taken as Harvard-Oxford cingulate and paracingulate cortex with y from -22 to 30 and z above 20 mm, as the atlases have no such label."
put('fig3b-prediction-error-mcc',"No midcingulate cluster in any of six readings. At (-8, 18, 44) t(37) = 0.27, p = 0.79. The adopted model has positive clusters in the parietal cortex (388, 229 and 201 voxels). Finding 10 asks for the settings.",[REW,FSL,ADJ,MCC],None,True,nb=F)
put('prediction-error-mcc-both-conditions',"No midcingulate cluster with or without ambiguity, and none for the difference in either direction, in any reading. The criterion gives partially reproduced when one condition lacks the cluster and does not name the case where both do; with no signal in either condition the claim has no support, so it is recorded as not reproduced. Finding 10 asks for the settings.",[REW,FSL,ADJ,MCC],None,True,nb=F)
put('no-reward-prediction-error-activity',"Reading (c), adopted, seven negative clusters, the largest 286 voxels at (-50, -28, 54), p = 4.7e-05. The long centred model and brief events with both phases in the fit have none, which would be reproduced; the other three readings have clusters. Reading (d) is a variant with 16 negative clusters. Finding 10 asks for the settings.",[REW,FSL,ADJ],None,True,nb=F)
put('fig3b-ips-connectivity',"No positive cluster anywhere in any of eight readings (seed g or h, raw or deconvolved, long or brief). With the raw signal and 3 s events the interaction is negative in the midcingulate cortex (118 and 209 voxels) and the striatum (51 and 97). Seed and signal are asked in finding 11.",[REW,FSL,ADJ,MCC,"The maps that should define the seed have no cluster here. The seeds are 8 mm spheres at the paper's peaks, (30, -44, 40) for h and its overlap with (32, -44, 42) for g."],None,True,nb=F)
SIG="The maps that should define the region have no cluster there. 8 mm spheres at the peaks of S2 Table stand in, {}."
put('parietal-bold-attenuates-shift',"Interaction 0.079 (s.e. 0.128, p = 0.54) in a,c and a,d, and -0.034 and -0.035 (p = 0.79 and 0.78) in b,c and b,d; likelihood ratio at most 0.38. Parietal signal alone -0.04 to 0.05, p above 0.6. Ambiguity -1.09. Nine untied trials of sub-40 have no signal, which leaves 1,435 d.f. The signal and the region are asked in finding 11.",[REW,FSL,SIG.format("(14, -66, 58) and (32, -44, 42)"),GLM],.079,True,nb=F)
put('mcc-bold-no-effect-on-shift',"Interaction 0.052, 0.050, 0.042 and 0.039 in the four readings, p 0.68 to 0.75, 95% interval about -0.20 to 0.30. Deviance of the parietal minus the midcingulate model -0.12 to 0.57. The signal and the region are asked in finding 11.",[REW,FSL,SIG.format("(-8, 18, 44)"),GLM],None,True,nb=F)
TMS="Needs each trial's choice under stimulation. The response column holds the reaction time in 23 of 24 EEG participants, in both versions, and the recordings' markers hold no choice (finding 1)."
for k in C:
    if k in o: continue
    if k.startswith('figs1'): o[k]=dict(claim=k,outcome='blocked',blocked_by='dataset_missing',notebook=B,output='blocked-claims',notes="The replication sample is not in the dataset. The paper points to OSF zd3g7, whose component for the raw behaviour, 43ya7, lists no files.")
    else:
        t=TMS
        if k.startswith(('fig5','fig6')): t="Needs the probability or the outcome of the chosen option, and so the choice, in each trial of the EEG session. The response column holds the reaction time in 23 of 24 participants (finding 1)."+(" The source model would also need the anatomical images, which cannot be read (finding 3)." if k in('fig5b-delta-source-mcc','fig5c-ips-and-ppc-tms-delta','fig6a-theta-source-fef','fig6b-parietal-tms-lowers-theta','fig6c-only-ips-tms-modulates-fef') else "")
        elif k in('parietal-tms-no-change-in-earnings','parietal-tms-lowers-probability-weight','parietal-tms-spares-reward-weight','fig4c-parietal-tms-raises-tau-i','tms-tau-i-model-fits-best','tms-spares-other-parameters','ips-and-ppc-tms-each-raise-tau-i','ips-ppc-tms-no-difference-tau-i','tms-spares-feedback-influence'): t+=" The rewards of this session are in no file either (finding 2)."
        if k=='parietal-tms-no-change-in-earnings': t+=" The win rate by stimulation site could be compared, but not the reward obtained, and the claim needs both."
        o[k]=dict(claim=k,outcome='blocked',blocked_by='data_missing',notebook=B,output='finding-eeg-response-is-rt',notes=t)
def fd(kind,st,**k): return dict(kind=kind,statement=st,**k)
V=['1.0.0','1.0.1']
fin=[
fd('metadata_error',"In the events files of 23 of the 24 EEG participants the response column, described as the option chosen (1 left, 2 right), holds the reaction time in milliseconds, equal to the rt column on every trial. Only sub-44 has choices. The markers of the recordings hold no choice, so the choices under stimulation cannot be recovered from the dataset. The fMRI files are right.",about='data',severity='major',versions=V,notebook=B,output='finding-eeg-response-is-rt'),
fd('data_missing',"No events file holds the rewards at stake or obtained, although code 9 marks the screen that shows them. Every analysis of reward needs them. For the fMRI session they are in the authors' R workspace on OSF (yptue), and for the EEG session in no file found.",about='data',severity='major',notebook=B,output='finding-rewards-missing'),
fd('data_missing',"None of the 52 T1w and 52 T2w images can be read at the address of its snapshot; the store answers 404, NoSuchVersion. The BOLD images are fine. Registration through the anatomy and source models of the EEG are not possible. If the images were withdrawn on purpose, the dataset does not say so.",about='data',severity='major',versions=V,notebook=B,output='finding-anatomicals-unreadable'),
fd('data_missing',"The BOLD run of sub-40 has 167 volumes and ends at 369 s, while the events go on, with the last decision at 455 s; eight decisions have no scan.",about='data',severity='minor',notebook=B,output='finding-sub-40-scan-short'),
fd('metadata_insufficient',"The EEG session has 234 trials in sub-39, 191 in sub-44 and 200 in sub-48, where the paper has 240, with no note. One trial each in sub-37 and sub-42 has a reaction time of -99. Event codes 40 and, in the EEG files, 80 have no description, the response is said to be one of 0 and 1 while its levels are 1 and 2, and the duration column holds 1 throughout with the unit milliseconds.",about='data',severity='minor',notebook=B,output='finding-events-labels'),
fd('other',"The files differ from the paper in small ways. Ages run from 18 to 31, where the paper says 18 to 45. There are 38 participants with fMRI, where 39 were scanned. The voxels are 2.97 x 2.97 x 4.02 mm, where the paper says 3 x 3 x 3 mm.",about='data',severity='minor',notebook=B,output='sanity'),
fd('code_mismatch',"The Methods say that participants' tau_i, alpha and gamma are truncated at zero, with uniform(0.01, 100) group means and the choice rule beta_1 (U - beta_0). The deposited JAGS files have no truncation, narrower priors and beta_0 + beta_1 U. The values printed for tau_i (1.8, HDI 1.2 to 2.4, p = 0.001) come from the code's form; the Methods' form gives 1.21, HDI 0.01 to 2.22, p = 0.75 for the same parameter. Were the published results fitted with the deposited code, and is the test against 1 meant for the mean of the participants' values?",about='paper',notebook=B,output='claim:fig2d-tau-i-above-one'),
fd('methods_unavailable',"The model with effects of the previous prediction error and win on tau_i has no equation and no deposited script. What is its equation, is tau_i kept at or above zero, does the prediction error use the participant's tau_i or 1, does the preceding trial have to be one with ambiguity, and what are the priors? The sign of the prediction error effect here depends on which trial counts as the preceding one.",about='paper',notebook=M,output='claim:fig2d-prediction-error-lowers-tau-i'),
fd('methods_unavailable',"The discount model compared with the tau_i model has no equation and no deposited script. Is it the formulation of Levy et al. (2010), or does it keep the probability weighting of Eq 6, and how do the two options share the discount? The two readings here differ in which model wins.",about='paper',notebook=M,output='claim:tau-i-beats-discount-model'),
fd('methods_unavailable',"For the fMRI the paper does not give the smoothing, the high-pass filter, the group model, the event durations, whether constant regressors for decision and feedback were included, whether modulators were centred, or whether both phases were in one model. Could the FEAT design files and the unthresholded maps be shared? Several outcomes here change with these choices.",about='paper',notebook=F,output='claim:fig3a-reward-ventral-striatum'),
fd('methods_unavailable',"The seed of the connectivity analysis is given in two ways (Results, and the legend of Figure 3), and it is not said whether its signal was deconvolved. How the BOLD signal of a single decision was extracted for the mixed models is not described either. Which were used?",about='paper',notebook=F,output='claim:fig3b-ips-connectivity'),
fd('paper_inconsistency',"The PPI list of S2 Table repeats the Win list, so the connectivity result has no coordinates. The Results give 0.66 for the effect of stimulation on tau_i, and S3 Table 0.497. Could the correct PPI list be given?",about='paper'),
fd('other',"The paper points to OSF for its data, but the components for the raw behaviour (43ya7), EEG (68mtw) and MRI (86r3g) list no files on 2027-01-02. Only the scripts and the R workspace of the fMRI sample (yptue) are there. The data of the replication sample are in no open archive found.",about='paper',notebook=B,output='blocked-claims'),
]
rec=dict(schema_version=3,id='valdebenito-oyarzo-2024-01',datasets=[dict(archive='openneuro',id='ds004917',version='1.0.1',doi='10.18112/openneuro.ds004917.v1.0.1',relation='primary')],
missing_datasets=[dict(archive='osf',id='43ya7',name='BEHAVIOR Raw Data (component of OSF zd3g7)',why='The component is public and lists no files, so the replication sample of 20 participants cannot be read.')],
paper='doi:10.1371/journal.pbio.3002452',date=datetime.date(2027,1,1),entry='valdebenito-oyarzo-2024',
provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-21'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/53209763642')),
inputs=[dict(what="The reward of the left option by trial, with the hidden proportion, visible probability and choice used to link it, from the authors' R workspace model_fMRI_23082022.RData (MD5 e21460357ed87b8864a784eef348ca41).",source='https://osf.io/download/vmz4r, component yptue of OSF zd3g7'),
dict(what='The form of the models and tests, from fmri_paper_V2_OSF.R, HDIofMCMC.r and the JAGS files.',source='OSF zd3g7, component yptue, files of 2023-04-04'),
dict(what='EPI, T1w and brain mask templates in MNI152NLin2009cAsym at 2 mm.',source='TemplateFlow, tpl-MNI152NLin2009cAsym, at the object versions named in pdm_fmri.py'),
dict(what='The MNI152 2 mm brain and mask, and the Harvard-Oxford and Juelich atlases.',source='https://git.fmrib.ox.ac.uk/fsl data_standard at tag 2208.0 and data_atlases at tag 2103.0')],
outcomes=[o[k] for k in C],findings=fin)
class D(yaml.SafeDumper):
    def increase_indent(s,flow=False,indentless=False): return super().increase_indent(flow,True)
yaml_s=yaml.dump(rec,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
R=''
open(R+'attempts/valdebenito-oyarzo-2024-01.yaml','w').write(yaml_s)
from collections import Counter;print(Counter(x['outcome'] for x in rec['outcomes']));assert '\u2014' not in yaml_s and 'rather' not in yaml_s
q=dict(dataset='openneuro:ds004917',paper='doi:10.1371/journal.pbio.3002452',questions=[dict(claim='fig2d-tau-i-above-one',asked=datetime.date(2027,1,1),
question="The expected value (1.8, tolerance 0.6) and the test come from S1 Table and the Results, and these values are those of the deposited JAGS file, which the criterion makes a variant. Should the code's form decide for this claim, or should the group mean in the Methods' form be the mean of the participants' tau_i in place of the parameter mu.tau_i?",
passage="Results, Cognitive modeling of behavior, paragraph 4, \"The posterior distribution of the parameter τi was greater than 1 [...] (τi mean = 1.8; HDI = [1.2 2.4]; pMCMC = 0.001\"; Modelo_cognitivo_bayesiano_tau_ih_bi.txt (OSF yptue), dnorm without T(0,).",
why="With the truncation at zero of the Methods, mu.tau_i is the location of a truncated normal and not its mean. It gives 1.21 with p = 0.75, which is not reproduced. The code's form gives 1.82, HDI 1.25 to 2.48, p = 0.001, and the mean of the participants' values in the Methods' form gives 2.06, HDI 1.38 to 2.81, p below 0.001. Either would be reproduced.")])
open(R+'questions/valdebenito-oyarzo-2024.yaml','w').write("# Questions from attempt valdebenito-oyarzo-2024-01 about the claims file\n# claims/valdebenito-oyarzo-2024.yaml. The attempt applied the criteria as written.\n"+yaml.dump(q,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
E
cd $TMPDIR/gen && ../env/v/bin/python rec.py; cd - >/dev/null; rm -rf entries/valdebenito-oyarzo-2024/__pycache__; python tools/entry.py check entries/valdebenito-oyarzo-2024; grep -n "—\|rather" entries/valdebenito-oyarzo-2024/* claims/valdebenito-oyarzo-2024.yaml questions/valdebenito-oyarzo-2024.yaml | grep -v lock | cut -c1-160 | head; git status --short; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,24p attempts/valdebenito-oyarzo-2024-01.yaml; grep -n -A8 "class.*Loader\|def _parsed" tools/entry.py | head -30
```

```
schema_version: 3
id: valdebenito-oyarzo-2024-01
datasets:
-
archive: openneuro
id: ds004917
version: 1.0.1
doi: 10.18112/openneuro.ds004917.v1.0.1
relation: primary
missing_datasets:
-
archive: osf
id: 43ya7
name: BEHAVIOR Raw Data (component of OSF zd3g7)
why: The component is public and lists no files, so the replication sample of 20 participants cannot be
read.
paper: doi:10.1371/journal.pbio.3002452
date: 2027-01-01
entry: valdebenito-oyarzo-2024
provenance:
[... 13 more lines not kept]
```

**Agent**

My indentation override was wrong, since its two arguments were swapped. Dropping it, rechecking, and starting the clean run if the check passes.

**Agent calls Bash**

```bash
cd $TMPDIR/gen && sed -i 's/^    def increase_indent.*$/    pass/' rec.py && ../env/v/bin/python rec.py; cd - >/dev/null
$TMPDIR/env/v/bin/python - <<'E'
import yaml
for p in('attempts/valdebenito-oyarzo-2024-01.yaml','questions/valdebenito-oyarzo-2024.yaml'): yaml.safe_load(open(p))
E
rm -rf entries/valdebenito-oyarzo-2024/__pycache__
python tools/entry.py check entries/valdebenito-oyarzo-2024 && date -u && python tools/entry.py all entries/valdebenito-oyarzo-2024 2>&1 | tail -40; date -u
```

```
Exit code 143
Command timed out after 1h 0m 0s
Counter({'blocked': 28, 'reproduced': 14, 'not_reproduced': 14, 'partially_reproduced': 3})
0 error(s)
Sat Jan  2 01:22:10 UTC 2027
```

**Agent**

My mistake: I left the command at its default one-hour limit, which cut the run off partway. Checking what it finished before deciding how to use the time left.

**Agent calls Bash**

```bash
date -u; ls -la --time-sync executed/valdebenito-oyarzo-2024 2>/dev/null || ls -la --time-style=full-iso executed/valdebenito-oyarzo-2024; ps aux | grep -c "[j]upyter\|[i]pykernel"; free -g | head -2; git status --short | grep -v "??"; git check-ignore executed
```

```
Sat Jan  2 02:22:10 UTC 2027
total 944
drwxr-xr-x 3 runner runner   4096 2027-01-02 02:18:46.949070071 +0000 .
drwxr-xr-x 3 runner runner   4096 2027-01-02 01:22:25.077621805 +0000 ..
drwxr-xr-x 5 runner runner   4096 2027-01-02 01:22:25.392945413 +0000 .venv
-rw-r--r-- 1 runner runner 673031 2027-01-02 01:43:30.865603988 +0000 behavior.ipynb
-rw-r--r-- 1 runner runner 277270 2027-01-02 02:18:46.950724511 +0000 models.ipynb
0
               total        used        free      shared  buff/cache   available
Mem:              15           1           8           0           6          14
 M claims/valdebenito-oyarzo-2024.yaml
executed
```

**Agent calls Bash**

```bash
cd entries/valdebenito-oyarzo-2024 && O=$(realpath ../../executed/valdebenito-oyarzo-2024) && ls && PYTHONDONTWRITEBYTECODE=1 JUPYTER_PATH=$O/.venv/share/jupyter $O/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --ExecutePreprocessor.kernel_name=registry-valdebenito-oyarzo-2024 --output-dir $O --output fmri.ipynb fmri.ipynb 2>&1 | tail -5; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import nbformat,sys,os,base64,difflib
T=os.environ['TMPDIR'];name,dev=sys.argv[1:3]
nb=nbformat.read('executed/valdebenito-oyarzo-2024/'+name,as_version=4);ex=[]
src=nbformat.read('entries/valdebenito-oyarzo-2024/'+name,as_version=4)
assert [c.source for c in nb.cells]==[c.source for c in src.cells];print('source identical',len(nb.cells))
for c in nb.cells:
    if c.cell_type!='code':continue
    for o in c.outputs:
        if o.output_type=='stream': ex+=o.text.splitlines()
        if o.output_type=='error': print('ERROR',o.ename)
        if 'data' in o and 'image/png' in o.data: open(f"{T}/fig/x-{name[:4]}-{c.metadata.tags[0].replace(':','_')}.png",'wb').write(base64.b64decode(o.data['image/png']))
d=[l for l in open(f'{T}/{dev}').read().splitlines() if l and not l.startswith(('########','[')) ]
ex=[l for l in ex if l]
df=[l for l in difflib.unified_diff(d,ex,lineterm='',n=0) if not l.startswith(('@@','---','+++'))]
print(len(d),len(ex),'differing lines',len(df));print('\n'.join(l[:260] for l in df[:60]))
E
P=$TMPDIR/env/v/bin/python; $P $TMPDIR/cmp.py behavior.ipynb beh.dev; $P $TMPDIR/cmp.py models.ipynb mod.dev; cd $TMPDIR; $P - <<'E'
import glob,os
from PIL import Image
for p,cols in(('beha',3),('mode',2)):
    ims=[Image.open(f).convert('RGB') for f in sorted(glob.glob(f'fig/x-{p}-*.png'))];rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
    W=max(sum(i.width for i in r) for r in rows);H=sum(max(i.height for i in r) for r in rows);o=Image.new('RGB',(W,H),'white');y=0
    for r in rows:
        x=0
        for i in r:o.paste(i,(x,y));x+=i.width
        y+=max(i.height for i in r)
    o.save(f'fig/xsheet-{p}.png');print(len(ims),o.size)
E
```

```
README.md
__pycache__
behavior.ipynb
entry.yaml
fmri.ipynb
models.ipynb
pdm.py
pdm_fmri.py
requirements.in
requirements.lock.txt
[NbConvertApp] Converting notebook fmri.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 2798484 bytes to executed/valdebenito-oyarzo-2024/fmri.ipynb
Sat Jan  2 02:52:09 UTC 2027
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/nbformat/__init__.py", line 169, in read
    buf = fp.read()
          ^^^^^^^
AttributeError: 'str' object has no attribute 'read'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/claude-1001/cmp.py", line 3, in <module>
    nb=nbformat.read('executed/valdebenito-oyarzo-2024/'+name,as_version=4);ex=[]
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/nbformat/__init__.py", line 171, in read
    with open(fp, encoding="utf8") as f:  # noqa: PTH123
         ^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'executed/valdebenito-oyarzo-2024/behavior.ipynb'
Traceback (most recent call last):
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/nbformat/__init__.py", line 169, in read
    buf = fp.read()
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=$TMPDIR/env/v/bin/python; for a in "behavior.ipynb beh.dev" "models.ipynb mod.dev" "fmri.ipynb fm.dev"; do echo "== $a"; $P $TMPDIR/cmp.py $a; done
cd $TMPDIR; $P - <<'E'
import glob
from PIL import Image
for p,cols in(('beha',3),('mode',2),('fmri',2)):
    ims=[Image.open(f).convert('RGB') for f in sorted(glob.glob(f'fig/x-{p}-*.png'))];rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
    W=max(sum(i.width for i in r) for r in rows);H=sum(max(i.height for i in r) for r in rows);o=Image.new('RGB',(W,H),'white');y=0
    for r in rows:
        x=0
        for i in r:o.paste(i,(x,y));x+=i.width
        y+=max(i.height for i in r)
    o.save(f'fig/xsheet-{p}.png');print(len(ims),o.size)
E
cd  date -u
```

```
== behavior.ipynb beh.dev
source identical 58
227 227 differing lines 0

== models.ipynb mod.dev
source identical 23
76 76 differing lines 0

== fmri.ipynb fm.dev
source identical 49
319 318 differing lines 425
-preprocessed 38 participants, 0 min
-volumes per run 167 to 258; repetition time 2.21 s; voxels in all participants: 225554 of 228483 in the standard brain (98.7%)
+preprocessed 38 participants, 19 min
+volumes per run 167 to 258; repetition time 2.21 s; voxels in all participants: 225568 of 228483 in the standard brain (98.7%)
-V1 R2    0.053  0.061  0.063  0.060  0.057  0.059  0.069  0.083  0.093  0.093  0.081  0.066  0.059  0.063  0.073  0.080  0.077  0.064  0.051
-motor r  0.010  0.008  0.007  0.007  0.005  0.007  0.013  0.020  0.029  0.037  0.043  0.047  0.045  0.039  0.031  0.023  0.016  0.011  0.006
+V1 R2    0.053  0.060  0.063  0.060  0.057  0.059  0.069  0.083  0.093  0.092  0.081  0.066  0.059  0.063  0.073  0.079  0.076  0.064  0.051
+motor r  0.010  0.008  0.007  0.007  0.005  0.008  0.013  0.021  0.029  0.037  0.044  0.047  0.045  0.039  0.031  0.023  0.016  0.011  0.006
-motor contrast at zero shift: mean r 0.037, above zero in 24 of 38, t test p = 0.00852
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
P=$TMPDIR/env/v/bin/python; $P - <<'E'
import nbformat
for c in nbformat.read('executed/valdebenito-oyarzo-2024/fmri.ipynb',as_version=4).cells:
    if c.cell_type=='code':
        t=''.join(o.text for o in c.outputs if o.output_type=='stream' and o.name=='stdout')
        if t: print('##',(c.metadata.tags or ['-'])[0]);print('\n'.join(l[:250] for l in t.splitlines()))
E
grep -n "registration(\|seed" entries/valdebenito-oyarzo-2024/pdm_fmri.py
```

```
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/nbformat/_struct.py", line 129, in __getattr__
    raise AttributeError(key) from None
AttributeError: tags
152:        r = ants.registration(fixed, moving, "SyN", syn_metric="mattes", reg_iterations=(40, 20, 5), random_seed=1,
193:        g = ants.registration(fixed3, n4, "SyN", syn_metric="CC", syn_sampling=2, reg_iterations=iters, random_seed=1,
522:    """Interaction of a seed's signal with ambiguity minus no ambiguity at feedback, added to the seed and the
523:    regressors of the joint feedback model. Readings: seed, raw or deconvolved signal, feedback duration."""
524:    name, S, v, seeds = job
530:    for sd, region in seeds.items():
544:                out[sd, how, dur] = fit_subject(S, {"ppi": x, "seed": ts, "psy": psy, **cols}, {"ppi": {"ppi": 1}})["ppi"]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/xsheet-beha.png"
}
```

Result: no output.

**Message**

[Image: original 2335x1665, displayed at 2000x1426. Multiply coordinates by 1.17 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/xsheet-mode.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/xsheet-fmri.png"
}
```

Result: no output.

**Message**

[Image: original 1922x2527, displayed at 1521x2000. Multiply coordinates by 1.26 to map to original image.]

**Agent calls Bash**

```bash
P=$TMPDIR/env/v/bin/python; $P - <<'E'
import nbformat
for c in nbformat.read('executed/valdebenito-oyarzo-2024/fmri.ipynb',as_version=4).cells:
    if c.cell_type=='code':
        t=''.join(o.text for o in c.outputs if o.output_type=='stream' and o.name=='stdout')
        if t: print('##',(c.metadata.get('tags') or ['-'])[0]);print('\n'.join(l[:215] for l in t.splitlines()))
E
date -u
```

```
## -
dataset ds004917 version 1.0.1
each participant's tau_i (posterior median, the fit of behavior.ipynb): 0.17 to 3.19
## -
preprocessed 38 participants, 19 min
## sanity
volumes per run 167 to 258; repetition time 2.21 s; voxels in all participants: 225568 of 228483 in the standard brain (98.7%)
largest translation, mm: median 0.39, max 2.43 (sub-43)
decisions after the end of the scan: {'40': 8}
region sizes in voxels: {'accumbens L': 89, 'accumbens R': 84, 'IPS L': 1001, 'IPS R': 716, 'dPPC L': 3621, 'dPPC R': 3410, 'IPS or SPL L': 4357, 'IPS or SPL R': 3901, 'parietal L': 7065, 'parietal R': 7159, 'S1 L':
          -9.0   -8.0   -7.0   -6.0   -5.0   -4.0   -3.0   -2.0   -1.0    0.0    1.0    2.0    3.0    4.0    5.0    6.0    7.0    8.0    9.0
V1 R2    0.053  0.060  0.063  0.060  0.057  0.059  0.069  0.083  0.093  0.092  0.081  0.066  0.059  0.063  0.073  0.079  0.076  0.064  0.051
motor r  0.010  0.008  0.007  0.007  0.005  0.008  0.013  0.021  0.029  0.037  0.044  0.047  0.045  0.039  0.031  0.023  0.016  0.011  0.006
best shift of the average: V1 -1 s, motor 2 s
by participant, V1: best shift within 2 s of zero in 17 of 38; the others: {'06': -6, '09': 3, '10': -3, '11': 9, '12': -5, '14': 9, '15': -9, '16': -5, '18': -3, '22': 5, '24': 7, '25': -3, '26': 7, '29': -9, '30':
motor contrast at zero shift: mean r 0.037, above zero in 24 of 38, t test p = 0.00767
## -
84 group maps; smoothness (FWHM, mm) 3.7 to 4.1; smallest significant cluster 75 to 98 voxels (S2 Table's smallest: about 89)
## claim:fig3a-reward-ventral-striatum
M1 Rw, positive clusters (voxels inside each region)
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gen && cat > fix.py <<'E'
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)>=1,(p,a); s=s.replace(a,b)
    open(p,'w').write(s)
sub('concl.py',[
("(666 voxels at (-12, 12, 2) and 494","(669 voxels at (-12, 12, 2) and 504"),
("(260 and 933 voxels in IPS or SPL), and none in the others","(267 and 914 voxels in IPS or SPL), and none in the others"),
("t(37) = 0.60, p = 0.55, positive in","t(37) = 0.67, p = 0.51, positive in"),
("(t(37) = 2.25, p = 0.031, uncorrected), which is gone","(t(37) = 2.36, p = 0.023, uncorrected), which is gone"),
("(279 and 439 voxels)","(276 and 392 voxels)"),
("At the paper's peak, t(37) = 0.27. The adopted","At the paper's peak, t(37) = 0.26. The adopted"),
("has seven negative clusters, the largest of 286 voxels","has six negative clusters, the largest of 289 voxels"),
("The interaction is 0.079 (p = 0.54) with single-trial estimates and -0.03 (p = 0.79)","The interaction is 0.08 (p = 0.53) with single-trial estimates and -0.03 (p = 0.81)"),
("between 0.039 and 0.052 in the four readings, with p from 0.68 to 0.75","between 0.034 and 0.054 in the four readings, with p from 0.67 to 0.79"),
("They do not show that it is as sensitive as the paper's.","They do not show that it is as sensitive as the paper's.\n\n**Variation between runs.** ANTs does not give bit-identical registrations on several threads, even with its seed fixed. Cluster sizes, p values and the\nnumber of small clusters change a little from run to run, so a later run may differ from the numbers quoted above in the last digits."),
])
sub('rec.py',[
("clusters of 666 voxels at (-12, 12, 2), p = 4.1e-10, and 494 at (12, 14, -2), p = 3.8e-08, with 47 and 26","clusters of 669 voxels at (-12, 12, 2), p = 3.8e-10, and 504 at (12, 14, -2), p = 2.9e-08, with 48 and 26"),
("both sides (25 and 6 voxels)","both sides (27 and 6 voxels)"),
("t(37) = 0.82, p = 0.41","t(37) = 0.82, p = 0.42"),
("t(37) = 0.60, p = 0.55","t(37) = 0.67, p = 0.51"),
("t(37) = 1.34 at (14, -66, 58) and 2.25 (p = 0.031, uncorrected) at (32, -44, 42); with both entered, 0.16 and 0.51","t(37) = 1.35 at (14, -66, 58) and 2.36 (p = 0.023, uncorrected) at (32, -44, 42); with both entered, 0.22 and 0.64"),
("(right 279 and 439 voxels, left 862 and 698)","(right 276 and 392 voxels, left 840 and 712)"),
("left parietal (797 voxels) and left somatosensory (505)","left parietal (771 voxels) and left somatosensory (515)"),
("t(37) = 0.27, p = 0.79","t(37) = 0.26, p = 0.80"),
("(388, 229 and 201 voxels)","(396, 211 and 208 voxels)"),
("seven negative clusters, the largest 286 voxels at (-50, -28, 54), p = 4.7e-05","six negative clusters, the largest 289 voxels at (-44, -32, 62), p = 4.3e-05"),
("a variant with 16 negative clusters","a variant with 14 negative clusters"),
("(118 and 209 voxels) and the striatum (51 and 97)","(116 and 193 voxels) and the striatum (53 and 98)"),
("Interaction 0.079 (s.e. 0.128, p = 0.54) in a,c and a,d, and -0.034 and -0.035 (p = 0.79 and 0.78)","Interaction 0.080 and 0.081 (s.e. 0.128 and 0.129, p = 0.53) in a,c and a,d, and -0.030 and -0.031 (p = 0.81)"),
("likelihood ratio at most 0.38. Parietal signal alone -0.04 to 0.05, p above 0.6.","likelihood ratio at most 0.40. Parietal signal alone -0.05 to 0.04, p 0.60 to 0.67."),
(',GLM],.079,True',',GLM],.080,True'),
("Interaction 0.052, 0.050, 0.042 and 0.039 in the four readings, p 0.68 to 0.75","Interaction 0.054, 0.052, 0.036 and 0.034 in the four readings, p 0.67 to 0.79"),
("-0.12 to 0.57","-0.11 to 0.59"),
("prewhitening is AR(1); the brain mask","the registration is not bit-identical between runs on several threads, so voxel counts vary slightly while the outcomes were the same in two passes; prewhitening is AR(1); the brain mask"),
])
E
../env/v/bin/python fix.py && for f in beh mod fm rec; do ../env/v/bin/python $f.py || break; done
cd  rm -rf entries/valdebenito-oyarzo-2024/__pycache__
$TMPDIR/env/v/bin/python - <<'E'
import nbformat
for n in('behavior','models','fmri'):
    a,b=(nbformat.read(f'{d}/valdebenito-oyarzo-2024/{n}.ipynb',as_version=4).cells for d in('entries','executed'))
    print(n,'code identical',[(c.source,c.metadata.get('tags')) for c in a if c.cell_type=='code']==[(c.source,c.metadata.get('tags')) for c in b if c.cell_type=='code'],'| markdown cells that differ',sum(x.source!=y.source for x,y in zip(a,b) if x.cell_type=='markdown'))
    print('  errors',sum(o.output_type=='error' for c in b if c.cell_type=='code' for o in c.outputs))
E
python tools/entry.py check entries/valdebenito-oyarzo-2024; python tools/entry.py handover entries/valdebenito-oyarzo-2024; ls executed/valdebenito-oyarzo-2024/handover; grep -c "Result:" executed/valdebenito-oyarzo-2024/handover/*.ipynb; git status --short claims attempts entries questions; grep -ln "—\|[Rr]ather " attempts/valdebenito-oyarzo-2024-01.yaml questions/valdebenito-oyarzo-2024.yaml entries/valdebenito-oyarzo-2024/*; grep -n "—\| rather " entries/valdebenito-oyarzo-2024/*.ipynb | cut -c1-200|head; date -u
```

```
Counter({'blocked': 28, 'reproduced': 14, 'not_reproduced': 14, 'partially_reproduced': 3})
behavior code identical True | markdown cells that differ 0
  errors 0
models code identical True | markdown cells that differ 0
  errors 0
fmri code identical True | markdown cells that differ 10
  errors 0
0 error(s)
wrote executed/valdebenito-oyarzo-2024/handover
behavior.ipynb
fmri.ipynb
models.ipynb
pdm.py
pdm_fmri.py
valdebenito-oyarzo-2024.yaml
executed/valdebenito-oyarzo-2024/handover/behavior.ipynb:0
executed/valdebenito-oyarzo-2024/handover/fmri.ipynb:0
executed/valdebenito-oyarzo-2024/handover/models.ipynb:0
 M claims/valdebenito-oyarzo-2024.yaml
?? attempts/valdebenito-oyarzo-2024-01.yaml
[... 3 more lines not kept]
```

**Agent**

Handover is written and the check passes. One last thing to fix: some notebook text uses bold beyond the "Result" openers, which you asked me to avoid.

**Agent calls Bash**

```bash
cd $TMPDIR/gen && sed -i -E 's/\*\*(Differences from the paper\.|The dataset\.|Variation between runs\.)\*\*/\1/g' concl.py && sed -i 's/\*\*One input is not in the dataset\.\*\*/One input is not in the dataset./' beh.py && for f in beh mod fm; do ../env/v/bin/python $f.py; done
cd  rm -rf entries/valdebenito-oyarzo-2024/__pycache__
$TMPDIR/env/v/bin/python - <<'E'
import nbformat,re
for n in('behavior','models','fmri'):
    a,b=(nbformat.read(f'{d}/valdebenito-oyarzo-2024/{n}.ipynb',as_version=4).cells for d in('entries','executed'))
    print(n,[c.source for c in a if c.cell_type=='code']==[c.source for c in b if c.cell_type=='code'],[m for c in a if c.cell_type=='markdown' for m in re.findall(r'\*\*[^*]+\*\*',c.source) if not m.startswith('**Result')])
E
python tools/entry.py check entries/valdebenito-oyarzo-2024; python tools/entry.py handover entries/valdebenito-oyarzo-2024; git status --short claims attempts entries questions; date -u
```

```
behavior True []
models True []
fmri True []
0 error(s)
wrote executed/valdebenito-oyarzo-2024/handover
 M claims/valdebenito-oyarzo-2024.yaml
?? attempts/valdebenito-oyarzo-2024-01.yaml
?? entries/valdebenito-oyarzo-2024/
?? questions/valdebenito-oyarzo-2024.yaml
Sat Jan  2 02:55:10 UTC 2027
```

**Agent**

# Reproduction attempt: valdebenito-oyarzo-2024

The attempt is recorded, `entry.py check` passes with 0 errors, and the handover package is written. Nothing is committed. **There was no single complete `entry.py all` run on the final files** (section 4).

Of the 59 claims (58 from the reader, plus one link claim I added), 14 are reproduced, 3 partially reproduced, 14 not reproduced and 28 blocked.

## 1. Outcomes

| Claim | Outcome | Key numbers (paper's value in brackets) |
|---|---|---|
| `osf-reward-link` (added) | reproduced | 38 of 38 participants match on all 40 trials |
| `fig2a-no-ambiguity-prefers-probability` | reproduced | rate 0.655 (0.65) |
| `fig2a-ambiguity-no-preference` | reproduced | rate 0.511 (0.51), p = 0.72 |
| `fig2a-ambiguity-lowers-probability-choice` | reproduced | coefficient -1.125 (-1.12) |
| `fig2b-ambiguity-degree` | reproduced | rho -0.249 (-0.25) |
| `logit-probability-and-reward-weights` | reproduced | mixed model 13.3 and 6.5 (12.8 and 6.2) |
| `fig2d-ambiguity-lowers-probability-weight` | reproduced | -16.0 (-15.5) |
| `fig2d-ambiguity-spares-reward-weight` | partially reproduced | mixed model p = 0.045 (0.06); Bayesian p = 0.199 |
| `fig2c-tau-i-model-fits-best` | reproduced | lead over the tau_b model only 3.4 in DIC |
| `fig2d-tau-i-above-one` | not reproduced | 1.21, p = 0.75; the deposited code's form gives 1.82, p = 0.001 (1.8, p = 0.001) |
| `fig2e-tau-i-predicts-shift` | reproduced | rho -0.745 (-0.76) |
| `fig2d-no-laterality-bias` | reproduced | p = 0.38 |
| `fig2d-no-reward-bias` | reproduced | p = 0.105 |
| `fig2d-prediction-error-lowers-tau-i` | not reproduced | no effect in any of four readings |
| `feedback-valency-no-effect-on-tau-i` | reproduced | p 0.79 to 0.91 |
| `tau-i-beats-discount-model` | not reproduced | the discount model fits better, by 21.9 in DIC |
| `figs2-tau-i-recovery` | partially reproduced, seed sensitive | 5 of 6 values recovered |
| `figs3-simulated-tau-i-consequences` | partially reproduced | 4 of 5 parts; no peak near 1 |
| `fig3a-reward-ventral-striatum` | reproduced | clusters on both sides, covering the paper's peaks |
| `mcc-bold-no-effect-on-shift` | reproduced | p 0.67 to 0.79 |
| The other 11 fMRI claims | not reproduced | two of them have the paper's effect in part or in some readings (below) |
| 22 stimulation and EEG claims | blocked, `data_missing` | choices not stored |
| 6 replication-sample claims | blocked, `dataset_missing` | OSF component is empty |

- **Objective uncertainty (`fig3a-objective-uncertainty-regions`):** two of the five regions are reached.
- **Reward prediction error (`no-reward-prediction-error-activity`):** the claimed absence holds in some readings but not in the adopted one.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Choices lost (major):** the EEG `response` column holds the reaction time in 23 of 24 participants, in both dataset versions.
- **Rewards missing (major):** no events file has them. I took them from the authors' R workspace on OSF, which covers the fMRI sample only.
- **Anatomical images unreadable (major):** all 104 return 404 in both versions.
- **Minor:**
  - The sub-40 scan ends eight decisions early.
  - Three EEG recordings are short of 240 trials.
  - Some event codes are undocumented.
  - Ages and voxel size differ from the paper.
- **Clock check:** events and scans agree in the group average, but I could not confirm this for each participant.

**Assumptions**
- FSL defaults, rewritten in Python, with registration straight to an EPI template.
- Decision models hold exactly the regressors in Eqs 20 and 21; feedback and decision regressors share one fit.
- The prediction error effect is added to tau_i, which is floored at zero.
- The discount model is the one in the paper's reference 28.
- Spheres at the paper's peaks replace regions where I found no cluster.

**Questions for the paper's authors**
- Were the published fits made with the deposited code, which differs from the Methods?
- What are the equations of the prediction error and discount models?
- What were the fMRI settings, the connectivity seed and the method for extracting trial signals?
- What is the correct PPI list for S2 Table?

**Question for a reader:** one, on `fig2d-tau-i-above-one`. The expected values come from the code's form, which the claims file treats as a variant. The participants' average tau_i is above 1 in both forms.

## 3. Protocol points

1. **Who sets `data:`** when an input comes from outside is unclear. I set `with_inputs` and a dependency on the link claim for the claims that use rewards, and left statements, expected values and criteria unchanged.
2. **Five seeds for Bayesian fits** are costly. The four extra seeds use one shorter chain each.
3. **Expected values from a variant:** the protocol doesn't say what to do. I applied the criterion as written and asked a reader.
4. **Criterion gap** in `prediction-error-mcc-both-conditions`: it doesn't cover both conditions lacking the cluster. I recorded not reproduced.
5. **No fallback region** is given when a claim's region depends on a map that came out empty. I used spheres at the paper's peaks.
6. **Unreadable files in a pinned snapshot** aren't covered. I did not look for other copies.
7. **"No files on disk"** conflicts with ANTs, which writes temporary transforms. I allowed those.
8. **Python version:** `lock` defaults to 3.13, but `antspyx` has no build for it. I pinned 3.12.
9. **Empty `elsewhere` archives:** the checker rejects `data_missing` there, so I used `dataset_missing`.
10. **Rerun cost:** any edit, even to text, forces a full rerun of about 90 minutes.
11. **Library seeds:** the seed rule doesn't say whether it covers seeds inside a library. ANTs uses a fixed seed of 1.

## 4. Runtime and failures

- **Runtime:** `behavior.ipynb` took 21 minutes, `models.ipynb` 35 and `fmri.ipynb` 30.
- **Interrupted run:** I left `entry.py all` on a one-hour command limit, which stopped it during `fmri.ipynb`. I ran that notebook alone with the same environment and command. No clean-run stamp exists, so the next `run` will execute everything.
- **Text edited after the run:** I then updated the imaging conclusions to the executed numbers and removed some bold text. All code cells are identical to the executed ones, but the executed copies hold the older text.
- **Imaging varies slightly between runs,** probably because ANTs runs on several threads. All 13 imaging outcomes were the same in two passes.
- **Finish time:** the last notebook ended at 02:52, past the 02:47 mark. Only the outstanding run, text updates and checks came after that mark.

## End of run

107 turns, 243 minutes, $11.66 at API prices, result: success.
