# bursley-2016 · author · run 52822666136

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries entries/* attempts claims
```

```
<persisted-output>
Output too large (189.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809b4319-489c-417d-a875-36820fd68820/tool-results/bd483efhd.txt

Preview (first 2KB):
Wed Dec 30 19:38:08 UTC 2026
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
cat claims/bursley-2016.yaml README.md docs/design.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (54.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809b4319-489c-417d-a875-36820fd68820/tool-results/bk82p5f30.txt

Preview (first 2KB):
# Claims for Bursley, Nestor, Tarr & Creswell (2016), PLOS ONE 11(4):e0127522, "Awake, Offline
# Processing during Associative Learning", doi:10.1371/journal.pone.0127522, on OpenNeuro
# ds000168.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record as served by PubMed Central (PMC4847934, JATS flattened to
# text), in paper/10.1371-journal.pone.0127522.txt, with its Methods, Results, legends and
# Table 1. The publisher's JATS XML was searched for a supplement and for code: it lists neither.
# Its data availability statement gives only https://openfmri.org/dataset/ds000168/. The publisher's
# images of Figures 2 and 4 were viewed. No code was read, as the paper links none; it names SPM8,
# MATLAB R2011b and "custom MATLAB scripts".
# Of the dataset, only the archive's title and readme were read. The readme says the data are
# structural and functional MRI from 35 healthy volunteers, and describes per-subject accuracy
# scores for the two distractor-condition memory tests, the immediate-recall test, the two
# distractor vocabulary tasks and the two independent vocabulary tasks. It names no reaction times.
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/protocol.md; grep -n '^#' docs/protocol.md; ls . paper entries entries/* attempts claims tools | head -150
```

```
819  8295 50016 docs/protocol.md
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-3000 claims/bursley-2016.yaml | head -c 29000
```

```
# Claims for Bursley, Nestor, Tarr & Creswell (2016), PLOS ONE 11(4):e0127522, "Awake, Offline
# Processing during Associative Learning", doi:10.1371/journal.pone.0127522, on OpenNeuro
# ds000168.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record as served by PubMed Central (PMC4847934, JATS flattened to
# text), in paper/10.1371-journal.pone.0127522.txt, with its Methods, Results, legends and
# Table 1. The publisher's JATS XML was searched for a supplement and for code: it lists neither.
# Its data availability statement gives only https://openfmri.org/dataset/ds000168/. The publisher's
# images of Figures 2 and 4 were viewed. No code was read, as the paper links none; it names SPM8,
# MATLAB R2011b and "custom MATLAB scripts".
# Of the dataset, only the archive's title and readme were read. The readme says the data are
# structural and functional MRI from 35 healthy volunteers, and describes per-subject accuracy
# scores for the two distractor-condition memory tests, the immediate-recall test, the two
# distractor vocabulary tasks and the two independent vocabulary tasks. It names no reaction times.
#
# Data the paper used, as it reports them.
# - Subjects: 41 recruited (18 females, aged 18 to 35, right-handed); 5 excluded for head movement
#   and 1 for (un)familiarity with the animal stimuli; final sample 35.
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/bursley-2016.yaml | head -c 29000; wc -c claims/bursley-2016.yaml
```

```
25801 claims/bursley-2016.yaml
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 400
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
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 398,
 "limit": 370
}
```

```
398	### 3. Write the entry
399	
400	An entry is a directory `entries/<paper>/` holding
401	`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
402	module.
403	
404	- **Stream the data** from the archive, at a pinned version of the dataset
405	  ([archives.md](archives.md)). Do not download files to disk or read local
406	  paths.
407	- **Compute every result from the data.** No embedded numbers, arrays or
408	  images, and no figures read from files.
409	- **Take every random seed from the claim.** Do not choose one. The seed of a
410	  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
411	  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
412	  second generator for the same claim adds 1 to the seed, a third adds 2. Two
413	  attempts on a claim then start from the same seed, and each claim's section
414	  has its own generator, so that adding a cell earlier does not change its
415	  numbers. Never make a generator without a seed.
416	- **Say how much the seed matters.** A result that depends on random draws (a
417	  shuffle or permutation test, a bootstrap, a random split, a random start)
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls entries/fouke-2025; cat attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (40.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809b4319-489c-417d-a875-36820fd68820/tool-results/bkauovpzl.txt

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
ls paper; cat paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the dataset, and the rest of the OpenNeuro notes.

**Agent calls Bash**

```bash
tail -c +2000 docs/archives/openneuro.md | head -c 28000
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
[... 26 more lines not kept]
````

**Agent calls Bash**

```bash
ls entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; head -c 9000 attempts/fouke-2025-01.yaml; cat papers/datasets/bursley-2016.yaml; ls papers/author-notes questions 2>/dev/null | grep -i burs; cat questions/bursley-2016.yaml 2>/dev/null; which python python3 uv; nproc; free -g | head -2; ls docs docs/agents
```

```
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
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import json,urllib.request,sys
q='{snapshot(datasetId:"ds000168",tag:"1.0.0"){id created description{Name BIDSVersion} files(recursive:true){filename size annexed id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r,timeout=120))
json.dump(d,open("files.json","w"))
fs=d["data"]["snapshot"]["files"]
print(d["data"]["snapshot"]["created"],len(fs))
for f in fs:
    if "sub-" not in f["filename"] or "sub-01" in f["filename"]: print(f["filename"],f["size"],f["annexed"],f["urls"][:1])
E
python3 ls.py
```

```
2019-05-16T19:01:34.000Z 223
CHANGES 101 False ['https://openneuro.org/crn/datasets/ds000168/objects/13fcd379c2f81f39b818a30771a0aa564e70b82c?filename=CHANGES']
README 1551 False ['https://openneuro.org/crn/datasets/ds000168/objects/5381ec144070e32e2068b8d08616b5061c22c999?filename=README']
dataset_description.json 979 False ['https://openneuro.org/crn/datasets/ds000168/objects/a917e84a6b2f13b61d760d3f7fec5a9c3414fd57?filename=dataset_description.json']
.gitattributes 284 False ['https://openneuro.org/crn/datasets/ds000168/objects/9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0?filename=.gitattributes']
T1w.json 204 False ['https://openneuro.org/crn/datasets/ds000168/objects/30cf729a621967fcca26d3fc67ef7649b72f93b1?filename=T1w.json']
participants.tsv 453 False ['https://openneuro.org/crn/datasets/ds000168/objects/b739ebd127ddaa5e948ce44b611deec89f1f16c6?filename=participants.tsv']
task-OP_bold.json 839 False ['https://openneuro.org/crn/datasets/ds000168/objects/5953ca6b03f0b9710013ecb14e81e971fd687e3a?filename=task-OP_bold.json']
sub-01/sub-01_scans.tsv 137 False ['https://openneuro.org/crn/datasets/ds000168/objects/c6531f93a2b4868dd54c3df1de039177fadfbd7e?filename=sub-01_scans.tsv']
sub-01/func/sub-01_task-OP_bold.nii.gz 95682146 True ['https://s3.amazonaws.com/openneuro.org/ds000168/sub-01/func/sub-01_task-OP_bold.nii.gz?versionId=RVjg1eydi75W8YBuLEINf6j7l7DqthT6']
sub-01/func/sub-01_task-OP_events.tsv 444 False ['https://openneuro.org/crn/datasets/ds000168/objects/76785eea372aacf781c6c2eef51ccbfd26c6cacc?filename=sub-01_task-OP_events.tsv']
sub-01/anat/sub-01_T1w.nii.gz 10732067 True ['https://s3.amazonaws.com/openneuro.org/ds000168/sub-01/anat/sub-01_T1w.nii.gz?versionId=jqx_BFKDSWaP4CgTmgap8oq1x.QqOTY4']
derivatives/mriqc/aMRIQC.csv 18328 True ['https://s3.amazonaws.com/openneuro.org/ds000168/derivatives/mriqc/aMRIQC.csv?versionId=h40LPL.eIi9gu_gcFmSJUoWIty7QCSlW']
derivatives/mriqc/anatomical_group.pdf 97630 True ['https://s3.amazonaws.com/openneuro.org/ds000168/der
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > meta.py <<'E'
import json,urllib.request,time,io,hashlib
import collections
fs=json.load(open("files.json"))["data"]["snapshot"]["files"]
F={f["filename"]:f for f in fs}
def get(n):
    for k in range(5):
        try: return urllib.request.urlopen(F[n]["urls"][0].replace(" ","%20"),timeout=60).read()
        except Exception as e: err=e; time.sleep(2)
    return repr(err).encode()
for n in ["CHANGES","README","dataset_description.json","T1w.json","task-OP_bold.json","participants.tsv","sub-01/sub-01_scans.tsv","derivatives/mriqc/fMRIQC.csv","derivatives/mriqc/aMRIQC.csv"]:
    print("=====",n); print(get(n).decode()[:3500])
g=collections.defaultdict(list)
for n in sorted(F):
    if n.endswith("events.tsv"): g[get(n)].append(n)
for k,v in g.items(): print("#####",len(v),v[:3]); print(k.decode())
for n in sorted(F):
    if n.endswith("nii.gz"): print(n,F[n]["size"],F[n]["id"][-40:], end=" | ")
E
python3 -I meta.py; cd -
```

```
===== CHANGES
1.0.0 2019-05-16
  - Added link to corresponding publication
1.0.0 20160421
    - Initial Publishing

===== README
Offline Processing in Associative Learning

This is structural and functional MRI data from 35 healthy volunteers that accompanies 
Bursley et al. (2015), "Awake, Offline Processing During Associative Learning." Subjects 
encoded paired associates and then performed a distractor task before being probed on 
associate pairs. Pattern analyses suggest that encoded memories were reactivated during 
the distractor task, and performance of the distractor task led to superior recall for 
the associate pairs, compared to a control condition in which no distractor task was 
performed.


Contact Information:
Name: James K. Bursley
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh.py <<'E'
import json,urllib.request,time,io,collections
import pandas as pd,numpy as np
from scipy import stats
d=json.load(open("files.json"))["data"]["snapshot"]
F={f["filename"]:f for f in d["files"]}
def get(n):
    for k in range(5):
        try: return urllib.request.urlopen(F[n]["urls"][0].replace(" ","%20"),timeout=60).read()
        except Exception as e: err=e; time.sleep(2)
    raise err
rows=[]
for n in sorted(F):
    if n.endswith("scans.tsv"):
        t=pd.read_csv(io.BytesIO(get(n)),sep="\t"); s=n[:6]
        ev=pd.read_csv(io.BytesIO(get(s+"/func/"+s+"_task-OP_events.tsv")),sep="\t")
        r=t.iloc[0].to_dict(); r["sub"]=s; r["order"]="A" if ev.task[1]=="presentation" else "B"; r["nrow"]=len(t); rows.append(r)
b=pd.DataFrame(rows).set_index("sub"); print(b.to_string())
al=(b.FirstALDT+b.SecondALDT)/2
for x,y in [(al,b.ALIR),((b.FirstALDTVoc+b.SecondALDTVoc)/2,(b.FirstALFloatVoc+b.SecondALFloatVoc)/2)]:
    print(x.mean(),x.std(),y.mean(),y.std(),stats.ttest_rel(x,y))
    m=b.index!="sub-11"; print(" wo 11",stats.ttest_rel(x[m],y[m]));m=b.index!="sub-07"; print(" wo 07",stats.ttest_rel(x[m],y[m]))
q=pd.read_csv(io.BytesIO(get("derivatives/mriqc/fMRIQC.csv")));print(len(q),q[q.subject.isin(["sub-07","sub-11"])].T)
q=pd.read_csv(io.BytesIO(get("derivatives/mriqc/aMRIQC.csv")));print(len(q),q[q.subject.isin(["sub-07","sub-11"])].T.head(12))
qq='{dataset(id:"ds000168"){snapshots{tag created}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":qq}).encode(),{"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read())
E
python3 -m venv v >/dev/null; uv pip install -q --python v/bin/python pandas scipy numpy nibabel scikit-learn matplotlib numba 2>&1|tail -1; v/bin/python -I beh.py; date -u
```

```
filename  FirstALDT  SecondALDT  ALIR  FirstALDTVoc  SecondALDTVoc  FirstALFloatVoc  SecondALFloatVoc order  nrow
sub                                                                                                                                        
sub-01  func/sub-01_task_OP.nii.gz         10           8     5             9             10                8                 8     A     1
sub-02  func/sub-02_task_OP.nii.gz          7          10     8             8             13               12                 9     B     1
sub-03  func/sub-03_task_OP.nii.gz          8           6    10             8              8                7                 9     A     1
sub-05  func/sub-05_task_OP.nii.gz          6           6     7             8             10                7                 8     A     1
sub-06  func/sub-06_task_OP.nii.gz          8          12     9             7              4                7                 6     B     1
sub-07  func/sub-07_task_OP.nii.gz          6           8     6            10              8                8                 9     A     1
sub-08  func/sub-08_task_OP.nii.gz          9          11     5             7              6                6                 3     B     1
sub-10  func/sub-10_task_OP.nii.gz          8          12     6             6              6               10                 4     B     1
sub-11  func/sub-11_task_OP.nii.gz         12          10    12             5              5                7                 8     B     1
sub-12  func/sub-12_task_OP.nii.gz          5           9     8            10             10                8                10     B     1
sub-13  func/sub-13_task_OP.nii.gz          8          11     7             8              9                7                 4     B     1
sub-14  func/sub-14_task_OP.nii.gz         10          12     7             8              9                7                10     B     1
sub-15  func/sub-15_task_OP.nii.gz         11           9     8   
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l tools/entry.py; grep -n "def \|fail(\|problems.append\|errors.append" tools/entry.py | head -150; for r in spm/spm8 neurodebian/spm8 spm/spm12 templateflow/tpl-MNI152NLin6Asym spm/spm5; do echo "$r: $(curl -s -o /dev/null -w '%{http_code}' https://github.com/$r)"; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; (uv pip install -q --python v/bin/python antspyx 2>&1|tail -2); v/bin/python -c "import ants,sys;print(ants.__version__,sys.version)"; v/bin/pip --version >/dev/null; du -sh v; cat > dl.py <<'E'
import json,urllib.request,time
F={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
t=time.time();b=urllib.request.urlopen(F["sub-01/func/sub-01_task-OP_bold.nii.gz"]["urls"][0]).read();print(len(b),time.time()-t)
import gzip,nibabel as nib
t=time.time();i=nib.Nifti1Image.from_bytes(gzip.decompress(b));print(i.header,time.time()-t)
b=urllib.request.urlopen(F["sub-01/anat/sub-01_T1w.nii.gz"]["urls"][0]).read();i=nib.Nifti1Image.from_bytes(gzip.decompress(b));print(i.shape,i.affine)
E
v/bin/python -I dl.py
```

Result: the fetched text is not kept.

```
0.6.3 3.13.18 (main, Oct 26 2026, 14:19:33) [GCC 15.2.0]
743M	v
95682146 1.4574921131134033
<class 'nibabel.nifti1.Nifti1Header'> object, endian='<'
sizeof_hdr      : 348
data_type       : b''
db_name         : b''
extents         : 0
session_error   : 0
regular         : b'r'
dim_info        : 0
dim             : [  4  64  64  42 528   1   1   1]
intent_p1       : 0.0
intent_p2       : 0.0
intent_p3       : 0.0
intent_code     : none
datatype        : int16
bitpix          : 16
slice_start     : 0
pixdim          : [-1.   3.   3.   3.   2.5  0.   0.   0. ]
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 182,506p tools/entry.py
```

```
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
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s "https://api.github.com/repos/spm/spm8/commits?per_page=1" | head -8; curl -s "https://api.github.com/repos/spm/spm8/git/trees/HEAD?recursive=1" | v/bin/python -c "
import json,sys
t=json.load(sys.stdin)
for f in t['tree']:
    if f['path'].startswith(('tpm/','canonical/','apriori/','templates/')) or f['path'] in('spm_realign.m','spm_preproc.m','spm_uc_FWE.m','spm_P_RF.m','spm_resels_vol.m','spm_defaults.m','spm_est_smoothness.m','spm_hrf.m','spm_uc_RF.m','spm_ECdensity.m'): print(f['path'],f.get('size'))"
curl -s "https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/commits?per_page=1" | head -4;curl -s "https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/git/trees/HEAD?recursive=1" | grep -o '"path": "[^"]*' | grep -i "hosp\|T1w"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/spm; cd $TMPDIR/spm; B=https://raw.githubusercontent.com/spm/spm8/29d67c03ecd49bac7daca905c734aacc15dadc78; for f in spm_defaults.m spm_hrf.m spm_uc_RF.m spm_P_RF.m spm_resels_vol.m spm_est_smoothness.m spm_ECdensity.m spm_uc.m spm_fMRI_design.m spm_fmri_spm_ui.m spm_spm.m spm_realign.m; do curl -sf -O $B/$f || echo no $f; done; grep -v '^%' spm_defaults.m | grep '=' ; grep -v '^%' spm_hrf.m; grep -v '^%' spm_uc_RF.m; sed -n 60,140p spm_P_RF.m; sed -n '/^function/,$p' spm_est_smoothness.m | grep -v '^%'
```

**Agent calls Bash**

```bash
cd $TMPDIR/spm; grep -n "function\|EC\b" spm_P_RF.m | head; grep -v '^%' spm_realign.m | sed -n 60,330p; grep -n "GM\|gSF\|xGX\|gMT\|TH " spm_fmri_spm_ui.m | head -40; grep -n -i "UFp\|xVi.Cy\|spm_reml\|trRV" spm_spm.m | head -40
```

```
no spm_ECdensity.m
        d = dbstack;
            runonce = 1;
defaults.cmdline  = 0;
defaults.ui.print  = struct('opt',{{'-dpsc2','-append'}},'append',true,'ext','.ps');
defaults.ui.colour = [0.73 0.78 0.96];
defaults.renderer  = 'zbuffer';
defaults.ui.fs     = 14;  % unused
defaults.images.format  = 'img';  % used for DICOM, ECAT and MINC import
defaults.dicom.root     = 'flat'; % Folder hierarchy
defaults.stats.maxmem       = 2^26;
defaults.stats.maxres       = 64;
defaults.stats.fmri.ufp     = 0.001;  % Upper tail F-probability
defaults.stats.pet.ufp      = 0.05;
defaults.stats.eeg.ufp      = 1;
defaults.stats.topoFDR      = 1;
defaults.stats.rft.nonstat  = 0;
defaults.stats.results.volume.distmin =  8;
defaults.stats.results.volume.nbmax   =  3;
defaults.stats.results.svc.distmin    =  4;
[... 355 more lines not kept]
```

```
1:function [P,p,Ec,Ek] = spm_P_RF(c,k,Z,df,STAT,R,n)
2:% Returns the [un]corrected P value using unifed EC theory
58:% get EC densities
63:EC  = spm_ECdensity(STAT,Z,df);
64:EC  = max(EC(1:D),eps);
68:P   = triu(toeplitz(EC'.*G))^n;
124:function [EC] = spm_ECdensity(STAT,t,df)
125:% Returns the EC density
132:% EC densities (EC}
142:    EC(1,:) = 1 - spm_Ncdf(t);
    for s=1:numel(P),
        for i=1:numel(P{s}),
            spm_get_space([P{s}(i).fname ',' num2str(P{s}(i).n)], P{s}(i).mat);
        end;
    end;
end;

if flags.graphics, plot_parameters(P); end;

if length(P)==1, P=P{1}; end;
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/bursley-2016; cat > entries/bursley-2016/offline.py <<'E'
"""Loading and measures for OpenNeuro ds000168, snapshot 1.0.0 (Bursley et al. 2016, doi:10.1371/journal.pone.0127522).

The paper used SPM8 in MATLAB, which cannot be installed from a Python lock file. This module follows the published
source of SPM8 (github.com/spm/spm8 at commit SPM8_COMMIT) for the steps it re-implements, and takes the template from
it. Where each parameter comes from:

- realignment to the first image, 8 mm smoothing, six motion regressors, epochs, fixation as the implicit baseline,
  FWE P < 0.05 voxelwise, more than 20 voxels, spheres of 15 mm, 4 volumes dropped, d': the claims' criteria (Methods).
- realignment details (5 mm smoothing, 4 mm sampling, 2nd-degree splines), trilinear resampling, bounding box of the
  normalized images, HRF, 128 s high-pass, AR(1) by ReML, 0.8 masking threshold, grand mean of 100, random field
  theory: the SPM8 defaults (the criterion of fig3-encoding-clusters names them as the standard choice). At 3 mm the
  SPM8 default bounding box gives a grid on which all four peaks of Table 1 lie.
- coregistration (rigid, mutual information) and normalization (affine and SyN) use ANTs in place of SPM8's
  unified segmentation. This is a substitution, recorded as a deviation. The target is SPM8's own canonical/avg152T1.nii.
"""
import gzip
import io
import json
import os
import time
import urllib.parse
import urllib.request

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, special, stats

DATASET, TAG = "ds000168", "1.0.0"
SPM8_COMMIT = "29d67c03ecd49bac7daca905c734aacc15dadc78"
SPM8 = f"https://raw.githubusercontent.com/spm/spm8/{SPM8_COMMIT}/"
TF_COMMIT = "318c81a96ed68654e4f07f369866060b538daedd"
HOSPA = ("https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/" + TF_COMMIT +
         "/tpl-MNI152NLin6Asym_atlas-HOSPA_seg-th25_res-2_dseg")
TR, NVOL = 2.5, 528
PEAKS = {"PrC": (-18, -82, 40), "left MFG": (-27, 2, 61), "left DLPFC": (-51, 8, 37),
         "right precentral": (30, -7, 40)}                                        # Table 1
RADIUS = 15.0                                                                     # mm, Methods, Multivariate Analyses

# ---------------------------------------------------------------- reading


def fetch(url, tries=6):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def list_files(tag=TAG):
    """{filename: {size, id, url}} of a snapshot, from OpenNeuro's GraphQL API. The urls are pinned to the snapshot."""
    q = '{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size id urls}}}' % (DATASET, tag)
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=urllib.parse.quote(f["urls"][0], safe=":/?=&%"))
            for f in files}


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(fetch(files[name]["url"])), sep="\t")


def read_nifti(url):
    raw = fetch(url)
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)


def label_events(ev):
    """Name each block by its condition. The file calls all four vocabulary blocks `vocabulary`; a block belongs to the
    distractor-task condition when it follows an encoding block (Methods, Procedure)."""
    ev = ev.dropna(subset=["onset"]).reset_index(drop=True)
    main = ev[ev.task.isin(["presentation", "vocabulary", "probe"])]
    names, last, cond = {}, None, None
    for i, t in main.task.items():
        after = main.task.loc[i + 1:]
        if t == "presentation":
            cond = "distractor" if after.iloc[0] == "vocabulary" else "immediate"
            names[i] = "encoding " + cond
        elif t == "vocabulary":
            names[i] = "vocabulary " + ("distractor" if last == "presentation" else "independent")
        else:
            names[i] = "probe " + cond
        last = t
    ev["condition"] = [names.get(i, t) for i, t in ev.task.items()]
    return ev


def block_volumes(ev, condition):
    """The 48 volumes of each 120 s block of a condition, in order of time."""
    return [np.arange(48) + int(round(o / TR)) for o in ev.onset[ev.condition == condition]]


# ---------------------------------------------------------------- realignment (spm_realign.m)


def rigid(p):
    """spm_matrix for translations (mm) and rotations (rad)."""
    T = np.eye(4)
    T[:3, 3] = p[:3]
    c, s = np.cos(p[3:]), np.sin(p[3:])
    Rx = np.array([[1, 0, 0], [0, c[0], s[0]], [0, -s[0], c[0]]])
    Ry = np.array([[c[1], 0, s[1]], [0, 1, 0], [-s[1], 0, c[1]]])
    Rz = np.array([[c[2], s[2], 0], [-s[2], c[2], 0], [0, 0, 1]])
    T[:3, :3] = Rx @ Ry @ Rz
    return T


def realign(data, affine):
    """Least-squares rigid registration of every volume to the first. Returns one matrix per volume, which takes a
    position (mm) in the first volume to the same brain position in that volume, and the six parameters."""
    vox = np.sqrt((affine[:3, :3] ** 2).sum(0))
    sig = 5.0 / np.sqrt(8 * np.log(2)) / vox

    def prep(v):
        return ndimage.spline_filter(ndimage.gaussian_filter(v.astype(np.float32), sig), order=2, output=np.float32)

    def sample(c, x):
        return ndimage.map_coordinates(c, x, order=2, prefilter=False, mode="nearest")

    step = 4.0 / vox
    g = np.stack(np.meshgrid(*[np.arange(1, n - 1.5, s) for n, s in zip(data.shape[:3], step)], indexing="ij"))
    x = g.reshape(3, -1)
    ref = prep(data[..., 0])
    b = sample(ref, x)
    keep = b > b.mean() / 2                      # voxels of the head; SPM keeps those that matter most to the fit
    x, b = x[:, keep], b[keep]
    h = 0.05
    grad = np.stack([(sample(ref, x + h * e[:, None]) - sample(ref, x - h * e[:, None])) / (2 * h) for e in np.eye(3)])
    mm = affine[:3, :3] @ x + affine[:3, 3:]
    inv = np.linalg.inv(affine)
    A = np.empty((x.shape[1], 6))
    for k in range(6):
        d = np.zeros(6)
        d[k] = 1e-5
        M = rigid(d)
        moved = inv[:3, :3] @ (M[:3, :3] @ mm + M[:3, 3:]) + inv[:3, 3:]
        A[:, k] = ((moved - x) / 1e-5 * grad).sum(0)
    mats, M = [np.eye(4)], np.eye(4)
    n = np.array(data.shape[:3])[:, None]
    for v in range(1, data.shape[3]):
        c = prep(data[..., v])
        last = np.inf
        for _ in range(30):
            T = inv @ M @ affine
            y = T[:3, :3] @ x + T[:3, 3:]
            ok = ((y >= 0) & (y <= n - 1)).all(0)
            F = sample(c, y[:, ok])
            sc = b[ok].sum() / F.sum()
            r = b[ok] - F * sc
            sol = np.linalg.lstsq(A[ok].T @ A[ok], A[ok].T @ r, rcond=None)[0]
            M = M @ rigid(sol)
            ss = (r ** 2).mean()
            if (last - ss) / last < 1e-5:
                break
            last = ss
        mats.append(M.copy())
    par = np.array([_params(np.linalg.inv(m)) for m in mats])
    return np.array(mats), par


def _params(M):
    ry = np.arcsin(np.clip(M[0, 2], -1, 1))
    return np.r_[M[:3, 3], np.arctan2(M[1, 2], M[2, 2]), ry, np.arctan2(M[0, 1], M[0, 0])]


# ---------------------------------------------------------------- normalization (ANTs)


def to_ants(arr, affine):
    import ants
    lps = np.diag([-1, -1, 1, 1]) @ affine
    sp = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(arr, dtype=np.float32), origin=list(lps[:3, 3]), spacing=list(sp),
                           direction=lps[:3, :3] / sp)


def move_points(xyz, transforms):
    import ants
    p = pd.DataFrame(np.asarray(xyz) * [-1, -1, 1], columns=list("xyz"))
    q = ants.apply_transforms_to_points(3, p, transforms)
    return q[list("xyz")].to_numpy() * [-1, -1, 1]


GRID = [np.arange(-78, 79, 3), np.arange(-112, 77, 3), np.arange(-50, 86, 3)]     # SPM8 bounding box, 3 mm
SHAPE = tuple(len(g) for g in GRID)
GRID_XYZ = np.stack(np.meshgrid(*GRID, indexing="ij"), -1).reshape(-1, 3).astype(float)
GRID_AFFINE = np.array([[3, 0, 0, -78], [0, 3, 0, -112], [0, 0, 3, -50], [0, 0, 0, 1.0]])


def normalize(mean_epi, epi_affine, t1, t1_affine, template, template_affine):
    """Positions (mm, scanner space of the first volume) of every voxel of the MNI grid, and the template-space T1."""
    import ants
    ants.config.set_ants_deterministic(True) if hasattr(ants, "config") and hasattr(
        ants.config, "set_ants_deterministic") else None
    epi = to_ants(mean_epi, epi_affine)
    anat = to_ants(t1, t1_affine)
    tmpl = to_ants(template, template_affine)
    corrected = ants.n4_bias_field_correction(anat, shrink_factor=4)
    co = ants.registration(fixed=corrected, moving=epi, type_of_transform="Rigid", aff_metric="mattes",
                           random_seed=1)
    no = ants.registration(fixed=tmpl, moving=corrected, type_of_transform="SyN", random_seed=1,
                           reg_iterations=(40, 20, 10))
    in_t1 = move_points(GRID_XYZ, no["fwdtransforms"])
    in_epi = move_points(in_t1, co["fwdtransforms"])
    warped = no["warpedmovout"].numpy()
    corr = np.corrcoef(warped[template > template.mean()], template[template > template.mean()])[0, 1]
    for f in set(no["fwdtransforms"] + no["invtransforms"] + co["fwdtransforms"] + co["invtransforms"]):
        if os.path.exists(f):
            os.remove(f)
    a = np.linalg.inv(t1_affine)
    anat_mni = ndimage.map_coordinates(np.asarray(t1, np.float32), (a[:3, :3] @ in_t1.T + a[:3, 3:]), order=1)
    return in_epi, anat_mni.reshape(SHAPE), corr


def resample(data, affine, mats, points):
    """Volumes x grid voxels: each volume read once, trilinearly (SPM8's default), at its realigned position.
    Positions outside the field of view give NaN."""
    inv = np.linalg.inv(affine)
    out = np.empty((data.shape[3], len(points)), np.float32)
    for v in range(data.shape[3]):
        T = inv @ mats[v]
        x = T[:3, :3] @ points.T + T[:3, 3:]
        out[v] = ndimage.map_coordinates(data[..., v].astype(np.float32), x, order=1, mode="constant", cval=np.nan)
    return out


def smooth(vols, fwhm=8.0):
    """8 mm smoothing in MNI space; voxels outside the field of view count as zero, as in spm_smooth."""
    s = fwhm / np.sqrt(8 * np.log(2)) / 3.0
    return np.stack([ndimage.gaussian_filter(np.nan_to_num(v).reshape(SHAPE), s, mode="constant").ravel()
                     for v in vols]).astype(np.float32)


# ---------------------------------------------------------------- first level (spm_fMRI_design, spm_filter, spm_spm)


def hrf(dt, length=32.0):
    u = np.arange(0, length / dt + 1)

    def g(h):
        return stats.gamma.pdf(u, h, scale=1 / dt)
    y = g(6) - g(16) / 6
    return y / y.sum()


def design(ev, motion, screens=True):
    """Epoch regressors for the task conditions, with (`screens`) or without the instruction, bonus and trivia
    screens; then six motion parameters and the constant."""
    dt = TR / 16
    names = [c for c in ["encoding distractor", "encoding immediate", "vocabulary distractor",
                         "vocabulary independent", "probe distractor", "probe immediate"]]
    if screens:
        names += ["instructions", "reward", "trivia"]
    X = []
    for c in names:
        u = np.zeros(NVOL * 16)
        for o, d in zip(ev.onset[ev.condition == c], ev.duration[ev.condition == c]):
            u[int(round(o / dt)):int(round((o + d) / dt))] = 1
        X.append(np.convolve(u, hrf(dt))[:len(u)][::16])
    return np.column_stack(X + [motion, np.ones(NVOL)]), names


def dct_filter(n=NVOL, cutoff=128.0):
    k = int(np.fix(2 * n * TR / cutoff + 1))
    t = np.arange(n)
    return np.column_stack([np.sqrt(2 / n) * np.cos(np.pi * (2 * t + 1) * j / (2 * n)) for j in range(1, k)])


def reml_ar1(Cy, X, nits=32):
    """Covariance of the errors as a mixture of an AR(0.2) process and its derivative (spm_reml, spm_Ce)."""
    n = len(Cy)
    lag = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    a = 0.2
    Q = [a ** lag, np.where(lag > 0, lag * a ** np.maximum(lag - 1, 0), 0.0)]
    h = np.array([np.trace(Cy) / n, 0.0])
    for _ in range(nits):
        iV = np.linalg.inv(h[0] * Q[0] + h[1] * Q[1])
        iVX = iV @ X
        P = iV - iVX @ np.linalg.pinv(X.T @ iVX) @ iVX.T
        PQ = [P @ q for q in Q]
        PC = P @ Cy
        g = np.array([-0.5 * np.trace(q) + 0.5 * np.sum(q.T * PC) for q in PQ]) if False else np.array(
            [-0.5 * np.trace(q) + 0.5 * np.trace(q @ PC) for q in PQ])
        H = np.array([[0.5 * np.sum(p * q.T) for q in PQ] for p in PQ])
        step = np.linalg.solve(H, g)
        h = h + step
        if np.abs(step).max() < 1e-6 * abs(h[0]):
            break
    V = h[0] * Q[0] + h[1] * Q[1]
    return V * n / np.trace(V), h


def first_level(Y, X, names, weights):
    """Y: volumes x voxels, smoothed. Returns the contrast (percent of the grand mean), its t, the mask, and the
    lag-1 autocorrelation of the fitted noise model."""
    g = np.array([v[v > v.mean() / 8].mean() for v in Y])
    mask = (Y > 0.8 * g[:, None]).all(0)
    Ym = Y[:, mask].astype(np.float64) * 100 / g.mean()
    K = dct_filter()
    motion_and_const = slice(len(names), None)
    c = np.array([weights.get(n, 0.0) for n in names] + [0.0] * (X.shape[1] - len(names)))

    def filt(M):
        return M - K @ (K.T @ M)
    KX, KY = filt(X), filt(Ym)
    beta = np.linalg.pinv(KX) @ KY
    res = KY - KX @ beta
    X0 = KX[:, motion_and_const]
    res0 = KY - X0 @ (np.linalg.pinv(X0) @ KY)
    d1, d2 = len(names), NVOL - np.linalg.matrix_rank(np.column_stack([X, K]))
    rss = (res ** 2).sum(0)
    F = ((res0 ** 2).sum(0) - rss) / d1 / (rss / d2)
    use = F > stats.f.isf(0.001, d1, d2)
    q = Ym[:, use] / np.sqrt(rss[use] / d2)
    V, h = reml_ar1(q @ q.T / use.sum(), np.column_stack([X, K]))
    w, U = np.linalg.eigh(V)
    W = (U / np.sqrt(w)) @ U.T
    KX, KY = filt(W @ X), filt(W @ Ym)
    pX = np.linalg.pinv(KX)
    beta = pX @ KY
    rss = ((KY - KX @ beta) ** 2).sum(0)
    con = np.full(len(mask), np.nan)
    tval = np.full(len(mask), np.nan)
    con[mask] = c @ beta
    tval[mask] = con[mask] / np.sqrt(rss / d2 * (c @ (pX @ pX.T) @ c))
    return con, tval, mask, V[0, 1] / V[0, 0]


# ---------------------------------------------------------------- second level (spm_est_smoothness, spm_P_RF)


def resels(mask3, fwhm):
    m = mask3.astype(int)
    P = m.sum()
    E = [(np.minimum(np.take(m, range(1, m.shape[a]), a), np.take(m, range(m.shape[a] - 1), a))) for a in range(3)]
    e = [k.sum() for k in E]

    def both(k, a):
        return np.minimum(np.take(k, range(1, k.shape[a]), a), np.take(k, range(k.shape[a] - 1), a))
    fxy, fxz, fyz = both(E[0], 1), both(E[0], 2), both(E[1], 2)
    c = both(fxy, 2).sum()
    fxy, fxz, fyz = fxy.sum(), fxz.sum(), fyz.sum()
    r = 1 / np.asarray(fwhm)
    return np.array([P - sum(e) + fxy + fxz + fyz - c,
                     r[0] * (e[0] - fxy - fxz + c) + r[1] * (e[1] - fxy - fyz + c) + r[2] * (e[2] - fxz - fyz + c),
                     r[0] * r[1] * (fxy - c) + r[0] * r[2] * (fxz - c) + r[1] * r[2] * (fyz - c),
                     r.prod() * c])


def ec_t(t, v):
    a = 4 * np.log(2)
    b = np.exp(special.gammaln((v + 1) / 2) - special.gammaln(v / 2))
    c = (1 + t ** 2 / v) ** ((1 - v) / 2)
    return np.array([stats.t.sf(t, v), a ** 0.5 / (2 * np.pi) * c, a / (2 * np.pi) ** 1.5 * c * b / (v / 2) ** 0.5 * t,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((v - 1) * t ** 2 / v - 1)])


def group(cons, k_min=20, alpha=0.05):
    """One-sample t over subjects, FWE by random field theory (or Bonferroni where that is lower, as SPM8 does)."""
    from scipy.optimize import brentq
    mask = np.isfinite(cons).all(0)
    d = cons[:, mask]
    n, df = len(d), len(d) - 1
    sd = d.std(0, ddof=1)
    t = np.full(cons.shape[1], np.nan)
    t[mask] = d.mean(0) / (sd / np.sqrt(n))
    z = np.full(cons.shape, np.nan)
    z[:, mask] = (d - d.mean(0)) / sd
    z = z.reshape((n,) + SHAPE)
    G = [np.diff(z, axis=a + 1, append=np.nan) for a in range(3)]
    ok = np.isfinite(G[0]).all(0) & np.isfinite(G[1]).all(0) & np.isfinite(G[2]).all(0)
    g = np.stack([k[:, ok] for k in G])
    L = np.einsum("asv,bsv->vab", g, g) / df
    rimg = np.sqrt(np.clip(np.linalg.det(L), 0, None) / (4 * np.log(2)) ** 3).mean()
    rxyz = np.sqrt(np.einsum("vaa->va", L) / (4 * np.log(2))).mean(0)
    fwhm = 1 / (rimg ** (1 / 3) * rxyz / rxyz.prod() ** (1 / 3))
    R = resels(mask.reshape(SHAPE), fwhm)
    u_rf = brentq(lambda u: (R * ec_t(u, df)).sum() - alpha, 3, 30)
    u_bonf = stats.t.isf(alpha / mask.sum(), df)
    u = min(u_rf, u_bonf)
    lab, m = ndimage.label(np.nan_to_num(t).reshape(SHAPE) > u, structure=ndimage.generate_binary_structure(3, 2))
    lab = lab.ravel()                                                             # 18-neighbours, as spm_bwlabel
    rows = []
    for i in range(1, m + 1):
        v = np.flatnonzero(lab == i)
        p = v[np.argmax(t[v])]
        rows.append(dict(cluster=i, k=len(v), t=t[p], x=GRID_XYZ[p, 0], y=GRID_XYZ[p, 1], z=GRID_XYZ[p, 2]))
    tab = pd.DataFrame(rows, columns=["cluster", "k", "t", "x", "y", "z"])
    tab = tab[tab.k > k_min].sort_values("t", ascending=False).reset_index(drop=True)
    return dict(t=t, mask=mask, df=df, u=u, u_rf=u_rf, u_bonf=u_bonf, fwhm_mm=fwhm * 3, table=tab, label=lab)


def local_maxima(t, u):
    v = np.where(np.isfinite(t), t, -np.inf).reshape(SHAPE)
    return np.flatnonzero(((ndimage.maximum_filter(v, footprint=np.ones((3, 3, 3))) == v) & (v > u)).ravel())


def match(g, peaks=PEAKS, dist=RADIUS):
    """For each peak of Table 1, the suprathreshold cluster (more than 20 voxels) with a peak within `dist` mm: the
    cluster's own maximum, or any local maximum in it."""
    loc = local_maxima(g["t"], g["u"])
    size = g["table"].set_index("cluster").k
    rows = []
    for name, p in peaks.items():
        d = np.linalg.norm(GRID_XYZ - p, axis=1)
        near = [i for i in loc if d[i] <= dist and g["label"][i] in size.index]
        at = np.argmin(d)
        r = dict(region=name, t_at_table1=g["t"][at], max_t_within=np.nanmax(np.where(d <= dist, g["t"], np.nan)))
        if near:
            i = max(near, key=lambda j: g["t"][j])
            c = g["label"][i]
            r.update(found=True, peak_t=g["t"][i], xyz=tuple(int(a) for a in GRID_XYZ[i]), mm=d[i], k=int(size[c]),
                     cluster_max_within=bool(np.linalg.norm(
                         g["table"].set_index("cluster").loc[c, ["x", "y", "z"]].to_numpy(float) - p) <= dist))
        else:
            r.update(found=False)
        rows.append(r)
    return pd.DataFrame(rows).set_index("region")


# ---------------------------------------------------------------- pattern analysis


def sphere(center, radius=RADIUS):
    return np.flatnonzero(np.linalg.norm(GRID_XYZ - np.asarray(center), axis=1) <= radius + 1e-6)


def kept_voxels():
    """Voxels whose time series are kept: within 30 mm of a Table 1 peak, so that a sphere at any matched peak fits."""
    d = np.min([np.linalg.norm(GRID_XYZ - p, axis=1) for p in PEAKS.values()], axis=0)
    return np.flatnonzero(d <= 2 * RADIUS + 1e-6)


def hippocampi():
    """Left and right hippocampus masks (Harvard-Oxford, 25% threshold) on the 3 mm grid, by nearest neighbour."""
    img = read_nifti(HOSPA + ".nii.gz")
    names = pd.read_csv(io.BytesIO(fetch(HOSPA.rsplit("_seg-", 1)[0] + "_dseg.tsv")), sep="\t")
    a = np.linalg.inv(img.affine)
    lab = ndimage.map_coordinates(np.asarray(img.dataobj).astype(np.int16), a[:3, :3] @ GRID_XYZ.T + a[:3, 3:], order=0)
    out = {}
    for side in ("Left", "Right"):
        row = names[names.name.str.contains(side) & names.name.str.contains("Hippocampus")].iloc[0]
        out[side.lower() + " hippocampus"] = np.flatnonzero(lab == row["index"])
    return out


def center(P):
    """Remove each voxel's mean over the volumes given, then each volume's mean over voxels."""
    P = P - P.mean(0, keepdims=True)
    return P - P.mean(1, keepdims=True)


def rates_to_dprime(hits, n1, fas, n0):
    h = np.clip(hits, 0.5, n1 - 0.5) / n1                       # rates of 0 or 1 moved by half a count: standard choice
    f = np.clip(fas, 0.5, n0 - 0.5) / n0
    return stats.norm.ppf(h) - stats.norm.ppf(f)


def svm(K, y, C):
    from sklearn.svm import SVC
    return SVC(kernel="precomputed", C=C, tol=1e-3).fit(K, y)


CENTERINGS = {"block": "each block", "all": "all four blocks", "set": "training and testing set each"}
COSTS = {"C=1": 1.0, "hard": 1e6}
FOLDS = {"two": [((0, 0), (1, 1)), ((1, 1), (0, 0))],
         "four": [((i, j), (1 - i, 1 - j)) for i in (0, 1) for j in (0, 1)]}


def discriminate(D, I, centering, cost):
    """D, I: the two blocks (44 x voxels) of the distractor-condition and the independent vocabulary task. Returns, for
    both fold schemes, d' from pooled counts and d' averaged over folds, and the accuracy."""
    D, I = [d.astype(np.float64) for d in D], [i.astype(np.float64) for i in I]
    if centering == "block":
        D, I = [center(d) for d in D], [center(i) for i in I]
    elif centering == "all":
        a = center(np.vstack(D + I))
        D, I = [a[:44], a[44:88]], [a[88:132], a[132:]]
    y = np.r_[np.ones(44), np.zeros(44)]
    res, done = {}, {}
    for name, folds in FOLDS.items():
        H = F = 0
        ds = []
        for tr, te in folds:
            if (tr, te) not in done:
                A, B = np.vstack([D[tr[0]], I[tr[1]]]), np.vstack([D[te[0]], I[te[1]]])
                if centering == "set":
                    A, B = center(A), center(B)
                m = svm(A @ A.T, y, cost)
                pr = m.predict(B @ A.T)
                done[(tr, te)] = pr[:44].sum(), pr[44:].sum()
            h, f = done[(tr, te)]
            H, F = H + h, F + f
            ds.append(rates_to_dprime(h, 44, f, 44))
        n = 44 * len(folds)
        res[name] = dict(pooled=rates_to_dprime(H, n, F, n), mean=np.mean(ds), acc=(H + n - F) / (2 * n))
    return res


def classify_encoding(D, I, E, centering, cost, train, own_mean):
    """Proportion of encoding volumes classified as the distractor-condition vocabulary task: blocks x volumes, averaged
    over the classifiers. E: encoding blocks (volumes x voxels). `train`: "all" four blocks, or the training "folds"
    (first blocks, second blocks). `own_mean`: encoding volumes centered on their own block's voxel means, or on the
    training data's."""
    D, I = [d.astype(np.float64) for d in D], [i.astype(np.float64) for i in I]
    E = [e.astype(np.float64) for e in E]
    sets = [([0, 1], [0, 1])] if train == "all" else [([0], [0]), ([1], [1])]
    whole = np.vstack(D + I).mean(0)
    out = []
    for a, b in sets:
        X = [D[i] for i in a] + [I[i] for i in b]
        y = np.r_[np.ones(44 * len(a)), np.zeros(44 * len(b))]
        if centering == "block":
            mu = np.mean([x.mean(0) for x in X], axis=0)
            X = np.vstack([x - x.mean(0) for x in X])
        else:
            mu = whole if centering == "all" else np.vstack(X).mean(0)
            X = np.vstack(X) - mu
        X = X - X.mean(1, keepdims=True)
        m = svm(X @ X.T, y, cost)
        p = []
        for e in E:
            z = e - (e.mean(0) if own_mean else mu)
            z = z - z.mean(1, keepdims=True)
            p.append(m.predict(z @ X.T))
        out.append(p)
    return np.mean(out, axis=0)


def signed_rank(x, mu=0.0):
    """One-tailed Wilcoxon signed-rank test of x > mu, with the normal approximation (MATLAB's signrank gives the Z)."""
    d = np.asarray(x, float) - mu
    d = d[d != 0]
    if len(d) == 0:
        return 0.0, 0.5
    r = stats.rankdata(np.abs(d))
    n = len(d)
    ties = np.unique(r, return_counts=True)[1]
    s = np.sqrt((n * (n + 1) * (2 * n + 1) - (ties ** 3 - ties).sum() / 2) / 24)
    z = (r[d > 0].sum() - n * (n + 1) / 4) / s
    return z, stats.norm.sf(z)


# ---------------------------------------------------------------- one subject


def process(job):
    """Everything needed from one recording: contrast maps for both readings of the design, and the unsmoothed
    normalized time series of the kept voxels and the hippocampi."""
    sub, bold, t1, events, voxels, template, template_affine = job
    t0 = time.time()
    img = read_nifti(bold)
    data, aff = np.asarray(img.dataobj), img.affine
    del img
    anat = read_nifti(t1)
    mats, par = realign(data, aff)
    t1_ = time.time()
    first = np.array([ndimage.affine_transform(data[..., v].astype(np.float32), *_inv_vox(aff, mats[v]), order=1)
                      for v in range(0, NVOL, 8)]).mean(0)
    points, anat_mni, corr = normalize(first, aff, np.asarray(anat.dataobj, dtype=np.float32), anat.affine,
                                       template, template_affine)
    t2 = time.time()
    Y = resample(data, aff, mats, points)
    del data
    series = Y[:, voxels].copy()
    mean_mni = Y.mean(0).reshape(SHAPE)
    Y = smooth(Y)
    out = dict(sub=sub, motion=par, series=series, anat=anat_mni.astype(np.float32), epi=mean_mni, corr=corr)
    weights = {"encoding distractor": 0.5, "encoding immediate": 0.5}
    for label, ev in events.items():
        for screens in (True, False):
            X, names = design(ev, par, screens)
            con, tv, mask, rho = first_level(Y, X, names, weights)
            out[label, screens] = dict(con=con.astype(np.float32), t=tv.astype(np.float32), rho=rho, n=int(mask.sum()))
    out["seconds"] = (round(t1_ - t0), round(t2 - t1_), round(time.time() - t2))
    return out


def _inv_vox(aff, M):
    T = np.linalg.inv(aff) @ M @ aff
    return T[:3, :3], T[:3, 3]
E
cd $TMPDIR/w; cat > t1.py <<'E'
import os,sys
for k in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]: os.environ[k]="1"
sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,pickle,time,resource
subs=sys.argv[2:]
from concurrent.futures import ProcessPoolExecutor
F=o.list_files(); tm=o.read_nifti(o.SPM8+"canonical/avg152T1.nii"); T=np.asarray(tm.dataobj,dtype=np.float32)
hp=o.hippocampi(); print({k:len(v) for k,v in hp.items()},len(o.sphere((0,2,1))),len(o.kept_voxels()),o.SHAPE)
vox=np.unique(np.r_[o.kept_voxels(),*hp.values()])
def job(s):
    ev=o.label_events(o.read_tsv(F,f"{s}/func/{s}_task-OP_events.tsv"))
    return (s,F[f"{s}/func/{s}_task-OP_bold.nii.gz"]["url"],F[f"{s}/anat/{s}_T1w.nii.gz"]["url"],{"own":ev},vox,T,tm.affine)
def run(s):
    r=o.process(job(s)); pickle.dump(r,open(f"r_{s}.pkl","wb")); print(s,r["seconds"],"corr",round(r["corr"],3),"rho",r["own",True]["rho"],r["own",True]["n"],"maxmot",np.abs(r["motion"]).max(0).round(3),"max t",np.nanmax(r["own",True]["t"]),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,flush=True)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: list(ex.map(run,subs))
E
time v/bin/python t1.py $OLDPWD/entries/bursley-2016 sub-01 sub-02 sub-03 sub-05; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t1.py", line 8, in <module>
    hp=o.hippocampi(); print({k:len(v) for k,v in hp.items()},len(o.sphere((0,2,1))),len(o.kept_voxels()),o.SHAPE)
  File "entries/bursley-2016/offline.py", line 442, in hippocampi
    img = read_nifti(HOSPA + ".nii.gz")
  File "entries/bursley-2016/offline.py", line 71, in read_nifti
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/filebasedimages.py", line 576, in from_bytes
    return klass.from_stream(io.BytesIO(bytestring))
           ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/filebasedimages.py", line 551, in from_stream
    return klass.from_file_map(klass._filemap_from_iobase(io_obj))
           ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/analyze.py", line 963, in from_file_map
    header = klass.header_class.from_fileobj(hdrf)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/nifti1.py", line 861, in from_fileobj
    hdr = klass(raw_str, endianness, check)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/nifti1.py", line 848, in __init__
    super().__init__(binaryblock, endianness, check)
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
H=tpl-MNI152NLin6Asym_atlas-HOSPA; C=318c81a96ed68654e4f07f369866060b538daedd; for f in ${H}_seg-th25_res-2_dseg.nii.gz ${H}_dseg.tsv; do curl -s https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/$C/$f | head -c 700; echo; curl -sI https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/$f | grep -i "HTTP\|version\|etag\|length"; done
```

Result: the fetched text is not kept.

**Agent**

The atlas is a git-annex pointer on GitHub, so I'll read the pinned S3 object version and check its MD5.

**Agent calls Bash**

```bash
v=$TMPDIR/w/v/bin/python; $v - <<'E'
p='entries/bursley-2016/offline.py'; s=open(p).read()
a=s.index('HOSPA = ('); b=s.index('TR, NVOL')
s=s[:a]+'''_TF = "tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOSPA_"                      # Harvard-Oxford subcortical atlas
HOSPA = "https://templateflow.s3.amazonaws.com/" + _TF + "seg-th25_res-2_dseg.nii.gz?versionId=bEM5qIExG.Of0GUl0MIv2cUcROSISFPz"
HOSPA_MD5 = "548ff520a41f3350a53932a03910cf13"                                    # the git-annex key at TF_COMMIT
HOSPA_NAMES = "https://raw.githubusercontent.com/templateflow/" + _TF.replace("/", "/" + TF_COMMIT + "/") + "dseg.tsv"
'''+s[b:]
s=s.replace('''    img = read_nifti(HOSPA + ".nii.gz")
    names = pd.read_csv(io.BytesIO(fetch(HOSPA.rsplit("_seg-", 1)[0] + "_dseg.tsv")), sep="\\t")
''','''    raw = fetch(HOSPA)
    assert hashlib.md5(raw).hexdigest() == HOSPA_MD5
    img = nib.Nifti1Image.from_bytes(gzip.decompress(raw))
    names = pd.read_csv(io.BytesIO(fetch(HOSPA_NAMES)), sep="\\t")
''').replace("import gzip\n","import gzip\nimport hashlib\n")
s=s.replace('''        g = np.array([-0.5 * np.trace(q) + 0.5 * np.sum(q.T * PC) for q in PQ]) if False else np.array(
            [-0.5 * np.trace(q) + 0.5 * np.trace(q @ PC) for q in PQ])
''','''        g = np.array([-0.5 * np.trace(q) + 0.5 * np.sum(q * PC.T) for q in PQ])
''')
open(p,'w').write(s)
E
cd $TMPDIR/w;  time v/bin/python t1.py $OLDPWD/entries/bursley-2016 sub-01 sub-02 sub-03 sub-05 2>&1 | tail -30; date -u
```

```
{'left hippocampus': 205, 'right hippocampus': 202} 515 15650 (53, 63, 46)
entries/bursley-2016/offline.py:162: RuntimeWarning: invalid value encountered in scalar divide
  if (last - ss) / last < 1e-5:
entries/bursley-2016/offline.py:162: RuntimeWarning: invalid value encountered in scalar divide
  if (last - ss) / last < 1e-5:
entries/bursley-2016/offline.py:162: RuntimeWarning: invalid value encountered in scalar divide
  if (last - ss) / last < 1e-5:
entries/bursley-2016/offline.py:162: RuntimeWarning: invalid value encountered in scalar divide
  if (last - ss) / last < 1e-5:
sub-01 (16, 177, 16) corr 0.358 rho 0.42395866761106615 63601 maxmot [0.007 0.008 0.019 0.001 0.001 0.   ] max t 10.474399 2.69136
sub-02 (17, 176, 17) corr 0.337 rho 0.38319882295130386 64703 maxmot [0.008 0.014 0.044 0.001 0.    0.   ] max t 11.784016 2.790432
sub-03 (18, 176, 17) corr 0.398 rho 0.42336990780459105 67658 maxmot [0.018 0.03  0.03  0.001 0.    0.   ] max t 10.746181 2.829996
sub-05 (19, 179, 17) corr 0.493 rho 0.3736389341684495 70051 maxmot [0.024 0.031 0.085 0.001 0.001 0.   ] max t 9.723942 2.875252

real	3m37.200s
user	13m36.787s
sys	0m12.606s
Wed Dec 30 19:46:32 UTC 2026
Shell cwd was reset to
```

**Agent**

Two things to check: estimated head motion is suspiciously small (the volumes may have been realigned before deposit), and the normalization correlation is low.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > look.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,pickle
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy import ndimage
tm=o.read_nifti(o.SPM8+"canonical/avg152T1.nii"); T=np.asarray(tm.dataobj,dtype=np.float32); print(tm.affine)
a=np.linalg.inv(tm.affine); t=ndimage.map_coordinates(T,a[:3,:3]@o.GRID_XYZ.T+a[:3,3:],order=1).reshape(o.SHAPE)
S=[s for s in sys.argv[2:]]
fig,ax=plt.subplots(2*len(S)+1,5,figsize=(11,5*len(S)+2))
def show(r,v,lab):
    ims=[v[26],v[16],v[:,30],v[:,:,17],v[:,:,30]]
    ts=[t[26],t[16],t[:,30],t[:,:,17],t[:,:,30]]
    for x,i,j in zip(ax[r],ims,ts): x.imshow(i.T,origin="lower",cmap="gray"); x.contour(j.T,[t.max()*.45],colors="r",linewidths=.6); x.axis("off")
    ax[r,0].set_title(lab,fontsize=7)
show(0,t,"template")
for k,s in enumerate(S):
    r=pickle.load(open(f"r_{s}.pkl","rb")); show(2*k+1,r["anat"],s); show(2*k+2,np.nan_to_num(r["epi"]),s)
plt.tight_layout(pad=.2); plt.savefig("look.png",dpi=70)
E
v/bin/python look.py $OLDPWD/entries/bursley-2016 sub-01 sub-02
cat > rt.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np
from scipy import ndimage
F=o.list_files(); im=o.read_nifti(F["sub-30/func/sub-30_task-OP_bold.nii.gz"]["url"]); d=np.asarray(im.dataobj)
# synthetic motion
v0=d[...,0].astype(float); vs=[v0]; true=[]
for p in ([.3,-.5,.8,.01,-.005,.008],[0,1.5,0,0,0.02,0]):
    M=o.rigid(np.array(p)); T=np.linalg.inv(im.affine)@np.linalg.inv(M)@im.affine
    vs.append(ndimage.affine_transform(v0,T[:3,:3],T[:3,3],order=3)); true.append(M)
m,p=o.realign(np.stack(vs,-1),im.affine)
for a,b in zip(true,m[1:]): print(np.round(a,3),"\n",np.round(b,3))
sub=d[...,::40]; m,p=o.realign(sub,im.affine); print(p.round(3))
# edge zeros: volumes resampled earlier have exact zeros at edges, varying over time
print("zero voxels at each border per volume",[(sub[0]==0).mean(0).mean(0).round(2).tolist()][:1], (d[:,:,0]==0).mean((0,1))[::80],(d[:,:,-1]==0).mean((0,1))[::80])
E
v/bin/python rt.py $OLDPWD/entries/bursley-2016
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/look.png"
}
```

```
[[  -2.    0.    0.   90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]]
entries/bursley-2016/offline.py:162: RuntimeWarning: invalid value encountered in scalar divide
  if (last - ss) / last < 1e-5:
[[ 1.     0.008 -0.005  0.3  ]
 [-0.008  1.     0.01  -0.5  ]
 [ 0.005 -0.01   1.     0.8  ]
 [ 0.     0.     0.     1.   ]] 
 [[ 1.     0.008 -0.005  0.292]
 [-0.008  1.     0.01  -0.498]
 [ 0.005 -0.01   1.     0.803]
 [ 0.     0.     0.     1.   ]]
[[ 1.    0.    0.02  0.  ]
 [ 0.    1.    0.    1.5 ]
 [-0.02  0.    1.    0.  ]
 [ 0.    0.    0.    1.  ]] 
 [[ 1.000e+00  0.000e+00  2.000e-02 -1.000e-03]
 [-0.000e+00  1.000e+00  0.000e+00  1.497e+00]
[... 18 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
v=$TMPDIR/w/v/bin/python; $v - <<'E'
p='entries/bursley-2016/offline.py'; s=open(p).read()
s=s.replace('''    corrected = ants.n4_bias_field_correction(anat, shrink_factor=4)
''','''    anat = ants.resample_image(ants.smooth_image(anat, 1.0, sigma_in_physical_coordinates=True), (2, 2, 2), False, 0)
    corrected = ants.n4_bias_field_correction(anat, shrink_factor=2)      # registration at 2 mm, the template's grid
''').replace('''    ants.config.set_ants_deterministic(True) if hasattr(ants, "config") and hasattr(
        ants.config, "set_ants_deterministic") else None
''','').replace("    b = sample(ref, x)\n    keep","    b = sample(ref, x)\n    keep",1)
s=s.replace("            if (last - ss) / last < 1e-5:","            if np.isfinite(last) and (last - ss) / last < 1e-5:")
s=s.replace('''# ---------------------------------------------------------------- second level''','''def timing_check(Y, orders, shifts=range(-12, 13, 2)):
    """Mean variance explained by the task regressors (all blocks, no motion terms), over every tenth voxel of the
    brain, for each order of tasks, and for each order with the regressors shifted in time (in volumes)."""
    m = np.flatnonzero((Y > 0.8 * np.array([v[v > v.mean() / 8].mean() for v in Y])[:, None]).all(0))[::10]
    K = dct_filter()
    Z = Y[:, m].astype(np.float64)
    Z = Z - Z.mean(0)
    Z = Z - K @ (K.T @ Z)
    out = {}
    for name, ev in orders.items():
        X = design(ev, np.zeros((NVOL, 0)))[0][:, :-1]
        for s in shifts:
            S = np.roll(X, s, axis=0)
            S = S - S.mean(0)
            q = np.linalg.qr(S - K @ (K.T @ S))[0]
            out[name, s] = ((q.T @ Z) ** 2).sum() / (Z ** 2).sum()
    return pd.Series(out)


# ---------------------------------------------------------------- second level''',1)
s=s.replace('''    sub, bold, t1, events, voxels, template, template_affine = job
''','''    sub, bold, t1, events, orders, voxels, template, template_affine = job
''').replace('''    weights = {"encoding''','''    out["timing"] = timing_check(Y, orders)
    weights = {"encoding''')
s=s.replace('''normalized time series of the kept voxels and the hippocampi."""''','''normalized time series of the kept voxels and the hippocampi. `events`: the block tables to model; `orders`: the two
    task orders, for the timing check."""''')
open(p,'w').write(s)
s=open(__import__("os").environ["TMPDIR"]+'/w/t1.py').read()
s=s.replace('''{"own":ev},vox''','''EV(s),{"A":ORD["sub-01"],"B":ORD["sub-02"]},vox''').replace("def job(s):",'''ORD={s:o.label_events(o.read_tsv(F,f"{s}/func/{s}_task-OP_events.tsv")) for s in ("sub-01","sub-02")}
def EV(s):
    e={"own":o.label_events(o.read_tsv(F,f"{s}/func/{s}_task-OP_events.tsv"))}
    if s=="sub-11": e["sub-07"]=o.label_events(o.read_tsv(F,"sub-07/func/sub-07_task-OP_events.tsv"))
    return e
def job(s):''')
s=s.replace('"max t"','"order",r["timing"].xs(0,level=1).round(4).to_dict(),"max t"')
open(__import__("os").environ["TMPDIR"]+'/w/t1.py','w').write(s)
E
cd $TMPDIR/w; time v/bin/python t1.py $OLDPWD/entries/bursley-2016 sub-11 sub-02 sub-03 sub-05 2>&1 | tail -30; date -u
```

```
{'left hippocampus': 205, 'right hippocampus': 202} 515 15650 (53, 63, 46)
sub-02 (17, 140, 19) corr 0.464 rho 0.3782464383143766 66498 maxmot [0.008 0.014 0.044 0.001 0.    0.   ] order {'A': 0.0866, 'B': 0.119} max t 12.0027685 2.75892
sub-05 (19, 138, 20) corr 0.728 rho 0.3714564943498287 70544 maxmot [0.024 0.031 0.085 0.001 0.001 0.   ] order {'A': 0.0679, 'B': 0.0543} max t 9.892642 2.880712
sub-03 (18, 140, 19) corr 0.659 rho 0.41223608078176394 69817 maxmot [0.018 0.03  0.03  0.001 0.    0.   ] order {'A': 0.0783, 'B': 0.0608} max t 10.987517 2.880264
sub-11 (17, 137, 26) corr 0.746 rho 0.4308964898650577 69149 maxmot [0.015 0.041 0.064 0.001 0.    0.   ] order {'A': 0.0779, 'B': 0.05} max t 5.8978796 2.837376

real	3m2.624s
user	11m22.031s
sys	0m13.036s
Wed Dec 30 19:50:14 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prof.py <<'E'
import os,sys
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,ants,time
for n in ["n4_bias_field_correction","registration","apply_transforms_to_points","resample_image","smooth_image"]:
    def w(f,n):
        def g(*a,**k):
            t=time.time(); r=f(*a,**k); print(n,k.get("type_of_transform",""),round(time.time()-t,1),flush=True); return r
        return g
    setattr(ants,n,w(getattr(ants,n),n))
F=o.list_files(); s="sub-05"; im=o.read_nifti(F[f"{s}/func/{s}_task-OP_bold.nii.gz"]["url"]); a=o.read_nifti(F[f"{s}/anat/{s}_T1w.nii.gz"]["url"]); tm=o.read_nifti(o.SPM8+"canonical/avg152T1.nii")
m=np.asarray(im.dataobj[...,::8]).mean(-1)
p,_,c=o.normalize(m,im.affine,np.asarray(a.dataobj,dtype=np.float32),a.affine,np.asarray(tm.dataobj,dtype=np.float32),tm.affine); print(c)
E
v/bin/python prof.py $OLDPWD/entries/bursley-2016
```

```
smooth_image  0.5
resample_image  0.9
n4_bias_field_correction  57.7
registration Rigid 3.1
registration SyN 25.4
apply_transforms_to_points  0.1
apply_transforms_to_points  0.0
0.7274317794840289
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -i 's/    corrected = ants.n4_bias_field_correction(anat, shrink_factor=2)      # registration at 2 mm, the template.s grid/    corrected = ants.n4_bias_field_correction(anat, shrink_factor=4,        # registration at 2 mm, the template'"'"'s grid\n                                              convergence=dict(iters=[30, 30, 20], tol=1e-6))/' entries/bursley-2016/offline.py; grep -n -A1 n4_bias entries/bursley-2016/offline.py
cd $TMPDIR/w; S=$(v/bin/python -c "
import json;F=json.load(open('files.json'))['data']['snapshot']['files']
print(*sorted({f['filename'][:6] for f in F if f['filename'].endswith('bold.nii.gz')}-{'sub-07'}))"); time v/bin/python t1.py $OLDPWD/entries/bursley-2016 $S 2>&1 | cut -c1-330; date -u
```

```
206:    corrected = ants.n4_bias_field_correction(anat, shrink_factor=4,        # registration at 2 mm, the template's grid
207-                                              convergence=dict(iters=[30, 30, 20], tol=1e-6))
{'left hippocampus': 205, 'right hippocampus': 202} 515 15650 (53, 63, 46)
sub-03 (18, 46, 17) corr 0.665 rho 0.41161898442128225 69718 maxmot [0.018 0.03  0.03  0.001 0.    0.   ] order {'A': 0.081, 'B': 0.062} max t 11.005416 2.919932
sub-02 (17, 48, 17) corr 0.465 rho 0.3784770710224435 66502 maxmot [0.008 0.014 0.044 0.001 0.    0.   ] order {'A': 0.0854, 'B': 0.1155} max t 11.961491 2.842072
sub-01 (16, 51, 18) corr 0.604 rho 0.4174963131225967 66268 maxmot [0.007 0.008 0.019 0.001 0.001 0.   ] order {'A': 0.0618, 'B': 0.0464} max t 10.378398 2.766588
sub-05 (19, 52, 19) corr 0.728 rho 0.3707968810641209 70571 maxmot [0.024 0.031 0.085 0.001 0.001 0.   ] order {'A': 0.0684, 'B': 0.0545} max t 9.848063 2.924
sub-08 (16, 46, 18) corr 0.61 rho 0.39629887073647163 68968 maxmot [0.019 0.01  0.028 0.    0.001 0.   ] order {'A': 0.0823, 'B': 0.119} max t 11.292498 2.85956
sub-06 (16, 50, 19) corr 0.62 rho 0.42395925518606137 69372 maxmot [0.024 0.022 0.03  0.001 0.001 0.   ] order {'A': 0.0545, 'B': 0.0827} max t 12.001839 2.919932
sub-10 (17, 49, 17) corr 0.698 rho 0.31710205856028884 67483 maxmot [0.021 0.017 0.054 0.    0.001 0.   ] order {'A': 0.0566, 'B': 0.1079} max t 11.349692 2.845768
sub-11 (17, 50, 25) corr 0.749 rho 0.4309806982855803 69144 maxmot [0.015 0.041 0.064 0.001 0.    0.   ] order {'A': 0.0774, 'B': 0.0495} max t 5.936751 2.924
sub-12 (17, 45, 17) corr 0.643 rho 0.40780931587149993 67476 maxmot [0.007 0.011 0.029 0.    0.    0.   ] order {'A': 0.0691, 'B': 0.1279} max t 13.120113 2.85956
sub-13 (18, 48, 17) corr 0.587 rho 0.35225027936100356 71530 maxmot [0.01  0.017 0.047 0.001 0.    0.   ] order {'A': 0.0603, 'B': 0.0942} max t 12.371099 2.960404
sub-14 (18, 46, 19) corr 0.556 rho 0.28830190167673625 68803 maxmot [0.018 0.01  0
[... 29 more lines not kept]
```

**Agent**

Every other recording matches its own task order. Next: the group map, the full set of pattern-analysis readings, and a look at the two lowest-correlation normalizations.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python look.py $OLDPWD/entries/bursley-2016 sub-30 sub-38 sub-37; cat > grp.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,pickle,glob,pandas as pd,time
pd.set_option("display.width",220)
R={f[2:8]:pickle.load(open(f,"rb")) for f in sorted(glob.glob("r_sub-*.pkl"))}
subs=[s for s in R]; print(len(subs))
def C(scr,k="con",dup=False):
    L=[R[s][("sub-07" if s=="sub-11" else "own"),scr][k] for s in subs]
    if dup: L.append(R["sub-11"]["own",scr][k])
    return np.array(L)
for scr in (True,False):
  for dup in (False,True):
    g=o.group(C(scr,dup=dup)); print("screens",scr,"dup",dup,"u",g["u"],g["u_rf"],g["u_bonf"],"fwhm",g["fwhm_mm"],"mask",g["mask"].sum(),"max",np.nanmax(g["t"]))
    print(g["table"].head(14).to_string()); print(o.match(g).to_string())
E
v/bin/python grp.py $OLDPWD/entries/bursley-2016
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/look.png"
}
```

```
Exit code 1
[[  -2.    0.    0.   90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/grp.py", line 2, in <module>
    import offline as o,numpy as np,pickle,glob,pandas as pd,time
  File "entries/bursley-2016/offline.py", line 25, in <module>
    import nibabel as nib
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/__init__.py", line 41, in <module>
    from . import analyze as ana
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/analyze.py", line 93, in <module>
    from .spatialimages import HeaderDataError, HeaderTypeError, SpatialHeader, SpatialImage
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/spatialimages.py", line 143, in <module>
    from .dataobj_images import DataobjImage
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/dataobj_images.py", line 19, in <module>
    from .filebasedimages import FileBasedHeader, FileBasedImage
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/filebasedimages.py", line 20, in <module>
    from .filename_parser import TypesFilenamesError, _stringify_path, splitext_addext, types_filenames
[... 43 more lines not kept]
```

Result: no output.

**Agent**

Normalization is fine even in the worst cases. The group script failed only because I named it `grp.py`, which shadows a standard library module, so I'm renaming it.

**Agent calls Bash**

```bash
cd $TMPDIR/w; mv grp.py group_dev.py; v/bin/python group_dev.py $OLDPWD/entries/bursley-2016; date -u
```

```
34
screens True dup False u 5.466283309174859 5.466283309174859 5.796736041398301 fwhm [15.88951587 15.9651478  13.81447332] mask 56963 max 22.911958997739124
   cluster     k          t     x     y     z
0        4  4934  22.911959 -24.0 -94.0   4.0
1        9    62  10.149308  21.0 -31.0   1.0
2        5    69   9.929647 -21.0 -31.0  -2.0
3        6    97   9.384736  -3.0  14.0  64.0
4        2   383   8.427930 -51.0  11.0  37.0
5        3    77   7.746181 -36.0  29.0  -2.0
6       11   114   7.641700  48.0  14.0  34.0
                  t_at_table1  max_t_within  found   peak_t            xyz   mm      k cluster_max_within
region                                                                                                   
PrC                  0.515826      8.083399  False      NaN            NaN  NaN    NaN                NaN
left MFG             1.804036      4.235134  False      NaN            NaN  NaN    NaN                NaN
left DLPFC           7.529685      8.427930   True  8.42793  (-51, 11, 37)  3.0  383.0               True
right precentral     3.014319      4.122877  False      NaN            NaN  NaN    NaN                NaN
screens True dup True u 5.422914907992582 5.422914907992582 5.761913934527233 fwhm [15.98316603 16.0648602  13.90946426] mask 56963 max 22.005463813952176
   cluster     k          t     x     y     z
0        4  4899  22.005464 -24.0 -94.0   4.0
1        6   104   9.607380  -3.0  14.0  64.0
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mv.py <<'E'
import os,sys
os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,pickle,glob,pandas as pd,time,itertools
from concurrent.futures import ProcessPoolExecutor
F=o.list_files(); hp=o.hippocampi(); vox=np.unique(np.r_[o.kept_voxels(),*hp.values()])
rois={**{k:o.sphere(p) for k,p in o.PEAKS.items()},**hp}
def run(a):
    s,evs=a; r=pickle.load(open(f"r_{s}.pkl","rb")); ev=o.label_events(o.read_tsv(F,f"{evs}/func/{evs}_task-OP_events.tsv"))
    out=[]
    for name,ix in rois.items():
        Y=r["series"][:,np.searchsorted(vox,ix)]; nan=~np.isfinite(Y).all(0); Y=np.where(nan,0,Y)
        B=lambda c,k: [Y[v[k:]] for v in o.block_volumes(ev,c)]
        D,I=B("vocabulary distractor",4),B("vocabulary independent",4); E=B("encoding distractor",0)+B("encoding immediate",0)
        for cen,(cn,C) in itertools.product(o.CENTERINGS,o.COSTS.items()):
            x=o.discriminate(D,I,cen,C)
            for f in x:
                for h in x[f]: out.append((evs,name,"disc",cen,cn,f,h,x[f][h]))
            for tr,own in itertools.product(["all","folds"],[True,False]):
                out.append((evs,name,"enc",cen,cn,tr,own,o.classify_encoding(D,I,E,cen,C,tr,own)))
    return evs,out,int(nan.sum())
if __name__=="__main__":
    subs=[f[2:8] for f in sorted(glob.glob("r_sub-*.pkl"))]; t=time.time()
    with ProcessPoolExecutor(4) as ex: res=list(ex.map(run,[(s,"sub-07" if s=="sub-11" else s) for s in subs]+[("sub-11","sub-11")]))
    print(time.time()-t); pickle.dump(res,open("mv.pkl","wb"))
E
v/bin/python mv.py $OLDPWD/entries/bursley-2016; cat > mvs.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,pickle,pandas as pd
from scipy import stats
pd.set_option("display.width",250); pd.set_option("display.max_rows",500)
res=pickle.load(open("mv.pkl","rb"))[:34]
a=pd.DataFrame([x for r in res for x in r[1]],columns="sub roi an cen C a b v".split())
d=a[a.an=="disc"]; d=d[d.b!="acc"]
def f(v):
    v=np.array(list(v),float); z,p=o.signed_rank(v); return f"{v.mean():+.2f}±{v.std(ddof=1)/len(v)**.5:.2f} Z{z:+.2f} p{p:.3f}"
print(d.groupby(["cen","C","a","b","roi"]).v.agg(f).unstack().to_string())
e=a[(a.an=="enc")&a.roi.isin(["left DLPFC","PrC"])]
rows=[]
for (roi,cen,C,tr,own),g in e.groupby(["roi","cen","C","a","b"]):
    V=np.stack(g.v.values)
    for drop in (4,0):
        P=V[:,:2,drop:]; pc=100*P.mean((1,2)); z,p=o.signed_rank(pc,50); pv=P.mean((0,1)); r=stats.pearsonr(np.arange(len(pv)),pv,alternative="greater")
        rows.append((roi,cen,C,tr,own,drop,pc.mean(),pc.std(ddof=1)/34**.5,z,p,r[0],r[1]))
print(pd.DataFrame(rows,columns="roi cen C train own drop pct se Z p r p_r".split()).round(3).to_string())
E
v/bin/python mvs.py $OLDPWD/entries/bursley-2016
```

```
Exit code 143
Command timed out after 1h 0m 0s
```

**Agent**

That hung inside libsvm and used up an hour. From now on SVM work gets a hard timeout. Next I'm timing single fits to find which setting doesn't converge.

**Agent calls Bash**

```bash
date -u; pkill -f mv.py; cd $TMPDIR/w; cat > ts.py <<'E'
import os,sys
os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,pickle,time,warnings
from sklearn.svm import SVC
F=o.list_files(); hp=o.hippocampi(); vox=np.unique(np.r_[o.kept_voxels(),*hp.values()])
s="sub-05"; r=pickle.load(open(f"r_{s}.pkl","rb")); ev=o.label_events(o.read_tsv(F,f"{s}/func/{s}_task-OP_events.tsv"))
for n,ix in {"DLPFC":o.sphere((-51,8,37)),"PrC":o.sphere((-18,-82,40)),"hipL":hp["left hippocampus"]}.items():
    Y=np.nan_to_num(r["series"][:,np.searchsorted(vox,ix)]).astype(float)
    D=[Y[v[4:]] for v in o.block_volumes(ev,"vocabulary distractor")]; I=[Y[v[4:]] for v in o.block_volumes(ev,"vocabulary independent")]
    for cen in ("block","all"):
      for nb in (1,2):
        X=D[:nb]+I[:nb]; X=o.center(np.vstack(X)) if cen=="all" else np.vstack([o.center(x) for x in X]); y=np.repeat([1,0],44*nb)
        K=X@X.T; sc=np.trace(K)/len(K)
        for C in (1.,1e6):
            for scale in (1,sc):
                t=time.time()
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore"); m=SVC(kernel="precomputed",C=C*scale,tol=1e-3,max_iter=200000).fit(K/scale,y)
                print(n,cen,nb,"C",C,"scaled",scale!=1,round(time.time()-t,3),"iter",m.n_iter_,"max alpha*",np.abs(m.dual_coef_).max()/scale,"trainacc",(m.predict(K/scale)==y).mean(),"meanK",round(sc),flush=True)
E
timeout 100 v/bin/python ts.py $OLDPWD/entries/bursley-2016
```

```
Exit code 143
Wed Dec 30 21:05:03 UTC 2026
```

**Agent**

`pkill` matched its own shell, so nothing ran. Rerunning the timing script.

**Agent calls Bash**

```bash
ps aux | grep -c "[v]/bin/python"; ls $TMPDIR/w/ts.py 2>&1; cd $TMPDIR/w; cat > ts.py <<'E'
import os,sys
os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,pickle,time,warnings
from sklearn.svm import SVC
F=o.list_files(); hp=o.hippocampi(); vox=np.unique(np.r_[o.kept_voxels(),*hp.values()])
s="sub-05"; r=pickle.load(open(f"r_{s}.pkl","rb")); ev=o.label_events(o.read_tsv(F,f"{s}/func/{s}_task-OP_events.tsv"))
for n,ix in {"DLPFC":o.sphere((-51,8,37)),"hipL":hp["left hippocampus"]}.items():
    Y=np.nan_to_num(r["series"][:,np.searchsorted(vox,ix)]).astype(float)
    D=[Y[v[4:]] for v in o.block_volumes(ev,"vocabulary distractor")]; I=[Y[v[4:]] for v in o.block_volumes(ev,"vocabulary independent")]
    for cen in ("block","all"):
      for nb in (1,2):
        X=D[:nb]+I[:nb]; X=o.center(np.vstack(X)) if cen=="all" else np.vstack([o.center(x) for x in X]); y=np.repeat([1,0],44*nb)
        K=X@X.T; sc=np.trace(K)/len(K)
        for C in (1.,1e6):
            for scale in (1,sc):
                t=time.time()
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore"); m=SVC(kernel="precomputed",C=C*scale,tol=1e-3,max_iter=200000).fit(K/scale,y)
                print(n,cen,nb,"C",C,"scaled",scale!=1,round(time.time()-t,3),"iter",m.n_iter_,"max alpha*",np.abs(m.dual_coef_).max()/scale,"trainacc",(m.predict(K/scale)==y).mean(),"meanK",round(sc),flush=True)
E
timeout 100 v/bin/python ts.py $OLDPWD/entries/bursley-2016
```

```
1
ls: cannot access '/tmp/claude-1001/w/ts.py': No such file or directory
DLPFC block 1 C 1.0 scaled False 0.092 iter [200000] max alpha* 0.35774091322656104 trainacc 0.42045454545454547 meanK 32930
DLPFC block 1 C 1.0 scaled True 0.089 iter [200000] max alpha* 0.3579387874684397 trainacc 0.4772727272727273 meanK 32930
DLPFC block 1 C 1000000.0 scaled False 0.089 iter [200000] max alpha* 0.35774091322656104 trainacc 0.42045454545454547 meanK 32930
DLPFC block 1 C 1000000.0 scaled True 0.09 iter [200000] max alpha* 0.3579387874684397 trainacc 0.4772727272727273 meanK 32930
DLPFC block 2 C 1.0 scaled False 0.172 iter [200000] max alpha* 0.32291538980825263 trainacc 0.5397727272727273 meanK 30181
DLPFC block 2 C 1.0 scaled True 0.172 iter [200000] max alpha* 0.3230568359130555 trainacc 0.4943181818181818 meanK 30181
DLPFC block 2 C 1000000.0 scaled False 0.172 iter [200000] max alpha* 0.32291538980825263 trainacc 0.5397727272727273 meanK 30181
DLPFC block 2 C 1000000.0 scaled True 0.171 iter [200000] max alpha* 0.3230568359130555 trainacc 0.4943181818181818 meanK 30181
DLPFC all 1 C 1.0 scaled False 0.001 iter [131] max alpha* 7.826083295672328e-05 trainacc 1.0 meanK 39804
DLPFC all 1 C 1.0 scaled True 0.001 iter [131] max alpha* 7.826083550273266e-05 trainacc 1.0 meanK 39804
DLPFC all 1 C 1000000.0 scaled False 0.001 iter [131] max alpha* 7.826083295672328e-05 trainacc 1.0 meanK 39804
DLPFC all 1 C 1000000.0 scaled True 0.001 iter [131] max alpha* 7.826083550273266e-05 trainacc 1.0 meanK 39804
DLPFC all 2 C 1.0 scaled False 0.001 iter [399] max alpha* 0.0001171288604453436 trainacc 1.0 meanK 71001
DLPFC all 2 C 1.0 scaled True 0.001 iter [399] max alpha* 0.00011712891702976236 trainacc 1.0 meanK 71001
DLPFC all 2 C 1000000.0 scaled False 0.001 iter [399] max alpha* 0.0001171288604453436 trainacc 1.0 meanK 71001
DLPFC all 2 C 1000000.0 scaled True 0.001 iter [399] max alpha* 0.00011712891702976236 trainacc 1.0 meanK 71001
hipL block 1 C 1.0 scaled False 0.09 iter [2000
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
v=$TMPDIR/w/v/bin/python; $v - <<'E'
p='entries/bursley-2016/offline.py'; s=open(p).read()
s=s.replace('''def svm(K, y, C):
    from sklearn.svm import SVC
    return SVC(kernel="precomputed", C=C, tol=1e-3).fit(K, y)
''','''def svm(K, y, C):
    from sklearn.svm import SVC
    m = SVC(kernel="precomputed", C=C, tol=1e-3, max_iter=1_000_000).fit(K, y)
    if m.fit_status_ != 0:
        raise RuntimeError("the SVM did not converge")
    return m


def no_solution(X, y):
    """With every block centered on its own mean, the training patterns of each class sum to zero. For any weights w
    and offset b the summed hinge loss is then at least n - sum(y (Xw + b)) = n (balanced classes), which w = 0 already
    gives, so w = 0 is the optimum at any cost and a hard margin does not exist. Returns the largest class sum, as a
    fraction of the largest summed absolute value: zero but for rounding when this holds."""
    return max(np.abs(X[y == k].sum(0)).max() / np.abs(X[y == k]).sum(0).max() for k in (0, 1))
''')
a=s.index('    D, I = [d.astype(np.float64) for d in D], [i.astype(np.float64) for i in I]\n    if centering == "block"')
s=s[:a]+'''    D, I = [d.astype(np.float64) for d in D], [i.astype(np.float64) for i in I]
    y = np.r_[np.ones(44), np.zeros(44)]
    if centering == "block":                                     # w = 0: no information, d' = 0 (see no_solution)
        assert no_solution(np.vstack([center(D[0]), center(I[0])]), y) < 1e-6
        return {name: dict(pooled=0.0, mean=0.0, acc=0.5) for name in FOLDS}
    if centering == "all":
        a = center(np.vstack(D + I))
        D, I = [a[:44], a[44:88]], [a[88:132], a[132:]]
'''+s[s.index("    res, done = {}, {}\n"):]
s=s.replace('''        if centering == "block":
            mu = np.mean([x.mean(0) for x in X], axis=0)
            X = np.vstack([x - x.mean(0) for x in X])
        else:
            mu = whole if centering == "all" else np.vstack(X).mean(0)
            X = np.vstack(X) - mu
''','''        mu = whole if centering == "all" else np.vstack(X).mean(0)
        X = np.vstack(X) - mu
''').replace('''training data's."""
    D, I = [d''','''training data's. Centering by block has no classifier (see no_solution) and is not accepted."""
    assert centering in ("all", "set")
    D, I = [d''')
# extra contrasts
s=s.replace('''    c = np.array([weights.get(n, 0.0) for n in names] + [0.0] * (X.shape[1] - len(names)))
''','''    W_ = np.array([[w.get(n, 0.0) for n in names] + [0.0] * (X.shape[1] - len(names)) for w in weights.values()])
''').replace('''    con = np.full(len(mask), np.nan)
    tval = np.full(len(mask), np.nan)
    con[mask] = c @ beta
    tval[mask] = con[mask] / np.sqrt(rss / d2 * (c @ (pX @ pX.T) @ c))
    return con, tval, mask, V[0, 1] / V[0, 0]
''','''    con = np.full((len(W_), len(mask)), np.nan, np.float32)
    con[:, mask] = W_ @ beta
    tval = con[0, mask] / np.sqrt(rss / d2 * (W_[0] @ (pX @ pX.T) @ W_[0]))
    return dict(zip(weights, con)), tval, mask, V[0, 1] / V[0, 0]
''').replace('''    """Y: volumes x voxels, smoothed. Returns the contrast (percent of the grand mean), its t, the mask, and the
    lag-1''','''    """Y: volumes x voxels, smoothed. Returns the contrasts (percent of the grand mean), the t of the first, the mask, and the
    lag-1''')
s=s.replace('''    weights = {"encoding distractor": 0.5, "encoding immediate": 0.5}
''','').replace("X, names, weights)\n            out[label, screens] = dict(con=con.astype(np.float32), t=tv.astype(np.float32), rho=rho, n=int(mask.sum()))",
 "X, names, CONTRASTS)\n            out[label, screens] = dict(con=con, max_t=float(tv.max()), rho=rho, n=int(mask.sum()))")
s=s.replace('''# ---------------------------------------------------------------- one subject
''','''# ---------------------------------------------------------------- one subject

_ENC = {"encoding distractor": 0.5, "encoding immediate": 0.5}
CONTRASTS = {"encoding > baseline": _ENC,                        # the paper's; the others are shown for comparison
             "encoding > vocabulary": {**_ENC, "vocabulary distractor": -0.5, "vocabulary independent": -0.5},
             "encoding > probe": {**_ENC, "probe distractor": -0.5, "probe immediate": -0.5}}
''')
open(p,'w').write(s)
import os
q=os.environ["TMPDIR"]+"/w/mv.py"; m=open(q).read()
m=m.replace('''            for tr,own''','''            if cen=="block": continue
            for tr,own'''); open(q,"w").write(m)
E
grep -n "sel_\|W_" entries/bursley-2016/offline.py | head; cd $TMPDIR/w; timeout 300 v/bin/python mv.py $OLDPWD/entries/bursley-2016 && timeout 60 v/bin/python mvs.py $OLDPWD/entries/bursley-2016; date -u
```

```
309:    W_ = np.array([[w.get(n, 0.0) for n in names] + [0.0] * (X.shape[1] - len(names)) for w in weights.values()])
330:    con = np.full((len(W_), len(mask)), np.nan, np.float32)
331:    con[:, mask] = W_ @ beta
332:    tval = con[0, mask] / np.sqrt(rss / d2 * (W_[0] @ (pX @ pX.T) @ W_[0]))
7.9388813972473145
v/bin/python: can't open file '/tmp/claude-1001/w/mvs.py': [Errno 2] No such file or directory
Wed Dec 30 21:05:54 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mvs.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,pickle,pandas as pd
from scipy import stats
pd.set_option("display.width",300); pd.set_option("display.max_rows",500); pd.set_option("display.max_columns",50); pd.set_option("display.max_colwidth",60)
res=pickle.load(open("mv.pkl","rb")); print([r[2] for r in res])
def f(v):
    v=np.array(list(v),float); z,p=o.signed_rank(v); return f"{v.mean():+.2f}({v.std(ddof=1)/len(v)**.5:.2f}) Z{z:+.2f} p{p:.3f}"
for lab,rr in (("34",res[:-1]),("35 as deposited",res)):
    a=pd.DataFrame([x for r in rr for x in r[1]],columns="sub roi an cen C a b v".split())
    d=a[(a.an=="disc")&(a.b!="acc")&(a.cen!="block")]
    print(lab); print(d.groupby(["cen","C","a","b","roi"]).v.agg(f).unstack().to_string())
    e=a[(a.an=="enc")&a.roi.isin(["left DLPFC","PrC"])]
    rows=[]
    for (roi,cen,C,tr,own),g in e.groupby(["roi","cen","C","a","b"]):
        if C=="hard" and lab!="34": continue
        V=np.stack(g.v.values)
        for drop in (4,0):
          for nb in (2,3):
            P=V[:,:nb,drop:]; pc=100*P.mean((1,2)); z,p=o.signed_rank(pc,50); pv=P.mean((0,1)); r=stats.pearsonr(np.arange(len(pv)),pv,alternative="greater")
            rs=np.array([np.corrcoef(np.arange(P.shape[2]),q.mean(0))[0,1] for q in P])
            rows.append((roi,cen,C,tr,own,drop,nb,pc.mean(),pc.std(ddof=1)/len(pc)**.5,z,p,r[0],r[1],np.nanmean(rs)))
    print(pd.DataFrame(rows,columns="roi cen C train own drop nblk pct se Z p r p_r r_sub".split()).round(3).to_string())
E
timeout 60 v/bin/python mvs.py $OLDPWD/entries/bursley-2016
```

```
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3065: RuntimeWarning: invalid value encountered in divide
  c /= stddev[:, None]
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3066: RuntimeWarning: invalid value encountered in divide
  c /= stddev[None, :]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
34
roi                                         PrC                 left DLPFC                   left MFG           left hippocampus          right hippocampus           right precentral
cen C    a    b                                                                                                                                                                       
all C=1  four mean    -1.49(0.15) Z-5.06 p1.000  -1.61(0.19) Z-4.49 p1.000  -1.51(0.18) Z-4.59 p1.000  -1.52(0.15) Z-4.90 p1.000  -1.41(0.20) Z-4.44 p1.000  -1.59(0.12) Z-5.03 p1.000
              pooled  -1.46(0.15) Z-5.07 p1.000  -1.57(0.20) Z-4.64 p1.000  -1.41(0.18) Z-4.71 p1.000  -1.48(0.15) Z-4.95 p1.000  -1.30(0.19) Z-4.46 p1.000  -1.52(0.13) Z-5.05 p1.000
         two  mean    +0.12(0.17) Z+1.03 p0.152  +0.12(0.19) Z+0.05 p0.479  +0.13(0.17) Z+1.00 p0.159  -0.05(0.16) Z-0.14 p0.554  -0.07(0.22) Z-0.50 p0.693  -0.09(0.09) Z-1.21 p0.886
              pooled  +0.12(0.18) Z+0.97 p0.166  +0.14(0.21) Z+0.30 p0.384  +0.12(0.18) Z+0.97 p0.165  -0.08(0.15) Z-0.27 p0.608  -0.16(0.23) Z-0.61 p0.728  -0.07(0.10) Z-1.10 p0.865
    hard four mean    -1.49(0.15) Z-5.06 p1.000  -1.61(0.19) Z-4.49 p1.000  -1.51(0.18) Z-4.59 p1.000  -1.52(0.15) Z-4.90 p1.000  -1.41(0.20) Z-4.44 p1.000  -1.59(0.12) Z-5.03 p1.000
              pooled  -1.46(0.15) Z-5.07 p1.000  -1.57(0.20) Z-4.64 p1.000  -1.41(0.18) Z-4.71 p1.000  -1.48(0.15) Z-4.95 p1.000  -1.30(0.19) Z-4.46 p1.000  -1.52(0.13) Z-5.05 p1.000
         two  mean    +0.12(0.17) Z+1.03 p0.152  +0.12(0.19) Z+0.05 p0.479  +0.13(0.17) Z+1.00 p0.1
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; cat > seed.py <<'E'
import os,sys
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,ants,time
from concurrent.futures import ProcessPoolExecutor
F=o.list_files(); s="sub-05"
reg0=ants.registration
def run(a):
    seed,rate=a
    def reg(**k):
        k["random_seed"]=seed
        if rate: k["aff_random_sampling_rate"]=rate
        return reg0(**k)
    ants.registration=reg
    im=o.read_nifti(F[f"{s}/func/{s}_task-OP_bold.nii.gz"]["url"]); m=np.asarray(im.dataobj[...,::44]).mean(-1); a=o.read_nifti(F[f"{s}/anat/{s}_T1w.nii.gz"]["url"]); tm=o.read_nifti(o.SPM8+"canonical/avg152T1.nii")
    t=time.time(); p,_,c=o.normalize(m,im.affine,np.asarray(a.dataobj,dtype=np.float32),a.affine,np.asarray(tm.dataobj,dtype=np.float32),tm.affine); return p,c,time.time()-t
if __name__=="__main__":
    J=[(1,None),(2,None),(1,1.0),(2,1.0)]
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(run,J))
    tm=o.read_nifti(o.SPM8+"canonical/avg152T1.nii"); b=np.linalg.norm(o.GRID_XYZ-[0,-20,10],axis=1)<60
    for i,j in ((0,1),(2,3),(0,2)):
        d=np.linalg.norm(R[i][0]-R[j][0],axis=1)[b]; print(J[i],J[j],"median",np.median(d),"max",d.max(),"t",R[i][2],R[j][2])
E
timeout 200 v/bin/python seed.py $OLDPWD/entries/bursley-2016
cat > b2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import offline as o,pandas as pd,numpy as np
from scipy import stats
for tag in ("00001","1.0.0"):
    F=o.list_files(tag); print(tag,len(F),{k:F[k]["id"] for k in F if k[:6] in("sub-07","sub-11") and k.endswith("gz")}); 
F0=o.list_files("00001");F1=o.list_files(); print("differ",[k for k in set(F0)|set(F1) if F0.get(k,{}).get("id")!=F1.get(k,{}).get("id")])
b=pd.concat([o.read_tsv(F1,k).assign(sub=k[:6]) for k in sorted(F1) if k.endswith("scans.tsv")]).set_index("sub")
for c in (["FirstALDT","SecondALDT"],["FirstALDTVoc","SecondALDTVoc"],["FirstALFloatVoc","SecondALFloatVoc"]): print(c,"sd pooled",b[c].stack().std(),"sd means",b[c].mean(1).std())
E
v/bin/python b2.py $OLDPWD/entries/bursley-2016; date -u
```

```
Wed Dec 30 21:06:44 UTC 2026
(1, None) (2, None) median 0.14155007739380976 max 0.3353181994337335 t 48.97480893135071 48.73367691040039
(1, 1.0) (2, 1.0) median 0.14008493296949343 max 0.5864289682377074 t 68.14255023002625 69.97388291358948
(1, None) (1, 1.0) median 0.27986532103509937 max 0.7503012145880708 t 48.97480893135071 68.14255023002625
/tmp/claude-1001/w/b2.py:8: Pandas4Warning: Starting with pandas version 4.0 all arguments of mean will be keyword-only.
  for c in (["FirstALDT","SecondALDT"],["FirstALDTVoc","SecondALDTVoc"],["FirstALFloatVoc","SecondALFloatVoc"]): print(c,"sd pooled",b[c].stack().std(),"sd means",b[c].mean(1).std())
/tmp/claude-1001/w/b2.py:8: Pandas4Warning: Starting with pandas version 4.0 all arguments of mean will be keyword-only.
  for c in (["FirstALDT","SecondALDT"],["FirstALDTVoc","SecondALDTVoc"],["FirstALFloatVoc","SecondALFloatVoc"]): print(c,"sd pooled",b[c].stack().std(),"sd means",b[c].mean(1).std())
/tmp/claude-1001/w/b2.py:8: Pandas4Warning: Starting with pandas version 4.0 all arguments of mean will be keyword-only.
  for c in (["FirstALDT","SecondALDT"],["FirstALDTVoc","SecondALDTVoc"],["FirstALFloatVoc","SecondALFloatVoc"]): print(c,"sd pooled",b[c].stack().std(),"sd means",b[c].mean(1).std())
00001 223 {'sub-11/func/sub-11_task-OP_bold.nii.gz': 'MD5E-s100605453--5567a00b6e2070fbc6b5c5eabaaed205.nii.gz', 'sub-11/anat/sub-11_T1w.nii.gz': 'MD5E-s10283565--e2fea48c01dbc4d8b44c900be6cf4b91.nii.gz', 'sub-07/func/sub-07_task-OP_bold.nii.gz': 'MD5E-s100605453--5567a00b6e2070fbc6b5c5eabaaed205.nii.gz', 'sub-07/anat/sub-07_T1w.nii.gz': 'MD5E-s10283565--e2fea48c01dbc4d8b44c900be6cf4b91.nii.gz'}
1.0.0 223 {'sub-11/func/sub-11_task-OP_bold.nii.gz': 'MD5E-s100605453--5567a00b6e2070fbc6b5c5eabaaed205.nii.gz', 'sub-11/anat/sub-11_T1w.nii.gz': 'MD5E-s10283565--e2fea48c01dbc4d8b44c900be6cf4b91.nii.gz', 'sub-07/func/sub-07_task-OP_bold.nii.gz': 'MD5E-s100605453--5567a00b6e2070fbc6b5c5eabaaed205.nii.gz', 'sub-07/anat/sub-07_T1w.nii.gz':
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import ants,inspect,re
s=inspect.getsource(ants.registration)
i=s.index('isinstance(fixed, list)'); print(s[i-300:i+900])
i=s.index('type_of_transform == "SyN"'); print(s[i-100:i+3500])
E
```

```
s.registration(fixed=fi, moving=mi, type_of_transform = 'antsRegistrationSyN[t]' )
    >>> mytx = ants.registration(fixed=fi, moving=mi, type_of_transform = 'antsRegistrationSyN[b]' )
    >>> mytx = ants.registration(fixed=fi, moving=mi, type_of_transform = 'antsRegistrationSyN[s]' )
    """
    if isinstance(fixed, list) and (moving is None):
        processed_args = process_arguments(fixed)
        libfn = get_lib_fn("antsRegistration")
        reg_exit = libfn(processed_args)
        if (reg_exit != 0):
            raise RuntimeError(f"Registration failed with error code {reg_exit}")
        else:
            return 0

    if not (ants.is_image(fixed) and ants.is_image(moving)):
        raise ValueError("Fixed and moving images must be ANTsImage objects")

    if type_of_transform == "":
        type_of_transform = "SyN"

    if isinstance(type_of_transform, (tuple, list)) and (len(type_of_transform) == 1):
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
v=$TMPDIR/w/v/bin/python; $v - <<'E'
p='entries/bursley-2016/offline.py'; s=open(p).read()
a=s.index("GRID = ["); 
s=s[:a]+'''def register(fixed, moving, kind, folder):
    """antsRegistration with the settings of ANTsPy's `Rigid` and `SyN` presets, except that the mutual information of
    the linear stages is taken over every voxel. The presets take a jittered sample, which would make the result depend
    on a random seed. Returns the transform files that take positions in the fixed image to positions in the moving."""
    import ants
    from ants.internal import get_pointer_string
    f, m = fixed.clone("float"), moving.clone("float")
    pair = f"[{get_pointer_string(f)},{get_pointer_string(m)},1"
    out = os.path.join(folder, kind)
    linear = ["--metric", f"mattes{pair},32]", "--transform", f"{'Rigid' if kind == 'rigid' else 'Affine'}[0.25]",
              "--convergence", "2100x1200x1200x0", "--smoothing-sigmas", "3x2x1x0", "--shrink-factors", "4x2x2x1"]
    syn = ["--metric", f"mattes{pair},32]", "--transform", "SyN[0.2,3,0]", "--convergence", "[40x20x10,1e-7,8]",
           "--smoothing-sigmas", "2x1x0", "--shrink-factors", "4x2x1"]
    args = ["--dimensionality", "3", "-r", pair + "]"] + linear + (syn if kind == "syn" else []) + [
        "-u", "0", "-z", "1", "--output", out, "--float", "0"]
    ants.registration(args)
    warps = [out + "1Warp.nii.gz"] if kind == "syn" else []
    return warps + [out + "0GenericAffine.mat"]


'''+s[a:]
a=s.index("    co = ants.registration("); b=s.index("    a = np.linalg.inv(t1_affine)")
s=s[:a]+'''    with tempfile.TemporaryDirectory() as folder:
        to_epi = register(corrected, epi, "rigid", folder)
        to_t1 = register(tmpl, corrected, "syn", folder)
        in_t1 = move_points(GRID_XYZ, to_t1)
        in_epi = move_points(in_t1, to_epi)
        warped = ants.apply_transforms(tmpl, corrected, to_t1).numpy()
    corr = np.corrcoef(warped[template > template.mean()], template[template > template.mean()])[0, 1]
'''+s[b:]
s=s.replace("import os\nimport time","import os\nimport tempfile\nimport time")
open(p,'w').write(s)
E
cd $TMPDIR/w; cat > seed2.py <<'E'
import os,sys
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,time,pickle
from concurrent.futures import ProcessPoolExecutor
F=o.list_files()
def run(s):
    im=o.read_nifti(F[f"{s}/func/{s}_task-OP_bold.nii.gz"]["url"]); m=np.asarray(im.dataobj[...,::44]).mean(-1); a=o.read_nifti(F[f"{s}/anat/{s}_T1w.nii.gz"]["url"]); tm=o.read_nifti(o.SPM8+"canonical/avg152T1.nii")
    t=time.time(); p,an,c=o.normalize(m,im.affine,np.asarray(a.dataobj,dtype=np.float32),a.affine,np.asarray(tm.dataobj,dtype=np.float32),tm.affine); return p,c,time.time()-t,an
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(run,["sub-05","sub-05","sub-30","sub-02"]))
    print("same-run diff",np.abs(R[0][0]-R[1][0]).max(),[r[1:3] for r in R])
    for s,r in zip(["sub-05","sub-30","sub-02"],[R[0],R[2],R[3]]):
        q=pickle.load(open(f"r_{s}.pkl","rb"))["anat"]; print(s,"anat corr with preset version",np.corrcoef(q.ravel(),r[3].ravel())[0,1])
E
timeout 300 v/bin/python seed2.py $OLDPWD/entries/bursley-2016; date -u
```

```
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 204, in _process_chunk
    return [fn(*args) for args in chunk]
            ~~^^^^^^^
  File "/tmp/claude-1001/w/seed2.py", line 8, in run
    t=time.time(); p,an,c=o.normalize(m,im.affine,np.asarray(a.dataobj,dtype=np.float32),a.affine,np.asarray(tm.dataobj,dtype=np.float32),tm.affine); return p,c,time.time()-t,an
                          ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/bursley-2016/offline.py", line 230, in normalize
    to_epi = register(corrected, epi, "rigid", folder)
  File "entries/bursley-2016/offline.py", line 209, in register
    ants.registration(args)
    ~~~~~~~~~~~~~~~~~^^^^^^
TypeError: registration() missing 1 required positional argument: 'moving'
"""

The above exception was the direct cause of the following exception:
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/    ants.registration(args)$/    ants.registration(args, None)/' entries/bursley-2016/offline.py; cd $TMPDIR/w; timeout 300 v/bin/python seed2.py $OLDPWD/entries/bursley-2016 2>&1 | tail -12; date -u
```

```
same-run diff 0.0 [(np.float64(0.2853031102716462), 48.59256672859192), (np.float64(0.2853031102716462), 49.24545645713806), (np.float64(0.18905704138671692), 41.04969310760498), (np.float64(0.2119948258267451), 44.722198247909546)]
sub-05 anat corr with preset version 0.31314947841174745
sub-30 anat corr with preset version 0.12152969877415018
sub-02 anat corr with preset version 0.15108468158205574
Wed Dec 30 21:09:46 UTC 2026
Shell cwd was reset to
```

**Agent**

Deterministic now, but the alignment is worse, so my command must differ from the preset somewhere. Comparing the actual arguments.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cmp.py <<'E'
import os,sys
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="4"; sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,ants,tempfile,time
F=o.list_files(); s="sub-05"; a=o.read_nifti(F[f"{s}/anat/{s}_T1w.nii.gz"]["url"]); tm=o.read_nifti(o.SPM8+"canonical/avg152T1.nii")
an=ants.resample_image(ants.smooth_image(o.to_ants(np.asarray(a.dataobj,dtype=np.float32),a.affine),1.0),(2,2,2),False,0); T=np.asarray(tm.dataobj,dtype=np.float32); t=o.to_ants(T,tm.affine)
import importlib; R=importlib.import_module("ants.registration.registration") if False else None
import ants.registration as ar, inspect
src=inspect.getsource(ants.registration)
i=src.index("initial_transform"); 
import re
for k in [m.start() for m in re.finditer("initial_transform =|earlymaskopt =|maskopt =|use_legacy_histogram_matching|--winsor|args.append|random_seed",src)]: print(src[k-60:k+160].replace("\n","|")); print("--")
r=ants.registration(t,an,"SyN",reg_iterations=(40,20,10),random_seed=1,verbose=True)
w=r["warpedmovout"].numpy(); m=T>T.mean(); print("preset",np.corrcoef(w[m],T[m])[0,1])
E
timeout 200 v/bin/python cmp.py $OLDPWD/entries/bursley-2016 > cmp.log 2>&1; head -c 5000 cmp.log; grep -n "antsRegistration\|^\[" cmp.log | cut -c1-1500|head; tail -1 cmp.log
```

```
e,|    smoothing_in_mm=False,|    singleprecision=True,|    use_legacy_histogram_matching=False,|    **kwargs|):|    """|    Register a pair of images either through the full or simplified|    interface to the ANTs regis
--
   usage for large datasets, at the cost of precision.||    use_legacy_histogram_matching : boolean|        if True, use the original histogram matching in ANTs. This is not recommended, but is available for backwards|  
--
ible.')||    if isinstance(initial_transform, str):|        initial_transform = [initial_transform]|    # if isinstance(initx, ANTsTransform):|    # tempTXfilename = tempfile( fileext = '.mat' )|    # initx = invertAntsr
--
 )|    # writeAntsrTransform( initx, tempTXfilename )|    # initial_transform = tempTXfilename|    moving = moving.clone(output_pixel_type)|    fixed = fixed.clone(output_pixel_type)|    # NOTE: this may be better for ge
--
_mask_binary)|    else:|        moving_mask_str = "NA"||    maskopt = "[%s,%s]" % (fixed_mask_str, moving_mask_str)||    if mask_all_stages:|        earlymaskopt = maskopt|    else:|        earlymaskopt = "[NA,NA]"||    
--
mask_str, moving_mask_str)||    if mask_all_stages:|        earlymaskopt = maskopt|    else:|        earlymaskopt = "[NA,NA]"||    if initial_transform is None:|        if type_of_transform in deformable_only_transforms:
--
ll_stages:|        earlymaskopt = maskopt|    else:|        earlymaskopt = "[NA,NA]"||    if initial_transform is None:|        if type_of_transform in deformable_only_transforms:|            initial_transform = ["Identi
--
ype_of_transform in deformable_only_transforms:|            initial_transform = ["Identity"]|        else:|            initial_transform = ["[%s,%s,1]" % (fixed_str, moving_str)]||    # ----------------------------------
--
 initial_transform = ["Identity"]|        else:|            initial_transform = ["[%s,%s,1]" % (fixed_str, moving_str)]||    # ------------------------------------------------------------|    if type_of_trans
[... 32 more lines not kept]
```

**Agent**

The preset passes `--float 1`. I passed 0 with float images, which would make ANTs misread them. Fixing that.

**Agent calls Bash**

```bash
sed -i 's/"--output", out, "--float", "0"\]/"--output", out, "--float", "1"]/' entries/bursley-2016/offline.py; cd $TMPDIR/w; timeout 300 v/bin/python seed2.py $OLDPWD/entries/bursley-2016 2>&1 | tail -12; date -u
```

```
same-run diff 0.0 [(np.float64(0.7252291336561686), 65.99072241783142), (np.float64(0.7252291336561686), 67.11075782775879), (np.float64(0.328100838921239), 64.71684432029724), (np.float64(0.4638790740743592), 60.80704736709595)]
sub-05 anat corr with preset version 0.9982646307582451
sub-30 anat corr with preset version 0.9954481273478412
sub-02 anat corr with preset version 0.9942095412606584
Wed Dec 30 21:11:30 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
v=$TMPDIR/w/v/bin/python; $v - <<'E'
p='entries/bursley-2016/offline.py'; s=open(p).read()
s=s.replace('''# ---------------------------------------------------------------- one subject
''','''def pattern_readings(job):
    """Every reading of both pattern analyses for one recording. `rois`: {name: grid voxels}. Returns
    `disc`: rows (roi, centering, cost, folds, how d' is taken, d');
    `pairs`: d' of each of the four pairings of training blocks (centering over all blocks, C = 1);
    `enc`: {(roi, centering, cost, training set, own mean): encoding blocks x 48 volumes}, the two blocks of the
    distractor-task condition first, then that of the immediate-recall condition;
    `control`: d' for the encoding against the vocabulary blocks of the distractor-task condition, same classifier."""
    series, voxels, ev, rois = job
    disc, pairs, enc, control = [], {}, {}, {}
    for roi, ix in rois.items():
        Y = series[:, np.searchsorted(voxels, ix)]
        Y = Y[:, np.isfinite(Y).all(0)]

        def blocks(condition, drop):
            return [Y[v[drop:]] for v in block_volumes(ev, condition)]
        D, I = blocks("vocabulary distractor", 4), blocks("vocabulary independent", 4)
        E = blocks("encoding distractor", 0) + blocks("encoding immediate", 0)
        for cen in CENTERINGS:
            for cost, C in COSTS.items():
                r = discriminate(D, I, cen, C)
                disc += [(roi, cen, cost, f, how, r[f][how]) for f in FOLDS for how in ("pooled", "mean")]
                if cen != "block":
                    for train in ("all", "folds"):
                        for own in (True, False):
                            enc[roi, cen, cost, train, own] = classify_encoding(D, I, E, cen, C, train, own)
        a = center(np.vstack(D + I).astype(np.float64))
        d, i = [a[:44], a[44:88]], [a[88:132], a[132:]]
        y = np.r_[np.ones(44), np.zeros(44)]
        for (g, h) in [(0, 0), (1, 1), (0, 1), (1, 0)]:
            A, B = np.vstack([d[g], i[h]]), np.vstack([d[1 - g], i[1 - h]])
            pr = svm(A @ A.T, y, 1.0).predict(B @ A.T)
            pairs[roi, g, h] = rates_to_dprime(pr[:44].sum(), 44, pr[44:].sum(), 44)
        control[roi] = discriminate([e[4:] for e in E[:2]], D, "all", 1.0)["two"]["pooled"]
    return dict(disc=disc, pairs=pairs, enc=enc, control=control)


# ---------------------------------------------------------------- one subject
''',1)
open(p,'w').write(s)
E
cd $TMPDIR/w; cat > full.py <<'E'
import os,sys
for k in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]: os.environ[k]="1"
sys.path.insert(0,sys.argv[1])
import offline as o,numpy as np,pickle,time
from concurrent.futures import ProcessPoolExecutor,as_completed
F=o.list_files(); tm=o.read_nifti(o.SPM8+"canonical/avg152T1.nii"); T=np.asarray(tm.dataobj,dtype=np.float32); hp=o.hippocampi()
vox=np.unique(np.r_[o.kept_voxels(),*hp.values()])
subs=sorted(k[:6] for k in F if k.endswith("events.tsv"))
EV={s:o.label_events(o.read_tsv(F,f"{s}/func/{s}_task-OP_events.tsv")) for s in subs}
def job(s):
    e={"own":EV[s]}
    if s=="sub-07": e["sub-11"]=EV["sub-11"]
    return (s,F[f"{s}/func/{s}_task-OP_bold.nii.gz"]["url"],F[f"{s}/anat/{s}_T1w.nii.gz"]["url"],e,{"A":EV["sub-01"],"B":EV["sub-02"]},vox,T,tm.affine)
if __name__=="__main__":
    t=time.time(); R={}
    with ProcessPoolExecutor(4) as ex:
        for f in as_completed([ex.submit(o.process,job(s)) for s in subs if s!="sub-11"]): r=f.result(); R[r["sub"]]=r
    pickle.dump(R,open("R.pkl","wb")); print(time.time()-t,len(R),[r["seconds"] for r in R.values()][:5])
E
date -u; timeout 2400 v/bin/python full.py $OLDPWD/entries/bursley-2016 2>&1 | tail; date -u; ls -la R.pkl
```

**Agent calls Bash**

```bash
cat schemas/attempt*.json | head -c 9000; python - <<'E'
import nbformat
nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
for c in nb.cells[:8]: print('---',c.cell_type,c.metadata.get('tags'));print(c.source[:1500])
print(nb.metadata)
for c in nb.cells[-3:]: print('---',c.cell_type,c.metadata.get('tags'));print(c.source[:1800])
E
sed -n 691,730p tools/entry.py
```

```
Wed Dec 30 21:11:58 UTC 2026
866.0179517269135 34 [(19, 59, 17), (17, 63, 18), (16, 66, 18), (19, 67, 18), (16, 63, 18)]
Wed Dec 30 21:26:32 UTC 2026
-rw-r--r-- 1 runner runner 1324744719 Dec 30 21:26 R.pkl
Shell cwd was reset to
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
[... 502 more lines not kept]
```

**Agent**

Full run finished in 14.5 minutes. Now the notebook's code cells, which I'll test against these cached results.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/nb; cat > $TMPDIR/w/nb/cells.py <<'E'
#%% setup
import os
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[name] = "1"                                    # four recordings are processed side by side
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import offline as o

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 300, "display.max_colwidth", 80)
files = o.list_files()
subjects = sorted(k[:6] for k in files if k.endswith("_events.tsv"))
events = {s: o.label_events(o.read_tsv(files, f"{s}/func/{s}_task-OP_events.tsv")) for s in subjects}
participants = o.read_tsv(files, "participants.tsv").set_index("participant_id")
scores = pd.concat([o.read_tsv(files, f"{s}/{s}_scans.tsv").assign(subject=s) for s in subjects]).set_index("subject")
order = pd.Series({s: "A" if events[s].condition[1] == "encoding distractor" else "B" for s in subjects}, name="order")
print(f"{o.DATASET} snapshot {o.TAG}: {len(files)} files, {len(subjects)} subjects")
print("\nFiles outside the subject folders and derivatives, with their ids:")
for k, f in files.items():
    if not k.startswith(("sub-", "derivatives", ".")):
        print(f"  {k:28s} {f['size']:>6} bytes  {f['id']}")
#%% sanity|sanity
print("Subjects:", len(subjects), "; sex:", participants.sex.value_counts().to_dict(),
      f"; age {participants.age.min():.0f} to {participants.age.max():.0f}, missing for {participants.age.isna().sum()}")
print("Blocks per subject, by condition:")
print(pd.DataFrame({s: e.condition.value_counts() for s, e in events.items()}).T.drop_duplicates().to_string(index=False))
for k in "AB":
    s = order.index[order == k][0]
    e = events[s]
    print(f"\nOrder {k} ({(order == k).sum()} subjects, e.g. {s}):", "; ".join(
        f"{r.onset:.0f} {r.condition}" for r in e.itertuples() if r.condition not in ("instructions", "reward")))
    print("  identical event tables within the order:", all(events[x].equals(e) for x in order.index[order == k]))
print("\nDurations (s) by label:", {k: sorted(set(v)) for k, v in e.groupby("task").duration})
print("End of the last block and of the run (s):", {k: float((events[order.index[order == k][0]].eval('onset + duration')).max()) for k in "AB"},
      o.NVOL * o.TR)
cols = [c for c in scores.columns if c != "filename"]
print("\nScores in *_scans.tsv (all columns), over subjects:")
print(scores[cols].agg(["count", "min", "max", "mean", "std"]).round(2).to_string())
#%% f1|finding-duplicate-recording
names = {k: f["id"] for k, f in files.items() if k.endswith(".nii.gz")}
same = pd.Series(names).reset_index().groupby(0)["index"].apply(list)
print("Image files:", len(names), "; distinct checksums:", same.size)
for key, group in same[same.str.len() > 1].items():
    print(f"  {key}: {group}")
old = o.list_files("00001")
print("Same two pairs in the earlier snapshot 00001:", all(
    old[a]["id"] == old[b]["id"] for a, b in same[same.str.len() > 1]))
pair = ["sub-07", "sub-11"]
print("\nThe tables of the two subjects differ:")
print(pd.concat([participants.loc[pair], order[pair], scores.loc[pair, cols]], axis=1).to_string())
#%% f2|finding-no-reaction-times
print("Columns of the events tables:", sorted({c for e in events.values() for c in e.columns if c != "condition"}))
print("Columns of the scans tables:", sorted({c for c in scores.columns}))
print("Columns of participants.tsv:", list(participants.reset_index().columns))
hit = [k for k in files if any(w in k.lower() for w in ("beh", "reaction", "response", "rt.", "physio"))]
print("Files whose name suggests behaviour or physiology:", hit)
print("Runs per subject:", {len([k for k in files if k.startswith(s + '/func') and k.endswith('.nii.gz')]) for s in subjects},
      "; task names:", {k.split("task-")[1].split("_")[0] for k in files if k.startswith("sub-") and "task-" in k})
#%% f3|finding-zero-vocabulary-scores
voc = [c for c in cols if "Voc" in c]
zero = scores[(scores[voc] == 0).any(axis=1)]
print(zero[cols].to_string())
print(f"Chance of 0 correct of 60 four-choice items when guessing: {0.75 ** 60:.1e}")
print("Lowest vocabulary score of any other subject:", int(scores.drop(zero.index)[voc].min().min()))
#%% f4|finding-scans-filename
listed = scores.filename.str.strip()
print("Named in sub-01_scans.tsv:", listed["sub-01"], "; file present:", [k for k in files if k.startswith("sub-01/func") and k.endswith("gz")])
print("Subjects whose listed file exists:", int(sum(f"{s}/{n}" in files for s, n in listed.items())), "of", len(listed))
#%% beh1|claim:fig2-distractor-improves-recall
def paired(a, b, label):
    d = a - b
    t, p = stats.ttest_rel(a, b)
    half = stats.t.ppf(0.975, len(d) - 1) * d.std() / np.sqrt(len(d))
    print(f"{label}: {a.mean():.2f} (sd {a.std():.2f}) against {b.mean():.2f} (sd {b.std():.2f}); difference {d.mean():.2f} "
          f"[{d.mean() - half:.2f}, {d.mean() + half:.2f}]; t({len(d) - 1}) = {t:.3f}, p = {p:.3f}; "
          f"higher/equal/lower in {(d > 0).sum()}/{(d == 0).sum()}/{(d < 0).sum()} subjects")
    return t, p
recall_d, recall_i = scores[["FirstALDT", "SecondALDT"]].mean(axis=1), scores.ALIR
paired(recall_d, recall_i, "Distractor (mean of two) against immediate recall, of 16")
print("Paper: 8.73 (1.75) against 7.94 (1.88), t(34) = 2.142, p = 0.040. Chance: 5.33")
print("\nVariants:")
paired(scores.FirstALDT, recall_i, "  first distractor block only")
paired(scores.SecondALDT, recall_i, "  second distractor block only")
for k in "AB":
    m = order == k
    paired(recall_d[m], recall_i[m], f"  order {k}")
paired(recall_d.drop("sub-07"), recall_i.drop("sub-07"), "  without sub-07")
paired(recall_d.drop("sub-11"), recall_i.drop("sub-11"), "  without sub-11")
print("  Wilcoxon signed-rank, two-sided: p =", round(stats.wilcoxon(recall_d, recall_i).pvalue, 3))
fig, ax = plt.subplots(figsize=(3.4, 3.4))
for a, b in zip(recall_i, recall_d):
    ax.plot([0, 1], [a, b], color="#2a6fbb" if b > a else "#c0392b" if b < a else "0.3", lw=0.8)
ax.set_xticks([0, 1], ["immediate", "distractor"]); ax.set_ylim(0, 16); ax.set_ylabel("animals identified (of 16)"); plt.show()
print(f"Plotted range: {min(recall_i.min(), recall_d.min())} to {max(recall_i.max(), recall_d.max())}")
#%% beh2|claim:vocabulary-accuracy-no-difference
vd, vi = ["FirstALDTVoc", "SecondALDTVoc"], ["FirstALFloatVoc", "SecondALFloatVoc"]
voc_d, voc_i = scores[vd].mean(axis=1), scores[vi].mean(axis=1)
paired(voc_d, voc_i, "Distractor-condition against independent vocabulary (mean of two), of 15")
print("Paper: 7.41 (2.54) against 7.16 (2.68), t(34) = 0.729, p = 0.471")
print(f"Standard deviation over all {2 * len(scores)} task occurrences: {scores[vd].stack().std():.2f} and {scores[vi].stack().std():.2f}")
print("\nVariants:")
paired(voc_d.drop("sub-42"), voc_i.drop("sub-42"), "  without sub-42 (0 in all four tasks)")
for k in "AB":
    m = order == k
    paired(voc_d[m], voc_i[m], f"  order {k}")
#%% proc
template = o.read_nifti(o.SPM8 + "canonical/avg152T1.nii")
template_data = np.asarray(template.dataobj, dtype=np.float32)
hippocampus = o.hippocampi()
rois = {**{k: o.sphere(p) for k, p in o.PEAKS.items()}, **hippocampus}
voxels = np.unique(np.r_[o.kept_voxels(), *hippocampus.values()])
print("Grid", o.SHAPE, "at 3 mm; voxels per region:", {k: len(v) for k, v in rois.items()})
on_grid = {k: bool((np.linalg.norm(o.GRID_XYZ - p, axis=1) == 0).any()) for k, p in o.PEAKS.items()}
print("Table 1 peaks that are voxels of this grid:", on_grid)

recordings = [s for s in subjects if s != "sub-11"]           # sub-11's image files are sub-07's


def job(s):
    model = {"own": events[s]}
    if s == "sub-07":
        model["sub-11"] = events["sub-11"]                    # the same recording as filed under sub-11
    a, b = (order.index[order == k][0] for k in "AB")
    return (s, files[f"{s}/func/{s}_task-OP_bold.nii.gz"]["url"], files[f"{s}/anat/{s}_T1w.nii.gz"]["url"], model,
            {"A": events[a], "B": events[b]}, voxels, template_data, template.affine)


started = time.time()
R = {}
with ProcessPoolExecutor(4) as pool:
    for f in as_completed([pool.submit(o.process, job(s)) for s in recordings]):
        r = f.result()
        R[r["sub"]] = r
print(f"{len(R)} recordings processed in {(time.time() - started) / 60:.1f} min")
#%% imgcheck|sanity
check = pd.DataFrame({s: dict(order=order[s], max_shift_mm=np.abs(R[s]["motion"][:, :3]).max(),
                              max_rotation_deg=np.degrees(np.abs(R[s]["motion"][:, 3:]).max()),
                              template_r=R[s]["corr"], voxels_in_mask=R[s]["own", True]["n"], ar1=R[s]["own", True]["rho"],
                              max_t=R[s]["own", True]["max_t"],
                              voxels_missing=int((~np.isfinite(R[s]["series"]).all(0)).sum())) for s in recordings}).T
print(check.to_string(float_format=lambda v: f"{v:.3f}"))
anat = np.mean([R[s]["anat"] / R[s]["anat"].mean() for s in recordings], axis=0)
epi = np.mean([np.nan_to_num(R[s]["epi"]) for s in recordings], axis=0)
fig, axes = plt.subplots(2, 3, figsize=(8, 5))
for row, v, name in zip(axes, (anat, epi), ("mean T1", "mean EPI")):
    for ax, im in zip(row, (v[26], v[:, 30], v[:, :, 30])):
        ax.imshow(im.T, origin="lower", cmap="gray"); ax.axis("off")
    row[0].set_title(f"{name}, {len(recordings)} recordings on the MNI grid", fontsize=8)
plt.show()
#%% timing|sanity
fit = pd.DataFrame({s: R[s]["timing"] for s in recordings}).T
at0 = fit.xs(0, axis=1, level=1)
own = pd.Series({s: at0.loc[s, order[s]] for s in recordings})
other = pd.Series({s: at0.loc[s, "B" if order[s] == "A" else "A"] for s in recordings})
print("Variance explained by the task blocks (mean over brain voxels), in the subject's own order and in the other order:")
print(pd.DataFrame(dict(order=order[recordings], own=own, other=other, ratio=own / other)).round(4).to_string())
print(f"Own order fits better in {(own > other).sum()} of {len(own)} recordings; smallest ratio {(own / other).min():.2f}")
shifted = pd.DataFrame({s: fit.loc[s, order[s]] for s in recordings}).T
print("\nOwn order, blocks shifted by n volumes (mean over recordings):")
print(shifted.mean().round(4).to_string())
print("Best shift per recording (volumes):", shifted.idxmax(axis=1).value_counts().to_dict())
#%% f5|finding-copy-follows-sub-07
print("The recording filed under both sub-07 and sub-11. Variance explained by each subject's task blocks:")
for s in ("sub-07", "sub-11"):
    print(f"  {s} (order {order[s]}): {at0.loc['sub-07', order[s]]:.4f}")
gap = pd.DataFrame({s: fit.loc["sub-07", order[s]] for s in ("sub-07", "sub-11")})
print("Largest over all shifts of -12 to 12 volumes:", gap.max().round(4).to_dict())
#%% f6|finding-already-realigned
image = o.read_nifti(files["sub-01/func/sub-01_task-OP_bold.nii.gz"]["url"])
data = np.asarray(image.dataobj)
print("sub-01: header description:", image.header["descrip"].item().decode(), "; shape", image.shape)
print("Slices that are zero in every volume:", [k for k in range(data.shape[2]) if not data[:, :, k].any()])
_, moved = o.realign(data[..., ::40], image.affine)
print("Position of every 40th volume relative to the first (mm, mm, mm, deg, deg, deg):")
print(pd.DataFrame(moved * [1, 1, 1, 57.3, 57.3, 57.3], index=range(0, o.NVOL, 40), columns=["x", "y", "z", "pitch", "roll", "yaw"]).round(3).to_string())
truth = np.array([0.3, -0.5, 0.8, 0.01, -0.005, 0.008])       # the same code on a volume moved by a known amount
from scipy import ndimage
T = np.linalg.inv(image.affine) @ np.linalg.inv(o.rigid(truth)) @ image.affine
moved_volume = ndimage.affine_transform(data[..., 0].astype(float), T[:3, :3], T[:3, 3], order=3)
found = o.realign(np.stack([data[..., 0].astype(float), moved_volume], -1), image.affine)[1][1]
print("Check on a volume moved by", truth, ": found", np.abs(found).round(3), "(absolute values)")
print(f"\nAll {len(recordings)} recordings: largest shift from the first volume {check.max_shift_mm.max():.3f} mm, "
      f"median over recordings {check.max_shift_mm.median():.3f} mm; largest rotation {check.max_rotation_deg.max():.3f} deg")
del data
#%% fig3|claim:fig3-encoding-clusters
READINGS = {True: "(2a) screens modelled", False: "(2b) screens left in the baseline"}


def maps(contrast="encoding > baseline", screens=True, deposited=False):
    c = [R[s]["own", screens]["con"][contrast] for s in recordings]
    return np.array(c + ([R["sub-07"]["sub-11", screens]["con"][contrast]] if deposited else []))


groups = {(scr, dep): o.group(maps(screens=scr, deposited=dep)) for scr in (True, False) for dep in (False, True)}
for (scr, dep), g in groups.items():
    print(f"\n=== {READINGS[scr]}; " + (f"35 as deposited, sub-11's copy included" if dep else f"{g['df'] + 1} distinct recordings")
          + f"\nFWE 0.05 threshold t({g['df']}) = {g['u']:.2f} (random field {g['u_rf']:.2f}, Bonferroni {g['u_bonf']:.2f}); "
          f"smoothness {np.round(g['fwhm_mm'], 1)} mm; {g['mask'].sum()} voxels; {(np.nan_to_num(g['t']) > g['u']).sum()} above threshold")
    print("Clusters of more than 20 voxels, with their highest peak:")
    print(g["table"].round(2).to_string(index=False))
    m = o.match(g)
    print("Table 1 regions (found: a peak of such a cluster within 15 mm):")
    print(m.round(2).to_string())
    print(f"Found: {int(m.found.sum())} of 4; found by the cluster's highest peak alone: {int((m.cluster_max_within == True).sum()) if 'cluster_max_within' in m else 0} of 4")
#%% fig3var|claim:fig3-encoding-clusters
print("How the count depends on the matching distance (34 recordings):")
for scr in (True, False):
    print(" ", READINGS[scr], {f"{d} mm": int(o.match(groups[scr, False], dist=d).found.sum()) for d in (10, 15, 20, 25)})
print("\nt at the Table 1 coordinates and highest t within 15 mm, for the paper's contrast and two others:")
for name in o.CONTRASTS:
    g = o.group(maps(name))
    m = o.match(g)
    print(f"\n{name}: threshold {g['u']:.2f}, {len(g['table'])} clusters, {int(m.found.sum())} of 4 found")
    print(m[["t_at_table1", "max_t_within", "found"]].round(2).to_string())
    print("  highest peaks:", "; ".join(f"({r.x:.0f}, {r.y:.0f}, {r.z:.0f}) t {r.t:.1f} k {r.k}" for r in g["table"].head(6).itertuples()))
g = groups[True, False]
v = g["t"].reshape(o.SHAPE)
fig, axes = plt.subplots(1, 6, figsize=(13, 2.6))
for ax, z in zip(axes, (-11, 4, 25, 40, 52, 61)):
    k = int((z + 50) / 3)
    ax.imshow(anat[:, :, k].T, origin="lower", cmap="gray")
    im = ax.imshow(np.where(v[:, :, k] > g["u"], v[:, :, k], np.nan).T, origin="lower", cmap="hot", vmin=g["u"], vmax=15)
    for p in o.PEAKS.values():
        if abs(p[2] - z) <= 6:
            ax.plot((p[0] + 78) / 3, (p[1] + 112) / 3, "o", mfc="none", mec="cyan")
    ax.set_title(f"z = {z}", fontsize=8); ax.axis("off")
fig.colorbar(im, ax=axes, shrink=0.8, label="t"); plt.show()
print(f"Reading (2a). Circles: Table 1 peaks within 6 mm of the slice. Map maximum t = {np.nanmax(v):.1f}; "
      f"{int((np.nan_to_num(v) > 15).sum())} voxels exceed the colour range.")
#%% tab1|claim:table1-encoding-peaks
paper = pd.DataFrame(dict(paper_t=[7.59, 6.98, 6.45, 6.43], paper_k=[116, 118, 37, 107]), index=list(o.PEAKS))
for scr in (True, False):
    m = o.match(groups[scr, False])
    t = paper.join(m.reindex(columns=["found", "peak_t", "k", "xyz", "mm", "t_at_table1", "max_t_within"]))
    t["t_ok"] = (t.peak_t - t.paper_t).abs() <= 0.1 * t.paper_t
    t["k_ok"] = (t.k - t.paper_k).abs() <= 0.1 * t.paper_k
    print(READINGS[scr]); print(t.round(2).to_string())
    print(f"Within tolerance: {int(t.t_ok.sum())} of 4 t-values, {int(t.k_ok.sum())} of 4 sizes\n")
#%% mvpa
found = o.match(groups[True, False])
extra = {f"{k} (peak found here)": o.sphere(r.xyz) for k, r in found.iterrows() if r.found}
print("Spheres at peaks found here:", {k: tuple(int(a) for a in found.xyz[k.split(' (')[0]]) for k in extra})
jobs = {s: (R[s]["series"], voxels, events[s], {**rois, **extra}) for s in recordings}
jobs["sub-11 (copy)"] = (R["sub-07"]["series"], voxels, events["sub-11"], {**rois, **extra})
started = time.time()
P = {s: o.pattern_readings(j) for s, j in jobs.items()}
print(f"{len(P)} sets of patterns classified in {time.time() - started:.0f} s; every classifier converged")
disc = pd.DataFrame([(s, *row) for s, p in P.items() for row in p["disc"]],
                    columns=["recording", "roi", "centering", "cost", "folds", "how", "d"])
# Centering by block: the training patterns of each class sum to zero, so w = 0 is the optimal classifier (offline.no_solution)
s = recordings[0]
blocks = [R[s]["series"][:, np.searchsorted(voxels, rois["left DLPFC"])][v[4:]].astype(float)
          for c in ("vocabulary distractor", "vocabulary independent") for v in o.block_volumes(events[s], c)[:1]]
y = np.r_[np.ones(44), np.zeros(44)]
for name, X in (("each block", np.vstack([o.center(b) for b in blocks])), ("the training set", o.center(np.vstack(blocks)))):
    print(f"Centering over {name}: largest class sum relative to the summed absolute values = {o.no_solution(X, y):.1e}")
print("Largest difference in d' between C = 1 and a hard margin:",
      np.abs(disc[disc.cost == "C=1"].d.to_numpy() - disc[disc.cost == "hard"].d.to_numpy()).max())
control = pd.DataFrame({s: P[s]["control"] for s in recordings}).T
print("\nControl, the same classifier on encoding against vocabulary blocks of the distractor-task condition, d':")
print(pd.DataFrame({k: dict(mean=control[k].mean(), Z=o.signed_rank(control[k])[0], p=o.signed_rank(control[k])[1]) for k in rois}).T.to_string(float_format=lambda v: f"{v:.3g}"))
pairs = pd.DataFrame({s: P[s]["pairs"] for s in recordings}).T
print("\nMean d' by which blocks train (distractor block, independent block; first = 0, second = 1), centered over all blocks:")
print(pairs.mean().unstack([1, 2]).loc[list(rois)].round(2).to_string())
#%% showfn
ADOPTED = dict(centering="all", cost="C=1", folds="two", how="pooled")
CENTER_LABEL = {"all": "(1b) all four blocks", "set": "(1c) training and testing set", "block": "(1a) each block"}


def show(roi, paper):
    """Every reading of the discrimination analysis for one region, over the 34 distinct recordings."""
    rows = []
    d = disc[(disc.roi == roi) & disc.recording.isin(recordings)]
    for (c, f, h, k), g in d.groupby(["centering", "folds", "how", "cost"]):
        if k == "hard" and c != "block":
            continue                                          # identical to C = 1, as shown above
        z, p = o.signed_rank(g.d)
        rows.append((CENTER_LABEL[c], f, h, g.d.mean(), g.d.sem(), z, p if c != "block" else np.nan, int((g.d > 0).sum())))
    t = pd.DataFrame(rows, columns=["centering", "folds", "d' from", "mean d'", "s.e.", "Z", "p", "n above 0"])
    print(f"{roi}: paper {paper}\n" + t[~t.centering.str.startswith("(1a)")].round(3).to_string(index=False))
    print("(1a) each block: no classifier exists (w = 0), d' = 0 for every recording, whatever the folds and cost")
    a = d.query("centering == @ADOPTED['centering'] and cost == @ADOPTED['cost'] and folds == @ADOPTED['folds'] and how == @ADOPTED['how']").set_index("recording").d
    z, p = o.signed_rank(a)
    print(f"\nAdopted reading (1b), two folds, pooled, C = 1: mean d' {a.mean():.3f} (s.e. {a.sem():.3f}, median {a.median():.3f}, "
          f"range {a.min():.2f} to {a.max():.2f}), Z = {z:.2f}, p = {p:.3f}, n = {len(a)}")
    q = stats.mannwhitneyu(a, np.zeros(len(a)), alternative="greater", method="asymptotic").pvalue
    print(f"  rank-sum test against zeros: p = {q:.3f}")
    for k in "AB":
        b = a[order[a.index] == k]
        print(f"  order {k}: mean d' {b.mean():.3f}, p = {o.signed_rank(b)[1]:.3f}, n = {len(b)}")
    full = disc[(disc.roi == roi)].query("centering == 'all' and cost == 'C=1' and folds == 'two' and how == 'pooled'").d
    print(f"  35 as deposited: mean d' {full.mean():.3f}, Z = {o.signed_rank(full)[0]:.2f}, p = {o.signed_rank(full)[1]:.3f}")
    if f"{roi} (peak found here)" in extra:
        e = disc[(disc.roi == f"{roi} (peak found here)") & disc.recording.isin(recordings)].query("centering == 'all' and cost == 'C=1' and folds == 'two' and how == 'pooled'").d
        print(f"  sphere at the peak found here: mean d' {e.mean():.3f}, Z = {o.signed_rank(e)[0]:.2f}, p = {o.signed_rank(e)[1]:.3f}")
    return a
#%% d1|claim:fig4-dlpfc-discriminates-vocabulary-tasks
a_dlpfc = show("left DLPFC", "Z = 1.99, p = 0.023, mean d' about 0.30")
#%% d2|claim:fig4-prc-discriminates-vocabulary-tasks
a_prc = show("PrC", "Z = 2.50, p = 0.006, mean d' about 0.43")
#%% d3|claim:fig4-mfg-marginal-discrimination
a_mfg = show("left MFG", "Z = 1.53, p = 0.063, mean d' about 0.15")
#%% d4|claim:fig4-precentral-no-discrimination
a_pre = show("right precentral", "not significant, mean d' about -0.21")
#%% d5|claim:hippocampus-no-discrimination
a_lh = show("left hippocampus", "not significant, no value printed")
print()
a_rh = show("right hippocampus", "not significant, no value printed")
#%% dfig
fig, ax = plt.subplots(figsize=(7, 3))
bars = {"left DLPFC": a_dlpfc, "PrC": a_prc, "left MFG": a_mfg, "right\nprecentral": a_pre, "left\nhippocampus": a_lh, "right\nhippocampus": a_rh}
rng = np.linspace(-0.15, 0.15, len(recordings))
for i, a in enumerate(bars.values()):
    ax.plot(i + rng, a, ".", color="0.6", ms=4)
    ax.errorbar(i, a.mean(), a.sem(), fmt="o", color="#2a7d4f", capsize=3)
ax.plot(range(4), [0.30, 0.43, 0.15, -0.21], "_", color="k", ms=22)
ax.axhline(0, color="0.3", lw=0.6); ax.set_xticks(range(6), list(bars), fontsize=8); ax.set_ylabel("d'"); plt.show()
print("Green: mean and s.e.; grey: recordings; black dashes: the paper's means as the claims file reads them from Figure 4.")
print(f"Plotted range: {min(a.min() for a in bars.values()):.2f} to {max(a.max() for a in bars.values()):.2f}")
#%% encfn
def encoding_table(roi, who=recordings):
    """Every reading of the second analysis: percentage of encoding volumes classified as the distractor-condition
    vocabulary task, over the two encoding blocks of that condition (and over all three as a variant)."""
    rows = []
    for cen, train, own_mean, drop, n in [(c, t, m, d, 2) for c in ("all", "set") for t in ("all", "folds") for m in (True, False) for d in (4, 0)] + [("all", "all", True, 4, 3)]:
        V = np.array([P[s]["enc"][roi, cen, "C=1", train, own_mean] for s in who])[:, :n, drop:]
        pc = 100 * V.mean((1, 2))
        z, p = o.signed_rank(pc, 50)
        curve = V.mean((0, 1))
        x = np.arange(drop, 48)
        r, pr = stats.pearsonr(x, curve, alternative="greater")
        with np.errstate(all="ignore"):
            each = np.array([np.corrcoef(x, v.mean(0))[0, 1] for v in V])
        rb = np.nanmean(each)
        tb = rb * np.sqrt(33 / (1 - rb ** 2))
        rows.append(dict(centering=cen, train=train, encoding_mean="own" if own_mean else "training", dropped=drop, blocks=n,
                         percent=pc.mean(), se=pc.std(ddof=1) / np.sqrt(len(pc)), Z=z, p=p, r_volumes=r, p_volumes=pr,
                         r_subjects=rb, p_subjects=stats.t.sf(tb, 33)))
    return pd.DataFrame(rows)


enc = {roi: encoding_table(roi) for roi in ("left DLPFC", "PrC")}
print("Encoding volumes per recording:", {(n, d): n * (48 - d) for n in (2, 3) for d in (0, 4)}, "(blocks, dropped)")
#%% e1|claim:fig4-dlpfc-encoding-classified-as-distractor
cols_ = ["centering", "train", "encoding_mean", "dropped", "blocks", "percent", "se", "Z", "p"]
print("Left DLPFC: paper 52.0% (s.e. about 1), Z = 1.89, p = 0.030. The first row is the adopted reading.")
print(enc["left DLPFC"][cols_].round(3).to_string(index=False))
V = pd.Series({s: 100 * P[s]["enc"]["left DLPFC", "all", "C=1", "all", True][:2, 4:].mean() for s in P})
a = V[recordings]
print(f"\nAdopted: {a.mean():.2f}%, range {a.min():.1f} to {a.max():.1f}, above 50% in {(a > 50).sum()} of {len(a)}")
for k in "AB":
    b = a[order[a.index] == k]
    print(f"  order {k}: {b.mean():.2f}%, p = {o.signed_rank(b, 50)[1]:.3f}, n = {len(b)}")
print(f"  35 as deposited: {V.mean():.2f}%, Z = {o.signed_rank(V, 50)[0]:.2f}, p = {o.signed_rank(V, 50)[1]:.3f}")
c = pd.Series({s: 100 * P[s]["enc"]["left DLPFC", "all", "C=1", "all", True][:2, :4].mean() for s in recordings})
print(f"  the 4 dropped volumes alone: {c.mean():.2f}%")
w = pd.DataFrame({k: {s: 100 * P[s]["enc"][k, "all", "C=1", "all", True][:2, 4:].mean() for s in recordings} for k in rois})
print("Same reading in every region:", {k: f"{w[k].mean():.1f}% (p {o.signed_rank(w[k], 50)[1]:.3f})" for k in rois})
#%% e2|claim:fig4-prc-encoding-not-above-chance
print("PrC: paper about 50.5%, not significant. The first row is the adopted reading.")
print(enc["PrC"][cols_].round(3).to_string(index=False))
V = pd.Series({s: 100 * P[s]["enc"]["PrC", "all", "C=1", "all", True][:2, 4:].mean() for s in P})
print(f"\nAdopted: {V[recordings].mean():.2f}%, above 50% in {(V[recordings] > 50).sum()} of {len(recordings)}")
print(f"  35 as deposited: {V.mean():.2f}%, Z = {o.signed_rank(V, 50)[0]:.2f}, p = {o.signed_rank(V, 50)[1]:.3f}")
#%% e3|claim:no-temporal-proximity-effect
cols_t = ["centering", "train", "encoding_mean", "dropped", "blocks", "r_volumes", "p_volumes", "r_subjects", "p_subjects"]
print("Left DLPFC: paper r(33) = -0.31, p = 0.964 (one-tailed, positive r).")
print("r_volumes: reading (a), one point per volume; r_subjects: reading (b), mean of per-recording correlations, on 33 degrees of freedom.")
print(enc["left DLPFC"][cols_t].to_string(index=False, float_format=lambda v: f"{v:.3g}"))
V = np.array([P[s]["enc"]["left DLPFC", "all", "C=1", "all", True][:2] for s in recordings]).mean(1)
curve = 100 * V.mean(0)
print("\nAdopted reading, percentage by volume of the encoding period, means of 4 volumes:",
      np.round(curve.reshape(12, 4).mean(1), 1).tolist())
print("Any 35 consecutive volumes: r from", *np.round([f([np.corrcoef(np.arange(35), curve[k:k + 35])[0, 1] for k in range(14)]) for f in (min, max)], 2))
with np.errstate(all="ignore"):
    each = np.array([np.corrcoef(np.arange(4, 48), v[4:])[0, 1] for v in V])
print(f"Per-recording r: mean {np.nanmean(each):.2f}, positive in {(each > 0).sum()} of {np.isfinite(each).sum()}")
for k in "AB":
    c = 100 * V[(order[recordings] == k).to_numpy()].mean(0)
    print(f"  order {k}: r = {np.corrcoef(np.arange(4, 48), c[4:])[0, 1]:.2f}")
fig, ax = plt.subplots(figsize=(5, 2.8))
ax.plot(np.arange(48), curve, ".-", color="#2a6fbb"); ax.axhline(50, color="0.4", lw=0.6); ax.axvspan(-0.5, 3.5, color="0.9")
ax.set_xlabel("volume of the encoding period (grey: dropped)"); ax.set_ylabel("% classified distractor"); plt.show()
print(f"Plotted range: {curve.min():.1f} to {curve.max():.1f}%")
E
cd $TMPDIR/w; cat > dev.py <<'E'
import sys,pickle,re,io,contextlib,traceback; sys.path.insert(0,sys.argv[1])
import matplotlib; matplotlib.use("Agg")
src=open("nb/cells.py").read(); parts=re.split(r"^#%% (.*)\n",src,flags=re.M)[1:]
g={"__name__":"__main__"}
for h,c in zip(parts[::2],parts[1::2]):
    if h.startswith("proc"): c=c[:c.index("started = time")]+"\nimport pickle\nR=pickle.load(open('R.pkl','rb'))\n"
    print("\n########",h,flush=True)
    exec(compile(c,h,"exec"),g)
E
timeout 600 v/bin/python dev.py $OLDPWD/entries/bursley-2016 > dev.log 2>&1; date -u; wc dev.log; head -c 27000 dev.log
```

**Agent calls Bash**

```bash
tail -c +27001 $TMPDIR/w/dev.log | head -c 29000
```

```
Wed Dec 30 21:28:56 UTC 2026
  574  4879 37352 dev.log

######## setup
ds000168 snapshot 1.0.0: 223 files, 35 subjects

Files outside the subject folders and derivatives, with their ids:
  CHANGES                         101 bytes  13fcd379c2f81f39b818a30771a0aa564e70b82c
  README                         1551 bytes  5381ec144070e32e2068b8d08616b5061c22c999
  dataset_description.json        979 bytes  a917e84a6b2f13b61d760d3f7fec5a9c3414fd57
  T1w.json                        204 bytes  30cf729a621967fcca26d3fc67ef7649b72f93b1
  participants.tsv                453 bytes  b739ebd127ddaa5e948ce44b611deec89f1f16c6
  task-OP_bold.json               839 bytes  5953ca6b03f0b9710013ecb14e81e971fd687e3a

######## sanity|sanity
Subjects: 35 ; sex: {'M': 20, 'F': 15} ; age 18 to 21, missing for 10
Blocks per subject, by condition:
 encoding distractor  encoding immediate  instructions  probe distractor  probe immediate  reward  trivia  vocabulary distractor  vocabulary independent
                   2                   1            10                 2                1       3       1                      2                       2

[... 407 more lines not kept]
```

```
sting set   two  pooled   -0.015 0.336  0.222 0.412         18
(1a) each block: no classifier exists (w = 0), d' = 0 for every recording, whatever the folds and cost

Adopted reading (1b), two folds, pooled, C = 1: mean d' 0.049 (s.e. 0.169, median 0.000, range -1.89 to 2.29), Z = 0.34, p = 0.368, n = 34
  rank-sum test against zeros: p = 0.242
  order A: mean d' 0.032, p = 0.469, n = 15
  order B: mean d' 0.063, p = 0.345, n = 19
  35 as deposited: mean d' 0.054, Z = 0.41, p = 0.341

######## d4|claim:fig4-precentral-no-discrimination
right precentral: paper not significant, mean d' about -0.21
                    centering folds d' from  mean d'  s.e.      Z     p  n above 0
         (1b) all four blocks  four    mean   -1.611 0.120 -5.052 1.000          1
         (1b) all four blocks  four  pooled   -1.567 0.131 -5.052 1.000          1
         (1b) all four blocks   two    mean   -0.126 0.109 -1.706 0.956          8
         (1b) all four blocks   two  pooled   -0.119 0.120 -1.682 0.954          8
(1c) training and testing set  four    mean   -2.064 0.159 -5.052 1.000          1
(1c) training and testing set  four  pooled   -1.511 0.142 -5.001 1.000          1
(1c) training and testing set   two    mean   -0.427 0.197 -2.180 0.985         11
(1c) training and testing set   two  pooled   -0.416 0.188 -2.180 0.985         11
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
v=$TMPDIR/w/v/bin/python; $v - <<'E'
import os
p='entries/bursley-2016/offline.py'; s=open(p).read()
s=s.replace('''                        for own in (True, False):
                            enc[roi, cen, cost, train, own] = classify_encoding(D, I, E, cen, C, train, own)
''','''                        for own in (True, False):
                            for drop in (4, 0):               # dropped before centering, as for the vocabulary blocks
                                enc[roi, cen, cost, train, own, drop] = classify_encoding(
                                    D, I, [e[drop:] for e in E], cen, C, train, own)
''').replace('''    `enc`: {(roi, centering, cost, training set, own mean): encoding blocks x 48 volumes}, the two blocks of the
    distractor-task''','''    `enc`: {(roi, centering, cost, training set, own mean, volumes dropped): encoding blocks x volumes}, the two blocks of the
    distractor-task''')
open(p,'w').write(s)
q=os.environ["TMPDIR"]+"/w/nb/cells.py"; c=open(q).read()
def r(a,b,n=1):
    global c
    assert c.count(a)>=1,a; c=c.replace(a,b)
r('train, own_mean] for s in who])[:, :n, drop:]','train, own_mean, drop] for s in who])[:, :n]')
r('"all", True][:2, 4:].mean()','"all", True, 4][:2].mean()')
r('''"all", True][:2, :4].mean() for s in recordings})
print(f"  the 4 dropped volumes alone: {c.mean():.2f}%")''','''"all", True, 0][:2, :4].mean() for s in recordings})
print(f"  the first 4 volumes alone, when all 48 are kept: {c.mean():.2f}%")''')
r('"all", True][:2] for s in recordings]).mean(1)','"all", True, 4][:2] for s in recordings]).mean(1)')
r('means of 4 volumes:",\n      np.round(curve.reshape(12, 4)','means of 4 volumes from the fifth on:",\n      np.round(curve.reshape(11, 4)')
r('np.corrcoef(np.arange(35), curve[k:k + 35])[0, 1] for k in range(14)','np.corrcoef(np.arange(35), curve[k:k + 35])[0, 1] for k in range(10)')
r('each = np.array([np.corrcoef(np.arange(4, 48), v[4:])[0, 1] for v in V])\nprint(f"Per','each = np.array([np.corrcoef(np.arange(4, 48), v)[0, 1] for v in V])\nprint(f"Per')
r('np.corrcoef(np.arange(4, 48), c[4:])','np.corrcoef(np.arange(4, 48), c)')
r('ax.plot(np.arange(48), curve, ".-", color="#2a6fbb"); ax.axhline(50, color="0.4", lw=0.6); ax.axvspan(-0.5, 3.5, color="0.9")','ax.plot(np.arange(4, 48), curve, ".-", color="#2a6fbb"); ax.axhline(50, color="0.4", lw=0.6)')
r('volume of the encoding period (grey: dropped)','volume of the encoding period (first 4 dropped)')
r('''# How''','''# How''') if '# How' in c else None
open(q,"w").write(c)
E
cd $TMPDIR/w; timeout 900 v/bin/python dev.py $OLDPWD/entries/bursley-2016 > dev.log 2>&1; date -u; sed -n '/######## encfn/,$p' dev.log; tail -3 dev.log
```

```
Wed Dec 30 21:30:21 UTC 2026
######## encfn
Encoding volumes per recording: {(2, 0): 96, (2, 4): 88, (3, 0): 144, (3, 4): 132} (blocks, dropped)

######## e1|claim:fig4-dlpfc-encoding-classified-as-distractor
Left DLPFC: paper 52.0% (s.e. about 1), Z = 1.89, p = 0.030. The first row is the adopted reading.
centering train encoding_mean  dropped  blocks  percent    se     Z     p
      all   all           own        4       2   52.841 1.487 1.610 0.054
      all   all           own        0       2   52.635 1.429 1.403 0.080
      all   all      training        4       2   76.972 2.988 4.797 0.000
      all   all      training        0       2   74.755 2.916 4.678 0.000
      all folds           own        4       2   48.864 5.682 0.089 0.464
      all folds           own        0       2   49.020 5.613 0.077 0.469
      all folds      training        4       2   64.539 3.144 3.681 0.000
      all folds      training        0       2   63.664 3.091 3.616 0.000
      set   all           own        4       2   52.841 1.487 1.610 0.054
      set   all           own        0       2   52.635 1.429 1.403 0.080
      set   all      training        4       2   76.972 2.988 4.797 0.000
      set   all      training        0       2   74.755 2.916 4.678 0.000
      set folds           own        4       2   50.719 1.142 1.078 0.141
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,re
s=json.load(open([__import__('glob').glob('schemas/attempt*.json')][0][0]))
o=s['properties']['outcomes']['items']['properties']; print({k:o[k] for k in ('measured','deviations','assumed','seed_sensitive') if k in o})
print(json.dumps(s['properties']['findings'])[:3500]); print(s['properties']['inputs'])
print([k for k in s['properties']])
e=json.load(open(__import__('glob').glob('schemas/entry*.json')[0])); print(json.dumps(e['properties'])[:2500])
E
grep -n "NUM\|LOCAL_PATH =\|LONG_LITERAL =\|MAX_LIT" tools/entry.py | head; head -30 questions/$(ls questions | head -1)
```

```
{'measured': {'description': 'The values obtained, for claims with expected values: one number, or one per expected value, in the same order.', 'oneOf': [{'type': 'number'}, {'type': 'array', 'minItems': 1, 'items': {'type': 'number'}}]}, 'deviations': {'description': "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.", 'type': 'array', 'items': {'type': 'string', 'minLength': 1}}, 'assumed': {'description': 'True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).', 'type': 'boolean'}, 'seed_sensitive': {'type': 'boolean', 'description': 'True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3).'}}
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published c
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb/build.py <<'PY'
import re, sys, nbformat as nbf
src = open(sys.argv[1] + "/cells.py").read()
src = src.replace('''w = pd.DataFrame({k: {s: 100''', '''late = pd.Series({s: 100 * P[s]["enc"]["left DLPFC", "all", "C=1", "all", True, 0][:2, 4:].mean() for s in recordings})
print(f"  sensitivity: centered over all 48 volumes, then the first 4 dropped: {late.mean():.2f}%, p = {o.signed_rank(late, 50)[1]:.3f}")
w = pd.DataFrame({k: {s: 100''')
parts = re.split(r"^#%% (.*)\n", src, flags=re.M)[1:]
code = {h.split("|")[0]: (h.split("|")[1:] , c.strip("\n")) for h, c in zip(parts[::2], parts[1::2])}
md = {}
order = []
for block in re.split(r"^@@ ", open(sys.argv[1] + "/text.md").read(), flags=re.M)[1:]:
    head, body = block.split("\n", 1)
    order.append((head.strip(), body.strip("\n")))
nb = nbf.v4.new_notebook(metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}})
used = set()
for head, body in order:
    if head == "md":
        nb.cells.append(nbf.v4.new_markdown_cell(body))
    else:
        tags, c = code[head]; used.add(head)
        cell = nbf.v4.new_code_cell(c)
        if tags: cell.metadata["tags"] = tags
        nb.cells.append(cell)
assert used == set(code), set(code) - used
for i, c in enumerate(nb.cells): c["id"] = f"cell-{i:02d}"
nbf.write(nb, sys.argv[2]); print(len(nb.cells), "cells")
PY
cat > $TMPDIR/w/nb/text.md <<'E'
@@ md
# Reproducing Bursley et al. (2016) from OpenNeuro ds000168

**Paper.** Bursley JK, Nestor A, Tarr MJ, Creswell JD (2016). Awake, Offline Processing during
Associative Learning. *PLOS ONE* 11(4): e0127522.
[doi:10.1371/journal.pone.0127522](https://doi.org/10.1371/journal.pone.0127522). The claims file was
written from the version of record as PubMed Central serves it (PMC4847934). The paper links no code.

**Dataset.** [OPENNEURO:ds000168](https://openneuro.org/datasets/ds000168/versions/1.0.0), snapshot
1.0.0, [doi:10.18112/openneuro.ds000168.v1.0.0](https://doi.org/10.18112/openneuro.ds000168.v1.0.0).
The paper cites the dataset without a version. 1.0.0 is the most recent snapshot. The only other one,
00001, differs from it in `CHANGES` and `dataset_description.json` alone, so the choice changes no
result. The git or git-annex id of each metadata file read is printed below; those of the images are
in the snapshot's file list, which the code reads.

**What the dataset holds.** One T1 image and one 528-volume BOLD run for each of 35 subjects, the
timing of the task blocks, and seven accuracy scores per subject in the `*_scans.tsv` files. It holds
no reaction times, no single-trial responses, and not the second functional run (the "fast mapping"
task) that the paper mentions and does not report.

**Outside inputs.** The T1 template `canonical/avg152T1.nii` of SPM8 (GitHub `spm/spm8`, commit
29d67c0), as the paper normalized with SPM8's ICBM space template, and a hippocampus mask from the
Harvard-Oxford atlas in MNI space (TemplateFlow `tpl-MNI152NLin6Asym`, commit 318c81a), as the
criterion asks for a standard atlas. Both supply positions only.

| Claim | Tested here |
|---|---|
| fig2-distractor-improves-recall | yes |
| vocabulary-accuracy-no-difference | yes |
| vocabulary-rt-no-difference | blocked, no reaction times in the dataset |
| fig3-encoding-clusters | yes |
| table1-encoding-peaks | yes |
| fig4-dlpfc-discriminates-vocabulary-tasks | yes |
| fig4-prc-discriminates-vocabulary-tasks | yes |
| fig4-mfg-marginal-discrimination | yes |
| fig4-precentral-no-discrimination | yes |
| hippocampus-no-discrimination | yes |
| fig4-dlpfc-encoding-classified-as-distractor | yes |
| fig4-prc-encoding-not-above-chance | yes |
| no-temporal-proximity-effect | yes |

No step draws random numbers, so no claim has a seed.
@@ setup
@@ md
## Data check

The events files call all four vocabulary blocks `vocabulary`. A block is taken as the
distractor-condition one when it directly follows an encoding block, as in the paper's Procedure.
@@ sanity
@@ md
The block counts, the two task orders, the 120 s and 80 s blocks and the 1,320 s run agree with the
paper. The trivia block is 70 s in the files and 60 s in the paper; it enters only one reading of the
first-level model. The scores are integers within 0 to 16 and 0 to 15.
@@ md
### Two subjects share one recording
@@ f1
@@ md
sub-07 and sub-11 have the same T1 image and the same BOLD run, byte for byte, while their sex, task
order and scores differ. The recording is counted once below. Whose it is can be told from the task
order, tested further down.
@@ md
### What is not in the files
@@ f2
@@ f3
@@ f4
@@ md
## Behaviour

### fig2-distractor-improves-recall

> performance in the distractor task condition (mean number of animals identified = 8.73, standard
> deviation = 1.75 ... was superior to performance in the immediate recall condition (mean number of
> animals identified = 7.94, std. dev. = 1.88

All 35 subjects are used: the scores of sub-07 and sub-11 differ, so they are not duplicated.
@@ beh1
@@ md
**Result: reproduced.** Subjects identified 8.73 animals after the distractor task and 7.94 at
immediate recall, t(34) = 2.142, p = 0.039, equal to the paper's values to the digits printed (its
p is 0.040). The difference is small and not even across the design: it is 1.25 animals in order B
(p = 0.018) and 0.17 in order A (p = 0.762), and a two-sided signed-rank test gives p = 0.056.
@@ md
### vocabulary-accuracy-no-difference

> There was no difference in accuracy (paired-samples t-test; t (34) = 0.729, P = 0.471) ... between
> the distractor-condition (mean accuracy = 7.41 / 15, std. dev. = 2.54 ... and independent (mean
> accuracy = 7.16 / 15, std. dev. = 2.68
@@ beh2
@@ md
**Result: reproduced.** 7.41 against 7.16 correct of 15, difference 0.26 (95% interval -0.46 to 0.97),
t(34) = 0.729, p = 0.471, as printed. The paper's standard deviations (2.54 and 2.68) are those over
all 70 task occurrences, not over the 35 subject means the test uses (2.29 and 2.21). Leaving out
sub-42, who scored 0 on all four tasks, gives the same p.
@@ md
### vocabulary-rt-no-difference

Blocked. No file of the dataset holds reaction times or single responses (cell
`finding-no-reaction-times`), and the paper names no other place for them.
@@ md
## Processing of the images

Each BOLD run is realigned to its first volume, registered to the subject's T1, normalized to MNI
space, and resampled once, to the 3 mm grid of SPM8's default bounding box. Smoothed copies (8 mm) go
to the first-level model; the pattern analyses use the unsmoothed ones. `offline.py` says where each
parameter comes from.
@@ proc
@@ imgcheck
@@ md
The normalized images overlap the template in every recording. `voxels_missing` counts the kept voxels
that fall outside the field of view; a sphere's missing voxels are left out of its patterns.
@@ md
### Are the images on the clock of the events files?

The block regressors are fitted in each subject's own task order and in the other order, and with the
blocks shifted in time.
@@ timing
@@ md
Every recording fits its own subject's order better than the other, and the fit is best at no shift on
average, so the events files and the images share a clock to within about two volumes.
@@ f5
@@ md
The shared recording follows sub-07's order, not sub-11's. It is therefore used as sub-07's, and
sub-11's own images are missing from the dataset: the image analyses have 34 recordings.
@@ f6
@@ md
No recording moves by a tenth of a millimetre in 22 minutes, which is not plausible for people in a
scanner, while the same code finds a known displacement. This is consistent with the runs having been
realigned before deposit. The dataset does not say so, and the six motion regressors below carry only
what is left.
@@ md
## Encoding against baseline

### fig3-encoding-clusters

> This analysis identified clusters in PrC, left middle frontal gyrus, left DLPFC, and right
> precentral gyrus

Reading (1a), both functional runs, cannot be run, as the second run is not in the dataset; (1b), this
run alone, is used. Readings (2a) and (2b) are both shown. (2a) is the adopted one: the Methods say the
model leaves "fixation as an implicit baseline", so the instruction, bonus and trivia screens cannot be
in the baseline. A cluster's peak is any local maximum in it, as the criterion asks for "a peak"; the
count by each cluster's highest peak alone is printed beside it.
@@ fig3
@@ fig3var
@@ md
**Result: partially reproduced, resting on an assumption.** Two of the four clusters are found under
both readings of the model: left DLPFC, with a peak of t = 8.45 9.0 mm from the paper's coordinate, and
PrC, with a peak of t = 7.51 10.8 mm away. Left middle frontal gyrus (highest t within 15 mm 4.05)
and right precentral gyrus (4.22) stay below the threshold of 5.47. The PrC peak is a local maximum in
a cluster of 4,933 voxels whose highest peak, t = 19.8, is in occipital cortex. Counting only each
cluster's highest peak, none of the four is found under (2a) and one under (2b), and the claim would
not be reproduced. With the duplicated recording left in, (2a) finds one. The largest activation here,
in visual cortex, is not in Table 1.
@@ md
### table1-encoding-peaks

The paper's Table 1 gives peak t-values of 7.59, 6.98, 6.45 and 6.43 and sizes of 116, 118, 37 and 107
voxels.
@@ tab1
@@ md
**Result: not reproduced.** One of the eight values is within tolerance under (2a), the PrC peak
(7.51 against 7.59), and none under (2b). The left DLPFC peak is higher than the paper's (8.45 against
6.45) and its cluster ten times larger (391 against 37 voxels), and two of the clusters are absent.
@@ md
## Patterns in the two vocabulary tasks

Each region is a sphere of 15 mm (515 voxels) at the paper's coordinate. The readings of the criterion
are (1) centering over (a) each block, (b) all four blocks or (c) the training and the testing set; (2)
two folds or four; (3) d' from pooled counts or averaged over folds; (4) C = 1 or a hard margin.

The adopted reading was fixed before any pattern result was seen: (1b), as the Methods center "the
resulting patterns ... prior to classification separately for each ROI", before any split is made; two
folds, as the Methods train on "one block of each type" and test on "the remaining blocks"; pooled
counts; C = 1.
@@ mvpa
@@ md
Centering over each block makes the training patterns of each class sum to zero, and then no linear
classifier does better than w = 0. Reading (1a) therefore gives d' = 0 for everyone and cannot be what
the paper did. The cost makes no difference: on image intensities every solution is a hard margin. The
control shows that the same classifier separates encoding from vocabulary blocks in all six regions.

The pairings explain the strongly negative d' of the four-fold readings. When the first block of one
task and the second of the other train, the classifier learns early against late in the run, and the
test blocks have the opposite order. Slow signal change over the run is larger than any difference
between the tasks.
@@ showfn
@@ md
### fig4-dlpfc-discriminates-vocabulary-tasks

> Indeed, both left DLPFC (Wilcoxon rank-sum Z = 1.99, P = 0.023) and PrC ... contained local
> information sufficient for a linear classifier to discriminate between the tasks
@@ d1
@@ md
**Result: not reproduced.** Mean d' is 0.177, Z = 0.45, p = 0.325 over 34 recordings under the adopted
reading, against the paper's Z = 1.99, p = 0.023. No reading reaches p < 0.05 (the lowest is 0.313).
With the duplicated recording left in, p = 0.262.
@@ md
### fig4-prc-discriminates-vocabulary-tasks

> Indeed, both left DLPFC ... and PrC ( Z = 2.50, P = 0.006) contained local information sufficient for
> a linear classifier to discriminate between the tasks
@@ d2
@@ md
**Result: not reproduced.** Mean d' is 0.194, Z = 1.40, p = 0.081 under the adopted reading, in the
paper's direction and weaker (Z = 2.50, p = 0.006). No reading of the criterion reaches p < 0.05. One
variant does: a sphere at the peak found here, 10.8 mm away, gives d' = 0.223, p = 0.031.
@@ md
### fig4-mfg-marginal-discrimination

> Local information contained in left middle frontal gyrus was marginally significant for
> discrimination ( Z = 1.53, P = 0.063)
@@ d3
@@ md
**Result: not reproduced.** Mean d' is 0.049, Z = 0.34, p = 0.368, and every reading gives p of 0.10 or
more (the lowest is 0.270), so there is no marginal effect.
@@ md
### fig4-precentral-no-discrimination

> In the former analysis, classification performance was significantly better than chance in left DLPFC
> and PrC.
@@ d4
@@ md
**Result: reproduced.** Mean d' is -0.119, Z = -1.68, p = 0.954; the paper's figure shows about -0.21.
No reading gives p < 0.05.
@@ md
### hippocampus-no-discrimination

> The left and right hippocampal ROIs defined post hoc did not contain local information sufficient for
> discrimination.

The masks are the Harvard-Oxford hippocampi at the 25% threshold, reading (a) of the criterion. The
variant with each subject's own segmented hippocampus was not run.
@@ d5
@@ md
**Result: reproduced, resting on an assumption (the atlas).** Mean d' is -0.133 on the left (p = 0.690)
and -0.284 on the right (p = 0.827), and no reading gives p < 0.05 on either side. As the same analysis
does not find the effect in left DLPFC or PrC either, this absence says little about the hippocampus.
@@ dfig
@@ md
## Encoding activity classified as one of the two vocabulary tasks

The criterion leaves open the training set (all four blocks, or the training blocks of each fold), the
first 4 encoding volumes (dropped or kept), and the mean removed from the encoding volumes (their own,
or that of the training data). The adopted reading is all four blocks, as the paper "trained the
pattern classifier on the distractor-condition and independent vocabulary task activity"; the first 4
dropped, as the reason the Methods give, hemodynamic lag, holds for encoding too; and the encoding
volumes' own means, as the Methods center patterns "around their means". The standard errors support the
last choice: the paper's Figure 4 shows about 1 point.
@@ encfn
@@ md
### fig4-dlpfc-encoding-classified-as-distractor

> activity during encoding in left DLPFC was classified significantly more often as the
> distractor-condition vocabulary task than as the independent vocabulary task (52.0% overall
> classification as the distractor-condition task; Wilcoxon rank-sum Z = 1.89, P = 0.030)
@@ e1
@@ md
**Result: not reproduced, resting on an assumption.** Under the adopted reading 52.84% of encoding
volumes are classified as the distractor-condition task, within a point of the paper's 52.0%, but the
test gives Z = 1.61, p = 0.054, just over the threshold. The readings disagree. Removing the training
data's mean gives 64 to 77% with p < 0.001, which would be a partial reproduction with standard errors
of about 3 points; every reading with the encoding volumes' own mean gives p between 0.054 and 0.469.
The variant with all three encoding blocks gives 52.5%, p = 0.024. The result is thus close to the
paper's and not robust. It is also not specific to left DLPFC: the left hippocampus, which does not
discriminate the tasks, gives 52.5%, p = 0.005.
@@ md
### fig4-prc-encoding-not-above-chance

> In the latter analysis, encoding activity was classified as the distractor-condition vocabulary task
> significantly above chance frequency in left DLPFC.
@@ e2
@@ md
**Result: reproduced, resting on an assumption.** Under the adopted reading 48.93% of encoding volumes
are classified as the distractor-condition task, p = 0.899 (the paper shows about 50.5%). With the
training data's mean removed instead, the percentage is 60 to 66% and p is 0.005 or less, which would
not reproduce the claim.
@@ md
### no-temporal-proximity-effect

> We found no evidence of such a positive correlation between classification proportion and volume
> number of the encoding period ( r (33) = –0.31, P = 0.964)
@@ e3
@@ md
**Result: not reproduced.** The proportion classified as the distractor-condition task rises over the
encoding period, from 33% in the first volumes used to about 60% from the sixth group on. With one
point per volume, r = 0.83 under the adopted reading and 0.83 to 0.93 under all of them, where the
paper has -0.31. The rise is present in both task orders (0.84 and 0.71) and in any 35 consecutive
volumes (r of at least 0.65). As a mean of per-recording correlations it is 0.27 (p = 0.057 on 33
degrees of freedom), positive in 27 of 34 recordings. This is the pattern the paper says would point to
temporal proximity. The volumes of a block are not independent, so the p-values of reading (a) are too
small, and slow signal change or the response to block onset could also produce the rise.
@@ md
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

| Claim | Outcome |
|---|---|
| fig2-distractor-improves-recall | reproduced |
| vocabulary-accuracy-no-difference | reproduced |
| vocabulary-rt-no-difference | blocked: data missing |
| fig3-encoding-clusters | partially reproduced (assumption) |
| table1-encoding-peaks | not reproduced |
| fig4-dlpfc-discriminates-vocabulary-tasks | not reproduced |
| fig4-prc-discriminates-vocabulary-tasks | not reproduced |
| fig4-mfg-marginal-discrimination | not reproduced |
| fig4-precentral-no-discrimination | reproduced |
| hippocampus-no-discrimination | reproduced (assumption) |
| fig4-dlpfc-encoding-classified-as-distractor | not reproduced (assumption) |
| fig4-prc-encoding-not-above-chance | reproduced (assumption) |
| no-temporal-proximity-effect | not reproduced |

The behavioural results are reproduced to the printed digits. The encoding map agrees with the paper in
left DLPFC and in part in PrC. The pattern results that carry the paper's account of reactivation are
not found.

**How the analysis differs from the paper's.** SPM8 needs MATLAB and was not run. Realignment, the
first-level model and the random field threshold are re-implemented from its source; coregistration and
normalization use ANTs. There are 34 recordings, not 35, as one is deposited twice. The deposited runs
appear to have been realigned already, so the motion regressors differ from the paper's. Only one of
the two functional runs is in the dataset.

**What was found about the dataset.**

- sub-07 and sub-11 have identical T1 and BOLD files. The task order shows that the recording is
  sub-07's; sub-11's is missing.
- There are no reaction times and no single-trial responses.
- The BOLD runs appear to have been realigned before deposit, and nothing says so.
- sub-42 scores 0 on all four vocabulary tasks, which guessing would not give; the responses may not
  have been recorded.
- The file named in each `*_scans.tsv` does not exist under that name, and the events files do not say
  which vocabulary blocks belong to which condition.

**Questions for the paper's authors.** Over which volumes were the patterns centered, in the vocabulary
and in the encoding blocks? Which blocks trained the classifier in each fold, and in the encoding
analysis? Were slow signal changes removed before classification? Which 35 points does r(33) rest on?
Was the contrast behind Table 1 encoding against fixation, given that it lists no visual cortex?
E
cat > entries/bursley-2016/requirements.in <<'E'
antspyx
ipykernel
matplotlib
nibabel
numpy
pandas
scikit-learn
scipy
E
cat > entries/bursley-2016/entry.yaml <<'E'
schema_version: 1
name: bursley-2016
type: reproduction
title: Offline processing during associative learning (Bursley et al. 2016)
description: Tests the findings of Bursley, Nestor, Tarr and Creswell (2016) on OpenNeuro ds000168, which
  holds fMRI and accuracy scores of 35 subjects who learned names of fictitious animals. It compares
  recall after a distractor task and at once, maps encoding against baseline, and classifies activity
  patterns in the two vocabulary tasks and during encoding. The preprocessing follows the source of
  SPM8 in Python, with ANTs for the normalization.
license: Apache-2.0
notebooks:
- path: reproduce_bursley_2016.ipynb
  title: Reproducing Bursley et al. (2016) from OpenNeuro ds000168
  runtime_minutes: 18
helpers:
- offline.py
related:
- id: openneuro:ds000168/1.0.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0127522
  relation: reproduces
E
grep ipykernel entries/fouke-2025/requirements.lock.txt | head -2
$TMPDIR/w/v/bin/python -c "import nbformat" 2>/dev/null || true
python $TMPDIR/w/nb/build.py $TMPDIR/w/nb entries/bursley-2016/reproduce_bursley_2016.ipynb
python tools/entry.py lock entries/bursley-2016 2>&1 | tail -5; python tools/entry.py check entries/bursley-2016 | tail; date -u
```

```
69 cells
wrote bursley-2016/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Wed Dec 30 21:31:51 UTC 2026
```

**Agent calls Bash**

```bash
cat > entries/bursley-2016/README.md <<'E'
# Bursley, Nestor, Tarr & Creswell (2016) from OpenNeuro ds000168

Tests the findings of [Bursley et al. (2016)](https://doi.org/10.1371/journal.pone.0127522) on
[OPENNEURO:ds000168](https://openneuro.org/datasets/ds000168/versions/1.0.0), snapshot 1.0.0: block
fMRI and accuracy scores of 35 subjects who learned the names of fictitious animals and were tested at
once or after a two-minute vocabulary task.

| Claim | Outcome |
|---|---|
| Recall is better after the distractor task (8.73 against 7.94 of 16) | Reproduced |
| Vocabulary accuracy does not differ between the two tasks | Reproduced |
| Vocabulary reaction time does not differ | Blocked: data missing |
| Encoding activates PrC, left MFG, left DLPFC and right precentral gyrus | Partially reproduced (assumption) |
| Peak t-values and cluster sizes of Table 1 | Not reproduced |
| Left DLPFC patterns discriminate the two vocabulary tasks | Not reproduced |
| PrC patterns discriminate them | Not reproduced |
| Left MFG discriminates them marginally | Not reproduced |
| Right precentral gyrus does not discriminate them | Reproduced |
| The hippocampi do not discriminate them | Reproduced (assumption) |
| Encoding in left DLPFC is classified as the distractor-condition task | Not reproduced (assumption) |
| Encoding in PrC is not | Reproduced (assumption) |
| No rise of that classification over the encoding period | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Two subjects, sub-07 and sub-11, have identical image files. The recording follows sub-07's task order,
so sub-11's images are missing and the image analyses use 34 recordings. The paper used SPM8 in MATLAB;
here its steps are re-implemented from its source, with ANTs for coregistration and normalization.

Checks made that passed: block counts, order and timing against the paper; every recording fits its own
subject's task order better than the other one; the blocks and the images share a clock; the normalized
images overlap the template; the realignment finds a known displacement; the classifier separates
encoding from vocabulary blocks.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bursley-2016-01.yaml`](../../attempts/bursley-2016-01.yaml).

- `reproduce_bursley_2016.ipynb`: the analysis. It takes about 17 minutes on 4 CPUs, most of it
  registration, and streams 3.7 GB.
- `offline.py`: loading, labelling of the blocks, realignment, normalization, first and second level,
  and the pattern analyses. Other notebooks on this dataset can import it.
E
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/nb/text.md'; s=open(p).read()
a="from 33% in the first volumes used to about 60% from the sixth group on. With one\npoint per volume, r = 0.83 under the adopted reading and 0.83 to 0.93 under all of them, where the\npaper has -0.31."
assert a in s
s=s.replace(a,"from 33% in the first four volumes used to about 60% from the fifth group of four on. With\none point per volume, r = 0.83 under the adopted reading and 0.83 to 0.93 under all of them (0.79 with\nall three encoding blocks), where the paper has -0.31.")
open(p,'w').write(s)
E
python $TMPDIR/w/nb/build.py $TMPDIR/w/nb entries/bursley-2016/reproduce_bursley_2016.ipynb; python -c "
import json;F=json.load(open('$TMPDIR/w/files.json'))['data']['snapshot']['files'];print(sum(f['size'] for f in F if f['filename'].endswith('nii.gz'))/1e9)"
date -u; python tools/entry.py all entries/bursley-2016 2>&1 | tail -15; date -u; ls -la executed/bursley-2016
```

**Agent calls Bash**

```bash
cat > attempts/bursley-2016-01.yaml <<'E'
schema_version: 3
id: bursley-2016-01
datasets:
- archive: openneuro
  id: ds000168
  version: 1.0.0
  doi: 10.18112/openneuro.ds000168.v1.0.0
  relation: primary
paper: doi:10.1371/journal.pone.0127522
date: 2026-12-30
entry: bursley-2016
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
    url: https://github.com/encorescience/encore-registry/actions/runs/52822666136
inputs:
- what: The T1 template canonical/avg152T1.nii of SPM8, as the target of the normalization (the Methods
    normalize to MNI space with SPM8 and its ICBM space template). The SPM8 source at the same commit
    was read for its defaults and algorithms.
  source: https://github.com/spm/spm8 at commit 29d67c03ecd49bac7daca905c734aacc15dadc78
- what: Left and right hippocampus masks, Harvard-Oxford subcortical atlas at the 25% threshold in MNI
    space (tpl-MNI152NLin6Asym_atlas-HOSPA_seg-th25_res-2_dseg.nii.gz, MD5
    548ff520a41f3350a53932a03910cf13), for hippocampus-no-discrimination, whose criterion asks for a
    standard atlas.
  source: https://github.com/templateflow/tpl-MNI152NLin6Asym at commit 318c81a96ed68654e4f07f369866060b538daedd
outcomes:
- claim: fig2-distractor-improves-recall
  outcome: reproduced
  notebook: reproduce_bursley_2016.ipynb
  output: claim:fig2-distractor-improves-recall
  measured:
  - 8.73
  - 7.94
  - 2.142
  notes: Over 35 subjects, 8.73 (sd 1.75) against 7.94 (sd 1.88), difference 0.79 (95% interval 0.04 to
    1.53), t(34) = 2.142, p = 0.039 (the paper prints 0.040). By task order the difference is 0.17 in
    order A (15 subjects, p = 0.762) and 1.25 in order B (20 subjects, p = 0.018). A two-sided
    signed-rank test gives p = 0.056. Without sub-07 or without sub-11, who share one set of images
    but not their scores, p = 0.047 and 0.032.
- claim: vocabulary-accuracy-no-difference
  outcome: reproduced
  notebook: reproduce_bursley_2016.ipynb
  output: claim:vocabulary-accuracy-no-difference
  measured:
  - 7.41
  - 7.16
  notes: 7.41 against 7.16 of 15, difference 0.26 (95% interval -0.46 to 0.97), t(34) = 0.729,
    p = 0.471, as printed. The printed standard deviations (2.54 and 2.68) are those over all 70
    task occurrences; over the 35 subject means they are 2.29 and 2.21. Without sub-42, who scored 0 on
    all four tasks, p = 0.471.
- claim: vocabulary-rt-no-difference
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_bursley_2016.ipynb
  output: finding-no-reaction-times
  notes: The dataset holds no reaction times. The events files have onset, duration and task for whole
    blocks, the scans files seven accuracy scores, and participants.tsv sex and age. The paper and its
    data statement name no other place for them.
- claim: fig3-encoding-clusters
  outcome: partially_reproduced
  assumed: true
  notebook: reproduce_bursley_2016.ipynb
  output: claim:fig3-encoding-clusters
  notes: Two of four clusters are found under both readings of the model. With the screens modelled (2a,
    adopted) the threshold is t(33) = 5.47. Left DLPFC has a peak of t = 8.45 at (-51, 8, 28), 9.0 mm from
    Table 1, and PrC one of t = 7.51 at (-24, -73, 40), 10.8 mm away. Left middle frontal and right
    precentral gyrus reach 4.05 and 4.22 within 15 mm. With the screens in the baseline (2b) the same two
    are found (8.02 and 6.52). The PrC peak is a local maximum of a cluster of 4,933 voxels whose
    highest peak (t = 19.8) is in occipital cortex. By each cluster's highest peak alone 0 of 4 are found
    under (2a) and 1 under (2b), which would be not reproduced. With the duplicated recording left in,
    (2a) finds 1 and (2b) 2. Other clusters are in medial frontal, right inferior frontal and left
    orbital frontal cortex and near the thalamus. Question for the authors, was the contrast of
    Table 1 encoding against fixation, given that it lists no visual cortex?
  deviations:
  - SPM8 needs MATLAB and was not run. Realignment, smoothing, the first-level model and the random field
    threshold are re-implemented from its source; coregistration and normalization use ANTs (rigid, then
    affine and SyN to SPM8's avg152T1) in place of unified segmentation.
  - 34 recordings, where the paper has 35, as the images of sub-11 are a copy of those of sub-07.
  - Reading (1a), both functional runs, could not be run, as the second run is not in the dataset; (1b) is
    used.
  - Assumed, the instruction, bonus and trivia screens have regressors, as the Methods leave "fixation as
    an implicit baseline" (Univariate Functional Localizer). Both readings give the same outcome.
  - Assumed, a peak of a cluster is any local maximum in it, as the criterion says "a peak". The outcome
    depends on it.
  - The deposited runs appear to have been realigned already, so the six motion regressors hold only what
    is left (at most 0.085 mm).
- claim: table1-encoding-peaks
  outcome: not_reproduced
  notebook: reproduce_bursley_2016.ipynb
  output: claim:table1-encoding-peaks
  notes: Under (2a) one of eight values is within tolerance, the PrC peak (7.51 against 7.59). Left DLPFC
    has t = 8.45 against 6.45 and 391 voxels against 37, PrC 4,933 voxels against 116, and left middle
    frontal and right precentral gyrus have no cluster. Under (2b) none is within tolerance (PrC 6.52
    and 3,324 voxels, left DLPFC 8.02 and 204 voxels). At the Table 1 coordinates themselves t is 1.12,
    1.81, 7.71 and 3.07 under (2a).
  deviations:
  - As for fig3-encoding-clusters (SPM8 re-implemented, ANTs normalization, 34 recordings, one run). Peak
    height and cluster size depend on the normalization and the threshold more than the presence of a
    cluster does.
- claim: fig4-dlpfc-discriminates-vocabulary-tasks
  outcome: not_reproduced
  notebook: reproduce_bursley_2016.ipynb
  output: claim:fig4-dlpfc-discriminates-vocabulary-tasks
  notes: Mean d' 0.177 (s.e. 0.222), Z = 0.45, p = 0.325, n = 34 under the adopted reading (paper Z = 1.99,
    p = 0.023, mean d' about 0.30). No reading gives p < 0.05; the lowest is 0.313. Centering by block
    leaves no information for a linear classifier (d' = 0), four folds give d' of -1.3 to -1.8 because the
    crossed pairings confound task with time in the run, and C = 1 and a hard margin give identical
    results. With the duplicated recording left in p = 0.262, at the peak found here p = 0.461, by a
    rank-sum test p = 0.594. The same classifier separates encoding from vocabulary blocks in this region
    (d' 0.41, p = 0.003). Questions for the authors, over which volumes were patterns centered, which
    blocks trained each fold, and were slow signal changes removed?
  deviations:
  - Preprocessing as for fig3-encoding-clusters, without smoothing; 34 recordings.
  - Centering over all four blocks, two folds, pooled counts and C = 1 are shown as the main reading,
    chosen before any pattern result was seen, from the Methods (patterns are centered "prior to
    classification separately for each ROI"; training on "one block of each type" and testing on "the
    remaining blocks"). Every reading gives the same outcome.
  - Rates of 0 or 1 are moved by half a count, a standard choice.
- claim: fig4-prc-discriminates-vocabulary-tasks
  outcome: not_reproduced
  notebook: reproduce_bursley_2016.ipynb
  output: claim:fig4-prc-discriminates-vocabulary-tasks
  notes: Mean d' 0.194 (s.e. 0.170), Z = 1.40, p = 0.081, n = 34 under the adopted reading (paper Z = 2.50,
    p = 0.006, mean d' about 0.43), the same direction and weaker. No reading of the criterion gives
    p < 0.05. With the duplicated recording left in p = 0.055. One variant passes, a sphere at the peak
    found here, (-24, -73, 40), with d' 0.223 and p = 0.031. Order A alone gives p = 0.017, order B 0.395.
  deviations:
  - As for fig4-dlpfc-discriminates-vocabulary-tasks. Every reading gives the same outcome.
- claim: fig4-mfg-marginal-discrimination
  outcome: not_reproduced
  notebook: reproduce_bursley_2016.ipynb
  output: claim:fig4-mfg-marginal-discrimination
  notes: Mean d' 0.049 (s.e. 0.169), Z = 0.34, p = 0.368, n = 34 (paper Z = 1.53, p = 0.063, mean d' about
    0.15). The lowest p of any reading is 0.270, so none falls between 0.05 and 0.10.
  deviations:
  - As for fig4-dlpfc-discriminates-vocabulary-tasks. Every reading gives the same outcome.
- claim: fig4-precentral-no-discrimination
  outcome: reproduced
  notebook: reproduce_bursley_2016.ipynb
  output: claim:fig4-precentral-no-discrimination
  notes: Mean d' -0.119 (s.e. 0.120), Z = -1.68, p = 0.954, n = 34; the paper's figure shows about -0.21. No
    reading gives p < 0.05.
  deviations:
  - As for fig4-dlpfc-discriminates-vocabulary-tasks. Every reading gives the same outcome.
- claim: hippocampus-no-discrimination
  outcome: reproduced
  assumed: true
  notebook: reproduce_bursley_2016.ipynb
  output: claim:hippocampus-no-discrimination
  notes: Left mean d' -0.133, Z = -0.50, p = 0.690; right -0.284, Z = -0.94, p = 0.827; n = 34. No reading
    gives p < 0.05 on either side. The analysis does not find the effect in left DLPFC or PrC either,
    so the absence is weak evidence about the hippocampus. Question for the authors, which atlas or
    segmentation defined the ROIs?
  deviations:
  - As for fig4-dlpfc-discriminates-vocabulary-tasks.
  - Assumed, the ROIs are atlas masks, the reading the criterion says decides; the Harvard-Oxford atlas at
    25% is the choice made here (205 and 202 voxels). The paper says only "anatomically defined". The
    variant with each subject's segmented hippocampus was not run.
- claim: fig4-dlpfc-encoding-classified-as-distractor
  outcome: not_reproduced
  assumed: true
  notebook: reproduce_bursley_2016.ipynb
  output: claim:fig4-dlpfc-encoding-classified-as-distractor
  measured: 52.84
  notes: Under the adopted reading 52.84% (s.e. 1.49), Z = 1.61, p = 0.054, n = 34. The mean is within
    tolerance of 52.0% and the test is just over 0.05. The readings disagree. With the encoding volumes
    centered on their own means p is 0.054 to 0.469; with the training data's means removed the percentage
    is 64 to 77% with p < 0.001, which would be a partial reproduction. All three encoding blocks give
    52.5%, p = 0.024; the duplicated recording left in gives p = 0.075. The left hippocampus, which does not
    discriminate the tasks, gives 52.5%, p = 0.005, so the effect is not specific to left DLPFC.
    Questions for the authors, which blocks trained this classifier, were the first encoding volumes
    dropped, and which mean was removed from the encoding volumes?
  deviations:
  - Preprocessing and recordings as for fig4-dlpfc-discriminates-vocabulary-tasks.
  - Assumed, chosen before any pattern result was seen, training on all four vocabulary blocks ("We trained
    the pattern classifier on the distractor-condition and independent vocabulary task activity",
    Results), the first 4 encoding volumes dropped (the hemodynamic lag of the Methods applies to
    encoding too), and encoding volumes centered on their own means (Methods, "centered around their
    means"). The standard error in Figure 4, about 1 point, is close to that of this reading (1.5) and
    not to that of the training data's means (3.0).
  - A first version of the code centered the encoding volumes before dropping the first 4. That gives p
    below 0.05 and is shown in the notebook as a sensitivity check. The order was corrected because the Methods
    exclude the volumes first and center the resulting patterns.
- claim: fig4-prc-encoding-not-above-chance
  outcome: reproduced
  assumed: true
  notebook: reproduce_bursley_2016.ipynb
  output: claim:fig4-prc-encoding-not-above-chance
  notes: Under the adopted reading 48.93% (s.e. 1.55), Z = -1.28, p = 0.899, n = 34 (paper about 50.5%).
    Every reading with the encoding volumes' own means gives p of 0.36 or more; with the training data's
    means removed the percentage is 60 to 66% with p of 0.005 or less, which would not reproduce the
    claim.
  deviations:
  - Assumed, the reading of fig4-dlpfc-encoding-classified-as-distractor, for the same reasons.
- claim: no-temporal-proximity-effect
  outcome: not_reproduced
  notebook: reproduce_bursley_2016.ipynb
  output: claim:no-temporal-proximity-effect
  notes: With one point per volume r = 0.83 over 44 volumes under the adopted reading (one-tailed
    p = 1.3e-12), and 0.83 to 0.93 under every reading of the classifier, where the paper has r(33) = -0.31.
    The percentage rises from 33% in volumes 5 to 8 to about 60% from volume 21 on, in both task orders
    (r 0.84 and 0.71). Any 35 consecutive volumes give r of 0.65 to 0.88. Reading (b), the mean of
    per-recording correlations, gives 0.27, p = 0.057 on 33 degrees of freedom, positive in 27 of 34. The
    volumes are not independent, so the p-values of reading (a) are too small. Slow signal change or the
    response to block onset could produce the rise as well as temporal proximity. Question for the
    authors, which 35 points does the correlation rest on?
  deviations:
  - The classifier is that of fig4-dlpfc-encoding-classified-as-distractor. Every reading of it gives the same
    outcome under reading (a), which decides.
  - 44 or 48 volumes, where the paper's 33 degrees of freedom mean 35 points.
findings:
- kind: other
  about: data
  severity: critical
  statement: sub-07 and sub-11 have the same T1 image and the same BOLD run, byte for byte, while their
    sex, task order and scores differ. The recording follows sub-07's task order (variance explained by the
    task blocks 0.078 against 0.050 for sub-11's; every other recording fits its own order better), so the
    files under sub-11 are a copy and sub-11's own images are missing. An analysis that takes the files as
    given counts one person twice and models sub-11 with the wrong blocks.
  versions:
  - "00001"
  - 1.0.0
  notebook: reproduce_bursley_2016.ipynb
  output: finding-duplicate-recording
- kind: data_missing
  severity: major
  statement: The dataset has no reaction times and no single-trial responses. The events files give whole
    blocks and the scans files totals per task, so the paper's reaction time result cannot be tested.
  notebook: reproduce_bursley_2016.ipynb
  output: finding-no-reaction-times
- kind: metadata_insufficient
  severity: major
  statement: The BOLD runs appear to have been realigned before deposit, and neither the README nor the
    sidecars say so. The largest shift from the first volume is 0.085 mm over 22 minutes in all 34 distinct
    recordings (median 0.033 mm), and the header description reads FSL5.0. The original motion estimates
    are not given, so motion cannot be modelled or used to exclude subjects as in the paper.
  notebook: reproduce_bursley_2016.ipynb
  output: finding-already-realigned
- kind: data_missing
  severity: minor
  statement: Each subject has one functional run (task OP). The paper describes a second 528-volume run
    of a "fast mapping" task in the same session, whose results it does not report. The dataset does not
    mention that it is left out.
  notebook: reproduce_bursley_2016.ipynb
  output: finding-no-reaction-times
- kind: other
  about: data
  severity: minor
  statement: sub-42 has 0 correct on all four vocabulary tasks (60 four-choice items, for which guessing
    has a probability of 3e-8), while the recall scores are ordinary. The zeros may stand for responses that
    were not made or not recorded. The paper's means include them.
  notebook: reproduce_bursley_2016.ipynb
  output: finding-zero-vocabulary-scores
- kind: metadata_error
  severity: minor
  statement: The filename column of every scans.tsv names func/sub-XX_task_OP.nii.gz, which does not exist;
    the file is func/sub-XX_task-OP_bold.nii.gz.
  notebook: reproduce_bursley_2016.ipynb
  output: finding-scans-filename
- kind: metadata_insufficient
  severity: minor
  statement: The events files call the distractor-condition and the independent vocabulary blocks alike
    (vocabulary) and have no sidecar. The condition has to be read from the order of blocks. They also give the
    trivia block 70 s, where the paper says 60 s.
  notebook: reproduce_bursley_2016.ipynb
  output: sanity
- kind: methods_unavailable
  statement: The paper does not say enough to repeat its pattern analyses, and links no code. Questions for
    the authors. Over which volumes were the patterns centered (each block, the run, or the training and
    the testing set)? Which blocks trained the classifier in each fold, and in the encoding analysis? Were
    the first encoding volumes dropped, and which mean was removed from them? Were slow signal changes
    removed? Which SVM software and cost were used? How were the hippocampal ROIs defined? The encoding
    results change with these choices.
- kind: methods_unavailable
  statement: Table 1 lists four clusters for encoding against baseline and none in visual cortex, where
    viewing images against fixation gives the largest activation here (t = 19.8). Question for the authors.
    Was the contrast encoding against fixation, were instruction, bonus and trivia screens modelled, and did
    the analysis cover the second run?
- kind: paper_inconsistency
  statement: The Methods name a Wilcoxon signed-rank test for the pattern analyses and the Results a
    rank-sum test. The correlation over the volumes of the encoding period has 33 degrees of freedom,
    while the period has 48 volumes. The standard deviations printed with the vocabulary means are over 70
    task occurrences, while the test beside them has 34 degrees of freedom.
E
date -u
```

```
69 cells
3.85959789
Wed Dec 30 21:32:10 UTC 2026
Installed kernelspec registry-bursley-2016 in executed/bursley-2016/.venv/share/jupyter/kernels/registry-bursley-2016
0 error(s)
pass  reproduce_bursley_2016.ipynb  (924 s)
Wed Dec 30 21:47:49 UTC 2026
total 488
drwxr-xr-x 3 runner runner   4096 Dec 30 21:47 .
drwxr-xr-x 3 runner runner   4096 Dec 30 21:32 ..
-rw-r--r-- 1 runner runner    318 Dec 30 21:47 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 30 21:32 .venv
-rw-r--r-- 1 runner runner 478290 Dec 30 21:47 reproduce_bursley_2016.ipynb
-rw-r--r-- 1 runner runner    172 Dec 30 21:47 result.json
```

```
Wed Dec 30 21:47:49 UTC 2026
```

**Agent**

The clean run passes in 15.4 minutes. Next I'm diffing its outputs against the development log my conclusions were written from, viewing the figures and checking the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb/out.py <<'E'
import nbformat,sys,base64,os
nb=nbformat.read("executed/bursley-2016/reproduce_bursley_2016.ipynb",4); t=[];n=0
for c in nb.cells:
    for o in c.get("outputs",[]):
        if o.output_type=="stream": t.append(("STDERR " if o.name=="stderr" else "")+o.text)
        elif "data" in o and "image/png" in o.data:
            open(f"{sys.argv[1]}/fig{n}.png","wb").write(base64.b64decode(o.data["image/png"])); n+=1
        elif o.output_type=="error": t.append("ERROR "+o.evalue)
open(sys.argv[1]+"/exec.txt","w").write("\n".join(t)); print(n,"figs")
E
python $TMPDIR/w/nb/out.py $TMPDIR/w; cd $TMPDIR/w; diff <(grep -v '^$\|^####' dev.log) <(grep -v '^$' exec.txt) | head -60; cd $OLDPWD; python tools/entry.py check entries/bursley-2016; grep -n "—\| rather\|\brather\b" -r entries/bursley-2016 attempts/bursley-2016-01.yaml | grep -v lock | head; python - <<'E'
from PIL import Image; import os
d=os.environ['TMPDIR']+'/w/'
ims=[Image.open(d+f"fig{i}.png").convert("RGB") for i in range(6) if os.path.exists(d+f"fig{i}.png")]
W=max(i.width for i in ims); H=sum(i.height for i in ims); o=Image.new("RGB",(W,H),"white"); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
o.save(d+"figs.png")
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs.png"
}
```

```
Exit code 1
5 figs
65a66
> 34 recordings processed in 14.4 min
293c294
< 35 sets of patterns classified in 39 s; every classifier converged
---
> 35 sets of patterns classified in 37 s; every classifier converged
438a440
>   sensitivity: centered over all 48 volumes, then the first 4 dropped: 54.75%, p = 0.003
0 error(s)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'PIL'
```

```
File does not exist. Note: your current working directory is
```

**Agent**

The clean run's outputs are identical to the development run apart from timings and the new sensitivity line. Checking the figures.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -c "
from PIL import Image
ims=[Image.open(f'fig{i}.png').convert('RGB') for i in range(5)]
W=max(i.width for i in ims); o=Image.new('RGB',(W,sum(i.height for i in ims)),'white'); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
o.save('figs.png'); print(o.size)"; cat $OLDPWD/executed/bursley-2016/result.json
```

```
(931, 1468)
{
 "entry": "bursley-2016",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_bursley_2016.ipynb",
   "ok": true,
   "seconds": 924,
   "error": null
  }
 ]
}
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs.png"
}
```

Result: no output.

**Agent**

Figures are fine. Handing over and checking what changed in the repository.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/bursley-2016; python tools/entry.py all entries/bursley-2016 2>&1 | tail -4; ls executed/bursley-2016/handover; git status --short | head; git diff --stat; date -u
```

```
wrote executed/bursley-2016/handover
0 error(s)
pass  reproduce_bursley_2016.ipynb  (924 s, reused)
reused the executed copies of 2026-12-30 21:47 UTC: nothing the run reads has changed since (hash f9293587ae0b). Nothing was executed and no environment was built; --fresh runs it again.
bursley-2016.yaml
offline.py
reproduce_bursley_2016.ipynb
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
Wed Dec 30 21:48:56 UTC 2026
```

**Agent**

The attempt on bursley-2016 is finished: 12 of 13 claims were tested and one is blocked. The entry passes its checks, ran cleanly in 15.4 minutes, and is handed over. Nothing was committed, and I did not verify my own work.

## 1. Outcomes

"Assumed" means the outcome rests on a choice the paper leaves open.

| Claim | Outcome | Key numbers (paper) |
|---|---|---|
| fig2-distractor-improves-recall | reproduced | 8.73 vs 7.94, t = 2.142 (same) |
| vocabulary-accuracy-no-difference | reproduced | t = 0.729, p = 0.471 (same) |
| vocabulary-rt-no-difference | blocked, `data_missing` | no reaction times in the dataset |
| fig3-encoding-clusters | partially reproduced, assumed | 2 of 4 clusters (left DLPFC, PrC) |
| table1-encoding-peaks | not reproduced | 1 of 8 values within tolerance |
| fig4-dlpfc-discriminates-vocabulary-tasks | not reproduced | p = 0.325 (0.023) |
| fig4-prc-discriminates-vocabulary-tasks | not reproduced | p = 0.081 (0.006) |
| fig4-mfg-marginal-discrimination | not reproduced | p = 0.368 (0.063) |
| fig4-precentral-no-discrimination | reproduced | p = 0.954 |
| hippocampus-no-discrimination | reproduced, assumed | p = 0.690 left, 0.827 right |
| fig4-dlpfc-encoding-classified-as-distractor | not reproduced, assumed | 52.8%, p = 0.054 (52.0%, 0.030) |
| fig4-prc-encoding-not-above-chance | reproduced, assumed | 48.9%, p = 0.899 |
| no-temporal-proximity-effect | not reproduced | r = +0.83 (-0.31) |

Two outcomes are fragile:
- **fig3-encoding-clusters:** the PrC match is a side peak of a 4,933-voxel visual cluster. Counting only each cluster's highest peak, the claim would not be reproduced.
- **fig4-dlpfc-encoding-classified-as-distractor:** the result changes with how the encoding volumes are centred. My first code centred them before dropping the first 4 volumes and gave p = 0.003. I corrected the order to match the Methods, and the notebook shows both.

## 2. The dataset, assumptions and questions

**Findings about the data**
- **Critical:** sub-07 and sub-11 have identical T1 and BOLD files, in both snapshots. The scan follows sub-07's task order, so sub-11's images are missing and the image analyses use 34 recordings.
- **Major:** there are no reaction times or single-trial responses.
- **Major:** the BOLD runs appear to have been realigned before deposit, and nothing says so.
- **Minor:**
  - The second functional run is absent.
  - sub-42 scores 0 on all four vocabulary tasks.
  - The file names in `scans.tsv` do not exist.
  - Vocabulary blocks are not labelled by condition.

**Assumptions**
- The instruction, bonus and trivia screens are modelled in the first-level analysis.
- Any local maximum counts as a cluster's peak.
- The hippocampus masks come from the Harvard-Oxford atlas.
- The encoding classifier is trained on all four vocabulary blocks, drops the first 4 encoding volumes, and centres encoding volumes on their own means.

**Questions for the paper's authors**
- How were the patterns centred, and which blocks trained the classifier?
- Were slow signal changes removed?
- Which SVM software and cost were used?
- How were the hippocampal regions defined?
- Which 35 points does r(33) rest on?
- Was Table 1 encoding against fixation, given that it lists no visual cortex?

I asked no questions of a reader.

## 3. Protocol points

1. **Software that cannot be installed (SPM8 needs MATLAB).** The protocol does not say when to substitute and when to block as `not_runnable`. I re-implemented most steps from the SPM8 source, used ANTs for normalization, and recorded the deviation.
2. **Seeds inside third-party tools.** ANTs samples at random. Five full seed runs would have come close to the notebook limit, so I made it sample every voxel, which removes the randomness.
3. **"A peak within 15 mm" in the claims file** does not say whether side peaks count. I took it literally and showed both counts.
4. **A reading that cannot work.** Centring each block separately leaves a linear classifier no information. I showed this and counted it as no discrimination.
5. **Absence claims with several readings.** The protocol says to judge on the paper's test alone, but that test is itself open here. I used the adopted reading and marked it assumed.
6. **Templates and atlases** do not clearly fit `with_inputs` or `with_labels`. I listed them under `inputs` and left the claims file unchanged.
7. **`measured` cannot hold a missing value** for a cluster that was not found. I left it out for table1-encoding-peaks and gave the numbers in the notes.
8. **Duplicate recordings with different behavioural scores** are not covered. I kept all 35 subjects for behaviour and 34 for images.

## 4. Runtime and failures

- The notebook streams 3.9 GB.
- One development command hung for an hour on a classifier that could not converge (point 4) and hit its time limit.
- A mistaken `--float` setting briefly gave bad registrations; I caught and fixed it before the final runs.
- The variant with each subject's own segmented hippocampus was not run.
- `git status` lists sandbox placeholder files such as `.bashrc` and `.mcp.json`. The workflow should stage only `entries/bursley-2016/` and `attempts/bursley-2016-01.yaml`.

## End of run

57 turns, 131 minutes, $6.29 at API prices, result: success.
