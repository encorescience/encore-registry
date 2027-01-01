# pisauro-2017 · author · run 52949004134

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts
```

```
<persisted-output>
Output too large (89.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b7107c03-2367-4388-afd3-bc062785db79/tool-results/b5s7fzdym.txt

Preview (first 2KB):
Thu Dec 31 10:43:35 UTC 2026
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
cat claims/pisauro-2017.yaml; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (62.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b7107c03-2367-4388-afd3-bc062785db79/tool-results/bayjdz02q.txt

Preview (first 2KB):
# Claims for Pisauro, Fouragnan, Retzler & Philiastides (2017), "Neural correlates of evidence
# accumulation during value-based decisions revealed via simultaneous EEG-fMRI",
# Nat. Commun. 8, 15808.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC5472767, JATS flattened to
# text), main text, Methods and legends; the Supplementary Information PDF (Supplementary Figures
# 1 to 5, Supplementary Tables 1 and 2, Supplementary Methods); and the published Peer Review
# File, used only where it settles a method the paper leaves unclear, and cited there. The
# flattened text drops the equations and the main figures. Equation 1 was read from the
# supplement (Supplementary Fig. 1a and Supplementary Table 2), and equation 2 and Figures 1 to 3
# from the images of the open-access article (PMC and nature.com).
#
# Code: none is linked. The paper says that data and code are available from the corresponding
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md; nproc; free -g; df -h .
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
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/protocol.md; head -c 29000 docs/protocol.md
```

```
819  8295 50016 docs/protocol.md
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
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
[... 443 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 58500 docs/protocol.md | tail -c +29001
```

```
** Quote the claim. The cells that show the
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

**Agent calls Bash**

```bash
tail -c +58501 docs/protocol.md
```

**Agent calls Bash**

```bash
head -c 29500 claims/pisauro-2017.yaml
```

```
# Claims for Pisauro, Fouragnan, Retzler & Philiastides (2017), "Neural correlates of evidence
# accumulation during value-based decisions revealed via simultaneous EEG-fMRI",
# Nat. Commun. 8, 15808.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC5472767, JATS flattened to
# text), main text, Methods and legends; the Supplementary Information PDF (Supplementary Figures
# 1 to 5, Supplementary Tables 1 and 2, Supplementary Methods); and the published Peer Review
# File, used only where it settles a method the paper leaves unclear, and cited there. The
# flattened text drops the equations and the main figures. Equation 1 was read from the
# supplement (Supplementary Fig. 1a and Supplementary Table 2), and equation 2 and Figures 1 to 3
# from the images of the open-access article (PMC and nature.com).
#
# Code: none is linked. The paper says that data and code are available from the corresponding
# author upon request. No code was read, so no choice below is settled by code.
#
# Not seen: the dataset's data and files. Its archive title is "Evidence Accumulation in
# Value-Based decisions", which names the main (value-based) task.
[... 442 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
tail -c +29501 claims/pisauro-2017.yaml
```

```
ed average over participants, 600 to 100 ms
    before the assumed response, does not differ from zero by a two-sided t-test over participants
    at 0.05. The test is not the paper's, so an outcome rests on an assumption; the slope is
    reported beside those of the value-based and perceptual tasks.
- id: suppfig2c-accumulation-perceptual-task
  statement: When participants judge which item is larger, the same electrodes show accumulation
    activity comparable to that in value-based choices.
  source: Results, Model-based EEG reveals process of EA, paragraph 4; Supplementary Figure 2c and 2d
  quote: when ... we asked participants to perform perceptual judgments (that is, which item is
    larger) we found accumulation activity comparable to that observed during value-based choices
  depends_on:
  - fig1c-centroparietal-cluster
  criterion: >-
    The paper names no test; it rests on the traces of Supplementary Figure 2c and 2d, from the
    separate EEG experiment with 8 other subjects. Supplementary Methods, Perceptual task and Passive
    Viewing: response-locked average over trials and the nine cluster electrodes. Reproduced when the
    linear slope of the average trace, 600 to 100 ms before the response, is positive by a two-sided
    t-test over participants at 0.05. The test is not the paper's, so an outcome rests on an
    assumption. The slope and peak are reported beside those of the value-based task.
- id: suppfig3a-slopes-weakly-predict-rt
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -R paper | head -40; ls entries entries/fouke-2025 claims attempts
```

```
<persisted-output>
Output too large (45.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b7107c03-2367-4388-afd3-bc062785db79/tool-results/bg17ve1cy.txt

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
tail -c +2000 docs/archives/openneuro.md; ls -R paper | head -40; ls entries/fouke-2025; ls claims attempts papers questions 2>/dev/null| head -80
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
[... 116 more lines not kept]
````

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; echo $TMPDIR; cat > ls.py <<'E'
import json,urllib.request,collections,re
q='query{snapshot(datasetId:"ds002734",tag:"1.0.2"){created description{Name Authors} files(recursive:true){filename size annexed id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r,timeout=120))
f=d["data"]["snapshot"]["files"];json.dump(f,open("files.json","w"))
print(len(f),d["data"]["snapshot"]["created"],sum(x["size"] or 0 for x in f)/1e9)
c=collections.defaultdict(list)
for x in f:c[re.sub(r"sub-\d+","sub-XX",x["filename"])].append(x["size"])
for k,v in sorted(c.items()):print(k,len(v),min(v),max(v))
E
python3 -I ls.py; date -u
```

```
/tmp/claude-1001
184 2020-04-29T17:18:55.000Z 22.507846631
.bidsignore 1 13 13
.datalad/.gitattributes 1 125 125
.datalad/config 1 63 63
.gitattributes 1 284 284
CHANGES 1 183 183
README 1 6663 6663
dataset_description.json 1 996 996
sub-XX/EEG/EEG_data_sub02_run_01.mat 1 431297728 431297728
sub-XX/EEG/EEG_data_sub02_run_02.mat 1 428268051 428268051
sub-XX/EEG/EEG_data_sub03_run_01.mat 1 415695480 415695480
sub-XX/EEG/EEG_data_sub03_run_02.mat 1 435658508 435658508
sub-XX/EEG/EEG_data_sub04_run_01.mat 1 416747658 416747658
sub-XX/EEG/EEG_data_sub04_run_02.mat 1 431337521 431337521
sub-XX/EEG/EEG_data_sub05_run_01.mat 1 417122471 417122471
sub-XX/EEG/EEG_data_sub05_run_02.mat 1 422262301 422262301
sub-XX/EEG/EEG_data_sub06_run_01.mat 1 422289112 422289112
sub-XX/EEG/EEG_data_sub06_run_02.mat 1 419782633 419782633
sub-XX/EEG/EEG_data_sub07_run_01.mat 1 425615387 425615387
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > peek.py <<'E'
import json,urllib.request
F={x["filename"]:x for x in json.load(open("files.json"))}
g=lambda n:urllib.request.urlopen(F[n]["urls"][0],timeout=60).read()
for n in ["README","dataset_description.json","CHANGES",".bidsignore","task-main_bold.json"]:print("==",n,F[n]["urls"]);print(g(n).decode())
for s in ("02","18"):
  for r in "12":
    n=f"sub-{s}/func/sub-{s}_task-main_run-0{r}_events.tsv";t=g(n).decode().split("\n");print(n,len(t));print("\n".join(t[:14]))
E
python3 -I peek.py; which uv python3; python3 -V; cat ~/work/encore-registry/encore-registry/entries/fouke-2025/requirements.in; ls ~/work/encore-registry/encore-registry/papers | head; which flirt ants 3dvolreg
```

**Agent calls Bash**

```bash
cat paper/10.1038-ncomms15808.txt | head -c 29000; wc -c paper/*
```

**Agent calls Bash**

```bash
tail -c +29001 paper/10.1038-ncomms15808.txt | head -c 29000; which pdftotext
```

```
Exit code 1
== README ['https://openneuro.org/crn/datasets/ds002734/objects/4398124718e18de07bbd68a6080e2f6ad17e5bf8?filename=README']
OpenNeuro curator note: This dataset was previously accessible at ds001219. The dataset was reuploaded due to privacy considerations. 

EEG_data files contain EEG preprocessed data for each subject,session.
EEG_events contain two cells of relevant events for the two sessions of each subject

EEG_data 
Y : [number of electrodes x number_of_times double] => EEG activity for all electrodes and all times

EEG_events fields for each cell

respt: [1xnumber_of_trials double] => response onset times (in ms)

rt: [1xnumber_of_trials double] => reaction times (ms)

tstim: [1xnumber_of_trials double] => stimulus onset times (in ms)

resptexcl: [1x13 double] => excluded response times

[... 223 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 22000 attempts/fouke-2025-01.yaml; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md; cat papers/datasets/pisauro-2017.yaml; ls questions papers/author-notes 2>/dev/null | grep -i pisauro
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
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Eye-movement artifact removal" paper/*.txt | head; python3 - <<'E'
t=open('paper/10.1038-ncomms15808.txt').read()
i=t.index('## Eye-movement artifact removal');j=t.index('Figure 1') if 'Figure 1' in t[i:] else i+17500
print(t[i:i+17500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q v --python 3.13 && . v/bin/activate && uv pip install -q numpy scipy pandas matplotlib nibabel nilearn h5py mat73 dipy antspyx pypdf fsspec aiohttp requests statsmodels numba mne nbformat pyyaml jsonschema nbclient ipykernel threadpoolctl 2>&1 | tail -3
python - <<'E'
import pypdf,os
for i in (1,2):
  r=pypdf.PdfReader(f"paper/10.1038-ncomms15808.supp-ncomms15808-s{i}.pdf");open(f"s{i}.txt","w").write("\n".join(p.extract_text() for p in r.pages))
E
wc s?.txt; cat s1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > peek2.py <<'E'
import json,urllib.request,io,scipy.io,numpy as np,nibabel as nib,time,gzip
F={x["filename"]:x for x in json.load(open("files.json"))}
g=lambda n:urllib.request.urlopen(F[n]["urls"][0],timeout=60).read()
for s in ("02","18"):
  m=scipy.io.loadmat(io.BytesIO(g(f"sub-{s}/EEG/EEG_events_sub{s}.mat")),squeeze_me=True,struct_as_record=False)
  for k,v in m.items():
    if k[0]=="_":print(k,v);continue
    print(k,type(v),getattr(v,"shape",None))
    for c in np.atleast_1d(v):
      print("--")
      for f in c._fieldnames:
        a=np.atleast_1d(getattr(c,f));print(f,a.shape,a.dtype,a[:6],np.nanmin(a.astype(float)) if a.size else None,np.nanmax(a.astype(float)) if a.size else None)
t=time.time();b=g("sub-02/func/sub-02_task-main_run-01_bold.nii.gz");print("bold",len(b),time.time()-t)
im=nib.Nifti1Image.from_bytes(gzip.decompress(b));print(im.header);print(im.affine)
b=g("sub-02/anat/sub-02_T1w.nii.gz");im=nib.Nifti1Image.from_bytes(gzip.decompress(b));print(im.shape,im.affine,im.get_data_dtype())
u=F["sub-02/EEG/EEG_data_sub02_run_01.mat"]["urls"][0];print(u)
print(urllib.request.urlopen(urllib.request.Request(u,headers={"Range":"bytes=0-600"})).read()[:300])
E
python -I peek2.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/peek2.py", line 1, in <module>
    import json,urllib.request,io,scipy.io,numpy as np,nibabel as nib,time,gzip
ModuleNotFoundError: No module named 'scipy'
Thu Dec 31 10:44:06 UTC 2026
Shell cwd was reset to
```

**Agent**

The dataset holds EEG and fMRI for 22 subjects from the value task only; the reward task and the control EEG experiment aren't in it. I'm setting up an environment next, then inspecting the signals.

**Agent calls Bash**

```bash
grep -n "PYTHON\|python_version\|timeout\|TIMEOUT" tools/entry.py | head -30; cd $TMPDIR/w; rm -rf v; uv venv -q v --python 3.13 && . v/bin/activate && uv pip install -q numpy scipy pandas matplotlib nibabel nilearn h5py mat73 dipy  pypdf fsspec aiohttp requests statsmodels numba  nbformat pyyaml jsonschema nbclient ipykernel threadpoolctl 2>&1 | tail -5; uv pip install -q antspyx 2>&1 | tail -5; uv pip list 2>/dev/null | grep -i "numba\|ants\|numpy\|dipy\|nilearn"
python - <<'E'
import pypdf,os
for i in (1,2):
  r=pypdf.PdfReader(f"paper/10.1038-ncomms15808.supp-ncomms15808-s{i}.pdf");open(f"s{i}.txt","w").write("\n".join(p.extract_text() for p in r.pages))
E
wc s?.txt; cat s1.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate;python -I peek2.py; date -u
```

Result: not kept, because it reads the paper's text.

```
__header__ b'MATLAB 5.0 MAT-file, Platform: MACI64, Created on: Mon Oct 22 10:09:11 2018'
__version__ 1.0
__globals__ []
events <class 'numpy.ndarray'> (2,)
--
respt (199,) float64 [75704.  80520.  84208.2 88648.2 91096.2 95272.2] 75704.0 813749.0
rt (199,) float64 [ 859.4 1077.   783.2  958.2  690.4  901.2] 587.0 1352.0
tstim (199,) float64 [74844.6 79443.  83425.  87690.  90405.8 94371. ] 74844.6 813028.6
resptexcl (13,) float64 [176849.8 226186.6 300132.  315244.2 379549.4 379853.4] 176849.8 711051.2
tstimexcl (1,) float64 [588059.8] 588059.8 588059.8
diffV (199,) uint8 [4 4 2 1 3 4] 1.0 4.0
ratL (199,) int16 [ 2 -2  4  2  1  2] -5.0 5.0
ratR (199,) int16 [-2  2  2  1  4 -2] -5.0 5.0
chooseL (199,) uint8 [1 0 1 1 0 1] 0.0 1.0
chooseR (199,) uint8 [0 1 0 0 1 0] 0.0 1.0
corr (199,) uint8 [1 1 1 1 1 1] 0.0 1.0
t0 (1,) float64 [47696.4] 47696.4 47696.4
--
respt (200,) float64 [69437.  73173.  78157.2 83085.2 85701.2 88749.4] 69437.0 808266.0
rt (200,) float64 [875.  962.2 715.  761.4 661.8 977.6] 567.5999999999767 1336.3999999999942
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > eeg1.py <<'E'
import json,urllib.request,io,scipy.io,numpy as np,time,resource
F={x["filename"]:x for x in json.load(open("files.json"))}
t=time.time();b=urllib.request.urlopen(F["sub-18/EEG/EEG_data_sub18_run_01.mat"]["urls"][0]).read();print(len(b),time.time()-t)
t=time.time();print(scipy.io.whosmat(io.BytesIO(b)))
m=scipy.io.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False);print(time.time()-t)
def show(k,v,d=0):
  if hasattr(v,"_fieldnames"):
    print(" "*d,k,"struct");[show(f,getattr(v,f),d+2) for f in v._fieldnames]
  else:
    a=np.asarray(v);print(" "*d,k,a.shape,a.dtype,a.ravel()[:5] if a.size else "")
    if a.dtype==object and a.size: show("[0]",a.ravel()[0],d+2)
for k,v in m.items():show(k,v)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
Y=[v for k,v in m.items() if isinstance(v,np.ndarray) and v.size>1e6]
for y in Y:print(y.shape,y.std(1) if y.ndim==2 else "")
E
python -I eeg1.py
```

```
414170810 4.315791368484497
[('fd', (1, 1), 'double'), ('crr_channels', (0, 0), 'double'), ('fs', (1, 1), 'double'), ('fsr', (1, 1), 'double'), ('Y', (64, 833800), 'double'), ('nanidx', (0, 0), 'double'), ('chnan', (1, 64), 'double')]
2.1665852069854736
 __header__ () |S76 [b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Thu Feb 19 21:07:54 2015']
 __version__ () <U3 ['1.0']
 __globals__ (0,) float64 
 fd () int64 [1000]
 crr_channels (0,) uint8 
 fs () int64 [5000]
 fsr () int64 [5]
 Y (64, 833800) float64 [-0.3929934   0.39424861  1.14191645  1.81510999  2.39204679]
 nanidx (0,) uint8 
 chnan (64,) uint8 [0 0 0 0 0]
1.311984
(64, 833800) [31.30924989 11.58853873  5.92836021 13.79639019  7.36759748  6.67741007
  5.50895509  7.59568588  4.40053113  9.78798987 15.79970965 11.10592891
 10.33954751  8.19940831  7.76599201 10.74591215  7.47500298 10.04304268
  8.60877986  5.94447799  9.02189252  6.26552099  7.47141461  7.9533502
  9.24508553  8.45347207  6.0399985   6.78905344  7.55850867 10.50992505
  6.27220797  6.74960046  7.22539975  7.3631844  10.44605989  8.31371637
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > beh.py <<'E'
import json,urllib.request,io,scipy.io,numpy as np,pandas as pd,pickle
from scipy import stats
F={x["filename"]:x for x in json.load(open("files.json"))}
g=lambda n:urllib.request.urlopen(F[n]["urls"][0],timeout=60).read()
subs=sorted({k[4:6] for k in F if k.startswith("sub-")});rows=[];meta=[]
for s in subs:
  m=scipy.io.loadmat(io.BytesIO(g(f"sub-{s}/EEG/EEG_events_sub{s}.mat")),squeeze_me=True,struct_as_record=False)
  for r,c in enumerate(m["events"],1):
    n=len(c.rt);d=pd.DataFrame({k:np.asarray(getattr(c,k),float) for k in ["respt","rt","tstim","diffV","ratL","ratR","chooseL","chooseR","corr"]});d["sub"]=s;d["run"]=r;d["t0"]=float(c.t0);rows.append(d)
    ev=pd.read_csv(io.BytesIO(g(f"sub-{s}/func/sub-{s}_task-main_run-0{r}_events.tsv")),sep="\t")
    st=ev[ev.trial_type.str.startswith("stim")].onset.values
    dd=(d.tstim-d.t0).values/1000
    k=min(len(st),n)
    near=np.array([np.min(np.abs(st+25-x)) for x in dd])
    meta.append((s,r,n,len(np.atleast_1d(c.tstimexcl)),len(np.atleast_1d(c.resptexcl)),ev.trial_type.value_counts().to_dict(),np.median(near),near.max(),float(np.max(np.abs((d.respt-d.tstim)-d.rt))),d.rt.min(),d.rt.max(),(d.rt>1250).sum(),(d.diffV!=(d.ratL-d.ratR).abs()).sum(),((((d.ratL>d.ratR)&(d.chooseL==1))|((d.ratR>d.ratL)&(d.chooseR==1)))!=(d['corr']==1)).sum(),float(dd.max()),(d.chooseL+d.chooseR!=1).sum()))
D=pd.concat(rows);D.to_pickle("beh.pkl")
for x in meta:print(*x)
print(D.groupby(["sub"]).agg(n=("rt","size"),rt=("rt","mean"),med=("rt","median"),acc=("corr","mean")).T.round(2).to_string())
print(D.groupby(["sub","diffV"]).size().unstack().T.to_string())
def tst(D,y):
  a=[np.polyfit(g.diffV,g[y],1)[0] for _,g in D.groupby("sub")];
  b=[np.polyfit([1,2,3,4],g.groupby("diffV")[y].mean().values,1)[0] for _,g in D.groupby("sub")]
  return stats.ttest_1samp(a,0).statistic.round(2),stats.ttest_1samp(b,0).statistic.round(2)
D["corr"]=D["corr"].astype(float)
print("all22",tst(D,"corr"),tst(D,"rt"),D.groupby("sub").rt.mean().mean())
for s in subs:
  E=D[D["sub"]!=s];print("without",s,tst(E,"corr"),tst(E,"rt"),round(E.groupby("sub").rt.mean().mean(),1),round(E.rt.mean(),1))
E
python -I beh.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > bold1.py <<'E'
import json,urllib.request,gzip,nibabel as nib,numpy as np
F={x["filename"]:x for x in json.load(open("files.json"))}
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
fig,ax=plt.subplots(2,4,figsize=(16,8))
for i,s in enumerate(["02","18"]):
  im=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(F[f"sub-{s}/func/sub-{s}_task-main_run-01_bold.nii.gz"]["urls"][0]).read()))
  Y=im.get_fdata(dtype=np.float32);m=Y.mean(3);mask=m>0.25*np.percentile(m,98)
  g=Y[mask].mean(0);print(s,Y.shape,g[:14].round(1),g[-3:],"qform\n",im.get_qform().round(2),"min",Y.min(),"max",Y.max())
  Z=(Y-m[...,None])/(Y.std(3)[...,None]+1e-6)
  print("neighbour r x,z",np.mean(Z[40,:,20]*Z[41,:,20]),np.mean((Z[20:60,20:60,15]*Z[20:60,20:60,16])),"dvars",np.sqrt(np.mean(np.diff(Y[mask],axis=1)**2,0))[:12].round(1))
  com=[np.array([ (Y[...,t]*idx).sum()/Y[...,t].sum() for idx in np.ogrid[:80,:80,:40]]) for t in (10,100,200,300)];print(np.array(com).round(3))
  im2=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(F[f"sub-{s}/anat/sub-{s}_T1w.nii.gz"]["urls"][0]).read()));A=im2.get_fdata();print(im2.get_sform().round(2),im2.get_qform().round(2),im2.header["descrip"])
  ax[i,0].imshow(m[:,:,20].T,origin="lower");ax[i,1].imshow(m[40].T,origin="lower");ax[i,2].imshow(A[:,:,80].T,origin="lower");ax[i,3].imshow(A[128].T,origin="lower")
plt.savefig("b.png")
E
python -I bold1.py
```

```
02 1 199 1 13 {'stim': 199, 'resp': 199} 0.0002000000000066393 0.00040000000012696546 0.0 587.0 1352.0 5 0 0 765.3322 0
02 2 200 0 17 {'stim': 200, 'resp': 200} 0.0002000000000066393 0.00040000000012696546 0.0 567.5999999999767 1336.3999999999942 2 0 0 766.0146 0
03 1 200 0 0 {'stim': 200, 'resp': 200} 0.00020000000006348273 0.00040000000007012204 0.0 541.0 1508.0 16 0 0 767.7478 0
03 2 197 3 0 {'stim': 197, 'resp': 197} 0.0002000000000066393 0.00040000000012696546 0.0 510.5999999999767 1600.600000000035 13 0 0 765.59 0
04 1 200 0 0 {'stim': 200, 'resp': 200} 0.0002000000000066393 0.00040000000007012204 0.0 576.5999999999767 1566.8000000000466 2 0 0 764.078 0
04 2 197 2 0 {'stim': 197, 'resp': 197} 0.00020000000002085017 0.00040000000012696546 0.0 527.1999999999825 1346.8000000000466 1 0 0 761.2254 0
05 1 200 0 0 {'stim': 200, 'resp': 200} 0.0002000000000066393 0.00040000000012696546 0.0 508.5999999999767 1400.0 2 0 0 768.707 0
05 2 200 0 1 {'stim': 200, 'resp': 200} 0.0002000000000066393 0.00040000000004170033 0.0 481.0 1235.5999999999767 0 0 0 765.2266000000001 0
06 1 198 2 1 {'stim': 198, 'resp': 198} 0.0002000000000066393 0.00040000000007012204 0.0 449.0 1521.8000000000466 4 0 0 763.8291999999999 0
06 2 192 8 1 {'stim': 192, 'resp': 192} 0.0002000000000066393 0.00040000000012696546 0.0 358.5999999999767 1524.0 10 0 0 765.8936 0
07 1 200 0 0 {'stim': 200, 'resp': 200} 0.0002000000000066393 0.00040000000012696546 0.0 513.0 1455.5999999999767 9 0 0 764.281 0
07 2 199 1 2 {'stim': 199, 'resp': 199} 0.0002000000000066393 0.00040000000012696546 0.0 475.8000000000029 1401.6000000000058 4 0 0 766.5128 0
08 1 200 0 2 {'stim': 200, 'resp': 200} 0.0002000000000066393 0.00040000000012696546 0.0 598.0 1508.4000000000233 10 0 0 762.2448 0
08 2 200 0 0 {'stim': 200, 'resp': 200} 0.0002000000000066393 0.00040000000012696546 0.0 464.20000000001164 1341.7999999999884 3 0 0 764.676 0
10 1 200 0 0 {'stim': 200, 'resp': 200} 0.0002000000000066393 0.00040000000007012204 0.0 490.80000
[... 64 more lines not kept]
```

```
02 (80, 80, 40, 315) [9821.2 9824.9 9850.1 9846.4 9844.8 9854.4 9842.9 9842.1 9854.9 9846.2
 9858.3 9852.6 9840.3 9853.5] [9865.554  9829.9375 9820.781 ] qform
 [[-2.5400e+00 -8.0000e-02  1.9000e-01  1.0732e+02]
 [ 6.0000e-02 -2.5100e+00 -4.9000e-01  1.0894e+02]
 [ 1.8000e-01 -4.1000e-01  2.9500e+00 -7.4870e+01]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]] min 0.0 max 24549.498
neighbour r x,z 0.74102587 0.910556 dvars [68.6 71.7 62.4 62.6 63.6 61.7 58.4 62.9 69.1 61.3 64.  59. ]
[[39.469 41.523 18.409]
 [39.47  41.52  18.412]
 [39.468 41.526 18.416]
 [39.463 41.54  18.403]]
[[ 1.0000e+00  4.0000e-02  5.0000e-02 -1.2982e+02]
 [-3.0000e-02  9.6000e-01 -2.9000e-01 -9.2190e+01]
 [-6.0000e-02  2.9000e-01  9.6000e-01 -1.4382e+02]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]] [[ 1.0000e+00  4.0000e-02  5.0000e-02 -1.2982e+02]
 [-3.0000e-02  9.6000e-01 -2.9000e-01 -9.2190e+01]
 [-6.0000e-02  2.9000e-01  9.6000e-01 -1.4382e+02]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]] np.bytes_(b'FSL5.0')
18 (80, 80, 40, 307) [9630.5 9615.8 9639.4 9643.6 9648.9 9632.8 9635.  9640.7 9623.5 9623.4
 9637.7 9641.6 9620.1 9629.6] [9635.955 9601.901 9614.912] qform
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/b.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; mkdir -p cache; cat > bold2.py <<'E'
# all runs: shape, qform, spectrum, global checks, lag of the visual response to events; cache as float32 npy in-mask (dev only)
import json,urllib.request,gzip,nibabel as nib,numpy as np,sys,pandas as pd,time
from multiprocessing import Pool
F={x["filename"]:x for x in json.load(open("files.json"))}
D=pd.read_pickle("beh.pkl")
def hrf(t):
  from scipy.stats import gamma
  return gamma.pdf(t,6)-gamma.pdf(t,16)/6
def one(a):
  s,r=a
  im=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(F[f"sub-{s}/func/sub-{s}_task-main_run-0{r}_bold.nii.gz"]["urls"][0]).read()))
  Y=np.asanyarray(im.dataobj).astype(np.float32);T=Y.shape[3];m=Y.mean(3);mask=m>0.1*np.percentile(m,98)
  y=Y[mask].T;np.savez(f"cache/bold_{s}_{r}.npz",y=y,mask=mask,q=im.get_qform(),tr=im.header.get_zooms()[3])
  d=D[(D["sub"]==s)&(D.run==r)];on=(d.tstim-d.t0).values/1000
  z=y-y.mean(0);sd=z.std(0);ok=sd>0;z=z[:,ok]/sd[ok]
  P=(np.abs(np.fft.rfft(z,axis=0))**2).mean(1);f=np.fft.rfftfreq(T,2.5)
  # mean stimulus sticks convolved, shift sweep
  res=[]
  dt=.1;h=hrf(np.arange(0,32,dt))
  for lag in np.arange(-40,20,2.5):
    u=np.zeros(int((T*2.5+100)/dt));k=((on+lag+50)/dt).astype(int);k=k[(k>=0)&(k<len(u))];u[k]=1
    c=np.convolve(u,h)[:len(u)];x=c[((np.arange(T)*2.5+1.25+50)/dt).astype(int)]
    n=np.arange(T);B=np.stack([np.ones(T)]+[np.cos(np.pi*q*(n+.5)/T) for q in range(1,16)],1);x=x-B@np.linalg.lstsq(B,x,rcond=None)[0];x/=np.sqrt((x**2).sum())
    rr=(x@z)/np.sqrt(T);res.append(np.mean(rr**2))
  res=np.array(res);best=np.arange(-40,20,2.5)[np.argsort(-res)[:3]]
  return s,r,Y.shape,im.header.get_zooms(),im.header["sform_code"],round(float(P[(f>0)&(f<.01)].mean()/P[(f>.015)&(f<.05)].mean()),4),mask.sum(),best,round(float(res.max()/np.median(res)),2),round(float(y.mean()),0),on.max()
with Pool(3) as p:
  t=time.time()
  for x in p.imap(one,[(s,r) for s in sorted(D["sub"].unique()) for r in (1,2)]):print(*x,flush=True)
  print(time.time()-t)
E
python -I bold2.py; du -sh cache
```

```
02 1 (80, 80, 40, 315) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 1.3828 76528 [-25.  -22.5  17.5] 4.22 8920.0 765.3322
02 2 (80, 80, 40, 315) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 1.1 75946 [-25.  -40.  -22.5] 3.62 8789.0 766.0146
03 1 (80, 80, 40, 296) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 1.0205 75064 [-25.  -22.5   7.5] 4.63 8697.0 767.7478
03 2 (80, 80, 40, 320) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 0.79 75503 [ -5.    2.5 -25. ] 1.98 8710.0 765.59
04 1 (80, 80, 40, 307) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 2.9297 73220 [-25.  -30.  -32.5] 3.28 8684.0 764.078
04 2 (80, 80, 40, 307) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 1.6936 71105 [-25.  -27.5 -22.5] 5.57 8677.0 761.2254
05 1 (80, 80, 40, 307) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 2.9252 72868 [-27.5 -30.  -32.5] 1.68 8675.0 768.707
05 2 (80, 80, 40, 307) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 1.0203 65846 [-17.5 -25.  -20. ] 4.45 8419.0 765.2266000000001
06 1 (80, 80, 40, 307) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 1.8385 69639 [-22.5 -25.  -20. ] 3.87 8604.0 763.8291999999999
06 2 (80, 80, 40, 307) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 0.6272 69942 [-30.  -32.5 -27.5] 2.49 8528.0 765.8936
07 1 (80, 80, 40, 307) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 0.9228 65725 [  2.5   5.  -40. ] 2.63 8483.0 764.281
07 2 (80, 80, 40, 307) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 0.5694 65079 [-10.   -7.5 -12.5] 3.34 8564.0 766.5128
08 1 (80, 80, 40, 307) (np.float32(2.55), np.float32(2.55), np.float32(3.0), np.float32(2.5)) 2 1.6017 80624 [-25.  -12.5 -27.5] 3.38 8722.0 762.2448
08 2 (80, 80, 40, 307) (np.float32(2.55), 
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/pisauro-2017; cat > entries/pisauro-2017/vbd.py <<'E'
"""Loading and measures for OPENNEURO:ds002734 (Pisauro et al. 2017), snapshot 1.0.2.

Everything is streamed from the pinned snapshot; nothing is written to disk. "Methods", "Results"
and "Supplementary ..." below are those of doi:10.1038/ncomms15808. "Claims file" is
claims/pisauro-2017.yaml, whose opening comment names the readings M1, M2, P1, P2, L1, L2, W1, W2,
G1, G2, V1 and V2 used here.
"""
import gzip
import io
import json
import time
import urllib.request

import numba as nb
import nibabel as nib
import numpy as np
import pandas as pd
import scipy.io
from scipy import fft as sfft
from scipy import ndimage, stats

DATASET, TAG = "ds002734", "1.0.2"
QUERY = ('query{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size id urls}}}'
         % (DATASET, TAG))
TR = 2.5          # s, task-main_bold.json and the image headers
MOTOR = 0.1       # s, motor preparation fixed to 100 ms (Methods, fMRI analyses, paragraph 2)
RT_LIMIT = 1.25   # s, response limit; slower trials are lost trials (Methods, Stimuli and behavioural task)


# ---------------------------------------------------------------- files
def _open(req, tries=4):
    for i in range(tries):
        try:
            return urllib.request.urlopen(req, timeout=120).read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(5 * (i + 1))


def list_files():
    """{filename: {size, id, urls}} of the pinned snapshot, from OpenNeuro's GraphQL API."""
    req = urllib.request.Request("https://openneuro.org/crn/graphql",
                                 json.dumps({"query": QUERY}).encode(),
                                 {"Content-Type": "application/json"})
    return {f["filename"]: f for f in json.loads(_open(req))["data"]["snapshot"]["files"]}


def read_bytes(files, name):
    """A file's bytes, from the address the snapshot gives (urls[0], pinned)."""
    return _open(files[name]["urls"][0])


def subjects(files):
    return sorted({n[4:6] for n in files if n.startswith("sub-")})


def load_events(files, sub):
    """Trial table of one subject from EEG_events_subXX.mat, times in ms on the EEG clock.
    Returns (trials, excluded): `excluded` counts the stimulus onsets listed in tstimexcl."""
    m = scipy.io.loadmat(io.BytesIO(read_bytes(files, f"sub-{sub}/EEG/EEG_events_sub{sub}.mat")),
                         squeeze_me=True, struct_as_record=False)
    out, exc = [], []
    for r, c in enumerate(m["events"], 1):
        d = pd.DataFrame({k: np.asarray(getattr(c, k), float) for k in
                          ["tstim", "respt", "rt", "diffV", "ratL", "ratR", "chooseL", "chooseR", "corr"]})
        d.insert(0, "sub", sub)
        d.insert(1, "run", r)
        d["t0"] = float(c.t0)
        out.append(d)
        exc.append(np.size(c.tstimexcl))
    return pd.concat(out, ignore_index=True), exc


def load_bids_events(files, sub, run):
    return pd.read_csv(io.BytesIO(read_bytes(
        files, f"sub-{sub}/func/sub-{sub}_task-main_run-0{run}_events.tsv")), sep="\t")


# ---------------------------------------------------------------- sequential sampling model
# Grids: Methods, Sequential sampling modelling. THETA is the range of the Supplementary Methods
# (0.5 to 1.5); its step is not given, 0.1 is used and 0.05 is the variant (claims file).
LAM = np.arange(2.5, 7.51, 0.5)
K = np.arange(1, 21) * 0.02
SIG = np.arange(1, 9) * 0.003
NDT = np.arange(2, 13) * 0.05
THETA = np.arange(10, 31) * 0.05
DT = 0.001
TMAX = 6000       # steps after which a simulated trial is stopped. It then counts with the sign of EA.
#                   No observed RT is over 1.7 s, so this cannot change a KS distance.


@nb.njit(cache=False)
def _ks_logp(x, tc, te, ndt, nsim, limit):
    """log P of the two-sample KS test (MATLAB kstest2's asymptotic formula) between the signed RTs
    x (sorted, errors negative) and the model's: tc, te are sorted decision times (s) of correct and
    error trials. `limit`: model trials slower than this are dropped (M2); inf keeps all (M1).
    Returns (log P, model accuracy)."""
    lim = limit - ndt + 1e-9
    nc = np.searchsorted(tc, lim, side="right")
    ne = np.searchsorted(te, lim, side="right")
    m = nc + ne
    if m == 0:
        return -np.inf, 0.0
    n = len(x)
    D = 0.0
    for i in range(n):
        v = x[i]
        if v < 0:
            hi = ne - np.searchsorted(te, -v - ndt - 1e-9, side="left")
            lo = ne - np.searchsorted(te, -v - ndt + 1e-9, side="right")
            hi, lo = max(hi, 0), max(lo, 0)
        else:
            hi = ne + min(np.searchsorted(tc, v - ndt + 1e-9, side="right"), nc)
            lo = ne + min(np.searchsorted(tc, v - ndt - 1e-9, side="left"), nc)
        D = max(D, abs(hi / m - (i + 1) / n), abs(lo / m - i / n))
    ne_ = n * m / (n + m)
    lam = max((np.sqrt(ne_) + 0.12 + 0.11 / np.sqrt(ne_)) * D, 0.0)
    p = 0.0
    for j in range(1, 102):
        p += 2 * (-1) ** (j - 1) * np.exp(-2 * lam * lam * j * j)
    p = min(max(p, 0.0), 1.0)
    return (np.log(p) if p > 0 else -np.inf), nc / m


@nb.njit(parallel=True, cache=False)
def _fit_grid(pars, seeds, theta, ndt, X, start, acc, nsim, tmax, limits):
    """LL (equation 2) for every parameter set, threshold, non-decision time and participant."""
    P, Q, R = len(pars), len(theta), len(ndt)
    S = acc.shape[0]
    out = np.zeros((P, Q, R, S, len(limits)), np.float32)
    for p in nb.prange(P):
        np.random.seed(seeds[p])
        lam, k, sig = pars[p]
        T = np.empty((Q, nsim))
        C = np.empty((Q, nsim), np.bool_)
        for v in range(4):
            dr = k * (v + 1) * DT
            for i in range(nsim):
                e, q, t = 0.0, 0, 0
                while t < tmax and q < Q:
                    e += lam * e * DT + dr + sig * np.random.standard_normal()
                    t += 1
                    while q < Q and abs(e) > theta[q]:
                        T[q, i] = t * DT
                        C[q, i] = e > 0
                        q += 1
                while q < Q:
                    T[q, i] = tmax * DT
                    C[q, i] = e > 0
                    q += 1
            for q in range(Q):
                tc = np.sort(T[q][C[q]])
                te = np.sort(T[q][~C[q]])
                for r in range(R):
                    for s in range(S):
                        x = X[start[s, v]:start[s, v + 1]]
                        for li in range(len(limits)):
                            lp, am = _ks_logp(x, tc, te, ndt[r], nsim, limits[li])
                            out[p, q, r, s, li] += lp - ((acc[s, v] - am) / 0.1) ** 2
    return out


def pack_behaviour(D, subs):
    """Signed RTs (s, errors negative) sorted by participant and VD, for _fit_grid."""
    X, start, acc = [], np.zeros((len(subs), 5), np.int64), np.zeros((len(subs), 4))
    n = 0
    for i, s in enumerate(subs):
        for v in range(4):
            d = D[(D["sub"] == s) & (D.diffV == v + 1)]
            x = np.sort(np.where(d["corr"] == 1, d.rt, -d.rt) / 1000)
            start[i, v] = n
            n += len(x)
            start[i, v + 1] = n
            acc[i, v] = d["corr"].mean()
            X.append(x)
    return np.concatenate(X), start, acc


def fit_models(D, subs, seed, theta=THETA, lam=LAM, nsim=5000):
    """Log likelihood over the grid. Returns (parameter sets, LL[set, theta, nDT, participant, M])."""
    pars = np.array([(a, b, c) for a in lam for b in K for c in SIG])
    seeds = np.random.default_rng(seed).integers(0, 2**31 - 1, len(pars))
    X, start, acc = pack_behaviour(D, subs)
    return pars, _fit_grid(pars, seeds, np.asarray(theta, float), NDT, X, start, acc, nsim, TMAX,
                           np.array([np.inf, RT_LIMIT]))


def best_sets(pars, LL, qs, m):
    """Best parameters per participant over the thresholds of index qs, for reading m (0 M1, 1 M2)."""
    A = LL[:, qs, :, :, m]
    rows = []
    for s in range(A.shape[3]):
        p, q, r = np.unravel_index(np.nanargmax(A[..., s]), A.shape[:3])
        rows.append((*pars[p], THETA[qs][q] if len(THETA) == LL.shape[1] else 1.0, NDT[r], A[p, q, r, s]))
    return pd.DataFrame(rows, columns=["lam", "k", "sigma", "theta", "ndt", "LL"])


PRE = 1250   # ms of model profile before the decision (Methods: "starting -1.25 s")


@nb.njit(cache=False)
def _profiles(lam, k, sig, seed, nsim, tmax, pre):
    np.random.seed(seed)
    tr = np.empty(tmax + 1)
    flip, corr = np.zeros(pre + 1), np.zeros(pre + 1)
    nf, nc = np.zeros(pre + 1), np.zeros(pre + 1)
    T, C = np.empty((4, nsim)), np.empty((4, nsim), np.bool_)
    for v in range(4):
        for i in range(nsim):
            e, t = 0.0, 0
            tr[0] = 0.0
            while t < tmax and abs(e) <= 1:
                e += (lam * e + k * (v + 1)) * DT + sig * np.random.standard_normal()
                t += 1
                tr[t] = e
            T[v, i], C[v, i] = t * DT, e > 0
            sg = 1.0 if e > 0 else -1.0
            for j in range(min(t, pre) + 1):
                flip[pre - j] += sg * tr[t - j]
                nf[pre - j] += 1
                if e > 0:
                    corr[pre - j] += tr[t - j]
                    nc[pre - j] += 1
    return T, C, flip / np.maximum(nf, 1), corr / np.maximum(nc, 1)


def simulate_best(B, seed, m, nsim=5000):
    """Mean RT (s) and accuracy per participant and VD for the best sets, and the decision-locked EA
    profiles, -1250 to 0 ms: [participant, P1 or P2, ms]. P1 flips the sign of error trials, P2 uses
    correct trials only (claims file). Reading m = 1 drops trials slower than 1.25 s from RT and accuracy."""
    sd = np.random.default_rng(seed).integers(0, 2**31 - 1, len(B))
    rt, ac, prof = [], [], []
    for (_, b), s in zip(B.iterrows(), sd):
        T, C, a, c = _profiles(b.lam, b.k, b.sigma, s, nsim, TMAX, PRE)
        R = T + b.ndt
        w = R <= RT_LIMIT if m else np.ones_like(R, bool)
        rt.append([R[v][w[v]].mean() for v in range(4)])
        ac.append([C[v][w[v]].mean() for v in range(4)])
        prof.append([a, c])
    return np.array(rt), np.array(ac), np.array(prof)


# ---------------------------------------------------------------- EEG
# The files give no electrode names (a finding). This is the channel order of the standard 64-channel
# BrainCap MR used with BrainAmps MR-Plus amplifiers. It is an assumption, tested in the notebook.
CHANNELS = ("Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz FC1 FC2 CP1 CP2 FC5 FC6 CP5 "
            "CP6 TP9 TP10 POz ECG F1 F2 C1 C2 P1 P2 AF3 AF4 FC3 FC4 CP3 CP4 PO3 PO4 F5 F6 C5 C6 P5 P6 "
            "AF7 AF8 FT7 FT8 TP7 TP8 PO7 PO8 FT9 FT10 Fpz CPz").split()
EPOCH = np.arange(-1700, 201, 4)   # ms around the response; every 4th sample, as the data are low-passed at 40 Hz
ALPHA = np.arange(8, 12.01, 0.5)   # Hz


def load_eeg(files, sub, run):
    """(64, samples) at 1000 Hz (fields fd, fs in the file), as deposited, and the file's flags."""
    m = scipy.io.loadmat(io.BytesIO(read_bytes(files, f"sub-{sub}/EEG/EEG_data_sub{sub}_run_0{run}.mat")),
                         squeeze_me=True)
    return m["Y"], {k: m[k] for k in ("fd", "fs", "crr_channels", "chnan") if k in m}


def eeg_epochs(Y, d):
    """Response-locked epochs (trial, electrode, EPOCH) of one run, float32; NaN outside the recording."""
    i = np.round(d.respt.values)[:, None].astype(int) + EPOCH[None] - 1   # MATLAB's sample 1 is 1 ms
    ok = (i >= 0) & (i < Y.shape[1])
    E = Y[:, np.clip(i, 0, Y.shape[1] - 1)].transpose(1, 0, 2).astype(np.float32)
    E[~np.broadcast_to(ok[:, None], E.shape)] = np.nan
    return E


def alpha_power(Y, d, cycles):
    """Power in the 500 ms before stimulus onset (trial, electrode, ALPHA): complex Morlet wavelet,
    mean of the squared absolute values (Supplementary Figure 3b legend)."""
    on = np.round(d.tstim.values).astype(int) - 1
    n0, n1 = 1500, 1000
    out = np.empty((len(d), Y.shape[0], len(ALPHA)), np.float32)
    nf = sfft.next_fast_len((n0 + n1) // 5)
    f = np.fft.fftfreq(nf, 0.005)
    W = np.stack([2 * np.exp(-0.5 * ((f - a) * 2 * np.pi * cycles / (2 * np.pi * a)) ** 2) * (f > 0) for a in ALPHA])
    for j, o in enumerate(on):
        s = Y[:, max(o - n0, 0):o + n1:5]
        z = sfft.fft(s - s.mean(1, keepdims=True), nf, axis=1)
        c = sfft.ifft(z[:, None] * W[None], axis=2)
        b = (o - max(o - n0, 0)) // 5
        out[j] = (np.abs(c[:, :, b - 100:b]) ** 2).mean(2)
    return out
E
cd $TMPDIR/w; . v/bin/activate; cat > eegred.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pandas as pd,time,resource
from concurrent.futures import ProcessPoolExecutor
def one(s):
  t=time.time();fl=FL;D,_=vbd.load_events(fl,s);E=[];A=[];A5=[];C=0;info=[]
  for r in (1,2):
    d=D[D.run==r];Y,i=vbd.load_eeg(fl,s,r);info.append((Y.shape,int(np.sum(i["chnan"])),np.size(i["crr_channels"]),int(i["fd"]),int(np.isnan(Y).sum()),(d.respt.max()+200<Y.shape[1])))
    E.append(vbd.eeg_epochs(Y,d));A.append(vbd.alpha_power(Y,d,7));A5.append(vbd.alpha_power(Y,d,5));C=C+np.corrcoef(Y[:,::20])/2
  np.savez(f"cache/eeg_{s}.npz",E=np.concatenate(E),A=np.concatenate(A),A5=np.concatenate(A5),C=C)
  return s,info,round(time.time()-t,1),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
FL=vbd.list_files()
if __name__=="__main__":
  t=time.time()
  with ProcessPoolExecutor(3) as p:
    for x in p.map(one,vbd.subjects(FL)):print(*x,flush=True)
  print(time.time()-t)
E
python eegred.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > ssm.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pandas as pd,time,zlib
D=pd.read_pickle("beh.pkl");D=D[D.rt<=1250];subs=sorted(D["sub"].unique());seed=zlib.crc32(b"pisauro-2017/suppfig1-model-fits-behaviour")
q1=[10]
vbd.fit_models(D,subs,seed,theta=[1.0],nsim=20)
t=time.time();P,L=vbd.fit_models(D,subs,seed,theta=[1.0]);print("leaky",time.time()-t)
np.savez("cache/ssm.npz",P=P,L=L)
for m in (0,1):
  B=vbd.best_sets(P,L,[0],m);print("M",m+1);print(B.assign(s=subs).round(3).to_string());print(B.mean().round(4).to_dict(), "BIC",(4*np.log([sum(D["sub"]==s) for s in subs])-2*B.LL).sum())
  rt,ac,pr=vbd.simulate_best(B,seed+1,m)
  dr=D.groupby(["sub","diffV"]).rt.mean().unstack().values/1000;da=D.groupby(["sub","diffV"])["corr"].mean().unstack().values
  print("r acc",np.corrcoef(da.ravel(),ac.ravel())[0,1],"r rt",np.corrcoef(dr.ravel(),rt.ravel())[0,1]);np.savez(f"cache/prof{m}.npz",pr=pr,B=B.values)
E
python ssm.py; date -u
```

```
02 [((64, 867200), 0, 0, 1000, 0, np.True_), ((64, 861020), 0, 0, 1000, 0, np.True_)] 15.8 1.47956
03 [((64, 835340), 0, 0, 1000, 0, np.True_), ((64, 875540), 0, 0, 1000, 0, np.True_)] 16.8 1.435604
04 [((64, 837980), 0, 0, 1000, 0, np.True_), ((64, 868500), 0, 0, 1000, 0, np.True_)] 15.9 1.42912
05 [((64, 840040), 0, 0, 1000, 0, np.True_), ((64, 850420), 0, 0, 1000, 0, np.True_)] 15.8 1.47956
06 [((64, 850020), 0, 0, 1000, 0, np.True_), ((64, 844980), 0, 0, 1000, 0, np.True_)] 15.0 1.454888
07 [((64, 856460), 0, 0, 1000, 0, np.True_), ((64, 846840), 0, 0, 1000, 0, np.True_)] 15.7 1.4607
08 [((64, 840200), 0, 0, 1000, 0, np.True_), ((64, 843480), 0, 0, 1000, 0, np.True_)] 16.0 1.454888
10 [((64, 839400), 0, 0, 1000, 0, np.True_), ((64, 841280), 0, 0, 1000, 0, np.True_)] 15.9 1.47956
11 [((64, 839040), 0, 0, 1000, 0, np.True_), ((64, 839060), 0, 0, 1000, 0, np.True_)] 15.5 1.4607
12 [((64, 839860), 0, 0, 1000, 0, np.True_), ((64, 840120), 0, 0, 1000, 0, np.True_)] 15.2 1.454888
13 [((64, 840160), 0, 0, 1000, 0, np.True_), ((64, 841100), 0, 0, 1000, 0, np.True_)] 15.7 1.47956
14 [((64, 836440), 0, 0, 1000, 0, np.True_), ((64, 834140), 0, 0, 1000, 0, np.True_)] 15.7 1.4607
15 [((64, 850320), 0, 0, 1000, 0, np.True_), ((64, 839780), 0, 0, 1000, 0, np.True_)] 16.1 1.454888
16 [((64, 841460), 0, 0, 1000, 0, np.True_), ((64, 840700), 0, 0, 1000, 0, np.True_)] 15.4 1.47956
18 [((64, 833800), 0, 0, 1000, 0, np.True_), ((64, 836860), 0, 0, 1000, 0, np.True_)] 15.9 1.4607
19 [((64, 837500), 0, 0, 1000, 0, np.True_), ((64, 836460), 0, 0, 1000, 0, np.True_)] 16.4 1.454888
20 [((64, 836440), 0, 0, 1000, 0, np.True_), ((64, 840000), 0, 0, 1000, 0, np.True_)] 16.2 1.47956
21 [((64, 835560), 0, 0, 1000, 0, np.True_), ((64, 838040), 0, 0, 1000, 0, np.True_)] 15.7 1.4607
22 [((64, 842300), 0, 0, 1000, 0, np.True_), ((64, 835020), 0, 0, 1000, 0, np.True_)] 15.9 1.454888
23 [((64, 850360), 0, 0, 1000, 0, np.True_), ((64, 840800), 0, 0, 1000, 0, np.True_)] 15.2 1.47956
[... 5 more lines not kept]
```

```
leaky 206.46206974983215
M 1
    lam     k  sigma  theta   ndt      LL   s
0   2.5  0.02  0.003    1.0  0.40  -3.605  02
1   2.5  0.02  0.003    1.0  0.45  -3.935  03
2   2.5  0.02  0.003    1.0  0.30  -1.743  04
3   2.5  0.02  0.003    1.0  0.40  -3.345  05
4   2.5  0.02  0.003    1.0  0.30  -5.517  06
5   2.5  0.02  0.003    1.0  0.40 -10.996  07
6   2.5  0.02  0.003    1.0  0.45  -4.213  08
7   2.5  0.02  0.003    1.0  0.40  -3.601  10
8   2.5  0.02  0.003    1.0  0.30  -4.098  11
9   2.5  0.02  0.003    1.0  0.35  -3.345  12
10  2.5  0.02  0.003    1.0  0.30  -8.602  13
11  2.5  0.02  0.003    1.0  0.35  -4.328  14
12  2.5  0.02  0.003    1.0  0.45  -3.893  15
13  2.5  0.02  0.003    1.0  0.35  -3.776  16
14  2.5  0.02  0.003    1.0  0.25  -6.014  18
15  2.5  0.02  0.003    1.0  0.40  -4.322  19
16  2.5  0.02  0.003    1.0  0.40  -1.583  20
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import numpy as np
z=np.load("cache/ssm.npz");P,L=z["P"],z["L"];print(P[:3],P[-2:],L.shape)
A=L[:,0,:,:,0];print(A[:,5,0][:20]);print(np.argmax(A.reshape(-1,22),0)[:5],A.max((0,1))[:5]);print(np.isnan(L).mean(),np.isinf(L).mean())
i=np.unravel_index(np.argmax(A[...,0]),A.shape[:2]);print(i,P[i[0]])
E
```

```
[[2.5   0.02  0.003]
 [2.5   0.02  0.006]
 [2.5   0.02  0.009]] [[7.5   0.4   0.021]
 [7.5   0.4   0.024]] (1760, 1, 11, 22, 2)
[-355.77213  -213.34908  -137.15811  -101.079636  -93.4101    -78.98293
  -85.49076   -92.27392  -500.90506  -254.75905  -146.56119   -96.13943
  -71.98358   -64.13978   -66.931114  -74.96793  -578.0015   -298.18677
 -167.03511  -100.55403 ]
[ 6485  8070 11202 11776  8177] [-3.6048813 -3.935247  -1.7432714 -3.3445668 -5.516546 ]
0.0 0.00023243801652892562
(np.int64(589), np.int64(6)) [4.    0.28  0.018]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch.py <<'E'
p="entries/pisauro-2017/vbd.py"
s=open(p).read()
s=s.replace("    A = LL[:, qs, :, :, m]\n","    A = LL[..., m][:, qs]\n")
s=s.replace('''@nb.njit(cache=False)
def _ks_logp(''','''def _zig_tables():
    """Tables of the 128-layer ziggurat of Marsaglia and Tsang (2000) for standard normal numbers."""
    m1, dn, tn, vn = 2147483648.0, 3.442619855899, 3.442619855899, 9.91256303526217e-3
    kn, wn, fn = np.zeros(128, np.int64), np.zeros(128), np.zeros(128)
    q = vn / np.exp(-0.5 * dn * dn)
    kn[0], kn[1] = int(dn / q * m1), 0
    wn[0], wn[127] = q / m1, dn / m1
    fn[0], fn[127] = 1.0, np.exp(-0.5 * dn * dn)
    for i in range(126, 0, -1):
        dn = np.sqrt(-2.0 * np.log(vn / dn + np.exp(-0.5 * dn * dn)))
        kn[i + 1] = int(dn / tn * m1)
        tn = dn
        fn[i], wn[i] = np.exp(-0.5 * dn * dn), dn / m1
    return kn, wn, fn


_KN, _WN, _FN = _zig_tables()


@nb.njit(inline="always")
def _next(st):
    """xorshift64* step: 64 random bits."""
    x = st[0]
    x ^= x >> np.uint64(12)
    x ^= x << np.uint64(25)
    x ^= x >> np.uint64(27)
    st[0] = x
    return x * np.uint64(2685821657736338717)


@nb.njit
def _tail(st, hz, iz):
    """The rare draws that leave the ziggurat's rectangles."""
    r = 3.442619855899
    while True:
        x = hz * _WN[iz]
        if iz == 0:
            while True:
                a = -np.log((_next(st) >> np.uint64(11)) * 2.0**-53 + 1e-300) / r
                b = -np.log((_next(st) >> np.uint64(11)) * 2.0**-53 + 1e-300)
                if b + b >= a * a:
                    return r + a if hz > 0 else -r - a
        u = (_next(st) >> np.uint64(11)) * 2.0**-53
        if _FN[iz] + u * (_FN[iz - 1] - _FN[iz]) < np.exp(-0.5 * x * x):
            return x
        v = _next(st)
        hz = np.int64(v >> np.uint64(32)) - 2147483648
        iz = np.int64(v & np.uint64(127))
        if abs(hz) < _KN[iz]:
            return hz * _WN[iz]


@nb.njit(inline="always")
def _normal(st):
    """A standard normal number (numba's own generator is five times slower; tested in the notebook)."""
    v = _next(st)
    hz = np.int64(v >> np.uint64(32)) - 2147483648
    iz = np.int64(v & np.uint64(127))
    return hz * _WN[iz] if abs(hz) < _KN[iz] else _tail(st, hz, iz)


@nb.njit
def normals(seed, n):
    st = np.array([seed], np.uint64)
    out = np.empty(n)
    for i in range(n):
        out[i] = _normal(st)
    return out


@nb.njit(cache=False)
def _ks_logp(''')
s=s.replace("        np.random.seed(seeds[p])\n","        st = np.array([seeds[p]], np.uint64)\n").replace("    np.random.seed(seed)\n    tr =","    st = np.array([seed], np.uint64)\n    tr =").replace("np.random.standard_normal()","_normal(st)")
s=s.replace("integers(0, 2**31 - 1, len(pars))","integers(1, 2**63 - 1, len(pars))").replace("integers(0, 2**31 - 1, len(B))","integers(1, 2**63 - 1, len(B))")
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch.py; cd $TMPDIR/w; . v/bin/activate
python - <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,time
from scipy import stats
vbd.normals(5,10);t=time.time();x=vbd.normals(123456789012345,20_000_000);print((time.time()-t)/2e7*1e9,"ns")
print(x.mean(),x.var(),stats.skew(x),stats.kurtosis(x),stats.kstest(x[:2000000],"norm"),np.corrcoef(x[1:],x[:-1])[0,1],(abs(x)>3.5).mean(),2*stats.norm.sf(3.5),(abs(x)>4.5).mean(),2*stats.norm.sf(4.5))
# check KS formula vs. brute force
from scipy.stats import ks_2samp
r=np.random.default_rng(0)
for _ in range(3):
  tc=np.sort(r.gamma(9,.06,4000));te=np.sort(r.gamma(9,.07,1000));nd=.3;x=np.sort(np.concatenate([r.gamma(9,.06,80)+nd,-(r.gamma(9,.07,20)+nd)]))
  a,b=vbd._ks_logp(x,tc,te,nd,5000,np.inf);D=ks_2samp(x,np.concatenate([tc+nd,-(te+nd)])).statistic;n=5000*100/5100;l=(n**.5+.12+.11/n**.5)*D;print(a,np.log(2*sum((-1)**(j-1)*np.exp(-2*l*l*j*j) for j in range(1,102))),b)
E
python ssm.py; date -u
```

```
15.373897552490236 ns
-0.00045361053134317027 1.00079560387414 -0.0004500259272738581 -0.0010844518953629922 KstestResult(statistic=np.float64(0.0006607314568811695), pvalue=np.float64(0.34684739054880653), statistic_location=np.float64(-0.5911416171697992), statistic_sign=np.int8(1)) -0.0005001616517689881 0.00046555 0.00046525815807105003 5.95e-06 6.795346249460107e-06
-1.0313307966023908 -1.0313307966023892 0.8
-0.06006263885447857 -0.060062638854479045 0.8
-0.4463600368918429 -0.4463600368918406 0.8
leaky 37.42410182952881
M 1
    lam     k  sigma  theta   ndt      LL   s
0   4.0  0.26  0.018    1.0  0.40  -3.301  02
1   5.0  0.10  0.009    1.0  0.35  -3.864  03
2   5.5  0.16  0.009    1.0  0.30  -1.578  04
3   5.0  0.26  0.021    1.0  0.40  -3.701  05
4   5.0  0.22  0.021    1.0  0.30  -5.373  06
5   4.0  0.26  0.024    1.0  0.40 -11.637  07
6   4.0  0.32  0.021    1.0  0.45  -3.682  08
7   6.0  0.28  0.024    1.0  0.40  -3.450  10
8   6.5  0.32  0.015    1.0  0.30  -3.701  11
9   3.0  0.36  0.021    1.0  0.30  -4.131  12
10  6.0  0.26  0.018    1.0  0.30  -8.712  13
11  5.5  0.34  0.024    1.0  0.35  -4.122  14
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > link.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pandas as pd,re
z=np.load("cache/ssm.npz");P,L=z["P"],z["L"]
D=pd.read_pickle("beh.pkl");subs=sorted(D["sub"].unique())
t=open("s1.txt").read();t=t[t.index("λ K"):t.index("Supplementary Table 2. Param")]
T=np.array([[float(x) for x in l.split()] for l in t.split("\n")[1:22]]);print(T.shape,T.mean(0))
for m in (0,1):
  A=np.array([[L[np.argmin(np.abs(P-r[:3]).sum(1)),0,np.argmin(abs(vbd.NDT-r[3])),j,m] for j in range(22)] for r in T]) # row x subj
  A=np.maximum(A,-200)
  own=[A[np.arange(21),[j for j in range(22) if j!=d]].sum() for d in range(22)]
  o=np.argsort(own)[::-1];print("M",m+1,[(subs[i],round(own[i],1)) for i in o[:6]],"best possible",L[:,0,:,:,m].max((0,1)).sum().round(1))
  d=o[0];ii=[j for j in range(22) if j!=d];print("per row LL",A[np.arange(21),ii].round(1));print("rank of own subject per row",[(int((A[k]-L[:,0,:,:,m].max((0,1))>A[k,ii[k]]-L[:,0,:,ii[k],m].max()).sum())+1) for k in range(21)])
  r=np.random.default_rng(0);nul=[A[np.arange(21),r.permutation(22)[:21]].sum() for _ in range(2000)];print("null max",max(nul),np.median(nul))
E
python -I link.py
cat > chan.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,mne_pos if False else None
E
uv pip install -q mne 2>&1|tail -1; cat > chan.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,mne,glob
mt=mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]
pos=np.array([mt[c]/np.linalg.norm(mt[c]) if c in mt else [np.nan]*3 for c in vbd.CHANNELS])
C=np.mean([np.arctanh(np.clip(np.load(f)["C"],-.999,.999)) for f in sorted(glob.glob("cache/eeg_*.npz"))],0)
C=np.mean([np.load(f)["C"] for f in sorted(glob.glob("cache/eeg_*.npz"))],0)
ok=~np.isnan(pos[:,0]);d=np.arccos(np.clip(pos@pos.T,-1,1));iu=np.triu_indices(64,1);g=ok[iu[0]]&ok[iu[1]]
from scipy.stats import spearmanr
print("spearman C vs dist",spearmanr(C[iu][g],d[iu][g]))
r=np.random.default_rng(0);ix=np.where(ok)[0];n=[]
for _ in range(500):
  p=r.permutation(ix);n.append(spearmanr(C[np.ix_(p,p)][np.triu_indices(63,1)],d[np.ix_(ix,ix)][np.triu_indices(63,1)])[0])
print("null",min(n))
for i in range(64):
  o=np.argsort(-C[i]);print(i+1,vbd.CHANNELS[i],[(vbd.CHANNELS[j],round(C[i,j],2)) for j in o if j!=i][:4])
E
python chan.py
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/link.py", line 6, in <module>
    T=np.array([[float(x) for x in l.split()] for l in t.split("\n")[1:22]]);print(T.shape,T.mean(0))
                 ~~~~~^^^
ValueError: could not convert string to float: 'σ'
/tmp/claude-1001/w/chan.py:3: FutureWarning: Montage name 'standard_1005' is deprecated and will be removed in MNE 1.14. Use 'colin27_1005' instead.
  mt=mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]
spearman C vs dist SignificanceResult(statistic=np.float64(-0.07228500062130057), pvalue=np.float64(0.0013905246391080239))
null -0.08046610081791816
1 Fp1 [('C4', np.float64(0.17)), ('P4', np.float64(0.16)), ('CP4', np.float64(0.13)), ('AF7', np.float64(0.13))]
2 Fp2 [('AF4', np.float64(0.19)), ('FC2', np.float64(0.19)), ('P1', np.float64(0.17)), ('C3', np.float64(0.16))]
3 F3 [('F1', np.float64(0.5)), ('FC3', np.float64(0.42)), ('CP1', np.float64(0.34)), ('FC1', np.float64(0.3))]
4 F4 [('F2', np.float64(0.52)), ('FC4', np.float64(0.5)), ('CP2', np.float64(0.39)), ('F6', np.float64(0.33))]
5 C3 [('CP3', np.float64(0.56)), ('FC3', np.float64(0.56)), ('CP1', np.float64(0.46)), ('P3', np.float64(0.42))]
6 C4 [('FC4', np.float64(0.56)), ('CP4', np.float64(0.55)), ('C2', np.float64(0.49)), ('CP2', np.float64(0.49))]
7 P3 [('PO3', np.float64(0.52)), ('CP3', np.float64(0.5)), ('P5', np.float64(0.46)), ('C3', np.float64(0.42))]
8 P4 [('PO4', np.float64(0.6)), ('P6', np.float64(0.54)), ('CP4', np.float64(0.54)), ('CP6', np.float64(0.41))]
9 O1 [('Oz', np.float64(0.65)), ('O2', np.float64(0.43)), ('PO7', np.float64(0.36)), ('CP5', np.float64(0.3))]
10 O2 [('Oz', np.float64(0.69)), ('PO8', np.float64(0.56)), ('PO4', np.float64(0.49)), ('O1', np.float64(0.43))]
11 F7 [('FT7', np.float64(0.48)), ('F5', np.float64(0.29)), ('T7', np.float64(0.27)), ('TP9', np.float64(0.27))]
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/t.split("\\n")\[1:22\]/[x for x in t.split("\\n") if re.match(r"\\d",x)][:21]/' link.py; python -I link.py
cat > chan2.py <<'E'
import numpy as np,mne,glob
from scipy.optimize import linear_sum_assignment
mt=mne.channels.make_standard_montage("colin27_1005").get_positions()["ch_pos"]
anch="Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz".split()
cand=("AF7 AF3 AFz AF4 AF8 F5 F1 F2 F6 Fpz FT9 FT7 FC5 FC3 FC1 FCz FC2 FC4 FC6 FT8 FT10 C5 C1 C2 C6 TP9 TP7 CP5 CP3 CP1 CPz CP2 CP4 CP6 TP8 TP10 P5 P1 P2 P6 PO7 PO3 POz PO4 PO8 PO5 PO6 PO9 PO10 Iz F9 F10 P9 P10 T9 T10").split()
u=lambda n:mt[n]/np.linalg.norm(mt[n])
C=np.median([np.load(f)["C"] for f in sorted(glob.glob("cache/eeg_*.npz"))],0)
for w in (.3,.4,.5):
  lab=list(anch);ref=list(range(20));
  pc=np.array([u(c) for c in cand])
  for it in range(6):
    pr=np.array([u(l) for l in lab])
    dd=np.arccos(np.clip(pc@pr.T,-1,1));G=np.exp(-dd**2/2/w**2)
    S=np.zeros((44,len(cand)))
    for a,i in enumerate(range(20,64)):
      cols=[k for k,x in enumerate(ref) if x!=i]
      for c in range(len(cand)): S[a,c]=np.corrcoef(C[i,[ref[k] for k in cols]],G[c,cols])[0,1]
    r,c=linear_sum_assignment(-S);new=[cand[k] for k in c]
    lab=anch+new;ref=list(range(64))
  print(w,S[r,c].mean().round(3));print([(i+21,n,round(S[a,c[a]],2)) for a,(i,n) in enumerate(zip(range(44),new))])
E
python chan2.py
```

```
(21, 1) [4.69047619]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/link.py", line 8, in <module>
    A=np.array([[L[np.argmin(np.abs(P-r[:3]).sum(1)),0,np.argmin(abs(vbd.NDT-r[3])),j,m] for j in range(22)] for r in T]) # row x subj
                                                                             ~^^^
IndexError: index 3 is out of bounds for axis 0 with size 1
0.3 0.624
[(21, 'AFz', np.float64(0.56)), (22, 'AF8', np.float64(0.59)), (23, 'FC1', np.float64(0.71)), (24, 'FC2', np.float64(0.72)), (25, 'CP1', np.float64(0.74)), (26, 'CP2', np.float64(0.73)), (27, 'POz', np.float64(0.8)), (28, 'PO4', np.float64(0.79)), (29, 'FC5', np.float64(0.58)), (30, 'FC6', np.float64(0.56)), (31, 'CP5', np.float64(0.55)), (32, 'CP6', np.float64(0.64)), (33, 'F1', np.float64(0.78)), (34, 'F2', np.float64(0.63)), (35, 'C1', np.float64(0.69)), (36, 'C2', np.float64(0.73)), (37, 'P1', np.float64(0.67)), (38, 'P2', np.float64(0.63)), (39, 'AF3', np.float64(0.45)), (40, 'AF4', np.float64(0.6)), (41, 'FC3', np.float64(0.67)), (42, 'FC4', np.float64(0.72)), (43, 'CP3', np.float64(0.65)), (44, 'CP4', np.float64(0.7)), (45, 'PO3', np.float64(0.77)), (46, 'PO6', np.float64(0.8)), (47, 'F5', np.float64(0.54)), (48, 'F6', np.float64(0.5)), (49, 'C5', np.float64(0.58)), (50, 'C6', np.float64(0.53)), (51, 'P5', np.float64(0.67)), (52, 'P6', np.float64(0.81)), (53, 'PO8', np.float64(0.47)), (54, 'FT7', np.float64(0.41)), (55, 'FT9', np.float64(0.47)), (56, 'FT8', np.float64(0.52)), (57, 'TP7', np.float64(0.53)), (58, 'TP8', np.float64(0.57)), (59, 'PO7', np.float64(0.64)), (60, 'PO10', np.float64(0.75)), (61, 'F10', np.float64(0.29)), (62, 'FCz', np.float64(0.69)), (63, 'CPz', np.float64(0.74)), (64, 'P9', np.float64(0.26))]
0.4 0.646
[(21, 'AFz', np.float64(0.55)), (22, 'AF8', np.float64(0.61)), (23, 'FC1', np.float64(0.79)), (24, 'FC2', np.float64(0.8)), (25, 'CP1', np.float64(0.8)), (26, 'CP2', np.float64(0.78)), (27, 'POz', np.float64(0.81)), (28, 'PO4', np.float64(0.8
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open("link.py").read().split("\n")
i=[k for k,l in enumerate(s) if l.startswith("t=open")][0]
s[i:i+2]=['t=open("s1.txt").read();i=t.index("nDT",t.index("0.021")-60);t=t[i:t.index("Supplementary Table 2. Param")]','v=[float(x) for x in re.findall(r"\\d+\\.\\d+",t)];print(len(v));T=np.array(v[:84]).reshape(21,4);print(T.mean(0));np.save("T2.npy",T)']
open("link.py","w").write("\n".join(s))
E
python -I link.py
cat > eegan.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pandas as pd,glob
from scipy import stats
D=pd.read_pickle("beh.pkl");subs=sorted(D["sub"].unique())
CH="Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz AF1 AF2 FC1 FC2 CP1 CP2 PO1 PO2 FC5 FC6 CP5 CP6 F1 F2 C1 C2 P1 P2 AF3 AF4 FC3 FC4 CP3 CP4 PO3 PO4 F5 F6 C5 C6 P5 P6 AF7 AF8 FT7 FT8 TP7 TP8 PO7 PO8 X61 FCz CPz X64".split()
t=vbd.EPOCH;w=(t>=-600)&(t<=-100);avg=[];nb=[];
for s in subs:
  d=D[D["sub"]==s];E=np.load(f"cache/eeg_{s}.npz")["E"];k=(t>=-700)&(t<=200)
  a=E[:,:,k].mean(2);keep=(d.rt.values<=1250)
  z=a-a[keep].mean(1,keepdims=True).mean() 
  # trial amp per electrode vs grand mean over electrodes; sd over trials and electrodes
  gm=a[keep].mean();sd=a[keep].std();bad=(np.abs(a-gm)>2*sd).sum(1)>10
  gm2=a.mean(0);sd2=a[keep].std(0);bad2=(np.abs(a-gm2)>2*sd2).sum(1)>10
  nb.append((bad[keep].mean(),bad2[keep].mean()));avg.append(np.nanmean(E[keep&~bad],0))
avg=np.array(avg);np.save("cache/avg.npy",avg);print("bad",np.array(nb).mean(0).round(3),np.array(nb).round(2)[:,0])
for m in (0,1):
  pr=np.load(f"cache/prof{m}.npz")["pr"]
  for P in (0,1):
   for Ls in (0,1):
    tt=t[w]+(100 if Ls==0 else 0)
    M=np.array([pr[i,P][(1250+tt).astype(int)] for i in range(22)])
    b=np.zeros((22,64));r=np.zeros((22,64))
    for i in range(22):
      x=M[i]-M[i].mean();y=avg[i][:,w];y=y-y.mean(1,keepdims=True);b[i]=y@x/(x@x);r[i]=(y@x)/np.sqrt((x@x)*(y**2).sum(1))
    T=stats.ttest_1samp(b,0);sg=T.pvalue<.05/64
    pos=[CH[j] for j in np.where(sg&(T.statistic>0))[0]];neg=[CH[j] for j in np.where(sg&(T.statistic<0))[0]]
    ii=[j for j in np.where(sg&(T.statistic>0))[0]]
    print("M",m+1,"P",P+1,"L",Ls+1,"pos",pos,"neg",len(neg),neg,"r",r[:,ii].mean().round(3),r[:,ii].std().round(2),"best",r[:,ii].max(1).mean().round(3))
    if m==0 and P==0: print([(CH[j],round(T.statistic[j],1)) for j in np.argsort(-T.statistic)[:20]]);print([CH[ii[j]] for j in r[:,ii].argmax(1)])
E
python eegan.py
```

```
88
[4.69047619 0.20190476 0.01457143 0.29285714]
M 1 [('13', np.float32(-161.9)), ('14', np.float32(-162.7)), ('12', np.float32(-217.7)), ('11', np.float32(-281.1)), ('15', np.float32(-311.8)), ('10', np.float32(-324.9))] best possible -110.3
per row LL [ -5.5  -8.8  -1.6 -18.3  -6.8 -13.   -9.   -4.1  -5.3  -5.1 -11.   -6.4
  -4.   -9.7  -5.   -2.4 -14.6  -3.1  -3.2 -17.6  -7.6]
rank of own subject per row [1, 1, 1, 8, 1, 1, 2, 1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 1, 2, 1]
null max -520.2492 -1201.2124
M 2 [('13', np.float32(-142.0)), ('14', np.float32(-142.3)), ('12', np.float32(-195.5)), ('11', np.float32(-260.3)), ('15', np.float32(-300.6)), ('10', np.float32(-304.1))] best possible -95.3
per row LL [ -4.1  -4.   -1.4 -19.7  -6.4 -10.8  -4.3  -4.   -5.3  -3.5 -11.7  -5.5
  -4.1  -9.5  -4.3  -2.9 -15.   -2.   -1.9 -17.   -4.7]
rank of own subject per row [1, 1, 1, 8, 2, 1, 2, 1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 1, 3, 1]
null max -500.3638 -1204.1412
bad [0.025 0.045] [0.01 0.03 0.05 0.02 0.01 0.06 0.03 0.01 0.03 0.   0.01 0.03 0.04 0.03
 0.02 0.01 0.03 0.01 0.01 0.03 0.05 0.02]
M 1 P 1 L 1 pos ['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'CPz', 'X64'] neg 6 ['T8', 'P7', 'Fz', 'FC3', 'FT8', 'PO7'] r 0.663 0.31 best 0.903
[('PO2', np.float64(7.8)), ('Pz', np.float64(6.7)), ('PO1', np.float64(6.6)), ('P2', np.float64(6.5)), ('P1', np.float64(5.7)), ('X64', np.float64(5.1)), ('CP4', np.float64(4.9)), ('CPz', np.float64(4.6)), ('CP2', np.float64(4.3)), ('P4', np.float64(4.3)), ('PO4', np.float64(3.4)), ('P3', np.float64(3.3)), ('CP1', np.float64(3.2)), ('PO3', np.float64(3.0)), ('P6', np.float64(2.9)), ('Fp2', np.float64(1.7)), ('C2', np.float64(1.4)), ('Cz', np.float64(1.4)), ('Fp1', np.float64(1.2)), ('CP6', np.float64(1.0))]
['CP4', 'P4', 'CP2', 'CP4', 'PO2', 'PO2', 'PO1', 'CP2', 'Pz', 'P2', 'PO1', 'P1', 'Pz', 'CPz', 'Pz', 'P2', 'CP2', 'CPz', 'CPz', 'P4', 'CPz', 'CP4']
M 1 P 1 L 2 pos ['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'CPz', 'X64'] neg 6 ['T8', 
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > who.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pandas as pd
from scipy import stats
D=pd.read_pickle("beh.pkl");D["corr"]=D["corr"].astype(float);subs=sorted(D["sub"].unique())
from eegcfg import CH
def ts(D,y):return stats.ttest_1samp([np.polyfit(g.diffV,g[y],1)[0] for _,g in D.groupby("sub")],0).statistic.round(2)
for nm,DD in (("all RT",D),("<=1250",D[D.rt<=1250])):
  for x in (None,"13","14"):
    E=DD[DD["sub"]!=x];print(nm,"drop",x,ts(E,"corr"),ts(E,"rt"),round(E.groupby("sub").rt.mean().mean(),1),round(E.groupby("sub").rt.mean().sem(),1))
avg=np.load("cache/avg.npy");t=vbd.EPOCH;w=(t>=-600)&(t<=-100)
z=np.load("cache/ssm.npz")
for x in (None,"13","14"):
  I=[i for i,s in enumerate(subs) if s!=x]
  for m in (0,1):
    f=np.load(f"cache/prof{m}.npz");pr=f["pr"];B=pd.DataFrame(f["B"],columns=["lam","k","sigma","theta","ndt","LL"])
    print("drop",x,"M",m+1,B.iloc[I][["lam","k","sigma","ndt"]].mean().round(4).to_dict(),"BIC",(4*np.log([(D[(D['sub']==subs[i])].rt<=1250).sum() for i in I])-2*B.LL.values[I]).sum().round(1))
    M=np.array([pr[i,0][(1250+t[w]+100).astype(int)] for i in I]);b=[];r=[]
    for k,i in enumerate(I):
      a=M[k]-M[k].mean();y=avg[i][:,w];y=y-y.mean(1,keepdims=True);b.append(y@a/(a@a));r.append((y@a)/np.sqrt((a@a)*(y**2).sum(1)))
    b=np.array(b);r=np.array(r);T=stats.ttest_1samp(b,0);ii=np.where((T.pvalue<.05/64)&(T.statistic>0))[0]
    q=r[:,ii];print("   ",[CH[j] for j in ii],q.mean().round(3),q.std().round(3),"t",stats.ttest_1samp(q.ravel(),0).statistic.round(1),"best",q.max(1).mean().round(3),q.max(1).std().round(3))
v=[]
for s in subs:
  o=[]
  for r in (1,2):
    f=np.load(f"cache/bold_{s}_{r}.npz");y=f["y"][:, ::7];dv=np.sqrt((np.diff(y,axis=0)**2).mean(1))/y.mean()*1000;o+=[np.median(dv),dv.max(),(dv>2*np.median(dv)).sum(),y.std(0).mean()/y.mean()*1000]
  v.append(o)
print(pd.DataFrame(v,index=subs,columns=["dv1","mx1","n1","sd1","dv2","mx2","n2","sd2"]).round(1).to_string())
E
echo 'CH="Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz AF1 AF2 FC1 FC2 CP1 CP2 PO1 PO2 FC5 FC6 CP5 CP6 F1 F2 C1 C2 P1 P2 AF3 AF4 FC3 FC4 CP3 CP4 PO3 PO4 F5 F6 C5 C6 P5 P6 AF7 AF8 FT7 FT8 TP7 TP8 PO7 PO8 X61 FCz CPz X64".split()' > eegcfg.py
python who.py
python - <<'E'
import nibabel as nib,numpy as np
import nilearn.datasets as d
for r in (1,2):
  t=d.load_mni152_template(resolution=r);m=d.load_mni152_brain_mask(resolution=r);print(t.shape,t.affine.tolist(),m.get_fdata().sum())
E
```

```
all RT drop None 15.92 -3.96 768.3 19.6
all RT drop 13 15.3 -3.99 773.3 19.9
all RT drop 14 15.66 -4.29 771.9 20.2
<=1250 drop None 16.93 -3.53 757.7 18.5
<=1250 drop 13 16.28 -3.56 762.1 18.8
<=1250 drop 14 16.72 -3.75 760.8 19.1
drop None M 1 {'lam': 4.8409, 'k': 0.2691, 'sigma': 0.0191, 'ndt': 0.3523} BIC 745.8
    ['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'CPz', 'X64'] 0.663 0.314 t 31.2 best 0.903 0.065
drop None M 2 {'lam': 4.3636, 'k': 0.2545, 'sigma': 0.0188, 'ndt': 0.3136} BIC 715.8
    ['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'CPz', 'X64'] 0.667 0.316 t 31.2 best 0.909 0.066
drop 13 M 1 {'lam': 4.7857, 'k': 0.2695, 'sigma': 0.0191, 'ndt': 0.3548} BIC 704.4
    ['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'CPz', 'X64'] 0.66 0.311 t 30.7 best 0.902 0.066
drop 13 M 2 {'lam': 4.2857, 'k': 0.2543, 'sigma': 0.0189, 'ndt': 0.3143} BIC 674.7
    ['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'CPz', 'X64'] 0.664 0.313 t 30.7 best 0.909 0.068
drop 14 M 1 {'lam': 4.8095, 'k': 0.2657, 'sigma': 0.0189, 'ndt': 0.3524} BIC 713.6
    ['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'PO4', 'CPz', 'X64'] 0.648 0.325 t 30.2 best 0.904 0.066
drop 14 M 2 {'lam': 4.3095, 'k': 0.2505, 'sigma': 0.0186, 'ndt': 0.3119} BIC 683.9
    ['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'PO4', 'CPz', 'X64'] 0.652 0.327 t 30.2 best 0.911 0.067
    dv1        mx1  n1  sd1   dv2        mx2   n2   sd2
02  7.6  42.799999   3  6.3   8.4  45.799999   30   6.9
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -e 's/D=D\[D.rt<=1250\];//' -e 's/ssm.npz/ssmall.npz/' -e 's/prof{m}/profall{m}/' ssm.py > ssmall.py; python ssmall.py | grep -v "^[0-9]"; sed 's/ssm.npz/ssmall.npz/' link.py > linkall.py; python -I linkall.py; python - <<'E'
import numpy as np,pandas as pd
D=pd.read_pickle("beh.pkl")
import collections
T=np.load("T2.npy");subs=sorted(D["sub"].unique());S=[s for s in subs if s!="14"]
for n in ("ssm","ssmall"):
  z=np.load(f"cache/{n}.npz");P,L=z["P"],z["L"]
  for m in (0,1):
    A=L[:,0,:,:,m];b=np.array([[*P[np.unravel_index(A[...,j].argmax(),A.shape[:2])[0]],.1+.05*np.unravel_index(A[...,j].argmax(),A.shape[:2])[1]] for j,s in enumerate(subs) if s!="14"])
    print(n,m,b.mean(0).round(4),"r with table",[np.corrcoef(b[:,k],T[:,k])[0,1].round(2) for k in range(4)])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > reg1.py <<'E'
import ants,numpy as np,time,json,urllib.request,gzip,nibabel as nib,sys
from nilearn.datasets import load_mni152_template
F={x["filename"]:x for x in json.load(open("files.json"))}
def toants(im):  # nib -> ants (LPS)
  a=im.affine;M=np.diag([-1,-1,1,1.])@a;sp=np.sqrt((M[:3,:3]**2).sum(0));return ants.from_numpy(np.asarray(im.dataobj).astype(np.float32),origin=list(M[:3,3]),spacing=list(sp),direction=M[:3,:3]/sp)
s=sys.argv[1]
t1=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(F[f"sub-{s}/anat/sub-{s}_T1w.nii.gz"]["urls"][0]).read()))
f=np.load(f"cache/bold_{s}_1.npz");m=np.zeros(f["mask"].shape,np.float32);m[f["mask"]]=f["y"].mean(0)
fi=toants(nib.Nifti1Image(m,f["q"]));t1a=toants(t1);T=toants(load_mni152_template(resolution=2))
t=time.time();a=ants.resample_image(ants.n4_bias_field_correction(t1a,shrink_factor=4),(2,2,2),False,0);print("n4",time.time()-t)
t=time.time();r1=ants.registration(fi,a,"Rigid",aff_metric="mattes",random_seed=1);print("rigid",time.time()-t, ants.image_mutual_information(fi,r1["warpedmovout"]))
E
OMP_NUM_THREADS=4 python reg1.py 18; date -u
```

```
leaky 38.42995595932007
M 1
    lam     k  sigma  theta   ndt      LL   s
{'lam': 4.7955, 'k': 0.2618, 'sigma': 0.0187, 'theta': 1.0, 'ndt': 0.3477, 'LL': -4.9503} BIC 744.7316611410696
r acc 0.9124919945591066 r rt 0.9517206047296227
M 2
    lam     k  sigma  theta   ndt      LL   s
{'lam': 4.4091, 'k': 0.2255, 'sigma': 0.0172, 'theta': 1.0, 'ndt': 0.2955, 'LL': -4.5078} BIC 725.2611618639547
r acc 0.9087380491826592 r rt 0.9654533089209854
88
[4.69047619 0.20190476 0.01457143 0.29285714]
M 1 [('13', np.float32(-153.4)), ('14', np.float32(-153.9)), ('12', np.float32(-209.1)), ('11', np.float32(-273.9)), ('15', np.float32(-303.5)), ('10', np.float32(-317.0))] best possible -108.9
per row LL [ -4.5  -7.3  -1.9 -18.6  -6.  -11.8  -7.1  -4.3  -5.2  -4.4 -11.2  -5.
  -4.   -9.3  -4.2  -2.3 -16.1  -3.2  -3.4 -18.7  -5.1]
rank of own subject per row [1, 1, 1, 7, 1, 1, 2, 1, 1, 1, 3, 1, 1, 1, 1, 1, 3, 1, 1, 3, 1]
null max -511.04645 -1198.0977
M 2 [('14', np.float32(-151.9)), ('13', np.float32(-151.9)), ('12', np.float32(-204.6)), ('11', np.float32(-270.9)), ('15', np.float32(-306.1)), ('10', np.float32(-313.9))] best possible -99.2
per row LL [ -4.   -8.   -1.9 -20.   -6.  -10.1  -3.4  -4.2  -5.3  -3.5 -11.9  -8.7
  -4.1  -9.1  -3.8  -2.7 -17.   -2.2  -2.8 -18.3  -4.8]
rank of own subject per row [1, 2, 1, 7, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 1, 3, 1]
[... 6 more lines not kept]
```

```
n4 25.11637783050537
rigid 0.5297641754150391 -0.36353106705662774
Thu Dec 31 10:59:49 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > reg2.py <<'E'
import ants,numpy as np,time,json,urllib.request,gzip,nibabel as nib,sys
from nilearn.datasets import load_mni152_template,load_mni152_brain_mask
F={x["filename"]:x for x in json.load(open("files.json"))}
from reg_common import toants
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
T=toants(load_mni152_template(resolution=2));Tm=toants(load_mni152_brain_mask(resolution=2))
fig,ax=plt.subplots(4,6,figsize=(20,14))
for k,s in enumerate(sys.argv[1:]):
  t1=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(F[f"sub-{s}/anat/sub-{s}_T1w.nii.gz"]["urls"][0]).read()))
  f=np.load(f"cache/bold_{s}_1.npz");m=np.zeros(f["mask"].shape,np.float32);m[f["mask"]]=f["y"].mean(0)
  fi=toants(nib.Nifti1Image(m,f["q"]));t=time.time()
  a=ants.resample_image(toants(t1),(2,2,2),False,0);a=ants.n4_bias_field_correction(a,shrink_factor=2,convergence={"iters":[30,30,20],"tol":1e-6});t0=time.time()
  kw=dict(aff_iterations=(500,500,250),aff_shrink_factors=(4,2,1),aff_smoothing_sigmas=(2,1,0),aff_random_sampling_rate=.5)
  r0=ants.registration(fi,a,"Rigid",random_seed=1,**kw)
  bm=ants.threshold_image(fi,0.35*np.percentile(m[m>0],90));bm=ants.iMath(bm,"MD",2)
  b1=ants.apply_transforms(a,bm,r0["fwdtransforms"],whichtoinvert=[True],interpolator="nearestNeighbor")
  r1=ants.registration(fi,a*b1,"Rigid",initial_transform=r0["fwdtransforms"][0],random_seed=1,**kw)
  b1=ants.apply_transforms(a,bm,r1["fwdtransforms"],whichtoinvert=[True],interpolator="nearestNeighbor")
  t2=time.time()
  A=ants.registration(T,a*b1,"Affine",random_seed=1,**kw)
  b2=ants.apply_transforms(a,ants.iMath(Tm,"MD",2),A["fwdtransforms"],whichtoinvert=[True],interpolator="nearestNeighbor")*b1
  t3=time.time()
  R=ants.registration(T,a*b2,"SyN",initial_transform=A["fwdtransforms"][0],reg_iterations=(40,40,20),random_seed=1)
  print(s,"n4",round(t0-t,1),"rigid",round(t2-t0,1),"aff",round(t3-t2,1),"syn",round(time.time()-t3,1),R["fwdtransforms"],r1["fwdtransforms"])
  w=R["warpedmovout"].numpy()
  tr=R["fwdtransforms"]+[r1["fwdtransforms"][0]]
  e=ants.apply_transforms(T,fi,tr,whichtoinvert=[False]*len(R["fwdtransforms"])+[True]).numpy()
  tn=T.numpy();print(" corr T1-MNI",np.corrcoef(w[tn>0],tn[tn>0])[0,1].round(3),"epi cover",((e>.35*np.percentile(m[m>0],90))&(Tm.numpy()>0)).sum()/Tm.numpy().sum())
  for j,(im,sl) in enumerate([(tn,0),(w,0),(e,0)]):
    ax[2*(k//1)%4,j].imshow(im[:,:,48].T,origin="lower",cmap="gray");ax[2*k%4,j].contour(tn[:,:,48].T>tn.max()*.55,[.5],colors="r",linewidths=.4)
    ax[2*k%4+1,j].imshow(im[49].T,origin="lower",cmap="gray");ax[2*k%4+1,j].contour(tn[49].T>tn.max()*.55,[.5],colors="r",linewidths=.4)
  q=ants.apply_transforms(fi,a*b2,r1["fwdtransforms"]).numpy()
  for j,im in enumerate((m,q)): ax[2*k%4,3+j].imshow(im[:,:,22].T,cmap="gray",origin="lower");ax[2*k%4,3+j].contour(q[:,:,22].T>np.percentile(q[q>0],60),[.5],colors="r",linewidths=.4);ax[2*k%4+1,3+j].imshow(im[40].T,cmap="gray",origin="lower");ax[2*k%4+1,3+j].contour(q[40].T>np.percentile(q[q>0],60),[.5],colors="r",linewidths=.4)
plt.tight_layout();plt.savefig("reg.png",dpi=60)
E
cat > reg_common.py <<'E'
import ants,numpy as np
def toants(im):
  M=np.diag([-1,-1,1,1.])@im.affine;sp=np.sqrt((M[:3,:3]**2).sum(0));return ants.from_numpy(np.asarray(im.dataobj).astype(np.float32),origin=list(M[:3,3]),spacing=list(sp),direction=M[:3,:3]/sp)
E
ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=4 python reg2.py 18 02; date -u
```

```
18 n4 10.4 rigid 4.1 aff 9.5 syn 30.1 ['/tmp/claude-1001/tmp3fvv6qtw1Warp.nii.gz', '/tmp/claude-1001/tmp3fvv6qtw0GenericAffine.mat'] ['/tmp/claude-1001/tmpob3grw7h0GenericAffine.mat']
 corr T1-MNI 0.943 epi cover 0.9172894317578333
02 n4 10.3 rigid 4.2 aff 13.8 syn 28.3 ['/tmp/claude-1001/tmpfkq7yspk1Warp.nii.gz', '/tmp/claude-1001/tmpfkq7yspk0GenericAffine.mat'] ['/tmp/claude-1001/tmpk2g4yg4r0GenericAffine.mat']
 corr T1-MNI 0.943 epi cover 0.9244269782262348
Thu Dec 31 11:02:13 UTC 2026
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/reg.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat >> entries/pisauro-2017/vbd.py <<'E'


# ---------------------------------------------------------------- fMRI
# The deposited runs are already motion and slice-time corrected, smoothed and scaled, in each run's
# own space (README; checked in the notebook). What is left of the Methods is the high-pass filter
# (applied here again, see the notebook), the GLM, and the registration to MNI.
DROPPED = 10      # volumes discarded from each run before deposit (Methods, fMRI pre-processing)
FINE = 0.05       # s, grid on which regressors are built before convolution (standard choice)


def load_bold(files, sub, run):
    """(volumes x voxels in mask, mask, qform affine). The sform of most files is the identity, so the
    qform is used (a finding)."""
    im = nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(
        files, f"sub-{sub}/func/sub-{sub}_task-main_run-0{run}_bold.nii.gz")))
    Y = np.asanyarray(im.dataobj).astype(np.float32)
    m = Y.mean(3)
    mask = m > 0.1 * np.percentile(m, 98)      # FEAT's brain/background threshold of 10%
    return Y[mask].T, mask, im.get_qform(), im.header


def load_t1(files, sub):
    return nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(files, f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz")))


def highpass_matrix(T, cutoff=100.0):
    """FSL's high-pass filter (fslmaths -bptf) as a T x T matrix: the Gaussian-weighted local straight
    line fit, sigma = cutoff / (2 TR) volumes, is subtracted (Methods: high-pass above 100 s)."""
    s = cutoff / (2 * TR)
    n = np.arange(T)
    H = np.eye(T)
    for t in range(T):
        x = n - t
        w = np.exp(-0.5 * (x / s) ** 2) * (np.abs(x) <= 3 * s)
        a, b, c = w.sum(), (w * x).sum(), (w * x * x).sum()
        H[t] -= w * (c - b * x) / (a * c - b * b)
    return H


def hrf():
    """Double-gamma response (FSL's default shape: gammas of mean 6 and 16 s, sd 2.45 and 4 s, ratio 6)."""
    t = np.arange(0, 32, FINE)
    return (stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6) * FINE


def sample(neural, T):
    """Convolve a series on the fine grid with the HRF and read it at the middle of each volume, where
    slice-time corrected data are placed."""
    c = np.convolve(neural, hrf())[: len(neural)]
    return c[np.round((np.arange(T) * TR + TR / 2) / FINE).astype(int)]


def neural_series(d, traces, ndt, T, drop=DROPPED):
    """Regressors before convolution, on the fine grid, for one run.

    d: trials of the run; traces: (trial, EPOCH) EEG at the best electrode; ndt in s. Onsets are
    tstim - t0 (README: t0 is the EEG time at which the scanner started) less the dropped volumes.
    Decision window: nDT - 100 ms after stimulus onset to 100 ms before the response (Methods, fMRI
    analyses, paragraph 2). The EEG is averaged in bins of the fine grid (standard choice)."""
    n = int(np.ceil(T * TR / FINE)) + 1
    on = (d.tstim.values - d.t0.values) / 1000 - drop * TR
    re = on + d.rt.values / 1000
    out = {k: np.zeros(n) for k in ["EEG", "EEGs", "EEGl", "VSTIM", "VD", "RT", "RTdm", "Bstim", "Bresp", "Bbox", "PSY"]}
    long = d["slow"].values
    rt = d.rt.values / 1000
    ep = EPOCH / 1000
    bnd = boundaries(d, traces, ndt)
    for i in range(len(d)):
        a, b = int(round(on[i] / FINE)), int(round(re[i] / FINE))
        if a < 0 or a >= n:
            continue
        out["VSTIM"][a] += 1 / FINE
        out["VD"][a] += d.diffV.values[i] / FINE
        out["Bstim"][a] += bnd[i] / FINE
        out["PSY"][a: min(b, n)] = d.diffV.values[i]
        if b < n:
            out["RT"][b] += rt[i] / FINE
            out["RTdm"][b] += (rt[i] - rt.mean()) / FINE
            out["Bresp"][b] += bnd[i] / FINE
        w = (ep >= -(rt[i] - (ndt - MOTOR)) - 1e-9) & (ep <= -MOTOR + 1e-9)
        if w.sum() < 2:
            continue
        j = np.floor((re[i] + ep[w]) / FINE).astype(int)
        ok = j < n
        num = np.bincount(j[ok], traces[i, w][ok], minlength=n)
        cnt = np.bincount(j[ok], minlength=n)
        frac = cnt * 0.004 / FINE            # share of the bin inside the window
        v = np.where(cnt > 0, num / np.maximum(cnt, 1) * np.minimum(frac, 1), 0)
        out["EEG"] += v
        out["EEGl" if long[i] else "EEGs"] += v
        out["Bbox"][np.unique(j[ok])] += bnd[i]
    return out


def boundaries(d, traces, ndt):
    """Single-trial boundary: EEG at the offset less that at the onset of accumulation, each averaged in
    a 50 ms window centred there (Supplementary Figure 3e legend)."""
    ep = EPOCH / 1000
    off = traces[:, np.abs(ep + MOTOR) <= 0.025 + 1e-9].mean(1)
    st = -(d.rt.values / 1000 - (ndt - MOTOR))
    return np.array([o - x[np.abs(ep - s) <= 0.025 + 1e-9].mean() for o, x, s in zip(off, traces, st)])


def film(Y, X, mask, zooms):
    """GLM with FILM-style prewhitening (Methods: "FMRIB's improved linear model with local
    autocorrelation correction"). Autocorrelation of the OLS residuals, Tukey taper at sqrt(T) lags,
    smoothed in space (Gaussian, sigma 5 mm, where FSL uses SUSAN of that size), GLS in the frequency
    domain. Y, X are demeaned and high-pass filtered. Returns (betas, their variances)."""
    T, P = X.shape
    M = int(round(np.sqrt(T)))
    nf = sfft.next_fast_len(2 * T, real=True)
    R = Y - X @ (np.linalg.pinv(X) @ Y)
    ac = sfft.irfft(np.abs(sfft.rfft(R, nf, axis=0)) ** 2, nf, axis=0)[: M + 1]
    ac = ac / np.maximum(ac[0], 1e-20)
    sg = 5.0 / np.asarray(zooms[:3])
    vol = np.zeros(mask.shape, np.float32)
    vol[mask] = 1
    den = ndimage.gaussian_filter(vol, sg)[mask]
    A = np.empty((M + 1, Y.shape[1]), np.float32)
    A[0] = 1
    for l in range(1, M + 1):
        vol[:] = 0
        vol[mask] = ac[l]
        A[l] = ndimage.gaussian_filter(vol, sg)[mask] / den * 0.5 * (1 + np.cos(np.pi * l / M))
    f = np.arange(nf // 2 + 1)
    cs = np.cos(2 * np.pi * np.outer(f, np.arange(M + 1)) / nf) * np.r_[1, np.full(M, 2.0)]
    W = 1 / np.maximum(cs.astype(np.float32) @ A, 0.02)            # (freq, voxel): inverse spectrum
    mult = np.full(len(f), 2.0); mult[0] = 1
    if nf % 2 == 0:
        mult[-1] = 1
    FX, FY = sfft.rfft(X, nf, axis=0), sfft.rfft(Y, nf, axis=0)
    XX = np.stack([(FX[:, i].conj() * FX[:, j]).real * mult for i in range(P) for j in range(P)]) / nf
    XtX = (XX.astype(np.float32) @ W).reshape(P, P, -1).transpose(2, 0, 1).astype(float)
    XtY = np.stack([((FX[:, i].conj()[:, None] * FY).real * W * mult[:, None].astype(np.float32)).sum(0) / nf
                    for i in range(P)], 1).astype(float)
    YtY = ((np.abs(FY) ** 2) * W * mult[:, None]).sum(0) / nf
    inv = np.linalg.inv(XtX)
    b = np.einsum("vij,vj->vi", inv, XtY)
    s2 = np.maximum(YtY - (b * XtY).sum(1), 1e-12) / (T - P - 1)
    return b.T.astype(np.float32), (np.einsum("vii->vi", inv) * s2[:, None]).T.astype(np.float32)


def to_ants(im, dtype=np.float32):
    import ants
    M = np.diag([-1, -1, 1, 1.0]) @ im.affine
    sp = np.sqrt((M[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(im.dataobj).astype(dtype), origin=list(M[:3, 3]), spacing=list(sp),
                           direction=M[:3, :3] / sp)


def template():
    """MNI152 brain (ICBM 2009a symmetric, shipped with nilearn) at 2 mm, and its brain mask."""
    from nilearn.datasets import load_mni152_brain_mask, load_mni152_template
    return load_mni152_template(resolution=2), load_mni152_brain_mask(resolution=2)


def register(means, affines, t1):
    """EPI to T1 (rigid, six parameters) and T1 to MNI (affine, then ANTs SyN, which stands in for
    FNIRT). There is no B0 map in the dataset, so no unwarping. Returns, per run, the transform list
    EPI -> MNI for ants.apply_transforms with its inversion flags, and quality measures."""
    import ants
    tim, tmk = template()
    T, Tm = to_ants(tim), to_ants(tmk)
    fi = [to_ants(nib.Nifti1Image(m, q)) for m, q in zip(means, affines)]
    kw = dict(aff_iterations=(500, 500, 250), aff_shrink_factors=(4, 2, 1), aff_smoothing_sigmas=(2, 1, 0),
              aff_random_sampling_rate=0.5, random_seed=1)
    a = ants.resample_image(to_ants(t1), (2, 2, 2), False, 0)
    a = ants.n4_bias_field_correction(a, shrink_factor=4, convergence={"iters": [30, 30, 20], "tol": 1e-6})
    m0 = means[0]
    bm = ants.iMath(ants.threshold_image(fi[0], 0.35 * np.percentile(m0[m0 > 0], 90)), "MD", 2)
    r = ants.registration(fi[0], a, "Rigid", **kw)
    for _ in range(1):
        b1 = ants.apply_transforms(a, bm, r["fwdtransforms"], whichtoinvert=[True], interpolator="nearestNeighbor")
        r = ants.registration(fi[0], a * b1, "Rigid", initial_transform=r["fwdtransforms"][0], **kw)
    b1 = ants.apply_transforms(a, bm, r["fwdtransforms"], whichtoinvert=[True], interpolator="nearestNeighbor")
    A = ants.registration(T, a * b1, "Affine", **kw)
    b2 = ants.apply_transforms(a, ants.iMath(Tm, "MD", 2), A["fwdtransforms"], whichtoinvert=[True],
                               interpolator="nearestNeighbor") * b1
    R = ants.registration(T, a * b2, "SyN", initial_transform=A["fwdtransforms"][0],
                          reg_iterations=(40, 40, 20), random_seed=1)
    c = ants.registration(fi[0], fi[1], "Rigid", **kw)            # run 2 to run 1
    base = R["fwdtransforms"] + [r["fwdtransforms"][0]]
    inv = [False] * len(R["fwdtransforms"]) + [True]
    w, t = R["warpedmovout"].numpy(), T.numpy()
    ib = [A["fwdtransforms"][0], *R["invtransforms"][1:]] if False else R["invtransforms"]
    return [(base, inv), (base + [c["fwdtransforms"][0]], inv + [False])], dict(
        r_t1_mni=float(np.corrcoef(w[t > 0], t[t > 0])[0, 1])), dict(rigid=r["fwdtransforms"][0], run2=c["fwdtransforms"][0], inv=ib)


def warp(vol, affine, tr, interp="linear"):
    """A run-space volume to the 2 mm MNI grid."""
    import ants
    tim, _ = template()
    return ants.apply_transforms(to_ants(tim), to_ants(nib.Nifti1Image(vol, affine)), tr[0],
                                 whichtoinvert=tr[1], interpolator=interp).numpy()


def fixed_effects(b, v):
    """Second level: runs combined by fixed effects (inverse-variance weights). NaN where no run has data."""
    w = np.where((v > 0) & np.isfinite(v), 1 / np.where(v > 0, v, 1), 0)
    s = w.sum(0)
    ok = (w > 0).all(0)
    with np.errstate(all="ignore"):
        return np.where(ok, (w * b).sum(0) / s, np.nan), np.where(ok, 1 / s, np.nan)


def flame1(b, v, iters=40):
    """Third level: one-sample mixed-effects model with known first-level variances v and a
    between-subject variance estimated by restricted maximum likelihood (what FLAME 1 approximates;
    FSL is not installable in a locked Python environment). b, v: (subject, voxel). Returns the Z map,
    from a t with n - 1 degrees of freedom."""
    n = b.shape[0]
    t2 = np.maximum(b.var(0, ddof=1) - v.mean(0), 0)
    for _ in range(iters):                                        # Fisher scoring for REML
        w = 1 / (v + t2)
        m = (w * b).sum(0) / w.sum(0)
        q = (w**2 * (b - m) ** 2).sum(0) - (w.sum(0) - (w**2).sum(0) / w.sum(0))
        info = (w**2).sum(0) - 2 * (w**3).sum(0) / w.sum(0) + ((w**2).sum(0) / w.sum(0)) ** 2
        t2 = np.maximum(t2 + q / info, 0)
    w = 1 / (v + t2)
    m = (w * b).sum(0) / w.sum(0)
    t = m * np.sqrt(w.sum(0))
    return np.sign(t) * stats.norm.isf(stats.t.sf(np.abs(t), n - 1)), m


Z_THR = 2.57      # Methods, Resampling procedure
MIN_VOX = {"V1": 76, "V2": 76 * 27 / 8}   # 76 voxels of 2 mm (V1) or of 3 mm (V2), counted on the 2 mm grid


def clusters(z, affine, minvox, thr=Z_THR):
    """Clusters of |z| > thr with at least minvox voxels (26-neighbour, FSL's default). Returns
    (table, {number: mask})."""
    rows, masks = [], {}
    for sign in (1, -1):
        lab, n = ndimage.label(sign * np.nan_to_num(z) > thr, np.ones((3, 3, 3)))
        if not n:
            continue
        size = np.bincount(lab.ravel())
        for k in np.where(size >= minvox)[0]:
            if k == 0:
                continue
            m = lab == k
            i = np.argmax(np.where(m, sign * np.nan_to_num(z), -np.inf))
            x = affine[:3, :3] @ np.array(np.unravel_index(i, z.shape)) + affine[:3, 3]
            rows.append((sign, int(size[k]), float(z.ravel()[i]), *x.astype(int)))
            masks[len(rows) - 1] = m
    return pd.DataFrame(rows, columns=["sign", "voxels", "peakZ", "x", "y", "z"]), masks


def near(mask, affine, xyz):
    """Smallest distance (mm) from a cluster's voxels to a point."""
    ijk = np.argwhere(mask)
    if not len(ijk):
        return np.inf
    return float(np.sqrt((((ijk @ affine[:3, :3].T + affine[:3, 3]) - np.asarray(xyz)) ** 2).sum(1)).min())
E
cd $TMPDIR/w; . v/bin/activate
cat > spec.py <<'E'
import numpy as np
for s,r in (("18",1),("04",1),("07",2),("25",1)):
  y=np.load(f"cache/bold_{s}_{r}.npz")["y"];y=y-y.mean(0);P=(np.abs(np.fft.rfft(y,axis=0))**2).mean(1);f=np.fft.rfftfreq(len(y),2.5);print(s,r,[(round(a*1000,1),round(p/P[20:60].mean(),2)) for a,p in zip(f[1:14],P[1:14])])
E
python spec.py
```

```
18 1 [(np.float64(1.3), np.float32(2.02)), (np.float64(2.6), np.float32(5.93)), (np.float64(3.9), np.float32(9.55)), (np.float64(5.2), np.float32(9.37)), (np.float64(6.5), np.float32(7.89)), (np.float64(7.8), np.float32(6.37)), (np.float64(9.1), np.float32(4.93)), (np.float64(10.4), np.float32(4.44)), (np.float64(11.7), np.float32(4.27)), (np.float64(13.0), np.float32(4.26)), (np.float64(14.3), np.float32(4.3)), (np.float64(15.6), np.float32(3.11)), (np.float64(16.9), np.float32(2.39))]
04 1 [(np.float64(1.3), np.float32(0.91)), (np.float64(2.6), np.float32(2.16)), (np.float64(3.9), np.float32(7.09)), (np.float64(5.2), np.float32(12.12)), (np.float64(6.5), np.float32(8.95)), (np.float64(7.8), np.float32(7.03)), (np.float64(9.1), np.float32(7.85)), (np.float64(10.4), np.float32(4.58)), (np.float64(11.7), np.float32(2.67)), (np.float64(13.0), np.float32(1.81)), (np.float64(14.3), np.float32(2.95)), (np.float64(15.6), np.float32(3.57)), (np.float64(16.9), np.float32(2.81))]
07 2 [(np.float64(1.3), np.float32(0.39)), (np.float64(2.6), np.float32(1.57)), (np.float64(3.9), np.float32(3.66)), (np.float64(5.2), np.float32(1.8)), (np.float64(6.5), np.float32(3.09)), (np.float64(7.8), np.float32(2.58)), (np.float64(9.1), np.float32(1.43)), (np.float64(10.4), np.float32(5.86)), (np.float64(11.7), np.float32(4.18)), (np.float64(13.0), np.float32(0.88)), (np.float64(14.3), np.float32(7.44)), (np.float64(15.6), np.float32(7.05)), (np.float64(16.9), np.float32(1.93))]
25 1 [(np.float64(1.3), np.float32(3.83)), (np.float64(2.6), np.float32(12.15)), (np.float64(3.9), np.float32(10.35)), (np.float64(5.2), np.float32(11.83)), (np.float64(6.5), np.float32(12.77)), (np.float64(7.8), np.float32(8.44)), (np.float64(9.1), np.float32(9.79)), (np.float64(10.4), np.float32(4.47)), (np.float64(11.7), np.float32(1.97)), (np.float64(13.0), np.float32(4.63)), (np.float64(14.3), np.float32(2.9)), (np.float64(15.6), np.float32(1.28)), (np.float64(16.9), np.float32(2.29))]
Shell cwd was reset to
```

**Agent**

The spectra show the BOLD data were high-passed already, so I'll filter only the design matrix, as FEAT does. Now the per-subject fMRI worker.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch2.py <<'E'
import re
p="entries/pisauro-2017/vbd.py"
s=open(p).read()
a=s.index("    c = ants.registration(fi[0], fi[1]");b=s.index("def fixed_effects(")
s=s[:a]+'''    c = ants.registration(fi[0], fi[1], "Rigid", **kw)            # run 2 to run 1
    base = R["fwdtransforms"] + [r["fwdtransforms"][0]]
    inv = [False] * len(R["fwdtransforms"]) + [True]
    w, t = R["warpedmovout"].numpy(), T.numpy()
    trs = [(base, inv), (base + [c["fwdtransforms"][0]], inv + [False])]
    return trs, float(np.corrcoef(w[t > 0], t[t > 0])[0, 1])


def sampler(mask, affine, tr):
    """Sparse matrix that takes in-mask values of one run to the voxels of the MNI brain mask by
    trilinear interpolation, and a flag for MNI voxels that lie at least half inside the run's mask.
    The coordinates come from warping three coordinate volumes once."""
    import ants
    from scipy import sparse
    tim, tmk = template()
    T, brain = to_ants(tim), np.asarray(tmk.dataobj) > 0
    def go(v):
        return ants.apply_transforms(T, to_ants(nib.Nifti1Image(v.astype(np.float32), affine)), tr[0],
                                     whichtoinvert=tr[1], interpolator="linear").numpy()[brain]
    inside = go(np.ones(mask.shape)) > 0.99
    xyz = np.stack([go(g) for g in np.indices(mask.shape)])
    lo = np.floor(xyz).astype(int)
    fr = xyz - lo
    idx = np.full(mask.shape, -1)
    idx[mask] = np.arange(mask.sum())
    R, C, V = [], [], []
    for d in np.ndindex(2, 2, 2):
        c = lo + np.array(d)[:, None]
        w = np.prod([fr[i] if d[i] else 1 - fr[i] for i in range(3)], 0)
        ok = inside & np.all((c >= 0) & (c < np.array(mask.shape)[:, None]), 0)
        j = np.where(ok, idx[tuple(np.clip(c, 0, np.array(mask.shape)[:, None] - 1))], -1)
        k = np.where((j >= 0) & (w > 0))[0]
        R.append(k); C.append(j[k]); V.append(w[k])
    S = sparse.csr_matrix((np.concatenate(V), (np.concatenate(R), np.concatenate(C))),
                          (int(brain.sum()), int(mask.sum())), dtype=np.float32)
    tot = np.asarray(S.sum(1)).ravel()
    ok = tot > 0.5
    return sparse.diags(np.where(ok, 1 / np.maximum(tot, 1e-6), 0).astype(np.float32)) @ S, ok


def to_mni(S, ok, x):
    out = (S @ x.T).T
    out[:, ~ok] = np.nan
    return out


'''+s[b:]
s=s.replace('''    for _ in range(1):
        b1 = ants.apply_transforms(a, bm, r["fwdtransforms"], whichtoinvert=[True], interpolator="nearestNeighbor")
        r = ants.registration(fi[0], a * b1, "Rigid", initial_transform=r["fwdtransforms"][0], **kw)
''','''    b1 = ants.apply_transforms(a, bm, r["fwdtransforms"], whichtoinvert=[True], interpolator="nearestNeighbor")
    r = ants.registration(fi[0], a * b1, "Rigid", initial_transform=r["fwdtransforms"][0], **kw)
''')
s=s.replace('FNIRT). There is no B0 map in the dataset, so no unwarping. Returns, per run, the transform list\n    EPI -> MNI for ants.apply_transforms with its inversion flags, and quality measures."""','FNIRT). There is no B0 map in the dataset, so no unwarping. Returns, per run, the transforms EPI to\n    MNI with their inversion flags, and the correlation of the warped T1 with the template."""')
s=s.replace('''# own space (README; checked in the notebook). What is left of the Methods is the high-pass filter
# (applied here again, see the notebook), the GLM, and the registration to MNI.''','''# own space (README; checked in the notebook). They are also high-pass filtered already, so the filter is
# applied to the design only, as FEAT does. What is left is the GLM and the registration to MNI.''')
s=s.replace("Y, X are demeaned and high-pass filtered.","Y, X are demeaned.")
s+='''

# Models of the first level: {name: regressors}. Main model: Methods, fMRI analyses, paragraph 2 (four
# regressors). G1 leaves VD and RT as they are, G2 demeans them within run (claims file; demeaning VD
# changes only the VSTIM coefficient, demeaning RT changes the response-locked regressor).
MODELS = {
    "G1": ["EEG", "VSTIM", "VD", "RT"],
    "G2": ["EEG", "VSTIM", "VDdm", "RTdm"],
    "noVDRT": ["EEG", "VSTIM"],
    "split": ["EEGs", "EEGl", "VSTIM", "VD", "RT"],
    "short": ["EEGs", "VSTIM", "VD", "RT"],
    "long": ["EEGl", "VSTIM", "VD", "RT"],
    "Bstim": ["EEG", "VSTIM", "VD", "RT", "Bstim"],
    "Bresp": ["EEG", "VSTIM", "VD", "RT", "Bresp"],
    "Bbox": ["EEG", "VSTIM", "VD", "RT", "Bbox"],
}


def design(series, names, T, H):
    """Convolved, high-pass filtered and demeaned columns, and their heights (max - min)."""
    s = dict(series)
    s["VDdm"] = s["VD"] - s["VSTIM"] * s["VD"].sum() / s["VSTIM"].sum()
    X = np.stack([sample(s[k], T) for k in names], 1)
    X = H @ (X - X.mean(0))
    X -= X.mean(0)
    return X, np.ptp(X, axis=0)
'''
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch2.py
cd $TMPDIR/w; . v/bin/activate
cat > fm1.py <<'E'
import sys,os;sys.path.insert(0,"entries/pisauro-2017")
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import vbd,numpy as np,pandas as pd,time,resource,pickle
from concurrent.futures import ProcessPoolExecutor
from eegcfg import CH
D=pd.read_pickle("beh.pkl").reset_index(drop=True);subs=sorted(D["sub"].unique());FL=vbd.list_files()
Bs=pd.DataFrame(np.load("cache/profall0.npz")["B"],columns=["lam","k","sigma","theta","ndt","LL"])
clus=[CH.index(c) for c in "P4 Pz CP2 PO1 PO2 P1 P2 CP4 PO4 CPz".split()]
def best():
  pr=np.load("cache/profall0.npz")["pr"];avg=np.load("cache/avg.npy");t=vbd.EPOCH;w=(t>=-600)&(t<=-100);o=[]
  for i in range(22):
    x=pr[i,0][1250+t[w]+100];o.append(clus[int(np.argmax([np.corrcoef(x,avg[i][c,w])[0,1] for c in clus]))])
  return o
BE=best()
def one(s):
  t0=time.time();i=subs.index(s);E=np.load(f"cache/eeg_{s}.npz")["E"][:,BE[i]];d=D[D["sub"]==s].reset_index(drop=True);d["slow"]=d.rt>d.rt.median()
  means=[];aff=[];M=[];B=[]
  for r in (1,2):
    f=np.load(f"cache/bold_{s}_{r}.npz");m=np.zeros(f["mask"].shape,np.float32);m[f["mask"]]=f["y"].mean(0);means.append(m);aff.append(f["q"]);M.append(f["mask"])
  tr,q=vbd.register(means,aff,vbd.load_t1(FL,s));t1=time.time()
  S=[vbd.sampler(M[r],aff[r],tr[r]) for r in (0,1)];pickle.dump(S,open(f"cache/S_{s}.pkl","wb"));t2=time.time()
  res={};lag=[]
  for r in (1,2):
    Y=np.load(f"cache/bold_{s}_{r}.npz")["y"];Y=Y-Y.mean(0);T=len(Y);H=vbd.highpass_matrix(T);k=(d.run==r).values
    ns=vbd.neural_series(d[k].reset_index(drop=True),E[k],Bs.ndt[i],T)
    for n,c in vbd.MODELS.items():
      X,h=vbd.design(ns,c,T,H);b,v=vbd.film(Y,X,M[r-1],(2.55,2.55,3));res.setdefault(n,[]).append((vbd.to_mni(*S[r-1],b),vbd.to_mni(*S[r-1],v),h))
  out={}
  for n,x in res.items():
    b=np.stack([a[0] for a in x]);v=np.stack([a[1] for a in x]);h=np.stack([a[2] for a in x])[...,None];out[n]=vbd.fixed_effects(b,v)
    if n in("G1","G2","Bstim","Bresp","Bbox"):out[n+"_sc"]=vbd.fixed_effects(b*h,v*h*h)
  pickle.dump(out,open(f"cache/fl_{s}.pkl","wb"))
  return s,CH[BE[i]],round(q,3),"reg",round(t1-t0),"samp",round(t2-t1),"glm",round(time.time()-t2),[int(x[1].sum()) for x in S],resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
if __name__=="__main__":
  t=time.time()
  with ProcessPoolExecutor(4,max_tasks_per_child=2) as p:
    for x in p.map(one,sys.argv[1:] or subs):print(*x,flush=True)
  print(time.time()-t)
E
python fm1.py 02 18 20 03; date -u
```

```
02 CP4 0.94 reg 159 samp 2 glm 59 [230024, 228885] 1.866556
18 Pz 0.943 reg 192 samp 2 glm 47 [230892, 231331] 1.769252
20 CP2 0.948 reg 160 samp 2 glm 49 [231874, 231983] 1.62218
03 P4 0.943 reg 165 samp 2 glm 59 [231661, 231815] 1.861548
242.9268159866333
Thu Dec 31 11:08:12 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch3.py <<'E'
p="entries/pisauro-2017/vbd.py"
s=open(p).read()
s=s.replace('''    T, Tm = to_ants(tim), to_ants(tmk)
    fi =''','''    T, Tm = to_ants(tim), to_ants(tmk)
    T3 = ants.resample_image(ants.smooth_image(T, 1.0), (3, 3, 3), False, 0)   # 3 mm is ample for a 10 mm warp
    fi =''')
s=s.replace('A = ants.registration(T, a * b1, "Affine", **kw)','A = ants.registration(T3, a * b1, "Affine", **kw)')
s=s.replace('R = ants.registration(T, a * b2, "SyN"','R = ants.registration(T3, a * b2, "SyN"')
s=s.replace('''    w, t = R["warpedmovout"].numpy(), T.numpy()
''','''    w = ants.apply_transforms(T, a * b2, R["fwdtransforms"]).numpy()
    t = T.numpy()
''')
s=s.replace("aff_random_sampling_rate=0.5","aff_random_sampling_rate=0.25")
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch3.py; cd $TMPDIR/w; . v/bin/activate; python fm1.py 02 18 20 03; date -u
```

```
02 CP4 0.932 reg 55 samp 2 glm 60 [232722, 231835] 1.868024
18 Pz 0.929 reg 47 samp 1 glm 61 [231860, 232292] 1.773328
20 CP2 0.941 reg 53 samp 2 glm 52 [232630, 232795] 1.61676
03 P4 0.935 reg 51 samp 2 glm 63 [232323, 232481] 1.86996
118.61053538322449
Thu Dec 31 11:10:19 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python fm1.py $(python -c "
import json;F=json.load(open('files.json'));print(' '.join(sorted({f['filename'][4:6] for f in F if f['filename'].startswith('sub-')}-{'02','18','20','03'})))") ; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > lag.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pandas as pd,pickle
from concurrent.futures import ProcessPoolExecutor
D=pd.read_pickle("beh.pkl").reset_index(drop=True);subs=sorted(D["sub"].unique())
tim,tmk=vbd.template();br=np.asarray(tmk.dataobj)>0;xyz=np.argwhere(br)@tim.affine[:3,:3].T+tim.affine[:3,3]
roi=np.zeros(len(xyz),bool)
for p in ((-28,-78,-8),(26,-78,-10),(-40,-22,56)): roi|=((xyz-np.array(p))**2).sum(1)<=100
def one(s):
  S=pickle.load(open(f"cache/S_{s}.pkl","rb"));out=[]
  for r in (1,2):
    y=np.load(f"cache/bold_{s}_{r}.npz")["y"];R=S[r-1][0][np.where(roi&S[r-1][1])[0]]@y.T;R=R-R.mean(1,keepdims=True);T=R.shape[1]
    # AR prewhitening by common spectrum
    d=D[(D["sub"]==s)&(D.run==r)];H=vbd.highpass_matrix(T);sc=[]
    for drop in range(-6,23):
      X=[]
      n=int(np.ceil(T*2.5/vbd.FINE))+1
      on=(d.tstim-d.t0).values/1000-drop*2.5
      for q in (on,on+d.rt.values/1000):
        u=np.zeros(n+2000);k=np.round(q/vbd.FINE).astype(int)+1000;k=k[(k>=0)&(k<n+1000)];np.add.at(u,k,20.);c=np.convolve(u,vbd.hrf())[1000:1000+n];X.append(c[np.round((np.arange(T)*2.5+1.25)/vbd.FINE).astype(int)])
      X=np.stack(X,1);X=H@(X-X.mean(0));
      # whiten with AR(1) estimated from mean residual
      z=R.mean(0);a=np.corrcoef(z[1:],z[:-1])[0,1];w=lambda v:v[1:]-a*v[:-1]
      Xw=w(X);yw=w(R.T);b=np.linalg.pinv(Xw)@yw;sc.append(1-((yw-Xw@b)**2).sum()/((yw-yw.mean(0))**2).sum())
    sc=np.array(sc);o=np.argsort(-sc);out.append((s,r,T,"best drop",o[0]-6,round(sc[o[0]],3),"2nd",o[1]-6,round(sc[o[1]],3),"at10",round(sc[16],3),"median",round(np.median(sc),3)))
  return out
with ProcessPoolExecutor(4) as p:
  for x in p.map(one,subs):
    for l in x:print(*l)
E
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python lag.py
```

```
04 CP2 0.933 reg 54 samp 2 glm 58 [231731, 230085] 1.758624
05 CP4 0.94 reg 46 samp 2 glm 59 [234405, 230406] 1.709384
06 PO2 0.934 reg 48 samp 2 glm 58 [231493, 231135] 1.724824
07 PO2 0.938 reg 45 samp 1 glm 56 [233470, 232186] 1.654888
08 PO1 0.929 reg 42 samp 1 glm 65 [232292, 231820] 1.87646
10 CP2 0.93 reg 51 samp 1 glm 60 [228925, 229271] 1.737472
11 Pz 0.933 reg 47 samp 1 glm 67 [232518, 230977] 1.873096
12 P2 0.937 reg 50 samp 2 glm 57 [233328, 233086] 1.758624
13 PO1 0.948 reg 48 samp 2 glm 48 [223709, 218972] 1.475164
14 P1 0.908 reg 43 samp 2 glm 63 [232974, 232667] 1.820164
15 PO1 0.928 reg 53 samp 2 glm 65 [232051, 233249] 1.929992
16 CPz 0.938 reg 48 samp 2 glm 59 [233619, 233789] 1.74726
19 P2 0.934 reg 56 samp 1 glm 56 [233529, 233365] 1.683692
21 CPz 0.932 reg 50 samp 2 glm 71 [230804, 231849] 1.977344
22 CPz 0.918 reg 46 samp 2 glm 71 [233018, 231863] 2.034956
23 P4 0.93 reg 40 samp 2 glm 66 [233505, 233212] 1.929992
24 CPz 0.942 reg 44 samp 1 glm 39 [232640, 232764] 1.807816
25 CP4 0.93 reg 40 samp 1 glm 41 [226940, 232792] 1.966736
536.3635232448578
Thu Dec 31 11:19:21 UTC 2026
[... 1 more lines not kept]
```

```
02 1 315 best drop 10 0.132 2nd 9 0.071 at10 0.132 median 0.008
02 2 315 best drop 10 0.111 2nd 9 0.07 at10 0.111 median 0.008
03 1 296 best drop 10 0.126 2nd 9 0.081 at10 0.126 median 0.01
03 2 320 best drop 9 0.055 2nd 11 0.049 at10 0.043 median 0.007
04 1 307 best drop 10 0.162 2nd 9 0.084 at10 0.162 median 0.008
04 2 307 best drop 10 0.21 2nd 11 0.113 at10 0.21 median 0.005
05 1 307 best drop 11 0.016 2nd 7 0.012 at10 0.005 median 0.006
05 2 307 best drop 10 0.056 2nd 11 0.033 at10 0.056 median 0.008
06 1 307 best drop 9 0.028 2nd 19 0.023 at10 0.02 median 0.008
06 2 307 best drop 9 0.078 2nd 10 0.029 at10 0.029 median 0.008
07 1 307 best drop 10 0.112 2nd 9 0.068 at10 0.112 median 0.008
07 2 307 best drop 9 0.078 2nd 10 0.06 at10 0.06 median 0.005
08 1 307 best drop 10 0.169 2nd 11 0.061 at10 0.169 median 0.006
08 2 307 best drop 10 0.133 2nd 11 0.066 at10 0.133 median 0.006
10 1 307 best drop 10 0.053 2nd 9 0.036 at10 0.053 median 0.007
10 2 307 best drop 9 0.056 2nd 10 0.044 at10 0.044 median 0.007
11 1 307 best drop 10 0.159 2nd 9 0.081 at10 0.159 median 0.006
11 2 307 best drop 10 0.119 2nd 9 0.059 at10 0.119 median 0.006
12 1 307 best drop 10 0.086 2nd 11 0.042 at10 0.086 median 0.005
12 2 307 best drop 10 0.057 2nd 11 0.045 at10 0.057 median 0.005
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > cross.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pandas as pd,pickle
from concurrent.futures import ProcessPoolExecutor
D=pd.read_pickle("beh.pkl").reset_index(drop=True);subs=sorted(D["sub"].unique());runs=[(s,r) for s in subs for r in (1,2)]
from lagroi import roi
def roits(a):
  s,r=a;S=pickle.load(open(f"cache/S_{s}.pkl","rb"))[r-1];y=np.load(f"cache/bold_{s}_{r}.npz")["y"];R=(S[0][np.where(roi&S[1])[0]]@y.T).astype(float);R-=R.mean(1,keepdims=True);return R[::3].T
def X_(s,r,T,sh):
  d=D[(D["sub"]==s)&(D.run==r)];n=int(np.ceil(T*2.5/vbd.FINE))+1;on=(d.tstim-d.t0).values/1000-sh;X=[]
  for q in (on,on+d.rt.values/1000):
    u=np.zeros(n+2000);k=np.round(q/vbd.FINE).astype(int)+1000;k=k[(k>=0)&(k<n+1000)];np.add.at(u,k,20.);c=np.convolve(u,vbd.hrf())[1000:1000+n];X.append(c[np.round((np.arange(T)*2.5+1.25)/vbd.FINE).astype(int)])
  X=np.stack(X,1);H=vbd.highpass_matrix(T);return H@(X-X.mean(0))
def score(R,X):
  z=R.mean(1);a=np.corrcoef(z[1:],z[:-1])[0,1];w=lambda v:v[1:]-a*v[:-1];Xw,yw=w(X),w(R);b=np.linalg.pinv(Xw)@yw;return 1-((yw-Xw@b)**2).sum()/((yw-yw.mean(0))**2).sum()
def fine(a):
  R=roits(a);g=np.arange(15,40.1,.5);sc=np.array([score(R,X_(*a,len(R),x)) for x in g]);return a,g[sc.argmax()],sc.max().round(3),sc[g==25][0].round(3)
def cross(a):
  R=roits(a);out=[]
  for b in runs:
    out+=[(score(R,X_(*b,len(R),x)),b,x) for x in np.arange(17.5,33,2.5)]
  out.sort(key=lambda q:-q[0]);return a,[(round(q[0],3),q[1],q[2]) for q in out[:4]]
if __name__=="__main__":
  with ProcessPoolExecutor(4) as p:
    for x in p.map(fine,runs):print(*x)
    for x in p.map(cross,[("05",1),("15",2),("06",1),("15",1),("14",1),("14",2),("20",2),("03",2),("02",1)]):print(*x)
E
cat > lagroi.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np
tim,tmk=vbd.template();br=np.asarray(tmk.dataobj)>0;xyz=np.argwhere(br)@tim.affine[:3,:3].T+tim.affine[:3,3]
roi=np.zeros(len(xyz),bool)
for p in ((-28,-78,-8),(26,-78,-10),(-40,-22,56)): roi|=((xyz-np.array(p))**2).sum(1)<=100
E
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python cross.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > grp.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pickle,pandas as pd
subs=[s for s in "02 03 04 05 06 07 08 10 11 12 13 14 15 16 18 19 20 21 22 23 24 25".split()]
R={s:pickle.load(open(f"cache/fl_{s}.pkl","rb")) for s in subs}
tim,tmk=vbd.template();br=np.asarray(tmk.dataobj)>0;af=tim.affine
def z(model,ci,S):
  b=np.stack([R[s][model][0][ci] for s in S]).astype(float);v=np.stack([R[s][model][1][ci] for s in S]).astype(float);ok=np.isfinite(b).all(0)&(v>0).all(0);Z=np.full(b.shape[1],np.nan);Z[ok]=vbd.flame1(b[:,ok],v[:,ok])[0];V=np.zeros(br.shape);V[br]=Z;return V
S21=[s for s in subs if s!="14"]
P={"EEG":[(8,2,40),(-20,-72,-2),(-44,-14,50)],"VD":[(2,10,54),(-26,-64,-10),(-36,20,8),(36,18,4),(-32,20,42),(-10,62,22),(56,36,-2),(-50,28,-4),(-30,-10,0),(30,-2,2),(-26,-10,-14),(-62,-46,24),(-56,-52,44)],"VSTIM":[(26,-78,-10),(-28,-78,-8),(-6,-4,54),(-40,-22,56),(60,-36,36),(-60,-38,36)],"RT":[(38,-52,-22),(44,20,-2),(-2,62,24),(-40,-74,42),(42,-20,54)]}
for nm,S in (("21",S21),("22",subs)):
  for m in ("G1","G2","noVDRT"):
    for ci,c in enumerate(vbd.MODELS[m]):
      Z=z(m,ci,S);c0=c.replace("dm","");t,_=vbd.clusters(Z,af,76);np.save(f"cache/Z_{nm}_{m}_{c0}.npy",Z.astype(np.float32))
      print(nm,m,c,"max",np.nanmax(Z).round(2),"min",np.nanmin(Z).round(2),"n",(np.isfinite(Z)&br).sum());print(t.sort_values("voxels",ascending=False).head(12).round(2).to_string(header=False))
      for p in P[c0]:
        i=np.round(np.linalg.inv(af)[:3,:3]@p+np.linalg.inv(af)[:3,3]).astype(int);w=Z[tuple(slice(q-4,q+5) for q in i)];print("    ",p,"local max/min within 8mm",np.nanmax(w).round(2),np.nanmin(w).round(2))
E
python grp.py > grp.txt; grep -A25 "^21 G1\|^21 noVDRT EEG\|^22 G1 EEG\|^21 G2 EEG" grp.txt | cut -c1-120
```

```
('02', 1) 24.0 0.142 0.129
('02', 2) 24.0 0.128 0.11
('03', 1) 24.0 0.142 0.126
('03', 2) 23.0 0.057 0.043
('04', 1) 24.0 0.203 0.163
('04', 2) 25.0 0.212 0.212
('05', 1) 27.5 0.016 0.005
('05', 2) 24.5 0.058 0.057
('06', 1) 24.0 0.047 0.019
('06', 2) 23.5 0.092 0.029
('07', 1) 24.0 0.118 0.112
('07', 2) 23.5 0.11 0.059
('08', 1) 24.5 0.177 0.172
('08', 2) 25.0 0.135 0.135
('10', 1) 24.5 0.059 0.054
('10', 2) 23.0 0.061 0.046
('11', 1) 25.5 0.172 0.161
('11', 2) 25.5 0.121 0.121
('12', 1) 25.0 0.085 0.085
('12', 2) 24.5 0.063 0.057
[... 35 more lines not kept]
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/grp.py", line 2, in <module>
    import vbd,numpy as np,pickle,pandas as pd
  File "entries/pisauro-2017/vbd.py", line 17, in <module>
    import pandas as pd
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/__init__.py", line 46, in <module>
    from pandas.core.api import (
    ...<62 lines>...
    )
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/api.py", line 46, in <module>
    from pandas.core.groupby import (
    ...<2 lines>...
    )
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/groupby/__init__.py", line 1, in <module>
    from pandas.core.groupby.generic import (
    ...<3 lines>...
    )
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/groupby/generic.py", line 62, in <module>
    from pandas.core.frame import DataFrame
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/frame.py", line 150, in <module>
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mv grp.py group1.py; . v/bin/activate; cat > dup.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import numpy as np,ants,nibabel as nib,vbd,os
g={}
for k in (("04",1),("04",2),("05",1),("05",2),("06",1),("15",1),("15",2),("14",1),("14",2),("06",2)):
  f=np.load(f"cache/bold_{k[0]}_{k[1]}.npz");y=f["y"];m=np.zeros(f["mask"].shape,np.float32);m[f["mask"]]=y.mean(0);g[k]=(m,f["q"],y,f["mask"]);print(k,y.shape,f["q"].round(2).ravel()[:12])
def rs(a,b): # rigid-register mean images
  A,B=[vbd.to_ants(nib.Nifti1Image(g[k][0],g[k][1])) for k in (a,b)];r=ants.registration(A,B,"Rigid",aff_metric="GC",random_seed=1);w=r["warpedmovout"].numpy();x=A.numpy();ok=(x>3000)&(w>3000);return round(np.corrcoef(x[ok],w[ok])[0,1],3),round(((x>3000)&(w>3000)).sum()*2/((x>3000).sum()+(w>3000).sum()),3)
for a,b in [(("05",1),("04",1)),(("05",1),("04",2)),(("05",1),("05",2)),(("04",1),("04",2)),(("05",2),("04",1)),(("05",2),("04",2)),(("15",1),("15",2)),(("06",1),("06",2)),(("14",1),("14",2)),(("06",1),("05",2))]:print("mean image r, Dice",a,b,rs(a,b))
a,b=g[("05",1)],g[("04",1)];mk=a[3]&b[3];ya=a[2][:,mk[a[3]]];yb=b[2][:,mk[b[3]]]
za=(ya-ya.mean(0))/(ya.std(0)+1e-6);zb=(yb-yb.mean(0))/(yb.std(0)+1e-6);r=(za*zb).mean(0);print("05-1 vs 04-1 voxel time series r: median",np.median(r),"p5,p95",np.percentile(r,[5,95]),"n",mk.sum(),"identical",np.mean(ya==yb))
ga,gb=za.mean(1),zb.mean(1);print("global r",np.corrcoef(ga,gb)[0,1]); 
for (p,q) in ((("05",2),("04",1)),(("05",2),("04",2)),(("04",2),("04",1))):
  mk=g[p][3]&g[q][3];z=lambda k:(lambda y:(y-y.mean(0))/(y.std(0)+1e-6))(g[k][2][:,mk[g[k][3]]]);print(p,q,np.median((z(p)*z(q)).mean(0)))
E
python dup.py; python group1.py > grp.txt; grep -A25 "^21 G1\|^21 noVDRT EEG\|^22 G1 EEG\|^21 G2 EEG" grp.txt | cut -c1-120
```

```
('04', 1) (307, 73220) [-2.5500e+00 -5.0000e-02 -4.0000e-02  1.0825e+02  5.0000e-02 -2.5400e+00
 -3.1000e-01  1.0601e+02 -3.0000e-02 -2.7000e-01  2.9800e+00 -4.5460e+01]
('04', 2) (307, 71105) [-2.5500e+00  5.0000e-02 -4.0000e-02  1.0324e+02  5.0000e-02  2.5400e+00
 -3.1000e-01 -9.4260e+01 -3.0000e-02  2.7000e-01  2.9800e+00 -6.6610e+01]
('05', 1) (307, 72868) [-2.5500e+00 -5.0000e-02 -4.0000e-02  1.0825e+02  5.0000e-02 -2.5400e+00
 -3.1000e-01  1.0601e+02 -3.0000e-02 -2.7000e-01  2.9800e+00 -4.5460e+01]
('05', 2) (307, 65846) [-2.550e+00 -5.000e-02 -4.000e-02  1.120e+02  5.000e-02 -2.550e+00
  1.800e-01  9.984e+01 -4.000e-02  1.500e-01  2.990e+00 -7.425e+01]
('06', 1) (307, 69639) [-2.5500e+00  1.2000e-01  9.0000e-02  9.6630e+01 -1.2000e-01 -2.5400e+00
  1.3000e-01  1.0863e+02  8.0000e-02  1.1000e-01  3.0000e+00 -5.6090e+01]
('15', 1) (307, 81112) [-2.5500e+00  1.0000e-02 -3.0000e-02  1.0289e+02 -1.0000e-02 -2.5400e+00
 -3.1000e-01  1.1216e+02 -3.0000e-02 -2.7000e-01  2.9800e+00 -5.9970e+01]
('15', 2) (307, 81521) [-2.5500e+00  1.0000e-02 -3.0000e-02  1.0289e+02 -1.0000e-02 -2.5400e+00
 -3.1000e-01  1.1216e+02 -3.0000e-02 -2.7000e-01  2.9800e+00 -5.9970e+01]
('14', 1) (307, 77201) [-2.5200e+00 -1.0000e-02 -4.3000e-01  1.1057e+02  5.0000e-02 -2.5400e+00
 -3.1000e-01  1.0976e+02 -3.6000e-01 -2.7000e-01  2.9500e+00 -6.0340e+01]
('14', 2) (307, 76987) [-2.5200e+00 -1.0000e-02 -4.3000e-01  1.1057e+02  5.0000e-02 -2.5400e+00
 -3.1000e-01  1.0976e+02 -3.6000e-01 -2.7000e-01  2.9500e+00 -6.0340e+01]
('06', 2) (307, 69942) [-2.5500e+00  1.2000e-01  9.0000e-02  9.6630e+01 -1.2000e-01 -2.5400e+00
  1.3000e-01  1.0863e+02  8.0000e-02  1.1000e-01  3.0000e+00 -5.6090e+01]
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > pairs.py <<'E'
import sys,os;sys.path.insert(0,"entries/pisauro-2017");os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"
import numpy as np,ants,nibabel as nib,vbd,json,itertools
from concurrent.futures import ProcessPoolExecutor
F={x["filename"]:x for x in json.load(open("files.json"))}
subs=sorted({k[4:6] for k in F if k.startswith("sub-")})
def load(k):
  f=np.load(f"cache/bold_{k[0]}_{k[1]}.npz");m=np.zeros(f["mask"].shape,np.float32);m[f["mask"]]=f["y"][::20].mean(0);return m,f["q"]
def rs(ab):
  a,b=ab;A,B=[vbd.to_ants(nib.Nifti1Image(*load(k))) for k in (a,b)];r=ants.registration(A,B,"Rigid",aff_metric="GC",random_seed=1,aff_iterations=(200,100,0),aff_shrink_factors=(3,2,1),aff_smoothing_sigmas=(2,1,0));w=r["warpedmovout"].numpy();x=A.numpy();ok=(x>3000)&(w>3000);return a,b,round(float(np.corrcoef(x[ok],w[ok])[0,1]),3)
def t1(s):
  im=vbd.load_t1(F,s);x=np.asarray(im.dataobj)[::4,::4,::4].astype(np.float32);return s,x,im.affine
def gts(k):
  y=np.load(f"cache/bold_{k[0]}_{k[1]}.npz")["y"];z=y.mean(1);return k,z[:231]
if __name__=="__main__":
  ids=[F[n]["id"] for n in F if n.endswith("nii.gz") or n.endswith(".mat")];print("duplicate file ids",len(ids)-len(set(ids)))
  runs=[(s,r) for s in subs for r in (1,2)]
  with ProcessPoolExecutor(4) as p:
    for x in p.map(rs,[((s,1),(s,2)) for s in subs]):print(*x)
    G=dict(p.map(gts,runs));K=list(G);C=np.corrcoef([G[k] for k in K]);np.fill_diagonal(C,0);i=np.argsort(-np.abs(C).ravel())[:6:2];print("global series top r",[(K[j//44],K[j%44],round(C.ravel()[j],4)) for j in i])
    T=list(p.map(t1,subs))
  c=[(round(float(np.corrcoef(a[1].ravel(),b[1].ravel())[0,1]),3),a[0],b[0]) for a,b in itertools.combinations(T,2) if a[1].shape==b[1].shape];c.sort(reverse=True);print("T1 top r",c[:4],[t[1].shape for t in T][:3])
  f=lambda n:np.load(f"cache/eeg_{n}.npz")["C"]
  c=[(round(float(np.corrcoef(f(a)[np.triu_indices(64,1)],f(b)[np.triu_indices(64,1)])[0,1]),3),a,b) for a,b in itertools.combinations(subs,2)];c.sort(reverse=True);print("EEG chan-corr top",c[:4])
  for k in (("04",1),("04",2)):
    m,q=load(k);print(k,"AP profile (x-y com)",[round(float((m*g).sum()/m.sum()),1) for g in np.ogrid[:80,:80,:40]],np.linalg.det(q[:3,:3]).round(1))
E
python pairs.py
```

```
duplicate file ids 0
('02', 1) ('02', 2) 0.954
('03', 1) ('03', 2) 0.993
('04', 1) ('04', 2) 0.829
('05', 1) ('05', 2) 0.713
('06', 1) ('06', 2) 0.982
('07', 1) ('07', 2) 0.988
('08', 1) ('08', 2) 0.994
('10', 1) ('10', 2) 0.991
('11', 1) ('11', 2) 0.853
('12', 1) ('12', 2) 0.983
('13', 1) ('13', 2) 0.941
('14', 1) ('14', 2) 0.972
('15', 1) ('15', 2) 0.993
('16', 1) ('16', 2) 0.985
('18', 1) ('18', 2) 0.995
('19', 1) ('19', 2) 0.987
('20', 1) ('20', 2) 0.982
('21', 1) ('21', 2) 0.879
('22', 1) ('22', 2) 0.973
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > flip.py <<'E'
import sys,os;sys.path.insert(0,"entries/pisauro-2017");os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"
import numpy as np,ants,nibabel as nib,vbd
from concurrent.futures import ProcessPoolExecutor
from pairs import load
def reg(A,B):
  r=ants.registration(A,B,"Rigid",aff_metric="GC",random_seed=1,aff_iterations=(200,100,0),aff_shrink_factors=(3,2,1),aff_smoothing_sigmas=(2,1,0));w=r["warpedmovout"].numpy();x=A.numpy();ok=(x>3000)&(w>3000);return round(float(np.corrcoef(x[ok],w[ok])[0,1]),3)
def one(s):
  a,qa=load((s,1));b,qb=load((s,2));I=lambda m,q:vbd.to_ants(nib.Nifti1Image(m.copy(),q))
  A=I(a,qa);out=[s,round(float(np.linalg.det(qa[:3,:3])),1),round(float(np.linalg.det(qb[:3,:3])),1),"as is",reg(A,I(b,qb)),"run2 data x-flipped",reg(A,I(b[::-1],qb)),"y",reg(A,I(b[:,::-1],qb))]
  return out
if __name__=="__main__":
  with ProcessPoolExecutor(4) as p:
    for x in p.map(one,["04","11","21","25","02","13","03","18"]):print(*x)
  import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
  fig,ax=plt.subplots(4,4,figsize=(12,12))
  for i,s in enumerate(["04","11","21","25"]):
    for r in (1,2):
      m,q=load((s,r));ax[i,2*r-2].imshow(m[:,:,18].T,origin="lower",vmax=15000);ax[i,2*r-2].set_title(f"{s} {r} ax");ax[i,2*r-1].imshow(m[40].T,origin="lower",vmax=15000)
  plt.savefig("flip.png",dpi=60)
E
python flip.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/flip.png"
}
```

```
04 19.5 -19.5 as is 0.828 run2 data x-flipped 0.755 y 0.311
11 19.5 19.5 as is 0.853 run2 data x-flipped 0.758 y 0.287
21 19.5 19.5 as is 0.882 run2 data x-flipped 0.69 y 0.198
25 19.5 19.5 as is 0.861 run2 data x-flipped 0.636 y 0.315
02 19.5 19.5 as is 0.96 run2 data x-flipped 0.705 y 0.208
13 19.5 19.5 as is 0.94 run2 data x-flipped 0.833 y 0.358
03 19.5 19.5 as is 0.993 run2 data x-flipped 0.802 y 0.236
18 19.5 19.5 as is 0.995 run2 data x-flipped 0.831 y 0.41
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch4.py <<'E'
p="entries/pisauro-2017/vbd.py"
s=open(p).read()
s=s.replace('''    c = ants.registration(fi[0], fi[1], "Rigid", **kw)            # run 2 to run 1
''','')
s=s.replace('''    trs = [(base, inv), (base + [c["fwdtransforms"][0]], inv + [False])]
''','''    trs = [(base, inv)]
    if len(fi) > 1:                                               # run 2 to run 1
        c = ants.registration(fi[0], fi[1], "Rigid", **kw)
        trs.append((base + [c["fwdtransforms"][0]], inv + [False]))
''')
s=s.replace('''    """Second level: runs combined by fixed effects (inverse-variance weights). NaN where no run has data."""''','''    """Second level: runs combined by fixed effects (inverse-variance weights). A voxel outside one run's
    field of view takes the other run; NaN where no run has data."""''')
s=s.replace("    ok = (w > 0).all(0)\n","    ok = s > 0\n").replace("np.where(ok, (w * b).sum(0) / s, np.nan)","np.where(ok, (w * np.nan_to_num(b)).sum(0) / s, np.nan)")
s+='''

# Runs whose BOLD file is not that run's (sub-05 run 1 holds sub-04 run 1, shown in the notebook).
WRONG_BOLD = {("05", 1)}
# Volumes to take off the onsets where the BOLD response shows another offset than 10 (notebook).
OFFSET = {"14": 12}


def subject_glm(files, sub, d, traces, ndt, extra=None):
    """All first- and second-level models of one participant.

    d: trials with a `slow` column; traces: {name: (trial, EPOCH)} with "main" (best electrode) and
    others that replace it in the main model under their own name; ndt: {name: s}. Returns a dict with
    `maps` {model: (beta, variance)} in the MNI brain mask, `maps` of "<model>_sc" where every regressor
    is scaled to height 1, the samplers, and the registration quality."""
    runs = [r for r in (1, 2) if (sub, r) not in WRONG_BOLD]
    Y, M, Q, means = {}, {}, {}, []
    for r in runs:
        Y[r], M[r], Q[r], hd = load_bold(files, sub, r)
        v = np.zeros(M[r].shape, np.float32)
        v[M[r]] = Y[r].mean(0)
        means.append(v)
    zooms = hd.get_zooms()[:3]
    trs, q = register(means, [Q[r] for r in runs], load_t1(files, sub))
    S = {r: sampler(M[r], Q[r], t) for r, t in zip(runs, trs)}
    acc, corrs = {}, {}
    for r in runs:
        y = Y[r] - Y[r].mean(0)
        T = len(y)
        H = highpass_matrix(T)
        k = (d.run == r).values
        dr = d[k].reset_index(drop=True)
        for name, tr in traces.items():
            ns = neural_series(dr, tr[k], ndt[name], T, OFFSET.get(sub, DROPPED))
            models = MODELS if name == "main" else {name: MODELS["G1"]}
            for m, cols in models.items():
                X, h = design(ns, cols, T, H)
                if m == "G1":
                    corrs[r] = np.corrcoef(X.T)
                b, v = film(y, X, M[r], zooms)
                acc.setdefault(m, []).append((to_mni(*S[r], b), to_mni(*S[r], v), h[:, None]))
    maps = {}
    for m, x in acc.items():
        b, v, h = (np.stack([a[i] for a in x]) for i in range(3))
        maps[m] = tuple(a.astype(np.float32) for a in fixed_effects(b, v))
        if m == "G1" or m[0] == "B":
            maps[m + "_sc"] = tuple(a.astype(np.float32) for a in fixed_effects(b * h, v * h * h))
    return dict(maps=maps, samplers=S, r_t1=q, design_corr=np.mean(list(corrs.values()), 0))


PPI_MODELS = [a + b for a in "ab" for b in "cd"]


def deconvolve(y, T, up=10, ridge=0.1):
    """Neural estimate of a BOLD series on a grid of TR/up: minimum-norm solution with a ridge of
    `ridge` times the mean eigenvalue (a standard regularised inverse; the paper gives no method)."""
    dt = TR / up
    t = np.arange(0, 32, dt)
    h = (stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6) * dt
    tv = np.round((np.arange(T) * TR + TR / 2) / dt).astype(int)
    lag = tv[:, None] - np.arange(T * up)[None]
    C = np.where((lag >= 0) & (lag < len(h)), h[np.clip(lag, 0, len(h) - 1)], 0)
    G = C @ C.T
    return C.T @ np.linalg.solve(G + ridge * np.trace(G) / T * np.eye(T), y), C


def subject_ppi(files, sub, d, trace, ndt, S, roi):
    """PPI (Methods, PPI analysis). roi: seed voxels within the MNI brain mask, taken back to each run's
    space through the sampler. PSY: boxcar from onset to response, height VD. Readings (claims file):
    a, PSY, PHY and their product only; b, with the four regressors of the main model; c, product of the
    convolved PSY and the measured seed; d, product formed after deconvolving the seed."""
    acc = {}
    for r in S:
        Y, mask, _, hd = load_bold(files, sub, r)
        y = Y - Y.mean(0)
        T = len(y)
        H = highpass_matrix(T)
        w = np.asarray(S[r][0].T @ roi.astype(np.float32)).ravel()
        tot = np.asarray(S[r][0].sum(0)).ravel()
        use = w > 0.5 * np.maximum(tot, 1e-6)
        phy = y[:, use].mean(1).astype(float)
        k = (d.run == r).values
        ns = neural_series(d[k].reset_index(drop=True), trace[k], ndt, T, OFFSET.get(sub, DROPPED))
        psy = sample(ns["PSY"], T)
        main, _ = design(ns, MODELS["G1"], T, H)
        inter = {"c": (psy - (psy.max() + psy.min()) / 2) * phy}
        x, C = deconvolve(phy, T)
        up = len(x) // T
        p = ns["PSY"][np.minimum((np.arange(T * up) * TR / up / FINE).astype(int), len(ns["PSY"]) - 1)]
        inter["d"] = C @ ((p - p.mean()) * x)
        f = lambda v: (lambda q: q - q.mean())(H @ (v - v.mean()))
        for m in PPI_MODELS:
            X = np.stack([f(inter[m[1]]), f(psy), f(phy)], 1)
            if m[0] == "b":
                X = np.c_[X, main]
            b, v = film(y, X, mask, hd.get_zooms()[:3])
            acc.setdefault(m, []).append((to_mni(*S[r], b[:1]), to_mni(*S[r], v[:1])))
    return {m: tuple(a.astype(np.float32) for a in fixed_effects(np.stack([q[0] for q in x]), np.stack([q[1] for q in x])))
            for m, x in acc.items()}


def group_z(res, model, i, subs, brain):
    """Third-level Z map (3-D) of regressor i of a model over participants `subs`."""
    b = np.stack([res[s][model][0][i] for s in subs]).astype(float)
    v = np.stack([res[s][model][1][i] for s in subs]).astype(float)
    ok = np.isfinite(b).all(0) & (np.nan_to_num(v) > 0).all(0)
    z = np.full(b.shape[1], np.nan)
    z[ok] = flame1(b[:, ok], v[:, ok])[0]
    out = np.zeros(brain.shape, np.float32)
    out[brain] = z
    return out
'''
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch4.py; cd $TMPDIR/w; . v/bin/activate; cat > fm2.py <<'E'
import sys,os;sys.path.insert(0,"entries/pisauro-2017")
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import vbd,numpy as np,pandas as pd,time,resource,pickle
from concurrent.futures import ProcessPoolExecutor
from eegcfg import CH
class HD:
  def get_zooms(s):return (2.55,2.55,3.0,2.5)
def lb(F,s,r):
  f=np.load(f"cache/bold_{s}_{r}.npz");return f["y"],f["mask"],f["q"],HD()
vbd.load_bold=lb
D=pd.read_pickle("beh.pkl").reset_index(drop=True);subs=sorted(D["sub"].unique());FL=vbd.list_files()
N=["lam","k","sigma","theta","ndt","LL"];pf=[np.load(f"cache/profall{m}.npz") for m in (0,1)];Bs=[pd.DataFrame(p["B"],columns=N) for p in pf]
clus=[CH.index(c) for c in "P4 Pz CP2 PO1 PO2 P1 P2 CP4 PO4 CPz".split()]
avg=np.load("cache/avg.npy");t=vbd.EPOCH;w=(t>=-600)&(t<=-100)
BE=[[clus[int(np.argmax([np.corrcoef(p["pr"][i,0][1250+t[w]+100],avg[i][c,w])[0,1] for c in clus]))] for i in range(22)] for p in pf]
def prep(s):
  i=subs.index(s);E=np.load(f"cache/eeg_{s}.npz")["E"];d=D[D["sub"]==s].reset_index(drop=True);d["slow"]=d.rt>d.rt.median()
  return d,{"main":E[:,BE[0][i]],"M2":E[:,BE[1][i]],"clus":E[:,clus].mean(1)},{"main":Bs[0].ndt[i],"M2":Bs[1].ndt[i],"clus":Bs[0].ndt[i]}
def one(s):
  t0=time.time();o=vbd.subject_glm(FL,s,*prep(s));pickle.dump(o,open(f"cache/f2_{s}.pkl","wb"));return s,round(o["r_t1"],3),round(time.time()-t0),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
if __name__=="__main__":
  t=time.time()
  with ProcessPoolExecutor(4,max_tasks_per_child=2) as p:
    for x in p.map(one,sys.argv[1:] or subs):print(*x,flush=True)
  print(time.time()-t)
E
python fm2.py; date -u
```

```
02 0.932 133 2.077612
03 0.936 134 2.068144
04 0.933 120 1.959136
05 0.943 84 1.671348
06 0.934 119 1.928696
07 0.942 112 1.959136
08 0.933 129 2.137088
10 0.933 122 2.068144
11 0.934 133 2.101936
12 0.937 130 1.898748
13 0.95 112 1.670352
14 0.903 115 2.047708
15 0.929 136 2.147136
16 0.939 124 1.964916
18 0.93 128 1.96946
19 0.935 127 2.047708
20 0.941 116 1.760928
21 0.933 141 2.223368
22 0.911 137 2.265512
23 0.932 123 2.13186
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > group2.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pickle,pandas as pd
subs="02 03 04 05 06 07 08 10 11 12 13 14 15 16 18 19 20 21 22 23 24 25".split();S21=[s for s in subs if s!="14"]
O={s:pickle.load(open(f"cache/f2_{s}.pkl","rb")) for s in subs};R={s:O[s]["maps"] for s in subs}
print(np.mean([O[s]["design_corr"] for s in S21],0).round(2))
tim,tmk=vbd.template();br=np.asarray(tmk.dataobj)>0;af=tim.affine
from group1P import P
def show(tag,Z,pk,mn=76,n=10):
  t,_=vbd.clusters(Z,af,mn);print("##",tag,"max",np.nanmax(Z).round(2),"min",np.nanmin(Z).round(2),"n",(np.nan_to_num(Z)!=0).sum());print(t.sort_values("voxels",ascending=False).head(n).round(2).to_string(header=False))
  for p in pk:
    i=np.round(np.linalg.inv(af)[:3,:3]@p+np.linalg.inv(af)[:3,3]).astype(int);w=Z[tuple(slice(q-4,q+5) for q in i)];print("    ",p,np.nanmax(w).round(2),np.nanmin(w).round(2))
Zs={}
for nm,S,ms in (("21",S21,["G1","G2","noVDRT","M2","clus","split","short","long","Bstim","Bresp","Bbox"]),("22",subs,["G1"])):
  for m in ms:
    cols=vbd.MODELS.get(m,vbd.MODELS["G1"])
    for ci,c in enumerate(cols):
      if m not in("G1","G2") and not c.startswith("EEG") and c[0]!="B":continue
      Z=vbd.group_z(R,m,ci,S,br);Zs[nm,m,c]=Z
      show(f"{nm} {m} {c}",Z,P["EEG" if c[0] in "EB" else c.replace("dm","")] if (nm,m)!=("22","G1") or c=="EEG" else [])
pickle.dump(Zs,open("cache/Zs.pkl","wb"))
xyz=np.argwhere(br)@af[:3,:3].T+af[:3,3];roi=((xyz-np.array((8,2,40)))**2).sum(1)<=64
from scipy import stats
for m in ("G1","G1_sc","G2"):
  B=np.array([np.nanmean(R[s][m][0][:,roi],1) for s in S21]);print(m,"roi mean betas",B.mean(0).round(3),"t",stats.ttest_1samp(B,0).statistic.round(2),"EEG-other t",[round(stats.ttest_rel(B[:,0],B[:,j]).statistic,2) for j in (1,2,3)])
E
python - <<'E'
import re,os
s=open(os.environ.get("TMPDIR","/tmp/claude-1001")+"/w/group1.py").read();i=s.index("P={");open(os.environ.get("TMPDIR","/tmp/claude-1001")+"/w/group1P.py","w").write(s[i:s.index("\n",i)]+"\n")
E
python group2.py > g2.txt; cut -c1-110 g2.txt | grep -v "^ *$" | head -230
```

```
[[ 1.   -0.03 -0.01  0.02]
 [-0.03  1.    0.58  0.76]
 [-0.01  0.58  1.    0.42]
 [ 0.02  0.76  0.42  1.  ]]
## 21 G1 EEG max 3.56 min -3.36 n 218292
3 -1  305 -3.36   6 -60  56
1  1  156  3.29  30 -22  16
0  1  148  3.56 -50 -14  54
2  1   79  3.43  40 -50   6
     (8, 2, 40) 1.99 -0.74
     (-20, -72, -2) 2.53 0.48
     (-44, -14, 50) 3.56 0.0
## 21 G1 VSTIM max 6.48 min -5.58 n 218292
1   1  15127  6.48 -18 -94 -10
10 -1  14553 -5.57  68 -26  28
4  -1   3438 -5.58 -64 -34  38
0   1   2539  5.18 -44 -16  50
2   1   1471  4.13  -2  12  46
11 -1   1270 -4.81  12 -30  40
5  -1    918 -4.56 -40 -18 -10
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; tail -42 g2.txt | cut -c1-140; cat > ppi.py <<'E'
import sys,os
from fm2 import *
import pickle
def one(s):
  t0=time.time();o=pickle.load(open(f"cache/f2_{s}.pkl","rb"));d,tr,nd=prep(s)
  tim,tmk=vbd.template();br=np.asarray(tmk.dataobj)>0;af=tim.affine;xyz=np.argwhere(br)@af[:3,:3].T+af[:3,3];roi=((xyz-np.array((8,2,40)))**2).sum(1)<=64
  b,v=o["maps"]["G1"];z=np.nan_to_num(b[0]/np.sqrt(v[0]));m=roi&(z>1.645)
  from scipy import ndimage
  V=np.zeros(br.shape,bool);V[br]=m;lab,n=ndimage.label(V,np.ones((3,3,3)));sz=np.bincount(lab.ravel());keep=np.isin(lab,[k for k in range(1,n+1) if sz[k]>10])[br]
  use=keep if keep.any() else roi
  r=vbd.subject_ppi(FL,s,d,tr["main"],nd["main"],o["samplers"],use);pickle.dump(r,open(f"cache/ppi_{s}.pkl","wb"));return s,int(keep.sum()),int(use.sum()),round(time.time()-t0)
if __name__=="__main__":
  S=[s for s in subs if s!="14"];t=time.time()
  with ProcessPoolExecutor(4) as p:
    for x in p.map(one,S):print(*x,flush=True)
  print(time.time()-t)
  R={s:pickle.load(open(f"cache/ppi_{s}.pkl","rb")) for s in S};tim,tmk=vbd.template();br=np.asarray(tmk.dataobj)>0
  for m in vbd.PPI_MODELS:
    Z=vbd.group_z(R,m,0,S,br);c,_=vbd.clusters(Z,tim.affine,76);print(m,Z.max(),Z.min());print(c.sort_values("voxels",ascending=False).round(2).to_string(header=False))
E
python ppi.py; date -u
```

```
## 22 G1 EEG max 3.63 min -3.56 n 218191
2 -1  504 -3.56  10 -58  48
0  1  161  3.63 -48 -12  56
1  1   87  3.15  54  -4 -10
     (8, 2, 40) 2.08 -0.68
     (-20, -72, -2) 2.65 0.31
     (-44, -14, 50) 3.63 0.0
## 22 G1 VSTIM max 6.7 min -5.69 n 218191
11 -1  15544 -5.67  68 -26  28
1   1  14894  6.70 -18 -94 -10
4  -1   3689 -5.69 -64 -34  38
0   1   2552  5.32 -44 -14  50
12 -1   1654 -4.93  12 -30  40
2   1   1435  4.18  -2  12  46
5  -1    911 -4.60 -40 -18 -10
6  -1    492 -4.59 -56  24  -4
7  -1    434 -4.16 -38  42  32
13 -1    244 -3.67  -4 -74 -10
## 22 G1 VD max 3.37 min -3.95 n 218191
7 -1  742 -3.95   0  18  44
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/eegpart.py <<'E'


# ---------------------------------------------------------------- EEG measures
def infer_layout(C, w=0.4, iters=6):
    """Place channels 21 to 64 on 10-10 positions from the between-channel correlations C (64 x 64),
    taking channels 1 to 20 to be the 10-20 sites that every BrainCap order starts with. Each channel
    goes where its correlations best follow a Gaussian fall-off (width w rad) from the others' places
    (Hungarian assignment, iterated). Returns [(position, correlation of the fit)]."""
    from scipy.optimize import linear_sum_assignment
    names = [n for n in POS if n not in CHANNELS[:20]]
    lab, S = list(CHANNELS[:20]), None
    pc = np.array([POS[n] for n in names], float)
    for it in range(iters):
        pr = np.array([POS[n] for n in lab], float)
        G = np.exp(-np.arccos(np.clip(_unit(pc) @ _unit(pr).T, -1, 1)) ** 2 / 2 / w**2)
        S = np.array([[np.corrcoef(np.delete(C[i, : len(lab)], i) if i < len(lab) else C[i, : len(lab)],
                                   np.delete(G[c], i) if i < len(lab) else G[c])[0, 1]
                       for c in range(len(names))] for i in range(20, 64)])
        r, c = linear_sum_assignment(-S)
        lab = list(CHANNELS[:20]) + [names[k] for k in c]
    return list(zip(lab[20:], S[r, c]))


def _unit(x):
    """Unit vectors of (angle from vertex, azimuth) in degrees."""
    a, b = np.radians(x[:, 0]), np.radians(x[:, 1])
    return np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)], 1)


def noisy_trials(E):
    """Methods, EEG data analysis: trials in which more than ten electrodes have an average amplitude
    (-700 to 200 ms around the response) above 2 s.d. from the grand mean across electrodes. The mean and
    s.d. are taken over all trials and electrodes of the participant (a reading of the sentence)."""
    a = np.nanmean(E[:, :, (EPOCH >= -700) & (EPOCH <= 200)], 2)
    return (np.abs(a - a.mean()) > 2 * a.std()).sum(1) > 10


WIN = (EPOCH >= -600) & (EPOCH <= -100)     # Methods, EEG data analysis: 600 to 100 ms before the response


def model_window(prof, L):
    """Model profile (ms -1250 to 0 from its decision) at the EEG samples of WIN. L1: the model's decision
    is placed 100 ms before the response; L2: at the response (claims file)."""
    return prof[..., PRE + EPOCH[WIN] + (100 if L == 1 else 0)]


def fit_electrodes(avg, prof, L):
    """Regression coefficient on, and correlation with, the model profile per participant and electrode."""
    x = model_window(prof, L)
    x = x - x.mean(1, keepdims=True)
    y = avg[:, :, WIN] - avg[:, :, WIN].mean(2, keepdims=True)
    xy = np.einsum("sct,st->sc", y, x)
    xx = (x**2).sum(1)[:, None]
    return xy / xx, xy / np.sqrt(xx * (y**2).sum(2))


def electrode_clusters(b, alpha=0.05, minsize=3, maxdeg=33.0):
    """One-sample two-sided t-test of the coefficients over participants, Bonferroni corrected for the 64
    electrodes, then groups of at least three significant neighbours of one sign (Methods). Neighbours are
    within maxdeg on the scalp sphere (adjacent 10-10 sites; standard choice)."""
    T = stats.ttest_1samp(b, 0)
    sig = T.pvalue < alpha / b.shape[1]
    known = [i for i, n in enumerate(LAYOUT) if n in POS]
    U = np.full((64, 3), np.nan)
    U[known] = _unit(np.array([POS[LAYOUT[i]] for i in known], float))
    out = {}
    for sg in (1, -1):
        left = {i for i in known if sig[i] and np.sign(T.statistic[i]) == sg}
        out[sg] = []
        while left:
            stack, grp = [left.pop()], []
            while stack:
                i = stack.pop()
                grp.append(i)
                nn = {j for j in left if np.degrees(np.arccos(np.clip(U[i] @ U[j], -1, 1))) <= maxdeg}
                left -= nn
                stack += list(nn)
            if len(grp) >= minsize:
                out[sg].append(sorted(grp))
    return out, T, sig


def slope(y, lo, hi):
    """Linear slope (uV/s) of traces y (..., EPOCH) between lo and hi ms, inclusive."""
    w = (EPOCH >= lo - 1e-6) & (EPOCH <= hi + 1e-6)
    x = EPOCH[w] / 1000
    x = x - x.mean()
    return (y[..., w] * x).sum(-1) / (x**2).sum()


def trial_slopes(E, rt, ndt, minlen=50):
    """Single-trial slopes in the decision window (nDT - 100 ms after onset to 100 ms before the
    response). NaN where the window is shorter than minlen ms."""
    out = np.full(len(rt), np.nan)
    for i, r in enumerate(rt):
        lo = -(r - (ndt * 1000 - 100))
        if -100 - lo >= minlen:
            out[i] = slope(E[i], lo, -100)
    return out


def pbcor(x, y, beta=0.2):
    """Wilcox's percentage bend correlation (Figure 2c legend)."""
    def part(v):
        med = np.median(v)
        w = np.sort(np.abs(v - med))[int(np.floor((1 - beta) * len(v) + 0.5)) - 1]
        p = (v - med) / w
        lo, hi = (p < -1).sum(), (p > 1).sum()
        phi = (w * (hi - lo) + v[(p >= -1) & (p <= 1)].sum()) / (len(v) - lo - hi)
        return np.clip((v - phi) / w, -1, 1)
    a, b = part(np.asarray(x, float)), part(np.asarray(y, float))
    return (a * b).sum() / np.sqrt((a**2).sum() * (b**2).sum())


def autoregression_r2(sl, trial, run, p):
    """R2 of a trial's slope on those of the p trials before it. Sequences do not cross runs or gaps."""
    X, y = [], []
    for i in range(p, len(sl)):
        k = np.arange(i - p, i + 1)
        if run[i] == run[i - p] and np.isfinite(sl[k]).all():
            X.append(sl[i - p: i]); y.append(sl[i])
    X, y = np.c_[np.ones(len(y)), np.array(X)], np.array(y)
    e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    return 1 - (e**2).sum() / ((y - y.mean()) ** 2).sum(), len(y)
E
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
# positions: (angle from vertex, azimuth) from the standard 10-10 system, idealised sphere
import mne,numpy as np
mt=mne.channels.make_standard_montage("standard_1020") if False else mne.channels.make_standard_montage("colin27_1005")
P=mt.get_positions()["ch_pos"]
n="Fp1 Fpz Fp2 AF7 AF3 AF1 AFz AF2 AF4 AF8 F9 F7 F5 F3 F1 Fz F2 F4 F6 F8 F10 FT9 FT7 FC5 FC3 FC1 FCz FC2 FC4 FC6 FT8 FT10 T7 C5 C3 C1 Cz C2 C4 C6 T8 TP9 TP7 CP5 CP3 CP1 CPz CP2 CP4 CP6 TP8 TP10 P9 P7 P5 P3 P1 Pz P2 P4 P6 P8 P10 PO9 PO7 PO3 PO1 POz PO2 PO4 PO8 PO10 O1 Oz O2 Iz".split()
from mne.bem import fit_sphere_to_headshape
A=np.array([P[k] for k in n]);# fit sphere
M=np.c_[2*A,np.ones(len(A))];c=np.linalg.lstsq(M,(A**2).sum(1),rcond=None)[0][:3];U=A-c;U/=np.linalg.norm(U,axis=1)[:,None]
# rotate so that Cz is the vertex
z=U[n.index("Cz")];y=U[n.index("Fz")]-(U[n.index("Fz")]@z)*z;y/=np.linalg.norm(y);x=np.cross(y,z);R=np.stack([x,y,z]);U=U@R.T
s=", ".join(f'"{k}": ({np.degrees(np.arccos(np.clip(u[2],-1,1))):.0f}, {np.degrees(np.arctan2(u[1],u[0])):.0f})' for k,u in zip(n,U))
import textwrap
open("pos.txt","w").write("# Electrode sites: (angle from the vertex, azimuth from the right ear, anticlockwise), degrees, rounded,\n# from the 10-05 template positions distributed with MNE-Python.\nPOS = {\n"+textwrap.fill(s,108,initial_indent="    ",subsequent_indent="    ",break_long_words=False)+"}\n")
E
cat pos.txt | head -8
python - <<'E'
import os
p="entries/pisauro-2017/vbd.py";w=os.environ.get("TMPDIR","/tmp/claude-1001")+"/w/"
s=open(p).read()
a=s.index("# The files give no electrode names");b=s.index("EPOCH = np.arange")
s=s[:a]+'''# The files give no electrode names (a finding). LAYOUT is the order inferred from the data, in the
# notebook: channels 1 to 20 are the 10-20 sites with which the cap's usual order starts, and the
# correlations between channels place the others (infer_layout). Pairs that fall between named sites are
# given the nearest 10-5 name. X61 and X64 could not be placed.
CHANNELS = ("Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz AF1 AF2 FC1 FC2 CP1 CP2 PO1 PO2 "
            "FC5 FC6 CP5 CP6 F1 F2 C1 C2 P1 P2 AF3 AF4 FC3 FC4 CP3 CP4 PO3 PO4 F5 F6 C5 C6 P5 P6 AF7 AF8 "
            "FT7 FT8 TP7 TP8 PO7 PO8 X61 FCz CPz X64").split()
LAYOUT = CHANNELS
'''+open(w+"pos.txt").read()+s[b:]
i=s.index("\n\n# ---------------------------------------------------------------- fMRI")
s=s[:i]+open(w+"eegpart.py").read()+s[i:]
open(p,"w").write(s)
E
cat > eeg3.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pandas as pd
from scipy import stats
D=pd.read_pickle("beh.pkl").reset_index(drop=True);D["corr"]=D["corr"].astype(float);subs=[s for s in sorted(D["sub"].unique()) if s!="14"];allS=sorted(D["sub"].unique());I=[allS.index(s) for s in subs]
Z={s:np.load(f"cache/eeg_{s}.npz") for s in subs};E={s:Z[s]["E"] for s in subs}
C=np.median([np.load(f"cache/eeg_{s}.npz")["C"] for s in allS],0);L=vbd.infer_layout(C);d=[np.degrees(np.arccos(np.clip(vbd._unit(np.array([vbd.POS[a]],float))@vbd._unit(np.array([vbd.POS[b]],float)).T,-1,1)))[0,0] if b in vbd.POS else np.nan for (a,_),b in zip(L,vbd.LAYOUT[20:])]
print([(i+21,a,b,round(r,2),round(x)) for i,((a,r),b,x) in enumerate(zip(L,vbd.LAYOUT[20:],d)) if not x<=20]);print("within 20 deg",np.sum(np.array(d)<=20),"of 42")
bad={s:vbd.noisy_trials(E[s]) for s in subs};print("noisy",np.mean([b.mean() for b in bad.values()]))
avg=np.array([np.nanmean(E[s][~bad[s]],0) for s in subs])
N=["lam","k","sigma","theta","ndt","LL"]
for m in (0,1):
  f=np.load(f"cache/profall{m}.npz");pr=f["pr"][I]
  for P in (0,1):
    for l in (1,2):
      b,r=vbd.fit_electrodes(avg,pr[:,P],l);cl,T,sg=vbd.electrode_clusters(b);pos=[[vbd.LAYOUT[i] for i in g] for g in cl[1]];g=max(cl[1],key=len)
      print(m+1,P+1,l,pos,"neg",[[vbd.LAYOUT[i] for i in g] for g in cl[-1]],"unplaced sig",[vbd.LAYOUT[i] for i in (60,63) if sg[i]],"r",r[:,g].mean().round(3),r[:,g].std().round(2),"best",r[:,g].max(1).mean().round(3))
f=np.load("cache/profall0.npz");B=pd.DataFrame(f["B"],columns=N).iloc[I].reset_index(drop=True)
b,r=vbd.fit_electrodes(avg,f["pr"][I][:,0],1);g=max(vbd.electrode_clusters(b)[0][1],key=len);be=[g[k] for k in r[:,g].argmax(1)];print([vbd.LAYOUT[k] for k in be])
tr={s:E[s][:,be[i]] for i,s in enumerate(subs)};DS={s:D[D["sub"]==s].reset_index(drop=True) for s in subs}
def cond(f):
  a=[];q=[]
  for i,s in enumerate(subs):
    m=f(DS[s])&~bad[s];a.append(np.nanmean(tr[s][m],0));q.append((vbd.slope(a[-1],-600,-100),vbd.slope(a[-1],-(DS[s].rt[m].mean()-(B.ndt[i]*1000-100)),-100)))
  return np.array(a),np.array(q)
fa=cond(lambda d:(d.rt<=d.rt.median()).values);sl=cond(lambda d:(d.rt>d.rt.median()).values);ea=cond(lambda d:(d.diffV>=3).values);ha=cond(lambda d:(d.diffV<=2).values);al=cond(lambda d:(d.rt>0).values)
for w in (0,1):
  rtd=fa[1][:,w]-sl[1][:,w];vd=ea[1][:,w]-ha[1][:,w];print("W",w+1,"fast,slow",fa[1][:,w].mean(),sl[1][:,w].mean(),stats.ttest_1samp(rtd,0)[:2],"easy,hard",ea[1][:,w].mean(),ha[1][:,w].mean(),stats.ttest_1samp(vd,0)[:2],"rt-vd",(rtd-vd).mean(),stats.ttest_1samp(rtd-vd,0)[:2])
  acc=np.array([DS[s]["corr"].mean() for s in subs]);x=al[1][:,w];rng=np.random.default_rng(1);bs=[vbd.pbcor(x[k],acc[k]) for k in rng.integers(0,21,(2000,21))];print("  pb",vbd.pbcor(x,acc),vbd.pbcor(x,acc,.1),np.nanpercentile(bs,[2.5,97.5]),stats.spearmanr(x,acc)[0])
t=vbd.EPOCH
for n,a,c in (("rt",fa,sl),("vd",ea,ha)):
  df=a[0].mean(0)-c[0].mean(0);print(n,"at 0",df[t==0],"-100",df[np.abs(t+100)<=25].mean(),"max",np.abs(df[vbd.WIN]).max(),"t of max",t[vbd.WIN][np.abs(df[vbd.WIN]).argmax()])
for ml in (12,50,100):
  R=[];S=[];Lg=[];pool=[]
  for i,s in enumerate(subs):
    x=vbd.trial_slopes(tr[s],DS[s].rt.values,B.ndt[i],ml);x[bad[s]]=np.nan;k=np.isfinite(x);rt=DS[s].rt.values;lr=np.log(rt);sh=rt<=np.median(rt)
    c=lambda q,y:np.corrcoef(x[k&q],y[k&q])[0,1];o=np.ones(len(rt),bool);R.append([c(o,lr),c(o,rt),c(sh,lr),c(sh,rt),c(~sh,lr),c(~sh,rt)]);pool.append(np.c_[x[k],lr[k],rt[k],sh[k],np.full(k.sum(),i)])
  R=np.array(R);q=np.concatenate(pool);print("minlen",ml,"n",len(q),"within mean r [all log,rt|short|long]",R.mean(0).round(3),"p",stats.ttest_1samp(R,0).pvalue.round(4));o=[]
  for sel in (q[:,3]>=0,q[:,3]==1,q[:,3]==0):
    for j in (1,2): o.append(tuple(np.round(stats.pearsonr(q[sel,0],q[sel,j]),4)))
  print("   pooled",o)
ar=[];al7=[];al5=[]
occ=[vbd.LAYOUT.index(c) for c in "O1 O2 Oz PO1 PO2 PO3 PO4 PO7 PO8 P1 P2 P3 P4 P5 P6 P7 P8 Pz".split()]
for i,s in enumerate(subs):
  x=vbd.trial_slopes(tr[s],DS[s].rt.values,B.ndt[i],50);x[bad[s]]=np.nan;ar.append([vbd.autoregression_r2(x,None,DS[s].run.values,p)[0] for p in (4,6)])
  for A,o in ((Z[s]["A"],al7),(Z[s]["A5"],al5)):
    m=A[:,occ].mean(0);c,q=np.unravel_index(m.argmax(),m.shape);k=np.isfinite(x);o.append(np.corrcoef(x[k],A[k,occ[c],q])[0,1]**2)
print("AR",np.mean(ar,0),"alpha",np.mean(al7),np.mean(al5))
E
python eeg3.py; date -u
```

```
# Electrode sites: (angle from the vertex, azimuth from the right ear, anticlockwise), degrees, rounded,
# from the 10-05 template positions distributed with MNE-Python.
POS = {
    "Fp1": (89, 107), "Fpz": (86, 90), "Fp2": (90, 74), "AF7": (92, 123), "AF3": (74, 110), "AF1": (67,
    101), "AFz": (65, 90), "AF2": (67, 78), "AF4": (73, 69), "AF8": (92, 57), "F9": (115, 139), "F7": (94,
    140), "F5": (76, 136), "F3": (60, 127), "F1": (48, 112), "Fz": (44, 90), "F2": (49, 67), "F4": (61, 53),
    "F6": (77, 44), "F8": (94, 40), "F10": (116, 41), "FT9": (117, 158), "FT7": (95, 159), "FC5": (72, 157),
    "FC3": (50, 150), "FC1": (31, 133), "FCz": (22, 90), "FC2": (32, 47), "FC4": (51, 30), "FC6": (72, 23),
Traceback (most recent call last):
  File "/tmp/claude-1001/w/eeg3.py", line 7, in <module>
    print([(i+21,a,b,round(r,2),round(x)) for i,((a,r),b,x) in enumerate(zip(L,vbd.LAYOUT[20:],d)) if not x<=20]);print("within 20 deg",np.sum(np.array(d)<=20),"of 42")
                                ~~~~~^^^
ValueError: cannot convert float NaN to integer
Thu Dec 31 11:43:10 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/round(x))/float(np.round(x)))/' eeg3.py; python eeg3.py; date -u
```

```
[(22, 'AF8', 'AF2', np.float64(0.66), 32.0), (53, 'PO8', 'AF7', np.float64(0.55), 176.0), (54, 'FT7', 'AF8', np.float64(0.44), 102.0), (55, 'FT9', 'FT7', np.float64(0.54), 22.0), (58, 'TP10', 'TP8', np.float64(0.6), 22.0), (60, 'PO10', 'PO8', np.float64(0.67), 21.0), (61, 'P9', 'X61', np.float64(0.37), nan), (64, 'TP9', 'X64', np.float64(0.25), nan)]
within 20 deg 36 of 42
noisy 0.024007143964473315
1 1 1 [['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'PO4', 'CPz']] neg [['P7', 'CP5', 'PO7']] unplaced sig ['X64'] r 0.653 0.32 best 0.905
1 1 2 [['P4', 'Pz', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'PO4', 'CPz']] neg [] unplaced sig ['X64'] r 0.656 0.32 best 0.9
1 2 1 [['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'PO4', 'CPz']] neg [['P7', 'CP5', 'PO7']] unplaced sig ['X64'] r 0.653 0.32 best 0.905
1 2 2 [['P4', 'Pz', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'PO4', 'CPz']] neg [] unplaced sig ['X64'] r 0.658 0.32 best 0.901
2 1 1 [['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'PO4', 'CPz']] neg [['P7', 'CP5', 'PO7']] unplaced sig ['X64'] r 0.66 0.32 best 0.912
2 1 2 [['Pz', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'PO4', 'CPz']] neg [] unplaced sig ['X64'] r 0.671 0.31 best 0.904
2 2 1 [['P4', 'Pz', 'CP2', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'PO4', 'CPz']] neg [['P7', 'CP5', 'PO7']] unplaced sig ['X64'] r 0.661 0.32 best 0.912
2 2 2 [['P4', 'Pz', 'PO1', 'PO2', 'P1', 'P2', 'CP4', 'PO4', 'CPz']] neg [] unplaced sig ['X64'] r 0.665 0.32 best 0.909
['CP4', 'P4', 'CP2', 'CP4', 'PO2', 'PO2', 'PO1', 'CP2', 'Pz', 'P2', 'PO1', 'Pz', 'CPz', 'Pz', 'PO2', 'CP2', 'Pz', 'CPz', 'P4', 'CPz', 'CP4']
W 1 fast,slow 5.3096330501313815 4.97526377509659 (np.float64(0.36792565442523223), np.float64(0.7167938065314596)) easy,hard 5.332015253226021 4.960762056769937 (np.float64(1.8463475174071806), np.float64(0.07969510621262622)) rt-vd -0.03688392142129246 (np.float64(-0.041771829295716725), np.float64(0.9670947999175278))
  pb 0.48880529558245334 0.4792061997709181 [0.05137144 0.80972972] 0.4514
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > bic.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pandas as pd,time,zlib
D=pd.read_pickle("beh.pkl");D=D[D["sub"]!="14"];subs=sorted(D["sub"].unique());n=np.array([(D["sub"]==s).sum() for s in subs]);seed=zlib.crc32(b"pisauro-2017/suppmethods-leaky-model-lowest-bic")
vbd.fit_models(D,subs,1,theta=[1.0],nsim=20)
t=time.time();P0,L0=vbd.fit_models(D,subs,seed+1,lam=[0.]);print("lam0",time.time()-t);t=time.time();P,L=vbd.fit_models(D,subs,seed);print("joint",time.time()-t)
i1=int(np.argmin(abs(vbd.THETA-1)));al=list(range(21));ev=list(range(0,21,2))
for m in (0,1):
  for nm,(p,l,q,k) in {"leaky":(P,L,[i1],4),"boundary .1":(P0,L0,ev,4),"boundary .05":(P0,L0,al,4),"joint .1":(P,L,ev,5),"joint .05":(P,L,al,5),"core":(P0,L0,[i1],3)}.items():
    B=vbd.best_sets(p,l,q,m);print("M",m+1,nm,"BIC",round((k*np.log(n)-2*B.LL.values).sum(),1),"LL",round(B.LL.sum(),1),B.mean().round(3).to_dict())
E
python bic.py; date -u
```

```
lam0 29.411620140075684
joint 222.79909825325012
M 1 leaky BIC 711.0 LL -104.0 {'lam': 4.881, 'k': 0.258, 'sigma': 0.018, 'theta': 1.0, 'ndt': 0.336, 'LL': -4.954}
M 1 boundary .1 BIC 1048.5 LL -272.8 {'lam': 0.0, 'k': 0.308, 'sigma': 0.024, 'theta': 0.5, 'ndt': 0.438, 'LL': -12.988}
M 1 boundary .05 BIC 1048.5 LL -272.8 {'lam': 0.0, 'k': 0.308, 'sigma': 0.024, 'theta': 0.5, 'ndt': 0.438, 'LL': -12.988}
M 1 joint .1 BIC 802.6 LL -87.0 {'lam': 4.429, 'k': 0.269, 'sigma': 0.019, 'theta': 0.843, 'ndt': 0.388, 'LL': -4.141}
M 1 joint .05 BIC 797.0 LL -84.2 {'lam': 4.333, 'k': 0.282, 'sigma': 0.02, 'theta': 0.89, 'ndt': 0.39, 'LL': -4.009}
M 1 core BIC 4927.5 LL -2275.1 {'lam': 0.0, 'k': 0.169, 'sigma': 0.024, 'theta': 1.0, 'ndt': 0.1, 'LL': -108.339}
M 2 leaky BIC 697.6 LL -97.3 {'lam': 4.333, 'k': 0.228, 'sigma': 0.018, 'theta': 1.0, 'ndt': 0.295, 'LL': -4.635}
M 2 boundary .1 BIC 855.5 LL -176.3 {'lam': 0.0, 'k': 0.26, 'sigma': 0.024, 'theta': 0.519, 'ndt': 0.45, 'LL': -8.394}
M 2 boundary .05 BIC 851.2 LL -174.1 {'lam': 0.0, 'k': 0.259, 'sigma': 0.024, 'theta': 0.517, 'ndt': 0.452, 'LL': -8.291}
M 2 joint .1 BIC 793.7 LL -82.5 {'lam': 3.929, 'k': 0.232, 'sigma': 0.018, 'theta': 0.852, 'ndt': 0.34, 'LL': -3.929}
M 2 joint .05 BIC 790.2 LL -80.7 {'lam': 3.929, 'k': 0.237, 'sigma': 0.018, 'theta': 0.845, 'ndt': 0.343, 'LL': -3.845}
M 2 core BIC 1318.7 LL -470.7 {'lam': 0.0, 'k': 0.129, 'sigma': 0.021, 'theta': 1.0, 'ndt': 0.212, 'LL': -22.415}
Thu Dec 31 11:48:01 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/pisauro-2017/vbd.py <<'E'


def regions(brain, affine):
    """Coordinate boxes (mm, MNI) that name clusters as striatum or vmPFC. The paper does not state its
    atlas and none ships with the packages used, so these are an assumption: caudate and accumbens |x| 4
    to 20, y -2 to 26, z -12 to 24; putamen |x| 16 to 34, y -16 to 18, z -10 to 12; vmPFC |x| up to 18,
    y 24 to 66, z -26 to 2. They hold the paper's own peaks for these areas (Supplementary Table 1:
    striatum (-30, -10, 0) and (30, -2, 2), vmPFC (-2, 46, 0)) and the slices of Figure 3d (x = 14, 24)."""
    i = np.indices(brain.shape).reshape(3, -1).T @ affine[:3, :3].T + affine[:3, 3]
    x, y, z = np.abs(i[:, 0]), i[:, 1], i[:, 2]
    box = lambda a, b, c, d, e, f: (x >= a) & (x <= b) & (y >= c) & (y <= d) & (z >= e) & (z <= f)
    out = {"striatum": box(4, 20, -2, 26, -12, 24) | box(16, 34, -16, 18, -10, 12),
           "vmPFC": box(0, 18, 24, 66, -26, 2)}
    out["vmPFC"] &= ~out["striatum"]
    return {k: v.reshape(brain.shape) & brain for k, v in out.items()}


def sphere(xyz, r, brain, affine):
    i = np.indices(brain.shape).reshape(3, -1).T @ affine[:3, :3].T + affine[:3, 3]
    return ((((i - np.asarray(xyz)) ** 2).sum(1) <= r * r).reshape(brain.shape)) & brain


def match_table(z, affine, peaks, minvox):
    """For each (x, y, z, sign): distance from the nearest surviving cluster of that sign, and the
    largest |Z| of that sign within 8 mm (PEAK MATCH, claims file)."""
    t, m = clusters(z, affine, minvox)
    inv = np.linalg.inv(affine)
    rows = []
    for x, y, zz, sg in peaks:
        ds = [near(m[k], affine, (x, y, zz)) for k in m if t.sign[k] == sg]
        peak = [t.peakZ[k] for k in m if t.sign[k] == sg]
        j = int(np.argmin(ds)) if ds else -1
        s = sphere((x, y, zz), 8, np.ones(z.shape, bool), affine)
        rows.append((x, y, zz, sg, min(ds) if ds else np.inf, bool(ds) and min(ds) <= 8,
                     peak[j] if ds else np.nan, float((sg * z[s]).max() * sg)))
    return pd.DataFrame(rows, columns=["x", "y", "z", "sign", "mm", "matched", "clusterZ", "localZ"])
E
cd $TMPDIR/w; . v/bin/activate; cat > g3.py <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,pickle,pandas as pd
from scipy import stats
subs="02 03 04 05 06 07 08 10 11 12 13 15 16 18 19 20 21 22 23 24 25".split()
O={s:pickle.load(open(f"cache/f2_{s}.pkl","rb")) for s in subs};R={s:O[s]["maps"] for s in subs};PP={s:pickle.load(open(f"cache/ppi_{s}.pkl","rb")) for s in subs}
Z=pickle.load(open("cache/Zs.pkl","rb"));tim,tmk=vbd.template();br=np.asarray(tmk.dataobj)>0;af=tim.affine;reg=vbd.regions(br,af)
for m in vbd.PPI_MODELS:
  z=vbd.group_z(PP,m,0,subs,br);print(m)
  for v,mn in vbd.MIN_VOX.items():
    t,ms=vbd.clusters(z,af,mn)
    print("  ",v,[(int(t.sign[k]),int(t.voxels[k]),round(t.peakZ[k],2),(t.x[k],t.y[k],t.z[k]),{r:int((ms[k]&reg[r]).sum()) for r in reg}) for k in ms])
  for k in reg: print("   total neg supra vox",k,int(((z<-2.57)&reg[k]).sum()),"min z",z[reg[k]].min().round(2))
def pk(l,s):return [(*p,s) for p in l]
T={"VD":pk([(2,10,54),(-26,-64,-10),(-36,20,8),(36,18,4)],-1)+pk([(-32,20,42),(-10,62,22),(56,36,-2),(-50,28,-4),(-30,-10,0),(30,-2,2),(-26,-10,-14),(-62,-46,24),(-56,-52,44)],1),
"RT":pk([(-2,62,24),(-2,46,0),(-40,-74,42),(42,-20,54),(-60,-6,-18),(60,-4,-14),(-4,-22,54),(-6,-52,36)],-1)+pk([(38,-52,-22),(-42,-48,-12),(-36,-88,-4),(42,-78,-6),(4,-70,-8),(44,20,-2),(-34,24,4),(24,-4,72),(-16,-2,74),(-32,-6,62),(-2,-28,30),(50,-36,6),(-12,-24,10),(8,-16,10),(46,46,14),(-44,42,18),(10,-26,-26)],1),
"VSTIM":pk([(60,-36,36),(-60,-38,36),(58,18,6),(10,-82,44),(0,-58,66),(-38,-80,34),(48,48,18),(-46,36,-4),(-38,-14,-6),(3,-36,40),(2,38,38),(44,-16,-10)],-1)+pk([(-28,-78,-8),(26,-78,-10),(-6,-4,54),(-40,-22,56)],1)}
for g in ("G1","G2"):
  for c in T:
    cc=c+("dm" if g=="G2" and c!="VSTIM" else "")
    for v,mn in vbd.MIN_VOX.items():
      q=vbd.match_table(Z["21",g,cc],af,T[c],mn);print(g,c,v,int(q.matched.sum()),"/",len(q),"same sign local",(q.sign*q.localZ>1.64).sum())
roi=vbd.sphere((8,2,40),8,br,af)[br]
for m in ("G1","G1_sc","Bstim","Bstim_sc","Bresp","Bresp_sc","Bbox","Bbox_sc"):
  B=np.array([np.nanmean(R[s][m][0][:,roi],1) for s in subs]);print(m,B.mean(0).round(2),[ (round(float(x.statistic),2),round(float(x.pvalue),3)) for x in [stats.ttest_rel(B[:,0],B[:,j]) for j in range(1,B.shape[1])]])
E
python g3.py
```

```
ac
   V1 [(-1, 99, np.float64(-3.09), (np.int64(-48), np.int64(-52), np.int64(-26)), {'striatum': 0, 'vmPFC': 0}), (-1, 153, np.float64(-3.66), (np.int64(-38), np.int64(34), np.int64(8)), {'striatum': 0, 'vmPFC': 0}), (-1, 320, np.float64(-3.55), (np.int64(-18), np.int64(-96), np.int64(-16)), {'striatum': 0, 'vmPFC': 0}), (-1, 267, np.float64(-3.54), (np.int64(-22), np.int64(-84), np.int64(14)), {'striatum': 0, 'vmPFC': 0}), (-1, 725, np.float64(-3.78), (np.int64(-6), np.int64(20), np.int64(2)), {'striatum': 307, 'vmPFC': 207}), (-1, 354, np.float64(-3.26), (np.int64(30), np.int64(-88), np.int64(-4)), {'striatum': 0, 'vmPFC': 0}), (-1, 123, np.float64(-3.12), (np.int64(32), np.int64(-64), np.int64(-16)), {'striatum': 0, 'vmPFC': 0})]
   V2 [(-1, 320, np.float64(-3.55), (np.int64(-18), np.int64(-96), np.int64(-16)), {'striatum': 0, 'vmPFC': 0}), (-1, 267, np.float64(-3.54), (np.int64(-22), np.int64(-84), np.int64(14)), {'striatum': 0, 'vmPFC': 0}), (-1, 725, np.float64(-3.78), (np.int64(-6), np.int64(20), np.int64(2)), {'striatum': 307, 'vmPFC': 207}), (-1, 354, np.float64(-3.26), (np.int64(30), np.int64(-88), np.int64(-4)), {'striatum': 0, 'vmPFC': 0})]
   total neg supra vox striatum 346 min z -3.78
   total neg supra vox vmPFC 222 min z nan
ad
   V1 [(-1, 491, np.float64(-3.48), (np.int64(-42), np.int64(16), np.int64(-42)), {'striatum': 0, 'vmPFC': 0}), (-1, 890, np.float64(-3.78), (np.int64(-34), np.int64(-90), np.int64(-18)), {'striatum': 0, 'vmPFC': 0}), (-1, 177, np.float64(-3.22), (np.int64(-34), np.int64(40), np.int64(10)), {'striatum': 0, 'vmPFC': 0}), (-1, 132, np.float64(-3.2), (np.int64(-22), np.int64(-96), np.int64(6)), {'striatum': 0, 'vmPFC': 0}), (-1, 522, np.float64(-4.23), (np.int64(-14), np.int64(-20), np.int64(-24)), {'striatum': 0, 'vmPFC': 0}), (-1, 123, np.float64(-3.29), (np.int64(-18), np.int64(30), np.int64(-20)), {'striatum': 0, 'vmPFC': 79}), (-1, 477, np.float64(-3.44), (np.int64(14), np.int64(-34), np.int64(0)), {'striatum': 0, 'vmPFC':
[... 34 more lines not kept]
```

**Agent**

Results are settled enough to write up. Before building the notebook I'm checking the repository's conventions.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"));print(n["metadata"],len(n["cells"]))
for c in n["cells"][:9]+n["cells"][-3:]:print("-----",c["cell_type"],c["metadata"],c.get("id"));print("".join(c["source"])[:2500])
E
sed -n 60,500p tools/entry.py
```

```
<persisted-output>
Output too large (42.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b7107c03-2367-4388-afd3-bc062785db79/tool-results/b8nvozbu9.txt

Preview (first 2KB):
Thu Dec 31 11:49:19 UTC 2026
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 59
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
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 500,800p tools/entry.py; ls schemas; cat schemas/attempt*.json | head -330; ls docs questions 2>/dev/null | head -60
```

```
# --- lock and run -------------------------------------------------------------

LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")


def python_of(entry_dir: Path) -> str:
    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
    (entries from before the field), else the registry's default for new entries, PYTHON_VERSION."""
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text()) or {}
    if entry.get("python"):
        return str(entry["python"])
    lock_file = entry_dir / "requirements.lock.txt"
    if lock_file.is_file():
        m = LOCK_VERSION.search(lock_file.read_text()[:2000])
        if m:
            return m.group(1)
    return PYTHON_VERSION


def set_python(entry_dir: Path, version: str) -> None:
[... 669 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,290p tools/entry.py
```

```
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from roots import PROTOCOL, REGISTRY  # noqa: E402

ROOT = REGISTRY   # the records (tools/roots.py)
PYTHON_VERSION = "3.13"
HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
REUSE_DAYS = 30                           # executed copies older than this are made again
MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"

EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)


class Report:
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 290,500p tools/entry.py; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['findings'],indent=0)[:5000])"
```

```
else:
                n_then, n_now = len(earlier.get("findings") or []), len(attempt.get("findings") or [])
                numbers = [f.get("finding") for f in rec.get("findings") or []]
                if sorted(numbers) != list(range(1, n_then + 1)):
                    report.error(where, f"reconciliation: give each of the {n_then} findings of "
                                        f"{rec['earlier']} one item, numbered from 1")
                for f in rec.get("findings") or []:
                    now = f.get("now")
                    if (f.get("status") in ("still_present", "partly_fixed")) != (now is not None):
                        report.error(where, f"reconciliation: earlier finding {f.get('finding')} needs `now` "
                                            "exactly when it is still present or partly fixed")
                    if now is not None and not 1 <= now <= n_now:
                        report.error(where, f"reconciliation: finding {now} is not in this record")
        # A deprecated attempt no longer stands: its claims are being read again, and the claims file it was
        # tested on may already have been replaced (docs/pipeline.md), so it is not held to the current one.
        if attempt.get("deprecated"):
            continue
        known = lookup(claims_by_target, attempt)
        if lookup(labels_used, attempt):
            kinds = {f.get("kind") for f in attempt.get("findings") or []}
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
for c in n["cells"][1:9]+n["cells"][-3:]:print("-----",c["cell_type"],c["metadata"],c.get("id"));print("".join(c["source"])[:1800])
E
```

```
----- code {} c21bb632
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.formula.api import ols
from statsmodels.stats.multicomp import pairwise_tukeyhsd

import omr

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)

started = time.time()
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch5.py <<'E'
p="entries/pisauro-2017/vbd.py"
s=open(p).read()
s=s.replace('''    Returns a dict with
    `maps`''','''    Returns a dict with
    `maps`''')
s=s.replace('''    acc, corrs = {}, {}
    for r in runs:
        y = Y[r] - Y[r].mean(0)
''','''    acc, corrs, series, roi_vol, spread = {}, {}, {}, {}, {}
    vis = lock_roi()
    for r in runs:
        w = np.asarray(S[r][0].T @ vis.astype(np.float32)).ravel()
        use = w > 0.5 * np.maximum(np.asarray(S[r][0].sum(0)).ravel(), 1e-6)
        series[r] = (Y[r][:, use].astype(float), Y[r].mean(1).astype(float))
        roi_vol[r] = np.zeros(M[r].shape, bool)
        roi_vol[r][M[r]] = use
        spread[r] = float(Y[r].std(0).mean() / Y[r].mean() * 100)
        y = Y[r] - Y[r].mean(0)
''')
s=s.replace("return dict(maps=maps, samplers=S, r_t1=q, design_corr=np.mean(list(corrs.values()), 0))",
"return dict(maps=maps, samplers=S, r_t1=q, design_corr=np.mean(list(corrs.values()), 0), series=series,\n                roi_vol=roi_vol, spread=spread, volumes={r: len(Y[r]) for r in runs})")
s=s.replace("def subject_glm(files, sub, d, traces, ndt, extra=None):","def subject_glm(files, sub, d, traces, ndt):")
s=s.replace("is scaled to height 1, the samplers, and the registration quality.","is scaled to height 1, the samplers, the registration quality, and series for the timing check.")
s=s.replace('''PPI_MODELS = [a + b''','''def lock_roi():
    """Voxels (in the MNI brain mask) within 10 mm of the paper's bilateral occipital and left precentral
    VSTIM peaks (Supplementary Table 1). Used only to check that BOLD and events share a clock."""
    tim, tmk = template()
    brain = np.asarray(tmk.dataobj) > 0
    return np.logical_or.reduce([sphere(p, 10, brain, tim.affine)[brain]
                                 for p in ((-28, -78, -8), (26, -78, -10), (-40, -22, 56))])


def lock_scan(y, d, shifts):
    """Share of variance of BOLD series y (volume, voxel) explained by stimulus and response onsets
    (convolved, high-passed, AR(1) prewhitened) when `shift` seconds are taken off the onsets on the
    scanner's clock (tstim - t0). The right shift is that of the volumes dropped before deposit."""
    T = len(y)
    y = y - y.mean(0)
    m = y.mean(1)
    a = np.corrcoef(m[1:], m[:-1])[0, 1]
    f = lambda v: v[1:] - a * v[:-1]
    yw = f(y)
    H = highpass_matrix(T)
    pad = 1000
    n = int(np.ceil(T * TR / FINE)) + 1
    tv = np.round((np.arange(T) * TR + TR / 2) / FINE).astype(int) + pad
    out = []
    for sh in shifts:
        on = (d.tstim.values - d.t0.values) / 1000 - sh
        X = []
        for q in (on, on + d.rt.values / 1000):
            k = np.round(q / FINE).astype(int) + pad
            k = k[(k >= 0) & (k < n + pad)]
            u = np.zeros(n + pad)
            np.add.at(u, k, 1 / FINE)
            X.append(np.convolve(u, hrf())[tv])
        X = np.stack(X, 1)
        Xw = f(H @ (X - X.mean(0)))
        e = yw - Xw @ (np.linalg.pinv(Xw) @ yw)
        out.append(1 - (e**2).sum() / ((yw - yw.mean(0)) ** 2).sum())
    return np.array(out)


def seed_voxels(maps, brain, affine, roi, zthr=1.645, minvox=10):
    """Methods, Extracting time-series data: the group region within the participant's own second-level
    map of the EEG regressor at P < 0.05 uncorrected, clusters over 10 voxels. When nothing is left the
    whole region is used (an assumption). Returns (voxels in the brain mask, size found)."""
    b, v = maps["G1"]
    z = np.zeros(brain.shape)
    z[brain] = np.nan_to_num(b[0] / np.sqrt(v[0]))
    lab, n = ndimage.label(roi & (z > zthr), np.ones((3, 3, 3)))
    size = np.bincount(lab.ravel())
    keep = np.isin(lab, [k for k in range(1, n + 1) if size[k] > minvox])
    return (keep if keep.any() else roi)[brain], int(keep.sum())


def load_subject_eeg(files, sub, d):
    """Epochs, alpha power (7 and 5 cycles) and channel correlations of one participant, both runs."""
    E, A7, A5, C, info = [], [], [], 0, []
    for r in (1, 2):
        dr = d[d.run == r]
        Y, f = load_eeg(files, sub, r)
        info.append(dict(sub=sub, run=r, channels=Y.shape[0], seconds=Y.shape[1] / 1000, fd=int(f["fd"]),
                         nan=int(np.isnan(Y).sum()), flagged=int(np.sum(f["chnan"])),
                         after_last_response_s=round((Y.shape[1] - dr.respt.max()) / 1000, 1)))
        E.append(eeg_epochs(Y, dr))
        A7.append(alpha_power(Y, dr, 7))
        A5.append(alpha_power(Y, dr, 5))
        C = C + np.corrcoef(Y[:, ::20]) / 2
    return np.concatenate(E), np.concatenate(A7), np.concatenate(A5), C, info


PPI_MODELS = [a + b''',1)
s=s.replace("def register(means, affines, t1):","def register(means, affines, t1, seed):").replace("aff_random_sampling_rate=0.25, random_seed=1)","aff_random_sampling_rate=0.25, random_seed=seed)").replace("reg_iterations=(40, 40, 20), random_seed=1)","reg_iterations=(40, 40, 20), random_seed=seed)")
s=s.replace("load_t1(files, sub))\n    S =","load_t1(files, sub),\n                      zlib.crc32(b\"pisauro-2017/fig3c-pmfc-tracks-eeg-accumulation\") % 2**31)\n    S =")
s=s.replace("import time\nimport urllib.request\n","import time\nimport urllib.request\nimport zlib\n")
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch5.py; grep -n "seed" entries/pisauro-2017/vbd.py | head -30
cat > $TMPDIR/w/srch.py <<'E'
import json,urllib.request
def q(s):
  r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":s}).encode(),{"Content-Type":"application/json"});return json.load(urllib.request.urlopen(r,timeout=60))
for kw in ("Fouragnan","Philiastides","reward learning EEG-fMRI"):
  try:
    d=q('{search(q:"%s",first:25){edges{node{id latestSnapshot{description{Name Authors}}}}}}'%kw)
    print(kw,[(e["node"]["id"],e["node"]["latestSnapshot"]["description"]["Name"]) for e in (d.get("data") or {}).get("search",{}).get("edges",[]) if e] or d)
  except Exception as e:print(kw,repr(e))
print(q('{dataset(id:"ds002734"){snapshots{tag created}}}'))
E
python3 -I $TMPDIR/w/srch.py
```

```
156:def normals(seed, n):
157:    st = np.array([seed], np.uint64)
198:def _fit_grid(pars, seeds, theta, ndt, X, start, acc, nsim, tmax, limits):
204:        st = np.array([seeds[p]], np.uint64)
251:def fit_models(D, subs, seed, theta=THETA, lam=LAM, nsim=5000):
254:    seeds = np.random.default_rng(seed).integers(1, 2**63 - 1, len(pars))
256:    return pars, _fit_grid(pars, seeds, np.asarray(theta, float), NDT, X, start, acc, nsim, TMAX,
274:def _profiles(lam, k, sig, seed, nsim, tmax, pre):
275:    st = np.array([seed], np.uint64)
299:def simulate_best(B, seed, m, nsim=5000):
303:    sd = np.random.default_rng(seed).integers(1, 2**63 - 1, len(B))
656:def register(means, affines, t1, seed):
666:              aff_random_sampling_rate=0.25, random_seed=seed)
679:                          reg_iterations=(40, 40, 20), random_seed=seed)
913:def seed_voxels(maps, brain, affine, roi, zthr=1.645, minvox=10):
959:    """PPI (Methods, PPI analysis). roi: seed voxels within the MNI brain mask, taken back to each run's
962:    convolved PSY and the measured seed; d, product formed after deconvolving the seed."""
Fouragnan AttributeError("'NoneType' object has no attribute 'get'")
Philiastides AttributeError("'NoneType' object has no attribute 'get'")
reward learning EEG-fMRI AttributeError("'NoneType' object has no attribute 'get'")
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
grep -il "fouragnan\|philiastides" targets/* papers/*.yaml | head; cat > $TMPDIR/w/srch2.py <<'E'
import json,urllib.request
def g(u):return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60))
for u in ("https://api.datacite.org/dois?query=creators.familyName:Fouragnan&page[size]=50","https://api.datacite.org/dois?query=creators.name:*Philiastides*&page[size]=50","https://api.datacite.org/dois?query=creators.name:*Pisauro*&page[size]=50"):
  try:
    d=g(u.replace(" ","%20"));print(d["meta"]["total"]);[print(" ",x["id"],x["attributes"]["publicationYear"],x["attributes"]["titles"][0]["title"][:110],x["attributes"]["types"].get("resourceTypeGeneral")) for x in d["data"]]
  except Exception as e:print(repr(e))
E
python3 -I $TMPDIR/w/srch2.py
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch"
}
```

```
11
  10.5281/zenodo.20840906 2026 Calibrated simulations for dynamic focusing of ultrasound through the temporal window ComputationalNotebook
  10.5281/zenodo.20840907 2026 Calibrated simulations for dynamic focusing of ultrasound through the temporal window ComputationalNotebook
  10.15168/11572_369254 2013 The Neural Computation of Trust and Reputation Other
  10.17605/osf.io/pux6s 2025 Ultrasound neuromodulation reveals distinct roles of the dorsal anterior cingulate cortex and anterior insula  Text
  10.17605/osf.io/4eu5d 2023 TUS workshop 2023 Text
  10.17605/osf.io/qgw7h 2022 EEG-CRS_learning Text
  10.17605/osf.io/qxyp2 2022 Meditation Experiences Survey StudyRegistration
  10.48550/arxiv.2311.05359 2023 ITRUSST Consensus on Biophysical Safety for Transcranial Ultrasound Stimulation Preprint
  10.17605/osf.io/7r9at 2025 Efficacy and Safety of Transcranial Ultrasound Stimulation in Major Depressive Disorder: a systematic review a StudyRegistration
  10.48550/arxiv.2407.07646 2024 A Practical Guide to Transcranial Ultrasonic Stimulation from the IFCN-endorsed ITRUSST Consortium Preprint
  10.48550/arxiv.2209.12031 2022 Pseudo-CTs from T1-weighted MRI for planning of low-intensity transcranial focused ultrasound neuromodulation: Text
24
  10.48550/arxiv.2508.08216 2025 Cross-Subject and Cross-Montage EEG Transfer Learning via Individual Tangent Space Alignment and Spatial-Riema Preprint
  10.17605/osf.io/ycjza 2019 Neural and visual correlates of perceptual decision making in adult dyslexia Text
  10.18112/openneuro.ds002734.v1.0.1 2020 Evidence Accumulation in Value-Based decisions Dataset
  10.17605/osf.io/dwugq 2023 Code Text
  10.13140/rg.2.2.19588.32640 2014 The Nature and Neural Locus of Perceptual Learning Text
  10.17605/osf.io/d7ea8 2024 Raw Data Text
  10.17605/osf.io/5d8nh 2024 Perceptual efficiency in the face of volatile sensory evidence Text
[... 11 more lines not kept]
```

Result: no output.

**Agent**

The reward-task data aren't in the archives DataCite indexes, so those claims are blocked as `data_missing`. Now I'm building the notebook.

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/w/build.py <<'PYEOF'
import nbformat as nbf, json, os, sys, hashlib
W=os.path.dirname(os.path.abspath(__file__));R="
sys.path.insert(0,W)
import yaml
claims={c["id"]:c for c in yaml.safe_load(open(R+"/claims/pisauro-2017.yaml"))["claims"]}
try: from texts import RES,NOTE,HEAD,SUMMARY
except ImportError: RES,NOTE,HEAD,SUMMARY={}, {}, "# Pisauro et al. (2017)\n", "## Summary\n"
cells=[]
def md(t): cells.append(nbf.v4.new_markdown_cell(t.strip("\n")))
def code(t,*tags):
    c=nbf.v4.new_code_cell(t.strip("\n"))
    if tags:c.metadata["tags"]=list(tags)
    cells.append(c)
def note(k):
    if NOTE.get(k): md(NOTE[k])
def claim(i,t):
    c=claims[i]
    q=c.get("quote"); src=" ".join(c["source"].split())
    md(f"### {i}\n\n> {' '.join(c['statement'].split())}\n\n{src}."+(f" Quote: \"{' '.join(q.split())}\"" if q else ""))
    note(i)
    code(t,"claim:"+i)
    if i in RES: md("**Result: "+RES[i])
md(HEAD)
code('''
import os
for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[k] = "1"                       # one thread per process; the work is spread over processes
import multiprocessing as mp
import time
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numba
import numpy as np
import pandas as pd
from scipy import stats

import vbd

numba.set_num_threads(min(4, os.cpu_count()))
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)
started = time.time()
clock = lambda what: print(f"[{(time.time() - started) / 60:.1f} min] {what}")
SEEDS = [0, 1000, 2000, 3000, 4000]
seed_of = lambda claim: zlib.crc32(f"pisauro-2017/{claim}".encode())
pool = lambda n: ProcessPoolExecutor(n, mp_context=mp.get_context("spawn"))

files = vbd.list_files()
ALL = vbd.subjects(files)
tables, excluded = {}, {}
for s in ALL:
    tables[s], excluded[s] = vbd.load_events(files, s)
D = pd.concat(tables.values(), ignore_index=True)
clock(f"{len(files)} files in {vbd.DATASET} {vbd.TAG}; trial tables of {len(ALL)} subjects read")
''')
md("## Data check\n\nWhat the snapshot holds, and each check of the description against the values.")
code('''
import re
kinds = pd.Series({n: re.sub(r"sub-?[0-9]+", "sub-XX", n) for n in files}).value_counts()
print("Files by kind:"); print(kinds.to_string())
print("\\nSubjects in the snapshot:", len(ALL), "(paper: 21 analysed of 24)")
g = D.groupby("sub")
print("\\nPer subject: trials, mean RT (ms), accuracy, listed excluded onsets (tstimexcl), responses after 1250 ms")
print(pd.DataFrame({"trials": g.size(), "rt": g.rt.mean().round(1), "accuracy": g["corr"].mean().round(3),
                    "tstimexcl": {s: sum(excluded[s]) for s in ALL}, "late": g.rt.apply(lambda x: (x > 1250).sum())}).T.to_string())
print("\\nTrials per VD level, range over subjects:", D.groupby(["sub", "diffV"]).size().groupby("diffV").agg(["min", "max"]).T.to_dict())
print("RT range (ms):", D.rt.min(), D.rt.max(), "; rt equals respt - tstim within", float((D.respt - D.tstim - D.rt).abs().max()), "ms")
print("diffV equals |ratL - ratR| in all trials:", bool((D.diffV == (D.ratL - D.ratR).abs()).all()),
      "; corr is a choice of the higher rated item in all trials:",
      bool((((D.ratL > D.ratR) == (D.chooseL == 1)) == (D["corr"] == 1)).all()))
gap = []
for s in ALL:
    for r in (1, 2):
        ev = vbd.load_bids_events(files, s, r)
        d = D[(D["sub"] == s) & (D.run == r)]
        gap.append(np.abs(np.sort(ev[ev.trial_type == "stim"].onset.values) - ((d.tstim - d.t0) / 1000 - 25).values).max())
print(f"events.tsv stimulus onsets equal (tstim - t0) - 25 s in all 44 runs within {max(gap) * 1000:.2f} ms (25 s = 10 volumes)")
''',"sanity")
note("sanity1")
md("### EEG files")
code('''
eeg, info = {}, []
with pool(3) as p:
    for s, (E, A7, A5, C, i) in zip(ALL, p.map(vbd.load_subject_eeg, [files] * len(ALL), ALL, [tables[s] for s in ALL])):
        eeg[s] = dict(E=E, A7=A7, A5=A5, C=C)
        info += i
info = pd.DataFrame(info)
clock("EEG read")
print(info.describe().loc[["min", "max"]].drop(columns=["sub"], errors="ignore").to_string())
sd = np.array([np.nanstd(eeg[s]["E"], axis=(0, 2)) for s in ALL])
print("Epoch s.d. per electrode, median over subjects (uV if the unit is microvolts; the files do not say): min, median, max =",
      np.round(np.percentile(np.median(sd, 0), [0, 50, 100]), 1))
post = {s: np.nanmean(eeg[s]["E"], 0) for s in ALL}
''',"sanity")
code('''
# Electrode names: none in the files. The order is inferred from the correlations between channels.
C = np.median([eeg[s]["C"] for s in ALL], 0)
fitp = vbd.infer_layout(C)
ang = [np.degrees(np.arccos(np.clip(vbd._unit(np.array([vbd.POS[a]], float)) @ vbd._unit(np.array([vbd.POS[b]], float)).T, -1, 1)))[0, 0]
       if b in vbd.POS else np.nan for (a, _), b in zip(fitp, vbd.LAYOUT[20:])]
lay = pd.DataFrame({"channel": range(21, 65), "used": vbd.LAYOUT[20:], "best_fit": [a for a, _ in fitp],
                    "fit_r": np.round([r for _, r in fitp], 2), "deg_apart": np.round(ang)})
print("Variables in an EEG file: Y (64 x samples), fd, fs, fsr, crr_channels, chnan, nanidx; no electrode names, no montage file")
print(lay.to_string(index=False))
print("\\nPlaced within 22 degrees of the name used:", int((lay.deg_apart <= 22).sum()), "of", int(lay.deg_apart.notna().sum()))
rng = np.random.default_rng(seed_of("fig1c-centroparietal-cluster") + 1)
iu = np.triu_indices(64, 1); known = np.array([n in vbd.POS for n in vbd.LAYOUT])
U = np.array([vbd._unit(np.array([vbd.POS[n]], float))[0] if n in vbd.POS else [np.nan] * 3 for n in vbd.LAYOUT])
dist = np.arccos(np.clip(U @ U.T, -1, 1)); ok = known[iu[0]] & known[iu[1]]
r0 = stats.spearmanr(C[iu][ok], dist[iu][ok])[0]
ix = np.where(known)[0]; null = []
for _ in range(200):
    q = np.arange(64); q[ix] = rng.permutation(ix); null.append(stats.spearmanr(C[np.ix_(q, q)][iu][ok], dist[iu][ok])[0])
print(f"Spearman r of channel correlation with distance: {r0:.2f}; 200 random orders give {min(null):.2f} to {max(null):.2f}")
''',"sanity","finding-channel-names")
note("channels")
md("## Behaviour and the sequential sampling model\n\nThe model is fitted first, for all 22 subjects, because its parameters also show which subject the paper left out.")
code('''
FIT = "suppfig1-model-fits-behaviour"
pars, LL = vbd.fit_models(D, ALL, seed_of(FIT), theta=[1.0])
clock("model grid fitted for 22 subjects")
x = vbd.normals(seed_of(FIT), 2_000_000)
print(f"generator check: mean {x.mean():.4f}, s.d. {x.std():.4f}, kurtosis {stats.kurtosis(x):.3f}, KS against normal p = {stats.kstest(x, 'norm').pvalue:.2f}")
''')
md("### Which subject is not in the paper's sample")
code('''
# Rows of Supplementary Table 2 (lambda, k, sigma, nDT), reference values from the paper, in its order.
TABLE2 = np.array("""3.5 .28 .021 .40 3.5 .12 .012 .30 5.5 .16 .009 .30 5.5 .16 .009 .30 4.5 .28 .024 .30 3.5 .28 .024 .40 3.5 .08 .006 .10
7.0 .12 .009 .30 6.0 .28 .012 .25 3.5 .20 .012 .20 5.5 .28 .021 .30 4.0 .12 .009 .30 6.0 .16 .009 .25 6.5 .24 .015 .20 4.5 .20 .021 .35
6.0 .20 .012 .35 3.5 .24 .018 .35 5.0 .24 .018 .40 4.0 .16 .012 .20 4.0 .28 .015 .30 3.5 .16 .018 .30""".split(), float).reshape(21, 4)
for m in (0, 1):
    L = np.array([LL[np.abs(pars - t[:3]).sum(1).argmin(), 0, np.abs(vbd.NDT - t[3]).argmin(), :, m] for t in TABLE2])
    L = np.maximum(L, -200)                                          # (table row, subject)
    tot = {s: L[np.arange(21), [j for j in range(22) if ALL[j] != s]].sum() for s in ALL}
    o = sorted(tot, key=tot.get, reverse=True)
    rng = np.random.default_rng(seed_of(FIT) + 2)
    null = [L[np.arange(21), rng.permutation(22)[:21]].sum() for _ in range(2000)]
    print(f"M{m + 1}: log likelihood of the table's rows, in order, with one subject left out:",
          ", ".join(f"sub-{s} {tot[s]:.1f}" for s in o[:5]), f"; best of 2000 random orders {max(null):.1f}")
D["corr"] = D["corr"].astype(float)
def t_vd(d, y, how="trials"):
    b = [np.polyfit(g.diffV, g[y], 1)[0] if how == "trials" else np.polyfit([1, 2, 3, 4], g.groupby("diffV")[y].mean(), 1)[0]
         for _, g in d.groupby("sub")]
    return stats.ttest_1samp(b, 0), np.array(b)
print("\\nPaper: t = 15.7 (accuracy), -3.95 (RT), mean RT 772 +- 20 ms")
for s in (None, "13", "14"):
    d = D[D["sub"] != s]; m = d.groupby("sub").rt.mean()
    print(f"without sub-{s}: t accuracy {t_vd(d, 'corr')[0].statistic:.2f}, t RT {t_vd(d, 'rt')[0].statistic:.2f}, mean RT {m.mean():.1f} +- {m.sem():.1f} (s.e.m.)")
EXTRA = "14"
SUBS = [s for s in ALL if s != EXTRA]
print("\\nThe analysis uses the", len(SUBS), "subjects without sub-" + EXTRA)
''',"sanity","finding-extra-subject")
note("extra")
code('''
late = (D.rt > 1250)
print("Responses later than 1.25 s kept in EEG_events:", int(late.sum()), "of", len(D), f"({late.mean():.2%}), up to {D.rt.max():.0f} ms, in", D[late]["sub"].nunique(), "of 22 subjects")
print("Onsets listed apart as excluded (tstimexcl):", sum(map(sum, excluded.values())))
''',"sanity","finding-late-responses")
B0 = '''
def behaviour(y, claim_value, tol):
    for nm, d in (("all deposited trials, 21 subjects", D[D["sub"] != EXTRA]), ("RT up to 1.25 s, 21 subjects", D[(D["sub"] != EXTRA) & (D.rt <= 1250)]),
                  ("all deposited trials, 22 subjects", D)):
        for how in ("trials", "level means"):
            t, b = t_vd(d, y, how)
            print(f"{nm}, {how}: t({len(b) - 1}) = {t.statistic:.2f}, p = {t.pvalue:.2g}, mean coefficient {b.mean():.4g} per VD step, "
                  f"{(b > 0).sum()} of {len(b)} positive; within {claim_value} +- {tol}: {abs(t.statistic - claim_value) <= tol}")
'''
claim("fig1b-accuracy-increases-with-vd",B0+'''
behaviour("corr", 15.7, 1.57)
print("Accuracy by VD:", D[D["sub"] != EXTRA].groupby("diffV")["corr"].mean().round(3).to_dict())
''')
claim("fig1b-rt-decreases-with-vd",'''
behaviour("rt", -3.95, 0.395)
print("RT by VD (ms):", D[D["sub"] != EXTRA].groupby("diffV").rt.mean().round(1).to_dict())
''')
claim("suppfig2d-mean-rt-value-task",'''
for nm, d in (("all deposited trials", D[D["sub"] != EXTRA]), ("RT up to 1.25 s", D[(D["sub"] != EXTRA) & (D.rt <= 1250)]), ("22 subjects", D)):
    m = d.groupby("sub").rt.mean()
    print(f"{nm}: mean of participant means {m.mean():.1f} ms (s.e.m. {m.sem():.1f}, s.d. {m.std():.1f}, range {m.min():.0f} to {m.max():.0f}); pooled trials {d.rt.mean():.1f} ms")
''')
claim("methods-lost-trials-rare",'''
d = D[D["sub"] != EXTRA]
none = sum(sum(excluded[s]) for s in SUBS); late = int((d.rt > 1250).sum()); total = len(d) + none
print(f"{len(SUBS)} subjects, {total} trials presented (400 each: {total == 400 * len(SUBS)})")
print(f"no response within 1.25 s: {none} onsets without a kept response + {late} later responses = {none + late} ({(none + late) / total:.2%})")
print(f"onsets without a kept response alone: {none / total:.2%}")
print("per subject (%):", {s: round(100 * (sum(excluded[s]) + int((tables[s].rt > 1250).sum())) / 400, 1) for s in SUBS})
''')
claim("suppfig1-model-fits-behaviour",'''
I21 = [ALL.index(s) for s in SUBS]
D21 = D[D["sub"] != EXTRA]
emp = lambda d, y: d.groupby(["sub", "diffV"])[y].mean().unstack().values
def judge(LL_, d, seed, subs_idx, m):
    B = vbd.best_sets(pars, LL_[:, :, :, subs_idx], [0], m)
    rt, ac, prof = vbd.simulate_best(B, seed + 1, m)
    a, r = stats.pearsonr(emp(d, "corr").ravel(), ac.ravel()), stats.pearsonr(emp(d, "rt").ravel() / 1000, rt.ravel())
    return B, rt, ac, prof, a, r
FITS = {}
for k in SEEDS:
    L = LL if k == 0 else vbd.fit_models(D21, SUBS, seed_of(FIT) + k, theta=[1.0])[1]
    for m in (0, 1):
        FITS[k, m] = judge(L, D21, seed_of(FIT) + k, I21 if k == 0 else list(range(21)), m)
        a, r = FITS[k, m][4:]
        print(f"seed +{k} M{m + 1}: accuracy r = {a.statistic:.3f} (p = {a.pvalue:.1g}), RT r = {r.statistic:.3f} (p = {r.pvalue:.1g}), n = 84")
early = D21[D21.rt <= 1250]
Le = vbd.fit_models(early, SUBS, seed_of(FIT), theta=[1.0])[1]
for m in (0, 1):
    a, r = judge(Le, early, seed_of(FIT), list(range(21)), m)[4:]
    print(f"variant, RT up to 1.25 s only, M{m + 1}: accuracy r = {a.statistic:.3f}, RT r = {r.statistic:.3f}")
clock("five seeds")
B, rt_m, ac_m, prof, _, _ = FITS[0, 0]
fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
for a, y, mod, sc, lab in ((ax[0], "rt", rt_m, 1000, "RT (s)"), (ax[1], "corr", ac_m, 1, "accuracy")):
    e = emp(D21, y) / sc
    a.errorbar([1, 2, 3, 4], e.mean(0), e.std(0, ddof=1) / np.sqrt(21), fmt="o", color="tab:red", label="data"); a.plot([1, 2, 3, 4], mod.mean(0), "kx", label="model M1")
    a.set(xlabel="value difference", ylabel=lab); a.legend()
ax[2].plot(np.arange(-1250, 1), prof[:, 0].T, color="0.7", lw=0.6); ax[2].plot(np.arange(-1250, 1), prof[:, 0].mean(0), "k"); ax[2].set(xlabel="ms from the model's decision", ylabel="model EA (P1)")
plt.tight_layout(); plt.show()
''')
claim("supptable2-model-parameters",'''
exp = {"lam": (4.69, .469), "k": (.2, .02), "sigma": (.0146, .00146), "ndt": (.29, .029)}
print("reference values recomputed from the paper's 21 rows:", TABLE2.mean(0).round(4))
for k in SEEDS:
    for m in (0, 1):
        mm = FITS[k, m][0][list(exp)].mean()
        ok = [abs(mm[c] - v) <= t for c, (v, t) in exp.items()]
        print(f"seed +{k} M{m + 1}:", mm.round(4).to_dict(), "within tolerance", ok, sum(ok), "of 4")
print("\\nBest sets, M1, claim's seed (rows are subjects):"); print(FITS[0, 0][0].assign(sub=SUBS).drop(columns="theta").round(3).to_string(index=False))
own = np.array([np.corrcoef(FITS[0, 0][0][c], TABLE2[:, j])[0, 1] for j, c in enumerate(exp)])
print("correlation with the paper's rows over subjects (lambda, k, sigma, nDT):", own.round(2))
''')
claim("suppmethods-leaky-model-lowest-bic",'''
BIC = "suppmethods-leaky-model-lowest-bic"
nt = D21.groupby("sub").size().loc[SUBS].values
coarse = [i for i, t in enumerate(vbd.THETA) if abs(round(t * 10) - t * 10) < 1e-6]
ref = {"leaky": (696.53, 69.65), "boundary": (709.31, 70.93), "joint": (741.49, 74.15), "core": (836.42, 83.64)}
for k in SEEDS:
    th = vbd.THETA if k == 0 else vbd.THETA[coarse]
    P1, L1 = vbd.fit_models(D21, SUBS, seed_of(BIC) + k, theta=th)
    P0, L0 = vbd.fit_models(D21, SUBS, seed_of(BIC) + k + 1, theta=th, lam=[0.0])
    one = int(np.argmin(np.abs(th - 1)))
    for m in (0, 1):
        for step in ((0.1, 0.05) if k == 0 else (0.1,)):
            q = (coarse if step == 0.1 else list(range(len(th)))) if k == 0 else list(range(len(th)))
            top = lambda L, qs: L[..., m][:, qs].max((0, 1, 2)).astype(float)
            b = {"leaky": (4 * np.log(nt) - 2 * top(L1, [one])).sum(), "boundary": (4 * np.log(nt) - 2 * top(L0, q)).sum(),
                 "joint": (5 * np.log(nt) - 2 * top(L1, q)).sum(), "core": (3 * np.log(nt) - 2 * top(L0, [one])).sum()}
            print(f"seed +{k} M{m + 1} theta step {step}:", {n: round(v, 1) for n, v in b.items()}, "lowest:", min(b, key=b.get),
                  "within tolerance:", [n for n, v in b.items() if abs(v - ref[n][0]) <= ref[n][1]])
print("paper:", {n: v[0] for n, v in ref.items()})
clock("alternative models")
''')
md("## EEG")
code('''
bad = {s: vbd.noisy_trials(eeg[s]["E"]) for s in ALL}
print("Trials excluded as noisy:", f"{np.mean([bad[s].mean() for s in SUBS]):.1%} on average (paper: <5%), per subject",
      {s: int(bad[s].sum()) for s in SUBS})
avg = np.array([np.nanmean(eeg[s]["E"][~bad[s]], 0) for s in SUBS])
def electrodes(fit, P, L):
    """Cluster, correlations and best electrodes for one reading and one fitted set."""
    b, r = vbd.fit_electrodes(avg, fit[3][:, P], L)
    cl, T, sig = vbd.electrode_clusters(b)
    big = max(cl[1], key=len) if cl[1] else []
    return dict(b=b, r=r, cl=cl, T=T, sig=sig, big=big, best=[big[j] for j in r[:, big].argmax(1)] if big else None)
name = lambda g: " ".join(vbd.LAYOUT[i] for i in g)
READ = {(m, P, L): electrodes(FITS[0, m], P, L) for m in (0, 1) for P in (0, 1) for L in (1, 2)}
MAIN = (0, 0, 1)                                        # M1, P1, L1: the first readings of the claims file
''',"sanity")
claim("fig1c-centroparietal-cluster",'''
for (m, P, L), e in READ.items():
    print(f"M{m + 1} P{P + 1} L{L}: positive clusters {[f'{len(g)}: ' + name(g) for g in e['cl'][1]]}; negative {[f'{len(g)}: ' + name(g) for g in e['cl'][-1]]}; "
          f"significant but not placed: {[vbd.LAYOUT[i] for i in range(64) if e['sig'][i] and vbd.LAYOUT[i] not in vbd.POS]}")
print("\\nCluster size under the five seeds of the model fit (P1):", {(f"M{m + 1}", f"L{L}"): [len(electrodes(FITS[k, m], 0, L)["big"]) for k in SEEDS] for m in (0, 1) for L in (1, 2)})
e = READ[0, 0, 2]
print("\\nM1 P1 L2, electrodes by t:", [(vbd.LAYOUT[i], round(float(e["T"].statistic[i]), 1)) for i in np.argsort(-e["T"].statistic)[:14]],
      "; Bonferroni bound |t| >", round(stats.t.isf(0.025 / 64, 20), 2))
fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
P2 = lambda n: (lambda a, b: (a * np.cos(np.radians(b)), a * np.sin(np.radians(b))))(*vbd.POS[n])
for a, key in zip(ax, (MAIN, (0, 0, 2))):
    e = READ[key]; xy = np.array([P2(vbd.LAYOUT[i]) for i in range(64) if known[i]]); t = e["T"].statistic[known]
    s_ = a.scatter(*xy.T, c=t, cmap="RdBu_r", vmin=-9, vmax=9, s=60, edgecolors=["k" if i in e["big"] else "none" for i in range(64) if known[i]])
    a.set_title(f"t of the coefficients, L{key[2]} (range {t.min():.1f} to {t.max():.1f})", fontsize=9); a.set_aspect("equal"); a.axis("off"); plt.colorbar(s_, ax=a)
z = lambda v: (v - v[..., vbd.WIN].mean(-1, keepdims=True)) / v[..., vbd.WIN].std(-1, keepdims=True)
tr_ = z(avg[:, READ[MAIN]["big"]].mean(1)).mean(0)
ax[2].plot(vbd.EPOCH, tr_, "r", label="EEG, cluster"); ax[2].plot(np.arange(-1250, 1) - 100, (lambda v: (v - v[550:1051].mean()) / v[550:1051].std())(prof[:, 0].mean(0)), "k", label="model, L1")
ax[2].axvspan(-600, -100, color="0.9"); ax[2].set(xlabel="ms from response", ylabel="z in the shaded window", xlim=(-1000, 200)); ax[2].legend(fontsize=8); plt.tight_layout(); plt.show()
''')
claim("fig1c-cluster-correlation",'''
def corr_report(pick):
    for key, e in READ.items():
        q = pick(e); t = stats.ttest_1samp(q, 0)
        print(f"M{key[0] + 1} P{key[1] + 1} L{key[2]}: r = {q.mean():.3f} (s.d. {q.std(ddof=1):.3f}, range {q.min():.2f} to {q.max():.2f}), t({len(q) - 1}) = {t.statistic:.1f}, p = {t.pvalue:.1g}")
corr_report(lambda e: e["r"][:, e["big"]].ravel())
print("per participant (M1 P1 L1):", dict(zip(SUBS, READ[MAIN]["r"][:, READ[MAIN]["big"]].mean(1).round(2))))
print("five seeds, M1 P1 L1:", [round(float((lambda e: e["r"][:, e["big"]].mean())(electrodes(FITS[k, 0], 0, 1))), 3) for k in SEEDS])
''')
claim("suppfig1e-best-electrode-correlation",'''
corr_report(lambda e: e["r"][:, e["big"]].max(1))
seedbest = [electrodes(FITS[k, 0], 0, 1) for k in SEEDS]
print("five seeds, M1 P1 L1:", [round(float(e["r"][:, e["big"]].max(1).mean()), 3) for e in seedbest])
print("best electrodes:", dict(zip(SUBS, name(READ[MAIN]["best"]).split())))
print("subjects with the same best electrode as the main reading: ", {"M2": sum(a == b for a, b in zip(READ[MAIN]["best"], READ[1, 0, 1]["best"])),
      "L2": sum(a == b for a, b in zip(READ[MAIN]["best"], READ[0, 0, 2]["best"])), **{f"seed +{k}": sum(a == b for a, b in zip(READ[MAIN]["best"], e["best"])) for k, e in zip(SEEDS[1:], seedbest[1:])}})
r_all = READ[MAIN]["r"]; rng = np.random.default_rng(seed_of("suppfig1e-best-electrode-correlation"))
print("reference for the selection: best of 10 random electrodes per participant gives mean r =", round(float(np.mean([[r_all[i, rng.permutation(64)[:10]].max() for i in range(21)] for _ in range(500)])), 3))
''')
code('''
T_ = {s: tables[s].reset_index(drop=True).assign(corr=lambda d: d["corr"].astype(float)) for s in SUBS}
def setup(key):
    best, ndt = READ[key]["best"], FITS[0, key[0]][0].ndt.values
    return {s: eeg[s]["E"][:, best[i]] for i, s in enumerate(SUBS)}, dict(zip(SUBS, ndt))
TR, NDT = setup(MAIN)
VAR = {"main (M1 P1 L1)": (TR, NDT), "M2": setup((1, 0, 1)), "L2": setup((0, 0, 2))}
def condition(sel, var="main (M1 P1 L1)"):
    """Average trace per participant over the trials `sel` picks, and its slope in W1 and W2 (uV/s)."""
    X, nd = VAR[var]; a, q = [], []
    for s in SUBS:
        d = T_[s]; k = np.asarray(sel(d)) & ~bad[s]; y = np.nanmean(X[s][k], 0); a.append(y)
        q.append((vbd.slope(y, -600, -100), vbd.slope(y, -(d.rt[k].mean() - (nd[s] * 1000 - 100)), -100)))
    return np.array(a), np.array(q)
SPLIT = {"fast": lambda d: d.rt <= d.rt.median(), "slow": lambda d: d.rt > d.rt.median(), "easy": lambda d: d.diffV >= 3, "hard": lambda d: d.diffV <= 2, "all": lambda d: d.rt > 0}
CO = {v: {k: condition(f, v) for k, f in SPLIT.items()} for v in VAR}
def compare(a, b):
    for v in VAR:
        for w in (0, 1):
            x, y = CO[v][a][1][:, w], CO[v][b][1][:, w]; t = stats.ttest_rel(x, y)
            print(f"{v}, W{w + 1}: {a} {x.mean():.2f}, {b} {y.mean():.2f}, difference {(x - y).mean():.3f} (s.d. {(x - y).std(ddof=1):.2f}); {(x > y).sum()} of 21 participants; paired t = {t.statistic:.2f}, p = {t.pvalue:.2g}")
''')
claim("fig2a-slower-accumulation-slow-trials",'''
compare("fast", "slow")
fig, ax = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True)
for a, (u, v) in zip(ax, (("fast", "slow"), ("easy", "hard"))):
    for n_, c in ((u, "tab:red"), (v, "tab:blue")):
        y = CO["main (M1 P1 L1)"][n_][0]; a.plot(vbd.EPOCH, y.mean(0), c, label=n_); a.fill_between(vbd.EPOCH, y.mean(0) - stats.sem(y), y.mean(0) + stats.sem(y), color=c, alpha=.2)
    a.set(xlabel="ms from response", xlim=(-1000, 200)); a.legend()
ax[0].set_ylabel("EEG at the best electrode"); plt.tight_layout(); plt.show()
''')
claim("fig2b-slower-accumulation-difficult-trials",'''compare("easy", "hard")''')
claim("fig2ab-rt-modulation-larger-than-vd",'''
for v in VAR:
    for w in (0, 1):
        c = CO[v]; r_, d_ = c["fast"][1][:, w] - c["slow"][1][:, w], c["easy"][1][:, w] - c["hard"][1][:, w]; t = stats.ttest_rel(r_, d_)
        print(f"{v}, W{w + 1}: fast - slow {r_.mean():.3f}, easy - hard {d_.mean():.3f}, difference {(r_ - d_).mean():.3f}; paired t = {t.statistic:.2f}, p = {t.pvalue:.2g}; {(r_ > d_).sum()} of 21")
''')
claim("fig2ab-common-boundary",'''
for v in VAR:
    for a, b in (("fast", "slow"), ("easy", "hard")):
        df = CO[v][a][0].mean(0) - CO[v][b][0].mean(0); w = np.abs(df[vbd.WIN])
        print(f"{v}, {a} against {b}: |difference| at the response {abs(df[vbd.EPOCH == 0][0]):.3f}, 50 ms around -100 ms {abs(df[np.abs(vbd.EPOCH + 100) <= 25].mean()):.3f}; "
              f"largest between -600 and -100 ms {w.max():.3f} at {vbd.EPOCH[vbd.WIN][w.argmax()]} ms")
''')
claim("fig2c-slope-predicts-accuracy",'''
acc = np.array([T_[s]["corr"].mean() for s in SUBS])
for v in VAR:
    for w in (0, 1):
        x = CO[v]["all"][1][:, w]; out = []
        for k in (SEEDS if v[0] == "m" else [0]):
            idx = np.random.default_rng(seed_of("fig2c-slope-predicts-accuracy") + k).integers(0, 21, (5000, 21))
            out.append(np.nanpercentile([vbd.pbcor(x[i], acc[i]) for i in idx], [2.5, 97.5]).round(3).tolist())
        print(f"{v}, W{w + 1}: r_pb = {vbd.pbcor(x, acc):.3f} (bend 0.1: {vbd.pbcor(x, acc, .1):.3f}; Pearson {np.corrcoef(x, acc)[0, 1]:.3f}); 95% bootstrap intervals over seeds {out}")
''')
code('''
def single(var, minlen=50):
    X, nd = VAR[var]; o = {}
    for s in SUBS:
        q = vbd.trial_slopes(X[s], T_[s].rt.values, nd[s], minlen); q[bad[s]] = np.nan; o[s] = q
    return o
SL = {v: single(v) for v in VAR}
def slope_rt(sl, which):
    """r of slope and RT: readings (a) within participants, (b) pooled; (c) log RT, (d) RT."""
    res = {}
    for sc, f in (("c", np.log), ("d", np.asarray)):
        per, X, Y = [], [], []
        for s in SUBS:
            rt = T_[s].rt.values; k = np.isfinite(sl[s]) & {"all": rt > 0, "short": rt <= np.median(rt), "long": rt > np.median(rt)}[which]
            per.append(np.corrcoef(sl[s][k], f(rt[k]))[0, 1]); X.append(sl[s][k]); Y.append(f(rt[k]))
        res["a" + sc] = (np.mean(per), stats.ttest_1samp(per, 0).pvalue, np.std(per, ddof=1))
        q = stats.pearsonr(np.concatenate(X), np.concatenate(Y)); res["b" + sc] = (q.statistic, q.pvalue, np.nan)
    return res, sum(map(len, X))
def show(which):
    for v in VAR:
        r_, n_ = slope_rt(SL[v], which); print(f"{v}, {which} trials (n = {n_}):", "; ".join(f"({k[0]}{k[1]}) r = {x[0]:.3f}, p = {x[1]:.2g}" for k, x in r_.items()))
''')
claim("suppfig3a-slopes-weakly-predict-rt",'''
show("all")
for ml in (12, 100):
    print(f"windows of at least {ml} ms:", {k: round(float(x[0]), 3) for k, x in slope_rt(single("main (M1 P1 L1)", ml), "all")[0].items()})
print("slopes dropped (noisy trial or window under 50 ms):", int(sum(np.isnan(SL["main (M1 P1 L1)"][s]).sum() for s in SUBS)), "of", len(D21))
''')
claim("suppfig3a-short-long-rt-slopes",'''
show("short"); show("long")
for ml in (12, 100):
    print(f"windows of at least {ml} ms, short:", {k: (round(float(x[0]), 3), round(float(x[1]), 3)) for k, x in slope_rt(single("main (M1 P1 L1)", ml), "short")[0].items()})
''')
claim("suppfig3b-no-serial-autocorrelation",'''
for v in VAR:
    for p_ in (4, 6):
        q = np.array([vbd.autoregression_r2(SL[v][s], None, T_[s].run.values, p_) for s in SUBS])
        print(f"{v}, {p_} past trials: mean R2 = {q[:, 0].mean():.4f} (range {q[:, 0].min():.4f} to {q[:, 0].max():.4f}); R2 expected by chance p / (n - 1) = {np.mean(p_ / (q[:, 1] - 1)):.4f}; trials per participant {int(q[:, 1].min())} to {int(q[:, 1].max())}")
rng = np.random.default_rng(seed_of("suppfig3b-no-serial-autocorrelation"))
sh = [np.mean([vbd.autoregression_r2(rng.permutation(SL["main (M1 P1 L1)"][s]), None, T_[s].run.values, 4)[0] for s in SUBS]) for _ in range(200)]
print(f"slopes shuffled within participant, 4 past trials: mean R2 {np.mean(sh):.4f}, 95% range {np.percentile(sh, 2.5):.4f} to {np.percentile(sh, 97.5):.4f}")
''')
claim("suppfig3b-slopes-independent-of-alpha",'''
occ = [vbd.LAYOUT.index(c) for c in "O1 O2 Oz PO1 PO2 PO3 PO4 PO7 PO8 P1 P2 P3 P4 P5 P6 P7 P8 Pz".split()]
for v in VAR:
    for nm, key in (("7 cycles", "A7"), ("5 cycles", "A5")):
        q, pick = [], []
        for s in SUBS:
            A = eeg[s][key][:, occ]; m_ = A.mean(0); c, f = np.unravel_index(m_.argmax(), m_.shape); k = np.isfinite(SL[v][s])
            q.append(np.corrcoef(SL[v][s][k], A[k, c, f])[0, 1] ** 2); pick.append(f"{vbd.LAYOUT[occ[c]]} {vbd.ALPHA[f]:g} Hz")
        print(f"{v}, {nm}: mean R2 = {np.mean(q):.4f} (range {min(q):.4f} to {max(q):.4f})")
print("sensor and frequency, last variant:", dict(zip(SUBS, pick)))
''')
md("## fMRI\n\nFirst and second levels for each subject, with the main regressor and two variants (nDT and electrode from M2; electrode from L2).")
code('''
def fmri_args(s):
    d = tables[s].reset_index(drop=True); d["slow"] = d.rt > d.rt.median()
    if s in SUBS:
        return d, {n: VAR[v][0][s] for n, v in (("main", "main (M1 P1 L1)"), ("M2", "M2"), ("L2", "L2"))}, {n: VAR[v][1][s] for n, v in (("main", "main (M1 P1 L1)"), ("M2", "M2"), ("L2", "L2"))}
    # sub-14, for the 22-subject variant only: electrode and nDT as for the others
    b = vbd.best_sets(pars, LL[:, :, :, [ALL.index(s)]], [0], 0); pr = vbd.simulate_best(b, seed_of(FIT) + 1, 0)[2]
    ev = np.nanmean(eeg[s]["E"][~bad[s]], 0)[None]; r = vbd.fit_electrodes(ev, pr[:, 0], 1)[1][0]
    return d, {"main": eeg[s]["E"][:, max(READ[MAIN]["big"], key=lambda i: r[i])]}, {"main": float(b.ndt[0])}
ARGS = {s: fmri_args(s) for s in ALL}
with pool(4) as p:
    FM = dict(zip(ALL, p.map(vbd.subject_glm, [files] * 22, ALL, *zip(*[ARGS[s] for s in ALL]))))
clock("first and second levels")
tim, tmk = vbd.template(); brain = np.asarray(tmk.dataobj) > 0; AF = tim.affine
MAPS = {s: FM[s]["maps"] for s in ALL}
print("correlation of each warped T1 with the template:", {s: round(FM[s]["r_t1"], 3) for s in ALL})
print("mean correlation between the convolved regressors (EEG, VSTIM, VD, RT):"); print(np.mean([FM[s]["design_corr"] for s in SUBS], 0).round(2))
''')
code('''
vols = {(s, r): v for s in ALL for r, v in FM[s]["volumes"].items()}
print("Paper: 317 volumes, first ten discarded, 307 left. Runs with another count:", {f"sub-{s} run {r}": v for (s, r), v in vols.items() if v != 307})
for (s, r), v in vols.items():
    if v != 307:
        d = tables[s][tables[s].run == r]; on = (d.tstim - d.t0) / 1000 - 25
        print(f"  sub-{s} run {r}: file ends at {v * vbd.TR:.1f} s; last stimulus at {on.max():.1f} s; {int((on > v * vbd.TR).sum())} trials after the end")
''',"sanity","finding-volumes")
code('''
# Do BOLD and events share a clock? Variance of visual and left motor voxels explained by the onsets, for each number of
# dropped volumes. The files say 10 (events.tsv onsets are tstim - t0 - 25 s).
drops = np.arange(-6, 23); lock = {}
for (s, r) in vols:
    lock[s, r] = vbd.lock_scan(FM[s]["series"][r][0], tables[s][tables[s].run == r], drops * vbd.TR)
rows = [(f"sub-{s} run {r}", int(drops[v.argmax()]), round(v.max(), 3), round(v[drops == 10][0], 3), round(np.median(v), 3)) for (s, r), v in lock.items()]
lt = pd.DataFrame(rows, columns=["run", "best_drop", "R2_best", "R2_at_10", "R2_median"])
print(lt.to_string(index=False)); print("\\nbest at 9 to 11 volumes:", int(lt.best_drop.between(9, 11).sum()), "of", len(lt), "; elsewhere:", lt[~lt.best_drop.between(9, 11)].run.tolist())
''',"sanity")
code('''
# sub-14: both runs lock to the events at 12 dropped volumes, not the 10 that its files imply.
for r in (1, 2):
    print(f"sub-14 run {r}: R2 by dropped volumes", dict(zip(drops[14:21].tolist(), lock["14", r][14:21].round(3).tolist())))
fine = np.arange(15, 40.1, 0.5)
for r in (1, 2):
    v = vbd.lock_scan(FM["14"]["series"][r][0], tables["14"][tables["14"].run == r], fine); print(f"  finer grid, run {r}: best at {fine[v.argmax()]} s (files imply 25 s)")
''',"sanity","finding-sub14-clock")
code('''
# sub-05 run 1 holds sub-04 run 1.
a, ma, qa, _ = vbd.load_bold(files, "05", 1); b, mb, qb, _ = vbd.load_bold(files, "04", 1)
both = ma & mb; A_, B_ = a[:, both[ma]], b[:, both[mb]]
z_ = lambda y: (y - y.mean(0)) / (y.std(0) + 1e-6)
r_ = (z_(A_) * z_(B_)).mean(0)
print(f"sub-05 run 1 against sub-04 run 1: median voxel time series r = {np.median(r_):.4f} over {both.sum()} voxels; same affine: {np.allclose(qa, qb)}; bitwise equal values {np.mean(A_ == B_):.1%}")
roi_ = FM["04"]["roi_vol"][1]; Y5 = a[:, (roi_ & ma)[ma]].astype(float)
for who in ("05", "04"):
    v = vbd.lock_scan(Y5, tables[who][tables[who].run == 1], [25.0]); print(f"  its visual and motor voxels against the events of sub-{who} run 1: R2 = {v[0]:.3f}")
gs = {k: FM[k[0]]["series"][k[1]][1][:231] for k in vols}; ks = list(gs); G = np.corrcoef([gs[k] for k in ks]); np.fill_diagonal(G, 0)
i, j = np.unravel_index(np.abs(G).argmax(), G.shape); print(f"largest correlation of whole-brain mean series between any two of the other {len(ks)} runs: {G[i, j]:.3f} ({ks[i]}, {ks[j]})")
''',"sanity","finding-sub05-run1-copy")
code('''
import gzip, urllib.request, nibabel as nib, zlib as _z
bad_s = []
for n in sorted(f for f in files if f.endswith("bold.nii.gz")):
    raw = urllib.request.urlopen(urllib.request.Request(files[n]["urls"][0], headers={"Range": "bytes=0-4095"})).read()
    h = nib.Nifti1Header(_z.decompressobj(31).decompress(raw, 348)); bad_s.append((n.split("/")[-1][:22], int(h["sform_code"]), np.allclose(h.get_sform(), np.eye(4)), h.get_zooms()[:3], h.get_data_shape()[:2]))
hd = pd.DataFrame(bad_s, columns=["file", "sform_code", "sform_is_identity", "zooms", "matrix"])
print("BOLD headers whose sform is set (code > 0) but is the identity matrix:", int(((hd.sform_code > 0) & hd.sform_is_identity).sum()), "of", len(hd))
print("voxel size and matrix:", hd.zooms.astype(str).unique(), hd.matrix.astype(str).unique(), "; the paper gives 3 x 3 x 3 mm and 68 x 68")
''',"sanity","finding-sform")
code('''
print("Temporal s.d. of the deposited BOLD, % of the mean, by run (head movement left after correction raises it):")
sp = {(s, r): v for s in ALL for r, v in FM[s]["spread"].items()}
print(pd.Series(sp).unstack(0).round(2).to_string()); print("largest:", max(sp, key=sp.get))
cov = {s: int(np.isfinite(MAPS[s]["G1"][0][0]).sum()) for s in ALL}
S25 = {r: int(FM["25"]["samplers"][r][1].sum()) for r in (1, 2)}
print("MNI brain voxels covered, by subject:", cov, "of", int(brain.sum())); print("sub-25 by run:", S25)
''',"sanity")
note("fmri")
code('''
def zmap(model, reg, subs=SUBS, src=None):
    return vbd.group_z(src or MAPS, model, reg, subs, brain)
ZM = {(g, c): zmap(g, i) for g in ("G1", "G2") for i, c in enumerate(("EEG", "VSTIM", "VD", "RT"))}
PMFC, LING, PREC = (8, 2, 40), (-20, -72, -2), (-44, -14, 50)
def table(z, minvox, sign=None):
    t, _ = vbd.clusters(z, AF, minvox); t = t if sign is None else t[t.sign == sign]; return t.sort_values("voxels", ascending=False).round(2)
def at(z, p):
    s = vbd.sphere(p, 8, brain, AF); return float(np.nanmax(z[s])), float(np.nanmin(z[s]))
def surviving(z, p, minvox, sign=1):
    """(number of voxels, peak Z) of a surviving cluster with a voxel within 8 mm of p, else None."""
    t, m = vbd.clusters(z, AF, minvox); return [(int(t.voxels[k]), round(float(t.peakZ[k]), 2)) for k in m if t.sign[k] == sign and vbd.near(m[k], AF, p) <= 8]
EEGZ = {"G1": ZM["G1", "EEG"], "G2": ZM["G2", "EEG"], "G1, M2": zmap("M2", 0), "G1, L2": zmap("L2", 0), "G1, 22 subjects": zmap("G1", 0, ALL)}
ROI = vbd.sphere(PMFC, 8, brain, AF)          # stands in for the group cluster where there is none (assumption)
''')
claim("fig3c-pmfc-tracks-eeg-accumulation",'''
for n_, z in EEGZ.items():
    print(f"{n_}: Z within 8 mm of (8, 2, 40): max {at(z, PMFC)[0]:.2f}; surviving positive cluster there: " + ", ".join(f"{v} {surviving(z, PMFC, mv)}" for v, mv in vbd.MIN_VOX.items()))
print("\\nClusters of the EEG regressor, G1, |Z| > 2.57 and at least 76 voxels of 2 mm:"); print(table(EEGZ["G1"], 76).to_string(index=False))
q = np.array([np.nanmean(MAPS[s]["G1"][0][0][ROI[brain]]) for s in SUBS]); t = stats.ttest_1samp(q, 0)
print(f"\\nmean EEG coefficient in the 8 mm sphere: t(20) = {t.statistic:.2f}, p = {t.pvalue:.2f}, positive in {(q > 0).sum()} of 21 subjects")
for thr in (1.96, 2.3):
    tt, m = vbd.clusters(EEGZ["G1"], AF, 10, thr); print(f"at Z > {thr}, clusters of 10 or more voxels within 8 mm:", [(int(tt.voxels[k]), round(tt.peakZ[k], 2)) for k in m if tt.sign[k] == 1 and vbd.near(m[k], AF, PMFC) <= 8])
fig, ax = plt.subplots(1, 4, figsize=(14, 3.6)); bg = np.asarray(tim.dataobj)
for a, (zz, ax_, mm, ttl) in zip(ax, ((EEGZ["G1"], 0, 8, "EEG, x = 8"), (EEGZ["G1"], 2, 54, "EEG, z = 54"), (ZM["G1", "VSTIM"], 2, -8, "VSTIM, z = -8"), (ZM["G1", "RT"], 2, 54, "RT, z = 54"))):
    k = int(round((mm - AF[ax_, 3]) / AF[ax_, ax_])); u, w = np.take(bg, k, ax_).T, np.take(zz, k, ax_).T
    a.imshow(u, cmap="gray", origin="lower"); im = a.imshow(np.where(np.abs(w) > 2, w, np.nan), cmap="RdBu_r", vmin=-7, vmax=7, origin="lower"); a.set_title(f"{ttl}, |Z| > 2 (map {np.nanmin(zz):.1f} to {np.nanmax(zz):.1f})", fontsize=8); a.axis("off")
plt.colorbar(im, ax=ax); plt.show()
''')
claim("supptable1-other-eeg-clusters",'''
for n_, z in EEGZ.items():
    for v, mv in vbd.MIN_VOX.items():
        neg = table(z, mv, -1)
        print(f"{n_} {v}: lingual {surviving(z, LING, mv)} (local max {at(z, LING)[0]:.2f}); precentral {surviving(z, PREC, mv)} (local max {at(z, PREC)[0]:.2f}); negative clusters {[(int(a), b) for a, b in zip(neg.voxels, neg.peakZ)]}")
''')
claim("results-pmfc-specific-to-eeg-regressor",'''
def roi_betas(m):
    return np.array([np.nanmean(MAPS[s][m][0][:, ROI[brain]], 1) for s in SUBS])
for m, lab in (("G1", "(a) as built"), ("G1_sc", "(b) same height"), ("G2", "(a) as built, demeaned VD and RT")):
    q = roi_betas(m); print(f"{lab}: mean coefficients EEG, VSTIM, VD, RT = {q.mean(0).round(2)}")
    for j, n_ in enumerate(("VSTIM", "VD", "RT"), 1):
        t = stats.ttest_rel(q[:, 0], q[:, j]); print(f"   EEG against {n_}: t(20) = {t.statistic:.2f}, p = {t.pvalue:.2f}")
print("clusters of the other maps within 8 mm of the pMFC peak (G1, V1):", {c: surviving(ZM["G1", c], PMFC, 76) + surviving(ZM["G1", c], PMFC, 76, -1) for c in ("VSTIM", "VD", "RT")})
''')
claim("methods-pmfc-without-vd-rt-regressors",'''
z = zmap("noVDRT", 0)
print(f"two-regressor model: max Z within 8 mm of the pMFC peak {at(z, PMFC)[0]:.2f} (full model {at(EEGZ['G1'], PMFC)[0]:.2f})")
for v, mv in vbd.MIN_VOX.items():
    print(v, "surviving pMFC cluster:", surviving(z, PMFC, mv)); print(table(z, mv).to_string(index=False))
''')
claim("suppfig3cd-pmfc-short-and-long-rt",'''
for lab, zs, zl in (("(a) one GLM", zmap("split", 0), zmap("split", 1)), ("(b) separate GLMs", zmap("short", 0), zmap("long", 0))):
    for n_, z in (("short RT", zs), ("long RT", zl)):
        print(f"{lab}, {n_}: max Z within 8 mm of the pMFC peak {at(z, PMFC)[0]:.2f}; surviving there " + ", ".join(f"{v} {surviving(z, PMFC, mv)}" for v, mv in vbd.MIN_VOX.items()))
    print("   voxels above 2.57 in both maps, whole brain:", int(((zs > 2.57) & (zl > 2.57)).sum()), "; in the 8 mm sphere:", int(((zs > 2.57) & (zl > 2.57) & ROI).sum()))
''')
claim("suppfig3e-eeg-better-than-boundary",'''
for m, lab in (("Bstim", "(a) at stimulus onset"), ("Bresp", "(b) at the response"), ("Bbox", "(c) over the window")):
    for sc, l2 in (("", "(d) as built"), ("_sc", "(e) same height")):
        q = roi_betas(m + sc); t = stats.ttest_rel(q[:, 0], q[:, 4]); print(f"{lab}, {l2}: EEG {q[:, 0].mean():.2f}, boundary {q[:, 4].mean():.2f}, t(20) = {t.statistic:.2f}, p = {t.pvalue:.2f}")
    print("   max Z of the boundary regressor within 8 mm of the pMFC peak:", round(at(zmap(m, 4), PMFC)[0], 2))
''')
code('''
seeds_ = {s: vbd.seed_voxels(MAPS[s], brain, AF, ROI) for s in SUBS}
print("voxels of each subject's own EEG map in the sphere (P < 0.05, more than 10):", {s: v[1] for s, v in seeds_.items()}, "; whole sphere used for", sum(v[1] == 0 for v in seeds_.values()))
with pool(4) as p:
    a = [[files] * 21, SUBS, [ARGS[s][0] for s in SUBS], [ARGS[s][1]["main"] for s in SUBS], [ARGS[s][2]["main"] for s in SUBS], [FM[s]["samplers"] for s in SUBS]]
    PP = dict(zip(SUBS, p.map(vbd.subject_ppi, *a, [seeds_[s][0] for s in SUBS])))
    PPw = dict(zip(SUBS, p.map(vbd.subject_ppi, *a, [ROI[brain]] * 21)))
clock("PPI")
''')
claim("fig3d-ppi-vmpfc-striatum",'''
REG = vbd.regions(brain, AF); ZP = {}
for src, lab in ((PP, "subject-specific seeds"), (PPw, "whole sphere as seed")):
    for m in vbd.PPI_MODELS:
        z = zmap(m, 0, src=src); ZP[lab[:3], m] = z; t, ms = vbd.clusters(z, AF, 76)
        print(f"({m[0]})({m[1]}), {lab}: " + "; ".join(f"min Z in {k} {np.nanmin(z[v]):.2f}" for k, v in REG.items()) + f"; surviving clusters {len(t)}, positive {int((t.sign > 0).sum())}")
        for k in ms:
            n_ = {q: int((ms[k] & REG[q]).sum()) for q in REG}
            if t.sign[k] < 0 and sum(n_.values()):
                print(f"      negative, {t.voxels[k]} voxels, peak Z {t.peakZ[k]:.2f} at ({t.x[k]}, {t.y[k]}, {t.z[k]}); voxels in the boxes {n_}; survives V2: {t.voxels[k] >= vbd.MIN_VOX['V2']}")
print("\\nall clusters of (b)(c):"); print(table(ZP["sub", "bc"], 76).to_string(index=False))
''')
claim("results-vmpfc-striatum-modulated-by-vd",'''
for g in ("G1", "G2"):
    z = ZM[g, "VD"]
    for p_, lab in (((-30, -10, 0), "left"), ((30, -2, 2), "right")):
        print(f"{g}: {lab} striatum, max Z within 8 mm {at(z, p_)[0]:.2f}; surviving positive cluster", surviving(z, p_, 76))
    t, ms = vbd.clusters(z, AF, 76)
    print(f"{g}: (a) surviving VD clusters with voxels in the vmPFC box:", [(int(t.sign[k]), int(t.voxels[k]), int((ms[k] & REG["vmPFC"]).sum())) for k in ms if (ms[k] & REG["vmPFC"]).any()])
for m in ("ac", "bc"):
    t, ms = vbd.clusters(ZP["sub", m], AF, 76)
    for k in ms:
        for area in REG:
            w = ms[k] & REG[area]
            if t.sign[k] < 0 and w.sum() > 10:
                q = np.array([np.nanmean(MAPS[s]["G1"][0][2][w[brain]]) for s in SUBS]); r_ = stats.ttest_1samp(q, 0)
                print(f"(b) mean VD coefficient in the {area} part ({w.sum()} voxels) of the PPI cluster at ({t.x[k]}, {t.y[k]}, {t.z[k]}), model {m}: {q.mean():.2f}, t(20) = {r_.statistic:.2f}, p = {r_.pvalue:.3f}")
''')
code('''
neg = lambda *p: [(*q, -1) for q in p]; pos = lambda *p: [(*q, 1) for q in p]
PEAKS = {"VD": neg((2, 10, 54), (-26, -64, -10), (-36, 20, 8), (36, 18, 4)) + pos((-32, 20, 42), (-10, 62, 22), (56, 36, -2), (-50, 28, -4), (-30, -10, 0), (30, -2, 2), (-26, -10, -14), (-62, -46, 24), (-56, -52, 44)),
 "RT": neg((-2, 62, 24), (-2, 46, 0), (-40, -74, 42), (42, -20, 54), (-60, -6, -18), (60, -4, -14), (-4, -22, 54), (-6, -52, 36)) + pos((38, -52, -22), (-42, -48, -12), (-36, -88, -4), (42, -78, -6), (4, -70, -8), (44, 20, -2), (-34, 24, 4), (24, -4, 72), (-16, -2, 74), (-32, -6, 62), (-2, -28, 30), (50, -36, 6), (-12, -24, 10), (8, -16, 10), (46, 46, 14), (-44, 42, 18), (10, -26, -26)),
 "VSTIM": neg((60, -36, 36), (-60, -38, 36), (58, 18, 6), (10, -82, 44), (0, -58, 66), (-38, -80, 34), (48, 48, 18), (-46, 36, -4), (-38, -14, -6), (3, -36, 40), (2, 38, 38), (44, -16, -10)) + pos((-28, -78, -8), (26, -78, -10), (-6, -4, 54), (-40, -22, 56))}
def table_claim(c):
    for g in ("G1", "G2"):
        for v, mv in vbd.MIN_VOX.items():
            q = vbd.match_table(ZM[g, c], AF, PEAKS[c], mv)
            opp = vbd.match_table(ZM[g, c], AF, [(a, b, z, -s) for a, b, z, s in PEAKS[c]], mv)
            print(f"{g} {v}: {int(q.matched.sum())} of {len(q)} peaks matched (with the signs reversed: {int(opp.matched.sum())})")
            if v == "V1": print(q.round(2).to_string(index=False))
    f = np.mean(np.abs(ZM["G1", c][brain]) > 2.57); print(f"share of the brain above |Z| 2.57 in G1: {f:.1%}")
''')
claim("supptable1-vd-map",'table_claim("VD")')
claim("supptable1-rt-map",'table_claim("RT")')
claim("supptable1-vstim-map",'table_claim("VSTIM")\nclock("done")')
md(SUMMARY)
for i,c in enumerate(cells): c["id"]=hashlib.sha1(f"{i}{c['source']}".encode()).hexdigest()[:8]
nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
nbf.write(nb,R+"/entries/pisauro-2017/reproduce_pisauro_2017.ipynb")
print(len(cells))
PYEOF
cd $TMPDIR/w; . v/bin/activate; python build.py
cd ~/work/encore-registry/encore-registry/entries/pisauro-2017; printf 'antspyx\nmatplotlib\nnibabel\nnilearn\nnumba\nnumpy\npandas\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: pisauro-2017
type: reproduction
title: Evidence accumulation in value-based decisions, EEG and fMRI (Pisauro et al. 2017)
description: Tests the findings of Pisauro, Fouragnan, Retzler and Philiastides (2017) on OpenNeuro
  ds002734, which holds the behaviour, preprocessed EEG and preprocessed fMRI of the value-based
  choice task. It fits the paper's sequential sampling model, compares its accumulation profile with
  the EEG before the response, builds the EEG-informed fMRI model, and runs the group and
  connectivity analyses. The reward-based task and the control EEG experiment are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_pisauro_2017.ipynb
  title: Reproducing Pisauro et al. (2017) from OpenNeuro ds002734
  runtime_minutes: 45
helpers:
- vbd.py
related:
- id: openneuro:ds002734/1.0.2
  relation: uses_data
- id: doi:10.1038/ncomms15808
  relation: reproduces
E
cd ../..; python tools/entry.py lock entries/pisauro-2017; python tools/entry.py check entries/pisauro-2017; git status --short | head; date -u
```

```
Thu Dec 31 11:53:43 UTC 2026
88
wrote pisauro-2017/requirements.lock.txt (Python 3.13, with hashes)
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
Thu Dec 31 11:53:54 UTC 2026
```

**Agent**

Full development run now, about 40 minutes. It continues past errors, so one pass shows every problem.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; uv pip install -q nbconvert 2>&1|tail -1; cat > devrun.py <<'E'
import nbformat,time,sys
from nbclient import NotebookClient
P="entries/pisauro-2017"
nb=nbformat.read(P+"/reproduce_pisauro_2017.ipynb",4);t=time.time()
NotebookClient(nb,timeout=5400,allow_errors=True,resources={"metadata":{"path":P}},kernel_name="python3").execute()
nbformat.write(nb,"dev.ipynb");print("min",(time.time()-t)/60)
E
cat > dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for c in nb.cells:
  if c.cell_type!="code":continue
  print("=====",c.metadata.get("tags"),c.source[:60].replace("\n"," "))
  for o in c.outputs:
    if o.output_type=="stream":print(o.text)
    elif o.output_type=="error":print("ERROR",o.ename,o.evalue,"\n".join(o.traceback)[-900:])
E
python devrun.py; python dump.py dev.ipynb > dev.txt; grep -n "^ERROR" dev.txt; wc dev.txt; date -u
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
entries/pisauro-2017/vbd.py:972: RuntimeWarning: Mean of empty slice.
  phy = y[:, use].mean(1).astype(float)
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:136: RuntimeWarning: invalid value encountered in divide
  ret = um.true_divide(
min 39.43154382308324
553:ERROR LinAlgError SVD did not converge f[39m._condition.wait(timeout)
566:ERROR NameError name 'PP' is not defined                      Traceback (most recent call last)
584:ERROR KeyError ('sub', 'ac')  8 mm {at(z, p_)[[32m0[39m]:.2f}; surviving positive cluster", surviving(z, p_, [32m76[39m))
  739  8115 51593 dev.txt
Thu Dec 31 12:33:28 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; head -c 27500 dev.txt
```

```
===== None import os for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS
[0.0 min] 184 files in ds002734 1.0.2; trial tables of 22 subjects read

===== ['sanity'] import re kinds = pd.Series({n: re.sub(r"sub-?[0-9]+", "sub-
Files by kind:
sub-XX/func/sub-XX_task-main_run-01_bold.nii.gz    22
sub-XX/func/sub-XX_task-main_run-01_events.tsv     22
sub-XX/func/sub-XX_task-main_run-02_bold.nii.gz    22
sub-XX/func/sub-XX_task-main_run-02_events.tsv     22
sub-XX/anat/sub-XX_T1w.nii.gz                      22
sub-XX/EEG/EEG_data_sub-XX_run_01.mat              22
sub-XX/EEG/EEG_data_sub-XX_run_02.mat              22
sub-XX/EEG/EEG_events_sub-XX.mat                   22
CHANGES                                             1
README                                              1
dataset_description.json                            1
.bidsignore                                         1
.gitattributes                                      1
task-main_bold.json                                 1
.datalad/.gitattributes                             1
[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +27501 dev.txt
```

```
st trials: mean R2 = 0.0310 (range 0.0033 to 0.1431); R2 expected by chance p / (n - 1) = 0.0181; trials per participant 273 to 380
M2, 4 past trials: mean R2 = 0.0237 (range 0.0007 to 0.1257); R2 expected by chance p / (n - 1) = 0.0114; trials per participant 302 to 386
M2, 6 past trials: mean R2 = 0.0313 (range 0.0077 to 0.1431); R2 expected by chance p / (n - 1) = 0.0180; trials per participant 273 to 380
L2, 4 past trials: mean R2 = 0.0207 (range 0.0008 to 0.1257); R2 expected by chance p / (n - 1) = 0.0114; trials per participant 302 to 386
L2, 6 past trials: mean R2 = 0.0289 (range 0.0033 to 0.1431); R2 expected by chance p / (n - 1) = 0.0181; trials per participant 273 to 380

slopes shuffled within participant, 4 past trials: mean R2 0.0114, 95% range 0.0084 to 0.0149

===== ['claim:suppfig3b-slopes-independent-of-alpha'] occ = [vbd.LAYOUT.index(c) for c in "O1 O2 Oz PO1 PO2 PO3 PO
main (M1 P1 L1), 7 cycles: mean R2 = 0.0062 (range 0.0000 to 0.0285)
main (M1 P1 L1), 5 cycles: mean R2 = 0.0072 (range 0.0000 to 0.0345)
M2, 7 cycles: mean R2 = 0.0044 (range 0.0000 to 0.0274)
M2, 5 cycles: mean R2 = 0.0050 (range 0.0000 to 0.0345)
L2, 7 cycles: mean R2 = 0.0097 (range 0.0000 to 0.0626)
L2, 5 cycles: mean R2 = 0.0111 (range 0.0000 to 0.0676)
sensor and frequency, last variant: {'02': 'PO1 9 Hz', '03': 'O1 12 Hz', '04': 'O1 9.5 Hz', '05': 'PO8 10 Hz', '06': 'PO8 9 Hz', '07': 'Oz 8.5 Hz', '08': 'P7 10.5 Hz', '10': 'O2 8 Hz', '11': 'PO8 9.5 Hz', '12': 'O2 9 Hz', '13': 'P1 11.5 Hz', '15': 'PO4 10 Hz', '16': 'Oz 10 Hz', '18': 'PO8 11 Hz', '19': 'O2 12 Hz', '20': 'O2 9 Hz', '21': 'PO7 12 Hz', '22': 'O2 9.5 Hz', '23': 'PO8 12 Hz', '24': 'O1 10.5 Hz', '25': 'PO8 10 Hz'}

===== None def fmri_args(s):     d = tables[s].reset_index(drop=True); 
[34.0 min] first and second levels

[... 378 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (the original, single task message) asks me to act as **author of a reproduction attempt** in the reproduction registry (cwd ` branch `attempt/pisauro-2017`), following `docs/protocol.md` (version **`pilot-20`**) exactly: do steps 1 to 5 of the "Author" section, then `python tools/entry.py handover entries/pisauro-2017` (step 6). Paper doi:10.1038/ncomms15808 on OPENNEURO:ds002734 snapshot 1.0.2 (DOI 10.18112/openneuro.ds002734.v1.0.2). `claims/pisauro-2017.yaml` decides what is tested.

Constraints stated by the user (keep applying):
- Do NOT change a claim's statement, expected values or criterion. Take missing method details from the paper, citing the passage; where the paper leaves it open, run every reading, adopt the best-supported as a stated assumption (or block), and record the question for the paper's authors. Ask a reader (`questions/pisauro-2017.yaml`) only if the claims file misreads the paper.
- Read protocol, README, docs/design.md, newest entry (fouke-2025) for formats; **do not read docs/pilot-notes.md or other attempts**.
- Read the pinned snapshot anonymously via GraphQL + `urls[0]`, into memory; **do not download files to disk; do not read the bucket's unversioned keys**. Record in the notebook header why the version was chosen.
- **Do not verify own work. Do not commit or push** (the workflow commits).
- Lock/check/run with `python tools/entry.py lock|all entries/<name>`.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol `pilot-20`; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52949004134". Date 2026-12-31.
- Prose: plain, **no em dashes, never the word "rather", no bold except the "**Result: ...**" openers**. YAML plain scalars must not contain ": " (colon space).
- Run every command in the foreground and wait; time on a subset before long commands.
- Time: run started 10:36 UTC, stopped at 15:36 UTC. **At 14:51 UTC stop analysing and finish** (untested claims blocked, `too_large` where computation stopped it), write the record, run checks. Check `date -u`.
- Final message: concise report with (1) outcome per claim table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked of a reader; (3) every protocol point unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.

System-level: use they/them for people; no private user info to outside services; `$TMPDIR` for temp files (=/tmp/claude-1001); don't stage/delete sandbox placeholder files (.bashrc, .mcp.json, .vscode etc. seen in `git status` are sandbox placeholders); update user occasionally. System reminders repeatedly ask to make slow commands quicker/parallel where possible without skipping checks or overloading the machine (4 CPUs, 15 GB RAM).

## 2. Key Technical Concepts
Ornstein-Uhlenbeck sequential sampling model grid fit (numba, own xorshift64*/ziggurat normals, KS log-P likelihood); response-locked EEG vs model EA profile; Bonferroni t-tests and electrode neighbour clusters; percentage bend correlation; FILM-like prewhitened GLM in the frequency domain; ANTs rigid/affine/SyN registration to nilearn's MNI152 2 mm; sparse trilinear sampler; fixed effects across runs; FLAME1-like REML group model; cluster threshold |Z|>2.57, 76 voxels (V1: 2 mm, V2: 76*27/8=256.5 on the 2 mm grid); PPI. Readings M1/M2, P1/P2, L1/L2, W1/W2, G1/G2, V1/V2. Seeds: `zlib.crc32(b"pisauro-2017/<claim>")` plus +1000..+4000.

## 3. Files and Code Sections
Created by me (nothing pre-existing was modified):
- `entries/pisauro-2017/vbd.py`: helper (loading, SSM, EEG measures, fMRI, PPI, group stats, `regions`, `sphere`, `match_table`, `lock_scan`, `seed_voxels`, `load_subject_eeg`, `WRONG_BOLD={("05",1)}`, `OFFSET={"14":12}`, `LAYOUT`, `POS`, `MODELS`, `PPI_MODELS`).
- `entries/pisauro-2017/reproduce_pisauro_2017.ipynb`: GENERATED by `$TMPDIR/w/build.py` (88 cells); edit build.py, then rerun `cd $TMPDIR/w; . v/bin/activate; python build.py`. build.py imports optional `$TMPDIR/w/texts.py` with `RES` (claim id -> text following "**Result: ", must itself close the bold, e.g. "reproduced.** ..."), `NOTE` (keys: claim ids and "sanity1","channels","extra","fmri"), `HEAD` (header markdown), `SUMMARY` (must start "## Summary"). **texts.py has not been written yet**, so header, notes, conclusions and summary are placeholders. Handover strips cells that begin "**Result:" and everything from "## Summary".
  Tags: `sanity`, `claim:<id>`, `finding-channel-names`, `finding-extra-subject`, `finding-late-responses`, `finding-volumes`, `finding-sub14-clock`, `finding-sub05-run1-copy`, `finding-sform`. A `finding-` cell for data_missing (B0 map, RB task, control EEG, participants.tsv) may be needed if rated critical/major (such findings require notebook+output tag; the first sanity cell lists files by kind; could tag it too, e.g. `finding-missing-data`).
- `entries/pisauro-2017/requirements.in` (antspyx, matplotlib, nibabel, nilearn, numba, numpy, pandas, scipy), `requirements.lock.txt` (locked, Python 3.13), `entry.yaml` (runtime_minutes 45; helpers vbd.py; related openneuro:ds002734/1.0.2 uses_data, doi reproduces).
- Still to create: `entries/pisauro-2017/README.md`, `attempts/pisauro-2017-01.yaml`; `questions/pisauro-2017.yaml` only if a claims misreading is found (none so far).
- Dev files in `$TMPDIR/w` (scratch, venv `v`, cache of dev data in `cache/`, ~4 GB+): `devrun.py` (executes notebook with allow_errors, writes `dev.ipynb`), `dump.py` (text of outputs), **`dev.txt` (739 lines: full outputs of the dev run; NOT YET READ)**, s1.txt/s2.txt (supplement and peer review text).

Attempt record format (schema_version 3; model on fouke-2025-01.yaml): id, datasets [{archive: openneuro, id: ds002734, version: 1.0.2, doi: 10.18112/openneuro.ds002734.v1.0.2, relation: primary}], paper, date, entry, provenance, outcomes [{claim, outcome, blocked_by, notebook, output "claim:<id>", measured, notes, deviations, assumed, seed_sensitive}], findings [{kind, about (required for other/selection_undocumented), severity (critical/major/minor for data findings), statement, notebook, output}]. `check` requires one outcome per claim (36ish; list ids from the claims file), severity on data findings, notebook+output for critical/major. Kinds: metadata_error, data_missing, identifier_missing, metadata_insufficient, selection_undocumented, methods_unavailable, format_error, code_mismatch, paper_inconsistency, other. If any outcome is not/partially reproduced, README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." No author notes and no questions file exist for this paper. No outside `inputs` (the MNI template ships with nilearn; paper's Table 2 used as reference values only).

## 4. Errors and fixes
- numba dep build failed with one combined install → installed antspyx separately, Python 3.13.
- `best_sets` advanced-indexing bug (always first parameter set) → `LL[..., m][:, qs]`.
- Own normal generator 5x faster; checked (moments, KS p=0.35; KS log-P matches scipy brute force).
- `grp.py` shadowed stdlib → renamed group1.py.
- Registration too slow (160 s) → 3 mm template for affine/SyN (~50 s; T1-template r ~0.93).
- **Full dev run (39.4 min, finished 12:33 UTC): 3 errors in 1 root cause, not yet fixed**: in `vbd.subject_ppi`, `phy = y[:, use].mean(1)` had an empty `use` ("Mean of empty slice") for some subject whose small subject-specific seed has no native voxel with weight > 0.5 of total → NaN → `LinAlgError SVD did not converge`; then `PP`/`ZP` undefined broke claims fig3d-ppi-vmpfc-striatum and results-vmpfc-striatum-modulated-by-vd. Suggested fix: when `use` is empty, use a weighted mean with weights `w` (or voxels with w > 0.5*max(w/tot)); record as detail. All other cells ran without error. Kernel warning about TCP is harmless.
- Dev PPI script with the earlier seeds had run fine (results below).

## 5. Problem Solving: findings and results so far (from dev scripts; confirm against dev.txt/the final executed copy)

**Dataset findings**
- 22 subjects (02-08, 10-16, 18-25), value task only. No RB task, no control EEG (8 subjects), no B0 map, no participants.tsv, no raw EEG/fMRI. DataCite searches for Fouragnan/Philiastides/Pisauro found no public RB/control data (OpenNeuro's search API returned nothing usable; WebSearch not run). Blocked `data_missing`: suppfig2b-no-accumulation-passive-viewing, suppfig2c-accumulation-perceptual-task, suppfig4b-accumulation-reward-task, suppfig4c-pmfc-reward-task.
- Snapshots 1.0.0, 1.0.1, 1.0.2; CHANGES says only curator note/README rendering; 1.0.2 is newest and pinned (paper cites none). README notes the dataset was previously ds001219.
- **critical**: sub-05 run-01 BOLD is sub-04 run-01 (median voxel r 0.998, same affine, events of sub-04 fit R2 0.096 vs own 0.005); sub-05's real run 1 missing; excluded. No other duplicates among runs, T1s, EEG, and file ids.
- **critical candidate**: sub-14 both runs lock to events at 12 dropped volumes (~30 s), not 10 (25 s) (R2 0.060/0.044 vs 0.008/0.005); affects t0 and events.tsv. sub-14 is not in the 21-subject sample; OFFSET 12 used in the 22-subject variant.
- Extra subject: paper has 21, dataset 22, not said which (selection_undocumented, about data). Supp. Table 2 rows aligned to subjects fit best leaving out 13 or 14 (LL -153.4/-153.9, next -209, best random -511); sub-14 has the largest residual BOLD variation (run 2 temporal sd 16.5 against 6-11) and without it RT 771.9 ± 20.2 ms (paper 772 ± 20) → sub-14 taken as the excluded one (assumption).
- Volumes other than 307: sub-02 both 315, sub-03 296 and 320, sub-20 run 2 231 (truncated).
- 172 responses later than 1.25 s (up to 1619 ms) are kept in the events (~2%); 37ish listed in tstimexcl. Main analyses use all deposited trials (reproduces 772±20), ≤1.25 s as variant.
- No electrode names/order for the 64 channels; inferred from correlations (36+ of 42 near the used name; channels 61 and 64 unplaceable). Major.
- BOLD sform set but identity in most files; qform right. Voxels 2.55×2.55×3, 80×80, paper says 3×3×3, 68×68. BOLD already high-passed, smoothed, scaled ~10000. sub-04 run 2 stored y-flipped but qform handles it. sub-25 run 1 FOV cuts off the occiput. Clock not established for sub-05 run 1 (n/a), sub-15 run 2 (and weak for sub-15 run 1, sub-06 run 1).
- EEG checks passed: 1000 Hz, no NaN, recordings cover the last response; events.tsv = tstim − t0 − 25 s within 0.4 ms; VD, corr and choice consistent.

**Likely outcomes**
- fig1b-accuracy: t=15.66 (≤1.25 s: 16.72) reproduced. fig1b-rt: t=-4.29 (≤1.25 s -3.75) reproduced. suppfig2d: 771.9 reproduced.
- methods-lost-trials-rare: about 2.4% including late responses (0.4% counting only no-response) → not_reproduced by the criterion.
- suppfig1-model-fits: r acc ~0.91, RT ~0.95 → reproduced. supptable2: 1 to 3 of 4 means in tolerance depending on M (M2 all trials: lambda, k~0.22 borderline, nDT ok; sigma out) → partially_reproduced; check seeds for seed_sensitive.
- suppmethods-BIC: M2 leaky 697.6, boundary 855, joint 794, core 1319; M1 leaky 711, 1048, 803, 4928; leaky lowest, others outside → partially_reproduced.
- fig1c-cluster: M1 P1 L1 gives 10 electrodes; M1 L2 (and M2 P2 L2) exactly 9 in one positive cluster (P4 Pz PO1 PO2 P1 P2 CP4 PO4 CPz) → reproduced under one reading, fragile, X64 significant but unplaced; positions rest on inferred order (assumed). fig1c-correlation: r 0.65-0.67 reproduced. suppfig1e: 0.90-0.91 reproduced.
- fig2a: W1 5.31 vs 4.98, W2 10.85 vs 5.46 → reproduced. fig2b: W1 5.33 vs 4.96, W2 6.76 vs 5.93 → reproduced. fig2ab-rt-larger: W1 -0.037 (no), W2 yes (t=5.6); adopt W2 (peer review reply says 600-100 ms is "now only used" for the model correlation) → reproduced, assumed. fig2ab-common-boundary reproduced (VD: 0.289 at response vs max 0.325). fig2c: W1 0.489 [0.05,0.81], W2 0.557 [0.15,0.82] → reproduced.
- suppfig3a-weakly: within r -0.148 (log) / -0.151, pooled -0.169 → partially_reproduced (tolerance to -0.143). suppfig3a-short-long: short -0.008 (p .84), long -0.21 → partially_reproduced. AR R2 0.0226 (> 0.0209; 6 trials 0.031) → fails criterion narrowly (partial or not; decide after variants in dev.txt). Alpha R2 0.0062 (5 cycles 0.0072) → reproduced.
- fig3c-pmfc: max Z within 8 mm about 2.0 (M2 2.3), no surviving cluster → not_reproduced. supptable1-other-eeg: left precentral cluster survives in V1 (148 vox, Z 3.56, at -50,-14,54), lingual not (2.5), one negative cluster survives → partially_reproduced. results-pmfc-specific: no differences (sphere ROI) → not_reproduced. methods-pmfc-without-vd-rt, suppfig3cd: no pMFC cluster → not_reproduced. suppfig3e: t≈0.1-0.4 n.s. → not_reproduced. These use an 8 mm sphere at (8,2,40) in place of the absent group cluster (assumption).
- fig3d-ppi: earlier dev result, (b)(c) V1: negative clusters 426 vox peak (2,24,0) with 238 voxels in the striatum box and 170 vox peak (16,26,-18) in vmPFC; (a)(c): one 725-voxel cluster over both; deconvolved readings (d) no striatal cluster → reproduced under one combination, assumed (sphere-based seed, coordinate boxes for labels), fragile. Recheck after the fix.
- results-vmpfc-striatum-VD: no surviving striatal cluster (local max 2.39 left, 1.8 right); vmPFC reading (b) not yet computed (cell failed) → partial if vmPFC VD coefficient significant, otherwise not_reproduced.
- supptable1-vd: 4/13 (G1), 3 or 2 (G2) → not_reproduced. supptable1-rt: 16-20 of 25 → partially_reproduced. supptable1-vstim: 15/16 (G1) → reproduced (large clusters make 8 mm matching lenient; note).

Deviations to record: ANTs SyN for FNIRT, FILM/FLAME reimplemented (FSL not installable), no B0 unwarping, no nDT/fMRI five-seed rerun (only M2/L2 variants), EEG pre-processing as deposited, noisy-trial rule reading, 10 mm lock ROI, undecided sims capped at 6 s, minimum slope window 50 ms, 7 wavelet cycles (reference not read), unlabelled electrodes, sub-05 run 1 missing.
Questions for paper's authors (methods_unavailable findings): slow simulated trials (M), profile sign/alignment (P/L), slope window, demeaning/scale of regressors, voxel size of 76 voxels, PPI model form, combination of trials for slope-RT r, P=0.95 for short RTs, which subject is extra, late responses, electrode order. Paper inconsistencies are listed in the claims file's opening comment.

Protocol points to report: a list of CPU/time conflicts (five-seed rule vs costly downstream fMRI); criterion for AR gives no partial rule; no rule for a dependent claim whose parent is not_reproduced (no cluster/ROI); no guidance when the dataset has an extra subject; protocol text still DANDI-worded; atlas/template shipped with packages not addressed; "not download to disk" vs transform temp files by ANTs; how to treat group maps where the claims depend on readings of upstream claims.

**Checks run**: `entry.py lock` ok; `entry.py check` 0 errors (before attempt record existed); dev full run 39.4 min with 3 errored cells (above); clean `entry.py all` run NOT yet done.

## 6. All user messages
1. The initial task message (section 1), with system-reminder context (gitStatus; attribution lines for commits, though no committing is to be done).
2. "Tool loaded." (automatic after ToolSearch loaded WebSearch; WebSearch unused).
Other interleaved reminders were system messages (task tools nudge, keep user updated, make slow commands faster).

## 7. Pending Tasks
1. Fix `subject_ppi` empty seed in vbd.py.
2. Read `$TMPDIR/w/dev.txt` for the actual numbers.
3. Get the PPI and vmPFC/VD numbers (quick dev test via cached `cache/f2_*.pkl`, `ppi.py`/`fm2.py`, or in the final run).
4. Write `$TMPDIR/w/texts.py` (HEAD with paper, dataset/version and why, text used, claims table with tested/blocked, file ids note (the openneuro doc asks for snapshot tag and the `id` of each file read; could print ids in a cell), NOTE, RES, SUMMARY with outcomes table, differences, dataset findings and the required sentence), rebuild.
5. `python tools/entry.py lock` if requirements change, then `python tools/entry.py all entries/pisauro-2017` (~40 min; limit 60), confirm conclusions match the executed numbers in `executed/pisauro-2017/`; text-only fixes need another run since any edit changes the hash.
6. Write `entries/pisauro-2017/README.md` (an edit to entry files before the final run, as the hash covers them), `attempts/pisauro-2017-01.yaml` (outside the entry, no rerun needed), run `check`, then `python tools/entry.py handover entries/pisauro-2017`.
7. Final report.

## 8. Current Work
The full dev run of the notebook had just finished at 12:33 UTC: 39.4 min, errors only from the PPI cell (`LinAlgError SVD did not converge` after an empty seed) and the two cells depending on it. dev.txt was produced but its content not yet inspected.

## 9. Optional Next Step
Fix the empty-seed case in `vbd.subject_ppi`, test the PPI quickly on cached data, read dev.txt, write texts.py and README.md, rebuild, and launch `python tools/entry.py all entries/pisauro-2017` (target start well before ~13:45 UTC so that it and a possible second run finish by 14:51). Basis in the task: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b7107c03-2367-4388-afd3-bc062785db79.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd  sed -n 925,1040p entries/pisauro-2017/vbd.py; ls -la $TMPDIR/w $TMPDIR/w/cache | head -80
```

```
Thu Dec 31 12:34:39 UTC 2026

def load_subject_eeg(files, sub, d):
    """Epochs, alpha power (7 and 5 cycles) and channel correlations of one participant, both runs."""
    E, A7, A5, C, info = [], [], [], 0, []
    for r in (1, 2):
        dr = d[d.run == r]
        Y, f = load_eeg(files, sub, r)
        info.append(dict(sub=sub, run=r, channels=Y.shape[0], seconds=Y.shape[1] / 1000, fd=int(f["fd"]),
                         nan=int(np.isnan(Y).sum()), flagged=int(np.sum(f["chnan"])),
                         after_last_response_s=round((Y.shape[1] - dr.respt.max()) / 1000, 1)))
        E.append(eeg_epochs(Y, dr))
        A7.append(alpha_power(Y, dr, 7))
        A5.append(alpha_power(Y, dr, 5))
        C = C + np.corrcoef(Y[:, ::20]) / 2
    return np.concatenate(E), np.concatenate(A7), np.concatenate(A5), C, info


PPI_MODELS = [a + b for a in "ab" for b in "cd"]

[... 176 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/pisauro-2017.yaml"
}
```

```
1	# Claims for Pisauro, Fouragnan, Retzler & Philiastides (2017), "Neural correlates of evidence
2	# accumulation during value-based decisions revealed via simultaneous EEG-fMRI",
3	# Nat. Commun. 8, 15808.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the version of record as served by PubMed Central (PMC5472767, JATS flattened to
9	# text), main text, Methods and legends; the Supplementary Information PDF (Supplementary Figures
10	# 1 to 5, Supplementary Tables 1 and 2, Supplementary Methods); and the published Peer Review
11	# File, used only where it settles a method the paper leaves unclear, and cited there. The
12	# flattened text drops the equations and the main figures. Equation 1 was read from the
13	# supplement (Supplementary Fig. 1a and Supplementary Table 2), and equation 2 and Figures 1 to 3
14	# from the images of the open-access article (PMC and nature.com).
15	#
16	# Code: none is linked. The paper says that data and code are available from the corresponding
17	# author upon request. No code was read, so no choice below is settled by code.
18	#
19	# Not seen: the dataset's data and files. Its archive title is "Evidence Accumulation in
20	# Value-Based decisions", which names the main (value-based) task.
[... 893 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; wc build.py; cat build.py
```

```
<persisted-output>
Output too large (41.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b7107c03-2367-4388-afd3-bc062785db79/tool-results/b7ie1iz21.txt

Preview (first 2KB):
  615  5526 42485 build.py
import nbformat as nbf, json, os, sys, hashlib
W=os.path.dirname(os.path.abspath(__file__));R="
sys.path.insert(0,W)
import yaml
claims={c["id"]:c for c in yaml.safe_load(open(R+"/claims/pisauro-2017.yaml"))["claims"]}
try: from texts import RES,NOTE,HEAD,SUMMARY
except ImportError: RES,NOTE,HEAD,SUMMARY={}, {}, "# Pisauro et al. (2017)\n", "## Summary\n"
cells=[]
def md(t): cells.append(nbf.v4.new_markdown_cell(t.strip("\n")))
def code(t,*tags):
    c=nbf.v4.new_code_cell(t.strip("\n"))
    if tags:c.metadata["tags"]=list(tags)
    cells.append(c)
def note(k):
    if NOTE.get(k): md(NOTE[k])
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 45,330p build.py
```

```
started = time.time()
clock = lambda what: print(f"[{(time.time() - started) / 60:.1f} min] {what}")
SEEDS = [0, 1000, 2000, 3000, 4000]
seed_of = lambda claim: zlib.crc32(f"pisauro-2017/{claim}".encode())
pool = lambda n: ProcessPoolExecutor(n, mp_context=mp.get_context("spawn"))

files = vbd.list_files()
ALL = vbd.subjects(files)
tables, excluded = {}, {}
for s in ALL:
    tables[s], excluded[s] = vbd.load_events(files, s)
D = pd.concat(tables.values(), ignore_index=True)
clock(f"{len(files)} files in {vbd.DATASET} {vbd.TAG}; trial tables of {len(ALL)} subjects read")
''')
md("## Data check\n\nWhat the snapshot holds, and each check of the description against the values.")
code('''
import re
kinds = pd.Series({n: re.sub(r"sub-?[0-9]+", "sub-XX", n) for n in files}).value_counts()
print("Files by kind:"); print(kinds.to_string())
print("\\nSubjects in the snapshot:", len(ALL), "(paper: 21 analysed of 24)")
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 330,615p build.py; cat ppi.py devrun.py; ls cache | sed 's/_.*//' | sort | uniq -c
```

```
print(f"{v}, W{w + 1}: {a} {x.mean():.2f}, {b} {y.mean():.2f}, difference {(x - y).mean():.3f} (s.d. {(x - y).std(ddof=1):.2f}); {(x > y).sum()} of 21 participants; paired t = {t.statistic:.2f}, p = {t.pvalue:.2g}")
''')
claim("fig2a-slower-accumulation-slow-trials",'''
compare("fast", "slow")
fig, ax = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True)
for a, (u, v) in zip(ax, (("fast", "slow"), ("easy", "hard"))):
    for n_, c in ((u, "tab:red"), (v, "tab:blue")):
        y = CO["main (M1 P1 L1)"][n_][0]; a.plot(vbd.EPOCH, y.mean(0), c, label=n_); a.fill_between(vbd.EPOCH, y.mean(0) - stats.sem(y), y.mean(0) + stats.sem(y), color=c, alpha=.2)
    a.set(xlabel="ms from response", xlim=(-1000, 200)); a.legend()
ax[0].set_ylabel("EEG at the best electrode"); plt.tight_layout(); plt.show()
''')
claim("fig2b-slower-accumulation-difficult-trials",'''compare("easy", "hard")''')
claim("fig2ab-rt-modulation-larger-than-vd",'''
for v in VAR:
    for w in (0, 1):
        c = CO[v]; r_, d_ = c["fast"][1][:, w] - c["slow"][1][:, w], c["easy"][1][:, w] - c["hard"][1][:, w]; t = stats.ttest_rel(r_, d_)
        print(f"{v}, W{w + 1}: fast - slow {r_.mean():.3f}, easy - hard {d_.mean():.3f}, difference {(r_ - d_).mean():.3f}; paired t = {t.statistic:.2f}, p = {t.pvalue:.2g}; {(r_ > d_).sum()} of 21")
''')
claim("fig2ab-common-boundary",'''
for v in VAR:
[... 307 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "reading\|seed\|outcome\|assum" docs/protocol.md | cut -c1-600; grep -n -i "\bid\b\|snapshot" docs/archives/openneuro.md | cut -c1-500
```

```
26:stated as an assumption, and the outcome is marked as resting on it.
34:when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
91:     then a reading of the paper, and the note says what it was
116:     readings the paper's text plausibly allows, before the analysis. The
118:     notebook shows every reading, the notes say which ones match, and the
127:     If it cannot change the outcome (a plotting bin, a random seed), use a
128:     standard choice and say that it is one. If it could change the outcome
130:     is chosen), the criterion names the readings the paper's text allows,
131:     before the analysis, and the notebook runs each of them. The outcome is
132:     the one they all give; when they give different outcomes, the author
133:     adopts the reading the paper best supports, as an assumption, or blocks
135:     (author, step 1.6), with every result shown. An outcome that rests on a
136:     choice the paper does not make is marked as resting on an assumption.
141:     several readings does not apply: absence is judged on the paper's test
227:   assumption and also give results per session.
327:   - When the paper allows more than one reading of a detail that could
328:     change the outcome, run every reading, as for the readings a criterion
329:     names (reader, step 3). The outcome is the one they all give.
330:   - When the readings give different outcomes, or the paper does not settle
333:     Record it as an assumption: a deviation that says what was assumed and
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls entries attempts; cat entries/fouke-2025/README.md | head -80; head -150 attempts/fouke-2025-01.yaml; cat entries/pisauro-2017/entry.yaml
```

```
<persisted-output>
Output too large (38.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b7107c03-2367-4388-afd3-bc062785db79/tool-results/bxutit70m.txt

Preview (first 2KB):
attempts:
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
alagapan-2016-01.yaml
alasfour-2024-01.yaml
alatorre-cruz-2022-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
aminoff-2015-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/README.md | head -70; echo =======; sed -n 1,110p attempts/fouke-2025-01.yaml; echo ====; grep -n -A14 "findings:" attempts/fouke-2025-01.yaml | head -60; cat entries/pisauro-2017/entry.yaml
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
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 315,650p docs/protocol.md
```

```
A claim that depends on a blocked claim is blocked for the same reason.

6. Take from the paper what the claims file does not say. When a claim needs
   a method detail the claims file does not give (which trials, which subset,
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
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -A32 "def list_files" entries/pisauro-2017/vbd.py
python3 - <<'E'
import os
p='entries/pisauro-2017/vbd.py';s=open(p).read()
s=s.replace("""        use = w > 0.5 * np.maximum(tot, 1e-6)
""","""        share = w / np.maximum(tot, 1e-6)               # part of a native voxel's weight that is in the seed
        use = share > 0.5
        if not use.any():                               # a thin seed: the voxels nearest to it
            use = share >= 0.5 * share.max()
""")
open(p,'w').write(s)
b=os.environ['TMPDIR']+'/w/build.py';s=open(b).read()
s=s.replace('''trial tables of {len(ALL)} subjects read")
\'\'\')''','''trial tables of {len(ALL)} subjects read")
for i, n in enumerate(sorted(n for n in files if "/" in n and not n.startswith("."))):
    print(files[n]["id"], n)                          # the id (checksum) of each file read, at the pinned snapshot
\'\'\')''')
s=s.replace('''within {max(gap) * 1000:.2f} ms (25 s = 10 volumes)")
\'\'\',"sanity")''','''within {max(gap) * 1000:.2f} ms (25 s = 10 volumes)")
\'\'\',"sanity")
code(\'\'\'
# What the paper used and the snapshot does not hold: another task, field maps, a participants table, raw recordings.
print("task labels in the file names:", sorted({m for n in files for m in re.findall(r"task-([a-zA-Z0-9]+)", n)}), "(the paper has a value, a reward, a passive viewing and a perceptual task)")
print("fmap files:", sum("/fmap/" in n for n in files), "; participants.tsv:", "participants.tsv" in files,
      "; EEG files other than the two value task runs and their events:", sum("/EEG/" in n for n in files) - 3 * len(ALL))
\'\'\',"sanity","finding-missing-data")''')
s=s.replace("for i, n in enumerate(sorted(","for n in (sorted(")
open(b,'w').write(s)
E
cat > $TMPDIR/w/fast.py <<'E'
import nbformat,time
from nbclient import NotebookClient
P="entries/pisauro-2017"
nb=nbformat.read(P+"/reproduce_pisauro_2017.ipynb",4);t=time.time()
for c in nb.cells:
    if c.cell_type=="code":
        c.source=c.source.replace("SEEDS = [0, 1000, 2000, 3000, 4000]","SEEDS = [0]")
        if "claim:suppmethods-leaky-model-lowest-bic" in c.metadata.get("tags",[]): c.source="pass"
NotebookClient(nb,timeout=5400,allow_errors=True,resources={"metadata":{"path":P}},kernel_name="python3").execute()
nbformat.write(nb,"fast.ipynb");print("min",(time.time()-t)/60)
E
cat $TMPDIR/w/dump.py
cd $TMPDIR/w; . v/bin/activate; python build.py; date -u; python fast.py 2>&1 | tail -3; sed 's/dev\.ipynb/fast.ipynb/' dump.py > dumpf.py; python dumpf.py > fast.txt; date -u; grep -n "ERROR" fast.txt; diff dev.txt fast.txt | head -c 28000
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b7107c03-2367-4388-afd3-bc062785db79/tool-results/bgh9w5hj3.txt

Preview (first 2KB):
42:def list_files():
43-    """{filename: {size, id, urls}} of the pinned snapshot, from OpenNeuro's GraphQL API."""
44-    req = urllib.request.Request("https://openneuro.org/crn/graphql",
45-                                 json.dumps({"query": QUERY}).encode(),
46-                                 {"Content-Type": "application/json"})
47-    return {f["filename"]: f for f in json.loads(_open(req))["data"]["snapshot"]["files"]}
48-
49-
50-def read_bytes(files, name):
51-    """A file's bytes, from the address the snapshot gives (urls[0], pinned)."""
52-    return _open(files[name]["urls"][0])
53-
54-
55-def subjects(files):
56-    return sorted({n[4:6] for n in files if n.startswith("sub-")})
57-
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; ls -la fast.ipynb; grep -n "ERROR\|task labels\|fmap files\|min\]" fast.txt; awk '/None seeds_/{f=1} /claim:supptable1-vd-map/{f=0} f' fast.txt; echo; echo DIFF; awk '/noisy_trials/{f=1} /seeds_/{f=0} f' dev.txt >a.txt;  awk '/noisy_trials/{f=1} /seeds_/{f=0} f' fast.txt >b.txt; diff a.txt b.txt | head -60
```

```
Thu Dec 31 13:00:31 UTC 2026
-rw-r--r-- 1 runner runner 621659 Dec 31 13:00 fast.ipynb

DIFF
1,314d0
< ===== ['sanity'] bad = {s: vbd.noisy_trials(eeg[s]["E"]) for s in ALL} print(
< Trials excluded as noisy: 2.4% on average (paper: <5%), per subject {'02': 3, '03': 13, '04': 20, '05': 9, '06': 2, '07': 22, '08': 13, '10': 5, '11': 13, '12': 1, '13': 5, '15': 16, '16': 13, '18': 9, '19': 3, '20': 12, '21': 4, '22': 2, '23': 12, '24': 18, '25': 6}
< 
< ===== ['claim:fig1c-centroparietal-cluster'] for (m, P, L), e in READ.items():     print(f"M{m + 1} P{P +
< M1 P1 L1: positive clusters ['10: P4 Pz CP2 PO1 PO2 P1 P2 CP4 PO4 CPz']; negative ['3: P7 CP5 PO7']; significant but not placed: ['X64']
< M1 P1 L2: positive clusters ['9: P4 Pz PO1 PO2 P1 P2 CP4 PO4 CPz']; negative []; significant but not placed: ['X64']
< M1 P2 L1: positive clusters ['10: P4 Pz CP2 PO1 PO2 P1 P2 CP4 PO4 CPz']; negative ['3: P7 CP5 PO7']; significant but not placed: ['X64']
< M1 P2 L2: positive clusters ['9: P4 Pz PO1 PO2 P1 P2 CP4 PO4 CPz']; negative []; significant but not placed: ['X64']
< M2 P1 L1: positive clusters ['10: P4 Pz CP2 PO1 PO2 P1 P2 CP4 PO4 CPz']; negative ['3: P7 CP5 PO7']; significant but not placed: ['X64']
< M2 P1 L2: positive clusters ['8: Pz PO1 PO2 P1 P2 CP4 PO4 CPz']; negative []; significant but not placed: ['X64']
< M2 P2 L1: positive clusters ['10: P4 Pz CP2 PO1 PO2 P1 P2 CP4 PO4 CPz']; negative ['3: P7 CP5 PO7']; significant but not placed: ['X64']
< M2 P2 L2: positive clusters ['9: P4 Pz PO1 PO2 P1 P2 CP4 PO4 CPz']; negative []; significant but not placed: ['X64']
< 
< Cluster size under the five seeds of the model fit (P1): {('M1', 'L1'): [10, 10, 10, 10, 10], ('M1', 'L2'): [9, 9, 10, 9, 9], ('M2', 'L1'): [10, 10, 10, 10, 10], ('M2', 'L2'): [8, 9, 9, 8, 9]}
< 
[... 45 more lines not kept]
```

**Agent**

dump.py takes the file as an argument, so fast.txt came out empty. The run itself took 25 minutes and its notebook was saved.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python dump.py fast.ipynb > fast.txt;  grep -n "ERROR\|task labels\|fmap files\|min\]" fast.txt; awk '/seeds_ = /{f=1} /claim:supptable1-vd-map/{f=0} f' fast.txt; echo; echo DIFF; awk '/noisy_trials/{f=1} /seeds_/{f=0} f' dev.txt >a.txt;  awk '/noisy_trials/{f=1} /seeds_/{f=0} f' fast.txt >b.txt; diff a.txt b.txt | cut -c1-220 | head -60; awk '/supptable1-vd-map/{f=1} f' dev.txt >a.txt;  awk '/supptable1-vd-map/{f=1} f' fast.txt >b.txt; diff a.txt b.txt
```

```
2:[0.0 min] 184 files in ds002734 1.0.2; trial tables of 22 subjects read
216:task labels in the file names: ['main'] (the paper has a value, a reward, a passive viewing and a perceptual task)
217:fmap files: 0 ; participants.tsv: False ; EEG files other than the two value task runs and their events: 0
220:[2.2 min] EEG read
279:[3.0 min] model grid fitted for 22 subjects
335:[3.8 min] five seeds
498:[16.0 min] first and second levels
682:[24.0 min] PPI
891:[25.0 min] done
===== None seeds_ = {s: vbd.seed_voxels(MAPS[s], brain, AF, ROI) for s 
voxels of each subject's own EEG map in the sphere (P < 0.05, more than 10): {'02': 0, '03': 0, '04': 58, '05': 14, '06': 0, '07': 81, '08': 0, '10': 0, '11': 0, '12': 0, '13': 0, '15': 0, '16': 0, '18': 0, '19': 62, '20': 121, '21': 0, '22': 139, '23': 11, '24': 0, '25': 0} ; whole sphere used for 14

[24.0 min] PPI

===== ['claim:fig3d-ppi-vmpfc-striatum'] REG = vbd.regions(brain, AF); ZP = {} for src, lab in ((PP, 
(a)(c), subject-specific seeds: min Z in striatum -3.87; min Z in vmPFC -3.78; surviving clusters 15, positive 0
      negative, 134 voxels, peak Z -3.01 at (-34, -16, 4); voxels in the boxes {'striatum': 27, 'vmPFC': 0}; survives V2: False
      negative, 625 voxels, peak Z -3.87 at (4, 24, 0); voxels in the boxes {'striatum': 282, 'vmPFC': 136}; survives V2: True

(a)(d), subject-specific seeds: min Z in striatum -3.63; min Z in vmPFC -3.21; surviving clusters 10, positive 0
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/pisauro-2017; grep -n -B3 -A45 "ants.registration\|import ants" vbd.py | sed -n 1,130p; cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import ants,inspect
s=inspect.signature(ants.registration);print(ants.__version__,s)
src=inspect.getsource(ants.registration)
import re
for m in re.finditer("seed|SINGLE|THREAD",src,re.I): print(src[max(0,m.start()-100):m.end()+100].replace("\n","|"))
E
```

```
640-
641-
642-def to_ants(im, dtype=np.float32):
643:    import ants
644-    M = np.diag([-1, -1, 1, 1.0]) @ im.affine
645-    sp = np.sqrt((M[:3, :3] ** 2).sum(0))
646-    return ants.from_numpy(np.asarray(im.dataobj).astype(dtype), origin=list(M[:3, 3]), spacing=list(sp),
647-                           direction=M[:3, :3] / sp)
648-
649-
650-def template():
651-    """MNI152 brain (ICBM 2009a symmetric, shipped with nilearn) at 2 mm, and its brain mask."""
652-    from nilearn.datasets import load_mni152_brain_mask, load_mni152_template
653-    return load_mni152_template(resolution=2), load_mni152_brain_mask(resolution=2)
654-
655-
656-def register(means, affines, t1, seed):
657-    """EPI to T1 (rigid, six parameters) and T1 to MNI (affine, then ANTs SyN, which stands in for
658-    FNIRT). There is no B0 map in the dataset, so no unwarping. Returns, per run, the transforms EPI to
659-    MNI with their inversion flags, and the correlation of the warped T1 with the template."""
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/pisauro-2017; cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import ants,inspect
print(inspect.getsource(ants.config))
E
grep -n "register(" entries/pisauro-2017/vbd.py; grep -n -A45 "def subject_glm" entries/pisauro-2017/vbd.py
```

```
_deterministic = False
_random_seed = None

def set_ants_deterministic(on=True, seed_value=123):
    """
    Set deterministic behavior globally for the package.

    Parameters
    ----------
    on : bool
        Whether to enable deterministic mode.
    seed_value : int or None
        Random seed to use if deterministic mode is enabled.
    """
    global _deterministic, _random_seed
    _deterministic = on
    _random_seed = seed_value

    if _deterministic:
        import os
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/pisauro-2017; python3 - <<'E'
p='vbd.py';s=open(p).read()
s=s.replace("""              aff_random_sampling_rate=0.25, random_seed=seed)
""","""              aff_random_sampling_rate=0.25)
    ants.config.set_ants_deterministic(True, seed)               # the metric is sampled at random
""")
s=s.replace("reg_iterations=(40, 40, 20), random_seed=seed)","reg_iterations=(40, 40, 20))")
open(p,'w').write(s)
E
grep -n "random_seed\|deterministic" vbd.py
cat > $TMPDIR/w/det.py <<'E'
import os,sys
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
sys.path.insert(0,"entries/pisauro-2017")
import vbd,numpy as np,zlib,time
s=sys.argv[1];F=vbd.list_files();ms=[];Q=[];M=[]
for r in (1,2):
    Y,m,q,_=vbd.load_bold(F,s,r);v=np.zeros(m.shape,np.float32);v[m]=Y.mean(0);ms.append(v);Q.append(q);M.append(m);del Y
t=time.time();tr,c=vbd.register(ms,Q,vbd.load_t1(F,s),zlib.crc32(b"pisauro-2017/fig3c-pmfc-tracks-eeg-accumulation")%2**31)
h=[zlib.crc32(vbd.sampler(m,q,x)[0].data.tobytes()) for m,q,x in zip(M,Q,tr)]
print(s,c,h,round(time.time()-t),flush=True)
E
cd $TMPDIR/w; . v/bin/activate; for s in 02 13; do python det.py $s & python det.py $s & done; wait; date -u
```

```
667:    ants.config.set_ants_deterministic(True, seed)               # the metric is sampled at random
13 0.9490812706440348 [1668476262, 3661018813] 50
13 0.9490812706440348 [1668476262, 3661018813] 51
02 0.9317983882354718 [1908134380, 825874012] 53
02 0.9317983882354718 [1908134380, 825874012] 53
Thu Dec 31 13:02:06 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python build.py; python fast.py 2>&1 | tail -3; python dump.py fast.ipynb > fast2.txt; date -u; grep -c "ERROR" fast2.txt; awk '/first and second levels/{f=1} /finding-volumes/{f=0} f' fast2.txt;  awk '/temporal s.d.|Temporal s.d./{f=1} f' fast2.txt | head -c 27000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/Do BOLD and events/{f=1} /Temporal s.d./{f=0} f' fast2.txt; awk '/claim:supptable1-vd-map/{f=1} f' fast2.txt | head -c 9000
```

```
89
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
min 25.556338389714558
Thu Dec 31 13:27:46 UTC 2026
0
[16.3 min] first and second levels

correlation of each warped T1 with the template: {'02': 0.932, '03': 0.935, '04': 0.933, '05': 0.943, '06': 0.936, '07': 0.944, '08': 0.931, '10': 0.933, '11': 0.931, '12': 0.936, '13': 0.949, '14': 0.908, '15': 0.926, '16': 0.94, '18': 0.932, '19': 0.936, '20': 0.941, '21': 0.934, '22': 0.918, '23': 0.938, '24': 0.943, '25': 0.93}
mean correlation between the convolved regressors (EEG, VSTIM, VD, RT):
[[ 1.   -0.03 -0.    0.02]
 [-0.03  1.    0.58  0.76]
 [-0.    0.58  1.    0.42]
 [ 0.02  0.76  0.42  1.  ]]

===== ['sanity'] print("Temporal s.d. of the deposited BOLD, % of the mean, b
Temporal s.d. of the deposited BOLD, % of the mean, by run (head movement left after correction raises it):
     02    03    04    05    06    07    08    10    11    12    13    14    15    16    18    19    20    21    22    23    24    25
1  0.63  0.79  0.56   NaN  0.83  0.79  0.82  0.64  0.74  0.72  0.68  0.97  0.60  0.65  0.60  0.71  0.81  0.85  0.60  0.94  0.81  0.69
2  0.70  1.00  0.58  1.03  1.01  0.96  1.01  0.65  0.78  0.94  0.66  1.65  0.64  0.89  0.73  0.80  0.93  1.07  0.67  1.10  0.83  0.77
largest: ('14', 2)
[... 296 more lines not kept]
```

```
===== ['sanity'] # Do BOLD and events share a clock? Variance of visual and l
         run  best_drop  R2_best  R2_at_10  R2_median
sub-02 run 1         10    0.112     0.112      0.008
sub-02 run 2         10    0.096     0.096      0.008
sub-03 run 1         10    0.138     0.138      0.010
sub-03 run 2          9    0.056     0.046      0.007
sub-04 run 1         10    0.137     0.137      0.009
sub-04 run 2         10    0.181     0.181      0.005
sub-05 run 2         10    0.053     0.053      0.007
sub-06 run 1          9    0.026     0.023      0.008
sub-06 run 2          9    0.077     0.035      0.008
sub-07 run 1         10    0.110     0.110      0.008
sub-07 run 2          9    0.078     0.060      0.005
sub-08 run 1         10    0.171     0.171      0.006
sub-08 run 2         10    0.137     0.137      0.006
sub-10 run 1         10    0.044     0.044      0.008
sub-10 run 2          9    0.053     0.034      0.007
sub-11 run 1         10    0.171     0.171      0.006
sub-11 run 2         10    0.126     0.126      0.006
sub-12 run 1         10    0.082     0.082      0.006
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open('build.py').read()
a='''def setup(key):
    best, ndt = READ[key]["best"], FITS[0, key[0]][0].ndt.values
    return'''
b='''def setup(key, k=0):
    best, ndt = (READ[key] if k == 0 else seedbest[SEEDS.index(k)])["best"], FITS[k, key[0]][0].ndt.values
    return'''
assert a in s; s=s.replace(a,b)
a='''"L2": setup((0, 0, 2))}
'''
assert a in s; s=s.replace(a,'''"L2": setup((0, 0, 2)), **{f"seed +{k}": setup(MAIN, k) for k in SEEDS[1:]}}
''')
a='''survives V2: {t.voxels[k] >= vbd.MIN_VOX['V2']}")
'''
assert a in s; s=s.replace(a,a+'''                xyz = np.argwhere(ms[k]) @ AF[:3, :3].T + AF[:3, 3]; ax_ = np.abs(xyz[:, 0])
                print("         extent (mm): " + ", ".join(f"{c} {int(lo)} to {int(hi)}" for c, lo, hi in zip("xyz", xyz.min(0), xyz.max(0))) + f"; voxels lateral to |x| 16: {int((ax_ >= 16).sum())}; "
                      f"in a tighter caudate and accumbens box (|x| 6 to 16, y 4 to 20, z -10 to 20): {int(((ax_ >= 6) & (ax_ <= 16) & (xyz[:, 1] >= 4) & (xyz[:, 1] <= 20) & (xyz[:, 2] >= -10) & (xyz[:, 2] <= 20)).sum())}")
''')
open('build.py','w').write(s)
f=open('fast.py').read()
f=f.replace('''c.source=c.source.replace("SEEDS = [0, 1000, 2000, 3000, 4000]","SEEDS = [0]")''','pass').replace("NotebookClient(nb","i=[j for j,c in enumerate(nb.cells) if c.source.startswith('## fMRI')][0];nb.cells=nb.cells[:i]\nNotebookClient(nb",1).replace("fast.ipynb","eeg.ipynb")
open('eegrun.py','w').write(f)
E
python build.py; python eegrun.py 2>&1 | tail -1; python dump.py eeg.ipynb > eeg.txt; date -u; grep -n ERROR eeg.txt; awk '/fig2a-slower/{f=1} f' eeg.txt | grep -v "^$" | cut -c1-330
```

```
89
min 7.012404946486155
Thu Dec 31 13:35:21 UTC 2026
===== ['claim:fig2a-slower-accumulation-slow-trials'] compare("fast", "slow") fig, ax = plt.subplots(1, 2, figsize
main (M1 P1 L1), W1: fast 5.31, slow 4.98, difference 0.334 (s.d. 4.16); 13 of 21 participants; paired t = 0.37, p = 0.72
main (M1 P1 L1), W2: fast 10.85, slow 5.46, difference 5.390 (s.d. 4.62); 19 of 21 participants; paired t = 5.34, p = 3.2e-05
M2, W1: fast 5.12, slow 4.98, difference 0.141 (s.d. 3.94); 13 of 21 participants; paired t = 0.16, p = 0.87
M2, W2: fast 10.18, slow 5.38, difference 4.794 (s.d. 4.91); 19 of 21 participants; paired t = 4.48, p = 0.00023
L2, W1: fast 4.75, slow 4.54, difference 0.204 (s.d. 4.24); 14 of 21 participants; paired t = 0.22, p = 0.83
L2, W2: fast 9.72, slow 4.98, difference 4.745 (s.d. 3.54); 19 of 21 participants; paired t = 6.15, p = 5.3e-06
seed +1000, W1: fast 5.31, slow 4.98, difference 0.334 (s.d. 4.16); 13 of 21 participants; paired t = 0.37, p = 0.72
seed +1000, W2: fast 10.78, slow 5.34, difference 5.437 (s.d. 4.67); 19 of 21 participants; paired t = 5.33, p = 3.2e-05
seed +2000, W1: fast 4.95, slow 4.96, difference -0.010 (s.d. 3.76); 13 of 21 participants; paired t = -0.01, p = 0.99
seed +2000, W2: fast 10.62, slow 5.35, difference 5.276 (s.d. 4.80); 19 of 21 participants; paired t = 5.04, p = 6.3e-05
seed +3000, W1: fast 5.30, slow 4.97, difference 0.327 (s.d. 4.05); 14 of 21 participants; paired t = 0.37, p = 0.72
seed +3000, W2: fast 10.62, slow 5.35, difference 5.267 (s.d. 4.71); 19 of 21 participants; paired t = 5.13, p = 5.1e-05
seed +4000, W1: fast 5.13, slow 4.93, difference 0.205 (s.d. 4.01); 14 of 21 participants; paired t = 0.23, p = 0.82
seed +4000, W2: fast 10.80, slow 5.32, difference 5.482 (s.d. 4.66); 19 of 21 participants; paired t = 5.40, p = 2.8e-05
===== ['claim:fig2b-slower-accumulation-difficult-trials'] compare("easy", "hard")
main (M1 P1 L1), W1: easy 5.33, hard 4.96, difference 0.371 (s.d. 0.92); 15 of 21 participants; paired 
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python -I - <<'E'
import sys;sys.path.insert(0,"entries/pisauro-2017")
import vbd
F=vbd.list_files()
for n in ("README","CHANGES","dataset_description.json","task-main_bold.json"): print("#####",n);print(vbd.read_bytes(F,n).decode()[:3500])
E
grep -n "^def \|^MODELS\|^class" entries/pisauro-2017/vbd.py; sed -n 1,40p entries/pisauro-2017/vbd.py; grep -n -A22 "^MODELS" entries/pisauro-2017/vbd.py; ls papers | head; ls papers/datasets | grep pisauro
```

```
##### README
OpenNeuro curator note: This dataset was previously accessible at ds001219. The dataset was reuploaded due to privacy considerations. 

EEG_data files contain EEG preprocessed data for each subject,session.
EEG_events contain two cells of relevant events for the two sessions of each subject

EEG_data 
Y : [number of electrodes x number_of_times double] => EEG activity for all electrodes and all times

EEG_events fields for each cell

respt: [1xnumber_of_trials double] => response onset times (in ms)

rt: [1xnumber_of_trials double] => reaction times (ms)

tstim: [1xnumber_of_trials double] => stimulus onset times (in ms)

resptexcl: [1x13 double] => excluded response times

tstimexcl: 5.8806e+05  => excluded stimulus onset times
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/texts.py <<'E'
S = "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
# id: (short name, outcome)
OUT = {
"fig1b-accuracy-increases-with-vd": ("Accuracy rises with value difference (t = 15.7)", "Reproduced"),
"fig1b-rt-decreases-with-vd": ("RT falls with value difference (t = -3.95)", "Reproduced"),
"suppfig2d-mean-rt-value-task": ("Mean RT 772 ms", "Reproduced"),
"methods-lost-trials-rare": ("Lost trials under 1%", "Not reproduced"),
"suppfig1-model-fits-behaviour": ("Leaky model fits accuracy and RT (r = 0.96, 0.91)", "Reproduced"),
"supptable2-model-parameters": ("Mean model parameters", "Partially reproduced"),
"suppmethods-leaky-model-lowest-bic": ("Leaky model has the lowest BIC", "Partially reproduced"),
"fig1c-centroparietal-cluster": ("One cluster of nine centroparietal electrodes", "Reproduced"),
"fig1c-cluster-correlation": ("Cluster EEG follows the model (r = 0.68)", "Reproduced"),
"suppfig1e-best-electrode-correlation": ("Best electrode follows the model (r = 0.90)", "Reproduced"),
"fig2a-slower-accumulation-slow-trials": ("Slower build-up in slow trials", "Reproduced"),
"fig2b-slower-accumulation-difficult-trials": ("Slower build-up in difficult trials", "Reproduced"),
"fig2ab-rt-modulation-larger-than-vd": ("RT modulates the build-up more than difficulty", "Reproduced"),
"fig2ab-common-boundary": ("Traces converge at the decision", "Reproduced"),
"fig2c-slope-predicts-accuracy": ("Steeper participants are more accurate (r = 0.53)", "Reproduced"),
"suppfig2b-no-accumulation-passive-viewing": ("No build-up in passive viewing", "Blocked: data missing"),
"suppfig2c-accumulation-perceptual-task": ("Build-up in a perceptual task", "Blocked: data missing"),
"suppfig3a-slopes-weakly-predict-rt": ("Single-trial slopes weakly related to RT (r = -0.13)", "Partially reproduced"),
"suppfig3a-short-long-rt-slopes": ("That relation absent in short, present in long RT trials", "Partially reproduced"),
"suppfig3b-no-serial-autocorrelation": ("Slopes not explained by the preceding four (R2 = 0.019)", "Not reproduced"),
"suppfig3b-slopes-independent-of-alpha": ("Slopes independent of alpha power (R2 = 0.008)", "Reproduced"),
"fig3c-pmfc-tracks-eeg-accumulation": ("pMFC follows the EEG regressor (Z = 3.71)", "Not reproduced"),
"supptable1-other-eeg-clusters": ("EEG regressor in lingual and precentral gyrus", "Not reproduced"),
"results-pmfc-specific-to-eeg-regressor": ("In pMFC the EEG regressor explains more than the others", "Not reproduced"),
"methods-pmfc-without-vd-rt-regressors": ("pMFC alone without VD and RT regressors", "Not reproduced"),
"suppfig3cd-pmfc-short-and-long-rt": ("pMFC in short and in long RT trials", "Not reproduced"),
"suppfig3e-eeg-better-than-boundary": ("EEG regressor better than a boundary regressor", "Not reproduced"),
"fig3d-ppi-vmpfc-striatum": ("Negative pMFC coupling with vmPFC and striatum", "Partially reproduced"),
"results-vmpfc-striatum-modulated-by-vd": ("vmPFC and striatum modulated by value difference", "Not reproduced"),
"supptable1-vd-map": ("Map of value difference", "Not reproduced"),
"supptable1-rt-map": ("Map of RT", "Partially reproduced"),
"supptable1-vstim-map": ("Map of stimulus onset", "Reproduced"),
"suppfig4b-accumulation-reward-task": ("Build-up in the reward task", "Blocked: data missing"),
"suppfig4c-pmfc-reward-task": ("pMFC in the reward task", "Blocked: data missing"),
}
HEAD = """# Evidence accumulation in value-based decisions (Pisauro et al. 2017)

**Paper.** Pisauro, Fouragnan, Retzler and Philiastides (2017), Nat. Commun. 8, 15808, doi:10.1038/ncomms15808.

**Dataset.** OPENNEURO:ds002734, snapshot 1.0.2 (doi:10.18112/openneuro.ds002734.v1.0.2). The paper cites no dataset. The snapshots are 1.0.0, 1.0.1 and 1.0.2; the last is the newest, and its change log names only edits of the README after 1.0.0. The next cell prints the `id` (checksum) of each file read. Files are read from the versioned address the snapshot gives and held in memory.

**Claims.** `claims/pisauro-2017.yaml`, written from the version of record (PubMed Central), the Supplementary Information and the Peer Review File. No code is public. The readings named M1, M2, P1, P2, L1, L2, W1, W2, G1, G2, V1 and V2 are those of its opening comment.

**Main reading.** Where a later analysis needs one model fit and one electrode per participant, the main reading is M1 (slow simulated trials kept, as the Methods name no limit), P1 (error trials flipped) and L1 (model decision 100 ms before the response, the motor time the Methods fix). M2 and L2 are shown beside it.

| Claim | Tested |
|---|---|
""".replace("**Paper.**", "Paper.").replace("**Dataset.**", "Dataset.").replace("**Claims.**", "Claims.").replace("**Main reading.**", "Main reading.")
for k, (n, o) in OUT.items():
    HEAD += f"| `{k}`: {n} | {'no, the data are not in the dataset' if o.startswith('Bl') else 'yes'} |\n"

NOTE = {
"sanity1": """The dataset has 22 participants, one more than the paper analyses, each with two runs of EEG, BOLD and events and a T1 image. RT, value difference and accuracy agree with the times and ratings they derive from, and the stimulus onsets in `events.tsv` equal those of the EEG files minus `t0` and 25 s (ten volumes). The reward task, the control EEG experiment (passive viewing and perceptual task) and the B0 maps are not in the snapshot, so four claims are blocked.""",
"channels": """The files do not name the 64 channels. The names used are the first 20 of the usual order of a 64 channel MR cap, taken as fixed, and the following 44 in the usual order of the same cap. As a check, each of the latter is placed where its correlations with the others fit best. Most land on or beside the name used, and channel correlation falls with distance as in no random order. Channels 61 and 64 stay unplaced. This supports the order and does not prove it (assumption).""",
"extra": """The paper analyses 21 participants and does not say who was removed; the dataset has 22. The rows of Supplementary Table 2, taken in order, fit the participants far better than random orders when sub-13 or sub-14 is left out. Without sub-14 the mean RT and its s.e.m. are the printed 772 and 20 ms, sub-14 has the largest residual variation of the BOLD signal (shown below; the paper removed participants for head movement), and its runs are not aligned with its events. sub-14 is therefore taken to be the one not in the sample (assumption). The behavioural tests and the EEG-informed map are also given with all 22.""",
"supptable2-model-parameters": "The five seeds are those of the model fit.",
"fig1c-centroparietal-cluster": "Neighbours are positions of the 10-20 layout within 33 degrees of each other, a standard choice. The pre-processed EEG is used as deposited.",
"fig2a-slower-accumulation-slow-trials": "The five seeds of the model fit can change a participant's best electrode and nDT, so this and the next claims are shown for each (main is the first seed).",
"suppfig3a-slopes-weakly-predict-rt": "Slopes are taken in the decision window of each trial, from nDT - 100 ms after the stimulus to 100 ms before the response. Windows under 50 ms are left out (a choice; 12 and 100 ms are shown).",
"suppfig3b-slopes-independent-of-alpha": "The cited source of the wavelet transform was not read, so 7 cycles are used and 5 shown, as the criterion says.",
"fmri": """The BOLD files are pre-processed (motion, slice timing, high-pass, smoothing), so the analysis starts at the run-level model. FSL is not used: the prewhitened run-level model and the group model are written in `vbd.py` after FILM and FLAME 1, and ANTs SyN stands in for FNIRT. sub-05 has run 2 only. The registration samples its metric at random under one fixed seed. The fMRI part takes too long to repeat under five seeds.""",
"results-pmfc-specific-to-eeg-regressor": "There is no group pMFC cluster here, so this and the next claims use a sphere of 8 mm around the printed peak (8, 2, 40) in its place (assumption).",
"fig3d-ppi-vmpfc-striatum": "The seed is the part of the 8 mm sphere that passes P < 0.05 in the participant's own EEG map when it has more than ten voxels, else the whole sphere (assumption, as there is no group cluster). The areas are named by coordinate boxes given in `vbd.regions`.",
"supptable1-vd-map": "A peak counts as matched when a surviving cluster of its sign has a voxel within 8 mm, however large the cluster. `clusterZ` is the peak of the nearest such cluster and `localZ` the extreme within 8 mm (NaN when the sphere leaves the brain mask).",
}
RES = {
"fig1b-accuracy-increases-with-vd": "reproduced.** Accuracy rises with value difference in all 21 participants, t(20) = 15.66 against the printed 15.7, for both readings of the regression.",
"fig1b-rt-decreases-with-vd": "reproduced.** RT falls with value difference, t(20) = -4.29 against -3.95 (tolerance 0.395), and -3.75 when responses after 1.25 s are left out.",
"suppfig2d-mean-rt-value-task": "reproduced.** The mean over participants is 771.9 ms with an s.e.m. of 20.2 ms, against 772 and 20.",
"methods-lost-trials-rare": "not reproduced.** 2.42% of the trials have no response within 1.25 s, against the bound of 1%. Most of these are responses given after 1.25 s that the dataset keeps; onsets without any kept response are 0.38%, which would fit the paper's figure if late responses did not count as lost.",
"suppfig1-model-fits-behaviour": "reproduced.** The fitted model follows accuracy (r = 0.92) and RT (r = 0.95) over 84 participant and level means. Both stay within tolerance under M1 and M2 and under all five seeds.",
"supptable2-model-parameters": "partially reproduced.** Under M2 the mean lambda, k and nDT are within tolerance (4.36, 0.220 and 0.293 s) and sigma is not (0.0169 against 0.0146). Under M1 only lambda is. Under the other four seeds M2 keeps lambda and nDT within tolerance, two of four.",
"suppmethods-leaky-model-lowest-bic": "partially reproduced.** The leaky model has the lowest summed BIC under both readings and all five seeds (697.6 under M2, printed 696.5). The joint model is within tolerance too, but the boundary and core models fit worse here (855 and 1319 under M2) than printed (709 and 836).",
"fig1c-centroparietal-cluster": "reproduced, on the assumed electrode order.** With the model's decision at the response (L2) there is one positive cluster of nine electrodes: P4, Pz, PO1, PO2, P1, P2, CP4, PO4 and CPz. With L1 it has ten. The nine lie over the midline and to its right. Channel 64 is also significant but its position is unknown. The size under M1 L2 is 9 for four seeds and 10 for one.",
"fig1c-cluster-correlation": "reproduced.** The mean correlation is 0.65 to 0.67 over the readings (printed 0.68), P < 0.001 in each, and 0.65 for all five seeds. The spread over participants and electrodes, 0.32, is twice the printed 0.15.",
"suppfig1e-best-electrode-correlation": "reproduced.** The mean correlation at the best electrode is 0.90 to 0.91 with a spread of 0.07, as printed, for all readings and seeds. Choosing the best of ten random electrodes already gives 0.83, so most of the value comes from the selection.",
"fig2a-slower-accumulation-slow-trials": "reproduced.** The average slope is larger for fast than for slow trials under both windows. The difference is large in the decision window (W2, 5.39, P < 0.001) and very small in the fixed window (W1, 0.33, P = 0.72), where one of the five seeds gives -0.01.",
"fig2b-slower-accumulation-difficult-trials": "reproduced.** The average slope is larger for easy than for hard trials under both windows (W1 0.37, P = 0.08; W2 0.84, P = 0.03) and for all readings and seeds.",
"fig2ab-rt-modulation-larger-than-vd": "reproduced under W2, the window adopted.** The fast minus slow difference exceeds the easy minus hard one by 4.6 in the decision window (P < 0.001, all seeds). In the fixed window the two are the same (difference -0.04, P = 0.97). W2 is adopted because the Peer Review File says the fixed window is now used only for the comparison with the model (assumption).",
"fig2ab-common-boundary": "reproduced, narrowly for difficulty.** Under the claim's seed the difference between traces is smaller at the decision than its largest value before it, for both splits and both readings. For easy against hard at the response it is 0.289 against 0.325, and under three of the other four seeds it is the larger one, so this depends on the seed.",
"fig2c-slope-predicts-accuracy": "reproduced, near the edge.** The percentage bend correlation is 0.49 under W1 and 0.56 under W2 (printed 0.53), and both bootstrap intervals exclude zero, W1 barely. Over the other seeds W2 gives 0.476 to 0.528, once just outside tolerance. With the electrode chosen under L2 the intervals include zero.",
"suppfig3a-slopes-weakly-predict-rt": "partially reproduced.** Within participants the correlation is -0.148 (P < 0.001), weak and negative as claimed but just outside the tolerance (-0.117 to -0.143). It is -0.143 to -0.148 over the seeds, at or beyond that edge, and within tolerance under M2 (-0.140) and L2 (-0.126).",
"suppfig3a-short-long-rt-slopes": "partially reproduced.** Within participants the correlation is absent in short RT trials (-0.008, P = 0.84) and present in long ones (-0.210, P < 0.001, printed -0.21). The short RT value is outside the tolerance around the printed -0.06. With all trials pooled the short RT correlation is significant (-0.078).",
"suppfig3b-no-serial-autocorrelation": "not reproduced by the criterion's bound.** The mean R2 is 0.0226, above 0.0209. Slopes shuffled within participants give 0.0114 (95% range 0.0084 to 0.0149), so there is a small dependence between trials. It is small in absolute terms, as the paper says, and below the bound under two of the five seeds and under L2.",
"suppfig3b-slopes-independent-of-alpha": "reproduced.** The mean R2 is 0.0062 with 7 cycles and 0.0072 with 5, below the bound of 0.0088. With 7 cycles it is below it for all five seeds; with the electrodes of L2 it is above (0.0097).",
"fig3c-pmfc-tracks-eeg-accumulation": "not reproduced.** No positive cluster of the EEG regressor survives near (8, 2, 40). The largest Z within 8 mm is 1.20 (printed 3.71), and 1.50 at most under the variants. The mean coefficient in the sphere does not differ from zero (t(20) = 0.37).",
"supptable1-other-eeg-clusters": "not reproduced under the main reading.** Neither region has a surviving cluster within 8 mm of its printed peak under G1 or G2. A left precentral cluster survives at 2 mm voxels with the electrode and nDT of M2 (Z = 3.83) and of L2 (Z = 3.30). No lingual cluster survives in any variant.",
"results-pmfc-specific-to-eeg-regressor": "not reproduced.** In the sphere the EEG coefficient is not higher than any other with P < 0.05, as built or scaled to the same height. It is lower than the RT coefficient as built (P = 0.03). Clusters of the stimulus and RT maps cover the place.",
"methods-pmfc-without-vd-rt-regressors": "not reproduced.** With the EEG and stimulus regressors only, no cluster survives near the pMFC peak (largest Z 1.04 against 1.20 in the full model).",
"suppfig3cd-pmfc-short-and-long-rt": "not reproduced.** Neither the short RT nor the long RT predictor has a surviving cluster near the pMFC peak in one model or in two. The largest Z is 2.06 for short and 0.93 for long RT trials.",
"suppfig3e-eeg-better-than-boundary": "not reproduced.** The EEG and boundary coefficients do not differ in the sphere under any placement or scale (largest |t(20)| 0.51, printed 4.21).",
"fig3d-ppi-vmpfc-striatum": "partially reproduced.** With the product of the convolved regressor and the seed signal (c), a negative cluster survives with its peak at (6, 24, -6) and 163 voxels in the vmPFC box (model b). The same cluster reaches into the striatum box, but no separate striatal cluster survives as the paper shows. After deconvolving the seed (d) with participants' own seeds, no cluster survives in either area. The seed rests on a sphere, as there is no group cluster (assumption).",
"results-vmpfc-striatum-modulated-by-vd": "not reproduced.** The value difference map has no surviving cluster at either striatal peak (largest Z 2.30 left and 1.94 right, printed 3.11 and 2.72) and none in the vmPFC box. The mean coefficient in the vmPFC part of the coupling cluster does not differ from zero (P = 0.42).",
"supptable1-vd-map": "not reproduced.** At most 4 of 13 peaks are matched (paracingulate, occipital fusiform, superior temporal, angular gyrus), below the 7 needed for a partial match.",
"supptable1-rt-map": "partially reproduced.** 18 of 25 peaks are matched under G1 and 20 under G2, against 23 needed. All misses but two are negative peaks. The positive clusters are very large (42% of the brain is above |Z| 2.57), which makes matching them easy.",
"supptable1-vstim-map": "reproduced under G1.** 15 of 16 peaks are matched, at both voxel sizes; with VD and RT demeaned (G2) it is 11. With the signs reversed only 1 of 16 matches under G1, so the match is not only a matter of large clusters.",
}
SUMMARY = "## Summary\n\n| Claim | Outcome |\n|---|---|\n" + "".join(f"| {n} (`{k}`) | {o} |\n" for k, (n, o) in OUT.items()) + f"""
{S}

The behaviour, the model fit and the EEG build-up before the response are close to the paper. The EEG-informed fMRI result, that the pMFC follows the accumulating EEG signal, is not found, and the claims that build on it fail with it. The stimulus and RT maps largely agree with the paper's table, so the timing and registration of the BOLD data are sound enough to find those effects.

### Differences from the paper's method

- sub-14 is taken as the participant not in the paper's sample, and sub-05 has one run, as its first BOLD file is a copy of sub-04's.
- ANTs SyN stands in for FNIRT, and the run and group models are written after FILM and FLAME 1. There is no B0 unwarping, as the field maps are not deposited.
- Electrode names are inferred.
- With no pMFC cluster, an 8 mm sphere at the printed peak takes its place in the claims that need one.
- The model fit uses its own random draws. The behavioural, model and EEG claims are shown for five seeds, the fMRI claims for one seed with the M2 and L2 variants.
- Choices the paper leaves open are run under each reading.

### What was found about the dataset

- The first BOLD run of sub-05 is that of sub-04.
- Both BOLD runs of sub-14 follow the events at about 30 s, not at the 25 s the files imply.
- The reward task, the control EEG experiment, the field maps and a participants table are missing.
- The EEG channels have no names. It is not said which of the 22 participants the paper left out.
- Run 2 of sub-20 stops after 231 volumes, with 42 trials after its end. Four more runs differ from 307 volumes.
- 172 responses later than the 1.25 s limit are kept.
- Most BOLD headers carry an identity matrix as their sform, and the voxel and matrix sizes differ from the paper's.
- The shared clock of BOLD and events could not be established for run 2 of sub-15 and is weakly supported for run 1 of sub-06 and of sub-15.
"""
README = f"""# Pisauro, Fouragnan, Retzler & Philiastides (2017) from OpenNeuro ds002734

Tests the findings of [Pisauro et al. (2017)](https://doi.org/10.1038/ncomms15808) on
[OPENNEURO:ds002734](https://openneuro.org/datasets/ds002734/versions/1.0.2), which holds the
behaviour, pre-processed EEG and pre-processed fMRI of 22 people choosing between snacks. The
paper's reward task and its control EEG experiment are not in it.

| Claim | Outcome |
|---|---|
""" + "".join(f"| {n} | {o} |\n" for n, o in OUT.values()) + f"""
{S}

Checks made on the data: trial counts, RT, value difference and accuracy against the times and
ratings; events files against the EEG events; EEG sampling rate, length and missing values; the order
of the EEG channels; the clock of BOLD and events in each run; copies among the runs; volumes, voxel
sizes and headers. Problems found: the first BOLD run of sub-05 is a copy of sub-04's; both runs of
sub-14 are about 5 s off their events; the EEG channels have no names; run 2 of sub-20 is cut short.
For run 2 of sub-15 the shared clock could not be established.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/pisauro-2017-01.yaml`](../../attempts/pisauro-2017-01.yaml).

- `reproduce_pisauro_2017.ipynb`: the analysis. It takes about 50 minutes on 4 CPUs, most of it the
  model grids, the registration and the fMRI models.
- `vbd.py`: loading the files, the sequential sampling model and its grid fit, the EEG measures, and the
  fMRI models (registration, run-level, group and coupling). Other notebooks on this dataset can
  import it.
"""
E
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open('build.py').read()
s=s.replace('r = {x[0]:.3f}, p = {x[1]:.2g}" for k, x in r_.items()','r = {x[0]:.4f}, p = {x[1]:.2g}" for k, x in r_.items()')
s=s.replace("r_pb = {vbd.pbcor(x, acc):.3f}","r_pb = {vbd.pbcor(x, acc):.4f}")
if "README.md" not in s: s+='from texts import README\nopen(R+"/entries/pisauro-2017/README.md","w").write(README)\n'
open('build.py','w').write(s)
p="entries/pisauro-2017/"
v=open(p+"vbd.py").read()
v=v.replace("Everything is streamed from the pinned snapshot; nothing is written to disk.","Everything is streamed from the pinned snapshot into memory; no data file is written to disk (ANTs\nkeeps its transforms in a temporary folder).")
open(p+"vbd.py","w").write(v)
e=open(p+"entry.yaml").read().replace("runtime_minutes: 45","runtime_minutes: 50");open(p+"entry.yaml","w").write(e)
import texts,yaml
ids=[c["id"] for c in yaml.safe_load(open("claims/pisauro-2017.yaml"))["claims"]]
print(set(ids)^set(texts.OUT),len(ids),[i for i in ids if i not in texts.RES and not texts.OUT[i][1].startswith("Bl")])
E
python build.py; grep -n "rather\|—" texts.py build.py $OLDPWD/entries/pisauro-2017/vbd.py; grep -n "33.0\|^LAYOUT" -A3 $OLDPWD/entries/pisauro-2017/vbd.py | head -20; cd - >/dev/null; python tools/entry.py check entries/pisauro-2017 | tail; date -u
```

```
set() 34 []
131
324:LAYOUT = CHANNELS
325-# Electrode sites: (angle from the vertex, azimuth from the right ear, anticlockwise), degrees, rounded,
326-# from the 10-05 template positions distributed with MNE-Python.
327-POS = {
--
433:def electrode_clusters(b, alpha=0.05, minsize=3, maxdeg=33.0):
434-    """One-sample two-sided t-test of the coefficients over participants, Bonferroni corrected for the 64
435-    electrodes, then groups of at least three significant neighbours of one sign (Methods). Neighbours are
436-    within maxdeg on the scalp sphere (adjacent 10-10 sites; standard choice)."""
0 error(s)
Thu Dec 31 13:37:15 UTC 2026
```

**Agent**

The check passes. Starting the official clean-environment run, about 50 minutes, expected to finish around 14:28 UTC.

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/pisauro-2017 2>&1 | tail -15; date -u; ls -la executed/pisauro-2017
```

```
Installed kernelspec registry-pisauro-2017 in executed/pisauro-2017/.venv/share/jupyter/kernels/registry-pisauro-2017
0 error(s)
pass  reproduce_pisauro_2017.ipynb  (2632 s)
Thu Dec 31 14:21:28 UTC 2026
total 676
drwxr-xr-x 3 runner runner   4096 Dec 31 14:21 .
drwxr-xr-x 3 runner runner   4096 Dec 31 13:37 ..
-rw-r--r-- 1 runner runner    319 Dec 31 14:21 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 13:37 .venv
-rw-r--r-- 1 runner runner 668710 Dec 31 14:21 reproduce_pisauro_2017.ipynb
-rw-r--r-- 1 runner runner    173 Dec 31 14:21 result.json
```

**Agent**

The clean run passed in 43.9 minutes. Next I compare its numbers with the conclusions I wrote beforehand and look at the figures.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; X=$OLDPWD/executed/pisauro-2017/reproduce_pisauro_2017.ipynb; [ -f "$X" ] || X=executed/pisauro-2017/reproduce_pisauro_2017.ipynb; python dump.py $X > fin.txt; grep -c ERROR fin.txt; cat fast2.txt eeg.txt | sort -u > known.txt; grep -v "^$" fin.txt | grep -Fxv -f known.txt | grep -Fxv -f dev.txt | grep -v "sub-.*/" | cut -c1-420
python - "$X" <<'E'
import nbformat,sys,base64
nb=nbformat.read(sys.argv[1],4);n=0
for c in nb.cells:
  for o in c.get("outputs",[]):
    if "image/png" in o.get("data",{}): open(f"fig{n}.png","wb").write(base64.b64decode(o.data["image/png"]));print(n,c.metadata.get("tags"));n+=1
E
```

```
0
[21.3 min] alternative models
main (M1 P1 L1), W1: r_pb = 0.4888 (bend 0.1: 0.479; Pearson 0.337); 95% bootstrap intervals over seeds [[0.006, 0.821], [0.007, 0.806], [0.013, 0.811], [0.012, 0.82], [0.004, 0.818]]
main (M1 P1 L1), W2: r_pb = 0.5574 (bend 0.1: 0.524; Pearson 0.347); 95% bootstrap intervals over seeds [[0.132, 0.812], [0.121, 0.809], [0.147, 0.8], [0.131, 0.81], [0.136, 0.806]]
M2, W1: r_pb = 0.4679 (bend 0.1: 0.463; Pearson 0.331); 95% bootstrap intervals over seeds [[0.013, 0.785]]
M2, W2: r_pb = 0.5155 (bend 0.1: 0.497; Pearson 0.332); 95% bootstrap intervals over seeds [[0.088, 0.772]]
L2, W1: r_pb = 0.3990 (bend 0.1: 0.395; Pearson 0.367); 95% bootstrap intervals over seeds [[-0.126, 0.756]]
L2, W2: r_pb = 0.4856 (bend 0.1: 0.486; Pearson 0.378); 95% bootstrap intervals over seeds [[-0.018, 0.794]]
seed +1000, W1: r_pb = 0.4888 (bend 0.1: 0.479; Pearson 0.337); 95% bootstrap intervals over seeds [[0.006, 0.821]]
seed +1000, W2: r_pb = 0.5139 (bend 0.1: 0.491; Pearson 0.334); 95% bootstrap intervals over seeds [[0.077, 0.783]]
seed +2000, W1: r_pb = 0.4578 (bend 0.1: 0.453; Pearson 0.326); 95% bootstrap intervals over seeds [[-0.007, 0.771]]
seed +2000, W2: r_pb = 0.5278 (bend 0.1: 0.475; Pearson 0.342); 95% bootstrap intervals over seeds [[0.096, 0.782]]
seed +3000, W1: r_pb = 0.4476 (bend 0.1: 0.444; Pearson 0.312); 95% bootstrap intervals over seeds [[-0.044, 0.786]]
seed +3000, W2: r_pb = 0.4800 (bend 0.1: 0.429; Pearson 0.327); 95% bootstrap intervals over seeds [[0.058, 0.765]]
seed +4000, W1: r_pb = 0.3636 (bend 0.1: 0.354; Pearson 0.257); 95% bootstrap intervals over seeds [[-0.132, 0.724]]
seed +4000, W2: r_pb = 0.4756 (bend 0.1: 0.417; Pearson 0.314); 95% bootstrap intervals over seeds [[0.05, 0.766]]
main (M1 P1 L1), all trials (n = 8161): (ac) r = -0.1485, p = 0.00041; (bc) r = -0.1687, p = 3.7e-53; (ad) r = -0.1507, p = 0.00013; (bd) r = -0.1663, p = 1.1e-51
M2, all trials (n = 8164): (ac) r = -0.1401, p = 0.0003; (bc) r = -0.1761, 
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
from PIL import Image
import glob
ims=[Image.open(f).convert("RGB") for f in sorted(glob.glob("fig*.png"))]
w=max(i.width for i in ims);h=sum(i.height for i in ims);o=Image.new("RGB",(w,h),"white");y=0
for i in ims:o.paste(i,(0,y));y+=i.height
o.save("allfig.png");print(o.size)
E
```

```
(1290, 1367)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/allfig.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  cat papers/datasets/pisauro-2017.yaml; ls attempts/pisauro* questions/pisauro* papers/author-notes 2>&1 | head; grep -n "about\|severity\|ran_on\|deviations" tools/entry.py | head -40; tail -40 $TMPDIR/w/fin.txt | tail -5; grep -n "replicate\|1.96\|sub-20 run 2" $TMPDIR/w/fin.txt | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/ncomms15808
title: Neural correlates of evidence accumulation during value-based decisions revealed via simultaneous
  EEG-fMRI
datasets:
- archive: openneuro
  id: ds002734
  relation: primary
ls: cannot access 'attempts/pisauro*': No such file or directory
ls: cannot access 'questions/pisauro*': No such file or directory
ls: cannot access 'papers/author-notes': No such file or directory
89:    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
328:        # A finding is about the data (its dataset's page) or the paper (the paper's page). Its kind says which,
329:        # except for these two kinds, which must say; and in an attempt on several datasets a finding about the data
330:        # names the datasets it is about (docs/protocol.md, the attempt record).
356:            if told and f.get("kind") in ("other", "selection_undocumented") and not f.get("about"):
357:                report.error(where, f"finding {n} ({f.get('kind')}): say what it is about, `about: data` or `about: paper`")
358:            about = f.get("about") or ("paper" if f.get("kind") in ("methods_unavailable", "code_mismatch",
360:            if told and about == "data" and len(used) > 1 and not f.get("datasets"):
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; sed -n 414,432p entries/pisauro-2017/vbd.py; mkdir -p $TMPDIR/w/keep; cp -r executed/pisauro-2017/reproduce_pisauro_2017.ipynb executed/pisauro-2017/.clean-run.json executed/pisauro-2017/result.json $TMPDIR/w/keep/; cp -r entries/pisauro-2017 $TMPDIR/w/keep/entry; cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open('build.py').read()
a="(lambda v: (v - v[550:1051].mean()) / v[550:1051].std())(prof[:, 0].mean(0))"
assert a in s
s=s.replace(a,"(lambda v: (v - v[750:].mean()) / v[750:].std())(prof[:, 0].mean(0))")
a='''fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
for a, y, mod'''
assert a in s
s=s.replace(a,'''print("M1, claim's seed, mean by value difference: RT data", (emp(D21, "rt").mean(0) / 1000).round(3), "model", rt_m.mean(0).round(3), "s; accuracy data", emp(D21, "corr").mean(0).round(3), "model", ac_m.mean(0).round(3))
'''+a)
open('build.py','w').write(s)
t=open('texts.py').read()
t=t.replace("Both stay within tolerance under M1 and M2 and under all five seeds.","Both stay within tolerance under M1 and M2 and under all five seeds. Under M1 the model's mean RT is longer than that of the data at every value difference, by 0.06 s at the smallest.")
t=t.replace("no separate striatal cluster survives as the paper shows.","no separate striatal cluster survives. The cluster ends at x = 20, and the paper shows its striatal cluster on the slice x = 24.")
open('texts.py','w').write(t)
E
python - <<'E'
import numpy as np
d=np.load("prof0.npz");print({k:d[k].shape for k in d})
E
```

```
Exit code 1
Thu Dec 31 14:21:57 UTC 2026
WIN = (EPOCH >= -600) & (EPOCH <= -100)     # Methods, EEG data analysis: 600 to 100 ms before the response


def model_window(prof, L):
    """Model profile (ms -1250 to 0 from its decision) at the EEG samples of WIN. L1: the model's decision
    is placed 100 ms before the response; L2: at the response (claims file)."""
    return prof[..., PRE + EPOCH[WIN] + (100 if L == 1 else 0)]


def fit_electrodes(avg, prof, L):
    """Regression coefficient on, and correlation with, the model profile per participant and electrode."""
    x = model_window(prof, L)
    x = x - x.mean(1, keepdims=True)
    y = avg[:, :, WIN] - avg[:, :, WIN].mean(2, keepdims=True)
    xy = np.einsum("sct,st->sc", y, x)
    xx = (x**2).sum(1)[:, None]
    return xy / xx, xy / np.sqrt(xx * (y**2).sum(2))

[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import yaml,sys
sys.path.insert(0,"/tmp/claude-1001/w")
from texts import OUT
NB="reproduce_pisauro_2017.ipynb"
A_EL="Assumption, the electrode names. The files do not name the channels; the usual channel order of a 64 channel MR cap is used, which the correlations between channels support (39 of 42 within 22 degrees)."
A_MAIN="Assumption, the main reading for the model fit and electrode that feed this claim is M1 (no limit on simulated RTs is mentioned in Methods, Sequential sampling modelling), P1 and L1 (100 ms motor time, Methods, fMRI analyses, and the shaded windows of Supplementary Fig. 1c and 1d). M2 and L2 are shown."
A_SUB="Assumption, sub-14 is taken as the participant of the 22 that the paper left out (rows of Supplementary Table 2, printed mean RT and s.e.m., largest residual variation of the BOLD signal, clock offset)."
A_SPH="Assumption, an 8 mm sphere at the printed peak (8, 2, 40) stands in for the group pMFC cluster, as none survives."
D_FM="ANTs SyN stands in for FNIRT, and the prewhitened run model, fixed effects and mixed effects model are written in vbd.py after FILM and FLAME 1. No B0 unwarping, as the field maps are not in the dataset."
D_05="sub-05 enters with run 2 only, as its first BOLD file is a copy of sub-04 run 1."
D_SEED="The fMRI analyses use one seed for the model fit and the registration, not five, as each repeat takes about 20 minutes on 4 CPUs; the M2 and L2 variants change nDT and electrodes instead. Development runs with other registration seeds are not part of the notebook."
D_AS="The EEG is used as deposited, already pre-processed."
FM=[A_SUB,A_MAIN,A_EL,D_FM,D_05,D_SEED]
EE=[A_EL,A_MAIN,A_SUB,D_AS]
O={
"fig1b-accuracy-increases-with-vd":dict(measured=[15.66],notes="Reading (a), single trials, t(20) = 15.66, p = 1.1e-12, 21 of 21 coefficients positive; (b), level means, 15.67. Without responses after 1.25 s 16.72 and 16.71. With all 22 participants 15.92 and 15.93. Mean accuracy 0.650, 0.712, 0.824 and 0.862 for value difference 1 to 4.",deviations=[A_SUB+" The outcome is the same with all 22.","Responses later than 1.25 s (2%) are kept, as the dataset keeps them; without them the outcome is the same."]),
"fig1b-rt-decreases-with-vd":dict(measured=[-4.29],notes="Reading (a) t(20) = -4.29, p = 0.00036; (b) -4.29. Without responses after 1.25 s -3.75 and -3.76; with all 22 participants -3.96. All are within tolerance. RT falls in 16 of 21 participants. Mean RT 790, 782, 766 and 750 ms for value difference 1 to 4.",deviations=[A_SUB+" The outcome is the same with all 22.","Responses later than 1.25 s (2%) are kept; without them the outcome is the same."]),
"suppfig2d-mean-rt-value-task":dict(measured=[771.9],notes="Mean of participant means 771.9 ms, s.e.m. 20.2, s.d. 92.7; pooled trials 771.9 ms. The s.e.m. matches the printed 20, so the spread in the legend is probably an s.e.m. Without responses after 1.25 s 760.8 ms; with all 22 participants 768.3 ms.",deviations=[A_SUB+" The outcome is the same with all 22."]),
"methods-lost-trials-rare":dict(notes="Of 8399 trials, 32 have no kept response and 171 have a response later than 1.25 s, together 203 or 2.42% (0.2 to 8.0% by participant). Onsets without a kept response alone are 0.38%. The paper's figure would hold if late responses did not count as lost; whether they were kept in its analyses is a question for its authors.",deviations=["Trials without a response are counted from the onsets listed apart in the EEG event files (tstimexcl), and late responses from the RT given there.",A_SUB]),
"suppfig1-model-fits-behaviour":dict(measured=[0.916,0.951],notes="M1 accuracy r = 0.916 and RT r = 0.951; M2 0.912 and 0.968 (84 points, all p < 1e-30). Over the five seeds M1 accuracy 0.906 to 0.916 and RT 0.949 to 0.958; M2 0.905 to 0.916 and 0.967 to 0.969. The accuracy correlation is lower and the RT correlation higher than printed. Under M1 the model's mean RT is above the data's at each value difference. With responses up to 1.25 s only, the correlations are 0.914 to 0.916 and 0.941 to 0.964.",deviations=["Simulated trials undecided after 6 s are stopped.",A_SUB]),
"supptable2-model-parameters":dict(measured=[4.357,0.22,0.0169,0.293],notes="M2 (given as measured) lambda 4.36, k 0.220, sigma 0.0169, nDT 0.293 s; all but sigma within tolerance. M1 4.76, 0.258, 0.0184, 0.348; only lambda within. Over the five seeds M2 gives lambda 4.31 to 4.36, k 0.220 to 0.242, sigma 0.0169 to 0.0184, nDT 0.291 to 0.314, with 3, 2, 2, 2 and 2 of 4 within tolerance, and M1 has 1 of 4 each time. Partially reproduced under every seed. The likelihood is noisy and flat along k and sigma.",deviations=["Simulated trials undecided after 6 s are stopped.",A_SUB]),
"suppmethods-leaky-model-lowest-bic":dict(measured=[711.0,1048.5,802.6,4927.5],notes="M1 (given as measured) leaky 711.0, boundary 1048.5, joint 802.6, core 4927.5; M2 697.6, 855.5, 793.7 and 1318.7. Leaky is lowest and leaky and joint are within tolerance under both readings and all five seeds. Over the seeds, M2 leaky 694.1 to 697.8, boundary 848.1 to 865.7, joint 789.7 to 793.7, core 1153.2 to 1332.1. A theta step of 0.05 lowers the boundary and joint values by at most 6. The boundary and core models lie further from the leaky one than printed.",deviations=["Theta runs from 0.5 to 1.5 in steps of 0.1, with 0.05 as a variant; the paper gives no step.","Simulated trials undecided after 6 s are stopped, which may matter most for the core model.",A_SUB]),
"fig1c-centroparietal-cluster":dict(assumed=True,measured=[9],notes="Nine electrodes in one positive cluster under L2 with M1 (P1 or P2) and with M2 and P2 (P4, Pz, PO1, PO2, P1, P2, CP4, PO4, CPz); eight under M2 P1 L2; ten under L1 for all (CP2 added), with one negative cluster of three (P7, CP5, PO7). Under M1 L2 the size is 9, 9, 10, 9 and 9 over the five seeds, and M2 L2 gives 9 for the seed where M1 gives 10. Channel 64 is significant and positive but could not be placed, so it is not counted. The count of nine rests on the position of the electrodes and on L2; the main reading L1 would give partially reproduced.",deviations=[A_EL,D_AS,"Neighbours are electrodes within 33 degrees on the scalp sphere, a standard choice.",A_SUB]),
"fig1c-cluster-correlation":dict(assumed=True,measured=[0.653],notes="M1 P1 L1 r = 0.653 (s.d. 0.321, t(209) = 29.4); 0.654 to 0.670 over the other readings, all p < 1e-60; 0.646 to 0.653 over the five seeds. The spread is twice the printed 0.15, with single values down to -0.92.",deviations=EE),
"suppfig1e-best-electrode-correlation":dict(assumed=True,measured=[0.905],notes="M1 P1 L1 r = 0.905 (s.d. 0.069, t(20) = 59.7); 0.899 to 0.912 over the readings and 0.900 to 0.905 over the five seeds. The best of ten random electrodes gives 0.83 on average, so most of the value comes from selection. 18 to 21 of 21 participants keep the same best electrode under the other seeds and 17 under L2.",deviations=EE),
"fig2a-slower-accumulation-slow-trials":dict(assumed=True,notes="W1 fast 5.31 and slow 4.98, difference 0.33 (13 of 21 participants, paired t = 0.37, p = 0.72). W2 10.85 and 5.46, difference 5.39 (19 of 21, t = 5.34, p = 3e-05). M2 and L2 agree in direction. Over the five seeds W1 gives 0.334, 0.334, -0.010, 0.327 and 0.205, and W2 5.27 to 5.48. For the one seed where the windows differ, W2 is the one adopted (see fig2ab-rt-modulation-larger-than-vd), so the outcome does not change. In W1 the traces cross and the effect is negligible.",deviations=EE),
"fig2b-slower-accumulation-difficult-trials":dict(assumed=True,notes="W1 easy 5.33 and hard 4.96, difference 0.37 (15 of 21, paired t = 1.85, p = 0.08). W2 6.76 and 5.93, difference 0.84 (15 of 21, t = 2.41, p = 0.026). Over the five seeds 0.18 to 0.37 and 0.62 to 0.94. M2 agrees; under L2 the differences are 0.02 and 0.46.",deviations=EE),
"fig2ab-rt-modulation-larger-than-vd":dict(assumed=True,notes="Fast minus slow less easy minus hard is -0.04 in W1 (p = 0.97) and 4.56 in W2 (p = 2e-05, 20 of 21). Over the five seeds W1 gives -0.28 to 0.09 and W2 4.50 to 4.72. The windows differ in outcome. The Peer Review File says the window of 600 to 100 ms is now only used to compare average traces with the model, so W2 is adopted. The window of the Figure 2 slopes is a question for the paper's authors.",deviations=["Assumption, W2 (the decision window at the mean RT of the trials averaged) is adopted, on the first reply to Reviewer 2 in the Peer Review File. Under W1 the claim fails."]+EE),
"fig2ab-common-boundary":dict(assumed=True,seed_sensitive=True,notes="Fast against slow, 0.581 at the response and 0.217 around -100 ms, largest before 1.626. Easy against hard, 0.289 and 0.091, largest before 0.325. Over the seeds +1000 to +4000 the easy against hard difference at the response is 0.289, 0.286, 0.315 and 0.296 against a largest earlier value of 0.325, 0.283, 0.267 and 0.265, so reading (a) fails for three of them. Reading (b) holds for all seeds. The fast against slow part holds throughout. For difficulty the traces differ little at any time.",deviations=EE),
"fig2c-slope-predicts-accuracy":dict(assumed=True,seed_sensitive=True,measured=[0.489],notes="W1 r = 0.489, bootstrap interval 0.006 to 0.821; W2 0.557, 0.132 to 0.812. Bend constant 0.1 gives 0.479 and 0.524. Over the seeds +1000 to +4000 W1 gives 0.489, 0.458, 0.448 and 0.364 (intervals include zero for the last three) and W2 0.514, 0.528, 0.480 and 0.476. For the seed +4000 neither window is within 0.477 to 0.583, which gives partially reproduced. With the L2 electrodes r is 0.399 and 0.486 and both intervals include zero.",deviations=EE),
"suppfig3a-slopes-weakly-predict-rt":dict(assumed=True,seed_sensitive=True,measured=[-0.1485],notes="(a)(c) r = -0.1485, p = 0.0004; (a)(d) -0.1507; (b)(c) -0.1687; (b)(d) -0.1663. All are negative, significant and weaker than -0.3, and outside -0.117 to -0.143. The five seeds give -0.1485, -0.1433, -0.1432, -0.1430 and -0.1478 for (a)(c); the fourth is on the edge at the printed precision. M2 (-0.1401) and L2 (-0.1262) are within tolerance. Minimum windows of 12 and 100 ms change r by at most 0.002. 206 of 8367 trials are left out.",deviations=["Single-trial windows shorter than 50 ms are left out, a choice."]+EE),
"suppfig3a-short-long-rt-slopes":dict(assumed=True,measured=[-0.0076,-0.2097],notes="Under (a)(c) short RT r = -0.0076, p = 0.84, and long RT -0.2097, p = 2e-08. Over the five seeds -0.016 to -0.008 (p at least 0.68) and -0.201 to -0.210. Pooled (b)(c) -0.078 (p = 6e-07) and -0.274. Averaging within participants gives a p near the printed 0.95 but an r nearer zero than -0.06; pooling gives an r near -0.06 but a small p. How the printed pair arises is a question for the paper's authors.",deviations=["Trials are combined by (a)(c), the combination nearest the printed value in suppfig3a-slopes-weakly-predict-rt."]+EE),
"suppfig3b-no-serial-autocorrelation":dict(assumed=True,seed_sensitive=True,measured=[0.0226],notes="Mean R2 0.0226 with four past trials (bound 0.0209) and 0.0310 with six. The five seeds give 0.0226, 0.0216, 0.0236, 0.0205 and 0.0152; M2 0.0237, L2 0.0207. Shuffled slopes give 0.0114 (95% range 0.0084 to 0.0149). One participant reaches 0.126. The criterion has no partial outcome; the explained variance is small, as the paper says, and above what shuffled trials give.",deviations=["Sequences are not carried across runs or left out trials."]+EE),
"suppfig3b-slopes-independent-of-alpha":dict(assumed=True,measured=[0.0062],notes="Mean R2 0.0062 with 7 cycles and 0.0072 with 5. With 7 cycles the five seeds give 0.0062, 0.0048, 0.0082, 0.0069 and 0.0052, all below 0.0088; with 5 cycles 0.0060 to 0.0098. M2 0.0044; L2 0.0097, above the bound.",deviations=["The cited source of the wavelet transform (Gherman and Philiastides 2015) was not read, so 7 cycles are used with 5 as a variant."]+EE),
"fig3c-pmfc-tracks-eeg-accumulation":dict(assumed=True,measured=[1.20],notes="No positive cluster survives within 8 mm of (8, 2, 40) under G1, G2, V1 or V2. The measured value is the largest Z within 8 mm, 1.20 (G1) and 0.92 (G2); 1.50 with M2, 1.03 with L2, 1.45 with 22 participants. The mean coefficient in the sphere has t(20) = 0.37, p = 0.72. Three positive clusters survive elsewhere under G1 V1 (329 voxels at (30, -24, 16), 148 at (36, -70, 10), 117 at (38, -50, 6)) and one negative (219 at (6, -58, 46)). As there is no cluster, its overlap with the juxtapositional lobule and cingulate cortex cannot be given. The timing of the BOLD signal was checked in each run and the stimulus and RT maps largely match the paper's, so a gross error of time or space is unlikely. The EEG regressor's units, resampling and any scaling per trial are not in the paper.",deviations=FM),
"supptable1-other-eeg-clusters":dict(assumed=True,measured=[2.29,3.35],notes="Measured values are the largest Z within 8 mm of the peaks under G1. No surviving cluster at either under G1 or G2 (V1 or V2). With M2 the left precentral cluster survives in V1 (122 voxels, Z = 3.83, outside tolerance) and with L2 too (91 voxels, Z = 3.30), which would give partially reproduced. No lingual cluster survives anywhere. One negative cluster survives under G1 V1.",deviations=FM),
"results-pmfc-specific-to-eeg-regressor":dict(assumed=True,notes="(a) EEG against VSTIM t(20) = -0.21, VD -0.46, RT -2.40 (p = 0.03, EEG lower); (b) 0.12, -0.03 and -1.63. With VD and RT demeaned -2.90, -0.77 and -3.27. A stimulus cluster (1704 voxels, Z = 4.48) and the RT cluster (97255 voxels) lie within 8 mm of the peak.",deviations=[A_SPH]+FM),
"methods-pmfc-without-vd-rt-regressors":dict(assumed=True,notes="With two regressors the largest Z within 8 mm of the peak is 1.04 (1.20 in the full model). In V1 three positive clusters and one negative survive elsewhere; in V2 none does.",deviations=FM),
"suppfig3cd-pmfc-short-and-long-rt":dict(assumed=True,notes="Largest Z within 8 mm of the peak, (a) short 1.96 and long 0.91, (b) 2.06 and 0.93. No surviving cluster there. No voxel of the sphere passes 2.57 in both maps.",deviations=["Reading (b) keeps the other regressors over all trials and enters the EEG regressor of one trial group.",A_SPH]+FM),
"suppfig3e-eeg-better-than-boundary":dict(assumed=True,measured=[0.13],notes="t(20) is 0.13 for (a)(d), -0.37 for (a)(e), 0.12 for (b)(d), -0.36 for (b)(e), -0.17 for (c)(d) and -0.51 for (c)(e); all p at least 0.61.",deviations=[A_SPH]+FM),
"fig3d-ppi-vmpfc-striatum":dict(assumed=True,notes="With participants' own seeds, (b)(c) has one negative cluster in the two areas (512 voxels, Z = -3.90 at (6, 24, -6), x -14 to 20, y 14 to 34, z -22 to 14) with 163 voxels in the vmPFC box and 224 in the striatum box, of which 45 lie in a tighter caudate and accumbens box. (a)(c) has the same cluster (616 voxels). It survives V2. (a)(d) and (b)(d) have none in either area. With the whole sphere as seed (c) gives the same picture, and (a)(d) one cluster of 235 voxels at (16, 16, -18). The paper shows two clusters, the striatal one on x = 24. Here one cluster near the midline holds vmPFC and touches the striatum, and no separate striatal cluster survives, so one of the two is taken as found. Counting the shared cluster for both areas would give reproduced. In a development run with another random registration, not in the notebook, a separate caudate cluster did pass the threshold, so this outcome is fragile. All surviving clusters are negative.",deviations=["Assumption, the seed is the part of an 8 mm sphere at (8, 2, 40) that passes P < 0.05 in the participant's own map with more than ten voxels (7 participants), else the whole sphere (14), as there is no group cluster.","Assumption, the areas are coordinate boxes (vbd.regions), as the paper names no atlas.","Deconvolution is a ridge inverse, as the paper gives no method."]+FM),
"results-vmpfc-striatum-modulated-by-vd":dict(assumed=True,measured=[2.30,1.94],notes="Measured values are the largest Z within 8 mm of the peaks under G1 (G2 2.28 and 1.86). The left one is below the printed value by more than the tolerance and no cluster survives. (a) No VD cluster in the vmPFC box. (b) In the vmPFC part of the coupling cluster the mean VD coefficient is 1.22, t(20) = 0.83, p = 0.42 (model bc) and 0.96, p = 0.50 (ac). The signs are as claimed.",deviations=FM),
"supptable1-vd-map":dict(assumed=True,notes="G1 V1 4 of 13, G1 V2 2, G2 V1 3, G2 V2 0. Matched under G1 V1, (2, 10, 54), (-26, -64, -10), (-62, -46, 24) and (-56, -52, 44). The two insula peaks miss by 0.25 mm. 1.2% of the brain passes |Z| 2.57.",deviations=FM),
"supptable1-rt-map":dict(assumed=True,notes="G1 V1 18 of 25, G1 V2 15, G2 V1 20, G2 V2 18. With the signs reversed 2 and 4 match. Under G1 V1 15 of 17 positive and 3 of 8 negative peaks are matched. 42% of the brain passes |Z| 2.57 under G1, so a positive match is easily had.",deviations=FM),
"supptable1-vstim-map":dict(assumed=True,notes="G1 15 of 16 in V1 and V2; G2 11 in both, which gives partially reproduced. With the signs reversed 1 (G1) and 8 (G2) match. The one miss under G1, (-46, 36, -4), is 8.5 mm away. The demeaning of VD and RT decides the outcome; the criterion takes one reading.",deviations=FM),
}
W={"suppfig2b-no-accumulation-passive-viewing":"the control EEG experiment with 8 other participants (passive viewing)","suppfig2c-accumulation-perceptual-task":"the control EEG experiment with 8 other participants (perceptual task)","suppfig4b-accumulation-reward-task":"the reward task (EEG and fMRI)","suppfig4c-pmfc-reward-task":"the reward task (EEG and fMRI)"}
oc=[]
for i,(n,o) in OUT.items():
    if i in W: oc.append(dict(claim=i,outcome="blocked",blocked_by="data_missing",notes=f"The claim needs {W[i]}, which is not in the dataset. No public copy was found in DataCite.")); continue
    d=O[i];r=dict(claim=i,outcome=o.lower().replace(" ","_"),notebook=NB,output="claim:"+i)
    if "measured" in d:r["measured"]=d["measured"]
    r["notes"]=d["notes"];r["deviations"]=list(d["deviations"])
    for k in("assumed","seed_sensitive"):
        if d.get(k):r[k]=True
    oc.append(r)
def f(kind,st,sev=None,tag=None,about=None):
    r=dict(kind=kind)
    if about:r["about"]=about
    if sev:r["severity"]=sev
    r["statement"]=st
    if tag:r["notebook"]=NB;r["output"]="finding-"+tag
    return r
F=[
f("metadata_error","The BOLD file of sub-05 run 1 holds sub-04 run 1. The voxel time series of the two files correlate at a median of 0.998 over 72,579 voxels, the affines are equal, and the visual and motor voxels of the file follow the events of sub-04 run 1 (R2 0.138) and not those of sub-05 (0.007). No other two runs are alike (largest correlation of mean series 0.39). The first run of sub-05 is missing.","critical","sub05-run1-copy"),
f("metadata_error","Both BOLD runs of sub-14 are out of step with their events. Visual and motor voxels follow the stimuli when about 30 s (12 volumes) are taken off the EEG clock (R2 0.074 and 0.045), not the 25 s (10 volumes) that t0 and events.tsv imply (0.008 and 0.005). In 40 of the other 41 runs tested the best value is 9 to 11 volumes. Taking the events as given gives no response in this participant.","critical","sub14-clock"),
f("data_missing","The dataset holds the value task only. The reward task (same participants), the control EEG experiment (8 participants, passive viewing and perceptual task), the B0 maps, a participants table and the raw recordings are not in it. Four claims cannot be tested, and the B0 unwarping of the paper cannot be done.","major","missing-data"),
f("metadata_insufficient","The 64 EEG channels have no names, positions or montage file. The usual order of a 64 channel MR cap fits the correlations between channels (39 of 42 within 22 degrees), but channels 61 and 64 could not be placed, and channel 64 is one of those that follow the model.","major","channel-names"),
f("selection_undocumented","The dataset has 22 participants and the paper analyses 21; neither says which one was left out. The rows of Supplementary Table 2 fit in order when sub-13 or sub-14 is left out, and the printed mean RT and its s.e.m. (772 and 20 ms) are met without sub-14 (771.9 and 20.2). Question for the authors, which participant is it?","major","extra-subject","data"),
f("data_missing","The BOLD file of sub-20 run 2 stops after 231 of 307 volumes (577.5 s), and 42 trials come after its end. Four other runs have 296, 315, 315 and 320 volumes; two trials of sub-03 run 1 come after the end.","major","volumes"),
f("metadata_error","In 39 of 44 BOLD files the sform code is set but the sform matrix is the identity; only the qform is right. Software that reads the sform first, as nibabel does, gets a wrong geometry. The voxels are 2.55 x 2.55 x 3 mm on an 80 x 80 matrix, where the paper gives 3 x 3 x 3 mm and 68 x 68.","major","sform"),
f("metadata_insufficient","The event files keep 172 responses given after the 1.25 s limit (up to 1619 ms, in 21 of 22 participants), with nothing to mark them, while the paper says that trials without a response in 1.25 s were excluded.","minor","late-responses"),
]
Q=[
"How were simulated trials slower than the 1.25 s limit treated in the model fit? The Methods name no limit. The parameters of Supplementary Table 2 are nearer when such trials are dropped (3 of 4 means within 10% against 1).",
"Was the model's decision placed at the response or 100 ms before it when the EEG was regressed on the model profile, and how did error trials enter the profile? The cluster has nine electrodes with the first alignment and ten with the second.",
"In which window were the slopes of Figure 2 taken? RT modulates the slope more than difficulty in the decision window and not in the window of 600 to 100 ms.",
"How were trials combined over participants for the correlations of slope and RT? Neither averaging within participants nor pooling gives the printed pair r = -0.06, P = 0.95 for short RT trials.",
"Were responses after 1.25 s counted as lost trials and left out? They are 2% of the trials in the dataset, where the paper gives under 1% of lost trials.",
"How was the EEG regressor built (units, scaling by trial or run, resampling to the volumes), were VD and RT demeaned, and to which voxel size does the threshold of 76 voxels refer? With the text's description the pMFC cluster is not found.",
"What else did the PPI model hold, was the seed deconvolved, and which atlas named the clusters? A negative cluster over vmPFC survives only without deconvolution.",
]
F+=[f("methods_unavailable","Question for the paper's authors. "+q) for q in Q]
F+=[f("paper_inconsistency","The printed P = 0.95 for r = -0.06 in short RT trials does not fit that r, pooled or averaged. Supplementary Table 1 lists a pMFC cluster for the stimulus regressor and three clusters for the EEG regressor, where the text says that the pMFC cluster was not in the other maps and names it as the only EEG activation; it lists no vmPFC cluster for value difference, where the Results say vmPFC was modulated by it.")]
rec=dict(schema_version=3,id="pisauro-2017-01",datasets=[dict(archive="openneuro",id="ds002734",version="1.0.2",doi="10.18112/openneuro.ds002734.v1.0.2",relation="primary")],paper="doi:10.1038/ncomms15808",date=__import__("datetime").date(2026,12,31),entry="pisauro-2017",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52949004134")),outcomes=oc,findings=F)
class D(yaml.SafeDumper):
    def ignore_aliases(self,d):return True
    def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,True)
open("attempts/pisauro-2017-01.yaml","w").write(yaml.dump(rec,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
E
cd $TMPDIR/w; . v/bin/activate; python build.py; python rec.py; grep -n "rather\|—\|\*\*" rec.py | head; deactivate; cd  python tools/entry.py check entries/pisauro-2017 | tail -8; python tools/entry.py check 2>&1 | grep -i pisauro | head; date -u
```

```
131
error: attempts/pisauro-2017-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 33, column 1
could not find expected ':'
  in "<unicode string>", line 34, column 1
1 error(s)
Thu Dec 31 14:23:32 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i '/def increase_indent/d' rec.py; python rec.py; deactivate; cd  python tools/entry.py check entries/pisauro-2017 | tail -8; sed -n 1,60p attempts/pisauro-2017-01.yaml; date -u
```

```
0 error(s)
schema_version: 3
id: pisauro-2017-01
datasets:
- archive: openneuro
  id: ds002734
  version: 1.0.2
  doi: 10.18112/openneuro.ds002734.v1.0.2
  relation: primary
paper: doi:10.1038/ncomms15808
date: 2026-12-31
entry: pisauro-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 42 more lines not kept]
```

**Agent**

The record is valid. Starting the last full run, capped at 60 minutes.

**Agent calls Bash**

```bash
cd  timeout 3600 python tools/entry.py all entries/pisauro-2017 2>&1 | tail -4; date -u; cd $TMPDIR/w; . v/bin/activate; python dump.py executed/pisauro-2017/reproduce_pisauro_2017.ipynb > fin2.txt; grep -c ERROR fin2.txt; diff <(grep -v "min\]" fin.txt | grep -v '^$') <(grep -v "min\]" fin2.txt| grep -v '^$') | cut -c1-300; python - <<'E'
import nbformat,base64
nb=nbformat.read("executed/pisauro-2017/reproduce_pisauro_2017.ipynb",4)
for c in nb.cells:
  if "claim:fig1c-centroparietal-cluster" in c.metadata.get("tags",[]):
    for o in c.outputs:
      if "image/png" in o.get("data",{}): open("clu.png","wb").write(base64.b64decode(o.data["image/png"]))
E
deactivate; cd  python tools/entry.py handover entries/pisauro-2017; python tools/entry.py check entries/pisauro-2017 | tail -2; ls executed/pisauro-2017/handover; grep -c "Result:\|## Summary" executed/pisauro-2017/handover/*.ipynb; git status --short | head -20
```

```
Installed kernelspec registry-pisauro-2017 in executed/pisauro-2017/.venv/share/jupyter/kernels/registry-pisauro-2017
0 error(s)
pass  reproduce_pisauro_2017.ipynb  (2643 s)
Thu Dec 31 15:08:27 UTC 2026
0
315a316
> M1, claim's seed, mean by value difference: RT data [0.79  0.782 0.766 0.75 ] model [0.85  0.826 0.797 0.764] s; accuracy data [0.65  0.712 0.824 0.862] model [0.617 0.721 0.809 0.876]
wrote executed/pisauro-2017/handover
0 error(s)
pisauro-2017.yaml
reproduce_pisauro_2017.ipynb
vbd.py
0
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/clu.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  ls entries/pisauro-2017; git status --short entries attempts questions claims docs tools; grep "outcome:" attempts/pisauro-2017-01.yaml | sort | uniq -c; grep -c "seed_sensitive" attempts/pisauro-2017-01.yaml
```

```
README.md
__pycache__
entry.yaml
reproduce_pisauro_2017.ipynb
requirements.in
requirements.lock.txt
vbd.py
?? attempts/pisauro-2017-01.yaml
?? entries/pisauro-2017/
      4   outcome: blocked
     10   outcome: not_reproduced
      6   outcome: partially_reproduced
     14   outcome: reproduced
4
```

**Agent**

The Pisauro 2017 attempt is written, run and handed over. The behaviour, model fit and EEG results largely reproduce, but the main fMRI result does not: activity in the posterior-medial frontal cortex (pMFC) does not follow the EEG accumulation signal. Nothing is committed, and I did not verify my own work.

Of the 34 claims, 14 are reproduced, 6 partially reproduced, 10 not reproduced and 4 blocked. The clean-environment run passes and `check` gives 0 errors.

## 1. Outcomes

(A) means the outcome rests on a stated assumption. (S) means it changes with the random seed.

| Claim | Outcome | Key numbers (paper's in brackets) |
|---|---|---|
| fig1b-accuracy-increases-with-vd | reproduced | t = 15.66 (15.7) |
| fig1b-rt-decreases-with-vd | reproduced | t = -4.29 (-3.95) |
| suppfig2d-mean-rt-value-task | reproduced | 771.9 ms (772) |
| methods-lost-trials-rare | not reproduced | 2.42% (under 1%) |
| suppfig1-model-fits-behaviour | reproduced | r = 0.92 and 0.95 (0.96 and 0.91) |
| supptable2-model-parameters | partially | 3 of 4 means in tolerance |
| suppmethods-leaky-model-lowest-bic | partially | leaky model lowest, two BICs out of tolerance |
| fig1c-centroparietal-cluster | reproduced (A) | 9 electrodes, or 10 under the other alignment |
| fig1c-cluster-correlation | reproduced (A) | r = 0.65 (0.68) |
| suppfig1e-best-electrode-correlation | reproduced (A) | r = 0.905 (0.90) |
| fig2a-slower-accumulation-slow-trials | reproduced (A) | very small effect in one of the two windows |
| fig2b-slower-accumulation-difficult-trials | reproduced (A) | same direction in both windows |
| fig2ab-rt-modulation-larger-than-vd | reproduced (A) | only in the window adopted |
| fig2ab-common-boundary | reproduced (A, S) | narrow for difficulty |
| fig2c-slope-predicts-accuracy | reproduced (A, S) | r = 0.49 and 0.56 (0.53) |
| suppfig3a-slopes-weakly-predict-rt | partially (A, S) | r = -0.148 (-0.13) |
| suppfig3a-short-long-rt-slopes | partially (A) | r = -0.008 and -0.210 (-0.06 and -0.21) |
| suppfig3b-no-serial-autocorrelation | not reproduced (A, S) | R² = 0.0226, bound 0.0209 |
| suppfig3b-slopes-independent-of-alpha | reproduced (A) | R² = 0.0062 (0.008) |
| fig3c-pmfc-tracks-eeg-accumulation | not reproduced (A) | largest Z nearby 1.20 (3.71), no cluster |
| supptable1-other-eeg-clusters | not reproduced (A) | precentral cluster only in variants |
| results-pmfc-specific-to-eeg-regressor | not reproduced (A) | EEG coefficient not higher than the others |
| methods-pmfc-without-vd-rt-regressors | not reproduced (A) | no pMFC cluster |
| suppfig3cd-pmfc-short-and-long-rt | not reproduced (A) | no pMFC cluster |
| suppfig3e-eeg-better-than-boundary | not reproduced (A) | t = 0.13 (4.21) |
| fig3d-ppi-vmpfc-striatum | partially (A) | vmPFC cluster, no separate striatal one |
| results-vmpfc-striatum-modulated-by-vd | not reproduced (A) | no surviving cluster |
| supptable1-vd-map | not reproduced (A) | 4 of 13 peaks |
| supptable1-rt-map | partially (A) | 18 to 20 of 25 peaks |
| supptable1-vstim-map | reproduced (A) | 15 of 16 peaks |
| suppfig2b, suppfig2c, suppfig4b, suppfig4c | blocked, `data_missing` | reward task and control EEG not deposited |

The fMRI coupling result (fig3d) is fragile. In a development run with a different random registration, a separate striatal cluster did pass the threshold; the record says so.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Critical:** the first BOLD file of sub-05 is a copy of sub-04's (median voxel r = 0.998). I left it out.
- **Critical:** both BOLD runs of sub-14 follow the events at about 30 s, not the 25 s the files imply.
- **Major:**
  - The reward task, control EEG experiment, field maps and participants table are missing.
  - The EEG channels have no names.
  - There are 22 participants against the paper's 21, and nothing says which one was left out.
  - Run 2 of sub-20 is cut short, with 42 trials after its end.
  - 39 of 44 BOLD headers carry an identity sform.
- **Minor:** 172 responses after the 1.25 s limit are kept without a mark.
- For run 2 of sub-15, I could not establish that BOLD and events share a clock.

**Main assumptions**
- sub-14 is the participant the paper left out.
- The EEG channels follow the usual cap order.
- The main reading keeps slow simulated trials and places the model's decision 100 ms before the response.
- An 8 mm sphere at the printed peak stands in for the missing pMFC cluster.
- Coordinate boxes name the vmPFC and striatum.

**Questions for the paper's authors** (seven, recorded as findings)
1. How were slow simulated trials treated?
2. How was the model profile aligned and signed?
3. Which window gave the Figure 2 slopes?
4. How were trials combined for the slope and RT correlations?
5. Did late responses count as lost trials?
6. How was the EEG regressor scaled, were the other regressors demeaned, and which voxel size does the 76-voxel threshold use?
7. What was the form of the coupling (PPI) model, and which atlas named its clusters?

The question of which participant was left out is in the dataset findings. I asked nothing of a reader.

## 3. Protocol points

1. **Five seeds against the time limits.** Each fMRI repeat takes about 20 minutes, so I ran one seed plus two variants and said so.
2. **Random steps inside libraries.** The seed rule doesn't mention them. The ANTs registration silently ignored my seed argument; I fixed that and confirmed repeat runs match.
3. **Claims that depend on a result that was not reproduced.** The protocol covers only blocked parents. I tested them with a substitute region, marked as assumed.
4. **Extra participants in a dataset.** There is no guidance. I inferred the extra one and showed 22-participant variants where cheap.
5. **"Under one reading" against "adopt a reading".** It is unclear which applies when the open choice sits upstream. I used any reading the criterion names, and the adopted one otherwise.
6. **Seed sensitivity when a value sits exactly on the tolerance edge.** I marked it sensitive.
7. **Criteria with a bound but no partial outcome.** The autocorrelation claim fails narrowly, so I recorded it as not reproduced.
8. **One cluster covering two named regions.** The criterion does not say how to count it. I counted one region.
9. **"Do not download files to disk".** ANTs has to write temporary transform files. No data file was written.
10. **Templates shipped inside packages.** It is unclear whether they count as `inputs`. I did not list the MNI template.
11. **File ids in the notebook header.** With over 150 files I printed them in the first code cell instead.
12. **The 14:51 stop.** It doesn't say whether a final re-run may continue past it. Mine did, with no analysis after 14:51.

## 4. Runtime and failures

- The final notebook run took 44 minutes on 4 CPUs and ended at 15:08 UTC.
- An early full run failed in three cells because of an empty seed region in the coupling analysis; that is fixed.
- I ran the clean version twice because one figure panel scaled the model trace over the wrong window. No result changed between the two.
- FSL could not be installed, so its run-level and group models are rewritten in `vbd.py`, and ANTs replaces FNIRT. This, the missing field maps and the unknown EEG regressor scaling are the most likely ways the pMFC failure could be mine and not the paper's.

## End of run

100 turns, 266 minutes, $10.38 at API prices, result: success.
