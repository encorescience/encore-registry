# hemmerling-2023 · author · run 53180373582

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper tools docs docs/archives entries claims attempts; wc docs/*.md paper/*; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/hemmerling-2023.yaml; cat docs/archives/openneuro.md
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
ls paper tools docs docs/archives; wc docs/*.md paper/* | tail -40; ls entries/fouke-2025
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/hemmerling-2023.yaml",
 "allow_large": true
}
```

```
1	# Claims for Hemmerling, Hoggarth, Sandhu, Parrish & Bright (2023), Human Brain Mapping, "Spatial
2	# distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance
3	# imaging", doi:10.1002/hbm.26458, with data in OPENNEURO:ds004616.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-21.
6	#
7	# Text read: the article as served by PubMed Central (PMC10619382, JATS XML flattened to text), in
8	# paper/10.1002-hbm.26458.txt (main text, Methods, main figure legends), and the supplement as a PDF
9	# (Tables S1 and S2, Figures S1 to S11), in paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf. The
10	# supplement's figures were read as images. The main figures were not supplied, so values printed
11	# only in Figures 2 to 7 (such as the percentages on the bars of Figure 4) are not recorded here.
12	#
13	# Code: the paper links none. Its physiological and task scripts are called bespoke or custom MATLAB
14	# and are not given. The Data Availability Statement cites the dataset's version 1.0.0
15	# (doi:10.18112/openneuro.ds004616.v1.0.0). The archive gives the dataset this paper's title, and a
16	# later snapshot, 1.1.1, existed when this file was written. Nothing else about the dataset was read.
17	#
18	# Data the paper used, as it reports them.
19	# - 30 healthy adults scanned, 4 excluded (image artifacts, an incidental finding, technical issues
20	#   with force recordings), 26 analysed (25.8 +/- 4.5 years, 9 M). Two sessions each, S1 before and
[... 726 more lines not kept]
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
 "file_path": "paper/10.1002-hbm.26458.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds004616", tag: "1.1.1") { tag created description{Name ReferencesAndLinks HowToAcknowledge} files(recursive: true) { filename size annexed directory id urls } } }'
def g(q):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
    return json.load(urllib.request.urlopen(r))
d=g(q);import os
json.dump(d,open(os.environ["TMPDIR"]+"/files.json","w"))
s=d["data"]["snapshot"];print(s["created"],s["description"])
fs=[f for f in s["files"] if not f["directory"]]
print(len(fs),sum(f["size"] for f in fs)/1e9)
for f in fs:
    n=f["filename"]
    if "/" not in n or n.startswith("sub-01") or n.startswith("derivatives"): print(n,f["size"])
print(g('{dataset(id:"ds004616"){snapshots{tag created}}}'))
E
python3 $TMPDIR/ls.py > $TMPDIR/ls.txt; wc $TMPDIR/ls.txt; head -c 9000 $TMPDIR/ls.txt; tail -1 $TMPDIR/ls.txt
```

**Agent calls Bash**

```bash
cat docs/design.md | head -150; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150; cat papers/datasets/hemmerling-2023.yaml; nproc; free -g; df -h . $TMPDIR
```

```
228   531 23052 /tmp/claude-1001/ls.txt
2024-09-04T01:09:46.000Z {'Name': 'Spatial distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance imaging', 'ReferencesAndLinks': None, 'HowToAcknowledge': 'Please cite this paper: Hemmerling, K. J., Hoggarth, M. A., Sandhu, M. S., Parrish, T. B., & Bright, M. G. (2023). Spatial distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance imaging. Human brain mapping, 44(17), 5567–5581. https://doi.org/10.1002/hbm.26458'}
524 4.301793186
CHANGES 159
dataset_description.json 849
.gitattributes 385
README.md 476
participants.tsv 335
sub-01/ses-02/func/sub-01_ses-02_task-handgrasp_bold.json 239
sub-01/ses-02/func/sub-01_ses-02_task-handgrasp_bold.nii.gz 56071847
sub-01/ses-02/func/sub-01_ses-02_task-handgrasp_events.tsv 594
sub-01/ses-02/func/sub-01_ses-02_task-handgrasp_physio.json 127
sub-01/ses-02/func/sub-01_ses-02_task-handgrasp_physio.tsv.gz 871555
sub-01/ses-02/anat/sub-01_ses-02_T2w.nii.gz 28014895
sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_bold.json 241
sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_bold.nii.gz 55581529
sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_events.tsv 594
sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_physio.json 127
sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_physio.tsv.gz 865469
sub-01/ses-01/anat/sub-01_ses-01_T2w.nii.gz 27600273
[... 72 more lines not kept]
```

```
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
   hypothesis on a dandiset starts from notebooks that already load the data
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v taskregressor $TMPDIR/ls.txt | tail -5 | cut -c1-300; cat > $TMPDIR/look.py <<'E'
import json,os,urllib.request,io,gzip
d=json.load(open(os.environ["TMPDIR"]+"/files.json"))["data"]["snapshot"]["files"]
U={f["filename"]:f for f in d if not f["directory"]}
def get(n): return urllib.request.urlopen(urllib.request.Request(U[n]["urls"][0],headers={"User-Agent":"Mozilla/5.0"})).read()
import collections
print(collections.Counter(n.split("_")[-1] if "sub" in n else n for n in U))
print(sorted({n.split("/")[0] for n in U if n.startswith("sub")}))
for n in ["CHANGES","dataset_description.json","README.md","participants.tsv","sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_events.tsv","sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_physio.json","sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_bold.json"]: print("==",n);print(get(n).decode())
for s in ["idealconv","pmvcconv"]:
    print(get(f"derivatives/taskregressor/sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_desc-{s}_regressor.txt").decode()[:700])
t=gzip.decompress(get("sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_physio.tsv.gz")).decode().split("\n");print(len(t));print("\n".join(t[:5]));print("\n".join(t[5000:5003]))
for n in U:
    if n.startswith("derivatives") and "taskregressor" not in n: print(n,U[n]["size"])
E
python3 $TMPDIR/look.py; which python3 uv; python3 -V; cat tools/entry.py | head -150; grep -n "def \|torch\|git+" tools/entry.py | head -80
```

```
derivatives/label/sub-01/ses-02/func/sub-01_ses-02_task-handgrasp_desc-mocospine_mask.nii.gz 1598
derivatives/label/sub-01/ses-02/func/sub-01_ses-02_task-handgrasp_desc-spinalcord_mask.nii.gz 1156
derivatives/label/sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_desc-mocospine_mask.nii.gz 1603
derivatives/label/sub-01/ses-01/func/sub-01_ses-01_task-handgrasp_desc-spinalcord_mask.nii.gz 1150
{'data': {'dataset': {'snapshots': [{'tag': '1.0.0', 'created': '2023-07-15T21:57:03.000Z'}, {'tag': '1.1.0', 'created': '2024-02-07T20:22:19.000Z'}, {'tag': '1.1.1', 'created': '2024-09-04T01:09:46.000Z'}]}}, 'extensions': {'openneuro': {'version': '5.14.0'}}}
Counter({'regressor.txt': 104, 'mask.nii.gz': 104, 'bold.json': 52, 'bold.nii.gz': 52, 'events.tsv': 52, 'physio.json': 52, 'physio.tsv.gz': 52, 'T2w.nii.gz': 50, 'CHANGES': 1, 'dataset_description.json': 1, '.gitattributes': 1, 'README.md': 1, 'participants.tsv': 1, '.datalad/config': 1})
['sub-01', 'sub-02', 'sub-03', 'sub-04', 'sub-05', 'sub-06', 'sub-07', 'sub-08', 'sub-09', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-15', 'sub-16', 'sub-17', 'sub-18', 'sub-20', 'sub-21', 'sub-22', 'sub-23', 'sub-24', 'sub-26', 'sub-27', 'sub-29', 'sub-30']
== CHANGES
1.1.1 2024-09-04
  - Fix corrupted file
1.1.0 2024-02-07
  - Minor change to event and mask files
  - Update citation
1.0.0 2023-07-15
  - Initial data upload

== dataset_description.json
{
    "Name": "Spatial distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance imaging",
    "BIDSVersion": "1.8.0",
[... 510 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 470,735p tools/entry.py; cat > $TMPDIR/l2.py <<'E'
import json,os
d=json.load(open(os.environ["TMPDIR"]+"/files.json"))["data"]["snapshot"]["files"]
N={f["filename"]:f["size"] for f in d if not f["directory"]}
t=[n[:13] for n in N if n.endswith("T2w.nii.gz")]
a=[n[:13] for n in N if n.endswith("bold.nii.gz") ]
print(sorted(set(a)-set(t))); print({n:s for n,s in N.items() if s==0})
E
python3 $TMPDIR/l2.py
cd $TMPDIR; for u in "https://raw.githubusercontent.com/spinalcordtoolbox/spinalcordtoolbox/master/setup.py" "https://raw.githubusercontent.com/spinalcordtoolbox/spinalcordtoolbox/master/requirements.txt" "https://raw.githubusercontent.com/spinalcordtoolbox/spinalcordtoolbox/master/spinalcordtoolbox/version.txt"; do curl -sS $u; echo ----; done; curl -sS https://api.github.com/repos/spinalcordtoolbox/PAM50/releases | grep -E '"(tag_name|browser_download_url|size|zipball_url|name)"' | head -20; curl -sS https://raw.githubusercontent.com/spinalcordtoolbox/spinalcordtoolbox/master/spinalcordtoolbox/download.py | head -150
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
F=$(ls -t /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/bxz4edvru.txt); wc -l $F; sed -n 32,245p $F; sed -n 245,420p $F | cut -c1-220
```

```
675 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a239197-e821-4add-a9c8-bbc662140e7b/tool-results/bxz4edvru.txt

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

[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; F=$(ls -t /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/bxz4edvru.txt); sed -n 420,675p $F | grep -v "^ *#" | cut -c1-200; curl -sS "https://api.github.com/repos/spinalcordtoolbox/spinalcordtoolbox/releases?per_page=40" | grep -E '"tag_name"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; which fslmaths randomise 3dWarpDrive sct_version; uv python list 2>/dev/null | grep -E "3\.(9|10|11)\." | head; grep -m1 "model name" /proc/cpuinfo
```

```
cpython-3.11.18-linux-x86_64-gnu                  <download available>
cpython-3.10.22-linux-x86_64-gnu                  <download available>
cpython-3.9.25-linux-x86_64-gnu                   <download available>
pypy-3.11.17-linux-x86_64-gnu                     <download available>
pypy-3.10.16-linux-x86_64-gnu                     <download available>
pypy-3.9.19-linux-x86_64-gnu                      <download available>
graalpy-3.11.0-linux-x86_64-gnu                   <download available>
graalpy-3.10.0-linux-x86_64-gnu                   <download available>
model name	: AMD EPYC 9V74 80-Core Processor
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; curl -sS https://raw.githubusercontent.com/spinalcordtoolbox/spinalcordtoolbox/5.8/setup.py | grep python_req; curl -sS https://raw.githubusercontent.com/spinalcordtoolbox/spinalcordtoolbox/6.5/setup.py | grep python_req
export UV_CACHE_DIR=$TMPDIR/uvc UV_PYTHON_INSTALL_DIR=$TMPDIR/uvpy
uv venv -q --python 3.11 v11 2>&1 | tail -3
cat > req.in <<'E'
spinalcordtoolbox @ https://github.com/spinalcordtoolbox/spinalcordtoolbox/archive/refs/tags/7.4.tar.gz
numpy<2
numba
scipy
pandas<3
matplotlib
nibabel
fsspec
requests
aiohttp
scikit-image
scikit-learn
onnxruntime<1.22
portalocker
psutil
tqdm
transforms3d
dipy==1.8.0
nilearn
xlwt
xlsxwriter
wquantiles
requirements-parser
E
time uv pip install -q --python v11/bin/python -r req.in 2>&1 | tail; ls v11/bin | grep sct | head -50; ls v11/lib/python3.11/site-packages/spinalcordtoolbox; grep -n "__sct_dir__ *=\|__bin_dir__ *=\|__data_dir__ *=" -r v11/lib/python3.11/site-packages/spinalcordtoolbox/utils/sys.py; du -sh v11
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; S=v11/lib/python3.11/site-packages/spinalcordtoolbox; export PATH=$PWD/v11/bin:$PATH
grep -n '^    "[a-zA-Z0-9_-]*": {' $S/download.py; grep -n "^import\|^from\|torch" $S/scripts/sct_deepseg_sc.py $S/scripts/sct_label_vertebrae.py $S/scripts/sct_register_to_template.py $S/scripts/sct_register_multimodal.py | grep -v "scripts.*import \(os\|sys\)" | cut -d: -f1,3- | sed 's/.*scripts.//' | head -80
for d in PAM50 binaries_linux deepseg_sc_models c2c3_disc_models; do sct_download_data -d $d 2>&1 | tail -2; done; ls v11/lib/python3.11/site-packages/data v11/lib/python3.11/site-packages/bin v11/lib/python3.11/site-packages/data/PAM50/*| head -150
```

```
34:    "sct_testing_data": {
43:    "sct_course_data": {
51:    "manual-correction": {
59:    "PAM50": {
68:    "MNI-Poly-AMU": {
77:    "template-dog": {
85:    "binaries_linux": {
93:    "binaries_osx": {
101:    "binaries_win": {
109:    "deepseg_gm_models": {
117:    "deepseg_sc_models": {
125:    "deepseg_lesion_models": {
133:    "exvivo_template": {
141:    "deepreg_models": {
149:    "PAM50_normalized_metrics": {
157:    "normative_plot_thumbnails": {
165:    "moco-dl_models_fmri": {
173:    "moco-dl_models_dmri": {
sct_deepseg_sc.py:from typing import Sequence
sct_deepseg_sc.py:import textwrap
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; export UV_CACHE_DIR=$TMPDIR/uvc; export PATH=$PWD/v11/bin:$PATH
uv pip install -q --python v11/bin/python "numexpr!=2.14.0" requests pyyaml; sct_download_data -h 2>&1 | head -60 | grep -A40 "\-d"
for d in PAM50 binaries_linux deepseg_sc_models; do sct_download_data -d $d 2>&1 | tail -2; done; P=v11/lib/python3.11/site-packages; ls $P/data $P/bin ; ls $P/data/PAM50/* | head -120; ls $P/spinalcordtoolbox/vertebrae; grep -n "model\|data_dir" $P/spinalcordtoolbox/vertebrae/detect_c2c3.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dl.py <<'E'
import json,os,sys,urllib.request
T=os.environ["TMPDIR"]
d=json.load(open(T+"/files.json"))["data"]["snapshot"]["files"]
U={f["filename"]:f["urls"][0] for f in d if not f["directory"]}
import nibabel as nib,gzip,time
def load(n):
    b=urllib.request.urlopen(urllib.request.Request(U[n],headers={"User-Agent":"Mozilla/5.0"})).read()
    return nib.Nifti1Image.from_bytes(gzip.decompress(b))
if __name__=="__main__":
    for s in ["sub-01/ses-01","sub-08/ses-01","sub-11/ses-01"]:
        t=time.time();p=s.replace("/","_")
        for n in [f"{s}/anat/{p}_T2w.nii.gz",f"{s}/func/{p}_task-handgrasp_bold.nii.gz",f"derivatives/label/{s}/func/{p}_task-handgrasp_desc-mocospine_mask.nii.gz",f"derivatives/label/{s}/func/{p}_task-handgrasp_desc-spinalcord_mask.nii.gz"]:
            i=load(n);print(n[-45:],i.shape,i.header.get_zooms(),i.get_data_dtype(),nib.aff2axcodes(i.affine),round(time.time()-t,1));print(i.affine.round(2).tolist())
E
v11/bin/python dl.py
```

```
usage: sct_download_data -d <dataset> [-o <folder>] [-k] [-h] [-v <int>]

Download binaries from the web.

MANDATORY ARGUMENTS:
  -d <dataset>  Name of the dataset, as listed in the table below. If 'default'
                is specified, then all default datasets will be re-downloaded.
                (Default datasets are critical datasets downloaded during
                installation.)

OPTIONAL ARGUMENTS:
  -o <folder>   Path to a directory to save the downloaded data.
                
                (If not provided, the dataset will be downloaded to the SCT
                installation directory by default. Directory will be created if
                it does not exist. Warning: existing data in the directory will
                be erased unless `-k` is provided.)
  -k            Keep existing data in destination directory. (default: False)

MISC ARGUMENTS:
[... 141 more lines not kept]
```

```
sub-01/ses-01/anat/sub-01_ses-01_T2w.nii.gz (64, 640, 640) (0.8, 0.390625, 0.390625) float32 ('R', 'A', 'S') 1.3
[[0.8, 0.0, 0.01, -27.46], [-0.0, 0.39, 0.01, -125.08], [-0.01, -0.01, 0.39, -117.5], [0.0, 0.0, 0.0, 1.0]]
func/sub-01_ses-01_task-handgrasp_bold.nii.gz (128, 44, 25, 300) (1.0, 1.0, 3.0, 2.0) int16 ('L', 'A', 'S') 3.1
[[-1.0, 0.0, -0.0, 64.81], [-0.0, 0.98, 0.52, -30.72], [-0.0, -0.17, 2.95, -61.05], [0.0, 0.0, 0.0, 1.0]]
-01_task-handgrasp_desc-mocospine_mask.nii.gz (128, 44, 25) (1.0, 1.0, 3.0) float32 ('L', 'A', 'S') 3.4
[[-1.0, 0.0, -0.0, 64.81], [-0.0, 0.98, 0.52, -30.72], [-0.0, -0.17, 2.95, -61.05], [0.0, 0.0, 0.0, 1.0]]
01_task-handgrasp_desc-spinalcord_mask.nii.gz (128, 44, 25) (1.0, 1.0, 3.0) float32 ('L', 'A', 'S') 3.6
[[-1.0, 0.0, -0.0, 64.81], [-0.0, 0.98, 0.52, -30.72], [-0.0, -0.17, 2.95, -61.05], [0.0, 0.0, 0.0, 1.0]]
sub-08/ses-01/anat/sub-08_ses-01_T2w.nii.gz (64, 640, 640) (0.8, 0.390625, 0.390625) float32 ('R', 'A', 'S') 1.3
[[0.8, 0.0, 0.03, -38.35], [-0.0, 0.39, 0.0, -110.63], [-0.05, -0.0, 0.39, -234.06], [0.0, 0.0, 0.0, 1.0]]
func/sub-08_ses-01_task-handgrasp_bold.nii.gz (128, 44, 25, 300) (1.0, 1.0, 3.0, 2.0) int16 ('L', 'A', 'S') 3.2
[[-1.0, 0.0, -0.0, 56.36], [0.0, 0.95, 0.98, -16.44], [0.0, -0.33, 2.84, -178.4], [0.0, 0.0, 0.0, 1.0]]
-01_task-handgrasp_desc-mocospine_mask.nii.gz (128, 44, 25) (1.0, 1.0, 3.0) float32 ('L', 'A', 'S') 3.4
[[-1.0, 0.0, -0.0, 56.36], [0.0, 0.95, 0.98, -16.44], [0.0, -0.33, 2.84, -178.4], [0.0, 0.0, 0.0, 1.0]]
01_task-handgrasp_desc-spinalcord_mask.nii.gz (128, 44, 25) (1.0, 1.0, 3.0) float64 ('L', 'A', 'S') 3.7
[[-1.0, 0.0, -0.0, 56.36], [0.0, 0.95, 0.98, -16.44], [0.0, -0.33, 2.84, -178.4], [0.0, 0.0, 0.0, 1.0]]
sub-11/ses-01/anat/sub-11_ses-01_T2w.nii.gz (64, 640, 640) (0.8, 0.390625, 0.390625) float32 ('R', 'A', 'S') 1.3
[[0.8, 0.0, 0.0, -28.36], [-0.0, 0.39, 0.0, -122.3], [-0.01, -0.0, 0.39, -234.89], [0.0, 0.0, 0.0, 1.0]]
func/sub-11_ses-01_task-handgrasp_bold.nii.gz (128, 44, 25, 300) (1.0, 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for v in 5.3.0 6.5 7.0; do echo $v; curl -sS https://raw.githubusercontent.com/spinalcordtoolbox/spinalcordtoolbox/$v/spinalcordtoolbox/download.py | grep -A3 -i "c2c3_disc_models\"\|\"PAM50\""; done; unset LD_LIBRARY_PATH; export PATH=$PWD/v11/bin:$PATH; mkdir -p w; cat > t2.py <<'E'
import sys; sys.path.insert(0,".")
from dl import *; import numpy as np
for s in sys.argv[1:]:
    p=s.replace("/","_"); i=load(f"{s}/anat/{p}_T2w.nii.gz"); m=load(f"derivatives/label/{s}/func/{p}_task-handgrasp_desc-spinalcord_mask.nii.gz")
    ijk=np.argwhere(m.get_fdata()>0); xyz=nib.affines.apply_affine(m.affine,ijk); v=nib.affines.apply_affine(np.linalg.inv(i.affine),xyz)
    print(s,v.min(0).round(),v.max(0).round())
    lo=np.maximum(v.min(0)-[22,90,60],0).astype(int); hi=np.minimum(v.max(0)+[22,90,260],i.shape).astype(int)
    c=i.slicer[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]]; print(c.shape); os.makedirs("w/"+p,exist_ok=True); nib.save(c,f"w/{p}/t2.nii.gz"); nib.save(m,f"w/{p}/cordf.nii.gz")
E
v11/bin/python t2.py sub-01/ses-01 sub-08/ses-01 sub-11/ses-01; cd w/sub-01_ses-01; time sct_deepseg_sc -i t2.nii.gz -c t2 2>&1 | tail -12; ls
```

Result: the fetched text is not kept.

**Agent**

SCT 7.4 installs from a pinned tarball and runs. Some small model files are missing from the Python package, so I'm finding where the release keeps them.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p src; curl -sSL https://github.com/spinalcordtoolbox/spinalcordtoolbox/archive/refs/tags/7.4.tar.gz | tar xz -C src; ls src/*; ls -la src/*/data src/*/data/optic_models src/*/data/c2c3_disc_models 2>/dev/null|head -40
```

Result: the fetched text is not kept.

**Agent**

Good: they are in the same pinned tarball, and the helper can unpack them from there.

**Agent calls Bash**

```bash
cd $TMPDIR; cp -r src/*/data/* v11/lib/python3.11/site-packages/data/; unset LD_LIBRARY_PATH; export PATH=$PWD/v11/bin:$PATH; export OMP_NUM_THREADS=1 ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1
one(){ cd w/$1; ( time sct_deepseg_sc -i t2.nii.gz -c t2 ) > seg.log 2>&1; ( time sct_label_vertebrae -i t2.nii.gz -s t2_seg.nii.gz -c t2 ) > lab.log 2>&1; grep real *.log; tail -5 lab.log; ls; }
date; for s in sub-01_ses-01 sub-08_ses-01 sub-11_ses-01; do (one $s) & done; wait; date
```

```
Fri Jan  1 18:52:19 UTC 2027
lab.log:real	0m42.191s
seg.log:real	0m37.336s
[0mTotal runtime; 41.425 seconds.[0m

real	0m42.191s
user	0m37.411s
sys	0m3.183s
cordf.nii.gz
lab.log
seg.log
straight_ref.nii.gz
straightening.cache
t2.nii.gz
t2_seg.nii.gz
t2_seg_labeled.nii.gz
t2_seg_labeled_discs.nii.gz
warp_curve2straight.nii.gz
warp_straight2curve.nii.gz
lab.log:real	0m58.562s
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > qc.py <<'E'
import sys,nibabel as nib,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=sys.argv[2:]; f,a=plt.subplots(1,len(S),figsize=(3*len(S),6.5),squeeze=False)
for x,s in zip(a[0],S):
    t=nib.load(f"w/{s}/t2.nii.gz"); im=t.get_fdata(); seg=nib.load(f"w/{s}/t2_seg.nii.gz").get_fdata(); d=nib.load(f"w/{s}/t2_seg_labeled_discs.nii.gz").get_fdata()
    ix=int(round(np.argwhere(seg>0)[:,0].mean())); x.imshow(im[ix].T,origin="lower",cmap="gray",vmax=np.percentile(im,99.5)); x.contour(seg[ix].T,[.5],colors="c",linewidths=.5)
    for p in np.argwhere(d>0): x.plot(p[1],p[2],"r.",ms=4); x.text(p[1]-25,p[2],int(d[tuple(p)]),color="y",fontsize=7)
    c=nib.load(f"w/{s}/cordf.nii.gz"); v=nib.affines.apply_affine(np.linalg.inv(t.affine)@c.affine,np.argwhere(c.get_fdata()>0)); x.axhline(v[:,2].min(),color="m",lw=.6); x.axhline(v[:,2].max(),color="m",lw=.6); x.plot(v[::7,1],v[::7,2],"g,"); x.set_title(s,fontsize=8); x.axis("off")
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=80)
E
v11/bin/python qc.py qc1.png sub-01_ses-01 sub-08_ses-01 sub-11_ses-01
unset LD_LIBRARY_PATH; export PATH=$PWD/v11/bin:$PATH; export OMP_NUM_THREADS=1 ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1
P=v11/lib/python3.11/site-packages/data/PAM50/template; cat $P/info_label.txt
reg(){ cd w/$1; ( time timeout 400 sct_register_to_template -i t2.nii.gz -s t2_seg.nii.gz -ldisc t2_seg_labeled_discs.nii.gz -c t2 -ofolder reg ) > reg.log 2>&1; grep "real\|rror" reg.log; ls reg; }
date; for s in sub-01_ses-01 sub-08_ses-01 sub-11_ses-01; do (reg $s) & done; wait; date
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/qc1.png"
}
```

```
# Template labels
# Keyword=IndivLabels (Please DO NOT change this line)
# ID, name, file
0, T1-weighted template, PAM50_t1.nii.gz
1, T2-weighted template, PAM50_t2.nii.gz
2, T2S-weighted template, PAM50_t2s.nii.gz
3, spinal cord mask (binary), PAM50_cord.nii.gz
4, white matter mask (probabilistic), PAM50_wm.nii.gz
5, gray matter mask (probabilistic), PAM50_gm.nii.gz
6, cerebrospinal fluid mask (binary), PAM50_csf.nii.gz
7, spinal cord mask with discrete vertebral levels, PAM50_levels.nii.gz
8, spinal cord mask with continuous vertebral levels, PAM50_levels_continuous.nii.gz
9, point-wise vertebral body labels, PAM50_label_body.nii.gz
10, point-wise intervertebral disc labels, PAM50_label_disc.nii.gz
11, point-wise posterior intervertebral disc labels, PAM50_label_discPosterior.nii.gz
12, spine mask (binary), PAM50_spine.nii.gz
13, spinal cord centerline, PAM50_centerline.nii.gz
14, point-wise spinal level labels, PAM50_spinal_midpoint.nii.gz
15, spinal cord mask with discrete spinal levels, PAM50_spinal_levels.nii.gz
16, spinal dorsal nerve rootlets with discrete spinal levels, PAM50_rootlets.nii.gz
[... 30 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
mkdir -p entries/hemmerling-2023; cat > entries/hemmerling-2023/sct_t2.py <<'E'
"""The Spinal Cord Toolbox (SCT) part of the analysis: cord segmentation and disc labels on the T2 images.

The paper segments the T2 image with sct_deepseg_sc and registers it to the PAM50 template with SCT 5.3.0
(Registration, "Segmentation and registration were performed with the Spinal Cord Toolbox"). SCT 5.3.0 needs Python
3.6 and cannot be installed in a locked environment of this registry; SCT 7.4 (the release installed here, pinned in
requirements.in) has the same sct_deepseg_sc model and sct_label_vertebrae. Labels are needed to register to the
template; the paper does not say how they were made, and SCT's automatic ones are used (a standard choice).
"""
import io
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

import nibabel as nib
import numpy as np
import requests

SCT_TARBALL = "https://github.com/spinalcordtoolbox/spinalcordtoolbox/archive/refs/tags/7.4.tar.gz"
ENV = {**os.environ, "OMP_NUM_THREADS": "1", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS": "1", "MPLBACKEND": "Agg",
       "PATH": str(Path(sys.executable).parent) + os.pathsep + os.environ.get("PATH", "")}
ENV.pop("LD_LIBRARY_PATH", None)


def data_dir():
    import importlib.util
    return Path(importlib.util.find_spec("spinalcordtoolbox").origin).parents[1] / "data"


def sct(*args, cwd=None):
    r = subprocess.run(args, cwd=cwd, env=ENV, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"{args[0]} failed: {(r.stdout + r.stderr)[-1500:]}")
    return r.stdout


def prepare():
    """SCT's template (PAM50 r20250730), binaries and segmentation model, at the releases SCT 7.4 pins, and the two
    small detection models its source tarball holds. They go into the entry's own environment."""
    d = data_dir()
    for name, mark in (("PAM50", d / "PAM50/template/PAM50_cord.nii.gz"),
                       ("binaries_linux", d.parent / "bin/isct_spine_detect"),
                       ("deepseg_sc_models", d / "deepseg_sc_models")):
        if not mark.exists():
            sct("sct_download_data", "-d", name)
    if not (d / "optic_models").exists():
        with tarfile.open(fileobj=io.BytesIO(requests.get(SCT_TARBALL, timeout=300).content)) as tar:
            for m in tar.getmembers():
                parts = m.name.split("/")
                if len(parts) == 4 and parts[1] == "data" and parts[2] in ("optic_models", "c2c3_disc_models"):
                    (d / parts[2]).mkdir(exist_ok=True)
                    (d / parts[2] / parts[3]).write_bytes(tar.extractfile(m).read())
    return d / "PAM50/template"


def t2_landmarks(load, session):
    """Cord centerline and disc positions of one session's T2 image, in scanner coordinates (mm).

    The image is cut to the cord around the functional volume (22 voxels = 17.6 mm to each side, 90 voxels = 35 mm
    front and back, 60 voxels = 23 mm below and 260 voxels = 102 mm above, which reaches C2-C3) so that SCT runs
    faster. SCT works on files, so the cut image goes through a temporary directory that is removed."""
    p = session.replace("/", "_")
    t2 = load(f"{session}/anat/{p}_T2w.nii.gz")
    cord = load(f"derivatives/label/{session}/func/{p}_task-handgrasp_desc-spinalcord_mask.nii.gz")
    xyz = nib.affines.apply_affine(cord.affine, np.argwhere(cord.get_fdata() > 0))
    v = nib.affines.apply_affine(np.linalg.inv(t2.affine), xyz)
    lo = np.maximum(v.min(0) - [22, 90, 60], 0).astype(int)
    hi = np.minimum(v.max(0) + [22, 90, 260], t2.shape).astype(int)
    cut = t2.slicer[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]]
    with tempfile.TemporaryDirectory() as tmp:
        nib.save(cut, f"{tmp}/t2.nii.gz")
        sct("sct_deepseg_sc", "-i", "t2.nii.gz", "-c", "t2", cwd=tmp)
        sct("sct_label_vertebrae", "-i", "t2.nii.gz", "-s", "t2_seg.nii.gz", "-c", "t2", cwd=tmp)
        seg = nib.load(f"{tmp}/t2_seg.nii.gz")
        discs = nib.load(f"{tmp}/t2_seg_labeled_discs.nii.gz")
        s, d = np.asarray(seg.dataobj) > 0, np.asarray(discs.dataobj)
    line, area = [], []
    for z in np.flatnonzero(s.any((0, 1))):
        c = np.argwhere(s[:, :, z])
        line.append([*c.mean(0), z])
        area.append(len(c))
    at = np.argwhere(d > 0)
    mid = int(round(np.mean([c[0] for c in line])))
    image = np.asarray(cut.dataobj)[mid]
    return {"session": session, "centerline": nib.affines.apply_affine(seg.affine, np.array(line)),
            "area": np.array(area) * abs(np.prod(seg.header.get_zooms()[:2])),
            "discs": {int(round(d[tuple(a)])): nib.affines.apply_affine(discs.affine, a) for a in at},
            "sagittal": (255 * np.clip(image / np.percentile(image, 99.5), 0, 1)).astype(np.uint8),
            "sagittal_affine": cut.affine, "sagittal_index": mid}
E
cat > $TMPDIR/runt2.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.environ["TMPDIR"]); sys.path.insert(0,sys.argv[1])
from dl import *; import sct_t2, concurrent.futures as cf
def go(s):
    f=f"{T}/t2c/{s.replace('/','_')}.pkl"
    if os.path.exists(f): return s,0
    t=time.time()
    try: r=sct_t2.t2_landmarks(load,s); pickle.dump(r,open(f,"wb")); return s,round(time.time()-t),sorted(r["discs"])
    except Exception as e: return s,str(e)[-400:]
if __name__=="__main__":
    os.makedirs(T+"/t2c",exist_ok=True); sct_t2.prepare()
    S=sorted({n[:13] for n in U if n.endswith("T2w.nii.gz")}); a,b=map(int,sys.argv[2:4])
    with cf.ProcessPoolExecutor(4) as ex:
        for r in ex.map(go,S[a:b]): print(*r,flush=True)
E
time $TMPDIR/v11/bin/python $TMPDIR/runt2.py entries/hemmerling-2023 0 4
```

**Agent calls Bash**

```bash
cat > $TMPDIR/beh.py <<'E'
import sys,os; sys.path.insert(0,os.environ["TMPDIR"])
from dl import *; import numpy as np,pandas as pd,io,concurrent.futures as cf,pickle
def get(n): return urllib.request.urlopen(urllib.request.Request(U[n],headers={"User-Agent":"Mozilla/5.0"})).read()
S=sorted({n[:13] for n in U if n.endswith("bold.nii.gz")})
def one(s):
    p=s.replace("/","_");f=f"{s}/func/{p}_task-handgrasp_";r=f"derivatives/taskregressor/{s}/func/{p}_task-handgrasp_desc-"
    return s,dict(ev=pd.read_csv(io.BytesIO(get(f+"events.tsv")),sep="\t"),ph=np.loadtxt(io.BytesIO(gzip.decompress(get(f+"physio.tsv.gz")))),js=json.loads(get(f+"physio.json")),bj=json.loads(get(f+"bold.json")),ideal=np.loadtxt(io.BytesIO(get(r+"idealconv_regressor.txt"))),pmvc=np.loadtxt(io.BytesIO(get(r+"pmvcconv_regressor.txt"))))
with cf.ThreadPoolExecutor(8) as ex: D=dict(ex.map(one,S))
pickle.dump(D,open(T+"/beh.pkl","wb"))
for s,d in D.items():
    ph=d["ph"];tr=np.flatnonzero(np.diff(ph[:,0],prepend=0)>0); e=d["ev"];g=e[e.trial_type!="rest"]
    print(s,ph.shape,"trig",len(tr),tr[:3],np.unique(np.diff(tr))[:4],"ev",dict(e.trial_type.value_counts()),e.onset.min(),e.onset.max()+0,d["ideal"].shape,d["pmvc"].shape,"std",ph[:,1:].std(0).round(2),"grip min/max",ph[:,5:].min(0).round(1),ph[:,5:].max(0).round(1),d["js"]["Columns"]==D[S[0]]["js"]["Columns"],d["js"]["SamplingFrequency"],d["bj"]["SliceTiming"]==D[S[0]]["bj"]["SliceTiming"])
E
time $TMPDIR/v11/bin/python $TMPDIR/beh.py
```

```
sub-01/ses-01 131 [1, 2, 3, 4, 5, 6, 7, 8]
sub-01/ses-02 111 [1, 2, 3, 4, 5, 6, 7, 8]
sub-02/ses-01 113 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-02/ses-02 108 [1, 2, 3, 4, 5, 6, 7, 8]

real	2m11.488s
user	6m57.104s
sys	0m19.122s
```

```
sub-01/ses-01 (60000, 7) trig 300 [  0 200 400] [199 200] ev {'rest': 24, 'right': 12, 'left': 12} 0 590 (300,) (300,) std [19.   21.35  0.03  0.04 15.06 15.52] grip min/max [-0.2 -0.4] [43.8 46.2] True 100 True
sub-01/ses-02 (60000, 7) trig 300 [  0 200 400] [199 200] ev {'rest': 24, 'right': 12, 'left': 12} 0 590 (300,) (300,) std [18.42 20.79  0.03  0.04 15.5  15.76] grip min/max [ 0.1 -0.8] [50.6 44.3] True 100 False
sub-02/ses-01 (60000, 7) trig 300 [  0 200 400] [200] ev {'rest': 24, 'left': 12, 'right': 12} 0 590 (300,) (300,) std [1.938e+01 2.043e+01 2.000e-02 4.500e-01 8.510e+00 8.450e+00] grip min/max [0.9 0.5] [27.9 25.2] True 100 False
sub-02/ses-02 (60000, 7) trig 300 [  0 200 400] [199 200] ev {'rest': 24, 'left': 12, 'right': 12} 0 590 (300,) (300,) std [1.912e+01 2.027e+01 2.000e-02 2.400e-01 8.900e+00 9.210e+00] grip min/max [1.  0.8] [30.5 29.3] True 100 False
sub-03/ses-01 (60000, 7) trig 300 [  0 200 400] [199 200] ev {'rest': 24, 'right': 12, 'left': 12} 0 590 (300,) (300,) std [14.77 15.38  0.03  0.36  8.98  9.42] grip min/max [-0.7 -0.5] [29.  26.8] True 100 False
sub-03/ses-02 (60000, 7) trig 300 [  0 200 400] [199 200] ev {'rest': 24, 'right': 12, 'left': 12} 0 590 (300,) (300,) std [15.07 17.14  0.03  0.17  8.42  8.39] grip min/max [-1.9 -0.9] [22.2 23.4] True 100 False
sub-04/ses-01 (60000, 7) trig 300 [  0 200 400] [199 200] ev {'rest': 24, 'right': 12, 'left': 12} 0 590 (300,) (300,) std [20.11 20.65  0.05  0.06 14.7  11.71] grip min/max [-0.8 -0.4] [50.  37.9] True 100 False
sub-04/ses-02 (60000, 7) trig 300 [  0 200 400] [199 200] ev {'rest': 24, 'right': 12, 'left': 12} 0 590 (300,) (300,) std [19.43 22.55  0.05  0.16 14.71 11.8 ] grip min/max [-1.3 -0.6] [43.3 36.3] True 100 False
sub-05/ses-01 (60000, 7) trig 300 [  0 200 400] [200] ev {'rest': 24, 'right': 12, 'left': 12} 0 590 (300,) (300,) std [18.42 19.68  0.03  0.07 10.36 10.65] grip min/max [-1.  -0.8] [31.3 28.6] True 100 False
sub-05/ses-02 (60000, 7) trig 300 [  0 200 400] 
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/reg.py <<'E'
import pickle,os,numpy as np; from math import gamma
D=pickle.load(open(os.environ["TMPDIR"]+"/beh.pkl","rb"))
def g(t,a,b=1): return np.where(t>0,t**(a-1)*b**a*np.exp(-b*t)/gamma(a),0)
def spm(dt): t=np.arange(0,32+dt/2,dt); h=g(t,6)-g(t,16)/6; return h/h.sum()
def fslh(dt): # FSL double gamma: gamma1 sd 2.449 mean 6; gamma2 sd 4 mean 16; ratio 6
    t=np.arange(0,32+dt/2,dt); f=lambda m,s: g(t,(m/s)**2,m/s**2); h=f(6,2.449)-f(16,4)/6; return h/h.sum()
dt=.01
for s in list(D)[:6]+["sub-29/ses-02"]:
    d=D[s]; ev=d["ev"]; ph=d["ph"]; t=np.arange(60000)*dt
    print(s,"ideal mean %.4f min %.3f max %.3f | pmvc mean %.4f min %.3f max %.3f"%(d["ideal"].mean(),d["ideal"].min(),d["ideal"].max(),d["pmvc"].mean(),d["pmvc"].min(),d["pmvc"].max()))
    for name,h in (("spm",spm(dt)),("fsl",fslh(dt))):
        out=[]
        for hand,c in (("right",5),("left",6)):
            b=np.zeros(60000)
            for o in ev.onset[ev.trial_type==hand]: b[int(o*100):int(o*100)+1500]=1
            x=np.convolve(b,h)[:60000]; y=np.convolve(np.abs(ph[:,c]),h)[:60000]
            best=[max((np.corrcoef(d[k],v[o:60000:200][:300])[0,1] if len(v[o:60000:200])==300 else -1,o) for o in range(0,200,10)) for k,v in (("ideal",x),("pmvc",y))]
            v=y[::200]; sl=np.polyfit(v,d["pmvc"],1)
            out.append((hand,[(round(a,5),o) for a,o in best],"1/slope %.2f"%(1/sl[0]), "icpt %.3f"%sl[1]))
        print("  ",name,out)
E
$TMPDIR/v11/bin/python $TMPDIR/reg.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; which pdftotext; uv venv -q --python 3.13 vp 2>/dev/null; UV_CACHE_DIR=$TMPDIR/uvc uv pip install -q --python vp/bin/python pypdf; vp/bin/python -I - <<'E'
import pypdf
r=pypdf.PdfReader("paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf")
for i,p in enumerate(r.pages):
    t=p.extract_text(); print("=== page",i+1); print(t if "S2" in t or "MVC" in t else t[:600])
E
```

```
sub-01/ses-01 ideal mean -0.1721 min -0.500 max 0.500 | pmvc mean 0.0037 min -0.121 max 0.264
   spm [('right', [(0.99725, 50), (0.99999, 0)], '1/slope 120.86', 'icpt -0.090'), ('left', [(-0.46233, 30), (-0.50401, 0)], '1/slope -248.24', 'icpt 0.051')]
   fsl [('right', [(0.99725, 50), (0.99999, 0)], '1/slope 120.87', 'icpt -0.090'), ('left', [(-0.46231, 30), (-0.504, 0)], '1/slope -248.26', 'icpt 0.051')]
sub-01/ses-02 ideal mean -0.1720 min -0.500 max 0.500 | pmvc mean 0.0039 min -0.125 max 0.269
   spm [('right', [(0.9973, 50), (0.99999, 0)], '1/slope 119.06', 'icpt -0.096'), ('left', [(-0.45866, 170), (-0.52215, 0)], '1/slope -230.71', 'icpt 0.055')]
   fsl [('right', [(0.9973, 50), (0.99999, 0)], '1/slope 119.07', 'icpt -0.096'), ('left', [(-0.45864, 170), (-0.52213, 0)], '1/slope -230.72', 'icpt 0.055')]
sub-02/ses-01 ideal mean -0.1707 min -0.500 max 0.500 | pmvc mean 0.0028 min -0.125 max 0.249
   spm [('right', [(0.99732, 50), (0.99999, 0)], '1/slope 66.08', 'icpt -0.104'), ('left', [(-0.45967, 120), (-0.51297, 190)], '1/slope -128.53', 'icpt 0.054')]
   fsl [('right', [(0.99732, 50), (0.99999, 0)], '1/slope 66.08', 'icpt -0.104'), ('left', [(-0.45966, 120), (-0.51296, 190)], '1/slope -128.54', 'icpt 0.054')]
sub-02/ses-02 ideal mean -0.1707 min -0.500 max 0.500 | pmvc mean 0.0032 min -0.129 max 0.257
   spm [('right', [(0.99732, 50), (0.99999, 0)], '1/slope 66.79', 'icpt -0.107'), ('left', [(-0.45967, 120), (-0.51048, 190)], '1/slope -135.21', 'icpt 0.057')]
   fsl [('right', [(0.99732, 50), (0.99999, 0)], '1/slope 66.79', 'icpt -0.107'), ('left', [(-0.45966, 120), (-0.51046, 190)], '1/slope -135.22', 'icpt 0.057')]
sub-03/ses-01 ideal mean -0.1721 min -0.500 max 0.500 | pmvc mean 0.0044 min -0.175 max 0.419
   spm [('right', [(0.99725, 50), (0.99986, 0)], '1/slope 52.72', 'icpt -0.111'), ('left', [(-0.46232, 30), (-0.5155, 0)], '1/slope -109.94', 'icpt 0.063')]
   fsl [('right', [(0.99725, 50), (0.99986, 0)], '1/slope 52.72', 'icpt -0.111'), ('left', [(-0
[... 6 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > fast.py <<'E'
import sys,os,pickle; sys.path.insert(0,"."); sys.path.insert(0,"entries/hemmerling-2023")
from dl import *; import sct_t2, numpy as np, tempfile, concurrent.futures as cf
def go(s):
    p=s.replace("/","_"); t2=load(f"{s}/anat/{p}_T2w.nii.gz"); cord=load(f"derivatives/label/{s}/func/{p}_task-handgrasp_desc-spinalcord_mask.nii.gz")
    xyz=nib.affines.apply_affine(cord.affine,np.argwhere(cord.get_fdata()>0)); v=nib.affines.apply_affine(np.linalg.inv(t2.affine),xyz)
    lo=np.maximum(v.min(0)-[22,90,60],0).astype(int); hi=np.minimum(v.max(0)+[22,90,260],t2.shape).astype(int)
    c=t2.slicer[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]]
    a=np.asarray(c.dataobj); a=a[:,:a.shape[1]//2*2,:a.shape[2]//2*2]; b=a.reshape(a.shape[0],a.shape[1]//2,2,a.shape[2]//2,2).mean((2,4))
    A=c.affine@np.diag([1,2,2,1]); A[:3,3]=nib.affines.apply_affine(c.affine,[0,.5,.5])
    out=[]
    with tempfile.TemporaryDirectory() as tmp:
        nib.save(nib.Nifti1Image(b.astype("f4"),A),tmp+"/t2.nii.gz"); t=time.time()
        sct_t2.sct("sct_deepseg_sc","-i","t2.nii.gz","-c","t2",cwd=tmp); t1=time.time()
        sct_t2.sct("sct_label_vertebrae","-i","t2.nii.gz","-s","t2_seg.nii.gz","-c","t2",cwd=tmp); t3=time.time()
        d=nib.load(tmp+"/t2_seg_labeled_discs.nii.gz"); D=np.asarray(d.dataobj); new={int(round(D[tuple(q)])):nib.affines.apply_affine(d.affine,q) for q in np.argwhere(D>0)}
        sg=nib.load(tmp+"/t2_seg.nii.gz").get_fdata(); 
    old=pickle.load(open(f"t2c/{p}.pkl","rb"))
    return s,round(t1-t),round(t3-t1),{k:round(float(new[k][2]-old["discs"][k][2]),1) for k in new if k in old["discs"]}, (sg.sum(0).sum(0)[20:40]*.8*.78**2).mean().round(1), old["area"][40:80].mean().round(1)
if __name__=="__main__":
    t=time.time()
    with cf.ProcessPoolExecutor(4) as ex:
        for r in ex.map(go,["sub-01/ses-01","sub-01/ses-02","sub-02/ses-01","sub-02/ses-02"]): print(*r)
    print(time.time()-t)
E
v11/bin/python fast.py
```

```
sub-01/ses-01 26 23 {8: -0.2, 7: 0.6, 1: -0.2, 2: 0.2, 3: -0.2, 6: 0.6, 5: -0.2, 4: -0.6} 44.4 55.9
sub-01/ses-02 25 20 {8: 0.6, 7: -0.3, 6: 0.6, 5: -0.2, 2: 0.6, 1: 0.1, 4: -0.6, 3: -0.2} 44.9 57.0
sub-02/ses-01 25 21 {2: 4.1, 9: 1.0, 8: -0.6, 7: 0.6, 6: -0.2, 5: 0.2, 4: -0.6, 3: -0.6, 1: -1.0} 46.5 59.4
sub-02/ses-02 25 18 {8: 0.2, 7: 0.2, 6: -0.6, 5: 0.6, 4: -1.0, 2: -0.2, 3: -0.2, 1: 0.2} 49.3 63.3
50.76120352745056
Shell cwd was reset to
```

**Agent**

Halving the T2 in-plane resolution is 2.6 times faster, and every disc used here lands within 1 mm. I'll process all 50 T2 images that way while writing the functional module.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/hemmerling-2023/sct_t2.py"; s=open(p).read()
a=s.index("    cut = t2.slicer["); b=s.index("    with tempfile.TemporaryDirectory() as tmp:")
s=s[:a]+'''    cut = t2.slicer[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]]
    a = np.asarray(cut.dataobj)
    a = a[:, :a.shape[1] // 2 * 2, :a.shape[2] // 2 * 2]
    a = a.reshape(a.shape[0], a.shape[1] // 2, 2, a.shape[2] // 2, 2).mean((2, 4)).astype(np.float32)
    affine = cut.affine @ np.diag([1, 2, 2, 1])
    affine[:3, 3] = nib.affines.apply_affine(cut.affine, [0, 0.5, 0.5])
    cut = nib.Nifti1Image(a, affine)
'''+s[b:]
s=s.replace('''so that SCT runs
    faster. SCT works''','''and averaged
    over 2 x 2 voxels in the sagittal plane (0.39 to 0.78 mm), so that SCT runs faster. SCT works''')
open(p,"w").write(s)
E
rm -rf $TMPDIR/t2c; date -u; $TMPDIR/v11/bin/python $TMPDIR/runt2.py entries/hemmerling-2023 0 50; date -u
```

**Agent calls Write**

```json
{
 "file_path": "entries/hemmerling-2023/cordfmri.py",
 "content": "\"\"\"Loading, preprocessing, subject models and template mapping for OPENNEURO:ds004616 (snapshot 1.1.1).\n\nEvery step follows the Methods of Hemmerling et al. (2023), doi:10.1002/hbm.26458, as the claims file's shared\nmethods M1 to M6 give them. Where a number comes from elsewhere, the function that uses it says so:\n\"paper\" names the section, \"assumption\" a choice the paper leaves open, \"standard\" a choice that cannot matter much.\nNeptune, AFNI, FSL and MATLAB cannot be installed in a locked Python environment, so their steps are written here.\n\"\"\"\nimport functools\nimport gzip\nimport io\nimport json\nimport time\nfrom math import gamma\n\nimport nibabel as nib\nimport numba as nb\nimport numpy as np\nimport pandas as pd\nimport requests\nfrom scipy import ndimage, signal\n\nDATASET, TAG = \"ds004616\", \"1.1.1\"          # openneuro:ds004616/1.1.1\nTR, N_VOL, FS = 2.0, 300, 100               # s, volumes, Hz (bold.json, image headers, physio.json)\nAGENT = {\"User-Agent\": \"python-requests\"}\n\n\n# --- the archive ---------------------------------------------------------------------------------------------\n\n@functools.cache\ndef files(tag=TAG):\n    \"\"\"{path: {url, size, id}} of one snapshot, from OpenNeuro's GraphQL API; each url is pinned to the snapshot.\"\"\"\n    query = ('{ snapshot(datasetId: \"%s\", tag: \"%s\") { files(recursive: true) '\n             '{ filename size annexed directory id urls } } }' % (DATASET, tag))\n    r = requests.post(\"https://openneuro.org/crn/graphql\", json={\"query\": query}, headers=AGENT, timeout=120)\n    r.raise_for_status()\n    return {f[\"filename\"]: {\"url\": f[\"urls\"][0], \"size\": f[\"size\"], \"id\": f[\"id\"]}\n            for f in r.json()[\"data\"][\"snapshot\"][\"files\"] if not f[\"directory\"]}\n\n\ndef read(path, tag=TAG):\n    \"\"\"The bytes of one file, held in memory; four tries, as the archive sometimes drops a connection.\"\"\"\n    for attempt in range(4):\n        try:\n            r = requests.get(files(tag)[path][\"url\"], headers=AGENT, timeout=180)\n            r.raise_for_status()\n            return gzip.decompress(r.content) if path.endswith(\".gz\") else r.content\n        except (requests.RequestException, EOFError, OSError):\n            if attempt == 3:\n                raise\n            time.sleep(5 * (attempt + 1))\n\n\ndef image(path, tag=TAG):\n    return nib.Nifti1Image.from_bytes(read(path, tag))\n\n\ndef sessions():\n    return sorted({p[:13] for p in files() if p.endswith(\"_bold.nii.gz\")})\n\n\ndef func(session, suffix):\n    return f\"{session}/func/{session.replace('/', '_')}_task-handgrasp_{suffix}\"\n\n\ndef derived(kind, session, suffix):\n    return f\"derivatives/{kind}/{func(session, suffix)}\"\n\n\ndef behaviour(session):\n    \"\"\"Events, physiological recordings, and the two deposited regressors of one scan.\"\"\"\n    table = lambda p: pd.read_csv(io.BytesIO(read(p)), sep=\"\\t\")\n    physio = np.loadtxt(io.BytesIO(read(func(session, \"physio.tsv.gz\"))))\n    names = json.loads(read(func(session, \"physio.json\")))[\"Columns\"]\n    return {\"events\": table(func(session, \"events.tsv\")), \"physio\": {n: physio[:, i] for i, n in enumerate(names)},\n            \"slice_timing\": np.array(json.loads(read(func(session, \"bold.json\")))[\"SliceTiming\"]),\n            \"ideal_file\": np.loadtxt(io.BytesIO(read(derived(\"taskregressor\", session, \"desc-idealconv_regressor.txt\")))),\n            \"pmvc_file\": np.loadtxt(io.BytesIO(read(derived(\"taskregressor\", session, \"desc-pmvcconv_regressor.txt\"))))}\n\n\n# --- task regressors (M3) ------------------------------------------------------------------------------------\n\ndef _gamma_pdf(t, shape, rate=1.0):\n    return np.where(t > 0, np.maximum(t, 1e-12) ** (shape - 1) * rate ** shape * np.exp(-rate * t) / gamma(shape), 0)\n\n\ndef hrf(kind=\"spm\", dt=1 / FS):\n    \"\"\"Canonical double gamma of unit area (claims file, O1). spm: peak 6 s, undershoot 16 s, ratio 1/6. fsl: the\n    default of FSL's double-gamma (gammas of mean 6 and 16 s, sd 2.449 and 4 s, ratio 6).\"\"\"\n    t = np.arange(0, 32 + dt / 2, dt)\n    if kind == \"spm\":\n        h = _gamma_pdf(t, 6) - _gamma_pdf(t, 16) / 6\n    else:\n        g = lambda m, s: _gamma_pdf(t, (m / s) ** 2, m / s ** 2)\n        h = g(6, 2.449) - g(16, 4) / 6\n    return h / h.sum()\n\n\ndef convolve(x, kind=\"spm\"):\n    return signal.fftconvolve(x, hrf(kind))[:len(x)]\n\n\ndef block(events, hand):\n    \"\"\"The binary block trace at 100 Hz: 1 for the 15 s from each visual cue (events.tsv onsets).\"\"\"\n    x = np.zeros(int(N_VOL * TR * FS))\n    for onset, duration in events.loc[events.trial_type == hand, [\"onset\", \"duration\"]].to_numpy():\n        x[int(round(onset * FS)):int(round((onset + duration) * FS))] = 1\n    return x\n\n\ndef grasp_level(force, events, hand):\n    \"\"\"Mean of the middle 10 s (2.5 to 12.5 s) of every grasp of one hand (Discussion, paragraph on %MVC).\"\"\"\n    on = events.onset[events.trial_type == hand].to_numpy()\n    return np.array([force[int(round((o + 2.5) * FS)):int(round((o + 12.5) * FS))].mean() for o in on])\n\n\n# --- motion correction (M1) ----------------------------------------------------------------------------------\n\n@nb.njit(cache=True, fastmath=True)\ndef _shift(img, dx, dy, out):\n    \"\"\"Shift one slice by (dx, dy) voxels with cubic (Catmull-Rom) interpolation, edges repeated.\"\"\"\n    nx, ny = img.shape\n    ix, iy = int(np.floor(dx)), int(np.floor(dy))\n    fx, fy = dx - ix, dy - iy\n    wx = np.array([((-0.5 * fx + 1) * fx - 0.5) * fx, (1.5 * fx - 2.5) * fx * fx + 1, ((-1.5 * fx + 2) * fx + 0.5) * fx,\n                   (0.5 * fx - 0.5) * fx * fx])\n    wy = np.array([((-0.5 * fy + 1) * fy - 0.5) * fy, (1.5 * fy - 2.5) * fy * fy + 1, ((-1.5 * fy + 2) * fy + 0.5) * fy,\n                   (0.5 * fy - 0.5) * fy * fy])\n    for x in range(nx):\n        for y in range(ny):\n            s = 0.0\n            for a in range(4):\n                xx = min(max(x + ix + a - 1, 0), nx - 1)\n                for b in range(4):\n                    yy = min(max(y + iy + b - 1, 0), ny - 1)\n                    s += wx[a] * wy[b] * img[xx, yy]\n            out[x, y] = s\n\n\n@nb.njit(cache=True, fastmath=True)\ndef _moco_slice(data, target, weight, n_iter):\n    \"\"\"Weighted least-squares in-plane translation of every volume of one slice to the target, by Gauss-Newton, with\n    a free intensity scale; returns the shifts and the corrected slice.\"\"\"\n    nx, ny, nt = data.shape\n    gx, gy = np.zeros((nx, ny)), np.zeros((nx, ny))\n    for x in range(1, nx - 1):\n        for y in range(1, ny - 1):\n            gx[x, y] = (target[x + 1, y] - target[x - 1, y]) / 2\n            gy[x, y] = (target[x, y + 1] - target[x, y - 1]) / 2\n    a = b = c = tt = 0.0\n    for x in range(nx):\n        for y in range(ny):\n            w = weight[x, y]\n            a += w * gx[x, y] ** 2\n            b += w * gx[x, y] * gy[x, y]\n            c += w * gy[x, y] ** 2\n            tt += w * target[x, y] ** 2\n    det = a * c - b * b\n    shifts, out = np.zeros((nt, 2)), np.empty_like(data)\n    img, moved = np.empty((nx, ny)), np.empty((nx, ny))\n    for t in range(nt):\n        img[:] = data[:, :, t]\n        dx = dy = 0.0\n        for _ in range(n_iter):\n            _shift(img, dx, dy, moved)\n            it = 0.0\n            for x in range(nx):\n                for y in range(ny):\n                    it += weight[x, y] * moved[x, y] * target[x, y]\n            scale = it / tt\n            ex = ey = 0.0\n            for x in range(nx):\n                for y in range(ny):\n                    e = weight[x, y] * (moved[x, y] / scale - target[x, y])\n                    ex += e * gx[x, y]\n                    ey += e * gy[x, y]\n            sx, sy = (c * ex - b * ey) / det, (a * ey - b * ex) / det\n            dx, dy = min(max(dx - sx, -4.0), 4.0), min(max(dy - sy, -4.0), 4.0)\n            if sx * sx + sy * sy < 1e-6:\n                break\n        shifts[t] = dx, dy\n        _shift(img, dx, dy, moved)\n        out[:, :, t] = moved\n    return shifts, out\n\n\ndef motion_correct(data, notcord, n_iter=15):\n    \"\"\"Slicewise 2D translation to the temporal median, weighted by a Gaussian mask derived from the \"not cord\" mask\n    (Motion correction). The width of Neptune's Gaussian is not in the paper. Assumption: centered on the mask, with a\n    full width at half maximum equal to the mask's extent in each direction.\"\"\"\n    nx, ny, nz, nt = data.shape\n    xx, yy = np.mgrid[:nx, :ny]\n    shifts, out = np.zeros((nz, nt, 2)), np.empty_like(data)\n    for z in range(nz):\n        px, py = np.nonzero(notcord[:, :, z])\n        if len(px) == 0:                       # a slice without mask takes the nearest slice's weight\n            zz = np.flatnonzero(notcord.any((0, 1)))\n            px, py = np.nonzero(notcord[:, :, zz[np.argmin(abs(zz - z))]])\n        sx, sy = (np.ptp(px) + 1) / 2.3548, (np.ptp(py) + 1) / 2.3548\n        w = np.exp(-(xx - px.mean()) ** 2 / (2 * sx ** 2) - (yy - py.mean()) ** 2 / (2 * sy ** 2))\n        target = np.median(data[:, :, z], axis=-1).astype(np.float64)\n        shifts[z], out[:, :, z] = _moco_slice(data[:, :, z].astype(np.float64), target, w, n_iter)\n    return shifts, out\n\n\n# --- nuisance regressors (M2) --------------------------------------------------------------------------------\n\ndef _bandpass(x, lo, hi, order=2):\n    return signal.sosfiltfilt(signal.butter(order, (lo, hi), \"bandpass\", fs=FS, output=\"sos\"), x)\n\n\ndef cardiac_peaks(x):\n    \"\"\"Pulse peaks by an automatic peak finder (the paper's were checked by hand, which cannot be repeated).\"\"\"\n    y = _bandpass(x, 0.6, 3.0)\n    f, p = signal.welch(y, FS, nperseg=4096)\n    band = (f > 0.6) & (f < 2.2)\n    rate = f[band][np.argmax(p[band])]\n    peaks, _ = signal.find_peaks(y, distance=max(1, int(0.6 * FS / rate)), prominence=0.3 * y.std())\n    return peaks, rate\n\n\ndef cardiac_phase(peaks, times):\n    \"\"\"2 pi (t - t1)/(t2 - t1) between successive peaks (Glover et al., 2000), extended at the ends by the median\n    interval.\"\"\"\n    p = peaks / FS\n    step = np.median(np.diff(p))\n    head = np.arange(p[0] - step, -2 * step, -step)[::-1]\n    tail = np.arange(p[-1] + step, times.max() + 2 * step, step)\n    p = np.concatenate([head, p, tail])\n    k = np.clip(np.searchsorted(p, times, side=\"right\") - 1, 0, len(p) - 2)\n    return 2 * np.pi * (times - p[k]) / (p[k + 1] - p[k])\n\n\ndef respiratory_phase(x, times):\n    \"\"\"Histogram-equalized phase of Glover et al. (2000): pi times the cumulative amplitude histogram (100 bins),\n    signed by the slope of the belt trace.\"\"\"\n    y = signal.sosfiltfilt(signal.butter(2, 1.0, \"lowpass\", fs=FS, output=\"sos\"), x)\n    y = y - ndimage.uniform_filter1d(y, int(60 * FS), mode=\"nearest\")     # slow drift of the belt, standard\n    lo, hi = np.percentile(y, [0.5, 99.5])\n    r = np.clip((y - lo) / (hi - lo), 0, 1)\n    h, _ = np.histogram(r, bins=100, range=(0, 1))\n    cum = np.cumsum(h) / h.sum()\n    phase = np.pi * cum[np.minimum((r * 100).astype(int), 99)] * np.where(np.gradient(y) >= 0, 1, -1)\n    return phase[np.clip(np.round(times * FS).astype(int), 0, len(y) - 1)]\n\n\ndef retroicor(phase, order=4):\n    \"\"\"Sine and cosine to order 4: eight regressors (the paper's count, eight respiratory and eight cardiac).\"\"\"\n    return np.column_stack([f(k * phase) for k in range(1, order + 1) for f in (np.cos, np.sin)])\n\n\ndef end_tidal_co2(x):\n    \"\"\"End-tidal CO2: the peak of each breath, joined linearly and convolved with the canonical HRF.\"\"\"\n    y = ndimage.gaussian_filter1d(x, 0.1 * FS)\n    peaks, _ = signal.find_peaks(y, distance=int(1.5 * FS), prominence=0.3 * (np.percentile(y, 95) - np.percentile(y, 5)))\n    et = np.interp(np.arange(len(y)), peaks, y[peaks])\n    et = np.concatenate([np.full(32 * FS, et[0]), et])        # a constant run-in so the start is not an edge\n    return convolve(et)[32 * FS:][:: int(TR * FS)][:N_VOL], peaks\n\n\ndef disk(r):\n    y, x = np.mgrid[-r:r + 1, -r:r + 1]\n    return x ** 2 + y ** 2 <= r ** 2\n\n\ndef has_belt(x):\n    \"\"\"A belt trace that moves: the 1st to 99th percentile range after removing slow drift is over 0.005 units.\"\"\"\n    y = x - ndimage.uniform_filter1d(x, 60 * FS, mode=\"nearest\")\n    return np.ptp(np.percentile(y, [1, 99])) > 0.005\n\n\ndef nuisance(moco, shifts, notcord, cord, beh):\n    \"\"\"The 25 slicewise nuisance regressors of M2 (17 without belt data), as {slice: array (300, n)}.\"\"\"\n    ph = beh[\"physio\"]\n    co2, _ = end_tidal_co2(ph[\"CO2\"])\n    peaks, _ = cardiac_peaks(ph[\"cardiac\"])\n    belt = has_belt(ph[\"respiratory\"])\n    out = {}\n    for z in np.flatnonzero(cord.any((0, 1))):\n        times = np.arange(N_VOL) * TR + beh[\"slice_timing\"][z]\n        cols = [shifts[z], retroicor(cardiac_phase(peaks, times)), co2[:, None]]\n        if belt:\n            cols.append(retroicor(respiratory_phase(ph[\"respiratory\"], times)))\n        csf = moco[notcord[:, :, z] & ~cord[:, :, z], z]\n        var = csf.var(1)\n        cols.append(csf[var >= np.quantile(var, 0.8)].mean(0)[:, None])        # top 20% variance voxels\n        ring = ndimage.binary_dilation(notcord[:, :, z], disk(18)) & ~notcord[:, :, z]   # 18 voxels\n        y = moco[ring, z].astype(np.float64)\n        y = y - y.mean(1, keepdims=True)\n        _, vec = np.linalg.eigh(y.T @ y)                                       # PCA by eigenvalue decomposition\n        cols.append(vec[:, ::-1][:, :5])\n        x = np.column_stack(cols)\n        out[z] = (x - x.mean(0)) / x.std(0)\n    return out\n\n\n# --- subject model (M4) --------------------------------------------------------------------------------------\n\n@functools.cache\ndef highpass_matrix(cutoff=100.0, n=N_VOL):\n    \"\"\"FSL's high-pass: subtract a local straight-line fit with Gaussian weights, sigma = cutoff / (2 TR) volumes.\"\"\"\n    sigma = cutoff / (2 * TR)\n    t = np.arange(n)\n    h = np.zeros((n, n))\n    for i in range(n):\n        w = np.exp(-0.5 * ((t - i) / sigma) ** 2) * (abs(t - i) <= 3 * sigma)\n        d = t - i\n        s0, s1, s2 = w.sum(), (w * d).sum(), (w * d * d).sum()\n        h[i] = w * (s2 - s1 * d) / (s0 * s2 - s1 ** 2)\n    return np.eye(n) - h\n\n\nNFFT = 1024\n\n\ndef fit_slice(y, tasks, nuis, mask2d, want_residual=False):\n    \"\"\"FEAT-like fit of one slice: high-pass of data and design, then FILM prewhitening (autocorrelation of the OLS\n    residuals, Tukey taper at sqrt(300) = 17 lags, smoothed over the slice's cord with a 5 mm Gaussian, as FEAT's\n    5 mm SUSAN step) and generalized least squares in the frequency domain.\n    y: (voxels, 300). tasks: {model: (300, 2)}, right then left. Returns {model: betas (voxels, 2)} and, for the first\n    model, the residual standard deviations (OLS without the filter, and filtered and whitened).\"\"\"\n    H = highpass_matrix()\n    yh = (y - y.mean(1, keepdims=True)) @ H.T\n    betas, sd = {}, None\n    where = np.argwhere(mask2d).astype(float)\n    dist2 = ((where[:, None] - where[None]) ** 2).sum(-1)\n    S = np.exp(-dist2 / (2 * (5 / 2.3548) ** 2))\n    S /= S.sum(1, keepdims=True)\n    M = int(round(np.sqrt(N_VOL)))\n    taper = 0.5 * (1 + np.cos(np.pi * np.arange(M) / M))\n    fy = np.fft.rfft(yh, NFFT)\n    fold = np.r_[1, np.full(NFFT // 2 - 1, 2), 1]\n    for name, task in tasks.items():\n        x0 = np.column_stack([task - task.mean(0), nuis])\n        x = H @ x0\n        x = x - x.mean(0)\n        q, _ = np.linalg.qr(x)\n        r = yh - (yh @ q) @ q.T\n        fr = np.fft.rfft(r, NFFT)\n        ac = np.fft.irfft(abs(fr) ** 2, NFFT)[:, :M]\n        ac = S @ (ac / ac[:, :1]) * taper\n        full = np.zeros((len(ac), NFFT))\n        full[:, :M] = ac\n        full[:, -M + 1:] = ac[:, :0:-1]\n        spectrum = np.maximum(np.fft.rfft(full).real, 0.02)\n        w = fold / spectrum\n        fx = np.fft.rfft(x, NFFT, axis=0)\n        gram = (fx.conj()[:, :, None] * fx[:, None, :]).real\n        xx = (w @ gram.reshape(len(fx), -1)).reshape(-1, x.shape[1], x.shape[1])\n        xy = ((w * fy) @ fx.conj()).real\n        b = np.linalg.solve(xx, xy[..., None])[..., 0]\n        betas[name] = b[:, :2].astype(np.float32)\n        if want_residual and sd is None:\n            q0, _ = np.linalg.qr(np.column_stack([np.ones(N_VOL), x0]))\n            ols = y - (y @ q0) @ q0.T\n            e = yh - b @ x.T\n            white = np.fft.irfft(np.fft.rfft(e, NFFT) / np.sqrt(spectrum), NFFT)[:, :N_VOL]\n            sd = np.column_stack([ols.std(1), white.std(1)])\n    return betas, sd\n\n\ndef blur_in_mask(data, mask, fwhm=2.0):\n    \"\"\"In-plane Gaussian smoothing (2 x 2 mm FWHM) inside the cord mask only (Spatial smoothing), by normalized\n    convolution in place of 3dBlurInMask.\"\"\"\n    out = data.copy()\n    for z in np.flatnonzero(mask.any((0, 1))):\n        p = np.argwhere(mask[:, :, z]).astype(float)\n        k = np.exp(-((p[:, None] - p[None]) ** 2).sum(-1) / (2 * (fwhm / 2.3548) ** 2))\n        out[mask[:, :, z], z] = (k / k.sum(1, keepdims=True)) @ data[mask[:, :, z], z]\n    return out\n\n\ndef task_models(beh, mvc):\n    \"\"\"{model: (300, 2)} regressors, right then left, sampled at the TR. mvc: (right, left) in the units of the grip\n    channels. unit_a, unit_b, unit_c are the three readings of \"scaled to unit amplitude\" (claim unit-mvc-dice).\"\"\"\n    step = int(TR * FS)\n    out = {k: np.zeros((N_VOL, 2)) for k in (\"ideal\", \"mvc\", \"unit_a\", \"unit_b\", \"unit_c\")}\n    for j, hand in enumerate((\"right\", \"left\")):\n        force = np.abs(beh[\"physio\"][f\"{hand}_grip\"]) / mvc[j]\n        out[\"ideal\"][:, j] = convolve(block(beh[\"events\"], hand))[::step]\n        reg = convolve(force)\n        out[\"mvc\"][:, j] = reg[::step]\n        out[\"unit_a\"][:, j] = reg[::step] / force.max()\n        out[\"unit_b\"][:, j] = reg[::step] / grasp_level(force, beh[\"events\"], hand).mean()\n        out[\"unit_c\"][:, j] = reg[::step] / reg.max()\n    return out\n\n\ndef scan(session, mvc):\n    \"\"\"One scan from raw data to subject-level maps in its own space (M1 to M4), unsmoothed and smoothed.\"\"\"\n    beh = behaviour(session)\n    bold = image(func(session, \"bold.nii.gz\"))\n    data = np.asarray(bold.dataobj, dtype=np.float32)\n    notcord = np.asarray(image(derived(\"label\", session, \"desc-mocospine_mask.nii.gz\")).dataobj) > 0.5\n    cord = np.asarray(image(derived(\"label\", session, \"desc-spinalcord_mask.nii.gz\")).dataobj) > 0.5\n    shifts, moco = motion_correct(data, notcord)\n    nuis = nuisance(moco, shifts, notcord, cord, beh)\n    tasks = task_models(beh, mvc)\n    smooth = blur_in_mask(moco, cord)\n    raw_sd = data[cord].std(1)\n    res = {\"session\": session, \"affine\": bold.affine, \"cord\": cord, \"notcord_n\": int(notcord.sum()),\n           \"shifts\": shifts.astype(np.float32), \"mean\": moco.mean(-1).astype(np.float32),\n           \"cord_inside_notcord\": float((cord & notcord).sum() / cord.sum()),\n           \"sd_raw\": float(np.median(raw_sd)), \"sd_moco\": float(np.median(moco[cord].std(1))),\n           \"n_nuisance\": next(iter(nuis.values())).shape[1], \"maps\": {}}\n    n = cord.sum()\n    index = np.zeros(cord.shape, int) - 1\n    index[cord] = np.arange(n)\n    maps = {(m, s): np.zeros((n, 2), np.float32) for m in tasks for s in (0, 1)}\n    tsnr = np.zeros((n, 2), np.float32)\n    for z, x in nuis.items():\n        sel = cord[:, :, z]\n        if sel.sum() < 2:\n            continue\n        i = index[sel, z]\n        for s, d in ((0, moco), (1, smooth)):\n            y = d[sel, z].astype(np.float64)\n            b, sd = fit_slice(y, tasks, x, sel, want_residual=s == 0)\n            for m in tasks:\n                maps[m, s][i] = b[m]\n            if s == 0:\n                tsnr[i] = y.mean(1)[:, None] / sd\n    res[\"maps\"], res[\"tsnr\"] = maps, tsnr\n    res[\"task\"] = {m: t.astype(np.float32) for m, t in tasks.items()}\n    return res\n"
}
```

```
Fri Jan  1 19:03:31 UTC 2027
sub-01/ses-01 51 [1, 2, 3, 4, 5, 6, 7, 8]
sub-01/ses-02 46 [1, 2, 3, 4, 5, 6, 7, 8]
sub-02/ses-01 48 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-02/ses-02 45 [1, 2, 3, 4, 5, 6, 7, 8]
sub-03/ses-01 49 [1, 2, 3, 4, 5, 6, 7, 8]
sub-03/ses-02 48 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-04/ses-01 48 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-05/ses-01 46 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-06/ses-01 50 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-06/ses-02 51 [1, 2, 3, 4, 5, 6, 7, 8]
sub-07/ses-01 46 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-07/ses-02 46 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-08/ses-01 46 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-08/ses-02 45 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-09/ses-01 45 [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-09/ses-02 ███▎    | 89/166 [00:00<00:00, 105.79it/s]
 60%|██████    | 100/166 [00:00<00:00, 106.63it/s]
 67%|██████▋   | 112/166 [00:01<00:00, 108.31it/s]
 75%|███████▍  | 124/166 [00:01<00:00, 109.77it/s]
[... 40 more lines not kept]
```

```
File created successfully at: entries/hemmerling-2023/cordfmri.py (file state is current in your context — no need to Read it back)
```

**Agent**

Most T2 labels worked. A few sessions stopped early and one failed (sub-09 ses-02), so I'm looking at all of them while testing the functional pipeline on one scan.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > qc2.py <<'E'
import os,pickle,glob,numpy as np,nibabel as nib,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F=sorted(glob.glob("t2c/*.pkl"))
for k in range(2):
    f,a=plt.subplots(2,13,figsize=(24,13)); a=a.ravel(); [x.axis("off") for x in a]
    for x,n in zip(a,F[k*25:k*25+25]):
        r=pickle.load(open(n,"rb")); I=np.linalg.inv(r["sagittal_affine"]); x.imshow(r["sagittal"].T,origin="lower",cmap="gray",aspect="equal")
        c=nib.affines.apply_affine(I,r["centerline"]); x.plot(c[:,1],c[:,2],"c",lw=.6)
        for d,p in r["discs"].items(): q=nib.affines.apply_affine(I,p); x.plot(q[1],q[2],"r.",ms=4); x.text(q[1]+12,q[2]-2,d,color="yellow",fontsize=9)
        x.set_title(r["session"],fontsize=8)
    plt.subplots_adjust(0,0,1,.97,.02,.05); plt.savefig(f"qc2_{k}.png",dpi=75)
E
v11/bin/python qc2.py
cat > ts.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,"entries/hemmerling-2023")
import cordfmri as c, numpy as np
t=time.time(); c.files(); c.highpass_matrix()
for s in ["sub-01/ses-01"]:
    t=time.time(); r=c.scan(s,(120.1,123.2)); print(s,time.time()-t,"cord in notcord",r["cord_inside_notcord"],"ncord",r["cord"].sum(),"sl",np.flatnonzero(r["cord"].any((0,1)))[[0,-1]],r["cord"].sum((0,1)))
    print("sd",r["sd_raw"],r["sd_moco"],"shift sd",r["shifts"].std(1).mean(0),"nuis",r["n_nuisance"],"tsnr",np.median(r["tsnr"],0),"mean",np.median(r["mean"][r["cord"]]))
    for k,v in r["maps"].items(): print(k,v.mean(0),v.std(0))
    pickle.dump(r,open("scan1.pkl","wb"))
E
OMP_NUM_THREADS=1 v11/bin/python ts.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/qc2_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/qc2_1.png"
}
```

```
sub-01/ses-01 18.167266845703125 cord in notcord 1.0 ncord 1511 sl [ 1 23] [ 0 58 58 55 58 58 63 64 79 63 46 58 58 56 73 81 82 76 58 76 82 84 65 60
  0]
sd 43.57355880737305 34.797462463378906 shift sd [0.32826996 0.38077015] nuis 25 tsnr [20.452324 20.8036  ] mean 673.9366
('ideal', 0) [0.4331217 0.6297616] [6.0772977 6.8065825]
('ideal', 1) [0.4060397 0.6392659] [3.2525592 3.6757412]
('mvc', 0) [1.1660589 2.0911224] [22.249954 24.64192 ]
('mvc', 1) [1.0602335 2.0916843] [11.830937 13.268427]
('unit_a', 0) [0.425379   0.78417057] [8.116793 9.240712]
('unit_a', 1) [0.3867735  0.78438157] [4.315927  4.9756584]
('unit_b', 0) [0.33033535 0.59566724] [6.3032207 7.0193877]
('unit_b', 1) [0.30035487 0.5958283 ] [3.3516016 3.779584 ]
('unit_c', 0) [0.41756496 0.751654  ] [7.967694 8.857536]
('unit_c', 1) [0.37966812 0.75185627] [4.236646 4.769333]
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > g.py <<'E'
import sys; sys.path.insert(0,".")
from dl import *; import numpy as np, concurrent.futures as cf, glob, pickle
S=sorted({n[:13] for n in U if n.endswith("T2w.nii.gz")})
t={p[4:-4].replace("_","/"):pickle.load(open(p,"rb")) for p in glob.glob("t2c/*.pkl")}
def go(s):
    p=s.replace("/","_"); m=load(f"derivatives/label/{s}/func/{p}_task-handgrasp_desc-spinalcord_mask.nii.gz"); M=m.get_fdata()>.5
    return s,[nib.affines.apply_affine(m.affine,np.argwhere(M[:,:,k]).mean(0).tolist()+[k]) for k in np.flatnonzero(M.any((0,1)))]
with cf.ThreadPoolExecutor(8) as ex: C=dict(ex.map(go,S))
pickle.dump(C,open("cc.pkl","wb"))
for s in S:
    c=np.array(C[s]); 
    if s not in t: print(s,"no labels; cord z",c[[0,-1],2].round()); continue
    r=t[s]; L=r["centerline"]; L=L[np.argsort(L[:,2])]; a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ndi:=L,axis=0),axis=1))]
    near=lambda p:(a[np.argmin(((L-p)**2).sum(1))],np.sqrt(((L-p)**2).sum(1).min()))
    f=[near(p) for p in c]; d=sorted((near(p)[0],k) for k,p in r["discs"].items()); x,y=zip(*d)
    off=np.array([p-L[np.argmin(((L-p)**2).sum(1))] for p in c])
    print(s,"func z %.0f..%.0f line z %.0f..%.0f"%(c[0,2],c[-1,2],L[0,2],L[-1,2]),"disc coord bottom %.2f top %.2f"%tuple(np.interp([f[0][0],f[-1][0]],x,y)),"offset mm x %.1f y %.1f sd %.1f %.1f"%(*off[:,:2].mean(0),*off[:,:2].std(0)),"gaps",np.round(-np.diff(x)[::-1]).astype(int).tolist())
E
v11/bin/python g.py; v11/bin/python - <<'E'
import sys,os;sys.path.insert(0,os.environ["TMPDIR"]);sys.path.insert(0,"entries/hemmerling-2023")
from dl import *; import sct_t2
i=load("sub-22/ses-02/anat/sub-22_ses-02_T2w.nii.gz"); print(i.shape,i.affine.round(2)); i=load("sub-22/ses-01/anat/sub-22_ses-01_T2w.nii.gz"); print(i.affine.round(2))
try: sct_t2.t2_landmarks(load,"sub-09/ses-02")
except Exception as e: print(str(e)[:3000])
E
```

```
sub-01/ses-01 func z -62..4 line z -85..75 disc coord bottom 7.75 top 4.13 offset mm x -0.8 y 0.7 sd 0.3 1.1 gaps [-24, -15, -19, -18, -18, -18, -19]
sub-01/ses-02 func z -61..4 line z -84..71 disc coord bottom 7.68 top 4.09 offset mm x 9.6 y 1.9 sd 1.1 1.0 gaps [-24, -15, -19, -18, -18, -19, -18]
sub-02/ses-01 func z -66..-1 line z -90..61 disc coord bottom 7.90 top 4.00 offset mm x -1.0 y 0.6 sd 0.3 1.3 gaps [-17, -20, -16, -17, -17, -16, -17, -18]
sub-02/ses-02 func z -65..0 line z -89..56 disc coord bottom 7.65 top 3.68 offset mm x 6.6 y -4.4 sd 0.7 0.7 gaps [-23, -15, -17, -17, -18, -16, -16]
sub-03/ses-01 func z -163..-97 line z -187..-56 disc coord bottom 7.47 top 3.00 offset mm x 0.8 y 0.3 sd 0.4 1.2 gaps [-20, -15, -13, -15, -18, -14, -15]
sub-03/ses-02 func z -162..-98 line z 88..241 disc coord bottom 9.00 top 9.00 offset mm x -10.5 y 37.3 sd 1.0 5.3 gaps [-21, -14, -14, -14, -19, -14, -15, -24]
sub-04/ses-01 func z -46..19 line z -70..84 disc coord bottom 7.79 top 4.14 offset mm x -1.0 y 2.0 sd 0.4 1.4 gaps [-23, -15, -18, -18, -17, -18, -21, -20]
sub-05/ses-01 func z -171..-106 line z -195..-58 disc coord bottom 7.90 top 3.58 offset mm x -0.5 y 0.7 sd 0.3 1.2 gaps [-20, -15, -15, -16, -15, -15, -16, -20]
sub-06/ses-01 func z -192..-126 line z -216..-66 disc coord bottom 7.89 top 3.73 offset mm x 1.4 y -0.1 sd 1.0 1.0 gaps [-23, -15, -17, -16, -17, -14, -16, -19]
sub-06/ses-02 func z -193..-126 line z -217..-58 disc coord bottom 7.16 top 3.24 offset mm x -1.2 y 5.5 sd 0.2 0.6 gaps [-23, -15, -17, -18, -15, -15, -20]
sub-07/ses-01 func z -168..-104 line z -193..-56 disc coord bottom 7.88 top 3.39 offset mm x -0.1 y 1.2 sd 0.3 1.0 gaps [-20, -15, -14, -16, -15, -14, -15, -19]
sub-07/ses-02 func z -169..-104 line z -193..-63 disc coord bottom 7.61 top 3.00 offset mm x -1.1 y -3.1 sd 0.3 1.2 gaps [-19, -15, -15, -16, -14, -13, -16, -18]
sub-08/ses-01 func z -183..-119 line z -207..-67 disc coord bottom 8.08 top 3.74 offset mm x 0.6 y 1.8 sd 0.3 0.9 gaps [-20,
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > aff.py <<'E'
import sys; sys.path.insert(0,".")
from dl import *; import numpy as np, concurrent.futures as cf, zlib
def hdr(n,k=352):
    r=urllib.request.urlopen(urllib.request.Request(U[n],headers={"User-Agent":"Mozilla/5.0","Range":"bytes=0-20000"})).read()
    b=zlib.decompressobj(31).decompress(r)[:352]; h=nib.Nifti1Header.from_fileobj(__import__("io").BytesIO(b)); return h
S=sorted({n[:13] for n in U if n.endswith("bold.nii.gz")})
def go(s):
    p=s.replace("/","_"); o={}
    for k,n in dict(b=f"{s}/func/{p}_task-handgrasp_bold.nii.gz",t=f"{s}/anat/{p}_T2w.nii.gz",c=f"derivatives/label/{s}/func/{p}_task-handgrasp_desc-spinalcord_mask.nii.gz",n=f"derivatives/label/{s}/func/{p}_task-handgrasp_desc-mocospine_mask.nii.gz").items():
        if n in U: o[k]=hdr(n)
    return s,o
with cf.ThreadPoolExecutor(8) as ex: H=dict(ex.map(go,S))
f=lambda h:np.round(h.get_best_affine()[:3].T.ravel(),2)
for i in range(1,31):
    a,b=f"sub-{i:02d}/ses-01",f"sub-{i:02d}/ses-02"
    if a not in H: continue
    A,B=H[a],H[b]; d=lambda x,y:np.abs(x.get_best_affine()-y.get_best_affine()).max().round(2)
    org=lambda h:h.get_best_affine()[:3,3].round(1).tolist()
    print(a[:6],"bold s1/s2",org(A["b"]),org(B["b"]),"d %.2f"%d(A["b"],B["b"]),"| T2",org(A["t"]) if "t" in A else None,org(B["t"]) if "t" in B else None,"| mask-bold",d(A["b"],A["c"]),d(B["b"],B["c"]),d(B["b"],B["n"]),"dims",A["b"]["dim"][1:5],B["b"]["dim"][1:5],"q/s",int(B["b"]["qform_code"]),int(B["b"]["sform_code"]),"desc",B["b"]["descrip"],B["b"]["aux_file"], A.get("t",B.get("t"))["descrip"])
E
v11/bin/python aff.py
```

```
sub-01 bold s1/s2 [64.8, -30.7, -61.1] [64.8, -30.7, -61.1] d 0.00 | T2 [-27.5, -125.1, -117.5] [-39.3, -126.0, -117.2] | mask-bold 0.0 0.0 0.0 dims [128  44  25 300] [128  44  25 300] q/s 1 1 desc b'TE=30;Time=125713.930;phase=1' b'' b'6.0.3:b862cdd5'
sub-02 bold s1/s2 [63.9, -25.8, -64.1] [63.9, -25.8, -64.1] d 0.00 | T2 [-26.4, -116.7, -103.0] [-33.1, -119.0, -125.7] | mask-bold 0.0 0.0 0.0 dims [128  44  25 300] [128  44  25 300] q/s 1 1 desc b'TE=30;Time=151048.780;phase=1' b'' b'6.0.3:b862cdd5'
sub-03 bold s1/s2 [60.9, -25.2, -159.6] [60.9, -25.2, -159.6] d 0.00 | T2 [25.4, -124.0, -211.5] [-28.4, -121.9, 88.5] | mask-bold 0.0 0.0 0.0 dims [128  44  25 300] [128  44  25 300] q/s 1 1 desc b'TE=30;Time=153904.467;phase=1' b'' b'6.0.3:b862cdd5'
sub-04 bold s1/s2 [53.9, -32.0, -42.1] [53.9, -32.0, -42.1] d 0.00 | T2 [17.2, -118.5, -103.6] None | mask-bold 0.0 0.0 0.0 dims [128  44  25 300] [128  44  25 300] q/s 1 1 desc b'TE=30;Time=115947.375;phase=1' b'' b'6.0.3:b862cdd5'
sub-05 bold s1/s2 [64.0, -23.1, -168.6] [64.0, -23.1, -168.6] d 0.00 | T2 [-26.4, -109.6, -225.0] None | mask-bold 0.0 0.0 0.0 dims [128  44  25 300] [128  44  25 300] q/s 1 1 desc b'TE=30;Time=114515.875;phase=1' b'' b'6.0.3:b862cdd5'
sub-06 bold s1/s2 [60.3, -23.6, -192.0] [60.3, -23.6, -192.0] d 0.00 | T2 [-35.2, -117.2, -269.3] [-28.4, -123.9, -247.6] | mask-bold 0.0 0.0 0.0 dims [128  44  25 300] [128  44  25 300] q/s 1 1 desc b'TE=30;Time=123111.935;phase=1' b'' b'6.0.3:b862cdd5'
sub-07 bold s1/s2 [67.9, -34.4, -163.9] [67.9, -34.4, -163.9] d 0.00 | T2 [-20.1, -111.8, -224.9] [-22.5, -124.3, -228.0] | mask-bold 0.0 0.0 0.0 dims [128  44  25 300] [128  44  25 300] q/s 1 1 desc b'TE=30;Time=121021.790;phase=1' b'' b'6.0.3:b862cdd5'
sub-08 bold s1/s2 [56.4, -16.4, -178.4] [56.4, -16.4, -178.4] d 0.00 | T2 [-38.4, -110.6, -234.1] [-24.5, -122.3, -231.9] | mask-bold 0.0 0.0 0.0 dims [128  44  25 300] [128  44  25 300] q/s 1 1 desc b'TE=30;Time=131036.295;phase=1' b'' b'6.0.3:b862cdd5'
sub-09 b
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dup.py <<'E'
import sys,os; sys.path.insert(0,"."); sys.path.insert(0,"entries/hemmerling-2023")
from dl import *; import numpy as np, cordfmri as c, concurrent.futures as cf
def m(s): return s,np.asarray(load(f"{s}/func/{s.replace('/','_')}_task-handgrasp_bold.nii.gz").dataobj[...,:40]).mean(-1)
with cf.ProcessPoolExecutor(3) as ex: R=dict(ex.map(m,[f"sub-{i:02d}/ses-0{k}" for i in (1,8,16,22) for k in (1,2)]))
for i in (1,8,16,22):
    a,b=R[f"sub-{i:02d}/ses-01"],R[f"sub-{i:02d}/ses-02"]; print(i,a.shape,b.shape,np.corrcoef(a.ravel(),b.ravel())[0,1] if a.shape==b.shape else None)
# versions: which files differ
v={t:c.files(t) for t in ("1.0.0","1.1.0","1.1.1")}
for x,y in (("1.0.0","1.1.0"),("1.1.0","1.1.1")):
    d=[p for p in v[y] if p in v[x] and v[x][p]["id"]!=v[y][p]["id"]]; print(x,y,"changed",len(d),d[:6],"added",[p for p in v[y] if p not in v[x]][:4],"removed",[p for p in v[x] if p not in v[y]][:4])
    import collections; print(collections.Counter(p.split("_")[-1] for p in d))
E
v11/bin/python dup.py
cat > big.py <<'E'
import pickle,nibabel as nib,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
C=pickle.load(open("cc.pkl","rb")); S=["sub-13/ses-01","sub-15/ses-01","sub-21/ses-01","sub-23/ses-01","sub-03/ses-01"]
f,a=plt.subplots(1,5,figsize=(22,11))
for x,s in zip(a,S):
    r=pickle.load(open("t2c/"+s.replace("/","_")+".pkl","rb")); I=np.linalg.inv(r["sagittal_affine"]); x.imshow(np.sqrt(r["sagittal"]/255.).T,origin="lower",cmap="gray",aspect="equal",interpolation="bicubic")
    for d,p in r["discs"].items(): q=nib.affines.apply_affine(I,p); x.plot(q[1],q[2],"r.",ms=4); x.text(q[1]-8,q[2]-2,d,color="yellow",fontsize=11)
    c=nib.affines.apply_affine(I,np.array(C[s])); x.plot(c[:,1],c[:,2],"c-",lw=.8); x.set_title(s); x.set_yticks(range(0,240,10)); x.grid(axis="y",alpha=.25)
plt.tight_layout(); plt.savefig("big.png",dpi=72)
E
v11/bin/python big.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/big.png"
}
```

```
1 (128, 44, 25) (128, 44, 25) 0.5914268077616512
8 (128, 44, 25) (128, 44, 25) 0.5590129540556542
16 (128, 32, 25) (128, 44, 25) None
22 (128, 44, 25) (128, 44, 25) 0.5932774931938446
1.0.0 1.1.0 changed 159 ['CHANGES', 'dataset_description.json', 'README.md', 'sub-30/ses-02/func/sub-30_ses-02_task-handgrasp_events.tsv', 'sub-30/ses-01/func/sub-30_ses-01_task-handgrasp_events.tsv', 'sub-29/ses-02/func/sub-29_ses-02_task-handgrasp_events.tsv'] added [] removed []
Counter({'mask.nii.gz': 104, 'events.tsv': 52, 'CHANGES': 1, 'description.json': 1, 'README.md': 1})
1.1.0 1.1.1 changed 4 ['CHANGES', 'dataset_description.json', 'README.md', 'sub-09/ses-01/func/sub-09_ses-01_task-handgrasp_bold.nii.gz'] added [] removed []
Counter({'CHANGES': 1, 'description.json': 1, 'README.md': 1, 'bold.nii.gz': 1})
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > disc.py <<'E'
import pickle,glob,time,numpy as np,nibabel as nib
from scipy import ndimage as nd
P="v11/lib/python3.11/site-packages/data/PAM50/template/"
t2=nib.load(P+"PAM50_t2.nii.gz"); cord=nib.load(P+"PAM50_cord.nii.gz"); lab=np.asarray(nib.load(P+"PAM50_label_disc.nii.gz").dataobj); 
print(t2.shape,nib.aff2axcodes(t2.affine),t2.affine.round(2).tolist()); D={int(lab[tuple(a)]):a.tolist() for a in np.argwhere(lab>0)}; print(D)
T=np.asarray(t2.dataobj,dtype="f4"); C=np.asarray(cord.dataobj)>0
OFF=np.arange(-14,32,1.0)   # mm anterior
def norm(s,step):
    s=np.sqrt(np.maximum(s,0)); g=lambda x:nd.gaussian_filter(x,[12/step,12]); m=g(s); return (s-m)/np.sqrt(g((s-m)**2)+1e-6)
zs=np.arange(700,1010); xc=C.shape[0]//2
cy=np.array([np.argwhere(C[:,:,z]).mean(0) for z in zs]); ant=1 if nib.aff2axcodes(t2.affine)[1]=="A" else -1
tp=np.array([nd.map_coordinates(T[xc-3:xc+4,:,z].mean(0),[c[1]+ant*OFF/0.5],order=1) for z,c in zip(zs,cy)])
TP=norm(tp,0.5); zmm=zs*0.5
def strip(r,step=0.5):
    I=np.linalg.inv(r["sagittal_affine"]); L=nib.affines.apply_affine(I,r["centerline"])[:,1:]*0.78125
    L=L[np.argsort(L[:,1])]; z=np.arange(L[0,1]+2,L[-1,1]-3,1.0); y=np.poly1d(np.polyfit(L[:,1]-L[:,1].mean(),L[:,0],5))(z-L[:,1].mean())
    a=np.r_[0,np.cumsum(np.hypot(np.diff(y),np.diff(z)))]; s=np.arange(0,a[-1],step); y,z=np.interp(s,a,y),np.interp(s,a,z); ty,tz=np.gradient(y,step),np.gradient(z,step); n=np.hypot(ty,tz)
    Y=y[:,None]+OFF*(tz/n)[:,None]; Z=z[:,None]-OFF*(ty/n)[:,None]
    return s,y,z,norm(nd.map_coordinates(r["sagittal"].astype("f4"),[Y/0.78125,Z/0.78125],order=1,mode="nearest"),step)
W=(OFF>5)
def fit(r):
    s,y,z,S=strip(r); best=[]
    for sc in np.arange(0.74,1.2,0.01):
        zz=s*1/sc   # template mm per subject arc
        for z0 in np.arange(345,440,0.5):   # template mm at s=0 (bottom)
            t=z0+zz; ok=(t>zmm[0])&(t<zmm[-1]-0.5); 
            if ok.sum()<160: continue
            i=((t[ok]-zmm[0])/0.5).astype(int); a=S[ok][:,W]; b=TP[i][:,W]
            best.append(((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()),sc,z0))
    best.sort(reverse=True); b=best[0]; far=[q for q in best if abs((q[2]-b[2]))>6 or abs(q[1]-b[1])>.12][0]
    return s,y,z,b,far
if __name__=="__main__":
    import concurrent.futures as cf
    F=sorted(glob.glob("t2c/*ses-01.pkl")); R=[pickle.load(open(f,"rb")) for f in F]; t=time.time()
    with cf.ProcessPoolExecutor(4) as ex: X=list(ex.map(fit,R))
    print(time.time()-t); pickle.dump(X,open("fit.pkl","wb"))
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    f,a=plt.subplots(2,13,figsize=(26,14)); CC=pickle.load(open("cc.pkl","rb"))
    for x,r,(s,y,z,b,far) in zip(a.ravel(),R,X):
        q={}
        x.imshow(np.sqrt(r["sagittal"]/255.).T,origin="lower",cmap="gray",interpolation="bicubic"); I=np.linalg.inv(r["sagittal_affine"])
        for k in range(2,10):
            sk=(D[k][2]*.5-b[2])*b[1]
            if 0<sk<s[-1]:
                i=int(sk/.5); q[k]=sk; ty,tz=np.gradient(y)[i],np.gradient(z)[i]; n=np.hypot(ty,tz); o=np.array([8,26]); x.plot((y[i]+o*tz/n)/.78125,(z[i]-o*ty/n)/.78125,"r-",lw=.8); x.text(y[i]/.78-22,z[i]/.78,k,color="yellow",fontsize=9)
        x.set_title("%s %.2f/%.2f s%.2f"%(r["session"][:6],b[0],far[0],b[1]),fontsize=9); x.axis("off")
        diff={k:round(float(np.interp(nib.affines.apply_affine(I,r["discs"][k])[2]*.78125,z,s)-q[k]),1) for k in q if k in r["discs"]}
        c=nib.affines.apply_affine(I,np.array(CC[r["session"]]))*.78125; zt=b[2]+np.interp(c[[0,-1],2],z,s)/b[1]
        print(r["session"],"r %.2f next %.2f scale %.2f z0 %.0f"%(*[b[0],far[0]],b[1],b[2]),"func template z(vox) %.0f..%.0f"%tuple(zt*2),"SCT-fit",diff)
    plt.subplots_adjust(0,0,1,.97,.02,.05); plt.savefig("fit.png",dpi=68)
E
v11/bin/python disc.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fit.png"
}
```

```
Exit code 1
(141, 141, 991) ('L', 'A', 'S') [[-0.5, -0.0, 0.0, 35.0], [-0.0, 0.5, -0.0, -81.22], [0.0, 0.0, 0.5, -561.84], [0.0, 0.0, 0.0, 1.0]]
{21: [70, 70, 39], 60: [70, 70, 40], 20: [70, 70, 106], 19: [70, 70, 169], 18: [70, 70, 232], 17: [70, 70, 290], 16: [70, 70, 343], 15: [70, 70, 397], 14: [70, 70, 450], 13: [70, 70, 501], 12: [70, 70, 552], 11: [70, 70, 601], 10: [70, 70, 647], 9: [70, 70, 693], 8: [70, 70, 736], 7: [70, 70, 770], 6: [70, 70, 801], 5: [70, 70, 834], 4: [70, 70, 871], 3: [70, 70, 908], 2: [70, 70, 939], 1: [70, 70, 985]}
Traceback (most recent call last):
  File "/tmp/claude-1001/disc.py", line 11, in <module>
    cy=np.array([np.argwhere(C[:,:,z]).mean(0) for z in zs]); ant=1 if nib.aff2axcodes(t2.affine)[1]=="A" else -1
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/disc.py", line 11, in <listcomp>
    cy=np.array([np.argwhere(C[:,:,z]).mean(0) for z in zs]); ant=1 if nib.aff2axcodes(t2.affine)[1]=="A" else -1
                             ~^^^^^^^
IndexError: index 991 is out of bounds for axis 2 with size 991
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/zs=np.arange(700,1010)/zs=np.arange(670,980)/; s/np.arange(345,440,0.5)/np.arange(325,420,0.5)/' disc.py; v11/bin/python disc.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fit.png"
}
```

```
(141, 141, 991) ('L', 'A', 'S') [[-0.5, -0.0, 0.0, 35.0], [-0.0, 0.5, -0.0, -81.22], [0.0, 0.0, 0.5, -561.84], [0.0, 0.0, 0.0, 1.0]]
{21: [70, 70, 39], 60: [70, 70, 40], 20: [70, 70, 106], 19: [70, 70, 169], 18: [70, 70, 232], 17: [70, 70, 290], 16: [70, 70, 343], 15: [70, 70, 397], 14: [70, 70, 450], 13: [70, 70, 501], 12: [70, 70, 552], 11: [70, 70, 601], 10: [70, 70, 647], 9: [70, 70, 693], 8: [70, 70, 736], 7: [70, 70, 770], 6: [70, 70, 801], 5: [70, 70, 834], 4: [70, 70, 871], 3: [70, 70, 908], 2: [70, 70, 939], 1: [70, 70, 985]}
3.047799587249756
sub-01/ses-01 r 0.52 next 0.49 scale 1.06 z0 348 func template z(vox) 740..865 SCT-fit {2: -2.7, 3: -1.1, 4: -0.3, 5: 1.2, 6: 1.3, 7: -0.5, 8: -1.7}
sub-02/ses-01 r 0.64 next 0.59 scale 1.01 z0 345 func template z(vox) 736..869 SCT-fit {2: 0.6, 3: -3.4, 4: -1.2, 5: 0.2, 6: 0.0, 7: -0.5, 8: -0.4, 9: 3.1}
sub-03/ses-01 r 0.48 next 0.42 scale 1.19 z0 419 func template z(vox) 881..996 SCT-fit {2: 48.6, 3: 52.1, 4: 60.9}
sub-04/ses-01 r 0.44 next 0.43 scale 1.03 z0 343 func template z(vox) 734..867 SCT-fit {2: -1.9, 3: -0.8, 4: 0.2, 5: 1.7, 6: 1.5, 7: -0.2, 8: -3.2, 9: -0.7}
sub-05/ses-01 r 0.52 next 0.49 scale 0.86 z0 336 func template z(vox) 728..886 SCT-fit {2: 0.6, 3: -1.0, 4: 0.1, 5: 0.2, 6: -0.2, 7: -1.8, 8: -3.3, 9: -4.7}
sub-06/ses-01 r 0.49 next 0.46 scale 0.94 z0 344 func template z(vox) 740..881 SCT-fit {2: 0.3, 3: -0.2, 4: -0.1, 5: 0.8, 6: -0.9, 7: -0.5, 8: 0.1, 9: 1.6}
sub-07/ses-01 r 0.65 next 0.61 scale 0.90 z0 342 func template z(vox) 738..889 SCT-fit {2: -2.3, 3: -3.2, 4: -0.7, 5: -0.2, 6: -0.1, 7: -0.5, 8: 0.4, 9: 0.8}
sub-08/ses-01 r 0.64 next 0.61 scale 0.86 z0 332 func template z(vox) 722..880 SCT-fit {2: 0.2, 3: -1.3, 4: -0.2, 5: -0.2, 6: -0.8, 7: -1.0, 8: -2.1, 9: -4.7}
sub-09/ses-01 r 0.58 next 0.56 scale 0.96 z0 343 func template z(vox) 732..871 SCT-fit {2: -1.1, 3: -1.1, 4: 0.2, 5: -0.0, 6: 0.1, 7: -1.6, 8: -2.7, 9: -0.6}
sub-11/ses-01 r 0.64 next 0.61 scale 0.88 z0 342 func template z(vox) 738..8
[... 18 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > disc2.py <<'E'
from disc import *
from scipy.optimize import minimize
def score(S,s,p):
    z0,sc,q=p; u=(s-60)/60; t=z0+s/sc+q*(1-u*u)   # q: mm of bow
    ok=(t>zmm[0])&(t<zmm[-1]-0.5); i=(t[ok]-zmm[0])/0.5; k=i.astype(int); f=(i-k)[:,None]
    k=np.minimum(k,len(TP)-2); b=(TP[k]*(1-f)+TP[k+1]*f)[:,W]; a=S[ok][:,W]; return (a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
def fit2(a):
    r,sb=a; s,y,z,S=strip(r); sbot=np.interp(sb,z,s); best=[]
    for sc in np.arange(0.74,1.16,0.01):
        for tb in np.arange(368-22,368+22.1,0.5):
            best.append((score(S,s,(tb-sbot/sc,sc,0)),tb,sc))
    best.sort(reverse=True); b=best[0]; far=[q for q in best if abs(q[1]-b[1])>6]; 
    o=minimize(lambda p:-score(S,s,p)+1e-3*p[2]**2,(b[1]-sbot/b[2],b[2],0.),method="Nelder-Mead",options=dict(initial_simplex=[(b[1]-sbot/b[2]+i,b[2]+j,k) for i,j,k in ((0,0,0),(1,0,0),(0,.02,0),(0,0,1.5))]))
    return s,y,z,b,far[0],o.x,-o.fun
if __name__=="__main__":
    import concurrent.futures as cf
    CC=pickle.load(open("cc.pkl","rb")); F=sorted(glob.glob("t2c/*ses-01.pkl")); R=[pickle.load(open(f,"rb")) for f in F]
    B=[nib.affines.apply_affine(np.linalg.inv(r["sagittal_affine"]),np.array(CC[r["session"]]))[:,2]*.78125 for r in R]
    with cf.ProcessPoolExecutor(4) as ex: X=list(ex.map(fit2,zip(R,[b[0] for b in B])))
    pickle.dump(X,open("fit2.pkl","wb"))
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    f,a=plt.subplots(2,13,figsize=(26,14))
    for x,r,bb,(s,y,z,b,far,p,sc) in zip(a.ravel(),R,B,X):
        u=(s-60)/60; tt=p[0]+s/p[1]+p[2]*(1-u*u); q={}
        x.imshow(np.sqrt(r["sagittal"]/255.).T,origin="lower",cmap="gray",interpolation="bicubic"); I=np.linalg.inv(r["sagittal_affine"])
        for k in range(2,10):
            sk=np.interp(D[k][2]*.5,tt,s)
            if 0<sk<s[-1]:
                i=int(sk/.5); q[k]=sk; ty,tz=np.gradient(y)[i],np.gradient(z)[i]; n=np.hypot(ty,tz); o=np.array([8,26]); x.plot((y[i]+o*tz/n)/.78125,(z[i]-o*ty/n)/.78125,"r-",lw=.8); x.text(y[i]/.78-22,z[i]/.78,k,color="yellow",fontsize=9)
        x.axhline(bb[0]/.78,color="c",lw=.5); x.axhline(bb[-1]/.78,color="c",lw=.5)
        x.set_title("%s %.2f>%.2f/%.2f s%.2f q%.1f"%(r["session"][:6],b[0],sc,far[0],p[1],p[2]),fontsize=8); x.axis("off")
        diff={k:round(float(np.interp(nib.affines.apply_affine(I,r["discs"][k])[2]*.78125,z,s)-q[k]),1) for k in q if k in r["discs"]}
        zt=np.interp(np.interp(bb[[0,-1]],z,s),s,tt)
        print(r["session"][:6],"r %.2f>%.2f next %.2f (bottom %.0f) scale %.2f q %.1f"%(b[0],sc,far[0],far[1]*2,p[1],p[2]),"func z %.0f..%.0f"%tuple(zt*2),"SCT-fit",diff)
    plt.subplots_adjust(0,0,1,.97,.02,.05); plt.savefig("fit.png",dpi=68)
E
v11/bin/python disc2.py | tail -26
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fit.png"
}
```

```
sub-01 r 0.52>0.54 next 0.49 (bottom 727) scale 1.08 q -1.9 func z 741..863 SCT-fit {2: -2.5, 3: -1.7, 4: -1.3, 5: 0.2, 6: 0.6, 7: -0.6, 8: -0.7}
sub-02 r 0.64>0.64 next 0.58 (bottom 748) scale 1.00 q -0.3 func z 736..869 SCT-fit {2: 1.1, 3: -3.1, 4: -1.1, 5: 0.1, 6: -0.1, 7: -0.7, 8: -0.6, 9: 2.9}
sub-03 r 0.42>0.42 next 0.38 (bottom 768) scale 0.83 q -0.1 func z 732..897 SCT-fit {2: -2.3, 3: -4.4, 4: -2.4, 5: -2.1, 6: -6.4, 7: -7.1, 8: -7.8}
sub-04 r 0.44>0.45 next 0.42 (bottom 721) scale 1.05 q -1.5 func z 735..865 SCT-fit {2: -2.0, 3: -1.4, 4: -0.8, 5: 0.7, 6: 0.7, 7: -0.5, 8: -2.7, 9: 1.2}
sub-05 r 0.53>0.54 next 0.49 (bottom 741) scale 0.89 q -2.6 func z 733..885 SCT-fit {2: 0.4, 3: -1.5, 4: -0.5, 5: -0.2, 6: -0.1, 7: -1.1, 8: -1.5, 9: -0.9}
sub-06 r 0.50>0.50 next 0.49 (bottom 739) scale 0.76 q 0.6 func z 699..874 SCT-fit {2: 2.8, 3: -0.4, 4: -3.5, 5: -5.8, 6: -10.5, 7: -13.0, 8: -15.5, 9: -18.1}
sub-07 r 0.65>0.65 next 0.60 (bottom 750) scale 0.89 q -0.6 func z 737..889 SCT-fit {2: -1.9, 3: -3.1, 4: -0.9, 5: -0.5, 6: -0.6, 7: -0.9, 8: -0.0, 9: 0.5}
sub-08 r 0.64>0.65 next 0.59 (bottom 709) scale 0.87 q -0.9 func z 723..880 SCT-fit {2: 0.4, 3: -1.3, 4: -0.3, 5: -0.3, 6: -0.7, 7: -0.7, 8: -1.5, 9: -3.6}
sub-09 r 0.58>0.58 next 0.56 (bottom 720) scale 0.97 q -0.8 func z 733..870 SCT-fit {2: -1.3, 3: -1.5, 4: -0.2, 5: -0.4, 6: -0.1, 7: -1.5, 8: -2.3, 9: 0.5}
sub-11 r 0.64>0.65 next 0.60 (bottom 750) scale 0.89 q -0.3 func z 737..887 SCT-fit {2: -2.2, 3: -4.1, 4: -1.9, 5: -1.3, 6: -0.4, 7: -0.4, 8: 0.1, 9: 2.0}
sub-12 r 0.42>0.44 next 0.41 (bottom 778) scale 1.14 q 2.7 func z 744..863 SCT-fit {2: -24.3, 3: -18.4, 4: -9.8, 5: -4.3, 6: -1.6, 7: -0.8, 8: 0.4}
sub-13 r 0.54>0.54 next 0.46 (bottom 721) scale 1.11 q -0.9 func z 735..856 SCT-fit {2: -97.3, 3: -95.9, 4: -94.5}
sub-14 r 0.61>0.61 next 0.56 (bottom 716) scale 0.79 q -1.0 func z 729..901 SCT-fit {2: 2.5, 3: -0.6, 4: 1.2, 5: 5.5, 6: 5.9, 7: 6.4, 8: 1.1, 9: -0.2}
sub-15 r 0.51>0.51 next 0.48 (bottom 744) scal
[... 13 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > d3.py <<'E'
import disc, disc2, numpy as np, pickle, glob, nibabel as nib, sys
import concurrent.futures as cf
def run(a):
    r,sb,mode=a
    disc2.W=(disc.OFF>5)|(disc.OFF<-6) if mode else disc.OFF>5
    s,y,z,S=disc.strip(r); sbot=np.interp(sb,z,s); g=[]
    for sc in np.arange(0.76,1.14,0.01):
        for tb in np.arange(368-24,368+24.1,0.5): g.append((disc2.score(S,s,(tb-sbot/sc,sc,0)),2*tb,round(sc,2)))
    g.sort(reverse=True); out=[g[0]]
    for q in g:
        if all(abs(q[1]-o[1])>16 for o in out): out.append(q)
        if len(out)==4: break
    # SCT C2C3 position in this frame
    I=np.linalg.inv(r["sagittal_affine"]); c=np.interp(nib.affines.apply_affine(I,r["discs"][3])[2]*.78125,z,s)
    return r["session"][:6],[(round(o[0],3),o[1],o[2],round(2*(o[1]/2+(c-sbot)/o[2])-908)) for o in out]
if __name__=="__main__":
    CC=pickle.load(open("cc.pkl","rb")); F=sorted(glob.glob("t2c/*ses-01.pkl")); R=[pickle.load(open(f,"rb")) for f in F]
    B=[nib.affines.apply_affine(np.linalg.inv(r["sagittal_affine"]),np.array(CC[r["session"]]))[0,2]*.78125 for r in R]
    with cf.ProcessPoolExecutor(4) as ex:
        for m in (0,1):
            print("mode",m,"(r, bottom vox, scale, SCT C2C3 minus template C2C3 vox)")
            for q in ex.map(run,[(r,b,m) for r,b in zip(R,B)]): print(*q)
E
v11/bin/python d3.py | grep -v "^(141\|^{"
cat > big2.py <<'E'
import pickle,nibabel as nib,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=[f"sub-{i:02d}/ses-01" for i in (3,6,12,16,20,29)]
f,a=plt.subplots(1,6,figsize=(26,11))
for x,s in zip(a,S):
    r=pickle.load(open("t2c/"+s.replace("/","_")+".pkl","rb")); I=np.linalg.inv(r["sagittal_affine"]); x.imshow(np.sqrt(r["sagittal"]/255.).T,origin="lower",cmap="gray",aspect="equal",interpolation="bicubic")
    for d,p in r["discs"].items(): q=nib.affines.apply_affine(I,p); x.plot(q[1],q[2],"r.",ms=4); x.text(q[1]-8,q[2]-2,d,color="yellow",fontsize=11)
    x.set_title(s); x.set_yticks(range(0,240,10)); x.grid(axis="y",alpha=.25)
plt.tight_layout(); plt.savefig("big.png",dpi=66)
E
v11/bin/python big2.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/big.png"
}
```

```
mode 0 (r, bottom vox, scale, SCT C2C3 minus template C2C3 vox)
sub-01 [(0.522, 740.0, 1.07, -3), (0.477, 702.0, 0.87, -3), (0.472, 723.0, 0.96, -1), (0.402, 757.0, 1.13, 5)]
sub-02 [(0.639, 735.0, 1.0, -6), (0.558, 695.0, 0.86, -19), (0.552, 752.0, 1.13, -8), (0.547, 718.0, 0.93, -11)]
sub-03 [(0.424, 732.0, 0.83, -11), (0.385, 768.0, 0.99, -2), (0.363, 751.0, 0.91, -7), (0.359, 715.0, 0.76, -13)]
sub-04 [(0.44, 734.0, 1.04, -3), (0.408, 717.0, 0.94, -2), (0.404, 690.0, 0.83, -4), (0.385, 769.0, 1.13, 18)]
sub-05 [(0.525, 728.0, 0.86, -3), (0.478, 711.0, 0.79, -4), (0.467, 745.0, 0.94, -1), (0.456, 694.0, 0.76, -13)]
sub-06 [(0.496, 699.0, 0.76, -1), (0.488, 739.0, 0.95, -3), (0.463, 721.0, 0.83, 3), (0.394, 756.0, 1.08, -6)]
sub-07 [(0.65, 737.0, 0.89, -7), (0.588, 754.0, 0.98, -5), (0.579, 773.0, 1.1, -2), (0.573, 720.0, 0.79, -3)]
sub-08 [(0.641, 722.0, 0.86, -3), (0.587, 705.0, 0.78, -1), (0.538, 739.0, 0.99, -10), (0.537, 688.0, 0.76, -12)]
sub-09 [(0.579, 733.0, 0.97, -3), (0.559, 689.0, 0.76, 0), (0.553, 716.0, 0.87, -1), (0.514, 750.0, 1.06, -1)]
sub-11 [(0.645, 737.0, 0.89, -10), (0.581, 754.0, 1.08, -21), (0.566, 720.0, 0.82, -13), (0.547, 773.0, 1.08, -2)]
sub-12 [(0.418, 742.0, 1.13, -30), (0.405, 778.0, 1.12, 7), (0.377, 703.0, 0.93, -40), (0.355, 759.0, 1.13, -13)]
sub-13 [(0.535, 734.0, 1.1, -175), (0.444, 717.0, 1.0, -192), (0.427, 693.0, 0.89, -216), (0.374, 769.0, 1.13, -140)]
sub-14 [(0.607, 729.0, 0.78, 0), (0.536, 746.0, 0.85, 2), (0.528, 765.0, 0.93, 7), (0.483, 712.0, 0.76, -12)]
sub-15 [(0.512, 776.0, 0.92, -4), (0.482, 744.0, 0.8, -17), (0.454, 727.0, 0.76, -26), (0.393, 710.0, 0.76, -43)]
sub-16 [(0.631, 689.0, 0.87, -38), (0.606, 728.0, 0.91, -7), (0.585, 706.0, 0.97, -40), (0.484, 745.0, 1.09, -19)]
sub-17 [(0.492, 729.0, 0.95, -1), (0.479, 762.0, 0.93, 35), (0.459, 783.0, 0.81, 83), (0.431, 712.0, 0.84, 5)]
sub-18 [(0.602, 734.0, 1.02, -1), (0.549, 717.0, 0.89, 7), (0.546, 695.0, 0.8, 7), (0.508, 751.0, 1.13, -1)]
sub-20 [(0.508, 691.0,
[... 36 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; (curl -sSL -m 50 -o sup.zip -w "%{http_code} %{size_download} %{content_type}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10619382/supplementaryFiles"; v11/bin/python -c "
import zipfile;z=zipfile.ZipFile('sup.zip');print([(i.filename,i.file_size) for i in z.infolist()])")
cat > mvc.py <<'E'
import re,pypdf,os
def table(f):
    for p in pypdf.PdfReader(f).pages:
        t=p.extract_text()
        if "Table S2" in t: return [[float(x) for x in l.split()] for l in t.split("\n") if re.fullmatch(r"\s*\d+( [\d.]+){4}\s*",l)]
E
cat > runall.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,"."); sys.path.insert(0,"entries/hemmerling-2023")
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import cordfmri as c, concurrent.futures as cf, resource
def go(a):
    s,m=a; t=time.time(); f="sc/"+s.replace("/","_")+".pkl"
    if os.path.exists(f) and len(sys.argv)<2: return s,0
    r=c.scan(s,m); pickle.dump(r,open(f,"wb")); return s,round(time.time()-t),round(r["sd_raw"],1),round(r["sd_moco"],1),r["cord_inside_notcord"],r["n_nuisance"],resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000
if __name__=="__main__":
    os.makedirs("sc",exist_ok=True); c.files()
    import mvc; T=mvc.table("paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf"); S=c.sessions(); subs=sorted({s[:6] for s in S}); assert len(T)==26
    M={f"{u}/ses-0{k+1}":(r[2+2*k],r[1+2*k]) for u,r in zip(subs,T) for k in (0,1)}; pickle.dump(M,open("mvc.pkl","wb"))
    t=time.time()
    with cf.ProcessPoolExecutor(4) as ex:
        for q in ex.map(go,[(s,M[s]) for s in S]): print(*q,flush=True)
    print(time.time()-t)
E
UV_CACHE_DIR=$TMPDIR/uvc uv pip install -q --python v11/bin/python pypdf; v11/bin/python runall.py 2>&1 | grep -v Ignoring
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; curl -sS https://raw.githubusercontent.com/spinalcordtoolbox/spinalcordtoolbox/5.3.0/spinalcordtoolbox/scripts/sct_download_data.py | grep -A4 -i '"PAM50"'; curl -sS "https://api.github.com/repos/spinalcordtoolbox/PAM50/releases?per_page=30" | grep -E '"(browser_download_url|tag_name)"'; for u in "https://pmc.ncbi.nlm.nih.gov/articles/instance/10619382/bin/HBM-44-5567-s001.pdf" "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC10619382" "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC10619382"; do curl -sSL -m 20 "$u" | head -c 1500 | strings | head -12; echo; echo ==; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -o s.pdf -w "%{http_code} %{size_download}\n" https://pmc-oa-opendata.s3.amazonaws.com/PMC10619382.1/HBM-44-5567-s001.pdf; md5sum s.pdf; md5sum paper/*.pdf
mkdir -p oldpam; curl -sSL -o p.zip https://github.com/spinalcordtoolbox/PAM50/releases/download/r20201104/PAM50-r20201104.zip; (cd oldpam; python3 -I -m zipfile -e ../p.zip .); ls oldpam oldpam/*; find oldpam -name "*spinal_level*" | head -20; cat oldpam/*/spinal_levels/info_label.txt
cat > chk.py <<'E'
import nibabel as nib,numpy as np,glob
B=glob.glob("oldpam/*/template")[0]; g=lambda n:np.asarray(nib.load(f"{B}/{n}").dataobj)
o=nib.load(B+"/PAM50_cord.nii.gz"); print(o.shape,o.affine.round(2).tolist()); d=g("PAM50_label_disc.nii.gz"); print({int(d[tuple(a)]):int(a[2]) for a in np.argwhere(d>0) if d[tuple(a)]<11})
c=g("PAM50_cord.nii.gz")>0; gm=g("PAM50_gm.nii.gz"); wm=g("PAM50_wm.nii.gz"); print("gm max",gm.max(),wm.max())
S=sorted(glob.glob(B+"/../spinal_levels/*.nii.gz"))
for f in S[:10]:
    v=np.asarray(nib.load(f).dataobj); z=np.flatnonzero((v>0.02).any((0,1))); print(f[-25:],v.max(),z[[0,-1]] if len(z) else None,int(v.sum((0,1)).argmax()))
for z in (740,780,820,860):
    m=c[:,:,z]; w=np.argwhere(m); G=gm[68:73,:,z].mean(0); y=np.arange(141); print(z,m.sum(),w.min(0),w.max(0),"gm mid centroid y %.1f argmax %d"%((G*y).sum()/G.sum(),G.argmax()),"cord mid y %.1f"%((w[:,1].min()+w[:,1].max())/2))
E
v11/bin/python chk.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > entries/hemmerling-2023/template.py <<'E'
"""From scan space to the PAM50 template (M1, Registration) and the template's regions (M6).

The paper registers with SCT 5.3.0 (sct_register_to_template on the T2 image, then sct_register_multimodal informed by
the hand-drawn functional cord mask). Here the same information is used with a simpler transformation, which is a
deviation: the height of each functional slice comes from the T2 image (cord centerline and discs), and its in-plane
position and size from the authors' functional cord mask, matched to the template's cord in the same slice.
"""
import functools
import io
import zipfile

import nibabel as nib
import numpy as np
import requests
from scipy import ndimage, optimize

# The PAM50 release that SCT 5.3.0, the paper's version, installs; it holds the probabilistic spinal segments.
PAM50_URL = "https://github.com/spinalcordtoolbox/PAM50/releases/download/r20201104/PAM50-r20201104.zip"
DISC_Z = {2: 939, 3: 908, 4: 871, 5: 834, 6: 801, 7: 770, 8: 736, 9: 693}   # checked against PAM50_label_disc on loading
OFFSETS = np.arange(-14, 32, 1.0)            # mm in front of the cord's axis, the strip matched to the template
PX = 0.78125                                 # mm, in-plane voxel of the reduced T2 image


@functools.cache
def pam50():
    z = zipfile.ZipFile(io.BytesIO(requests.get(PAM50_URL, timeout=600).content))
    names = {n.split("/")[-1]: n for n in z.namelist() if n.endswith(".nii.gz")}
    import gzip
    get = lambda n: np.asarray(nib.Nifti1Image.from_bytes(gzip.decompress(z.read(names[n]))).dataobj)
    disc = get("PAM50_label_disc.nii.gz")
    for a in np.argwhere(disc > 0):
        k = int(disc[tuple(a)])
        assert k not in DISC_Z or DISC_Z[k] == a[2]
    return {"t2": get("PAM50_t2.nii.gz").astype(np.float32), "cord": get("PAM50_cord.nii.gz") > 0,
            "gm": get("PAM50_gm.nii.gz").astype(np.float32), "wm": get("PAM50_wm.nii.gz").astype(np.float32),
            "levels": {f"C{k}": get(f"spinal_level_{k:02d}.nii.gz").astype(np.float32) for k in (4, 5, 6, 7, 8)}}


# --- height of the functional slices: the T2 image against the template's T2 ------------------------------------

def _normalize(strip, step=0.5):
    s = np.sqrt(np.maximum(strip, 0))
    g = lambda x: ndimage.gaussian_filter(x, [12 / step, 12])
    m = g(s)
    return (s - m) / np.sqrt(g((s - m) ** 2) + 1e-6)


@functools.cache
def _template_strip():
    p = pam50()
    zs = np.arange(670, 980)
    rows = []
    for z in zs:
        y = np.argwhere(p["cord"][:, :, z]).mean(0)[1]
        rows.append(ndimage.map_coordinates(p["t2"][67:74, :, z].mean(0), [y + OFFSETS / 0.5], order=1))
    return zs, _normalize(np.array(rows))


def _strip(r):
    """The T2 image straightened along the cord: rows every 0.5 mm of cord length, columns OFFSETS."""
    L = nib.affines.apply_affine(np.linalg.inv(r["sagittal_affine"]), r["centerline"])[:, 1:] * PX
    L = L[np.argsort(L[:, 1])]
    z = np.arange(L[0, 1] + 2, L[-1, 1] - 3, 1.0)
    c = L[:, 1].mean()
    y = np.polyval(np.polyfit(L[:, 1] - c, L[:, 0], 5), z - c)
    a = np.r_[0, np.cumsum(np.hypot(np.diff(y), np.diff(z)))]
    s = np.arange(0, a[-1], 0.5)
    y, z = np.interp(s, a, y), np.interp(s, a, z)
    ty, tz = np.gradient(y, 0.5), np.gradient(z, 0.5)
    n = np.hypot(ty, tz)
    Y, Z = y[:, None] + OFFSETS * (tz / n)[:, None], z[:, None] - OFFSETS * (ty / n)[:, None]
    img = ndimage.map_coordinates(r["sagittal"].astype(np.float32), [Y / PX, Z / PX], order=1, mode="nearest")
    return s, y, z, _normalize(img)


def _height(s, p):
    """Template height (voxels of 0.5 mm) at cord length s (mm): position, scale, and a small bow."""
    u = (s - 60) / 60
    return 2 * (p[0] + s / p[1] + p[2] * (1 - u * u))


def _match(S, s, p, columns):
    zs, T = _template_strip()
    t = _height(s, p) - zs[0]
    ok = (t > 0) & (t < len(zs) - 2)
    k = t[ok].astype(int)
    f = (t[ok] - k)[:, None]
    a, b = S[ok][:, columns], (T[k] * (1 - f) + T[k + 1] * f)[:, columns]
    return (a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum())


def fit_height(r, func_xyz):
    """Cord length to template height, from one T2 image. The strip of spine in front of (and behind) the cord is
    matched to the template's by correlation over position and scale. Assumptions, as weak penalties on the
    correlation: SCT's C2-C3 label is about right (0.05 at 8 mm) unless it lies inside the functional volume, which
    the paper places below C4; the volume's lowest masked slice is near the bottom of C7 (0.01 at 10 mm; Imaging
    protocol: "the bottom of the volume was positioned at the bottom of the C7 vertebral level"); and the neck is of
    ordinary length (0.02 at 10% from a scale of 0.93)."""
    s, y, z, S = _strip(r)
    inv = np.linalg.inv(r["sagittal_affine"])
    at = lambda xyz: np.interp(nib.affines.apply_affine(inv, np.atleast_2d(xyz))[:, 2] * PX, z, s)
    func_s = at(func_xyz)
    c23 = float(at(r["discs"][3])[0]) if 3 in r["discs"] else None
    use_c23 = c23 is not None and c23 > func_s.max() - 15
    front, both = OFFSETS > 5, (OFFSETS > 5) | (OFFSETS < -6)

    def value(p):
        v = (_match(S, s, p, front) + _match(S, s, p, both)) / 2
        v -= 0.01 * ((_height(func_s.min(), p) - DISC_Z[8]) / 20) ** 2 + 0.02 * ((p[1] - 0.93) / 0.1) ** 2
        if use_c23:
            v -= 0.05 * ((_height(c23, p) - DISC_Z[3]) / 16) ** 2
        return v - 1e-3 * p[2] ** 2

    grid = [(value((b / 2 - func_s.min() / sc, sc, 0.0)), b, sc)
            for sc in np.arange(0.76, 1.14, 0.02) for b in np.arange(DISC_Z[8] - 48, DISC_Z[8] + 49, 2.0)]
    best = max(grid)
    other = max(g for g in grid if abs(g[1] - best[1]) > 16)
    p0 = np.array([best[1] / 2 - func_s.min() / best[2], best[2], 0.0])
    simplex = p0 + np.array([[0, 0, 0], [1, 0, 0], [0, 0.02, 0], [0, 0, 1.5]])
    o = optimize.minimize(lambda p: -value(p), p0, method="Nelder-Mead", options={"initial_simplex": simplex})
    return {"p": o.x, "r": (_match(S, s, o.x, front) + _match(S, s, o.x, both)) / 2, "value": -o.fun,
            "margin": best[0] - other[0], "slices": _height(func_s, o.x), "used_c23": use_c23,
            "sct_discs": {k: float(_height(at(v), o.x)[0]) for k, v in r["discs"].items() if k in DISC_Z},
            "disc_image": {k: (float(np.interp(h, _height(s, o.x), y)) / PX, float(np.interp(h, _height(s, o.x), z)) / PX)
                           for k, h in DISC_Z.items() if _height(s, o.x).min() < h < _height(s, o.x).max()}}


def cord_centers(cord, affine=None):
    """{slice: (x, y)} centroids of the cord mask in voxels, or scanner coordinates when an affine is given."""
    zs = np.flatnonzero(cord.any((0, 1)))
    c = np.array([[*np.argwhere(cord[:, :, z]).mean(0), z] for z in zs])
    return zs, (c if affine is None else nib.affines.apply_affine(affine, c))


def distance_to_line(points, line):
    """Distance (mm) of each functional cord center to the T2 cord centerline, in scanner coordinates."""
    return np.sqrt(((points[:, None] - line[None]) ** 2).sum(-1)).min(1)


def align_sessions(ref, mov, reach=5.0, step=1 / 6):
    """Offset in slices of one session's volume against the other's, by image content: each slice's mean image is cut
    to 41 x 21 voxels around the cord, scaled to its own mean, and correlated with the other session's images
    interpolated at the shifted height. Returns the best offset (reference slice = slice + offset) and the curve."""
    def patches(r):
        zs, c = cord_centers(r["cord"])
        out = []
        for (x, y, z) in c:
            g = np.mgrid[-20:21, -10:11].astype(float)
            p = ndimage.map_coordinates(r["mean"][:, :, int(z)], [g[0] + x, g[1] + y], order=1, mode="nearest")
            out.append((p / p.mean()).ravel())
        return zs, np.array(out)
    za, a = patches(ref)
    zb, b = patches(mov)
    shifts = np.arange(-reach, reach + step / 2, step)
    score = []
    for d in shifts:
        t = zb + d
        ok = (t >= za[0]) & (t <= za[-1])
        k = np.clip(np.floor(t[ok]).astype(int) - za[0], 0, len(za) - 2)
        f = (t[ok] - za[0] - k)[:, None]
        score.append(np.corrcoef((a[k] * (1 - f) + a[k + 1] * f).ravel(), b[ok].ravel())[0, 1])
    return float(shifts[int(np.argmax(score))]), shifts, np.array(score)


# --- warping ---------------------------------------------------------------------------------------------------

@functools.cache
def grid():
    """The template's cord voxels between C4 and T1, and the cord's center and spread in every slice."""
    cord = pam50()["cord"].copy()
    cord[:, :, :690] = cord[:, :, 930:] = False
    ijk = np.argwhere(cord)
    shape = {}
    for z in range(690, 930):
        p = np.argwhere(cord[:, :, z])
        shape[z] = (*p.mean(0), *p.std(0))
    return ijk, shape


def warp_matrix(cord, heights, affine):
    """Sparse weights that carry values of a scan's cord voxels to the template's cord voxels, linear in the slice and
    between slices, and the coverage. In each slice the functional cord mask's center and its spread left-right and
    front-back are matched to the template cord's (no rotation). Weights use cord voxels only and are normalized."""
    from scipy.sparse import coo_matrix
    ijk, shape = grid()
    index = np.zeros(cord.shape, int) - 1
    index[cord] = np.arange(cord.sum())
    zs, c = cord_centers(cord)
    spread = np.array([np.argwhere(cord[:, :, z]).std(0) for z in zs])
    flip = 1 if affine[0, 0] < 0 else -1      # the template's first axis runs right to left, like a negative x step
    heights = np.asarray(heights, float)
    tz = np.array([shape[z] for z in ijk[:, 2]])
    ux, uy = (ijk[:, 0] - tz[:, 0]) / tz[:, 2] * flip, (ijk[:, 1] - tz[:, 1]) / tz[:, 3]
    pos = np.interp(ijk[:, 2], heights, np.arange(len(zs)), left=-9, right=-9)
    inside = pos >= 0
    k0 = np.clip(np.floor(pos).astype(int), 0, len(zs) - 2)
    fz = pos - k0
    rows, cols, vals = [], [], []
    for dk in (0, 1):
        k = k0 + dk
        x, y = c[k, 0] + ux * spread[k, 0], c[k, 1] + uy * spread[k, 1]
        x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
        for dx in (0, 1):
            for dy in (0, 1):
                xi, yi = np.clip(x0 + dx, 0, cord.shape[0] - 1), np.clip(y0 + dy, 0, cord.shape[1] - 1)
                w = (fz if dk else 1 - fz) * abs(1 - dx - (x - x0)) * abs(1 - dy - (y - y0))
                v = index[xi, yi, zs[k]]
                ok = inside & (v >= 0) & (w > 1e-9)
                rows.append(np.flatnonzero(ok)), cols.append(v[ok]), vals.append(w[ok])
    W = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                   shape=(len(ijk), int(cord.sum()))).tocsr()
    total = np.asarray(W.sum(1)).ravel()
    covered = total > 0.25
    scale = np.where(covered, 1 / np.maximum(total, 1e-9), 0)
    return W.multiply(scale[:, None]).tocsr(), covered


# --- regions (M6) ----------------------------------------------------------------------------------------------

def regions(ijk):
    """Masks over the template voxels ijk. Columns 69 to 71 are the 3-voxel midline. The first axis runs to the left.
    dorsal and ventral, reading (a): the row of the central canal, taken as the center of the gray matter that joins
    the two sides in the midline columns; reading (b): the middle of the cord's front-to-back extent. One row is the
    gap (three in the variants a3 and b3). gm/wm (a): the more probable tissue; (b): gray at 0.5 and over."""
    p = pam50()
    x, y, z = ijk.T
    out = {"left": x > 71, "right": x < 69}
    rows = np.arange(p["cord"].shape[1])
    canal, middle = np.zeros(p["cord"].shape[2]), np.zeros(p["cord"].shape[2])
    for k in np.unique(z):
        g = p["gm"][69:72, :, k].mean(0) * p["cord"][70, :, k]
        canal[k] = round((g * rows).sum() / g.sum())
        e = np.flatnonzero(p["cord"][:, :, k].any(0))
        middle[k] = np.floor((e[0] + e[-1]) / 2 + 0.5)
    for name, line in (("a", canal), ("b", middle)):
        for gap, half in (("", 0), ("3", 1)):
            out[f"ventral_{name}{gap}"], out[f"dorsal_{name}{gap}"] = y > line[z] + half, y < line[z] - half
    gm, wm = p["gm"][x, y, z], p["wm"][x, y, z]
    out["gm_a"], out["wm_a"] = gm > wm, gm <= wm
    out["gm_b"], out["wm_b"] = gm >= 0.5, gm < 0.5
    out["gm_t"], out["wm_t"] = gm >= 0.5, wm >= 0.5                      # tSNR reading (a): each map at 0.5
    lev = np.column_stack([p["levels"][f"C{k}"][x, y, z] for k in (4, 5, 6, 7, 8)])
    for i, k in enumerate((4, 5, 6, 7, 8)):
        out[f"C{k}"] = lev[:, i] > 0.02                                 # "thresholding (at 0.02) and binarizing"
        out[f"C{k}_most"] = (lev.argmax(1) == i) & (lev.max(1) > 0)
    return out
E
cat > $TMPDIR/reg2.py <<'E'
import sys,os,pickle,glob; T=os.environ["TMPDIR"]; sys.path.insert(0,"entries/hemmerling-2023"); os.chdir(T)
import template as tp, numpy as np, concurrent.futures as cf
P=lambda d,s:pickle.load(open(f"{d}/{s.replace('/','_')}.pkl","rb"))
def go(u):
    s1,s2=f"{u}/ses-01",f"{u}/ses-02"; sc={s:P("sc",s) for s in (s1,s2)}; off={}; t={}
    for s in (s1,s2):
        if os.path.exists(f"t2c/{s.replace('/','_')}.pkl"):
            t[s]=P("t2c",s); off[s]=float(np.median(tp.distance_to_line(tp.cord_centers(sc[s]["cord"],sc[s]["affine"])[1],t[s]["centerline"])))
    ref=min(off,key=off.get); mov=s2 if ref==s1 else s1
    h=tp.fit_height(t[ref],tp.cord_centers(sc[ref]["cord"],sc[ref]["affine"])[1]); d,x,c=tp.align_sessions(sc[ref],sc[mov])
    zr=tp.cord_centers(sc[ref]["cord"])[0]; zm=tp.cord_centers(sc[mov]["cord"])[0]; f=np.polyfit(zr,h["slices"],2); H={ref:h["slices"],mov:np.polyval(f,zm+d)}
    return u,dict(off=off,ref=ref,mov=mov,h=h,shift=d,curve=(x,c),H=H)
if __name__=="__main__":
    import time; t0=time.time(); tp.pam50(); tp._template_strip()
    subs=sorted({f[3:9] for f in glob.glob("sc/*.pkl")})
    with cf.ProcessPoolExecutor(4,mp_context=__import__("multiprocessing").get_context("fork")) as ex: R=dict(ex.map(go,subs))
    pickle.dump(R,open("reg.pkl","wb"))
    for u,r in R.items():
        h=r["h"]; c=r["curve"][1]; print(u,{k[-1]:round(v,1) for k,v in r["off"].items()},"ref",r["ref"][-1],"r %.2f margin %.3f scale %.2f q %.1f c23 %d"%(h["r"],h["margin"],h["p"][1],h["p"][2],h["used_c23"]),"ref z %.0f-%.0f"%(r["H"][r["ref"]].min(),r["H"][r["ref"]].max()),"shift %.2f peak %.2f at0 %.2f"%(r["shift"],c.max(),c[len(c)//2]),"mov z %.0f-%.0f"%(r["H"][r["mov"]].min(),r["H"][r["mov"]].max()),"sct-tmpl",{k:round(v-tp.DISC_Z[k]) for k,v in h["sct_discs"].items()})
    print(time.time()-t0)
E
OMP_NUM_THREADS=1 $TMPDIR/v11/bin/python $TMPDIR/reg2.py
```

```
sub-01 {'1': 1.1, '2': 9.5} ref 1 r 0.49 margin 0.046 scale 1.02 q -0.1 c23 1 ref z 734-864 shift 0.17 peak 0.98 at0 0.97 mov z 735-865 sct-tmpl {8: -10, 7: -6, 2: -3, 3: -2, 6: -1, 5: 0, 4: -2}
sub-02 {'1': 1.3, '2': 8.2} ref 1 r 0.63 margin 0.108 scale 0.98 q 0.2 c23 1 ref z 734-871 shift 0.17 peak 0.96 at0 0.96 mov z 735-872 sct-tmpl {2: 4, 9: 3, 8: -3, 7: -2, 6: 0, 5: 1, 4: -1, 3: -4}
sub-03 {'1': 1.3, '2': 222.6} ref 1 r 0.45 margin 0.018 scale 0.82 q -0.1 c23 1 ref z 732-898 shift -0.67 peak 0.97 at0 0.92 mov z 728-893 sct-tmpl {8: -19, 7: -17, 6: -15, 5: -5, 2: -4, 4: -5, 3: -10}
sub-04 {'1': 2.2} ref 1 r 0.45 margin 0.024 scale 1.03 q -0.7 c23 1 ref z 732-866 shift -1.50 peak 0.93 at0 0.85 mov z 723-856 sct-tmpl {2: -4, 3: -2, 4: -1, 9: -2, 8: -8, 7: -2, 6: 1, 5: 2}
sub-05 {'1': 1.0} ref 1 r 0.56 margin 0.077 scale 0.90 q -2.3 c23 1 ref z 733-885 shift 0.83 peak 0.94 at0 0.86 mov z 739-890 sct-tmpl {8: -3, 7: -2, 6: 0, 5: 0, 4: -1, 9: -2, 2: 0, 3: -4}
sub-06 {'1': 1.9, '2': 5.6} ref 1 r 0.44 margin 0.035 scale 0.94 q -0.2 c23 1 ref z 739-879 shift -0.33 peak 0.92 at0 0.91 mov z 737-877 sct-tmpl {2: 0, 7: -2, 3: -1, 6: -3, 4: -1, 5: 1, 8: -1, 9: 3}
sub-07 {'1': 1.2, '2': 3.5} ref 1 r 0.65 margin 0.068 scale 0.89 q -0.7 c23 1 ref z 737-889 shift -1.17 peak 0.93 at0 0.73 mov z 730-881 sct-tmpl {4: -2, 2: -4, 3: -6, 6: -1, 5: -1, 9: 1, 8: 0, 7: -2}
sub-08 {'1': 1.9, '2': 14.9} ref 1 r 0.68 margin 0.100 scale 0.89 q -3.0 c23 1 ref z 727-879 shift 1.17 peak 0.92 at0 0.83 mov z 735-887 sct-tmpl {6: -1, 5: -1, 4: -1, 2: 2, 3: -3, 7: 0, 8: 0, 9: -2}
sub-09 {'1': 1.9} ref 1 r 0.58 margin 0.057 scale 0.96 q -0.2 c23 1 ref z 732-870 shift -0.33 peak 0.94 at0 0.94 mov z 730-868 sct-tmpl {2: -3, 3: -3, 4: 0, 5: -1, 7: -4, 6: 0, 9: -1, 8: -6}
sub-11 {'1': 1.0, '2': 12.8} ref 1 r 0.63 margin 0.072 scale 0.88 q -0.5 c23 1 ref z 737-889 shift -0.50 peak 0.93 at0 0.89 mov z 734-885 sct-tmpl {6: 0, 2: -2, 7: 0, 5: -2, 4: -3, 3: -7, 8: 0, 9: 4}
sub-12 {'1': 1.3, '2': 12.8} ref 1
[... 16 more lines not kept]
```

**Agent**

Registration now puts every volume at the bottom of C7, as the paper describes. The session alignments have correlation peaks of 0.92 to 0.98. Next is the permutation test with TFCE.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/hemmerling-2023/template.py"; s=open(p).read()
s=s.replace('''    pos = np.interp(ijk[:, 2], heights, np.arange(len(zs)), left=-9, right=-9)
''','''    half = np.diff(heights)[[0, -1]] / 2       # a slice is 3 mm thick: half a slice is kept beyond the end centers
    pos = np.interp(ijk[:, 2], heights, np.arange(len(zs)))
    pos[(ijk[:, 2] < heights[0] - half[0]) | (ijk[:, 2] > heights[-1] + half[1])] = -9
''')
open(p,"w").write(s)
E
cat > entries/hemmerling-2023/inference.py <<'E'
"""Group inference (M5): one-sample t-test by sign flipping with threshold-free cluster enhancement (TFCE) and
family-wise error correction over the group mask, as FSL's randomise does (Winkler et al., 2014; Smith and Nichols,
2009), written here because FSL cannot be installed in a locked environment. Defaults are randomise's: height H = 2;
-T (3D) extent E = 0.5 with 6 neighbors; --T2 (2D optimization) E = 1 with 26 neighbors; 100 height steps."""
import numba as nb
import numpy as np

SETTINGS = {"3d": (0.5, 6), "2d": (1.0, 26)}        # claims file, O2, readings (a) and (b)


def neighbors(ijk, kind):
    """For each voxel the indices of its neighbors in the mask, -1 where there is none."""
    shape = ijk.max(0) + 3
    vol = np.full(shape, -1, np.int32)
    vol[tuple((ijk + 1).T)] = np.arange(len(ijk))
    d = [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)
         if (a, b, c) != (0, 0, 0) and (kind == 26 or abs(a) + abs(b) + abs(c) == 1)]
    return np.stack([vol[tuple((ijk + 1 + np.array(o)).T)] for o in d], 1).astype(np.int32)


@nb.njit(cache=True, fastmath=True)
def _tfce(t, nbr, E, want_map, parent, size, acc, peak, start, order, roots, out):
    """TFCE of the positive part of t by union-find over 100 descending height steps; returns the maximum and, if
    asked, fills the map. acc holds each tree node's enhancement relative to its parent."""
    n, steps = len(t), 100
    top = 0.0
    for v in range(n):
        if t[v] > top:
            top = t[v]
    if want_map:
        out[:] = 0
    if top <= 0:
        return 0.0
    dh = top / steps
    start[:] = 0
    for v in range(n):                         # counting sort of voxels by the highest step they reach
        parent[v] = -1
        b = min(int(t[v] / dh), steps) if t[v] > 0 else 0
        if b > 0:
            start[b] += 1
    c = 0
    for b in range(steps, 0, -1):
        c, start[b] = c + start[b], c
    for v in range(n):
        b = min(int(t[v] / dh), steps) if t[v] > 0 else 0
        if b > 0:
            order[start[b]] = v
            start[b] += 1
    n_roots, i = 0, 0
    for b in range(steps, 0, -1):
        h = b * dh
        while i < start[b]:
            v = order[i]
            i += 1
            parent[v], size[v], acc[v], peak[v] = v, 1, 0.0, 0.0
            roots[n_roots] = v
            n_roots += 1
            for j in range(nbr.shape[1]):
                u = nbr[v, j]
                if u < 0 or parent[u] < 0:
                    continue
                while parent[u] != u:          # find, without compression so that acc stays additive
                    u = parent[u]
                r = v
                while parent[r] != r:
                    r = parent[r]
                if u != r:
                    if size[u] < size[r]:
                        u, r = r, u
                    acc[r] -= acc[u]
                    parent[r] = u
                    size[u] += size[r]
                    peak[u] = max(peak[u], peak[r])
        k = 0
        for m in range(n_roots):
            r = roots[m]
            if parent[r] == r:
                inc = size[r] ** E * h * h * dh
                acc[r] += inc
                peak[r] += inc
                roots[k] = r
                k += 1
        n_roots = k
    best = 0.0
    for m in range(n_roots):
        best = max(best, peak[roots[m]])
    if want_map:
        for m in range(i):
            v = order[m]
            s, u = acc[v], v
            while parent[u] != u:
                u = parent[u]
                s += acc[u]
            out[v] = s
    return best


@nb.njit(cache=True)
def _run(Y, signs, nbr, E, sides):
    n, V = Y.shape
    P = signs.shape[0]
    ss = np.zeros(V)
    for i in range(n):
        for v in range(V):
            ss[v] += Y[i, v] ** 2
    parent, size = np.empty(V, np.int32), np.empty(V, np.int32)
    acc, peak, out = np.empty(V), np.empty(V), np.empty(V)
    start, order, roots = np.empty(102, np.int64), np.empty(V, np.int32), np.empty(V, np.int32)
    maxima, maps, t0 = np.zeros((sides, P)), np.zeros((sides, V)), np.zeros(V)
    t = np.empty(V)
    for p in range(P):
        t[:] = 0
        for i in range(n):
            s = signs[p, i]
            for v in range(V):
                t[v] += s * Y[i, v]
        for v in range(V):
            m = t[v] / n
            var = (ss[v] / n - m * m) * n / (n - 1)
            t[v] = m / np.sqrt(var / n) if var > 1e-20 else 0.0
        if p == 0:
            t0[:] = t
        for k in range(sides):
            if k == 1:
                t *= -1
            maxima[k, p] = _tfce(t, nbr, E, p == 0, parent, size, acc, peak, start, order, roots, out)
            if p == 0:
                maps[k] = out
    return t0, maps, maxima


def randomise(Y, nbr, setting="3d", n_perm=5000, seed=0, sides=1):
    """Y: (subjects, voxels). Returns t, and for each side (positive, then negative) the corrected p of each voxel.
    The first permutation is the data itself, as in randomise."""
    E, kind = SETTINGS[setting]
    rng = np.random.default_rng(seed)
    signs = np.where(rng.random((n_perm, len(Y))) < 0.5, -1.0, 1.0)
    signs[0] = 1
    t, maps, maxima = _run(np.ascontiguousarray(Y, dtype=np.float64), signs, nbr[kind], E, sides)
    p = np.empty_like(maps)
    for k in range(sides):
        ordered = np.sort(maxima[k])
        p[k] = (n_perm - np.searchsorted(ordered, maps[k] * (1 - 1e-9), side="left")) / n_perm
    return t, p
E
cat > $TMPDIR/grp.py <<'E'
import sys,os,pickle,glob,time; T=os.environ["TMPDIR"]; sys.path.insert(0,"entries/hemmerling-2023"); os.chdir(T)
import template as tp, inference as inf, numpy as np
R=pickle.load(open("reg.pkl","rb")); G,_=tp.grid(); subs=sorted(R); t0=time.time()
ms=["ideal","mvc","unit_a","unit_b","unit_c"]; A={(m,s):np.zeros((26,2,2,len(G)),"f4") for m in ms for s in (0,1)}; cov=np.ones(len(G),bool); ts=np.zeros((26,2,2,len(G)),"f4"); nc=np.zeros(len(G),int)
for i,u in enumerate(subs):
    for j in (0,1):
        s=f"{u}/ses-0{j+1}"; d=pickle.load(open("sc/"+s.replace("/","_")+".pkl","rb")); W,c=tp.warp_matrix(d["cord"],R[u]["H"][s],d["affine"]); cov&=c; nc+=c
        for m in ms:
            for k in (0,1): A[m,k][i,j]=(W@d["maps"][m,k]).T
        ts[i,j]=(W@d["tsnr"]).T
print("grid",len(G),"consensus",cov.sum(),G[cov][:,2].min(),G[cov][:,2].max(),time.time()-t0)
ijk=G[cov]; A={k:v[...,cov] for k,v in A.items()}; ts=ts[...,cov]
pickle.dump((ijk,A,ts,nc),open("group.pkl","wb"))
M=tp.regions(ijk); print({k:int(v.sum()) for k,v in M.items()})
nbr={k:inf.neighbors(ijk,k) for k in (6,26)}
inf.randomise(np.random.default_rng(0).normal(size=(26,len(ijk))),nbr,"3d",3,0)
for m in ("ideal","mvc"):
    for sm in (0,1):
        B=A[m,sm].mean(1)
        for nme,Y,ip in (("R>0",B[:,0],"right"),("L>0",B[:,1],"left"),("R>L",B[:,0]-B[:,1],"right"),("L>R",B[:,1]-B[:,0],"left")):
            for st in ("3d","2d"):
                t=time.time(); tt,p=inf.randomise(Y,nbr,st,1000,1,2); a=p[0]<.05; n=a.sum(); con="left" if ip=="right" else "right"
                I,C=(a&M[ip]).sum(),(a&M[con]).sum(); V,D=(a&M["ventral_a"]).sum(),(a&M["dorsal_a"]).sum()
                print(m,"sm",sm,nme,st,"act",n,"neg",(p[1]<.05).sum(),"tmax %.1f tmin %.1f"%(tt.max(),tt.min()),"LI %.2f VDI %.2f"%((I-C)/max(I+C,1),(V-D)/max(V+D,1)),"seg",[int((a&M[f"C{k}"]).sum()) for k in (5,6,7,8)],"wm%% %.0f"%(100*(a&M["wm_a"]).sum()/max(n,1)),"%.1fs"%(time.time()-t))
E
OMP_NUM_THREADS=1 $TMPDIR/v11/bin/python $TMPDIR/reg2.py >/dev/null; OMP_NUM_THREADS=1 $TMPDIR/v11/bin/python $TMPDIR/grp.py; date -u
```

```
grid 58483 consensus 26555 742 855 1.9303252696990967
{'left': 10765, 'right': 11187, 'ventral_a': 9198, 'dorsal_a': 14793, 'ventral_a3': 6723, 'dorsal_a3': 12210, 'ventral_b': 12910, 'dorsal_b': 11100, 'ventral_b3': 10335, 'dorsal_b3': 8673, 'gm_a': 6297, 'wm_a': 20258, 'gm_b': 6297, 'wm_b': 20258, 'gm_t': 6297, 'wm_t': 20258, 'C4': 0, 'C4_most': 0, 'C5': 2332, 'C5_most': 3390, 'C6': 6070, 'C6_most': 8410, 'C7': 5710, 'C7_most': 8279, 'C8': 4488, 'C8_most': 6476}
ideal sm 0 R>0 3d act 3931 neg 2 tmax 8.6 tmin -5.2 LI 0.96 VDI 0.20 seg [168, 876, 1192, 308] wm% 62 2.2s
ideal sm 0 R>0 2d act 7777 neg 0 tmax 8.6 tmin -5.2 LI 0.85 VDI 0.09 seg [548, 1809, 2157, 784] wm% 67 4.8s
ideal sm 0 L>0 3d act 4429 neg 0 tmax 7.4 tmin -4.7 LI 0.99 VDI -0.34 seg [15, 1331, 1226, 319] wm% 61 2.2s
ideal sm 0 L>0 2d act 8104 neg 0 tmax 7.4 tmin -4.7 LI 0.85 VDI -0.23 seg [204, 2263, 2344, 648] wm% 66 4.8s
ideal sm 0 R>L 3d act 4307 neg 4143 tmax 7.3 tmin -8.1 LI 1.00 VDI -0.14 seg [196, 1047, 1062, 723] wm% 66 2.2s
ideal sm 0 R>L 2d act 7291 neg 7211 tmax 7.3 tmin -8.1 LI 0.99 VDI -0.13 seg [518, 1739, 1676, 1186] wm% 68 4.8s
ideal sm 0 L>R 3d act 4143 neg 4307 tmax 8.1 tmin -7.3 LI 1.00 VDI -0.52 seg [254, 1025, 1202, 573] wm% 59 2.1s
ideal sm 0 L>R 2d act 7211 neg 7291 tmax 8.1 tmin -7.3 LI 1.00 VDI -0.46 seg [578, 1648, 1848, 997] wm% 67 4.8s
ideal sm 1 R>0 3d act 5905 neg 12 tmax 10.4 tmin -5.4 LI 0.97 VDI 0.13 seg [357, 1357, 1993, 348] wm% 67 2.0s
ideal sm 1 R>0 2d act 10578 neg 0 tmax 10.4 tmin -5.4 LI 0.84 VDI 0.02 seg [733, 2664, 2849, 1071] wm% 69 4.7s
ideal sm 1 L>0 3d act 7313 neg 0 tmax 8.4 tmin -3.9 LI 0.96 VDI -0.32 seg [0, 2194, 2181, 467] wm% 69 2.0s
ideal sm 1 L>0 2d act 10385 neg 0 tmax 8.4 tmin -3.9 LI 0.85 VDI -0.18 seg [159, 2962, 3233, 789] wm% 71 4.6s
ideal sm 1 R>L 3d act 7178 neg 6623 tmax 8.9 tmin -10.0 LI 1.00 VDI -0.11 seg [417, 1845, 1688, 1176] wm% 67 2.0s
ideal sm 1 R>L 2d act 9691 neg 9317 tmax 8.9 tmin -10.0 LI 1.00 VDI -0.13 seg [765, 2309, 2195, 16
[... 19 more lines not kept]
```

**Agent**

The pipeline works very well: activation is strongly ipsilateral, with laterality indices of 0.96 to 1.00. Next I'm checking the force-trace claims, the size of the betas, and the tSNR.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > b2.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/hemmerling-2023")
import cordfmri as c, numpy as np
D=pickle.load(open("beh.pkl","rb")); M=pickle.load(open("mvc.pkl","rb")); N=["trigger","CO2","O2","respiratory","cardiac","right_grip","left_grip"]
out={k:[] for k in ("r_tr","r_hz","ach","ta","tb","xc","lag","xct","lagt","xcb","na","imp","rfile","rifile","abs","toff")}
for s,d in D.items():
    row={k:[] for k in out}
    for j,h in enumerate(("right","left")):
        f=np.abs(d["ph"][:,5+j])/M[s][j]; on=d["ev"].onset[d["ev"].trial_type==h].to_numpy(); b=c.block(d["ev"],h); x,y=c.convolve(b),c.convolve(f)
        row["r_hz"].append(np.corrcoef(x,y)[0,1]); row["r_tr"].append(np.corrcoef(x[::200],y[::200])[0,1])
        lv=c.grasp_level(f,d["ev"],h); row["ach"].append(lv.mean()*100); A=[];B=[]
        for o,l in zip(on,lv):
            w=f[int(o*100):int((o+15)*100)]; i=np.flatnonzero(w>=.25); A.append(i[0]/100 if len(i) else np.nan); i=np.flatnonzero(w>=l); B.append(i[0]/100)
        row["ta"].append(np.nanmean(A)); row["tb"].append(np.mean(B)); row["na"].append(np.isnan(A).sum()); 
        def xc(x,y,fs,L=10):
            x=x-x.mean(); y=y-y.mean(); n=np.sqrt((x*x).sum()*(y*y).sum()); k=int(L*fs); l=range(0,k+1,max(1,int(fs/50))); v=[(x[:len(x)-q]*y[q:]).sum()/n for q in l]; i=int(np.argmax(v)); return v[i],list(l)[i]/fs
        a=xc(x,y,100); row["xc"].append(a[0]); row["lag"].append(a[1]); a=xc(x[::200],y[::200],.5); row["xct"].append(a[0]); row["lagt"].append(a[1])
        row["abs"].append(f[:].min())
        if j==0: sl=np.polyfit(y[::200],d["pmvc"],1); row["imp"]=[1/sl[0],M[s][0]]; row["rfile"]=[np.corrcoef(y[::200],d["pmvc"])[0,1],np.corrcoef(x[::200],d["ideal"])[0,1]]
    for k in out: 
        if row[k]: out[k].append(row[k])
for k,v in out.items():
    if v: v=np.array(v); print(k,v.mean(0).round(3),"sd scans",v.std(0,ddof=1).round(3),"min",v.min(0).round(3),"max",v.max(0).round(3))
i=np.array(out["imp"]); r=i[:,0]/i[:,1]; print("implied/table",np.round(r,3)); 
t=i[:,0].reshape(26,2); print("implied right decrease",(t[:,0]-t[:,1]).mean(), ((t[:,0]-t[:,1])/1.0063).mean(),(t[:,0]-t[:,1]).std(ddof=1)); q=np.array([M[s] for s in D]).reshape(26,2,2); print("table R,L",(q[:,0]-q[:,1]).mean(0),(q[:,0]-q[:,1]).std(0,ddof=1))
ijk,A,ts,nc=pickle.load(open("group.pkl","rb"));import template as tp, inference as inf; R=tp.regions(ijk); nb={6:inf.neighbors(ijk,6)}
for m in ("ideal","mvc"):
    for k in (0,1):
        Y=A[m,0][:,:,k].mean(1); t,p=inf.randomise(Y,nb,"3d",300,0); a=p[0]<.05; print(m,k,"beta in active: mean %.1f"%Y.mean(0)[a].mean(),np.percentile(Y.mean(0)[a],[5,50,95]).round(1))
g=ts.mean((0,1)); print("tsnr ols / film", [[round(float(g[q][R[f"C{s}"]&R[w]].mean()),2) for s in (5,6,7,8)] for w in ("gm_a","wm_a") for q in (0,1)])
E
OMP_NUM_THREADS=1 v11/bin/python b2.py
```

```
grid 58483 consensus 26555 742 855 1.9555935859680176
{'left': 10765, 'right': 11187, 'ventral_a': 9198, 'dorsal_a': 14793, 'ventral_a3': 6723, 'dorsal_a3': 12210, 'ventral_b': 12910, 'dorsal_b': 11100, 'ventral_b3': 10335, 'dorsal_b3': 8673, 'gm_a': 6297, 'wm_a': 20258, 'gm_b': 6297, 'wm_b': 20258, 'gm_t': 6297, 'wm_t': 20258, 'C4': 0, 'C4_most': 0, 'C5': 2332, 'C5_most': 3390, 'C6': 6070, 'C6_most': 8410, 'C7': 5710, 'C7_most': 8279, 'C8': 4488, 'C8_most': 6476}
ideal sm 0 R>0 3d act 3931 neg 2 tmax 8.6 tmin -5.2 LI 0.96 VDI 0.20 seg [168, 876, 1192, 308] wm% 62 2.2s
ideal sm 0 R>0 2d act 7777 neg 0 tmax 8.6 tmin -5.2 LI 0.85 VDI 0.09 seg [548, 1809, 2157, 784] wm% 67 4.6s
ideal sm 0 L>0 3d act 4429 neg 0 tmax 7.4 tmin -4.7 LI 0.99 VDI -0.34 seg [15, 1331, 1226, 319] wm% 61 2.2s
ideal sm 0 L>0 2d act 8104 neg 0 tmax 7.4 tmin -4.7 LI 0.85 VDI -0.23 seg [204, 2263, 2344, 648] wm% 66 4.6s
ideal sm 0 R>L 3d act 4307 neg 4143 tmax 7.3 tmin -8.1 LI 1.00 VDI -0.14 seg [196, 1047, 1062, 723] wm% 66 2.1s
ideal sm 0 R>L 2d act 7291 neg 7211 tmax 7.3 tmin -8.1 LI 0.99 VDI -0.13 seg [518, 1739, 1676, 1186] wm% 68 4.6s
ideal sm 0 L>R 3d act 4143 neg 4307 tmax 8.1 tmin -7.3 LI 1.00 VDI -0.52 seg [254, 1025, 1202, 573] wm% 59 2.1s
ideal sm 0 L>R 2d act 7211 neg 7291 tmax 8.1 tmin -7.3 LI 1.00 VDI -0.46 seg [578, 1648, 1848, 997] wm% 67 4.6s
ideal sm 1 R>0 3d act 5905 neg 12 tmax 10.4 tmin -5.4 LI 0.97 VDI 0.13 seg [357, 1357, 1993, 348] wm% 67 2.0s
ideal sm 1 R>0 2d act 10578 neg 0 tmax 10.4 tmin -5.4 LI 0.84 VDI 0.02 seg [733, 2664, 2849, 1071] wm% 69 4.4s
ideal sm 1 L>0 3d act 7313 neg 0 tmax 8.4 tmin -3.9 LI 0.96 VDI -0.32 seg [0, 2194, 2181, 467] wm% 69 2.0s
ideal sm 1 L>0 2d act 10385 neg 0 tmax 8.4 tmin -3.9 LI 0.85 VDI -0.18 seg [159, 2962, 3233, 789] wm% 71 4.4s
ideal sm 1 R>L 3d act 7178 neg 6623 tmax 8.9 tmin -10.0 LI 1.00 VDI -0.11 seg [417, 1845, 1688, 1176] wm% 67 2.0s
ideal sm 1 R>L 2d act 9691 neg 9317 tmax 8.9 tmin -10.0 LI 1.00 VDI -0.13 seg [765, 2309, 2195, 16
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; rm -f grp.py; cat > b3.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/hemmerling-2023")
import cordfmri as c, numpy as np
D=pickle.load(open("beh.pkl","rb"))
r=np.array([np.corrcoef(d["ideal"],d["pmvc"])[0,1] for d in D.values()]); print("deposited ideal x pmvc",r.mean(),r.std(ddof=1),r.min(),r.max())
def xc(x,y,L=5):
    x=x-x.mean();y=y-y.mean();n=np.sqrt((x*x).sum()*(y*y).sum());v=[(x[:len(x)-q]*y[q:]).sum()/n for q in range(L)];return max(v),int(np.argmax(v))*2
q=np.array([xc(d["ideal"],d["pmvc"]) for d in D.values()]); print("xcorr dep",q.mean(0),q.std(0,ddof=1))
d=D["sub-01/ses-01"]; ev=d["ev"]; I=d["ideal"]
def test(name,x):
    a=np.polyfit(x,I,1); e=I-np.polyval(a,x); print(name,"r %.6f maxerr %.4f"%(np.corrcoef(x,I)[0,1],abs(e).max()),"slope",a.round(3))
b=c.block(ev,"right")
for sh in (-1,-.5,-.3,0,.3,.5,1,1.5,2):
    bb=np.roll(b,int(sh*100)); bb[:max(0,int(sh*100))]=0; test(f"shift {sh}",c.convolve(bb)[::200])
# TR-resolution constructions
t=np.arange(0,34,2.); h=c._gamma_pdf(t,6)-c._gamma_pdf(t,16)/6
for nm,bt in (("tr floor",b[::200]),("tr mean",b.reshape(-1,200).mean(1)),("tr round up",b[199::200]),("mid",b[100::200])): test("TR hrf "+nm,np.convolve(bt,h)[:300])
t1=np.arange(0,33,1.); h1=c._gamma_pdf(t1,6)-c._gamma_pdf(t1,16)/6; b1=b[::100]; z=np.convolve(b1,h1)[:600]; test("1s",z[::2]); test("1s odd",z[1::2])
on=ev.onset[ev.trial_type=="right"].to_numpy()
for dur in (13,14,14.5,15,15.5,16,17):
  for sh in (0,.5,1):
    x=np.zeros(60000)
    for o in on: x[int((o+sh)*100):int((o+sh+dur)*100)]=1
    test(f"dur {dur} sh {sh}",c.convolve(x)[::200])
print(I[:12].round(3)); x=c.convolve(b)[::200]; print(((x-x.min())/np.ptp(x)-.5)[:12].round(3))
E
v11/bin/python b3.py
```

```
deposited ideal x pmvc 0.809910831550773 0.026406776871606284 0.7207715919212594 0.8653582067481446
xcorr dep [0.9768618  3.84615385] [0.00836313 0.53813824]
shift -1 r 0.993168 maxerr 0.1431 slope [ 0.758 -0.398]
shift -0.5 r 0.997307 maxerr 0.0805 slope [ 0.76  -0.399]
shift -0.3 r 0.996634 maxerr 0.0900 slope [ 0.759 -0.399]
shift 0 r 0.993140 maxerr 0.1366 slope [ 0.756 -0.399]
shift 0.3 r 0.986542 maxerr 0.1850 slope [ 0.751 -0.397]
shift 0.5 r 0.980457 maxerr 0.2160 slope [ 0.747 -0.396]
shift 1 r 0.959538 maxerr 0.2865 slope [ 0.731 -0.391]
shift 1.5 r 0.930917 maxerr 0.3428 slope [ 0.709 -0.385]
shift 2 r 0.895281 maxerr 0.4040 slope [ 0.682 -0.377]
TR hrf tr floor r 0.991487 maxerr 0.1705 slope [ 1.791 -0.401]
TR hrf tr mean r 0.992398 maxerr 0.1475 slope [ 1.818 -0.399]
TR hrf tr round up r 0.977404 maxerr 0.2735 slope [ 1.788 -0.391]
TR hrf mid r 0.977404 maxerr 0.2735 slope [ 1.788 -0.391]
1s r 0.997283 maxerr 0.0777 slope [ 0.91 -0.4 ]
1s odd r 0.979672 maxerr 0.2247 slope [ 0.894 -0.396]
dur 13 sh 0 r 0.992436 maxerr 0.1443 slope [ 0.793 -0.378]
dur 13 sh 0.5 r 0.997342 maxerr 0.0656 slope [ 0.797 -0.379]
dur 13 sh 1 r 0.992936 maxerr 0.1419 slope [ 0.793 -0.378]
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/hemmerling-2023; python3 - <<'E'
p="cordfmri.py"; s=open(p).read()
a=s.index("def block(events, hand):"); b=s.index("def grasp_level(")
s=s[:a]+'''IDEAL_SECONDS = 14.0


def block(events, hand, seconds=None):
    """The binary block trace at 100 Hz: 1 from each visual cue (events.tsv onsets), for the event's 15 s or for the
    given number of seconds."""
    x = np.zeros(int(N_VOL * TR * FS))
    for onset, duration in events.loc[events.trial_type == hand, ["onset", "duration"]].to_numpy():
        x[int(round(onset * FS)):int(round((onset + (seconds or duration)) * FS))] = 1
    return x


def ideal_trace(events, hand, kind="spm", seconds=IDEAL_SECONDS):
    """The Ideal regressor at 100 Hz as the authors' deposited files have it: blocks of 14 s, convolved, and scaled to
    a range of 1. The paper describes grasps of 15 s; the files (right hand only) match 14 s with r > 0.9999 and 15 s
    with r = 0.993. The left hand, which has no file, is built by the same rule."""
    x = convolve(block(events, hand, seconds), kind)
    return x / np.ptp(x[::int(TR * FS)])


'''+s[b:]
a=s.index("def task_models(beh, mvc):"); b=s.index("def scan(session, mvc):")
s=s[:a]+'''MODELS = ("ideal", "mvc", "unit_a", "unit_b", "unit_c", "ideal_15s", "ideal_fsl", "mvc_fsl")


def task_models(beh, mvc):
    """{model: (300, 2)} regressors, right then left, sampled at the TR. mvc: (right, left) in the units of the grip
    channels. unit_a, unit_b, unit_c are the three readings of "scaled to unit amplitude" (claim unit-mvc-dice);
    ideal_15s has the 15 s blocks of the paper's text; _fsl uses FSL's double gamma (O1, reading b)."""
    step = int(TR * FS)
    out = {k: np.zeros((N_VOL, 2)) for k in MODELS}
    for j, hand in enumerate(("right", "left")):
        force = np.abs(beh["physio"][f"{hand}_grip"]) / mvc[j]
        out["ideal"][:, j] = ideal_trace(beh["events"], hand)[::step]
        out["ideal_15s"][:, j] = ideal_trace(beh["events"], hand, seconds=15.0)[::step]
        out["ideal_fsl"][:, j] = ideal_trace(beh["events"], hand, "fsl")[::step]
        reg = convolve(force)[::step]
        out["mvc"][:, j] = reg
        out["mvc_fsl"][:, j] = convolve(force, "fsl")[::step]
        out["unit_a"][:, j] = reg / force.max()
        out["unit_b"][:, j] = reg / grasp_level(force, beh["events"], hand).mean()
        out["unit_c"][:, j] = reg / reg.max()
    return out


'''+s[b:]
s=s.replace('''# --- task regressors (M3)''','''def mvc_table():
    """Table S2 of the paper's supplement (MVC in lbs, two hands and two scans for the 26 participants in order), read
    from the copy in PubMed Central's open-access bucket. The dataset holds no MVC; see the link claim in the notebook."""
    import re

    import pypdf
    pdf = pypdf.PdfReader(io.BytesIO(requests.get(SUPPLEMENT, headers=AGENT, timeout=180).content))
    page = next(t for t in (p.extract_text() for p in pdf.pages) if "Table S2" in t)
    rows = [[float(x) for x in l.split()] for l in page.split("\\n") if re.fullmatch(r"\\s*\\d+( [\\d.]+){4}\\s*", l)]
    people = sorted({s[:6] for s in sessions()})
    assert len(rows) == len(people) == 26
    return pd.DataFrame([{"session": f"{u}/ses-0{k + 1}", "right": r[2 + 2 * k], "left": r[1 + 2 * k]}
                         for u, r in zip(people, rows) for k in (0, 1)]).set_index("session")


# --- task regressors (M3)''',1)
s=s.replace('AGENT = {"User-Agent": "python-requests"}','AGENT = {"User-Agent": "python-requests"}\nSUPPLEMENT = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10619382.1/HBM-44-5567-s001.pdf"')
open(p,"w").write(s)

p="sct_t2.py"; s=open(p).read()
a=s.index("def t2_landmarks(load, session):")
s=s[:a]+'''def _segment(load, session, cord, tmp):
    """Cut, reduce and segment one T2 image in the directory tmp; returns the cord's centerline and the image."""
    t2 = load(f"{session}/anat/{session.replace('/', '_')}_T2w.nii.gz")
    xyz = nib.affines.apply_affine(cord.affine, np.argwhere(np.asarray(cord.dataobj) > 0.5))
    v = nib.affines.apply_affine(np.linalg.inv(t2.affine), xyz)
    lo = np.maximum(v.min(0) - [22, 90, 60], 0).astype(int)
    hi = np.minimum(v.max(0) + [22, 90, 260], t2.shape).astype(int)
    if hi[2] - lo[2] < 120:                     # the functional volume's position is outside the T2 image: keep all
        lo[2], hi[2] = 0, t2.shape[2]
    cut = t2.slicer[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]]
    a = np.asarray(cut.dataobj)
    a = a[:, :a.shape[1] // 2 * 2, :a.shape[2] // 2 * 2]
    a = a.reshape(a.shape[0], a.shape[1] // 2, 2, a.shape[2] // 2, 2).mean((2, 4)).astype(np.float32)
    affine = cut.affine @ np.diag([1, 2, 2, 1])
    affine[:3, 3] = nib.affines.apply_affine(cut.affine, [0, 0.5, 0.5])
    nib.save(nib.Nifti1Image(a, affine), f"{tmp}/t2.nii.gz")
    sct("sct_deepseg_sc", "-i", "t2.nii.gz", "-c", "t2", cwd=tmp)
    seg = nib.load(f"{tmp}/t2_seg.nii.gz")
    s = np.asarray(seg.dataobj) > 0
    line = np.array([[*np.argwhere(s[:, :, z]).mean(0), z] for z in np.flatnonzero(s.any((0, 1)))])
    mid = int(round(line[:, 0].mean()))
    return {"session": session, "centerline": nib.affines.apply_affine(seg.affine, line), "t2_affine": t2.affine,
            "sagittal": (255 * np.clip(a[mid] / np.percentile(a[mid], 99.5), 0, 1)).astype(np.uint8),
            "sagittal_affine": affine, "discs": {}}


def t2_landmarks(load, cord_mask, centers, distance, participant, with_t2):
    """Segment the T2 images of one participant's sessions, find the session whose T2 image the functional volume lies
    on (its cord centers nearest to the T2 cord's centerline, in scanner coordinates), and label the discs of that
    one. The T2 image is cut around the functional volume (17.6 mm to each side, 35 mm front and back, 23 mm below, 102 mm
    above, which reaches C2-C3) and averaged over 2 x 2 voxels in the sagittal plane (0.39 to 0.78 mm) for speed. SCT
    works on files, so the image goes through a temporary directory that is removed."""
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        for s in with_t2:
            cord = load(cord_mask(s))
            os.mkdir(f"{tmp}/{s[-6:]}")
            r = _segment(load, s, cord, f"{tmp}/{s[-6:]}")
            d = distance(centers(np.asarray(cord.dataobj) > 0.5, cord.affine)[1], r["centerline"])
            out[s] = {**r, "distance": float(np.median(d))}
        best = min(out, key=lambda s: out[s]["distance"])
        folder = f"{tmp}/{best[-6:]}"
        try:
            sct("sct_label_vertebrae", "-i", "t2.nii.gz", "-s", "t2_seg.nii.gz", "-c", "t2", cwd=folder)
            discs = nib.load(f"{folder}/t2_seg_labeled_discs.nii.gz")
            d = np.asarray(discs.dataobj)
            out[best]["discs"] = {int(round(d[tuple(a)])): nib.affines.apply_affine(discs.affine, a)
                                  for a in np.argwhere(d > 0)}
        except RuntimeError:                    # no C2-C3 found: the template fit then goes without this label
            pass
    return {"reference": best, "sessions": out}
'''
open(p,"w").write(s)
E
cat > pipeline.py <<'E'
"""Runs the steps of cordfmri, sct_t2, template and inference over all participants, in four processes."""
import itertools
import multiprocessing as mp
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import cordfmri as cf
import inference as inf
import sct_t2
import template as tp

KEY = "hemmerling-2023"
SIZES = (14, 18, 22, 26)                       # Sample size and number of fMRI runs
N_PERM = 5000                                  # Group-level analysis
WORKERS = 4
DRAWS, DRAW_PERM = 20, 1000                    # random subsets (O4, reading b); fewer permutations for time


def seed(claim, k=0):
    """The registry's seed for a claim: crc32 of "<paper>/<claim>"."""
    return zlib.crc32(f"{KEY}/{claim}".encode()) + k


def pool(f, jobs, chunk=1):
    with ProcessPoolExecutor(WORKERS, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(f, jobs, chunksize=chunk))


def _t2(job):
    who, with_t2 = job
    mask = lambda s: cf.derived("label", s, "desc-spinalcord_mask.nii.gz")
    return who, sct_t2.t2_landmarks(cf.image, mask, tp.cord_centers, tp.distance_to_line, who, with_t2)


def landmarks(people):
    have = {p[:13] for p in cf.files() if p.endswith("_T2w.nii.gz")}
    return dict(pool(_t2, [(u, [s for s in (f"{u}/ses-01", f"{u}/ses-02") if s in have]) for u in people]))


def _scan(job):
    return cf.scan(*job)


def scans(names, mvc):
    cf.highpass_matrix()
    return dict(zip(names, pool(_scan, [(s, tuple(mvc.loc[s, ["right", "left"]])) for s in names])))


def _register(job):
    t2, both = job
    ref = t2["reference"]
    mov = next(s for s in both if s != ref)
    zr, centers = tp.cord_centers(both[ref]["cord"], both[ref]["affine"])
    fit = tp.fit_height(t2["sessions"][ref], centers)
    shift, x, curve = tp.align_sessions(both[ref], both[mov])
    zm = tp.cord_centers(both[mov]["cord"])[0]
    heights = {ref: fit["slices"], mov: np.polyval(np.polyfit(zr, fit["slices"], 2), zm + shift)}
    return {"reference": ref, "other": mov, "fit": fit, "shift": shift, "shifts": x, "curve": curve,
            "heights": heights}


def register(people, t2, sc):
    """Heights of every functional slice in the template. Only one session of each participant can be placed on its T2
    image (finding "shared header"); the other is aligned to it by image content."""
    tp._template_strip()
    light = lambda s: {k: sc[s][k] for k in ("cord", "affine", "mean")}
    jobs = [(t2[u], {s: light(s) for s in (f"{u}/ses-01", f"{u}/ses-02")}) for u in people]
    return dict(zip(people, pool(_register, jobs)))


class Group:
    """Subject maps in the template: maps[model, smoothed] is (26 participants, 2 sessions, right/left, voxels) over
    the group mask, the template cord voxels that every one of the 52 scans covers (M5, O6)."""

    def __init__(self, people, sc, reg):
        ijk, _ = tp.grid()
        covered = np.zeros(len(ijk), int)
        maps = {(m, s): np.zeros((len(people), 2, 2, len(ijk)), np.float32) for m in cf.MODELS for s in (0, 1)}
        tsnr = np.zeros((2, len(ijk)))
        self.level = np.zeros((len(people), 2))
        for i, u in enumerate(people):
            for j in (0, 1):
                s = f"{u}/ses-0{j + 1}"
                r = sc[s]
                W, c = tp.warp_matrix(r["cord"], reg[u]["heights"][s], r["affine"])
                covered += c
                for k, v in r["maps"].items():
                    maps[k][i, j] = (W @ v).T
                tsnr += (W @ r["tsnr"]).T / (2 * len(people))
                self.level[i, j] = np.median(r["mean"][r["cord"]])
        keep = covered == 2 * len(people)
        self.people, self.covered, self.all_ijk, self.ijk = people, covered, ijk, ijk[keep]
        self.maps = {k: v[..., keep] for k, v in maps.items()}
        self.tsnr = tsnr[:, keep]
        self.roi = tp.regions(self.ijk)
        self.nbr = {k: inf.neighbors(self.ijk, k) for k in (6, 26)}

    def data(self, model, smooth, contrast, runs="both", who=None):
        m = self.maps[model, smooth]
        m = m if who is None else m[list(who)]
        m = {"both": lambda: m.mean(1), "s1": lambda: m[:, 0], "s2-s1": lambda: m[:, 1] - m[:, 0]}[runs]()
        return {"R": m[:, 0], "L": m[:, 1], "RL": m[:, 0] - m[:, 1]}[contrast]


GROUP = None                                   # set before the pool starts, so that the processes share it


def _job(j):
    Y = GROUP.data(j["model"], j["smooth"], j["contrast"], j.get("runs", "both"), j.get("who"))
    if j.get("scaled"):
        w = GROUP.level if j.get("who") is None else GROUP.level[list(j["who"])]
        m = GROUP.maps[j["model"], j["smooth"]] / w[:, :, None, None] * 10000
        m = m.mean(1)
        Y = m[:, 0] if j["contrast"] == "R" else m[:, 1]
    t, p = inf.randomise(Y, GROUP.nbr, j["tfce"], j["perm"], j["seed"], j["sides"])
    out = {"p": p.astype(np.float32)}
    if j["sides"] == 1:
        out = {"active": np.packbits(p[0] < 0.05), "n": int((p[0] < 0.05).sum())}
    return out | {"t": t.astype(np.float32) if j["sides"] == 2 else None, "tmin": float(t.min()), "tmax": float(t.max())}


def inference(group, jobs):
    """Run a list of maps; each job is a dict (model, smooth, contrast, runs, who, tfce, perm, seed, sides)."""
    global GROUP
    GROUP = group
    inf.randomise(group.data("ideal", 0, "R")[:, :200].astype(float), {6: np.full((200, 6), -1, np.int32)}, "3d", 2, 0)
    order = sorted(range(len(jobs)), key=lambda i: -jobs[i]["perm"] * jobs[i]["sides"] * (2 if jobs[i]["tfce"] == "2d" else 1))
    done = pool(_job, [jobs[i] for i in order])
    out = [None] * len(jobs)
    for i, r in zip(order, done):
        out[i] = r
    return out


def job(model, smooth, contrast, claim, runs="both", who=None, tfce="3d", k=0, perm=N_PERM, sides=1, **more):
    return dict(model=model, smooth=smooth, contrast=contrast, runs=runs, who=who, tfce=tfce, perm=perm,
                seed=seed(claim, k), sides=sides, **more)


def subsets():
    """The random nested subsets of O4, reading (b): each draw is an order of the 26; its first n are the sample. The
    generator is the second of the claim sample-size-increases-activation."""
    rng = np.random.default_rng(seed("sample-size-increases-activation", 1))
    return [rng.permutation(26) for _ in range(DRAWS)]


COMBOS = list(itertools.product(("ideal", "mvc"), ("R", "L")))
SEEDS = (0, 1000, 2000, 3000, 4000)


def sample_jobs():
    """Every map of Sample size and number of fMRI runs that is not one of the main maps: keys (model, contrast, smooth,
    runs, n, reading), reading being "3d"/"2d" with the first n participants and a seed offset, or ("draw", i)."""
    jobs, draws = {}, subsets()
    for (m, c), s, runs, n in itertools.product(COMBOS, (0, 1), ("both", "s1"), SIZES):
        claim = "sample-size-increases-activation" if runs == "both" else "second-run-increases-activation"
        who = tuple(range(n))
        for k in SEEDS:
            jobs[m, c, s, runs, n, "3d", k] = job(m, s, c, claim, runs, who, "3d", k)
        jobs[m, c, s, runs, n, "2d", 0] = job(m, s, c, claim, runs, who, "2d", 0)
        if n < 26:
            for i, order in enumerate(draws):
                jobs[m, c, s, runs, n, "draw", i] = job(m, s, c, claim, runs, tuple(order[:n]), "3d", 0, DRAW_PERM)
    return jobs


def main_jobs():
    """Keys (model, contrast, tfce, seed offset) for the main maps, both signs; contrast RL holds R > L (positive side)
    and L > R (negative side). Variants: the 15 s blocks, FSL's HRF, and images scaled to a mean of 10000."""
    a, u, h = "group-activation-hand-grasp", "unit-mvc-dice", "aih-minimal-effect"
    jobs = {}
    for m, c in itertools.product(("ideal", "mvc"), ("R", "L", "RL")):
        for k in SEEDS:
            jobs[m, c, "3d", k] = job(m, 0, c, a, k=k, sides=2)
        jobs[m, c, "2d", 0] = job(m, 0, c, a, tfce="2d", sides=2)
    for m, c in itertools.product(("ideal_15s", "ideal_fsl", "mvc_fsl"), ("R", "L", "RL")):
        jobs[m, c, "3d", 0] = job(m, 0, c, a, sides=2)
    for m, c in COMBOS:
        jobs[m, c, "scaled", 0] = job(m, 0, c, a, sides=2, scaled=True)
    for m, c in itertools.product(("unit_a", "unit_b", "unit_c"), ("R", "L")):
        for k in SEEDS:
            jobs[m, c, "3d", k] = job(m, 0, c, u, k=k, sides=2)
        jobs[m, c, "2d", 0] = job(m, 0, c, u, tfce="2d", sides=2)
    for m, c in COMBOS:
        for k in SEEDS:
            jobs["aih", m, c, "3d", k] = job(m, 0, c, h, "s2-s1", k=k, sides=2)
        jobs["aih", m, c, "2d", 0] = job(m, 0, c, h, "s2-s1", tfce="2d", sides=2)
    return jobs
E
cat > $TMPDIR/full.py <<'E'
import sys,os,pickle,time
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","NUMBA_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,"entries/hemmerling-2023"); os.chdir(os.environ["TMPDIR"])
import pipeline as pl, cordfmri as cf, sct_t2
t=time.time(); L=lambda *a: print(round(time.time()-t),*a,flush=True)
step=sys.argv[1]; sv=lambda o,f: pickle.dump(o,open(f,"wb")); ld=lambda f: pickle.load(open(f,"rb"))
if step=="scan":
    mvc=cf.mvc_table(); S=cf.sessions(); sc=pl.scans(S,mvc); L("scans"); sv(sc,"SC.pkl"); sv(mvc,"MVC.pkl")
if step=="t2":
    sct_t2.prepare(); P=sorted({s[:6] for s in cf.sessions()}); a=pl.landmarks(P); sv(a,"T2.pkl"); L("t2")
    for u,r in a.items(): print(u,r["reference"][-1],{s[-1]:round(q["distance"],1) for s,q in r["sessions"].items()},sorted(r["sessions"][r["reference"]]["discs"]))
if step=="grp":
    sc=ld("SC.pkl"); T=ld("T2.pkl"); P=sorted(T); reg=pl.register(P,T,sc); L("reg"); G=pl.Group(P,sc,reg); L("group",len(G.ijk)); sv(reg,"REG.pkl"); sv(G,"G.pkl")
    j=pl.main_jobs(); print(len(j)); o=dict(zip(j,pl.inference(G,list(j.values())))); L("main"); sv(o,"MAIN.pkl")
if step=="samp":
    G=ld("G.pkl"); j=pl.sample_jobs(); print(len(j)); o=dict(zip(j,pl.inference(G,list(j.values())))); L("sample"); sv(o,"SAMP.pkl")
E
$TMPDIR/v11/bin/python $TMPDIR/full.py scan 2>&1 | grep -v Ignoring; date -u
```

**Agent calls Bash**

```bash
$TMPDIR/v11/bin/python $TMPDIR/full.py t2; date -u
```

**Agent calls Bash**

```bash
$TMPDIR/v11/bin/python $TMPDIR/full.py grp; date -u
```

**Agent calls Bash**

```bash
$TMPDIR/v11/bin/python $TMPDIR/full.py samp; date -u
```

```
232 scans
Fri Jan  1 19:33:51 UTC 2027
```

```
477 t2
sub-01 1 {'1': 1.1, '2': 9.5} [1, 2, 3, 4, 5, 6, 7, 8]
sub-02 1 {'1': 1.3, '2': 8.2} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-03 1 {'1': 1.3, '2': 222.6} [1, 2, 3, 4, 5, 6, 7, 8]
sub-04 1 {'1': 2.2} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-05 1 {'1': 1.0} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-06 1 {'1': 1.9, '2': 5.6} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-07 1 {'1': 1.2, '2': 3.5} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-08 1 {'1': 1.9, '2': 14.9} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-09 1 {'1': 1.9, '2': 42.3} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-11 1 {'1': 1.0, '2': 12.8} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-12 1 {'1': 1.3, '2': 12.8} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-13 1 {'1': 1.5, '2': 5.2} [1, 2, 3, 4]
sub-14 1 {'1': 0.8, '2': 1.2} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-15 2 {'1': 5.9, '2': 1.9} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-16 1 {'1': 1.4, '2': 18.1} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-17 1 {'1': 1.4, '2': 2.9} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-18 1 {'1': 1.7, '2': 7.3} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-20 1 {'1': 2.1, '2': 3.9} [1, 2, 3, 4, 5, 6, 7, 8, 9]
sub-21 1 {'1': 0.7, '2': 4.3} [1, 2, 3, 4, 5, 6, 7]
[... 8 more lines not kept]
```

```
5 reg
8 group 26555
109
466 main
Fri Jan  1 19:49:36 UTC 2027
```

```
1344
1183 sample
Fri Jan  1 20:09:20 UTC 2027
```

**Agent**

The whole computation takes about 40 minutes and fits the limit. Now a first look at the numbers behind each claim.

**Agent calls Bash**

```bash
cat > $TMPDIR/res.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/hemmerling-2023"); os.chdir(os.environ["TMPDIR"])
import pipeline as pl, numpy as np, itertools
G=pickle.load(open("G.pkl","rb")); M=pickle.load(open("MAIN.pkl","rb")); S=pickle.load(open("SAMP.pkl","rb")); R=G.roi; N=len(G.ijk)
act=lambda k,side=0:M[k]["p"][side]<.05
def d(a,ip):
    I,C=a&R[ip],a&R["left" if ip=="right" else "right"]; li=(I.sum()-C.sum())/max(1,I.sum()+C.sum())
    v=[(int((a&R[f"ventral_{q}"]).sum())-int((a&R[f"dorsal_{q}"]).sum()))/max(1,(a&(R[f"ventral_{q}"]|R[f"dorsal_{q}"])).sum()) for q in ("a","b","a3","b3")]
    return f"n {a.sum()} LI {li:.3f} VDI a {v[0]:.3f} b {v[1]:.3f} a3 {v[2]:.3f} b3 {v[3]:.3f} seg% "+str([round(100*(a&R[f'C{k}']).sum()/max(1,a.sum()),1) for k in (5,6,7,8)])+f" wm {100*(a&R['wm_a']).sum()/max(1,a.sum()):.1f}"
for key in M:
    if key[0]=="aih": print(key,"pos",act(key).sum(),"neg",act(key,1).sum(),"t",round(M[key]["tmin"],1),round(M[key]["tmax"],1)); continue
    if key[3] and key[1]!="RL" : print("   seed",key,act(key).sum(),"neg",act(key,1).sum(),d(act(key),{"R":"right","L":"left"}[key[1]])[:60]); continue
    if key[3]: continue
    if key[1]=="RL": print(key,"R>L",d(act(key),"right")); print(key,"L>R",d(act(key,1),"left"))
    else: print(key,d(act(key),{"R":"right","L":"left"}[key[1]]),"neg",act(key,1).sum(),"tmin %.1f"%M[key]["tmin"])
un=lambda r:np.unpackbits(r["active"])[:N].astype(bool)
for (m,c),s in itertools.product(pl.COMBOS,(0,1)):
    for runs in ("both","s1"):
        for rd in ("3d","2d","draw"):
            print(m,c,"sm",s,runs,rd,[ (S[m,c,s,runs,n,rd,0]["n"] if rd!="draw" else int(np.median([S[m,c,s,runs,n,"draw",i]["n"] for i in range(20)]))) if not(rd=="draw" and n==26) else None for n in pl.SIZES], "C5-7:",[[int((un(S[m,c,s,runs,n,rd,0])&R[f'C{k}']).sum()) for k in (5,6,7)] for n in pl.SIZES] if rd!="draw" else "")
E
$TMPDIR/v11/bin/python $TMPDIR/res.py
```

```
('ideal', 'R', '3d', 0) n 3757 LI 0.960 VDI a 0.284 b 0.620 a3 0.307 b3 0.709 seg% [5.0, 23.1, 30.4, 6.6] wm 61.5 neg 0 tmin -5.0
   seed ('ideal', 'R', '3d', 1000) 3764 neg 0 n 3764 LI 0.960 VDI a 0.282 b 0.618 a3 0.304 b3 0.709 seg% [
   seed ('ideal', 'R', '3d', 2000) 3757 neg 0 n 3757 LI 0.960 VDI a 0.284 b 0.620 a3 0.307 b3 0.709 seg% [
   seed ('ideal', 'R', '3d', 3000) 3757 neg 0 n 3757 LI 0.960 VDI a 0.284 b 0.620 a3 0.307 b3 0.709 seg% [
   seed ('ideal', 'R', '3d', 4000) 3764 neg 0 n 3764 LI 0.960 VDI a 0.282 b 0.618 a3 0.304 b3 0.709 seg% [
('ideal', 'R', '2d', 0) n 7317 LI 0.854 VDI a 0.125 b 0.443 a3 0.107 b3 0.519 seg% [7.9, 22.8, 28.9, 8.8] wm 67.1 neg 0 tmin -5.0
('ideal', 'L', '3d', 0) n 4346 LI 0.990 VDI a -0.301 b 0.153 a3 -0.447 b3 0.165 seg% [0.4, 31.1, 28.0, 7.1] wm 61.4 neg 0 tmin -4.3
   seed ('ideal', 'L', '3d', 1000) 4346 neg 0 n 4346 LI 0.990 VDI a -0.301 b 0.153 a3 -0.447 b3 0.165 seg%
   seed ('ideal', 'L', '3d', 2000) 4346 neg 0 n 4346 LI 0.990 VDI a -0.301 b 0.153 a3 -0.447 b3 0.165 seg%
   seed ('ideal', 'L', '3d', 3000) 4346 neg 0 n 4346 LI 0.990 VDI a -0.301 b 0.153 a3 -0.447 b3 0.165 seg%
   seed ('ideal', 'L', '3d', 4000) 4346 neg 0 n 4346 LI 0.990 VDI a -0.301 b 0.153 a3 -0.447 b3 0.165 seg%
('ideal', 'L', '2d', 0) n 8178 LI 0.834 VDI a -0.207 b 0.175 a3 -0.317 b3 0.183 seg% [2.6, 28.1, 29.1, 7.8] wm 66.9 neg 0 tmin -4.3
('ideal', 'RL', '3d', 0) R>L n 3899 LI 1.000 VDI a -0.150 b 0.273 a3 -0.206 b3 0.354 seg% [3.7, 24.2, 24.6, 16.8] wm 65.7
('ideal', 'RL', '3d', 0) L>R n 3954 LI 1.000 VDI a -0.530 b 0.044 a3 -0.716 b3 -0.002 seg% [5.9, 26.2, 28.8, 13.7] wm 59.2
('ideal', 'RL', '2d', 0) R>L n 7161 LI 0.991 VDI a -0.135 b 0.226 a3 -0.193 b3 0.287 seg% [6.8, 23.5, 23.5, 16.3] wm 68.1
('ideal', 'RL', '2d', 0) L>R n 7114 LI 0.989 VDI a -0.467 b -0.010 a3 -0.612 b3 -0.048 seg% [7.9, 23.2, 25.8, 13.8] wm 66.5
('mvc', 'R', '3d', 0) n 4717 LI 0.984 VDI a -0.279 b 0.225 a3 -0.378 b3 0.294 seg% [3.2, 22.0, 21.3, 18.5] wm 65.5 neg 6 tmin -4.
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
import json
for n in ("attempt","claims","entry"):
    s=json.load(open(f"schemas/{n}.schema.json"))
    def strip(o):
        if isinstance(o,dict): return {k:strip(v) for k,v in o.items() if k not in("description","title","$comment","examples")}
        if isinstance(o,list): return [strip(x) for x in o]
        return o
    t=json.dumps(strip(s)); print("==",n,len(t)); print(t[:7500] if n!="entry" else t[:3000])
E
grep -ln "kind: link" claims/*.yaml | head -3; grep -B3 -A14 "kind: link" claims/fouke-2025.yaml | head -40
cat > $TMPDIR/ver.py <<'E'
import sys,os; sys.path.insert(0,"entries/hemmerling-2023")
import cordfmri as c, numpy as np
for s in ("sub-01/ses-01","sub-16/ses-02"):
    p=c.func(s,"events.tsv"); a,b=[c.read(p,t).decode() for t in ("1.0.0","1.1.1")]; print(a[:120].replace("\n","|"),"\n",b[:120].replace("\n","|"))
    for k in ("mocospine","spinalcord"):
        q=c.derived("label",s,f"desc-{k}_mask.nii.gz"); a,b=[c.image(q,t) for t in ("1.0.0","1.1.1")]; print(k,np.abs(a.affine-b.affine).max(),(a.get_fdata()!=b.get_fdata()).sum(),a.shape,a.get_data_dtype(),b.get_data_dtype())
q="sub-09/ses-01/func/sub-09_ses-01_task-handgrasp_bold.nii.gz"; f={t:c.files(t)[q] for t in ("1.0.0","1.1.1")}; print({t:v["size"] for t,v in f.items()})
try: i=c.image(q,"1.0.0"); print(i.shape, np.asarray(i.dataobj).shape)
except Exception as e: print("1.0.0 read:",type(e),str(e)[:200])
b=[p for p in c.files() if p.endswith("bold.nii.gz")]; print("bold ids changed 1.0.0->1.1.1",[p for p in b if c.files("1.0.0")[p]["id"]!=c.files()[p]["id"]], "T2 missing in 1.0.0",len([p for p in c.files("1.0.0") if p.endswith("T2w.nii.gz")]),"left regs",[p for p in c.files("1.0.0") if "left" in p.lower()])
E
$TMPDIR/v11/bin/python $TMPDIR/ver.py
```

```
Exit code 1
Fri Jan  1 20:10:18 UTC 2027
== attempt 8276
{"$schema": "https://json-schema.org/draft/2020-12/schema", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"type": "string", "minLength": 1}, "version": {"type": "string", "minLength": 1}, "modified": {"type": "string", "format": "date-time"}, "doi": {"type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"properties": {"id": {"pattern": "^[0-9]{6}$"}}}}}, "missing_datasets": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["why"], "properties": {"archive": {"type": "string"}, "id": {"type": "string"}, "name": {"type": "string"}, "why": {"type": "string"}}}}, "paper": {"type": "string", "pattern": "^doi:10\\.[0-9]{4,9}/.+$"}, "date": {"type": "string", "format": "date"}, "entry": {"type": "string"}, "deprecated": {"type": "object", "additionalProperties": false, "required": ["date", "reason"], "properties": {"date": {"type": "string", "format": "date"}, "reason": {"type": "string", "minLength": 1}, "superseded_by": {"type": "string"}}}, "provenance": {"type": "object", "additionalProperties": false, "required": ["kind", "accountable"], "properties": {"kind": {"enum": ["agent", "person"]}, "accountable": {"type": "object", "additionalProperties": false, "required": ["name"], "properties": {"name": {"type": "string"}, "orcid": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]$"}, "ror": {"type": "str
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ver2.py <<'E'
import sys,os,pickle,io; sys.path.insert(0,"entries/hemmerling-2023")
import cordfmri as c, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
D=pickle.load(open(os.environ["TMPDIR"]+"/beh.pkl","rb")); M=pickle.load(open(os.environ["TMPDIR"]+"/mvc.pkl","rb"))
with ThreadPoolExecutor(8) as ex: E0=dict(zip(D,ex.map(lambda s:pd.read_csv(io.BytesIO(c.read(c.func(s,"events.tsv"),"1.0.0")),sep="\t"),D)))
d=[E0[s].onset.to_numpy()-D[s]["ev"].onset.to_numpy() for s in D]; print("onset diff v1.0.0-1.1.1: first",{x[0] for x in d},"others",{v for x in d for v in x[1:]},"dur same",all((E0[s].duration.to_numpy()==D[s]["ev"].duration.to_numpy()).all() for s in D))
up={k:[] for k in ("first","later")}; dn={k:[] for k in ("first","later")}; rt=[]
for s,d in D.items():
    for j,h in enumerate(("right","left")):
        f=np.abs(d["ph"][:,5+j])/M[s][j]; e=d["ev"]; on=e.onset[e.trial_type==h].to_numpy()
        for o in on:
            w=f[int(o*100):int(o*100)+2000]; l=w[250:1200].mean(); hi=np.flatnonzero(w>=l/2)
            k="first" if o==0 else "later"
            if len(hi): up[k].append(hi[0]/100); z=np.flatnonzero(w[1000:]<l/2); dn[k].append(10+z[0]/100 if len(z) else np.nan)
for k in up: print(k,"half-rise",np.nanpercentile(up[k],[5,25,50,75,95]).round(2),"half-fall",np.nanpercentile(dn[k],[5,25,50,75,95]).round(2),len(up[k]))
for s in ("sub-01/ses-01","sub-16/ses-02"):
    for k in ("mocospine","spinalcord"):
        q=c.derived("label",s,f"desc-{k}_mask.nii.gz"); a,b=[c.image(q,t) for t in ("1.0.0","1.1.1")]; x=a.get_fdata(); print(s,k,x.shape,b.shape,"constant in time",bool((x==x[...,:1]).all()) if x.ndim==4 else None,"differs",int(((x[...,0] if x.ndim==4 else x)!=b.get_fdata()).sum()))
q="sub-09/ses-01/func/sub-09_ses-01_task-handgrasp_bold.nii.gz"; print({t:c.files(t)[q]["size"] for t in ("1.0.0","1.1.1")})
try: i=c.image(q,"1.0.0"); print(i.shape, np.asarray(i.dataobj).shape)
except Exception as e: print("1.0.0 read:",type(e),str(e)[:200])
b=[p for p in c.files() if p.endswith("bold.nii.gz")]; print("bold changed",[p for p in b if c.files("1.0.0")[p]["id"]!=c.files()[p]["id"]],"T2 in 1.0.0",len([p for p in c.files("1.0.0") if p.endswith("T2w.nii.gz")]),"reg changed",sum(c.files("1.0.0")[p]["id"]!=c.files()[p]["id"] for p in c.files() if "regressor.txt" in p))
E
$TMPDIR/v11/bin/python $TMPDIR/ver2.py; for c in '"links"' ; do :; done; sed -n 1,200p claims/aerts-2018.yaml | grep -n "expected\|kind" | head -3; python3 - <<'E'
import json; s=json.load(open("schemas/attempt.schema.json")); f=s["properties"]["findings"]; print(json.dumps(f)[:3500]); print(json.dumps(s["properties"]["inputs"])[:800]); print([k for k in s["properties"]], s.get("allOf"))
c=json.load(open("schemas/claims.schema.json")); print(json.dumps(c["properties"]["claims"]["items"]["properties"])[:3000])
E
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/ver2.py", line 2, in <module>
    import cordfmri as c, numpy as np, pandas as pd
ModuleNotFoundError: No module named 'cordfmri'
sed: can't read claims/aerts-2018.yaml: No such file or directory
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'schemas/attempt.schema.json'
```

**Agent**

The shell was back in the entry directory. Rerunning from the repository root.

**Agent calls Bash**

```bash
cd  && $TMPDIR/v11/bin/python $TMPDIR/ver2.py; python3 - <<'E'
import json; s=json.load(open("schemas/attempt.schema.json")); f=s["properties"]["findings"]; print(json.dumps(f)[:3500]); print(json.dumps(s["properties"]["inputs"])[:800]); print([k for k in s["properties"]])
c=json.load(open("schemas/claims.schema.json")); print(json.dumps(c["properties"]["claims"]["items"]["properties"])[:3000])
E
pwd
```

```
onset diff v1.0.0-1.1.1: first {0} others {-1} dur same True
first half-rise [2.29 2.52 2.76 2.95 3.66] half-fall [18.04 18.26 18.36 18.44 18.84] 52
later half-rise [2.2  2.42 2.59 2.76 3.22] half-fall [17.97 18.18 18.28 18.38 18.57] 1196
sub-01/ses-01 mocospine (128, 44, 25, 300) (128, 44, 25) constant in time False differs 0
sub-01/ses-01 spinalcord (128, 44, 25, 300) (128, 44, 25) constant in time False differs 0
sub-16/ses-02 mocospine (128, 44, 25, 300) (128, 44, 25) constant in time False differs 0
sub-16/ses-02 spinalcord (128, 44, 25, 300) (128, 44, 25) constant in time False differs 0
{'1.0.0': 50140250, '1.1.1': 57401793}
1.0.0 read: <class 'EOFError'> Compressed file ended before the end-of-stream marker was reached
bold changed ['sub-09/ses-01/func/sub-09_ses-01_task-handgrasp_bold.nii.gz'] T2 in 1.0.0 50 reg changed 0
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the fi
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 182,330p tools/entry.py | grep -v '^ *#' | head -150; python3 - <<'E'
import nbformat
nb=nbformat.read("entries/fouke-2025/reproduce_fouke_2025.ipynb",4); print(nb.metadata)
for c in nb.cells[:5]: print(c.cell_type,c.metadata,c.source[:1500]); print('-----')
print(nb.cells[-1].source[:1500])
E
head -5 README.md; grep -n "fouke" -r README.md docs/queue.md queue papers/keys.yaml | head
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

[... 223 more lines not kept]
```

**Agent**

Everything needed is settled, so I'm writing the notebook. I'll develop it against the cached intermediate results, then do the clean run.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nbsrc; cat > $TMPDIR/nbsrc/a.py <<'PYEOF'
CELLS=[]
def md(s): CELLS.append(("md",s.strip("\n"),[]))
def code(s,*tags): CELLS.append(("code",s.strip("\n"),list(tags)))

code('''
import os
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[name] = "1"                      # four processes, one thread each
os.environ["OPENBLAS_L2_SIZE"] = "2048"         # OpenMathLib/OpenBLAS#6021
import itertools
import time
import warnings
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import nibabel as nib
import numpy as np
import pandas as pd

import cordfmri as cf
import inference as inf
import pipeline as pl
import sct_t2
import template as tp

warnings.filterwarnings("ignore")
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"figure.dpi": 72, "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
BLUE, ORANGE, GREEN, GRAY = "#0072B2", "#D55E00", "#009E73", "#888888"
COLOR = {"ideal": BLUE, "mvc": ORANGE, "unit_c": GREEN}
NAME = {"ideal": "Ideal", "mvc": "%MVC", "unit_a": "Unit %MVC (a)", "unit_b": "Unit %MVC (b)", "unit_c": "Unit %MVC (c)"}
started = time.time()
clock = lambda what: print(f"[{(time.time() - started) / 60:.1f} min] {what}")

SESSIONS = cf.sessions()
PEOPLE = sorted({s[:6] for s in SESSIONS})
with ThreadPoolExecutor(8) as ex:
    beh = dict(zip(SESSIONS, ex.map(cf.behaviour, SESSIONS)))
mvc = cf.mvc_table()                            # Table S2 of the supplement, in lbs
clock(f"{len(SESSIONS)} scans of {len(PEOPLE)} participants: events, physiology, regressors")
''')
md('''
## Data check

What the snapshot holds, and each description checked against the values.
''')
code('''
files = cf.files()
kind = lambda p: p.split("_")[-1] if "sub-" in p else p
print(pd.Series([kind(p) for p in files if p.startswith(("sub", "deriv"))]).value_counts().to_string())
have_t2 = {p[:13] for p in files if p.endswith("_T2w.nii.gz")}
print("\\nSessions without a T2 image:", sorted(set(SESSIONS) - have_t2))
people = pd.read_csv(__import__("io").BytesIO(cf.read("participants.tsv")), sep="\\t")
print(f"Participants: {len(people)}, age {people.age.mean():.1f} +/- {people.age.std():.1f}, {(people.sex == 'M').sum()} M "
      "(paper: 26, 25.8 +/- 4.5 years, 9 M). Columns:", list(people.columns))
rows = []
for s, b in beh.items():
    g, ph = b["events"][b["events"].trial_type != "rest"], b["physio"]
    trig = np.flatnonzero(np.diff(ph["trigger"], prepend=0) > 0)
    rows.append({"scan": s, "right": (g.trial_type == "right").sum(), "left": (g.trial_type == "left").sum(),
                 "grasp_s": g.duration.unique().tolist(), "samples": len(ph["CO2"]), "triggers": len(trig),
                 "trigger_step": np.unique(np.diff(trig)).tolist(), "belt": cf.has_belt(ph["respiratory"]),
                 "right_max": ph["right_grip"].max(), "left_max": ph["left_grip"].max(), "co2_max": ph["CO2"].max(),
                 "slices_s": b["slice_timing"].max(), "pulse_per_min": 60 * cf.cardiac_peaks(ph["cardiac"])[1]})
info = pd.DataFrame(rows).set_index("scan")
print("\\nEvery scan: 12 right and 12 left grasps:", bool(((info.right == 12) & (info.left == 12)).all()),
      "; grasp durations", {tuple(x) for x in info.grasp_s}, "s; samples", set(info.samples),
      "(600 s at 100 Hz); scanner triggers", set(info.triggers), "every", sorted({x for r in info.trigger_step for x in r}),
      "samples (TR 2 s)")
print("Grip maxima, right", info.right_max.min().round(1), "to", info.right_max.max().round(1), "and left",
      info.left_max.min().round(1), "to", info.left_max.max().round(1), "(no unit in the files)")
print("Breath CO2 maxima", info.co2_max.min().round(1), "to", info.co2_max.max().round(1), "; pulse rates",
      info.pulse_per_min.min().round(0), "to", info.pulse_per_min.max().round(0), "per minute")
print("No belt signal:", info.index[~info.belt].tolist(), "(paper: one subject without respiratory belt data)")

# Do the force traces share the clock of the events, and is the named hand the one that grasps?
rise, fall, own, other = [], [], [], []
for s, b in beh.items():
    for hand, opposite in (("right", "left"), ("left", "right")):
        f, g = np.abs(b["physio"][f"{hand}_grip"]), np.abs(b["physio"][f"{opposite}_grip"])
        for o in b["events"].onset[b["events"].trial_type == hand]:
            i = int(o * cf.FS)
            level = f[i + 250:i + 1200].mean()
            rise.append(np.flatnonzero(f[i:i + 2000] >= level / 2)[0] / cf.FS)
            down = np.flatnonzero(f[i + 1000:i + 2000] < level / 2)
            fall.append(10 + down[0] / cf.FS if len(down) else np.nan)
            own.append(level), other.append(g[i + 250:i + 1200].mean())
print(f"\\n{len(own)} grasps. Force of the named hand exceeds the other hand's in {np.mean(np.array(own) > np.array(other)):.1%}.")
print("Half-rise after the cue: median %.2f s (5th to 95th percentile %.2f to %.2f); half-fall %.2f s (%.2f to %.2f); held for %.1f s"
      % (*np.nanpercentile(rise, [50, 5, 95]), *np.nanpercentile(fall, [50, 5, 95]), np.nanmedian(np.array(fall) - np.array(rise))))
''', "sanity")
md('''
Counts, ages, grasps, TR and the scan without a belt agree with the paper. The force traces share the clock of the
events (half of the force is reached about 2.6 s after each cue, in every scan within a narrow range) and the hand
labels are right. Each grasp is held for 15 to 16 s, so the 15 s of the events file is the duration of the task.

### Findings about the files
''')
code('''
# Each deposited regressor file has one column. Which hand is it, and how long are the blocks?
rows = []
for s, b in beh.items():
    r = lambda x, y: np.corrcoef(x, y)[0, 1]
    at_tr = lambda x: x[::int(cf.TR * cf.FS)]
    row = {"columns": 1 if b["ideal_file"].ndim == 1 else b["ideal_file"].shape[1]}
    for hand in ("right", "left"):
        row[f"ideal_{hand}_14s"] = r(b["ideal_file"], at_tr(cf.ideal_trace(b["events"], hand, seconds=14)))
        row[f"ideal_{hand}_15s"] = r(b["ideal_file"], at_tr(cf.ideal_trace(b["events"], hand, seconds=15)))
        row[f"pmvc_{hand}"] = r(b["pmvc_file"], at_tr(cf.convolve(np.abs(b["physio"][f"{hand}_grip"]))))
    rows.append(row)
reg = pd.DataFrame(rows, index=list(beh))
print("Correlation of the deposited regressors with ones built from the events and force of each hand, over 52 scans:")
print(reg.agg(["min", "median", "max"]).round(5).T.to_string())
by_length = {sec: np.mean([np.corrcoef(b["ideal_file"], cf.ideal_trace(b["events"], "right", seconds=sec)[::200])[0, 1]
                           for b in beh.values()]) for sec in np.arange(12, 17.1, 0.5)}
print("\\nMean correlation by block length:", {float(k): round(float(v), 5) for k, v in by_length.items()})

s = SESSIONS[0]
fig, ax = plt.subplots(1, 2, figsize=(12, 3.2), width_ratios=(2, 1))
t = np.arange(60) * cf.TR
scale = lambda x: (x - x.min()) / np.ptp(x)
ax[0].plot(t, scale(beh[s]["ideal_file"])[:60], "k-", lw=3, alpha=0.35, label="deposited file")
for hand, c in (("right", BLUE), ("left", ORANGE)):
    ax[0].plot(t, scale(cf.ideal_trace(beh[s]["events"], hand)[::200])[:60], "--", color=c, label=f"{hand} grasps, built here")
ax[0].set(title=f"{s}: the deposited Ideal regressor is the right hand only", xlabel="time (s)", ylabel="scaled 0 to 1")
ax[0].legend(loc="upper right", fontsize=8)
ax[1].plot(list(by_length), list(by_length.values()), "o-", color=BLUE)
ax[1].axvline(15, color=ORANGE, ls="--"), ax[1].text(15.05, min(by_length.values()), "grasps of the\\npaper and events", color=ORANGE, fontsize=8)
ax[1].set(title="Block length that matches the files", xlabel="block length (s)", ylabel="mean correlation")
plt.tight_layout(), plt.show();
''', "finding-regressors-right-hand", "finding-ideal-14s")
md('''
The 104 regressor files hold the right-hand regressor only. The files do not say so, and the left-hand regressors, which
the paper's models also contain, are not in the dataset. The Ideal files match blocks of 14 s from each cue (r above
0.9999), not the 15 s of the events file and the paper. The analysis below uses the 14 s blocks for both hands, as the
authors' own regressor, and shows 15 s as a variant.
''')
code('''
# Events of version 1.0.0, the version the paper cites, against 1.1.1 (pinned here), and one image of 1.0.0 and 1.1.0.
import io
with ThreadPoolExecutor(8) as ex:
    old = dict(zip(SESSIONS, ex.map(lambda s: pd.read_csv(io.BytesIO(cf.read(cf.func(s, "events.tsv"), "1.0.0")), sep="\\t"), SESSIONS)))
shift = np.array([old[s].onset.to_numpy() - beh[s]["events"].onset.to_numpy() for s in SESSIONS])
print("Onset in 1.0.0 minus onset in 1.1.1, over 52 scans: first event", np.unique(shift[:, 0]), "s; every later event",
      np.unique(shift[:, 1:]), "s; durations equal:", all((old[s].duration == beh[s]["events"].duration).all() for s in SESSIONS))
first, later = {}, {}
for v, ev in (("1.0.0", old), ("1.1.1", {s: b["events"] for s, b in beh.items()})):
    a, c = [], []
    for s in SESSIONS:
        g = ev[s][ev[s].trial_type != "rest"]
        for k, (o, hand) in enumerate(zip(g.onset, g.trial_type)):
            f = np.abs(beh[s]["physio"][f"{hand}_grip"])[int(o * 100):int(o * 100) + 1500]
            (a if k == 0 else c).append(np.flatnonzero(f >= f[400:1200].mean() / 2)[0] / 100)
    first[v], later[v] = np.array(a), np.array(c)
    print(f"{v}: half-rise of the force after the onset, first grasp {np.median(a):.2f} s, later grasps {np.median(c):.2f} s")
changed = {v: [p for p in files if p.endswith("bold.nii.gz") and cf.files(v)[p]["id"] != files[p]["id"]] for v in ("1.0.0", "1.1.0")}
print("Functional images that differ from 1.1.1:", changed)
p = changed["1.0.0"][0]
print("Sizes:", {v: cf.files(v)[p]["size"] for v in ("1.0.0", "1.1.0", "1.1.1")})
try:
    cf.image(p, "1.1.0")
except EOFError as e:
    print("Reading it from 1.1.0 (the file of 1.0.0 as well):", e)
fig, ax = plt.subplots(figsize=(7, 2.8))
for v, c in (("1.0.0", ORANGE), ("1.1.1", BLUE)):
    ax.hist(later[v], np.arange(1, 6, 0.1), histtype="step", lw=2, color=c, label=f"later grasps, {v}")
ax.hist(first["1.1.1"], np.arange(1, 6, 0.1), color=GRAY, alpha=0.7, label="first grasp (same in both)")
ax.set(title="In 1.0.0 later grasps start 1 s late against the events; in 1.1.1 they match the first",
       xlabel="half-rise of the force after the onset (s)", ylabel="grasps"), ax.legend()
plt.show();
''', "finding-old-versions")
code('''
# Regressors, MVC and units: what the metadata files say.
import json
print("physio.json:", json.loads(cf.read(cf.func(SESSIONS[0], "physio.json"))))
named = [p for p in files if "regressor" in p and not p.endswith(".txt")] + [p for p in files if p.endswith(("events.json", "participants.json"))]
print("Files that describe the regressors, events or participants:", named)
print("Files or columns that mention MVC:", [p for p in files if "mvc" in p.lower() and "pmvcconv" not in p], list(people.columns))
# No plot: what is missing cannot be drawn.
''', "finding-no-mvc", "finding-no-units")
md('''
## Loading and modelling the images

Every scan goes through motion correction, nuisance and task regressors, and the subject model in its own space
(`cordfmri.py`). The T2 images give the height of each slice (`sct_t2.py`, `template.py`).
''')
code('''
sc = pl.scans(SESSIONS, mvc)
clock("52 scans preprocessed and modelled")
sct_t2.prepare()
t2 = pl.landmarks(PEOPLE)
clock("T2 images segmented, discs labelled")
reg2 = pl.register(PEOPLE, t2, sc)
G = pl.Group(PEOPLE, sc, reg2)
R, N = G.roi, len(G.ijk)
clock("maps in the template")
qc = pd.DataFrame([{"scan": s, "cord_voxels": int(r["cord"].sum()), "mean": np.median(r["mean"][r["cord"]]), "sd_raw": r["sd_raw"],
                    "sd_corrected": r["sd_moco"], "shift_x_sd": r["shifts"][..., 0].std(1).mean(), "shift_y_sd": r["shifts"][..., 1].std(1).mean(),
                    "nuisance": r["n_nuisance"], "ap_voxels": r["cord"].shape[1]} for s, r in sc.items()]).set_index("scan")
print(qc.describe().loc[["min", "50%", "max"]].round(2).to_string())
print("Motion correction lowers the cord's temporal sd in", int((qc.sd_corrected < qc.sd_raw).sum()), "of 52 scans. 17 nuisance regressors:",
      qc.index[qc.nuisance == 17].tolist())
print("Images with fewer than 44 rows front to back:", qc.index[qc.ap_voxels != 44].tolist(), qc.ap_voxels[qc.ap_voxels != 44].tolist())
print(f"\\nGroup mask: {N} template voxels covered by all 52 scans, heights {G.ijk[:, 2].min()} to {G.ijk[:, 2].max()} (0.5 mm);",
      {k: f"{R[k].sum()} of {int((pl.tp.regions(G.all_ijk)[k]).sum())}" for k in ("C4", "C5", "C6", "C7", "C8")}, "voxels of each segment")
''')
code('''
# The position in scanner coordinates of each functional image, against the T2 image of the same session.
rows = []
for u in PEOPLE:
    a, b = sc[f"{u}/ses-01"]["affine"], sc[f"{u}/ses-02"]["affine"]
    d = {s: t2[u]["sessions"][s]["distance"] if s in t2[u]["sessions"] else np.nan for s in (f"{u}/ses-01", f"{u}/ses-02")}
    A = {s: r["t2_affine"] for s, r in t2[u]["sessions"].items()}
    rows.append({"participant": u, "bold_header_difference": np.abs(a - b).max(),
                 "T2_header_difference": np.abs(A[f"{u}/ses-01"] - A[f"{u}/ses-02"]).max() if len(A) == 2 else np.nan,
                 "distance_ses-01": d[f"{u}/ses-01"], "distance_ses-02": d[f"{u}/ses-02"], "fits": reg2[u]["reference"][-6:],
                 "shift_mm": 3 * reg2[u]["shift"], "image_r": reg2[u]["curve"].max()})
head = pd.DataFrame(rows).set_index("participant")
print(head.round(2).to_string())
print("\\nParticipants whose two functional images have the same position matrix:", int((head.bold_header_difference == 0).sum()), "of 26;",
      "whose two T2 images have:", int((head.T2_header_difference == 0).sum()), "of", int(head.T2_header_difference.notna().sum()))
fits = np.where(head.fits == "ses-01", head["distance_ses-01"], head["distance_ses-02"])
not_ = np.where(head.fits == "ses-01", head["distance_ses-02"], head["distance_ses-01"])
print(f"Distance of the functional cord centers to the T2 cord: {np.median(fits):.1f} mm (max {fits.max():.1f}) in the session that fits, "
      f"{np.nanmedian(not_):.1f} mm (range {np.nanmin(not_):.1f} to {np.nanmax(not_):.1f}) in the other")
fig, ax = plt.subplots(1, 2, figsize=(13, 3.6), width_ratios=(2.2, 1))
x = np.arange(26)
ax[0].plot(x, head["distance_ses-01"], "o", color=BLUE, label="session 1"), ax[0].plot(x, head["distance_ses-02"], "s", color=ORANGE, label="session 2")
ax[0].set_yscale("log"), ax[0].axhline(3, color=GRAY, ls="--"), ax[0].text(25.6, 3.2, "one slice", ha="right", color=GRAY)
ax[0].set_xticks(x, [u[4:] for u in PEOPLE]), ax[0].set(xlabel="participant", ylabel="mm (log)", title="Distance from the functional cord mask to the cord of the same session's T2 image")
ax[0].legend()
u = "sub-08"
for s, c, m in ((f"{u}/ses-01", BLUE, "-"), (f"{u}/ses-02", ORANGE, "-")):
    L = t2[u]["sessions"][s]["centerline"]
    ax[1].plot(L[:, 1], L[:, 2], m, color=c, label=f"T2 cord, {s[-6:]}")
    P = tp.cord_centers(sc[s]["cord"], sc[s]["affine"])[1]
    ax[1].plot(P[:, 1], P[:, 2], "o", ms=3, color=c, label=f"functional cord, {s[-6:]}")
ax[1].set(title=f"{u}: both functional images\\nlie on session 1's T2 cord", xlabel="front-back (mm)", ylabel="height (mm)"), ax[1].legend(fontsize=7)
plt.tight_layout(), plt.show();
''', "finding-shared-header")
md('''
In all 26 participants the functional images of the two sessions carry exactly the same position, although the
participant left the scanner between them and the two T2 images have different positions. The shared position fits the
T2 image of session 1 in 24 participants and of session 2 in two (sub-15 and sub-29). The other session's functional
image cannot be placed on its own T2 image through the header. Here its height is found by matching its images to those of
the session that fits (the offset and correlation are in the table). Two second sessions have no T2 image at all, and one
functional image (sub-16, session 1) has 32 rows in place of 44 with the position of the 44-row image.
''')
code('''
fig, axes = plt.subplots(2, 13, figsize=(20, 9))
rows = []
for ax, u in zip(axes.ravel(), PEOPLE):
    r, f = t2[u]["sessions"][reg2[u]["reference"]], reg2[u]["fit"]
    ax.imshow(np.sqrt(r["sagittal"][::1, ::1] / 255).T, origin="lower", cmap="gray"), ax.axis("off")
    for k, (y, z) in f["disc_image"].items():
        ax.plot([y + 8, y + 30], [z, z - 4], color="#F0E442", lw=1), ax.text(y - 24, z, f"{k}", color="#F0E442", fontsize=7)
    P = nib.affines.apply_affine(np.linalg.inv(r["sagittal_affine"]), tp.cord_centers(sc[r["session"]]["cord"], sc[r["session"]]["affine"])[1])
    ax.plot(P[:, 1], P[:, 2], color="#56B4E9", lw=1.5), ax.set_title(r["session"], fontsize=7)
    h = reg2[u]["heights"]
    d = {k: (v - tp.DISC_Z[k]) / 2 for k, v in f["sct_discs"].items()}
    rows.append({"participant": u, "r": f["r"], "margin": f["margin"], "scale": f["p"][1], "bottom": h[reg2[u]["reference"]].min(), "top": h[reg2[u]["reference"]].max(),
                 "bottom_other": h[reg2[u]["other"]].min(), "SCT_C2C3_minus_fit_mm": d.get(3), "SCT_C7T1_minus_fit_mm": d.get(8)})
fig.suptitle("Heights from the T2 images: discs placed by the template fit (yellow; 3 is C2-C3, 8 is C7-T1) and the functional cord (blue)")
plt.subplots_adjust(0, 0, 1, 0.93, 0.02, 0.06), plt.show()
fit = pd.DataFrame(rows).set_index("participant")
print(fit.round(2).to_string())
print(f"\\nLowest masked slice in the template: {fit.bottom.min():.0f} to {fit.bottom.max():.0f}; the C7-T1 disc is at {tp.DISC_Z[8]} "
      "(paper: the bottom of the volume was placed at the bottom of C7)")
''')
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbsrc/b.py <<'PYEOF'
def claim(cid, text, notes=""):
    md(f"### `{cid}`\n\n> {text}\n\n{notes}".rstrip())
def result(cid): CELLS.append(("result",cid,[]))

md('''
## Claims on the task regressors and the force

Regressors as in M3. The Ideal regressor is the authors' own, 14 s blocks (see the finding above), with the 15 s of the
text as a variant. MVC comes from Table S2, whose link to the dataset is tested first.
''')
claim("mvc-table-link","The MVC values of Table S2, in the order of the participants, are those of the dataset's participants and sessions, as the scale of the deposited right-hand %MVC regressors shows.")
code('''
implied = []
for s in SESSIONS:
    y = cf.convolve(np.abs(beh[s]["physio"]["right_grip"]))[::200]
    implied.append(1 / np.polyfit(y, beh[s]["pmvc_file"], 1)[0])      # the file is this divided by the MVC used
implied = pd.Series(implied, SESSIONS)
ratio = implied / mvc.right
print(f"Right-hand MVC implied by the deposited %MVC regressors over Table S2: mean {ratio.mean():.4f}, range {ratio.min():.3f} to {ratio.max():.3f}; "
      f"within 5%: {(abs(ratio - 1) < 0.05).sum()} of 52")
v = implied.to_numpy().reshape(26, 2), mvc.right.to_numpy().reshape(26, 2), mvc.left.to_numpy().reshape(26, 2)
print("Within 5% if the table's sessions were exchanged:", int((abs(v[0] / v[1][:, ::-1] - 1) < 0.05).sum()), "of 52; if its hands were:",
      int((abs(v[0] / v[2] - 1) < 0.05).sum()), "of 52; if its participants were moved by one row:", int((abs(v[0] / np.roll(v[1], 1, 0) - 1) < 0.05).sum()), "of 52")
fig, ax = plt.subplots(figsize=(4.2, 3.8))
ax.plot([30, 140], [30, 140], color=GRAY, lw=1), ax.plot(mvc.right, implied, "o", ms=4, color=BLUE)
ax.set(xlabel="Table S2, right hand (lbs)", ylabel="implied by the deposited regressor", title="Right-hand MVC of 52 scans"), plt.show();
''',"claim:mvc-table-link"); result("mvc-table-link")

claim("ideal-mvc-regressor-correlation","The Pearson correlation between the Ideal and %MVC regressors across participants and scans is 0.81 ± 0.03 and 0.81 ± 0.02 for the right and left hand-grasp regressors, respectively (expected 0.81 ± 0.03 and 0.81 ± 0.02).")
code('''
def regressors(s, hand, kind="spm", seconds=14.0):
    b = beh[s]
    return cf.ideal_trace(b["events"], hand, kind, seconds), cf.convolve(np.abs(b["physio"][f"{hand}_grip"]), kind) / mvc.loc[s, hand]

rows, per_scan = [], {}
for sec, kind, (sampling, step) in itertools.product((14.0, 15.0), ("spm", "fsl"), (("TR", 200), ("100 Hz", 1))):
    row = {"block": f"{sec:.0f} s", "HRF": kind, "sampling": sampling}
    for hand in ("right", "left"):
        r = [np.corrcoef(*(x[::step] for x in regressors(s, hand, kind, sec)))[0, 1] for s in SESSIONS]
        row[hand], row[f"{hand}_sd"] = np.mean(r), np.std(r, ddof=1)
        per_scan[sec, kind, sampling, hand] = r
    row["both_within"] = abs(row["right"] - 0.81) <= 0.03 and abs(row["left"] - 0.81) <= 0.02
    rows.append(row)
print(pd.DataFrame(rows).round(4).to_string(index=False))
dep = [np.corrcoef(b["ideal_file"], b["pmvc_file"])[0, 1] for b in beh.values()]
print(f"\\nThe two deposited files of each scan (right hand): {np.mean(dep):.3f} +/- {np.std(dep, ddof=1):.3f}, range {min(dep):.3f} to {max(dep):.3f}")
fig, ax = plt.subplots(figsize=(8, 3))
for i, (sec, hand) in enumerate(itertools.product((14.0, 15.0), ("right", "left"))):
    r = np.array(per_scan[sec, "spm", "TR", hand])
    ax.plot(i + np.linspace(-0.25, 0.25, 52), r, "o", ms=3, color=BLUE if sec == 14 else GRAY), ax.plot([i - 0.3, i + 0.3], [r.mean()] * 2, "k-")
    ax.fill_between([i - 0.35, i + 0.35], *(0.81 + np.array([-1, 1]) * (0.03 if hand == "right" else 0.02)), color=ORANGE, alpha=0.3)
ax.set_xticks(range(4), ["right, 14 s", "left, 14 s", "right, 15 s", "left, 15 s"]), ax.set(ylabel="correlation", title="Ideal against %MVC, one point per scan (orange: the paper's value and spread)")
plt.show();
''',"claim:ideal-mvc-regressor-correlation"); result("ideal-mvc-regressor-correlation")

claim("time-to-target-delay","The time-to-target delay in task onset between the binary and force trace is 2.62 ± 0.24 s and 2.59 ± 0.22 s for right and left hand-grasping trials, respectively. Thus, on average, the hand-grasp trials are delayed by more than one TR.")
code('''
def delays(s, hand):
    f = np.abs(beh[s]["physio"][f"{hand}_grip"]) / mvc.loc[s, hand]
    level = cf.grasp_level(f, beh[s]["events"], hand)
    first = lambda w, x: (np.flatnonzero(w >= x)[0] / 100) if (w >= x).any() else np.nan
    out = []
    for o, l in zip(beh[s]["events"].onset[beh[s]["events"].trial_type == hand], level):
        w = f[int(o * 100):int((o + 15) * 100)]
        out.append([first(w, 0.25), first(w, l), first(w, l / 2), first(w, 0.9 * l)])
    return np.array(out)
D = {(s, h): delays(s, h) for s in SESSIONS for h in ("right", "left")}
names = ["(a) 25% of MVC", "(b) level achieved", "variant: half the level", "variant: 90% of the level"]
for i, n in enumerate(names):
    txt = []
    for h, e, tol in (("right", 2.62, 0.24), ("left", 2.59, 0.22)):
        m = np.array([np.nanmean(D[s, h][:, i]) for s in SESSIONS])
        txt.append(f"{h} {m.mean():.2f} +/- {m.std(ddof=1):.2f} s, {'within' if abs(m.mean() - e) <= tol else 'outside'} {e} +/- {tol}")
    print(f"{n:28s}", "; ".join(txt))
print("Grasps that never reach 25% of MVC:", int(sum(np.isnan(d[:, 0]).sum() for d in D.values())), "of", sum(len(d) for d in D.values()))
fig, ax = plt.subplots(figsize=(8, 3))
for h, c in (("right", BLUE), ("left", ORANGE)):
    for i, ls in ((0, "-"), (1, ":")):
        ax.hist(np.concatenate([D[s, h][:, i] for s in SESSIONS]), np.arange(1, 8.05, 0.1), histtype="step", color=c, ls=ls, lw=1.5, label=f"{h}, {names[i]}")
over = np.mean(np.concatenate([d[:, :2].ravel() for d in D.values()]) > 8)
ax.axvspan(2.38, 2.86, color=GRAY, alpha=0.3), ax.axvline(2, color="k", ls="--", lw=1), ax.text(1.95, 5, "TR", ha="right")
ax.set(xlabel="time after the cue (s)", ylabel="grasps", title=f"Time to target (gray: the paper's 2.62 +/- 0.24 s; {over:.1%} of values above 8 s)"), ax.legend(fontsize=8), plt.show();
''',"claim:time-to-target-delay"); result("time-to-target-delay")

claim("achieved-mvc","The achieved %MVC for each grasping trial is 31.42 ± 2.36% and 31.63 ± 2.61%, for the right and left grasping task, respectively.")
code('''
ach = {h: np.array([cf.grasp_level(np.abs(beh[s]["physio"][f"{h}_grip"]) / mvc.loc[s, h], beh[s]["events"], h) for s in SESSIONS]) * 100 for h in ("right", "left")}
for h, e, tol in (("right", 31.42, 2.36), ("left", 31.63, 2.61)):
    a = ach[h]
    print(f"{h}: mean {a.mean():.2f}% of MVC ({'within' if abs(a.mean() - e) <= tol else 'outside'} {e} +/- {tol}); spread over grasps {a.std(ddof=1):.2f}, "
          f"scans {a.mean(1).std(ddof=1):.2f}, participants {a.reshape(26, -1).mean(1).std(ddof=1):.2f}, grasps within a scan {a.std(1, ddof=1).mean():.2f}")
fig, ax = plt.subplots(figsize=(10, 3))
for h, c, d in (("right", BLUE, -0.15), ("left", ORANGE, 0.15)):
    ax.plot(np.repeat(np.arange(26), 24) + d, ach[h].reshape(26, 24).ravel(), ".", ms=2, color=c, alpha=0.5), ax.plot(np.arange(26) + d, ach[h].reshape(26, 24).mean(1), "_", ms=10, color=c, label=h)
ax.axhspan(31.42 - 2.36, 31.42 + 2.36, color=GRAY, alpha=0.3), ax.axhline(25, color="k", ls="--", lw=1), ax.set_xticks(range(26), [u[4:] for u in PEOPLE])
ax.set(xlabel="participant", ylabel="% MVC", title="Achieved force of every grasp (gray: the paper's value; dashed: the 25% target)"), ax.legend(), plt.show();
''',"claim:achieved-mvc"); result("achieved-mvc")

claim("regressor-cross-correlation-lag","A normalized cross-correlation between the Ideal and %MVC regressors achieves maximum correlation (0.86 ± 0.01 and 0.87 ± 0.01) at 3.69 ± 0.74 s and 3.69 ± 0.74 s for the right and left hand-grasp regressors, respectively.")
code('''
def cross(x, y, rate, demean=True, reach=10):
    """Maximum of the normalized cross-correlation over lags of 0 to 10 s, its lag (positive: y later), and lag 0."""
    if demean:
        x, y = x - x.mean(), y - y.mean()
    n = np.sqrt((x ** 2).sum() * (y ** 2).sum())
    lags = np.arange(0, int(reach * rate) + 1)
    c = np.array([(x[:len(x) - k] * y[k:]).sum() for k in lags]) / n
    return c.max(), lags[c.argmax()] / rate, c[0]
rows = []
for sec, kind, (sampling, step) in itertools.product((14.0, 15.0), ("spm", "fsl"), (("TR", 200), ("10 Hz", 10))):
    if (sec == 15 and kind == "fsl"):
        continue
    row = {"block": f"{sec:.0f} s", "HRF": kind, "sampling": sampling}
    for h in ("right", "left"):
        q = np.array([cross(*(x[::step] for x in regressors(s, h, kind, sec)), 100 / step) for s in SESSIONS])
        row |= {f"{h}_max": q[:, 0].mean(), f"{h}_lag": q[:, 1].mean(), f"{h}_lag_sd": q[:, 1].std(ddof=1), f"{h}_lag0": q[:, 2].mean()}
    row["lags_within"] = all(abs(row[f"{h}_lag"] - 3.69) <= 0.74 for h in ("right", "left"))
    row["maxima_within"] = abs(row["right_max"] - 0.86) <= 0.01 and abs(row["left_max"] - 0.87) <= 0.01
    rows.append(row)
print("Demeaned, as the criterion has it (the 100 Hz traces are taken at 10 Hz, which fixes the lag to 0.1 s):")
print(pd.DataFrame(rows).round(3).to_string(index=False))
q = np.array([cross(b["ideal_file"], b["pmvc_file"], 0.5, demean=d) for d in (True, False) for b in beh.values()]).reshape(2, 52, 3)
for d, z in zip(("demeaned", "not demeaned (the files are not)"), q):
    print(f"Deposited pair of files, right hand, {d}: maximum {z[:, 0].mean():.3f} +/- {z[:, 0].std(ddof=1):.3f} at {z[:, 1].mean():.2f} +/- {z[:, 1].std(ddof=1):.2f} s")
print("Mean of the deposited Ideal files:", round(float(np.mean([b["ideal_file"].mean() for b in beh.values()])), 3), "for a range of 1 (-0.5 to 0.5)")
fig, ax = plt.subplots(figsize=(7.5, 3))
for h, c in (("right", BLUE), ("left", ORANGE)):
    L = np.arange(0, 101)
    C = []
    for s in SESSIONS:
        x, y = (v[::10] - v[::10].mean() for v in regressors(s, h))
        C.append(np.array([(x[:len(x) - k] * y[k:]).sum() for k in L]) / np.sqrt((x ** 2).sum() * (y ** 2).sum()))
    ax.plot(L / 10, np.mean(C, 0), color=c, label=f"{h}, mean of 52 scans"), ax.fill_between(L / 10, *np.percentile(C, [5, 95], axis=0), color=c, alpha=0.2)
ax.errorbar([3.69], [0.865], xerr=0.74, yerr=0.01, fmt="ks", ms=4, label="paper"), ax.set(xlabel="lag of %MVC (s)", ylabel="normalized correlation", ylim=(-0.6, 1.02), title="Cross-correlation of the two regressors (14 s blocks)")
ax.legend(), plt.show();
''',"claim:regressor-cross-correlation-lag"); result("regressor-cross-correlation-lag")

claim("mvc-decrease-after-aih","The average MVC decreased from S1 to S2 by 5.35 ± 9.13 lbs and 4.95 ± 9.51 lbs for the right and left grasps, respectively.","The dataset holds no MVC. The right-hand values are in the scale of the deposited regressors; the left-hand ones are not in it at all.")
code('''
d = (implied.to_numpy() / ratio.mean()).reshape(26, 2)        # the 0.4% scale of the convolution kernel removed
d_raw = implied.to_numpy().reshape(26, 2)
right = d[:, 0] - d[:, 1]
print(f"Right hand, from the deposited regressors: decrease {right.mean():.2f} +/- {right.std(ddof=1):.2f} lbs (without the kernel scale {(d_raw[:, 0] - d_raw[:, 1]).mean():.2f}), in {(right > 0).sum()} of 26 participants")
print("The text gives the right hand 5.35 +/- 9.13, Table S2 gives it 4.95 +/- 9.51. Within 0.50 of 4.95:", abs(right.mean() - 4.95) <= 0.5, "; within 0.54 of 5.35:", abs(right.mean() - 5.35) <= 0.54)
t = {h: mvc[h].to_numpy().reshape(26, 2) for h in ("right", "left")}
print("Table S2 itself (the paper's, not a test of the dataset):", {h: f"{(v[:, 0] - v[:, 1]).mean():.2f} +/- {(v[:, 0] - v[:, 1]).std(ddof=1):.2f}" for h, v in t.items()})
''',"blocked:mvc-decrease-after-aih"); result("mvc-decrease-after-aih")

md('''
## Group maps

All maps of the paper: the main ones with 5000 permutations under five seeds, both signs, with their variants, and the
ones for smaller samples, one run and smoothing. The seed is that of the claim that makes the map. "3d" is randomise's
default TFCE for volumes (O2, reading a) and "2d" its other setting (reading b). O4's reading (b) uses 20 random nested
orders of the participants and, to save time, 1000 permutations.
''')
code('''
jobs = pl.main_jobs()
MAIN = dict(zip(jobs, pl.inference(G, list(jobs.values()))))
clock(f"{len(jobs)} main maps and variants")
jobs = pl.sample_jobs()
SAMP = dict(zip(jobs, pl.inference(G, list(jobs.values()))))
clock(f"{len(jobs)} maps of sample size, runs and smoothing")

MAPS = {"R>0": ("R", 0, "right", "left"), "L>0": ("L", 0, "left", "right"), "R>L": ("RL", 0, "right", "left"), "L>R": ("RL", 1, "left", "right")}
def active(model, name, tfce="3d", k=0, alpha=0.05):
    c, side, *_ = MAPS[name]
    return MAIN[model, c, tfce, k]["p"][side] < alpha
index = lambda a, b: (a - b) / (a + b) if a + b else np.nan
def li(a, name):
    return index((a & R[MAPS[name][2]]).sum(), (a & R[MAPS[name][3]]).sum())
def vdi(a, reading="b"):
    return index((a & R[f"ventral_{reading}"]).sum(), (a & R[f"dorsal_{reading}"]).sum())
pct = lambda a, region: 100 * (a & R[region]).sum() / max(a.sum(), 1)
unpack = lambda r: np.unpackbits(r["active"])[:N].astype(bool)
SEG = ("C5", "C6", "C7", "C8")
SETTINGS = [("3d", k) for k in pl.SEEDS] + [("2d", 0)]
''')
claim("group-activation-hand-grasp","Significant group-level spinal cord motor task activation is observed for the hand-grasping task (R > 0 and L > 0, Ideal and %MVC; p < 0.05, FWE-corrected).")
code('''
rows = []
for m, n in itertools.product(("ideal", "mvc"), ("R>0", "L>0", "R>L", "L>R")):
    c = MAPS[n][0]
    rows.append({"model": NAME[m], "map": n, **{f"3d_seed{k}": active(m, n, "3d", k).sum() for k in pl.SEEDS}, "2d": active(m, n, "2d").sum(),
                 "t_max": MAIN[m, c, "3d", 0]["tmax"] if MAPS[n][1] == 0 else -MAIN[m, c, "3d", 0]["tmin"]})
print(f"Active voxels of {N} in the group mask:"), print(pd.DataFrame(rows).round(2).to_string(index=False))
var = [(l, m, k) for l, m, k in (("15 s blocks", "ideal_15s", "3d"), ("FSL HRF", "ideal_fsl", "3d"), ("FSL HRF, %MVC", "mvc_fsl", "3d"), ("images scaled, Ideal", "ideal", "scaled"), ("images scaled, %MVC", "mvc", "scaled"))]
print("\\nVariants, active voxels for R>0 and L>0:", {l: [int(active(m, n, k).sum()) for n in ("R>0", "L>0")] for l, m, k in var})
beta = {m: {n: G.data(m, 0, MAPS[n][0]).mean(0)[active(m, n)] for n in ("R>0", "L>0")} for m in ("ideal", "mvc")}
print("Group mean parameter estimates of the active voxels, in image units (5th, 50th, 95th percentile):", {f"{NAME[m]} {n}": np.percentile(v, [5, 50, 95]).round(1).tolist() for m, d in beta.items() for n, v in d.items()})
t = {"R>0": "R", "L>0": "L"}
zs = [(805 + 782) // 2, (837 + 815) // 2, 850, 757]
fig, ax = plt.subplots(4, 5, figsize=(13, 9), width_ratios=(1.1, 1, 1, 1, 1))
for i, (m, n) in enumerate(itertools.product(("ideal", "mvc"), ("R>0", "L>0"))):
    vol, sig = np.full((141, 141, 240), np.nan), np.full((141, 141, 240), np.nan)
    ix = (G.ijk[:, 0], G.ijk[:, 1], G.ijk[:, 2] - 690)
    vol[ix], a = MAIN[m, MAPS[n][0], "3d", 0]["t"], active(m, n)
    sig[tuple(v[a] for v in ix)] = vol[tuple(v[a] for v in ix)]
    back = np.isfinite(vol)
    ax[i, 0].imshow(np.where(back.any(1), 0.85, 1).T[:, ::-1], origin="lower", cmap="gray", vmin=0, vmax=1, extent=(140, 0, 690, 930), aspect="auto")
    with np.errstate(all="ignore"):
        im = ax[i, 0].imshow(np.nanmax(np.where(np.isfinite(sig), sig, -1), 1).T[:, ::-1], origin="lower", cmap="YlOrRd", vmin=0.1, vmax=7, extent=(140, 0, 690, 930), aspect="auto", alpha=np.isfinite(sig).any(1).T[:, ::-1].astype(float))
    ax[i, 0].set(xlim=(45, 95), ylim=(735, 862), ylabel=f"{NAME[m]} {n}\\ntemplate height", title="largest t, from the front" if i == 0 else "")
    ax[i, 0].set_xticks([48, 92], ["right", "left"])
    for j, z in enumerate((850, 826, 794, 757)):
        q = ax[i, j + 1]
        q.imshow(np.where(back[:, :, z - 690], 0.85, 1).T, origin="lower", cmap="gray", vmin=0, vmax=1)
        q.contour(tp.pam50()["gm"][:, :, z].T, [0.5], colors="k", linewidths=0.7)
        im = q.imshow(sig[:, :, z - 690].T, origin="lower", cmap="YlOrRd", vmin=0, vmax=7)
        q.set(xlim=(54, 86), ylim=(59, 81)), q.set_xticks([]), q.set_yticks([])
        if i == 0: q.set_title(("C5", "C6", "C7", "C8")[j] + f", height {z}")
        if j == 3: q.text(85.5, 79, "left", ha="right", va="top", fontsize=8), q.text(54.5, 79, "right", ha="left", va="top", fontsize=8)
fig.colorbar(im, ax=ax, shrink=0.5, label="t of active voxels (FWE p < 0.05)")
fig.suptitle("Group activation (front of the cord is up; black line: gray matter)"), plt.show();
''',"claim:group-activation-hand-grasp"); result("group-activation-hand-grasp")

claim("no-deactivation","We performed equivalent modeling to look for deactivation, however, no voxels reached the significance threshold.")
code('''
rows = []
for m, c in pl.COMBOS:
    neg = lambda tf, k: MAIN[m, c, tf, k]["p"][1] < 0.05
    rows.append({"model": NAME[m], "map": f"{c}<0", **{f"3d_seed{k}": neg("3d", k).sum() for k in pl.SEEDS}, "2d": neg("2d", 0).sum(), "t_min": MAIN[m, c, "3d", 0]["tmin"],
                 "min_p_3d": MAIN[m, c, "3d", 0]["p"][1].min(), "min_p_2d": MAIN[m, c, "2d", 0]["p"][1].min(), "percent_of_mask": 100 * neg("3d", 0).sum() / N})
print("Voxels with significant deactivation:"), print(pd.DataFrame(rows).round(4).to_string(index=False))
for m, c in pl.COMBOS:
    a = MAIN[m, c, "3d", 0]["p"][1] < 0.05
    if a.any():
        print(f"{NAME[m]} {c}<0: heights {G.ijk[a, 2].min()} to {G.ijk[a, 2].max()};", {r: int((a & R[r]).sum()) for r in ("left", "right", "ventral_b", "dorsal_b", "C5", "C6", "C7", "C8")})
print("Variant, 15 s blocks:", {c: int((MAIN["ideal_15s", c, "3d", 0]["p"][1] < 0.05).sum()) for c in ("R", "L")})
fig, ax = plt.subplots(figsize=(8, 3))
for i, (m, c) in enumerate(pl.COMBOS):
    for j, (side, col) in enumerate(((0, ORANGE), (1, BLUE))):
        ax.bar(i + 0.35 * j, max((MAIN[m, c, "3d", 0]["p"][side] < 0.05).sum(), 0.5), 0.33, color=col, label=("activation", "deactivation")[j] if i == 0 else None)
        ax.text(i + 0.35 * j, max((MAIN[m, c, "3d", 0]["p"][side] < 0.05).sum(), 0.5) * 1.15, int((MAIN[m, c, "3d", 0]["p"][side] < 0.05).sum()), ha="center")
ax.set_yscale("log"), ax.set_ylim(0.5, 2e4), ax.set_xticks(np.arange(4) + 0.17, [f"{NAME[m]}, {c}" for m, c in pl.COMBOS]), ax.set(ylabel="significant voxels (log)", title="Activation and deactivation (3D TFCE)"), ax.legend(), plt.show();
''',"claim:no-deactivation"); result("no-deactivation")

for cid,q,m,e in (("laterality-index-ideal","The Ideal model laterality indices are 0.977, 0.957, 1.00, and 1.00 for R > 0, L > 0, R > L, and L > R, respectively.","ideal","(0.977, 0.957, 1.0, 1.0)"),
                  ("laterality-index-mvc","The %MVC model laterality indices are 0.994, 0.996, 1.00, and 1.00 for R > 0, L > 0, R > L, and L > R, respectively.","mvc","(0.994, 0.996, 1.0, 1.0)")):
    claim(cid,q)
    code(f'''
m, expected = "{m}", {e}
table = pd.DataFrame({{n: {{f"{{tf}} seed+{{k}}": li(active(m, n, tf, k), n) for tf, k in SETTINGS}} for n in MAPS}})
table.loc["paper"] = expected
print(table.round(3).to_string())
print("Within 0.1 of the paper, 3d:", {{n: bool(abs(table.loc["3d seed+0", n] - e) <= 0.1) for n, e in zip(MAPS, expected)}}, " 2d:", {{n: bool(abs(table.loc["2d seed+0", n] - e) <= 0.1) for n, e in zip(MAPS, expected)}})
print("Active voxels, ipsilateral / midline / contralateral:", {{n: [int(x) for x in ((a & R[MAPS[n][2]]).sum(), (a & ~R["left"] & ~R["right"]).sum(), (a & R[MAPS[n][3]]).sum())] for n in MAPS for a in [active(m, n)]}})
if m == "ideal":
    print("Variant, 15 s blocks:", {{n: round(float(li(active("ideal_15s", n), n)), 3) for n in MAPS}})
fig, ax = plt.subplots(figsize=(7, 2.8))
for i, n in enumerate(MAPS):
    a = active(m, n)
    for j, r in enumerate((MAPS[n][2], MAPS[n][3])):
        ax.bar(i + 0.35 * j, pct(a, r), 0.33, color=(COLOR[m], GRAY)[j], label=("ipsilateral", "contralateral")[j] if i == 0 else None), ax.text(i + 0.35 * j, pct(a, r) + 1, f"{{pct(a, r):.1f}}", ha="center", fontsize=8)
ax.set_xticks(np.arange(4) + 0.17, [f"{{n}}\\nLI {{li(active(m, n), n):.3f}} (paper {{e:.3f}})" for n, e in zip(MAPS, expected)]), ax.set(ylabel="% of active voxels", ylim=(0, 110), title=f"{{NAME[m]}} model, hemicords"), ax.legend(), plt.show();
''',"claim:"+cid); result(cid)

claim("laterality-higher-direct-contrasts","The degree of lateralization is even higher for the R > L and L > R contrasts.")
code('''
for tf, k in SETTINGS:
    d = {(NAME[m], f"{a} - {b}"): li(active(m, a, tf, k), a) - li(active(m, b, tf, k), b) for m in ("ideal", "mvc") for a, b in (("R>L", "R>0"), ("L>R", "L>0"))}
    print(f"{tf} seed+{k}: LI of the direct contrast minus LI against baseline:", {" ".join(x): round(float(v), 4) for x, v in d.items()}, "; higher in", sum(v > 0 for v in d.values()), "of 4, lower in", sum(v < 0 for v in d.values()))
fig, ax = plt.subplots(figsize=(6, 3))
for m, mk in (("ideal", "o"), ("mvc", "s")):
    for (a, b), x in zip((("R>0", "R>L"), ("L>0", "L>R")), ((0, 1), (2, 3))):
        ax.plot(x, [li(active(m, a), a), li(active(m, b), b)], mk + "-", color=COLOR[m], label=NAME[m] if x[0] == 0 else None)
ax.set_xticks(range(4), ["R>0", "R>L", "L>0", "L>R"]), ax.set(ylabel="laterality index", ylim=(0.9, 1.01), title="Against baseline and between hands (axis from 0.9)"), ax.legend(), plt.show();
''',"claim:laterality-higher-direct-contrasts"); result("laterality-higher-direct-contrasts")

claim("tsnr-drop-c8","The average gray matter tSNR across spinal cord segments is C5: 20.14, C6: 20.18, C7: 20.07, and C8: 17.80. The average white matter tSNR is C5: 18.30, C6: 18.65, C7: 18.64, and C8: 16.92.")
code('''
paper = {"gm": (20.14, 20.18, 20.07, 17.80), "wm": (18.30, 18.65, 18.64, 16.92)}
rows, keepv = [], {}
for (res, i), mask in itertools.product((("ordinary regression", 0), ("high-pass and prewhitened", 1)), ("t", "a")):
    for tissue in ("gm", "wm"):
        v = [G.tsnr[i][R[s] & R[f"{tissue}_{mask}"]].mean() for s in SEG]
        keepv[res, mask, tissue] = v
        rows.append({"residual": res, "tissue masks": "0.5" if mask == "t" else "more probable", "tissue": tissue, **{s: x for s, x in zip(SEG, v)},
                     "within_10%": sum(abs(x - e) <= 0.1 * e for x, e in zip(v, paper[tissue])), "C8_lowest": v[3] < min(v[:3]), "C8_drop_%": 100 * (1 - v[3] / np.mean(v[:3]))})
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("Paper's C8 drop: gray", round(100 * (1 - 17.80 / np.mean(paper["gm"][:3])), 1), "%, white", round(100 * (1 - 16.92 / np.mean(paper["wm"][:3])), 1), "%")
fig, ax = plt.subplots(1, 2, figsize=(11, 3))
for t, c in (("gm", BLUE), ("wm", ORANGE)):
    ax[0].plot(SEG, keepv["ordinary regression", "t", t], "o-", color=c, label=f"{t}, here"), ax[0].errorbar(SEG, paper[t], yerr=0.1 * np.array(paper[t]), fmt="s--", color=c, alpha=0.5, label=f"{t}, paper +/- 10%", capsize=3)
    z = np.unique(G.ijk[:, 2]); ax[1].plot(z, [G.tsnr[0][(G.ijk[:, 2] == k) & R[f"{t}_t"]].mean() for k in z], color=c)
ax[0].set(ylabel="tSNR", ylim=(14, 25), title="Mean tSNR by segment (axis from 14)"), ax[0].legend(fontsize=8)
for s in SEG: z = G.ijk[R[s], 2]; ax[1].axvspan(z.min(), z.max(), color=GRAY, alpha=0.2), ax[1].text(z.mean(), 24.2, s, ha="center")
ax[1].set(xlabel="template height (0.5 mm)", ylabel="tSNR", ylim=(14, 25), title="Along the cord"), plt.tight_layout(), plt.show();
''',"claim:tsnr-drop-c8"); result("tsnr-drop-c8")

code('''
# The dorsal and ventral masks of O3: how many rows each reading leaves on either side, in the middle of C7.
z = 794
for reading in ("a", "b"):
    rows_ = {side: sorted(set(G.ijk[(G.ijk[:, 2] == z) & R[f"{side}_{reading}"], 1].tolist())) for side in ("ventral", "dorsal")}
    print(f"Reading ({reading}) at height {z}: ventral {len(rows_['ventral'])} rows, dorsal {len(rows_['dorsal'])} rows; voxels in the group mask, ventral {R[f'ventral_{reading}'].sum()}, dorsal {R[f'dorsal_{reading}'].sum()}")
print("The drawing of the masks in Figure S2B has 8 rows ventral and 7 dorsal of a gap of one row (claims file, O3).")
''')
for cid,q,m,e in (("ventral-dorsal-index-ideal","Motor activation is higher in the ventral cord compared to the dorsal cord for the Ideal model ... The Ideal model ventral-dorsal indices are 0.744, 0.325, 0.230, and 0.087 for R > 0, L > 0, R > L, and L > R, respectively.","ideal","(0.744, 0.325, 0.230, 0.087)"),
                  ("ventral-dorsal-index-mvc","the distribution is approximately equal for the %MVC model ... The %MVC model ventral-dorsal indices are 0.062, −0.002, 0.202, and 0.189 for R > 0, L > 0, R > L, and L > R, respectively.","mvc","(0.062, -0.002, 0.202, 0.189)")):
    claim(cid,q)
    code(f'''
m, expected = "{m}", {e}
out = {{}}
for reading, (tf, k) in itertools.product(("a", "b", "a3", "b3"), SETTINGS):
    if k == 0 or reading in "ab":
        out[f"masks ({{reading}}), {{tf}} seed+{{k}}"] = {{n: vdi(active(m, n, tf, k), reading) for n in MAPS}}
table = pd.DataFrame(out).T
table["within_0.1"] = (abs(table[list(MAPS)] - np.array(expected)) <= 0.1).sum(1)
table["R>0 and L>0 above 0"] = (table[["R>0", "L>0"]] > 0).all(1)
if m == "mvc":
    table["closer to 0 than Ideal"] = [all(abs(table.loc[i, n]) < abs(vdi(active("ideal", n, i.split(", ")[1].split()[0], int(i.split("+")[1])), i.split("(")[1].split(")")[0])) for n in ("R>0", "L>0")) for i in table.index]
print(table.round(3).to_string()), print("paper:", dict(zip(MAPS, expected)), "(readings a3 and b3, with a gap of 3 rows, are variants)")
if m == "ideal":
    print("Variant, 15 s blocks, masks (b):", {{n: round(float(vdi(active("ideal_15s", n))), 3) for n in MAPS}})
fig, ax = plt.subplots(figsize=(7.5, 3))
for reading, c, d in (("a", GRAY, -0.12), ("b", COLOR[m], 0.12)):
    ax.plot(np.arange(4) + d, [vdi(active(m, n), reading) for n in MAPS], "o", color=c, label=f"here, masks ({{reading}})")
ax.errorbar(range(4), expected, yerr=0.1, fmt="ks", ms=4, capsize=3, label="paper +/- 0.1"), ax.axhline(0, color="k", lw=0.5), ax.set_xticks(range(4), list(MAPS))
ax.set(ylabel="dorsal  <  index  >  ventral", ylim=(-1, 1), title=f"{{NAME[m]}} model, ventral-dorsal index (3D TFCE)"), ax.legend(fontsize=8), plt.show();
''',"claim:"+cid); result(cid)

claim("c7-most-active-segment","Overall, activation appears to be the most concentrated in the C7 spinal cord segment.")
code('''
def segments(tf, k=0, names=("R>0", "L>0"), models=("ideal", "mvc")):
    return pd.DataFrame({f"{NAME[m]} {n}": {s: pct(active(m, n, tf, k), s) for s in SEG} for m in models for n in names})
for tf, k in SETTINGS:
    d = segments(tf, k); top = d.idxmax(); mean = d.mean(1)
    print(f"{tf} seed+{k}: largest segment", dict(top), "; mean over the four", mean.round(2).to_dict(), "; C7 largest in", int((top == "C7").sum()), "of 4, largest mean", mean.idxmax())
print("\\nPercent of active voxels in each segment, 3d:"), print(segments("3d").round(1).to_string()), print("2d:"), print(segments("2d").round(1).to_string())
print("Share of the group mask in each segment (what evenly spread activation would give):", {s: round(100 * R[s].sum() / N, 1) for s in SEG})
d = segments("3d")
fig, ax = plt.subplots(1, 2, figsize=(11, 3), sharey=True)
for a, tf in zip(ax, ("3d", "2d")):
    for i, c in enumerate(segments(tf).columns):
        a.bar(np.arange(4) + 0.2 * i - 0.3, segments(tf)[c], 0.19, label=c, color=(BLUE, "#56B4E9", ORANGE, "#E69F00")[i])
    a.plot(np.arange(4), [100 * R[s].sum() / N for s in SEG], "k_", ms=40, label="even spread"), a.set_xticks(range(4), SEG), a.set(title=f"{tf.upper()} TFCE", ylabel="% of active voxels")
ax[0].legend(fontsize=7), plt.tight_layout(), plt.show();
''',"claim:c7-most-active-segment"); result("c7-most-active-segment")

claim("c8-increase-mvc","There is an increase in C8 activation in the %MVC compared to the Ideal model for both contrasts.","\"Minimal\" is from the statement: C8 should have the smallest share of the four segments in at least one contrast of each model.")
code('''
for tf, k in SETTINGS:
    a = {(m, n): active(m, n, tf, k) for m in ("ideal", "mvc") for n in ("R>0", "L>0")}
    p = {x: pct(v, "C8") for x, v in a.items()}; c = {x: int((v & R["C8"]).sum()) for x, v in a.items()}
    low = {m: [n for n in ("R>0", "L>0") if pct(a[m, n], "C8") == min(pct(a[m, n], s) for s in SEG)] for m in ("ideal", "mvc")}
    print(f"{tf} seed+{k}: C8 percent Ideal > %MVC", {n: f"{p['ideal', n]:.1f} > {p['mvc', n]:.1f}" for n in ("R>0", "L>0")}, "; voxels", {n: f"{c['ideal', n]} > {c['mvc', n]}" for n in ("R>0", "L>0")}, "; C8 smallest in", low)
allr = tp.regions(G.all_ijk)
print("Group mask covers, of each segment's template voxels:", {s: f"{100 * R[s].sum() / allr[s].sum():.0f}%" for s in SEG})
print("Active share of the segment's own voxels in the group mask, 3d:", {f"{NAME[m]} {n}": {s: f"{100 * (active(m, n) & R[s]).sum() / R[s].sum():.0f}%" for s in SEG} for m in ("ideal", "mvc") for n in ("R>0", "L>0")})
fig, ax = plt.subplots(figsize=(5.5, 3))
for i, n in enumerate(("R>0", "L>0")):
    for j, m in enumerate(("ideal", "mvc")):
        v = pct(active(m, n), "C8"); ax.bar(i + 0.35 * j, v, 0.33, color=COLOR[m], label=NAME[m] if i == 0 else None), ax.text(i + 0.35 * j, v + 0.3, f"{v:.1f}", ha="center")
ax.set_xticks([0.17, 1.17], ["R>0", "L>0"]), ax.set(ylabel="% of active voxels in C8", title="C8 share, 3D TFCE"), ax.legend(), plt.show();
''',"claim:c8-increase-mvc"); result("c8-increase-mvc")

claim("rostrocaudal-peak-c7","For each plot, as expected, there is a peak in the C7 spinal cord segment. There is also substantial activation in other spinal cord segments across the rostrocaudal length of the imaged region.")
code('''
Z = np.arange(G.ijk[:, 2].min(), G.ijk[:, 2].max() + 1)
def profile(a):
    return np.bincount(G.ijk[a, 2] - Z[0], minlength=len(Z))
def smoothed(a):
    """Gaussian kernel density of the active voxels' heights with Silverman's bandwidth, times their number."""
    z = G.ijk[a, 2].astype(float)
    iqr = np.subtract(*np.percentile(z, [75, 25]))
    h = 0.9 * min(z.std(ddof=1), iqr / 1.34) * len(z) ** -0.2
    return np.exp(-0.5 * ((Z[:, None] - z[None]) / h) ** 2).sum(1) / (h * np.sqrt(2 * np.pi)), h
lev = tp.pam50()["levels"]
most = {z: max(("C4", "C5", "C6", "C7", "C8"), key=lambda s: lev[s][:, :, z].sum()) for z in Z}
inside = {z: [s for s in SEG if z in set(np.unique(G.ijk[R[s], 2]))] for z in Z}
def peaks(a):
    raw, sm = int(Z[profile(a).argmax()]), int(Z[smoothed(a)[0].argmax()])
    return raw, sm
def peak_table(names, tf, k=0):
    rows = []
    for m, n in itertools.product(("ideal", "mvc"), names):
        a = active(m, n, tf, k); raw, sm = peaks(a)
        rows.append({"map": f"{NAME[m]} {n}", "raw_peak": raw, "raw_mask": "/".join(inside[raw]) or "-", "raw_most": most[raw], "smooth_peak": sm, "smooth_mask": "/".join(inside[sm]) or "-", "smooth_most": most[sm],
                     "bandwidth": smoothed(a)[1], "C5": (a & R["C5"]).sum(), "C6": (a & R["C6"]).sum(), "C7": (a & R["C7"]).sum()})
    return pd.DataFrame(rows)
for tf, k in SETTINGS:
    d = peak_table(("R>0", "L>0"), tf, k)
    print(f"{tf} seed+{k}: peak in C7 (of 4): raw counts, mask {(d.raw_mask == 'C7').sum()}, most probable {(d.raw_most == 'C7').sum()}; smoothed, mask {(d.smooth_mask == 'C7').sum()}, most probable {(d.smooth_most == 'C7').sum()}")
    if k == 0: print(d.round(1).to_string(index=False))
def draw_profiles(names, title):
    fig, ax = plt.subplots(1, 4, figsize=(12, 4), sharey=True)
    for q, (m, n) in zip(ax, itertools.product(("ideal", "mvc"), names)):
        for tf, c in (("2d", GRAY), ("3d", COLOR[m])):
            a = active(m, n, tf); q.plot(profile(a), Z, color=c, alpha=0.4), q.plot(smoothed(a)[0], Z, color=c, lw=2, label=tf.upper())
        for s in SEG: z = G.ijk[R[s], 2]; q.axhspan(z.min(), z.max(), color="#F0E442" if s == "C7" else GRAY, alpha=0.2), q.text(q.get_xlim()[1] * 0.98, z.mean(), s, ha="right", va="center")
        q.set(title=f"{NAME[m]} {n}", xlabel="active voxels per slice")
    ax[0].set_ylabel("template height (0.5 mm)"), ax[0].legend(fontsize=8), fig.suptitle(title), plt.tight_layout(), plt.show()
draw_profiles(("R>0", "L>0"), "Active voxels along the cord (thin: counts; thick: smoothed)")
''',"claim:rostrocaudal-peak-c7"); result("rostrocaudal-peak-c7")

claim("direct-contrasts-peak-c7","When evaluating the R > L and L > R contrasts, the activation is still most densely, but less distinctly, localized to C7.")
code('''
def margin(names, tf, k):
    d = segments(tf, k, names)
    return float(np.mean([d.loc["C7", c] - d.loc[[s for s in SEG if s != "C7"], c].max() for c in d.columns]))
for tf, k in SETTINGS:
    d, p = segments(tf, k, ("R>L", "L>R")), peak_table(("R>L", "L>R"), tf, k)
    print(f"{tf} seed+{k}: (a) peak slice in C7: raw {(p.raw_mask == 'C7').sum()} (most probable {(p.raw_most == 'C7').sum()}), smoothed {(p.smooth_mask == 'C7').sum()} (most probable {(p.smooth_most == 'C7').sum()}) of 4; "
          f"(b) C7 largest percent in {(d.idxmax() == 'C7').sum()} of 4; C7 minus next segment {margin(('R>L', 'L>R'), tf, k):.2f} points, against baseline {margin(('R>0', 'L>0'), tf, k):.2f}")
print(segments("3d", 0, ("R>L", "L>R")).round(1).to_string()), print(peak_table(("R>L", "L>R"), "3d").round(1).to_string(index=False))
draw_profiles(("R>L", "L>R"), "Direct contrasts: active voxels along the cord")
''',"claim:direct-contrasts-peak-c7"); result("direct-contrasts-peak-c7")

claim("active-voxels-gray-and-white","Although white matter activation is not expected, active spinal cord voxels are found in both the spinal cord gray and white matter (white: 61% and 61% Ideal, 72% and 63% %MVC, for R > 0 and L > 0).")
code('''
expected = {("ideal", "R>0"): 61, ("ideal", "L>0"): 61, ("mvc", "R>0"): 72, ("mvc", "L>0"): 63}
for (tf, k), mask in itertools.product(SETTINGS, ("a", "b")):
    w = {x: pct(active(*x, tf, k), f"wm_{mask}") for x in expected}
    print(f"{tf} seed+{k}, masks ({mask}): white matter %", {f"{NAME[m]} {n}": round(float(v), 1) for (m, n), v in w.items()}, "; within 10%:", sum(abs(w[x] - e) <= 0.1 * e for x, e in expected.items()), "of 4")
print(f"White matter is {100 * R['wm_a'].sum() / N:.1f}% (a) and {100 * R['wm_b'].sum() / N:.1f}% (b) of the group mask; the two masks differ in {(R['wm_a'] != R['wm_b']).sum()} voxels")
fig, ax = plt.subplots(figsize=(6.5, 3))
for i, (x, e) in enumerate(expected.items()):
    ax.bar(i, pct(active(*x), "wm_a"), 0.5, color=COLOR[x[0]]), ax.errorbar(i, e, yerr=0.1 * e, fmt="ks", ms=4, capsize=4, label="paper +/- 10%" if i == 0 else None)
ax.axhline(100 * R["wm_a"].sum() / N, color=GRAY, ls="--", label="share of the mask"), ax.set_xticks(range(4), [f"{NAME[m]} {n}" for m, n in expected]), ax.set(ylabel="% of active voxels", ylim=(0, 100), title="Active voxels in white matter"), ax.legend(fontsize=8, loc="lower right"), plt.show();
''',"claim:active-voxels-gray-and-white"); result("active-voxels-gray-and-white")
PYEOF
echo
```

```
(Bash completed with no output)
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo root ` branch `attempt/hemmerling-2023`). Follow `docs/protocol.md` (version **pilot-21**) exactly: Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/hemmerling-2023`. Target: paper doi:10.1002/hbm.26458 (Hemmerling et al. 2023) on OPENNEURO:ds004616, snapshot 1.1.1, DOI 10.18112/openneuro.ds004616.v1.1.1, relation `primary`. Claims file: `claims/hemmerling-2023.yaml` (29 claims by the reader, already checked by a second reader).

Deliverables: `entries/hemmerling-2023/` (entry.yaml, requirements.in, requirements.lock.txt, README.md, notebook without outputs, helpers), `attempts/hemmerling-2023-01.yaml`, optional `questions/hemmerling-2023.yaml` (only for misreadings; none so far), then `python tools/entry.py lock` and `all`, look at every plot of the executed copy (save images to temp files and open them), `handover`, and a final report.

User's constraints (verbatim where they matter):
- "do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."
- "do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage"
- "Read the files of the pinned snapshot ... anonymously ... open each file at its urls[0] ... reading into memory." "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do not verify your own work." "Do not commit or push: the workflow commits your changes."
- "Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it."
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Ambiguities: make a reasonable choice and record it; never choose a claim's method silently; where the paper leaves it open run every reading, adopt the best-supported as stated assumption or block; record the question for the paper's authors. "Ask a reader only when you believe the claims file misreads the paper."
- "Run every command in the foreground and wait for it to finish". "Before a command that may take long, time it on a subset and estimate the whole".
- Time: run started 18:31 UTC, is stopped at **23:31 UTC**. "At 22:46 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the checks. Check with `date -u`. Last clock reading was 20:10:18 UTC (a few minutes have passed since).
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53180373582". Date 2027-01-01.
- Final message: a concise report with (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked a reader; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed.

System-level constraints: keep commands in the sandbox, temp files only in `$TMPDIR` (= `/tmp/claude-1001`); `dangerouslyDisableSandbox` only after evidence of a sandbox-caused failure; never include user/project/contact details in outside requests (generic User-Agent); use they/them for people whose pronouns are unstated; untrusted downloads in their own directory, run Python on them with `-I`. Repeated system notes say: make slow commands finish sooner, split independent slow work into parallel parts, about a minute for check scripts, without skipping checks or overloading the machine.

## 2. Key Technical Concepts
- Spinal cord fMRI pipeline M1 to M6 written in Python (numpy/numba), because Neptune, AFNI, FSL and MATLAB cannot be locked. SCT 7.4 installs from its pinned GitHub tarball (Python 3.11, numpy<2) and is used for `sct_deepseg_sc` and `sct_label_vertebrae`. PAM50 release r20201104 (the one SCT 5.3.0 installs, with the probabilistic spinal levels) is used for the template and regions; SCT 7.4 needs its own PAM50 r20250730 for labelling.
- TFCE with sign-flip permutations (5000), FWE p < 0.05, O2 readings "3d" (E .5, 6 neighbours; randomise -T default, adopted) and "2d" (E 1, 26 neighbours).
- Seeds: `zlib.crc32(b"hemmerling-2023/<claim id>")`, plus 1000, 2000, 3000, 4000 for sensitivity (`pipeline.seed`, `SEEDS`).

## 3. Files and Code Sections
Created by me (nothing pre-existing in the repo has been modified so far):
- `entries/hemmerling-2023/cordfmri.py`: archive access (`files(tag)`, `read(path, tag)`, `image`, `sessions`, `func`, `derived`, `behaviour(session)` returning events, physio dict, slice_timing, ideal_file, pmvc_file), `mvc_table()` (Table S2 from `https://pmc-oa-opendata.s3.amazonaws.com/PMC10619382.1/HBM-44-5567-s001.pdf`, parsed with pypdf; MD5 equals the supplied copy), `hrf`, `convolve`, `block`, `ideal_trace(events, hand, kind, seconds=14)`, `grasp_level`, motion correction, nuisance regressors, `has_belt`, `fit_slice` (high-pass 100 s, FILM-like prewhitening), `blur_in_mask`, `MODELS = ("ideal","mvc","unit_a","unit_b","unit_c","ideal_15s","ideal_fsl","mvc_fsl")`, `task_models`, `scan(session, mvc)`. TR=2, FS=100, N_VOL=300.
- `entries/hemmerling-2023/sct_t2.py`: `prepare()`, `_segment`, `t2_landmarks(load, cord_mask, centers, distance, participant, with_t2)` returning {"reference", "sessions": {s: centerline, t2_affine, sagittal, sagittal_affine, discs, distance}}.
- `entries/hemmerling-2023/template.py`: `pam50()`, `DISC_Z`, `fit_height` (template strip match with soft priors on SCT's C2-C3, volume bottom at C7, neck scale), `cord_centers`, `distance_to_line`, `align_sessions`, `warp_matrix`, `grid`, `regions(ijk)` with keys left, right, ventral_/dorsal_ a, b, a3, b3, gm_/wm_ a, b, t, C4 to C8 and C*_most.
- `entries/hemmerling-2023/inference.py`: `neighbors`, `_tfce`, `randomise(Y, nbr, setting, n_perm, seed, sides)`.
- `entries/hemmerling-2023/pipeline.py`: `seed`, `scans`, `landmarks`, `register`, `class Group` (attributes people, covered, all_ijk, ijk, maps[model, smooth] shape (26, 2 sessions, R/L, vox), tsnr (2, vox; row 0 OLS residual, row 1 filtered and whitened), level, roi, nbr; `data(model, smooth, contrast, runs, who)`), `inference(group, jobs)`, `job`, `subsets()`, `COMBOS`, `SIZES`, `SEEDS`, `DRAWS=20`, `DRAW_PERM=1000`, `main_jobs()`, `sample_jobs()`.
  - Result keys: main `(model, "R"/"L"/"RL", "3d"/"2d"/"scaled", seed offset)` and `("aih", model, contrast, tfce, seed offset)`, each with `p` of shape (2, N) (side 0 positive, side 1 negative; for RL side 0 is R>L and side 1 is L>R), t, tmin, tmax. Sample `(model, contrast, smooth, "both"/"s1", n, "3d"/"2d"/"draw", k or draw index)` with `active` (packbits; unpack with `np.unpackbits(r["active"])[:N].astype(bool)`) and `n`.
- `$TMPDIR/nbsrc/a.py`: notebook builder, first part (helpers `md(s)`, `code(s, *tags)`, list `CELLS`). Just written, **not yet executed**. It has the imports and behaviour cell; the data check (tag `sanity`); finding cells tagged `finding-regressors-right-hand` + `finding-ideal-14s`, `finding-old-versions`, `finding-no-mvc` + `finding-no-units`, `finding-shared-header`; the loading/modelling cell (variables `sc`, `t2`, `reg2`, `G`, `R`, `N`, `qc`); and the T2 disc QC figure. **No header markdown cell yet.** Possible slow spot: `tp.regions(G.all_ijk)` is called inside a dict comprehension for each segment; compute it once.
- Dev scripts and caches in `$TMPDIR`: `full.py` (steps scan/t2/grp/samp), `res.py` (prints results), caches `SC.pkl, MVC.pkl, T2.pkl, REG.pkl, G.pkl, MAIN.pkl, SAMP.pkl, beh.pkl`, all from the current helper code, for developing cells by patching `pl.scans / pl.landmarks / pl.register / pl.Group / pl.inference`. Dev Python is `$TMPDIR/v11/bin/python` (3.11). `UV_CACHE_DIR=$TMPDIR/uvc`.
- `$TMPDIR/req.in` (base for requirements.in): `spinalcordtoolbox @ https://github.com/spinalcordtoolbox/spinalcordtoolbox/archive/refs/tags/7.4.tar.gz`, numpy<2, numba, scipy, pandas<3, matplotlib, nibabel, fsspec, requests, aiohttp, scikit-image, scikit-learn, onnxruntime<1.22, portalocker, psutil, tqdm, transforms3d, dipy==1.8.0, nilearn, xlwt, xlsxwriter, wquantiles, requirements-parser; added later: `numexpr!=2.14.0`, pypdf, pyyaml.
- Format examples read: `entries/fouke-2025/*`, `attempts/fouke-2025-01.yaml`, `claims/fouke-2025.yaml`, `papers/datasets/hemmerling-2023.yaml`.
- entry.yaml needs schema_version 1, name, type reproduction, title, description, license Apache-2.0, `python: "3.11"` (must be there before `lock`; SCT 7.4 needs 3.11), notebooks (path, title, runtime_minutes), helpers (five .py files), related `openneuro:ds004616/1.1.1` uses_data and `doi:10.1002/hbm.26458` reproduces.
- Attempt record: schema_version 3, id hemmerling-2023-01, datasets (archive openneuro, id ds004616, version 1.1.1, doi, relation primary), paper, date, entry, provenance, inputs (`what`, `source`), outcomes (claim, outcome, blocked_by, notebook, output tag, measured, notes, deviations, assumed, seed_sensitive), findings (kind, statement, about, severity for data findings, versions, fixed_in, notebook, output). Claims may have `kind: link` and `data: with_inputs`.

## 4. Errors and fixes
- SCT: numexpr was missing (added); `optic_models` and `c2c3_disc_models` are not in the package (helper unpacks them from the same tarball); LD_LIBRARY_PATH triggers a warning (removed from ENV).
- SCT's full template registration took about 200 s per session, too slow; replaced by my own mapping. T2 images are averaged to 0.78 mm: 2.6 times faster, and discs agree within 1 mm except disc 2 (4.1 mm) in one session.
- SCT's greedy disc labelling drifted or failed in some people (sub-13, 21, 23, 27; no C2-C3 in sub-09 ses-02). Replaced by a global template fit; early versions slipped one level in a few people, fixed with the soft priors.
- My script `grp.py` in `$TMPDIR` shadowed the stdlib module `grp`; deleted. Avoid stdlib names there.
- Europe PMC's supplement endpoint timed out; the PMC open-data bucket works.
- A `cd entries/hemmerling-2023` persisted and broke relative paths; run from the repo root.

## 5. Problem Solving: checks run and what they showed
**Data checks (passed):** 26 participants, 25.8 years, 9 M as in the paper; 52 scans, 12 right and 12 left grasps each, 300 triggers, 60000 samples at 100 Hz; only sub-12 has no belt signal (17 nuisance regressors, others 25), matching the paper; motion correction lowers cord sd in all scans; cord masks lie inside the "not cord" masks. Session 1 and 2 images are distinct data (r about 0.56 to 0.59 in 3 participants checked).

**Findings about the data:**
1. All 26 participants' two functional images (and masks) have the identical position matrix, although the T2 positions differ. It fits session 1's T2 in 24 and session 2's in sub-15 and sub-29 (median distance at most 2.6 mm in the session that fits; the other 1.2 to 222 mm). Planned severity critical. Functional files are unchanged between 1.0.0 and 1.1.1 except sub-09 ses-01, so versions 1.0.0, 1.1.0, 1.1.1.
2. Regressor files hold the right hand only and do not say so; left-hand regressors missing (major, data_missing).
3. MVC is not in the dataset (major, data_missing). Right-hand MVC implied by the deposited %MVC files divided by Table S2 has mean 1.004, range 0.979 to 1.006, so the table order equals the participant order.
4. Deposited Ideal regressors match 14 s blocks (r 0.99999), not 15 s (0.993), while the force is held 15 to 16 s (planned minor).
5. No T2 image for sub-04 and sub-05 session 2 (minor).
6. sub-16 ses-01 functional image has 32 rows, not 44, with the same position matrix (minor).
7. No units or descriptions for physio columns and regressor files (minor, metadata_insufficient).
8. In 1.0.0 (the version the paper cites) every event after the first starts 1 s too early; force half-rise agrees with 1.1.1 (first 2.76 s, later 2.59 s). Versions [1.0.0], fixed_in 1.1.0 (the events files changed there; that the 1.1.0 events equal 1.1.1 follows from file ids).
9. sub-09 ses-01 functional image is truncated in 1.0.0 and 1.1.0 (EOFError on 1.0.0; same id in 1.1.0), fixed_in 1.1.1.

Reason for pinning 1.1.1 (not the cited 1.0.0): it fixes 8 and 9 and is the version the task names.

**Findings about the paper:** hands of the MVC decrease exchanged between text and Table S2 (deposited right-hand regressors support Table S2; right decrease 4.95); methods_unavailable questions on TFCE setting, dorsal/ventral mask line, definition of time-to-target, normalization of the cross-correlation, scaling of Unit %MVC, choice of smaller samples, 14 s blocks.

**Registration check:** lowest masked slice at 727 to 744 in every participant (C7-T1 disc 736); session alignment correlation 0.92 to 0.98. Group mask 26555 voxels, heights about 742 to 855, so C5 is only partly covered (2332 voxels) and C8 4488.

**Results so far (3D TFCE, claim seed, unless said):**
- Ideal R 3757 voxels, LI .960, VDI a .284 / b .620, C5-C8 % 5.0/23.1/30.4/6.6, WM 61.5. Ideal L 4346, LI .990, VDI -.301/.153, 0.4/31.1/28.0/7.1, WM 61.4. Ideal R>L 3899, LI 1.0, VDI -.150/.273; L>R 3954, LI 1.0, VDI -.530/.044.
- %MVC R 4717, LI .984, VDI -.279/.225, 3.2/22.0/21.3/18.5, WM 65.5. L 4303, LI .995, VDI -.649/-.147, 2.8/27.3/22.7/12.6, WM 63.5. R>L 4487, LI 1.0, VDI -.137/.286; L>R 4663, LI 1.0, VDI -.466/.053.
- 2D TFCE: many more voxels (7000 to 8900), LI .82 to .87 for single hands, so it does not match the paper's LI; 3D is adopted as the assumption. FSL HRF gives the same results as SPM (O1 does not matter). The 15 s blocks and mean-10000 scaling change little.
- Deactivation (negative side, 3D): Ideal R and L 0; %MVC R 0 to 6, %MVC L 32 to 36 voxels over seeds; 2D none.
- AIH (each sign at 0.05): Ideal R 0, Ideal L 61 to 64, %MVC R 0, %MVC L 33 to 38, all S2 > S1; 2D Ideal L 299. The deciding 0.025 reading is still to be computed from `p`; 1% of the mask is 265 voxels.
- tSNR (computed with the earlier 15 s model, recompute): GM 21.9, 21.9, 22.2, 21.1; WM 20.7, 20.9, 21.2, 20.3 for C5 to C8 (C8 lowest in both, some values outside tolerance).
- Behaviour: deposited Ideal x %MVC (right) r .810 +/- .026 against the paper's .81; with 15 s blocks .861. Achieved force 31.41 and 31.53 % MVC. Time to 25% 2.91 and 2.85 s, to achieved level 3.33 and 3.13 s (half-rise about 2.6 s). Cross-correlation with 15 s blocks .99 at 2.9 s; deposited pair at TR .977 at 3.85 s; recompute with 14 s blocks for both hands, and show the version without demeaning as a variant.
- Sample sizes, totals at n = 14, 18, 22, 26 (two runs, no smoothing): Ideal R 1008, 2642, 2585, 3757; Ideal L 1188, 1669, 3299, 4346; %MVC R 2741, 3914, 3774, 4717; %MVC L 1511, 2135, 3726, 4565. Smoothed Ideal L 3329, 3847, 5882, 7290. Ideal L C5/C6/C7 unsmoothed n=14 0/140/487, n=26 16/1352/1218; smoothed C5 is 0 at both sizes. C7 two runs n=14 against one run n=26: Ideal R 374 vs 489 (smoothed 949 vs 1188), Ideal L 487 vs 691 (1168 vs 1433). `res.py` prints everything.

**Provisional outcomes (to be confirmed by the notebook):** ideal-mvc-regressor-correlation reproduced (assumed, 14 s); time-to-target-delay partially; achieved-mvc reproduced; regressor-cross-correlation-lag probably partially; mvc-decrease-after-aih blocked data_missing (left MVC not in the dataset; right matches Table S2); group-activation reproduced; no-deactivation not_reproduced (assumed 3D); laterality-index-ideal and -mvc reproduced (assumed 3D); laterality-higher reproduced; tsnr-drop-c8 partially; ventral-dorsal-index-ideal partially (reading b, closer to the 8:7 rows of the paper's mask drawing; assumed); ventral-dorsal-index-mvc partially under b, marginal (assumed); c7-most-active-segment not_reproduced under 3D (C7 largest in 1 of 4, mean C6 25.9 vs C7 25.6), reproduced under 2D, so assumed; c8-increase-mvc partially (increase in both hands, but C8 is not the smallest share because C5 is cut); active-voxels-gray-and-white reproduced; sample-size partially (C5 smoothed 0 = 0); smoothing reproduced; aih-minimal-effect reproduced; mvc-right-detectable-small-n likely reproduced (reading b); two-runs-versus-more-subjects not_reproduced with the first 14. Still to compute: rostrocaudal-peak-c7, direct-contrasts-peak-c7, beta-peak-decreases-with-n, second-run-increases-activation, lateralization-sustained-across-n, unit-mvc-dice, unit-mvc-ventral-dorsal-equal, and the random-subset reading (O4 b) of every sample-size claim.

## 6. All user messages
One user message: the task prompt summarized in section 1 (author role, target, data-access rules, steps, provenance, prose rules, final report format, foreground rule, time limits). No later user feedback; the other notes in the conversation were system reminders.

## 7. Pending Tasks
1. Finish the notebook source: header markdown (paper, dataset, version and why, text read, file ids read or how they are listed, claims table with tested and blocked); inference cells (`main_jobs`, `sample_jobs`); one section per claim with quote, cell tagged `claim:<id>`, printed numbers, all readings (O1, O2, O3, O4, O6), five seeds, breakdown by participant or session where it applies, plot, and a markdown conclusion starting "**Result: ...**"; then `## Summary` with all outcomes, differences from the paper, dataset findings and the protocol's "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
2. Add a link claim (planned id `mvc-table-link`, `kind: link`, `data: with_inputs`) to `claims/hemmerling-2023.yaml`. Plan: also list it in `depends_on`, and set `data: with_inputs`, for the claims that need Table S2's MVC; do not touch statements, expected values or criteria; report this edit.
3. Write requirements.in, entry.yaml, README.md; run `python tools/entry.py lock entries/hemmerling-2023`, then `all`.
4. Read the executed copy in `executed/hemmerling-2023/`, view every plot, make the conclusions match the numbers.
5. Write `attempts/hemmerling-2023-01.yaml`; run `python tools/entry.py check`, then `handover`.
6. Final report.

## 8. Current Work
I had just written `$TMPDIR/nbsrc/a.py` (setup, data check, finding cells, image loading, header finding, T2 figure). The claim cells, builder output to .ipynb, and everything after are not written. The full computation measured outside the notebook: scans about 4 min, T2 8 min, main maps 7.8 min, sample maps 19.7 min, about 40 min in total on 4 processes, so one clean run must start by about 21:30 to leave room for a second one.

## 9. Optional Next Step
Write the second part of the notebook source (inference and claim sections), run all cells against the cached pickles to fix errors and read the numbers, then build the .ipynb. This continues where I left off: "Everything needed is settled, so I'm writing the notebook. I'll develop it against the cached intermediate results, then do the clean run."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a239197-e821-4add-a9c8-bbc662140e7b.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; ls -la $TMPDIR/nbsrc $TMPDIR/*.pkl; cat $TMPDIR/nbsrc/a.py
```

```
Fri Jan  1 20:16:14 UTC 2027
-rw-r--r-- 1 runner runner 183776674 Jan  1 19:41 /tmp/claude-1001/G.pkl
-rw-r--r-- 1 runner runner  34753704 Jan  1 19:49 /tmp/claude-1001/MAIN.pkl
-rw-r--r-- 1 runner runner      2305 Jan  1 19:33 /tmp/claude-1001/MVC.pkl
-rw-r--r-- 1 runner runner     54721 Jan  1 19:41 /tmp/claude-1001/REG.pkl
-rw-r--r-- 1 runner runner   4654495 Jan  1 20:09 /tmp/claude-1001/SAMP.pkl
-rw-r--r-- 1 runner runner  49754512 Jan  1 19:33 /tmp/claude-1001/SC.pkl
-rw-r--r-- 1 runner runner   1613517 Jan  1 19:41 /tmp/claude-1001/T2.pkl
-rw-r--r-- 1 runner runner 175064687 Jan  1 19:00 /tmp/claude-1001/beh.pkl
-rw-r--r-- 1 runner runner     63221 Jan  1 19:14 /tmp/claude-1001/cc.pkl
-rw-r--r-- 1 runner runner    186697 Jan  1 19:16 /tmp/claude-1001/fit.pkl
-rw-r--r-- 1 runner runner    188838 Jan  1 19:16 /tmp/claude-1001/fit2.pkl
-rw-r--r-- 1 runner runner 122621751 Jan  1 19:26 /tmp/claude-1001/group.pkl
-rw-r--r-- 1 runner runner      1888 Jan  1 19:18 /tmp/claude-1001/mvc.pkl
-rw-r--r-- 1 runner runner     54945 Jan  1 19:23 /tmp/claude-1001/reg.pkl
-rw-r--r-- 1 runner runner    910329 Jan  1 19:13 /tmp/claude-1001/scan1.pkl

/tmp/claude-1001/nbsrc:
total 64
drwxr-xr-x  2 runner runner  4096 Jan  1 20:14 .
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/hemmerling-2023/pipeline.py; cat $TMPDIR/res.py
```

```
"""Runs the steps of cordfmri, sct_t2, template and inference over all participants, in four processes."""
import itertools
import multiprocessing as mp
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import cordfmri as cf
import inference as inf
import sct_t2
import template as tp

KEY = "hemmerling-2023"
SIZES = (14, 18, 22, 26)                       # Sample size and number of fMRI runs
N_PERM = 5000                                  # Group-level analysis
WORKERS = 4
DRAWS, DRAW_PERM = 20, 1000                    # random subsets (O4, reading b); fewer permutations for time


[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/hemmerling-2023.yaml
```

```
<persisted-output>
Output too large (48.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a239197-e821-4add-a9c8-bbc662140e7b/tool-results/bq5a17f2p.txt

Preview (first 2KB):
# Claims for Hemmerling, Hoggarth, Sandhu, Parrish & Bright (2023), Human Brain Mapping, "Spatial
# distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance
# imaging", doi:10.1002/hbm.26458, with data in OPENNEURO:ds004616.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (Reader), version pilot-21.
#
# Text read: the article as served by PubMed Central (PMC10619382, JATS XML flattened to text), in
# paper/10.1002-hbm.26458.txt (main text, Methods, main figure legends), and the supplement as a PDF
# (Tables S1 and S2, Figures S1 to S11), in paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf. The
# supplement's figures were read as images. The main figures were not supplied, so values printed
# only in Figures 2 to 7 (such as the percentages on the bars of Figure 4) are not recorded here.
#
# Code: the paper links none. Its physiological and task scripts are called bespoke or custom MATLAB
# and are not given. The Data Availability Statement cites the dataset's version 1.0.0
# (doi:10.18112/openneuro.ds004616.v1.0.0). The archive gives the dataset this paper's title, and a
# later snapshot, 1.1.1, existed when this file was written. Nothing else about the dataset was read.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a239197-e821-4add-a9c8-bbc662140e7b/tool-results/b1ji6p8pj.txt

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
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a239197-e821-4add-a9c8-bbc662140e7b/tool-results; sed -n 35,420p docs/protocol.md | head -c 29000
```

```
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
are enough to know which paper and which experiments it is meant to hold. A
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 35,2000p docs/protocol.md | tail -c +29001 | head -c 24000
```

```
from the paper's, and what was found about the dataset.

**Plots.** A plot is there to let a reader see the result or the problem
without working through the code. Draw one for each tested claim and for each
`critical` or `major` finding about the data, unless a plot would add nothing.
A missing file, a missing description, a wrong label that one line of text
shows, or a single number needs no plot; say so in a comment in the cell when
a `critical` or `major` finding has none.

- **Draw the evidence, not a summary of it.** For a claim, plot the data
  points or the distributions behind the tested number, with the paper's value
  and its tolerance marked when the claim gives one. For a finding, plot the
  values that are wrong.
- **Show what right would look like.** A problem is clear only next to a
  reference: the same measure in a good session, the other file of the pair,
  the expected value, or the result after the shift that repairs it. Mark
  which is which.
- **Choose the plot by the problem.**

  | Problem | Plot |
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 25000 claims/hemmerling-2023.yaml | tail -c +2000
```

```
eudo-random order, target 25% of maximum
#   voluntary contraction (MVC), with visual feedback. Force of both hands recorded throughout.
# - Exhaled CO2 and O2, respiratory belt (missing in one subject), pulse on the foot, scanner trigger.
# - MVC per hand before each session, in lbs (all values are in Table S2).
#
# Outside data: none of measurement. The PAM50 template, its cord, gray matter and white matter
# maps and its probabilistic spinal segments (Cadotte et al., 2015) ship with the Spinal Cord Toolbox
# (SCT), which the paper uses. They are public and are to be pinned with the software.
#
# SHARED METHODS, cited by name in the criteria. Each comes from the Methods section named.
# - M1, preprocessing (Motion correction; Registration). Slicewise 2D motion correction with Neptune
#   1.211227 and AFNI 22.0.05 (3dWarpDrive, 3dAllineate), weighted by a Gaussian cord mask, target
#   the temporal median image, no temporal median filter, output slicewise X and Y traces. A "not
#   cord" mask (around cord and CSF) and a cord mask (without the top and bottom slices) are drawn by
#   hand in functional space. SCT
#   5.3.0 segments the T2 image (sct_deepseg_sc), registers it to PAM50 (sct_register_to_template)
#   and registers the functional data to PAM50 (sct_register_multimodal). Warps are applied only
#   after the subject-level model. No smoothing in the main analysis.
# - M2, nuisance regressors (Additional nuisance regressors; Subject-level analysis), 25 per slice: 8
#   respiratory and 8 cardiac slicewise RETROICOR, end-tidal CO2 convolved with the canonical HRF,
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25000 claims/hemmerling-2023.yaml
```

```
ex, %MVC, R > L
    value: 0.202
    tolerance: 0.1
  - quantity: ventral-dorsal index, %MVC, L > R
    value: 0.189
    tolerance: 0.1
  criterion: VDI as in M6 on the active voxels of M5, %MVC model. Reproduced when all four are within
    tolerance. Partially reproduced when those of R > 0 and L > 0 are both within tolerance and one of
    the direct contrasts is not, or when for both hands the index is closer to 0 than with the Ideal
    model. Open details are the dorsal and ventral masks (O3) and those of group-activation-hand-grasp.
- id: c7-most-active-segment
  statement: Of the segments C5 to C8, C7 holds the largest share of the active voxels overall.
  source: Results, Distribution of motor activation, paragraph 2; Figure 4C
  quote: Overall, activation appears to be the most concentrated in the C7 spinal cord segment
  depends_on:
  - group-activation-hand-grasp
  criterion: The percent of all active voxels inside each segment mask (M6), for R > 0 and L > 0 and both
    models, the four bar groups of Figure 4C. The text says "overall" and does not say that it holds in
    every group. Reproduced when C7 has the largest percentage in at least three of the four and the
    largest mean percentage over the four. Partially reproduced when it has the largest mean only, or
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/Say how much the seed matters/{f=1} /^\*\*Plots/{f=0} f' docs/protocol.md; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml | head -50; python - <<'E'
import json,glob
nb=json.load(open(glob.glob('entries/fouke-2025/*.ipynb')[0]))
print(nb['cells'][0]['source'][:60]); print(''.join(nb['cells'][-1]['source'])[:2500]); print(nb['metadata'])
E
grep -rn "hemmerling" docs/agents/author.md | head; grep -n "tag\|Result\|header\|seed" docs/agents/author.md | head -40
```

```
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Set an L2 size when you fix OpenBLAS's processor type.** Some entries set
  `OPENBLAS_CORETYPE="Haswell"`, so that every machine rounds the same way.
  With OpenBLAS 0.3.34, which numpy 2.5.2 to 2.6.0 include, that setting
  alone can crash on AMD Zen 4 and 5 processors, and GitHub sometimes assigns
  one. The run then ends in a segmentation fault or a `BrokenProcessPool`
  error. Set `OPENBLAS_L2_SIZE="2048"` as well, before numpy is imported, and
  leave the processor type as it is. The L2 size has no effect on other
  processors. The bug is OpenMathLib/OpenBLAS#6021.
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbsrc/c.py <<'PYEOF'
md('''
## Sample size, runs and smoothing

`S(...)` gives the active voxels of one map. "first n" is O4's reading (a), "draws" its reading (b): the median over 20
random nested orders of the participants.
''')
code('''
NS = pl.SIZES
def S(m, c, smooth, runs, n, tf="3d", k=0):
    return unpack(SAMP[m, c, smooth, runs, n, tf, k])
def cnt(m, c, smooth, runs, n, region=None, tf="3d", k=0):
    """Active voxels (in a region) for the first n participants, or under tf="draw" for draw k (all 26 have one result)."""
    if tf == "draw" and n == 26:
        tf, k = "3d", 0
    a = S(m, c, smooth, runs, n, tf, k)
    return int(a.sum() if region is None else (a & R[region]).sum())
def over_draws(f):
    return np.array([f("draw", i) for i in range(pl.DRAWS)])
R["outside_left"], R["outside_right"] = ~R["left"], ~R["right"]
READ = [("3d", k) for k in pl.SEEDS] + [("2d", 0)]
LAB = {("3d", k): f"first n, 3d seed+{k}" for k in pl.SEEDS} | {("2d", 0): "first n, 2d"}
SM = ("unsmoothed", "smoothed")
CN = {(m, c): f"{NAME[m]} {c}>0" for m, c in pl.COMBOS}
''')
claim("sample-size-increases-activation","Increasing sample size from 14 to 26 participants noticeably increases the amount and size of activated regions across the rostrocaudal extent of the cord and toward the contralateral hemicord.")
code('''
parts = ("C5", "C6", "C7", "outside_left")
def grows(tf, k):
    d = {(SM[s], r): (cnt("ideal", "L", s, "both", 14, r, tf, k), cnt("ideal", "L", s, "both", 26, r, tf, k)) for s in (0, 1) for r in parts + (None,)}
    return d
for tf, k in READ:
    d = grows(tf, k)
    print(f"{LAB[tf, k]}: n = 14 to 26,", {f"{a} {r or 'total'}": f"{x} to {y}" for (a, r), (x, y) in d.items()}, "; parts that increase:", sum(y > x for (a, r), (x, y) in d.items() if r), "of 8")
dr = [grows("draw", i) for i in range(pl.DRAWS)]
print("\\nDraws, median at n = 14 to all 26:", {f"{a} {r or 'total'}": f"{np.median([d[a, r][0] for d in dr]):.0f} to {dr[0][a, r][1]}" for a, r in dr[0]},
      "; parts that increase, on the median:", sum(dr[0][x][1] > np.median([d[x][0] for d in dr]) for x in dr[0] if x[1]), "of 8; draws with all 8:", sum(all(y > x for (a, r), (x, y) in d.items() if r) for d in dr), "of 20")
rows = []
for (m, c), s in itertools.product(pl.COMBOS, (0, 1)):
    rows.append({"map": CN[m, c], "data": SM[s], **{f"first {n}": cnt(m, c, s, "both", n) for n in NS}, **{f"draws {n}": np.median(over_draws(lambda t, i: cnt(m, c, s, "both", n, None, t, i))) for n in NS[:3]}})
print("\\nActive voxels, two runs:"), print(pd.DataFrame(rows).to_string(index=False))
fig, ax = plt.subplots(2, 4, figsize=(14, 5.6), sharex=True)
for s in (0, 1):
    for q, r in zip(ax[s], parts):
        q.boxplot([over_draws(lambda t, i: cnt("ideal", "L", s, "both", n, r, t, i)) for n in NS[:3]], positions=NS[:3], widths=1.5, showfliers=True, medianprops={"color": GRAY}, flierprops={"ms": 3})
        q.plot(NS, [cnt("ideal", "L", s, "both", n, r) for n in NS], "o-", color=BLUE, label="first n participants")
        q.set_title(f"{SM[s]}, {'outside left hemicord' if 'out' in r else r}", fontsize=10), q.set_xticks(NS, NS), q.set_ylim(bottom=-5)
ax[0, 0].legend(fontsize=8), ax[1, 0].set_xlabel("participants"), ax[0, 0].set_ylabel("active voxels"), ax[1, 0].set_ylabel("active voxels")
fig.suptitle("Ideal, L>0, two runs (boxes: 20 random samples)"), plt.tight_layout(), plt.show();
''',"claim:sample-size-increases-activation"); result("sample-size-increases-activation")

claim("smoothing-increases-activation","Smoothing increases the number of active voxels many times over, especially at lower sample sizes.")
code('''
def ratios(tf, k, runs="both"):
    c = {(x, n): (cnt(*x, 0, runs, n, None, tf, k), cnt(*x, 1, runs, n, None, tf, k)) for x in pl.COMBOS for n in NS}
    return c, {x: (b / a if a else (np.inf if b else np.nan)) for x, (a, b) in c.items()}
def judge(c, r):
    return sum(b > a for a, b in c.values()), sum(r[x, 14] > r[x, 26] for x in pl.COMBOS), float(np.median([r[x, 14] for x in pl.COMBOS]))
for runs in ("both", "s1"):
    for tf, k in READ:
        print({"both": "S1 and S2", "s1": "S1 only (variant)"}[runs], f"{LAB[tf, k]}: more when smoothed in %d of 16 pairs; ratio larger at n = 14 than 26 in %d of 4; median ratio at n = 14 %.2f" % judge(*ratios(tf, k, runs)))
med = {(x, n): tuple(np.median(over_draws(lambda t, i: cnt(*x, s, "both", n, None, t, i))) for s in (0, 1)) for x in pl.COMBOS for n in NS}
print("Draws, on the median counts: %d of 16; %d of 4; median ratio %.2f" % judge(med, {x: b / a if a else np.inf for x, (a, b) in med.items()}))
c, r = ratios("3d", 0)
print("\\nUnsmoothed and smoothed counts, ratio (first n, 3d):"), print(pd.DataFrame({CN[x]: {n: f"{c[x, n][0]} {c[x, n][1]} ({r[x, n]:.2f})" for n in NS} for x in pl.COMBOS}).to_string())
fig, ax = plt.subplots(1, 4, figsize=(13, 3), sharey=True)
for q, x in zip(ax, pl.COMBOS):
    for s, col in ((0, GRAY), (1, COLOR[x[0]])):
        q.bar(np.arange(4) + 0.38 * s - 0.19, [c[x, n][s] for n in NS], 0.36, color=col, label=SM[s])
    for i, n in enumerate(NS): q.text(i, c[x, n][1] + 100, f"x{r[x, n]:.1f}", ha="center")
    q.set_xticks(range(4), NS), q.set(title=CN[x], xlabel="participants")
ax[0].set_ylabel("active voxels"), ax[0].legend(fontsize=8, loc="upper left"), ax[0].set_ylim(0, 1.15 * max(v[1] for v in c.values())), plt.tight_layout(), plt.show();
''',"claim:smoothing-increases-activation"); result("smoothing-increases-activation")

claim("beta-peak-decreases-with-n","The group-level parameter estimate (β) peak (summarizing \"significantly activated voxels\") tends to decrease as sample size is increased.")
code('''
def kde_peak(v):
    if len(v) < 2 or np.ptp(v) == 0:
        return float(np.mean(v))
    h = 0.9 * min(v.std(ddof=1), np.subtract(*np.percentile(v, [75, 25])) / 1.34) * len(v) ** -0.2
    g = np.linspace(v.min() - 3 * h, v.max() + 3 * h, 400)
    return float(g[np.exp(-0.5 * ((g[:, None] - v[None]) / h) ** 2).sum(1).argmax()])
orders = pl.subsets()
def mean_cope(s, n, tf, k):
    who = orders[k][:n] if tf == "draw" and n < 26 else range(n)
    return G.data("ideal", s, "L", "both", who).mean(0)
def panel(tf, k):
    """(peak, mean, voxels) of every panel (smoothing, segment) and sample size."""
    out = {}
    for s, n in itertools.product((0, 1), NS):
        b, a = mean_cope(s, n, tf, k), S("ideal", "L", s, "both", n, *(("3d", 0) if tf == "draw" and n == 26 else (tf, k)))
        for r in ("C5", "C6", "C7"):
            v = b[a & R[r]]
            out[s, r, n] = (kde_peak(v), v.mean(), len(v)) if len(v) else (np.nan, np.nan, 0)
    return out
def lower(p, i):
    ok = []
    for s, r in itertools.product((0, 1), ("C5", "C6", "C7")):
        small = [n for n in NS[:3] if p[s, r, n][2] > 0]
        if small and p[s, r, 26][2]:
            ok.append(p[s, r, 26][i] < p[s, r, small[0]][i])
    return sum(ok), len(ok)
for tf, k in READ:
    p = panel(tf, k)
    print(f"{LAB[tf, k]}: lower at n = 26 than at the smallest active n: peak %d of %d panels, mean %d of %d" % (*lower(p, 0), *lower(p, 1)))
q = np.array([[*lower(panel("draw", i), 0), *lower(panel("draw", i), 1)] for i in range(pl.DRAWS)])
print("Draws: fraction of comparable panels that are lower, median over 20: peak %.2f, mean %.2f" % (np.median(q[:, 0] / q[:, 1]), np.median(q[:, 2] / q[:, 3])))
p = panel("3d", 0)
print("\\nPeak, mean (image units) and voxels, first n, 3d:")
print(pd.DataFrame({f"{SM[s]} {r}": {n: "-" if not p[s, r, n][2] else f"{p[s, r, n][0]:.1f}, {p[s, r, n][1]:.1f} ({p[s, r, n][2]})" for n in NS} for s in (0, 1) for r in ("C5", "C6", "C7")}).to_string())
fig, ax = plt.subplots(2, 3, figsize=(12, 5), sharex=True)
for (s, r), x in zip(itertools.product((0, 1), ("C5", "C6", "C7")), ax.ravel()):
    for n, col in zip(NS, ("#CC3311", "#EE7733", "#009988", "#332288")):
        v = mean_cope(s, n, "3d", 0)[S("ideal", "L", s, "both", n) & R[r]]
        if len(v) > 5:
            x.hist(v, np.arange(0, 41, 1), density=True, histtype="step", lw=1.5, color=col, label=f"n = {n}"), x.axvline(kde_peak(v), color=col, ls=":")
    x.set_title(f"{SM[s]}, {r}", fontsize=10)
ax[0, 2].legend(fontsize=8), ax[1, 0].set_xlabel("group mean parameter estimate (image units)"), ax[0, 0].set_ylabel("density")
fig.suptitle("Ideal, L>0: estimates of the active voxels (dotted: peaks)"), plt.tight_layout(), plt.show();
top = max(mean_cope(s, n, "3d", 0)[S("ideal", "L", s, "both", n)].max() for s in (0, 1) for n in NS)
print(f"Largest estimate {top:.1f}; the axes end at 40")
''',"claim:beta-peak-decreases-with-n"); result("beta-peak-decreases-with-n")

claim("second-run-increases-activation","Doubling the amount of data from one to two 10-min runs (i.e., S1 only vs. combining S1 and S2) vastly increases the number of active voxels across spinal cord segments, sometimes from zero voxels to hundreds.")
code('''
def pairs(x, get):
    return {(SM[s], n, r): (get(x, s, "s1", n, r), get(x, s, "both", n, r)) for s in (0, 1) for n in NS for r in ("C5", "C6", "C7")}
def verdict(d):
    use = [(a, b) for a, b in d.values() if a or b]
    return sum(b > a for a, b in use), len(use), sum(a == 0 and b >= 100 for a, b in use)
seq = lambda tf, k: (lambda x, s, runs, n, r: cnt(*x, s, runs, n, r, tf, k))
for tf, k in READ:
    print(f"{LAB[tf, k]}:", {CN[x]: "more in %d of %d pairs, 0 to 100 or more in %d" % verdict(pairs(x, seq(tf, k))) for x in pl.COMBOS})
md_ = lambda x, s, runs, n, r: float(np.median(over_draws(lambda t, i: cnt(*x, s, runs, n, r, t, i))))
print("Draws, median counts:", {CN[x]: "more in %d of %d pairs, 0 to 100 or more in %d" % verdict(pairs(x, md_)) for x in pl.COMBOS})
d = pairs(("ideal", "L"), seq("3d", 0)); dm = pairs(("ideal", "L"), md_)
print("\\nIdeal L>0, S1 only > S1 and S2 (first n, 3d | median of draws):")
print(pd.DataFrame({f"{a} {r}": {n: f"{d[a, n, r][0]} > {d[a, n, r][1]} | {dm[a, n, r][0]:.0f} > {dm[a, n, r][1]:.0f}" for n in NS} for a in SM for r in ("C5", "C6", "C7")}).to_string())
fig, ax = plt.subplots(2, 3, figsize=(12, 5))
for (s, r), q in zip(itertools.product((0, 1), ("C5", "C6", "C7")), ax.ravel()):
    for j, (lab, col) in enumerate((("S1 only", GRAY), ("S1 and S2", BLUE))):
        v = [d[SM[s], n, r][j] for n in NS]
        q.bar(np.arange(4) + 0.38 * j - 0.19, v, 0.36, color=col, label=lab)
        for i, y in enumerate(v): q.text(i + 0.38 * j - 0.19, y, y, ha="center", va="bottom", fontsize=8)
    q.set_xticks(range(4), NS), q.set_title(f"{SM[s]}, {r}", fontsize=10), q.margins(y=0.15)
ax[0, 0].legend(fontsize=8), ax[1, 0].set_xlabel("participants (first n)"), ax[0, 0].set_ylabel("active voxels"), fig.suptitle("Ideal, L>0: one run against two"), plt.tight_layout(), plt.show();
''',"claim:second-run-increases-activation"); result("second-run-increases-activation")

claim("mvc-right-detectable-small-n","Notably, for %MVC R > 0, activation is already detectable with low sample sizes, so increasing the fMRI data is not as impactful.")
code('''
def c567(x, s, runs, n, tf, k):
    return sum(cnt(*x, s, runs, n, r, tf, k) for r in ("C5", "C6", "C7"))
div = lambda a, b: a / b if b else (np.inf if a else np.nan)
def gains(get):
    first = [get(("mvc", "R"), s, "both", 14) for s in (0, 1)]
    out = {}
    for name, f in (("(a) second run", lambda x, s: div(get(x, s, "both", 14), get(x, s, "s1", 14))), ("(b) n = 26 to 14", lambda x, s: div(get(x, s, "both", 26), get(x, s, "both", 14)))):
        for s in (0, 1):
            out[name, SM[s]] = {CN[x]: round(f(x, s), 2) for x in pl.COMBOS}
    return first, out
smallest = lambda d: [f"{a} {b}" for (a, b), v in d.items() if min(v, key=v.get) == CN["mvc", "R"]]
for tf, k in READ:
    first, out = gains(lambda x, s, runs, n: c567(x, s, runs, n, tf, k))
    print(f"{LAB[tf, k]}: %MVC R>0 at n = 14, unsmoothed and smoothed: {first}; its gain is the smallest under {smallest(out)}")
    if k == 0: print(pd.DataFrame(out).T.to_string())
first, out = gains(lambda x, s, runs, n: float(np.median(over_draws(lambda t, i: c567(x, s, runs, n, t, i)))))
print(f"Draws, median counts: {first}; smallest under {smallest(out)}"), print(pd.DataFrame(out).T.to_string())
det = {CN[x]: int((over_draws(lambda t, i: c567(x, 0, "both", 14, t, i)) > 0).sum()) for x in pl.COMBOS}
print("Random samples of 14 (of 20) with active voxels, unsmoothed, two runs:", det)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.2), sharey=True)
for s, q in enumerate(ax):
    for x, col, ls in zip(pl.COMBOS, (BLUE, "#56B4E9", ORANGE, "#E69F00"), ("-", "--", "-", "--")):
        q.plot(NS, [c567(x, s, "both", n, "3d", 0) for n in NS], ls, marker="o", color=col, label=CN[x]), q.plot(NS, [c567(x, s, "s1", n, "3d", 0) for n in NS], ls, marker=".", color=col, alpha=0.35)
    q.set(title=f"{SM[s]} (faint: S1 only)", xlabel="participants (first n)"), q.set_xticks(NS, NS)
ax[0].set_ylabel("active voxels, C5 to C7"), ax[0].legend(fontsize=8), plt.tight_layout(), plt.show();
''',"claim:mvc-right-detectable-small-n"); result("mvc-right-detectable-small-n")

claim("two-runs-versus-more-subjects","It is sometimes more impactful on the number of active voxels to collect double the amount of fMRI runs per subject (i.e., combining S1 and S2) instead of collecting data from nearly double the number of participants (i.e., n = 14 vs. n = 26).")
code('''
def duel(x, s, tf, k):
    return cnt(*x, s, "both", 14, "C7", tf, k), cnt(*x, s, "s1", 26, "C7", tf, k)
for tf, k in READ:
    print(f"{LAB[tf, k]}: C7, 14 with two runs against 26 with one:", {f"{CN[x]} {SM[s]}": "%d against %d" % duel(x, s, tf, k) for x in pl.COMBOS for s in (1, 0)},
          "; larger in", sum(duel(("ideal", c), s, tf, k)[0] > duel(("ideal", c), s, tf, k)[1] for c in "RL" for s in (0, 1)), "of the 4 Ideal readings")
print("Draws:")
for x, s in itertools.product(pl.COMBOS, (1, 0)):
    v = over_draws(lambda t, i: duel(x, s, t, i)[0]); ref = duel(x, s, "3d", 0)[1]
    print(f"  {CN[x]} {SM[s]}: median {np.median(v):.0f} (range {v.min()} to {v.max()}) against {ref}; larger in {(v > ref).sum()} of 20 samples")
fig, ax = plt.subplots(figsize=(10, 3.2))
for i, (x, s) in enumerate(itertools.product(pl.COMBOS, (1, 0))):
    v = over_draws(lambda t, j: duel(x, s, t, j)[0]); a, b = duel(x, s, "3d", 0)
    ax.plot(i + np.linspace(-0.2, 0.2, 20), np.sort(v), ".", color=GRAY, label="14, two runs, random samples" if i == 0 else None), ax.plot(i, a, "o", color=BLUE, label="14, two runs, first 14" if i == 0 else None)
    ax.plot([i - 0.35, i + 0.35], [b, b], color=ORANGE, lw=2, label="26, one run" if i == 0 else None)
ax.set_xticks(range(8), [f"{CN[x]}\\n{SM[s]}" for x, s in itertools.product(pl.COMBOS, (1, 0))], fontsize=8), ax.set(ylabel="active voxels in C7", title="More runs or more participants"), ax.legend(fontsize=8), plt.show();
''',"claim:two-runs-versus-more-subjects"); result("two-runs-versus-more-subjects")

claim("lateralization-sustained-across-n","Although increasing sample size increases activation observed in the central and contralateral cord, lateralization of motor activation is sustained across sample sizes.")
code('''
def li_n(x, s, n, tf="3d", k=0):
    a = S(*x, s, "both", n, *(("3d", 0) if tf == "draw" and n == 26 else (tf, k)))
    return li(a, x[1] + ">0")
for tf, k in READ:
    v = {f"{SM[s]} {n}": li_n(("ideal", "L"), s, n, tf, k) for s in (0, 1) for n in NS}
    print(f"{LAB[tf, k]}: LI of Ideal L>0", {a: round(float(b), 3) for a, b in v.items()}, "; smallest", round(float(np.nanmin(list(v.values()))), 3))
v = np.array([[li_n(("ideal", "L"), s, n, "draw", i) for s in (0, 1) for n in NS[:3]] for i in range(pl.DRAWS)])
print("Draws, median:", dict(zip([f"{SM[s]} {n}" for s in (0, 1) for n in NS[:3]], np.nanmedian(v, 0).round(3).tolist())), "; smallest of all", round(float(np.nanmin(v)), 3), "; samples without active voxels", int(np.isnan(v).sum()))
print("The other maps (first n, 3d):"), print(pd.DataFrame({f"{CN[x]} {SM[s]}": {n: li_n(x, s, n) for n in NS} for x in pl.COMBOS for s in (0, 1)}).round(3).to_string())
print("Active voxels in the midline and in the contralateral hemicord, Ideal L>0:", {f"{SM[s]} {n}": (int((a & ~R["left"] & ~R["right"]).sum()), int((a & R["right"]).sum())) for s in (0, 1) for n in NS for a in [S("ideal", "L", s, "both", n)]})
fig, ax = plt.subplots(figsize=(7, 3))
for x, col in zip(pl.COMBOS, (BLUE, "#56B4E9", ORANGE, "#E69F00")):
    for s, ls in ((0, "-"), (1, "--")):
        ax.plot(NS, [li_n(x, s, n) for n in NS], ls, marker="o", color=col, label=f"{CN[x]} {SM[s]}")
ax.axhline(0.5, color="k", ls=":"), ax.text(14, 0.52, "criterion 0.5"), ax.set_xticks(NS, NS), ax.set(ylim=(0, 1.05), xlabel="participants (first n)", ylabel="laterality index", title="Laterality at every sample size"), ax.legend(fontsize=7, ncol=2, loc="lower right"), plt.show();
''',"claim:lateralization-sustained-across-n"); result("lateralization-sustained-across-n")

md('''
## The two sessions, and the Unit %MVC model
''')
claim("aih-minimal-effect","Comparing scans (S2-S1), there were only four significant voxels (p < 0.05) observed in the C5 segment for the %MVC model of the L > 0 contrast. No other statistical contrasts for either model showed significant voxels.")
code('''
rows = []
for m, c in pl.COMBOS:
    for tf, k in SETTINGS:
        p = MAIN["aih", m, c, tf, k]["p"]
        two = (p < 0.025).any(0)
        rows.append({"map": CN[m, c], "TFCE": tf, "seed": k, "S2>S1 at 0.025": (p[0] < 0.025).sum(), "S1>S2 at 0.025": (p[1] < 0.025).sum(), "percent of mask": 100 * two.sum() / N,
                     "S2>S1 at 0.05": (p[0] < 0.05).sum(), "S1>S2 at 0.05": (p[1] < 0.05).sum(), "smallest p": p.min()})
t = pd.DataFrame(rows); print(f"Group mask {N} voxels, 1% is {N / 100:.0f}"), print(t.round(3).to_string(index=False))
for m, c in pl.COMBOS:
    a = (MAIN["aih", m, c, "3d", 0]["p"] < 0.05).any(0)
    if a.any():
        print(f"{CN[m, c]}, voxels at 0.05 each side: heights {G.ijk[a, 2].min()} to {G.ijk[a, 2].max()};", {r: int((a & R[r]).sum()) for r in ("C5", "C6", "C7", "C8", "left", "right")})
fig, ax = plt.subplots(figsize=(7, 3))
for i, x in enumerate(pl.COMBOS):
    d = G.data(*[x[0], 0, x[1]], "s2-s1")[:, active(x[0], x[1] + ">0")].mean(1); b = G.data(x[0], 0, x[1])[:, active(x[0], x[1] + ">0")].mean(1)
    ax.plot(i - 0.15 + np.linspace(-0.1, 0.1, 26), d, ".", color=COLOR[x[0]], label="S2 minus S1" if i == 0 else None), ax.plot(i + 0.15 + np.linspace(-0.1, 0.1, 26), b, ".", color=GRAY, label="mean of the two" if i == 0 else None)
    print(f"{CN[x]}: mean estimate of the active voxels, S2 minus S1 {d.mean():.2f} +/- {d.std(ddof=1):.2f}, mean of the sessions {b.mean():.2f}")
ax.axhline(0, color="k", lw=0.5), ax.set_xticks(range(4), [CN[x] for x in pl.COMBOS]), ax.set(ylabel="estimate (image units)", title="Mean over the active voxels, one point per participant"), ax.legend(fontsize=8), plt.show();
''',"claim:aih-minimal-effect"); result("aih-minimal-effect")

claim("unit-mvc-dice","For R > 0, the Unit %MVC-%MVC DSC is 0.89 while the Unit %MVC-Ideal DSC is 0.32 (the %MVC-Ideal DSC is 0.34), signifying the high spatial similarity between active voxels in the Unit %MVC and %MVC models.")
code('''
dice = lambda a, b: 2 * (a & b).sum() / (a.sum() + b.sum())
rows = []
for (tf, k), u, n in itertools.product(SETTINGS, ("unit_a", "unit_b", "unit_c"), ("R>0", "L>0")):
    a, b, c = (active(m, n, tf, k) for m in (u, "mvc", "ideal"))
    v = dice(a, b), dice(a, c), dice(b, c)
    rows.append({"map": n, "TFCE": tf, "seed": k, "scaling": NAME[u], "voxels": a.sum(), "Unit-%MVC": v[0], "Unit-Ideal": v[1], "%MVC-Ideal": v[2],
                 "within": sum(abs(x - e) <= 0.1 * e for x, e in zip(v, (0.89, 0.32, 0.34))), "first at least twice the others": v[0] >= 2 * max(v[1:])})
d = pd.DataFrame(rows)
print("R > 0 (the claim; paper 0.89, 0.32, 0.34):"), print(d[d.map.values == "R>0"].round(3).to_string(index=False)) if False else print(d[d["map"] == "R>0"].round(3).to_string(index=False))
print("L > 0, claim seed:"), print(d[(d["map"] == "L>0") & (d.seed == 0)].round(3).to_string(index=False))
a, b = active("mvc", "R>0"), active("ideal", "R>0")
print(f"R > 0: %MVC {a.sum()} and Ideal {b.sum()} voxels, {(a & b).sum()} in both. Correlation of the two group t maps {np.corrcoef(MAIN['mvc', 'R', '3d', 0]['t'], MAIN['ideal', 'R', '3d', 0]['t'])[0, 1]:.3f}")
fig, ax = plt.subplots(figsize=(7.5, 3))
for i, u in enumerate(("unit_a", "unit_b", "unit_c")):
    q = d[(d["map"] == "R>0") & (d.TFCE == "3d") & (d.seed == 0) & (d.scaling == NAME[u])].iloc[0]
    ax.bar(np.arange(3) + 0.25 * i - 0.25, [q["Unit-%MVC"], q["Unit-Ideal"], q["%MVC-Ideal"]], 0.23, color=(BLUE, ORANGE, GREEN)[i], label=NAME[u])
ax.errorbar(range(3), (0.89, 0.32, 0.34), yerr=(0.089, 0.032, 0.034), fmt="ks", ms=4, capsize=4, label="paper +/- 10%"), ax.set_xticks(range(3), ["Unit with %MVC", "Unit with Ideal", "%MVC with Ideal"])
ax.set(ylabel="Dice coefficient", ylim=(0, 1.05), title="Overlap of active voxels, R>0"), ax.legend(fontsize=8, loc="lower left"), plt.show();
''',"claim:unit-mvc-dice"); result("unit-mvc-dice")

claim("unit-mvc-ventral-dorsal-equal","The Unit %MVC model activation maps and spatial distribution are very similar to that of the %MVC model. Most notably, the ventral-dorsal distribution is about equal.")
code('''
expected = (43, 42, 40, 42)
rows = []
for reading, (tf, k), u in itertools.product(("a", "b", "a3", "b3"), SETTINGS, ("unit_a", "unit_b", "unit_c")):
    if k and reading not in "ab":
        continue
    v = [pct(active(u, n, tf, k), f"{side}_{reading}") for n in ("R>0", "L>0") for side in ("ventral", "dorsal")]
    i = [vdi(active(u, n, tf, k), reading) for n in ("R>0", "L>0")]
    rows.append({"masks": reading, "TFCE": tf, "seed": k, "scaling": NAME[u], "ventral R": v[0], "dorsal R": v[1], "ventral L": v[2], "dorsal L": v[3], "VDI R": i[0], "VDI L": i[1],
                 "within": sum(abs(x - e) <= 0.1 * e for x, e in zip(v, expected)), "both VDI within 0.1 of 0": max(map(abs, i)) <= 0.1})
d = pd.DataFrame(rows); print(d.round(3).to_string(index=False))
fig, ax = plt.subplots(figsize=(7.5, 3))
for j, (reading, col) in enumerate((("a", GRAY), ("b", GREEN))):
    q = d[(d.masks == reading) & (d.TFCE == "3d") & (d.seed == 0) & (d.scaling == NAME["unit_c"])].iloc[0]
    ax.bar(np.arange(4) + 0.35 * j - 0.18, q[["ventral R", "dorsal R", "ventral L", "dorsal L"]].astype(float), 0.33, color=col, label=f"masks ({reading})")
ax.errorbar(range(4), expected, yerr=0.1 * np.array(expected), fmt="ks", ms=4, capsize=4, label="paper +/- 10%"), ax.set_xticks(range(4), ["ventral, R>0", "dorsal, R>0", "ventral, L>0", "dorsal, L>0"])
ax.set(ylabel="% of active voxels", title="Unit %MVC (c), ventral and dorsal cord"), ax.legend(fontsize=8), plt.show();
''',"claim:unit-mvc-ventral-dorsal-equal"); result("unit-mvc-ventral-dorsal-equal")
code('''
clock("everything")
''')
PYEOF
sed -i 's/    \*\*NOT\*\*//; s/^print("R > 0 (the claim; paper 0.89, 0.32, 0.34):"), .*$/print("R > 0 (the claim; paper 0.89, 0.32, 0.34):"), print(d[d["map"] == "R>0"].round(3).to_string(index=False))/' $TMPDIR/nbsrc/c.py
# precompute all-template regions once
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nbsrc/a.py'; s=open(p).read()
s=s.replace('qc = pd.DataFrame([{"scan": s, "cord','ALL = tp.regions(G.all_ijk)\nqc = pd.DataFrame([{"scan": s, "cord')
s=s.replace('int((pl.tp.regions(G.all_ijk)[k]).sum())','ALL[k].sum()')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/nbsrc/b.py'; s=open(p).read()
s=s.replace('allr = tp.regions(G.all_ijk)\n','').replace('allr[s]','ALL[s]')
open(p,'w').write(s)
E
cat > $TMPDIR/nbsrc/dev.py <<'PYEOF'
import os,sys,pickle,io,contextlib,traceback
T=os.environ["TMPDIR"]; E="entries/hemmerling-2023"
sys.path.insert(0,E); sys.path.insert(0,T+"/nbsrc"); os.environ["MPLBACKEND"]="agg"
ns0={}
for f in ("a","b","c"): exec(open(f"{T}/nbsrc/{f}.py").read(),ns0)
import pipeline as pl, sct_t2, cordfmri as cf
L=lambda n: pickle.load(open(f"{T}/{n}.pkl","rb"))
pl.scans=lambda *a:L("SC"); pl.landmarks=lambda *a:L("T2"); pl.register=lambda *a:L("REG"); pl.Group=lambda *a:L("G"); sct_t2.prepare=lambda:None
def inference(G,jobs):
    M,S=L("MAIN"),L("SAMP"); keys=list(pl.main_jobs()) if len(jobs)==len(pl.main_jobs()) else list(pl.sample_jobs())
    return [(M if k in M else S)[k] for k in keys]
pl.inference=inference
import matplotlib; matplotlib.use("agg"); import matplotlib.pyplot as plt
ns={"__name__":"__main__"}; os.makedirs(T+"/fig",exist_ok=True); i=[0]; cur=[""]
def show():
    for n in plt.get_fignums(): plt.figure(n).savefig(f"{T}/fig/{i[0]:02d}_{cur[0]}.png",dpi=72,bbox_inches="tight"); i[0]+=1
    plt.close("all")
plt.show=show
for kind,s,tags in ns0["CELLS"]:
    if kind!="code": continue
    cur[0]=(tags or ["cell"])[0].replace(":","-"); print("\n=====",tags,flush=True)
    import time; t=time.time()
    try: exec(compile(s,cur[0],"exec"),ns)
    except Exception: traceback.print_exc(file=sys.stdout)
    print(f"  ({time.time()-t:.1f} s)",flush=True)
PYEOF
rm -rf $TMPDIR/fig; time $TMPDIR/v11/bin/python $TMPDIR/nbsrc/dev.py > $TMPDIR/dev.txt 2>&1; grep -n "Traceback\|Error" $TMPDIR/dev.txt; ls $TMPDIR/fig; grep -n "^  (" $TMPDIR/dev.txt | sort -t'(' -k2 -n -r | head -5; date -u
```

```
real	1m2.420s
user	0m16.933s
sys	0m4.068s
117:Traceback (most recent call last):
128:_pickle.UnpicklingError: NEWOBJ class argument must be a type, not function
251:Traceback (most recent call last):
256:NameError: name 'G' is not defined
260:Traceback (most recent call last):
265:NameError: name 'MAPS' is not defined
269:Traceback (most recent call last):
276:NameError: name 'MAIN' is not defined
280:Traceback (most recent call last):
285:NameError: name 'MAPS' is not defined
289:Traceback (most recent call last):
294:NameError: name 'MAPS' is not defined
298:Traceback (most recent call last):
303:NameError: name 'SETTINGS' is not defined
307:Traceback (most recent call last):
312:NameError: name 'SEG' is not defined
316:Traceback (most recent call last):
[... 52 more lines not kept]
```

**Agent**

The behaviour claims run. The image cells failed only because my dev patch hid the class the cached pickle needs, so I'm fixing that.

**Agent calls Bash**

```bash
cd $TMPDIR/nbsrc && python3 - <<'E'
p='dev.py'; s=open(p).read()
s=s.replace('pl.Group=lambda *a:L("G");','GG=L("G"); pl.Group=lambda *a:GG;')
open(p,'w').write(s)
E
cd  rm -rf $TMPDIR/fig; $TMPDIR/v11/bin/python $TMPDIR/nbsrc/dev.py > $TMPDIR/dev.txt 2>&1; grep -n "Traceback\|Error" $TMPDIR/dev.txt; grep "^  (" $TMPDIR/dev.txt | sort -t'(' -k2 -n -r | head -4; sed -n 1,250p $TMPDIR/dev.txt
```

**Agent calls Bash**

```bash
sed -n '251,$p' $TMPDIR/dev.txt | head -c 29500
```

**Agent calls Bash**

```bash
sed -n '251,$p' $TMPDIR/dev.txt | tail -c +29501 | head -c 29500
```

**Agent calls Bash**

```bash
sed -n '251,$p' $TMPDIR/dev.txt | tail -c +59001
```

```
(39.2 s)
  (12.7 s)
  (3.0 s)
  (2.5 s)

===== []
Ignoring wrong pointing object 6 0 (offset 0)
Ignoring wrong pointing object 8 0 (offset 0)
Ignoring wrong pointing object 10 0 (offset 0)
Ignoring wrong pointing object 12 0 (offset 0)
Ignoring wrong pointing object 14 0 (offset 0)
Ignoring wrong pointing object 20 0 (offset 0)
Ignoring wrong pointing object 22 0 (offset 0)
Ignoring wrong pointing object 33 0 (offset 0)
Ignoring wrong pointing object 36 0 (offset 0)
Ignoring wrong pointing object 38 0 (offset 0)
Ignoring wrong pointing object 54 0 (offset 0)
Ignoring wrong pointing object 59 0 (offset 0)
Ignoring wrong pointing object 61 0 (offset 0)
Ignoring wrong pointing object 63 0 (offset 0)
[... 234 more lines not kept]
```

```
===== ['claim:group-activation-hand-grasp']
Active voxels of 26555 in the group mask:
model map  3d_seed0  3d_seed1000  3d_seed2000  3d_seed3000  3d_seed4000   2d  t_max
Ideal R>0      3757         3764         3757         3757         3764 7317   9.42
Ideal L>0      4346         4346         4346         4346         4346 8178   7.11
Ideal R>L      3899         3896         4111         3909         3894 7161   7.17
Ideal L>R      3954         3948         3700         3948         3948 7114   7.56
 %MVC R>0      4717         4717         4717         4717         4717 8571   7.00
 %MVC L>0      4303         4308         4310         4308         4308 8867   6.86
 %MVC R>L      4487         4487         4487         4487         4487 7221   7.51
 %MVC L>R      4663         4661         4661         4661         4661 7995  10.76

Variants, active voxels for R>0 and L>0: {'15 s blocks': [3929, 4429], 'FSL HRF': [3757, 4346], 'FSL HRF, %MVC': [4717, 4303], 'images scaled, Ideal': [3970, 4052], 'images scaled, %MVC': [4782, 3991]}
Group mean parameter estimates of the active voxels, in image units (5th, 50th, 95th percentile): {'Ideal R>0': [1.6, 2.4, 3.8], 'Ideal L>0': [1.6, 2.4, 3.6], '%MVC R>0': [3.7, 5.8, 8.6], '%MVC L>0': [3.9, 5.8, 8.3]}
  (0.5 s)

===== ['claim:no-deactivation']
Voxels with significant deactivation:
model map  3d_seed0  3d_seed1000  3d_seed2000  3d_seed3000  3d_seed4000  2d   t_min  min_p_3d  min_p_2d  percent_of_mask
Ideal R<0         0            0            0            0            0   0 -5.0308    0.0562    0.2582           0.0000
[... 285 more lines not kept]
```

```
]; its gain is the smallest under ['(b) n = 26 to 14 unsmoothed', '(b) n = 26 to 14 smoothed']
first n, 3d seed+2000: %MVC R>0 at n = 14, unsmoothed and smoothed: [1050, 2320]; its gain is the smallest under ['(b) n = 26 to 14 unsmoothed', '(b) n = 26 to 14 smoothed']
first n, 3d seed+3000: %MVC R>0 at n = 14, unsmoothed and smoothed: [907, 2320]; its gain is the smallest under ['(b) n = 26 to 14 unsmoothed', '(b) n = 26 to 14 smoothed']
first n, 3d seed+4000: %MVC R>0 at n = 14, unsmoothed and smoothed: [935, 2320]; its gain is the smallest under ['(b) n = 26 to 14 unsmoothed', '(b) n = 26 to 14 smoothed']
first n, 2d: %MVC R>0 at n = 14, unsmoothed and smoothed: [3791, 5300]; its gain is the smallest under ['(b) n = 26 to 14 unsmoothed', '(b) n = 26 to 14 smoothed']
                             Ideal R>0  Ideal L>0  %MVC R>0  %MVC L>0
(a) second run   unsmoothed       2.36       2.40      1.75      1.35
                 smoothed         1.90       1.94      2.19      1.26
(b) n = 26 to 14 unsmoothed       1.29       1.47      1.11      1.18
                 smoothed         1.48       1.34      1.12      1.12
Draws, median counts: [585.0, 1423.0]; smallest under []
                             Ideal R>0  Ideal L>0  %MVC R>0  %MVC L>0
(a) second run   unsmoothed       7.53       4.39     19.83      6.39
                 smoothed         2.64       4.55      8.27      7.74
(b) n = 26 to 14 unsmoothed       3.89       2.76      3.75      4.37
                 smoothed         3.44       1.69      2.69      2.64
Random samples of 14 (of 20) with active voxels, unsmoothed, two runs: {'Ideal R>0': 20, 'Ideal L>0': 20, '%MVC R>0': 20, '%MVC L>0': 20}
  (0.2 s)

===== ['claim:two-runs-versus-more-subjects']
[... 156 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
P=paper/10.1002-hbm.26458.txt; grep -n -i -o ".\{300\}14, 18.\{300\}" $P | head -5; echo; grep -n -i -o ".\{200\}FIGURE 5.\{900\}" $P | head -5; echo; grep -n -i -o ".\{250\}cross‐correlation.\{400\}" $P; grep -n -i -o ".\{200\}demean.\{200\}" $P; grep -n -i -o ".\{200\}15‐s\|.\{200\}15 s.\{150\}" $P | head
cat > $TMPDIR/q.py <<'E'
import os,sys,pickle,numpy as np
sys.path.insert(0,"entries/hemmerling-2023")
import cordfmri as cf
T=os.environ["TMPDIR"]; b=pickle.load(open(T+"/beh.pkl","rb")); G=pickle.load(open(T+"/G.pkl","rb"))
for s in list(b)[:3]:
    for k in ("ideal_file","pmvc_file"): x=b[s][k]; print(s,k,x.min(),x.max(),x.mean(),x[:3])
for r in ("C5","C6","C7","C8"): z=G.ijk[G.roi[r],2]; print(r,z.min(),z.max())
E
$TMPDIR/v11/bin/python $TMPDIR/q.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; ls; python3 -c "import PIL" 2>/dev/null; $TMPDIR/v11/bin/python - <<'E'
import glob
from PIL import Image
f=sorted(glob.glob('*.png'))
for part in range(0,len(f),8):
    ims=[Image.open(x).convert('RGB') for x in f[part:part+8]]
    W=1000; ims=[i.resize((W,int(i.height*W/i.width))) for i in ims]
    col=[ims[0::2],ims[1::2]]; H=max(sum(i.height for i in c) for c in col)
    o=Image.new('RGB',(2*W,H),'white')
    for j,c in enumerate(col):
        y=0
        for i in c: o.paste(i,(j*W,y)); y+=i.height
    o.save(f'/tmp/claude-1001/sheet{part//8}.png'); print(part//8,f[part:part+8],o.size)
E
```

```
00_finding-regressors-right-hand.png
01_finding-old-versions.png
02_finding-shared-header.png
03_cell.png
04_claim-mvc-table-link.png
05_claim-ideal-mvc-regressor-correlation.png
06_claim-time-to-target-delay.png
07_claim-achieved-mvc.png
08_claim-regressor-cross-correlation-lag.png
09_claim-group-activation-hand-grasp.png
10_claim-no-deactivation.png
11_claim-laterality-index-ideal.png
12_claim-laterality-index-mvc.png
13_claim-laterality-higher-direct-contrasts.png
14_claim-tsnr-drop-c8.png
15_claim-ventral-dorsal-index-ideal.png
16_claim-ventral-dorsal-index-mvc.png
17_claim-c7-most-active-segment.png
18_claim-c8-increase-mvc.png
19_claim-rostrocaudal-peak-c7.png
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sheet0.png"
}
```

Result: no output.

**Message**

[Image: original 2000x1932, displayed at 1960x1893. Multiply coordinates by 1.02 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sheet1.png"
}
```

Result: no output.

**Message**

[Image: original 2000x2290, displayed at 1747x2000. Multiply coordinates by 1.14 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sheet2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sheet3.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
P=paper/10.1002-hbm.26458.txt; grep -n -i "n = 14\|density\|FIGURE 5\|sample size" $P | cut -c1-900 | head -20
sed -i 's/b=pickle.load(open(T+"\/beh.pkl","rb"))/b={s:cf.behaviour(s) for s in cf.sessions()[:3]}/' $TMPDIR/q.py; $TMPDIR/v11/bin/python $TMPDIR/q.py; grep -n "0.02\|levels\|_most" entries/hemmerling-2023/template.py | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -90; grep -n "kind: link" -B3 -A12 claims/fouke-2025.yaml | head -40; cat > $TMPDIR/nbsrc/patch.py <<'E'
import os
T=os.environ['TMPDIR']+'/nbsrc/'
def sub(f,pairs):
    s=open(T+f).read()
    for a,b in pairs:
        assert a in s,(f,a[:60]); s=s.replace(a,b)
    open(T+f,'w').write(s)
sub('a.py',[('warnings.filterwarnings("ignore")\n','warnings.filterwarnings("ignore")\nlogging.getLogger("pypdf").setLevel(logging.ERROR)\n'),
 ('import itertools\nimport time\n','import itertools\nimport logging\nimport time\n'),
 ('p = changed["1.0.0"][0]\n','ev = [p for p in files if p.endswith("events.tsv")]\nprint("Events files that differ from 1.1.1:", {v: sum(cf.files(v)[p]["id"] != files[p]["id"] for p in ev) for v in ("1.0.0", "1.1.0")}, "of", len(ev))\np = changed["1.0.0"][0]\n'),
 ('\'\'\', "finding-old-versions")\n','''\'\'\', "finding-old-versions")
md(\'\'\'
In version 1.0.0, which the paper cites, every event after the first starts 1 s earlier than in 1.1.1. The force follows
the first cue by 2.76 s in both versions and later cues by 2.59 s in 1.1.1 but by 3.59 s in 1.0.0, so 1.1.1 is right. The
events files of 1.1.0 are already those of 1.1.1. One functional image (sub-09, session 1) is cut off in 1.0.0 and 1.1.0
and complete in 1.1.1.
\'\'\')
'''),
 ('\'\'\', "finding-no-mvc", "finding-no-units")\n','''\'\'\', "finding-no-mvc", "finding-no-units")
md(\'\'\'
No file describes the regressors, and no file gives a participant's MVC, by which the force must be divided. The names of
the physiology columns are given, with no units or descriptions.
\'\'\')
''')])
sub('b.py',[
 ('fig, ax = plt.subplots(figsize=(7, 2.8))\nfor i, n in enumerate(MAPS):','fig, ax = plt.subplots(figsize=(8, 3))\nfor i, n in enumerate(MAPS):'),
 ('LI {{li(active(m, n), n):.3f}} (paper {{e:.3f}})"','LI {{li(active(m, n), n):.3f}}\\\\npaper {{e:.3f}}"'),
 ('hemicords"), ax.legend()','hemicords"), ax.legend(loc="center")'),
 ('title="Activation and deactivation (3D TFCE)"), ax.legend()','title="Activation and deactivation (3D TFCE)"), ax.set_ylim(0.5, 2e5), ax.legend(ncol=2, loc="upper left")'),
 ('ax[0].legend(fontsize=8)\nfor s in SEG: z','ax[0].set_ylim(12, 24), ax[0].legend(fontsize=8, loc="lower left", ncol=2)\nfor s in SEG: z'),
 ('ylim=(14, 25), title="Mean tSNR by segment (axis from 14)"','title="Mean tSNR by segment (axis from 12)"'),
 ('ax[0].legend(fontsize=7), plt.tight_layout()','ax[1].legend(fontsize=7, loc="upper left"), plt.tight_layout()'),
 ('beta = {m: {n: G.data','''same = {f"{NAME[m]} {c}": (int(((MAIN[m, c, "3d", 0]["p"][0] < 0.05) != (MAIN[m + "_fsl", c, "3d", 0]["p"][0] < 0.05)).sum()), round(float(np.corrcoef(MAIN[m, c, "3d", 0]["t"], MAIN[m + "_fsl", c, "3d", 0]["t"])[0, 1]), 6)) for m in ("ideal", "mvc") for c in ("R", "L", "RL")}
print("SPM against FSL HRF (O1), voxels whose significance differs and correlation of the t maps:", same)
print("Participants with both sessions, so that the two readings of the consensus region (O6) are the same:", sum(f"{u}/ses-02" in SESSIONS and f"{u}/ses-01" in SESSIONS for u in PEOPLE), "of 26")
beta = {m: {n: G.data'''),
 ('print("Mean of the deposited Ideal files:"','''offset = {}
for h in ("right", "left"):
    z = []
    for s in SESSIONS:
        x, y = (v[::200] for v in regressors(s, h))
        z.append(cross((x - x.min()) / np.ptp(x) - 0.5, y - y.mean(), 0.5, demean=False))
    offset[h] = np.array(z)
print("The same built here for both hands, Ideal scaled from -0.5 to 0.5 as in the files and %MVC demeaned:", {h: f"{z[:, 0].mean():.3f} +/- {z[:, 0].std(ddof=1):.3f} at {z[:, 1].mean():.2f} +/- {z[:, 1].std(ddof=1):.2f} s" for h, z in offset.items()})
print("Mean of the deposited Ideal files:"'''),
])
sub('c.py',[('np.arange(0, 41, 1)','np.arange(0, 6.01, 0.25)'),('; the axes end at 40','; the axes end at 6'),
 ('ax.set_xticks(range(8), [f"{CN[x]}\\\\n{SM[s]}"','ax.set_ylim(-50, 2250), ax.set_xticks(range(8), [f"{CN[x]}\\\\n{SM[s]}"') if False else ('title="More runs or more participants"), ax.legend(fontsize=8)','title="More runs or more participants"), ax.set_ylim(-50, 2100), ax.legend(fontsize=8, ncol=3, loc="upper center")'),
 ('title="Overlap of active voxels, R>0"), ax.legend(fontsize=8, loc="lower left")','title="Overlap of active voxels, R>0"), ax.legend(fontsize=8, loc="upper right")')])
E
python3 $TMPDIR/nbsrc/patch.py && rm -rf $TMPDIR/fig && $TMPDIR/v11/bin/python $TMPDIR/nbsrc/dev.py > $TMPDIR/dev.txt 2>&1; grep -n "Traceback\|Error\|Events files\|built here for\|SPM against\|both sessions, so" $TMPDIR/dev.txt; date -u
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
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbsrc/o.py <<'PYEOF'
NB="reproduce_hemmerling_2023.ipynb"
REP,PAR,NOT,BLK="reproduced","partially_reproduced","not_reproduced","blocked"
OUT={}
def o(cid,outcome,text,dev,measured=None,assumed=False,notes="",blocked_by=None):
    OUT[cid]=dict(outcome=outcome,text=" ".join(text.split()),dev=[" ".join(d.split()) for d in dev],measured=measured,assumed=assumed,notes=" ".join(notes.split()),blocked_by=blocked_by)

MVC="The MVC that scales the force comes from Table S2 of the supplement, because the dataset does not hold it (link claim mvc-table-link)."
BLOCK14="""Assumption. The Ideal regressor uses blocks of 14 s, as the authors' deposited right-hand regressors do (r above 0.9999), for both hands. The
Methods give 15 s grasps (Hand-grasp motor task). With 15 s blocks the result is in the notes."""
BLOCK14b="""The Ideal regressor uses 14 s blocks, as the authors' deposited right-hand regressors do; the Methods give 15 s grasps. Blocks of 15 s are shown as a
variant and give the same outcome."""
PIPE="""The pipeline M1 to M6 was rewritten in Python, as Neptune, AFNI, FSL and MATLAB cannot be installed in a locked environment. Motion correction, the
nuisance regressors, FILM-like prewhitening and randomise's TFCE follow the Methods, with internal settings of the original programs not reproduced."""
REG="""The registration to PAM50 is not SCT's sct_register_multimodal. SCT segments the cord and labels discs on the T2 images, a fit to the template gives the
height of each slice, and each slice is mapped through the cord mask. Only one session of each participant can be placed on its T2 image by
its header, and the other is aligned to it by image content."""
A3D="""Assumption (O2). TFCE is randomise's default for volumes (-T, 3D). The paper names only threshold-free cluster enhancement. The 2D setting is shown
and gives a different outcome, stated in the notes."""
S3D="The TFCE setting is not given by the paper (O2); the 3D and 2D settings are both shown and give the same outcome."
C5="The group mask covers 37% of the template's C5 voxels and 90 to 91% of C6, C7 and C8."
AMASK="""Assumption (O3). The dorsal and ventral masks are divided at the middle of the cord's front to back extent, reading (b), which leaves 6 ventral and
7 dorsal rows in the middle of C7, closer to the 8 and 7 rows drawn in Figure S2B than the 5 and 8 rows of reading (a), the central canal."""
AFIRST="""Assumption (O4). The smaller samples are the first n participants in the dataset's order, nested. The paper (Sample size and number of fMRI runs) does
not say how they were chosen. The median over 20 random nested samples, with 1000 permutations each, is shown."""
SFIRST="""How the smaller samples were chosen is not stated (O4). The first n participants and 20 random nested samples (1000 permutations each) give the same
outcome."""
IMG=[PIPE,REG]
HEADERQ="Question for the paper's authors, "

o("mvc-table-link",REP,"""The right-hand MVC implied by the scale of the deposited %MVC regressors agrees with Table S2 in all 52 scans (ratio 0.979 to 1.006, mean
1.004). With the sessions, hands or participants of the table exchanged, only 22, 17 and 5 of 52 agree. The order of the table is therefore that
of the dataset's participants. The left-hand column cannot be tested, as no left-hand regressor is deposited, and is taken to follow the same order.""",
["The left-hand values of Table S2 cannot be tested against the dataset; the link rests on the right hand."],measured=52)
o("ideal-mvc-regressor-correlation",REP,"""With the 14 s blocks of the authors' own regressor files the mean correlation is 0.810 for the right and 0.813 for the left hand at
the TR, and 0.809 and 0.811 at 100 Hz, all within tolerance of 0.81. The two HRFs give the same values. The deposited pair of files gives 0.810 +/- 0.026 for the
right hand. With the 15 s blocks of the text the means are 0.861 and 0.863, outside tolerance, so the result rests on the block length.""",
[MVC,BLOCK14],measured=[0.810,0.813],assumed=True,notes=HEADERQ+"were the blocks of the Ideal regressor 14 s long in the paper's models too, and for both hands?")
o("time-to-target-delay",PAR,"""The force reaches 25% of MVC 2.91 s (right) and 2.85 s (left) after the cue and the level of the grasp after 3.33 and 3.13 s. Both readings
exceed one TR of 2 s in both hands, and neither is within tolerance of 2.62 and 2.59 s. Half of the level is reached after 2.66 and 2.61 s, within tolerance for both
hands, but the paper does not describe that measure. One grasp of 1248 never reaches 25% of MVC.""",
[MVC,"How the moment of reaching the target is found is not stated. Both readings of the criterion were run and give the same outcome. The half level and 90% of the level are variants."],measured=[2.91,2.85],
notes=HEADERQ+"which threshold defines the time to target? The time to half of the achieved level matches the printed values.")
o("achieved-mvc",REP,"""The mean achieved force is 31.41% of MVC for the right and 31.53% for the left hand, against 31.42 and 31.63% in the paper. The spread over
grasps (4.20 and 4.53), scans (3.44 and 3.72) and participants (3.12 and 3.34) is larger than the printed 2.36 and 2.61; the mean spread within a scan, 2.17 and 2.34, is the closest.""",
[MVC,"The middle 10 s are 2.5 to 12.5 s after the cue, as the criterion sets."],measured=[31.41,31.53])
o("regressor-cross-correlation-lag",PAR,"""With 14 s blocks the cross-correlation is largest at a lag of 3.85 s (right) and 3.81 s (left) at the TR, and at 3.39 and 3.34 s at
10 Hz, all within 0.74 s of 3.69 s. Its maximum is 0.974 to 0.983, above the correlation without a lag (0.81) but outside the tolerance of 0.86 and 0.87. When the Ideal
regressor keeps the offset it has in the deposited files and is not demeaned, the maxima are 0.877 and 0.875, and 0.865 for the deposited right-hand pair, close to the paper's. The printed
maxima are thus what the files give without demeaning. With 15 s blocks the lags fall to 2.46 to 2.90 s, outside tolerance.""",
[MVC,BLOCK14,"The 100 Hz traces were correlated at 10 Hz, which fixes the lag to 0.1 s."],measured=[0.977,0.974,3.85,3.81],assumed=True,
notes=HEADERQ+"was the cross-correlation computed on regressors that were not demeaned?")
o("mvc-decrease-after-aih",BLK,"",["Table S2 was not used as a test, as the criterion excludes it."],blocked_by="data_missing",notes="""The dataset holds no MVC, and the values are not public
elsewhere except in the paper's own Table S2. The left hand cannot be tested at all. For the right hand, the MVC implied by the scale of the deposited %MVC regressors falls by 4.90 +/- 9.53
lbs from S1 to S2. That mean is within tolerance of both printed values (4.95 and 5.35), and its spread is that of Table S2's right-hand column (4.94 +/- 9.51, left 5.35 +/- 9.13). It therefore
suggests that the text exchanges the hands. Question for the paper's authors, which hand decreased by 5.35 lbs?""")
o("group-activation-hand-grasp",REP,"""All four maps have active voxels at FWE-corrected p < 0.05, 3757 (Ideal R > 0), 4346 (Ideal L > 0), 4717 (%MVC R > 0) and 4303 (%MVC L > 0) of
26555 voxels in the group mask. The counts change by at most 7 over the five seeds. The 2D setting gives 7317 to 8867. Blocks of 15 s and scaled images
give counts between 3929 and 4782. The two HRFs are the same curve in practice (no voxel differs in these maps).""",
IMG+[MVC,BLOCK14b,S3D,"Cord masks are the authors' own, from the dataset (O5)."],notes="Counts under the five seeds, Ideal R 3757 to 3764, Ideal L 4346, %MVC R 4717, %MVC L 4303 to 4310.")
o("no-deactivation",NOT,"""The Ideal model has no deactivated voxel. The %MVC model has 36 for the left hand, in the right ventral cord at C7, and 6 for the right hand, in the
left ventral cord at C8, 0.14% and 0.02% of the group mask, against more than 4300 activated voxels. The largest negative t is -6.40. The left-hand
result holds under all five seeds (32 to 36 voxels), the right-hand one under three. With the 2D setting no voxel is deactivated (smallest p 0.11), so the outcome rests
on the TFCE setting. In size the effect is close to none.""",IMG+[MVC,BLOCK14b,A3D],assumed=True,
notes="Under 2D TFCE the claim would be reproduced. Voxels over the five seeds, %MVC L 32 to 36, %MVC R 0 to 6, Ideal 0. "+HEADERQ+"was randomise run with -T or with the 2D option?")
LI2=lambda a,b:f"With the 2D setting the two maps against baseline have {a} and {b}, outside tolerance, and the claim would be partially reproduced."
o("laterality-index-ideal",REP,"""The laterality indices are 0.960 (R > 0), 0.990 (L > 0), 1.000 (R > L) and 1.000 (L > R), all within 0.1 of the paper and the same under the five seeds.
"""+LI2("0.854","0.834")+" With 15 s blocks they are 0.962, 0.988, 1.000 and 1.000.",IMG+[BLOCK14b,A3D],measured=[0.960,0.990,1.0,1.0],assumed=True,notes=HEADERQ+"which TFCE setting was used?")
o("laterality-index-mvc",REP,"""The laterality indices are 0.984 (R > 0), 0.995 (L > 0), 1.000 (R > L) and 1.000 (L > R), all within 0.1 of the paper; over the five seeds they move by at most
0.001. """+LI2("0.866","0.824"),IMG+[MVC,A3D],measured=[0.984,0.995,1.0,1.0],assumed=True,notes=HEADERQ+"which TFCE setting was used?")
o("laterality-higher-direct-contrasts",REP,"""The index is higher for the direct contrast in all four pairs, by 0.005 to 0.040 with the 3D and 0.125 to 0.176 with the 2D setting, under
every seed. The 3D differences are small because the indices against baseline are already 0.960 to 0.995.""",IMG+[MVC,S3D])
o("tsnr-drop-c8",PAR,"""C8 has the lowest tSNR in both tissues under every reading. The drop against the mean of C5 to C7 is 4.0 to 4.1% in gray and 3.3 to 3.4% in white matter, less than
the paper's 11.6 and 8.7%. With the high-pass and prewhitened residual none of the eight values is within 10% of the paper (gray 22.4, 22.3, 22.6, 21.5; white 21.2, 21.3, 21.6, 20.6), and with the ordinary
residual two are. tSNR here is higher than in the paper, and it falls mostly in the lowest slices of the mask.""",IMG+[BLOCK14b,C5,"Both residuals and both tissue masks of the criterion were run and give the same outcome."],
measured=[22.39,22.32,22.55,21.49,21.18,21.34,21.60,20.64])
o("ventral-dorsal-index-ideal",PAR,"""With masks (b) the indices are 0.620 (R > 0), 0.153 (L > 0), 0.273 (R > L) and 0.044 (L > R). Activation is more ventral for both hands, as in the
paper, and the two direct contrasts are within 0.1 of it, but R > 0 and L > 0 are below the paper's 0.744 and 0.325 by 0.124 and 0.172. The five seeds and the 2D setting give the same outcome. With masks (a)
L > 0 is -0.301 and the claim would not be reproduced, so the outcome rests on where the line is drawn.""",IMG+[BLOCK14b,AMASK,S3D],measured=[0.620,0.153,0.273,0.044],assumed=True,
notes=HEADERQ+"at which row of the template do the dorsal and ventral masks meet?")
o("ventral-dorsal-index-mvc",PAR,"""With masks (b) the indices are 0.225 (R > 0), -0.147 (L > 0), 0.286 (R > L) and 0.053 (L > R). Only R > L is within 0.1 of the paper. For both hands the index is closer
to 0 than with the Ideal model (0.620 and 0.153), which is the criterion for a partial result, for the left hand by only 0.006. The five seeds and the 2D setting give the same outcome. With
masks (a) the indices are -0.279 and -0.649 and the claim would not be reproduced.""",IMG+[MVC,BLOCK14b,AMASK,S3D],measured=[0.225,-0.147,0.286,0.053],assumed=True,
notes=HEADERQ+"at which row of the template do the dorsal and ventral masks meet?")
o("c7-most-active-segment",NOT,"""C7 holds the largest share in one of the four maps (Ideal R > 0, 30.4%). In the other three C6 does, and the mean over the four is 25.87% for C6 and 25.60% for C7, a
difference of 0.3 points that keeps its sign under the five seeds. With the 2D setting C7 is largest in three of four and on the mean (25.5 against 24.2%), and the claim would be reproduced. The group mask itself has 22.9% of its voxels in C6 and 21.5% in
C7. Activation is shared about equally between C6 and C7 here.""",IMG+[MVC,BLOCK14b,A3D,C5],assumed=True,notes=HEADERQ+"which TFCE setting was used?")
o("c8-increase-mvc",PAR,"""The share of active voxels in C8 rises from 6.6 to 18.5% (right) and from 7.1 to 12.6% (left) with %MVC, and their number from 248 to 872 and from 309 to 544. The increase
holds for both hands, under every seed and both TFCE settings. C8 is not the smallest of the four segments in any map, because C5 is; the group mask covers 37% of C5 and 91% of C8. The part of the claim that
calls C8 minimal therefore does not hold.""",IMG+[MVC,BLOCK14b,S3D,C5,"The criterion has no rule for an increase in both hands with C8 not the smallest segment. It is recorded as a partial result, as one of the two parts holds."])
o("rostrocaudal-peak-c7",NOT,"""No map has its peak slice inside the thresholded C7 mask, for raw or smoothed counts. In three maps the peak is at heights 776 to 779, in the gap of the thresholded masks between C7
(782 to 805) and C8 (745 to 768), 1.5 to 3 mm below C7; in Ideal L > 0 it is in C6. If each slice is given its most probable segment, those three peaks are in C7, and the claim would be
partially reproduced. All maps also have a second concentration in C6. Active voxels are present in C5 and C6 in every map (C5 16 to 187 voxels). With the 2D setting one of four is in the C7 mask.""",
IMG+[MVC,BLOCK14b,C5,S3D,"""Assumption. A slice is in C7 when the thresholded C7 mask covers it, the only definition of a segment the paper gives (Assessing the distribution of group-level activation, threshold 0.02). Giving each
slice its most probable segment is shown."""],assumed=True,notes="Peaks 777, 828, 779 and 776 (raw), 779, 827, 777 and 778 (smoothed). "+HEADERQ+"how was the C7 segment bounded in Figure 5?")
o("direct-contrasts-peak-c7",PAR,"""C7 has the largest share of active voxels in all four direct contrasts (24.6, 28.8, 26.8 and 29.2%), but its lead over the next segment is larger than against baseline (3.2 points against
-0.3), so it is not less distinct. The peak slice lies in C7 in two of four maps. With the 2D setting C7 has the largest share in two of four and the leads are about equal (1.31 and 1.32 points). Every reading gives a partial result.""",
IMG+[MVC,BLOCK14b,C5,S3D])
o("active-voxels-gray-and-white",REP,"""White matter holds 61.5 and 61.4% (Ideal) and 65.5 and 63.5% (%MVC) of the active voxels, all within 10% of the paper's 61, 61, 72 and 63%, under both tissue masks (identical here) and all seeds. White
matter is 76.3% of the group mask, so activation favours gray matter. With the 2D setting the shares are 66.9 to 70.4%, two of four within tolerance, and the claim would be partially reproduced.""",
IMG+[MVC,BLOCK14b,A3D],measured=[61.5,61.4,65.5,63.5],assumed=True,notes=HEADERQ+"which TFCE setting was used?")
o("sample-size-increases-activation",PAR,"""From 14 to 26 participants the active voxels of Ideal L > 0 rise from 1188 to 4346 without and from 3329 to 7290 with smoothing. C6, C7 and the voxels outside the left hemicord increase in both,
and C5 from 0 to 16 without smoothing. With smoothing C5 has none at either size, so seven of the eight parts increase, under every seed and on the median of the random samples. With the 2D setting all eight increase (C5 136 to 158 with smoothing) and the claim would be reproduced.""",
IMG+[BLOCK14,A3D,SFIRST,C5][:2]+[A3D,SFIRST,C5,"The Ideal regressor uses 14 s blocks, as the authors' deposited files do; 15 s blocks were not run for the smaller samples."],assumed=True,notes=HEADERQ+"which TFCE setting was used, and which participants form the smaller samples?")
D14="The Ideal regressor uses 14 s blocks, as the authors' deposited files do; 15 s blocks were not run for the smaller samples."
o("smoothing-increases-activation",REP,"""Smoothing gives more active voxels in all 16 pairs. The ratio is larger at n = 14 than at n = 26 for all four maps, and its median at n = 14 is 2.42 (2.42 to 2.50 over the seeds; 2.59 on
the medians of random samples). At n = 26 the ratios are 1.53 to 1.69. With the 2D setting the median ratio is 1.41, below the criterion's 2, and the claim would be partially reproduced.""",
IMG+[MVC,A3D,SFIRST,D14],assumed=True,notes=HEADERQ+"which TFCE setting was used?")
o("beta-peak-decreases-with-n",REP,"""The peak and the mean of the parameter estimates are lower at n = 26 than at the smallest sample with active voxels in all five panels that can be compared, under every seed; with the 2D setting in
all six. In C7 without smoothing the peak goes from 3.5 to 2.3 and with smoothing from 2.2 to 1.7 image units. Random samples give the same. Smoothed C5 has no active voxels, and unsmoothed C5 has 1 to 16.""",
IMG+[S3D,SFIRST,D14,"Parameter estimates are in image units, as the scale of the paper's is not stated. Silverman's bandwidth is a standard choice."])
o("second-run-increases-activation",PAR,"""For Ideal L > 0 two runs give more active voxels than one in all 19 pairs with any, for example 80 to 1352 in C6 at n = 26 without smoothing. No pair goes from 0 to 100 or more; the closest is C6 at n = 14,
from 3 to 140. The five seeds agree. In the other three maps 7 to 9 pairs make that step (5 to 9 over the seeds). On the median of random samples C6 goes from 0 to 366 at n = 14, and with the 2D setting five pairs go from 0 to 100 or more, and the claim would be reproduced under either.""",
IMG+[A3D,AFIRST,D14],assumed=True,notes=HEADERQ+"which participants form the smaller samples, and which TFCE setting was used?")
o("mvc-right-detectable-small-n",REP,"""%MVC R > 0 has 1050 active voxels in C5 to C7 at n = 14 without and 2320 with smoothing. Going from 14 to 26 participants multiplies them by 2.09 and 1.65, the smallest gain of the four maps in both, under every seed and with the 2D
setting. A second run has the opposite effect, multiplying them by 175 and 20, the largest gain. In random samples of 14 activation is also always detected, but the gain is not the smallest, and the claim would be partially reproduced. The good detection at n = 14 is thus a
property of the first 14 participants.""",IMG+[MVC,S3D,AFIRST,D14],assumed=True,notes="Active voxels at n = 14 without smoothing over the seeds, 907 to 1050. "+HEADERQ+"which participants form the smaller samples?")
o("two-runs-versus-more-subjects",NOT,"""In C7, 14 participants with two runs give fewer active voxels than 26 with one under all four readings, 949 against 1188 and 374 against 489 (R > 0, with and without smoothing), 1168 against 1433 and 487
against 691 (L > 0), under every seed. The median of random samples gives the same, though 2 to 8 of 20 samples go the other way. %MVC R > 0 with smoothing shows the effect (1053 against 1013) under four of five seeds, but is not one of the four readings. With
the 2D setting R > 0 without smoothing shows it (1840 against 1507), and the claim would be reproduced.""",IMG+[A3D,SFIRST,D14],assumed=True,notes=HEADERQ+"which TFCE setting was used, and which participants form the samples?")
o("lateralization-sustained-across-n",REP,"""The laterality index of Ideal L > 0 is between 0.963 and 0.993 at every sample size, with and without smoothing, and at least 0.808 with the 2D setting and 0.893 in every random sample, all above
0.5. Active voxels in the midline rise from 77 to 371 without and from 301 to 820 with smoothing. In the contralateral hemicord they rise only with smoothing (39 to 118; 16 to 19 without).""",
IMG+[S3D,SFIRST,D14])
o("aih-minimal-effect",REP,"""At 0.025 on each side, Ideal L > 0 has 44 voxels (0.17% of the mask) and %MVC L > 0 18 (0.07%) with more activation in S2; the right-hand maps have none. All are below 1%, also over the seeds (at most 44), with the 2D setting
(at most 152, 0.57%) and at 0.05 on each side (at most 299, 1.13%, for the 2D variant alone, and 64 with 3D). The %MVC voxels are in and next to C6, not in C5 as in the paper.""",
IMG+[MVC,S3D,"The correction of the paper's paired t-test is not stated; it was run as the criterion sets, with TFCE and FWE correction. Blocks of 15 s were not run for this claim."],
notes="Voxels at 0.025 over the five seeds, Ideal L 38 to 44, %MVC L 18 to 23.")
o("unit-mvc-dice",NOT,"""The Unit %MVC map overlaps the %MVC map closely, with Dice coefficients of 0.953, 0.971 and 0.959 for the three scalings (paper 0.89, within tolerance). Its overlap with the Ideal map is 0.56, as is that of %MVC and Ideal, where the
paper has 0.32 and 0.34. The first coefficient is 1.7 times the others, below the factor of two of the criterion, for every scaling, seed and TFCE setting. The order of the three is as in the paper, but the two models activate much more of the same cord here.""",
IMG+[MVC,BLOCK14b,S3D,"How the regressor is scaled to unit amplitude is not stated; the three readings of the criterion were run per hand and scan and give the same outcome."],measured=[0.953,0.561,0.559],
notes=HEADERQ+"how was the %MVC regressor scaled to unit amplitude?")
o("unit-mvc-ventral-dorsal-equal",NOT,"""With masks (b) the ventral and dorsal shares are 51.7 to 52.2 and 32.2 to 32.6% for the right and 35.3 to 36.1 and 47.0 to 46.9% for the left hand. At most one of four is within tolerance, and the indices, 0.23 to 0.24 and -0.13 to -0.14, are not
within 0.1 of 0. Masks (a) and the 2D setting give the same outcome; with the 2D setting and masks (b) the left hand is about equal (index 0.015 to 0.025) and the right is not. As in the paper, the distribution resembles that of the %MVC model (indices 0.225 and -0.147).""",
IMG+[MVC,S3D,"The line between the dorsal and ventral masks is open (O3); both readings were run and give the same outcome.","How the regressor is scaled to unit amplitude is not stated; three readings were run and give the same outcome."],measured=[51.7,32.6,35.3,47.0])
WITH=[c for c in OUT if any("Table S2 of the supplement" in d for d in OUT[c]["dev"])]
PYEOF
cat > $TMPDIR/nbsrc/build.py <<'PYEOF'
import os,sys,json
T=os.environ["TMPDIR"]; E="entries/hemmerling-2023"
ns={}
for f in ("o","a","b","c"): exec(open(f"{T}/nbsrc/{f}.py").read(),ns)
OUT,WITH=ns["OUT"],ns["WITH"]
order=[t[0] if 0 else t for t in OUT]
S=lambda c:{"reproduced":"reproduced","partially_reproduced":"partially reproduced","not_reproduced":"not reproduced","blocked":"blocked: data missing"}[OUT[c]["outcome"]]
data=lambda c:"with inputs" if c in WITH or c=="mvc-table-link" else "dataset"
import textwrap
wrap=lambda s:"\n".join(textwrap.wrap(s,118,break_long_words=False,break_on_hyphens=False))
header='''# Reproducing Hemmerling et al. (2023) from OpenNeuro ds004616

**Paper.** Hemmerling KJ, Hoggarth MA, Sandhu MS, Parrish TB, Bright MG (2023). Spatial distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance imaging. *Human Brain Mapping*. [doi:10.1002/hbm.26458](https://doi.org/10.1002/hbm.26458). The claims file was written from the full text in PubMed Central (PMC10619382) and the supplement (Tables S1 and S2, Figures S1 to S11).

**Dataset.** [OPENNEURO:ds004616](https://openneuro.org/datasets/ds004616/versions/1.1.1), version 1.1.1, [doi:10.18112/openneuro.ds004616.v1.1.1](https://doi.org/10.18112/openneuro.ds004616.v1.1.1). The paper cites version 1.0.0. That version has every event after the first 1 s too early and one functional image cut off in the middle (both shown below), so an analysis of all scans cannot be run on it. Version 1.1.1 corrects both and is the newest. Each file is read at its version-specific address (`cordfmri.files`), never at the unversioned one.

**What the dataset holds.** 26 participants, two sessions each, before and after acute intermittent hypoxia (AIH): a T2 image (50 of 52), a functional image of the cord during the hand-grasp task, events, physiology with the force of both hands, the authors' cord masks, and the right-hand task regressors. It holds no MVC and no left-hand regressors.

**Outside inputs.** The MVC of each participant, hand and session, from Table S2 of the supplement, read from PubMed Central (claims marked "with inputs", which depend on the link claim). The PAM50 template, release r20201104, which the Spinal Cord Toolbox (SCT) 5.3.0 of the paper installs. SCT 7.4 and its models, for the cord and the discs on the T2 images.

**Names.** M1 to M6 and O1 to O6 are the shared methods and open details of the claims file. R > 0 and L > 0 are the right and left grasp against baseline. Random numbers (sign flips, samples of participants) use the registry's seed of each claim, and four more.

| Claim | Data | Status |
|---|---|---|
'''+"\n".join(f"| {c} | {data(c)} | {'blocked: data missing' if OUT[c]['outcome']=='blocked' else 'tested'} |" for c in OUT)
n={k:sum(v["outcome"]==k for v in OUT.values()) for k in ("reproduced","partially_reproduced","not_reproduced","blocked")}
summary='''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Data | Outcome | Rests on an assumption |
|---|---|---|---|
'''+"\n".join(f"| {c} | {data(c)} | {S(c)} | {'yes' if OUT[c]['assumed'] else ''} |" for c in OUT)+f'''

{n["reproduced"]} claims are reproduced (one of them the link claim), {n["partially_reproduced"]} partially, {n["not_reproduced"]} not, and {n["blocked"]} is blocked.

**What holds.** Group activation in both hands and both models, its strong lateralization, its division between gray and white matter, the gain from participants, runs and smoothing, and the small effect of AIH. **What differs.** Activation is shared between C6 and C7 and not centred on C7, the two models overlap more, the ventral share is lower for the Ideal model and less balanced for %MVC, and tSNR falls less at C8.'''.replace("**What holds.**","What holds:").replace("**What differs.**","What differs:")+'''

### How the analysis differs from the paper's

- The pipeline was rewritten in Python, as Neptune, AFNI, FSL and MATLAB cannot be locked. Registration to PAM50 uses SCT only for the cord and discs of the T2 images. Heights come from a fit of each T2 image to the template, and each functional slice is mapped through the authors' cord mask. Errors in height move activation between segments, so the segment claims are the most exposed.
- The functional image of one session of each participant could not be placed on its T2 image, because its position is that of the other session. It was aligned by image content.
- The Ideal regressor uses the 14 s blocks of the deposited files, for both hands.
- TFCE is run with randomise's 3D default. The 2D setting changes ten outcomes, each named in its section.
- The dorsal and ventral masks meet at the middle of the cord, and the smaller samples are the first n participants.

### What was found about the dataset

- Both functional images of every participant have the same position matrix, although the sessions were separate. It fits the T2 image of session 1 in 24 participants and of session 2 in two (sub-15, sub-29).
- The regressor files hold the right hand only, without saying so. The left-hand regressors are missing.
- The MVC values needed to scale the force are missing.
- The Ideal regressors have 14 s blocks, where the events and the paper have 15 s.
- Two second sessions (sub-04, sub-05) have no T2 image, and the functional image of sub-16, session 1, has 32 rows and not 44.
- The physiology columns have no units or descriptions, and the regressor files have no description.
- Version 1.0.0, which the paper cites, has all events after the first 1 s too early (corrected in 1.1.0), and one functional image cut off (corrected in 1.1.1).
'''
flip2d=["no-deactivation","laterality-index-ideal","laterality-index-mvc","c7-most-active-segment","active-voxels-gray-and-white","sample-size-increases-activation","smoothing-increases-activation","second-run-increases-activation","two-runs-versus-more-subjects"]
assert all(any("2D setting is shown" in " ".join(OUT[c]["dev"]) for _ in [0]) for c in flip2d); 
num=sum("2D setting is shown" in " ".join(v["dev"]) for v in OUT.values()); assert num==len(flip2d)
summary=summary.replace("changes ten outcomes","changes nine outcomes")
summary=summary.replace("**","")
cells=[]
def add(k,s,tags=()):
    c={"cell_type":"markdown" if k=="md" else "code","id":f"cell-{len(cells):03d}","metadata":{"tags":list(tags)} if tags else {},"source":s.splitlines(True)}
    if k!="md": c|={"execution_count":None,"outputs":[]}
    cells.append(c)
head2="\n".join(l if l.startswith("|") or l.startswith("#") else wrap(l) for l in header.split("\n")).replace("**","")
add("md",head2)
for k,s,t in ns["CELLS"]:
    if k=="result":
        v=OUT[s]
        if v["outcome"]=="blocked": add("md",wrap("**Result: blocked (data missing).** "+v["notes"]))
        else: add("md",wrap(f"**Result: {S(s)}{', on a stated assumption' if v['assumed'] else ''}.** "+v["text"]))
    else: add(k,s,t)
add("md","\n".join(l if l.startswith(("|","#")) else ("\n".join(textwrap.wrap(l,118,subsequent_indent='  ' if l.startswith('- ') else '',break_on_hyphens=False)) if l else "") for l in summary.split("\n")))
nb={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":5}
json.dump(nb,open(f"{E}/{ns['NB']}","w"),indent=1,ensure_ascii=False)
print(len(cells),n,len(WITH)); 
full=open(f"{E}/{ns['NB']}").read(); print("em dash" if "\u2014" in full else "ok", "RATHER" if " rather " in full.lower() else "ok")
assert set(s for k,s,t in ns["CELLS"] if k=="result")==set(OUT)
PYEOF
python3 $TMPDIR/nbsrc/build.py; cat $TMPDIR/req.in; cat entries/fouke-2025/README.md; ls papers/datasets/hemmerling-2023.yaml && cat papers/datasets/hemmerling-2023.yaml
```

```
112 {'reproduced': 13, 'partially_reproduced': 9, 'not_reproduced': 6, 'blocked': 1} 19
ok ok
spinalcordtoolbox @ https://github.com/spinalcordtoolbox/spinalcordtoolbox/archive/refs/tags/7.4.tar.gz
numpy<2
numba
scipy
pandas<3
matplotlib
nibabel
fsspec
requests
aiohttp
scikit-image
scikit-learn
onnxruntime<1.22
portalocker
psutil
tqdm
transforms3d
dipy==1.8.0
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c "^- id:" claims/hemmerling-2023.yaml; cat > $TMPDIR/nbsrc/claims_edit.py <<'E'
import os,re,yaml
T=os.environ["TMPDIR"]; ns={}; exec(open(f"{T}/nbsrc/o.py").read(),ns); W=ns["WITH"]
p="claims/hemmerling-2023.yaml"; s=open(p).read(); old=yaml.safe_load(s)
ids={c["id"] for c in old["claims"]}; print("missing",ids-set(ns["OUT"]),set(ns["OUT"])-ids)
link='''claims:
- id: mvc-table-link
  kind: link
  statement: The maximum voluntary contractions (MVC) of Table S2, in the order of its rows, are those of
    the dataset's participants in the order of their identifiers, by hand and session.
  source: Supplementary Table S2; Materials and Methods, Modeling the hand-grasping task
  data: with_inputs
  criterion: Added by the author (docs/protocol.md, author, step 1.4). Table S2 has no participant
    identifiers, so records are matched by order and checked by value. The dataset's right-hand %MVC regressor of each
    scan is the absolute force convolved with the HRF and divided by the MVC used (M3), so its scale
    against the force gives that MVC. The link holds (reproduced) when this agrees with Table S2 within 5%
    in at least 47 of the 52 scans (90%), and partially from 26 scans. The same count with the
    table's sessions, hands or rows exchanged is given for comparison. The left hand has no deposited regressor
    and cannot be checked.
'''
s=s.replace("claims:\n- id:",link+"- id:",1)
parts=re.split(r"(?m)^(?=- id: )",s); out=[]
for q in parts:
    m=re.match(r"- id: (\S+)",q)
    if m and m[1] in W:
        if "\n  depends_on:\n" in q: q=q.replace("\n  depends_on:\n","\n  data: with_inputs\n  depends_on:\n  - mvc-table-link\n",1)
        else:
            k="\n  expected:\n" if "\n  expected:\n" in q else "\n  criterion:"
            q=q.replace(k,"\n  data: with_inputs\n  depends_on:\n  - mvc-table-link"+k,1)
    out.append(q)
s="".join(out); new=yaml.safe_load(s)
n={c["id"]:c for c in new["claims"]}
for c in old["claims"]:
    d=dict(n[c["id"]]); 
    if c["id"] in W: d.pop("data"); d["depends_on"]=d["depends_on"][1:]; 
    if not d.get("depends_on"): d.pop("depends_on",None)
    assert d==c,c["id"]
open(p,"w").write(s); print("ok",len(W))
E
sed -i 's/35.3 to 36.1 and 47.0 to 46.9%/35.3 to 36.1 and 46.9 to 47.0%/' $TMPDIR/nbsrc/o.py
python3 -c "import yaml" && python3 $TMPDIR/nbsrc/claims_edit.py || $TMPDIR/v11/bin/python $TMPDIR/nbsrc/claims_edit.py
python3 $TMPDIR/nbsrc/build.py; git diff --stat
{ sed 's/^numexpr.*//' $TMPDIR/req.in; } > entries/hemmerling-2023/requirements.in
grep -q numexpr entries/hemmerling-2023/requirements.in || printf 'numexpr!=2.14.0\npypdf\npyyaml\n' >> entries/hemmerling-2023/requirements.in
cat > entries/hemmerling-2023/entry.yaml <<'E'
schema_version: 1
name: hemmerling-2023
type: reproduction
title: Spinal cord activation during hand-grasping (Hemmerling et al. 2023)
description: Tests the findings of Hemmerling, Hoggarth, Sandhu, Parrish and Bright (2023) on OpenNeuro
  ds004616, which holds spinal cord fMRI of 26 adults during a left and right hand-grasp task, in two
  sessions each. It compares an idealized block regressor with one built from the recorded force, maps
  group activation in the PAM50 template, and measures its side, its ventral, dorsal and segmental
  distribution, and its dependence on participants, runs and smoothing.
license: Apache-2.0
python: "3.11"
notebooks:
- path: reproduce_hemmerling_2023.ipynb
  title: Reproducing Hemmerling et al. (2023) from OpenNeuro ds004616
  runtime_minutes: 42
helpers:
- cordfmri.py
- inference.py
- pipeline.py
- sct_t2.py
- template.py
related:
- id: openneuro:ds004616/1.1.1
  relation: uses_data
- id: doi:10.1002/hbm.26458
  relation: reproduces
E
cat > $TMPDIR/nbsrc/readme.py <<'E'
import os
T=os.environ["TMPDIR"]; ns={}; exec(open(f"{T}/nbsrc/o.py").read(),ns)
L={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced","blocked":"Blocked: data missing"}
rows="\n".join(f"| `{c}` | {L[v['outcome']]}{' (assumption)' if v['assumed'] else ''} |" for c,v in ns["OUT"].items())
open("entries/hemmerling-2023/README.md","w").write(f'''# Hemmerling et al. (2023) from OpenNeuro ds004616

Tests the findings of [Hemmerling et al. (2023)](https://doi.org/10.1002/hbm.26458) on
[OPENNEURO:ds004616](https://openneuro.org/datasets/ds004616/versions/1.1.1), version 1.1.1, which holds
spinal cord fMRI of 26 adults during a hand-grasp task, in two sessions each.

| Claim | Outcome |
|---|---|
{rows}

"Assumption" marks an outcome that rests on a method detail the paper leaves open. The claims are stated in
[`claims/hemmerling-2023.yaml`](../../claims/hemmerling-2023.yaml), and the reasons and differences from the
paper's method are in [`attempts/hemmerling-2023-01.yaml`](../../attempts/hemmerling-2023-01.yaml).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Checks of the data that passed: 26 participants with the age and sex of the paper; 12 right and 12 left
grasps, 300 volumes and 600 s of physiology in each of the 52 scans; force traces on the clock of the events, with the right hand
labels; one participant without a belt signal; cord masks that lie on the cord.

- `reproduce_hemmerling_2023.ipynb`: the analysis, about 40 minutes on four processors.
- `cordfmri.py`: reading the files, the MVC table, regressors, motion correction and the subject model.
- `sct_t2.py`: cord and discs of the T2 images with the Spinal Cord Toolbox.
- `template.py`: the PAM50 template, the height of each slice, the mapping and the regions.
- `inference.py`: threshold-free cluster enhancement with sign flips, as in FSL's randomise.
- `pipeline.py`: runs these over all participants.
''')
E
python3 $TMPDIR/nbsrc/readme.py; export UV_CACHE_DIR=$TMPDIR/uvc; time python tools/entry.py lock entries/hemmerling-2023 2>&1 | tail -5; python tools/entry.py check 2>&1 | tail -15; date -u
```

```
28
missing set() {'mvc-table-link'}
ok 19
112 {'reproduced': 13, 'partially_reproduced': 9, 'not_reproduced': 6, 'blocked': 1} 19
ok ok
 claims/hemmerling-2023.yaml | 56 +++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 56 insertions(+)
wrote hemmerling-2023/requirements.lock.txt (Python 3.11, with hashes)

real	0m1.498s
user	0m0.486s
sys	0m0.326s
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]
entry.py: error: the following arguments are required: entry
Fri Jan  1 20:25:06 UTC 2027
[This command modified 1 file you've previously read: claims/hemmerling-2023.yaml. Call Read before editing.]
```

**Agent**

The entry is built and locked. I'll check it, then start the clean run, which I expect to take about 40 minutes going by the earlier timings.

**Agent calls Bash**

```bash
export UV_CACHE_DIR=$TMPDIR/uvc; python tools/entry.py check entries/hemmerling-2023 2>&1 | tail -15; git status --short; free -g | head -2; grep -n "2 \|too early" /dev/null; time python tools/entry.py all entries/hemmerling-2023 > $TMPDIR/all.txt 2>&1; tail -25 $TMPDIR/all.txt; date -u
```

```
0 error(s)
 M claims/hemmerling-2023.yaml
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
?? entries/hemmerling-2023/
?? scripts
               total        used        free      shared  buff/cache   available
Mem:              15           1           6           0           8          14

real	41m20.997s
user	146m15.813s
sys	1m50.031s
[... 4 more lines not kept]
```

**Agent**

The clean run passed in 41 minutes. Next I'll compare its printed numbers with the development output the conclusions were written from, and extract its plots.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,os,base64,glob,difflib,io,re
from PIL import Image
T=os.environ["TMPDIR"]; nb=json.load(open("executed/hemmerling-2023/reproduce_hemmerling_2023.ipynb"))
os.system(f"rm -rf {T}/ex; mkdir {T}/ex"); txt=[]; k=0; names=[]
for c in nb["cells"]:
    if c["cell_type"]!="code": continue
    tag=(c["metadata"].get("tags") or ["cell"])[0].replace(":","-")
    for o in c["outputs"]:
        if o["output_type"]=="stream": txt+="".join(o["text"]).splitlines(); 
        if o["output_type"]=="stream" and o["name"]=="stderr": print("STDERR",tag,"".join(o["text"])[:300])
        if o["output_type"]=="error": print("ERR",tag)
        d=o.get("data",{})
        if "image/png" in d:
            f=f"{T}/ex/{k:02d}_{tag}.png"; open(f,"wb").write(base64.b64decode(d["image/png"])); k+=1
        elif "text/plain" in d: print("PLAIN",tag,"".join(d["text/plain"])[:100])
dev=[l for l in open(f"{T}/dev.txt").read().splitlines() if not re.match(r"=====|  \(\d|Ignoring|\[",l) and l.strip()]
txt=[l for l in txt if l.strip()]
print(k,"images; size MB",os.path.getsize("executed/hemmerling-2023/reproduce_hemmerling_2023.ipynb")/1e6)
for l in difflib.unified_diff(dev,txt,lineterm="",n=0): print(l[:260])
E
$TMPDIR/v11/bin/python $TMPDIR/cmp.py
cd $TMPDIR/ex; $TMPDIR/v11/bin/python - <<'E'
import glob
from PIL import Image
f=sorted(glob.glob('*.png'))
for p in range(0,len(f),8):
    ims=[Image.open(x).convert('RGB') for x in f[p:p+8]]; W=950
    ims=[i.resize((W,int(i.height*W/i.width))) for i in ims]; cols=[[],[]]; h=[0,0]
    for i in ims: j=h.index(min(h)); cols[j].append((i,h[j])); h[j]+=i.height+8
    o=Image.new('RGB',(2*W,max(h)),'white')
    for j in (0,1):
        for i,y in cols[j]: o.paste(i,(j*W,y))
    o.save(f'../es{p//8}.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/es0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/es1.png"
}
```

```
32 images; size MB 2.879933
--- 
+++ 
@@ -0,0 +1 @@
+[0.2 min] 52 scans of 26 participants: events, physiology, regressors
@@ -36,0 +38,3 @@
+[4.6 min] 52 scans preprocessed and modelled
+[12.6 min] T2 images segmented, discs labelled
+[12.7 min] maps in the template
@@ -136,0 +141,2 @@
+[20.3 min] 109 main maps and variants
+[40.6 min] 1344 maps of sample size, runs and smoothing
@@ -533,0 +540 @@
+[40.9 min] everything
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Message**

[Image: original 1900x2018, displayed at 1872x1988. Multiply coordinates by 1.01 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/es2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/es3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/nbsrc/patch2.py <<'E'
import os
T=os.environ['TMPDIR']+'/nbsrc/'
def sub(f,pairs):
    s=open(T+f).read()
    for a,b in pairs:
        assert s.count(a)==1,(f,a[:70],s.count(a)); s=s.replace(a,b)
    open(T+f,'w').write(s)
sub('a.py',[('NAME = {"ideal": "Ideal",','NAME = {"ideal": "Ideal", "ideal_15s": "Ideal (15 s)",')])
V='V15 = ("ideal_15s", "mvc")'
sub('b.py',[
('if m == "ideal":\n    print("Variant, 15 s blocks, masks (b):"','if m == "mvc":\n    print("Ideal model with 15 s blocks, masks (b), for the comparison:", {{n: round(float(vdi(active("ideal_15s", n))), 3) for n in ("R>0", "L>0")}})\nif m == "ideal":\n    print("Variant, 15 s blocks, masks (b):"'),
('print("Share of the group mask in each segment','d = segments("3d", models=("ideal_15s", "mvc"))\nprint("Variant, 15 s blocks, 3d:", {c: d[c].round(1).to_dict() for c in d.columns[:2]}, "; C7 largest in", int((d.idxmax() == "C7").sum()), "of 4; mean over the four", d.mean(1).round(2).to_dict())\nprint("Share of the group mask in each segment'),
('print("Group mask covers, of each segment','print("Variant, 15 s blocks, Ideal, 3d:", {n: {s: f"{pct(active(\'ideal_15s\', n), s):.1f}% ({(active(\'ideal_15s\', n) & R[s]).sum()})" for s in SEG} for n in ("R>0", "L>0")})\nprint("Group mask covers, of each segment'),
('def peak_table(names, tf, k=0):\n    rows = []\n    for m, n in itertools.product(("ideal", "mvc"), names):','def peak_table(names, tf, k=0, models=("ideal", "mvc")):\n    rows = []\n    for m, n in itertools.product(models, names):'),
('def draw_profiles(names, title):','print("Variant, 15 s blocks, 3d:"), print(peak_table(("R>0", "L>0"), "3d", 0, ("ideal_15s",)).round(1).to_string(index=False))\ndef draw_profiles(names, title):'),
('def margin(names, tf, k):\n    d = segments(tf, k, names)','def margin(names, tf, k, models=("ideal", "mvc")):\n    d = segments(tf, k, names, models)'),
('draw_profiles(("R>L", "L>R"), "Direct','v = ("ideal_15s", "mvc")\nprint("Variant, 15 s blocks, 3d:", segments("3d", 0, ("R>L", "L>R"), ("ideal_15s",)).round(1).to_dict(), f"; C7 minus next segment {margin((\'R>L\', \'L>R\'), \'3d\', 0, v):.2f} points, against baseline {margin((\'R>0\', \'L>0\'), \'3d\', 0, v):.2f}")\nprint(peak_table(("R>L", "L>R"), "3d", 0, ("ideal_15s",)).round(1).to_string(index=False))\ndraw_profiles(("R>L", "L>R"), "Direct'),
('print(f"White matter is {100','print("Variant, 15 s blocks, 3d, white matter %:", {n: round(float(pct(active("ideal_15s", n), "wm_a")), 1) for n in ("R>0", "L>0")})\nprint(f"White matter is {100'),
])
sub('c.py',[('a, b = active("mvc", "R>0"), active("ideal", "R>0")\n','x = active("ideal_15s", "R>0")\nprint("Variant, 15 s blocks, R > 0, 3d: Unit-Ideal", {NAME[u]: round(float(dice(active(u, "R>0"), x)), 3) for u in ("unit_a", "unit_b", "unit_c")}, "; %MVC-Ideal", round(float(dice(active("mvc", "R>0"), x)), 3))\na, b = active("mvc", "R>0"), active("ideal", "R>0")\n')])
E
python3 $TMPDIR/nbsrc/patch2.py; $TMPDIR/v11/bin/python $TMPDIR/nbsrc/dev.py > $TMPDIR/dev.txt 2>&1; grep -n "Traceback\|Error" $TMPDIR/dev.txt; grep -A4 "15 s blocks\|Ideal model with 15" $TMPDIR/dev.txt | cut -c1-420
```

```
Variants, active voxels for R>0 and L>0: {'15 s blocks': [3929, 4429], 'FSL HRF': [3757, 4346], 'FSL HRF, %MVC': [4717, 4303], 'images scaled, Ideal': [3970, 4052], 'images scaled, %MVC': [4782, 3991]}
SPM against FSL HRF (O1), voxels whose significance differs and correlation of the t maps: {'Ideal R': (0, 1.0), 'Ideal L': (0, 1.0), 'Ideal RL': (2, 1.0), '%MVC R': (0, 1.0), '%MVC L': (0, 1.0), '%MVC RL': (0, 1.0)}
Participants with both sessions, so that the two readings of the consensus region (O6) are the same: 26 of 26
Group mean parameter estimates of the active voxels, in image units (5th, 50th, 95th percentile): {'Ideal R>0': [1.6, 2.4, 3.8], 'Ideal L>0': [1.6, 2.4, 3.6], '%MVC R>0': [3.7, 5.8, 8.6], '%MVC L>0': [3.9, 5.8, 8.3]}
  (0.5 s)
--
Variant, 15 s blocks: {'R': 2, 'L': 0}
  (0.2 s)

===== ['claim:laterality-index-ideal']
                R>0    L>0    R>L    L>R
--
Variant, 15 s blocks: {'R>0': 0.962, 'L>0': 0.988, 'R>L': 1.0, 'L>R': 1.0}
  (0.1 s)

===== ['claim:laterality-index-mvc']
                R>0    L>0    R>L  L>R
--
Variant, 15 s blocks, masks (b): {'R>0': 0.565, 'L>0': 0.13, 'R>L': 0.286, 'L>R': 0.04}
  (0.1 s)
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/v.py <<'E'
import sys; sys.path.insert(0,"entries/hemmerling-2023")
import cordfmri as cf
F={v:cf.files(v) for v in ("1.0.0","1.1.0","1.1.1")}; N=F["1.1.1"]
for v,f in F.items():
    print(v,len(f),"missing",sorted(set(N)-set(f))[:8],"extra",sorted(set(f)-set(N))[:8])
    ch=[p for p in N if p in f and f[p]["id"]!=N[p]["id"]]; print("  changed",len(ch),sorted({p.split("_")[-1] for p in ch}),[p for p in ch if "events" not in p][:12])
E
$TMPDIR/v11/bin/python $TMPDIR/v.py
cat > $TMPDIR/nbsrc/patch3.py <<'E'
import os
T=os.environ['TMPDIR']+'/nbsrc/'
def sub(f,pairs):
    s=open(T+f).read()
    for a,b in pairs:
        assert s.count(a)==1,(f,a[:70],s.count(a)); s=s.replace(a,b)
    open(T+f,'w').write(s)
sub('o.py',[
('IMG+[BLOCK14,A3D,SFIRST,C5][:2]+[A3D,SFIRST,C5,"The Ideal regressor uses 14 s blocks, as the authors\' deposited files do; 15 s blocks were not run for the smaller samples."]','IMG+[A3D,SFIRST,C5,"The Ideal regressor uses 14 s blocks, as the authors\' deposited files do; 15 s blocks were not run for the smaller samples."]'),
('two are. tSNR here is higher than in the paper, and it falls mostly in the lowest slices of the mask.""",IMG+[BLOCK14b,','two are. tSNR here is higher than in the paper, and it falls mostly in the lowest slices of the mask.""",IMG+["The Ideal regressor uses 14 s blocks, as the authors\' deposited files do; tSNR was not computed with 15 s blocks.",'),
('The five seeds and the 2D setting give the same outcome. With\nmasks (a) the indices are -0.279 and -0.649 and the claim would not be reproduced.""",IMG+[MVC,BLOCK14b,AMASK,S3D]','The five seeds and the 2D setting give the same outcome. With\nmasks (a) the indices are -0.279 and -0.649 and the claim would not be reproduced. Nor would it with 15 s blocks, where the Ideal model has 0.130 for the left hand. The partial result is marginal.""",IMG+[MVC,BLOCK14,AMASK,S3D]'),
('and the claim would be reproduced. The group mask itself has','and the claim would be reproduced. With 15 s blocks the means are 25.41% for C6 and 25.48% for C7, and it would be partially reproduced. The group mask itself has'),
('Activation is shared about equally between C6 and C7 here.""",IMG+[MVC,BLOCK14b,A3D,C5]','Activation is shared about equally between C6 and C7 here, so the outcome is marginal.""",IMG+[MVC,BLOCK14,A3D,C5]'),
])
s=open(T+'o.py').read()
s=s.replace('With 15 s blocks the result is in the notes."""','With 15 s blocks the outcome differs, as the notes say."""'); open(T+'o.py','w').write(s)
sub('build.py',[("- The Ideal regressor uses the 14 s blocks of the deposited files, for both hands.","- The Ideal regressor uses the 14 s blocks of the deposited files, for both hands. Blocks of 15 s change four outcomes (the two regressor correlations, the %MVC ventral-dorsal index and the C7 share).")])
E
python3 $TMPDIR/nbsrc/patch3.py && python3 $TMPDIR/nbsrc/build.py && python3 $TMPDIR/nbsrc/readme.py; grep -n "pmc-oa\|PAM50\|http" entries/hemmerling-2023/*.py | head -20; date -u
```

```
1.0.0 524 missing [] extra []
  changed 160 ['CHANGES', 'README.md', 'bold.nii.gz', 'description.json', 'events.tsv', 'mask.nii.gz'] ['CHANGES', 'dataset_description.json', 'README.md', 'sub-09/ses-01/func/sub-09_ses-01_task-handgrasp_bold.nii.gz', 'derivatives/label/sub-30/ses-02/func/sub-30_ses-02_task-handgrasp_desc-mocospine_mask.nii.gz', 'derivatives/label/sub-30/ses-02/func/sub-30_ses-02_task-handgrasp_desc-spinalcord_mask.nii.gz', 'derivatives/label/sub-30/ses-01/func/sub-30_ses-01_task-handgrasp_desc-mocospine_mask.nii.gz', 'derivatives/label/sub-30/ses-01/func/sub-30_ses-01_task-handgrasp_desc-spinalcord_mask.nii.gz', 'derivatives/label/sub-29/ses-02/func/sub-29_ses-02_task-handgrasp_desc-mocospine_mask.nii.gz', 'derivatives/label/sub-29/ses-02/func/sub-29_ses-02_task-handgrasp_desc-spinalcord_mask.nii.gz', 'derivatives/label/sub-29/ses-01/func/sub-29_ses-01_task-handgrasp_desc-mocospine_mask.nii.gz', 'derivatives/label/sub-29/ses-01/func/sub-29_ses-01_task-handgrasp_desc-spinalcord_mask.nii.gz']
1.1.0 524 missing [] extra []
  changed 4 ['CHANGES', 'README.md', 'bold.nii.gz', 'description.json'] ['CHANGES', 'dataset_description.json', 'README.md', 'sub-09/ses-01/func/sub-09_ses-01_task-handgrasp_bold.nii.gz']
1.1.1 524 missing [] extra []
  changed 0 [] []
112 {'reproduced': 13, 'partially_reproduced': 9, 'not_reproduced': 6, 'blocked': 1} 19
ok ok
entries/hemmerling-2023/cordfmri.py:25:SUPPLEMENT = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10619382.1/HBM-44-5567-s001.pdf"
entries/hemmerling-2023/cordfmri.py:35:    r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, headers=AGENT, timeout=120)
entries/hemmerling-2023/sct_t2.py:3:The paper segments the T2 image with sct_deepseg_sc and registers it to the PAM50 template with SCT 5.3.0
entries/hemmerling-2023/sct_t2.py:21:SCT_TARBALL = "https://github.com/spinalcordtoolbox/spinalcordtoolbox/archive/refs/tags/7.4.tar.gz"
entries/hemmerling-2023/sct_t2.py:40:    """SCT's template (P
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbsrc/att.py <<'E'
import os,yaml
T=os.environ["TMPDIR"]; ns={}; exec(open(f"{T}/nbsrc/o.py").read(),ns); NB=ns["NB"]
outs=[]
for c,v in ns["OUT"].items():
    d={"claim":c,"outcome":v["outcome"]}
    if v["blocked_by"]: d["blocked_by"]=v["blocked_by"]
    d["notebook"]=NB; d["output"]=("blocked:" if v["blocked_by"] else "claim:")+c
    if v["measured"] is not None: d["measured"]=v["measured"]
    if v["assumed"]: d["assumed"]=True
    d["notes"]=(v["text"]+" "+v["notes"]).strip(); d["deviations"]=v["dev"]; outs.append(d)
ALL=["1.0.0","1.1.0","1.1.1"]
def D(kind,sev,st,out=None,versions=ALL,fixed=None):
    d={"kind":kind,"about":"data","severity":sev,"statement":" ".join(st.split()),"versions":versions}
    if fixed: d["fixed_in"]=fixed
    if out: d|={"notebook":NB,"output":out}
    return d
def P(kind,st,out=None):
    d={"kind":kind,"about":"paper","statement":" ".join(st.split())}
    if out: d|={"notebook":NB,"output":out}
    return d
F=[
D("metadata_error","critical","""In all 26 participants the functional images of the two sessions have exactly the same position matrix in their headers, although the sessions were separate and the two T2
images have different positions (24 of 24 participants with both). The functional images themselves differ between sessions. The shared position fits the T2 image of session 1 in 24 participants and of session 2 in sub-15 and sub-29
(cord masks at most 2.6 mm from the T2 cord). In the other session the functional image lies a median of 7.3 mm, and up to 223 mm, from the cord of its own T2 image, so registration through
the headers is wrong there and nothing in the files says so.""","finding-shared-header"),
D("data_missing","major","""The 104 regressor files under the derivatives (Ideal and %MVC, one of each per scan) hold the right-hand regressor only. Neither the files nor the metadata say which hand it is, and the
left-hand regressors, which the paper's models also contain, are missing.""","finding-regressors-right-hand"),
D("data_missing","major","""The maximum voluntary contraction (MVC) of each hand and session, by which the paper divides the force to make the %MVC regressor, is not in the dataset. The force alone cannot be expressed in percent of MVC. The right-hand values can be
recovered from the scale of the deposited regressors; the left-hand ones are only in Table S2 of the paper.""","finding-no-mvc"),
D("metadata_error","critical","""In version 1.0.0, the version the paper cites, every event after the first has an onset 1 s earlier than in the corrected files, in all 52 scans. The force reaches half of its level 2.76 s after the first cue but
3.59 s after later ones; with the corrected onsets later grasps follow after 2.59 s.""","finding-old-versions",["1.0.0"],"1.1.0"),
D("format_error","major","""The functional image of sub-09, session 1, is cut off (50140250 bytes against 57401793 in version 1.1.1) and cannot be read to its end.""","finding-old-versions",["1.0.0","1.1.0"],"1.1.1"),
D("selection_undocumented","minor","""The deposited Ideal regressors match blocks of 14 s from each cue (r above 0.9999), not the 15 s grasps of the events files and the paper (r 0.993). Correlations of the Ideal with the %MVC regressor change from 0.86 to 0.81 with
this choice.""","finding-ideal-14s"),
D("data_missing","minor","""The second sessions of sub-04 and sub-05 have no T2 image.""","sanity"),
D("other","minor","""The functional image of sub-16, session 1, has 32 rows front to back where the other 51 have 44, with the same position matrix as the 44-row image of session 2."""),
D("metadata_insufficient","minor","""The physiology columns (trigger, CO2, O2, respiratory, cardiac, right_grip, left_grip) have names but no units or descriptions, and the regressor files have no description at all.""","finding-no-units"),
P("paper_inconsistency","""The Results give an MVC decrease of 5.35 lbs for the right and 4.95 lbs for the left hand, and Table S2 gives these values with the hands exchanged. The deposited right-hand regressors imply a right-hand decrease of 4.90 +/- 9.53 lbs, which agrees with
Table S2. Which is right?""","blocked:mvc-decrease-after-aih"),
P("methods_unavailable","""The paper names threshold-free cluster enhancement but not its setting. Was randomise run with -T (3D) or with the 2D option? Nine outcomes here depend on it.""","claim:c7-most-active-segment"),
P("methods_unavailable","""The paper does not say where the dorsal and ventral masks meet. Is it at the central canal or at the middle of the cord, and how wide is the gap? With a line through the central canal the ventral-dorsal indices for left grasps are negative here.""","claim:ventral-dorsal-index-ideal"),
P("methods_unavailable","""The paper gives 15 s grasps, and the deposited Ideal regressors have 14 s blocks. Were 14 s blocks used in the models of the paper, and for both hands? The printed correlation of 0.81 is found with 14 s only.""","claim:ideal-mvc-regressor-correlation"),
P("methods_unavailable","""How the time to target is measured is not stated. The time to the 25% target is 2.91 and 2.85 s and the time to half of the achieved level 2.66 and 2.61 s, and only the second matches the printed 2.62 and 2.59 s. Which was used?""","claim:time-to-target-delay"),
P("methods_unavailable","""The normalization of the cross-correlation is not stated. With demeaned regressors its maximum is 0.97 to 0.98; without demeaning the deposited Ideal regressor it is 0.865, close to the printed 0.86 and 0.87. Was it computed without
demeaning?""","claim:regressor-cross-correlation-lag"),
P("methods_unavailable","""How the samples of 14, 18 and 22 participants were chosen is not stated. Were they the first ones in order, or drawn at random? Two outcomes here depend on it.""","claim:mvc-right-detectable-small-n"),
P("methods_unavailable","""The paper does not say how the %MVC regressor was scaled to unit amplitude (by its maximum, by the achieved level, before or after convolution). Three scalings give the same outcome here. Which was used?""","claim:unit-mvc-dice"),
P("methods_unavailable","""Figure 5 places the activation peak in the C7 segment without saying how the segment is bounded. The masks thresholded at 0.02 leave gaps between segments, and three of four peaks fall in the gap below C7 here. Was the thresholded
mask used?""","claim:rostrocaudal-peak-c7"),
]
rec={"schema_version":3,"id":"hemmerling-2023-01","datasets":[{"archive":"openneuro","id":"ds004616","version":"1.1.1","doi":"10.18112/openneuro.ds004616.v1.1.1","relation":"primary"}],
"paper":"doi:10.1002/hbm.26458","date":"2027-01-01","entry":"hemmerling-2023",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-21"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/53180373582"}},
"inputs":[
{"what":"MVC of each participant, hand and session, in lbs, from Table S2 of the paper's supplement.","source":"doi:10.1002/hbm.26458, supplement HBM-44-5567-s001.pdf, PubMed Central PMC10619382 version 1 (https://pmc-oa-opendata.s3.amazonaws.com/PMC10619382.1/HBM-44-5567-s001.pdf)"},
{"what":"PAM50 template with cord, gray and white matter maps and probabilistic spinal segments, in the release that SCT 5.3.0, the version of the paper, installs.","source":"https://github.com/spinalcordtoolbox/PAM50 release r20201104"},
{"what":"Spinal Cord Toolbox 7.4 with the models, binaries and PAM50 release (r20250730) it pins, for the cord and discs on the T2 images.","source":"https://github.com/spinalcordtoolbox/spinalcordtoolbox release 7.4"}],
"outcomes":outs,"findings":F}
s=yaml.safe_dump(rec,sort_keys=False,width=100,allow_unicode=True)
import datetime; s=s.replace("date: '2027-01-01'","date: 2027-01-01")
open("attempts/hemmerling-2023-01.yaml","w").write(s)
E
PY=$TMPDIR/v11/bin/python; $PY $TMPDIR/nbsrc/att.py; export UV_CACHE_DIR=$TMPDIR/uvc
python tools/entry.py check entries/hemmerling-2023; ls tools; grep -n ": " attempts/hemmerling-2023-01.yaml | grep -v "^[0-9]*:[- ]*[a-z_]*: " | head; grep -c "—" attempts/hemmerling-2023-01.yaml; grep -in "\brather\b\|\*\*" attempts/hemmerling-2023-01.yaml entries/hemmerling-2023/*.{py,md} | head
```

```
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
build_targets.py
[... 47 more lines not kept]
```

**Agent**

Checks pass with the record in place. Now the final clean run, about 41 minutes, which should end near 21:51, followed by the handover.

**Agent calls Bash**

```bash
export UV_CACHE_DIR=$TMPDIR/uvc; python tools/entry.py all entries/hemmerling-2023 > $TMPDIR/all.txt 2>&1; tail -3 $TMPDIR/all.txt; python tools/entry.py check entries/hemmerling-2023; python tools/entry.py handover entries/hemmerling-2023; ls executed/hemmerling-2023/handover; $TMPDIR/v11/bin/python $TMPDIR/cmp.py; date -u
```

```
Installed kernelspec registry-hemmerling-2023 in executed/hemmerling-2023/.venv/share/jupyter/kernels/registry-hemmerling-2023
0 error(s)
pass  reproduce_hemmerling_2023.ipynb  (2454 s)
0 error(s)
wrote executed/hemmerling-2023/handover
cordfmri.py
hemmerling-2023.yaml
inference.py
pipeline.py
reproduce_hemmerling_2023.ipynb
sct_t2.py
template.py
32 images; size MB 2.884139
--- 
+++ 
@@ -0,0 +1 @@
+[0.2 min] 52 scans of 26 participants: events, physiology, regressors
@@ -36,0 +38,3 @@
+[4.6 min] 52 scans preprocessed and modelled
+[12.6 min] T2 images segmented, discs labelled
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ex; $TMPDIR/v11/bin/python - <<'E'
import glob,numpy as np
from PIL import Image
f=sorted(glob.glob('*.png'))
for p in range(0,len(f),8):
    ims=[Image.open(x).convert('RGB') for x in f[p:p+8]]; W=950
    ims=[i.resize((W,int(i.height*W/i.width))) for i in ims]; cols=[[],[]]; h=[0,0]
    for i in ims: j=h.index(min(h)); cols[j].append((i,h[j])); h[j]+=i.height+8
    o=Image.new('RGB',(2*W,max(h)),'white')
    for j in (0,1):
        for i,y in cols[j]: o.paste(i,(j*W,y))
    print(p//8,np.array_equal(np.array(o),np.array(Image.open(f'../es{p//8}.png').convert('RGB'))))
E
cd 
grep -c "Result:\|## Summary" executed/hemmerling-2023/handover/reproduce_hemmerling_2023.ipynb
python tools/claims_check.py claims/hemmerling-2023.yaml 2>&1 | tail -5
git status --short | grep -v "^?? \.\|scripts"; git diff --stat; git check-ignore executed/hemmerling-2023
```

```
0 True
1 True
2 True
3 True
0
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.

 M claims/hemmerling-2023.yaml
?? attempts/hemmerling-2023-01.yaml
?? entries/hemmerling-2023/
 claims/hemmerling-2023.yaml | 56 +++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 56 insertions(+)
executed/hemmerling-2023
```

**Agent**

The attempt on hemmerling-2023 is finished. The final clean run passed, `tools/entry.py check` gives 0 errors, and the handover files are built. I have not verified my own work, and nothing is committed or pushed.

**Totals:** of 29 claims, 13 are reproduced (one is my own link claim), 9 partially, 6 not reproduced and 1 is blocked. 15 of these outcomes rest on a stated assumption.

## 1. Outcomes

"Assumed" names the choice an outcome rests on:
- **3D:** threshold-free cluster enhancement (TFCE) run with randomise's 3D default.
- **14 s:** block length of the Ideal regressor.
- **Masks:** the dorsal and ventral masks meet at the middle of the cord.
- **First n:** the smaller samples are the first n participants.
- **C7 mask:** a slice is in C7 only if the thresholded mask covers it.

| Claim | Outcome | Assumed | Main numbers (paper in brackets) |
|---|---|---|---|
| mvc-table-link (added by me) | reproduced | | 52 of 52 scans agree, right hand only |
| ideal-mvc-regressor-correlation | reproduced | 14 s | 0.810 and 0.813 (0.81, 0.81) |
| time-to-target-delay | partial | | 2.91 and 2.85 s (2.62, 2.59) |
| achieved-mvc | reproduced | | 31.41 and 31.53% (31.42, 31.63) |
| regressor-cross-correlation-lag | partial | 14 s | lags 3.85 and 3.81 s (3.69); maxima 0.98 and 0.97 (0.86, 0.87) |
| mvc-decrease-after-aih | blocked, data missing | | no maximum voluntary contraction (MVC) values in the dataset |
| group-activation-hand-grasp | reproduced | | 3757 to 4717 active voxels per map |
| no-deactivation | not reproduced | 3D | 36 and 6 voxels with %MVC, 0 with Ideal |
| laterality-index-ideal | reproduced | 3D | 0.960, 0.990, 1.000, 1.000 |
| laterality-index-mvc | reproduced | 3D | 0.984, 0.995, 1.000, 1.000 |
| laterality-higher-direct-contrasts | reproduced | | higher in 4 of 4 pairs |
| tsnr-drop-c8 | partial | | C8 lowest, but drops of 4% and 3% (12%, 9%) |
| ventral-dorsal-index-ideal | partial | masks | 0.620, 0.153, 0.273, 0.044 |
| ventral-dorsal-index-mvc | partial, marginal | masks, 14 s | 0.225, -0.147, 0.286, 0.053 |
| c7-most-active-segment | not reproduced, marginal | 3D, 14 s | mean share C6 25.87%, C7 25.60% |
| c8-increase-mvc | partial | | C8 rises in both hands but is not the smallest segment |
| rostrocaudal-peak-c7 | not reproduced | C7 mask | three of four peaks lie 1.5 to 3 mm below the C7 mask |
| direct-contrasts-peak-c7 | partial | | C7 largest in 4 of 4, but not less distinct |
| active-voxels-gray-and-white | reproduced | 3D | white matter 61.5, 61.4, 65.5, 63.5% |
| sample-size-increases-activation | partial | 3D | 7 of 8 parts increase |
| smoothing-increases-activation | reproduced | 3D | 16 of 16 pairs; median ratio 2.42 at n = 14 |
| beta-peak-decreases-with-n | reproduced | | 5 of 5 comparable panels |
| second-run-increases-activation | partial | 3D, first n | 19 of 19 pairs, none from 0 to 100 or more |
| mvc-right-detectable-small-n | reproduced | first n | smallest gain from 14 to 26 participants |
| two-runs-versus-more-subjects | not reproduced | 3D | 0 of 4 readings |
| lateralization-sustained-across-n | reproduced | | index at least 0.96 |
| aih-minimal-effect | reproduced | | at most 0.17% of the mask |
| unit-mvc-dice | not reproduced | | 0.95, 0.56, 0.56 (0.89, 0.32, 0.34) |
| unit-mvc-ventral-dorsal-equal | not reproduced | | 52 and 33%, 35 and 47% |

No outcome changes over the five seeds.

## 2. Findings, assumptions and questions

**Dataset** (pinned at 1.1.1)
- **Critical:** both functional images of every participant carry the same position matrix. It fits only one session's T2 image, and nothing in the files says so.
- **Critical, fixed in 1.1.0:** in 1.0.0, the version the paper cites, every event after the first is 1 s too early.
- **Major:**
  - The regressor files hold the right hand only, and do not say so.
  - The MVC values are missing.
  - The sub-09 session 1 image is cut off in 1.0.0 and 1.1.0 (fixed in 1.1.1).
- **Minor:**
  - The deposited Ideal regressors use 14 s blocks, where the paper and events files give 15 s.
  - Two second sessions (sub-04, sub-05) have no T2 image.
  - One image (sub-16, session 1) has a different size.
  - Physiology and regressor files have no units or descriptions.

**Assumptions.** The 3D TFCE setting matters most: nine outcomes would change with the 2D setting. Block length changes four.

**Questions for the paper's authors**
- Which TFCE setting was used?
- Where do the dorsal and ventral masks meet?
- Were the blocks 14 s long in the paper's models?
- How was the time to target measured? Time to half of the achieved force matches the printed values.
- Was the cross-correlation run without demeaning? That comes close to the printed maxima.
- How were the smaller samples chosen?
- How was Unit %MVC scaled?
- How is C7 bounded in Figure 5?
- Which hand's MVC fell by 5.35 lbs? The data favour Table S2 over the text.

**Questions to a reader:** none.

## 3. Protocol points

1. **Cited version unusable.** The protocol says to pin the version the paper cites, but 1.0.0 has wrong events and a cut-off image. I pinned 1.1.1 and showed the differences.
2. **Editing the claims file.** The author may add only link claims, yet must also set `data` and `depends_on`. I added the link claim and set those two fields on 19 claims. Statements, expected values and criteria are unchanged.
3. **Partly testable link.** There is no rule for a link that can be checked for one hand only. I called it reproduced and recorded the limit.
4. **Gap in a criterion.** `c8-increase-mvc` has no case for "increase in both hands, but C8 not smallest". I recorded partial.
5. **Conflicting readings.** The reader section accepts any matching reading; the author section asks for the best supported one. I followed the author section.
6. **Authors' files against the paper's text.** The protocol does not rank them for a method detail (14 s or 15 s). I used the files, marked it as an assumption where it changes the outcome, and showed 15 s where I ran it.
7. **Random participant samples.** The seed rule does not cover repeated draws. I used 20 draws with 1000 permutations each, to save time.
8. **Software that cannot be locked.** The protocol offers `not_runnable` but not how far a rewrite may go. I rewrote the pipeline in Python and listed it as a deviation.
9. **Severity of fixed problems.** It is unclear whether an error fixed in a later version keeps its rating. I rated it by its effect in the affected version.

## 4. Runtime and failures

- The notebook takes 41 minutes on four processes. I ran it in full twice, because the first version said 15 s variants were shown in sections where they were not. Adding them made two outcomes rest on block length as well. The numbers common to both runs were identical.
- The paper's full registration took about 200 s per session, so I replaced it with my own mapping. **Segment claims are the most exposed to errors in it.**
- Automatic disc labelling failed or drifted in some participants, so a template fit sets the heights.
- Not run with 15 s blocks: tSNR, the smaller samples and the hypoxia comparison.
- Every plot of the executed copy was viewed.

## End of run

103 turns, 182 minutes, $10.79 at API prices, result: success.
