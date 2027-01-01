# freedberg-2020 · author · run 52892125640

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R . | grep -v node_modules | head -80
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md; ls -la paper; wc paper/*
```

**Agent calls Bash**

```bash
cat claims/freedberg-2020.yaml
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/52f5fa17-2456-4354-b467-0e1ca9e9fb6e/tool-results/bxevvo9yv.txt

Preview (first 2KB):
Thu Dec 31 03:27:04 UTC 2026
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
Output too large (32.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/52f5fa17-2456-4354-b467-0e1ca9e9fb6e/tool-results/b2kh6iq9v.txt

Preview (first 2KB):
# Claims for Freedberg et al. (2020), PLoS ONE, "Identifying site- and stimulation-specific
# TMS-evoked EEG potentials using a quantitative cosine similarity metric",
# doi:10.1371/journal.pone.0216185. Dataset OPENNEURO:ds001849.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC6957143, JATS), in
# paper/10.1371-journal.pone.0216185.txt, main text, Methods and figure legends. The publisher's
# JATS file was searched for a supplement, a code link and a correction notice, and has none. No
# PDF was supplied. Figures 1, 4, 5 and 6 were viewed as images from the publisher's site. Values
# read off a figure are marked as such. The shaded bands of Figures 5 and 6 were measured in
# pixels, good to about 2 ms in Figure 6 and 3 ms in Figure 5.
#
# Code read. None. The paper links no code of its own. It names the TESA extension for EEGLAB.
#
# Data the paper used. Twenty healthy volunteers (11 F, mean age 24.3 +/- 3.1 years). Monophasic
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 331,900p docs/protocol.md
```

```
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
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
     (`claim`, `question`, the passage of the paper, and why the misreading
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 24,260p claims/freedberg-2020.yaml
```

**Agent calls Bash**

```bash
sed -n 261,700p claims/freedberg-2020.yaml
```

```
# Methods fixed by the paper, cited in the criteria as M1 to M6.
# M1 Preprocessing (Methods, Data preprocessing). Epochs -1.5 to +3 s around each pulse; -1 to +15 ms
#    removed and filled by cubic interpolation; down-sampled to 1000 Hz; channels with full-epoch
#    kurtosis above 5 removed (on average one per participant and condition, 0 to 3); whole-epoch
#    de-meaning; FastICA (symmetric, tanh) with automated rejection by tesa_compselect; 1-100 Hz
#    zero-phase Butterworth band-pass and 58-62 Hz band-stop; a second FastICA with components
#    rejected by hand by one author; baseline correction from -100 to -10 ms; average reference.
# M2 Hjorth transform of the data before the similarity analysis (Methods, Similarity analysis).
# M3 Similarity (Methods, Similarity analysis, equation 1). For each participant, an average of
#    50 randomly selected trials per condition; the point-to-point difference in each channel set to
#    +1 (increase) or -1 (decrease); at each ms the cosine between the two vectors of channels;
#    1000 random draws of trials, averaged. Within-condition repeatability uses two
#    non-overlapping sets of 50 active trials of one site. The six between-condition comparisons are
#    active M1-PPC, M1-DLPFC and PPC-DLPFC, and active-sham at M1, PPC and DLPFC.
# M4 Epochs compared (Methods, Statistical analyses). Baseline 1500 to 500 ms before the pulse,
#    response 15 to 1015 ms after it, one curve per participant.
# M5 Cluster test (Methods, Statistical analyses). A p-value at each time point; contiguous points
#    with p < 0.05 form a cluster, its size the summed p-values; 1000 permutations, each comparing two
#    random samples of twenty epochs drawn from the pooled baseline and response epochs and keeping
#    the largest cluster; clusters larger than 95% of these are kept. The Methods say twice that the
[... 217 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -la paper; wc paper/*; ls entries tools attempts claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 256,440p claims/freedberg-2020.yaml
```

```
second part holds. Open details O3 to O5 apply.
- id: fig6-common-epochs
  statement: Two epochs of similarity above baseline are common to all six between-site and
    active-sham comparisons, at 126 to 152 ms and at 230 to 233 ms after the pulse.
  source: Results, Between-site and between-stimulation similarity, paragraph 1; Figure 6
  quote: Two epochs of significantly increased similarity from baseline were common to all six
    between-site and between-stimulation comparisons ( Fig 6 ). The first was between 126 ms and 152
    ms, and the second was between 230 ms and 233 ms, after the TMS pulse.
  expected:
  - quantity: start of the first common epoch
    value: 126
    tolerance: 12.6
    unit: ms
  - quantity: end of the first common epoch
    value: 152
    tolerance: 15.2
    unit: ms
  - quantity: start of the second common epoch
    value: 230
    tolerance: 23
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 440,700p claims/freedberg-2020.yaml
```

```
the same, under the main readings of O1, O2, O4 and O5 and both readings of O3 for the
    transformed data. Which results are meant is open, and is read as the outcomes of those four
    claims, which carry the paper's conclusions. Reproduced when each has the same outcome with and
    without the transform; partially reproduced when two or three do; not reproduced otherwise. The
    change in each epoch's bounds is reported. The outcome rests on this reading as an assumption.
- id: early-components-site-specific
  statement: Only TEP components before about 80 ms differ between stimulation sites and between active
    and sham TMS; later components are similar across conditions.
  source: Abstract; Conclusions, paragraph 1; Figure 6
  quote: Only TEP components occurring before approximately 80 ms differed across stimulation sites and
    between active and sham, indicating site and condition-specific responses. ... later responses
    become progressively more similar between stimulation conditions
  depends_on:
  - fig6-common-epochs
  - fig6-no-common-early-epoch
  criterion: This is the paper's conclusion from the epochs of Figure 6 and has no test of its own. It
    follows the paper's argument (Results, Between-site and between-stimulation similarity), that
    an epoch shared by all six comparisons marks a common artifact. Clusters as in
    fig6-common-epochs. Reproduced when no time point from 15 to 80 ms is significant in all six
    comparisons and at least one epoch after 80 ms is, under the main readings of O1 to O5;
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 36,400p docs/archives/openneuro.md | cut -c1-1500 | head -c 28000
```

````
description { Name ReferencesAndLinks HowToAcknowledge }
      files(recursive: true) { filename size annexed directory id urls } } }
  ```

  Each file's `urls[0]` is pinned to that snapshot: a large (git-annex) file is
  an S3 object version in the public bucket `openneuro.org` (us-east-1),
  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
  sometimes under another dataset's prefix when the file is shared; a small
  file kept in git (TSV, JSON, README) may instead be
  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
  Use the URL as given. Read TSV and JSON files whole
  (`pandas.read_csv(url, sep="\t")`, `json.load`); open large files with
  `fsspec.open(url, block_size=2**20)`, which reads ranges of the S3 object
  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
  `nibabel` NIfTI headers). The git object addresses answer no range
  requests. Do not download whole files or datasets to disk; imaging files
  (NIfTI) and recordings run to hundreds of megabytes each. `s3fs` with
  `anon=True` and `version_aware=True` reads the same object versions, and
  `datalad` or git-annex clones the GitHub mirror at the snapshot's tag, but
  neither is needed.
[... 20 more lines not kept]
````

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; ls entries tools attempts claims questions papers
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,75p paper/*.txt | cut -c1-6000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls entries/fouke-2025 entries/fouke-2025/*; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls papers | head; cat papers/datasets/freedberg-2020.yaml; ls questions | head -5; ls entries | grep -i freed; ls targets
```

```
entries/fouke-2025/README.md
entries/fouke-2025/entry.yaml
entries/fouke-2025/omr.py
entries/fouke-2025/reproduce_fouke_2025.ipynb
entries/fouke-2025/requirements.in
entries/fouke-2025/requirements.lock.txt

entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 25000 attempts/fouke-2025-01.yaml; cat entries/fouke-2025/README.md | head -c 4000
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
[... 414 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import json,urllib.request
q='{snapshot(datasetId:"ds001849",tag:"1.0.2"){tag created description{Name DatasetDOI ReferencesAndLinks HowToAcknowledge} files(recursive:true){filename size annexed directory id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json","User-Agent":"python-client"})
d=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
print(d["tag"],d["created"],d["description"])
f=[x for x in d["files"] if not x["directory"]]
json.dump(f,open("files.json","w"))
print(len(f))
for x in f:
    if "/" not in x["filename"] or x["filename"].startswith("sub-01/") : print(x["filename"],x["size"],x["annexed"],x["urls"][0][:120])
import collections
print(collections.Counter(x["filename"].split("_",1)[-1] for x in f))
print(sum(x["size"] for x in f)/1e9)
def get(u): return urllib.request.urlopen(u).read().decode()
for x in f:
    if "/" not in x["filename"]: print("=====",x["filename"]);print(get(x["urls"][0])[:6000])
E
cd $TMPDIR/w && python3 ls.py; nproc; free -g|head -2; which uv python3
```

```
1.0.2 2020-07-22T14:19:57.000Z {'Name': 'RS_TMSEEG_Data', 'DatasetDOI': '10.18112/openneuro.ds001849.v1.0.2', 'ReferencesAndLinks': None, 'HowToAcknowledge': 'The data can be cited under the following paper:\n\nFreedberg, M.* and Reeves, J.A.*, Hussain, S.J., Zaghloul, K.A., Wassermann, E.M. (2020). Identifying site- and stimulation-specific TMS-evoked EEG potentials using a quantitative cosine similarity metric. PLoS ONE 15(1): e0216185. doi:10.1371/journal.pone.0216185.\n\n*Equal contributions'}
366
CHANGES 125 False https://openneuro.org/crn/datasets/ds001849/objects/a36e6ee3db7f05c9bfb65f622f7f643d0a68c67d?filename=CHANGES
dataset_description.json 672 False https://openneuro.org/crn/datasets/ds001849/objects/a8ffb008699485d81da5b8db69d832d23fc574e6?filename=dataset_descriptio
.gitattributes 284 False https://openneuro.org/crn/datasets/ds001849/objects/9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0?filename=.gitattributes
task-tmseegrest_eeg.json 317 False https://openneuro.org/crn/datasets/ds001849/objects/10cd3389179423b57ddb2485a3121d57760defa9?filename=task-tmseegrest_ee
sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcactive_channels.tsv 478 False https://openneuro.org/crn/datasets/ds001849/objects/600b7d375ad1dc43aa7c31738b7381c3657b0f58?filename=sub-01_task-tmseeg
sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcactive_eeg.fdt 550452000 True https://s3.amazonaws.com/openneuro.org/ds001849/sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcactive_eeg.fdt?versionId=2suc
sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcactive_eeg.set 36830472 True https://s3.amazonaws.com/openneuro.org/ds001849/sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcactive_eeg.set?versionId=nfwm
sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcsham_channels.tsv 478 False https://openneuro.org/crn/datasets/ds001849/objects/600b7d375ad1dc43aa7c31738b7381c3657b0f58?filename=sub-01_task-tmseeg
sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcsham_eeg.fdt 155196000 True https://s3.amazonaws.com/openneuro.org/ds001849/sub-01/eeg/sub-01_t
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 75,118p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv venv -q --python 3.12 v 2>&1|tail -1; uv pip install -q --python v/bin/python numpy scipy pandas matplotlib fsspec aiohttp requests numba mne 2>&1|tail -2
cat > look.py <<'E'
import json,io,time,numpy as np,urllib.request,scipy.io as sio
f={x["filename"]:x for x in json.load(open("files.json"))}
def get(n): return urllib.request.urlopen(f[n]["urls"][0]).read()
b="sub-01/eeg/sub-01_task-tmseegrest_acq-m1active_"
print(get(b+"channels.tsv").decode())
t=time.time();s=get(b+"eeg.set");print(time.time()-t,s[:120])
m=sio.loadmat(io.BytesIO(s),struct_as_record=False,squeeze_me=True)
print([k for k in m])
E=m.get("EEG",m)
E=E if isinstance(E,dict) else E.__dict__
for k,v in E.items():
    r=repr(v); print(k,type(v).__name__,getattr(v,"shape",""),r[:300])
ev=E["event"]
print(len(ev),ev[0].__dict__,ev[1].__dict__)
import collections
print(collections.Counter(str(e.type) for e in ev))
print([ (str(e.type),e.latency) for e in ev[:15]])
c=E["chanlocs"]; print([(x.labels,x.X,x.Y,x.Z,x.theta,x.radius) for x in c])
E
v/bin/python look.py
```

```
name	type	units
FP1	EEG	microV
FP2	EEG	microV
F3	EEG	microV
F4	EEG	microV
C3	EEG	microV
C4	EEG	microV
P3	EEG	microV
P4	EEG	microV
O1	EEG	microV
O2	EEG	microV
F7	EEG	microV
F8	EEG	microV
T7	EEG	microV
T8	EEG	microV
P7	EEG	microV
P8	EEG	microV
FZ	EEG	microV
CZ	EEG	microV
PZ	EEG	microV
[... 76 more lines not kept]
```

**Agent**

The snapshot has all 20 participants × 6 conditions as continuous 5 kHz EEGLAB files, 48 GB in total. Next I'm surveying every header and event list, and measuring the streaming speed.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > survey.py <<'E'
import json,io,time,numpy as np,urllib.request,scipy.io as sio,collections
from concurrent.futures import ThreadPoolExecutor
f={x["filename"]:x for x in json.load(open("files.json"))}
def get(n): return urllib.request.urlopen(f[n]["urls"][0]).read()
def one(n):
    m=sio.loadmat(io.BytesIO(get(n)),struct_as_record=False,squeeze_me=True,variable_names=["EEG"])["EEG"]
    ev=np.atleast_1d(m.event)
    ty=[str(e.type) for e in ev]; la=np.array([float(e.latency) for e in ev])
    return n,dict(nb=m.nbchan,pnts=m.pnts,sr=m.srate,trials=m.trials,types=collections.Counter(ty),ty=ty,lat=la.tolist(),labels=[c.labels for c in m.chanlocs],data=str(m.data),hist=str(m.history)[-300:],bv=[str(e.bvtime) for e in ev if str(e.type)=='boundary'])
t=time.time();R={}
with ThreadPoolExecutor(6) as p:
    for n,r in p.map(one,sorted(k for k in f if k.endswith(".set"))): R[n]=r
print(time.time()-t)
json.dump(R,open("survey.json","w"))
lab0=None
for n,r in R.items():
    lab0=lab0 or r["labels"]
    l=np.array([a for a,t in zip(r["lat"],r["ty"]) if t!="boundary"]);d=np.diff(l)/5000
    sz=f[n.replace(".set",".fdt")]["size"]/4/30
    print(n[11:-8],r["nb"],r["pnts"],sz==r["pnts"],r["sr"],dict(r["types"]),"isi %.2f %.2f %.2f"%(d.min(),np.median(d),d.max()),"pre %.1f post %.1f"%(l[0]/5000,(r["pnts"]-l[-1])/5000), "LAB" if r["labels"]!=lab0 else "", r["data"][:40] )
print(collections.Counter(tuple(r["bv"]) for r in R.values()).most_common(5))
ids=collections.Counter(x["id"] for x in f.values() if x["filename"].endswith((".fdt",".set")));print("dup ids",[i for i,c in ids.items() if c>1])
print(collections.Counter(x["id"] for x in f.values() if x["filename"].endswith("channels.tsv")))
E
v/bin/python survey.py; date -u
```

```
11.733869552612305
sub-01_task-tmseegrest_acq-dlpfcactive 30 4587100 True 5000 {'boundary': 1, 'R128': 150} isi 4.26 5.13 82.14 pre 22.3 post 5.9  sub-01_ses-dlpfcactive_task-tmseegrest_e
sub-01_task-tmseegrest_acq-dlpfcsham 30 1293300 True 5000 {'boundary': 2, 'R128': 50} isi 4.31 4.97 5.73 pre 8.0 post 5.2  sub-01_ses-dlpfcsham_task-tmseegrest_eeg
sub-01_task-tmseegrest_acq-m1active 30 4695800 True 5000 {'boundary': 1, 'R128': 150} isi 4.25 4.93 85.82 pre 37.4 post 27.7  sub-01_ses-m1active_task-tmseegrest_eeg.
sub-01_task-tmseegrest_acq-m1sham 30 1438200 True 5000 {'boundary': 1, 'R128': 50} isi 4.29 4.97 5.74 pre 39.0 post 3.6  sub-01_ses-m1sham_task-tmseegrest_eeg.fd
sub-01_task-tmseegrest_acq-ppcactive 30 4432000 True 5000 {'boundary': 3, 'R128': 150} isi 4.25 5.00 48.44 pre 60.1 post 12.8  sub-01_ses-ppcactive_task-tmseegrest_eeg
sub-01_task-tmseegrest_acq-ppcsham 30 1676800 True 5000 {'boundary': 1, 'R128': 50} isi 4.25 4.87 5.74 pre 64.2 post 27.0  sub-01_ses-ppcsham_task-tmseegrest_eeg.f
sub-02_task-tmseegrest_acq-dlpfcactive 30 5780500 True 5000 {'boundary': 1, 'R128': 150} isi 4.25 4.95 346.47 pre 6.7 post 9.1  sub-02_ses-dlpfcactive_task-tmseegrest_e
sub-02_task-tmseegrest_acq-dlpfcsham 30 2092800 True 5000 {'boundary': 1, 'R128': 50} isi 4.30 5.09 5.66 pre 161.8 post 11.1  sub-02_ses-dlpfcsham_task-tmseegrest_eeg
sub-02_task-tmseegrest_acq-m1active 30 4786500 True 5000 {'boundary': 1, 'R128': 152} isi 4.25 4.98 68.02 pre 23.9 post 8.3  sub-02_ses-m1active_task-tmseegrest_eeg.
sub-02_task-tmseegrest_acq-m1sham 30 1680900 True 5000 {'boundary': 1, 'R128': 50} isi 4.28 5.06 5.74 pre 39.6 post 51.5  sub-02_ses-m1sham_task-tmseegrest_eeg.fd
sub-02_task-tmseegrest_acq-ppcactive 30 5832600 True 5000 {'boundary': 2, 'R128': 150} isi 4.25 5.06 241.16 pre 76.9 post 56.3  sub-02_ses-ppcactive_task-tmseegrest_eeg
sub-02_task-tmseegrest_acq-ppcsham 30 1441200 True 5000 {'boundary': 1, 'R128': 50} isi 4.31 5.04 5.73 pre 33.9 post 10.1  sub-02_ses-ppcsham_task-tmseeg
[... 113 more lines not kept]
```

**Agent**

Streaming is fast: 120 headers in 12 s, so the full 48 GB is feasible. Next I'll read TESA's code, since the paper names it as its pipeline and I need its default rules, and look at raw traces.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > tesa.py <<'E'
import urllib.request,json
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"python-client"})).read().decode(errors="replace")
try: 
    c=json.loads(g("https://api.github.com/repos/nigelrogasch/TESA/commits?per_page=1")); print(c[0]["sha"],c[0]["commit"]["date"] if "date" in c[0]["commit"] else c[0]["commit"]["committer"])
    sha=c[0]["sha"]
    t=json.loads(g("https://api.github.com/repos/nigelrogasch/TESA/git/trees/"+sha+"?recursive=1")); print([x["path"] for x in t["tree"] if x["path"].endswith(".m")][:120])
    import os
    for n in ["tesa_compselect.m","tesa_interpdata.m","tesa_filtbutter.m","tesa_fastica.m","tesa_removedata.m"]:
        for x in t["tree"]:
            if x["path"].endswith("/"+n) or x["path"]==n:
                open(n,"w").write(g(f"https://raw.githubusercontent.com/nigelrogasch/TESA/{sha}/{x['path']}")); print(n,os.path.getsize(n))
except Exception as e: print(repr(e))
E
v/bin/python tesa.py; wc -l *.m
```

```
b86858860047e8205d79b4e107ebd3d4ff33f76f {'name': 'MONASH\\nrogasch', 'email': '[removed: an e-mail address]', 'date': '2026-04-15T00:39:59Z'}
['eegplugin_tesa.m', 'pipeline_repository/example_pipeline_sound_sspsir.m', 'pipeline_repository/example_script_from_manual.m', 'pop_tesa_compplot.m', 'pop_tesa_compselect.m', 'pop_tesa_detectbadchannels.m', 'pop_tesa_detrend.m', 'pop_tesa_edm.m', 'pop_tesa_fastica.m', 'pop_tesa_filtbutter.m', 'pop_tesa_filtmedian.m', 'pop_tesa_findpulse.m', 'pop_tesa_findpulsepeak.m', 'pop_tesa_fitartifactmodel.m', 'pop_tesa_fixevent.m', 'pop_tesa_interactivechanreject.m', 'pop_tesa_interpdata.m', 'pop_tesa_modifiedbandpassfilter.m', 'pop_tesa_pcacompress.m', 'pop_tesa_pcasuppress.m', 'pop_tesa_peakanalysis.m', 'pop_tesa_peakoutput.m', 'pop_tesa_peakoutputgroup.m', 'pop_tesa_plot.m', 'pop_tesa_plotgroup.m', 'pop_tesa_removedata.m', 'pop_tesa_robustdemean.m', 'pop_tesa_robustdetrend.m', 'pop_tesa_sound.m', 'pop_tesa_sspsir.m', 'pop_tesa_tepextract.m', 'tesa_chansel.m', 'tesa_compplot.m', 'tesa_compselect.m', 'tesa_detectbadchannels.m', 'tesa_detrend.m', 'tesa_edm.m', 'tesa_edmcompselect.m', 'tesa_edmpreprocess.m', 'tesa_fastica.m', 'tesa_filtbutter.m', 'tesa_filtmedian.m', 'tesa_findpulse.m', 'tesa_findpulsepeak.m', 'tesa_fitartifactmodel.m', 'tesa_fixevent.m', 'tesa_icaedm.m', 'tesa_interpdata.m', 'tesa_medfilt.m', 'tesa_modifiedbandpassfilter.m', 'tesa_pcacompress.m', 'tesa_pcasuppress.m', 'tesa_peakanalysis.m', 'tesa_peakoutput.m', 'tesa_peakoutputgroup.m', 'tesa_plot.m', 'tesa_plotgroup.m', 'tesa_removedata.m', 'tesa_robustdemean.m', 'tesa_robustdetrend.m', 'tesa_selectdata.m', 'tesa_sortcomps.m', 'tesa_sound.m', 'tesa_sspsir.m', 'tesa_tepextract.m']
tesa_compselect.m 41179
tesa_interpdata.m 10947
tesa_filtbutter.m 4881
tesa_fastica.m 5645
tesa_removedata.m 9210
  886 tesa_compselect.m
  136 tesa_fastica.m
  117 tesa_filtbutter.m
  286 tesa_interpdata.m
  259 tesa_removedata.m
 1684 total
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > raw.py <<'E'
import json,time,numpy as np,urllib.request
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
f={x["filename"]:x for x in json.load(open("files.json"))};S=json.load(open("survey.json"))
def fdt(n): return np.frombuffer(urllib.request.urlopen(f[n.replace(".set",".fdt")]["urls"][0]).read(),"<f4").reshape(-1,30)
fig,ax=plt.subplots(4,3,figsize=(18,16))
for j,(s,c) in enumerate([("01","m1active"),("01","m1sham"),("12","ppcactive")]):
    n=f"sub-{s}/eeg/sub-{s}_task-tmseegrest_acq-{c}_eeg.set";t=time.time();d=fdt(n);print(n,time.time()-t,d.shape,np.nanmin(d),np.nanmax(d),np.isnan(d).any())
    print("chan sd",np.round(d[::50].std(0),1))
    l=np.array([a for a,t in zip(S[n]["lat"],S[n]["ty"]) if t!="boundary"]).astype(int)-1
    l=l[(l>7500)&(l<len(d)-15000)]
    ep=np.stack([d[i-7500:i+15000] for i in l]);ev=ep.mean(0);ev=ev-ev[7000:7450].mean(0)
    t=(np.arange(22500)-7500)/5
    print("evoked maxabs by ms",[(ms,round(float(abs(ev[7500+ms*5]).max()),1)) for ms in (-2,-1,0,1,2,3,5,8,10,12,14,15,16,18,20,25,30,50,100)])
    g=abs(np.diff(ep,axis=1)).max(2); k=np.argmax(g[:,7400:7600],1)+7400-7500; print("steepest sample re marker",np.percentile(k,[0,50,100]))
    for r,(a,b) in enumerate([(-5,40),(-100,500),(-1500,3000)]):
        m=(t>=a)&(t<=b); ax[r,j].plot(t[m],ev[m],lw=.7); 
        if r: ax[r,j].set_ylim(-30,30)
    ax[3,j].plot(t,ep[10],lw=.4);ax[3,j].set_ylim(-200,200);ax[0,j].set_title(n[11:-8])
plt.tight_layout();plt.savefig("raw.png",dpi=60)
E
v/bin/python raw.py
```

```
sub-01/eeg/sub-01_task-tmseegrest_acq-m1active_eeg.set 6.3869218826293945 (4695800, 30) -16383.5 16383.5 False
chan sd [539.9 481.5 438.7 210.  383.5 511.7 346.8 538.1 812.4 513.4 268.1 280.5
 256.2 345.3 502.6 318.  602.9 748.6 330.6 543.2 484.5 375.1 679.3 274.1
 265.4 128.3 384.  589.4 322.6 455.2]
evoked maxabs by ms [(-2, 6.9), (-1, 4.0), (0, 84.9), (1, 17849.2), (2, 4138.1), (3, 1434.9), (5, 297.3), (8, 85.5), (10, 43.3), (12, 26.7), (14, 16.9), (15, 8.6), (16, 4.7), (18, 6.6), (20, 11.6), (25, 5.4), (30, 8.6), (50, 3.8), (100, 9.1)]
steepest sample re marker [2. 3. 3.]
sub-01/eeg/sub-01_task-tmseegrest_acq-m1sham_eeg.set 2.093846082687378 (1438200, 30) -16383.5 16383.5 False
chan sd [187.9 205.2 184.5 167.2 214.5  38.1 250.9 300.7 473.5 216.8 165.2 226.
 226.4 140.1 228.7 325.8 192.3 180.3 251.1 240.3 238.5 350.6 286.7 199.6
 200.1  48.1 250.2 116.8 296.1 233.8]
evoked maxabs by ms [(-2, 19.6), (-1, 20.5), (0, 79.0), (1, 20301.8), (2, 3478.3), (3, 924.4), (5, 120.8), (8, 51.1), (10, 34.3), (12, 33.8), (14, 34.5), (15, 35.3), (16, 33.1), (18, 23.5), (20, 4.1), (25, 9.5), (30, 18.6), (50, 22.5), (100, 21.1)]
steepest sample re marker [3. 3. 4.]
sub-12/eeg/sub-12_task-tmseegrest_acq-ppcactive_eeg.set 6.69816517829895 (4675500, 30) -16383.5 16383.5 False
chan sd [ 277.1 2697.4  420.3  286.2  255.7  256.3  355.4  362.7  368.   365.
  305.9  332.4  305.9  230.5  298.1  303.3  910.2  501.4  985.5 2116.7
  262.1 1101.8  370.9  262.5  289.6  878.9  437.5  347.8  810.9  549.5]
evoked maxabs by ms [(-2, 2.6), (-1, 2.9), (0, 107.8), (1, 21106.5), (2, 11396.2), (3, 1913.4), (5, 126.5), (8, 62.1), (10, 43.6), (12, 34.6), (14, 28.2), (15, 26.0), (16, 24.0), (18, 21.3), (20, 19.8), (25, 17.8), (30, 14.0), (50, 6.8), (100, 22.6)]
steepest sample re marker [2. 3. 3.]
Shell cwd was reset to
```

**Agent**

The data look good: the pulse artifact sits 0.4 to 0.6 ms after each marker and settles by about 15 ms. Now I'll check the figure and TESA's rules.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/raw.png"
}
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && pwd; sed -n 1,330p tesa_compselect.m | cut -c1-260
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -n 330,640p tesa_compselect.m | cut -c1-240
```

```
/tmp/claude-1001/w
% tesa_compselect() - applies a series of rules (determined by the
%                   user) to classify components as artifacts, presents the 
%                   components one-by-one for manual
%                   clarification and then removes components selected as
%                   artifacts from the data. During the clarification step,
%                   users can re-classify components using a drop down
%                   menu. When satisfied, press the 'Next' button to 
%                   continue to the next component. Components are classified as one of the
%                   following: keep, reject, reject - TMS-evoked muscle, reject - blink, 
%                   reject - eye movement, reject - muscle, reject - 
%                   electrode noise, or reject - sensory . If a component is selected
%                   as an artifact using a rule, it is plotted as red, if
%                   not it is plotted as blue. Following removal, a before and
%                   after plot is generated and users can select whether to
%                   continue or repeat the process. Component numbers and
%                   variance represented by each component selected for
%                   removal is stored in the EEG structure =>
%                   EEG.icaCompClassTesaX.
% 
[... 312 more lines not kept]
```

```
%             error('The number of components to choose from (%d) is more than the number of independent components in the data (%d).',options.comps,size(EEG.icaweights,1));
%         end
%     end
    
    %Check figure inputs
    if ~(strcmp(options.figSize,'small') | strcmp(options.figSize,'medium') | strcmp(options.figSize,'large'))
        error ('Input for ''figSize'' needs to be either ''small'', ''medium'' or ''large''.');
    end
    
    %Check plotTimeX inputs
    if size(options.plotTimeX,2) ~= 2
        error('Input for ''plotTimeX'' must be in the following format: [start, end]. e.g. [-200,500].');
    elseif options.plotTimeX(1,1) < EEG.times(1,1) || options.plotTimeX(1,2) > EEG.times(1,end)
        error('Input for ''plotTimeX'' must be within the limits of the data [%d to %d].',EEG.times(1,1),EEG.times(1,end));
    end
    
    %Check plotFreqX inputs
    if size(options.plotFreqX,2) ~= 2
        error('Input for ''plotFreqX'' must be in the following format: [low, high]. e.g. [1,100].');
    elseif options.plotFreqX(1,1)<0
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -n 1,60p tesa_interpdata.m; sed -n 130,286p tesa_interpdata.m; sed -n 60,117p tesa_filtbutter.m; sed -n 60,136p tesa_fastica.m
```

```
% tesa_interpdata()     - replaces removed data using interpolated data.
%                           Note that either tesa_removedata or
%                           pop_tesa_removedata must be ran prior to this function.
% Usage:
%   >>  EEG = tesa_interpdata( EEG, interpolation );
%   >>  EEG = tesa_interpdata( EEG, interpolation, interpWin );
%
% Inputs:
%   EEG                 - EEGLAB EEG structure
%   interpolatation     - string describing type of interpolation, either
%                           'linear' or 'cubic'
%   interpWin           - (optional) vector with times before and after
%                           artefact window for fitting cubic function. 
%                           default = [20,20];
%    
% Outputs:
%   EEG                 - EEGLAB EEG structure
% 
% Examples
%   EEG = tesa_interpdata( EEG, 'linear' ); %replaces missing data with linear interpolation. Linear function is fitted on data point before and after missing data.
[... 333 more lines not kept]
```

**Agent**

TESA changed its default muscle rule on 11 April 2019. The dataset's files were made on 9 April 2019, so the authors must have used the older default. I'll fetch TESA as it stood before that.

**Agent calls Bash**

```bash
cd $TMPDIR/w && mkdir -p old && cat > tesa2.py <<'E'
import urllib.request,json
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"python-client"})).read().decode(errors="replace")
c=json.loads(g("https://api.github.com/repos/nigelrogasch/TESA/commits?per_page=30&until=2019-03-21T00:00:00Z"))
for x in c: print(x["sha"][:10],x["commit"]["committer"]["date"],x["commit"]["message"][:70].replace("\n"," "))
sha=c[0]["sha"];print(sha)
for n in ["tesa_compselect.m","tesa_interpdata.m","tesa_filtbutter.m","pipeline_repository/example_script_from_manual.m"]:
    try: open("old/"+n.split("/")[-1],"w").write(g(f"https://raw.githubusercontent.com/nigelrogasch/TESA/{sha}/{n}"))
    except Exception as e: print(n,e)
E
v/bin/python tesa2.py; grep -v '^%' old/tesa_compselect.m | grep -n -i -E "thresh|FreqWin|MuscleWin|fft|zscore|Ratio|muscleScore|moveVal|NFFT" | cut -c1-220 | head -90; grep -n -A12 "isempty(interpWin)\|nargin < 3" old/tesa_interpdata.m; grep -n "polyfit\|polyval\|x = \|ordIn\|filtfilt" old/tesa_interpdata.m old/tesa_filtbutter.m; cat old/example_script_from_manual.m | grep "EEG = "
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/raw.png"
}
```

```
d9d088ee0c 2017-10-13T04:03:41Z Store random number generator settings when running FastICA with tesa_
5e4fb35994 2017-09-08T14:57:33Z Corrected 'ROI' to 'GMFA' in tesa_plot.m
033004a695 2017-08-07T23:08:16Z Update README.md
7901b1b3d1 2017-08-03T04:57:04Z Updated version number in eegplugin_tesa
41ab706e90 2017-08-03T04:47:21Z Corrected spelling mistake in pop_tesa_compselect.m
6043b7983a 2016-11-08T07:33:38Z Updated version number
ad0dc3c16c 2016-11-08T07:30:02Z Corrected missing 'on' in text read out of pop_tesa_compselect
f570ee79d7 2016-10-19T22:19:46Z Update README.md
d0cef892a7 2016-10-19T03:53:16Z Update README.md
facdafdda8 2016-09-30T00:24:52Z Update README.md
6eba3c5285 2016-09-30T00:19:04Z Update README.md
30b7327a90 2016-09-29T23:53:42Z Included example script
6b60a1de93 2016-09-28T06:07:57Z Included rank tolerance value for determining data dimension
18c460c4b9 2016-05-22T02:14:25Z Changed x-axis to frequency in compselect and edmcompselect. Fixed fil
4b0d846779 2016-04-23T04:44:07Z Update README.md
70bbfd90c0 2016-04-22T07:14:16Z Update README.md
2fe0e66cf4 2016-04-22T07:13:46Z Update README.md
d90d55ec23 2016-04-22T07:01:07Z Update README.md
3a7f0065e5 2016-04-22T04:44:56Z Update README.md
75c97ceb85 2016-04-22T04:39:34Z Update README.md
[... 93 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w && grep -v '^%' old/tesa_compselect.m | sed -n '176,206p;299,345p' | cut -c1-240; sed -n 140,170p old/tesa_interpdata.m; grep -v '^%' old/tesa_compselect.m | sed -n '50,58p'; date -u
```

```
%##########
        %Output the data

        %Calculates time course
        temp = compTimeCourse{1,compNum};
        temp = squeeze(temp(1,:,:));

        %Calculates FFT (uV/Hz)
        T = 1/EEG.srate;             % Sample time
        L = size(EEG.times,2);       % Length of signal
        NFFT = 2^nextpow2(L);        % Next power of 2 from length of y
        f = EEG.srate/2*linspace(0,1,NFFT/2+1); % Frequencies

        y = reshape(temp,1,[]);
        Y = fft(zscore(y),NFFT)/L;

        Yout = (abs(Y).^2); 
        [c index]=min(abs(f-(0.5)));

        for x = 1:size(Yout,1);
[... 99 more lines not kept]
```

**Agent**

The data and the software rules are now clear, so I'm writing the helper module: load, clean, compute similarity, run the cluster test.

**Agent calls Bash**

```bash
mkdir -p entries/freedberg-2020 && cat > entries/freedberg-2020/tep.py <<'E'
"""TMS-evoked EEG potentials from OpenNeuro ds001849, and the cosine similarity of Freedberg et al. (2020).

Everything is streamed from the pinned snapshot into memory; nothing is written to disk.

Where the parameters come from. M1 to M6 and O1 to O6 are the labels of the opening comment of
claims/freedberg-2020.yaml, which cites the paper's Methods.

From the claims file (the paper's Methods)
  EPOCH, CUT, 1000 Hz, kurtosis 5, FastICA (symmetric, tanh), 1-100 Hz and 58-62 Hz filters,
  baseline -100 to -10 ms, average reference (M1); 50 trials, 1000 draws (M3); BASE and RESP (M4);
  p < 0.05, 1000 permutations, 95% (M5); response above baseline (M6).
From the software the paper names (TESA for EEGLAB, reference 12), read at commit d9d088ee0c6a of
github.com/nigelrogasch/TESA, the newest one before the dataset's files were written (9 April 2019)
  the cubic fitted to 20 ms on each side of the gap (tesa_interpdata); the rules and default
  thresholds of tesa_compselect. TESA changed its muscle rule on 11 April 2019, after the files were
  written, so the earlier rule is used.
From EEGLAB (pop_rejchan, the function that removes channels by kurtosis)
  the kurtosis of a channel is expressed as a z score over channels, with the 10% most extreme
  values at each end left out of the mean and standard deviation. This is an ASSUMPTION: the paper
  says only "a full-epoch kurtosis measurement of 5". The notebook shows the count under both.
Assumptions
  electrode positions are those of the standard 10-05 template, as the dataset holds none.
Standard choices that should not change an outcome
  filter order 4; a polyphase FIR anti-aliasing filter; as many ICA components as the rank of the
  data; ICA started from the identity in the space of the principal components, so that it uses no
  random numbers; spline order 4 and regularisation 1e-5 (Perrin et al. 1989); a difference of 0
  counted as 0; the difference between samples t and t + 1 placed at t.
"""
import io
import json
import time
import urllib.request

import numpy as np
import scipy.io
import scipy.linalg
import scipy.signal
import scipy.special
import scipy.stats

DATASET, TAG = "ds001849", "1.0.2"
CH = ("FP1 FP2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 FZ CZ PZ IZ FC1 FC2 CP1 CP2 FC5 FC6 CP5 CP6 "
      "TP9 TP10").split()
CONDS = ["m1active", "ppcactive", "dlpfcactive", "m1sham", "ppcsham", "dlpfcsham"]
WITHIN = ["m1active", "ppcactive", "dlpfcactive"]
BETWEEN = [("m1active", "ppcactive"), ("m1active", "dlpfcactive"), ("ppcactive", "dlpfcactive"),
           ("m1active", "m1sham"), ("ppcactive", "ppcsham"), ("dlpfcactive", "dlpfcsham")]
BNAMES = ["M1-PPC", "M1-DLPFC", "PPC-DLPFC", "M1 act-sham", "PPC act-sham", "DLPFC act-sham"]
FS_RAW, FS = 5000, 1000
EPOCH = (-1500, 3000)   # ms, M1
CUT = (-1, 15)          # ms, M1
T = np.arange(EPOCH[0], EPOCH[1])           # ms of each sample of an epoch at 1000 Hz
BASE = np.arange(-1500, -500)               # ms, M4
RESP = np.arange(15, 1015)                  # ms, M4
EVT = np.arange(-200, 1000)                 # ms kept of the average waveforms
N_AVG, N_DRAWS = 50, 1000                   # M3
KURT = 5                                    # M1
TRANSFORMS = ["hjorth4", "laplacian", "none"]   # O3 (a), O3 (b), and no transform
CHANNELS = ["interp", "left out"]               # O4 (a), O4 (b)


# ---------------------------------------------------------------- reading

def list_files():
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed directory id urls}}}'
         % (DATASET, TAG))
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"content-type": "application/json", "User-Agent": "python-client"})
    files = json.load(urllib.request.urlopen(r, timeout=120))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def read(f, tries=5):
    """The whole of one file of the snapshot, in memory, checked against its size."""
    for k in range(tries):
        try:
            b = urllib.request.urlopen(f["urls"][0], timeout=300).read()
            if len(b) == f["size"]:
                return b
        except OSError:
            pass
        time.sleep(2 + 5 * k)
    raise OSError("could not read " + f["filename"])


def path(sub, cond, ext):
    return f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-tmseegrest_acq-{cond}_eeg.{ext}"


def header(files, sub, cond):
    m = scipy.io.loadmat(io.BytesIO(read(files[path(sub, cond, "set")])), struct_as_record=False,
                         squeeze_me=True, variable_names=["EEG"])["EEG"]
    ev = np.atleast_1d(m.event)
    kind = np.array([str(e.type) for e in ev])
    lat = np.array([float(e.latency) for e in ev]) - 1      # EEGLAB counts samples from 1
    return dict(sub=sub, cond=cond, srate=m.srate, pnts=m.pnts, labels=[c.labels for c in m.chanlocs],
                positions=sum(np.size(c.X) for c in m.chanlocs), datafile=str(m.data), ref=str(m.ref),
                pulses=lat[kind == "R128"].astype(int), breaks=lat[kind == "boundary"],
                kinds=sorted(set(kind)))


def usable_pulses(h):
    """Pulses whose whole epoch is recorded without a break in the recording."""
    a, b = EPOCH[0] * 5, EPOCH[1] * 5
    ok = (h["pulses"] + a >= 0) & (h["pulses"] + b <= h["pnts"])
    for x in h["breaks"]:
        ok &= ~((h["pulses"] + a < x) & (h["pulses"] + b > x))
    return h["pulses"][ok]


def load_epochs(files, h):
    """Trials x channels x time (uV, 1000 Hz), with the pulse cut out and interpolated (M1)."""
    d = np.frombuffer(read(files[path(h["sub"], h["cond"], "fdt")]), "<f4").reshape(-1, len(CH))
    t = np.arange(EPOCH[0] * 5, EPOCH[1] * 5) / 5
    gap = (t >= CUT[0]) & (t <= CUT[1])
    near = (t >= CUT[0] - 20) & (t <= CUT[1] + 20) & ~gap
    V = lambda x: np.vander((x - 7) / 30, 4)
    fill = V(t[gap]) @ np.linalg.pinv(V(t[near]))
    out, peak = [], []
    for p in usable_pulses(h):
        e = d[p + EPOCH[0] * 5:p + EPOCH[1] * 5].astype(float)
        peak.append(np.abs(e[(t >= 0) & (t <= 3)] - e[(t >= -10) & (t < -1)].mean(0)).max())
        e[gap] = fill @ e[near]
        m = e.mean(0)
        out.append((scipy.signal.resample_poly(e - m, 1, 5, axis=0, padtype="line") + m).T.astype("f4"))
    return np.stack(out), np.array(peak)


# ---------------------------------------------------------------- cleaning

def bad_channels(X):
    """Kurtosis of each channel over all its samples: raw (excess), and as EEGLAB normalises it."""
    x = X.transpose(1, 0, 2).reshape(X.shape[1], -1).astype(float)
    k = scipy.stats.kurtosis(x, axis=1)
    s = np.sort(k)
    n = max(round(len(s) * 0.1), 1)
    s = s[n:len(s) - n]
    return k, (k - s.mean()) / s.std(ddof=1)


def fastica(X, max_iter=1000, tol=1e-4, tol_rank=1e-7):
    """Symmetric FastICA with tanh. X: channels x samples, returns (mixing, unmixing, iterations)."""
    X = X - X.mean(1, keepdims=True)
    C = (X @ X.T).astype(float) / X.shape[1]
    w, E = np.linalg.eigh(C)
    keep = w > tol_rank * w.max()
    w, E = w[keep][::-1], E[:, keep][:, ::-1]
    K, Kinv = (E / np.sqrt(w)).T, E * np.sqrt(w)
    Z = (K.astype("f4") @ X).astype("f4")
    n, m = Z.shape
    B = np.eye(n)
    step = 50000
    for it in range(max_iter):
        A, g1 = np.zeros((n, n)), np.zeros(n)
        Bf = B.astype("f4")
        for i in range(0, m, step):
            z = Z[:, i:i + step]
            y = np.tanh(Bf @ z)
            A += y @ z.T
            g1 += (1 - y * y).sum(1, dtype=float)
        new = A / m - (g1 / m)[:, None] * B
        s, u = np.linalg.eigh(new @ new.T)
        new = u @ np.diag(1 / np.sqrt(s)) @ u.T @ new
        lim = np.max(np.abs(np.abs(np.sum(new * B, axis=1)) - 1))
        B = new
        if lim < tol:
            break
    return Kinv @ B.T, B @ K, it + 1


def compselect(S, W, names):
    """The default rules of tesa_compselect (commit d9d088ee0c6a). S: components x trials x time.

    Returns one label per component ('' is kept) and the values the rules test.
    """
    z = scipy.stats.zscore(W, axis=0, ddof=1)
    tc = np.abs(S.mean(1))
    muscle_win = (T >= 11) & (T <= 30)
    tms = tc[:, muscle_win].mean(1) / tc.mean(1)
    fp = [names.index(c) for c in ("FP1", "FP2") if c in names]
    blink = np.abs(z[fp].mean(0)) if fp else np.zeros(W.shape[1])
    f78 = [names.index(c) for c in ("F7", "F8") if c in names]
    move = np.zeros(W.shape[1], bool)
    if len(f78) == 2:
        a, b = z[f78]
        move = ((a >= 2) & (b <= -2)) | ((b >= 2) & (a <= -2))
    # TESA's spectrum: the first 2^nextpow2(epoch length) samples of the z-scored component
    y = S.reshape(len(S), -1).astype(float)
    nfft = 8192
    y = (y[:, :nfft] - y.mean(1, keepdims=True)) / y.std(1, ddof=1, keepdims=True)
    P = np.abs(np.fft.rfft(y, nfft)) ** 2
    f = np.fft.rfftfreq(nfft, 1 / FS)
    fr = np.arange(1, 100.25, 0.5)
    lo = np.abs(f[:, None] - (fr - 0.25)).argmin(0)
    hi = np.abs(f[:, None] - (fr + 0.25)).argmin(0)
    b = np.stack([P[:, i:j + 1].mean(1) for i, j in zip(lo, hi)], 1)
    musc = b[:, fr >= 30].mean(1) / b.mean(1)
    noise = np.abs(z).max(0)
    lab = []
    for k in range(W.shape[1]):
        lab.append("tms-muscle" if tms[k] >= 8 else "blink" if blink[k] >= 2.5 else "eye movement" if move[k]
                   else "muscle" if musc[k] >= 0.6 else "electrode" if noise[k] > 4 else "")
    return lab, dict(tms=tms, blink=blink, muscle=musc, noise=noise)


def ica_round(X, names):
    """One ICA and its rejection by rule. X: trials x channels x time."""
    n, c, t = X.shape
    x = X.transpose(1, 0, 2).reshape(c, -1)
    A, U, it = fastica(x)
    S = (U.astype("f4") @ x)
    var = S.reshape(len(U), n, t).mean(1).var(1) * (A ** 2).mean(0)
    o = np.argsort(-var)                     # largest share of the average waveform first
    A, U, S = A[:, o], U[o], S[o]
    lab, val = compselect(S.reshape(len(U), n, t), A, names)
    return A, U, S, lab, val, it


def bandpass(X):
    """1-100 Hz band-pass and 58-62 Hz band-stop, order 4 as tesa_filtbutter counts it, zero phase."""
    for band, kind in (((1, 100), "bandpass"), ((58, 62), "bandstop")):
        sos = scipy.signal.butter(2, band, kind, fs=FS, output="sos")
        X = scipy.signal.sosfiltfilt(sos, X, axis=-1).astype("f4")
    return X


def clean(X, second=None):
    """Channels removed, two rounds of ICA, filters (M1). Returns the cleaned trials and a log."""
    k, z = bad_channels(X)
    good = np.flatnonzero(~(np.abs(z) > KURT))
    names = [CH[i] for i in good]
    log = dict(kurt=k, kurt_z=z, bad=[CH[i] for i in range(len(CH)) if i not in good], n=len(X))
    X = X[:, good]
    X = X - X.mean(2, keepdims=True)
    n, c, t = X.shape
    for r in (1, 2):
        A, U, S, lab, val, it = ica_round(X, names)
        rej = np.flatnonzero([l != "" for l in lab])
        x = X.transpose(1, 0, 2).reshape(c, -1)
        if r == 2 and second is not None:
            second(A, S.reshape(len(U), n, t), lab, val, names)
        x = x - A[:, rej].astype("f4") @ S[rej]
        X = x.reshape(c, n, t).transpose(1, 0, 2)
        log[f"round{r}"] = dict(labels=lab, iterations=it, components=len(lab))
        if r == 1:
            X = bandpass(X)
    X = X - X[..., (T >= -100) & (T <= -10)].mean(-1, keepdims=True)
    return X.astype("f4"), good, log


# ---------------------------------------------------------------- spatial operators

def positions():
    import mne
    p = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]
    p = {k.upper(): v for k, v in p.items()}
    x = np.array([p[c] for c in CH])
    o = np.linalg.lstsq(np.c_[2 * x, np.ones(len(x))], (x ** 2).sum(1), rcond=None)[0][:3]
    x = x - o                                # centre of the best-fitting sphere
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def _gh(cosang, m=4, terms=50):
    n = np.arange(1, terms + 1)
    P = np.stack([scipy.special.eval_legendre(k, np.clip(cosang, -1, 1)) for k in n], -1)
    g = P @ ((2 * n + 1) / (n * (n + 1.0)) ** m) / (4 * np.pi)
    h = P @ ((2 * n + 1) / (n * (n + 1.0)) ** (m - 1)) / (4 * np.pi)
    return g, h


def _spline(pos, target, lam=1e-5):
    """Matrices from the voltages at pos to the interpolated voltage and the Laplacian at target."""
    n = len(pos)
    G, _ = _gh(pos @ pos.T)
    M = np.zeros((n + 1, n + 1))
    M[:n, :n] = G + lam * np.eye(n)
    M[:n, n] = M[n, :n] = 1
    Mi = np.linalg.inv(M)[:, :n]
    g, h = _gh(target @ pos.T)
    return np.c_[g, np.ones(len(target))] @ Mi, h @ Mi[:n]


def operator(good, transform, channels, pos):
    """Matrix from the good channels to the channels compared, and which channels those are."""
    good = np.asarray(good)
    if channels == "interp":                                    # O4 (a)
        P = np.zeros((len(CH), len(good)))
        P[good, np.arange(len(good))] = 1
        bad = np.setdiff1d(np.arange(len(CH)), good)
        if len(bad):
            P[bad] = _spline(pos[good], pos[bad])[0]
        idx = np.arange(len(CH))
    else:                                                       # O4 (b)
        P, idx = np.eye(len(good)), good
    P = P - P.mean(0, keepdims=True)                            # average reference
    if transform == "hjorth4":                                  # O3 (a)
        d = pos[idx] @ pos[idx].T
        np.fill_diagonal(d, -2)
        H = np.eye(len(idx))
        for i in range(len(idx)):
            H[i, np.argsort(-d[i])[:4]] = -0.25
        P = H @ P
    elif transform == "laplacian":                              # O3 (b)
        P = _spline(pos[idx], pos[idx])[1] @ P
    return P, idx


# ---------------------------------------------------------------- similarity (M3)

DT = np.r_[BASE, RESP]


def differences(X):
    """Point-to-point differences of the two epochs compared: trials x channels x 2000 ms."""
    i = DT - T[0]
    return X[..., i + 1] - X[..., i]


def draw(rng, n, pairs=False):
    """Weights (draws x trials) of averages of 50 random trials, and of 50 others when pairs."""
    k = min(N_AVG, n // 2 if pairs else n)
    o = np.argsort(rng.random((N_DRAWS, n)), axis=1)
    a, b = np.zeros((N_DRAWS, n), "f4"), np.zeros((N_DRAWS, n), "f4")
    np.put_along_axis(a, o[:, :k], 1 / k, 1)
    if pairs:
        np.put_along_axis(b, o[:, k:2 * k], 1 / k, 1)
    return (a, b) if pairs else a


def _signs(D, w, P):
    n, c, t = D.shape
    a = (w @ D.reshape(n, -1)).reshape(len(w), c, t)
    return np.sign(np.matmul(P.astype("f4"), a))


def _cos(a, b):
    num = np.einsum("dct,dct->dt", a, b)
    den = np.sqrt(np.einsum("dct,dct->dt", a, a) * np.einsum("dct,dct->dt", b, b))
    return (num / np.maximum(den, 1)).sum(0)


def similarity(D, good, sub, seed_w, seed_b, variants, pos, block=100):
    """One participant's curves: {variant: (3 within, 6 between) x 2000}. D, good: by condition."""
    rng = np.random.default_rng([seed_w, sub])
    ww = {c: draw(rng, len(D[c]), True) for c in WITHIN}
    rng = np.random.default_rng([seed_b, sub])
    wb = {c: draw(rng, len(D[c])) for c in CONDS}
    out = {}
    for v in variants:
        op = {c: operator(good[c], *v, pos) for c in CONDS}
        W, B = np.zeros((3, len(DT))), np.zeros((6, len(DT)))
        for i in range(0, N_DRAWS, block):
            s = slice(i, i + block)
            for j, c in enumerate(WITHIN):
                W[j] += _cos(_signs(D[c], ww[c][0][s], op[c][0]), _signs(D[c], ww[c][1][s], op[c][0]))
            sg = {c: _signs(D[c], wb[c][s], op[c][0]) for c in CONDS}
            for j, (a, b) in enumerate(BETWEEN):
                _, ia, ib = np.intersect1d(op[a][1], op[b][1], return_indices=True)
                B[j] += _cos(sg[a][:, ia], sg[b][:, ib])
        out[v] = np.r_[W, B] / N_DRAWS
    return out


def participant(args):
    """All of one participant: read, clean, average, and compare. Runs in a worker process."""
    files, sub, seeds, all_variants, keep = args
    pos = positions()
    D, good, logs, evoked = {}, {}, {}, {}
    for c in CONDS:
        h = header(files, sub, c)
        X, peak = load_epochs(files, h)
        X, good[c], logs[c] = clean(X, None if keep is None else keep(sub, c))
        logs[c].update(pulses=len(h["pulses"]), peak=peak)
        m = X.mean(0)[:, EVT - T[0]]
        evoked[c] = {}
        for ch in CHANNELS:
            P, idx = operator(good[c], "none", ch, pos)
            e = np.full((len(CH), len(EVT)), np.nan)
            e[idx] = P @ m
            evoked[c][ch] = e
        D[c] = differences(X)
        del X
    curves = {}
    for k, (sw, sb) in enumerate(seeds):
        vs = all_variants if k == 0 else all_variants[:1]
        curves[k] = similarity(D, good, sub, sw, sb, vs, pos)
    return dict(sub=sub, curves=curves, logs=logs, evoked=evoked)


# ---------------------------------------------------------------- cluster test (M4 to M6)

TESTS = ["t", "paired t", "rank-sum", "signed-rank"]            # O1 (a) to (d)
BASELINES = ["same index", "mean"]                              # O2 (a), (b)


def pointwise(A, B, test):
    """Statistic and two-sided p at each time point. A, B: (..., 20 curves, time)."""
    n = A.shape[-2]
    if test == "t":
        va, vb = A.var(-2, ddof=1), B.var(-2, ddof=1)
        s = (A.mean(-2) - B.mean(-2)) / np.sqrt((va + vb) / n)
        return s, 2 * scipy.special.stdtr(2 * n - 2, -np.abs(s))
    if test == "paired t":
        d = A - B
        s = d.mean(-2) / (d.std(-2, ddof=1) / np.sqrt(n))
        return s, 2 * scipy.special.stdtr(n - 1, -np.abs(s))
    if test == "rank-sum":
        r = scipy.stats.rankdata(np.concatenate([A, B], -2), axis=-2)
        u = r[..., :n, :].sum(-2) - n * (2 * n + 1) / 2
        s = u / np.sqrt(n * n * (2 * n + 1) / 12)
    else:
        d = A - B
        r = scipy.stats.rankdata(np.abs(d), axis=-2)
        s = (r * np.sign(d)).sum(-2) / np.sqrt(n * (n + 1) * (2 * n + 1) / 6)
    return s, 2 * scipy.special.ndtr(-np.abs(s))


def clusters(s, p, alpha=0.05):
    """Runs of p < alpha with one sign: (first, last, sum of p, sum of |statistic|)."""
    lab = np.where(p < alpha, np.sign(s), 0)
    cut = np.flatnonzero(np.diff(lab)) + 1
    out = []
    for i, j in zip(np.r_[0, cut], np.r_[cut, len(lab)]):
        if lab[i]:
            out.append((i, j - 1, p[i:j].sum(), np.abs(s[i:j]).sum(), lab[i]))
    return out


def cluster_test(curve, test, baseline, rng, n_perm=1000):
    """The paper's cluster test on one comparison. curve: participants x 2000 (baseline, response).

    Every cluster of the response above baseline, with its size by both sums and whether each
    exceeds the 95th percentile of the largest cluster of 1000 random splits of the pooled epochs.
    """
    b, r = curve[:, :1000], curve[:, 1000:]
    if baseline == "mean":
        b = np.repeat(b.mean(1, keepdims=True), 1000, 1)
    s, p = pointwise(r, b, test)
    pool = np.concatenate([r, b])
    n = len(r)
    order = np.argsort(rng.random((n_perm, 2 * n)), axis=1)
    big = np.zeros((n_perm, 2))
    for i in range(0, n_perm, 100):
        o = order[i:i + 100]
        ss, pp = pointwise(pool[o[:, :n]], pool[o[:, n:]], test)
        for k in range(len(o)):
            c = clusters(ss[k], pp[k])
            if c:
                big[i + k] = max(x[2] for x in c), max(x[3] for x in c)
    q = np.percentile(big, 95, axis=0)
    cl = [dict(start=int(RESP[i]), end=int(RESP[j]), sum_p=sp, sum_stat=st, by_p=bool(sp > q[0]),
               by_stat=bool(st > q[1])) for i, j, sp, st, sg in clusters(s, p) if sg > 0]
    return dict(clusters=cl, crit=q, s=s, p=p, n_neg=sum(x[4] < 0 for x in clusters(s, p)))
E
cat > $TMPDIR/w/dev1.py <<'E'
import sys,time,os,resource
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
F=tep.list_files();c=sys.argv[2]
t=time.time();h=tep.header(F,int(sys.argv[1]),c);X,pk=tep.load_epochs(F,h);print("load",time.time()-t,X.shape,np.percentile(pk,[0,50,100]))
k,z=tep.bad_channels(X);print("kurt",np.round(k,1),"\nz",np.round(z,1))
t=time.time();Y,g,log=tep.clean(X);print("clean",time.time()-t,[ (r,log[r]["iterations"],log[r]["components"],[(i,l) for i,l in enumerate(log[r]["labels"]) if l]) for r in ("round1","round2")],log["bad"])
ev=Y.mean(0);print("evoked p2p max same-time",[(ms,round(float(np.ptp(ev[:,ms+1500])),1)) for ms in (-200,-50,16,20,30,45,60,100,180,300,500)])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR/w; (v/bin/python dev1.py 1 m1active >o1 2>&1 & v/bin/python dev1.py 7 dlpfcactive >o2 2>&1 & v/bin/python dev1.py 12 ppcsham >o3 2>&1 & wait); cat o1 o2 o3
```

```
load 9.421568632125854 (150, 30, 4500) [17279.86666667 18504.52777778 19529.82222222]
kurt [-1.3 -1.1 -1.3 -0.9 -1.5 -0.9 -1.2 -0.6 -0.9 -1.3 -1.  -0.9  0.1 -1.5
 -1.3 -0.5 -1.4 -1.3 -0.9 -0.3 -1.3 -1.2 -1.1 -1.   1.8 -1.  -1.2 -0.9
 -0.3 -1. ] 
z [-1.1 -0.5 -1.   0.5 -1.9  0.4 -0.6  1.6  0.6 -1.   0.1  0.4  4.4 -1.9
 -1.1  1.8 -1.5 -1.1  0.4  2.7 -1.  -0.6 -0.2  0.1 11.1  0.1 -0.9  0.3
  2.8  0. ]
clean 9.594096422195435 [('round1', 51, 29, [(0, 'muscle'), (2, 'blink'), (4, 'eye movement'), (14, 'electrode'), (15, 'muscle'), (20, 'muscle'), (22, 'muscle'), (24, 'muscle'), (25, 'electrode'), (27, 'muscle'), (28, 'muscle')]), ('round2', 26, 19, [(5, 'muscle'), (9, 'blink'), (11, 'blink'), (14, 'electrode'), (17, 'electrode'), (18, 'muscle')])] ['FC5']
evoked p2p max same-time [(-200, 2.0), (-50, 0.9), (16, 5.0), (20, 5.4), (30, 8.3), (45, 7.0), (60, 5.1), (100, 14.2), (180, 15.7), (300, 10.4), (500, 3.8)]
0.90906
load 9.081982135772705 (150, 30, 4500) [16830.44444444 18781.02777778 20710.67777778]
kurt [-0.7  2.7 -0.8 -0.4 -1.2 -1.3 -1.  -1.3  0.1 -1.   0.2 -1.3 -0.9 -1.4
  0.4 -0.6  0.4 -0.  -1.5 -1.5  0.9  0.2 -1.3 -0.2 -0.6 -1.5 -1.  -1.2
 -1.3 -1.4] 
z [ 0.1  5.9 -0.2  0.6 -0.8 -1.  -0.4 -0.9  1.4 -0.4  1.6 -1.  -0.3 -1.
  1.9  0.3  2.   1.2 -1.2 -1.2  2.9  1.7 -0.9  1.   0.3 -1.3 -0.5 -0.8
 -0.9 -1.1]
clean 10.926806688308716 [('round1', 59, 29, [(0, 'blink'), (1, 'tms-muscle'), (2, 'blink'), (5, 'eye movement'), (10, 'blink'), (11, 'electrode'), (13, 'blink'), (14, 'blink'), (15, 'muscle'), (26, 'muscle'), (27, 'muscle'), (28, 'muscle')]), ('round2', 37, 18, [(12, 'tms-muscle'), (17, 'tms-muscle')])] ['FP2']
evoked p2p max same-time [(-200, 3.7), (-50, 1.5), (16, 7.2), (20, 7.6), (30, 9.9), (45, 21.3), (60, 11.5), (100, 20.0), (180, 24.8), (300, 12.6), (500, 2.5)]
0.859724
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch.py <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
a=s.index("def clean(X, second=None):"); b=s.index("# ---------------------------------------------------------------- spatial operators")
s=s[:a]+'''def clean(X):
    """Channels removed, two rounds of ICA, filters (M1).

    The second round is returned as components, not yet rejected, because everything after it is
    linear: each reading of O5 is a choice of the components kept. 'rules' has the default rules of
    tesa_compselect in round 1, as O5 (a) and (b) have it. 'pulse' has only its rule for TMS-evoked
    muscle there, since the paper says round 1 was "to remove large pulse-related artifacts".
    """
    k, z = bad_channels(X)
    good = np.flatnonzero(~(np.abs(z) > KURT))
    names = [CH[i] for i in good]
    log = dict(kurt=k, kurt_z=z, bad=[CH[i] for i in range(len(CH)) if i not in good], n=len(X))
    X = X[:, good]
    X = X - X.mean(2, keepdims=True)
    n, c, t = X.shape
    A, U, S, lab, val, it = ica_round(X, names)
    x = X.transpose(1, 0, 2).reshape(c, -1)
    log["round1"] = dict(labels=lab, iterations=it, components=len(lab))
    second = {}
    for way in ("rules", "pulse"):
        rej = np.flatnonzero([(l != "") if way == "rules" else (l == "tms-muscle") for l in lab])
        y = bandpass((x - A[:, rej].astype("f4") @ S[rej]).reshape(c, n, t).transpose(1, 0, 2))
        A2, U2, S2, lab2, val2, it2 = ica_round(y, names)
        S2 = S2.reshape(len(U2), n, t)
        m = S2.mean(1)
        second[way] = dict(A=A2, labels=lab2, values=val2, mean=m - m[:, (T >= -100) & (T <= -10)].mean(1)[:, None],
                           diff=differences(S2).transpose(1, 0, 2).copy())
        log["round2 " + way] = dict(labels=lab2, iterations=it2, components=len(lab2))
    return good, second, log


'''+s[b:]
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch.py
cat > $TMPDIR/w/stage1.py <<'E'
import sys,time,os,pickle
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
from concurrent.futures import ProcessPoolExecutor
F=tep.list_files();os.makedirs("comp",exist_ok=True)
def one(a):
    s,c=a;fn=f"comp/{s:02d}_{c}.pkl"
    if os.path.exists(fn): return a,None
    t=time.time();h=tep.header(F,s,c);X,pk=tep.load_epochs(F,h);t1=time.time()
    g,sec,log=tep.clean(X)
    log.update(pulses=len(h["pulses"]),peak=pk)
    pickle.dump((g,sec,log),open(fn,"wb"));return a,(round(t1-t),round(time.time()-t1),log["n"],log["pulses"],log["bad"],round(float(pk.min())))
if __name__=="__main__":
    t=time.time();lo,hi=int(sys.argv[1]),int(sys.argv[2])
    with ProcessPoolExecutor(4) as p:
        for a,r in p.map(one,[(s,c) for s in range(lo,hi) for c in tep.CONDS]): print(a,r,flush=True)
    print(time.time()-t)
E
cd $TMPDIR/w; df -h . | tail -1; v/bin/python stage1.py 1 3
```

```
/dev/root       145G   62G   83G  43% /tmp/claude-1001
(1, 'm1active') (9, 22, 150, 150, ['FC5'], 17280)
(1, 'ppcactive') (10, 15, 150, 150, ['P8', 'IZ'], 24631)
(1, 'dlpfcactive') (10, 17, 150, 150, [], 17414)
(1, 'm1sham') (3, 6, 50, 50, ['FC1', 'CP6'], 19635)
(1, 'ppcsham') (4, 9, 50, 50, ['P8'], 17722)
(1, 'dlpfcsham') (3, 7, 50, 50, ['TP9'], 17160)
(2, 'm1active') (9, 22, 152, 152, ['CP1'], 16)
(2, 'ppcactive') (11, 19, 150, 150, ['P4', 'TP9', 'TP10'], 17093)
(2, 'dlpfcactive') (11, 21, 150, 150, ['CP5'], 16789)
(2, 'm1sham') (4, 17, 50, 50, [], 16894)
(2, 'ppcsham') (4, 4, 50, 50, ['P3'], 17795)
(2, 'dlpfcsham') (5, 6, 50, 50, [], 16722)
66.57281112670898
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
s=s.replace('''    """Trials x channels x time (uV, 1000 Hz), with the pulse cut out and interpolated (M1)."""''','''    """Trials x channels x time (uV, 1000 Hz), with the pulse cut out and interpolated (M1).

    A marker with no pulse artifact (peak under PULSE_MIN within 3 ms) is not a TMS pulse and is left
    out. Also returns the peak at every usable marker.
    """''')
s=s.replace('''        e[gap] = fill @ e[near]
''','''        if peak[-1] < PULSE_MIN:
            continue
        e[gap] = fill @ e[near]
''')
s=s.replace("KURT = 5 ","PULSE_MIN = 1000        # uV; pulses peak at thousands of uV, the rest of the recording at tens\nKURT = 5 ")
open(p,"w").write(s)
E
cd $TMPDIR/w; rm comp/02_m1active.pkl
sed -i 's/round(float(pk.min())))/np.round(np.sort(pk)[:4]).tolist())/' stage1.py
v/bin/python stage1.py 2 7
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python stage1.py 7 12
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python stage1.py 12 17
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python stage1.py 17 21; date -u; du -sh comp
```

```
(2, 'm1active') (11, 30, 150, 152, [], [16.0, 26.0, 18174.0, 18257.0])
(2, 'ppcactive') None
(2, 'dlpfcactive') None
(2, 'm1sham') None
(2, 'ppcsham') None
(2, 'dlpfcsham') None
(3, 'm1active') (11, 20, 150, 150, [], [16875.0, 16966.0, 17032.0, 17149.0])
(3, 'ppcactive') (9, 27, 150, 150, [], [16981.0, 17023.0, 17031.0, 17034.0])
(3, 'dlpfcactive') (10, 33, 150, 150, ['F4'], [16624.0, 16703.0, 16778.0, 16959.0])
(3, 'm1sham') (3, 8, 50, 50, ['P4'], [16856.0, 16865.0, 16890.0, 16893.0])
(3, 'ppcsham') (4, 7, 50, 50, ['O1', 'FC2'], [17426.0, 17447.0, 17456.0, 17464.0])
(3, 'dlpfcsham') (3, 6, 50, 50, [], [17220.0, 17451.0, 17478.0, 17694.0])
(4, 'm1active') (9, 20, 150, 150, ['FP1', 'CP1'], [16683.0, 16779.0, 16810.0, 16814.0])
(4, 'ppcactive') (11, 19, 150, 151, ['C3', 'C4'], [17875.0, 18031.0, 18083.0, 18126.0])
(4, 'dlpfcactive') (10, 18, 150, 150, ['F4', 'O1'], [18457.0, 18462.0, 18462.0, 18478.0])
(4, 'm1sham') (4, 8, 50, 50, ['C4'], [16940.0, 17001.0, 17056.0, 17097.0])
(4, 'ppcsham') (4, 9, 50, 50, ['FP1'], [17516.0, 17538.0, 17546.0, 17564.0])
(4, 'dlpfcsham') (3, 5, 50, 50, [], [18556.0, 18634.0, 18665.0, 18671.0])
entries/freedberg-2020/tep.py:141: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  k = scipy.stats.kurtosis(x, axis=1)
[... 14 more lines not kept]
```

```
(7, 'm1active') (8, 20, 101, 104, ['IZ'], [16.0, 207.0, 251.0, 17019.0])
(7, 'ppcactive') (10, 21, 150, 150, ['FP1'], [18176.0, 18208.0, 18252.0, 18279.0])
(7, 'dlpfcactive') (10, 23, 150, 150, ['FP2'], [16830.0, 16836.0, 16904.0, 16932.0])
(7, 'm1sham') (3, 6, 50, 50, ['CZ', 'FC2', 'CP1'], [17326.0, 17410.0, 17415.0, 17523.0])
(7, 'ppcsham') (4, 11, 50, 50, [], [17329.0, 17359.0, 17371.0, 17402.0])
(7, 'dlpfcsham') (3, 10, 50, 50, [], [17009.0, 17107.0, 17197.0, 17249.0])
(8, 'm1active') (10, 23, 150, 150, [], [17792.0, 17870.0, 18001.0, 18020.0])
(8, 'ppcactive') (11, 18, 150, 150, ['P3'], [18851.0, 18883.0, 18913.0, 18937.0])
(8, 'dlpfcactive') (10, 28, 150, 150, ['FP1', 'FC1'], [18239.0, 18430.0, 18450.0, 18585.0])
(8, 'm1sham') (3, 9, 50, 50, ['FP1'], [17099.0, 17139.0, 17151.0, 17198.0])
(8, 'ppcsham') (4, 8, 50, 50, [], [16838.0, 17008.0, 17034.0, 17099.0])
(8, 'dlpfcsham') (3, 7, 50, 50, [], [16609.0, 16687.0, 16705.0, 16899.0])
(9, 'm1active') (11, 32, 150, 150, ['FC2'], [17076.0, 17190.0, 17266.0, 17284.0])
(9, 'ppcactive') (9, 16, 150, 150, ['IZ'], [18433.0, 18470.0, 18777.0, 18813.0])
(9, 'dlpfcactive') (10, 18, 150, 150, ['P3', 'O1'], [17318.0, 17348.0, 17386.0, 17486.0])
(9, 'm1sham') (3, 8, 50, 50, [], [16886.0, 16945.0, 17057.0, 17059.0])
(9, 'ppcsham') (4, 11, 50, 50, ['CP5'], [17687.0, 17751.0, 17828.0, 17883.0])
(9, 'dlpfcsham') (4, 6, 50, 50, ['CZ'], [17181.0, 17304.0, 17371.0, 17398.0])
(10, 'm1active') (8, 24, 150, 150, ['C4'], [17536.0, 17724.0, 17905.0, 18078.0])
(10, 'ppcactive') (9, 21, 150, 150, ['C4', 'TP10'], [23550.0, 23812.0, 23875.0, 23970.0])
[... 12 more lines not kept]
```

```
(12, 'm1active') (10, 24, 150, 150, ['P4', 'IZ'], [19786.0, 19845.0, 20064.0, 20173.0])
(12, 'ppcactive') (10, 25, 150, 150, ['FC2'], [17089.0, 17091.0, 17124.0, 17201.0])
(12, 'dlpfcactive') (9, 20, 150, 150, ['FP2', 'IZ'], [16916.0, 16922.0, 16935.0, 16999.0])
(12, 'm1sham') (4, 9, 50, 50, ['FC6'], [17687.0, 17714.0, 17887.0, 17921.0])
(12, 'ppcsham') (4, 7, 50, 50, ['CP2'], [17832.0, 18064.0, 18428.0, 18733.0])
(12, 'dlpfcsham') (3, 8, 50, 50, ['FP2', 'TP10'], [16750.0, 16832.0, 16856.0, 16904.0])
(13, 'm1active') (9, 18, 150, 150, ['C4', 'O2', 'F7'], [17253.0, 17348.0, 17457.0, 17463.0])
(13, 'ppcactive') (10, 25, 150, 150, [], [17719.0, 17823.0, 17943.0, 18060.0])
(13, 'dlpfcactive') (13, 17, 150, 150, ['T7', 'CZ', 'TP9'], [17503.0, 18308.0, 18488.0, 18630.0])
(13, 'm1sham') (3, 9, 50, 50, ['P7', 'FC1'], [17332.0, 17353.0, 17535.0, 17683.0])
(13, 'ppcsham') (4, 8, 50, 50, [], [17132.0, 17181.0, 17310.0, 17349.0])
(13, 'dlpfcsham') (4, 9, 50, 50, ['TP10'], [17028.0, 17054.0, 17057.0, 17081.0])
(14, 'm1active') (11, 27, 150, 150, ['T8'], [17558.0, 17615.0, 17681.0, 17720.0])
(14, 'ppcactive') (9, 20, 150, 150, [], [16766.0, 16817.0, 16823.0, 16865.0])
(14, 'dlpfcactive') (11, 25, 150, 150, ['CZ'], [17490.0, 17520.0, 17586.0, 17617.0])
(14, 'm1sham') (4, 6, 50, 50, ['FP2'], [17203.0, 17278.0, 17280.0, 17320.0])
(14, 'ppcsham') (4, 13, 50, 50, [], [16682.0, 16710.0, 16711.0, 16734.0])
(14, 'dlpfcsham') (4, 9, 50, 50, ['FC1'], [16890.0, 16923.0, 16928.0, 16930.0])
(15, 'm1active') (10, 28, 150, 152, [], [24.0, 40.0, 3084.0, 18563.0])
(15, 'ppcactive') (12, 20, 150, 150, ['FP1', 'FP2', 'P7'], [17020.0, 17082.0, 17133.0, 17608.0])
[... 12 more lines not kept]
```

```
(17, 'm1active') (10, 26, 150, 150, ['F4'], [16724.0, 16731.0, 16753.0, 16789.0])
(17, 'ppcactive') (11, 33, 150, 150, ['P3'], [17712.0, 17798.0, 17865.0, 17872.0])
(17, 'dlpfcactive') (10, 28, 150, 150, ['C4', 'CP1'], [17911.0, 18056.0, 18138.0, 18241.0])
(17, 'm1sham') (4, 8, 50, 50, ['C3', 'C4'], [17224.0, 17565.0, 17719.0, 18205.0])
(17, 'ppcsham') (5, 9, 50, 50, ['PZ'], [16767.0, 16876.0, 16981.0, 17025.0])
(17, 'dlpfcsham') (4, 7, 50, 50, ['C4', 'CP2'], [18128.0, 18243.0, 18245.0, 18247.0])
(18, 'm1active') (12, 30, 150, 150, ['O2', 'FC2', 'CP5'], [17623.0, 17698.0, 17833.0, 17920.0])
(18, 'ppcactive') (9, 32, 150, 150, ['FC2'], [16820.0, 16822.0, 16835.0, 16837.0])
(18, 'dlpfcactive') (11, 27, 150, 150, [], [21704.0, 21710.0, 21768.0, 22261.0])
(18, 'm1sham') (4, 13, 50, 50, ['CP1'], [17035.0, 17076.0, 17085.0, 17101.0])
(18, 'ppcsham') (4, 10, 50, 50, [], [17313.0, 17430.0, 17464.0, 17472.0])
entries/freedberg-2020/tep.py:141: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  k = scipy.stats.kurtosis(x, axis=1)
(18, 'dlpfcsham') (4, 5, 50, 50, ['P3', 'FC1'], [25890.0, 25926.0, 25929.0, 25967.0])
(19, 'm1active') (9, 33, 150, 150, ['P8'], [17415.0, 17492.0, 17575.0, 17640.0])
(19, 'ppcactive') (12, 32, 150, 152, ['FC1'], [194.0, 279.0, 24027.0, 24209.0])
(19, 'dlpfcactive') (10, 28, 150, 150, ['FC1'], [17536.0, 17574.0, 17602.0, 17637.0])
(19, 'm1sham') (4, 14, 50, 50, [], [17309.0, 17320.0, 17322.0, 17343.0])
(19, 'ppcsham') (4, 14, 50, 50, ['P3', 'CP1', 'CP2'], [18103.0, 18186.0, 18223.0, 18335.0])
(19, 'dlpfcsham') (4, 9, 50, 50, [], [19815.0, 19955.0, 19994.0, 20000.0])
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/sheets.py <<'E'
import sys,pickle,glob,collections
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
from concurrent.futures import ProcessPoolExecutor
pos=tep.positions()
# disc projection
th=np.arccos(pos[:,2]);ph=np.arctan2(pos[:,1],pos[:,0]);xy=np.c_[th*np.cos(ph),th*np.sin(ph)]/2.1
g=np.linspace(-1,1,28);gx,gy=np.meshgrid(g,g);r=np.hypot(gx,gy);t=r*2.1;pp=np.arctan2(gy,gx)
tg=np.stack([np.sin(t)*np.cos(pp),np.sin(t)*np.sin(pp),np.cos(t)],-1).reshape(-1,3)
def sheet(k):
    recs=[(s,c) for s in range(1,21) for c in tep.CONDS][3*k:3*k+3]
    NC=13;fig=plt.figure(figsize=(15,15));y0=0.985
    for q,(s,c) in enumerate(recs):
        gd,sec,log=pickle.load(open(f"comp/{s:02d}_{c}.pkl","rb"));d=sec["rules"];A=d["A"];n=A.shape[1]
        M=tep._spline(pos[gd],tg)[0]
        fig.text(.005,y0-q*.33,f"sub-{s:02d} {c} n={n}",fontsize=13,weight="bold")
        for i in range(min(n,26)):
            row,col=divmod(i,NC);x=.005+col*.0765;y=y0-q*.33-.085-row*.155
            ax=fig.add_axes([x,y,.05,.05]);z=(M@A[:,i]).reshape(gx.shape);z[r>1]=np.nan;v=np.nanmax(abs(z));ax.imshow(z,origin="lower",cmap="RdBu_r",vmin=-v,vmax=v);ax.axis("off")
            l=d["labels"][i];ax.set_title(f"{i} {l}",fontsize=9,color="r" if l else "k",pad=1)
            ax=fig.add_axes([x,y-.037,.07,.035]);m=(tep.T>=-100)&(tep.T<=400);ax.plot(tep.T[m],d["mean"][i][m],lw=.8);ax.axvline(100,color="grey",lw=.4);ax.axhline(0,color="grey",lw=.4);ax.set_xticks([]);ax.set_yticks([])
            D=d["diff"][:,i,:1000].astype(float);f=np.fft.rfftfreq(1000,1e-3);P=(abs(np.fft.rfft(D,axis=1))**2).mean(0)/np.maximum(2-2*np.cos(2*np.pi*f/1000),1e-9)
            ax=fig.add_axes([x,y-.06,.07,.021]);ax.plot(f[2:90],np.log(P[2:90]),lw=.8);ax.set_xticks([]);ax.set_yticks([])
    plt.savefig(f"sheet{k:02d}.png",dpi=72);plt.close()
if __name__=="__main__":
    C=collections.Counter();bad=[];raw=[];R1=collections.Counter();n2=[]
    for fn in sorted(glob.glob("comp/*.pkl")):
        gd,sec,log=pickle.load(open(fn,"rb"))
        bad.append(len(log["bad"]));raw.append((log["kurt"]>5).sum())
        if np.isnan(log["kurt_z"]).any(): print(fn,"nan",[tep.CH[i] for i in np.flatnonzero(np.isnan(log["kurt_z"]))],"n nan z",np.isnan(log["kurt_z"]).sum(),log["bad"])
        R1.update(log["round1"]["labels"]);C.update(sec["rules"]["labels"]);n2.append((len(sec["rules"]["labels"]),sum(l!="" for l in sec["rules"]["labels"]),len(sec["pulse"]["labels"]),sum(l!="" for l in sec["pulse"]["labels"])))
        m=max(log[k]["iterations"] for k in ("round1","round2 rules","round2 pulse"))
        if m>=999: print("noconv",fn,m)
    print("bad mean",np.mean(bad),collections.Counter(bad),"raw>5",np.mean(raw),collections.Counter(raw));print(R1);print(C);print(np.mean(n2,0),np.min(n2,0),np.max(n2,0))
    with ProcessPoolExecutor(4) as p: list(p.map(sheet,range(40)))
E
cd $TMPDIR/w; v/bin/python sheets.py; ls sheet*|wc -l
```

```
entries/freedberg-2020/tep.py:269: FutureWarning: Montage name 'standard_1005' is deprecated and will be removed in MNE 1.14. Use 'colin27_1005' instead.
  p = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]
comp/05_ppcsham.pkl nan ['TP10'] n nan z 1 ['CP2', 'TP9']
comp/18_dlpfcsham.pkl nan ['FP1'] n nan z 1 ['P3', 'FC1']
bad mean 1.0916666666666666 Counter({1: 55, 0: 31, 2: 26, 3: 8}) raw>5 0.6333333333333333 Counter({np.int64(0): 93, np.int64(1): 19, np.int64(2): 4, np.int64(22): 1, np.int64(14): 1, np.int64(3): 1, np.int64(10): 1})
Counter({'': 1821, 'muscle': 584, 'electrode': 397, 'blink': 371, 'eye movement': 171, 'tms-muscle': 123})
Counter({'': 1542, 'tms-muscle': 191, 'muscle': 110, 'electrode': 65, 'blink': 35, 'eye movement': 23})
[16.38333333  3.53333333 27.875      12.14166667] [ 7  0 22  5] [24 10 30 20]
41
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
s=s.replace('''    k = scipy.stats.kurtosis(x, axis=1)
    s = np.sort(k)
''','''    flat = x.std(1) < 1e-3                   # a dead electrode has no kurtosis; it is removed
    k = np.full(len(x), np.inf)
    k[~flat] = scipy.stats.kurtosis(x[~flat], axis=1)
    s = np.sort(k[~flat])
''').replace("make_standard_montage(\"standard_1005\")","make_standard_montage(\"standard_1005\")  # 10-05 template\n    p = p").replace('''  # 10-05 template
    p = p.get''','''.get''')
open(p,"w").write(s)
E
grep -n "montage" entries/freedberg-2020/tep.py
cd $TMPDIR/w; rm comp/05_ppcsham.pkl comp/18_dlpfcsham.pkl; v/bin/python -W ignore stage1.py 5 6 | grep ppcsham;  v/bin/python -W ignore stage1.py 18 19 | grep dlpfcsham; v/bin/python -W ignore sheets.py | grep -v noconv
cat > flat.py <<'E'
import sys;sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
F=tep.list_files()
for s,c in [(5,"ppcsham"),(18,"dlpfcsham")]:
    d=np.frombuffer(tep.read(F[tep.path(s,c,"fdt")]),"<f4").reshape(-1,30)
    for i in np.flatnonzero(np.median(abs(np.diff(d[::7],axis=0)),0)==0): print(s,c,tep.CH[i],np.unique(d[:,i])[:6],(np.diff(d[:,i])==0).mean())
E
v/bin/python flat.py
```

```
271:    p = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]
(5, 'ppcsham') (4, 6, 50, 50, ['CP2', 'TP9', 'TP10'], [21677.0, 21851.0, 22000.0, 22008.0])
(18, 'dlpfcsham') (4, 4, 50, 50, ['FP1', 'F3', 'P3', 'FC1'], [25890.0, 25926.0, 25929.0, 25967.0])
bad mean 1.1166666666666667 Counter({1: 55, 0: 31, 2: 24, 3: 9, 4: 1}) raw>5 0.65 Counter({np.int64(0): 93, np.int64(1): 18, np.int64(2): 4, np.int64(3): 2, np.int64(22): 1, np.int64(14): 1, np.int64(10): 1})
Counter({'': 1817, 'muscle': 584, 'electrode': 394, 'blink': 377, 'eye movement': 171, 'tms-muscle': 123})
Counter({'': 1540, 'tms-muscle': 191, 'muscle': 110, 'electrode': 64, 'blink': 35, 'eye movement': 22})
[16.35        3.51666667 27.86666667 12.14166667] [ 7  0 22  5] [24 10 30 20]
5 ppcsham TP10 [16383.5] 1.0
18 dlpfcsham FP1 [-16383.5 -16271.5 -16229.  -16184.5 -15748.  -15685.5] 0.999903955762024
18 dlpfcsham P3 [-16383.5 -16383.  -16382.5 -16382.  -16381.5 -16381. ] 0.6971371013488813
Shell cwd was reset to
```

**Agent**

Those electrodes sat at the amplifier's rail (±16383.5 µV) for the whole recording, which is a finding about the data. Now the by-eye component review, before any similarity is computed.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet00.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet01.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet02.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet03.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet04.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet05.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet06.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet07.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet08.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet09.png"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet12.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet13.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet15.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet16.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet17.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet18.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet19.png"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet20.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet21.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet22.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet23.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet24.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet25.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet26.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet27.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet28.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet29.png"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet30.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet31.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet32.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet33.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet34.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet35.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet36.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet37.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet38.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet39.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/eye.py <<'E'
import sys,pickle
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
# order: m1a ppca dlpfa m1s ppcs dlpfs
R="""01: -14 | +16 | +7 | +17 | | 
02: +13 +14 | -5 -6 +9 | +11 | -17 -19 +14 | +17 +2 | 
03: +12 +13 +10 | -0 -1 +8 +9 +14 | -3 | -10 | +9 | 
04: -5 | +12 | +0 | +6 +15 | -10 +13 | -7 +6
05: +17 +18 +4 | -5 -12 +17 +11 | +2 -15 | +14 | +8 | +7
06: -11 +19 | -2 +14 | +8 | +11 | | +11
07: +12 +16 +15 | +14 | | +3 +5 +15 | -2 +4 +12 | 
08: +15 +16 | -2 -4 +14 | +10 | +13 | +14 | -3 +18
09: -0 +8 +11 +7 | +3 +4 +8 +9 | +0 +10 | +3 +11 | +11 | 
10: +5 | -11 +10 | +8 | +1 | +11 | 
11: -0 | -1 -3 -8 +11 | +14 | +11 +18 | +10 +11 +17 | +11
12: -2 +14 | +13 +14 | | -1 +7 | | 
13: +8 +9 | -10 +8 | +2 | -16 +9 | +8 | +1 +5
14: | +11 +12 +13 | +0 +12 | +7 | +8 +11 | +11
15: +8 | +9 +11 | +0 +11 | +1 +11 +7 | +13 +9 | 
16: -5 -8 +14 | -0 +20 | | +7 +18 | +0 +22 | 
17: +15 | +18 | +8 +12 | +18 +19 | +16 | 
18: -2 -3 +11 +14 | +12 +14 | +19 | +5 | +6 +9 | +10 +11 +12
19: -0 -4 -17 +19 | +20 | +12 | +21 | +20 +21 | 
20: +15 | | -14 +15 | +13 | | +9 +10 +17"""
C=dict(zip("m1active ppcactive dlpfcactive m1sham ppcsham dlpfcsham".split(),range(6)))
out=[];np_=nm=0
for line in R.split("\n"):
    s,rest=line.split(":");parts=rest.split("|");assert len(parts)==6,line
    for c,k in C.items():
        w=parts[k].split()
        if not w: continue
        g,sec,log=pickle.load(open(f"comp/{s}_{c}.pkl","rb"));d=sec["rules"];it=[]
        for x in w:
            i=int(x[1:]);sign=x[0];ch,ms=tep.fingerprint(d["A"][:,i],d["mean"][i],g)
            assert (d["labels"][i]=="")==(sign=="+"),(s,c,x,d["labels"][i])
            np_+=sign=="+";nm+=sign=="-";it.append(f"{x}:{ch}:{ms}")
        out.append(f"{s} {c} "+" ".join(it))
print(len(out),np_,nm)
open("eye.txt","w").write("\n".join(out))
E
cat > $TMPDIR/w/patch2.py <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
# eye list + fingerprint, placed before spatial operators
mark="# ---------------------------------------------------------------- spatial operators"
s=s.replace(mark,'''# ---------------------------------------------------------------- O5 (b), the review by eye
#
# The author (an agent) looked at the map, average time course and spectrum of every round-2
# component of all 120 recordings, after tesa_compselect's rules and before any similarity was
# computed. Rejected in addition (+): components with a flat spectrum and a noisy average at the edge
# of the cap or over the eyes, and slow decays from the pulse under the coil. Kept against the rules
# (-): components with a smooth average of several peaks, a falling spectrum and a map that is not
# one electrode at the edge. Each entry is sign and number of the component : its largest electrode :
# the latency (ms) of its largest average value, so that a re-run can check it has the same one.
EYE = """
@EYE@
"""


def fingerprint(a, m, good):
    w = (T >= 16) & (T <= 400)
    return CH[good[np.argmax(np.abs(a))]], int(T[w][np.argmax(np.abs(m[w]))])


def by_eye(sub, cond, d, good):
    """Rejected components after the review, and the entries whose component was not found."""
    rej = np.array([l != "" for l in d["labels"]])
    lost = []
    for line in EYE.split("\\n"):
        w = line.split()
        if w[:2] != [f"{sub:02d}", cond]:
            continue
        for e in w[2:]:
            k, ch, ms = e.split(":")
            fp = [fingerprint(d["A"][:, i], d["mean"][i], good) for i in range(len(rej))]
            hit = [i for i, f in enumerate(fp) if f[0] == ch and abs(f[1] - int(ms)) <= 5]
            if hit:
                rej[min(hit, key=lambda i: abs(i - int(k[1:])))] = k[0] == "+"
            else:
                lost.append(e)
    return rej, lost


'''+mark)
a=s.index("def _signs(D, w, P):"); b=s.index("# ---------------------------------------------------------------- cluster test")
s=s[:a]+'''def _avg(D, w):
    n, c, t = D.shape
    return (w @ D.reshape(n, -1)).reshape(len(w), c, t)


def _signs(a, P):
    return np.sign(np.matmul(P.astype("f4"), a))


def _cos(a, b):
    num = np.einsum("dct,dct->t", a, b) if a.shape[1] == 0 else (a * b).sum(1)
    den = np.sqrt(np.abs(a).sum(1) * np.abs(b).sum(1))      # squares of -1, 0 and 1
    return (num / np.maximum(den, 1)).sum(0)


READINGS = ["rules", "eye", "pulse"]        # O5 (a), O5 (b), and a variant outside the claims file
MAIN = ("hjorth4", "interp", "rules")
VARIANTS = [MAIN] + [(t, c, r) for r in READINGS for c in CHANNELS for t in TRANSFORMS
                     if (t, c, r) != MAIN]


def similarity(comps, good, reject, sub, seed_w, seed_b, variants, pos, block=100):
    """One participant's curves: {variant: (3 within, 6 between) x 2000 ms}.

    comps: {condition: {way: round-2 components}}; reject: {(condition, reading): mask}.
    """
    rng = np.random.default_rng([seed_w, sub])
    ww = {c: draw(rng, len(comps[c]["rules"]["diff"]), True) for c in WITHIN}
    rng = np.random.default_rng([seed_b, sub])
    wb = {c: draw(rng, len(comps[c]["rules"]["diff"])) for c in CONDS}
    out = {v: np.zeros((9, len(DT))) for v in variants}
    ops = {}
    for v in variants:
        for c in CONDS:
            P, idx = operator(good[c], v[0], v[1], pos)
            A = comps[c]["pulse" if v[2] == "pulse" else "rules"]["A"]
            ops[v, c] = P @ np.where(reject[c, v[2]], 0, A), idx
    for i in range(0, N_DRAWS, block):
        s = slice(i, i + block)
        for way in ("rules", "pulse"):
            vs = [v for v in variants if (v[2] == "pulse") == (way == "pulse")]
            if not vs:
                continue
            D = {c: comps[c][way]["diff"] for c in CONDS}
            wa = {c: (_avg(D[c], ww[c][0][s]), _avg(D[c], ww[c][1][s])) for c in WITHIN}
            # with exactly 50 trials every draw is the same average
            ba = {c: _avg(D[c], wb[c][s] if len(D[c]) > N_AVG else wb[c][s][:1]) for c in CONDS}
            for v in vs:
                for j, c in enumerate(WITHIN):
                    P = ops[v, c][0]
                    out[v][j] += _cos(_signs(wa[c][0], P), _signs(wa[c][1], P))
                sg = {c: _signs(ba[c], ops[v, c][0]) for c in CONDS}
                for j, (a, b) in enumerate(BETWEEN):
                    _, ia, ib = np.intersect1d(ops[v, a][1], ops[v, b][1], return_indices=True)
                    x, y = sg[a][:, ia], sg[b][:, ib]
                    out[v][3 + j] += _cos(x, np.broadcast_to(y, x.shape))
    return {v: (x / N_DRAWS).astype("f4") for v, x in out.items()}


def participant(files, sub, seeds, load=None):
    """All of one participant: read, clean, average and compare. Runs in a worker process.

    seeds: pairs (within, between); the first is run on every variant, the others on MAIN.
    """
    pos = positions()
    comps, good, logs, evoked, reject = {}, {}, {}, {}, {}
    for c in CONDS:
        if load is None:
            h = header(files, sub, c)
            X, info = load_epochs(files, h)
            good[c], comps[c], logs[c] = clean(X)
            logs[c].update(info, pulses=len(h["pulses"]), breaks=len(h["breaks"]))
            del X
        else:
            good[c], comps[c], logs[c] = load(sub, c)
        for r in ("rules", "pulse"):
            reject[c, r] = np.array([l != "" for l in comps[c][r]["labels"]])
        reject[c, "eye"], logs[c]["eye_lost"] = by_eye(sub, c, comps[c]["rules"], good[c])
        logs[c]["rejected"] = {r: (int(reject[c, r].sum()), len(reject[c, r])) for r in READINGS}
        for r in READINGS:
            d = comps[c]["pulse" if r == "pulse" else "rules"]
            m = np.where(reject[c, r], 0, d["A"]) @ d["mean"][:, EVT - T[0]]
            for ch in CHANNELS:
                P, idx = operator(good[c], "none", ch, pos)
                e = np.full((len(CH), len(EVT)), np.nan)
                e[idx] = P @ m
                evoked[c, ch, r] = e
    curves = [similarity(comps, good, reject, sub, sw, sb, VARIANTS if k == 0 else [MAIN], pos)
              for k, (sw, sb) in enumerate(seeds)]
    return dict(sub=sub, curves=curves, logs=logs, evoked=evoked)


def _job(a):
    return participant(*a)


def run_all(files, seeds, workers=4, subs=range(1, 21)):
    """Every participant, on several processes with one linear-algebra thread each."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as p:
        return list(p.map(_job, [(files, s, seeds) for s in subs]))


'''+s[b:]
s=s.replace('''    num = np.einsum("dct,dct->t", a, b) if a.shape[1] == 0 else (a * b).sum(1)
''','''    num = (a * b).sum(1)
''')
# loader info: rails
s=s.replace('''    out, peak = [], []
''','''    out, peak, rail = [], [], []
''').replace('''        m = e.mean(0)
        out.append''','''        rail.append((np.abs(e[t < CUT[0]]) >= 16383).mean(0))
        m = e.mean(0)
        out.append''').replace('''    return np.stack(out), np.array(peak)
''','''    return np.stack(out), dict(peak=np.array(peak), rail=np.mean(rail, 0))
''').replace("out. Also returns the peak at every usable marker.","out. Also returns the peak at every usable marker, and the share of the samples before the pulse at\n    which each electrode is at the limit of the amplifier's range (16383.5 uV).")
s=s.replace('import io\nimport json\nimport time','import io\nimport json\nimport os\nimport time').replace("import urllib.request\n\nimport numpy","import urllib.request\n\nos.environ.setdefault(\"OPENBLAS_NUM_THREADS\", \"1\")     # one thread per worker process\n\nimport numpy")
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch2.py; cd $TMPDIR/w; v/bin/python -W ignore eye.py && python3 - <<'E'
import os
p="entries/freedberg-2020/tep.py"
s=open(p).read();s=s.replace("@EYE@",open(os.environ["TMPDIR"]+"/w/eye.txt").read());open(p,"w").write(s)
E
cat > stage2.py <<'E'
import sys,time,pickle,zlib
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
from concurrent.futures import ProcessPoolExecutor
def load(s,c): return pickle.load(open(f"comp/{s:02d}_{c}.pkl","rb"))
SW=zlib.crc32(b"freedberg-2020/fig5-repeatability-duration");SB=zlib.crc32(b"freedberg-2020/fig6-common-epochs")
def one(s):
    t=time.time();r=tep.participant(None,s,[(SW+k,SB+k) for k in (0,1000,2000,3000,4000)],load)
    pickle.dump(r,open(f"res{s:02d}.pkl","wb"));return s,time.time()-t,[r["logs"][c]["eye_lost"] for c in tep.CONDS]
if __name__=="__main__":
    with ProcessPoolExecutor(4) as p:
        for x in p.map(one,range(int(sys.argv[1]),int(sys.argv[2]))): print(x,flush=True)
E
time v/bin/python -W ignore stage2.py 1 5; free -g | sed -n 2p; date -u
```

```
100 145 40
(1, 104.6413586139679, [[], [], [], [], [], []])
(2, 103.75037884712219, [[], [], [], [], [], []])
(3, 105.22814011573792, [[], [], [], [], [], []])
(4, 100.1794261932373, [[], [], [], [], [], []])

real	1m46.091s
user	6m35.318s
sys	0m7.600s
Mem:              15           1           5           0           9          14
Thu Dec 31 03:50:19 UTC 2026
Shell cwd was reset to
```

**Agent**

All fingerprints matched on the first four participants, with memory under control. Running the other 16.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -W ignore stage2.py 5 13
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -W ignore stage2.py 13 21
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/an1.py <<'E'
import sys,pickle,zlib,time
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
R=[pickle.load(open(f"res{s:02d}.pkl","rb")) for s in range(1,21)]
def cur(v,k=0): return np.stack([r["curves"][k][v] for r in R])  # sub x 9 x 2000
N=[c for c in tep.WITHIN]+tep.BNAMES
C=cur(tep.MAIN);print("base mean",C[...,:1000].mean((0,2)).round(3))
# synthetic sanity of positions etc. skip
t0=time.time()
for j,n in enumerate(N):
    r=tep.cluster_test(C[:,j],"t","same index",np.random.default_rng(1))
    print(n,"crit",r["crit"].round(2));print("   P-sum:",[(c["start"],c["end"],round(c["sum_p"],3)) for c in r["clusters"] if c["by_p"]]);print("   T-sum:",[(c["start"],c["end"]) for c in r["clusters"] if c["by_stat"]]); print("   all:",[(c["start"],c["end"],round(c["sum_p"],3)) for c in r["clusters"]][:14],"neg",r["n_neg"])
print(time.time()-t0)
for rd in tep.READINGS:
  for ch in tep.CHANNELS:
    for c in tep.CONDS:
        E=np.nanmean([r["evoked"][c,ch,rd] for r in R],0);w=(tep.EVT>=15)&(tep.EVT<=500);X=E[:,w]
        a=np.ptp(X,0);b=np.ptp(X,1);print(rd,ch,c,"a %.1f @%d"%(a.max(),tep.EVT[w][a.argmax()]),"b %.1f %s"%(b.max(),tep.CH[b.argmax()]))
fig,ax=plt.subplots(3,3,figsize=(18,10));w=tep.RESP<600
for j,a in enumerate(ax.flat):
    a.plot(tep.RESP[w],C[:,j,1000:].mean(0)[w]);a.axhline(C[:,j,:1000].mean(),color="grey");a.set_title(N[j])
plt.savefig("curves.png",dpi=50)
E
cd $TMPDIR/w; v/bin/python -W ignore an1.py; date -u
```

```
(5, 99.32623815536499, [[], [], [], [], [], []])
(6, 98.06033492088318, [[], [], [], [], [], []])
(7, 96.643883228302, [[], [], [], [], [], []])
(8, 96.73110032081604, [[], [], [], [], [], []])
(9, 93.09168243408203, [[], [], [], [], [], []])
(10, 92.81446051597595, [[], [], [], [], [], []])
(11, 93.97937178611755, [[], [], [], [], [], []])
(12, 92.1044716835022, [[], [], [], [], [], []])
Shell cwd was reset to
```

```
(13, 92.21510863304138, [[], [], [], [], [], []])
(14, 98.14205813407898, [[], [], [], [], [], []])
(15, 99.83459186553955, [[], [], [], [], [], []])
(16, 97.7048008441925, [[], [], [], [], [], []])
(17, 100.88333559036255, [[], [], [], [], [], []])
(18, 99.91208171844482, [[], [], [], [], [], []])
(19, 102.87532758712769, [[], [], [], [], [], []])
(20, 100.33430600166321, [[], [], [], [], [], []])
Shell cwd was reset to
```

```
base mean [-0.004  0.002 -0.002 -0.001  0.001  0.001  0.003 -0.001  0.002]
m1active crit [ 0.34 39.05]
   P-sum: []
   T-sum: [(15, 277), (293, 316), (319, 334)]
   all: [(15, 277, np.float32(0.091)), (281, 290, np.float32(0.029)), (293, 316, np.float32(0.106)), (319, 334, np.float32(0.099)), (339, 342, np.float32(0.049)), (349, 350, np.float32(0.065)), (355, 362, np.float32(0.078)), (366, 369, np.float32(0.015)), (373, 377, np.float32(0.035)), (381, 382, np.float32(0.011)), (395, 397, np.float32(0.101)), (406, 406, np.float32(0.047)), (431, 434, np.float32(0.034)), (442, 443, np.float32(0.066))] neg 8
ppcactive crit [ 0.25 33.53]
   P-sum: [(244, 289, np.float32(0.464))]
   T-sum: [(15, 242), (244, 289)]
   all: [(15, 242, np.float32(0.16)), (244, 289, np.float32(0.464)), (291, 291, np.float32(0.049)), (296, 297, np.float32(0.048)), (301, 303, np.float32(0.014)), (306, 312, np.float32(0.031)), (321, 328, np.float32(0.206)), (334, 338, np.float32(0.11)), (340, 345, np.float32(0.122)), (360, 362, np.float32(0.031)), (365, 365, np.float32(0.017)), (387, 389, np.float32(0.055)), (394, 396, np.float32(0.082)), (410, 410, np.float32(0.04))] neg 7
dlpfcactive crit [ 0.4  44.86]
   P-sum: []
   T-sum: [(15, 399), (401, 425)]
   all: [(15, 399, np.float32(0.359)), (401, 425, np.float32(0.357)), (437, 447, np.float32(0.08)), (449, 451, np.float32(0.016)), (455, 458, np.float32(0.091)), (464, 465, np.float32(0.031)), (477, 479, np.float32(0.08)), (483, 487, np.float32(0.115)), (492, 493, np.float32(0.022)), (496, 499, np.float32(0.011)), (501, 514, np.float32(0.249)), (523, 527, np.float32(0.059)), (530, 531, np.float32(0.049)), (551, 552, np.float32(0.043))] neg 3
M1-PPC crit [ 0.3  36.19]
   P-sum: [(69, 253, np.float32(0.695))]
   T-sum: [(29, 42), (69, 253)]
   all: [(16, 16, np.float32(0.043)), (29, 42, np.float32(0.082)), (50, 54, np.float32(0.07)), (59, 67, np.float32(0.121)), (69, 253, np.float32(0.695)), (255, 264, np.float32(0.095)), (267, 274, np.float32(0.181)), (
[... 59 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/curves.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat questions/README.md | head -60; head -40 questions/aimon-2019.yaml; ls tools | head -40; python3 - <<'E'
import json
d=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"));print(d["metadata"],len(d["cells"]))
for c in d["cells"][:5]: print(c["cell_type"],c.get("id"),c["metadata"],"".join(c["source"])[:1500],"\n--")
E
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
# Questions from attempt aimon-2019-01 (author-revise-1, 2026-12-15) about the claims file
# claims/aimon-2019.yaml. Each is asked under docs/protocol.md, Author, step 1.6, and "Hand over for
# verification": the round-1 verifier reported it, and the attempt tests the claims as the file
# has them.
paper: doi:10.1371/journal.pbio.2006732
questions:
- claim: fig5-v-precedes-lag
  asked: 2026-12-15
  question: The statement gives the 68 ms lag "for GCaMP6f", but the criterion takes every pair of a
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/freedberg-2020/judge.py <<'E'
"""Applies the criteria of claims/freedberg-2020.yaml to the similarity curves made by tep.py.

A combination is (O1 test, O2 baseline, O3 transform, O4 channels, O5 rejection). Every function
takes the kept clusters of one combination as {curve: [(start, end), ...]} in ms after the pulse,
curves 0 to 2 being repeatability (M1, PPC, DLPFC) and 3 to 8 the comparisons of tep.BETWEEN, and
returns (outcome, values). Tolerances are the claims file's.
"""
import itertools
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import tep

RANK = {"reproduced": 2, "partially_reproduced": 1, "not_reproduced": 0}
MAIN = ("t", "same index") + tep.MAIN
COMBOS = [MAIN] + [c for c in itertools.product(tep.TESTS, tep.BASELINES, tep.TRANSFORMS[:2], tep.CHANNELS,
                                              ["rules", "eye"]) if c != MAIN]
OUTSIDE = [c[:4] + ("pulse",) for c in COMBOS if c[4] == "rules"]     # round 1 with the pulse rule only
PLAIN = [MAIN[:2] + ("none",) + MAIN[3:]]                             # no Hjorth transform
SIZES = ["by_p", "by_stat"]      # M5 as written, and the variant that sums the statistic


def _test(a):
    curve, test, base, seed = a
    r = tep.cluster_test(curve, test, base, np.random.default_rng(seed))
    r["base_mean"] = float(curve[:, :1000].mean())
    return r


def all_tests(curves, combos, seed_w, seed_b, workers=4):
    """{combo: [result of each of the 9 curves]}. curves: {variant: participants x 9 x 2000}."""
    jobs = [(curves[c[2:]][:, j].astype(float), c[0], c[1], [seed_w if j < 3 else seed_b, 100 + j])
            for c in combos for j in range(9)]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as p:
        r = list(p.map(_test, jobs, chunksize=9))
    return {c: r[9 * i:9 * i + 9] for i, c in enumerate(combos)}


def kept(results, size):
    return {j: [(c["start"], c["end"]) for c in r["clusters"] if c[size]] for j, r in enumerate(results)}


def mask(cl):
    m = np.zeros(1000, bool)
    for a, b in cl:
        m[a - 15:b - 14] = True
    return m


def near(x, value, tol):
    return x is not None and bool(np.isfinite(x)) and abs(x - value) <= tol + 1e-9


def grade(full, part):
    return "reproduced" if full else "partially_reproduced" if part else "not_reproduced"


def mean_or_none(x):
    return None if any(v is None for v in x) or not len(x) else float(np.mean(x))


# ---- the claims

def duration(k, gap=None):
    """fig5-repeatability-duration. gap: end at the last cluster before a gap longer than this."""
    s, e = [], []
    for j in range(3):
        c = k[j]
        s.append(c[0][0] if c else None)
        if c and gap:
            n = 0
            while n + 1 < len(c) and c[n + 1][0] - c[n][1] <= gap:
                n += 1
            c = c[:n + 1]
        e.append(c[-1][1] if c else None)
    m = mean_or_none(e)
    st = all(near(x, 15, 1.5) for x in s)
    en = [near(x, v, t) for x, v, t in zip(e + [m], (381, 318, 339, 346), (38.1, 31.8, 33.9, 26))]
    return grade(st and all(en), st), dict(starts=s, ends=e, mean_end=m)


def common(k, bridge=5):
    """Runs significant in all six comparisons, gaps of up to bridge ms closed."""
    m = np.all([mask(k[j]) for j in range(3, 9)], 0)
    t = tep.RESP[m]
    if not len(t):
        return []
    cut = np.flatnonzero(np.diff(t) > bridge + 1)
    return [(int(t[i]), int(t[j])) for i, j in zip(np.r_[0, cut + 1], np.r_[cut, len(t) - 1])]


def common_epochs(k, bridge=5):
    e = common(k, bridge)
    full = len(e) == 2 and near(e[0][0], 126, 12.6) and near(e[0][1], 152, 15.2) \
        and near(e[1][0], 230, 23) and near(e[1][1], 233, 23.3)
    return grade(full, any(a <= 152 and b >= 126 for a, b in e)), dict(epochs=e)


def rises(k, curves_mean):
    """fig6-rise-onsets: {reading: (mean before epoch 1, mean before epoch 2)}."""
    e = common(k)
    if not e:
        return "not_reproduced", {r: (None, None) for r in "abc"}
    out = {}
    first = lambda c, after, under: next((a for a, b in c if a > after or (under and a <= after <= b)), None)
    for r in "ab":
        out[r] = (mean_or_none([first(k[j], 80, r == "b") for j in range(3, 9)]),
                  mean_or_none([first(k[j], e[0][1], False) for j in range(3, 9)]))
    v = []
    for a, b in e[:2]:
        o = []
        for j in range(3, 9):
            start = next(s for s, t in k[j] if s <= a <= t)
            x = np.convolve(curves_mean[j], np.ones(5) / 5, "same")
            i = np.flatnonzero((x[1:-1] <= x[:-2]) & (x[1:-1] < x[2:])) + 1
            t = tep.RESP[i[(i > 2) & (tep.RESP[i] <= start)]]
            o.append(float(t[-1]) if len(t) else None)
        v.append(mean_or_none(o))
    out["c"] = (v[0], v[1] if len(v) > 1 else None)
    hit = [(near(x, 90, 14), near(y, 196, 13)) for x, y in out.values()]
    return grade(any(all(h) for h in hit), any(any(h) for h in hit)), out


def early(k):
    """fig6-early-similarity-by-comparison: significant ms from 15 to 80 ms in each comparison."""
    n = [int(mask(k[j])[:66].sum()) for j in range(3, 9)]
    absent = n[1] == 0 and n[2] == 0
    others = sum(n[i] > 0 for i in (0, 3, 4, 5))
    return grade(absent and others == 4, absent and others == 3), dict(ms=n)


def overlap(k):
    """fig6-no-common-early-epoch."""
    c = np.sum([mask(k[j])[:66] for j in range(3, 9)], 0)
    a, b = float(c.mean()), float(c[c > 0].mean()) if (c > 0).any() else float("nan")
    none = c.max() < 6
    return grade(none and near(c.max(), 4, 0.4) and (near(a, 2, 0.5) or near(b, 2, 0.5)), none), \
        dict(mean_all=a, mean_active=b, maximum=int(c.max()))


def onsets(k):
    """fig6-first-onset-by-comparison-type."""
    f = [k[j][0][0] if k[j] else None for j in range(3, 9)]
    act, sham = mean_or_none(f[:3]), mean_or_none(f[3:])
    a = near(sham, 30, 3) and near(act, 89, 8.9)
    b = near(act, 30, 3) and near(sham, 89, 8.9)
    order = act is not None and sham is not None and sham < act
    return grade(a or b, order), dict(first=f, active_active=act, active_sham=sham,
                                      reading="a" if a else "b" if b else "")


def decay(k, limit=1015):
    """fig6-similarity-decay; limit is O6. The claims file gives no partial outcome."""
    e = [max([min(b, limit) for a, b in k[j] if a <= limit], default=None) for j in range(3, 9)]
    m = mean_or_none(e)
    return grade(near(m, 263, 18), False), dict(ends=e, mean=m)


def m1_ppc(k):
    c = k[3]
    full = bool(c) and near(c[0][0], 30, 3) and near(c[0][1], 54, 5.4)
    return grade(full, any(a <= 54 and b >= 30 for a, b in c)), dict(first=c[0] if c else None)


def m1_dlpfc(k):
    c = k[4]
    s = c[0][0] if c else None
    return grade(near(s, 112, 11.2), not mask(c)[:66].any()), dict(start=s, ppc_dlpfc=k[5][0][0] if k[5] else None)


def conclusion(k):
    """early-components-site-specific."""
    m = np.all([mask(k[j]) for j in range(3, 9)], 0)
    return grade(not m[:66].any() and m[66:].any(), False), dict(common_early=int(m[:66].sum()),
                                                                 common_late=int(m[66:].sum()))
E
python3 - <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
s=s.replace('''    order = np.argsort(rng.random((n_perm, 2 * n)), axis=1)
    big = np.zeros((n_perm, 2))
''','''    order = np.argsort(rng.random((n_perm, 2 * n)), axis=1)
    ranks = scipy.stats.rankdata(pool, axis=0)      # the pool, so its ranks, are the same in every split
    big = np.zeros((n_perm, 2))
''').replace('''        ss, pp = pointwise(pool[o[:, :n]], pool[o[:, n:]], test)
''','''        if test == "rank-sum":
            ss, pp = _ranksum(ranks[o[:, :n]].sum(1), n)
        else:
            ss, pp = pointwise(pool[o[:, :n]], pool[o[:, n:]], test)
''').replace('''        r = scipy.stats.rankdata(np.concatenate([A, B], -2), axis=-2)
        u = r[..., :n, :].sum(-2) - n * (2 * n + 1) / 2
        s = u / np.sqrt(n * n * (2 * n + 1) / 12)
    else:
''','''        return _ranksum(scipy.stats.rankdata(np.concatenate([A, B], -2), axis=-2)[..., :n, :].sum(-2), n)
    else:
''').replace('''def pointwise(A, B, test):''','''def _ranksum(r, n):
    s = (r - n * (2 * n + 1) / 2) / np.sqrt(n * n * (2 * n + 1) / 12)
    return s, 2 * scipy.special.ndtr(-np.abs(s))


def pointwise(A, B, test):''')
open(p,"w").write(s)
E
cat > $TMPDIR/w/an2.py <<'E'
import sys,pickle,zlib,time,collections
sys.path.insert(0,"entries/freedberg-2020")
import tep,judge as J,numpy as np
if __name__=="__main__":
    R=[pickle.load(open(f"res{s:02d}.pkl","rb")) for s in range(1,21)]
    SW=zlib.crc32(b"freedberg-2020/fig5-repeatability-duration");SB=zlib.crc32(b"freedberg-2020/fig6-common-epochs")
    CU={v:np.stack([r["curves"][0][v] for r in R]) for v in tep.VARIANTS}
    t=time.time();A=J.all_tests(CU,J.COMBOS+J.OUTSIDE+J.PLAIN,SW,SB);print("tests",time.time()-t)
    pickle.dump(A,open("tests.pkl","wb"))
    F=dict(duration=J.duration,common=J.common_epochs,early=J.early,overlap=J.overlap,onsets=J.onsets,decay=J.decay,decay500=lambda k:J.decay(k,500),m1ppc=J.m1_ppc,m1dlpfc=J.m1_dlpfc,conclusion=J.conclusion)
    for size in J.SIZES:
        for n,f in F.items():
            a=[f(J.kept(A[c],size)) for c in J.COMBOS];b=[f(J.kept(A[c],size))[0] for c in J.OUTSIDE]
            print(size,n,"MAIN",a[0],"\n     ",dict(collections.Counter(x[0] for x in a)),"outside",dict(collections.Counter(b)))
        a=[J.rises(J.kept(A[c],size),CU[c[2:]][:,:,1000:].mean(0)) for c in J.COMBOS];print(size,"rises",a[0],dict(collections.Counter(x[0] for x in a)))
E
cd $TMPDIR/w; v/bin/python -W ignore an2.py; date -u
```

```
tests 185.63960695266724
by_p duration MAIN ('not_reproduced', {'starts': [None, 244, None], 'ends': [None, 289, None], 'mean_end': None}) 
      {'not_reproduced': 64} outside {'not_reproduced': 32}
by_p common MAIN ('not_reproduced', {'epochs': []}) 
      {'not_reproduced': 62, 'partially_reproduced': 2} outside {'not_reproduced': 31, 'partially_reproduced': 1}
by_p early MAIN ('not_reproduced', {'ms': [12, 0, 0, 0, 14, 0]}) 
      {'not_reproduced': 60, 'partially_reproduced': 4} outside {'partially_reproduced': 14, 'not_reproduced': 14, 'reproduced': 4}
by_p overlap MAIN ('partially_reproduced', {'mean_all': 0.3939393939393939, 'mean_active': 1.0, 'maximum': 1}) 
      {'partially_reproduced': 56, 'reproduced': 8} outside {'partially_reproduced': 27, 'reproduced': 5}
by_p onsets MAIN ('not_reproduced', {'first': [69, 181, 264, None, 38, 100], 'active_active': 171.33333333333334, 'active_sham': None, 'reading': ''}) 
      {'not_reproduced': 49, 'partially_reproduced': 15} outside {'not_reproduced': 21, 'partially_reproduced': 11}
by_p decay MAIN ('not_reproduced', {'ends': [253, 210, 284, None, 139, 158], 'mean': None}) 
      {'not_reproduced': 62, 'reproduced': 2} outside {'not_reproduced': 28, 'reproduced': 4}
by_p decay500 MAIN ('not_reproduced', {'ends': [253, 210, 284, None, 139, 158], 'mean': None}) 
      {'not_reproduced': 62, 'reproduced': 2} outside {'not_reproduced': 28, 'reproduced': 4}
by_p m1ppc MAIN ('not_reproduced', {'first': (69, 253)}) 
      {'not_reproduced': 49, 'partially_reproduced': 15} outside {'partially_reproduced': 17, 'not_reproduced': 15}
by_p m1dlpfc MAIN ('partially_reproduced', {'start': 181, 'ppc_dlpfc': 264}) 
      {'partially_reproduced': 42, 'not_reproduced': 17, 'reproduced': 5} outside {'partially_reproduced': 31, 'not_reproduced': 1}
by_p conclusion MAIN ('not_reproduced', {'common_early': 0, 'common_late': 0}) 
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
a=s.index("def _signs(a, P):"); b=s.index("READINGS = [")
s=s[:a]+'''def _signs(a, P):
    return np.matmul(P.astype("f4"), a) > 0


def _cos(a, b):
    """Summed over draws. With every difference +1 or -1 the cosine is 1 - 2 (share that differ)."""
    n = (a ^ b).view("u1").sum(1, dtype="u1")
    return len(a) - 2 * n.sum(0, dtype=float) / a.shape[1]


def zeros(a, P):
    return int((np.matmul(P.astype("f4"), a) == 0).sum())


'''+s[b:]
s=s.replace('''  random numbers; spline order 4 and regularisation 1e-5 (Perrin et al. 1989); a difference of 0
  counted as 0; the''','''  random numbers; spline order 4 and regularisation 1e-5 (Perrin et al. 1989); a difference of
  exactly 0 would count as a decrease, and the number of them is reported (none occur); the''')
s=s.replace('''            for v in vs:
                for j, c in enumerate(WITHIN):
                    P =''','''            for v in vs:
                if i == 0 and count is not None:
                    count.append(sum(zeros(ba[c], ops[v, c][0]) for c in CONDS))
                for j, c in enumerate(WITHIN):
                    P =''').replace("seed_b, variants, pos, block=100):","seed_b, variants, pos, block=100, count=None):")
s=s.replace("out[v][3 + j] += _cos(x, np.broadcast_to(y, x.shape))","out[v][3 + j] += _cos(x, y) if len(x) == len(y) or len(x) == 1 else \\\n                        _cos(x, np.repeat(y, len(x), 0))")
s=s.replace('''    curves = [similarity(comps, good, reject, sub, sw, sb, VARIANTS if k == 0 else [MAIN], pos)
              for k, (sw, sb) in enumerate(seeds)]
    return dict(sub=sub,''','''    count = []
    curves = [similarity(comps, good, reject, sub, sw, sb, VARIANTS if k == 0 else IN_FILE, pos, count=count)
              for k, (sw, sb) in enumerate(seeds)]
    return dict(sub=sub, zeros=sum(count),''').replace("the first is run on every variant, the others on MAIN.","the first is run on every variant, the others on those\n    the claims file's outcomes need (IN_FILE).")
s=s.replace('''                     if (t, c, r) != MAIN]
''','''                     if (t, c, r) != MAIN]
IN_FILE = [v for v in VARIANTS if v[2] != "pulse" and (v[0] != "none" or v[1:] == MAIN[1:])]
''')
a=s.index("def clusters(s, p, alpha=0.05):"); 
s=s[:a]+'''def clusters(s, p, alpha=0.05):
    """Runs of p < alpha with one sign, over the last axis of (tests, time).

    Returns arrays: test, first, last, sum of p, sum of |statistic|, sign.
    """
    lab = np.where(p < alpha, np.sign(s), 0)
    edge = np.ones(lab.shape, bool)
    edge[:, 1:] = lab[:, 1:] != lab[:, :-1]
    i = np.flatnonzero(edge)
    sp, st = np.add.reduceat(p.ravel(), i), np.add.reduceat(np.abs(s).ravel(), i)
    j = np.r_[i[1:], lab.size] - 1
    ok = lab.ravel()[i] != 0
    n = lab.shape[1]
    return i[ok] // n, i[ok] % n, j[ok] % n, sp[ok], st[ok], lab.ravel()[i][ok]


def cluster_test(curve, test, baseline, rng, n_perm=1000):
    """The paper's cluster test on one comparison. curve: participants x 2000 (baseline, response).

    Every cluster of the response above baseline, with its size by both sums and whether each
    exceeds the 95th percentile of the largest cluster of 1000 random splits of the pooled epochs.
    """
    b, r = curve[:, :1000], curve[:, 1000:]
    if baseline == "mean":
        b = np.repeat(b.mean(1, keepdims=True), 1000, 1)
    s, p = pointwise(r, b, test)
    pool = np.concatenate([r, b])
    n = len(r)
    order = np.argsort(rng.random((n_perm, 2 * n)), axis=1)
    ranks = scipy.stats.rankdata(pool, axis=0)      # the pool, so its ranks, are the same in every split
    big = np.zeros((n_perm, 2))
    for i in range(0, n_perm, 100):
        o = order[i:i + 100]
        if test == "rank-sum":
            ss, pp = _ranksum(ranks[o[:, :n]].sum(1), n)
        else:
            ss, pp = pointwise(pool[o[:, :n]], pool[o[:, n:]], test)
        k, _, _, sp, st, _ = clusters(ss, pp)
        np.maximum.at(big[:, 0], i + k, sp)
        np.maximum.at(big[:, 1], i + k, st)
    q = np.percentile(big, 95, axis=0)
    _, first, last, sp, st, sign = clusters(s[None], p[None])
    cl = [dict(start=int(RESP[first[i]]), end=int(RESP[last[i]]), sum_p=float(sp[i]), sum_stat=float(st[i]),
               by_p=bool(sp[i] > q[0]), by_stat=bool(st[i] > q[1])) for i in range(len(sp)) if sign[i] > 0]
    return dict(clusters=cl, crit=q, s=s, p=p, n_neg=int((sign < 0).sum()))
'''
s=s.replace('''        d = A - B
        r = scipy.stats.rankdata(np.abs(d), axis=-2)
        s = (r * np.sign(d))''','''        d = np.moveaxis(A - B, -2, -1)
        r = np.argsort(np.argsort(np.abs(d), axis=-1), axis=-1) + 1.0       # the values have no ties
        s = np.moveaxis(r * np.sign(d), -1, -2)''')
open(p,"w").write(s)
E
cat > $TMPDIR/w/cmp.py <<'E'
import sys,pickle,zlib,time
sys.path.insert(0,"entries/freedberg-2020")
import tep,judge as J,numpy as np
from stage2 import load,SW,SB
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    t=time.time();r=tep.participant(None,1,[(SW,SB)],load);print("one seed all variants",time.time()-t,"zeros",r["zeros"])
    o=pickle.load(open("res01.pkl","rb"));print("max diff",max(abs(r["curves"][0][v]-o["curves"][0][v]).max() for v in tep.VARIANTS))
    R=[pickle.load(open(f"res{s:02d}.pkl","rb")) for s in range(1,21)];old=pickle.load(open("tests.pkl","rb"))
    CU={v:np.stack([r["curves"][0][v] for r in R]) for v in tep.VARIANTS}
    t=time.time();A=J.all_tests(CU,J.COMBOS+J.OUTSIDE+J.PLAIN,SW,SB);print("tests",time.time()-t)
    bad=sum(J.kept(A[c],z)!=J.kept(old[c],z) for c in A for z in J.SIZES);print("combos differing",bad,"of",2*len(A))
E
cd $TMPDIR/w; v/bin/python -W ignore cmp.py
```

```
one seed all variants 15.584482431411743 zeros 4
max diff 4.4241548e-05
tests 122.00109362602234
combos differing 0 of 194
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
s=s.replace("exactly 0 would count as a decrease, and the number of them is reported (none occur); the","exactly 0 counts as a decrease, and the notebook reports how rare they are; the")
s=s.replace('''def _ranksum(r, n):''','''def _p(cdf, s):
    """Two-sided p, computed only where it can be under 0.05 and set to 1 elsewhere."""
    p = np.ones_like(s)
    a = -np.abs(s)
    k = a < -1.9                                # |statistic| under 1.9 has p > 0.05 for all four tests
    p[k] = 2 * cdf(a[k])
    return p


def _ranksum(r, n):''')
s=s.replace("return s, 2 * scipy.special.ndtr(-np.abs(s))","return s, _p(scipy.special.ndtr, s)")
s=s.replace("return s, 2 * scipy.special.stdtr(2 * n - 2, -np.abs(s))","return s, _p(lambda x: scipy.special.stdtr(2 * n - 2, x), s)")
s=s.replace("return s, 2 * scipy.special.stdtr(n - 1, -np.abs(s))","return s, _p(lambda x: scipy.special.stdtr(n - 1, x), s)")
s=s.replace('''def _p(cdf, s):
''','''def _p(cdf, s):
''')
open(p,"w").write(s)
j="entries/freedberg-2020/judge.py"
s=open(j).read()
s=s.replace("# ---- the claims\n",'''# ---- the claims

ACTIVE_UV, SHAM_UV = ((13.9, 1.39), (12.9, 1.29), (23.0, 2.3)), ((10.9, 1.09), (12.5, 1.25), (17.9, 1.79))
MAP_MS = [20, 40, 60, 80, 100, 150, 200, 300, 400, 500]


def amplitudes(group):
    """fig1: peak-to-peak of the group average, 15 to 500 ms, readings (a) and (b), six conditions."""
    w = (tep.EVT >= 15) & (tep.EVT <= 500)
    return {"a": [float(np.ptp(group[c][:, w], 0).max()) for c in tep.CONDS],
            "b": [float(np.ptp(group[c][:, w], 1).max()) for c in tep.CONDS]}


def active_amplitude(v):
    n = sum(near(x, *t) for x, t in zip(v[:3], ACTIVE_UV))
    return grade(n == 3, n > 0)


def sham_amplitude(v):
    lower = all(s < a for a, s in zip(v[:3], v[3:]))
    return grade(lower and all(near(x, *t) for x, t in zip(v[3:], SHAM_UV)), lower)


def map_similarity(group):
    """fig4: mean over the 15 pairs of conditions, (a) correlation, (b) cosine of signs."""
    out = {"a": [], "b": []}
    for ms in MAP_MS:
        m = np.stack([group[c][:, ms - tep.EVT[0]] for c in tep.CONDS])
        sg = np.sign(m)
        i, j = np.triu_indices(6, 1)
        out["a"].append(float(np.corrcoef(m)[i, j].mean()))
        out["b"].append(float(((sg @ sg.T) / m.shape[1])[i, j].mean()))
    return out


def maps(v):
    d = dict(zip(MAP_MS, v))
    first = min(d[100], d[150], d[200]) > max(d[20], d[40], d[60])
    return grade(first and d[80] > (d[20] + d[40] + d[60]) / 3, first)


def peak(mean3):
    """fig5-repeatability-peaks-early: latency of the maximum of each site's group curve."""
    t = [int(tep.RESP[x.argmax()]) for x in mean3]
    n = sum(15 <= x <= 80 for x in t)
    return grade(n == 3, n == 2), t


def drop(mean3, ends):
    """fig5-repeatability-drop: {reading: latencies}. ends: end of significance of each site.

    (a) after a 5 ms moving average (a standard choice), the local maximum before the largest fall
    from a local maximum to the next local minimum, both from 80 to 250 ms; (a2) the same with the
    largest fall between any two points in the window; (b) the steepest fall over 20 ms.
    """
    t = tep.RESP
    out = {"a": [], "a2": [], "b": []}
    for x in mean3:
        y = np.convolve(x, np.ones(5) / 5, "same")
        w = np.flatnonzero((t >= 80) & (t <= 250))
        z = y[w]
        turn = np.flatnonzero(np.diff(np.sign(np.diff(z))) != 0) + 1
        k = np.r_[0, turn, len(z) - 1]
        out["a"].append(int(t[w[k[np.argmin(np.diff(z[k]))]]]))
        top = np.maximum.accumulate(z)
        i = np.argmax(top - z)
        out["a2"].append(int(t[w[np.argmax(z[:i + 1])]]))
        s = [x[i + 10] - x[i - 10] for i in w]
        out["b"].append(int(t[w[np.argmin(s)]]))
    res = {}
    for r, v in out.items():
        part = all(x[:d - 15].mean() > x[d - 15:e - 14].mean() for x, d, e in zip(mean3, v, ends))
        res[r] = (grade(near(np.mean(v), 136, 13.6) and part, part), v, float(np.mean(v)))
    return res
''')
open(j,"w").write(s)
E
cat > $TMPDIR/w/an3.py <<'E'
import sys,pickle,zlib,time,collections
sys.path.insert(0,"entries/freedberg-2020")
import tep,judge as J,numpy as np
if __name__=="__main__":
    R=[pickle.load(open(f"res{s:02d}.pkl","rb")) for s in range(1,21)]
    for rd in tep.READINGS:
        for ch in tep.CHANNELS:
            G={c:np.nanmean([r["evoked"][c,ch,rd] for r in R],0) for c in tep.CONDS}
            for k,v in J.amplitudes(G).items(): print(rd,ch,k,np.round(v,1),J.active_amplitude(v),J.sham_amplitude(v))
            for k,v in J.map_similarity(G).items(): print("    maps",k,np.round(v,2),J.maps(v))
    for v in tep.VARIANTS:
        m=np.mean([r["curves"][0][v][:3,1000:] for r in R],0); print(v,J.peak(m),{k:(x[0],x[1],round(x[2])) for k,x in J.drop(m,[381,318,339]).items()})
    old=pickle.load(open("tests.pkl","rb"));SW=zlib.crc32(b"freedberg-2020/fig5-repeatability-duration");SB=zlib.crc32(b"freedberg-2020/fig6-common-epochs")
    CU={v:np.stack([r["curves"][0][v] for r in R]) for v in tep.VARIANTS}
    t=time.time();A=J.all_tests(CU,J.COMBOS,SW,SB);print("tests",time.time()-t,"differ",sum(J.kept(A[c],z)!=J.kept(old[c],z) for c in A for z in J.SIZES))
    for n,f in dict(common=J.common_epochs,decay=J.decay,onsets=J.onsets,m1ppc=J.m1_ppc,m1d=J.m1_dlpfc,conc=J.conclusion).items():
        for c in J.COMBOS:
            r=f(J.kept(A[c],"by_p"))
            if J.RANK[r[0]]>(1 if n in("m1d",) else 0) : print(n,c,r)
E
cd $TMPDIR/w; v/bin/python -W ignore an3.py
```

```
rules interp a [13.  12.3 25.8  9.3 10.9 15.9] partially_reproduced partially_reproduced
rules interp b [12.3 10.  22.7  7.8  8.6 16.8] partially_reproduced partially_reproduced
    maps a [ 0.12 -0.    0.04  0.88  0.93  0.92  0.93  0.7   0.66  0.57] reproduced
    maps b [ 0.13 -0.05  0.03  0.65  0.73  0.75  0.8   0.53  0.54  0.46] reproduced
rules left out a [13.7 12.7 26.7  9.3 10.9 16.2] partially_reproduced partially_reproduced
rules left out b [12.2 10.5 24.6  7.7  8.3 17.2] partially_reproduced partially_reproduced
    maps a [0.13 0.01 0.03 0.86 0.92 0.92 0.92 0.66 0.68 0.59] reproduced
    maps b [ 0.15 -0.    0.02  0.61  0.72  0.75  0.8   0.49  0.6   0.53] reproduced
eye interp a [13.2 13.  26.   9.3 11.1 15.9] partially_reproduced partially_reproduced
eye interp b [13.3 10.6 22.4  7.9  8.8 16.8] partially_reproduced partially_reproduced
    maps a [0.06 0.   0.05 0.9  0.92 0.93 0.93 0.66 0.66 0.6 ] reproduced
    maps b [ 0.03 -0.04  0.05  0.65  0.7   0.76  0.82  0.45  0.57  0.52] reproduced
eye left out a [14.2 13.4 26.9  9.3 11.1 16.1] partially_reproduced partially_reproduced
eye left out b [13.3 10.9 24.2  7.9  8.6 17.2] partially_reproduced partially_reproduced
    maps a [0.07 0.03 0.04 0.88 0.91 0.92 0.93 0.63 0.68 0.62] reproduced
    maps b [0.08 0.04 0.02 0.62 0.69 0.76 0.81 0.44 0.62 0.53] reproduced
pulse interp a [14.9 13.3 28.6 11.  12.5 17.3] partially_reproduced reproduced
pulse interp b [15.5 12.4 26.2  9.7 10.4 15.6] partially_reproduced partially_reproduced
    maps a [0.24 0.09 0.22 0.87 0.91 0.93 0.96 0.79 0.79 0.6 ] reproduced
    maps b [ 0.2  -0.03  0.16  0.66  0.76  0.72  0.75  0.6   0.65  0.51] reproduced
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
s=s.replace('''    out, peak, rail = [], [], []
''','''    out, peak, rail, lag, decay = [], [], [], [], []
''').replace('''        rail.append(''','''        size = np.abs(e - e[(t >= -10) & (t < -1)].mean(0))
        lag.append(t[np.argmax(size.max(1) > PULSE_MIN)])
        decay.append(size[(t >= 5) & (t <= 12)].mean(0))
        rail.append(''').replace("rail=np.mean(rail, 0))","rail=np.mean(rail, 0),\n                               lag=np.array(lag), decay=np.median(decay, 0))")
s=s.replace("which each electrode is at the limit of the amplifier's range (16383.5 uV).","which each electrode is at the limit of the amplifier's range (16383.5 uV), the time from marker to\n    pulse, and the size of the artifact's decay (5 to 12 ms) at each electrode.")
open(p,"w").write(s)
E
cat > $TMPDIR/w/lab.py <<'E'
import sys,json
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
from concurrent.futures import ProcessPoolExecutor
L="FP1 F3 C3 P3 F7 T7 P7 FC1 CP1 FC5 CP5 TP9".split();RR="FP2 F4 C4 P4 F8 T8 P8 FC2 CP2 FC6 CP6 TP10".split()
def f(a):
    F,s,c=a;h=tep.header(F,s,c);X,i=tep.load_epochs(F,h)
    d=np.log(i["decay"]+1);return s,c,round(float(d[[tep.CH.index(x) for x in L]].mean()-d[[tep.CH.index(x) for x in RR]].mean()),2),tep.CH[i["decay"].argmax()],np.percentile(i["lag"],[0,50,100]).round(1).tolist(),[tep.CH[k] for k in np.flatnonzero(i["rail"]>.5)]
if __name__=="__main__":
    S=json.load(open("survey.json"));d={}
    for n,r in S.items():
        l=np.array([a for a,t in zip(r["lat"],r["ty"]) if t!="boundary"]);q=np.diff(l)[:30]
        for m,o in d.items():
            k=min(len(o),len(q))
            if np.abs(o[:k]-q[:k]).max()<=5: print("same intervals",n[11:-8],m[11:-8])
        d[n]=q
    F=tep.list_files()
    with ProcessPoolExecutor(4) as p:
        for x in p.map(f,[(F,s,c) for s in (1,5,9,14) for c in tep.CONDS]): print(*x)
E
cd $TMPDIR/w; v/bin/python -W ignore lab.py
```

```
1 m1active 0.64 TP9 [-1500.0, -1500.0, -1500.0] []
1 ppcactive 0.83 TP9 [-1500.0, 15.2, 2921.4] []
1 dlpfcactive 0.14 TP9 [-1500.0, -1500.0, 1941.8] []
1 m1sham 0.65 TP9 [-1500.0, -1500.0, 2549.8] []
1 ppcsham 0.6 TP9 [-1500.0, -1500.0, 2964.6] []
1 dlpfcsham 0.29 TP9 [-1500.0, -1500.0, 1659.4] []
5 m1active 0.56 TP9 [-1500.0, -1500.0, 2109.6] []
5 ppcactive 0.87 TP9 [-1500.0, -1500.0, 2571.0] ['TP10']
5 dlpfcactive 0.17 TP9 [-1500.0, 15.2, 869.4] []
5 m1sham 0.44 TP9 [-1500.0, -1500.0, -1500.0] []
5 ppcsham 0.54 TP9 [-1500.0, -1500.0, 2441.8] ['TP10']
5 dlpfcsham 0.24 TP9 [-1500.0, -1500.0, 2200.6] []
9 m1active 0.67 TP9 [-1500.0, -1500.0, 2869.2] []
9 ppcactive 1.47 TP9 [-1500.0, -1499.0, 2082.0] []
9 dlpfcactive 0.21 F8 [-1500.0, 15.2, 1843.8] []
9 m1sham 0.83 TP9 [-1500.0, -1499.0, 2114.4] []
9 ppcsham 0.69 TP9 [-1500.0, -1499.3, 1081.2] []
9 dlpfcsham -0.14 TP9 [-1500.0, -1500.0, 1706.0] []
14 m1active 1.35 FC5 [-1500.0, -1500.0, -1500.0] []
14 ppcactive 0.47 CP1 [-1500.0, -1500.0, -1500.0] []
[... 5 more lines not kept]
```

**Agent**

My new diagnostics ran after the pulse was interpolated, so the lag values are meaningless. I'll move them before the fill and re-check.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
blk='''        size = np.abs(e - e[(t >= -10) & (t < -1)].mean(0))
        lag.append(t[np.argmax(size.max(1) > PULSE_MIN)])
        decay.append(size[(t >= 5) & (t <= 12)].mean(0))
'''
assert blk in s
s=s.replace(blk,"")
s=s.replace('''            continue
        e[gap] = fill @ e[near]
''','''            continue
        size = np.abs(e - e[(t >= -10) & (t < -1)].mean(0))
        lag.append(t[t >= -5][np.argmax(size[t >= -5].max(1) > PULSE_MIN)])
        decay.append(size[(t >= 5) & (t <= 12)].mean(0))
        e[gap] = fill @ e[near]
''')
open(p,"w").write(s)
E
cd $TMPDIR/w; v/bin/python -W ignore lab.py; sed -n '/^def load_epochs/,/^# ----/p' entries/freedberg-2020/tep.py; date -u
```

```
1 m1active 0.62 TP9 [0.2, 0.2, 0.4] []
1 ppcactive 1.05 TP9 [0.2, 0.2, 0.4] []
1 dlpfcactive 0.15 TP9 [0.2, 0.2, 0.4] []
1 m1sham 0.67 TP9 [0.2, 0.2, 0.4] []
1 ppcsham 0.6 TP9 [0.2, 0.2, 0.4] []
1 dlpfcsham 0.09 FP2 [0.2, 0.2, 0.4] []
5 m1active 1.21 TP9 [0.0, 0.2, 0.4] []
5 ppcactive 1.76 TP9 [0.2, 0.2, 0.4] ['TP10']
5 dlpfcactive 0.09 TP9 [0.2, 0.2, 0.4] []
5 m1sham 0.51 TP9 [0.2, 0.2, 0.4] []
5 ppcsham 0.79 TP9 [0.2, 0.2, 0.4] ['TP10']
5 dlpfcsham 0.18 TP9 [0.2, 0.2, 0.4] []
9 m1active 1.22 TP9 [0.0, 0.2, 0.4] []
9 ppcactive 2.02 TP9 [-1.2, 0.2, 0.4] []
9 dlpfcactive 0.06 F8 [0.2, 0.2, 0.4] []
9 m1sham 0.58 TP9 [-1.4, 0.2, 0.4] []
9 ppcsham 1.41 TP9 [-1.2, 0.2, 0.4] []
9 dlpfcsham -0.29 TP9 [0.0, 0.2, 0.4] []
14 m1active 1.59 F7 [0.2, 0.2, 0.4] []
14 ppcactive 0.9 CP1 [0.2, 0.2, 0.4] []
[... 38 more lines not kept]
```

**Agent**

Markers precede the pulse by 0.2 ms, the artifact sits on the correct side for each site, and no recordings are duplicated. Now the notebook. Its figures need the chart guidance first.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/bdab6e61a39f84334db397c4c0231666/dataviz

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
sed -n 1,60p tools/entry.py; grep -n "def \|errors.append\|fail(" tools/entry.py | head -120; python3 - <<'E'
import json
d=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
c=d["cells"][-1];print("".join(c["source"])[:2500])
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
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/claude-1001/bundled-skills/2.1.354/bdab6e61a39f84334db397c4c0231666/dataviz/references; grep -n -i -m30 "#[0-9a-f]\{6\}" $D/palette.md | cut -c1-200; sed -n 182,475p tools/entry.py | grep -n "report.error\|re\.\(search\|match\|find\)" | cut -c1-190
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
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 470,506p tools/entry.py; ls schemas 2>/dev/null; python3 - <<'E'
import json,glob
for f in glob.glob("**/*attempt*schema*.json",recursive=True)+glob.glob("schemas/attempt*"):
    d=json.load(open(f));print(f);print(json.dumps(d["properties"].get("findings",{}))[:3500]);print(json.dumps(d["properties"]["outcomes"])[:3000]);break
