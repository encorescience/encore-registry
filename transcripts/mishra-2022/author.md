# mishra-2022 · author · run 52703324693

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . entries claims attempts paper docs docs/archives tools
```

```
<persisted-output>
Output too large (89.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60f76ed2-bd3f-4f1d-8898-7c309f0ddc5b/tool-results/bgvyxt61y.txt

Preview (first 2KB):
Wed Dec 30 07:43:08 UTC 2026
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
cat claims/mishra-2022.yaml; cat README.md docs/design.md docs/archives/openneuro.md | head -c 60000
```

```
<persisted-output>
Output too large (62.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60f76ed2-bd3f-4f1d-8898-7c309f0ddc5b/tool-results/bhitm3twc.txt

Preview (first 2KB):
# Claims for Mishra, Srinivasan & Tiwary (2022), Brain Sciences 12(6), 702, "Cardiac-Brain
# Dynamics Depend on Context Familiarity and Their Interaction Predicts Experience of Emotional
# Arousal". The paper names OPENNEURO:ds003751 (v1.0.3) as its data.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-30, protocol as stated in docs/protocol.md. No data or files of the dataset
# were looked at.
#
# Text read: the version of record as served by PubMed Central (PMC9220998, JATS flattened to
# text), with its Methods, figure legends and Appendix A. The paper has no supplement. No PDF was
# supplied and the figure images could not be fetched, so Figures 3 to 6 were read from their
# legends and the text only. The paper links no analysis code. Its reference 47, cited for the
# manual rejection sheet, is the dataset itself, and reference 45 (osf.io/tgcj8) is the film clips.
#
# Data the paper used (Methods 2.1 to 2.5, 2.8): 43 participants recorded, 3 excluded for excessive
# movement, 40 analysed (3 female, mean age 23.3). Each saw nine emotional clips of 60 s out of a
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60f76ed2-bd3f-4f1d-8898-7c309f0ddc5b/tool-results/bgvyxt61y.txt",
 "allow_large": true
}
```

```
1	Wed Dec 30 07:43:08 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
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
[... 3206 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 claims/mishra-2022.yaml
```

```
# Claims for Mishra, Srinivasan & Tiwary (2022), Brain Sciences 12(6), 702, "Cardiac-Brain
# Dynamics Depend on Context Familiarity and Their Interaction Predicts Experience of Emotional
# Arousal". The paper names OPENNEURO:ds003751 (v1.0.3) as its data.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-30, protocol as stated in docs/protocol.md. No data or files of the dataset
# were looked at.
#
# Text read: the version of record as served by PubMed Central (PMC9220998, JATS flattened to
# text), with its Methods, figure legends and Appendix A. The paper has no supplement. No PDF was
# supplied and the figure images could not be fetched, so Figures 3 to 6 were read from their
# legends and the text only. The paper links no analysis code. Its reference 47, cited for the
# manual rejection sheet, is the dataset itself, and reference 45 (osf.io/tgcj8) is the film clips.
#
# Data the paper used (Methods 2.1 to 2.5, 2.8): 43 participants recorded, 3 excluded for excessive
# movement, 40 analysed (3 female, mean age 23.3). Each saw nine emotional clips of 60 s out of a
# set of 15 (Table A1) and two non-emotional clips, which were not analysed. While watching they
# clicked the mouse when they felt an emotion. After each clip they rated valence, arousal and
# dominance (1 to 9) and liking, familiarity and relevance (1 to 5), and labelled each click with
# an emotion. EEG: 128-channel EGI HCGSN, 250 Hz, referenced to Cz. ECG: EGI physio box, two
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/mishra-2022.yaml
```

```
est in the full logistic model
    of the shared method (Methods 2.8), at p < 0.05 uncorrected. It is applied to left PO lower
    beta power, the left PO result the paper reports for arousal (Results 3.3, paragraph 3).
    Reproduced when neither the EEG by familiarity term nor the three-way term is significant;
    not reproduced when either is. The coefficients are given either way. The scale (O1) can
    change the test of the EEG by familiarity term; the test is judged with power standardized
    and familiarity raw, as in the legends of Figures 5 and 6, and the other scales are shown.
    The other four bands are shown as variants. O2, O3 and O4 apply.
- id: arousal-po-no-three-way
  statement: The interaction of EEG power with familiarity and ECG power in predicting arousal, seen in
    the right prefrontal region, is not present in the parietooccipital regions.
  source: Discussion, paragraph 10 (the prefrontal interaction, paragraph 9)
  quote: The interaction with familiarity and ECG power in predicting arousal is not present in posterior
    (PO) regions
  depends_on:
  - trials-with-clicks
  criterion: A claim of absence, judged on the paper's test, the Wald test of the three-way
    interaction of ECG power, EEG power and familiarity in the logistic model of the shared method
    (Methods 2.8), at p < 0.05 uncorrected. It is applied to left and right PO in each of the five
    bands, as the sentence names the regions without a band. Reproduced when none of the ten tests
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls . entries entries/* claims attempts paper docs docs/archives tools; nproc; free -g|head -2
```

```
<persisted-output>
Output too large (143.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60f76ed2-bd3f-4f1d-8898-7c309f0ddc5b/tool-results/b1ngpziud.txt

Preview (first 2KB):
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
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +2000 docs/archives/openneuro.md; nproc; free -g|head -2; cat papers/datasets/mishra-2022.yaml; ls questions | head -3; ls questions/mishra* papers/author-notes/mishra* executed 2>&1 | head; find entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 24000
```

**Agent calls Bash**

```bash
head -c 30000 paper/*.txt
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
[... 365 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +30001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 30000 paper/*.txt | tail -c 20500; which R Rscript; ls ~/.local/bin; python -V
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/omr.py | head -80; python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for c in nb['cells'][:6]+nb['cells'][-2:]: print('=====',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:3500])
E
sed -n 1,140p tools/entry.py; grep -n "def \|timeout" tools/entry.py
```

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
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request,collections,re,sys
def ls(tag):
    q='{ snapshot(datasetId: "ds003751", tag: "%s") { created description { Name BIDSVersion DatasetDOI ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'%tag
    r=urllib.request.Request('https://openneuro.org/crn/graphql',data=json.dumps({'query':q}).encode(),headers={'Content-Type':'application/json','User-Agent':'python'})
    return json.load(urllib.request.urlopen(r))['data']['snapshot']
s=ls('1.0.6'); json.dump(s,open(sys.argv[1]+'/files.json','w'))
print(s['created'],s['description'])
fs=[f for f in s['files'] if not f['directory']]
c=collections.Counter(); z=collections.Counter()
for f in fs:
    k=re.sub(r'\d+','#',f['filename']); c[k]+=1; z[k]+=f['size']
for k in sorted(c): print(c[k],round(z[k]/1e6,2),k)
r=urllib.request.Request('https://openneuro.org/crn/graphql',data=json.dumps({'query':'{ dataset(id:"ds003751"){ snapshots { tag created } } }'}).encode(),headers={'Content-Type':'application/json','User-Agent':'python'})
print(urllib.request.urlopen(r).read())
E
python $TMPDIR/ls.py $TMPDIR
```

```
2023-07-08T06:40:35.000Z {'Name': 'Dataset on Emotion with Naturalistic Stimuli (DENS)', 'BIDSVersion': '1.4', 'DatasetDOI': 'doi:10.18112/openneuro.ds003751.v1.0.6', 'ReferencesAndLinks': ['Mishra, Sudhakar, Mohammad Asif, and Uma Shankar Tiwary. "Dataset on Emotions using Naturalistic Stimuli (DENS)." bioRxiv (2021).', 'Mishra, S., Asif, M., & Tiwary, U. S. (2021). Naturalistic paradigm reveals multi-component emotion dynamics in theta and beta bands using DENS dataset. bioRxiv, 2021-08.'], 'HowToAcknowledge': 'Mishra, Sudhakar, Mohammad Asif, and Uma Shankar Tiwary. "Dataset on Emotions using Naturalistic Stimuli (DENS)." bioRxiv (2021).\n\nMishra, S., Asif, M., & Tiwary, U. S. (2021). Naturalistic paradigm reveals multi-component emotion dynamics in theta and beta bands using DENS dataset. bioRxiv, 2021-08.\n\nAsif, M., Mishra, S., Vinodbhai, M. T., & Tiwary, U. S. (2023). Emotion Recognition using Temporally Localized Emotional Events in EEG with Naturalistic Context: DENS# Dataset. IEEE Access.'}
1 0.0 .datalad/.gitattributes
1 0.0 .datalad/config
1 0.0 .gitattributes
1 0.0 CHANGES
1 0.03 LICENSE
1 0.0 README
1 0.0 dataset_description.json
1 0.0 participants.json
1 0.0 participants.tsv
33 0.09 sub-mit#/beh/sub-mit#_task-Emotion_beh.tsv
39 4755.87 sub-mit#/eeg/sub-mit#_task-Emotion_eeg.fdt
39 93.04 sub-mit#/eeg/sub-mit#_task-Emotion_eeg.set
39 0.03 sub-mit#/eeg/sub-mit#_task-emotion_eeg.json
39 0.31 sub-mit#/eeg/sub-mit#_task-emotion_events.tsv
1 0.0 sub-mitb#/beh/sub-mitb#_task-Emotion_beh.tsv
1 206.49 sub-mitb#/eeg/sub-mitb#_task-Emotion_eeg.fdt
1 2.05 sub-mitb#/eeg/sub-mitb#_task-Emotion_eeg.set
1 0.0 sub-mitb#/eeg/sub-mitb#_task-emotion_eeg.json
1 0.01 sub-mitb#/eeg/sub-mitb#_task-emotion_events.tsv
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/look.py <<'E'
import json,urllib.request,sys
T=sys.argv[1]
s=json.load(open(T+'/files.json'))
fs={f['filename']:f for f in s['files']}
def get(n): return urllib.request.urlopen(urllib.request.Request(fs[n]['urls'][0],headers={'User-Agent':'python'})).read().decode('utf8','replace')
for n in ['README','CHANGES','dataset_description.json','participants.json','participants.tsv','.gitattributes']: print('#####',n); print(get(n)[:7000])
subs=sorted({n.split('/')[0] for n in fs if n.startswith('sub-')})
print(subs)
for x in subs:
    print(x,{n.split('_')[-1]:fs[n]['size'] for n in fs if n.startswith(x+'/') and '.' in n})
x=subs[3]
for n in fs:
    if n.startswith(x+'/') and n.endswith(('.tsv','.json')): print('####',n,fs[n]['urls']); print(get(n)[:9000])
E
python $TMPDIR/look.py $TMPDIR
```

```
##### README
Overview
--------
This is the "Emotion" dataset. The Dataset is recorded with naturalistic paradigm

In brief, it contains EEG, ECG and EMG data for 40 subjects emotionally stimulated using naturalistic emotion stimuli. The stimuli are multimedia videos providing context to understand the situated conceptualization of emotions.
For details, see the `Details about the experiment` section.


Citing this dataset
-------------------
Please cite as follows:
Sudhakar Mishra and Md. Asif and Uma Shanker Tiwary and Narayanan Srinivasan(2023). Dataset on Emotion with Naturalistic Stimuli (DENS). OpenNeuro. [Dataset] doi: https://doi.org/10.18112/openneuro.ds003751.v1.0.5

For more information, see the `dataset_description.json` file.


License
-------
This eeg_emotion dataset is made available under the Open Database
[... 346 more lines not kept]
```

**Agent**

The archive files are listed. Many `.fdt` signal files look far too small for a recording of about 27 minutes (1 to 5 MB in some subjects), so I'm checking the headers and the other snapshots.

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/look2.py <<'E'
import json,urllib.request,sys,io
sys.path.insert(0,sys.argv[1])
import scipy.io as sio, numpy as np
from concurrent.futures import ThreadPoolExecutor
T=sys.argv[1]
import re
def ls(tag):
    q='{ snapshot(datasetId: "ds003751", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }'%tag
    r=urllib.request.Request('https://openneuro.org/crn/graphql',data=json.dumps({'query':q}).encode(),headers={'Content-Type':'application/json','User-Agent':'python'})
    return {f['filename']:f for f in json.load(urllib.request.urlopen(r))['data']['snapshot']['files'] if not f['directory']}
snaps={}
for t in ['1.0.0','1.0.1','1.0.2','1.0.3','1.0.4','1.0.5','1.0.6']:
    snaps[t]=ls(t)
json.dump(snaps,open(T+'/snaps.json','w'))
b=snaps['1.0.6']
for t,s in snaps.items():
    d=[n for n in sorted(set(s)|set(b)) if s.get(n,{}).get('id')!=b.get(n,{}).get('id')]
    print(t,len(s),'differs from 1.0.6 in',len(d),[(n,s.get(n,{}).get('size'),b.get(n,{}).get('size')) for n in d][:40])
def hd(n):
    raw=urllib.request.urlopen(b[n]['urls'][0]).read()
    m=sio.loadmat(io.BytesIO(raw),squeeze_me=True,struct_as_record=False)
    return n,m
sets=sorted(n for n in b if n.endswith('.set'))
with ThreadPoolExecutor(6) as ex:
  for n,m in ex.map(hd,sets):
    E=m.get('EEG'); 
    if E is None: E=type('X',(),{k:v for k,v in m.items() if not k.startswith('__')})
    f=b[n.replace('.set','.fdt')]
    exp=E.nbchan*E.pnts*4
    print(n.split('/')[0],E.nbchan,E.pnts,E.trials,E.srate,round(E.pnts/E.srate),'fdt',f['size'],'exp',exp,round(f['size']/exp,4),f['id'],getattr(E,'data','') if isinstance(getattr(E,'data',''),str) else np.shape(E.data),getattr(E,'datfile',''),E.ref if np.size(E.ref)<3 else '..',np.size(E.chanlocs))
print([k for k in dir(E) if not k.startswith('_')])
print([ (c.labels) for c in E.chanlocs])
print(E.event[5].__dict__, E.setname,E.comments,E.history)
E
python -c "import scipy" || python -m venv $TMPDIR/v; uv venv -q --python 3.13 $TMPDIR/v 2>&1; uv pip install -q --python $TMPDIR/v/bin/python numpy scipy pandas mne mne-icalabel onnxruntime statsmodels matplotlib python-picard threadpoolctl nbformat pyyaml 2>&1 | tail -3
$TMPDIR/v/bin/python $TMPDIR/look2.py $TMPDIR
```

```
Wed Dec 30 07:43:50 UTC 2026
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import scipy
ModuleNotFoundError: No module named 'scipy'
error: Failed to create virtual environment
  cause: A virtual environment already exists at: /tmp/claude-1001/v

hint: Use the `--clear` flag or set `UV_VENV_CLEAR=1` to replace the existing virtual environment
1.0.0 197 differs from 1.0.6 in 9 [('CHANGES', 41, 304), ('README', 1908, 2122), ('dataset_description.json', 1118, 1818), ('sub-mit081/eeg/sub-mit081_task-Emotion_eeg.fdt', None, 69204747), ('sub-mit081/eeg/sub-mit081_task-Emotion_eeg.set', None, 2454336), ('sub-mit081/eeg/sub-mit081_task-emotion_eeg.json', None, 650), ('sub-mit108/eeg/sub-mit108_task-Emotion_eeg.fdt', None, 193947600), ('sub-mit108/eeg/sub-mit108_task-Emotion_eeg.set', None, 1941504), ('sub-mit108/eeg/sub-mit108_task-emotion_eeg.json', None, 650)]
1.0.1 197 differs from 1.0.6 in 9 [('CHANGES', 97, 304), ('README', 1908, 2122), ('dataset_description.json', 1125, 1818), ('sub-mit081/eeg/sub-mit081_task-Emotion_eeg.fdt', None, 69204747), ('sub-mit081/eeg/sub-mit081_task-Emotion_eeg.set', None, 2454336), ('sub-mit081/eeg/sub-mit081_task-emotion_eeg.json', None, 650), ('sub-mit108/eeg/sub-mit108_task-Emotion_eeg.fdt', None, 193947600), ('sub-mit108/eeg/sub-mit108_task-Emotion_eeg.set', None, 1941504), ('sub-mit108/eeg/sub-mit108_task-emotion_eeg.json', None, 650)]
1.0.2 197 differs from 1.0.6 in 9 [('CHANGES', 124, 304), ('README', 1908, 2122), ('dataset_description.json', 1157, 1818), ('sub-mit081/eeg/sub-mit081_task-Emotion_eeg.fdt', None, 69204747), ('sub-mit081/eeg/sub-mit081_task-Emotion_eeg.set', None, 2454336), ('sub-mit081/eeg/sub-mit081_task-emotion_eeg.json', None, 650), ('sub-mit108/eeg/sub-mit108_task-Emotion_eeg.fdt', None, 193947600), ('sub-mit108/eeg/sub-mit108_task-Emotion_eeg.set', None, 1941504), ('sub-mit108/eeg/sub-mit108_task-emotion_eeg.json', None, 650)]
1.0.3 197 differs from 1.0.6 in 9 [('CHANGES', 161, 304)
[... 48 more lines not kept]
```

**Agent**

Major dataset finding: 29 of the 40 signal files hold fewer bytes than their headers require, some under 1%, in every snapshot. Next I'm working out how many click trials survive.

**Agent calls Bash**

```bash
cat > $TMPDIR/look3.py <<'E'
import json,urllib.request,sys,io,ast,re
import scipy.io as sio, numpy as np, pandas as pd, pickle
from concurrent.futures import ThreadPoolExecutor
T=sys.argv[1]
b=json.load(open(T+'/snaps.json'))['1.0.6']
subs=sorted({n.split('/')[0] for n in b if n.startswith('sub-')})
def get(n): return urllib.request.urlopen(b[n]['urls'][0]).read()
def job(x):
    ev=pd.read_csv(io.BytesIO(get(f'{x}/eeg/{x}_task-emotion_events.tsv')),sep='\t')
    n=f'{x}/beh/{x}_task-Emotion_beh.tsv'
    bh=pd.read_csv(io.BytesIO(get(n)),sep='\t') if n in b else None
    m=sio.loadmat(io.BytesIO(get(f'{x}/eeg/{x}_task-Emotion_eeg.set')),squeeze_me=True,struct_as_record=False)
    E=m['EEG'] if 'EEG' in m else type('X',(),{k:v for k,v in m.items() if not k.startswith('__')})
    sev=[(e.type,float(e.latency),e.begintime if isinstance(e.begintime,str) else '',str(e.mffkeys)[:200],e.label if isinstance(e.label,str) else '') for e in E.event]
    return x,ev,bh,sev,int(E.pnts),b[f'{x}/eeg/{x}_task-Emotion_eeg.fdt']['size']
with ThreadPoolExecutor(8) as ex: R=list(ex.map(job,subs))
pickle.dump(R,open(T+'/meta.pkl','wb'))
tot=0
for x,ev,bh,sev,p,sz in R:
    have=sz/528
    st=ev[ev.trial_type=='stm']; 
    ck=ev[ev.trial_type=='clic'].onset.values
    emo=[l for l in st.label if not str(l).startswith('neut')]
    on=np.r_[st.onset.values,1e12]
    nt=0;nu=0
    for i,l in enumerate(st.label):
        c=ck[(ck>on[i])&(ck<on[i+1])]
        if not str(l).startswith('neut') and len(c):
            nt+=1; nu+=any(c+250<have)
    d=np.abs(np.array([e[1] for e in sev])-ev.onset.values).max() if len(sev)==len(ev) else 'len'
    print(x,'stm',len(st),'emo',len(emo),'emo w click',nt,'usable',nu,'beh',None if bh is None else len(bh),'clicks',len(ck),'keys',set(e[3] for e in sev if e[3] not in('[]',''))or'', 'evdiff',d,list(st.label)[:12], 'last',ev.onset.max(),p)
E
$TMPDIR/v/bin/python $TMPDIR/look3.py $TMPDIR; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/look4.py <<'E'
import pickle,sys,collections,pandas as pd
R=pickle.load(open(sys.argv[1]+'/meta.pkl','rb'))
c=collections.Counter(); 
for x,ev,bh,*_ in R:
    c.update(ev.trial_type)
    if bh is None: print(x,'no beh'); continue
    print(x, list(bh.columns)==list(R[0][2].columns))
    print(bh.drop(columns=[k for k in ('emotionCateg','Quadrant','FivePointScale') if k in bh]).to_string())
print(c)
E
$TMPDIR/v/bin/python $TMPDIR/look4.py $TMPDIR
```

```
sub-mit003 stm 11 emo 9 emo w click 6 usable 6 beh 11 clicks 7 keys  evdiff 4.928442649543285e-07 ['neutral_1_1', '12_2', '8_3', '4_4', '15_5', '17_6', '16_7', 'neutral_2_8', '7_9', '2_10', '24_11'] last 501994.000789 674090
sub-mit004 stm 11 emo 9 emo w click 6 usable 6 beh 11 clicks 10 keys  evdiff 4.989560693502426e-07 ['neutral_1_1', '1_2', '13_3', '9_4', '5_5', 'neutral_2_6', '15_7', '23_8', '8_9', '4_10', '7_11'] last 428505.973407 430527
sub-mit007 stm 10 emo 8 emo w click 6 usable 2 beh 11 clicks 9 keys  evdiff 4.99843736179173e-07 ['neutral_1_1', '27_2', '15_3', '24_4', '5_5', '9_6', '12_7', 'neutral_2_9', '16_10', '1_11'] last 424677.458288 433804
sub-mit014 stm 9 emo 7 emo w click 7 usable 1 beh 9 clicks 25 keys  evdiff 4.995235940441489e-07 ['neutral_1_1', '15_2', '3_3', '7_4', 'neutral_2_5', '16_6', '27_7', '4_8', '24_9'] last 414375.90173 414751
sub-mit017 stm 11 emo 9 emo w click 5 usable 2 beh 11 clicks 10 keys  evdiff 4.957255441695452e-07 ['neutral_1_1', '5_2', '15_3', '4_4', '6_5', 'neutral_2_6', '17_7', '23_8', '12_9', '7_10', '8_11'] last 402679.878382 405588
sub-mit022 stm 11 emo 9 emo w click 9 usable 1 beh 11 clicks 37 keys  evdiff 4.941102815791965e-07 ['neutral_1_1', '2_2', '3_3', '24_4', 'neutral_2_5', '5_6', '9_7', '7_8', '15_9', '8_10', '4_11'] last 411941.098166 412771
sub-mit023 stm 11 emo 9 emo w click 7 usable 2 beh 11 clicks 12 keys  evdiff 4.981411620974541e-07 ['neutral_1_1', '13_2', '9_3', '5_4', '24_5', '2_6', 'neutral_2_7', '17_8', '12_9', '15_10', '16_11'] last 390574.704341 404861
sub-mit024 stm 10 emo 8 emo w click 3 usable 0 beh 10 clicks 8 keys  evdiff 4.95638232678175e-07 ['neutral_1_1', '8_2', '7_3', 'neutral_2_4', '13_5', '3_6', '27_7', '15_8', '9_9', '24_10'] last 426689.371778 435399
sub-mit032 stm 11 emo 9 emo w click 7 usable 2 beh 11 clicks 23 keys  evdiff 4.997127689421177e-07 ['neutral_1_1', '9_2', '15_3', '4_4', '5_5', '7_6', '2_7', '24_8', 'neutral_2_9', '8_10', '17_11'] last 383313.232141 384685
sub-mit035 stm
[... 31 more lines not kept]
```

```
<persisted-output>
Output too large (61.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60f76ed2-bd3f-4f1d-8898-7c309f0ddc5b/tool-results/brp22h6fu.txt

Preview (first 2KB):
sub-mit003 True
      stimuliName  valence  arousal  dominance  liking  familiarity  relevance                                MouseClick
0   neutral_1.mp4     8.97     7.95       7.04     5.0          4.0       3.98                                       NaN
1          12.m4v     9.00     9.00       8.07     5.0          5.0       4.98                      [29.909742832183838]
2           8.m4v     7.01     6.00       6.50     4.0          4.0       3.25                                       NaN
3           4.mp4     1.05     7.10       5.04     1.0          2.0       1.00                                       NaN
4          15.mp4     1.00     7.95       6.02     2.0          3.0       2.50                                       NaN
5          17.mp4     4.42     7.53       6.20     4.0          4.0       3.48                      [10.953299283981323]
6          16.mp4     1.00     8.03       7.95     1.0          4.0       3.61  [24.978188037872314, 43.734498023986816]
7   neutral_2.mp4     6.06     7.01       5.81     4.0          4.0       2.32                                       NaN
8           7.mp4     3.07     6.87       5.81     4.0          4.0       2.98                       [52.51457381248474]
9           2.m4v     1.00     9.00       6.83     1.0          5.0       3.68                       [33.66934895515442]
10         24.mp4     1.00     8.86       6.00     1.0          5.0       3.42                       [52.96306586265564]
sub-mit004 True
      stimuliName  valence  arousal  dominance  liking  familiarity  relevance                               MouseClick
0   neutral_1.mp4     4.90     6.06       5.10     5.0          1.0       1.05                                      NaN
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/pre.py <<'E'
import pickle,sys,json,urllib.request,numpy as np,ast,re
from concurrent.futures import ThreadPoolExecutor
T=sys.argv[1]
R=pickle.load(open(T+'/meta.pkl','rb')); b=json.load(open(T+'/snaps.json'))['1.0.6']
def rng(u,a,n):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'Range':f'bytes={a}-{a+n-1}'})); return r.read(), r.headers.get('Content-Range')
tot=tot_u=tot_r=0;P=set();PR=set()
def job(r):
    x,ev,bh,sev,p,sz=r
    f=b[f'{x}/eeg/{x}_task-Emotion_eeg.fdt']; ns=sz//528
    d0,cr=rng(f['urls'][0],0,528*500); d1,_=rng(f['urls'][0],(ns-500)*528,528*500)
    a=np.frombuffer(d0,'<f4').reshape(-1,132); z=np.frombuffer(d1,'<f4').reshape(-1,132)
    return cr,sz%528,np.abs(a[:,128]).max(),np.abs(z[:,128]).max(),np.median(a[:,:128].std(0)),np.median(z[:,:128].std(0)),a[:,129].std(),z[:,129].std(), (np.abs(a[:,:128]).max(0)==0).sum()
with ThreadPoolExecutor(8) as ex: J=list(ex.map(job,R))
for r,j in zip(R,J):
    x,ev,bh,sev,p,sz=r
    st=ev[ev.trial_type=='stm']; ck=ev[ev.trial_type=='clic'].onset.values; on=np.r_[st.onset.values,1e12]
    diffs=[];mm=[]; nt=nb=0
    B={} if bh is None else {re.sub(r'\.(mp4|m4v)$','',str(s)):i for i,s in enumerate(bh.stimuliName)}
    for i,l in enumerate(st.label):
        c=ck[(ck>on[i])&(ck<on[i+1])]; k=str(l).rsplit('_',1)[0]
        if str(l).startswith('neut'): continue
        nt+=len(c)>0
        if bh is None: continue
        if k not in B: mm.append('no beh '+k); continue
        mc=bh.MouseClick.iloc[B[k]]; mc=ast.literal_eval(mc) if isinstance(mc,str) and mc.startswith('[') else []
        nb+=len(mc)>0
        rel=(c-on[i])/250
        if len(mc)!=len(c): mm.append((k,len(c),len(mc)))
        elif len(c): diffs+=list(rel-np.array(mc))
    tot+=nt
    print(x,[v if isinstance(v,(str,int)) else round(float(v),2) for v in j],'ev trials',nt,'beh trials',nb,'offs',np.round([np.median(diffs),np.min(diffs),np.max(diffs)],2) if diffs else '',mm)
print('total event trials w click',tot)
E
$TMPDIR/v/bin/python $TMPDIR/pre.py $TMPDIR
python - <<'E'
import urllib.request,re
for s in ['sub-mit054','sub-mit014','sub-mit122']:
    try:
        t=urllib.request.urlopen(f'https://s3.amazonaws.com/openneuro.org?versions&prefix=ds003751/{s}/eeg/{s}_task-Emotion_eeg.fdt').read().decode()
        print(s,re.findall(r'<LastModified>(.*?)</LastModified>.*?<Size>(\d+)</Size>',t),re.findall(r'<DeleteMarker>',t))
    except Exception as e: print(e)
E
```

```
sub-mit003 ['bytes 0-263999/355919520', 0, 0.0, 0.0, 261.81, 29112.74, 592.39, 62.31, 0.0] ev trials 6 beh trials 6 offs [-0.   -0.01 -0.  ] []
sub-mit004 ['bytes 0-263999/227318256', 0, 0.0, 0.0, 109.01, 1305.35, 1519.07, 2983.35, 0.0] ev trials 6 beh trials 6 offs [-0.   -0.02 -0.  ] []
sub-mit007 ['bytes 0-263999/74643816', 456, 0.0, 0.0, 94.01, 77.11, 658.16, 772.57, 0.0] ev trials 6 beh trials 6 offs [-0.02 -0.02  0.  ] []
sub-mit014 ['bytes 0-263999/74429688', 168, 0.0, 0.0, 88.54, 140.85, 3054.97, 2211.9, 0.0] ev trials 7 beh trials 7 offs [-0.01 -0.02 -0.  ] []
sub-mit017 ['bytes 0-263999/74591272', 184, 0.0, 0.0, 257.68, 303.84, 1269.13, 1307.29, 0.0] ev trials 5 beh trials 5 offs [-0.01 -0.02 -0.01] []
sub-mit022 ['bytes 0-263999/74397672', 360, 0.0, 0.0, 1676.63, 1483.3, 245.65, 256.35, 0.0] ev trials 9 beh trials 9 offs [-0.01 -0.02 -0.01] []
sub-mit023 ['bytes 0-263999/96318712', 424, 0.0, 0.0, 211.93, 113.85, 308.74, 408.62, 0.0] ev trials 7 beh trials 7 offs [-0.   -0.01  0.  ] []
sub-mit024 ['bytes 0-263999/96647144', 440, 0.0, 0.0, 60.49, 65.49, 1062.6, 1081.16, 0.0] ev trials 3 beh trials 3 offs [-0.01 -0.02 -0.  ] []
sub-mit032 ['bytes 0-263999/96188392', 520, 0.0, 0.0, 186.61, 126.12, 1165.98, 1969.34, 0.0] ev trials 7 beh trials 7 offs [-0.01 -0.02 -0.  ] []
sub-mit035 ['bytes 0-263999/96141312', 432, 0.0, 0.0, 85.74, 82.37, 1226.63, 740.15, 0.0] ev trials 9 beh trials 9 offs [-0.01 -0.02 -0.  ] []
sub-mit039 ['bytes 0-263999/132643928', 296, 0.0, 0.0, 1782.76, 58.76, 859.24, 863.87, 0.0] ev trials 6 beh trials 6 offs [-0.01 -0.01 -0.  ] []
sub-mit040 ['bytes 0-263999/133003624', 424, 0.0, 0.0, 111.1, 86.4, 1701.46, 1744.98, 0.0] ev trials 3 beh trials 3 offs [-0.   -0.02 -0.  ] []
sub-mit051 ['bytes 0-263999/132675944', 104, 0.0, 0.0, 999.12, 288.92, 1538.72, 1549.84, 0.0] ev trials 8 beh trials 8 offs [-0.01 -0.02 -0.  ] []
sub-mit052 ['bytes 0-263999/132840536', 488, 0.0, 0.0, 44.98, 40.85, 1675.13, 1944.1, 0.0] ev trials 8 beh trials 8 offs 
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/mishra-2022; cat > entries/mishra-2022/dens.py <<'E'
"""Loading, preprocessing and mixed models for the DENS dataset, OpenNeuro ds003751.

Mishra, Srinivasan & Tiwary (2022), Brain Sciences 12(6), 702, doi:10.3390/brainsci12060702.

Each participant has one EEGLAB recording (`.set` header, `.fdt` samples, 132 channels at 250 Hz:
E1 to E128, Cz as E129, ECG, two EMG), an events file, and for 34 of 40 a table of ratings.
Files are streamed from the pinned snapshot; nothing is written to disk. The `onset` column of the
events files is in samples of the `.fdt` file (the notebook shows it), not in seconds.

Where the parameters come from. "Shared method" and O1 to O6 are in the header of
claims/mishra-2022.yaml, which cites the paper.

- Shared method (Methods 2.5 to 2.8): 1 to 40 Hz fifth-order Butterworth bandpass, average
  reference, click segments of -6 to 1 s, a baseline segment of 10 to 70 s after the baseline
  marker, the order of the cleaning steps, ICLabel brain probability above 0.3 in the second ICA,
  the frequency bands, the electrodes of the regions, high arousal above 5, the models.
- Assumptions, as the paper gives no rule and the rejection sheet it says is online (Methods 2.5.1,
  reference 47) is not in the dataset:
  MANUAL_PP and MANUAL_FRACTION stand for the manual rejection of electrodes and samples "with very
  high amplitude"; BLINK_P is the ICLabel eye probability at which a first-pass component is
  called an eye blink; KURTOSIS_Z is the automatic channel rejection, set to the default of
  EEGLAB's pop_rejchan (kurtosis, 5 standard deviations), the files being EEGLAB's; MIN_KEPT_S is
  the least of a click segment that must be left; ECG_FLAT_UV stands for the visual inspection of
  the ECG. The average reference is taken after the manual rejection, so that a detached electrode
  does not enter it.
- Standard choices that cannot be expected to change a result (O5): zero-phase filtering, inclusive
  lower and exclusive upper band edges, no taper, PAD_S of signal on each side of a segment while
  filtering. ICA is extended infomax (as EEGLAB's runica) solved with picard and started from the
  identity matrix, so no random number is drawn.
- ELECTRODES_1010 gives the HydroCel net's equivalents of the 10-10 names in Methods 2.7; the
  notebook checks them against the electrode positions in the files' headers.
"""

from __future__ import annotations

import ast
import io
import json
import re
import time
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import optimize, stats
from scipy.io import loadmat
from scipy.signal import butter, sosfiltfilt

DATASET, SNAPSHOT = "ds003751", "1.0.6"
PAPER_KEY = "mishra-2022"
FS, N_CHANNELS, FRAME_BYTES = 250, 132, 132 * 4
CZ, ECG = 128, 129                      # column of the reference electrode and of the ECG
SEGMENT_S, BASELINE_S = (-6, 1), (10, 70)
PAD_S = 10
BANDS = {"theta": (4, 8), "alpha": (8, 13), "lower beta": (13, 20), "upper beta": (20, 30), "gamma": (30, 40)}
ECG_BAND = (25, 40)
ELECTRODES_1010 = {"Fp1": 22, "AF3": 23, "AF7": 26, "Fp2": 9, "AF4": 3, "AF8": 2, "FC1": 13, "FC3": 29,
                   "FC5": 28, "FC2": 112, "FC4": 111, "FC6": 117, "O1": 70, "PO7": 65, "O2": 83, "PO8": 90}
_REGION_NAMES = {
    "left PF": ["Fp1", "AF3", "AF7", 18, 21, 25], "right PF": ["Fp2", "AF4", "AF8", 8, 10, 14],
    "left FC": ["FC1", "FC3", "FC5", 20], "right FC": ["FC2", "FC4", "FC6", 118],
    "left PO": ["O1", "PO7", 66, 69, 73, 74], "right PO": ["PO8", "O2", 82, 84, 88, 89]}
REGIONS = {r: [ELECTRODES_1010.get(e, e) for e in es] for r, es in _REGION_NAMES.items()}   # E numbers
MANUAL_PP, MANUAL_FRACTION = 500.0, 0.2  # microvolts peak to peak in 1 s; fraction of windows or electrodes
BLINK_P, KURTOSIS_Z, BRAIN_P = 0.8, 5.0, 0.3
MIN_KEPT_S = 4
ECG_FLAT_UV = 1.0


# ---------------------------------------------------------------- files

def _open(url: str, headers: dict | None = None, data: bytes | None = None) -> bytes:
    for attempt in range(5):
        try:
            request = urllib.request.Request(url, data=data, headers={"User-Agent": "python", **(headers or {})})
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except OSError:
            if attempt == 4:
                raise
            time.sleep(2 ** attempt)


def list_files(snapshot: str = SNAPSHOT) -> dict[str, dict]:
    """Path -> {size, id, url} of every file of a snapshot; the URLs are pinned to it."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size directory id urls } } }' % (DATASET, snapshot))
    answer = json.loads(_open("https://openneuro.org/crn/graphql", {"Content-Type": "application/json"},
                              json.dumps({"query": query}).encode()))
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in answer["data"]["snapshot"]["files"] if not f["directory"]}


def participants(files: dict) -> list[str]:
    return sorted({p.split("/")[0] for p in files if p.startswith("sub-")})


def paths(subject: str) -> dict[str, str]:
    return {"set": f"{subject}/eeg/{subject}_task-Emotion_eeg.set", "fdt": f"{subject}/eeg/{subject}_task-Emotion_eeg.fdt",
            "events": f"{subject}/eeg/{subject}_task-emotion_events.tsv", "json": f"{subject}/eeg/{subject}_task-emotion_eeg.json",
            "beh": f"{subject}/beh/{subject}_task-Emotion_beh.tsv"}


def read_header(files: dict, subject: str) -> dict:
    """What the .set header says: channels, samples, rate, labels, positions, event latencies."""
    m = loadmat(io.BytesIO(_open(files[paths(subject)["set"]]["url"])), squeeze_me=True, struct_as_record=False)
    get = (lambda k: getattr(m["EEG"], k)) if "EEG" in m else m.__getitem__
    locs = get("chanlocs")
    xyz = np.array([[c.X, c.Y, c.Z] if np.size(c.X) == 1 and np.size(c.Y) == 1 else [np.nan] * 3 for c in locs], float)
    return {"subject": subject, "nbchan": int(get("nbchan")), "pnts": int(get("pnts")), "srate": float(get("srate")),
            "labels": [str(c.labels) for c in locs], "xyz": xyz,
            "latency": np.array([float(e.latency) for e in get("event")])}


def _clicks(text) -> list[float]:
    return [float(v) for v in ast.literal_eval(text)] if isinstance(text, str) and text.startswith("[") else []


def load_participant(files: dict, subject: str) -> dict:
    """Header, events, ratings, and how many samples the .fdt file really holds."""
    p = paths(subject)
    events = pd.read_csv(io.BytesIO(_open(files[p["events"]]["url"])), sep="\t")
    beh = pd.read_csv(io.BytesIO(_open(files[p["beh"]]["url"])), sep="\t") if p["beh"] in files else None
    return {"subject": subject, "header": read_header(files, subject), "events": events, "beh": beh,
            "sidecar": json.loads(_open(files[p["json"]]["url"])), "fdt_bytes": files[p["fdt"]]["size"],
            "samples_held": files[p["fdt"]]["size"] // FRAME_BYTES, "fdt_url": files[p["fdt"]]["url"]}


def load_all(files: dict) -> list[dict]:
    with ThreadPoolExecutor(8) as pool:
        return list(pool.map(lambda s: load_participant(files, s), participants(files)))


def read_samples(url: str, start: int, stop: int) -> np.ndarray:
    """Samples start to stop (0-based, stop excluded) of a .fdt file, as samples x 132 channels."""
    raw = _open(url, {"Range": f"bytes={start * FRAME_BYTES}-{stop * FRAME_BYTES - 1}"})
    return np.frombuffer(raw, "<f4").reshape(-1, N_CHANNELS)


def _stem(name) -> str:
    return re.sub(r"\.(mp4|m4v)$", "", str(name))


def trial_table(people: list[dict]) -> pd.DataFrame:
    """One row per video shown: its clicks in the events file and in the ratings file, its ratings,
    and which clicks have their whole -6 to 1 s segment in the .fdt file."""
    rows = []
    for p in people:
        ev = p["events"]
        shown = ev[ev.trial_type == "stm"]
        clicks = ev[ev.trial_type == "clic"].onset.to_numpy()
        ends = np.r_[shown.onset.to_numpy()[1:], np.inf]
        beh = {} if p["beh"] is None else {_stem(r.stimuliName): r for r in p["beh"].itertuples()}
        for onset, end, label in zip(shown.onset, ends, shown.label):
            stimulus = str(label).rsplit("_", 1)[0]
            mine = clicks[(clicks > onset) & (clicks < end)]
            b = beh.get(stimulus)
            first = np.round(mine).astype(int) - 1 + SEGMENT_S[0] * FS
            held = (first >= 0) & (first + (SEGMENT_S[1] - SEGMENT_S[0]) * FS <= p["samples_held"])
            rows.append({"subject": p["subject"], "stimulus": stimulus, "emotional": not stimulus.startswith("neutral"),
                         "onset": onset, "clicks": mine, "n_clicks": len(mine), "n_held": int(held.sum()),
                         "clicks_held": mine[held], "rated": b is not None,
                         "clicks_beh": [] if b is None else _clicks(b.MouseClick),
                         **{k: (np.nan if b is None else float(getattr(b, k)))
                            for k in ("valence", "arousal", "dominance", "liking", "familiarity", "relevance")}})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- preprocessing

def band_power(x: np.ndarray, band: tuple) -> np.ndarray:
    """Mean over the band's frequencies of the squared amplitude (Methods 2.6); x is channels x samples."""
    n = x.shape[-1]
    amplitude = 2 * np.abs(np.fft.rfft(x, axis=-1)) / n
    f = np.fft.rfftfreq(n, 1 / FS)
    return (amplitude[..., (f >= band[0]) & (f < band[1])] ** 2).mean(-1)


def _filtered(url: str, held: int, start: int, stop: int) -> np.ndarray:
    a, b = max(0, start - PAD_S * FS), min(held, stop + PAD_S * FS)
    x = read_samples(url, a, b).astype(float)
    sos = butter(5, [1, 40], btype="bandpass", fs=FS, output="sos")
    return sosfiltfilt(sos, x - x.mean(0), axis=0)[start - a:stop - a].T


def _fit_ica(raw, rank):
    from mne.preprocessing import ICA
    ica = ICA(n_components=rank, method="picard", max_iter=500,
              fit_params={"extended": True, "ortho": False, "w_init": np.eye(rank)})
    ica.fit(raw, verbose="error")
    return ica


def _probabilities(raw, ica):
    from mne_icalabel.iclabel import iclabel_label_components
    return iclabel_label_components(raw, ica, inplace=False, backend="onnx")  # brain, muscle, eye, heart, line, channel, other


def _powers(x, names, spans, bads_interpolated=None):
    """Region x band power per click segment, by the two readings of O2."""
    number = {int(n[1:]): i for i, n in enumerate(names)}
    out = {}
    for region, electrodes in REGIONS.items():
        index = [number[e] for e in electrodes if e in number]
        for band, limits in BANDS.items():
            for how in ("power then mean", "mean then power"):
                if not index:
                    out[(region, band, how)] = np.full(len(spans), np.nan)
                    continue
                values = []
                for a, b in spans:
                    seg = x[index, a:b]
                    values.append(band_power(seg, limits).mean() if how == "power then mean" else band_power(seg.mean(0), limits))
                out[(region, band, how)] = np.array(values)
    return out


def preprocess(job: dict) -> dict:
    """Clean one participant's baseline and click segments and measure their power.

    job: subject, url, held (samples in the file), base (sample of the baseline marker), clicks."""
    import mne
    from threadpoolctl import threadpool_limits
    warnings.filterwarnings("ignore")
    mne.set_log_level("ERROR")
    started = time.time()
    with threadpool_limits(1):
        spans = [(job["base"] + BASELINE_S[0] * FS, job["base"] + BASELINE_S[1] * FS)]
        for c in job["clicks"]:
            a = int(round(c)) - 1 + SEGMENT_S[0] * FS
            spans.append((a, a + (SEGMENT_S[1] - SEGMENT_S[0]) * FS))
        parts = [_filtered(job["url"], job["held"], a, b) for a, b in spans]
        ecg = [p[ECG] for p in parts[1:]]
        x = np.concatenate([p[:129] for p in parts], axis=1)        # microvolts, referenced to Cz
        owner = np.concatenate([np.full(p.shape[1], i) for i, p in enumerate(parts)])
        names = np.array([f"E{i + 1}" for i in range(129)])
        # Stand-in for the manual rejection: electrodes, then 1 s windows, of very high amplitude.
        w = x.reshape(129, -1, FS)
        high = np.ptp(w, axis=2) > MANUAL_PP
        bad = high.mean(1) > MANUAL_FRACTION
        bad[CZ] = False
        window_ok = high[~bad].mean(0) <= MANUAL_FRACTION
        keep = np.repeat(window_ok, FS)
        x, owner, names = x[~bad][:, keep], owner[keep], names[~bad]
        kept_s = np.array([(owner == i + 1).sum() / FS for i in range(len(job["clicks"]))])
        clicks_ok = kept_s >= MIN_KEPT_S
        info = {"subject": job["subject"], "electrodes_manual": int(bad.sum()), "windows_removed": int((~window_ok).sum()),
                "windows": len(window_ok), "baseline_s": float((owner == 0).sum() / FS), "clicks_in": len(clicks_ok),
                "clicks_kept": int(clicks_ok.sum())}
        ecg_sd = np.array([e.std() for e in ecg])
        ecg_power = np.array([band_power(e, ECG_BAND) for e in ecg])
        result = {"info": info, "clicks": np.asarray(job["clicks"]), "clicks_ok": clicks_ok, "ecg_sd": ecg_sd,
                  "ecg_power": ecg_power, "power": {}}
        if not clicks_ok.any():
            return result
        x = x - x.mean(0)                                            # average reference, Cz included
        montage = mne.channels.make_standard_montage("GSN-HydroCel-129")
        montage.rename_channels({"Cz": "E129"})

        def as_raw(data, labels):
            raw = mne.io.RawArray(data * 1e-6, mne.create_info(list(labels), FS, "eeg"))
            raw.set_montage(montage)
            raw.info["highpass"] if False else None
            return raw.set_eeg_reference("average", projection=False)

        raw = as_raw(x, names)
        rank = np.linalg.matrix_rank(np.cov(raw.get_data() * 1e6), tol=1e-6)
        ica = _fit_ica(raw, int(min(rank, len(names) - 1)))
        p1 = _probabilities(raw, ica)
        blinks = np.flatnonzero(p1[:, 2] > BLINK_P)
        info["blink_components"] = len(blinks)
        cleaned = ica.apply(raw.copy(), exclude=list(blinks)).get_data() * 1e6
        k = stats.kurtosis(cleaned, axis=1)
        z = (k - k.mean()) / k.std()
        auto = np.abs(z) > KURTOSIS_Z
        info["electrodes_auto"] = int(auto.sum())
        click_spans = []
        for i in range(len(clicks_ok)):
            idx = np.flatnonzero(owner == i + 1)
            click_spans.append((idx[0], idx[-1] + 1) if clicks_ok[i] else (0, 0))
        good_spans = [s for s, ok in zip(click_spans, clicks_ok) if ok]
        for rejection, drop in (("kurtosis", auto), ("manual only", np.zeros_like(auto))):
            raw2 = as_raw(cleaned[~drop], names[~drop])
            rank2 = np.linalg.matrix_rank(np.cov(raw2.get_data() * 1e6), tol=1e-6)
            ica2 = _fit_ica(raw2, int(min(rank2, (~drop).sum() - 1)))
            p2 = _probabilities(raw2, ica2)
            brain = p2[:, 0] > BRAIN_P
            info[f"brain_components {rejection}"] = int(brain.sum())
            info[f"components {rejection}"] = len(brain)
            final = ica2.apply(raw2.copy(), exclude=list(np.flatnonzero(~brain)))
            if not brain.any():
                continue
            data = final.get_data() * 1e6
            for key, v in _powers(data, names[~drop], good_spans).items():
                result["power"][(rejection, "left out", *key)] = v
            missing = [f"E{i + 1}" for i in range(129) if f"E{i + 1}" not in set(names[~drop])]
            if missing:
                full = mne.io.RawArray(np.vstack([data, np.zeros((len(missing), data.shape[1]))]) * 1e-6,
                                       mne.create_info(list(names[~drop]) + missing, FS, "eeg"))
                full.set_montage(montage)
                full.info["bads"] = missing
                full.interpolate_bads(reset_bads=True)
                data, labels = full.get_data() * 1e6, list(names[~drop]) + missing
            else:
                labels = list(names)
            for key, v in _powers(data, labels, good_spans).items():
                result["power"][(rejection, "interpolated", *key)] = v
        info["seconds"] = round(time.time() - started, 1)
        import resource
        info["peak_gb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2)
    return result


def jobs(people: list[dict], trials: pd.DataFrame) -> list[dict]:
    """The participants with a rated emotional trial whose click segment is in the file."""
    out = []
    for p in people:
        t = trials[(trials.subject == p["subject"]) & trials.emotional & trials.rated & (trials.n_held > 0)]
        base = p["events"][p["events"].trial_type == "base"].onset
        if len(t):
            out.append({"subject": p["subject"], "url": p["fdt_url"], "held": p["samples_held"],
                        "base": int(round(base.iloc[0])) - 1, "clicks": np.concatenate(list(t.clicks_held))})
    return out


def preprocess_all(work: list[dict], processes: int = 4) -> list[dict]:
    with ProcessPoolExecutor(processes) as pool:
        return list(pool.map(preprocess, work))
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/mishra-2022'); sys.dont_write_bytecode=True
import dens
T=sys.argv[1]
if __name__=='__main__':
    f=dens.list_files(); P=dens.load_all(f); t=dens.trial_table(P); pickle.dump((P,t),open(T+'/pt.pkl','wb'))
    e=t[t.emotional]; print(len(t),(e.n_clicks>0).sum(),(e.n_held>0).sum(),((e.n_held>0)&e.rated).sum(),e[(e.n_held>0)&e.rated].subject.nunique())
    print(e[(e.n_held>0)&e.rated].groupby('subject').n_held.agg(['size','sum']).T.to_string())
    print(e[(e.n_clicks>0)][['arousal','familiarity']].describe())
    J=dens.jobs(P,t); s=time.time(); r=dens.preprocess(J[int(sys.argv[2])]); print(J[int(sys.argv[2])],r['info'],time.time()-s); print(r['ecg_sd'],r['ecg_power'],list(r['power'].items())[:4])
E
$TMPDIR/v/bin/python $TMPDIR/t1.py $TMPDIR 0; date -u
```

```
[0;93m2026-12-30 07:47:41.875102861 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
432 264 114 85 24
subject  sub-mit003  sub-mit004  sub-mit007  sub-mit014  sub-mit017  sub-mit022  sub-mit023  sub-mit032  sub-mit035  sub-mit039  sub-mit040  sub-mit051  sub-mit052  sub-mit061  sub-mit076  sub-mit081  sub-mit096  sub-mit097  sub-mit108  sub-mit117  sub-mit121  sub-mit122  sub-mit123  sub-mitb2017007
size              6           6           2           1           2           1           2           2           2           4           1           3           2           6           3           1           1           1           5           8           8           7           5                6
sum               7           9           2           4           4           4           4           7           6           5           3          11          12           9           8           2           2           1           8          12          15          20          11                8
          arousal  familiarity
count  226.000000   226.000000
mean     6.200044     3.022124
std      2.358251     1.431222
min      1.000000     1.000000
25%      4.945000     2.000000
50%      6.940000     3.000000
75%      8.010000     4.000000
max      9.000000     5.000000
{'subject': 'sub-mit003', 'url': 'https://s3.amazonaws.com/openneuro.org/ds003751/sub-mit003/eeg/sub-mit003_task-Emotion_eeg.fdt?versionId=P9MoxMxR.iLv4.l10X.ncjr.3bzkQzXn', 'held': 674090, 'base': 101162, 'clicks': array([155877.742823, 262798.223311, 313893.472722, 318582.722584,
       396881.487541, 431681.987778, 463769.98764 ])} {'subject': 'sub-mit003', 'electrodes_manual': 2, 'windows_removed': 0, 'windows': 109, 'baseli
[... 8 more lines not kept]
```

**Agent**

The pipeline works on one participant, at 108 s each. The rest go through a four-process pool in one call, alongside checks of the mixed-model code on synthetic data.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/mishra-2022/dens.py'; s=open(p).read()
s=s.replace('            raw.info["highpass"] if False else None\n','')
s+='''

# ---------------------------------------------------------------- mixed models (Methods 2.8)

def _dummies(groups) -> np.ndarray:
    codes, _ = pd.factorize(np.asarray(groups))
    return np.eye(codes.max() + 1)[codes]


def lmm(y, x, names, groups: list) -> dict:
    """Linear mixed model with one random intercept per element of `groups`, by REML, as lme4's lmer
    fits it (relative standard deviations bounded at 0), with Kenward-Roger F tests of each
    coefficient (Kenward & Roger 1997; for one numerator degree of freedom F = b^2 / adjusted
    variance, and the denominator is 2 / A2)."""
    y, x = np.asarray(y, float), np.asarray(x, float)
    scale = y.std()
    y = y / scale
    size = np.sqrt((x ** 2).mean(0))
    x = x / size
    n, k = x.shape
    zz = [z @ z.T for z in map(_dummies, groups)]

    def parts(theta):
        v = np.eye(n) + sum(t * t * m for t, m in zip(theta, zz))
        c = np.linalg.cholesky(v)
        xs, ys = np.linalg.solve(c, x), np.linalg.solve(c, y)
        a = xs.T @ xs
        b = np.linalg.solve(a, xs.T @ ys)
        rss = ((ys - xs @ b) ** 2).sum()
        return 2 * np.log(np.diag(c)).sum() + np.linalg.slogdet(a)[1] + (n - k) * np.log(rss), b, rss / (n - k), v

    best = min((optimize.minimize(lambda t: parts(t)[0], [s] * len(zz), method="L-BFGS-B",
                                  bounds=[(0, None)] * len(zz)) for s in (0.05, 0.5, 1.5)), key=lambda r: r.fun)
    theta = np.where(best.x < 1e-4, 0, best.x)
    _, beta, s2, v = parts(theta)
    vi = np.linalg.inv(v * s2)
    phi = np.linalg.inv(x.T @ vi @ x)
    proj = vi - vi @ x @ phi @ x.T @ vi
    g = [np.eye(n), *zz]
    r = range(len(g))
    pg = [proj @ m for m in g]
    w = np.linalg.pinv(np.array([[0.5 * (pg[i] * pg[j].T).sum() for j in r] for i in r]))
    vx = vi @ x
    p = [-vx.T @ m @ vx for m in g]
    q = [[vx.T @ g[i] @ vi @ g[j] @ vx for j in r] for i in r]
    adjusted = phi + 2 * phi @ sum(w[i, j] * (q[i][j] - p[i] @ phi @ p[j]) for i in r for j in r) @ phi
    out = {}
    for c, name in enumerate(names):
        t = np.array([(phi @ p[i] @ phi)[c, c] / phi[c, c] for i in r])
        ddf = 2 / (t @ w @ t)
        f = beta[c] ** 2 / adjusted[c, c]
        out[name] = {"b": beta[c] * scale / size[c], "se": np.sqrt(adjusted[c, c]) * scale / size[c],
                     "F": f, "ddf": ddf, "p": stats.f.sf(f, 1, ddf)}
    return {"coef": out, "sd": theta * np.sqrt(s2) * scale, "theta": theta, "residual_sd": np.sqrt(s2) * scale,
            "n": n, "groups": [m.shape[0] and len(np.unique(np.asarray(gr))) for m, gr in zip(zz, groups)]}


def glmm(y, x, names, group) -> dict:
    """Logistic mixed model with a random intercept, by the Laplace approximation of the likelihood
    (as lme4's glmer), with Wald tests from the Hessian of the deviance."""
    y, x = np.asarray(y, float), np.asarray(x, float)
    code, levels = pd.factorize(np.asarray(group))
    m, (n, k) = len(levels), x.shape
    qmat, rmat = np.linalg.qr(x)
    qmat, rmat = qmat * np.sqrt(n), rmat / np.sqrt(n)

    def deviance(par):
        eta0, u = qmat @ par[1:], np.zeros(m)
        for _ in range(100):
            mu = 1 / (1 + np.exp(-np.clip(eta0 + par[0] * u[code], -500, 500)))
            h = 1 + par[0] ** 2 * np.bincount(code, mu * (1 - mu), m)
            step = (par[0] * np.bincount(code, y - mu, m) - u) / h
            u = u + np.clip(step, -3, 3)
            if np.abs(step).max() < 1e-10:
                break
        eta = eta0 + par[0] * u[code]
        mu = 1 / (1 + np.exp(-np.clip(eta, -500, 500)))
        h = 1 + par[0] ** 2 * np.bincount(code, mu * (1 - mu), m)
        return -2 * (y * eta - np.logaddexp(0, eta)).sum() + (u ** 2).sum() + np.log(h).sum()

    bounds = [(0, None)] + [(-60, 60)] * k
    best = min((optimize.minimize(deviance, np.r_[s, np.zeros(k)], method="L-BFGS-B", bounds=bounds,
                                  options={"maxiter": 2000, "maxfun": 100000, "ftol": 1e-13, "gtol": 1e-7})
                for s in (0.3, 1.5)), key=lambda r: r.fun)
    par = best.x
    free = np.arange(k + 1) if par[0] > 1e-3 else np.arange(1, k + 1)
    e = np.eye(k + 1) * 1e-3
    hess = np.array([[(deviance(par + e[i] + e[j]) - deviance(par + e[i] - e[j]) - deviance(par - e[i] + e[j])
                       + deviance(par - e[i] - e[j])) / 4e-6 for j in free] for i in free])
    cov = np.linalg.pinv(hess / 2)[-k:, -k:]
    back = np.linalg.inv(rmat)
    beta, se = back @ par[1:], np.sqrt(np.diag(back @ cov @ back.T))
    z = beta / se
    separated = bool(np.abs(qmat @ par[1:]).max() > 30 or np.abs(par[1:]).max() > 59 or not np.isfinite(se).all())
    return {"coef": {nm: {"b": beta[i], "se": se[i], "z": z[i], "p": 2 * stats.norm.sf(abs(z[i]))} for i, nm in enumerate(names)},
            "sd": par[0], "n": n, "groups": m, "converged": bool(best.success) and not separated, "deviance": best.fun}


def design(columns: dict, terms: list[str]) -> np.ndarray:
    """Intercept and the named terms; "a:b" is a product."""
    return np.column_stack([np.ones(len(next(iter(columns.values()))))]
                           + [np.prod([columns[c] for c in t.split(":")], axis=0) for t in terms])
'''
open(p,'w').write(s)
E
cat > $TMPDIR/run_pre.py <<'E'
import sys,pickle,time; sys.path.insert(0,'entries/mishra-2022'); sys.dont_write_bytecode=True
import dens
from concurrent.futures import ProcessPoolExecutor
T=sys.argv[1]
if __name__=='__main__':
    P,t=pickle.load(open(T+'/pt.pkl','rb')); J=dens.jobs(P,t); s=time.time(); R=[]
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(dens.preprocess,J):
            R.append(r); print(round(time.time()-s),r['info'],r['ecg_sd'].round(0).tolist(),r['ecg_power'].round(3).tolist(),flush=True)
            pickle.dump(R,open(T+'/pre.pkl','wb'))
E
cat > $TMPDIR/t_models.py <<'E'
import sys,time; sys.path.insert(0,'entries/mishra-2022'); sys.dont_write_bytecode=True
import numpy as np,dens,warnings; warnings.filterwarnings('ignore')
import statsmodels.api as sm
rng=np.random.default_rng(1); 
g=rng.integers(0,24,85); a=rng.normal(size=85); f=rng.integers(1,6,85).astype(float)
X=dens.design({'a':a,'f':f},['a','f','a:f']); nm=['1','a','f','a:f']
y=.3*a+rng.normal(size=24)[g]*.8+rng.normal(size=85)
r=dens.lmm(y,X,nm,[g]); m=sm.MixedLM(y,X,g).fit(reml=True)
print('lmm',[round(r['coef'][k]['b'],5) for k in nm],m.fe_params.round(5),r['sd'],np.sqrt(m.cov_re),r['residual_sd'],np.sqrt(m.scale)); print({k:(round(v['F'],3),round(v['ddf'],1),round(v['p'],4),round(v['se'],4)) for k,v in r['coef'].items()},m.bse_fe)
# balanced one-way: KR ddf for the mean must be groups-1 ; paired design
gb=np.repeat(np.arange(10),6); yb=rng.normal(size=10)[gb]+rng.normal(size=60)
print('balanced mean ddf (9 expected)',dens.lmm(yb,np.ones((60,1)),['1'],[gb])['coef']['1']['ddf'])
xb=np.tile([0,1.],30); print('within ddf (49 expected)',dens.lmm(yb,np.c_[np.ones(60),xb],['1','x'],[gb])['coef']['x']['ddf'])
# null type-I
s=time.time(); p=[];pz=[]
for i in range(300):
    y=rng.normal(size=24)[g]*.6+rng.normal(size=85); p.append(dens.lmm(y,X,nm,[g])['coef']['a:f']['p'])
print('lmm false positive',np.mean(np.array(p)<.05),'ms each',(time.time()-s)/300*1e3)
# glmm vs quadrature max-likelihood
s=time.time(); G=np.repeat(np.arange(40),6); a=rng.normal(size=240); XX=np.c_[np.ones(240),a]
yy=(rng.random(240)<1/(1+np.exp(-(.3+.7*a+rng.normal(size=40)[G])))).astype(float)
r=dens.glmm(yy,XX,['1','a'],G); print('glmm',r,(time.time()-s))
from scipy.optimize import minimize
xq,wq=np.polynomial.hermite_e.hermegauss(40); wq=wq/wq.sum()
def nll(p):
    e=XX@p[1:]; L=0
    lp=np.array([np.bincount(G,(yy*(e+p[0]*x)-np.logaddexp(0,e+p[0]*x)),40) for x in xq]); return -np.log((np.exp(lp)*wq[:,None]).sum(0)).sum()
print('quadrature',minimize(nll,[1,0,0]).x)
r=dens.glmm(yy,XX,['1','a'],np.arange(240)//240); m=sm.Logit(yy,XX).fit(disp=0)
ns=dens.glmm((rng.random(240)<.5).astype(float),XX,['1','a'],G); print('small sd',ns['sd'])
E
$TMPDIR/v/bin/python $TMPDIR/t_models.py > $TMPDIR/tm.log 2>&1 & 
$TMPDIR/v/bin/python $TMPDIR/run_pre.py $TMPDIR 2>&1 | grep -v onnxruntime; wait; cat $TMPDIR/tm.log; date -u
```

```
189 {'subject': 'sub-mit003', 'electrodes_manual': 2, 'windows_removed': 0, 'windows': 109, 'baseline_s': 60.0, 'clicks_in': 7, 'clicks_kept': 7, 'blink_components': 7, 'electrodes_auto': 1, 'brain_components kurtosis': 21, 'components kurtosis': 119, 'brain_components manual only': 24, 'components manual only': 119, 'seconds': 189.2, 'peak_gb': 0.98} [467.0, 452.0, 499.0, 479.0, 454.0, 475.0, 480.0] [27.349, 23.92, 35.541, 69.171, 23.79, 25.189, 26.182]
213 {'subject': 'sub-mit004', 'electrodes_manual': 0, 'windows_removed': 0, 'windows': 123, 'baseline_s': 60.0, 'clicks_in': 9, 'clicks_kept': 9, 'blink_components': 3, 'electrodes_auto': 1, 'brain_components kurtosis': 28, 'components kurtosis': 125, 'brain_components manual only': 31, 'components manual only': 125, 'seconds': 212.5, 'peak_gb': 1.11} [329.0, 296.0, 293.0, 313.0, 313.0, 335.0, 333.0, 312.0, 308.0] [151.042, 127.555, 131.693, 135.882, 151.243, 155.626, 149.142, 118.822, 129.291]
213 {'subject': 'sub-mit007', 'electrodes_manual': 2, 'windows_removed': 0, 'windows': 74, 'baseline_s': 60.0, 'clicks_in': 2, 'clicks_kept': 2, 'blink_components': 2, 'electrodes_auto': 0, 'brain_components kurtosis': 111, 'components kurtosis': 124, 'brain_components manual only': 111, 'components manual only': 124, 'seconds': 146.3, 'peak_gb': 0.88} [318.0, 310.0] [138.916, 123.768]
213 {'subject': 'sub-mit014', 'electrodes_manual': 0, 'windows_removed': 0, 'windows': 88, 'baseline_s': 60.0, 'clicks_in': 4, 'clicks_kept': 4, 'blink_components': 5, 'electrodes_auto': 1, 'brain_components kurtosis': 50, 'components kurtosis': 123, 'brain_components manual only': 33, 'components manual only': 123, 'seconds': 161.0, 'peak_gb': 0.97} [295.0, 281.0, 275.0, 281.0] [139.088, 117.869, 106.678, 109.681]
285 {'subject': 'sub-mit017', 'electrodes_manual': 1, 'windows_removed': 0, 'windows': 88, 'baseline_s': 60.0, 'clicks_in': 4, 'clicks_kept': 4, 'blink_components': 14, 'electrodes_auto': 0, 'brain_components kurtosis': 11, 'componen
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/prof.py <<'E'
import sys,pickle,time,cProfile,pstats; sys.path.insert(0,'entries/mishra-2022'); sys.dont_write_bytecode=True
import dens
P,t=pickle.load(open(sys.argv[1]+'/pt.pkl','rb')); J=[j for j in dens.jobs(P,t) if j['subject']=='sub-mit097']
pr=cProfile.Profile(); pr.enable(); r=dens.preprocess(J[0]); pr.disable()
print(r['info']); pstats.Stats(pr).sort_stats('cumtime').print_stats(45)
E
timeout 100 $TMPDIR/v/bin/python $TMPDIR/prof.py $TMPDIR 2>&1 | grep -v onnxr | cut -c1-140 | tail -52; grep -n '"blocked"\|output\|notebook' schemas/attempt.schema.json | head -30
```

```
{'subject': 'sub-mit097', 'electrodes_manual': 0, 'windows_removed': 0, 'windows': 67, 'baseline_s': 60.0, 'clicks_in': 1, 'clicks_kept': 1,
         35020794 function calls (34964074 primitive calls) in 77.380 seconds

   Ordered by: cumulative time
   List reduced from 5224 to 45 due to restriction <45>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        3    0.000    0.000   53.695   17.898 entries/mishra-2022/dens.py:188(_fit_ica)
        3    0.000    0.000   53.661   17.887 <decorator-gen-350>:1(fit)
        3    0.000    0.000   53.661   17.887 /tmp/claude-1001/v/lib/python3.13/site-packages/mne/preprocessing/ica.py:609(fit)
        3    0.000    0.000   52.873   17.624 /tmp/claude-1001/v/lib/python3.13/site-packages/mne/preprocessing/ica.py:795(_fit_raw)
        3    0.001    0.000   52.866   17.622 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/contextlib.py:82(inner)
        3    0.005    0.002   52.859   17.620 /tmp/claude-1001/v/lib/python3.13/site-packages/mne/preprocessing/ica.py:906(_fit)
        3    0.021    0.007   52.547   17.516 /tmp/claude-1001/v/lib/python3.13/site-packages/picard/solver.py:16(picard)
        3   21.487    7.162   52.519   17.506 /tmp/claude-1001/v/lib/python3.13/site-packages/picard/_core_picard.py:13(core_picard)
     1257   11.603    0.009   23.234    0.018 /tmp/claude-1001/v/lib/python3.13/site-packages/picard/_core_picard.py:195(_line_search)
        3    0.001    0.000   14.341    4.780 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:25(get_iclabe
        3    0.009    0.003   13.825    4.608 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:198(_eeg_topo
      380    0.022    0.000   13.766    0.036 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/features.py:213(_topoplot
      380    3.017    0.008   13.697    0.036 /tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel/_utils.py:87(_gd
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/mishra-2022/dens.py'; s=open(p).read()
s=s.replace('''        for rejection, drop in (("kurtosis", auto), ("manual only", np.zeros_like(auto))):
''','''        for rejection, drop in (("kurtosis", auto), ("manual only", np.zeros_like(auto))):
            if rejection == "manual only" and not auto.any():        # nothing was rejected: the same run
                for key in list(result["power"]):
                    result["power"][("manual only", *key[1:])] = result["power"][key]
                for what in ("brain_components", "components"):
                    info[f"{what} manual only"] = info[f"{what} kurtosis"]
                continue
''')
s=s.replace('''    with ProcessPoolExecutor(processes) as pool:
        return list(pool.map(preprocess, work))
''','''    order = sorted(range(len(work)), key=lambda i: -len(work[i]["clicks"]))     # longest first
    with ProcessPoolExecutor(processes) as pool:
        done = dict(zip(order, pool.map(preprocess, [work[i] for i in order])))
    return [done[i] for i in range(len(work))]


SCREENS = ("vlnc", "arsl", "dmns", "lkng", "fmrt", "relv")


def screen_response(person: dict, shift_s: float = 0.0, most: int = 24) -> dict:
    """Evoked response over the occipital electrodes to the rating screens, whose times are in the
    events file: RMS of the median over screens at 50 to 300 ms, over that of the 250 ms before."""
    ev = person["events"]
    onsets = ev[ev.trial_type.isin(SCREENS)].onset.to_numpy() + shift_s * FS
    onsets = [int(round(o)) - 1 for o in onsets if o - 3 * FS > 0 and o + 3 * FS < person["samples_held"]][:most]
    sos = butter(4, [1, 30], btype="bandpass", fs=FS, output="sos")
    index = np.array(REGIONS["left PO"] + REGIONS["right PO"]) - 1
    epochs = []
    for o in onsets:
        x = read_samples(person["fdt_url"], o - 2 * FS, o + 2 * FS)[:, :129].astype(float)
        x = sosfiltfilt(sos, x - x.mean(0), axis=0)
        x = x[:, index] - np.median(x, axis=1, keepdims=True)
        epochs.append(x[FS:3 * FS])
    if len(epochs) < 6:
        return {"subject": person["subject"], "screens": len(epochs), "ratio": np.nan}
    m = np.median(epochs, axis=0)
    rms = lambda a, b: np.sqrt((m[FS + int(a * FS):FS + int(b * FS)] ** 2).mean())
    return {"subject": person["subject"], "screens": len(epochs), "ratio": rms(0.05, 0.3) / rms(-0.25, 0)}
''')
s+='''

# ---------------------------------------------------------------- observations and readings (Methods 2.8; O1 to O4)

EEG_READINGS = [(r, m, h) for r in ("kurtosis", "manual only") for m in ("left out", "interpolated")
                for h in ("power then mean", "mean then power")]
ECG_READINGS = ["flat segments left out", "participant with flat segments left out"]
SCALES = ["raw", "power standardized", "all standardized"]
MAIN = (("kurtosis", "left out", "power then mean"), "flat segments left out")


def observations(cleaned: list[dict], trials: pd.DataFrame, eeg=MAIN[0], ecg=MAIN[1]) -> pd.DataFrame:
    """One row per participant and stimulus: the mean EEG power of each region and band and the mean
    ECG midF power over the trial's clicks, with its ratings."""
    rows = []
    for c in cleaned:
        flat = c["ecg_sd"] < ECG_FLAT_UV
        if not c["power"] or (ecg == ECG_READINGS[1] and flat.any()):
            continue
        ok = c["clicks_ok"]
        position = np.cumsum(ok) - 1
        for t in trials[(trials.subject == c["subject"]) & trials.emotional].itertuples():
            use = [i for i in np.flatnonzero(np.isin(c["clicks"], t.clicks_held)) if ok[i] and not flat[i]]
            if use:
                rows.append({"subject": t.subject, "stimulus": t.stimulus, "familiarity": t.familiarity,
                             "arousal": t.arousal, "high": float(t.arousal > 5), "n_clicks": len(use),
                             "ecg": c["ecg_power"][use].mean(),
                             **{(r, b): c["power"][(*eeg[:2], r, b, eeg[2])][position[use]].mean()
                                for r in REGIONS for b in BANDS}})
    return pd.DataFrame(rows)


def scaled(obs: pd.DataFrame, region: str, band: str, scale: str) -> tuple[pd.DataFrame, dict]:
    """The model's columns under a reading of O1, and familiarity 1 to 5 on the same scale."""
    d = pd.DataFrame({"subject": obs.subject, "stimulus": obs.stimulus, "high": obs.high, "eeg": obs[(region, band)],
                      "ecg": obs.ecg, "fam": obs.familiarity}).dropna().reset_index(drop=True)
    m, s = d.fam.mean(), d.fam.std()
    marks = {"1": 1.0, "3": 3.0, "5": 5.0, "-1 SD": m - s, "mean": m, "+1 SD": m + s}
    if scale != "raw":
        for k in ("eeg", "ecg"):
            d[k] = (d[k] - d[k].mean()) / d[k].std()
    if scale == "all standardized":
        d["fam"] = (d.fam - m) / s
        marks = {k: (v - m) / s for k, v in marks.items()}
    return d, marks


def linear(obs, region, band, scale, terms=("ecg", "fam", "ecg:fam"), stimulus=False) -> dict:
    d, marks = scaled(obs, region, band, scale)
    fit = lmm(d.eeg, design(d, list(terms)), ["1", *terms], [d.subject] + ([d.stimulus] if stimulus else []))
    fit["marks"], fit["data"] = marks, d
    return fit


def logistic(obs, region, band, scale, terms=("ecg", "eeg", "fam", "ecg:eeg", "ecg:fam", "eeg:fam", "ecg:eeg:fam")) -> dict:
    d, marks = scaled(obs, region, band, scale)
    fit = glmm(d.high, design(d, list(terms)), ["1", *terms], d.subject)
    fit["marks"], fit["data"] = marks, d
    return fit


def slope(fit: dict, mark: str, of: str = "ecg") -> float:
    """Slope of `of` (ecg or eeg) at a familiarity, the other power at its mean."""
    b, d = {k: v["b"] for k, v in fit["coef"].items()}, fit["data"]
    f = fit["marks"][mark]
    other = "eeg" if of == "ecg" else "ecg"
    out = b.get(of, 0) + f * b.get(f"{of}:fam", 0)
    if "ecg:eeg" in b:
        out += d[other].mean() * (b["ecg:eeg"] + f * b.get("ecg:eeg:fam", 0))
    return out
'''
open(p,'w').write(s)
E
cat > $TMPDIR/ev.py <<'E'
import sys,pickle,time; sys.path.insert(0,'entries/mishra-2022'); sys.dont_write_bytecode=True
import dens,numpy as np,warnings; warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
T=sys.argv[1]; P,t=pickle.load(open(T+'/pt.pkl','rb')); R=pickle.load(open(T+'/pre.pkl','rb'))
def clock(sh):
    with ThreadPoolExecutor(8) as ex: return list(ex.map(lambda p:dens.screen_response(p,sh),P))
if sys.argv[2]=='clock':
    s=time.time()
    for sh in (0,1.5): print(sh,[(q['subject'][4:],q['screens'],round(q['ratio'],2)) for q in clock(sh)],round(time.time()-s))
else:
    o=dens.observations(R,t); print(len(o),o.subject.nunique(),o.high.value_counts().to_dict(),o.familiarity.round().value_counts().to_dict(), o.ecg.describe().round(1).to_dict())
    q=lambda f,k:(round(f['coef'][k]['b'],4),round(f['coef'][k]['p'],3))
    for sc in dens.SCALES:
        s=time.time()
        for r,b in [('left PF','gamma'),('right FC','lower beta'),('left PO','lower beta'),('right PO','alpha')]:
            f=dens.linear(o,r,b,sc); print(sc,r,b,{k:q(f,k) for k in f['coef']},'F',round(f['coef']['ecg:fam']['F'],2),round(f['coef']['ecg:fam']['ddf'],1),'slopes',[round(dens.slope(f,m),3) for m in '15'],'sd',f['sd'], 'stim',dens.linear(o,r,b,sc,stimulus=True)['theta'].round(3))
        for r,b in [('right PF','gamma'),('right FC','lower beta'),('left FC','alpha'),('left PO','lower beta'),('right PO','alpha')]:
            f=dens.logistic(o,r,b,sc); print(sc,'LOGIT',r,b,{k:q(f,k) for k in f['coef']},f['sd'],f['converged'],round(time.time()-s,1))
E
(timeout 170 $TMPDIR/v/bin/python $TMPDIR/ev.py $TMPDIR clock > $TMPDIR/c.log 2>&1 &) ; $TMPDIR/v/bin/python $TMPDIR/ev.py $TMPDIR m; sleep 5; for i in $(seq 20); do [ $(wc -l < $TMPDIR/c.log) -ge 2 ] && break; sleep 5; done; cat $TMPDIR/c.log; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/ev.py", line 11, in <module>
    o=dens.observations(R,t); print(len(o),o.subject.nunique(),o.high.value_counts().to_dict(),o.familiarity.round().value_counts().to_dict(), o.ecg.describe().round(1).to_dict())
  File "entries/mishra-2022/dens.py", line 485, in observations
    for t in trials[(trials.subject == c["subject"]) & trials.emotional].itertuples():
                                       ~^^^^^^^^^^^
KeyError: 'subject'
0 [('mit003', 24, np.float64(1.98)), ('mit004', 24, np.float64(1.81)), ('mit007', 18, np.float64(1.2)), ('mit014', 12, np.float64(1.33)), ('mit017', 12, np.float64(1.46)), ('mit022', 12, np.float64(1.48)), ('mit023', 24, np.float64(1.87)), ('mit024', 24, np.float64(1.12)), ('mit032', 24, np.float64(2.31)), ('mit035', 18, np.float64(1.3)), ('mit039', 24, np.float64(1.4)), ('mit040', 24, np.float64(1.69)), ('mit051', 24, np.float64(1.33)), ('mit052', 24, np.float64(1.16)), ('mit054', 0, nan), ('mit061', 24, np.float64(1.55)), ('mit067', 0, nan), ('mit072', 0, nan), ('mit074', 24, np.float64(1.53)), ('mit076', 24, np.float64(3.47)), ('mit079', 24, np.float64(1.63)), ('mit080', 24, np.float64(1.14)), ('mit081', 13, np.float64(1.61)), ('mit082', 1, nan), ('mit096', 9, np.float64(1.12)), ('mit097', 6, np.float64(1.16)), ('mit099', 6, np.float64(0.81)), ('mit104', 24, np.float64(1.77)), ('mit106', 24, np.float64(1.63)), ('mit107', 24, np.float64(1.67)), ('mit108', 24, np.float64(0.88)), ('mit111', 0, nan), ('mit113', 0, nan), ('mit114', 0, nan), ('mit116', 0, nan), ('mit117', 24, np.float64(1.08)), ('mit121', 24, np.float64(1.86)), ('mit122', 24, np.float64(1.19)), ('mit123', 24, np.float64(1.79)), ('mitb2017007', 24, np.float64(0.92))] 20
1.5 [('mit003', 24, np.float64(1.06)), ('mit004', 24, np.float64(0.82)), ('mit007', 18, np.float64(1.18)), ('mit014', 12, np.float64(0.99)), ('mit017', 12, np.float64(1.19)), ('mit022', 12, np.float64(1.28)), ('mit023', 24, np.float64(1.21)), ('mit024', 2
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/trials.subject == c\["subject"\]/trials.subject == c["info"]["subject"]/' entries/mishra-2022/dens.py; time $TMPDIR/v/bin/python $TMPDIR/ev.py $TMPDIR m
```

```
Exit code 1
84 24 {1.0: 62, 0.0: 22} {5.0: 23, 4.0: 22, 2.0: 16, 1.0: 13, 3.0: 10} {'count': 84.0, 'mean': 146.0, 'std': 81.4, 'min': 23.8, '25%': 80.2, '50%': 136.6, '75%': 186.5, 'max': 346.7}
Traceback (most recent call last):
  File "/tmp/claude-1001/ev.py", line 16, in <module>
    f=dens.linear(o,r,b,sc); print(sc,r,b,{k:q(f,k) for k in f['coef']},'F',round(f['coef']['ecg:fam']['F'],2),round(f['coef']['ecg:fam']['ddf'],1),'slopes',[round(dens.slope(f,m),3) for m in '15'],'sd',f['sd'], 'stim',dens.linear(o,r,b,sc,stimulus=True)['theta'].round(3))
  File "entries/mishra-2022/dens.py", line 513, in linear
    fit = lmm(d.eeg, design(d, list(terms)), ["1", *terms], [d.subject] + ([d.stimulus] if stimulus else []))
                     ~~~~~~^^^^^^^^^^^^^^^^
  File "entries/mishra-2022/dens.py", line 462, in design
    return np.column_stack([np.ones(len(next(iter(columns.values()))))]
                                                  ~~~~~~~~~~~~~~^^
TypeError: 'numpy.ndarray' object is not callable

real	0m1.771s
user	0m2.253s
sys	0m0.132s
```

**Agent calls Bash**

```bash
sed -i 's/np.ones(len(next(iter(columns.values()))))/np.ones(len(columns["fam"]))/; s/^    """Intercept and the named terms; "a:b" is a product."""/    """Intercept and the named terms; "a:b" is a product of columns."""/' entries/mishra-2022/dens.py; sed -i "s/design({'a':a,'f':f},\['a','f','a:f'\])/design({'ecg':a,'fam':f},['ecg','fam','ecg:fam'])/" $TMPDIR/t_models.py; (time $TMPDIR/v/bin/python $TMPDIR/ev.py $TMPDIR m) 2>&1 | sed 's/np.float64//g'
```

```
84 24 {1.0: 62, 0.0: 22} {5.0: 23, 4.0: 22, 2.0: 16, 1.0: 13, 3.0: 10} {'count': 84.0, 'mean': 146.0, 'std': 81.4, 'min': 23.8, '25%': 80.2, '50%': 136.6, '75%': 186.5, 'max': 346.7}
raw left PF gamma {'1': ((0.081), (0.018)), 'ecg': ((-0.0003), (0.156)), 'fam': ((-0.0122), (0.151)), 'ecg:fam': ((0.0001), (0.192))} F 1.74 69.7 slopes [(-0.0), (0.0)] sd [0.02141719] stim [0.604 0.179]
raw right FC lower beta {'1': ((0.0296), (0.032)), 'ecg': ((0.0001), (0.222)), 'fam': ((0.002), (0.296)), 'ecg:fam': ((-0.0), (0.388))} F 0.76 58.8 slopes [(0.0), (0.0)] sd [0.03850497] stim [6.139 0.18 ]
raw left PO lower beta {'1': ((0.0617), (0.545)), 'ecg': ((0.0008), (0.07)), 'fam': ((0.0048), (0.634)), 'ecg:fam': ((-0.0), (0.525))} F 0.41 57.5 slopes [(0.001), (0.001)] sd [0.39280804] stim [11.807  0.106]
raw right PO alpha {'1': ((0.0381), (0.703)), 'ecg': ((0.0009), (0.196)), 'fam': ((0.0312), (0.161)), 'ecg:fam': ((-0.0002), (0.192))} F 1.74 73.0 slopes [(0.001), (-0.0)] sd [0.13330796] stim [1.708 0.   ]
raw LOGIT right PF gamma {'1': ((-1.503), (0.667)), 'ecg': ((0.0143), (0.6)), 'eeg': ((47.2617), (0.635)), 'fam': ((1.1407), (0.289)), 'ecg:eeg': ((-0.2969), (0.698)), 'ecg:fam': ((-0.0051), (0.452)), 'eeg:fam': ((-21.662), (0.577)), 'ecg:eeg:fam': ((0.083), (0.71))} 0.19762781789799205 True 0.2
raw LOGIT right FC lower beta {'1': ((-1.0706), (0.742)), 'ecg': ((0.0094), (0.679)), 'eeg': ((-0.2663), (0.998)), 'fam': ((1.1809), (0.239)), 'ecg:eeg': ((0.0182), (0.976)), 'ecg:fam': ((-0.0058), (0.334)), 'eeg:fam': ((-10.4532), (0.672)), 'ecg:eeg:fam': ((0.0591), (0.712))} 0.22335561281356062 True 0.3
raw LOGIT left FC alpha {'1': ((-5.166), (0.156)), 'ecg': ((0.033), (0.165)), 'eeg': ((48.4976), (0.183)), 'fam': ((2.1469), (0.032)), 'ecg:eeg': ((-0.3087), (0.214)), 'ecg:fam': ((-0.0114), (0.054)), 'eeg:fam': ((-15.9726), (0.095)), 'ecg:eeg:fam': ((0.1064), (0.11))} 5.773202086686377e-08 True 0.4
raw LOGIT left PO lower beta {'1': ((-0.1513), (0.948)), 'ecg': ((0.0015), (0.936)), '
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/mishra-2022/dens.py'; s=open(p).read()
s=s.replace('''                                  bounds=[(0, None)] * len(zz)) for s in (0.05, 0.5, 1.5)), key=lambda r: r.fun)''','''                                  bounds=[(0, None)] * len(zz), options={"ftol": 1e-13, "gtol": 1e-8})
                for s in (0.05, 0.5, 1.5)), key=lambda r: r.fun)''')
s=s.replace('"converged": bool(best.success) and not separated','"converged": bool(np.linalg.eigvalsh(hess).min() > 0) and not separated')
s=s.replace('''"groups": [m.shape[0] and len(np.unique(np.asarray(gr))) for m, gr in zip(zz, groups)]}''','''"groups": [len(np.unique(np.asarray(gr))) for gr in groups]}''')
open(p,'w').write(s)
E
cat > entries/mishra-2022/requirements.in <<'E'
matplotlib
mne
mne-icalabel
numpy
onnxruntime
pandas
python-picard
scipy
threadpoolctl
E
cat > $TMPDIR/build.py <<'E'
import nbformat as nbf, sys
C=[]
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip('\n')); c.metadata['tags']=list(tags) if tags else []
    if not tags: del c.metadata['tags']
    C.append(c)
md(r'''
# Testing Mishra, Srinivasan & Tiwary (2022) on OpenNeuro ds003751

**Paper.** Mishra S, Srinivasan N, Tiwary US (2022). Cardiac-Brain Dynamics Depend on Context Familiarity and Their
Interaction Predicts Experience of Emotional Arousal. *Brain Sciences* 12(6), 702.
[doi:10.3390/brainsci12060702](https://doi.org/10.3390/brainsci12060702). The claims file was written from the version of
record in PubMed Central (PMC9220998).

**Dataset.** [OPENNEURO:ds003751](https://openneuro.org/datasets/ds003751/versions/1.0.6), snapshot 1.0.6
(doi:10.18112/openneuro.ds003751.v1.0.6), read by its pinned addresses. The paper cites 1.0.3. The run was asked to use 1.0.6,
the newest snapshot, and it is also the better one to test: 1.0.3 has no EEG for two of the 40 participants (sub-mit081 and
sub-mit108), and every other recording, events file and ratings file is identical in the two (shown below). The checksum
(`id`) of every file read is printed below.

**What decides this attempt.** The `.fdt` files that hold the EEG and ECG samples are incomplete for 29 of the 40
participants, in every snapshot. Six participants have no ratings. Of 264 emotional trials with a click, 85 still have both
a click segment and ratings. The claims about EEG and ECG power rest on 235 observations.

**Rule for blocking, fixed before any EEG power was modelled.** A claim that rests on the paper's 235 EEG and ECG observations
is blocked (`data_missing`) when the trials that are left would detect the paper's own effect less than half of the time.
All the paper's analyses are still run on what is left, and shown. They do not decide an outcome.

| Claim | Status |
|---|---|
| trials-with-clicks | tested |
| stimulus-variance-zero | blocked, data missing |
| ecg-main-effect-right-po-alpha | blocked, data missing |
| fig4a-left-pf-gamma-interaction | blocked, data missing |
| fig4b-right-fc-lower-beta-interaction | blocked, data missing |
| fig4c-right-po-alpha-interaction | blocked, data missing |
| fig4d-left-po-lower-beta-interaction | blocked, data missing |
| fig4-coupling-stronger-with-familiarity | blocked, data missing |
| arousal-right-pf-gamma-three-way | blocked, data missing |
| fig5-arousal-pattern-by-familiarity | blocked, data missing |
| fig6-arousal-right-fc-lower-beta-by-familiarity | blocked, data missing |
| arousal-left-fc-alpha | blocked, data missing |
| arousal-left-po-lower-beta | blocked, data missing |
| arousal-left-po-no-familiarity-interaction | blocked, data missing |
| arousal-po-no-three-way | blocked, data missing |

O1 to O6 below are the open details named in the header of the claims file.
''')
code(r'''
import time
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import stats

import dens

warnings.filterwarnings("ignore")
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 300)
started = time.time()
files = dens.list_files()
people = dens.load_all(files)
trials = dens.trial_table(people)
emotional = trials[trials.emotional]
print(f"{dens.DATASET} snapshot {dens.SNAPSHOT}: {len(files)} files, {len(people)} participants, loaded in {time.time() - started:.0f} s")
''')
md("## Data check")
code(r'''
rows = []
for p in people:
    h, t = p["header"], emotional[emotional.subject == p["subject"]]
    rows.append({"subject": p["subject"], "channels": h["nbchan"], "hz": h["srate"], "header_s": h["pnts"] / h["srate"],
                 "in_file_s": round(p["samples_held"] / h["srate"], 1), "held": round(p["samples_held"] / h["pnts"], 3),
                 "ratings": p["beh"] is not None, "emotional_videos": len(t), "with_click": (t.n_clicks > 0).sum(),
                 "click_in_file": (t.n_held > 0).sum(), "and_rated": ((t.n_held > 0) & t.rated).sum()})
people_table = pd.DataFrame(rows)
print(people_table.to_string(index=False))
print("\nTotals:", people_table[["emotional_videos", "with_click", "click_in_file", "and_rated"]].sum().to_dict())
print("Channel labels:", people[0]["header"]["labels"][:3], "...", people[0]["header"]["labels"][126:])
print("Ratings ranges, emotional videos (valence, arousal, dominance 1 to 9; liking, familiarity, relevance 1 to 5):")
print(emotional[["valence", "arousal", "dominance", "liking", "familiarity", "relevance"]].agg(["count", "min", "median", "max"]).to_string())
print("Distinct familiarity values:", sorted(emotional.familiarity.dropna().unique()))
print("High arousal (> 5) among rated emotional trials with a click:", (emotional[emotional.rated & (emotional.n_clicks > 0)].arousal > 5).value_counts().to_dict())
''', 'sanity')
code(r'''
info = pd.read_csv(files["participants.tsv"]["url"], sep="\t")
mine = info.drop_duplicates().set_index("participant_id").loc[[p["subject"] for p in people]]
print("participants.tsv for the 40 with data: age", round(mine.age.mean(), 1), "+/-", round(mine.age.std(), 1), "; sex", mine.sex.value_counts().to_dict(),
      "\nPaper, Methods 2.1: 40 analysed, three females, mean age 23.3 +/- 1.4.")

# Recordings deposited twice would share a checksum, or their event times.
ids = [files[dens.paths(p["subject"])["fdt"]]["id"] for p in people]
lat = {p["subject"]: tuple(p["header"]["latency"].round(2)[:20]) for p in people}
print("\nDistinct .fdt checksums:", len(set(ids)), "; distinct event sequences:", len(set(lat.values())), "of", len(people))

# The 10-10 names of Methods 2.7 on the HydroCel net: angle between each electrode in the header and the standard position.
import mne
std = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]
net = people[0]["header"]["xyz"][:128]
net = np.c_[-net[:, 1], net[:, 0], net[:, 2]]                       # EEGLAB axes (nose +X) to right, front, up
unit = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)
centre = np.mean([std[k] for k in ("T7", "T8", "Fpz", "Oz")], axis=0) * [0, 1, 1]
out = []
for name, e in dens.ELECTRODES_1010.items():
    angle = np.degrees(np.arccos(np.clip(unit(net) @ unit(std[name] - centre), -1, 1)))
    out.append(f"{name}=E{e} {angle[e - 1]:.0f} deg, rank {1 + (angle < angle[e - 1]).sum()}")
print("\nElectrode used for each 10-10 name, its angle from the standard position, and its rank among the 128 electrodes:\n ", "\n  ".join(out))
''', 'sanity')
code(r'''
# Do the events, the ratings and the signals share a clock?
offsets = [np.array(t.clicks_beh) - (t.clicks - t.onset) / dens.FS for t in trials.itertuples()
           if t.rated and t.n_clicks and len(t.clicks_beh) == t.n_clicks]
offsets = np.abs(np.concatenate(offsets))
print(f"Click time in the ratings file against the events file (samples / 250), {len(offsets)} clicks: median |difference| "
      f"{np.median(offsets) * 1000:.0f} ms, 99th percentile {np.percentile(offsets, 99) * 1000:.0f} ms, largest {offsets.max():.2f} s")
print("Largest difference between onset in events.tsv and the latency in the .set header (samples):",
      f"{max(np.abs(p['events'].onset.to_numpy() - p['header']['latency']).max() for p in people):.1e}")
with ThreadPoolExecutor(8) as pool:
    at_time = pd.DataFrame(pool.map(dens.screen_response, people))
    shifted = pd.DataFrame(pool.map(lambda p: dens.screen_response(p, 1.5), people))
clock = at_time.merge(shifted[["subject", "ratio"]], on="subject", suffixes=("", "_shifted_1.5s"))
print("\nEvoked response over occipital electrodes to the rating screens (RMS after / before the screen):")
print(clock.round(2).to_string(index=False))
ok = clock.dropna()
print(f"\n{len(ok)} recordings: median ratio {ok.ratio.median():.2f} at the labelled times and {ok['ratio_shifted_1.5s'].median():.2f} with the labels "
      f"shifted 1.5 s; larger at the labelled time in {(ok.ratio > ok['ratio_shifted_1.5s']).sum()}; Wilcoxon p = {stats.wilcoxon(ok.ratio, ok['ratio_shifted_1.5s']).pvalue:.1e}")
print("Used below, but not shown to respond (ratio no larger than when shifted):",
      ok[(ok.ratio <= ok["ratio_shifted_1.5s"]) & ok.subject.isin(people_table[people_table.and_rated > 0].subject)].subject.tolist())
''', 'sanity')
md(r'''
Click times agree between the ratings files and the events files once the `onset` column is read as samples at 250 Hz. The
occipital response to the rating screens shows that the signals share that clock over the recordings as a group; recordings
listed on the last line do not show it on their own. The short `.fdt` files hold the start of the recording in the right
channel order (next cell), so the segments they do hold can be used.
''')
md("### Problems in the data")
code(r'''
# The .fdt files hold 4-byte values, 132 channels per sample: size should be channels x samples x 4.
import dens
files = dens.list_files()
def held(s):
    h = dens.read_header(files, s)
    f = files[dens.paths(s)["fdt"]]
    last = dens.read_samples(f["url"], f["size"] // 528 - 250, f["size"] // 528)
    return s, h["pnts"], f["size"], h["nbchan"] * h["pnts"] * 4, abs(last[:, dens.CZ]).max()
with ThreadPoolExecutor(8) as pool:
    sizes = pd.DataFrame(pool.map(held, dens.participants(files)), columns=["subject", "samples_in_header", "bytes", "bytes_needed", "cz_at_end"])
sizes["held"] = (sizes.bytes / sizes.bytes_needed).round(4)
print(sizes.to_string(index=False))
print("\nComplete:", (sizes.held == 1).sum(), "; incomplete:", (sizes.held < 1).sum(), "; under 3%:", (sizes.held < 0.03).sum(),
      "; bytes held overall:", round(sizes.bytes.sum() / sizes.bytes_needed.sum(), 3))
print("The reference channel (Cz) is 0 to the last sample of every file, so the channels are in order:", bool((sizes.cz_at_end == 0).all()))
''', 'finding-truncated-signals')
code(r'''
# Which snapshots have this, and what the version the paper cites lacks.
snapshots = {v: dens.list_files(v) for v in ("1.0.0", "1.0.1", "1.0.2", "1.0.3", "1.0.4", "1.0.5", "1.0.6")}
for v, f in snapshots.items():
    fdt = {k: x for k, x in f.items() if k.endswith(".fdt")}
    lacking = sorted(k.split("/")[0] for k in snapshots["1.0.6"] if k.endswith(".fdt") and k not in f)
    other = sorted(k for k in snapshots["1.0.6"] if k.startswith("sub-") and k in f and f[k]["id"] != snapshots["1.0.6"][k]["id"])
    print(v, "recordings:", len(fdt), "; no EEG for:", lacking, "; participants' files that differ from 1.0.6:", other)
''', 'finding-versions')
code(r'''
have = {p.split("/")[0] for p in files if "/beh/" in p}
no_ratings = [s for s in dens.participants(files) if s not in have]
print("Participants without a ratings file:", no_ratings)
print("Their emotional trials with a click:", int((emotional[emotional.subject.isin(no_ratings)].n_clicks > 0).sum()))
''', 'finding-no-ratings')
code(r'''
readme = dens._open(files["README"]["url"]).decode()
print(readme[readme.index("The stimuli directory"):].strip())
print("\nTop-level names in the snapshot:", sorted({p.split("/")[0] for p in files if not p.startswith("sub-")}))
print("Any file named like code, stimuli, xlsx, reject or sheet, in any snapshot:",
      [k for f in snapshots.values() for k in f if any(w in k.lower() for w in ("code/", "stimul", "xlsx", "reject", "sheet"))])
''', 'finding-described-files-missing')
code(r'''
ev = people[3]["events"]
print(people[3]["subject"], "sidecar SamplingFrequency", people[3]["sidecar"]["SamplingFrequency"], "RecordingDuration", people[3]["sidecar"]["RecordingDuration"], "s")
print(ev[ev.trial_type.isin(["base", "bend", "stm", "clic"])].head(5).to_string(index=False))
gap = [(e.onset[e.trial_type == "bend"].iloc[0] - e.onset[e.trial_type == "base"].iloc[0]) for e in (p["events"] for p in people)
       if (e.trial_type == "bend").any() and (e.trial_type == "base").any()]
print(f"Baseline start to end in the onset column: median {np.median(gap):.0f}; the paper's baseline is 80 s, and 80 s x 250 Hz = 20000 samples")
print("Events sidecar describing the columns:", [k for k in files if k.endswith("events.json")])
''', 'finding-onset-in-samples')
code(r'''
folders = set(dens.participants(files))
print("participants.tsv rows:", len(info), "; distinct ids:", info.participant_id.nunique(), "; listed twice:", info.participant_id[info.participant_id.duplicated()].tolist())
print("Listed without a folder:", sorted(set(info.participant_id) - folders))
print("Sex codes in the file:", sorted(info.sex.unique()), "; codes described in participants.json: m, f")
print("Emotional videos in the events file per participant other than nine:", {k: int(v) for k, v in emotional.groupby("subject").size().items() if v != 9})
beh_rows = {p["subject"]: len(p["beh"]) for p in people if p["beh"] is not None}
print("Rows in the ratings file other than 11 (nine emotional and two neutral videos):", {k: v for k, v in beh_rows.items() if v != 11})
bad = trials[trials.rated & (trials.n_clicks != trials.clicks_beh.map(len))]
print("Trials whose click counts differ between the two files:")
print(bad[["subject", "stimulus", "n_clicks", "clicks_beh"]].to_string(index=False))
unrated = trials[~trials.rated & ~trials.subject.isin(no_ratings)]
print("Videos in the events file with no row in the ratings file:", list(zip(unrated.subject, unrated.stimulus)))
''', 'finding-tables')
md(r'''
## trials-with-clicks

> Participants made at least one emotional click in 235 trials, which gives 235 observations for 40 subjects.

The readings are (a) all emotional trials with a click, and (b) the trials left after artefact rejection and the ECG deletions.
Reading (b) cannot be counted: most signals are missing, and neither the rejection sheet nor the three deleted ECG
recordings are identified. What can be shown is the range that the deletion of any three participants' recordings (O3, reading a)
or any three trials (O3, reading b) would give, with nothing else rejected.
''')
code(r'''
clicked = emotional[emotional.n_clicks > 0]
per = clicked.groupby("subject").size()
print(f"(a) all emotional trials with a click: {len(clicked)} trials, {len(per)} participants (paper: 235 and 40; accepted 211.5 to 258.5 and 36 to 44)")
print("    trials per participant:", per.sort_values().tolist())
s = per.sort_values().to_numpy()
print(f"(b) bounds. Three participants left out: {len(clicked) - s[-3:].sum()} to {len(clicked) - s[:3].sum()} trials, {len(per) - 3} participants")
print(f"    three trials left out: {len(clicked) - 3} trials, 40 participants")
print(f"    further trials that artefact rejection could remove before the count falls below 211.5: "
      f"{int(np.floor(len(clicked) - s[-3:].sum() - 211.5))} to {int(np.floor(len(clicked) - s[:3].sum() - 211.5))}")
print("Variants, not readings of the claim:")
v103 = {k.split("/")[0] for k in snapshots["1.0.3"] if k.endswith(".fdt")}
r = clicked[clicked.rated]
print(f"    trials with ratings: {len(r)} trials, {r.subject.nunique()} participants")
print(f"    clicks taken from the ratings files: {int(emotional[emotional.rated].clicks_beh.map(len).gt(0).sum())} trials")
w = clicked[clicked.subject.isin(v103)]
print(f"    participants with an EEG file in 1.0.3, the version the paper cites: {len(w)} trials, {w.subject.nunique()} participants")
''', 'claim:trials-with-clicks')
md(r'''
**Result: partially reproduced.** All 40 participants clicked in at least one emotional trial, as the paper says. The events
files hold 264 such trials, 12% more than 235 and just above the accepted 258.5. Under reading (b), leaving out any three participants' ECG would give 237 to 255
trials and 37 participants, inside both tolerances, so the paper's number is compatible with the data. That
reading cannot be counted, since it also needs the artefact rejection of signals that are not in the dataset.
''')
md(r'''
## What the remaining signals can test

The chance that the trials left would give p < 0.05, if the true effect were the size the paper reports. The paper's
statistic (z, or the square root of F) is scaled by the square root of the ratio of observations. The observations here are
counted before cleaning. For the two claims of absence the effect is the three-way interaction the paper finds in the
right prefrontal region.
''')
code(r'''
n_left = int(((emotional.n_held > 0) & emotional.rated).sum())
n_people = emotional[(emotional.n_held > 0) & emotional.rated].subject.nunique()
paper = {"ecg-main-effect-right-po-alpha": 4.91 ** .5, "fig4a-left-pf-gamma-interaction": 3.58 ** .5,
         "fig4b-right-fc-lower-beta-interaction": 3.82 ** .5, "fig4c-right-po-alpha-interaction": 5.98 ** .5,
         "fig4d-left-po-lower-beta-interaction": 4.77 ** .5, "arousal-right-pf-gamma-three-way": 3.078,
         "fig6-arousal-right-fc-lower-beta-by-familiarity": 2.033, "arousal-left-fc-alpha": 2.10, "arousal-left-po-lower-beta": 2.072,
         "absence claims (effect as in arousal-right-pf-gamma-three-way)": 3.078}
crit = stats.norm.isf(0.025)
power = lambda z, n: stats.norm.sf(crit - z * np.sqrt(n / 235)) + stats.norm.cdf(-crit - z * np.sqrt(n / 235))
print(f"Observations with a click segment in the file and ratings: {n_left} of 235, from {n_people} of 40 participants\n")
print(pd.DataFrame([{"claim": k, "paper z": round(z, 2), "power at 235": round(power(z, 235), 2), "power here": round(power(z, n_left), 2)}
                    for k, z in paper.items()]).to_string(index=False))
''', 'power')
md(r'''
The power is below one half for every one of them, so each claim on EEG and ECG power is blocked under the rule in the header.
stimulus-variance-zero, fig4-coupling-stronger-with-familiarity and fig5-arousal-pattern-by-familiarity have no test of their
own; they rest on the same models and are blocked with them. (The first has its own check below.)

## Preprocessing of what is left

The steps are those of Methods 2.5, with stated stand-ins where the paper gives no rule (`dens.py`): electrodes above
500 microvolts peak to peak in more than 20% of 1 s windows stand for the manual rejection, an ICLabel eye probability above
0.8 marks a blink component, and the automatic channel rejection is EEGLAB's default (kurtosis, 5 SD).
''')
code(r'''
t0 = time.time()
work = dens.jobs(people, trials)
cleaned = dens.preprocess_all(work)
print(f"{len(cleaned)} participants in {(time.time() - t0) / 60:.1f} min")
qc = pd.DataFrame([c["info"] for c in cleaned])
qc["ecg_sd_min"] = [c["ecg_sd"].min().round(1) for c in cleaned]
qc["ecg_sd_max"] = [c["ecg_sd"].max().round(1) for c in cleaned]
qc["flat_ecg_segments"] = [(c["ecg_sd"] < dens.ECG_FLAT_UV).sum() for c in cleaned]
print(qc.drop(columns=["seconds", "peak_gb"]).to_string(index=False))
print("Clicks in, kept:", qc.clicks_in.sum(), qc.clicks_kept.sum(), "; 1 s windows removed:", qc.windows_removed.sum(), "of", qc.windows.sum())
''', 'preprocessing')
code(r'''
observed = {(e, c): dens.observations(cleaned, trials, e, c) for e in dens.EEG_READINGS for c in dens.ECG_READINGS}
main = observed[dens.MAIN]
print("Observations, participants per ECG reading:", {c: (len(observed[(dens.MAIN[0], c)]), observed[(dens.MAIN[0], c)].subject.nunique()) for c in dens.ECG_READINGS})
print("High and low arousal:", main.high.value_counts().to_dict(), "; familiarity rounded:", main.familiarity.round().value_counts().sort_index().to_dict())
print("ECG midF power (squared units of the file): min, median, max", main.ecg.quantile([0, .5, 1]).round(1).tolist())
print("EEG power (microvolts squared), median over observations:")
print(pd.DataFrame({r: {b: main[(r, b)].median() for b in dens.BANDS} for r in dens.REGIONS}).round(4).to_string())
print("Observations per participant:", main.groupby("subject").size().to_dict())

def sweep(kind, region, band, term, judge, terms=None, readings=None):
    """The term under every reading of O2 to O4 (16) and O1 (3): the first table is the main reading of O2 to O4."""
    rows = []
    for key in (readings or observed):
        for scale in dens.SCALES:
            fit = getattr(dens, kind)(observed[key], region, band, scale, **({} if terms is None else {"terms": terms}))
            c = fit["coef"][term]
            rows.append({"main": key == dens.MAIN, "scale": scale, "n": fit["n"], "b": c["b"], "se": c["se"], "stat": c.get("F", c.get("z")),
                         "df": c.get("ddf", np.nan), "p": c["p"], "meets": judge(c, fit), "ok": fit.get("converged", True)})
    return pd.DataFrame(rows)

def show(t, title):
    print(title)
    print(t[t.main].drop(columns="main").to_string(index=False, float_format=lambda v: f"{v:.4g}"))
    for s, g in t.groupby("scale", sort=False):
        print(f"   all {len(g)} readings, {s}: b {g.b.min():.3g} to {g.b.max():.3g}, p {g.p.min():.3f} to {g.p.max():.3f}, "
              f"meeting the criterion for reproduced {int(g.meets.sum())}, fits not converged {int((~g.ok).sum())}")
''', 'observations')
md(r'''
"All readings" below are the 16 combinations of O2 (power per electrode then mean, or mean signal then power), O4 (automatic
rejection or the manual stand-in alone; removed electrodes left out or interpolated) and O3 (flat ECG segments left out, or the
one participant with flat segments left out). Each is run on the three scales of O1.

## stimulus-variance-zero

> In a crossed design with random effects of subject and stimulus, the stimulus factor has zero variance.
''')
FIG4='''FIG4 = {"fig4a": ("left PF", "gamma"), "fig4b": ("right FC", "lower beta"), "fig4c": ("right PO", "alpha"), "fig4d": ("left PO", "lower beta")}'''
code(FIG4+r'''
rows = []
for region in dens.REGIONS:
    for band in dens.BANDS:
        fit = dens.linear(main, region, band, "power standardized", stimulus=True)
        rows.append({"region": region, "band": band, "figure 4": (region, band) in FIG4.values(), "subject SD": fit["sd"][0], "stimulus SD": fit["sd"][1],
                     "residual SD": fit["residual_sd"], "singular": fit["theta"][1] < 1e-4})
crossed = pd.DataFrame(rows)
print(crossed.round(3).to_string(index=False))
print(f"\nStimulus variance zero in {crossed[crossed['figure 4']].singular.sum()} of 4 models of Figure 4 and {crossed.singular.sum()} of 30 models; "
      f"{main.stimulus.nunique()} stimuli, {len(main)} observations")

# How often would this design give a zero estimate when the stimulus does matter? Simulated with a stimulus SD of 0.3 residual SD.
def zero_rate(seed, sims=60):
    rng = np.random.default_rng(seed)
    d, _ = dens.scaled(main, "right PO", "alpha", "power standardized")
    x = dens.design(d, ["ecg", "fam", "ecg:fam"])
    s, k = pd.factorize(d.subject)[0], pd.factorize(d.stimulus)[0]
    zero = 0
    for _ in range(sims):
        y = rng.normal(size=s.max() + 1)[s] + 0.3 * rng.normal(size=k.max() + 1)[k] + rng.normal(size=len(d))
        zero += dens.lmm(y, x, ["1", "ecg", "fam", "ecg:fam"], [d.subject, d.stimulus])["theta"][1] < 1e-4
    return zero / sims
seed = zlib.crc32(b"mishra-2022/stimulus-variance-zero")
with ProcessPoolExecutor(4) as pool:
    print("Share of simulated data sets with a zero estimate although the stimulus SD is 0.3 of the residual SD, seeds +0, +1000, ... +4000:",
          np.round(list(pool.map(zero_rate, [seed + 1000 * i for i in range(5)])), 2).tolist())
''', 'claim:stimulus-variance-zero')
R={}
R['stim']='@@stim'
md('@@stim')
md(r'''
## ecg-main-effect-right-po-alpha

> ECG power in the midF range is negatively related to alpha-band EEG power in the right parietooccipital region
> (F(1, 220.69) = 4.91, beta = -0.73, p = 0.028).
''')
code(r'''
judge = lambda c, fit: c["b"] < 0 and c["p"] < 0.05 and abs(c["b"] + 0.73) <= 0.073
for name, terms in (("(a) with familiarity and the interaction", ("ecg", "fam", "ecg:fam")), ("(b) with familiarity", ("ecg", "fam")), ("(c) ECG alone", ("ecg",))):
    show(sweep("linear", "right PO", "alpha", "ecg", judge, terms), name)
''', 'claim:ecg-main-effect-right-po-alpha')
md('@@ecg')
for cid,key,txt,exp,tol,sign in [
 ('fig4a-left-pf-gamma-interaction','fig4a','The interaction between familiarity and midF ECG power predicts gamma power in the left prefrontal region (F(1, 162.41) = 3.58, beta = 0.083, p = 0.043); at high familiarity gamma power rises with ECG power.',0.083,0.0083,1),
 ('fig4b-right-fc-lower-beta-interaction','fig4b','The interaction predicts lower beta power in the right frontocentral region (F(1, 231.07) = 3.82, beta = -0.079, p = 0.045); at high familiarity EEG power falls as ECG power rises.',-0.079,0.0079,-1),
 ('fig4d-left-po-lower-beta-interaction','fig4d','The interaction predicts lower beta power in the left parietooccipital region (F(1, 231.42) = 4.77, beta = -0.11, p = 0.03).',-0.11,0.011,0),
 ('fig4c-right-po-alpha-interaction','fig4c','The interaction predicts alpha power in the right parietooccipital region (F(1, 224.08) = 5.98, beta = -0.22, p = 0.015).',-0.22,0.022,0)]:
    md(f'## {cid}\n\n> {txt}')
    extra=f' and {"" if sign>0 else "-"}dens.slope(fit, "5") > 0' if sign else ''
    code(f'''
judge = lambda c, fit: c["b"] * {1 if exp>0 else -1} > 0 and c["p"] < 0.05 and abs(c["b"] - ({exp})) <= {tol}{extra}
show(sweep("linear", *FIG4["{key}"], "ecg:fam", judge), "ECG by familiarity, Kenward-Roger F test")
for scale in dens.SCALES:
    fit = dens.linear(main, *FIG4["{key}"], scale)
    print(f"   {{scale}}: ECG slope at familiarity 1 {{dens.slope(fit, '1'):.4g}}, at 5 {{dens.slope(fit, '5'):.4g}}")
''','claim:'+cid)
    md('@@'+key)
md(r'''
## fig4-coupling-stronger-with-familiarity

> The relationship between ECG and EEG power is stronger when familiarity is high, across the four region and band pairs.
''')
code(r'''
for low, high in (("1", "5"), ("-1 SD", "+1 SD")):
    print(f"Familiarity {low} against {high}, main reading:")
    for name, pair in FIG4.items():
        fit = dens.linear(main, *pair, "power standardized")
        a, b = dens.slope(fit, low), dens.slope(fit, high)
        print(f"   {name}: slope {a:.3f} at low and {b:.3f} at high; larger in size at high: {abs(b) > abs(a)}")
    counts = []
    for obs in observed.values():
        fits = [dens.linear(obs, *pair, "power standardized") for pair in FIG4.values()]
        counts.append(sum(abs(dens.slope(f, high)) > abs(dens.slope(f, low)) for f in fits))
    print("   pairs that hold, in each of the 16 readings:", counts)
''', 'claim:fig4-coupling-stronger-with-familiarity')
md('@@coupling')
md(r'''
## arousal-right-pf-gamma-three-way

> The three-way interaction of midF ECG power, right prefrontal gamma power and familiarity predicts high arousal
> (beta = 0.557, SE = 0.181, z = 3.078, p = 0.002).
''')
code(r'''
judge = lambda c, fit: c["b"] > 0 and c["p"] < 0.05 and abs(c["b"] - 0.557) <= 0.355
show(sweep("logistic", "right PF", "gamma", "ecg:eeg:fam", judge), "ECG x EEG x familiarity, Wald test")
''', 'claim:arousal-right-pf-gamma-three-way')
md('@@threeway')
md(r'''
## fig5-arousal-pattern-by-familiarity

> At low familiarity, high arousal is more probable when ECG power is low and right prefrontal gamma power high, or the reverse.
> At high familiarity, high arousal is generally favoured. At medium familiarity there is less cardiac-brain interaction.

The six parts are those of the criterion, on the fitted probabilities with the participant intercept at zero.
''')
code(r'''
def pattern(fit, fam, levels):
    d, b = fit["data"], {k: v["b"] for k, v in fit["coef"].items()}
    ends = lambda v: (v.mean() - v.std(), v.mean() + v.std()) if levels == "1 SD" else (v.min(), v.max())
    ecg, eeg = ends(d.ecg), ends(d.eeg)
    P = np.empty((3, 2, 2))                                        # familiarity, ECG, EEG
    for i, m in enumerate(fam):
        for j, c in enumerate(ecg):
            for k, e in enumerate(eeg):
                row = dens.design({"ecg": np.array([c]), "eeg": np.array([e]), "fam": np.array([fit["marks"][m]])}, list(fit["coef"])[1:])
                P[i, j, k] = 1 / (1 + np.exp(-(row @ list(b.values()))[0]))
    rise = P[:, :, 1] - P[:, :, 0]
    cross = np.abs(rise[:, 1] - rise[:, 0])
    return P, [rise[0, 0] > 0 and rise[0, 1] < 0, rise[2, 1] > 0, P[2, 0, 0] > 0.5 and -rise[2, 0] < rise[2, 1], P[2].mean() > 0.5,
               abs(P[2, 1, 1] - P[2, 0, 1]) < abs(P[2, 1, 0] - P[2, 0, 0]), cross[1] < cross[0] and cross[1] < cross[2]]
summary = []
for fam in (("1", "3", "5"), ("-1 SD", "mean", "+1 SD")):
    for levels in ("1 SD", "range"):
        P, parts = pattern(dens.logistic(main, "right PF", "gamma", "power standardized"), fam, levels)
        print(f"Familiarity {fam}, powers at {levels}: parts 1 to 6 {[bool(p) for p in parts]}")
        for f, block in zip(fam, P):
            print(f"   familiarity {f}: P(high arousal) at low ECG {block[0].round(2)} and high ECG {block[1].round(2)} (low, high EEG)")
        for obs in observed.values():
            summary.append([bool(p) for p in pattern(dens.logistic(obs, "right PF", "gamma", "power standardized"), fam, levels)[1]])
summary = np.array(summary)
print(f"Over the 64 combinations: each part holds in {summary.sum(0).tolist()}; all six in {summary.all(1).sum()}; part 1 and another in {(summary[:, 0] & (summary[:, 1:].any(1))).sum()}")
''', 'claim:fig5-arousal-pattern-by-familiarity')
md('@@fig5')
md(r'''
## fig6-arousal-right-fc-lower-beta-by-familiarity

> The interaction of right frontocentral lower beta power and familiarity predicts arousal (beta = 0.38, SE = 0.187, z = 2.033,
> p = 0.042); higher EEG power goes with lower arousal at low familiarity and with higher arousal at high familiarity.
''')
code(r'''
judge = lambda c, fit: (c["b"] > 0 and c["p"] < 0.05 and abs(c["b"] - 0.38) <= 0.3665
                        and dens.slope(fit, "1", "eeg") < 0 < dens.slope(fit, "5", "eeg"))
for name, terms in (("(a) full model", None), ("(b) EEG, familiarity and their interaction", ("eeg", "fam", "eeg:fam"))):
    show(sweep("logistic", "right FC", "lower beta", "eeg:fam", judge, terms), name)
    fit = dens.logistic(main, "right FC", "lower beta", "power standardized", **({} if terms is None else {"terms": terms}))
    print(f"   EEG slope (log odds per SD) at familiarity 1 {dens.slope(fit, '1', 'eeg'):.3f}, at 5 {dens.slope(fit, '5', 'eeg'):.3f}")
''', 'claim:fig6-arousal-right-fc-lower-beta-by-familiarity')
md('@@fig6')
for cid,reg,band,b,tol,txt,k in [('arousal-left-fc-alpha','left FC','alpha',0.407,0.3795,'Alpha power in the left frontocentral region is a significant positive predictor of high arousal (beta = 0.407, SE = 0.19, z = 2.10, p = 0.036).','lfc'),
  ('arousal-left-po-lower-beta','left PO','lower beta',0.626,0.592,'Lower beta power in the left parietooccipital region is a significant positive predictor of high arousal (beta = 0.626, SE = 0.302, z = 2.072, p = 0.038).','lpo')]:
    md(f'## {cid}\n\n> {txt}')
    code(f'''
judge = lambda c, fit: c["b"] > 0 and c["p"] < 0.05 and abs(c["b"] - {b}) <= {tol}
for name, terms in (("(a) full model", None), ("(b) with ECG and familiarity, no interactions", ("ecg", "eeg", "fam")), ("(c) EEG alone", ("eeg",))):
    show(sweep("logistic", "{reg}", "{band}", "eeg", judge, terms), name)
''','claim:'+cid)
    md('@@'+k)
md(r'''
## arousal-left-po-no-familiarity-interaction

> In the left parietooccipital region there is no significant interaction with familiarity in predicting emotional arousal.
''')
code(r'''
for band in ["lower beta"] + [b for b in dens.BANDS if b != "lower beta"]:
    print(f"left PO {band}" + ("" if band == "lower beta" else " (variant)"))
    for scale in dens.SCALES:
        c = dens.logistic(main, "left PO", band, scale)["coef"]
        print(f"   {scale}: EEG by familiarity b {c['eeg:fam']['b']:.3g}, p {c['eeg:fam']['p']:.3f}; three-way b {c['ecg:eeg:fam']['b']:.3g}, p {c['ecg:eeg:fam']['p']:.3f}")
ps = [[dens.logistic(o, "left PO", "lower beta", "power standardized")["coef"][t]["p"] for t in ("eeg:fam", "ecg:eeg:fam")] for o in observed.values()]
print("Lower beta, all 16 readings, power standardized: smallest p of the two terms", np.min(ps, axis=0).round(3).tolist())
''', 'claim:arousal-left-po-no-familiarity-interaction')
md('@@nofam')
md(r'''
## arousal-po-no-three-way

> The interaction of EEG power with familiarity and ECG power in predicting arousal is not present in the parietooccipital regions.
''')
code(r'''
rows = []
for region in ("left PO", "right PO"):
    for band in dens.BANDS:
        c = dens.logistic(main, region, band, "power standardized")["coef"]["ecg:eeg:fam"]
        ps = [dens.logistic(o, region, band, "power standardized")["coef"]["ecg:eeg:fam"]["p"] for o in observed.values()]
        rows.append({"region": region, "band": band, "b": c["b"], "se": c["se"], "z": c["z"], "p": c["p"], "p min, 16 readings": min(ps), "p max": max(ps)})
three = pd.DataFrame(rows)
print(three.round(3).to_string(index=False))
print("Tests with p < 0.05, main reading:", int((three.p < 0.05).sum()), "of 10; bands with p < 0.05 under any reading:", int((three["p min, 16 readings"] < 0.05).sum()))
print(f"Notebook time so far: {(time.time() - started) / 60:.1f} min")
''', 'claim:arousal-po-no-three-way')
md('@@no3')
md('@@summary')
code(r'''
# Checksums (OpenNeuro file ids) of the files read from snapshot 1.0.6.
for name in ["README", "participants.tsv"] + [q for p in people for q in dens.paths(p["subject"]).values() if q in files]:
    print(files[name]["id"], name)
''', 'file-ids')
import json,os
T=json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
for c in C:
    if c.source.startswith('@@'): c.source=T.get(c.source[2:],'**Result: to be written.**').strip()
for i,c in enumerate(C): c.id=f'c{i:02d}'
nb=nbf.v4.new_notebook(cells=C,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
nbf.write(nb,sys.argv[1])
E
$TMPDIR/v/bin/python $TMPDIR/build.py entries/mishra-2022/reproduce_mishra_2022.ipynb $TMPDIR/text.json
# dev run: as a plain script with cached preprocessing
cat > $TMPDIR/dev.py <<'E'
import sys,pickle,nbformat,time; T=sys.argv[1]; sys.path.insert(0,'entries/mishra-2022'); sys.dont_write_bytecode=True
if __name__=='__main__':
    import dens; dens.preprocess_all=lambda w: pickle.load(open(T+'/pre.pkl','rb'))
    nb=nbformat.read('entries/mishra-2022/reproduce_mishra_2022.ipynb',4)
    for c in nb.cells:
        if c.cell_type!='code': continue
        t=time.time(); print('\n=====',c.metadata.get('tags')); exec(compile(c.source,'nb','exec'),globals()); print('[%.0f s]'%(time.time()-t),flush=True)
E
$TMPDIR/v/bin/python $TMPDIR/dev.py $TMPDIR > $TMPDIR/dev.log 2>&1; date -u; grep -n "^\[\|Error" $TMPDIR/dev.log | head -50; head -c 28000 $TMPDIR/dev.log
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/dev.log | grep -v "MD5E\|SHA" | head -c 29000
```

```
Wed Dec 30 08:12:15 UTC 2026
4:[6 s]
92:TypeError: unsupported operand type(s) for -: 'float' and 'str'

===== None
ds003751 snapshot 1.0.6: 203 files, 40 participants, loaded in 6 s
[6 s]

===== ['sanity']
        subject  channels    hz  header_s  in_file_s  held  ratings  emotional_videos  with_click  click_in_file  and_rated
     sub-mit003       132 250.0  2696.360     2696.4 1.000     True                 9           6              6          6
     sub-mit004       132 250.0  1722.108     1722.1 1.000     True                 9           6              6          6
     sub-mit007       132 250.0  1735.216      565.5 0.326     True                 8           6              2          2
     sub-mit014       132 250.0  1659.004      563.9 0.340     True                 7           7              1          1
     sub-mit017       132 250.0  1622.352      565.1 0.348     True                 9           5              2          2
     sub-mit022       132 250.0  1651.084      563.6 0.341     True                 9           9              1          1
     sub-mit023       132 250.0  1619.444      729.7 0.451     True                 9           7              2          2
     sub-mit024       132 250.0  1741.596      732.2 0.420     True                 8           3              0          0
     sub-mit032       132 250.0  1538.740      728.7 0.474     True                 9           7              2          2
     sub-mit035       132 250.0  1832.188      728.3 0.398     True                 9           9              2          2
[... 75 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent**

The harness's own `t` collided with the notebook's variable. Renaming it and rerunning.

**Agent calls Bash**

```bash
sed -i "s/t=time.time(); print/_t0_=time.time(); print/; s/time.time()-t)/time.time()-_t0_)/" $TMPDIR/dev.py; $TMPDIR/v/bin/python $TMPDIR/dev.py $TMPDIR > $TMPDIR/dev.log 2>&1; date -u; grep -n "^\[\|Error" $TMPDIR/dev.log | head -50; sed -n '64,400p' $TMPDIR/dev.log | grep -v "MD5E" | head -c 29500
```

**Agent calls Bash**

```bash
sed -n '64,1000p' $TMPDIR/dev.log | grep -v "MD5E" | tail -c +29501 | head -c 29000
```

```
Wed Dec 30 08:13:22 UTC 2026
4:[5 s]
59:[0 s]
84:[0 s]
135:[40 s]
182:[3 s]
192:[2 s]
197:[0 s]
204:[0 s]
216:[0 s]
228:[0 s]
240:[0 s]
256:[0 s]
286:[0 s]
300:[0 s]
375:    raise LinAlgError("Matrix is not positive definite")
376:numpy.linalg.LinAlgError: Matrix is not positive definite
400:numpy.linalg.LinAlgError: Matrix is not positive definite

Distinct .fdt checksums: 40 ; distinct event sequences: 40 of 40
[... 335 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -i 's/bounds=\[(0, None)\] \* len(zz), options/bounds=[(0, 100)] * len(zz), options/' entries/mishra-2022/dens.py
sed -i 's/incomplete for 29 of the 40/incomplete for 31 of the 40/' $TMPDIR/build.py; $TMPDIR/v/bin/python $TMPDIR/build.py entries/mishra-2022/reproduce_mishra_2022.ipynb $TMPDIR/text.json
sed -i "s/if c.cell_type!='code': continue/if c.cell_type!='code' or 'screen_response' in c.source: continue/" $TMPDIR/dev.py
$TMPDIR/v/bin/python $TMPDIR/dev.py $TMPDIR > $TMPDIR/dev.log 2>&1; date -u; grep -n "^\[\|Error" $TMPDIR/dev.log | tail -18; L=$(grep -n "^Stimulus variance zero" $TMPDIR/dev.log | cut -d: -f1); tail -n +$L $TMPDIR/dev.log | grep -v "MD5E" | head -c 28000
```

```
Wed Dec 30 08:14:45 UTC 2026
205:[0 s]
235:[0 s]
249:[0 s]
286:[18 s]
313:[2 s]
327:[1 s]
341:[1 s]
355:[1 s]
369:[1 s]
384:[3 s]
395:[3 s]
415:[5 s]
436:[4 s]
463:[4 s]
490:[5 s]
514:[3 s]
530:[8 s]
729:[0 s]
Stimulus variance zero in 1 of 4 models of Figure 4 and 11 of 30 models; 17 stimuli, 84 observations
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p='entries/mishra-2022/dens.py'; s=open(p).read()
s=s.replace('''    theta = np.where(best.x < 1e-4, 0, best.x)
''','''    theta = np.where(best.x < 1e-4, 0, best.x)
    for i in range(len(theta)):         # the criterion is flat near 0, where the search can stop short: take 0 if it is as good
        trial = np.where(np.arange(len(theta)) == i, 0, theta)
        if parts(trial)[0] <= parts(theta)[0] + 1e-5:
            theta = trial
''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/build.py'; s=open(p).read()
s=s.replace("counts.append(sum(abs","counts.append(sum(bool(abs").replace("abs(dens.slope(f, low)) for f in fits))","abs(dens.slope(f, low))) for f in fits))")
s=s.replace("sorted(emotional.familiarity.dropna().unique())","sorted(emotional.familiarity.dropna().unique().tolist())")
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/build.py entries/mishra-2022/reproduce_mishra_2022.ipynb $TMPDIR/text.json
cat > $TMPDIR/entry_yaml.py <<'E'
open('entries/mishra-2022/entry.yaml','w').write('''schema_version: 1
name: mishra-2022
type: reproduction
title: Cardiac and brain power, familiarity and arousal during emotional films (Mishra et al. 2022)
description: Tests the findings of Mishra, Srinivasan and Tiwary (2022) on OpenNeuro ds003751 (DENS),
  EEG and ECG of 40 participants watching emotional film clips. It counts the trials with an emotional
  click, shows that 31 of the 40 signal files are incomplete, and runs the paper's preprocessing and
  mixed models on the trials that are left, which are too few to test the claims on EEG and ECG power.
license: Apache-2.0
notebooks:
- path: reproduce_mishra_2022.ipynb
  title: Testing Mishra et al. (2022) on OpenNeuro ds003751
  runtime_minutes: 20
helpers:
- dens.py
related:
- id: openneuro:ds003751/1.0.6
  relation: uses_data
- id: doi:10.3390/brainsci12060702
  relation: reproduces
''')
E
python $TMPDIR/entry_yaml.py
(python tools/entry.py lock entries/mishra-2022 > $TMPDIR/lock.log 2>&1 &)
$TMPDIR/v/bin/python $TMPDIR/dev.py $TMPDIR > $TMPDIR/dev.log 2>&1; grep -n "Error\|^Stimulus var\|^Share\|pairs that\|lower beta      True\|p < 0.05, main" $TMPDIR/dev.log; tail -3 $TMPDIR/lock.log; wc -l entries/mishra-2022/requirements.lock.txt; grep -i "^mne\|^numpy\|^scipy\|^python-picard\|^onnx" entries/mishra-2022/requirements.lock.txt; $TMPDIR/v/bin/python -c "import mne,numpy,scipy,onnxruntime as o,mne_icalabel as m;print(mne.__version__,numpy.__version__,scipy.__version__,o.__version__,m.__version__)" 2>/dev/null
grep -n "blocked" -B3 -A25 schemas/attempt.schema.json | sed -n 1,150p; date -u
```

```
270:right FC lower beta      True       1.195        0.035        0.195     False
275: left PO lower beta      True       1.310        0.012        0.111     False
284:Stimulus variance zero in 1 of 4 models of Figure 4 and 11 of 30 models; 17 stimuli, 84 observations
285:Share of simulated data sets with a zero estimate although the stimulus SD is 0.3 of the residual SD, seeds +0, +1000, ... +4000: [0.27, 0.38, 0.28, 0.23, 0.2]
377:   pairs that hold, in each of the 16 readings: [0, 0, 1, 0, 0, 0, 1, 0, 1, 2, 1, 1, 1, 1, 1, 1]
383:   pairs that hold, in each of the 16 readings: [0, 0, 1, 0, 0, 0, 1, 0, 1, 2, 1, 1, 1, 2, 1, 1]
528:Tests with p < 0.05, main reading: 1 of 10; bands with p < 0.05 under any reading: 1
wrote mishra-2022/requirements.lock.txt (Python 3.13, with hashes)
1171 entries/mishra-2022/requirements.lock.txt
mne==1.13.2 \
mne-icalabel==0.10.0 \
numpy==2.6.0 \
onnxruntime==1.32.0 \
python-picard==0.8.3 \
scipy==1.18.1 \
1.13.2 2.6.0 1.18.1 1.32.0 0.10.0
86-      }
87-    },
88-    "missing_datasets": {
89:      "description": "Datasets the paper's claims rest on that this attempt could not use; claims that need one are blocked with dataset_missing.",
[... 147 more lines not kept]
```

**Agent**

The locked environment has the same package versions as my development one. I'm writing the conclusions, README and attempt record now, then doing the one real run.

**Agent calls Bash**

```bash
cat > $TMPDIR/texts.py <<'E'
import json,os
T=os.environ['TMPDIR']
why="Blocked under the rule in the header: 84 of the paper's 235 observations are left after cleaning."
t={
'stim':f"**Result: blocked, data missing.** {why} In them the stimulus variance is zero in 1 of the 4 models of Figure 4 and in 11 of 30\nmodels, and small in the other three of Figure 4 (stimulus SD 0.012 to 0.153, residual SD 0.111 to 0.852). A zero here would say little: with a true stimulus SD of 0.3\nresidual SDs, this design still gives a zero estimate in 20% to 38% of simulated data sets.",
'ecg':f"**Result: blocked, data missing.** {why} The paper's effect would be found 27% of the time. In what is left the ECG\ncoefficient is not significant under any reading (smallest p 0.196), and it is positive in the main reading (0.073 with power standardized, reading b), where\nthe paper's is negative.",
'fig4a':f"**Result: blocked, data missing.** {why} The paper's effect would be found 21% of the time. In what is left the\ninteraction is positive, as in the paper, in the main reading (0.139 with power standardized, p = 0.192), and not significant under any reading.",
'fig4b':f"**Result: blocked, data missing.** {why} The paper's effect would be found 22% of the time. In what is left the\ninteraction is negative, as in the paper, under every reading (-0.026 with power standardized, p = 0.388 in the main one), and never significant. The ECG slope at\nfamiliarity 5 is positive in the main reading, where the paper's is negative.",
'fig4d':f"**Result: blocked, data missing.** {why} The paper's effect would be found 26% of the time. In what is left the\ninteraction is negative, as in the paper, in the main reading (-0.011 with power standardized, p = 0.525), and not significant under any reading.",
'fig4c':f"**Result: blocked, data missing.** {why} The paper's effect would be found 31% of the time. In what is left the\ninteraction is negative, as in the paper, under every reading (-0.094 with power standardized, p = 0.192 in the main one), and never significant.",
'coupling':f"**Result: blocked, data missing.** It rests on the four interactions above, which are blocked. In what is left, no pair in the main\nreading has a larger ECG slope at high than at low familiarity, and at most two of four do under any reading. None of these interactions is\nsignificant here, so the slopes are uncertain.",
'threeway':f"**Result: blocked, data missing.** {why} The paper's effect would be found 46% of the time, and only 22 of the 84\nobservations are of low arousal, for a model with eight coefficients. In what is left the coefficient is positive, as in the paper, under every reading (0.17 with power standardized,\nSE 0.46, p = 0.71 in the main one), and never significant.",
'fig5':"**Result: blocked, data missing.** It describes the fit of the model above, which is blocked. In what is left part 1 (the crossing at low\nfamiliarity) holds with another part in 45 of 64 combinations of readings, part 3 in none, and all six parts in none. The interaction behind the pattern is not significant here.",
'fig6':f"**Result: blocked, data missing.** {why} The paper's effect would be found 23% of the time. In what is left the\ninteraction is not significant under any reading (main reading p = 0.81 in the full model and 0.75 in the smaller one, power standardized).",
'lfc':f"**Result: blocked, data missing.** {why} The paper's effect would be found 24% of the time. In what is left the\ncoefficient is positive, as in the paper, under every reading, and never significant (smallest p 0.163).",
'lpo':f"**Result: blocked, data missing.** {why} The paper's effect would be found 24% of the time. In what is left the\ncoefficient is negative without interactions in the model (-0.17 and -0.24, p = 0.46 and 0.31), where the paper's is positive, and it is not significant under any reading.",
'nofam':f"**Result: blocked, data missing.** {why} An effect as large as the paper's prefrontal one would be missed more often than\nfound, so finding none would not support the claim. In what is left neither term is significant for lower beta (p = 0.334 and 0.641, power standardized). Of\nthe other bands, shown as variants, gamma has an EEG by familiarity term with p = 0.033.",
'no3':f"**Result: blocked, data missing.** {why} An effect as large as the paper's prefrontal one would be missed more often than\nfound. In what is left one of the ten tests is significant, theta in right PO (b = -0.85, p = 0.042), which by the claim's criterion alone would count against the\nclaim. With ten uncorrected tests on about a third of the observations, one such result is weak evidence, and it does not decide the outcome.",
'summary':"""## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

| Claim | Outcome |
|---|---|
| trials-with-clicks | partially reproduced (264 trials and 40 participants, against 235 and 40) |
| the other 14 claims, on EEG and ECG power | blocked: data missing |

**Why 14 claims are blocked.** The dataset holds half of the signal bytes its headers describe. A click segment and ratings are both
present for 85 trials of 24 participants, 84 after a flat ECG is left out, where the paper has 235 of 40. By the paper's own effect sizes these would give a
significant result 21% to 46% of the time. The paper's models were run on them all the same. No effect the paper reports is
significant there under any reading. The four interactions of Figure 4 and the three-way interaction have the paper's signs in the main
reading, the ECG main effect and the left parietooccipital effect on arousal do not. None of this is evidence for or against the paper.

**How the analysis differs from the paper's.** The snapshot is 1.0.6, not the cited 1.0.3. The manual rejection sheet is not in the dataset, so
an amplitude rule stands for it. The paper does not give its rule for blink components or its automatic channel rejection; ICLabel at 0.8 and EEGLAB's
default are assumed. The mixed models are written in Python (`dens.py`), not run in lme4.

**What was found about the dataset.**

- 31 of 40 `.fdt` files are shorter than their headers say, seven of them holding under 3% of the recording. This is so in every snapshot.
- Six participants have no ratings file.
- Snapshots 1.0.0 to 1.0.3, including the one the paper cites, have no EEG for sub-mit081 and sub-mit108; 1.0.4 added them.
- The README describes stimuli, code and a feedback sheet that are not in any snapshot. Nor is the rejection sheet the paper says is online.
- `onset` in the events files is in samples, not seconds, and no sidecar says so.
- `participants.tsv` lists 14 people without data and one twice; five events files lack one or two emotional videos; the ratings
  of two videos are missing for sub-mit072.
"""}
json.dump(t,open(T+'/text.json','w'))
p=T+'/build.py'; s=open(p).read()
a=s.index("md('@@summary')"); b=s.index("import json,os\nT=json")
blk=s[a:b]
if "## Files read" not in s:
    s=s[:a]+'md("## Files read")\n'+blk.replace("md('@@summary')\n",'')+"md('@@summary')\n"+s[b:]
    open(p,'w').write(s)
open('entries/mishra-2022/README.md','w').write('''# Mishra, Srinivasan & Tiwary (2022) on OpenNeuro ds003751

Tests the findings of [Mishra et al. (2022)](https://doi.org/10.3390/brainsci12060702) on
[OPENNEURO:ds003751](https://openneuro.org/datasets/ds003751/versions/1.0.6) (DENS), snapshot 1.0.6: EEG and ECG
of 40 participants who watched emotional film clips, clicked when they felt an emotion, and rated each clip.

| Claim | Outcome |
|---|---|
| 235 trials with an emotional click, 40 participants | Partially reproduced: 264 trials, 40 participants |
| The stimulus adds no variance to the linear models | Blocked: data missing |
| ECG power and right parietooccipital alpha power | Blocked: data missing |
| ECG power by familiarity on EEG power (Figure 4, four region and band pairs, and their summary) | Blocked: data missing |
| Predictors of high arousal (Figures 5 and 6, left frontocentral alpha, left parietooccipital lower beta) | Blocked: data missing |
| No interaction with familiarity in parietooccipital regions (two claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

**Why most claims are blocked.** 31 of the 40 signal files (`.fdt`) hold less than their headers describe, in every
snapshot, and six participants have no ratings. A click segment and ratings are both present for 85 trials of 24
participants; the paper has 235 of 40. With the paper's own effect sizes, those trials would give a significant result
21% to 46% of the time. The rule that blocks a claim below 50% was fixed before any EEG power was modelled. The
paper's preprocessing and models are run on what is left, and shown without deciding an outcome.

**Checks made.** Click times agree between the events and ratings files (median difference 9 ms). The short files hold the
start of each recording with the channels in order. The occipital response to the rating screens shows that events and
signals share a clock for the recordings as a group. No recording is deposited twice. Age and sex match the paper.

- `reproduce_mishra_2022.ipynb`: the analysis, about 20 minutes, most of it the two rounds of ICA.
- `dens.py`: listing and streaming the files, the trial table, the preprocessing, the band powers, and linear (REML,
  Kenward-Roger) and logistic (Laplace, Wald) mixed models. Its docstring says where each parameter comes from.

The attempt record is [`attempts/mishra-2022-01.yaml`](../../attempts/mishra-2022-01.yaml).
''')
E
python $TMPDIR/texts.py
$TMPDIR/v/bin/python $TMPDIR/build.py entries/mishra-2022/reproduce_mishra_2022.ipynb $TMPDIR/text.json
cat > $TMPDIR/att.py <<'E'
import textwrap,os
NB='reproduce_mishra_2022.ipynb'
def fold(s,ind):
    return textwrap.fill(' '.join(s.split()),width=96,initial_indent='',subsequent_indent=' '*ind,break_long_words=False,break_on_hyphens=False)
o=['''schema_version: 3
id: mishra-2022-01
datasets:
- archive: openneuro
  id: ds003751
  version: 1.0.6
  doi: 10.18112/openneuro.ds003751.v1.0.6
  relation: primary
paper: doi:10.3390/brainsci12060702
date: 2026-12-30
entry: mishra-2022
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
    url: https://github.com/encorescience/encore-registry/actions/runs/52703324693
outcomes:''']
def out(c,oc,notes,devs=(),measured=None):
    o.append(f'- claim: {c}\n  outcome: {oc}')
    if oc=='blocked': o.append('  blocked_by: data_missing')
    o.append(f'  notebook: {NB}\n  output: claim:{c}')
    if measured: o.append('  measured:\n'+'\n'.join(f'  - {m}' for m in measured))
    o.append('  notes: '+fold(notes,4))
    if devs: o.append('  deviations:\n'+'\n'.join('  - '+fold(d,4) for d in devs))
out('trials-with-clicks','partially_reproduced','''Under reading (a), all emotional trials with a click, the events files hold 264 trials from 40
participants (3 to 9 per participant). The participants match; the trials are 12% above 235 and just over the accepted 258.5. Reading (b),
trials left after artefact rejection and the ECG deletions, cannot be counted, as 31 of 40 signal files are incomplete and neither the rejection
sheet nor the three deleted ECG recordings are given. Its bounds are shown. Leaving out any three participants' ECG gives 237 to 255 trials
and 37 participants, inside both tolerances, with room for artefact rejection to remove 25 to 43 more; leaving out three trials gives 261. So 235 is
compatible with the data, but the paper also counts all 40 participants, which the first option does not. Trials with ratings are 226 from 34 participants;
participants with an EEG file in snapshot 1.0.3, which the paper cites, give 254 trials from 38.''',
['Snapshot 1.0.6 is used, not the 1.0.3 the paper cites. The events and ratings files are identical in the two.',
 'A click counts for a video when it falls between that video\'s start and the next video\'s start in the events file. The paper does not say how clicks were assigned; the ratings files list the same clicks, apart from one of sub-mit108.',
 'Reading (b) is bounded, not counted.'],[264,40])
R='''Blocked under a rule fixed before any EEG power was modelled. A claim that rests on the paper's 235 observations is blocked when the trials left would
detect the paper's own effect less than half of the time. A click segment and ratings are both present for 85 trials of 24 participants (84 once flat ECG segments are left
out), as 31 of 40 .fdt files are incomplete and six participants have no ratings. '''
S='''Blocked under the rule given for ecg-main-effect-right-po-alpha, with 84 of 235 observations left. '''
D=['The paper\'s analysis was run on the 84 observations left, for information only, with the stand-ins listed in the methods_unavailable findings and in dens.py; it does not decide the outcome.']
out('stimulus-variance-zero','blocked',S+'''The claim has no test of its own in the paper, and rests on the same models. In what is left the stimulus variance is zero in
1 of the 4 models of Figure 4 and in 11 of 30 models, and small in the other three of Figure 4 (stimulus SD 0.012 to 0.153 against residual SD 0.111 to 0.852). With a true stimulus SD of 0.3 residual
SDs this design gives a zero estimate in 27% of simulated data sets under the claim's seed (20% to 38% over the five seeds), so an estimate of zero would say little.''',D)
out('ecg-main-effect-right-po-alpha','blocked',R+'''The power for the paper's effect (F = 4.91) is 0.27. In what is left the ECG coefficient is not significant under any reading (smallest p 0.196). In the main
reading with power standardized it is 0.441 with the interaction, 0.073 with familiarity only and 0.088 alone, positive where the paper's is negative.''',D)
out('fig4a-left-pf-gamma-interaction','blocked',S+'''The power for the paper's effect is 0.21. In what is left the interaction is 0.139 with power standardized (F = 1.74, p = 0.192), the paper's
sign, and p is 0.192 to 0.964 over all readings.''',D)
out('fig4b-right-fc-lower-beta-interaction','blocked',S+'''The power for the paper's effect is 0.22. In what is left the interaction is -0.026 with power standardized (F = 0.76, p = 0.388), the paper's sign
under every reading, with p 0.388 to 0.463. The ECG slope at familiarity 5 is 0.107, where the paper's is negative.''',D)
out('fig4d-left-po-lower-beta-interaction','blocked',S+'''The power for the paper's effect is 0.26. In what is left the interaction is -0.011 with power standardized (F = 0.41, p = 0.525), the paper's sign, and p is
0.502 to 1.000 over all readings.''',D)
out('fig4c-right-po-alpha-interaction','blocked',S+'''The power for the paper's effect is 0.31. In what is left the interaction is -0.094 with power standardized (F = 1.74, p = 0.192), the paper's sign under every
reading, with p 0.192 to 0.253.''',D)
out('fig4-coupling-stronger-with-familiarity','blocked','''Depends on four blocked claims. In the 84 observations left, no pair in the main reading has a larger ECG slope at high than at low familiarity, and at most two of
the four do under any reading. None of the interactions is significant there.''',D)
out('arousal-right-pf-gamma-three-way','blocked',S+'''The power for the paper's effect (z = 3.078) is 0.46, and only 22 of the 84 observations are of low arousal, for a model with eight coefficients. In what is left the coefficient is
0.17 with power standardized (SE 0.46, p = 0.710), the paper's sign under every reading, with p 0.314 to 0.710.''',D)
out('fig5-arousal-pattern-by-familiarity','blocked','''Depends on a blocked claim. In the 84 observations left, part 1 of the criterion holds together with another part in 45 of 64 combinations of readings, part 3 in none, and all six
parts in none.''',D)
out('fig6-arousal-right-fc-lower-beta-by-familiarity','blocked',S+'''The power for the paper's effect is 0.23. In what is left the EEG by familiarity coefficient, with power standardized, is -0.059 (p = 0.808) in the full model and 0.064 (p = 0.748)
in the smaller one, and it is not significant under any reading.''',D)
out('arousal-left-fc-alpha','blocked',S+'''The power for the paper's effect is 0.24. In what is left the coefficient, with power standardized, is 0.33 in the full model, 0.26 without interactions and 0.22 alone (p = 0.745, 0.428 and
0.492), the paper's sign under every reading and never significant.''',D)
out('arousal-left-po-lower-beta','blocked',S+'''The power for the paper's effect is 0.24. In what is left the coefficient, with power standardized, is 1.12 in the full model (p = 0.458), -0.17 without interactions (p = 0.455) and -0.24 alone
(p = 0.314). The last two have the opposite sign to the paper's. None is significant under any reading.''',D)
out('arousal-left-po-no-familiarity-interaction','blocked',S+'''A claim of absence. An effect as large as the paper's prefrontal one (z = 3.078) would be found 46% of the time, so finding none would not support the claim. In what is left neither the EEG by
familiarity term (p = 0.334) nor the three-way term (p = 0.641) is significant for lower beta, with power standardized. Of the other bands, shown as variants, gamma has an EEG by familiarity term with p = 0.033.''',D)
out('arousal-po-no-three-way','blocked',S+'''A claim of absence, with the same power as arousal-left-po-no-familiarity-interaction. In what is left one of the ten tests is significant, theta in right PO (b = -0.85, p = 0.042; 0.041 to 0.117 over
the readings). By the criterion alone that would count against the claim. With ten uncorrected tests on about a third of the observations it is weak evidence, and the outcome is not based on it.''',D)
o.append('findings:')
def fnd(kind,st,sev=None,cell=None,about=None,vers=None,fixed=None):
    o.append(f'- kind: {kind}')
    if about: o.append(f'  about: {about}')
    o.append('  statement: '+fold(st,4))
    if sev: o.append(f'  severity: {sev}')
    if cell: o.append(f'  notebook: {NB}\n  output: {cell}')
    if vers: o.append('  versions:\n'+'\n'.join(f"  - '{v}'" for v in vers))
    if fixed: o.append(f"  fixed_in: '{fixed}'")
ALL=['1.0.0','1.0.1','1.0.2','1.0.3','1.0.4','1.0.5','1.0.6']
fnd('data_missing','''31 of the 40 signal files (.fdt) hold fewer samples than their .set headers and sidecars describe. Seven hold under 3% of the recording (sub-mit054, 067, 072, 111, 113, 114, 116), and overall
half of the bytes are there. The files stop part of the way through; what they hold is the start of the recording, with the channels in order. Of 264 emotional trials with a click, 114 have a whole click segment in the
files. The files have the same checksums in every snapshot that has them, so the full recordings have to be uploaded again.''','major','finding-truncated-signals',None,ALL)
fnd('data_missing','''Six participants (sub-mit074, 079, 080, 104, 106 and 107) have no ratings file, so the arousal and familiarity ratings of their 36 emotional trials with a click are not available.''','major','finding-no-ratings')
fnd('data_missing','''Snapshots 1.0.0 to 1.0.3 have no EEG recording for sub-mit081 and sub-mit108. The paper cites 1.0.3. Snapshot 1.0.4 added the two (that of sub-mit081 is incomplete).''','major','finding-versions',None,ALL[:4],'1.0.4')
fnd('data_missing','''The README describes a stimuli directory, a feedback sheet (participant_details.xlsx) and a code directory with the preprocessing script, and the paper says its manual rejection sheet is in the dataset (Methods
2.5.1, reference 47). None of them is in any snapshot, so the paper's preprocessing cannot be repeated as it was done.''','major','finding-described-files-missing',None,ALL)
fnd('metadata_error','''The onset column of the events files is in samples at 250 Hz, not in seconds as BIDS requires, and no events sidecar says so. The baseline lasts 19998 units for 80 s, and click times match the ratings files only when
onsets are divided by 250.''','minor','finding-onset-in-samples')
fnd('metadata_error','''The tables do not match the recordings in small ways. participants.tsv has 55 rows for 40 participants with data, with 14 people who have no folder and sub-mit081 twice, and codes sex as M and F where its description says m and f.
Five events files have seven or eight emotional videos in place of nine. The ratings of two videos are missing for sub-mit072, and one click of sub-mit108 is in the ratings file only.''','minor','finding-tables')
fnd('other','''The dataset holds 264 emotional trials with a click from the 40 participants, where the paper reports 235 observations from 40 subjects. The paper does not say which trials were left out.''','minor','claim:trials-with-clicks','data')
fnd('methods_unavailable','''Questions for the authors on the observations. Which 235 trials were analysed, and were trials left out in preprocessing? Which three ECG recordings were deleted, and were they whole participants or single segments? If participants, how do
40 subjects remain? (Methods 2.5.2 and 2.8.)''')
fnd('methods_unavailable','''Questions for the authors on the EEG cleaning (Methods 2.5.1). Which electrodes and samples were removed by hand? How was a first-pass component called an eye blink? Which method and threshold did the automatic channel rejection use, and were removed
channels interpolated? For the exploratory run this attempt assumed 500 microvolts peak to peak in more than 20% of 1 s windows, an ICLabel eye probability above 0.8, and EEGLAB's default (kurtosis, 5 standard deviations), and ran removed electrodes left out and
interpolated.''')
fnd('methods_unavailable','''Questions for the authors on the models (Methods 2.7 and 2.8, Results). Were power and familiarity standardized? Methods 2.8 say coefficients are unstandardized, while the legends of Figures 4 to 6 show standardized power. What are the units of power? Was power
averaged over the electrodes of a region, or taken from their mean signal? Which fixed effects are in the models behind the ECG main effect, the left frontocentral alpha result and the left parietooccipital lower beta result?''')
fnd('paper_inconsistency','''F(1, 162.41) = 3.58 and F(1, 231.07) = 3.82 (Results 3.2) correspond to p of about 0.060 and 0.052, not the printed 0.043 and 0.045. None of the odds printed in Results 3.3 equals the exponential of its coefficient, and two are below 1 with a positive
coefficient. Methods 2.8 name REML for the logistic models, which lme4 does not offer for them. These are noted in the header of the claims file.''')
open('attempts/mishra-2022-01.yaml','w').write('\n'.join(o)+'\n')
E
python $TMPDIR/att.py; python tools/entry.py check entries/mishra-2022; date -u
```

```
0 error(s)
Wed Dec 30 08:17:38 UTC 2026
```

**Agent**

The check passes. Next is the one real end-to-end run from a clean environment. It needs about 15 minutes, because the notebook must recompute the ICA itself.

**Agent calls Bash**

```bash
grep -n "participants.tsv for the 40" -A1 $TMPDIR/dev.log; time python tools/entry.py all entries/mishra-2022 2>&1 | tail -15; date -u; ls -la executed/mishra-2022
```

```
62:participants.tsv for the 40 with data: age 23.3 +/- 1.4 ; sex {'M': 37, 'F': 3} 
63-Paper, Methods 2.1: 40 analysed, three females, mean age 23.3 +/- 1.4.
Installed kernelspec registry-mishra-2022 in executed/mishra-2022/.venv/share/jupyter/kernels/registry-mishra-2022
0 error(s)
pass  reproduce_mishra_2022.ipynb  (1033 s)

real	17m27.254s
user	57m17.093s
sys	4m9.798s
Wed Dec 30 08:35:11 UTC 2026
total 160
drwxr-xr-x 3 runner runner   4096 Dec 30 08:35 .
drwxr-xr-x 3 runner runner   4096 Dec 30 08:17 ..
-rw-r--r-- 1 runner runner    317 Dec 30 08:35 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 30 08:17 .venv
-rw-r--r-- 1 runner runner 141058 Dec 30 08:35 reproduce_mishra_2022.ipynb
-rw-r--r-- 1 runner runner    171 Dec 30 08:35 result.json
```

**Agent**

The clean run passed in 17 minutes. I'm diffing its outputs against the development outputs that the conclusions were written from.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import nbformat,difflib,re,sys,os
nb=nbformat.read('executed/mishra-2022/reproduce_mishra_2022.ipynb',4)
A=[];err=[]
for c in nb.cells:
    if c.cell_type!='code': continue
    A.append('===== '+str(c.metadata.get('tags')))
    for o in c.outputs:
        if o.output_type=='stream' and o.name=='stdout': A+=o.text.splitlines()
        else: err.append((c.metadata.get('tags'),str(o)[:300]))
B=[l for l in open(os.environ['TMPDIR']+'/dev.log').read().splitlines()]
norm=lambda L:[re.sub(r'np\.\w+\((.*?)\)',r'\1',re.sub(r'\s+',' ',l)).strip() for l in L if l.strip() and not re.match(r'^\[\d+ s\]',l)]
for l in difflib.unified_diff(norm(B),norm(A),lineterm='',n=0): print(l[:230])
print('non-stdout:',err[:8])
E
$TMPDIR/v/bin/python $TMPDIR/cmp.py | grep -v "^@@" | head -120
```

```
--- 
+++ 
-ds003751 snapshot 1.0.6: 203 files, 40 participants, loaded in 7 s
+ds003751 snapshot 1.0.6: 203 files, 40 participants, loaded in 6 s
+===== ['sanity']
+Click time in the ratings file against the events file (samples / 250), 630 clicks: median |difference| 9 ms, 99th percentile 17 ms, largest 2.04 s
+Largest difference between onset in events.tsv and the latency in the .set header (samples): 5.0e-07
+Evoked response over occipital electrodes to the rating screens (RMS after / before the screen):
+subject screens ratio ratio_shifted_1.5s
+sub-mit003 24 1.98 1.06
+sub-mit004 24 1.81 0.82
+sub-mit007 18 1.20 1.18
+sub-mit014 12 1.33 0.99
+sub-mit017 12 1.46 1.19
+sub-mit022 12 1.48 1.28
+sub-mit023 24 1.87 1.21
+sub-mit024 24 1.12 1.28
+sub-mit032 24 2.31 1.09
+sub-mit035 18 1.30 1.06
+sub-mit039 24 1.40 0.89
[... 36 more lines not kept]
```

**Agent**

All numbers match the ones the conclusions were written from. Last steps: the handover package, a final check, and a wording and stray-file sweep.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/mishra-2022; python tools/entry.py check entries/mishra-2022; grep -nE "—|\brather\b|\*\*" attempts/mishra-2022-01.yaml entries/mishra-2022/{README.md,dens.py,entry.yaml} | grep -v "\*\* 2\|\*\*(\|\*\*{\|{\*\*\|\*\*Why\|\*\*Checks\| \*\*" ; grep -c "—\|rather" entries/mishra-2022/reproduce_mishra_2022.ipynb; ls -R executed/mishra-2022/handover | head; git status --short | head; git diff --stat; date -u
```

```
wrote executed/mishra-2022/handover
0 error(s)
0
executed/mishra-2022/handover:
dens.py
mishra-2022.yaml
reproduce_mishra_2022.ipynb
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
Wed Dec 30 08:36:03 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
import re,os
T=os.environ['TMPDIR']
for p in (T+'/build.py',T+'/texts.py'):
    s=open(p).read(); s=re.sub(r'\*\*(?!Result)([A-Z][^*\n]{2,60}\.)\*\*',r'\1',s)
    if p.endswith('build.py') and 'late = [' not in s:
        s=s.replace('''unrated = trials[~trials.rated''','''late = [(t.subject, t.stimulus, np.round((t.clicks - t.onset) / dens.FS, 2).tolist(), np.round(t.clicks_beh, 2).tolist()) for t in trials.itertuples()
        if t.rated and t.n_clicks and len(t.clicks_beh) == t.n_clicks and np.abs((t.clicks - t.onset) / dens.FS - t.clicks_beh).max() > 0.1]
print("Trials with a click more than 0.1 s apart in the two files (seconds, events then ratings):", late)
unrated = trials[~trials.rated''')
    open(p,'w').write(s)
p=T+'/att.py'; s=open(p).read()
s=s.replace("and one click of sub-mit108 is in the ratings file only.","one click of sub-mit108 is in the ratings file only, and one trial of sub-mit072 has a click 2.04 s apart in the two files.")
s=s.replace("'major','finding-no-ratings')","'major','finding-no-ratings',None,ALL)")
open(p,'w').write(s)
E
python $TMPDIR/texts.py; $TMPDIR/v/bin/python $TMPDIR/build.py entries/mishra-2022/reproduce_mishra_2022.ipynb $TMPDIR/text.json; python $TMPDIR/att.py
grep -n '\*\*' entries/mishra-2022/README.md; grep -o '\*\*[A-Z][a-z]* ' entries/mishra-2022/reproduce_mishra_2022.ipynb | sort | uniq -c; grep -o '\*\*Result[^*]*\*\*' entries/mishra-2022/reproduce_mishra_2022.ipynb | sort | uniq -c
python tools/entry.py check entries/mishra-2022 && python tools/entry.py all entries/mishra-2022 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/cmp.py | grep -v "^@@\|sub-mit.* [0-9]* [0-9.]* [0-9.]*$" | head -40; python tools/entry.py handover entries/mishra-2022; date -u; git status --short | grep mishra; find entries/mishra-2022 -name __pycache__
```

```
14 **Result: blocked, data missing.**
      1 **Result: partially reproduced.**
0 error(s)
Installed kernelspec registry-mishra-2022 in executed/mishra-2022/.venv/share/jupyter/kernels/registry-mishra-2022
0 error(s)
pass  reproduce_mishra_2022.ipynb  (1002 s)
--- 
+++ 
-ds003751 snapshot 1.0.6: 203 files, 40 participants, loaded in 7 s
+ds003751 snapshot 1.0.6: 203 files, 40 participants, loaded in 5 s
+===== ['sanity']
+Click time in the ratings file against the events file (samples / 250), 630 clicks: median |difference| 9 ms, 99th percentile 17 ms, largest 2.04 s
+Largest difference between onset in events.tsv and the latency in the .set header (samples): 5.0e-07
+Evoked response over occipital electrodes to the rating screens (RMS after / before the screen):
+subject screens ratio ratio_shifted_1.5s
+sub-mit054 0 NaN NaN
+sub-mit067 0 NaN NaN
+sub-mit072 0 NaN NaN
+sub-mit082 1 NaN NaN
+sub-mit111 0 NaN NaN
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/one trial of sub-mit072 has a click 2.04 s apart in the two files/the five clicks of one trial of sub-mit072 are 2.04 s later in the ratings file/" $TMPDIR/att.py; python $TMPDIR/att.py; rm -r entries/mishra-2022/__pycache__; grep -c "2.04 s" attempts/mishra-2022-01.yaml; grep -A8 "tables do not match" attempts/mishra-2022-01.yaml; python tools/entry.py all entries/mishra-2022 | tail -3; date -u
```

```
1
  statement: The tables do not match the recordings in small ways. participants.tsv has 55 rows for 40
    participants with data, with 14 people who have no folder and sub-mit081 twice, and codes
    sex as M and F where its description says m and f. Five events files have seven or eight
    emotional videos in place of nine. The ratings of two videos are missing for sub-mit072, one
    click of sub-mit108 is in the ratings file only, and the five clicks of one trial of
    sub-mit072 are 2.04 s later in the ratings file.
  severity: minor
  notebook: reproduce_mishra_2022.ipynb
  output: finding-tables
0 error(s)
pass  reproduce_mishra_2022.ipynb  (1002 s, reused)
reused the executed copies of 2026-12-30 08:53 UTC: nothing the run reads has changed since (hash 97a2a2dab0c4). Nothing was executed and no environment was built; --fresh runs it again.
Wed Dec 30 08:54:04 UTC 2026
```

**Agent**

The entry is written, locked, checked and run from a clean environment, and the handover package is built. One claim was tested; the other 14 are blocked because most of the EEG and ECG samples they need are missing from the dataset. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `trials-with-clicks` | Partially reproduced: 40 participants (paper 40), 264 trials (paper 235, accepted up to 258.5) |
| `stimulus-variance-zero` | Blocked, `data_missing` |
| `ecg-main-effect-right-po-alpha` | Blocked, `data_missing` |
| `fig4a`, `fig4b`, `fig4c`, `fig4d` (four interaction claims) | Blocked, `data_missing` |
| `fig4-coupling-stronger-with-familiarity` | Blocked, `data_missing` |
| `arousal-right-pf-gamma-three-way` | Blocked, `data_missing` |
| `fig5-arousal-pattern-by-familiarity` | Blocked, `data_missing` |
| `fig6-arousal-right-fc-lower-beta-by-familiarity` | Blocked, `data_missing` |
| `arousal-left-fc-alpha`, `arousal-left-po-lower-beta` | Blocked, `data_missing` |
| `arousal-left-po-no-familiarity-interaction`, `arousal-po-no-three-way` | Blocked, `data_missing` |

**Why they are blocked:** only 85 trials from 24 participants still have both a click segment and ratings (84 after flat ECG is removed). With the paper's own effect sizes, that would give a significant result 21% to 46% of the time. I set the rule to block below 50% before modelling any EEG power.

**What the remaining trials show:** I ran the paper's preprocessing and models on them for information only.
- No effect the paper reports is significant under any reading.
- One result goes against a claim of absence. The right parieto-occipital theta three-way term has p = 0.042, one of ten uncorrected tests. By its criterion alone, `arousal-po-no-three-way` would be not reproduced.

## 2. Dataset, assumptions and questions

**Major findings**
- 31 of 40 `.fdt` signal files are cut short in every snapshot that has them; seven hold under 3% of the recording.
- Six participants have no ratings file.
- Snapshots 1.0.0 to 1.0.3, including the one the paper cites, have no EEG for sub-mit081 and sub-mit108. Version 1.0.4 added them.
- The stimuli, code and feedback sheet named in the README are absent, as is the rejection sheet the paper says is online.

**Minor findings**
- Event onsets are in samples, not seconds.
- `participants.tsv` and some events and ratings files have small mismatches.
- The trial count differs from the paper's.

**Clock check:** events and signals share a clock across the recordings as a group. Four of the recordings used do not show it on their own.

**Assumptions (exploratory run only)**
- Manual rejection: electrodes above 500 µV peak to peak in more than 20% of 1 s windows.
- Blink components: ICLabel eye probability above 0.8.
- Automatic channel rejection: EEGLAB's default (kurtosis, 5 SD).

**Questions for the paper's authors (in the record)**
- Which 235 trials were analysed, and which three ECG recordings were deleted?
- What were the EEG cleaning rules?
- How were power and familiarity scaled, how were electrodes combined, and which fixed effects were in each model?

I asked no reader questions.

## 3. Protocol points

1. **Version:** the protocol says to pin the cited version (1.0.3), but the task named 1.0.6. I used 1.0.6 and showed that all shared participant files are identical.
2. **Partial data:** the protocol does not say when a surviving subset is too small to test. I used the 50% power rule above; the verifier should look at this choice first.
3. **Uncountable reading:** reading (b) of `trials-with-clicks` cannot be counted without the signals. I gave bounds: 237 to 255 trials if any three participants are left out. I based the outcome on reading (a).
4. **No "partial" rule:** that criterion does not define a partial result. I used the protocol's general meaning, "holds only in part".
5. **Results on blocked claims:** the protocol does not say whether a blocked claim may show results. I showed them and linked each cell.
6. **Assumptions on blocked claims:** the schema forbids `assumed: true` on a blocked outcome, so the assumptions are in the deviations and findings.
7. **Software:** the paper used lme4 in R. I wrote the models in Python and checked them on synthetic data, outside the notebook, against statsmodels, exact degrees of freedom and numerical quadrature.

## 4. Runtime and failures

- The notebook takes about 17 minutes, mostly ICA. I ran it in full twice, because I edited the notebook after the first run; the results matched.
- The run finished at 08:54 UTC, well inside the limit.
- Nothing failed in the final run. A few coding errors came up during development and were fixed.

## End of run

37 turns, 71 minutes, $4.59 at API prices, result: success.
