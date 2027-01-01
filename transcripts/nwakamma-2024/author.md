# nwakamma-2024 · author · run 52951864508

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries claims attempts
```

**Agent calls Bash**

```bash
cat claims/nwakamma-2024.yaml docs/archives/openneuro.md README.md docs/design.md
```

```
<persisted-output>
Output too large (89.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d90de6e8-48d0-42e3-ab42-159f5c5f8280/tool-results/b81fmrozq.txt

Preview (first 2KB):
Thu Dec 31 11:30:43 UTC 2026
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
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat claims/nwakamma-2024.yaml docs/archives/openneuro.md; ls . paper entries claims attempts tools
```

```
<persisted-output>
Output too large (99.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d90de6e8-48d0-42e3-ab42-159f5c5f8280/tool-results/bbvr9jco9.txt

Preview (first 2KB):
# Claims for Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman & Morris (2024), "Slowing of
# Parameterized Resting-State Electroencephalography After Mild Traumatic Brain Injury",
# Neurotrauma Reports 5(1):448-461, doi:10.1089/neur.2024.0004, on OPENNEURO:ds003522.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1089-neur.2024.0004.txt, the version of record as served by PubMed Central
# (PMC11044859, JATS flattened), with main text, Methods, figure legends and Tables 1 to 3, and
# paper/10.1089-neur.2024.0004.supp-Suppl_Data.pdf, the supplement (3 pages, with Supplementary
# Table 1, Supplementary Figures 1 to 3, the text of S2, and a relative power table headed "Table 2",
# which the main text calls Supplementary Table S2). No PDF of the main article was supplied, so
# Figures 1 to 4 were read from their legends only; their numbers are in the text and tables. The
# supplement is not in the .txt file, so tools/claims_check.py run on the .txt alone cannot find
# values printed only there (Supplementary Tables 1 and 2, Supplementary Figure 3). They were read
# from the PDF. Findings that only the supplement states carry `inferred` and not `quote`.
# The Discussion sends the reader to the supplement for the loss of participants at month 4; the
[... 12 more lines not kept]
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

**Agent calls Bash**

```bash
sed -n 1,420p claims/nwakamma-2024.yaml
```

```
# Claims for Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman & Morris (2024), "Slowing of
# Parameterized Resting-State Electroencephalography After Mild Traumatic Brain Injury",
# Neurotrauma Reports 5(1):448-461, doi:10.1089/neur.2024.0004, on OPENNEURO:ds003522.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1089-neur.2024.0004.txt, the version of record as served by PubMed Central
# (PMC11044859, JATS flattened), with main text, Methods, figure legends and Tables 1 to 3, and
# paper/10.1089-neur.2024.0004.supp-Suppl_Data.pdf, the supplement (3 pages, with Supplementary
# Table 1, Supplementary Figures 1 to 3, the text of S2, and a relative power table headed "Table 2",
# which the main text calls Supplementary Table S2). No PDF of the main article was supplied, so
# Figures 1 to 4 were read from their legends only; their numbers are in the text and tables. The
# supplement is not in the .txt file, so tools/claims_check.py run on the .txt alone cannot find
# values printed only there (Supplementary Tables 1 and 2, Supplementary Figure 3). They were read
# from the PDF. Findings that only the supplement states carry `inferred` and not `quote`.
# The Discussion sends the reader to the supplement for the loss of participants at month 4; the
# supplement supplied has no such table.
#
# Code read. The paper links no analysis code ("custom-written scripts within MATLAB 2020b" and a
# JupyterLab notebook are not shared). The two public packages it names were read for defaults.
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,760p claims/nwakamma-2024.yaml
```

```
observed. The group-averaged first peak is considered to fall within the canonical alpha range
    (8–12 Hz) and the second within the canonical beta1 range (13–21 Hz)
  criterion: Parts A to C of the header. How the group-level peaks were found is not stated. The
    readings are (a) the group mean of the participants' alpha (5 to 15 Hz) and beta (16 to 31 Hz)
    centre frequencies, as in Table 2; (b) a FOOOF fit, with the same settings, to the mean
    whole-brain spectrum of each group, taking its two peaks of highest aperiodic-adjusted power.
    Reproduced when, in both groups, one peak is within 8 to 12 Hz and the other within 13 to 21
    Hz under either reading. Partially reproduced when that holds in one group only.
- id: table2-whole-brain-periodic-no-difference
  statement: In the whole brain, the centre frequency, aperiodic-adjusted power and bandwidth of the
    alpha and beta peaks do not differ between the mTBI and control groups.
  source: Results, Differences in periodic activity, paragraph 1; Table 2, whole brain
  quote: No significant between-group differences of periodic activity in week 2 whole-brain center
    peak frequency, aperiodic-adjusted power, or bandwidth at detected peaks within the alpha or
    beta1 range were found
  statistics:
  - about: alpha centre peak frequency
    test: binomial logistic regression
    statistic: log(odds) = 0.407
    p: 0.094
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 760,1300p claims/nwakamma-2024.yaml
```

```
source: Discussion, paragraph 4; Table 2 and the supplement's Table 2, frontoparietal
  quote: Slowing of alpha center peak frequency, accounting for the aperiodic component, was more
    pronounced than the slowing of canonical alpha peak frequency. This difference was observed
    within the FP network ROI, but not the whole brain
  depends_on:
  - fig2-fp-alpha-frequency-slower
  - supp-canonical-alpha-peak-slower
  criterion: The paper reports no test and does not say how the two are compared. The readings are
    (a) the difference in group means, control minus mTBI, in Hz (0.716 for the parameterized and
    0.420 for the canonical frequency from the two tables); (b) the log odds of part D (0.592
    against 0.529). Reproduced when the FP-ROI value is larger for the parameterized frequency
    under either reading, with mTBI slower in both. The second quoted sentence can mean that the
    extra slowing, or the group difference itself, is absent in the whole brain; the whole-brain
    values are reported (from the tables 0.374 against 0.406 Hz, 0.407 against 0.556) and do not
    decide the outcome.
- id: fig3-composite-lower
  statement: At week 2 the mTBI group has a lower executive composite score than controls (0.614
    against 0.974).
  source: Results, Differences in cognition, paragraph 1; Figure 3 left; Table 3
  quote: Significant differences in week 2 verbal fluency subscore ... and the EF composite scores
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
wc claims/nwakamma-2024.yaml; cat docs/archives/openneuro.md; ls . paper entries claims attempts tools; cat README.md | head -80
```

```
<persisted-output>
Output too large (52.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d90de6e8-48d0-42e3-ab42-159f5c5f8280/tool-results/b4mshrf6m.txt

Preview (first 2KB):
  988  8390 54489 claims/nwakamma-2024.yaml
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
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,200p docs/archives/openneuro.md; ls . paper entries claims attempts tools papers
```

````
<persisted-output>
Output too large (44.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d90de6e8-48d0-42e3-ab42-159f5c5f8280/tool-results/bhfswih37.txt

Preview (first 2KB):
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
[... 18 more lines not kept]
````

**Agent calls Bash**

```bash
ls -la entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d90de6e8-48d0-42e3-ab42-159f5c5f8280/tool-results/bk2isfyr2.txt

Preview (first 2KB):
total 156
drwxr-xr-x   2 runner runner  4096 Dec 31 11:11 .
drwxr-xr-x 761 runner runner 32768 Dec 31 11:11 ..
-rw-r--r--   1 runner runner  2144 Dec 31 11:11 README.md
-rw-r--r--   1 runner runner   907 Dec 31 11:11 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 31 11:11 omr.py
-rw-r--r--   1 runner runner 79403 Dec 31 11:11 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 31 11:11 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 31 11:11 requirements.lock.txt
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
cat paper/*.txt | sed -n '/Methods/,$p' | cut -c1-3000 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,400p attempts/fouke-2025-01.yaml | head -c 24000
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

**Agent calls Bash**

```bash
sed -n 55,80p docs/archives/openneuro.md; ls paper tools papers questions | grep -v yaml | head -50; ls claims entries attempts| wc -l; cat papers/datasets/nwakamma-2024.yaml; ls papers/author-notes papers/author-notes/nwak* 2>&1 | head; git status --short | head; python --version; nproc; free -g | head -2; cat entries/fouke-2025/README.md | tail -25
```

```
neither is needed.
- **Checksums.** A file's `id` is its checksum: for an annexed file, a
  git-annex key, `MD5E-s<size>--<md5>.<ext>` or `SHA256E-s<size>--<sha256>.<ext>`;
  for a file in git, the git blob's SHA-1 (`sha1(b"blob <size>\0" + content)`,
  `git hash-object`). Give in the notebook header the snapshot's tag and the
  `id` of each file read. (The S3 ETag is an MD5 only for objects uploaded in
  one part, so do not rely on it.)
- **BIDS.** Start from `dataset_description.json`, the `README`,
  `participants.tsv` and its `participants.json`, then the task's `*_events.tsv`
  files and their JSON sidecars (`*_events.json`, `*_bold.json`, `*_eeg.json`),
  which a BIDS inheritance rule lets sit at the top level for all subjects.
  Behaviour is in `*_events.tsv` (trial conditions, responses, response
  times), in `*_beh.tsv`, or in `participants.tsv` (scores, ages); some
  datasets have none (a movie-watching fMRI study, a resting-state EEG one
  with only trigger codes), and their README may then describe the design in
  prose. Processed data, when any, are under `derivatives/<pipeline>/`, not
  always in BIDS. The BIDS validator's warnings are common and usually
  harmless; its errors (a missing coordinate system, a wrongly typed TSV
  value) are worth checking against the files read.
- **In an entry.** The entry names the dataset as `openneuro:<id>/<tag>`
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import requests,json
q='''{ snapshot(datasetId:"ds003522", tag:"1.1.0"){ created description{Name Authors ReferencesAndLinks HowToAcknowledge DatasetDOI} files(recursive:true){filename size annexed directory id urls}}}'''
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
json.dump(r,open("snap.json","w"))
s=r["data"]["snapshot"]; print(s["created"],s["description"])
fs=[f for f in s["files"] if not f["directory"]]
print(len(fs),sum(f["size"] for f in fs)/1e9)
import collections
print(collections.Counter(f["filename"].split("_")[-1] for f in fs))
for f in fs[:14]: print(f)
for f in fs:
    if "/" not in f["filename"] or "sub" not in f["filename"]: print(f["filename"],f["size"])
q='{dataset(id:"ds003522"){snapshots{tag created}}}'
print(requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json())
E
python3 -c "import requests,pandas,scipy" ; python3 ls.py; which uv
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests,pandas,scipy
ModuleNotFoundError: No module named 'requests'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json
ModuleNotFoundError: No module named 'requests'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Shell cwd was reset to
```

**Agent**

I've read the protocol, claims and paper. Next I'm setting up an environment and surveying the snapshot.

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q v --python 3.12 && uv pip install -q --python v/bin/python requests pandas numpy scipy statsmodels mne pywavelets matplotlib fsspec aiohttp h5py specparam==2.0.0rc1 2>&1 | tail -3; uv pip install -q --python v/bin/python fooof==1.0.0 2>&1 | tail -3; v/bin/python ls.py
```

```
2021-02-19T22:38:51.000Z {'Name': 'EEG: Three-Stim Auditory Oddball and Rest in Acute and Chronic TBI', 'Authors': ['James F Cavanagh', 'Davin Quinn'], 'ReferencesAndLinks': ['PMID: 31228481'], 'HowToAcknowledge': None, 'DatasetDOI': '10.18112/openneuro.ds003522.v1.1.0'}
1670 27.225423968
Counter({'channels.tsv': 200, 'coordsystem.json': 200, 'eeg.fdt': 200, 'eeg.json': 200, 'eeg.set': 200, 'electrodes.tsv': 200, 'events.json': 200, 'events.tsv': 200, 's2.m': 7, '3AOB.m': 4, 'JFC.m': 3, '3AOB.mat': 2, 'buttons.m': 2, 'CHECK.xlsx': 2, 'CHANGES': 1, 'README': 1, 'description.json': 1, '.gitattributes': 1, 'participants.json': 1, 'participants.tsv': 1, 'mTBIEEG.m': 1, 'stimuli/Support Files/PTB to send Triggers/PST to send Triggers.docx': 1, 'Triggers.m': 1, 'io.m': 1, 'stimuli/Support Files/PTB to send Triggers/inp.m': 1, 'stimuli/Support Files/PTB to send Triggers/inpoutx64.dll': 1, 'stimuli/Support Files/PTB to send Triggers/io64.mexw64': 1, 'stimuli/Support Files/PTB to send Triggers/outp.m': 1, 'stimuli/Support Files/JoyMEX/JoyMEX.cpp': 1, 'stimuli/Support Files/JoyMEX/JoyMEX.def': 1, 'stimuli/Support Files/JoyMEX/JoyMEX.vcproj': 1, 'VS2008.sln': 1, 'stimuli/Support Files/JoyMEX/LICENSE.txt': 1, 'stimuli/Support Files/JoyMEX/Readme.txt': 1, 'wGamePad.m': 1, 'stimuli/Support Files/JoyMEX/gamepad.txt': 1, 'stimuli/Support Files/JoyMEX/MATLAB/JoyMEX.m': 1, 'stimuli/Support Files/JoyMEX/MATLAB/JoyMEX.mexw32': 1, 'stimuli/Support Files/JoyMEX/MATLAB/JoyMEX.mexw64': 1, 'stimuli/Support Files/JoyMEX/MATLAB/JoyTest.m': 1, 'VEOG.xml': 1, 'EMG.xml': 1, '64.mat': 1, '60.mat': 1, '4BIDS.xlsx': 1, '4Bids.xlsx': 1, 'code/PATCH.m': 1, 'Thresh.m': 1, 'Process.m': 1, 'perrinX.m': 1, 'code/shadedErrorBar.m': 1, 'code/manuscript code/CronbachAlpha.m': 1, 'STANDALONE.m': 1, '4Revision.m': 1, 'ERPs.m': 1, 'CTs.mat': 1, '1D.m': 1, "3AOB'.txt": 1, 'code/manuscript code/cronbach.m': 1, 'Data.m': 1, 'Group.m': 1, 'rotate.m': 1, '.datalad/.gitattributes': 1, '.datalad/config': 1})
{'filena
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q --python v/bin/python openpyxl; cat > g.py <<'E'
import json,requests,io
s=json.load(open("snap.json"))["data"]["snapshot"]
U={f["filename"]:f for f in s["files"]}
def get(n):
    r=requests.get(U[n]["urls"][0]); r.raise_for_status(); return r.content
E
cat > a.py <<'E'
from g import *; import pandas as pd
for n in ["README","dataset_description.json","participants.json","CHANGES"]: print("==",n);print(get(n).decode())
print(pd.read_csv(io.BytesIO(get("participants.tsv")),sep="\t").to_string())
for n in ["code/STEP1_REST_JFC.m","code/Convert2BIDS_mTBICoBRE_3AOB.m"]: print("==",n);print(get(n).decode(errors="replace"))
E
v/bin/python a.py > a.txt; head -c 28000 a.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
from g import *; import pandas as pd
for n in ["code/BigAgg_4BIDS.xlsx","code/BigAgg_Quinn_4Bids.xlsx","code/QUALITY_CHECK.xlsx","code/QUINN_QUALITY_CHECK.xlsx"]:
    x=pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None)
    for k,d in x.items():
        print("==",n,k,d.shape); print(d.iloc[:7,:60].to_string(max_colwidth=22)[:6000]); print(list(d.iloc[0]))
E
v/bin/python b.py > b.txt; head -c 28000 b.txt
```

```
== README
3 stimulus auditory oddball data in control, sub-acute mild TBI, and chronic TBI.   Rest data is also included.   3AOB data published here: 10.1016/j.neuropsychologia.2019.107125.  FYI, same task as this different dataset: https://openneuro.org/datasets/ds003490/versions/1.1.0.   For CTL and sub-acute mTBI: Session 1 was from 3 to 14 days post-injury and was the only session with MRI. (MRI will be uploaded ...later).  Session 2 was ~2 months (1.5 to 3) and Session 3 was ~4 months (3 to 5) following Session 1.   For Chronic TBI, there was only one session for this study.   There was A LOT of subject attrition over timepoints.   Same samples as reported here: https://psycnet.apa.org/record/2020-66677-001   https://pubmed.ncbi.nlm.nih.gov/31344589/   https://pubmed.ncbi.nlm.nih.gov/31368085/  Task included in Matlab programming language.   Data collected 2016-2018 in the Center for Brain Recovery and Repair at the UNM Health Sciences Center.  Check the .xls sheet under code folder for *LOTS* more meta data.   Analysis scripts are included to re-create the paper.  - James F Cavanagh 02/17/2021
== dataset_description.json
{
    "Name": "EEG: Three-Stim Auditory Oddball and Rest in Acute and Chronic TBI",
    "ReferencesAndLinks": [
        "PMID: 31228481"
    ],
    "Authors": [
        "James F Cavanagh",
        "Davin Quinn"
    ],
    "License": "CC0",
    "BIDSVersion": "1.1.1",
    "DatasetDOI": "10.18112/openneuro.ds003522.v1.1.0"
}
== participants.json
{
  "participant_id": {
    "Description": "unique participant identifier"
[... 493 more lines not kept]
```

```
== code/BigAgg_4BIDS.xlsx S1 (94, 70)
      0      1               2      3       4            5                      6    7              8    9          10    11               12              13         14        15       16      17      18          19   20       21          22       23   24    25            26         27        28          29      30         31           32       33                34               35             36                    37               38   39           40                     41   42                43            44              45           46           47                     48                  49                 50              51                52                 53                   54        55        56        57        58                   59
0   URSI  SubID  ControlEquals1  HadCT  HadMRI  MRIComplete  DaysSinceInjuryVisit1  GCS  FemaleEquals1  Age  Ethnicity  Race  HandednessTotal  YearsEducation  NumDrinks  BDItotal  NSIsoma  NSIcog  NSIemo  PainRating  P_F  Anxiety  Depression  Fatigue  S_D  S_SR  PInteference  PIntesity  ApathyB4  DisinhibB4  ExecB4  ApathyNOW  DisinhibNOW  ExecNOW  FrsBeTotalBefore  FrsBeTotalAfter  HadHeadInjury     MechanismOfInjury  AgeAtHeadInjury  LOC  DurationLOC  DurationLOC_InMinutes  LOM  DazedDisoriented  UsingAlcohol  RivermeadTotal  TOMM_Trial1  TOMM_Trial2  TOPF_ComplexPredic...  TOPF_TotalStdScore  CodingScaledScore  DigitSpanTotal  DigitSpanForward  DigitSpanBackward  DigitSpanSequencing  HVLTR_T1  HVLTR_T2  HVLTR_T3  HVLTR_T4  DelayedRecallTscore
1  84858   3001               1     na       1            1                     na   na              0   25          1     3             -250              16          3         4        5       3      10           0   20        6           5        4   11    15             4          0        na          na      na         41           41       30                na               34              0                    na               na   na       
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c.py <<'E'
from g import *; import pandas as pd, numpy as np
import scipy.stats as st
x=pd.read_excel(io.BytesIO(get("code/BigAgg_4BIDS.xlsx")),sheet_name=None)
print(x["Notes"].to_string(max_colwidth=200))
P=pd.read_csv(io.BytesIO(get("participants.tsv")),sep="\t"); P["ur"]=P.URSI.str[-5:].astype(int)
d=x["S1"]; print(d.tail(6).iloc[:,:15].to_string())
c=["URSI","SubID","ControlEquals1","DaysSinceInjuryVisit1","GCS","FemaleEquals1","Age","YearsEducation","DurationLOC_InMinutes","LOC","Exec_Composite","Fluency_Fac","CogCtl_Fac","WM_Fac"]
t=d[c].copy(); t["inP"]=t.SubID.isin(P.Original_ID)
for s in ("S2","S3"):
    t[s+"comp"]=pd.to_numeric(x[s].Exec_Composite,errors="coerce").values; print(s,(x[s].SubID.values==d.SubID.values).mean())
qa=pd.read_excel(io.BytesIO(get("code/QUALITY_CHECK.xlsx")),sheet_name="QA"); 
t=t.merge(qa.iloc[:,:4],on="URSI",how="left")
fl=[f for f in U if f.endswith("_eeg.set")]
for s in (1,2,3): 
    h={P.set_index("participant_id").Original_ID[f[:7]] for f in fl if f"ses-0{s}" in f}; t[f"eeg{s}"]=t.SubID.isin(h).astype(int)
print(t.to_string())
P2=P.merge(d[c],left_on="Original_ID",right_on="SubID",how="left",suffixes=("","_x"))
print(P2[(P2.Group<2)&((P2.ur!=P2.URSI_x)|(P2.age!=P2.Age)|(P2.sex!=P2.FemaleEquals1)|(P2.Group!=P2.ControlEquals1))].to_string())
E
v/bin/python c.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > d.py <<'E'
from g import *
for n in ["code/PATCH.m","code/manuscript code/s1_Load_Data.m","code/manuscript code/s2_Kill_Data_s2.m","code/manuscript code/s3_Demographics_s2.m"]: print("==",n);print(get(n).decode(errors="replace"))
print(get("stimuli/Rest_3AOB_mTBIEEG.m").decode(errors="replace")[:9000])
E
v/bin/python d.py > d.txt; head -c 27000 d.txt
```

```
KEY           Unnamed: 1  Partial MRIs                                                                      Notes  Excludes                                                                                                                                                                                                   Reason
0   NaN    Follow up pending         87007                                   CVR complete, but did not work properly.   22988.0  Control with history of multiple TBIs. Assessment was discontinued part way through and participant was disenrolled. Completed all of COINS except handedness. Completed EEG. Did not complete MRI o...
1   NaN    Lost to follow up         89946                                   CVR complete, but did not work properly.   29316.0  Participant came to assessment in neckbrace, which prevented MRI and completion of EEG. Participant was disenrolled. Completed all of COINS and neuropsych and part of EEG, but data was not scored ...
2   NaN   Data not collected         96158                                              Everything but CVR completed.   48884.0                                          Participant was sent home 1 hour into assessment due to leg pain. New tattoo upon return prevented MRI. Participant was disenrolled. Only has partial EEG data.
3   NaN  Unable to calculate         75482                                               Everything but CVR complete.   69117.0                                                                                                                                                                                                   No LOC
4   NaN        Pending entry         85346                                              Everything but CVR completed.   89125.0                                                                                                                                                                                                   No LOC
5   NaN             Excluded  
[... 112 more lines not kept]
```

```
== code/PATCH.m
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%% PATCH
if subno<3003 && sess<2
    for ai=1:length(EEG.event)-1
        % This will find S & R's together
        if EEG.event(ai).latency == EEG.event(ai+1).latency
            temp_s=EEG.event(ai).type;
            temp_r=EEG.event(ai+1).type;
            if strmatch('S',temp_s(1)) && strmatch('R',temp_r(1))
                thegoods = (str2num(temp_r(2:end))*16) + str2num(temp_s(2:end)) ;
                if thegoods<100
                    EEG.event(ai).type=['S ',num2str(thegoods)];
                    EEG.event(ai+1).type='N999';  
                elseif thegoods>99
                    EEG.event(ai).type=['S',num2str(thegoods)];
                    EEG.event(ai+1).type='N999';  
                end
            else
                BOOM
            end
[... 508 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > e.py <<'E'
from g import *; import pandas as pd, numpy as np
import scipy.stats as st
x=pd.read_excel(io.BytesIO(get("code/BigAgg_4BIDS.xlsx")),sheet_name=None)
P=pd.read_csv(io.BytesIO(get("participants.tsv")),sep="\t")
d=x["S1"].copy(); d=d[d.Age.notna()]; d["eeg"]=d.SubID.isin(P.Original_ID)
print(d.groupby("ControlEquals1").agg(n=("Age","size"),nex=("Exec_Composite","count")))
def desc(m,l):
    print("##",l,m.sum())
    for g in (0,1):
        q=d[m&(d.ControlEquals1==g)]; dy=pd.to_numeric(q.DaysSinceInjuryVisit1,errors="coerce")
        print(g,len(q),"age %.2f %.2f"%(q.Age.mean(),q.Age.std()),"F",q.FemaleEquals1.sum(),"edu %.2f %.2f"%(q.YearsEducation.mean(),q.YearsEducation.std()),"days %.2f %.2f"%(dy.mean(),dy.std()),
         *["%s %.3f %.3f"%(c,q[c].mean(),q[c].std()) for c in ["Exec_Composite","Fluency_Fac","CogCtl_Fac","WM_Fac"]])
A=d.Age.notna(); desc(A,"all"); desc(d.eeg,"eeg"); desc(d.Exec_Composite.notna(),"exec")
for bad in ([3004,3056],[3024],[3004,3056,3024],[3053],[3053,3024]): desc(~d.SubID.isin(bad),bad)
E
v/bin/python e.py
```

```
n  nex
ControlEquals1         
0               58   58
1               33   32
## all 91
0 58 age 29.60 10.82 F 22.0 edu 13.48 2.18 days 10.21 3.39 Exec_Composite 0.608 0.554 Fluency_Fac 0.455 0.649 CogCtl_Fac 0.781 0.674 WM_Fac 0.295 0.660
1 33 age 30.24 11.08 F 17.0 edu 14.67 2.73 days nan nan Exec_Composite 0.968 0.456 Fluency_Fac 0.867 0.588 CogCtl_Fac 1.030 0.452 WM_Fac 0.517 0.707
## eeg 70
0 44 age 27.91 9.81 F 15.0 edu 13.23 2.00 days 10.23 3.53 Exec_Composite 0.641 0.535 Fluency_Fac 0.441 0.623 CogCtl_Fac 0.896 0.650 WM_Fac 0.321 0.637
1 26 age 29.96 11.32 F 13.0 edu 14.73 2.92 days nan nan Exec_Composite 0.982 0.492 Fluency_Fac 0.878 0.626 CogCtl_Fac 1.043 0.483 WM_Fac 0.570 0.731
## exec 90
0 58 age 29.60 10.82 F 22.0 edu 13.48 2.18 days 10.21 3.39 Exec_Composite 0.608 0.554 Fluency_Fac 0.455 0.649 CogCtl_Fac 0.781 0.674 WM_Fac 0.295 0.660
1 32 age 29.59 10.60 F 16.0 edu 14.78 2.70 days nan nan Exec_Composite 0.968 0.456 Fluency_Fac 0.867 0.588 CogCtl_Fac 1.030 0.452 WM_Fac 0.517 0.707
## [3004, 3056] 89
0 56 age 29.36 10.52 F 21.0 edu 13.52 2.16 days 10.29 3.37 Exec_Composite 0.594 0.539 Fluency_Fac 0.436 0.652 CogCtl_Fac 0.781 0.638 WM_Fac 0.283 0.650
1 33 age 30.24 11.08 F 17.0 edu 14.67 2.73 days nan nan Exec_Composite 0.968 0.456 Fluency_Fac 0.867 0.588 CogCtl_Fac 1.030 0.452 WM_Fac 0.517 0.707
## [3024] 90
0 57 age 29.68 10.90 F 21.0 edu 13.51 2.19 days 10.14 3.38 Exec_Composite 0.615 0.556 Fluency_Fac 0.461 0.653 CogCtl_Fac 0.786 0.679 WM_Fac 0.310 0.656
1 33 age 30.24 11.08 F 17.0 edu 14.67 2.73 days nan nan Exec_Composite 0.968 0.456 Fluency_Fac 0.867 0.588 CogCtl_Fac 1.030 0.452 WM_Fac 0.517 0.707
## [3004, 3056, 3024] 88
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > f.py <<'E'
from g import *; import pandas as pd, numpy as np, scipy.io as sio, fsspec
from concurrent.futures import ThreadPoolExecutor
fl=sorted(f for f in U if f.endswith("ses-01_task-ThreeStimAuditoryOddball_eeg.set"))
P=pd.read_csv(io.BytesIO(get("participants.tsv")),sep="\t").set_index("participant_id")
fl=[f for f in fl if P.Group[f[:7]]<2]
def one(f):
    ev=pd.read_csv(io.BytesIO(get(f.replace("_eeg.set","_events.tsv"))),sep="\t")
    ch=pd.read_csv(io.BytesIO(get(f.replace("_eeg.set","_channels.tsv"))),sep="\t")
    js=json.loads(get(f.replace("_eeg.set","_eeg.json")))
    return f,ev,ch,js
import pickle
R=list(ThreadPoolExecutor(8).map(one,fl)); pickle.dump(R,open("ev.pkl","wb"))
for f,ev,ch,js in R:
    v=ev["value" if "value" in ev else "trial_type"].astype(str)
    s=" ".join(f"{k}:{n}" for k,n in v.value_counts().items() if n>0)
    print(f[:7],P.Original_ID[f[:7]],P.Group[f[:7]],len(ch),js.get("SamplingFrequency"),round(js.get("RecordingDuration",0)),U[f.replace(".set",".fdt")]["size"],s[:170])
print(R[0][1].head(20).to_string()); print(R[0][2].to_string()); print(R[0][3])
E
v/bin/python f.py
```

```
sub-001 3044 0 65 500 965 125456500 S201:184 S  1:60 S  2:60 S  3:60 S  4:60 S202:38 S200:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-002 3009 1 65 500 1523 198029000 S201:184 S  1:60 S  2:60 S  3:60 S  4:60 S202:38 S200:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-003 3042 0 65 500 963 125151000 S201:184 S  3:60 S  4:60 S  1:60 S  2:60 S202:38 S200:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-004 3074 0 65 500 937 121790500 S201:184 S  3:60 S  4:60 S  1:55 S  2:55 S202:38 S200:38 boundary:1 S  6:1 S  7:1 S  8:1
sub-005 3076 0 65 500 938 121946500 S201:184 S  3:60 S  4:60 S  1:60 S  2:60 S202:38 S200:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-006 3034 0 65 500 970 126100000 S201:184 S  1:60 S  2:60 S  3:60 S  4:60 S200:38 S202:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-007 3019 1 65 500 1280 166426000 S201:184 S  1:60 S  2:60 S  3:60 S  4:60 S202:38 S200:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-008 3068 0 65 500 903 117448500 S201:184 S  3:60 S  4:60 S  1:60 S  2:60 S202:38 S200:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-009 3016 0 65 500 1111 144417000 S201:184 S  3:60 S  4:60 S  1:60 S  2:60 S200:38 S202:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-010 3070 0 65 500 1108 143988000 S201:184 S  1:60 S  2:60 S  3:60 S  4:60 S202:38 S200:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-011 3047 1 65 500 1017 132197000 S201:184 S  1:60 S  2:60 S  3:60 S  4:60 S200:38 S202:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-012 3058 0 65 500 983 127803000 S201:184 S  1:60 S  2:60 S  3:60 S  4:60 S200:38 S202:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-013 3054 0 65 500 964 125359000 S201:184 S  1:60 S  2:60 S  3:60 S  4:60 S200:38 S202:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-014 3025 1 65 500 1082 140647000 S201:184 S  3:60 S  4:60 S  1:60 S  2:60 S200:38 S202:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-015 3031 1 65 500 970 126093500 S201:184 S  3:60 S  4:60 S  1:60 S  2:60 S202:38 S200:38 boundary:1 S  5:1 S  6:1 S  7:1 S  8:1
sub-016 3051 1 65 500
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > h.py <<'E'
from g import *; import pandas as pd, numpy as np, itertools
x=pd.read_excel(io.BytesIO(get("code/BigAgg_4BIDS.xlsx")),sheet_name=None)
d=x["S1"]; d=d[d.Age.notna()]
V=["Age","FemaleEquals1","YearsEducation","Exec_Composite","Fluency_Fac","CogCtl_Fac","WM_Fac"]
def fit(q,tgt,sd,n,ids):
    m=[q[v].mean() for v in V]; s=[q[v].std() for v in V]
    m[1]=q.FemaleEquals1.sum()
    e=np.abs(np.array(m)-tgt)/np.array([.01,1,.01,.001,.001,.001,.001]); e2=np.abs(np.array(s)-sd)[[0,2,3,4,5,6]]/np.array([.01,.01,.001,.001,.001,.001])
    return e.sum()+e2.sum(), ids, np.round(m,3), np.round(s,3)
M=d[d.ControlEquals1==0]; C=d[d.ControlEquals1==1]
t=[29.25,22,13.48,.614,.440,.803,.317]; s=[10.82,0,2.16,.537,.620,.660,.634]
r=sorted((fit(M[~M.SubID.isin(c)],t,s,56,c) for c in itertools.combinations(M.SubID,2)),key=lambda z:z[0])[:4]
for a in r: print(a)
for k in (1,3):
    r=sorted((fit(M[~M.SubID.isin(c)],t,s,56,c) for c in itertools.combinations(M.SubID,k)),key=lambda z:z[0])[:2]
    for a in r: print(k,a)
t=[30.21,15,14.62,.974,.893,1.016,.496]; s=[11.25,0,2.76,.461,.578,.453,.708]
for dup in (0,1):
  Q=pd.concat([C]+[C[C.SubID==3013]]*dup)
  for k in (1,2,3):
    r=sorted((fit(Q[~Q.SubID.isin(c)],t,s,32,c) for c in itertools.combinations(C.SubID,k)),key=lambda z:z[0])[:3]
    for a in r: print("ctl dup",dup,k,a)
# duplicate score rows
for sh in ("S1","S2","S3"):
    q=x[sh]; num=q[["SubID","Exec_Composite","Fluency_Fac","CogCtl_Fac","WM_Fac"]].dropna()
    print(sh,num[num.duplicated(["Exec_Composite","Fluency_Fac","CogCtl_Fac","WM_Fac"],keep=False)])
a=x["S1"].iloc[:,45:]; print(x["S1"].loc[x["S1"].SubID.isin([3020,3023])].T.iloc[45:].to_string())
E
v/bin/python h.py
cat > i.py <<'E'
from g import *; import pandas as pd, numpy as np, scipy.io as sio, time, pickle
import requests
f="sub-027/ses-01/eeg/sub-027_ses-01_task-ThreeStimAuditoryOddball_eeg"
print(U[f+".fdt"]["id"],U[f.replace("027","028")+".fdt"]["id"])
import collections
c=collections.defaultdict(list)
for k,v in U.items():
    if k.endswith(".fdt"): c[v["id"]].append(k[:14])
print([v for v in c.values() if len(v)>1])
def rng(n,a,b): return requests.get(U[n]["urls"][0],headers={"Range":f"bytes={a}-{b-1}"}).content
t=time.time(); A=rng(f+".fdt",65*4*500*60,65*4*500*120); B=rng(f.replace("027","028")+".fdt",65*4*500*60,65*4*500*120); print(len(A),A==B,time.time()-t)
s=sio.loadmat(io.BytesIO(get(f+".set")),squeeze_me=True,struct_as_record=False)
E_=s.get("EEG",s); g=(lambda k:getattr(E_,k)) if "EEG" in s else (lambda k:s[k])
for k in ("nbchan","pnts","trials","srate","data","ref","comments","history","chanlocs"):
    try: v=g(k); print(k,v if k!="chanlocs" else [(q.labels,q.X,q.Y,q.Z) for q in v[:3]])
    except Exception as e: print(k,"ERR",e)
x=np.frombuffer(A,"<f4").reshape(-1,65).T; print(x[:3,:4],x.std(1).round(1))
print(get(f.replace("_eeg","_electrodes.tsv")).decode()[:400]); print(get(f.replace("_eeg","_coordsystem.json")).decode())
E
v/bin/python i.py
```

```
(np.float64(5.873047873028425), (3116, 3120), array([29.25 , 22.   , 13.482,  0.614,  0.441,  0.804,  0.317]), array([10.823,  0.493,  2.166,  0.537,  0.621,  0.661,  0.635]))
(np.float64(80.86591156558936), (3112, 3116), array([29.286, 21.   , 13.429,  0.622,  0.449,  0.807,  0.326]), array([10.842,  0.489,  2.061,  0.544,  0.639,  0.661,  0.636]))
(np.float64(83.77025398709512), (3012, 3116), array([29.411, 21.   , 13.482,  0.61 ,  0.449,  0.798,  0.307]), array([10.856,  0.489,  2.166,  0.531,  0.638,  0.659,  0.625]))
(np.float64(85.28117983689977), (3098, 3120), array([29.304, 22.   , 13.464,  0.607,  0.433,  0.801,  0.309]), array([10.884,  0.493,  2.182,  0.549,  0.627,  0.667,  0.652]))
1 (np.float64(109.53495759919926), (3116,), array([29.368, 22.   , 13.526,  0.627,  0.468,  0.805,  0.323]), array([10.763,  0.491,  2.172,  0.54 ,  0.647,  0.655,  0.631]))
1 (np.float64(115.173910418683), (3098,), array([29.421, 22.   , 13.509,  0.619,  0.459,  0.802,  0.315]), array([10.823,  0.491,  2.189,  0.552,  0.654,  0.661,  0.648]))
3 (np.float64(47.05895716027312), (3014, 3116, 3120), array([29.309, 22.   , 13.491,  0.614,  0.438,  0.804,  0.317]), array([10.914,  0.494,  2.185,  0.542,  0.626,  0.667,  0.641]))
3 (np.float64(52.18896091001049), (3066, 3116, 3120), array([29.273, 21.   , 13.436,  0.606,  0.435,  0.802,  0.317]), array([10.921,  0.49 ,  2.158,  0.538,  0.625,  0.667,  0.641]))
ctl dup 0 1 (np.float64(21.509501185608247), (3027,), array([30.344, 16.   , 14.625,  0.975,  0.893,  1.017,  0.497]), array([11.241,  0.508,  2.768,  0.462,  0.579,  0.453,  0.709]))
ctl dup 0 1 (np.float64(84.41372692594103), (3061,), array([30.156, 16.   , 14.625,  0.974,  0.889,  1.016,  0.548]), array([11.245,  0.508,  2.768,  0.462,  0.585,  0.452,  0.697]))
ctl dup 0 1 (np.float64(86.95912548461266), (3035,), array([30.312, 17.   , 14.781,  0.969,  0.898,  1.004,  0.497]), array([11.249,  0.507,  2.697,  0.463,  0.571,  0.434,  0.709]))
ctl dup 0 2 (np.float64(81.55343
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; mkdir -p hp; cat > hp.py <<'E'
import requests
from concurrent.futures import ThreadPoolExecutor
B="https://api.github.com/repos/PINE-Lab/HAPPE/git/trees/80a389a31a81a5446067df59542a7dddf3d17388?recursive=1"
t=requests.get(B).json()["tree"]
w=["happe_reduceLN.m","happe_detectBadChans.m","happe_wavThresh.m","happe_segRej.m","HAPPE_v3.m","happe_segment.m","happe_reref.m","happe_interpChans.m"]
ps=[x["path"] for x in t if x["path"].split("/")[-1] in w or ("lean" in x["path"] and x["path"].endswith(".m") and "ine" in x["path"])]
print(ps)
def f(p):
    r=requests.get("https://raw.githubusercontent.com/PINE-Lab/HAPPE/80a389a31a81a5446067df59542a7dddf3d17388/"+p.replace(" ","%20")); open("hp/"+p.split("/")[-1],"w").write(r.text)
list(ThreadPoolExecutor(8).map(f,ps))
E
timeout 60 v/bin/python hp.py; cd hp; wc -l *; cat happe_reduceLN.m happe_detectBadChans.m happe_wavThresh.m happe_segRej.m | grep -v '^%'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/hp; sleep 5; grep -n -i "filt\|resamp\|segment\|detrend\|reref\|interp\|wavThresh\|reduceLN\|detectBad\|segRej\|boundary\|selChan\|chanIDs\|File_Length" HAPPE_v3.m | cut -c1-170 | head -150
```

```
<persisted-output>
Output too large (35.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d90de6e8-48d0-42e3-ab42-159f5c5f8280/tool-results/bitdqv90a.txt

Preview (first 2KB):
Thu Dec 31 11:33:25 UTC 2026
['1. pre-process/HAPPE_v3.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/calculateSegmentSpectrum.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/cleanLineNoise.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/cleanline.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/eegplugin_cleanline.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_define.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_extract.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_guidialog.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_guidialog_ex.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_guidialog_old.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_guipanel.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_issuereport.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_nogui.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_norep.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_report.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_setdirect.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_specifier.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_sub.m', 'Packages/eeglab2022.0/plugins/Cleanline2.00/external/bcilab_partial/arguments/arg_subswitch.m', 'Packages/
[... 3 more lines not kept]
```

```
37:%   FASTER segment-level channel interpolation code (if interpolating 
38:%       within segments): Nolan, H., Whelan, R., & Reilly, R.B. (2010). 
41:%   ERPLAB (for Butterworth filter only): Lopez-Calderon J, Luck SJ. 
54:%   butterFilt.m adapted from ERPLAB (Lopez-Calderon & Luck, 2014)
210:% If you aren't running ERP analyses, don't add the ERP_filtered folder.
214:    'muscIL', 'ERP_filtered', 'segmenting', 'processed', ...
216:if ~params.paradigm.ERP.on; allDirNames(ismember(allDirNames, 'ERP_filtered')) = []; end
287:dataQCnames = {'File_Length_in_Seconds', 'Number_User-Selected_Chans', ...
290:    'Chans_Interpolated_per_Seg', 'Number_Segs_Pre-Seg_Rej', ...
479:            if params.loadInfo.chanlocs.inc && params.reref.on && ...
480:                    params.reref.flat
481:                if ismember(params.reref.chan, {EEG.chanlocs.labels})
483:                        params.reref.chan)) ;
489:                        ismember(params.reref.chan, {EEG.chaninfo.nodatchans.labels})
491:                        params.reref.chan)) ;
502:                    params.reref.flat = 0 ;
506:            %% UPDATE CHANNEL IDS AND FILTER TO THE CHANNELS OF INTEREST
510:                % Updates chanIDs (a variable holding the channels of
517:                    chanIDs = setdiff({EEG.chanlocs.labels}, params.chans.IDs) ;
519:                    chanIDs = intersect({EEG.chanlocs.labels}, params.chans.IDs) ;
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/hp; ls | head -40; grep -v '^%' happe_reduceLN.m | head -150; grep -v '^%' happe_wavThresh.m
```

```
Blank.m
Condition.m
CrossSpecMatc.m
Evaluate.m
HAPPE_v3.m
Hold.m
Lambda.m
Pattern.m
Rule.m
Set.m
SetDelayed.m
Symbol.m
Test_linearFunction.m
Test_nonlinear_eigenvalue_problem.m
arg.m
arg_define.m
arg_extract.m
arg_guidialog.m
arg_guidialog_ex.m
arg_guidialog_old.m
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/hp; grep -v '^%' happe_detectBadChans.m;  grep -v '^%' happe_segRej.m
```

```
function [EEG, dataQC] = happe_detectBadChans(inEEG, params, dataQC, ...
    chanIDs, currFile)
disp('Detecting bad channels...') ;
if params.badChans.legacy
    EEG = pop_rejchan(inEEG, 'elec', 1:length(chanIDs), 'threshold', [-3 3], ...
        'norm', 'on', 'measure', 'spec', 'freqrange', [1 125]) ;
    EEG = pop_rejchan(EEG, 'elec', 1:inEEG.nbchan, 'threshold', ...
        [-3 3], 'norm', 'on', 'measure', 'spec', 'freqrange', [1 125]);

else
    % Check for flatline channels.
    EEG = pop_clean_rawdata(inEEG, 'FlatlineCriterion', 3, ...
        'ChannelCriterion', .1, 'LineNoiseCriterion', ...
        20, 'Highpass', 'off', 'BurstCriterion', 'off', ...
        'WindowCriterion', 'off', 'BurstRejection', 'off', ...
        'Distance', 'Euclidian') ;
    
    % If low-density data, detect bad channels using the methods optimized 
    % in HAPPILEE.
    if params.lowDensity
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/hp; cat cleanLineNoise.m | grep -v '^%' | head -330; python3 - <<'E'
import urllib.request
B="https://raw.githubusercontent.com/PINE-Lab/HAPPE/80a389a31a81a5446067df59542a7dddf3d17388/Packages/"
print(len(B))
E
grep -n "files\|clean_flat\|clean_channels" -r . -l | head
```

```
function [signal, lineNoiseOut] = cleanLineNoise(signal, lineNoiseIn)

lineNoiseOut = lineNoiseIn;
tooLarge = lineNoiseOut.lineFrequencies >= lineNoiseOut.Fs/2;
if any(tooLarge)
    warning('cleanLineNoise:LineFrequenciesTooLarge', ...
        'Eliminating frequencies greater than half the sampling rate');
    lineNoiseOut.lineFrequencies(tooLarge) = [];
    lineNoiseOut.lineFrequencies = squeeze(lineNoiseOut.lineFrequencies);
end

hbw = lineNoiseOut.taperBandWidth/2;   % half-bandwidth
lineNoiseOut.taperTemplate = [hbw, lineNoiseOut.taperWindowSize, 1];
Nwin = round(lineNoiseOut.Fs*lineNoiseOut.taperWindowSize); % number of samples in window
lineNoiseOut.tapers = checkTapers(lineNoiseOut.taperTemplate, Nwin, lineNoiseOut.Fs); 

data = double(signal.data);
chans = sort(lineNoiseOut.lineNoiseChannels);
parfor ch = chans
    data(ch, :) = removeLinesMovingWindow(squeeze(data(ch, :)), lineNoiseOut);
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hp2.py <<'E'
import requests
B="https://api.github.com/repos/PINE-Lab/HAPPE/git/trees/80a389a31a81a5446067df59542a7dddf3d17388?recursive=1"
t=requests.get(B).json()["tree"]
ps=[x["path"] for x in t if x["path"].split("/")[-1] in ("clean_channels.m","clean_flatlines.m","clean_channels_nolocs.m","clean_artifacts.m","pop_clean_rawdata.m","pop_rejchan.m","pop_jointprob.m","jointprob.m","rejkurt.m","realproba.m","pop_rejspec.m","setParams.m","pop_eegfiltnew.m","entropy_rej.m","eeg_rejsuperpose.m","eeg_interp.m","pop_interp.m")]
print(ps)
for p in ps:
    r=requests.get("https://raw.githubusercontent.com/PINE-Lab/HAPPE/80a389a31a81a5446067df59542a7dddf3d17388/"+p.replace(" ","%20")); open("hp/"+p.split("/")[-1],"w").write(r.text)
E
timeout 60 v/bin/python hp2.py; cd hp; grep -v '^%' clean_channels.m; grep -v '^%' clean_flatlines.m; grep -v '^%' jointprob.m; grep -v '^%' realproba.m; grep -v '^%' pop_rejchan.m | tail -110
```

```
['Packages/eeglab2022.0/functions/popfunc/eeg_interp.m', 'Packages/eeglab2022.0/functions/popfunc/eeg_rejsuperpose.m', 'Packages/eeglab2022.0/functions/popfunc/pop_interp.m', 'Packages/eeglab2022.0/functions/popfunc/pop_jointprob.m', 'Packages/eeglab2022.0/functions/popfunc/pop_rejchan.m', 'Packages/eeglab2022.0/functions/popfunc/pop_rejspec.m', 'Packages/eeglab2022.0/functions/sigprocfunc/entropy_rej.m', 'Packages/eeglab2022.0/functions/sigprocfunc/jointprob.m', 'Packages/eeglab2022.0/functions/sigprocfunc/realproba.m', 'Packages/eeglab2022.0/functions/sigprocfunc/rejkurt.m', 'Packages/eeglab2022.0/plugins/clean_rawdata2.8/clean_artifacts.m', 'Packages/eeglab2022.0/plugins/clean_rawdata2.8/clean_channels.m', 'Packages/eeglab2022.0/plugins/clean_rawdata2.8/clean_channels_nolocs.m', 'Packages/eeglab2022.0/plugins/clean_rawdata2.8/clean_flatlines.m', 'Packages/eeglab2022.0/plugins/clean_rawdata2.8/pop_clean_rawdata.m', 'Packages/eeglab2022.0/plugins/firfilt2.7.1/pop_eegfiltnew.m', 'scripts/ui/setParams.m']
function [signal,removed_channels] = clean_channels(signal,corr_threshold,noise_threshold,window_len,max_broken_time,num_samples,subset_size)


if ~exist('corr_threshold','var') || isempty(corr_threshold) corr_threshold = 0.8; end
if ~exist('noise_threshold','var') || isempty(noise_threshold) noise_threshold = 4; end
if ~exist('window_len','var') || isempty(window_len) window_len = 5; end
if ~exist('max_broken_time','var') || isempty(max_broken_time) max_broken_time = 0.4; end
if ~exist('num_samples','var') || isempty(num_samples) num_samples = 50; end
if ~exist('subset_size','var') || isempty(subset_size) subset_size = 0.25; end
if ~exist('reset_rng','var') || isempty(reset_rng) reset_rng = true; end

subset_size = round(subset_size*size(signal.data,1)); 

if max_broken_time > 0 && max_broken_time < 1  %#ok<*NODEF>
    max_broken_time = size(signal.data,2)*max_broken_time;
else
    max_broken_time = signal.srate*max_broken_time;
end

[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/hp; for f in removeLinesMovingWindow fitSignificantFrequencies calculateSegmentSpectrum testSignificantFrequencies checkTapers getfgrid; do ls $f.m 2>/dev/null; [ -f $f.m ] && grep -v '^ *%' $f.m; done; grep -v '^ *%' pop_jointprob.m | sed -n 60,200p | head -120; grep -v '^ *%' happe_segment.m; ls | grep -i "line\|signif\|spline"
```

```
removeLinesMovingWindow.m
function data = removeLinesMovingWindow(data, lineNoise)
if nargin < 2
    error('removeLinesMovingWindow:NotEnoughArguments', ...
        'Need data and window parameters');
end;
Fs = getStructureParameters(lineNoise, 'Fs');
tau = getStructureParameters(lineNoise, 'tau');

data = change_row_to_column(data);
N = size(data, 1);
Nwin = round(Fs*lineNoise.taperWindowSize); % number of samples in window
Nstep = round(lineNoise.taperWindowStep*Fs); % number of samples to step through
Noverlap = Nwin - Nstep; % number of points in overlap
x = (1:Noverlap)';
smooth = 1./(1+exp(-tau.*(x - Noverlap/2)/Noverlap)); % sigmoidal function
winstart = 1:Nstep:(N - Nwin + 1);
nw = length(winstart);
datafit = zeros(winstart(nw) + Nwin - 1, 1);

[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/hp; grep -v '^ *%' eeg_interp.m | tail -150 | grep -n -A60 "function\|spherical" | tail -100; grep -n "boundary\|firws\|filtorder\|df \|df=" pop_eegfiltnew.m | head -40; sed -n 535,560p HAPPE_v3.m; sed -n 735,750p HAPPE_v3.m; sed -n 470,535p HAPPE_v3.m; pdftotext -layout paper/*.pdf - | head -170
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hp3.py <<'E'
import requests
B="https://raw.githubusercontent.com/PINE-Lab/HAPPE/80a389a31a81a5446067df59542a7dddf3d17388/Packages/eeglab2022.0/functions/"
for p in ("sigprocfunc/spectopo.m","popfunc/pop_spectopo.m"): open("hp/"+p.split("/")[-1],"w").write(requests.get(B+p).text)
E
timeout 60 v/bin/python hp3.py; cd hp; grep -v '^ *%' sphericalSplineInterpolate.m; grep -n "winsize\|nfft\|freqfac\|pwelch\|overlap\|boundaries" spectopo.m | grep -v ":%" | head -50; grep -n "spectopo(" pop_spectopo.m | tail -3; grep -c . clean_flatlines.m; cd ..; v/bin/python - <<'E'
import numpy as np, fooof; print(np.random.RandomState(5489).rand(3), fooof.__version__, np.__version__)
from g import *
print(get("sub-001/ses-01/eeg/sub-001_ses-01_task-ThreeStimAuditoryOddball_electrodes.tsv").decode()[-300:])
E
cd  grep -n "python" tools/entry.py | head -30; cat .python-version 2>/dev/null; date -u
```

```
function [W,Gss,Gds,Hds]=sphericalSplineInterpolate(src,dest,lambda,order,type,tol)


if ( nargin < 3 || isempty(lambda) ) lambda=1e-5; end;
if ( nargin < 4 || isempty(order) ) order=4; end;
if ( nargin < 5 || isempty(type)) type='spline'; end;
if ( nargin < 6 || isempty(tol) ) tol=eps; end;

src  = src ./repmat(sqrt(sum(src.^2)),  size(src, 1), 1);  % src   = repop(src,'./',sqrt(sum(src.^2)));
dest = dest./repmat(sqrt(sum(dest.^2)), size(dest, 1), 1); % dest  = repop(dest,'./',sqrt(sum(dest.^2)));

cosSS = src'*src;  % angles between source positions
cosDS = dest'*src; % angles between destination positions

[Gss]      = interpMx(cosSS,order,tol);  % [nSrc x nSrc]
[Gds Hds]  = interpMx(cosDS,order,tol);  % [nDest x nSrc]

if ( lambda>0 ) Gss = Gss+lambda*eye(size(Gss)); end;

muGss=1;%median(diag(Gss)); % used to improve condition number when inverting. Probably uncessary
[... 151 more lines not kept]
```

**Agent**

VEOG has a position in `electrodes.tsv` and EKG does not, so HAPPE would take exactly those 64 channels. MATLAB's default random stream is also reproducible in numpy. Writing the helper module now.

**Agent calls Bash**

```bash
cd  grep -n "maxbad\|clean_channels(" $TMPDIR/w/hp/clean_artifacts.m | grep -v ":%" | head; mkdir -p entries/nwakamma-2024; cat > entries/nwakamma-2024/restmtbi.py <<'E'
"""Loading OPENNEURO:ds003522 and the resting EEG measures of Nwakamma et al. (2024).

Where the parameters come from:
- "claims A" to "claims F": the parts of the header of claims/nwakamma-2024.yaml, which cite the
  paper (doi:10.1089/neur.2024.0004) and the code of the packages it names.
- HAPPE: github.com/PINE-Lab/HAPPE at commit 80a389a31a81a5446067df59542a7dddf3d17388 (version 3.3),
  including the EEGLAB 2022.0 functions it bundles. HAPPE is MATLAB; the steps the paper lists are
  written again here in Python from that code. Each function names the file it follows.
- FOOOF 1.0.0, the version the paper names, is used itself.

What could not be read from code, as MATLAB's own `wdenoise` is closed: its Bayes method is taken as
the empirical Bayes thresholding of Johnstone and Silverman (2004) that its documentation cites, with
the Cauchy prior and the noise of each level from the median absolute deviation; the signal extension
at the edges is symmetric, MATLAB's default. These are standard choices.
"""
import io
import json
import os
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd
import pywt
import requests
from scipy import signal, stats
from scipy.optimize import brentq
from scipy.special import eval_legendre

DATASET, TAG = "ds003522", "1.1.0"
FS = 500
ROI = {"FP": ["Fz", "F3", "F4", "Pz", "P3", "P4"],   # Methods, spectral parameterization
       "frontal": ["Fz", "F3", "F4"], "parietal": ["Pz", "P3", "P4"]}  # claim suppfig3-frontal-electrodes-drive
CPZ = np.array([-32.9279, 0.0, 78.363])  # position of CPz in the dataset's code/STEP1_REST_JFC.m
MATLAB_SEED = 5489  # rng('default'), which clean_channels.m sets; numpy's RandomState gives the same stream

_session = requests.Session()


# ---------------------------------------------------------------- reading the snapshot
def _request(url, headers=None, tries=6):
    for k in range(tries):
        try:
            r = _session.get(url, headers=headers, timeout=120)
            if r.status_code in (200, 206):
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 ** k)
    raise IOError(f"could not read {url}")


def list_files(tag=TAG):
    """The files of a snapshot, by name, with the size, id and pinned URL of each."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    for k in range(6):
        try:
            r = _session.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            files = r.json()["data"]["snapshot"]["files"]
            return {f["filename"]: f for f in files if not f["directory"]}
        except (requests.RequestException, KeyError, TypeError, ValueError):
            time.sleep(2 ** k)
    raise IOError("could not list the snapshot")


def read(files, name):
    return _request(files[name]["urls"][0])


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read(files, name)), sep="\t")


def eeg_name(sub, suffix, ses=1):
    return f"{sub}/ses-0{ses}/eeg/{sub}_ses-0{ses}_task-ThreeStimAuditoryOddball_{suffix}"


SCORES = {"composite": "Exec_Composite", "fluency": "Fluency_Fac", "control": "CogCtl_Fac", "memory": "WM_Fac"}


def load_people(files):
    """participants.tsv, and the scores and demographics of code/BigAgg_4BIDS.xlsx as one row a person."""
    part = read_tsv(files, "participants.tsv")
    book = pd.read_excel(io.BytesIO(read(files, "code/BigAgg_4BIDS.xlsx")), sheet_name=None)
    s1 = book["S1"]
    num = lambda x: pd.to_numeric(x, errors="coerce").to_numpy(float)
    people = pd.DataFrame({"id": s1.SubID, "ursi": s1.URSI, "control": s1.ControlEquals1, "female": s1.FemaleEquals1,
                           "age": s1.Age, "education": s1.YearsEducation, "days": num(s1.DaysSinceInjuryVisit1)})
    for k, sheet in enumerate(("S1", "S2", "S3"), 1):
        assert (book[sheet].SubID.values == s1.SubID.values).all()
        for name, col in SCORES.items():
            people[f"{name}{k}"] = num(book[sheet][col])
    people["days2"], people["days3"] = num(book["S2"].DaysSinceS1), num(book["S3"].DaysSinceS2)
    return part, people, book["Notes"]


def rest_blocks(events, codes=("S  3", "S  4")):
    """[(start, end)] in seconds of each run of rest triggers. S3 and S4 (eyes closed) come once a second
    (events.tsv, and stimuli/Rest_3AOB_mTBIEEG.m); a block ends 1 s after its last trigger."""
    t = np.sort(events.onset[events.value.isin(codes)].to_numpy(float))
    if not len(t):
        return []
    parts = np.split(t, np.flatnonzero(np.diff(t) > 2.5) + 1)
    return [(p[0], p[-1] + 1.0) for p in parts]


def read_block(files, sub, start, end, n_channels=65):
    """One stretch of a recording, channels by samples, in the file's units (microvolts)."""
    f = files[eeg_name(sub, "eeg.fdt")]
    size = 4 * n_channels
    a, b = int(round(start * FS)), min(int(round(end * FS)), f["size"] // size)
    raw = _request(f["urls"][0], {"Range": f"bytes={a * size}-{b * size - 1}"})
    return np.frombuffer(raw, "<f4").reshape(-1, n_channels).T.astype(float)


def positions(files, sub):
    e = read_tsv(files, eeg_name(sub, "electrodes.tsv"))
    xyz = e[["x", "y", "z"]].apply(pd.to_numeric, errors="coerce").to_numpy(float)
    return list(e.name), xyz


# ---------------------------------------------------------------- HAPPE's steps
def bandpass(x, lo=1.0, hi=100.0):
    """pop_eegfiltnew.m: Hamming windowed sinc, order 3.3 / (1 Hz / srate) = 1650, cut-offs half a transition
    band outside the pass band, ends padded with the end values. Applied to each block apart, as EEGLAB
    does at a boundary."""
    b = signal.firwin(1651, [lo - 0.5, hi + 0.5], window="hamming", pass_zero=False, fs=FS)
    pad = 825
    y = np.concatenate([np.repeat(x[:, :1], pad, 1), x, np.repeat(x[:, -1:], pad, 1)], 1)
    return signal.oaconvolve(y, b[None], mode="valid", axes=1)


def clean_line(x, lines=(60.0, 120.0), p=0.01, scan=2.0, win=4 * FS, max_iter=10):
    """cleanLineNoise.m with happe_reduceLN.m's settings: in each 4 s window, a sine at the frequency of highest
    Thomson F within 1 Hz of each line is fitted with 7 tapers and taken out, up to 10 times."""
    tapers = signal.windows.dpss(win, 4, 7) * np.sqrt(FS)             # K x N
    nfft = 2 ** (int(np.ceil(np.log2(win))) + 2)
    f_all = np.arange(nfft) * FS / nfft
    idx = [np.arange(np.argmin(abs(f_all - (l - scan / 2))), np.argmin(abs(f_all - (l + scan / 2))) + 1) for l in lines]
    centre = [int(np.argmin(abs(f_all[i] - l))) for i, l in zip(idx, lines)]
    t = np.arange(win)
    F = [np.exp(-2j * np.pi * np.outer(f_all[i], t) / FS) / FS for i in idx]
    TF = [(f[:, None, :] * tapers[None]).reshape(-1, win) for f in F]  # (nf * K) x N
    H0 = tapers[0::2].sum(1)
    H0sq = (H0 ** 2).sum()
    sig = stats.f.ppf(1 - p, 2, 12)
    out = x.copy()
    n_win = x.shape[1] // win
    used = n_win * win

    def project(y, j):
        w = y[:, :used].reshape(-1, win)
        return (TF[j] @ w.T).reshape(len(idx[j]), 7, y.shape[0], n_win)

    active = np.ones((x.shape[0], len(lines)), bool)
    level = np.stack([10 * np.log10((abs(project(out, j)[centre[j]]) ** 2).mean((0, 2))) for j in range(len(lines))], 1)
    for _ in range(max_iter):
        rows = np.flatnonzero(active.any(1))
        if not len(rows):
            break
        fit = np.zeros((len(rows), n_win, win))
        found = np.zeros((len(rows), len(lines)), bool)
        for j in range(len(lines)):
            J = project(out[rows], j)
            A = np.tensordot(H0, J[:, 0::2], (0, 1)) / H0sq
            den = (abs(J[:, 0::2] - A[:, None] * H0[None, :, None, None]) ** 2).sum(1) + (abs(J[:, 1::2]) ** 2).sum(1)
            Fv = 6 * abs(A) ** 2 * H0sq / den
            k = Fv.argmax(0)
            c, w = np.indices(k.shape)
            ok = (Fv[k, c, w] >= sig) & active[rows, j][:, None]
            amp = np.where(ok, A[k, c, w] * FS, 0)
            fit += 2 * np.real(np.exp(2j * np.pi * f_all[idx[j]][k][..., None] * t / FS) * amp[..., None])
            found[:, j] = ok.any(1)
        out[rows, :used] -= fit.reshape(len(rows), used)
        new = np.stack([10 * np.log10((abs(project(out[rows], j)[centre[j]]) ** 2).mean((0, 2)))
                        for j in range(len(lines))], 1)
        active[rows] &= found & (level[rows] - new >= 0)
        level[rows] = new
    return out


def _design_fir(n, f, a):
    """design_fir.m of clean_rawdata: frequency sampling with a Hamming window."""
    from scipy.interpolate import PchipInterpolator
    nfft = 512
    h = PchipInterpolator(np.round(np.array(f) * nfft), a)(np.arange(nfft + 1))
    h = h * np.exp(-0.5j * n * np.pi * np.arange(nfft + 1) / nfft)
    return np.real(np.fft.ifft(np.concatenate([h, np.conj(h[-2:0:-1])])))[:n + 1] * np.hamming(n + 1)


def _spline_weights(src, dst):
    """sphericalSplineInterpolate.m (clean_rawdata), order 4, lambda 1e-5."""
    src, dst = (v / np.linalg.norm(v, axis=1, keepdims=True) for v in (src, dst))
    n = np.arange(1, 60)

    def g(c):
        return ((2 * n + 1) / (n * n + n) ** 4.0 * eval_legendre(n, np.clip(c, -1, 1)[..., None])).sum(-1) / (4 * np.pi)
    k = len(src)
    C = np.ones((k + 1, k + 1))
    C[:k, :k] = g(src @ src.T) + 1e-5 * np.eye(k)
    C[k, k] = 0
    return np.hstack([g(dst @ src.T), np.ones((len(dst), 1))]) @ np.linalg.pinv(C)[:, :-1]


def _random_projector(xyz, seed, n_samples=50):
    """calc_projector and randsample in clean_channels.m, with MATLAB's random stream."""
    k = len(xyz)
    size = int(np.floor(0.25 * k + 0.5))
    rng = np.random.RandomState(seed)
    P = np.zeros((k, k, n_samples), np.float32)     # source x channel x sample
    for s in range(n_samples - 1, -1, -1):
        left, pick = list(range(k)), []
        while len(pick) < size:
            pick.append(left.pop(int(np.floor(1 + (len(left) - 1) * rng.random_sample() + 0.5)) - 1))
        P[pick, :, s] = _spline_weights(xyz[pick], xyz).T
    return P.reshape(k, -1)


def _mad(x, axis=-1):
    return np.median(abs(x - np.median(x, axis, keepdims=True)), axis)


def _bad_by_neighbours(x, low, xyz, corr, noise, seed, max_bad=0.5, win=5 * FS):
    """clean_channels.m: high frequency noise, and correlation with the median of 50 spline reconstructions
    from random quarters of the channels, in 5 s windows, below `corr` for more than half of the time."""
    r = _mad(x - low) / _mad(low)
    z = (r - np.median(r)) / (_mad(r) * 1.4826)
    P = _random_projector(xyz, seed)
    starts = np.arange(0, x.shape[1] - win, win)
    k = len(x)
    c = np.zeros((k, len(starts)))
    for i, s in enumerate(starts):
        X = low[:, s:s + win].T.astype(np.float32)
        Y = np.partition((X @ P).reshape(win * k, 50), 24, axis=1)[:, 24].reshape(win, k)
        c[:, i] = (X * Y).sum(0) / np.sqrt((X ** 2).sum(0) * (Y ** 2).sum(0))
    return ((c < corr).sum(1) * win > max_bad * x.shape[1]) | (z > noise)


def bad_channels(x, xyz, seed=MATLAB_SEED):
    """happe_detectBadChans.m, the branch for data that are not low density. A mask of bad channels."""
    keep = np.arange(len(x))
    flat = np.zeros(len(x), bool)
    for c in range(len(x)):
        same = np.concatenate([[0], abs(np.diff(x[c])) < 20 * np.finfo(float).eps, [0]]).astype(int)
        d = np.diff(same)
        run = np.flatnonzero(d == -1) - np.flatnonzero(d == 1)
        flat[c] = len(run) > 0 and run.max() > 3 * FS
    keep = keep[~flat]
    b = _design_fir(100, [0, 90 / FS, 100 / FS, 1], [1, 1, 0, 0])
    low = signal.filtfilt(b, [1.0], x, axis=1)
    keep = keep[~_bad_by_neighbours(x[keep], low[keep], xyz[keep], 0.1, 20, seed)]
    # pop_rejchan.m on the spectrum of spectopo.m: 1 s Hamming windows, no overlap, 0.5 Hz bins, 1 to 100 Hz
    f, s = signal.welch(x[keep], FS, np.hamming(FS), FS, 0, 2 * FS, detrend=False)
    s = 10 * np.log10(s[:, (f >= 1) & (f <= 100)])
    low_db = np.flatnonzero(s.mean(0) < -20)
    if len(low_db) and low_db[0] + 1 > 11:
        s = s[:, :low_db[0] + 1 - 10]
    z = (s - s.mean(0)) / s.std(0, ddof=1)
    keep = keep[~((z.min(1) < -5) | (z.max(1) > 3.5))]
    keep = keep[~_bad_by_neighbours(x[keep], low[keep], xyz[keep], 0.8, 6, seed)]
    bad = np.ones(len(x), bool)
    bad[keep] = False
    return bad


def _bayes_threshold(z):
    """Empirical Bayes threshold of Johnstone and Silverman (2004), Cauchy prior, for coefficients of unit noise."""
    phi = lambda t: np.exp(-t * t / 2) / np.sqrt(2 * np.pi)
    odds = lambda t: 2 * (stats.norm.cdf(t) - t * phi(t) - 0.5) / (t * t * np.exp(-t * t / 2))  # 1/w - 1
    x2 = np.minimum(z * z, 1400.0)
    beta = np.where(x2 < 1e-10, -0.5, np.expm1(x2 / 2) / np.maximum(x2, 1e-10) - 1)
    lo, hi = 1 / (1 + odds(np.sqrt(2 * np.log(len(z))))), 1.0
    score = lambda w: (beta / (1 + w * beta)).sum()
    if score(hi) >= 0:
        return 0.0
    if score(lo) > 0:
        for _ in range(30):
            mid = np.sqrt(lo * hi)
            lo, hi = (mid, hi) if score(mid) > 0 else (lo, mid)
        w = np.sqrt(lo * hi)
    else:
        w = lo
    return brentq(lambda t: odds(t) - (1 / w - 1), 1e-2, 10) if odds(1e-2) < 1 / w - 1 else 0.0


def wavelet_clean(x):
    """happe_wavThresh.m: wdenoise with bior4.4, level 9, Bayes, Hard, LevelDependent gives the artifact, which is
    subtracted. The approximation (below about 0.5 Hz) is part of the artifact."""
    out = np.empty_like(x)
    for c in range(len(x)):
        coef = pywt.wavedec(x[c], "bior4.4", mode="symmetric", level=9)
        for j in range(1, 10):
            d = coef[j]
            sd = np.median(abs(d)) / 0.6745
            if sd > 0:
                coef[j] = np.where(abs(d) > _bayes_threshold(d / sd) * sd, d, 0)
        out[c] = x[c] - pywt.waverec(coef, "bior4.4", mode="symmetric")[:x.shape[1]]
    return out


def _surprise(v, bins=1000):
    """jointprob.m and realproba.m: minus the summed log probability of each segment (last two axes: segment, sample)."""
    lo, hi = v.min(), v.max()
    k = np.floor((v - lo) / (hi - lo) * (bins - 1)).astype(int)
    p = np.bincount(k.ravel(), minlength=bins) / k.size
    return -np.log(p[k]).sum(-1)


def keep_segments(seg, limit=3.0):
    """happe_segRej.m with pop_jointprob.m: segments within 3 SD in every channel and over all channels.
    seg is channels x segments x samples."""
    z = lambda v: (v - v.mean(-1, keepdims=True)) / v.std(-1, ddof=1, keepdims=True)
    local = z(np.stack([_surprise(c) for c in seg]))
    whole = z(np.array([_surprise(seg[:, s].reshape(1, -1))[0] for s in range(seg.shape[1])]))
    return ~((abs(local) > limit).any(0) | (abs(whole) > limit))


def interpolate(x, xyz, bad):
    """eeg_interp.m, spherical: Legendre terms 1 to 7, order 4."""
    if not bad.any():
        return x
    u = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)

    def g(a, b):
        e = 1 - np.linalg.norm(a[:, None] - b[None], axis=2)
        return sum((2 * n + 1) / (n ** 4 * (n + 1) ** 4) * eval_legendre(n, e) for n in range(1, 8)) / (4 * np.pi)
    good = ~bad
    C = np.linalg.pinv(np.vstack([g(u[good], u[good]), np.ones(good.sum())]))[:, :-1]
    mean = x[good].mean(0)
    out = x.copy()
    out[bad] = (g(u[bad], u[good]) @ C) @ (x[good] - mean) + mean
    return out


# ---------------------------------------------------------------- spectra (claims B)
WIN = np.hamming(2 * FS)
FREQS = np.arange(1, 50.25, 0.5)      # 0.5 Hz grid of a 2 s window; the 1 Hz grid is every second bin


def spectra(seg):
    """Power (microvolts^2 / Hz) per channel, 2 s Hamming windows. 'joined': Welch with 50% overlap over the kept
    segments joined end to end; 'within': one window in each segment, averaged (claims B2)."""
    c, n, m = seg.shape
    sel = slice(2, 101)
    _, joined = signal.welch(seg.reshape(c, n * m), FS, WIN, 2 * FS, FS, detrend=False)
    _, within = signal.welch(seg.reshape(c, n * m), FS, WIN, 2 * FS, 0, detrend=False)
    return {"joined": joined[:, sel], "within": within[:, sel]}


def _finish(clean, xyz, bad, lengths, cpz=False):
    """Segments, rejection, interpolation and average reference (happe_segment, happe_segRej, eeg_interp, pop_reref)."""
    n = 2 * FS
    starts = np.concatenate([[0], np.cumsum(lengths)[:-1]])
    seg = np.concatenate([clean[:, s:s + (k // n) * n].reshape(len(clean), -1, n) for s, k in zip(starts, lengths)], 1)
    kept = keep_segments(seg[~bad])
    seg = seg[:, kept]
    flat = seg.reshape(len(seg), -1)
    if cpz:        # the online reference comes back as a channel of zeros (HAPPE_v3.m, "flatline" channel)
        flat = np.vstack([flat, np.zeros(flat.shape[1])])
        xyz, bad = np.vstack([xyz, CPZ]), np.append(bad, False)
    flat = interpolate(flat, xyz, bad)
    flat = flat - flat.mean(0)
    return {"spectra": spectra(flat.reshape(len(flat), -1, n)), "segments": len(kept), "kept": int(kept.sum())}


def process(files, sub, seeds=(), variants=True):
    """All preprocessing runs of one participant: spectra per channel, and the quality measures."""
    ev = read_tsv(files, eeg_name(sub, "events.tsv"))
    names, xyz = positions(files, sub)
    blocks = rest_blocks(ev)
    raw = [read_block(files, sub, a, b) for a, b in blocks]
    opens = [read_block(files, sub, a, b) for a, b in rest_blocks(ev, ("S  1", "S  2"))]
    alpha = lambda bl: np.mean([p[(f >= 8) & (f <= 12)].mean() for b in bl for f, p in
                                [signal.welch(signal.detrend(b[[names.index(c) for c in ("O1", "Oz", "O2")]]).mean(0), FS,
                                              nperseg=1000)]])
    veog = names.index("VEOG")
    assert veog == 63 and names[64] == "EKG"
    out = {"sub": sub, "blocks": blocks, "names": names[:64], "alpha_closed_open": alpha(raw) / alpha(opens),
           "raw_sd": np.median(np.concatenate([signal.detrend(b[:63]) for b in raw], 1).std(1)),
           "seconds": sum(b.shape[1] for b in raw) / FS, "runs": {}}
    done = {}

    def run(name, blocks_x, channels, seed=MATLAB_SEED, line_first=False, cpz=False, key=None):
        key = key or (channels, line_first)
        if key not in done:
            b = [v[:channels] for v in blocks_x]
            lengths = [v.shape[1] for v in b]
            if line_first:
                y = clean_line(np.concatenate([v - v.mean(1, keepdims=True) for v in b], 1))
                y = np.concatenate([bandpass(v) for v in np.split(y, np.cumsum(lengths)[:-1], 1)], 1)
            else:
                y = clean_line(np.concatenate([bandpass(v) for v in b], 1))
            done[key] = (y, wavelet_clean(y), lengths)
        y, clean, lengths = done[key]
        bad = bad_channels(y, xyz[:channels], seed)
        r = _finish(clean, xyz[:channels], bad, lengths, cpz)
        r.update(seconds=y.shape[1] / FS, bad=[names[i] for i in np.flatnonzero(bad)], channels=channels)
        out["runs"][name] = r

    run("main", raw, 64)
    for k, s in enumerate(seeds, 1):
        run(f"seed{k}", raw, 64, seed=s)
    if variants:
        run("line_first", raw, 64, line_first=True)
        run("scalp63", raw, 63)
        run("cpz", raw, 63, cpz=True)
        run("first", raw[:1], 64, key="first")
        run("last", raw[-1:], 64, key="last")
    return out


def process_all(files, subs, seeds=(), workers=4):
    slim = {k: v for k, v in files.items() if any(k.startswith(s + "/ses-01") for s in subs)}
    with ProcessPoolExecutor(workers) as ex:
        jobs = [ex.submit(process, slim, s, seeds) for s in subs]
        return {j.result()["sub"]: j.result() for j in jobs}
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,resource; sys.path.insert(0,"entries/nwakamma-2024")
import restmtbi as R, numpy as np, cProfile, pstats
F=R.list_files()
for sub in ("sub-001",):
    t=time.time(); pr=cProfile.Profile(); pr.enable()
    o=R.process(F,sub,seeds=(1,)); pr.disable()
    print(sub,time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,{k:v for k,v in o.items() if k not in("runs","names")})
    pstats.Stats(pr).sort_stats("cumtime").print_stats(22)
    for k,r in o["runs"].items():
        fp=r["spectra"]["joined"][[o["names"].index(c) for c in R.ROI["FP"]]].mean(0)
        print(k,r["seconds"],r["segments"],r["kept"],r["bad"],np.round(np.log10(fp[::6]),2),R.FREQS[8+np.argmax(fp[8:28])])
E
$TMPDIR/w/v/bin/python $TMPDIR/w/t1.py 2>&1 | cut -c1-200
```

```
190:    {'channel_crit_maxbad_time','ChannelCriterionMaxBadTime'}, 0.5, ...
191:    {'burst_crit_refmaxbadchns','BurstCriterionRefMaxBadChns'}, 0.075, ...
249:        [EEG,removed_channels] = clean_channels(EEG,chancorr_crit,line_crit,[],channel_crit_maxbad_time, num_samples); 
253:            [EEG,removed_channels] = clean_channels_nolocs(EEG,nolocs_channel_crit,nolocs_channel_crit_excluded,[],channel_crit_maxbad_time); 
263:        BUR = clean_asr(EEG,burst_crit,[],[],[],burst_crit_refmaxbadchns,burst_crit_reftolerances,[], [], true, max_mem); 
265:        BUR = clean_asr(EEG,burst_crit,[],[],[],burst_crit_refmaxbadchns,burst_crit_reftolerances,[], [], false, max_mem); 
sub-001 32.23762369155884 0.698164 {'sub': 'sub-001', 'blocks': [(np.float64(130.344), np.float64(190.36)), (np.float64(590.306), np.float64(650.324))], 'alpha_closed_open': np.float64(9.8554223312303
         4269414 function calls (4269149 primitive calls) in 32.231 seconds

   Ordered by: cumulative time
   List reduced from 1335 to 22 due to restriction <22>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.007    0.007   32.237   32.237 entries/nwakamma-2024/restmtbi.py:371(process)
        7    0.026    0.004   30.489    4.356 entries/nwakamma-2024/restmtbi.py:388(run)
        7    0.093    0.013   14.681    2.097 entries/nwakamma-2024/restmtbi.py:244(bad_channels)
       14    3.694    0.264   13.561    0.969 entries/nwakamma-2024/restmtbi.py:228(_bad_by_neighbours)
        5    2.675    0.535   11.369    2.274 entries/nwakamma-2024/restmtbi.py:138(clean_line)
      114    8.457    0.074    8.587    0.075 entries/nwakamma-2024/restmtbi.py:156(project)
     3258    0.007    0.000    5.864    0.002 /tmp/claude-1001/w/v/lib/python3.12/site-packages/numpy/_core/fromnumeric.py:828(partition)
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t2.py <<'E'
import sys; sys.path.insert(0,"entries/nwakamma-2024")
import restmtbi as R, numpy as np
from scipy import signal
F=R.list_files(); sub=sys.argv[1]
ev=R.read_tsv(F,R.eeg_name(sub,"events.tsv")); names,xyz=R.positions(F,sub); names=np.array(names)
b=[R.read_block(F,sub,*x)[:64] for x in R.rest_blocks(ev)]
L=np.cumsum([v.shape[1] for v in b])[:-1]
A=np.concatenate([R.bandpass(v) for v in b],1); m=R.clean_line(A)
o=R.clean_line(np.concatenate([v-v.mean(1,keepdims=True) for v in b],1)); o=np.concatenate([R.bandpass(v) for v in np.split(o,L,1)],1)
fir=R._design_fir(100,[0,90/500,100/500,1],[1,1,0,0])
w,h=signal.freqz(fir,1,worN=[10,40,45,48,50,55,60],fs=500); print("fir",abs(h).round(3))
for lab,x in (("raw_bp",A),("main",m),("line_first",o)):
    f,s=signal.welch(x,500,np.hamming(500),500,0,1000,detrend=False); s=10*np.log10(s)
    print(lab,"median dB at 58..62",np.median(s,0)[[116,118,119,120,121,122,124]].round(1),"at 120",np.median(s,0)[240].round(1))
    low=signal.filtfilt(fir,[1.],x,axis=1); r=R._mad(x-low)/R._mad(low); z=(r-np.median(r))/(R._mad(r)*1.4826)
    q=s[:,2:201]; zz=(q-q.mean(0))/q.std(0,ddof=1); i=zz.argmax(1)
    print("  noise z>6:",names[:64][z>6],z.max().round(1),"ratio med",np.median(r).round(3))
    print("  spec z>3.5:",[(names[c],f[2+i[c]],zz.max(1)[c].round(2)) for c in np.flatnonzero(zz.max(1)>3.5)])
    k=np.arange(63); bb=R._bad_by_neighbours(x[k],low[k],xyz[k],.8,1e9,5489); print("  corr<.8:",names[k][bb])
E
for s in sub-001 sub-010 sub-040; do $TMPDIR/w/v/bin/python $TMPDIR/w/t2.py $s > $TMPDIR/w/t2_$s.txt 2>&1 & done; wait; cat $TMPDIR/w/t2_*.txt
```

```
fir [1.    0.983 0.733 0.434 0.243 0.013 0.001]
raw_bp median dB at 58..62 [-12.5 -12.3 -10.4  -9.  -10.  -12.3 -13.5] at 120 -45.3
  noise z>6: ['O2' 'VEOG'] 8.1 ratio med 0.112
  spec z>3.5: [(np.str_('VEOG'), np.float64(26.5), np.float64(7.13))]
  corr<.8: ['T7' 'TP9' 'C4' 'FT10' 'AF3' 'AFz' 'FT7' 'FT8']
main median dB at 58..62 [-12.5 -13.3 -13.4 -13.3 -13.2 -13.2 -13.6] at 120 -45.3
  noise z>6: ['O2' 'VEOG'] 7.7 ratio med 0.107
  spec z>3.5: [(np.str_('VEOG'), np.float64(26.5), np.float64(7.13))]
  corr<.8: ['T7' 'TP9' 'C4' 'FT10' 'AF3' 'AFz' 'FT7' 'FT8']
line_first median dB at 58..62 [-12.6 -13.2 -13.6 -13.6 -13.2 -13.2 -13.5] at 120 -45.3
  noise z>6: ['O2' 'VEOG'] 8.0 ratio med 0.11
  spec z>3.5: [(np.str_('VEOG'), np.float64(26.5), np.float64(7.06))]
  corr<.8: []
fir [1.    0.983 0.733 0.434 0.243 0.013 0.001]
raw_bp median dB at 58..62 [-4.6 -4.9 -4.5 -3.9 -3.4 -3.5 -4.7] at 120 -46.5
  noise z>6: ['VEOG'] 16.3 ratio med 0.292
  spec z>3.5: [(np.str_('VEOG'), np.float64(2.0), np.float64(6.98))]
  corr<.8: ['F3' 'FC1' 'C3' 'P3' 'P7' 'P4' 'C4' 'T8' 'FC6' 'F4' 'AF7' 'AF3' 'FT7'
 'FC3' 'FCz' 'C1' 'P1' 'PO7' 'P2' 'TP8']
main median dB at 58..62 [-4.6 -5.3 -5.2 -4.9 -4.3 -4.  -4.7] at 120 -46.5
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p="entries/nwakamma-2024/restmtbi.py"; s=open(p).read()
s=s.replace('''    band outside the pass band, ends padded with the end values. Applied to each block apart, as EEGLAB
    does at a boundary."""
    b = signal.firwin(1651, [lo - 0.5, hi + 0.5], window="hamming", pass_zero=False, fs=FS)
''','''    band outside the pass band, ends padded with the end values. Applied to each block apart, as EEGLAB
    does at a boundary. As in firws.m, each low-pass has unit gain at 0 Hz, so the band-pass has none there:
    the recordings sit on offsets of up to tens of millivolts, which a small gain at 0 Hz would let through."""
    b = signal.firwin(1651, hi + 0.5, window="hamming", fs=FS) - signal.firwin(1651, lo - 0.5, window="hamming", fs=FS)
''')
open(p,"w").write(s)
E
for s in sub-001 sub-010 sub-040; do $TMPDIR/w/v/bin/python $TMPDIR/w/t2.py $s > $TMPDIR/w/t2_$s.txt 2>&1 & done; wait; grep -h "main\|first\|corr\|noise\|spec" $TMPDIR/w/t2_*.txt
```

```
noise z>6: ['O2' 'VEOG'] 8.4 ratio med 0.114
  spec z>3.5: [(np.str_('VEOG'), np.float64(26.5), np.float64(7.06))]
  corr<.8: []
main median dB at 58..62 [-12.5 -13.3 -13.5 -13.5 -13.1 -13.2 -13.6] at 120 -45.3
  noise z>6: ['O2' 'VEOG'] 8.1 ratio med 0.11
  spec z>3.5: [(np.str_('VEOG'), np.float64(26.5), np.float64(7.06))]
  corr<.8: []
line_first median dB at 58..62 [-12.5 -13.2 -13.6 -13.6 -13.2 -13.2 -13.5] at 120 -45.3
  noise z>6: ['O2' 'VEOG'] 8.0 ratio med 0.11
  spec z>3.5: [(np.str_('VEOG'), np.float64(26.5), np.float64(7.06))]
  corr<.8: []
  noise z>6: ['VEOG'] 16.3 ratio med 0.311
  spec z>3.5: [(np.str_('VEOG'), np.float64(1.5), np.float64(7.06))]
  corr<.8: ['CP2' 'F4' 'F6']
main median dB at 58..62 [-4.6 -5.3 -5.2 -5.  -4.4 -4.  -4.7] at 120 -46.5
  noise z>6: [] 5.3 ratio med 0.304
  spec z>3.5: [(np.str_('VEOG'), np.float64(1.5), np.float64(7.06))]
  corr<.8: ['CP2' 'F4' 'F6']
line_first median dB at 58..62 [-4.6 -5.3 -5.3 -4.7 -4.1 -4.  -4.8] at 120 -46.5
  noise z>6: [] 5.3 ratio med 0.303
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/full.py <<'E'
import sys,time,pickle,zlib,os; sys.path.insert(0,"entries/nwakamma-2024")
import restmtbi as R
if __name__=="__main__":
    F=R.list_files(); part,people,_=R.load_people(F)
    subs=[s for s,g in zip(part.participant_id,part.Group) if g<2 and s!="sub-027"]
    seed=zlib.crc32(b"nwakamma-2024/fig2-fp-alpha-frequency-slower")
    t=time.time(); D=R.process_all(F,subs,[seed+1000*k for k in range(5)])
    pickle.dump(D,open(os.environ["TMPDIR"]+"/w/D.pkl","wb")); print(len(D),time.time()-t)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/full.py
```

**Agent calls Bash**

```bash
cd  cat >> entries/nwakamma-2024/restmtbi.py <<'E'


# ---------------------------------------------------------------- FOOOF (claims C) and canonical measures (claims E)
ALPHA, BETA = (5, 15), (16, 31)   # Methods, spectral parameterization, paragraph 2
BANDS = {"delta": (1, 4), "theta": (5, 8), "alpha": (9, 12), "beta1": (13, 21), "beta2": (22, 30), "gamma": (31, 50)}


def fooof_fit(freqs, power):
    """One FOOOF 1.0.0 fit with the paper's settings. Row of parameters; a missing peak gives NaN.
    cf, pw, sd: centre, height above the aperiodic fit and Gaussian SD of the highest peak in the range (FOOOF's
    own bandwidth is twice the SD). gpw is the Gaussian height."""
    from fooof import FOOOF
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        fm = FOOOF(peak_width_limits=(2, 12), max_n_peaks=8, min_peak_height=0, peak_threshold=2,
                   aperiodic_mode="fixed", verbose=False)
        fm.fit(freqs, power, [1, 50])
    r = {"offset": fm.aperiodic_params_[0], "exponent": fm.aperiodic_params_[1], "r2": fm.r_squared_, "peaks": fm.n_peaks_}
    p, g = fm.peak_params_, fm.gaussian_params_
    for band, (lo, hi) in (("alpha", ALPHA), ("beta", BETA)):
        k = np.flatnonzero((p[:, 0] >= lo) & (p[:, 0] <= hi)) if len(p) else []
        i = k[np.argmax(p[k, 1])] if len(k) else None
        r.update({f"{band}_cf": np.nan, f"{band}_pw": np.nan, f"{band}_sd": np.nan, f"{band}_gpw": np.nan} if i is None else
                 {f"{band}_cf": p[i, 0], f"{band}_pw": p[i, 1], f"{band}_sd": g[i, 2], f"{band}_gpw": g[i, 1]})
    return r


def region_rows(result, region):
    """Rows of the spectra that form a region. The whole brain is the scalp channels, without VEOG."""
    names = result["names"][:63] + (["CPz"] if result.get("cpz") else [])
    return list(range(len(names))) if region == "whole" else [names.index(c) for c in ROI[region]]


def region_power(person, run="main", region="FP", welch="joined"):
    r = person["runs"][run]
    p = r["spectra"][welch]
    if region == "whole64":                   # VEOG counted as an EEG channel
        return p[:64]
    if region == "whole":
        rows = [i for i in range(len(p)) if i != 63 or run == "cpz"]
    else:
        rows = [person["names"].index(c) for c in ROI[region]]
    return p[rows]


def parameterize(person, run="main", region="FP", welch="joined", grid=1.0, how="mean"):
    """FOOOF measures of one participant and region. how: 'mean' of linear power, 'log' mean of log power, or
    'channels', one fit for each channel with the parameters averaged (claims B3)."""
    p = region_power(person, run, region, welch)
    k = slice(None, None, 2) if grid == 1.0 else slice(None)
    f = FREQS[k]
    if how == "channels":
        return pd.DataFrame([fooof_fit(f, q[k]) for q in p]).mean().to_dict()
    y = 10 ** np.log10(p).mean(0) if how == "log" else p.mean(0)
    return fooof_fit(f, y[k])


def _table_job(a):
    return parameterize(a[0], **a[1])


def table(data, subs, workers=4, **kw):
    """`parameterize` for every participant, as a table indexed by participant."""
    if kw.get("how") == "channels":
        with ProcessPoolExecutor(workers) as ex:
            rows = list(ex.map(_table_job, [(data[s], kw) for s in subs]))
    else:
        rows = [parameterize(data[s], **kw) for s in subs]
    return pd.DataFrame(rows, index=subs)


def canonical(person, run="main", region="FP", welch="joined", grid=1.0, form="sum", by_channel=False):
    """Relative power in the supplement's bands, and the alpha peak frequency over 8 to 12 Hz (iaf8) and
    9 to 12 Hz (iaf9) (claims E). form: 'sum' or 'trapz'."""
    p = region_power(person, run, region, welch)
    k = slice(None, None, 2) if grid == 1.0 else slice(None)
    f, p = FREQS[k], p[:, k]
    p = p if by_channel else p.mean(0, keepdims=True)
    total = (lambda y, x: y.sum(1)) if form == "sum" else (lambda y, x: np.trapezoid(y, x, axis=1))
    r = {}
    for band, (lo, hi) in BANDS.items():
        i = (f >= lo) & (f <= hi)
        r[band] = float((total(p[:, i], f[i]) / total(p, f)).mean())
    for name, lo in (("iaf8", 8), ("iaf9", 9)):
        i = np.flatnonzero((f >= lo) & (f <= 12))
        r[name] = float(f[i[p[:, i].argmax(1)]].mean())
    return r


# ---------------------------------------------------------------- models (claims D and F)
def _irls(X, y, offset=0.0, n_iter=60):
    b = np.zeros(X.shape[1])
    for _ in range(n_iter):
        mu = 1 / (1 + np.exp(-np.clip(X @ b + offset, -35, 35)))
        w = np.maximum(mu * (1 - mu), 1e-12)
        step = np.linalg.lstsq(X.T @ (X * w[:, None]), X.T @ (y - mu), rcond=None)[0]
        b = b + step
        if abs(step).max() < 1e-10:
            break
    eta = X @ b + offset
    return b, float((y * eta - np.logaddexp(0, eta)).sum())


def logistic(d, measure, drop_influential=False):
    """Logistic regression of group (control = 1) on one measure with education, age and sex (claims D). Wald p,
    profile likelihood interval, and the participants with Cook's distance above 0.5."""
    d = d[["control", measure, "education", "age", "female"]].dropna().astype(float)
    y = d.control.to_numpy()
    Z = d[[measure, "education", "age", "female"]].to_numpy()
    sd = Z.std(0, ddof=1)
    X = np.column_stack([np.ones(len(y)), (Z - Z.mean(0)) / sd])
    b, ll = _irls(X, y)
    mu = 1 / (1 + np.exp(-X @ b))
    w = mu * (1 - mu)
    cov = np.linalg.inv(X.T @ (X * w[:, None]))
    h = w * np.einsum("ij,jk,ik->i", X, cov, X)
    cook = ((y - mu) ** 2 / w) * h / (1 - h) ** 2 / X.shape[1]
    if drop_influential and (cook > 0.5).any():
        return logistic(d[cook <= 0.5], measure)
    se = np.sqrt(cov[1, 1])
    rest = np.delete(X, 1, 1)
    gap = lambda v: 2 * (ll - _irls(rest, y, X[:, 1] * v)[1]) - stats.chi2.ppf(0.95, 1)
    lims = []
    for sign in (-1, 1):
        far = 2.5
        while gap(b[1] + sign * far * se) < 0 and far < 40:
            far *= 1.5
        lims.append(brentq(gap, *sorted((b[1], b[1] + sign * far * se)), xtol=1e-6) if far < 40 else sign * np.inf)
    m, c = Z[y == 0, 0], Z[y == 1, 0]
    return {"n_mtbi": len(m), "n_control": len(c), "mtbi": m.mean(), "mtbi_sd": m.std(ddof=1), "control": c.mean(),
            "control_sd": c.std(ddof=1), "logodds": b[1] / sd[0], "low": lims[0] / sd[0], "high": lims[1] / sd[0],
            "p": 2 * stats.norm.sf(abs(b[1] / se)), "max_cook": cook.max(), "influential": list(d.index[cook > 0.5])}


def mixed(y, X, group, slope=None):
    """Linear mixed model by REML with a random intercept and, with `slope`, a correlated random slope for each group.
    Returns estimates, standard errors, Satterthwaite degrees of freedom, and Nakagawa's conditional R2.
    The degrees of freedom follow lmerTest: 2 v^2 / (g' A g), g the gradient of the coefficient's variance and A
    twice the inverse Hessian of the REML deviance, both in the covariance parameters."""
    from scipy.optimize import minimize
    y, X = np.asarray(y, float), np.asarray(X, float)
    group = np.asarray(group)
    Z = np.ones((len(y), 1)) if slope is None else np.column_stack([np.ones(len(y)), np.asarray(slope, float)])
    idx = [np.flatnonzero(group == g) for g in pd.unique(group)]
    q = Z.shape[1]

    def G_of(t):
        if q == 1:
            return np.array([[t[0] ** 2]])
        L = np.array([[t[0], 0], [t[1], t[2]]])
        return L @ L.T

    def parts(t):
        G, s2 = G_of(t), t[-1] ** 2
        A, B, C, logdet = 0, 0, 0, 0.0
        for i in idx:
            V = Z[i] @ G @ Z[i].T + s2 * np.eye(len(i))
            sign, ld = np.linalg.slogdet(V)
            VX = np.linalg.solve(V, X[i])
            A, B, C, logdet = A + X[i].T @ VX, B + VX.T @ y[i], C + y[i] @ np.linalg.solve(V, y[i]), logdet + ld
        beta = np.linalg.solve(A, B)
        return beta, A, logdet + np.linalg.slogdet(A)[1] + C - B @ beta

    dev = lambda t: parts(t)[2] if abs(t[-1]) > 1e-4 else 1e10
    s = y.std()
    starts = [[.7 * s, .5 * s]] if q == 1 else [[.7 * s, 0, .2 * s, .5 * s], [.7 * s, -.1 * s, .05 * s, .5 * s], [.7 * s, .1 * s, .01 * s, .4 * s]]
    fits = [minimize(dev, t0, method="Nelder-Mead", options=dict(maxiter=8000, maxfev=8000, xatol=1e-8, fatol=1e-10)) for t0 in starts]
    t = min(fits, key=lambda r: r.fun).x
    beta, A, d = parts(t)
    C = np.linalg.inv(A)
    n, e = len(t), 1e-4 * np.maximum(abs(t), 1e-2)
    E = np.diag(e)
    H = np.array([[(dev(t + E[i] + E[j]) - dev(t + E[i] - E[j]) - dev(t - E[i] + E[j]) + dev(t - E[i] - E[j])) / (4 * e[i] * e[j])
                   for j in range(n)] for i in range(n)])
    val, vec = np.linalg.eigh((H + H.T) / 2)
    ok = val > 1e-6 * val.max()
    Ainv = 2 * (vec[:, ok] / val[ok]) @ vec[:, ok].T
    grad = np.array([(np.linalg.inv(parts(t + E[i])[1]) - np.linalg.inv(parts(t - E[i])[1])) / (2 * e[i]) for i in range(n)])
    G, s2 = G_of(t), t[-1] ** 2
    fixed = (X @ beta).var()
    rand = np.einsum("ij,jk,ik->i", Z, G, Z).mean()

    def test(c):
        c = np.asarray(c, float)
        v = c @ C @ c
        g = np.array([c @ gi @ c for gi in grad])
        df = 2 * v * v / max(g @ Ainv @ g, 1e-300)
        est, se = c @ beta, np.sqrt(v)
        tq = stats.t.ppf(0.975, df)
        return {"b": est, "se": se, "df": df, "p": 2 * stats.t.sf(abs(est / se), df), "low": est - tq * se, "high": est + tq * se,
                "p_normal": 2 * stats.norm.sf(abs(est / se))}
    corr = np.nan if q == 1 else G[0, 1] / np.sqrt(max(G[0, 0] * G[1, 1], 1e-300))
    return {"beta": beta, "test": test, "G": G, "s2": s2, "corr": corr, "deviance": d, "r2c": (fixed + rand) / (fixed + rand + s2),
            "r2m": fixed / (fixed + rand + s2), "singular": bool(np.linalg.eigvalsh(G).min() < 1e-4 * s2),
            "n": len(y), "groups": len(idx), "V": lambda i: Z[i] @ G @ Z[i].T + s2 * np.eye(len(i)), "idx": idx, "C": C}


def cooks_mixed(y, X, group, slope=None):
    """Cook's distance of each participant and each row in the mixed model, with the covariance held at the fit."""
    m = mixed(y, X, group, slope)
    y, X = np.asarray(y, float), np.asarray(X, float)
    Vi = np.zeros((len(y), len(y)))
    for i in m["idx"]:
        Vi[np.ix_(i, i)] = np.linalg.inv(m["V"](i))
    out = {"person": {}, "row": {}}
    for kind, sets in (("person", m["idx"]), ("row", [np.array([i]) for i in range(len(y))])):
        for i in sets:
            k = np.setdiff1d(np.arange(len(y)), i)
            W = np.linalg.inv(np.linalg.inv(Vi)[np.ix_(k, k)])
            b = np.linalg.lstsq(X[k].T @ W @ X[k], X[k].T @ W @ y[k], rcond=None)[0]
            u = m["beta"] - b
            out[kind][i[0]] = float(u @ np.linalg.solve(m["C"], u) / X.shape[1])
    return m, out
E
python3 - <<'E'
p="entries/nwakamma-2024/restmtbi.py"; s=open(p).read()
i=s.index("def region_rows("); j=s.index("def region_power("); s=s[:i]+s[j:]
open(p,"w").write(s)
E
cat > $TMPDIR/w/beh.py <<'E'
import sys; sys.path.insert(0,"entries/nwakamma-2024")
import restmtbi as R, numpy as np, pandas as pd, statsmodels.formula.api as smf, statsmodels.api as sm
F=R.list_files(); part,P,N=R.load_people(F); P=P[P.age.notna()].set_index("id",drop=False)
for lab,q in (("all",P),("paper-matched",P.drop([3116,3120,3027])),("with EEG",P[P.id.isin(part.Original_ID)]),("no 3020/3023",P.drop([3020,3023]))):
    print("##",lab,len(q))
    for k in ("composite1","fluency1","control1","memory1"):
        r=R.logistic(q.rename(columns={k:"m"}) if k!="m" else q,"m"); print(k,{a:(round(b,3) if not isinstance(b,(list,int)) else b) for a,b in r.items()})
d=P.rename(columns={"composite1":"m"}); d=d[["control","m","education","age","female"]].dropna()
g=smf.glm("control~m+education+age+female",d,family=sm.families.Binomial()).fit(); print(g.params["m"],g.pvalues["m"],g.get_influence().cooks_distance[0].max())
# lmm test vs statsmodels with random fake alpha
rng=np.random.default_rng(0); M=P[P.control==0].copy(); M["a"]=rng.normal(10,1,len(M))
L=pd.concat([M.assign(y=M[f"composite{k+1}"],t=float(k)) for k in range(3)]).dropna(subset=["y"]).reset_index(drop=True)
X=np.column_stack([np.ones(len(L)),L.a,L.t,L.a*L.t,L.education,L.age,L.female])
import warnings; warnings.simplefilter("ignore")
for s in (None,L.t):
    m=R.mixed(L.y,X,L.id,s); s2=smf.mixedlm("y~a*t+education+age+female",L,groups=L.id,re_formula="~t" if s is not None else None).fit(reml=True)
    print(m["test"]([0,0,0,1,0,0,0]),s2.params["a:t"],s2.bse["a:t"],m["G"],m["s2"],s2.cov_re.values,s2.scale,m["singular"],m["r2c"])
E
$TMPDIR/w/v/bin/python $TMPDIR/w/beh.py
```

```
70 1097.3456258773804
```

```
## all 91
composite1 {'n_mtbi': 58, 'n_control': 32, 'mtbi': np.float64(0.608), 'mtbi_sd': np.float64(0.554), 'control': np.float64(0.968), 'control_sd': np.float64(0.456), 'logodds': np.float64(1.068), 'low': np.float64(0.084), 'high': np.float64(2.147), 'p': np.float64(0.04), 'max_cook': np.float64(0.182), 'influential': []}
fluency1 {'n_mtbi': 58, 'n_control': 32, 'mtbi': np.float64(0.455), 'mtbi_sd': np.float64(0.649), 'control': np.float64(0.867), 'control_sd': np.float64(0.588), 'logodds': np.float64(0.851), 'low': np.float64(0.071), 'high': np.float64(1.684), 'p': np.float64(0.037), 'max_cook': np.float64(0.189), 'influential': []}
control1 {'n_mtbi': 58, 'n_control': 32, 'mtbi': np.float64(0.781), 'mtbi_sd': np.float64(0.674), 'control': np.float64(1.03), 'control_sd': np.float64(0.452), 'logodds': np.float64(0.523), 'low': np.float64(-0.329), 'high': np.float64(1.412), 'p': np.float64(0.234), 'max_cook': np.float64(0.168), 'influential': []}
memory1 {'n_mtbi': 58, 'n_control': 32, 'mtbi': np.float64(0.295), 'mtbi_sd': np.float64(0.66), 'control': np.float64(0.517), 'control_sd': np.float64(0.707), 'logodds': np.float64(0.389), 'low': np.float64(-0.322), 'high': np.float64(1.135), 'p': np.float64(0.292), 'max_cook': np.float64(0.177), 'influential': []}
## paper-matched 88
composite1 {'n_mtbi': 56, 'n_control': 31, 'mtbi': np.float64(0.614), 'mtbi_sd': np.float64(0.537), 'control': np.float64(0.975), 'control_sd': np.float64(0.462), 'logodds': np.float64(1.147), 'low': np.float64(0.143), 'high': np.float64(2.255), 'p': np.float64(0.031), 'max_cook': np.float64(0.183), 'influential': []}
fluency1 {'n_mtbi': 56, 'n_control': 31, 'mtbi': np.float64(0.441), 'mtbi_sd': np.float64(0.621), 'control': np.float64(0.893), 'control_sd': np.float64(0.579), 'logodds': np.float64(1.062), 'low': np.float64(0.236), 'high': np.float64(1.966), 'p': np.float64(0.015), 'max_cook': np.float64(0.183), 'influential': []}
control1 {'n_mtbi': 56, 'n_control': 31, 'mtbi': np.float64(
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
p="entries/nwakamma-2024/restmtbi.py"; s=open(p).read()
old=s[s.index("    done = {}\n\n    def run("):s.index("        bad = bad_channels(y, xyz[:channels], seed)")]
new='''    done = {}

    def run(name, blocks_x, channels, seed=MATLAB_SEED, line_first=False, cpz=False, key="both"):
        """The filter, CleanLine and the wavelet step treat each channel alone, so runs share them."""
        if key not in done:
            b = [v[:64] for v in blocks_x]
            lengths = [v.shape[1] for v in b]
            if line_first:
                y = clean_line(np.concatenate([v - v.mean(1, keepdims=True) for v in b], 1))
                y = np.concatenate([bandpass(v) for v in np.split(y, np.cumsum(lengths)[:-1], 1)], 1)
            else:
                y = clean_line(np.concatenate([bandpass(v) for v in b], 1))
            done[key] = (y, wavelet_clean(y), lengths)
        y, clean, lengths = done[key]
        y, clean = y[:channels], clean[:channels]
'''
s=s.replace(old,new).replace('run("line_first", raw, 64, line_first=True)','run("line_first", raw, 64, line_first=True, key="line_first")')
s=s.replace('''def _random_projector(xyz, seed, n_samples=50):''','''_projectors = {}


def _random_projector(xyz, seed):
    """The electrodes have the same positions in every file, so the projectors are kept from one participant to the next."""
    key = (seed, xyz.tobytes())
    if key not in _projectors:
        if len(_projectors) > 60:
            _projectors.clear()
        _projectors[key] = _make_projector(xyz, seed)
    return _projectors[key]


def _make_projector(xyz, seed, n_samples=50):''')
open(p,"w").write(s)
E
cat > $TMPDIR/w/an.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,"entries/nwakamma-2024")
import restmtbi as R, numpy as np, pandas as pd
pd.set_option("display.width",220); pd.set_option("display.max_columns",40)
if __name__=="__main__":
    F=R.list_files(); part,P,N=R.load_people(F); D=pickle.load(open(os.environ["TMPDIR"]+"/w/D.pkl","rb"))
    subs=list(D); ids=part.set_index("participant_id").Original_ID
    dem=P.set_index("id").loc[ids[subs]]; dem.index=subs; ctl=dem.control
    q=pd.DataFrame({s:{**{k:D[s][k] for k in("seconds","alpha_closed_open","raw_sd")},"good":64-len(D[s]["runs"]["main"]["bad"]),"good63":63-len(D[s]["runs"]["scalp63"]["bad"]),"kept":D[s]["runs"]["main"]["kept"],"seg":D[s]["runs"]["main"]["segments"],"veogbad":"VEOG" in D[s]["runs"]["main"]["bad"]} for s in subs}).T.astype(float)
    print(q.groupby(ctl).agg(["mean","std","min"]).T.to_string()); print(q[q.alpha_closed_open<1.2]); 
    print("seed diff in bad lists",{r:sum(set(D[s]["runs"][r]["bad"])!=set(D[s]["runs"]["main"]["bad"]) for s in subs) for r in D[subs[0]]["runs"]})
    V={"base":{}, "within":dict(welch="within")}
    V.update({r:dict(run=r) for r in ("line_first","scalp63","cpz","first","last","seed1","seed2","seed3","seed4","seed5")})
    V.update({"halfHz":dict(grid=.5),"log":dict(how="log"),"channels":dict(how="channels")})
    T={}; t=time.time()
    for v,k in V.items():
        for reg in ("whole","FP","frontal","parietal"):
            T[v,reg]=R.table(D,subs,region=reg,**k)
    print("fits",time.time()-t); pickle.dump((T,dem),open(os.environ["TMPDIR"]+"/w/T.pkl","wb"))
    meas=["offset","exponent","alpha_cf","alpha_pw","alpha_sd","beta_cf","beta_pw","beta_sd"]
    for v in V:
        for reg in ("whole","FP","frontal","parietal"):
            x=T[v,reg]; d=dem.join(x); lo=x.r2<.95; d=d[~lo]; s=f"{v:10s} {reg:8s} R2<.95:{int(lo.sum())} r2 "+"/".join(f"{a:.3f}" for a in x.r2.groupby(ctl).mean())+" npk "+"/".join(f"{a:.2f}" for a in d.peaks.groupby(d.control).mean())
            for m in (meas if reg in("whole","FP") else ["alpha_cf"]):
                r=R.logistic(d,m); s+=f" | {m} {r['mtbi']:.2f},{r['control']:.2f} b{r['logodds']:.2f} p{r['p']:.3f}"+("*C" if r["influential"] else "")
            print(s)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/an.py; ps aux | grep -c "full.py"
```

```
Thu Dec 31 11:57:03 UTC 2026
control                          0           1
seconds           mean  119.649545  117.347538
                  std     2.563771   11.853267
                  min   103.030000   60.034000
alpha_closed_open mean    5.422942    5.573488
                  std     5.493405    8.746146
                  min     1.063549    0.003133
raw_sd            mean   29.852560   37.146097
                  std    21.076230   55.692902
                  min     9.959256   15.013757
good              mean   61.204545   59.153846
                  std     1.759751    7.281166
                  min    54.000000   26.000000
good63            mean   61.090909   59.076923
                  std     1.997885    7.445391
                  min    54.000000   25.000000
kept              mean   53.863636   53.307692
                  std     3.031547    6.031711
                  min    44.000000   29.000000
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/w/an2.py <<'E'
import sys,os,pickle,time,warnings; sys.path.insert(0,"entries/nwakamma-2024"); warnings.simplefilter("ignore")
import restmtbi as R, numpy as np, pandas as pd
if __name__=="__main__":
    F=R.list_files(); D=pickle.load(open(os.environ["TMPDIR"]+"/w/D.pkl","rb")); T,dem=pickle.load(open(os.environ["TMPDIR"]+"/w/T.pkl","rb")); subs=list(D); part,P,N=R.load_people(F)
    ids=part.set_index("participant_id").Original_ID
    V={"sum":{}, "trapz":dict(form="trapz"),"sum_within":dict(welch="within"),"trapz_within":dict(form="trapz",welch="within"),"sum_ch":dict(by_channel=True),"trapz_ch":dict(form="trapz",by_channel=True),"half_sum":dict(grid=.5),"half_trapz":dict(grid=.5,form="trapz")}
    V.update({r:dict(run=r,form="trapz") for r in ("line_first","scalp63","cpz","first","last","seed1")})
    for v,k in V.items():
        for reg in ("whole","FP"):
            x=pd.DataFrame({s:R.canonical(D[s],region=reg,**k) for s in subs}).T; d=dem.join(x); o=f"{v:12s} {reg:6s}"
            for m in list(R.BANDS)+["iaf8","iaf9"]:
                r=R.logistic(d,m); o+=f" | {m} {r['mtbi']:.3f},{r['control']:.3f} b{r['logodds']:.2f} p{r['p']:.3f}"+("*C" if r["influential"] else "")
            print(o)
    for v in ("base","within","halfHz","log","first","last","scalp63","cpz","channels"):
        for reg in ("FP","whole","frontal"):
            a=T[v,reg].alpha_cf; print(v,reg,"<8 mTBI",int((a[dem.control==0]<8).sum()),"ctl",int((a[dem.control==1]<8).sum()),"NaN",int(a.isna().sum()),"beta NaN",int(T[v,reg].beta_cf.isna().sum()),end="; ")
        print()
    M=dem[dem.control==0]
    for v in ("base","within","halfHz","log","channels","first","last","line_first","scalp63","cpz","seed1","seed3"):
        a=T[v,"FP"].alpha_cf
        for y in ("composite","fluency"):
            L=pd.concat([M.assign(a=a,y=M[f"{y}{k+1}"],t=float(k)) for k in range(3)]).dropna(subset=["y","a"]); L["s"]=L.index; L=L.reset_index(drop=True)
            X=np.column_stack([np.ones(len(L)),L.a,L.t,L.a*L.t,L.education,L.age,L.female])
            for sl in (True,False):
                m,ck=R.cooks_mixed(L.y,X,L.s,L.t if sl else None); r=m["test"]([0,0,0,1,0,0,0]); mu,sd=M.join(a.rename("a")).a.mean(),M.join(a.rename("a")).a.std()
                sl_=[m["test"]([0,0,1,z,0,0,0]) for z in (mu-sd,mu,mu+sd)]
                print(v,y,"slope" if sl else "int",m["n"],m["groups"],f"b{r['b']:.4f} [{r['low']:.3f},{r['high']:.3f}] df{r['df']:.1f} p{r['p']:.3f} pn{r['p_normal']:.3f} R2c{m['r2c']:.3f} corr{m['corr']:.2f} sing{m['singular']} cookmax {max(ck['person'].values()):.2f} {max(ck['row'].values()):.2f}"," slopes "+" ".join(f"{q['b']:.3f}(p{q['p']:.3f})" for q in sl_))
    print(M[["composite1","composite2","composite3"]].notna().sum())
    b=max(subs,key=lambda s:len(D[s]["runs"]["main"]["bad"])); print(b,ids[b],D[b]["runs"]["main"]["bad"],D[b]["raw_sd"])
E
$TMPDIR/w/v/bin/python $TMPDIR/w/an2.py
```

```
Thu Dec 31 11:58:25 UTC 2026
sum          whole  | delta 0.322,0.348 b0.62 p0.757 | theta 0.161,0.122 b-12.58 p0.023 | alpha 0.325,0.332 b1.74 p0.313 | beta1 0.103,0.114 b0.59 p0.931 | beta2 0.048,0.045 b-5.63 p0.602 | gamma 0.041,0.038 b-12.98 p0.295 | iaf8 9.864,10.231 b0.48 p0.081 | iaf9 10.023,10.269 b0.40 p0.218
sum          FP     | delta 0.279,0.306 b0.33 p0.876 | theta 0.167,0.125 b-11.57 p0.023 | alpha 0.372,0.371 b1.43 p0.383 | beta1 0.104,0.123 b4.34 p0.480 | beta2 0.047,0.045 b-2.80 p0.766 | gamma 0.030,0.030 b-9.29 p0.558 | iaf8 9.909,10.231 b0.40 p0.143 | iaf9 10.068,10.269 b0.35 p0.274
trapz        whole  | delta 0.244,0.269 b0.98 p0.681 | theta 0.129,0.099 b-15.18 p0.023 | alpha 0.286,0.294 b1.85 p0.320 | beta1 0.098,0.109 b0.38 p0.960 | beta2 0.046,0.044 b-5.39 p0.631 | gamma 0.043,0.040 b-11.65 p0.317 | iaf8 9.864,10.231 b0.48 p0.081 | iaf9 10.023,10.269 b0.40 p0.218
trapz        FP     | delta 0.211,0.236 b0.59 p0.812 | theta 0.131,0.099 b-14.29 p0.022 | alpha 0.326,0.324 b1.37 p0.434 | beta1 0.097,0.115 b4.36 p0.527 | beta2 0.044,0.042 b-2.86 p0.773 | gamma 0.031,0.031 b-8.35 p0.580 | iaf8 9.909,10.231 b0.40 p0.143 | iaf9 10.068,10.269 b0.35 p0.274
sum_within   whole  | delta 0.323,0.347 b0.58 p0.773 | theta 0.161,0.121 b-12.50 p0.021 | alpha 0.325,0.334 b1.79 p0.297 | beta1 0.102,0.114 b0.67 p0.920 | beta2 0.048,0.045 b-5.62 p0.607 | gamma 0.041,0.038 b-13.86 p0.276 | iaf8 9.864,10.308 b0.50 p0.070 | iaf9 10.023,10.346 b0.44 p0.180
sum_within   FP     | delta 0.280,0.304 b0.23 p0.912 | theta 0.167,0.125 b-11.08 p0.024 | alpha 0.373,0.373 b1.47 p0.367 | beta1 0.104,0.123 b4.42 p0.468 | beta2 0.047,0.045 b-2.69 p0.776 | gamma 0.031,0.030 b-10.16 p0.523 | iaf8 9.932,10.346 b0.51 p0.074 | iaf9 10.114,10.385 b0.46 p0.170
trapz_within whole  | delta 0.244,0.268 b0.95 p0.694 | theta 0.128,0.098 b-15.02 p0.023 | alpha 0.287,0.297 b1.94 p0.297 | beta1 0.098,0.110 b0.69 p0.926 | beta2 0.046,0.044 b-5.24 p0.643 | gamma 0.043,0.040 b-12.30 p0.301 | iaf8 9.8
[... 83 more lines not kept]
```

**Agent**

All the numbers are in. Before writing the notebook I'll read the checker's conventions and an existing header, and load the chart guidance for the one or two figures.

**Agent calls Bash**

```bash
cd  date -u; sed -n 60,500p tools/entry.py | grep -n "error\|problem\|append(\|warn" | cut -c1-220 | head -120; $TMPDIR/w/v/bin/python - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb")); print(n["metadata"])
for c in n["cells"][:6]: print("----",c["cell_type"],c["metadata"],"".join(c["source"])[:2500])
E
```

```
Thu Dec 31 11:59:44 UTC 2026
22:        self.errors: list[str] = []
24:    def error(self, where, message: str) -> None:
25:        self.errors.append(f"{where}: {message}")
82:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
85:                 for err in sorted(schema(schema_name).iter_errors(_plain(data)), key=lambda e: list(e.path)))
90:    data, problem = _parsed(path.read_text())
91:    if problem:
92:        report.error(path.relative_to(ROOT), problem)
100:    for message in _schema_errors(path.read_text(), schema_name):
101:        report.error(path.relative_to(ROOT), message)
130:        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
135:        report.error(rel / name, "notebook is not listed in entry.yaml")
137:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
141:            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")
145:        report.error(rel, "no requirements.in")
147:        report.error(rel, "no requirements.lock.txt; run `tools/entry.py lock`")
151:            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
158:                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")
169:            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
[... 167 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/cd8018878ffe4307db8cb5b65b58400d/dataviz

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
cd  cat > $TMPDIR/w/x.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/nwakamma-2024")
import restmtbi as R, numpy as np, pandas as pd
F=R.list_files(); G=R.list_files("1.0.0"); print("ids differ:",[k for k in set(F)|set(G) if F.get(k,{}).get("id")!=G.get(k,{}).get("id")])
part,P,N=R.load_people(F)
D=pickle.load(open(os.environ["TMPDIR"]+"/w/D.pkl","rb"))
for s,d in D.items():
    if abs(d["seconds"]-120)>1: print(s,d["seconds"],d["blocks"])
for s in ("sub-001","sub-040"):
    e=R.read_tsv(F,R.eeg_name(s,"events.tsv")); print(e.groupby(["value","trial_type"],dropna=False).size())
print(R.read(F,R.eeg_name("sub-001","events.json")).decode()); print(R.read(F,R.eeg_name("sub-001","channels.tsv")).decode()[:60]); print(R.read(F,R.eeg_name("sub-001","coordsystem.json")).decode())
print([k for k in F if k.startswith(("sub-027","sub-028")) and k.endswith(".fdt")])
n3=F[R.eeg_name("sub-027","eeg.set")]["id"],F[R.eeg_name("sub-028","eeg.set")]["id"]; print(n3)
import collections; c=collections.Counter(k[:7] for k in F if k.endswith(".fdt")); print(len(c))
p=part.merge(P,left_on="Original_ID",right_on="id",how="inner"); print("sex mismatch",(p.sex!=p.female).sum(),(p.age_x!=p.age_y).sum(),(p.Group!=p.control).sum())
print(P[P.days.gt(14)|P.days.lt(3)][["id","days"]].to_string())
E
$TMPDIR/w/v/bin/python $TMPDIR/w/x.py
```

```
ids differ: ['dataset_description.json', 'CHANGES']
sub-016 110.028 [(np.float64(0.284), np.float64(50.296)), (np.float64(466.994), np.float64(527.01))]
sub-035 103.03 [(np.float64(0.804), np.float64(43.816)), (np.float64(762.432), np.float64(822.45))]
sub-063 60.034 [(np.float64(853.818), np.float64(913.852))]
value     trial_type                
S  1      Eyes Open: Every 1000 ms       60
S  2      Eyes Open: Every 1000 ms       60
S  3      Eyes Closed: Every 1000 ms     60
S  4      Eyes Closed: Every 1000 ms     60
S  5      STATUS                          1
S  6      STATUS                          1
S  7      STATUS                          1
S  8      STATUS                          1
S200      Target Tone                    38
S201      Standard Tone                 184
S202      Novel Tone                     38
boundary  STATUS                          1
dtype: int64
value     trial_type                
R 12      STATUS                        260
[... 37 more lines not kept]
```

**Agent**

Versions 1.0.0 and 1.1.0 differ only in the title files. Now I'll build the notebook, developing its cells against the spectra I've already computed so the full pipeline only has to run once more.

**Agent calls Bash**

```bash
cd  grep -n -i "categorical" -A14 /tmp/claude-1001/bundled-skills/*/*/dataviz/references/palette.md | grep "#" | head -5
python3 - <<'E'
p="entries/nwakamma-2024/restmtbi.py"; s=open(p).read()
a=s.index("    alpha = lambda bl:"); b=s.index('    veog = names.index("VEOG")')
s=s[:a]+'''    back = [names.index(c) for c in ("O1", "Oz", "O2", "PO7", "PO3", "POz", "PO4", "PO8")]

    def alpha(bl):       # median over posterior channels of 8 to 12 Hz power, for the check of the trigger codes
        p = [signal.welch(signal.detrend(b[back]), FS, nperseg=2 * FS)[1][:, 16:25].mean(1) for b in bl]
        return float(np.median(np.mean(p, 0)))
'''+s[b:]
open(p,"w").write(s)
E
mkdir -p $TMPDIR/w/nb; cat > $TMPDIR/w/nb/code.py <<'E'
#%% setup
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportions_ztest

import restmtbi as R

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)

started = time.time()
files = R.list_files()
part, people, notes = R.load_people(files)
other = R.list_files("1.0.0")
print("files in 1.1.0:", len(files), "; names whose content differs from 1.0.0:",
      sorted(k for k in set(files) | set(other) if files.get(k, {}).get("id") != other.get(k, {}).get("id")))
#%% sanity
print("participants.tsv, Group 0 mTBI, 1 control, 2 chronic TBI:", part.Group.value_counts().sort_index().to_dict())
print("rows of code/BigAgg_4BIDS.xlsx:", len(people), "; without age or scores:", people.id[people.age.isna()].tolist())
print("\nThe sheet's own list of excluded participants (URSI):")
for u, why in zip(notes.Excludes, notes.Reason):
    if pd.notna(u):
        print(f"  {int(u):>6} = {people.id[people.ursi == int(u)].tolist()}  {why}")
stopped = people.id[people.ursi.isin([22988, 29316, 48884])].tolist()     # disenrolled during the first visit
cohort = people[~people.id.isin(stopped)].set_index("id", drop=False)
m = part[part.Group < 2].merge(people, left_on="Original_ID", right_on="id", suffixes=("_tsv", ""))
print("\nparticipants.tsv against the sheet, disagreements in sex, age, group:",
      int((m.sex != m.female).sum()), int((m.age_tsv != m.age).sum()), int((m.Group != m.control).sum()))
print("sheet, disenrolled left out:", cohort.groupby("control").size().to_dict(), "; with EEG in the snapshot:",
      cohort[cohort.id.isin(part.Original_ID)].groupby("control").size().to_dict())
print("scores available at sessions 1, 2, 3 (rows: mTBI, control):")
print(cohort.groupby("control")[["composite1", "composite2", "composite3"]].count().to_string(header=False))
print("\nranges:\n", cohort[["age", "education", "days"] + [f"{k}1" for k in R.SCORES]].agg(["min", "max", "count"]).round(2).to_string())
#%% finding-duplicate-recording
same = [R.eeg_name(s, "eeg.fdt") for s in ("sub-027", "sub-028")]
for f in same:
    print(f, files[f]["size"], files[f]["id"])
a, b = (R.read_block(files, s, 60, 70) for s in ("sub-027", "sub-028"))
print("10 s of samples identical:", bool((a == b).all()))
print(part[part.participant_id.isin(["sub-027", "sub-028"])].to_string(index=False))
print("URSI of participant 3013 in the sheet:", people.ursi[people.id == 3013].tolist())
#%% finding-duplicate-scores
raw = pd.read_excel(__import__("io").BytesIO(R.read(files, "code/BigAgg_4BIDS.xlsx")), sheet_name="S1")
cols = ["Exec_Composite", "Exec_SE", "Fluency_Fac", "Fluency_SE", "CogCtl_Fac", "CogCtl_SE", "WM_Fac", "WM_SE"]
dup = raw[raw[cols[0]].notna() & raw.duplicated(cols, keep=False)]
print(dup[["SubID", "ControlEquals1", "Age"] + cols].to_string(index=False))
print("other tests of the same visit:\n", dup[["SubID", "TOPF_TotalStdScore", "CodingScaledScore", "DigitSpanTotal", "HVLTR_T4"]].to_string(index=False))
#%% finding-eeg-missing
have = {k.split("/")[0] for k in files if k.endswith("ses-01_task-ThreeStimAuditoryOddball_eeg.fdt")}
ids = part[part.participant_id.isin(have) & (part.Group < 2)].Original_ID
miss = cohort[~cohort.id.isin(ids)]
print("participants of the sheet with session 1 EEG:", cohort[cohort.id.isin(ids)].groupby("control").size().to_dict(), "(0 mTBI, 1 control); paper: 56 and 32")
print("in the sheet, without EEG: mTBI", miss.id[miss.control == 0].tolist(), "; control", miss.id[miss.control == 1].tolist())
#%% process
subs = [s for s, g in zip(part.participant_id, part.Group) if g < 2 and s != "sub-027"]     # sub-027 is sub-028 again
SEED = zlib.crc32(b"nwakamma-2024/fig2-fp-alpha-frequency-slower")
data = R.process_all(files, subs, seeds=[SEED + 1000 * k for k in range(5)])
key = part.set_index("participant_id").Original_ID
who = cohort.loc[key[subs]].set_axis(subs)
group = who.control
print(f"{len(data)} participants, {group.value_counts().sort_index().to_dict()} (0 mTBI, 1 control); {time.time() - started:.0f} s")
#%% sanity
q = pd.DataFrame({s: {"seconds": d["seconds"], "raw_sd_uV": d["raw_sd"], "alpha_closed/open": d["alpha_closed_open"],
                      "good_of_64": 64 - len(d["runs"]["main"]["bad"]), "segments": d["runs"]["main"]["segments"],
                      "kept": d["runs"]["main"]["kept"]} for s, d in data.items()}).T
print(q.groupby(group).agg(["mean", "std", "min", "max"]).round(2).T.unstack().to_string())
print("\nposterior alpha higher with eyes closed:", int((q["alpha_closed/open"] > 1).sum()), "of", len(q), "; median ratio", round(q["alpha_closed/open"].median(), 2))
print("eyes closed data not about 120 s:", q.seconds[(q.seconds - 120).abs() > 1].round(1).to_dict())
print("fewest good channels:", q.good_of_64.nsmallest(4).astype(int).to_dict(), "; VEOG found bad in", sum("VEOG" in d["runs"]["main"]["bad"] for d in data.values()))
print("participants whose bad channels change with the random subsets (5 seeds):",
      [sum(set(d["runs"][f"seed{k}"]["bad"]) != set(d["runs"]["main"]["bad"]) for d in data.values()) for k in range(1, 6)])
tones = {}
for s in subs[:12]:
    e = R.read_tsv(files, R.eeg_name(s, "events.tsv"))
    t = e.onset[e.value.isin(["S200", "S201", "S202"])]
    r2 = max(b[1] for b in R.rest_blocks(e) + R.rest_blocks(e, ("S  1", "S  2")))
    tones[s] = (round(float(r2)), round(float(t.min())), round(float(t.max())), round(float((t > r2).mean()), 2))
print("end of second rest, first tone, last tone (s), fraction of tones after the second rest, 12 files:\n", tones)
#%% readings
READ = {"main": {}, "within segments": {"welch": "within"}, "line noise first": {"run": "line_first"},
        "63 scalp channels": {"run": "scalp63"}, "CPz restored": {"run": "cpz"}, "first block only": {"run": "first"},
        "last block only": {"run": "last"}, "0.5 Hz grid": {"grid": 0.5}, "mean of log power": {"how": "log"},
        "fit per channel": {"how": "channels"}}
SEEDS = {f"seed {k}": {"run": f"seed{k}"} for k in range(1, 6)}
T = {}


def fits(name, region):
    if (name, region) not in T:
        T[name, region] = R.table(data, subs, region=region, **{**READ, **SEEDS}[name])
    return T[name, region]


def usable(name, region):
    f = fits(name, region)
    return who.join(f)[f.r2 >= 0.95]


def compare(measures, region, names=None, paper=None):
    """The logistic model of each measure under each reading: means, log odds of control, 95% interval, p."""
    for m in measures:
        rows = []
        for n in names or list(READ):
            r = R.logistic(usable(n, region), m)
            rows.append([n, r["n_mtbi"], r["n_control"], r["mtbi"], r["control"], r["logodds"], r["low"], r["high"], r["p"], r["max_cook"]])
        t = pd.DataFrame(rows, columns=["reading", "mTBI n", "ctl n", "mTBI mean", "ctl mean", "log odds", "low", "high", "p", "max Cook"])
        print(f"\n{region}, {m}" + (f"   paper: {paper[m]}" if paper and m in paper else ""))
        print(t.round(3).to_string(index=False))


for n in READ:
    for region in ("whole", "FP", "frontal", "parietal"):
        fits(n, region)
drop = pd.DataFrame({(n, r): {"R2<.95": int((fits(n, r).r2 < .95).sum()), "no alpha peak": int(fits(n, r).alpha_cf.isna().sum()),
                              "no beta peak": int(fits(n, r).beta_cf.isna().sum())} for n in READ for r in ("whole", "FP", "frontal", "parietal")}).T
print("participants left out, of", len(subs)); print(drop.unstack().to_string())
#%% claim:table1-cohort-matched
def welch(a, b):
    r = stats.ttest_ind(a, b, equal_var=False)
    c = r.confidence_interval()
    return f"p = {r.pvalue:.3f}, CI {c.low:.3f} to {c.high:.3f}"


def demographics(d, name):
    a, b = d[d.control == 0], d[d.control == 1]
    f, n = [int(a.female.sum()), int(b.female.sum())], [len(a), len(b)]
    p = stats.chi2_contingency([[f[0], n[0] - f[0]], [f[1], n[1] - f[1]]], correction=True)[1]
    print(f"{name}\n  n {n}; age {a.age.mean():.2f} ({a.age.std():.2f}) and {b.age.mean():.2f} ({b.age.std():.2f}), {welch(a.age, b.age)}")
    print(f"  female {f}, corrected chi-squared p = {p:.3f}; days {a.days.mean():.2f} ({a.days.std():.2f}), range {a.days.min():.0f} to {a.days.max():.0f}")
    print(f"  education {a.education.mean():.2f} ({a.education.std():.2f}) and {b.education.mean():.2f} ({b.education.std():.2f}), Welch {welch(a.education, b.education)}"
          f"; pooled p = {stats.ttest_ind(a.education, b.education).pvalue:.3f}")


print("paper: n [56, 32]; age 29.25 (10.82) and 30.21 (11.25), p 0.695; female [22, 15], p 0.638; days 10.42 (3.26); education 13.48 (2.16) and 14.62 (2.76), p 0.049\n")
demographics(cohort, "sheet, disenrolled left out (main)")
demographics(who, "participants with EEG in the snapshot")
#%% finding-cohort
import itertools
target = {"age": 29.25, "education": 13.48, "days": 10.42, "composite1": .614, "fluency1": .440, "control1": .803, "memory1": .317}
unit = {"age": .01, "education": .01, "days": .01}
mt = cohort[cohort.control == 0]
off = {c: max(abs(mt.drop(list(c))[k].mean() - v) / unit.get(k, .001) for k, v in target.items() if k != "days") for c in itertools.combinations(mt.id, 2)}
best = sorted(off, key=off.get)[:3]
print("the 58 mTBI participants less two: largest difference from the printed means, in units of the last printed digit")
for c in best:
    print("  without", c, round(off[c], 1))
k = mt.drop(list(best[0]))
print("means without them:", k[list(target)].mean().round(3).to_dict(), "; female", int(k.female.sum()))
print("still included: no loss of consciousness", [i for i in (3004, 3056) if i in k.id], "; earlier TBI", [i for i in (3024,) if i in k.id],
      "; outside 3 to 14 days", k.days[(k.days < 3) | (k.days > 14)].to_dict())
#%% claim:table1-education-differs
demographics(cohort, "sheet, disenrolled left out (main)")
demographics(cohort.drop(best[0]), "without the two the paper appears to leave out")
demographics(who, "participants with EEG in the snapshot")
#%% claim:supptable1-preprocessing-quality
print("paper: file length 120.12 (5.19) and 116.81 (15.01); good channels 60.92 and 59.81; percent 95.20 and 93.45\n")
for run in ("main", "63 scalp channels", "first block only", "last block only"):
    name = READ[run].get("run", "main")
    r = pd.DataFrame({s: {"seconds": d["runs"][name]["seconds"], "good": d["runs"][name]["channels"] - len(d["runs"][name]["bad"]),
                          "percent": 100 - 100 * len(d["runs"][name]["bad"]) / d["runs"][name]["channels"]} for s, d in data.items()}).T
    for c in r:
        a, b = r[c][group == 0], r[c][group == 1]
        print(f"{run:18s} {c:8s} mTBI {a.mean():7.2f} ({a.std():.2f})  control {b.mean():7.2f} ({b.std():.2f})  {welch(a, b)}")
#%% claim:suppfig1-model-fit
print("paper: whole brain 0.993 and 0.991, FP 0.991 and 0.990, none below 0.95\n")
rows = []
for n in [*READ, *SEEDS]:
    for region in ("whole", "FP"):
        r = fits(n, region).r2
        rows.append([n, region, *r.groupby(group).mean(), r.min(), int((r < .95).sum())])
print(pd.DataFrame(rows, columns=["reading", "region", "mTBI", "control", "lowest", "below 0.95"]).round(4).to_string(index=False))
#%% claim:aperiodic-whole-brain-no-difference
paper = {"offset": "log odds -0.832 (-2.928 to 1.168), p 0.421", "exponent": "log odds -0.926 (-3.307 to 1.423), p 0.437"}
compare(["offset", "exponent"], "whole", [*READ, *SEEDS], paper)
#%% claim:aperiodic-fp-no-difference
paper = {"offset": "log odds -1.045 (-2.763 to 0.553), p 0.212", "exponent": "log odds -1.026 (-3.297 to 1.166), p 0.362"}
compare(["offset", "exponent"], "FP", [*READ, *SEEDS], paper)
#%% claim:peak-counts
tol = {("whole", 0): (3.94, .41), ("whole", 1): (3.03, .43), ("FP", 0): (4.26, .37), ("FP", 1): (4.37, .45)}
print("paper: whole brain 3.94 and 3.03, FP 4.26 and 4.37\n")
rows = []
for n in [*READ, *SEEDS]:
    v = {(r, g): usable(n, r).peaks[group == g].mean() for r, g in tol}
    rows.append([n, *v.values(), sum(abs(v[k] - t[0]) <= t[1] for k, t in tol.items())])
print(pd.DataFrame(rows, columns=["reading", "whole mTBI", "whole ctl", "FP mTBI", "FP ctl", "within tolerance"]).round(2).to_string(index=False))
#%% claim:group-peaks-alpha-beta1
from fooof import FOOOF
for n in READ:
    kw = READ[n]
    u = usable(n, "whole")
    line = f"{n:18s} (a) mean centres mTBI {u.alpha_cf[group == 0].mean():.2f}, {u.beta_cf[group == 0].mean():.2f}; control {u.alpha_cf[group == 1].mean():.2f}, {u.beta_cf[group == 1].mean():.2f}"
    if kw.get("how") is None:
        k = slice(None, None, 2) if kw.get("grid", 1) == 1 else slice(None)
        for g, lab in ((0, "mTBI"), (1, "control")):
            sp = np.mean([R.region_power(data[s], kw.get("run", "main"), "whole", kw.get("welch", "joined")).mean(0) for s in subs if group[s] == g], 0)
            fm = FOOOF((2, 12), 8, 0, 2, "fixed", verbose=False)
            fm.fit(R.FREQS[k], sp[k], [1, 50])
            pk = fm.peak_params_[np.argsort(-fm.peak_params_[:, 1])][:2]
            line += f"; (b) {lab} " + ", ".join(f"{c:.2f} Hz" for c in sorted(pk[:, 0]))
    print(line)
#%% claim:table2-whole-brain-periodic-no-difference
paper = {"alpha_cf": "9.898, 10.272, log odds 0.407, p 0.094", "alpha_pw": "0.977, 1.029, 0.555, p 0.374", "alpha_sd": "1.404, 1.558, 0.714, p 0.140",
         "beta_cf": "19.603, 19.540, 0.042, p 0.594", "beta_pw": "0.377, 0.440, p 0.204", "beta_sd": "3.045, 3.664, CI -0.060 to 0.501"}
SIX = ["alpha_cf", "alpha_pw", "alpha_sd", "beta_cf", "beta_pw", "beta_sd"]
compare(SIX, "whole", [*READ, *SEEDS], paper)
print("\nsignificant (p < 0.05) under each reading:", {n: [m for m in SIX if R.logistic(usable(n, "whole"), m)["p"] < .05] for n in [*READ, *SEEDS]})
f64 = who.join(R.table(data, subs, region="whole64"))
print("VEOG counted in the whole brain, p:", {m: round(R.logistic(f64, m)["p"], 3) for m in SIX})
print("Gaussian height for the power, p:", {m: round(R.logistic(usable("main", "whole"), m)["p"], 3) for m in ("alpha_gpw", "beta_gpw")})
print("FOOOF's bandwidth (twice the SD), means of alpha and beta:", (2 * usable("main", "whole")[["alpha_sd", "beta_sd"]].groupby(group).mean()).round(2).values.tolist())
#%% claim:fig2-fp-alpha-frequency-slower
compare(["alpha_cf"], "FP", [*READ, *SEEDS], {"alpha_cf": "9.760, 10.476, log odds 0.592 (0.131 to 1.136), p 0.020"})
u = usable("main", "FP")
r = R.logistic(u, "alpha_cf")
print("\nmain reading: SD", round(r["mtbi_sd"], 3), round(r["control_sd"], 3), "(paper 1.311, 0.913); influential (Cook > 0.5):", r["influential"])
print("without sub-024 (38 bad channels): p =", round(R.logistic(u.drop("sub-024"), "alpha_cf")["p"], 3))
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6), gridspec_kw={"width_ratios": [1.6, 1]})
ink, colour = "#52514e", {0: "#2a78d6", 1: "#1baf7a"}
for g, lab in ((0, "mTBI"), (1, "control")):
    y = np.log10([R.region_power(data[s], "main", "FP").mean(0)[::2] for s in u.index if group[s] == g])
    ax[0].plot(R.FREQS[::2], y.mean(0), color=colour[g], lw=2, label=lab)
    v = u.alpha_cf[group == g].dropna()
    ax[1].plot(g + np.linspace(-.18, .18, len(v)), v, "o", ms=6, color=colour[g], mec="white", mew=.8)
    ax[1].hlines(v.mean(), g - .28, g + .28, color=ink, lw=2)
ax[0].axvspan(5, 15, color="#e8e7e3", zorder=0)
ax[0].set(xlabel="Frequency (Hz)", ylabel="log10 power (µV²/Hz)", title="FP spectrum, mean of log power")
ax[0].legend(frameon=False)
ax[1].set(xticks=[0, 1], xticklabels=["mTBI", "control"], ylabel="Alpha centre frequency (Hz)", title="Each participant, and the mean", xlim=(-.5, 1.5))
for x in ax:
    x.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.show()
print("all points lie inside the axes; centre frequency", round(u.alpha_cf.min(), 2), "to", round(u.alpha_cf.max(), 2), "Hz")
#%% claim:table2-fp-other-periodic-no-difference
paper = {"alpha_pw": "1.119, 1.131, log odds -0.264, p 0.662", "alpha_sd": "1.430, 1.399, -0.238, p 0.607", "beta_cf": "20.459, 19.961, -0.051, p 0.546",
         "beta_pw": "0.472, p 0.204", "beta_sd": "3.560, 3.587, -0.061, p 0.674"}
compare(SIX[1:], "FP", [*READ, *SEEDS], paper)
low = {n: min((R.logistic(usable(n, "FP"), m)["p"], m) for m in SIX[1:]) for n in [*READ, *SEEDS]}
print("\nsmallest p under each reading:", {n: (round(p, 3), m) for n, (p, m) in low.items()})
print("Gaussian height for the power, p:", {m: round(R.logistic(usable("main", "FP"), m)["p"], 3) for m in ("alpha_gpw", "beta_gpw")})
#%% claim:suppfig3-frontal-electrodes-drive
for region, p in (("frontal", "p 0.028"), ("parietal", "p 0.198")):
    compare(["alpha_cf"], region, [*READ, *SEEDS], {"alpha_cf": p})
#%% claim:alpha-slowing-outside-canonical-band
rows = []
for n in READ:
    rows.append([n] + [int((usable(n, r).alpha_cf[group == g] < 8).sum()) for r in ("FP", "whole", "frontal") for g in (0, 1)])
print("participants with an alpha centre frequency below 8 Hz")
print(pd.DataFrame(rows, columns=["reading", "FP mTBI", "FP ctl", "whole mTBI", "whole ctl", "frontal mTBI", "frontal ctl"]).to_string(index=False))
print("main reading, FP, mTBI below 8 Hz:", u.alpha_cf[(group == 0) & (u.alpha_cf < 8)].round(2).to_dict())
#%% canonical
CANON = {f"{form}, {n}": {"form": form, **kw} for form in ("sum", "trapz") for n, kw in
         [("main", {}), ("within segments", {"welch": "within"}), ("per channel", {"by_channel": True}), ("line noise first", {"run": "line_first"}),
          ("63 scalp channels", {"run": "scalp63"}), ("CPz restored", {"run": "cpz"}), ("first block only", {"run": "first"}), ("last block only", {"run": "last"}),
          ("0.5 Hz grid", {"grid": .5}), *[(f"seed {k}", {"run": f"seed{k}"}) for k in range(1, 6)]]}
K = {(n, region): who.join(pd.DataFrame({s: R.canonical(data[s], region=region, **kw) for s in subs}).T) for n, kw in CANON.items() for region in ("whole", "FP")}


def canon(measure, region, paper="", forms=("sum", "trapz")):
    rows = []
    for n in CANON:
        if n.split(",")[0] in forms:
            r = R.logistic(K[n, region], measure)
            rows.append([n if len(forms) > 1 else n.split(", ")[1], r["mtbi"], r["control"], r["logodds"], r["low"], r["high"], r["p"], r["max_cook"]])
    print(f"\n{region}, {measure}   paper: {paper}")
    print(pd.DataFrame(rows, columns=["reading", "mTBI mean", "ctl mean", "log odds", "low", "high", "p", "max Cook"]).round(3).to_string(index=False))


print("sum of the six bands, whole brain:", {f: K[f"{f}, main", "whole"][list(R.BANDS)].sum(axis=1).groupby(group).mean().round(3).tolist() for f in ("sum", "trapz")}, "(paper 0.962, 0.941)")
#%% claim:supp-theta-power-increased
canon("theta", "whole", "0.168, 0.135, log odds -12.104, p 0.012")
canon("theta", "FP", "0.170, 0.135, log odds -10.635, p 0.016")
#%% claim:supp-fp-beta1-power-decreased
canon("beta1", "FP", "0.124, 0.149, log odds 9.183 (0.871 to 18.238), p 0.035")
#%% claim:supp-other-relative-power-no-difference
NINE = [("whole", b) for b in ("delta", "alpha", "beta1", "beta2", "gamma")] + [("FP", b) for b in ("delta", "alpha", "beta2", "gamma")]
for f in ("sum", "trapz"):
    print(f"\n{f}, main reading")
    print(pd.DataFrame([[r, b, *(R.logistic(K[f"{f}, main", r], b)[k] for k in ("mtbi", "control", "logodds", "low", "high", "p"))] for r, b in NINE],
                       columns=["region", "band", "mTBI", "control", "log odds", "low", "high", "p"]).round(3).to_string(index=False))
print("\nsmallest p under each reading:")
for n in CANON:
    p, w = min((R.logistic(K[n, r], b)["p"], f"{r} {b}") for r, b in NINE)
    print(f"  {n:28s} {p:.3f} {w}")
#%% claim:supp-canonical-alpha-peak-slower
for region, p in (("whole", "9.875, 10.281, log odds 0.556, p 0.041"), ("FP", "9.892, 10.312, log odds 0.529, p 0.046")):
    for m in ("iaf8", "iaf9"):
        canon(m, region, p, ("sum",))
#%% claim:whole-brain-alpha-difference-disappears
def both(n):
    c = {k: R.logistic(K[f"sum, {n}", "whole"], k) for k in ("iaf8", "iaf9")}
    return c, R.logistic(usable(n, "whole"), "alpha_cf")


for n in ("main", "within segments", "line noise first", "63 scalp channels", "CPz restored", "first block only", "last block only", "0.5 Hz grid", *SEEDS):
    c, f = both(n)
    print(f"{n:18s} canonical, control minus mTBI: " + ", ".join(f"{k} {v['control'] - v['mtbi']:.3f} Hz p {v['p']:.3f}" for k, v in c.items()) +
          f"; parameterized {f['control'] - f['mtbi']:.3f} Hz p {f['p']:.3f}")
#%% claim:fp-alpha-slowing-more-pronounced
for region in ("FP", "whole"):
    print(region, "(paper: 0.716 against 0.420 Hz, 0.592 against 0.529)" if region == "FP" else "(paper: 0.374 against 0.406 Hz, 0.407 against 0.556)")
    for n in ("main", "within segments", "line noise first", "63 scalp channels", "CPz restored", "first block only", "last block only", "0.5 Hz grid", *SEEDS):
        c, f = {k: R.logistic(K[f"sum, {n}", region], k) for k in ("iaf8", "iaf9")}, R.logistic(usable(n, region), "alpha_cf")
        print(f"  {n:18s} parameterized {f['control'] - f['mtbi']:.3f} Hz, log odds {f['logodds']:.3f}; canonical " +
              ", ".join(f"{k} {v['control'] - v['mtbi']:.3f} Hz, {v['logodds']:.3f}" for k, v in c.items()))
#%% scores
def scores(name, paper):
    print("paper:", paper)
    sets = {"all with the score (main)": cohort, "without the two the paper appears to leave out": cohort.drop(best[0]),
            "without 3020 and 3023 (identical scores)": cohort.drop([3020, 3023]), "with EEG in the snapshot": who}
    for lab, d in sets.items():
        r = R.logistic(d, name)
        print(f"  {lab:48s} n {r['n_mtbi']}, {r['n_control']}; means {r['mtbi']:.3f} ({r['mtbi_sd']:.3f}), {r['control']:.3f} ({r['control_sd']:.3f}); "
              f"log odds {r['logodds']:.3f} ({r['low']:.3f} to {r['high']:.3f}), p {r['p']:.3f}; max Cook {r['max_cook']:.2f}")
#%% claim:fig3-composite-lower
scores("composite1", "means 0.614 (0.537), 0.974 (0.461); log odds 1.140 (0.131 to 2.253), p 0.033")
#%% claim:fig3-fluency-lower
scores("fluency1", "means 0.440 (0.620), 0.893 (0.578); log odds 1.060 (0.233 to 1.964), p 0.015")
#%% claim:table3-control-memory-no-difference
scores("control1", "cognitive control 0.803, 1.016; log odds 0.452 (-0.410 to 1.349), p 0.308")
scores("memory1", "working memory 0.317, 0.496; log odds 0.334 (-0.389 to 1.090), p 0.371")
#%% longitudinal
def long(name, score, omit=()):
    d = usable(name, "FP")
    d = d[(d.control == 0) & d.alpha_cf.notna()].drop(list(omit))
    L = pd.concat([d.assign(y=d[f"{score}{k + 1}"], t=float(k), person=d.index) for k in range(3)]).dropna(subset=["y"]).reset_index(drop=True)
    return L, d.alpha_cf


def model(name, score, slope=True, omit=(), months=False):
    L, a = long(name, score, omit)
    t = L.t * (2 if months else 1)
    X = np.column_stack([np.ones(len(L)), L.alpha_cf, t, L.alpha_cf * t, L.education, L.age, L.female])
    m, cook = R.cooks_mixed(L.y, X, L.person, t if slope else None)
    return m, cook, L, a


def interactions(score):
    rows = []
    for n in [*READ, *SEEDS]:
        for slope in (True, False) if n in ("main", "first block only") else (True,):
            m, ck, L, a = model(n, score, slope)
            r = m["test"](np.eye(7)[3])
            rows.append([n, "slope" if slope else "intercept only", m["n"], m["groups"], r["b"], r["low"], r["high"], r["df"], r["p"], r["p_normal"], m["r2c"], m["singular"], max(ck["person"].values())])
    print(pd.DataFrame(rows, columns=["reading", "random", "rows", "people", "b per session", "low", "high", "df", "p", "p normal", "R2c", "singular", "max Cook"]).round(3).to_string(index=False))
    r = model("main", score, months=True)[0]["test"](np.eye(7)[3])
    print(f"main, time in months: b = {r['b']:.4f} ({r['low']:.4f} to {r['high']:.4f}), p = {r['p']:.3f}")
    m, ck, L, a = model("main", score)
    out = [L.person[i] for i, v in ck["person"].items() if v > .5]
    print("main, influential participants (Cook > 0.5):", {p: (round(a[p], 2), who.id[p]) for p in out})
    if out:
        m2, ck2, L2, a2 = model("main", score, omit=out)
        r = m2["test"](np.eye(7)[3])
        print(f"  without them: b = {r['b']:.3f} ({r['low']:.3f} to {r['high']:.3f}), p = {r['p']:.3f}, {m2['groups']} people, max Cook {max(ck2['person'].values()):.2f}")
    return out
#%% claim:fig4-alpha-by-time-composite
print("paper: b = 0.049 (0.002 to 0.096), p 0.039, conditional R2 0.777")
out = interactions("composite")
#%% claim:fig4-simple-slopes
def slopes(name, omit=(), rows_sd=False, slope=True):
    m, ck, L, a = model(name, "composite", slope, omit)
    v = L.alpha_cf if rows_sd else a
    s = [m["test"]([0, 0, 1, v.mean() + k * v.std(), 0, 0, 0]) for k in (-1, 0, 1)]
    q = multipletests([x["p"] for x in s], method="fdr_bh")[1]
    return f"mean {v.mean():.2f}, SD {v.std():.2f}; " + "; ".join(f"{k} b {x['b']:.3f}, corrected p {p:.4f}" for k, x, p in zip(("-1 SD", "mean", "+1 SD"), s, q))


print("paper: -1 SD 0.10, p 0.06; mean 0.12, p 0.02; +1 SD 0.20, p 0.01\n")
for n in [*READ, *SEEDS]:
    print(f"{n:18s}", slopes(n))
print("main, SD over the rows       ", slopes("main", rows_sd=True))
print("main, random intercept only  ", slopes("main", slope=False))
print("main, without influential    ", slopes("main", omit=out))
#%% claim:fluency-no-interaction
print("paper: b = 0.045 (-0.077 to 0.168), p 0.463, conditional R2 0.654")
_ = interactions("fluency")
#%% runtime
print(f"{time.time() - started:.0f} s")
E
cat > $TMPDIR/w/nb/dev.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/nwakamma-2024")
import matplotlib; matplotlib.use("Agg")
import restmtbi as R
W=os.environ["TMPDIR"]+"/w/"
if __name__=="__main__":
    D=pickle.load(open(W+"D.pkl","rb")); R.process_all=lambda *a,**k:D
    import matplotlib.pyplot as plt; plt.show=lambda:plt.savefig(W+"fig.png",dpi=80)
    src=open(W+"nb/code.py").read()
    for b in src.split("#%% ")[1:]:
        h,c=b.split("\n",1); print("\n=====",h); exec(c,globals())
E
$TMPDIR/w/v/bin/python $TMPDIR/w/nb/dev.py > $TMPDIR/w/dev.txt 2>&1; date -u; wc $TMPDIR/w/dev.txt; head -c 26000 $TMPDIR/w/dev.txt
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
Thu Dec 31 12:02:16 UTC 2026
 132 1160 9113 /tmp/claude-1001/w/dev.txt

===== setup
files in 1.1.0: 1670 ; names whose content differs from 1.0.0: ['CHANGES', 'dataset_description.json']

===== sanity
participants.tsv, Group 0 mTBI, 1 control, 2 chronic TBI: {0: 44, 1: 27, 2: 25}
rows of code/BigAgg_4BIDS.xlsx: 93 ; without age or scores: [3008, 3022]

The sheet's own list of excluded participants (URSI):
   22988 = [3053]  Control with history of multiple TBIs. Assessment was discontinued part way through and participant was disenrolled. Completed all of COINS except handedness. Completed EEG. Did not complete MRI or neuropsych.
   29316 = [3022]  Participant came to assessment in neckbrace, which prevented MRI and completion of EEG. Participant was disenrolled. Completed all of COINS and neuropsych and part of EEG, but data was not scored or entered in COINS. 
   48884 = [3008]  Participant was sent home 1 hour into assessment due to leg pain. New tattoo upon return prevented MRI. Participant was disenrolled. Only has partial EEG data.
   69117 = [3004]  No LOC
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/cohort.drop(best\[0\])/cohort.drop(list(best[0]))/' $TMPDIR/w/nb/code.py; sed -i 's/#2a78d6/#257de0/' $TMPDIR/w/nb/code.py; $TMPDIR/w/v/bin/python $TMPDIR/w/nb/dev.py > $TMPDIR/w/dev.txt 2>&1; date -u; sed -n '/claim:table1-education/,$p' $TMPDIR/w/dev.txt | head -c 29000
```

**Agent calls Bash**

```bash
sed -n '/claim:table1-education/,$p' $TMPDIR/w/dev.txt | tail -c +29000 | head -c 29500
```

**Agent calls Bash**

```bash
sed -n '/claim:table1-education/,$p' $TMPDIR/w/dev.txt | tail -c +58500
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig.png"
}
```

```
Thu Dec 31 12:04:43 UTC 2026
===== claim:table1-education-differs
sheet, disenrolled left out (main)
  n [58, 32]; age 29.60 (10.82) and 29.59 (10.60), p = 0.997, CI -4.686 to 4.706
  female [22, 16], corrected chi-squared p = 0.375; days 10.21 (3.39), range 1 to 16
  education 13.48 (2.18) and 14.78 (2.70), Welch p = 0.023, CI -2.413 to -0.184; pooled p = 0.015
without the two the paper appears to leave out
  n [56, 32]; age 29.25 (10.82) and 29.59 (10.60), p = 0.885, CI -5.070 to 4.383
  female [22, 16], corrected chi-squared p = 0.452; days 10.41 (3.26), range 1 to 16
  education 13.48 (2.17) and 14.78 (2.70), Welch p = 0.024, CI -2.417 to -0.181; pooled p = 0.015
participants with EEG in the snapshot
  n [44, 26]; age 27.91 (9.81) and 29.96 (11.32), p = 0.446, CI -7.420 to 3.315
  female [15, 13], corrected chi-squared p = 0.289; days 10.23 (3.53), range 1 to 16
  education 13.23 (2.00) and 14.73 (2.92), Welch p = 0.025, CI -2.812 to -0.195; pooled p = 0.013

===== claim:supptable1-preprocessing-quality
paper: file length 120.12 (5.19) and 116.81 (15.01); good channels 60.92 and 59.81; percent 95.20 and 93.45

main               seconds  mTBI  119.65 (2.56)  control  117.35 (11.85)  p = 0.338, CI -2.538 to 7.142
main               good     mTBI   61.20 (1.76)  control   59.15 (7.28)  p = 0.169, CI -0.931 to 5.032
[... 340 more lines not kept]
```

```
lock only      41     26     20.519    20.771    -0.006 -0.215 0.197 0.953     0.227
      0.5 Hz grid      43     26     20.261    20.121    -0.004 -0.203 0.186 0.964     0.229
mean of log power      44     25     20.226    19.814    -0.072 -0.307 0.140 0.521     0.238
  fit per channel      44     26     20.594    20.144    -0.120 -0.401 0.122 0.362     0.236
           seed 1      42     25     19.997    20.265     0.046 -0.167 0.260 0.665     0.239
           seed 2      42     25     19.999    20.253     0.044 -0.167 0.256 0.676     0.238
           seed 3      42     25     20.317    20.220     0.006 -0.202 0.202 0.953     0.256
           seed 4      42     25     20.217    20.266     0.021 -0.195 0.232 0.842     0.251
           seed 5      42     25     20.122    20.271     0.035 -0.184 0.252 0.746     0.246

FP, beta_pw   paper: 0.472, p 0.204
          reading  mTBI n  ctl n  mTBI mean  ctl mean  log odds    low  high     p  max Cook
             main      42     25      0.533     0.537    -0.113 -2.825 2.598 0.934     0.230
  within segments      42     24      0.532     0.560     0.513 -2.312 3.382 0.721     0.234
 line noise first      42     25      0.533     0.537    -0.109 -2.827 2.609 0.937     0.230
63 scalp channels      42     25      0.534     0.538    -0.109 -2.826 2.609 0.937     0.230
     CPz restored      42     25      0.533     0.538    -0.081 -2.798 2.640 0.953     0.230
 first block only      41     23      0.543     0.569     0.992 -1.475 3.550 0.432     0.266
  last block only      41     26      0.531     0.543     0.300 -2.429 3.066 0.828     0.227
      0.5 Hz grid      43     26      0.518     0.548     0.869 -1.614 3.419 0.494     0.237
[... 357 more lines not kept]
```

```
dds 1.140 (0.131 to 2.253), p 0.033
  all with the score (main)                        n 58, 32; means 0.608 (0.554), 0.968 (0.456); log odds 1.068 (0.084 to 2.147), p 0.040; max Cook 0.18
  without the two the paper appears to leave out   n 56, 32; means 0.614 (0.537), 0.968 (0.456); log odds 1.107 (0.110 to 2.205), p 0.036; max Cook 0.18
  without 3020 and 3023 (identical scores)         n 57, 31; means 0.588 (0.539), 0.944 (0.442); log odds 1.212 (0.169 to 2.368), p 0.029; max Cook 0.18
  with EEG in the snapshot                         n 44, 26; means 0.641 (0.535), 0.982 (0.492); log odds 0.896 (-0.214 to 2.103), p 0.125; max Cook 0.25

===== claim:fig3-fluency-lower
paper: means 0.440 (0.620), 0.893 (0.578); log odds 1.060 (0.233 to 1.964), p 0.015
  all with the score (main)                        n 58, 32; means 0.455 (0.649), 0.867 (0.588); log odds 0.851 (0.071 to 1.684), p 0.037; max Cook 0.19
  without the two the paper appears to leave out   n 56, 32; means 0.441 (0.621), 0.867 (0.588); log odds 0.964 (0.158 to 1.837), p 0.023; max Cook 0.19
  without 3020 and 3023 (identical scores)         n 57, 31; means 0.435 (0.638), 0.845 (0.584); log odds 0.908 (0.105 to 1.771), p 0.031; max Cook 0.18
  with EEG in the snapshot                         n 44, 26; means 0.441 (0.623), 0.878 (0.626); log odds 0.874 (-0.024 to 1.847), p 0.064; max Cook 0.26

===== claim:table3-control-memory-no-difference
paper: cognitive control 0.803, 1.016; log odds 0.452 (-0.410 to 1.349), p 0.308
  all with the score (main)                        n 58, 32; means 0.781 (0.674), 1.030 (0.452); log odds 0.523 (-0.329 to 1.412), p 0.234; max Cook 0.17
  without the two the paper appears to leave out   n 56, 32; means 0.804 (0.661), 1.030 (0.452); log odds 0.494 (-0.362 to 1.385), p 0.263; max Cook 0.17
  without 3020 and 3023 (identical scores)         n 57, 31; means 0.767 (0.671), 1.011 (0.447); log odds 0.573 (-0.297 to 1.485), p 0.203; max Cook 0.16
  with EEG in the snapshot    
[... 79 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/w/nb/build.py <<'E'
import nbformat as nbf, os, re, yaml
W=os.environ["TMPDIR"]+"/w/nb/"
src=open(W+"code.py").read()
blocks=[b.split("\n",1) for b in src.split("#%% ")[1:]]
claims={c["id"]:c for c in yaml.safe_load(open("claims/nwakamma-2024.yaml"))["claims"]}
extra={}
extra["finding-rest-position"]='''from concurrent.futures import ThreadPoolExecutor


def rest_position(s):
    e = R.read_tsv(files, R.eeg_name(s, "events.tsv"))
    t = e.onset[e.value.isin(["S200", "S201", "S202", "S  9", "S 10"])]      # sub-040 and sub-060 have S9 and S10 for tones
    rest = sorted(R.rest_blocks(e) + R.rest_blocks(e, ("S  1", "S  2")))
    second = min(b[0] for b in rest if b[0] > t.min())
    return {"tones before second rest": int((t < second).sum()), "tones after": int((t > second).sum()), "last tone (s)": float(t.max()),
            "second rest starts (s)": second, "second rest ends (s)": max(b[1] for b in rest)}


with ThreadPoolExecutor(8) as ex:
    pos = pd.DataFrame(list(ex.map(rest_position, subs)), index=subs)
print(pos.agg(["min", "median", "max"]).round(1).to_string())
short = {s: [round(float(b - a), 1) for a, b in data[s]["blocks"]] for s in subs if abs(data[s]["seconds"] - 120) > 1}
print("eyes closed blocks (s) of the files without two of 60 s:", short)
'''
extra["finding-noisy-recording"]='''b = data["sub-024"]["runs"]["main"]["bad"]
print("sub-024:", len(b), "of 64 channels found bad:", " ".join(b))
print("typical channel SD, sub-024:", round(data["sub-024"]["raw_sd"]), "uV; median of all participants:", round(np.median([d["raw_sd"] for d in data.values()])), "uV")
'''
extra["finding-sidecars"]='''import json
print(R.read(files, R.eeg_name("sub-001", "channels.tsv")).decode()[:40].replace("\\n", " | "))
j = json.loads(R.read(files, R.eeg_name("sub-001", "eeg.json")))
print({k: j[k] for k in ("EEGChannelCount", "MiscChannelCount", "EOGChannelCount", "ECGChannelCount", "EEGGround", "EEGReference", "ManufacturersModelName")})
print("participants.json, sex:", json.loads(R.read(files, "participants.json"))["sex"])
for s in ("sub-001", "sub-040", "sub-060"):
    print(s, R.read_tsv(files, R.eeg_name(s, "events.tsv")).value.value_counts().loc[lambda v: v > 30].to_dict())
'''
extra["check-models"]='''import statsmodels.api as sm
import statsmodels.formula.api as smf
d = usable("main", "FP").dropna(subset=["alpha_cf"])
g = smf.glm("control ~ alpha_cf + education + age + female", d, family=sm.families.Binomial()).fit()
r = R.logistic(d, "alpha_cf")
print("logistic, statsmodels and here: log odds", round(g.params["alpha_cf"], 4), round(r["logodds"], 4), "; p", round(g.pvalues["alpha_cf"], 4), round(r["p"], 4),
      "; max Cook", round(g.get_influence().cooks_distance[0].max(), 4), round(r["max_cook"], 4))
m, ck, L, a = model("main", "composite", slope=False)
s = smf.mixedlm("y ~ alpha_cf * t + education + age + female", L, groups=L.person).fit(reml=True)
t = m["test"](np.eye(7)[3])
print("mixed model, random intercept: b", round(s.params["alpha_cf:t"], 4), round(t["b"], 4), "; SE", round(s.bse["alpha_cf:t"], 4), round(t["se"], 4))
'''
extra["file-ids"]='''used = ["participants.tsv", "code/BigAgg_4BIDS.xlsx"] + [R.eeg_name(s, x) for s in ["sub-027"] + subs for x in ("events.tsv", "electrodes.tsv", "eeg.fdt")]
print("id of each file read, snapshot", R.TAG)
for f in used:
    print(files[f]["id"], f.split("/")[-1])
'''
concl=yaml.safe_load(open(W+"concl.yaml"))
md={k:v for k,v in concl["md"].items()}
nb=nbf.v4.new_notebook(); nb.metadata["kernelspec"]={"display_name":"Python 3","language":"python","name":"python3"}
C=nb.cells
M=lambda s:C.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s,tag=None):
    c=nbf.v4.new_code_cell(s.strip()); 
    if tag: c.metadata["tags"]=[tag]
    C.append(c)
M(md["header"])
seen=0
for tag,body in blocks:
    if tag=="sanity":
        seen+=1; M(md[f"sanity{seen}"]); code(body,"sanity"); M(md[f"sanity{seen}_after"])
        if seen==2:
            for t in ("finding-rest-position","finding-noisy-recording","finding-sidecars"): M(md[t]); code(extra[t],t)
    elif tag.startswith("claim:"):
        i=tag[6:]; c=claims[i]
        q=c.get("quote"); M(f"### {i}\n\n> {q or c['statement']}\n\n{'' if q else 'The paper states this only in numbers. '}Source: {c['source']}."+("\n\n"+md[i] if i in md else "")); code(body,tag)
        M("**Result: "+concl["claims"][i].strip())
    elif tag.startswith("finding-"):
        M(md[tag]); code(body,tag)
    elif tag=="runtime":
        M("## Summary"); code(extra["file-ids"]); code(body); M(md["summary"])
    else:
        if tag in md: M(md[tag])
        code(body)
        if tag=="longitudinal": code(extra["check-models"])
for i,c in enumerate(C): c["id"]=f"c{i:03d}"
nbf.write(nb,"entries/nwakamma-2024/reproduce_nwakamma_2024.ipynb"); print(len(C))
E
sed -i '/^tones = {}$/,/^print("end of second rest/d' $TMPDIR/w/nb/code.py; sed -i '/^ {.sub-001.*tones/d' $TMPDIR/w/nb/code.py; grep -n "tones" $TMPDIR/w/nb/code.py; sed -n '/fewest good/,/#%% readings/p' $TMPDIR/w/nb/code.py
cat > $TMPDIR/w/nb/concl.yaml <<'E'
claims:
  table1-cohort-matched: |
    reproduced.** The sheet holds 58 mTBI and 32 control participants (paper 56 and 32), aged 29.60 and 29.59 years (Welch p = 0.997), with 22 and 16 women (p = 0.375), first seen 10.21 days after injury. Every value is within tolerance. Among the 44 and 26 participants whose EEG is in the snapshot neither age (p = 0.446) nor sex (p = 0.289) differs either, but the count of 44 is outside the tolerance.
  table1-education-differs: |
    reproduced.** 13.48 against 14.78 years, Welch p = 0.023 (pooled p = 0.015), both means within tolerance. It also holds without the two participants the paper appears to leave out (p = 0.024) and among those with EEG (p = 0.025).
  supptable1-preprocessing-quality: |
    reproduced.** With the eyes closed data of both rest periods, file length is 119.65 against 117.35 s (p = 0.338), good channels 61.20 against 59.15 (p = 0.169) and their percentage 95.63 against 92.43 (p = 0.169). No reading gives p below 0.05. Only the reading that joins both periods gives about 120 s, as the paper prints; one period alone gives about 60 s. This supports the main reading of A1.
  suppfig1-model-fit: |
    reproduced, on an assumption.** Mean R2 is 0.992 and 0.991 for the whole brain and 0.992 and 0.990 for the FP-ROI, and the lowest fit is 0.958. With the spectra averaged over single segments, one whole-brain fit is below 0.95 (0.925), as with one rest period alone, and two are with one fit per channel; those readings would make the claim partially reproduced. Welch over the joined segments is adopted, because the paper's 50% overlap has no effect inside a 2 s segment.
  aperiodic-whole-brain-no-difference: |
    reproduced.** Offset p = 0.334 and exponent p = 0.304, and neither is below 0.05 under any reading (smallest 0.118). The log odds are 0.90 and 1.46, of the opposite sign to the paper's -0.83 and -0.93, with intervals that include both.
  aperiodic-fp-no-difference: |
    reproduced.** Offset p = 0.477 and exponent p = 0.591, and neither is below 0.05 under any reading (smallest 0.239). The log odds are positive (0.59 and 0.83) where the paper's are negative, with intervals that include both.
  peak-counts: |
    not reproduced, on an assumption.** On the 1 Hz grid the paper states, FOOOF finds 2.86 and 2.65 peaks in the whole brain and 3.23 and 3.04 in the FP-ROI, fewer than the paper's 3.94, 3.03, 4.26 and 4.37; one of four is within tolerance. On the 0.5 Hz grid two of four are (3.61, 3.73, 4.27, 3.88), which would be partially reproduced. No reading gives the paper's lower count in controls than in mTBI together with its size.
  group-peaks-alpha-beta1: |
    reproduced.** The mean alpha and beta centre frequencies are 9.97 and 20.72 Hz in mTBI and 10.39 and 20.13 Hz in controls, inside 8 to 12 and 13 to 21 Hz in both groups, under every reading of the spectra. A fit to each group's mean spectrum (reading b) does not give these two peaks in the mTBI group, where its two highest peaks are at 6.84 and 10.00 Hz.
  table2-whole-brain-periodic-no-difference: |
    not reproduced, on an assumption.** Five of the six measures do not differ, but the beta bandwidth does (Gaussian SD 3.26 against 4.18 Hz, log odds 0.444, p = 0.022, in 40 and 22 participants with a beta peak). The paper's direction is the same (3.05 against 3.66). With single segments the beta bandwidth is not significant (p = 0.088) but the alpha frequency is (p = 0.048). None of the six is significant with either rest period alone, on the 0.5 Hz grid or with the mean of log power. No correction is made for six tests, as in the paper.
  fig2-fp-alpha-frequency-slower: |
    reproduced, on an assumption.** The FP alpha centre frequency is 9.84 Hz in mTBI and 10.48 Hz in controls (paper 9.76 and 10.48), log odds 0.70 per Hz (0.16 to 1.37), p = 0.023, in 44 and 25 participants. It holds under eight of the nine other readings (p from 0.015 to 0.043) and all five seeds. It does not with the second rest period alone (log odds 0.26, p = 0.223). The assumption is that both periods are used, which the paper's file length supports.
  table2-fp-other-periodic-no-difference: |
    reproduced.** None of the five measures is significant in the main reading (smallest p = 0.518) or in any other (smallest 0.220).
  suppfig3-frontal-electrodes-drive: |
    not reproduced, on an assumption.** In the main reading the group difference is significant in the parietal ROI (9.97 against 10.49 Hz, p = 0.044) and not in the frontal one (9.73 against 10.11 Hz, p = 0.161), the reverse of the claim. The pattern is not stable. With single segments it is the paper's (frontal p = 0.017, parietal p = 0.160), and so it is with the first rest period alone (0.032 and 0.075); with 63 channels or CPz restored neither is significant and the frontal difference is the larger. mTBI participants are slower in both ROIs under every reading.
  alpha-slowing-outside-canonical-band: |
    reproduced.** Three mTBI participants are below 8 Hz in the FP-ROI (7.77, 5.16 and 7.98 Hz) and four in the frontal ROI, against no control and one. In the whole brain there is one.
  supp-theta-power-increased: |
    reproduced.** Relative theta power is higher in mTBI in the whole brain (0.161 against 0.122, p = 0.023) and the FP-ROI (0.167 against 0.125, p = 0.023), and p is below 0.05 in both regions under every reading. The means from summed power are within tolerance for mTBI and up to 0.013 low for controls; those from trapezoidal integrals are lower.
  supp-fp-beta1-power-decreased: |
    partially reproduced.** Relative beta1 power is lower in mTBI (0.104 against 0.123) and the log odds (4.34) are positive and within tolerance of the paper's 9.18, but p = 0.480, and no reading gives p below 0.264. The means are lower than the paper's 0.124 and 0.149.
  supp-other-relative-power-no-difference: |
    reproduced.** None of the nine tests is significant (smallest p = 0.295 with summed power, 0.317 with integrals), nor under any other reading (smallest 0.078).
  supp-canonical-alpha-peak-slower: |
    not reproduced, on an assumption.** The canonical alpha peak is slower in mTBI, by nearly as much as in the paper (whole brain 9.864 against 10.231 Hz, FP 9.909 against 10.231 Hz over 8 to 12 Hz), but not significantly (p = 0.081 and 0.143; over 9 to 12 Hz p = 0.218 and 0.274). On the 0.5 Hz grid over 8 to 12 Hz both are significant (p = 0.032 and 0.030). The 1 Hz grid is adopted, because the paper states a resolution of 1 Hz and its printed means are whole-number sums. The log odds (0.485 and 0.399) lie inside the paper's intervals, so fewer participants may explain the miss.
  whole-brain-alpha-difference-disappears: |
    not reproduced, on an assumption.** The first half fails, as the canonical difference is not significant (p = 0.081). The parameterized one is not either (p = 0.062). The parameterized difference (0.421 Hz) is no smaller than the canonical one (0.367 Hz), so nothing here shows an effect that disappears. On the 0.5 Hz grid over 8 to 12 Hz the pattern of p-values is the paper's (0.032 and 0.064), again with the larger difference after parameterization.
  fp-alpha-slowing-more-pronounced: |
    reproduced.** In the FP-ROI the slowing is 0.640 Hz for the parameterized frequency and 0.322 Hz (8 to 12 Hz) or 0.201 Hz (9 to 12 Hz) for the canonical one, and it is larger under every reading. In the whole brain it is 0.421 against 0.367 Hz, so here the excess is present there too, though smaller.
  fig3-composite-lower: |
    reproduced.** 0.608 in mTBI against 0.968 in controls, log odds 1.07 (0.08 to 2.15), p = 0.040, in 58 and 32 participants. It holds without the two participants with identical scores (p = 0.029). Among the 70 with EEG in the snapshot p = 0.125.
  fig3-fluency-lower: |
    reproduced.** 0.455 against 0.867, log odds 0.85 (0.07 to 1.68), p = 0.037. It holds without the two participants with identical scores (p = 0.031). Among the 70 with EEG in the snapshot p = 0.064.
  table3-control-memory-no-difference: |
    reproduced.** Cognitive control p = 0.234 (log odds 0.52) and working memory p = 0.292 (log odds 0.39), and neither is significant in any of the four samples.
  fig4-alpha-by-time-composite: |
    partially reproduced, on an assumption.** The interaction is positive, 0.023 per session (-0.036 to 0.082) or 0.0115 per month, within tolerance of 0.049 under both codings, but p = 0.436, in 44 participants and 100 sessions. Conditional R2 is 0.807 (paper 0.777). One participant dominates it (sub-009, alpha at 5.16 Hz, Cook's distance 1.14); without that participant it is 0.087 with p = 0.050. With the first rest period alone it is 0.078 with p = 0.038, which would be reproduced. The random slope fit is singular; with a random intercept only the interaction is 0.020 (p = 0.502).
  fig4-simple-slopes: |
    partially reproduced, on an assumption.** The composite score rises at the mean alpha frequency (0.131 per session, corrected p = 0.0012) and at 1 SD above it (0.158, p = 0.0037), as in the paper, but also at 1 SD below it (0.104, p = 0.034). The three slopes are close to the paper's 0.12, 0.20 and 0.10. With the first rest period alone, on the 0.5 Hz grid, with one fit per channel, or without sub-009, the slope at 1 SD below is not significant and the pattern is the paper's.
  fluency-no-interaction: |
    reproduced.** The interaction is -0.002 per session (-0.089 to 0.085), p = 0.957, and not significant under any reading (smallest p = 0.247). Conditional R2 is 0.711 (paper 0.654).
md:
  header: |
    # Reproducing Nwakamma et al. (2024) from OPENNEURO:ds003522

    **Paper.** Nwakamma MC, Stillman AM, Gabard-Durnam LJ, Cavanagh JF, Hillman CH, Morris TP (2024). Slowing of parameterized resting-state electroencephalography after mild traumatic brain injury. *Neurotrauma Reports* 5(1):448-461. [doi:10.1089/neur.2024.0004](https://doi.org/10.1089/neur.2024.0004). The claims file was written from the version of record (PubMed Central, PMC11044859) and its supplement.

    **Dataset.** [OPENNEURO:ds003522](https://openneuro.org/datasets/ds003522/versions/1.1.0), snapshot 1.1.0, DOI 10.18112/openneuro.ds003522.v1.1.0. The paper gives the accession number and no version. 1.1.0 is the most recent of the two snapshots; 1.0.0 differs only in `CHANGES` and `dataset_description.json` (first cell). The identifier of each file read is printed at the end.

    **What the dataset holds.** Auditory oddball recordings with rest, for 44 mTBI and 26 control participants at session 1, one of the controls filed twice, and 25 people with chronic TBI, whom the paper does not use. Demographics and the EXAMINER scores of all three sessions are in `code/BigAgg_4BIDS.xlsx`, for 58 mTBI and 32 control participants. EEG claims are tested on the 70 participants with a recording, and claims on demographics and cognition on the sheet.

    **Method.** HAPPE is a MATLAB pipeline. The steps the paper lists are written again in Python in `restmtbi.py` from HAPPE's code at commit 80a389a, the one the claims file read. FOOOF 1.0.0 is used itself. No data from outside the dataset are used.

    **Random numbers.** One step draws them: HAPPE's bad channel detection picks random subsets of channels after resetting MATLAB's generator to its default. That fixed stream is used for the main result, as numpy gives the same one. The whole analysis is repeated with the claim's seed (`zlib.crc32(b"nwakamma-2024/fig2-fp-alpha-frequency-slower")`) and that plus 1000, 2000, 3000 and 4000, called seed 1 to 5. One preprocessing run serves all EEG claims, so they share these seeds.

    All 25 claims are tested; none is blocked. Letters such as B2 are the parts of the claims file's header.

    | Claim | Tested on |
    |---|---|
    | table1-cohort-matched, table1-education-differs | the sheet, 58 and 32 |
    | supptable1-preprocessing-quality, suppfig1-model-fit | EEG, 44 and 26 |
    | aperiodic-whole-brain-no-difference, aperiodic-fp-no-difference | EEG |
    | peak-counts, group-peaks-alpha-beta1 | EEG |
    | table2-whole-brain-periodic-no-difference, fig2-fp-alpha-frequency-slower, table2-fp-other-periodic-no-difference | EEG |
    | suppfig3-frontal-electrodes-drive, alpha-slowing-outside-canonical-band | EEG |
    | supp-theta-power-increased, supp-fp-beta1-power-decreased, supp-other-relative-power-no-difference | EEG |
    | supp-canonical-alpha-peak-slower, whole-brain-alpha-difference-disappears, fp-alpha-slowing-more-pronounced | EEG |
    | fig3-composite-lower, fig3-fluency-lower, table3-control-memory-no-difference | the sheet |
    | fig4-alpha-by-time-composite, fig4-simple-slopes, fluency-no-interaction | EEG and the sheet, 44 mTBI |
  sanity1: |
    ## Data check

    `participants.tsv` against the sheet, and what the sheet holds.
  sanity1_after: |
    Sex, age and group agree between the two files for every participant. Three people were disenrolled during the first visit, according to the sheet; two have no data in it, and the third (3053) is a control with several earlier TBIs, whom the paper's criteria exclude ("Neither mTBI nor control participants had a history of TBIs"). They are left out here.
  finding-duplicate-recording: One control is filed as two participants.
  finding-duplicate-scores: One mTBI and one control participant have the same eight EXAMINER values at session 1, to six decimals, while their other tests differ.
  finding-eeg-missing: Session 1 EEG against the sheet and the paper.
  process: |
    ## Preprocessing

    Each participant's rest blocks are read by byte range, filtered, cleaned and turned into spectra (`restmtbi.process`), under each reading of parts A1 and A2 and each order of the first two steps. 64 channels are submitted to HAPPE's steps: the 63 scalp channels and VEOG, which has a position in `electrodes.tsv`; EKG has none. This fits the paper's "All channels ... were identified as the EEG channel subset" and the 64 behind its percentages. The whole brain is the mean of the 63 scalp channels.
  sanity2: Checks of the trigger codes, the length of the eyes closed data and the quality of the recordings.
  sanity2_after: |
    Posterior alpha power is higher during the triggers named eyes closed (S3, S4) than during those named eyes open in 69 of 70 participants, so the codes mean what `events.tsv` says and the triggers share the clock of the recording. The amplitudes fit microvolts. VEOG is found bad in every participant.
  finding-rest-position: The paper takes rest from "the first and last 2 min" of the task. The triggers show where the two rest periods are.
  finding-noisy-recording: One control has more than half of the channels found bad.
  finding-sidecars: What the sidecar files say about channels, codes and sex.
  readings: |
    ## Readings, and participants left out

    Each open detail is varied alone from the main reading: both rest periods, the Methods' order, 64 channels, Welch over the joined segments, the 1 Hz grid, and one fit to the mean linear power. A participant whose fit has R2 below 0.95 is left out of that region's models (Methods), and one without a peak in a range is left out of that range's.
  finding-cohort: |
    Which participants the paper used. It is not needed for a claim. The paper has 56 mTBI participants and the sheet 58, so every pair is left out in turn and the means compared with those of Tables 1 and 3.
  canonical: |
    ## Canonical bands

    Relative power as summed power or trapezoidal integrals (E1), and the alpha peak frequency over 8 to 12 Hz (iaf8) and 9 to 12 Hz (iaf9) (E2).
  scores: |
    ## Cognition

    The sheet's `Exec_Composite`, `Fluency_Fac`, `CogCtl_Fac` and `WM_Fac` at session 1.
  longitudinal: |
    ## Change over four months

    Linear mixed models in the mTBI group (part F), fitted by REML with a random intercept and slope of time and Satterthwaite degrees of freedom. Time is in sessions (0, 1, 2); in months (0, 2, 4) the coefficient halves and p is the same. The second cell checks the model code against statsmodels.
  summary: |
    | Claim | Outcome |
    |---|---|
    | table1-cohort-matched | reproduced |
    | table1-education-differs | reproduced |
    | supptable1-preprocessing-quality | reproduced |
    | suppfig1-model-fit | reproduced (assumption) |
    | aperiodic-whole-brain-no-difference | reproduced |
    | aperiodic-fp-no-difference | reproduced |
    | peak-counts | not reproduced (assumption) |
    | group-peaks-alpha-beta1 | reproduced |
    | table2-whole-brain-periodic-no-difference | not reproduced (assumption) |
    | fig2-fp-alpha-frequency-slower | reproduced (assumption) |
    | table2-fp-other-periodic-no-difference | reproduced |
    | suppfig3-frontal-electrodes-drive | not reproduced (assumption) |
    | alpha-slowing-outside-canonical-band | reproduced |
    | supp-theta-power-increased | reproduced |
    | supp-fp-beta1-power-decreased | partially reproduced |
    | supp-other-relative-power-no-difference | reproduced |
    | supp-canonical-alpha-peak-slower | not reproduced (assumption) |
    | whole-brain-alpha-difference-disappears | not reproduced (assumption) |
    | fp-alpha-slowing-more-pronounced | reproduced |
    | fig3-composite-lower | reproduced |
    | fig3-fluency-lower | reproduced |
    | table3-control-memory-no-difference | reproduced |
    | fig4-alpha-by-time-composite | partially reproduced (assumption) |
    | fig4-simple-slopes | partially reproduced (assumption) |
    | fluency-no-interaction | reproduced |

    A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

    **How this differs from the paper.** The EEG tests have 70 participants where the paper has 88, so they have less power. HAPPE's steps are rewritten in Python, and MATLAB's closed wavelet denoising is replaced by the published method it cites. The paper does not say how several steps were set; where that changes an outcome, the choice is an assumption and every reading is shown.

    **What was found about the dataset.** Session 1 EEG of 14 mTBI and 6 control participants of the sheet is not in the snapshot. sub-027 and sub-028 are one recording. Participants 3020 (mTBI) and 3023 (control) have identical EXAMINER scores at session 1. The second rest period lies between the two halves of the oddball task, not at its end. One recording has 38 of 64 channels found bad, and one has a single eyes closed block. The sidecars do not give channel types, units or the coding of sex, and two files use other codes for the tones.

    **What was found about the paper.** Its 56 mTBI participants are the sheet's 58 without 3116 and 3120. They include people its criteria exclude: two without loss of consciousness, one with an earlier TBI, and five seen outside 3 to 14 days.
E
$TMPDIR/w/v/bin/python - <<'E'
E
uv pip install -q --python $TMPDIR/w/v/bin/python nbformat pyyaml; $TMPDIR/w/v/bin/python $TMPDIR/w/nb/build.py
cat > entries/nwakamma-2024/requirements.in <<'E'
fooof==1.0.0
matplotlib
numpy
openpyxl
pandas
pywavelets
requests
scipy
statsmodels
E
cat > entries/nwakamma-2024/entry.yaml <<'E'
schema_version: 1
name: nwakamma-2024
type: reproduction
title: Resting EEG and executive function after mild traumatic brain injury (Nwakamma et al. 2024)
description: Tests the findings of Nwakamma et al. (2024) on OpenNeuro dataset ds003522, which holds
  EEG with rest for 44 people with a recent mild traumatic brain injury and 26 controls, and executive
  function scores for 58 and 32. It compares the aperiodic and periodic parts of the resting spectrum,
  relative band power and cognition between groups, and relates alpha frequency to recovery.
license: Apache-2.0
notebooks:
- path: reproduce_nwakamma_2024.ipynb
  title: Reproducing Nwakamma et al. (2024) from OPENNEURO:ds003522
  runtime_minutes: 18
helpers:
- restmtbi.py
related:
- id: openneuro:ds003522/1.1.0
  relation: uses_data
- id: doi:10.1089/neur.2024.0004
  relation: reproduces
E
python tools/entry.py lock entries/nwakamma-2024 2>&1 | tail -5; python tools/entry.py check entries/nwakamma-2024 2>&1 | tail -15; cat entries/nwakamma-2024/entry.yaml | grep python
# extra cells smoke-tested against the kept spectra
$TMPDIR/w/v/bin/python - <<'E'
import os,re
W=os.environ["TMPDIR"]+"/w/nb/"
b=open(W+"build.py").read(); i=b.index("extra={}"); j=b.index("concl=yaml"); ns={}; exec(b[i:j],ns)
s=open(W+"code.py").read(); keep=[]
for x in s.split("#%% ")[1:]:
    t=x.split("\n",1)[0]
    if t in("setup","sanity","process","longitudinal"): keep.append(x)
    if t=="readings": keep.append(x[:x.index("for n in READ:")])
open(W+"code_x.py","w").write("".join("#%% "+k for k in keep)+"".join(f"#%% {k}\n{v}\n" for k,v in ns["extra"].items()))
E
sed 's/code.py/code_x.py/' $TMPDIR/w/nb/dev.py > $TMPDIR/w/nb/dev_x.py; $TMPDIR/w/v/bin/python $TMPDIR/w/nb/dev_x.py 2>&1 | sed -n '/finding-rest/,$p' | head -45 | cut -c1-400
```

```
Thu Dec 31 12:06:18 UTC 2026
print("fewest good channels:", q.good_of_64.nsmallest(4).astype(int).to_dict(), "; VEOG found bad in", sum("VEOG" in d["runs"]["main"]["bad"] for d in data.values()))
print("participants whose bad channels change with the random subsets (5 seeds):",
      [sum(set(d["runs"][f"seed{k}"]["bad"]) != set(d["runs"]["main"]["bad"]) for d in data.values()) for k in range(1, 6)])
#%% readings
112
wrote nwakamma-2024/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
python: "3.13"
===== finding-rest-position
        tones before second rest  tones after  last tone (s)  second rest starts (s)  second rest ends (s)
min                         95.0        116.0          875.1                   455.4                 584.8
median                     124.0        134.5         1012.0                   573.1                 720.3
max                        144.0        155.0         1657.8                  1274.6                1402.1
eyes closed blocks (s) of the files without two of 60 s: {'sub-016': [50.0, 60.0], 'sub-035': [43.0, 60.0], 'sub-063': [60.0]}

===== finding-noisy-recording
sub-024: 38 of 64 channels found bad: Fp1 Fz F3 FC1 C3 T7 CP1 Pz P3 P7 O1 Oz O2 P4 CP6 Cz C4 FC6 FC2 F4 AFz F5 FT7 FC3 FCz C1 TP7 CP3 P1 PO7 PO3 PO8 P6 TP8 C2 FC4 F2 VEOG
typical channel SD, sub-024: 301 uV; median of all participants: 23 uV

[... 35 more lines not kept]
```

**Agent**

Everything passes the entry check. I'll tighten two sentences, write the README, then start the one full clean run. The attempt record gets written alongside it.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/nb/concl.yaml"; s=open(p).read()
s=s.replace(" No reading gives the paper's lower count in controls than in mTBI together with its size.","")
s=s.replace("those readings would make the claim partially reproduced.","those readings would lower the outcome.")
open(p,"w").write(s)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/nb/build.py
cat > $TMPDIR/w/nb/readme.py <<'E'
import os,re
s=open(os.environ["TMPDIR"]+"/w/nb/concl.yaml").read()
i=s.index("    | Claim | Outcome |"); t=s[i:s.index("    A failure to reproduce")]
t="\n".join(l[4:] for l in t.rstrip().split("\n"))
open("entries/nwakamma-2024/README.md","w").write(f"""# Nwakamma et al. (2024) from OPENNEURO:ds003522

Tests the findings of [Nwakamma et al. (2024)](https://doi.org/10.1089/neur.2024.0004) on
[OPENNEURO:ds003522](https://openneuro.org/datasets/ds003522/versions/1.1.0), snapshot 1.1.0: resting EEG
with eyes closed in 44 people with a recent mild traumatic brain injury (mTBI) and 26 controls, and
executive function scores of 58 and 32. The paper has 56 and 32 for both.

{t}

"Assumption" marks an outcome that rests on a choice the paper leaves open; the notebook shows the
result under every reading.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The main finding, a slower alpha centre frequency over frontoparietal channels in mTBI, is found with
nearly the paper's values (9.84 against 10.48 Hz, p = 0.023).

Checks made: sex, age and group agree between `participants.tsv` and the sheet; posterior alpha power is
higher during the eyes closed triggers in 69 of 70 participants; the number and length of the rest
periods; amplitudes; repeated recordings and repeated scores; the model code against statsmodels.

- `reproduce_nwakamma_2024.ipynb`: the analysis. Most of its time is the preprocessing, on four processes.
- `restmtbi.py`: reading the snapshot, HAPPE's preprocessing steps written again in Python, spectra,
  FOOOF measures, and the logistic and mixed models. Other notebooks on this dataset can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/nwakamma-2024-01.yaml`](../../attempts/nwakamma-2024-01.yaml).
""")
E
python3 $TMPDIR/w/nb/readme.py; python tools/entry.py check entries/nwakamma-2024 | tail -3
date -u; time python tools/entry.py all entries/nwakamma-2024 2>&1 | tail -15; date -u; ls executed/nwakamma-2024
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/nb/att.py <<'E'
import yaml
NB="reproduce_nwakamma_2024.ipynb"
A1="Assumed that the eyes closed data are both rest periods joined (header A1, reading i). The Methods say only that rest was \"extracted from the first and last 2 min\"; the file length of about 120 s in Supplementary Table 1 fits this reading, and one period gives about 60 s."
B2="Assumed that Welch runs over the kept segments joined end to end (header B2). The Methods give \"a 2-sec Hamming window and 50% window overlap\", and an overlap has no effect inside a 2 s segment."
B1="Assumed that power is taken at whole frequencies (header B1). The Methods say \"at a resolution of 1 Hz\"."
N70="44 mTBI and 26 control participants, where the paper has 56 and 32; the other recordings are not in the snapshot."
PIPE="HAPPE's steps (MATLAB) are rewritten in Python from its code at commit 80a389a. MATLAB's closed wdenoise is replaced by the empirical Bayes thresholding its documentation cites, with a Cauchy prior and symmetric extension."
CH="The 64 channels submitted are the 63 scalp channels and VEOG, as the recordings hold 63 scalp channels, VEOG and EKG and only EKG has no position. Methods, \"All channels in both cohorts were identified as the 'EEG channel subset'\". 63 channels, and 63 with CPz restored, are shown as variants."
SEED="The random subsets in HAPPE's bad channel detection use the stream its code fixes (MATLAB's default generator), and not a seed from the claim. Five seeds made from the seed of fig2-fp-alpha-frequency-slower are run beside it for all EEG claims."
E=[N70,PIPE,CH,SEED]
SHEET="58 mTBI and 32 control participants from code/BigAgg_4BIDS.xlsx, where the paper has 56 and 32. Three people the sheet lists as disenrolled at the first visit are left out; the one of them with demographics (3053) had several earlier TBIs, which the paper's criteria exclude (Methods, Participants)."
S5=" Under the five seeds "
o=[]
def add(claim,outcome,notes,dev,measured=None,assumed=False):
    d={"claim":claim,"outcome":outcome,"notebook":NB,"output":"claim:"+claim}
    if assumed: d["assumed"]=True
    if measured: d["measured"]=measured
    d["notes"]=notes; d["deviations"]=dev; o.append(d)
add("table1-cohort-matched","reproduced","On the sheet, age 29.60 against 29.59 years (Welch p = 0.997) and 22 against 16 women (corrected chi-squared p = 0.375); every count and mean is within tolerance. Days since injury run from 1 to 16, where the paper says 3 to 14. Among participants with EEG in the snapshot, 44 and 26, p = 0.446 and 0.289, but 44 is outside the tolerance of 56, which would be partially reproduced.",[SHEET],[58,32,29.60,29.59,22,16,10.21])
add("table1-education-differs","reproduced","Welch p = 0.023, CI -2.413 to -0.184; pooled p = 0.015. Without participants 3116 and 3120, p = 0.024; among those with EEG, 13.23 against 14.73 years, p = 0.025.",[SHEET],[13.48,14.78])
add("supptable1-preprocessing-quality","reproduced","Welch p = 0.338 for file length and 0.169 for good channels and their percentage. No reading gives p below 0.05. One rest period alone gives a file length of about 60 s, so the paper's 120 s supports joining both. The control percentage is lowered by sub-024, with 26 good channels of 64.",E,[119.65,117.35,61.20,59.15,95.63,92.43])
add("suppfig1-model-fit","reproduced","No participant is below 0.95 (lowest 0.958, whole brain). With spectra averaged over single segments one whole-brain fit is (0.925), which would be partially reproduced; one is with either rest period alone, and two with one fit per channel."+S5+"the means are the same to 0.0004 and none is below 0.95. Question for the authors: was Welch run over the joined segments or within each?",E+[B2,A1],[0.992,0.991,0.992,0.990],True)
add("aperiodic-whole-brain-no-difference","reproduced","Offset log odds 0.90 (-0.61 to 3.02), p = 0.334; exponent 1.46 (-1.23 to 4.42), p = 0.304. The paper's log odds are negative (-0.83 and -0.93). Not significant under any reading (smallest p = 0.118)."+S5+"p is 0.292 to 0.344 and 0.302 to 0.350.",E)
add("aperiodic-fp-no-difference","reproduced","Offset log odds 0.59 (-0.88 to 2.51), p = 0.477; exponent 0.83 (-2.17 to 3.97), p = 0.591. The paper's log odds are negative. Not significant under any reading (smallest p = 0.239)."+S5+"p is 0.440 to 0.489 and 0.566 to 0.643.",E)
add("peak-counts","not_reproduced","One of four means is within tolerance (whole-brain controls). On the 0.5 Hz grid the counts are 3.61, 3.73, 4.27 and 3.88, with two within tolerance, which would be partially reproduced. Every other reading has one."+S5+"the counts are 2.84 to 2.89, 2.69 to 2.73, 3.18 to 3.25 and 3.04 to 3.12. Question for the authors: how was the 1 Hz resolution reached from a 2 s window?",E+[B1],[2.86,2.65,3.23,3.04],True)
add("group-peaks-alpha-beta1","reproduced","Reading (a), mean centre frequencies 9.97 and 20.72 Hz in mTBI and 10.39 and 20.13 Hz in controls, under every reading of the spectra within 9.8 to 10.7 and 19.9 to 20.8 Hz. Reading (b), a fit to the mean spectrum, gives 6.84 and 10.00 Hz as the two highest peaks in mTBI and a single peak (10.27 Hz) in controls, so it does not show the claim.",E+["The paper does not say how the group-level peaks were found; both readings of the criterion are shown and the claim holds under one."])
add("table2-whole-brain-periodic-no-difference","not_reproduced","Beta bandwidth differs (Gaussian SD 3.26 against 4.18 Hz, log odds 0.444, CI 0.081 to 0.851, p = 0.022; 40 mTBI and 22 control participants have a beta peak). The paper's means go the same way, and its interval implies p of about 0.12. The other five have p of 0.062 to 0.682. With single segments the alpha frequency is significant (p = 0.048) and the bandwidth is not (0.088); with 63 channels or CPz restored both are; with one fit per channel the alpha frequency is; none is with one rest period alone, on the 0.5 Hz grid or with the mean of log power."+S5+"the bandwidth p is 0.015 to 0.022. One of six uncorrected tests at p = 0.022 is weak evidence of a difference. Question for the authors: which Welch and frequency settings were used, and what are the right values of the beta rows of Table 2?",E+[A1,B1,"The mean of linear power over channels is the main reading (header B3); the mean of log power would give no difference."],None,True)
add("fig2-fp-alpha-frequency-slower","reproduced","Log odds CI 0.158 to 1.374, p = 0.023, in 44 mTBI and 25 control participants (one has no alpha peak). Eight of nine other readings agree (p = 0.015 to 0.043). With the second rest period alone it is 0.259, p = 0.223, which would be partially reproduced."+S5+"the log odds are 0.686 to 0.698 and p 0.023 to 0.024. No participant is influential (Cook's distance at most 0.30), and without the noisy recording sub-024 p = 0.023. Question for the authors: were both eyes closed periods used?",E+[A1],[9.837,10.476,0.699],True)
add("table2-fp-other-periodic-no-difference","reproduced","p = 0.549 (alpha power), 0.518 (alpha bandwidth), 0.665, 0.934 and 0.721 (beta frequency, power, bandwidth). Not significant under any reading (smallest p = 0.220) or seed (smallest 0.520).",E)
add("suppfig3-frontal-electrodes-drive","not_reproduced","Main reading, frontal 9.73 against 10.11 Hz, p = 0.161, and parietal 9.97 against 10.49 Hz, p = 0.044, the reverse of the claim. With single segments (0.017 and 0.160) or the first rest period alone (0.032 and 0.075) it would be reproduced; with 63 channels, CPz restored or the 0.5 Hz grid neither is significant. mTBI participants are slower in both ROIs under every reading, so the data do not settle which ROI drives the difference."+S5+"p is 0.162 to 0.169 and 0.042 to 0.045. Question for the authors: which electrodes and which test were used, and how was Welch run?",E+[B2,A1,"The supplement does not list the electrodes of the ROIs or name the test; the criterion's reading is used."],None,True)
add("alpha-slowing-outside-canonical-band","reproduced","Below 8 Hz are 3 mTBI and 0 control participants in the FP-ROI (7.77, 5.16 and 7.98 Hz), 4 and 1 in the frontal ROI, and 1 and 0 in the whole brain. Every reading has 4 mTBI participants in the frontal ROI.",E)
add("supp-theta-power-increased","reproduced","With summed power, log odds -12.6 (p = 0.023) in the whole brain and -11.6 (p = 0.023) in the FP-ROI. p is below 0.05 in both under every reading (largest 0.038) and seed. The control means are 0.013 and 0.010 below the paper's, the first just outside its tolerance. With trapezoidal integrals the means are 0.129, 0.099, 0.131 and 0.099.",E,[0.161,0.122,0.167,0.125])
add("supp-fp-beta1-power-decreased","partially_reproduced","Log odds CI -7.6 to 17.0, p = 0.480 with summed power; 4.36, p = 0.527 with integrals. Positive and within tolerance under every reading (1.3 to 8.0), with p of 0.264 to 0.823."+S5+"the log odds are 4.05 to 4.76.",E,[0.104,0.123,4.344])
add("supp-other-relative-power-no-difference","reproduced","Smallest p of nine is 0.295 (whole-brain gamma) with summed power and 0.317 with integrals. Smallest under any reading 0.078 (first rest period alone).",E)
add("supp-canonical-alpha-peak-slower","not_reproduced","Over 8 to 12 Hz, whole brain log odds 0.485, p = 0.081, and FP 0.399, p = 0.143; over 9 to 12 Hz p = 0.218 and 0.274. All four means and both log odds are close to the paper's and inside its intervals, so the smaller sample may explain the miss. On the 0.5 Hz grid over 8 to 12 Hz p = 0.032 and 0.030, which would be reproduced; with the first rest period alone the FP-ROI is significant (p = 0.025), which would be partially reproduced. The seeds change nothing. Question for the authors: how was the canonical alpha peak found, and on which frequency grid?",E+[B1,A1,"Alpha peak frequency is the frequency of highest power in the band; both bands of the criterion are run."],[9.864,10.231,9.909,10.231],True)
add("whole-brain-alpha-difference-disappears","not_reproduced","Canonical 0.367 Hz, p = 0.081 (8 to 12 Hz) or 0.247 Hz, p = 0.218 (9 to 12 Hz); parameterized 0.421 Hz, p = 0.062. The first half of the claim fails, and the difference is not smaller after parameterization. On the 0.5 Hz grid over 8 to 12 Hz p = 0.032 and 0.064, the paper's pattern, with 0.452 and 0.586 Hz."+S5+"the parameterized p is 0.059 to 0.063.",E+[B1],None,True)
add("fp-alpha-slowing-more-pronounced","reproduced","FP-ROI 0.640 Hz parameterized against 0.322 Hz (8 to 12 Hz) or 0.201 Hz (9 to 12 Hz) canonical, and log odds 0.699 against 0.399 or 0.351. The difference in Hz is larger under every reading; the log odds are too, except with the first rest period alone. In the whole brain 0.421 against 0.367 Hz, so the excess is not confined to the FP-ROI here.",E+["The paper does not say how the two slowings are compared; both readings of the criterion are shown."])
add("fig3-composite-lower","reproduced","Log odds CI 0.084 to 2.147, p = 0.040. Without 3116 and 3120, p = 0.036. Without 3020 and 3023, whose scores are identical, p = 0.029. Among participants with EEG in the snapshot 0.896, p = 0.125.",[SHEET],[0.608,0.968,1.068])
add("fig3-fluency-lower","reproduced","Log odds CI 0.071 to 1.684, p = 0.037. Without 3116 and 3120, p = 0.023. Without 3020 and 3023, p = 0.031. Among participants with EEG in the snapshot 0.874, p = 0.064.",[SHEET],[0.455,0.867,0.851])
add("table3-control-memory-no-difference","reproduced","Cognitive control 0.781 against 1.030, log odds 0.523, p = 0.234. Working memory 0.295 against 0.517, log odds 0.389, p = 0.292. Neither is significant in any of the four samples shown.",[SHEET])
COOK="The random slope fit is singular; a random intercept only is shown beside it (header F2). REML with Satterthwaite degrees of freedom is a standard choice (header F3)."
add("fig4-alpha-by-time-composite","partially_reproduced","0.023 per session (-0.036 to 0.082), p = 0.436, 44 participants and 100 sessions; 0.0115 per month, the same p. One participant is influential (sub-009, alpha 5.16 Hz, Cook's distance 1.14); without them 0.087 (0.000 to 0.173), p = 0.050. With a random intercept only 0.020, p = 0.502. With the first rest period alone 0.078, p = 0.038, which would be reproduced; the other readings have p of 0.068 to 0.505."+S5+"it is 0.023, p 0.434 to 0.437. Question for the authors: how was time coded, and were influential participants removed?",[N70.replace(" and 26 control","").replace("56 and 32","56")]+E[1:]+[A1,COOK,"Assumed that influential participants stay in the model (header D). The Methods say they were \"checked\"."],[0.023,0.807],True)
add("fig4-simple-slopes","partially_reproduced","Corrected p = 0.0012 at the mean, 0.0037 at +1 SD and 0.034 at -1 SD, where the paper's last is 0.06. The sizes are per session. The mean and SD (9.84 and 1.17 Hz) are over participants; over rows the result is the same (p = 0.037 at -1 SD). The slope at -1 SD is not significant with the first rest period alone (p = 0.51), on the 0.5 Hz grid (0.064), with one fit per channel (0.25) or without sub-009 (0.38), which would each be reproduced."+S5+"p at -1 SD is 0.034. Question for the authors: how do slopes of 0.10, 0.12 and 0.20 come from one linear interaction?",[N70.replace(" and 26 control","").replace("56 and 32","56")]+E[1:]+[A1,B1,COOK,"Assumed that influential participants stay in the model (header D). The Methods say they were \"checked\"."],[0.131,0.158,0.104],True)
add("fluency-no-interaction","reproduced","-0.002 per session (-0.089 to 0.085), p = 0.957; -0.001 per month. Conditional R2 0.711 (paper 0.654). Not significant under any reading (smallest p = 0.247) or seed. No participant is influential.",[N70.replace(" and 26 control","").replace("56 and 32","56")]+E[1:]+[COOK])
def F(kind,statement,about=None,sev=None,tag=None):
    d={"kind":kind}
    if about: d["about"]=about
    d["statement"]=statement
    if sev: d["severity"]=sev
    if tag: d.update(notebook=NB,output=tag)
    return d
f=[F("identifier_missing","sub-027 and sub-028 are one recording filed as two participants. Their session 1 EEG files have the same checksum, and both rows of participants.tsv have Original_ID 3013, sex, age and group alike. Their URSI differ by two swapped digits (M87138342 and M87138432); the sheet has 38432, that of sub-028, which also holds sessions 2 and 3. An analysis by participant_id counts this control twice.",None,"critical","finding-duplicate-recording"),
F("other","In code/BigAgg_4BIDS.xlsx, participants 3020 (mTBI, sub-032) and 3023 (control, sub-031) have the same eight EXAMINER values at session 1, to six decimals, while their other tests of that visit differ. The scores of one appear to have been entered for the other; the files do not show whose they are.","data","critical","finding-duplicate-scores"),
F("data_missing","Session 1 EEG is in the snapshot for 44 mTBI and 26 control participants, where the paper reports 56 and 32 from this dataset. The sheet lists 14 mTBI (3094 to 3120) and 6 control participants (3055 to 3065) with scores and no recording.",None,"major","finding-eeg-missing"),
F("other","The second rest period lies between the two halves of the oddball task in every file, with at least 116 tones after it, and not in the last 2 min as the paper says. Taking the last 2 min of a file would give task data. The triggers S1 to S4 locate rest correctly.","data","minor","finding-rest-position"),
F("data_missing","Three session 1 files have short eyes closed data. sub-063 has one block of 60 s and no other, sub-016 has 50 and 60 s, and sub-035 has 43 and 60 s, where the others have two of 60 s.",None,"minor","finding-rest-position"),
F("other","The session 1 recording of sub-024 (control) is of poor quality. 38 of 64 channels are found bad by HAPPE's rules, and its typical channel SD is 301 microvolts against a median of 23. Nothing in the BIDS files marks it.","data","minor","finding-noisy-recording"),
F("metadata_insufficient","channels.tsv gives n/a for the type and units of every channel, and the EEG sidecar counts 64 EEG and 65 other channels and no EOG or ECG, where a file holds 63 scalp channels, VEOG and EKG. participants.json does not say which sex is 1; the sheet's column FemaleEquals1 does. The tones have codes S8, S9 and S10 in the session 1 files of sub-040 and sub-060 and S200 to S202 in the others I listed, without a note.".replace(" I listed",""),None,"minor","finding-sidecars"),
F("selection_undocumented","The paper's 56 mTBI participants match the sheet's 58 without 3116 and 3120, whose removal gives the means of Tables 1 and 3 to within one unit of the last digit. The paper does not say why two were left out. The 56 include people outside its stated criteria, two without loss of consciousness (3004, 3056), one with an earlier TBI (3024), and five seen 1, 1, 15, 15 and 16 days after injury where it states 3 to 14. The sheet lists six of these eight as excluded.","paper"),
F("methods_unavailable","The paper does not say how eyes closed data were taken from the two rest periods. Were both used, joined? The main result does not hold with the second period alone."),
F("methods_unavailable","The paper does not say whether Welch's method ran over the joined segments or within each 2 s segment, or how a resolution of 1 Hz was reached from a 2 s window. Which was it? The number of peaks, the whole-brain bandwidth, the frontal and parietal pattern and the canonical alpha peak depend on it."),
F("methods_unavailable","The paper says influential outliers were checked with Cook's distance above 0.5 and not what was done with them. Were they removed? Here one participant decides the size of the time by alpha frequency interaction. How time was coded is not stated either."),
F("methods_unavailable","The supplement does not define the canonical alpha peak frequency, or name the electrodes and the test of the frontal and parietal ROIs. What were they?"),
F("paper_inconsistency","The simple slopes printed for the composite score (0.10, 0.12 and 0.20 at -1 SD, the mean and +1 SD) are not equally spaced, which one linear interaction requires. The abstract says slowing went with improvement, where the Results and the first paragraph of the Discussion say a higher frequency did."),
F("paper_inconsistency","In Table 2 the log odds of whole-brain beta power and bandwidth and of FP beta power lie outside their own intervals and equal rows of the supplement's relative power table, and the FP control mean of beta power (1.131) equals that of alpha power."),
]
rec={"schema_version":3,"id":"nwakamma-2024-01","datasets":[{"archive":"openneuro","id":"ds003522","version":"1.1.0","doi":"10.18112/openneuro.ds003522.v1.1.0","relation":"primary"}],
"paper":"doi:10.1089/neur.2024.0004","date":__import__("datetime").date(2026,12,31),"entry":"nwakamma-2024",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-20"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/52951864508"}},
"outcomes":o,"findings":f}
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
yaml.dump(rec,open("attempts/nwakamma-2024-01.yaml","w"),Dumper=D,sort_keys=False,width=100,allow_unicode=True)
from collections import Counter; print(Counter(x["outcome"] for x in o),len(o))
E
$TMPDIR/w/v/bin/python $TMPDIR/w/nb/att.py; python tools/entry.py check entries/nwakamma-2024 2>&1 | tail; grep -rn "—\|\brather\b" attempts/nwakamma-2024-01.yaml entries/nwakamma-2024/README.md | head
```

```
112
0 error(s)
Thu Dec 31 12:07:05 UTC 2026
Installed kernelspec registry-nwakamma-2024 in executed/nwakamma-2024/.venv/share/jupyter/kernels/registry-nwakamma-2024
0 error(s)
pass  reproduce_nwakamma_2024.ipynb  (2002 s)