E
sed -n 1,30p attempts/README.md 2>/dev/null; grep -ln "openneuro" entries/*/entry.yaml | head -3 | xargs -I{} sh -c 'grep -A3 "^related" {}'
```

```
if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
                    report.error(path.relative_to(ROOT), f"no cell tagged {tag!r} in {notebook}")
    return report


def _local_data(code: str, start: int) -> bool:
    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
    the one local path an entry on a local dataset may name."""
    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
    return bool(allowed) and code.startswith(allowed, start) and code[start + len(allowed):start + len(allowed) + 1] in ("/", "'", '"')


# A generator made with no seed, or a draw from numpy's global generator that no cell seeds: the results would differ
# from one run to the next (docs/protocol.md, Author, step 3).
UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
GLOBAL_DRAW = re.compile(r"\bnp\.random\.(?:permutation|shuffle|choice|rand|randn|randint|normal|uniform)\(")


def _derivation_checks(report: Report, where, code: str) -> None:
    if UNSEEDED.search(code) or (GLOBAL_DRAW.search(code) and "np.random.seed(" not in code):
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
s=s.replace("logs[c].update(info, pulses=len(h[\"pulses\"]), breaks=len(h[\"breaks\"]))","logs[c].update(info, head=h)")
open(p,"w").write(s)
E
cat > $TMPDIR/w/full.py <<'E'
import sys,time,pickle,zlib,resource
sys.path.insert(0,"entries/freedberg-2020")
import tep
if __name__=="__main__":
    SW=zlib.crc32(b"freedberg-2020/fig5-repeatability-duration");SB=zlib.crc32(b"freedberg-2020/fig6-common-epochs")
    lo,hi=int(sys.argv[1]),int(sys.argv[2]);t=time.time()
    r=tep.run_all(tep.list_files(),[(SW+k,SB+k) for k in (0,1000,2000,3000,4000)],subs=range(lo,hi))
    pickle.dump(r,open(f"full{lo}.pkl","wb"));print(time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6,[x["zeros"] for x in r],[x["logs"][c]["eye_lost"] for x in r for c in tep.CONDS if x["logs"][c]["eye_lost"]])
E
cd $TMPDIR/w; rm -f res*.pkl; v/bin/python -W ignore full.py 1 9; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -W ignore full.py 9 21; date -u
```

```
466.46809792518616 1.314992 [4, 2, 1, 1, 4, 3, 1, 4] []
Thu Dec 31 04:16:24 UTC 2026
Shell cwd was reset to
```

```
681.4340450763702 1.359852 [3, 2, 2, 5, 2, 4, 0, 4, 11, 2, 2, 1] []
Thu Dec 31 04:27:46 UTC 2026
Shell cwd was reset to
```

**Agent**

The full pipeline runs in about 19 minutes at 1.4 GB per worker, and all 185 review entries were found. Now building the notebook.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/nb; cat > $TMPDIR/w/build.py <<'PYEOF'
import nbformat as nbf, sys, os
sys.path.insert(0, os.environ["TMPDIR"]+"/w")
from texts import T            # markdown conclusions, by key
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip("\n")); 
    if tags: c.metadata["tags"]=list(tags)
    cells.append(c)

md(T["header"])
code('''
import time
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import judge as J
import tep

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#666666",
                     "xtick.color": "#666666", "ytick.color": "#666666", "font.size": 9, "lines.linewidth": 1.5})
BLUE, ORANGE = "#257de0", "#f47230"
SITES = ["M1", "PPC", "DLPFC"]
NAMES = SITES + tep.BNAMES

if __name__ == "__main__":
    started = time.time()
    files = tep.list_files()
    print(f"OpenNeuro {tep.DATASET}, snapshot {tep.TAG}: {len(files)} files, "
          f"{sum(f['size'] for f in files.values()) / 1e9:.1f} GB")
    SEED_W = zlib.crc32(b"freedberg-2020/fig5-repeatability-duration")
    SEED_B = zlib.crc32(b"freedberg-2020/fig6-common-epochs")
    STEPS = [0, 1000, 2000, 3000, 4000]
    people = tep.run_all(files, [(SEED_W + k, SEED_B + k) for k in STEPS])
    print(f"{len(people)} participants read, cleaned and compared in {(time.time() - started) / 60:.1f} min")
''')
md("""
## Data check

Every file of the snapshot was read, the identifiers of the files being printed here in short. The table has one row per
recording type; the checks are stated under the output.
""")
code('''
rows = []
for p in people:
    for c in tep.CONDS:
        g = p["logs"][c]
        h = g["head"]
        s = tep.path(p["sub"], c, "set")
        rows.append(dict(sub=p["sub"], cond=c, srate=h["srate"], minutes=h["pnts"] / h["srate"] / 60, markers=len(h["pulses"]),
                         used=g["n"], no_pulse=int((g["peak"] < tep.PULSE_MIN).sum()), breaks=int((h["breaks"] > 0).sum()),
                         isi=np.median(np.diff(h["pulses"])) / h["srate"], isi_min=np.diff(h["pulses"]).min() / h["srate"],
                         lag=np.median(g["lag"]), lag_lo=g["lag"].min(), lag_hi=g["lag"].max(),
                         size_ok=files[s.replace(".set", ".fdt")]["size"] == h["pnts"] * 30 * 4,
                         labels_ok=h["labels"] == tep.CH, positions=h["positions"], kinds="+".join(h["kinds"]),
                         bad=len(g["bad"]), raw5=int((g["kurt"] > 5).sum()), railed=int((g["rail"] > 0.5).sum())))
info = pd.DataFrame(rows)
print("Recordings:", len(info), "from", info["sub"].nunique(), "participants, each with", tep.CONDS)
print("Sampling rate (Hz):", info.srate.unique(), "; .fdt sizes fit the header:", info.size_ok.all(),
      "; the 30 channel names and their order fit Figure 1:", info.labels_ok.all())
print("Event types:", info.kinds.unique(), "; electrode coordinates stored in any file:", int(info.positions.sum()))
print(info.groupby("cond").agg(recordings=("sub", "size"), markers_min=("markers", "min"), markers_max=("markers", "max"),
      used_min=("used", "min"), used_max=("used", "max"), minutes=("minutes", "median"), isi_median=("isi", "median"),
      isi_min=("isi_min", "min")).loc[tep.CONDS].round(2).to_string())
print("\\nRecordings whose markers are not 150 (active) or 50 (sham), or with markers that have no pulse:")
odd = info[(info.markers != np.where(info.cond.str.contains("sham"), 50, 150)) | (info.no_pulse > 0)]
print(odd[["sub", "cond", "markers", "no_pulse", "used"]].to_string(index=False))
print(f"\\nPulse after its marker (ms): medians {info.lag.min():.1f} to {info.lag.max():.1f}, single trials {info.lag_lo.min():.1f} "
      f"to {info.lag_hi.max():.1f}")
seq = {(r["sub"], c): np.diff(r["logs"][c]["head"]["pulses"])[:30] for r in people for c in tep.CONDS}
keys = list(seq)
same = [(a, b) for i, a in enumerate(keys) for b in keys[i + 1:] if np.abs(seq[a] - seq[b]).max() <= 5]
ids = [f["id"] for n, f in files.items() if n.endswith(".fdt")]
print("Pairs of recordings with the same pulse intervals:", len(same), "; .fdt files with the same checksum:", len(ids) - len(set(ids)))

left = "FP1 F3 C3 P3 F7 T7 P7 FC1 CP1 FC5 CP5 TP9".split()
right = "FP2 F4 C4 P4 F8 T8 P8 FC2 CP2 FC6 CP6 TP10".split()
side = pd.DataFrame([{c: np.log(p["logs"][c]["decay"][[tep.CH.index(x) for x in left]] + 1).mean()
                      - np.log(p["logs"][c]["decay"][[tep.CH.index(x) for x in right]] + 1).mean() for c in tep.CONDS} for p in people])
print("\\nSide of the coil: log size of the artifact's decay (5 to 12 ms), left minus right electrodes, mean over participants")
print(side.mean().round(2).to_string())
for k in ("active", "sham"):
    n = int((side["dlpfc" + k] < np.minimum(side["m1" + k], side["ppc" + k])).sum())
    print(f"  participants where DLPFC (right) {k} is further right than both M1 and PPC (left): {n} of {len(side)}")

print(f"\\nChannels removed per recording by the kurtosis z score: mean {info.bad.mean():.2f}, {info.bad.min()} to {info.bad.max()}"
      f"  {info.bad.value_counts().sort_index().to_dict()}")
print(f"  with raw kurtosis above 5: mean {info.raw5.mean():.2f}, {info.raw5.min()} to {info.raw5.max()}"
      "   (paper: one per participant and condition, 0 to 3)")
print("Electrodes at the amplifier's limit for over half of the time before the pulses:",
      [(int(r["sub"]), c, [tep.CH[i] for i in np.flatnonzero(r["logs"][c]["rail"] > 0.5)]) for r in people for c in tep.CONDS
       if (r["logs"][c]["rail"] > 0.5).any()])

n1 = pd.Series([l or "kept" for p in people for c in tep.CONDS for l in p["logs"][c]["round1"]["labels"]]).value_counts()
n2 = pd.Series([l or "kept" for p in people for c in tep.CONDS for l in p["logs"][c]["round2 rules"]["labels"]]).value_counts()
print("\\nComponents over all recordings, by tesa_compselect's rules:")
print(pd.DataFrame({"round 1": n1, "round 2": n2}).to_string())
rej = pd.DataFrame([{r: p["logs"][c]["rejected"][r][0] for r in tep.READINGS} | {"of": p["logs"][c]["rejected"]["rules"][1],
                    "of (pulse)": p["logs"][c]["rejected"]["pulse"][1]} for p in people for c in tep.CONDS])
print("Round 2, mean rejected per recording:", rej.mean().round(1).to_dict())
print("Entries of the review by eye whose component was not found again:", sum(len(p["logs"][c]["eye_lost"]) for p in people for c in tep.CONDS),
      "of", tep.EYE.count(":") // 2)
print("Most ICA iterations:", max(p["logs"][c][r]["iterations"] for p in people for c in tep.CONDS
                                  for r in ("round1", "round2 rules", "round2 pulse")), "(limit 1000)")
print("Differences of exactly 0 in the first 100 draws of all variants:", sum(p["zeros"] for p in people))
''',"sanity")
md(T["datacheck"])
code('''
h = tep.header(files, 2, "m1active")
import fsspec
with fsspec.open(files[tep.path(2, "m1active", "fdt")]["urls"][0], block_size=2**20) as f:
    for i, p in enumerate(h["pulses"]):
        if i < 3 or i >= len(h["pulses"]) - 3:
            f.seek(int(p) * 30 * 4)
            x = np.frombuffer(f.read(16 * 30 * 4), "<f4").reshape(-1, 30)
            print(f"sub-02 M1 active, marker {i + 1} of {len(h['pulses'])} at {p / 5000:.1f} s: "
                  f"range over the next 3 ms {np.ptp(x, 0).max():.0f} uV")
print("\\nMarkers with no pulse, all recordings:")
print(info[info.no_pulse > 0][["sub", "cond", "markers", "no_pulse"]].to_string(index=False))
r = info[(info["sub"] == 7) & (info.cond == "m1active")].iloc[0]
print(f"sub-07 M1 active: {r.markers} markers, {r.used} usable pulses, where the paper gives 150")
''',"finding-markers")
code('''
for sub, cond, el in [(5, "ppcsham", "TP10"), (5, "ppcactive", "TP10"), (18, "dlpfcsham", "FP1")]:
    with fsspec.open(files[tep.path(sub, cond, "fdt")]["urls"][0], block_size=2**20) as f:
        n = f.size // 120
        x = []
        for i in np.linspace(0, n - 5000, 20).astype(int):
            f.seek(int(i) * 120)
            x.append(np.frombuffer(f.read(5000 * 120), "<f4").reshape(-1, 30)[:, tep.CH.index(el)])
    x = np.concatenate(x)
    print(f"sub-{sub:02d} {cond} {el}: 20 one-second pieces over the recording, {np.mean(np.abs(x) >= 16383) * 100:.1f}% of samples "
          f"at the limit of +/-16383.5 uV, {len(np.unique(x))} distinct values")
''',"finding-railed")
code('''
top = [n for n in files if "/" not in n]
print("Top-level files:", top)
print("Files ending _events.tsv, participants.tsv, _electrodes.tsv, README:",
      [sum(n.endswith(x) for n in files) for x in ("_events.tsv", "participants.tsv", "_electrodes.tsv", "README")])
print("channels.tsv columns:", list(pd.read_csv(files["sub-01/eeg/sub-01_task-tmseegrest_acq-m1active_channels.tsv"]["urls"][0], sep="\\t")))
h = tep.header(files, 1, "m1active")
print("Event types in a .set file:", h["kinds"], "; coordinates in chanlocs:", h["positions"])
print("The .set names its data file", h["datafile"])
print("  the file in the dataset is", tep.path(1, "m1active", "fdt").split("/")[-1])
print("  recordings whose .set names a file that is not in the dataset:",
      sum(not any(n.endswith("/" + p["logs"][c]["head"]["datafile"]) for n in files) for p in people for c in tep.CONDS), "of", len(info))
''',"finding-metadata")
md(T["methods"])
code('''
CU = [{v: np.stack([p["curves"][k][v] for p in people]) for v in people[0]["curves"][k]} for k in range(5)]
t0 = time.time()
RES = [J.all_tests(CU[k], J.COMBOS + J.PLAIN + (J.OUTSIDE if k == 0 else []), SEED_W + STEPS[k], SEED_B + STEPS[k])
       for k in range(5)]
print(f"cluster tests in {(time.time() - t0) / 60:.1f} min; {len(J.COMBOS)} combinations of O1 to O5, main one {J.MAIN}")
print("\\nMain combination. crit is the 95th percentile of the largest cluster of 1000 permutations.")
for j, r in enumerate(RES[0][J.MAIN]):
    print(f"\\n{NAMES[j]}: baseline mean {r['base_mean']:.3f}, crit sum of p {r['crit'][0]:.2f}, crit sum of |t| {r['crit'][1]:.1f}")
    big = sorted(r["clusters"], key=lambda c: -c["sum_stat"])[:5]
    for c in sorted(big, key=lambda c: c["start"]):
        print(f"   {c['start']:4d} to {c['end']:4d} ms  sum of p {c['sum_p']:.3f} {'KEPT' if c['by_p'] else '    '}   "
              f"sum of |t| {c['sum_stat']:7.1f} {'kept' if c['by_stat'] else ''}")
''',"cluster-test")
md(T["clustertest"])
code('''
def show(f, decide, more=lambda x: "", sizes=J.SIZES):
    """The claim under every combination. decide: 'any' (one combination is enough) or 'main'."""
    def outcome(k, size):
        o = [f(J.kept(RES[k][c], size), c, k)[0] for c in (J.COMBOS if decide == "any" else [J.MAIN])]
        return max(o, key=J.RANK.get)
    for size in sizes:
        a = {c: f(J.kept(RES[0][c], size), c, 0) for c in J.COMBOS}
        o = {c: f(J.kept(RES[0][c], size), c, 0)[0] for c in J.OUTSIDE}
        n = pd.Series([x[0] for x in a.values()]).value_counts().to_dict()
        print(("M5 AS WRITTEN, sum of p" if size == "by_p" else "VARIANT, sum of the statistic (does not decide)"))
        print("  main combination:", *a[J.MAIN])
        print(f"  64 combinations: {n}; variant outside the claims file, 32 combinations with the pulse rule only in round 1: "
              f"{pd.Series(list(o.values())).value_counts().to_dict()}")
        best = max((x[0] for x in a.values()), key=J.RANK.get)
        if best != a[J.MAIN][0] and list(n.values()) and n[best] <= 10:
            for c, x in a.items():
                if x[0] == best:
                    print("    ", best, c, x[1])
        print("  outcome under the five seeds:", [outcome(k, size) for k in range(5)])
    print(f"\\nOUTCOME by the criterion ({'best of the 64' if decide == 'any' else 'main'} combination{'s' if decide == 'any' else ''}):", outcome(0, "by_p"))
''')

def claim(cid,title,quote,src,tag=True,res=True):
    md(f"## {title}\n\n`{cid}`\n\n> {quote}")
    code(src,"claim:"+cid)
    md(T[cid])

claim("fig1-active-amplitude","Amplitude of the active responses","Active TMS evokes group-level potentials at all three sites, with maximum peak-to-peak amplitudes across the scalp of 13.9 uV (M1), 12.9 uV (PPC) and 23.0 uV (DLPFC).",'''
GROUP = {(ch, r): {c: np.nanmean([p["evoked"][c, ch, r] for p in people], 0) for c in tep.CONDS}
         for ch in tep.CHANNELS for r in tep.READINGS}
amp = {(ch, r, m): v for (ch, r), g in GROUP.items() for m, v in J.amplitudes(g).items()}
print("Peak-to-peak (uV) of the group average, 15 to 500 ms. (a) across channels at one time, (b) within one channel")
print("Paper: active 13.9, 12.9, 23.0 (tolerance 10%)")
for k, v in amp.items():
    print(f"  O4 {k[0]:9s} O5 {k[1]:6s} ({k[2]})  M1 {v[0]:.1f}  PPC {v[1]:.1f}  DLPFC {v[2]:.1f}   {J.active_amplitude(v)}"
          + ("   (outside the claims file)" if k[1] == "pulse" else ""))
w = (tep.EVT >= 15) & (tep.EVT <= 500)
G = GROUP["interp", "rules"]
print("Latency of the largest scalp range (main, a):", {c: int(tep.EVT[w][np.ptp(G[c][:, w], 0).argmax()]) for c in tep.CONDS}, "ms")
one = np.array([[np.ptp(p["evoked"][c, "interp", "rules"][:, w], 0).max() for c in tep.CONDS] for p in people])
print("Single participants' own maxima, median and range:", {c: f"{np.median(x):.1f} ({x.min():.1f} to {x.max():.1f})" for c, x in zip(tep.CONDS, one.T)})
fig, ax = plt.subplots(2, 3, figsize=(11, 5), sharex=True, sharey=True)
v = (tep.EVT >= -100) & (tep.EVT <= 500)
for a, c in zip(ax.flat, tep.CONDS):
    a.plot(tep.EVT[v], G[c][:, v].T, color=BLUE, lw=0.6, alpha=0.7)
    a.axvspan(-1, 15, color="#dddddd")
    a.set_title(c, loc="left", fontsize=9)
ax[1, 1].set_xlabel("ms after the pulse")
ax[0, 0].set_ylabel("uV")
fig.suptitle("Group average, one line per channel (grey: interpolated)", x=0.01, ha="left")
plt.tight_layout()
plt.show()
print("plotted range (uV):", {c: (round(float(G[c][:, v].min()), 1), round(float(G[c][:, v].max()), 1)) for c in tep.CONDS})
''')
claim("fig1-sham-lower-amplitude","Amplitude of the sham responses","Sham TMS also evokes potentials at all three sites, with lower amplitude than active TMS (M1 10.9 uV, PPC 12.5 uV, DLPFC 17.9 uV).",'''
print("Paper: sham 10.9, 12.5, 17.9 (tolerance 10%), each below active")
for k, v in amp.items():
    print(f"  O4 {k[0]:9s} O5 {k[1]:6s} ({k[2]})  M1 {v[3]:.1f} (active {v[0]:.1f})  PPC {v[4]:.1f} ({v[1]:.1f})  DLPFC {v[5]:.1f} ({v[2]:.1f})"
          f"   {J.sham_amplitude(v)}" + ("   (outside the claims file)" if k[1] == "pulse" else ""))
print("Participants whose own sham maximum is below active (main, a):", dict(zip(SITES, (one[:, 3:] < one[:, :3]).sum(0).tolist())), "of", len(one))
''')
claim("fig4-topographies-converge","Maps of the six conditions converge","Scalp maps of the six conditions differ between 15 and 60 ms, begin to converge between 60 and 80 ms, and are highly similar from 100 ms to about 300 ms.",'''
print("Mean similarity of the maps over the 15 pairs of conditions")
print("ms".ljust(34), *[f"{x:6d}" for x in J.MAP_MS])
for (ch, r), g in GROUP.items():
    for m, v in J.map_similarity(g).items():
        print(f"O4 {ch:9s} O5 {r:6s} ({m})".ljust(34), *[f"{x:6.2f}" for x in v], " ", J.maps(v))
pre = J.MAP_MS
base = [np.corrcoef(np.stack([G[c][:, i] for c in tep.CONDS]))[np.triu_indices(6, 1)].mean() for i in np.flatnonzero(tep.EVT < -110)]
print(f"Reference, correlation (a) of the same maps from 200 to 110 ms before the pulse: mean {np.mean(base):.2f}, {min(base):.2f} to {max(base):.2f}")
r = np.array([np.corrcoef(np.stack([G[c][:, ms + 200] for c in tep.CONDS]))[np.triu_indices(6, 1)] for ms in J.MAP_MS])
print("Lowest and highest of the 15 pairs (main, a):", {ms: (round(float(x.min()), 2), round(float(x.max()), 2)) for ms, x in zip(J.MAP_MS, r)})
pos = tep.positions()
th, ph = np.arccos(pos[:, 2]), np.arctan2(pos[:, 1], pos[:, 0])
gx, gy = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 60))
rad, t2, p2 = np.hypot(gx, gy), np.hypot(gx, gy) * th.max(), np.arctan2(gy, gx)
M = tep._spline(pos, np.stack([np.sin(t2) * np.cos(p2), np.sin(t2) * np.sin(p2), np.cos(t2)], -1).reshape(-1, 3))[0]
fig, ax = plt.subplots(6, len(J.MAP_MS), figsize=(11, 7))
for i, c in enumerate(tep.CONDS):
    for j, ms in enumerate(J.MAP_MS):
        z = np.where(rad.ravel() > 1, np.nan, M @ G[c][:, ms + 200]).reshape(60, 60)
        ax[i, j].imshow(z, origin="lower", cmap="RdBu_r")
        ax[i, j].set_xticks([]), ax[i, j].set_yticks([])
        ax[i, j].spines[:].set_visible(False)
        if i == 0:
            ax[i, j].set_title(f"{ms} ms", fontsize=9)
    ax[i, 0].set_ylabel(c, fontsize=8)
fig.suptitle("Group maps, each scaled to its own minimum (blue) and maximum (red)", x=0.01, ha="left")
plt.show()
''')
claim("fig5-repeatability-peaks-early","Repeatability is highest just after the pulse","Within-condition repeatability of the TEP is highest immediately after the pulse at all three sites and then decays to pre-stimulus values.",'''
IN = [(t, c, r) for r in ("rules", "eye") for c in tep.CHANNELS for t in tep.TRANSFORMS[:2]]
print("Latency (ms) of the maximum of the group repeatability curve, M1, PPC, DLPFC. Paper's Figure 5: about 20 ms")
for v in IN + [x for x in tep.VARIANTS if x not in IN]:
    o, t = J.peak(CU[0][v][:, :3, 1000:].mean(0))
    print("  ", v, t, o, "" if v in IN else "  (no Hjorth transform, or outside the claims file; not judged)")
print("main, five seeds:", [J.peak(CU[k][tep.MAIN][:, :3, 1000:].mean(0)) for k in range(5)])
X = CU[0][tep.MAIN]
for j, s in enumerate(SITES):
    m = X[:, j, 1000:].mean(0)
    win = {f"{a}-{b}": round(float(m[a - 15:b - 14].mean()), 3) for a, b in ((15, 80), (81, 150), (151, 250), (251, 400), (401, 700), (701, 1014))}
    own = X[:, j, 1000:]
    top = tep.RESP[np.array([np.convolve(o, np.ones(5) / 5, "same").argmax() for o in own])]
    print(f"{s}: maximum {m.max():.2f}; mean by window (ms) {win}; baseline {X[:, j, :1000].mean():.3f}; "
          f"participants whose own maximum (5 ms average) is at 15 to 80 ms: {int((top <= 80).sum())} of {len(top)}")
fig, ax = plt.subplots(1, 3, figsize=(11, 3), sharey=True)
u = tep.RESP <= 600
for j, a in enumerate(ax):
    a.plot(tep.RESP[u], X[:, j, 1000:].mean(0)[u], color=BLUE)
    a.axhline(X[:, j, :1000].mean(), color="#666666", lw=0.8)
    a.set_title(SITES[j], loc="left", fontsize=9)
    a.set_xlabel("ms after the pulse")
ax[0].set_ylabel("cosine similarity")
fig.suptitle("Repeatability of active responses, group mean (grey: baseline)", x=0.01, ha="left")
plt.tight_layout()
plt.show()
print("plotted range:", round(float(X[:, :3, 1000:].mean(0)[:, u].min()), 2), "to", round(float(X[:, :3, 1000:].mean(0)[:, u].max()), 2))
''')
claim("fig5-repeatability-duration","How long repeatability stays above baseline","Repeatability is significantly above baseline from 15 ms, the end of the interpolated period, to 381 ms for M1, 318 ms for PPC and 339 ms for DLPFC active stimulation (mean 346 ms).",'''
show(lambda k, c, s: J.duration(k), "any")
print("\\nVariant: end at the last cluster before the first gap longer than 25 ms")
for size in J.SIZES:
    print("  ", size, *J.duration(J.kept(RES[0][J.MAIN], size), gap=25))
print("\\nWhy the sum of p drops the strongest clusters: the first cluster of each site, main combination")
for j in range(3):
    c = RES[0][J.MAIN][j]["clusters"][0]
    r = RES[0][J.MAIN][j]
    n = c["end"] - c["start"] + 1
    print(f"   {SITES[j]}: {c['start']} to {c['end']} ms, {n} points, smallest p {r['p'][c['start'] - 15:c['end'] - 14].min():.1e}, "
          f"sum of p {c['sum_p']:.3f} against {r['crit'][0]:.2f} needed")
e = {c: J.duration(J.kept(RES[0][c], "by_stat"))[1] for c in J.COMBOS}
print("\\nSummed statistic, range over the 64 combinations: starts", {s: (min(x["starts"][j] for x in e.values()), max(x["starts"][j] for x in e.values())) for j, s in enumerate(SITES)},
      "ends", {s: (min(x["ends"][j] for x in e.values()), max(x["ends"][j] for x in e.values())) for j, s in enumerate(SITES)})
print("combinations with each end in tolerance (M1, PPC, DLPFC, mean):",
      [sum(J.near(x["ends"][j], v, t) for x in e.values()) for j, (v, t) in enumerate(((381, 38.1), (318, 31.8), (339, 33.9)))],
      sum(J.near(x["mean_end"], 346, 26) for x in e.values()))
''')
claim("fig5-repeatability-drop","A large drop near 136 ms","Repeatability drops sharply at a mean of 136 ms after the pulse across the three sites.",'''
ends = [J.kept(RES[0][J.MAIN], "by_stat")[j][-1][1] for j in range(3)]
print("End of significance used for the second part: summed statistic", ends, "ms; the paper's own ends 381, 318, 339 are also run.")
print("(The test as written keeps no cluster for M1 and DLPFC, so it gives no end there.)")
print("(a) start of the largest fall between neighbouring extrema, (a2) largest fall between any two points, (b) steepest 20 ms\\n")
for v in IN:
    m = CU[0][v][:, :3, 1000:].mean(0)
    for name, en in (("test", ends), ("paper", [381, 318, 339])):
        d = J.drop(m, en)
        if name == "paper" and [x[0] for x in d.values()] == [x[0] for x in J.drop(m, ends).values()]:
            continue
        print("  ", v, name, {k: (x[1], round(x[2], 1), x[0]) for k, x in d.items()})
m = CU[0][tep.MAIN][:, :3, 1000:].mean(0)
print("\\nmain, five seeds:")
for k in range(5):
    print("  ", {r: (x[1], round(x[2], 1), x[0]) for r, x in J.drop(CU[k][tep.MAIN][:, :3, 1000:].mean(0), ends).items()})
print("main (a) with other smoothing:", end=" ")
for n in (1, 3, 9, 15):
    s = np.stack([np.convolve(x, np.ones(n) / n, "same") for x in m])
    print(f"{n} ms", J.drop(s, ends)["a"][1:], end="; ")
print()
for lo, hi in ((60, 250), (100, 250), (80, 200), (80, 300)):
    o = []
    for x in m:
        y = np.convolve(x, np.ones(5) / 5, "same")
        i = np.arange(lo - 15, hi - 14)
        o.append(int(tep.RESP[i[np.argmin([x[q + 10] - x[q - 10] for q in i])]]))
    print(f"steepest fall searched from {lo} to {hi} ms: {o}, mean {np.mean(o):.0f}")
d = J.drop(m, ends)["a"][1]
print("Mean repeatability from 15 ms to the drop, and from there to the end:",
      [(round(float(x[:q - 15].mean()), 2), round(float(x[q - 15:e - 14].mean()), 2)) for x, q, e in zip(m, d, ends)])
own = CU[0][tep.MAIN][:, :3, 1000:]
print("Participants with lower repeatability at 170 to 200 ms than at 110 to 140 ms:", [int((own[:, j, 155:186].mean(1) < own[:, j, 95:126].mean(1)).sum()) for j in range(3)], "of", len(own))
''')
claim("fig6-common-epochs","Two epochs common to all six comparisons","Two epochs of similarity above baseline are common to all six between-site and active-sham comparisons, at 126 to 152 ms and at 230 to 233 ms after the pulse.",'''
show(lambda k, c, s: J.common_epochs(k), "any")
print("\\nWithout bridging gaps of up to 5 ms, main:", {z: J.common(J.kept(RES[0][J.MAIN], z), 0) for z in J.SIZES})
n = [sum(any(a <= hi and b >= lo for a, b in J.common(J.kept(RES[0][c], "by_stat"))) for c in J.COMBOS) for lo, hi in ((126, 152), (230, 233))]
print("Summed statistic: combinations with a common epoch overlapping 126 to 152 ms, and 230 to 233 ms:", n, "of 64")
X = CU[0][tep.MAIN]
print("\\nGroup mean similarity, and participants above their own baseline mean:")
for j in range(3, 9):
    r = [(X[:, j, 1000 + a - 15:1000 + b - 14].mean(1), X[:, j, :1000].mean(1)) for a, b in ((15, 80), (126, 152), (230, 233), (500, 1000))]
    print(f"  {NAMES[j]:15s}", "  ".join(f"{w}: {x.mean():.3f} ({int((x > b).sum())}/20)" for w, (x, b) in zip(("15-80", "126-152", "230-233", "500-1000"), r)),
          f"  largest at {tep.RESP[X[:, j, 1000:].mean(0).argmax()]} ms")
fig, ax = plt.subplots(2, 3, figsize=(11, 5), sharex=True, sharey=True)
u = tep.RESP <= 500
for j, a in zip(range(3, 9), ax.flat):
    for z, y, col in (("by_stat", -0.06, ORANGE), ("by_p", -0.09, "#191919")):
        for s, e in J.kept(RES[0][J.MAIN], z)[j]:
            a.plot([s, min(e, 500)], [y, y], color=col, lw=4, solid_capstyle="butt") if s <= 500 else None
    a.plot(tep.RESP[u], X[:, j, 1000:].mean(0)[u], color=BLUE)
    a.axhline(0, color="#666666", lw=0.8)
    a.set_title(NAMES[j], loc="left", fontsize=9)
ax[1, 1].set_xlabel("ms after the pulse")
ax[0, 0].set_ylabel("cosine similarity")
fig.suptitle("Similarity between conditions, group mean. Bars: clusters kept by the summed p (black, as written) and by the summed statistic (orange)", x=0.01, ha="left", fontsize=9)
plt.tight_layout()
plt.show()
print("plotted range:", round(float(X[:, 3:, 1000:].mean(0)[:, u].min()), 2), "to", round(float(X[:, 3:, 1000:].mean(0)[:, u].max()), 2))
''')
claim("fig6-rise-onsets","When the rises begin","The increases in similarity that lead to the two common epochs start at 90 ms and 196 ms on average, the first matching the onset of the N100.",'''
show(lambda k, c, s: J.rises(k, CU[s][c[2:]][:, :, 1000:].mean(0)), "any")
''')
claim("fig6-early-similarity-by-comparison","Similarity before 80 ms, by comparison","Before 80 ms, similarity above baseline is present in four of the six comparisons and absent in the active M1-DLPFC and DLPFC-PPC comparisons.",'''
print("ms: number of significant points from 15 to 80 ms in", tep.BNAMES)
show(lambda k, c, s: J.early(k), "main")
print("\\nMean similarity from 15 to 80 ms, main:", {n: round(float(CU[0][tep.MAIN][:, j, 1000:1066].mean()), 3) for j, n in enumerate(NAMES) if j > 2})
''')
claim("fig6-no-common-early-epoch","No early epoch common to all","No epoch before 80 ms is significant in all six comparisons; on average two, and at most four, comparisons overlap there.",'''
show(lambda k, c, s: J.overlap(k), "main")
''')
claim("fig6-first-onset-by-comparison-type","First onset by type of comparison","The onset of the first significant epoch differs between active-to-active and active-to-sham comparisons, about 30 ms for one type and about 89 ms for the other. The text gives 30 ms to active-to-active; Figure 6 shows it for active-to-sham.",'''
show(lambda k, c, s: J.onsets(k), "any")
''')
claim("fig6-similarity-decay","When similarity returns to baseline","Similarity between conditions returns to baseline by 263 ms on average over the six comparisons.",'''
def decay(k, c, s):
    a, b = J.decay(k), J.decay(k, 500)
    return max(a, b, key=lambda x: J.RANK[x[0]])[0], dict(whole_epoch=a[1], first_500_ms=b[1])
show(decay, "any")
for z in J.SIZES:
    m = [J.decay(J.kept(RES[0][c], z), 500)[1]["mean"] for c in J.COMBOS]
    v = [x for x in m if x is not None]
    print(f"{z}: mean end defined in {len(v)} of 64 combinations" + (f", {min(v):.0f} to {max(v):.0f} ms (first 500 ms)" if v else ""))
''')
claim("fig6-m1-ppc-early-similarity","Early similarity of M1 and PPC","Responses to active M1 and active PPC stimulation are similar from 30 to 54 ms.",'''
show(lambda k, c, s: J.m1_ppc(k), "any")
r = RES[0][J.MAIN][3]
print("\\nPointwise p < 0.05 above baseline from 15 to 80 ms, main:", [(c["start"], c["end"]) for c in r["clusters"] if c["start"] <= 80])
''')
claim("fig6-m1-dlpfc-dissimilar-until-112","M1 and DLPFC differ until 112 ms","Responses to active M1 and active DLPFC stimulation show no similarity above baseline until 112 ms after the pulse.",'''
show(lambda k, c, s: J.m1_dlpfc(k), "any")
r = RES[0][J.MAIN][4]
print("\\nPointwise p < 0.05 above baseline from 15 to 120 ms, main:", [(c["start"], c["end"]) for c in r["clusters"] if c["start"] <= 120])
''')
claim("hjorth-does-not-change-results","With and without the Hjorth transform","Applying the Hjorth transformation does not affect the results, which suggests that they are not caused by volume conduction.",'''
FOUR = {"fig5-repeatability-duration": J.duration, "fig6-common-epochs": J.common_epochs,
        "fig6-early-similarity-by-comparison": J.early, "fig6-no-common-early-epoch": J.overlap}
LAP = J.MAIN[:2] + ("laplacian",) + J.MAIN[3:]
def compare(k, z):
    o = {}
    for n, f in FOUR.items():
        o[n] = [f(J.kept(RES[k][c], z)) for c in (J.MAIN, LAP, J.PLAIN[0])]
    same = [sum(v[i][0] == v[2][0] for v in o.values()) for i in (0, 1)]
    return o, same, [J.grade(s == 4, s in (2, 3)) for s in same]
for z in J.SIZES:
    o, same, g = compare(0, z)
    print("M5 AS WRITTEN, sum of p" if z == "by_p" else "\\nVARIANT, sum of the statistic (does not decide)")
    for n, v in o.items():
        print(" ", n)
        for t, x in zip(("nearest four", "spline Laplacian", "no transform"), v):
            print(f"     {t:17s}", *x)
    print(f"  same outcome with and without: nearest four {same[0]} of 4 ({g[0]}), Laplacian {same[1]} of 4 ({g[1]})")
    print("  five seeds:", [compare(k, z)[2] for k in range(5)])
for j, n in enumerate(NAMES):
    c = [np.corrcoef(CU[0][tep.MAIN][:, j, 1000:1485].mean(0), CU[0][v][:, j, 1000:1485].mean(0))[0, 1] for v in (("laplacian", "interp", "rules"), ("none", "interp", "rules"))]
    print(f"  group curve 15 to 500 ms, correlation with the main one: {n:15s} Laplacian {c[0]:.2f}, no transform {c[1]:.2f}")
print("Mean similarity from 15 to 80 ms without and with (nearest four) the transform:",
      {n: (round(float(CU[0]["none", "interp", "rules"][:, j, 1000:1066].mean()), 2), round(float(CU[0][tep.MAIN][:, j, 1000:1066].mean()), 2)) for j, n in enumerate(NAMES)})
''')
claim("early-components-site-specific","Only early components are specific","Only TEP components before about 80 ms differ between stimulation sites and between active and sham TMS; later components are similar across conditions.",'''
show(lambda k, c, s: J.conclusion(k), "main")
X = CU[0][tep.MAIN]
print("\\nMean similarity over the six comparisons, main:", {f"{a}-{b} ms": round(float(X[:, 3:, 1000 + a - 15:1000 + b - 14].mean()), 3)
      for a, b in ((15, 80), (81, 160), (161, 260), (261, 400), (401, 1000))})
rep = X[:, [0, 1, 2], 1000:].mean((0, 1))
btw = X[:, 3:6, 1000:].mean((0, 1))
print("Between-site similarity as a share of repeatability:", {f"{a}-{b} ms": round(float(btw[a - 15:b - 14].mean() / rep[a - 15:b - 14].mean()), 2) for a, b in ((15, 80), (81, 160), (161, 260))})
print(f"\\nnotebook time {(time.time() - started) / 60:.0f} min")
''')
md(T["summary"])
nb=nbf.v4.new_notebook(cells=cells); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
out=sys.argv[1]; nbf.write(nb,out)
PYEOF
cat > $TMPDIR/w/texts.py <<'E'
import collections
T=collections.defaultdict(lambda:"**Result: pending**")
E
cat > $TMPDIR/w/dev.py <<'E'
# executes the notebook's code with the slow stage replaced by the results saved from the same code
import nbformat,pickle,sys,io,contextlib,re
sys.path.insert(0,"entries/freedberg-2020")
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
import tep
if __name__=="__main__":
    tep.run_all=lambda *a,**k: pickle.load(open("full1.pkl","rb"))+pickle.load(open("full9.pkl","rb"))
    n=[0]
    def sh():
        n[0]+=1;plt.savefig(f"fig{n[0]}.png",dpi=60);plt.close()
    plt.show=sh
    g={"__name__":"__main__"}
    for c in nbformat.read("nb/t.ipynb",4).cells:
        if c.cell_type=="code":
            print("\n#####",c.metadata.get("tags"));exec(compile(c.source,"cell","exec"),g)
E
cd $TMPDIR/w; pip list 2>/dev/null | grep -i nbformat; python3 build.py nb/t.ipynb && uv pip install -q --python v/bin/python nbformat && v/bin/python -W ignore dev.py > dev.out 2>&1; wc dev.out; head -c 24000 dev.out; date -u
```

```
nbformat                  5.11.1
  511  5784 43223 dev.out

##### None
OpenNeuro ds001849, snapshot 1.0.2: 366 files, 47.8 GB
20 participants read, cleaned and compared in 0.0 min

##### ['sanity']
Recordings: 120 from 20 participants, each with ['m1active', 'ppcactive', 'dlpfcactive', 'm1sham', 'ppcsham', 'dlpfcsham']
Sampling rate (Hz): [5000] ; .fdt sizes fit the header: True ; the 30 channel names and their order fit Figure 1: True
Event types: <StringArray>
['R128+boundary']
Length: 1, dtype: str ; electrode coordinates stored in any file: 0
             recordings  markers_min  markers_max  used_min  used_max  minutes  isi_median  isi_min
cond                                                                                               
m1active             20          104          152       101       150    14.94        4.99     4.25
ppcactive            20          150          152       150       150    15.22        5.04     4.25
dlpfcactive          20          150          150       150       150    15.22        5.00     4.25
m1sham               20           50           50        50        50     4.92        5.03     4.26
ppcsham              20           50           50        50        50     5.13        5.00     4.25
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +23700 dev.out | cut -c1-330; ls fig*.png
```

```
2 ms, and 230 to 233 ms: [64, 6] of 64

Group mean similarity, and participants above their own baseline mean:
  M1-PPC          15-80: 0.076 (18/20)  126-152: 0.225 (20/20)  230-233: 0.084 (14/20)  500-1000: -0.000 (12/20)   largest at 120 ms
  M1-DLPFC        15-80: 0.047 (17/20)  126-152: 0.217 (19/20)  230-233: 0.053 (13/20)  500-1000: 0.000 (8/20)   largest at 124 ms
  PPC-DLPFC       15-80: 0.074 (18/20)  126-152: 0.221 (18/20)  230-233: 0.053 (13/20)  500-1000: -0.001 (8/20)   largest at 130 ms
  M1 act-sham     15-80: 0.074 (18/20)  126-152: 0.172 (18/20)  230-233: 0.074 (15/20)  500-1000: -0.000 (9/20)   largest at 118 ms
  PPC act-sham    15-80: 0.083 (20/20)  126-152: 0.170 (18/20)  230-233: 0.068 (15/20)  500-1000: 0.003 (11/20)   largest at 120 ms
  DLPFC act-sham  15-80: 0.075 (20/20)  126-152: 0.268 (20/20)  230-233: 0.073 (15/20)  500-1000: 0.000 (8/20)   largest at 132 ms
plotted range: -0.05 to 0.32

##### ['claim:fig6-rise-onsets']
M5 AS WRITTEN, sum of p
  main combination: not_reproduced {'a': (None, None), 'b': (None, None), 'c': (None, None)}
  64 combinations: {'not_reproduced': 61, 'partially_reproduced': 3}; variant outside the claims file, 32 combinations with the pulse rule only in round 1: {'not_reproduced': 31, 'partially_reproduced': 1}
     partially_reproduced ('paired t', 'same index', 'hjorth4', 'left out', 'eye') {'a': (122.5, None), 'b': (80.66666666666667, None), 'c': (77.16666666666667, None)}
     partially_reproduced ('paired t', 'same index', 'laplacian', 'left out', 'rules') {'a': (107.83333333333333, None), 'b': (87.0, None), 'c': (85.33333333333333, None)}
     partially_reproduced ('signed-rank', 'same index', 'laplacian', 'interp', 'eye') {'a': (107.83333333333333, None), 'b': (89.83333333333333, None), 'c': (86.16666666666667, None)}
  outcome under the five seeds: ['partially_reproduced', 'reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
VARIANT, sum of the statistic (does not decid
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -c "
from PIL import Image
ims=[Image.open(f'fig{i}.png').convert('RGB') for i in (1,2,3,4)]
W=max(i.width for i in ims);o=Image.new('RGB',(W*2,max(ims[0].height,ims[2].height)+max(ims[1].height,ims[3].height)),'white')
o.paste(ims[0],(0,0));o.paste(ims[2],(W,0));h=max(ims[0].height,ims[2].height);o.paste(ims[1],(0,h));o.paste(ims[3],(W,h));o.save('all.png')"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("build.py").read()
s=s.replace('''"used min''','''"used min''')
s=s.replace('kinds="+".join(h["kinds"])','kinds="+".join(map(str, h["kinds"]))').replace('print("Event types:", info.kinds.unique(),','print("Event types:", list(info.kinds.unique()),').replace('h["kinds"], "; coordinates','[str(k) for k in h["kinds"]], "; coordinates')
s=s.replace('''Every file of the snapshot was read, the identifiers of the files being printed here in short. The table has one row per
recording type; the checks are stated under the output.''','''All 120 recordings were read. The checks are stated under the output, and the checksum of every file read follows.''')
s=s.replace('''md(T["datacheck"])
''','''md(T["datacheck"])
code(\'\'\'
print("Checksums (MD5, from the git-annex key) of the files read: subject, condition, .set, .fdt")
for p in people:
    for c in tep.CONDS:
        print(f"{p['sub']:02d} {c:12s}", *[files[tep.path(p["sub"], c, x)]["id"].split("--")[-1].split(".")[0] for x in ("set", "fdt")])
\'\'\')
''')
s=s.replace('''def show(f, decide,''','''def rnd(x):
    """Rounded copy of nested values, for printing."""
    if isinstance(x, dict):
        return {k: rnd(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return type(x)(rnd(v) for v in x)
    return round(float(x), 2) if isinstance(x, (float, np.floating)) else x


def show(f, decide,''').replace('def show(f, decide, more=lambda x: "", sizes=J.SIZES):','def show(f, decide, sizes=J.SIZES):')
s=s.replace('*a[J.MAIN])','*rnd(a[J.MAIN]))').replace('print("    ", best, c, x[1])','print("    ", best, c, rnd(x[1]))')
s=s.replace('''        print("  outcome under the five seeds:", [outcome(k, size) for k in range(5)])
''','''        print("  outcome under the five seeds:", [outcome(k, size) for k in range(5)])
        b = next(c for c in ([J.MAIN] if a[J.MAIN][0] == best or decide == "main" else J.COMBOS) if a[c][0] == best or decide == "main")
        print("  values under the five seeds,", b)
        for k in range(5):
            print("      ", *rnd(f(J.kept(RES[k][b], size), b, k)))
''')
s=s.replace('print("  ", size, *J.duration(','print("  ", size, *rnd(J.duration(').replace('size), gap=25))\n','size), gap=25)))\n')
s=s.replace('print(f"     {t:17s}", *x)','print(f"     {t:17s}", *rnd(x))')
s=s.replace('import time\nimport zlib\n\nimport matplotlib','import time\nimport zlib\n\nimport fsspec\nimport matplotlib').replace('\nimport fsspec\nwith fsspec','\nwith fsspec')
open("build.py","w").write(s)
E
cat > texts.py <<'PY'
T={}
T["header"]="""
# Reproducing Freedberg et al. (2020) from OpenNeuro ds001849

**Paper.** Freedberg M, Reeves JA, Hussain SJ, Zaghloul KA, Wassermann EM (2020). Identifying site- and
stimulation-specific TMS-evoked EEG potentials using a quantitative cosine similarity metric. *PLoS ONE* 15(1): e0216185.
[doi:10.1371/journal.pone.0216185](https://doi.org/10.1371/journal.pone.0216185). The claims file was written from the
version of record in PubMed Central (PMC6957143). The paper links no code.

**Dataset.** [OPENNEURO:ds001849](https://openneuro.org/datasets/ds001849/versions/1.0.2), snapshot 1.0.2,
doi:10.18112/openneuro.ds001849.v1.0.2. The paper names the accession number and no version. 1.0.2 is the most recent
snapshot, and its CHANGES file says that 1.0.1 and 1.0.2 only added the citation. Files are read at the addresses pinned
to the snapshot, into memory.

**What it holds.** Continuous 30-channel EEG at 5000 Hz of 20 participants in six recordings each: active and sham TMS over
left M1, left posterior parietal cortex (PPC) and right dorsolateral prefrontal cortex (DLPFC). This is all the paper's EEG,
so all 14 claims are tested and none is blocked.

**Method.** The labels M1 to M6 (methods) and O1 to O6 (details the paper leaves open, with the readings it allows) are those
of the opening comment of the claims file. The first reading of each open detail is the main one. Where a criterion says
"under one combination of O1 to O5", the outcome is the best of the 64 combinations; elsewhere it is that of the main one.

| Claim | Status |
|---|---|
| fig1-active-amplitude, fig1-sham-lower-amplitude | tested |
| fig4-topographies-converge | tested |
| fig5-repeatability-peaks-early, fig5-repeatability-duration, fig5-repeatability-drop | tested |
| fig6-common-epochs, fig6-rise-onsets, fig6-early-similarity-by-comparison, fig6-no-common-early-epoch | tested |
| fig6-first-onset-by-comparison-type, fig6-similarity-decay | tested |
| fig6-m1-ppc-early-similarity, fig6-m1-dlpfc-dissimilar-until-112 | tested |
| hjorth-does-not-change-results, early-components-site-specific | tested |
"""
T["datacheck"]="""
What the output shows.

- **Counts.** 20 participants with six recordings each, as the paper says. All 60 sham recordings have 50 pulses. Active
  recordings have 150 usable pulses, except sub-07 M1 with 101. Four recordings hold 9 markers with no pulse behind them; they
  are left out. The first marker of sub-04 PPC active is too close to the start for a whole epoch.
- **Timing.** The pulse follows its marker by a median of 0.2 ms in every recording, so the markers share the clock of the
  EEG. Pulses are at least 4.25 s apart with a median near 5 s, which fits 5 s with 15% jitter.
- **Condition labels.** The decay of the pulse artifact is further right for DLPFC than for M1 and PPC in 20 of 20
  participants, active and sham. This supports the hemisphere of the site labels. It does not separate M1 from PPC, nor
  prove which recording is sham.
- **Duplicates.** No two recordings share their pulse intervals or a checksum.
- **Channel removal.** The paper removed one channel per participant and condition on average, 0 to 3. The kurtosis z score that
  EEGLAB computes gives a mean of 1.12, 0 to 4. Raw kurtosis above 5 would remove up to 22 channels, so the z score is used.
- **Saturated electrodes.** In five recordings an electrode is at the amplifier's limit for over half of the time.
- The age, sex and stimulation intensity of the participants, and the order of the sites, are not in the dataset and could not be checked.

The next three cells show the problems found, each on its own.
"""
T["methods"]="""
## The cluster test

M4 to M6. Each of the nine curves (repeatability at three sites, similarity in six comparisons) is tested against its
baseline with 1000 permutations. Clusters are sized in two ways: by the sum of their p-values, which is what the Methods
say twice and what decides here (M5), and by the sum of the test statistic, as in the article the paper cites for the method
(Maris and Oostenveld 2007), which is a variant. Seeds are those of fig5-repeatability-duration for repeatability and of
fig6-common-epochs for similarity, as the other criteria take their curves and clusters from these two.
"""
T["clustertest"]="""
The two sizes disagree where the effect is strongest. A sum of p-values is near 0 when every p is tiny, so the longest and
strongest clusters fall below the threshold. M1 repeatability from 15 to 277 ms has a sum of 0.091 where 0.35 is needed.
The test as written therefore cannot mark an effect like the one the paper draws in Figure 5. Each section below gives both.
"""
T["fig1-active-amplitude"]="""
**Result: partially reproduced.** M1 (13.0 uV) and PPC (12.3 uV) are within 10% of the paper's 13.9 and 12.9 uV under reading
(a), and DLPFC (25.8 uV) is 12% above its 23.0. Under reading (b) DLPFC fits (22.7 uV) and PPC does not (10.0 uV). No choice
of O4 and O5 puts all three in tolerance. The order of the sites is the paper's, DLPFC being the largest.
"""
T["fig1-sham-lower-amplitude"]="""
**Result: partially reproduced.** Sham is below active at every site under every reading. The three values (9.3, 10.9 and
15.9 uV, main) are 11 to 15% below the paper's 10.9, 12.5 and 17.9. When round 1 of ICA rejects only the pulse-related
components, which is what the paper says it was for, sham gives 11.0, 12.5 and 17.3 uV, all in tolerance. That reading is not
among those of the claims file, so it does not decide, and a question to a reader asks about it.
"""
T["fig4-topographies-converge"]="""
**Result: reproduced.** The mean correlation of the maps over pairs of conditions is 0.12, -0.00 and 0.04 at 20, 40 and 60 ms,
0.88 at 80 ms, and 0.92 to 0.93 from 100 to 200 ms. The cosine of signs gives the same order, and so does every reading of O4 and
O5. At 300 ms the correlation is 0.70. The group maps before the pulse also correlate (mean 0.51), so the low values
before 60 ms are below that reference and the high ones above it. The measure is an assumption, as the paper judges by eye.
"""
T["fig5-repeatability-peaks-early"]="""
**Result: reproduced.** The group curves are largest at 22 ms (M1), 20 ms (PPC) and 19 ms (DLPFC), near the 20 ms of the
paper's Figure 5, and within 18 to 22 ms under every reading of O3 to O5. They then fall, with a second peak before 150 ms, so
the decay is not monotonic. Without the Hjorth transform the maximum moves to 37 ms for M1 and 136 ms for DLPFC.
"""
T["fig5-repeatability-duration"]="""
**Result: not reproduced.** With the test as written, no combination gives significance from 15 ms at all three sites. This
comes from the summed p-values, not from a weak effect: the first cluster starts at 15 ms at every site, and its smallest p is
below 1e-15. With the summed statistic, repeatability is significant from 15 ms at all sites in all 64 combinations, to 334,
289 and 425 ms in the main one (paper 381, 318 and 339), with a mean of 349 ms (paper 346). That would be partially reproduced,
as DLPFC lasts longer than in the paper under every combination.
"""
T["fig5-repeatability-drop"]="""
**Result: reproduced.** The largest fall starts at 127, 146 and 135 ms, a mean of 136 ms, which is the paper's value. Mean
repeatability is about twice as high before the drop as after it at each site. Reading (a) is in tolerance under all readings of
O3 to O5 and with other smoothing (127 to 136 ms). The steepest fall, reading (b), is later in the main combination (155 ms). In
20 of 20 participants repeatability is lower at 170 to 200 ms than at 110 to 140 ms at each site. The search window is the
claims file's, and the outcome rests on it.
"""
T["fig6-common-epochs"]="""
**Result: partially reproduced.** With the test as written, 2 of the 64 combinations have an epoch common to all six comparisons
that overlaps 126 to 152 ms (100 to 134 and 101 to 132 ms). The other 62, the main one included, have none. With the summed
statistic all 64 have it (100 to 147 ms in the main one), and 6 have one that overlaps 230 to 233 ms. Similarity peaks between
118 and 132 ms in all six comparisons, and from 126 to 152 ms at least 18 of 20 participants are above their baseline in each.
"""
T["fig6-rise-onsets"]="""
**Result: partially reproduced.** Three combinations of the test as written have a common epoch to measure from. In them the
rise before the first epoch starts at 77 to 90 ms on average under readings (b) and (c), within tolerance of 90 ms. None has a second
epoch, so the 196 ms onset is not found. The outcome depends on the seed: one of the other four seeds gives reproduced. With the
summed statistic 19 of 64 combinations have both onsets in tolerance.
"""
T["fig6-early-similarity-by-comparison"]="""
**Result: not reproduced.** In the main combination M1-DLPFC and PPC-DLPFC have no significant point before 80 ms, as in the paper,
but neither do M1 and DLPFC active against sham, which the paper shows as similar. With the summed statistic M1-DLPFC and
PPC-DLPFC do have significant points before 80 ms (from 58 ms). Seven of the 64 combinations of that variant give the paper's
pattern, all with the Laplacian. Mean similarity before 80 ms is lowest for M1-DLPFC (0.047), and PPC-DLPFC (0.074) is no
lower than the active-sham comparisons.
"""
T["fig6-no-common-early-epoch"]="""
**Result: partially reproduced.** No time point before 80 ms is significant in all six comparisons in any combination of the test as
written. The overlap is smaller than the paper's in the main combination: at most one comparison at a time, against four. Eight
combinations give both the mean of two and the maximum of four. With the summed statistic the main one gives a mean of 2.15
where any is significant, and a maximum of five.
"""
T["fig6-first-onset-by-comparison-type"]="""
**Result: partially reproduced.** In 15 of the 64 combinations the first epoch starts earlier for active-sham than for active-active
comparisons, the order of the paper's Figure 6. No combination has the means of 30 and 89 ms, in either order. In the main
combination M1 active-sham has no cluster, so the order is undefined. The summed statistic gives the figure's order in 42
of 64, but not in the main one (48 ms active-active, 62 ms active-sham).
"""
T["fig6-similarity-decay"]="""
**Result: reproduced.** Two of the 64 combinations of the test as written put the mean end within 18 ms of 263 ms (254 and 248 ms).
This is thin support: in 40 combinations, the main one included, at least one comparison has no cluster and so no end. The summed
statistic supports the claim more broadly, with 250 ms in the main combination and 38 of 64 in tolerance (235 to 314 ms).
"""
T["fig6-m1-ppc-early-similarity"]="""
**Result: partially reproduced.** In 15 of the 64 combinations of the test as written a kept M1-PPC cluster overlaps 30 to 54 ms, but
none has the paper's bounds. In the main combination the first one starts at 69 ms. The summed statistic keeps 29 to 42 ms in
the main combination, which has the paper's start and an earlier end.
"""
T["fig6-m1-dlpfc-dissimilar-until-112"]="""
**Result: reproduced.** Five of the 64 combinations of the test as written start the first M1-DLPFC cluster at 101 to 108 ms, within
tolerance of 112 ms. All five leave removed channels out. The support is thin: the main combination starts at 181 ms, and with the
summed statistic it starts at 58 ms, as pointwise p is below 0.05 from 58 to 81 ms. The test as written drops that early cluster. PPC-DLPFC
starts at 91 to 240 ms in those five, so the data do not say whether the number belongs to it.
"""
T["hjorth-does-not-change-results"]="""
**Result: partially reproduced.** Three of the four dependent claims have the same outcome with and without the transform, under both
readings of O3. The one that changes is fig6-early-similarity-by-comparison, where the untransformed data give one more
comparison with early similarity. Under one of the other four seeds all four agree. The summed statistic also gives three of
four. The group curves with and without the transform correlate at 0.81 to 0.98, and similarity before 80 ms is
higher without it in every comparison (0.08 to 0.17 against 0.05 to 0.08), as volume conduction would give.
"""
T["early-components-site-specific"]="""
**Result: not reproduced.** In the main combination of the test as written no time point is common to all six comparisons, early or
late, so the shared later epoch that the argument needs is missing. The summed statistic gives the paper's conclusion in the main
combination (none before 80 ms, 43 ms after) and in 62 of 64. Mean similarity between conditions is 0.072 from 15 to
80 ms, 0.166 from 81 to 160 ms and 0.032 from 261 to 400 ms, so it rises and then falls back.
"""
T["summary"]="""
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Outcome (test as written) | With the summed statistic (does not decide) |
|---|---|---|
| fig1-active-amplitude | partially reproduced | no test involved |
| fig1-sham-lower-amplitude | partially reproduced | no test involved |
| fig4-topographies-converge | reproduced | no test involved |
| fig5-repeatability-peaks-early | reproduced | no test involved |
| fig5-repeatability-duration | not reproduced | partially reproduced |
| fig5-repeatability-drop | reproduced | same |
| fig6-common-epochs | partially reproduced (2 of 64) | partially reproduced (64 of 64) |
| fig6-rise-onsets | partially reproduced, depends on the seed | reproduced (19 of 64) |
| fig6-early-similarity-by-comparison | not reproduced | not reproduced |
| fig6-no-common-early-epoch | partially reproduced | partially reproduced |
| fig6-first-onset-by-comparison-type | partially reproduced (15 of 64) | partially reproduced (42 of 64) |
| fig6-similarity-decay | reproduced (2 of 64) | reproduced (38 of 64) |
| fig6-m1-ppc-early-similarity | partially reproduced (15 of 64) | partially reproduced (42 of 64) |
| fig6-m1-dlpfc-dissimilar-until-112 | reproduced (5 of 64) | reproduced (4 of 64) |
| hjorth-does-not-change-results | partially reproduced, depends on the seed | partially reproduced |
| early-components-site-specific | not reproduced | reproduced |

**What decides most outcomes.** The Methods size a cluster by the sum of its p-values. Applied as written, this discards the
strongest effects, repeatability just after the pulse included, which the paper's Figure 5 marks as significant. The authors
may have summed the statistic. Whether they did is a question for them. The shape of the results (waveforms, maps,
repeatability, a similarity peak near 120 to 130 ms in all comparisons) agrees with the paper.

**How the analysis differs from the paper's.** The pipeline is written in Python from the paper and from TESA's code (commit
d9d088ee0c6a), not run in EEGLAB. In the second round of ICA the paper's author rejected components by eye and did not report them. Here
tesa_compselect's default rules are the main reading, and a review by eye by this attempt's author, an AI agent, is the other.
Electrode positions are those of a standard template. sub-07 has 101 active M1 pulses. The pointwise test, the baseline
value, the Hjorth neighbours and the handling of removed channels are not in the paper, and every reading of the claims file was run.

**What was found about the dataset.**

- Nine event markers in four recordings have no TMS pulse, and nothing in the files marks them. sub-07 M1 active has 101 usable
  pulses, not 150.
- In five recordings an electrode sits at the amplifier's limit for over half of the time, and no file flags bad channels.
- There is no README, participants.tsv, events.tsv or electrode position. Pulses are only in the .set files, under the
  undescribed code R128.
- All 120 .set files name a data file that is not in the dataset, because the files were renamed.
"""
PY
python3 build.py nb/t.ipynb; cp nb/t.ipynb ~/work/encore-registry/encore-registry/entries/freedberg-2020/reproduce_freedberg_2020.ipynb
cd ~/work/encore-registry/encore-registry; cat > entries/freedberg-2020/requirements.in <<'E'
aiohttp
fsspec
matplotlib
mne
numpy
pandas
requests
scipy
E
cat > entries/freedberg-2020/entry.yaml <<'E'
schema_version: 1
name: freedberg-2020
type: reproduction
title: Similarity of TMS-evoked EEG potentials across sites and sham (Freedberg et al. 2020)
description: Tests the findings of Freedberg, Reeves, Hussain, Zaghloul and Wassermann (2020) on OpenNeuro
  ds001849, the EEG of 20 participants during active and sham TMS over motor, parietal and prefrontal
  cortex. It cleans the recordings with two rounds of ICA, compares the scalp patterns of the evoked
  potentials with a cosine similarity of binarized derivatives, and tests when they are repeatable and
  when they are shared between stimulation sites and between active and sham stimulation.
license: Apache-2.0
notebooks:
- path: reproduce_freedberg_2020.ipynb
  title: Reproducing Freedberg et al. (2020) from OpenNeuro ds001849
  runtime_minutes: 26
helpers:
- tep.py
- judge.py
related:
- id: openneuro:ds001849/1.0.2
  relation: uses_data
- id: doi:10.1371/journal.pone.0216185
  relation: reproduces
E
python tools/entry.py lock entries/freedberg-2020 2>&1 | tail -5; python tools/entry.py check entries/freedberg-2020; date -u
```

```
wrote freedberg-2020/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Thu Dec 31 04:37:35 UTC 2026
```

**Agent calls Bash**

```bash
cat > entries/freedberg-2020/README.md <<'E'
# Freedberg et al. (2020) from OpenNeuro ds001849

Tests the findings of [Freedberg et al. (2020)](https://doi.org/10.1371/journal.pone.0216185) on
[OPENNEURO:ds001849](https://openneuro.org/datasets/ds001849/versions/1.0.2), snapshot 1.0.2, which
holds the EEG of 20 participants during active and sham TMS over left M1, left posterior parietal
cortex (PPC) and right dorsolateral prefrontal cortex (DLPFC).

| Claim | Outcome |
|---|---|
| Active responses of 13.9, 12.9 and 23.0 uV | Partially reproduced |
| Sham responses are smaller, 10.9, 12.5 and 17.9 uV | Partially reproduced |
| Scalp maps differ until 60 ms and converge by 100 ms | Reproduced |
| Repeatability is highest just after the pulse | Reproduced |
| Repeatability is significant from 15 ms to 318 to 381 ms | Not reproduced |
| Repeatability drops at a mean of 136 ms | Reproduced |
| Two epochs are common to all six comparisons | Partially reproduced |
| The rises to them start at 90 and 196 ms | Partially reproduced (depends on the seed) |
| Similarity before 80 ms in four of six comparisons | Not reproduced |
| No epoch before 80 ms is common to all | Partially reproduced |
| First onsets near 30 and 89 ms by type of comparison | Partially reproduced |
| Similarity ends by 263 ms | Reproduced |
| M1 and PPC are similar from 30 to 54 ms | Partially reproduced |
| M1 and DLPFC differ until 112 ms | Reproduced |
| The Hjorth transform does not affect the results | Partially reproduced (depends on the seed) |
| Only components before 80 ms are specific | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Most outcomes turn on one detail. The Methods size a cluster by the sum of its p-values, and as
written that discards the strongest effects, whose p-values sum to almost nothing. The notebook also
shows every result with the usual sum of the test statistic, which is much closer to the paper's
figures. The authors would have to say which one they used.

Checks made on the data: counts of participants, recordings and pulses; the delay from marker to
pulse; the side of the head where the coil's artifact is largest, for each site; duplicated
recordings; channel names; electrodes at the amplifier's limit.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/freedberg-2020-01.yaml`](../../attempts/freedberg-2020-01.yaml).

- `reproduce_freedberg_2020.ipynb`: the analysis. It takes about 26 minutes and streams 48 GB.
- `tep.py`: reading the recordings, cleaning (interpolation, channel removal, two rounds of FastICA
  with TESA's rules), spatial transforms, similarity, and the cluster test. It also holds the list
  of components changed in the review by eye.
- `judge.py`: the criteria of the claims file, applied to the clusters.
E
python tools/entry.py all entries/freedberg-2020 2>&1 | tail -15; date -u; ls executed/freedberg-2020
```

```
Installed kernelspec registry-freedberg-2020 in executed/freedberg-2020/.venv/share/jupyter/kernels/registry-freedberg-2020
0 error(s)
pass  reproduce_freedberg_2020.ipynb  (1508 s)
Thu Dec 31 05:03:15 UTC 2026
reproduce_freedberg_2020.ipynb
result.json
```

**Agent**

The clean run passes in 25 minutes. I'll compare its outputs with the development run I wrote the conclusions from.

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat,os,re,difflib
nb=nbformat.read("executed/freedberg-2020/reproduce_freedberg_2020.ipynb",4)
out=[]
for c in nb.cells:
    if c.cell_type=="code":
        out.append("##### "+str(c.metadata.get("tags")))
        for o in c.outputs:
            if o.output_type=="stream": out+= [("STDERR " if o.name=="stderr" else "")+l for l in o.text.split("\n")]
            elif o.output_type=="error": out.append("ERROR")
open(os.environ["TMPDIR"]+"/w/exec.txt","w").write("\n".join(out))
print([l for l in out if l.startswith("STDERR") or "ERROR" in l][:8])
print([l for l in out if l.startswith("OUTCOME")])
E
cd $TMPDIR/w; v/bin/python -W ignore dev.py > dev2.out 2>&1; diff <(grep -v '^$' dev2.out | sed 's/^##### .*/#/') <(grep -v '^$' exec.txt | sed 's/^##### .*/#/') | head -60; grep -n -A14 "values under the five" exec.txt | grep -v "^--" | cut -c1-260 | head -130
```

```
["STDERR entries/freedberg-2020/tep.py:418: FutureWarning: Montage name 'standard_1005' is deprecated and will be removed in MNE 1.14. Use 'colin27_1005' instead.", 'STDERR   p = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]', "STDERR entries/freedberg-2020/tep.py:418: FutureWarning: Montage name 'standard_1005' is deprecated and will be removed in MNE 1.14. Use 'colin27_1005' instead.", 'STDERR   p = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]', "STDERR entries/freedberg-2020/tep.py:418: FutureWarning: Montage name 'standard_1005' is deprecated and will be removed in MNE 1.14. Use 'colin27_1005' instead.", 'STDERR   p = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]', "STDERR entries/freedberg-2020/tep.py:418: FutureWarning: Montage name 'standard_1005' is deprecated and will be removed in MNE 1.14. Use 'colin27_1005' instead.", 'STDERR   p = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]']
['OUTCOME by the criterion (best of the 64 combinations): not_reproduced', 'OUTCOME by the criterion (best of the 64 combinations): partially_reproduced', 'OUTCOME by the criterion (best of the 64 combinations): partially_reproduced', 'OUTCOME by the criterion (main combination): not_reproduced', 'OUTCOME by the criterion (main combination): partially_reproduced', 'OUTCOME by the criterion (best of the 64 combinations): partially_reproduced', 'OUTCOME by the criterion (best of the 64 combinations): reproduced', 'OUTCOME by the criterion (best of the 64 combinations): partially_reproduced', 'OUTCOME by the criterion (best of the 64 combinations): reproduced', 'OUTCOME by the criterion (main combination): not_reproduced']
3c3,60
< 20 participants read, cleaned and compared in 0.0 min
---
> STDERR entries/freedberg-2020/tep.py:418: FutureWarning: Montage name 'standard_1005' is deprecated and will be removed in MNE 1.14. Use 'colin27_1005' instead.
> STDER
[... 186 more lines not kept]
```

**Agent**

Apart from warning lines, I need to confirm the two runs agree, and see the remaining per-seed values.

**Agent calls Bash**

```bash
cd $TMPDIR/w; diff <(grep -v '^$' dev2.out | sed 's/^##### .*/#/') <(grep -v 'STDERR' exec.txt| grep -v '^$' | sed 's/^##### .*/#/'); sed -n '631,800p' exec.txt | grep -A6 "values under\|five seeds" | cut -c1-230; v/bin/python -W ignore -c "
import mne,numpy as np
a,b=[mne.channels.make_standard_montage(n).get_positions()['ch_pos'] for n in ('standard_1005','colin27_1005')]
print(mne.__version__,len(a),a.keys()==b.keys(),max(abs(a[k]-b[k]).max() for k in a))"; grep -i '^mne' ~/work/encore-registry/encore-registry/entries/freedberg-2020/requirements.lock.txt
```

```
3c3
< 20 participants read, cleaned and compared in 0.0 min
---
> 20 participants read, cleaned and compared in 18.9 min
198c198
< cluster tests in 6.0 min; 64 combinations of O1 to O5, main one ('t', 'same index', 'hjorth4', 'interp', 'rules')
---
> cluster tests in 5.8 min; 64 combinations of O1 to O5, main one ('t', 'same index', 'hjorth4', 'interp', 'rules')
689c689
< notebook time 6 min
---
> notebook time 25 min
  values under the five seeds, ('t', 'same index', 'hjorth4', 'interp', 'eye')
       partially_reproduced {'first': [49, 57, 181, 76, 29, 26], 'active_active': 95.67, 'active_sham': 43.67, 'reading': ''}
       not_reproduced {'first': [48, None, 181, 76, 29, 26], 'active_active': None, 'active_sham': 43.67, 'reading': ''}
       partially_reproduced {'first': [49, 68, 181, 76, 29, 26], 'active_active': 99.33, 'active_sham': 43.67, 'reading': ''}
       not_reproduced {'first': [49, None, 181, 96, 29, 26], 'active_active': None, 'active_sham': 50.33, 'reading': ''}
       not_reproduced {'first': [48, None, 181, 76, 29, 26], 'active_active': None, 'active_sham': 43.67, 'reading': ''}
