# yang-2025-differential · author · run 53246893092

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . entries claims paper attempts docs docs/archives
```

```
<persisted-output>
Output too large (96.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/bahxyq4it.txt

Preview (first 2KB):
Sat Jan  2 04:26:19 UTC 2027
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

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md; cat claims/yang-2025-differential.yaml
```

```
<persisted-output>
Output too large (83.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/b51r2mq7f.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/bahxyq4it.txt",
 "allow_large": true
}
```

```
1	Sat Jan  2 04:26:19 UTC 2027
2	# Protocol for an attempt
3	
4	Version: `pilot-21`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 3430 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/yang-2025-differential.yaml; ls -la . entries claims paper attempts docs docs/archives
```

```
<persisted-output>
Output too large (219.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/b7t1pvcsp.txt

Preview (first 2KB):
# Claims for Yang et al. (2025), "The Differential and Interactive Effects of Aging and Mental Fatigue
# on Alpha Oscillations: A Resting-State Electroencephalography Study", Brain Sci 15(6) 546,
# doi:10.3390/brainsci15060546, tested on OPENNEURO:ds005385.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
#
# Text read. The version of record, full text as served by PubMed Central (PMC12191227, JATS), in
# paper/10.3390-brainsci15060546.txt, with Methods, Tables 1 and 2 and the legends. No PDF was
# supplied; the publisher's open access PDF (mdpi.com/2076-3425/15/6/546) was fetched to read
# Figures 1 to 5 and the equations. The paper names no supplement and links no analysis code, so no
# detail below is settled by code.
#
# Data the paper used (Methods 2.1, 2.2; Figure 1a). Resting-state EEG of the Dortmund Vital Study,
# 608 adults aged 20 to 70, recorded before (pre) and after (post) a 2 h cognitive task battery, 3 min
# eyes closed (EC) then 3 min eyes open (EO) each time. 64 channels, reference FCz, 1000 Hz, online
# low-pass 250 Hz. Analysed are 198 younger adults (20 to 34 years, mean 27.12, SD 3.92, 66.67%
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/yang-2025-differential.yaml",
 "allow_large": true
}
```

```
1	# Claims for Yang et al. (2025), "The Differential and Interactive Effects of Aging and Mental Fatigue
2	# on Alpha Oscillations: A Resting-State Electroencephalography Study", Brain Sci 15(6) 546,
3	# doi:10.3390/brainsci15060546, tested on OPENNEURO:ds005385.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
6	#
7	# Text read. The version of record, full text as served by PubMed Central (PMC12191227, JATS), in
8	# paper/10.3390-brainsci15060546.txt, with Methods, Tables 1 and 2 and the legends. No PDF was
9	# supplied; the publisher's open access PDF (mdpi.com/2076-3425/15/6/546) was fetched to read
10	# Figures 1 to 5 and the equations. The paper names no supplement and links no analysis code, so no
11	# detail below is settled by code.
12	#
13	# Data the paper used (Methods 2.1, 2.2; Figure 1a). Resting-state EEG of the Dortmund Vital Study,
14	# 608 adults aged 20 to 70, recorded before (pre) and after (post) a 2 h cognitive task battery, 3 min
15	# eyes closed (EC) then 3 min eyes open (EO) each time. 64 channels, reference FCz, 1000 Hz, online
16	# low-pass 250 Hz. Analysed are 198 younger adults (20 to 34 years, mean 27.12, SD 3.92, 66.67%
17	# female) and 227 older adults (51 to 70 years, mean 59.52, SD 5.75, 58.15% female), after 11
18	# exclusions for artifacts or too little data. Variables are low-alpha (8 to 10 Hz) and high-alpha
19	# (10 to 13 Hz) power, aperiodic offset and exponent, wPLI between electrodes, and weighted global
20	# (Eglob) and local (Eloc) network efficiency. Every claim is on these data.
[... 950 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-brainsci15060546.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md docs/design.md | head -400; cat papers/datasets/yang-2025-differential.yaml; ls papers/author-notes questions | head -20; nproc; free -g; date -u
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
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml; sed -n 1,80p tools/entry.py; ls ~/.cache/uv 2>/dev/null | head -3; df -h . | tail -1
```

```
<persisted-output>
Output too large (42.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/blo2h4un4.txt

Preview (first 2KB):
total 156
drwxr-xr-x   2 runner runner  4096 Jan  2 04:17 .
drwxr-xr-x 805 runner runner 32768 Jan  2 04:17 ..
-rw-r--r--   1 runner runner  2144 Jan  2 04:17 README.md
-rw-r--r--   1 runner runner   907 Jan  2 04:17 entry.yaml
-rw-r--r--   1 runner runner 16218 Jan  2 04:17 omr.py
-rw-r--r--   1 runner runner 79403 Jan  2 04:17 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Jan  2 04:17 requirements.in
-rw-r--r--   1 runner runner  5989 Jan  2 04:17 requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/README.md; head -c 9000 attempts/fouke-2025-01.yaml; echo; echo ......; tail -c 5000 attempts/fouke-2025-01.yaml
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
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import json,urllib.request,collections
q='{ dataset(id:"ds005385"){ snapshots { tag created } } snapshot(datasetId: "ds005385", tag: "1.0.3") { description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r));json.dump(d,open("files.json","w"))
print(d['data']['dataset'],d['data']['snapshot']['description'])
f=d['data']['snapshot']['files'];print(len(f))
import re
c=collections.defaultdict(lambda:[0,0])
for x in f:
    k=re.sub(r'sub-\d+','sub',x['filename']);c[k][0]+=1;c[k][1]+=x['size']
for k,v in sorted(c.items()):print(k,v[0],round(v[1]/1e6/v[0],3))
print([x for x in f if 'sub-001' in x['filename']][:3])
E
python3 ls.py; which uv python3 R; python3 --version; date -u
```

**Agent calls Bash**

```bash
cd  grep -n "add_argument\|def \|MAX\|python" tools/entry.py | head -120; python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:12]+nb['cells'][-2:]:
    print('-----',c['cell_type'],c['metadata']);print(''.join(c['source'])[:3500])
E
```

```
{'snapshots': [{'tag': '1.0.0', 'created': '2024-07-31T06:37:07.000Z'}, {'tag': '1.0.1', 'created': '2024-07-31T07:00:09.000Z'}, {'tag': '1.0.2', 'created': '2024-07-31T07:27:04.000Z'}, {'tag': '1.0.3', 'created': '2025-05-05T12:05:14.000Z'}]} {'Name': 'Resting-state EEG data before and after cognitive activity across the adult lifespan and a 5-year follow-up', 'ReferencesAndLinks': ['Gajewski, P. D., Getzmann, S., Bröde, P., Burke, M., ...Cadenas, C., Capellino, S., Claus, M., Genç, E., Golka, K., Hengstler, J. G., ...Kleinsorge, T., Marchan, R., Nitsche, M. A., Reinders, J., van Thriel, C., Watzl, C., ...& Wascher, E. (2022). Impact of Biological and Lifestyle Factors on Cognitive ...Aging and Work Ability in the Dortmund Vital Study: Protocol of an Interdisciplinary, ...Cross-sectional, and Longitudinal Study. JMIR Research Protocols, 11(3), e32352. https://doi.org/10.2196/32352', 'Gau, R., Flandin, G., Janke, A. , Oostenveld, R., Madan, C., Niso Galán, G., Szczepanik, M., Mutsaerts, H., Beliy, N., Norgaard, M., Pernet, C., & Chrisophe, P. bids-matlab (Version 0.1.0) https://github.com/bids-standard/bids-matlab'], 'HowToAcknowledge': 'please cite:', 'DatasetDOI': 'doi:10.18112/openneuro.ds005385.v1.0.3'}
17543
.datalad/config 1 0.0
.gitattributes 1 0.0
CHANGES 1 0.0
README.md 1 0.008
dataset_description.json 1 0.002
participants.json 1 0.001
participants.tsv 1 0.019
sub/ses-1/eeg/sub_ses-1_task-EyesClosed_acq-post_channels.tsv 608 0.001
sub/ses-1/eeg/sub_ses-1_task-EyesClosed_acq-post_eeg.edf 608 24.619
sub/ses-1/eeg/sub_ses-1_task-EyesClosed_acq-post_eeg.json 608 0.001
sub/ses-1/eeg/sub_ses-1_task-EyesClosed_acq-post_events.json 608 0.0
sub/ses-1/eeg/sub_ses-1_task-EyesClosed_acq-post_events.tsv 608 0.0
sub/ses-1/eeg/sub_ses-1_task-EyesClosed_acq-pre_channels.tsv 608 0.001
sub/ses-1/eeg/sub_ses-1_task-EyesClosed_acq-pre_eeg.edf 608 24.402
sub/ses-1/eeg/sub_ses-1_task-EyesClosed_acq-pre_eeg.json 608 0.001
sub/ses-1/eeg/sub_ses-1_task-EyesClosed_acq-pre_events.jso
[... 39 more lines not kept]
```

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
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
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q v --python 3.13 2>&1; uv pip install -q --python v/bin/python numpy scipy pandas mne fsspec aiohttp requests matplotlib statsmodels specparam==1.1.1 fooof bctpy python-picard scikit-learn mne-icalabel onnxruntime threadpoolctl 2>&1 | tail -3; uv pip list --python v/bin/python 2>/dev/null | egrep -i "numpy|scipy|mne|fooof|specparam|bct|picard|onnx"
cat > meta.py <<'E'
import json,urllib.request,pandas as pd,io
d=json.load(open("files.json"));F={x['filename']:x for x in d['data']['snapshot']['files']}
g=lambda n:urllib.request.urlopen(F[n]['urls'][0]).read().decode()
for n in ['README.md','CHANGES','dataset_description.json','participants.json']:print('=====',n);print(g(n))
p=pd.read_csv(io.StringIO(g('participants.tsv')),sep='\t');print(p.head(),p.describe(include='all'))
for n in [k for k in F if k.startswith('sub-010/ses-1') and 'EyesClosed' in k and not k.endswith('edf')]+['sub-001/sub-001_sessions.tsv','sub-001/sub-001_sessions.json']:print('=====',n,F[n]['urls'][0]);print(g(n)[:1800])
E
v/bin/python meta.py
```

```
Exit code 1
error: No solution found when resolving dependencies
  cause: Because there is no version of specparam==1.1.1 and you require specparam==1.1.1, we can conclude that your requirements are unsatisfiable.
Traceback (most recent call last):
  File "/tmp/claude-1001/w/meta.py", line 1, in <module>
    import json,urllib.request,pandas as pd,io
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q --python v/bin/python numpy scipy pandas mne fsspec aiohttp requests matplotlib statsmodels fooof bctpy python-picard scikit-learn mne-icalabel onnxruntime threadpoolctl 2>&1 | tail -3; uv pip list --python v/bin/python 2>/dev/null | egrep -i "numpy|scipy|mne|fooof|specparam|bct|picard|onnx"
v/bin/python meta.py
```

```
bctpy              0.6.1
fooof              1.1.1
mne                1.13.2
mne-icalabel       0.10.0
numpy              2.6.0
onnxruntime        1.32.0
python-picard      0.8.3
scipy              1.18.1
===== README.md
# README

## Details related to access to the data

- [x] Data user agreement

Dataset publicly available under the Creative Commons CC0 license after a grace period of 36 months.

- [x] Contact person

Edmund Wascher, IfADo, [removed: an e-mail address], ORCID: 0000-0003-3616-9767
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ev.py <<'E'
import json,urllib.request,pandas as pd,io,collections
from concurrent.futures import ThreadPoolExecutor
d=json.load(open("files.json"));F={x['filename']:x for x in d['data']['snapshot']['files']}
g=lambda n:urllib.request.urlopen(F[n]['urls'][0]).read().decode()
p=pd.read_csv(io.StringIO(g('participants.tsv')),sep='\t');p.to_pickle('p.pkl')
p['grp']=pd.cut(p.age,[0,34,50,100],labels=['Y','M','O'])
print(p.grp.value_counts());print(p.groupby('grp').age.agg(['mean','std','min','max']));print(p.groupby('grp').sex.apply(lambda s:(s=='F').mean()))
for lo,hi in [(50,70)]: q=p[p.age.between(lo,hi)];print(lo,hi,len(q),q.age.mean(),q.age.std())
print(p.session1.value_counts(),(p.late_ses1>0).groupby(p.grp).sum())
names=[f'{s}/ses-1/eeg/{s}_ses-1_task-EyesClosed_acq-{a}_{k}' for s in p.participant_id for a in('pre','post') for k in('events.tsv','eeg.json','channels.tsv')]
with ThreadPoolExecutor(32) as ex: T=dict(zip(names,ex.map(g,names)))
json.dump(T,open('side.json','w'))
ev=[t for n,t in T.items() if n.endswith('events.tsv')]
print(collections.Counter(ev).most_common(25));print(len(set(ev)))
js=[(n,json.loads(t)) for n,t in T.items() if n.endswith('eeg.json')]
for k in js[0][1]: 
    c=collections.Counter(str(j.get(k)) for _,j in js)
    if len(c)>1:print(k,c.most_common(12),c.most_common()[-8:])
print(len(set(t for n,t in T.items() if n.endswith('channels.tsv'))))
ids=collections.defaultdict(list)
for n,x in F.items():
    if n.endswith('.edf'):ids[x['id']].append(n)
print([v for v in ids.values() if len(v)>1][:20],sum(len(v)>1 for v in ids.values()))
E
v/bin/python ev.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > look.py <<'E'
import json,urllib.request,numpy as np,time
d=json.load(open("files.json"));F={x['filename']:x for x in d['data']['snapshot']['files']}
def edf(n):
    b=urllib.request.urlopen(F[n]['urls'][0]).read()
    ns=int(b[252:256]);nr=int(b[236:244]);dur=float(b[244:252]);hb=int(b[184:192])
    h=b[256:256+256*ns];o=0;R={}
    for k,w in [('label',16),('trans',80),('dim',8),('pmin',8),('pmax',8),('dmin',8),('dmax',8),('pre',80),('ns',8),('res',32)]:
        R[k]=[h[o+i*w:o+(i+1)*w].decode('latin1').strip() for i in range(ns)];o+=w*ns
    return b[:256],ns,nr,dur,hb,R,b
if __name__=="__main__":
  for s in ['sub-001','sub-004','sub-010','sub-300','sub-500']:
    for a in ['pre','post']:
      t=time.time();h,ns,nr,dur,hb,R,b=edf(f'{s}/ses-1/eeg/{s}_ses-1_task-EyesClosed_acq-{a}_eeg.edf')
      print(s,a,len(b),round(time.time()-t,2),h[:256].decode('latin1').split(),ns,nr,dur,set(R['dim']),set(R['ns']),R['pmin'][:3],R['pmax'][:3],R['dmin'][:3],set(R['pre']),R['label'][-2:])
      x=np.frombuffer(b[hb:],'<i2').reshape(nr,-1)
      n=int(R['ns'][0]);m=64
      y=x[:,:n*m].reshape(nr,m,n).transpose(1,0,2).reshape(m,-1).astype(float)
      pm,px,dm,dx=[np.array(R[k][:m],float) for k in('pmin','pmax','dmin','dmax')]
      y=(y-dm[:,None])*((px-pm)/(dx-dm))[:,None]+pm[:,None]
      print('  std',np.percentile(y.std(1),[0,25,50,75,100]).round(1),'absmax',np.abs(y).max().round(1),'mean',np.percentile(y.mean(1),[0,50,100]).round(1), 'diffstd',np.median(np.diff(y).std(1)).round(2),'tailzero',(np.abs(y).sum(0)==0).sum())
E
v/bin/python look.py; date -u
```

```
<persisted-output>
Output too large (84.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/b00eun1mn.txt

Preview (first 2KB):
grp
O    230
Y    203
M    175
Name: count, dtype: int64
          mean       std  min  max
grp                               
Y    27.152709  3.916370   20   34
M    43.434286  5.025792   35   50
O    59.478261  5.746991   51   70
grp
Y    0.660099
M    0.622857
O    0.578261
Name: sex, dtype: float64
50 70 249 58.75502008032129 6.07083729175657
[... 11 more lines not kept]
```

```
sub-001 pre 23936896 0.38 ['0', 'X', 'X', '13-May-1951', 'Anonymous', 'Startdate', '22-May-2024', '22.05.2410.23.4816896', '184', '1', '65'] 65 184 1.0 {'uV'} {'1000'} ['-3147.5', '-3147.5', '-3147.5'] ['3147.5', '3147.5', '3147.5'] ['-32768', '-32768', '-32768'] {'LP:   NaN Hz; HP:   NaN Hz; Notch: NaN'} ['PO8', 'Status']
  std [ 46.   61.4  84.3 129.2 915.4] absmax 3147.5 mean [-1609.5   111.4  1625.3] diffstd 7.99 tailzero 0
sub-001 post 25106896 0.42 ['0', 'X', 'X', '13-May-1951', 'Anonymous', 'Startdate', '22-May-2024', '22.05.2410.23.5416896', '193', '1', '65'] 65 193 1.0 {'uV'} {'1000'} ['-10658.5', '-10658.5', '-10658.5'] ['10658.5', '10658.5', '10658.5'] ['-32768', '-32768', '-32768'] {'LP:   NaN Hz; HP:   NaN Hz; Notch: NaN'} ['PO8', 'Status']
  std [ 527.5  811.4  876.8  956.9 1485.3] absmax 10658.5 mean [-3218.5  1701.9 10170.7] diffstd 28.92 tailzero 0
sub-004 pre 23936896 0.32 ['0', 'X', 'X', '13-May-1951', 'Anonymous', 'Startdate', '22-May-2024', '22.05.2410.24.5716896', '184', '1', '65'] 65 184 1.0 {'uV'} {'1000'} ['-4110', '-4110', '-4110'] ['4110', '4110', '4110'] ['-32768', '-32768', '-32768'] {'LP:   NaN Hz; HP:   NaN Hz; Notch: NaN'} ['PO8', 'Status']
  std [ 203.1  256.   284.5  329.5 1069.9] absmax 4110.0 mean [-2269.4  -151.9  1482.1] diffstd 9.75 tailzero 0
sub-004 post 24066896 0.36 ['0', 'X', 'X', '13-May-1951', 'Anonymous', 'Startdate', '22-May-2024', '22.05.2410.25.0116896', '185', '1', '65'] 65 185 1.0 {'uV'} {'1000'} ['-8246.5', '-8246.5', '-8246.5'] ['8246.5', '8246.5', '8246.5'] ['-32768', '-32768', '-32768'] {'LP:   NaN Hz; HP:   NaN Hz; Notch: NaN'} ['PO8', 'Status']
  std [236.  359.9 396.7 439.8 845.4] absmax 8246.5 mean [-3230.5   483.7  6616.7] diffstd 20.68 tailzero 0
sub-010 pre 24066896 0.35 ['0', 'X', 'X', '13-May-1951', 'Anonymous', 'Startdate', '22-May-2024', '22.05.2410.29.2716896', '185', '1', '65'] 65 185 1.0 {'uV'} {'1000'} ['-3384', '-3384', '-3384'] ['3384', '3384', '3384'] ['-32768', '-32768', '-32768'] {'LP:   NaN
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > scale.py <<'E'
import numpy as np,json,collections
from look import *
import pickle
p=pickle.load(open('p.pkl','rb'))
def dig(n):
    h,ns,nr,dur,hb,R,b=edf(n)
    x=np.frombuffer(b[hb:],'<i2').reshape(nr,-1);N=int(R['ns'][0]);m=ns-1
    return x[:,:N*m].reshape(nr,m,N).transpose(1,0,2).reshape(m,-1),R,nr
def step(d):
    # comb spacing of digital values: peak of |E exp(2 pi i f v)| over f
    v=d.astype(float); f=np.linspace(0.005,0.5,40000)
    v=v[:20000]
    c=np.abs(np.array([np.exp(2j*np.pi*ff*v[:4000]).mean() for ff in f]))
    return f,c
for s in ['sub-001','sub-004','sub-010','sub-300']:
  for a in ['pre','post']:
    for t in ['EyesClosed']:
      d,R,nr=dig(f'{s}/ses-1/eeg/{s}_ses-1_task-{t}_acq-{a}_eeg.edf')
      out=[]
      for ch in (4,30):
        f,c=step(d[ch]);i=c.argmax();out.append((round(1/f[i],3),round(c[i],2)))
      pm=float(R['pmax'][0]);print(s,a,'LSB uV',round(pm/32768,4),'expected step for 0.5uV',round(.5/(pm/32767.5),3),'found',out,'dig range',d.min(),d.max(),'clip',(np.abs(d)>=32767).sum(), len(set(R['pmax'])), 'chan absmax', np.sort(np.abs(d.astype(int)).max(1))[-5:])
E
v/bin/python scale.py
```

```
sub-001 pre LSB uV 0.0961 expected step for 0.5uV 5.205 found [(np.float64(5.205), np.float64(0.94)), (np.float64(5.206), np.float64(0.94))] dig range -32768 32767 clip 1 1 chan absmax [32768 32768 32768 32768 32768]
sub-001 post LSB uV 0.3253 expected step for 0.5uV 1.537 found [(np.float64(200.0), np.float64(0.76)), (np.float64(2.863), np.float64(0.44))] dig range -32768 32767 clip 1 1 chan absmax [32768 32768 32768 32768 32768]
sub-004 pre LSB uV 0.1254 expected step for 0.5uV 3.986 found [(np.float64(3.984), np.float64(0.91)), (np.float64(3.987), np.float64(0.9))] dig range -32768 16192 clip 0 1 chan absmax [32768 32768 32768 32768 32768]
sub-004 post LSB uV 0.2517 expected step for 0.5uV 1.987 found [(np.float64(2.013), np.float64(0.64)), (np.float64(2.013), np.float64(0.64))] dig range -32768 32767 clip 1 1 chan absmax [32768 32768 32768 32768 32768]
sub-010 pre LSB uV 0.1033 expected step for 0.5uV 4.842 found [(np.float64(4.841), np.float64(0.93)), (np.float64(4.842), np.float64(0.93))] dig range -32768 9489 clip 0 1 chan absmax [32768 32768 32768 32768 32768]
sub-010 post LSB uV 0.2699 expected step for 0.5uV 1.852 found [(np.float64(200.0), np.float64(0.6)), (np.float64(2.173), np.float64(0.59))] dig range -32768 8479 clip 0 1 chan absmax [32768 32768 32768 32768 32768]
sub-300 pre LSB uV 0.0795 expected step for 0.5uV 6.292 found [(np.float64(6.292), np.float64(0.96)), (np.float64(6.292), np.float64(0.96))] dig range -32768 32767 clip 1 1 chan absmax [32768 32768 32768 32768 32768]
sub-300 post LSB uV 0.2155 expected step for 0.5uV 2.32 found [(np.float64(2.32), np.float64(0.73)), (np.float64(2.32), np.float64(0.72))] dig range -32768 18896 clip 0 1 chan absmax [32768 32768 32768 32768 32768]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ev2.py <<'E'
import json,collections,pandas as pd,numpy as np,io,pickle
T=json.load(open('side.json'));p=pickle.load(open('p.pkl','rb')).set_index('participant_id')
rows=[]
for n,t in T.items():
    if not n.endswith('events.tsv'):continue
    e=pd.read_csv(io.StringIO(t),sep='\t');s=n[:7];j=json.loads(T[n.replace('events.tsv','eeg.json')])
    rows.append(dict(s=s,a='pre' if 'acq-pre' in n else 'post',age=p.age[s],n=len(e),bd=(e.type=='boundary').sum(),last=e.onset.max(),dur=j['RecordingDuration'],types=';'.join(map(str,e.type.unique()[:6])),late=p.late_ses1[s],ch=j['EEGChannelCount'],sf=j['SamplingFrequency']))
r=pd.DataFrame(rows);r.to_pickle('ev.pkl');pd.set_option('display.width',250)
print(r.dur.describe(),np.sort(r.dur.values)[:12],np.sort(r.dur.values)[-12:])
print(r.ch.value_counts(),r.sf.value_counts());print(r.bd.value_counts())
print(r[r.n>1].to_string()[:6000])
print(r[(r.bd>1)|(r.dur<170)|(r.dur>215)].to_string())
g=r[(r.age<=34)|(r.age>50)];print(g[g.late>0].drop_duplicates('s')[['s','age','late','n']].to_string())
E
v/bin/python ev2.py
```

```
count    1216.000000
mean      187.930921
std        12.583424
min        60.000000
25%       183.000000
50%       184.000000
75%       188.000000
max       293.000000
Name: dur, dtype: float64 [ 60 179 180 181 181 181 181 181 181 181 181 181] [247 248 248 252 253 255 274 277 281 284 289 293]
ch
64    1216
Name: count, dtype: int64 sf
1000    1216
Name: count, dtype: int64
bd
1     1198
2       13
3        2
8        1
5        1
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > pp.py <<'E'
import os
for k in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import numpy as np,time,json,warnings,mne,sys
from scipy import signal
from look import edf
warnings.filterwarnings('ignore');mne.set_log_level('ERROR')
FS=250
def load(s,a):
    h,ns,nr,dur,hb,R,b=edf(f'{s}/ses-1/eeg/{s}_ses-1_task-EyesClosed_acq-{a}_eeg.edf')
    N=int(R['ns'][0]);x=np.frombuffer(b[hb:],'<i2').reshape(nr,-1)[:,:64*N].reshape(nr,64,N).transpose(1,0,2).reshape(64,-1)
    return x.astype(np.float32)*(float(R['pmax'][0])/32767.5),R['label'][:64]
BP=signal.firwin(1651,[0.25,45.25],pass_zero=False,fs=FS);NO=signal.firwin(413,[49,51],pass_zero=True,fs=FS)
def prep(x):
    x=x-x.mean(1,keepdims=True)
    x=signal.resample_poly(x,1,4,axis=1,padtype='line')
    p=825;y=np.pad(x,((0,0),(p,p)),mode='edge');y=signal.oaconvolve(y,BP[None],mode='same',axes=1)[:,p:-p]
    p=206;y=np.pad(y,((0,0),(p,p)),mode='edge');return signal.oaconvolve(y,NO[None],mode='same',axes=1)[:,p:-p]
def ica_lab(x,labels,step=2,tol=1e-3,mi=150):
    from picard import picard
    t=time.time();m=x.mean(1,keepdims=True);z=(x-m).astype(float);C=z@z.T/z.shape[1];w,V=np.linalg.eigh(C);K=(V/np.sqrt(w)).T
    q=K@z[:,::step]
    _,W,_,n=picard(q,whiten=False,extended=True,ortho=True,tol=tol,max_iter=mi,return_n_iter=True,centering=False,random_state=0)
    U=W@K;A=np.linalg.inv(U);t1=time.time()-t
    from mne_icalabel.iclabel.network import run_iclabel
    from mne_icalabel.iclabel import get_iclabel_features
    info=mne.create_info(labels,FS,'eeg');raw=mne.io.RawArray(z*1e-6,info);raw.set_montage('standard_1020')
    return U,A,z,n,t1,raw
if __name__=='__main__':
    for s in ['sub-001','sub-004']:
        t=time.time();x,l=load(s,'post');t0=time.time();y=prep(x);t1=time.time()
        r=y-y.mean(0);print(s,t0-t,t1-t0,y.shape,'sd',np.percentile(r.std(1),[0,50,90,100]).round(1),'frac any>100',(np.abs(r)>100).any(0).mean())
        for st,tol in((1,1e-3),(3,1e-3),(3,1e-2)):
            U,A,z,n,ti,raw=ica_lab(y,l,st,tol);print('  ica',st,tol,n,round(ti,2))
E
v/bin/python pp.py; v/bin/python - <<'E'
import mne_icalabel.iclabel as i,inspect,os
d=os.path.dirname(i.__file__);print(os.listdir(d),os.listdir(d+'/network'))
print(open(d+'/features.py').read()[:9000])
E
```

```
sub-001 0.3491668701171875 0.16092944145202637 (64, 48250) sd [  6.9  41.5 114.5 251.2] frac any>100 0.016
  ica 1 0.001 34 1.19
  ica 3 0.001 45 0.4
  ica 3 0.01 0 0.02
sub-004 0.3948547840118408 0.1431896686553955 (64, 46250) sd [  5.2  27.5  67.2 152. ] frac any>100 0.014140540540540541
  ica 1 0.001 33 1.06
  ica 3 0.001 29 0.27
  ica 3 0.01 22 0.22
['__init__.py', '_config.py', '__pycache__', 'features.py', '_utils.py', 'network', 'label_components.py'] ['torch.py', '__init__.py', '__pycache__', 'assets', 'onnx.py', 'utils.py']
from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
from mne import BaseEpochs
from mne.io import BaseRaw
from mne.utils import check_version, warn
from scipy.signal import resample_poly

if check_version("mne", "1.6"):
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/yang-2025-differential; cat > entries/yang-2025-differential/alpha_fatigue.py <<'E'
"""Loading and measures for Yang et al. (2025) on OPENNEURO:ds005385, snapshot 1.0.3.

Where each parameter comes from is said beside it. "M1" to "M8" are the shared methods of
claims/yang-2025-differential.yaml, which cite the paper's Methods 2.2 to 2.6. "ASSUMED" marks a
choice the paper leaves open; "standard" marks a choice that cannot change a result.

Nothing is written to disk. Each EDF file is read into memory from its versioned address, reduced
to per-channel spectral measures, wPLI matrices and network efficiencies, and dropped.
"""
import os

# One linear-algebra thread per process; the recordings are processed in parallel.
for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import io
import json
import time
import urllib.request
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numba
import numpy as np
import pandas as pd
from scipy import optimize, signal, special, stats

DATASET, TAG = "ds005385", "1.0.3"
PAPER_KEY = "yang-2025-differential"

# ---------------------------------------------------------------- files


def _get(url, data=None, tries=5):
    for k in range(tries):
        try:
            request = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"} if data else {})
            with urllib.request.urlopen(request, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def list_files():
    """{filename: {size, id, url}} of the pinned snapshot, from OpenNeuro's GraphQL API."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, TAG))
    d = json.loads(_get("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode()))
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in d["data"]["snapshot"]["files"]}


def name_of(sub, acq, kind, ses=1, task="EyesClosed"):
    return f"{sub}/ses-{ses}/eeg/{sub}_ses-{ses}_task-{task}_acq-{acq}_{kind}"


def read_text(files, names, threads=24):
    with ThreadPoolExecutor(threads) as ex:
        return dict(zip(names, (b.decode() for b in ex.map(lambda n: _get(files[n]["url"]), names))))


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["url"])), sep="\t")


def read_edf(url):
    """All EEG channels of an EDF file as int16 (channels, samples), with the header fields used."""
    b = _get(url)
    n_signals, n_records, header_bytes = int(b[252:256]), int(b[236:244]), int(b[184:192])
    h, o, field = b[256:256 + 256 * n_signals], 0, {}
    for key, w in (("label", 16), ("transducer", 80), ("unit", 8), ("pmin", 8), ("pmax", 8),
                   ("dmin", 8), ("dmax", 8), ("prefilter", 80), ("n", 8), ("reserved", 32)):
        field[key] = [h[o + i * w:o + (i + 1) * w].decode("latin1").strip() for i in range(n_signals)]
        o += w * n_signals
    eeg = [i for i, lab in enumerate(field["label"]) if lab != "Status"]
    n = int(field["n"][0])
    assert eeg == list(range(len(eeg))) and all(int(field["n"][i]) == n for i in eeg)
    x = np.frombuffer(b[header_bytes:], "<i2").reshape(n_records, -1)[:, :len(eeg) * n]
    x = x.reshape(n_records, len(eeg), n).transpose(1, 0, 2).reshape(len(eeg), -1)
    lsb = (float(field["pmax"][0]) - float(field["pmin"][0])) / (float(field["dmax"][0]) - float(field["dmin"][0]))
    return {"x": x, "labels": [field["label"][i] for i in eeg], "units": sorted({field["unit"][i] for i in eeg}),
            "uv_per_bit": lsb, "pmax": float(field["pmax"][0]),
            "one_scale": len({(field["pmin"][i], field["pmax"][i]) for i in eeg}) == 1,
            "fs": n / float(b[244:252]), "seconds": n_records * float(b[244:252])}


def lattice(edf, step_uv=0.5):
    """Mean resultant length of the samples on a grid of `step_uv` under the header's scale: 1 when the
    header's scale puts every sample on the amplifier's 0.5 uV grid, near 0 when the scale is wrong."""
    x = edf["x"][::8, 1000:9000].astype(float)
    return float(np.median(np.abs(np.exp(2j * np.pi * x * edf["uv_per_bit"] / step_uv).mean(1))))


# ---------------------------------------------------------------- regions (M4)
REGIONS = {
    "frontal": "Fp1 Fpz Fp2 AF7 AF3 AFz AF4 AF8 F7 F5 F3 F1 Fz F2 F4 F6 F8".split(),
    "middle": ("FT7 FC5 FC3 FC1 FCz FC2 FC4 FC6 FT8 T7 C5 C3 C1 Cz C2 C4 C6 T8 TP7 CP5 CP3 CP1 CPz CP2 CP4 "
               "CP6 TP8").split(),
    "occipital": "P9 P7 P5 P3 P1 Pz P2 P4 P6 P8 P10 PO7 PO3 POz PO4 PO8 O1 Oz O2 Iz".split(),
}
# Electrodes of the files that Figure 1a does not show, placed by their row, for a variant.
EXTRA = {"frontal": [], "middle": "FT9 FT10 TP9 TP10".split(), "occipital": "PO9 PO10".split()}
BANDS = {"low": (8, 10), "high": (10, 13)}  # Introduction; M3, M7

# ---------------------------------------------------------------- preprocessing (M2)
FS = 250                 # Methods 2.2 (1)
WIN = 6 * FS             # Methods 2.3, 6 s Hamming window, 50% overlap
LIMIT = 100.0            # uV, Methods 2.2 (6)
# Methods 2.2 (2): 0.5 to 45 Hz and a 50 Hz notch. The filter type is not given; zero-phase windowed-sinc
# FIR filters with EEGLAB's default widths are used (standard). Passband edges 0.5 and 45 Hz.
_BAND = signal.firwin(1651, [0.25, 45.25], pass_zero=False, fs=FS)
_NOTCH = signal.firwin(413, [49, 51], pass_zero=True, fs=FS)
# Methods 2.3/2.4: alpha sub-bands for wPLI. Zero-phase FIR, 1 Hz transitions, -6 dB at the band edges
# (standard; M7 leaves the filter open).
_ALPHA = {b: signal.firwin(825, lim, pass_zero=False, fs=FS) for b, lim in BANDS.items()}

# ASSUMED. Automatic stand-ins for the steps done by eye (Methods 2.2 (3) and (4)):
GROSS_UV = 500.0         # a 1 s window in which a tenth of the channels pass this is left out before ICA
GROSS_SHARE = 0.10
ICLABEL_P = 0.90         # components ICLabel calls eye or muscle at 0.9 or more, EEGLAB's own default, go
MIN_CLEAN_S = 60.0       # a participant needs this much clean data in both recordings


def _fir(x, taps):
    p = len(taps) // 2
    y = np.pad(x, ((0, 0), (p, p)), mode="edge")
    return signal.oaconvolve(y, taps[None].astype(x.dtype), mode="same", axes=1)[:, p:x.shape[1] + p]


def filtered(edf, cuts_ms=()):
    """uV at 250 Hz, band-passed and notch-filtered; each stretch between recording breaks on its own.
    Returns the data and the sample numbers (at 250 Hz) where a new stretch starts."""
    x = edf["x"].astype(np.float32) * np.float32(edf["uv_per_bit"])
    edges = [0] + [int(c) for c in sorted(cuts_ms) if 1000 < c < x.shape[1] - 1000] + [x.shape[1]]
    out, starts, at = [], [], 0
    for a, b in zip(edges[:-1], edges[1:]):
        if b - a < 1000:
            continue
        piece = x[:, a:b] - x[:, a:b].mean(1, keepdims=True)
        piece = signal.resample_poly(piece, 1, 4, axis=1, padtype="line")
        piece = _fir(_fir(piece, _BAND), _NOTCH)
        starts.append(at)
        at += piece.shape[1]
        out.append(piece)
    return np.concatenate(out, 1), starts


def gross_mask(x):
    """False for the samples of 1 s windows with gross artifacts on many channels (ASSUMED, above)."""
    y = np.abs(x - np.median(x, 0))
    n = x.shape[1] // FS
    bad = (y[:, :n * FS].reshape(len(x), n, FS).max(2) > GROSS_UV).mean(0) >= GROSS_SHARE
    keep = np.ones(x.shape[1], bool)
    keep[:n * FS] = np.repeat(~bad, FS)
    return keep


def remove_components(x, labels, keep, seed):
    """Extended-infomax ICA (Picard's solver) and ICLabel; eye and muscle components removed.
    x is referenced to FCz, as recorded. Returns the cleaned data, and counts."""
    import mne
    from mne.preprocessing import ICA
    from mne_icalabel.iclabel import iclabel_label_components
    mne.set_log_level("ERROR")
    raw = mne.io.RawArray(x[:, keep] * 1e-6, mne.create_info(labels, FS, "eeg"))
    raw.set_montage("standard_1005")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ica = ICA(n_components=None, method="picard", fit_params=dict(ortho=False, extended=True),
                  max_iter=500, random_state=seed)
        ica.fit(raw)
        prob = iclabel_label_components(raw, ica, inplace=False)
    # ICLabel's classes: brain, muscle, eye, heart, line noise, channel noise, other
    out = np.flatnonzero((prob[:, 1] >= ICLABEL_P) | (prob[:, 2] >= ICLABEL_P))
    full = mne.io.RawArray(x * 1e-6, raw.info)
    ica.exclude = list(out)
    clean = ica.apply(full).get_data() * 1e6
    return clean.astype(np.float32), {"n_ica": int(ica.n_components_), "ica_iter": int(ica.n_iter_),
                                      "n_muscle": int((prob[:, 1] >= ICLABEL_P).sum()),
                                      "n_eye": int((prob[:, 2] >= ICLABEL_P).sum())}


def average_reference(x):
    """FCz, the recording reference, restored as a zero channel, then the average of all 65 removed."""
    y = np.vstack([x, np.zeros((1, x.shape[1]), x.dtype)])
    return y - y.mean(0)


# ---------------------------------------------------------------- spectra (M3)
FOOOF = dict(peak_width_limits=(1, 8), max_n_peaks=6, peak_threshold=2, min_peak_height=0.1,
             aperiodic_mode="fixed", verbose=False)


def spectral(x, windows):
    """Per-channel measures from the mean of Hamming-window spectra starting at `windows`.
    Keys: offset, exponent, r2, and for each band the three readings of 1/f-corrected power (M3):
    ratio (a), peaks (b), log (c). Also the mean raw and corrected spectra."""
    from fooof import FOOOF as Model
    w = np.hamming(WIN).astype(np.float32)
    psd = np.zeros((len(x), WIN // 2 + 1))
    for s in windows:
        seg = x[:, s:s + WIN]
        seg = (seg - seg.mean(1, keepdims=True)) * w       # constant detrend, as scipy's welch
        psd += np.abs(np.fft.rfft(seg, axis=1)) ** 2
    psd *= 2 / (len(windows) * FS * (w.astype(float) ** 2).sum())
    f = np.fft.rfftfreq(WIN, 1 / FS)
    use = (f >= 1) & (f <= 30)
    nc = len(x)
    out = {k: np.full(nc, np.nan) for k in ("offset", "exponent", "r2")}
    for b in BANDS:
        for r in ("ratio", "peaks", "log"):
            out[f"{b}_{r}"] = np.full(nc, np.nan)
    corrected = np.full((nc, use.sum()), np.nan)
    fm = Model(**FOOOF)
    for c in range(nc):
        try:
            fm.fit(f[use], psd[c, use], [1, 30])
        except Exception:
            continue
        if not fm.has_model:
            continue
        out["offset"][c], out["exponent"][c] = fm.aperiodic_params_
        out["r2"][c] = fm.r_squared_
        flat = fm.power_spectrum - fm._ap_fit
        corrected[c] = flat
        for b, (lo, hi) in BANDS.items():
            i = (fm.freqs >= lo) & (fm.freqs <= hi)
            out[f"{b}_ratio"][c] = (10 ** flat[i]).mean()
            out[f"{b}_peaks"][c] = (10 ** fm._peak_fit[i]).mean()
            out[f"{b}_log"][c] = flat[i].mean()
    return out, np.log10(psd[:, use]).astype(np.float32), corrected.astype(np.float32)


# ---------------------------------------------------------------- wPLI (M7)
@numba.njit(fastmath=True, cache=False)
def _wpli_sum(re, im, starts, stops):
    """Mean over segments of |sum imag(Z)| / sum |imag(Z)| for every channel pair."""
    nc = re.shape[0]
    out = np.zeros((nc, nc))
    ns = len(starts)
    for i in range(nc):
        for j in range(i + 1, nc):
            total = 0.0
            for s in range(ns):
                num = np.float32(0.0)
                den = np.float32(0.0)
                for t in range(starts[s], stops[s]):
                    z = im[i, t] * re[j, t] - re[i, t] * im[j, t]
                    num += z
                    den += abs(z)
                if den > 0:
                    total += abs(num) / den
            out[i, j] = out[j, i] = total / ns
    return out


def analytic(x, band):
    y = _fir(x, _ALPHA[band])
    n = y.shape[1]
    a = signal.hilbert(y, N=signal.fft.next_fast_len(n) if hasattr(signal, "fft") else None, axis=1)[:, :n]
    return a.real.astype(np.float32), a.imag.astype(np.float32)


# ---------------------------------------------------------------- network efficiency (M8)
THRESHOLDS = np.round(np.arange(0.20, 0.4501, 0.01), 2)   # Methods 2.5


@numba.njit(fastmath=False, cache=False)
def _inverse_distance(length):
    d = length.copy()
    n = len(d)
    for k in range(n):
        for i in range(n):
            dik = d[i, k]
            if dik == np.inf:
                continue
            for j in range(n):
                v = dik + d[k, j]
                if v < d[i, j]:
                    d[i, j] = v
    e = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j and d[i, j] < np.inf:
                e[i, j] = 1.0 / d[i, j]
    return e


@numba.njit(cache=False)
def _efficiencies(w):
    """Of one thresholded symmetric weighted matrix: global efficiency (Equation 7, lengths 1/weight);
    local efficiency (a) as Equation 8, the plain mean of the neighbourhood's inverse distances, and (b)
    the toolbox's efficiency_wei(W, 2), which weights them by the cube roots of the node's own weights;
    (b1) its older option 1."""
    n = len(w)
    length = np.full((n, n), np.inf)
    for i in range(n):
        for j in range(n):
            if w[i, j] > 0 and i != j:
                length[i, j] = 1.0 / w[i, j]
    eglob = _inverse_distance(length).sum() / (n * (n - 1))
    la = lb = lb1 = 0.0
    for u in range(n):
        v = np.flatnonzero(w[u] > 0)
        k = len(v)
        if k < 2:
            continue
        sub = np.empty((k, k))
        root = np.empty((k, k))
        for i in range(k):
            for j in range(k):
                sub[i, j] = length[v[i], v[j]]
                root[i, j] = np.cbrt(sub[i, j]) if sub[i, j] < np.inf else np.inf
        e = _inverse_distance(sub)
        r = _inverse_distance(root)
        denom = k * (k - 1)
        la += e.sum() / denom
        s = s1 = 0.0
        for i in range(k):
            for j in range(k):
                q = np.cbrt(w[u, v[i]]) * np.cbrt(w[u, v[j]])
                s += q * r[i, j]
                s1 += q * np.cbrt(e[i, j])
        lb += s / denom
        lb1 += s1 / denom
    return eglob, la / n, lb / n, lb1 / n


def network(w, kind):
    """Eglob and the local efficiencies, averaged over the 26 thresholds. kind 'proportional' keeps that
    share of the strongest edges (M8 (a)); 'absolute' keeps edges of at least that wPLI (M8 (b))."""
    iu = np.triu_indices(len(w), 1)
    ranked = np.sort(w[iu])[::-1]
    res = []
    for t in THRESHOLDS:
        cut = ranked[int(round(t * len(ranked))) - 1] if kind == "proportional" else t
        g = np.where(w >= cut, w, 0.0)
        np.fill_diagonal(g, 0.0)
        res.append(_efficiencies(g))
    return np.mean(res, 0)


# ---------------------------------------------------------------- one recording


def _runs(good):
    d = np.diff(np.r_[0, good.astype(np.int8), 0])
    return np.flatnonzero(d == 1), np.flatnonzero(d == -1)


def measures(x, starts, keep, spectra=False):
    """All measures of a cleaned, average-referenced recording under the readings of M2 and M7.
    discard 'samples': samples with any channel beyond +/-100 uV are cut out and the rest joined;
    discard 'windows': 6 s windows holding such a sample are left out.
    segments 'pieces': each uninterrupted stretch left (at least 1 s long); '6s': 6 s segments."""
    n = x.shape[1]
    good = keep & (np.abs(x).max(0) <= LIMIT)
    brk = np.zeros(n, bool)
    brk[[s for s in starts if s > 0]] = True
    cs, cb = np.r_[0, np.cumsum(~good)], np.r_[0, np.cumsum(brk)]
    clean = lambda a, b: cs[b] == cs[a] and cb[b] == cb[min(a + 1, n)]
    out = {"good_s": good.sum() / FS}
    welch_b = [a for a in range(0, n - WIN + 1, WIN // 2) if clean(a, a + WIN)]
    seg_b = [a for a in range(0, n - WIN + 1, WIN) if clean(a, a + WIN)]
    out["window_s"] = len(seg_b) * 6.0
    joined = np.flatnonzero(good)
    res = {}
    if len(joined) >= WIN:
        res["samples"] = spectral(x[:, joined], range(0, len(joined) - WIN + 1, WIN // 2))
    if welch_b:
        res["windows"] = spectral(x, welch_b)
    for d, (m, raw, cor) in res.items():
        for k, v in m.items():
            out[f"{d}|{k}"] = v
        if spectra and d == "windows":
            out["psd"], out["corrected"] = raw, cor
    # segment lists for wPLI, (discard, segments); the samples/6s reading cuts the joined data
    a, b = _runs(good)
    a, b = np.r_[a, [s for s in np.flatnonzero(brk) if good[s] and good[s - 1]]], np.r_[b, [s for s in np.flatnonzero(brk) if good[s] and good[s - 1]]]
    a, b = np.sort(a), np.sort(b)
    long = (b - a) >= FS
    wrun_a, wrun_b = [], []
    for s in seg_b:
        if wrun_b and wrun_b[-1] == s and not brk[s]:
            wrun_b[-1] = s + WIN
        else:
            wrun_a.append(s)
            wrun_b.append(s + WIN)
    js = np.arange(0, len(joined) - WIN + 1, WIN)
    plans = {("samples", "pieces"): (None, a[long], b[long]), ("samples", "6s"): (joined, js, js + WIN),
             ("windows", "pieces"): (None, np.array(wrun_a), np.array(wrun_b)),
             ("windows", "6s"): (None, np.array(seg_b), np.array(seg_b) + WIN)}
    out["n_pieces"] = int(long.sum())
    for band in BANDS:
        re, im = analytic(x, band)
        for (d, s), (idx, p, q) in plans.items():
            if len(p) == 0:
                continue
            r_, i_ = (re, im) if idx is None else (re[:, idx], im[:, idx])
            w = _wpli_sum(np.ascontiguousarray(r_), np.ascontiguousarray(i_), np.asarray(p, np.int64), np.asarray(q, np.int64))
            out[f"{d}|{s}|{band}|wpli"] = w[np.triu_indices(len(w), 1)].astype(np.float32)
            for kind in ("proportional", "absolute"):
                out[f"{d}|{s}|{band}|{kind}"] = network(w[:64, :64], kind)   # the 64 recorded electrodes
    return out


def process(job):
    """Everything kept from one recording. `job` is (participant, acq, url, breaks in ms, spectra)."""
    sub, acq, url, cuts, spectra = job
    t0 = time.time()
    edf = read_edf(url)
    t1 = time.time()
    info = {"participant": sub, "acq": acq, "seconds": edf["seconds"], "fs": edf["fs"], "units": edf["units"],
            "uv_per_bit": edf["uv_per_bit"], "one_scale": edf["one_scale"], "lattice": lattice(edf),
            "labels": edf["labels"], "clipped": int((np.abs(edf["x"].astype(np.int32)) >= 32767).sum()),
            "digest": zlib.crc32(edf["x"][:, 20000:40000].tobytes()),
            "flat": int((edf["x"].std(1) == 0).sum())}
    x, starts = filtered(edf, cuts)
    del edf
    keep = gross_mask(x)
    info["gross_s"] = (~keep).sum() / FS
    seed = zlib.crc32(f"{PAPER_KEY}/{sub}/{acq}".encode()) % 2 ** 31
    try:
        cleaned, counts = remove_components(x, info["labels"], keep, seed)
    except Exception as e:  # recorded, and the participant is dropped
        return {**info, "failed": repr(e)}
    info.update(counts)
    t2 = time.time()
    res = {"ica": measures(average_reference(cleaned), starts, keep, spectra)}
    ref = average_reference(x)
    info["sd_raw"] = ref.std(1)
    res["noica"] = measures(ref, starts, keep)
    info["times"] = (t1 - t0, t2 - t1, time.time() - t2)
    return {**info, **res}
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,json,pickle,numpy as np,resource
sys.path.insert(0,'entries/yang-2025-differential')
import alpha_fatigue as af
f=af.list_files();s='sub-004'
for k in range(2):
    t=time.time();r=af.process((s,'pre' if k else 'post',f[af.name_of(s,'post','eeg.edf')]['url'],(),True));print(time.time()-t,r.get('times'),r.get('failed'))
print({k:v for k,v in r.items() if k not in('ica','noica','sd_raw','labels')})
for v in('ica','noica'):
    print(v,{k:(np.round(x,3).tolist() if np.size(x)<6 else (np.shape(x),round(float(np.nanmean(x)),3))) for k,x in r[v].items()})
import bct
w=np.zeros((65,65));iu=np.triu_indices(65,1);w[iu]=r['ica']['windows|6s|low|wpli'];w=(w+w.T)[:64,:64]
g=bct.threshold_proportional(w,.3);print('bct',bct.efficiency_wei(g),bct.efficiency_wei(g,local=True).mean(),af._efficiencies(g))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR/w && uv pip install -q --python v/bin/python numba && timeout 300 v/bin/python t1.py
```

```
[0;93m2027-01-02 04:31:32.877434362 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
entries/yang-2025-differential/alpha_fatigue.py:201: DeprecationWarning: 
The `fooof` package is being deprecated and replaced by the `specparam` (spectral parameterization) package.
This version of `fooof` (1.1) is fully functional, but will not be further updated.
New projects are recommended to update to using `specparam` (see Changelog for details).
  from fooof import FOOOF as Model
/tmp/claude-1001/w/v/lib/python3.13/site-packages/bct/citations.py:15: DeprecationWarning: datetime.datetime.utcnow() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent datetimes in UTC: datetime.datetime.now(datetime.UTC).
  version=__version__, datestamp=datetime.utcnow().strftime("%Y-%m-%d")
/tmp/claude-1001/w/v/lib/python3.13/site-packages/bct/algorithms/modularity.py:374: SyntaxWarning: "is not" with 'tuple' literal. Did you mean "!="?
  if np.array(dc).shape is not ():
24.59490418434143 (0.3309013843536377, 12.63632583618164, 11.627658367156982) None
21.749919652938843 (0.3846275806427002, 11.118964433670044, 10.246257305145264) None
{'participant': 'sub-004', 'acq': 'pre', 'seconds': 185.0, 'fs': 1000.0, 'units': ['uV'], 'uv_per_bit': 0.2516670481422141, 'one_scale': True, 'lattice': 0.6395640719109831, 'clipped': 23041, 'digest': 1267887861, 'flat': 0, 'gross_s': np.float64(2.0), 'n_ica': 64, 'ica_iter': 206, 'n_muscle': 0, 'n_eye': 3, 'times': (0.3846275806427002, 11.118964433670044, 10.246257305145264)}
ica {'good_s': 182.008, 'window_s': 174.0, 'samples|offset': ((65,), 0.502), 'samples|exponent': ((65,), 1.016), 'samples|r2': ((65,), 0.969), 'samples|low_ratio'
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prof.py <<'E'
import sys,time,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/yang-2025-differential')
import alpha_fatigue as af,numpy as np,mne
from mne.preprocessing import ICA
from mne_icalabel.iclabel import iclabel_label_components
mne.set_log_level('ERROR')
T=lambda m,t:print(m,round(time.time()-t,2),flush=True)
f=af.list_files();e=af.read_edf(f[af.name_of('sub-004','post','eeg.edf')]['url'])
t=time.time();x,st=af.filtered(e);T('filt',t)
raw=mne.io.RawArray(x*1e-6,mne.create_info(e['labels'],250,'eeg'));raw.set_montage('standard_1005')
P={}
for dec in (1,2,3):
    t=time.time();i=ICA(method='picard',fit_params=dict(ortho=False,extended=True),max_iter=500,random_state=0).fit(raw,decim=dec);T(f'ica decim{dec} it{i.n_iter_}',t)
    t=time.time();P[dec]=iclabel_label_components(raw,i,inplace=False);T('label',t);print((P[dec][:,1]>.9).sum(),(P[dec][:,2]>.9).sum())
y=af.average_reference(x)
af._wpli_sum(y[:,:10],y[:,:10],np.array([0]),np.array([10]));af.network(np.random.rand(64,64),'absolute')
t=time.time();af.spectral(y,range(0,40000,750));T('spectral first',t)
t=time.time();af.spectral(y,range(0,40000,750));T('spectral',t)
t=time.time();re,im=af.analytic(y,'low');T('analytic',t)
p=np.arange(0,42000,1500);t=time.time();w=af._wpli_sum(re,im,p,p+1500);T('wpli',t)
t=time.time();af.network(w[:64,:64],'proportional');T('net prop',t)
t=time.time();af.network(w[:64,:64],'absolute');T('net abs',t)
E
timeout 200 v/bin/python prof.py 2>&1 | grep -v -i "warn\|fooof\|specparam\|onnx"
```

```
filt 0.13
ica decim1 it202 9.39
label 1.39
0 3
ica decim2 it196 3.87
label 1.36
0 3
ica decim3 it198 2.58
label 1.36
0 3
spectral first 1.09
spectral 1.02
analytic 0.05
wpli 0.22
net prop 0.07
net abs 0.24
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/yang-2025-differential/alpha_fatigue.py';s=open(p).read()
a=s.index("@numba.njit(fastmath=False, cache=False)\ndef _inverse_distance");b=s.index("@numba.njit(cache=False)\ndef _efficiencies")
s=s[:a]+'''_FAR = 1e12   # stands for "no edge"; path lengths here are below 1e4


@numba.njit(fastmath=True, cache=False)
def _inverse_distance(length):
    """Inverse shortest path lengths between all nodes (Floyd and Warshall), 0 where there is no path."""
    d = length.copy()
    n = len(d)
    for k in range(n):
        for i in range(n):
            dik = d[i, k]
            if dik >= _FAR:
                continue
            for j in range(n):
                d[i, j] = min(d[i, j], dik + d[k, j])
    e = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j and d[i, j] < _FAR:
                e[i, j] = 1.0 / d[i, j]
    return e


'''+s[b:]
s=s.replace("length = np.full((n, n), np.inf)","length = np.full((n, n), _FAR)").replace("np.cbrt(sub[i, j]) if sub[i, j] < np.inf else np.inf","np.cbrt(sub[i, j]) if sub[i, j] < _FAR else _FAR")
# decimated analytic signal
a=s.index("def analytic(x, band):");b=s.index("# ---------------------------------------------------------------- network efficiency")
s=s[:a]+'''STEP = 5                 # the 2 and 3 Hz wide analytic signals are averaged at 50 Hz (standard, no loss)


def analytic(x, band):
    y = _fir(x, _ALPHA[band])
    n = y.shape[1]
    a = signal.hilbert(y, N=next_fast_len(n), axis=1)[:, :n]
    return a.real.astype(np.float32), a.imag.astype(np.float32)


'''+s[b:]
s=s.replace("from scipy import optimize, signal, special, stats","from scipy import optimize, signal, special, stats\nfrom scipy.fft import next_fast_len")
s=s.replace("for t in range(starts[s], stops[s]):","for t in range(starts[s], stops[s], STEP):").replace('''# ---------------------------------------------------------------- wPLI (M7)
''','''# ---------------------------------------------------------------- wPLI (M7)
''')
s=s.replace("ica.fit(raw)","ica.fit(raw, decim=2)   # 125 Hz holds all of a signal filtered at 45 Hz")
# measures: option for only windows
s=s.replace("def measures(x, starts, keep, spectra=False):","def measures(x, starts, keep, spectra=False, only_windows=False):")
s=s.replace("    if len(joined) >= WIN:\n        res[","    if len(joined) >= WIN and not only_windows:\n        res[")
s=s.replace('''             ("windows", "6s"): (None, np.array(seg_b), np.array(seg_b) + WIN)}
''','''             ("windows", "6s"): (None, np.array(seg_b), np.array(seg_b) + WIN)}
    if only_windows:
        plans = {k: v for k, v in plans.items() if k == ("windows", "6s")}
''')
s=s.replace('res["noica"] = measures(ref, starts, keep)','res["noica"] = measures(ref, starts, keep, only_windows=True)')
# move STEP above numba func
s=s.replace("STEP = 5                 # the 2 and 3 Hz wide analytic signals are averaged at 50 Hz (standard, no loss)\n\n\n","")
s=s.replace("@numba.njit(fastmath=True, cache=False)\ndef _wpli_sum","STEP = 5                 # the 2 and 3 Hz wide analytic signals are averaged at 50 Hz (standard, no loss)\n\n\n@numba.njit(fastmath=True, cache=False)\ndef _wpli_sum")
open(p,'w').write(s)
E
cd $TMPDIR/w; cat > prof2.py <<'E'
import sys,time,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/yang-2025-differential')
import alpha_fatigue as af,numpy as np,mne
from mne.preprocessing import ICA
from mne_icalabel.iclabel import iclabel_label_components
mne.set_log_level('ERROR')
T=lambda m,t:print(m,round(time.time()-t,2),flush=True)
f=af.list_files();s,a=sys.argv[1:];e=af.read_edf(f[af.name_of(s,a,'eeg.edf')]['url'])
x,st=af.filtered(e);keep=af.gross_mask(x);print(s,a,'gross s',(~keep).sum()/250)
raw=mne.io.RawArray(x[:,keep]*1e-6,mne.create_info(e['labels'],250,'eeg'));raw.set_montage('standard_1005')
ref=None
for tol in (1e-7,1e-4,1e-3):
    t=time.time();i=ICA(method='picard',fit_params=dict(ortho=False,extended=True,tol=tol),max_iter=500,random_state=0).fit(raw,decim=2);dt=time.time()-t
    P=iclabel_label_components(raw,i,inplace=False);o=np.flatnonzero((P[:,1]>=.9)|(P[:,2]>=.9));i.exclude=list(o)
    c=i.apply(raw.copy()).get_data()*1e6
    if ref is None:ref=c
    print(f'  tol {tol} it {i.n_iter_} {dt:.1f}s removed {len(o)} sumP eye {P[:,2].sum():.2f} mus {P[:,1].sum():.2f} rms diff vs tight {(c-ref).std():.2f} of {ref.std():.2f}; >100 raw {(np.abs(x-x.mean(0))>100).any(0).mean():.3f} clean {(np.abs(c-c.mean(0))>100).any(0).mean():.3f}')
y=af.average_reference(c.astype(np.float32))
re,im=af.analytic(y,'low');p=np.arange(0,42000,1500);af._wpli_sum(re,im,p[:1],p[:1]+100)
t=time.time();w=af._wpli_sum(re,im,p,p+1500);T('wpli',t)
af.STEP=1
af.network(w[:64,:64],'proportional')
t=time.time();q=af.network(w[:64,:64],'proportional');T('net prop',t)
t=time.time();q=af.network(w[:64,:64],'absolute');T('net abs',t)
E
for a in "sub-004 post" "sub-030 pre" "sub-200 pre" "sub-500 post"; do (timeout 200 v/bin/python prof2.py $a 2>&1 | grep -v -i "warn\|fooof\|specparam\|onnx\|^ *$\|This ver\|New proj" > o_${a// /_}.txt) & done; wait; cat o_*.txt
```

```
sub-004 post gross s 2.0
  tol 1e-07 it 264 11.7s removed 3 sumP eye 8.40 mus 0.57 rms diff vs tight 0.00 of 14.09; >100 raw 0.014 clean 0.002
  tol 0.0001 it 196 8.9s removed 3 sumP eye 8.51 mus 0.56 rms diff vs tight 0.09 of 14.09; >100 raw 0.014 clean 0.002
  tol 0.001 it 100 4.6s removed 3 sumP eye 8.76 mus 0.51 rms diff vs tight 0.54 of 14.09; >100 raw 0.014 clean 0.002
wpli 0.05
net prop 0.04
net abs 0.2
sub-030 pre gross s 2.0
  tol 1e-07 it 258 10.9s removed 3 sumP eye 10.53 mus 1.98 rms diff vs tight 0.00 of 10.25; >100 raw 0.032 clean 0.006
  tol 0.0001 it 222 9.3s removed 3 sumP eye 10.57 mus 1.93 rms diff vs tight 0.02 of 10.25; >100 raw 0.032 clean 0.006
  tol 0.001 it 62 3.2s removed 3 sumP eye 10.66 mus 1.58 rms diff vs tight 0.42 of 10.25; >100 raw 0.032 clean 0.005
wpli 0.07
net prop 0.04
net abs 0.19
sub-200 pre gross s 1.0
  tol 1e-07 it 276 11.1s removed 1 sumP eye 3.05 mus 0.86 rms diff vs tight 0.00 of 37.32; >100 raw 0.010 clean 0.005
  tol 0.0001 it 197 8.3s removed 1 sumP eye 3.13 mus 0.81 rms diff vs tight 0.05 of 37.32; >100 raw 0.010 clean 0.005
  tol 0.001 it 106 4.2s removed 1 sumP eye 2.79 mus 1.03 rms diff vs tight 0.31 of 37.32; >100 raw 0.010 clean 0.005
wpli 0.05
net prop 0.06
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/yang-2025-differential/alpha_fatigue.py';s=open(p).read()
s=s.replace('fit_params=dict(ortho=False, extended=True),\n                  max_iter=500','fit_params=dict(ortho=False, extended=True, tol=1e-3),\n                  max_iter=500')
s=s.replace('ica.fit(raw, decim=2)   # 125 Hz holds all of a signal filtered at 45 Hz','ica.fit(raw, decim=3)   # every third sample; the mixing is instantaneous, so the rate does not matter')
open(p,'w').write(s)
E
cd $TMPDIR/w; cat > t2.py <<'E'
import sys,time,pickle,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/yang-2025-differential')
import alpha_fatigue as af,numpy as np
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    p=pickle.load(open('p.pkl','rb'));f=af.list_files()
    Y=list(p[p.age<=34].participant_id)[:4];O=list(p[p.age>50].participant_id)[:4]
    jobs=[(s,a,f[af.name_of(s,a,'eeg.edf')]['url'],(),False) for s in Y+O for a in('pre','post')]
    t=time.time()
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(af.process,jobs))
    print('total',time.time()-t);pickle.dump(R,open('r16.pkl','wb'))
    for r in R: 
        if 'failed' in r:print(r['failed']);continue
        i=r['ica'];print(r['participant'],r['acq'],np.round(r['times'],1),r['ica_iter'],r['n_eye'],r['n_muscle'],'gross',r['gross_s'],'good',round(i['good_s']),i['window_s'],'| noica',round(r['noica']['good_s']),r['noica']['window_s'],'wpli',[round(float(i[f'windows|6s|{b}|wpli'].mean()),2) if f'windows|6s|{b}|wpli' in i else None for b in('low','high')],[round(float(i[f'windows|pieces|{b}|wpli'].mean()),2) if f'windows|6s|{b}|wpli' in i else None for b in('low','high')])
E
timeout 400 v/bin/python t2.py 2>&1 | grep -v -i "warn\|fooof\|specparam\|onnx\|^ *$\|This ver\|New proj"; date -u
```

```
total 69.25281643867493
sub-004 pre [ 0.4  7.2 11.2] 103 2 0 gross 2.0 good 182 180.0 | noica 179 114.0 wpli [0.35, 0.55] [0.15, 0.44]
sub-004 post [ 0.4  5.9 11.2] 52 3 0 gross 2.0 good 182 174.0 | noica 181 162.0 wpli [0.38, 0.62] [0.21, 0.53]
sub-007 pre [ 0.4  6.5 12.2] 78 1 0 gross 1.0 good 186 162.0 | noica 186 162.0 wpli [0.32, 0.34] [0.1, 0.14]
sub-007 post [ 0.4  6.4 11.4] 68 2 0 gross 2.0 good 186 186.0 | noica 186 174.0 wpli [0.36, 0.37] [0.12, 0.23]
sub-010 pre [ 0.4  4.9 17.4] 56 2 0 gross 2.0 good 183 168.0 | noica 183 156.0 wpli [0.51, 0.62] [0.44, 0.58]
sub-010 post [ 0.4  5.5 14.4] 82 1 0 gross 2.0 good 183 174.0 | noica 182 168.0 wpli [0.5, 0.61] [0.49, 0.58]
sub-012 pre [0.4 5.5 7.6] 95 2 0 gross 2.0 good 186 180.0 | noica 186 180.0 wpli [0.32, 0.33] [0.11, 0.18]
sub-012 post [0.4 5.7 9.4] 86 2 0 gross 0.0 good 183 180.0 | noica 183 180.0 wpli [0.32, 0.32] [0.07, 0.12]
sub-001 pre [ 0.4  5.  10.5] 81 1 0 gross 1.0 good 180 132.0 | noica 180 132.0 wpli [0.55, 0.48] [0.5, 0.44]
sub-001 post [ 0.4  4.9 11.3] 71 2 1 gross 2.0 good 190 180.0 | noica 190 180.0 wpli [0.52, 0.52] [0.43, 0.5]
sub-002 pre [0.4 5.  8.4] 68 1 1 gross 1.0 good 180 138.0 | noica 180 138.0 wpli [0.47, 0.29] [0.43, 0.23]
sub-002 post [0.3 5.1 7.7] 76 2 1 gross 0.0 good 183 144.0 | noica 182 144.0 wpli [0.47, 0.3] [0.39, 0.22]
sub-006 pre [ 0.4  5.2 10.4] 89 8 0 gross 1.0 good 181 180.0 | noica 181 168.0 wpli [0.48, 0.29] [0.45, 0.14]
sub-006 post [ 0.4  5.  10.4] 69 3 0 gross 2.0 good 184 174.0 | noica 184 168.0 wpli [0.4, 0.34] [0.24, 0.21]
sub-014 pre [ 0.3  5.6 10.8] 84 0 0 gross 1.0 good 180 162.0 | noica 180 162.0 wpli [0.62, 0.32] [0.67, 0.17]
sub-014 post [0.4 5.  9.1] 76 2 0 gross 1.0 good 184 180.0 | noica 184 174.0 wpli [0.55, 0.35] [0.64, 0.28]
Sat Jan  2 04:35:32 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prof3.py <<'E'
import sys,time,warnings,cProfile,pstats;warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/yang-2025-differential')
import alpha_fatigue as af,numpy as np
f=af.list_files();e=af.read_edf(f[af.name_of('sub-012','pre','eeg.edf')]['url'])
x,_=af.filtered(e);y=af.average_reference(x);w=range(0,40000,750)
af.spectral(y[:3],w)
t=time.time();P=cProfile.Profile();P.enable();af.spectral(y,w);P.disable();print(time.time()-t)
pstats.Stats(P).sort_stats('tottime').print_stats(18)
E
timeout 100 v/bin/python prof3.py 2>&1 | tail -32
```

```
entries/yang-2025-differential/alpha_fatigue.py:202: DeprecationWarning: 
The `fooof` package is being deprecated and replaced by the `specparam` (spectral parameterization) package.
This version of `fooof` (1.1) is fully functional, but will not be further updated.
New projects are recommended to update to using `specparam` (see Changelog for details).
  from fooof import FOOOF as Model
1.3192856311798096
         1294074 function calls (1292738 primitive calls) in 1.319 seconds

   Ordered by: internal time
   List reduced from 329 to 18 due to restriction <18>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
    22232    0.489    0.000    0.529    0.000 /tmp/claude-1001/w/v/lib/python3.13/site-packages/fooof/core/funcs.py:17(gaussian_function)
     1336    0.065    0.000    0.065    0.000 {built-in method scipy.linalg._batched_linalg._svd}
     1336    0.044    0.000    0.768    0.001 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/optimize/_numdiff.py:683(_dense_difference)
    23167    0.041    0.000    0.572    0.000 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/optimize/_minpack_py.py:539(func_wrapped)
    20310    0.035    0.000    0.684    0.000 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/optimize/_numdiff.py:904(__call__)
       65    0.035    0.001    1.153    0.018 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/optimize/_lsq/trf.py:206(trf_bounds)
    26815    0.032    0.000    0.042    0.000 /tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/numeric.py:97(zeros_like)
     1336    0.019    0.000    0.025    0.000 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/optimize/_numdiff.py:14(_adjust_scheme_to_bounds)
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/yang-2025-differential/alpha_fatigue.py';s=open(p).read()
a=s.index("_FAR = 1e12");b=s.index("@numba.njit(cache=False)\ndef _efficiencies")
s=s[:a]+'''_FAR = np.float32(1e12)   # stands for "no edge"; path lengths here are below 1e4


@numba.njit(fastmath=True, cache=False)
def _relax(row, via, step):
    for j in range(len(row)):
        v = via[j] + step
        row[j] = v if v < row[j] else row[j]


@numba.njit(fastmath=True, cache=False)
def _inverse_distance(length):
    """Inverse shortest path lengths between all nodes (Floyd and Warshall), 0 where there is no path."""
    d = length.astype(np.float32)
    n = len(d)
    for k in range(n):
        via = d[k].copy()
        for i in range(n):
            if via[i] < _FAR:          # symmetric, so via[i] is also d[i, k]
                _relax(d[i], via, via[i])
    e = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j and d[i, j] < _FAR:
                e[i, j] = 1.0 / d[i, j]
    return e


'''+s[b:]
s=s.replace('''def spectral(x, windows):
''','''@numba.njit(fastmath=True, cache=False)
def _gaussians(xs, p):
    y = np.zeros(len(xs))
    for m in range(0, len(p), 3):
        for i in range(len(xs)):
            y[i] += p[m + 1] * np.exp(-(xs[i] - p[m]) ** 2 / (2 * p[m + 2] ** 2))
    return y


def _fooof():
    """The FOOOF toolbox (the package of the paper's reference 38), its sum of Gaussians compiled: the same
    function, called some 20,000 times per recording."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        import fooof
        import fooof.objs.fit as fit
    if not hasattr(fit, "_plain_gaussian"):
        fit._plain_gaussian = fit.gaussian_function
        fit.gaussian_function = lambda xs, *p: _gaussians(xs, np.asarray(p, float))
    return fooof.FOOOF


def spectral(x, windows):
''')
s=s.replace("    from fooof import FOOOF as Model\n","    Model = _fooof()\n")
open(p,'w').write(s)
E
cd $TMPDIR/w; cat > prof4.py <<'E'
import sys,time,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/yang-2025-differential')
import alpha_fatigue as af,numpy as np,bct
f=af.list_files();e=af.read_edf(f[af.name_of('sub-012','pre','eeg.edf')]['url'])
x,_=af.filtered(e);y=af.average_reference(x);w=range(0,40000,750)
af.spectral(y[:3],w);t=time.time();A,_,_=af.spectral(y,w);print('spec',time.time()-t)
import fooof.objs.fit as fit
fit.gaussian_function=fit._plain_gaussian
B,_,_=af.spectral(y,w);print({k:float(np.nanmax(np.abs(A[k]-B[k]))) for k in A})
re,im=af.analytic(y,'low');p=np.arange(0,42000,1500);W=af._wpli_sum(re,im,p,p+1500)
af.network(W[:64,:64],'absolute')
for k in('proportional','absolute'):
    t=time.time();q=af.network(W[:64,:64],k);print(k,q,time.time()-t)
r=[];
for th in af.THRESHOLDS[::5]:
    g=bct.threshold_proportional(W[:64,:64],th);r.append([bct.efficiency_wei(g),bct.efficiency_wei(g,local=True).mean()]);print(r[-1],af._efficiencies(g))
E
timeout 100 v/bin/python prof4.py 2>&1 | tail -12
```

```
New projects are recommended to update to using `specparam` (see Changelog for details).
  import fooof
spec 0.6072754859924316
{'offset': 3.2453908171969914e-09, 'exponent': 3.282848659580395e-09, 'r2': 4.3984005326791475e-10, 'low_ratio': 7.734817453197707e-09, 'low_peaks': 1.8965842008000777e-08, 'low_log': 2.1240058357963054e-09, 'high_ratio': 1.9473263002112162e-08, 'high_peaks': 2.3898906853503377e-08, 'high_log': 2.2458153808857517e-09}
proportional [0.24992569 0.25801519 0.25378203 0.31264507] 0.04990386962890625
absolute [0.22305083 0.2100858  0.20760387 0.22436591] 0.15871381759643555
[np.float64(0.22005591794811688), np.float64(0.20308849360878528)] (0.22005591818679318, 0.20562384044431786, 0.2030884936344686, 0.26048334142120994)
[np.float64(0.23740484197766365), np.float64(0.2349679017167094)] (0.2374048421248205, 0.23793734429427477, 0.23496790217135663, 0.2996123156662217)
[np.float64(0.2473942916015835), np.float64(0.2581662618611731)] (0.24739429167216936, 0.2619856498974306, 0.25816626216190464, 0.32009525677292155)
[np.float64(0.2556008470097697), np.float64(0.2625364122467003)] (0.25560084709360614, 0.26704707454691656, 0.262536412513649, 0.3217387803246669)
[np.float64(0.2632410898913109), np.float64(0.27313116993399567)] (0.2632410899018671, 0.2787192678088497, 0.27313117013873484, 0.32787182070450904)
[np.float64(0.2701379583079915), np.float64(0.2803890694743477)] (0.27013795844565797, 0.2863871136087733, 0.28038906981033196, 0.3300536573528617)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/yang-2025-differential/alpha_fatigue.py <<'E'


def groups(files):
    """participants.tsv with the paper's age groups (Methods 2.2): younger 20 to 34, older 51 to 70 years."""
    p = read_tsv(files, "participants.tsv")
    p["group"] = np.where(p.age <= 34, "younger", np.where(p.age >= 51, "older", "middle-aged"))
    return p


def breaks(events):
    """Onsets (ms; the files say so, and their values need it) of the recording breaks in an events table."""
    e = pd.read_csv(io.StringIO(events), sep="\t")
    return tuple(float(v) for v in e.onset[e.type == "boundary"] if v > 1)


def process_all(jobs, workers=4):
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(process, jobs, chunksize=2))
E
cd $TMPDIR/w; cat > t3.py <<'E'
import sys,time,pickle,json,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/yang-2025-differential')
import alpha_fatigue as af,numpy as np
if __name__=='__main__':
    f=af.list_files();T=json.load(open('side.json'))
    S=['sub-206','sub-230','sub-471','sub-254','sub-359','sub-150','sub-151','sub-152','sub-153','sub-154']
    jobs=[(s,a,f[af.name_of(s,a,'eeg.edf')]['url'],af.breaks(T[af.name_of(s,a,'events.tsv')]),True) for s in S for a in('pre','post')]
    t=time.time();R=af.process_all(jobs);print('total',time.time()-t);pickle.dump(R,open('r20.pkl','wb'))
    for j,r in zip(jobs,R):
        if 'failed' in r:print(r['participant'],r['acq'],r['failed']);continue
        i=r['ica'];print(r['participant'],r['acq'],len(j[3]),np.round(r['times'],1),r['n_eye'],r['n_muscle'],'gross',r['gross_s'],'good',round(i['good_s']),i['window_s'],'noica',r['noica']['window_s'],'clip',r['clipped'],'lat',round(r['lattice'],2),'bit',round(r['uv_per_bit'],3))
E
timeout 400 v/bin/python t3.py 2>&1 | grep -v -i "warn\|fooof\|specparam\|onnx\|^ *$\|This ver\|New proj"; date -u
v/bin/python - <<'E'
import json,collections
d=json.load(open("files.json"));ids=collections.defaultdict(list)
for x in d['data']['snapshot']['files']:
    if x['filename'].endswith('.edf'):ids[x['id']].append(x['filename'])
print('dup',[v for v in ids.values() if len(v)>1])
sz=sorted((x['size'],x['filename']) for x in d['data']['snapshot']['files'] if x['filename'].endswith('.edf'));print(sz[:6])
E
```

```
total 71.14567923545837
sub-206 pre 2 [ 0.4  5.7 11.5] 0 0 gross 4.0 good 161 120.0 noica 120.0 clip 33883 lat 1.0 bit 0.5
sub-206 post 7 [0.4 4.6 3.8] 1 0 gross 20.0 good 143 0.0 noica 0.0 clip 49083 lat 1.0 bit 0.5
sub-230 pre 0 [0.2 4.5 7.2] 1 1 gross 1.0 good 58 24.0 noica 0.0 clip 7681 lat 0.94 bit 0.098
sub-230 post 0 [0.4 6.1 7.6] 3 0 gross 1.0 good 226 222.0 noica 222.0 clip 15361 lat 0.93 bit 0.108
sub-471 pre 0 [ 0.4  6.8 11.6] 1 0 gross 2.0 good 184 174.0 noica 174.0 clip 46081 lat 0.93 bit 0.101
sub-471 post 2 [0.4 3.2 8.6] 1 0 gross 5.0 good 176 132.0 noica 132.0 clip 55243 lat 1.0 bit 0.5
sub-254 pre 0 [0.4 6.6 9.8] 0 0 gross 1.0 good 182 180.0 noica 180.0 clip 30721 lat 0.95 bit 0.086
sub-254 post 4 [0.5 3.6 6.7] 1 0 gross 5.0 good 181 180.0 noica 180.0 clip 64254 lat 1.0 bit 0.5
sub-359 pre 0 [0.4 4.8 8.2] 1 0 gross 1.0 good 181 168.0 noica 168.0 clip 38401 lat 0.81 bit 0.179
sub-359 post 0 [0.4 6.4 9.6] 2 2 gross 2.0 good 229 228.0 noica 216.0 clip 61441 lat 0.77 bit 0.195
sub-150 pre 0 [0.3 4.8 6.6] 3 0 gross 2.0 good 182 180.0 noica 180.0 clip 53761 lat 0.94 bit 0.096
sub-150 post 0 [0.4 4.9 7.4] 4 0 gross 2.0 good 183 180.0 noica 180.0 clip 56323 lat 0.88 bit 0.14
sub-151 pre 0 [0.4 5.5 7. ] 2 1 gross 1.0 good 181 162.0 noica 162.0 clip 17921 lat 0.86 bit 0.147
sub-151 post 0 [0.3 4.2 7.2] 1 0 gross 0.0 good 180 174.0 noica 174.0 clip 61442 lat 0.67 bit 0.237
sub-152 pre 0 [0.4 4.7 8.4] 1 1 gross 1.0 good 183 150.0 noica 150.0 clip 5121 lat 0.97 bit 0.065
sub-152 post 0 [0.4 4.8 7.1] 1 0 gross 2.0 good 182 162.0 noica 156.0 clip 17922 lat 0.69 bit 0.231
sub-153 pre 0 [0.3 5.7 4. ] 1 0 gross 0.0 good 181 180.0 noica 180.0 clip 48641 lat 0.95 bit 0.087
sub-153 post 0 [0.3 3.3 4.8] 1 0 gross 1.0 good 181 180.0 noica 180.0 clip 25602 lat 0.92 bit 0.111
sub-154 pre 0 [0.4 5.1 4.3] 0 0 gross 2.0 good 184 168.0 noica 168.0 clip 46081 lat 0.66 bit 0.241
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > tail.py <<'E'
import sys,time,pickle,json,warnings
sys.path.insert(0,'entries/yang-2025-differential')
import alpha_fatigue as af,numpy as np
from concurrent.futures import ThreadPoolExecutor
f=af.list_files()
def g(j):
    s,a=j;e=af.read_edf(f[af.name_of(s,a,'eeg.edf')]['url']);x=e['x'];m=(x==-32768).all(0);i=np.flatnonzero(m)
    sm=(x==x[0]).all(0);k=np.flatnonzero(sm)
    return s,a,x.shape[1],len(i),(i.min(),i.max()) if len(i) else None,'allequal',len(k),(k.min(),k.max()) if len(k) else None,'rest rails',int(((x<=-32767)|(x>=32767))[:,~m].sum()), x[:3,-3:].tolist(), e['uv_per_bit']
J=[(s,a) for s in ['sub-206','sub-230','sub-471','sub-150','sub-152','sub-154','sub-001','sub-600'] for a in('pre','post')]
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,J):print(*r)
E
v/bin/python tail.py
```

```
sub-206 pre 211000 360 (np.int64(210640), np.int64(210999)) allequal 360 (np.int64(210640), np.int64(210999)) rest rails 10843 [[-32768, -32768, -32768], [-32768, -32768, -32768], [-32768, -32768, -32768]] 0.49999237048905165
sub-206 post 220000 120 (np.int64(219880), np.int64(219999)) allequal 120 (np.int64(219880), np.int64(219999)) rest rails 41403 [[-32768, -32768, -32768], [-32768, -32768, -32768], [-32768, -32768, -32768]] 0.49999237048905165
sub-230 pre 60000 120 (np.int64(59880), np.int64(59999)) allequal 120 (np.int64(59880), np.int64(59999)) rest rails 1 [[-32768, -32768, -32768], [-32768, -32768, -32768], [-32768, -32768, -32768]] 0.09825284199282826
sub-230 post 228000 240 (np.int64(227760), np.int64(227999)) allequal 240 (np.int64(227760), np.int64(227999)) rest rails 1 [[-32768, -32768, -32768], [-32768, -32768, -32768], [-32768, -32768, -32768]] 0.10807965209430076
sub-471 pre 186000 720 (np.int64(185280), np.int64(185999)) allequal 720 (np.int64(185280), np.int64(185999)) rest rails 1 [[-32768, -32768, -32768], [-32768, -32768, -32768], [-32768, -32768, -32768]] 0.1006332494087129
sub-471 post 194000 680 (np.int64(193320), np.int64(193999)) allequal 680 (np.int64(193320), np.int64(193999)) rest rails 11723 [[-32768, -32768, -32768], [-32768, -32768, -32768], [-32768, -32768, -32768]] 0.49999237048905165
sub-150 pre 184000 840 (np.int64(183160), np.int64(183999)) allequal 840 (np.int64(183160), np.int64(183999)) rest rails 1 [[-32768, -32768, -32768], [-32768, -32768, -32768], [-32768, -32768, -32768]] 0.09623865110246434
sub-150 post 185000 880 (np.int64(184120), np.int64(184999)) allequal 880 (np.int64(184120), np.int64(184999)) rest rails 3 [[-32768, -32768, -32768], [-32768, -32768, -32768], [-32768, -32768, -32768]] 0.13997100785839628
sub-152 pre 186000 80 (np.int64(185920), np.int64(185999)) allequal 80 (np.int64(185920), np.int64(185999)) rest rails 1 [[-32768, -32768, -32768], [-32768, -32768, -32768], [-32768, -32768, -32768]] 0.065049210345
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/yang-2025-differential/alpha_fatigue.py';s=open(p).read()
s=s.replace('''    return {"x": x, "labels"''','''    # The last one-second record is filled up with the digital minimum on every channel; cut that padding.
    full = (x == x[0]).all(0) & (x[0] == int(float(field["dmin"][0])))
    end = x.shape[1]
    while end > 0 and full[end - 1]:
        end -= 1
    padded = x.shape[1] - end
    x = x[:, :end]
    return {"x": x, "padded": padded, "labels"''')
s=s.replace('"labels": edf["labels"], "clipped": int((np.abs(edf["x"].astype(np.int32)) >= 32767).sum()),','''"labels": edf["labels"], "padded_ms": edf["padded"],
            # channels that sit at the end of the amplifier's range for more than 1% of the recording
            "railed": int(((np.abs(edf["x"].astype(np.int32)) >= 32767).mean(1) > 0.01).sum()),''')
open(p,'w').write(s)
E
cd $TMPDIR/w; cat > full.py <<'E'
import sys,time,pickle,json,os
sys.path.insert(0,'entries/yang-2025-differential')
import alpha_fatigue as af,numpy as np
if __name__=='__main__':
    f=af.list_files();T=json.load(open('side.json'));p=af.groups(f)
    S=list(p[p.group!='middle-aged'].participant_id)
    jobs=[(s,a,f[af.name_of(s,a,'eeg.edf')]['url'],af.breaks(T[af.name_of(s,a,'events.tsv')]),True) for s in S for a in('pre','post')]
    n0,n1=map(int,sys.argv[1:]);jobs=jobs[n0:n1]
    t=time.time();R=af.process_all(jobs);pickle.dump(R,open(f'R{n0}.pkl','wb'));print(n0,n1,len(R),'total',round(time.time()-t),'failed',[(r['participant'],r['acq'],r['failed']) for r in R if 'failed' in r],'mem',os.popen('free -m').read().split()[8],flush=True)
E
timeout 600 v/bin/python full.py 0 40 2>&1 | grep total; date -u
```

```
0 40 40 total 136 failed [] mem 1250
Sat Jan  2 04:40:32 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/yang-2025-differential/alpha_fatigue.py';s=open(p).read()
s=s.replace('''(b)
    the toolbox's efficiency_wei(W, 2), which weights them by the cube roots of the node's own weights;
    (b1) its older option 1."""''','''(b)
    the toolbox's own weighted version, efficiency_wei(W, 2), which weights them by the cube roots of the
    node's own weights. Checked against bctpy while preparing."""''')
s=s.replace("la = lb = lb1 = 0.0","la = lb = 0.0").replace("        s = s1 = 0.0\n","        s = 0.0\n")
s=s.replace('''                q = np.cbrt(w[u, v[i]]) * np.cbrt(w[u, v[j]])
                s += q * r[i, j]
                s1 += q * np.cbrt(e[i, j])
''','''                if i != j:
                    s += cw[i] * cw[j] * r[i, j]
''').replace("        denom = k * (k - 1)\n","        cw = np.cbrt(w[u][v])\n        denom = k * (k - 1)\n")
s=s.replace("        lb1 += s1 / denom\n","").replace("return eglob, la / n, lb / n, lb1 / n","return eglob, la / n, lb / n")
s=s.replace('''            for kind in ("proportional", "absolute"):''','''            for kind in ("proportional",) if only_windows else ("proportional", "absolute"):''')
open(p,'w').write(s)
E
grep -n "lb1\|s1" entries/yang-2025-differential/alpha_fatigue.py; rm $TMPDIR/w/R0.pkl
cd $TMPDIR/w; timeout 200 v/bin/python prof4.py 2>&1 | tail -9; for k in 0; do timeout 600 v/bin/python full.py 0 120 2>&1 | grep total; done; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/stats_part.py <<'E'


# ---------------------------------------------------------------- statistics (M5, M6)
SCALINGS = ("a", "b")   # M5: (a) min-max then (y(n-1)+0.5)/n; (b) min-max with the end values moved inside


def to_unit(y, how="a", eps=1e-3):
    """Rescale a metric into (0, 1) for the beta family. M5: the paper describes no rescaling."""
    y = np.asarray(y, float)
    u = (y - y.min()) / (y.max() - y.min())
    return (u * (len(u) - 1) + 0.5) / len(u) if how == "a" else np.clip(u, eps, 1 - eps)


def _beta_terms(eta, phi, y1, y2):
    """Log density of a beta variable with mean logit^-1(eta) and precision phi, with its first two
    derivatives in eta. y1 = log y, y2 = log(1 - y)."""
    mu = np.clip(special.expit(eta), 1e-12, 1 - 1e-12)
    a, b = mu * phi, (1 - mu) * phi
    ll = special.gammaln(phi) - special.gammaln(a) - special.gammaln(b) + (a - 1) * y1 + (b - 1) * y2
    g = phi * (y1 - y2 - special.digamma(a) + special.digamma(b))
    h = -phi ** 2 * (special.polygamma(1, a) + special.polygamma(1, b))
    m1 = mu * (1 - mu)
    return ll, g * m1, h * m1 ** 2 + g * m1 * (1 - 2 * mu)


def beta_glmm(y, x, points=1):
    """Beta regression with a logit link and a normal random intercept per participant, by maximum
    likelihood with the Laplace approximation, as glmmTMB fits it (Methods 2.6). y is (participants, 2),
    x is (participants, 2, p). With points > 1, adaptive Gauss-Hermite quadrature in place of Laplace.
    Returns estimates, Wald z and p of the p fixed effects, and the spread and precision parameters."""
    y1, y2 = np.log(y), np.log1p(-y)
    n, _, k = x.shape
    nodes, weights = np.polynomial.hermite.hermgauss(points)
    last = {"b": np.zeros(n)}

    def nll(par):
        beta, sd, phi = par[:k], np.exp(par[k]), np.exp(par[k + 1])
        fixed, b = x @ beta, last["b"].copy()
        def joint(b):
            ll, g, h = _beta_terms(fixed + (sd * b)[:, None], phi, y1, y2)
            return ll.sum(1) - b ** 2 / 2, sd * g.sum(1) - b, sd ** 2 * h.sum(1) - 1
        f, g, h = joint(b)
        for _ in range(100):                          # Newton steps to each participant's mode, halved if needed
            step = -g / np.minimum(h, -1e-3)
            scale = np.ones(n)
            for _ in range(20):
                f2, g2, h2 = joint(b + scale * step)
                worse = f2 < f - 1e-12
                if not worse.any():
                    break
                scale[worse] /= 2
            b, f, g, h = b + scale * step, f2, g2, h2
            if np.abs(g).max() < 1e-9:
                break
        last["b"] = b
        if points == 1:
            return -(f - 0.5 * np.log(-h)).sum()
        s = 1 / np.sqrt(-h)
        terms = np.stack([joint(b + np.sqrt(2) * s * t)[0] + t ** 2 + np.log(w) for t, w in zip(nodes, weights)])
        return -(special.logsumexp(terms, 0) + np.log(s * np.sqrt(2)) - 0.5 * np.log(2 * np.pi)).sum()

    start = np.r_[np.linalg.lstsq(x.reshape(-1, k), (y1 - y2).ravel(), rcond=None)[0], np.log(0.5), np.log(20.0)]
    r = optimize.minimize(nll, start, method="BFGS", options={"gtol": 1e-4, "maxiter": 500})
    # covariance from the Hessian of the marginal likelihood over all parameters, by central differences
    q, e = len(r.x), 1e-3
    hess = np.zeros((q, q))
    for i in range(q):
        for j in range(i, q):
            di, dj = np.eye(q)[i] * e, np.eye(q)[j] * e
            hess[i, j] = hess[j, i] = (nll(r.x + di + dj) - nll(r.x + di - dj) - nll(r.x - di + dj)
                                       + nll(r.x - di - dj)) / (4 * e * e)
    se = np.sqrt(np.diag(np.linalg.pinv(hess)))[:k]
    z = r.x[:k] / se
    return {"est": r.x[:k], "se": se, "z": z, "p": 2 * stats.norm.sf(np.abs(z)), "sd": float(np.exp(r.x[k])),
            "phi": float(np.exp(r.x[k + 1])), "gradient": float(np.abs(r.jac).max())}


TERMS = ("task", "age", "interaction")


def design(older, coding="treatment"):
    """Intercept, task, age and interaction columns. Treatment coding (R's default, M5 coding (a)): task is
    post minus pre in the younger, age is older minus younger at pre. 'sum' gives the main effects (b), on
    the same post-minus-pre and older-minus-younger scale."""
    a = np.repeat(np.asarray(older, float)[:, None], 2, 1)
    t = np.tile([0.0, 1.0], (len(a), 1))
    if coding == "sum":
        a, t = a - 0.5, t - 0.5
    return np.stack([np.ones_like(a), t, a, a * t], 2)


def glmm(pre, post, older, scaling=None, coding="treatment"):
    """The paper's model for one metric: {term: (estimate, z, p)}. scaling None uses the values as they are."""
    y = np.column_stack([pre, post])
    if scaling:
        y = to_unit(y.ravel(), scaling).reshape(y.shape)
    f = beta_glmm(y, design(older, coding))
    return {t: (f["est"][i + 1], f["z"][i + 1], f["p"][i + 1]) for i, t in enumerate(TERMS)} | {"fit": f}


def post_hoc(pre, post, older):
    """The four comparisons of a panel (M6). p is Wilcoxon's rank-sum test, two-sided, uncorrected (R's
    wilcox.test uses the same normal approximation with continuity correction at these sizes); 'paired_p' the
    signed-rank test for pre against post. 'diff' is a difference of means, second minus first."""
    o = np.asarray(older, bool)
    rs = lambda a, b: stats.mannwhitneyu(a, b, alternative="two-sided", method="asymptotic").pvalue
    rows = {}
    for name, a, b, paired in (("older-younger pre", pre[~o], pre[o], False),
                               ("older-younger post", post[~o], post[o], False),
                               ("post-pre younger", pre[~o], post[~o], True),
                               ("post-pre older", pre[o], post[o], True)):
        rows[name] = {"diff": b.mean() - a.mean(), "median_diff": np.median(b) - np.median(a), "p": rs(a, b),
                      "paired_p": stats.wilcoxon(b, a).pvalue if paired else np.nan}
    return rows


def edge_tests(a, b, paired=False):
    """Two-sided p and the sign of b minus a for every electrode pair (columns). Rank-sum, or signed-rank."""
    if paired:
        p = stats.wilcoxon(b, a, axis=0, method="asymptotic").pvalue
        sign = np.sign(np.median(b - a, 0))
    else:
        r = stats.mannwhitneyu(b, a, axis=0, alternative="two-sided", method="asymptotic")
        p, sign = r.pvalue, np.sign(r.statistic - len(a) * len(b) / 2)
    return np.asarray(p), np.asarray(sign)
E
cd $TMPDIR/w; cat > tstat.py <<'E'
import sys,time,types
sys.path.insert(0,'entries/yang-2025-differential')
import numpy as np,alpha_fatigue as af
exec(compile(open('stats_part.py').read(),'sp','exec'),af.__dict__)
rng=np.random.default_rng(1);n=425;o=np.r_[np.zeros(198),np.ones(227)]
X=af.design(o);true=np.array([-.8,-.25,-.3,.15])
zs=[]
for k in range(3):
    eta=X@true+rng.normal(0,.8,n)[:,None];mu=1/(1+np.exp(-eta));y=np.clip(rng.beta(mu*40,(1-mu)*40),1e-4,1-1e-4)
    t=time.time();a=af.beta_glmm(y,X);t1=time.time()-t;b=af.beta_glmm(y,X,points=15)
    print(round(t1,2),'s est',a['est'].round(3),'z',a['z'].round(3),'sd',round(a['sd'],3),'phi',round(a['phi'],1),'grad',a['gradient']);print('   AGQ15',b['est'].round(3),b['z'].round(3),round(b['sd'],3),round(b['phi'],1))
# no random effect: statsmodels
from statsmodels.othermod.betareg import BetaModel
eta=X@true;mu=1/(1+np.exp(-eta));y=rng.beta(mu*20,(1-mu)*20)
a=af.beta_glmm(y,X);m=BetaModel(y.ravel(),X.reshape(-1,4)).fit(disp=0);print(a['est'],a['z'],a['sd']);print(m.params,m.tvalues)
E
OMP_NUM_THREADS=1 timeout 250 v/bin/python tstat.py
```

```
{'offset': 6.039678979163909e-09, 'exponent': 8.421235264677307e-09, 'r2': 3.727304020983979e-10, 'low_ratio': 9.361430963750195e-09, 'low_peaks': 4.579979440144655e-08, 'low_log': 2.605786697529311e-09, 'high_ratio': 2.5353311450260207e-08, 'high_peaks': 4.978379841702463e-08, 'high_log': 2.881118676967276e-09}
proportional [0.24995031 0.25799917 0.25376523] 0.033753156661987305
absolute [0.22305006 0.21012936 0.20764746] 0.11149764060974121
[np.float64(0.2200760287316058), np.float64(0.20310593789725595)] (0.22007602863164638, 0.2056397984027781, 0.2031059380268442)
[np.float64(0.23742636385295632), np.float64(0.23498834267369173)] (0.23742636396639497, 0.23795615893437777, 0.23498834256403137)
[np.float64(0.2473925506715999), np.float64(0.2568850617193987)] (0.24739255086322826, 0.2607947175375565, 0.25688506174012843)
[np.float64(0.2556270058201639), np.float64(0.26256385194653536)] (0.25562700607830935, 0.26707091946543327, 0.26256385178721686)
[np.float64(0.26326874497272956), np.float64(0.273160932272291)] (0.26326874522167476, 0.27874678390894303, 0.27316093199400543)
[np.float64(0.2701698825562014), np.float64(0.2803762820688397)] (0.2701698826997748, 0.28636795166653306, 0.28037628189824143)
0 120 120 total 355 failed [] mem 1234
Sat Jan  2 04:46:51 UTC 2027
Shell cwd was reset to
```

```
0.34 s est [-0.85  -0.233 -0.359  0.19 ] z [-14.733  -6.39   -4.522   3.721] sd 0.729 phi 39.3 grad 0.0007781982421875
   AGQ15 [-0.851 -0.233 -0.36   0.19 ] [-14.671  -6.36   -4.5     3.704] 0.732 39.0
0.33 s est [-0.807 -0.251 -0.239  0.123] z [-12.868  -7.239  -2.774   2.551] sd 0.812 phi 43.9 grad 0.00057220458984375
   AGQ15 [-0.808 -0.251 -0.239  0.123] [-12.825  -7.199  -2.764   2.537] 0.816 43.4
0.34 s est [-0.921 -0.227 -0.225  0.113] z [-14.619  -6.497  -2.612   2.327] sd 0.813 phi 44.5 grad 0.0001678466796875
   AGQ15 [-0.922 -0.227 -0.226  0.113] [-14.566  -6.461  -2.603   2.314] 0.817 44.1
[-0.80077231 -0.1810394  -0.30820724  0.07538192] [-24.18853309  -3.8937716   -6.63789383   1.1543153 ] 0.09421399010853145
[-0.7993111  -0.18016914 -0.30773814  0.07504665  3.01855878] [-24.27710901  -3.81241045  -6.64981014   1.13059401  63.34209821]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/stats_part.py >> entries/yang-2025-differential/alpha_fatigue.py; cd $TMPDIR/w; timeout 1200 v/bin/python full.py 120 310 2>&1 | grep total; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/an.py <<'E'
import sys,glob,pickle,itertools,time
sys.path.insert(0,'entries/yang-2025-differential')
import numpy as np,pandas as pd,alpha_fatigue as af
R=[r for g in sorted(glob.glob('R*.pkl')) for r in pickle.load(open(g,'rb'))]
by={(r['participant'],r['acq']):r for r in R};p=pickle.load(open('p.pkl','rb')).set_index('participant_id')
S=sorted({s for s,_ in by if (s,'pre') in by and (s,'post') in by})
ok=[s for s in S if all('failed' not in by[s,a] and by[s,a]['ica']['window_s']>=60 for a in('pre','post'))]
print('n',len(S),'kept',len(ok),'dropped',[(s,int(p.age[s]),[(by[s,a]['seconds'],by[s,a]['ica']['window_s']) for a in('pre','post')]) for s in S if s not in ok])
o=np.array([p.age[s]>50 for s in ok]);print('Y',(~o).sum(),'O',o.sum())
lab=by[ok[0],'pre']['labels']+['FCz']
idx={r:[lab.index(c) for c in cs if c in lab] for r,cs in af.REGIONS.items()};print({r:(len(v),[c for c in af.REGIONS[r] if c not in lab]) for r,v in idx.items()})
def reg(pipe,key,r): return np.array([[np.nanmean(by[s,a][pipe][key][idx[r]]) for a in('pre','post')] for s in ok])
def show(y,sc):
    g=af.glmm(y[:,0],y[:,1],o,sc);h=af.post_hoc(y[:,0],y[:,1],o)
    return ' '.join(f"{t}:{g[t][1]:6.2f}" for t in af.TERMS)+' | '+' '.join(f"{v['diff']:+.3f}(p4={min(1,4*v['p']):.3g}"+(f",pair={v['paired_p']:.2g})" if v['paired_p']==v['paired_p'] else ')') for v in h.values())
t=time.time()
for pipe,D in (('ica','windows'),('ica','samples'),('noica','windows')):
  for m in ['low_ratio','low_peaks','low_log','high_ratio','high_peaks','high_log','offset','exponent']:
    for r in af.REGIONS:
        y=reg(pipe,f'{D}|{m}',r);print(f'{pipe:5s} {D:7s} {m:10s} {r:9s}',show(y,'a'))
print(time.time()-t)
for D,Sg in itertools.product(('windows','samples'),('6s','pieces')):
  for b in af.BANDS:
    W=np.array([[by[s,a]['ica'][f'{D}|{Sg}|{b}|wpli'] for a in('pre','post')] for s in ok])
    iu=np.triu_indices(65,1);k=iu[1]<64;W=W[:,:,k]
    print(D,Sg,b,'mean wPLI Ypre Ypost Opre Opost',*[W[g][:,a].mean().round(3) for g in(~o,o) for a in(0,1)])
    for nm,A,B,pr in(('Ypost-pre',W[~o,0],W[~o,1],0),('Opost-pre',W[o,0],W[o,1],0),('O-Y pre',W[~o,0],W[o,0],0),('O-Y post',W[~o,1],W[o,1],0),('Y paired',W[~o,0],W[~o,1],1),('O paired',W[o,0],W[o,1],1)):
        pv,sg=af.edge_tests(A,B,pr);q=pv<.05/2016;q2=pv<.05/8064;print('    ',nm,'dec',(q&(sg<0)).sum(),'inc',(q&(sg>0)).sum(),'| /4:',(q2&(sg<0)).sum(),(q2&(sg>0)).sum(),'| unc',((pv<.05)&(sg<0)).sum(),((pv<.05)&(sg>0)).sum())
    for kind in('proportional','absolute'):
        E=np.array([[by[s,a]['ica'][f'{D}|{Sg}|{b}|{kind}'][:3] for a in('pre','post')] for s in ok])
        for e,nm in enumerate(('Eglob','Eloc8','Eloc2')):
            print('   ',kind[:4],nm,E[:,:,e].mean().round(3),show(E[:,:,e],None))
E
echo ok
```

```
120 310 190 total 563 failed [] mem 1310
Sat Jan  2 04:56:31 UTC 2027
Shell cwd was reset to
```

```
ok
```

**Agent**

155 of 433 participants are processed, at about 3 s per recording, so the rest should take about 28 min. While the next part runs I'll test the analysis script on those already done.

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 1200 v/bin/python full.py 310 590 2>&1 | grep total; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; OMP_NUM_THREADS=1 timeout 900 v/bin/python an.py > an1.txt 2>&1; cut -c1-260 an1.txt
```

```
310 590 280 total 841 failed [] mem 1364
Sat Jan  2 05:10:38 UTC 2027
Shell cwd was reset to
```

```
entries/yang-2025-differential/alpha_fatigue.py:555: RuntimeWarning: invalid value encountered in log
  return -(f - 0.5 * np.log(-h)).sum()
entries/yang-2025-differential/alpha_fatigue.py:535: RuntimeWarning: overflow encountered in exp
  beta, sd, phi = par[:k], np.exp(par[k]), np.exp(par[k + 1])
entries/yang-2025-differential/alpha_fatigue.py:517: RuntimeWarning: invalid value encountered in subtract
  ll = special.gammaln(phi) - special.gammaln(a) - special.gammaln(b) + (a - 1) * y1 + (b - 1) * y2
entries/yang-2025-differential/alpha_fatigue.py:518: RuntimeWarning: invalid value encountered in add
  g = phi * (y1 - y2 - special.digamma(a) + special.digamma(b))
entries/yang-2025-differential/alpha_fatigue.py:519: RuntimeWarning: invalid value encountered in multiply
  h = -phi ** 2 * (special.polygamma(1, a) + special.polygamma(1, b))
entries/yang-2025-differential/alpha_fatigue.py:519: RuntimeWarning: overflow encountered in scalar power
  h = -phi ** 2 * (special.polygamma(1, a) + special.polygamma(1, b))
entries/yang-2025-differential/alpha_fatigue.py:535: RuntimeWarning: overflow encountered in exp
  beta, sd, phi = par[:k], np.exp(par[k]), np.exp(par[k + 1])
entries/yang-2025-differential/alpha_fatigue.py:539: RuntimeWarning: overflow encountered in scalar power
  return ll.sum(1) - b ** 2 / 2, sd * g.sum(1) - b, sd ** 2 * h.sum(1) - 1
entries/yang-2025-differential/alpha_fatigue.py:535: RuntimeWarning: overflow encountered in exp
  beta, sd, phi = par[:k], np.exp(par[k]), np.exp(par[k + 1])
n 295 kept 281 dropped [('sub-079', 33, [(183.0, 0.0), (187.0, 186.0)]), ('sub-104', 63, [(187.0, 6.0), (191.0, 174.0)]), ('sub-115', 59, [(183.0, 36.0), (195.0, 78.0)]), ('sub-178', 30, [(183.0, 156.0), (186.0, 54.0)]), ('sub-185', 31, [(228.0, 18.0), (195.0,
Y 131 O 150
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/yang-2025-differential/alpha_fatigue.py';s=open(p).read()
s=s.replace('''        beta, sd, phi = par[:k], np.exp(par[k]), np.exp(par[k + 1])
''','''        # the spread and precision are kept within e^-8 to e^4 and e^-3 to e^12, which no fit here reaches
        beta, sd, phi = par[:k], np.exp(np.clip(par[k], -8, 4)), np.exp(np.clip(par[k + 1], -3, 12))
''')
s=s.replace('''    mu = np.clip(special.expit(eta), 1e-12, 1 - 1e-12)''','''    mu = np.clip(special.expit(eta), 1e-10, 1 - 1e-10)''')
s=s.replace('''        if points == 1:
            return -(f - 0.5 * np.log(-h)).sum()''','''        h = np.minimum(h, -1e-3)
        if points == 1:
            return -(f - 0.5 * np.log(-h)).sum()''')
s=s.replace('''    last = {"b": np.zeros(n)}
''','''    last = {"b": np.zeros(n)}
    grow = 5.0                                        # longest Newton step, in standard deviations
''').replace("step = -g / np.minimum(h, -1e-3)","step = np.clip(-g / np.minimum(h, -1e-3), -grow, grow)")
open(p,'w').write(s)
E
cd $TMPDIR/w; python3 - <<'E'
s=open('an.py').read()
s=s.replace("t=time.time()\nfor pipe","t=time.time()\npart=sys.argv[1]\nfor pipe").replace("(('ica','windows'),('ica','samples'),('noica','windows'))","(('ica','windows'),('ica','samples'),('noica','windows')) if part=='s' else ()")
s=s.replace("for D,Sg in itertools.product(('windows','samples'),('6s','pieces')):","for D,Sg in itertools.product(('windows','samples'),('6s','pieces')) if part=='c' else ():")
open('an.py','w').write(s)
E
timeout 1200 v/bin/python full.py 590 720 2>&1 | grep total; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sleep 2; (OMP_NUM_THREADS=1 timeout 900 v/bin/python an.py s > an_s.txt 2>&1)& (OMP_NUM_THREADS=1 timeout 900 v/bin/python an.py c > an_c.txt 2>&1)& wait; cut -c1-230 an_s.txt; cut -c1-230 an_c.txt
```

```
590 720 130 total 388 failed [] mem 1259
Sat Jan  2 05:17:54 UTC 2027
Shell cwd was reset to
```

```
n 360 kept 346 dropped [('sub-079', 33, [(183.0, 0.0), (187.0, 186.0)]), ('sub-104', 63, [(187.0, 6.0), (191.0, 174.0)]), ('sub-115', 59, [(183.0, 36.0), (195.0, 78.0)]), ('sub-178', 30, [(183.0, 156.0), (186.0, 54.0)]), ('sub-185
Y 164 O 182
{'frontal': (15, ['Fpz', 'AFz']), 'middle': (27, []), 'occipital': (17, ['P9', 'P10', 'Iz'])}
ica   windows low_ratio  frontal   task:  6.86 age: -2.05 interaction: -1.69 | -1.601(p4=0.111) -2.528(p4=0.0386) +1.971(p4=0.249,pair=1.2e-08) +1.044(p4=0.405,pair=5.4e-07)
ica   windows low_ratio  middle    task:  8.41 age: -2.51 interaction: -2.28 | -1.708(p4=0.0295) -2.697(p4=0.00773) +2.020(p4=0.128,pair=1.8e-11) +1.030(p4=0.238,pair=2.2e-09)
ica   windows low_ratio  occipital task:  5.41 age: -1.49 interaction: -1.16 | -1.708(p4=0.262) -2.992(p4=0.172) +3.169(p4=0.387,pair=2.3e-06) +1.885(p4=0.572,pair=5.4e-07)
ica   windows low_peaks  frontal   task:  6.63 age: -2.01 interaction: -1.55 | -1.409(p4=0.115) -2.239(p4=0.0409) +1.764(p4=0.261,pair=1.7e-08) +0.934(p4=0.424,pair=1.3e-06)
ica   windows low_peaks  middle    task:  8.28 age: -2.56 interaction: -1.87 | -1.548(p4=0.0282) -2.330(p4=0.00822) +1.753(p4=0.139,pair=2.9e-11) +0.971(p4=0.227,pair=2e-09)
ica   windows low_peaks  occipital task:  5.24 age: -1.58 interaction: -0.98 | -1.585(p4=0.243) -2.628(p4=0.171) +2.732(p4=0.416,pair=1.7e-06) +1.689(p4=0.605,pair=3.8e-06)
ica   windows low_log    frontal   task:  8.26 age: -2.22 interaction: -1.26 | -0.090(p4=0.16) -0.115(p4=0.0424) +0.103(p4=0.0948,pair=1.3e-12) +0.079(p4=0.24,pair=2e-11)
ica   windows low_log    middle    task:  9.91 age: -2.75 interaction: -1.67 | -0.101(p4=0.0539) -0.130(p4=0.00816) +0.111(p4=0.0303,pair=9e-16) +0.083(p4=0.141,pair=1.1e-14)
ica   windows low_log    occipital task:  7.81 age: -1.95 interaction: -0.53 | -0.098(p4=0.217) -0.112(p4=0.11) +0.107(p4=0.107,pair=2.9e-12) +0.094(p4=0.267,pair=1.6e-13)
ica   windows high_ratio frontal   task:  0.33 age: -6.04 interaction: -1.73 | -2.760(p4=4.84e-09) -3
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 1200 v/bin/python full.py 720 900 2>&1 | grep total; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > order.py <<'E'
import sys,json,urllib.request,numpy as np,pickle,time
sys.path.insert(0,'entries/yang-2025-differential')
import alpha_fatigue as af
from concurrent.futures import ThreadPoolExecutor
def ids(tag):
    q='{ snapshot(datasetId: "ds005385", tag: "%s") { files(recursive: true) { filename size id } } }'%tag
    d=json.loads(af._get("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode()));return {f['filename']:f['id'] for f in d['data']['snapshot']['files']}
V={t:ids(t) for t in('1.0.0','1.0.1','1.0.2','1.0.3')}
for t in V:print(t,len(V[t]),'differs from 1.0.3:',[k for k in set(V[t])|set(V['1.0.3']) if V[t].get(k)!=V['1.0.3'].get(k)][:10])
f=af.list_files();p=pickle.load(open('p.pkl','rb'));S=list(p[(p.age<=34)|(p.age>50)].participant_id)
def start(n):
    for k in range(4):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f[n]['url'],headers={'Range':'bytes=0-413695'}),timeout=60).read();break
        except Exception: time.sleep(1)
    ns=65;h=b[256:256+256*ns];o=ns*(16+80+8);pm=float(h[o+8*ns:o+8*ns+8]);hb=int(b[184:192])
    x=np.frombuffer(b[hb:hb+130000*3],'<i2').reshape(3,65,1000)[:,:64]*(pm/32767.5)
    return x.mean((0,2)),b[168:184].decode(),pm
J=[(s,a,t) for s in S for a in('pre','post') for t in('EyesClosed','EyesOpen')]
t0=time.time()
with ThreadPoolExecutor(16) as ex: O=dict(zip(J,ex.map(lambda j:start(af.name_of(j[0],j[1],'eeg.edf',task=j[2])),J)))
print(time.time()-t0);pickle.dump(O,open('order.pkl','wb'))
M={(a,t):np.array([np.median(np.abs(O[s,a,t][0])) for s in S]) for a in('pre','post') for t in('EyesClosed','EyesOpen')}
for k,v in M.items():print(k,np.percentile(v,[10,25,50,75,90]).round(0))
print('EO>EC pre',(M['pre','EyesOpen']>M['pre','EyesClosed']).mean(),'EO>EC post',(M['post','EyesOpen']>M['post','EyesClosed']).mean(),'post>pre EC',(M['post','EyesClosed']>M['pre','EyesClosed']).mean())
d=lambda s,a,b:np.median(np.abs(O[(s,)+a][0]-O[(s,)+b][0]))
E={'preEC':('pre','EyesClosed'),'preEO':('pre','EyesOpen'),'postEC':('post','EyesClosed'),'postEO':('post','EyesOpen')}
for a in E:
    print(a,[round(float(np.median([d(s,E[a],E[b]) for s in S])),0) for b in E])
# which cross pair is nearest: preEO-postEC (pre first) or postEO-preEC (post first)
A=np.array([d(s,E['preEO'],E['postEC']) for s in S]);B=np.array([d(s,E['postEO'],E['preEC']) for s in S]);print('preEO-postEC closer than postEO-preEC',(A<B).mean(),np.median(A),np.median(B))
E
timeout 400 v/bin/python order.py
```

```
720 900 146 total 434 failed [] mem 1309
Sat Jan  2 05:26:12 UTC 2027
Shell cwd was reset to
```

```
1.0.0 17543 differs from 1.0.3: ['CHANGES', 'dataset_description.json', 'README.md']
1.0.1 17543 differs from 1.0.3: ['CHANGES', 'dataset_description.json', 'README.md']
1.0.2 17543 differs from 1.0.3: ['CHANGES', 'dataset_description.json', 'README.md']
1.0.3 17543 differs from 1.0.3: []
15.658968687057495
('pre', 'EyesClosed') [146. 182. 269. 496. 859.]
('pre', 'EyesOpen') [ 335.  419.  609.  959. 1683.]
('post', 'EyesClosed') [ 168.  621. 1111. 2058. 3309.]
('post', 'EyesOpen') [ 236.  619. 1129. 2022. 3275.]
EO>EC pre 0.9676674364896074 EO>EC post 0.6397228637413395 post>pre EC 0.812933025404157
preEC [0.0, 365.0, 1312.0, 1308.0]
preEO [365.0, 0.0, 1489.0, 1511.0]
postEC [1312.0, 1489.0, 0.0, 133.0]
postEO [1308.0, 1511.0, 133.0, 0.0]
preEO-postEC closer than postEO-preEC 0.3371824480369515 1488.9147470410217 1307.5469613132932
Shell cwd was reset to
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/4a60004c2bd7a87a05ee04273008618e/dataviz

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
cd  sed -n 180,475p tools/entry.py; sed -n 485,500p tools/entry.py; sed -n 690,732p tools/entry.py; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
import os;print(os.listdir('schemas'))
print(json.dumps(s)[:7000] if s else '')
E
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/bc18pyg5g.txt

Preview (first 2KB):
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
    for name in sorted(set(listed) - set(present)):
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -m14 "slot\|surface" /tmp/claude-1001/bundled-skills/2.1.354/4a60004c2bd7a87a05ee04273008618e/dataviz/references/palette.md | cut -c1-200; cd  sed -n 215,500p tools/entry.py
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
            name = re.split(r"[=<>!~\[ ;]", line.strip(), maxsplit=1)[0].lower().replace("_", "-")
            if name and not name.startswith("#") and name not in pinned:
                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")

    # Datasets are related as <archive>:<id>/<version> (docs/archives/<archive>.md); papers as doi:, entries as entry:.
    used = [r["id"].split(":", 1)[1].partition("/")
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 690,731p tools/entry.py; ls schemas; python3 - <<'E'
import json,glob
s=json.load(open([g for g in glob.glob('schemas/*') if 'attempt' in g][0]))
d=s.get('$defs',{});print(s['required'],list(s['properties']));print(json.dumps(s['properties'].get('findings'))[:3500]);print(json.dumps(s['properties'].get('outcomes'))[:4000]);print(json.dumps(s['properties']['provenance'])[:1500])
E
python3 - <<'E'
import json
s=json.load(open('schemas/entry.schema.json'));print(json.dumps(s)[:3500])
E
```

```
def strip_conclusions(nb):
    """The notebook without the author's conclusions, for a verifier's first round."""
    kept = []
    for cell in nb.cells:
        text = cell.source.lstrip()
        if cell.cell_type == "markdown" and text.startswith("## Summary"):
            break
        if cell.cell_type == "markdown" and text.startswith("**Result:"):
            continue
        kept.append(cell)
    nb.cells = kept
    return nb


def handover(entry_dir: Path, output_dir: Path) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    target = output_dir / "handover"
    target.mkdir(parents=True, exist_ok=True)
    for notebook in entry["notebooks"]:
        executed = output_dir / notebook["path"]
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/yang-2025-differential/alpha_fatigue.py';s=open(p).read()
s=s.replace('''def remove_components(x, labels, keep, seed):
    """Extended-infomax ICA (Picard's solver) and ICLabel; eye and muscle components removed.''','''def remove_components(x, labels, keep):
    """Extended-infomax ICA (Picard's solver) and ICLabel; eye and muscle components removed. The start is
    the identity, as in EEGLAB's runica, so no random number is drawn.''')
s=s.replace('''fit_params=dict(ortho=False, extended=True, tol=1e-3),
                  max_iter=500, random_state=seed)''','''max_iter=500,
                  fit_params=dict(ortho=False, extended=True, tol=1e-3, w_init=np.eye(len(x))))''')
s=s.replace('''    seed = zlib.crc32(f"{PAPER_KEY}/{sub}/{acq}".encode()) % 2 ** 31
''','').replace('remove_components(x, info["labels"], keep, seed)','remove_components(x, info["labels"], keep)').replace('PAPER_KEY = "yang-2025-differential"\n','')
s=s.replace('''    if scaling:
        y = to_unit''','''    y = np.clip(y, 1e-3, 1 - 1e-3) if not scaling else y   # an efficiency of exactly 0 has no beta density
    if scaling:
        y = to_unit''')
open(p,'w').write(s)
E
cd $TMPDIR/w; sed -i "s/^o=np.array/NI=[s for s in ok if all(by[s,a]['noica']['window_s']>=60 for a in('pre','post'))];print('noica ok',len(NI))\nif part=='n': ok=NI\no=np.array/; s/^R=\[r/part=sys.argv[1]\nR=[r/" an.py
sed -i "s/(('ica','windows'),('ica','samples'),('noica','windows')) if part=='s' else ()/{'s':(('ica','windows'),('ica','samples')),'n':(('noica','windows'),)}.get(part,())/" an.py
cat > facts.py <<'E'
import glob,pickle,numpy as np,pandas as pd,collections
R=[r for g in glob.glob('R*.pkl') for r in pickle.load(open(g,'rb'))];print(len(R))
d=pd.DataFrame([{k:r[k] for k in('participant','acq','seconds','uv_per_bit','lattice','padded_ms','railed','flat','gross_s','n_eye','n_muscle','ica_iter')}|dict(win=r['ica']['window_s'],nwin=r['noica']['window_s'],sd=np.median(r['sd_raw'])) for r in R])
d['ratio']=d.lattice/np.sinc(d.uv_per_bit/.5);d['pmax']=d.uv_per_bit*32768
print(d.describe().round(3).to_string());print(d.sort_values('ratio').head(8).to_string())
print(d.groupby('acq')[['pmax','win','nwin','n_eye','n_muscle','sd']].median())
print(d[d.railed>0].to_string());print((d.ica_iter>=500).sum(),collections.Counter(r['digest'] for r in R).most_common(2),{tuple(r['labels']) for r in R}.__len__())
print(d[d.win<90].to_string())
E
v/bin/python facts.py
for k in s c n; do (OMP_NUM_THREADS=1 timeout 900 v/bin/python an.py $k > an_$k.txt 2>&1)& done; wait; date -u; grep -v Warn an_s.txt | grep -v "high_ratio\|peaks" | cut -c1-235|grep "windows\|kept\|^Y"; grep "^noica" an_n.txt | cut -c1-235; grep -v Warn an_c.txt | grep -v "Eloc2"|cut -c1-210 | tail -n +5
```

```
866
       seconds  uv_per_bit  lattice  padded_ms   railed   flat  gross_s    n_eye  n_muscle  ica_iter      win     nwin       sd      ratio       pmax
count  866.000     866.000  866.000    866.000  866.000  866.0  866.000  866.000   866.000   866.000  866.000  866.000  866.000    866.000    866.000
mean   188.105       0.195    0.742    479.076    0.003    0.0    0.067    2.368     0.291    78.964  168.014  156.991   11.365    831.158   6404.269
std     11.937       0.113    0.238    294.917    0.059    0.0    0.790    2.121     0.635    14.953   30.171   37.347   41.005   7323.407   3691.228
min     60.000       0.023    0.109      0.000    0.000    0.0    0.000    0.000     0.000    49.000    0.000    0.000    3.443      0.966    748.511
25%    183.000       0.102    0.574    240.000    0.000    0.0    0.000    1.000     0.000    68.000  162.000  150.000    5.763      1.000   3357.176
50%    184.000       0.167    0.837    480.000    0.000    0.0    0.000    2.000     0.000    77.000  174.000  168.000    7.229      1.000   5478.584
75%    188.000       0.280    0.935    720.000    0.000    0.0    0.000    3.000     0.000    88.000  180.000  180.000    8.813      1.001   9165.265
max    277.000       0.500    1.000    960.000    1.000    0.0   20.000   17.000     4.000   151.000  270.000  264.000  875.069  65533.875  16383.750
    participant   acq  seconds  uv_per_bit   lattice  padded_ms  railed  flat  gross_s  n_eye  n_muscle  ica_iter    win   nwin        sd     ratio          pmax
532     sub-173   pre    182.0    0.443839  0.119708        360       0     0      0.0      1         0        84  180.0  144.0  6.974556  0.965977  14543.721920
113     sub-292  post    187.0    0.438422  0.133383        240       0     0      0.0      1         0        92  174.0  174.0  6.744369  0.973773  14366.219211
841     sub-593  post    184.0    0.367041  0.313569        320       0     0      0.0      3         0        90  180.0  180.0  8.034888  0.975157  12027.18352
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import glob,pickle,collections
R=[r for g in glob.glob('R*.pkl') for r in pickle.load(open(g,'rb'))]
c=collections.defaultdict(list)
for r in R:c[tuple(r['labels'])].append((r['participant'],r['acq']))
k=list(c);print([len(c[x]) for x in k],c[min(k,key=lambda x:len(c[x]))][:6]);a,b=k
print(set(a)^set(b),[(i,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y])
import json
T=json.load(open('side.json'));d=collections.Counter(tuple(l.split('\t')[0] for l in t.strip().split('\n')[1:]) for n,t in T.items() if n.endswith('channels.tsv'));print([(v,set(q)^set(a),q==a,q==b) for q,v in d.items()])
odd=[x for x in k if len(c[x])<100]
for s in c[odd[0]][:3]: 
    t=T[f'{s[0]}/ses-1/eeg/{s[0]}_ses-1_task-EyesClosed_acq-{s[1]}_channels.tsv'];q=tuple(l.split('\t')[0] for l in t.strip().split('\n')[1:]);print(s,'tsv equals own edf header',q==odd[0])
E
```

```
[864, 2] [('sub-075', 'pre'), ('sub-075', 'post')]
set() [(0, 'Fp1', 'Fp2'), (1, 'Fp2', 'Fp1')]
[(1214, set(), True, False), (2, set(), False, True)]
('sub-075', 'pre') tsv equals own edf header True
('sub-075', 'post') tsv equals own edf header True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/yang-2025-differential/alpha_fatigue.py';s=open(p).read()
s=s.replace('''# ---------------------------------------------------------------- preprocessing (M2)
''','''# The 64 recorded electrodes in the order of the files. One participant's files list Fp2 before Fp1.
ELECTRODES = ("Fp1 Fp2 F7 F3 Fz F4 F8 FC5 FC1 FC2 FC6 T7 C3 Cz C4 T8 TP9 CP5 CP1 CP2 CP6 TP10 P7 P3 Pz P4 P8 PO9 "
              "O1 Oz O2 PO10 AF7 AF3 AF4 AF8 F5 F1 F2 F6 FT9 FT7 FC3 FC4 FT8 FT10 C5 C1 C2 C6 TP7 CP3 CPz CP4 TP8 "
              "P5 P1 P2 P6 PO7 PO3 POz PO4 PO8").split()
CHANNELS = ELECTRODES + ["FCz"]      # the reference, restored (M2)


def region_index(extra=False):
    return {r: [CHANNELS.index(c) for c in cs + (EXTRA[r] if extra else []) if c in CHANNELS]
            for r, cs in REGIONS.items()}


# ---------------------------------------------------------------- preprocessing (M2)
''',1)
s=s.replace('''    return {"x": x, "padded": padded, "labels": [field["label"][i] for i in eeg],''','''    labels = [field["label"][i] for i in eeg]
    if labels != ELECTRODES:
        x = x[[labels.index(c) for c in ELECTRODES]]
    return {"x": x, "padded": padded, "labels": list(ELECTRODES), "stored_labels": labels,''')
s=s.replace('''"labels": edf["labels"], "padded_ms"''','''"labels": edf["labels"], "stored_labels": edf["stored_labels"], "padded_ms"''')
s=s.replace('''def process_all(jobs''','''def offsets(url):
    """Mean of each electrode over the first 3 s of a recording, in uV, from a partial read of the file."""
    for k in range(5):
        try:
            request = urllib.request.Request(url, headers={"Range": "bytes=0-413695"})
            with urllib.request.urlopen(request, timeout=60) as r:
                b = r.read(413696)
            break
        except Exception:
            if k == 4:
                raise
            time.sleep(1 + k)
    ns, hb = int(b[252:256]), int(b[184:192])
    at = 256 + ns * (16 + 80 + 8 + 8)                     # the physical maximum of the first signal
    x = np.frombuffer(b[hb:hb + 2 * 3 * ns * 1000], "<i2").reshape(3, ns, 1000)[:, :64]
    return x.mean((0, 2)) * float(b[at:at + 8]) / 32767.5


def alpha_power(url):
    """Mean 8 to 13 Hz power (uV^2/Hz) over the occipital electrodes, average reference, no cleaning."""
    x, _ = filtered(read_edf(url))
    y = average_reference(x)[region_index()["occipital"]]
    f, p = signal.welch(y, FS, "hamming", WIN)
    return float(np.median(p[:, (f >= 8) & (f <= 13)].mean(1)))


def process_all(jobs''')
open(p,'w').write(s)
E
cat > entries/yang-2025-differential/requirements.in <<'E'
fooof
matplotlib
mne
mne-icalabel
numba
numpy
onnxruntime
pandas
python-picard
scikit-learn
scipy
E
cat > entries/yang-2025-differential/entry.yaml <<'E'
schema_version: 1
name: yang-2025-differential
type: reproduction
title: Aging, mental fatigue and alpha oscillations in resting EEG (Yang et al. 2025)
description: Tests the findings of Yang et al. (2025) on OpenNeuro ds005385, the resting EEG of the
  Dortmund Vital Study, in younger (20 to 34) and older (51 to 70) adults with eyes closed before and
  after a 2 h task block. It computes 1/f-corrected low and high alpha power, the aperiodic offset and
  exponent, wPLI and network efficiency, and repeats the paper's mixed models and post hoc tests under
  each reading of the methods the paper leaves open.
license: Apache-2.0
notebooks:
- path: reproduce_yang_2025_differential.ipynb
  title: Reproducing Yang et al. (2025) from ds005385
  runtime_minutes: 50
helpers:
- alpha_fatigue.py
related:
- id: openneuro:ds005385/1.0.3
  relation: uses_data
- id: doi:10.3390/brainsci15060546
  relation: reproduces
E
(python tools/entry.py lock entries/yang-2025-differential 2>&1 | tail -3); grep python: entries/yang-2025-differential/entry.yaml; grep -E "^(numpy|scipy|fooof|mne|onnxruntime|numba|torch)" entries/yang-2025-differential/requirements.lock.txt
sed -n 18,30p /tmp/claude-1001/bundled-skills/2.1.354/4a60004c2bd7a87a05ee04273008618e/dataviz/references/palette.md; sed -n 52,62p /tmp/claude-1001/bundled-skills/2.1.354/4a60004c2bd7a87a05ee04273008618e/dataviz/references/palette.md
```

```
wrote yang-2025-differential/requirements.lock.txt (Python 3.13, with hashes)
python: "3.13"
fooof==1.1.1 \
mne==1.13.2 \
mne-icalabel==0.10.0 \
numba==0.68.1 \
numpy==2.5.5 \
onnxruntime==1.32.0 \
scipy==1.18.1 \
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
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'E'
import sys,yaml,nbformat as nbf,textwrap
ROOT=''
DEV=len(sys.argv)>1
C=yaml.safe_load(open(ROOT+'claims/yang-2025-differential.yaml'))['claims']
exec(open('texts.py').read())   # HEADER, RESULT{}, SUMMARY, CHECK texts
cells=[]
def md(t):cells.append(nbf.v4.new_markdown_cell(t.strip()))
def code(t,*tags):
    c=nbf.v4.new_code_cell(textwrap.dedent(t).strip());c.metadata['tags']=list(tags) if tags else []
    if not tags:c.metadata={}
    cells.append(c)
md(HEADER+'\n\n| Claim | Source | Status |\n|---|---|---|\n'+'\n'.join(f"| {c['id']} | {c['source']} | tested |" for c in C))
code('''
import itertools
import json
import time
import warnings
from functools import lru_cache

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import alpha_fatigue as af

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 230, "display.max_columns", 40, "display.max_rows", 200, "display.precision", 3)
BLUE, ORANGE, INK, GREY = "#257de0", "#f47230", "#191919", "#8a8a8a"
COLOR = {"younger": BLUE, "older": ORANGE}
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GREY,
                     "axes.titlesize": 9, "legend.frameon": False, "figure.constrained_layout.use": True})

files = af.list_files()
people = af.groups(files)
study = people[people.group != "middle-aged"].reset_index(drop=True)
acqs = ("pre", "post")
sidecars = af.read_text(files, [af.name_of(s, a, k) for s in study.participant_id for a in acqs
                                for k in ("events.tsv", "eeg.json", "channels.tsv")])
cuts = {(s, a): af.breaks(sidecars[af.name_of(s, a, "events.tsv")]) for s in study.participant_id for a in acqs}
print(f"{af.DATASET} snapshot {af.TAG}: {len(files)} files, {len(people)} participants; {len(study)} in the two age groups")
print("Identifier (start of the MD5) of each eyes-closed EDF file read, pre/post, by participant number:")
ids = [f"{s[4:]}:" + "/".join(files[af.name_of(s, a, 'eeg.edf')]["id"].split("--")[1][:7] for a in acqs) for s in study.participant_id]
print("\\n".join("  ".join(ids[i:i + 9]) for i in range(0, len(ids), 9)))
''')
if DEV: code('''
import glob, pickle, os
records = [r for g in glob.glob(os.environ["DEVDIR"] + "/R*.pkl") for r in pickle.load(open(g, "rb"))]
for r in records: r.setdefault("stored_labels", r["labels"])
''')
else: code('''
# Every eyes-closed recording of session 1 in the two groups: read into memory, cleaned, measured, dropped.
started = time.time()
records = af.process_all([(s, a, files[af.name_of(s, a, "eeg.edf")]["url"], cuts[s, a], True)
                          for s in study.participant_id for a in acqs])
print(f"{len(records)} recordings in {(time.time() - started) / 60:.0f} min; failed: "
      f"{[(r['participant'], r['acq'], r['failed']) for r in records if 'failed' in r]}")
''')
md('## Data check\n\nEach check of the description against the values is stated under its output.')
code('''
by = {(r["participant"], r["acq"]): r for r in records if "failed" not in r}
info = pd.DataFrame([{k: r[k] for k in ("participant", "acq", "seconds", "fs", "uv_per_bit", "lattice", "one_scale",
                                        "padded_ms", "railed", "flat", "gross_s", "n_eye", "n_muscle", "ica_iter")}
                     | {"clean_s": r["ica"]["window_s"], "clean_s_noica": r["noica"]["window_s"],
                        "units": "/".join(r["units"])} for r in by.values()])
info["expected"] = np.sinc(info.uv_per_bit / 0.5)      # lattice value after rounding to the file's own bits
info = info.merge(study[["participant_id", "group", "age", "sex"]], left_on="participant", right_on="participant_id")
print("Participants in the files, by the paper's age groups, and the paper's numbers after its exclusions:")
print(study.groupby("group").agg(n=("age", "size"), age_mean=("age", "mean"), age_sd=("age", "std"), youngest=("age", "min"),
                                 oldest=("age", "max"), female=("sex", lambda s: (s == "F").mean())).round(3).to_string())
print("paper: younger 198, 27.12 (3.92), 66.67% female; older 227, 59.52 (5.75), 58.15% female; 11 excluded")
print("\\nRecordings per group and time:"); print(pd.crosstab(info.group, info.acq).to_string())
print("\\nSampling rate (Hz):", info.fs.unique(), " units:", info.units.unique(), " one scale for all channels of a file:", info.one_scale.all())
print("Electrode orders in the files:", pd.Series([" ".join(r["stored_labels"][:3]) for r in by.values()]).value_counts().to_dict())
print("channels.tsv lists the same electrodes in the same order as its EDF file:",
      all([l.split("\\t")[0] for l in sidecars[af.name_of(*k, "channels.tsv")].strip().split("\\n")[1:]] == r["stored_labels"] for k, r in by.items()))
declared = [json.loads(sidecars[af.name_of(*k, "eeg.json")]) for k in by]
print("eeg.json: duration equals the file's:", all(d["RecordingDuration"] == r["seconds"] for d, r in zip(declared, by.values())),
      " reference:", {d["EEGReference"] for d in declared}, " rate:", {d["SamplingFrequency"] for d in declared})
print("\\nRanges:"); print(info[["seconds", "uv_per_bit", "padded_ms", "gross_s", "n_eye", "n_muscle", "ica_iter", "clean_s", "clean_s_noica"]].describe().loc[["min", "25%", "50%", "75%", "max"]].round(3).to_string())
print("\\nRecordings with flat channels:", int((info.flat > 0).sum()), "; with a channel at the amplifier's limit for over 1% of the time:",
      info[info.railed > 0][["participant", "acq", "railed"]].values.tolist())
same = pd.Series([r["digest"] for r in by.values()]).duplicated().sum()
md5 = pd.Series([v["id"] for n, v in files.items() if n.endswith(".edf")])
print("Recordings deposited twice: identical EDF files among all", len(md5), ":", int(md5.duplicated().sum()), "; identical samples among those read:", int(same))
''','sanity')
md(CHECK1)
code('''
# Participants kept: at least 60 s of clean 6 s windows in both recordings (an assumption; the paper names no rule).
clean = info.pivot(index="participant", columns="acq", values="clean_s")
dropped = clean[(clean < af.MIN_CLEAN_S).any(axis=1)].join(study.set_index("participant_id")[["group", "age"]])
print("Dropped for too little clean data (s of clean 6 s windows):"); print(dropped.to_string())
kept = [s for s in study.participant_id if s in clean.index and s not in dropped.index]
older = (study.set_index("participant_id").loc[kept, "group"] == "older").to_numpy()
print(f"\\nKept: {(~older).sum()} younger and {older.sum()} older (paper: 198 and 227)")
for limit in (30, 60, 90, 120):
    ok = clean[(clean >= limit).all(axis=1)].index
    g = study.set_index("participant_id").loc[ok, "group"].value_counts()
    print(f"  with a limit of {limit} s: {g['younger']} younger, {g['older']} older")
kept_noica = [s for s in kept if all(by[s, a]["noica"]["window_s"] >= af.MIN_CLEAN_S for a in acqs)]
print("Of these, with enough clean data when no component is removed:", len(kept_noica))

# Eyes closed against eyes open: alpha should be higher with the eyes closed.
from concurrent.futures import ThreadPoolExecutor
some = kept[::18]
jobs = [(s, a, t) for s in some for a in acqs for t in ("EyesClosed", "EyesOpen")]
with ThreadPoolExecutor(3) as ex:
    power = dict(zip(jobs, ex.map(lambda j: af.alpha_power(files[af.name_of(j[0], j[1], "eeg.edf", task=j[2])]["url"]), jobs)))
for a in acqs:
    r = np.array([power[s, a, "EyesClosed"] / power[s, a, "EyesOpen"] for s in some])
    print(f"Occipital alpha power, eyes closed over eyes open, {a}: median ratio {np.median(r):.2f}, above 1 in {(r > 1).sum()} of {len(r)} participants")
''','sanity')
md(CHECK2)
code('''
# Which recording came first? The amplifier is DC-coupled, so electrode offsets drift over a session.
starts = [(s, a, t) for s in study.participant_id for a in acqs for t in ("EyesClosed", "EyesOpen")]
with ThreadPoolExecutor(16) as ex:
    off = dict(zip(starts, ex.map(lambda j: af.offsets(files[af.name_of(j[0], j[1], "eeg.edf", task=j[2])]["url"]), starts)))
order = [("pre", "EyesClosed"), ("pre", "EyesOpen"), ("post", "EyesClosed"), ("post", "EyesOpen")]
size = pd.DataFrame({f"{a} {t}": [np.median(np.abs(off[s, a, t])) for s in study.participant_id] for a, t in order})
print("Median absolute electrode offset at the start of each recording (uV), over", len(size), "participants:")
print(size.describe().loc[["25%", "50%", "75%"]].round(0).to_string())
c = size.columns
print(f"larger in eyes open than in eyes closed, pre: {(size[c[1]] > size[c[0]]).mean():.1%} of participants; post: {(size[c[3]] > size[c[2]]).mean():.1%}")
print(f"larger in post than in pre, eyes closed: {(size[c[2]] > size[c[0]]).mean():.1%}")
fig, ax = plt.subplots(figsize=(6, 3))
ax.boxplot(np.log10(size.to_numpy()), whis=(5, 95), showfliers=False, medianprops={"color": BLUE, "lw": 2})
ax.set_xticks(range(1, 5), ["pre,\\neyes closed", "pre,\\neyes open", "post,\\neyes closed", "post,\\neyes open"])
ax.set_yticks([2, 3, 4], ["100", "1,000", "10,000"]); ax.set_ylabel("median |offset| (uV, log scale)")
ax.set_title("Electrode offsets grow from the recording labelled pre, eyes closed\\n(boxes: quartiles; whiskers: 5th to 95th percentile)")
plt.show()
''','sanity')
md(CHECK3)
code('''
# The EDF scale. The README says the physical minimum and maximum in the headers may be invalid and should be ignored.
# BrainVision data are stored in steps of 0.5 uV: under the right scale every sample falls on that grid.
ratio = (info.lattice / info.expected)[info.uv_per_bit < 0.45]
print(f"Samples on the 0.5 uV grid under the header's scale, over the value expected after rounding: {ratio.min():.3f} to {ratio.max():.3f} in {len(ratio)} files")
print(f"The other {int((info.uv_per_bit >= 0.45).sum())} files have a scale of", sorted(info.uv_per_bit[info.uv_per_bit >= 0.45].round(4).unique()), "uV per bit, and a grid value of", info.lattice[info.uv_per_bit >= 0.45].min().round(3), "or more")
print(f"Scales (uV per bit): {info.uv_per_bit.min():.3f} to {info.uv_per_bit.max():.3f}, a factor of {info.uv_per_bit.max() / info.uv_per_bit.min():.0f}; median pre {info[info.acq == 'pre'].uv_per_bit.median():.3f}, post {info[info.acq == 'post'].uv_per_bit.median():.3f}")
s = next(k for k in study.participant_id if info[(info.participant == k)].uv_per_bit.max() < 0.25)
e = af.read_edf(files[af.name_of(s, "pre", "eeg.edf")]["url"])
factors = np.linspace(0.8, 1.2, 401)
x = e["x"][4, 1000:9000].astype(float)
grid = [np.abs(np.exp(2j * np.pi * x * e["uv_per_bit"] * f / 0.5).mean()) for f in factors]
fig, ax = plt.subplots(figsize=(6, 2.6)); ax.plot(factors, grid, color=BLUE, lw=1.5); ax.axvline(1, color=GREY, lw=1, ls="--")
ax.set_xlabel("scale tried / scale in the EDF header (dashed: the header's)"); ax.set_ylabel("share on the 0.5 uV grid")
ax.set_title(f"{s}, pre, eyes closed, Fz: only the header's scale puts the samples on the grid"); plt.show()
''','finding-edf-scale')
code('''
# The end of each EDF file: the last one-second record is filled up with the digital minimum on every channel.
print(f"Files read with such padding: {(info.padded_ms > 0).sum()} of {len(info)}; length {info.padded_ms[info.padded_ms > 0].min()} to {info.padded_ms.max()} ms")
level = info.uv_per_bit * 32768
print(f"The padding reads as {-level.max():.0f} to {-level.min():.0f} uV. It is cut before the analysis. No plot: one line of text shows it.")
''','finding-edf-padding')
code('''
# Events: onsets in ms (BIDS asks for seconds), no start or end markers, and serial trigger codes that nothing describes.
events = {k: pd.read_csv(__import__("io").StringIO(sidecars[af.name_of(*k, "events.tsv")]), sep="\\t") for k in by}
last = pd.Series({k: e.onset.max() for k, e in events.items()})
print("Largest onset", last.max(), "in a recording of", by[last.idxmax()]["seconds"], "s, so onsets are in ms")
kinds = pd.Series([t for e in events.values() for t in e.type.unique()]).str.replace(r"^S *[0-9]+$", "S<number>", regex=True).value_counts()
print("Files with each event type (each S code counted apart):", kinds.to_dict())
serial = [k for k, e in events.items() if e.type.astype(str).str.match(r"^S *[0-9]+$").any()]
example = events[serial[0]]; example = example[example.type.str.startswith("S")]
print(len(serial), "recordings hold S codes, e.g.", serial[0], example.type.head(4).tolist(), "every", np.diff(example.onset)[:4], "ms")
broken = {k: cuts[k] for k in by if cuts[k]}
print(len(broken), "recordings have breaks inside (boundary after the first sample):", {f"{k[0]} {k[1]}": len(v) for k, v in broken.items()})
print("Recordings shorter than 170 s:", info[info.seconds < 170][["participant", "acq", "seconds"]].values.tolist())
print("Files named *_scans.tsv (acquisition times):", sum(n.endswith("_scans.tsv") for n in files))
''','finding-events')
code('''
# Electrodes: those of the paper's Figure 1a that the files do not hold, and the reverse.
named = {c for cs in af.REGIONS.values() for c in cs}
print("In Figure 1a, not recorded:", sorted(named - set(af.CHANNELS)), "; recorded, not in Figure 1a:", sorted(set(af.CHANNELS) - named))
print("Electrodes used per region:", {r: f"{len(i)} of {len(af.REGIONS[r])}" for r, i in af.region_index().items()})
print("EEG ground in eeg.json:", {d["EEGGround"] for d in declared})
''','finding-montage')
md(METHODS)
code('''
# ---- measures under each reading
BASE = {"pipe": "ica", "discard": "windows", "power": "log", "segments": "6s", "threshold": "proportional", "eloc": "eq8",
        "scaling": "a", "coding": "treatment", "family": "panel", "test": "ranksum", "swap": False}
OPTIONS = {"discard": ("windows", "samples"), "power": ("log", "ratio", "peaks"), "segments": ("6s", "pieces"),
           "threshold": ("proportional", "absolute"), "eloc": ("eq8", "toolbox"), "scaling": ("a", "b"),
           "coding": ("treatment", "sum"), "family": ("panel", "all"), "test": ("ranksum", "paired")}
REGIONS = list(af.REGIONS)
index = af.region_index()
COMPARISONS = ("older-younger pre", "older-younger post", "post-pre younger", "post-pre older")


def who(pipe):
    return kept if pipe == "ica" else kept_noica


@lru_cache(None)
def values(metric, place, pipe, discard, power, segments, threshold, eloc, swap):
    """(participants, 2): pre and post. metric low/high/offset/exponent with place a region, or net-low/net-high with
    Eglob/Eloc. swap exchanges pre and post."""
    if metric.startswith("net"):
        k = f"{discard}|{segments}|{metric[4:]}|{threshold}"
        c = {"Eglob": 0, "Eloc": 1 if eloc == "eq8" else 2}[place]
        y = np.array([[by[s, a][pipe][k][c] for a in acqs] for s in who(pipe)])
    else:
        k = f"{discard}|{metric}" + (f"_{power}" if metric in af.BANDS else "")
        y = np.array([[np.nanmean(by[s, a][pipe][k][index[place]]) for a in acqs] for s in who(pipe)])
    return y[:, ::-1] if swap else y


def measure(R, metric, place):
    o = older if R["pipe"] == "ica" else np.array([older[kept.index(s)] for s in kept_noica])
    return values(metric, place, *(R[k] for k in ("pipe", "discard", "power", "segments", "threshold", "eloc", "swap"))), o


_models = {}
def model(R, metric, place):
    net = metric.startswith("net")
    key = (metric, place) + tuple(R[k] for k in ("pipe", "discard", "swap", "coding") + (("segments", "threshold", "eloc") if net else ("power", "scaling")))
    if key not in _models:
        y, o = measure(R, metric, place)
        _models[key] = af.glmm(y[:, 0], y[:, 1], o, None if net else R["scaling"], R["coding"])
    return _models[key]


@lru_cache(None)
def _panel(metric, place, *k):
    R = dict(zip(("pipe", "discard", "power", "segments", "threshold", "eloc", "swap"), k))
    y, o = measure(R, metric, place)
    return af.post_hoc(y[:, 0], y[:, 1], o)


def panel(R, metric, place):
    """{comparison: (difference of means, corrected p)} of one panel."""
    n = 4 if R["family"] == "panel" else 8 if metric.startswith("net") else 12
    rows = _panel(metric, place, *(R[k] for k in ("pipe", "discard", "power", "segments", "threshold", "eloc", "swap")))
    return {c: (v["diff"], min(1.0, n * (v["paired_p"] if R["test"] == "paired" and c.startswith("post") else v["p"]))) for c, v in rows.items()}


recorded = np.triu_indices(65, 1)[1] < 64          # the 2016 pairs of the 64 recorded electrodes
@lru_cache(None)
def wpli(band, pipe, discard, segments, swap):
    w = np.array([[by[s, a][pipe][f"{discard}|{segments}|{band}|wpli"][recorded] for a in acqs] for s in who(pipe)])
    return w[:, ::-1] if swap else w


@lru_cache(None)
def _edges(band, comparison, pipe, discard, segments, swap, paired):
    w = wpli(band, pipe, discard, segments, swap)
    o = older if pipe == "ica" else np.array([older[kept.index(s)] for s in kept_noica])
    a, b = {"older-younger pre": (w[~o, 0], w[o, 0]), "older-younger post": (w[~o, 1], w[o, 1]),
            "post-pre younger": (w[~o, 0], w[~o, 1]), "post-pre older": (w[o, 0], w[o, 1])}[comparison]
    p, sign = af.edge_tests(a, b, paired)
    return p, sign, b.mean(0) - a.mean(0), a.mean(), b.mean()


def edges(R, band, comparison):
    p, sign, diff, _, _ = _edges(band, comparison, *(R[k] for k in ("pipe", "discard", "segments", "swap")),
                                 R["test"] == "paired" and comparison.startswith("post"))
    hit = p * (2016 if R["family"] == "panel" else 2016 * 4) < 0.05
    return int((hit & (sign < 0)).sum()), int((hit & (sign > 0)).sum())
''')
code('''
# ---- the criteria of the claims file, one function per claim: reading -> (outcome, numbers)
REP, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"
SIG = 0.05


def graded(n, full, least):
    return REP if n == full else PART if n >= least else NOT


def glmm_sign(metric, term, sign):
    """Reproduced with the sign and Pr < 0.05 in all three regions, partially in one or two."""
    def f(R):
        t = {r: model(R, metric, r)[term] for r in REGIONS}
        return graded(sum(np.sign(z) == sign and p < SIG for _, z, p in t.values()), 3, 1), {f"z {r}": z for r, (_, z, _) in t.items()} | {f"p {r}": p for r, (_, _, p) in t.items()}
    return f


def glmm_absent(metric, term):
    def f(R):
        t = {r: model(R, metric, r)[term] for r in REGIONS}
        return (NOT if any(p < SIG for _, _, p in t.values()) else REP), {f"z {r}": z for r, (_, z, _) in t.items()} | {f"p {r}": p for r, (_, _, p) in t.items()}
    return f


def glmm_only(metric, term, sign, region):
    """Significant with the sign in one region; partial when another region is significant too."""
    def f(R):
        t = {r: model(R, metric, r)[term] for r in REGIONS}
        hit = np.sign(t[region][1]) == sign and t[region][2] < SIG
        other = any(t[r][2] < SIG for r in REGIONS if r != region)
        return (NOT if not hit else PART if other else REP), {f"z {r}": z for r, (_, z, _) in t.items()} | {f"p {r}": p for r, (_, _, p) in t.items()}
    return f


def less_steepening(R):
    n, good, bad = {}, 0, 0
    for r in REGIONS:
        y, o = measure(R, "exponent", r)
        d = y[:, 1] - y[:, 0]
        gap = d[o].mean() - d[~o].mean()
        p = model(R, "exponent", r)["interaction"][2]
        good += p < SIG and gap < 0
        bad += p < SIG and gap > 0
        n |= {f"younger change {r}": d[~o].mean(), f"older change {r}": d[o].mean(), f"p {r}": p}
    return (REP if good and not bad else NOT), n


def posts(metric, places, comparisons, rule):
    def f(R):
        t = {(q, c): panel(R, metric, q)[c] for q in places for c in comparisons}
        return rule(t), {f"{'d' if k == 0 else 'p'} {q} {c.replace('older-younger', 'O-Y').replace('post-pre', 'post-pre')}": v[k] for (q, c), v in t.items() for k in (0, 1)}
    return f


AGE, NET = COMPARISONS[:2], ("Eglob", "Eloc")
absent = lambda t: NOT if any(p < SIG for _, p in t.values()) else REP
count = lambda sign, full, least: lambda t: graded(sum(np.sign(d) == sign and p < SIG for d, p in t.values()), full, least)


def older_occipital(t):
    hit = {q: p < SIG for (q, _), (_, p) in t.items()}
    d = {q: d for (q, _), (d, _) in t.items()}
    if not (hit["occipital"] and d["occipital"] < 0):
        return NOT
    return PART if hit["frontal"] or hit["middle"] else REP


def older_offset(t):
    s = {q: np.sign(d) * (p < SIG) for (q, _), (d, p) in t.items()}
    if s["frontal"] and s["middle"] and s["frontal"] == s["middle"] and not s["occipital"]:
        return REP
    if (bool(s["frontal"]) != bool(s["middle"])) or (s["frontal"] and s["frontal"] == s["middle"] and s["occipital"]):
        return PART
    return NOT


def edge_rule(band, comparison, kind):
    def f(R):
        dec, inc = edges(R, band, comparison)
        if kind == "mostly lower":
            out = REP if dec > inc else NOT
        elif kind == "both":
            out = REP if dec and inc else PART if dec or inc else NOT
        else:
            out = NOT if dec or inc else REP
        return out, {"pairs lower": dec, "pairs higher": inc}
    return f


def table2(metric):
    def f(R):
        t = {(q, k): model(R, metric, q)[k] for q in NET for k in af.TERMS}
        sign = {"task": -1, "age": -1, "interaction": 1}
        n = sum(np.sign(z) == sign[k] and p < SIG for (q, k), (_, z, p) in t.items())
        return graded(n, 6, 3), {f"z {q} {k}": z for (q, k), (_, z, _) in t.items()} | {f"p {q} {k}": p for (q, k), (_, _, p) in t.items()}
    return f


# dims: the open method details the claim's outcome is judged over. For an absence these are only the details of the
# measure; the test is the paper's as written, and the other tests are variants (claims file, "Readings").
P, G, H = ("discard", "power"), ("scaling", "coding"), ("family", "test")
A = ("discard",)
W, N = ("discard", "segments"), ("discard", "segments", "threshold", "eloc")
CLAIMS = {
    "table1-low-alpha-task": ("low", "task", P + G, (), glmm_sign("low", "task", -1)),
    "table1-low-alpha-age": ("low", "age", P + G, (), glmm_sign("low", "age", -1)),
    "table1-low-alpha-interaction": ("low", "interaction", P + G[:1], (), glmm_sign("low", "interaction", 1)),
    "table1-high-alpha-age": ("high", "age", P + G, (), glmm_sign("high", "age", -1)),
    "table1-high-alpha-no-task-effect": ("high", "task", P, G, glmm_absent("high", "task")),
    "table1-high-alpha-interaction-occipital": ("high", "interaction", P + G[:1], (), glmm_only("high", "interaction", 1, "occipital")),
    "table1-offset-age": ("offset", "age", A + G, (), glmm_sign("offset", "age", -1)),
    "table1-offset-task-frontal": ("offset", "task", A + G, (), glmm_only("offset", "task", 1, "frontal")),
    "table1-offset-no-interaction": ("offset", "interaction", A, G[:1], glmm_absent("offset", "interaction")),
    "table1-exponent-age": ("exponent", "age", A + G, (), glmm_sign("exponent", "age", -1)),
    "table1-exponent-task": ("exponent", "task", A + G, (), glmm_sign("exponent", "task", 1)),
    "table1-exponent-interaction": ("exponent", "interaction", A + G[:1], (), glmm_sign("exponent", "interaction", 1)),
    "discussion-exponent-older-steepen-less": ("exponent", "interaction", A + G[:1], (), less_steepening),
    "fig3a-low-alpha-no-age-difference": ("low", AGE, P, H[:1], posts("low", REGIONS, AGE, absent)),
    "fig3a-low-alpha-younger-decrease": ("low", COMPARISONS[2:3], P + H, (), posts("low", REGIONS, COMPARISONS[2:3], count(-1, 3, 1))),
    "fig3a-low-alpha-older-occipital-decrease": ("low", COMPARISONS[3:], P + H, (), posts("low", REGIONS, COMPARISONS[3:], older_occipital)),
    "fig3b-high-alpha-age": ("high", AGE, P + H[:1], (), posts("high", REGIONS, AGE, count(-1, 6, 3))),
    "fig3b-high-alpha-younger-no-change": ("high", COMPARISONS[2:3], P, H, posts("high", REGIONS, COMPARISONS[2:3], absent)),
    "fig3b-high-alpha-older-middle-change": ("high", COMPARISONS[3:], P + H, (), posts("high", REGIONS, COMPARISONS[3:], lambda t: REP if t["middle", "post-pre older"][1] < SIG else NOT)),
    "fig3c-offset-age": ("offset", AGE, A + H[:1], (), posts("offset", REGIONS, AGE, count(-1, 6, 3))),
    "fig3c-offset-younger-no-change": ("offset", COMPARISONS[2:3], A, H, posts("offset", REGIONS, COMPARISONS[2:3], absent)),
    "fig3c-offset-older-change": ("offset", COMPARISONS[3:], A + H, (), posts("offset", REGIONS, COMPARISONS[3:], older_offset)),
    "fig3d-exponent-age": ("exponent", AGE, A + H[:1], (), posts("exponent", REGIONS, AGE, count(-1, 6, 3))),
    "fig3d-exponent-task": ("exponent", COMPARISONS[2:], A + H, (), posts("exponent", REGIONS, COMPARISONS[2:], count(1, 6, 3))),
    "fig4b-low-alpha-wpli-younger-decrease": ("edge-low", "post-pre younger", W + H, (), edge_rule("low", "post-pre younger", "mostly lower")),
    "fig4c-low-alpha-wpli-older-mixed": ("edge-low", "post-pre older", W + H, (), edge_rule("low", "post-pre older", "both")),
    "fig4e-high-alpha-wpli-younger-decrease": ("edge-high", "post-pre younger", W + H, (), edge_rule("high", "post-pre younger", "mostly lower")),
    "fig4f-high-alpha-wpli-older-decrease": ("edge-high", "post-pre older", W + H, (), edge_rule("high", "post-pre older", "mostly lower")),
    "fig4g-high-alpha-wpli-age-pre": ("edge-high", "older-younger pre", W + H[:1], (), edge_rule("high", "older-younger pre", "mostly lower")),
    "fig4-high-alpha-wpli-no-age-post": ("edge-high", "older-younger post", W, H[:1], edge_rule("high", "older-younger post", "none")),
    "table2-low-alpha-efficiency": ("net-low", "all", N + G[1:], (), table2("net-low")),
    "table2-high-alpha-efficiency": ("net-high", "all", N + G[1:], (), table2("net-high")),
    "fig5a-low-alpha-efficiency-no-age-difference": ("net-low", AGE, N, H[:1], posts("net-low", NET, AGE, absent)),
    "fig5a-low-alpha-efficiency-younger-decline": ("net-low", COMPARISONS[2:3], N + H, (), posts("net-low", NET, COMPARISONS[2:3], count(-1, 2, 1))),
    "fig5a-low-alpha-efficiency-older-no-change": ("net-low", COMPARISONS[3:], N, H, posts("net-low", NET, COMPARISONS[3:], absent)),
    "fig5b-high-alpha-efficiency-age-baseline": ("net-high", AGE, N + H[:1], (), posts("net-high", NET, AGE, lambda t: graded(sum(t[q, AGE[0]][0] < 0 and t[q, AGE[0]][1] < SIG for q in NET), 2, 1))),
    "fig5b-high-alpha-efficiency-younger-decline": ("net-high", COMPARISONS[2:3], N + H, (), posts("net-high", NET, COMPARISONS[2:3], count(-1, 2, 1))),
    "fig5b-high-alpha-efficiency-older-change": ("net-high", COMPARISONS[3:], N + H, (), posts("net-high", NET, COMPARISONS[3:], lambda t: graded(sum(p < SIG for _, p in t.values()), 2, 1))),
}
# z values of the paper's Tables 1 and 2: task, age, interaction
PAPER_Z = {("low", "frontal"): (-7.685, -2.570, 3.513), ("low", "middle"): (-8.555, -3.112, 4.425), ("low", "occipital"): (-8.551, -2.170, 3.662),
           ("high", "frontal"): (-0.089, -6.141, 1.367), ("high", "middle"): (-0.343, -6.434, 1.894), ("high", "occipital"): (-1.203, -6.172, 2.344),
           ("offset", "frontal"): (2.303, -7.123, 1.089), ("offset", "middle"): (1.877, -8.448, 1.575), ("offset", "occipital"): (1.083, -8.895, 1.264),
           ("exponent", "frontal"): (4.378, -7.123, 2.310), ("exponent", "middle"): (4.886, -8.448, 3.876), ("exponent", "occipital"): (4.028, -8.895, 2.270),
           ("net-low", "Eglob"): (-4.739, -2.165, 2.784), ("net-low", "Eloc"): (-4.587, -2.216, 2.845),
           ("net-high", "Eglob"): (-6.912, -6.049, 3.158), ("net-high", "Eloc"): (-6.432, -5.786, 2.893)}
LABEL = {"low": "low-alpha power, log10 above the aperiodic fit", "high": "high-alpha power, log10 above the aperiodic fit",
         "offset": "aperiodic offset (log10 uV^2/Hz)", "exponent": "aperiodic exponent", "net-low": "low-alpha efficiency", "net-high": "high-alpha efficiency"}
outcomes = {}


def readings(dims):
    for combo in itertools.product(*(OPTIONS[d] for d in dims)):
        yield combo, BASE | dict(zip(dims, combo))


def boxes(ax, metric, place):
    y, o = measure(BASE, metric, place)
    data = [y[~o, 0], y[~o, 1], y[o, 0], y[o, 1]]
    for i, (d, g) in enumerate(zip(data, ("younger", "younger", "older", "older"))):
        b = ax.boxplot([d], positions=[i + (i > 1) * 0.4], widths=0.6, whis=(2.5, 97.5), showfliers=False, patch_artist=True)
        b["boxes"][0].set(facecolor=COLOR[g], alpha=0.45 if i % 2 == 0 else 0.9, edgecolor=INK); b["medians"][0].set(color=INK, lw=1.5)
        ax.plot(i + (i > 1) * 0.4, d.mean(), "D", color="white", mec=INK, ms=4)
    ax.set_xticks([0, 1, 2.4, 3.4], ["pre", "post", "pre", "post"]); ax.set_title(place)
    ax.text(0.25, -0.2, "younger", transform=ax.transAxes, ha="center"); ax.text(0.77, -0.2, "older", transform=ax.transAxes, ha="center")
    return f"{place} {y.min():.3g} to {y.max():.3g}"


def draw(cid):
    metric, what, dims = CLAIMS[cid][:3]
    if metric.startswith("edge"):
        band = metric[5:]
        fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.1), sharey=True)
        for ax, test in zip(axes, ("ranksum", "paired")):
            if what.startswith("older") and test == "paired":
                ax.axis("off"); continue
            p, sign, diff, _, _ = _edges(band, what, "ica", "windows", "6s", False, test == "paired")
            hit = p * 2016 < SIG
            ax.scatter(diff[~hit], -np.log10(p[~hit]), s=5, color=GREY, alpha=0.5, label="not significant")
            ax.scatter(diff[hit], -np.log10(p[hit]), s=9, color=BLUE, label="significant")
            ax.axhline(-np.log10(SIG / 2016), color=INK, lw=1, ls="--"); ax.axvline(0, color=GREY, lw=0.8)
            ax.text(ax.get_xlim()[0], -np.log10(SIG / 2016), " Bonferroni, 2016 pairs", va="bottom", fontsize=8)
            ax.set_xlabel(f"difference of mean wPLI, {what}"); ax.set_title({"ranksum": "rank-sum, as written", "paired": "signed-rank (paired), a variant"}[test] if what.startswith("post") else "rank-sum")
            ax.legend(loc="upper left", fontsize=8, bbox_to_anchor=(0, 0.9))
            print(f"Plotted ({test}): difference {diff.min():.3f} to {diff.max():.3f}, -log10 p {-np.log10(p.max()):.2f} to {-np.log10(p.min()):.1f}")
        axes[0].set_ylabel("-log10 p, uncorrected"); fig.suptitle(f"{band}-alpha wPLI, {what}: one point per electrode pair"); plt.show()
        return
    places = list(NET) if metric.startswith("net") else REGIONS
    fig, axes = plt.subplots(1, len(places) + 1, figsize=(2.3 * len(places) + 3.4, 3.1), width_ratios=[1] * len(places) + [1.4])
    ranges = [boxes(ax, metric, q) for ax, q in zip(axes, places)]
    lo, hi = min(a.get_ylim()[0] for a in axes[:-1]), max(a.get_ylim()[1] for a in axes[:-1])
    for a in axes[:-1]:
        a.set_ylim(lo, hi)
    axes[0].set_ylabel(LABEL[metric]); ax = axes[-1]
    if isinstance(what, str):
        rows = [(q, t) for q in places for t in (af.TERMS if what == "all" else (what,))]
        for i, (q, t) in enumerate(rows):
            z = [model(R, metric, q)[t][1] for _, R in readings(dims)]
            ax.plot([min(z), max(z)], [i, i], color=BLUE, lw=5, alpha=0.3, solid_capstyle="round")
            ax.plot(model(BASE, metric, q)[t][1], i, "o", color=BLUE, ms=7)
            ax.plot(PAPER_Z[metric, q][af.TERMS.index(t)], i, "D", color="white", mec=INK, ms=6)
        ax.plot([], [], "o", color=BLUE, label="here (band: all readings)"); ax.plot([], [], "D", color="white", mec=INK, label="paper")
        ax.axvspan(-1.96, 1.96, color=GREY, alpha=0.15, lw=0); ax.axvline(0, color=GREY, lw=0.8)
        ax.set_yticks(range(len(rows)), [f"{q}\\n{t}" if what == "all" else q for q, t in rows]); ax.set_ylim(len(rows) - 0.5, -1.5)
        ax.set_xlabel("Wald z (grey: not significant)"); ax.legend(loc="upper center", fontsize=7.5, ncol=2, columnspacing=0.8, handletextpad=0.3)
        ax.set_title("mixed model" if what == "all" else f"mixed model, {what} term")
    else:
        rows = [(q, c) for q in places for c in what]
        for i, (q, c) in enumerate(rows):
            for test, mark, color in (("ranksum", "o", BLUE), ("paired", "^", ORANGE)):
                if test == "ranksum" or c.startswith("post"):
                    d, p = panel(BASE | {"test": test}, metric, q)[c]
                    ax.plot(-np.log10(p), i, mark, color=color, ms=7)
        ax.plot([], [], "o", color=BLUE, label="rank-sum"); 
        if what[0].startswith("post"):
            ax.plot([], [], "^", color=ORANGE, label="signed-rank")
        ax.axvline(-np.log10(SIG), color=INK, lw=1, ls="--")
        ax.set_yticks(range(len(rows)), [f"{q}\\n{c}" for q, c in rows], fontsize=7.5); ax.set_ylim(len(rows) - 0.5, -1.2)
        ax.set_xlabel("-log10 corrected p (dashed: 0.05)"); ax.legend(loc="upper right", fontsize=7.5, ncol=2); ax.set_title("post hoc tests, 4 per panel")
    fig.suptitle(f"{LABEL[metric]}: {int((~older).sum())} younger, {int(older.sum())} older"); plt.show()
    print("Boxes: quartiles; whiskers: 2.5 to 97.5%, so 5% of participants lie beyond them; diamond: mean. Full ranges:", "; ".join(ranges))


def show(cid):
    """Test one claim: the adopted readings, every other reading, the variants, and the plot."""
    metric, what, dims, variant_dims, f = CLAIMS[cid]
    out, numbers = f(BASE)
    print("Adopted readings:", {k: BASE[k] for k in dims + variant_dims})
    print("  " + "\\n  ".join(f"{k}: {v:.4g}" for k, v in numbers.items()))
    table = pd.DataFrame([dict(zip(dims, c)) | f(R)[1] | {"outcome": f(R)[0]} for c, R in readings(dims)])
    print(f"\\nEvery reading of the open details ({len(table)}):")
    print(table.to_string(index=False, float_format=lambda v: f"{v:.2g}" if abs(v) < 0.1 else f"{v:.2f}"))
    if variant_dims:
        v = pd.DataFrame([dict(zip(variant_dims, c)) | f(R)[1] | {"would be": f(R)[0]} for c, R in readings(variant_dims)][1:])
        print("\\nVariants of the test, which do not decide:"); print(v.to_string(index=False, float_format=lambda v: f"{v:.2g}" if abs(v) < 0.1 else f"{v:.2f}"))
    raw, flipped = f(BASE | {"pipe": "noica"}), f(BASE | {"swap": True})
    print("\\nWithout removing ICA components:", raw[0], {k: round(float(v), 4) for k, v in raw[1].items()})
    print("With pre and post exchanged:", flipped[0], {k: round(float(v), 4) for k, v in flipped[1].items()})
    counts = table.outcome.value_counts().to_dict()
    outcomes[cid] = {"outcome": out, "readings": counts, "same under all": len(counts) == 1, "no ICA": raw[0], "pre/post exchanged": flipped[0]}
    print(f"\\nOutcome under the adopted readings: {out}; over all readings: {counts}")
    draw(cid)
''')
md('## Mixed models and post hoc tests of the spectral metrics (Table 1, Figure 3)')
for c in C:
    if c['id']=='fig4b-low-alpha-wpli-younger-decrease':
        md('## Functional connectivity (Figure 4)')
        code('''
# Mean wPLI over pairs and participants, to compare with the 0.26 to 0.43 read from Figure 4a and 4d (claims file, M7).
rows = []
for d, s in itertools.product(OPTIONS["discard"], OPTIONS["segments"]):
    for b in af.BANDS:
        w = wpli(b, "ica", d, s, False).mean(2)
        rows.append({"discard": d, "segments": s, "band": b, "younger pre": w[~older, 0].mean(), "younger post": w[~older, 1].mean(), "older pre": w[older, 0].mean(), "older post": w[older, 1].mean()})
print(pd.DataFrame(rows).round(3).to_string(index=False))
''')
    if c['id']=='table2-low-alpha-efficiency': md('## Network efficiency (Table 2, Figure 5)')
    md(f"### {c['id']}\n\n> {c['statement']}\n\nSource: {c['source']}. Criterion: {c['criterion']}")
    code(f'show("{c["id"]}")' + ('''
w = {b: edges(BASE, b, "older-younger post") for b in af.BANDS}
print("Older against younger after the task, pairs lower and higher in older adults, by band:", w)''' if c['id']=='fig4-high-alpha-wpli-no-age-post' else '') + ('''
for c_ in ("post-pre older",):
    print("Uncorrected rank-sum p:", {q: round(panel(BASE, "net-high", q)[c_][1] / 4, 4) if panel(BASE, "net-high", q)[c_][1] < 1 else "0.25 or more" for q in NET})''' if c['id']=='fig5b-high-alpha-efficiency-older-change' else ''), 'claim:'+c['id'])
    md(RESULT.get(c['id'],'**Result: TODO**'))
md(MIRROR)
code('''
# The paper's 36 z values of Table 1 against those here, with the files' labels and with pre and post exchanged.
rows = [(m, r, t, PAPER_Z[m, r][i], model(BASE, m, r)[t][1], model(BASE | {"swap": True}, m, r)[t][1])
        for m in ("low", "high", "offset", "exponent") for r in REGIONS for i, t in enumerate(af.TERMS)]
z = pd.DataFrame(rows, columns=["metric", "region", "term", "paper", "here", "exchanged"])
print(z.to_string(index=False, float_format=lambda v: f"{v:.2f}"))
fig, axes = plt.subplots(1, 2, figsize=(8, 3.9), sharex=True, sharey=True)
for ax, k, title in zip(axes, ("here", "exchanged"), ("pre and post as the files label them", "pre and post exchanged")):
    for t, mark, color in zip(af.TERMS, "o^s", (BLUE, ORANGE, "#00b894")):
        q = z[z.term == t]; ax.plot(q.paper, q[k], mark, color=color, ms=6, label=t, mec="white", mew=0.5)
        print(f"{title}, {t}: r = {np.corrcoef(q.paper, q[k])[0, 1]:.2f}, same sign in {(np.sign(q.paper) == np.sign(q[k])).sum()} of {len(q)}, mean |difference| {np.abs(q.paper - q[k]).mean():.2f}")
    ax.axline((0, 0), slope=1, color=GREY, lw=1, ls="--"); ax.axhline(0, color=GREY, lw=0.6); ax.axvline(0, color=GREY, lw=0.6)
    ax.set_title(title); ax.set_xlabel("z in the paper's Table 1")
axes[0].set_ylabel("z here"); axes[0].legend(title="term (dashed: equal)", fontsize=8)
fig.suptitle("Task and interaction terms match Table 1 only when pre and post are exchanged"); plt.show()
print("Plotted range: paper", z.paper.min(), "to", z.paper.max(), "; here", round(z[["here", "exchanged"]].min().min(), 2), "to", round(z[["here", "exchanged"]].max().max(), 2))

summary = pd.DataFrame(outcomes).T
print("\\nOutcome of each claim"); print(summary.to_string())
print("\\nAs labelled:", summary.outcome.value_counts().to_dict(), "; exchanged:", summary["pre/post exchanged"].value_counts().to_dict())
''','finding-task-direction')
code('''
# The six recorded electrodes that Figure 1a lacks, put in the middle and occipital regions: do the outcomes of the spectral claims hold?
before = index
index = af.region_index(extra=True); values.cache_clear(); _panel.cache_clear(); _models.clear()
changed = {c: (outcomes[c]["outcome"], CLAIMS[c][4](BASE)[0]) for c in CLAIMS if CLAIMS[c][0] in ("low", "high", "offset", "exponent")}
print("Spectral claims tested again:", len(changed), "; changed:", {c: v for c, v in changed.items() if v[0] != v[1]})
index = before; values.cache_clear(); _panel.cache_clear(); _models.clear()
''')
md(SUMMARY)
nb=nbf.v4.new_notebook(cells=cells);nb.metadata['kernelspec']={'display_name':'Python 3','language':'python','name':'python3'}
for i,c in enumerate(nb.cells):c['id']=f'c{i:03d}'
nbf.write(nb,sys.argv[1] if DEV else ROOT+'entries/yang-2025-differential/reproduce_yang_2025_differential.ipynb')
E
cd $TMPDIR/w; cat > texts.py <<'E'
HEADER='# x';RESULT={};SUMMARY='## Summary';CHECK1='x';CHECK2='x';CHECK3='x';METHODS='x';MIRROR='x'
E
uv pip install -q --python v/bin/python nbconvert ipykernel nbformat pyyaml && mkdir -p dev && cp entries/yang-2025-differential/alpha_fatigue.py dev/ && v/bin/python build.py dev/d.ipynb && cd dev && DEVDIR=$TMPDIR/w IPYTHONDIR=$TMPDIR/ipy JUPYTER_RUNTIME_DIR=$TMPDIR/jr timeout 1500 ../v/bin/python -m nbconvert --to notebook --execute --allow-errors d.ipynb --output e.ipynb 2>&1 | tail -2; date -u
cat > ../dump.py <<'E'
import nbformat,sys,base64
nb=nbformat.read(sys.argv[1],4);out=sys.argv[2]
for i,c in enumerate(nb.cells):
    if c.cell_type!='code':continue
    print(f'##### {i}',c.metadata.get('tags'))
    for j,o in enumerate(c.outputs):
        if 'text' in o:print(o.text)
        if o.output_type=='error':print('ERROR',o.ename,o.evalue,'\n'.join(o.traceback)[-1200:])
        if 'data' in o and 'image/png' in o.data:open(f'{out}/{i:03d}_{j}.png','wb').write(base64.b64decode(o.data['image/png']))
E
mkdir -p ../img; ../v/bin/python ../dump.py e.ipynb ../img > ../dev.txt; grep -n ERROR -A12 ../dev.txt | head -40; wc ../dev.txt
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 3316852 bytes to e.ipynb
Sat Jan  2 05:35:35 UTC 2027
  1724  16557 185707 ../dev.txt
Shell cwd was reset to
```

**Agent**

Notebook logic runs cleanly on the cached measures. Checking numbers and plots.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v "^sub-\|^ *[0-9]*:.*/.*  " dev.txt | sed -n 1,20p | cut -c1-200; awk '/sanity|finding-/{p=1} /claim:table1-low-alpha-age/{p=0} p' dev.txt | cut -c1-210 | head -230; grep -n "Outcome of each claim" -A48 dev.txt | cut -c1-260; grep -n "Spectral claims tested" dev.txt
```

```
##### 1 None
ds005385 snapshot 1.0.3: 17543 files, 608 participants; 433 in the two age groups
Identifier (start of the MD5) of each eyes-closed EDF file read, pre/post, by participant number:
608:dec3d7a/bb7409f

##### 2 None
##### 4 ['sanity']
Participants in the files, by the paper's age groups, and the paper's numbers after its exclusions:
           n  age_mean  age_sd  youngest  oldest  female
group                                                   
older    230    59.478   5.747        51      70   0.578
younger  203    27.153   3.916        20      34   0.660
paper: younger 198, 27.12 (3.92), 66.67% female; older 227, 59.52 (5.75), 58.15% female; 11 excluded

Recordings per group and time:
acq      post  pre
group             
older     230  230
younger   203  203

[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls img | tr '\n' ' '; v/bin/python - <<'E'
import glob,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
g=sorted(glob.glob('img/*.png'));print(len(g))
for k in range(0,len(g),12):
    f,a=plt.subplots(6,2,figsize=(18,24))
    for x,p in zip(a.flat,g[k:k+12]):x.imshow(plt.imread(p));x.set_title(p[4:7],fontsize=8)
    for x in a.flat:x.axis('off')
    f.tight_layout(pad=.2);f.savefig(f'sheet{k//12}.png',dpi=80);plt.close()
E
```

```
008_1.png 010_1.png 019_3.png 022_1.png 025_1.png 028_3.png 031_1.png 034_1.png 037_3.png 040_1.png 043_1.png 046_3.png 049_1.png 052_1.png 055_1.png 058_2.png 061_1.png 064_1.png 067_1.png 070_1.png 073_1.png 076_2.png 079_1.png 082_1.png 085_2.png 088_1.png 093_3.png 096_3.png 099_3.png 102_3.png 105_2.png 108_2.png 112_3.png 115_3.png 118_2.png 121_1.png 124_1.png 127_3.png 130_1.png 133_1.png 136_1.png 41
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import json,pickle,glob,numpy as np,collections
T=json.load(open('side.json'));R=[r for g in glob.glob('R*.pkl') for r in pickle.load(open(g,'rb'))]
d=[(r['participant'],r['acq'],json.loads(T[f"{r['participant']}/ses-1/eeg/{r['participant']}_ses-1_task-EyesClosed_acq-{r['acq']}_eeg.json"])['RecordingDuration'],r['seconds'],r['padded_ms']) for r in R]
print(collections.Counter(a[2]-a[3] for a in d),[a for a in d if a[2]!=a[3]][:5])
E
sed -n '/fig3c-offset-older/,/^Outcome under/p;/claim:table1-offset-age/,/^Outcome under/p' dev.txt | cut -c1-200
```

```
Counter({0.0: 447, -1.0: 419}) [('sub-215', 'post', 274, 275.0, 840), ('sub-218', 'post', 185, 186.0, 840), ('sub-219', 'pre', 182, 183.0, 720), ('sub-224', 'post', 184, 185.0, 720), ('sub-227', 'pre', 182, 183.0, 960)]
##### 37 ['claim:table1-offset-age']
Adopted readings: {'discard': 'windows', 'scaling': 'a', 'coding': 'treatment'}
  z frontal: -11.97
  z middle: -11.01
  z occipital: -12.67
  p frontal: 5.056e-33
  p middle: 3.349e-28
  p occipital: 8.399e-37


Every reading of the open details (8):
discard scaling    coding  z frontal  z middle  z occipital  p frontal  p middle  p occipital    outcome
windows       a treatment     -11.97    -11.01       -12.67    5.1e-33   3.3e-28      8.4e-37 reproduced
windows       a       sum     -13.12    -12.02       -13.29    2.4e-39   2.8e-33      2.6e-40 reproduced
windows       b treatment     -12.01    -11.04       -12.69    3.1e-33   2.4e-28      6.3e-37 reproduced
windows       b       sum     -13.17    -12.06       -13.31    1.4e-39   1.7e-33        2e-40 reproduced
samples       a treatment     -11.76    -11.17       -12.78    6.6e-32   5.9e-29      2.2e-37 reproduced
samples       a       sum     -13.01    -12.19       -13.32      1e-38   3.5e-34      1.9e-40 reproduced
samples       b treatment     -11.79    -11.20       -12.79    4.6e-32   4.2e-29      1.8e-37 reproduced
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q L --python 3.13 && uv pip install -q --python L/bin/python --require-hashes -r entries/yang-2025-differential/requirements.lock.txt && uv pip install -q --python L/bin/python nbconvert ipykernel nbformat pyyaml; mkdir -p f2; cp full.py side.json f2/; cp entries/yang-2025-differential/alpha_fatigue.py f2/; cd f2; sed -i "s#sys.path.insert(0,'/home[^']*')#sys.path.insert(0,'.')#" full.py
for k in "0 220" "220 440"; do timeout 3000 ../L/bin/python full.py $k 2>&1 | grep total; done; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('build.py').read()
s=s.replace('''            ax.legend(loc="upper left", fontsize=8, bbox_to_anchor=(0, 0.9))
''','').replace('''        axes[0].set_ylabel("-log10 p, uncorrected"); fig.suptitle(''','''        axes[0].set_ylabel("-log10 p, uncorrected"); fig.legend(*axes[0].get_legend_handles_labels(), loc="outside right center", fontsize=8)
        fig.suptitle(''')
s=s.replace('{k: round(float(v), 4) for k, v in raw[1].items()}','" ".join(f"{k}: {v:.3g};" for k, v in raw[1].items())').replace('{k: round(float(v), 4) for k, v in flipped[1].items()}','" ".join(f"{k}: {v:.3g};" for k, v in flipped[1].items())')
s=s.replace('''print("eeg.json: duration equals the file's:", all(d["RecordingDuration"] == r["seconds"] for d, r in zip(declared, by.values())),''','''print("eeg.json: duration minus the file's (s), from", min(d["RecordingDuration"] - r["seconds"] for d, r in zip(declared, by.values())), "to", max(d["RecordingDuration"] - r["seconds"] for d, r in zip(declared, by.values())),''')
s=s.replace('info.units.unique()','sorted(set(info.units))')
s=s.replace('[info.uv_per_bit < 0.45]','[info.uv_per_bit < 0.35]').replace('info.uv_per_bit >= 0.45','info.uv_per_bit >= 0.35').replace("The other {int(","The other {int(").replace('''.sum())} files have a scale of", sorted(info.uv_per_bit[info.uv_per_bit >= 0.35].round(4).unique()), "uV per bit, and a grid value of", info.lattice[info.uv_per_bit >= 0.35].min().round(3), "or more")''','''.sum())} files have steps too coarse for this check, except the {int((info.uv_per_bit > 0.4999).sum())} stored in steps of 0.5 uV, whose samples are on the grid (share {info.lattice[info.uv_per_bit > 0.4999].min():.3f} or more)")''')
# dump for texts
s=s.replace("md(SUMMARY)\n",'''if DEV: code("""
import json as _j
D = {}
for cid, (metric, what, dims, vd, f) in CLAIMS.items():
    o, n = f(BASE)
    allr = [f(R) for _, R in readings(dims)]
    var = [(c, *f(R)) for c, R in readings(vd)][1:] if vd else []
    fl = lambda d: {k: float(v) for k, v in d.items()}
    D[cid] = dict(out=o, n=fl(n), all=[[a, fl(b)] for a, b in allr], var=[[list(c), a, fl(b)] for c, a, b in var], noica=[*map(lambda x: x if isinstance(x, str) else fl(x), f(BASE | {"pipe": "noica"}))], swap=[*map(lambda x: x if isinstance(x, str) else fl(x), f(BASE | {"swap": True}))], paired=fl(f(BASE | {"test": "paired"})[1]) if "test" in dims + vd else None)
_j.dump(D, open(os.environ["DEVDIR"] + "/D.json", "w"))
""")
md(SUMMARY)
''',1)
open('build.py','w').write(s)
E
grep -n "DEVDIR\|axes\[0\].legend\|uv_per_bit > 0.4999" build.py | cut -c1-160
```

```
0 220 220 total 637 failed [('sub-026', 'pre', "ValueError('w_init has invalid shape -- should be (62, 62)')")] mem 1337
220 440 220 total 639 failed [('sub-159', 'post', "ValueError('w_init has invalid shape -- should be (63, 63)')"), ('sub-180', 'post', "ValueError('w_init has invalid shape -- should be (63, 63)')"), ('sub-206', 'pre', "ValueError('w_init has invalid shape -- should be (62, 62)')"), ('sub-206', 'post', "ValueError('w_init has invalid shape -- should be (63, 63)')")] mem 1331
Sat Jan  2 05:57:35 UTC 2027
Shell cwd was reset to
```

```
48:records = [r for g in glob.glob(os.environ["DEVDIR"] + "/R*.pkl") for r in pickle.load(open(g, "rb"))]
139:print(f"The other {int((info.uv_per_bit >= 0.35).sum())} files have steps too coarse for this check, except the {int((info.uv_per_bit > 0.4999).sum())} stor
544:axes[0].set_ylabel("z here"); axes[0].legend(title="term (dashed: equal)", fontsize=8)
569:_j.dump(D, open(os.environ["DEVDIR"] + "/D.json", "w"))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/yang-2025-differential/alpha_fatigue.py';s=open(p).read()
a=s.index("        ica = ICA(n_components=None");b=s.index("        prob = iclabel_label_components")
print(s[a:b])
s=s[:a]+'''        for n in range(len(x), 0, -1):
            # MNE drops dimensions with no variance (an electrode at the amplifier's limit makes them), and the
            # starting matrix must have the size that is left
            ica = ICA(n_components=None, method="picard", max_iter=500,
                      fit_params=dict(ortho=False, extended=True, tol=1e-3, w_init=np.eye(n)))
            try:
                ica.fit(raw, decim=3)   # every third sample; the mixing is instantaneous, so the rate does not matter
                break
            except ValueError as e:
                if "w_init" not in str(e):
                    raise
'''+s[b:]
open(p,'w').write(s)
E
cp entries/yang-2025-differential/alpha_fatigue.py $TMPDIR/w/f2/; cd $TMPDIR/w/f2
cat > redo.py <<'E'
import pickle,glob,json,sys
sys.path.insert(0,'.')
import alpha_fatigue as af
if __name__=='__main__':
    f=af.list_files();T=json.load(open('side.json'))
    for g in glob.glob('R*.pkl'):
        R=pickle.load(open(g,'rb'));i=[k for k,r in enumerate(R) if 'failed' in r]
        J=[(R[k]['participant'],R[k]['acq'],f[af.name_of(R[k]['participant'],R[k]['acq'],'eeg.edf')]['url'],af.breaks(T[af.name_of(R[k]['participant'],R[k]['acq'],'events.tsv')]),True) for k in i]
        if J:
            for k,r in zip(i,af.process_all(J)):R[k]=r;print('redo total',r['participant'],r['acq'],r.get('failed'),r.get('n_ica'),r['ica']['window_s'])
            pickle.dump(R,open(g,'wb'))
E
for k in "440 660" "660 900"; do timeout 3000 ../L/bin/python full.py $k 2>&1 | grep total; done; ../L/bin/python redo.py 2>&1 | grep total; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/texts.py <<'E'
import json as _json, os as _os
D=_json.load(open(_os.environ.get('DJSON','D.json')))
F=_json.load(open('facts.json')) if _os.path.exists('facts.json') else {}
RG=('frontal','middle','occipital'); ET=('Eglob','Eloc')
def pf(p):
    if p>=0.9995: return 'p = 1'
    return f'p = {p:.1e}' if p<0.001 else f'p = {p:.3f}' if p<0.1 else f'p = {p:.2f}'
def zs(n,keys=RG,t=''): return ', '.join(f"{k}{t} {n['z '+k+t]:.2f}" for k in keys)
def rng(cid,key): 
    v=[a[1][key] for a in D[cid]['all']]; return f'{min(v):.2f} to {max(v):.2f}'
def zr(cid,keys=RG): return ', '.join(f"{k} {rng(cid,'z '+k)}" for k in keys)
def dp(n,keys,c): return ', '.join(f"{k} {n[f'd {k} {c}']:+.3f} ({pf(n[f'p {k} {c}'])})" for k in keys)
def counts(cid):
    c={}
    for a in D[cid]['all']: c[a[0]]=c.get(a[0],0)+1
    return c
W={'reproduced':'reproduced','partially_reproduced':'partially reproduced','not_reproduced':'not reproduced'}
def same(cid):
    c=counts(cid); n=sum(c.values())
    if len(c)==1: return f'All {n} readings of the open details give this outcome'
    return 'The outcome depends on the reading: '+', '.join(f'{W[k]} under {v}' for k,v in c.items())+f' of {n}'
def noica(cid): return 'and so does the analysis without removing ICA components' if D[cid]['noica'][0]==D[cid]['out'] else f"and without removing ICA components it would be {W[D[cid]['noica'][0]]}"
def swap(cid): return f"With pre and post exchanged it would be {W[D[cid]['swap'][0]]}"
def tail(cid): return f'{same(cid)}, {noica(cid)}. {swap(cid)}.' if len(counts(cid))==1 else f'{same(cid)}. Without removing ICA components it is {W[D[cid]["noica"][0]]}. {swap(cid)}.'
AY,AO='post-pre younger','post-pre older'; OP,OQ='O-Y pre','O-Y post'
NOTE={}
def N(cid): return D[cid]['n']
def paired(cid,c,keys=RG): return ', '.join(f"{k} {pf(D[cid]['paired'][f'p {k} {c}'])}" for k in keys)
c='table1-low-alpha-task'; NOTE[c]=f"Low-alpha power is higher after the task than before it, the reverse of the claim. Task z is {zs(N(c))}, where Table 1 has -7.69, -8.56 and -8.55; over all readings z is {zr(c)}. {tail(c)} See the finding on the direction of the task effects."
c='table1-low-alpha-age'; NOTE[c]=f"Older adults have lower low-alpha power in every region, with age z {zs(N(c))} (Table 1 has -2.57, -3.11 and -2.17), significant in the middle region only. Over all readings z is {zr(c)}. {tail(c)}"
c='table1-low-alpha-interaction'; NOTE[c]=f"Interaction z is {zs(N(c))}, negative where Table 1 has 3.51, 4.43 and 3.66. Low alpha rises after the task, and it rises less in older adults. Over all readings z is {zr(c)}. {tail(c)}"
c='table1-high-alpha-age'; NOTE[c]=f"Age z is {zs(N(c))}, close to Table 1 (-6.14, -6.43, -6.17). Over all readings z is {zr(c)}. {tail(c)}"
c='table1-high-alpha-no-task-effect'; NOTE[c]=f"Task z is {zs(N(c))}, none significant (p {min(N(c)['p '+r] for r in RG):.2f} or more). {tail(c)} Sum-to-zero coding, a variant that does not decide, gives z {', '.join(f'{r} {[v[2] for v in D[c]["var"] if v[0]==["a","sum"]][0]["z "+r]:.2f}' for r in RG)} with pre and post averaged over groups."
c='table1-high-alpha-interaction-occipital'; NOTE[c]=f"Interaction z is {zs(N(c))}; the occipital term is not significant ({pf(N(c)['p occipital'])}) and is negative, where Table 1 has 2.34. Over all readings z is {zr(c)}. {tail(c)}"
c='table1-offset-age'; NOTE[c]=f"Age z is {zs(N(c))} (Table 1 has -7.12, -8.45 and -8.90). {tail(c)}"
c='table1-offset-task-frontal'; NOTE[c]=f"Task z is {zs(N(c))}. The frontal region alone is significant under the adopted readings, as in Table 1, but the offset falls after the task where Table 1 has a positive sign (2.30, 1.88 and 1.08). Over all readings z is {zr(c)}. {tail(c)}"
c='table1-offset-no-interaction'; NOTE[c]=f"Interaction z is {zs(N(c))}, none significant (smallest p {min(N(c)['p '+r] for r in RG):.2f}). {tail(c)}"
c='table1-exponent-age'; NOTE[c]=f"Age z is {zs(N(c))} (Table 1 has -7.12, -8.45 and -8.90). {tail(c)}"
c='table1-exponent-task'; NOTE[c]=f"The exponent is lower after the task, the reverse of the claim. Task z is {zs(N(c))}, where Table 1 has 4.38, 4.89 and 4.03; over all readings z is {zr(c)}. {tail(c)}"
c='table1-exponent-interaction'; NOTE[c]=f"Interaction z is {zs(N(c))}, negative where Table 1 has 2.31, 3.88 and 2.27. The exponent falls more after the task in older adults. Over all readings z is {zr(c)}. {tail(c)}"
c='discussion-exponent-older-steepen-less'; n=N(c); NOTE[c]=f"The criterion is met, as the post minus pre change is smaller (more negative) in older adults in every region: {', '.join(f'{r} {n["younger change "+r]:+.3f} younger and {n["older change "+r]:+.3f} older ({pf(n["p "+r])})' for r in RG)}. This is not the picture the sentence draws, since the exponent does not steepen after the task in either group here; it flattens, and more so in older adults. {tail(c)}"
c='fig3a-low-alpha-no-age-difference'; NOTE[c]=f"Older minus younger, before the task, {dp(N(c),RG,OP)}; after the task, {dp(N(c),RG,OQ)}. {sum(v<0.05 for k,v in N(c).items() if k[0]=='p')} of the six comparisons {'is' if sum(v<0.05 for k,v in N(c).items() if k[0]=='p')==1 else 'are'} significant, so the absence does not hold. {tail(c)}"
c='fig3a-low-alpha-younger-decrease'; NOTE[c]=f"Low alpha rises in younger adults: {dp(N(c),RG,AY)} by the rank-sum test, and by the paired test {paired(c,AY)}, all increases. {tail(c)}"
c='fig3a-low-alpha-older-occipital-decrease'; NOTE[c]=f"Low alpha rises in older adults: {dp(N(c),RG,AO)} by the rank-sum test, and by the paired test {paired(c,AO)}, all increases. {tail(c)}"
c='fig3b-high-alpha-age'; NOTE[c]=f"Older adults are lower in all six comparisons: before the task {dp(N(c),RG,OP)}; after it {dp(N(c),RG,OQ)}. {tail(c)}"
c='fig3b-high-alpha-younger-no-change'; NOTE[c]=f"Post minus pre is {dp(N(c),RG,AY)}; the paired test, a variant, gives {paired(c,AY)}. {tail(c)}"
c='fig3b-high-alpha-older-middle-change'; NOTE[c]=f"The middle region does not change in either direction: {dp(N(c),('middle',),AO)}, paired {pf(D[c]['paired']['p middle '+AO])}. Frontal and occipital are {dp(N(c),('frontal','occipital'),AO)}, paired {pf(D[c]['paired']['p frontal '+AO])} and {pf(D[c]['paired']['p occipital '+AO])}. {tail(c)}"
c='fig3c-offset-age'; NOTE[c]=f"Older adults are lower in all six comparisons: before the task {dp(N(c),RG,OP)}; after it {dp(N(c),RG,OQ)}. {tail(c)}"
c='fig3c-offset-younger-no-change'; NOTE[c]=f"Post minus pre is {dp(N(c),RG,AY)}. The paired test, a variant, gives {paired(c,AY)}. {tail(c)}"
c='fig3c-offset-older-change'; NOTE[c]=f"By the test as written, post minus pre is {dp(N(c),RG,AO)}, so of the two regions the frontal one alone changes. The direction is a decrease, as the text says and against Figure 3c. The paired test gives {paired(c,AO)}. {tail(c)}"
c='fig3d-exponent-age'; NOTE[c]=f"Older adults are lower in all six comparisons: before the task {dp(N(c),RG,OP)}; after it {dp(N(c),RG,OQ)}. {tail(c)}"
c='fig3d-exponent-task'; NOTE[c]=f"The exponent falls in both groups, the reverse of the claim. Younger {dp(N(c),RG,AY)}; older {dp(N(c),RG,AO)}. {tail(c)}"
def er(cid): return f"{min(a[1]['pairs lower'] for a in D[cid]['all'])} to {max(a[1]['pairs lower'] for a in D[cid]['all'])} lower and {min(a[1]['pairs higher'] for a in D[cid]['all'])} to {max(a[1]['pairs higher'] for a in D[cid]['all'])} higher"
def en(cid): n=N(cid); return f"{n['pairs lower']:.0f} of 2016 pairs are significantly lower and {n['pairs higher']:.0f} higher"
def ep(cid): n=D[cid]['paired']; return f"with the paired test {n['pairs lower']:.0f} are lower and {n['pairs higher']:.0f} higher"
c='fig4b-low-alpha-wpli-younger-decrease'; NOTE[c]=f"Post against pre in younger adults, {en(c)}; {ep(c)}. Over all readings {er(c)}. What changes there is goes up, not down. {tail(c)}"
c='fig4c-low-alpha-wpli-older-mixed'; NOTE[c]=f"Post against pre in older adults, {en(c)}; {ep(c)}. Over all readings {er(c)}, so no reading finds changes in both directions. {tail(c)}"
c='fig4e-high-alpha-wpli-younger-decrease'; NOTE[c]=f"Post against pre in younger adults, {en(c)}; {ep(c)}. Over all readings {er(c)}. {tail(c)}"
c='fig4f-high-alpha-wpli-older-decrease'; NOTE[c]=f"Post against pre in older adults, {en(c)}; {ep(c)}. Over all readings {er(c)}. {tail(c)}"
c='fig4g-high-alpha-wpli-age-pre'; NOTE[c]=f"Older against younger adults before the task, {en(c)} in older adults. Over all readings {er(c)}. {tail(c)}"
c='fig4-high-alpha-wpli-no-age-post'; NOTE[c]=f"The age difference is there after the task too, and on more pairs than before it under the adopted readings: {en(c)} in older adults. Over all readings {er(c)}. In low alpha no pair differs. {tail(c)}"
def t2(cid,t): n=N(cid); return ' and '.join(f"{n[f'z {q} {t}']:.2f}" for q in ET)
c='table2-low-alpha-efficiency'; NOTE[c]=f"For Eglob and Eloc, task z is {t2(c,'task')} (Table 2 has -4.74 and -4.59), age z {t2(c,'age')} (-2.17 and -2.22) and interaction z {t2(c,'interaction')} (2.78 and 2.85). None of the six terms is significant with the sign of Table 2; efficiency tends to rise after the task. {tail(c)}"
c='table2-high-alpha-efficiency'; NOTE[c]=f"For Eglob and Eloc, task z is {t2(c,'task')} (Table 2 has -6.91 and -6.43), age z {t2(c,'age')} (-6.05 and -5.79) and interaction z {t2(c,'interaction')} (3.16 and 2.89). The two age terms match Table 2; the task and interaction terms do not, so two of six hold. {tail(c)}"
c='fig5a-low-alpha-efficiency-no-age-difference'; NOTE[c]=f"Older minus younger, before the task, {dp(N(c),ET,OP)}; after it {dp(N(c),ET,OQ)}. {tail(c)}"
c='fig5a-low-alpha-efficiency-younger-decline'; NOTE[c]=f"Post minus pre in younger adults is {dp(N(c),ET,AY)}; the paired test gives {paired(c,AY,ET)}. The means rise. {tail(c)}"
c='fig5a-low-alpha-efficiency-older-no-change'; NOTE[c]=f"Post minus pre in older adults is {dp(N(c),ET,AO)} by the test as written. The paired test, a variant, gives {paired(c,AO,ET)}, both increases, so the absence holds only for the test that ignores the pairing. {tail(c)}"
c='fig5b-high-alpha-efficiency-age-baseline'; NOTE[c]=f"Older minus younger before the task is {dp(N(c),ET,OP)}; after it {dp(N(c),ET,OQ)}. {tail(c)}"
c='fig5b-high-alpha-efficiency-younger-decline'; NOTE[c]=f"Post minus pre in younger adults is {dp(N(c),ET,AY)}; the paired test gives {paired(c,AY,ET)}. {tail(c)}"
c='fig5b-high-alpha-efficiency-older-change'; NOTE[c]=f"Post minus pre in older adults is {dp(N(c),ET,AO)}; the paired test gives {paired(c,AO,ET)}. The figure, which marks both as not significant, agrees with this. {tail(c)}"
RESULT={k:f"**Result: {W[D[k]['out']]}.** {v}" for k,v in NOTE.items()}
ASSUMED=[k for k in D if len(counts(k))>1 or D[k]['noica'][0]!=D[k]['out']]
CAUTION='A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper\'s method.'
HEADER='''# Reproducing Yang et al. (2025) from OpenNeuro ds005385

**Paper.** Yang X, Li C, and colleagues (2025). The Differential and Interactive Effects of Aging and Mental Fatigue on
Alpha Oscillations: A Resting-State Electroencephalography Study. *Brain Sciences* 15(6), 546.
[doi:10.3390/brainsci15060546](https://doi.org/10.3390/brainsci15060546). The claims file was written from the version of
record (full text from PubMed Central, PMC12191227, and the publisher's PDF for the figures).

**Dataset.** [OPENNEURO:ds005385](https://openneuro.org/datasets/ds005385/versions/1.0.3), snapshot 1.0.3
([doi:10.18112/openneuro.ds005385.v1.0.3](https://doi.org/10.18112/openneuro.ds005385.v1.0.3)), the resting EEG of the
Dortmund Vital Study. The paper names no version; it accessed the dataset on 14 December 2024, when 1.0.2 was the newest.
Snapshot 1.0.3, the newest published one, is used because it holds the same data. Compared by identifier while preparing, all four
snapshots have the same 17,543 files and differ only in `README.md`, `CHANGES` and `dataset_description.json`. The next
cell prints the identifier of each recording read.

**What is used.** Eyes-closed recordings of session 1, before (`acq-pre`) and after (`acq-post`) the 2 h task block, of
participants aged 20 to 34 and 51 to 70 (claims file, M1). Nothing comes from outside the dataset.

**Random numbers.** None are drawn. The ICA starts from the identity matrix, as EEGLAB's `runica` does, so there is no
seed to vary.'''
CHECK1='''The two age groups hold 203 and 230 participants, 433 in all. The paper keeps 198 and 227 (425) and says 11 were excluded, so its
numbers need 436 before exclusion, three more than the files hold. The ages and the shares of women agree with the paper's
to within the exclusions. Sampling rate, units, reference and electrode names agree between the sidecars and the EDF
headers. One participant's files (sub-075) list Fp2 before Fp1, which the helper puts in order. The declared durations are
within a second of the files' (the files end in padding, shown below). No recording is deposited twice.'''
CHECK2='''The 60 s limit is an assumption; the paper gives "insufficient data length" as a reason and no number. The
limits tried around it change the groups by a few percent. Alpha is higher with the eyes closed in nearly all of the participants sampled
(every 18th), at both times, so the eyes-closed label is consistent with the data.'''
CHECK3='''The files carry no acquisition times, so the order of the two visits to the recording room cannot be read from them. The electrode offsets
bear on it. They are smallest in the recording labelled pre, eyes closed, grow to the eyes-open recording a few
minutes later in nearly every participant, and are larger still in both recordings labelled post. That is what a drift from an
amplifier zeroed at the start of the session gives if pre was recorded first. It supports the labels of the files and does not prove them, since the amplifier could
have been zeroed again between recordings. It matters below, where the task effects run opposite to the paper's.'''
METHODS='''## How the open details are handled

The claims file names the readings the paper allows (M2 to M8). Each claim below is judged under one set of adopted readings, and
the cell prints the outcome under every other one. The adopted readings and why:

| Detail | Adopted | Why | Other readings run |
|---|---|---|---|
| 1/f-corrected power (M3) | log spectrum minus aperiodic fit, mean over the band | Methods 2.3, Equation 1, defines the log-power spectrum as P = L + sum of peaks, so taking away L leaves P - L | ratio in linear units; the fitted peaks alone |
| Discarded "pieces" (M2) | 6 s windows holding a sample beyond 100 uV | 6 s is the only window length the paper gives, and no joins are left inside a window | the samples alone, the rest joined |
| wPLI segments (M7) | 6 s | the same; mean wPLI then falls in the range of Figure 4 | each uninterrupted piece |
| Network threshold (M8) | share of strongest edges kept | the range 0.20 to 0.45 is usual for network density, and the paper cites work on proportional thresholds | absolute wPLI |
| Local efficiency (M8) | plain mean, as Equation 8 | the paper's own equation | the toolbox's weighted version |
| Coding and rescaling (M5) | treatment coding, pre and younger as references; min-max then (y(n - 1) + 0.5)/n | claims file, (a) | sum-to-zero coding; end values moved inside by 0.001 |
| Post hoc tests (M6, M7) | rank-sum, Bonferroni over the 4 comparisons of a panel, or 2016 pairs | Methods 2.6 as written | signed-rank test for pre against post; the larger families |

**Automatic stand-ins for work done by eye (Methods 2.2, steps 3 and 4), an assumption in every claim.** Before the ICA, 1 s windows in which a
tenth of the channels pass 500 uV are left out. Components that ICLabel calls eye or muscle with probability 0.9 or more,
EEGLAB's default, are removed. Each claim is also tested without removing any component. An outcome is marked as assumed when it changes with a reading or
without the component removal.

**Mixed model.** glmmTMB is an R package; the same model (beta family, logit link, one intercept per participant, Laplace
approximation) is fitted in the helper. While preparing, it recovered simulated effects, agreed with 15-point adaptive
quadrature to within 0.1 in z on three simulated data sets, and agreed with statsmodels' beta regression when there is no participant effect.

**Exchanged labels.** Each cell also gives the outcome with pre and post exchanged. It decides nothing; the reason is in the
section on the direction of the task effects.'''
_v=list(D.values()); _n=lambda k:sum(d['out']==k for d in _v); _s=lambda k:sum(d['swap'][0]==k for d in _v)
MIRROR='''## Direction of the task effects

The age effects match the paper and the task effects are reversed. The next cell compares all 36 z values of Table 1 with those here,
and with those found when pre and post are exchanged.'''
DIFF='''**How the analysis differs from the paper's.** Artifact rejection by eye and by hand-picked ICA components is replaced by fixed rules. The
participants excluded are this attempt's, not the paper's (196 younger and 222 older here). Fpz, AFz, P9, P10 and Iz, which Figure 1a shows, were not recorded, so the
frontal region has 15 of 17 electrodes and the occipital one 17 of 20. wPLI and networks use the 64 recorded electrodes. The mixed model is a Python fit of the model glmmTMB fits. Where
the paper leaves a detail open, one reading is adopted and every other one is shown.'''
SUMMARY=f'''## Summary

{CAUTION}

| Claim | Outcome | Rests on an assumed reading | With pre and post exchanged |
|---|---|---|---|
'''+'\n'.join(f"| {k} | {W[d['out']]} | {'yes' if k in ASSUMED else 'no'} | {W[d['swap'][0]]} |" for k,d in D.items())+f'''

Of {len(D)} claims, {_n('reproduced')} are reproduced, {_n('partially_reproduced')} partially and {_n('not_reproduced')} not.

**What holds.** The age effects: older adults have lower high-alpha power, offset, exponent, high-alpha wPLI and high-alpha
efficiency, with z values near the paper's.

**What does not.** The task effects. In these files low-alpha power rises after the task and the exponent and offset fall. The
paper reports the reverse. With pre and post exchanged, the task and interaction terms of Table 1 come close to the paper's in sign, and for the task terms in size
(figure above). One explanation is that pre and post were exchanged somewhere in the paper's analysis. The electrode offsets support the files'
labels, but the files hold no acquisition times that would settle it. The exchange does not explain everything: the network efficiencies
of Table 2 and the high-alpha wPLI changes are not recovered either way.

{DIFF}

**What was found about the dataset.**

- Recording times are not in the files (no `scans.tsv`, no start time), so the order of pre and post cannot be checked directly.
- The README says to ignore the physical minimum and maximum in the EDF headers. They are the only scale the files carry, differ between
  files by a factor of about 22, and are right wherever this could be checked.
- Most EDF files end in up to a second of padding at the digital minimum, which reads as a step of up to -16 mV on every channel.
- Event onsets are in ms, where BIDS asks for seconds; there are no start and end markers, which the paper's step 7 uses; and serial trigger codes are not described.
- Figure 1a of the paper shows five electrodes the files do not hold, and lacks six that they do.
- The paper's counts (425 kept, 11 excluded) need three more participants than the two age groups hold.'''
E
echo
```

```
ica = ICA(n_components=None, method="picard", max_iter=500,
                  fit_params=dict(ortho=False, extended=True, tol=1e-3, w_init=np.eye(len(x))))
        ica.fit(raw, decim=3)   # every third sample; the mixing is instantaneous, so the rate does not matter

440 660 220 total 635 failed [] mem 1377
660 900 206 total 602 failed [] mem 1379
redo total sub-159 post None 63 162.0
redo total sub-180 post None 63 186.0
redo total sub-206 pre None 62 126.0
redo total sub-206 post None 63 0.0
redo total sub-026 pre None 62 78.0
Sat Jan  2 06:19:06 UTC 2027
Shell cwd was reset to
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/^HEADER=.*$/&/; s/\*\*Paper.\*\* Yang X, Li C, and colleagues (2025)\./**Paper.** Yang et al. (2025)./; s/so the order of the two visits to the recording room cannot be read from them/so the order of pre and post cannot be read from them/' texts.py
run(){ cp f2/alpha_fatigue.py dev/; L/bin/python build.py dev/d.ipynb && (cd dev; DEVDIR=$TMPDIR/w/f2 IPYTHONDIR=$TMPDIR/ipy JUPYTER_RUNTIME_DIR=$TMPDIR/jr timeout 900 ../L/bin/python -m nbconvert --to notebook --execute --allow-errors d.ipynb --output e.ipynb 2>&1 | tail -1); rm -f img/*; L/bin/python dump.py dev/e.ipynb img > dev.txt; grep -n "^ERROR" -A8 dev.txt | head -30; }
ls f2/*.pkl; echo 0 > /dev/null; cp texts.py texts_full.py
# first pass: numbers only
cat > texts.py <<'E'
HEADER='# x';RESULT={};SUMMARY='## Summary';CHECK1='x';CHECK2='x';CHECK3='x';METHODS='x';MIRROR='x'
E
run; cp texts_full.py texts.py; cp f2/D.json D.json; L/bin/python - <<'E'
exec(open('texts.py').read())
for k,v in RESULT.items():print(k,'::',v,'\n')
print(ASSUMED);print(SUMMARY[:200]);print(_n('reproduced'),_n('partially_reproduced'),_n('not_reproduced'))
E
awk '/sanity|finding-/{p=1} /claim:/{p=0} p' dev.txt | cut -c1-230 | grep -v "^ *low \|^ *high \|^ *exponent \|^ *offset " ; date -u
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/b3byv4i7u.txt

Preview (first 2KB):
f2/R0.pkl
f2/R220.pkl
f2/R440.pkl
f2/R660.pkl
[NbConvertApp] Writing 3291417 bytes to e.ipynb
table1-low-alpha-task :: **Result: not reproduced.** Low-alpha power is higher after the task than before it, the reverse of the claim. Task z is frontal 8.50, middle 10.49, occipital 8.14, where Table 1 has -7.69, -8.56 and -8.55; over all readings z is frontal 6.75 to 11.60, middle 8.20 to 13.29, occipital 5.37 to 11.29. All 24 readings of the open details give this outcome, and so does the analysis without removing ICA components. With pre and post exchanged it would be reproduced. See the finding on the direction of the task effects. 

table1-low-alpha-age :: **Result: partially reproduced.** Older adults have lower low-alpha power in every region, with age z frontal -1.86, middle -2.49, occipital -1.69 (Table 1 has -2.57, -3.11 and -2.17), significant in the middle region only. Over all readings z is frontal -2.14 to -1.52, middle -2.98 to -2.19, occipital -1.87 to -1.08. All 24 readings of the open details give this outcome, and so does the analysis without removing ICA components. With pre and post exchanged it would be partially reproduced. 

table1-low-alpha-interaction :: **Result: not reproduced.** Interaction z is frontal -0.75, middle -1.93, occipital -0.52, negative where Table 1 has 3.51, 4.43 and 3.66. Low alpha rises after the task, and it rises less in older adults. Over all readings z is frontal -1.94 to -0.75, middle -2.76 to -1.93, occipital -1.69 to -0.52. All 12 readings of the open details give this outcome, and so does the analysis without removing ICA components. With pre and post exchanged it would be not reproduced. 

...
</persisted-output>
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/b3byv4i7u.txt",
 "allow_large": true
}
```

```
1	f2/R0.pkl
2	f2/R220.pkl
3	f2/R440.pkl
4	f2/R660.pkl
5	[NbConvertApp] Writing 3291417 bytes to e.ipynb
6	table1-low-alpha-task :: **Result: not reproduced.** Low-alpha power is higher after the task than before it, the reverse of the claim. Task z is frontal 8.50, middle 10.49, occipital 8.14, where Table 1 has -7.69, -8.56 and -8.55; over all readings z is frontal 6.75 to 11.60, middle 8.20 to 13.29, occipital 5.37 to 11.29. All 24 readings of the open details give this outcome, and so does the analysis without removing ICA components. With pre and post exchanged it would be reproduced. See the finding on the direction of the task effects. 
7	
8	table1-low-alpha-age :: **Result: partially reproduced.** Older adults have lower low-alpha power in every region, with age z frontal -1.86, middle -2.49, occipital -1.69 (Table 1 has -2.57, -3.11 and -2.17), significant in the middle region only. Over all readings z is frontal -2.14 to -1.52, middle -2.98 to -2.19, occipital -1.87 to -1.08. All 24 readings of the open details give this outcome, and so does the analysis without removing ICA components. With pre and post exchanged it would be partially reproduced. 
9	
10	table1-low-alpha-interaction :: **Result: not reproduced.** Interaction z is frontal -0.75, middle -1.93, occipital -0.52, negative where Table 1 has 3.51, 4.43 and 3.66. Low alpha rises after the task, and it rises less in older adults. Over all readings z is frontal -1.94 to -0.75, middle -2.76 to -1.93, occipital -1.69 to -0.52. All 12 readings of the open details give this outcome, and so does the analysis without removing ICA components. With pre and post exchanged it would be not reproduced. 
11	
12	table1-high-alpha-age :: **Result: reproduced.** Age z is frontal -6.93, middle -6.36, occipital -7.04, close to Table 1 (-6.14, -6.43, -6.17). Over all readings z is frontal -7.91 to -6.86, middle -7.74 to -6.34, occipital -8.06 to -7.03. All 24 readings of the open details give this outcome, and so does 
[... 231 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (one message, the task prompt) made me **author** of a reproduction attempt in the reproduction registry (repo ` branch `attempt/yang-2025-differential`). Follow `docs/protocol.md` (version **pilot-21**) exactly, steps 1 to 5 of "Author", then `python tools/entry.py handover entries/<name>` (step 6). Target: doi:10.3390/brainsci15060546 on OPENNEURO:ds005385, snapshot 1.0.3 (DOI 10.18112/openneuro.ds005385.v1.0.3).

Constraints stated by the user (keep applying):
- Do not read `docs/pilot-notes.md` or other attempts (only the fouke-2025 example was allowed). Do not change a claim's statement, expected values or criterion in `claims/yang-2025-differential.yaml`.
- Read the files anonymously, at `urls[0]` of the pinned snapshot, into memory. "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."
- "Do not verify your own work." "Do not commit or push: the workflow commits your changes."
- Lock, check and run with `python tools/entry.py lock|all entries/<name>`.
- Draw the plots the protocol asks for, and look at each one in the executed copy before finishing (save image to a temp file and open it).
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53246893092". Date 2027-01-02.
- Prose: plain, no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": ".
- Never choose a claim's method silently; cite the paper passage, run every reading, adopt the best-supported as a stated assumption, and record questions for the paper's authors (`methods_unavailable` finding). Ask a reader (questions/<paper>.yaml) only if the claims file misreads the paper (none so far).
- Every command in the foreground; time subsets before long commands.
- Time: run started 04:17 UTC, stopped 09:17 UTC. **At 08:32 UTC stop analysing and finish.** Check `date -u`.
- Final message = concise report: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions to a reader if any; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed.

System-turn instructions also in force: make slow commands finish sooner (split independent parts to run in parallel in one tool call; measuring scripts about a minute unless longer is needed; do not skip checks, overload the machine or lower reliability); keep the user updated with short messages when there is something to tell; use `$TMPDIR` for temp files; before deleting something I did not create, look at it and ask if needed; private information about the user stays out of outside requests; they/them for anyone whose pronouns are not stated; default to the sandbox.

## 2. Key Technical Concepts

- EDF streaming → 250 Hz → FIR 0.5 to 45 Hz + 50 Hz notch → gross 1 s windows left out → extended-infomax ICA (Picard, identity start, tol 1e-3, decim 3) → ICLabel eye/muscle ≥ 0.9 removed → FCz restored, average reference → ±100 uV discard under two readings → Welch 6 s Hamming + FOOOF → alpha power (3 readings), offset, exponent; wPLI (Hilbert, 2 discard × 2 segment readings) → BCT efficiencies at 26 thresholds (proportional/absolute; Eloc Eq. 8 or toolbox).
- Beta GLMM with a random intercept by Laplace approximation, own Python implementation; Wilcoxon rank-sum / signed-rank with Bonferroni.
- Outcomes judged under BASE readings; all other readings, a no-ICA variant, and pre/post exchanged are printed for each claim. `assumed: true` only where the outcome varies across readings or without ICA removal.
- No random numbers anywhere, so no seed statements or `seed_sensitive` are needed.

## 3. Files and Code Sections

**Entry, `entries/yang-2025-differential/` (created by me):**
- `alpha_fatigue.py`: final helper (also copied to `$TMPDIR/w/f2/` and `dev/`). Contains list_files, read_edf (cuts padding, canonical ELECTRODES order), filtered, gross_mask, remove_components (loops n from 64 down so `w_init=np.eye(n)` fits rank-deficient data), spectral, wPLI, network, measures, process, offsets, alpha_power, process_all, groups, breaks, GLMM/post_hoc/edge_tests.
- `requirements.in` (fooof, matplotlib, mne, mne-icalabel, numba, numpy, onnxruntime, pandas, python-picard, scikit-learn, scipy), `requirements.lock.txt` (locked, Python 3.13, numpy 2.5.5, mne 1.13.2, scipy 1.18.1), `entry.yaml` (python "3.13", notebook `reproduce_yang_2025_differential.ipynb`, runtime_minutes 50, helper, related `openneuro:ds005385/1.0.3` uses_data and the doi reproduces).
- **NOT yet written:** `reproduce_yang_2025_differential.ipynb` (made by build.py), `README.md`.
- **NOT yet written:** `attempts/yang-2025-differential-01.yaml`.

**Working files in `$TMPDIR/w` (/tmp/claude-1001/w):**
- `build.py`: builds the notebook. `L/bin/python build.py` with no argument writes the real notebook into the entry; with an argument (`dev/d.ipynb`) it writes the dev version that loads pickles from `$DEVDIR` and dumps `D.json`. It `exec`s `texts.py`.
- `texts.py` (= `texts_full.py`): HEADER, CHECK1-3, METHODS, MIRROR, DIFF, SUMMARY, NOTE{} / RESULT{} (text per claim generated from `D.json`), ASSUMED list, CAUTION sentence. NOTE{} can be reused for the attempt's `notes`.
- `D.json`: per-claim outcome, numbers, all readings, variants, noica, swap, paired.
- `f2/R0,R220,R440,R660.pkl`: the full 866-recording results with the final helper in the locked environment (deterministic, so the final run should give the same numbers on the same CPU type).
- `L/`: venv from the lock + nbconvert, nbformat, pyyaml. `v/`: older venv. `dump.py <nb> <imgdir>` prints outputs and saves PNGs; `dev.txt`, `img/`.

Shell helper used (dev execution, about 2 to 3 min):
```
cp f2/alpha_fatigue.py dev/; L/bin/python build.py dev/d.ipynb && (cd dev; DEVDIR=$TMPDIR/w/f2 IPYTHONDIR=$TMPDIR/ipy JUPYTER_RUNTIME_DIR=$TMPDIR/jr timeout 900 ../L/bin/python -m nbconvert --to notebook --execute --allow-errors d.ipynb --output e.ipynb | tail -1); rm -f img/*; L/bin/python dump.py dev/e.ipynb img > dev.txt; grep -n "^ERROR" -A8 dev.txt
```

Notebook cell tags: `sanity` (3 cells), `finding-edf-scale`, `finding-edf-padding`, `finding-events`, `finding-montage`, `claim:<id>` for all 38 claims, `finding-task-direction` (Table 1 z comparison, scatter, outcome summary). Output of the last run is in `/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/b3byv4i7u.txt` (only the first 2 KB seen so far).

**Formats.** Attempt record (schema_version 3): id, datasets[{archive, id, version, doi, relation: primary}], paper, date, entry, provenance, outcomes[{claim, outcome, notebook, output, notes, deviations, assumed, measured?}], findings[{kind, statement, about, severity, notebook, output, versions?}]. No claim has `expected` values, so no `measured`. Findings of kind `other`/`selection_undocumented` need `about`; data findings need `severity`; critical/major data findings need notebook + output. Look at `attempts/fouke-2025-01.yaml` and `entries/fouke-2025/README.md` for style. README needs the outcome table, which checks were made, and the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Notebook "## Summary" must carry it too (it does). `handover` strips markdown cells starting "**Result:" and everything from "## Summary".

Nothing that I did not create has been changed.

## 4. Errors and fixes

- `specparam==1.1.1` does not exist → `fooof` 1.1.1.
- Runtime 22 s per recording → decimated ICA, tol 1e-3, compiled Gaussian in FOOOF (identical to 1e-8), 50 Hz wPLI samples, faster Floyd-Warshall; now about 2.9 s per recording over 4 workers, about 42 min for all.
- EDF tails padded with the digital minimum → cut in read_edf.
- GLMM overflow / SVD failure → parameters clipped, Newton steps limited; efficiencies of exactly 0 clipped to 0.001.
- sub-075 lists Fp2 before Fp1 → canonical channel order.
- `w_init` shape error on 5 rank-deficient recordings (sub-026 pre, sub-159 post, sub-180 post, sub-206 pre and post) → loop over n; the five were redone, no failures left.
- eeg.json duration differs from the file's by 0 or -1 s → the cell prints the range.

## 5. Problem Solving: checks run and what they showed

- Snapshots 1.0.0 to 1.0.3: same 17,543 files, differing only in README.md, CHANGES, dataset_description.json. No duplicate EDF identifiers, no identical samples.
- Groups: 203 younger (27.15 ± 3.92, 66.0% F), 230 older (59.48 ± 5.75, 57.8% F); paper 198 and 227 with 11 excluded (needs 436, files hold 433).
- Header scale: samples fall on the 0.5 uV grid under the header's scale, pass; scales vary 22-fold (0.023 to 0.5 uV/bit); README says to ignore these values.
- Padding 40 to 960 ms in 830 of 866 files, reading -16384 to -749 uV. Onsets in ms; 47 recordings with undescribed S codes; 14 with inner breaks; sub-230 pre only 60 s; no scans.tsv. Fig 1a electrodes not recorded: Fpz, AFz, P9, P10, Iz; recorded but not in it: FT9, FT10, TP9, TP10, PO9, PO10.
- Eyes closed > open alpha in 23/24 (pre) and 22/24 (post). Electrode offsets: median 269 (pre EC), 609 (pre EO), 1111 (post EC), 1129 uV (post EO); EO > EC pre in 96.8%, post > pre EC in 81.3%. This supports the files' pre/post labels, without proving them.
- GLMM: recovers simulated effects, within about 0.06 in z of 15-point quadrature on 3 simulated sets, agrees with statsmodels BetaModel without a participant effect. Not checked against glmmTMB (no R). Efficiencies match bctpy (Eglob, and local=2 version).
- Key result: task effects run opposite to the paper (task z of low alpha positive, exponent and offset negative); with pre/post exchanged, Table 1 correlation for the task term goes from about -0.95 to +0.95 (numbers from the earlier random-start run). Age effects match.
- Spectral claims unchanged when the 6 extra electrodes are added (earlier run).
- Plots: all were viewed in contact sheets from the earlier run and looked fine apart from legends overlapping points in the wPLI plots; legend since moved outside the axes, **not yet viewed again**.

Outcomes in the earlier (random ICA start) run: 15 reproduced, 2 partial, 21 not. Reproduced: table1-high-alpha-age, -high-alpha-no-task-effect, -offset-age, -offset-no-interaction, -exponent-age, discussion-exponent-older-steepen-less, fig3b-high-alpha-age, fig3b-high-alpha-younger-no-change, fig3c-offset-age, fig3c-offset-younger-no-change, fig3d-exponent-age, fig4g, fig5a-no-age-difference, fig5a-older-no-change, fig5b-age-baseline. Partial: table1-low-alpha-age, fig3c-offset-older-change. All others not reproduced. Assumed (outcome varied): fig3c-offset-older-change, fig4c, fig5a-low-alpha-efficiency-older-no-change. In the final-helper run, seen so far: table1-low-alpha-task z 8.50/10.49/8.14 (not), low-alpha-age -1.86/-2.49/-1.69 (partial), low-alpha-interaction -0.75/-1.93/-0.52 (not; exchanged now also "not reproduced", earlier partial). The rest must be read from the output file or D.json.

Planned findings: 
1. task direction reversed against the paper (kind `other`, `about: paper`, cell finding-task-direction, with the offset evidence; asks whether pre and post were exchanged); 
2. EDF scale README note wrong (metadata_error, minor); 
3. EDF padding (format_error, minor); 
4. events: ms onsets, undescribed codes, no start/end markers (metadata_error/insufficient, minor); 
5. no acquisition times (metadata_insufficient, minor); 
6. montage mismatch (other, about data, minor); 
7. participant counts (paper_inconsistency); 
8. `methods_unavailable` question(s) to the authors: formula of 1/f-corrected power, artifact and component rejection, excluded participants, discarded piece length, wPLI segments, threshold meaning and Eloc version, beta rescaling and coding, Bonferroni families and pairing. The paper's own contradictions are in the claims file's opening comment.

Protocol points noted for the report: the seed rule assumes claim-level randomness, while one ICA feeds all claims (used a deterministic start); `assumed` is unclear when every outcome rests on a stand-in that does not change it; "mismatch between files and paper is about the data" conflicts with "nothing wrong in the files" for the pre/post reversal; M7 says 2016 pairs of 64 electrodes but restoring FCz makes 65 (used the 64 recorded); listing the identifier of each of 866 files in the header (printed in the first code cell); any text edit forces a full re-run of about 45 min; the prompt names 1.0.3 while the paper's access date fits 1.0.2 (same data).

## 6. All user messages

- The task prompt summarised in section 1 (the only user-written message).
- A message with the text of the `dataviz` skill (loaded by my Skill call).
- The request for this summary, text only.

## 7. Pending Tasks

1. Read the numbers of the final-helper run (b3byv4i7u.txt, `dev.txt`, `D.json`) and correct fixed wording in `texts.py` that no longer matches (kept counts 196/222, "six comparisons", "one alone significant", MIRROR/SUMMARY claims about interaction terms, "in low alpha no pair differs", "no reading finds changes in both directions", "more pairs than before", "two of six hold", "None of the six", scale factor 22).
2. Rebuild the dev notebook with the full texts, look at the plots again.
3. Write the real notebook (`L/bin/python build.py`), README.md, and the attempt record; run `python tools/entry.py check`, then `python tools/entry.py all entries/yang-2025-differential` (about 45 min, foreground), by about 07:30 at the latest.
4. Look at each plot in `executed/yang-2025-differential/`, compare text with numbers, set runtime_minutes, run `check` again and `handover`.
5. Final report.

## 8. Current Work

At about 06:20 UTC I had finished the full recomputation with the final helper (866 recordings, no failures) and run the dev notebook on it with placeholder texts, which wrote a fresh `D.json`; the texts were then generated from it and printed. The output was too large to show and is saved in b3byv4i7u.txt. No error lines were visible in the part seen; that has to be confirmed.

## 9. Optional Next Step

Check `date -u`, read b3byv4i7u.txt in full, fix the texts, then build the real notebook and start the final `all` run, writing the README and attempt record in parallel. This continues the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; wc build.py texts.py; cat texts.py; git -C  status --short
```

```
Sat Jan  2 06:28:53 UTC 2027
  574  4685 39649 build.py
  170  2786 19521 texts.py
  744  7471 59170 total
import json as _json, os as _os
D=_json.load(open(_os.environ.get('DJSON','D.json')))
F=_json.load(open('facts.json')) if _os.path.exists('facts.json') else {}
RG=('frontal','middle','occipital'); ET=('Eglob','Eloc')
def pf(p):
    if p>=0.9995: return 'p = 1'
    return f'p = {p:.1e}' if p<0.001 else f'p = {p:.3f}' if p<0.1 else f'p = {p:.2f}'
def zs(n,keys=RG,t=''): return ', '.join(f"{k}{t} {n['z '+k+t]:.2f}" for k in keys)
def rng(cid,key): 
    v=[a[1][key] for a in D[cid]['all']]; return f'{min(v):.2f} to {max(v):.2f}'
def zr(cid,keys=RG): return ', '.join(f"{k} {rng(cid,'z '+k)}" for k in keys)
def dp(n,keys,c): return ', '.join(f"{k} {n[f'd {k} {c}']:+.3f} ({pf(n[f'p {k} {c}'])})" for k in keys)
def counts(cid):
    c={}
    for a in D[cid]['all']: c[a[0]]=c.get(a[0],0)+1
    return c
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat build.py
```

```
<persisted-output>
Output too large (38.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/bws382ewf.txt

Preview (first 2KB):
import sys,yaml,nbformat as nbf,textwrap
ROOT=''
DEV=len(sys.argv)>1
C=yaml.safe_load(open(ROOT+'claims/yang-2025-differential.yaml'))['claims']
exec(open('texts.py').read())   # HEADER, RESULT{}, SUMMARY, CHECK texts
cells=[]
def md(t):cells.append(nbf.v4.new_markdown_cell(t.strip()))
def code(t,*tags):
    c=nbf.v4.new_code_cell(textwrap.dedent(t).strip());c.metadata['tags']=list(tags) if tags else []
    if not tags:c.metadata={}
    cells.append(c)
md(HEADER+'\n\n| Claim | Source | Status |\n|---|---|---|\n'+'\n'.join(f"| {c['id']} | {c['source']} | tested |" for c in C))
code('''
import itertools
import json
import time
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/b6nujsjgh.txt

Preview (first 2KB):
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
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/fouke-2025-01.yaml entries/fouke-2025/README.md; cat entries/yang-2025-differential/entry.yaml; ls entries/yang-2025-differential
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/bz5ot591y.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/b6nujsjgh.txt",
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/bz5ot591y.txt",
 "offset": 300,
 "allow_large": true
}
```

```
300	- kind: other
301	  about: data
302	  statement: The `dist` series of the Danionella files does not agree with the positions; over the
303	    first 35 s of a trial its sum is a median 1.11 times the path length of the smoothed
304	    positions, with a 5th to 95th percentile of 0.31 to 3.79. The paper's speed check uses it,
305	    though computing the check from positions passes the same trials.
306	- kind: code_mismatch
307	  statement: The Figure 1D legend gives 26 zebrafish; the paper's code lists 25, its ANOVA
308	    degrees of freedom fit 25, and the dandiset holds 25.
309	- kind: selection_undocumented
310	  about: data
311	  statement: The dandiset holds the 25 zebrafish and 12 Danionella the code keeps after exclusion
312	    (its comments give 28 and 40 recorded). The dandiset does not say that the excluded fish were
313	    left out or why.
314	verifications:
315	- date: '2026-10-14'
316	  kind: agent
317	  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
318	  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
319	    module and the claims file, with the paper's accepted manuscript (PMC12218792). The verifier
[... 392 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/bws382ewf.txt",
 "allow_large": true
}
```

```
1	import sys,yaml,nbformat as nbf,textwrap
2	ROOT=''
3	DEV=len(sys.argv)>1
4	C=yaml.safe_load(open(ROOT+'claims/yang-2025-differential.yaml'))['claims']
5	exec(open('texts.py').read())   # HEADER, RESULT{}, SUMMARY, CHECK texts
6	cells=[]
7	def md(t):cells.append(nbf.v4.new_markdown_cell(t.strip()))
8	def code(t,*tags):
9	    c=nbf.v4.new_code_cell(textwrap.dedent(t).strip());c.metadata['tags']=list(tags) if tags else []
10	    if not tags:c.metadata={}
11	    cells.append(c)
12	md(HEADER+'\n\n| Claim | Source | Status |\n|---|---|---|\n'+'\n'.join(f"| {c['id']} | {c['source']} | tested |" for c in C))
13	code('''
14	import itertools
15	import json
16	import time
17	import warnings
18	from functools import lru_cache
19	
20	import matplotlib.pyplot as plt
[... 555 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/yang-2025-differential.yaml",
 "allow_large": true
}
```

```
1	# Claims for Yang et al. (2025), "The Differential and Interactive Effects of Aging and Mental Fatigue
2	# on Alpha Oscillations: A Resting-State Electroencephalography Study", Brain Sci 15(6) 546,
3	# doi:10.3390/brainsci15060546, tested on OPENNEURO:ds005385.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
6	#
7	# Text read. The version of record, full text as served by PubMed Central (PMC12191227, JATS), in
8	# paper/10.3390-brainsci15060546.txt, with Methods, Tables 1 and 2 and the legends. No PDF was
9	# supplied; the publisher's open access PDF (mdpi.com/2076-3425/15/6/546) was fetched to read
10	# Figures 1 to 5 and the equations. The paper names no supplement and links no analysis code, so no
11	# detail below is settled by code.
12	#
13	# Data the paper used (Methods 2.1, 2.2; Figure 1a). Resting-state EEG of the Dortmund Vital Study,
14	# 608 adults aged 20 to 70, recorded before (pre) and after (post) a 2 h cognitive task battery, 3 min
15	# eyes closed (EC) then 3 min eyes open (EO) each time. 64 channels, reference FCz, 1000 Hz, online
16	# low-pass 250 Hz. Analysed are 198 younger adults (20 to 34 years, mean 27.12, SD 3.92, 66.67%
17	# female) and 227 older adults (51 to 70 years, mean 59.52, SD 5.75, 58.15% female), after 11
18	# exclusions for artifacts or too little data. Variables are low-alpha (8 to 10 Hz) and high-alpha
19	# (10 to 13 Hz) power, aperiodic offset and exponent, wPLI between electrodes, and weighted global
20	# (Eglob) and local (Eloc) network efficiency. Every claim is on these data.
[... 950 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "discard segments band" -A9 dev.txt; grep -n "by band" dev.txt; grep -n "metric    region" -A37 dev.txt; grep -n OPENBLAS -r f2/alpha_fatigue.py; cmp f2/alpha_fatigue.py entries/yang-2025-differential/alpha_fatigue.py && echo same; ls img | head -60; ls img | wc -l; python3 - <<'E'
import json;D=json.load(open('D.json')) if __import__('os').path.exists('D.json') else {}
for c in ('table1-low-alpha-interaction','table1-high-alpha-interaction-occipital','fig4e-high-alpha-wpli-younger-decrease','table2-low-alpha-efficiency','table2-high-alpha-efficiency'): print(c,D[c]['swap'])
E
ls -la D.json f2/D.json
```

```
941:discard segments band  younger pre  younger post  older pre  older post
942-windows       6s  low        0.415         0.425      0.418       0.435
943-windows       6s high        0.380         0.389      0.342       0.343
944-windows   pieces  low        0.278         0.290      0.279       0.308
945-windows   pieces high        0.268         0.270      0.214       0.215
946-samples       6s  low        0.413         0.424      0.419       0.435
947-samples       6s high        0.381         0.389      0.342       0.343
948-samples   pieces  low        0.301         0.311      0.294       0.330
949-samples   pieces high        0.288         0.287      0.229       0.237
950-
1124:Older against younger after the task, pairs lower and higher in older adults, by band: {'low': (0, 0), 'high': (1571, 0)}
1624:  metric    region        term  paper   here  exchanged
1625-     low   frontal        task  -7.68   8.50      -8.50
1626-     low   frontal         age  -2.57  -1.86      -2.19
1627-     low   frontal interaction   3.51  -0.75       0.75
1628-     low    middle        task  -8.55  10.49     -10.49
1629-     low    middle         age  -3.11  -2.49      -3.26
1630-     low    middle interaction   4.42  -1.93       1.93
1631-     low occipital        task  -8.55   8.14      -8.14
1632-     low occipital         age  -2.17  -1.69      -1.90
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat f2/alpha_fatigue.py
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e42009d6-5840-41bc-b4cb-751b90453477/tool-results/bojkwxlzh.txt

Preview (first 2KB):
"""Loading and measures for Yang et al. (2025) on OPENNEURO:ds005385, snapshot 1.0.3.

Where each parameter comes from is said beside it. "M1" to "M8" are the shared methods of
claims/yang-2025-differential.yaml, which cite the paper's Methods 2.2 to 2.6. "ASSUMED" marks a
choice the paper leaves open; "standard" marks a choice that cannot change a result.

Nothing is written to disk. Each EDF file is read into memory from its versioned address, reduced
to per-channel spectral measures, wPLI matrices and network efficiencies, and dropped.
"""
import os

# One linear-algebra thread per process; the recordings are processed in parallel.
for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import io
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; L/bin/python - <<'E'
from PIL import Image;import glob
fs=sorted(glob.glob('img/*.png'))
for k in range(0,len(fs),12):
    ims=[Image.open(f).convert('RGB') for f in fs[k:k+12]]
    W=max(i.width for i in ims);H=max(i.height for i in ims);s=Image.new('RGB',(2*W,6*H),'white')
    for j,i in enumerate(ims): s.paste(i,((j%2)*W,(j//2)*H))
    s.save(f'sheet{k//12}.png');print(s.size)
E
```

```
(2082, 1962)
(2082, 1962)
(2082, 1932)
(1622, 2406)
Shell cwd was reset to
```

**Agent**

The full-data numbers are in: 15 claims reproduced, 3 partial, 20 not. The task effects run opposite to the paper's. I'm now checking the plots, then I'll start the final clean run (about 45 min).

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet0.png"
}
```

Result: no output.

**Message**

[Image: original 2082x1962, displayed at 1988x1874. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet2.png"
}
```

Result: no output.

**Message**

[Image: original 2082x1932, displayed at 1991x1848. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet3.png"
}
```

Result: no output.

**Message**

[Image: original 1622x2406, displayed at 1348x2000. Multiply coordinates by 1.20 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/w; L/bin/python - <<'E'
def sub(f,prs):
    t=open(f).read()
    for a,b in prs:
        assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
    open(f,'w').write(t)
sub('texts.py',[
("    if len(c)==1: return f'All {n} readings","    if len(c)==1: return f'{\"Both\" if n==2 else f\"All {n}\"} readings"),
("readings of the open details give this outcome'","readings of the open details give this outcome'"),
("""def er(cid): return f"{min(a[1]['pairs lower'] for a in D[cid]['all'])} to {max(a[1]['pairs lower'] for a in D[cid]['all'])} lower and {min(a[1]['pairs higher'] for a in D[cid]['all'])} to {max(a[1]['pairs higher'] for a in D[cid]['all'])} higher\"""",
"""def _e(cid,k):
    v=[int(a[1]['pairs '+k]) for a in D[cid]['all']]; return f'{min(v)} to {max(v)} {k}' if max(v)>min(v) else f'{min(v)} {k}'
def er(cid): return _e(cid,'lower')+' and '+_e(cid,'higher')"""),
("efficiency tends to rise after the task. ","Eloc rises significantly after the task. "),
("It matters below, where the task effects run opposite to the paper's.","It matters for every claim that compares pre with post."),
("""The age effects match the paper and the task effects are reversed. The next cell compares all 36 z values of Table 1 with those here,
and with those found when pre and post are exchanged.""","""The next cell compares the 36 z values of Table 1 with those here, and with those found when pre and post are exchanged.
It is a check added by this attempt, not a test the paper describes."""),
("efficiency, with z values near the paper's.","efficiency. The z values are near the paper's for alpha power and high-alpha efficiency, and larger for the offset and exponent. The\nage difference in high-alpha wPLI is there after the task as well, where the paper finds none."),
("""With pre and post exchanged, the task and interaction terms of Table 1 come close to the paper's in sign, and for the task terms in size
(figure above). One explanation""","""With pre and post exchanged, the 12 task z values of Table 1 correlate with the paper's at 0.96, against -0.96 with the files' labels, and 10 of
12 interaction terms have the paper's sign, against 2 (figure above). The low-alpha interaction stays too small to be significant. One explanation"""),
])
sub('build.py',[
('fig.suptitle("Task and interaction terms match Table 1 only when pre and post are exchanged")','fig.suptitle("z values of Table 1 against those here, with pre and post as labelled and exchanged")'),
("""        fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.1), sharey=True)
        for ax, test in zip(axes, ("ranksum", "paired")):
            if what.startswith("older") and test == "paired":
                ax.axis("off"); continue
""","""        tests = ("ranksum", "paired") if what.startswith("post") else ("ranksum",)
        fig, axes = plt.subplots(1, len(tests), figsize=(1.9 + 3.3 * len(tests), 3.1), sharey=True, squeeze=False)
        axes = axes[0]
        for ax, test in zip(axes, tests):
"""),
('"low-alpha power, log10 above the aperiodic fit"','"low-alpha power above 1/f fit (log10)"'),
('"high-alpha power, log10 above the aperiodic fit"','"high-alpha power above 1/f fit (log10)"'),
])
E
grep -n "All {n}" texts.py
cp f2/alpha_fatigue.py dev/; L/bin/python build.py dev/d.ipynb && (cd dev; DEVDIR=$TMPDIR/w/f2 IPYTHONDIR=$TMPDIR/ipy JUPYTER_RUNTIME_DIR=$TMPDIR/jr timeout 900 ../L/bin/python -m nbconvert --to notebook --execute --allow-errors d.ipynb --output e.ipynb | tail -1); rm -f img/*; L/bin/python dump.py dev/e.ipynb img > dev.txt; grep -n "^ERROR" -A8 dev.txt; cmp D.json f2/D.json && echo sameD; ls img|grep -n "1[01]._"; L/bin/python - <<'E'
import re;exec(open('texts.py').read())
for k in NOTE:
  if 'wpli' in k or 'interaction' in k: print(k,NOTE[k])
T='\n'.join([HEADER,CHECK1,CHECK2,CHECK3,METHODS,MIRROR,SUMMARY]+list(NOTE.values()))
print('dash',T.count('—'),T.count('–'),'rather' in T)
E
date -u
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Dangerous rm operation detected: 'img/*'

Claude Code can't follow the directory changes in this command, so it can't tell what that target would remove. This requires explicit approval and cannot be auto-allowed by permission rules.

To let the check see what would be removed, name the folder's whole path in the rm command, keep any wildcard, and leave out the cd. Dangerous rm operation on 'img/*': Claude Code can't follow the directory changes in this command, so it can't tell what that would remove
```

**Agent**

The combined command was blocked because of its `rm img/*` cleanup step, and none of it ran. I don't need to delete anything, so I'll write the new images to a fresh folder.

**Agent calls Bash**

```bash
cd $TMPDIR/w; L/bin/python - <<'E'
def sub(f,prs):
    t=open(f).read()
    for a,b in prs:
        assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
    open(f,'w').write(t)
sub('texts.py',[
("    if len(c)==1: return f'All {n} readings","    if len(c)==1: return ('Both' if n==2 else f'All {n}')+f' readings"),
("""def er(cid): return f"{min(a[1]['pairs lower'] for a in D[cid]['all'])} to {max(a[1]['pairs lower'] for a in D[cid]['all'])} lower and {min(a[1]['pairs higher'] for a in D[cid]['all'])} to {max(a[1]['pairs higher'] for a in D[cid]['all'])} higher\"""",
"""def _e(cid,k):
    v=[int(a[1]['pairs '+k]) for a in D[cid]['all']]; return f'{min(v)} to {max(v)} {k}' if max(v)>min(v) else f'{min(v)} {k}'
def er(cid): return _e(cid,'lower')+' and '+_e(cid,'higher')"""),
("efficiency tends to rise after the task. ","Eloc rises significantly after the task. "),
("It matters below, where the task effects run opposite to the paper's.","It matters for every claim that compares pre with post."),
("""The age effects match the paper and the task effects are reversed. The next cell compares all 36 z values of Table 1 with those here,
and with those found when pre and post are exchanged.""","""The next cell compares the 36 z values of Table 1 with those here, and with those found when pre and post are exchanged.
It is a check added by this attempt, not a test the paper describes."""),
("efficiency, with z values near the paper's.","efficiency. The z values are near the paper's for alpha power and high-alpha efficiency, and larger for the offset and exponent. The\nage difference in high-alpha wPLI is there after the task as well, where the paper finds none."),
("""With pre and post exchanged, the task and interaction terms of Table 1 come close to the paper's in sign, and for the task terms in size
(figure above). One explanation""","""With pre and post exchanged, the 12 task z values of Table 1 correlate with the paper's at 0.96, against -0.96 with the files' labels, and 10 of
12 interaction terms have the paper's sign, against 2 (figure above). The low-alpha interaction stays too small to be significant. One explanation"""),
])
sub('build.py',[
('fig.suptitle("Task and interaction terms match Table 1 only when pre and post are exchanged")','fig.suptitle("z values of Table 1 against those here, with pre and post as labelled and exchanged")'),
("""        fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.1), sharey=True)
        for ax, test in zip(axes, ("ranksum", "paired")):
            if what.startswith("older") and test == "paired":
                ax.axis("off"); continue
""","""        tests = ("ranksum", "paired") if what.startswith("post") else ("ranksum",)
        fig, axes = plt.subplots(1, len(tests), figsize=(1.9 + 3.3 * len(tests), 3.1), sharey=True, squeeze=False)
        axes = axes[0]
        for ax, test in zip(axes, tests):
"""),
('"low-alpha power, log10 above the aperiodic fit"','"low-alpha power above 1/f fit (log10)"'),
('"high-alpha power, log10 above the aperiodic fit"','"high-alpha power above 1/f fit (log10)"'),
])
E
cp f2/alpha_fatigue.py dev/; mkdir -p img2; L/bin/python build.py dev/d.ipynb && (cd dev; DEVDIR=$TMPDIR/w/f2 IPYTHONDIR=$TMPDIR/ipy JUPYTER_RUNTIME_DIR=$TMPDIR/jr timeout 900 ../L/bin/python -m nbconvert --to notebook --execute --allow-errors d.ipynb --output e.ipynb | tail -1); L/bin/python dump.py dev/e.ipynb img2 > dev.txt; grep -n "^ERROR" -A8 dev.txt; cmp D.json f2/D.json && echo sameD; L/bin/python - <<'E'
exec(open('texts.py').read())
for k in NOTE:
  if 'wpli' in k or 'no-interaction' in k: print(k,NOTE[k])
T='\n'.join([HEADER,CHECK1,CHECK2,CHECK3,METHODS,MIRROR,SUMMARY]+list(NOTE.values()))
print('dash',T.count('\u2014'),T.count('\u2013'),'rather' in T)
E
ls img2 | tail -14; date -u
```

```
[NbConvertApp] Converting notebook d.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 3301701 bytes to e.ipynb
sameD
table1-offset-no-interaction Interaction z is frontal -1.03, middle -1.70, occipital -0.99, none significant (smallest p 0.09). Both readings of the open details give this outcome, and so does the analysis without removing ICA components. With pre and post exchanged it would be reproduced.
fig4b-low-alpha-wpli-younger-decrease Post against pre in younger adults, 0 of 2016 pairs are significantly lower and 1 higher; with the paired test 0 are lower and 10 higher. Over all readings 0 lower and 0 to 20 higher. What changes there is goes up, not down. All 16 readings of the open details give this outcome, and so does the analysis without removing ICA components. With pre and post exchanged it would be reproduced.
fig4c-low-alpha-wpli-older-mixed Post against pre in older adults, 0 of 2016 pairs are significantly lower and 3 higher; with the paired test 0 are lower and 256 higher. Over all readings 0 lower and 0 to 256 higher, so no reading finds changes in both directions. The outcome depends on the reading: partially reproduced under 12, not reproduced under 4 of 16. Without removing ICA components it is not reproduced. With pre and post exchanged it would be partially reproduced.
fig4e-high-alpha-wpli-younger-decrease Post against pre in younger adults, 0 of 2016 pairs are significantly lower and 0 higher; with the paired test 0 are lower and 2 higher. Over all readings 0 lower and 0 to 2 higher. All 16 readings of the open details give this outcome, and so does the analysis without removing ICA components. With pre and post exchanged it would be not reproduced.
fig4f-high-alpha-wpli
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/img2/112_3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/img2/136_1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w && L/bin/python build.py; cd  ls; ls attempts | head -3; python tools/entry.py check entries/yang-2025-differential; python tools/entry.py --help | head -30; grep -n "ipykernel\|nbconvert" -n tools/entry.py | head; cat papers/datasets/yang-2025-differential.yaml; ls papers/author-notes | grep yang; python - <<'E'
import nbformat;n=nbformat.read('entries/yang-2025-differential/reproduce_yang_2025_differential.ipynb',4);print(len(n.cells),[c for c in n.cells if 'TODO' in c.source]);import re
print([m for c in n.cells for m in re.findall(r'.{30}\*\*.{20}',c.source) if 'Result' not in m][:20])
E
```

```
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
questions
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && L/bin/python - <<'E'
import re
b=open('build.py').read()
b=b.replace("def md(t):cells.append(nbf.v4.new_markdown_cell(t.strip()))",
"import re as _re\ndef md(t):\n    if not t.startswith('**Result'): t=_re.sub(r'\\*\\*([A-Z][^*\\n]*(?:\\n[^*\\n]*)?)\\*\\*',r'\\1',t)\n    cells.append(nbf.v4.new_markdown_cell(t.strip()))")
b=b.replace("Criterion: {c['criterion']}\")","Criterion: {c['criterion'].replace('*',chr(92)+'*')}\")")
open('build.py','w').write(b)
E
L/bin/python build.py
cat > readme.py <<'E'
import yaml
exec(open('texts.py').read())
T={'table1-low-alpha-task':'Low-alpha power is lower after the task (mixed model)','table1-low-alpha-age':'Low-alpha power is lower in older adults (mixed model)','table1-low-alpha-interaction':'The low-alpha decrease is smaller in older adults (interaction)','table1-high-alpha-age':'High-alpha power is lower in older adults (mixed model)','table1-high-alpha-no-task-effect':'High-alpha power has no task effect','table1-high-alpha-interaction-occipital':'Age and task interact in high-alpha power in the occipital region only','table1-offset-age':'The aperiodic offset is lower in older adults (mixed model)','table1-offset-task-frontal':'The offset rises after the task in the frontal region only','table1-offset-no-interaction':'Age and task do not interact in the offset','table1-exponent-age':'The aperiodic exponent is lower in older adults (mixed model)','table1-exponent-task':'The exponent is higher after the task (mixed model)','table1-exponent-interaction':'The exponent increases more in older adults (interaction)','discussion-exponent-older-steepen-less':'The exponent steepens less in older adults (Discussion)','fig3a-low-alpha-no-age-difference':'Low-alpha power does not differ by age (post hoc)','fig3a-low-alpha-younger-decrease':'Low-alpha power falls after the task in younger adults','fig3a-low-alpha-older-occipital-decrease':'Low-alpha power falls in older adults in the occipital region only','fig3b-high-alpha-age':'High-alpha power is lower in older adults before and after the task','fig3b-high-alpha-younger-no-change':'High-alpha power does not change in younger adults','fig3b-high-alpha-older-middle-change':'High-alpha power changes in older adults in the middle region','fig3c-offset-age':'The offset is lower in older adults before and after the task','fig3c-offset-younger-no-change':'The offset does not change in younger adults','fig3c-offset-older-change':'The offset changes in older adults in the frontal and middle regions','fig3d-exponent-age':'The exponent is lower in older adults before and after the task','fig3d-exponent-task':'The exponent increases after the task in both groups','fig4b-low-alpha-wpli-younger-decrease':'Low-alpha wPLI decreases in younger adults','fig4c-low-alpha-wpli-older-mixed':'Low-alpha wPLI changes in both directions in older adults','fig4e-high-alpha-wpli-younger-decrease':'High-alpha wPLI decreases in younger adults','fig4f-high-alpha-wpli-older-decrease':'High-alpha wPLI mainly decreases in older adults','fig4g-high-alpha-wpli-age-pre':'High-alpha wPLI is lower in older adults before the task','fig4-high-alpha-wpli-no-age-post':'High-alpha wPLI does not differ by age after the task','table2-low-alpha-efficiency':'Task, age and interaction effects on low-alpha efficiency','table2-high-alpha-efficiency':'Task, age and interaction effects on high-alpha efficiency','fig5a-low-alpha-efficiency-no-age-difference':'Low-alpha efficiency does not differ by age','fig5a-low-alpha-efficiency-younger-decline':'Low-alpha efficiency declines in younger adults','fig5a-low-alpha-efficiency-older-no-change':'Low-alpha efficiency does not change in older adults','fig5b-high-alpha-efficiency-age-baseline':'High-alpha efficiency is lower in older adults before the task','fig5b-high-alpha-efficiency-younger-decline':'High-alpha efficiency declines in younger adults','fig5b-high-alpha-efficiency-older-change':'High-alpha efficiency changes in older adults'}
assert list(T)==list(D)
R='''# Yang et al. (2025) from OpenNeuro ds005385

Tests the findings of [Yang et al. (2025)](https://doi.org/10.3390/brainsci15060546) on
[OPENNEURO:ds005385](https://openneuro.org/datasets/ds005385/versions/1.0.3), snapshot 1.0.3, the resting EEG of the Dortmund
Vital Study. It uses the eyes-closed recordings of session 1, before and after a 2 h task block, of 203 younger (20 to 34) and
230 older (51 to 70) adults, of whom 196 and 222 have enough clean data.

| Claim | Outcome |
|---|---|
'''+'\n'.join(f"| {T[k]} | {W[D[k]['out']].capitalize()}{' (assumed)' if k in ASSUMED else ''} |" for k in D)+'''

"Assumed" marks an outcome that changes with a method detail the paper leaves open.

'''+CAUTION+'''

The age effects match the paper. The task effects run opposite to it: in these files low-alpha power rises after the task,
and the aperiodic offset and exponent fall. With pre and post exchanged, the task effects of the paper's Table 1 match in
direction and roughly in size. The electrode offsets support the files' labels, and the files hold no recording times that
would settle which is right.

The paper links no code and removes artifacts by eye. Fixed rules stand in for that here, and every claim is also tested
without removing ICA components and under each reading of the open method details.

Checks made on the data: participant counts, ages and sex against the paper; sampling rate, units, reference, duration and electrode
names of each EDF file against its sidecars; the EDF scale against the 0.5 uV steps of the original recordings; flat and saturated
channels; recordings deposited twice; alpha with eyes closed against eyes open; and electrode offsets as a sign of recording order.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/yang-2025-differential-01.yaml`](../../attempts/yang-2025-differential-01.yaml).

- `reproduce_yang_2025_differential.ipynb`: the analysis. It takes about 45 minutes, nearly all of it reading and cleaning 866 recordings.
- `alpha_fatigue.py`: reading the EDF files from the snapshot, cleaning, spectra, wPLI, network efficiency and the beta mixed
  model. Other notebooks on this dataset can import it.
'''
open('entries/yang-2025-differential/README.md','w').write(R)
E
L/bin/python readme.py
L/bin/python - <<'E'
import nbformat
n=nbformat.read('entries/yang-2025-differential/reproduce_yang_2025_differential.ipynb',4)
for c in n.cells:
  if c.cell_type=='markdown' and '**' in c.source and not c.source.startswith('**Result'): print(c.source[:300])
print(n.cells[0].source[:700]);print(n.cells[-1].source[-3800:])
E
cd  python tools/entry.py check entries/yang-2025-differential; sed -n 1,80p schemas/attempt*.json | head -100; ls schemas
```

```
# Reproducing Yang et al. (2025) from OpenNeuro ds005385

Paper. Yang et al. (2025). The Differential and Interactive Effects of Aging and Mental Fatigue on
Alpha Oscillations: A Resting-State Electroencephalography Study. *Brain Sciences* 15(6), 546.
[doi:10.3390/brainsci15060546](https://doi.org/10.3390/brainsci15060546). The claims file was written from the version of
record (full text from PubMed Central, PMC12191227, and the publisher's PDF for the figures).

Dataset. [OPENNEURO:ds005385](https://openneuro.org/datasets/ds005385/versions/1.0.3), snapshot 1.0.3
([doi:10.18112/openneuro.ds005385.v1.0.3](https://doi.org/10.18112/openneuro.ds005385.v1.0.3)), the resting EEG of the
Dortmund V
 |
| fig3d-exponent-task | not reproduced | no | partially reproduced |
| fig4b-low-alpha-wpli-younger-decrease | not reproduced | no | reproduced |
| fig4c-low-alpha-wpli-older-mixed | partially reproduced | yes | partially reproduced |
| fig4e-high-alpha-wpli-younger-decrease | not reproduced | no | not reproduced |
| fig4f-high-alpha-wpli-older-decrease | not reproduced | no | not reproduced |
| fig4g-high-alpha-wpli-age-pre | reproduced | no | reproduced |
| fig4-high-alpha-wpli-no-age-post | not reproduced | no | not reproduced |
| table2-low-alpha-efficiency | not reproduced | no | not reproduced |
| table2-high-alpha-efficiency | not reproduced | no | not reproduced |
[... 119 more lines not kept]
```

**Agent**

Entry, README and checks are ready. I'm starting the full clean run now (about 45 min) and writing the attempt record alongside it.

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/yang-2025-differential --timeout 4500 2>&1 | tail -25; date -u; ls -la executed/yang-2025-differential
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > record.py <<'E'
import yaml
exec(open('texts.py').read())
NB='reproduce_yang_2025_differential.ipynb'
PRE=['Artifacts are rejected by rule where the paper does it by eye (Methods 2.2, step 3). Before the ICA, 1 s windows in which a tenth of the channels pass 500 uV are left out. This is an assumption.',
'ICA components are removed by rule where the paper picks them by hand (Methods 2.2, step 4). Components ICLabel calls eye or muscle with probability 0.9 or more, EEGLAB\'s default, are removed. This is an assumption, and the claim is also tested with no component removed.',
'The 11 excluded participants are not named. Participants with under 60 s of clean 6 s windows in either recording are left out, which keeps 196 younger and 222 older adults (paper 198 and 227). The 60 s is an assumption.',
'Discarded pieces beyond 100 uV (Methods 2.2) are whole 6 s windows, the only window length the paper gives (Methods 2.3). Discarding the samples alone is the other reading, and is run.']
REG='The files lack Fpz, AFz, P9, P10 and Iz of Figure 1a, so the frontal region has 15 of 17 electrodes and the occipital one 17 of 20.'
POW='The formula of 1/f-corrected power is open. The log spectrum minus the aperiodic fit is used, as Methods 2.3, Equation 1, writes the log spectrum as the aperiodic part plus peaks. The ratio in linear units and the fitted peaks alone are also run.'
GLM='The beta mixed model is fitted in Python (logit link, an intercept per participant, Laplace approximation) where the paper uses glmmTMB in R.'
COD='Coding and rescaling for the beta model are open (Methods 2.6). Treatment coding with younger and pre as references, and min-max scaling then (y(n - 1) + 0.5)/n, are used, as readings (a) of the claims file. The other readings are shown.'
CODN='Coding is open (Methods 2.6). Treatment coding with younger and pre as references is used. Sum-to-zero coding is also run. Efficiencies of exactly 0 or 1 cannot enter a beta model, so values are kept between 0.001 and 0.999.'
PH='The Bonferroni family is open. The 4 comparisons of a panel are used, and the larger family is shown.'
PP='Pre against post is tested by the rank-sum test as Methods 2.6 is written, which ignores the pairing. The paired signed-rank test is shown.'
WP='wPLI is averaged over 6 s segments, the only window length the paper states. Each uninterrupted piece is the other reading (Methods 2.4 says only that it is averaged over segments), and is run.'
W64='The 64 recorded electrodes are used, for the 2016 pairs of the Figure 4 legend. The restored reference FCz would make 65.'
EF='The network threshold is read as the share of strongest edges kept, and local efficiency as Equation 8 of Methods 2.5. An absolute wPLI threshold and the toolbox\'s weighted local efficiency are also run.'
EFT='Bonferroni correction is over 2016 pairs. The family of 2016 pairs times 4 comparisons is shown.'
Q={'fig3c-offset-older-change':['Assumed, because the readings differ. Discarding whole 6 s windows, the 4 comparisons of a panel and the rank-sum test are taken together, each for the reason given above.'],
'fig4c-low-alpha-wpli-older-mixed':['Assumed, because the readings differ. Discarding whole 6 s windows, 6 s segments, 2016 pairs and the rank-sum test are taken together, each for the reason given above. The outcome also depends on the removal of ICA components.'],
'fig5a-low-alpha-efficiency-older-no-change':['Assumed, because the readings of the measure differ. Discarding whole 6 s windows, 6 s segments, a proportional threshold and Equation 8 are taken together, each for the reason given above.']}
QN=' Question for the authors, which the paper does not settle: {} See the methods_unavailable findings.'
QQ={'fig3c-offset-older-change':'was the pre against post test paired, and over which comparisons was it corrected?',
'fig4c-low-alpha-wpli-older-mixed':'which segments was wPLI averaged over, and was the edge test paired?',
'fig5a-low-alpha-efficiency-older-no-change':'which segments was wPLI averaged over, and is the range 0.20 to 0.45 a share of edges or a wPLI value?'}
def dev(k):
    d=list(PRE)
    if 'wpli' in k: d+=[WP,W64,EFT]+([PP] if 'age' not in k else [])
    elif 'efficiency' in k: d+=[WP,W64,EF]+([GLM,CODN] if k.startswith('table2') else [PH]+([PP] if not ('age' in k) else []))
    else:
        d+=[REG]+([POW] if 'alpha' in k else [])
        d+=[GLM,COD] if k.startswith(('table1','disc')) else [PH]+([PP] if '-age' not in k else [])
    return d+Q.get(k,[])
out=[]
for k,d in D.items():
    o=dict(claim=k,outcome=d['out'],notebook=NB,output='claim:'+k,notes=NOTE[k]+(QN.format(QQ[k]) if k in QQ else ''),deviations=dev(k))
    if k in ASSUMED: o['assumed']=True
    out.append(o)
def f(kind,st,about=None,sev=None,cell=None,versions=None):
    r=dict(kind=kind)
    if about: r['about']=about
    r['statement']=st
    if sev: r['severity']=sev
    if cell: r.update(notebook=NB,output=cell)
    if versions: r['versions']=versions
    return r
V=['1.0.0','1.0.1','1.0.2','1.0.3']
F=[
f('other','The task effects of the paper run opposite to those in the files. With the files\' labels, low-alpha power rises after the task and the aperiodic exponent and offset fall. Over the 12 task z values of Table 1 the correlation with those found here is -0.96, and it is 0.96 when pre and post are exchanged. The age effects match either way. The size of the electrode offsets, which grow from the recording labelled pre, eyes closed (median 269 uV), to those labelled post (1111 and 1129 uV), supports the files\' labels without proving them. Question for the authors: were pre and post exchanged at some step of the analysis? The exchange does not recover the efficiency results of Table 2.','paper',None,'finding-task-direction'),
f('metadata_error','The README says the physical minimum and maximum in the EDF headers may be invalid and should be ignored. They are the only scale the files carry, and it differs between files from 0.023 to 0.5 uV per bit. Where it could be checked (760 of 866 files, and the 11 stored in steps of 0.5 uV), the header\'s scale puts the samples on the 0.5 uV grid of the original recordings, so it is right. A user who ignores it mixes recordings of different scale.',None,'minor','finding-edf-scale',V),
f('format_error','In 830 of the 866 EDF files read, the last 40 to 960 ms are padding at the digital minimum on every channel. It reads as -749 to -16384 uV, depending on the file\'s scale, and a filter spreads the step into the data before it. Nothing in the metadata says so.',None,'minor','finding-edf-padding',V),
f('metadata_insufficient','In the events.tsv files read, onsets are in ms where BIDS asks for seconds, 47 recordings hold numbered S codes about every 200 ms that nothing describes, and there are no markers for the start and end of the eyes-closed period, which the paper says it segments by (Methods 2.2). The first 0 to 20 s of other activity, if any, cannot be told from the metadata.',None,'minor','finding-events',V),
f('metadata_insufficient','The dataset has no scans.tsv files and gives no acquisition time, so the order of the recordings labelled pre and post cannot be checked from the files.',None,'minor','finding-events',V),
f('other','The electrodes of the files differ from those the paper draws in Figure 1a. Fpz, AFz, P9, P10 and Iz are not recorded (AFz is the ground), and FT9, FT10, TP9, TP10, PO9 and PO10 are recorded and not drawn.','data','minor','finding-montage',V),
f('paper_inconsistency','The paper keeps 198 younger and 227 older participants after excluding 11, which needs 436. The files hold 433 in the two age groups (203 and 230).'),
f('paper_inconsistency','The paper disagrees with itself in several places. Table 1 prints the same age z values for offset and exponent. The text calls the post-task changes of older adults in offset and middle high-alpha power decreases, where Figures 3b and 3c draw increases. The Discussion says the exponent steepens less in older adults, against the positive interaction in Table 1. Results 3.3 gives significant high-alpha efficiency changes in older adults that Figure 5b marks as not significant.'),
f('methods_unavailable','Questions for the authors on preprocessing (Methods 2.2). Which 11 participants were excluded? By what rule were artifacts and ICA components removed by hand? Is a piece beyond 100 uV the samples themselves or a longer stretch? Which markers were used to segment the data, as the files have none for start and end? Fixed rules stand in for these here.'),
f('methods_unavailable','Questions for the authors on the measures (Methods 2.3 to 2.5). By what formula was alpha power corrected for the 1/f component? Over which segments was wPLI averaged? Is the network threshold of 0.20 to 0.45 a share of edges or a wPLI value, and which weighted local efficiency of the toolbox was used? The passages do not settle these, and the outcomes of fig4c-low-alpha-wpli-older-mixed and fig5a-low-alpha-efficiency-older-no-change depend on them.'),
f('methods_unavailable','Questions for the authors on the statistics (Methods 2.6). How were the spectral metrics rescaled for a beta model, and how were the factors coded? Over which comparisons was the Bonferroni correction made? Were pre and post compared with a paired test, as the rank-sum test named does not pair participants? The outcome of fig3c-offset-older-change depends on these.'),
]
F[3]['statement']=F[3]['statement'].replace(' The first 0 to 20 s of other activity, if any, cannot be told from the metadata.','')
R=dict(schema_version=3,id='yang-2025-differential-01',datasets=[dict(archive='openneuro',id='ds005385',version='1.0.3',doi='10.18112/openneuro.ds005385.v1.0.3',relation='primary')],paper='doi:10.3390/brainsci15060546',date='2027-01-02',entry='yang-2025-differential',
provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-21'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/53246893092')),outcomes=out,findings=F)
class Dm(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
    def ignore_aliases(self,d): return True
import datetime;R['date']=datetime.date(2027,1,2)
s=yaml.dump(R,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True)
open('attempts/yang-2025-differential-01.yaml','w').write(s)
assert 'rather' not in s and '\u2014' not in s; print(len(s))
E
L/bin/python record.py; cd  python tools/entry.py check entries/yang-2025-differential; head -60 attempts/yang-2025-differential-01.yaml; grep -n "0.001\|clip" entries/yang-2025-differential/alpha_fatigue.py | head
```

```
Sat Jan  2 06:39:39 UTC 2027
  File "executed/yang-2025-differential/.venv/lib/python3.13/site-packages/nbclient/client.py", line 1005, in async_execute_cell
    exec_reply = await self.task_poll_for_reply
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/yang-2025-differential/.venv/lib/python3.13/site-packages/nbclient/client.py", line 806, in _async_poll_for_reply
    error_on_timeout_execute_reply = await self._async_handle_timeout(timeout, cell)
                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/yang-2025-differential/.venv/lib/python3.13/site-packages/nbclient/client.py", line 856, in _async_handle_timeout
    raise CellTimeoutError.error_from_timeout_and_cell(
        "Cell execution timed out", timeout, cell
    )
nbclient.exceptions.CellTimeoutError: A cell timed out while it was being executed, after 4500 seconds.
The message was: Cell execution timed out.
Here is a preview of the cell contents:
-------------------
# Every eyes-closed recording of session 1 in the two groups: read into memory, cleaned, measured, dropped.
started = time.time()
records = af.process_all([(s, a, files[af.name_of(s, a, "eeg.edf")]["url"], cuts[s, a], True)
                          for s in study.participant_id for a in acqs])
print(f"{len(records)} recordings in {(time.time() - started) / 60:.0f} min; failed: "
[... 16 more lines not kept]
```

```
84507
error: attempts/yang-2025-differential-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 31, column 1
could not find expected ':'
  in "<unicode string>", line 32, column 1
1 error(s)
schema_version: 3
id: yang-2025-differential-01
datasets:
-
archive: openneuro
id: ds005385
version: 1.0.3
doi: 10.18112/openneuro.ds005385.v1.0.3
relation: primary
paper: doi:10.3390/brainsci15060546
date: 2027-01-02
entry: yang-2025-differential
provenance:
kind: agent
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "ProcessPool\|get_context\|def process_all" -A12 f2/alpha_fatigue.py | tail -40; nproc; uptime
mkdir -p tt; cat > tt/t.py <<'E'
import sys,time
sys.path.insert(0,sys.argv[2])
if __name__=='__main__':
    if sys.argv[1]=='np':
        import matplotlib.pyplot, numpy, pandas; from scipy import stats
    import alpha_fatigue as af
    fs=af.list_files();st=af.groups(fs);st=st[st.group!='middle-aged'];ids=list(st.participant_id)[10:16]
    for _ in range(1):
        t=time.time();r=af.process_all([(s,a,fs[af.name_of(s,a,'eeg.edf')]['url'],[],True) for s in ids for a in('pre','post')]);print(sys.argv[1],len(r),round(time.time()-t,1),'s',flush=True)
E
E=executed/yang-2025-differential/.venv/bin/python
P=entries/yang-2025-differential
export NUMBA_CACHE_DIR=$TMPDIR/nc
timeout 200 $E tt/t.py af $P; timeout 300 $E tt/t.py np $P; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/^    def increase_indent.*$/    pass/' record.py; L/bin/python record.py; cd  python tools/entry.py check entries/yang-2025-differential; sed -n 1,12p attempts/yang-2025-differential-01.yaml
```

```
22:from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
23-
24-import numba
25-import numpy as np
26-import pandas as pd
27-from scipy import optimize, signal, special, stats
28-from scipy.fft import next_fast_len
29-
30-DATASET, TAG = "ds005385", "1.0.3"
31-
32-# ---------------------------------------------------------------- files
33-
34-
--
544:def process_all(jobs, workers=4):
545:    with ProcessPoolExecutor(workers) as ex:
546-        return list(ex.map(process, jobs, chunksize=2))
547-
548-
549-# ---------------------------------------------------------------- statistics (M5, M6)
[... 62 more lines not kept]
```

```
87841
0 error(s)
schema_version: 3
id: yang-2025-differential-01
datasets:
- archive: openneuro
  id: ds005385
  version: 1.0.3
  doi: 10.18112/openneuro.ds005385.v1.0.3
  relation: primary
paper: doi:10.3390/brainsci15060546
date: 2027-01-02
entry: yang-2025-differential
provenance:
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && L/bin/python - <<'E'
t=open('build.py').read()
a="import itertools\nimport json\nimport time"
assert t.count(a)==1
t=t.replace(a,"import alpha_fatigue as af  # first: it sets one linear-algebra thread per process, which has to precede numpy\n\n"+a)
b="from scipy import stats\n\nimport alpha_fatigue as af\n"
assert t.count(b)==1
t=t.replace(b,"from scipy import stats\n"); open('build.py','w').write(t)
E
L/bin/python build.py; L/bin/python - <<'E'
import nbformat as n
c=n.v4.new_code_cell("import sys;print('numpy loaded at start:','numpy' in sys.modules)\nsys.path.insert(0,'entries/yang-2025-differential')\nimport alpha_fatigue\nimport matplotlib.pyplot, mne\nimport ctypes,glob,re\nlibs={l.split()[-1] for l in open('/proc/self/maps') if 'openblas' in l}\nfor l in libs:\n    d=ctypes.CDLL(l)\n    for f in ('scipy_openblas_get_num_threads64_','scipy_openblas_get_num_threads','openblas_get_num_threads64_'):\n        if hasattr(d,f): print(l.split('/')[-1],getattr(d,f)())")
n.write(n.v4.new_notebook(cells=[c]),'tt/k.ipynb')
E
cd tt; IPYTHONDIR=$TMPDIR/ipy JUPYTER_RUNTIME_DIR=$TMPDIR/jr timeout 90 ../L/bin/python -m nbconvert --to markdown --execute --stdout k.ipynb 2>/dev/null | tail -8
cd  python tools/entry.py check entries/yang-2025-differential; git status --short; date -u
```

````
```

    numpy loaded at start: False


    libscipy_openblas64_-4b78795a.so 1
    libscipy_openblas-5f890258.so 1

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
?? attempts/yang-2025-differential-01.yaml
[... 3 more lines not kept]
````

**Agent calls Bash**

```bash
cd  date -u; time timeout 4000 python tools/entry.py all entries/yang-2025-differential --timeout 3500 2>&1 | tail -12; date -u; ls -la executed/yang-2025-differential
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/yang-2025-differential-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in r['outcomes']),[o['claim'] for o in r['outcomes'] if o.get('assumed')])
for o in r['outcomes'][::9]: print(o['claim'],*o['deviations'],sep='\n  ')
for f in r['findings']: print(f['kind'],f.get('severity'),f.get('output'),f['statement'][:90])
E
grep -n "MIN_CLEAN_S\|ASSUMED\|ICLabel" entries/yang-2025-differential/alpha_fatigue.py | head -20
```

```
Sat Jan  2 07:58:24 UTC 2027
Installed kernelspec registry-yang-2025-differential in executed/yang-2025-differential/.venv/share/jupyter/kernels/registry-yang-2025-differential
0 error(s)
pass  reproduce_yang_2025_differential.ipynb  (2792 s)

real	46m48.464s
user	160m54.308s
sys	2m26.116s
Sat Jan  2 08:45:13 UTC 2027
total 3252
drwxr-xr-x 3 runner runner    4096 Jan  2 08:45 .
drwxr-xr-x 3 runner runner    4096 Jan  2 06:39 ..
-rw-r--r-- 1 runner runner     339 Jan  2 08:45 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  2 07:58 .venv
-rw-r--r-- 1 runner runner 3307040 Jan  2 08:45 reproduce_yang_2025_differential.ipynb
-rw-r--r-- 1 runner runner     193 Jan  2 08:45 result.json
```

```
Counter({'not_reproduced': 20, 'reproduced': 15, 'partially_reproduced': 3}) ['fig3c-offset-older-change', 'fig4c-low-alpha-wpli-older-mixed', 'fig5a-low-alpha-efficiency-older-no-change']
table1-low-alpha-task
  Artifacts are rejected by rule where the paper does it by eye (Methods 2.2, step 3). Before the ICA, 1 s windows in which a tenth of the channels pass 500 uV are left out. This is an assumption.
  ICA components are removed by rule where the paper picks them by hand (Methods 2.2, step 4). Components ICLabel calls eye or muscle with probability 0.9 or more, EEGLAB's default, are removed. This is an assumption, and the claim is also tested with no component removed.
  The 11 excluded participants are not named. Participants with under 60 s of clean 6 s windows in either recording are left out, which keeps 196 younger and 222 older adults (paper 198 and 227). The 60 s is an assumption.
  Discarded pieces beyond 100 uV (Methods 2.2) are whole 6 s windows, the only window length the paper gives (Methods 2.3). Discarding the samples alone is the other reading, and is run.
  The files lack Fpz, AFz, P9, P10 and Iz of Figure 1a, so the frontal region has 15 of 17 electrodes and the occipital one 17 of 20.
  The formula of 1/f-corrected power is open. The log spectrum minus the aperiodic fit is used, as Methods 2.3, Equation 1, writes the log spectrum as the aperiodic part plus peaks. The ratio in linear units and the fitted peaks alone are also run.
  The beta mixed model is fitted in Python (logit link, an intercept per participant, Laplace approximation) where the paper uses glmmTMB in R.
  Coding and rescaling for the beta model are open (Methods 2.6). Treatment coding with younger and pre as references, and min-max scaling then (y(n - 1) + 0.5)/n, are used, as readings (a) of the claims file. The other readings are shown.
table1-exponent-age
  Artifacts are rejected by rule where the paper does it by eye (Methods 2.2, step 3). Before the ICA, 1 s windows in whi
[... 52 more lines not kept]
```

**Agent**

The full run passed in 47 min. Next I'm comparing its outputs with the development run that the texts were written from, pulling out every plot, and building the handover.

**Agent calls Bash**

```bash
cd  W=$TMPDIR/w; mkdir -p $W/img3; $W/L/bin/python $W/dump.py executed/yang-2025-differential/reproduce_yang_2025_differential.ipynb $W/img3 > $W/fin.txt; wc -l $W/fin.txt $W/dev.txt; diff <(sed 's/^##### [0-9]*/#####/' $W/dev.txt) <(sed 's/^##### [0-9]*/#####/' $W/fin.txt) | head -60
python tools/entry.py check entries/yang-2025-differential; python tools/entry.py handover entries/yang-2025-differential; ls executed/yang-2025-differential/handover
cd $W; L/bin/python - <<'E'
from PIL import Image;import glob
fs=sorted(glob.glob('img3/*.png'));print(len(fs))
for k in range(0,len(fs),12):
    ims=[Image.open(f).convert('RGB') for f in fs[k:k+12]]
    W=max(i.width for i in ims);H=max(i.height for i in ims);s=Image.new('RGB',(2*W,((len(ims)+1)//2)*H),'white')
    for j,i in enumerate(ims): s.paste(i,((j%2)*W,(j//2)*H))
    s.save(f'fin{k//12}.png')
E
date -u
```

```
1760 /tmp/claude-1001/w/fin.txt
  1714 /tmp/claude-1001/w/dev.txt
  3474 total
54a55,98
> executed/yang-2025-differential/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
>   from .autonotebook import tqdm as notebook_tqdm
> 
> executed/yang-2025-differential/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
>   from .autonotebook import tqdm as notebook_tqdm
> 
> executed/yang-2025-differential/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
>   from .autonotebook import tqdm as notebook_tqdm
> 
> executed/yang-2025-differential/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
>   from .autonotebook import tqdm as notebook_tqdm
> 
> [0;93m2027-01-02 07:59:01.080430305 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
> [0;93m2027-01-02 07:59:01.088614971 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
> [0;93m2027-01-02 07:59:01.136918528 [W:onnxruntime:De
[... 52 more lines not kept]
```

**Agent**

Every number matches the development run; only the order of some listings and the library warnings differ. Last step: looking at each plot in the executed copy.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fin0.png"
}
```

Result: no output.

**Message**

[Image: original 2082x1932, displayed at 1991x1848. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fin1.png"
}
```

Result: no output.

**Message**

[Image: original 2082x1932, displayed at 1991x1848. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fin2.png"
}
```

Result: no output.

**Message**

[Image: original 2082x1932, displayed at 1991x1848. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fin3.png"
}
```

Result: no output.

**Agent**

The attempt on Yang et al. (2025) is finished: of 38 claims, 15 are reproduced, 3 partially reproduced and 20 not reproduced. None are blocked. The final clean run and `check` passed, the handover package is built, and I looked at every plot in the executed copy. Nothing is committed.

## 1. Outcomes

"Assumed" marks an outcome that changes with a method detail the paper leaves open.

| Claim | Outcome |
|---|---|
| table1-low-alpha-task | not reproduced (opposite sign) |
| table1-low-alpha-age | partially reproduced |
| table1-low-alpha-interaction | not reproduced |
| table1-high-alpha-age | reproduced |
| table1-high-alpha-no-task-effect | reproduced |
| table1-high-alpha-interaction-occipital | not reproduced |
| table1-offset-age | reproduced |
| table1-offset-task-frontal | not reproduced (opposite sign) |
| table1-offset-no-interaction | reproduced |
| table1-exponent-age | reproduced |
| table1-exponent-task | not reproduced (opposite sign) |
| table1-exponent-interaction | not reproduced (opposite sign) |
| discussion-exponent-older-steepen-less | reproduced (criterion met, but the exponent falls in both groups) |
| fig3a-low-alpha-no-age-difference | not reproduced |
| fig3a-low-alpha-younger-decrease | not reproduced |
| fig3a-low-alpha-older-occipital-decrease | not reproduced |
| fig3b-high-alpha-age | reproduced |
| fig3b-high-alpha-younger-no-change | reproduced |
| fig3b-high-alpha-older-middle-change | not reproduced |
| fig3c-offset-age | reproduced |
| fig3c-offset-younger-no-change | reproduced |
| fig3c-offset-older-change | partially reproduced, assumed |
| fig3d-exponent-age | reproduced |
| fig3d-exponent-task | not reproduced |
| fig4b-low-alpha-wpli-younger-decrease | not reproduced |
| fig4c-low-alpha-wpli-older-mixed | partially reproduced, assumed |
| fig4e-high-alpha-wpli-younger-decrease | not reproduced |
| fig4f-high-alpha-wpli-older-decrease | not reproduced |
| fig4g-high-alpha-wpli-age-pre | reproduced |
| fig4-high-alpha-wpli-no-age-post | not reproduced |
| table2-low-alpha-efficiency | not reproduced |
| table2-high-alpha-efficiency | not reproduced (the two age terms hold) |
| fig5a-low-alpha-efficiency-no-age-difference | reproduced |
| fig5a-low-alpha-efficiency-younger-decline | not reproduced |
| fig5a-low-alpha-efficiency-older-no-change | reproduced, assumed |
| fig5b-high-alpha-efficiency-age-baseline | reproduced |
| fig5b-high-alpha-efficiency-younger-decline | not reproduced |
| fig5b-high-alpha-efficiency-older-change | not reproduced |

## 2. Findings, assumptions and questions

**Main result.** Most age effects match the paper, but the task effects run the other way.
- In these files low-alpha power rises after the task, and the aperiodic exponent and offset fall.
- The 12 task z values of Table 1 correlate with mine at -0.96. With pre and post exchanged, the correlation is +0.96.
- The electrode offsets grow from the recording labelled pre to those labelled post. This supports the files' labels but does not prove them.
- The exchange does not recover Table 2 or the high-alpha wPLI changes.

**Dataset findings (all minor).**
- The README says to ignore the EDF header scale. That scale is right wherever it could be checked, and it differs 22-fold between files.
- 830 of the 866 files end in 40 to 960 ms of padding at the digital minimum.
- Event onsets are in ms, 47 recordings hold undescribed codes, and there are no start or end markers.
- There are no acquisition times.
- Five electrodes drawn in Figure 1a were not recorded, and six recorded ones are not drawn.

**Paper findings.** The paper's counts need 436 participants and the files hold 433. The paper also contradicts itself in several places, which are listed in the record.

**Main assumptions.**
- Fixed rules replace artifact and ICA component removal by hand.
- Participants need at least 60 s of clean data, which keeps 196 younger and 222 older adults (paper 198 and 227).
- Alpha power is the log spectrum minus the 1/f fit.
- wPLI is averaged over 6 s segments.
- The network threshold is a share of the strongest edges.
- The mixed model is my own Python version. It was checked on simulated data but not against glmmTMB.

**Questions for the paper's authors.**
- Were pre and post exchanged at some step?
- Who was excluded, and by what rules were artifacts and components removed?
- What is the formula for 1/f-corrected power?
- Which wPLI segments, threshold meaning and local efficiency version were used?
- How were the metrics rescaled and the factors coded for the beta model?
- Which comparisons did each Bonferroni correction cover, and were the pre and post tests paired?

**Questions to a reader.** None.

## 3. Protocol points

1. **Seeds:** the rule is per claim, but one ICA feeds every claim. I used a fixed starting point and no random numbers.
2. **`assumed`:** it is unclear when every outcome rests on a stand-in that never changes it. I set it only where the outcome varies across readings or without component removal, and listed the stand-ins as deviations.
3. **Who a mismatch is about:** the protocol says a mismatch between files and paper is about the data, but also that a problem with nothing wrong in the files is about the paper. I filed the task reversal under the paper.
4. **Electrode pairs:** the claims file says 2016 pairs of 64 electrodes, but restoring FCz makes 65. I used the 64 recorded ones.
5. **File identifiers:** 866 are too many for the notebook header, so the first code cell prints them.
6. **Re-runs:** any edit to the entry, even to text, forces a full 47 min run. I wrote the texts from a development run and then compared the numbers, which match.
7. **Version:** the paper names none, and its access date fits 1.0.2. I used 1.0.3, which holds the same data.
8. **Handover:** it removes the result cells and the summary, but other text can still give conclusions away. I worded those cells neutrally, though some plot titles and printed outcomes remain.

## 4. Runtime and failures

- **Final run:** 47 min, with all 866 recordings processed and none failed.
- **First full run:** it failed on a 75 min cell timeout. The notebook loaded numpy before the helper limited it to one thread. Importing the helper first fixed it.
- **Time limit:** because of that failure, the final run ended at 08:45, after the 08:32 mark. No analysis was changed after 08:32.
- **Blocked command:** one command was denied because it deleted my own temporary images. I wrote new images to a fresh folder, so nothing was lost.

The record is `attempts/yang-2025-differential-01.yaml`, and the entry is in `entries/yang-2025-differential/`.

## End of run

98 turns, 260 minutes, $10.04 at API prices, result: success.
