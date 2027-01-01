# perronnet-2017 · author · run 52891095334

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60779846-d075-4cf2-8d97-a06aa2d65993/tool-results/bv3fgmg3c.txt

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

```
<persisted-output>
Output too large (89.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60779846-d075-4cf2-8d97-a06aa2d65993/tool-results/bk6z1wlzs.txt

Preview (first 2KB):
Thu Dec 31 03:28:27 UTC 2026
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
cat claims/perronnet-2017.yaml; ls -la paper; wc paper/*; ls -R entries/fouke-2025; cat attempts/fouke-2025-01.yaml claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 420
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
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 420,
 "limit": 420
}
```

```
420	  the notes. The outcome is the one under the claim's own seed: the criterion
421	  is applied as it is written. When the five do not all give that outcome,
422	  set `seed_sensitive: true` on the outcome (step 5).
423	- **Put loading and reusable measures in a helper module**, so later notebooks
424	  on the dataset can import it. Say in its docstring where a parameter comes
425	  from: the claim's criterion (which cites the paper or its code), the
426	  passage of the paper it was taken from (author, step 1.6), an assumption
427	  (say what and why), or a standard choice for a detail that cannot change a
428	  result (say so).
429	- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
430	  Aim for under ten minutes, and keep every notebook under sixty in your own
431	  run. The verifier's re-run and the pull request's checks allow eighty, as a
432	  download from the archive can be slower there; that margin is not for
433	  using. If the analysis
434	  runs many small model fits, limit linear-algebra threads to one.
435	- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
436	  with the agent itself. Read a large file as a stream (decompress and iterate
437	  over it, or read the slices needed), not whole into memory; hold one large
438	  file's contents at a time; and run in parallel only as many as fit. A run
439	  that exhausts the memory ends the whole job, with nothing saved: on
[... 381 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 840,
 "limit": 420
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "claims/perronnet-2017.yaml"
}
```

```
1	# Claims for Perronnet, Lecuyer, Mano, Bannier, Lotte, Clerc & Barillot (2017), "Unimodal Versus
2	# Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task", Frontiers in Human Neuroscience 11:193.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, from PubMed Central (PMC5397479), as the flattened
7	# text under paper/, in full. That text drops the four display equations of "Real-time data
8	# processing" and all figure content, so these were read from the publisher's own copies: the
9	# equations from the article's JATS XML at PubMed Central, and Figures 4 to 9 from the images on the
10	# journal's page. Figure 9 is a table of every t-test and is the only place some results are given.
11	# The eight p-values tools/claims_check.py does not find in the text (in the four claims whose ids start
12	# with "fig9") are printed
13	# there and were confirmed by reading it.
14	# The article's XML lists no supplementary material, and the paper links no code and no data
15	# deposit, so there was no code to read. The papers it cites for methods (Chiew et al. 2012, Neuper et al. 2006,
16	# Blankertz et al. 2008, Ramoser et al. 2000, Maumet 2013) were not read. The dataset's data and
17	# files were not looked at.
18	#
19	# Data the paper used. Ten right-handed healthy volunteers new to neurofeedback (NF), mean age 28 (SD
20	# 5.7), two female. One session each of simultaneous 64-channel EEG (5 kHz, reference FCz, ground
[... 971 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; cat docs/archives/openneuro.md; ls -R entries/fouke-2025; cat attempts/fouke-2025-01.yaml | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 25,200p docs/archives/openneuro.md; ls -R entries/fouke-2025; ls . papers papers/datasets questions 2>/dev/null | head -80; cat papers/datasets/perronnet-2017.yaml; cat papers/author-notes/perronnet* 2>/dev/null
```

````
Exit code 1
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
[... 127 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 1,110p paper/*.txt | cut -c1-6000
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 24000
```

Result: not kept, because it reads the paper's text.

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
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import requests,json
q='query{ snapshot(datasetId:"ds002336",tag:"2.0.2"){ files(recursive:true){filename size annexed id urls} } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=300).json()
f=r["data"]["snapshot"]["files"]
json.dump(f,open("files.json","w"))
print(len(f),sum(x["size"] for x in f)/1e9)
for x in sorted(f,key=lambda x:x["filename"]): print(x["filename"],x["size"])
print(f[0])
E
which python uv; python -V; (python ls.py || uv run --with requests python ls.py) > files.txt; wc files.txt; head -150 files.txt; nproc; free -g; date -u
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Python 3.13.18
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json
ModuleNotFoundError: No module named 'requests'
Installed 5 packages in 3ms
  668  1344 41574 files.txt
666 19.300632809
.bidsignore 16
.datalad/.gitattributes 132
.datalad/config 63
.gitattributes 284
CHANGES 337
README 10780
channels.json 302
dataset_description.json 1696
derivatives/sub-xp101/NF_bold/d_sub-xp101_task-eegNF_NFbold_scores.mat 66634
derivatives/sub-xp101/NF_bold/d_sub-xp101_task-eegfmriNF_NFbold_scores.mat 66641
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 110,210p paper/*.txt | cut -c1-7000 | grep -v '^$' | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v derivatives files.txt | grep -v 'sub-xp10[3-9]/'; echo; grep -c . files.txt; python - <<'E'
import json,collections
f=json.load(open("files.json"))
c=collections.defaultdict(set)
import re
for x in f:
    m=re.search(r'(sub-xp\d+)',x['filename'])
    if m: c[re.sub(r'sub-xp\d+','S',x['filename'])].add(m.group(1)[-3:])
for k in sorted(c):
    if len(c[k])<10: print(k,sorted(c[k]))
    else: print(k,'ALL')
E
```

```
666 19.300632809
.bidsignore 16
.datalad/.gitattributes 132
.datalad/config 63
.gitattributes 284
CHANGES 337
README 10780
channels.json 302
dataset_description.json 1696
participants.json 345
participants.tsv 173
stimuli/Rest_Xp1.png 13760
stimuli/Task-ME_Xp1.png 13462
stimuli/Task-MI_Xp1.png 17954
stimuli/Task-NF_Xp1.png 55025
sub-xp101/anat/sub-xp101_T1w.json 2143
sub-xp101/anat/sub-xp101_T1w.nii.gz 38685318
sub-xp101/eeg/sub-xp101_task-eegNF_eeg.eeg 336230400
sub-xp101/eeg/sub-xp101_task-eegNF_eeg.vhdr 11673
sub-xp101/eeg/sub-xp101_task-eegNF_eeg.vmrk 7724
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > small.py <<'E'
import json,urllib.request as u
f={x["filename"]:x for x in json.load(open("files.json"))}
for n in ["README","CHANGES","dataset_description.json","channels.json",".bidsignore","participants.tsv","participants.json"]+[k for k in f if "/" not in k and k.endswith((".json",".tsv"))]:
    if n in f:
        print("=====",n); print(u.urlopen(f[n]["urls"][0]).read().decode())
for n in f:
    if "sub-xp102/" in n and "derivatives" not in n and n.endswith((".json",".tsv",".vhdr")):
        print("=====",n,f[n]["urls"][0]); print(u.urlopen(f[n]["urls"][0]).read().decode()[:1500])
E
python small.py
```

```
<persisted-output>
Output too large (55.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60779846-d075-4cf2-8d97-a06aa2d65993/tool-results/bp5cfze9a.txt

Preview (first 2KB):
===== README
————————————————————————————————
ORIGINAL PAPERS
————————————————————————————————

Lioi, G., Cury, C., Perronnet, L., Mano, M., Bannier, E., Lécuyer, A., & Barillot, C. (2019). Simultaneous MRI-EEG during a motor imagery neurofeedback task: an open access brain imaging dataset for multi-modal data integration Authors. BioRxiv. https://doi.org/https://doi.org/10.1101/862375

Mano, Marsel, Anatole Lécuyer, Elise Bannier, Lorraine Perronnet, Saman Noorzadeh, and Christian Barillot. 2017. “How to Build a Hybrid Neurofeedback Platform Combining EEG and FMRI.” Frontiers in Neuroscience 11 (140). https://doi.org/10.3389/fnins.2017.00140
Perronnet, Lorraine, L Anatole, Marsel Mano, Elise Bannier, Maureen Clerc, Christian Barillot, Lorraine Perronnet, et al. 2017. “Unimodal Versus Bimodal EEG-FMRI Neurofeedback of a Motor Imagery Task.” Frontiers in Human Neuroscience 11 (193). https://doi.org/10.3389/fnhum.2017.00193.

This dataset named XP1 can be pull together with the dataset XP2, available here : https://openneuro.org/datasets/ds002338.
Data acquisition methods have been described in Perronnet et al. (2017, Frontiers in Human Neuroscience).
Simultaneous 64 channels EEG and fMRI during right-hand motor imagery and neurofeedback (NF) were acquired in this study (as well as in XP2). For this study, 10 subjects performed three types of NF runs (bimodal EEG-fMRI NF, unimodal EEG-NF and fMRI-NF). 

————————————————————————————————
EXPERIMENTAL PARADIGM
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 110,210p paper/*.txt | grep -v '^$' | awk '!s[$0]++' | sed -n '6,40p' | head -c 27000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python small.py > small.txt; sed -n 25,400p small.txt | head -c 29000
```

```
————————————————————————————————
EEG DATA
————————————————————————————————
EEG data was recorded using a 64-channel MR compatible solution from Brain Products (Brain Products GmbH, Gilching, Germany).

RAW EEG DATA

EEG was sampled at 5kHz with FCz as the reference electrode and AFz as the ground electrode, and a resolution of 0.5 microV. Following the BIDs arborescence, raw eeg data for each task can be found for each subject in

XP1/sub-xp1*/eeg

in Brain Vision Recorder format (File Version 1.0). Each raw EEG recording includes three files: the data file (*.eeg), the header file (*.vhdr) and the marker file (*.vmrk). 
The header file contains information about acquisition parameters and amplifier setup. For each electrode, the impedance at the beginning of the recording  is also specified. For all subjects, channel 32 is the ECG channel. The 63 other channels are EEG channels.

The marker file contains the list of markers assigned to the EEG recordings and their properties (marker type, marker ID and position in data points). Three type of markers are relevant for the EEG processing:
R128 (Response): is the fMRI volume marker to correct for the gradient artifact
S 99 (Stimulus): is the protocol marker indicating the start of the Rest block
S  2 (Stimulus): is the protocol marker indicating the start of the Task (Motor Execution Motor Imagery or Neurofeedback)  
Warning : in few EEG data, the first S99 marker might be missing, but can be easily “added” 20 s before the first S 2.  

[... 357 more lines not kept]
```

**Agent**

The dataset has cleaned EEG, stored scores and ROI masks, but sub-xp102 has no EEG-NF BOLD. Next I'm checking run order, the masks and earlier snapshots.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a.py <<'E'
import json,urllib.request as u,io,re,scipy.io as sio,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
f={x["filename"]:x for x in json.load(open("files.json"))}
g=lambda n:u.urlopen(f[n]["urls"][0],timeout=100).read()
import requests
q='query{dataset(id:"ds002336"){snapshots{tag created}}}'
s=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json(); print(s)
for t in s["data"]["dataset"]["snapshots"]:
    r=requests.post("https://openneuro.org/crn/graphql",json={"query":'query{snapshot(datasetId:"ds002336",tag:"%s"){files(recursive:true){filename size id}}}'%t["tag"]}).json()
    try:
        F=r["data"]["snapshot"]["files"]; print(t["tag"],len(F),[ (x["filename"],x["size"]) for x in F if "xp102_task-eegNF_bold" in x["filename"]], len([x for x in F if x["filename"].endswith("bold.nii.gz")]), len([x for x in F if x["filename"].endswith("_eeg.eeg")]))
    except Exception as e: print(t["tag"],str(r)[:300])
print(g("sub-xp103/func/sub-xp103_task-eegNF_bold.json").decode())
js=[n for n in f if n.endswith("_bold.json") and n.startswith("sub")]
vm=[n for n in f if n.endswith("_eeg.vmrk")]
with T(12) as ex: J=dict(zip(js,ex.map(g,js))); V=dict(zip(vm,ex.map(g,vm)))
for n in sorted(js):
    d=json.loads(J[n]); print(n.split("/")[-1],d.get("AcquisitionTime"),d.get("SeriesNumber"),d.get("SeriesDescription"),d.get("ProtocolName"),d.get("RepetitionTime"))
for n in sorted(vm):
    t=V[n].decode("latin1"); m=re.search(r"New Segment.*",t); 
    print(n.split("/")[-1],m and m.group(0).strip(), "S99",len(re.findall("S 99",t)),"S2",len(re.findall(r"S  2",t)),"R128",len(re.findall("R128",t)))
for t in ["motorloc","MIpre","eegNF"]: print(g(f"task-{t}_events.tsv").decode())
E
uv run --with requests --with scipy --with numpy python a.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
import json,urllib.request as u,io,scipy.io as sio,numpy as np
f={x["filename"]:x for x in json.load(open("files.json"))}
g=lambda n:u.urlopen(f[n]["urls"][0],timeout=100).read()
def show(o,p=""):
    if hasattr(o,"_fieldnames"):
        for k in o._fieldnames: show(getattr(o,k),p+"."+k)
    else:
        a=np.asarray(o); print(p,a.dtype,a.shape, a.ravel()[:6] if a.size else "")
for n in ["derivatives/sub-xp102/NF_bold/d_sub-xp102_task-eegNF_NFbold_scores.mat","derivatives/sub-xp102/NF_eeg/d_sub-xp102_task-eegNF_NFeeg_scores.mat","derivatives/sub-xp102/head_motion/d_sub-xp102_task-eegNF_FD.mat"]:
    print("##",n); m=sio.loadmat(io.BytesIO(g(n)),squeeze_me=True,struct_as_record=False)
    for k,v in m.items():
        if k[0]!="_": show(v,k)
print(g("derivatives/sub-xp102/head_motion/d_sub-xp102_task-eegNF_headmotion.tsv").decode()[:600])
print(g("derivatives/sub-xp102/eeg_pp/sub-xp102_task-eegNF_eeg_pp.vhdr").decode("latin1"))
print(g("derivatives/sub-xp102/eeg_pp/sub-xp102_task-eegNF_eeg_pp.vmrk").decode("latin1")[:2500])
E
uv run --with scipy --with numpy python b.py
```

```
Downloading numpy (15.6MiB)
Downloading scipy (33.7MiB)
 Downloaded numpy
 Downloaded scipy
Installed 7 packages in 30ms
{'data': {'dataset': {'snapshots': [{'tag': '1.0.0', 'created': '2019-12-03T09:46:58.000Z'}, {'tag': '1.0.1', 'created': '2019-12-04T14:46:22.000Z'}, {'tag': '1.0.2', 'created': '2019-12-12T09:41:19.000Z'}, {'tag': '2.0.0', 'created': '2020-04-26T08:55:33.000Z'}, {'tag': '2.0.1', 'created': '2020-09-24T23:27:16.000Z'}, {'tag': '2.0.2', 'created': '2021-06-07T17:46:33.000Z'}]}}, 'extensions': {'openneuro': {'version': '5.14.0'}}}
1.0.0 546 [] 55 54
1.0.1 549 [] 55 54
1.0.2 549 [] 55 54
2.0.0 666 [] 55 54
2.0.1 666 [] 55 54
2.0.2 666 [] 55 54
{
    "Modality": "MR", 
    "MagneticFieldStrength": 3, 
    "ImagingFrequency": 123.197, 
    "Manufacturer": "Siemens", 
    "ManufacturersModelName": "Verio", 
    "InstitutionName": "CHU_PONTCHAILLOU", 
    "InstitutionalDepartmentName": "Department", 
[... 270 more lines not kept]
```

```
Exit code 1
Installed 2 packages in 30ms
## derivatives/sub-xp102/NF_bold/d_sub-xp102_task-eegNF_NFbold_scores.mat
Traceback (most recent call last):
  File "/tmp/claude-1001/w/b.py", line 10, in <module>
    print("##",n); m=sio.loadmat(io.BytesIO(g(n)),squeeze_me=True,struct_as_record=False)
                     ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.cache/uv/archive-v0/zhPLOhsfRhbzswWF/lib/python3.13/site-packages/scipy/io/matlab/_mio.py", line 241, in loadmat
    MR, _ = mat_reader_factory(f, **kwargs)
            ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/home/runner/.cache/uv/archive-v0/zhPLOhsfRhbzswWF/lib/python3.13/site-packages/scipy/io/matlab/_mio.py", line 76, in mat_reader_factory
    raise NotImplementedError('Please use HDF reader for matlab v7.3 '
                              'files, e.g. h5py')
NotImplementedError: Please use HDF reader for matlab v7.3 files, e.g. h5py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
import json,urllib.request as u,io,h5py,numpy as np
f={x["filename"]:x for x in json.load(open("files.json"))}
g=lambda n:u.urlopen(f[n]["urls"][0],timeout=100).read()
def show(o,p=""):
    if isinstance(o,h5py.Group):
        for k in o: show(o[k],p+"/"+k)
    else:
        a=o[()]
        if a.dtype==np.uint16: print(p,"STR","".join(map(chr,a.ravel()[:300])))
        elif a.dtype==object: print(p,"ref",a.shape)
        else: print(p,a.dtype,a.shape,a.ravel()[:5],np.nanmin(a),np.nanmax(a))
for n in ["derivatives/sub-xp102/NF_bold/d_sub-xp102_task-eegNF_NFbold_scores.mat","derivatives/sub-xp102/NF_eeg/d_sub-xp102_task-eegNF_NFeeg_scores.mat","derivatives/sub-xp102/head_motion/d_sub-xp102_task-eegNF_FD.mat"]:
    print("##",n)
    b=g(n)
    try: show({}.get(0) or h5py.File(io.BytesIO(b)))
    except Exception as e:
        print(e); import scipy.io as sio; m=sio.loadmat(io.BytesIO(b)); print({k:(v.shape if hasattr(v,'shape') else v) for k,v in m.items()})
# duplicates
R={}
for s in range(101,111):
    for t in ["eegNF","fmriNF","eegfmriNF"]:
        h=h5py.File(io.BytesIO(g(f"derivatives/sub-xp{s}/NF_bold/d_sub-xp{s}_task-{t}_NFbold_scores.mat")))
        h=h[list(k for k in h if k[0]!="#")[0]]
        R[s,t]=h["roimean_left"][()].ravel(); r=h["roimean_right"][()].ravel()
        L=h["method/roimask_left"][()]; Q=h["method/roimask_right"][()]
        c=lambda m:[ (int(a.min()),int(a.max())) for a in np.nonzero(m)]
        print(s,t,R[s,t].shape,R[s,t][:3].round(1),r[:3].round(1),L.shape,int(L.sum()),c(L),int(Q.sum()),c(Q),"lat",np.nanmean(h["nf_laterality"][()]))
ks=list(R)
for i,a in enumerate(ks):
    for b in ks[i+1:]:
        if len(R[a])==len(R[b]):
            c=np.corrcoef(R[a],R[b])[0,1]
            if c>.95: print("DUP?",a,b,c)
for n in ["derivatives/sub-xp102/head_motion/d_sub-xp102_task-eegNF_headmotion.tsv"]: print(g(n).decode()[:500], len(g(n).decode().splitlines()))
print(g("derivatives/sub-xp102/eeg_pp/sub-xp102_task-eegNF_eeg_pp.vhdr").decode("latin1"))
print(g("derivatives/sub-xp102/eeg_pp/sub-xp102_task-eegNF_eeg_pp.vmrk").decode("latin1")[:2000])
E
uv run --with h5py --with scipy --with numpy python b.py
```

```
Downloading h5py (5.2MiB)
 Downloaded h5py
Installed 3 packages in 29ms
## derivatives/sub-xp102/NF_bold/d_sub-xp102_task-eegNF_NFbold_scores.mat
/#refs#/a uint64 (2,) [0 0] 0 0
/NF_bold/bgmean float64 (200, 1) [100.37445824 100.19816315 100.24530229 100.24207141 100.32493566] 99.39078245571629 100.66582050143467
/NF_bold/method/bgmask float64 (34, 95, 79) [0. 0. 0. 0. 0.] 0.0 1.0
/NF_bold/method/roimask_left float64 (34, 95, 79) [0. 0. 0. 0. 0.] 0.0 1.0
/NF_bold/method/roimask_right float64 (34, 95, 79) [0. 0. 0. 0. 0.] 0.0 1.0
/NF_bold/method/roisize float64 (3, 1) [9. 9. 3.] 3.0 9.0
/NF_bold/nf float64 (200, 1) [-0.48312588  0.00983643  0.64233686  0.50217126  0.57764062] -0.9893987365545485 1.6075642460193365
/NF_bold/nf_laterality float64 (200, 1) [-0.13871221  0.24325943  0.59773741  0.29244039  0.79815724] -0.9406918544504208 1.0545988862336344
/NF_bold/normnf_laterality float64 (200, 1) [0.         0.24325943 0.23409488 0.37781241 0.56277835] 0.0 0.8806732448425691
/NF_bold/roimean_left float64 (200, 1) [ 99.89133235 100.20799958 100.88763915 100.74424267 100.90257628] 98.93545280263751 102.09157209594122
/NF_bold/roimean_right float64 (200, 1) [100.03004457  99.96474015 100.28990174 100.45180228 100.10441905] 99.37285166212051 101.42953748407693
/NF_bold/smoothnf_laterality float64 (200, 1) [-0.13871221  0.24325943  0.23409488  0.37781241  0.56277835] -0.8476790712831862 0.8806732448425691
## derivatives/sub-xp102/NF_eeg/d_sub-xp102_task-eegNF_NFeeg_scores.mat
/#refs#/a uint64 (2,) [0 0] 0 0
/NF_eeg/eegdata float32 (400, 200, 64) [ 1.6        1.8000001  1.8000001 -0.6        1.9      ] -387.30002 636.3
/NF_eeg/filtpower_left float64 (1600, 1) [0. 0. 0. 0. 0.] 0.0 17.44410118537519
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c.py <<'E'
import json,urllib.request as u,io,re,gzip,time,zlib,numpy as np,nibabel as nib
from concurrent.futures import ThreadPoolExecutor as T
f={x["filename"]:x for x in json.load(open("files.json"))}
g=lambda n:u.urlopen(f[n]["urls"][0],timeout=300).read()
def hdr(n):
    r=u.Request(f[n]["urls"][0],headers={"Range":"bytes=0-20000"}); b=u.urlopen(r).read()
    d=zlib.decompressobj(31).decompress(b,352); h=nib.Nifti1Header.from_fileobj(io.BytesIO(d)); return h
ns=sorted(n for n in f if n.startswith("sub") and n.endswith("nii.gz"))
with T(12) as ex:
    for n,h in zip(ns,ex.map(hdr,ns)): print(n.split("/")[-1],h.get_data_shape(),h.get_zooms(),h.get_data_dtype(),h["sform_code"],h["qform_code"],h["scl_slope"],h.get_best_affine()[:3,3].round(1), )
t=time.time(); b=g("sub-xp103/func/sub-xp103_task-eegNF_bold.nii.gz"); print("dl",time.time()-t); t=time.time(); im=nib.Nifti1Image.from_bytes(gzip.decompress(b)); d=np.asarray(im.dataobj); print("gunzip",time.time()-t,d.shape,d.dtype,im.affine)
print(d.mean((0,1,2))[:8])
vm=sorted(n for n in f if n.endswith("_eeg.vmrk"))
with T(12) as ex: V=list(ex.map(g,vm))
for n,v in zip(vm,V):
    v=v.decode("latin1"); L=re.findall(r"Mk\d+=\w+,(.*?),(\d+),",v); r=np.array([int(p) for d,p in L if "128" in d]); s=np.array([int(p) for d,p in L if "99" in d]); q=np.array([int(p) for d,p in L if re.search(r"S +2$",d)])
    print(n.split("/")[-1],"first R",r[0],"nR before first S99",(r<s[0]).sum(),"S99 after 1st R s",(s[0]-r[0])/5000,"S2 -",[(x-r[0])/5000 for x in q[:2]],"dR med",np.median(np.diff(r))/5000,np.diff(r).max()/5000, set(d for d,p in L)-{"R128"})
hm=sorted(n for n in f if n.endswith("headmotion.tsv"))
import pandas as pd
with T(12) as ex: H=list(ex.map(g,hm))
for n,v in zip(hm,H):
    a=np.array([[float(x) for x in l.split()] for l in v.decode().splitlines()[1:] if l.strip()])
    dd=np.abs(np.diff(a,axis=0)); fd=dd[:,:3].sum(1)+50*dd[:,3:].sum(1)
    print(n.split("/")[-1],a.shape,"maxabs trans",np.abs(a[:,:3]).max().round(2),"rot",np.degrees(np.abs(a[:,3:]).max()).round(2),"FD mean",fd.mean().round(3),"max",fd.max().round(2))
E
uv run --with nibabel --with numpy --with pandas python c.py; date -u
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v && cd $TMPDIR/v && uv venv -q -p 3.12 e && cat entries/fouke-2025/{entry.yaml,requirements.in} && VIRTUAL_ENV=$PWD/e uv pip install -q numpy scipy pandas nibabel nilearn h5py matplotlib antspyx atlasreader statsmodels mne ipykernel nbclient jupytext 2>&1 | tail -5; ls e/lib/python3.12/site-packages/atlasreader/data/atlases; VIRTUAL_ENV=$PWD/e uv pip list 2>/dev/null | grep -iE "ants|atlasr|nilearn|numpy|scipy|scikit"; for a in harvard_oxford juelich aal talairach_ba neuromorphometrics; do echo; echo "== $a"; cat e/lib/python3.12/site-packages/atlasreader/data/atlases/labels_$a.csv | tr '\n' ';' | head -c 5000; done
```

**Agent calls Bash**

```bash
sed -n 1,200p tools/entry.py; cat entries/fouke-2025/README.md; ls schemas; python - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb")); print(n["metadata"],n["nbformat"],n["nbformat_minor"])
for c in n["cells"][:9]+n["cells"][-3:]: print("----",c["cell_type"],c["metadata"],"".join(c["source"])[:1800])
E
```

```
Downloading pandas (11.4MiB)
Downloading nibabel (3.2MiB)
 Downloaded nibabel
 Downloaded pandas
Installed 6 packages in 36ms
sub-xp101_T1w.nii.gz (176, 512, 512) (np.float32(1.0), np.float32(0.5), np.float32(0.5)) int16 1 1 0.034225985 [ -85.8 -128.  -150.1]
sub-xp101_task-eegNF_bold.nii.gz (106, 106, 32, 205) (np.float32(1.981132), np.float32(1.981132), np.float32(4.0), np.float32(2.0)) int16 1 1 1.0 [ 108.5 -106.2  -74.4]
sub-xp101_task-eegfmriNF_bold.nii.gz (106, 106, 32, 210) (np.float32(1.981132), np.float32(1.981132), np.float32(4.0), np.float32(2.0)) int16 1 1 1.0 [ 108.5 -106.2  -74.4]
sub-xp101_task-fmriNF_bold.nii.gz (106, 106, 32, 210) (np.float32(1.981132), np.float32(1.981132), np.float32(4.0), np.float32(2.0)) int16 1 1 1.0 [ 108.5 -106.2  -74.4]
sub-xp101_task-motorloc_bold.nii.gz (106, 106, 32, 163) (np.float32(1.981132), np.float32(1.981132), np.float32(4.0), np.float32(2.0)) int16 1 1 1.0 [ 108.5 -106.2  -74.4]
sub-xp102_T1w.nii.gz (176, 512, 512) (np.float32(1.0), np.float32(0.5), np.float32(0.5)) int16 1 1 0.020202946 [ -91.  -136.3 -133.2]
sub-xp102_task-MIpost_bold.nii.gz (106, 106, 32, 106) (np.float32(1.981132), np.float32(1.981132), np.float32(4.0), np.float32(2.0)) int16 1 1 1.0 [ 102.4 -105.1  -60. ]
sub-xp102_task-MIpre_bold.nii.gz (106, 106, 32, 108) (np.float32(1.981132), np.float32(1.981132), np.float32(4.0), np.float32(2.0)) int16 1 1 1.0 [ 102.4 -105.1  -60. ]
sub-xp102_task-eegfmriNF_bold.nii.gz (106, 106, 32, 210) (np.float32(1.981132), np.float32(1.981132), np.float32(4.0), np.float32(2.0)) int16 1 1 1.0 [ 102.4 -105.1  -60. ]
sub-xp102_task-fmriNF_bold.nii.gz (106, 106, 32, 210) (np.float32(1.981132), np.float32(1.981132), np.float32(4.0), np.float32(2.0)) int16 1 1 1.0 [ 102.4 -105.1  -60. ]
sub-xp102_task-motorloc_bold.nii.gz (106, 106, 32, 166) (np.float32(1.981132), np.float32(1.981132), np.float32(4.0), np.float32(2.0)) int16 1 1 1.0 [ 102.4 -105.1  -60. ]
sub-xp103_T1w.nii.gz (176, 512, 512) (np.float32(1.0), np.float32(0.
[... 173 more lines not kept]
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
[... 48 more lines not kept]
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
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/perronnet-2017; cat > entries/perronnet-2017/xp1.py <<'E'
"""Loading and measures for OPENNEURO:ds002336 (dataset XP1), snapshot 2.0.2, as used by
Perronnet et al. (2017), doi:10.3389/fnhum.2017.00193.

Everything is streamed from the snapshot's version-pinned addresses into memory.

Where each parameter comes from is written next to it, as one of
  [paper]       the claim's criterion, which cites the Methods, or a Methods passage quoted here
  [dataset]     read from the dataset's files
  [assumption]  the paper leaves it open and it could matter; the notebook shows the other readings
  [standard]    a standard choice for a detail the paper does not give (mostly SPM8's default)

The paper's fMRI pipeline is AutoMRI, a proprietary wrapper of SPM8, which cannot be run here. The
same steps are written in Python: Fourier slice-time correction, rigid least-squares realignment,
rigid coregistration to the T1 and nonlinear normalization to MNI with ANTs, Gaussian smoothing, a
GLM with the canonical HRF and its two derivatives, and random field theory (RFT) thresholds.
"""
import gzip
import io
import json
import os
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import linalg, ndimage, optimize, signal, stats
from scipy.special import gamma, gammaln

DATASET, TAG = "ds002336", "2.0.2"          # openneuro:ds002336/2.0.2
SUBJECTS = [f"xp{i}" for i in range(101, 111)]
COND = {"A": "eegNF", "B": "fmriNF", "C": "eegfmriNF"}      # [paper] Methods, Protocol
TR = 2.0                                                    # [paper] and [dataset]
NBLOCK = {"motorloc": 8, "MIpre": 5, "MIpost": 5, "eegNF": 10, "fmriNF": 10, "eegfmriNF": 10}


# --- files --------------------------------------------------------------------------------------

def _get(url, data=None, tries=5):
    for k in range(tries):
        try:
            head = {"Content-Type": "application/json"} if data else {}
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=head), timeout=300) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def list_files(tag=TAG):
    """{path: {size, id, urls}} of a snapshot."""
    q = f'{{snapshot(datasetId:"{DATASET}",tag:"{tag}"){{files(recursive:true){{filename size annexed id urls}}}}}}'
    out = json.loads(_get("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode()))
    return {f["filename"]: f for f in out["data"]["snapshot"]["files"]}


def read(files, path):
    return _get(files[path]["urls"][0])


def read_many(files, paths, n=12):
    with ThreadPoolExecutor(n) as ex:
        return dict(zip(paths, ex.map(lambda p: read(files, p), paths)))


def bold_path(s, task):
    return f"sub-{s}/func/sub-{s}_task-{task}_bold.nii.gz"


def markers(vmrk):
    """BrainVision marker file as [(type, description, 0-based sample)]."""
    rows = re.findall(r"Mk\d+=([^,]*),([^,]*),(\d+),", vmrk.decode("latin1"))
    return [(t, d.strip(), int(p) - 1) for t, d, p in rows]


def task_onsets(vmrk, fs=5000):
    """Task block onsets in s after the first scanner trigger, from a raw recording's markers."""
    m = markers(vmrk)
    r = [p for t, d, p in m if d == "R128"]
    task = np.array([p for t, d, p in m if re.fullmatch(r"S +[12]", d)])
    rest = np.array([p for t, d, p in m if d == "S 99"])
    return {"task": (task - r[0]) / fs, "rest": (rest - r[0]) / fs, "triggers": len(r)}


# --- fMRI preprocessing -------------------------------------------------------------------------

def slice_time_correct(d, slice_times, ref=1.0):
    """Shift every slice's series to the time `ref` (s, the middle of the TR) by a Fourier phase shift."""
    n = d.shape[3]
    nfft = 2 ** int(np.ceil(np.log2(n + 32)))
    f = np.fft.rfftfreq(nfft, TR)
    ramp = np.linspace(0, 1, nfft - n, dtype=np.float32)
    for z in range(d.shape[2]):
        x = d[:, :, z]
        pad = x[..., -1:] * (1 - ramp) + x[..., :1] * ramp            # joins the end to the start
        X = np.fft.rfft(np.concatenate([x, pad], -1), axis=-1)
        X *= np.exp(2j * np.pi * f * (ref - slice_times[z]))
        d[:, :, z] = np.fft.irfft(X, nfft, axis=-1)[..., :n]
    return d


def _expm(p):
    """Rigid 4x4 from (tx, ty, tz, rx, ry, rz), mm and radians."""
    m = np.zeros((4, 4))
    m[:3, 3] = p[:3]
    m[0, 1], m[0, 2], m[1, 2] = -p[5], p[4], -p[3]
    m[1, 0], m[2, 0], m[2, 1] = p[5], -p[4], p[3]
    return linalg.expm(m)


class Realigner:
    """Least-squares rigid registration to one reference volume, on 5 mm smoothed images sampled about
    every 4 mm, as spm_realign does [standard]."""

    def __init__(self, ref, affine, fwhm=5.0):
        self.A = affine
        self.vox = np.sqrt((affine[:3, :3] ** 2).sum(0))
        self.sig = fwhm / 2.3548 / self.vox
        r = ndimage.gaussian_filter(ref.astype(np.float32), self.sig)
        mask = np.zeros(r.shape, bool)
        mask[3:-3:2, 3:-3:2, 2:-2] = True
        mask &= r > 0.3 * np.percentile(r, 98)
        ijk = np.array(np.nonzero(mask))
        g = np.array([np.gradient(r, axis=a)[mask] for a in range(3)])
        gw = np.linalg.inv(affine[:3, :3]).T @ g                          # gradient in world mm
        w = affine[:3, :3] @ ijk + affine[:3, 3:4]
        self.c = w.mean(1)
        x = w - self.c[:, None]
        J = np.vstack([gw, gw[2] * x[1] - gw[1] * x[2], gw[0] * x[2] - gw[2] * x[0],
                       gw[1] * x[0] - gw[0] * x[1]])
        self.X = np.vstack([J, -r[mask]]).T
        self.P = np.linalg.pinv(self.X)
        self.xh = np.vstack([x, np.ones(x.shape[1])])

    def fit(self, vol, affine, T=None, iters=20):
        """World-space rigid matrix (about the reference's centre) taking reference points to `vol`."""
        T = np.eye(4) if T is None else T
        v = ndimage.gaussian_filter(vol, self.sig)
        iA = np.linalg.inv(affine)
        for _ in range(iters):
            w = (T @ self.xh)[:3] + self.c[:, None]
            m = ndimage.map_coordinates(v, iA[:3, :3] @ w + iA[:3, 3:4], order=1, mode="nearest")
            b = self.P @ m                                              # last entry is minus the gain
            d = -b[:6] / max(-b[6], 0.2)
            T = T @ _expm(d)
            if np.abs(d[:3]).max() < 0.005 and np.abs(d[3:]).max() < 1e-4:
                break
        return T

    def voxmap(self, T, affine):
        C = np.eye(4)
        C[:3, 3] = self.c
        return np.linalg.inv(affine) @ C @ T @ np.linalg.inv(C) @ self.A


def realign_run(d, affine, ra, mask):
    """Realign a 4D run to the reference and return the series of the mask's voxels (T x V, float32),
    the same after 8 mm smoothing [paper], the mean image, and the motion in mm and radians."""
    n = d.shape[3]
    out = np.empty((n, mask.sum()), np.float32)
    smo = np.empty_like(out)
    sig8 = 8.0 / 2.3548 / ra.vox
    T, mean, par = None, 0, []
    for v in range(n):
        vol = d[..., v].astype(np.float32)
        T = ra.fit(vol, affine, T, iters=60 if v == 0 else 12)
        M = ra.voxmap(T, affine)
        r = ndimage.affine_transform(vol, M[:3, :3], M[:3, 3], order=3, mode="nearest", output=np.float32)
        out[v] = r[mask]
        smo[v] = ndimage.gaussian_filter(r, sig8)[mask]
        mean = mean + r / n
        par.append(np.r_[T[:3, 3], (T[2, 1] - T[1, 2]) / 2, (T[0, 2] - T[2, 0]) / 2, (T[1, 0] - T[0, 1]) / 2])
    return out, smo, mean, np.array(par)


def brain_mask(mean):
    """Brain of a mean EPI (fat is suppressed): Otsu-like threshold, largest component, holes filled."""
    x = ndimage.gaussian_filter(mean, 1)
    h, e = np.histogram(x[x > 0], 256)
    c = (e[1:] + e[:-1]) / 2
    w0 = np.cumsum(h)
    w1 = w0[-1] - w0
    m0 = np.cumsum(h * c) / np.maximum(w0, 1)
    m1 = (np.sum(h * c) - np.cumsum(h * c)) / np.maximum(w1, 1)
    m = x > c[np.argmax(w0 * w1 * (m0 - m1) ** 2)] * 0.8
    m = ndimage.binary_opening(m, iterations=2)
    lab, n = ndimage.label(m)
    m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
    m = ndimage.binary_closing(np.pad(m, 6), iterations=4)[6:-6, 6:-6, 6:-6]
    return np.stack([ndimage.binary_fill_holes(m[:, :, k]) for k in range(m.shape[2])], 2)


# --- GLM ----------------------------------------------------------------------------------------

def design(onsets, n, hp=128.0):
    """[paper] "canonical HRF for the task as well as its temporal and dispersion derivatives"; the
    128 s high-pass set is SPM's default [standard]. Volumes are timed at the middle of the TR, the
    reference of the slice-time correction. Column 0 is the canonical regressor."""
    from nilearn.glm.first_level import make_first_level_design_matrix
    ev = pd.DataFrame({"onset": onsets, "duration": 20.0, "trial_type": "task"})
    ev = ev[ev.onset < n * TR - 4]
    X = make_first_level_design_matrix(np.arange(n) * TR + TR / 2, ev, hrf_model="spm + derivative + dispersion",
                                       drift_model="cosine", high_pass=1 / hp)
    names = list(X.columns)
    first = [i for i, c in enumerate(names) if c.startswith("task")]
    return X.values[:, first + [i for i in range(len(names)) if i not in first]]


def glm(Ys, Xs):
    """GLM on one or more runs, each with its own regressors and baseline, whitened with one AR(1)
    coefficient per run pooled over voxels [standard, as SPM's global AR(1)]. The contrast is the mean
    of the canonical columns. Returns effect, its variance, df and unit-norm residuals."""
    eff = var = 0
    rss = 0
    df = 0
    R = []
    for Y, X in zip(Ys, Xs):
        r = Y - X @ (np.linalg.pinv(X) @ Y)
        rho = float((r[1:] * r[:-1]).sum() / (r ** 2).sum())
        rho = min(max(rho + (1 + 3 * rho) / len(Y) * X.shape[1] / 3, 0), 0.9)
        w = lambda a: np.vstack([a[:1] * np.sqrt(1 - rho ** 2), a[1:] - rho * a[:-1]])
        yw, xw = w(Y), w(X)
        P = np.linalg.pinv(xw)
        b = P @ yw
        res = (yw - xw @ b).astype(np.float32)
        eff = eff + b[0] / len(Ys)
        var = var + (P[0] @ P[0]) / len(Ys) ** 2
        rss = rss + (res ** 2).sum(0)
        df += len(Y) - np.linalg.matrix_rank(xw)
        R.append(res)
    s2 = rss / df
    R = np.vstack(R) / np.sqrt(rss + 1e-20)
    return eff, var * s2, df, R


# --- random field theory, as SPM8 uses it ---------------------------------------------------------

def resels_per_voxel(R, mask):
    """Resel density from unit-norm residuals (n x V in `mask`), Kiebel et al. (1999)."""
    L = np.zeros((3, 3) + mask.shape, np.float32)
    inner = mask.copy()
    for a in range(3):
        inner &= np.roll(mask, -1, a)
    vol = np.zeros(mask.shape, np.float32)
    for r in R:
        vol[mask] = r
        g = [np.roll(vol, -1, a) - vol for a in range(3)]
        for i in range(3):
            for j in range(i, 3):
                L[i, j] += g[i] * g[j]
    a, b, c, d, e, f = (L[i, j][inner].astype(float) for i, j in [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)])
    det = a * (d * f - e * e) - b * (b * f - e * c) + c * (b * e - d * c)
    rpv = np.sqrt(np.maximum(det, 0) / (4 * np.log(2)) ** 3)
    fw = [np.sqrt(4 * np.log(2) / np.mean(x)) for x in (a, d, f)]
    return float(np.mean(rpv)), fw


def resel_counts(mask, rpv):
    """R0..R3 of a mask, with an isotropic FWHM in voxels equal to rpv ** (-1/3)."""
    m = np.pad(mask, 1).astype(np.int8)
    P = m.sum()
    e = [(m & np.roll(m, -1, a)) for a in range(3)]
    E = [x.sum() for x in e]
    F = [(e[a] & np.roll(e[a], -1, b)).sum() for a, b in [(0, 1), (0, 2), (1, 2)]]
    q = e[0] & np.roll(e[0], -1, 1)
    C = (q & np.roll(q, -1, 2)).sum()
    r = rpv ** (1 / 3)
    return np.array([P - sum(E) + sum(F) - C, (sum(E) - 2 * sum(F) + 3 * C) * r,
                     (sum(F) - 3 * C) * r ** 2, C * r ** 3], float)


def ec_density(t, v):
    a = 4 * np.log(2)
    b = np.exp(gammaln((v + 1) / 2) - gammaln(v / 2))
    c = (1 + t ** 2 / v) ** ((1 - v) / 2)
    return np.array([stats.t.sf(t, v), a ** .5 / (2 * np.pi) * c,
                     a / (2 * np.pi) ** 1.5 * c * t / (v / 2) ** .5 * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((v - 1) * t ** 2 / v - 1)])


def fwe_height(R, v, nvox, alpha=0.05):
    """Voxel-level FWE threshold: the lower of the RFT and Bonferroni ones, as spm_uc."""
    f = lambda t: float(R @ ec_density(t, v)) - alpha
    rft = optimize.brentq(f, 3, 1000)
    return min(rft, stats.t.isf(alpha / nvox, v)), rft


def cluster_p(k_vox, R, v, u, rpv):
    """FWE p of a cluster of k voxels above height u (Friston et al. 1994, as spm_P_RF)."""
    ec = ec_density(u, v)
    Em = max(float(R @ ec), 1e-12)
    EN = R[3] * ec[0]
    k = k_vox * rpv
    beta = (gamma(2.5) * Em / EN) ** (2 / 3)
    return 1 - np.exp(-Em * np.exp(-beta * k ** (2 / 3)))


def clusters(t, u, kmin):
    """Boolean map of voxels above u in clusters (18-connected, as SPM) of more than kmin voxels."""
    lab, n = ndimage.label(t > u, ndimage.generate_binary_structure(3, 2))
    size = np.bincount(lab.ravel())
    size[0] = 0
    keep = size > kmin
    return keep[lab], np.sort(size[keep])[::-1], lab, size


def mixed_effects_t(b, s2, iters=100):
    """One-sample mixed effects t (REML between-participant variance, first-level variances known)."""
    tau = np.maximum(b.var(0, ddof=1) - s2.mean(0), 0)
    for _ in range(iters):
        w = 1 / (s2 + tau + 1e-12)
        W = w.sum(0)
        mu = (w * b).sum(0) / W
        new = np.maximum((w ** 2 * ((b - mu) ** 2 - s2)).sum(0) / (w ** 2).sum(0) + 1 / W, 0)
        if np.nanmax(np.abs(new - tau)) < 1e-6:
            tau = new
            break
        tau = new
    w = 1 / (s2 + tau + 1e-12)
    return (w * b).sum(0) / np.sqrt(w.sum(0))


# --- normalization and atlases --------------------------------------------------------------------

def _ants(data, affine):
    """An ANTs image from an array and a nibabel affine (RAS to LPS)."""
    import ants
    A = np.diag([-1, -1, 1, 1]) @ affine
    sp = np.sqrt((A[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(data, np.float32), origin=list(A[:3, 3]), spacing=list(sp),
                           direction=A[:3, :3] / sp)


def template():
    """nilearn's bundled skull-stripped ICBM152 2009a T1 at 2 mm, SPM8's default voxel size."""
    from nilearn.datasets import load_mni152_template
    im = load_mni152_template(resolution=2)
    return np.asarray(im.dataobj, np.float32), im.affine


def normalize(mean, mask, affine, t1, t1_affine):
    """Rigid T1 to mean EPI, then affine and SyN of the T1's brain to the template. Returns functions
    taking arrays from EPI to MNI space and back."""
    import ants
    tpl, tA = template()
    fix = _ants(tpl, tA)
    epi, em = _ants(mean, affine), _ants(ndimage.binary_dilation(mask, iterations=1), affine)
    T1 = ants.resample_image(_ants(t1, t1_affine), (1.5, 1.5, 1.5), False, 0)
    T1 = ants.n4_bias_field_correction(T1, shrink_factor=3)
    rig = ants.registration(ants.iMath(epi * em, "Normalize"), T1, "Rigid", aff_metric="mattes", random_seed=1)
    m = ants.apply_transforms(T1, em, rig["invtransforms"], "nearestNeighbor", whichtoinvert=[True])
    tm = _ants(tpl > 0.05, tA)
    for step in ("Affine", "SyN"):                     # the affine pass gives a better brain mask
        reg = ants.registration(fix, T1 * m, "SyN", random_seed=1,
                                reg_iterations=(40, 20, 0) if step == "Affine" else (60, 40, 20))
        if step == "Affine":
            m = ants.apply_transforms(T1, tm, reg["invtransforms"], "nearestNeighbor", whichtoinvert=[True, False])
            m = ants.iMath(m, "MD", 1)
    fwd = reg["fwdtransforms"] + rig["fwdtransforms"]
    # EPI -> T1 is the inverse of the rigid T1 -> EPI transform
    to_mni = lambda x, how="linear": ants.apply_transforms(
        fix, _ants(x, affine), fwd, how, whichtoinvert=[False, False, True]).numpy()
    to_epi = lambda x, how="nearestNeighbor": ants.apply_transforms(
        epi, _ants(x, tA), rig["fwdtransforms"] + reg["invtransforms"], how,
        whichtoinvert=[False, True, False]).numpy()
    return to_mni, to_epi


def atlas(name):
    """An atlas bundled with the atlasreader package, on the 2 mm template grid, with its labels."""
    import atlasreader
    import nibabel as nib
    d = os.path.join(os.path.dirname(atlasreader.__file__), "data", "atlases")
    im = nib.load(os.path.join(d, f"atlas_{name}.nii.gz"))
    lab = pd.read_csv(os.path.join(d, f"labels_{name}.csv")).set_index("name")["index"]
    tpl, tA = template()
    x = np.asarray(im.dataobj).squeeze()
    ijk = np.indices(tpl.shape).reshape(3, -1)
    M = np.linalg.inv(im.affine) @ tA
    q = np.rint(M[:3, :3] @ ijk + M[:3, 3:4]).astype(int)
    ok = np.all((q >= 0) & (q < np.array(x.shape[:3])[:, None]), 0)
    out = np.zeros(ijk.shape[1], int) - 1
    out[ok] = x[tuple(q[:, ok])]
    return out.reshape(tpl.shape), lab
E
cd $TMPDIR/v; cat > t1.py <<'E'
import sys,time,json,gzip,numpy as np,nibabel as nib,resource
sys.path.insert(0,sys.argv[1]); import xp1
t=time.time(); F=xp1.list_files(); s="xp103"
def L(task):
    im=nib.Nifti1Image.from_bytes(gzip.decompress(xp1.read(F,xp1.bold_path(s,task)))); return np.asarray(im.dataobj,np.float32),im.affine
d,A=L("motorloc"); js=json.loads(xp1.read(F,xp1.bold_path(s,"motorloc").replace("nii.gz","json"))); print("load",time.time()-t); t=time.time()
d=xp1.slice_time_correct(d,js["SliceTiming"]); print("stc",time.time()-t); t=time.time()
ref=d[...,5].copy(); m=xp1.brain_mask(d[...,::10].mean(-1)); print("mask",m.sum(), m.sum()*16/1e6*0.981,"L"); ra=xp1.Realigner(ref,A)
o,sm,mean,par=xp1.realign_run(d,A,ra,m); print("realign",time.time()-t,len(o)); t=time.time()
h=np.loadtxt(xp1.read(F,f"derivatives/sub-{s}/head_motion/d_sub-{s}_task-motorloc_headmotion.tsv").decode().splitlines()[1:])
q=par-par[0]; print("corr with stored",[round(np.corrcoef(q[:,i],h[:,i])[0,1],3) for i in range(6)], np.ptp(q,0).round(3),np.ptp(h,0).round(3))
on=xp1.task_onsets(xp1.read(F,f"sub-{s}/eeg/sub-{s}_task-motorloc_eeg.vmrk")); print(on)
e,v,df,R=xp1.glm([sm],[xp1.design(on["task"],len(sm))]); T=e/np.sqrt(v); print("glm",time.time()-t,df,np.nanmax(T))
rpv,fw=xp1.resels_per_voxel(R,m); print("fwhm",fw,rpv); rc=xp1.resel_counts(m,rpv); print(rc,xp1.fwe_height(rc,df,m.sum())); t=time.time()
im=nib.Nifti1Image.from_bytes(gzip.decompress(xp1.read(F,f"sub-{s}/anat/sub-{s}_T1w.nii.gz")))
tm,te=xp1.normalize(mean,m,A,np.asarray(im.dataobj,np.float32),im.affine); print("norm",time.time()-t); t=time.time()
V=np.zeros(m.shape,np.float32); V[m]=T; TM=tm(V); MM=tm(mean); i=np.unravel_index(TM.argmax(),TM.shape); tpl,tA=xp1.template(); print("peak MNI",(tA@np.r_[i,1])[:3],TM.max())
np.savez("t1.npz",TM=TM,MM=MM,tpl=tpl,mean=mean,T=V,aal=te(xp1.atlas("aal")[0])); print("maxrss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,time.time()-t)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f,a=plt.subplots(2,4,figsize=(16,8))
for k,z in enumerate([20,35,50,65]):
    a[0,k].imshow(tpl[:,:,z].T,origin="lower",cmap="gray"); a[1,k].imshow(MM[:,:,z].T,origin="lower",cmap="gray"); a[1,k].contour(tpl[:,:,z].T>0.3,[.5],colors="r",linewidths=.5); a[0,k].contour(TM[:,:,z].T,[5,10],colors=["y","r"])
plt.savefig("t1.png")
E
ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 e/bin/python -I t1.py $OLDPWD/entries/perronnet-2017; date -u
```

```
/tmp/claude-1001/v/e/lib/python3.12/site-packages/ants/utils/mni2tal.py:28: SyntaxWarning: invalid escape sequence '\%'
  http://bioimagesuite.yale.edu/mni2tal/501_95733_More\%20Accurate\%20Talairach\%20Coordinates\%20SLIDES.pdf
load 3.2564494609832764
stc 0.9058136940002441
mask 103364 1.622401344 L
realign 19.36600351333618 166
corr with stored [np.float64(-0.896), np.float64(-0.923), np.float64(-0.486), np.float64(0.994), np.float64(-0.996), np.float64(0.985)] [0.233 0.462 0.46  0.016 0.007 0.003] [0.186 0.31  0.594 0.013 0.006 0.003]
{'task': array([ 20.1016,  60.1564, 100.2118, 140.2598, 180.2996, 220.364 ,
       260.3992, 300.4544]), 'rest': array([2.180000e-02, 4.012280e+01, 8.019020e+01, 1.202294e+02,
       1.602816e+02, 2.003358e+02, 2.403812e+02, 2.804330e+02]), 'triggers': 166}
glm 2.1397387981414795 157 18.704785265700004
fwhm [np.float64(5.000075491277116), np.float64(5.008552280181235), np.float64(2.512567593652439)] 0.01566056431017322
[1.00000000e+00 5.92949192e+01 6.10424511e+02 1.46228953e+03] (4.976975074941725, 4.976975074941725)
norm 305.9387946128845
peak MNI [-34. -16.  62.] 18.18989
Traceback (most recent call last):
  File "/tmp/claude-1001/v/t1.py", line 18, in <module>
    np.savez("t1.npz",TM=TM,MM=MM,tpl=tpl,mean=mean,T=V,aal=te(xp1.atlas("aal")[0])); print("maxrss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,time.time()-t)
                                                               ^^^^^^^^^^^^^^^^
  File "entries/perronnet-2017/xp1.py", line 373, in atlas
[... 8 more lines not kept]
```

**Agent**

The MLOC peak lands on the left hand knob at MNI -34, -16, 62, and the EEG markers give usable block onsets. I'll shorten the normalization step, then run all ten participants in parallel.

**Agent calls Bash**

```bash
cd entries/perronnet-2017; python - <<'E'
s=open("xp1.py").read()
a=s.index("    T1 = ants.resample_image("); b=s.index("    fwd = reg[")
s=s[:a]+'''    T1 = ants.resample_image(_ants(t1, t1_affine), (2, 2, 2), False, 0)
    T1 = ants.n4_bias_field_correction(T1, shrink_factor=2)
    rig = ants.registration(ants.iMath(epi * em, "Normalize"), T1, "Rigid", aff_metric="mattes", random_seed=1)
    m = ants.apply_transforms(T1, em, rig["invtransforms"], "nearestNeighbor", whichtoinvert=[True])
    # an affine pass with the EPI's brain mask carries the template's own brain mask to the T1
    reg = ants.registration(fix, T1 * m, "Affine", random_seed=1)
    m = ants.apply_transforms(T1, _ants(tpl > 0.05, tA), reg["invtransforms"], "nearestNeighbor", whichtoinvert=[True])
    reg = ants.registration(fix, T1 * ants.iMath(m, "MD", 1), "SyN", random_seed=1)
'''+s[b:]
s=s.replace('''    import atlasreader
    import nibabel as nib
    d = os.path.join(os.path.dirname(atlasreader.__file__), "data", "atlases")
''','''    import nibabel as nib
    d = os.path.join(importlib.util.find_spec("atlasreader").submodule_search_locations[0], "data", "atlases")
''').replace("import gzip\nimport io\n","import gzip\nimport importlib.util\nimport io\n")
s+='''

# --- regions --------------------------------------------------------------------------------------
# The paper names regions and Brodmann areas without an atlas. [assumption] Reading (a) is the AAL
# atlas; reading (b) is the Brodmann labelling of the Talairach atlas, with the areas the paper prints
# (and BA4, BA6 for M1 and premotor cortex). BA6 is split into SMA (within 15 mm of the midline) and
# premotor cortex. In AAL the premotor cortex is the precentral gyrus with the parts of the superior and
# middle frontal gyri behind y = 10 mm, since AAL has no premotor region.

def regions():
    """{reading: {region: {side: mask}}} on the 2 mm template grid."""
    tpl, tA = template()
    ijk = np.indices(tpl.shape)
    X = tA[0, 0] * ijk[0] + tA[0, 3]
    Y = tA[1, 1] * ijk[1] + tA[1, 3]
    a, la = atlas("aal")
    b, lb = atlas("talairach_ba")
    side = {"L": X < 0, "R": X > 0}
    out = {"a": {}, "b": {}}
    A = lambda names, s: np.isin(a, [la[f"{n}_{s}"] for n in names])
    B = lambda ns, s: np.isin(b, [lb[f"Brodmann_area_{n}"] for n in ns]) & side[s]
    aal = {"M1": ["Precentral"], "SMA": ["Supp_Motor_Area"], "IFG": ["Frontal_Inf_Oper"], "IPL": ["Parietal_Inf"],
           "insula": ["Insula"], "SMG": ["SupraMarginal"], "STG": ["Temporal_Sup"], "MTG": ["Temporal_Mid"],
           "visual": ["Calcarine", "Cuneus", "Lingual", "Occipital_Sup", "Occipital_Mid", "Occipital_Inf"],
           "postcentral": ["Postcentral"],
           "cerebellum": [n[:-2] for n in la.index if n.startswith("Cerebelum") and n.endswith("_L")]}
    ba = {"M1": [4], "IFG": [44], "IPL": [40], "insula": [47], "SMG": [2], "STG": [42], "MTG": [37],
          "visual": [19], "postcentral": [3]}
    for s in "LR":
        for k, n in aal.items():
            out["a"].setdefault(k, {})[s] = A(n, s)
        back = A(["Frontal_Sup_2", "Frontal_Mid_2"], s) & (Y <= 10)
        out["a"].setdefault("PMC", {})[s] = A(["Precentral"], s) | back
        for k, n in ba.items():
            out["b"].setdefault(k, {})[s] = B(n, s)
        out["b"].setdefault("PMC", {})[s] = B([6], s) & (np.abs(X) > 15)
        out["b"].setdefault("SMA", {})[s] = B([6], s) & (np.abs(X) <= 15)
        out["b"].setdefault("cerebellum", {})[s] = out["a"]["cerebellum"][s]
    return out


# --- one participant ------------------------------------------------------------------------------

def _box(ijk, half, mask):
    m = np.zeros(mask.shape, bool)
    m[tuple(slice(max(c - h, 0), c + h + 1) for c, h in zip(ijk, half))] = True
    return m & mask


def process_subject(job):
    """The whole fMRI pipeline for one participant. `job` is (subject, {task: block onsets in s after
    volume 0 starts}, {path: file}). Returns contrast images in MNI space and region series."""
    import nibabel as nib
    s, onsets, files = job
    t0 = time.time()
    nii = lambda p: nib.Nifti1Image.from_bytes(gzip.decompress(read(files, p)))
    raw, smo, motion, mask, ra, shapes = {}, {}, {}, None, None, {}
    for task, on in onsets.items():                                      # motorloc comes first
        im = nii(bold_path(s, task))
        side = json.loads(read(files, bold_path(s, task).replace(".nii.gz", ".json")))
        d = slice_time_correct(np.asarray(im.dataobj, np.float32), side["SliceTiming"])
        if ra is None:
            affine = im.affine
            mask = brain_mask(d[..., ::10].mean(-1))
            ra = Realigner(d[..., 5], affine)                            # one reference for all runs
        raw[task], smo[task], mean, motion[task] = realign_run(d, im.affine, ra, mask)
        shapes[task] = d.shape
        if task == "motorloc":
            mean_epi = mean
        del d, im
    t1 = nii(f"sub-{s}/anat/sub-{s}_T1w.nii.gz")
    to_mni, to_epi = normalize(mean_epi, mask, affine, np.asarray(t1.dataobj, np.float32), t1.affine)
    vol = lambda x: (lambda v: (v.__setitem__(mask, x), v)[1])(np.zeros(mask.shape, np.float32))
    out = {"subject": s, "shapes": shapes, "motion": motion, "con": {}, "var": {}, "roi": {}, "runs": {},
           "mask": to_mni(mask.astype(np.float32)) > 0.5, "epi": to_mni(mean_epi)}

    # first level, one model per run, in percent of the run's grand mean
    X = {k: design(onsets[k], len(smo[k])) for k in smo}
    Y = {k: smo[k] * (100 / smo[k].mean()) for k in smo}
    tmaps = {}
    for k in smo:
        e, v, df, R = glm([Y[k]], [X[k]])
        tmaps[k] = vol(e / np.sqrt(v))
        if k in ("motorloc", *COND.values()):
            out["con"][k], out["var"][k] = to_mni(vol(e)), to_mni(vol(v))

    # [paper] GLM on the concatenation of the imagery runs, p < 0.05 FWE, k > 10
    im_runs = [k for k in ("MIpre", *COND.values(), "MIpost") if k in smo]
    e, v, df, R = glm([Y[k] for k in im_runs], [X[k] for k in im_runs])
    tc = vol(e / np.sqrt(v))
    rpv, fw = resels_per_voxel(R, mask)
    u = fwe_height(resel_counts(mask, rpv), df, mask.sum())[0]
    keep = clusters(tc, u, 10)[0]
    out["concat"] = {"runs": im_runs, "threshold": u, "df": df, "voxels": int(keep.sum()), "fwhm_vox": fw}

    # regions in the participant's space
    reg = regions()["a"]
    back = lambda m: (to_epi(m.astype(np.float32)) > 0.5) & mask
    pre, post = back(reg["M1"]["L"]), back(reg["postcentral"]["L"])
    motor = pre | back(reg["PMC"]["L"]) | back(reg["SMA"]["L"])
    tpl, tA = template()
    grid = np.indices(tpl.shape).astype(np.float32)
    mni = np.stack([to_epi(tA[a, a] * grid[a] + tA[a, 3], "linear") for a in range(3)], -1)
    series = {}
    peak = lambda t, area: np.unravel_index(np.argmax(np.where(area, t, -np.inf)), t.shape)
    for name, area in {"pre": pre, "prepost": pre | post}.items():        # laterality ROI, 9 x 9 x 3 [paper]
        p = peak(tmaps["motorloc"], area)
        q_grid = (mask.shape[0] - 1 - p[0], p[1], p[2])
        want = mni[p] * [-1, 1, 1]
        dist = np.where(mask, ((mni - want) ** 2).sum(-1), np.inf)
        q_anat = np.unravel_index(np.argmin(dist), mask.shape)
        series[f"lat-left-{name}"] = _box(p, (4, 4, 1), mask)
        series[f"lat-right-grid-{name}"] = _box(q_grid, (4, 4, 1), mask)
        series[f"lat-right-anat-{name}"] = _box(q_anat, (4, 4, 1), mask)
        out["roi"][f"lat-{name}"] = {"t": float(tmaps["motorloc"][p]), "left": mni[p].round(1).tolist(),
                                     "right_grid": mni[q_grid].round(1).tolist(),
                                     "right_anat": mni[q_anat].round(1).tolist()}
    for name, area in {"pre": pre, "motor": motor}.items():               # post-hoc ROI, 3 x 3 x 3 [paper]
        p = peak(tc, area)
        series[f"post-{name}"] = _box(p, (1, 1, 1), mask)
        out["roi"][f"post-{name}"] = {"t": float(tc[p]), "above": bool(keep[p]), "mni": mni[p].round(1).tolist()}
    for k, m in series.items():
        sel = m[mask]
        out["roi"].setdefault("size", {})[k] = int(sel.sum())
        for task in raw:
            out["runs"][k, "raw", task] = raw[task][:, sel].mean(1)
            out["runs"][k, "smooth", task] = smo[task][:, sel].mean(1)
    for task in raw:
        out["runs"]["brain", "raw", task] = raw[task].mean(1)
    out["seconds"] = time.time() - t0
    return out
'''
open("xp1.py","w").write(s)
E
cd $TMPDIR/v; cat > t2.py <<'E'
import sys,os,pickle,time,resource
for k in ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS","OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"]: os.environ[k]="1"
sys.path.insert(0,sys.argv[1]); import xp1,numpy as np
from concurrent.futures import ProcessPoolExecutor as P, as_completed
F=xp1.list_files(); V=xp1.read_many(F,[p for p in F if p.endswith("_eeg.vmrk")])
E={(p[4:9],p.split("task-")[1].split("_")[0]):xp1.task_onsets(b) for p,b in V.items()}
def jobs():
    for s in xp1.SUBJECTS:
        o={}
        for t in ["motorloc","MIpre","eegNF","fmriNF","eegfmriNF","MIpost"]:
            if xp1.bold_path(s,t) in F:
                o[t]=E[s,t]["task"] if (s,t) in E else np.median([E[q,t]["task"] for q in xp1.SUBJECTS if (q,t) in E],0)
        yield s,o,F
if __name__=="__main__":
    t=time.time(); S=sys.argv[2:]; J=[j for j in jobs() if j[0] in S]
    with P(4,max_tasks_per_child=1) as ex:
        for f in as_completed([ex.submit(xp1.process_subject,j) for j in J]):
            r=f.result(); pickle.dump(r,open(f"r_{r['subject']}.pkl","wb")); print(r["subject"],round(r["seconds"]),r["concat"],r["roi"],flush=True)
    print(time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
e/bin/python -W ignore -I t2.py $OLDPWD xp101 xp102 xp103 xp104 xp105 xp106 xp107 xp108 xp109 xp110 2>&1 | grep -v -i syntaxw; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/v; cat > e1.py <<'E'
import sys,re,collections,numpy as np; sys.path.insert(0,sys.argv[1]); import xp1
F=xp1.list_files(); P=[p for p in F if p.endswith("eeg_pp.vmrk")]; V=xp1.read_many(F,P)
H=xp1.read_many(F,[p.replace("vmrk","vhdr") for p in P])
al=collections.Counter()
for p in sorted(P):
    m=xp1.markers(V[p]); al.update((t,d) for t,d,_ in m); h=H[p.replace("vmrk","vhdr")].decode("utf8","replace")
    if "motorloc" in p: continue
    S=[(d,q/200) for t,d,q in m if d.startswith("S")]
    print(p.split("/")[-1][:-12],re.search(r"DataPoints=(\d+)",h)[1],re.search(r"SamplingInterval=(\S+)",h)[1],re.search(r"BinaryFormat=(\S+)",h)[1],re.search(r"DataOrientation=(\S+)",h)[1],re.search(r"NumberOfChannels=(\d+)",h)[1],"size ok",F[p.replace("vmrk","dat")]["size"]==int(re.search(r"DataPoints=(\d+)",h)[1])*64*4,"n99",sum(d=="S 99" for d,_ in S),"n2",sum(d=="S  2" for d,_ in S),[(d[-2:],round(q,2)) for d,q in S[:3]],S[-1])
print(al)
ids=collections.defaultdict(list)
for p,f in F.items():
    if f["size"]>5000: ids[f["id"]].append(p)
print([v for v in ids.values() if len(v)>1])
E
e/bin/python -I e1.py entries/perronnet-2017
```

```
xp101 563 {'runs': ['eegNF', 'fmriNF', 'eegfmriNF'], 'threshold': 4.465033909051801, 'df': np.int64(595), 'voxels': 6394, 'fwhm_vox': [np.float64(8.663752064311032), np.float64(8.167355434993075), np.float64(3.614540334082799)]} {'lat-pre': {'t': 39.81386184692383, 'left': [-38.29999923706055, -18.399999618530273, 61.5], 'right_grid': [41.79999923706055, -19.799999237060547, 64.4000015258789], 'right_anat': [37.5, -18.100000381469727, 59.5]}, 'lat-prepost': {'t': 39.81386184692383, 'left': [-38.29999923706055, -18.399999618530273, 61.5], 'right_grid': [41.79999923706055, -19.799999237060547, 64.4000015258789], 'right_anat': [37.5, -18.100000381469727, 59.5]}, 'post-pre': {'t': 10.860262870788574, 'above': True, 'mni': [-43.0, 0.30000001192092896, 50.599998474121094]}, 'post-motor': {'t': 10.860262870788574, 'above': True, 'mni': [-43.0, 0.30000001192092896, 50.599998474121094]}, 'size': {'lat-left-pre': 191, 'lat-right-grid-pre': 174, 'lat-right-anat-pre': 239, 'lat-left-prepost': 191, 'lat-right-grid-prepost': 174, 'lat-right-anat-prepost': 239, 'post-pre': 24, 'post-motor': 24}}
xp104 568 {'runs': ['eegNF', 'fmriNF', 'eegfmriNF'], 'threshold': 4.698118519733897, 'df': np.int64(600), 'voxels': 2954, 'fwhm_vox': [np.float64(5.840402446858604), np.float64(5.797224829753417), np.float64(2.839048977586476)]} {'lat-pre': {'t': 27.192853927612305, 'left': [-30.100000381469727, -15.5, 66.4000015258789], 'right_grid': [30.299999237060547, -17.600000381469727, 66.80000305175781], 'right_anat': [30.299999237060547, -15.699999809265137, 66.80000305175781]}, 'lat-prepost': {'t': 27.192853927612305, 'left': [-30.100000381469727, -15.5, 66.4000015258789], 'right_grid': [30.299999237060547, -17.600000381469727, 66.80000305175781], 'right_anat': [30.299999237060547, -15.699999809265137, 66.80000305175781]}, 'post-pre': {'t': 6.617093563079834, 'above': True, 'mni': [-49.400001525878906, 5.699999809265137, 15.899999618530273]}, 'post-motor': {'t': 6.617093563079834, 'above': True, 
[... 11 more lines not kept]
```

```
sub-xp101_task-eegNF 80200 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 10 n2 10 [('99', 0.0), (' 2', 20.02), ('99', 40.09)] ('S  2', 381.125)
sub-xp101_task-eegfmriNF 80200 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 10 n2 10 [('99', 0.0), (' 2', 20.0), ('99', 40.07)] ('S  2', 380.925)
sub-xp101_task-fmriNF 80200 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 10 n2 10 [('99', 0.0), (' 2', 20.01), ('99', 40.05)] ('S  2', 380.465)
sub-xp102_task-MIpost 40400 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 5 n2 5 [('99', 0.0), (' 2', 20.02), ('99', 40.09)] ('S  2', 180.465)
sub-xp102_task-MIpre 40400 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 4 n2 5 [(' 2', 20.0), ('99', 40.15), (' 2', 60.2)] ('S  2', 180.335)
sub-xp102_task-eegNF 80200 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 10 n2 10 [('99', 0.0), (' 2', 20.02), ('99', 40.14)] ('S  2', 381.32)
sub-xp102_task-eegfmriNF 80200 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 10 n2 10 [('99', 0.0), (' 2', 20.02), ('99', 40.11)] ('S  2', 381.675)
sub-xp102_task-fmriNF 80200 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 10 n2 10 [('99', 0.0), (' 2', 20.02), ('99', 40.05)] ('S  2', 380.605)
sub-xp103_task-MIpost 40400 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 5 n2 5 [('99', 0.0), (' 2', 20.01), ('99', 40.09)] ('S  2', 180.49)
sub-xp103_task-MIpre 40400 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 5 n2 5 [('99', 0.0), (' 2', 20.02), ('99', 40.08)] ('S  2', 180.515)
sub-xp103_task-eegNF 80200 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 10 n2 10 [('99', 0.0), (' 2', 20.02), ('99', 40.09)] ('S  2', 381.18)
sub-xp103_task-eegfmriNF 80200 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 10 n2 10 [('99', 0.0), (' 2', 20.01), ('99', 40.1)] ('S  2', 381.31)
sub-xp103_task-fmriNF 80200 5000 IEEE_FLOAT_32 MULTIPLEXED 64 size ok True n99 10 n2 10 [('99', 0.0), (' 2', 20.01), ('99', 40.05)] ('S  2', 380.55)
sub-xp104_task-eegNF 80200 5000 IEEE_FLOAT_32 MULTIPLEXED 64 
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/perronnet-2017/xp1.py <<'E'


# --- fMRI measures from the region series -----------------------------------------------------------

def block_start(onset):
    """First volume whose middle falls in a block that starts at `onset`."""
    return int(np.ceil((onset - TR / 2) / TR - 1e-9))


def laterality(left, right, onsets, avg3=False):
    """[paper] Bleft(v)/mean Bleft(previous rest) - Bright(v)/mean Bright(previous rest), with the rest
    mean over the last six volumes of the previous rest block, averaged over the last six of the ten
    volumes of each task block, then over blocks. In percent. Returns (index, left term, right term)."""
    out = []
    for on in onsets:
        v0 = block_start(on)
        v = np.arange(v0 + 4, v0 + 10)
        rest = np.arange(max(v0 - 6, 0), v0)
        if v[-1] >= len(left):
            continue
        v = np.concatenate([v, v - 1, v - 2]) if avg3 else v        # mean over the current and two previous
        out.append([100 * (x[v].mean() / x[rest].mean() - 1) for x in (left, right)])
    l, r = np.mean(out, 0)
    return l - r, l, r


def psc(x, onsets, cutoff=100.0):
    """[paper] High-pass filtered (100 s), (B - m)/m with m the mean over the run, averaged over the
    last six volumes of each task block, then over blocks. In percent."""
    n = len(x)
    k = int(np.floor(2 * n * TR / cutoff))                            # SPM's discrete cosine set
    C = np.array([np.cos(np.pi * (2 * np.arange(n) + 1) * j / (2 * n)) for j in range(1, k + 1)]).T
    y = x - C @ (np.linalg.pinv(C) @ (x - x.mean()))
    y = 100 * (y / y.mean() - 1)
    b = [y[block_start(o) + 4:block_start(o) + 10].mean() for o in onsets if block_start(o) + 10 <= n]
    return float(np.mean(b))


# --- tests ------------------------------------------------------------------------------------------

def one_sample(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    t, p = stats.ttest_1samp(x, 0)
    return {"mean": x.mean(), "sd": x.std(ddof=1), "n": len(x), "t": float(t), "p": float(p)}


def paired(x, y):
    return one_sample(np.asarray(x, float) - np.asarray(y, float))


def rm_anova(M):
    """One-way repeated measures ANOVA of a participants x conditions table, complete rows only."""
    M = np.asarray(M, float)
    M = M[np.isfinite(M).all(1)]
    n, k = M.shape
    g = M.mean()
    c = n * ((M.mean(0) - g) ** 2).sum()
    e = ((M - M.mean(0) - M.mean(1, keepdims=True) + g) ** 2).sum()
    F = (c / (k - 1)) / (e / ((k - 1) * (n - 1)))
    return {"F": F, "df": (k - 1, (k - 1) * (n - 1)), "p": stats.f.sf(F, k - 1, (k - 1) * (n - 1)), "n": n}


def zscore_rows(df):
    return df.sub(df.mean(1), axis=0).div(df.std(1, ddof=1), axis=0)


# --- EEG --------------------------------------------------------------------------------------------

FS = 200
CSP_CHANNELS = "C3 C4 FC1 FC2 CP1 CP2 FC5 FC6 CP5 CP6 C1 C2 FC3 FC4 CP3 CP4 C5 C6".split()     # [paper]


def load_eeg(files, s, task):
    """The authors' corrected EEG (channels x samples, microvolt), channel names and the block onsets in
    samples. The file starts at the first rest marker; task blocks start at the S 2 markers."""
    base = f"derivatives/sub-{s}/eeg_pp/sub-{s}_task-{task}_eeg_pp"
    hdr = read(files, base + ".vhdr").decode("utf8", "replace")
    names = re.findall(r"^Ch\d+=([^,\r\n]+),[^,]*,[^,]*,\S*V", hdr, re.M)
    d = np.frombuffer(read(files, base + ".dat"), "<f4").reshape(-1, len(names)).T
    m = markers(read(files, base + ".vmrk"))
    return d, names, np.array([p for t, x, p in m if re.fullmatch(r"S +2", x)])


def bandpass(x, lo=8.0, hi=30.0):
    """[paper] 8 to 30 Hz zero-phase Butterworth, 48 dB slope: order 4 run forwards and backwards."""
    return signal.sosfiltfilt(signal.butter(4, [lo, hi], "bandpass", fs=FS, output="sos"), x, axis=-1)


def band_power(x, lo=8.0, hi=12.0):
    """Mean periodogram power from 8 to 12 Hz along the last axis."""
    f, p = signal.periodogram(x, FS, axis=-1)
    return p[..., (f >= lo) & (f <= hi)].mean(-1)


def segments(x, onsets, first, last, win=1.0, step=1.0):
    """Windows of `win` s inside [first, last] s of each block: blocks x windows x channels x samples."""
    starts = np.arange(first, last - win + 1e-9, step)
    n = int(win * FS)
    return np.stack([np.stack([x[:, int(o + a * FS):int(o + a * FS) + n] for a in starts]) for o in onsets])


DERIVATION = {"pair": (("FC1", "CP1"), ("FC2", "CP2")), "side": (("C3", "Cz"), ("C4", "Cz")), "mono": (("C1",), ("C2",))}


def eeg_laterality(d, names, onsets, derivation="pair", win=1.0, limit=100.0, swap=False):
    """[paper] eeg_lat(t) = (nL - nR)/(nL + nR), nL = mean Lbp(previous rest)/Lbp(t), rest without its
    first and last second, task from its first to its nineteenth second, averaged over segments, then
    over blocks. A segment is dropped when either derivation exceeds `limit` microvolt peak to peak.
    Returns the index and the fraction of segments dropped."""
    f = {c: bandpass(d[names.index(c)].astype(float)) for pair in DERIVATION[derivation] for c in pair}
    x = np.stack([f[p[0]] - (f[p[1]] if len(p) == 2 else 0) for p in DERIVATION[derivation]])
    step = 1.0 if win == 1 else 0.25                       # online the 2 s window moved every 125 or 250 ms
    task = segments(x, onsets, 1, 19, win, step)
    rest = segments(x, onsets - 20 * FS + (onsets[0] < 20 * FS) * 0, 1, 19, win, step)
    out, bad = [], []
    for t, r in zip(task, rest):
        gt = np.ptp(t, -1).max(-1) <= limit
        gr = np.ptp(r, -1).max(-1) <= limit
        bad += [1 - gt.mean(), 1 - gr.mean()]
        if gt.sum() == 0 or gr.sum() == 0:
            continue
        n = band_power(r)[gr].mean(0) / band_power(t)[gt]
        out.append(((n[:, 0] - n[:, 1]) / (n[:, 0] + n[:, 1])).mean())
    return (np.mean(out) if out else np.nan), float(np.mean(bad))


def csp_erd(runs, band=(8, 12), win=1.0, limit=100.0, trace=False):
    """[paper] The post-hoc EEG measure of one participant. `runs` is {task: (data, names, onsets)}. CSP
    filters from the rest and task blocks of all runs together, choice of filter by the eigenvalue rule,
    8 to 12 Hz periodogram power, and the change from the mean over the run's rest blocks, positive for
    a desynchronization with the first filter and for a synchronization with the second."""
    seg, cov = {}, {"rest": [], "task": []}
    dropped = []
    for k, (d, names, on) in runs.items():
        raw = d[[names.index(c) for c in CSP_CHANNELS]].astype(float)
        x = bandpass(raw)
        y = bandpass(raw, *band) if band != (8, 30) else x
        for kind, o in (("rest", on - 20 * FS), ("task", on)):
            s = segments(x, np.maximum(o, 0), 0, 20)
            good = np.ptp(s, -1).max(-1) <= limit
            dropped.append(1 - good.mean())
            c = segments(y, np.maximum(o, 0), 0, 20)[good]
            C = c @ c.transpose(0, 2, 1) / c.shape[-1]
            cov[kind].append(C / np.trace(C, axis1=1, axis2=2)[:, None, None] if trace else C)
            if win == 1:
                seg[k, kind] = (s, good)
            else:
                s2 = segments(x, np.maximum(o, 0), 0, 20, win, 0.25)
                seg[k, kind] = (s2, np.ptp(s2, -1).max(-1) <= limit)
    Cr, Ct = (np.concatenate(cov[k]).mean(0) for k in ("rest", "task"))
    lam, W = linalg.eigh(Cr, Ct)                                       # ratios of rest to task variance
    first = lam[-1] > 1 / lam[0]
    w = W[:, -1] if first else W[:, 0]
    out = {}
    for k in runs:
        p, g = {}, {}
        for kind in ("rest", "task"):
            s, g[kind] = seg[k, kind]
            p[kind] = band_power(np.einsum("c,bwcn->bwn", w, s))
        REST = p["rest"][g["rest"]].mean()
        q = (REST - p["task"]) / REST * (1 if first else -1)
        a = np.arange(q.shape[1]) * (1.0 if win == 1 else 0.25)
        inside = (a >= 1) & (a + win <= 19)
        b = [q[i, inside & g["task"][i]].mean() for i in range(len(q)) if (inside & g["task"][i]).any()]
        out[k] = float(np.mean(b)) if b else np.nan
    return out, {"filter": "rest>NF" if first else "NF>rest", "lambda_max": lam[-1], "1/lambda_min": 1 / lam[0],
                 "dropped": float(np.mean(dropped)), "weights": w}


def load_mat73(blob, field):
    """One numeric field of a stored score file (MATLAB 7.3)."""
    import h5py
    with h5py.File(io.BytesIO(blob)) as h:
        g = [k for k in h if not k.startswith("#")][0]
        return h[f"{g}/{field}"][()]
E
sed -i 's/onsets - 20 \* FS + (onsets\[0\] < 20 \* FS) \* 0, 1, 19/onsets - 20 * FS, 1, 19/; s/limit=100.0, swap=False)/limit=100.0)/' entries/perronnet-2017/xp1.py
cd $TMPDIR/v; cat > g.py <<'E'
import sys,pickle,json,re; sys.path.insert(0,sys.argv[1]); import xp1,numpy as np,pandas as pd,datetime
F=xp1.list_files(); V=xp1.read_many(F,[p for p in F if p.endswith("_eeg.vmrk")])
E={(p[4:9],p.split("task-")[1].split("_")[0]):xp1.task_onsets(b) for p,b in V.items()}
R={s:pickle.load(open(f"r_{s}.pkl","rb")) for s in xp1.SUBJECTS}
js=xp1.read_many(F,[p for p in F if p.endswith("_bold.json") and p.startswith("sub")])
T={(p[4:9],p.split("task-")[1].split("_")[0]):json.loads(b)["AcquisitionTime"] for p,b in js.items()}
C=xp1.COND; order={}
from datetime import datetime as D
def tm(s,t):
    if (s,t) in T: return D.strptime(T[s,t],"%H:%M:%S.%f")
    b=V[f"sub-{s}/eeg/sub-{s}_task-{t}_eeg.vmrk"].decode("latin1"); return D.strptime(re.search(r"New Segment,,1,1,0,\d{8}(\d{6})",b)[1],"%H%M%S")
def tE(s,t): b=V[f"sub-{s}/eeg/sub-{s}_task-{t}_eeg.vmrk"].decode("latin1"); return re.search(r"New Segment,,1,1,0,(\d{14})",b)[1]
for s in xp1.SUBJECTS:
    order[s]="".join(sorted(C,key=lambda c:tE(s,C[c])));
print(order)
def on(s,t,ev=False):
    if ev: return 22+40*np.arange(xp1.NBLOCK[t])
    return E[s,t]["task"] if (s,t) in E else np.median([E[q,t]["task"] for q in xp1.SUBJECTS if (q,t) in E],0)
def table(fn):
    d=pd.DataFrame({k:{s:(fn(s,t) if t in R[s]["shapes"] else np.nan) for s in xp1.SUBJECTS} for k,t in {**C,"pre":"MIpre","post":"MIpost"}.items()})
    for i in range(3): d[f"NF{i+1}"]=[d.loc[s,order[s][i]] for s in d.index]
    return d
f=lambda r:f"{r['mean']:+.3f} sd{r['sd']:.2f} t({r['n']-1})={r['t']:.2f} p={r['p']:.4f}"
def lat(sm="raw",mi="grid",ar="pre",avg=False,ev=False,k=0): return table(lambda s,t:xp1.laterality(R[s]["runs"][f"lat-left-{ar}",sm,t],R[s]["runs"][f"lat-right-{mi}-{ar}",sm,t],on(s,t,ev),avg)[k])
for nm,kw,ex in [("main",{},"xp101"),("excl104",{},"xp104"),("avg3",dict(avg=True),"xp101"),("smooth",dict(sm="smooth"),"xp101"),("anat",dict(mi="anat"),"xp101"),("prepost",dict(ar="prepost"),"xp101"),("events",dict(ev=True),"xp101")]:
    d=lat(**kw).drop(ex); print(nm); 
    if nm=="main": print(d.round(3)); print({c:xp1.one_sample(lat(k=1).drop(ex)[c])["mean"].round(3) for c in "ABC"},{c:xp1.one_sample(lat(k=2).drop(ex)[c])["mean"].round(3) for c in "ABC"})
    for c in ["A","B","C","NF1","NF2","NF3","pre","post"]: print("  ",c,f(xp1.one_sample(d[c])))
    for a,b in [("NF1","NF3"),("A","B"),("B","C"),("A","C"),("NF1","pre")]: print("  ",a,b,f(xp1.paired(d[a],d[b])))
def post(sm="raw",ar="pre",ev=False): return table(lambda s,t:xp1.psc(R[s]["runs"][f"post-{ar}",sm,t],on(s,t,ev)))
for nm,kw,ex in [("POST main",{},"xp101"),("excl104",{},"xp104"),("motor",dict(ar="motor"),"xp101"),("smooth",dict(sm="smooth"),"xp101"),("z within",{},"xp101"),("events",dict(ev=True),"xp101")]:
    d=post(**kw).drop(ex); print(nm)
    if nm=="POST main": print(d.round(3))
    if "z" in nm:
        z=xp1.zscore_rows(d[["A","B","C","pre","post"]]); 
        for i in range(3): z[f"NF{i+1}"]=[z.loc[s,order[s][i]] for s in z.index]
        d=z
    for c in ["A","B","C","pre","post"]: print("  ",c,f(xp1.one_sample(d[c])))
    print("   anova",xp1.rm_anova(d[["A","B","C"]]))
    for a,b in [("C","A"),("B","A"),("B","C"),("A","pre"),("B","pre"),("C","pre"),("C","post"),("NF1","pre"),("NF2","pre"),("NF3","pre")]: print("  ",a,b,f(xp1.paired(d[a],d[b])))
# alignment
sh=np.arange(-6,7,1.); 
for t in ["motorloc","MIpre","eegNF","fmriNF","eegfmriNF","MIpost"]:
    a=[]
    for s in R:
        if t not in R[s]["shapes"]: continue
        y=R[s]["runs"]["lat-left-pre" if t=="motorloc" else "post-pre","smooth",t][:,None].astype(float); a.append([ (lambda r:r[0][0]/np.sqrt(r[1][0]))(xp1.glm([y],[xp1.design(on(s,t)+q,len(y))[:,[0]+list(range(3,xp1.design(on(s,t)+q,len(y)).shape[1]))]])) for q in sh])
    a=np.array(a); print(t,"best shift per subj",sh[a.argmax(1)],"group",sh[a.mean(0).argmax()])
# motion vs stored
for s in R:
    for t in R[s]["motion"]:
        h=np.loadtxt(xp1.read(F,f"derivatives/sub-{s}/head_motion/d_sub-{s}_task-{t}_headmotion.tsv").decode().splitlines()[1:]); q=R[s]["motion"][t]; q=q-q[0]
        print(s,t,h.shape[0]==len(q),[round(np.corrcoef(q[:,i],h[:len(q),i])[0,1],2) for i in range(6)] if len(h)>=len(q) else "")
E
e/bin/python -W ignore -I g.py $OLDPWD/entries/perronnet-2017 2>&1
```

**Agent calls Bash**

```bash
cd $TMPDIR/v; cat > gm.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1]); import xp1,numpy as np
R={s:pickle.load(open(f"r_{s}.pkl","rb")) for s in xp1.SUBJECTS}; reg=xp1.regions(); tpl,tA=xp1.template()
print({(r,k,s):int(m.sum()) for r in reg for k,x in reg[r].items() for s,m in x.items()})
from scipy import stats,ndimage
def gmap(k,ex):
    S=[s for s in R if s!=ex and k in R[s]["con"]]; m=np.all([R[s]["mask"] for s in S],0)&(tpl>0.05)
    b=np.array([R[s]["con"][k][m] for s in S]); v=np.array([np.maximum(R[s]["var"][k][m],1e-6) for s in S]); n=len(S)
    r=b-b.mean(0); sd=b.std(0,ddof=1); t=b.mean(0)/sd*np.sqrt(n); rpv,fw=xp1.resels_per_voxel(r/np.sqrt((r**2).sum(0)),m); rc=xp1.resel_counts(m,rpv)
    return m,t,xp1.mixed_effects_t(b,v),n,rpv,fw,rc
for ex in ["xp101","xp104"]:
  for k in ["motorloc","eegNF","fmriNF","eegfmriNF"]:
    m,t,tm,n,rpv,fw,rc=gmap(k,ex); u,rft=xp1.fwe_height(rc,n-1,m.sum()); print("\n##",ex,k,"n",n,"mask",m.sum(),"fwhm",np.round(fw,1),"u",round(u,2),"rft",round(rft,2),"max",t.max().round(2),tm.max().round(2))
    for nm,x in [("t",t),("mfx",tm)]:
        V=np.zeros(m.shape); V[m]=x
        K,sz,_,_=xp1.clusters(V,u,10); u3=stats.t.isf(.001,n-1); _,_,lab,size=xp1.clusters(V,u3,0); ok=np.array([False]+[xp1.cluster_p(c,rc,n-1,u3,rpv)<.05 for c in size[1:]]); KC=ok[lab]
        for q,KK in [("vox",K),("clu",KC)]:
            print(nm,q,int(KK.sum()),"ncl",len(sz) if q=="vox" else int(ok.sum()),{r:" ".join(f"{a}{s}{int((KK&x).sum())}" for a,d in reg[r].items() for s,x in d.items() if (KK&x).any()) for r in reg})
E
e/bin/python -W ignore -I gm.py $OLDPWD/entries/perronnet-2017 2>&1
```

**Agent calls Bash**

```bash
cd $TMPDIR/v; cat > e2.py <<'E'
import sys,os,time; os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.path.insert(0,sys.argv[1]); import xp1,numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor as P
O={'xp101':'','xp102':''}
def one(a):
    s,F=a; ts={**xp1.COND,"pre":"MIpre","post":"MIpost"}; r={k:xp1.load_eeg(F,s,t) for k,t in ts.items() if f"derivatives/sub-{s}/eeg_pp/sub-{s}_task-{t}_eeg_pp.dat" in F}
    o={}
    for d in xp1.DERIVATION:
        for w in (1.0,2.0):
            for L in (50.,100.,200.,np.inf): o["lat",d,w,L]={k:xp1.eeg_laterality(*r[k],d,w,L) for k in r}
    for nm,kw in {"main":{},"trace":dict(trace=True),"8-30":dict(band=(8,30)),"2s":dict(win=2.0),"L50":dict(limit=50.),"L200":dict(limit=200.),"none":dict(limit=np.inf)}.items(): o["csp",nm]=xp1.csp_erd(r,**kw)
    ts=list(r); return s,o
if __name__=="__main__":
    t=time.time(); F=xp1.list_files()
    with P(4) as ex: R=dict(ex.map(one,[(s,F) for s in xp1.SUBJECTS]))
    print(time.time()-t); import pickle; pickle.dump(R,open("eeg.pkl","wb"))
    V=xp1.read_many(F,[p for p in F if p.endswith("_eeg.vmrk")]); import re
    st=lambda s,t:re.search(r"New Segment,,1,1,0,(\d{14})",V[f"sub-{s}/eeg/sub-{s}_task-{t}_eeg.vmrk"].decode("latin1"))[1]
    order={s:"".join(sorted("ABC",key=lambda c:st(s,xp1.COND[c]))) for s in R}; print(order)
    f=lambda r:f"{r['mean']:+.3f} sd{r['sd']:.2f} t({r['n']-1})={r['t']:.2f} p={r['p']:.4f}"
    def tab(k,g):
        d=pd.DataFrame({c:{s:g(R[s][k],c) for s in R} for c in ["A","B","C","pre","post"]})
        for i in range(3): d[f"NF{i+1}"]=[d.loc[s,order[s][i]] for s in d.index]
        return d
    gl=lambda x,c:x[c][0] if c in x else np.nan; gc=lambda x,c:x[0].get(c,np.nan)
    K=[k for k in R["xp101"]]
    for k in K:
        for ex in (["xp101","xp104"] if k in [("lat","pair",1.0,100.),("csp","main")] else ["xp101"]):
            d=tab(k,gl if k[0]=="lat" else gc).drop(ex); print("\n",k,ex)
            if k[0]=="lat": print("dropped",np.round(np.mean([R[s][k][c][1] for s in d.index for c in "ABC"]),3)); 
            else: print({s:(R[s][k][1]["filter"],round(R[s][k][1]["lambda_max"],2),round(R[s][k][1]["1/lambda_min"],2),round(R[s][k][1]["dropped"],2)) for s in d.index})
            if k in [("lat","pair",1.0,100.),("csp","main")]: print(d.round(3))
            cols=["A","B","C","NF1","NF2","NF3"]+(["pre","post"] if k[0]=="csp" else []); print("  ".join(c+": "+f(xp1.one_sample(d[c])) for c in cols))
            prs=[("NF1","NF2"),("NF2","NF3"),("NF1","NF3"),("A","B"),("B","C"),("A","C")]+([(x,y) for x in cols[:6] for y in ("pre","post")] if k[0]=="csp" else [])
            print(" | ".join(f"{a}-{b} {f(xp1.paired(d[a],d[b]))}" for a,b in prs))
E
sleep 1; e/bin/python -W ignore -I e2.py $OLDPWD/entries/perronnet-2017 2>&1; date -u
```

```
{'xp101': 'BAC', 'xp102': 'ACB', 'xp103': 'BAC', 'xp104': 'BCA', 'xp105': 'CBA', 'xp106': 'CAB', 'xp107': 'ABC', 'xp108': 'ABC', 'xp109': 'BCA', 'xp110': 'CBA'}
main
           A      B      C    pre   post    NF1    NF2    NF3
xp102    NaN -0.042 -0.180 -0.184 -0.002    NaN -0.180 -0.042
xp103  0.268  0.384  0.154  0.273  0.080  0.384  0.268  0.154
xp104  0.199  0.297  0.175    NaN    NaN  0.297  0.175  0.199
xp105  0.350  0.161  0.198  0.098  0.548  0.198  0.161  0.350
xp106 -0.021 -0.039 -0.026  0.000 -0.115 -0.026 -0.021 -0.039
xp107  0.480  0.552  0.755  0.113  0.401  0.480  0.552  0.755
xp108  0.155 -0.001 -0.215  0.046 -0.208  0.155 -0.001 -0.215
xp109  0.275  0.250  0.231  0.263 -0.047  0.250  0.231  0.275
xp110  0.903  0.301  0.779  0.324  0.415  0.779  0.301  0.903
{'A': np.float64(0.172), 'B': np.float64(0.168), 'C': np.float64(0.169)} {'A': np.float64(-0.154), 'B': np.float64(-0.039), 'C': np.float64(-0.039)}
   A +0.326 sd0.27 t(7)=3.35 p=0.0122
   B +0.207 sd0.21 t(8)=3.03 p=0.0164
   C +0.208 sd0.36 t(8)=1.75 p=0.1179
   NF1 +0.315 sd0.24 t(7)=3.69 p=0.0078
   NF2 +0.165 sd0.21 t(8)=2.32 p=0.0490
   NF3 +0.260 sd0.37 t(8)=2.12 p=0.0673
   pre +0.117 sd0.17 t(7)=1.96 p=0.0904
[... 264 more lines not kept]
```

```
{('a', 'M1', 'L'): 3526, ('a', 'M1', 'R'): 3381, ('a', 'SMA', 'L'): 2147, ('a', 'SMA', 'R'): 2371, ('a', 'IFG', 'L'): 1038, ('a', 'IFG', 'R'): 1399, ('a', 'IPL', 'L'): 2447, ('a', 'IPL', 'R'): 1345, ('a', 'insula', 'L'): 1858, ('a', 'insula', 'R'): 1770, ('a', 'SMG', 'L'): 1256, ('a', 'SMG', 'R'): 1974, ('a', 'STG', 'L'): 2296, ('a', 'STG', 'R'): 3141, ('a', 'MTG', 'L'): 4942, ('a', 'MTG', 'R'): 4409, ('a', 'visual', 'L'): 11456, ('a', 'visual', 'R'): 10085, ('a', 'postcentral', 'L'): 3892, ('a', 'postcentral', 'R'): 3823, ('a', 'cerebellum', 'L'): 10937, ('a', 'cerebellum', 'R'): 11438, ('a', 'PMC', 'L'): 4911, ('a', 'PMC', 'R'): 5337, ('b', 'M1', 'L'): 494, ('b', 'M1', 'R'): 503, ('b', 'IFG', 'L'): 200, ('b', 'IFG', 'R'): 192, ('b', 'IPL', 'L'): 1408, ('b', 'IPL', 'R'): 1429, ('b', 'insula', 'L'): 700, ('b', 'insula', 'R'): 725, ('b', 'SMG', 'L'): 266, ('b', 'SMG', 'R'): 275, ('b', 'STG', 'L'): 171, ('b', 'STG', 'R'): 165, ('b', 'MTG', 'L'): 551, ('b', 'MTG', 'R'): 567, ('b', 'visual', 'L'): 1647, ('b', 'visual', 'R'): 1690, ('b', 'postcentral', 'L'): 429, ('b', 'postcentral', 'R'): 440, ('b', 'PMC', 'L'): 1662, ('b', 'PMC', 'R'): 1717, ('b', 'SMA', 'L'): 853, ('b', 'SMA', 'R'): 810, ('b', 'cerebellum', 'L'): 10937, ('b', 'cerebellum', 'R'): 11438}

## xp101 motorloc n 9 mask 167811 fwhm [6.6 6.3 6.4] u 14.18 rft 16.31 max 14.0 12.95
t vox 0 ncl 0 {'a': '', 'b': ''}
t clu 3856 ncl 7 {'a': 'M1L557 IFGL98 IPLL12 insulaL229 SMGL173 SMGR39 STGL14 visualR21 postcentralL518 postcentralR59 cerebellumL179 cerebellumR551 PMCL558', 'b': 'M1L159 M1R6 IFGL43 IPLL69 SMGL50 SMGR3 STGL2 postcentralL137 postcentralR12 PMCL91 PMCR1 cerebellumL179 cerebellumR551'}
mfx vox 0 ncl 0 {'a': '', 'b': ''}
mfx clu 3305 ncl 7 {'a': 'M1L540 IFGL75 IPLL9 insulaL168 SMGL152 SMGR46 STGL13 visualR18 postcentralL516 postcentralR58 cerebellumL190 cerebellumR460 PMCL541', 'b': 'M1L159 M1R5 IFGL30 IPLL64 SMGL49 SMGR2 STGL2 postcentralL134 postcentralR10 PMCL85 PMCR1 cerebellumL190 cerebellumR460'}


[... 42 more lines not kept]
```

```
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
    return [fn(*args) for args in chunk]
            ^^^^^^^^^
  File "/tmp/claude-1001/v/e2.py", line 10, in one
    for nm,kw in {"main":{},"trace":dict(trace=True),"8-30":dict(band=(8,30)),"2s":dict(win=2.0),"L50":dict(limit=50.),"L200":dict(limit=200.),"none":dict(limit=np.inf)}.items(): o["csp",nm]=xp1.csp_erd(r,**kw)
                                                                                                                                                                                               ^^^^^^^^^^^^^^^^^^^
  File "entries/perronnet-2017/xp1.py", line 654, in csp_erd
    s = segments(x, np.maximum(o, 0), 0, 20)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/perronnet-2017/xp1.py", line 614, in segments
    return np.stack([np.stack([x[:, int(o + a * FS):int(o + a * FS) + n] for a in starts]) for o in onsets])
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/e/lib/python3.12/site-packages/numpy/_core/shape_base.py", line 456, in stack
    raise ValueError('all input arrays must have the same shape')
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/perronnet-2017; python - <<'E'
s=open("xp1.py").read()
a=s.index("def segments("); b=s.index("DERIVATION =")
s=s[:a]+'''def segments(x, onsets, first, last, win=1.0, step=1.0):
    """Windows of `win` s inside [first, last] s of each block: blocks x windows x channels x samples.
    Windows outside the recording are NaN and fail every amplitude limit (the blocks last a little over
    20 s, so the last second or two of the last block is cut in some files)."""
    starts = np.arange(first, last - win + 1e-9, step)
    n = int(win * FS)
    out = np.full((len(onsets), len(starts), len(x), n), np.nan)
    for i, o in enumerate(onsets):
        for j, a in enumerate(starts):
            k = int(o + a * FS)
            if 0 <= k and k + n <= x.shape[1]:
                out[i, j] = x[:, k:k + n]
    return out


'''+s[b:]
s=s.replace("segments(x, onsets - 20 * FS, 1, 19","segments(x, np.maximum(onsets - 20 * FS, 0), 1, 19")
open("xp1.py","w").write(s)
E
cd $TMPDIR/v; time e/bin/python -W ignore -I e2.py $OLDPWD/entries/perronnet-2017 2>&1; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/v/e2.py", line 1, in <module>
    import sys,os,time; os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.path.insert(0,sys.argv[1]); import xp1,numpy as np,pandas as pd
                                                                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'xp1'

real	0m0.013s
user	0m0.011s
sys	0m0.002s
Thu Dec 31 04:09:30 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
E=$PWD/entries/perronnet-2017; cd $TMPDIR/v; time e/bin/python -W ignore -I e2.py $E 2>&1; date -u
```

```
31.65683078765869
{'xp101': 'BAC', 'xp102': 'ACB', 'xp103': 'BAC', 'xp104': 'BCA', 'xp105': 'CBA', 'xp106': 'CAB', 'xp107': 'ABC', 'xp108': 'ABC', 'xp109': 'BCA', 'xp110': 'CBA'}

 ('lat', 'pair', 1.0, 50.0) xp101
dropped 0.003
A: +0.037 sd0.10 t(8)=1.11 p=0.2975  B: +0.025 sd0.06 t(8)=1.31 p=0.2266  C: +0.055 sd0.10 t(8)=1.58 p=0.1537  NF1: +0.018 sd0.10 t(8)=0.52 p=0.6172  NF2: +0.048 sd0.08 t(8)=1.85 p=0.1014  NF3: +0.050 sd0.08 t(8)=1.82 p=0.1062
NF1-NF2 -0.030 sd0.05 t(8)=-1.64 p=0.1390 | NF2-NF3 -0.002 sd0.03 t(8)=-0.20 p=0.8494 | NF1-NF3 -0.032 sd0.08 t(8)=-1.20 p=0.2630 | A-B +0.012 sd0.07 t(8)=0.52 p=0.6154 | B-C -0.030 sd0.06 t(8)=-1.38 p=0.2039 | A-C -0.018 sd0.04 t(8)=-1.20 p=0.2646

 ('lat', 'pair', 1.0, 100.0) xp101
dropped 0.0
           A      B      C    pre   post    NF1    NF2    NF3
xp102 -0.022  0.042  0.013  0.059  0.127 -0.022  0.013  0.042
xp103  0.086  0.043  0.116  0.031  0.004  0.043  0.086  0.116
xp104  0.111  0.058  0.072    NaN    NaN  0.058  0.072  0.111
xp105 -0.015 -0.005 -0.065  0.091  0.012 -0.065 -0.005 -0.015
xp106  0.177  0.134  0.261  0.121  0.009  0.261  0.177  0.134
xp107 -0.036  0.007  0.008 -0.027  0.032 -0.036  0.007  0.008
xp108 -0.101 -0.080 -0.063 -0.115 -0.035 -0.101 -0.080 -0.063
xp109  0.176  0.009  0.134    NaN    NaN  0.009  0.134  0.176
xp110 -0.027  0.020  0.014 -0.021 -0.010  0.014  0.020 -0.027
[... 193 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/5e7cc617773d3244c19172a1eb006a66/dataviz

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
E=$PWD/entries/perronnet-2017; cd $TMPDIR/v; cat > h.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import xp1,numpy as np,io,h5py
F=xp1.list_files(); names=xp1.load_eeg(F,"xp102","eegNF")[1]; print(len(names),names[:6])
for s in ["xp102","xp107"]:
    b=xp1.read(F,f"derivatives/sub-{s}/NF_eeg/d_sub-{s}_task-eegNF_NFeeg_scores.mat"); h=h5py.File(io.BytesIO(b))["NF_eeg"]
    w=h["method/lapC3_filter"][()].ravel(); print({names[i]:w[i] for i in np.nonzero(w)[0]}); x=h["nf_laterality"][()].ravel(); print(np.isnan(x).sum(), [np.isnan(x[80*k:80*k+80]).sum() for k in range(20)])
    b=xp1.read(F,f"derivatives/sub-{s}/NF_bold/d_sub-{s}_task-eegNF_NFbold_scores.mat"); h=h5py.File(io.BytesIO(b))["NF_bold"]; print(np.isnan(h["nf_laterality"][()]).sum())
a=np.loadtxt(xp1.read(F,"derivatives/sub-xp106/head_motion/d_sub-xp106_task-MIpost_headmotion.tsv").decode().splitlines()[1:])
print(a.shape,np.abs(np.diff(a,axis=0)).sum(1)[48:62].round(2))
E
e/bin/python -I h.py $E; cd $OLDPWD; sed -n 200,520p tools/entry.py | grep -n "error(" ; python - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json")); print(json.dumps(s["properties"]["findings"])[:2500]); print(json.dumps(s["properties"]["outcomes"])[:2500]); print(json.dumps(s["properties"]["provenance"])[:1800]); print(s["required"], list(s["properties"])); print(json.dumps(s["properties"]["date"]))
E
ls questions summaries | head; git status --short | head
```

```
64 ['Fp1', 'Fp2', 'F3', 'F4', 'C3', 'C4']
{'C3': np.float64(8.0), 'FC1': np.float64(-1.0), 'CP1': np.float64(-1.0), 'FC5': np.float64(-1.0), 'CP5': np.float64(-1.0), 'C1': np.float64(-1.0), 'FC3': np.float64(-1.0), 'CP3': np.float64(-1.0), 'C5': np.float64(-1.0)}
16 [np.int64(8), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(8)]
0
{'C3': np.float64(8.0), 'FC1': np.float64(-1.0), 'CP1': np.float64(-1.0), 'FC5': np.float64(-1.0), 'CP5': np.float64(-1.0), 'C1': np.float64(-1.0), 'FC3': np.float64(-1.0), 'CP3': np.float64(-1.0), 'C5': np.float64(-1.0)}
16 [np.int64(8), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(8)]
0
(106, 6) [0.13 0.06 0.06 0.06 0.09 0.11 0.07 0.11 0.11 0.14 0.21 0.15 0.17 0.17]
1:            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")
5:        report.error(rel, "no requirements.in")
7:        report.error(rel, "no requirements.lock.txt; run `tools/entry.py lock`")
11:            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
18:                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")
29:            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
32:                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
39:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
41:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/perronnet-2017/xp1.py <<'E'


# --- group maps -------------------------------------------------------------------------------------

def group_map(R, task, exclude, model="t", coarse=False, only=None):
    """Second-level TASK > REST map. `model` is "t" (one-sample t-test on the contrast images), "mfx"
    (mixed effects with the first-level variances) or "ffx" (fixed effects, outside the paper's
    description, for scale). `coarse` averages pairs of slices, giving the acquired 2 x 2 x 4 mm. Returns
    maps of the voxels that survive at voxel level (k > 10) and at cluster level (p < 0.001 uncorrected,
    SPM's usual height, then cluster p < 0.05 FWE)."""
    S = [s for s in R if s != exclude and task in R[s]["con"] and (only is None or s in only)]
    half = (lambda x: x[:, :, :x.shape[2] // 2 * 2].reshape(*x.shape[:2], -1, 2).mean(-1)) if coarse else (lambda x: x)
    tpl = template()[0]
    m = np.all([half(R[s]["mask"].astype(float)) == 1 for s in S], 0) & (half(tpl) > 0.05)
    b = np.array([half(R[s]["con"][task])[m] for s in S])
    v = np.array([np.maximum(half(R[s]["var"][task])[m], 1e-6) for s in S])
    n, df = len(S), len(S) - 1
    r = b - b.mean(0)
    rpv, fw = resels_per_voxel(r / np.sqrt((r ** 2).sum(0)), m)
    rc = resel_counts(m, rpv)
    if model == "t":
        t = b.mean(0) / b.std(0, ddof=1) * np.sqrt(n)
    elif model == "mfx":
        t = mixed_effects_t(b, v)
    else:
        t, df = b.sum(0) / np.sqrt(v.sum(0)), 150 * n
    T = np.zeros(m.shape)
    T[m] = t
    u, rft = fwe_height(rc, df, m.sum())
    keep, sizes, _, _ = clusters(T, u, 10)
    h = stats.t.isf(0.001, df)
    _, _, lab, size = clusters(T, h, 0)
    good = np.array([False] + [cluster_p(k, rc, df, h, rpv) < 0.05 for k in size[1:]])
    unc, usizes, _, _ = clusters(T, h, 10)
    return {"n": n, "t": T, "mask": m, "u": u, "rft": rft, "fwhm": fw, "max": float(t.max()), "above": int((T > u).sum()),
            "voxel": keep, "voxel_n": len(sizes), "cluster": good[lab], "cluster_n": int(good.sum()),
            "unc": unc, "unc_n": len(usizes)}


# --- a reference for the CSP measure ------------------------------------------------------------------

def csp_blocks(runs, limit=100.0):
    """Mean 8 to 12 Hz covariance of every rest and task block: {run: (blocks x 2 x 18 x 18)}."""
    out = {}
    for k, (d, names, on) in runs.items():
        raw = d[[names.index(c) for c in CSP_CHANNELS]].astype(float)
        x, y = bandpass(raw), bandpass(raw, 8, 12)
        both = []
        for o in (np.maximum(on - 20 * FS, 0), on):
            good = np.ptp(segments(x, o, 0, 20), -1).max(-1) <= limit
            c = segments(y, o, 0, 20)
            both.append([(lambda z: (z @ z.transpose(0, 2, 1)).mean(0) / FS)(c[i][good[i]]) if good[i].any()
                         else np.full((18, 18), np.nan) for i in range(len(o))])
        C = np.array(both).transpose(1, 0, 2, 3)
        out[k] = C[np.isfinite(C).all((1, 2, 3))]
    return out


def csp_from_blocks(B, rng=None):
    """The post-hoc measure from block covariances. With `rng`, rest and task are swapped at random within
    each pair of neighbouring blocks first, which leaves no true difference between them."""
    if rng is not None:
        B = {k: np.where(rng.random(len(C))[:, None, None, None] < 0.5, C, C[:, ::-1]) for k, C in B.items()}
    A = np.concatenate(list(B.values())).mean(0)
    lam, W = linalg.eigh(A[0], A[1])
    first = lam[-1] > 1 / lam[0]
    w = W[:, -1] if first else W[:, 0]
    out = {}
    for k, C in B.items():
        p = np.einsum("i,bkij,j->bk", w, C, w)
        out[k] = float((p[:, 0].mean() - p[:, 1].mean()) / p[:, 0].mean() * (1 if first else -1))
    return out
E
cd $TMPDIR/v; cat > chk.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1]); import xp1,numpy as np
F=xp1.list_files(); R={s:pickle.load(open(f"r_{s}.pkl","rb")) for s in xp1.SUBJECTS}
P={(s,t):f"derivatives/sub-{s}/NF_bold/d_sub-{s}_task-{t}_NFbold_scores.mat" for s in R for t in xp1.COND.values()}
B=xp1.read_many(F,list(P.values())); S={k:(xp1.load_mat73(B[p],"roimean_left").ravel(),xp1.load_mat73(B[p],"roimean_right").ravel()) for k,p in P.items()}
def z(x): x=x-np.polyval(np.polyfit(np.arange(len(x)),x,3),np.arange(len(x))); return (x-x.mean())/x.std()
ok=0
for (s,t),(l,r) in S.items():
    o={}
    for u in xp1.COND.values():
        if u in R[s]["shapes"]:
            for k in ["brain"]:
                y=R[s]["runs"][k,"raw",u]; 
                y2=(R[s]["runs"]["lat-left-pre","raw",u],R[s]["runs"]["lat-right-anat-pre","raw",u])
                for lag in range(0,8):
                    if lag+200<=len(y): o[u,lag]=np.mean([(z(a[lag:lag+200])*z(b)).mean() for a,b in zip(y2,(l,r))])
    b=max(o,key=o.get); print(s,t,"best",b,round(o[b],2),{u:round(max(v for (q,_),v in o.items() if q==u),2) for u in {q for q,_ in o}})
E
e/bin/python -W ignore -I chk.py $OLDPWD/entries/perronnet-2017; date -u
```

```
xp101 eegNF best ('eegNF', 0) 0.52 {'fmriNF': np.float64(0.27), 'eegfmriNF': np.float64(0.25), 'eegNF': np.float64(0.52)}
xp101 fmriNF best ('eegfmriNF', 2) 0.38 {'fmriNF': np.float64(0.37), 'eegfmriNF': np.float64(0.38), 'eegNF': np.float64(0.3)}
xp101 eegfmriNF best ('eegfmriNF', 0) 0.62 {'fmriNF': np.float64(0.31), 'eegfmriNF': np.float64(0.62), 'eegNF': np.float64(0.32)}
xp102 eegNF best ('fmriNF', 7) 0.13 {'fmriNF': np.float64(0.13), 'eegfmriNF': np.float64(-0.03)}
xp102 fmriNF best ('fmriNF', 0) 0.32 {'fmriNF': np.float64(0.32), 'eegfmriNF': np.float64(0.17)}
xp102 eegfmriNF best ('eegfmriNF', 0) 0.38 {'fmriNF': np.float64(0.15), 'eegfmriNF': np.float64(0.38)}
xp103 eegNF best ('eegNF', 0) 0.6 {'fmriNF': np.float64(0.23), 'eegfmriNF': np.float64(0.22), 'eegNF': np.float64(0.6)}
xp103 fmriNF best ('fmriNF', 0) 0.44 {'fmriNF': np.float64(0.44), 'eegfmriNF': np.float64(0.27), 'eegNF': np.float64(0.07)}
xp103 eegfmriNF best ('eegfmriNF', 0) 0.6 {'fmriNF': np.float64(0.1), 'eegfmriNF': np.float64(0.6), 'eegNF': np.float64(0.14)}
xp104 eegNF best ('eegNF', 5) 0.23 {'fmriNF': np.float64(0.01), 'eegfmriNF': np.float64(0.15), 'eegNF': np.float64(0.23)}
xp104 fmriNF best ('fmriNF', 0) 0.5 {'fmriNF': np.float64(0.5), 'eegfmriNF': np.float64(0.1), 'eegNF': np.float64(0.14)}
xp104 eegfmriNF best ('eegfmriNF', 0) 0.21 {'fmriNF': np.float64(0.09), 'eegfmriNF': np.float64(0.21), 'eegNF': np.float64(0.19)}
xp105 eegNF best ('eegNF', 5) 0.25 {'fmriNF': np.float64(0.13), 'eegfmriNF': np.float64(0.07), 'eegNF': np.float64(0.25)}
xp105 fmriNF best ('eegNF', 7) 0.36 {'fmriNF': np.float64(0.13), 'eegfmriNF': np.float64(0.17), 'eegNF': np.float64(0.36)}
xp105 eegfmriNF best ('eegNF', 7) 0.28 {'fmriNF': np.float64(0.1), 'eegfmriNF': np.float64(0.17), 'eegNF': np.float64(0.28)}
xp106 eegNF best ('eegNF', 0) 0.28 {'fmriNF': np.float64(0.07), 'eegfmriNF': np.float64(0.17), 'eegNF': np.float64(0.28)}
xp106 fmriNF best ('fmriNF', 0) 0.32 {'fmriNF': np.float64(0.32), 'eegfmriNF': np.float64
[... 15 more lines not kept]
```

**Agent**

The stored BOLD scores match the runs they are labelled with, and they start at volume 0, although the README says to discard two volumes. I'll add that timing as a variant and write the notebook.

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'PYEOF'
import nbformat as nbf, sys, yaml, os
C=[]
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip("\n")); 
    if tags: c.metadata["tags"]=list(tags)
    C.append(c)
claims={c["id"]:c for c in yaml.safe_load(open("claims/perronnet-2017.yaml"))["claims"]}
try: RES=yaml.safe_load(open(os.environ["TMPDIR"]+"/results.yaml"))
except FileNotFoundError: RES={}
def quote(*ids):
    for i in ids: md(f"### {i}\n\n> {' '.join(claims[i]['quote'].split()) if 'quote' in claims[i] else '(no sentence states it) '+' '.join(claims[i]['inferred'].split())}\n\n{' '.join(claims[i]['statement'].split())} ({' '.join(claims[i]['source'].split())})")
def res(i): md(RES.get(i,"**Result: pending.**"))
exec(open(os.environ["TMPDIR"]+"/cells.py").read())
nb=nbf.v4.new_notebook(cells=C); nb.metadata["kernelspec"]={"display_name":"Python 3","language":"python","name":"python3"}
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
nbf.write(nb,"entries/perronnet-2017/reproduce_perronnet_2017.ipynb")
PYEOF
cat > $TMPDIR/cells.py <<'PYEOF'
Q=["questionnaire-one-task","questionnaire-fmri-easier","questionnaire-equal-attention","questionnaire-fmri-update-slow"]
md(f"""# Reproducing Perronnet et al. (2017) from OpenNeuro ds002336

**Paper.** Perronnet L, Lecuyer A, Mano M, Bannier E, Lotte F, Clerc M, Barillot C (2017). Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task. *Frontiers in Human Neuroscience* 11:193. [doi:10.3389/fnhum.2017.00193](https://doi.org/10.3389/fnhum.2017.00193). The claims file was written from the version of record in PubMed Central (PMC5397479).

**Dataset.** [OPENNEURO:ds002336](https://openneuro.org/datasets/ds002336/versions/2.0.2), snapshot 2.0.2, [doi:10.18112/openneuro.ds002336.v2.0.2](https://doi.org/10.18112/openneuro.ds002336.v2.0.2). The paper cites no dataset, so the most recent published snapshot is used. The authors deposited it for this paper and a later data descriptor. The `id` (checksum) of each file read is printed in the data check.

**Method.** The paper's fMRI software (AutoMRI, a proprietary wrapper of SPM8) cannot be run here. `xp1.py` writes the same steps in Python and says where each parameter comes from. The EEG analysis starts from the authors' own corrected EEG in `derivatives/`. Where the paper leaves a detail open, every reading named in the claims file is run by changing one detail at a time from the main analysis. The outcome is the main analysis's, and it is marked as resting on an assumption when a reading disagrees.

**Seeds.** The only random draws are the label shuffles that give the common spatial pattern (CSP) measure a reference. Their seed is taken from the claim. ANTs registration runs with a fixed seed.

| Claim | Status |
|---|---|
""" + "\n".join(f"| {i} | {'blocked: data missing' if i in Q else 'tested'} |" for i in claims))
code('''
import os
for k in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[k] = "1"          # four participants are processed at once
import json, re, time, warnings, zlib
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import xp1
warnings.filterwarnings("ignore")
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200, "display.max_colwidth", 120)
started = time.time()
COND, SUBJECTS = xp1.COND, xp1.SUBJECTS
RUNS = {**COND, "pre": "MIpre", "post": "MIpost"}
files = xp1.list_files()
vmrk = xp1.read_many(files, [p for p in files if p.endswith("_eeg.vmrk")])
side = xp1.read_many(files, [p for p in files if p.startswith("sub-") and p.endswith("_bold.json")])
key = lambda p: (re.search(r"sub-(xp\\d+)", p)[1], re.search(r"task-([A-Za-z]+)_", p)[1])
marks = {key(p): xp1.task_onsets(b) for p, b in vmrk.items()}
print(f"{xp1.DATASET} {xp1.TAG}: {len(files)} files, {sum(f['size'] for f in files.values())/1e9:.1f} GB")
''')
md("""## Data check

First what is in the snapshot, then the run order, the block timing, and the participants.""")
code('''
tasks = ["motorloc", "MIpre", *COND.values(), "MIpost"]
inv = pd.DataFrame({(kind, t): {s: path.format(s=s, t=t) in files for s in SUBJECTS}
                    for kind, path in [("bold", "sub-{s}/func/sub-{s}_task-{t}_bold.nii.gz"),
                                       ("eeg_pp", "derivatives/sub-{s}/eeg_pp/sub-{s}_task-{t}_eeg_pp.dat")] for t in tasks})
print("Files present (1) or absent (0):")
print(inv.astype(int).to_string())
people = pd.read_csv(files["participants.tsv"]["urls"][0], sep="\\t")
print(f"\\nParticipants: {len(people)}, age {people.age.mean():.1f} (SD {people.age.std():.1f}), {(people.sex == 'F').sum()} female. Paper: 10, 28 (SD 5.7), 2 female.")

# Run order, from the scanner's acquisition times and from the EEG recordings' own clock
def bold_time(s, t):
    return json.loads(side[f"sub-{s}/func/sub-{s}_task-{t}_bold.json"])["AcquisitionTime"] if f"sub-{s}/func/sub-{s}_task-{t}_bold.json" in side else ""
eeg_time = lambda s, t: re.search(r"New Segment,,1,1,0,(\\d{14})", vmrk[f"sub-{s}/eeg/sub-{s}_task-{t}_eeg.vmrk"].decode("latin1"))[1]
hms = lambda x: ":".join(f"{float(p):02.0f}" for p in x.split(":")) if x else ""
order = {s: "".join(sorted("ABC", key=lambda c: eeg_time(s, COND[c]))) for s in SUBJECTS}
rows = []
for s in SUBJECTS:
    have = [c for c in "ABC" if bold_time(s, COND[c])]
    by_bold = "".join(sorted(have, key=lambda c: hms(bold_time(s, COND[c]))))
    rows.append({"participant": s, "order (EEG clock)": order[s], "order (scanner)": by_bold, "agree": by_bold == "".join(c for c in order[s] if c in have)})
print("\\nOrder of the NF runs (A EEG-NF, B fMRI-NF, C EEG-fMRI-NF):")
print(pd.DataFrame(rows).to_string(index=False))
used = [p for p in files if p.endswith(("_bold.nii.gz", "_bold.json", "_T1w.nii.gz", "_eeg.vmrk", "_eeg_pp.dat", "_eeg_pp.vhdr", "_eeg_pp.vmrk", "headmotion.tsv", "scores.mat")) or p == "participants.tsv"]
print(f"\\nFiles read ({len(used)}) and their ids:")
for p in sorted(used):
    print(" ", p.split("/")[-1], files[p]["id"].split("--")[-1][:32])
''',"sanity")
md("""The demographics match the paper. The two participants without MI_pre and MI_post are xp101 and xp104, and the one without EEG for those runs is xp109, as the paper describes. The order of the NF runs is not written anywhere in the dataset, but the scanner's and the EEG's clocks give the same order for every participant.

One BOLD run is absent that the paper used: EEG-NF of xp102. That was also xp102's first NF run. Every fMRI test that involves condition A or NF1 therefore has one participant fewer than the paper's.""")
code('''
# EEG-NF BOLD of sub-xp102 in every published snapshot, and the derivatives that show the run was made
for tag in ["1.0.0", "1.0.1", "1.0.2", "2.0.0", "2.0.1", "2.0.2"]:
    f = xp1.list_files(tag)
    print(tag, "BOLD runs", sum(p.endswith("_bold.nii.gz") for p in f), "| xp102 eegNF BOLD present:", xp1.bold_path("xp102", "eegNF") in f)
print("Other files of that run in 2.0.2:", [p.split("/")[-1] for p in files if "sub-xp102_task-eegNF" in p])
''',"finding-missing-bold")
md("""Next, the blocks' timing against the scans. The first scanner trigger (R128) in each raw EEG recording marks the first volume. The events tables give 2 s as the onset of the first rest block in every run.""")
code('''
rows = []
for (s, t), m in marks.items():
    rows.append({"task": t, "participant": s, "first rest onset": m["task"][0] - 20, "last task onset": m["task"][-1],
                 "nominal last": 2 + 20 + 40 * (len(m["task"]) - 1), "task blocks": len(m["task"]), "triggers": m["triggers"]})
timing = pd.DataFrame(rows)
print("Start of the first rest block after the first scanner trigger, s (events.tsv says 2.0 in every task):")
print(timing.groupby("task")["first rest onset"].describe()[["count", "min", "50%", "max"]].round(2).to_string())
print("\\nDrift: last task onset from the markers minus the events table's, s:")
print((timing["last task onset"] - timing["nominal last"]).groupby(timing.task).agg(["min", "median", "max"]).round(2).to_string())
print("\\nTask blocks per run:", timing.groupby("task")["task blocks"].unique().to_dict())
print(pd.read_csv(files["task-eegNF_events.tsv"]["urls"][0], sep="\\t").head(2).to_string(index=False))
''',"finding-block-onsets")
md("""In the localizer and the EEG-NF runs the first rest block starts with the first volume, and in the other runs 2.6 to 3.3 s after it. The events tables' 2 s fits neither. Blocks also last slightly over 20 s. The analysis takes each block's onset from the EEG markers. Two other timings are shown as variants for every fMRI claim: the events tables', and blocks counted from volume 0, which the stored BOLD scores turn out to use (below). xp109 has no EEG for MI_pre and MI_post, so the other participants' median onsets are used there.

Now the fMRI pipeline runs for all ten participants.""")
code('''
def onsets(s, t, timing="markers"):
    """Task block onsets in s after the first volume starts."""
    k = np.arange(xp1.NBLOCK[t])
    if timing == "events":
        return 22.0 + 40 * k
    if timing == "volume 0":
        return 20.0 + 40 * k
    return marks[s, t]["task"] if (s, t) in marks else np.median([marks[q, t]["task"] for q in SUBJECTS if (q, t) in marks], 0)
''')
code('''
small = {p: files[p] for p in files if p.endswith(("_bold.nii.gz", "_bold.json", "_T1w.nii.gz"))}
jobs = [(s, {t: onsets(s, t) for t in tasks if xp1.bold_path(s, t) in files}, small) for s in SUBJECTS]
with ProcessPoolExecutor(4, mp_context=get_context("spawn"), max_tasks_per_child=1) as ex:
    R = {r["subject"]: r for r in ex.map(xp1.process_subject, jobs)}
print(f"fMRI of {len(R)} participants in {(time.time() - started) / 60:.0f} min")
''',"fmri-run")
code('''
vols = pd.DataFrame({s: {t: R[s]["shapes"][t][3] for t in R[s]["shapes"]} for s in SUBJECTS}).T[tasks]
print("Volumes per run (paper: 160, 100, 200, 200, 200, 100 plus a few):")
print(vols.astype("Int64").to_string())
head = {(s, t): np.loadtxt(xp1.read(files, f"derivatives/sub-{s}/head_motion/d_sub-{s}_task-{t}_headmotion.tsv").decode().splitlines()[1:])
        for s in SUBJECTS for t in tasks if f"derivatives/sub-{s}/head_motion/d_sub-{s}_task-{t}_headmotion.tsv" in files}
def fd(p):
    d = np.abs(np.diff(p, axis=0))
    return d[:, :3].sum(1) + 50 * d[:, 3:].sum(1)
print("\\nMean framewise displacement (mm), stored parameters | this realignment:")
print(pd.DataFrame({s: {t: f"{fd(head[s, t]).mean():.2f} | {fd(R[s]['motion'][t]).mean():.2f}" if t in R[s]["motion"] else f"{fd(head[s, t]).mean():.2f} | " for t in tasks if (s, t) in head} for s in SUBJECTS}).T.reindex(columns=tasks).to_string())
nf = {s: np.mean([fd(R[s]["motion"][t]).mean() for t in COND.values() if t in R[s]["motion"]]) for s in ("xp101", "xp104")}
print("\\nNF runs, the two candidates for exclusion:", {k: round(v, 3) for k, v in nf.items()})
rot = [np.corrcoef(R[s]["motion"][t][:, 4], head[s, t][:, 4])[0, 1] for s in R for t in R[s]["motion"] if len(head[s, t]) == len(R[s]["motion"][t])]
print(f"Correlation of the second rotation with the stored one over {len(rot)} runs: median {np.median(np.abs(rot)):.3f}, lowest {np.min(np.abs(rot)):.2f}")
print("\\nIndividual localizer (left M1 peak) and concatenated imagery GLM:")
print(pd.DataFrame({s: {"MLOC t": R[s]["roi"]["lat-pre"]["t"], "left M1 peak (MNI)": R[s]["roi"]["lat-pre"]["left"], "mirror, grid": R[s]["roi"]["lat-pre"]["right_grid"],
      "mirror, anatomy": R[s]["roi"]["lat-pre"]["right_anat"], "imagery t": R[s]["roi"]["post-pre"]["t"], "threshold": R[s]["concat"]["threshold"],
      "above": R[s]["roi"]["post-pre"]["above"], "peak (MNI)": R[s]["roi"]["post-pre"]["mni"], "ROI voxels in brain (L, R, post)": [R[s]["roi"]["size"][k] for k in ("lat-left-pre", "lat-right-grid-pre", "post-pre")]} for s in R}).T.round(1).to_string())
''',"sanity")
md("""xp101 moved about twice as much as xp104 in the NF runs, so reading (a) of the exclusion leaves out xp101 and reading (b) xp104. Every participant's imagery peak in the left precentral gyrus is above the individual FWE threshold, so the fallback for a participant without one is not needed. This realignment follows the stored motion parameters closely.""")
code('''
# MI_post of sub-xp106: volumes in the image, triggers in the EEG, blocks marked in the EEG, rows of stored motion
s = "xp106"
print("BOLD volumes:", R[s]["shapes"]["MIpost"][3], "| scanner triggers in the EEG:", marks[s, "MIpost"]["triggers"], "| task blocks marked:", len(marks[s, "MIpost"]["task"]),
      "| rows in the stored motion file:", len(head[s, "MIpost"]), "| other participants' volumes:", sorted({R[q]["shapes"]["MIpost"][3] for q in R if q != s and "MIpost" in R[q]["shapes"]}))
''',"finding-short-mipost")
code('''
a, b = (f"derivatives/sub-xp101/head_motion/d_sub-xp101_task-{t}_headmotion.tsv" for t in ("MIpre", "motorloc"))
print("xp101 MIpre and motorloc motion files have the same checksum:", files[a]["id"] == files[b]["id"], "| MIpre BOLD exists:", xp1.bold_path("xp101", "MIpre") in files)
''',"finding-motion-copy")
md("""Two checks tie the BOLD images to the blocks and to their labels. The first shifts the model of the localizer in time and looks for the best fit in left M1. The second compares the stored BOLD score series with the images: each should match the run it is named after.""")
code('''
shifts = np.arange(-4, 4.5, 0.5)
def fit(y, on):
    X = xp1.design(on, len(y))
    e, v, _, _ = xp1.glm([y[:, None].astype(float)], [np.delete(X, [1, 2], 1)])
    return float((e / np.sqrt(v))[0])
best = {t: np.array([[fit(R[s]["runs"]["lat-left-pre" if t == "motorloc" else "post-pre", "smooth", t], onsets(s, t) + d) for d in shifts] for s in R if t in R[s]["shapes"]]) for t in tasks}
for t, m in best.items():
    print(f"{t:10s} best shift from the marker timing: group {shifts[m.mean(0).argmax()]:+.1f} s, participants {np.sort(shifts[m.argmax(1)])}")

mats = {(s, t): f"derivatives/sub-{s}/NF_bold/d_sub-{s}_task-{t}_NFbold_scores.mat" for s in SUBJECTS for t in COND.values()}
blobs = xp1.read_many(files, list(mats.values()))
stored = {k: {f: xp1.load_mat73(blobs[p], f).ravel() for f in ("roimean_left", "roimean_right", "nf_laterality")} for k, p in mats.items()}
masks = {k: {h: xp1.load_mat73(blobs[p], f"method/roimask_{h}") for h in ("left", "right")} for k, p in mats.items()}
def z(x):
    i = np.arange(len(x))
    x = x - np.polyval(np.polyfit(i, x, 3), i)
    return (x - x.mean()) / x.std()
rows = []
for (s, t), m in stored.items():
    o = {}
    for u in COND.values():
        if u in R[s]["shapes"]:
            l, r = (R[s]["runs"][k, "raw", u] for k in ("lat-left-pre", "lat-right-anat-pre"))
            for lag in range(6):
                if lag + 200 <= len(l):
                    o[u, lag] = ((z(l[lag:lag + 200]) * z(m["roimean_left"])).mean() + (z(r[lag:lag + 200]) * z(m["roimean_right"])).mean()) / 2
    (u, lag), c = max(o.items(), key=lambda q: q[1])
    rows.append({"participant": s, "scores named": t, "best matching BOLD run": u, "first volume": lag, "r": round(c, 2), "BOLD deposited": t in R[s]["shapes"]})
match = pd.DataFrame(rows)
has = match[match["BOLD deposited"]]
same = has["scores named"] == has["best matching BOLD run"]
print(f"\\nStored scores whose best match is the BOLD run of the same name: {same.sum()} of {len(has)}; of these, starting at volume 0: {(has[same]['first volume'] == 0).sum()}")
print(match[match["scores named"] != match["best matching BOLD run"]].to_string(index=False))
''',"sanity")
md("""The localizer's response is best explained by the marker timing (group shift given above); the events tables would put it 2 s later. The left M1 region was itself chosen with the marker timing, so this supports the timing and does not prove it. Single imagery runs constrain it only loosely.

Most stored score series match the BOLD run of the same name best, although their regions differ from those used here. The labels of the conditions are therefore consistent with the data. The stored series of 200 values start at volume 0, while the README says to discard the first two volumes.""")
code('''
# The regions behind the stored BOLD scores: centre of the left region in each NF run (array order z, y, x; 2 x 2 x 4 mm)
cen = {k: np.array([i.mean() for i in np.nonzero(m["left"])])[::-1] * [2, 2, 4] for k, m in masks.items()}
move = pd.DataFrame({s: {f"{a}-{b}": np.linalg.norm(cen[s, COND[a]] - cen[s, COND[b]]) for a, b in ("AB", "BC", "AC")} for s in SUBJECTS}).T
print("Distance (mm) between the left regions of two NF runs of the same participant:")
print(move.round(0).astype(int).to_string())
print("Participants whose left region moves by more than 10 mm between runs:", int((move.max(axis=1) > 10).sum()), "of", len(move))
w = xp1.load_mat73(xp1.read(files, "derivatives/sub-xp102/NF_eeg/d_sub-xp102_task-eegNF_NFeeg_scores.mat"), "method/lapC3_filter").ravel()
names = xp1.load_eeg(files, "xp102", "eegNF")[1]
print("\\nSpatial filter stored with the EEG scores:", {names[i]: float(w[i]) for i in np.nonzero(w)[0]})
''',"finding-stored-scores")
md("""The stored BOLD scores use regions found separately in each NF run, as the README says, and not the localizer region that the paper used for all runs. The stored EEG scores were computed with a Laplacian around C3, while the README says C1 and the paper a bipolar derivation around C1. Neither is the paper's index, so both appear below only as variants.""")
code('''
def eeg_job(s):
    runs = {k: xp1.load_eeg(files, s, t) for k, t in RUNS.items() if f"derivatives/sub-{s}/eeg_pp/sub-{s}_task-{t}_eeg_pp.dat" in files}
    lat = {"main": {}, "side pair (C3-Cz)": {"derivation": "side"}, "C1, C2 alone": {"derivation": "mono"}, "2 s windows": {"win": 2.0},
           "limit 50": {"limit": 50.0}, "limit 200": {"limit": 200.0}, "no removal": {"limit": np.inf}}
    csp = {"main": {}, "CSP on 8-30 Hz": {"band": (8, 30)}, "2 s windows": {"win": 2.0}, "trace normalized": {"trace": True},
           "limit 50": {"limit": 50.0}, "limit 200": {"limit": 200.0}, "no removal": {"limit": np.inf}}
    return s, {"lat": {n: {k: xp1.eeg_laterality(*r, **kw) for k, r in runs.items()} for n, kw in lat.items()},
               "csp": {n: xp1.csp_erd(runs, **kw) for n, kw in csp.items()}, "blocks": xp1.csp_blocks(runs),
               "check": {k: (r[0].shape[1] / xp1.FS, len(r[2]), float(np.percentile(np.abs(r[0][:31]), 50)), r[2][0] / xp1.FS) for k, r in runs.items()}}
t0 = time.time()
E = dict(map(eeg_job, SUBJECTS))
print(f"EEG of {len(E)} participants in {time.time() - t0:.0f} s")
chk = pd.DataFrame([{"participant": s, "run": k, "seconds": v[0], "task blocks": v[1], "median |uV|": v[2], "first task s": v[3]} for s in E for k, v in E[s]["check"].items()])
print(chk.groupby("run").agg(["min", "max"]).drop(columns="participant").round(2).to_string())
bad = {d for p in files if p.endswith("eeg_pp.vmrk") for d in {x for _, x, _ in xp1.markers(xp1.read(files, p))}}
print("\\nMarker descriptions in the corrected EEG:", sorted(bad))
print("Mean fraction of NF segments removed at 100 uV peak to peak: laterality", round(np.mean([E[s]["lat"]["main"][c][1] for s in E for c in "ABC"]), 4), ", CSP", round(np.mean([E[s]["csp"]["main"][1]["dropped"] for s in E]), 3))
''',"sanity")
md("""The corrected EEG is in microvolts at 200 Hz, with the expected blocks. No marker flags bad segments, so reading (a) for the removal of motion segments does not exist and reading (b) is the main one: a segment is dropped when the 8 to 30 Hz signal exceeds 100 microvolt peak to peak in a channel the measure uses. The limit was set before any result was seen. It is an assumption, and 50, 200 and no limit are shown.""")
code('''
# --- tables of the measures (participants x runs) and the rules of the criteria ---
def with_order(d):
    for i in range(3):
        d[f"NF{i + 1}"] = [d.loc[s, order[s][i]] for s in d.index]
    return d
def fmri_table(fn, exclude):
    return with_order(pd.DataFrame({k: {s: fn(s, t) if t in R[s]["shapes"] else np.nan for s in SUBJECTS if s != exclude} for k, t in RUNS.items()}))
def lat(images="raw", mirror="grid", area="pre", avg3=False, timing="markers", exclude="xp101", part=0):
    return fmri_table(lambda s, t: xp1.laterality(R[s]["runs"][f"lat-left-{area}", images, t], R[s]["runs"][f"lat-right-{mirror}-{area}", images, t], onsets(s, t, timing), avg3)[part], exclude)
def post(images="raw", area="pre", timing="markers", exclude="xp101", zscore=False):
    d = fmri_table(lambda s, t: xp1.psc(R[s]["runs"][f"post-{area}", images, t], onsets(s, t, timing)), exclude)
    return with_order(xp1.zscore_rows(d[list(RUNS)])) if zscore else d
def eeg(kind, name="main", exclude="xp101", zscore=False):
    get = (lambda s, k: E[s]["lat"][name].get(k, (np.nan,))[0]) if kind == "lat" else (lambda s, k: E[s]["csp"][name][0].get(k, np.nan))
    d = pd.DataFrame({k: {s: get(s, k) for s in SUBJECTS if s != exclude} for k in RUNS})
    return with_order(xp1.zscore_rows(d) if zscore else d)

LAT = {"main": {}, "xp104 excluded": {"exclude": "xp104"}, "3-volume average": {"avg3": True}, "8 mm smoothed": {"images": "smooth"},
       "anatomical mirror": {"mirror": "anat"}, "peak in pre+postcentral": {"area": "prepost"},
       "variant: events.tsv timing": {"timing": "events"}, "variant: blocks from volume 0": {"timing": "volume 0"}}
POST = {"main": {}, "xp104 excluded": {"exclude": "xp104"}, "wider motor area": {"area": "motor"}, "8 mm smoothed": {"images": "smooth"},
        "z within participant": {"zscore": True}, "variant: events.tsv timing": {"timing": "events"}, "variant: blocks from volume 0": {"timing": "volume 0"}}
EL = {"main": {}, "xp104 excluded": {"exclude": "xp104"}, "side pair (C3-Cz)": {"name": "side pair (C3-Cz)"}, "C1, C2 alone": {"name": "C1, C2 alone"},
      "2 s windows": {"name": "2 s windows"}, "no removal": {"name": "no removal"}, "variant: limit 50": {"name": "limit 50"}, "variant: limit 200": {"name": "limit 200"}}
EP = {"main": {}, "xp104 excluded": {"exclude": "xp104"}, "CSP on 8-30 Hz": {"name": "CSP on 8-30 Hz"}, "2 s windows": {"name": "2 s windows"}, "no removal": {"name": "no removal"},
      "z within participant": {"zscore": True}, "variant: trace normalized": {"name": "trace normalized"}, "variant: limit 50": {"name": "limit 50"}, "variant: limit 200": {"name": "limit 200"}}
TL, TP = {n: lat(**k) for n, k in LAT.items()}, {n: post(**k) for n, k in POST.items()}
TEL, TEP = {n: eeg("lat", **k) for n, k in EL.items()}, {n: eeg("csp", **k) for n, k in EP.items()}

def test(d, a, b=None):
    return xp1.one_sample(d[a]) if b is None else xp1.paired(d[a], d[b])
def show(r):
    return f"{r['mean']:+.3f} (SD {r['sd']:.3f}) t({r['n'] - 1})={r['t']:.2f} p={r['p']:.4f}"
one = lambda r: "reproduced" if r["mean"] > 0 and r["p"] < .05 else "partially" if r["mean"] > 0 and r["p"] < .1 else "not"
def several(rs):                                    # all / some at p < 0.05, or all at p < 0.1
    s = [one(r) for r in rs]
    return "reproduced" if all(x == "reproduced" for x in s) else "partially" if "reproduced" in s or all(x == "partially" for x in s) else "not"
absent = lambda rs: "reproduced" if all(r["p"] >= .05 for r in rs) else "not"
summary = {}
def readings(claim, tables, tests, rule, skip=()):
    """Every reading of one claim: the tests, and the outcome its criterion gives."""
    rows = []
    for n, d in tables.items():
        if n in skip:
            continue
        rs = [test(d, *t) for t in tests]
        rows.append({"reading": n, **{" - ".join(t) + (" vs 0" if len(t) == 1 else ""): show(r) for t, r in zip(tests, rs)}, "outcome": rule(rs)})
    summary[claim] = {r["reading"]: r["outcome"] for r in rows}
    for r in rows:
        print(f"{r['reading']:30s} -> {r['outcome']}")
        for k, v in r.items():
            if k not in ("reading", "outcome"):
                print(f"      {k:14s} {v}")
''')
md("""## Group maps (Figure 4)

TASK > REST at the second level. The main analysis takes the paper's words literally: a one-sample t-test on nine participants, "FWE correction (p < 0.05 with cluster size > 10 voxels)" as a voxel-level height threshold with an extent threshold, AAL regions and 2 mm voxels. SPM8 takes the lower of the random field and Bonferroni thresholds, and so does this.""")
code('''
GM = {}
MAPS = {"motorloc": "MLOC", "eegNF": "A", "fmriNF": "B", "eegfmriNF": "C"}
VAR = {"main": ({}, "voxel", "a"), "xp104 excluded": ({"exclude": "xp104"}, "voxel", "a"), "mixed effects": ({"model": "mfx"}, "voxel", "a"),
       "cluster-level FWE": ({}, "cluster", "a"), "Brodmann atlas": ({}, "voxel", "b"), "variant: 2x2x4 mm": ({"coarse": True}, "voxel", "a"),
       "cluster + Brodmann": ({}, "cluster", "b"), "cluster + mixed effects": ({"model": "mfx"}, "cluster", "a"), "cluster + xp104 excluded": ({"exclude": "xp104"}, "cluster", "a"),
       "outside the text: p<0.001 unc.": ({}, "unc", "a"), "outside the text: fixed effects": ({"model": "ffx"}, "voxel", "a")}
REG = xp1.regions()
REG2 = {r: {k: {h: m[:, :, :m.shape[2] // 2 * 2].reshape(*m.shape[:2], -1, 2).any(-1) for h, m in x.items()} for k, x in REG[r].items()} for r in REG}
rows = []
for n, (kw, level, at) in VAR.items():
    for t in MAPS:
        k = (t, kw.get("exclude", "xp101"), kw.get("model", "t"), kw.get("coarse", False))
        if k not in GM:
            GM[k] = xp1.group_map(R, t, k[1], k[2], k[3])
    g = {MAPS[t]: GM[t, kw.get("exclude", "xp101"), kw.get("model", "t"), kw.get("coarse", False)] for t in MAPS}
    rows.append({"reading": n, **{m: f"{int(x[level].sum())} in {x[level + '_n']}" for m, x in g.items()}})
print("Surviving voxels and clusters in each map:")
print(pd.DataFrame(rows).to_string(index=False))
print("\\nMain analysis, voxel-level threshold against the highest t:")
for t, m in MAPS.items():
    x = GM[t, "xp101", "t", False]
    print(f"{m:5s} n {x['n']}, search {x['mask'].sum()} voxels, FWHM {np.mean(x['fwhm']) * 2:.0f} mm, threshold t = {x['u']:.1f} (random field {x['rft']:.1f}), highest t = {x['max']:.1f}, voxels above {x['above']}")

def hits(reading, region, h):
    """Surviving voxels of each map in a region (h is L or R)."""
    kw, level, at = VAR[reading]
    reg = (REG2 if kw.get("coarse") else REG)[at][region][h]
    return {m: int((GM[t, kw.get("exclude", "xp101"), kw.get("model", "t"), kw.get("coarse", False)][level] & reg).sum()) for t, m in MAPS.items()}
def region_table(regions):
    print(pd.DataFrame([{"reading": n, **{f"{r} {h}": "/".join(str(v) for v in hits(n, r, h).values()) for r, h in regions}} for n in VAR]).to_string(index=False))
def region_claim(claim, rule):
    summary[claim] = {n: rule(n) for n in VAR}
    print("\\nOutcome of the criterion:", *(f"  {k:32s} {v}" for k, v in summary[claim].items()), sep="\\n")
''',"group-maps")
code('''
from matplotlib.colors import ListedColormap
tpl, tA = xp1.template()
fig, ax = plt.subplots(4, 6, figsize=(11, 8), facecolor="white")
for i, (t, m) in enumerate(MAPS.items()):
    g = GM[t, "xp101", "t", False]
    for j, zmm in enumerate([-24, 0, 16, 32, 48, 62]):
        k = int(round((zmm - tA[2, 3]) / tA[2, 2]))
        a = ax[i, j]
        a.imshow(np.where(tpl[..., k] > 0.05, tpl[..., k], np.nan).T, origin="lower", cmap="Greys", vmin=0, vmax=1.6)
        a.imshow(np.where(g["cluster"][..., k], 1.0, np.nan).T, origin="lower", cmap=ListedColormap(["#2a78d6"]))
        a.set_xticks([]); a.set_yticks([]); [sp.set_visible(False) for sp in a.spines.values()]
        if i == 0: a.set_title(f"z = {zmm} mm", fontsize=9)
    ax[i, 0].set_ylabel({"MLOC": "Execution", "A": "A: EEG-NF (n 8)", "B": "B: fMRI-NF", "C": "C: EEG-fMRI-NF"}[m], fontsize=9)
fig.suptitle("Cluster-level reading: clusters at p < 0.05 FWE (height p < 0.001). Nothing survives the voxel-level reading. Left is left.", fontsize=10)
plt.tight_layout(); plt.show()
print("Voxels shown over the whole brain:", {m: int(GM[t, "xp101", "t", False]["cluster"].sum()) for t, m in MAPS.items()})
''')
quote("fig4-motor-execution")
code('''
print("Surviving voxels, as MLOC/A/B/C:")
region_table([(r, h) for r in ("M1", "PMC", "cerebellum") for h in "LR"])
def rule(n):
    k = sum(hits(n, r, "L")["MLOC"] + hits(n, r, "R")["MLOC"] > 0 for r in ("M1", "PMC", "cerebellum"))
    return "reproduced" if k == 3 else "partially" if k else "not"
region_claim("fig4-motor-execution", rule)
''',"claim:fig4-motor-execution"); res("fig4-motor-execution")
quote("fig4-execution-imagery-similar")
code('''
print("Surviving voxels, as MLOC/A/B/C:")
region_table([(r, h) for r in ("PMC", "M1", "SMA", "cerebellum") for h in "LR"])
def rule(n):
    p = {m: hits(n, "PMC", "L")[m] + hits(n, "PMC", "R")[m] > 0 for m in MAPS.values()}
    k = p["A"] + p["B"] + p["C"]
    return "reproduced" if p["MLOC"] and k == 3 else "partially" if p["MLOC"] and k else "not"
region_claim("fig4-execution-imagery-similar", rule)
g = {m: GM[t, "xp101", "t", False]["cluster"] for t, m in MAPS.items()}
print("\\nDice overlap of the localizer map with each NF map (cluster level):", {c: round(2 * (g["MLOC"] & g[c]).sum() / (g["MLOC"].sum() + g[c].sum()), 2) for c in "ABC"})
tt = {m: GM[t, "xp101", "t", False] for t, m in MAPS.items()}
print("Correlation of the unthresholded t maps with the localizer's:", {c: round(np.corrcoef(tt["MLOC"]["t"][tt["MLOC"]["mask"] & tt[c]["mask"]], tt[c]["t"][tt["MLOC"]["mask"] & tt[c]["mask"]])[0, 1], 2) for c in "ABC"})
''',"claim:fig4-execution-imagery-similar"); res("fig4-execution-imagery-similar")
quote("fig4-all-nf-premotor-sma")
code('''
regs = [(r, h) for r in ("PMC", "SMA") for h in "LR"]
print("Surviving voxels, as MLOC/A/B/C:")
region_table(regs)
def rule(n):
    ok = [all(hits(n, *r)[c] > 0 for c in "ABC") for r in regs]
    return "reproduced" if all(ok) else "partially" if any(ok) else "not"
region_claim("fig4-all-nf-premotor-sma", rule)
''',"claim:fig4-all-nf-premotor-sma"); res("fig4-all-nf-premotor-sma")
quote("fig4-fmri-feedback-right-network")
code('''
regs = [(r, "R") for r in ("IFG", "IPL", "insula", "SMG", "STG")]
print("Surviving voxels, as MLOC/A/B/C:")
region_table(regs)
def rule(n):
    k = sum(hits(n, *r)[c] > 0 for r in regs for c in "BC")
    return "reproduced" if k == 10 else "partially" if k >= 5 else "not"
region_claim("fig4-fmri-feedback-right-network", rule)
print("\\nRegions of the five that EEG-NF activates, cluster level:", [r[0] for r in regs if hits("cluster-level FWE", *r)["A"] > 0])
''',"claim:fig4-fmri-feedback-right-network"); res("fig4-fmri-feedback-right-network")
quote("fig4-fmri-nf-insula-visual")
code('''
regs = [("insula", "L"), ("visual", "R")]
print("Surviving voxels, as MLOC/A/B/C:")
region_table(regs)
def rule(n):
    k = sum(hits(n, *r)["B"] > 0 for r in regs)
    return ("not", "partially", "reproduced")[k]
region_claim("fig4-fmri-nf-insula-visual", rule)
''',"claim:fig4-fmri-nf-insula-visual"); res("fig4-fmri-nf-insula-visual")
quote("fig4-bimodal-m1-mtg-ipl")
code('''
print("Surviving voxels, as MLOC/A/B/C:")
region_table([("M1", "R"), ("postcentral", "R"), ("MTG", "R"), ("IPL", "L")])
def rule(n):
    k = (hits(n, "M1", "R")["C"] + hits(n, "postcentral", "R")["C"] > 0) + (hits(n, "MTG", "R")["C"] > 0) + (hits(n, "IPL", "L")["C"] > 0)
    return "reproduced" if k == 3 else "partially" if k else "not"
region_claim("fig4-bimodal-m1-mtg-ipl", rule)
''',"claim:fig4-bimodal-m1-mtg-ipl"); res("fig4-bimodal-m1-mtg-ipl")
quote("fig4-bimodal-more-widespread")
code('''
def rule(n):
    kw, level, at = VAR[n]
    v = {m: int(GM[t, kw.get("exclude", "xp101"), kw.get("model", "t"), kw.get("coarse", False)][level].sum()) for t, m in MAPS.items()}
    if v["A"] == v["B"] == v["C"] == 0:
        return "tied at zero"
    k = (v["C"] > v["A"]) + (v["C"] > v["B"])
    return f"{('not', 'partially', 'reproduced')[k]} (A {v['A']}, B {v['B']}, C {v['C']})"
region_claim("fig4-bimodal-more-widespread", rule)
# A has eight participants and B and C nine, which favours B and C. The same eight in all three maps:
eight = [s for s in SUBJECTS if s not in ("xp101", "xp102")]
for level in ("voxel", "cluster", "unc"):
    print(f"same 8 participants, {level}:", {c: int(xp1.group_map(R, COND[c], "xp101", only=eight)[level].sum()) for c in "ABC"})
''',"claim:fig4-bimodal-more-widespread"); res("fig4-bimodal-more-widespread")
md("""## fMRI laterality index (Figure 5)

The index is in percent. The left region is the 9 x 9 x 3 voxel box on the localizer peak in the left precentral gyrus, and the right one its mirror image. xp102 has no value for A, its first NF run.""")
code('''
print("Main analysis, percent:")
print(TL["main"].round(3).to_string())
def dots(axes, d, cols, title, unit):
    for ax, cc in zip(axes, cols):
        for s in d.index:
            ax.plot(range(len(cc)), d.loc[s, cc], color="#b9b8b2", lw=1, zorder=1)
        m = d[cc].mean()
        ax.plot(range(len(cc)), m, color="#2a78d6", lw=2, marker="o", ms=8, zorder=3)
        ax.axhline(0, color="#898781", lw=0.8)
        ax.set_xticks(range(len(cc)), cc); ax.set_xlim(-0.3, len(cc) - 0.7)
        [ax.spines[k].set_visible(False) for k in ("top", "right")]
        ax.set_ylabel(unit)
    axes[0].set_title(title, loc="left", fontsize=10)
fig, ax = plt.subplots(1, 4, figsize=(12, 3.2), facecolor="white")
dots(ax[:2], TL["main"], [["pre", "A", "B", "C", "post"], ["pre", "NF1", "NF2", "NF3", "post"]], "fMRI laterality (grey: participants, blue: mean)", "%")
dots(ax[2:], TP["main"], [["pre", "A", "B", "C", "post"], ["pre", "NF1", "NF2", "NF3", "post"]], "Post-hoc fMRI signal change", "%")
plt.tight_layout(); plt.show()
print("Ranges plotted: laterality", TL["main"].min().min().round(2), "to", TL["main"].max().max().round(2), "| post-hoc", TP["main"].min().min().round(2), "to", TP["main"].max().max().round(2))

# The scores stored in the dataset (regions from each run's own GLM), blocks of ten volumes from volume 0
def stored_bold(exclude="xp101"):
    v = np.concatenate([np.arange(20 * k + 14, 20 * k + 20) for k in range(10)])
    return with_order(pd.DataFrame({c: {s: np.nanmean(stored[s, t]["nf_laterality"][v]) for s in SUBJECTS if s != exclude} for c, t in COND.items()}))
SB = stored_bold()
print("\\nStored scores, 9 participants, all runs present:", *(f"{' - '.join(t)}: {show(test(SB, *t))}" for t in [("NF1",), ("NF2",), ("NF3",), ("NF1", "NF3"), ("A", "B"), ("B", "C"), ("A", "C")]), sep="\\n  ")
''')
quote("fig5-fmri-laterality-nf1")
code('''
readings("fig5-fmri-laterality-nf1", TL, [("NF1",)], lambda r: one(r[0]))
print("\\nNF2 and NF3, main:", show(test(TL["main"], "NF2")), "|", show(test(TL["main"], "NF3")))
''',"claim:fig5-fmri-laterality-nf1"); res("fig5-fmri-laterality-nf1")
quote("fig5-fmri-laterality-declines")
code('''
readings("fig5-fmri-laterality-declines", TL, [("NF1", "NF3")], lambda r: one(r[0]))
''',"claim:fig5-fmri-laterality-declines"); res("fig5-fmri-laterality-declines")
quote("fig5-fmri-laterality-no-condition-difference")
code('''
readings("fig5-fmri-laterality-no-condition-difference", TL, [("A", "B"), ("B", "C"), ("A", "C")], absent)
a = xp1.rm_anova(TL["main"][list("ABC")])
print(f"\\nRepeated measures ANOVA, main: F{a['df']} = {a['F']:.2f}, p = {a['p']:.3f}, n = {a['n']}")
print("Mean and SD per condition:", {c: (round(TL['main'][c].mean(), 3), round(TL['main'][c].std(), 3)) for c in "ABC"})
''',"claim:fig5-fmri-laterality-no-condition-difference"); res("fig5-fmri-laterality-no-condition-difference")
quote("fig5-eeg-nf-right-m1-negative")
code('''
summary["fig5-eeg-nf-right-m1-negative"] = {}
for n, k in LAT.items():
    L, Rt, I = lat(**k, part=1), lat(**k, part=2), TL[n]
    l, r = L["A"].mean(), Rt["A"].mean()
    k2 = (abs(l) < abs(r)) + (I["A"].mean() > I["C"].mean())
    o = "reproduced" if r < 0 and k2 == 2 else "partially" if r < 0 and k2 == 1 else "not"
    summary["fig5-eeg-nf-right-m1-negative"][n] = o
    print(f"{n:30s} left {show(test(L, 'A'))} | right {show(test(Rt, 'A'))} | laterality A {I['A'].mean():.3f}, C {I['C'].mean():.3f}, paired A-C {test(I, 'A', 'C')['mean']:+.3f} -> {o}")
''',"claim:fig5-eeg-nf-right-m1-negative"); res("fig5-eeg-nf-right-m1-negative")
quote("fig9-fmri-laterality-nf1-above-mipre")
code('''
readings("fig9-fmri-laterality-nf1-above-mipre", TL, [("NF1", "pre")], lambda r: one(r[0]))
''',"claim:fig9-fmri-laterality-nf1-above-mipre"); res("fig9-fmri-laterality-nf1-above-mipre")
md("""## Post-hoc fMRI activation (Figure 6)

Percent signal change in a 3 x 3 x 3 voxel box on the strongest voxel of the left motor area in each participant's GLM over all imagery runs. Standardizing over all values together does not change a paired test, so the main analysis runs on the raw values. "z within participant" is the other reading.""")
code('''
print("Main analysis, percent signal change:")
print(TP["main"].round(3).to_string())
''')
quote("fig6-anova-condition")
code('''
summary["fig6-anova-condition"] = {}
for n, d in TP.items():
    a = xp1.rm_anova(d[list("ABC")])
    o = "reproduced" if a["p"] < .05 else "partially" if a["p"] < .1 else "not"
    summary["fig6-anova-condition"][n] = o
    print(f"{n:30s} F{a['df']} = {a['F']:.2f}, p = {a['p']:.4f}, n = {a['n']}, means {', '.join(f'{c} {d[c][d.A.notna()].mean():.3f}' for c in 'ABC')} -> {o}")
''',"claim:fig6-anova-condition"); res("fig6-anova-condition")
quote("fig6-bimodal-above-eeg-nf")
code('''
readings("fig6-bimodal-above-eeg-nf", TP, [("C", "A")], lambda r: one(r[0]))
print("\\nParticipants with C above A, main:", int((TP["main"].C > TP["main"].A).sum()), "of", int(TP["main"].A.notna().sum()))
''',"claim:fig6-bimodal-above-eeg-nf"); res("fig6-bimodal-above-eeg-nf")
quote("fig6-fmri-nf-not-above-eeg-nf")
code('''
readings("fig6-fmri-nf-not-above-eeg-nf", TP, [("B", "A")], absent)
print("\\nB against C, main:", show(test(TP["main"], "B", "C")))
''',"claim:fig6-fmri-nf-not-above-eeg-nf"); res("fig6-fmri-nf-not-above-eeg-nf")
quote("fig6-nf-above-mipre")
code('''
readings("fig6-nf-above-mipre", TP, [("B", "pre"), ("C", "pre")], several)
print("\\nEEG-NF against MI_pre, main:", show(test(TP["main"], "A", "pre")))
''',"claim:fig6-nf-above-mipre"); res("fig6-nf-above-mipre")
quote("fig6-bimodal-above-mipost")
code('''
readings("fig6-bimodal-above-mipost", TP, [("C", "post")], lambda r: one(r[0]))
d = TP["main"].drop("xp106")
print("\\nWithout xp106, whose MI_post stops after 55 volumes, main:", show(test(d, "C", "post")))
''',"claim:fig6-bimodal-above-mipost"); res("fig6-bimodal-above-mipost")
quote("fig6-first-runs-above-mipre")
code('''
readings("fig6-first-runs-above-mipre", TP, [("NF1", "pre"), ("NF2", "pre")], several)
print("\\nNF3 against MI_pre, main:", show(test(TP["main"], "NF3", "pre")))
''',"claim:fig6-first-runs-above-mipre"); res("fig6-first-runs-above-mipre")
quote("fig9-posthoc-fmri-nf-above-zero")
code('''
readings("fig9-posthoc-fmri-nf-above-zero", TP, [("A",), ("B",), ("C",)], several, skip=("z within participant",))
''',"claim:fig9-posthoc-fmri-nf-above-zero"); res("fig9-posthoc-fmri-nf-above-zero")
md("""## EEG laterality index (Figure 7)

The main derivation is FC1 - CP1 and FC2 - CP2, the electrodes in front of and behind C1 and C2. The Methods say "a bipolar derivation around C1", which fits this pair best; the other two readings follow.""")
code('''
print("Main analysis:")
print(TEL["main"].drop(columns=["pre", "post"]).round(3).to_string())
fig, ax = plt.subplots(1, 4, figsize=(12, 3.2), facecolor="white")
dots(ax[:2], TEL["main"], [["A", "B", "C"], ["NF1", "NF2", "NF3"]], "EEG laterality (grey: participants, blue: mean)", "index")
dots(ax[2:], TEP["main"], [["pre", "A", "B", "C", "post"], ["pre", "NF1", "NF2", "NF3", "post"]], "Post-hoc EEG measure", "change from rest")
plt.tight_layout(); plt.show()
print("Ranges plotted: laterality", TEL["main"][list("ABC")].min().min().round(2), "to", TEL["main"][list("ABC")].max().max().round(2), "| post-hoc", TEP["main"].min().min().round(2), "to", TEP["main"].max().max().round(2))

# The stored EEG scores (Laplacian around C3), four values per second
eblob = xp1.read_many(files, [f"derivatives/sub-{s}/NF_eeg/d_sub-{s}_task-{t}_NFeeg_scores.mat" for s in SUBJECTS for t in COND.values()], n=4)
es = {key(p): xp1.load_mat73(b, "nf_laterality").ravel() for p, b in eblob.items()}
del eblob
iv = np.concatenate([np.arange(160 * k + 84, 160 * k + 156) for k in range(10)])
SE = with_order(pd.DataFrame({c: {s: np.nanmean(es[s, t][iv]) for s in SUBJECTS if s != "xp101"} for c, t in COND.items()}))
print("\\nStored scores, 9 participants:", *(f"{' - '.join(t)}: {show(test(SE, *t))}" for t in [("NF1",), ("NF2",), ("NF3",), ("NF1", "NF3"), ("A", "B"), ("B", "C"), ("A", "C")]), sep="\\n  ")
''')
quote("fig7-eeg-laterality-nf2")
code('''
readings("fig7-eeg-laterality-nf2", TEL, [("NF2",)], lambda r: one(r[0]))
print("\\nMain, NF1:", show(test(TEL["main"], "NF1")), "| NF3:", show(test(TEL["main"], "NF3")))
''',"claim:fig7-eeg-laterality-nf2"); res("fig7-eeg-laterality-nf2")
quote("fig7-eeg-laterality-improves-ns")
code('''
readings("fig7-eeg-laterality-improves-ns", TEL, [("NF3", "NF1"), ("NF2", "NF1"), ("NF3", "NF2")],
         lambda r: ("reproduced" if all(x["p"] >= .05 for x in r) else "partially") if r[0]["mean"] > 0 else "not")
''',"claim:fig7-eeg-laterality-improves-ns"); res("fig7-eeg-laterality-improves-ns")
quote("fig7-eeg-laterality-no-condition-difference")
code('''
readings("fig7-eeg-laterality-no-condition-difference", TEL, [("A", "B"), ("B", "C"), ("A", "C")], absent)
a = xp1.rm_anova(TEL["main"][list("ABC")])
print(f"\\nRepeated measures ANOVA, main: F{a['df']} = {a['F']:.2f}, p = {a['p']:.3f}")
print("Mean and SD per condition:", {c: (round(TEL['main'][c].mean(), 3), round(TEL['main'][c].std(), 3)) for c in "ABC"})
''',"claim:fig7-eeg-laterality-no-condition-difference"); res("fig7-eeg-laterality-no-condition-difference")
quote("discussion-asymmetric-tendency")
code('''
f = {n: test(d, "NF3", "NF1") for n, d in TL.items()}
g = {n: test(d, "NF3", "NF1") for n, d in TEL.items()}
print("fMRI laterality, NF3 minus NF1:", *(f"  {n:30s} {show(r)}" for n, r in f.items()), sep="\\n")
print("EEG laterality, NF3 minus NF1:", *(f"  {n:30s} {show(r)}" for n, r in g.items()), sep="\\n")
rule = lambda a, b: ("not", "partially", "reproduced")[(a["mean"] < 0) + (b["mean"] > 0)]
summary["discussion-asymmetric-tendency"] = {**{f"fMRI {n}": rule(r, g["main"]) for n, r in f.items()}, **{f"EEG {n}": rule(f["main"], r) for n, r in g.items()}}
print(summary["discussion-asymmetric-tendency"])
d = TL["main"]
print("fMRI, participants with NF3 below NF1:", int((d.NF3 < d.NF1).sum()), "of", int(d.NF1.notna().sum()), "| EEG, NF3 above NF1:", int((TEL["main"].NF3 > TEL["main"].NF1).sum()), "of 9")
''',"claim:discussion-asymmetric-tendency"); res("discussion-asymmetric-tendency")
md("""## Post-hoc EEG activation (Figure 8)

The change in 8 to 12 Hz power from rest after the CSP filter that separates rest and task best in each participant's own data. As the filter is chosen to make this difference large, the measure is above zero by construction to some degree. A reference for that is given with the first claim.""")
code('''
print("Main analysis:")
print(TEP["main"].round(3).to_string())
print("\\nFilter chosen, eigenvalue of the first filter, inverse eigenvalue of the second, fraction of segments dropped:")
print(pd.DataFrame({s: {k: v for k, v in E[s]["csp"]["main"][1].items() if k != "weights"} for s in SUBJECTS}).T.to_string())
''')
quote("fig9-posthoc-eeg-nf-above-zero")
code('''
readings("fig9-posthoc-eeg-nf-above-zero", TEP, [("A",), ("B",), ("C",)], several, skip=("z within participant",))
# Reference: rest and task labels swapped at random within pairs of blocks, filters and measure recomputed
keep = [s for s in SUBJECTS if s != "xp101"]
obs = pd.DataFrame({s: xp1.csp_from_blocks(E[s]["blocks"]) for s in keep}).T
print("\\nFrom block averages, true labels: mean", obs[list("ABC")].mean().round(3).to_dict())
seed = zlib.crc32(b"perronnet-2017/fig9-posthoc-eeg-nf-above-zero")
for add in (0, 1000, 2000, 3000, 4000):
    rng = np.random.default_rng(seed + add)
    null = [pd.DataFrame({s: xp1.csp_from_blocks(E[s]["blocks"], rng) for s in keep}).T[list("ABC")] for _ in range(200)]
    m = np.array([d.mean().values for d in null])
    sig = np.mean([all(one(xp1.one_sample(d[c])) == "reproduced" for c in "ABC") for d in null])
    print(f"seed +{add}: shuffled labels, mean over A, B, C {m.mean():.3f} (97.5th percentile {np.percentile(m.mean(1), 97.5):.3f}); all three tests significant in {100 * sig:.0f}% of 200 shuffles; "
          f"shuffles with a mean as high as the true one {(m.mean(1) >= obs[list('ABC')].values.mean()).mean():.3f}")
''',"claim:fig9-posthoc-eeg-nf-above-zero"); res("fig9-posthoc-eeg-nf-above-zero")
quote("fig8-posthoc-eeg-no-difference")
code('''
readings("fig8-posthoc-eeg-no-difference", TEP, [("A", "B"), ("B", "C"), ("A", "C"), ("NF1", "NF2"), ("NF2", "NF3"), ("NF1", "NF3")], absent)
for cc in (["A", "B", "C"], ["NF1", "NF2", "NF3"]):
    a = xp1.rm_anova(TEP["main"][cc])
    print(f"Repeated measures ANOVA over {cc}, main: F{a['df']} = {a['F']:.2f}, p = {a['p']:.3f}")
''',"claim:fig8-posthoc-eeg-no-difference"); res("fig8-posthoc-eeg-no-difference")
quote("fig8-eeg-nf-above-no-nf")
code('''
readings("fig8-eeg-nf-above-no-nf", TEP, [("A", "pre"), ("A", "post")], several)
''',"claim:fig8-eeg-nf-above-no-nf"); res("fig8-eeg-nf-above-no-nf")
quote("fig8-fmri-nf-above-no-nf")
code('''
readings("fig8-fmri-nf-above-no-nf", TEP, [("B", "pre"), ("B", "post")], several)
''',"claim:fig8-fmri-nf-above-no-nf"); res("fig8-fmri-nf-above-no-nf")
quote("fig8-bimodal-above-mipre")
code('''
readings("fig8-bimodal-above-mipre", TEP, [("C", "pre")], lambda r: one(r[0]))
print("\\nC against MI_post, main:", show(test(TEP["main"], "C", "post")))
print("Without xp105, whose values are extreme, main:", show(test(TEP["main"].drop("xp105"), "C", "pre")))
''',"claim:fig8-bimodal-above-mipre"); res("fig8-bimodal-above-mipre")
quote("fig8-nf-runs-above-mipre")
code('''
readings("fig8-nf-runs-above-mipre", TEP, [("NF1", "pre"), ("NF2", "pre"), ("NF3", "pre")], several)
''',"claim:fig8-nf-runs-above-mipre"); res("fig8-nf-runs-above-mipre")
quote("fig8-nf3-above-mipost")
code('''
readings("fig8-nf3-above-mipost", TEP, [("NF3", "post")], lambda r: one(r[0]))
print("\\nMain, NF1 and NF2 against MI_post:", show(test(TEP["main"], "NF1", "post")), "|", show(test(TEP["main"], "NF2", "post")))
''',"claim:fig8-nf3-above-mipost"); res("fig8-nf3-above-mipost")
quote("fig9-imagery-without-nf-above-zero")
code('''
def rule(f, e):
    a, b = sum(one(x) == "reproduced" for x in f), sum(x["p"] < .05 for x in e)
    return "reproduced" if a == 2 and b == 0 else "partially" if a == 2 or (a == 1 and b == 0) else "not"
F0 = {n: [test(d, k) for k in ("pre", "post")] for n, d in TP.items() if n != "z within participant"}
E0 = {n: [test(d, k) for k in ("pre", "post")] for n, d in TEP.items() if n != "z within participant"}
print("fMRI, MI_pre | MI_post against 0:", *(f"  {n:30s} {show(a)} | {show(b)}" for n, (a, b) in F0.items()), sep="\\n")
print("EEG, MI_pre | MI_post against 0:", *(f"  {n:30s} {show(a)} | {show(b)}" for n, (a, b) in E0.items()), sep="\\n")
summary["fig9-imagery-without-nf-above-zero"] = {**{f"fMRI {n}": rule(x, E0["main"]) for n, x in F0.items()}, **{f"EEG {n}": rule(F0["main"], x) for n, x in E0.items()}}
print(summary["fig9-imagery-without-nf-above-zero"])
''',"claim:fig9-imagery-without-nf-above-zero"); res("fig9-imagery-without-nf-above-zero")
md("""## Questionnaire

The four questionnaire claims need each participant's answers.""")
code('''
words = ("quest", "survey", "phenotype", "beh", "answer")
print("Files whose name suggests a questionnaire:", [p for p in files if any(w in p.lower() for w in words)])
print("Columns of participants.tsv:", list(people.columns))
print("README mentions a questionnaire:", "questionnaire" in xp1.read(files, "README").decode().lower())
''',"finding-no-questionnaire")
md("""**Result: blocked, data missing, for the four questionnaire claims** (""" + ", ".join(Q) + """). The dataset holds no answers: no such file, no such column in participants.tsv, and no mention in the README. The paper gives counts only and names no deposit.""")
code('''
w = pd.DataFrame([{"claim": c, "main": r.get("main", r.get("fMRI main")), "readings that differ": ", ".join(f"{k} ({v})" for k, v in r.items() if v != r.get("main", r.get("fMRI main")))} for c, r in summary.items()])
for r in w.itertuples(index=False):
    print(f"{r[0]}: {r[1]}\\n      differs: {r[2] or 'none'}")
print(f"\\nNotebook time: {(time.time() - started) / 60:.0f} min")
''',"readings-summary")
md(RES.get("SUMMARY","## Summary\n\npending"))
PYEOF
python -c "import nbformat" && python $TMPDIR/build.py && cat > $TMPDIR/dev.py <<'E'
import nbformat,sys,os,io,contextlib,pickle,time
W=os.environ["TMPDIR"]+"/v"; sys.path.insert(0,"entries/perronnet-2017")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
nb=nbformat.read("entries/perronnet-2017/reproduce_perronnet_2017.ipynb",4); G={"__name__":"nb"}; n=[0]
def sv(): n[0]+=1; plt.savefig(f"{W}/fig{n[0]}.png",dpi=70); plt.close("all")
plt.show=sv
for c in nb.cells:
    if c.cell_type!="code": continue
    t=c.metadata.get("tags",[])
    print("\n#####",t,flush=True); a=time.time()
    if "fmri-run" in t: G["R"]={s:pickle.load(open(f"{W}/r_{s}.pkl","rb")) for s in G["SUBJECTS"]}; continue
    exec(compile(c.source,str(t),"exec"),G)
    print(f"[{time.time()-a:.0f}s]")
E
$TMPDIR/v/e/bin/python -W ignore $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; tail -5 $TMPDIR/dev.txt; grep -n '^\[' $TMPDIR/dev.txt | sort -t'[' -k2 -n -r | head -4; wc $TMPDIR/dev.txt; date -u
```

```
File "/tmp/claude-1001/dev.py", line 13, in <module>
    exec(compile(c.source,str(t),"exec"),G)
  File "['claim:discussion-asymmetric-tendency']", line 6, in <module>
  File "['claim:discussion-asymmetric-tendency']", line 5, in <lambda>
TypeError: tuple indices must be integers or slices, not numpy.bool
637:[109s]
604:[8s]
1180:[7s]
662:[6s]
 1300  6675 80508 /tmp/claude-1001/dev.txt
Thu Dec 31 04:16:52 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/k2 = (abs(l) < abs(r)) + (I\["A"\].mean() > I\["C"\].mean())/k2 = int(abs(l) < abs(r)) + int(I["A"].mean() > I["C"].mean())/; s/\[(a\["mean"\] < 0) + (b\["mean"\] > 0)\]/[int(a["mean"] < 0) + int(b["mean"] > 0)]/' $TMPDIR/cells.py; python $TMPDIR/build.py; $TMPDIR/v/e/bin/python -W ignore $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; tail -3 $TMPDIR/dev.txt; grep -v "^  sub-\|^   sub-\|^  d_sub\|^   d_sub" $TMPDIR/dev.txt | head -c 28000; date -u
```

**Agent calls Bash**

```bash
grep -v "^  sub-\|^   sub-\|^  d_sub\|^   d_sub" $TMPDIR/dev.txt | tail -c +28001 | head -c 29000
```

**Agent calls Bash**

```bash
grep -v "^  sub-\|^   sub-\|^  d_sub\|^   d_sub" $TMPDIR/dev.txt | tail -c +57001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/fig1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/fig2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/fig3.png"
}
```

```
Notebook time: 2 min
[0s]

##### []
ds002336 2.0.2: 666 files, 19.3 GB
[3s]

##### ['sanity']
Files present (1) or absent (0):
          bold                                       eeg_pp                                    
      motorloc MIpre eegNF fmriNF eegfmriNF MIpost motorloc MIpre eegNF fmriNF eegfmriNF MIpost
xp101        1     0     1      1         1      0        1     0     1      1         1      0
xp102        1     1     0      1         1      1        0     1     1      1         1      1
xp103        1     1     1      1         1      1        1     1     1      1         1      1
xp104        1     0     1      1         1      0        1     0     1      1         1      0
xp105        1     1     1      1         1      1        1     1     1      1         1      1
xp106        1     1     1      1         1      1        1     1     1      1         1      1
xp107        1     1     1      1         1      1        1     1     1      1         1      1
xp108        1     1     1      1         1      1        1     1     1      1         1      1
xp109        1     1     1      1         1      1        1     0     1      1         1      0
[... 427 more lines not kept]
```

```
uced
      NF1 vs 0       +0.326 (SD 0.244) t(7)=3.78 p=0.0069
8 mm smoothed                  -> reproduced
      NF1 vs 0       +0.266 (SD 0.186) t(7)=4.05 p=0.0048
anatomical mirror              -> reproduced
      NF1 vs 0       +0.300 (SD 0.152) t(7)=5.56 p=0.0008
peak in pre+postcentral        -> reproduced
      NF1 vs 0       +0.207 (SD 0.178) t(7)=3.29 p=0.0134
variant: events.tsv timing     -> reproduced
      NF1 vs 0       +0.313 (SD 0.243) t(7)=3.65 p=0.0082
variant: blocks from volume 0  -> reproduced
      NF1 vs 0       +0.296 (SD 0.209) t(7)=4.01 p=0.0051

NF2 and NF3, main: +0.165 (SD 0.213) t(8)=2.32 p=0.0490 | +0.260 (SD 0.369) t(8)=2.12 p=0.0673
[0s]

##### ['claim:fig5-fmri-laterality-declines']
main                           -> not
      NF1 - NF3      +0.017 (SD 0.211) t(7)=0.23 p=0.8275
xp104 excluded                 -> not
[... 518 more lines not kept]
```

```
B', 'C'], main: F(2, 16) = 1.01, p = 0.386
Repeated measures ANOVA over ['NF1', 'NF2', 'NF3'], main: F(2, 16) = 0.91, p = 0.423
[0s]

##### ['claim:fig8-eeg-nf-above-no-nf']
main                           -> not
      A - pre        +0.211 (SD 0.500) t(6)=1.11 p=0.3077
      A - post       +0.239 (SD 0.344) t(6)=1.83 p=0.1162
xp104 excluded                 -> not
      A - pre        +0.211 (SD 0.500) t(6)=1.11 p=0.3077
      A - post       +0.239 (SD 0.344) t(6)=1.83 p=0.1162
CSP on 8-30 Hz                 -> partially
      A - pre        +0.103 (SD 0.115) t(6)=2.37 p=0.0555
      A - post       +0.233 (SD 0.287) t(6)=2.14 p=0.0758
2 s windows                    -> not
      A - pre        +0.248 (SD 0.554) t(6)=1.19 p=0.2808
      A - post       +0.262 (SD 0.370) t(6)=1.87 p=0.1103
no removal                     -> not
      A - pre        +1.256 (SD 3.117) t(6)=1.07 p=0.3274
      A - post       +1.390 (SD 3.030) t(6)=1.21 p=0.2705
[... 222 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (automated GitHub Actions author run) asked me to act as **author of a reproduction attempt** in the reproduction registry, repo at ` (branch `attempt/perronnet-2017`). User's instructions, condensed but complete:

- "Follow docs/protocol.md exactly; it is the whole method." Read it first, then README.md and docs/design.md for context (I only saw a preview of README/design; protocol read in full). Newest entry (entries/fouke-2025, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml) for file formats, "but do not read docs/pilot-notes.md or other attempts".
- Target: doi:10.3389/fnhum.2017.00193, "Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task", on OPENNEURO:ds002336, snapshot 2.0.2, DOI 10.18112/openneuro.ds002336.v2.0.2. Claims in `claims/perronnet-2017.yaml` (do NOT change statement, expected values or criterion). Method details lacking there come from the paper (`paper/`), citing the passage (protocol Author step 1.6).
- Read files anonymously via GraphQL list and `urls[0]`, into memory. "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot." Record in the notebook header why the version was chosen.
- Do steps 1 to 5 of the Author section, then `python tools/entry.py handover entries/<name>` (step 6). "Do not verify your own work." Lock/check/run with `python tools/entry.py lock|all entries/<name>`. "Do not commit or push: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52891095334". Date 2026-12-31.
- Prose: plain, **no em dashes, never the word "rather", no bold except the "**Result: ...**" openers**. YAML plain scalars must not contain ": " (colon space). (Note: my notebook header uses bold "**Paper.**", "**Dataset.**", "**Method.**", "**Seeds.**"; these must be un-bolded.)
- If the protocol is ambiguous make a reasonable choice and record it; never choose a claim's method silently; where the paper leaves it open run every reading, adopt best supported as stated assumption or block, and record the question for the paper's authors. Ask a reader (questions/<paper>.yaml) only when the claims file misreads the paper (none so far).
- Final message is a report, concise: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions and questions for the paper's authors, questions to a reader if any; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.
- Run every command in the foreground and wait; time on a subset before long commands.
- Time: run started 03:07 UTC, stopped 08:07 UTC. At 07:22 UTC stop analysing and finish (record untested as blocked, write record, run checks). Check `date -u` between steps. Last clock seen: 04:16:52 UTC.

System reminders also asked that slow commands be made faster where possible without dropping checks or reliability, independent parts be run in parallel, measurement scripts finish in about a minute unless longer is needed, and that I look at and ask before deleting things I didn't create.

Security/sandbox constraints: commands run in a sandbox; default to sandbox, use `$TMPDIR` for temp files, not `/tmp` directly; never stage/commit/delete the placeholder files the sandbox makes (`.bash_profile`, `.bashrc`, `.gitconfig`, `.idea`, `.mcp.json`, `.profile`, `.ripgreprc`, `.vscode`, `.zprofile`, `.zshrc` show as untracked; not mine). Don't send user's name/project/email to outside services. No credentials beyond those given. Run Python reading untrusted downloaded data with `-I` where practical.

## 2. Key Technical Concepts

- BIDS / OpenNeuro GraphQL; BrainVision .vhdr/.vmrk/.dat; MATLAB 7.3 (h5py).
- fMRI pipeline in Python replacing AutoMRI/SPM8: Fourier slice-timing, Gauss-Newton rigid realignment, brain mask, ANTs rigid T1 to EPI + Affine + SyN to nilearn's MNI152 2 mm template, 8 mm smoothing, GLM (canonical + time + dispersion derivatives, 128 s HP, pooled AR(1)), RFT/Bonferroni FWE, cluster FWE, mixed effects REML t.
- Laterality index (9x9x3 box at MLOC left M1 peak, mirrored), post-hoc PSC (3x3x3 box, 100 s HP), EEG laterality (bipolar, 8-12 Hz periodogram), CSP + ERD-like measure, paired t, rm-ANOVA.
- Protocol: outcomes reproduced / partially_reproduced / not_reproduced / blocked; `assumed: true` when readings differ; findings with severity, notebook and output tag; seeds from `zlib.crc32(b"<paper>/<claim>")` plus +1000..+4000.

## 3. Files and Code Sections

**Created in repo:**
- `entries/perronnet-2017/xp1.py` (helper, complete): list_files, read, read_many, bold_path, markers, task_onsets, slice_time_correct, Realigner, realign_run, brain_mask, design, glm, resels_per_voxel, resel_counts, ec_density, fwe_height, cluster_p, clusters, mixed_effects_t, _ants, template, normalize, atlas (via importlib find_spec of atlasreader, not importing it), regions, process_subject, block_start, laterality, psc, one_sample, paired, rm_anova, zscore_rows, load_eeg, bandpass, band_power, segments (NaN outside recording), eeg_laterality, csp_erd, load_mat73, group_map, csp_blocks, csp_from_blocks. Docstring marks each parameter [paper]/[dataset]/[assumption]/[standard]. A small leftover: unused imports are possible.
- `entries/perronnet-2017/reproduce_perronnet_2017.ipynb` (built, result cells still "Result: pending").

**Still to create:** `entries/perronnet-2017/entry.yaml`, `requirements.in`, `requirements.lock.txt` (by lock), `README.md`, `attempts/perronnet-2017-01.yaml`.

**Temp (in `$TMPDIR` = /tmp/claude-1001):**
- `build.py`: builds the notebook from `cells.py`; reads result texts from `$TMPDIR/results.yaml` (mapping claim id -> "**Result: ...**" markdown, plus key `SUMMARY` for the "## Summary" markdown). Run from repo root: `python $TMPDIR/build.py` (system python has nbformat, yaml).
- `cells.py`: all notebook cells (md/code/quote/res helpers). Tags: sanity, finding-missing-bold, finding-block-onsets, fmri-run, finding-short-mipost, finding-motion-copy, finding-stored-scores, group-maps, claim:<id> for every tested claim, finding-no-questionnaire, readings-summary.
- `dev.py`: executes notebook code with cached fMRI pickles (`$TMPDIR/v/r_xp1NN.pkl`) in place of the `fmri-run` cell; figures saved to `$TMPDIR/v/figN.png`. Run: `$TMPDIR/v/e/bin/python -W ignore $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1`. Env `$TMPDIR/v/e` is Python 3.12 (registry entry uses 3.13).
- requirements.in should contain: antspyx, atlasreader, h5py, matplotlib, nibabel, nilearn, numpy, pandas, scipy (dev versions: antspyx 0.5.3, atlasreader 0.3.2, nilearn 0.14.1, numpy 2.6.0, scipy 1.18.1). Does not need importable atlasreader (its import fails with this nilearn), only its data files.

**entry.yaml format (from fouke-2025):** schema_version: 1, name, type: reproduction, title, description, license: Apache-2.0, notebooks [{path, title, runtime_minutes}], helpers [xp1.py], related [{id: openneuro:ds002336/2.0.2, relation: uses_data}, {id: doi:10.3389/fnhum.2017.00193, relation: reproduces}].

**attempt format:** schema_version: 3, id: perronnet-2017-01, datasets [{archive: openneuro, id: ds002336, version: 2.0.2, doi, relation: primary}], paper, date, entry, provenance {kind, accountable{name}, agent{harness, model, protocol}, runner{platform,url}}, inputs [{what, source}] (atlasreader atlases AAL and Talairach BA, nilearn's bundled ICBM152 template), outcomes [{claim, outcome, blocked_by, assumed, notebook, output, measured, notes, deviations}], findings [{kind, about, severity, statement, notebook, output, versions}]. `about` required for kinds other/selection_undocumented; severity required for data findings; critical/major need notebook+output. README and summary need the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

entry.py check rules: notebooks without outputs, a `sanity` tag, helper/notebook names dataset and version, no literals >200 numbers, no local paths in quotes (e.g. "/tmp/", "/data/", "/home/"), no unseeded random. Handover strips markdown cells starting "**Result:" and everything from "## Summary".

## 4. Errors and fixes

- `requests` missing in system python: used uv/urllib.
- MATLAB files are v7.3: use h5py.
- atlasreader import fails with current nilearn (`check_niimg`): locate its data with find_spec.
- Normalization took 306 s single-threaded: reduced (2 mm T1, affine pass for mask, default SyN).
- CSP segments past end of file crashed: `segments` now pads with NaN, which fail amplitude limits.
- A wrong `$OLDPWD` path in one command: use absolute path.
- **Current unfixed error** in dev run at cell `claim:discussion-asymmetric-tendency`: `TypeError: tuple indices must be integers or slices, not numpy.bool`. Fix in `cells.py`: wrap the comparisons with `int(...)`, e.g. `("not","partially","reproduced")[int(a["mean"] < 0) + int(b["mean"] > 0)]`. Check similar numpy.bool sums in other cells (`fig5-eeg-nf-right-m1-negative` uses `==` so passed; group-map rules use python ints/bools and passed).
- Dev timing: one cell took 109 s (output line 637, one of the stretch around group maps/laterality; probably the group-maps cell); others under 8 s.
- System notes about slow commands: the 27 min fMRI run is inherent; run in one go only when the entry is final.

No feedback was received from the user after the first message.

## 5. Problem Solving: facts and results

### Dataset checks run and results
- 666 files, 19.3 GB. 10 participants, 2 F, mean age 28.4. MI_pre/MI_post absent for xp101 and xp104; EEG of those absent for xp109 (matches paper's 9/8/7 counts).
- Run order (EEG clock; scanner clock agrees wherever BOLD exists): xp101 BAC, xp102 ACB, xp103 BAC, xp104 BCA, xp105 CBA, xp106 CAB, xp107 ABC, xp108 ABC, xp109 BCA, xp110 CBA.
- Exclusion: xp101 has larger motion in all NF runs than xp104 (stored FD e.g. 0.34/0.27/0.21 vs 0.18/0.11/0.13) so reading (a) excludes xp101, (b) xp104.
- xp102 EEG-NF BOLD missing in all six snapshots (1.0.0 to 2.0.2), though derivatives and EEG for it exist; it is xp102's NF1. So fMRI tests with A or NF1 have n = 8 (7 with MI_pre).
- xp106 MI_post BOLD has 55 volumes (others 106); EEG has 56 triggers but 5 task blocks; stored motion file has 106 rows and does not match.
- events.tsv first rest onset 2 s in all tasks; markers give ~0.02-0.05 s after first trigger in motorloc and EEG-NF, 2.6-3.3 s in the others; blocks slightly over 20 s (drift up to about 1-2 s). README says first two TRs (4 s) to be discarded, though 2 s is one TR. Localizer response fits marker timing (group best shift 0).
- Stored NF_bold scores: best match is the same-named BOLD run in most runs (about 22 of 29), starting at volume 0 (contradicts README's discard).
- xp101 MIpre headmotion.tsv is identical (same checksum) to its motorloc file; no MIpre run exists.
- Stored BOLD scores use ROIs per NF run (left centre moves between runs), not localizer ROI; stored EEG scores use Laplacian around C3 (`lapC3_filter`: C3 8, eight neighbours -1) whereas README says C1.
- No questionnaire in the dataset. No bad-segment marks in corrected EEG. Excluded participant and run order not recorded. No duplicate recordings by checksum other than the motion file. This realignment's rotations correlate about 0.9-1.0 with stored parameters.
- Full fMRI pipeline: 1645 s (27 min) for 10 participants with 4 processes, max RSS about 3.1 GB per process. EEG: about 30 s.

### Results (main = xp101 excluded, marker timing) and provisional outcomes
Group maps: voxel-level FWE threshold t = 14.18 (Bonferroni, lower than RFT) for n=9, 17.04 for n=8; highest t MLOC 14.0, A 18.4, B 8.6, C 12.2; no cluster >10 voxels anywhere. Cluster-level FWE: MLOC 3856, A 2202, B 2497, C 6641 voxels (xp104 excluded: 4735/892/9114/8017). Voxel-level is the literal reading ("p<0.05 with cluster size > 10 voxels") so it is main.
- fig4-motor-execution: not_reproduced, assumed (cluster level: M1, PMC, cerebellum all present, reproduced).
- fig4-execution-imagery-similar: not_reproduced, assumed.
- fig4-all-nf-premotor-sma: not_reproduced, assumed.
- fig4-fmri-feedback-right-network: not_reproduced, assumed.
- fig4-fmri-nf-insula-visual: not_reproduced, assumed.
- fig4-bimodal-m1-mtg-ipl: not_reproduced, assumed.
- fig4-bimodal-more-widespread: tie at zero; plan was protocol's tie-break using the claim's other FWE reading (cluster level: C > A and B, so reproduced; xp104 excluded C 8017 < B 9114, partially), assumed, record deviation; first check the "same 8 participants" lines in dev.txt; outcome depends on them.
- fig5-fmri-laterality-nf1: +0.315, t(7)=3.69, p=0.0078; significant in all readings; reproduced (n 8).
- fig5-fmri-laterality-declines: NF1-NF3 +0.017, p=0.83; not in any reading; not_reproduced.
- fig5-fmri-laterality-no-condition-difference: p 0.33/0.99/0.31; none significant in any reading; reproduced.
- fig5-eeg-nf-right-m1-negative: left +0.172, right -0.154, laterality A .326 > C .208; partially_reproduced (check readings in dev.txt; assumed if they differ).
- fig9-fmri-laterality-nf1-above-mipre: +0.157, t(6)=2.26, p=0.064; partially_reproduced, assumed (smoothed .044, anatomical mirror .042 significant; 3-vol avg .10, pre+postcentral .31 not).
- fig6-anova-condition: F(2,14)=4.21, p=0.037; reproduced, assumed (z within participant p=0.22; events timing .085).
- fig6-bimodal-above-eeg-nf: C-A +0.194, t(7)=2.35, p=0.051; partially_reproduced, assumed (wider motor area p=0.020).
- fig6-fmri-nf-not-above-eeg-nf: p=0.10 (excl. xp104 .065); reproduced.
- fig6-nf-above-mipre: B p=.37, C p=.15; not_reproduced; events.tsv timing variant gives both p<0.05 (.039, .047), so assumed on timing/record it.
- fig6-bimodal-above-mipost: +0.176, p=.198; not_reproduced, assumed (wider area .034, smoothed .026).
- fig6-first-runs-above-mipre: p .057/.43; not_reproduced.
- fig9-posthoc-fmri-nf-above-zero: A .0065, B .0018, C .0010; reproduced in all.
- fig7-eeg-laterality-nf2: +0.047, t(8)=1.81, p=.108; not_reproduced, assumed (C3-Cz pair .019, C1/C2 alone .027 significant).
- fig7-eeg-laterality-improves-ns: NF3-NF1 +0.036, no pair significant; reproduced in all.
- fig7-eeg-laterality-no-condition-difference: reproduced in all.
- discussion-asymmetric-tendency: fMRI NF3-NF1 -0.017, EEG +0.036; reproduced (tiny fMRI effect; events timing about 0).
- fig9-posthoc-eeg-nf-above-zero: A<.0001, B<.0001, C .013; reproduced, assumed (no removal: A p=.097, partially). Shuffle null results to read from notebook output.
- fig8-posthoc-eeg-no-difference: smallest p .078; reproduced (z-within reading still to check in output).
- fig8-eeg-nf-above-no-nf: p .31/.12; not_reproduced, assumed (CSP on 8-30 Hz .056/.076 partially).
- fig8-fmri-nf-above-no-nf: .40/.087; not_reproduced (check readings).
- fig8-bimodal-above-mipre: .34; not_reproduced, assumed (8-30 Hz .059 partially). xp105 is extreme (NF>rest filter, C = 3.04).
- fig8-nf-runs-above-mipre: .32/.27/.43; not_reproduced, assumed (8-30 Hz NF1 .027 partially).
- fig8-nf3-above-mipost: .19; not_reproduced, assumed (8-30 Hz .059, no removal .071 partially).
- fig9-imagery-without-nf-above-zero: fMRI pre .011, post .0017; EEG pre .0011, post .0010 significant; partially_reproduced.
- questionnaire-one-task, -fmri-easier, -equal-attention, -fmri-update-slow: blocked, data_missing.

z-within readings for the EEG post-hoc claims are only in the dev/notebook output, not yet reviewed.

### Planned findings
Data: (1) data_missing, major, xp102 EEG-NF BOLD absent, versions all six, output finding-missing-bold; (2) data_missing, major, xp106 MI_post 55 volumes, finding-short-mipost; (3) metadata_error, major, events.tsv onsets/README dummy scans vs markers, stored scores start at volume 0, finding-block-onsets; (4) metadata_error, minor, xp101 MIpre motion copy, finding-motion-copy; (5) data_missing, major, questionnaire absent, finding-no-questionnaire; (6) other/metadata, minor, stored scores' ROIs per run and C3 Laplacian vs README's C1, localizer ROI masks not deposited, finding-stored-scores; (7) selection_undocumented/metadata_insufficient, minor, excluded participant, run order, removed segments not recorded.
Paper: methods_unavailable questions (excluded participant; FWE level and group model/software; region atlas; left motor area; smoothing; mirror plane; block timing; EEG bipolar derivation; motion-removal rule; CSP band; z-score scope); paper_inconsistency (t 4.48 vs 4.11 for NF1; F(2,8) with p of F(2,16); Discussion says no significant change vs p=0.0103; NF2 p 0.0441 vs t(8)=2.34 giving 0.048; Figure 4 legend "p > 0.05").

### Protocol points to report
Extent-threshold/empty-map tie rule; dataset-level timing choice not named by criterion; criterion's first reading vs "best supported"; atlases/templates as inputs; ANTs writes transforms to temp files although data must not be on disk; n reduced by missing run; the "z over all" vs one-sample; others found on finishing.

## 6. All user messages

1. The single task message summarised in section 1 (with context on git status and attribution: commit messages would end "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>", but I must not commit). Security-relevant wording verbatim: "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."; "Do not commit or push: the workflow commits your changes."; "Do not verify your own work."; "do not read docs/pilot-notes.md or other attempts".
2. The dataviz skill text arrived as a user-role turn (loaded by my own Skill call): static figures need thin marks, grey lines plus one blue (#2a78d6) mean, no dual axes, text in ink colours, and looking at the rendered image.

## 7. Pending Tasks

1. Fix the numpy.bool error in `cells.py`, remove bold other than Result openers, rebuild, re-run dev, review all of dev.txt (including the readings-summary, same-8-participants lines, shuffle null) and look at the figures.
2. Write `results.yaml` (Result texts, each number printed above) and SUMMARY; check for no em dashes, no "rather".
3. Write entry.yaml, requirements.in, README.md, attempts/perronnet-2017-01.yaml.
4. `python tools/entry.py lock entries/perronnet-2017`, `check`, then `all` once (about 30-35 min), read the executed notebook in `executed/perronnet-2017/` and confirm conclusions match (the clean run may differ slightly near thresholds, e.g. p=0.051), fix runtime_minutes, re-run check.
5. `python tools/entry.py handover entries/perronnet-2017`.
6. Final report.

## 8. Current Work

Notebook builder and helper are written; the first dev execution passed all cells up to `claim:fig7-eeg-laterality-no-condition-difference` and failed at `claim:discussion-asymmetric-tendency` with the numpy.bool index error (line 5 of that cell):
```python
rule = lambda a, b: ("not", "partially", "reproduced")[(a["mean"] < 0) + (b["mean"] > 0)]
```
The remaining EEG post-hoc, imagery, questionnaire and summary cells have not run yet. The outputs of the passing cells in `$TMPDIR/dev.txt` (1300 lines) have not been read. Nothing in the repo that I did not create was changed; only the new folder `entries/perronnet-2017/` exists. No lock, check or run of the entry has been done.

## 9. Optional Next Step

Fix that lambda in `$TMPDIR/cells.py` with `int()` conversions, rebuild with `python $TMPDIR/build.py`, re-run `dev.py`, and read the output, in service of the request to "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60779846-d075-4cf2-8d97-a06aa2d65993.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cat docs/protocol.md; git status --short
```

```
<persisted-output>
Output too large (49KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60779846-d075-4cf2-8d97-a06aa2d65993/tool-results/bptxc6qtn.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml entries/fouke-2025/entry.yaml entries/fouke-2025/README.md | cut -c1-900; ls entries/fouke-2025 entries/perronnet-2017; tail -c 5000 entries/fouke-2025/*.ipynb | cut -c1-1500
```

```
<persisted-output>
Output too large (43.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60779846-d075-4cf2-8d97-a06aa2d65993/tool-results/b8am2h1bm.txt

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

**Agent calls Bash**

```bash
cat claims/perronnet-2017.yaml
```

```
<persisted-output>
Output too large (54.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60779846-d075-4cf2-8d97-a06aa2d65993/tool-results/bgg5agd6l.txt

Preview (first 2KB):
# Claims for Perronnet, Lecuyer, Mano, Bannier, Lotte, Clerc & Barillot (2017), "Unimodal Versus
# Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task", Frontiers in Human Neuroscience 11:193.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, from PubMed Central (PMC5397479), as the flattened
# text under paper/, in full. That text drops the four display equations of "Real-time data
# processing" and all figure content, so these were read from the publisher's own copies: the
# equations from the article's JATS XML at PubMed Central, and Figures 4 to 9 from the images on the
# journal's page. Figure 9 is a table of every t-test and is the only place some results are given.
# The eight p-values tools/claims_check.py does not find in the text (in the four claims whose ids start
# with "fig9") are printed
# there and were confirmed by reading it.
# The article's XML lists no supplementary material, and the paper links no code and no data
# deposit, so there was no code to read. The papers it cites for methods (Chiew et al. 2012, Neuper et al. 2006,
# Blankertz et al. 2008, Ramoser et al. 2000, Maumet 2013) were not read. The dataset's data and
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/cells.py; cat $TMPDIR/build.py
```

```
<persisted-output>
Output too large (47.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60779846-d075-4cf2-8d97-a06aa2d65993/tool-results/bf3iniqn5.txt

Preview (first 2KB):
Q=["questionnaire-one-task","questionnaire-fmri-easier","questionnaire-equal-attention","questionnaire-fmri-update-slow"]
md(f"""# Reproducing Perronnet et al. (2017) from OpenNeuro ds002336

**Paper.** Perronnet L, Lecuyer A, Mano M, Bannier E, Lotte F, Clerc M, Barillot C (2017). Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task. *Frontiers in Human Neuroscience* 11:193. [doi:10.3389/fnhum.2017.00193](https://doi.org/10.3389/fnhum.2017.00193). The claims file was written from the version of record in PubMed Central (PMC5397479).

**Dataset.** [OPENNEURO:ds002336](https://openneuro.org/datasets/ds002336/versions/2.0.2), snapshot 2.0.2, [doi:10.18112/openneuro.ds002336.v2.0.2](https://doi.org/10.18112/openneuro.ds002336.v2.0.2). The paper cites no dataset, so the most recent published snapshot is used. The authors deposited it for this paper and a later data descriptor. The `id` (checksum) of each file read is printed in the data check.

**Method.** The paper's fMRI software (AutoMRI, a proprietary wrapper of SPM8) cannot be run here. `xp1.py` writes the same steps in Python and says where each parameter comes from. The EEG analysis starts from the authors' own corrected EEG in `derivatives/`. Where the paper leaves a detail open, every reading named in the claims file is run by changing one detail at a time from the main analysis. The outcome is the main analysis's, and it is marked as resting on an assumption when a reading disagrees.

**Seeds.** The only random draws are the label shuffles that give the common spatial pattern (CSP) measure a reference. Their seed is taken from the claim. ANTs registration runs with a fixed seed.

| Claim | Status |
|---|---|
""" + "\n".join(f"| {i} | {'blocked: data missing' if i
[... 6 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/cells.py"
}
```

```
1	Q=["questionnaire-one-task","questionnaire-fmri-easier","questionnaire-equal-attention","questionnaire-fmri-update-slow"]
2	md(f"""# Reproducing Perronnet et al. (2017) from OpenNeuro ds002336
3	
4	**Paper.** Perronnet L, Lecuyer A, Mano M, Bannier E, Lotte F, Clerc M, Barillot C (2017). Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task. *Frontiers in Human Neuroscience* 11:193. [doi:10.3389/fnhum.2017.00193](https://doi.org/10.3389/fnhum.2017.00193). The claims file was written from the version of record in PubMed Central (PMC5397479).
5	
6	**Dataset.** [OPENNEURO:ds002336](https://openneuro.org/datasets/ds002336/versions/2.0.2), snapshot 2.0.2, [doi:10.18112/openneuro.ds002336.v2.0.2](https://doi.org/10.18112/openneuro.ds002336.v2.0.2). The paper cites no dataset, so the most recent published snapshot is used. The authors deposited it for this paper and a later data descriptor. The `id` (checksum) of each file read is printed in the data check.
7	
8	**Method.** The paper's fMRI software (AutoMRI, a proprietary wrapper of SPM8) cannot be run here. `xp1.py` writes the same steps in Python and says where each parameter comes from. The EEG analysis starts from the authors' own corrected EEG in `derivatives/`. Where the paper leaves a detail open, every reading named in the claims file is run by changing one detail at a time from the main analysis. The outcome is the main analysis's, and it is marked as resting on an assumption when a reading disagrees.
9	
10	**Seeds.** The only random draws are the label shuffles that give the common spatial pattern (CSP) measure a reference. Their seed is taken from the claim. ANTs registration runs with a fixed seed.
11	
12	| Claim | Status |
13	|---|---|
14	""" + "\n".join(f"| {i} | {'blocked: data missing' if i in Q else 'tested'} |" for i in claims))
15	code('''
16	import os
17	for k in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
18	    os.environ[k] = "1"          #
[... 626 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/build.py; sed -n '/^outcomes/,$p' attempts/fouke-2025-01.yaml | tail -c 14000
```

```
import nbformat as nbf, sys, yaml, os
C=[]
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip("\n")); 
    if tags: c.metadata["tags"]=list(tags)
    C.append(c)
claims={c["id"]:c for c in yaml.safe_load(open("claims/perronnet-2017.yaml"))["claims"]}
try: RES=yaml.safe_load(open(os.environ["TMPDIR"]+"/results.yaml"))
except FileNotFoundError: RES={}
def quote(*ids):
    for i in ids: md(f"### {i}\n\n> {' '.join(claims[i]['quote'].split()) if 'quote' in claims[i] else '(no sentence states it) '+' '.join(claims[i]['inferred'].split())}\n\n{' '.join(claims[i]['statement'].split())} ({' '.join(claims[i]['source'].split())})")
def res(i): md(RES.get(i,"**Result: pending.**"))
exec(open(os.environ["TMPDIR"]+"/cells.py").read())
nb=nbf.v4.new_notebook(cells=C); nb.metadata["kernelspec"]={"display_name":"Python 3","language":"python","name":"python3"}
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
nbf.write(nb,"entries/perronnet-2017/reproduce_perronnet_2017.ipynb")
rue
    outcome: not_reproduced
    reason: The pre-specified Tukey test finds 3 significant DC pairs, all against DC static (adjusted
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml; head -c 7000 entries/fouke-2025/README.md; ls entries/fouke-2025 entries/perronnet-2017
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
[... 47 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/perronnet-2017.yaml"
}
```

```
1	# Claims for Perronnet, Lecuyer, Mano, Bannier, Lotte, Clerc & Barillot (2017), "Unimodal Versus
2	# Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task", Frontiers in Human Neuroscience 11:193.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, from PubMed Central (PMC5397479), as the flattened
7	# text under paper/, in full. That text drops the four display equations of "Real-time data
8	# processing" and all figure content, so these were read from the publisher's own copies: the
9	# equations from the article's JATS XML at PubMed Central, and Figures 4 to 9 from the images on the
10	# journal's page. Figure 9 is a table of every t-test and is the only place some results are given.
11	# The eight p-values tools/claims_check.py does not find in the text (in the four claims whose ids start
12	# with "fig9") are printed
13	# there and were confirmed by reading it.
14	# The article's XML lists no supplementary material, and the paper links no code and no data
15	# deposit, so there was no code to read. The papers it cites for methods (Chiew et al. 2012, Neuper et al. 2006,
16	# Blankertz et al. 2008, Ramoser et al. 2000, Maumet 2013) were not read. The dataset's data and
17	# files were not looked at.
18	#
19	# Data the paper used. Ten right-handed healthy volunteers new to neurofeedback (NF), mean age 28 (SD
20	# 5.7), two female. One session each of simultaneous 64-channel EEG (5 kHz, reference FCz, ground
[... 971 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; free -g | head -2; ls paper; cat > $TMPDIR/fix.py <<'E'
import os,re
p=os.environ["TMPDIR"]+"/cells.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
for h in ("Paper","Dataset","Method","Seeds"): r(f"**{h}.** ",f"{h}: ")
r('''    if v["A"] == v["B"] == v["C"] == 0:
        return "tied at zero"
''','')
r("k = (v[\"C\"] > v[\"A\"]) + (v[\"C\"] > v[\"B\"])","k = int(v[\"C\"] > v[\"A\"]) + int(v[\"C\"] > v[\"B\"])")
r(" Nothing survives the voxel-level reading. Left is left."," Left is left.")
r("xp101 moved about twice as much as xp104 in the NF runs","xp101 moved two to three times as much as xp104 in the NF runs")
r("This realignment follows the stored motion parameters closely.","In most runs this realignment follows the stored motion parameters closely.")
r("In the localizer and the EEG-NF runs the first rest block starts with the first volume,","In the localizer and the EEG-NF runs the first rest block starts within 1 s of the first volume,")
r("the events tables would put it 2 s later","the events tables would put it about 2 s later")
r("which is","which is") if s.count("which is")==1 else None
open(p,"w").write(s)
E
python $TMPDIR/fix.py; grep -n "rather\|—" $TMPDIR/cells.py entries/perronnet-2017/xp1.py; grep -n "\*\*" $TMPDIR/cells.py | grep -v "\*\*k\|\*\*{\|\*\*Result" | head
printf 'antspyx\natlasreader\nh5py\nmatplotlib\nnibabel\nnilearn\nnumpy\npandas\nscipy\n' > entries/perronnet-2017/requirements.in
cat > entries/perronnet-2017/entry.yaml <<'E'
schema_version: 1
name: perronnet-2017
type: reproduction
title: Unimodal and bimodal EEG-fMRI neurofeedback of motor imagery (Perronnet et al. 2017)
description: Tests the findings of Perronnet and colleagues (2017) on OpenNeuro ds002336, which holds
  the simultaneous EEG and fMRI of ten participants who imagined moving their right hand under EEG,
  fMRI and combined neurofeedback. It rebuilds the group maps, the fMRI and EEG laterality indices
  and the post-hoc activation measures from the images and the corrected EEG, and compares the
  neurofeedback conditions, the runs in order, and the imagery runs without neurofeedback. The
  questionnaire answers are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_perronnet_2017.ipynb
  title: Reproducing Perronnet et al. (2017) from OpenNeuro ds002336
  runtime_minutes: 35
helpers:
- xp1.py
related:
- id: openneuro:ds002336/2.0.2
  relation: uses_data
- id: doi:10.3389/fnhum.2017.00193
  relation: reproduces
E
python tools/entry.py lock entries/perronnet-2017 2>&1 | tail -5; grep -hE "^(antspyx|atlasreader|nilearn|numpy|scipy|h5py|pandas|nibabel|scikit-learn)==" entries/perronnet-2017/requirements.lock.txt; $TMPDIR/v/e/bin/python -c "
import importlib.metadata as m
for p in 'antspyx atlasreader nilearn numpy scipy h5py pandas nibabel scikit-learn'.split(): print(p,m.version(p))"; git status --short; which node uv
```

```
Thu Dec 31 04:21:22 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           8           0           6          14
10.3389-fnhum.2017.00193.txt
30:RUNS = {**COND, "pre": "MIpre", "post": "MIpost"}
wrote perronnet-2017/requirements.lock.txt (Python 3.13, with hashes)
antspyx==0.6.3 \
atlasreader==0.3.2 \
h5py==3.16.0 \
nibabel==5.5.0 \
nilearn==0.14.1 \
numpy==2.3.5 \
pandas==3.1.2 \
scikit-learn==1.10.0 \
scipy==1.15.3 \
antspyx 0.5.3
atlasreader 0.3.2
nilearn 0.14.1
numpy 2.6.0
scipy 1.18.1
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/perronnet-2017/xp1.py | head -150; f=$(ls paper/*.txt | head -1); grep -niE "FWE|mirror|bipolar|motion artifact|segments|z-scores|counterbalanced|3 . 3 . 3|AutoMRI" $f | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && $TMPDIR/v/e/bin/python - <<'E'
import sys; sys.path.insert(0,"entries/perronnet-2017")
import xp1
print(xp1.read(xp1.list_files(),"README").decode()[:9000])
E
```

```
————————————————————————————————
ORIGINAL PAPERS
————————————————————————————————

Lioi, G., Cury, C., Perronnet, L., Mano, M., Bannier, E., Lécuyer, A., & Barillot, C. (2019). Simultaneous MRI-EEG during a motor imagery neurofeedback task: an open access brain imaging dataset for multi-modal data integration Authors. BioRxiv. https://doi.org/https://doi.org/10.1101/862375

Mano, Marsel, Anatole Lécuyer, Elise Bannier, Lorraine Perronnet, Saman Noorzadeh, and Christian Barillot. 2017. “How to Build a Hybrid Neurofeedback Platform Combining EEG and FMRI.” Frontiers in Neuroscience 11 (140). https://doi.org/10.3389/fnins.2017.00140
Perronnet, Lorraine, L Anatole, Marsel Mano, Elise Bannier, Maureen Clerc, Christian Barillot, Lorraine Perronnet, et al. 2017. “Unimodal Versus Bimodal EEG-FMRI Neurofeedback of a Motor Imagery Task.” Frontiers in Human Neuroscience 11 (193). https://doi.org/10.3389/fnhum.2017.00193.

This dataset named XP1 can be pull together with the dataset XP2, available here : https://openneuro.org/datasets/ds002338.
Data acquisition methods have been described in Perronnet et al. (2017, Frontiers in Human Neuroscience).
Simultaneous 64 channels EEG and fMRI during right-hand motor imagery and neurofeedback (NF) were acquired in this study (as well as in XP2). For this study, 10 subjects performed three types of NF runs (bimodal EEG-fMRI NF, unimodal EEG-NF and fMRI-NF). 

————————————————————————————————
EXPERIMENTAL PARADIGM
————————————————————————————————         
Subjects were instructed to perform a kinaesthetic motor imagery of the right hand and to find their own strategy to control and bring the ball to the target.
The experimental protocol consisted of 6 EEG-fMRI runs with a 20s block design alternating rest and task
motor localizer run (task-motorloc) - 8 blocks X (20s rest+20 s task)
motor imagery run without NF (task-MIpre) -5 blocks X (20s rest+20 s task)
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head; python $TMPDIR/build.py && rm -rf entries/perronnet-2017/__pycache__; grep -n "add_argument\|def cmd\|timeout" tools/entry.py | head -30; (while sleep 20; do free -m | awk 'NR==2{print $7}'; done > $TMPDIR/mem.txt) & M=$!; time python tools/entry.py all entries/perronnet-2017 2>&1 | tail -40; kill $M; sort -n $TMPDIR/mem.txt | head -2; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 02:57 scripts
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
742:    parser.add_argument("--fresh", action="store_true",
744:    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
746:    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
Installed kernelspec registry-perronnet-2017 in executed/perronnet-2017/.venv/share/jupyter/kernels/registry-perronnet-2017
0 error(s)
pass  reproduce_perronnet_2017.ipynb  (1363 s)

real	23m3.747s
[... 5 more lines not kept]
```

**Agent**

The first full clean run passed in 23 minutes, with memory well within limits. Next I compare its numbers with the development run, since the lock picked a newer ANTs.

**Agent calls Bash**

```bash
cat > $TMPDIR/txt.py <<'E'
import nbformat,sys,re
nb=nbformat.read(sys.argv[1],4)
for c in nb.cells:
    if c.cell_type=="code":
        print("#####",c.metadata.get("tags",[]))
        for o in c.outputs:
            if o.output_type=="stream": print(o.text.rstrip())
            elif o.output_type=="error": print("ERR",o.evalue)
E
python $TMPDIR/txt.py executed/perronnet-2017/reproduce_perronnet_2017.ipynb > $TMPDIR/run1.txt
f(){ grep -v "^\[[0-9]*s\]$\|^$\|^#####" $1; }
diff <(f $TMPDIR/dev.txt) <(f $TMPDIR/run1.txt) | grep "^>" | head -c 28000 ; cd $TMPDIR
```

```
> fMRI of 10 participants in 20 min
>           MLOC t                   left M1 peak (MNI)                        mirror, grid                     mirror, anatomy  imagery t threshold above                     peak (MNI) ROI voxels in brain (L, R, post)
> xp101  39.813862       [-38.400002, -18.200001, 63.0]       [41.900002, -17.299999, 66.0]  [37.700001, -17.799999, 61.099998]  10.860263  4.465034  True  [-43.799999, -0.3, 51.799999]                   [191, 174, 24]
> xp102  26.292467  [-39.900002, -20.700001, 55.799999]  [38.200001, -18.299999, 58.599998]       [40.400002, -20.0, 54.099998]   9.756391  4.562368  True  [-42.900002, -2.9, 52.900002]                   [206, 208, 17]
> xp103  18.704782       [-33.799999, -15.9, 60.299999]            [32.900002, -14.4, 61.0]  [33.200001, -16.200001, 61.099998]  13.100766  4.778274  True        [-57.299999, 4.9, 31.4]                   [213, 240, 24]
> xp104  27.192856       [-30.299999, -15.0, 66.400002]            [30.1, -15.9, 66.300003]            [30.1, -15.9, 66.300003]   6.638308  4.698119  True             [-51.5, 6.9, 15.4]                   [202, 230, 27]
> xp105  21.413233       [-41.0, -17.200001, 52.400002]       [42.299999, -18.799999, 56.0]                 [40.5, -16.6, 52.0]  17.833828  4.754778  True   [-55.700001, 0.0, 37.200001]                   [224, 238, 21]
> xp106  28.909588  [-43.700001, -17.299999, 58.400002]       [42.700001, -21.6, 58.700001]       [44.599998, -17.0, 58.700001]   8.294533  4.711636  True        [-29.4, 0.5, 45.200001]                   [221, 242, 27]
> xp107  27.712307            [-40.099998, -14.1, 59.5]            [44.0, -17.1, 57.799999]       [39.599998, -14.8, 58.200001]  14.579707  4.697099  True        [-61.299999, 8.0, 22.9]                   [238, 233, 26]
> xp108  25.667812       [-36.0, -29.700001, 59.599998]  [30.299999, -31.700001, 64.900002]            [36.700001, -29.5, 61.5]  13.368214  4.749183  True  [-30.700001, -7.0, 62.099998]                   [213, 20
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
f(){ grep -v "^\[[0-9]*s\]$\|^$\|^#####" $1; }
diff <(f $TMPDIR/dev.txt) <(f $TMPDIR/run1.txt) | grep "^>" | tail -c +28001; sed -n '/readings-summary/,$p' $TMPDIR/run1.txt
```

```
##### ['readings-summary']
fig4-motor-execution: not
      differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (reproduced), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-execution-imagery-similar: not
      differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (reproduced), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-all-nf-premotor-sma: not
      differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (reproduced), cluster + xp104 excluded (partially), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-fmri-feedback-right-network: not
      differs: cluster-level FWE (partially), cluster + Brodmann (partially), cluster + mixed effects (partially), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-fmri-nf-insula-visual: not
      differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (reproduced), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-bimodal-m1-mtg-ipl: not
      differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (partially), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-bimodal-more-widespread: not (A 0, B 0, C 0)
      differs: xp104 excluded (not (A 0, B 12, C 0)), cluster-level FWE (reproduced (A 2489, B 2842, C 6699)), cluster + Brodmann (reproduced (A 2489, B 2842, C 6699)), cluster + mixed effects (reproduced (A 2434, B 3125, C 6354)), cluster + xp104 exclude
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/cells.py"; s=open(p).read()
a='print("\\nParticipants with C above A, main:"'
assert s.count(a)==1
s=s.replace(a,'print("\\nThe main p-value with more digits:", f"{test(TP[\'main\'], \'C\', \'A\')[\'p\']:.6f}")\n'+a.replace("\\n",""))
open(p,"w").write(s)
E
ls schema* docs/*schema* 2>/dev/null; grep -rn "measured\|assumed\|deviations" tools/entry.py | head -20; find . -name "*.json" -path "*schema*" -not -path "./executed/*" | head; grep -n "^findings" -A60 attempts/fouke-2025-01.yaml | head -70; grep -n "deviations:" -A8 attempts/fouke-2025-01.yaml | head -30
cat > $TMPDIR/p.py <<'E'
# exact p of the C-A test from the executed table (rounded to 3 decimals there), for orientation only
import re,numpy as np
from scipy import stats
t=open(__import__("os").environ["TMPDIR"]+"/run1.txt").read().split("Main analysis, percent signal change:")[1].splitlines()[2:11]
v=np.array([[float(x) for x in l.split()[1:4]] for l in t]); v=v[~np.isnan(v[:,0])]
print(stats.ttest_rel(v[:,2],v[:,0]))
E
$TMPDIR/v/e/bin/python $TMPDIR/p.py; sed -n '/Main analysis, percent signal/,/##### /p' $TMPDIR/run1.txt; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
AssertionError
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
./tools/api_schemas/common.schema.json
./tools/api_schemas/author.schema.json
./tools/api_schemas/attempt.schema.json
./tools/api_schemas/dataset.schema.json
./tools/api_schemas/index.schema.json
./tools/api_schemas/paper.schema.json
./schemas/paper-match.schema.json
./schemas/entry.schema.json
./schemas/record.schema.json
./schemas/attempt.schema.json
244:findings:
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import os, yaml, textwrap
T=os.environ["TMPDIR"]
p=T+"/cells.py"; s=open(p).read()
new=r'''print("\\nThe main p-value with more digits:", f"{test(TP['main'], 'C', 'A')['p']:.5f}")'''+"\n"
a=r'print("\\nParticipants with C above A, main:"'
if "more digits" not in s:
    assert s.count(a)==1; s=s.replace(a,new+a.replace(r"\\n","")); open(p,"w").write(s)
NB="reproduce_perronnet_2017.ipynb"
# ---- shared deviations
SOFT=("AutoMRI, the paper's proprietary SPM8 pipeline (Methods, fMRI data analysis), cannot be run here. The same steps are written in Python, with ANTs for "
      "coregistration and normalization. Where the individual peak falls depends on this registration, because the atlas region that limits the search is carried into each participant's images. With an earlier "
      "ANTs release (antspyx 0.5.3, not run in this notebook) the peaks of some participants moved.")
SOFTG="AutoMRI, the paper's proprietary SPM8 pipeline (Methods, fMRI data analysis), cannot be run here. The same steps are written in Python, with ANTs for coregistration and normalization."
MISS="The EEG-NF BOLD run of xp102, also this participant's first NF run, is not in the dataset, so tests with condition A or NF1 have 8 participants, or 7 with MI_pre, where the paper has 9 and 8."
EXC="Which participant was excluded is not stated (Methods, Offline analysis says one of the two without MI_pre and MI_post, for motion). xp101, who moved more, is left out; leaving out xp104 is shown."
TIME="Block onsets come from the EEG markers, as those in the events tables do not fit the recordings. The events tables' onsets, and blocks counted from volume 0, are shown as variants."
RO="The paper leaves open the averaging in time, the smoothing, the mirror plane and the search area of the left M1 peak. The main analysis takes the criterion's first reading of each (no averaging over volumes, no smoothing, the midline of the image grid, the left precentral gyrus), and the others are shown."
PO="The paper leaves open the left motor area, the smoothing of the averaged signal and the scope of the z-scores. The main analysis takes the criterion's first reading of each (left precentral gyrus, no smoothing, z-scores over all values, which leaves the tests as on the raw values), and the others are shown."
GR=("Assumed, as the paper does not settle it: the FWE correction is at voxel level. \"FWE correction (p < 0.05 with cluster size > 10 voxels)\" is how SPM reports a voxel-level threshold with an extent threshold. "
    "The group model is a one-sample t-test on the participants' contrast images, and regions are those of the AAL atlas. The cluster-level, mixed effects and Brodmann readings are shown.")
EX2=EXC+" Condition A has 8 participants, as the BOLD run of xp102 is missing."
EL=("The bipolar derivation, the power window and the rule for removing segments are not given. The main analysis uses FC1 - CP1 and FC2 - CP2, 1 s segments, and drops segments above 100 microvolt peak to peak "
    "(an assumption, set before any result was seen). The other readings are shown.")
EC="The authors' corrected EEG in the dataset is used. It was low-passed at 50 Hz, so the paper's 8 to 30 Hz filter is applied here."
CS=("The band the CSP is computed on, the power window, the rule for removing segments and the scope of the z-scores are not given. The main analysis uses 8 to 12 Hz, 1 s segments, a limit of 100 microvolt peak to peak "
    "(an assumption, set before any result was seen) and z-scores over all values. The other readings are shown.")
Q_G="For the paper's authors: was the FWE correction at voxel or cluster level, with which group model, and with which atlas were regions named?"
def A(x): return "Assumed: "+x
C={}
def c(i,o,assumed,result,notes,dev): C[i]=dict(o=o,a=assumed,r=result,n=notes,d=dev)
W={"r":"reproduced","p":"partially reproduced","n":"not reproduced"}
lowp="With nine participants the voxel-level threshold is t = 14.2, and the highest t of the localizer map is 17.4, with 5 voxels above the threshold, too few for a cluster of more than 10."
c("fig4-motor-execution","n",1,
 "No cluster survives the voxel-level threshold in the localizer map. "+lowp+" Under the cluster-level reading M1 (602 voxels left, 22 right), premotor cortex (615 and 138) and cerebellum (249 and 687) are all active and the claim would be reproduced. The outcome therefore rests on the assumption about the correction's level.",
 None,[SOFTG,GR,EX2,TIME])
c("fig4-execution-imagery-similar","n",1,
 "No map has a surviving cluster at voxel level, so premotor cortex is active in none. Under the cluster-level reading it is active in all four maps (left: 615, 87, 489 and 452 voxels for the localizer, A, B and C) and the claim would be reproduced. Even there the overlap of the localizer with the NF maps is small (Dice 0.08, 0.04 and 0.10), and the unthresholded maps correlate at 0.30 to 0.38.",
 None,[SOFTG,GR,EX2,TIME,"The paper gives no measure of similarity. The rule is the claims file's reading of the word."])
c("fig4-all-nf-premotor-sma","n",1,
 "None of the 12 cases holds a surviving voxel at voxel level. Under the cluster-level reading all 12 do, with 87 to 679 voxels in premotor cortex and 88 to 383 in SMA, and the claim would be reproduced.",
 None,[SOFTG,GR,EX2,TIME])
c("fig4-fmri-feedback-right-network","n",1,
 "None of the 10 cases holds a surviving voxel at voxel level. Under the cluster-level reading 8 of 10 do, which would be partially reproduced: B lacks the right inferior parietal lobule and the right supramarginal gyrus. EEG-NF activates all five regions at that level, so the maps do not show this network to be specific to fMRI feedback.",
 None,[SOFTG,GR,EX2,TIME])
c("fig4-fmri-nf-insula-visual","n",1,
 "Neither region holds a surviving voxel at voxel level in B. Under the cluster-level reading both do (left insula 154 voxels, right visual cortex 133) and the claim would be reproduced. At that level A has none in either region, and C has 145 and 11.",
 None,[SOFTG,GR,EX2,TIME])
c("fig4-bimodal-m1-mtg-ipl","n",1,
 "None of the three regions holds a surviving voxel at voxel level in C. Under the cluster-level reading all three do (right M1 410 voxels, right middle temporal gyrus 541, left inferior parietal lobule 55) and the claim would be reproduced. At that level A also activates right M1 (181) and left inferior parietal lobule (214), and B right M1 (218) and middle temporal gyrus (165).",
 None,[SOFTG,GR,EX2,TIME])
c("fig4-bimodal-more-widespread","n",1,
 "At voxel level no map has a surviving cluster, so C does not exceed A or B. This says little about extent. Under the cluster-level reading C has 6699 voxels in 8 clusters, against 2489 in 5 for A and 2842 in 7 for B, and the claim would be reproduced. That holds with the same eight participants in every map (4375 against 2489 and 1553), but not against B when xp104 is excluded in place of xp101 (8778 against 9467).",
 None,[SOFTG,GR,EX2,TIME,"All three counts are zero in the main analysis, a case the criterion does not mention. It is applied as written: C has no more voxels than A or B."])
RQ="For the paper's authors: which participant was excluded, and how were the left motor area, the smoothing and the block onsets set?"
c("fig5-fmri-laterality-nf1","r",0,
 "The NF1 mean is +0.315% (SD 0.241), t(7) = 3.69, p = 0.0078, with 8 participants. Every reading gives p < 0.05, the weakest p = 0.0229.",
 None,[SOFT,MISS,EXC,TIME,RO])
c("fig5-fmri-laterality-declines","n",0,
 "NF1 is above NF3 by 0.053% (SD 0.203), t(7) = 0.74, p = 0.48. No reading comes below p = 0.15.",
 None,[SOFT,MISS,EXC,TIME,RO])
c("fig5-fmri-laterality-no-condition-difference","r",0,
 "No pair of conditions differs: A - B +0.039 (p = 0.67), B - C +0.010 (p = 0.90), A - C +0.033 (p = 0.64), and none does in any reading. The ANOVA gives F(2, 14) = 0.14, p = 0.87. The standard deviation exceeds the mean in C only (A 0.294, SD 0.287; B 0.222, SD 0.206; C 0.212, SD 0.356).",
 None,[SOFT,MISS,EXC,TIME,RO])
c("fig5-eeg-nf-right-m1-negative","p",1,
 "In A the right region's mean is negative (-0.103%, p = 0.27) and laterality is higher than in C (0.294 against 0.212), but the left mean (+0.191%, p = 0.15) is farther from zero than the right one. When the peak is searched in the precentral and postcentral gyri, all three conditions hold and the claim would be reproduced. Neither region differs significantly from zero.",
 None,[SOFT,MISS,EXC,TIME,"Assumed, as the paper does not define the search area: the left M1 peak is searched in the left precentral gyrus, the gyrus that holds M1. "+RO])
c("fig9-fmri-laterality-nf1-above-mipre","n",0,
 "NF1 is above MI_pre by 0.124% (SD 0.215), t(6) = 1.52, p = 0.18, with 7 participants. No reading comes below p = 0.1.",
 "In development runs with an earlier ANTs release (not run in this notebook) the main analysis gave p = 0.064 and two readings p < 0.05, so the outcome depends on the registration.",[SOFT,MISS,EXC,TIME,RO])
c("fig6-anova-condition","p",1,
 "F(2, 14) = 3.23, p = 0.070, with means of 0.435% (A), 0.508% (B) and 0.591% (C) over 8 participants. With the 8 mm smoothed images p = 0.042, which would be reproduced. With z-scores within each participant p = 0.11, and with the two other block timings p = 0.17 and 0.28, which would not.",
 "In development runs with an earlier ANTs release (not run in this notebook) the main analysis gave p = 0.037, so the outcome depends on the registration.",[SOFT,MISS,EXC,A("block timing from the EEG markers. ")+TIME,A("the criterion's first readings, since the Methods call the averaged signal only registered. ")+PO])
c("fig6-bimodal-above-eeg-nf","p",1,
 "C is above A by 0.155% (SD 0.186), t(7) = 2.36, p = 0.0501, and higher in 7 of 8 participants. The result sits on the threshold. The wider motor area (p = 0.016), smoothed images (p = 0.047) and z-scores within each participant (p = 0.016) would give reproduced. The two other block timings (p = 0.11 and 0.10) would give not reproduced.",
 None,[SOFT,MISS,EXC,A("block timing from the EEG markers. ")+TIME,A("the criterion's first readings, since the Methods call the averaged signal only registered. ")+PO])
c("fig6-fmri-nf-not-above-eeg-nf","r",1,
 "B is above A by 0.073% (SD 0.139), t(7) = 1.49, p = 0.18, not significant, and not a tendency at p < 0.1 as in the paper. If xp104 was the excluded participant, p = 0.0498 and the claim would not be reproduced. B and C do not differ either (p = 0.27).",
 None,[SOFT,MISS,A("the excluded participant is xp101. ")+EXC,TIME,PO])
c("fig6-nf-above-mipre","n",1,
 "B is above MI_pre by 0.060% (p = 0.36) and C by 0.119% (p = 0.25), with 8 participants. With the events tables' timing B gives p = 0.0492 and C p = 0.10, which would be partially reproduced. EEG-NF does not differ from MI_pre (p = 0.85).",
 None,[SOFT,EXC,A("block timing from the EEG markers. ")+TIME,PO])
c("fig6-bimodal-above-mipost","n",1,
 "C is above MI_post by 0.151% (SD 0.327), t(7) = 1.31, p = 0.23. The wider motor area (p = 0.024) and the smoothed images (p = 0.026) would give reproduced. Without xp106, whose MI_post stops after 55 volumes, p = 0.19.",
 None,[SOFT,"The MI_post image of xp106 has 55 of 106 volumes, so its value comes from the blocks those volumes hold.",EXC,TIME,A("the criterion's first readings, since the Methods call the averaged signal only registered. ")+PO])
c("fig6-first-runs-above-mipre","n",0,
 "NF1 is above MI_pre by 0.053% (p = 0.19, 7 participants) and NF2 by 0.040% (p = 0.55, 8 participants). No reading gives p < 0.05 for either run. NF3 is not above MI_pre either (p = 0.34).",
 None,[SOFT,MISS,EXC,TIME,PO])
c("fig9-posthoc-fmri-nf-above-zero","r",0,
 "All three means are above zero: A +0.435% (p = 0.0006), B +0.548% (p = 0.0004), C +0.619% (p = 0.0001). Every reading agrees. The region is picked for its task response in runs that include these ones, so a value above zero is partly built in.",
 None,[SOFT,MISS,EXC,TIME,PO])
c("fig7-eeg-laterality-nf2","n",1,
 "The NF2 mean is +0.047 (SD 0.078), t(8) = 1.81, p = 0.11. The derivations C3 - Cz and C4 - Cz (p = 0.019) and C1 and C2 alone (p = 0.027) would give reproduced.",
 None,[EC,EXC,"Assumed, as the paper names no electrodes: \"a bipolar derivation around C1\" (Methods, Real-time data processing) is the pair in front of and behind C1 and C2, the usual form for mu power. "+EL])
c("fig7-eeg-laterality-improves-ns","r",0,
 "NF3 is above NF1 by 0.036 (p = 0.22), and no pair of runs differs (NF2 - NF1 p = 0.15, NF3 - NF2 p = 0.60). Every reading agrees.",
 None,[EC,EXC,EL])
c("fig7-eeg-laterality-no-condition-difference","r",0,
 "No pair of conditions differs: A - B +0.014 (p = 0.59), B - C -0.029 (p = 0.22), A - C -0.016 (p = 0.35), and none does in any reading. The ANOVA gives F(2, 16) = 0.98, p = 0.40. The standard deviation exceeds the mean in each condition.",
 None,[EC,EXC,EL])
c("discussion-asymmetric-tendency","r",1,
 "From NF1 to NF3 fMRI laterality changes by -0.053% (p = 0.48) and EEG laterality by +0.036 (p = 0.22), the directions the paper gives. Neither is significant, and fMRI laterality falls in 5 of 8 participants. With blocks counted from volume 0 the fMRI change is +0.005%, which would be partially reproduced.",
 None,[SOFT,MISS,EXC,A("block timing from the EEG markers. ")+TIME,EC,EL])
c("fig9-posthoc-eeg-nf-above-zero","r",1,
 "All three means are above zero: A +0.756, B +0.604 (both p < 0.0001), C +0.871 (p = 0.013). Without removal of large segments A gives p = 0.097 and the claim would be partially reproduced. The filter is chosen to make this difference large: with labels shuffled within pairs of blocks the mean is 0.387 under the claim's seed, and all three tests are significant in 22% of shuffles. The true mean is above that of all 200 shuffles under each of the five seeds, so there is a task effect beyond the filter's choice.",
 "Over the five seeds the mean of the shuffled values is 0.381 to 0.390, and all three tests are significant in 22 to 28% of shuffles. The outcome does not use the shuffles.",[EC,EXC,A("a rule for removing segments. ")+CS,"xp101, xp104 and xp109 have no EEG of MI_pre and MI_post, so their filters come from the NF runs."])
c("fig8-posthoc-eeg-no-difference","r",1,
 "None of the six pairs differs; the smallest p is 0.078 (A - B). The ANOVAs give F(2, 16) = 1.01, p = 0.39 over conditions and F(2, 16) = 0.91, p = 0.42 over runs. With z-scores within each participant A - B gives p = 0.048 and the claim would not be reproduced.",
 None,[EC,EXC,A("z-scores over all values together, the plain meaning of the legend's \"standardized to z-scores\". ")+CS])
c("fig8-eeg-nf-above-no-nf","n",1,
 "A is above MI_pre by 0.211 (p = 0.31) and above MI_post by 0.239 (p = 0.12), with 7 participants. With the CSP computed on 8 to 30 Hz the p-values are 0.056 and 0.076, which would be partially reproduced.",
 None,[EC,EXC,A("the CSP is computed on 8 to 12 Hz, since the filters are to separate mu power. ")+CS])
c("fig8-fmri-nf-above-no-nf","n",0,
 "B is above MI_pre by 0.097 (p = 0.40) and above MI_post by 0.125 (p = 0.087), with 7 participants. No reading gives p < 0.05 for either comparison.",
 None,[EC,EXC,CS])
c("fig8-bimodal-above-mipre","n",1,
 "C is above MI_pre by 0.438 (SD 1.113), t(6) = 1.04, p = 0.34. Most of the difference comes from xp105 (C 3.04 against 0.10); without this participant it is 0.021 (p = 0.76). With the CSP computed on 8 to 30 Hz p = 0.059, which would be partially reproduced. C does not differ from MI_post (p = 0.24).",
 None,[EC,EXC,A("the CSP is computed on 8 to 12 Hz, since the filters are to separate mu power. ")+CS])
c("fig8-nf-runs-above-mipre","n",1,
 "NF1, NF2 and NF3 are above MI_pre by 0.454, 0.128 and 0.164 (p = 0.32, 0.27 and 0.43), with 7 participants. With the CSP computed on 8 to 30 Hz NF1 gives p = 0.027 and the claim would be partially reproduced.",
 None,[EC,EXC,A("the CSP is computed on 8 to 12 Hz, since the filters are to separate mu power. ")+CS])
c("fig8-nf3-above-mipost","n",1,
 "NF3 is above MI_post by 0.192 (SD 0.346), t(6) = 1.47, p = 0.19. With the CSP computed on 8 to 30 Hz (p = 0.059) or without removal of large segments (p = 0.071) the claim would be partially reproduced. NF1 and NF2 are not above MI_post either (p = 0.22 and 0.081).",
 None,[EC,EXC,A("the CSP is computed on 8 to 12 Hz, since the filters are to separate mu power, and large segments are removed. ")+CS])
c("fig9-imagery-without-nf-above-zero","p",0,
 "The fMRI part holds: MI_pre +0.541% (p = 0.0032) and MI_post +0.509% (p = 0.0006). The EEG part does not: MI_pre +0.547 (p = 0.0011) and MI_post +0.518 (p = 0.0010) are also above zero, where the paper finds neither significant. Every reading gives this outcome. The filter's choice raises the EEG values above zero to some degree, as the shuffles above show.",
 None,[SOFT,EXC,TIME,PO,EC,CS])
Qs={"questionnaire-one-task":"Whether the bimodal run felt like two tasks","questionnaire-fmri-easier":"Which signal was easier to control","questionnaire-equal-attention":"Attention to both dimensions of the feedback","questionnaire-fmri-update-slow":"Whether the fMRI update was slow"}
res={i:f"**Result: {W[x['o']]}{', resting on an assumption' if x['a'] else ''}.** {x['r']}" for i,x in C.items()}
claims=[k["id"] for k in yaml.safe_load(open("claims/perronnet-2017.yaml"))["claims"]]
assert set(claims)==set(C)|set(Qs)
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
def cap(i): return "Blocked: data missing" if i in Qs else W[C[i]["o"]].capitalize()+(" (assumption)" if C[i]["a"] else "")
n={k:sum(x["o"]==k for x in C.values()) for k in "rpn"}
print(n,"assumed",sum(x["a"] for x in C.values()))
S=f"""## Summary

{n['r']} claims are reproduced, {n['p']} partially reproduced, {n['n']} not reproduced and {len(Qs)} blocked. "(assumption)" marks an outcome that a reading of an open method detail, or another block timing, would change.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {i} | {cap(i)} |" for i in claims)+f"""

{SENT}

How the results stand together:

- fMRI laterality is above zero in the first NF run, as in the paper, but it does not fall significantly by the third. EEG laterality shows no differences between conditions or runs, as in the paper.
- Motor fMRI activation is above zero in every NF condition. It is highest in the bimodal condition, and its difference from EEG-NF sits at p = 0.0501.
- The added value of NF over imagery without it is not found, in fMRI or in EEG. The means point in the paper's direction, but the tests have 7 or 8 participants and are not significant.
- No group map has a cluster that survives a voxel-level correction. At cluster level most of the paper's regions appear.

How the analysis differs from the paper's:

- AutoMRI (SPM8) is replaced by the same steps in Python, with ANTs for the registration. The registration matters: with an earlier ANTs release (development runs, not run here) some participants' peaks moved, fig6-anova-condition gave p = 0.037, and fig9-fmri-laterality-nf1-above-mipre p = 0.064.
- xp102 has no EEG-NF image, so fMRI tests with A or NF1 have one participant fewer.
- Block onsets come from the EEG markers and not from the events tables.
- The paper leaves open the excluded participant, the level of the FWE correction, the atlas, the left motor area, the smoothing, the mirror plane, the EEG derivation, the rule for removing segments, the CSP's band and the scope of the z-scores. The readings of each are shown for every claim they touch.

What was found about the dataset:

- The EEG-NF BOLD run of xp102 is absent from all six snapshots (cell `finding-missing-bold`).
- The MI_post image of xp106 stops after 55 volumes, while its EEG has all five task blocks (`finding-short-mipost`).
- The events tables start the first block 2 s after the first volume in every run. The EEG markers put it within 1 s in the localizer and EEG-NF runs and 2.6 to 3.3 s after it in the others (`finding-block-onsets`).
- The motion file of xp101's MI_pre is a copy of the localizer's, and that run does not exist (`finding-motion-copy`).
- The stored BOLD scores use a region found anew in each run, which moves by more than 10 mm in 6 of 10 participants. The stored EEG scores use a Laplacian around C3, where the README says C1 (`finding-stored-scores`).
- There are no questionnaire answers (`finding-no-questionnaire`).
"""
res["SUMMARY"]=S
yaml.safe_dump(res,open(T+"/results.yaml","w"),width=100000,allow_unicode=True)
# ---- attempt
out=[]
OPEN_G=Q_G
for i in claims:
    if i in Qs:
        out.append(dict(claim=i,outcome="blocked",blocked_by="data_missing",notebook=NB,output="finding-no-questionnaire",
          notes="The dataset holds no questionnaire answers. No file name suggests one, participants.tsv has only age and sex, and the README does not mention it. The paper prints counts and names no deposit of the answers, so they are not public that this attempt could find."))
        continue
    x=C[i]; d=dict(claim=i,outcome={"r":"reproduced","p":"partially_reproduced","n":"not_reproduced"}[x["o"]])
    if x["a"]: d["assumed"]=True
    d.update(notebook=NB,output="claim:"+i)
    q=""
    if x["a"]:
        q=" "+(Q_G if i.startswith("fig4") else {"fig5-eeg-nf-right-m1-negative":"For the paper's authors: in which area was the left M1 peak searched?",
          "fig6-anova-condition":"For the paper's authors: was the averaged signal smoothed, over what were z-scores taken, and how were block onsets set?",
          "fig6-bimodal-above-eeg-nf":"For the paper's authors: what was the left motor area, was the averaged signal smoothed, over what were z-scores taken, and how were block onsets set?",
          "fig6-fmri-nf-not-above-eeg-nf":"For the paper's authors: which participant was excluded?",
          "fig6-nf-above-mipre":"For the paper's authors: how were block onsets set?",
          "fig6-bimodal-above-mipost":"For the paper's authors: what was the left motor area, and was the averaged signal smoothed?",
          "fig7-eeg-laterality-nf2":"For the paper's authors: which electrodes formed the bipolar derivation around C1 and C2?",
          "discussion-asymmetric-tendency":"For the paper's authors: how were block onsets set?",
          "fig9-posthoc-eeg-nf-above-zero":"For the paper's authors: by what rule were segments affected by motion removed?",
          "fig8-posthoc-eeg-no-difference":"For the paper's authors: over what were the z-scores taken?",
          "fig8-nf3-above-mipost":"For the paper's authors: on which band was the CSP computed, and by what rule were segments affected by motion removed?"}.get(i,"For the paper's authors: on which band was the CSP computed?"))
    d["notes"]=x["r"]+(" "+x["n"] if x["n"] else "")+q
    d["deviations"]=x["d"]
    out.append(d)
def F(kind,statement,**k): return dict(kind=kind,**{a:b for a,b in k.items() if a in("about","severity")},statement=statement,**{a:b for a,b in k.items() if a not in("about","severity")})
ALL=["1.0.0","1.0.1","1.0.2","2.0.0","2.0.1","2.0.2"]
fi=[
F("data_missing","The BOLD image of the EEG-NF run of sub-xp102 is absent, in every published snapshot. The run was made: its raw and corrected EEG, motion parameters and NF scores are in the dataset, and the paper uses it. Every fMRI comparison with EEG-NF, or with the first NF run, loses this participant.",severity="major",notebook=NB,output="finding-missing-bold",versions=ALL),
F("data_missing","The MI_post BOLD image of sub-xp106 has 55 volumes, where the other participants have 106. The EEG of the same run has all five task blocks but 56 scanner triggers, so the scan seems to have stopped about half way. The stored motion file of the run has 106 rows and so does not belong to this image. Nothing in the dataset mentions it.",severity="major",notebook=NB,output="finding-short-mipost"),
F("metadata_error","The events tables give 2 s as the onset of the first rest block in every run. The scanner triggers and block markers in the raw EEG put it 0.04 to 0.9 s after the first volume in the localizer and EEG-NF runs, and 2.6 to 3.3 s after it in the others. Blocks last slightly more than 20 s, so the last task onset is 0.4 to 1.6 s earlier than in the tables in the first group and 1.1 to 2.8 s later in the second. The README says to discard the first two volumes, which are 4 s and not 2 s, while the stored BOLD scores fit the images best from volume 0 in 23 of the 27 runs matched to their own image.",severity="major",notebook=NB,output="finding-block-onsets"),
F("metadata_error","The motion parameter file of the MI_pre run of sub-xp101 is identical to that of the participant's localizer run. This participant has no MI_pre run.",severity="minor",notebook=NB,output="finding-motion-copy"),
F("data_missing","The answers to the questionnaire the paper reports (Results, Questionnaire) are not in the dataset. Four of the paper's findings cannot be tested.",severity="major",notebook=NB,output="finding-no-questionnaire"),
F("metadata_error","The stored NF scores are not the indices the paper describes, and the README does not say so. The BOLD scores use regions found separately in each NF run, whose left region moves by more than 10 mm between runs in 6 of 10 participants, where the paper uses one region from the localizer. The filter stored with the EEG scores is a Laplacian around C3, where the README says C1 and the paper a bipolar derivation around C1. The localizer regions used during the experiment are not in the dataset.",severity="minor",notebook=NB,output="finding-stored-scores"),
F("metadata_insufficient","The dataset does not say which participant the paper excluded for motion, nor in which order each participant made the NF runs. The order can be worked out from the acquisition times. No marker in the corrected EEG flags the segments removed for motion.",severity="minor",notebook=NB,output="sanity"),
F("methods_unavailable","Group maps. The paper does not say whether the FWE correction was at voxel or cluster level, which mixed effects model was used, or with which atlas regions were named. With a voxel-level correction no cluster survives here in any map, and at cluster level most of the named regions do. Which was used?"),
F("methods_unavailable","fMRI measures. The paper does not say which of the two participants without MI_pre and MI_post was excluded, in which area the left M1 peak and the strongest left motor cluster were searched, whether the averaged signal was smoothed, how the region was mirrored, how block onsets were set against the volumes, or over what the z-scores were taken. The outcomes of several Figure 5 and Figure 6 claims change with these. What was done?"),
F("methods_unavailable","EEG measures. The paper does not name the electrodes of the bipolar derivation around C1 and C2, the rule for removing segments affected by motion, or the band on which the CSP filters were computed. The NF2 laterality is significant with C3 - Cz and with C1 and C2 alone but not with FC1 - CP1, and several Figure 8 claims come closer to the paper with a CSP on 8 to 30 Hz. What was used?"),
F("paper_inconsistency","The NF1 fMRI laterality test is t(8) = 4.4832, p = 0.0020 in the Results and Figure 9, and t(8) = 4.1067, p = 0.0026 in the legend of Figure 5. The ANOVA is given as F(2, 8) = 5.4, p = 0.0162, a p-value that belongs to F(2, 16). The NF2 EEG laterality has p = 0.0441 with t(8) = 2.3389, whose two-sided p is 0.048. The legend of Figure 4 prints p > 0.05 for the threshold."),
F("paper_inconsistency","The Discussion (paragraph 3) says that the change of the NF features between runs was not significant, while the Results and Figure 9 give fMRI laterality in NF1 against NF3 as p = 0.0103."),
]
att=dict(schema_version=3,id="perronnet-2017-01",
 datasets=[dict(archive="openneuro",id="ds002336",version="2.0.2",doi="10.18112/openneuro.ds002336.v2.0.2",relation="primary")],
 paper="doi:10.3389/fnhum.2017.00193",date="2026-12-31",entry="perronnet-2017",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),
   runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52891095334")),
 inputs=[dict(what="Atlas images that name brain regions, AAL and the Talairach Brodmann areas, from the data files of the Python package atlasreader. The paper names regions and Brodmann areas and gives no atlas.",source="PyPI, atlasreader 0.3.2, pinned with its hash in requirements.lock.txt"),
         dict(what="The ICBM152 2009 template and its masks at 2 mm, used as the MNI space the paper normalizes to, from the data files of the Python package nilearn.",source="PyPI, nilearn 0.14.1, pinned with its hash in requirements.lock.txt")],
 outcomes=out,findings=fi)
class D(yaml.SafeDumper):
    ignore_aliases=lambda self,d: True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
from datetime import date
att["date"]=date(2026,12,31)
yaml.dump(att,open("attempts/perronnet-2017-01.yaml","w"),Dumper=D,sort_keys=False,width=100,allow_unicode=True)
short={"fig4-motor-execution":"Clenching the hand activates M1, premotor cortex and cerebellum","fig4-execution-imagery-similar":"Execution and imagery activate similar networks","fig4-all-nf-premotor-sma":"All NF conditions activate premotor cortex and SMA on both sides","fig4-fmri-feedback-right-network":"Conditions with fMRI feedback activate a right frontal and parietal network","fig4-fmri-nf-insula-visual":"fMRI-NF activates left insula and right visual cortex","fig4-bimodal-m1-mtg-ipl":"Bimodal NF activates right M1, right MTG and left IPL","fig4-bimodal-more-widespread":"Activations are most widespread in bimodal NF","fig5-fmri-laterality-nf1":"fMRI laterality is above zero in the first NF run","fig5-fmri-laterality-declines":"fMRI laterality is higher in the first NF run than in the third","fig5-fmri-laterality-no-condition-difference":"fMRI laterality does not differ between conditions","fig5-eeg-nf-right-m1-negative":"In EEG-NF right M1 is negative and left M1 near zero","fig9-fmri-laterality-nf1-above-mipre":"fMRI laterality is higher in the first NF run than before NF","fig6-anova-condition":"Motor fMRI activation depends on the condition","fig6-bimodal-above-eeg-nf":"Motor fMRI activation is higher in bimodal NF than in EEG-NF","fig6-fmri-nf-not-above-eeg-nf":"Motor fMRI activation is not higher in fMRI-NF than in EEG-NF","fig6-nf-above-mipre":"fMRI-NF and bimodal NF exceed imagery before NF (fMRI)","fig6-bimodal-above-mipost":"Bimodal NF exceeds imagery after NF (fMRI)","fig6-first-runs-above-mipre":"The first two NF runs exceed imagery before NF (fMRI)","fig9-posthoc-fmri-nf-above-zero":"Motor fMRI activation is above zero in every NF condition","fig7-eeg-laterality-nf2":"EEG laterality is above zero in the second NF run","fig7-eeg-laterality-improves-ns":"EEG laterality rises over the runs, not significantly","fig7-eeg-laterality-no-condition-difference":"EEG laterality does not differ between conditions","discussion-asymmetric-tendency":"Over the runs EEG laterality rises while fMRI laterality falls","fig9-posthoc-eeg-nf-above-zero":"The post-hoc EEG measure is above zero in every NF condition","fig8-posthoc-eeg-no-difference":"The post-hoc EEG measure does not differ between conditions or runs","fig8-eeg-nf-above-no-nf":"EEG-NF exceeds imagery without NF (EEG)","fig8-fmri-nf-above-no-nf":"fMRI-NF exceeds imagery without NF (EEG)","fig8-bimodal-above-mipre":"Bimodal NF exceeds imagery before NF (EEG)","fig8-nf-runs-above-mipre":"Each NF run exceeds imagery before NF (EEG)","fig8-nf3-above-mipost":"The third NF run exceeds imagery after NF (EEG)","fig9-imagery-without-nf-above-zero":"Without NF, fMRI activation is above zero and the EEG measure is not",**Qs}
R=f"""# Perronnet et al. (2017) from OpenNeuro ds002336

Tests the findings of [Perronnet et al. (2017)](https://doi.org/10.3389/fnhum.2017.00193) on
[OPENNEURO:ds002336](https://openneuro.org/datasets/ds002336/versions/2.0.2), snapshot 2.0.2, which
holds the simultaneous EEG and fMRI of ten participants. They imagined moving their right hand
without neurofeedback (NF) and with EEG, fMRI and combined (bimodal) NF.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {short[i]} | {cap(i)} |" for i in claims)+f"""

"(assumption)" marks an outcome that another reading of a method detail the paper leaves open, or
another block timing, would change. The seven group map claims rest on reading the paper's FWE
correction as a voxel-level one. At cluster level most of the regions the paper names are active.

{textwrap.fill(SENT,96)}

Checks made on the data: the files of each run, the run order on two clocks, the block timing
against the scanner triggers, the stored motion parameters and BOLD scores against the images, and
the units, rate and blocks of the corrected EEG. The problems found, the reasons for each outcome
and the differences from the paper's method are in the attempt record,
[`attempts/perronnet-2017-01.yaml`](../../attempts/perronnet-2017-01.yaml).

- `reproduce_perronnet_2017.ipynb`: the analysis. It takes about 25 minutes, most of it the fMRI
  pipeline, with four participants at once and about 3 GB of memory for each.
- `xp1.py`: loading the files from the snapshot, the fMRI pipeline, the group maps, and the
  laterality and post-hoc measures. Its comments say where each parameter comes from. Other notebooks
  on this dataset can import it.
"""
open("entries/perronnet-2017/README.md","w").write(R)
E
sed -i 's/runtime_minutes: 35/runtime_minutes: 25/' entries/perronnet-2017/entry.yaml
python $TMPDIR/gen.py && python $TMPDIR/build.py && rm -rf entries/perronnet-2017/__pycache__
python tools/entry.py check entries/perronnet-2017; grep -nE "—|–|[Rr]ather" attempts/perronnet-2017-01.yaml entries/perronnet-2017/{README.md,entry.yaml,xp1.py} ; python - <<'E'
import json
nb=json.load(open("entries/perronnet-2017/reproduce_perronnet_2017.ipynb"))
for c in nb["cells"]:
    s="".join(c["source"])
    if "—" in s or "rather" in s.lower(): print("HIT",s[:200])
    if c["cell_type"]=="markdown" and "**" in s and not s.startswith("**Result"): print("BOLD",s[:80])
E
grep -n "Brodmann\|ICBM\|template" entries/perronnet-2017/xp1.py | head -20
sed -n "/'claim:fig5-fmri-laterality-declines'/,/#####.*condition-diff/p" $TMPDIR/run1.txt; sed -n "/claim:fig9-fmri-laterality-nf1-above-mipre'/,/^$/p" $TMPDIR/run1.txt; sed -n "/claim:fig5-eeg-nf-right-m1/,/#####.*mipre/p" $TMPDIR/run1.txt; grep "MIpost  \|motorloc  " $TMPDIR/run1.txt | head; date -u
```

```
{'r': 9, 'p': 4, 'n': 18} assumed 21
error: attempts/perronnet-2017-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
337:def template():
338:    """nilearn's bundled skull-stripped ICBM152 2009a T1 at 2 mm, SPM8's default voxel size."""
339:    from nilearn.datasets import load_mni152_template
340:    im = load_mni152_template(resolution=2)
345:    """Rigid T1 to mean EPI, then affine and SyN of the T1's brain to the template. Returns functions
348:    tpl, tA = template()
355:    # an affine pass with the EPI's brain mask carries the template's own brain mask to the T1
370:    """An atlas bundled with the atlasreader package, on the 2 mm template grid, with its labels."""
375:    tpl, tA = template()
387:# The paper names regions and Brodmann areas without an atlas. [assumption] Reading (a) is the AAL
388:# atlas; reading (b) is the Brodmann labelling of the Talairach atlas, with the areas the paper prints
394:    """{reading: {region: {side: mask}}} on the 2 mm template grid."""
395:    tpl, tA = template()
404:    B = lambda ns, s: np.isin(b, [lb[f"Brodmann_area_{n}"] for n in ns]) & side[s]
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,40p attempts/perronnet-2017-01.yaml; grep -n "yaml" tools/entry.py | head
```

```
protocol: pilot-20
runner:
platform: GitHub Actions
url: https://github.com/encorescience/encore-registry/actions/runs/52891095334
inputs:
-
what: Atlas images that name brain regions, AAL and the Talairach Brodmann areas, from the data files
of the Python package atlasreader. The paper names regions and Brodmann areas and gives no atlas.
source: PyPI, atlasreader 0.3.2, pinned with its hash in requirements.lock.txt
-
what: The ICBM152 2009 template and its masks at 2 mm, used as the MNI space the paper normalizes to,
from the data files of the Python package nilearn.
source: PyPI, nilearn 0.14.1, pinned with its hash in requirements.lock.txt
outcomes:
-
claim: fig4-motor-execution
outcome: not_reproduced
assumed: true
notebook: reproduce_perronnet_2017.ipynb
output: claim:fig4-motor-execution
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i '/def increase_indent/d' $TMPDIR/gen.py; python $TMPDIR/gen.py && python $TMPDIR/build.py; rm -rf entries/perronnet-2017/__pycache__; python tools/entry.py check entries/perronnet-2017; grep -nE "—|–|[Rr]ather" attempts/perronnet-2017-01.yaml; sed -n 25,75p attempts/perronnet-2017-01.yaml; cat entries/perronnet-2017/README.md
```

```
{'r': 9, 'p': 4, 'n': 18} assumed 21
0 error(s)
    of the Python package atlasreader. The paper names regions and Brodmann areas and gives no atlas.
  source: PyPI, atlasreader 0.3.2, pinned with its hash in requirements.lock.txt
- what: The ICBM152 2009 template and its masks at 2 mm, used as the MNI space the paper normalizes to,
    from the data files of the Python package nilearn.
  source: PyPI, nilearn 0.14.1, pinned with its hash in requirements.lock.txt
outcomes:
- claim: fig4-motor-execution
  outcome: not_reproduced
  assumed: true
  notebook: reproduce_perronnet_2017.ipynb
  output: claim:fig4-motor-execution
  notes: 'No cluster survives the voxel-level threshold in the localizer map. With nine participants the
    voxel-level threshold is t = 14.2, and the highest t of the localizer map is 17.4, with 5 voxels above
    the threshold, too few for a cluster of more than 10. Under the cluster-level reading M1 (602 voxels
    left, 22 right), premotor cortex (615 and 138) and cerebellum (249 and 687) are all active and the
    claim would be reproduced. The outcome therefore rests on the assumption about the correction''s level.
    For the paper''s authors: was the FWE correction at voxel or cluster level, with which group model,
    and with which atlas were regions named?'
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/gen.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("the main analysis gave p = 0.064 and two readings p < 0.05, so the outcome depends on the registration.","the claim was partially reproduced, so the outcome depends on the registration.")
r("the main analysis gave p = 0.037, so the outcome depends on the registration.","the claim was reproduced, so the outcome depends on the registration.")
r("some participants' peaks moved, fig6-anova-condition gave p = 0.037, and fig9-fmri-laterality-nf1-above-mipre p = 0.064.","some participants' peaks moved, fig6-anova-condition was reproduced, and fig9-fmri-laterality-nf1-above-mipre partially reproduced.")
open(p,"w").write(s)
E
python $TMPDIR/gen.py && python $TMPDIR/build.py; rm -rf entries/perronnet-2017/__pycache__
time python tools/entry.py all entries/perronnet-2017 2>&1 | tail -4
python $TMPDIR/txt.py executed/perronnet-2017/reproduce_perronnet_2017.ipynb > $TMPDIR/run2.txt; diff $TMPDIR/run1.txt $TMPDIR/run2.txt; date -u
```

```
<persisted-output>
Output too large (56.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/60779846-d075-4cf2-8d97-a06aa2d65993/tool-results/bt83w769u.txt

Preview (first 2KB):
{'r': 9, 'p': 4, 'n': 18} assumed 21
Installed kernelspec registry-perronnet-2017 in executed/perronnet-2017/.venv/share/jupyter/kernels/registry-perronnet-2017
0 error(s)
pass  reproduce_perronnet_2017.ipynb  (1364 s)

real	23m4.248s
user	66m15.567s
sys	1m17.354s
559,568c559,568
< xp101  39.813862       [-38.400002, -18.200001, 63.0]       [41.900002, -17.299999, 66.0]  [37.700001, -17.799999, 61.099998]  10.860263  4.465034  True  [-43.799999, -0.3, 51.799999]                   [191, 174, 24]
< xp102  26.292467  [-39.900002, -20.700001, 55.799999]  [38.200001, -18.299999, 58.599998]       [40.400002, -20.0, 54.099998]   9.756391  4.562368  True  [-42.900002, -2.9, 52.900002]                   [206, 208, 17]
< xp103  18.704782       [-33.799999, -15.9, 60.299999]            [32.900002, -14.4, 61.0]  [33.200001, -16.200001, 61.099998]  13.100766  4.778274  True        [-57.299999, 4.9, 31.4]                   [213, 240, 24]
< xp104  27.192856       [-30.299999, -15.0, 66.400002]            [30.1, -15.9, 66.300003]            [30.1, -15.9, 66.300003]   6.638308  4.698119  True             [-51.5, 6.9, 15.4]                   [202, 230, 27]
< xp105  21.413233       [-41.0, -17.200001, 52.400002]       [42.299999, -18.799999, 56.0]                 [40.5, -16.6, 52.0]  17.833828  4.754778  True   [-55.700001, 0.0, 37.200001]                   [224, 238, 21]
< xp106  28.909588  [-43.700001, -17.299999, 58.400002]       [42.700001, -21.6, 58.700001]       [44.599998, -17.0, 58.700001]   8.294533  4.711636  True        [-29.4, 0.5, 45.200001]                   [221, 242, 27]
< xp107  27.712307            [-40.099998, -14.1, 59.5]            [44.0, -17.1, 57.799999]       [39.599998, -14.8, 58.200001]  14.579707  4.697099  True        [-61.2999
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/readings-summary/,$p' $TMPDIR/run2.txt > $TMPDIR/s2; sed -n '/readings-summary/,$p' $TMPDIR/run1.txt | diff - $TMPDIR/s2; grep -A2 "^main  " $TMPDIR/run2.txt | head -60; sed -n 305,384p entries/perronnet-2017/xp1.py; grep -n "seed" entries/perronnet-2017/xp1.py; P=$(ls -d executed/perronnet-2017/.venv/lib/python3*/site-packages/ants); grep -rn "seed\|THREADS" $P/registration/registration.py | head -20; grep -n "roi\[\|lat-left\|_ants\|normalize(" entries/perronnet-2017/xp1.py; date -u
```

```
5c5
<       differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (reproduced), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
---
>       differs: cluster-level FWE (partially), cluster + Brodmann (partially), cluster + mixed effects (partially), cluster + xp104 excluded (partially), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
7c7
<       differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (reproduced), cluster + xp104 excluded (partially), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
---
>       differs: cluster-level FWE (partially), cluster + Brodmann (partially), cluster + mixed effects (partially), outside the text: p<0.001 unc. (partially), outside the text: fixed effects (reproduced)
11c11
<       differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (reproduced), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
---
>       differs: cluster-level FWE (partially), cluster + Brodmann (partially), cluster + mixed effects (partially), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
13c13
<       differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (partially), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
---
>       differs: cluster-level FWE (partially), cluster + Brodmann (partially), cluster + mixed effects (partially), cluster + xp104 excluded (partially), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
15c15
<       differs: xp104
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
P=$(ls -d executed/perronnet-2017/.venv/lib/python3*/site-packages/ants); cat $P/config.py 2>/dev/null | head -60; grep -rn "_random_seed\|def set_ants_determin\|ANTS_RANDOM_SEED" $P --include=*.py | head -20; grep -n "random_seed\|\*\*kwargs\|sampl" $P/registration/registration.py | head -40; sed -n 386,560p entries/perronnet-2017/xp1.py; date -u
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
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 690,760p entries/perronnet-2017/xp1.py; cat $TMPDIR/dev.py | head -60; ls -la $TMPDIR $TMPDIR/v | head -60
```

```
"dropped": float(np.mean(dropped)), "weights": w}


def load_mat73(blob, field):
    """One numeric field of a stored score file (MATLAB 7.3)."""
    import h5py
    with h5py.File(io.BytesIO(blob)) as h:
        g = [k for k in h if not k.startswith("#")][0]
        return h[f"{g}/{field}"][()]


# --- group maps -------------------------------------------------------------------------------------

def group_map(R, task, exclude, model="t", coarse=False, only=None):
    """Second-level TASK > REST map. `model` is "t" (one-sample t-test on the contrast images), "mfx"
    (mixed effects with the first-level variances) or "ffx" (fixed effects, outside the paper's
    description, for scale). `coarse` averages pairs of slices, giving the acquired 2 x 2 x 4 mm. Returns
    maps of the voxels that survive at voxel level (k > 10) and at cluster level (p < 0.001 uncorrected,
    SPM's usual height, then cluster p < 0.05 FWE)."""
    S = [s for s in R if s != exclude and task in R[s]["con"] and (only is None or s in only)]
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/perronnet-2017/xp1.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''def normalize(mean, mask, affine, t1, t1_affine):
    """Rigid T1 to mean EPI, then affine and SyN of the T1's brain to the template. Returns functions
    taking arrays from EPI to MNI space and back."""
    import ants
    tpl, tA = template()
    fix = _ants(tpl, tA)
    epi, em = _ants(mean, affine), _ants(ndimage.binary_dilation(mask, iterations=1), affine)
    T1 = ants.resample_image(_ants(t1, t1_affine), (2, 2, 2), False, 0)
    T1 = ants.n4_bias_field_correction(T1, shrink_factor=2)
''','''def prepare_t1(t1, t1_affine):
    """The T1 at 2 mm, corrected for the bias field."""
    import ants
    T1 = ants.resample_image(_ants(t1, t1_affine), (2, 2, 2), False, 0)
    return ants.n4_bias_field_correction(T1, shrink_factor=2)


def normalize(mean, mask, affine, T1, seed):
    """Rigid T1 to mean EPI, then affine and SyN of the T1's brain to the template. Returns functions
    taking arrays from EPI to MNI space and back, and the transform files ANTs wrote.

    ANTs samples the images at random points for its rigid and affine steps, so the result depends on
    `seed`. The seed has to be set for the whole package: ants.registration ignores one it is given."""
    import ants
    ants.config.set_ants_deterministic(True, seed)
    tpl, tA = template()
    fix = _ants(tpl, tA)
    epi, em = _ants(mean, affine), _ants(ndimage.binary_dilation(mask, iterations=1), affine)
''')
r(', random_seed=1)',')',3)
r('''    reg = ants.registration(fix, T1 * m, "Affine")''','''    aff = ants.registration(fix, T1 * m, "Affine")''')
r('_ants(tpl > 0.05, tA), reg["invtransforms"]','_ants(tpl > 0.05, tA), aff["invtransforms"]')
r('''    return to_mni, to_epi

''','''    return to_mni, to_epi, {f for x in (rig, aff, reg) for f in x["fwdtransforms"] + x["invtransforms"]}

''')
r('''volume 0 starts}, {path: file}). Returns contrast images in MNI space and region series."""''','''volume 0 starts}, {path: file}, [registration seeds]). Returns, for each seed, contrast images in MNI
    space and region series. Everything before the registration is the same for all seeds."""''')
r("s, onsets, files = job","s, onsets, files, seeds = job")
r('''    to_mni, to_epi = normalize(mean_epi, mask, affine, np.asarray(t1.dataobj, np.float32), t1.affine)
    vol =''','''    T1 = prepare_t1(np.asarray(t1.dataobj, np.float32), t1.affine)
    vol =''')
r('''    out = {"subject": s, "shapes": shapes, "motion": motion, "con": {}, "var": {}, "roi": {}, "runs": {},
           "mask": to_mni(mask.astype(np.float32)) > 0.5, "epi": to_mni(mean_epi)}
''','')
r('''    tmaps = {}
    for k in smo:''','''    tmaps, con, var = {}, {}, {}
    for k in smo:''')
r('''            out["con"][k], out["var"][k] = to_mni(vol(e)), to_mni(vol(v))''','''            con[k], var[k] = vol(e), vol(v)''')
r('''    out["concat"] = {"runs": im_runs,''','''    concat = {"runs": im_runs,''')
i=s.index("    # regions in the participant's space\n"); j=s.index("# --- fMRI measures from the region series")
s=s[:i]+'''    return [_in_mni(s, seed, T1, mean_epi, mask, affine, raw, smo, con, var, tmaps, tc, keep)
            | {"subject": s, "shapes": shapes, "motion": motion, "concat": concat} for seed in seeds]


def _in_mni(s, seed, T1, mean_epi, mask, affine, raw, smo, con, var, tmaps, tc, keep):
    """What depends on the registration: contrast images in MNI space, and the regions and their series."""
    to_mni, to_epi, tmp = normalize(mean_epi, mask, affine, T1, seed)
    out = {"seed": seed, "con": {k: to_mni(x) for k, x in con.items()}, "var": {k: to_mni(x) for k, x in var.items()},
           "roi": {}, "runs": {}, "mask": to_mni(mask.astype(np.float32)) > 0.5}
'''+s[i:j].replace('''    out["seconds"] = time.time() - t0
''','''    for f in tmp:
        if os.path.exists(f):
            os.remove(f)
''')+s[j:]
r("    t0 = time.time()\n    nii","    nii")
open(p,"w").write(s)
E
cat > $TMPDIR/t1.py <<'E'
import os,sys,time,pickle,resource
for k in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS","OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,"entries/perronnet-2017"); import xp1,zlib
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
import numpy as np
S0=zlib.crc32(b"perronnet-2017/fig4-motor-execution")%2**31
def job(seeds):
    f=xp1.list_files(); s="xp105"; on={"motorloc":20.1+40*np.arange(8),"MIpre":22.9+40*np.arange(5)}
    a=time.time(); o=xp1.process_subject((s,on,f,seeds)); return time.time()-a,[(x["roi"],float(x["con"]["motorloc"].sum())) for x in o]
if __name__=="__main__":
    print("seed",S0)
    with ProcessPoolExecutor(3,mp_context=get_context("spawn")) as ex:
        for t,o in ex.map(job,[[S0],[S0],[S0,S0+1000]]):
            print(round(t),[(q[1],q[0]["lat-pre"]["left"],q[0]["post-pre"]["mni"]) for q in o])
E
time executed/perronnet-2017/.venv/bin/python -W ignore $TMPDIR/t1.py; ls $TMPDIR | grep -c "^tmp"; date -u
```

```
seed 1429616327
239 [(19851.265625, [-42.70000076293945, -17.700000762939453, 53.29999923706055], [-53.79999923706055, 1.0, 37.70000076293945])]
226 [(19851.265625, [-42.70000076293945, -17.700000762939453, 53.29999923706055], [-53.79999923706055, 1.0, 37.70000076293945])]
237 [(19851.265625, [-42.70000076293945, -17.700000762939453, 53.29999923706055], [-53.79999923706055, 1.0, 37.70000076293945]), (20474.32421875, [-42.79999923706055, -16.299999237060547, 53.20000076293945], [-54.29999923706055, 2.5, 37.599998474121094])]

real	4m1.525s
user	11m23.404s
sys	0m9.339s
159
Thu Dec 31 05:15:58 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix2.py <<'E'
import os
p=os.environ["TMPDIR"]+"/cells.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''Seeds: The only random draws are the label shuffles that give the common spatial pattern (CSP) measure a reference. Their seed is taken from the claim. ANTs registration runs with a fixed seed.''',
'''Seeds: ANTs picks random sample points when it registers the images, and this moves some regions and changes some fMRI outcomes. All fMRI claims share one registration, seeded from the first of them (fig4-motor-execution, reduced to 31 bits as ANTs needs), and it is repeated with that seed plus 1000, 2000, 3000 and 4000. The outcome is the one under the first seed, and every fMRI claim shows all five. The label shuffles that give the common spatial pattern (CSP) measure a reference take their own claim's seed.''')
r('''small = {p: files[p]''','''SEEDS = [(zlib.crc32(b"perronnet-2017/fig4-motor-execution") + a) % 2**31 for a in (0, 1000, 2000, 3000, 4000)]
small = {p: files[p]''')
r("if xp1.bold_path(s, t) in files}, small) for s in SUBJECTS]","if xp1.bold_path(s, t) in files}, small, SEEDS) for s in SUBJECTS]")
r('''    R = {r["subject"]: r for r in ex.map(xp1.process_subject, jobs)}
print(f"fMRI of {len(R)} participants in''','''    done = list(ex.map(xp1.process_subject, jobs))
RS = [{r[k]["subject"]: r[k] for r in done} for k in range(5)]          # one set of results for each registration seed
R = RS[0]
del done
print("Registration seeds:", SEEDS)
print(f"fMRI of {len(R)} participants in''')
r('''# --- tables of the measures''','''print("\\\\nHow far the registration seed moves the regions: largest distance (mm) between the five peaks")
span = lambda s, k, f: max(np.linalg.norm(np.subtract(a[s]["roi"][k][f], b[s]["roi"][k][f])) for a in RS for b in RS)
print(pd.DataFrame({s: {"left M1 peak": span(s, "lat-pre", "left"), "strongest left motor voxel": span(s, "post-pre", "mni")} for s in SUBJECTS}).T.round(1).to_string())

# --- tables of the measures''')
# seeds in tables
r('''def lat(images="raw", mirror="grid", area="pre", avg3=False, timing="markers", exclude="xp101", part=0):
    return fmri_table(lambda s, t:''','''def lat(images="raw", mirror="grid", area="pre", avg3=False, timing="markers", exclude="xp101", part=0, R=R):
    return fmri_table(lambda s, t:''')
r('''def post(images="raw", area="pre", timing="markers", exclude="xp101", zscore=False):''','''def post(images="raw", area="pre", timing="markers", exclude="xp101", zscore=False, R=R):''')
r('''TEL, TEP = {n''','''TLS, TPS = [{n: lat(**k, R=q) for n, k in LAT.items()} for q in RS], [{n: post(**k, R=q) for n, k in POST.items()} for q in RS]
TEL, TEP = {n''')
r('''summary = {}
def readings(''','''summary, seeds = {}, {}
def by_seed(claim, outcomes, detail):
    """The main analysis under the five registration seeds, then the outcome of every reading under each."""
    seeds[claim] = [o["main"] for o in outcomes]
    print("\\\\nMain analysis under each registration seed:")
    for a, o, d in zip((0, 1000, 2000, 3000, 4000), outcomes, detail):
        print(f"  seed +{a:<5d} {d} -> {o['main']}")
    if len(outcomes[0]) > 1:
        print("Outcome of each reading under the five seeds:")
        for n in outcomes[0]:
            print(f"  {n:32s} {', '.join(o[n] for o in outcomes)}")
def readings(''')
r('''            if k not in ("reading", "outcome"):
                print(f"      {k:14s} {v}")
''','''            if k not in ("reading", "outcome"):
                print(f"      {k:14s} {v}")
    sets = TLS if tables is TL else TPS if tables is TP else None
    if sets:
        by_seed(claim, [{n: rule([test(d, *t) for t in tests]) for n, d in q.items() if n not in skip} for q in sets],
                [" | ".join(f"{' - '.join(t)} {show(test(q['main'], *t))}" for t in tests) for q in sets])
''')
# group maps
r('''        k = (t, kw.get("exclude", "xp101"), kw.get("model", "t"), kw.get("coarse", False))
        if k not in GM:
            GM[k] = xp1.group_map(R, t, k[1], k[2], k[3])
''','''        k = (t, kw.get("exclude", "xp101"), kw.get("model", "t"), kw.get("coarse", False))
        if k not in GM:
            GM[k] = xp1.group_map(R, t, k[1], k[2], k[3])
''')
r('''    rows.append({"reading": n, **{m: f"{int(x[level].sum())} in {x[level + '_n']}" for m, x in g.items()}})
''','''    rows.append({"reading": n, **{m: f"{int(x[level].sum())} in {x[level + '_n']}" for m, x in g.items()}})
FIRST = GM                                         # maps under the first registration seed
GMS = [GM] + [{(t, "xp101", "t", False): xp1.group_map(q, t, "xp101") for t in MAPS} for q in RS[1:]]
''')
r('''voxels above {x['above']}")

def hits''','''voxels above {x['above']}")
print("\\\\nSurviving voxels in MLOC/A/B/C under the five registration seeds:")
for level in ("voxel", "cluster"):
    print(f"  {level + ' level':14s}", ", ".join("/".join(str(int(q[t, 'xp101', 't', False][level].sum())) for t in MAPS) for q in GMS))

def hits''')
r('''def region_claim(claim, rule):
    summary[claim] = {n: rule(n) for n in VAR}
    print("\\\\nOutcome of the criterion:", *(f"  {k:32s} {v}" for k, v in summary[claim].items()), sep="\\\\n")
''','''def region_claim(claim, rule):
    global GM
    summary[claim] = {n: rule(n) for n in VAR}
    print("\\\\nOutcome of the criterion:", *(f"  {k:32s} {v}" for k, v in summary[claim].items()), sep="\\\\n")
    out = []
    for GM in GMS:                                 # the rule reads GM
        out.append({n: rule(n) for n in ("main", "cluster-level FWE")})
    GM = FIRST
    seeds[claim] = [o["main"] for o in out]
    print("\\\\nUnder the five registration seeds:", *(f"  {n:32s} {', '.join(o[n] for o in out)}" for n in out[0]), sep="\\\\n")
''')
# custom cells
r('''summary["fig5-eeg-nf-right-m1-negative"] = {}
for n, k in LAT.items():
    L, Rt, I = lat(**k, part=1), lat(**k, part=2), TL[n]
    l, r = L["A"].mean(), Rt["A"].mean()
    k2 = int(abs(l) < abs(r)) + int(I["A"].mean() > I["C"].mean())
    o = "reproduced" if r < 0 and k2 == 2 else "partially" if r < 0 and k2 == 1 else "not"
    summary["fig5-eeg-nf-right-m1-negative"][n] = o
    print(f"{n:30s} left {show(test(L, 'A'))} | right {show(test(Rt, 'A'))} | laterality A {I['A'].mean():.3f}, C {I['C'].mean():.3f}, paired A-C {test(I, 'A', 'C')['mean']:+.3f} -> {o}")
''','''def right_negative(n, q):
    k = LAT[n]
    L, Rt, I = lat(**k, part=1, R=RS[q]), lat(**k, part=2, R=RS[q]), TLS[q][n]
    l, r = L["A"].mean(), Rt["A"].mean()
    k2 = int(abs(l) < abs(r)) + int(I["A"].mean() > I["C"].mean())
    o = "reproduced" if r < 0 and k2 == 2 else "partially" if r < 0 and k2 == 1 else "not"
    return o, f"left {show(test(L, 'A'))} | right {show(test(Rt, 'A'))} | laterality A {I['A'].mean():.3f}, C {I['C'].mean():.3f}, paired A-C {test(I, 'A', 'C')['mean']:+.3f}"
rn = [{n: right_negative(n, q) for n in LAT} for q in range(5)]
summary["fig5-eeg-nf-right-m1-negative"] = {n: v[0] for n, v in rn[0].items()}
for n, (o, text) in rn[0].items():
    print(f"{n:30s} {text} -> {o}")
by_seed("fig5-eeg-nf-right-m1-negative", [{n: v[0] for n, v in q.items()} for q in rn], [q["main"][1] for q in rn])
''')
r('''summary["fig6-anova-condition"] = {}
for n, d in TP.items():
    a = xp1.rm_anova(d[list("ABC")])
    o = "reproduced" if a["p"] < .05 else "partially" if a["p"] < .1 else "not"
    summary["fig6-anova-condition"][n] = o
    print(f"{n:30s} F{a['df']} = {a['F']:.2f}, p = {a['p']:.4f}, n = {a['n']}, means {', '.join(f'{c} {d[c][d.A.notna()].mean():.3f}' for c in 'ABC')} -> {o}")
''','''def anova(d):
    a = xp1.rm_anova(d[list("ABC")])
    o = "reproduced" if a["p"] < .05 else "partially" if a["p"] < .1 else "not"
    return o, f"F{a['df']} = {a['F']:.2f}, p = {a['p']:.4f}, n = {a['n']}, means {', '.join(f'{c} {d[c][d.A.notna()].mean():.3f}' for c in 'ABC')}"
an = [{n: anova(d) for n, d in q.items()} for q in TPS]
summary["fig6-anova-condition"] = {n: v[0] for n, v in an[0].items()}
for n, (o, text) in an[0].items():
    print(f"{n:30s} {text} -> {o}")
by_seed("fig6-anova-condition", [{n: v[0] for n, v in q.items()} for q in an], [q["main"][1] for q in an])
''')
r('''print(summary["discussion-asymmetric-tendency"])
''','''print(summary["discussion-asymmetric-tendency"])
fs = [{n: test(d, "NF3", "NF1") for n, d in q.items()} for q in TLS]
by_seed("discussion-asymmetric-tendency", [{n: rule(r, g["main"]) for n, r in q.items()} for q in fs], ["fMRI " + show(q["main"]) for q in fs])
''')
r('''print(summary["fig9-imagery-without-nf-above-zero"])
''','''print(summary["fig9-imagery-without-nf-above-zero"])
fs = [{n: [test(d, k) for k in ("pre", "post")] for n, d in q.items() if n != "z within participant"} for q in TPS]
by_seed("fig9-imagery-without-nf-above-zero", [{n: rule(x, E0["main"]) for n, x in q.items()} for q in fs], ["fMRI pre | post " + " | ".join(show(x) for x in q["main"]) for q in fs])
''')
r('''print(f"\\\\nNotebook time''','''print("\\\\nMain outcome of the fMRI claims under the five registration seeds:")
for c, o in seeds.items():
    print(f"  {c:46s} {'differs' if len({x.split(' (')[0] for x in o}) > 1 else 'same   '} {', '.join(x.split(' (')[0] for x in o)}")
print(f"\\\\nNotebook time''')
open(p,"w").write(s)
E
cp $TMPDIR/cells.py $TMPDIR/cells.bak; python $TMPDIR/fix2.py && python - <<'E'
import os
p=os.environ["TMPDIR"]+"/dev.py"; s=open(p).read()
s=s.replace('''G["R"]={s:pickle.load(open(f"{W}/r_{s}.pkl","rb")) for s in G["SUBJECTS"]}; continue''','''G["RS"]=pickle.load(open(f"{W}/rs.pkl","rb")); G["R"]=G["RS"][0]; continue''')
open(p,"w").write(s)
E
rm -f $TMPDIR/results.yaml; python $TMPDIR/build.py; rm -f $TMPDIR/tmp*Warp.nii.gz $TMPDIR/tmp*GenericAffine.mat
# one pass over the cached pickles to test the notebook code: five identical seeds, layout only
cat > $TMPDIR/mk.py <<'E'
import pickle,os
W=os.environ["TMPDIR"]+"/v"; R={f"xp{i}":pickle.load(open(f"{W}/r_xp{i}.pkl","rb")) for i in range(101,111)}
R1={s:dict(R[s]) for s in R}; pickle.dump([R]*3+[R1]*2,open(W+"/rs.pkl","wb"))
E
$TMPDIR/v/e/bin/python $TMPDIR/mk.py && $TMPDIR/v/e/bin/python -W ignore $TMPDIR/dev.py > $TMPDIR/dev2.txt 2>&1; tail -45 $TMPDIR/dev2.txt; grep -n -A12 "Main analysis under each" $TMPDIR/dev2.txt | head -30; date -u
```

```
differs: none
discussion-asymmetric-tendency: reproduced
      differs: fMRI variant: events.tsv timing (partially), fMRI variant: blocks from volume 0 (partially)
fig9-posthoc-eeg-nf-above-zero: reproduced
      differs: no removal (partially)
fig8-posthoc-eeg-no-difference: reproduced
      differs: z within participant (not)
fig8-eeg-nf-above-no-nf: not
      differs: CSP on 8-30 Hz (partially)
fig8-fmri-nf-above-no-nf: not
      differs: none
fig8-bimodal-above-mipre: not
      differs: CSP on 8-30 Hz (partially)
fig8-nf-runs-above-mipre: not
      differs: CSP on 8-30 Hz (partially)
fig8-nf3-above-mipost: not
      differs: CSP on 8-30 Hz (partially), no removal (partially)
fig9-imagery-without-nf-above-zero: partially
      differs: none

[... 57 more lines not kept]
```

**Agent**

The notebook code works with the five-seed layout, tested here on placeholder data. Now the full clean run with the real seeds.

**Agent calls Bash**

```bash
rm -rf entries/perronnet-2017/__pycache__; python tools/entry.py all entries/perronnet-2017 2>&1 | tail -3; python $TMPDIR/txt.py executed/perronnet-2017/reproduce_perronnet_2017.ipynb > $TMPDIR/run3.txt; sed -n '/readings-summary/,$p' $TMPDIR/run3.txt; date -u
```

**Agent calls Bash**

```bash
sed -n "/#####.*fmri-run/,/#####.*finding-short/p" $TMPDIR/run3.txt; grep -n -A3 "best match is" $TMPDIR/run3.txt; sed -n "/How far the reg/,/#####.*claim:fig5-fmri-laterality-nf1/p" $TMPDIR/run3.txt | cut -c1-260
```

**Agent calls Bash**

```bash
sed -n "/#####.*claim:fig5-fmri-laterality-nf1/,/#####.*claim:fig6-fmri-nf-not/p" $TMPDIR/run3.txt
```

**Agent calls Bash**

```bash
sed -n "/#####.*claim:fig6-fmri-nf-not/,/#####.*claim:fig7-eeg-laterality-nf2/p" $TMPDIR/run3.txt; sed -n "/#####.*claim:discussion/,/^\[/p" $TMPDIR/run3.txt | head -45; sed -n "/#####.*claim:fig9-imagery/,/#####.*finding-no/p" $TMPDIR/run3.txt
```

```
Installed kernelspec registry-perronnet-2017 in executed/perronnet-2017/.venv/share/jupyter/kernels/registry-perronnet-2017
0 error(s)
pass  reproduce_perronnet_2017.ipynb  (1679 s)
##### ['readings-summary']
fig4-motor-execution: not
      differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (reproduced), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-execution-imagery-similar: not
      differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (reproduced), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-all-nf-premotor-sma: not
      differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (reproduced), cluster + xp104 excluded (partially), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-fmri-feedback-right-network: not
      differs: cluster-level FWE (partially), cluster + Brodmann (partially), cluster + mixed effects (partially), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (partially), outside the text: fixed effects (reproduced)
fig4-fmri-nf-insula-visual: not
      differs: cluster-level FWE (partially), cluster + Brodmann (partially), cluster + mixed effects (reproduced), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-bimodal-m1-mtg-ipl: not
      differs: cluster-level FWE (reproduced), cluster + Brodmann (reproduced), cluster + mixed effects (partially), cluster + xp104 excluded (reproduced), outside the text: p<0.001 unc. (reproduced), outside the text: fixed effects (reproduced)
fig4-bimodal-more-widespread: not (A 0, B 0, C 0)
      differs: cluster-level FWE (reproduced (A 2186, B 2286, C 5951)), clus
[... 74 more lines not kept]
```

```
##### ['fmri-run']
Registration seeds: [1429616327, 1429617327, 1429618327, 1429619327, 1429620327]
fMRI of 10 participants in 25 min
##### ['sanity']
Volumes per run (paper: 160, 100, 200, 200, 200, 100 plus a few):
       motorloc  MIpre  eegNF  fmriNF  eegfmriNF  MIpost
xp101       163   <NA>    205     210        210    <NA>
xp102       166    108   <NA>     210        210     106
xp103       166    106    210     210        210     106
xp104       166   <NA>    210     210        210    <NA>
xp105       166    106    210     210        210     106
xp106       166    106    210     210        210      55
xp107       166    106    210     210        210     106
xp108       166    106    210     210        210     106
xp109       166    106    210     210        210     106
xp110       166    106    210     210        210     106

Mean framewise displacement (mm), stored parameters | this realignment:
          motorloc        MIpre        eegNF       fmriNF    eegfmriNF       MIpost
xp101  0.16 | 0.27      0.16 |   0.34 | 0.49  0.21 | 0.31  0.27 | 0.40          NaN
[... 303 more lines not kept]
```

```
##### ['claim:fig5-fmri-laterality-nf1']
main                           -> reproduced
      NF1 vs 0       +0.314 (SD 0.231) t(7)=3.84 p=0.0064
xp104 excluded                 -> reproduced
      NF1 vs 0       +0.272 (SD 0.262) t(7)=2.93 p=0.0219
3-volume average               -> reproduced
      NF1 vs 0       +0.322 (SD 0.234) t(7)=3.90 p=0.0059
8 mm smoothed                  -> reproduced
      NF1 vs 0       +0.259 (SD 0.201) t(7)=3.65 p=0.0082
anatomical mirror              -> reproduced
      NF1 vs 0       +0.293 (SD 0.226) t(7)=3.68 p=0.0079
peak in pre+postcentral        -> reproduced
      NF1 vs 0       +0.207 (SD 0.178) t(7)=3.29 p=0.0134
variant: events.tsv timing     -> reproduced
      NF1 vs 0       +0.299 (SD 0.229) t(7)=3.70 p=0.0077
variant: blocks from volume 0  -> reproduced
      NF1 vs 0       +0.278 (SD 0.218) t(7)=3.61 p=0.0086

Main analysis under each registration seed:
  seed +0     NF1 +0.314 (SD 0.231) t(7)=3.84 p=0.0064 -> reproduced
[... 227 more lines not kept]
```

```
##### ['claim:fig6-fmri-nf-not-above-eeg-nf']
main                           -> reproduced
      B - A          +0.059 (SD 0.119) t(7)=1.40 p=0.2047
xp104 excluded                 -> reproduced
      B - A          +0.065 (SD 0.110) t(7)=1.68 p=0.1375
wider motor area               -> reproduced
      B - A          -0.012 (SD 0.127) t(7)=-0.26 p=0.7992
8 mm smoothed                  -> reproduced
      B - A          +0.039 (SD 0.091) t(7)=1.21 p=0.2646
z within participant           -> reproduced
      B - A          +0.278 (SD 1.287) t(7)=0.61 p=0.5601
variant: events.tsv timing     -> reproduced
      B - A          +0.073 (SD 0.143) t(7)=1.44 p=0.1943
variant: blocks from volume 0  -> reproduced
      B - A          +0.070 (SD 0.151) t(7)=1.32 p=0.2271

Main analysis under each registration seed:
  seed +0     B - A +0.059 (SD 0.119) t(7)=1.40 p=0.2047 -> reproduced
  seed +1000  B - A +0.087 (SD 0.161) t(7)=1.53 p=0.1708 -> reproduced
  seed +2000  B - A +0.054 (SD 0.133) t(7)=1.15 p=0.2885 -> reproduced
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix3.py <<'E'
import os,re
p=os.environ["TMPDIR"]+"/gen.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
i=s.index("SOFT=("); j=s.index("SOFTG=")
s=s[:i]+'''SOFT=("AutoMRI, the paper's proprietary SPM8 pipeline (Methods, fMRI data analysis), cannot be run here. The same steps are written in Python, with ANTs for "
      "coregistration and normalization. ANTs samples the images at random points, so the atlas region that limits the peak search, and with it some peaks, moves with the seed. "
      "One registration serves all fMRI claims, seeded from fig4-motor-execution, and it is repeated under four more seeds.")
'''+s[j:]
s=s.replace('''def c(i,o,assumed,result,notes,dev): C[i]=dict(o=o,a=assumed,r=result,n=notes,d=dev)''','''def c(i,o,assumed,result,notes,dev,sens=0): C[i]=dict(o=o,a=assumed,r=result,n=notes,d=dev,s=sens)''')
i=s.index('lowp="With nine'); j=s.index('c("fig7-eeg-laterality-nf2"')
new=r'''lowp="With nine participants the voxel-level threshold is t = 14.1. The highest t of the localizer map is 18.0, but only 7 voxels are above the threshold, too few for a cluster of more than 10."
S5=" The outcome is the same under all five registration seeds"
c("fig4-motor-execution","n",1,
 "No cluster survives the voxel-level threshold in the localizer map. "+lowp+" Under the cluster-level reading M1 (482 voxels, all left), premotor cortex (482, all left) and cerebellum (336 left, 589 right) are active and the claim would be reproduced. The outcome therefore rests on the assumption about the correction's level."+S5+".",
 None,[SOFTG,GR,EX2,TIME])
c("fig4-execution-imagery-similar","n",1,
 "No map has a surviving cluster at voxel level, so premotor cortex is active in none. Under the cluster-level reading it is active in all four maps (left: 482, 96, 363 and 277 voxels for the localizer, A, B and C) and the claim would be reproduced. Even there the overlap of the localizer with the NF maps is small (Dice 0.05, 0.04 and 0.06), and the unthresholded maps correlate at 0.30 to 0.37."+S5+".",
 None,[SOFTG,GR,EX2,TIME,"The paper gives no measure of similarity. The rule is the claims file's reading of the word."])
c("fig4-all-nf-premotor-sma","n",1,
 "None of the 12 cases holds a surviving voxel at voxel level. Under the cluster-level reading all 12 do, with 60 to 525 voxels in premotor cortex and 78 to 311 in SMA, and the claim would be reproduced."+S5+". The cluster-level reading would be partially reproduced under one of them.",
 None,[SOFTG,GR,EX2,TIME])
c("fig4-fmri-feedback-right-network","n",1,
 "None of the 10 cases holds a surviving voxel at voxel level. Under the cluster-level reading 7 of 10 do, which would be partially reproduced: B lacks the right inferior parietal lobule, supramarginal gyrus and superior temporal gyrus. EEG-NF activates all five regions at that level, so the maps do not show this network to be specific to fMRI feedback."+S5+".",
 None,[SOFTG,GR,EX2,TIME])
c("fig4-fmri-nf-insula-visual","n",1,
 "Neither region holds a surviving voxel at voxel level in B. Under the cluster-level reading the left insula does (157 voxels) and the right visual cortex does not, which would be partially reproduced. At that level A has none in either region, and C has 202 and 21."+S5+". The cluster-level reading would be reproduced under two of them.",
 None,[SOFTG,GR,EX2,TIME])
c("fig4-bimodal-m1-mtg-ipl","n",1,
 "None of the three regions holds a surviving voxel at voxel level in C. Under the cluster-level reading all three do (right M1 342 voxels, right middle temporal gyrus 393, left inferior parietal lobule 62) and the claim would be reproduced. At that level A also activates right M1 (60) and left inferior parietal lobule (208), and B right M1 (199)."+S5+".",
 None,[SOFTG,GR,EX2,TIME])
c("fig4-bimodal-more-widespread","n",1,
 "At voxel level no map has a surviving cluster, so C does not exceed A or B. This says little about extent. Under the cluster-level reading C has 5951 voxels in 7 clusters, against 2186 in 5 for A and 2286 in 4 for B, and the claim would be reproduced. That holds with the same eight participants in every map (3645 against 2186 and 1060), but not against B when xp104 is excluded in place of xp101 (7632 against 8102)."+S5+", at either level.",
 None,[SOFTG,GR,EX2,TIME,"All three counts are zero in the main analysis, a case the criterion does not mention. It is applied as written: C has no more voxels than A or B."])
c("fig5-fmri-laterality-nf1","r",0,
 "The NF1 mean is +0.314% (SD 0.231), t(7) = 3.84, p = 0.0064, with 8 participants. Every reading gives p < 0.05, the weakest p = 0.022."+S5+" (mean 0.269 to 0.332%, p at most 0.0064).",
 None,[SOFT,MISS,EXC,TIME,RO])
c("fig5-fmri-laterality-declines","n",0,
 "NF1 is above NF3 by 0.060% (SD 0.200), t(7) = 0.85, p = 0.42. No reading comes below p = 0.25."+S5+" (difference 0.058 to 0.068%, p at least 0.42).",
 None,[SOFT,MISS,EXC,TIME,RO])
c("fig5-fmri-laterality-no-condition-difference","r",0,
 "No pair of conditions differs: A - B +0.036 (p = 0.69), B - C +0.007 (p = 0.93), A - C +0.026 (p = 0.71), and none does in any reading. The ANOVA gives F(2, 14) = 0.11, p = 0.90. The standard deviation exceeds the mean in C only (A 0.282, SD 0.271; B 0.214, SD 0.203; C 0.207, SD 0.350)."+S5+" (p at least 0.47).",
 None,[SOFT,MISS,EXC,TIME,RO])
c("fig5-eeg-nf-right-m1-negative","p",1,
 "In A the right region's mean is negative (-0.078%, p = 0.40) and laterality is higher than in C (0.282 against 0.207), but the left mean (+0.204%, p = 0.17) is farther from zero than the right one. When the peak is searched in the precentral and postcentral gyri, all three conditions hold and the claim would be reproduced. Neither region differs significantly from zero."+S5+" (right -0.106 to -0.077%, left 0.168 to 0.204%).",
 None,[SOFT,MISS,EXC,TIME,"Assumed, as the paper does not define the search area: the left M1 peak is searched in the left precentral gyrus, the gyrus that holds M1. "+RO])
c("fig9-fmri-laterality-nf1-above-mipre","n",0,
 "NF1 is above MI_pre by 0.131% (SD 0.202), t(6) = 1.71, p = 0.14, with 7 participants. No reading comes below p = 0.1. The outcome depends on the registration seed: the five give p = 0.138, 0.113, 0.138, 0.102 and 0.099, and the last would be partially reproduced.",
 "The differences under the five seeds are 0.131, 0.114, 0.131, 0.146 and 0.155%.",[SOFT,MISS,EXC,TIME,RO],1)
c("fig6-anova-condition","n",1,
 "F(2, 14) = 2.59, p = 0.11, with means of 0.431% (A), 0.490% (B) and 0.568% (C) over 8 participants. The wider motor area (p = 0.090) would give partially reproduced and the 8 mm smoothed images (p = 0.0498) reproduced. The outcome also depends on the registration seed: the five give p = 0.110, 0.131, 0.070, 0.068 and 0.079, and the last three would be partially reproduced. The order of the means, A below B below C, is the paper's under every seed.",
 "F under the five seeds is 2.59, 2.36, 3.25, 3.27 and 3.06.",[SOFT,MISS,EXC,TIME,A("the criterion's first readings, since the Methods call the averaged signal only registered. ")+PO],1)
c("fig6-bimodal-above-eeg-nf","p",1,
 "C is above A by 0.137% (SD 0.196), t(7) = 1.98, p = 0.089, and higher in 7 of 8 participants. The wider motor area (p = 0.032) and the smoothed images (p = 0.049) would give reproduced. The two other block timings (p = 0.12 and 0.11) would give not reproduced."+S5+" (difference 0.122 to 0.152%, p = 0.062 to 0.096).",
 None,[SOFT,MISS,EXC,A("block timing from the EEG markers. ")+TIME,A("the criterion's first readings, since the Methods call the averaged signal only registered. ")+PO])
c("fig6-fmri-nf-not-above-eeg-nf","r",0,
 "B is above A by 0.059% (SD 0.119), t(7) = 1.40, p = 0.20, not significant, and not a tendency at p < 0.1 as in the paper. No reading makes it significant. The outcome depends on the registration seed: the five give p = 0.205, 0.171, 0.289, 0.049 and 0.072, and the fourth would not be reproduced. B and C do not differ either (p = 0.29).",
 "The differences under the five seeds are 0.059, 0.087, 0.054, 0.085 and 0.090%.",[SOFT,MISS,EXC,TIME,PO],1)
c("fig6-nf-above-mipre","n",0,
 "B is above MI_pre by 0.044% (p = 0.52) and C by 0.115% (p = 0.27), with 8 participants. No reading gives p < 0.1 for either. EEG-NF does not differ from MI_pre (p = 0.75)."+S5+" (B p at least 0.34, C p at least 0.22), though with the events tables' timing three of the seeds would give partially reproduced.",
 None,[SOFT,EXC,TIME,PO])
c("fig6-bimodal-above-mipost","n",1,
 "C is above MI_post by 0.165% (SD 0.329), t(7) = 1.42, p = 0.20. The wider motor area (p = 0.024) and the smoothed images (p = 0.034) would give reproduced. Without xp106, whose MI_post stops after 55 volumes, p = 0.16."+S5+" (difference 0.122 to 0.186%, p at least 0.15).",
 None,[SOFT,"The MI_post image of xp106 has 55 of 106 volumes, so its value comes from the blocks those volumes hold.",EXC,TIME,A("the criterion's first readings, since the Methods call the averaged signal only registered. ")+PO])
c("fig6-first-runs-above-mipre","n",0,
 "NF1 is above MI_pre by 0.036% (p = 0.45, 7 participants) and NF2 by 0.034% (p = 0.61, 8 participants). No reading gives p < 0.05 for either run. NF3 is not above MI_pre either (p = 0.32)."+S5+" (NF1 p at least 0.082, NF2 p at least 0.48).",
 None,[SOFT,MISS,EXC,TIME,PO])
c("fig9-posthoc-fmri-nf-above-zero","r",0,
 "All three means are above zero: A +0.431% (p = 0.0011), B +0.532% (p = 0.0006), C +0.600% (p = 0.0003). Every reading agrees. The region is picked for its task response in runs that include these ones, so a value above zero is partly built in."+S5+" (p at most 0.0033).",
 None,[SOFT,MISS,EXC,TIME,PO])
'''
s=s[:i]+new+s[j:]
r("From NF1 to NF3 fMRI laterality changes by -0.053% (p = 0.48)","From NF1 to NF3 fMRI laterality changes by -0.060% (p = 0.42)")
r("With blocks counted from volume 0 the fMRI change is +0.005%, which would be partially reproduced.","With blocks counted from volume 0 the fMRI change is +0.001%, which would be partially reproduced. The outcome is the same under all five registration seeds (fMRI -0.068 to -0.058%).")
r("The fMRI part holds: MI_pre +0.541% (p = 0.0032) and MI_post +0.509% (p = 0.0006).","The fMRI part holds: MI_pre +0.539% (p = 0.0033) and MI_post +0.488% (p = 0.0011).")
r("Every reading gives this outcome. The filter's","Every reading and every registration seed gives this outcome. The filter's")
r('cap(i): return "Blocked: data missing" if i in Qs else W[C[i]["o"]].capitalize()+(" (assumption)" if C[i]["a"] else "")',
  'cap(i): return "Blocked: data missing" if i in Qs else W[C[i]["o"]].capitalize()+{(0,0):"",(1,0):" (assumption)",(0,1):" (seed)",(1,1):" (assumption, seed)"}[C[i]["a"],C[i]["s"]]')
r('''or another block timing, would change.

| Claim''','''or another block timing, would change. "(seed)" marks one that is not the same under all five seeds of the image registration.

| Claim''')
r("its difference from EEG-NF sits at p = 0.0501.","its difference from EEG-NF is a tendency (p = 0.089).")
i=s.index("- AutoMRI (SPM8) is replaced"); j=s.index("- xp102 has no EEG-NF image")
s=s[:i]+"- AutoMRI (SPM8) is replaced by the same steps in Python, with ANTs for the registration. ANTs samples the images at random, and individual peaks move by up to 9 mm between seeds. fig9-fmri-laterality-nf1-above-mipre, fig6-anova-condition and fig6-fmri-nf-not-above-eeg-nf change outcome with the seed.\n"+s[j:]
r('    if x["a"]: d["assumed"]=True\n','    if x["a"]: d["assumed"]=True\n    if x["s"]: d["seed_sensitive"]=True\n')
r("volume 0 in 23 of the 27 runs matched to their own image","volume 0 in 23 of the 28 runs matched to their own image")
r('''another block timing, would change. The seven''','''another block timing, would change. "(seed)" marks one that is not the same under all five seeds of
the image registration, which has a random part. The seven''')
r("It takes about 25 minutes","It takes about 28 minutes")
r('''          "fig6-fmri-nf-not-above-eeg-nf":"For the paper's authors: which participant was excluded?",
          "fig6-nf-above-mipre":"For the paper's authors: how were block onsets set?",
''','')
r('''"fig6-anova-condition":"For the paper's authors: was the averaged signal smoothed, over what were z-scores taken, and how were block onsets set?"''','''"fig6-anova-condition":"For the paper's authors: what was the left motor area, and was the averaged signal smoothed?"''')
r('''"fig6-bimodal-above-eeg-nf":"For the paper's authors: what was the left motor area, was the averaged signal smoothed, over what were z-scores taken, and how were block onsets set?"''','''"fig6-bimodal-above-eeg-nf":"For the paper's authors: what was the left motor area, was the averaged signal smoothed, and how were block onsets set?"''')
open(p,"w").write(s)
E
cp $TMPDIR/gen.py $TMPDIR/gen.bak; python $TMPDIR/fix3.py && sed -i 's/runtime_minutes: .*/runtime_minutes: 28/' entries/perronnet-2017/entry.yaml && python $TMPDIR/gen.py && python $TMPDIR/build.py; rm -rf entries/perronnet-2017/__pycache__; python tools/entry.py check entries/perronnet-2017
grep -niE "—|–|rather|0\.0501|0\.5\.3|development run" attempts/perronnet-2017-01.yaml entries/perronnet-2017/*.{md,yaml,py,ipynb}; python - <<'E'
import json,re
nb=json.load(open("entries/perronnet-2017/reproduce_perronnet_2017.ipynb"))
for c in nb["cells"]:
    s="".join(c["source"])
    if c["cell_type"]=="markdown" and "**" in s and not s.startswith("**Result"): print("BOLD",s[:80])
    if s.startswith("## Summary"): print(s)
E
sed -n '/fig6-anova-condition/,/fig6-bimodal/p' attempts/perronnet-2017-01.yaml; grep -c "seed_sensitive" attempts/perronnet-2017-01.yaml
```

```
{'r': 9, 'p': 3, 'n': 19} assumed 19
0 error(s)
## Summary

9 claims are reproduced, 3 partially reproduced, 19 not reproduced and 4 blocked. "(assumption)" marks an outcome that a reading of an open method detail, or another block timing, would change. "(seed)" marks one that is not the same under all five seeds of the image registration.

| Claim | Outcome |
|---|---|
| fig4-motor-execution | Not reproduced (assumption) |
| fig4-execution-imagery-similar | Not reproduced (assumption) |
| fig4-all-nf-premotor-sma | Not reproduced (assumption) |
| fig4-fmri-feedback-right-network | Not reproduced (assumption) |
| fig4-fmri-nf-insula-visual | Not reproduced (assumption) |
| fig4-bimodal-m1-mtg-ipl | Not reproduced (assumption) |
| fig4-bimodal-more-widespread | Not reproduced (assumption) |
| fig5-fmri-laterality-nf1 | Reproduced |
| fig5-fmri-laterality-declines | Not reproduced |
| fig5-fmri-laterality-no-condition-difference | Reproduced |
| fig5-eeg-nf-right-m1-negative | Partially reproduced (assumption) |
| fig9-fmri-laterality-nf1-above-mipre | Not reproduced (seed) |
[... 79 more lines not kept]
```

**Agent**

Record and entry pass the checks. Final clean run now, then I'll confirm it matches the previous one exactly and build the handover.

**Agent calls Bash**

```bash
python tools/entry.py all entries/perronnet-2017 2>&1 | tail -2; python $TMPDIR/txt.py executed/perronnet-2017/reproduce_perronnet_2017.ipynb > $TMPDIR/run4.txt; echo "--- diff"; diff $TMPDIR/run3.txt $TMPDIR/run4.txt; echo "--- end"; python tools/entry.py handover entries/perronnet-2017; python tools/entry.py check entries/perronnet-2017; ls -la executed/perronnet-2017/handover; grep -c "Result:\|## Summary" executed/perronnet-2017/handover/*.ipynb; ls entries/perronnet-2017; git status --short; date -u
```

**Agent calls Bash**

```bash
python - <<'E'
import nbformat,base64,os
nb=nbformat.read("executed/perronnet-2017/reproduce_perronnet_2017.ipynb",4); k=0
for c in nb.cells:
    for o in c.get("outputs",[]):
        if "image/png" in o.get("data",{}):
            k+=1; open(f"{os.environ['TMPDIR']}/final{k}.png","wb").write(base64.b64decode(o.data["image/png"]))
print(k)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/final1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/final2.png"
}
```

```
0 error(s)
pass  reproduce_perronnet_2017.ipynb  (1663 s)
--- diff
--- end
wrote executed/perronnet-2017/handover
0 error(s)
total 952
drwxr-xr-x 2 runner runner   4096 Dec 31 06:17 .
drwxr-xr-x 4 runner runner   4096 Dec 31 06:16 ..
-rw-r--r-- 1 runner runner  56107 Dec 31 06:17 perronnet-2017.yaml
-rw-r--r-- 1 runner runner 866650 Dec 31 06:16 reproduce_perronnet_2017.ipynb
-rw-r--r-- 1 runner runner  37436 Dec 31 06:16 xp1.py
0
README.md
__pycache__
entry.yaml
reproduce_perronnet_2017.ipynb
requirements.in
requirements.lock.txt
xp1.py
[... 14 more lines not kept]
```

```
3
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
rm -rf entries/perronnet-2017/__pycache__; python tools/entry.py check entries/perronnet-2017; git status --short -uall | grep perronnet; git diff --stat; date -u
```

```
0 error(s)
?? attempts/perronnet-2017-01.yaml
?? entries/perronnet-2017/README.md
?? entries/perronnet-2017/entry.yaml
?? entries/perronnet-2017/reproduce_perronnet_2017.ipynb
?? entries/perronnet-2017/requirements.in
?? entries/perronnet-2017/requirements.lock.txt
?? entries/perronnet-2017/xp1.py
Thu Dec 31 06:18:20 UTC 2026
```

**Agent**

The attempt on perronnet-2017 is finished. Of 35 claims, 9 are reproduced, 3 partially reproduced, 19 not reproduced and 4 blocked. The entry passes its checks, and two clean runs of the final code gave identical numbers. The handover is built, and I have not committed or verified anything.

## 1. Outcomes

"A" marks an outcome resting on an assumption about a detail the paper leaves open. "S" marks one that changes with the seed of the image registration.

| Claim | Outcome | Main result |
|---|---|---|
| fig4-motor-execution | Not reproduced, A | No cluster survives voxel-level FWE |
| fig4-execution-imagery-similar | Not reproduced, A | Same |
| fig4-all-nf-premotor-sma | Not reproduced, A | Same |
| fig4-fmri-feedback-right-network | Not reproduced, A | Same |
| fig4-fmri-nf-insula-visual | Not reproduced, A | Same |
| fig4-bimodal-m1-mtg-ipl | Not reproduced, A | Same |
| fig4-bimodal-more-widespread | Not reproduced, A | 0 voxels in all three maps |
| fig5-fmri-laterality-nf1 | Reproduced | +0.314%, p = 0.006 |
| fig5-fmri-laterality-declines | Not reproduced | p = 0.42 |
| fig5-fmri-laterality-no-condition-difference | Reproduced | p at least 0.69 |
| fig5-eeg-nf-right-m1-negative | Partially reproduced, A | Right negative, left not near zero |
| fig9-fmri-laterality-nf1-above-mipre | Not reproduced, S | p = 0.14 (0.099 to 0.138 over seeds) |
| fig6-anova-condition | Not reproduced, A, S | p = 0.11 (0.068 to 0.131) |
| fig6-bimodal-above-eeg-nf | Partially reproduced, A | p = 0.089 |
| fig6-fmri-nf-not-above-eeg-nf | Reproduced, S | p = 0.20 (0.049 to 0.289) |
| fig6-nf-above-mipre | Not reproduced | p = 0.52 and 0.27 |
| fig6-bimodal-above-mipost | Not reproduced, A | p = 0.20 |
| fig6-first-runs-above-mipre | Not reproduced | p = 0.45 and 0.61 |
| fig9-posthoc-fmri-nf-above-zero | Reproduced | p at most 0.0011 |
| fig7-eeg-laterality-nf2 | Not reproduced, A | p = 0.11 |
| fig7-eeg-laterality-improves-ns | Reproduced | NF3 - NF1 p = 0.22 |
| fig7-eeg-laterality-no-condition-difference | Reproduced | p at least 0.22 |
| discussion-asymmetric-tendency | Reproduced, A | Directions only, neither significant |
| fig9-posthoc-eeg-nf-above-zero | Reproduced, A | p at most 0.013 |
| fig8-posthoc-eeg-no-difference | Reproduced, A | Smallest p = 0.078 |
| fig8-eeg-nf-above-no-nf | Not reproduced, A | p = 0.31 and 0.12 |
| fig8-fmri-nf-above-no-nf | Not reproduced | p = 0.40 and 0.087 |
| fig8-bimodal-above-mipre | Not reproduced, A | p = 0.34 |
| fig8-nf-runs-above-mipre | Not reproduced, A | p = 0.27 to 0.43 |
| fig8-nf3-above-mipost | Not reproduced, A | p = 0.19 |
| fig9-imagery-without-nf-above-zero | Partially reproduced | fMRI part holds, EEG part does not |
| Four questionnaire claims | Blocked, data missing | No answers in the dataset |

The seven Figure 4 outcomes hinge on one assumption, that the paper's FWE correction was at voxel level. With a cluster-level correction, five would be reproduced and two partially reproduced.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Missing scan (major):** the EEG-NF BOLD run of xp102 is absent from all six snapshots. fMRI tests with EEG-NF or the first NF run lose a participant.
- **Short scan (major):** the MI_post image of xp106 has 55 volumes, against 106 for the others.
- **Block timing (major):** the events tables start every run at 2 s. The EEG markers put the first block within 1 s of the first volume in localizer and EEG-NF runs, and 2.6 to 3.3 s after it in the others. I used the markers.
- **Questionnaire (major):** the answers are not deposited.
- **Smaller problems (minor):**
  - The motion file of xp101's MI_pre is a copy of the localizer's.
  - The stored NF scores are not the paper's indices.
  - The excluded participant and the run order are not stated.

**Questions for the paper's authors** (three findings in the record)
- **Group maps:** was the FWE correction at voxel or cluster level, with which group model and which atlas?
- **fMRI measures:**
  - Which participant was excluded? I assumed xp101, who moved more.
  - What were the motor search area, smoothing, mirror plane, block onsets and z-score scope?
- **EEG measures:** which electrodes formed the bipolar derivation, how were motion segments removed, and on which band were the CSP filters computed?

Two further findings record places where the paper disagrees with itself. I had no questions for a reader.

## 3. Points where the protocol was unclear

1. **Random registration:** the protocol does not say how to seed a step shared by many claims. I seeded it from fig4-motor-execution, repeated it under the four extra seeds, and showed all five for every fMRI claim.
2. **Seed size:** a CRC32 seed can exceed the range I assumed ANTs accepts, so I reduced it to 31 bits.
3. **Empty maps:** the "more widespread" criterion does not cover three counts of zero. I applied it literally, as not reproduced, and did not break the tie with the cluster-level result.
4. **Conflicting readings:** the claims file makes the first listed reading the main one, while the protocol asks for the best supported. I used the first and gave reasons where it matters.
5. **Dataset timing:** block onsets are a choice the criteria do not name. I treated it as an assumption where it changes an outcome.
6. **Atlases and template:** the protocol limits outside data to what the claims file names, and it names no atlas. I listed the ones used under `inputs`, pinned by package version.
7. **No files on disk:** the data are read into memory, but ANTs writes its own temporary files, including transforms. The helper deletes the transform files after use.

## 4. Runtime and failures

- The notebook takes 28 minutes, and I finished at 06:18 UTC, before the 07:22 limit.
- **Seed failure, fixed:** my first two full runs gave different fMRI numbers, because ANTs silently ignored the seed I passed. I had seen those results before fixing it. The recorded outcomes use the seed the protocol prescribes, not a run I picked.
- Nothing was left untested for lack of time.

## End of run

79 turns, 170 minutes, $8.99 at API prices, result: success.