VARIANT, sum of the statistic (does not decide)
--
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/make_standard_montage("standard_1005")/make_standard_montage("colin27_1005")/' entries/freedberg-2020/tep.py; grep -n colin27 entries/freedberg-2020/tep.py
cd $TMPDIR/w; python3 - <<'E'
s=open("build.py").read()
s=s.replace('''        print("  outcome under the five seeds:", [outcome(k, size) for k in range(5)])
        b =''','''        print("  outcome under the five seeds:", [outcome(k, size) for k in range(5)])
        if decide == "any":
            print("  combinations of the 64 that give that outcome, by seed:",
                  [sum(f(J.kept(RES[k][c], size), c, k)[0] == outcome(k, size) for c in J.COMBOS) for k in range(5)])
        b =''')
open("build.py","w").write(s)
t=open("texts.py").read()
t=t.replace("PPC-DLPFC (0.074) is no\nlower than the active-sham comparisons.","PPC-DLPFC (0.074) is about the\nsame as M1 active-sham (0.074).")
open("texts.py","w").write(t)
E
python3 build.py nb/t.ipynb; cp nb/t.ipynb ~/work/encore-registry/encore-registry/entries/freedberg-2020/reproduce_freedberg_2020.ipynb
cd ~/work/encore-registry/encore-registry
cat > questions/freedberg-2020.yaml <<'E'
# Question from attempt freedberg-2020-01 (author, 2026-12-31) about the claims file
# claims/freedberg-2020.yaml, asked under docs/protocol.md, Author, step 1.6. The attempt tests the
# claims as the file has them.
paper: doi:10.1371/journal.pone.0216185
questions:
- claim: fig1-sham-lower-amplitude
  asked: 2026-12-31
  question: Open detail O5 (a) runs all the default rules of tesa_compselect in both rounds of ICA. The
    Methods say what round 1 was for, which M1 of the claims file leaves out. Should O5 also list the
    reading in which round 1 rejects only the pulse-related components (the TMS-evoked muscle rule
    of tesa_compselect) and round 2 applies all the rules?
  passage: Methods, Data preprocessing - "The first round of ICA included an automated artifact
    detection algorithm (tesa_compselect) to remove large pulse-related artifacts. The second round
    was performed to eliminate small artifacts not rejected during the first round."
  why: Under that reading the sham amplitudes are 11.0, 12.5 and 17.3 uV, all within tolerance of 10.9,
    12.5 and 17.9, and sham is below active at every site, so the claim would be reproduced. Under
    the readings the file lists they are 9.3 to 11.1 and 15.9 to 17.2 uV and it is partially
    reproduced. O5 is shared by all claims except fig4-topographies-converge, whose criterion
    does not name it. The notebook shows the reading for each of them as a variant that does
    not decide.
