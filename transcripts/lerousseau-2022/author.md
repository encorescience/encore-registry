# lerousseau-2022 · author · run 53059463454

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R . | grep -v '^./.git' | head -80
```

```
<persisted-output>
Output too large (50.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05b70321-311e-4bbf-adb9-57ebd7d87cf9/tool-results/bccbfyuhx.txt

Preview (first 2KB):
Fri Jan  1 00:13:42 UTC 2027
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
cat claims/lerousseau-2022.yaml; ls -la paper; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (62.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05b70321-311e-4bbf-adb9-57ebd7d87cf9/tool-results/bvvtaoj53.txt

Preview (first 2KB):
# Claims for Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022), "Multisensory correlation
# computations in the human brain identified by a time-resolved encoding model", Nature
# Communications, doi:10.1038/s41467-022-29687-6, on OPENNEURO:ds003922.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# TEXT READ. The version of record as served by PubMed Central (PMC9072402, JATS), in
# paper/10.1038-s41467-022-29687-6.txt (main text, legends, Methods, Table 1), and three PDFs, the
# Supplementary Information (14 pages, Supplementary Figures 1 to 9, Supplementary Tables 1 and 2),
# the Peer Review File (29 pages) and the Reporting Summary. No PDF of the article was supplied, so
# main Figures 2 to 4 were read from their legends only; the authors' replies in the Peer Review
# File show Figure 3A and the bar plots of Figure 4B. "Peer Review File" below cites those replies.
# Not in the supplement: Supplementary Table 3, which the Results cite for individual values of the
# clusters, and the source data file that the Data availability statement says comes with the paper.
# No claim rests on either.
#
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 docs/protocol.md | tail -c +2000
```

```
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28000 docs/protocol.md
```

```
ts, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
  notebook limit, over the time left (see "Time" above), or over 12 GB of
  memory, record the claim as blocked, `too_large`, with the estimate, and do
  not run it. To survey the dataset, read each file's
  metadata and array shapes, not its data.

The notebook has these parts, in this order:

1. **Header.** The paper, the dataset and version, the text the claims file
   was written from, and a table of the claims saying which are tested and which blocked.
2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
   by subject, session and condition, and the ranges and units of every
   variable used. State each check of the metadata against the data.
3. **One section per tested claim.** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 claims/lerousseau-2022.yaml
```

```
# Claims for Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022), "Multisensory correlation
# computations in the human brain identified by a time-resolved encoding model", Nature
# Communications, doi:10.1038/s41467-022-29687-6, on OPENNEURO:ds003922.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# TEXT READ. The version of record as served by PubMed Central (PMC9072402, JATS), in
# paper/10.1038-s41467-022-29687-6.txt (main text, legends, Methods, Table 1), and three PDFs, the
# Supplementary Information (14 pages, Supplementary Figures 1 to 9, Supplementary Tables 1 and 2),
# the Peer Review File (29 pages) and the Reporting Summary. No PDF of the article was supplied, so
# main Figures 2 to 4 were read from their legends only; the authors' replies in the Peer Review
# File show Figure 3A and the bar plots of Figure 4B. "Peer Review File" below cites those replies.
# Not in the supplement: Supplementary Table 3, which the Results cite for individual values of the
# clusters, and the source data file that the Data availability statement says comes with the paper.
# No claim rests on either.
#
# CODE. The paper says its custom codes are deposited in the OpenNeuro dataset itself (Data
# availability) and names no other repository. They are among the dataset's files, which a reader
# does not open, so NO CODE WAS READ. They may settle details called open below. The author should
# read them first and say what they fix; where they disagree with the Methods, the Methods come
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/lerousseau-2022.yaml | head -c 29500
```

```
ion adopted there. Partially reproduced when the slope is larger
    in CJ and p < 0.05 only under other combinations.
  depends_on:
  - fig3a-task-cluster
- id: cluster-no-mcdlag-effect
  statement: Activity in the first cluster is not related to MCD_LAG.
  source: Results, second section, paragraph 4
  quote: The regression with MCD LAG was not significant (p > 0.05)
  statistics:
  - test: linear regression
    p: 0.05
    p_relation: ">"
    n: 13 participants
  criterion: A claim of absence, judged on the paper's test, the regression of fig3b-cluster-tracks-mcdcorr-causality
    with z-scored MCD_LAG as predictor and the choices adopted there. The sentence does not say which task;
    it is tested in each task, and in both together as a variant. Reproduced when p >= 0.05 in both tasks,
    partially reproduced when p < 0.05 in one, not reproduced when p < 0.05 in both.
  depends_on:
  - fig3a-task-cluster
- id: fig3c-activity-predicts-causal-report
[... 454 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 claims/lerousseau-2022.yaml; ls -laR paper; cat docs/archives/openneuro.md; ls . docs tools schema* entries/* claims attempts; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (141.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05b70321-311e-4bbf-adb9-57ebd7d87cf9/tool-results/b8irsgq3x.txt

Preview (first 2KB):
paper:
total 7616
drwxr-xr-x  2 runner runner    4096 Jan  1 00:13 .
drwxr-xr-x 20 runner runner    4096 Jan  1 00:13 ..
-rw-r--r--  1 runner runner 2595397 Jan  1 00:13 10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner 3633900 Jan  1 00:13 10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM2_ESM.pdf
-rw-r--r--  1 runner runner 1478471 Jan  1 00:13 10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM3_ESM.pdf
-rw-r--r--  1 runner runner   75368 Jan  1 00:13 10.1038-s41467-022-29687-6.txt
# OpenNeuro

- **Datasets.** An OpenNeuro dataset, named by its accession number:
  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
  and iEEG. The registry's list, `targets/openneuro.json`, is built from
  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md | tail -n +24; ls . docs tools entries claims attempts papers 2>/dev/null | head -120; nproc; free -g; df -h .
```

````
`OpenNeuroDatasets/<id>` with a tag per snapshot. The tag is
  `published_version` in the target list and pins it. Record the tag under
  `dataset: version` and the snapshot DOI under `dataset: doi`. The draft
  can change, and so can the bucket's unversioned keys, which hold the latest
  snapshot. OpenNeuro's own size for a snapshot leaves out `derivatives/`,
  which can be most of the data (`size_gb` in the target list counts them;
  `snapshot_size_gb` does not).
- **Reading.** Everything is public, with no account. List a snapshot's files
  by POSTing a query to `https://openneuro.org/crn/graphql`:

  ```graphql
  { snapshot(datasetId: "ds002778", tag: "1.0.5") {
      description { Name ReferencesAndLinks HowToAcknowledge }
      files(recursive: true) { filename size annexed directory id urls } } }
  ```

  Each file's `urls[0]` is pinned to that snapshot: a large (git-annex) file is
  an S3 object version in the public bucket `openneuro.org` (us-east-1),
  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
  sometimes under another dataset's prefix when the file is shared; a small
[... 158 more lines not kept]
````

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
q='query{snapshot(datasetId:"ds003922",tag:"1.0.1"){description{Name BIDSVersion DatasetDOI License} files(recursive:true){filename size annexed id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r))
import os
json.dump(d,open(os.environ["TMPDIR"]+"/files.json","w"))
fs=d["data"]["snapshot"]["files"]
print(d["data"]["snapshot"]["description"],len(fs))
for f in fs:
    if "/" not in f["filename"] or "sub-01" in f["filename"] or not f["filename"].startswith("sub-"): print(f["filename"],f["size"],f["annexed"])
E
python3 $TMPDIR/ls.py | head -150
```

**Agent calls Bash**

```bash
cat README.md | head -150; cat docs/design.md | head -c 15000
```

```
{'Name': 'Multisensory Correlation Detector', 'BIDSVersion': '1.6.0', 'DatasetDOI': 'doi:10.18112/openneuro.ds003922.v1.0.1', 'License': 'CC0'} 680
CHANGES 71 False
README 4579 False
dataset_description.json 997 False
.gitattributes 284 False
participants.json 553 False
participants.tsv 312 False
sourcedata/behavioral_data.txt 1687935 True
sourcedata/fig2b-c.csv 5021 True
sourcedata/fig3b.csv 8613 True
sourcedata/fig3c.csv 61 True
sourcedata/fig4.csv 8818 True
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
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/look.py <<'E'
import json,os,urllib.request,collections
fs=json.load(open(os.environ["TMPDIR"]+"/files.json"))["data"]["snapshot"]["files"]
get=lambda f:urllib.request.urlopen(f["urls"][0]).read().decode(errors="replace")
D={f["filename"]:f for f in fs}
subs=sorted({n.split("/")[0] for n in D if n.startswith("sub-")});print(subs)
s=subs[0]
for n,f in D.items():
    if n.startswith(s+"/"):print(n,f["size"])
tot=collections.Counter()
for n,f in D.items(): tot[n.split("/")[0]]+=f["size"]/1e9
print(tot)
for n in ["README","CHANGES","dataset_description.json","participants.json","participants.tsv"]:print("=====",n);print(get(D[n]))
for n in D:
    if n.startswith("sourcedata"):
        t=get(D[n]);print("=====",n,len(t.splitlines()));print("\n".join(t.splitlines()[:8]))
E
python3 $TMPDIR/look.py
```

**Agent calls Bash**

```bash
cat paper/*.txt | sed -n '1,400p' | grep -n -i -A400 'Results' | cut -c1-3500 | head -c 29000
```

```
['sub-Ab140232', 'sub-Al150424', 'sub-Cb140229', 'sub-Cc160310', 'sub-Jl150443', 'sub-Lb160367', 'sub-Mb160304', 'sub-Mk150295', 'sub-Mm150194', 'sub-Mp110340', 'sub-Mp150285', 'sub-Rt160359', 'sub-Sl160372', 'sub-emptyroom']
sub-Ab140232/ses-01/sub-Ab140232_ses-01_scans.tsv 858
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_acq-calibration_meg.dat 40121
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_acq-crosstalk_meg.fif 47399
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_coordsystem.json 1748
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-02_channels.tsv 26377
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-02_events.tsv 4732
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-02_meg.fif 410717315
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-02_meg.json 530
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-03_channels.tsv 26377
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-03_events.tsv 5025
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-03_meg.fif 834503891
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-03_meg.json 530
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-04_channels.tsv 26377
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-04_events.tsv 5254
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-04_meg.fif 675585991
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-04_meg.json 530
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-05_channels.tsv 26377
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-05_events.tsv 5016
sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-05_meg.fif 399088891
[... 213 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml; ls entries/fouke-2025; head -c 9000 attempts/fouke-2025-01.yaml; tail -c 2500 attempts/fouke-2025-01.yaml; cat papers/datasets/lerousseau-2022.yaml; cat entries/fouke-2025/README.md; python3 tools/entry.py --help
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
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n '^## ' paper/*.txt | cut -c1-150; awk '/^## Method/{p=1} p' paper/*.txt | cut -c1-6000 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/look2.py <<'E'
import json,os,urllib.request,io,pandas as pd
fs=json.load(open(os.environ["TMPDIR"]+"/files.json"))["data"]["snapshot"]["files"]
D={f["filename"]:f for f in fs}
g=lambda n:io.BytesIO(urllib.request.urlopen(D[n]["urls"][0]).read())
pd.set_option("display.width",250,"display.max_columns",30,"display.max_rows",300)
b=pd.read_csv(g("sourcedata/behavioral_data.txt"));print(b.shape);b=b.reset_index()
print(b.head(3).T)
s=g("sourcedata/behavioral_data.txt").read().decode().splitlines();print(s[:2],s[5000:5002],s[-2:])
for n in ["fig3b","fig4","fig2b-c"]:
    d=pd.read_csv(g(f"sourcedata/{n}.csv"));print(d.describe());
    if n=="fig4":print(d.groupby(["bloc","model_unit"]).rho.agg(["mean","sem","count"]))
    if n=="fig3b":print(d.pivot_table(index=["bloc","suj"],columns="stim",values="MEG_activity").round(0));print(d.groupby(["bloc","stim"]).MCD_corr.unique())
    if n=="fig2b-c":print(d.pivot_table(index=["bloc","suj"],columns="stim",values="p").round(3))
p="sub-Ab140232/ses-01/"
print(g(p+"sub-Ab140232_ses-01_scans.tsv").read().decode())
e=pd.read_csv(g(p+"meg/sub-Ab140232_ses-01_task-mcd_run-02_events.tsv"),sep="\t");print(e.head(12));print(e.iloc[:,2:].value_counts().head(20))
print(g(p+"meg/sub-Ab140232_ses-01_task-mcd_run-02_meg.json").read().decode())
c=pd.read_csv(g(p+"meg/sub-Ab140232_ses-01_task-mcd_run-02_channels.tsv"),sep="\t");print(c.head(3),c.type.value_counts(),c.status.value_counts(),c[c.status!="good"])
print(g(p+"meg/sub-Ab140232_ses-01_coordsystem.json").read().decode(),g(p+"anat/sub-Ab140232_ses-01_T1w.json").read().decode())
E
uv run --with pandas python $TMPDIR/look2.py
```

```
Downloading pandas (11.4MiB)
Downloading numpy (15.6MiB)
 Downloaded pandas
 Downloaded numpy
Installed 4 packages in 28ms
(11319, 14)
                                               0                                 1                                 2
index                                       1501                              1502                              1503
subjectName                             mk150295                          mk150295                          mk150295
subjectNumber                                 10                                10                                10
blockNumber                                    1                                 1                                 1
blocType                            SEQUENCE_TOJ                      SEQUENCE_TOJ                      SEQUENCE_TOJ
iti                                        0.665                             0.761                             0.634
lag                                        0.997                             1.076                             0.864
lagSoundBuffer                         -0.020223                         -0.009246                         -0.007654
stimulus                                      CC                                VV                                CC
response                             visualfirst                       visualfirst                        audiofirst
rt                                      1.975309                           1.14472                          0.709637
trialOnset      December_07_2016_11_13_37_515_AM  December_07_2016_11_13_42_218_AM  December_07_2016_11_13_46_265_AM
stimTigger                                    23                                26                                23
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/env && cd $TMPDIR/env && uv venv -q -p 3.12 v && . v/bin/activate && uv pip install -q mne scikit-learn statsmodels pandas scipy matplotlib numba requests defusedxml pyyaml jsonschema nbformat nibabel && python -c "import mne;print(mne.__version__)"; which R
cat > $TMPDIR/dl.py <<'E'
import json,os,time,requests,io
from concurrent.futures import ThreadPoolExecutor
fs=json.load(open(os.environ["TMPDIR"]+"/files.json"))["data"]["snapshot"]["files"]
D={f["filename"]:f for f in fs}
f=D["sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-02_meg.fif"]
S=requests.Session()
def part(r):
    return S.get(f["urls"][0],headers={"Range":f"bytes={r[0]}-{r[1]-1}"}).content
for nt in (4,16):
    t=time.time();n=f["size"];st=8<<20
    rs=[(i,min(n,i+st)) for i in range(0,n,st)]
    with ThreadPoolExecutor(nt) as ex: b=b"".join(ex.map(part,rs))
    dt=time.time()-t;print(nt,len(b),n,dt,n/dt/1e6,"MB/s")
import struct,collections
pos=0;c=collections.Counter();first=None
while pos<len(b):
    k,ty,sz,nx=struct.unpack(">iiii",b[pos:pos+16]);c[(k,ty,sz)]+=1
    if k==300 and first is None:first=pos;print("first buf",pos,ty,sz)
    if nx==0:pos+=16+sz
    elif nx>0:pos=nx
    else:break
print([x for x in c.most_common(6)]);
import mne
raw=mne.io.read_raw_fif(io.BytesIO(b),preload=True);print(raw,raw.info);print(raw.info["bads"],raw.info["proc_history"],raw.info.get("maxshield"))
import numpy as np
for ch in raw.ch_names[306:]:
    x=raw.get_data(ch)[0];print(ch,mne.channel_type(raw.info,raw.ch_names.index(ch)),x.min(),x.max(),x.std(),len(np.unique(x[:200000])))
np.save(os.environ["TMPDIR"]+"/misc.npy",raw.get_data(raw.ch_names[306:]))
print(mne.find_events(raw,"STI101",min_duration=.002)[:12])
E
python $TMPDIR/dl.py
```

```
Exit code 1
1.13.2
4 410717315 410717315 2.3953323364257812 171.46569131732923 MB/s
16 410717315 410717315 1.119555950164795 366.85733744664014 MB/s
first buf 5024235 3 1292000
[((203, 30, 96), 323), ((300, 3, 1292000), 314), ((213, 33, 20), 58), ((104, 3, 4), 36), ((105, 3, 4), 36), ((200, 3, 4), 15)]
Opening raw data file <_io.BytesIO object at 0x7fc0f33fbab0>...
    Read a total of 13 projection items:
        grad_ssp_upright.fif : PCA-v1 (1 x 306)  idle
        grad_ssp_upright.fif : PCA-v2 (1 x 306)  idle
        grad_ssp_upright.fif : PCA-v3 (1 x 306)  idle
        grad_ssp_upright.fif : PCA-v4 (1 x 306)  idle
        grad_ssp_upright.fif : PCA-v5 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v1 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v2 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v3 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v4 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v5 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v6 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v7 (1 x 306)  idle
[... 18 more lines not kept]
```

**Agent**

Streaming is fast, about 370 MB/s, so reading all 80 GB is feasible. The recordings are raw data taken with internal active shielding, so Maxwell filtering is required.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/v/bin/activate && sed -i 's/preload=True);print(raw,raw/preload=True,allow_maxshield="yes");print(raw,raw/' dl.py && python dl.py 2>&1 | tail -75; free -g | head -2
```

```
grad_ssp_upright.fif : PCA-v4 (1 x 306)  idle
        grad_ssp_upright.fif : PCA-v5 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v1 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v2 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v3 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v4 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v5 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v6 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v7 (1 x 306)  idle
        mag_ssp_upright.fif : PCA-v8 (1 x 306)  idle
    Range : 26000 ... 339999 =     26.000 ...   339.999 secs
Ready.
Reading 0 ... 313999  =      0.000 ...   313.999 secs...
<Raw | 323 x 314000 (314.0 s), ~779.0 MiB, data loaded> <Info | 25 non-empty values
 acq_pars: ACQch001 110113 ACQch002 110112 ACQch003 110111 ACQch004 110122 ...
 bads: []
 ch_names: MEG0113, MEG0112, MEG0111, MEG0122, MEG0123, MEG0121, MEG0132, ...
 chs: 204 Gradiometers, 102 Magnetometers, 14 misc, 3 Stimulus
 custom_ref_applied: False
 description: MEG user (meg) Vectorview system
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/beh.py <<'E'
import json,os,urllib.request,io,pandas as pd,re,numpy as np
from concurrent.futures import ThreadPoolExecutor
fs=json.load(open(os.environ["TMPDIR"]+"/files.json"))["data"]["snapshot"]["files"]
D={f["filename"]:f for f in fs}
g=lambda n:io.BytesIO(urllib.request.urlopen(D[n]["urls"][0]).read())
b=pd.read_csv(g("sourcedata/behavioral_data.txt"))
print(b.groupby(["subjectName","blocType","blockNumber"]).size().unstack([1,2]))
print(b.response.value_counts(dropna=False),b.stimulus.value_counts(),b.rt.describe(),(b.rt<0).sum())
print(pd.crosstab(b.stimulus,b.stimTigger))
def ok(s): return s.index.size
b["r"]=b.response.isin(["visualfirst"])|b.response.astype(str).str.contains("same|causal|common|yes",case=False)
p=b.pivot_table(index=["blocType","subjectName"],columns="stimulus",values="r");print(p.round(3))
p2=b.pivot_table(index=["blocType","subjectName"],columns="stimTigger",values="r");print(p2.round(3))
ev=sorted(n for n in D if n.endswith("events.tsv"))
with ThreadPoolExecutor(16) as ex: E=dict(zip(ev,ex.map(lambda n:pd.read_csv(g(n),sep="\t"),ev)))
for n,e in E.items():
    print(n.split("/")[-1][:30],D[n.replace("events.tsv","meg.fif")]["size"]//10**6,len(e),e.trial_type.str.split("/").str[0].value_counts().to_dict(),e.trial_type.value_counts().min(),e.trial_type.value_counts().max(),round(e.onset.iloc[-1]),round(e.onset.diff().median(),2))
pd.to_pickle((b,E),os.environ["TMPDIR"]+"/beh.pkl")
E
cd $TMPDIR; . env/v/bin/activate; python beh.py
```

```
blocType    SEQUENCE_CJ               SEQUENCE_TOJ              
blockNumber           1      2      3            1      2      3
subjectName                                                     
ab140232          149.0  150.0  150.0        134.0  150.0  150.0
al150424          150.0  148.0  150.0        150.0  150.0  149.0
cb140229          150.0  150.0  150.0        150.0  149.0  150.0
cc160310          148.0  150.0  149.0        149.0  150.0  150.0
jl150443          149.0  150.0  149.0        144.0  150.0    NaN
lb160367          150.0  150.0  150.0        150.0  150.0  150.0
mb160304          148.0  150.0  150.0        148.0  149.0  150.0
mk150295          148.0  150.0  150.0        150.0  150.0  150.0
mm150194          150.0    NaN  150.0        149.0  150.0  150.0
mp110340          150.0  150.0  150.0        140.0  149.0  150.0
mp150285          150.0  148.0  147.0        146.0  144.0  148.0
rt160359          150.0  150.0  150.0        150.0  149.0  150.0
sl160372          150.0  150.0  149.0        146.0  145.0  149.0
response
common         3263
visualfirst    3174
audiofirst     2463
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/misc.py <<'E'
import json,os,requests,io,numpy as np,pandas as pd,sys,struct,hashlib
from concurrent.futures import ThreadPoolExecutor
T=os.environ["TMPDIR"]
fs=json.load(open(T+"/files.json"))["data"]["snapshot"]["files"];D={f["filename"]:f for f in fs}
b,E=pd.read_pickle(T+"/beh.pkl")
S=requests.Session()
def rng(n,a,z): return S.get(D[n]["urls"][0],headers={"Range":f"bytes={a}-{z-1}"}).content
import mne
def misc(n,chs=(306,307)):
    f=D[n];st=8<<20
    with ThreadPoolExecutor(16) as ex: B=b"".join(ex.map(lambda i:rng(n,i,min(f["size"],i+st)),range(0,f["size"],st)))
    pos=0;out=[];hdr=None
    while True:
        k,ty,sz,nx=struct.unpack(">iiii",B[pos:pos+16])
        if k==300:
            if hdr is None:hdr=pos
            out.append(np.frombuffer(B,">i4" if ty==3 else (">f4" if ty==4 else ">i2"),offset=pos+16,count=sz//(2 if ty in(2,16) else 4)))
        if nx==-1:break
        pos=nx if nx>0 else pos+16+sz
    info=mne.io.read_raw_fif(io.BytesIO(B),allow_maxshield="yes",preload=True,verbose="error") if 0 else None
    return out
# timing
TAB={1:([53,194,372,511,800],[288,494,601,731,834]),2:([118,214,693,752,807],[163,364,524,614,940]),3:([338,397,534,734,844],[104,188,262,442,807]),4:([65,184,238,646,883],[117,184,322,413,469]),5:([108,298,489,739,900],[128,278,505,783,879]),6:([64,165,491,587,645],[58,130,363,624,788])}
s="sub-Ab140232"
runs=sorted(n for n in E if n.startswith(s))
seen=set()
for n in runs:
    e=E[n];bl=e.trial_type[0].split("/")[0]
    if bl in seen: continue
    seen.add(bl)
    o=misc(n.replace("events.tsv","meg.fif"));nch=323
    X=np.concatenate([x.reshape(-1,nch)[:,[306,307,308]] for x in o]).astype(float)
    print(n[-25:],bl,X.shape)
    for c in sorted(e.value.unique()):
        on=e["sample"][e.value==c].values
        ep=np.stack([X[i-100:i+1300,1] for i in on if i+1300<len(X)])
        m=np.abs(ep-np.median(ep,axis=1,keepdims=True)).mean(0)
        th=m[:50].mean()+0.3*(m.max()-m[:50].mean());up=np.flatnonzero((m[1:]>th)&(m[:-1]<=th))-99
        keep=[u for i,u in enumerate(up) if i==0 or u-up[i-1]>12]
        print(c,e.trial_type[e.value==c].iloc[0],keep[:14],"max",m.max().round(1))
print({k:([x-v[0][0] for x in v[0]],[x-v[1][0] for x in v[1]]) for k,v in TAB.items()})
print({k:([x-min(v[0]+v[1]) for x in v[0]],[x-min(v[0]+v[1]) for x in v[1]]) for k,v in TAB.items()})
E
cd $TMPDIR; . env/v/bin/activate; python misc.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dup.py <<'E'
import json,os
T=os.environ["TMPDIR"]
fs=json.load(open(T+"/files.json"))["data"]["snapshot"]["files"]
import collections
c=collections.defaultdict(list)
for f in fs:
    if f["filename"].endswith(("meg.fif","events.tsv")) : c[f["id"]].append((f["filename"],f["size"]))
print([v for v in c.values() if len(v)>1][:10])
for f in fs:
    if "Mp150285" in f["filename"] or "emptyroom" in f["filename"] : 
        if f["filename"].endswith(("meg.fif","events.tsv","scans.tsv")): print(f["filename"].split("/")[-1],f["size"],f["id"][:60])
import pandas as pd
b,E=pd.read_pickle(T+"/beh.pkl")
m=[n for n in E if "Mp150285" in n and E[n].value[0]//10==2]
for n in m:print(n[-20:],E[n].value.values[:12],E[n]["sample"].values[:5])
E
python3 $TMPDIR/dup.py 2>/dev/null || (. $TMPDIR/env/v/bin/activate; python $TMPDIR/dup.py)
```

```
ask-mcd_run-02_events.tsv Visual (314000, 3)
51 Visual/DD [np.int64(113), np.int64(180), np.int64(318), np.int64(409), np.int64(465)] max 3718.0
52 Visual/DC [np.int64(53), np.int64(126), np.int64(358), np.int64(620), np.int64(784)] max 3794.9
53 Visual/CC [np.int64(124), np.int64(274), np.int64(501), np.int64(779), np.int64(875)] max 3625.6
54 Visual/AA [np.int64(284), np.int64(489), np.int64(597), np.int64(727), np.int64(831)] max 4056.1
55 Visual/AV [np.int64(159), np.int64(360), np.int64(521), np.int64(610), np.int64(936)] max 3571.0
56 Visual/VV [np.int64(99), np.int64(183), np.int64(257), np.int64(437), np.int64(802)] max 4100.0
ask-mcd_run-03_events.tsv Temporal (642000, 3)
21 Temporal/DD [np.int64(114), np.int64(180), np.int64(319), np.int64(410), np.int64(466)] max 3962.2
22 Temporal/DC [np.int64(53), np.int64(125), np.int64(358), np.int64(619), np.int64(783)] max 3332.1
23 Temporal/CC [np.int64(125), np.int64(274), np.int64(502), np.int64(779), np.int64(875)] max 3411.0
24 Temporal/AA [np.int64(284), np.int64(489), np.int64(597), np.int64(727), np.int64(831)] max 3743.4
25 Temporal/AV [np.int64(159), np.int64(359), np.int64(520), np.int64(609), np.int64(936)] max 3514.4
26 Temporal/VV [np.int64(99), np.int64(182), np.int64(257), np.int64(437), np.int64(803)] max 3221.9
ask-mcd_run-04_events.tsv Causality (519000, 3)
11 Causality/DD [np.int64(113), np.int64(180), np.int64(318), np.int64(409), np.int64(465)] max 3922.8
12 Causality/DC [np.int64(53), np.int64(125), np.int64(358), np.int64(619), np.int64(783)] max 3742.5
13 Causality/CC [np.int64(125), np.int64(275), np.int64(502), np.int64(780), np.int64(876)] max 3150.0
14 Causality/AA [np.int64(285), np.int64(489), np.int64(597), np.int64(727), np.int64(831)] max 3896.2
15 Causality/AV [np.int64(159), np.int64(360), np.int64(521), np.int64(610), np.int64(936)] max 3393.5
[... 11 more lines not kept]
```

```
[[('sub-Sl160372/ses-01/meg/sub-Sl160372_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Rt160359/ses-01/meg/sub-Rt160359_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Mp110340/ses-01/meg/sub-Mp110340_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Mm150194/ses-01/meg/sub-Mm150194_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Mk150295/ses-01/meg/sub-Mk150295_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Mb160304/ses-01/meg/sub-Mb160304_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Lb160367/ses-01/meg/sub-Lb160367_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Jl150443/ses-01/meg/sub-Jl150443_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Cc160310/ses-01/meg/sub-Cc160310_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Cb140229/ses-01/meg/sub-Cb140229_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Al150424/ses-01/meg/sub-Al150424_ses-01_acq-crosstalk_meg.fif', 47399), ('sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_acq-crosstalk_meg.fif', 47399)], [('sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-03_events.tsv', 5055), ('sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-05_events.tsv', 5055)], [('sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-03_meg.fif', 668520162), ('sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-05_meg.fif', 668520162)]]
sub-emptyroom_ses-20161214_scans.tsv 99 264f7ebb7adfc744269db6491f64e3c4c917ab9a
sub-emptyroom_ses-20161214_task-noise_meg.fif 165641360 MD5E-s165641360--20d29e5227a03dedd4287546f612c1d7.fif
sub-emptyroom_ses-20161213_scans.tsv 99 781ca0ed524d2292cf43c2d77b92d48a59931582
sub-emptyroom_ses-20161213_task-noise_meg.fif 165641360 MD5E-s165641360--0dc002a1d6649a314392b9f34bccb109.fif
sub-emptyroom_ses-20161212_scans.tsv 99 6a140a479d306a27c1c5825eea919920e8e49679
sub-emptyroom_ses-20161212_task-noise_meg.fif 164273344 MD5E-s164273344--d509a494e62a318c2e9c0fe6c9e7eca5.fif
sub-emptyroom_ses-20161207_scans.tsv 99 ebf03e5da5497928600dba07de952f2db5
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; cat > m.py <<'E'
import numpy as np,os,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
X=np.load("misc.npy");names="MISC004 MISC005 STI101 STI201 STI301 MISC201 MISC202 MISC203 MISC204 MISC205 MISC206 MISC301 MISC302 MISC303 MISC304 MISC305 MISC306".split()
f,a=plt.subplots(17,1,figsize=(20,24))
for i in range(17):a[i].plot(X[i,60000:80000],lw=.5);a[i].set_ylabel(names[i])
plt.savefig("misc.png",dpi=50)
E
python m.py
python - <<'E'
import json,urllib.request
q='{dataset(id:"ds003922"){snapshots{tag created} latestSnapshot{tag}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read().decode())
q='query{snapshot(datasetId:"ds003922",tag:"1.0.0"){files(recursive:true){filename size id}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
try:
    A={f["filename"]:f["id"] for f in json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]}
    B={f["filename"]:f["id"] for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
    print(len(A),len(B),set(A)^set(B),[k for k in A if k in B and A[k]!=B[k]])
except Exception as e:print(e)
E
which pdftotext || uv pip install -q pymupdf
python - <<'E'
import pymupdf,glob
for f in sorted(glob.glob("paper/*.pdf")):
    d=pymupdf.open(f);print(f[-20:],len(d))
    if "MOESM1" in f:
        for i,p in enumerate(d):
            print("--- page",i+1);print(p.get_text()[:3500]);p.get_pixmap(dpi=80).save(f"/tmp/claude-1001/supp{i+1}.png") 
E
echo $TMPDIR; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/misc.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp9.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
mkdir -p entries/lerousseau-2022; cat > entries/lerousseau-2022/meg_io.py <<'E'
"""Stream and preprocess the MEG of OPENNEURO:ds003922, snapshot 1.0.1, without writing files to disk.

Every recording is read from the address the snapshot gives (an S3 object version), in pieces, and is
reduced as it arrives. Steps and where they come from ("Methods" is the paper's):

* Maxwell filter (SSS), then ICA for blinks and heartbeat, then 1 to 40 Hz, then 250 Hz
  (Methods, MEG data preprocessing). Here the data are brought to 250 Hz first, with an
  anti-alias filter that is flat to 45 Hz, and the other steps follow. All but the ICA fit are
  linear, so the order changes the result only within the filters' ripple.
* SSS with MNE's maxwell_filter in place of MaxFilter, with the dataset's own fine calibration
  and cross-talk files. Noisy sensors are found with MNE's find_bad_channels_maxwell, because
  the files mark none. Origin 0, 0, 40 mm in head coordinates is MaxFilter's default. Head
  positions are not aligned between blocks, as the paper mentions no alignment.
* ICA. The number and choice of components are not in the paper. A standard automatic choice is
  used: components for 99% of the variance, heartbeat components by cross-trial phase statistics
  against a heartbeat signal built from the magnetometers, and blink components by correlation with
  the two frontal magnetometers MEG0121 and MEG1411, since the files hold no EOG or ECG.
  At most two of each are removed.
* Epochs, peak-to-peak limits and the mapping to 102 virtual magnetometers: Methods, MEG data
  processing and evoked activity, paragraph 1.
"""
import io
import json
import os
import re
import struct
import warnings
import zlib
from concurrent.futures import ThreadPoolExecutor

import mne
import numpy as np
import pandas as pd
import requests
from scipy.signal import firwin, upfirdn

mne.set_log_level("ERROR")
DATASET, TAG = "ds003922", "1.0.1"
SF = 250.0
DEC = 4
# Epoch kept in memory, in samples of 4 ms from the trigger: -200 ms to 1920 ms. It holds both
# readings of the epoch's zero (the trigger, and the first sound or flash 58 to 118 ms later).
PRE, POST = 50, 480
SEED = zlib.crc32(b"lerousseau-2022/epochs-kept")
_session = requests.Session()
_session.mount("https://", requests.adapters.HTTPAdapter(pool_connections=32, pool_maxsize=32,
                                                         max_retries=5))


def list_files(tag=TAG):
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
         % (DATASET, tag))
    r = _session.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def get_bytes(f, a=None, z=None):
    h = {} if a is None else {"Range": f"bytes={a}-{z - 1}"}
    for k in range(5):
        try:
            r = _session.get(f["urls"][0], headers=h, timeout=120)
            r.raise_for_status()
            if a is None or len(r.content) == z - a:
                return r.content
        except requests.RequestException:
            if k == 4:
                raise
    raise IOError("short read: " + f["filename"])


def read_table(f, sep="\t"):
    return pd.read_csv(io.BytesIO(get_bytes(f)), sep=sep, encoding="utf-8-sig")


def _memfile(data, suffix):
    """A path to an in-memory file, for the two MNE readers that take only paths."""
    fd = os.memfd_create("x" + suffix)
    os.write(fd, data)
    return f"/proc/self/fd/{fd}", fd


def _pieces(f, size=8 << 20, threads=8):
    """Yield the file's bytes in order, a few ranges ahead of the reader."""
    n = f["size"]
    starts = list(range(0, n, size))
    with ThreadPoolExecutor(threads) as ex:
        todo = []
        it = iter(starts)
        for s in it:
            todo.append(ex.submit(get_bytes, f, s, min(n, s + size)))
            if len(todo) >= threads:
                yield todo.pop(0).result()
        for t in todo:
            yield t.result()


def _info(head):
    """MNE info from the bytes before the first data buffer."""
    head = bytearray(head)
    pos = 0
    while pos < len(head):
        kind, _, size, nxt = struct.unpack(">iiii", head[pos:pos + 16])
        if kind == 101:  # directory pointer: none, so that MNE scans the tags
            head[pos + 16:pos + 20] = struct.pack(">i", -1)
        pos = nxt if nxt > 0 else pos + 16 + size
    head += struct.pack(">iiii", 108, 0, 0, -1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return mne.io.read_info(io.BytesIO(bytes(head)))


def stream_raw(f, aux=("MISC005",)):
    """Read one recording. Returns a 250 Hz RawArray of the 306 MEG channels, and the named
    auxiliary channels at 1 kHz."""
    h = firwin(161, 90.0, fs=1000.0).astype(np.float32)  # flat to 45 Hz, above 70 dB down from 125 Hz
    half = len(h) // 2
    buf, pos, info, out, auxs = bytearray(), 0, None, [], []
    pend, npend, carry = [], 0, None

    def flush(last=False):
        nonlocal carry, pend, npend
        if not npend:
            return
        x = np.concatenate(pend, axis=1)
        pend, npend = [], 0
        x = np.concatenate([carry, x], axis=1)
        if last:
            x = np.concatenate([x, np.repeat(x[:, -1:], half, 1)], axis=1)
        nout = (x.shape[1] - 2 * half - 1) // DEC + 1
        y = upfirdn(h, x, 1, DEC, axis=1)  # output k sits at input DEC * k
        k0 = 2 * half // DEC               # first output that uses a full window
        out.append(y[:, k0:k0 + nout].astype(np.float32))
        carry = x[:, nout * DEC:]

    for p in _pieces(f):
        buf += p
        while len(buf) - pos >= 16:
            kind, typ, size, nxt = struct.unpack(">iiii", buf[pos:pos + 16])
            if len(buf) - pos < 16 + size:
                break
            if kind == 300:
                if info is None:
                    info = _info(buf[:pos])
                    meg = mne.pick_types(info, meg=True)
                    cal = np.array([c["cal"] * c["range"] for c in info["chs"]], np.float64)
                    auxi = [info["ch_names"].index(a) for a in aux]
                dt = {3: ">i4", 4: ">f4", 2: ">i2", 16: ">i2"}[typ]
                a = np.frombuffer(bytes(buf[pos + 16:pos + 16 + size]), dt).reshape(-1, len(cal)).T
                x = (a[meg] * cal[meg, None]).astype(np.float32)
                auxs.append((a[auxi] * cal[auxi, None]).astype(np.float32))
                if carry is None:
                    carry = np.repeat(x[:, :1], half, 1)
                pend.append(x)
                npend += x.shape[1]
                if npend >= 40000:
                    flush()
            pos += 16 + size
            if nxt > 0 and info is None and nxt != pos:
                raise IOError("unexpected tag order in " + f["filename"])
        if info is not None:
            del buf[:pos]
            pos = 0
    flush(last=True)
    inf = mne.pick_info(info, meg)
    with inf._unlock():
        inf["sfreq"] = SF
        inf["lowpass"] = 90.0
        inf["projs"] = []
    return mne.io.RawArray(np.concatenate(out, 1).astype(np.float64), inf), np.concatenate(auxs, 1)


def maxfilter(raw, cal, ctc):
    kw = dict(origin=(0.0, 0.0, 0.04), coord_frame="head", calibration=cal, cross_talk=ctc)
    noisy, flat = mne.preprocessing.find_bad_channels_maxwell(raw, h_freq=None, **kw)
    raw.info["bads"] = list(set(noisy) | set(flat))
    sss = mne.preprocessing.maxwell_filter(raw, **kw)
    return sss, raw.info["bads"]


def to_virtual_mags(info):
    """Matrix of EvokedArray.as_type("mag"): 306 sensors to 102 virtual magnetometers."""
    e = mne.EvokedArray(np.eye(306), info).as_type("mag", mode="accurate")
    return e.data.astype(np.float32), e.info


def mcd_runs(files, sub, skip=()):
    r = sorted(k for k in files if re.match(rf"{sub}/.*task-mcd_run-\d+_meg\.fif$", k))
    return [k for k in r if k not in skip]


def load_subject(sub, files, skip=(), blas=2):
    """All blocks of one participant. Returns (meta, trials): meta has one row per trial with the
    peak-to-peak range of its epoch, trials is float32 (trial, 102 virtual magnetometers, time), tesla."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(blas), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        pre = f"{sub}/ses-01/meg/{sub}_ses-01_"
        cal, fd1 = _memfile(get_bytes(files[pre + "acq-calibration_meg.dat"]), ".dat")
        ctc, fd2 = _memfile(get_bytes(files[pre + "acq-crosstalk_meg.fif"]), ".fif")
        meta, eps, fit, log, flash = [], [], [], [], []
        for k in mcd_runs(files, sub, skip):
            raw, aux = stream_raw(files[k])
            n = aux.shape[1]
            sss, bads = maxfilter(raw, cal, ctc)
            info, ranks = sss.info, mne.compute_rank(sss, rank="info")["meg"]
            x = mne.filter.filter_data(sss.get_data(), SF, 1.0, 40.0).astype(np.float32)
            del raw, sss
            ev = read_table(files[k.replace("_meg.fif", "_events.tsv")])
            s1 = ev["sample"].values
            s = np.round(s1 / DEC).astype(int)
            ok = (s - PRE >= 0) & (s + POST < x.shape[1])
            run = int(re.search(r"run-(\d+)", k).group(1))
            m = pd.DataFrame(dict(sub=sub, run=run, trial=np.arange(len(ev)), code=ev.value.values))[ok]
            eps.append(np.stack([x[:, i - PRE:i + POST + 1] for i in s[ok]]))
            meta.append(m)
            fit.append(x[:, ::5])
            fl = np.stack([np.abs(aux[0, i - 100:i + 1100] - np.median(aux[0, i - 100:i + 1100]))
                           for i in s1[ok] if i >= 100 and i + 1100 <= n])
            flash.append((run, m.code.values[:len(fl)], fl.astype(np.float16)))
            log.append(dict(sub=sub, run=run, file=k, seconds=n / 1000, events=len(ev), cut=int((~ok).sum()),
                            bads=" ".join(bads), rank=ranks))
        os.close(fd1), os.close(fd2)
        meta = pd.concat(meta, ignore_index=True)
        # ICA on all blocks together
        inf = info.copy()
        with inf._unlock():
            inf["sfreq"] = SF / 5
        cont = mne.io.RawArray(np.concatenate(fit, 1).astype(np.float64), inf)
        del fit
        ica = mne.preprocessing.ICA(n_components=0.99, method="picard", random_state=SEED, max_iter=500)
        ica.fit(cont)
        # detection needs the full rate for the heartbeat: take the trials of the longest block
        ecg, es = ica.find_bads_ecg(cont, method="correlation", measure="zscore", l_freq=5, h_freq=20,
                                    filter_length="4s")
        eog, bs = ica.find_bads_eog(cont, ch_name=["MEG0121", "MEG1411"], l_freq=1, h_freq=10,
                                    filter_length="6s")
        ica.exclude = list(dict.fromkeys(list(ecg[:2]) + list(eog[:2])))
        # cleaning as one matrix: apply the ICA to an identity recording, less its offset
        z = mne.EvokedArray(np.zeros((306, 1)), info)
        e = mne.EvokedArray(np.eye(306), info)
        off = ica.apply(z.copy()).data
        C = (ica.apply(e.copy()).data - off).astype(np.float32)
        V, vinfo = to_virtual_mags(info)
        gr = mne.pick_types(info, meg="grad")
        mg = mne.pick_types(info, meg="mag")
        out, pg, pm = [], [], []
        for b in eps:
            o = np.empty((len(b), 102, b.shape[2]), np.float32)
            for i, t in enumerate(b):
                c = C @ t
                # window of the paper's epoch, -200 to 1800 ms
                r = np.ptp(c[:, :PRE + 451], axis=1)
                pg.append(r[gr].max()), pm.append(r[mg].max())
                o[i] = V @ c
            out.append(o)
        meta["ptp_grad"], meta["ptp_mag"] = pg, pm
        for l in log:
            l.update(ica_n=ica.n_components_, ecg=str([int(i) for i in ecg[:2]]), eog=str([int(i) for i in eog[:2]]))
        maps = ica.get_components()[:, ica.exclude]
    return dict(meta=meta, X=np.concatenate(out), log=log, flash=flash, info=vinfo, maps=maps, minfo=info,
                zero=dict(ecg=es, eog=bs))
E
cd $TMPDIR; . env/v/bin/activate; uv pip install -q python-picard threadpoolctl; cat > t1.py <<'E'
import sys,time,os,resource;sys.path.insert(0,"entries/lerousseau-2022")
import meg_io as M,numpy as np,mne
F=M.list_files();s="sub-Ab140232";k=M.mcd_runs(F,s)[1]
t=time.time();raw,a=M.stream_raw(F[k]);print("stream",time.time()-t,raw,a.shape)
# check vs direct
pre=f"{s}/ses-01/meg/{s}_ses-01_"
cal,_=M._memfile(M.get_bytes(F[pre+"acq-calibration_meg.dat"]),".dat");ctc,_=M._memfile(M.get_bytes(F[pre+"acq-crosstalk_meg.fif"]),".fif")
t=time.time();sss,b=M.maxfilter(raw,cal,ctc);print("sss",time.time()-t,b)
t=time.time();V,i=M.to_virtual_mags(sss.info);print("virt",time.time()-t,V.shape)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
python t1.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 4, in <module>
    t=time.time();raw,a=M.stream_raw(F[k]);print("stream",time.time()-t,raw,a.shape)
                        ^^^^^^^^^^^^^^^^^^
  File "entries/lerousseau-2022/meg_io.py", line 144, in stream_raw
    info = _info(buf[:pos])
           ^^^^^^^^^^^^^^^^
  File "entries/lerousseau-2022/meg_io.py", line 110, in _info
    return mne.io.read_info(io.BytesIO(bytes(head)))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<decorator-gen-31>", line 12, in read_info
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/mne/_fiff/meas_info.py", line 2358, in read_info
    check_fname(fname, "Info", (".fif", ".fif.gz"))
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/mne/utils/check.py", line 65, in check_fname
    _validate_type(fname, "path-like", "fname")
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/mne/utils/check.py", line 703, in _validate_type
    raise TypeError(
TypeError: fname must be an instance of path-like, got <class '_io.BytesIO'> instead.
Fri Jan  1 00:17:47 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
p="entries/lerousseau-2022/meg_io.py"
s=open(p).read()
s=s.replace('''        return mne.io.read_info(io.BytesIO(bytes(head)))''','''        # mne.io.read_info takes only paths; these are the two functions it calls
        fid, tree, _ = fiff_open(io.BytesIO(bytes(head)), preload=True)
        return read_meas_info(fid, tree)[0]''')
s=s.replace("from scipy.signal import firwin, upfirdn","from mne._fiff.meas_info import read_meas_info\nfrom mne._fiff.open import fiff_open\nfrom scipy.signal import firwin, upfirdn")
open(p,"w").write(s)
E
python t1.py; date -u
```

```
stream 4.845627546310425 <RawArray | 306 x 160500 (642.0 s), ~379.7 MiB, data loaded> (1, 642000)
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 8, in <module>
    t=time.time();sss,b=M.maxfilter(raw,cal,ctc);print("sss",time.time()-t,b)
                        ^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/lerousseau-2022/meg_io.py", line 179, in maxfilter
    noisy, flat = mne.preprocessing.find_bad_channels_maxwell(raw, h_freq=None, **kw)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<decorator-gen-322>", line 12, in find_bad_channels_maxwell
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/mne/preprocessing/maxwell.py", line 2885, in find_bad_channels_maxwell
    params = _prep_maxwell_filter(
             ^^^^^^^^^^^^^^^^^^^^^
  File "<decorator-gen-318>", line 12, in _prep_maxwell_filter
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/mne/preprocessing/maxwell.py", line 610, in _prep_maxwell_filter
    ctc, sss_ctc = _read_cross_talk(cross_talk, meg_ch_names)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/mne/preprocessing/maxwell.py", line 3068, in _read_cross_talk
    sss_ctc = _read_ctc(cross_talk)
              ^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/env/v/lib/python3.12/site-packages/mne/_fiff/proc_history.py", line 315, in _read_ctc
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
p="entries/lerousseau-2022/meg_io.py"
s=open(p).read()
s=s.replace('''    """A path to an in-memory file, for the two MNE readers that take only paths."""
    fd = os.memfd_create("x" + suffix)
    os.write(fd, data)
    return f"/proc/self/fd/{fd}", fd''','''    """A path to an in-memory file, for the two MNE readers that take only paths with a suffix.
    The bytes stay in memory; the path is a symbolic link to them."""
    fd = os.memfd_create("x" + suffix)
    os.write(fd, data)
    link = os.path.join(tempfile.mkdtemp(), "x" + suffix)
    os.symlink(f"/proc/self/fd/{fd}", link)
    return link, fd''').replace("import struct\n","import struct\nimport tempfile\n")
open(p,"w").write(s)
E
cat >> t1.py <<'E'
t=time.time();R=M.load_subject(s,F);print("subject",time.time()-t,R["X"].shape);print(R["meta"].describe());[print(l) for l in R["log"]]
print(R["zero"])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
import pickle;pickle.dump(R,open(os.environ["TMPDIR"]+"/R.pkl","wb"))
E
python t1.py; date -u
```

```
stream 4.826505422592163 <RawArray | 306 x 160500 (642.0 s), ~379.7 MiB, data loaded> (1, 642000)
sss 74.41877007484436 ['MEG0311']
virt 2.2140655517578125 (102, 306)
1.3686
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 11, in <module>
    t=time.time();R=M.load_subject(s,F);print("subject",time.time()-t,R["X"].shape);print(R["meta"].describe());[print(l) for l in R["log"]]
                    ^^^^^^^^^^^^^^^^^^^
  File "entries/lerousseau-2022/meg_io.py", line 242, in load_subject
    ecg, es = ica.find_bads_ecg(cont, method="correlation", measure="zscore", l_freq=5, h_freq=20,
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: find_bads_ecg() got an unexpected keyword argument 'filter_length'
Fri Jan  1 00:22:45 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; cat > t2.py <<'E'
import sys,time,os;sys.path.insert(0,"entries/lerousseau-2022")
import meg_io as M,numpy as np,mne
from threadpoolctl import threadpool_limits
threadpool_limits(1)
F=M.list_files();s="sub-Ab140232";k=M.mcd_runs(F,s)[int(sys.argv[1])]
raw,a=M.stream_raw(F[k])
pre=f"{s}/ses-01/meg/{s}_ses-01_"
cal,_=M._memfile(M.get_bytes(F[pre+"acq-calibration_meg.dat"]),".dat");ctc,_=M._memfile(M.get_bytes(F[pre+"acq-crosstalk_meg.fif"]),".fif")
kw=dict(origin=(0.,0.,.04),coord_frame="head",calibration=cal,cross_talk=ctc)
X=raw.get_data();n=int(5*M.SF)
def sub(nc):
    st=np.linspace(0,X.shape[1]-n,nc).astype(int)
    return mne.io.RawArray(np.concatenate([X[:,i:i+n] for i in st],1),raw.info.copy())
t=time.time();r=sub(20);b=mne.preprocessing.find_bad_channels_maxwell(r,h_freq=None,**kw);print("bads20",time.time()-t,b,flush=True)
raw.info["bads"]=b[0]+b[1]
# identity as a recording: SSS as one matrix
t=time.time();i=raw.info.copy();e=mne.io.RawArray(np.eye(306),i);P=mne.preprocessing.maxwell_filter(e,**kw).get_data();print("matrix",time.time()-t,flush=True)
t=time.time();Y=mne.preprocessing.maxwell_filter(raw.copy().crop(0,20),**kw).get_data();print("direct 20s",time.time()-t)
Z=P@X[:,:Y.shape[1]];print("max rel err",np.abs(Z-Y).max()/np.abs(Y).max(),[np.abs(Z[j]-Y[j]).max()/Y[j].std() for j in (0,2)])
if len(sys.argv)>2:
    t=time.time();raw.info["bads"]=[];print("bads all",mne.preprocessing.find_bad_channels_maxwell(raw,h_freq=None,**kw),time.time()-t)
E
(timeout 170 python t2.py 0 > a0.txt 2>&1 & timeout 170 python t2.py 1 full > a1.txt 2>&1 & timeout 170 python t2.py 3 > a3.txt 2>&1 & wait); cat a0.txt a1.txt a3.txt
python -c "
import mne,inspect;print(inspect.signature(mne.preprocessing.ICA.find_bads_ecg));print(inspect.signature(mne.preprocessing.ICA.find_bads_eog))"; date -u
```

```
bads20 3.241173505783081 ([], [])
matrix 0.16505765914916992
direct 20s 0.22975635528564453
max rel err 2.232829705657949e-15 [np.float64(1.1692161322873493e-14), np.float64(9.130297045478517e-15)]
bads20 3.0708189010620117 ([], ['MEG0311'])
matrix 0.14534616470336914
direct 20s 0.2505514621734619
max rel err 3.0388185256812802e-15 [np.float64(1.2804414637092465e-14), np.float64(9.659532762741679e-15)]
bads all ([], ['MEG0311']) 14.13483214378357
bads20 3.5484869480133057 ([], [])
matrix 0.24674367904663086
direct 20s 0.3118472099304199
max rel err 2.6954679456667314e-15 [np.float64(1.1583176393350449e-14), np.float64(8.223668468366275e-15)]
(self, inst, ch_name=None, threshold='auto', start=None, stop=None, l_freq=8, h_freq=16, method='ctps', reject_by_annotation=True, measure='zscore', verbose=None)
(self, inst, ch_name=None, threshold=3.0, start=None, stop=None, l_freq=1, h_freq=10, reject_by_annotation=True, measure='zscore', verbose=None)
Fri Jan  1 00:23:24 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
p="entries/lerousseau-2022/meg_io.py"
s=open(p).read()
a=s.index("def maxfilter(");b=s.index("def to_virtual_mags")
s=s[:a]+'''def maxfilter(raw, cal, ctc, chunks=40):
    """SSS of one block. Returns the data, the info after SSS and the sensors left out as noisy or flat.

    Without movement correction or a temporal window, SSS is one matrix per block. It is computed
    once, by filtering an identity recording, and applied to the data; this equals MNE's output on
    the data to rounding (`check_sss`). Noisy sensors are searched in 40 stretches of 5 s spread evenly
    over the block, MNE's own stretch length."""
    kw = dict(origin=(0.0, 0.0, 0.04), coord_frame="head", calibration=cal, cross_talk=ctc)
    x, n = raw.get_data(), int(5 * SF)
    st = np.linspace(0, x.shape[1] - n, min(chunks, x.shape[1] // n)).astype(int)
    part = mne.io.RawArray(np.concatenate([x[:, i:i + n] for i in st], 1), raw.info.copy())
    noisy, flat = mne.preprocessing.find_bad_channels_maxwell(part, h_freq=None, **kw)
    bads = sorted(set(noisy) | set(flat))
    info = raw.info.copy()
    info["bads"] = bads
    p = mne.preprocessing.maxwell_filter(mne.io.RawArray(np.eye(306), info), **kw)
    return p.get_data() @ x, p.info, bads


def check_sss(raw, cal, ctc):
    """Largest difference between the matrix form and maxwell_filter on 20 s, relative to the data."""
    kw = dict(origin=(0.0, 0.0, 0.04), coord_frame="head", calibration=cal, cross_talk=ctc)
    d = mne.preprocessing.maxwell_filter(raw.copy().crop(0, 20), **kw).get_data()
    p = mne.preprocessing.maxwell_filter(mne.io.RawArray(np.eye(306), raw.info.copy()), **kw).get_data()
    return np.abs(p @ raw.get_data()[:, :d.shape[1]] - d).max() / np.abs(d).max()


'''+s[b:]
s=s.replace('''            sss, bads = maxfilter(raw, cal, ctc)
            info, ranks = sss.info, mne.compute_rank(sss, rank="info")["meg"]
            x = mne.filter.filter_data(sss.get_data(), SF, 1.0, 40.0).astype(np.float32)
            del raw, sss''','''            x, info, bads = maxfilter(raw, cal, ctc)
            ranks = int(info["proc_history"][0]["max_info"]["sss_info"]["nfree"])
            x = mne.filter.filter_data(x, SF, 1.0, 40.0).astype(np.float32)
            del raw''')
s=s.replace('''        # detection needs the full rate for the heartbeat: take the trials of the longest block
''','').replace('''method="correlation", measure="zscore", l_freq=5, h_freq=20,
                                    filter_length="4s")''','''method="ctps")''').replace('''l_freq=1, h_freq=10,
                                    filter_length="6s")''','''l_freq=1, h_freq=10)''')
s=s.replace("blas=2","blas=1")
open(p,"w").write(s)
E
cat > t3.py <<'E'
import sys,time,os,resource,pickle;sys.path.insert(0,"entries/lerousseau-2022")
import cProfile,pstats
import meg_io as M
F=M.list_files();s=sys.argv[1]
t=time.time();p=cProfile.Profile();p.enable();R=M.load_subject(s,F);p.disable();print(s,"subject",time.time()-t,R["X"].shape,"GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(R["meta"][["ptp_grad","ptp_mag"]].quantile([.5,.9,.99,1]));[print({k:v for k,v in l.items() if k!="file"}) for l in R["log"]]
pickle.dump(R,open(os.environ["TMPDIR"]+f"/R_{s}.pkl","wb"))
pstats.Stats(p).sort_stats("cumtime").print_stats(28)
E
(for s in sub-Ab140232 sub-Mm150194; do timeout 600 python t3.py $s > o_$s.txt 2>&1 & done; wait); cut -c1-170 o_sub-Ab140232.txt; head -20 o_sub-Mm150194.txt|cut -c1-200; date -u
```

```
sub-Ab140232 subject 145.44319772720337 (1497, 102, 531) GB 5.52536
          ptp_grad       ptp_mag
0.50  9.325930e-11  3.107576e-12
0.90  1.239480e-10  4.080219e-12
0.99  1.587487e-10  5.199165e-12
1.00  2.119808e-09  2.876713e-11
{'sub': 'sub-Ab140232', 'run': 2, 'seconds': 314.0, 'events': 150, 'cut': 1, 'bads': '', 'rank': 70, 'ica_n': np.int64(53), 'ecg': '[]', 'eog': '[0, 2]'}
{'sub': 'sub-Ab140232', 'run': 3, 'seconds': 642.0, 'events': 149, 'cut': 0, 'bads': 'MEG0311', 'rank': 70, 'ica_n': np.int64(53), 'ecg': '[]', 'eog': '[0, 2]'}
{'sub': 'sub-Ab140232', 'run': 4, 'seconds': 519.0, 'events': 151, 'cut': 0, 'bads': '', 'rank': 71, 'ica_n': np.int64(53), 'ecg': '[]', 'eog': '[0, 2]'}
{'sub': 'sub-Ab140232', 'run': 5, 'seconds': 305.0, 'events': 150, 'cut': 1, 'bads': '', 'rank': 71, 'ica_n': np.int64(53), 'ecg': '[]', 'eog': '[0, 2]'}
{'sub': 'sub-Ab140232', 'run': 6, 'seconds': 308.0, 'events': 150, 'cut': 1, 'bads': '', 'rank': 71, 'ica_n': np.int64(53), 'ecg': '[]', 'eog': '[0, 2]'}
{'sub': 'sub-Ab140232', 'run': 7, 'seconds': 573.0, 'events': 150, 'cut': 0, 'bads': '', 'rank': 71, 'ica_n': np.int64(53), 'ecg': '[]', 'eog': '[0, 2]'}
{'sub': 'sub-Ab140232', 'run': 8, 'seconds': 534.0, 'events': 150, 'cut': 0, 'bads': 'MEG0311', 'rank': 71, 'ica_n': np.int64(53), 'ecg': '[]', 'eog': '[0, 2]'}
{'sub': 'sub-Ab140232', 'run': 9, 'seconds': 320.0, 'events': 150, 'cut': 0, 'bads': '', 'rank': 71, 'ica_n': np.int64(53), 'ecg': '[]', 'eog': '[0, 2]'}
{'sub': 'sub-Ab140232', 'run': 10, 'seconds': 512.0, 'events': 150, 'cut': 0, 'bads': 'MEG1031', 'rank': 72, 'ica_n': np.int64(53), 'ecg': '[]', 'eog': '[0, 2]'}
{'sub': 'sub-Ab140232', 'run': 11, 'seconds': 512.0, 'events': 150, 'cut': 0, 'bads': '', 'rank': 69, 'ica_n': np.int64(53), 'ecg': '[]', 'eog': '[0, 2]'}
         68955347 function calls (60055364 primitive calls) in 145.416 seconds

   Ordered by: cumulative time
   List reduced from 6961 to 28 due to restriction <28>
[... 54 more lines not kept]
```

**Agent**

Preprocessing takes about 150 s per participant with two in parallel, so about 16 minutes for everyone. The heartbeat detector picks no components, which needs checking before the full run.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
import pickle,numpy as np
for s in ["sub-Ab140232","sub-Mm150194"]:
    R=pickle.load(open(f"R_{s}.pkl","rb"));e=np.asarray(R["zero"]["ecg"]);o=R["zero"]["eog"]
    print(s,"ecg scores sorted",np.round(np.sort(e)[::-1][:6],3),np.argsort(e)[::-1][:6])
    for c in o: c=np.asarray(c);i=np.argsort(-abs(c))[:5];print("  eog",i,np.round(c[i],3))
E
cat > t4.py <<'E'
# heartbeat detection on two blocks of one participant: continuous 250 Hz against every fifth sample
import sys,os,time;sys.path.insert(0,"entries/lerousseau-2022")
import meg_io as M,numpy as np,mne,pickle
from threadpoolctl import threadpool_limits
threadpool_limits(1);s=sys.argv[1];F=M.list_files()
pre=f"{s}/ses-01/meg/{s}_ses-01_"
cal,_=M._memfile(M.get_bytes(F[pre+"acq-calibration_meg.dat"]),".dat");ctc,_=M._memfile(M.get_bytes(F[pre+"acq-crosstalk_meg.fif"]),".fif")
X=[]
for k in M.mcd_runs(F,s)[:2]:
    raw,a=M.stream_raw(F[k]);x,i,b=M.maxfilter(raw,cal,ctc);X.append(mne.filter.filter_data(x,250.,1,40)[:,:60000])
X=np.concatenate(X,1);full=mne.io.RawArray(X,i);j=i.copy()
with j._unlock(): j["sfreq"]=50.
dec=mne.io.RawArray(X[:,::5],j)
ica=mne.preprocessing.ICA(n_components=.99,method="picard",random_state=1,max_iter=500).fit(full,decim=5)
ev,_,rate=mne.preprocessing.find_ecg_events(full);print(s,"pulse",rate)
for n,r in (("full",full),("dec",dec)):
    for m in ("ctps","correlation"):
        g,sc=ica.find_bads_ecg(r,method=m);o=np.argsort(-abs(sc))[:4];print(n,m,[int(q) for q in g],o,np.round(sc[o],2),flush=True)
E
(for s in sub-Ab140232 sub-Mm150194 sub-Lb160367; do timeout 200 python t4.py $s > h_$s.txt 2>&1 & done; wait); tail -n 6 h_*; date -u
```

```
sub-Ab140232 ecg scores sorted [0.015 0.01  0.009 0.006 0.005 0.005] [25  0  2 11 46 37]
  eog [ 0  2 23 12 16] [-0.791  0.479  0.233 -0.231  0.185]
  eog [ 0  2 12 11  9] [ 0.668 -0.605  0.404  0.26  -0.142]
sub-Mm150194 ecg scores sorted [0.055 0.026 0.023 0.006 0.004 0.004] [15 28  1 49 23 45]
  eog [ 1 22 35 25 28] [-0.883 -0.185  0.143  0.13   0.127]
  eog [ 1 51 15 25 35] [ 0.926 -0.174 -0.164 -0.118 -0.089]
==> h_sub-Ab140232.txt <==
sub-Ab140232 pulse 91.25
full ctps [] [ 1 24 27 14] [0.04 0.03 0.03 0.03]
full correlation [14] [14 11  0  9] [0.54 0.35 0.34 0.27]
dec ctps [] [24  1 38 27] [0.02 0.01 0.01 0.01]
dec correlation [14] [14  0 11  9] [0.53 0.35 0.32 0.24]

==> h_sub-Lb160367.txt <==
sub-Lb160367 pulse 104.0
full ctps [] [ 0 24 46 22] [0.06 0.03 0.02 0.02]
full correlation [] [17 12 29 44] [-0.4  -0.36  0.35  0.29]
dec ctps [] [ 0 24 29 44] [0.03 0.02 0.01 0.01]
dec correlation [29] [29 17 12 44] [ 0.41 -0.35 -0.34  0.3 ]

[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
p="entries/lerousseau-2022/meg_io.py"
s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('method="ctps")','method="correlation")')
R('''used: components for 99% of the variance, heartbeat components by cross-trial phase statistics
  against a heartbeat signal built from the magnetometers, and blink components by correlation with
  the two''','''used: components for 99% of the variance, heartbeat components by correlation with a heartbeat
  signal built from the magnetometers, and blink components by correlation with the two''')
R('''            eps.append(np.stack([x[:, i - PRE:i + POST + 1] for i in s[ok]]))''','''            # half precision (relative error 5e-4) in units of 10 fT and 10 fT/cm
            eps.append(np.stack([(x[:, i - PRE:i + POST + 1] * up).astype(np.float16) for i in s[ok]]))''')
R('''            fit.append(x[:, ::5])
''','''            fit.append(x[:, ::5].copy())
''')
a=s.index("            fl = np.stack([np.abs(aux");b=s.index("            log.append(dict(sub=sub, run=run")
s=s[:a]+'''            flash.append(dict(run=run, code=m.code.values, onsets=flashes(aux[0], s1[ok])))
'''+s[b:]
R('''            m = pd.DataFrame(dict(sub=sub, run=run,''','''            gr, mg = mne.pick_types(info, meg="grad"), mne.pick_types(info, meg="mag")
            up = np.empty((306, 1), np.float32)
            up[gr], up[mg] = 1e12, 1e14
            m = pd.DataFrame(dict(sub=sub, run=run,''')
R('''        gr = mne.pick_types(info, meg="grad")
        mg = mne.pick_types(info, meg="mag")
''','')
R("max_iter=500)\n        ica.fit(cont)","max_iter=500)\n        ica.fit(cont, decim=2)")
R('''        for b in eps:
            o = np.empty((len(b), 102, b.shape[2]), np.float32)
            for i, t in enumerate(b):
                c = C @ t
''','''        while eps:
            b = eps.pop(0)
            o = np.empty((len(b), 102, b.shape[2]), np.float16)
            for i, t in enumerate(b):
                c = C @ (t.astype(np.float32) / up)
''')
R("o[i] = V @ c","o[i] = (V @ c) * 1e15")
R("trials is float32 (trial, 102 virtual magnetometers, time), tesla.","trials is float16 (trial, 102 virtual magnetometers, time), in fT.")
R("def load_subject(",'''def flashes(diode, samples):
    """Times (ms from the trigger) at which the photodiode leaves its resting level in each trial."""
    out = []
    for i in samples:
        d = diode[max(i, 0):i + 1100]
        d = np.abs(d - np.median(d))
        up = np.flatnonzero((d[1:] > 0.5) & (d[:-1] <= 0.5)) + 1 if d.max() > 0.5 else np.array([], int)
        out.append([int(u) for j, u in enumerate(up) if j == 0 or u - up[j - 1] > 20])
    return out


def load_subject(''')
s+='''

def _work(a):
    import resource
    sub, skip = a
    r = load_subject(sub, _FILES, skip)
    r["peak_gb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    return r


def load_all(subs, files, skip=(), workers=2, report=print):
    """load_subject for every participant, two at a time, each in a fresh process (about 16 minutes)."""
    import multiprocessing as mp
    global _FILES
    _FILES = files
    out = {}
    with mp.get_context("fork").Pool(workers, maxtasksperchild=1) as pool:
        for r in pool.imap(_work, [(s, skip) for s in subs], chunksize=1):
            s = r["log"][0]["sub"]
            out[s] = r
            report(s, r["X"].shape, f"peak {r['peak_gb']:.1f} GB")
    return out
'''
open(p,"w").write(s)
E
cat > full.py <<'E'
import sys,time,os,pickle;sys.path.insert(0,"entries/lerousseau-2022")
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[v]="1"
import meg_io as M
F=M.list_files()
S="Ab140232 Jl150443 Mm150194 Al150424 Mp110340 Rt160359 Cb140229 Cc160310 Lb160367 Mb160304 Mk150295 Sl160372 Mp150285".split()
S=["sub-"+s for s in S]; 
if len(sys.argv)>1:S=S[int(sys.argv[1]):int(sys.argv[2])]
t=time.time()
def rep(*a): print(round(time.time()-t),*a,flush=True)
R=M.load_all(S,F,skip=("sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-05_meg.fif",),report=rep)
for s in S: pickle.dump(R[s],open(os.environ["TMPDIR"]+f"/S_{s}.pkl","wb"),protocol=4)
E
rm -f R.pkl R_*.pkl; timeout 400 python full.py 0 2; free -g|head -2; date -u
```

```
119 sub-Ab140232 (1497, 102, 531) peak 3.6 GB
119 sub-Jl150443 (1346, 102, 531) peak 3.3 GB
               total        used        free      shared  buff/cache   available
Mem:              15           2           7           0           6          13
Fri Jan  1 00:29:38 UTC 2027
Shell cwd was reset to
```

**Agent**

Peak memory is now 3.6 GB per worker. While the remaining 11 participants load with two workers, I'll use the idle cores for the behavioural half: the detector model, the fits and the mixed models.

**Agent calls Bash**

```bash
cat > entries/lerousseau-2022/mcd.py <<'E'
"""The Multisensory Correlation Detector, its fit to behavior, and the mixed models.

Equations 1 to 7 and the fitting procedure are the paper's (Methods, Multisensory correlation
detector model; Methods, Multisensory Correlation Detector model fitting). Choices of this attempt
are marked as such where they are made.
"""
import numpy as np
import pandas as pd
from numba import njit
from scipy import optimize, stats
from scipy.special import expit, log_ndtr

# Supplementary Table 1, ms, (sound, flash). The photodiode confirms the second row as the flashes.
SEQ = {1: ((53, 194, 372, 511, 800), (288, 494, 601, 731, 834)),
       2: ((118, 214, 693, 752, 807), (163, 364, 524, 614, 940)),
       3: ((338, 397, 534, 734, 844), (104, 188, 262, 442, 807)),
       4: ((65, 184, 238, 646, 883), (117, 184, 322, 413, 469)),
       5: ((108, 298, 489, 739, 900), (128, 278, 505, 783, 879)),
       6: ((64, 165, 491, 587, 645), (58, 130, 363, 624, 788))}
FIRST = {k: min(a + v) for k, (a, v) in SEQ.items()}
# Last digit of the event code to sequence, read from the photodiode (notebook, data check).
CODE_SEQ = {1: 4, 2: 6, 3: 5, 4: 1, 5: 2, 6: 3}
# Table 1, in its ID order, ms: visual, auditory, audiovisual.
TABLE1 = np.array([(130, 84, 519), (137, 80, 490), (120, 58, 562), (152, 110, 1147), (142, 92, 882),
                   (141, 73, 1087), (122, 50, 748), (123, 53, 372), (114, 52, 764), (109, 52, 779),
                   (103, 54, 799), (119, 64, 779), (122, 74, 770)], float)


def impulses(fs=1000, dur=4.2):
    """Sound and flash signals of the six sequences, 10 ms pulses (Methods, Stimuli), from the trigger."""
    n = int(dur * fs)
    s = np.zeros((6, 2, n))
    for k, av in SEQ.items():
        for m in (0, 1):
            for t in av[m]:
                i = int(round(t * fs / 1000))
                s[k - 1, m, i:i + int(round(0.01 * fs))] = 1
    return s


_IMP = impulses()
_I0 = np.array([FIRST[k] for k in range(1, 7)])


@njit(cache=False, fastmath=True)
def _lp(x, tau):
    """x convolved with t exp(-t / tau), t in seconds sampled at 1 kHz."""
    a = np.exp(-0.001 / tau)
    y = np.empty_like(x)
    u = v = 0.0
    for i in range(len(x)):       # h[n] = n a^n: two first-order filters in series
        v = a * (v + u)
        u = a * u + x[i]
        y[i] = v
    return y


@njit(cache=False, fastmath=True)
def _units(sa, sv, tv, ta, tav):
    A, V = _lp(sa, ta), _lp(sv, tv)
    s1, s2 = _lp(A, tav) * V, _lp(V, tav) * A
    return A, V, s1 * s2, s2 - s1


@njit(cache=False, fastmath=True)
def _means(imp, i0, tv, ta, tav):
    out = np.empty((2, 6))
    for k in range(6):
        _, _, c, l = _units(imp[k, 0], imp[k, 1], tv, ta, tav)
        out[0, k] = c[i0[k]:i0[k] + 3000].mean()  # 3 s from the first impulse (Methods, model fitting)
        out[1, k] = l[i0[k]:i0[k] + 3000].mean()
    return out


def units(tau):
    """Time courses at 1 kHz from the trigger, (sequence, [A, V, CORR, LAG], time). tau in ms: V, A, AV."""
    return np.array([_units(_IMP[k, 0], _IMP[k, 1], *(np.asarray(tau) / 1000)) for k in range(6)])


def zmeans(tau):
    """Time-averaged CORR and LAG, z-scored over the six sequences: (2, 6), sequence 1 first."""
    m = _means(_IMP, _I0, *(np.asarray(tau, float) / 1000))
    return (m - m.mean(1, keepdims=True)) / m.std(1, keepdims=True)


# ---- fit of the time constants -------------------------------------------------------------------
def _glm(x, k, n, link):
    """Binomial fit of intercept and slope; returns the negative log likelihood and the two values."""
    if link == "logit":
        ll = lambda e: (k * -np.logaddexp(0, -e) + (n - k) * -np.logaddexp(0, e)).sum()
        b = np.zeros(2)
        for _ in range(60):
            e = b[0] + b[1] * x
            p = expit(e)
            w = n * p * (1 - p) + 1e-9
            g = np.array([(k - n * p).sum(), ((k - n * p) * x).sum()])
            H = np.array([[w.sum(), (w * x).sum()], [(w * x).sum(), (w * x * x).sum()]])
            d = np.linalg.solve(H, g)
            f = 1.0
            while f > 1e-3 and ll(b[0] + f * d[0] + (b[1] + f * d[1]) * x) < ll(e) - 1e-9:
                f /= 2
            b = b + f * d
            if np.abs(d).max() < 1e-7:
                break
        return -ll(b[0] + b[1] * x), b
    f = lambda b: -(k * log_ndtr(b[0] + b[1] * x) + (n - k) * log_ndtr(-b[0] - b[1] * x)).sum()
    r = optimize.minimize(f, _glm(x, k, n, "logit")[1] * 0.6, method="BFGS")
    return r.fun, r.x


# Search bounds (ms) for tau_V, tau_A, tau_AV. The paper gives none; these are this attempt's.
BOUNDS = np.array([(10, 400), (10, 400), (50, 3000)], float)


def nll(tau, k, n, link="logit"):
    """-log likelihood of both tasks for one participant. k, n: (2, 6), sequence 1 first."""
    if np.any(tau < BOUNDS[:, 0]) or np.any(tau > BOUNDS[:, 1]):
        return 1e9
    z = zmeans(tau)
    return sum(_glm(z[t], k[t], n[t], link)[0] for t in (0, 1))


def fit_tau(k, n, seed, link="logit", repeats=10, particles=16, iters=25):
    """Particle swarm followed by a simplex search, `repeats` times, best kept (Methods, model fitting).
    The four regression parameters are solved exactly for each set of time constants."""
    rng = np.random.default_rng(seed)
    best = []
    lo, hi = np.log(BOUNDS).T
    f = lambda q: nll(np.exp(q), k, n, link)
    for _ in range(repeats):
        x = rng.uniform(lo, hi, (particles, 3))
        v = np.zeros_like(x)
        pb, pf = x.copy(), np.array([f(q) for q in x])
        for _ in range(iters):
            g = pb[pf.argmin()]
            v = 0.72 * v + 1.49 * rng.random(x.shape) * (pb - x) + 1.49 * rng.random(x.shape) * (g - x)
            x = np.clip(x + v, lo, hi)
            fx = np.array([f(q) for q in x])
            m = fx < pf
            pb[m], pf[m] = x[m], fx[m]
        r = optimize.minimize(f, pb[pf.argmin()], method="Nelder-Mead",
                              options=dict(xatol=1e-4, fatol=1e-6, maxiter=600))
        best.append((r.fun, *np.exp(r.x)))
    best = np.array(sorted(best))
    return best[0, 1:], best[0, 0], best


# ---- mixed models --------------------------------------------------------------------------------
def glmm(y, X, g, slope=None, n=None):
    """Logistic mixed model, random intercept per group (and a random slope, independent of it, on
    column `slope` of X), by the Laplace approximation, as lme4's glmer does by default. Wald z tests.
    y: successes, n: trials per row (default 1). Returns a dict with beta, se, p, loglik and the modes."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    n = np.ones(len(y)) if n is None else np.asarray(n, float)
    _, g = np.unique(g, return_inverse=True)
    G = g.max() + 1
    Z = np.ones((len(y), 1)) if slope is None else np.c_[np.ones(len(y)), X[:, slope]]
    q, px = Z.shape[1], X.shape[1]
    state = {"u": np.zeros((G, q))}

    def dev(par, full=False):
        b, sd = par[:px], np.exp(par[px:])
        ZS = Z * sd
        eta0, u = X @ b, state["u"]

        def pen(u):
            e = eta0 + (ZS * u[g]).sum(1)
            return e, np.bincount(g, n * np.logaddexp(0, e) - y * e, G) + 0.5 * (u ** 2).sum(1)
        e, f = pen(u)
        for _ in range(100):
            p = expit(e)
            w = n * p * (1 - p)
            H = np.empty((G, q, q))
            r = np.empty((G, q))
            for i in range(q):
                r[:, i] = np.bincount(g, ZS[:, i] * (y - n * p), G) - u[:, i]
                for j in range(q):
                    H[:, i, j] = np.bincount(g, ZS[:, i] * ZS[:, j] * w, G) + (i == j)
            d = np.linalg.solve(H, r[..., None])[..., 0]
            s = np.ones(G)
            for _ in range(30):
                e2, f2 = pen(u + s[:, None] * d)
                bad = f2 > f + 1e-10
                if not bad.any():
                    break
                s[bad] /= 2
            u, e, f = u + s[:, None] * d, e2, f2
            if np.abs(d).max() < 1e-8:
                break
        state["u"] = u
        out = f.sum() + 0.5 * np.linalg.slogdet(H)[1].sum()
        return (out, u * sd, e) if full else out

    b0 = np.zeros(px)
    for _ in range(25):
        p = expit(X @ b0)
        b0 = b0 + np.linalg.solve(X.T @ (X * (n * p * (1 - p))[:, None]) + 1e-9 * np.eye(px), X.T @ (y - n * p))
    r = optimize.minimize(dev, np.r_[b0, np.full(q, -1.0)], method="BFGS", options=dict(gtol=1e-4))
    par = r.x
    k = len(par)
    h = np.r_[1e-3 * np.maximum(1, np.abs(par[:px])), np.full(q, 1e-2)]
    # variance parameters at the boundary (sd near 0) leave the Hessian for the fixed effects
    keep = [i for i in range(k) if i < px or par[i] > -6]
    Hm = np.empty((len(keep),) * 2)
    f0 = dev(par)
    for a, i in enumerate(keep):
        for c, j in enumerate(keep[:a + 1]):
            ei, ej = np.eye(k)[i] * h[i], np.eye(k)[j] * h[j]
            if i == j:
                v = (dev(par + ei) - 2 * f0 + dev(par - ei)) / h[i] ** 2
            else:
                v = (dev(par + ei + ej) - dev(par + ei - ej) - dev(par - ei + ej) + dev(par - ei - ej)) / (4 * h[i] * h[j])
            Hm[a, c] = Hm[c, a] = v
    se = np.sqrt(np.diag(np.linalg.inv(Hm)))[:px]
    ll, u, eta = dev(par, True)
    return dict(beta=par[:px], se=se, p=2 * stats.norm.sf(np.abs(par[:px] / se)), sd=np.exp(par[px:]),
                loglik=-ll, u=u, fitted=expit(eta))


def lmm(y, X, g):
    """Linear mixed model with a random intercept per group, REML, with Satterthwaite p-values
    (Methods, model fitting: lmerTest). Returns beta, se, df, p."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    _, g = np.unique(g, return_inverse=True)
    G, n, px = g.max() + 1, len(y), X.shape[1]
    ng = np.bincount(g, minlength=G)
    gs = lambda M: np.stack([np.bincount(g, M[:, i], G) for i in range(M.shape[1])], 1)
    yX = np.c_[X, y]
    T, S = yX.T @ yX, gs(yX)
    sc = np.var(y)

    def parts(s2, t2):
        w = t2 / (s2 + ng * t2)
        M = (T - S.T @ (S * w[:, None])) / s2
        return M[:px, :px], M[:px, px], M[px, px], np.log(s2) * n + np.log1p(ng * t2 / s2).sum()

    def dev(v):
        s2, t2 = v[0], v[1]
        A, b, c, ld = parts(s2, t2)
        return ld + np.linalg.slogdet(A)[1] + c - b @ np.linalg.solve(A, b)

    r = min((optimize.minimize(lambda q: dev(np.exp(q) * sc), q0, method="Nelder-Mead",
                               options=dict(xatol=1e-7, fatol=1e-9, maxiter=2000))
             for q0 in ((-0.5, -1.5), (-0.1, -5.0))), key=lambda r: r.fun)
    v = np.exp(r.x) * sc
    A, b, _, _ = parts(*v)
    C = np.linalg.inv(A)
    beta, se = C @ b, np.sqrt(np.diag(C))
    if v[1] < 1e-6 * v[0]:      # singular fit: ordinary regression
        df = np.full(px, n - px, float)
    else:
        h = v * 1e-3
        E = np.diag(h)
        H = np.array([[(dev(v + E[i] + E[j]) - dev(v + E[i] - E[j]) - dev(v - E[i] + E[j]) + dev(v - E[i] - E[j]))
                       / (4 * h[i] * h[j]) for j in (0, 1)] for i in (0, 1)])
        W = 2 * np.linalg.inv(H)
        gr = np.array([(np.diag(np.linalg.inv(parts(*(v + E[i]))[0])) - np.diag(np.linalg.inv(parts(*(v - E[i]))[0])))
                       / (2 * h[i]) for i in (0, 1)])
        df = 2 * se ** 4 / np.einsum("ik,ij,jk->k", gr, W, gr)
    return dict(beta=beta, se=se, df=df, p=2 * stats.t.sf(np.abs(beta / se), df), var=v)


def ols(y, X):
    y, X = np.asarray(y, float), np.asarray(X, float)
    C = np.linalg.inv(X.T @ X)
    b = C @ X.T @ y
    df = len(y) - X.shape[1]
    se = np.sqrt(np.diag(C) * ((y - X @ b) ** 2).sum() / df)
    return dict(beta=b, se=se, df=np.full(len(b), df), p=2 * stats.t.sf(np.abs(b / se), df))


def z(x):
    x = np.asarray(x, float)
    return (x - x.mean()) / x.std()
E
cat > $TMPDIR/b1.py <<'E'
import sys,os,time;sys.path.insert(0,"entries/lerousseau-2022")
import mcd as K,numpy as np,pandas as pd,zlib
from multiprocessing import Pool
b,E=pd.read_pickle(os.environ["TMPDIR"]+"/beh.pkl")
S="Ab140232 Jl150443 Mm150194 Al150424 Mp110340 Rt160359 Cb140229 Cc160310 Lb160367 Mb160304 Mk150295 Sl160372 Mp150285".split()
b["sub"]=b.subjectName.str.capitalize();b["task"]=(b.blocType=="SEQUENCE_TOJ").astype(int);b["seq"]=(b.stimTigger%10).map(K.CODE_SEQ)
b["y"]=b.response.isin(["common","visualfirst"]).astype(int)
k=np.zeros((13,2,6));n=k.copy()
for (s,t,q),d in b.groupby(["sub","task","seq"]): k[S.index(s),t,q-1]=d.y.sum();n[S.index(s),t,q-1]=len(d)
P=k/n;print(P.mean(0).round(2))
print("z table1 mean",np.mean([K.zmeans(t) for t in K.TABLE1],0).round(2))
t0=time.time();
def nl(order,lab=None):return sum(K.nll(K.TABLE1[i],k[j],n[j]) for i,j in enumerate(order))
al=sorted(range(13),key=lambda i:S[i]);print("nll README order",nl(range(13)),"participants.tsv order",nl(al))
rng=np.random.default_rng(0);r=[nl(rng.permutation(13)) for _ in range(200)];print("random orders min/med",min(r),np.median(r),time.time()-t0)
def mk(M):
    Z=np.array(M);X=[];return Z
def reg(Z,t):
    y=k[:,t].ravel();N=n[:,t].ravel();x=Z[:,t].ravel();g=np.repeat(np.arange(13),6);X=np.c_[np.ones(78),x]
    m=K.glmm(y,X,g,n=N);ms=K.glmm(y,X,g,n=N,slope=1);p=m["fitted"].reshape(13,6);o=P[:,t]
    r2=lambda o,p:1-((o-p)**2).sum(-1)/((o-o.mean(-1,keepdims=True))**2).sum(-1)
    c2=lambda o,p:np.array([np.corrcoef(a,b)[0,1]**2 for a,b in zip(o,p)])
    ind=np.array([K.expit(np.c_[np.ones(6),Z[i,t]]@K._glm(Z[i,t],k[i,t],n[i,t],"logit")[1]) for i in range(13)])
    print("  task",t,"beta",m["beta"][1].round(3),m["se"][1].round(3),"slope",ms["beta"][1].round(3),ms["se"][1].round(3),"R2 glmm",r2(o,p).mean().round(3),"r2",c2(o,p).mean().round(3),"ind",r2(o,ind).mean().round(3),c2(o,ind).mean().round(3),"all78",r2(o.ravel(),p.ravel()).round(3),np.corrcoef(o.ravel(),p.ravel())[0,1].round(3)**2)
Z=np.array([K.zmeans(t) for t in K.TABLE1]);[reg(Z,t) for t in(0,1)]
def f(a):
    i,l=a;return K.fit_tau(k[i],n[i],zlib.crc32(b"lerousseau-2022/table1-time-constants")+i,l)
with Pool(2) as p:
  for l in ("logit",):
    t0=time.time();R=p.map(f,[(i,l) for i in range(13)],chunksize=1);T=np.array([r[0] for r in R]);print(l,time.time()-t0);print(np.c_[T.round(0),K.TABLE1,[r[1] for r in R],[K.nll(K.TABLE1[i],k[i],n[i],l) for i in range(13)],[r[2][4,0] for r in R]].round(1));print(T.mean(0),np.median(T,0))
    Z=np.array([K.zmeans(t) for t in T]);[reg(Z,t) for t in(0,1)]
for a,c in ((0,1),(1,0)):
    g=np.repeat(np.arange(13),6)
    for nm,q in (("raw",lambda x:x),("z",K.z)):
        for fn in ("lmm","ols"):
            X=np.c_[np.ones(78),q(P[:,a].ravel())];y=q(P[:,c].ravel());m=K.lmm(y,X,g) if fn=="lmm" else K.ols(y,X);print("corr",a,"->",c,nm,fn,m["beta"][1].round(3),m["se"][1].round(3),m["p"][1].round(4),m["df"][1].round(1))
m=K.lmm(b.rt,np.c_[np.ones(len(b)),b.task],b["sub"]);print("rt",{q:np.round(v,4) for q,v in m.items()});print(b.groupby("task").rt.agg(["mean","median"]))
E
cd $TMPDIR; . env/v/bin/activate; (OMP_NUM_THREADS=1 python full.py 2 6 > full1.txt 2>&1 & sleep 1; OMP_NUM_THREADS=1 timeout 400 python b1.py; wait); cat full1.txt; date -u
```

```
[[0.29 0.48 0.76 0.1  0.95 0.88]
 [0.13 0.49 0.81 0.67 0.63 0.64]]
z table1 mean [[-1.06  0.32  0.39 -1.18  1.65 -0.12]
 [-1.76 -0.04  1.63  0.45 -0.15 -0.12]]
nll README order 5797.057975409972 participants.tsv order 5882.497418190296
random orders min/med 5802.002518561063 5897.626973871531 1.8214282989501953
  task 0 beta 1.631 0.046 slope 1.664 0.111 R2 glmm 0.679 r2 0.7 ind 0.708 0.708 all78 0.666 0.6658559999999999
  task 1 beta 0.994 0.036 slope 1.122 0.156 R2 glmm 0.486 r2 0.763 ind 0.77 0.771 all78 0.728 0.729316
logit 25.090012550354004
[[ 137.   104.   362.   130.    84.   519.   403.3  411.   403.3]
 [ 136.    87.   398.   137.    80.   490.   335.8  339.8  349.9]
 [  21.    10.  3000.   120.    58.   562.   388.5  427.6  388.5]
 [ 124.   101.   467.   152.   110.  1147.   531.4  541.4  534. ]
 [ 128.    99.   423.   142.    92.   882.   402.4  428.1  402.4]
 [  78.    57.  3000.   141.    73.  1087.   340.5  467.9  340.5]
 [  17.    10.  3000.   122.    50.   748.   326.4  504.   326.4]
 [ 140.    92.   300.   123.    53.   372.   384.7  392.1  393.7]
 [ 118.    79.   310.   114.    52.   764.   476.3  513.1  489.4]
 [  26.    10.   390.   109.    52.   779.   387.1  499.7  387.1]
 [ 107.    76.   369.   103.    54.   799.   515.1  528.   518.6]
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
p="entries/lerousseau-2022/meg_io.py"
s=open(p).read()
s=s.replace('calibration=cal, cross_talk=ctc)\n    x, n = raw','calibration=cal, cross_talk=ctc,\n              bad_condition="ignore")  # one block exceeds MNE\'s limit of 1000 slightly (1174)\n    x, n = raw')
open(p,"w").write(s)
E
cat > full.py <<'E'
import sys,time,os,pickle;sys.path.insert(0,"entries/lerousseau-2022")
import meg_io as M
F=M.list_files()
t=time.time()
for s in sys.argv[1:]:
    s="sub-"+s
    R=M.load_subject(s,F,("sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-05_meg.fif",))
    pickle.dump(R,open(os.environ["TMPDIR"]+f"/S_{s}.pkl","wb"),protocol=4);print(round(time.time()-t),s,R["X"].shape,flush=True)
    del R
E
cat > b2.py <<'E'
exec(open("b1.py").read().split("def mk(M)")[0].split("rng=np")[0])
base=dict(K.CODE_SEQ)
for nm,pm in (("true",[0,1,2,3,4,5]),("swap seq2/seq6",[0,5,2,3,4,1])):
    kk,nn=k[:,:,pm],n[:,:,pm];PP=kk/nn
    def nl(o):return [K.nll(K.TABLE1[i],kk[j],nn[j]) for i,j in enumerate(o)]
    Z=np.array([K.zmeans(t) for t in K.TABLE1])
    print(nm,"nll README",round(sum(nl(range(13))),1),"tsv",round(sum(nl(al)),1),"per-subject r2 CJ",np.mean([np.corrcoef(Z[i,0],PP[i,0])[0,1]**2 for i in range(13)]).round(3),"TOJ",np.mean([np.corrcoef(Z[i,1],PP[i,1])[0,1]**2 for i in range(13)]).round(3))
    for t in (0,1):
        m=K.glmm(kk[:,t].ravel(),np.c_[np.ones(78),Z[:,t].ravel()],np.repeat(range(13),6),n=nn[:,t].ravel());q=m["fitted"].reshape(13,6);o=PP[:,t]
        print("  beta",t,m["beta"][1].round(3),m["se"][1].round(3),"R2",(1-((o-q)**2).sum(1)/((o-o.mean(1,keepdims=True))**2).sum(1)).mean().round(3))
    # one set of constants for all participants
    f=lambda q:sum(K.nll(np.exp(q),kk[i],nn[i]) for i in range(13))
    from scipy import optimize
    r=min((optimize.minimize(f,np.log(x0),method="Nelder-Mead") for x0 in ((126,69,746),(60,30,400))),key=lambda r:r.fun);print("  group tau",np.exp(r.x).round(0),r.fun.round(1),K.zmeans(np.exp(r.x)).round(2))
E
export OMP_NUM_THREADS=1
(python full.py Al150424 Cc160310 Mk150295 > f1.txt 2>&1 & python full.py Mp110340 Cb140229 Sl160372 Mp150285 > f2.txt 2>&1 & python full.py Rt160359 Lb160367 Mb160304 > f3.txt 2>&1 & python b2.py > b2.txt 2>&1 & wait); tail -n 5 f?.txt; cat b2.txt; date -u; ls -la S_*|wc -l
```

```
==> f1.txt <==
156 sub-Al150424 (1499, 102, 531)
296 sub-Cc160310 (1499, 102, 531)
436 sub-Mk150295 (1476, 102, 531)

==> f2.txt <==
140 sub-Mp110340 (1499, 102, 531)
288 sub-Cb140229 (1501, 102, 531)
440 sub-Sl160372 (1500, 102, 531)
545 sub-Mp150285 (1498, 102, 531)

==> f3.txt <==
153 sub-Rt160359 (1500, 102, 531)
296 sub-Lb160367 (1495, 102, 531)
426 sub-Mb160304 (1497, 102, 531)
[[0.29 0.48 0.76 0.1  0.95 0.88]
 [0.13 0.49 0.81 0.67 0.63 0.64]]
z table1 mean [[-1.06  0.32  0.39 -1.18  1.65 -0.12]
 [-1.76 -0.04  1.63  0.45 -0.15 -0.12]]
nll README order 5797.057975409972 participants.tsv order 5882.497418190296
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/lerousseau-2022/meg_stats.py <<'E'
"""Evoked responses, unisensory removal, cluster permutation tests and temporal response functions.

Each function follows the claims file's shared methods, which cite the paper; the argument names carry
the readings (zero of the epoch, baseline, permutation scheme, TRF readings R1 to R8).
"""
import mne
import numpy as np
from numba import get_num_threads, njit, prange
from scipy import stats
from threadpoolctl import threadpool_limits

from mcd import CODE_SEQ, FIRST

SF, PRE, NT = 250, 50, 501              # epoch -200 to 1800 ms at 250 Hz
TIMES = (np.arange(NT) - PRE) * 4       # ms
TASKS = ("CJ", "TOJ", "A", "V")         # tens digit of the event code: 1, 2, 4, 5
TENS = {1: 0, 2: 1, 4: 2, 5: 3}
THR = 2.6                               # Methods, MEG spatio-temporal clusters
# Peak-to-peak limits (Methods, MEG data processing): 2e-11 T; 9e-9 read as T/m and as T/cm.
LIM_MAG, LIM_GRAD = 2e-11, {"T/m": 9e-9, "T/cm": 9e-7}


def annotate(meta):
    m = meta.copy()
    m["task"] = (m.code // 10).map(TENS)
    m["seq"] = (m.code % 10).map(CODE_SEQ)
    m["keep"] = (m.ptp_mag <= LIM_MAG) & (m.ptp_grad <= LIM_GRAD["T/m"])
    return m


def start(seq, zero):
    """First sample of the epoch. zero: 'event' is the first sound or flash, 'trigger' the event code."""
    return int(round(FIRST[seq] / 4)) if zero == "event" else 0


def cut(x, seq, zero="event", base=False):
    """Trials of one sequence (trial, sensor, 531) to float32 epochs (trial, sensor, 501)."""
    s = start(seq, zero)
    y = x[..., s:s + NT].astype(np.float32)
    if base:
        y -= y[..., :PRE + 1].mean(-1, keepdims=True)
    return y


def evoked(data, zero="event", base=False, blocks=None):
    """(participant, [CJ, TOJ, A, V], sequence, sensor, time), fT, over the kept trials."""
    E = np.zeros((len(data), 4, 6, 102, NT), np.float32)
    for i, (m, X) in enumerate(data):
        for t in range(4):
            for q in range(1, 7):
                j = np.flatnonzero((m.task == t) & (m.seq == q) & m.keep)
                E[i, t, q - 1] = cut(X[j], q, zero, base).mean(0)
    return E


def uni_beta(E):
    """beta_A, beta_V per participant, task and sensor: (participant, 2, sensor, 2), no intercept."""
    A, V = E[:, 2].astype(float), E[:, 3].astype(float)
    ip = lambda a, b: np.einsum("iqst,iqst->is", a, b)
    aa, av, vv = ip(A, A), ip(A, V), ip(V, V)
    det = aa * vv - av ** 2
    out = np.empty((len(E), 2, 102, 2))
    for t in (0, 1):
        y = E[:, t].astype(float)
        ya, yv = ip(y, A), ip(y, V)
        out[:, t, :, 0] = (vv * ya - av * yv) / det
        out[:, t, :, 1] = (aa * yv - av * ya) / det
    return out


def remove_uni(E):
    """Equations 8 and 9: (participant, [CJ, TOJ], sequence, sensor, time)."""
    b = uni_beta(E)
    return (E[:, :2] - b[:, :, None, :, 0, None] * E[:, None, 2] - b[:, :, None, :, 1, None] * E[:, None, 3]).astype(np.float32)


# ---- clusters ------------------------------------------------------------------------------------
def adjacency():
    """MNE's magnetometer neighbours, as padded neighbour lists (a standard choice)."""
    a, names = mne.channels.read_ch_adjacency("neuromag306mag")
    a = a.toarray() > 0
    np.fill_diagonal(a, False)
    nb = -np.ones((102, a.sum(1).max()), np.int64)
    for i in range(102):
        j = np.flatnonzero(a[i])
        nb[i, :len(j)] = j
    return nb, names


@njit(cache=False)
def _find(p, i):
    while p[i] != i:
        p[i] = p[p[i]]
        i = p[i]
    return i


@njit(cache=False)
def label(t, nb, thr):
    """Labels (0 for none) of clusters of t > thr and of t < -thr, over sensors and time."""
    S, T = t.shape
    sg = np.zeros(S * T, np.int8)
    p = np.arange(S * T)
    for s in range(S):
        for k in range(T):
            v = t[s, k]
            sg[s * T + k] = 1 if v > thr else (-1 if v < -thr else 0)
    for s in range(S):
        for k in range(T):
            i = s * T + k
            if sg[i] == 0:
                continue
            if k and sg[i - 1] == sg[i]:
                a, b = _find(p, i), _find(p, i - 1)
                if a != b:
                    p[a] = b
            for q in nb[s]:
                if q < 0 or q > s:
                    continue
                j = q * T + k
                if sg[j] == sg[i]:
                    a, b = _find(p, i), _find(p, j)
                    if a != b:
                        p[a] = b
    lab = np.zeros(S * T, np.int64)
    m = np.zeros(S * T, np.int64)
    n = 0
    for i in range(S * T):
        if sg[i]:
            r = _find(p, i)
            if m[r] == 0:
                n += 1
                m[r] = n
            lab[i] = m[r]
    return lab.reshape(S, T), n


@njit(cache=False, parallel=True)
def max_stat(ts, nb, thr):
    """Largest absolute cluster sum of each permuted map (permutation, sensor, time)."""
    out = np.zeros(len(ts))
    for i in prange(len(ts)):
        lab, n = label(ts[i], nb, thr)
        c = np.zeros(n + 1)
        for s in range(ts.shape[1]):
            for k in range(ts.shape[2]):
                c[lab[s, k]] += ts[i, s, k]
        for j in range(1, n + 1):
            out[i] = max(out[i], abs(c[j]))
    return out


def tmap(D):
    """One-sample t over the first axis."""
    return (D.mean(0) / (D.std(0, ddof=1) / np.sqrt(len(D)))).astype(np.float32)


def flip_null(D, nb, seed, n=10000, thr=THR, batch=200):
    """P1: sign flips of the paired differences. D: (observation, sensor, time)."""
    rng = np.random.default_rng(seed)
    N, sh = len(D), D.shape[1:]
    F = D.reshape(N, -1).astype(np.float32)
    ss = (F ** 2).sum(0)
    out = []
    for a in range(0, n, batch):
        s = rng.choice(np.array([-1, 1], np.float32), (min(batch, n - a), N))
        m = s @ F / N
        out.append(max_stat((m / np.sqrt((ss / N - m ** 2) / (N - 1))).reshape(-1, *sh), nb, thr))
    return np.concatenate(out)


def shuffle_null(data, nb, seed, n=10000, E=None, zero="event", base=False, thr=THR, batch=1250):
    """P2: task labels shuffled over the single trials of each participant and sequence, then averaged.
    With E, the unisensory part is fitted and removed from each shuffled average. Equations 8 and 9 are
    linear in the response and use the same A and V for both tasks, so they are applied to the
    difference of the two shuffled averages."""
    out = []
    for a in range(0, n, batch):
        B = min(batch, n - a)
        s1, s2 = np.zeros((B, 102 * NT), np.float32), np.zeros((B, 102 * NT), np.float32)
        for i, (m, X) in enumerate(data):
            rng = np.random.default_rng([seed, a, i])
            d = np.empty((6, B, 102 * NT), np.float32)
            for q in range(1, 7):
                c, o = (np.flatnonzero((m.task == t) & (m.seq == q) & m.keep) for t in (0, 1))
                n1, n2 = len(c), len(o)
                x = cut(X[np.r_[c, o]], q, zero, base).reshape(n1 + n2, -1)
                r = rng.random((B, n1 + n2)).argsort(1)
                w = np.where(r < n1, 1 / n1, -1 / n2).astype(np.float32)
                np.matmul(w, x, out=d[q - 1])
            if E is not None:
                R = d.reshape(6, B, 102, NT)
                A, V = E[i, 2], E[i, 3]
                aa, av, vv = ((p * q).sum((0, 2)) for p, q in ((A, A), (A, V), (V, V)))
                ya, yv = np.einsum("qbst,qst->bs", R, A, optimize=True), np.einsum("qbst,qst->bs", R, V, optimize=True)
                det = aa * vv - av ** 2
                bA, bV = (vv * ya - av * yv) / det, (aa * yv - av * ya) / det
                for q in range(6):
                    R[q] -= bA[..., None] * A[q] + bV[..., None] * V[q]
            for q in range(6):
                s1 += d[q]
                s2 += d[q] ** 2
        s1 /= 78
        t = s1 / np.sqrt((s2 / 78 - s1 ** 2) / 77)
        out.append(max_stat(t.reshape(B, 102, NT), nb, thr))
    return np.concatenate(out)


def clusters(t, nb, null, pos, thr=THR, pmax=0.05):
    """Clusters of a map (sensor, time) with their corrected p (two-tailed, over both signs)."""
    lab, n = label(t.astype(np.float32), nb, thr)
    out = []
    for c in range(1, n + 1):
        m = lab == c
        s = float(t[m].sum())
        p = (1 + (null >= abs(s) * (1 - 1e-6)).sum()) / (1 + len(null))
        if p < pmax:
            k = np.flatnonzero(m.any(0))
            w = m.sum(1)
            pk = np.unravel_index(np.argmax(np.abs(np.where(m, t, 0))), t.shape)
            L, R = m[pos[:, 0] < 0], m[pos[:, 0] > 0]
            lim = lambda q: (int(k2[0]), int(k2[-1])) if len(k2 := np.flatnonzero(q.any(0))) else None
            out.append(dict(sign=int(np.sign(s)), sum=s, p=p, mask=m, on=int(k[0]), off=int(k[-1]), peak=int(pk[1]),
                            nsens=int((w > 0).sum()), nleft=int((L.any(1)).sum()), nright=int((R.any(1)).sum()),
                            x=float((w * pos[:, 0]).sum() / w.sum()), y=float((w * pos[:, 1]).sum() / w.sum()),
                            left=lim(L), right=lim(R)))
    return sorted(out, key=lambda c: c["p"] * 1e6 - abs(c["sum"]))
E
cat > $TMPDIR/load.py <<'E'
import sys,os,pickle,time;sys.path.insert(0,"entries/lerousseau-2022")
import numpy as np,pandas as pd,mcd as K,meg_stats as G
S="Ab140232 Jl150443 Mm150194 Al150424 Mp110340 Rt160359 Cb140229 Cc160310 Lb160367 Mb160304 Mk150295 Sl160372 Mp150285".split()
T=os.environ["TMPDIR"];R=[pickle.load(open(f"{T}/S_sub-{s}.pkl","rb")) for s in S]
data=[(G.annotate(r["meta"]),r["X"]) for r in R]
pos=np.array([c["loc"][:3] for c in R[0]["info"]["chs"]]);names=R[0]["info"]["ch_names"]
E
cat > $TMPDIR/c1.py <<'E'
from load import *
nb,nn=G.adjacency();print(names[:3],nn[:3],[a[:7] for a in names]==list(nn) or [a[:7].replace("MEG","MEG ") for a in names]==list(nn))
for r,(m,X) in zip(R,data): print(r["log"][0]["sub"],len(m),"cut",sum(l["cut"] for l in r["log"]),"ecg",r["log"][0]["ecg"],"eog",r["log"][0]["eog"],"bads",sorted({b for l in r["log"] for b in l["bads"].split()}),"rej T/m",(~m.keep).sum(),"mag only",(m.ptp_mag>G.LIM_MAG).sum())
b,E0=pd.read_pickle(T+"/beh.pkl");b["sub"]=b.subjectName.str.capitalize()
for s,(m,_),r in zip(S,data,R):
    o=[]
    for bt,t in (("SEQUENCE_CJ",0),("SEQUENCE_TOJ",1)):
        runs=sorted(m[m.task==t].run.unique());bl=sorted(b[(b["sub"]==s)&(b.blocType==bt)].blockNumber.unique())
        for rr in runs:
            c=m[m.run==rr].code.values;best=[]
            for q in bl:
                d=b[(b["sub"]==s)&(b.blocType==bt)&(b.blockNumber==q)].stimTigger.values
                import difflib;sm=difflib.SequenceMatcher(None,c.tolist(),d.tolist(),autojunk=False);best.append((round(sm.ratio(),2),int(q),len(c),len(d)))
            o.append((int(rr),max(best)))
    print(s,o)
t0=time.time();E=G.evoked(data);print("evoked",time.time()-t0)
for nm,U in (("removed",G.remove_uni(E)),("raw",E[:,:2])):
    D=(U[:,0]-U[:,1]).reshape(78,102,501);t=G.tmap(D);t0=time.time();nul=G.flip_null(D,nb,1,2000);print(nm,"flip 2000",time.time()-t0,"max t",t.max(),t.min())
    for c in G.clusters(t,nb,nul,pos,pmax=.2): print({k:(round(v,3) if isinstance(v,float) else v) for k,v in c.items() if k!="mask"},"ms",G.TIMES[c["on"]],G.TIMES[c["off"]],"peak",G.TIMES[c["peak"]])
E
cd $TMPDIR; . env/v/bin/activate; date -u; timeout 300 python c1.py; date -u
```

```
Fri Jan  1 00:43:19 UTC 2027
Traceback (most recent call last):
  File "/tmp/claude-1001/c1.py", line 1, in <module>
    from load import *
  File "/tmp/claude-1001/load.py", line 4, in <module>
    T=os.environ["TMPDIR"];R=[pickle.load(open(f"{T}/S_sub-{s}.pkl","rb")) for s in S]
                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/claude-1001/S_sub-Mm150194.pkl'
Fri Jan  1 00:43:20 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; OMP_NUM_THREADS=1 python full.py Mm150194 && python c1.py; date -u
```

```
102 sub-Mm150194 (1467, 102, 531)
['MEG0111_v', 'MEG0121_v', 'MEG0131_v'] [np.str_('MEG0111'), np.str_('MEG0121'), np.str_('MEG0131')] True
sub-Ab140232 1497 cut 3 ecg [] eog [0, 2] bads ['MEG0311', 'MEG1031'] rej T/m 2 mag only 2
sub-Jl150443 1346 cut 2 ecg [] eog [0] bads ['MEG0541', 'MEG0621', 'MEG2343'] rej T/m 0 mag only 0
sub-Mm150194 1467 cut 3 ecg [14] eog [1] bads ['MEG0311', 'MEG0321', 'MEG2641'] rej T/m 3 mag only 3
sub-Al150424 1499 cut 0 ecg [0, 7] eog [0, 1] bads ['MEG1233', 'MEG2043', 'MEG2523', 'MEG2533'] rej T/m 0 mag only 0
sub-Mp110340 1499 cut 1 ecg [4, 37] eog [0, 5] bads [] rej T/m 0 mag only 0
sub-Rt160359 1500 cut 0 ecg [2, 0] eog [1, 0] bads ['MEG0311', 'MEG0331', 'MEG0621', 'MEG1311', 'MEG1511', 'MEG1512', 'MEG1513', 'MEG1523', 'MEG1821'] rej T/m 2 mag only 2
sub-Cb140229 1501 cut 0 ecg [23, 4] eog [0, 1] bads ['MEG0111', 'MEG0311', 'MEG0823', 'MEG1031'] rej T/m 0 mag only 0
sub-Cc160310 1499 cut 1 ecg [] eog [2, 0] bads ['MEG0311', 'MEG1233', 'MEG2523', 'MEG2641'] rej T/m 3 mag only 3
sub-Lb160367 1495 cut 0 ecg [] eog [0, 12] bads ['MEG0523', 'MEG0823', 'MEG1233', 'MEG2533', 'MEG2641'] rej T/m 0 mag only 0
sub-Mb160304 1497 cut 3 ecg [9, 40] eog [2, 20] bads ['MEG0823'] rej T/m 0 mag only 0
sub-Mk150295 1476 cut 0 ecg [0] eog [0, 6] bads ['MEG1233', 'MEG1921', 'MEG2523', 'MEG2533'] rej T/m 0 mag only 0
sub-Sl160372 1500 cut 0 ecg [19, 25] eog [0, 8] bads ['MEG0311', 'MEG0741', 'MEG1721'] rej T/m 1 mag only 1
sub-Mp150285 1498 cut 1 ecg [] eog [] bads ['MEG0311', 'MEG1233', 'MEG2043', 'MEG2413', 'MEG2523'] rej T/m 4 mag only 4
Ab140232 [(4, (0.99, 1, 151, 149)), (8, (1.0, 2, 150, 150)), (11, (1.0, 3, 150, 150)), (3, (0.9, 1, 149, 134)), (7, (1.0, 2, 150, 150)), (10, (1.0, 3, 150, 150))]
Jl150443 [(3, (1.0, 1, 150, 149)), (7, (1.0, 2, 150, 150)), (9, (1.0, 3, 150, 149)), (2, (0.98, 1, 150, 144)), (6, (0.99, 2, 147, 150))]
Mm150194 [(2, (1.0, 1, 150, 150)), (6, (0.36, 1, 119, 150)), (9, (1.0, 3, 150, 150)), (3, (1.0, 1, 150, 149)), (7, (1.0,
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
p="entries/lerousseau-2022/meg_io.py"
s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''            x = mne.filter.filter_data(x, SF, 1.0, 40.0).astype(np.float32)
''','''            slow = mne.filter.filter_data(x, SF, None, 40.0).astype(np.float32)
            x = mne.filter.filter_data(x, SF, 1.0, 40.0).astype(np.float32)
''')
R('''            fit.append(x[:, ::5].copy())
''','''            fit.append(x[:, ::5].copy())
            # variant without the 1 Hz high-pass: averages only; trials that could be rejected are
            # kept apart until the peak-to-peak range after ICA is known
            for c in np.unique(m.code):
                tot, cnt, hold = np.zeros((306, PRE + POST + 1), np.float32), 0, []
                for r, i in zip(np.flatnonzero(m.code.values == c), s[ok][m.code.values == c]):
                    e = slow[:, i - PRE:i + POST + 1]
                    if (np.ptp(x[:, i - PRE:i + PRE + 451], axis=1) * up[:, 0]).max() > 1000:
                        hold.append((int(m.trial.values[r]), e.copy()))
                    else:
                        tot += e
                        cnt += 1
                lows.append((run, int(c), tot, cnt, hold))
            del slow
''')
R("meta, eps, fit, log, flash = [], [], [], [], []","meta, eps, fit, log, flash, lows = [], [], [], [], [], []")
R('''        for l in log:
''','''        good = {(r, t) for r, t, a, b in zip(meta.run, meta.trial, meta.ptp_mag, meta.ptp_grad)
                if a <= 2e-11 and b <= 9e-9}
        low = {}
        for run, c, tot, cnt, hold in lows:
            a = low.setdefault(c, [0, 0])
            use = [e for t, e in hold if (run, t) in good]
            a[0] = a[0] + V @ (C @ (tot + sum(use))) * 1e15
            a[1] += cnt + len(use)
        low = {c: (a / n).astype(np.float32) for c, (a, n) in low.items()}
        for l in log:
''')
R("flash=flash, info=vinfo","flash=flash, low=low, info=vinfo")
open(p,"w").write(s)
E
cat >> entries/lerousseau-2022/meg_stats.py <<'E'


# ---- temporal response functions ------------------------------------------------------------------
LAMBDAS = 10.0 ** np.arange(-2, 7)


def mcd_250(taus, zero="event", n=NT - PRE):
    """Model signals at 250 Hz from the epoch's zero, with 1000 ms before it for the lags:
    (participant, sequence, [A, V, CORR, LAG], 250 + n)."""
    from mcd import units
    out = np.zeros((len(taus), 6, 4, 250 + n))
    for i, tau in enumerate(taus):
        u = units(tau)
        for q in range(6):
            s = start(q + 1, zero) * 4
            k = s + 4 * np.arange(-250, n)
            ok = (k >= 0) & (k < u.shape[2])
            out[i, q][:, ok] = u[q][:, k[ok]]
    return out


def trf(Y, M, units=(0, 1, 2, 3), lags=(0, 500), span=(0, 1000), scale="z", lam="nested", w=None):
    """Cross-validated scores of the model-based temporal response functions (equation 10).

    Y: evoked response of one block type (participant, sequence, sensor, time from the epoch's zero).
    M: mcd_250. Folds: one sequence of one participant left out, all the others used for the fit
    (Methods). Prediction of one unit: the other units set to zero (Results, third section,
    paragraph 5). Score: Pearson correlation in the left-out fold.
    lam: a number, 'nested' (chosen in each training set by leaving out one participant at a time, the
    mean correlation of the whole prediction over sensors being maximal), or 'grid' (all LAMBDAS).
    scale: 'z' divides each unit by its standard deviation over the data, None leaves it.
    Returns scores (fold, sensor, unit) and the penalty per fold; with 'grid' a leading axis of LAMBDAS."""
    P, Q = Y.shape[:2]
    a, b = span[0] // 4, span[1] // 4
    lg = np.arange(lags[0] // 4, lags[1] // 4 + 1)
    M = M[:, :, list(units)].copy()
    if scale == "z":
        M /= M[..., 250 + a:250 + b].std((0, 1, 3), keepdims=True)
    k = 250 + np.arange(a, b)[:, None] - lg[None]
    k_ok = k < M.shape[-1]
    X = np.where(k_ok, M[..., np.minimum(k, M.shape[-1] - 1)], 0.0)     # participant, seq, unit, time, lag
    U, L, T = len(units), len(lg), b - a
    X = X.transpose(0, 1, 3, 2, 4).reshape(P * Q, T, U * L)
    y = Y[..., a:b].transpose(0, 1, 3, 2).reshape(P * Q, T, -1).astype(float)
    X = X - X.mean((0, 1))               # offset: removed over the data, not penalised
    y = y - y.mean((0, 1))
    # ridge does not change under rotation: work in the eigenvectors of X'X that hold any variance
    XX = np.einsum("fti,ftj->ij", X, X, optimize=True)
    ev, W = np.linalg.eigh(XX)
    W = W[:, ev > ev[-1] * 1e-12]
    Z = X @ W
    G = np.einsum("fti,ftj->fij", Z, Z, optimize=True)
    H = np.einsum("fti,fts->fis", Z, y, optimize=True)
    part = np.repeat(np.arange(P), Q)
    yc = y - y.mean(1, keepdims=True)
    ys = np.sqrt((yc ** 2).sum(1))

    def solve(tr, lams):
        e, V = np.linalg.eigh(G[tr].sum(0))
        r = V.T @ H[tr].sum(0)
        return [V @ (r / (np.maximum(e, 0)[:, None] + l)) for l in lams]

    def score(f, B, D):
        p = D @ B
        p = p - p.mean(0)
        return (p * yc[f]).sum(0) / np.maximum(np.sqrt((p ** 2).sum(0)) * ys[f], 1e-30)

    lams = LAMBDAS if isinstance(lam, str) else [lam]
    out = np.empty((len(lams), P * Q, y.shape[2], U))
    pick = np.full(P * Q, np.nan)
    Zu = []
    for u in range(U):
        m = np.zeros(U * L)
        m[u * L:(u + 1) * L] = 1
        Zu.append((X * m) @ W)
    al = np.arange(P * Q)
    with threadpool_limits(1):
        for f in al:
            tr = al != f
            for j, B in enumerate(solve(tr, lams)):
                for u in range(U):
                    out[j, f, :, u] = score(f, B, Zu[u][f])
            if lam == "nested":
                s = np.zeros(len(lams))
                for q in range(P):
                    te = al[tr & (part == q)]
                    for j, B in enumerate(solve(tr & (part != q), lams)):
                        s[j] += sum(score(g, B, Z[g]).mean() for g in te)
                pick[f] = s.argmax()
    if lam == "nested":
        return out[pick.astype(int), al], LAMBDAS[pick.astype(int)]
    return (out, LAMBDAS) if lam == "grid" else (out[0], np.full(P * Q, lam))


def score_test(R, nb, pos, seed, over="folds", n=10000):
    """Scores (fold, sensor) against 0: two-tailed t, clusters of neighbouring sensors at |t| > 2.6, sign
    flips of whole folds. over: 'folds' or 'participants' (means of each participant's folds, R6)."""
    D = R if over == "folds" else R.reshape(13, -1, R.shape[1]).mean(1)
    D = D[:, :, None]
    t = tmap(D)
    null = flip_null(D, nb, seed, n)
    return t[:, 0], clusters(t, nb, null, pos, pmax=1.01)


def describe(R, t, cl):
    """Positive cluster with the smallest p, and the mean score in it, over all sensors, and at the best sensor."""
    m = R.mean(0)
    c = next((c for c in cl if c["sign"] > 0), None)
    d = dict(all=m.mean(), best=m.max())
    if c is not None:
        k = c["mask"][:, 0]
        d.update(p=c["p"], n=int(k.sum()), left=c["nleft"], right=c["nright"], x=c["x"] * 100, y=c["y"] * 100, cluster=m[k].mean(),
                 sig=m[np.any([q["mask"][:, 0] for q in cl if q["sign"] > 0 and q["p"] < 0.05], axis=0)].mean() if c["p"] < 0.05 else np.nan)
    return d
E
cat > d1.py <<'E'
from load import *
from multiprocessing import Pool
E=G.evoked(data);np.save(T+"/E.npy",E)
nb,_=G.adjacency();M=G.mcd_250(K.TABLE1);print(M.shape)
pd.set_option("display.width",220)
def job(a):
    t,kw=a;t0=time.time()
    us={2:(0,),3:(1,)}.get(t,(0,1,2,3));o,l=G.trf(E[:,t,:,:,50:],M,units=us,**kw);return t,us,o,l,time.time()-t0
with Pool(2) as p: res=p.map(job,[(t,{}) for t in range(4)],chunksize=1)
for t,us,o,l,dt in res:
    print(G.TASKS[t],round(dt,1),"lam",dict(zip(*np.unique(l,return_counts=True))))
    for j,u in enumerate(us):
        for ov in ("folds","participants"):
            tt,c=G.score_test(o[:,:,j],nb,pos,1,ov,2000);print("  ",["A","V","CORR","LAG"][u],ov,{k:round(float(v),3) for k,v in G.describe(o[:,:,j],tt,c).items()},"t",tt.max().round(1))
E
export OMP_NUM_THREADS=1
(sleep 20; python d1.py > d1.txt 2>&1) &
(python full.py Ab140232 Jl150443 Mm150194 Al150424 Mp110340 Rt160359 > f1.txt 2>&1 & python full.py Cb140229 Cc160310 Lb160367 Mb160304 Mk150295 Sl160372 Mp150285 > f2.txt 2>&1 & wait)
wait; cat f1.txt f2.txt; cat d1.txt; date -u
```

```
177 sub-Ab140232 (1497, 102, 531)
313 sub-Jl150443 (1346, 102, 531)
441 sub-Mm150194 (1467, 102, 531)
576 sub-Al150424 (1499, 102, 531)
695 sub-Mp110340 (1499, 102, 531)
821 sub-Rt160359 (1500, 102, 531)
180 sub-Cb140229 (1501, 102, 531)
311 sub-Cc160310 (1499, 102, 531)
441 sub-Lb160367 (1495, 102, 531)
557 sub-Mb160304 (1497, 102, 531)
687 sub-Mk150295 (1476, 102, 531)
822 sub-Sl160372 (1500, 102, 531)
938 sub-Mp150285 (1498, 102, 531)
(13, 6, 4, 701)
CJ 103.4 lam {np.float64(0.01): np.int64(78)}
   A folds {'all': 0.185, 'best': 0.447, 'p': 0.0, 'n': 100.0, 'left': 48.0, 'right': 51.0, 'x': -0.034, 'y': -0.046, 'cluster': 0.188, 'sig': 0.188} t 18.7
   A participants {'all': 0.185, 'best': 0.447, 'p': 0.0, 'n': 90.0, 'left': 44.0, 'right': 46.0, 'x': 0.021, 'y': 0.457, 'cluster': 0.201, 'sig': 0.201} t 12.3
   V folds {'all': 0.286, 'best': 0.567, 'p': 0.0, 'n': 100.0, 'left': 47.0, 'right': 51.0, 'x': -0.074, 'y': -0.204, 'cluster': 0.29, 'sig': 0.29} t 26.8
   V participants {'all': 0.286, 'best': 0.567, 'p': 0.0, 'n': 88.0, 'left': 40.0, 'right': 47.0, 'x': 0.38, 'y': -0.619, 'cluster': 0.309, 'sig': 0.309} t 12.0
   CORR folds {'all': -0.012, 'best': 0.1, 'p': 0.0, 'n': 10.0, 'left': 0.0, 'right': 10.0, 'x': 4.032, 'y': 8.392, 'cluster': 0.071, 'sig': 0.071} t 10.0
[... 20 more lines not kept]
```

**Agent**

Now checking whether the paper's sustained effect appears without the 1 Hz high-pass, and how the TRF scores depend on the ridge penalty. Both run together.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; sed -i 's/^LAMBDAS = .*/LAMBDAS = 10.0 ** np.arange(-6, 5, 2)/' entries/lerousseau-2022/meg_stats.py
cat > c2.py <<'E'
from load import *
nb,_=G.adjacency();inv={v:k for k,v in K.CODE_SEQ.items()}
def low(zero,base):
    L=np.zeros((13,4,6,102,501),np.float32)
    for i,r in enumerate(R):
        for c,a in r["low"].items():
            t=G.TENS[c//10];q=K.CODE_SEQ[c%10];L[i,t,q-1]=G.cut(a[None],q,zero,base)[0]
    return L
def show(nm,U):
    D=(U[:,0]-U[:,1]).reshape(78,102,501);t=G.tmap(D);nul=G.flip_null(D,nb,1,1000)
    print("##",nm,"t",t.max().round(1),t.min().round(1))
    for c in G.clusters(t,nb,nul,pos,pmax=.05): print("  ","+" if c["sign"]>0 else "-","p",round(c["p"],4),"n",c["nsens"],"L/R",c["nleft"],c["nright"],"ms",G.TIMES[c["on"]],G.TIMES[c["off"]],"pk",G.TIMES[c["peak"]],"xy",round(c["x"]*100,1),round(c["y"]*100,1),"left",c["left"] and [int(G.TIMES[k]) for k in c["left"]],"right",c["right"] and [int(G.TIMES[k]) for k in c["right"]])
for z in ("event","trigger"):
    for b in (False,True):
        E=G.evoked(data,z,b);show(f"1-40 {z} base={b} removed",G.remove_uni(E))
        if z=="event":show(f"1-40 {z} base={b} raw",E[:,:2])
        L=low(z,b);show(f"lowpass {z} base={b} removed",G.remove_uni(L));show(f"lowpass {z} base={b} raw",L[:,:2])
E
cat > d2.py <<'E'
from load import *
from multiprocessing import Pool
E=np.load(T+"/E.npy");M=G.mcd_250(K.TABLE1);nb,_=G.adjacency()
def job(t):
    us={2:(0,),3:(1,)}.get(t,(0,1,2,3));t0=time.time();o,l=G.trf(E[:,t,:,:,50:],M,units=us,lam="grid");return t,us,o,l,time.time()-t0
with Pool(2) as p: res=p.map(job,range(4),chunksize=1)
for t,us,o,l,dt in res:
    print(G.TASKS[t],round(dt,1))
    for j,u in enumerate(us):
        for a in range(len(l)):
            tt,c=G.score_test(o[a,:,:,j],nb,pos,1,"folds",500);d=G.describe(o[a,:,:,j],tt,c);print("  ",["A","V","CORR","LAG"][u],l[a],{k:round(float(v),3) for k,v in d.items()})
E
(NUMBA_NUM_THREADS=2 OMP_NUM_THREADS=2 python c2.py > c2.txt 2>&1 & NUMBA_NUM_THREADS=2 OMP_NUM_THREADS=1 python d2.py > d2.txt 2>&1 & wait); cat c2.txt d2.txt; date -u
```

```
## 1-40 event base=False removed t 6.3 -6.2
   + p 0.004 n 20 L/R 0 20 ms 536 748 pk 580 xy 10.0 4.9 left None right [536, 748]
   - p 0.005 n 30 L/R 23 7 ms 1256 1344 pk 1288 xy -5.4 6.6 left [1256, 1336] right [1280, 1344]
   - p 0.005 n 14 L/R 0 14 ms 1060 1208 pk 1172 xy 9.7 6.0 left None right [1060, 1208]
   - p 0.005 n 16 L/R 3 13 ms 712 832 pk 744 xy 4.9 -1.7 left [712, 720] right [712, 832]
   + p 0.025 n 21 L/R 1 19 ms 1252 1316 pk 1276 xy 4.6 -7.4 left [1292, 1300] right [1252, 1316]
   + p 0.048 n 17 L/R 2 13 ms 1148 1220 pk 1168 xy 3.3 -6.0 left [1188, 1196] right [1148, 1220]
## 1-40 event base=False raw t 6.5 -6.2
   - p 0.005 n 31 L/R 25 6 ms 1256 1340 pk 1292 xy -5.3 6.1 left [1256, 1336] right [1280, 1340]
   - p 0.007 n 13 L/R 0 13 ms 1056 1208 pk 1172 xy 9.8 5.8 left None right [1056, 1208]
   - p 0.008 n 16 L/R 3 13 ms 712 832 pk 744 xy 4.9 -1.8 left [712, 720] right [712, 832]
   + p 0.012 n 14 L/R 0 14 ms 608 748 pk 732 xy 10.1 4.8 left None right [608, 748]
   + p 0.033 n 21 L/R 1 19 ms 1248 1312 pk 1276 xy 4.6 -7.3 left [1292, 1300] right [1248, 1312]
   + p 0.035 n 16 L/R 16 0 ms 736 804 pk 788 xy -8.1 -1.6 left [736, 804] right None
   + p 0.05 n 16 L/R 0 16 ms 544 600 pk 580 xy 10.0 4.6 left None right [544, 600]
   + p 0.05 n 15 L/R 2 13 ms 1148 1220 pk 1168 xy 3.3 -5.8 left [1188, 1196] right [1148, 1220]
## lowpass event base=False removed t 5.4 -5.8
   - p 0.001 n 50 L/R 14 36 ms 1032 1788 pk 1476 xy 1.8 9.4 left [1176, 1788] right [1032, 1788]
   + p 0.041 n 12 L/R 12 0 ms 376 568 pk 528 xy -8.8 -5.2 left [376, 568] right None
## lowpass event base=False raw t 5.5 -5.9
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; cat > savelow.py <<'E'
from load import *
for b in (False,True):
    L=np.zeros((13,4,6,102,501),np.float32)
    for i,r in enumerate(R):
        for c,a in r["low"].items(): L[i,G.TENS[c//10],K.CODE_SEQ[c%10]-1]=G.cut(a[None],K.CODE_SEQ[c%10],"event",b)[0]
    np.save(T+f"/L{int(b)}.npy",L)
E
python savelow.py
python - <<'E'
p="entries/lerousseau-2022/meg_io.py"
s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
a=s.index("            # variant without the 1 Hz high-pass: averages");b=s.index("            del slow")
s=s[:a]+'''            # variant without the 1 Hz high-pass: single trials in 16 ms means, from the first sound or flash
            sl = []
            for c, i in zip(m.code.values, s[ok]):
                j = i - PRE + int(round(FIRST[CODE_SEQ[c % 10]] / DEC))
                sl.append(((slow[:, j:j + 500] * up).reshape(306, 125, 4).mean(-1)).astype(np.float16))
            lows.append(np.stack(sl))
'''+s[b:]
a=s.index("        good = {(r, t)");b=s.index("        for l in log:\n")
s=s[:a]+'''        low = np.concatenate([np.stack([((V @ (C @ (t.astype(np.float32) / up))) * 1e15).astype(np.float16)
                                        for t in b]) for b in lows])
'''+s[b:]
R("import requests\n","import requests\n")
R("mne.set_log_level","from mcd import CODE_SEQ, FIRST\n\nmne.set_log_level")
R('''Returns (meta, trials): meta has one row per trial with the
    peak-to-peak range of its epoch, trials is float16 (trial, 102 virtual magnetometers, time), in fT.''','''Returns a dict: meta has one row per trial with the
    peak-to-peak range of its epoch; X is float16 (trial, 102 virtual magnetometers, time), in fT; low is
    the same without the 1 Hz high-pass, in 125 bins of 16 ms from -200 ms about the first event.''')
open(p,"w").write(s)
E
cat > d3.py <<'E'
from load import *
from multiprocessing import Pool
M=G.mcd_250(K.TABLE1);nb,_=G.adjacency();D={"L0":np.load(T+"/L0.npy"),"L1":np.load(T+"/L1.npy"),"U":None}
E=np.load(T+"/E.npy");Ub=E.copy();Ub[:,:2]=G.remove_uni(E);D["U"]=Ub
def job(a):
    n,t=a;us={2:(0,),3:(1,)}.get(t,(0,1,2,3));o,l=G.trf(D[n][:,t,:,:,50:],M,units=us,lam="grid");return n,t,us,o,l
with Pool(2) as p: res=p.map(job,[(n,t) for n in D for t in range(4) if not(n=="U" and t>1)],chunksize=1)
for n,t,us,o,l in res:
    for j,u in enumerate(us):
        for a in (0,2,3,4,5):
            tt,c=G.score_test(o[a,:,:,j],nb,pos,1,"folds",300);d=G.describe(o[a,:,:,j],tt,c);print(n,G.TASKS[t],["A","V","CORR","LAG"][u],l[a],{k:round(float(v),2) for k,v in d.items()})
E
rm S_*.pkl.bak 2>/dev/null; mkdir -p old; mv S_*.pkl old/; sed 's#{T}/S_sub#{T}/old/S_sub#' load.py > loado.py; sed -i 's/from load/from loado/' d3.py
export OMP_NUM_THREADS=1
(python full.py Ab140232 Jl150443 Mm150194 Al150424 Mp110340 Rt160359 > f1.txt 2>&1 & python full.py Cb140229 Cc160310 Lb160367 Mb160304 Mk150295 Sl160372 Mp150285 > f2.txt 2>&1 & NUMBA_NUM_THREADS=1 python d3.py > d3.txt 2>&1 & wait); tail -n 2 f1.txt f2.txt; cat d3.txt; date -u
```

```
==> f1.txt <==
656 sub-Mp110340 (1499, 102, 531)
785 sub-Rt160359 (1500, 102, 531)

==> f2.txt <==
792 sub-Sl160372 (1500, 102, 531)
916 sub-Mp150285 (1498, 102, 531)
L0 CJ A 1e-06 {'all': 0.21, 'best': 0.58, 'p': 0.0, 'n': 94.0, 'left': 46.0, 'right': 47.0, 'x': -0.06, 'y': -0.76, 'cluster': 0.22, 'sig': 0.22}
L0 CJ A 0.01 {'all': 0.21, 'best': 0.58, 'p': 0.0, 'n': 94.0, 'left': 46.0, 'right': 47.0, 'x': -0.06, 'y': -0.76, 'cluster': 0.22, 'sig': 0.22}
L0 CJ A 1.0 {'all': 0.22, 'best': 0.58, 'p': 0.0, 'n': 94.0, 'left': 46.0, 'right': 47.0, 'x': -0.13, 'y': -0.87, 'cluster': 0.23, 'sig': 0.23}
L0 CJ A 100.0 {'all': 0.22, 'best': 0.57, 'p': 0.0, 'n': 93.0, 'left': 46.0, 'right': 46.0, 'x': -0.15, 'y': -0.79, 'cluster': 0.23, 'sig': 0.23}
L0 CJ A 10000.0 {'all': 0.21, 'best': 0.58, 'p': 0.0, 'n': 89.0, 'left': 44.0, 'right': 44.0, 'x': 0.06, 'y': -0.8, 'cluster': 0.23, 'sig': 0.23}
L0 CJ V 1e-06 {'all': 0.3, 'best': 0.65, 'p': 0.0, 'n': 98.0, 'left': 45.0, 'right': 51.0, 'x': 0.15, 'y': -0.03, 'cluster': 0.31, 'sig': 0.31}
L0 CJ V 0.01 {'all': 0.29, 'best': 0.64, 'p': 0.0, 'n': 98.0, 'left': 45.0, 'right': 51.0, 'x': 0.15, 'y': -0.03, 'cluster': 0.3, 'sig': 0.3}
L0 CJ V 1.0 {'all': 0.24, 'best': 0.6, 'p': 0.0, 'n': 95.0, 'left': 44.0, 'right': 49.0, 'x': 0.08, 'y': -0.26, 'cluster': 0.26, 'sig': 0.26}
L0 CJ V 100.0 {'all': 0.17, 'best': 0.57, 'p': 0.0, 'n': 89.0, 'left': 40.0, 'right': 48.0, 'x': 0.37, 'y': -0.58, 'cluster': 0.19, 'sig': 0.19}
L0 CJ V 10000.0 {'all': 0.17, 'best': 0.55, 'p': 0.0, 'n': 75.0, 'left': 38.0, 'right': 37.0, 'x': -0.06, 'y': -1.48, 'cluster': 0.21, 'sig': 0.21}
L0 CJ CORR 1e-06 {'all': -0.04, 'best': 0.1, 'p': 0.0, 'n': 8.0, 'left': 0.0, 'right': 8.0, 'x': 4.38, 'y': 9.01, 'cluster': 0.07, 'sig': 0.07}
L0 CJ CORR 0.01 {'all': -0.04, 'best': 0.1, 'p': 0.0, 'n': 8.0, 'left': 0.0, 'right': 8.0, 'x': 3.96, 'y': 8.39, 'cluster': 0.08, 'sig': 0.08}
L0 CJ CORR 1.0 {'all': -0.04, 'best': 0.09, 'p': 0.0, 'n': 8.0, 'left': 0.0, 'right': 8.0, 'x': 3.
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
p="entries/lerousseau-2022/meg_stats.py"
s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('def trf(Y, M, units=(0, 1, 2, 3), lags=(0, 500), span=(0, 1000), scale="z", lam="nested", w=None):','def trf(Y, M, units=(0, 1, 2, 3), lags=(0, 500), span=(0, 1000), scale="z", lam="nested", target=None):')
R("Y: evoked response of one block type (participant, sequence, sensor, time from the epoch's zero).","Y: evoked response of one block type (participant, sequence, sensor, time from -200 ms).\n    target: what is predicted in the left-out fold, when it is not Y (single_target, for single trials).")
R("    y = Y[..., a:b].transpose","    y = Y[..., PRE + a:PRE + b].transpose")
R('''    yc = y - y.mean(1, keepdims=True)
    ys = np.sqrt((yc ** 2).sum(1))
''','''    yc = y - y.mean(1, keepdims=True)
    yc /= np.sqrt((yc ** 2).sum(1, keepdims=True))
    if target is not None:
        yc = target.transpose(0, 1, 3, 2).reshape(P * Q, T, -1)
''')
R("return (p * yc[f]).sum(0) / np.maximum(np.sqrt((p ** 2).sum(0)) * ys[f], 1e-30)","return (p * yc[f]).sum(0) / np.maximum(np.sqrt((p ** 2).sum(0)), 1e-30)")
R('''                    for j, B in enumerate(solve(tr & (part != q), lams)):
                        s[j] += sum(score(g, B, Z[g]).mean() for g in te)
''','''                    B = np.concatenate(solve(tr & (part != q), lams), 1)
                    p = Z[te] @ B
                    p -= p.mean(1, keepdims=True)
                    p = p.reshape(len(te), T, len(lams), -1)
                    c = np.einsum("gtls,gts->gls", p, yc[te]) / np.maximum(np.sqrt((p ** 2).sum(1)), 1e-30)
                    s += c.mean(2).sum(0)
''')
s+='''

def single_target(data, t, zero="event", span=(0, 1000)):
    """R4: mean over the single trials of each fold of the trial scaled to unit norm, so that a product with
    a prediction gives the mean of the single-trial correlations."""
    a, b = PRE + span[0] // 4, PRE + span[1] // 4
    out = np.zeros((len(data), 6, 102, b - a))
    for i, (m, X) in enumerate(data):
        for q in range(6):
            x = cut(X[np.flatnonzero((m.task == t) & (m.seq == q + 1) & m.keep)], q + 1, zero)[..., a:b].astype(float)
            x -= x.mean(-1, keepdims=True)
            out[i, q] = (x / np.sqrt((x ** 2).sum(-1, keepdims=True))).mean(0)
    return out


# ---- cluster activity, trial by trial ------------------------------------------------------------
def pick_cluster(cl, side, lo, hi):
    """Largest cluster of the paper's polarity on one side (positive left, negative right) that overlaps lo to hi
    ms; on and off are in samples of the map."""
    sg = 1 if side == "left" else -1
    c = [q for q in cl if q["sign"] == sg and (q["x"] < 0) == (side == "left") and q["ms"][1] >= lo and q["ms"][0] <= hi]
    return max(c, key=lambda q: abs(q["sum"])) if c else None


def activity(x, cs, measure="rms_time"):
    """Activity of epochs (..., sensor, time) in clusters cs (one per side), averaged over the sides.
    rms_time: RMS over the cluster's sensors at each time, then the mean over its times;
    rms_all: RMS over all its samples; signed: mean over its samples, sign flipped on the right."""
    out = []
    for c in cs:
        m = c["mask"]
        if measure == "rms_time":
            s, k = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0))
            out.append(np.sqrt((x[..., s, k[0]:k[-1] + 1] ** 2).mean(-2)).mean(-1))
        else:
            v = x[..., m]
            out.append(np.sqrt((v ** 2).mean(-1)) if measure == "rms_all" else v.mean(-1) * c["sign"])
    return np.mean(out, 0)


def clean_trials(data, E, i, zero="event", base=False, remove=True):
    """Single AV trials of participant i as epochs, with the unisensory part of their task and sequence
    (fitted on the averages) subtracted, and the rows of meta they belong to."""
    m, X = data[i]
    j = np.flatnonzero((m.task < 2) & m.keep)
    b = uni_beta(E[i:i + 1])[0]
    x = np.empty((len(j), 102, NT), np.float32)
    for q in range(1, 7):
        for t in (0, 1):
            k = np.flatnonzero((m.seq.values[j] == q) & (m.task.values[j] == t))
            x[k] = cut(X[j[k]], q, zero, base)
            if remove:
                x[k] -= (b[t, :, 0, None] * E[i, 2, q - 1] + b[t, :, 1, None] * E[i, 3, q - 1]).astype(np.float32)
    return x, j


def f_clusters(C, nb, seed, n=10000, thr=THR ** 2):
    """2 by 2 repeated-measures ANOVA effect with one degree of freedom. C: contrast per participant
    (participant, sensor, time). F is the square of its one-sample t; clusters of F > thr, sign flips."""
    F = tmap(C) ** 2
    rng = np.random.default_rng(seed)
    N = len(C)
    f = C.reshape(N, -1).astype(np.float32)
    ss = (f ** 2).mean(0)
    null = []
    for a in range(0, n, 200):
        m = rng.choice(np.array([-1, 1], np.float32), (min(200, n - a), N)) @ f / N
        null.append(max_stat((m ** 2 / ((ss - m ** 2) / (N - 1))).reshape(-1, *C.shape[1:]), nb, thr))
    null = np.concatenate(null)
    lab, k = label(F, nb, thr)
    o = []
    for c in range(1, k + 1):
        q = lab == c
        w = np.flatnonzero(q.any(0))
        o.append((float((1 + (null >= F[q].sum() * (1 - 1e-6)).sum()) / (1 + n)), int(w[0]), int(w[-1]), int(q.any(1).sum())))
    return sorted(o), float(F.max())


def link_trials(meta, beh):
    """Rows of the behavior table for the AV trials of one participant. Blocks are paired in order of
    recording, then aligned on the sequence of stimulus codes (stretches of at least 5 equal codes);
    a block whose codes do not align (ratio below 0.9) is left out. Returns an index array (-1 for none)
    and a list of (run, behavior block, trials, matched, ratio)."""
    import difflib
    out, log = -np.ones(len(meta), int), []
    for t, name in ((0, "SEQUENCE_CJ"), (1, "SEQUENCE_TOJ")):
        bl = {int(k): d for k, d in beh[beh.blocType == name].groupby("blockNumber")}
        for run in sorted(meta.run[meta.task == t].unique()):
            j = np.flatnonzero(meta.run == run)
            c = meta.code.values[j].tolist()
            best = max(((difflib.SequenceMatcher(None, c, d.stimTigger.tolist(), autojunk=False), k) for k, d in bl.items()),
                       key=lambda q: q[0].ratio())
            r = best[0].ratio()
            n = 0
            if r >= 0.9:
                ix = bl[best[1]].index.values
                for a, b, z in best[0].get_matching_blocks():
                    if z >= 5:
                        out[j[a:a + z]] = ix[b:b + z]
                        n += z
            log.append((int(run), name[9:], best[1] if r >= 0.9 else None, len(j), n, round(r, 2)))
    return out, log


def sensitivity(x, sub, task, seq, seed, Ns=range(4, 14), Nt=range(30, 151, 15), reps=100):
    """Supplementary Figure 9. x: cleaned single trials at the samples of the cluster (trial, sample), signed so
    that CJ > TOJ is positive. Draws participants and Nt / 2 trials per sequence and task (all, where there
    are fewer) and returns the t averaged over samples and repetitions, (len(Ns), len(Nt))."""
    rng = np.random.default_rng(seed)
    ix = [[[np.flatnonzero((sub == i) & (task == t) & (seq == q)) for q in range(1, 7)] for t in (0, 1)] for i in range(13)]
    out = np.zeros((len(Ns), len(Nt)))
    for b, nt in enumerate(Nt):
        for _ in range(reps):
            D = np.empty((13, 6, x.shape[1]), np.float32)
            for i in range(13):
                for q in range(6):
                    c, o = (ix[i][t][q] for t in (0, 1))
                    h = [round(nt / 2 + 0.01), nt // 2]
                    D[i, q] = x[rng.permutation(c)[:h[0]]].mean(0) - x[rng.permutation(o)[:h[1]]].mean(0)
            for a, ns in enumerate(Ns):
                out[a, b] += tmap(D[rng.permutation(13)[:ns]].reshape(-1, x.shape[1])).mean() / reps
    return out
'''
R('''    return sorted(out, key=lambda c: c["p"] * 1e6 - abs(c["sum"]))''','''            out[-1]["ms"] = (int(k[0] * step + t0), int(k[-1] * step + t0))
            out[-1]["pk"] = int(pk[1] * step + t0)
    return sorted(out, key=lambda c: c["p"] * 1e6 - abs(c["sum"]))''')
R("def clusters(t, nb, null, pos, thr=THR, pmax=0.05):","def clusters(t, nb, null, pos, thr=THR, pmax=0.05, step=4, t0=-200):")
open(p,"w").write(s)
E
cat > e1.py <<'E'
from load import *
nb,_=G.adjacency();t0=time.time();E=G.evoked(data);np.save(T+"/E.npy",E);print("ev",time.time()-t0)
t0=time.time();n=G.shuffle_null(data,nb,1,1250,E=E);print("P2 1250 perms",time.time()-t0,np.quantile(n,[.5,.95,.99]))
import resource;print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
D=(lambda U:(U[:,0]-U[:,1]).reshape(78,102,501))(G.remove_uni(E));m=G.flip_null(D,nb,1,1250);print("P1",np.quantile(m,[.5,.95,.99]))
M=G.mcd_250(K.TABLE1);t0=time.time();o,l=G.trf(E[:,0],M);print("trf nested CJ",time.time()-t0,np.unique(l,return_counts=True),o.mean((0,1)))
# paper's own source data, fig 3B
import meg_io as IO
F=IO.list_files();d=IO.read_table(F["sourcedata/fig3b.csv"],",")
for b,q in d.groupby("bloc"):
    X=np.c_[np.ones(78),q.MCD_corr];a=K.lmm(q.MEG_activity,X,q.suj);c=K.ols(q.MEG_activity,X);print(b,"LMM",a["beta"][1].round(2),a["se"][1].round(2),a["p"][1].round(3),"OLS",c["beta"][1].round(2),c["se"][1].round(2),c["p"][1].round(3))
print("source MCD by stim",d.groupby("stim").MCD_corr.first().round(2).tolist());z=np.mean([K.zmeans(t)[0] for t in K.TABLE1],0);print("mine (seq 4,2,5,1,6,3)",z[[3,1,4,0,5,2]].round(2),"(4,6,5,1,2,3)",z[[3,5,4,0,1,2]].round(2))
f4=IO.read_table(F["sourcedata/fig4.csv"],",")
E
timeout 600 python e1.py; curl -s -o /dev/null -w "freesurfer pypi %{http_code}\n" https://pypi.org/pypi/freesurfer/json;curl -s https://pypi.org/pypi/fastsurfer/json | head -c 300; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
d="entries/lerousseau-2022/"
p=d+"meg_stats.py";s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
a=s.index("def shuffle_null(");b=s.index("def clusters(")
s=s[:a]+'''def shuffle_null(data, nb, seed, E, n=10000, zero="event", base=False, thr=THR, batch=1250):
    """P2: task labels shuffled over the single trials of each participant and sequence, then averaged.
    Returns the null of the averages as they are, and with the unisensory part fitted and removed from
    each shuffled average. Equations 8 and 9 are linear in the response and use the same A and V for
    both tasks, so they are applied to the difference of the two shuffled averages."""
    raw, rem = [], []
    for a in range(0, n, batch):
        B = min(batch, n - a)
        S = np.zeros((2, 2, B, 102 * NT), np.float32)
        for i, (m, X) in enumerate(data):
            rng = np.random.default_rng([seed, a, i])
            d = np.empty((6, B, 102 * NT), np.float32)
            for q in range(1, 7):
                c, o = (np.flatnonzero((m.task == t) & (m.seq == q) & m.keep) for t in (0, 1))
                n1, n2 = len(c), len(o)
                x = cut(X[np.r_[c, o]], q, zero, base).reshape(n1 + n2, -1)
                r = rng.random((B, n1 + n2)).argsort(1)
                w = np.where(r < n1, 1 / n1, -1 / n2).astype(np.float32)
                np.matmul(w, x, out=d[q - 1])
                _add(S[0], d[q - 1])
            R = d.reshape(6, B, 102, NT)
            A, V = E[i, 2], E[i, 3]
            aa, av, vv = ((p * q).sum((0, 2)) for p, q in ((A, A), (A, V), (V, V)))
            ya = sum(np.einsum("bst,st->bs", R[q], A[q]) for q in range(6))
            yv = sum(np.einsum("bst,st->bs", R[q], V[q]) for q in range(6))
            det = aa * vv - av ** 2
            bA, bV = (vv * ya - av * yv) / det, (aa * yv - av * ya) / det
            for q in range(6):
                _sub(R[q], bA, A[q], bV, V[q])
                _add(S[1], d[q])
        for o, (s1, s2) in zip((raw, rem), S):
            o.append(max_stat(_t78(s1, s2).reshape(B, 102, NT), nb, thr))
    return np.concatenate(raw), np.concatenate(rem)


@njit(cache=False, parallel=True)
def _add(S, d):
    for b in prange(d.shape[0]):
        for k in range(d.shape[1]):
            S[0, b, k] += d[b, k]
            S[1, b, k] += d[b, k] * d[b, k]


@njit(cache=False, parallel=True)
def _sub(R, bA, A, bV, V):
    for b in prange(R.shape[0]):
        for s in range(R.shape[1]):
            for k in range(R.shape[2]):
                R[b, s, k] -= bA[b, s] * A[s, k] + bV[b, s] * V[s, k]


@njit(cache=False, parallel=True)
def _t78(s1, s2):
    t = np.empty_like(s1)
    for b in prange(len(s1)):
        for k in range(s1.shape[1]):
            m = s1[b, k] / 78
            t[b, k] = m / np.sqrt((s2[b, k] / 78 - m * m) / 77)
    return t


'''+s[b:]
# low variant
R('''def clean_trials(data, E, i, zero="event", base=False, remove=True):''','''def low_evoked(data, lows, base=False):
    """Variant without the 1 Hz high-pass, in bins of 16 ms: as `evoked`, with 125 bins."""
    E = np.zeros((len(data), 4, 6, 102, 125), np.float32)
    for i, (m, _) in enumerate(data):
        for t in range(4):
            for q in range(1, 7):
                E[i, t, q - 1] = lows[i][np.flatnonzero((m.task == t) & (m.seq == q) & m.keep)].astype(np.float32).mean(0)
    return E - E[..., :12].mean(-1, keepdims=True) if base else E


def clean_trials(data, E, i, zero="event", base=False, remove=True, low=None):''')
R('''    x = np.empty((len(j), 102, NT), np.float32)
    for q in range(1, 7):
        for t in (0, 1):''','''    x = np.empty((len(j), 102, E.shape[-1]), np.float32)
    for q in range(1, 7):
        for t in (0, 1):''')
R("            x[k] = cut(X[j[k]], q, zero, base)\n",'''            if low is None:
                x[k] = cut(X[j[k]], q, zero, base)
            else:
                y = low[i][j[k]].astype(np.float32)
                x[k] = y - y[..., :12].mean(-1, keepdims=True) if base else y
''')
open(p,"w").write(s)
p=d+"mcd.py";s=open(p).read()
a=s.index('    f = lambda b: -(k * log_ndtr');b=s.index("# Search bounds")
s=s[:a]+'''    b = _glm(x, k, n, "logit")[1] * 0.6
    f = lambda b: -(k * log_ndtr(b[0] + b[1] * x) + (n - k) * log_ndtr(-b[0] - b[1] * x)).sum()
    for _ in range(60):          # Fisher scoring for the cumulative Gaussian
        e = np.clip(b[0] + b[1] * x, -8, 8)
        P, q = np.clip(ndtr(e), 1e-12, 1 - 1e-12), np.exp(-e * e / 2) / np.sqrt(2 * np.pi)
        w, r = n * q * q / (P * (1 - P)) + 1e-9, q * (k - n * P) / (P * (1 - P))
        d = np.linalg.solve([[w.sum(), (w * x).sum()], [(w * x).sum(), (w * x * x).sum()]], [r.sum(), (r * x).sum()])
        h = 1.0
        while h > 1e-3 and f(b + h * d) > f(b) + 1e-9:
            h /= 2
        b = b + h * d
        if np.abs(d).max() < 1e-7:
            break
    return f(b), b


'''+s[b:]
s=s.replace("from scipy.special import expit, log_ndtr","from scipy.special import expit, log_ndtr, ndtr")
open(p,"w").write(s)
E
cat > e2.py <<'E'
from load import *
nb,_=G.adjacency();E=np.load(T+"/E.npy")
G.shuffle_null(data[:1],nb,1,E,n=4) if 0 else None
for k in range(2):
    t0=time.time();a,b=G.shuffle_null(data,nb,1+k,E,n=1250);print("P2",time.time()-t0,np.quantile(a,.95),np.quantile(b,.95),flush=True)
rng=np.random.default_rng(0);k=rng.integers(0,75,(2,6)).astype(float);n=np.full((2,6),75.)
t0=time.time();r=K.fit_tau(k,n,1,"probit",repeats=2);print("probit 2 repeats",time.time()-t0,r[:2])
t0=time.time();r=K.fit_tau(k,n,1,"logit",repeats=2);print("logit",time.time()-t0,r[:2])
Lo=G.low_evoked(data,[r["low"] for r in R],True);U=G.remove_uni(Lo)
for nm,Q in (("raw",Lo[:,:2]),("rem",U)):
    D=(Q[:,0]-Q[:,1]).reshape(78,102,125);c=G.clusters(G.tmap(D),nb,G.flip_null(D,nb,1,2000),pos,step=16);print(nm,[(q["sign"],round(q["p"],4),q["ms"],q["nleft"],q["nright"]) for q in c])
b,_=pd.read_pickle(T+"/beh.pkl");b["sub"]=b.subjectName.str.capitalize()
for s,(m,_) in zip(S,data):
    i,l=G.link_trials(m,b[b["sub"]==s]);print(s,(i>=0).sum(),l)
E
python e2.py; date -u
```

```
P2 15.50873613357544 314.32091311216357 306.1962772965431
P2 12.43141222000122 306.23070114851 295.3141337275504
entries/lerousseau-2022/meg_stats.py:422: RuntimeWarning: invalid value encountered in subtract
  return E - E[..., :12].mean(-1, keepdims=True) if base else E
/tmp/claude-1001/env/v/lib/python3.12/site-packages/numpy/_core/_methods.py:188: RuntimeWarning: invalid value encountered in subtract
  x = um.subtract(arr, arrmean, out=...)
entries/lerousseau-2022/meg_stats.py:168: RuntimeWarning: invalid value encountered in subtract
  out.append(max_stat((m / np.sqrt((ss / N - m ** 2) / (N - 1))).reshape(-1, *sh), nb, thr))
probit 2 repeats 1.3030080795288086 (array([ 16.55492573, 307.15331599,  50.00000018]), np.float64(486.110589744987))
logit 0.3397798538208008 (array([ 16.79508315, 310.54250121,  50.00000019]), np.float64(485.004645263873))
raw [(-1, np.float64(0.001), (584, 1240), 0, 29), (1, np.float64(0.0015), (296, 1144), 24, 0), (-1, np.float64(0.0075), (1448, 1784), 0, 19)]
rem [(-1, np.float64(0.011), (1448, 1784), 0, 15), (-1, np.float64(0.0215), (904, 1192), 0, 16), (-1, np.float64(0.0495), (1256, 1480), 10, 4)]
Ab140232 865 [(4, 'CJ', 1, 151, 149, 0.99), (8, 'CJ', 2, 150, 150, 1.0), (11, 'CJ', 3, 150, 150, 1.0), (3, 'TOJ', 1, 149, 116, 0.9), (7, 'TOJ', 2, 150, 150, 1.0), (10, 'TOJ', 3, 150, 150, 1.0)]
Jl150443 739 [(3, 'CJ', 1, 150, 149, 1.0), (7, 'CJ', 2, 150, 150, 1.0), (9, 'CJ', 3, 150, 149, 1.0), (2, 'TOJ', 1, 150, 144, 0.98), (6, 'TOJ', 2, 147, 147, 0.99)]
Mm150194 749 [(2, 'CJ', 1, 150, 150, 1.0), (6, 'CJ', None, 119, 0, 0.36), (9, 'CJ', 3, 150, 150, 1.0), (3, 'TOJ', 1, 150, 149, 1.0), (7, 'TOJ', 2, 150, 150, 1.0), (10, 'TOJ', 3, 150, 150, 1.0)]
Al150424 896 [(2, 'CJ', 1, 149, 149, 1.0), (6, 'CJ', 2, 150, 148, 0.99), (9, 'CJ', 3, 150, 150, 1.0), (4, 'TOJ', 1, 150, 150, 1.0), (7, 'TOJ', 2, 150, 150, 1.0), (10, 'TOJ', 3, 150, 149, 1.0)]
Mp110340 879 [(3, 'CJ', 1, 150, 150, 1.0), (7, 'CJ', 2, 150, 150, 1.0), (10, 'CJ', 3, 150, 150, 1.0), (2, '
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
d="entries/lerousseau-2022/"
p=d+"meg_io.py";s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''                sl.append(((slow[:, j:j + 500] * up).reshape(306, 125, 4).mean(-1)).astype(np.float16))''','''                e = slow[:, j:j + 500]
                e = e - e[:, :48].mean(1, keepdims=True)
                sl.append(((e * up).reshape(306, 125, 4).mean(-1)).astype(np.float16))''')
R('''single trials in 16 ms means, from the first sound or flash''','''single trials in 16 ms means, -200 to 1800 ms about the
            # first sound or flash, less their mean from -200 to -8 ms (the sensors' offsets are large)''')
R("in 125 bins of 16 ms from -200 ms about the first event.","in 125 bins of 16 ms from -200 ms about the first event,\n    less the mean before it.")
open(p,"w").write(s)
p=d+"meg_stats.py";s=open(p).read()
R("def low_evoked(data, lows, base=False):","def low_evoked(data, lows):")
R("    return E - E[..., :12].mean(-1, keepdims=True) if base else E\n","    return E\n")
R('''                y = low[i][j[k]].astype(np.float32)
                x[k] = y - y[..., :12].mean(-1, keepdims=True) if base else y
''','''                x[k] = low[i][j[k]].astype(np.float32)
''')
open(p,"w").write(s)
E
cat > nb1.py <<'E'
#%% setup
import os, time, zlib
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from multiprocessing import get_context
from scipy import stats
import mcd as K, meg_io as M, meg_stats as G
T0 = time.time()
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
def seeds(claim):
    s = zlib.crc32(f"lerousseau-2022/{claim}".encode())
    return [s + k for k in (0, 1000, 2000, 3000, 4000)]
files = M.list_files()                       # snapshot 1.0.1 of ds003922
# participants in the order of the dataset's README, which is that of its figure source data (checked below)
SUBS = ["sub-" + s for s in ("Ab140232 Jl150443 Mm150194 Al150424 Mp110340 Rt160359 Cb140229 Cc160310 "
                             "Lb160367 Mb160304 Mk150295 Sl160372 Mp150285").split()]
DUP = "sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-05_meg.fif"
beh = M.read_table(files["sourcedata/behavioral_data.txt"], sep=",").reset_index(names="row")
beh["sub"] = "sub-" + beh.subjectName.str.capitalize()
beh["task"] = (beh.blocType == "SEQUENCE_TOJ").astype(int)
beh["seq"] = (beh.stimTigger % 10).map(K.CODE_SEQ)
beh["y"] = beh.response.isin(["common", "visualfirst"]).astype(int)   # "same cause" in CJ, "visual first" in TOJ
k, n = np.zeros((13, 2, 6)), np.zeros((13, 2, 6))
for (s, t, q), d in beh.groupby(["sub", "task", "seq"]):
    k[SUBS.index(s), t, q - 1], n[SUBS.index(s), t, q - 1] = d.y.sum(), len(d)
P = k / n
for f in ("README", "sourcedata/behavioral_data.txt", "sourcedata/fig3b.csv", "sourcedata/fig4.csv", "participants.tsv"):
    print(f, files[f]["id"])
print(len(files), "files;", len(beh), "trials of behavior")
#%% load
D = M.load_all(SUBS, files, skip=(DUP,), workers=2)
data = [(G.annotate(D[s]["meta"]), D[s]["X"]) for s in SUBS]
lows = [D[s]["low"] for s in SUBS]
pos = np.array([c["loc"][:3] for c in D[SUBS[0]]["info"]["chs"]])
nb, names = G.adjacency()
assert [c[:7] for c in D[SUBS[0]]["info"]["ch_names"]] == list(names)
print(f"{(time.time() - T0) / 60:.1f} min")
#%% sanity [sanity]
for j, s in enumerate(SUBS):
    m = data[j][0]
    link, log = G.link_trials(m, beh[beh["sub"] == s])
    m["row"] = link
    l = D[s]["log"]
    c = m.task.value_counts()
    print(f"{s}: trials CJ {c[0]}, TOJ {c[1]}, A {c[2]}, V {c[3]}; blocks {len(l)}; epochs cut by the end of a file {sum(x['cut'] for x in l)}; "
          f"ICA components {l[0]['ica_n']}, heartbeat {l[0]['ecg']}, blink {l[0]['eog']}; AV trials linked to behavior {(link >= 0).sum()}")
    bad = [x for x in log if x[5] < 0.9]
    if bad: print("    block without behavior (run, task, block, trials, matched, ratio):", bad)
al = pd.concat([d[0].assign(si=i) for i, d in enumerate(data)], ignore_index=True)
print("peak-to-peak range of an epoch, median and largest: magnetometers", al.ptp_mag.median(), al.ptp_mag.max(), "T; gradiometers", al.ptp_grad.median(), al.ptp_grad.max(), "T/m")
print("SSS: degrees of freedom", min(x["rank"] for s in SUBS for x in D[s]["log"]), "to", max(x["rank"] for s in SUBS for x in D[s]["log"]),
      "; sensors left out in any block:", {s[4:]: " ".join(sorted({b for x in D[s]["log"] for b in x["bads"].split()})) for s in SUBS})
j = al[al.row >= 0]
print("linked trials whose sequence agrees in MEG and behavior:", (beh.seq.values[j.row] == j.seq.values).mean(), "of", len(j))
print("responses:", beh.groupby("blocType").response.value_counts().to_dict())
print("reaction time, s: min, median, max", beh.rt.min().round(4), beh.rt.median().round(3), beh.rt.max().round(2))
#%% clocks
# Photodiode: flash times of each code in the V and AV blocks, against the flashes of Supplementary Table 1
fl = {}
for s in SUBS:
    for r in D[s]["flash"]:
        for c, o in zip(r["code"], r["onsets"]):
            if len(o) == 5: fl.setdefault((c // 10, c % 10), []).append(o)
tab = {q: np.array(K.SEQ[q][1]) for q in K.SEQ}
for (t, c), o in sorted(fl.items()):
    o = np.array(o); m = np.median(o, 0)
    q = min(tab, key=lambda q: np.abs(tab[q] - m).max())
    snd = min(K.SEQ, key=lambda q: np.abs(np.array(K.SEQ[q][0]) - m).max())
    print(G.TASKS[G.TENS[t]], "code", 10 * t + c, "trials", len(o), "median flash times", m.astype(int), "= flashes of sequence", q,
          "less", np.round(tab[q] - m, 0).astype(int), "ms; spread over trials (sd)", o.std(0).max().round(1), "; largest mismatch with the nearest sound row", int(np.abs(np.array(K.SEQ[snd][0]) - m).max()))
    assert q == K.CODE_SEQ[c]
# Sound times cannot be read from a channel: the auditory blocks are checked by predicting the response of one sequence from the others
#%% dup [finding-duplicate-run]
a = "sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-03_meg.fif"
b = a.replace("run-03", "run-05")
for f in (a, b):
    ev = M.read_table(files[f.replace("_meg.fif", "_events.tsv")])
    print(f.split("/")[-1], files[f]["size"], files[f]["id"], "first events", ev["sample"].head(3).tolist(), ev.trial_type.head(3).tolist())
old = M.list_files("1.0.0")
print("same checksum:", files[a]["id"] == files[b]["id"], "; in version 1.0.0 too:", old[a]["id"] == old[b]["id"])
print("TOJ blocks in the behavior file:", sorted(beh[(beh["sub"] == "sub-Mp150285") & (beh.task == 1)].blockNumber.unique()))
#%% swap [finding-stimulus-names]
ev = M.read_table(files["sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-04_events.tsv"])
print("events.tsv and README:", ev.groupby("value").trial_type.first().to_dict())
print("behavioral_data.txt :", beh[beh.task == 0].groupby("stimTigger").stimulus.first().to_dict())
print(pd.crosstab(beh.stimulus, beh.stimTigger % 10))
#%% missing [finding-missing-blocks]
runs = al[al.task < 2].groupby(["sub", "task"]).run.nunique().unstack()
bl = beh.groupby(["sub", "task"]).blockNumber.nunique().unstack()
tr = pd.concat({"MEG blocks": runs, "behavior blocks": bl, "MEG trials": al[al.task < 2].groupby(["sub", "task"]).size().unstack(),
                "behavior trials": beh.groupby(["sub", "task"]).size().unstack()}, axis=1)
print(tr.loc[(runs != 3).any(axis=1) | (bl != 3).any(axis=1)], "\ncolumns 0: causality, 1: temporal order; all other participants have 3 blocks of each")
print("AV trials: MEG", (al.task < 2).sum(), ", behavior", len(beh), ", paper", 13 * 900, "; all MEG trials", len(al), ", paper 19500")
#%% eog [finding-no-eog-ecg]
ch = M.read_table(files["sub-Ab140232/ses-01/meg/sub-Ab140232_ses-01_task-mcd_run-04_channels.tsv"])
print(ch.type.value_counts().to_dict())
cf = [f for f in files if f.endswith("task-mcd_run-02_channels.tsv")]
c2 = pd.concat([M.read_table(files[f]).assign(f=f) for f in cf])
print("first block of", len(cf), "participants: channel types", sorted(c2.type.unique()), "; status", c2.status.unique())
print([l for l in M.get_bytes(files["README"]).decode().splitlines() if "EOG" in l or "ectrooculogram" in l or "Bad MEG" in l])
#%% code [finding-no-code]
print(sorted({f.rsplit(".", 1)[-1] for f in files}), [f for f in files if f.lower().endswith((".py", ".m", ".r", ".ipynb", ".zip"))])
print([f for f in files if "/" not in f or f.startswith("sourcedata")])
#%% people [finding-participants]
pa = M.read_table(files["participants.tsv"])
print(pa.to_string(index=False))
q = pa[pa.participant_id != "sub-emptyroom"]
print("without the empty room: n", len(q), ", mean age", q.age.mean().round(1), ", range", q.age.min(), q.age.max(), ", F", (q.sex == "F").sum())
#%% fig4src [finding-fig4-source]
f4 = M.read_table(files["sourcedata/fig4.csv"], ",")
w = f4.pivot_table(index=["model_unit", "suj"], columns="bloc", values="rho")
print(f4.groupby(["bloc", "model_unit"]).rho.mean().unstack().round(3))
for u in ("MCD_LAG", "MCD_CORR"):
    x = w.loc[u]
    print(u, {f"{a} = {b}": bool(np.allclose(x[a], x[b])) for a, b in (("Auditory only", "Visual only"), ("Auditory only", "Causality"), ("Auditory only", "Temporal"))})
#%% fig3src [finding-fig3b-source]
f3 = M.read_table(files["sourcedata/fig3b.csv"], ",")
for b, d in f3.groupby("bloc"):
    X = np.c_[np.ones(78), d.MCD_corr]
    a, c = K.lmm(d.MEG_activity, X, d.suj), K.ols(d.MEG_activity, X)
    print(b, f"mixed model beta {a['beta'][1]:.2f} +- {a['se'][1]:.2f}, p = {a['p'][1]:.3f}; ordinary regression {c['beta'][1]:.2f} +- {c['se'][1]:.2f}, p = {c['p'][1]:.3f}; negative values {(d.MEG_activity < 0).sum()} of 78")
#%% order
f2 = M.read_table(files["sourcedata/fig2b-c.csv"], ",")
lab = ["DD", "DC", "CC", "AA", "AV", "VV"]
mine = beh.groupby(["task", "sub", "stimulus"]).y.mean().unstack()[lab]
for t, b in enumerate(("Causality", "Temporal")):
    x = f2[f2.bloc == b].pivot_table(index="suj", columns="stim", values="p").values
    print(b, "largest difference between fig2b-c.csv and the behavior file, README order:", np.abs(x - mine.loc[t].loc[SUBS].values).max().round(4),
          "; participants.tsv order:", np.abs(x - mine.loc[t].loc[sorted(SUBS)].values).max().round(2))
def total(order, kk=k, nn=n): return sum(K.nll(K.TABLE1[i], kk[j], nn[j]) for i, j in enumerate(order))
rng = np.random.default_rng(seeds("table1-time-constants")[0])
al_o = [SUBS.index(s) for s in sorted(SUBS)]
rnd = [total(rng.permutation(13)) for _ in range(200)]
print(f"-log likelihood of the responses under Table 1: README order {total(range(13)):.1f}, participants.tsv order {total(al_o):.1f}, 200 random orders {min(rnd):.1f} to {max(rnd):.1f}")
sw = [0, 5, 2, 3, 4, 1]
print(f"with the responses to sequences 2 and 6 exchanged: README order {total(range(13), k[..., sw], n[..., sw]):.1f}")
#%% c_corr [claim:judgments-weakly-correlated]
g78 = np.repeat(np.arange(13), 6)
for a, c, nm in ((0, 1, "TOJ on CJ"), (1, 0, "CJ on TOJ")):
    for sc, q in (("raw", lambda x: x), ("z-scored", K.z)):
        X, y = np.c_[np.ones(78), q(P[:, a].ravel())], q(P[:, c].ravel())
        for fn, r in (("mixed model", K.lmm(y, X, g78)), ("ordinary regression", K.ols(y, X))):
            print(f"{nm:10s} {sc:9s} {fn:20s} beta {r['beta'][1]:.3f} +- {r['se'][1]:.3f}, p = {r['p'][1]:.2g}")
by = [np.corrcoef(P[i, 0], P[i, 1])[0, 1] for i in range(13)]
print("correlation within each participant over the six sequences:", np.round(by, 2))
#%% c_tau [claim:table1-time-constants]
def _fit(a):
    i, l, s = a
    return K.fit_tau(k[i], n[i], s + 7919 * i, l)
res = {}
with get_context("fork").Pool(4) as pool:
    for l in ("logit", "probit"):
        for a, s in enumerate(seeds("table1-time-constants")):
            res[l, a] = pool.map(_fit, [(i, l, s) for i in range(13)], chunksize=1)
for l in ("logit", "probit"):
    for a in range(5):
        t = np.array([r[0] for r in res[l, a]])
        print(l, "seed", a, "mean tau_V, tau_A, tau_AV", t.mean(0).round(1), "median", np.median(t, 0).round(1), "; tau_V > tau_A in", (t[:, 0] > t[:, 1]).sum(),
              "; tau_AV longest in", (t[:, 2] > t[:, :2].max(1)).sum(), "; at a search bound", int(((t < K.BOUNDS[:, 0] * 1.01) | (t > K.BOUNDS[:, 1] * 0.99)).any(1).sum()))
TAU2 = np.array([r[0] for r in res["logit", 0]])
tb = pd.DataFrame(np.c_[TAU2.round(0), K.TABLE1, [r[1] for r in res["logit", 0]], [K.nll(K.TABLE1[i], k[i], n[i]) for i in range(13)], [np.ptp(r[2][:, 0]) for r in res["logit", 0]]],
                  index=[s[4:] for s in SUBS], columns="V A AV V_paper A_paper AV_paper nll_fit nll_paper spread_of_10_repeats".split())
print(tb.round(1)); print("Table 1 means", K.TABLE1.mean(0).round(1))
#%% c_2bc [claim:fig2b-mcdcorr-predicts-causality] [claim:fig2c-mcdlag-predicts-order]
def r2(o, p): return 1 - ((o - p) ** 2).sum(-1) / ((o - o.mean(-1, keepdims=True)) ** 2).sum(-1)
def c2(o, p): return np.array([np.corrcoef(a, b)[0, 1] ** 2 for a, b in zip(o, p)])
SETS = {"T1 Table 1": (K.TABLE1, k, n), "T2 refitted": (TAU2, k, n), "T1, sequences 2 and 6 exchanged": (K.TABLE1, k[..., sw], n[..., sw])}
R2 = {}
for nm, (tau, kk, nn) in SETS.items():
    Z = np.array([K.zmeans(t) for t in tau])
    for t in (0, 1):
        o = kk[:, t] / nn[:, t]
        X = np.c_[np.ones(78), Z[:, t].ravel()]
        m = K.glmm(kk[:, t].ravel(), X, g78, n=nn[:, t].ravel()); ms = K.glmm(kk[:, t].ravel(), X, g78, n=nn[:, t].ravel(), slope=1)
        p = m["fitted"].reshape(13, 6)
        ind = np.array([K.expit(np.c_[np.ones(6), Z[i, t]] @ K._glm(Z[i, t], kk[i, t], nn[i, t], "logit")[1]) for i in range(13)])
        R2[nm, t] = dict(zip(("mixed model, 1 - SSE/SST", "mixed model, squared r", "own fit, 1 - SSE/SST", "own fit, squared r"), (r2(o, p), c2(o, p), r2(o, ind), c2(o, ind))))
        print(f"{nm} | {'CORR, causality' if t == 0 else 'LAG, temporal order'}: beta {m['beta'][1]:.3f} +- {m['se'][1]:.3f}, p = {m['p'][1]:.1g}; with random slopes {ms['beta'][1]:.3f} +- {ms['se'][1]:.3f}, p = {ms['p'][1]:.1g}")
        print("     (a) R2 per participant, mean:", {a: float(b.mean().round(3)) for a, b in R2[nm, t].items()}, f"; (b) all 78: {r2(o.ravel(), p.ravel()):.3f}, squared r {np.corrcoef(o.ravel(), p.ravel())[0, 1] ** 2:.3f}")
#%% c_diff [claim:corr-better-predictor-than-lag]
for (nm, t) in [q for q in R2 if q[1] == 0]:
    for a in R2[nm, 0]:
        d = R2[nm, 0][a] - R2[nm, 1][a]
        r = stats.ttest_1samp(d, 0)
        l = K.ols(np.r_[R2[nm, 0][a], R2[nm, 1][a]], np.c_[np.ones(26), np.repeat([1, 0], 13)])
        print(f"{nm:34s} {a:26s} difference {d.mean():.3f} +- {d.std(ddof=1) / 13 ** .5:.3f}, paired p = {r.pvalue:.3g}; linear model p = {l['p'][1]:.3g}; higher for causality in {(d > 0).sum()} of 13")
#%% c_rt [claim:suppfig2-rt-faster-causality]
for nm, y in (("RT, s", beh.rt), ("log RT", np.log(beh.rt))):
    r = K.lmm(y, np.c_[np.ones(len(beh)), beh.task], beh["sub"])
    print(f"{nm}: temporal order less causality {r['beta'][1]:.4f} +- {r['se'][1]:.4f}, df {r['df'][1]:.0f}, p = {r['p'][1]:.2g}")
m = beh.groupby(["sub", "task"]).rt.mean().unstack()
print("participant means, s:\n", m.rename(columns={0: "causality", 1: "temporal order"}).round(3)); q = stats.ttest_rel(m[1], m[0])
print(f"over 13 means: difference {(m[1] - m[0]).mean():.3f} s, t = {q.statistic:.2f}, p = {q.pvalue:.3g}; slower in temporal order in {(m[1] > m[0]).sum()} of 13")
E
cat > dev.py <<'E'
# run the cells of the given scripts on cached pickles
import sys,os,pickle,re,time,traceback
d="entries/lerousseau-2022";sys.path.insert(0,d)
import matplotlib;matplotlib.use("Agg")
import meg_io as M
def fake(subs,files,skip=(),workers=2,report=print): return {s:pickle.load(open(f"{os.environ['TMPDIR']}/{os.environ.get('CACHE','')}S_{s}.pkl","rb")) for s in subs}
M.load_all=fake
g={"__name__":"__main__"}
skip=set(os.environ.get("SKIPCELLS","").split())
for f in sys.argv[1:]:
    for c in re.split(r"(?m)^#%% ",open(f).read())[1:]:
        h,body=c.split("\n",1);n=h.split()[0]
        if n in skip: continue
        t=time.time();print("\n=====",h,flush=True)
        try: exec(compile(body,n,"exec"),g)
        except Exception: traceback.print_exc()
        print(f"[{time.time()-t:.1f}s]",flush=True)
E
mkdir -p v2; cp S_*.pkl v2/
export OMP_NUM_THREADS=1
(python full.py Ab140232 Jl150443 Mm150194 Al150424 Mp110340 Rt160359 > f1.txt 2>&1 & python full.py Cb140229 Cc160310 Lb160367 Mb160304 Mk150295 Sl160372 Mp150285 > f2.txt 2>&1 & CACHE=v2/ python dev.py nb1.py > n1.txt 2>&1 & wait); tail -n1 f1.txt f2.txt; cut -c1-420 n1.txt; date -u
```

```
==> f1.txt <==
761 sub-Rt160359 (1500, 102, 531)

==> f2.txt <==
879 sub-Mp150285 (1498, 102, 531)

===== setup
README 111a08b0d8034b98a866feaed59721ef7731ddbe
sourcedata/behavioral_data.txt MD5E-s1687935--f9f60b0d85699ec9bd671cfd497818cc.txt
sourcedata/fig3b.csv MD5E-s8613--5d35b010309b60beb21cb9d584a94c43.csv
sourcedata/fig4.csv MD5E-s8818--8e16ab6b1f7a92cdea89f99ddd1be44a.csv
participants.tsv 9ad8e46a3bb9897760e425d8b7e479c522292f49
680 files; 11319 trials of behavior
[0.7s]

===== load
0.0 min
[1.5s]

===== sanity [sanity]
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
d="entries/lerousseau-2022/"
p=d+"meg_io.py";s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''  signal built from the magnetometers, and blink components by correlation with the two frontal magnetometers MEG0121 and MEG1411, since the files hold no EOG or ECG.
  At most two of each are removed.''','''X''') if 0 else None
i=s.index("* ICA. The number");j=s.index("* Epochs, peak-to-peak limits")
s=s[:i]+'''* ICA. The number and choice of components are not in the paper. A standard automatic choice is
  used: components for 99% of the variance, fitted outside stretches that exceed the paper's
  peak-to-peak limits, and the components that correlate with the ECG and the EOG (MNE's default
  thresholds). Where a participant's files hold no ECG or EOG, a heartbeat signal built from the
  magnetometers and the frontal magnetometers MEG0121 and MEG1411 take their place. At most two
  components of each kind are removed.
'''+s[j:]
R('def stream_raw(f, aux=("MISC005",)):','def stream_raw(f):')
R('''Returns a 250 Hz RawArray of the 306 MEG channels, and the named
    auxiliary channels at 1 kHz."""''','''Returns a 250 Hz RawArray of the 306 MEG channels, the
    photodiode (MISC005) at 1 kHz, and a dict of the EOG and ECG channels at 50 Hz, if there are any."""''')
R('''                    auxi = [info["ch_names"].index(a) for a in aux]
''','''                    bio = list(mne.pick_types(info, meg=False, eog=True, ecg=True))
                    auxi = [info["ch_names"].index("MISC005")] + bio
''')
R('''np.concatenate(out, 1).astype(np.float64), inf), np.concatenate(auxs, 1)''','''np.concatenate(out, 1).astype(np.float64), inf), auxs[0], extra''')
R('''    inf = mne.pick_info(info, meg)
''','''    auxs = np.concatenate(auxs, 1)
    low = firwin(201, 20.0, fs=1000.0)
    extra = {(mne.channel_type(info, c), info["ch_names"][c]): np.convolve(auxs[1 + i], low, "same")[::DEC * 5]
             for i, c in enumerate(bio)}
    inf = mne.pick_info(info, meg)
''')
R("raw, aux = stream_raw(files[k])\n            n = aux.shape[1]","raw, diode, ext = stream_raw(files[k])\n            n = len(diode)")
R("flashes(aux[0], s1[ok])","flashes(diode, s1[ok])")
R("fit.append(x[:, ::5].copy())","fit.append(x[:, ::5].copy())\n            bio.append(ext)")
R("flash, lows = [], [], [], [], [], []","flash, lows, bio = [], [], [], [], [], [], []")
R('''        cont = mne.io.RawArray(np.concatenate(fit, 1).astype(np.float64), inf)
        del fit
''','''        cont = mne.io.RawArray(np.concatenate(fit, 1).astype(np.float64), inf)
        del fit
        kinds = sorted(set.intersection(*[set(b) for b in bio]))   # channels every block has
        if kinds:
            e = np.stack([np.concatenate([b[q] - b[q].mean() for b in bio]) for q in kinds])
            cont.add_channels([mne.io.RawArray(e, mne.create_info([q[1] for q in kinds], SF / 5, [q[0] for q in kinds]))],
                              force_update_info=True)
        has = {q[0] for q in kinds}
''')
R("ica.fit(cont, decim=2)",'ica.fit(cont, decim=2, reject=dict(mag=2e-11, grad=9e-9), tstep=2.0)')
R('''ch_name=["MEG0121", "MEG1411"],''','''ch_name=None if "eog" in has else ["MEG0121", "MEG1411"],''')
R("            l.update(ica_n=",'            l.update(sources=" ".join(sorted(has)) or "none", ica_n=')
R("ica_n=ica.n_components_","ica_n=int(ica.n_components_)")
open(p,"w").write(s)
s=open("dev.py").read().replace('g={"__name__":"__main__"}','g=sys.modules["__main__"].__dict__').replace("for f in sys.argv[1:]:\n    for c in","for F_ in sys.argv[1:]:\n    for C_ in").replace("open(f).read())[1:]","open(F_).read())[1:]").replace('h,body=c.split("\\n",1);n=h.split()[0]','H_,B_=C_.split("\\n",1);N_=H_.split()[0]').replace("if n in skip","if N_ in SKIP_").replace("skip=set(","SKIP_=set(").replace('t=time.time();print("\\n=====",h','t_=time.time();print("\\n=====",H_').replace("compile(body,n,","compile(B_,N_,").replace("time.time()-t:","time.time()-t_:")
open("dev.py","w").write(s)
E
cat dev.py | tail -14
rm -rf v2; mkdir v3; mv S_*.pkl v3/; rm -rf old
timeout 100 python - <<'E'
import sys;sys.path.insert(0,"entries/lerousseau-2022")
import meg_io as M,pandas as pd
F=M.list_files()
for f in sorted(F):
    if f.endswith("run-02_channels.tsv") or f.endswith("run-09_channels.tsv"):
        c=M.read_table(F[f]);print(f.split("/")[-1][:28],c.type.value_counts().to_dict(),c[c.type.isin(["EOG","ECG"])].name.tolist(),(c.status!="good").sum())
k=M.mcd_runs(F,"sub-Lb160367")[2];import time;t=time.time();r,d,e=M.stream_raw(F[k]);print(time.time()-t,r,d.shape,{q:(v.shape,v.std()) for q,v in e.items()})
E
date -u
```

```
import matplotlib;matplotlib.use("Agg")
import meg_io as M
def fake(subs,files,skip=(),workers=2,report=print): return {s:pickle.load(open(f"{os.environ['TMPDIR']}/{os.environ.get('CACHE','')}S_{s}.pkl","rb")) for s in subs}
M.load_all=fake
g=sys.modules["__main__"].__dict__
SKIP_=set(os.environ.get("SKIPCELLS","").split())
for F_ in sys.argv[1:]:
    for C_ in re.split(r"(?m)^#%% ",open(F_).read())[1:]:
        H_,B_=C_.split("\n",1);N_=H_.split()[0]
        if N_ in SKIP_: continue
        t_=time.time();print("\n=====",H_,flush=True)
        try: exec(compile(B_,N_,"exec"),g)
        except Exception: traceback.print_exc()
        print(f"[{time.time()-t_:.1f}s]",flush=True)
sub-Ab140232_ses-01_task-mcd {'MEGGRADPLANAR': 204, 'MEGMAG': 102, 'MISC': 14, 'TRIG': 3} [] 0
sub-Ab140232_ses-01_task-mcd {'MEGGRADPLANAR': 204, 'MEGMAG': 102, 'MISC': 14, 'TRIG': 3} [] 0
sub-Al150424_ses-01_task-mcd {'MEGGRADPLANAR': 204, 'MEGMAG': 102, 'TRIG': 19, 'MISC': 14, 'EOG': 2, 'ECG': 1} ['EOG062', 'EOG063', 'ECG064'] 0
sub-Al150424_ses-01_task-mcd {'MEGGRADPLANAR': 204, 'MEGMAG': 102, 'TRIG': 19, 'MISC': 14, 'EOG': 2, 'ECG': 1} ['EOG062', 'EOG063', 'ECG064'] 0
sub-Cb140229_ses-01_task-mcd {'MEGGRADPLANAR': 204, 'MEGMAG': 102, 'TRIG': 19, 'MISC': 14, 'EOG': 2, 'ECG': 1} ['EOG062', 'EOG063', 'ECG064'] 0
sub-Cb140229_ses-01_task-mcd {'MEGGRADPLANAR': 204, 'MEGMAG': 102, 'TRIG': 19, 'MISC': 14, 'EOG': 2, 'ECG': 1} ['EOG062', 'EOG063', 'ECG064'] 0
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; cat > nb2.py <<'E'
#%% c_kept [claim:epochs-kept]
for nm, lim in G.LIM_GRAD.items():
    ok = (al.ptp_mag <= G.LIM_MAG) & (al.ptp_grad <= lim)
    by = ok.groupby(al["sub"]).mean() * 100
    print(f"gradiometer limit 9e-9 {nm}: kept {by.mean():.2f}% on average over participants, range {by.min():.2f} to {by.max():.2f}; rejected {(~ok).sum()} of {len(al)}, by magnetometers {(al.ptp_mag > G.LIM_MAG).sum()}, by gradiometers {(al.ptp_grad > lim).sum()}")
print("kept, per participant, 9e-9 T/m:", (al.keep.groupby(al["sub"]).mean() * 100).round(2).to_dict())
#%% evoked
EV = {(z, b): G.evoked(data, z, b) for z in ("event", "trigger") for b in (False, True)}
E = EV["event", False]                         # base: zero at the first sound or flash, no baseline
LOW = G.low_evoked(data, lows)                 # variant without the 1 Hz high-pass, baseline -200 to -8 ms
def diff(E, remove): 
    U = G.remove_uni(E) if remove else E[:, :2]
    return (U[:, 0] - U[:, 1]).reshape(78, 102, -1)
b = G.uni_beta(E)
print("beta_A, beta_V, median over sensors and participants: CJ", np.median(b[:, 0], (0, 1)).round(2), "TOJ", np.median(b[:, 1], (0, 1)).round(2))
v = [(1 - G.remove_uni(E)[:, t].var() / E[:, t].var()) for t in (0, 1)]
print("share of the AV response's variance removed: CJ %.2f, TOJ %.2f" % tuple(v))
print("range of the evoked responses, fT: 1 to 40 Hz", E.min().round(0), E.max().round(0), "; without the high-pass", LOW.min().round(0), LOW.max().round(0))
def line(c):
    f = lambda q: "none" if q is None else f"{q[0]} to {q[1]}"
    return (f"{'+' if c['sign'] > 0 else '-'} p = {c['p']:.4f}, {c['ms'][0]} to {c['ms'][1]} ms, peak {c['pk']}, sensors {c['nsens']} (left {c['nleft']}, right {c['nright']}), "
            f"mean position x {c['x'] * 100:.1f}, y {c['y'] * 100:.1f} cm")
def report(nm, D, null, step=4, pmax=0.05):
    cl = G.clusters(G.tmap(D), nb, null, pos, pmax=1.01, step=step)
    sg = [c for c in cl if c["p"] < pmax]
    print(f"\n{nm}: {len(sg)} clusters with p < {pmax}, {sum(c['p'] <= 0.01 for c in cl)} with p <= 0.01")
    for c in sg: print("   ", line(c))
    return cl
def paper_side(cl, want, lab):
    """The two sides against the paper: polarity, side, whether 700 ms is covered, limits within tolerance."""
    for side in ("left", "right"):
        c = G.pick_cluster(cl, side, 540, 1025)
        if c is None: print(f"    {side}: no cluster of the paper's polarity between 540 and 1025 ms"); continue
        on, off, ton, toff = want[side]
        print(f"    {side}: {c['ms'][0]} to {c['ms'][1]} ms (paper {on} to {off}), p = {c['p']:.4f}, covers 700 ms: {c['ms'][0] <= 700 <= c['ms'][1]}, onset within tolerance: {abs(c['ms'][0] - on) <= ton}, offset: {abs(c['ms'][1] - off) <= toff}")
#%% c_fig3a [claim:fig3a-task-cluster]
W3 = {"left": (260, 1250, 100, 125), "right": (540, 1025, 100, 102.5)}
t1 = time.time()
S3 = seeds("fig3a-task-cluster")
NP2 = {}                                       # P2 nulls, shared with suppfig5: (without removal, with removal)
for a, s in enumerate(S3): NP2[a] = G.shuffle_null(data, nb, s, E, n=10000 if a == 0 else 2500)
print(f"{time.time() - t1:.0f} s for the trial shuffles")
CL = {}
Dm = diff(E, True)
for a, s in enumerate(S3): CL["P1", a] = G.clusters(G.tmap(Dm), nb, G.flip_null(Dm, nb, s), pos, pmax=1.01)
for a in range(5): CL["P2", a] = G.clusters(G.tmap(Dm), nb, NP2[a][1], pos, pmax=1.01)
N1 = G.flip_null(Dm, nb, S3[0])
report("BASE, P1 sign flips", Dm, N1); paper_side(CL["P1", 0], W3, "")
report("BASE, P2 trial labels shuffled", Dm, NP2[0][1]); paper_side(CL["P2", 0], W3, "")
for side in ("left", "right"):
    print(f"p of the {side} cluster near 700 ms over the five seeds: P1", [round(float(G.pick_cluster(CL['P1', a], side, 540, 1025)["p"]), 4) for a in range(5)],
          "P2", [round(float(G.pick_cluster(CL['P2', a], side, 540, 1025)["p"]), 4) for a in range(5)])
for (z, b), e in EV.items():
    if (z, b) == ("event", False): continue
    D2 = diff(e, True); paper_side(report(f"zero at the {z}, baseline {b}, P1", D2, G.flip_null(D2, nb, S3[0])), W3, "")
DL = diff(LOW, True)
CLl = report("VARIANT without the 1 Hz high-pass, baseline, P1", DL, G.flip_null(DL, nb, S3[0]), step=16); paper_side(CLl, W3, "")
# clusters used by the claims that depend on this one: the paper's polarity on each side, overlapping 540 to 1025 ms
FIRST_CL = {s: G.pick_cluster(CL["P1", 0], s, 540, 1025) for s in ("left", "right")}
FIRST_LOW = {s: G.pick_cluster(CLl, s, 540, 1025) for s in ("left", "right")}
U = G.remove_uni(E)
for s, c in FIRST_CL.items():
    m = [[U[:, t][:, :, c["mask"]].mean() for t in (0, 1)], [np.abs(U[:, t][:, :, c["mask"]].mean(1)).mean() for t in (0, 1)]]
    print(f"cluster used, {s}: {line(c)}; mean field CJ {m[0][0]:.1f}, TOJ {m[0][1]:.1f} fT; mean absolute CJ {m[1][0]:.1f}, TOJ {m[1][1]:.1f} fT")
#%% fig3a_plot
fig, ax = plt.subplots(2, 3, figsize=(13, 7), gridspec_kw=dict(width_ratios=[1, 2, 2]))
for r, s in enumerate(("left", "right")):
    c = FIRST_CL[s]; w = slice(c["on"], c["off"] + 1); q = c["mask"].any(1)
    v = G.tmap(Dm)[:, w].mean(1)
    h = ax[r, 0].scatter(pos[:, 0], pos[:, 1], c=v, cmap="RdBu_r", vmin=-4, vmax=4, s=40, edgecolor=np.where(q, "k", "none"))
    plt.colorbar(h, ax=ax[r, 0], label="mean t, CJ - TOJ"); ax[r, 0].set(title=f"{s} cluster, {c['ms'][0]} to {c['ms'][1]} ms", xlabel="x, m", ylabel="y, m", aspect="equal")
    for j, (e, x, nm) in enumerate(((U, G.TIMES, "1 to 40 Hz"), (G.remove_uni(LOW), np.arange(125) * 16 - 192, "without the high-pass"))):
        qq = q if j == 0 else FIRST_LOW[s]["mask"].any(1)
        for t, col in ((0, "tab:blue"), (1, "tab:red")):
            y = e[:, t].mean(1)[:, qq].mean(1); a, b = y.mean(0), 2 * y.std(0, ddof=1) / 13 ** .5
            ax[r, 1 + j].plot(x, a, color=col, label=G.TASKS[t]); ax[r, 1 + j].fill_between(x, a - b, a + b, color=col, alpha=.2, lw=0)
        ax[r, 1 + j].axvspan(*(c["ms"] if j == 0 else FIRST_LOW[s]["ms"]), color="0.9", zorder=0)
        ax[r, 1 + j].set(title=f"{s} sensors, {nm}", xlabel="ms from the first event", ylabel="fT"); ax[r, 1 + j].legend()
        print(f"{s}, {nm}: plotted means from {np.min([e[:, t].mean(1)[:, qq].mean((0, 1)).min() for t in (0, 1)]):.1f} to {np.max([e[:, t].mean(1)[:, qq].mean((0, 1)).max() for t in (0, 1)]):.1f} fT")
plt.tight_layout(); plt.show()
#%% c_supp5 [claim:suppfig5-cluster-without-removal]
W5 = {"left": (200, 1250, 100, 125), "right": (375, 1200, 100, 120)}
Dr = diff(E, False); S5 = seeds("suppfig5-cluster-without-removal")
C5 = {("P1", a): G.clusters(G.tmap(Dr), nb, G.flip_null(Dr, nb, s), pos, pmax=1.01) for a, s in enumerate(S5)}
C5.update({("P2", a): G.clusters(G.tmap(Dr), nb, NP2[a][0], pos, pmax=1.01) for a in range(5)})
report("BASE, P1 sign flips", Dr, G.flip_null(Dr, nb, S5[0])); paper_side(C5["P1", 0], W5, "")
report("BASE, P2 trial labels shuffled (shuffles of fig3a-task-cluster)", Dr, NP2[0][0]); paper_side(C5["P2", 0], W5, "")
for side in ("left", "right"):
    print(f"p of the {side} cluster near 700 ms over the five seeds: P1", [round(float(G.pick_cluster(C5['P1', a], side, 540, 1025)["p"]), 4) for a in range(5)],
          "P2", [round(float(G.pick_cluster(C5['P2', a], side, 540, 1025)["p"]), 4) for a in range(5)])
for (z, b), e in EV.items():
    if (z, b) == ("event", False): continue
    D2 = diff(e, False); paper_side(report(f"zero at the {z}, baseline {b}, P1", D2, G.flip_null(D2, nb, S5[0])), W5, "")
D2 = diff(LOW, False); C5l = report("VARIANT without the 1 Hz high-pass, baseline, P1", D2, G.flip_null(D2, nb, S5[0]), step=16); paper_side(C5l, W5, "")
#%% trials
# Single-trial activity in the clusters, for every reading of sensors, measure and removal of the unisensory part
LATE = {s: G.pick_cluster(CL["P1", 0], s, 1475, 1800) for s in ("left", "right")}
LATE_LOW = {s: G.pick_cluster(CLl, s, 1475, 1800) for s in ("left", "right")}
CS = {("first", "1-40"): FIRST_CL, ("late", "1-40"): LATE, ("first", "low"): FIRST_LOW, ("late", "low"): LATE_LOW}
SIDES = {"both": ("left", "right"), "left": ("left",), "right": ("right",)}
MEAS = ("rms_time", "rms_all", "signed")
rows, FING, SENS = [], [], []
for i, s in enumerate(SUBS):
    m = data[i][0]
    for band, rem in (("1-40", True), ("1-40", False), ("low", True)):
        x, j = G.clean_trials(data, E if band == "1-40" else LOW, i, remove=rem, low=None if band == "1-40" else lows)
        d = m.iloc[j][["sub", "run", "task", "seq", "row"]].copy(); d["band"], d["rem"] = band, rem
        for w in ("first", "late"):
            for sd, ss in SIDES.items():
                cs = [CS[w, band][q] for q in ss if CS[w, band][q] is not None]
                for me in MEAS: d[f"{w}|{sd}|{me}"] = G.activity(x, cs, me) if cs else np.nan
        rows.append(d)
        if band == "1-40":
            f = np.where(d.row >= 0, beh.y.values[d.row], -1)          # index finger: same cause in CJ, sound leading in TOJ
            idx = np.where(d.task == 0, f == 1, f == 0)
            FING.append((rem, i, [x[(d.task == t) & (f >= 0) & (idx == g)].mean(0) for t in (0, 1) for g in (True, False)],
                         [int(((d.task == t) & (f >= 0) & (idx == g)).sum()) for t in (0, 1) for g in (True, False)]))
        if band == "1-40" and rem:
            SENS.append(np.concatenate([x[:, FIRST_CL[q]["mask"]] * FIRST_CL[q]["sign"] for q in SIDES["both"]], 1))
AC = pd.concat(rows, ignore_index=True)
AC["y"] = np.where(AC.row >= 0, beh.y.values[AC.row], np.nan); AC["rt"] = np.where(AC.row >= 0, beh.rt.values[AC.row], np.nan)
print("trials with activity:", (AC.band.eq("1-40") & AC.rem).sum(), "; linked to a response:", (AC.band.eq("1-40") & AC.rem & (AC.row >= 0)).sum())
for a, b in CS.items(): print(a, {s: (None if c is None else line(c)) for s, c in b.items()})
#%% c_supp6 [claim:suppfig6-no-finger-effect]
S6 = seeds("suppfig6-no-finger-effect")
for rem in (True, False):
    X4 = np.stack([f[2] for f in FING if f[0] == rem])          # participant, [CJ index, CJ middle, TOJ index, TOJ middle]
    if rem: print("trials per participant in the smallest of the four cells:", [min(f[3]) for f in FING if f[0]])
    for nm, w in (("finger", (1, -1, 1, -1)), ("task x finger", (1, -1, -1, 1)), ("task", (1, 1, -1, -1))):
        C = np.einsum("pcst,c->pst", X4, np.array(w, np.float32) / 2)
        r = [G.f_clusters(C, nb, s) for s in (S6 if rem else S6[:1])]
        c0 = r[0][0]
        print(f"unisensory removed {rem} | {nm}: largest F {r[0][1]:.1f}; smallest corrected p {c0[0][0]:.4f} ({G.TIMES[c0[0][1]]} to {G.TIMES[c0[0][2]]} ms, {c0[0][3]} sensors); clusters with p < 0.05: {sum(q[0] < 0.05 for q in c0)}; smallest p over seeds {[round(q[0][0][0], 4) for q in r]}")
#%% c_fig3b [claim:fig3b-cluster-tracks-mcdcorr-causality] [claim:fig3b-no-mcdcorr-effect-order] [claim:fig3b-mcdcorr-by-task-interaction] [claim:cluster-no-mcdlag-effect]
Zt = {"T1": np.array([K.zmeans(t) for t in K.TABLE1]), "T2": np.array([K.zmeans(t) for t in TAU2])}
def ev_act(e, cs, me): return G.activity(G.remove_uni(e), cs, me)             # participant, task, sequence: of the evoked response
out = []
for band, e, F in (("1-40", E, FIRST_CL), ("low", LOW, FIRST_LOW)):
    for sd, ss in SIDES.items():
        for me in MEAS:
            a = ev_act(e, [F[q] for q in ss], me)
            for T in Zt:
                for mod, fit in (("mixed", lambda y, X: K.lmm(y, X, g78 if len(y) == 78 else np.r_[g78, g78])), ("ordinary", K.ols)):
                    d = dict(band=band, sensors=sd, measure=me, taus=T, model=mod)
                    for u, nm in ((0, "CORR"), (1, "LAG")):
                        x = Zt[T][:, u].ravel()
                        for t in (0, 1):
                            r = fit(a[:, t].ravel(), np.c_[np.ones(78), x]); d[f"{nm} {G.TASKS[t]}"], d[f"se {nm} {G.TASKS[t]}"], d[f"p {nm} {G.TASKS[t]}"] = r["beta"][1], r["se"][1], r["p"][1]
                        y, tk = np.r_[a[:, 0].ravel(), a[:, 1].ravel()], np.repeat([0, 1], 78); xx = np.r_[x, x]
                        r = fit(y, np.c_[np.ones(156), xx, tk, xx * tk]); d[f"{nm} CJ-TOJ"], d[f"p {nm} CJ-TOJ"] = -r["beta"][3], r["p"][3]
                        r = fit(y, np.c_[np.ones(156), xx, tk]); d[f"p {nm} both"] = r["p"][1]
                    out.append(d)
B3 = pd.DataFrame(out)
base = B3[(B3.band == "1-40") & (B3.sensors == "both") & (B3.measure == "rms_time") & (B3.taus == "T1") & (B3.model == "mixed")]
print("BASE (both sides, RMS over sensors then mean over time, Table 1 time constants, mixed model), fT per SD:\n", base.iloc[0, 5:].astype(float).round(4).to_string())
for band in ("1-40", "low"):
    print("\nall readings,", band, "Hz" if band == "1-40" else "(variant without the 1 Hz high-pass)")
    print(B3[B3.band == band].drop(columns=["band", "se CORR TOJ", "se LAG CJ", "se LAG TOJ", "LAG CJ-TOJ", "p LAG CJ-TOJ"]).round(3).to_string(index=False))
q = B3[B3.band == "1-40"]
print("\n1-40 Hz,", len(q), "combinations: CORR in CJ within 9.66 +- 4.03 with p < 0.05:", ((q["CORR CJ"] - 9.66).abs().le(4.03) & (q["p CORR CJ"] < .05)).sum(), "; positive with p < 0.05:", ((q["CORR CJ"] > 0) & (q["p CORR CJ"] < .05)).sum(),
      "; CORR in TOJ p < 0.05:", (q["p CORR TOJ"] < .05).sum(), "; interaction p < 0.05 with the larger slope in CJ:", ((q["CORR CJ-TOJ"] > 0) & (q["p CORR CJ-TOJ"] < .05)).sum(), "; LAG p < 0.05 in CJ:", (q["p LAG CJ"] < .05).sum(), ", in TOJ:", (q["p LAG TOJ"] < .05).sum())
#%% c_fig3c [claim:fig3c-activity-predicts-causal-report] [claim:fig3c-activity-not-predict-order-report]
def _glmm3(a):
    w, band, rem, sd, me, sl = a
    d = AC[(AC.band == band) & (AC.rem == rem) & (AC.row >= 0)]
    col = d[f"{w}|{sd}|{me}"].values.astype(float)
    if not np.isfinite(col).all(): return None
    x, t, y, g = K.z(col), d.task.values, d.y.values, d["sub"].values
    o = np.ones(len(x)); s = 1 if sl else None
    f = K.glmm(y, np.c_[o, x, t, x * t], g, slope=s)
    r = dict(cluster=w, band=band, removed=rem, sensors=sd, measure=me, slope=sl, sd_fT=col.std(), inter=-f["beta"][3], p_inter=f["p"][3])
    lr = [2 * (f["loglik"] - K.glmm(y, X, g, slope=s2)["loglik"]) for X, s2 in ((np.c_[o, x, t], s), (np.c_[o, t], None))] if not sl else [np.nan] * 2
    r["p_LR_no_inter"], r["p_LR_task_only"] = stats.chi2.sf(lr[0], 1), stats.chi2.sf(lr[1], 2)
    for k_, nm in ((0, "CJ"), (1, "TOJ")):
        q = t == k_; h = K.glmm(y[q], np.c_[o, x][q], g[q], slope=s); r[nm], r["se_" + nm], r["p_" + nm] = h["beta"][1], h["se"][1], h["p"][1]
    return r
jobs = [(w, band, rem, sd, me, sl) for w in ("first", "late") for band, rem in (("1-40", True), ("1-40", False), ("low", True)) for sd in SIDES for me in MEAS for sl in (False, True) if not (sl and (sd != "both" or not rem))]
with get_context("fork").Pool(4) as pool: GL = pd.DataFrame([r for r in pool.map(_glmm3, jobs, chunksize=1) if r])
show = lambda q: print(q.drop(columns=["cluster", "band"]).round(4).to_string(index=False))
f1 = GL[(GL.cluster == "first") & (GL.band == "1-40")]
print("coefficients are log odds per SD of activity (sd_fT gives the SD); inter is the CJ slope less the TOJ slope\nBASE:"); show(f1.iloc[:1])
print("all readings, 1-40 Hz:"); show(f1); print("variant without the 1 Hz high-pass:"); show(GL[(GL.cluster == "first") & (GL.band == "low")])
#%% c_late [claim:suppfig4-late-cluster]
S4 = seeds("suppfig4-late-cluster")
def late(cl, step):
    for s, on in (("left", 1445), ("right", 1475)):
        c = G.pick_cluster(cl, s, 1475, 1800)
        print(f"    {s}:", "no cluster of the paper's polarity after 1475 ms" if c is None else f"{c['ms'][0]} to {c['ms'][1]} ms (paper {on} to 1800), p = {c['p']:.4f}, onset within 10%: {abs(c['ms'][0] - on) <= on / 10}, lasts to the end: {c['ms'][1] >= 1800 - step}")
for a, s in enumerate(S4): print("BASE, P1, seed", a); late(G.clusters(G.tmap(Dm), nb, G.flip_null(Dm, nb, s), pos, pmax=1.01), 4)
print("BASE, P2"); late(CL["P2", 0], 4)
for (z, b), e in EV.items():
    if (z, b) != ("event", False): D2 = diff(e, True); print("zero at the", z, ", baseline", b); late(G.clusters(G.tmap(D2), nb, G.flip_null(D2, nb, S4[0]), pos, pmax=1.01), 4)
print("VARIANT without the 1 Hz high-pass"); late(CLl, 16)
#%% c_late_beh [claim:suppfig4-late-cluster-no-behavior-link]
l1 = GL[(GL.cluster == "late") & (GL.band == "1-40")]
print("BASE:"); show(l1.iloc[:1]); print("all readings, 1-40 Hz:"); show(l1); print("variant without the 1 Hz high-pass:"); show(GL[(GL.cluster == "late") & (GL.band == "low")])
#%% c_late_rt [claim:suppfig4-late-cluster-reaction-time]
for band, rem in (("1-40", True), ("1-40", False), ("low", True)):
    d = AC[(AC.band == band) & (AC.rem == rem) & (AC.row >= 0)]
    for sd in SIDES:
        for me in MEAS:
            col = d[f"late|{sd}|{me}"].values.astype(float)
            if not np.isfinite(col).all(): continue
            x, o = K.z(col), np.ones(len(d))
            a, b = K.lmm(d.rt, np.c_[o, x], d["sub"]), K.lmm(d.rt, np.c_[o, x, d.task], d["sub"])
            m = d.assign(c=col).groupby(["sub", "task"])[["c", "rt"]].mean().unstack(); da, dr = m["c"][0] - m["c"][1], m["rt"][0] - m["rt"][1]
            c = stats.pearsonr(da, dr)
            print(f"{band:5s} removed {rem!s:5s} {sd:5s} {me:8s}: (a) {1000 * a['beta'][1]:6.1f} ms per SD, p = {a['p'][1]:.3g}; (b) with task {1000 * b['beta'][1]:6.1f}, p = {b['p'][1]:.3g}; (c) r = {c.statistic:.2f}, p = {c.pvalue:.3g}")
#%% trf
TAUS = {"T1": K.TABLE1, "T2": TAU2}
MS = {(z, T): G.mcd_250(TAUS[T], z) for z in ("event", "trigger") for T in TAUS}
from scipy.interpolate import interp1d
LOW250 = interp1d(np.arange(125) * 16 - 194.0, LOW, axis=-1, bounds_error=False, fill_value="extrapolate")(G.TIMES).astype(np.float32)
Ur = E.copy(); Ur[:, :2] = U
with get_context("fork").Pool(4) as pool: TG = dict(enumerate(pool.starmap(G.single_target, [(data, t) for t in range(4)])))
VAR = {"BASE": {}, "R1 lags -100 to 400": dict(lags=(-100, 400)), "R1 lags 0 to 1000": dict(lags=(0, 1000)), "R3 unisensory-free": dict(Y="Ur"), "R4 single trials": dict(target=True),
       "R5 0 to 1800 ms": dict(span=(0, 1800)), "R8 unscaled signals": dict(scale=None), "zero at the trigger": dict(Y="trig"), "baseline": dict(Y="bl"), "T2 time constants": dict(T="T2"), "no 1 Hz high-pass": dict(Y="low"),
       "0 to 500": dict(span=(0, 500)), "500 to 1000": dict(span=(500, 1000)), "four sequences": dict(seqs=(1, 3, 4, 5)), "R2 grid": dict(lam="grid")}
YS = {"E": E, "Ur": Ur, "trig": EV["trigger", False], "bl": EV["event", True], "low": LOW250}
def _trf(a):
    v, t = a; kw = dict(VAR[v]); y = kw.pop("Y", "E"); T = kw.pop("T", "T1"); q = list(kw.pop("seqs", range(6)))
    if kw.pop("target", False): kw["target"] = TG[t]
    return a, G.trf(YS[y][:, t][:, q], MS["trigger" if y == "trig" else "event", T][:, q], units={2: (0,), 3: (1,)}.get(t, (0, 1, 2, 3)), **kw)
t1 = time.time()
tasks = sorted([(v, t) for v in VAR for t in range(4) if not (v == "R3 unisensory-free" and t > 1)], key=lambda a: (a[1] > 1, a[0] != "R1 lags 0 to 1000"))
with get_context("fork").Pool(4) as pool: TR = dict(pool.map(_trf, tasks, chunksize=1))
print(f"{len(tasks)} fits of 78 folds (52 with four sequences) in {time.time() - t1:.0f} s")
UN = ("A", "V", "CORR", "LAG")
def sc(v, t, u):
    o = TR[v, t][0]
    return o[..., 0] if t > 1 else o[..., u]
def row(v, t, u, seed, over="folds", sel=None, n=10000):
    R = sc(v, t, u) if sel is None else sc(v, t, u)[sel]
    tt, cl = G.score_test(R, nb, pos, seed, over, n)
    d = G.describe(R, tt, cl); d["clusters"] = sum(c["sign"] > 0 and c["p"] < .05 for c in cl)
    return d, tt, cl
fm = lambda d: (f"largest positive cluster p = {d['p']:.4f}, {d['n']} sensors (left {d['left']}, right {d['right']}), centre x {d['x']:.1f}, y {d['y']:.1f} cm; rho in it {d['cluster']:.3f}, " if "p" in d else "no positive cluster; ") + f"all sensors {d['all']:.3f}, best sensor {d['best']:.3f}"
for t in range(4): print(G.TASKS[t], "penalty chosen in the folds, base:", dict(zip(*np.unique(TR["BASE", t][1], return_counts=True))))
PP = {}
def claim_trf(t, u, claim, targets=()):
    s = seeds(claim)
    r = [row("BASE", t, u, q) for q in s]; d, tt, cl = r[0]
    print(f"BASE, MCD_{UN[u]} in {G.TASKS[t]} blocks: {fm(d)}; positive clusters with p < 0.05: {d['clusters']}")
    print("   smallest p over the five seeds:", [round(float(q[0].get('p', 1)), 4) for q in r])
    for x in targets: print(f"   paper {x}: within 10% for cluster {abs(d.get('cluster', 9) - x) <= x / 10}, all sensors {abs(d['all'] - x) <= x / 10}, best sensor {abs(d['best'] - x) <= x / 10}")
    c = next((q for q in cl if q["sign"] > 0), None)
    if c is not None:
        m = sc("BASE", t, u)[:, c["mask"][:, 0]].mean(1).reshape(13, 6).mean(1); print("   per participant, in the cluster:", m.round(2), "positive in", (m > 0).sum())
    w = np.maximum(sc("BASE", t, u).mean(0), 0); print(f"   centre of the positive scores: x {100 * (w * pos[:, 0]).sum() / w.sum():.1f}, y {100 * (w * pos[:, 1]).sum() / w.sum():.1f} cm")
    print("   R6, over 13 participants:", fm(row("BASE", t, u, s[0], "participants")[0]))
    for v in VAR:
        if v in ("BASE", "0 to 500", "500 to 1000", "four sequences", "R2 grid") or (v, t) not in TR: continue
        print(f"   {v}: {fm(row(v, t, u, s[0], n=2000)[0])}")
    for a, l in enumerate(G.LAMBDAS):
        o = TR["R2 grid", t][0][a]; o = o[..., 0] if t > 1 else o[..., u]
        tt2, c2_ = G.score_test(o, nb, pos, s[0], n=2000); print(f"   R2, penalty {l:g}: {fm(G.describe(o, tt2, c2_))}")
#%% c_A [claim:fig4b-audio-localizer-mcda]
claim_trf(2, 0, "fig4b-audio-localizer-mcda", (0.15,))
#%% c_V [claim:fig4b-visual-localizer-mcdv]
claim_trf(3, 1, "fig4b-visual-localizer-mcdv", (0.11,))
#%% c_cA [claim:fig4b-causality-mcda]
claim_trf(0, 0, "fig4b-causality-mcda", (0.14, 0.16))
#%% c_cV [claim:fig4b-causality-mcdv]
claim_trf(0, 1, "fig4b-causality-mcdv", (0.18,))
#%% c_cC [claim:fig4b-causality-mcdcorr]
claim_trf(0, 2, "fig4b-causality-mcdcorr", (0.18,))
#%% c_cL [claim:fig4b-causality-no-mcdlag]
claim_trf(0, 3, "fig4b-causality-no-mcdlag")
#%% c_tA [claim:fig4b-order-mcda]
claim_trf(1, 0, "fig4b-order-mcda", (0.13,))
#%% c_tV [claim:fig4b-order-mcdv]
claim_trf(1, 1, "fig4b-order-mcdv", (0.16,))
#%% c_tL [claim:fig4b-order-mcdlag]
claim_trf(1, 3, "fig4b-order-mcdlag", (0.12,))
#%% c_tC [claim:fig4b-order-mcdcorr]
claim_trf(1, 2, "fig4b-order-mcdcorr", (0.17,))
#%% trf_plot
fig, ax = plt.subplots(2, 4, figsize=(13, 6.5))
for r in (0, 1):
    for u in range(4):
        m = sc("BASE", r, u).mean(0); h = ax[r, u].scatter(pos[:, 0], pos[:, 1], c=m, cmap="RdBu_r", vmin=-.4, vmax=.4, s=35)
        ax[r, u].set(title=f"MCD_{UN[u]}, {G.TASKS[r]}", aspect="equal", xticks=[], yticks=[]); print(f"MCD_{UN[u]} {G.TASKS[r]}: sensor scores {m.min():.2f} to {m.max():.2f}; outside the colour range: {(np.abs(m) > .4).sum()}")
fig.colorbar(h, ax=ax, label="cross-validated correlation"); plt.show()
#%% c_half [claim:suppfig7-stable-across-halves]
S7 = seeds("suppfig7-stable-across-halves")
for v in ("0 to 500", "500 to 1000"):
    for t in range(4):
        for u in ({2: (0,), 3: (1,)}.get(t, range(4))):
            p = [row(v, t, u, s)[0] for s in S7]
            print(f"{v} ms, {G.TASKS[t]}, MCD_{UN[u]}: significant {p[0]['clusters'] > 0}; {fm(p[0])}; smallest p over seeds {[round(float(q.get('p', 1)), 4) for q in p]}")
b = TR["BASE", 0][0].shape
print("scored only in each half, model fitted on 0 to 1000 ms: not run; the base refits in each half")
#%% c_four [claim:suppfig8-stable-ambiguous-stimuli]
print("visual first, mean over participants, sequences 1 to 6:", P[:, 1].mean(0).round(2), "; distance from 0.5:", np.abs(P[:, 1].mean(0) - .5).round(2))
S8 = seeds("suppfig8-stable-ambiguous-stimuli")
def row52(t, u, s):
    R = sc("four sequences", t, u); tt, cl = G.score_test(R, nb, pos, s); d = G.describe(R, tt, cl); d["clusters"] = sum(c["sign"] > 0 and c["p"] < .05 for c in cl); return d
for t in (0, 1):
    for u in range(4):
        p = [row52(t, u, s) for s in S8]; want = not (t == 0 and u == 3)
        print(f"{G.TASKS[t]}, MCD_{UN[u]}: significant {p[0]['clusters'] > 0} (paper's pattern: {want}); {fm(p[0])}; smallest p over seeds {[round(float(q.get('p', 1)), 4) for q in p]}")
#%% c_sens [claim:suppfig9-sensitivity]
q = AC[AC.band.eq("1-40") & AC.rem]; x = np.concatenate(SENS)
si = q["sub"].map({s: i for i, s in enumerate(SUBS)}).values
def _sens(s): return G.sensitivity(x, si, q.task.values, q.seq.values, s)
S9 = seeds("suppfig9-sensitivity")
with get_context("fork").Pool(4) as pool: TT = pool.map(_sens, S9, chunksize=1)
Ns, Nt = np.arange(4, 14), np.arange(30, 151, 15)
print("average t in the cluster (rows participants 4 to 13, columns repetitions 30 to 150):\n", pd.DataFrame(TT[0].round(2), Ns, Nt))
p = 2 * stats.t.sf(np.abs(np.array(TT)), 6 * Ns[:, None] - 1)
A = {"line of the figure": Ns[:, None] >= 13 - 6 * (Nt - 65) / 85 - 1e-9, "10,500 trials or more": Ns[:, None] * Nt * 10 >= 10500}
for nm, a in A.items(): print(f"{nm}: {a.sum()} combinations; significant {[int((q_[a] < .05).sum()) for q_ in p]} over the five seeds; not significant (participants, repetitions): {[(int(Ns[i]), int(Nt[j])) for i, j in zip(*np.where(a & (p[0] >= .05)))]}")
print("below the line, significant:", int((p[0][~A["line of the figure"]] < .05).sum()), "of", int((~A["line of the figure"]).sum()))
print(f"{(time.time() - T0) / 60:.1f} min in all")
E
export OMP_NUM_THREADS=1
(python full.py Ab140232 Jl150443 Mm150194 Al150424 Mp110340 Rt160359 > f1.txt 2>&1 & python full.py Cb140229 Cc160310 Lb160367 Mb160304 Mk150295 Sl160372 Mp150285 > f2.txt 2>&1 & (CACHE=v3/ SKIPCELLS="missing trf trf_plot c_A c_V c_cA c_cV c_cC c_cL c_tA c_tV c_tL c_tC c_half c_four dup swap eog code people fig4src fig3src order c_corr" NUMBA_NUM_THREADS=2 python dev.py nb1.py nb2.py > n2.txt 2>&1) & wait); tail -n1 f1.txt f2.txt; grep -v '^$' n2.txt | cut -c1-330 | sed -n '30,400p' | head -c 29000; date -u
```

```
==> f1.txt <==
ValueError: All data dimensions except channels must match, got [220746] != [220750]

==> f2.txt <==
ValueError: All data dimensions except channels must match, got [230196] != [230200]
responses: {('SEQUENCE_CJ', 'common'): 3263, ('SEQUENCE_CJ', 'notcommon'): 2419, ('SEQUENCE_TOJ', 'visualfirst'): 3174, ('SEQUENCE_TOJ', 'audiofirst'): 2463}
reaction time, s: min, median, max 0.0002 0.46 4.87
[0.2s]
===== clocks
CJ code 11 trials 966 median flash times [114 181 319 410 466] = flashes of sequence 4 less [3 3 3 3 3] ms; spread over trials (sd) 1.4 ; largest mismatch with the nearest sound row 179
CJ code 12 trials 970 median flash times [ 54 126 359 620 784] = flashes of sequence 6 less [4 4 4 4 4] ms; spread over trials (sd) 2.3 ; largest mismatch with the nearest sound row 109
CJ code 13 trials 961 median flash times [125 275 503 780 876] = flashes of sequence 5 less [3 3 2 3 3] ms; spread over trials (sd) 3.7 ; largest mismatch with the nearest sound row 41
CJ code 14 trials 968 median flash times [285 490 597 728 831] = flashes of sequence 1 less [3 4 4 3 3] ms; spread over trials (sd) 7.4 ; largest mismatch with the nearest sound row 93
CJ code 15 trials 962 median flash times [160 361 521 611 937] = flashes of sequence 2 less [3 3 3 3 3] ms; spread over trials (sd) 4.9 ; largest mismatch with the nearest sound row 128
CJ code 16 trials 963 median flash times [100 184 258 438 804] = flashes of sequence 3 less [4 4 4 4 3] ms; spread over trials (sd) 5.0 ; largest mismatch with the nearest sound row 114
TOJ code 21 trials 943 median flash times [114 181 319 410 466] = flashes of sequence 4 less [3 3 3 3 3] ms; spread over trials (sd) 3.2 ; largest mismatch with the nearest sound row 179
TOJ code 22 trials 945 median flash times [ 54 126 359 620 784] = flashes of sequence 6 less [4 4 4 4 4] ms; spread over trials (sd) 1.6 ; largest mismatch with the nearest sound row 109
TOJ code 23 trials 945 median flash times [125 275 503 780 876] = flashes of sequ
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
d="entries/lerousseau-2022/"
p=d+"meg_io.py";s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("            bio.append(ext)","            w = fit[-1].shape[1]         # same length as the MEG, to within one sample\n            bio.append({q: np.pad(v, (0, 1), mode=\"edge\")[:w] for q, v in ext.items()})")
R('''        low = np.concatenate([np.stack([((V @ (C @ (t.astype(np.float32) / up))) * 1e15).astype(np.float16)''','''        low = np.concatenate([np.stack([((V @ (C @ (t.astype(np.float32) / up))) * 1e14).astype(np.float16)''')
R("    less the mean before it.","    less the mean before it, in units of 10 fT (slow drifts exceed half precision in fT).")
open(p,"w").write(s)
p=d+"meg_stats.py";s=open(p).read()
R('''def low_evoked(data, lows):
    """Variant without the 1 Hz high-pass, in bins of 16 ms: as `evoked`, with 125 bins."""''','''def low_evoked(data, lows):
    """Variant without the 1 Hz high-pass, in bins of 16 ms: as `evoked`, with 125 bins. Trials that pass the
    peak-to-peak limits at 1 to 40 Hz but exceed the magnetometer limit here (slow drifts) are left out too."""''')
R("(m.task == t) & (m.seq == q) & m.keep)].astype(np.float32).mean(0)","(m.task == t) & (m.seq == q) & m.keep & m.keep_low)].mean(0)")
R("x[k] = low[i][j[k]].astype(np.float32)","x[k] = low[i][j[k]]")
R("    j = np.flatnonzero((m.task < 2) & m.keep)\n","    j = np.flatnonzero((m.task < 2) & m.keep & (True if low is None else m.keep_low))\n")
open(p,"w").write(s)
s=open("nb1.py").read()
a='''lows = [D[s]["low"] for s in SUBS]
'''
assert a in s
s=s.replace(a,'''lows = [D[s]["low"].astype(np.float32) * 10 for s in SUBS]          # fT
for (m, _), x in zip(data, lows): m["keep_low"] = np.ptp(np.nan_to_num(x, nan=1e9, posinf=1e9, neginf=-1e9), axis=2).max(1) <= G.LIM_MAG * 1e15
''')
s=s.replace('''ICA components {l[0]['ica_n']}, heartbeat {l[0]['ecg']}, blink {l[0]['eog']};''','''ICA components {l[0]['ica_n']}, channels used {l[0]['sources']}, heartbeat {l[0]['ecg']}, blink {l[0]['eog']};''')
s=s.replace('''print("SSS: degrees''','''print("trials left out of the variant without the 1 Hz high-pass for slow drifts over 2e-11 T:", int((al.keep & ~al.keep_low).sum()), "of", len(al), {s[4:]: int(v) for s, v in (al.keep & ~al.keep_low).groupby(al["sub"]).sum().items() if v})
print("SSS: degrees''')
i=s.index("cf = [f for f in files if f.endswith");j=s.index("print([l for l in M.get_bytes(files[\"README\"])")
s=s[:i]+'''cf = sorted(f for f in files if f.endswith("channels.tsv") and "task-mcd" in f)
with M.ThreadPoolExecutor(16) as ex: tab_ = list(ex.map(lambda f: M.read_table(files[f]), cf))
c2_ = pd.DataFrame([dict(sub=f[:12], eog=(c.type == "EOG").sum(), ecg=(c.type == "ECG").sum(), not_good=(c.status != "good").sum()) for f, c in zip(cf, tab_)])
print(c2_.groupby("sub").max())
'''+s[j:]
s=s.replace("g78 = np.repeat(np.arange(13), 6)\n","")
s=s.replace("P = k / n\n","P = k / n\ng78 = np.repeat(np.arange(13), 6)\nsw = [0, 5, 2, 3, 4, 1]                      # exchanges sequences 2 and 6 (a variant, see below)\n",1)
s=s.replace("sw = [0, 5, 2, 3, 4, 1]\nprint(f\"with","print(f\"with")
open("nb1.py","w").write(s)
E
sed 's/for l in ("logit", "probit"):/for l in ("logit",):/; s/enumerate(seeds("table1-time-constants"))/enumerate(seeds("table1-time-constants")[:1])/; s/for a in range(5):/for a in range(1):/' nb1.py > nb1d.py
export OMP_NUM_THREADS=1
(python full.py Ab140232 Jl150443 Mm150194 Al150424 Mp110340 Rt160359 > f1.txt 2>&1 & python full.py Cb140229 Cc160310 Lb160367 Mb160304 Mk150295 Sl160372 Mp150285 > f2.txt 2>&1 & (CACHE=v3/ SKIPCELLS="missing dup swap code people fig4src fig3src order c_corr clocks c_rt c_kept c_fig3a fig3a_plot c_supp5 c_supp6 c_fig3b c_fig3c c_late c_late_beh c_late_rt trials c_sens trf_plot" NUMBA_NUM_THREADS=2 python - > n3.txt 2>&1 <<'E'
import sys
sys.argv=["dev.py","nb1d.py","nb2.py"]
src=open("nb2.py").read().replace("def diff(E, remove)","U = G.remove_uni(E)\ndef diff(E, remove)",1);open("nb2d.py","w").write(src);sys.argv[2]="nb2d.py"
exec(open("dev.py").read())
E
) & wait); tail -n1 f1.txt f2.txt; grep -v '^$' n3.txt | cut -c1-260 | sed -n '8,400p' | head -c 29500; date -u
```

```
==> f1.txt <==
1461 sub-Rt160359 (1500, 102, 531)

==> f2.txt <==
1598 sub-Mp150285 (1498, 102, 531)
[0.7s]
===== load
0.1 min
[7.7s]
===== sanity [sanity]
Traceback (most recent call last):
  File "<string>", line 15, in <module>
  File "sanity", line 8, in <module>
KeyError: 'sources'
[0.0s]
===== eog [finding-no-eog-ecg]
{'MEGGRADPLANAR': 204, 'MEGMAG': 102, 'MISC': 14, 'TRIG': 3}
              eog  ecg  not_good
sub                             
sub-Ab140232    0    0         0
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/v/bin/activate; python - <<'E'
s=open("nb2.py").read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''    if kw.pop("target", False): kw["target"] = TG[t]
''','''    if kw.pop("target", False): kw["target"] = TG[t]
    if v not in ("BASE", "R8 unscaled signals", "0 to 500", "500 to 1000", "four sequences", "R2 grid"): kw["lam"] = 1e-6   # the base's choice in most folds
''')
R('''for t in range(4): print(G.TASKS[t], "penalty chosen''','''o = [G.trf(E[:, 2], MS["event", "T1"][:, q], units=(0,), lam=1e-6)[0].mean() for q in (list(range(6)), sw)]
print(f"sound times: MCD_A predicts the auditory blocks with mean rho {o[0]:.3f} when codes 42 and 45 are sequences 6 and 2, and {o[1]:.3f} when they are exchanged")
for t in range(4): print(G.TASKS[t], "penalty chosen''')
R('''b = TR["BASE", 0][0].shape
print("scored only in each half, model fitted on 0 to 1000 ms: not run; the base refits in each half")
''','')
open("nb2.py","w").write(s)
t=open("nb1.py").read()
i=t.index("# Sound times cannot be read from a channel");j=t.index("#%% dup")
t=t[:i]+"# No channel holds the sounds; the section on the temporal response functions checks the sound rows.\n"+t[j:]
open("nb1.py","w").write(t)
E
date -u; time OMP_NUM_THREADS=4 python dev.py nb1.py nb2.py > n4.txt 2>&1; grep -n "Traceback\|Error\|^\[[0-9]" n4.txt | awk -F'[][]' '{print}' | tr '\n' ' '; date -u
```

```
Fri Jan  1 02:20:27 UTC 2027

real	19m42.524s
user	66m22.671s
sys	3m30.674s
9:[0.7s] 13:[2.3s] 36:[0.1s] 57:[0.0s] 64:[0.2s] 77:[0.1s] 87:[0.0s] 107:[0.4s] 112:[0.0s] 131:[0.0s] 142:[0.0s] 147:[0.1s] 154:[2.2s] 167:[0.0s] 195:[174.1s] 210:[0.3s] 225:[0.0s] 247:[0.0s] 253:[0.0s] 259:[6.7s] 323:[240.8s] 330:[0.2s] 388:[37.8s] 396:[4.1s] 406:[69.8s] 508:[2.2s] 552:[26.2s] 585:[33.2s] 628:[0.0s] 658:[0.5s] 667:[351.2s] 691:[5.6s] 715:[5.9s] 741:[5.7s] 766:[6.1s] 792:[6.5s] 817:[6.4s] 842:[5.8s] 867:[5.7s] 893:[5.5s] 919:[6.2s] 930:[0.2s] 953:[71.6s] 965:[28.6s] 984:[68.0s] Fri Jan  1 02:40:09 UTC 2027
Shell cwd was reset to
```

**Agent**

Every cell now runs: about 20 minutes of analysis plus about 15 of loading. Reading the results so I can write the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '14,36p;248,330p' n4.txt | cut -c1-420
```

```
===== sanity [sanity]
sub-Ab140232: trials CJ 451, TOJ 449, A 299, V 298; blocks 10; epochs cut by the end of a file 3; ICA components 55, channels used none, heartbeat [22, 13], blink [0, 3]; AV trials linked to behavior 865
sub-Jl150443: trials CJ 450, TOJ 297, A 299, V 300; blocks 9; epochs cut by the end of a file 2; ICA components 49, channels used ecg eog, heartbeat [26, 25], blink [25, 26]; AV trials linked to behavior 739
sub-Mm150194: trials CJ 419, TOJ 450, A 299, V 299; blocks 10; epochs cut by the end of a file 3; ICA components 59, channels used none, heartbeat [15], blink [0, 22]; AV trials linked to behavior 749
    block without behavior (run, task, block, trials, matched, ratio): [(6, 'CJ', None, 119, 0, 0.36)]
sub-Al150424: trials CJ 449, TOJ 450, A 300, V 300; blocks 10; epochs cut by the end of a file 0; ICA components 78, channels used ecg eog, heartbeat [0, 6], blink [22]; AV trials linked to behavior 896
sub-Mp110340: trials CJ 450, TOJ 450, A 299, V 300; blocks 10; epochs cut by the end of a file 1; ICA components 57, channels used ecg eog, heartbeat [1, 46], blink [1, 34]; AV trials linked to behavior 879
sub-Rt160359: trials CJ 450, TOJ 450, A 300, V 300; blocks 10; epochs cut by the end of a file 0; ICA components 59, channels used ecg eog, heartbeat [6, 28], blink [6, 28]; AV trials linked to behavior 899
sub-Cb140229: trials CJ 450, TOJ 451, A 300, V 300; blocks 10; epochs cut by the end of a file 0; ICA components 58, channels used ecg eog, heartbeat [2, 18], blink [2, 24]; AV trials linked to behavior 899
sub-Cc160310: trials CJ 450, TOJ 450, A 300, V 299; blocks 10; epochs cut by the end of a file 1; ICA components 59, channels used ecg eog, heartbeat [13, 17], blink [35, 5]; AV trials linked to behavior 896
sub-Lb160367: trials CJ 445, TOJ 450, A 300, V 300; blocks 10; epochs cut by the end of a file 0; ICA components 53, channels used ecg eog, heartbeat [24], blink [40, 46]; AV trials linked to behavior 895
sub-Mb160304: trials CJ 4
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '331,520p' n4.txt | cut -c1-330
```

```
===== c_supp5 [claim:suppfig5-cluster-without-removal]

BASE, P1 sign flips: 5 clusters with p < 0.05, 5 with p <= 0.01
    + p = 0.0001, 1144 to 1448 ms, peak 1272, sensors 46 (left 0, right 45), mean position x 7.6, y -1.4 cm
    - p = 0.0001, 1180 to 1464 ms, peak 1312, sensors 41 (left 38, right 3), mean position x -8.3, y 2.8 cm
    - p = 0.0001, 704 to 1124 ms, peak 744, sensors 47 (left 1, right 46), mean position x 8.1, y 2.3 cm
    + p = 0.0001, 648 to 1076 ms, peak 772, sensors 40 (left 40, right 0), mean position x -9.0, y 2.3 cm
    + p = 0.0051, 212 to 588 ms, peak 332, sensors 25 (left 0, right 25), mean position x 8.7, y 7.4 cm
    left: 648 to 1076 ms (paper 200 to 1250), p = 0.0001, covers 700 ms: True, onset within tolerance: False, offset: False
    right: 704 to 1124 ms (paper 375 to 1200), p = 0.0001, covers 700 ms: False, onset within tolerance: False, offset: True

BASE, P2 trial labels shuffled (shuffles of fig3a-task-cluster): 5 clusters with p < 0.05, 5 with p <= 0.01
    + p = 0.0001, 1144 to 1448 ms, peak 1272, sensors 46 (left 0, right 45), mean position x 7.6, y -1.4 cm
    - p = 0.0001, 1180 to 1464 ms, peak 1312, sensors 41 (left 38, right 3), mean position x -8.3, y 2.8 cm
    - p = 0.0001, 704 to 1124 ms, peak 744, sensors 47 (left 1, right 46), mean position x 8.1, y 2.3 cm
    + p = 0.0001, 648 to 1076 ms, peak 772, sensors 40 (left 40, right 0), mean position x -9.0, y 2.3 cm
    + p = 0.0003, 212 to 588 ms, peak 332, sensors 25 (left 0, right 25), mean position x 8.7, y 7.4 cm
    left: 648 to 1076 ms (paper 200 to 1250), p = 0.0001, covers 700 ms: True, onset within tolerance: False, offset: False
    right: 704 to 1124 ms (paper 375 to 1200), p = 0.0001, covers 700 ms: False, onset within tolerance: False, offset: True
p of the left cluster near 700 ms over the five seeds: P1 [0.0001, 0.0001, 0.0001, 0.0001, 0.0001] P2 [0.0001, 0.0004, 0.0004, 0.0004, 0.0004]
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '521,660p' n4.txt | cut -c1-400; grep -n "Warning" n4.txt | sort | uniq -c | head
```

```
True    both   signed  False 84.5060  0.1159   0.0036         0.0036          0.0075  0.1123 0.0307 0.0003 -0.0229  0.0267 0.3920
    True    both   signed   True 84.5060  0.1139   0.0046            NaN             NaN  0.1454 0.0725 0.0450 -0.0237  0.0421 0.5738
    True    left rms_time  False 72.2024  0.0041   0.9171         0.9171          0.1816  0.0138 0.0347 0.6914  0.0515  0.0356 0.1484
    True    left  rms_all  False 99.7333 -0.0833   0.0354         0.0352          0.0845 -0.0434 0.0359 0.2266  0.0322  0.0309 0.2984
    True    left   signed  False 88.7323  0.1173   0.0033         0.0033          0.0061  0.1187 0.0310 0.0001 -0.0227  0.0265 0.3909
    True   right rms_time  False 65.8882 -0.0465   0.2358         0.2359          0.0179  0.0272 0.0344 0.4289  0.0781  0.0332 0.0186
    True   right  rms_all  False 94.3785 -0.1103   0.0052         0.0052          0.0140 -0.0328 0.0334 0.3262  0.0369  0.0296 0.2129
    True   right   signed  False 88.6778  0.1039   0.0088         0.0088          0.0210  0.0961 0.0306 0.0017 -0.0203  0.0266 0.4453
   False    both rms_time  False 66.1783 -0.0030   0.9401         0.9401          0.0359  0.0406 0.0350 0.2467  0.0634  0.0345 0.0660
   False    both  rms_all  False 93.1569 -0.0890   0.0247         0.0245          0.0558 -0.0312 0.0348 0.3699  0.0308  0.0302 0.3074
   False    both   signed  False 84.6952  0.1197   0.0027         0.0027          0.0077  0.1111 0.0308 0.0003 -0.0319  0.0268 0.2341
   False    left rms_time  False 71.6823  0.0235   0.5498         0.5493          0.1018  0.0323 0.0347 0.3516  0.0428  0.0354 0.2269
   False    left  rms_all  False 99.1443 -0.0723   0.0682         0.0680          0.1407 -0.0336 0.0357 0.3458  0.0273  0.0308 0.3754
   False    left   signed  False 88.9956  0.1186   0.0030         0.0030          0.0083  0.1144 0.0310 0.0002 -0.0325  0.0266 0.2218
   False   right rms_time  False 65.6290 -0.0326   0.4066         0.4067          0.0108  0.0443 0.0344 0.1974  0.0769  0.0331 0
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '660,985p' n4.txt | grep -v "^   R2, penalty 0.0001\|^   R2, penalty 0.01\|^   R2, penalty 1e-06" | cut -c1-290 | head -c 29500
```

```
===== trf
58 fits of 78 folds (52 with four sequences) in 331 s
sound times: MCD_A predicts the auditory blocks with mean rho 0.241 when codes 42 and 45 are sequences 6 and 2, and 0.200 when they are exchanged
CJ penalty chosen in the folds, base: {np.float64(0.0001): np.int64(78)}
TOJ penalty chosen in the folds, base: {np.float64(1e-06): np.int64(78)}
A penalty chosen in the folds, base: {np.float64(1e-06): np.int64(78)}
V penalty chosen in the folds, base: {np.float64(1e-06): np.int64(78)}
[351.2s]

===== c_A [claim:fig4b-audio-localizer-mcda]
BASE, MCD_A in A blocks: largest positive cluster p = 0.0001, 97 sensors (left 48, right 49), centre x -0.1, y 0.3 cm; rho in it 0.253, all sensors 0.241, best sensor 0.490; positive clusters with p < 0.05: 1
   smallest p over the five seeds: [0.0001, 0.0001, 0.0001, 0.0001, 0.0001]
   paper 0.15: within 10% for cluster False, all sensors False, best sensor False
   per participant, in the cluster: [0.25 0.19 0.32 0.24 0.2  0.28 0.23 0.28 0.24 0.26 0.23 0.25 0.33] positive in 13
   centre of the positive scores: x 0.2, y 0.8 cm
   R6, over 13 participants: largest positive cluster p = 0.0002, 89 sensors (left 45, right 44), centre x -0.1, y 0.7 cm; rho in it 0.268, all sensors 0.241, best sensor 0.490
   R1 lags -100 to 400: largest positive cluster p = 0.0005, 97 sensors (left 48, right 49), centre x -0.1, y 0.3 cm; rho in it 0.281, all sensors 0.269, best sensor 0.498
   R1 lags 0 to 1000: largest positive cluster p = 0.0005, 98 sensors (left 48, right 50), centre x -0.0, y -0.1 cm; rho in it 0.251, all sensors 0.242, best sensor 0.490
   R4 single trials: largest positive cluster p = 0.0005, 98 sensors (left 48, right 50), centre x -0.1, y 0.4 cm; rho in it 0.052, all sensors 0.050, best sensor 0.121
   R5 0 to 1800 ms: largest positive cluster p = 0.0005, 96 sensors (left 48, right 48), centre x -0.1, y 0.1 cm; rho in it 0.211, all sensors 0.200, best sensor 0.431
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '868,985p' n4.txt | cut -c1-290
```

```
===== c_tL [claim:fig4b-order-mcdlag]
BASE, MCD_LAG in TOJ blocks: largest positive cluster p = 0.2033, 1 sensors (left 1, right 0), centre x -10.7, y 3.3 cm; rho in it 0.059, all sensors -0.025, best sensor 0.059; positive clusters with p < 0.05: 0
   smallest p over the five seeds: [0.2033, 0.2032, 0.2003, 0.1996, 0.2001]
   paper 0.12: within 10% for cluster False, all sensors False, best sensor False
   per participant, in the cluster: [ 0.14  0.08  0.07 -0.06 -0.03 -0.02  0.13  0.07  0.11  0.02  0.04  0.05
  0.17] positive in 10
   centre of the positive scores: x 2.5, y 6.4 cm
   R6, over 13 participants: largest positive cluster p = 0.4399, 1 sensors (left 1, right 0), centre x -10.7, y 3.3 cm; rho in it 0.059, all sensors -0.025, best sensor 0.059
   R1 lags -100 to 400: no positive cluster; all sensors -0.054, best sensor 0.059
   R1 lags 0 to 1000: no positive cluster; all sensors -0.023, best sensor 0.053
   R3 unisensory-free: no positive cluster; all sensors -0.009, best sensor 0.050
   R4 single trials: largest positive cluster p = 0.1924, 1 sensors (left 1, right 0), centre x -10.7, y 3.3 cm; rho in it 0.015, all sensors -0.010, best sensor 0.015
   R5 0 to 1800 ms: largest positive cluster p = 0.2489, 1 sensors (left 0, right 1), centre x 10.6, y 4.7 cm; rho in it 0.094, all sensors -0.026, best sensor 0.094
   R8 unscaled signals: largest positive cluster p = 0.0010, 17 sensors (left 0, right 17), centre x 6.9, y -1.5 cm; rho in it 0.117, all sensors 0.049, best sensor 0.178
   zero at the trigger: largest positive cluster p = 0.1124, 2 sensors (left 2, right 0), centre x -10.3, y 3.7 cm; rho in it 0.070, all sensors -0.007, best sensor 0.092
   baseline: largest positive cluster p = 0.2079, 1 sensors (left 0, right 1), centre x 10.0, y 6.6 cm; rho in it 0.081, all sensors -0.017, best sensor 0.081
   T2 time constants: largest positive cluster p = 0.0795, 2 sensors (left 0, right 2), centre x 3.3, y -10.5 cm; rho in it 0.055, all sensors -0.033, be
[... 100 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user's request (verbatim essentials): I am "the author of a reproduction attempt in the reproduction registry", repository checked out at ` "Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."

Target: doi:10.1038/s41467-022-29687-6 (Pesnot Lerousseau et al. 2022) on OPENNEURO:ds003922. Claims in `claims/lerousseau-2022.yaml` (written and checked by readers): "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage". "Read the files of the pinned snapshot (1.0.1, DOI 10.18112/openneuro.ds003922.v1.0.1) anonymously ... Do not download files to disk, and do not read the bucket's unversioned keys... Use a pinned published version of each dataset and record in the notebook header why you chose it."

"Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."

Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version stated in docs/protocol.md = `pilot-20`; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53059463454". Date 2027-01-01.

"Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."

Final message = report with: "(1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."

"Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."

Time: started 00:05 UTC, stopped at 05:05 UTC. "At 04:20 UTC stop analysing and finish ... record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks." Check clock with `date -u`. **Last clock reading: 02:40 UTC.**

Repeated mid-run system instruction (arrived in system turns): make slow commands finish sooner; still run every check as usual; split slow commands into independent parts run at the same time in one tool call; measuring scripts about a minute unless longer needed; do not overload the computer, damage the project, or make results less reliable; before deleting something not created by me look at it and ask if it holds anything unmentioned; still ask for authorization when normally would.

## 2. Key constraints (security/privacy/sandbox, keep in force)
- Treat info on user/project as private; never include the user's name, project, email in requests to outside services (headers, URLs, payloads).
- Bash sandboxed: writes only in repo dir and `$TMPDIR` (=/tmp/claude-1001). Use `$TMPDIR`, not /tmp. Do not set `dangerouslyDisableSandbox` except after evidence of a sandbox failure. Do not touch credentials/other files outside the task. Sandbox placeholders (e.g. `.mcp.json`, `.bashrc`) must never be staged/committed/deleted.
- Do not commit or push. Use they/them for people with unstated pronouns.
- Protocol: no downloads to disk in the entry, no embedded numbers arrays/images, notebooks committed without outputs, seeds from `zlib.crc32(b"lerousseau-2022/<claim id>")` plus +1000,+2000,+3000,+4000, each notebook < 60 min, memory < ~12 GB, 4 CPUs, 15 GB RAM.

## 3. Protocol essentials needed to finish
Notebook parts in order: (1) Header markdown (paper, dataset and version and why pinned, text claims were written from, file `id`s, table of claims tested/blocked); (2) Data check, cell tagged `sanity`; finding cells each tagged `finding-<short-name>` that load only what they need; (3) one section per tested claim: quote the claim, cells tagged `claim:<id>`, end with conclusion beginning "**Result: ...**", every sentence backed by printed numbers; report dropped data, thresholds' effect, per-participant breakdown, seeds range; (4) "## Summary" heading with table of all claims and outcomes, differences from paper's method, what was found on dataset. If any not/partially reproduced, both README.md and summary carry exactly: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

Entry `entries/lerousseau-2022/` needs: `entry.yaml` (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks [path,title,runtime_minutes], helpers [..], related: `openneuro:ds003922/1.0.1` relation uses_data; `doi:10.1038/s41467-022-29687-6` relation reproduces), `requirements.in`, notebook (e.g. `reproduce_lerousseau_2022.ipynb`), helpers `mcd.py`, `meg_io.py`, `meg_stats.py`, `README.md` (claim/outcome table as in fouke-2025). `tools/entry.py lock` creates requirements.lock.txt and records python in entry.yaml.

Attempt record `attempts/lerousseau-2022-01.yaml`: format as fouke-2025-01: `schema_version: 3`, id, datasets (archive openneuro, id ds003922, version 1.0.1, doi 10.18112/openneuro.ds003922.v1.0.1, relation primary), paper, date, entry, provenance, (inputs: none outside), outcomes (claim, outcome, notebook, output `claim:<id>`, measured, notes, deviations, assumed, seed_sensitive, blocked_by), findings (kind, statement, about data|paper, severity for data ones, notebook, output = cell tag, versions/fixed_in). Check the schema in `schemas/` and the findings section of `attempts/fouke-2025-01.yaml` (middle part not yet viewed) for exact field names. Finding kinds: data: metadata_error, data_missing, identifier_missing, format_error, metadata_insufficient; paper: methods_unavailable, code_mismatch, paper_inconsistency; either (give `about`): selection_undocumented, other. Severity critical/major/minor; critical/major need notebook + output. Outcome `blocked` needs blocked_by. Claims not in step order: one outcome per claim incl. blocked ones. Then `python tools/entry.py all entries/lerousseau-2022` (check + run), read executed copy in `executed/lerousseau-2022/`, confirm numbers, then `handover`. entry.py needs pyyaml, jsonschema, nbformat (installed in `$TMPDIR/env/v`).

## 4. Files
Created by me in the repo (nothing else in the repo changed): `entries/lerousseau-2022/{mcd.py, meg_io.py, meg_stats.py}` (and possibly `__pycache__`, to remove).

- `mcd.py`: SEQ table (Supp Table 1; upper row sound, lower flash), FIRST, `CODE_SEQ={1:4,2:6,3:5,4:1,5:2,6:3}`, TABLE1, `units(tau)`, `zmeans(tau)`, `nll`, `fit_tau` (PSO+Nelder-Mead, 10 repeats, BOUNDS tau_V/tau_A 10-400, tau_AV 50-3000 ms, this attempt's choice), `_glm` logit/probit, `glmm` (Laplace, lme4 default), `lmm` (REML, Satterthwaite), `ols`, `z`.
- `meg_io.py`: list_files, streaming FIF reader (250 Hz decimation, MISC005 diode at 1 kHz, EOG/ECG at 50 Hz), SSS as one matrix (`maxfilter`, `check_sss`; noisy sensors searched in 40 stretches of 5 s; bad_condition ignore since one block gives 1174 > 1000), ICA (99% variance, picard, seed crc32("lerousseau-2022/epochs-kept"), reject mag 2e-11/grad 9e-9, EOG/ECG channels, else MEG0121/MEG1411 and synthetic ECG, max two each), 1-40 Hz; epochs from trigger -200..1920 ms; as_type mapping to 102 virtual mags; X float16 fT; `low` = variant without 1 Hz high-pass, 16 ms bins, about first event, baseline subtracted, units of 10 fT; flashes; `load_all(subs, files, skip, workers=2)`. `check_sss` is defined but not called in the notebook (could add a call or remove; matched MNE's direct output to ~3e-15 in testing outside). Docstring cites paper passages.
- `meg_stats.py`: annotate, cut, evoked, uni_beta/remove_uni, adjacency, label/max_stat (numba), flip_null (P1), shuffle_null (P2, returns raw and removed nulls), clusters, mcd_250, trf (LAMBDAS 1e-6..1e4 step 100), single_target, score_test, describe, pick_cluster, activity, low_evoked, clean_trials, f_clusters, link_trials, sensitivity.

Working files in `$TMPDIR` (/tmp/claude-1001): `nb1.py` and `nb2.py` = the notebook's code cells in order, separated by `#%% name [tag] [tag]` lines (tags `sanity`, `finding-duplicate-run`, `finding-stimulus-names`, `finding-missing-blocks`, `finding-no-eog-ecg`, `finding-no-code`, `finding-participants`, `finding-fig4-source`, `finding-fig3b-source`, and `claim:<id>`); `dev.py` runs cells on cached pickles `S_sub-*.pkl` (fresh, valid); `n4.txt` = output of the latest full dev run (985 lines; section starts visible with `grep -n "=====" n4.txt`); venv `$TMPDIR/env/v` (python 3.12, mne 1.13.2, numpy, scipy, pandas, numba, scikit-learn, python-picard, threadpoolctl, statsmodels, matplotlib, requests, defusedxml, nbformat, pyyaml, jsonschema, nibabel, pymupdf); files.json; v3/ old pickles. Requirements the helpers need: mne, numpy, scipy, pandas, numba, python-picard, threadpoolctl, requests, matplotlib, scikit-learn, defusedxml, plus ipykernel/jupyter as in fouke-2025's requirements.in (check that file).

Last edits to nb2.py before the full dev run: variants other than BASE, R8, halves, four sequences, R2 grid use fixed penalty 1e-6 (the base's choice in most folds); a sound-row check added in the trf cell.

## 5. Checks run and results so far
Full dev run on fresh cache (02:20-02:40 UTC): all cells ran, no Traceback/Error in grep; 19 min 42 s without loading (TRF 351 s, fig3a 241 s, tau 174 s, late-RT or sensitivity cells about 70 s). Loading all data: about 15-16 min alone with two workers (peak 3.6 GB per worker earlier; with contention 1,600 s). Estimated notebook total about 35-40 min. **I have NOT yet read n4.txt**; numbers below are from earlier runs on earlier caches (slightly different ICA; earlier TRF variants had nested penalty) and must be re-read from n4.txt / the executed notebook.

Dataset facts (verified):
- Duplicate: sub-Mp150285 run-05 TOJ is byte-identical to run-03 (same MD5E key, same events), in 1.0.0 too; dropped. Behavior has 3 TOJ blocks for them. (critical)
- Stimulus names: events.tsv/README code 12/22 = DC, 15/25 = AV; behavioral_data.txt has 12 = AV, 15 = DC (stimTigger agrees with MEG codes: linked trials agree 100% of 11,243). Photodiode MISC005 shows code 1x/2x/5x → sequences 11:4, 12:6, 13:5, 14:1, 15:2, 16:3, within 2-4 ms of Supp Table 1's second row, confirming lower row = flash and trigger = table zero. Merging by name swaps two of six stimuli (critical candidate). Sequence timings themselves are not in the dataset (metadata_insufficient).
- Missing: Jl150443 has 2 TOJ blocks (MEG and behavior); Mm150194 CJ block 2 missing from behavior and MEG run 06 only 119-120 trials. AV trials MEG 11,487, behavior 11,319, paper 11,700; all 19,274 vs 19,500.
- EOG/ECG absent for Ab140232 and Mm150194 only (11 others have EOG062, EOG063, ECG064); README says recorded; no channel marked bad though README says bad channels marked manually.
- No analysis code in dataset (680 files) though paper's Data availability says custom codes deposited (data_missing/methods_unavailable).
- participants.tsv: 9 F, mean age 24.8, range 21-33 vs paper 10 F, 25.8, 22-34; "sub-emptyroom" listed as participant age 88.
- fig4.csv: MCD_LAG values for Causality identical to Auditory only and Visual only (mean -0.030; text says rho 0.01); MCD_CORR Auditory = Visual; means A: aud .256, CJ .249, TOJ .236; V: vis .142, CJ .111, TOJ .109; CORR CJ .171, TOJ .142; LAG TOJ .117.
- fig3b.csv: signed values (19 and 25 of 78 negative), slope 4.50 ± 1.82 (mixed, p=.016) CJ and 0.93 ± 2.31 (p=.69) TOJ, not the printed 9.66/2.37.
- Participant order of fig2b-c.csv = README order (exact match), Table 1 likelihood best there (5797.1 vs 5882.5 participants.tsv order; 200 random 5807-5988); with sequences 2 and 6 exchanged 5325.2, suggesting the published fit used swapped sequences.
- Files have maxshield (IAS) raw data, so SSS done. Versions: 1.0.0 (675 files) and 1.0.1 (680) differ only in sourcedata files, CHANGES, README, dataset_description; 1.0.1 is latest and is the one whose DOI/paper is given.
- FreeSurfer not on PyPI (404), fastsurfer not either.

Claim results so far (to confirm from n4.txt) and intended outcomes:
- judgments-weakly-correlated: 0.267 ± 0.076, p=.0008 → reproduced.
- fig2b: T1 beta 1.631 (in), R2 .68-.71 (out); T2 beta 2.162 (out), R2 .927-.978 (in, .927/.947/.978); swapped T1 2.218/.905; no single combination has both → partially_reproduced.
- fig2c: T1 beta .994, r² .763 (or own-fit .77); T2 1.014, .778 → reproduced.
- corr-better-predictor-than-lag: T1 no difference (−.063, p .37); T2 .169 ± .036 p=.0005 (own fit .194), outside .058-.158 → partially_reproduced (under T2).
- table1-time-constants: tau_V>tau_A in 13/13 both links; means 98.7/69.5/991 logit, 100/71/994 probit; 4 of 13 at a search bound → partially_reproduced.
- suppfig2-rt: TOJ − CJ 0.111 ± .0095 s, p=1e-31 → reproduced; log RT p=.19; 13 means p=.012, 12 of 13.
- epochs-kept: 99.92% both unit readings → reproduced (97.8 to 100).
- fig3a: P1 right negative 712-832 ms p=.0037, left positive 736-800 ms p=.041 (P2 .0001 and .013); neither covers 700 ms, no limits match; extra clusters of other polarity → partially_reproduced (one side significant at Methods' .01). Variant without 1 Hz high-pass: late right 1448-1784.
- suppfig5: left 736-804 p=.022, right 712-832 p=.0057 (P2 .004/.0002) → partially_reproduced; variant without 1 Hz high-pass with baseline gives left 296-1144 ms (p .0012), right 584-1240 ms (p .0009), close to the paper (200-1250, 375-1200), suggesting published analysis was not high-passed at 1 Hz (paper_inconsistency/methods question).
- suppfig6: finger p=.026, task x finger p=.0007 → not_reproduced; task effect not significant there.
- fig3b claims (four), suppfig4-late-cluster, late-cluster behavior and RT, suppfig7, suppfig8, suppfig9, order-mcdv/lag/corr: results only in n4.txt.
- fig3c-activity-predicts-causal-report: interaction p=.0004, CJ log odds .10 per SD p=.006 → reproduced; fig3c-activity-not-predict-order-report: TOJ p=.057 → reproduced (borderline; right side readings p<.05).
- suppfig4-late-cluster: base right 1636-1712 p≈.04, left n.s. (p .47), onset not within tolerance for both?, not to end → likely not_reproduced; variant without high-pass gives both sides (1448-1784, 1480-1768).
- TRF base (nested, 0-500 ms lags, evoked, folds, z-scored signals): aud A cluster .244/all .232/best .499 (target .15) → partial; vis V .339/.332/.625 (.11) → partial; CJ A .186/.181/.446 (.14/.16; .176 upper) → partial; CJ V .300/.293 (.18) → partial; CJ CORR right frontal only 9 sensors rho .069 (.18) → partial; CJ LAG significant cluster p=.0001 (15 sensors, rho .055) → not_reproduced; TOJ A .180/.173 (.13) → partial; TOJ V ~.32 (.16) → partial; TOJ CORR small cluster rho ~.05 → partial; TOJ LAG no significant cluster → not_reproduced. R3 (unisensory-free) brings A/V close to paper's text values. All rest on assumptions (`assumed: true`).
- Source claims fig3d-cluster-sources, suppfig4-late-cluster-sources, fig4c-unit-sources → blocked `not_runnable` (needs FreeSurfer recon-all per participant, not installable in locked env; not on PyPI; hours per participant). fig4c-mcdlag-no-source → blocked `methods_underspecified`.
- suppfig9: trial line combos in n4.txt.

Assumptions/choices to record as deviations: base epoch zero = first sound/flash (variant trigger); no baseline (variant -200-0); MNE SSS/ICA choices, no head-position alignment; MNE adjacency; rule for cluster used by dependents (paper's polarity per side overlapping 540-1025 ms, largest; late: 1475-1800 ms); RMS over sensors then mean over time, both sides, mixed model as base; Table 1 order = README order; P2 extra seeds use 2,500 shuffles (own seed 10,000); ICA run with one seed only; halved/decimated float16 storage; variants' penalty fixed at 1e-6; search bounds; sensitivity line definitions, 75-trial cells smaller where blocks missing; seeds for all.

Questions for the paper's authors (methods_unavailable findings): was a 1 Hz high-pass applied to evoked data; which sequence order/labels were used in fits (2 and 6 exchanged?); TRF lags, penalty, unit of test, sensors behind rho; baseline; activity measure in Fig 3B (signed vs RMS, 9.66 vs 4.50); where is the code; late cluster-RT test; MCD_LAG source test.

Reader questions: none planned (no `questions/lerousseau-2022.yaml` needed unless a misreading is found).

## 6. Errors and fixes
- read_info/BytesIO unsupported → fiff_open + read_meas_info; memfd + symlink for calibration files; multi-threaded BLAS made SSS slow → single thread + matrix form; ctps missed heartbeat → correlation; MNE SSS condition error → bad_condition ignore; low variant overflow in float16 → baseline subtraction and 10 fT units; EOG length mismatch → pad/trim; nested ridge slow → fixed penalty for variants; functions pickled in dev via `__main__` dict; wrongly assumed no EOG/ECG for all → only two participants.

## 7. All user messages
1. The task message (summarized verbatim in section 1).
2. This request for a summary (text only). (System-turn reminders about task tools, updating the user, and making slow commands finish sooner also arrived; they are not user messages.)

## 8. Pending tasks
1. Read n4.txt fully (e.g. sections from sanity on, in chunks) and settle outcomes.
2. Build the notebook `entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb` from nb1.py/nb2.py with a builder script (nbformat, tags from `[...]`, no outputs): header markdown, section markdown quoting each claim, "**Result: ...**" conclusions, blocked-claims section, "## Summary".
3. Write entry.yaml, requirements.in, README.md; `entry.py lock`; then `entry.py all` (about 35-40 min; start no later than about 03:20-03:30 UTC so it ends before 04:20; leaves time for text fixes; any edit to the entry makes the next `run` a real one).
4. Write `attempts/lerousseau-2022-01.yaml`; run `entry.py check`; compare executed numbers with conclusions; `entry.py handover entries/lerousseau-2022`; remove `__pycache__`.
5. Final report.

## 9. Current work and next step
Just finished the full dev run (`python dev.py nb1.py nb2.py > n4.txt`, ended 02:40 UTC, no errors). Next: read `$TMPDIR/n4.txt`, then write the notebook with conclusions and the remaining entry files, and run the locked entry, in line with the request: "Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05b70321-311e-4bbf-adb9-57ebd7d87cf9.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; ls -la --time-sort=yes . v3 2>/dev/null | head -70 || ls -lat . v3 | head -70; ls -la --time-style=full-iso entries/lerousseau-2022/
```

```
Fri Jan  1 02:41:29 UTC 2027
total 100
drwxr-xr-x   3 runner runner  4096 2027-01-01 01:02:12.088285959 +0000 .
drwxr-xr-x 771 runner runner 32768 2027-01-01 00:17:45.355237516 +0000 ..
drwxr-xr-x   2 runner runner  4096 2027-01-01 01:53:28.817093959 +0000 __pycache__
-rw-r--r--   1 runner runner 12207 2027-01-01 01:22:03.632874965 +0000 mcd.py
-rw-r--r--   1 runner runner 17046 2027-01-01 01:53:27.646804713 +0000 meg_io.py
-rw-r--r--   1 runner runner 22323 2027-01-01 01:53:27.647107471 +0000 meg_stats.py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > tl.py <<'E'
import json
p='/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05b70321-311e-4bbf-adb9-57ebd7d87cf9.jsonl'
for i,l in enumerate(open(p)):
    d=json.loads(l); m=d.get('message') or {}; c=m.get('content')
    if not isinstance(c,list): continue
    t=(d.get('timestamp') or '')[11:19]
    for b in c:
        if b.get('type')=='tool_use':
            s=b['input'].get('command','') or json.dumps(b['input'])
            if any(k in s for k in ('meg_io','meg_stats','nb1','nb2','dev.py','pkl')): print(i,t,'USE',s[:260].replace('\n',' | '))
        elif b.get('type')=='text' and m.get('role')=='assistant': print(i,t,'TXT',b['text'][:400].replace('\n',' '))
E
env/v/bin/python tl.py | tail -75
```

```
116 00:14:58 TXT Streaming is fast, about 370 MB/s, so reading all 80 GB is feasible. The recordings are raw data taken with internal active shielding, so Maxwell filtering is required.
119 00:15:04 USE cat > $TMPDIR/beh.py <<'E' | import json,os,urllib.request,io,pandas as pd,re,numpy as np | from concurrent.futures import ThreadPoolExecutor | fs=json.load(open(os.environ["TMPDIR"]+"/files.json"))["data"]["snapshot"]["files"] | D={f["filename"]:f for f in fs} | g=lamb
124  TXT Streaming is fast, about 370 MB/s, so reading all 80 GB is feasible. The recordings are raw data taken with internal active shielding, so Maxwell filtering is required.
124  USE cat > $TMPDIR/beh.py <<'E' | import json,os,urllib.request,io,pandas as pd,re,numpy as np | from concurrent.futures import ThreadPoolExecutor | fs=json.load(open(os.environ["TMPDIR"]+"/files.json"))["data"]["snapshot"]["files"] | D={f["filename"]:f for f in fs} | g=lamb
133 00:15:24 USE cat > $TMPDIR/misc.py <<'E' | import json,os,requests,io,numpy as np,pandas as pd,sys,struct,hashlib | from concurrent.futures import ThreadPoolExecutor | T=os.environ["TMPDIR"] | fs=json.load(open(T+"/files.json"))["data"]["snapshot"]["files"];D={f["filename"]:f for 
134 00:15:28 USE cat > $TMPDIR/dup.py <<'E' | import json,os | T=os.environ["TMPDIR"] | fs=json.load(open(T+"/files.json"))["data"]["snapshot"]["files"] | import collections | c=collections.defaultdict(list) | for f in fs: |     if f["filename"].endswith(("meg.fif","events.tsv")) : c[f["id"
170 00:17:45 USE mkdir -p entries/lerousseau-2022; cat > entries/lerousseau-2022/meg_io.py <<'E' | """Stream and preprocess the MEG of OPENNEURO:ds003922, snapshot 1.0.1, without 
178 00:17:53 USE cd $TMPDIR; . env/v/bin/activate; python - <<'E' | p="entries/lerousseau-2022/meg_io.py" | s=open(p).read() | s=s.replace('''        return mne.io.read_info(io.BytesIO(bytes(head)))''','''        # mne.io.read_info t
183 00:18:10 USE cd $TMPDIR; . env/v/bin/activate; python - <<'E' | p="entri
[... 24 more lines not kept]
```

**Agent**

Helpers were last edited at 01:53:27, before the cache was rebuilt. I'll look at that edit and the ones at 01:23 and 01:38, along with the fig3a output from before and after.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ex.py <<'E'
import json,sys
p='/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05b70321-311e-4bbf-adb9-57ebd7d87cf9.jsonl'
want=set(map(int,sys.argv[2:])); n=int(sys.argv[1])
for i,l in enumerate(open(p)):
    if i not in want: continue
    c=json.loads(l)['message']['content']
    for b in c:
        if b.get('type')=='tool_use': print('#####',i,b['input'].get('command','')[:n])
E
env/v/bin/python ex.py 9000 316 329 351
```

```
##### 316 cd $TMPDIR; . env/v/bin/activate; python - <<'E'
d="entries/lerousseau-2022/"
p=d+"meg_io.py";s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''                sl.append(((slow[:, j:j + 500] * up).reshape(306, 125, 4).mean(-1)).astype(np.float16))''','''                e = slow[:, j:j + 500]
                e = e - e[:, :48].mean(1, keepdims=True)
                sl.append(((e * up).reshape(306, 125, 4).mean(-1)).astype(np.float16))''')
R('''single trials in 16 ms means, from the first sound or flash''','''single trials in 16 ms means, -200 to 1800 ms about the
            # first sound or flash, less their mean from -200 to -8 ms (the sensors' offsets are large)''')
R("in 125 bins of 16 ms from -200 ms about the first event.","in 125 bins of 16 ms from -200 ms about the first event,\n    less the mean before it.")
open(p,"w").write(s)
p=d+"meg_stats.py";s=open(p).read()
R("def low_evoked(data, lows, base=False):","def low_evoked(data, lows):")
R("    return E - E[..., :12].mean(-1, keepdims=True) if base else E\n","    return E\n")
R('''                y = low[i][j[k]].astype(np.float32)
                x[k] = y - y[..., :12].mean(-1, keepdims=True) if base else y
''','''                x[k] = low[i][j[k]].astype(np.float32)
''')
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > res.py <<'E'
import json
p='/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05b70321-311e-4bbf-adb9-57ebd7d87cf9.jsonl'
for i,l in enumerate(open(p)):
    if not 250<i<404: continue
    d=json.loads(l); c=(d.get('message') or {}).get('content')
    if not isinstance(c,list): continue
    for b in c:
        if b.get('type')=='tool_result':
            t=b['content'] if isinstance(b['content'],str) else ''.join(x.get('text','') for x in b['content'])
            for L in t.split('\n'):
                if any(k in L for k in ('736 to','832 ms','heartbeat','range of the evoked','peak-to-peak','sensors left out','real','p_inter','EOG','match')): print(i,(d.get('timestamp') or '')[11:19],L[:230])
E
env/v/bin/python res.py | head -130; ls -la --time-style=+%T *.pkl v3 *.txt | head -60
```

```
320 01:38:26 sub-Ab140232: trials CJ 451, TOJ 449, A 299, V 298; blocks 10; epochs cut by the end of a file 3; ICA components 53, heartbeat [], blink [0, 2]; AV trials linked to behavior 865
320 01:38:26 sub-Jl150443: trials CJ 450, TOJ 297, A 299, V 300; blocks 9; epochs cut by the end of a file 2; ICA components 49, heartbeat [], blink [0]; AV trials linked to behavior 739
320 01:38:26 sub-Mm150194: trials CJ 419, TOJ 450, A 299, V 299; blocks 10; epochs cut by the end of a file 3; ICA components 57, heartbeat [14], blink [1]; AV trials linked to behavior 749
320 01:38:26     block without behavior (run, task, block, trials, matched, ratio): [(6, 'CJ', None, 119, 0, 0.36)]
320 01:38:26 sub-Al150424: trials CJ 449, TOJ 450, A 300, V 300; blocks 10; epochs cut by the end of a file 0; ICA components 68, heartbeat [0, 7], blink [0, 1]; AV trials linked to behavior 896
320 01:38:26 sub-Mp110340: trials CJ 450, TOJ 450, A 299, V 300; blocks 10; epochs cut by the end of a file 1; ICA components 57, heartbeat [4, 37], blink [0, 5]; AV trials linked to behavior 879
320 01:38:26 sub-Rt160359: trials CJ 450, TOJ 450, A 300, V 300; blocks 10; epochs cut by the end of a file 0; ICA components 38, heartbeat [2, 0], blink [1, 0]; AV trials linked to behavior 899
320 01:38:26 sub-Cb140229: trials CJ 450, TOJ 451, A 300, V 300; blocks 10; epochs cut by the end of a file 0; ICA components 57, heartbeat [23, 4], blink [0, 1]; AV trials linked to behavior 899
320 01:38:26 sub-Cc160310: trials CJ 450, TOJ 450, A 300, V 299; blocks 10; epochs cut by the end of a file 1; ICA components 46, heartbeat [], blink [2, 0]; AV trials linked to behavior 896
320 01:38:26 sub-Lb160367: trials CJ 445, TOJ 450, A 300, V 300; blocks 10; epochs cut by the end of a file 0; ICA components 53, heartbeat [], blink [0, 12]; AV trials linked to behavior 895
320 01:38:26 sub-Mb160304: trials CJ 450, TOJ 450, A 298, V 299; blocks 10; epochs cut by the end of a file 3; ICA components 56, heartbeat [9, 40], bl
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/lerousseau-2022; grep -n "def " meg_io.py; grep -n "def stream_raw" -A62 meg_io.py; grep -n "fit, bio\|fit.append" -B22 -A62 meg_io.py | sed -n '1,120p'
```

```
56:def list_files(tag=TAG):
64:def get_bytes(f, a=None, z=None):
78:def read_table(f, sep="\t"):
82:def _memfile(data, suffix):
92:def _pieces(f, size=8 << 20, threads=8):
107:def _info(head):
124:def stream_raw(f):
132:    def flush(last=False):
189:def maxfilter(raw, cal, ctc, chunks=40):
209:def check_sss(raw, cal, ctc):
217:def to_virtual_mags(info):
223:def mcd_runs(files, sub, skip=()):
228:def flashes(diode, samples):
239:def load_subject(sub, files, skip=(), blas=1):
333:def _work(a):
341:def load_all(subs, files, skip=(), workers=2, report=print):
124:def stream_raw(f):
125-    """Read one recording. Returns a 250 Hz RawArray of the 306 MEG channels, the
126-    photodiode (MISC005) at 1 kHz, and a dict of the EOG and ECG channels at 50 Hz, if there are any."""
127-    h = firwin(161, 90.0, fs=1000.0).astype(np.float32)  # flat to 45 Hz, above 70 dB down from 125 Hz
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > eogt.py <<'E'
import sys,numpy as np
sys.path.insert(0,"entries/lerousseau-2022")
import meg_io as M, mne
from scipy.signal import find_peaks
mne.set_log_level("ERROR")
sub=sys.argv[1]; F=M.list_files(); k=M.mcd_runs(F,sub)[2]
raw,d,ext=M.stream_raw(F[k]); n=raw.names if hasattr(raw,'names') else raw.ch_names
x=raw.get_data()[:, ::5]; L=min(x.shape[1],min(len(v) for v in ext.values()))
f=lambda a:mne.filter.filter_data(np.asarray(a,float),50.,1,10,verbose="ERROR")
mg=[i for i,c in enumerate(n) if c.endswith("1")]
X=f(x[mg][:,:L]); X=(X-X.mean(1,keepdims=True))/X.std(1,keepdims=True)
for q,v in ext.items():
    e=f(v[:L]); e=(e-e.mean())/e.std()
    best=[]
    for s in range(-100,101):
        r=(X[:,100:-100]*np.roll(e,s)[100:-100]).mean(1); j=np.abs(r).argmax(); best.append((abs(r[j]),s*20,n[mg[j]]))
    z=best[100]; 
    pk,_=find_peaks(np.abs(e),height=3,distance=15); 
    print(sub,q,"sd %.1e"%v.std(),"lag 0: r %.2f %s"%(z[0],z[2]),"| best over +-2 s: r %.2f at %d ms %s"%max(best),"| kurtosis %.1f"%((e**4).mean()),"| peaks/min %.0f, IQR of intervals s %s"%(len(pk)/L*3000,np.round(np.percentile(np.diff(pk)/50,[25,50,75]),2)))
fr=[j for j,i in enumerate(mg) if n[i] in("MEG0121","MEG1411")]
for q,v in ext.items():
    e=f(v[:L]); print("   ",q,"r with MEG0121, MEG1411:",[round(float(np.corrcoef(X[j],e)[0,1]),2) for j in fr])
E
export OMP_NUM_THREADS=1; (for s in Jl150443 Sl160372; do env/v/bin/python eogt.py sub-$s > e_$s.txt 2>&1 & done; wait; for s in Rt160359 Mp150285; do env/v/bin/python eogt.py sub-$s > e_$s.txt 2>&1 & done; wait); cat e_*.txt
cat > pk.py <<'E'
import pickle,sys,numpy as np
sys.path.insert(0,"entries/lerousseau-2022")
for s in ("Jl150443","Sl160372","Rt160359"):
    for d in ("v3/",""):
        R=pickle.load(open(f"{d}S_sub-{s}.pkl","rb")); print(s,d or "new",R["log"][0].get("ica_n"),R["log"][0]["ecg"],R["log"][0]["eog"])
        for q in ("ecg","eog"):
            z=np.atleast_2d(np.asarray(R["zero"][q]))
            for row in z: o=np.argsort(-abs(row))[:4]; print("    ",q,[(int(i),round(float(row[i]),2)) for i in o])
E
env/v/bin/python pk.py; date -u
```

```
sub-Jl150443 ('eog', 'EOG062') sd 5.4e-05 lag 0: r 0.36 MEG1421 | best over +-2 s: r 0.37 at -20 ms MEG1421 | kurtosis 95.0 | peaks/min 6, IQR of intervals s [ 3.26  6.49 10.71]
sub-Jl150443 ('eog', 'EOG063') sd 2.2e-04 lag 0: r 0.19 MEG1741 | best over +-2 s: r 0.21 at 260 ms MEG2141 | kurtosis 258.1 | peaks/min 2, IQR of intervals s [0.4  0.48 0.62]
sub-Jl150443 ('ecg', 'ECG064') sd 8.9e-05 lag 0: r 0.04 MEG1711 | best over +-2 s: r 0.06 at -180 ms MEG2531 | kurtosis 12.0 | peaks/min 3, IQR of intervals s [ 0.85  4.78 20.19]
    ('eog', 'EOG062') r with MEG0121, MEG1411: [0.25, -0.25]
    ('eog', 'EOG063') r with MEG0121, MEG1411: [-0.02, 0.09]
    ('ecg', 'ECG064') r with MEG0121, MEG1411: [-0.02, 0.03]
sub-Mp150285 ('eog', 'EOG062') sd 1.6e-05 lag 0: r 0.31 MEG1411 | best over +-2 s: r 0.31 at 0 ms MEG1411 | kurtosis 687.2 | peaks/min 1, IQR of intervals s [31.63 50.32 73.81]
sub-Mp150285 ('eog', 'EOG063') sd 1.4e-04 lag 0: r 0.32 MEG2541 | best over +-2 s: r 0.39 at 20 ms MEG2541 | kurtosis 6.2 | peaks/min 57, IQR of intervals s [1.02 1.06 1.1 ]
sub-Mp150285 ('ecg', 'ECG064') sd 8.2e-05 lag 0: r 0.04 MEG2641 | best over +-2 s: r 0.08 at 1820 ms MEG0241 | kurtosis 13.0 | peaks/min 2, IQR of intervals s [15.88 27.54 34.04]
    ('eog', 'EOG062') r with MEG0121, MEG1411: [-0.25, 0.29]
    ('eog', 'EOG063') r with MEG0121, MEG1411: [0.04, -0.07]
    ('ecg', 'ECG064') r with MEG0121, MEG1411: [-0.02, 0.02]
sub-Rt160359 ('eog', 'EOG062') sd 2.1e-05 lag 0: r 0.36 MEG0811 | best over +-2 s: r 0.36 at 0 ms MEG0811 | kurtosis 527.7 | peaks/min 3, IQR of intervals s [ 1.07  9.82 40.3 ]
sub-Rt160359 ('eog', 'EOG063') sd 1.1e-04 lag 0: r 0.72 MEG0811 | best over +-2 s: r 0.76 at 20 ms MEG0811 | kurtosis 4.6 | peaks/min 15, IQR of intervals s [0.74 1.46 2.66]
sub-Rt160359 ('ecg', 'ECG064') sd 8.6e-05 lag 0: r 0.07 MEG0821 | best over +-2 s: r 0.12 at 2000 ms MEG1511 | kurtosis 14.4 | peaks/min 2, IQR of intervals s [ 5.44 10.42 31.62]
    ('eog', 'EOG062') r with MEG0121, MEG
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > lab.py <<'E'
import sys,numpy as np
sys.path.insert(0,"entries/lerousseau-2022")
import meg_io as M, mne
from scipy.signal import find_peaks
mne.set_log_level("ERROR")
F=M.list_files()
for sub in sys.argv[1:]:
  sub="sub-"+sub
  for k in M.mcd_runs(F,sub)[2:6:3]:
    raw,d,ext=M.stream_raw(F[k]); n=raw.ch_names; x=raw.get_data()[:, ::5]
    L=min(x.shape[1],min(len(v) for v in ext.values())); mg=[i for i,c in enumerate(n) if c.endswith("1")]
    for q,v in sorted(ext.items(),key=lambda a:a[0][1]):
        o=[]
        for lo,hi in((1,10),(8,16)):
            f=lambda a:mne.filter.filter_data(np.asarray(a,float),50.,lo,hi,verbose="ERROR")
            X=f(x[mg][:,:L]);e=f(v[:L]);X=(X-X.mean(1,keepdims=True))/X.std(1,keepdims=True);e=(e-e.mean())/e.std()
            r=(X*e).mean(1);j=abs(r).argmax()
            env=np.abs(e); env=np.convolve(env,np.ones(5)/5,"same"); env-=env.mean()
            ac=np.correlate(env,env,"full")[len(env)-1:]; ac/=ac[0]; w=ac[25:76]; i=w.argmax()
            o.append("%d-%d Hz r %.2f %s, rhythm %.2f at %.2f s"%(lo,hi,abs(r[j]),n[mg[j]],w[i],(i+25)/50))
        print(sub[4:],k[-14:-8],q[1],"|"," | ".join(o),flush=True)
E
export OMP_NUM_THREADS=1
(for g in "Jl150443 Al150424 Mp110340" "Rt160359 Cb140229 Cc160310" "Lb160367 Mb160304 Mk150295" "Sl160372 Mp150285"; do env/v/bin/python lab.py $g > lab_${g%% *}.txt 2>&1 & done; wait); cat lab_*.txt
env/v/bin/python - <<'E'
import inspect,mne
s=inspect.getsource(mne.preprocessing.ICA.fit); i=s.find("picks"); print([l for l in s.split("\n") if "picks" in l][:14])
E
date -u
```

```
Jl150443 run-04 ECG064 | 1-10 Hz r 0.06 MEG2541, rhythm 0.18 at 0.60 s | 8-16 Hz r 0.15 MEG1711, rhythm 0.35 at 0.90 s
Jl150443 run-04 EOG062 | 1-10 Hz r 0.35 MEG1421, rhythm 0.27 at 0.50 s | 8-16 Hz r 0.10 MEG1941, rhythm 0.17 at 1.30 s
Jl150443 run-04 EOG063 | 1-10 Hz r 0.21 MEG1741, rhythm 0.61 at 0.50 s | 8-16 Hz r 0.19 MEG1741, rhythm 0.49 at 0.92 s
Jl150443 run-07 ECG064 | 1-10 Hz r 0.05 MEG2131, rhythm 0.16 at 0.58 s | 8-16 Hz r 0.19 MEG2541, rhythm 0.35 at 0.86 s
Jl150443 run-07 EOG062 | 1-10 Hz r 0.29 MEG0521, rhythm 0.26 at 0.50 s | 8-16 Hz r 0.16 MEG1931, rhythm 0.09 at 0.70 s
Jl150443 run-07 EOG063 | 1-10 Hz r 0.15 MEG1711, rhythm 0.30 at 0.86 s | 8-16 Hz r 0.22 MEG2541, rhythm 0.56 at 0.86 s
Al150424 run-04 ECG064 | 1-10 Hz r 0.16 MEG0521, rhythm 0.28 at 0.50 s | 8-16 Hz r 0.03 MEG1921, rhythm 0.12 at 0.50 s
Al150424 run-04 EOG062 | 1-10 Hz r 0.13 MEG0711, rhythm 0.13 at 0.50 s | 8-16 Hz r 0.10 MEG2131, rhythm 0.07 at 0.76 s
Al150424 run-04 EOG063 | 1-10 Hz r 0.10 MEG1741, rhythm 0.24 at 1.50 s | 8-16 Hz r 0.22 MEG0521, rhythm 0.23 at 0.78 s
Al150424 run-07 ECG064 | 1-10 Hz r 0.12 MEG2131, rhythm 0.78 at 0.50 s | 8-16 Hz r 0.16 MEG1331, rhythm 0.62 at 0.50 s
Al150424 run-07 EOG062 | 1-10 Hz r 0.08 MEG0411, rhythm 0.54 at 0.94 s | 8-16 Hz r 0.23 MEG1331, rhythm 0.64 at 0.86 s
Al150424 run-07 EOG063 | 1-10 Hz r 0.11 MEG0411, rhythm 0.67 at 0.50 s | 8-16 Hz r 0.11 MEG0811, rhythm 0.54 at 0.50 s
Mp110340 run-04 ECG064 | 1-10 Hz r 0.07 MEG1321, rhythm 0.14 at 0.60 s | 8-16 Hz r 0.25 MEG1531, rhythm 0.15 at 0.84 s
Mp110340 run-04 EOG062 | 1-10 Hz r 0.28 MEG1421, rhythm 0.22 at 0.50 s | 8-16 Hz r 0.07 MEG2541, rhythm 0.04 at 0.50 s
Mp110340 run-04 EOG063 | 1-10 Hz r 0.42 MEG1711, rhythm 0.56 at 0.86 s | 8-16 Hz r 0.54 MEG1531, rhythm 0.66 at 0.84 s
Mp110340 run-07 ECG064 | 1-10 Hz r 0.10 MEG0711, rhythm 0.13 at 0.54 s | 8-16 Hz r 0.26 MEG1541, rhythm 0.24 at 0.78 s
Mp110340 run-07 EOG062 | 1-10 Hz r 0.29 MEG0731, rhythm 0.10 at 0.50 s | 8-16 Hz r 0.07 MEG2521,
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; env/v/bin/python - <<'E'
p="entries/lerousseau-2022/meg_io.py"
s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
i=s.index("* ICA. The number");j=s.index("* Epochs, peak-to-peak limits")
s=s[:i]+'''* ICA. The number and choice of components are not in the paper. A standard automatic choice is
  used: components for 99% of the variance, fitted outside stretches that exceed the paper's
  peak-to-peak limits, and the components that correlate with the heartbeat and with blinks (MNE's
  default thresholds), at most two of each. The labels of the auxiliary channels do not match what
  they hold: the channel named EOG063 carries the heartbeat and EOG062 follows the frontal sensors,
  while ECG064 is the clearest heartbeat in nobody. The channels are used for what they hold
  (ROLE). Blinks are also sought with the frontal magnetometers MEG0121 and MEG1411, in everyone.
  The two participants without these channels get a heartbeat signal built from the magnetometers.
'''+s[j:]
R("def list_files(",'''ROLE = {"EOG062": "eog", "EOG063": "ecg"}   # what the channels hold, whatever their type says


def list_files(''')
R("bio = list(mne.pick_types(info, meg=False, eog=True, ecg=True))",'bio = [i for i, c in enumerate(info["ch_names"]) if c in ROLE or c == "ECG064"]')
R('extra = {(mne.channel_type(info, c), info["ch_names"][c]):','extra = {(ROLE.get(info["ch_names"][c], "misc"), info["ch_names"][c]):')
R('''ch_name=None if "eog" in has else ["MEG0121", "MEG1411"],''','''ch_name=[q[1] for q in kinds if q[0] == "eog"] + ["MEG0121", "MEG1411"],''')
R('''        V, vinfo = to_virtual_mags(info)
''','''        # what is left: largest correlation of a magnetometer with each channel, before and after
        left = {}
        if kinds:
            a = mne.filter.filter_data(cont.get_data(), SF / 5, 1.0, 16.0)
            z_ = lambda y: (y - y.mean(1, keepdims=True)) / y.std(1, keepdims=True)
            b, mag = z_(a[306:]), mne.pick_types(info, meg="mag")
            for w, y in (("before", a[:306]), ("after", C @ a[:306])):
                r = np.abs(z_(y[mag]) @ b.T / b.shape[1]).max(0)
                left[w] = {q[1]: round(float(v), 2) for q, v in zip(kinds, r)}
        V, vinfo = to_virtual_mags(info)
''')
R('sources=" ".join(sorted(has)) or "none",','sources=" ".join(q[1] for q in kinds if q[0] != "misc") or "none", left=left,')
open(p,"w").write(s)
E
grep -n "has\b" entries/lerousseau-2022/meg_io.py; cat full.py; free -g | head -2
mkdir -p v4; mv S_*.pkl v4/
export OMP_NUM_THREADS=1
(timeout 900 env/v/bin/python full.py Sl160372 > g1.txt 2>&1 & timeout 900 env/v/bin/python full.py Jl150443 > g2.txt 2>&1 & timeout 900 env/v/bin/python full.py Ab140232 > g3.txt 2>&1 & wait); tail -n4 g1.txt g2.txt g3.txt
env/v/bin/python - <<'E'
import pickle,sys,numpy as np
sys.path.insert(0,"entries/lerousseau-2022")
for s in ("Sl160372","Jl150443","Ab140232"):
    R=pickle.load(open(f"S_sub-{s}.pkl","rb")); l=R["log"][0]; print(s,l["sources"],l["ica_n"],"ecg",l["ecg"],"eog",l["eog"],l["left"])
    for q in("ecg","eog"):
        for row in np.atleast_2d(np.asarray(R["zero"][q])): print("   ",q,[(int(i),round(float(row[i]),2)) for i in np.argsort(-abs(row))[:4]])
E
date -u
```

```
245:    """All blocks of one participant. Returns a dict: meta has one row per trial with the
300:        kinds = sorted(set.intersection(*[set(b) for b in bio]))   # channels every block has
305:        has = {q[0] for q in kinds}
import sys,time,os,pickle;sys.path.insert(0,"entries/lerousseau-2022")
import meg_io as M
F=M.list_files()
t=time.time()
for s in sys.argv[1:]:
    s="sub-"+s
    R=M.load_subject(s,F,("sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-05_meg.fif",))
    pickle.dump(R,open(os.environ["TMPDIR"]+f"/S_{s}.pkl","wb"),protocol=4);print(round(time.time()-t),s,R["X"].shape,flush=True)
    del R
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
==> g1.txt <==
159 sub-Sl160372 (1500, 102, 531)

==> g2.txt <==
159 sub-Jl150443 (1346, 102, 531)

[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; env/v/bin/python - <<'E'
p="entries/lerousseau-2022/meg_io.py"
s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("def load_subject(",'''def rhythm(v, fs):
    """Is a channel a heartbeat? Largest autocorrelation of its 8 to 16 Hz envelope between 0.6 and 1.3 s."""
    e = np.abs(mne.filter.filter_data(np.asarray(v, float), fs, 8.0, 16.0))
    e = np.convolve(e, np.ones(5) / 5, "same")
    e -= e.mean()
    a = np.correlate(e, e, "full")[len(e) - 1:]
    i = int(0.6 * fs)
    w = a[i:int(1.3 * fs) + 1] / a[0]
    return float(w.max()), (i + int(w.argmax())) / fs


def load_subject(''')
R('''                left[w] = {q[1]: round(float(v), 2) for q, v in zip(kinds, r)}
''','''                left[w] = {q[1]: round(float(v), 2) for q, v in zip(kinds, r)}
            left["sensor"] = {q[1]: info["ch_names"][mag[int(np.abs(z_(a[:306][mag]) @ b[i] / b.shape[1]).argmax())]]
                              for i, q in enumerate(kinds)}
            left["rhythm"] = {q[1]: round(float(np.median([rhythm(x[q], SF / 5)[0] for x in bio])), 2) for q in kinds}
''')
open(p,"w").write(s)
E
date -u; export OMP_NUM_THREADS=1
(timeout 1500 env/v/bin/python full.py Mm150194 Al150424 Mp110340 > g1.txt 2>&1 & timeout 1500 env/v/bin/python full.py Rt160359 Cb140229 Cc160310 Lb160367 > g2.txt 2>&1 & timeout 1500 env/v/bin/python full.py Mb160304 Mk150295 Mp150285 > g3.txt 2>&1 & wait); tail -n5 g1.txt g2.txt g3.txt
env/v/bin/python - <<'E'
import pickle,glob
for f in sorted(glob.glob("S_*.pkl")):
    l=pickle.load(open(f,"rb"))["log"][0]; print(f[6:-4],l["sources"],l["ica_n"],"ecg",l["ecg"],"eog",l["eog"],l["left"])
E
date -u
```

**Agent calls Bash**

```bash
cat claims/lerousseau-2022.yaml
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | cut -c1-700; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat dev.py; grep -n "^#%%" nb1.py nb2.py; ls schemas; cat schemas/attempt*
```

```
Fri Jan  1 02:46:46 UTC 2027
==> g1.txt <==
148 sub-Mm150194 (1467, 102, 531)
314 sub-Al150424 (1499, 102, 531)
463 sub-Mp110340 (1499, 102, 531)

==> g2.txt <==
172 sub-Rt160359 (1500, 102, 531)
340 sub-Cb140229 (1501, 102, 531)
490 sub-Cc160310 (1499, 102, 531)
610 sub-Lb160367 (1495, 102, 531)

==> g3.txt <==
144 sub-Mb160304 (1497, 102, 531)
313 sub-Mk150295 (1476, 102, 531)
478 sub-Mp150285 (1498, 102, 531)
Ab140232 none 55 ecg [22, 13] eog [0, 3] {}
Al150424 EOG063 EOG062 78 ecg [24, 0] eog [22] {'before': {'EOG063': 0.05, 'EOG062': 0.06, 'ECG064': 0.1}, 'after': {'EOG063': 0.04, 'EOG062': 0.05, 'ECG064': 0.1}, 'sensor': {'EOG063': 'MEG2631', 'EOG062': 'MEG0821', 'ECG064': 'MEG2621'}, 'rhythm': {'EOG063': 0.5, 'EOG062': 0.08, 'ECG064': 0.32}}
Cb140229 EOG063 EOG062 58 ecg [2, 12] eog [0, 1] {'before': {'EOG063': 0.67, 'EOG062': 0.26, 'ECG064': 0.11}, 'after': {'EOG063': 0.07, 'EOG062': 0.29, 'ECG064': 0.02}, 'sensor': {'EOG063': 'MEG1741', 'EOG062': 'MEG1211', 'ECG064': 'MEG1741'}, 'rhythm': {'EOG063': 0.81, 'EOG062': 0.08, 'ECG064': 0.6}}
Cc160310 EOG063 EOG062 59 ecg [13, 17] eog [5, 35] {'before': {'EOG063': 0.12, 'EOG062': 0.24, 'ECG064': 0.04}, 'after': {'EOG063': 0.02, 'EOG062': 0.04, 'ECG064': 0.01}, 'sensor': {'EOG063': 'MEG1531', 'EOG062': 'MEG0811', 'ECG064': 'MEG2621'}, 'rhythm': {'EOG063': 0.66, 'EOG062': 0.25, 'ECG064': 0.37}}
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (56.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05b70321-311e-4bbf-adb9-57ebd7d87cf9/tool-results/bw1ks5opz.txt

Preview (first 2KB):
# Claims for Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022), "Multisensory correlation
# computations in the human brain identified by a time-resolved encoding model", Nature
# Communications, doi:10.1038/s41467-022-29687-6, on OPENNEURO:ds003922.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# TEXT READ. The version of record as served by PubMed Central (PMC9072402, JATS), in
# paper/10.1038-s41467-022-29687-6.txt (main text, legends, Methods, Table 1), and three PDFs, the
# Supplementary Information (14 pages, Supplementary Figures 1 to 9, Supplementary Tables 1 and 2),
# the Peer Review File (29 pages) and the Reporting Summary. No PDF of the article was supplied, so
# main Figures 2 to 4 were read from their legends only; the authors' replies in the Peer Review
# File show Figure 3A and the bar plots of Figure 4B. "Peer Review File" below cites those replies.
# Not in the supplement: Supplementary Table 3, which the Results cite for individual values of the
# clusters, and the source data file that the Data availability statement says comes with the paper.
# No claim rests on either.
#
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05b70321-311e-4bbf-adb9-57ebd7d87cf9/tool-results/b7va7b1yb.txt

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

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05b70321-311e-4bbf-adb9-57ebd7d87cf9/tool-results/b1m49n6fv.txt

Preview (first 2KB):
# run the cells of the given scripts on cached pickles
import sys,os,pickle,re,time,traceback
d="entries/lerousseau-2022";sys.path.insert(0,d)
import matplotlib;matplotlib.use("Agg")
import meg_io as M
def fake(subs,files,skip=(),workers=2,report=print): return {s:pickle.load(open(f"{os.environ['TMPDIR']}/{os.environ.get('CACHE','')}S_{s}.pkl","rb")) for s in subs}
M.load_all=fake
g=sys.modules["__main__"].__dict__
SKIP_=set(os.environ.get("SKIPCELLS","").split())
for F_ in sys.argv[1:]:
    for C_ in re.split(r"(?m)^#%% ",open(F_).read())[1:]:
        H_,B_=C_.split("\n",1);N_=H_.split()[0]
        if N_ in SKIP_: continue
        t_=time.time();print("\n=====",H_,flush=True)
        try: exec(compile(B_,N_,"exec"),g)
        except Exception: traceback.print_exc()
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '36,62p;99,107p' nb1.py; cp n4.txt n4_badica.txt
env/v/bin/python - <<'E'
s=open("nb1.py").read()
i=s.index("#%% code [finding-no-code]")
s=s[:i]+'''#%% labels [finding-channel-labels]
# For each channel: regularity of its 8 to 16 Hz envelope at a heartbeat's period, the magnetometer it correlates with
# most, and that correlation before and after the ICA components were removed
t = pd.DataFrame([dict(sub=s[4:], channel=c, rhythm=l["rhythm"].get(c), sensor=l["sensor"].get(c), r_before=l["before"][c], r_after=l["after"][c])
                  for s in SUBS for l in [{"rhythm": {}, "sensor": {}, **D[s]["log"][0]["left"]}] if "before" in l for c in ("EOG062", "EOG063", "ECG064")])
print(t.pivot(index="sub", columns="channel", values=["rhythm", "sensor", "r_before", "r_after"]).to_string())
b = t.pivot(index="sub", columns="channel", values="rhythm").dropna()
print("participants in whom EOG063 is the most regular at a heartbeat's period:", int((b.idxmax(axis=1) == "EOG063").sum()), "of", len(b))
'''+s[i:]
open("nb1.py","w").write(s)
E
sed 's/for l in ("logit", "probit"):/for l in ("logit",):/; s/enumerate(seeds("table1-time-constants"))/enumerate(seeds("table1-time-constants")[:1])/; s/for a in range(5):/for a in range(1):/' nb1.py > nb1d.py
sed 's/^def diff(E, remove)/U = G.remove_uni(E)\ndef diff(E, remove)/' nb2.py > nb2d.py
grep -n "^#%%" nb2.py | cut -d' ' -f2 | tr '\n' ' '
S1="dup swap missing eog code people fig4src fig3src clocks c_corr c_diff c_rt order c_2bc"
TR="trf c_A c_V c_cA c_cV c_cC c_cL c_tA c_tV c_tL c_tC trf_plot c_half c_four"
NT="c_kept c_fig3a fig3a_plot c_supp5 trials c_supp6 c_fig3b c_fig3c c_late c_late_beh c_late_rt c_sens labels sanity"
date -u
export NUMBA_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
(SKIPCELLS="$S1 $TR" timeout 2400 env/v/bin/python dev.py nb1d.py nb2.py > h1.txt 2>&1 & SKIPCELLS="$S1 ${NT/ sanity/}" timeout 2400 env/v/bin/python dev.py nb1d.py nb2d.py > h2.txt 2>&1 & wait)
grep -n "Error\|Traceback" h1.txt h2.txt; date -u
```

**Agent calls Bash**

```bash
env -C $TMPDIR env/v/bin/python - <<'E'
import yaml
d=yaml.safe_load(open("claims/lerousseau-2022.yaml"))
print([k for k in d])
for c in d["claims"]:
    print("##",c["id"],"|",{k:(v if len(str(v))<260 else str(v)[:260]+"…") for k,v in c.items() if k in("statement","where","expected","criterion","tolerance")})
E
```

**Agent calls Bash**

```bash
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | cut -c1-400 | head -90; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cut -c1-400 entries/fouke-2025/README.md; tail -60 $TMPDIR/../claude-1001/dev.py >/dev/null; ls schemas
```

**Agent calls Bash**

```bash
cat schemas/attempt*.json | head -c 14000
```

```
lows = [D[s]["low"].astype(np.float32) * 10 for s in SUBS]          # fT
for (m, _), x in zip(data, lows): m["keep_low"] = np.ptp(np.nan_to_num(x, nan=1e9, posinf=1e9, neginf=-1e9), axis=2).max(1) <= G.LIM_MAG * 1e15
pos = np.array([c["loc"][:3] for c in D[SUBS[0]]["info"]["chs"]])
nb, names = G.adjacency()
assert [c[:7] for c in D[SUBS[0]]["info"]["ch_names"]] == list(names)
print(f"{(time.time() - T0) / 60:.1f} min")
#%% sanity [sanity]
for j, s in enumerate(SUBS):
    m = data[j][0]
    link, log = G.link_trials(m, beh[beh["sub"] == s])
    m["row"] = link
    l = D[s]["log"]
    c = m.task.value_counts()
    print(f"{s}: trials CJ {c[0]}, TOJ {c[1]}, A {c[2]}, V {c[3]}; blocks {len(l)}; epochs cut by the end of a file {sum(x['cut'] for x in l)}; "
          f"ICA components {l[0]['ica_n']}, channels used {l[0]['sources']}, heartbeat {l[0]['ecg']}, blink {l[0]['eog']}; AV trials linked to behavior {(link >= 0).sum()}")
    bad = [x for x in log if x[5] < 0.9]
    if bad: print("    block without behavior (run, task, block, trials, matched, ratio):", bad)
al = pd.concat([d[0].assign(si=i) for i, d in enumerate(data)], ignore_index=True)
print("peak-to-peak range of an epoch, median and largest: magnetometers", al.ptp_mag.median(), al.ptp_mag.max(), "T; gradiometers", al.ptp_grad.median(), al.ptp_grad.max(), "T/m")
print("trials left out of the variant without the 1 Hz high-pass for slow drifts over 2e-11 T:", int((al.keep & ~al.keep_low).sum()), "of", len(al), {s[4:]: int(v) for s, v in (al.keep & ~al.keep_low).groupby(al["sub"]).sum().items() if v})
[... 19 more lines not kept]
```

```
['schema_version', 'paper', 'claims', 'checks']
## judgments-weakly-correlated | {'statement': 'Average causality and temporal order judgments are only weakly, though significantly, correlated across participants and sequences (beta = 0.267).', 'expected': {'quantity': 'beta relating causality and temporal order judgments', 'value': 0.267, 'tolerance': 0.08}, 'criterion': 'For each participant and sequence, the proportion of "same cause" responses in CJ blocks and of "visual first" responses in TOJ blocks (Results, paragraph 1), 78 pairs. The model is open. Readings (a) linear mixed model with a random intercept per participant,…'}
## fig2b-mcdcorr-predicts-causality | {'statement': 'The time-averaged MCD_CORR output predicts causality judgments. The probability of answering "same cause" rises with MCD_CORR (beta = 1.80, R2 = 0.92).', 'expected': [{'quantity': 'beta of z-scored MCD_CORR on the log odds of "same cause"', 'value': 1.8, 'tolerance': 0.18}, {'quantity': 'R2 of the MCD_CORR fit to causality judgments', 'value': 0.92, 'tolerance': 0.092}], 'criterion': 'Mixed-effect logistic regression of the single-trial CJ responses on z-scored MCD_CORR with a random intercept per participant (Methods, model fitting; shared method MCD, readings T1 and T2). The Methods also speak of random slopes per participant; a random sl…'}
## fig2c-mcdlag-predicts-order | {'statement': 'The time-averaged MCD_LAG output predicts temporal order judgments. The probability of answering "visual first" rises with MCD_LAG (beta = 1.02, R2 = 0.81).', 'expected': [{'quantity': 'beta of z-scored MCD_LAG on the log odds of "visual first"', 'value': 1.02, 'tolerance': 0.102}, {'quantity': 'R2 of the MCD_LAG fit to temporal order judgments', 'value': 0.81, 'tolerance': 0.081}], 'criterion': 'As fig2b-mcdcorr-predicts-causality, with the TOJ responses ("visual first") and z-scored MCD_LAG, the same readings, the same reason for the 10% tolerance and the same rule for reproduced and partially repr
[... 33 more lines not kept]
```

```
findings:
- kind: data_missing
  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
    the GitLab repository the paper names for all behavioural and imaging data holds analysis
    notebooks only. Nine of the paper's main findings cannot be tested.
- kind: metadata_insufficient
  statement: The stimulus codes 0 to 20 have no names or description in the files or the
    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
    file of its stimulus software.
- kind: code_mismatch
  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
    while its conversion of the stimulus software's names gives the reverse (it carries a remap
    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
    only if the fish turn with lateral motion.
- kind: metadata_error
  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
    only Danio rerio; the files hold 37 fish of two species.
[... 138 more lines not kept]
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
[... 443 more lines not kept]
```

**Agent**

Both halves finished in under 5 minutes with no errors, and it's 03:02. Reading the corrected results in full, since these replace everything from before.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v "^sub-" h1.txt | sed -n '/labels/,/c_fig3b/p' | cut -c1-260 | head -c 24000
```

```
===== labels [finding-channel-labels]
         rhythm                 sensor                   r_before               r_after              
channel  ECG064 EOG062 EOG063   ECG064   EOG062   EOG063   ECG064 EOG062 EOG063  ECG064 EOG062 EOG063
sub                                                                                                  
Al150424   0.32   0.08    0.5  MEG2621  MEG0821  MEG2631      0.1   0.06   0.05     0.1   0.05   0.04
Cb140229    0.6   0.08   0.81  MEG1741  MEG1211  MEG1741     0.11   0.26   0.67    0.02   0.29   0.07
Cc160310   0.37   0.25   0.66  MEG2621  MEG0811  MEG1531     0.04   0.24   0.12    0.01   0.04   0.02
Jl150443    NaN    NaN    NaN      NaN      NaN      NaN     0.05   0.54   0.36    0.01   0.06   0.05
Lb160367   0.22   0.05   0.61  MEG1711  MEG0811  MEG1741     0.07   0.23   0.38    0.02   0.06   0.25
Mb160304   0.29   0.09   0.45  MEG1741  MEG0911  MEG1711      0.1   0.25   0.59    0.01   0.04   0.04
Mk150295   0.47   0.04    0.7  MEG2631  MEG0111  MEG2631     0.08    0.1   0.42    0.02    0.1   0.02
Mp110340   0.23   0.02   0.76  MEG1741  MEG0821  MEG1741     0.07   0.14   0.63    0.01    0.1   0.07
Mp150285   0.33   0.01   0.78  MEG0141  MEG1411  MEG1541     0.07   0.56   0.31    0.02   0.01   0.05
Rt160359   0.12   0.15    0.7  MEG2541  MEG2541  MEG2541     0.08   0.23   0.53    0.01    0.1   0.05
Sl160372    NaN    NaN    NaN      NaN      NaN      NaN     0.11   0.16   0.45    0.02   0.05   0.03
participants in whom EOG063 is the most regular at a heartbeat's period: 9 of 9
[0.0s]

===== c_tau [claim:table1-time-constants]
logit seed 0 mean tau_V, tau_A, tau_AV [ 98.7  69.5 991. ] median [120.9  83.2 397.9] ; tau_V > tau_A in 13 ; tau_AV longest in 13 ; at a search bound 4
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/===== c_fig3b/,$p' h1.txt | grep -v "ordinary\|   False  " | cut -c1-215 | head -c 29000
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/===== trf /,$p' h2.txt | grep -v "centre of the pos\|penalty chosen\|penalty 0.0001\|penalty 0.01\|penalty 1e-06\|colour range" | sed 's/largest positive cluster/LPC/; s/centre x/cx/' | cut -c1-235 | head -c 29500
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/===== c_half/,$p' h2.txt | sed 's/largest positive cluster/LPC/' | cut -c1-240; grep -n "^#%% c_\|^#%% trials" nb2.py; sed -n '/^#%% c_fig3b/,/^#%% c_late /p' nb2.py
```

```
===== c_half [claim:suppfig7-stable-across-halves]
0 to 500 ms, CJ, MCD_A: significant True; LPC p = 0.0001, 95 sensors (left 46, right 48), centre x -0.0, y 0.2 cm; rho in it 0.189, all sensors 0.178, best sensor 0.433; smallest p over seeds [0.0001, 0.0001, 0.0001, 0.0001, 0.0001]
0 to 500 ms, CJ, MCD_V: significant True; LPC p = 0.0001, 97 sensors (left 45, right 50), centre x -0.0, y -0.1 cm; rho in it 0.384, all sensors 0.367, best sensor 0.685; smallest p over seeds [0.0001, 0.0001, 0.0001, 0.0001, 0.0001]
0 to 500 ms, CJ, MCD_CORR: significant False; no positive cluster; all sensors -0.029, best sensor 0.043; smallest p over seeds [1.0, 1.0, 1.0, 1.0, 1.0]
0 to 500 ms, CJ, MCD_LAG: significant True; LPC p = 0.0038, 10 sensors (left 10, right 0), centre x -8.4, y 3.8 cm; rho in it 0.084, all sensors -0.006, best sensor 0.128; smallest p over seeds [0.0038, 0.0024, 0.0032, 0.003, 0.0027]
0 to 500 ms, TOJ, MCD_A: significant True; LPC p = 0.0001, 96 sensors (left 47, right 48), centre x -0.1, y 0.1 cm; rho in it 0.181, all sensors 0.171, best sensor 0.401; smallest p over seeds [0.0001, 0.0001, 0.0001, 0.0001, 0.0001]
0 to 500 ms, TOJ, MCD_V: significant True; LPC p = 0.0001, 98 sensors (left 46, right 50), centre x -0.0, y -0.3 cm; rho in it 0.375, all sensors 0.362, best sensor 0.657; smallest p over seeds [0.0001, 0.0001, 0.0001, 0.0001, 0.0001]
0 to 500 ms, TOJ, MCD_CORR: significant False; no positive cluster; all sensors -0.032, best sensor 0.043; smallest p over seeds [1.0, 1.0, 1.0, 1.0, 1.0]
0 to 500 ms, TOJ, MCD_LAG: significant True; LPC p = 0.0050, 9 sensors (left 0, right 9), centre x 10.5, y 1.8 cm; rho in it 0.068, all sensors 0.002, best sensor 0.152; smallest p over seeds [0.005, 0.0046, 0.0057, 0.0043, 0.0061]
0 to 500 ms, A, MCD_A: significant True; LPC p = 0.0001, 96 sensors (left 48, right 48), centre x -0.1, y 0.4 cm; rho in it 0.286, all sensors 0.271, best sensor 0.534; smallest p over seeds [0.0001, 0.0001, 0.0001, 0.0001, 0.0001]
0 to 5
[... 97 more lines not kept]
```

**Agent**

`h1` stopped partway through `c_fig3a`, and my error grep missed it because there was no traceback. I need the reason before rerunning.

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c 600 h1.txt; echo; grep -n "=====\|^\[" h2.txt | paste - - | cut -c1-110; tail -3 h2.txt; free -m; (dmesg 2>/dev/null | grep -i "oom\|killed" | tail -3); sed -n '36,64p' nb2.py; sed -n '240,262p;287,296p' nb2.py; grep -n "parallel\|set_num_threads\|prange\|Pool" nb2.py entries/lerousseau-2022/meg_stats.py
```

```
32': 99.87, 'sub-Al150424': 100.0, 'sub-Cb140229': 100.0, 'sub-Cc160310': 99.73, 'sub-Jl150443': 100.0, 'sub-Lb160367': 100.0, 'sub-Mb160304': 100.0, 'sub-Mk150295': 99.93, 'sub-Mm150194': 99.8, 'sub-Mp110340': 100.0, 'sub-Mp150285': 99.73, 'sub-Rt160359': 99.8, 'sub-Sl160372': 99.93}
[0.0s]

===== evoked
beta_A, beta_V, median over sensors and participants: CJ [0.22 0.49] TOJ [0.18 0.49]
share of the AV response's variance removed: CJ 0.33, TOJ 0.33
range of the evoked responses, fT: 1 to 40 Hz -857.0 658.0 ; without the high-pass -908.0 705.0
[7.4s]

===== c_fig3a [claim:fig3a-task-cluster]

2:===== setup	9:[0.6s]
11:===== load	13:[2.2s]
15:===== sanity [sanity]	36:[0.1s]
38:===== c_tau [claim:table1-time-constants]	55:[27.2s]
57:===== evoked	61:[7.4s]
63:===== trf	70:[244.1s]
72:===== c_A [claim:fig4b-audio-localizer-mcda]	94:[1.5s]
96:===== c_V [claim:fig4b-visual-localizer-mcdv]	118:[0.1s]
120:===== c_cA [claim:fig4b-causality-mcda]	144:[0.1s]
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u
export NUMBA_NUM_THREADS=3 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
S1="dup swap missing eog code people fig4src fig3src clocks c_corr c_diff c_rt order c_2bc c_tau labels"
TR="trf c_A c_V c_cA c_cV c_cC c_cL c_tA c_tV c_tL c_tC trf_plot c_half c_four"
(SKIPCELLS="$S1 $TR" timeout 2400 env/v/bin/python dev.py nb1d.py nb2.py > h1.txt 2>&1; echo "exit $?" >> h1.txt) & P=$!
mx=0; while kill -0 $P 2>/dev/null; do u=$(free -m | awk '/Mem/{print $3}'); [ $u -gt $mx ] && mx=$u; sleep 2; done; wait $P
echo "peak used MB $mx"; tail -2 h1.txt; grep -c "Traceback" h1.txt; date -u
```

**Agent calls Bash**

```bash
cd entries/lerousseau-2022; cat > requirements.in <<'E'
defusedxml
matplotlib
mne
numba
numpy
pandas
python-picard
requests
scikit-learn
scipy
threadpoolctl
E
cat > entry.yaml <<'E'
schema_version: 1
name: lerousseau-2022
type: reproduction
title: Multisensory correlation detection in human MEG (Pesnot Lerousseau et al. 2022)
description: Tests the findings of Pesnot Lerousseau, Parise, Ernst and van Wassenhove (2022) on
  OpenNeuro ds003922, which holds the MEG recordings and the judgments of 13 participants who
  judged the causality or the temporal order of the same sequences of sounds and flashes. It fits
  the Multisensory Correlation Detector to the judgments, compares the evoked responses of the two
  tasks, relates them to the model and to the responses, and predicts the MEG from the model's
  units with temporal response functions. The source localizations are not run.
license: Apache-2.0
notebooks:
- path: reproduce_lerousseau_2022.ipynb
  title: Reproducing Pesnot Lerousseau et al. (2022) from OpenNeuro ds003922
  runtime_minutes: 45
helpers:
- mcd.py
- meg_io.py
- meg_stats.py
related:
- id: openneuro:ds003922/1.0.1
  relation: uses_data
- id: doi:10.1038/s41467-022-29687-6
  relation: reproduces
E
cd ../..; diff <(ls entries/fouke-2025) <(ls entries/lerousseau-2022); grep -n "def lock" -A25 tools/entry.py | head -50; $TMPDIR/env/v/bin/python tools/entry.py lock entries/lerousseau-2022 2>&1 | tail -5; grep -i "^mne=\|^numpy=\|^numba=\|^scipy=\|^ipykernel" entries/lerousseau-2022/requirements.lock.txt; $TMPDIR/env/v/bin/pip list 2>/dev/null | grep -i "^mne \|^numpy \|^numba \|^scipy "
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '62,357p' h2.txt | grep -v "centre of the pos\|penalty chosen\|penalty 0.0001\|penalty 0.01\|penalty 1e-06\|colour range\|no smaller\|within 10% for cluster False, all sensors False, best sensor False" | sed 's/largest positive cluster/LPC/; s/centre x/cx/; s/ sensors (left/ s (L/; s/positive clusters with/pos cl/' | cut -c1-200 | head -c 29000
```

**Agent calls Bash**

```bash
env -C $TMPDIR env/v/bin/python - <<'E'
import yaml
d=yaml.safe_load(open("claims/lerousseau-2022.yaml"))
for c in d["claims"]:
    if c["id"] in "fig2b-mcdcorr-predicts-causality corr-better-predictor-than-lag table1-time-constants fig3a-task-cluster suppfig4-late-cluster suppfig4-late-cluster-reaction-time suppfig4-late-cluster-no-behavior-link fig3b-cluster-tracks-mcdcorr-causality fig3c-activity-predicts-causal-report fig4b-audio-localizer-mcda fig4b-causality-no-mcdlag fig4b-order-mcdlag suppfig7-stable-across-halves suppfig8-stable-ambiguous-stimuli suppfig9-sensitivity suppfig6-no-finger-effect cluster-no-mcdlag-effect fig4c-mcdlag-no-source".split(): print("##",c["id"],"|",c["criterion"])
E
```

```
Fri Jan  1 03:02:23 UTC 2027
peak used MB 10128
[10.9s]
exit 0
1
Fri Jan  1 03:09:26 UTC 2027
Shell cwd was reset to
```

```
1c1
< README.md
---
> __pycache__
3,4c3,5
< omr.py
< reproduce_fouke_2025.ipynb
---
> mcd.py
> meg_io.py
> meg_stats.py
6d6
< requirements.lock.txt
535:def lock(entry_dir: Path, version: str | None = None) -> int:
536-    """Pin every package, with its hashes, for the entry's Python version, which entry.yaml then records."""
537-    version = version or python_of(entry_dir)
538-    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
539-                        "requirements.in", "-o", "requirements.lock.txt"], cwd=entry_dir)
540-    if r.returncode == 0:
541-        set_python(entry_dir, version)
[... 24 more lines not kept]
```

```
===== trf
58 fits of 78 folds (52 with four sequences) in 223 s
sound times: MCD_A predicts the auditory blocks with mean rho 0.249 when codes 42 and 45 are sequences 6 and 2, and 0.204 when they are exchanged
[244.1s]

===== c_A [claim:fig4b-audio-localizer-mcda]
BASE, MCD_A in A blocks: LPC p = 0.0001, 97 s (L 48, right 49), cx -0.1, y 0.3 cm; rho in it 0.261, all sensors 0.249, best sensor 0.500; pos cl p < 0.05: 1
   smallest p over the five seeds: [0.0001, 0.0001, 0.0001, 0.0001, 0.0001]
   per participant, in the cluster: [0.25 0.21 0.33 0.26 0.24 0.27 0.25 0.28 0.21 0.27 0.23 0.25 0.34] positive in 13
   R6, over 13 participants: LPC p = 0.0002, 87 s (L 45, right 42), cx -0.2, y 0.9 cm; rho in it 0.281, all sensors 0.249, best sensor 0.500
   R1 lags -100 to 400: LPC p = 0.0005, 97 s (L 48, right 49), cx -0.1, y 0.3 cm; rho in it 0.289, all sensors 0.276, best sensor 0.510
   R1 lags 0 to 1000: LPC p = 0.0005, 99 s (L 48, right 51), cx -0.0, y 0.1 cm; rho in it 0.258, all sensors 0.251, best sensor 0.498
   R4 single trials: LPC p = 0.0005, 97 s (L 48, right 49), cx -0.1, y 0.3 cm; rho in it 0.055, all sensors 0.052, best sensor 0.126
   R5 0 to 1800 ms: LPC p = 0.0005, 96 s (L 48, right 48), cx -0.1, y 0.1 cm; rho in it 0.220, all sensors 0.209, best sensor 0.441
   R8 unscaled signals: LPC p = 0.0005, 97 s (L 48, right 49), cx -0.1, y 0.3 cm; rho in it 0.261, all sensors 0.249, best sensor 0.500
   zero at the trigger: LPC p = 0.0005, 97 s (L 48, right 49), cx -0.1, y 0.3 cm; rho in it 0.258, all sensors 0.245, best sensor 0.489
   baseline: LPC p = 0.0005, 97 s (L 48, right 49), cx -0.1, y 0.3 cm; rho in it 0.262, all sensors 0.250, best sensor 0.502
   T2 time constants: LPC p = 0.0005, 94 s (L 48, right 46), cx -0.3, y 0.6 cm; rho in it 0.208, all sensors 0.193, best sensor 0.383
   no 1 Hz high-pass: LPC p = 0.0005, 94 s (L 48, right 46), cx -0.2, y 0.3 cm; rho in it 0.296, all sensors 0.277, best sensor 0.586
   R2, penalty 1: LPC p = 0.0005, 95 s (L 4
[... 213 more lines not kept]
```

```
## fig2b-mcdcorr-predicts-causality | Mixed-effect logistic regression of the single-trial CJ responses on z-scored MCD_CORR with a random intercept per participant (Methods, model fitting; shared method MCD, readings T1 and T2). The Methods also speak of random slopes per participant; a random slope is a variant. The tolerance on beta is 10%, wider than the printed 0.05, because that standard error leaves out the uncertainty of the time constants, which are fitted by a stochastic search. R2 is not defined. Readings (a) per participant, R2 between the observed and predicted proportions of the 6 sequences, averaged over participants, best supported because the paper compares R2 across participants and the difference it reports (0.108) is that of the two printed R2, and (b) R2 over all 78 proportions. Reproduced when beta is positive with p < 0.001 and both values are within tolerance under one combination of readings. Partially reproduced when beta is positive with p < 0.001 but a value is outside tolerance under all. The bound 1e-15 is reported, not required.
## corr-better-predictor-than-lag | Per-participant R2 of each task (reading a of fig2b-mcdcorr-predicts-causality), compared with a paired t-test across the 13 participants (Methods, model fitting); the linear model of the Results is a variant. Reproduced when the difference is within tolerance (the printed uncertainty), CORR higher, and p < 0.05. Partially reproduced when CORR is higher with p < 0.05 but the difference is outside tolerance, or within tolerance without p < 0.05.
## table1-time-constants | Methods, model fitting. The three time constants are fitted on both tasks together, with an intercept and a slope for each task, by maximum likelihood of the responses, using a particle swarm search followed by a simplex search (fminsearch), repeated 10 times with the best fit kept. The Methods count 7 parameters, 2 of them for each task, yet call the regression parameters task independent, while the Results 
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "Traceback" -A12 h1.txt | cut -c1-200; sed -n '/===== c_fig3a /,/===== c_fig3b/p' h1.txt | cut -c1-210 | head -c 21000
```

```
216:Traceback (most recent call last):
217-  File "/tmp/claude-1001/dev.py", line 15, in <module>
218-    try: exec(compile(B_,N_,"exec"),g)
219-         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
220-  File "c_fig3b", line 1, in <module>
221-    # run the cells of the given scripts on cached pickles
222-                                                           
223-NameError: name 'TAU2' is not defined
224-[0.5s]
225-
226-===== c_fig3c [claim:fig3c-activity-predicts-causal-report] [claim:fig3c-activity-not-predict-order-report]
227-coefficients are log odds per SD of activity (sd_fT gives the SD); inter is the CJ slope less the TOJ slope
228-BASE:
===== c_fig3a [claim:fig3a-task-cluster]
199 s for the trial shuffles

BASE, P1 sign flips: 8 clusters with p < 0.05, 5 with p <= 0.01
    - p = 0.0001, 1180 to 1344 ms, peak 1196, sensors 39 (left 33, right 6), mean position x -7.7, y 4.6 cm
    - p = 0.0007, 712 to 832 ms, peak 744, sensors 16 (left 1, right 15), mean position x 5.3, y -1.5 cm
    + p = 0.0010, 736 to 876 ms, peak 772, sensors 21 (left 21, right 0), mean position x -8.6, y -0.2 cm
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/===== c_fig3b/,$p' h1.txt | grep -v "ordinary\|   False    left\|   False   right" | cut -c1-205 | head -c 29000
```

```
===== c_fig3b [claim:fig3b-cluster-tracks-mcdcorr-causality] [claim:fig3b-no-mcdcorr-effect-order] [claim:fig3b-mcdcorr-by-task-interaction] [claim:cluster-no-mcdlag-effect]
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    try: exec(compile(B_,N_,"exec"),g)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c_fig3b", line 1, in <module>
    # run the cells of the given scripts on cached pickles
                                                           
NameError: name 'TAU2' is not defined
[0.5s]

===== c_fig3c [claim:fig3c-activity-predicts-causal-report] [claim:fig3c-activity-not-predict-order-report]
coefficients are log odds per SD of activity (sd_fT gives the SD); inter is the CJ slope less the TOJ slope
BASE:
 removed sensors  measure  slope   sd_fT  inter  p_inter  p_LR_no_inter  p_LR_task_only     CJ  se_CJ   p_CJ    TOJ  se_TOJ  p_TOJ
    True    both rms_time  False 75.7074 0.0984   0.0138         0.0136          0.0003 0.0962 0.0373 0.0099 0.0805  0.0415 0.0523
all readings, 1-40 Hz:
 removed sensors  measure  slope    sd_fT  inter  p_inter  p_LR_no_inter  p_LR_task_only     CJ  se_CJ   p_CJ     TOJ  se_TOJ  p_TOJ
    True    both rms_time  False  75.7074 0.0984   0.0138         0.0136          0.0003 0.0962 0.0373 0.0099  0.0805  0.0415 0.0523
    True    both rms_time   True  75.7074 0.1055   0.0088            NaN             NaN 0.0962 0.0373 0.0099  0.1707  0.0932 0.0668
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed 's/n=10000 if a == 0 else 2500/n=40/' nb2.py > nb2q.py
export NUMBA_NUM_THREADS=4 OMP_NUM_THREADS=2
SKIPCELLS="dup swap missing eog code people fig4src fig3src clocks c_rt order labels sanity c_kept fig3a_plot c_supp5 trials c_supp6 c_fig3c c_late c_late_beh c_late_rt trf c_A c_V c_cA c_cV c_cC c_cL c_tA c_tV c_tL c_tC trf_plot c_half c_four c_sens" timeout 600 env/v/bin/python dev.py nb1d.py nb2q.py > h3.txt 2>&1
grep -c Traceback h3.txt; sed -n '/===== c_fig3b/,$p' h3.txt | grep -v ordinary | cut -c1-200; grep "ordinary" h3.txt | head -12 | cut -c1-200; tail -4 h3.txt | cut -c1-500; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '37,250p' n4.txt | cut -c1-330 | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '62,210p' nb1.py | head -c 16000; sed -n '7,36p;65,80p;185,235p' nb2.py
```

**Agent calls Bash**

```bash
grep -n -i "summary\|Result:\|header\|assum\|finding\|executed\|handover\|too_large\|author.*question" docs/protocol.md | cut -c1-330 | head -90
```

```
1
===== c_fig3b [claim:fig3b-cluster-tracks-mcdcorr-causality] [claim:fig3b-no-mcdcorr-effect-order] [claim:fig3b-mcdcorr-by-task-interaction] [claim:cluster-no-mcdlag-effect]
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    try: exec(compile(B_,N_,"exec"),g)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c_fig3b", line 5, in <module>
    import meg_io as M
                      ^
NameError: name 'SIDES' is not defined
[0.0s]
TOJ on CJ  raw       ordinary regression  beta 0.267 +- 0.076, p = 0.0008
TOJ on CJ  z-scored  ordinary regression  beta 0.372 +- 0.106, p = 0.0008
CJ on TOJ  raw       ordinary regression  beta 0.518 +- 0.148, p = 0.0008
CJ on TOJ  z-scored  ordinary regression  beta 0.372 +- 0.106, p = 0.0008
    import meg_io as M
                      ^
NameError: name 'SIDES' is not defined
[0.0s]
Fri Jan  1 03:11:04 UTC 2027
[... 1 more lines not kept]
```

```
===== clocks
CJ code 11 trials 966 median flash times [114 181 319 410 466] = flashes of sequence 4 less [3 3 3 3 3] ms; spread over trials (sd) 1.4 ; largest mismatch with the nearest sound row 179
CJ code 12 trials 970 median flash times [ 54 126 359 620 784] = flashes of sequence 6 less [4 4 4 4 4] ms; spread over trials (sd) 2.3 ; largest mismatch with the nearest sound row 109
CJ code 13 trials 961 median flash times [125 275 503 780 876] = flashes of sequence 5 less [3 3 2 3 3] ms; spread over trials (sd) 3.7 ; largest mismatch with the nearest sound row 41
CJ code 14 trials 968 median flash times [285 490 597 728 831] = flashes of sequence 1 less [3 4 4 3 3] ms; spread over trials (sd) 7.4 ; largest mismatch with the nearest sound row 93
CJ code 15 trials 962 median flash times [160 361 521 611 937] = flashes of sequence 2 less [3 3 3 3 3] ms; spread over trials (sd) 4.9 ; largest mismatch with the nearest sound row 128
CJ code 16 trials 963 median flash times [100 184 258 438 804] = flashes of sequence 3 less [4 4 4 4 3] ms; spread over trials (sd) 5.0 ; largest mismatch with the nearest sound row 114
TOJ code 21 trials 943 median flash times [114 181 319 410 466] = flashes of sequence 4 less [3 3 3 3 3] ms; spread over trials (sd) 3.2 ; largest mismatch with the nearest sound row 179
TOJ code 22 trials 945 median flash times [ 54 126 359 620 784] = flashes of sequence 6 less [4 4 4 4 4] ms; spread over trials (sd) 1.6 ; largest mismatch with the nearest sound row 109
TOJ code 23 trials 945 median flash times [125 275 503 780 876] = flashes of sequence 5 less [3 3 2 3 3] ms; spread over trials (sd) 1.8 ; largest mismatch with the nearest sound row 41
TOJ code 24 trials 948 median flash times [285 490 597 728 831] = flashes of sequence 1 less [3 4 4 3 3] ms; spread over trials (sd) 11.5 ; largest mismatch with the nearest sound row 93
TOJ code 25 trials 945 median flash times [160 361 521 611 937] = flashes of sequence 2 less [3 3 3 3 3] ms; spread over trial
[... 202 more lines not kept]
```

```
#%% clocks
# Photodiode: flash times of each code in the V and AV blocks, against the flashes of Supplementary Table 1
fl = {}
for s in SUBS:
    for r in D[s]["flash"]:
        for c, o in zip(r["code"], r["onsets"]):
            if len(o) == 5: fl.setdefault((c // 10, c % 10), []).append(o)
tab = {q: np.array(K.SEQ[q][1]) for q in K.SEQ}
for (t, c), o in sorted(fl.items()):
    o = np.array(o); m = np.median(o, 0)
    q = min(tab, key=lambda q: np.abs(tab[q] - m).max())
    snd = min(K.SEQ, key=lambda q: np.abs(np.array(K.SEQ[q][0]) - m).max())
    print(G.TASKS[G.TENS[t]], "code", 10 * t + c, "trials", len(o), "median flash times", m.astype(int), "= flashes of sequence", q,
          "less", np.round(tab[q] - m, 0).astype(int), "ms; spread over trials (sd)", o.std(0).max().round(1), "; largest mismatch with the nearest sound row", int(np.abs(np.array(K.SEQ[snd][0]) - m).max()))
    assert q == K.CODE_SEQ[c]
# No channel holds the sounds; the section on the temporal response functions checks the sound rows.
#%% dup [finding-duplicate-run]
a = "sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-03_meg.fif"
b = a.replace("run-03", "run-05")
for f in (a, b):
[... 222 more lines not kept]
```

```
13:- The **reader** reads the paper and writes the claims file: every finding,
26:stated as an assumption, and the outcome is marked as resting on it.
32:`author`, `author-answers` when a reader answered a question on the claims
77:   - One claim per finding, at the level of a figure panel or a reported
78:     number when the full text is available. Cover the paper's main findings,
80:   - `statement`: the finding in words. `source`: where the paper shows it,
83:   - `quote`: the sentence at `source` that states the finding, copied word
86:     finding shown only in a figure, quote the legend or the sentence of the
88:   - `inferred`: every finding has a quote or, when no sentence of the paper
94:     finding, one entry per test or interval: what it compares (`about`,
101:     Record only tests whose result is the finding. A significance threshold
105:     finding.
133:     adopts the reading the paper best supports, as an assumption, or blocks
136:     choice the paper does not make is marked as resting on an assumption.
147:   - `data`: what the paper's test of the finding uses, from the paper:
160:     its own findings, from its analysis of those data. Its findings on
181:paper's main findings each have a claim. The checker corrects what it can
211:blocked, `too_large` where the computation is what stopped it, saying how far
227:   assumption and also give results per session.
231:   why in the notebook's header. If versions differ in content the analysis
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; env/v/bin/python - <<'E'
s=open("nb1.py").read()
i=s.index("#%% labels ["); j=s.index("#%% code [finding-no-code]")
s=s[:i]+'''#%% labels [finding-channel-labels]
# One block per participant, before any cleaning. A heartbeat shows as a regular 8 to 16 Hz envelope (largest
# autocorrelation between 0.6 and 1.3 s); blinks and eye movements correlate with frontal magnetometers.
from scipy.signal import butter, sosfiltfilt
lb = []
for s in SUBS:
    raw, _, ext = M.stream_raw(files[M.mcd_runs(files, s)[2]])
    if not ext: continue
    w = min([raw.n_times // 5] + [len(v) for v in ext.values()])
    mags = [i for i, c in enumerate(raw.ch_names) if c.endswith("1")]
    f = lambda y: stats.zscore(sosfiltfilt(butter(4, (1, 16), "bandpass", fs=50, output="sos"), y[..., :w], axis=-1), axis=-1)
    x = f(raw.get_data(picks=mags)[:, ::5])
    for (_, c), v in ext.items():
        r = np.abs(x @ f(v)) / w; h = M.rhythm(v, 50.0)
        lb.append(dict(sub=s[4:], channel=c, rhythm=round(h[0], 2), period_s=round(h[1], 2), sensor=raw.ch_names[mags[r.argmax()]], r=round(r.max(), 2)))
lb = pd.DataFrame(lb)
print(lb.pivot(index="sub", columns="channel", values=["rhythm", "period_s", "sensor", "r"]).to_string())
b = lb.pivot(index="sub", columns="channel", values="rhythm")
print("most regular channel at a heartbeat's period, participants:", b.idxmax(axis=1).value_counts().to_dict(), "; median regularity:", b.median().round(2).to_dict())
'''+s[j:]
a='''j = al[al.row >= 0]
print("linked trials'''
assert s.count(a)==1
s=s.replace(a,'''print("largest correlation of a magnetometer with the eye channel (EOG062) and the heartbeat channel (EOG063), before and after the ICA components were removed:")
for s in SUBS:
    l = D[s]["log"][0]["left"]
    if l: print("   ", s[4:], {c: (l["before"][c], l["after"][c]) for c in ("EOG062", "EOG063")})
'''+a)
open("nb1.py","w").write(s)
E
sed 's/for l in ("logit", "probit"):/for l in ("logit",):/; s/enumerate(seeds("table1-time-constants"))/enumerate(seeds("table1-time-constants")[:1])/; s/for a in range(5):/for a in range(1):/' nb1.py > nb1d.py
export NUMBA_NUM_THREADS=2 OMP_NUM_THREADS=2
Q="dup swap missing eog code people fig4src fig3src clocks c_rt order fig3a_plot c_supp5 c_supp6 c_fig3c c_late c_late_beh c_late_rt trf c_A c_V c_cA c_cV c_cC c_cL c_tA c_tV c_tL c_tC trf_plot c_half c_four c_sens c_kept"
(SKIPCELLS="$Q labels" timeout 600 env/v/bin/python dev.py nb1d.py nb2q.py > h3.txt 2>&1 & SKIPCELLS="dup swap missing eog code people fig4src fig3src clocks c_rt order c_tau c_2bc c_diff c_corr" timeout 600 env/v/bin/python dev.py nb1d.py > h4.txt 2>&1 & wait)
grep -c Traceback h3.txt h4.txt; sed -n '/===== c_fig3b/,$p' h3.txt | grep -v ordinary | cut -c1-200; sed -n '/largest corr/,$p' h4.txt | cut -c1-220; date -u
```

**Agent calls Bash**

```bash
sed -n 322,347p docs/protocol.md; sed -n 383,400p docs/protocol.md; sed -n 453,612p docs/protocol.md; sed -n 632,640p docs/protocol.md; $TMPDIR/env/v/bin/python - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"))
print(json.dumps(s["properties"]["findings"],indent=0)[:5000])
E
```

```
h3.txt:0
h4.txt:0
===== c_fig3b [claim:fig3b-cluster-tracks-mcdcorr-causality] [claim:fig3b-no-mcdcorr-effect-order] [claim:fig3b-mcdcorr-by-task-interaction] [claim:cluster-no-mcdlag-effect]
BASE (both sides, RMS over sensors then mean over time, Table 1 time constants, mixed model), fT per SD:
 CORR CJ          1.8235
se CORR CJ       0.9100
p CORR CJ        0.0493
CORR TOJ         0.3743
se CORR TOJ      0.8054
p CORR TOJ       0.6436
CORR CJ-TOJ      1.4492
p CORR CJ-TOJ    0.2257
p CORR both      0.0675
LAG CJ          -0.6382
se LAG CJ        0.9347
p LAG CJ         0.4972
LAG TOJ         -1.9948
se LAG TOJ       0.7672
p LAG TOJ        0.0116
LAG CJ-TOJ       1.3565
[... 83 more lines not kept]
```

```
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
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > text.py <<'E'
# claim id -> outcome, short row, result text, measured, deviations, assumed, blocked_by, question
MEG = ["Epoch time zero is assumed to be the first sound or flash of each sequence, because the paper plots from stimulus onset and does not say whether the trigger or the first event is meant; the trigger is run as a variant.",
       "No baseline correction is assumed, as the Methods name none; -200 to 0 ms is run as a variant.",
       "The paper's preprocessing is rebuilt with MNE, signal space separation with an automatic search for noisy sensors, no alignment of head positions, and ICA components picked automatically (99% of the variance, at most two for the heartbeat and two for blinks), since the paper gives neither the sensors nor the components it removed. The channel named EOG063 is used as the heartbeat and EOG062 as the eye channel, which is what they hold.",
       "Two participants have fewer trials than the paper states, and one block deposited twice is used once."]
CL = ["Significance is from sign flips of the participant by sequence differences, assumed as the closest to the paper's wording; shuffled trial labels are run as a variant."]
DEP = ["Activity is taken from this attempt's own first clusters (left 736 to 876 ms, right 712 to 832 ms), which are much shorter than the paper's.",
       "Assumed measure, both sides, root mean square over the cluster's sensors at each time, then the mean over time; every other reading the criterion names is shown."]
LATE = ["Activity is taken from this attempt's own late clusters (left 1648 to 1752 ms, right 1600 to 1712 ms), which are much shorter than the paper's.", DEP[1]]
TRF = ["Assumed settings of the temporal response function, which the paper leaves open, are lags of 0 to 500 ms, ridge penalty chosen inside the training folds, evoked responses of each participant and sequence from 0 to 1000 ms, signals z-scored, and the cluster test over the 78 folds. Every other reading is shown, with the penalty fixed at the value most folds chose.",
       "The published time constants of Table 1 are used; the refitted ones are a variant."]
SRC = "The source localization needs FreeSurfer surfaces and a three-layer head model of each participant's MRI. FreeSurfer cannot be installed from the Python package index, where the locked environment of an entry comes from, and takes hours per participant. Nothing was computed."
C = {}
def add(i, outcome, res, measured=None, dev=(), assumed=False, blocked=None): C[i] = dict(outcome=outcome, res=res, measured=measured, dev=list(dev), assumed=assumed, blocked=blocked)
R, P, N, B = "reproduced", "partially_reproduced", "not_reproduced", "blocked"

add("judgments-weakly-correlated", R, "Over 78 participant and sequence pairs the slope of temporal order on causality judgments is 0.267 +- 0.076 (p = 0.0008), the printed 0.267. The mixed model and ordinary regression agree. The reverse regression gives 0.518 and z-scored judgments 0.372, both with the same p. Within participants the correlation over the six sequences runs from -0.23 to 0.82 and is negative in 2 of 13.", 0.267, ["The direction of the regression and the model are not stated. Temporal order on causality, unscaled, gives the printed value; all readings are significant."])
add("table1-time-constants", P, "The visual time constant exceeds the auditory one in 13 of 13 participants and the audiovisual one is the longest in 13 of 13, under both links and all five seeds. The means are 98.7, 69.5 and 991 ms (logistic link, first seed) against 126, 69 and 746 ms, so only the auditory mean is within tolerance. In 4 of 13 participants the best fit lies at a search bound, and these pull the means; the medians are 120.9, 83.2 and 397.9 ms. The fits have a higher likelihood than Table 1 in every participant. Seed 3 gives 104.6, 74.4 and 980.4 ms and the same outcome.", [98.7, 69.5, 991.0], ["The search bounds are not in the paper. 10 to 400 ms for the two unisensory constants and 50 to 3000 ms for the audiovisual one are assumed.", "Each participant is fitted alone, as Table 1 has a value for each.", "Table 1 does not name its participants. Its rows are taken in the order of the dataset's README, in which the published figure data match the judgments exactly."], True)
add("fig2b-mcdcorr-predicts-causality", P, "MCD_CORR predicts causality judgments with p far below 0.001 under every reading. With Table 1's time constants beta is 1.631 (within tolerance of 1.80) and R2 is 0.67 to 0.71 (outside tolerance of 0.92). With refitted constants beta is 2.162 (outside) and R2 is 0.93 to 0.98 (within). No combination has both. If sequences 2 and 6 are exchanged, Table 1's constants give R2 of 0.91 to 0.94 with beta 2.218.", [1.631, 0.679], ["R2 is not defined in the paper; eight readings are shown.", "Table 1's rows are taken in the order of the dataset's README."])
add("fig2c-mcdlag-predicts-order", R, "With Table 1's time constants beta is 0.994 and R2, as the squared correlation averaged over participants, is 0.763, both within tolerance of 1.02 and 0.81. Refitted constants give 1.014 and 0.778. Only R2 as 1 - SSE/SST of the mixed model, averaged over participants, is lower (0.486 and 0.501).", [0.994, 0.763], ["R2 is not defined in the paper. The squared correlation of observed and predicted proportions per participant is assumed; eight readings are shown.", "Table 1's rows are taken in the order of the dataset's README."], True)
add("corr-better-predictor-than-lag", P, "With refitted time constants MCD_CORR has the higher R2, by 0.169 +- 0.036 (paired p = 0.0005, 12 of 13 participants), which is outside the tolerance of 0.108 +- 0.05. With Table 1's constants there is no difference (-0.063 +- 0.068, p = 0.37, squared correlation). Exchanging sequences 2 and 6 under Table 1 gives 0.151 (p = 0.0001).", 0.169, ["The refitted time constants are assumed for this claim, because Table 1's constants do not reach the published R2 for causality on these data; results under Table 1 are shown.", "R2 is not defined in the paper; four readings are shown."], True)
add("suppfig2-rt-faster-causality", R, "Reaction times are 0.111 +- 0.0095 s longer in temporal order blocks (p = 1.3e-31, 11,319 trials) and longer in 12 of 13 participants (p = 0.012 over the 13 means). On log reaction times the difference is not significant (0.036 +- 0.028, p = 0.19).", None, ["Reaction times are assumed to be used as they are, without exclusions or transform, as the Methods name none; the log transform is a variant and is not significant."], True)
add("epochs-kept", R, "99.91% of epochs are kept on average (range over participants 99.73 to 100%), within tolerance of 98.9%, under both readings of the gradiometer limit. 18 of 19,274 epochs are rejected.", 99.91, MEG[2:])
add("fig3a-task-cluster", P, "There is a significant cluster of the paper's polarity on each side near 700 ms, left 736 to 876 ms (p = 0.0010) and right 712 to 832 ms (p = 0.0007), under five seeds and both permutation schemes. They are much shorter than the paper's (260 to 1250 and 540 to 1025 ms). Neither covers 700 ms and none of the four limits is within tolerance. Other clusters of either polarity are significant too, among them one of opposite sign on the left at 1180 to 1344 ms. The mean absolute field is larger in causality blocks on the left (24.9 against 22.4 fT) and smaller on the right (24.0 against 26.0 fT), so larger amplitude holds on one side only.", [736, 876, 712, 832], MEG + CL, True)
add("suppfig5-cluster-without-removal", P, "Without the unisensory removal the two clusters stay, left 732 to 876 ms (p = 0.0007) and right 708 to 832 ms (p = 0.0009). They do not cover 700 ms and no limit is within tolerance. Without the 1 Hz high-pass they are longer (424 to 968 and 584 to 1096 ms) and cover 700 ms, and one of four limits matches.", [732, 876, 708, 832], MEG + CL, True)
add("suppfig6-no-finger-effect", N, "Finger has a significant cluster (smallest p = 0.024, 424 to 480 ms) and so has its interaction with task (p = 0.008, 424 to 468 ms), under all five seeds. The task effect keeps a cluster at 716 to 836 ms with p of 0.042 to 0.050 over seeds. Without the unisensory removal the finger effects are stronger (p = 0.0003). Neither finger cluster overlaps the times of the first task cluster.", None, MEG + ["The F threshold of 6.76 and 13 participants as observations are the criterion's base.", "Effects of finger are tested by sign flips of each effect's contrast, assumed because the legend does not name the permutation scheme."], True)
add("fig3b-cluster-tracks-mcdcorr-causality", P, "Activity rises with MCD_CORR in causality blocks by 1.82 +- 0.91 fT per SD (p = 0.049), far below the printed 9.66. None of 36 combinations of readings is within tolerance with p < 0.05; 10 are positive with p < 0.05. The effect is at the edge of significance and depends on the readings.", 1.82, MEG + CL + DEP + ["Linear mixed model with a random intercept and Table 1's time constants, assumed as the base."], True)
add("fig3b-no-mcdcorr-effect-order", R, "In temporal order blocks activity is not related to MCD_CORR (0.37 +- 0.81 fT per SD, p = 0.64). Of 36 combinations 7 are significant, all but one with the signed measure or refitted time constants shown above.", None, MEG + CL + DEP, True)
add("fig3b-mcdcorr-by-task-interaction", N, "The slope is larger in causality blocks by 1.45 fT per SD, which is not significant (p = 0.23). None of 36 combinations has a significant interaction with the larger slope in causality blocks.", None, MEG + CL + DEP, True)
add("cluster-no-mcdlag-effect", P, "MCD_LAG is unrelated to activity in causality blocks (-0.64 fT per SD, p = 0.50) but related in temporal order blocks (-1.99 fT per SD, p = 0.012). Both tasks together give p = 0.028.", None, MEG + CL + DEP, True)
add("fig3c-activity-predicts-causal-report", R, "The interaction of activity and task is significant (0.098 log odds per SD, p = 0.014), and in causality blocks higher activity goes with more \"same cause\" responses (0.096 +- 0.037 per SD, p = 0.010). Both hold for all three measures with both sides; with the left side alone, the base measure gives p = 0.050 in causality blocks. An earlier version of this analysis, not run here, whose ICA left blinks in the data, gave no interaction (p = 0.60), so the result depends on the cleaning.", None, MEG + CL + DEP + ["Random intercept per participant, and the unisensory part subtracted from each trial, assumed as the criterion's base; variants are shown."], True)
add("fig3c-activity-not-predict-order-report", R, "In temporal order blocks activity does not predict the response (0.081 +- 0.042 log odds per SD, p = 0.052). This is just above the threshold and far from the printed p = 0.90. Without the 1 Hz high-pass p is 0.80.", None, MEG + CL + DEP, True)
add("suppfig4-late-cluster", N, "A late cluster is significant on each side, left 1648 to 1752 ms (p = 0.017) and right 1600 to 1712 ms (p = 0.014), under five seeds. Neither lasts to the end of the epoch, and only the right one starts within tolerance, so no side meets the criterion. The effect is there but is shorter. Without the 1 Hz high-pass, which the Methods state, both sides meet it (left 1480 to 1784 ms, p = 0.012; right 1448 to 1784 ms, p = 0.0035).", [1648, 1600], MEG + CL, True)
add("suppfig4-late-cluster-no-behavior-link", N, "Activity in the late clusters predicts the response in causality blocks (p = 0.047) and in temporal order blocks (p = 0.009), where the paper reports all p > 0.9. Without the 1 Hz high-pass it does in causality blocks only (p = 0.002, and 0.79 in temporal order blocks).", None, MEG + CL + LATE, True)
add("suppfig4-late-cluster-reaction-time", N, "Late activity is not related to reaction time in any of the three tests, (a) -3.5 ms per SD (p = 0.56), (b) with task as a covariate 2.0 ms (p = 0.74), (c) across participants r = 0.25 (p = 0.41). Without the 1 Hz high-pass (a) gives a slope of the opposite sign (11.9 ms per SD, p = 0.032).", None, MEG + CL + LATE + ["The paper names no test. Reading (a), its reaction time model with activity in place of task, is assumed; the other two agree."], True)
def trf(i, o, t, m): add(i, o, t, m, MEG + TRF, True)
trf("fig4b-audio-localizer-mcda", P, "MCD_A predicts the auditory blocks in a cluster of 97 sensors on both sides (p = 0.0001), positive in 13 of 13 participants. Rho is 0.261 in the cluster, 0.249 over all sensors and 0.500 at the best sensor, all above the printed 0.15. The cluster covers nearly the whole helmet, so its place cannot be compared.", 0.261)
trf("fig4b-visual-localizer-mcdv", P, "MCD_V predicts the visual blocks in a cluster of 99 sensors on both sides (p = 0.0001), positive in 13 of 13 participants. Rho is 0.428 in the cluster, 0.415 over all sensors and 0.729 at the best sensor, far above the printed 0.11. The cluster covers nearly the whole helmet and is not confined to posterior sensors.", 0.428)
trf("fig4b-causality-mcda", P, "MCD_A predicts the causality blocks in a cluster of 99 sensors on both sides (p = 0.0001), positive in 13 of 13 participants. Rho is 0.193 in the cluster, 0.188 over all sensors and 0.440 at the best sensor, outside tolerance of 0.14 and 0.16. Fitted to unisensory-free responses it is 0.156, which would be within tolerance.", 0.193)
trf("fig4b-causality-mcdv", P, "MCD_V predicts the causality blocks in a cluster of 98 sensors on both sides (p = 0.0001), positive in 13 of 13 participants. Rho is 0.384 in the cluster, 0.372 over all sensors and 0.689 at the best sensor, above the printed 0.18. With a penalty of 100 it is 0.170.", 0.384)
trf("fig4b-causality-mcdcorr", N, "MCD_CORR has no significant cluster in causality blocks (smallest p = 0.41; 0.41 to 0.43 over seeds). Mean rho over all sensors is -0.034 and the best sensor has 0.028, against the printed 0.18. Small clusters of 5 to 9 sensors are significant in some readings (rho 0.05 to 0.10), and with unscaled signals a cluster of 92 sensors on both sides is (rho 0.114), so the result depends on settings the paper does not give.", 0.022)
trf("fig4b-causality-no-mcdlag", N, "MCD_LAG has a significant cluster in causality blocks (p = 0.0026, 11 mostly right frontal sensors; 0.0011 to 0.0026 over seeds). The effect is small, rho 0.065 in the cluster and -0.016 over all sensors, where the paper prints 0.01. From 0 to 1800 ms there is none (p = 0.13).", None)
trf("fig4b-order-mcda", P, "MCD_A predicts the temporal order blocks in a cluster of 98 sensors on both sides (p = 0.0001), positive in 13 of 13 participants. Rho is 0.186 in the cluster, 0.179 over all sensors and 0.380 at the best sensor, above the printed 0.13. With refitted time constants it is 0.142.", 0.186)
trf("fig4b-order-mcdv", P, "MCD_V predicts the temporal order blocks in a cluster of 100 sensors on both sides (p = 0.0001), positive in 13 of 13 participants. Rho is 0.391 in the cluster, 0.383 over all sensors and 0.684 at the best sensor, above the printed 0.16.", 0.391)
trf("fig4b-order-mcdlag", N, "MCD_LAG has no significant cluster in temporal order blocks (smallest p = 0.11; 0.11 to 0.12 over seeds). Mean rho over all sensors is -0.021 and the best sensor has 0.072, against the printed 0.12. Several other readings give small significant clusters with rho of 0.04 to 0.11, left or right.", 0.062)
trf("fig4b-order-mcdcorr", N, "MCD_CORR has no significant cluster in temporal order blocks (smallest p = 0.16; 0.15 to 0.16 over seeds). Mean rho over all sensors is -0.032 and the best sensor has 0.055, against the printed 0.17. As in causality blocks, some readings give small significant clusters, and unscaled signals give one of 91 sensors on both sides (rho 0.112).", 0.041)
trf("suppfig7-stable-across-halves", N, "MCD_CORR is not significant in either half in either task (0 to 500 and 500 to 1000 ms), under all five seeds. MCD_A and MCD_V are significant in both halves in both tasks (p = 0.0001). MCD_LAG is significant in both halves in causality blocks and in the early half only in temporal order blocks.", None)
trf("suppfig8-stable-ambiguous-stimuli", N, "With the four ambiguous sequences MCD_A and MCD_V are significant in both tasks, but MCD_CORR is in neither, and MCD_LAG is in causality (p = 0.014) and not in temporal order blocks, the reverse of the paper's pattern. Four of eight agree. The four sequences used are the four closest to 0.5 in the temporal order task.", None)
add("suppfig9-sensitivity", R, "All 22 combinations above the line of the figure have an average t with p < 0.05, under all five seeds, and so do all 24 combinations with 10,500 trials or more. The full data give t = 3.37. Below the line 29 of 68 combinations are significant as well. The cluster is defined on the full data, so the analysis is circular.", None, MEG + CL + ["The line is read from the figure, from 13 participants with 65 repetitions to 7 with 150.", "Degrees of freedom of 6 per participant minus 1 and no correction are assumed, as in the criterion's base.", "The cluster is this attempt's own, shorter than the paper's. Where a participant has fewer trials than a cell asks for, all are used."], True)
add("fig3d-cluster-sources", B, SRC, blocked="not_runnable")
add("suppfig4-late-cluster-sources", B, SRC, blocked="not_runnable")
add("fig4c-unit-sources", B, SRC, blocked="not_runnable")
add("fig4c-mcdlag-no-source", B, "The paper names no test or threshold for the absence of a source, and its code, which could give one, is not in the dataset. The source maps the criterion asks to show need the FreeSurfer step that could not be run. Question for the authors, by what test was the MCD_LAG fit found to have no consistent source?", blocked="methods_underspecified")

F = [
 dict(kind="metadata_error", severity="critical", out="channel-labels", s="In the 11 participants with EOG and ECG channels the names and types do not match what the channels hold. The channel named EOG063 carries the heartbeat (the most regular of the three at a heartbeat's period in 11 of 11, strongest mostly over the lower right of the helmet), EOG062 follows frontal sensors as an eye channel does, and ECG064 is the clearest heartbeat in nobody. An automatic removal of blinks that trusts the types removes heartbeats and leaves the blinks in."),
 dict(kind="metadata_error", severity="critical", out="stimulus-names", s="Two of the six stimuli have exchanged names in the two places that name them. Codes ending in 2 are DC and codes ending in 5 are AV in the events files and the README, and the reverse in sourcedata/behavioral_data.txt. The numeric codes agree trial by trial. Joining MEG and behavior by stimulus name mixes up two stimuli."),
 dict(kind="other", about="data", severity="critical", out="duplicate-run", versions=["1.0.0", "1.0.1"], s="sub-Mp150285 run-05 is a byte-identical copy of run-03 with the same events. The participant has three temporal order blocks in the behavior file and, counting the copy, four in the MEG. Using all runs counts 150 trials twice."),
 dict(kind="data_missing", severity="major", out="missing-blocks", s="sub-Jl150443 has two temporal order blocks in place of three, in the MEG and in the behavior. sub-Mm150194 has no behavior for its second causality block, whose MEG has 119 trials. In all there are 19,274 MEG trials where the paper states 19,500."),
 dict(kind="data_missing", severity="major", out="no-code", s="The paper's Data availability statement says its custom code is deposited in the dataset. The dataset holds no code."),
 dict(kind="metadata_insufficient", severity="major", out="sequence-timings", s="The times of the sounds and flashes in the six sequences are not in the dataset, and neither is which code is which sequence. They are in the paper's Supplementary Table 1, and the photodiode channel MISC005 identifies the codes, with flashes within 2 to 4 ms of the table's second row."),
 dict(kind="data_missing", severity="minor", out="no-eog-ecg", s="sub-Ab140232 and sub-Mm150194 have no EOG or ECG channels, though the README says both were recorded. The README also says bad MEG channels were marked by hand, but no channel of any run is marked."),
 dict(kind="metadata_error", severity="minor", out="participants", s="participants.tsv lists the empty room recording as a participant of 88 years. Without it there are 9 women, mean age 24.8 and range 21 to 33, where the paper states 10 women, mean 25.8 and range 22 to 34."),
 dict(kind="other", about="data", severity="major", out="fig4-source", s="In sourcedata/fig4.csv the MCD_LAG scores labeled as causality blocks are the same numbers as those labeled auditory only and visual only (mean -0.030, where the paper prints 0.01), and the MCD_CORR scores of auditory only and visual only are the same numbers too."),
 dict(kind="other", about="data", severity="minor", out="fig3b-source", s="sourcedata/fig3b.csv does not give the printed slopes. The mixed model gives 4.50 +- 1.82 fT in causality and 0.93 +- 2.31 in temporal order blocks, where the paper prints 9.66 and 2.37. Its activity has negative values (19 and 25 of 78), though the legend calls it a root mean square."),
 dict(kind="methods_unavailable", s="Question for the authors. Was the 1 Hz high-pass of the Methods applied to the evoked responses of Figure 3A and Supplementary Figures 4 and 5, and was a baseline subtracted? The published clusters last up to about 1 s. With the high-pass they last 120 to 140 ms here; without it, and with a baseline, those of Supplementary Figures 4 and 5 come closer to the published limits."),
 dict(kind="methods_unavailable", out="table1-sequences", s="Question for the authors. Which sequence was each stimulus code taken to be when the model was fitted, and which participant is each row of Table 1? Table 1 fits the judgments better when the responses to sequences 2 and 6, the two stimuli whose names are exchanged between files, are swapped (negative log likelihood 5325 against 5797), and R2 for causality then comes close to the published 0.92."),
 dict(kind="methods_unavailable", s="Question for the authors. What were the lags, the ridge penalty, the scaling of signals, the unit of the permutation test and the sensors behind each rho of the temporal response functions in Figure 4? The significance of MCD_CORR and MCD_LAG depends on these choices here."),
 dict(kind="methods_unavailable", s="Question for the authors. What is the measure of activity in Figure 3B and 3C (root mean square or signed field, over which sensors and times), and which test relates the second cluster to reaction time? Which sensors and ICA components were removed?"),
 dict(kind="paper_inconsistency", s="The paper prints two values for the fit of MCD_A in causality blocks (0.14 in the Results, 0.16 in the legend of Figure 4) and places the MCD_LAG cluster of temporal order blocks on the left in one passage and on the right in another."),
]
E
cat > build.py <<'E'
import re,yaml,nbformat as nbf,textwrap
from text import *
ROOT=" E=ROOT+"/entries/lerousseau-2022"; NB="reproduce_lerousseau_2022.ipynb"
cl=yaml.safe_load(open(ROOT+"/claims/lerousseau-2022.yaml"))["claims"]; ids=[c["id"] for c in cl]
assert set(ids)==set(C),(set(ids)^set(C))
ST={c["id"]:" ".join(c["statement"].split()) for c in cl}
LAB={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced"}
lab=lambda i: LAB.get(C[i]["outcome"]) or "Blocked ("+C[i]["blocked"].replace("_"," ")+")"
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
cells={}
for f in ("nb1.py","nb2.py"):
    for c in re.split(r"(?m)^#%% ",open(f).read())[1:]:
        h,b=c.split("\n",1); n,*t=h.split(" ",1); cells[n]=(re.findall(r"\[(.+?)\]",t[0]) if t else [],b.rstrip("\n"))
cells["clocks"]=(["finding-sequence-timings"],cells["clocks"][1]); cells["order"]=(["finding-table1-sequences"],cells["order"][1])
used=set(); out=[]
def md(s): out.append(nbf.v4.new_markdown_cell(s))
def code(n):
    t,b=cells[n]; c=nbf.v4.new_code_cell(b); c.metadata=nbf.from_dict({"tags":t} if t else {}); out.append(c); used.add(n)
table=lambda: "| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {ST[i].replace('|','/')} (`{i}`) | {lab(i)} |" for i in ids)
md(f"""# Pesnot Lerousseau et al. (2022) from OpenNeuro ds003922

Tests the claims of Pesnot Lerousseau, Parise, Ernst and van Wassenhove (2022), "Multisensory correlation computations in the human brain identified by a time-resolved encoding model", Nature Communications, [doi:10.1038/s41467-022-29687-6](https://doi.org/10.1038/s41467-022-29687-6).

Dataset: OpenNeuro ds003922, snapshot 1.0.1, [doi:10.18112/openneuro.ds003922.v1.0.1](https://doi.org/10.18112/openneuro.ds003922.v1.0.1). It is the latest snapshot and the one whose README gives the paper. Snapshot 1.0.0 differs only in the source data tables, README, CHANGES and dataset description. Every file is read by its version in this snapshot and kept in memory; the next cell prints the identifiers of the tables used, and the identifiers of two recordings are printed with the duplicate found below.

The claims file was written from the version of record as served by PubMed Central (PMC9072402), the Supplementary Information, the Peer Review File and the Reporting Summary. No code was available.

Thirteen people saw and heard the same six sequences of five sounds and five flashes and judged whether the two streams had a common cause (causality judgment, CJ) or which came first (temporal order judgment, TOJ). The Multisensory Correlation Detector (MCD) turns each sequence into a correlation signal (MCD_CORR) and a lag signal (MCD_LAG).

| Claim | Status |
|---|---|
"""+"\n".join(f"| `{i}` | {'blocked' if C[i]['outcome']=='blocked' else 'tested'} |" for i in ids)+"""

The helpers are `mcd.py` (the model, its fit and the mixed models), `meg_io.py` (streaming and preprocessing) and `meg_stats.py` (evoked responses, permutation tests and temporal response functions). Each says which passage of the paper a step comes from. Random seeds are the CRC-32 of the claim's name plus 0, 1000, 2000, 3000 and 4000.""")
code("setup"); code("load")
md("## Data check\n\nTrials per participant and task, what the preprocessing did, the ranges of the variables used, and the link between MEG trials and responses. The gradiometers and magnetometers are in T/m and T, and the fields below are magnetometer signals in fT.")
code("sanity")
md("The trigger codes are linked to the sequences of Supplementary Table 1 by the flashes the photodiode recorded."); code("clocks")
md("### Problems in the dataset\n\nOne cell each."); 
for n in ("dup","swap","labels","missing","eog","code","people","fig4src","fig3src","order"): code(n)
def sec(title,names,cs,pre=""):
    md(f"## {title}\n\n"+"\n\n".join(f"> {ST[i]} (`{i}`)" for i in cs)+(("\n\n"+pre) if pre else ""))
    for n in names: code(n)
    for i in cs: md(f"**Result: {lab(i).lower()}.** "+(f"(`{i}`) " if len(cs)>1 else "")+C[i]["res"])
sec("Judgments in the two tasks",["c_corr"],["judgments-weakly-correlated"])
sec("Time constants of the model",["c_tau"],["table1-time-constants"])
sec("The model predicts the judgments",["c_2bc"],["fig2b-mcdcorr-predicts-causality","fig2c-mcdlag-predicts-order"],"T1 are the time constants of Table 1, T2 those fitted above. The third set exchanges sequences 2 and 6, the two stimuli whose names differ between files.")
sec("Correlation against lag",["c_diff"],["corr-better-predictor-than-lag"])
sec("Reaction times",["c_rt"],["suppfig2-rt-faster-causality"])
sec("Epochs kept",["c_kept"],["epochs-kept"])
md("## Evoked responses\n\nThe base has time zero at the first sound or flash and no baseline. A variant leaves out the 1 Hz high-pass of the Methods."); code("evoked")
sec("The task effect near 700 ms",["c_fig3a","fig3a_plot"],["fig3a-task-cluster"],"P1 flips the sign of participant by sequence differences, P2 shuffles the task labels of trials. The sign is that of the t value, CJ less TOJ. Shading in the figure is two standard errors over participants.")
sec("The task effect without the unisensory removal",["c_supp5"],["suppfig5-cluster-without-removal"])
md("Activity of every trial in the clusters, for the claims below."); code("trials")
sec("The responding finger",["c_supp6"],["suppfig6-no-finger-effect"])
sec("Cluster activity and the model",["c_fig3b"],["fig3b-cluster-tracks-mcdcorr-causality","fig3b-no-mcdcorr-effect-order","fig3b-mcdcorr-by-task-interaction","cluster-no-mcdlag-effect"])
sec("Cluster activity and the response",["c_fig3c"],["fig3c-activity-predicts-causal-report","fig3c-activity-not-predict-order-report"])
sec("The late task effect",["c_late"],["suppfig4-late-cluster"])
sec("The late effect and the response",["c_late_beh"],["suppfig4-late-cluster-no-behavior-link"])
sec("The late effect and reaction time",["c_late_rt"],["suppfig4-late-cluster-reaction-time"])
md("## Temporal response functions\n\nThe model's units predict the evoked response of a left-out sequence. Rho is the correlation of predicted and measured responses, and its reference is 0, tested by flipping signs over folds."); code("trf")
for n,t,i in (("c_A","MCD_A in auditory blocks","fig4b-audio-localizer-mcda"),("c_V","MCD_V in visual blocks","fig4b-visual-localizer-mcdv"),("c_cA","MCD_A in causality blocks","fig4b-causality-mcda"),("c_cV","MCD_V in causality blocks","fig4b-causality-mcdv"),("c_cC","MCD_CORR in causality blocks","fig4b-causality-mcdcorr"),("c_cL","MCD_LAG in causality blocks","fig4b-causality-no-mcdlag"),("c_tA","MCD_A in temporal order blocks","fig4b-order-mcda"),("c_tV","MCD_V in temporal order blocks","fig4b-order-mcdv"),("c_tL","MCD_LAG in temporal order blocks","fig4b-order-mcdlag"),("c_tC","MCD_CORR in temporal order blocks","fig4b-order-mcdcorr")): sec(t,[n],[i])
md("The scores at each sensor."); code("trf_plot")
sec("Early and late halves",["c_half"],["suppfig7-stable-across-halves"])
sec("The four ambiguous sequences",["c_four"],["suppfig8-stable-ambiguous-stimuli"])
sec("Sensitivity to the amount of data",["c_sens"],["suppfig9-sensitivity"])
bl=[i for i in ids if C[i]["outcome"]=="blocked"]
md("## Blocked claims\n\n"+"\n\n".join(f"> {ST[i]} (`{i}`)\n\n{lab(i)}. {C[i]['res']}" for i in bl))
md("## Summary\n\n"+table()+f"""

{FAIL}

Differences from the paper's method

- The preprocessing is rebuilt with MNE. The sensors and ICA components the authors removed are not known, so an automatic choice is used. The choice matters. An earlier version, not run here, trusted the types of the EOG and ECG channels and left blinks in the data; its task clusters were longer and its links between activity and responses differed.
- After the cleaning used here one participant (Cb140229) keeps the same correlation with the eye channel and one (Lb160367) keeps a correlation of 0.25 with the heartbeat channel.
- The published clusters last up to about 1 s, those found here 120 to 140 ms. Without the 1 Hz high-pass of the Methods the late clusters meet the paper's limits, and those without the unisensory removal come closer.
- The settings of the temporal response functions are assumed. The significance of MCD_CORR and MCD_LAG depends on them.
- The source localizations are not run.

What was found about the dataset

"""+"\n".join(f"- {f['s']}" for f in F if f["kind"] not in ("methods_unavailable","paper_inconsistency")))
assert used==set(cells),set(cells)-used
nb=nbf.v4.new_notebook(cells=out); nb.metadata=nbf.from_dict({"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}})
for k,c in enumerate(nb.cells): c["id"]=f"cell-{k:03d}"
nbf.validate(nb); nbf.write(nb,f"{E}/{NB}")
n={k:sum(C[i]["outcome"]==k for i in ids) for k in ("reproduced","partially_reproduced","not_reproduced","blocked")}; print(n)
wr=lambda s: textwrap.fill(s,98)
open(E+"/README.md","w").write("# Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022) from OpenNeuro ds003922\n\n"+wr("Tests the findings of [Pesnot Lerousseau et al. (2022)](https://doi.org/10.1038/s41467-022-29687-6) on [OpenNeuro ds003922](https://doi.org/10.18112/openneuro.ds003922.v1.0.1), snapshot 1.0.1, which holds the MEG and the judgments of 13 people who judged the causality or the temporal order of the same audiovisual sequences.")+"\n\n"+table()+"\n\n"+wr(FAIL)+"\n\n"+wr("Checks made on the data. The photodiode links every trigger code to a sequence of the paper's Supplementary Table 1. The stimulus codes of MEG and behavior agree in all linked trials. One recording is deposited twice and is used once. The channel named EOG063 holds the heartbeat and is used as such.")+"\n\n"+wr("The attempt record, with the reasons and the differences from the paper's method, is [`attempts/lerousseau-2022-01.yaml`](../../attempts/lerousseau-2022-01.yaml).")+"\n\n- `reproduce_lerousseau_2022.ipynb`: the analysis. It takes about 35 minutes, half of it streaming\n  and cleaning about 80 GB of MEG, and needs about 11 GB of memory.\n- `meg_io.py`: streaming and preprocessing of the recordings, without writing files.\n- `meg_stats.py`: evoked responses, cluster permutation tests and temporal response functions.\n- `mcd.py`: the Multisensory Correlation Detector, its fit to judgments, and mixed models.\n")
rec=dict(schema_version=3,id="lerousseau-2022-01",datasets=[dict(archive="openneuro",id="ds003922",version="1.0.1",doi="10.18112/openneuro.ds003922.v1.0.1",relation="primary")],paper="doi:10.1038/s41467-022-29687-6",date="2027-01-01",entry="lerousseau-2022",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53059463454")),
 inputs=[dict(what="Times of the sounds and flashes of the six sequences (Supplementary Table 1) and the fitted time constants of the 13 participants (Table 1).",source="doi:10.1038/s41467-022-29687-6")],outcomes=[],findings=[])
for i in ids:
    c=C[i]; o=dict(claim=i,outcome=c["outcome"])
    if c["blocked"]: o["blocked_by"]=c["blocked"]
    else: o.update(notebook=NB,output="claim:"+i)
    if c["measured"] is not None: o["measured"]=c["measured"]
    q=""
    if c["assumed"]: q={"fig4b":" Open for the paper's authors, the lags, penalty, scaling, unit of test and sensors of the fits.","suppfig7":" Open for the paper's authors, the lags, penalty, scaling, unit of test and sensors of the fits.","suppfig8":" Open for the paper's authors, the lags, penalty, scaling, unit of test and sensors of the fits."}.get(i.split("-")[0]) or (" Open for the paper's authors, the baseline, the time zero, the high-pass of the evoked responses, the components removed and the measure of activity." if c["dev"][:1]==MEG[:1] else " Open for the paper's authors, the choice stated as assumed in the deviations.")
    o["notes"]=c["res"]+q
    if c["dev"]: o["deviations"]=c["dev"]
    if c["assumed"]: o["assumed"]=True
    rec["outcomes"].append(o)
for f in F:
    d=dict(kind=f["kind"],statement=f["s"])
    for k in ("about","severity","versions"):
        if k in f: d[k]=f[k]
    if "out" in f: d.update(notebook=NB,output="finding-"+f["out"])
    rec["findings"].append(d)
open(ROOT+"/attempts/lerousseau-2022-01.yaml","w").write(yaml.safe_dump(rec,sort_keys=False,width=98,allow_unicode=True))
import glob
for p in (E+"/"+NB,E+"/README.md",ROOT+"/attempts/lerousseau-2022-01.yaml",*glob.glob(E+"/*.py")):
    s=open(p).read(); print(p.split("/")[-1],len(s),{w:len(re.findall(w,s)) for w in ("—","–",r"\b[Rr]ather\b","Traceback")})
E
env/v/bin/python build.py && cd $OLDPWD; grep -n '"inputs"' -A22 schemas/attempt.schema.json | head -40; $TMPDIR/env/v/bin/python tools/entry.py check entries/lerousseau-2022 2>&1 | tail -30; grep -n "trial scheme\|permut\|def f_clusters" -A3 entries/lerousseau-2022/meg_stats.py | sed -n '1,60p'; date -u
```

```
{'reproduced': 8, 'partially_reproduced': 13, 'not_reproduced': 11, 'blocked': 4}
reproduce_lerousseau_2022.ipynb 99270 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
README.md 8569 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
lerousseau-2022-01.yaml 64556 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
meg_stats.py 22323 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
mcd.py 12207 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
meg_io.py 18787 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
740:    "inputs": {
741-      "description": "Everything the attempt used that is not in the dataset.",
742-      "type": "array",
743-      "items": {
744-        "type": "object",
745-        "additionalProperties": false,
746-        "required": [
747-          "what",
748-          "source"
749-        ],
750-        "properties": {
751-          "what": {
752-            "type": "string",
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; env/v/bin/python - <<'E'
s=open("text.py").read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R(" Neither finger cluster overlaps the times of the first task cluster.","")
R("7 are significant, all but one with the signed measure or refitted time constants shown above.","7 are significant, all with the signed measure.")
R("strongest mostly over the lower right of the helmet)","and most correlated with MEG2541 in 7 of 11)")
open("text.py","w").write(s)
E
env/v/bin/python build.py | head -1
cd  rm -rf entries/lerousseau-2022/__pycache__
unset OMP_NUM_THREADS NUMBA_NUM_THREADS OPENBLAS_NUM_THREADS; export PATH=$TMPDIR/env/v/bin:$PATH
date -u; python tools/entry.py all entries/lerousseau-2022 > $TMPDIR/all.txt 2>&1; echo "exit $?"; tail -15 $TMPDIR/all.txt | cut -c1-600; date -u; ls -la executed/lerousseau-2022; git status --short
```

```
{'reproduced': 8, 'partially_reproduced': 13, 'not_reproduced': 11, 'blocked': 4}
Fri Jan  1 03:15:23 UTC 2027
exit 0
Installed kernelspec registry-lerousseau-2022 in executed/lerousseau-2022/.venv/share/jupyter/kernels/registry-lerousseau-2022
0 error(s)
pass  reproduce_lerousseau_2022.ipynb  (2217 s)
Fri Jan  1 03:52:36 UTC 2027
total 864
drwxr-xr-x 3 runner runner   4096 Jan  1 03:52 .
drwxr-xr-x 3 runner runner   4096 Jan  1 03:15 ..
-rw-r--r-- 1 runner runner    325 Jan  1 03:52 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Jan  1 03:15 .venv
-rw-r--r-- 1 runner runner 864204 Jan  1 03:52 reproduce_lerousseau_2022.ipynb
-rw-r--r-- 1 runner runner    179 Jan  1 03:52 result.json
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
[... 7 more lines not kept]
```

**Agent**

The locked run passed in 37 minutes. Next I'll check every number in every conclusion against what the executed notebook actually printed.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > chk.py <<'E'
import nbformat,re
from text import C,F
nb=nbformat.read("executed/lerousseau-2022/reproduce_lerousseau_2022.ipynb",4)
O={};allt=""
for c in nb.cells:
    if c.cell_type!="code": continue
    t="".join(o.get("text","") if o.output_type=="stream" else str((o.get("data") or {}).get("text/plain","")) for o in c.outputs)
    if any(o.output_type=="error" for o in c.outputs): print("ERROR CELL")
    allt+=t
    for g in c.metadata.get("tags",[]): O[g]=O.get(g,"")+t
open("exec.txt","w").write("\n".join(f"@@@ {k}\n{v}" for k,v in O.items())); open("execall.txt","w").write(allt)
num=lambda s:[x for x in re.findall(r"-?\d+(?:,\d{3})*(?:\.\d+)?(?:e-\d+)?",s)]
for i,c in C.items():
    if c["outcome"]=="blocked": continue
    t=O["claim:"+i].replace(",",""); have=[float(x) for x in num(t)]
    miss=[]
    for x in num(c["res"]):
        x=x.replace(",","");v=float(x);d=len(x.split("e")[0].split(".")[1]) if "." in x else 0
        tol=0.5001*10**-d*(10**int(x.split("e")[1]) if "e" in x else 1)
        if not any(abs(abs(h)-abs(v))<=tol for h in have): miss.append(x)
    if miss: print(i,miss)
E
env/v/bin/python chk.py; for t in kept fig3b; do :; done
grep -n "min$\|min in all" execall.txt; sed -n '/@@@ claim:fig3a-task/,/@@@ claim:suppfig5/p' exec.txt | sed -n '1,14p;28,31p' | cut -c1-170; grep "cluster used" exec.txt | head -2 | cut -c1-260; grep -A8 "@@@ claim:suppfig6" exec.txt | cut -c1-210; grep -n "36 combinations" exec.txt | head -1 | cut -c1-420; grep "1-40\|ordinary   \|signed" exec.txt | grep "^ *\(both\|left\|right\)" | awk '$8<0.05' | head -9 | cut -c1-130; grep -A10 "@@@ claim:suppfig4-late-cluster$" exec.txt; grep "BASE, MCD\|smallest p over the five" exec.txt | cut -c1-200
```

```
judgments-weakly-correlated ['78', '2', '13']
fig2b-mcdcorr-predicts-causality ['0.001', '1.80', '0.92']
fig2c-mcdlag-predicts-order ['1.02', '0.81']
corr-better-predictor-than-lag ['0.108', '0.05']
suppfig2-rt-faster-causality ['11319']
epochs-kept ['98.9']
fig3c-activity-predicts-causal-report ['0.60']
fig3c-activity-not-predict-order-report ['0.90']
suppfig9-sensitivity ['0.05']
20:16.4 min
907:36.8 min in all
@@@ claim:fig3a-task-cluster
209 s for the trial shuffles

BASE, P1 sign flips: 8 clusters with p < 0.05, 5 with p <= 0.01
    - p = 0.0001, 1180 to 1344 ms, peak 1196, sensors 39 (left 33, right 6), mean position x -7.7, y 4.6 cm
    - p = 0.0007, 712 to 832 ms, peak 744, sensors 16 (left 1, right 15), mean position x 5.3, y -1.5 cm
    + p = 0.0010, 736 to 876 ms, peak 772, sensors 21 (left 21, right 0), mean position x -8.6, y -0.2 cm
    + p = 0.0052, 1144 to 1224 ms, peak 1164, sensors 22 (left 0, right 20), mean position x 4.6, y -5.9 cm
    + p = 0.0064, 1240 to 1320 ms, peak 1272, sensors 24 (left 1, right 22), mean position x 5.5, y -6.3 cm
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -A4 "^BASE:" exec.txt | cut -c1-170; grep -A13 "@@@ claim:suppfig9" exec.txt | tail -3; grep -A18 "@@@ claim:suppfig9" exec.txt | grep line -A3; sed -n '/@@@ claim:suppfig8/,/@@@ claim:suppfig9/p' exec.txt | cut -c1-130; sed -n '/@@@ claim:table1/,/@@@ claim:fig2b/p' exec.txt | head -11 | cut -c1-200; sed -n '/@@@ finding-sequence/,/@@@ finding-dup/p' exec.txt | head -3; sed -n '/@@@ finding-channel/,/@@@ finding-missing/p' exec.txt; sed -n '/@@@ claim:suppfig4-late-cluster-reaction/,/@@@ claim:fig4b-audio/p' exec.txt | grep "both  rms_time"; grep "removed$\|largest corr" -A12 exec.txt | head -14; grep -i "warn" execall.txt | head
env/v/bin/python - <<'E'
import nbformat,base64
nb=nbformat.read("executed/lerousseau-2022/reproduce_lerousseau_2022.ipynb",4);k=0
for c in nb.cells:
    for o in c.get("outputs",[]):
        if "image/png" in (o.get("data") or {}): open(f"fig{k}.png","wb").write(base64.b64decode(o.data["image/png"]));k+=1
        if o.output_type=="stream" and o.name=="stderr": print("STDERR",o.text[:200])
print(k,"figures")
E
```

```
BASE:
 removed sensors  measure  slope   sd_fT  inter  p_inter  p_LR_no_inter  p_LR_task_only     CJ  se_CJ   p_CJ    TOJ  se_TOJ  p_TOJ
    True    both rms_time  False 75.7074 0.0984   0.0138         0.0136          0.0003 0.0962 0.0373 0.0099 0.0805  0.0415 0.0523
all readings, 1-40 Hz:
 removed sensors  measure  slope    sd_fT  inter  p_inter  p_LR_no_inter  p_LR_task_only     CJ  se_CJ   p_CJ     TOJ  se_TOJ  p_TOJ
--
BASE:
 removed sensors  measure  slope   sd_fT  inter  p_inter  p_LR_no_inter  p_LR_task_only     CJ  se_CJ   p_CJ    TOJ  se_TOJ  p_TOJ
    True    both rms_time  False 75.7074 0.0984   0.0138         0.0136          0.0003 0.0962 0.0373 0.0099 0.0805  0.0415 0.0523
all readings, 1-40 Hz:
 removed sensors  measure  slope    sd_fT  inter  p_inter  p_LR_no_inter  p_LR_task_only     CJ  se_CJ   p_CJ     TOJ  se_TOJ  p_TOJ
--
BASE:
 removed sensors  measure  slope  sd_fT  inter  p_inter  p_LR_no_inter  p_LR_task_only     CJ  se_CJ   p_CJ   TOJ  se_TOJ  p_TOJ
    True    both rms_time  False 94.655 0.0932    0.025         0.0248          0.0007 0.0711 0.0358 0.0473 0.107  0.0409 0.0089
all readings, 1-40 Hz:
 removed sensors  measure  slope    sd_fT   inter  p_inter  p_LR_no_inter  p_LR_task_only      CJ  se_CJ   p_CJ     TOJ  se_TOJ  p_TOJ
12  1.60  1.99  2.26  2.43  2.66  2.80  2.99  3.14  3.24
13  1.65  2.09  2.34  2.55  2.76  2.92  3.10  3.25  3.37
line of the figure: 22 combinations; significant [22, 22, 22, 22, 22] over the five seeds; not significant (participants, repetitions): []
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/all readings, 1-40 Hz/{f=1} /all readings, low/{f=0} f' exec.txt | grep -E "^ *(both|left|right) .*(mixed|ordinary)" | awk '$9<0.05{print $1,$2,$3,$4,$9}'; grep -n "check_sss" -B2 -A8 $OLDPWD/entries/lerousseau-2022/*.py | head -40; cd $OLDPWD; ls -la scripts .idea | head; git ls-files scripts | head -3; grep -rn "0\.60\|earlier version" $TMPDIR/text.py $TMPDIR/build.py | cut -c1-80
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

```
both signed T1 mixed 0.037
both signed T2 mixed 0.019
both signed T2 ordinary 0.030
right signed T1 mixed 0.019
right signed T1 ordinary 0.025
right signed T2 mixed 0.008
right signed T2 ordinary 0.012
both signed T1 mixed 0.037
both signed T2 mixed 0.019
both signed T2 ordinary 0.030
right signed T1 mixed 0.019
right signed T1 ordinary 0.025
right signed T2 mixed 0.008
right signed T2 ordinary 0.012
both signed T1 mixed 0.037
both signed T2 mixed 0.019
both signed T2 ordinary 0.030
right signed T1 mixed 0.019
right signed T1 ordinary 0.025
right signed T2 mixed 0.008
[... 35 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; env/v/bin/python - <<'E'
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,"w").write(s)
E="entries/lerousseau-2022/"
ed("text.py",[("whose ICA left blinks in the data, gave no interaction (p = 0.60), so the result depends on the cleaning.","whose ICA left blinks in the data, gave no significant interaction with the base measure, so the result depends on the cleaning.")])
ed("build.py",[("keeps the same correlation with the eye channel","keeps a correlation of 0.29 with the eye channel"),("It takes about 35 minutes, half of it streaming","It takes about 37 minutes, 16 of them streaming")])
ed("nb2.py",[('''.set(title=f"{s} cluster, {c['ms'][0]} to {c['ms'][1]} ms", xlabel="x, m"''','''.set(title=f"{s}, {c['ms'][0]}-{c['ms'][1]} ms", xlabel="x, m"''')])
ed(E+"meg_io.py",[("the data to rounding (`check_sss`).","the data to rounding (`check_sss`, run while preparing and not in the notebook).")])
ed(E+"entry.yaml",[("runtime_minutes: 45","runtime_minutes: 37")])
E
env/v/bin/python build.py; cd  rm -rf entries/lerousseau-2022/__pycache__; grep -n "p = 0.60" -r entries/lerousseau-2022 attempts/lerousseau-2022-01.yaml
export PATH=$TMPDIR/env/v/bin:$PATH; date -u
python tools/entry.py all entries/lerousseau-2022 > $TMPDIR/all.txt 2>&1; echo "exit $?"; tail -3 $TMPDIR/all.txt | cut -c1-400
cp $TMPDIR/exec.txt $TMPDIR/exec_prev.txt; (cd $TMPDIR && env/v/bin/python chk.py); diff $TMPDIR/exec_prev.txt $TMPDIR/exec.txt | cut -c1-200 | head -40; date -u
```

```
{'reproduced': 8, 'partially_reproduced': 13, 'not_reproduced': 11, 'blocked': 4}
reproduce_lerousseau_2022.ipynb 99159 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
README.md 8569 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
lerousseau-2022-01.yaml 64451 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
meg_stats.py 22323 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
mcd.py 12207 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
meg_io.py 18832 {'—': 0, '–': 0, '\\b[Rr]ather\\b': 0, 'Traceback': 0}
Fri Jan  1 03:53:18 UTC 2027
exit 0
Installed kernelspec registry-lerousseau-2022 in executed/lerousseau-2022/.venv/share/jupyter/kernels/registry-lerousseau-2022
0 error(s)
pass  reproduce_lerousseau_2022.ipynb  (2210 s)
judgments-weakly-correlated ['78', '2', '13']
fig2b-mcdcorr-predicts-causality ['0.001', '1.80', '0.92']
fig2c-mcdlag-predicts-order ['1.02', '0.81']
corr-better-predictor-than-lag ['0.108', '0.05']
suppfig2-rt-faster-causality ['11319']
epochs-kept ['98.9']
fig3c-activity-not-predict-order-report ['0.90']
suppfig9-sensitivity ['0.05']
[... 9 more lines not kept]
```

**Agent**

The second clean run passed, and apart from two timing lines its printed output is identical to the first, so the results repeat exactly. Now the handover and final checks.

**Agent calls Bash**

```bash
export PATH=$TMPDIR/env/v/bin:$PATH
python tools/entry.py handover entries/lerousseau-2022 2>&1 | tail -12 | cut -c1-400; echo "--- check"; python tools/entry.py check entries/lerousseau-2022 2>&1 | tail -4
rm -rf entries/lerousseau-2022/__pycache__
ls -R executed/lerousseau-2022/handover | head -20; ls entries/lerousseau-2022
python - <<'E'
import nbformat,yaml,collections
nb=nbformat.read("entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb",4)
print("outputs committed:",sum(len(c.get("outputs",[])) for c in nb.cells if c.cell_type=="code"))
tags={t for c in nb.cells for t in c.metadata.get("tags",[])}
r=yaml.safe_load(open("attempts/lerousseau-2022-01.yaml")); print(collections.Counter(o["outcome"] for o in r["outcomes"]),len(r["findings"]))
print("tags missing:",[x["output"] for x in r["outcomes"]+r["findings"] if x.get("output") and x["output"] not in tags])
E
git status --short | grep -v "^?? \.\|scripts"; git diff --stat; date -u
```

```
wrote executed/lerousseau-2022/handover
--- check
0 error(s)
executed/lerousseau-2022/handover:
lerousseau-2022.yaml
mcd.py
meg_io.py
meg_stats.py
reproduce_lerousseau_2022.ipynb
README.md
entry.yaml
mcd.py
meg_io.py
meg_stats.py
reproduce_lerousseau_2022.ipynb
requirements.in
requirements.lock.txt
outputs committed: 0
Counter({'partially_reproduced': 13, 'not_reproduced': 11, 'reproduced': 8, 'blocked': 4}) 15
tags missing: []
[... 3 more lines not kept]
```

**Agent**

The reproduction attempt is finished. Of 36 claims, **8 are reproduced, 13 partially reproduced, 11 not reproduced and 4 blocked**. The locked entry ran cleanly twice with identical results, the checks give 0 errors, and the handover is built. I haven't committed anything or verified my own work.

## 1. Outcomes

| Claim | Outcome | Main number (paper's value) |
|---|---|---|
| judgments-weakly-correlated | Reproduced | 0.267 (0.267) |
| fig2c-mcdlag-predicts-order | Reproduced | beta 0.994, R2 0.763 (1.02, 0.81) |
| suppfig2-rt-faster-causality | Reproduced | 0.111 s faster; not significant on log reaction times |
| epochs-kept | Reproduced | 99.9% (98.9%) |
| fig3b-no-mcdcorr-effect-order | Reproduced | p = 0.64 |
| fig3c-activity-predicts-causal-report | Reproduced | interaction p = 0.014 |
| fig3c-activity-not-predict-order-report | Reproduced, barely | p = 0.052 (0.90) |
| suppfig9-sensitivity | Reproduced | 22 of 22 combinations |
| fig2b-mcdcorr-predicts-causality | Partial | beta and R2 never both match |
| corr-better-predictor-than-lag | Partial | 0.169 (0.108), refitted time constants only |
| table1-time-constants | Partial | 98.7 / 69.5 / 991 ms (126 / 69 / 746) |
| fig3a-task-cluster | Partial | left 736–876, right 712–832 ms (260–1250, 540–1025) |
| suppfig5-cluster-without-removal | Partial | left 732–876, right 708–832 ms |
| fig3b-cluster-tracks-mcdcorr-causality | Partial | 1.82 fT, p = 0.049 (9.66) |
| cluster-no-mcdlag-effect | Partial | holds in causality blocks only |
| fig4b audio and visual localizers | Partial (2) | rho 0.26, 0.43 (0.15, 0.11) |
| fig4b-causality-mcda, -mcdv | Partial (2) | 0.19, 0.38 (0.14, 0.18) |
| fig4b-order-mcda, -mcdv | Partial (2) | 0.19, 0.39 (0.13, 0.16) |
| suppfig6-no-finger-effect | Not reproduced | finger p = 0.024, interaction p = 0.008 |
| fig3b-mcdcorr-by-task-interaction | Not reproduced | p = 0.23 |
| suppfig4-late-cluster | Not reproduced | present on both sides, but too short |
| suppfig4-late-cluster-no-behavior-link | Not reproduced | p = 0.047 and 0.009 |
| suppfig4-late-cluster-reaction-time | Not reproduced | p = 0.56 |
| fig4b-causality-mcdcorr, fig4b-order-mcdcorr | Not reproduced (2) | no significant cluster |
| fig4b-causality-no-mcdlag | Not reproduced | significant cluster, p = 0.003 |
| fig4b-order-mcdlag | Not reproduced | no significant cluster, p = 0.11 |
| suppfig7 (halves), suppfig8 (four sequences) | Not reproduced (2) | MCD_CORR not significant |
| fig3d-cluster-sources, suppfig4-late-cluster-sources, fig4c-unit-sources | Blocked, `not_runnable` (3) | need FreeSurfer |
| fig4c-mcdlag-no-source | Blocked, `methods_underspecified` | no test named |

**The MEG results depend on artifact cleaning.** My first full analysis trusted the dataset's EOG/ECG labels, which are wrong, so blinks stayed in the data. I fixed that before settling any outcome. Cluster lengths, the fig3c interaction and the significance of MCD_CORR all changed, so treat those outcomes as fragile. After the fix, Cb140229 still correlates 0.29 with the eye channel and Lb160367 0.25 with the heartbeat channel.

## 2. Dataset, assumptions and questions

**Critical dataset problems**
- **Mislabelled channels:** `EOG063` holds the heartbeat in all 11 participants who have these channels, `EOG062` holds the eye signal, and `ECG064` is never the clearest heartbeat.
- **Swapped names:** two of the six stimuli have exchanged names between the events files and the behavior file.
- **Duplicate recording:** `sub-Mp150285` run-05 is a byte-identical copy of run-03.

**Major**
- One temporal order block is missing for `sub-Jl150443`, and one block of behavior for `sub-Mm150194`.
- The analysis code the paper says is in the dataset isn't there.
- Sequence timings are not in the dataset.
- In `fig4.csv`, the MCD_LAG scores for causality blocks are copies of the localizer scores.

**Minor**
- Two participants have no EOG/ECG channels.
- Participant ages and sexes differ slightly from the paper.
- `fig3b.csv` does not give the printed slopes.

**Main assumptions**
- Time zero is the first sound or flash, with no baseline correction.
- Noisy sensors and ICA components are chosen automatically.
- Settings of the temporal response functions (TRFs), search bounds for the time constants, and the measure of cluster activity are my choices.

**Questions for the paper's authors**
- Was the 1 Hz high-pass applied to the evoked responses? Without it, the late clusters meet the paper's limits.
- Which sequence was each stimulus code in the model fit, and who is each row of Table 1? Swapping sequences 2 and 6 fits Table 1 much better.
- What were the TRF lags, penalty, scaling, unit of test and sensors?
- How was cluster activity measured, and which sensors and components were removed?
- Which tests were used for the late cluster against reaction time, and for the missing MCD_LAG source?

I asked a reader nothing.

## 3. Protocol points

1. **Auxiliary channels:** the protocol says to check metadata against the data but doesn't mention EOG/ECG channels. I added a check, and it changed results.
2. **Dependent claims:** it doesn't say what to do when a claim relies on a cluster that only partly reproduced. I used my own clusters and recorded that as a deviation.
3. **Many open settings:** running every reading (step 1.6) isn't feasible in combination for the TRFs. I varied one setting at a time from a stated base.
4. **Which outcome when readings differ:** some criteria accept a match under any reading, while step 1.6 wants one adopted reading. I followed the criterion where it was explicit, and otherwise used the base and marked it `assumed`.
5. **Preprocessing seeds:** five seeds are required, but rerunning ICA five times doesn't fit the time limit. ICA used one seed; the tests used five.
6. **Software outside PyPI:** there is no guidance for tools such as FreeSurfer. I used `not_runnable`.
7. **Mismatched names:** it's unclear whether names that differ between two files count as `critical` when neither can be shown wrong. I rated it critical.
8. **Abandoned analyses:** numbers from outside the notebook can't go in the record, so the effect of the first cleaning is described there without values.

## 4. Runtime and failures

- **Runtime:** the notebook takes 37 minutes, 16 of them streaming and cleaning, and needs about 10 GB of memory.
- **Failures:** one development run was killed, most likely for lack of memory, because I ran two heavy halves at once. The entry runs them one after the other and was not affected.
- **Time limit:** the final rerun, needed after small text and plot-title edits, ended at 04:30, past your 04:20 mark but before 05:05. No claim was left untested for lack of time.

## End of run

95 turns, 258 minutes, $10.50 at API prices, result: success.
