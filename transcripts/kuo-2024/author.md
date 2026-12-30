# kuo-2024 · author · run 52520018645

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls entries attempts claims paper tools docs docs/archives
```

```
<persisted-output>
Output too large (87.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d18eaac-d834-4da8-9b4a-2f19c934bf96/tool-results/bgu3ypm7b.txt

Preview (first 2KB):
Tue Dec 29 12:49:39 UTC 2026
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
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/kuo-2024.yaml docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (49.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d18eaac-d834-4da8-9b4a-2f19c934bf96/tool-results/b2uhfeiua.txt

Preview (first 2KB):
# Claims for Kuo & Prat (2024), Scientific Reports, "Computer programmers show distinct,
# expertise-dependent brain responses to violations in form and meaning when reading code",
# doi:10.1038/s41598-024-56090-6, on OpenNeuro ds004771.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the published article as served by PubMed Central (PMC10914777, open access JATS):
# main text, figure legends and Methods; and the Supplementary Information (PDF, 23 pages:
# Supplementary Methods on the pilot studies, Supplementary Tables S1 to S20). The main figures
# were not supplied, only their legends. The supplement is a PDF only, so claims_check.py, run on
# the main text, lists values printed only in its tables as "confirm by reading"; they were read
# from the PDF pages.
#
# Code: the paper links no analysis code. It names the software only (GAMLj module in Jamovi). The
# Data availability statement places the data and the stimulus lists on OpenNeuro. The dataset's
# files were not looked at.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/protocol.md; head -c 29000 docs/protocol.md | tail -c +1500
```

```
819  8295 50016 docs/protocol.md
ted as an assumption, and the outcome is marked as resting on it.

Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
workflow (roles `claims`, `claims-check` and `answer`), the only runs that
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

[... 419 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 58000 docs/protocol.md | tail -c +29000
```

**Agent calls Bash**

```bash
tail -c +58000 docs/protocol.md
```

```
.** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.
[... 338 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 28000 claims/kuo-2024.yaml
```

```
# Claims for Kuo & Prat (2024), Scientific Reports, "Computer programmers show distinct,
# expertise-dependent brain responses to violations in form and meaning when reading code",
# doi:10.1038/s41598-024-56090-6, on OpenNeuro ds004771.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the published article as served by PubMed Central (PMC10914777, open access JATS):
# main text, figure legends and Methods; and the Supplementary Information (PDF, 23 pages:
# Supplementary Methods on the pilot studies, Supplementary Tables S1 to S20). The main figures
# were not supplied, only their legends. The supplement is a PDF only, so claims_check.py, run on
# the main text, lists values printed only in its tables as "confirm by reading"; they were read
# from the PDF pages.
#
# Code: the paper links no analysis code. It names the software only (GAMLj module in Jamovi). The
# Data availability statement places the data and the stimulus lists on OpenNeuro. The dataset's
# files were not looked at.
#
# Data the paper used, as it reports them.
# - 62 right-handed people aged 18 to 33 recruited; one did not return for the EEG session; 16 of
#   the other 61 exceeded a 25% epoch rejection rate; 45 analysed (23 female, 21 male, 1 other).
[... 488 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28000 claims/kuo-2024.yaml
```

```
either is. Both estimates are
    reported either way. Open readings O1, O2 and O3 apply to the amplitudes.
- id: p600-electrode-differences
  statement: In the P600 window the three midline electrodes all differ in amplitude, by 0.62 uV between
    frontal and central and 1.50 uV between central and parietal; the text orders them frontal, central,
    parietal from most to least positive.
  source: Results, P600 (500-800 ms) time window; Supplementary Tables S7 and S8
  quote: >-
    there was a significant effect of electrode, with all three electrode sites differing in amplitudes
    from each other. There were more positive deflections recorded at the midline frontal electrode than
    at the midline central electrode ... which in turn recorded more positive deflections than the
    midline parietal electrode
  statistics:
  - about: overall effect of electrode
    test: linear mixed model, F test
    statistic: F(2, 488) = 39.45
    p: 0.001
    p_relation: "<"
    n: 45 participants
  - about: frontal against central electrode
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls entries attempts claims paper tools docs docs/archives questions scripts; nproc; free -g
```

```
<persisted-output>
Output too large (50.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d18eaac-d834-4da8-9b4a-2f19c934bf96/tool-results/bnpghd6m0.txt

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
tail -c +2000 docs/archives/openneuro.md | head -c 25000; date -u; nproc; free -g|head -2
```

````
ize_gb` does not).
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
  file kept in git (TSV, JSON, README) may instead be
  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
  Use the URL as given. Read TSV and JSON files whole
  (`pandas.read_csv(url, sep="\t")`, `json.load`); open large files with
  `fsspec.open(url, block_size=2**20)`, which reads ranges of the S3 object
  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
[... 30 more lines not kept]
````

**Agent calls Bash**

```bash
ls entries attempts claims paper tools docs questions papers papers/datasets| head -250; cat papers/datasets/kuo-2024.yaml; ls -la entries/fouke-2025; wc -c entries/fouke-2025/* attempts/fouke-2025-01.yaml
```

```
attempts:
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
alagapan-2016-01.yaml
alasfour-2024-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
ammann-2025-01.yaml
anderson-2025-01.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
arbabi-2023-01.yaml
arbabi-2023-02.yaml
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; ls -la; wc *.txt; grep -n -i "methods" *.txt | head -30
```

```
total 204
drwxr-xr-x  2 runner runner   4096 Dec 29 12:49 .
drwxr-xr-x 20 runner runner   4096 Dec 29 12:49 ..
-rw-r--r--  1 runner runner 149469 Dec 29 12:49 10.1038-s41598-024-56090-6.supp-41598_2024_56090_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner  46343 Dec 29 12:49 10.1038-s41598-024-56090-6.txt
  208  7031 46343 10.1038-s41598-024-56090-6.txt
25:To measure Python code comprehension, we recorded ERPs from 45 programmers of varying skill levels, assessed using an independent programming task (see " Methods "), as they read lines of code presented incrementally (Fig. 1 ). Each trial began with the presentation of a global variable on the screen for 15 s. Afterward, a single line of code was presented incrementally, on an item-by-item basis. Items were defined as the parts of code that appeared between spaces. Participants were asked to read the code for comprehension and make a behavioral response about its “acceptability” (a term that was left intentionally vague to prevent biasing attention toward syntactic versus semantic aspects of the code) afterward. Participants read 160 lines of Python in total, consisting of 40 trials of each of the following conditions: (1) well-formed lines of code, (2) code with syntactic violations, (3) code with semantic implausibility, and (4) code with both semantic implausibility and syntactic violations. See the " Methods " section for a more detailed description of the stimuli. Figure 1 Schematic depiction of a single trial. Following the presentation of the relevant global variable (15 s) for the upcoming trial, the line of code appeared incrementally on an item-by-item basis (700 ms, 200 ms ISI), with “item” defined as the elements of code that appeared between spaces. Participants made their acceptability judgment by pressing a button corresponding to Yes/No after the line of code finished presenting (30 s).
69:For visualization purposes, we also plotted the mean ERP responses of Python experts ( N = 27) and Python novices (
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; sed -n 87,208p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/README.md entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 14000 attempts/fouke-2025-01.yaml; echo; echo ------; tail -c 9000 attempts/fouke-2025-01.yaml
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
[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
cd  which python python3 uv pdftotext; pdftotext -layout paper/*.pdf - 2>/dev/null | head -400; python -c "import mne,pandas,statsmodels;print(1)"; ls ~/.cache/uv 2>/dev/null; echo $TMPDIR; which R Rscript
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,urllib.request
q='{snapshot(datasetId:"ds004771",tag:"1.0.0"){description{Name ReferencesAndLinks HowToAcknowledge} files(recursive:true){filename size annexed directory id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
print(d["description"]);f=[x for x in d["files"] if not x["directory"]]
print(len(f),sum(x["size"] for x in f)/1e9)
for x in f[:40]:print(x["filename"],x["size"],x["urls"][0][:120])
for x in f:
  if not x["filename"].startswith("sub-"): print(x["filename"],x["size"],x["id"])
U={x["filename"]:x["urls"][0] for x in f}
for n in ["dataset_description.json","README","participants.json","participants.tsv"]:
  if n in U: print("=====",n);print(urllib.request.urlopen(U[n]).read().decode()[:6000])
q='{dataset(id:"ds004771"){snapshots{tag created}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read())
E
```

```
{'Name': 'EEG/ERP data from a Python Reading Task', 'ReferencesAndLinks': ['See manuscript'], 'HowToAcknowledge': None}
333 1.462195517
CHANGES 43 https://s3.amazonaws.com/openneuro.org/ds004771/CHANGES?versionId=yAbxCslUBbSutlPJ58Xy2C8iQKDIKPCO
README 960 https://s3.amazonaws.com/openneuro.org/ds004771/README?versionId=IsuRfsuAm2C2wyI9_r.Q2fIcw0tewUWw
dataset_description.json 718 https://s3.amazonaws.com/openneuro.org/ds004771/dataset_description.json?versionId=R603EFzF6N.wouMAOjlB_bc7hZbhyGIc
.gitattributes 385 https://s3.amazonaws.com/openneuro.org/ds004771/.gitattributes?versionId=lkFpx041QjV3rhLJ7V4cpDEsGjOaEVbe
participants.json 545 https://s3.amazonaws.com/openneuro.org/ds004771/participants.json?versionId=B1Flhpf3yuObDDUcaT89QCejX3AO3fnP
participants.tsv 2257 https://s3.amazonaws.com/openneuro.org/ds004771/participants.tsv?versionId=H5u5ckOklOjoHQaVSvK8FUsVJcdx5uj9
task-PY_events.json 412 https://s3.amazonaws.com/openneuro.org/ds004771/task-PY_events.json?versionId=9BodVe8rLZIdVryKxyYGxfSoi7CzMnvn
sub-061/eeg/sub-061_task-PY_channels.tsv 406 https://s3.amazonaws.com/openneuro.org/ds004771/sub-061/eeg/sub-061_task-PY_channels.tsv?versionId=UMl7BHDCrfHUnPQbZCo1r
sub-061/eeg/sub-061_task-PY_eeg.fdt 21803520 https://s3.amazonaws.com/openneuro.org/ds004771/sub-061/eeg/sub-061_task-PY_eeg.fdt?versionId=zmQbqhv5jkgrE_bb7RalvaKMw1
sub-061/eeg/sub-061_task-PY_eeg.json 323 https://s3.amazonaws.com/openneuro.org/ds004771/sub-061/eeg/sub-061_task-PY_eeg.json?versionId=TCFo2z_FjX2Jov3A020CQ0V9u
sub-061/eeg/sub-061_task-PY_eeg.set 2196848 https://s3.amazonaws.com/openneuro.org/ds004771/sub-061/eeg/sub-061_task-PY_eeg.set?versionId=zkYHkPffYhBhrMipvblSAu2oQp
sub-061/eeg/sub-061_task-PY_events.tsv 41231 https://s3.amazonaws.com/openneuro.org/ds004771/sub-061/eeg/sub-061_task-PY_events.tsv?versionId=MmHDPs82dFTuGnu1iwk1DIj
sub-060/eeg/sub-060_task-PY_channels.tsv 406 https://s3.amazonaws.com/openneuro.org/ds004771/sub-061/eeg/sub-061_task-PY_channels.tsv?versionId=UMl7BHDCrf
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import json,urllib.request
def listing():
    q='{snapshot(datasetId:"ds004771",tag:"1.0.0"){files(recursive:true){filename size annexed directory id urls}}}'
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
    return {x["filename"]:x for x in json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"] if not x["directory"]}
def get(F,n): return urllib.request.urlopen(F[n]["urls"][0]).read()
E
python3 - <<'E'
from ls import *
F=listing()
for n in F:
  if n.startswith("code/") or n in("CHANGES","task-PY_events.json","stimuli/README.txt","stimuli/PYerp2.sce","sub-001/eeg/sub-001_task-PY_channels.tsv","sub-001/eeg/sub-001_task-PY_eeg.json"):
    print("=====",n);print(get(F,n).decode(errors="replace"))
print(get(F,"stimuli/Stimuli_v4_List1.txt").decode(errors="replace")[:1500])
print(get(F,"sub-001/eeg/sub-001_task-PY_events.tsv").decode()[:2500])
print(get(F,"stimuli/PY.exp").decode(errors="replace")[:1500])
from collections import Counter
print(Counter(x["size"] for n,x in F.items() if n.endswith(".fdt")), Counter(x["size"] for n,x in F.items() if n.endswith("events.tsv")))
E
```

```
<persisted-output>
Output too large (36.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d18eaac-d834-4da8-9b4a-2f19c934bf96/tool-results/bz01lsu5l.txt

Preview (first 2KB):
===== CHANGES
1.0.0 2023-09-25
  - Full dataset uploaded

===== task-PY_events.json
{
  "onset": {
    "LongName": "Event onset",
    "Description": "Event onset",
    "Units": "seconds"
  },
  "duration": {
    "LongName": "Event duration",
    "Description": "Event duration",
    "Units": "seconds"
  },
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls -t /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d18eaac-d834-4da8-9b4a-2f19c934bf96/tool-results/bz01lsu5l.txt); grep -n "=====" $f; awk '/===== stimuli\/README/{p=1} p' $f | head -c 24000
```

```
1:===== CHANGES
5:===== task-PY_events.json
27:===== sub-001/eeg/sub-001_task-PY_channels.tsv
64:===== sub-001/eeg/sub-001_task-PY_eeg.json
79:===== stimuli/PYerp2.sce
375:===== stimuli/README.txt
385:===== code/PY_BinDesc.txt
401:===== code/PlotGrandAverages_Python.m
725:===== code/ProcessAllSessionsERP_Python.m
758:===== code/ProcessSessionERP_Python.m
===== stimuli/README.txt
This folder contains files associated with running the task in Presentation.

PY.exp and PYerp2.sce are the Presentation experiment and scenario files, respectively. 

Instr1.txt through Instr5.txt are the text files used to display the task instructions to participants at the start of the experiment.

Stimuli_v4_List1.txt through List4.txt are the text files used to display the stimuli to participants during the experiment. Each participant saw one of these lists during the experiment.

The same lists are also included in Excel .xlsx format for ease of reading.
[... 654 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d18eaac-d834-4da8-9b4a-2f19c934bf96/tool-results/bz01lsu5l.txt; awk '/===== stimuli\/README/{p=1} p' $f | tail -c +24000
```

```
00000000	9274	B17,20,22,26(226)
36.6328125000	0.0000000000	9378	B17,20,22,26(226)
37.5351562500	0.0000000000	9609	B33,36,38,42(227)
37.9375000000	0.0000000000	9712	B33,36,38,42(227)
39.2421875000	0.0000000
<ver>20.2</ver>
<efn>C:\Projects\PY\PY.exp</efn>
<author></author>
<con>
<pause>P</pause>
<pause_code></pause_code>
<port1>1</port1>
<quit>Q</quit>
<quit2>0</quit2>
<quit_code></quit_code>
<resume>R</resume>
<resume_code></resume_code>
<send_output>0</send_output>
<start_code></start_code>
<tqcs>130</tqcs>
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q v && uv pip install -q --python v/bin/python numpy scipy pandas h5py matplotlib openpyxl fsspec aiohttp requests pymer4 statsmodels pypdf 2>&1 | tail -3; cat > a.py <<'E'
import sys; sys.path.insert(0,'.')
from ls import *
import scipy.io,io,numpy as np
F=listing()
b=get(F,"sub-001/eeg/sub-001_task-PY_eeg.set")
print(b[:120])
m=scipy.io.loadmat(io.BytesIO(b),struct_as_record=False,squeeze_me=True)
print([k for k in m])
E=m.get("EEG",None)
if E is None:
  class X:pass
  E=X();E.__dict__.update({k:v for k,v in m.items() if k[0]!='_'})
for k,v in E.__dict__.items():
  if k!='_fieldnames': print(k,type(v).__name__,getattr(v,'shape',''),str(v)[:300])
ev=E.event
print(ev[0].__dict__,ev[1].__dict__); ep=E.epoch; print(ep[0].__dict__)
for k,v in E.reject.__dict__.items():
  if k!='_fieldnames' and np.size(v): print('rej',k,np.shape(v),str(v)[:200])
E
v/bin/python a.py
```

```
b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Fri Sep 22 12:08:08 2023                                        \x00\x00\x00\x00'
['__header__', '__version__', '__globals__', 'setname', 'filename', 'filepath', 'subject', 'group', 'condition', 'session', 'comments', 'nbchan', 'trials', 'pnts', 'srate', 'xmin', 'xmax', 'times', 'data', 'icaact', 'icawinv', 'icasphere', 'icaweights', 'icachansind', 'chanlocs', 'urchanlocs', 'chaninfo', 'ref', 'event', 'urevent', 'eventdescription', 'epoch', 'epochdescription', 'reject', 'stats', 'specdata', 'specicaact', 'splinefile', 'icasplinefile', 'dipfit', 'history', 'saved', 'etc', 'run', 'EVENTLIST', 'datfile']
setname str  BDF file
filename str  sub-001_task-PY_eeg.set
filepath str  pyerp_bids_02/sub-001/eeg
subject ndarray (0,) []
group ndarray (0,) []
condition ndarray (0,) []
session ndarray (0,) []
comments ndarray (2,) ['Parent dataset: BDF file' '                        ']
nbchan int  34
trials int  480
pnts int  334
srate int  256
xmin float  -0.1015625
xmax float  1.19921875
times ndarray (334,) [-101.5625   -97.65625  -93.75     -89.84375  -85.9375   -82.03125
  -78.125    -74.21875  -70.3125   -66.40625  -62.5      -58.59375
  -54.6875   -50.78125  -46.875    -42.96875  -39.0625   -35.15625
  -31.25     -27.34375  -23.4375   -19.53125  -15.625    -11.71875
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
import sys; sys.path.insert(0,'.')
from ls import *
import scipy.io,io,numpy as np
from collections import Counter
F=listing()
m=scipy.io.loadmat(io.BytesIO(get(F,"sub-001/eeg/sub-001_task-PY_eeg.set")),struct_as_record=False,squeeze_me=True)
print(m['history'])
print(m['urevent'][0].__dict__); print(sorted(Counter(str(e.type) for e in m['urevent']).items()))
print([ (str(e.type),int(e.latency)) for e in m['urevent'][:40]])
EL=m['EVENTLIST']
for k,v in EL.__dict__.items():
  if k!='_fieldnames': print(k,np.shape(v),str(v)[:200])
print(EL.eventinfo[0].__dict__)
print([(e.code,round(float(e.time),3),e.flag,e.enable, e.bini) for e in EL.eventinfo[:40]])
print(sorted(Counter(int(e.code) for e in EL.eventinfo).items()))
for b in np.atleast_1d(EL.bdf)[:50]: print({k:str(v)[:100] for k,v in b.__dict__.items() if k!='_fieldnames'})
print(EL.trialsperbin)
for k,v in m['etc'].__dict__.items():
  if k!='_fieldnames': print('etc',k,str(v)[:500])
print(m['chanlocs'][0].__dict__)
E
v/bin/python b.py; grep -n -i "response\|button\|code\|port" <(python3 -c "
import sys;sys.path.insert(0,'.')
from ls import *
print(get(listing(),'stimuli/PYerp2.sce').decode(errors='replace'))")
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import pypdf
r=pypdf.PdfReader("paper/10.1038-s41598-024-56090-6.supp-41598_2024_56090_MOESM1_ESM.pdf")
t="\n".join(p.extract_text() for p in r.pages)
i=t.find("Supplementary Table S1")
print(len(t));print(t[:200]);print(t[6000:32000])
E
```

```
EEG.etc.eeglabvers = '2019.1'; % this tracks which version of EEGLAB is being used, you may ignore it
EEG= pop_creabasiceventlist( EEG , 'BoundaryNumeric', { -99 }, 'BoundaryString', { 'boundary' } );% Script: 24-May-2022 17:20:27
EEG= pop_binlister( EEG , 'BDF', 'C:\Users\Iris\Documents\Grad_school_UW\uclimb\ERP_Python\PY\PY_BinDesc_v2.txt', 'ExportEL', 'C:\Users\Iris\Documents\Grad_school_UW\uclimb\ERP_Python\PY\ERP_220510_65_AvgRef_PY\PY_17105\EvList_PY.txt', 'IndexEL',1, 'SendEL2', 'EEG', 'Voutput', 'EEG' );% Script: 24-May-2022 17:20:32
EEG= pop_basicfilter( EEG,1:43 , 'Boundary', 'boundary', 'Cutoff', [ 0.1 30], 'Design', 'butter', 'Filter', 'bandpass', 'Order',4, 'RemoveDC', 'on' );% Script: 24-May-2022 17:20:37
EEG = pop_epochbin( EEG , [-100.01205.0],'pre');% Script: 24-May-2022 17:20:47
ERP= pop_artmwppth( ERP , 'Channel',32, 'Flag',2, 'Threshold',100, 'Twindow', [ -100 1200], 'Windowsize',200, 'Windowstep',100 );% Script: 24-May-2022 17:20:49
ERP= pop_artmwppth( ERP , 'Channel', [ 33 34]', 'Flag',3, 'Threshold',100, 'Twindow', [ -100 1200], 'Windowsize',200, 'Windowstep',100 );% Script: 24-May-2022 17:20:50
ERP= pop_artextval( ERP , 'Channel', [ 8 9 12 13 19 22 23 32]', 'Flag',4, 'Threshold', [ -65 65], 'Twindow', [ -100 1200] );% Script: 24-May-2022 17:20:52
EEG.etc.eeglabvers = '2021.1'; % this tracks which version of EEGLAB is being used, you may ignore it
{'_fieldnames': ['latency', 'type'], 'latency': 9626, 'type': 200}
[('100', 85), ('101', 2), ('102', 2), ('103', 2), ('110', 20), ('111', 20), ('112', 20), ('115', 20), ('116', 20), ('117', 20), ('130', 40), ('131', 40), ('132', 40), ('200', 414), ('201', 1), ('202', 1), ('203', 1), ('220', 20), ('221', 20), ('222', 20), ('225', 20), ('226', 20), ('227', 20), ('240', 20), ('241', 20), ('242', 20), ('245', 20), ('246', 20), ('247', 20), ('255', 1)]
[('200', 9626), ('200', 25610), ('200', 35666), ('200', 50968), ('200', 67667), ('255', 67795), ('200', 68429), ('100', 72275), ('101', 72865), ('102', 730
[... 108 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 -c "
import sys;sys.path.insert(0,'.')
from ls import *
print('\n'.join(get(listing(),'stimuli/PYerp2.sce').decode(errors='replace').splitlines()[75:]))"; date -u
```

```
picture tFixPic;
} tTrialFix;

# break trial
trial {
	trial_type = first_response;
	picture {
		default_code = "Break";
		text { caption = "Paused...Wait until instructed to\ncontinue experiment."; font_size = 1.0; font_color = 255,0,0; }; x = 0.0; y = 0.0;
	};
	duration = response;
} tTrialBreak;

# global variable assignment prelude trial
trial { nothing {}; } tTrialPrelude;

# instruction trial
trial {
	trial_type = first_response;
	picture {
[... 201 more lines not kept]
```

**Agent calls WebSearch**

```json
{
 "query": "Kuo Prat programmers \"brain responses\" \"reading code\" ERP Python N400 P600 data OSF OR github Python knowledge test scores Nelson-Denny ds004771"
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/kuo-2024; cat > entries/kuo-2024/pyerp.py <<'E'
"""Loading and measures for OpenNeuro ds004771 (Kuo & Prat 2024, EEG while reading Python code).

The files are streamed from the pinned snapshot 1.0.0 and read into memory; nothing is written to disk.

Where the choices come from
- Conditions, windows, electrodes, models: the header of claims/kuo-2024.yaml, which cites the Methods.
- Trigger codes: 110/115 well-formed, 130/135 semantically implausible, 220/225 syntactically invalid,
  240/245 doubly anomalous (the dataset's code/PY_BinDesc.txt); +1 and +2 mark the next two items.
- Answers: stimuli/PYerp2.sce gives the YES button the code 100 and the NO button 200, whichever side
  YES is on (tButtCodes), and writes button codes to the EEG trigger channel (write_codes = true).
- Artifact readings: O1, O2 and O7 of the claims file. The dataset's code/ProcessSessionERP_Python.m
  settles them another way; that reading ("code") is computed too, and so is the one the authors'
  own flags give ("stored"), as saved in each .set file.
- Window end points: excluded, as in the dataset's code/PlotGrandAverages_Python.m (cannot matter).
- Sliding windows move by one sample, the claims file's standard choice. The authors' code moves by 100 ms.
"""
import io
import itertools
import json
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import scipy.io
import scipy.stats as st

DATASET, TAG = "ds004771", "1.0.0"
CONDS = {"WF": (110, 115), "SEM": (130, 135), "SYN": (220, 225), "BOTH": (240, 245)}
CODE2COND = {c: k for k, v in CONDS.items() for c in v}
# anomalous on (semantics, syntax)
ANOM = {"WF": (0, 0), "SEM": (1, 0), "SYN": (0, 1), "BOTH": (1, 1)}
MIDLINE = ["Fz", "Cz", "Pz"]
EYES = ["LIO", "ROC"]
CENTROPARIETAL = ["C3", "Cz", "C4", "CP1", "CP2", "P3", "Pz", "P4"]  # ProcessSessionERP_Python.m
WINDOWS = {"N400": (300, 500), "P600": (500, 800)}


def _open(url, data=None, tries=5):
    for i in range(tries):
        try:
            h = {"Content-Type": "application/json"} if data else {}
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h), timeout=120) as r:
                return r.read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def list_files():
    """File name -> {size, id, urls} for the pinned snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
    d = json.loads(_open("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode()))
    return {f["filename"]: f for f in d["data"]["snapshot"]["files"] if not f["directory"]}


def read(files, name):
    return _open(files[name]["urls"][0])


def participants(files):
    return pd.read_csv(io.BytesIO(read(files, "participants.tsv")), sep="\t").dropna(how="all")


def stimulus_lists(files):
    """List number -> table of its trials: number of items, critical position, trigger code."""
    out = {}
    for k in range(1, 5):
        lines = read(files, f"stimuli/Stimuli_v4_List{k}.txt").decode("utf-8", "replace").splitlines()
        n = len(lines) // 5
        r = [lines[5 * i:5 * i + 5] for i in range(n)]
        out[k] = pd.DataFrame({"n_items": [int(x[0]) for x in r], "position": [int(x[1]) for x in r],
                               "code": [int(x[4]) for x in r], "line": [x[3] for x in r]})
    return out


def _step(x, half):
    """Largest |mean of second half - mean of first half| over a sliding window of 2*half samples."""
    c = np.cumsum(np.insert(x, 0, 0, axis=-1), axis=-1)
    m = (c[..., half:] - c[..., :-half]) / half
    return np.abs(m[..., half:] - m[..., :-half]).max(-1)


def _p2p(x, w):
    v = np.lib.stride_tricks.sliding_window_view(x, w, axis=-1)
    return (v.max(-1) - v.min(-1)).max(-1)


def load_subject(files, sub):
    """The critical-item epochs of one participant, reduced to what the claims need."""
    base = f"{sub}/eeg/{sub}_task-PY_eeg"
    m = scipy.io.loadmat(io.BytesIO(read(files, base + ".set")), struct_as_record=False, squeeze_me=True)
    nch, npt, ntr = m["nbchan"], m["pnts"], m["trials"]
    x = np.frombuffer(read(files, base + ".fdt"), "<f4").reshape(ntr, npt, nch).transpose(0, 2, 1)
    names = [c.labels for c in m["chanlocs"]]
    times, fs = np.asarray(m["times"], float), float(m["srate"])
    ev = pd.DataFrame([(int(e.code), float(e.time), int(e.bepoch), int(e.flag))
                       for e in m["EVENTLIST"].eventinfo], columns=["code", "time", "bepoch", "flag"])
    crit = ev[(ev.bepoch > 0) & ev.code.isin(CODE2COND)].copy()
    all_crit = int(ev.code.isin(CODE2COND).sum())
    x = x[crit.bepoch.to_numpy() - 1].astype(float)
    pre = (times >= -100) & (times < 0)
    stored_baseline = np.abs(x[..., times < 0].mean(-1)).max()
    x = x - x[..., pre].mean(-1, keepdims=True)
    w = int(round(0.2 * fs))
    cz, eye = names.index("Cz"), [names.index(c) for c in EYES]
    crit["cond"] = crit.code.map(CODE2COND)
    crit["stored_reject"] = np.atleast_1d(m["reject"].rejmanual)[crit.bepoch.to_numpy() - 1].astype(bool)
    crit["cz_range"] = _p2p(x[:, cz], w)
    crit["cz_ends"] = np.abs(x[:, cz, w - 1:] - x[:, cz, :-(w - 1)]).max(-1)
    crit["eye_range"] = _p2p(x[:, eye], w).max(1)
    crit["sub"] = sub
    return dict(sub=sub, trials=crit.reset_index(drop=True), events=ev, names=names, times=times, fs=fs,
                n_epochs=ntr, n_crit_events=all_crit, stored_baseline=stored_baseline,
                absmax=np.abs(x).max(-1), step=_step(x, w // 2),
                wave=x[:, [names.index(c) for c in MIDLINE]].astype("f4"), history=str(m["history"]),
                ref=str(m["ref"]))


def load_all(files, subs, workers=4):
    with ThreadPoolExecutor(workers) as p:
        return list(p.map(lambda s: load_subject(files, s), subs))


def add_answers(S, lists):
    """Match a participant to a stimulus list and take the answer to each line of code.

    The Yes/No screen follows the last item by one inter-trial interval, so the answer is the first
    button code after the last item has gone (0.9 s per item from the critical item on). Clicks before
    that are not answers. The next line's critical item bounds the search."""
    t, ev = S["trials"], S["events"]
    got = t.code.to_list()
    best = {}
    for k, L in lists.items():
        full = L.code.to_list()[3:]  # three practice lines first
        # allow missing lines: align in order
        i, idx = 0, []
        for c in got:
            while i < len(full) and full[i] != c:
                i += 1
            idx.append(i)
            i += 1
        best[k] = (sum(j < len(full) for j in idx), idx)
    k = max(best, key=lambda q: best[q][0])
    S["list"], S["n_matched"] = k, best[k][0]
    S["matches"] = {q: v[0] for q, v in best.items()}
    L = lists[k].iloc[3:].reset_index(drop=True)
    idx = np.array(best[k][1])
    ok = idx < len(L)
    left = np.where(ok, (L.n_items - L.position + 1).to_numpy()[np.minimum(idx, len(L) - 1)], np.nan)
    t["line"] = np.where(ok, idx, -1)
    b = ev[ev.code.isin([100, 200])]
    bt, bc = b.time.to_numpy(), b.code.to_numpy()
    nxt = np.append(t.time.to_numpy()[1:], np.inf)
    ans, rt, early = [], [], []
    for tm, n, nx in zip(t.time, left, nxt):
        end = tm + 0.9 * n
        q = np.flatnonzero((bt > end) & (bt < nx))
        ans.append(bc[q[0]] if len(q) else 0)
        rt.append(bt[q[0]] - end if len(q) else np.nan)
        early.append(int(((bt > tm) & (bt <= end)).sum()))
    t["answer"], t["rt"], t["early_clicks"] = ans, rt, early
    return S


# ---------------------------------------------------------------- artifact readings
READINGS = [f"O1{a}/O2{b}/O7{c}" for a, b, c in itertools.product("ab", "ab", "ab")]


def reject(S, reading):
    """Boolean per critical epoch: rejected under a reading of the paper's artifact rules."""
    t, names = S["trials"], S["names"]
    if reading == "stored":
        return t.stored_reject.to_numpy()
    if reading == "code":
        cp = [names.index(c) for c in CENTROPARIETAL]
        return ((t.cz_range > 100) | (t.eye_range > 100) | (S["absmax"][:, cp].max(1) > 65)).to_numpy()
    a, b, c = (p[2] for p in reading.split("/"))
    ch = [i for i, n in enumerate(names) if b == "a" or n not in EYES]
    v = S["absmax"] if a == "a" else S["step"]
    cz = t.cz_range if c == "a" else t.cz_ends
    return ((cz > 100) | (v[:, ch].max(1) > 65)).to_numpy()


def rejection_rates(data, reading):
    """Percent rejected per participant: over all trials, and per condition."""
    rows = {}
    for S in data:
        r, c = reject(S, reading), S["trials"].cond
        rows[S["sub"]] = {"all": 100 * r.mean(), **{k: 100 * r[(c == k).to_numpy()].mean() for k in CONDS}}
    return pd.DataFrame(rows).T


def amplitudes(data, reading, measure="mean"):
    """One amplitude per participant, condition, midline electrode and window, from the averaged ERP."""
    rows = []
    for S in data:
        keep, c, tm = ~reject(S, reading), S["trials"].cond.to_numpy(), S["times"]
        for k in CONDS:
            sel = keep & (c == k)
            erp = S["wave"][sel].mean(0) if sel.any() else np.full(S["wave"].shape[1:], np.nan)
            for w, (lo, hi) in WINDOWS.items():
                y = erp[:, (tm > lo) & (tm < hi)]
                v = y.mean(1) if measure == "mean" else (y.min(1) if w == "N400" else y.max(1))
                rows += [(S["sub"], k, e, w, float(a), int(sel.sum())) for e, a in zip(MIDLINE, v)]
    return pd.DataFrame(rows, columns=["sub", "cond", "electrode", "window", "y", "n_kept"])


# ---------------------------------------------------------------- the mixed model
def fit_lmm(d, covariate=None, sign=1):
    """REML fit of y ~ Semantics * Syntax [+ Electrode] [+ x + Semantics:x + Syntax:x] + (1 | Subject).

    d: complete, balanced table with sub, cond, y (and electrode). Factors are coded -0.5/+0.5
    (sign=+1: anomalous minus not; -1 the reverse). covariate: Series by participant, already scaled.
    With complete balanced data and a random intercept, the REML fit has a closed form, used here: the
    effects within participants are tested on the residual with its own degrees of freedom, those
    between participants on the participants' means. The Satterthwaite degrees of freedom are then
    exactly those strata's (the paper's 488, 130 and 43). It holds when the between-participant mean
    square exceeds the residual one, which is asserted."""
    d = d.sort_values(["sub", "cond"] + (["electrode"] if "electrode" in d else [])).reset_index(drop=True)
    subs = d["sub"].unique()
    n, m = len(subs), len(d) // len(subs)
    assert (d.groupby("sub").size() == m).all() and d.y.notna().all()
    s = np.array([ANOM[c] for c in d.cond]) - 0.5
    sem, syn = sign * s[:, 0], sign * s[:, 1]
    cols = {"Semantics": sem, "Syntax": syn, "Semantics:Syntax": sem * syn}
    if "electrode" in d:
        e = d.electrode.to_numpy()
        cols["E1"], cols["E2"] = (e == "Fz") - 1 / 3, (e == "Pz") - 1 / 3
    if covariate is not None:
        x = d["sub"].map(covariate).to_numpy(float)
        x = x - x.mean()
        cols["Semantics:Expertise"], cols["Syntax:Expertise"] = sem * x, syn * x
    W = np.column_stack(list(cols.values()))
    y = d.y.to_numpy(float)
    g = pd.Categorical(d["sub"], categories=subs).codes
    ybar = np.bincount(g, y) / m
    yw = y - ybar[g]
    XtX = np.linalg.inv(W.T @ W)
    b = XtX @ W.T @ yw
    rss, dfw = float(((yw - W @ b) ** 2).sum()), n * (m - 1) - W.shape[1]
    s2 = rss / dfw
    B = np.column_stack([np.ones(n)] + ([(covariate.reindex(subs) - covariate.reindex(subs).mean()).to_numpy(float)]
                                       if covariate is not None else []))
    BtB = np.linalg.inv(B.T @ B)
    bb = BtB @ B.T @ ybar
    dfb = n - B.shape[1]
    msb = m * float(((ybar - B @ bb) ** 2).sum()) / dfb
    assert msb > s2
    names, rows = list(cols), []

    def add(name, est, se, df):
        t = est / se
        q = st.t.ppf(0.975, df) * se
        rows.append((name, est, se, est - q, est + q, df, t, 2 * st.t.sf(abs(t), df)))

    add("Intercept", bb[0], np.sqrt(msb / m * BtB[0, 0]), dfb)
    if covariate is not None:
        add("Expertise", bb[1], np.sqrt(msb / m * BtB[1, 1]), dfb)
    for i, k in enumerate(names):
        if k not in ("E1", "E2"):
            add(k, b[i], np.sqrt(s2 * XtX[i, i]), dfw)
    out = {}
    if "electrode" in d:
        i, j = names.index("E1"), names.index("E2")
        add("Fz-Cz", b[i], np.sqrt(s2 * XtX[i, i]), dfw)
        add("Cz-Pz", -b[j], np.sqrt(s2 * XtX[j, j]), dfw)
        k = [i, j]
        F = float(b[k] @ np.linalg.inv(XtX[np.ix_(k, k)]) @ b[k] / 2 / s2)
        out["F_electrode"], out["p_electrode"] = F, float(st.f.sf(F, 2, dfw))
    fixed = W @ b + (B @ bb)[g]
    vs = (msb - s2) / m
    f = fixed.var(ddof=1)
    out.update(table=pd.DataFrame(rows, columns=["term", "est", "se", "lo", "hi", "df", "t", "p"]).set_index("term"),
               s2=s2, dfw=dfw, var_subject=vs, r2m=100 * f / (f + vs + s2), r2c=100 * (f + vs) / (f + vs + s2),
               d=d, W=W, yw=yw)
    return out


def least_residual(d, sign=1):
    """The least residual variance any participant covariate could leave.

    A covariate enters within participants only through Semantics:x and Syntax:x, so it can take away
    at most the variation of the participants' own Semantics and Syntax effects. Taking all of it away,
    for two degrees of freedom, bounds the standard errors from below for every possible set of scores."""
    f = fit_lmm(d, None, sign)
    r = f["d"].copy()
    r["res"] = f["yw"] - f["W"] @ np.linalg.lstsq(f["W"], f["yw"], rcond=None)[0]
    s = np.array([ANOM[c] for c in r.cond]) - 0.5
    m = r.groupby("sub").size().iloc[0]
    ss = sum(float((r.assign(z=r.res * s[:, i]).groupby("sub").z.sum() ** 2).sum()) / (m / 4) for i in (0, 1))
    return (f["s2"] * f["dfw"] - ss) / (f["dfw"] - 2), f["dfw"] - 2
E
cat > $TMPDIR/w/run1.py <<'E'
import sys,pickle,time,resource; sys.path.insert(0,'entries/kuo-2024')
from pyerp import *
F=list_files();P=participants(F);L=stimulus_lists(F)
t=time.time();subs=P.participant_id.tolist() if len(sys.argv)<2 else P.participant_id.tolist()[:int(sys.argv[1])]
D=load_all(F,subs)
for S in D:add_answers(S,L)
print(len(D),time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
if len(subs)>4: pickle.dump((D,P,L),open('derived.pkl','wb'))
for S in D: T=S["trials"];print(S["sub"],S["n_epochs"],S["n_crit_events"],len(T),S["list"],S["matches"],round(S["stored_baseline"],3),S["fs"],S["ref"],round(100*T.stored_reject.mean(),1),(T.answer==0).sum(),T.early_clicks.sum(),T.rt.min().round(2),T.rt.max().round(1),T.groupby("cond").answer.agg(lambda a:round((a==100).mean(),2)).to_dict(),P.set_index("participant_id").loc[S["sub"],["python_expertise","data_usability"]].tolist())
E
cd $TMPDIR/w; v/bin/python run1.py 2
```

```
2 1.914125680923462 0.276296
sub-001 480 160 160 2 {1: 16, 2: 160, 3: 25, 4: 26} 3.571 256.0 M1 M2  3.1 0 1 1.2 7.8 {'BOTH': 0.32, 'SEM': 0.28, 'SYN': 0.65, 'WF': 0.78} ['Novice', 'good']
sub-002 480 160 160 3 {1: 28, 2: 30, 3: 160, 4: 26} 2.104 256.0 M1 M2  0.0 0 0 1.18 94.4 {'BOTH': 0.22, 'SEM': 0.25, 'SYN': 0.38, 'WF': 0.45} ['Novice', 'good']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python run1.py; date -u
```

```
61 32.1840980052948 0.485472
sub-001 480 160 160 2 {1: 16, 2: 160, 3: 25, 4: 26} 3.571 256.0 M1 M2  3.1 0 1 1.2 7.8 {'BOTH': 0.32, 'SEM': 0.28, 'SYN': 0.65, 'WF': 0.78} ['Novice', 'good']
sub-002 480 160 160 3 {1: 28, 2: 30, 3: 160, 4: 26} 2.104 256.0 M1 M2  0.0 0 0 1.18 94.4 {'BOTH': 0.22, 'SEM': 0.25, 'SYN': 0.38, 'WF': 0.45} ['Novice', 'good']
sub-003 480 160 160 4 {1: 24, 2: 35, 3: 29, 4: 160} 5.195 256.0 M1 M2  13.1 0 6 0.33 17.1 {'BOTH': 0.48, 'SEM': 0.38, 'SYN': 0.8, 'WF': 0.78} ['Novice', 'good']
sub-004 480 160 160 1 {1: 160, 2: 34, 3: 41, 4: 27} 1.749 256.0 M1 M2  1.9 0 0 0.4 10.5 {'BOTH': 0.25, 'SEM': 0.42, 'SYN': 0.45, 'WF': 0.42} ['Novice', 'good']
sub-005 480 160 160 2 {1: 16, 2: 160, 3: 25, 4: 26} 0.989 256.0 M1 M2  3.8 0 0 1.27 5.4 {'BOTH': 0.22, 'SEM': 0.9, 'SYN': 0.3, 'WF': 0.9} ['Novice', 'good']
sub-006 480 160 160 3 {1: 28, 2: 30, 3: 160, 4: 26} 2.598 256.0 M1 M2  7.5 0 0 1.31 5.9 {'BOTH': 0.2, 'SEM': 0.57, 'SYN': 0.2, 'WF': 0.6} ['Novice', 'good']
sub-007 480 160 160 4 {1: 24, 2: 35, 3: 29, 4: 160} 7.34 256.0 M1 M2  36.9 0 2 0.19 9.9 {'BOTH': 0.42, 'SEM': 0.57, 'SYN': 0.5, 'WF': 0.62} ['Novice', 'bad']
sub-008 480 160 160 1 {1: 160, 2: 34, 3: 41, 4: 27} 1.65 256.0 M1 M2  1.2 0 3 0.18 22.2 {'BOTH': 0.28, 'SEM': 0.5, 'SYN': 0.22, 'WF': 0.42} ['Expert', 'good']
sub-009 480 160 160 3 {1: 28, 2: 30, 3: 160, 4: 26} 4.211 256.0 M1 M2  34.4 0 1 1.49 16.5 {'BOTH': 0.68, 'SEM': 0.62, 'SYN': 0.7, 'WF': 0.82} ['Novice', 'bad']
sub-010 480 160 160 4 {1: 24, 2: 35, 3: 29, 4: 160} 3.3 256.0 M1 M2  13.8 0 0 0.19 5.8 {'BOTH': 0.22, 'SEM': 0.75, 'SYN': 0.15, 'WF': 0.6} ['Novice', 'good']
sub-011 480 160 160 1 {1: 160, 2: 34, 3: 41, 4: 27} 1.682 256.0 M1 M2  10.0 0 0 1.27 13.2 {'BOTH': 0.08, 'SEM': 1.0, 'SYN': 0.08, 'WF': 1.0} ['Expert', 'good']
sub-012 480 160 160 2 {1: 16, 2: 160, 3: 25, 4: 26} 1.961 256.0 M1 M2  10.0 0 0 0.54 17.7 {'BOTH': 0.05, 'SEM': 0.92, 'SYN': 0.02, 'WF': 0.95} ['Expert', 'good']
sub-013 480 160 160 3 {1: 28, 2: 30, 3: 160, 4: 26} 2.631 2
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/kuo-2024')
from pyerp import *
D,P,L=pickle.load(open('derived.pkl','rb'))
a=np.concatenate([S["trials"].rt for S in D]);print(np.histogram(a,[0,.1,.2,.3,.4,.5,.6,.7,.8,.9,1,1.05,1.1,1.15,1.2,1.25,1.3,1.4,1.5,2,3,5,100]))
for s in ("sub-038","sub-059","sub-001","sub-003","sub-047"):
  S=[x for x in D if x["sub"]==s][0];T=S["trials"];ev=S["events"]
  Lx=L[S["list"]].iloc[3:].reset_index(drop=True)
  print(s,"early",T.early_clicks.sum(),"rt<1",(T.rt<1).sum(), "button counts",ev[ev.code.isin([100,200])].code.value_counts().to_dict())
  for i in (20,21,22,23,90,91,92):
    t0=T.time[i];n=(Lx.n_items-Lx.position+1)[T.line[i]]
    e=ev[(ev.time>=t0)&(ev.time<(T.time[i+1]))]
    print("  ",T.code[i],"end@",round(.9*n,1),[(c,round(x-t0,2)) for c,x in zip(e.code,e.time)])
print(sorted(pd.concat([S["events"] for S in D]).code.value_counts().to_dict().items()))
E
v/bin/python c.py
```

```
(array([  36,   43,   57,   64,   43,   36,   40,   42,   44,   71,   41,
         43,   61,   95,  346,  600, 1184,  861, 2732, 1555, 1030,  712]), array([  0.  ,   0.1 ,   0.2 ,   0.3 ,   0.4 ,   0.5 ,   0.6 ,   0.7 ,
         0.8 ,   0.9 ,   1.  ,   1.05,   1.1 ,   1.15,   1.2 ,   1.25,
         1.3 ,   1.4 ,   1.5 ,   2.  ,   3.  ,   5.  , 100.  ]))
sub-038 early 57 rt<1 155 button counts {200: 1205, 100: 92}
   110 end@ 3.6 [(110, np.float64(0.0)), (111, np.float64(0.9)), (112, np.float64(1.8)), (200, np.float64(4.09)), (200, np.float64(4.36)), (200, np.float64(4.61)), (200, np.float64(5.3)), (200, np.float64(5.86)), (200, np.float64(7.53)), (200, np.float64(8.31))]
   130 end@ 3.6 [(130, np.float64(0.0)), (131, np.float64(0.9)), (132, np.float64(1.8)), (200, np.float64(4.09)), (200, np.float64(4.64)), (200, np.float64(5.5)), (200, np.float64(7.7)), (200, np.float64(8.27))]
   130 end@ 6.3 [(130, np.float64(0.0)), (131, np.float64(0.9)), (132, np.float64(1.8)), (100, np.float64(7.11)), (200, np.float64(7.59)), (200, np.float64(7.96)), (200, np.float64(9.22)), (200, np.float64(10.4))]
   115 end@ 5.4 [(115, np.float64(0.0)), (116, np.float64(0.9)), (117, np.float64(1.8)), (200, np.float64(5.81)), (200, np.float64(6.2)), (200, np.float64(6.76)), (200, np.float64(7.2)), (200, np.float64(8.96))]
   130 end@ 6.3 [(130, np.float64(0.0)), (131, np.float64(0.9)), (132, np.float64(1.8)), (200, np.float64(6.93)), (200, np.float64(7.52)), (200, np.float64(7.84)), (200, np.float64(8.23)), (200, np.float64(9.36)), (200, np.float64(9.79))]
   225 end@ 5.4 [(225, np.float64(0.0)), (226, np.float64(0.9)), (227, np.float64(1.8)), (200, np.float64(5.73)), (200, np.float64(6.35)), (200, np.float64(6.61)), (200, np.float64(6.96)), (200, np.float64(7.43)), (200, np.float64(9.36)), (200, np.float64(9.82))]
   220 end@ 6.3 [(220, np.float64(0.0)), (221, np.float64(0.9)), (222, np.float64(1.8)), (200, np.float64(6.82)), (200, np.float64(7.04)), (200, np.float64(7.25)), (200, np.float6
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/kuo-2024/pyerp.py'
s=open(p).read()
s=s.replace('''    The Yes/No screen follows the last item by one inter-trial interval, so the answer is the first
    button code after the last item has gone (0.9 s per item from the critical item on). Clicks before
    that are not answers. The next line's critical item bounds the search."""''','''    In PYerp2.sce an item lasts 0.7 s and items start every 0.9 s; the last is followed by a 0.2 s
    delay, a 1.0 s fixation and then the Yes/No screen, which waits for a press. So the screen comes
    0.9 s per item, from the critical item on, plus 1.0 s after the critical item, and the answer is
    the first button code from then on, before the next line's critical item. Presses before the
    screen are not answers to it; "answer_any" takes the first press after the last item instead."""''')
s=s.replace('''    ans, rt, early = [], [], []
''','''    ans, rt, early, first = [], [], [], []
''').replace('''        end = tm + 0.9 * n
''','''        end = tm + 0.9 * n + SCREEN_DELAY
''').replace('''        early.append(int(((bt > tm) & (bt <= end)).sum()))
''','''        early.append(int(((bt > tm) & (bt <= end)).sum()))
        q = np.flatnonzero((bt > end - SCREEN_DELAY) & (bt < nx))
        first.append(bc[q[0]] if len(q) else 0)
''').replace('''t["rt"], t["early_clicks"] = ans, rt, early''','''t["rt"], t["early_presses"], t["answer_any"] = ans, rt, early, first''')
s=s.replace('''WINDOWS = {"N400"''','''SCREEN_DELAY = 1.0  # s, PYerp2.sce: see add_answers
WINDOWS = {"N400"''')
s=s.replace('''# ---------------------------------------------------------------- the mixed model
''','''def acceptability(data, answer="answer", denominator="presented", reject_reading=None):
    """Percent of lines answered Yes, per participant and condition (O4: denominator; O5: rejection)."""
    rows = []
    for S in data:
        t = S["trials"]
        if reject_reading:
            t = t[~reject(S, reject_reading)]
        if denominator == "answered":
            t = t[t[answer] > 0]
        for k in CONDS:
            a = t[answer][t.cond == k]
            rows.append((S["sub"], k, 100 * (a == 100).mean(), len(a)))
    return pd.DataFrame(rows, columns=["sub", "cond", "y", "n"])


# ---------------------------------------------------------------- the mixed model
''')
open(p,'w').write(s)
E
cd $TMPDIR/w; cat > d.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/kuo-2024')
from pyerp import *
D,P,L=pickle.load(open('derived.pkl','rb'))
for S in D:add_answers(S,L)
pickle.dump((D,P,L),open('derived2.pkl','wb'))
P=P.set_index("participant_id");good=P.index[P.data_usability=="good"]
G=[S for S in D if S["sub"] in set(good)]
grp=(P.python_expertise[good]=="Expert").astype(float);z=(grp-grp.mean())/grp.std(ddof=0)
print(len(G),grp.sum(),"unanswered",sum((S["trials"].answer==0).sum() for S in G),"early",sum(S["trials"].early_presses.sum() for S in G),"differ",sum((S["trials"].answer!=S["trials"].answer_any).sum() for S in G))
pd.set_option("display.width",200)
for r in READINGS+["code","stored"]:
  R=rejection_rates(D,r);g=R.loc[good]
  print(r,"excl all",(R["all"]>25).sum(),"any",(R[list(CONDS)]>25).any(axis=1).sum(),g.mean().round(2).to_dict(),R.loc[["sub-027","sub-029"],"all"].round(1).tolist())
for a in ("answer","answer_any"):
 for den in("presented","answered"):
  for rr in(None,"stored"):
   d=acceptability(G,a,den,rr); f=fit_lmm(d,z,-1);print(a,den,rr,f["s2"],f["var_subject"],round(f["r2c"],1),round(f["r2m"],1));
   if a=="answer" and den=="presented" and rr is None:print(d.groupby("cond").y.mean())
   print(f["table"].round(3).to_string())
E
v/bin/python d.py
```

```
45 27.0 unanswered 0 early 842 differ 19
O1a/O2a/O7a excl all 36 any 41 {'all': 26.33, 'WF': 27.33, 'SEM': 26.07, 'SYN': 25.83, 'BOTH': 26.08} [34.0, 16.5]
O1a/O2a/O7b excl all 36 any 41 {'all': 26.33, 'WF': 27.33, 'SEM': 26.07, 'SYN': 25.83, 'BOTH': 26.08} [34.0, 16.5]
O1a/O2b/O7a excl all 36 any 41 {'all': 25.09, 'WF': 26.56, 'SEM': 24.85, 'SYN': 24.72, 'BOTH': 24.24} [33.3, 15.8]
O1a/O2b/O7b excl all 36 any 41 {'all': 25.09, 'WF': 26.56, 'SEM': 24.85, 'SYN': 24.72, 'BOTH': 24.24} [33.3, 15.8]
O1b/O2a/O7a excl all 11 any 13 {'all': 6.4, 'WF': 6.5, 'SEM': 6.23, 'SYN': 6.39, 'BOTH': 6.5} [8.8, 2.5]
O1b/O2a/O7b excl all 10 any 11 {'all': 6.4, 'WF': 6.5, 'SEM': 6.23, 'SYN': 6.39, 'BOTH': 6.5} [8.8, 2.5]
O1b/O2b/O7a excl all 11 any 13 {'all': 6.09, 'WF': 6.28, 'SEM': 5.95, 'SYN': 6.22, 'BOTH': 5.89} [8.8, 2.5]
O1b/O2b/O7b excl all 10 any 11 {'all': 6.09, 'WF': 6.28, 'SEM': 5.95, 'SYN': 6.22, 'BOTH': 5.89} [8.8, 2.5]
code excl all 16 any 18 {'all': 7.54, 'WF': 8.11, 'SEM': 7.61, 'SYN': 7.22, 'BOTH': 7.22} [3.8, 3.8]
stored excl all 16 any 18 {'all': 7.25, 'WF': 8.0, 'SEM': 7.23, 'SYN': 7.11, 'BOTH': 6.67} [3.8, 3.8]
answer presented None 369.1831941406086 74.06273807270394 70.1 64.1
cond
BOTH    14.779202
SEM     64.573099
SYN     25.666667
WF      77.555556
Name: y, dtype: float64
                        est     se      lo      hi   df       t      p
term                                                                  
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sleep 12; cat > e.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/kuo-2024')
from pyerp import *
D,P,L=pickle.load(open('derived.pkl','rb'))
P=P.set_index("participant_id");good=P.index[P.data_usability=="good"]
G=[S for S in D if S["sub"] in set(good)]
grp=(P.python_expertise[good]=="Expert").astype(float);z=(grp-grp.mean())/grp.std(ddof=0)
for ms in("mean","peak"):
 for r in ["stored","code"]+READINGS:
  A=amplitudes(G,r,ms)
  for w in WINDOWS:
   d=A[A.window==w]
   if d.y.isna().any(): print(ms,r,w,"NaN",d.y.isna().sum(),"min kept",d.n_kept.min());continue
   f=fit_lmm(d,z);t=f["table"]
   print(ms,r,w,"nmin",d.n_kept.min(),"F",round(f["F_electrode"],2),"s2",round(f["s2"],2),"vs",round(f["var_subject"],2),"R2",round(f["r2c"],1),round(f["r2m"],1)," ".join(f"{k}:{e:.2f}({p:.3g})" for k,e,p in zip(t.index,t.est,t.p)))
E
v/bin/python e.py
```

```
mean stored N400 nmin 28 F 12.77 s2 5.4 vs 6.0 R2 60.0 15.4 Intercept:0.00(0.994) Expertise:0.70(0.0703) Semantics:-1.70(2.41e-16) Syntax:1.40(8.08e-12) Semantics:Syntax:0.62(0.124) Semantics:Expertise:0.34(0.0903) Syntax:Expertise:0.50(0.0124) Fz-Cz:0.31(0.212) Cz-Pz:-1.19(1.55e-06)
mean stored P600 nmin 28 F 39.37 s2 5.51 vs 3.11 R2 56.3 31.6 Intercept:2.09(3.21e-09) Expertise:0.84(0.00481) Semantics:-0.05(0.821) Syntax:2.97(8.37e-41) Semantics:Syntax:-0.71(0.0815) Semantics:Expertise:0.39(0.0518) Syntax:Expertise:0.87(2.07e-05) Fz-Cz:-0.63(0.0117) Cz-Pz:-1.51(2.15e-09)
mean code N400 nmin 28 F 13.06 s2 5.39 vs 6.0 R2 60.2 16.0 Intercept:-0.02(0.957) Expertise:0.73(0.0622) Semantics:-1.75(3.18e-17) Syntax:1.40(9.46e-12) Semantics:Syntax:0.69(0.0863) Semantics:Expertise:0.36(0.0706) Syntax:Expertise:0.49(0.0153) Fz-Cz:0.30(0.228) Cz-Pz:-1.20(1.28e-06)
mean code P600 nmin 28 F 40.66 s2 5.41 vs 3.15 R2 56.9 31.8 Intercept:2.07(4.27e-09) Expertise:0.84(0.00465) Semantics:-0.11(0.586) Syntax:2.96(2.99e-41) Semantics:Syntax:-0.62(0.125) Semantics:Expertise:0.42(0.0356) Syntax:Expertise:0.87(1.72e-05) Fz-Cz:-0.64(0.00982) Cz-Pz:-1.52(1.32e-09)
mean O1a/O2a/O7a N400 nmin 4 F 12.29 s2 5.94 vs 4.94 R2 53.7 15.1 Intercept:-0.21(0.554) Expertise:0.74(0.0382) Semantics:-1.57(3.01e-13) Syntax:1.11(1.91e-07) Semantics:Syntax:1.06(0.0117) Semantics:Expertise:0.30(0.16) Syntax:Expertise:0.62(0.00345) Fz-Cz:0.29(0.253) Cz-Pz:-1.22(2.67e-06)
mean O1a/O2a/O7a P600 nmin 4 F 32.7 s2 5.94 vs 2.98 R2 52.8 29.2 Intercept:2.08(2.64e-09) Expertise:0.83(0.00466) Semantics:0.24(0.259) Syntax:2.72(3.01e-33) Semantics:Syntax:-0.30(0.482) Semantics:Expertise:0.23(0.279) Syntax:Expertise:1.23(8e-09) Fz-Cz:-0.57(0.0283) Cz-Pz:-1.45(2.89e-08)
mean O1a/O2a/O7b N400 nmin 4 F 12.29 s2 5.94 vs 4.94 R2 53.7 15.1 Intercept:-0.21(0.554) Expertise:0.74(0.0382) Semantics:-1.57(3.01e-13) Syntax:1.11(1.91e-07) Semantics:Syntax:1.06(0.0117) Semantics:Expertise:0.30(0.16) Syntax:Expertise:0.62(0.00345) Fz-Cz:0.
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > f.py <<'E'
import sys,pickle,re; sys.path.insert(0,'entries/kuo-2024')
from pyerp import *
D,P,L=pickle.load(open('derived2.pkl','rb'));P=P.set_index("participant_id");good=P.index[P.data_usability=="good"]
F=list_files()
print("dup ids",[k for k,v in pd.Series([F[f'{s}/eeg/{s}_task-PY_eeg.fdt']["id"] for s in P.index]).value_counts().items() if v>1])
print(P.loc[good].gender.value_counts().to_dict(),P.age.min(),P.age.max(),P.loc[good].age.agg(["min","max"]).to_dict(),P.python_expertise.value_counts().to_dict())
# baseline and code emulation on 6 subjects, incl worst
for s in ["sub-001","sub-003","sub-026","sub-029","sub-053","sub-021"]:
  base=f"{s}/eeg/{s}_task-PY_eeg"
  m=scipy.io.loadmat(io.BytesIO(read(F,base+".set")),struct_as_record=False,squeeze_me=True)
  x=np.frombuffer(read(F,base+".fdt"),"<f4").reshape(m["trials"],m["pnts"],34).transpose(0,2,1).astype(float)
  t=m["times"];N=[c.labels for c in m["chanlocs"]]
  for nm,sel in {"<0":t<0,"<=0":t<=0,"-100..0":(t>=-100)&(t<=0),"all":t<9999}.items(): print(s,nm,"max|mean|",np.abs(x[...,sel].mean(-1)).max().round(4),end="; ")
  S=[q for q in D if q["sub"]==s][0]
  fl=np.array([e.flag for e in m["EVENTLIST"].eventinfo]);be=np.array([e.bepoch for e in m["EVENTLIST"].eventinfo])
  f=np.zeros(m["trials"],int);f[be[be>0]-1]=fl[be>0]
  rm=np.atleast_1d(m["reject"].rejmanual).astype(bool)
  cz=N.index("Cz");ey=[N.index(c) for c in EYES];cp=[N.index(c) for c in CENTROPARIETAL]
  def pp(ch,w,st,off=0):
    r=np.zeros((len(x),len(ch)))
    for a in range(off,x.shape[-1]-w+1,st): r=np.maximum(r,np.ptp(x[:,ch,a:a+w],axis=-1))
    return r.max(1)
  a=pp([cz],51,26)>100;b=pp(ey,51,26)>100;c=np.abs(x[:,cp]).max((1,2))>65
  print("\n  rejmanual n",rm.sum(),"flag>0",(f>0).sum(),"agree",((f>0)==rm).mean(),"emul",(a|b|c).sum(),"agree",((a|b|c)==rm).mean(),"bits: cz",((f&2)>0).sum(),a.sum(),"eye",((f&4)>0).sum(),b.sum(),"ext",((f&8)>0).sum(),c.sum(), "ext agree",(((f&8)>0)==c).mean())
# which definition yields 6.8?
rows=[]
for S in D:
  if S["sub"] not in set(good):continue
  T=S["trials"];ev=S["events"];al=ev[ev.bepoch>0]
  rows.append(dict(crit=(T.flag>0).mean(),rejm=T.stored_reject.mean(),all480=(al.flag>0).mean(),noeye=((T.flag&10)>0).mean(),ext=((T.flag&8)>0).mean(),cz=((T.flag&2)>0).mean(),eye=((T.flag&4)>0).mean()))
R=pd.DataFrame(rows);print((100*R.mean()).round(2).to_dict());print((100*R.median()).round(2).to_dict())
# duplicates by waveform correlation
W=np.array([S["wave"][:140].mean(0).ravel() for S in D]);C=np.corrcoef(W);np.fill_diagonal(C,0);print("max corr ERP",C.max())
W=np.array([S["wave"][:140,1].ravel() for S in D]);C=np.corrcoef(W);np.fill_diagonal(C,0);print("max corr trials",C.max())
# labels
for k,l in L.items():
  l=l.iloc[3:];it=[x.split(" ")[p-1] for x,p in zip(l.line,l.position)]
  g=l.assign(item=it,quoted=[('"' in i) or ("'" in i) for i in it],kw=[i in("if","in") for i in it])
  print(k,len(l),l.code.value_counts().sort_index().to_dict(),g.groupby("code")[["quoted","kw"]].mean().round(2).T.to_dict(),(l.n_items==[len(x.split(" ")) for x in l.line]).mean(),l.position.value_counts().to_dict(),l.n_items.unique())
E
v/bin/python f.py
```

```
dup ids []
{'Female': 23, 'Male': 21, 'Other': 1} 18 33 {'min': 18, 'max': 33} {'Expert': 36, 'Novice': 25}
sub-001 <0 max|mean| 3.9599; sub-001 <=0 max|mean| 0.0; sub-001 -100..0 max|mean| 3.3823; sub-001 all max|mean| 183.2813; 
  rejmanual n 13 flag>0 13 agree 1.0 emul 13 agree 1.0 bits: cz 0 0 eye 3 3 ext 10 10 ext agree 1.0
sub-003 <0 max|mean| 5.1952; sub-003 <=0 max|mean| 0.0; sub-003 -100..0 max|mean| 4.6788; sub-003 all max|mean| 204.4065; 
  rejmanual n 69 flag>0 69 agree 1.0 emul 68 agree 0.9979166666666667 bits: cz 5 5 eye 58 56 ext 27 27 ext agree 1.0
sub-026 <0 max|mean| 5.6813; sub-026 <=0 max|mean| 0.0; sub-026 -100..0 max|mean| 4.5596; sub-026 all max|mean| 1243.0604; 
  rejmanual n 121 flag>0 121 agree 1.0 emul 121 agree 1.0 bits: cz 35 34 eye 32 30 ext 121 121 ext agree 1.0
sub-029 <0 max|mean| 2.9893; sub-029 <=0 max|mean| 0.0; sub-029 -100..0 max|mean| 2.5484; sub-029 all max|mean| 127.8567; 
  rejmanual n 20 flag>0 20 agree 1.0 emul 20 agree 1.0 bits: cz 0 0 eye 3 3 ext 18 18 ext agree 1.0
sub-053 <0 max|mean| 288.0795; sub-053 <=0 max|mean| 0.0001; sub-053 -100..0 max|mean| 381.1148; sub-053 all max|mean| 16628.135; 
  rejmanual n 189 flag>0 189 agree 1.0 emul 177 agree 0.9625 bits: cz 1 0 eye 123 107 ext 105 105 ext agree 1.0
sub-021 <0 max|mean| 4.4735; sub-021 <=0 max|mean| 0.0; sub-021 -100..0 max|mean| 4.8606; sub-021 all max|mean| 552.0755; 
  rejmanual n 116 flag>0 116 agree 1.0 emul 115 agree 0.9979166666666667 bits: cz 0 0 eye 3 2 ext 113 113 ext agree 1.0
{'crit': 7.25, 'rejm': 7.25, 'all480': 7.75, 'noeye': 5.6, 'ext': 5.6, 'cz': 0.11, 'eye': 2.28}
{'crit': 5.0, 'rejm': 5.0, 'all480': 5.62, 'noeye': 3.75, 'ext': 3.75, 'cz': 0.0, 'eye': 0.62}
max corr ERP 0.8536482461073345
max corr trials 0.24578750580697595
1 160 {110: 20, 115: 20, 130: 40, 220: 20, 225: 20, 240: 20, 245: 20} {110: {'quoted': 0.0, 'kw': 0.0}, 115: {'quoted': 0.0, 'kw': 1.0}, 130: {'quoted': 0.0, 'kw': 0.0}, 220: {'quoted': 1.0, 'kw': 0.0}, 225: {'quoted': 0.0, 'kw'
[... 4 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/bdaae522ef3973c75fabf2d18ab8a08c/dataviz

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
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:9]+n['cells'][-5:]:
    print('-----',c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:1800])
E
grep -n "findings:" -A60 attempts/fouke-2025-01.yaml | head -90; ls schemas; python tools/entry.py --help; date -u
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
----- markdown {} 55a2264c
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

[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
for f in ("schemas/attempt.schema.json","schemas/entry.schema.json"):
    try: print(open(f).read()[:14000])
    except Exception as e: print(e)
E
ls -t attempts | head -3; grep -ln "openneuro" attempts/*.yaml | head -3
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
[... 508 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "categorical\|slot" /tmp/claude-1001/bundled-skills/2.1.354/bdaae522ef3973c75fabf2d18ab8a08c/dataviz/references/palette.md | head -20; tail -c +14000 schemas/attempt.schema.json | grep -n '"findings"' -A75 | tail -90; grep -n "notebook\|output" attempts/capurro-2026-01.yaml | tail -5; cat .gitignore | head -30; git status --short
python3 - <<'E'
p='entries/kuo-2024/pyerp.py'
s=open(p).read()
s=s.replace('''  settles them another way; that reading ("code") is computed too, and so is the one the authors'
  own flags give ("stored"), as saved in each .set file.
''','''  settles them another way: epochs beyond +/-65 uV at eight centroparietal electrodes, or with a range
  above 100 uV in a 200 ms window at Cz or at either eye electrode. The reading "authors" takes the
  flags that code left in each .set file; "recomputed" applies the code's rules again, as a check.
- Baseline: the samples up to and including time 0 (-101.6 to 0 ms), as the deposited epochs have it.
''')
s=s.replace('''    pre = (times >= -100) & (times < 0)
    stored_baseline = np.abs(x[..., times < 0].mean(-1)).max()
''','''    pre = times <= 0
    stored_baseline = np.abs(x[..., pre].mean(-1)).max()
''')
s=s.replace('''def _p2p(x, w):
    v = np.lib.stride_tricks.sliding_window_view(x, w, axis=-1)
''','''def _p2p(x, w, step=1):
    v = np.lib.stride_tricks.sliding_window_view(x, w, axis=-1)[..., ::step, :]
''')
s=s.replace('''    crit["eye_range"] = _p2p(x[:, eye], w).max(1)
''','''    k = int(round(0.1 * fs))  # the authors' window step of 100 ms
    crit["cz_range_100"], crit["eye_range_100"] = _p2p(x[:, cz], w, k), _p2p(x[:, eye], w, k).max(1)
''')
s=s.replace('reading == "stored"','reading == "authors"').replace('reading == "code"','reading == "recomputed"')
s=s.replace('(t.cz_range > 100) | (t.eye_range > 100)','(t.cz_range_100 > 100) | (t.eye_range_100 > 100)')
s=s.replace('import scipy.io\nimport scipy.stats as st','import scipy.io\nimport scipy.stats as st')
s=s.replace('''def list_files():''','''def snapshots():
    q = '{ dataset(id: "%s") { snapshots { tag created } } }' % DATASET
    return json.loads(_open("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode()))["data"]["dataset"]["snapshots"]


def list_files():''')
s=s.replace('''def least_residual(''','''def judge(f, term, expected, tol, alpha=0.05):
    """The claims file's effect rule: sign and p, then the tolerance."""
    r = f["table"].loc[term]
    if np.sign(r.est) != np.sign(expected) or r.p >= alpha:
        return "not_reproduced"
    return "reproduced" if abs(r.est - expected) <= tol else "partially_reproduced"


def absent(f, terms, alpha=0.05):
    """A claim of absence: reproduced when no term is significant."""
    return "reproduced" if (f["table"].loc[terms].p >= alpha).all() else "not_reproduced"


def least_residual(''')
open(p,'w').write(s)
E
cd $TMPDIR/w; v/bin/python - <<'E'
import sys,pickle; sys.path.insert(0,'entries/kuo-2024')
from pyerp import *
F=list_files();P=participants(F);L=stimulus_lists(F);D=load_all(F,P.participant_id)
for S in D:add_answers(S,L)
good=set(P[P.data_usability=="good"].participant_id);G=[S for S in D if S["sub"] in good]
a=np.concatenate([reject(S,"authors") for S in D]);b=np.concatenate([reject(S,"recomputed") for S in D]);print("agree",(a==b).mean(),(a!=b).sum(),len(a))
print("baseline",sorted(round(S["stored_baseline"],4) for S in D)[-5:])
for r in READINGS+["authors","recomputed"]:
  R=rejection_rates(D,r);print(r,(R["all"]>25).sum(),R.loc[list(good)].mean().round(2).to_dict())
A=amplitudes(G,"authors")
for w in WINDOWS:
  d=A[A.window==w];f=fit_lmm(d);print(w,f["s2"],f["F_electrode"]);print(f["table"].round(4).to_string());print("least s2",least_residual(d))
d=acceptability(G);f=fit_lmm(d,None,-1);print(f["table"].round(3).to_string(),f["s2"],least_residual(d,-1))
# check against statsmodels
import statsmodels.formula.api as smf
d=A[A.window=="P600"].copy();d["s"]=[ANOM[c][0]-.5 for c in d.cond];d["x"]=[ANOM[c][1]-.5 for c in d.cond]
P2=P.set_index("participant_id");g=(P2.python_expertise[sorted(good)]=="Expert").astype(float);z=(g-g.mean())/g.std(ddof=0);d["z"]=d["sub"].map(z)
m=smf.mixedlm("y~s*x+z+s:z+x:z+C(electrode)",d,groups=d["sub"]).fit(reml=True);print(m.params.round(4).to_dict(),m.bse.round(4).to_dict(),m.scale)
f=fit_lmm(d,z);print(f["table"].round(4),f["s2"],f["var_subject"])
E
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
21:  --series-1:       #257de0;   /* categorical slot 1 */
47:## Categorical palette
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
93:once, the second takes the next categorical slot's hue (orange), each as its own
127:is the same green as dark slot 6. On the light surface, warning and
130:deliberately distinct from the categorical slots so a status color never
134:(unsimulated Delta E >= 15), nine categorical-vs-status pairs per mode sit
136:slot-2 orange sits 5.2 from status-serious, and the success text
169:| Label inside a categorical or status fill | `#ffffff`, except `#0b0b0b` on yellow and warning | `#ffffff`, except `#0b0b0b` on warning |
227-                "enum": [
228-                  "dataset_changed",
229-                  "protocol_changed",
230-                  "claims_changed",
231-                  "reading",
232-                  "error",
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,62p /tmp/claude-1001/bundled-skills/2.1.354/bdaae522ef3973c75fabf2d18ab8a08c/dataviz/references/palette.md
cat > entries/kuo-2024/requirements.in <<'E'
matplotlib
numpy
pandas
scipy
E
cat > entries/kuo-2024/entry.yaml <<'E'
schema_version: 1
name: kuo-2024
type: reproduction
title: Brain responses of programmers to violations in Python code (Kuo & Prat 2024)
description: Tests the findings of Kuo and Prat (2024) on OpenNeuro ds004771, the EEG of 61 programmers
  reading lines of Python that are well-formed, implausible in meaning, invalid in syntax, or both. It
  recovers the Yes/No answers from the trigger codes, averages the event-related potentials under
  several readings of the artifact rules, and fits the paper's mixed models for acceptability and for
  the N400 and P600 windows. The Python test scores and English scores are not in the dataset, so the
  findings on expertise are blocked, with the Expert and Novice labels shown as a variant.
license: Apache-2.0
notebooks:
- path: reproduce_kuo_2024.ipynb
  title: Reproducing Kuo & Prat (2024) from OpenNeuro ds004771
  runtime_minutes: 2
helpers:
- pyerp.py
related:
- id: openneuro:ds004771/1.0.0
  relation: uses_data
- id: doi:10.1038/s41598-024-56090-6
  relation: reproduces
E
cat > $TMPDIR/w/build.py <<'PY'
import json,sys,os
exec(open(os.path.join(os.path.dirname(__file__),'text.py')).read())
C=[]
def md(s): C.append(("markdown",s.strip("\n"),[]))
def code(s,*t): C.append(("code",s.strip("\n"),list(t)))
def res(k): md(T.get(k,f"**Result: TODO {k}**"))
md(T["header"])
code('''
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as st

import pyerp as pe

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)

started = time.time()
print("snapshots of", pe.DATASET, ":", pe.snapshots(), "; read here:", pe.TAG)
files = pe.list_files()
people = pe.participants(files).set_index("participant_id")
lists = pe.stimulus_lists(files)
data = [pe.add_answers(S, lists) for S in pe.load_all(files, people.index)]
good = people.index[people.data_usability == "good"]
kept = [S for S in data if S["sub"] in set(good)]
print(f"{len(files)} files in the snapshot; loaded {len(data)} participants in {time.time() - started:.0f} s; "
      f"{len(kept)} are marked good")
''')
md("## Data check\n\nEach check of the description against the values is stated under its output.")
code('''
print("participants.tsv columns:", list(people.columns))
print("marked:", people.data_usability.value_counts().to_dict(), "; ages", int(people.age.min()), "to", int(people.age.max()))
print("the 45 marked good:", people.loc[good].gender.value_counts().to_dict(), people.loc[good].python_expertise.value_counts().to_dict())
print("\\nEpochs: sampling rate", {S["fs"] for S in data}, "Hz; time", {(round(S["times"][0], 1), round(S["times"][-1], 1)) for S in data},
      "ms; reference", {S["ref"].strip() for S in data}, "; channels", {len(S["names"]) for S in data})
print("largest pre-stimulus mean (-101.6 to 0 ms) of any epoch and channel:", round(max(S["stored_baseline"] for S in data), 4), "uV")
print("filters in the files' history:", {h.strip() for S in data for h in [S["history"].split("'Cutoff',")[1].split(",")[0]]})
n = pd.DataFrame({S["sub"]: {**S["trials"].cond.value_counts().to_dict(), "all": len(S["trials"]), "critical events": S["n_crit_events"],
     "list": S["list"], "matched to list": S["n_matched"], "next best list": sorted(S["matches"].values())[-2]} for S in data}).T
print("\\nLines of code per participant (160 designed), those with fewer:")
print(n[n["all"] < 160].to_string())
print("participants with exactly 40 epochs in each condition:", int((n[list(pe.CONDS)] == 40).all(axis=1).sum()), "of", len(n))
print("every critical code sequence matches one stimulus list in full:", bool((n["matched to list"] == n["all"]).all()),
      "; best match of another list:", int(n["next best list"].max()), "lines; lists used:", n["list"].value_counts().sort_index().to_dict())
q = pd.concat([L.iloc[3:] for L in lists.values()])
item = [line.split(" ")[p - 1] for line, p in zip(q.line, q.position)]
q = q.assign(quoted=['"' in i for i in item], keyword=[i in ("if", "in") for i in item])
print("\\nCritical item by trigger code, over the four lists (share in quotes, share that is `if` or `in`):")
print(q.groupby("code")[["quoted", "keyword"]].mean().join(q.groupby("code").size().rename("lines")).to_string())
ids = [files[f"{s}/eeg/{s}_task-PY_eeg.fdt"]["id"] for s in people.index]
w = np.corrcoef([S["wave"][:140, 1].ravel() for S in data]); np.fill_diagonal(w, 0)
print("\\nrecordings with the same checksum:", len(ids) - len(set(ids)), "; largest correlation of two participants' Cz epochs:", round(w.max(), 2))
''',"sanity")
md(T["check1"])
code('''
rt = np.concatenate([S["trials"].rt for S in kept])
print("Answers, final sample: lines", len(rt), "; unanswered", sum(int((S["trials"].answer == 0).sum()) for S in kept),
      "; presses between the critical item and the screen", sum(int(S["trials"].early_presses.sum()) for S in kept))
print("time from the screen to the answer, s: 1st percentile %.2f, median %.2f, 99th %.2f" % tuple(np.percentile(rt, [1, 50, 99])))
h, e = np.histogram(rt, [0, .05, .1, .15, .2, .25, .3, .4, .5, 1, 2, 5, 1000])
print("answers per bin (s):", {f"{a:g}-{b:g}": int(k) for a, b, k in zip(e[:-1], e[1:], h)})
print("lines where the first press after the last item (before the screen) gives another answer:",
      sum(int((S["trials"].answer != S["trials"].answer_any).sum()) for S in kept))
b = [(100 * (S["trials"].answer == 100)[S["trials"].cond == "WF"].mean() - 100 * (S["trials"].answer == 100)[S["trials"].cond == "SYN"].mean()) for S in kept]
print("Yes to well-formed minus Yes to syntactically invalid, per participant: positive in", sum(x > 0 for x in b), "of", len(b), "; median", round(np.median(b), 1), "points")
A = pe.amplitudes(kept, "authors")
print("\\nCondition averages, uV, authors' epochs (range over participants, conditions, electrodes):", A.groupby("window").y.agg(["min", "median", "max"]).round(2).to_dict("index"))
times = kept[0]["times"]
erp = {k: np.array([S["wave"][~pe.reject(S, "authors") & (S["trials"].cond == k).to_numpy()].mean(0) for S in kept]) for k in pe.CONDS}
d = (erp["SYN"] + erp["BOTH"] - erp["WF"] - erp["SEM"]).mean(1) / 2
t = d.mean(0) / (d.std(0, ddof=1) / np.sqrt(len(d)))
print("syntax effect (midline mean): largest |t| before 0 ms %.1f, at 0 to 200 ms %.1f; peak at %.0f ms (t = %.1f)"
      % (np.abs(t[times <= 0]).max(), np.abs(t[(times > 0) & (times < 200)]).max(), times[t.argmax()], t.max()))
''',"sanity")
md(T["check2"])
code('''
cz = pe.MIDLINE.index("Cz")
fig, axes = plt.subplots(1, 3, figsize=(12, 3.6), sharey=True)
style = {"WF": ("well-formed", "#2a78d6", "-"), "SEM": ("semantically implausible", "#2a78d6", "--"),
         "SYN": ("syntactically invalid", "#eb6834", "-"), "BOTH": ("doubly anomalous", "#eb6834", "--")}
lo, hi = 0, 0
for i, (ax, el) in enumerate(zip(axes, pe.MIDLINE)):
    for a, b in pe.WINDOWS.values():
        ax.axvspan(a + 2, b - 2, color="#f0efec", zorder=0)
    for k, (name, c, ls) in style.items():
        y = erp[k][:, i].mean(0)
        lo, hi = min(lo, y.min()), max(hi, y.max())
        ax.plot(times, y, color=c, ls=ls, lw=2, label=name)
    ax.axhline(0, color="#c3c2b7", lw=0.8); ax.axvline(0, color="#c3c2b7", lw=0.8)
    ax.set_title(el); ax.set_xlabel("time from the critical item (ms)"); ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("mean potential (uV), positive up")
axes[0].legend(frameon=False, fontsize=8, loc="upper left")
fig.suptitle("Grand averages, 45 participants, authors' epochs; N400 and P600 windows shaded", fontsize=10)
fig.tight_layout(); plt.show()
print(f"plotted values run from {lo:.2f} to {hi:.2f} uV; none is outside the axes")
''')
md(T["findings_intro"])
code('''
import io
import pandas as pd
import pyerp as pe

files = pe.list_files()
p = pd.read_csv(io.BytesIO(pe.read(files, "participants.tsv")), sep="\\t").dropna(how="all")
print("columns:", list(p.columns), "; python_expertise takes", p.python_expertise.unique().tolist())
print("files outside sub-*:", [f for f in files if not f.startswith("sub-")])
''',"finding-no-scores")
code('''
e = pd.read_csv(io.BytesIO(pe.read(files, "sub-001/eeg/sub-001_task-PY_events.tsv")), sep="\\t")
print(len(e), "rows for", 480, "epochs;", e.value.nunique(), "different labels such as", e.value.unique()[:3].tolist())
print("description of `value`:", pe.json.loads(pe.read(files, "task-PY_events.json"))["value"])
print("rows with a button code (100 or 200):", int(e.value.astype(str).str.contains(r"\\((?:100|200)\\)").sum()))
s = next(S for S in data if S["sub"] == "sub-001")
print("button codes in the .set file's EVENTLIST:", s["events"].code[s["events"].code.isin([100, 200])].value_counts().to_dict())
print("last onset in events.tsv: %.0f s; time between the first and last critical item in the recording: %.0f s" % (e.onset.max(), s["trials"].time.iloc[-1] - s["trials"].time.iloc[0]))
print(pe.read(files, "sub-001/eeg/sub-001_task-PY_channels.tsv").decode().splitlines()[:3], "...", pe.read(files, "sub-001/eeg/sub-001_task-PY_channels.tsv").decode().splitlines()[-2:])
''',"finding-events")
code('''
side = pe.json.loads(pe.read(files, "sub-001/eeg/sub-001_task-PY_eeg.json"))
print({k: side[k] for k in ("SamplingFrequency", "EOGChannelCount", "SoftwareFilters")})
print([x for x in data[0]["history"].splitlines() if "basicfilter" in x or "artmwppth" in x or "artextval" in x])
''',"finding-recording")
md("## The readings of the artifact rules\n\n"+T["readings"])
code('''
readings = pe.READINGS + ["authors", "recomputed"]
main = "authors"
rates = {r: pe.rejection_rates(data, r) for r in readings}
printed = {"all": 6.8, "WF": 7.5, "SEM": 6.4, "SYN": 6.9, "BOTH": 6.4}
same = np.concatenate([pe.reject(S, "authors") == pe.reject(S, "recomputed") for S in data])
print(f"authors' flags and the code's rules applied again agree on {same.sum()} of {len(same)} epochs")
rows = []
for r in readings:
    R = rates[r]; g = R.loc[good].mean()
    ok = {k: abs(g[k] - v) <= 0.1 * v for k, v in printed.items()}
    over, any_over = int((R["all"] > 25).sum()), int((R[list(pe.CONDS)] > 25).any(axis=1).sum())
    marked = set(R.index[R["all"] > 25]) == set(people.index[people.data_usability == "bad"])
    outcome = "reproduced" if all(ok.values()) and min(abs(over - 16), abs(any_over - 16)) <= 1.6 else "partially_reproduced" if ok["all"] else "not_reproduced"
    rows.append({"reading": r, "excluded (O6a)": over, "excluded (O6b)": any_over, "same 16 as marked": marked, **g.round(2),
                 "within 10%": "".join(k[0] if v else "-" for k, v in ok.items()), "sub-027": round(R["all"]["sub-027"], 1), "sub-029": round(R["all"]["sub-029"], 1), "outcome": outcome})
print("\\nMean percent of epochs rejected, 45 participants marked good (paper: 6.8, 7.5, 6.4, 6.9, 6.4; 16 excluded; 3.8 for the two with 159 and 158 lines)")
print(pd.DataFrame(rows).set_index("reading").to_string())
a = rates["authors"]["all"]
print("\\nauthors' flags: largest rate among the good %.1f%%, smallest among the bad %.1f%%; epochs left per condition, 45 good: %d to 40"
      % (a[good].max(), a.drop(good).min(), A.n_kept.min()))
''',"claim:artifact-rejection-rates")
res("artifact-rejection-rates")
md("## The models\n\n"+T["models"])
code('''
group = (people.python_expertise[good] == "Expert").astype(float)
stand_in = (group - group.mean()) / group.std(ddof=0)  # NOT the paper's score: the Expert/Novice label

fits = {}
for r in readings:
    for measure in ("mean", "peak"):
        a = pe.amplitudes(kept, r, measure)
        for w in pe.WINDOWS:
            fits[r, measure, w] = pe.fit_lmm(a[a.window == w], stand_in)
fits_none = {w: pe.fit_lmm(A[A.window == w]) for w in pe.WINDOWS}

accept = {}
for den in ("presented", "answered"):                                  # O4
    for ex in [None] + readings:                                       # O5
        accept["answer", den, ex] = pe.acceptability(kept, "answer", den, ex)
accept["answer_any", "presented", None] = pe.acceptability(kept, "answer_any")
afits = {k: pe.fit_lmm(v, stand_in, sign=-1) for k, v in accept.items()}
amain = ("answer", "presented", None)
afit_none = pe.fit_lmm(accept[amain], sign=-1)

show = lambda f: print(f["table"].drop(index="Intercept" if False else []).round(4).to_string(), "\\nresidual variance %.2f on %d df, subject variance %.2f" % (f["s2"], f["dfw"], f["var_subject"]))
for w in pe.WINDOWS:
    print(f"\\n{w} window, authors' epochs, mean amplitude, expertise label standing in:"); show(fits[main, "mean", w])
print("\\nAcceptability, all lines:"); show(afits[amain])
print("mean % Yes per condition:", accept[amain].groupby("cond").y.mean().round(1).to_dict())

def by_reading(w, terms, judge):
    """One row per reading: estimates, p-values and the outcome the criterion gives."""
    out = {}
    for m in ("mean", "peak"):
        for r in [main] + [x for x in readings if x != main]:
            f = fits[r, m, w]
            out[f"{m}, {r}"] = {**{f"{t} {c}": f["table"].loc[t, c] for t in terms for c in ("est", "p")}, "outcome": judge(f)}
    t = pd.DataFrame(out).T
    for c in t.columns[:-1]:
        t[c] = t[c].map(lambda v: f"{v:.3g}" if c.endswith(" p") else f"{v:.3f}")
    print(t.to_string())
    print("\\noutcomes, mean amplitude:", t.outcome[t.index.str.startswith("mean")].value_counts().to_dict(), "; peak:", t.outcome[t.index.str.startswith("peak")].value_counts().to_dict())

def without_scores(d, full, none, terms, sign=1):
    """How the test depends on the missing scores: no expertise terms, the label, and the least residual any scores could leave."""
    s2, df = pe.least_residual(d, sign)
    for t in terms:
        a, b = none["table"].loc[t], full["table"].loc[t]
        se = a.se * np.sqrt(s2 / none["s2"])
        print(f"{t}: estimate {a.est:.3f} whatever the scores; p = {a.p:.3g} without expertise terms, {b.p:.3g} with the label; "
              f"no scores could give a p below {2 * st.t.sf(abs(a.est) / se, df):.2g}")

def per_person(w, fun, name):
    v = A[A.window == w].groupby(["sub", "cond"]).y.mean().unstack()
    x = fun(v)
    print(f"{name}, per participant: median {x.median():.2f}, in the direction of the mean in {int((np.sign(x) == np.sign(x.mean())).sum())} of {len(x)}")
''')
code('''
import warnings
# The closed form used here against scipy's numerical optimum of the REML criterion, P600 window
from scipy.optimize import minimize
f = fits[main, "mean", "P600"]
d = f["d"]; x = d["sub"].map(stand_in).to_numpy()
X = np.column_stack([np.ones(len(d)), x, f["W"]]); y = d.y.to_numpy()
def reml(q):
    vs, s2 = np.exp(q); n = d["sub"].nunique(); m = len(d) // n
    Vi = np.kron(np.eye(n), (np.eye(m) - vs / (s2 + m * vs)) / s2)
    ld = n * ((m - 1) * np.log(s2) + np.log(s2 + m * vs))
    XV = X.T @ Vi; M = XV @ X; b = np.linalg.solve(M, XV @ y); r = y - X @ b
    return ld + np.linalg.slogdet(M)[1] + r @ Vi @ r
o = minimize(reml, [0, 0], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-9))
print("REML by optimisation: subject %.4f, residual %.4f; closed form: %.4f, %.4f" % (*np.exp(o.x), f["var_subject"], f["s2"]))
''',"sanity")
claim=lambda k,q: md(f"## {k}\n\n> {q}\n\n{T.get('m_'+k,'')}")
Q=T["Q"]
for k,t,v in (("fig2-acceptability-semantics","Semantics","11.66, 5.27"),("fig2-acceptability-syntax","Syntax","50.67, 5.27")):
    claim(k,Q[k])
    c0={"Semantics":'[["WF", "SYN"]].mean(axis=1) - v[["SEM", "BOTH"]]',"Syntax":'[["WF", "SEM"]].mean(axis=1) - v[["SYN", "BOTH"]]'}[t]
    code(f'''
for k, f in afits.items():
    r = f["table"].loc["{t}"]
    print(f"{{k[0]:10s}} {{k[1]:9s}} rejected epochs left out: {{str(k[2]):12s}} {{r.est:.2f}} [{{r.lo:.2f}}, {{r.hi:.2f}}], p = {{r.p:.2g}}, {{pe.judge(f, '{t}', {v})}}")
without_scores(accept[amain], afits[amain], afit_none, ["{t}"], sign=-1)
v = accept[amain].pivot(index="sub", columns="cond", values="y")
x = v{c0}.mean(axis=1)
print(f"per participant: median {{x.median():.1f}} points, positive in {{int((x > 0).sum())}} of {{len(x)}}")
''',"claim:"+k); res(k)
def erpclaim(k,w,terms,judge,fun,name):
    claim(k,Q[k])
    code(f'''
by_reading("{w}", {terms}, lambda f: {judge})
without_scores(A[A.window == "{w}"], fits[main, "mean", "{w}"], fits_none["{w}"], {terms})
per_person("{w}", lambda v: {fun}, "{name}")
''',"claim:"+k); res(k)
semf='(v["SEM"] + v["BOTH"] - v["WF"] - v["SYN"]) / 2'; synf='(v["SYN"] + v["BOTH"] - v["WF"] - v["SEM"]) / 2'; intf='v["BOTH"] - v["SYN"] - v["SEM"] + v["WF"]'
erpclaim("fig3a-n400-semantics","N400",["Semantics"],'pe.judge(f, "Semantics", -1.71, 0.40)',semf,"implausible minus plausible")
erpclaim("fig3b-n400-syntax","N400",["Syntax"],'pe.judge(f, "Syntax", 1.40, 0.39)',synf,"invalid minus valid")
erpclaim("n400-no-semantics-by-syntax","N400",["Semantics:Syntax"],'pe.absent(f, ["Semantics:Syntax"])',intf,"interaction")
claim("n400-electrode",Q["n400-electrode"])
code('''
def judge_n400(f):
    o = pe.judge(f, "Cz-Pz", -1.18, 0.48)
    return o if f["p_electrode"] < 0.05 else "not_reproduced"
by_reading("N400", ["Cz-Pz", "Fz-Cz"], judge_n400)
f = fits[main, "mean", "N400"]
print("F test of Electrode, authors' epochs: F(2, %d) = %.2f, p = %.2g; largest p over all readings %.2g" % (f["dfw"], f["F_electrode"], f["p_electrode"], max(fits[r, m, "N400"]["p_electrode"] for r in readings for m in ("mean", "peak"))))
without_scores(A[A.window == "N400"], f, fits_none["N400"], ["Cz-Pz", "Fz-Cz"])
e = A[A.window == "N400"].groupby(["sub", "electrode"]).y.mean().unstack()
print("mean per electrode:", e.mean().round(2).to_dict(), "; Cz below Pz in", int((e.Cz < e.Pz).sum()), "of", len(e))
''',"claim:n400-electrode"); res("n400-electrode")
erpclaim("fig3b-p600-syntax","P600",["Syntax"],'pe.judge(f, "Syntax", 2.97, 0.39)',synf,"invalid minus valid")
erpclaim("p600-no-semantics","P600",["Semantics","Semantics:Syntax"],'pe.absent(f, ["Semantics", "Semantics:Syntax"])',semf,"implausible minus plausible")
claim("p600-electrode-differences",Q["p600-electrode-differences"])
code('''
def judge_p600(f):
    a, b = f["table"].loc["Fz-Cz"], f["table"].loc["Cz-Pz"]
    if f["p_electrode"] >= 0.05 or np.sign(a.est) != np.sign(b.est):
        return "not_reproduced"
    ok = a.p < 0.05 and b.p < 0.05 and abs(abs(a.est) - 0.62) <= 0.48 and abs(abs(b.est) - 1.50) <= 0.49
    return ("reproduced" if ok else "partially_reproduced") + (" (a) Fz > Cz > Pz" if a.est > 0 else " (b) Pz > Cz > Fz")
by_reading("P600", ["Fz-Cz", "Cz-Pz"], judge_p600)
f = fits[main, "mean", "P600"]
print("F test of Electrode, authors' epochs: F(2, %d) = %.2f, p = %.2g; largest p over all readings %.2g" % (f["dfw"], f["F_electrode"], f["p_electrode"], max(fits[r, m, "P600"]["p_electrode"] for r in readings for m in ("mean", "peak"))))
without_scores(A[A.window == "P600"], f, fits_none["P600"], ["Fz-Cz", "Cz-Pz"])
e = A[A.window == "P600"].groupby(["sub", "electrode"]).y.mean().unstack()
print("mean per electrode:", e.mean().round(2).to_dict(), "; Fz below Cz in", int((e.Fz < e.Cz).sum()), ", Cz below Pz in", int((e.Cz < e.Pz).sum()), "of", len(e))
''',"claim:p600-electrode-differences"); res("p600-electrode-differences")
md("## The blocked claims, with the Expert and Novice labels in place of the scores\n\n"+T["blocked"])
code('''
print("counts among the 45:", people.python_expertise[good].value_counts().to_dict(), "(paper: 27 experts, 18 novices)")
share = group.mean()
cut = st.norm.ppf(1 - share)
shrink = st.norm.pdf(cut) / np.sqrt(share * (1 - share))
print(f"\\nIf the scores were normal and cut at this share, effects per SD of the label would be {shrink:.2f} of those per SD of the score")
rows = []
def row(what, f, term, printed, p_printed):
    r = f["table"].loc[term]
    rows.append({"effect": what, "with the label": f"{r.est:.2f}", "p": f"{r.p:.3g}", "paper, with the score": printed, "paper p": p_printed, "paper x shrink": f"{printed * shrink:.2f}"})
n4, p6, ac = fits[main, "mean", "N400"], fits[main, "mean", "P600"], afits[amain]
row("acceptability, Expertise", ac, "Expertise", -0.96, "0.628")
row("acceptability, Semantics:Expertise", ac, "Semantics:Expertise", -5.30, "0.051")
row("acceptability, Syntax:Expertise", ac, "Syntax:Expertise", 22.81, "<0.001")
row("N400, Semantics:Expertise", n4, "Semantics:Expertise", 0.03, "0.887")
row("N400, Syntax:Expertise", n4, "Syntax:Expertise", 0.45, "0.025")
row("P600, Expertise", p6, "Expertise", 0.83, "0.005")
row("P600, Semantics:Expertise", p6, "Semantics:Expertise", -0.02, "0.907")
row("P600, Syntax:Expertise", p6, "Syntax:Expertise", 1.04, "<0.001")
print(pd.DataFrame(rows).to_string(index=False))
r = ac["table"].loc["Semantics:Syntax"]
print(f"\\nacceptability, Semantics:Syntax (needs no scores): {r.est:.2f}, p = {r.p:.3g} (paper 1.87, 0.728)")
print("\\nVariance explained with the label, conditional and marginal R2 (paper):")
for name, f, p in (("acceptability", ac, "73.70, 66.30"), ("N400", n4, "59.93, 13.14"), ("P600", p6, "56.76, 31.87")):
    print(f"  {name}: {f['r2c']:.1f}, {f['r2m']:.1f} ({p})")
print("\\nRange over the artifact readings, mean amplitude:")
for w, t in (("N400", "Semantics:Expertise"), ("N400", "Syntax:Expertise"), ("P600", "Expertise"), ("P600", "Semantics:Expertise"), ("P600", "Syntax:Expertise")):
    v = pd.DataFrame([fits[r, "mean", w]["table"].loc[t] for r in readings])
    print(f"  {w} {t}: {v.est.min():.2f} to {v.est.max():.2f}, p {v.p.min():.2g} to {v.p.max():.2g}")
print(f"\\nnotebook time so far: {time.time() - started:.0f} s")
''',"variant-expertise-label")
md(T["blocked_after"])
md(T["summary"])
nb={"cells":[],"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}},"nbformat":4,"nbformat_minor":5}
for i,(t,s,tg) in enumerate(C):
    c={"cell_type":t,"id":f"c{i:03d}","metadata":({"tags":tg} if tg else {}),"source":s.splitlines(True)}
    if t=="code": c.update(execution_count=None,outputs=[])
    nb["cells"].append(c)
json.dump(nb,open("entries/kuo-2024/reproduce_kuo_2024.ipynb","w"),indent=1,ensure_ascii=False)
open("entries/kuo-2024/reproduce_kuo_2024.ipynb","a").write("\n")
PY
cat > $TMPDIR/w/text.py <<'E'
import collections
T=collections.defaultdict(lambda:"TODO"); T["Q"]=collections.defaultdict(lambda:"q")
E
python3 $TMPDIR/w/build.py && python tools/entry.py lock entries/kuo-2024 2>&1 | tail -3
cat > $TMPDIR/w/dump.py <<'E'
import json,sys
for c in json.load(open('executed/kuo-2024/reproduce_kuo_2024.ipynb'))['cells']:
    if c['cell_type']=='code':
        print('#####',c['metadata'].get('tags'))
        for o in c['outputs']:
            print(''.join(o.get('text',[])) or ''.join(o.get('traceback',[]))[-1500:] or list(o.get('data',{})))
E
python tools/entry.py run entries/kuo-2024 2>&1 | tail -15; python3 $TMPDIR/w/dump.py > $TMPDIR/w/out.txt; head -c 27000 $TMPDIR/w/out.txt
```

**Agent calls Bash**

```bash
tail -c +27000 $TMPDIR/w/out.txt
```

```
OS-dark; `:where()` keeps the media block below the toggle scope).

## Categorical palette

Both modes are selected. The dark column is the same eight hues stepped for the
dark surface, not a separate palette:

| Slot | Hue | Light | Dark |
|------|-----|-------|------|
| 1 | blue | `#257de0` | `#338ced` |
| 2 | orange | `#f47230` | `#e76624` |
| 3 | aqua | `#00b894` | `#00a888` |
| 4 | yellow | `#f2a600` | `#d28e05` |
| 5 | magenta | `#ee7fac` | `#e24d8b` |
| 6 | green | `#008a17` | `#0aac23` |
| 7 | violet | `#6a4ce2` | `#9887ef` |
| 8 | red | `#ec4647` | `#eb6263` |

wrote kuo-2024/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-kuo-2024 in executed/kuo-2024/.venv/share/jupyter/kernels/registry-kuo-2024
[... 360 more lines not kept]
```

```
reproduced (b) Pz > Cz > Fz
mean, O1a/O2b/O7b    -0.687  0.00597    -1.479  5.28e-09            reproduced (b) Pz > Cz > Fz
mean, O1b/O2a/O7a    -0.762  0.00212    -1.419  1.54e-08            reproduced (b) Pz > Cz > Fz
mean, O1b/O2a/O7b    -0.762  0.00212    -1.419  1.54e-08            reproduced (b) Pz > Cz > Fz
mean, O1b/O2b/O7a    -0.762  0.00225    -1.427  1.59e-08            reproduced (b) Pz > Cz > Fz
mean, O1b/O2b/O7b    -0.762  0.00225    -1.427  1.59e-08            reproduced (b) Pz > Cz > Fz
mean, recomputed     -0.621   0.0111    -1.507  1.27e-09            reproduced (b) Pz > Cz > Fz
peak, authors        -0.503   0.0519    -1.627  6.27e-10  partially_reproduced (b) Pz > Cz > Fz
peak, O1a/O2a/O7a    -0.605   0.0257    -1.547  1.86e-08            reproduced (b) Pz > Cz > Fz
peak, O1a/O2a/O7b    -0.605   0.0257    -1.547  1.86e-08            reproduced (b) Pz > Cz > Fz
peak, O1a/O2b/O7a    -0.654   0.0119    -1.585  1.92e-09            reproduced (b) Pz > Cz > Fz
peak, O1a/O2b/O7b    -0.654   0.0119    -1.585  1.92e-09            reproduced (b) Pz > Cz > Fz
peak, O1b/O2a/O7a    -0.711  0.00589    -1.586  1.44e-09            reproduced (b) Pz > Cz > Fz
peak, O1b/O2a/O7b    -0.711  0.00589    -1.586  1.44e-09            reproduced (b) Pz > Cz > Fz
peak, O1b/O2b/O7a    -0.723  0.00535    -1.598  1.31e-09            reproduced (b) Pz > Cz > Fz
peak, O1b/O2b/O7b    -0.723  0.00535    -1.598  1.31e-09            reproduced (b) Pz > Cz > Fz
peak, recomputed     -0.499   0.0508    -1.636  3.28e-10  partially_reproduced (b) Pz > Cz > Fz

outcomes, mean amplitude: {'reproduced (b) Pz > Cz > Fz': 10} ; peak: {'reproduced (b) Pz > Cz > Fz': 8, 'partially_reproduced (b) Pz > Cz > Fz': 2}
F test of Electrode, authors' epochs: F(2, 488) = 39.16, p = 1.7e-16; largest p over all readings 2e-14
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w
sed -i 's/#2a78d6/#257de0/g; s/#eb6834/#f47230/g' build.py
python3 - <<'E'
p='build.py';s=open(p).read()
s=s.replace('''"".join(k[0] if v else "-" for k, v in ok.items())''','''" ".join(k for k, v in ok.items() if v)''')
s=s.replace('''md("## Data check''','''code(\'\'\'
print("Checksums (the snapshot's `id`) of the files read:")
for name in ["participants.tsv", "task-PY_events.json"] + [f"stimuli/Stimuli_v4_List{k}.txt" for k in range(1, 5)]:
    print(" ", name, files[name]["id"])
for s in people.index:
    print(" ", s, *(files[f"{s}/eeg/{s}_task-PY_eeg.{x}"]["id"] for x in ("set", "fdt")))
\'\'\')
md("## Data check''',1)
s=s.replace('import warnings\n# The closed','# The closed').replace('drop(index="Intercept" if False else []).','')
open(p,'w').write(s)
import yaml
c=yaml.safe_load(open('claims/kuo-2024.yaml'))
json_q={x['id']:' '.join(x['statement'].split()) for x in c['claims']}
import json;json.dump(json_q,open('q.json','w'))
E
cat > text.py <<'E'
import collections,json,os
T=collections.defaultdict(lambda:"")
T["Q"]=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"q.json")))
T["header"]='''
# Reproducing Kuo & Prat (2024) from OpenNeuro ds004771

**Paper.** Kuo C-H, Prat CS (2024). Computer programmers show distinct, expertise-dependent brain
responses to violations in form and meaning when reading code. *Scientific Reports*.
[doi:10.1038/s41598-024-56090-6](https://doi.org/10.1038/s41598-024-56090-6). The claims file was written
from the published article (PMC10914777) and its Supplementary Information.

**Dataset.** [OpenNeuro ds004771](https://openneuro.org/datasets/ds004771/versions/1.0.0), snapshot 1.0.0,
[doi:10.18112/openneuro.ds004771.v1.0.0](https://doi.org/10.18112/openneuro.ds004771.v1.0.0). The paper cites
the dataset without a version. Snapshot 1.0.0 is the only one published (listed below).

**What the dataset holds.** The epoched EEG of 61 participants, their stimulus lists, the authors'
processing code, and in each `.set` file the trigger codes of the whole recording and the authors' artifact
flags. It does not hold the Python knowledge test scores (only the labels Expert and Novice) or the English
scores.

**What the authors' code settles.** The paper links no code, but the dataset's README says its `code/`
folder "was used for processing the EEG data". It measures the mean voltage over each window (open reading
O3). For the artifact rules it disagrees with the text of the Methods (O1, O2); see the readings below.

No random numbers are drawn in this notebook.

| Claim | Status |
|---|---|
| artifact-rejection-rates | tested |
| fig2-acceptability-semantics, fig2-acceptability-syntax | tested |
| fig3a-n400-semantics, fig3b-n400-syntax, n400-no-semantics-by-syntax, n400-electrode | tested |
| fig3b-p600-syntax, p600-no-semantics, p600-electrode-differences | tested |
| python-test-scores, model-explained-variance | blocked: no test scores |
| fig2-acceptability-syntax-by-expertise, fig2-acceptability-semantics-by-expertise, acceptability-other-effects-absent | blocked: no test scores |
| p600-expertise, fig4-p600-syntax-by-expertise, p600-no-semantics-by-expertise | blocked: no test scores |
| n400-syntax-by-expertise, n400-semantics-independent-of-expertise | blocked: no test scores |
| english-proficiency-no-better-fit, english-models-expertise-effects | blocked: no test or English scores |
'''
T["check1"]='''
The 45 participants marked good are 23 female, 21 male and 1 other, with 27 experts and 18 novices, as the
paper reports. Two of them have 159 and 158 lines (sub-027, sub-029), also as reported. Every participant's
sequence of critical codes matches one of the four stimulus lists in full and no other beyond 41 lines, so
the trigger codes are in the right order. In the lists, codes 220 and 240 mark items in quotes, 115 marks
the keywords `if` and `in`, and 225 and 245 mark other words in a keyword's place, which is the design the
Methods describe. No recording is deposited twice.

The recordings are at 256 Hz and band-passed from 0.1 to 30 Hz, where the Methods state 200 Hz and 0.01 to
30 Hz. The lost band below 0.1 Hz cannot be restored, so the data are used as they are. The epochs are
already referenced to both mastoids (M1 M2) and have a zero mean from -101.6 to 0 ms.
'''
T["check2"]='''
The answers are the trigger codes 100 (Yes) and 200 (No) that `stimuli/PYerp2.sce` sends for the mouse
buttons. The files do not say which presses answer the Yes/No screen, so its onset is computed from the item
timings in that script. Few answers come in the first 0.2 s after the computed onset and many just after,
as expected if the onset is right. Participants also pressed before the screen; those presses are not
answers, and counting them changes 19 of 7197 lines. That Yes means 100 is consistent with the data: 42 of
45 participants say Yes more often to well-formed than to syntactically invalid code.

Amplitudes are microvolts in size. The syntax effect is absent before the critical item and in the first
200 ms and large later, so epochs, codes and the time axis agree.
'''
T["findings_intro"]='''
## Problems in the files

Each cell shows one problem recorded in the attempt.
'''
T["readings"]='''
The Methods reject an epoch when Cz "changes within a sliding 200 ms window" by more than 100 uV, or on
"voltage steps more extreme than - 65 uV or 65 uV within any electrode". The claims file names these open
readings: O1, (a) any sample beyond 65 uV or (b) a step between the halves of a 200 ms window; O2, (a) scalp
and eye electrodes or (b) scalp only; O7, (a) the range in the window or (b) its first against its last
sample. All eight combinations are run.

The dataset's `ProcessSessionERP_Python.m` does something else: any sample beyond 65 uV at eight
centroparietal electrodes (C3, Cz, C4, CP1, CP2, P3, Pz, P4), or a range above 100 uV in a 200 ms window at Cz
or at either eye electrode. Its flags are saved in the files. They are the reading "authors"; "recomputed"
applies the same rules again here, from the script's settings.

**Assumption.** Where readings disagree on an outcome, the reading "authors" is adopted: those flags are what
the authors' own processing left in the files, they alone exclude exactly the 16 participants marked bad, and
they give both short recordings the 3.8% the Methods print. The amplitude is the mean over the window, as in
the authors' `PlotGrandAverages_Python.m`; the peak (O3b) is shown as well.
'''
T["artifact-rejection-rates"]='''
**Result: partially reproduced.** Of the claims file's readings, a step above 65 uV at any scalp or eye
electrode (O1b/O2a) gives a mean rate of 6.40%, within tolerance of 6.8%, but 6.50% for well-formed code
(paper 7.5%) and 11 or 10 participants over the limit under O6a, not 16. Reading the rule as any sample beyond 65 uV at any
electrode (O1a) rejects 25% to 26% of epochs and puts 36 participants over the limit, so the Methods' words
cannot be read that way. The authors' flags exclude exactly the 16 participants marked bad and give 3.8% for
both short recordings, but their mean rates are 7.25% overall and 8.00, 7.23, 7.11 and 6.67% by condition; the
rate for implausible code is outside 10% of the printed 6.4%. The rules of the authors' code applied again
agree with their flags on 9677 of 9737 epochs and bring all five rates within tolerance, with 14 (O6a) or 18
(O6b) participants excluded. Every reading that comes close is partial.
'''
T["models"]='''
The models are those of the claims file's header. The Python test scores are missing, so the Expert and
Novice label, z-transformed, stands in for Expertise in the fits below. In a balanced design the estimates of
Semantics, Syntax, their interaction and Electrode are the same whatever participant score is in the model;
only their standard errors depend on it, through the residual. Each section therefore gives the p-value with
the label, without any expertise term, and a lower bound over every possible set of scores.

With one value per cell and a random intercept, the REML fit has a closed form, with Satterthwaite degrees of
freedom equal to those of the strata (488, 130 and 43, as the paper prints). The cell after the fits checks it
against a numerical REML fit.
'''
T["fig2-acceptability-semantics"]='''
**Result: reproduced.** Plausible code is accepted 11.93 points more often than implausible code (95% CI 6.27
to 17.60, p = 5.6e-05; paper 11.66, tolerance 5.27). The readings of O4 and O5 give 11.71 to 12.31, all
reproduced. No line is unanswered, so O4 makes no difference. The estimate does not depend on the missing
scores, and p is 0.00052 with no expertise term in the model. The effect is uneven: the median participant
shows 3.8 points, and 32 of 45 are positive.
'''
T["fig2-acceptability-syntax"]='''
**Result: reproduced.** Valid code is accepted 50.84 points more often than invalid code (95% CI 45.17 to
56.51, p = 1.5e-36; paper 50.67, tolerance 5.27). The readings of O4 and O5 give 50.70 to 52.56, all reproduced.
The effect is positive in 43 of 45 participants.
'''
T["fig3a-n400-semantics"]='''
**Result: reproduced.** Implausible code is more negative by 1.71 uV in the N400 window (estimate -1.714,
p = 9.4e-17; paper -1.71, tolerance 0.40). All 20 combinations of artifact reading and amplitude measure
reproduce it (-1.57 to -1.96 uV). The difference is negative in 33 of 45 participants.
'''
T["fig3b-n400-syntax"]='''
**Result: reproduced.** Invalid code is more positive by 1.40 uV in the N400 window (p = 6.5e-12; paper 1.40,
tolerance 0.39). All 20 combinations reproduce it (1.07 to 1.56 uV). The difference is positive in 35 of 45
participants.
'''
T["n400-no-semantics-by-syntax"]='''
**Result: reproduced, resting on an assumption.** With the authors' epochs and the window mean the interaction
is 0.635 uV, p = 0.111 (paper 0.64, p = 0.112). The outcome depends on the artifact reading: rejecting any
sample beyond 65 uV at any electrode (O1a) gives 0.92 to 0.99 uV with p = 0.018 to 0.024, but that reading
rejects a quarter of the epochs and contradicts the paper's own rates. With the peak in place of the mean, p is
0.044 for the authors' epochs. The authors' epochs and the mean are adopted because they are the authors' own
processing. The missing scores could at the extreme bring p down to 0.04; without expertise terms it is 0.114.
'''
T["n400-electrode"]='''
**Result: reproduced.** Electrodes differ (F(2, 488) = 12.57, p = 4.7e-06), and Cz is more negative than Pz by
1.18 uV (estimate -1.178, p = 1.8e-06; paper -1.18, tolerance 0.48). All 20 combinations reproduce it. Fz and Cz
do not differ (0.308 uV, p = 0.206; paper 0.31, p = 0.208). Cz is below Pz in 34 of 45 participants.
'''
T["fig3b-p600-syntax"]='''
**Result: reproduced.** Invalid code is more positive by 2.97 uV in the P600 window (p = 4e-41; paper 2.97,
tolerance 0.39). All 20 combinations reproduce it (2.59 to 2.99 uV). The difference is positive in 41 of 45
participants.
'''
T["p600-no-semantics"]='''
**Result: reproduced, resting on an assumption.** With the authors' epochs and the window mean, Semantics is
-0.061 uV (p = 0.761; paper -0.06, 0.761) and Semantics by Syntax -0.685 uV (p = 0.089; paper -0.69, 0.088).
Every artifact reading agrees when the amplitude is the mean. With the peak, two of the ten readings
(O1b/O2b) make the interaction significant (p = 0.033). The mean is adopted because the authors' code computes
it. The interaction is close to the threshold, and the missing scores could at the extreme bring its p down
to 0.016; without expertise terms it is 0.096.
'''
T["p600-electrode-differences"]='''
**Result: reproduced, resting on an assumption, in the order of Table S8 (reading b): Pz > Cz > Fz.** Electrodes
differ (F(2, 488) = 39.16, p = 1.7e-16). Cz is above Fz by 0.62 uV (p = 0.012; paper 0.62) and Pz above Cz by 1.50
uV (p = 2.5e-09; paper 1.50). The sentence in the paper's text, which has the frontal electrode most positive,
has the order reversed: the means are 1.15 (Fz), 1.78 (Cz) and 3.27 uV (Pz), and every reading gives this order.
The mean amplitude gives reproduced under all ten artifact readings. The peak gives partially reproduced for the
authors' epochs (Fz against Cz, p = 0.052) and for the recomputed ones. The mean is adopted because the authors'
code computes it.
'''
T["blocked"]='''
Eleven claims need each participant's Python test score or English score. `participants.tsv` has neither, no
other file holds them, the supplement gives only their means and SDs, and a web search found no other deposit.
The README offers the original statistics files on request. Their criteria compare estimates per SD of the
score, or tests on it, so these claims are blocked as `data_missing`.

The label Expert or Novice is a coarser version of the score (75% or more against less). The cell below puts it
in the score's place. It decides no outcome: an effect per SD of a two-valued label is another quantity, and a
missing effect of the label does not show a missing effect of the score.
'''
T["blocked_after"]='''
With the label, the effects the paper reports for the score go the same way: acceptance of invalid code against
valid code (19.68 points per SD of the label, p = 2.4e-10), the P600 effect of syntax (0.88 uV, p = 1.5e-05),
the P600 main effect (0.84 uV, p = 0.0047) and the N400 effect of syntax (0.51 uV, p = 0.010). The effects the
paper reports as absent are not significant with the label in the main analysis, but two are close: Semantics
by Expertise has p = 0.088 in the N400 window and 0.050 in the P600 window, where the paper has 0.887 and 0.907.
One artifact reading takes the second to p = 0.048. The scores are needed to say whether this is a property of
the split at 75%.
'''
T["summary"]='''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

| Claim | Outcome |
|---|---|
| artifact-rejection-rates | partially reproduced |
| fig2-acceptability-semantics | reproduced |
| fig2-acceptability-syntax | reproduced |
| fig3a-n400-semantics | reproduced |
| fig3b-n400-syntax | reproduced |
| n400-no-semantics-by-syntax | reproduced (assumption: authors' epochs, window mean) |
| n400-electrode | reproduced |
| fig3b-p600-syntax | reproduced |
| p600-no-semantics | reproduced (assumption: window mean) |
| p600-electrode-differences | reproduced, in the order of Table S8 (assumption: window mean) |
| python-test-scores, model-explained-variance, acceptability-other-effects-absent | blocked: data missing |
| fig2-acceptability-syntax-by-expertise, fig2-acceptability-semantics-by-expertise | blocked: data missing |
| p600-expertise, fig4-p600-syntax-by-expertise, p600-no-semantics-by-expertise | blocked: data missing |
| n400-syntax-by-expertise, n400-semantics-independent-of-expertise | blocked: data missing |
| english-proficiency-no-better-fit, english-models-expertise-effects | blocked: data missing |

**How the analysis differs from the paper's.** The Expert and Novice label stands in for the test score in the
models; it does not change the estimates tested. The data are at 256 Hz and filtered from 0.1 Hz, as deposited.
The artifact rules are run under every reading of the text and with the authors' own flags, which are adopted.
The Yes/No answers are recovered from trigger codes with the timing of the stimulus script.

**What was found about the dataset.**

- The Python test scores and the English scores are missing, so the paper's findings on expertise cannot be
  tested.
- `events.tsv` labels events with undocumented bin strings, repeats events shared by overlapping epochs, gives
  onsets on the time axis of the joined epochs, and leaves out the answers, which are only in the `.set` files.
- Sampling rate and filter differ from the Methods. The channel tables give no types or units, and the two eye
  electrodes are counted as EEG.

**What was found about the paper.** With the authors' flags the estimates of Semantics, Syntax, their interaction
and Electrode equal the printed ones to two decimals in both windows, so the paper's amplitudes come from these
epochs. The artifact rules in the Methods are not those of the code. The printed rejection rates differ from those of
the flags. The order of the electrodes in the P600 window is reversed in the text.
'''
E
cd 
python3 $TMPDIR/w/build.py
cat > entries/kuo-2024/README.md <<'E'
# Kuo & Prat (2024) from OpenNeuro ds004771

Tests the findings of [Kuo and Prat (2024)](https://doi.org/10.1038/s41598-024-56090-6) on
[OpenNeuro ds004771](https://openneuro.org/datasets/ds004771/versions/1.0.0), the EEG of 61 programmers
reading lines of Python that are well-formed, implausible in meaning, invalid in syntax, or both.

| Claim | Outcome |
|---|---|
| Artifact rejection rates and exclusions | Partially reproduced |
| Plausible code is accepted more often than implausible code (11.66 points) | Reproduced |
| Valid code is accepted more often than invalid code (50.67 points) | Reproduced |
| N400 window: implausible code is more negative (1.71 uV) | Reproduced |
| N400 window: invalid code is more positive (1.40 uV) | Reproduced |
| N400 window: meaning and syntax do not interact | Reproduced, on an assumption |
| N400 window: Cz is more negative than Pz (1.18 uV) | Reproduced |
| P600 window: invalid code is more positive (2.97 uV) | Reproduced |
| P600 window: no effect of meaning, no interaction with syntax | Reproduced, on an assumption |
| P600 window: all three electrodes differ | Reproduced, on an assumption |
| Python test scores, effects of expertise, explained variance (ten claims) | Blocked: data missing |
| Models with English proficiency (two claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has no Python test scores and no English scores, only the labels Expert and Novice, so the
paper's findings on expertise cannot be tested as it tested them. The notebook shows what the labels give.
The assumption is that the paper used the epochs its authors flagged in the files and the mean voltage over
each window, as their code does. The attempt record, with the reasons and the differences from the paper's
method, is [`attempts/kuo-2024-01.yaml`](../../attempts/kuo-2024-01.yaml).

Checks made on the data: participants, sex and group counts against the paper; trigger codes against the four
stimulus lists; the baseline, sampling rate and filter; duplicate recordings; the timing of the answers and of
the brain responses.

- `reproduce_kuo_2024.ipynb`: the analysis. It takes about a minute, most of it streaming the files.
- `pyerp.py`: loading the epochs, answers and artifact flags, the artifact readings, and the mixed model for a
  balanced design. Other notebooks on this dataset can import it.
E
python3 - <<'E'
import json
c=json.load(open('entries/kuo-2024/reproduce_kuo_2024.ipynb'))['cells'];print(len(c),[x['source'][0][:60] for x in c if 'TODO' in ''.join(x['source'])])
import yaml;k=yaml.safe_load(open('claims/kuo-2024.yaml'))['claims'];print(len(k),[x['id'] for x in k])
E
```

```
50 []
22 ['python-test-scores', 'artifact-rejection-rates', 'fig2-acceptability-semantics', 'fig2-acceptability-syntax', 'fig2-acceptability-syntax-by-expertise', 'fig2-acceptability-semantics-by-expertise', 'acceptability-other-effects-absent', 'fig3a-n400-semantics', 'fig3b-n400-syntax', 'n400-no-semantics-by-syntax', 'n400-electrode', 'fig3b-p600-syntax', 'p600-no-semantics', 'p600-electrode-differences', 'p600-expertise', 'fig4-p600-syntax-by-expertise', 'n400-syntax-by-expertise', 'n400-semantics-independent-of-expertise', 'p600-no-semantics-by-expertise', 'model-explained-variance', 'english-proficiency-no-better-fit', 'english-models-expertise-effects']
```

**Agent calls Bash**

```bash
sed -i 's/^Eleven claims need/Twelve claims need/; s/^One artifact reading takes the second to p = 0.048\./Over the artifact readings the second goes down to p = 0.048./' $TMPDIR/w/text.py; python3 $TMPDIR/w/build.py
cat > $TMPDIR/w/att.py <<'E'
import yaml
NB="reproduce_kuo_2024.ipynb"
D_EXP="The Expert and Novice label, z-transformed, stands in for the Python test score in the model, as the scores are not in the dataset. In this balanced design it changes the standard errors only, not the estimates tested."
D_REC="The data are used as deposited, at 256 Hz and band-passed from 0.1 to 30 Hz, where the Methods (EEG acquisition) state 200 Hz and 0.01 to 30 Hz. The band below 0.1 Hz cannot be restored."
D_ALL="Every artifact reading of the claims file (O1, O2, O7) and both amplitude measures (O3) were run, with two readings added from the dataset's own processing code, the authors' saved flags and the same rules applied again. The main numbers use the authors' flags and the window mean (code/PlotGrandAverages_Python.m)."
A_ART="Assumed that the paper's epochs are those its authors flagged in the .set files. The Methods (EEG cleaning) say \"within any electrode\"; the dataset's code/ProcessSessionERP_Python.m tests eight centroparietal electrodes and the two eye electrodes. The flags alone exclude exactly the 16 participants marked bad and give both short recordings the printed 3.8%."
A_MEAN="Assumed that the amplitude is the mean voltage over the window, which the Methods do not say. The dataset's code/PlotGrandAverages_Python.m computes the mean, and the claims file finds it best supported."
Q="The question for the paper's authors is in the findings."
D_ANS="The answer to each line is taken from the trigger codes 100 (Yes) and 200 (No), as stimuli/PYerp2.sce assigns them, at the first press after the Yes/No screen, whose onset is computed from the script's item timings. Taking the first press after the last item changes 19 of 7197 lines and no outcome."
o=[]
def rep(c,m,n,dev,out="reproduced",assumed=False):
    d=dict(claim=c,outcome=out,notebook=NB,output="claim:"+c)
    if m is not None: d["measured"]=m
    if assumed: d["assumed"]=True
    d["notes"]=n; d["deviations"]=dev; o.append(d)
def blk(c,n): o.append(dict(claim=c,outcome="blocked",blocked_by="data_missing",notebook=NB,output="variant-expertise-label",notes=n))
W=" The scores are not in the dataset, the paper or its supplement, and a web search found no other deposit; the dataset's README offers the statistics files on request."
V=" Not a test of the claim, the Expert and Novice label in the score's place gives "
blk("python-test-scores","The individual Python test scores are missing, so their mean and SD cannot be computed and the criterion cannot be applied. The labels in participants.tsv give 27 experts and 18 novices among the 45, as the paper reports."+W)
rep("artifact-rejection-rates",[11,6.40,6.50,6.23,6.39,6.50],
 "The measured values are those of the first reading with the overall mean within tolerance, a step above 65 uV at any scalp or eye electrode with the range at Cz (O1b/O2a/O7a), and the limit on the overall rate (O6a). The well-formed rate (6.50 against 7.5) and the number excluded (11 against 16) are outside tolerance. O1b/O2a/O7b gives the same rates and 10 excluded. Without the eye electrodes (O1b/O2b) the mean is 6.09%, just outside. Any sample beyond 65 uV at any electrode (O1a) rejects 24.9 to 26.1% and excludes 36. The authors' flags exclude exactly the 16 marked bad and give 3.8% for both short recordings, with means of 7.25% overall and 8.00, 7.23, 7.11 and 6.67% by condition; the implausible rate is outside tolerance. The rules of the authors' code applied again agree with the flags on 9677 of 9737 epochs, give 7.02, 7.67, 6.95, 6.78 and 6.67%, all within tolerance, and exclude 14 (O6a) or 18 (O6b). All of these are partial.",
 ["The eight readings of the claims file were run. Two were added, the authors' flags saved in the .set files and the rules of the dataset's code/ProcessSessionERP_Python.m, which differ from the Methods' text.",D_REC],"partially_reproduced")
rep("fig2-acceptability-semantics",11.93,"Estimate 11.93 points, 95% CI 6.27 to 17.60, p = 5.6e-05. The readings of O4 and O5 give 11.71 to 12.31, all reproduced; no line is unanswered, so O4 makes no difference. With no expertise term p is 0.00052. The median participant shows 3.8 points and 32 of 45 are positive.",[D_ANS,D_EXP])
rep("fig2-acceptability-syntax",50.84,"Estimate 50.84 points, 95% CI 45.17 to 56.51, p = 1.5e-36. The readings of O4 and O5 give 50.70 to 52.56, all reproduced. Positive in 43 of 45 participants.",[D_ANS,D_EXP])
blk("fig2-acceptability-syntax-by-expertise","The test needs the Python test scores."+W+V+"19.68 points per SD of the label (p = 2.4e-10), against 22.81 per SD of the score.")
blk("fig2-acceptability-semantics-by-expertise","The test needs the Python test scores."+W+V+"-5.73 points per SD of the label (p = 0.047), against -5.30 per SD of the score (p = 0.051).")
blk("acceptability-other-effects-absent","The main effect of expertise needs the Python test scores."+W+" The other half can be tested; Semantics by Syntax is not significant (2.09 points, p = 0.715; paper 1.87, 0.728)."+V+"-1.09 for the main effect of expertise (p = 0.574).")
rep("fig3a-n400-semantics",-1.714,"Estimate -1.714 uV, p = 9.4e-17. All 20 combinations of artifact reading and amplitude measure give reproduced (-1.57 to -1.96 uV). Negative in 33 of 45 participants.",[D_ALL,D_EXP,D_REC])
rep("fig3b-n400-syntax",1.400,"Estimate 1.400 uV, p = 6.5e-12. All 20 combinations of artifact reading and amplitude measure give reproduced (1.07 to 1.56 uV). Positive in 35 of 45 participants. The attribution to the P600 was not tested.",[D_ALL,D_EXP,D_REC])
rep("n400-no-semantics-by-syntax",None,"Estimate 0.635 uV, p = 0.111 (paper 0.64, 0.112). Open are which epochs the artifact rule rejects and whether the amplitude is a mean or a peak (Methods, EEG cleaning and EEG analysis). With the mean, the step readings (O1b) give p = 0.085 to 0.117, and any sample beyond 65 uV at any electrode (O1a) gives 0.92 to 0.99 uV with p = 0.018 to 0.024, which would be not reproduced; that reading rejects a quarter of the epochs. With the peak, p is 0.044 for the authors' epochs, 0.006 for O1a and 0.128 to 0.179 for O1b. Without expertise terms p is 0.114, and no set of scores could bring it below 0.04. "+Q,[A_ART,A_MEAN,D_EXP,D_REC],assumed=True)
rep("n400-electrode",-1.178,"F(2, 488) = 12.57, p = 4.7e-06; Cz minus Pz -1.178 uV, p = 1.8e-06. All 20 combinations of artifact reading and amplitude measure give reproduced. Fz minus Cz is 0.308 uV, p = 0.206 (paper 0.31, 0.208). Cz is below Pz in 34 of 45 participants.",[D_ALL,D_EXP,D_REC])
rep("fig3b-p600-syntax",2.970,"Estimate 2.970 uV, p = 4e-41. All 20 combinations of artifact reading and amplitude measure give reproduced (2.59 to 2.99 uV). Positive in 41 of 45 participants.",[D_ALL,D_EXP,D_REC])
rep("p600-no-semantics",None,"Semantics -0.061 uV, p = 0.761 (paper -0.06, 0.761); Semantics by Syntax -0.685 uV, p = 0.089 (paper -0.69, 0.088). Open is whether the amplitude is a mean or a peak (Methods, EEG analysis). With the mean every artifact reading agrees. With the peak, the step rule on scalp electrodes only (O1b/O2b) gives the interaction p = 0.033, which would be not reproduced; the other readings agree. Without expertise terms the interaction has p = 0.096, and no set of scores could bring it below 0.016. "+Q,[A_MEAN,D_ALL,D_EXP,D_REC],assumed=True)
rep("p600-electrode-differences",[0.623,1.495],"F(2, 488) = 39.16, p = 1.7e-16; Cz above Fz by 0.623 uV (p = 0.012) and Pz above Cz by 1.495 uV (p = 2.5e-09). The order is reading (b), Table S8, Pz > Cz > Fz (3.27, 1.78 and 1.15 uV), so the sentence in the text has the order reversed; every reading gives this order. Open is whether the amplitude is a mean or a peak (Methods, EEG analysis). With the mean every artifact reading gives reproduced. With the peak the authors' flags and the rules applied again give Fz against Cz p = 0.052 and 0.051, which would be partially reproduced; the other readings agree. "+Q,[A_MEAN,D_ALL,D_EXP,D_REC],assumed=True)
blk("p600-expertise","The test needs the Python test scores."+W+V+"0.84 uV per SD of the label (p = 0.0047), against 0.83 per SD of the score.")
blk("fig4-p600-syntax-by-expertise","The test needs the Python test scores."+W+V+"0.88 uV per SD of the label (p = 1.5e-05; 0.88 to 1.29 over the artifact readings), against 1.04 per SD of the score.")
blk("n400-syntax-by-expertise","The test needs the Python test scores."+W+V+"0.51 uV per SD of the label (p = 0.010), against 0.45 per SD of the score.")
blk("n400-semantics-independent-of-expertise","The test needs the Python test scores."+W+V+"0.34 uV per SD of the label (p = 0.088), against 0.03 per SD of the score (p = 0.887). A missing effect of the label would not show a missing effect of the score. The N400 effect of semantics itself is reproduced (fig3a-n400-semantics).")
blk("p600-no-semantics-by-expertise","The test needs the Python test scores."+W+V+"0.39 uV per SD of the label (p = 0.050; 0.048 to 0.49 over the artifact readings), against -0.02 per SD of the score (p = 0.907).")
blk("model-explained-variance","The fixed effects include expertise, so the marginal and conditional values need the Python test scores."+W+V+"conditional and marginal values of 70.1 and 64.1% (acceptability), 60.3 and 15.6% (N400) and 56.4 and 31.7% (P600).")
for c in ("english-proficiency-no-better-fit","english-models-expertise-effects"):
    blk(c,"The models need each participant's Nelson-Denny score and Python test score, and neither is in the dataset."+W); del o[-1]["notebook"],o[-1]["output"]
f=[
dict(kind="data_missing",severity="major",notebook=NB,output="finding-no-scores",statement="The Python knowledge test scores and the Nelson-Denny English scores are not in the dataset. participants.tsv has only the label Expert or Novice, whose cut-off (75% on the test) is not stated in participants.json. The paper enters the scores in every model, says all data are in the paper, its supplement or the dataset, and rests its findings on expertise on them; twelve claims cannot be tested."),
dict(kind="metadata_insufficient",severity="major",notebook=NB,output="finding-events",statement="The event labels in events.tsv are bin strings such as B2,4,8,16(240), described only as \"Event value\". The conditions can be read only from code/PY_BinDesc.txt. The participants' Yes/No answers are not in events.tsv; they can be recovered from the button codes in the EVENTLIST of each .set file with the stimulus script, which no document says. Events shared by overlapping epochs are listed more than once (800 rows for 480 epochs in sub-001), and onsets are on the time axis of the joined epochs, not of the recording."),
dict(kind="other",about="data",severity="minor",notebook=NB,output="finding-recording",statement="The recordings are sampled at 256 Hz and band-passed from 0.1 to 30 Hz, by their sidecars and processing history. The paper states 200 Hz and 0.01 to 30 Hz. The sidecars give the software filters as n/a."),
dict(kind="metadata_insufficient",severity="minor",notebook=NB,output="finding-events",statement="channels.tsv gives n/a for the type and units of every channel, and the sidecars count no EOG channels, although LIO and ROC are the two eye electrodes. The values are in microvolts by their size."),
dict(kind="code_mismatch",statement="The artifact rules in the Methods are not those of the authors' processing code in the dataset. The Methods reject voltage steps beyond 65 uV \"within any electrode\"; the code rejects samples beyond 65 uV at eight centroparietal electrodes, and also ranges above 100 uV in a 200 ms window at the two eye electrodes, which the Methods do not mention. Read literally, any sample beyond 65 uV at any electrode would exclude 36 of 61 participants."),
dict(kind="paper_inconsistency",statement="The printed rejection rates (6.8% overall; 7.5, 6.4, 6.9 and 6.4% by condition) differ from those of the authors' flags in the files (7.25%; 8.00, 7.23, 7.11 and 6.67%), although averages over the unflagged epochs give the printed estimates of Semantics, Syntax, their interaction and Electrode to two decimals in both windows."),
dict(kind="paper_inconsistency",statement="The Results say that in the P600 window the frontal electrode is more positive than the central, and the central more than the parietal. Supplementary Table S8 and the data have the reverse order (Fz 1.15, Cz 1.78, Pz 3.27 uV)."),
dict(kind="methods_unavailable",statement="Two questions for the paper's authors. Were the epochs averaged for the paper those left unflagged in the deposited .set files, under the rules of ProcessSessionERP_Python.m? Was the amplitude in each window the mean voltage, as in PlotGrandAverages_Python.m? Both were assumed here, and the Methods settle neither. The outcomes of n400-no-semantics-by-syntax (both questions), p600-no-semantics and p600-electrode-differences (the second) depend on the answers."),
]
r=dict(schema_version=3,id="kuo-2024-01",datasets=[dict(archive="openneuro",id="ds004771",version="1.0.0",doi="10.18112/openneuro.ds004771.v1.0.0",relation="primary")],
 paper="doi:10.1038/s41598-024-56090-6",date="2026-12-29",entry="kuo-2024",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52520018645")),
 outcomes=o,findings=f)
yaml.safe_dump(r,open("attempts/kuo-2024-01.yaml","w"),sort_keys=False,width=100,allow_unicode=True)
E
python3 $TMPDIR/w/att.py; python tools/entry.py all entries/kuo-2024 2>&1 | tail -20; python3 $TMPDIR/w/dump.py > $TMPDIR/w/out2.txt; diff $TMPDIR/w/out.txt $TMPDIR/w/out2.txt | grep -v "MD5E\|SHA256" | head -60
python3 - <<'E'
import json,base64,os
for c in json.load(open('executed/kuo-2024/reproduce_kuo_2024.ipynb'))['cells']:
  for o in c.get('outputs',[]):
    if 'image/png' in o.get('data',{}): open(os.environ['TMPDIR']+'/w/fig.png','wb').write(base64.b64decode(o['data']['image/png']))
E
grep -rn "—\|rather\|–" entries/kuo-2024/*.md entries/kuo-2024/*.py entries/kuo-2024/*.ipynb entries/kuo-2024/entry.yaml attempts/kuo-2024-01.yaml; date -u
```

```
Installed kernelspec registry-kuo-2024 in executed/kuo-2024/.venv/share/jupyter/kernels/registry-kuo-2024
0 error(s)
pass  reproduce_kuo_2024.ipynb  (43 s)
5a6,75
> ##### None
> Checksums (the snapshot's `id`) of the files read:
>   participants.tsv 0cc8da838c8920fd3a5c3d167a24f7ec51d062be
>   task-PY_events.json 96f1aca62789658699ef5660612e441a7324a729
> 
74,85c144,155
<              excluded (O6a)  excluded (O6b)  same 16 as marked    all     WF    SEM    SYN   BOTH within 10%  sub-027  sub-029               outcome
< reading                                                                                                                                             
< O1a/O2a/O7a              36              41              False  26.09  26.78  25.90  25.78  25.91      -----     34.0     15.8        not_reproduced
< O1a/O2a/O7b              36              41              False  26.09  26.78  25.90  25.78  25.91      -----     34.0     15.8        not_reproduced
< O1a/O2b/O7a              36              41              False  24.87  26.00  24.68  24.78  24.02      -----     33.3     15.2        not_reproduced
< O1a/O2b/O7b              36              41              False  24.87  26.00  24.68  24.78  24.02      -----     33.3     15.2        not_reproduced
< O1b/O2a/O7a              11              13              False   6.40   6.50   6.23   6.39   6.50      a-SSB      8.8      2.5  partially_reproduced
< O1b/O2a/O7b              10              11              False   6.40   6.50   6.23   6.39   6.50      a-SSB      8.8      2.5  partially_reproduced
< O1b/O2b/O7a              11              13              False   6.09   6.28   5.95   6.22   5.89      --SSB      8.8      2.5        not_reproduced
< O1b/O2b/O7b              10              11              False   6.09   6.28   5.95   6.22   5.89      --SSB      8.8      2.5        not_reproduced
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/kuo-2024; ls executed/kuo-2024/handover; grep -c "Result:" executed/kuo-2024/handover/*.ipynb; python tools/entry.py check entries/kuo-2024; rm -rf entries/kuo-2024/__pycache__; git status --short entries attempts claims questions; ls entries/kuo-2024; date -u
```

```
wrote executed/kuo-2024/handover
kuo-2024.yaml
pyerp.py
reproduce_kuo_2024.ipynb
0
0 error(s)
?? attempts/kuo-2024-01.yaml
?? entries/kuo-2024/
README.md
entry.yaml
pyerp.py
reproduce_kuo_2024.ipynb
requirements.in
requirements.lock.txt
Tue Dec 29 13:01:35 UTC 2026
```

**Agent**

The analysis is complete. In the figure, the legend covers part of the curves and the two shaded windows run together, so I'm fixing both and re-running.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('build.py').read()
s=s.replace('''ax.axvspan(a + 2, b - 2, color="#f0efec", zorder=0)''','''ax.axvspan(a + 8, b - 8, color="#f0efec", lw=0, zorder=0)''')
s=s.replace('''axes[0].legend(frameon=False, fontsize=8, loc="upper left")
''','').replace('''fig.tight_layout(); plt.show()''','''fig.tight_layout(rect=(0, 0.07, 1, 1))
fig.legend(*axes[0].get_legend_handles_labels(), frameon=False, fontsize=9, ncol=4, loc="lower center"); plt.show()''')
open('build.py','w').write(s)
E
python3 build.py; cd 
python tools/entry.py all entries/kuo-2024 2>&1 | tail -3 && python tools/entry.py handover entries/kuo-2024
python3 $TMPDIR/w/dump.py | diff $TMPDIR/w/out2.txt - | head
python3 - <<'E'
import json,base64,os
for c in json.load(open('executed/kuo-2024/reproduce_kuo_2024.ipynb'))['cells']:
  for o in c.get('outputs',[]):
    if 'image/png' in o.get('data',{}): open(os.environ['TMPDIR']+'/w/fig.png','wb').write(base64.b64decode(o['data']['image/png']))
E
rm -rf entries/kuo-2024/__pycache__; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig.png"
}
```

```
Installed kernelspec registry-kuo-2024 in executed/kuo-2024/.venv/share/jupyter/kernels/registry-kuo-2024
0 error(s)
pass  reproduce_kuo_2024.ipynb  (45 s)
wrote executed/kuo-2024/handover
4c4
< 333 files in the snapshot; loaded 61 participants in 33 s; 45 are marked good
---
> 333 files in the snapshot; loaded 61 participants in 36 s; 45 are marked good
283d282
< 
482c481
< notebook time so far: 37 s
---
> notebook time so far: 40 s
Tue Dec 29 13:03:06 UTC 2026
```

Result: no output.

**Agent**

The kuo-2024 attempt is finished: of 22 claims, 9 are reproduced, 1 is partially reproduced and 12 are blocked. The blocked claims need test scores that the dataset does not hold. The entry passes its checks, the handover package is built, and I have not verified or committed anything.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| artifact-rejection-rates | partially reproduced | mean 6.40% (6.8); 11 excluded (16) |
| fig2-acceptability-semantics | reproduced | 11.93 points (11.66) |
| fig2-acceptability-syntax | reproduced | 50.84 points (50.67) |
| fig3a-n400-semantics | reproduced | -1.71 uV (-1.71) |
| fig3b-n400-syntax | reproduced | 1.40 uV (1.40) |
| n400-no-semantics-by-syntax | reproduced, assumed | p = 0.111 (0.112) |
| n400-electrode | reproduced | -1.18 uV (-1.18) |
| fig3b-p600-syntax | reproduced | 2.97 uV (2.97) |
| p600-no-semantics | reproduced, assumed | p = 0.761 and 0.089 (0.761 and 0.088) |
| p600-electrode-differences | reproduced, assumed | 0.62 and 1.50 uV (0.62 and 1.50) |
| python-test-scores | blocked, data_missing | labels give 27 experts and 18 novices, as in the paper |
| fig2-acceptability-syntax-by-expertise, fig2-acceptability-semantics-by-expertise, acceptability-other-effects-absent | blocked, data_missing | |
| p600-expertise, fig4-p600-syntax-by-expertise, p600-no-semantics-by-expertise | blocked, data_missing | |
| n400-syntax-by-expertise, n400-semantics-independent-of-expertise | blocked, data_missing | |
| model-explained-variance | blocked, data_missing | |
| english-proficiency-no-better-fit, english-models-expertise-effects | blocked, data_missing | |

## 2. Findings, assumptions and questions

**Dataset**
- **Missing scores (major):** the Python test and Nelson-Denny scores are absent. Only an Expert or Novice label is given.
- **Events (major):** the labels in `events.tsv` are undocumented, and the Yes/No answers are not in it. I recovered the answers from the trigger codes in the `.set` files and the timing in the stimulus script.
- **Recording (minor):** the data are at 256 Hz and filtered from 0.1 to 30 Hz. The paper says 200 Hz and 0.01 to 30 Hz.
- **Channels (minor):** channel types and units are missing, and the eye electrodes are not declared.

**Paper**
- The artifact rules in the Methods differ from the authors' code in the dataset.
- The printed rejection rates differ from those of the authors' saved flags (7.25% overall, against 6.8%). Averages over the unflagged epochs still give the printed semantics, syntax, interaction and electrode estimates to two decimals.
- The text reverses the P600 electrode order. The data give Pz > Cz > Fz, as in Table S8.

**Assumptions, which are also the questions for the authors**
- Were the averaged epochs those left unflagged in the `.set` files?
- Was the amplitude the mean over the window?

Three outcomes depend on the answers and are marked `assumed`.

With the Expert or Novice label in place of the score, the expertise effects the paper reports go the same way. This is shown as a variant and decides no outcome.

I asked a reader no questions.

## 3. Protocol points

1. **Code inside the dataset.** The protocol covers code the paper links, not code deposited with the data. I treated it as the paper's code, and marked an outcome as assumed where the readings disagreed.
2. **Methods contradicting themselves.** "Methods first, then code" fails when the literal rule contradicts the Methods' own rates (36 participants excluded, not 16). I ran every reading and adopted the authors' flags.
3. **Coarser version of a missing variable.** The protocol does not say whether a label can replace a score. I blocked those claims and showed the label as a variant.
4. **Missing variable that cannot change an estimate.** I tested the semantics, syntax and electrode effects with the label standing in. I also gave the p-value without expertise terms and a bound over all possible scores.
5. **Claims that are half testable.** For acceptability-other-effects-absent, I blocked the claim and put the testable half in the notes.
6. **`measured` when no reading fully matches.** I recorded the first listed reading with the overall mean in tolerance.
7. **File checksums in the header.** The archive guide wants the `id` of every file read, which here is more than 120 lines. I printed them in a cell below the header.
8. **Several readings and claims of absence.** The protocol says the several-readings rule does not apply to absence claims, but the claims file names open readings for them. I ran them all and used step 1.6.

## 4. Runtime and failures

- The notebook runs in about 45 s, and nothing failed in the final run.
- Reapplying the authors' artifact rules matched their flags on 9,677 of 9,737 epochs, not all of them. I did not find the cause of the rest.
- The acceptability estimates are close to the paper's but not identical, and I did not find out why.

## End of run

43 turns, 14 minutes, $3.87 at API prices, result: success.