E
python - <<'E'
import json
d=json.load(open("schemas/attempt.schema.json"));print(json.dumps(d.get("$defs",d.get("properties")),indent=0)[:6500])
E
python tools/entry.py all entries/freedberg-2020 2>&1 | tail -4; date -u
```

```
418:    p = mne.channels.make_standard_montage("colin27_1005").get_positions()["ch_pos"]
{
"schema_version": {
"const": 3
},
"id": {
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
},
"datasets": {
"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").",
"type": "array",
"minItems": 1,
"items": {
"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.",
"type": "object",
"additionalProperties": false,
"required": [
"archive",
"id",
[... 285 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo ` branch `attempt/freedberg-2020`). Follow `docs/protocol.md` exactly (version **`pilot-20`**), do Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/freedberg-2020`. Target: doi:10.1371/journal.pone.0216185 (Freedberg et al. 2020) on OPENNEURO:ds001849 snapshot 1.0.2 (DOI 10.18112/openneuro.ds001849.v1.0.2). `claims/freedberg-2020.yaml` binds (16 claims; never change statement/expected/criterion). Final message is a concise report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions made and questions for the paper's authors; questions asked of a reader; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed.

Constraints (user's, still in force):
- "Do not verify your own work." "Do not commit or push: the workflow commits your changes."
- "do not read docs/pilot-notes.md or other attempts"; only fouke-2025 files allowed as format examples.
- "Do not download files to disk, and do not read the bucket's unversioned keys". Read anonymously at `urls[0]`, into memory.
- Lock/check/run with `python tools/entry.py lock|all entries/<name>`; `uv` installed.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52892125640". Date 2026-12-31.
- Prose: plain, no em dashes, never the word "rather", no bold except "**Result: ...**" openers. YAML plain scalars must not contain ": ".
- Never choose a claim's method silently; cite paper passages; ask a reader only when the claims file is believed to misread the paper.
- Run every command in the foreground and wait; time long commands on a subset first.
- Time: started 03:14 UTC, stopped at 08:14; at 07:29 UTC stop analysing and finish. Check `date -u`. Last clock seen 05:03 UTC (now about 05:06).
- System: keep user/project details out of requests to outside services (generic User-Agent "python-client"); use $TMPDIR for temp files; sandbox default on; don't touch placeholders in git. Use they/them for people. System reminders: make slow commands faster/split where safe, without skipping checks; ask before deleting things I didn't create.

## 2. Key Technical Concepts
- TMS-EEG pipeline in Python: epoch -1.5..3 s, cut -1..15 ms, cubic fit on 20 ms each side (TESA `tesa_interpdata` default), resample to 1000 Hz, kurtosis z > 5 (EEGLAB pop_rejchan style), de-mean, two rounds symmetric tanh FastICA (identity start, no randomness), TESA `tesa_compselect` default rules at TESA commit d9d088ee0c6a4cbec1013b374321350a6a3885c1 (2017-10-13, newest before dataset files of 9 Apr 2019; TESA changed its muscle rule 11 Apr 2019; tmsMuscle 8 in 11-30 ms, blink 2.5, move 2, muscle 0.6 in 30-100 Hz, elecNoise 4), 1-100 Hz and 58-62 Hz Butterworth order 4, baseline -100..-10, average reference, Hjorth, cosine similarity of binarized derivatives (1000 draws of 50 trials), cluster test.
- Readings: O1 test (t, paired t, rank-sum, signed-rank), O2 baseline (same index, mean), O3 (hjorth4, spline laplacian), O4 (interp, left out), O5 ("rules" = (a), "eye" = (b) agent's review, "pulse" = variant outside the claims file: round 1 rejects only TMS-muscle rule), O6 window. 64 combinations (COMBOS), 32 OUTSIDE (pulse), PLAIN (no Hjorth). MAIN = ('t','same index','hjorth4','interp','rules').
- M5 as written sums p-values ("by_p", decides); summed statistic ("by_stat") is a variant that does not decide.
- Seeds: SEED_W=crc32("freedberg-2020/fig5-repeatability-duration"), SEED_B=crc32("freedberg-2020/fig6-common-epochs"), +1000..4000; draws use `[seed, participant]`, permutations `[seed, 100+curve]`.
- Outcome rule: where the criterion says "under one combination", best of 64; otherwise main combination.

## 3. Files and Code Sections
Created by me (all new; no pre-existing file was modified):
- `entries/freedberg-2020/tep.py`: loading, cleaning, EYE review list (185 entries in 100 recordings, 145 +, 40 -, with fingerprints), spatial operators, similarity, cluster test, `run_all`. Line ~418 (formerly 271) `mne.channels.make_standard_montage("standard_1005")` emits a FutureWarning flood; **`colin27_1005` verified identical positions in mne 1.13.2 (343 channels, max difference 0.0), and 1.13.2 is the locked version**, so swap it (also mention "standard 10-05 template" is unchanged).
- `entries/freedberg-2020/judge.py`: criteria functions.
- `entries/freedberg-2020/reproduce_freedberg_2020.ipynb`: built by `$TMPDIR/w/build.py` + `$TMPDIR/w/texts.py` (TMPDIR=/tmp/claude-1001; build with `cd $TMPDIR/w && python3 build.py nb/t.ipynb` then copy). Finding cell tags: `finding-markers`, `finding-railed`, `finding-metadata`; also `sanity`, `cluster-test`, `claim:<id>`.
- `entries/freedberg-2020/{README.md, entry.yaml (runtime_minutes 26), requirements.in, requirements.lock.txt}` (Python 3.13).
- `executed/freedberg-2020/` from the clean run (git-ignored).
- Dev scratch in `$TMPDIR/w` (venv `v`, `comp/*.pkl` ~4 GB, `full1.pkl`, `full9.pkl`, `dev.py` runs the notebook code with cached stage results, `exec.txt`): derived results cached during development plus small .set-header survey json; no raw recordings saved to disk. Disclose in report.
- NOT YET WRITTEN: `attempts/freedberg-2020-01.yaml`, `questions/freedberg-2020.yaml`.

Format of attempts (from fouke-2025-01.yaml, schema_version 3): `schema_version, id, datasets[{archive,id,version,doi,relation}], paper, date, entry, provenance{kind,accountable{name},agent{harness,model,protocol},runner{platform,url}}, inputs[{what,source}], outcomes[{claim,outcome,notebook,output: "claim:<id>",measured,assumed,seed_sensitive,notes,deviations[]}], findings[{kind,about,severity,statement,notebook,output,versions?}]`. Check `schemas/attempt.schema.json` / `record.schema.json` for allowed fields (dataset relation is `primary`; archive `openneuro`; version "1.0.2"). `about` only for kinds `selection_undocumented`/`other` as the protocol says (check schema). Question format: `paper:`, `questions:` list of `claim, asked, question, passage, why`.

## 4. Errors and fixes
- `clean()` kept flat channels (NaN kurtosis): now removed as bad.
- Loader diagnostics (lag, decay) computed after interpolation: moved before the fill; now correct.
- Slow cluster/similarity code: vectorised; checked identical (0 of 194 cluster results differed; similarity max diff 4e-5; repeated check 0 differ).
- One `cat` of claims failed from a bwrap sandbox glitch; rerun fine.
- Docstring claim of "no exact zeros" corrected (58 occurred in the first 100 draws).
- No user feedback received beyond the initial message.

## 5. Problem Solving: checks run and results
- `tools/entry.py lock`: ok. `check`: 0 errors. `all`: **pass, 1508 s** (18.9 min data stage + 5.8 min tests).
- Comparison of clean run with dev run: outputs identical except timings and FutureWarning stderr lines.
- All 185 eye-review components were found again; ICA max 126 iterations (limit 1000); memory about 1.4 GB per worker.
- Data checks: 120 recordings, 20 participants x 6; 5000 Hz; sizes fit headers; channel names fit Figure 1; no shared pulse intervals or checksums; pulse 0.2 ms after marker (single trials -1.4 to 0.4); artifact further right for DLPFC than M1/PPC in 20/20 (active and sham); bad channels mean 1.12, 0 to 4 (raw kurtosis up to 22); railed electrodes over half the time in 5 recordings: sub-05 ppcactive TP10, sub-05 ppcsham TP10, sub-10 ppcactive TP10, sub-18 dlpfcsham FP1 and P3, sub-19 ppcactive FC1. Markers without pulse: sub-02 M1 active 2, sub-07 M1 active 3, sub-15 M1 active 2, sub-19 PPC active 2 (9 in 4 recordings); sub-07 M1 active 104 markers/101 usable against 150; sub-04 PPC active 151 with first too near the start. No README, participants.tsv, events.tsv, electrodes.tsv; marker R128 undescribed; all 120 .set name a nonexistent data file (`ses-` against `acq-`). BIDSVersion "2.7.0" does not exist (seen in dataset_description).

Outcomes by the criterion (executed notebook):
| claim | outcome | key numbers |
|---|---|---|
| fig1-active-amplitude | partially | main (a) 13.0, 12.3, 25.8; (b) 12.3, 10.0, 22.7; never all three |
| fig1-sham-lower-amplitude | partially | 9.3, 10.9, 15.9, lower than active everywhere; pulse variant 11.0, 12.5, 17.3 all in tolerance |
| fig4-topographies-converge | reproduced (assumed) | r 0.12,-0.00,0.04,0.88,0.93,0.92,0.93,0.70 (20..300 ms), 0.66, 0.57; pre-pulse reference 0.51 |
| fig5-repeatability-peaks-early | reproduced | 22, 20, 19 ms, same for all seeds; 18-22 all readings; no-Hjorth 37, 20, 136 |
| fig5-repeatability-duration | not_reproduced | 0 of 64; by_stat 15 ms start, ends 334/289/425, mean 349 (seeds 345 to 379) |
| fig5-repeatability-drop | reproduced (assumed) | (a) 127,146,135 mean 136; (b) 155; same all seeds |
| fig6-common-epochs | partially | 2 of 64 (100-134, 101-132); by_stat 64 of 64 (100-147), 6 overlap 230-233 |
| fig6-rise-onsets | partially, **seed_sensitive** | 3 of 64; (b) 81/87/90, (c) 77/85/86; no second; seed outcomes partially, reproduced, partially, partially, partially; by_stat 19 of 64 reproduced |
| fig6-early-similarity-by-comparison | not_reproduced | main ms [12,0,0,0,14,0]; by_stat [26,23,18,0,22,10], 7 of 64 reproduced |
| fig6-no-common-early-epoch | partially | main mean all 0.39, active 1.0, max 1 (seeds 0.33-0.62, max 1); 8 of 64 reproduced; by_stat 1.5/2.15/5 |
| fig6-first-onset-by-comparison-type | partially | 15 of 64 with Figure 6 order; e.g. ('t','same index','hjorth4','interp','eye') active-active 95.67, sham 43.67; by_stat 42 of 64, main 48/62 |
| fig6-similarity-decay | reproduced | 2 of 64 (253.5, 247.7); by_stat main 249.7, 38 of 64; single combination is not stable across seeds but best-of-64 is reproduced in all five |
| fig6-m1-ppc-early-similarity | partially | 15 of 64 (e.g. 49-163); main 69-253; by_stat 29-42 |
| fig6-m1-dlpfc-dissimilar-until-112 | reproduced | 5 of 64 (101-108, all "left out"); main 181; by_stat 58; PPC-DLPFC 91-240 |
| hjorth-does-not-change-results | partially, **seed_sensitive**, assumed | 3 of 4 same; second seed gives 4 of 4 (reproduced) |
| early-components-site-specific | not_reproduced | main 0 early, 0 late; by_stat 0/43, reproduced in 62 of 64 |
All other cluster-based outcomes are the same under five seeds. Set `assumed: true` where the outcome rests on open choices (cluster claims, fig4, drop, hjorth, amplitude where relevant).

## 6. All user messages
Only one substantive user message: the initial task instruction (content captured in section 1, including the constraints quoted there), with the system reminders about git status and attribution (Co-Authored-By: Claude Opus 5.6 lines, only relevant if committing, which is not to be done). Then the dataviz skill load text and this summary request.

## 7. Pending Tasks
1. Change montage name to `colin27_1005` in `tep.py` to silence the warning flood (optional small text fixes at the same time), then re-run `python tools/entry.py all entries/freedberg-2020` (about 26 min) and confirm outputs still match (compare with `dev2.out`/`exec.txt`; no STDERR). Update the README/conclusions only if numbers move.
2. Write `questions/freedberg-2020.yaml`: ask whether O5 omits the paper's passage (Methods, Data preprocessing: "The first round of ICA included an automated artifact detection algorithm (tesa_compselect) [12] to remove large pulse-related artifacts."), i.e. a reading where round 1 rejects only pulse-related components; claim fig1-sham-lower-amplitude (would change partially to reproduced).
3. Write `attempts/freedberg-2020-01.yaml` with all 16 outcomes, deviations (Python not EEGLAB; TESA commit and old rules; kurtosis z assumption supported by 0-3 count; template positions; agent's eye review; sub-07 101 pulses; markers without pulse dropped; drop end of significance taken from summed statistic/paper; rule for best-of-64; etc.), inputs (TESA repo github.com/nigelrogasch/TESA at commit d9d088ee0c6a4cbec1013b374321350a6a3885c1; perhaps the MNE template positions), and findings:
   - data: metadata (no README/participants/events/electrodes, R128 undescribed) `metadata_insufficient`; markers without pulse and sub-07 count (minor); railed electrodes unflagged (minor); .set names wrong data file `format_error` (minor); possibly EEGReference/BIDSVersion.
   - paper: `methods_unavailable` asking the authors which cluster size they summed (p or statistic), pointwise test, baseline value, Hjorth neighbours, removed channels, components rejected by eye, round-1 rules, how 136/90/196 ms latencies were taken; `paper_inconsistency` for summed p being unable to mark Figure 5's strongest clusters, and for the 30/89 ms onset text against Figure 6.
4. Run `python tools/entry.py check entries/freedberg-2020`, the claims/schema checks, then `python tools/entry.py handover entries/freedberg-2020`; confirm `git status` shows only intended files; also check prose for em dashes and the word "rather".
5. Give the final report (sections 1 to 4 above). Protocol points to list: best-of-combinations meaning for partial outcomes; claims-file O5 omits a reading; p-sum test literal against its citation; seeds when many claims share curves; seed sensitivity with best-of-64; hand-made review list versus "no embedded numbers"; caching derived arrays for development; end-of-significance undefined when no cluster; time/runner notes (48 GB streamed; "under ten minutes" aim not met, 25 min).

## 8. Current Work
Had just compared the clean run with the dev run (identical apart from timings and the repeated `FutureWarning: Montage name 'standard_1005' is deprecated`) and verified that `colin27_1005` gives identical positions in the locked mne 1.13.2. No edit for this has been made yet.

## 9. Optional Next Step
Edit `tep.py` to use `colin27_1005`, write the question and attempt files (they can be drafted before or during preparation of the re-run), re-run `all` in the foreground, then `check` and `handover`, and send the final report. From the task: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/52f5fa17-2456-4354-b467-0e1ca9e9fb6e.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry
python - <<'E'
import json
d=json.load(open("schemas/attempt.schema.json"))["properties"]
print(json.dumps({k:v for k,v in d.items() if k in("outcomes","inputs","findings","reviews")})[3200:12000])
E
grep -n "finding\|deviation\|inputs" docs/protocol.md | cut -c1-600 | head -60
```

```
: {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.", "enum": ["data", "paper"]}, "severity": {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included. `none`: no problem, a check that passed, which attempts before pilot-20 could record and later ones may not (a check that passed is not a finding). Required from protocol pilot-18.", "enum": ["critical", "major", "minor", "none"]}, "datasets": {"description": "For a finding about the data, in an attempt that used several datasets: the folders of the datasets it is about (000147, crcns-hc-18). Unset: the attempt's one dataset, or all of them.", "type": "array", "minItems": 1, "items": {"type": "string"}}, "versions": {"description": "For a finding about th
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry
ls executed/freedberg-2020; python - <<'E'
import json,glob
nb=json.load(open(glob.glob("executed/freedberg-2020/*.ipynb")[0]))
for c in nb["cells"]:
    t=[x for x in c["metadata"].get("tags",[])]
    if c["cell_type"]=="code" and t:
        print("=====",t)
        for o in c["outputs"]:
            s="".join(o.get("text",[]))
            if s: print(("[ERR]" if o.get("name")=="stderr" else "")+s[:3300])
E
```

```
<persisted-output>
Output too large (50.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/52f5fa17-2456-4354-b467-0e1ca9e9fb6e/tool-results/bsxp8ss3m.txt

Preview (first 2KB):
reproduce_freedberg_2020.ipynb
result.json
===== ['sanity']
Recordings: 120 from 20 participants, each with ['m1active', 'ppcactive', 'dlpfcactive', 'm1sham', 'ppcsham', 'dlpfcsham']
Sampling rate (Hz): [5000] ; .fdt sizes fit the header: True ; the 30 channel names and their order fit Figure 1: True
Event types: ['R128+boundary'] ; electrode coordinates stored in any file: 0
             recordings  markers_min  markers_max  used_min  used_max  minutes  isi_median  isi_min
cond                                                                                               
m1active             20          104          152       101       150    14.94        4.99     4.25
ppcactive            20          150          152       150       150    15.22        5.04     4.25
dlpfcactive          20          150          150       150       150    15.22        5.00     4.25
m1sham               20           50           50        50        50     4.92        5.03     4.26
ppcsham              20           50           50        50        50     5.13        5.00     4.25
dlpfcsham            20           50           50        50        50     4.69        4.99     4.25

Recordings whose markers are not 150 (active) or 50 (sham), or with markers that have no pulse:
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat attempts/fouke-2025-01.yaml | cut -c1-500 | head -150; cat claims/freedberg-2020.yaml | sed -n '1,140p'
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
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; ls paper* 2>/dev/null; grep -n -i -o ".\{250\}tesa_compselect.\{900\}" $(ls paper/*0216185*) | head; sed -n 316,362p docs/protocol.md; sed -n 380,410p docs/protocol.md; sed -n 495,640p docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/52f5fa17-2456-4354-b467-0e1ca9e9fb6e/tool-results/bsxp8ss3m.txt; grep -c ERR $f; sed -n '20,400p' $f | cut -c1-420 | head -c 24000
```

```
0
   7  m1active      104         3   101
  15  m1active      152         2   150
  19 ppcactive      152         2   150

Pulse after its marker (ms): medians 0.2 to 0.2, single trials -1.4 to 0.4
Pairs of recordings with the same pulse intervals: 0 ; .fdt files with the same checksum: 0

Side of the coil: log size of the artifact's decay (5 to 12 ms), left minus right electrodes, mean over participants
m1active       1.08
ppcactive      1.09
dlpfcactive   -0.13
m1sham         0.39
ppcsham        0.57
dlpfcsham     -0.19
  participants where DLPFC (right) active is further right than both M1 and PPC (left): 20 of 20
  participants where DLPFC (right) sham is further right than both M1 and PPC (left): 20 of 20

Channels removed per recording by the kurtosis z score: mean 1.12, 0 to 4  {0: 31, 1: 55, 2: 24, 3: 9, 4: 1}
  with raw kurtosis above 5: mean 0.65, 0 to 22   (paper: one per participant and condition, 0 to 3)
[... 293 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/52f5fa17-2456-4354-b467-0e1ca9e9fb6e/tool-results/bsxp8ss3m.txt; sed -n '20,2000p' $f | cut -c1-420 | tail -c +24001 | head -c 27000
```

```
20)  230-233: 0.084 (14/20)  500-1000: -0.000 (12/20)   largest at 120 ms
  M1-DLPFC        15-80: 0.047 (17/20)  126-152: 0.217 (19/20)  230-233: 0.053 (13/20)  500-1000: 0.000 (8/20)   largest at 124 ms
  PPC-DLPFC       15-80: 0.074 (18/20)  126-152: 0.221 (18/20)  230-233: 0.053 (13/20)  500-1000: -0.001 (8/20)   largest at 130 ms
  M1 act-sham     15-80: 0.074 (18/20)  126-152: 0.172 (18/20)  230-233: 0.074 (15/20)  500-1000: -0.000 (9/20)   largest at 118 ms
  PPC act-sham    15-80: 0.083 (20/20)  126-152: 0.170 (18/20)  230-233: 0.068 (15/20)  500-1000: 0.003 (11/20)   largest at 120 ms
  DLPFC act-sham  15-80: 0.075 (20/20)  126-152: 0.268 (20/20)  230-233: 0.073 (15/20)  500-1000: 0.000 (8/20)   largest at 132 ms

plotted range: -0.05 to 0.32

===== ['claim:fig6-rise-onsets']
M5 AS WRITTEN, sum of p
  main combination: not_reproduced {'a': (None, None), 'b': (None, None), 'c': (None, None)}
  64 combinations: {'not_reproduced': 61, 'partially_reproduced': 3}; variant outside the claims file, 32 combinations with the pulse rule only in round 1: {'not_reproduced': 31, 'partially_reproduced': 1}
     partially_reproduced ('paired t', 'same index', 'hjorth4', 'left out', 'eye') {'a': (122.5, None), 'b': (80.67, None), 'c': (77.17, None)}
     partially_reproduced ('paired t', 'same index', 'laplacian', 'left out', 'rules') {'a': (107.83, None), 'b': (87.0, None), 'c': (85.33, None)}
     partially_reproduced ('signed-rank', 'same index', 'laplacian', 'interp', 'eye') {'a': (107.83, None), 'b': (89.83, None), 'c': (86.17, None)}
  outcome under the five seeds: ['partially_reproduced', 'reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']

  combinations of the 64 that give that outcome, by seed: [3, 1, 6, 5, 4]
  values under the five seeds, ('paired t', 'same index', 'hjorth4', 'left out', 'eye')
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/(tesa_compselect) to remove/(tesa_compselect) [12] to remove/' questions/freedberg-2020.yaml; cat entries/freedberg-2020/README.md; cat entries/freedberg-2020/entry.yaml | cut -c1-600; date -u
```

```
# Freedberg et al. (2020) from OpenNeuro ds001849

Tests the findings of [Freedberg et al. (2020)](https://doi.org/10.1371/journal.pone.0216185) on
[OPENNEURO:ds001849](https://openneuro.org/datasets/ds001849/versions/1.0.2), snapshot 1.0.2, which
holds the EEG of 20 participants during active and sham TMS over left M1, left posterior parietal
cortex (PPC) and right dorsolateral prefrontal cortex (DLPFC).

| Claim | Outcome |
|---|---|
| Active responses of 13.9, 12.9 and 23.0 uV | Partially reproduced |
| Sham responses are smaller, 10.9, 12.5 and 17.9 uV | Partially reproduced |
| Scalp maps differ until 60 ms and converge by 100 ms | Reproduced |
| Repeatability is highest just after the pulse | Reproduced |
| Repeatability is significant from 15 ms to 318 to 381 ms | Not reproduced |
| Repeatability drops at a mean of 136 ms | Reproduced |
| Two epochs are common to all six comparisons | Partially reproduced |
| The rises to them start at 90 and 196 ms | Partially reproduced (depends on the seed) |
| Similarity before 80 ms in four of six comparisons | Not reproduced |
| No epoch before 80 ms is common to all | Partially reproduced |
| First onsets near 30 and 89 ms by type of comparison | Partially reproduced |
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python - <<'E'
import yaml
for c in yaml.safe_load(open("claims/freedberg-2020.yaml"))["claims"]:
    print("##",c["id"],"|",c["statement"],"\nEXP",[ (e.get("quantity"),e["value"],e.get("tolerance")) for e in c.get("expected",[])],"\nCRIT",c["criterion"],"\n")
E
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python - <<'E'
import json
nb=json.load(open("entries/freedberg-2020/reproduce_freedberg_2020.ipynb"))
for c in nb["cells"]:
    if c["cell_type"]=="markdown": print("".join(c["source"])[:2600],"\n----")
E
```

```
Exit code 1
## fig1-active-amplitude | Active TMS evokes group-level potentials at all three sites, with maximum peak-to-peak amplitudes across the scalp of 13.9 uV (M1), 12.9 uV (PPC) and 23.0 uV (DLPFC). 
EXP [('maximum peak-to-peak amplitude, active M1', 13.9, 1.39), ('maximum peak-to-peak amplitude, active PPC', 12.9, 1.29), ('maximum peak-to-peak amplitude, active DLPFC', 23.0, 2.3)] 
CRIT Preprocessing as M1, all trials of each condition averaged per participant and then across participants (Methods, Data preprocessing, last sentences), without the Hjorth transform, which the Methods apply only before the similarity analysis. The paper does not define "peak-to-peak across the scalp". The readings are (a) the largest difference, over time points from 15 to 500 ms (the span Figure 1 plots), between the highest and lowest channel at the same time point, which the traces of Figure 1 agree with (about 8.3 and -5.6 uV near 170 ms for M1); (b) the largest single-channel difference between its maximum and minimum in that window. Reproduced when, under one reading, all three values are within tolerance; partially reproduced when one or two are. The paper names no test for "significant", so none is judged. Open details O4 and O5 apply. 

## fig1-sham-lower-amplitude | Sham TMS also evokes potentials at all three sites, with lower amplitude than active TMS (M1 10.9 uV, PPC 12.5 uV, DLPFC 17.9 uV). 
EXP [('maximum peak-to-peak amplitude, sham M1', 10.9, 1.09), ('maximum peak-to-peak amplitude, sham PPC', 12.5, 1.25), ('maximum peak-to-peak amplitude, sham DLPFC', 17.9, 1.79)] 
CRIT Measured as in fig1-active-amplitude, with the same two readings. Reproduced when, under one reading, sham is lower than active at every site and all three sham values are within tolerance; partially reproduced when sham is lower at every site but a value is outside its tolerance. The paper reports no test of the difference. 

## fig4-topographies-converge | Scalp maps of the six conditions dif
[... 14 more lines not kept]
```

```
# Reproducing Freedberg et al. (2020) from OpenNeuro ds001849

**Paper.** Freedberg M, Reeves JA, Hussain SJ, Zaghloul KA, Wassermann EM (2020). Identifying site- and
stimulation-specific TMS-evoked EEG potentials using a quantitative cosine similarity metric. *PLoS ONE* 15(1): e0216185.
[doi:10.1371/journal.pone.0216185](https://doi.org/10.1371/journal.pone.0216185). The claims file was written from the
version of record in PubMed Central (PMC6957143). The paper links no code.

**Dataset.** [OPENNEURO:ds001849](https://openneuro.org/datasets/ds001849/versions/1.0.2), snapshot 1.0.2,
doi:10.18112/openneuro.ds001849.v1.0.2. The paper names the accession number and no version. 1.0.2 is the most recent
snapshot, and its CHANGES file says that 1.0.1 and 1.0.2 only added the citation. Files are read at the addresses pinned
to the snapshot, into memory.

**What it holds.** Continuous 30-channel EEG at 5000 Hz of 20 participants in six recordings each: active and sham TMS over
left M1, left posterior parietal cortex (PPC) and right dorsolateral prefrontal cortex (DLPFC). This is all the paper's EEG,
so all 14 claims are tested and none is blocked.

**Method.** The labels M1 to M6 (methods) and O1 to O6 (details the paper leaves open, with the readings it allows) are those
of the opening comment of the claims file. The first reading of each open detail is the main one. Where a criterion says
"under one combination of O1 to O5", the outcome is the best of the 64 combinations; elsewhere it is that of the main one.

[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n "all 14 claims\|14 claims" $TMPDIR/w/*.py; grep -rn "\b14\b" entries/freedberg-2020/README.md; python - <<'E'
import yaml
for c in yaml.safe_load(open("claims/freedberg-2020.yaml"))["claims"][5:]:
    e=c.get("expected",[])
    print("##",c["id"],"\nEXP",e if not isinstance(e,list) else [(x.get("quantity"),x["value"],x.get("tolerance")) if isinstance(x,dict) else x for x in e],"\nCRIT",c["criterion"],"\n")
E
sed -n 640,700p docs/protocol.md; ls questions | head; grep -n "questions/" -r tools/*.py | head -5
```

```
/tmp/claude-1001/w/texts.py:17:so all 14 claims are tested and none is blocked.
## fig5-repeatability-drop 
EXP {'quantity': 'mean latency of the drop in repeatability over the three sites', 'value': 136, 'tolerance': 13.6, 'unit': 'ms'} 
CRIT Group mean repeatability curves (M1 to M3). The paper does not say how the latency was taken or how large a drop is "large". The readings are (a) the start of the drop, the local maximum that precedes the largest fall of the curve between 80 and 250 ms, since the Discussion contrasts components before 136 ms with later ones; (b) the time of steepest fall in that window, with the slope taken over 20 ms. The window and the slope span are not in the paper. They are this file's choices, made to hold the drop drawn in Figure 5 (peaks at about 125 to 140 ms, troughs at about 170 to 190 ms), and the outcome is marked as resting on them. Reproduced when, under one reading, the mean over sites is within tolerance and at every site mean repeatability from 15 ms to the drop exceeds that from the drop to the end of significance; partially reproduced when only the second part holds. Open details O3 to O5 apply. 

## fig6-common-epochs 
EXP [('start of the first common epoch', 126, 12.6), ('end of the first common epoch', 152, 15.2), ('start of the second common epoch', 230, 23), ('end of the second common epoch', 233, 23.3)] 
CRIT Similarity curves of the six comparisons (M1 to M3) tested by M4 to M6. A common epoch is a run of time points significant in all six. Gaps of up to 5 ms within a run are bridged, because the paper reports one epoch from 126 to 152 ms although Figure 6 shows a gap of about 3 ms in it for PPC-DLPFC; the result without bridging is shown. Reproduced when, under one combination of O1 to O5, there are two common epochs and all four bounds are within tolerance; partially reproduced when a common epoch overlaps 126 to 152 ms but the rest does not hold. Not reproduced otherwise. 

## fig6-rise-onsets 
EXP [('mean onset o
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; R=$PWD
sed -i 's/so all 14 claims/so all 16 claims/' $TMPDIR/w/texts.py
(cd $TMPDIR/w && python3 build.py nb/t.ipynb && cp nb/t.ipynb $R/entries/freedberg-2020/reproduce_freedberg_2020.ipynb)
python - <<'E'
s=open("questions/freedberg-2020.yaml").read()
i=s.index("  why:")
s=s[:i]+'''  why: Under that reading the sham amplitudes (reading a of the criterion) are 11.0, 12.5 and 17.3 uV,
    all within tolerance of 10.9, 12.5 and 17.9, and sham is below active at every site, so the claim
    would be reproduced. Under the readings the file lists they are 9.3, 10.9 to 11.1 and 15.9 to 16.2
    uV, and it is partially reproduced. The reading does not fit better everywhere. Active DLPFC
    becomes 28.6 uV against the paper's 23.0, and more artifact may stay in the data. O5 is shared by
    most of the claims, and the notebook shows the reading for each as a variant that does not decide.
'''
open("questions/freedberg-2020.yaml","w").write(s)
E
cat > $TMPDIR/w/att.py <<'E'
import yaml
NB="reproduce_freedberg_2020.ipynb"
PIPE=("The pipeline is written in Python from the paper and from the code of TESA, not run in EEGLAB. Filter order (4), "
 "the anti-aliasing filter, the number of ICA components (the rank of the data) and the FastICA start are standard choices.")
KURT=("Channels are removed on a kurtosis z score above 5, as EEGLAB computes it. The paper says kurtosis above 5 (Methods, Data "
 "preprocessing). The z score removes 1.12 channels per recording, 0 to 4, near the paper's one, 0 to 3, and raw kurtosis would remove up to 22.")
TESA=("tesa_compselect's rules are those of TESA commit d9d088ee0c6a (October 2017), the newest before the dataset's files of April 2019, "
 "with default thresholds. The paper gives no version or thresholds.")
EYE=("The paper's author rejected the components of round 2 by eye and does not list them (Methods, Data preprocessing). The main "
 "reading uses the default rules in both rounds; the other adds a review by eye by this attempt's author, an AI agent, made before any similarity was computed.")
POS="Electrode positions are those of MNE's standard 10-05 template, as the dataset has none."
S07="sub-07 has 101 usable active M1 pulses, where the paper gives 150. Nine markers with no pulse behind them, in four recordings, are left out."
SHARE=("The random draws and permutations use the seeds of fig5-repeatability-duration (repeatability) and fig6-common-epochs (similarity), "
 "whose curves this claim shares, and not a seed of its own.")
BEST=("The criterion asks for one combination of O1 to O5, so the outcome is the best of the 64. The paper settles none of these details, "
 "so the outcome rests on the assumption that the combinations that give it are among those the authors could have used.")
MAIN=("The outcome is that of the main readings of O1 to O5 (two-sample t test, baseline sample with the same index, nearest four neighbours, "
 "interpolated channels, default rules), assumed because the claims file gives them as the best supported. All 64 combinations are shown.")
PSUM=("Clusters are sized by the sum of their p-values, as the Methods say (Statistical analyses). The usual sum of the statistic is a variant that does not decide.")
base=[PIPE,KURT,TESA,EYE,POS,S07]
Q=("The question for the authors (pointwise test, baseline value, Hjorth neighbours, removed channels, cluster size) is in the findings.")
O=[]
def add(c,o,notes,dev,measured=None,assumed=False,seed=False):
    d=dict(claim=c,outcome=o,notebook=NB,output="claim:"+c)
    if measured is not None: d["measured"]=measured
    if assumed: d["assumed"]=True
    if seed: d["seed_sensitive"]=True
    d["notes"]=notes; d["deviations"]=dev; O.append(d)
PR,R,N="partially_reproduced","reproduced","not_reproduced"
add("fig1-active-amplitude",PR,"Reading (a), across channels at one time, gives 13.0 (M1), 12.3 (PPC) and 25.8 uV (DLPFC) with the main readings; the last is 12% above the paper's 23.0. "
 "Reading (b), within one channel, gives 12.3, 10.0 and 22.7 uV, where PPC is out of tolerance. No choice of O4 and O5 puts all three in tolerance. DLPFC is the largest, as in the paper.",
 base+["Peak-to-peak across the scalp is not defined in the paper; both readings of the criterion are run, over 15 to 500 ms."],[13.0,12.3,25.8])
add("fig1-sham-lower-amplitude",PR,"Sham is below active at every site under every reading. Main reading (a) gives 9.3, 10.9 and 15.9 uV, 11 to 15% below the paper's 10.9, 12.5 and 17.9. "
 "When round 1 of ICA rejects only the pulse-related components, which the Methods say it was for, sham gives 11.0, 12.5 and 17.3 uV, all in tolerance, and the claim would be reproduced. "
 "The claims file does not list that reading, so it does not decide, and a reader is asked about it in questions/freedberg-2020.yaml. In single participants sham is below active in 16 (M1), 11 (PPC) and 17 (DLPFC) of 20.",
 base+["It is assumed, with the claims file, that round 1 rejects by all the default rules. The Methods say only that it was to remove large pulse-related artifacts (Methods, Data preprocessing)."],[9.3,10.9,15.9],True)
add("fig4-topographies-converge",R,"Mean correlation of the maps over the 15 pairs of conditions is 0.12, 0.00 and 0.04 at 20, 40 and 60 ms, 0.88 at 80 ms, 0.93, 0.92 and 0.93 at 100, 150 and 200 ms, and 0.70 at 300 ms. "
 "The cosine of signs gives the same order, and so does every reading of O4 and O5. The group maps before the pulse correlate at 0.51 on average.",
 base+["The paper judges the maps by eye. The measure (correlation, or cosine of signs) is the claims file's, and the outcome rests on it as an assumption."],None,True)
add("fig5-repeatability-peaks-early",R,"The group curves are largest at 22 ms (M1), 20 ms (PPC) and 19 ms (DLPFC), the same under all five seeds, and at 18 to 22 ms under every reading of O3 to O5. "
 "A second peak before 150 ms means that the decay is not monotonic. Without the Hjorth transform the maxima are at 37, 20 and 136 ms.",
 base+[SHARE])
add("fig5-repeatability-duration",N,"With clusters sized by summed p-values, none of the 64 combinations gives significance from 15 ms at all three sites, under any of five seeds. This comes from the size measure, not from a weak effect. "
 "In the main combination the first clusters run from 15 to 277, 242 and 399 ms with a smallest p below 1e-15, but their summed p (0.091, 0.160, 0.359) is under the threshold (0.35, 0.24, 0.38). "
 "With the summed statistic repeatability is significant from 15 ms at every site in all 64, to 334, 289 and 425 ms in the main one (mean 349, 345 to 379 over the seeds), which would be partially reproduced, as DLPFC lasts longer than the paper's 339 ms in every combination. "
 "No values are given as measured because two sites have no kept cluster in the main combination. "+Q,
 base+[PSUM])
add("fig5-repeatability-drop",R,"The largest fall starts at 127, 146 and 135 ms, a mean of 136 ms, under all five seeds. Reading (a) is in tolerance under all readings of O3 to O5 (130 to 143 ms) and other smoothing (127 to 136 ms). "
 "Reading (b), the steepest fall, gives a mean of 155 ms in the main combination. Mean repeatability before the drop is about twice that after it at each site.",
 base+[SHARE,"The paper does not say how the latency was taken. The window of 80 to 250 ms and the two readings are the claims file's, and the outcome rests on them as an assumption.",
 "The end of significance, needed for the second part, is taken from the summed statistic and, as a check, from the paper, since the test as written keeps no cluster for M1 and DLPFC in the main combination."],136.0,True)
add("fig6-common-epochs",PR,"Two of the 64 combinations have an epoch common to all six comparisons, 100 to 134 ms (paired t, same index, Laplacian, channels left out, default rules) and 101 to 132 ms (signed-rank, same index, Laplacian, interpolated, review by eye). Neither has a second epoch, and the main combination has none at all. "
 "The outcome is the same under five seeds (2 to 6 combinations). With the summed statistic all 64 have the first epoch (100 to 147 ms in the main one) and 6 have one that overlaps 230 to 233 ms. "
 "Similarity peaks at 118 to 132 ms in all six. No values are given as measured because no second epoch was found. "+Q,
 base+[PSUM,BEST],None,True)
add("fig6-rise-onsets",PR,"Three of the 64 combinations have a first common epoch to measure from. The mean onset before it is 108 to 123 ms under reading (a), 81, 87 and 90 ms under (b) and 77, 85 and 86 ms under (c), against 90. None has a second epoch, so there is no value for the 196 ms onset and none is given as measured. "
 "Outcomes under the five seeds are partially reproduced, reproduced, partially, partially and partially reproduced. The combination that comes first in the list (paired t, same index, nearest four, left out, review by eye) gives (b) 80.7, none, 83.2, 78.8 and none under them, always without a second onset. "
 "With the summed statistic 19 of 64 have both onsets in tolerance. "+Q,
 base+[PSUM,BEST,SHARE],None,True,True)
add("fig6-early-similarity-by-comparison",N,"In the main combination the number of significant points from 15 to 80 ms is 12 (M1-PPC), 0 (M1-DLPFC), 0 (PPC-DLPFC), 0 (M1 active-sham), 14 (PPC active-sham) and 0 (DLPFC active-sham). Two of the four comparisons that should have some have none. "
 "The outcome is the same under five seeds and in 60 of 64 combinations; the other 4 are partially reproduced. With the summed statistic M1-DLPFC (23 ms) and PPC-DLPFC (18 ms) do have significant points, and 7 of 64 combinations give the paper's pattern. Mean similarity is lowest for M1-DLPFC (0.047, others 0.074 to 0.083). "+Q,
 base+[PSUM,MAIN,SHARE],None,True)
add("fig6-no-common-early-epoch",PR,"No time point before 80 ms is significant in all six comparisons. In the main combination at most one is at a time (paper four), with a mean of 0.39 over all time points and 1.0 over those with any (paper two). Over five seeds the first mean is 0.33 to 0.62 and the maximum stays 1. "
 "Eight of 64 combinations are reproduced and 56 partially. With the summed statistic the main one gives means of 1.5 and 2.15 and a maximum of 5. "+Q,
 base+[PSUM,MAIN,SHARE],[0.39,1],True)
add("fig6-first-onset-by-comparison-type",PR,"In 15 of 64 combinations active-sham comparisons start before active-active ones, the order of Figure 6 and not that of the text. The first of them gives 43.7 ms and 95.7 ms (measured), against 30 and 89. No combination has both means in either order. "
 "The outcome is the same under five seeds (13 to 18 combinations). In the main combination M1 active-sham has no cluster, so the order is undefined. With the summed statistic 42 of 64 have the figure's order, but the main one does not (active-active 48 ms, active-sham 62 ms). "+Q,
 base+[PSUM,BEST,SHARE],[43.67,95.67],True)
add("fig6-similarity-decay",R,"Two of 64 combinations put the mean end in tolerance, 253.5 ms (measured) and 247.7 ms. The support is thin, since in 40 combinations, the main one included, at least one comparison has no kept cluster and so no end. "
 "Each of five seeds has 2 to 4 such combinations, but not the same ones. With the summed statistic the main combination gives 249.7 ms and 38 of 64 are in tolerance. "+Q,
 base+[PSUM,BEST,SHARE],253.5,True)
add("fig6-m1-ppc-early-similarity",PR,"In 15 of 64 combinations a kept M1-PPC cluster overlaps 30 to 54 ms, the first of them from 49 to 163 ms (measured), and none has the paper's bounds. In the main combination the first cluster is 69 to 253 ms. "
 "The outcome is the same under five seeds (15 to 21 combinations). With the summed statistic the main one gives 29 to 42 ms. "+Q,
 base+[PSUM,BEST,SHARE],[49,163],True)
add("fig6-m1-dlpfc-dissimilar-until-112",R,"In 5 of 64 combinations the first M1-DLPFC cluster starts at 101 to 108 ms, within tolerance of 112 (measured, the first of them). All five leave removed channels out. The support is thin. The main combination starts at 181 ms, and with the summed statistic it starts at 58 ms, because pointwise p is below 0.05 from 58 to 81 ms and the test as written drops that cluster. "
 "The outcome is the same under five seeds (4 to 6 combinations). PPC-DLPFC starts at 91 to 240 ms in those five, so the data do not say whether the number belongs to it. "+Q,
 base+[PSUM,BEST,SHARE],101,True)
add("hjorth-does-not-change-results",PR,"Three of the four claims this one depends on have the same outcome with and without the transform, under both readings of O3. The one that changes is fig6-early-similarity-by-comparison, not reproduced with it and partially reproduced without. "
 "Under the five seeds 3, 4, 3, 3 and 3 of 4 agree, or partially, reproduced, partially, partially and partially reproduced. The summed statistic also gives 3 of 4. "+Q,
 base+[PSUM,MAIN,SHARE,"The paper does not say which results were unaffected. As in the claims file, it is assumed to mean the outcomes of the four claims this one depends on."],None,True,True)
add("early-components-site-specific",N,"In the main combination no time point is significant in all six comparisons, before or after 80 ms, so the shared later epoch is missing. The outcome is the same under five seeds and in 61 of 64 combinations. "
 "With the summed statistic there are none before 80 ms and 43 ms after, which would be reproduced, as in 62 of 64. Mean similarity is 0.072 from 15 to 80 ms, 0.166 from 81 to 160 ms and 0.032 from 261 to 400 ms. "+Q,
 base+[PSUM,MAIN,SHARE],None,True)
def F(kind,st,sev=None,out=None):
    d=dict(kind=kind,about="data" if sev else "paper")
    if sev: d["severity"]=sev
    d["statement"]=st
    if out: d.update(notebook=NB,output=out)
    return d
FI=[
F("metadata_insufficient","The dataset has no README, participants.tsv, events.tsv or electrodes.tsv. Pulses are marked only by the undescribed event R128 inside the .set files, channels.tsv has only name, type and units, and no electrode positions are stored. "
  "Age, sex, stimulation intensity and the order of the sites, which the paper reports or used, are missing. The file names and the artifacts make the pulses and conditions clear.","minor","finding-metadata"),
F("format_error","All 120 .set files name a data file that is not in the dataset (sub-01_ses-m1active_task-tmseegrest_eeg.fdt, where the file is sub-01_task-tmseegrest_acq-m1active_eeg.fdt). A reader that follows the name in the header fails until it is given the .fdt with the .set's own name.","minor","finding-metadata"),
F("data_missing","sub-07 active M1 has 104 markers and 101 usable pulses, where the paper gives 150 pulses for each active condition. Nothing in the dataset says that the recording is short.","minor","finding-markers"),
F("metadata_error","Nine R128 markers have no TMS pulse behind them (sub-02 M1 active 2, sub-07 M1 active 3, sub-15 M1 active 2, sub-19 PPC active 2). Nothing marks them, and an average over all markers includes them. The missing pulse artifact shows them.","minor","finding-markers"),
F("metadata_insufficient","In five recordings an electrode is at the amplifier's limit for over half of the time before the pulses (sub-05 PPC active and sham TP10, sub-10 PPC active TP10, sub-18 DLPFC sham FP1 and P3, sub-19 PPC active FC1). channels.tsv has no status column to say so. The values show it.","minor","finding-railed"),
F("methods_unavailable","Question for the authors on the cluster test. Was the size of a cluster the sum of its p-values, as the Methods say twice, or the sum of the test statistic, as in the article cited (Maris and Oostenveld 2007)? "
  "Which test gave the p-value at each time point, and was each response sample set against the baseline sample with the same index or against the mean of the baseline? With summed p-values 0 of 64 combinations give Figure 5's epochs, and with the summed statistic all 64 start at 15 ms at each site. The first is assumed here, as written.",out="cluster-test"),
F("methods_unavailable","Question for the authors on preprocessing. Which channels were removed in each recording, was the threshold of 5 a kurtosis z score, and were removed channels interpolated or left out? Which components did tesa_compselect reject in round 1, by which rules and version of TESA, and which were rejected by eye in round 2? "
  "Which neighbours did the Hjorth transform use? The sham amplitudes match the paper only when round 1 rejects by the pulse rule alone. Default rules, a z score, interpolation and the nearest four electrodes are assumed.",out="claim:fig1-sham-lower-amplitude"),
F("methods_unavailable","Question for the authors on the reported numbers. How were the latencies of the drop in repeatability (136 ms) and of the rises in similarity (90 and 196 ms) taken, and is the peak-to-peak amplitude across the scalp measured between channels at one time or within a channel over time? Every reading of the claims file is run.",out="claim:fig6-rise-onsets"),
F("paper_inconsistency","The Methods size clusters by summed p-values and keep the largest, but that size is near 0 for strong effects. On the paper's data it drops the clusters that start at 15 ms at all three sites in the main combination, which Figure 5 shows as significant. The described test and the figure do not fit together.",out="claim:fig5-repeatability-duration"),
F("paper_inconsistency","The Results give a first onset of about 30 ms for active-to-active and about 89 ms for active-to-sham comparisons, and Figure 6 shows the reverse. The combinations of this attempt that have an order as in the claim have that of the figure. The authors could say which is meant.",out="claim:fig6-first-onset-by-comparison-type"),
]
D=dict(schema_version=3,id="freedberg-2020-01",
 datasets=[dict(archive="openneuro",id="ds001849",version="1.0.2",doi="10.18112/openneuro.ds001849.v1.0.2",relation="primary")],
 paper="doi:10.1371/journal.pone.0216185",date="@@DATE",entry="freedberg-2020",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),
  runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52892125640")),
 inputs=[dict(what="The default rules and thresholds of tesa_compselect and the defaults of tesa_interpdata, the TESA functions the paper names or uses, rewritten in Python.",
   source="https://github.com/nigelrogasch/TESA at commit d9d088ee0c6a4cbec1013b374321350a6a3885c1"),
  dict(what="Electrode positions of the standard 10-05 template (colin27_1005), as packaged in MNE-Python 1.13.2.",source="https://github.com/mne-tools/mne-python at tag v1.13.2")],
 outcomes=O,findings=FI)
t=yaml.safe_dump(D,sort_keys=False,width=100,allow_unicode=True).replace("'@@DATE'","2026-12-31")
assert "—" not in t and "rather" not in t.lower()
open("attempts/freedberg-2020-01.yaml","w").write(t)
E
python $TMPDIR/w/att.py; date -u
python tools/entry.py check entries/freedberg-2020 2>&1 | tail -15
grep -rnil "—\|rather" entries/freedberg-2020 questions/freedberg-2020.yaml attempts/freedberg-2020-01.yaml
ls tools; python -c "
import yaml,json,jsonschema
jsonschema.Draft202012Validator(json.load(open('schemas/attempt.schema.json'))).validate(json.loads(json.dumps(yaml.safe_load(open('attempts/freedberg-2020-01.yaml')),default=str)));print('schema ok')"
```

```
Thu Dec 31 05:38:52 UTC 2026
0 error(s)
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
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry
sed -i 's/The combinations of this attempt that have an order as in the claim have that of the figure. The authors/In this attempt 15 of 64 combinations have the order of the figure, and none has the means of the text. The authors/' $TMPDIR/w/att.py; python $TMPDIR/w/att.py
cp executed/freedberg-2020/reproduce_freedberg_2020.ipynb $TMPDIR/w/prev_exec.ipynb
python tools/entry.py all entries/freedberg-2020 2>&1 | tail -4
python - <<'E'
import json,os,re
def outs(p):
    r=[]
    for c in json.load(open(p))["cells"]:
        for o in c.get("outputs",[]): r+=["["+o.get("name","")+"]"+l for l in "".join(o.get("text",[])).split("\n")]
    return r
a=outs(os.environ["TMPDIR"]+"/w/prev_exec.ipynb");b=outs("executed/freedberg-2020/reproduce_freedberg_2020.ipynb")
print(len(a),len(b),[ (x,y) for x,y in zip(a,b) if x!=y][:12], sum("[stderr]" in x for x in b))
E
date -u
```

```
Installed kernelspec registry-freedberg-2020 in executed/freedberg-2020/.venv/share/jupyter/kernels/registry-freedberg-2020
0 error(s)
pass  reproduce_freedberg_2020.ipynb  (1581 s)
768 769 [('[stdout]20 participants read, cleaned and compared in 18.9 min', '[stdout]20 participants read, cleaned and compared in 19.8 min'), ('[stdout]sub-02 M1 active, marker 3 of 152 at 97.6 s: range over the next 3 ms 32767 uV', '[stdout]'), ('[stdout]', '[stdout]sub-02 M1 active, marker 3 of 152 at 97.6 s: range over the next 3 ms 32767 uV'), ('[stdout]sub-02 M1 active, marker 151 of 152 at 943.2 s: range over the next 3 ms 32767 uV', '[stdout]'), ('[stdout]sub-02 M1 active, marker 152 of 152 at 949.0 s: range over the next 3 ms 32767 uV', '[stdout]sub-02 M1 active, marker 151 of 152 at 943.2 s: range over the next 3 ms 32767 uV'), ('[stdout]', '[stdout]sub-02 M1 active, marker 152 of 152 at 949.0 s: range over the next 3 ms 32767 uV'), ('[stdout]Markers with no pulse, all recordings:', '[stdout]'), ('[stdout] sub      cond  markers  no_pulse', '[stdout]Markers with no pulse, all recordings:'), ('[stdout]   2  m1active      152         2', '[stdout] sub      cond  markers  no_pulse'), ('[stdout]   7  m1active      104         3', '[stdout]   2  m1active      152         2'), ('[stdout]  15  m1active      152         2', '[stdout]   7  m1active      104         3'), ('[stdout]  19 ppcactive      152         2', '[stdout]  15  m1active      152         2')] 0
Thu Dec 31 06:05:58 UTC 2026
```

**Agent**

The pass holds. The listed differences look like an extra blank line and a timing, so I'm comparing without blank lines, then building the handover.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry
python - <<'E'
import json,os
def outs(p): return [l for c in json.load(open(p))["cells"] for o in c.get("outputs",[]) for l in "".join(o.get("text",[])).split("\n") if l.strip()]
a=outs(os.environ["TMPDIR"]+"/w/prev_exec.ipynb");b=outs("executed/freedberg-2020/reproduce_freedberg_2020.ipynb")
print(len(a),len(b),[(x,y) for x,y in zip(a,b) if x!=y])
E
python tools/entry.py check entries/freedberg-2020 2>&1 | tail -5
python tools/entry.py handover entries/freedberg-2020 2>&1 | tail; ls -R executed/freedberg-2020/handover | head -20
python -c "
import yaml,json,jsonschema
d=yaml.safe_load(open('attempts/freedberg-2020-01.yaml'))
jsonschema.Draft202012Validator(json.load(open('schemas/attempt.schema.json'))).validate(json.loads(json.dumps(d,default=str)))
c=[x['id'] for x in yaml.safe_load(open('claims/freedberg-2020.yaml'))['claims']]
print(c==[o['claim'] for o in d['outcomes']],len(c)); yaml.safe_load(open('questions/freedberg-2020.yaml'))"
grep -rnilE "—|\brather\b" entries/freedberg-2020 questions/freedberg-2020.yaml attempts/freedberg-2020-01.yaml
git status --short; date -u
```

```
679 679 [('20 participants read, cleaned and compared in 18.9 min', '20 participants read, cleaned and compared in 19.8 min'), ("cluster tests in 5.9 min; 64 combinations of O1 to O5, main one ('t', 'same index', 'hjorth4', 'interp', 'rules')", "cluster tests in 5.8 min; 64 combinations of O1 to O5, main one ('t', 'same index', 'hjorth4', 'interp', 'rules')"), ('notebook time 25 min', 'notebook time 26 min')]
0 error(s)
wrote executed/freedberg-2020/handover
executed/freedberg-2020/handover:
freedberg-2020.yaml
judge.py
reproduce_freedberg_2020.ipynb
tep.py
True 16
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
?? attempts/freedberg-2020-01.yaml
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; ls -la scripts .idea .vscode .bashrc | head -20; ls -la entries/freedberg-2020
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 03:12 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 03:12 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 03:12 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 03:12 scripts
total 300
drwxr-xr-x   3 runner runner   4096 Dec 31 05:10 .
drwxr-xr-x 756 runner runner  28672 Dec 31 03:31 ..
-rw-r--r--   1 runner runner   2885 Dec 31 04:37 README.md
drwxr-xr-x   2 runner runner   4096 Dec 31 05:10 __pycache__
-rw-r--r--   1 runner runner    983 Dec 31 04:37 entry.yaml
-rw-r--r--   1 runner runner  10017 Dec 31 04:05 judge.py
-rw-r--r--   1 runner runner  59981 Dec 31 05:38 reproduce_freedberg_2020.ipynb
-rw-r--r--   1 runner runner     58 Dec 31 04:37 requirements.in
-rw-r--r--   1 runner runner 145100 Dec 31 04:37 requirements.lock.txt
-rw-r--r--   1 runner runner  29864 Dec 31 05:10 tep.py
```

**Agent**

# Attempt freedberg-2020-01: report

I finished Author steps 1 to 6. The last full run passed in 1581 s, `check` gives 0 errors, and the handover is in `executed/freedberg-2020/handover/`. I committed and pushed nothing.

**5 claims are reproduced, 8 partially reproduced, 3 not reproduced and none blocked.**

Most outcomes turn on one detail. The Methods size a cluster by its summed p-values, and taken literally this discards the strongest effects. The claims file makes that test decide. The usual summed statistic is shown as a variant and comes closer to the paper on several claims.

## 1. Outcomes

"n of 64" counts the combinations of the open analysis choices O1 to O5 that give the stated outcome.

| Claim | Outcome | Test as written | Summed statistic (does not decide) |
|---|---|---|---|
| fig1-active-amplitude | partially | 13.0, 12.3, 25.8 uV (paper 13.9, 12.9, 23.0) | no test involved |
| fig1-sham-lower-amplitude | partially, assumed | 9.3, 10.9, 15.9 uV (paper 10.9, 12.5, 17.9); below active everywhere | no test involved |
| fig4-topographies-converge | reproduced, assumed | map correlation about 0 to 0.12 up to 60 ms, 0.88 at 80 ms, 0.92 to 0.93 at 100 to 200 ms | no test involved |
| fig5-repeatability-peaks-early | reproduced | peaks at 22, 20, 19 ms | no test involved |
| fig5-repeatability-duration | not reproduced | 0 of 64 | partially; from 15 ms to 334, 289, 425 ms |
| fig5-repeatability-drop | reproduced, assumed | mean 136 ms (paper 136) | supplies the end of significance |
| fig6-common-epochs | partially, assumed | 2 of 64; first epoch only | partially; first epoch in 64 of 64 |
| fig6-rise-onsets | partially, assumed, **seed-sensitive** | 3 of 64; no second onset | reproduced in 19 of 64 |
| fig6-early-similarity-by-comparison | not reproduced, assumed | same in 60 of 64 | not reproduced; paper's pattern in 7 of 64 |
| fig6-no-common-early-epoch | partially, assumed | none common; at most 1 at once (paper 4) | partially; at most 5 |
| fig6-first-onset-by-comparison-type | partially, assumed | 15 of 64 have Figure 6's order | partially in 42 of 64 |
| fig6-similarity-decay | reproduced, assumed | 253.5 ms (paper 263), but only 2 of 64 | reproduced in 38 of 64 |
| fig6-m1-ppc-early-similarity | partially, assumed | 15 of 64; first is 49 to 163 ms | partially; 29 to 42 ms |
| fig6-m1-dlpfc-dissimilar-until-112 | reproduced, assumed | 101 ms, but only 5 of 64; main combination 181 ms | 4 of 64; main combination 58 ms |
| hjorth-does-not-change-results | partially, assumed, **seed-sensitive** | 3 of 4 dependent claims unchanged; 4 of 4 under one seed | 3 of 4 |
| early-components-site-specific | not reproduced, assumed | no common epoch early or late | reproduced in 62 of 64 |

The last two reproduced claims in Figure 6 (similarity decay and M1 against DLPFC) have thin support, because their criteria accept any one combination.

## 2. Dataset, assumptions and questions

**Dataset findings, all rated minor**
- **Missing files:** there is no README, participants, events or electrodes file, and the event `R128` is undescribed.
- **Wrong file name in headers:** all 120 `.set` files name a data file that is not in the dataset.
- **Short recording:** sub-07 active M1 has 101 usable pulses, where the paper gives 150.
- **Markers without a pulse:** there are nine, in four recordings.
- **Saturated electrodes:** in five recordings an electrode is at the amplifier's limit for over half the time, with no flag.

The counts, pulse timing, hemisphere of the coil and duplicate checks showed no other problem. They cannot separate M1 from PPC, or prove which recording is sham.

**Main assumptions**
- The pipeline is Python, not EEGLAB, with TESA's default rules from its October 2017 code.
- The channel threshold of 5 is a kurtosis z score.
- Electrode positions come from a standard template.
- The paper's rejection by eye is not reported. The main reading uses the automatic rules, and the other adds my own review of the components.

**Questions for the paper's authors**
- Was cluster size the sum of p-values or of the test statistic? Which pointwise test and baseline value were used?
- Which channels and components were removed, and by which rules? Were removed channels interpolated? Which Hjorth neighbours were used?
- How were the 136, 90 and 196 ms latencies and the peak-to-peak amplitude measured?
- Is the 30 and 89 ms onset order that of the text or of Figure 6, which show opposite orders?

**Question for a reader** (`questions/freedberg-2020.yaml`): should O5 include a first ICA round that rejects only pulse-related components, as the Methods suggest? Sham amplitudes would then be 11.0, 12.5 and 17.3 uV and that claim reproduced. Active DLPFC would fit worse (28.6 uV).

## 3. Protocol points

1. **Best-of-combinations is only defined for "reproduced".** I applied "under one combination" to partial outcomes too. The protocol could ask for the share of combinations.
2. **It is unclear when `assumed` applies to a best-of outcome.** I set it for all of them.
3. **The paper's literal test conflicts with the article it cites.** I followed the claims file and showed the other test beside it.
4. **Seeds are per claim, but many claims share curves.** I used the seeds of `fig5-repeatability-duration` and `fig6-common-epochs`, and said so in the deviations.
5. **Seed sensitivity is undefined for best-of outcomes.** I compared the best-of outcome across seeds; the combinations behind it can change.
6. **"No embedded numbers" conflicts with a review by eye.** I kept the review as a list in `tep.py`, with fingerprints checked against the data.
7. **`measured` cannot hold a missing value.** I left it out where an expected quantity had no result, and explained in the notes.
8. **The drop claim needs an end of significance that the test does not give.** I used the summed statistic's end and also ran the paper's.
9. **The ban on downloads does not mention derived results.** I cached about 4 GB of those in the temporary folder during development, but no raw recordings.
10. **Any text edit forces a full re-run.** Correcting one count in a markdown cell cost 26 minutes.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 26 minutes and streams 48 GB: 19.8 minutes for the data and 5.8 for the cluster tests. This misses the protocol's ten-minute aim.
- **Runs:** all three full runs passed (1508, 1533 and 1581 s). The last two gave identical printed results apart from timings.
- **Fixed during development:** flat channels were being kept, and two loader checks ran after interpolation instead of before it. A deprecated template name that flooded the output with warnings was replaced by an identical one.
- **For the commit:** `git status` also lists sandbox placeholders such as `.bashrc`, `.vscode` and `scripts`. Stage only `attempts/freedberg-2020-01.yaml`, `questions/freedberg-2020.yaml` and `entries/freedberg-2020/` by name.

## End of run

119 turns, 161 minutes, $7.83 at API prices, result: success.