real	33m41.095s
user	123m32.541s
sys	0m50.943s
Thu Dec 31 12:40:46 UTC 2026
reproduce_nwakamma_2024.ipynb
result.json
```

```
Counter({'reproduced': 17, 'not_reproduced': 5, 'partially_reproduced': 3}) 25
0 error(s)
```

**Agent calls Bash**

```bash
cd  sed -n 590,640p tools/entry.py; $TMPDIR/w/v/bin/python - <<'E'
import nbformat,os,re,difflib
n=nbformat.read("executed/nwakamma-2024/reproduce_nwakamma_2024.ipynb",4)
dev=open(os.environ["TMPDIR"]+"/w/dev.txt").read()
D={}
for b in dev.split("\n===== ")[1:]:
    h,c=b.split("\n",1); D.setdefault(h,[]).append(c.strip())
from collections import Counter
for c in n.cells:
    if c.cell_type!="code": continue
    t=(c.metadata.get("tags") or [""])[0]; o="".join(x.get("text","") for x in c.outputs if x.output_type=="stream")
    if any(x.output_type=="error" for x in c.outputs): print("ERR",t)
    if any(x.get("name")=="stderr" for x in c.outputs): print("STDERR",t,[x.text[:200] for x in c.outputs if x.get("name")=="stderr"])
    if t in D and t!="sanity":
        a=o.strip().splitlines(); b=D[t][0].splitlines()
        d=[l for l in difflib.unified_diff(b,a,lineterm="",n=0) if l[0] in "+-" and l[:3] not in("+++","---")]
        print(t,"SAME" if not d else "\n   "+"\n   ".join(x[:200] for x in d[:14]))
    elif t in ("sanity","finding-rest-position"): print(t,o[-1500:])
E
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
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/69 of 70/70 of 70/' $TMPDIR/w/nb/concl.yaml $TMPDIR/w/nb/readme.py
python3 - <<'E'
import os
W=os.environ["TMPDIR"]+"/w/nb/"
s=open(W+"code.py").read()
s=s.replace("#%% setup\nimport time\n","#%% setup\nimport os\nimport time\n",1).replace("import zlib\n\nimport matplotlib","import zlib\n\nfor v in (\"OMP_NUM_THREADS\", \"OPENBLAS_NUM_THREADS\", \"MKL_NUM_THREADS\"):\n    os.environ[v] = \"1\"        # before numpy loads: four processes share the cores\n\nimport matplotlib",1)
open(W+"code.py","w").write(s)
a=open(W+"att.py").read(); a=a.replace('F("identifier_missing","sub-027','F("metadata_error","sub-027'); open(W+"att.py","w").write(a)
p="entries/nwakamma-2024/entry.yaml"; e=open(p).read().replace("runtime_minutes: 18","runtime_minutes: 17"); open(p,"w").write(e)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/nb/build.py; python3 $TMPDIR/w/nb/readme.py; $TMPDIR/w/v/bin/python $TMPDIR/w/nb/att.py
grep -c "—\|\brather\b" entries/nwakamma-2024/*.ipynb entries/nwakamma-2024/*.py entries/nwakamma-2024/README.md attempts/nwakamma-2024-01.yaml
python tools/entry.py all entries/nwakamma-2024 2>&1 | tail -4; date -u
```

```
112
Counter({'reproduced': 17, 'not_reproduced': 5, 'partially_reproduced': 3}) 25
entries/nwakamma-2024/reproduce_nwakamma_2024.ipynb:0
entries/nwakamma-2024/restmtbi.py:0
entries/nwakamma-2024/README.md:0
attempts/nwakamma-2024-01.yaml:0
Installed kernelspec registry-nwakamma-2024 in executed/nwakamma-2024/.venv/share/jupyter/kernels/registry-nwakamma-2024
0 error(s)
pass  reproduce_nwakamma_2024.ipynb  (1043 s)
Thu Dec 31 12:59:06 UTC 2026
```

**Agent**

The thread fix halved the time to 17 minutes. Last step: compare the final outputs with the reported numbers, build the handover, and check the working tree.

**Agent calls Bash**

```bash
cd  $TMPDIR/w/v/bin/python - <<'E'
import nbformat,os
n=nbformat.read("executed/nwakamma-2024/reproduce_nwakamma_2024.ipynb",4)
D={}
for b in open(os.environ["TMPDIR"]+"/w/dev.txt").read().split("\n===== ")[1:]:
    h,c=b.split("\n",1); D.setdefault(h,c.strip())
bad=[];same=0
for c in n.cells:
    if c.cell_type!="code": continue
    t=(c.metadata.get("tags") or [""])[0]; o="".join(x.get("text","") for x in c.outputs if x.output_type=="stream").strip()
    if any(x.output_type=="error" for x in c.outputs): bad.append(("ERR",t))
    if t.startswith("claim:"):
        d=[(x,y) for x,y in zip(D[t].splitlines(),o.splitlines()) if x!=y]
        same+=not d
        if d: bad.append((t,len(d),d[0]))
print(same,"claim cells identical;",bad)
E
python tools/entry.py handover entries/nwakamma-2024 | tail -4; python tools/entry.py check entries/nwakamma-2024 | tail -2
ls executed/nwakamma-2024/handover; git status --short | grep -v '^?? \.' ; git diff --stat; du -sh executed/nwakamma-2024/*.ipynb; date -u
```

```
25 claim cells identical; []
wrote executed/nwakamma-2024/handover
0 error(s)
nwakamma-2024.yaml
reproduce_nwakamma_2024.ipynb
restmtbi.py
?? attempts/nwakamma-2024-01.yaml
?? entries/nwakamma-2024/
?? scripts
264K	executed/nwakamma-2024/reproduce_nwakamma_2024.ipynb
Thu Dec 31 13:00:08 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls -la scripts | head; stat -c '%F %s %y' scripts
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 11:10 scripts
character special file 0 2026-12-31 11:10:51.785383298 +0000
```

**Agent**

The attempt on nwakamma-2024 is finished: all 25 claims were tested and none is blocked. 17 are reproduced, 3 partially and 5 not. The main finding holds with nearly the paper's values: the frontoparietal (FP) alpha centre frequency is slower after mTBI.

The entry passes its checks with 0 errors, and the handover is in `executed/nwakamma-2024/handover/`. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

"A" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Key result (paper in brackets) |
|---|---|---|
| table1-cohort-matched | reproduced | 58 and 32 people (56 and 32); age p = 0.997, sex p = 0.375 |
| table1-education-differs | reproduced | 13.48 and 14.78 years, p = 0.023 |
| supptable1-preprocessing-quality | reproduced | p = 0.338, 0.169, 0.169 |
| suppfig1-model-fit | reproduced, A | mean R² 0.990 to 0.992, lowest 0.958 |
| aperiodic-whole-brain-no-difference | reproduced | p = 0.334, 0.304 |
| aperiodic-fp-no-difference | reproduced | p = 0.477, 0.591 |
| peak-counts | not reproduced, A | 2.86, 2.65, 3.23, 3.04 (3.94, 3.03, 4.26, 4.37) |
| group-peaks-alpha-beta1 | reproduced | about 10 and 20 Hz in both groups |
| table2-whole-brain-periodic-no-difference | not reproduced, A | beta bandwidth differs, p = 0.022; the other five do not |
| **fig2-fp-alpha-frequency-slower** | reproduced, A | 9.84 and 10.48 Hz, p = 0.023 (9.76 and 10.48, p = 0.020) |
| table2-fp-other-periodic-no-difference | reproduced | smallest p = 0.518 |
| suppfig3-frontal-electrodes-drive | not reproduced, A | parietal p = 0.044, frontal p = 0.161; unstable across readings |
| alpha-slowing-outside-canonical-band | reproduced | 3 mTBI participants below 8 Hz, no controls |
| supp-theta-power-increased | reproduced | p = 0.023 in both regions |
| supp-fp-beta1-power-decreased | partially reproduced | right direction, p = 0.480 |
| supp-other-relative-power-no-difference | reproduced | smallest p = 0.295 |
| supp-canonical-alpha-peak-slower | not reproduced, A | right direction, p = 0.081 and 0.143 |
| whole-brain-alpha-difference-disappears | not reproduced, A | canonical p = 0.081, parameterized p = 0.062 |
| fp-alpha-slowing-more-pronounced | reproduced | 0.64 against 0.32 Hz |
| fig3-composite-lower | reproduced | p = 0.040 |
| fig3-fluency-lower | reproduced | p = 0.037 |
| table3-control-memory-no-difference | reproduced | p = 0.234, 0.292 |
| fig4-alpha-by-time-composite | partially reproduced, A | b = 0.023, p = 0.436 (0.049, p = 0.039); one participant dominates |
| fig4-simple-slopes | partially reproduced, A | the slope at -1 SD is also significant, p = 0.034 |
| fluency-no-interaction | reproduced | p = 0.957 |

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Critical:** sub-027 and sub-028 are the same recording, filed as two participants.
- **Critical:** participants 3020 (mTBI) and 3023 (control) have identical executive function scores at session 1.
- **Major:** session 1 EEG exists for only 44 mTBI and 26 control participants, against 56 and 32 in the paper. The EEG tests therefore have less power.
- **Minor:**
  - The second rest period falls between the two task halves, not in the last 2 minutes.
  - Three files have short eyes-closed data.
  - One recording (sub-024) is very noisy.
  - The sidecar files are incomplete.

**Finding about the paper:** its 56 mTBI participants match the dataset's 58 without 3116 and 3120. They include eight people outside its stated criteria.

**Assumptions**
- Both eyes-closed periods are used, joined.
- Welch's method runs over the joined segments.
- Power is taken on a 1 Hz grid, as the mean of linear power over channels.
- Influential participants stay in the models.

**Questions for the paper's authors**
- Were both rest periods used, and how was Welch's method run?
- How was 1 Hz resolution reached from a 2 s window?
- What was done with influential outliers, and how was time coded?
- How was the canonical alpha peak defined, and which electrodes and test were used for the frontal and parietal regions?
- What are the correct beta values in Table 2, and why are the simple slopes unevenly spaced?

I asked a reader no questions.

## 3. Protocol points

1. **Seeds:** the protocol takes every seed from the claim, but HAPPE's code fixes its own random stream. I used HAPPE's stream for the main result and ran five claim-based seeds beside it. No outcome changed.
2. **One seed per claim:** a single preprocessing run serves all the EEG claims, so they share the seeds of the fig2 claim.
3. **Absence claims with several readings:** the protocol says to judge absence on the paper's test alone, while the claims file says to combine readings. I used the main reading and marked the outcome as an assumption where readings differ.
4. **"64 channels as recorded" (claims file):** the files hold 63 scalp channels, VEOG and EKG. I submitted the scalp channels plus VEOG, and show 63 channels and CPz restored as variants.
5. **Different samples per claim:** the protocol does not say what to do when scores cover more people than recordings. I used everyone with the needed data and also show the EEG subset.
6. **Closed software:** there is no rule for a MATLAB pipeline that can only be rewritten. I ported it, used a published method for the closed wavelet step, and recorded both as deviations.
7. **File ids:** the archive page wants each file's id in the notebook header. With over 200 files, I print them at the end.
8. **Finding kinds:** none fits duplicated recordings or scores well. I used `metadata_error` and `other`.

## 4. Runtime and failures

- The final clean run took 17 minutes. An earlier one took 33 minutes because the thread limit was set too late; I fixed that and reran.
- During development, my filter let the recordings' constant offset through and inflated the bad-channel counts. I fixed it before any group result was computed.
- All 25 claim outputs in the final run match the numbers I wrote the conclusions from.
- `git status` shows an untracked `scripts` item. It is a sandbox placeholder, not part of the entry, and should not be committed.

## End of run

55 turns, 90 minutes, $5.99 at API prices, result: success.
