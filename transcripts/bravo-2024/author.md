# bravo-2024 · author · run 53329515187

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R paper entries claims attempts | head -80
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md claims/bravo-2024.yaml; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (54.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results/b5uai0pdh.txt

Preview (first 2KB):
Sat Jan  2 17:33:16 UTC 2027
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

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results/b5uai0pdh.txt",
 "allow_large": true
}
```

```
1	Sat Jan  2 17:33:16 UTC 2027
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
[... 941 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md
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
[... 438 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; nproc; free -g; df -h .; ls -R paper entries; ls claims attempts tools
```

```
<persisted-output>
Output too large (159.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results/b5s5eldtj.txt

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

**Agent calls Read**

```json
{
 "file_path": "claims/bravo-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Bravo, Glogowski, Stamatakis & Herfert (2024), "Dissonant music engages early visual
2	# processing", PNAS, doi:10.1073/pnas.2320378121, on OpenNeuro dataset ds006564.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the article as served by PubMed Central (PMC11287129, JATS XML flattened to text), with main
7	# text, Tables 1 and 2, figure legends and Materials and Methods, and the SI Appendix (PDF, 15 pages:
8	# Supplementary Methods, Figures S1 to S3, Tables S1 to S6). Not supplied: the images of Figures 1 to 4.
9	# Their findings are stated in the Results and Table 2, and no value was read from those figures.
10	# Code: the paper links no analysis code. It names SPM12, the WFU PickAtlas toolbox and, for the
11	# stimuli, the MIDI Toolbox, which are general tools. So no open detail is settled by code. The paper
12	# says that "model specification timings are available together with the fMRI data in the figshare
13	# repository" (10.6084/m9.figshare.21345240.v1, one 13 GB archive). That archive was not opened.
14	# Seen of the dataset: no data and no listing of its files. The registry's record of the match between
15	# paper and dataset (papers/match/openneuro-ds006564.yaml) was read. It says that the dataset is the
16	# first author's deposit and lists 43 subjects against the paper's 38. Only O6 below mentions this.
17	#
18	# Data the paper used (Materials and Methods; Fig. 4 legend; SI Appendix).
19	# - 38 healthy right-handed native German speakers (18 female, 20 male, mean age 27 +/- 4), none a
20	#   professional musician. A separate prestudy (n = 8) is not part of the results.
[... 761 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; head -c 30000 docs/archives/openneuro.md; nproc; free -g; df -h .; ls -R paper; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -250; ls papers; cat papers/datasets/bravo-2024.yaml papers/match/openneuro-ds006564.yaml; ls papers/author-notes questions schemas tools | head -80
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
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json
q='{snapshot(datasetId:"ds006564",tag:"1.0.1"){files(recursive:true){filename size annexed id urls}}}'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
fs=r["data"]["snapshot"]["files"]
json.dump(fs,open(__import__("os").environ["TMPDIR"]+"/w/files.json","w"))
print(len(fs),sum(f["size"] or 0 for f in fs)/1e9)
for f in fs:
    n=f["filename"]
    if not n.startswith("sub-") or "sub-01" in n or "sub-02/" in n: print(n,f["size"])
E
python3 -c "import requests" || pip install requests -q; python3 $TMPDIR/w/ls.py; which uv python3; python3 -V
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
ERROR: Could not install packages due to an OSError: [Errno 30] Read-only file system: '/home/runner/.local/bin/idna'

Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json
ModuleNotFoundError: No module named 'requests'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
Python 3.13.18
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && export UV_CACHE_DIR=$TMPDIR/uvc; uv venv -q v && VIRTUAL_ENV=$PWD/v uv pip install -q requests numpy scipy pandas nibabel nilearn matplotlib fsspec aiohttp statsmodels numba 2>&1 | tail -3; v/bin/python ls.py | head -80; echo $TMPDIR; v/bin/python - <<'E'
import json,os,collections,re
fs=json.load(open("files.json"))
c=collections.Counter(re.sub(r"\d+","#",f["filename"]) for f in fs); print(c)
E
```

**Agent calls Bash**

```bash
cat paper/10.1073-pnas.2320378121.txt | cut -c1-3000 | sed -n 1,420p
```

**Agent calls Bash**

```bash
ls $TMPDIR/w; which pdftotext; cd $TMPDIR/w; VIRTUAL_ENV=$PWD/v UV_CACHE_DIR=$TMPDIR/uvc uv pip install -q pypdf; v/bin/python -I -c "
import pypdf,sys
for p in pypdf.PdfReader(sys.argv[1]).pages: print(p.extract_text())" paper/10.1073-pnas.2320378121.supp-pnas.2320378121.sapp.pdf
```

```
564 12.830151696
CHANGES 87
dataset_description.json 1695
.gitattributes 538
README.txt 5671
sub-02/func/sub-02_task-natkandinski_bold.json 162
sub-02/func/sub-02_task-natkandinski_bold.nii.gz 29244033
sub-02/func/sub-02_task-natpov_bold.json 156
sub-02/func/sub-02_task-natpov_bold.nii.gz 35035807
sub-02/func/sub-02_task-natrestpendulous_bold.json 166
sub-02/func/sub-02_task-natrestpendulous_bold.nii.gz 104267186
sub-02/func/sub-02_task-natrorschach_bold.json 162
sub-02/func/sub-02_task-natrorschach_bold.nii.gz 24372133
sub-02/func/sub-02_task-natseti_bold.json 157
sub-02/func/sub-02_task-natseti_bold.nii.gz 71886862
sub-02/func/sub-02_task-nattunnel_bold.json 159
sub-02/func/sub-02_task-nattunnel_bold.nii.gz 34979408
sub-02/anat/sub-02_T1w.nii.gz 6216776
sub-01/func/sub-01_task-natkandinski_bold.json 162
sub-01/func/sub-01_task-natkandinski_bold.nii.gz 28928000
[... 15 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/10.1073-pnas.2320378121.txt | sed -n '420,900p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -v '^ *$' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results/b08tvyfhx.txt | head -c 28000
```

```
files.json
ls.py
v
Ignoring wrong pointing object 39 0 (offset 0)
Ignoring wrong pointing object 44 0 (offset 0)
Ignoring wrong pointing object 60 0 (offset 0)
Ignoring wrong pointing object 62 0 (offset 0)
Ignoring wrong pointing object 69 0 (offset 0)
Ignoring wrong pointing object 71 0 (offset 0)
1 
Supporting Information for 
Dissonant music engages early visual processing. 
Fernando Bravo, Jana Glogowski, Emmanuel Andreas Stamatakis, Kristina Herfert 
Corresponding author: Fernando Bravo  
Email: [removed: an e-mail address] 
This PDF file includes: 
Supplementary Methods 
Supplementary Results 
Figures S1 to S3 
Tables S1 to S6  
[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g.py <<'E'
import json,sys,requests
fs={f["filename"]:f for f in json.load(open("files.json"))}
for n in ["CHANGES","dataset_description.json","README.txt","sub-01/func/sub-01_task-natrestpendulous_bold.json",".datalad/config"]:
    print("=====",n,fs[n]["urls"][0]); print(requests.get(fs[n]["urls"][0]).text)
import collections
c=collections.Counter()
for n,f in fs.items():
    if "pendulous_bold.json" in n: c[f["id"]]+=1
    if "pendulous_bold.nii" in n: print(n,f["size"],f["id"][:60])
print(c)
E
v/bin/python g.py
```

```
===== CHANGES https://s3.amazonaws.com/openneuro.org/ds006564/CHANGES?versionId=jNOh0o_eMUMfm1pSvQmr.H0evxuPPkkh
1.0.1 2026-04-16
  - Anatomical files updated
1.0.0 2025-08-18
  - Updated ReadMe file

===== dataset_description.json https://s3.amazonaws.com/openneuro.org/ds006564/dataset_description.json?versionId=zBSZIwUAi30g9J8pcVZK8uCa3COoslQe
{
    "Name": "Naturalistic fMRI Dataset (film with controlled musical information)",
    "BIDSVersion": "1.8.0",
    "DatasetType": "raw",
    "Authors": [
        "Fernando Bravo"
    ],
    "Acknowledgements": "We thank Christine Ahrends, Katharina Pitt, and Aya Keller for help with data collection.",
    "License": "CC0",
    "Funding": [
        "This project was made possible through the support from Queens’ College Cambridge (Walker Studentship to F.B.), the Andrea von Braun Stiftung, and Zukunftskonzept at TU Dresden (Exzellenzinitiative of the Deutsche Forschungsgemeinschaft)."
    ],
    "HowToAcknowledge": "How to cite: \nBravo F (2025). Naturalistic fMRI Dataset (film with controlled musical information). OpenNeuro. [Dataset] doi:10.18112/openneuro.ds006564.v1.0.0\n\nConsider also citing this paper: Bravo F, Glogowski J, Stamatakis EA, Herfert K (2024) Dissonant music engages early visual processing. Proc Natl Acad Sci USA 121:e2320378121. \n",
[... 148 more lines not kept]
```

**Agent**

The README puts the timings, the paradigm version and the ratings in an external Google Sheet, and the dataset has no events files. I'm checking that sheet and the paper's figshare deposit.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > h.py <<'E'
import requests
for a in ["21345240","24710442"]:
    for v in ["/versions/1","/versions/2",""]:
        r=requests.get(f"https://api.figshare.com/v2/articles/{a}{v}")
        print(a,v,r.status_code)
        if r.ok:
            j=r.json(); print(j.get("title"),j.get("doi"),j.get("description","")[:1500]); 
            for f in j.get("files",[]): print({k:f.get(k) for k in("id","name","size","download_url","computed_md5")})
b="https://docs.google.com/spreadsheets/d/1RtUboA4nd4tg-X9HG_LaLM2eXA8GFAXzZ7xLzVXM2zE/export?format=csv&gid="
for g in ["1356882045","2013130588","127456479"]:
    r=requests.get(b+g,timeout=60); print("=====",g,r.status_code,r.headers.get("content-type"),len(r.content)); print(r.text[:6000])
E
v/bin/python h.py
```

```
21345240 /versions/1 200
We see what we hear 10.6084/m9.figshare.21345240.v1 <p>fMRI data</p>
{'id': 41385375, 'name': 'fMRI_Data.zip', 'size': 13034313177, 'download_url': 'https://ndownloader.figshare.com/files/41385375', 'computed_md5': '6f4d6dd97c6df4bb0964858d3681deae'}
21345240 /versions/2 404
21345240  200
We see what we hear 10.6084/m9.figshare.21345240.v1 <p>fMRI data</p>
{'id': 41385375, 'name': 'fMRI_Data.zip', 'size': 13034313177, 'download_url': 'https://ndownloader.figshare.com/files/41385375', 'computed_md5': '6f4d6dd97c6df4bb0964858d3681deae'}
24710442 /versions/1 200
We see what we hear: dissonant music engages early visual processing. (Supplementary information: audiovisual stimuli) 10.6084/m9.figshare.24710442.v1 <p dir="ltr"><b>Experimental stimuli.</b></p><p dir="ltr">During the present fMRI study, thirty-eight subjects watched the same short-film with controlled consonant or dissonant music, in randomized order. Prior to the start of the audio-visual film clip subjects were instructed to “think about the intentions of the main character in the following film clip”. Following the clip participants were asked to rate the valence of the movie character’s intentions on a scale ranging from one (good intentions) to four (bad intentions). Two control conditions were included; i) visual alone category (i.e., film clip with no soundtrack but same instruction as above) and, ii) film clip with an instruction to describe the “physical” appearance of the character, to control for multimodal sensory processing, working memory and attentional demands of the task, without cueing subjects to attend specifically to mental states. </p><p dir="ltr"><i>Audiovisual stimuli:</i></p><p dir="ltr">SI Video_consonance: audiovisual stimuli employed for the consonant condition. </p><p dir="ltr">SI Video_dissonance: Audiovisual stimuli employed for the dissonant condition. </p><p dir="ltr"><br></p><p dir="ltr"><br></p>
{'id': 43416234, 'name': '01_SI Video_consonance.mp4',
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > z.py <<'E'
import fsspec,zipfile,json,collections,re
f=fsspec.open("https://ndownloader.figshare.com/files/41385375",block_size=2**20).open()
z=zipfile.ZipFile(f); L=z.infolist(); print(len(L))
json.dump([(i.filename,i.file_size,i.compress_size,i.header_offset) for i in L],open("zip.json","w"))
c=collections.Counter(re.sub(r"\d+","#",i.filename) for i in L)
for k,v in list(c.items())[:150]: print(v,k)
for i in L:
    if not re.search(r"\.(nii|img|hdr|gz)$",i.filename) and not i.is_dir(): print(i.filename,i.file_size)
E
timeout 300 v/bin/python z.py | head -250
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
import pandas as pd
b="https://docs.google.com/spreadsheets/d/1RtUboA4nd4tg-X9HG_LaLM2eXA8GFAXzZ7xLzVXM2zE/export?format=csv&gid="
d=pd.read_csv(b+"1356882045"); print(d.shape)
print(d[["fMRI code","Mus Train","Gender","Version","Cons_Pend_scan","Cons_Pend","Diss_Pend_scan","Diss_Pend","Valone_Pend_S","Valone_Pend","General Notes","COMMENTS"]].to_string())
E
v/bin/python b.py
```

```
16760
1 fMRI_Data/
1 __MACOSX/._fMRI_Data
1 fMRI_Data/.DS_Store
1 __MACOSX/fMRI_Data/._.DS_Store
38 fMRI_Data/#_EPIs/
38 fMRI_Data/#_T#/
1 __MACOSX/fMRI_Data/._#_T#
1 __MACOSX/fMRI_Data/._#_EPIs
38 fMRI_Data/#_EPIs/.DS_Store
38 __MACOSX/fMRI_Data/#_EPIs/._.DS_Store
15314 fMRI_Data/#_EPIs/swarf#_#-#-#-#-#.nii
806 __MACOSX/fMRI_Data/#_EPIs/._swarf#_#-#-#-#-#.nii
22 fMRI_Data/#_EPIs/Timings_Design_matrix_A.tsv
22 __MACOSX/fMRI_Data/#_EPIs/._Timings_Design_matrix_A.tsv
5 fMRI_Data/#_T#/c#cs#_#-#-#-#-#.nii
190 fMRI_Data/#_T#/c#s#_#-#-#-#-#.nii
1 fMRI_Data/#_T#/centering_s#_#-#-#-#-#.mat
1 fMRI_Data/#_T#/cs#_#-#-#-#-#.nii
1 fMRI_Data/#_T#/cs#_#-#-#-#-#_seg#.mat
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hd.py <<'E'
import json,fsspec,gzip,nibabel as nib,io
from concurrent.futures import ThreadPoolExecutor
fs={f["filename"]:f for f in json.load(open("files.json"))}
def h(n):
    f=fsspec.open(fs[n]["urls"][0],block_size=2**16).open(); raw=f.read(65536)
    import zlib; d=zlib.decompressobj(31).decompress(raw)
    hd=nib.Nifti1Header.from_fileobj(io.BytesIO(d[:352+0])) if 0 else nib.Nifti1Image.from_bytes if 0 else nib.Nifti1Header(d[:348])
    return n,hd
ns=sorted(n for n in fs if "pendulous_bold.nii" in n or "T1w" in n)
for n,x in ThreadPoolExecutor(8).map(h,ns):
    print(n.split("/")[-1],x.get_data_shape(),[round(float(v),2) for v in x["pixdim"][1:5]],x.get_data_dtype(),int(x["qform_code"]),int(x["sform_code"]),x.get_best_affine().round(1).tolist() if n[4:6] in("01","02","30") else "",bytes(x["descrip"]).strip(b"\0"),int(x["slice_code"]),float(x["slice_duration"]))
E
v/bin/python hd.py
```

```
<persisted-output>
Output too large (33.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results/bn6p8r0m7.txt

Preview (first 2KB):
(61, 58)
                                                                                                                        fMRI code       Mus Train  Gender                                          Version  Cons_Pend_scan                                 Cons_Pend  Diss_Pend_scan  Diss_Pend           Valone_Pend_S  Valone_Pend                                                                                                                                                                     General Notes                                           COMMENTS
0                                                                                                                          100001           >6 y.     1.0                                                A           165.0                                         7           245.0        9.0                     322          8.0                                                                                                                                                                               NaN                                                NaN
1                                                                                                                          100002           >6 y.     1.0                                                A           169.0                                         8           245.0        9.0                     322          9.0                                                                                                                                                                               NaN                                                NaN
...
</persisted-output>
Shell cwd was reset to
```

```
sub-01_T1w.nii.gz (157, 189, 156) [1.0, 1.0, 1.0, 0.0] float32 2 2 [[-1.0, 0.0, 0.0, 78.0], [0.0, 1.0, 0.0, -112.0], [0.0, 0.0, 1.0, -70.0], [0.0, 0.0, 0.0, 1.0]] b'2203.6-dirty 2022-09-08T15:38:56+01:00' 0 0.0
sub-01_task-natrestpendulous_bold.nii.gz (53, 63, 52, 403) [3.0, 3.0, 3.0, 2.0] uint16 2 2 [[-3.0, 0.0, 0.0, 78.0], [0.0, 3.0, 0.0, -112.0], [0.0, 0.0, 3.0, -70.0], [0.0, 0.0, 0.0, 1.0]] b'Warped - conv(6,6,6)' 0 0.0
sub-02_T1w.nii.gz (157, 189, 156) [1.0, 1.0, 1.0, 0.0] float32 2 2 [[-1.0, 0.0, 0.0, 78.0], [0.0, 1.0, 0.0, -112.0], [0.0, 0.0, 1.0, -70.0], [0.0, 0.0, 0.0, 1.0]] b'2203.6-dirty 2022-09-08T15:38:56+01:00' 0 0.0
sub-02_task-natrestpendulous_bold.nii.gz (53, 63, 52, 403) [3.0, 3.0, 3.0, 2.0] uint16 2 2 [[-3.0, 0.0, 0.0, 78.0], [0.0, 3.0, 0.0, -112.0], [0.0, 0.0, 3.0, -70.0], [0.0, 0.0, 0.0, 1.0]] b'Warped - conv(6,6,6)' 0 0.0
sub-03_T1w.nii.gz (157, 189, 156) [1.0, 1.0, 1.0, 0.0] float32 2 2  b'2203.6-dirty 2022-09-08T15:38:56+01:00' 0 0.0
sub-03_task-natrestpendulous_bold.nii.gz (53, 63, 52, 403) [3.0, 3.0, 3.0, 2.0] uint16 2 2  b'Warped - conv(6,6,6)' 0 0.0
sub-04_T1w.nii.gz (157, 189, 156) [1.0, 1.0, 1.0, 0.0] float32 2 2  b'2203.6-dirty 2022-09-08T15:38:56+01:00' 0 0.0
sub-04_task-natrestpendulous_bold.nii.gz (53, 63, 52, 403) [3.0, 3.0, 3.0, 2.0] uint16 2 2  b'Warped - conv(6,6,6)' 0 0.0
sub-05_T1w.nii.gz (157, 189, 156) [1.0, 1.0, 1.0, 0.0] float32 2 2  b'2203.6-dirty 2022-09-08T15:38:56+01:00' 0 0.0
sub-05_task-natrestpendulous_bold.nii.gz (53, 63, 52, 403) [3.0, 3.0, 3.0, 2.0] uint16 2 2  b'Warped - conv(6,6,6)' 0 0.0
sub-06_T1w.nii.gz (157, 189, 156) [1.0, 1.0, 1.0, 0.0] float32 2 2  b'2203.6-dirty 2022-09-08T15:38:56+01:00' 0 0.0
sub-06_task-natrestpendulous_bold.nii.gz (53, 63, 52, 403) [3.0, 3.0, 3.0, 2.0] uint16 2 2  b'Warped - conv(6,6,6)' 0 0.0
sub-07_T1w.nii.gz (157, 189, 156) [1.0, 1.0, 1.0, 0.0] float32 2 2  b'2203.6-dirty 2022-09-08T15:38:56+01:00' 0 0.0
sub-07_task-natrestpendulous_bold.nii.gz (53, 63, 52, 403) [3.0, 3.0, 3.0, 2
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; sed -n 1,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results/bn6p8r0m7.txt | sed 's/  */ /g;s/NaN/-/g'; cat > t.py <<'E'
import fsspec,zipfile,hashlib,re,collections
f=fsspec.open("https://ndownloader.figshare.com/files/41385375",block_size=2**20).open()
z=zipfile.ZipFile(f); H=collections.defaultdict(list)
for i in z.infolist():
    if re.match(r"fMRI_Data/.*Timings.*tsv",i.filename):
        b=z.read(i); H[hashlib.md5(b).hexdigest()].append(i.filename); last=b
        if len(H[hashlib.md5(b).hexdigest()])==1: print(i.filename); print(b.decode("utf8","replace"))
print({k:len(v) for k,v in H.items()},H)
s=[i for i in z.infolist() if "01_EPIs/swarf" in i.filename and not i.filename.startswith("__")]; print(len(s),s[0],s[-1])
c=collections.Counter(re.match(r"fMRI_Data/(\d+)_EPIs/swarf",i.filename).group(1) for i in z.infolist() if re.match(r"fMRI_Data/(\d+)_EPIs/swarf",i.filename)); print(c)
E
time v/bin/python t.py
```

```
Sat Jan  2 17:34:33 UTC 2027
(61, 58)
 fMRI code Mus Train Gender Version Cons_Pend_scan Cons_Pend Diss_Pend_scan Diss_Pend Valone_Pend_S Valone_Pend General Notes COMMENTS
0 100001 >6 y. 1.0 A 165.0 7 245.0 9.0 322 8.0 - -
1 100002 >6 y. 1.0 A 169.0 8 245.0 9.0 322 9.0 - -
2 100003 >6 y. 1.0 A 167.0 9 244.0 8.0 322 9.0 - -
3 100004 0 y. 2.0 A 169.0 9 245.0 9.0 326 9.0 Too high volume for Aliens' task -
4 100005 >6 2.0 A 169.0 8 245.0 9.0 324 9.0 - -
5 100006 4-6 y. 2.0 A 169.0 7 244.0 9.0 322 8.0 Only heard from left side FLIPPED IN TUNNEL AND WATER (PROBLEM W/AMBIGUOUS)
6 100007 1-3 y. 1.0 A 167.0 9 244.0 10.0 322 9.0 - -
7 100008 >6 y. 2.0 A 167.0 8 246.0 10.0 326 8.0 Paradigm until POV visual or control (not complete) -
8 100009 >6 y. 1.0 A 168.0 8 244.0 9.0 322 9.0 - -
9 100010 >6 y. 2.0 B 245.0 10 168.0 10.0 323 9.0 NOTE: last kandinski trial order was not counterbalanced (oscurobrillo, sinconcontraste, B&Wsaturated) -
10 100011 >6 y. 1.0 A 167.0 7 244.0 9.0 322 9.0 - -
11 100012 1-3 1.0 B 244.0 7 168.0 9.0 322 9.0 NOTE: Paradigm started 3 scans later (correct for this in design matrix). NOTE: last kandinski trial order was not counterbalanced (oscurobrillo, sinconcontraste, B&Wsaturated) -
12 100013 0 1.0 B 247.0 9 170.0 10.0 324 9.0 NOTE: last kandinski trial order was not counterbalanced (oscurobrillo, sinconcontraste, B&Wsaturated) -
13 100014 4-6 2.0 B 247.0 7 169.0 8.0 322 10.0 Motion artifacts very probable -
14 100015 >6 1.0 B 244.0 7 169.0 9.0 321 8.0 From here onwards SETi volume set to -7db -
15 100016 0 1.0 B 244.0 8 168.0 8.0 321 9.0 - -
16 100017 >6 y. 1.0 B 244.0 7 168.0 7.0 322 7.0 Musician -
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b2.py <<'E'
import pandas as pd,json,re,numpy as np
b="https://docs.google.com/spreadsheets/d/1RtUboA4nd4tg-X9HG_LaLM2eXA8GFAXzZ7xLzVXM2zE/export?format=csv&gid=1356882045"
d=pd.read_csv(b).iloc[:43]
d["s"]=d["fMRI code"].astype(int)-100000
keep={int(re.match(r"fMRI_Data/(\d+)_EPIs",i[0]).group(1)):("A" if "_A.tsv" in i[0] else "B") for i in json.load(open("zip.json")) if "fMRI_Data/" in i[0] and i[0].startswith("fMRI") and "Timings" in i[0]}
d["in38"]=d.s.isin(keep); print("version agree",all(d.set_index("s").Version[s]==v for s,v in keep.items()))
for nm,x in (("38",d[d.in38]),("43",d)):
    r=x[["Diss_Pend","Valone_Pend","Cons_Pend"]].astype(float)-6
    print(nm,len(r),r.isna().sum().tolist(),r.mean().round(3).tolist(),r.std().round(3).tolist())
print(d[d.in38].Gender.value_counts())
E
v/bin/python b2.py & 
(curl -sL "https://api.github.com/search/repositories?q=AAL+atlas+nifti" | v/bin/python -c "import json,sys;[print(r['full_name'],r['description']) for r in json.load(sys.stdin).get('items',[])[:15]]") &
(curl -sI "https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz" | head -5; curl -sI https://raw.githubusercontent.com/neurolabusc/MRIcron/master/distro/templates/aal.nii.gz | head -3; curl -sL "https://api.github.com/repos/brainspaces/aal116/contents" | grep '"name"\|message'; curl -sL "https://api.github.com/search/repositories?q=pickatlas" | grep full_name; curl -sL "https://api.github.com/repos/spm/spm12/commits?per_page=1" | grep '"sha"' | head -1; curl -sL "https://api.github.com/repos/neurolabusc/MRIcroGL/git/trees/master?recursive=1" | grep -i aal ; curl -sL "https://api.github.com/repos/rordenlab/MRIcroGL/git/trees/master?recursive=1" | grep -i 'aal' ) &
wait
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; for r in PICKATLAS/pickatlas TiantianChenUoMNeuroimaging/thesis-fmri-spm12-r7771; do b=$(curl -sL https://api.github.com/repos/$r | grep -m1 default_branch | cut -d'"' -f4); curl -sL "https://api.github.com/repos/$r/commits?per_page=1" | grep -m1 '"sha"'; curl -sL "https://api.github.com/repos/$r/git/trees/$b?recursive=1" > t.json; grep -i 'path.*aal' t.json | head -20; grep -c path t.json; done
curl -sL "https://api.github.com/repos/rordenlab/MRIcroGL/commits?per_page=1" | grep -m1 '"sha"'
curl -sL "https://api.github.com/repos/rordenlab/MRIcroGL/git/trees/master?recursive=1" | grep -i 'atlas/' | head -40
curl -sL "https://api.github.com/search/code?q=filename:aal_MNI_V4" | head -5
curl -sL "https://api.github.com/repos/spm/spm12/git/trees/main?recursive=1" | grep -E 'spm_(est_smoothness|P_RF|nlsi_GN|fx_fmri|gx_fmri|BMS|dcm_estimate|dcm_fmri_priors|dcm_bma|int|reml|Ce|peb_ppi|get_bf|hrf|ECdensity|resels_vol|regions|hdm_priors|global|spm|PEB|Volterra|Q).m"'
```

Result: the fetched text is not kept.

**Agent**

SPM12's own source is readable on GitHub, so I can port its algorithms (GLM, ReML, random field theory, PPI, DCM, BMS) from the code itself.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/spm; cd $TMPDIR/spm; for f in spm_est_smoothness spm_P_RF spm_nlsi_GN spm_fx_fmri spm_gx_fmri spm_BMS spm_dcm_estimate spm_dcm_fmri_priors spm_dcm_bma spm_int spm_reml spm_Ce spm_peb_ppi spm_hrf spm_ECdensity spm_resels_vol spm_regions spm_hdm_priors spm_global spm_spm spm_PEB spm_Volterra spm_Q spm_est_non_sphericity spm_fMRI_design spm_get_ons spm_dx spm_bireduce spm_diff spm_fmri_spm_ui spm_dcm_fmri_check spm_dcm_specify_ui spm_dctmtx spm_filter spm_getSPM spm_VOI spm_lotka_volterra spm_gamma_exceedance spm_dirichlet_exceedance spm_logdet; do curl -sfL -o $f.m https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/$f.m & done; wait; wc -l *.m
strip(){ sed -E '/^\s*%/d;/^\s*$/d' $1.m; echo "#### end $1"; }
for f in spm_hrf spm_ECdensity spm_P_RF spm_resels_vol spm_est_smoothness spm_Ce spm_reml spm_est_non_sphericity spm_global spm_filter spm_get_ons; do echo "#### $f"; strip $f; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/spm; strip(){ sed -E '/^\s*%/d;/^\s*$/d' $1.m; echo "#### end $1"; }
for f in spm_nlsi_GN spm_fx_fmri spm_gx_fmri spm_dcm_estimate spm_dcm_fmri_priors spm_int spm_hdm_priors; do echo "#### $f"; strip $f; done
```

```
#### spm_nlsi_GN
function [Ep,Cp,Eh,F,L,dFdp,dFdpp] = spm_nlsi_GN(M,U,Y)
try, M.nograph; catch, M.nograph = 0;   end
try, M.noprint; catch, M.noprint = 0;   end
try, M.Nmax;    catch, M.Nmax    = 128; end
if ~M.nograph
    Fsi = spm_figure('GetWin','SI');
end
try
    M.IS;
catch
    M.IS = 'spm_int';
end
try
    y  = Y.y;
catch
    y  = Y;
end
try
    try
[... 798 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/spm; strip(){ sed -E '/^\s*%/d;/^\s*$/d' $1.m; echo "#### end $1"; }
for f in spm_BMS spm_dcm_bma spm_peb_ppi spm_regions spm_PEB spm_dirichlet_exceedance; do echo "#### $f"; strip $f; done; strip spm_dcm_specify_ui | tail -120; cat spm_spm.m | sed -n '/^%-Get masking/,$p' | sed -E '/^\s*%/d;/^\s*$/d' | head -230
```

```
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results/bncx35f9g.txt

Preview (first 2KB):
#### spm_BMS
function [alpha,exp_r,xp,pxp,bor] = spm_BMS (lme, Nsamp, do_plot, sampling, ecp, alpha0)
if nargin < 2 || isempty(Nsamp)
    Nsamp = 1e6;
end
if nargin < 3 || isempty(do_plot)
    do_plot = 0;
end
if nargin < 4 || isempty(sampling)
    sampling = 0;
end
if nargin < 5 || isempty(ecp)
    ecp = 1;
end
Ni      = size(lme,1);  % number of subjects
Nk      = size(lme,2);  % number of models
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/spm; date -u; strip(){ sed -E '/^\s*%/d;/^\s*$/d' $1.m; echo "#### end $1"; }
strip spm_peb_ppi | sed -n '90,420p'
```

```
Sat Jan  2 17:36:35 UTC 2027
    else
        try
            VOI = varargin{3};
            p   = load(deblank(VOI(1,:)),'xY');
        catch
            spm_input('physiological variable:...  ',2,'d');
            [VOI,sts] = spm_select(1,'^VOI.*\.mat$',{'select VOI'});
            if ~sts, PPI = []; return; end
            p   = load(VOI,'xY');
        end
    end
    xY(1) = p.xY;
    Sess  = SPM.Sess(xY(1).Sess);
    U.name = {};
    U.u    = [];
    U.w    = [];
    try
        Uu = varargin{4};
        for i = 1:size(Uu,1)
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/spm; strip(){ sed -E '/^\s*%/d;/^\s*$/d' $1.m; echo "#### end $1"; }
strip spm_regions | tail -130; strip spm_PEB | head -210; strip spm_dirichlet_exceedance; strip spm_dx | tail -60; strip spm_bireduce; strip spm_Q; sed -n 60,140p spm_get_bf.m; strip spm_Volterra|head -40
```

```
q(end + 1) = i;
            Con{end + 1} = SPM.xCon(i).name;
        end
    end
    if numel(Con) == 2
        warning('No F-contrast has been defined: are you sure?');
    end
    i     = spm_input('adjust data for (select contrast)','!+1','m',Con);
    xY.Ic = q(i);
end
if isfield(SPM,'Sess') && ~isfield(xY,'Sess')
    s       = length(SPM.Sess);
    if s > 1
        s   = spm_input('which session','!+1','n1',s,Inf);
    end
    xY.Sess = s;
end
xY.M = xSPM.M;
[xY, xY.XYZmm, Q] = spm_ROI(xY, xSPM.XYZmm);
try, xY = rmfield(xY,'M'); end
[... 487 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/spm; strip(){ sed -E '/^\s*%/d;/^\s*$/d' $1.m; echo "#### end $1"; }
strip spm_dcm_specify_ui | grep -n "" | sed -n '60,330p'; strip spm_dcm_bma | sed -n '60,300p'; curl -sfL https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/src/spm_resels_vol.c | sed -n '/static void resel_fun/,/^}/p'; curl -sfL https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/src/spm_resels_vol.c | wc -l
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/spm; B=https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8; for f in toolbox/DEM/spm_LAP toolbox/DEM/spm_DEM_set toolbox/DEM/spm_DEM_M_set toolbox/DEM/spm_LAP_eval toolbox/DEM/spm_LAP_F toolbox/DEM/spm_DEM_R toolbox/DEM/spm_DEM_embed toolbox/DEM/spm_LAP_iS toolbox/DEM/spm_LAP_ph toolbox/DEM/spm_LAP_pg toolbox/DEM/spm_LAP_pz; do curl -sfL -O $B/$f.m & done; wait; wc -l spm_LAP*.m spm_DEM*.m; for f in spm_LAP spm_LAP_eval spm_DEM_R spm_DEM_embed spm_LAP_iS spm_LAP_ph; do [ -f $f.m ] && { echo "### $f"; sed -E '/^\s*%/d;/^\s*$/d' $f.m; }; done
```

```
Exit code 1
wc: 'spm_LAP*.m': No such file or directory
wc: 'spm_DEM*.m': No such file or directory
0 total
```

**Agent**

Now I'll write the helper module: a port of the SPM12 steps that runs each subject as a stream.

**Agent calls Bash**

```bash
mkdir -p entries/bravo-2024; cat > entries/bravo-2024/bravo.py <<'E'
"""Loading and analysis of OpenNeuro ds006564 (snapshot 1.0.1) for Bravo et al. (2024).

The BOLD files of the dataset are already processed by the authors with SPM12 as the SI Appendix
(fMRI Data analysis) describes: slice timing, realignment, normalization to MNI at 3 mm, and 6 mm
smoothing. What is left is the statistics. They are written here in Python after SPM12's own code
(github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8, file named in each
function), since SPM12 needs MATLAB.

Where the parameters come from
- Repetition time 2 s, high-pass filter 256 s, canonical haemodynamic response, four regressors
  (consonance, dissonance, visual alone, control): SI Appendix, fMRI Data analysis (claims file M1, M2).
- Onsets and durations of the 37 chords in each condition: the authors' timing files
  (Timings_Design_matrix_A.tsv and _B.tsv) in the figshare archive that the SI Appendix names
  (10.6084/m9.figshare.21345240.v1). The same archive identifies the 38 subjects (claims file O6).
- Voxel p < 0.001 and cluster p < 0.05 FWE: claims file M3. Random field theory: claims file O4.
- PPI seeds within 24 mm of the group peak and inside the anatomical area, 6 mm spheres: SI Appendix,
  PPI analysis (claims file M4).
- Microtime resolution 16 and reference bin 8, AR(1) noise model, grand mean scaling to 100, analysis
  threshold 0.8 of the global mean, 18-connected clusters: SPM12 defaults. The paper states none of them.
"""
import gzip
import io
import json
import re
import urllib.request
import zipfile
import zlib

import fsspec
import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, signal, stats
from scipy.linalg import expm
from scipy.special import digamma, gamma, gammaln

DATASET, TAG = "ds006564", "1.0.1"
TASK = "natrestpendulous"
FIGSHARE = "https://ndownloader.figshare.com/files/41385375"  # the one file of 10.6084/m9.figshare.21345240.v1
# The atlas is AAL (Tzourio-Mazoyer et al. 2002), the one WFU PickAtlas offers and whose names the paper's tables use.
AAL_COMMIT = "d853f053d83aa8098caeddc001d276c3c5ecf8f4"
AAL_URL = ("https://raw.githubusercontent.com/rordenlab/MRIcroGL/" + AAL_COMMIT +
           "/Resources/atlas/aal.nii.gz")
SHEET = ("https://docs.google.com/spreadsheets/d/1RtUboA4nd4tg-X9HG_LaLM2eXA8GFAXzZ7xLzVXM2zE/"
         "export?format=csv&gid=1356882045")  # "General Behavioural Table", linked from the dataset's README

TR, NSCAN = 2.0, 403
T, T0 = 16, 8          # SPM12 defaults (stats.fmri.t, stats.fmri.t0)
DT = TR / T
HPF = 256.0
SHAPE = (53, 63, 52)
AFFINE = np.array([[-3., 0, 0, 78], [0, 3, 0, -112], [0, 0, 3, -70], [0, 0, 0, 1]])
CONDS = ("consonance", "dissonance", "visual", "control")


# ------------------------------------------------------------------ files
def list_files():
    """All files of the pinned snapshot, name -> record (size, id, urls)."""
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
         % (DATASET, TAG))
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                 {"Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=120))
    return {f["filename"]: f for f in d["data"]["snapshot"]["files"]}


def bold_name(sub):
    return f"sub-{sub:02d}/func/sub-{sub:02d}_task-{TASK}_bold.nii.gz"


def read_bytes(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=300) as r:
                return r.read()
        except Exception:
            if i == tries - 1:
                raise


def load_bold(url):
    """The 4D image in memory as (voxels in Fortran order, scans), uint16 scaled as stored."""
    raw = zlib.decompress(read_bytes(url), 31)
    hdr = nib.Nifti1Header(raw[:348])
    shape = hdr.get_data_shape()
    assert shape == SHAPE + (NSCAN,) and np.allclose(hdr.get_best_affine(), AFFINE)
    off = int(hdr["vox_offset"])
    a = np.frombuffer(raw, hdr.get_data_dtype(), int(np.prod(shape)), off).reshape(-1, NSCAN, order="F")
    slope, inter = hdr.get_slope_inter()
    return a, (1.0 if slope is None else slope), (0.0 if inter is None else inter)


def open_figshare():
    """The authors' archive, read by byte ranges. It is not downloaded."""
    return zipfile.ZipFile(fsspec.open(FIGSHARE, block_size=2 ** 19).open())


def figshare_subjects(z):
    """Subject number -> name of its timing file, for the subjects in the authors' archive."""
    out = {}
    for n in z.namelist():
        m = re.match(r"fMRI_Data/(\d+)_EPIs/Timings_Design_matrix_([AB])\.tsv$", n)
        if m:
            out[int(m.group(1))] = (m.group(2), n)
    return out


def read_timing(z, name):
    """Condition -> array of (onset, duration) in seconds from the first volume of the run."""
    d = pd.read_csv(io.BytesIO(z.read(name)), sep="\t", decimal=",")
    out = {}
    for i in range(4):
        typ, on, du = (d.iloc[:, 3 * i + k] for k in range(3))
        key = {"cons": "consonance", "diss": "dissonance", "visu": "visual", "ctrl": "control"}[typ[0][:4]]
        out[key] = np.column_stack([on, du]).astype(float)
    return out


def read_ratings():
    """Version, sex code and the three ratings (button 7 to 10 -> 1 to 4). Only these columns are kept."""
    d = pd.read_csv(io.BytesIO(read_bytes(SHEET)))
    d = d[pd.to_numeric(d["fMRI code"], errors="coerce").between(100001, 100043)]
    out = pd.DataFrame({"sub": d["fMRI code"].astype(int) - 100000, "version": d["Version"],
                        "sex": pd.to_numeric(d["Gender"])})
    for c, k in (("Diss_Pend", "dissonance"), ("Valone_Pend", "visual"), ("Cons_Pend", "consonance")):
        out[k] = pd.to_numeric(d[c], errors="coerce") - 6
    return out.set_index("sub")


def load_aal():
    """AAL labels on the grid of the data (nearest voxel), and number -> name."""
    img = nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(AAL_URL)))
    lab = np.asarray(img.dataobj).astype(int)
    names = {}
    for e in img.header.extensions:
        for ln in e.get_content().decode("latin1").split("\n") if isinstance(e.get_content(), bytes) else []:
            m = re.match(r"^\s*(\d+)\s+(\S+)", ln)
            if m:
                names[int(m.group(1))] = m.group(2)
    ijk = np.indices(SHAPE).reshape(3, -1)
    xyz = AFFINE[:3, :3] @ ijk + AFFINE[:3, 3:]
    v = np.rint(np.linalg.inv(img.affine) @ np.vstack([xyz, np.ones(xyz.shape[1])]))[:3].astype(int)
    ok = np.all((v >= 0) & (v < np.array(lab.shape)[:, None]), axis=0)
    out = np.zeros(xyz.shape[1], int)
    out[ok] = lab[tuple(v[:, ok])]
    return out.reshape(SHAPE), names
E
cd $TMPDIR/w; cat > a.py <<'E'
import sys; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np, nibabel as nib,gzip
i=nib.Nifti1Image.from_bytes(gzip.decompress(b.read_bytes(b.AAL_URL))); print(i.shape,i.affine,[ (e.get_code(),e.get_content()[:3000]) for e in i.header.extensions])
L,n=b.load_aal(); print(len(n),np.unique(L).size,L.max())
c=np.linalg.inv(b.AFFINE)
for p in [(-15,-94,8),(12,-94,8),(54,-16,5),(51,-70,-1),(-39,-7,62),(27,41,20),(33,-37,41),(-33,-88,-10)]:
    v=tuple((c@np.r_[p,1])[:3].round().astype(int)); print(p,v,L[v],n.get(L[v]))
E
v/bin/python a.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/spm; B=https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8; curl -sL "https://api.github.com/repos/spm/spm12/git/trees/03ac9473cad402407b6472228377c0167fdc54b8?recursive=1" | grep -oE '"path": "[^"]*(LAP|DEM)[^"]*\.m"' | head -40; curl -sI $B/spm_LAP.m | head -1; curl -sI $B/toolbox/DEM/spm_LAP.m | head -1
```

```
(181, 217, 181) [[   1.    0.    0.  -90.]
 [   0.    1.    0. -125.]
 [   0.    0.    1.  -71.]
 [   0.    0.    0.    1.]] []
0 117 116
(-15, -94, 8) (np.int64(31), np.int64(6), np.int64(26)) 49 None
(12, -94, 8) (np.int64(22), np.int64(6), np.int64(26)) 46 None
(54, -16, 5) (np.int64(8), np.int64(32), np.int64(25)) 82 None
(51, -70, -1) (np.int64(9), np.int64(14), np.int64(23)) 86 None
(-39, -7, 62) (np.int64(39), np.int64(35), np.int64(44)) 1 None
(27, 41, 20) (np.int64(17), np.int64(51), np.int64(30)) 0 None
(33, -37, 41) (np.int64(15), np.int64(25), np.int64(37)) 64 None
(-33, -88, -10) (np.int64(37), np.int64(8), np.int64(20)) 53 None
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a2.py <<'E'
import sys; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np, nibabel as nib,gzip,itertools,tarfile,io
P=[((-15,-94,8),51),((12,-94,8),44),((54,-16,5),82),((-48,-25,8),81),((-48,-16,5),81),((60,-13,5),82),((-33,-88,-10),53),((-39,-7,62),1),((45,-73,-7),54),((-30,-52,53),59),((-42,17,26),13),((54,32,11),14),((27,41,20),8),((-57,-28,29),61),((33,-37,41),62),((51,-70,-4),86),((-42,-76,-1),51),((51,-70,-1),86),((-48,-76,5),51),((-48,-19,2),81),((-45,-22,8),81),((57,-19,5),82)]
A={"mricrogl":nib.Nifti1Image.from_bytes(gzip.decompress(b.read_bytes(b.AAL_URL)))}
A["aal116"]=nib.Nifti1Image.from_bytes(gzip.decompress(b.read_bytes("https://raw.githubusercontent.com/brainspaces/aal116/master/aal116MNI.nii.gz")))
t=tarfile.open(fileobj=io.BytesIO(b.read_bytes("https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz"))); print([m.name for m in t if m.isfile()])
for m in t.getmembers():
    if m.name.endswith("AAL.nii") or "ROI_MNI_V4.nii" in m.name: A[m.name]=nib.Nifti1Image.from_bytes(t.extractfile(m).read())
for k,i in A.items():
    L=np.asarray(i.dataobj).astype(int); inv=np.linalg.inv(i.affine); u=np.unique(L); print(k,i.shape,i.affine[:3].tolist(),len(u),u[:5],u[-3:])
    res=[]
    for s in itertools.product(range(-3,4),repeat=3):
        v=[tuple((inv@np.r_[np.add(p,s),1])[:3].round().astype(int)) for p,_ in P]
        res.append((sum(L[x]==q for x,(_,q) in zip(v,P)),s))
    res.sort(key=lambda r:(-r[0],np.abs(r[1]).sum())); print(" zero shift",[r for r in res if r[1]==(0,0,0)],"best",res[:6])
    print([int(L[tuple((inv@np.r_[p,1])[:3].round().astype(int))]) for p,_ in P])
E
v/bin/python a2.py; curl -s https://api.github.com/repos/brainspaces/aal116/commits?per_page=1 | grep -m1 sha; curl -s https://raw.githubusercontent.com/brainspaces/aal116/master/aal116NodeNames.txt | head -4
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s https://raw.githubusercontent.com/brainspaces/aal116/17d4249f02e4acd517ad2a12da9fb8689457c605/aal116NodeIndex.1D | head -3; curl -s https://raw.githubusercontent.com/brainspaces/aal116/17d4249f02e4acd517ad2a12da9fb8689457c605/aal116NodeNames.txt | sed -n '7,16p;29,34p;43,64p;77,90p' | tr '\n' ' '
python3 - <<'E'
p="entries/bravo-2024/bravo.py"
s=open(p).read()
i=s.index('AAL_COMMIT ='); j=s.index('SHEET =')
s=s[:i]+'''AAL_COMMIT = "17d4249f02e4acd517ad2a12da9fb8689457c605"
AAL_URL = "https://raw.githubusercontent.com/brainspaces/aal116/" + AAL_COMMIT + "/"
'''+s[j:]
i=s.index('def load_aal():')
s=s[:i]+'''def load_aal():
    """AAL labels (1 to 116) on the grid of the data, nearest voxel of the 2 mm atlas, and name -> number."""
    img = nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(AAL_URL + "aal116MNI.nii.gz")))
    names = read_bytes(AAL_URL + "aal116NodeNames.txt").decode().split()
    lab = np.asarray(img.dataobj).astype(int)
    codes = np.unique(lab[lab > 0])
    assert len(codes) == len(names) == 116
    v = np.rint(np.linalg.inv(img.affine)[:3] @ np.vstack([grid_mm(), np.ones(np.prod(SHAPE))])).astype(int)
    ok = np.all((v >= 0) & (v < np.array(lab.shape)[:, None]), axis=0)
    out = np.zeros(v.shape[1], int)
    x = lab[tuple(v[:, ok])]
    out[ok] = np.where(x > 0, np.searchsorted(codes, x) + 1, 0)
    return out.reshape(SHAPE), {n: i + 1 for i, n in enumerate(names)}


def grid_mm():
    """MNI coordinates (3 x voxels, C order) of the data's grid."""
    return AFFINE[:3, :3] @ np.indices(SHAPE).reshape(3, -1) + AFFINE[:3, 3:]


# ------------------------------------------------------------------ first level (spm_fMRI_design, spm_spm)
def spm_hrf(dt):
    """Canonical response at bins of dt seconds (spm_hrf.m: peak 6 s, undershoot 16 s, ratio 6, 32 s)."""
    d = dt / T
    u = np.arange(np.ceil(32 / d) + 1)
    h = stats.gamma.pdf(u, 6, scale=1 / d) - stats.gamma.pdf(u, 16, scale=1 / d) / 6
    h = h[(np.arange(np.floor(32 / dt) + 1) * T).astype(int)]
    return h / h.sum()


def stimulus(ev, zero=False):
    """Stimulus function in microtime (spm_get_ons.m), without its 32 bins of padding, and the padded one."""
    on, du = ev[:, 0], ev[:, 1] * (0 if zero else 1)
    sf = np.zeros(NSCAN * T + 128)
    amp = 1.0 if du.any() else 1 / DT
    a = np.floor(on / DT + 0.5).astype(int) + 32
    b = a + np.floor(du / DT + 0.5).astype(int) + 1
    np.add.at(sf, a[a < len(sf)], amp)
    np.add.at(sf, b[b < len(sf)], -amp)
    return np.cumsum(sf)[:NSCAN * T + 32]


def convolve_sample(x):
    """Convolve a padded stimulus function with the canonical response and sample it once per scan."""
    return np.convolve(x, spm_hrf(DT))[:len(x)][np.arange(NSCAN) * T + T0 + 31]


def dct(n, k):
    """spm_dctmtx.m."""
    c = np.sqrt(2 / n) * np.cos(np.pi * (2 * np.arange(n)[:, None] + 1) * np.arange(k) / (2 * n))
    c[:, 0] = 1 / np.sqrt(n)
    return c


def hpf_basis():
    return dct(NSCAN, int(np.fix(2 * NSCAN * TR / HPF + 1)))[:, 1:]


def ar_components(a=0.2):
    """The two components of SPM12's AR(1) model (spm_Ce.m, spm_Q.m)."""
    def q(x):
        k = np.tril(x ** np.abs(np.subtract.outer(np.arange(NSCAN), np.arange(NSCAN))))
        k[np.abs(k) <= 1e-4] = 0
        return (lambda c: c[np.abs(np.subtract.outer(np.arange(NSCAN), np.arange(NSCAN)))])((k @ k.T)[:, 0])
    d = (q(a + 1e-4) - q(a - 1e-4)) / 2e-4
    return [q(a) - d * a, q(a) + d * a]


def reml(yy, x, q, n=1, iters=32):
    """Covariance components by ReML (spm_reml.m, without its pruning of components)."""
    x = np.linalg.svd(x, full_matrices=False)[0]
    h = np.array([1.0] + [0.0] * (len(q) - 1))
    for _ in range(iters):
        ic = np.linalg.inv(sum(a * b for a, b in zip(h, q)))
        icx = ic @ x
        p = ic - icx @ np.linalg.inv(x.T @ icx) @ icx.T
        pq = [p @ b for b in q]
        u = np.eye(len(yy)) - p @ yy / n
        g = np.array([-np.sum(a * u.T) * n / 2 for a in pq]) - np.exp(-8) * h
        hh = np.array([[-np.sum(a * b.T) * n / 2 for b in pq] for a in pq]) - np.exp(-8) * np.eye(len(q))
        dh = -np.linalg.solve(hh, g)
        h = h + dh
        if g @ dh < 1e-1:
            break
    return sum(a * b for a, b in zip(h, q)), h


class FirstLevel:
    """SPM12's first level for one run: scaled data, AR(1) whitening, high-pass filter, least squares."""

    def __init__(self, raw, slope=1.0, inter=0.0):
        m = raw.mean(0) * slope + inter                     # spm_global: mean of the voxels above mean / 8
        y = raw * np.float32(slope) + np.float32(inter)
        g = np.array([y[y[:, i] > m[i] / 8, i].mean(dtype=float) for i in range(NSCAN)])
        keep = np.all(y > 0.8 * g, axis=1) & (np.ptp(y, axis=1) > 0)
        self.mask, self.globals = keep, g
        self.y = (y[keep] * np.float32(100 / g.mean())).T.astype(np.float32)   # scans x voxels
        self.x0 = hpf_basis()
        self.q = ar_components()

    def filt(self, a):
        return a - self.x0 @ (self.x0.T @ a)

    def fit(self, x):
        """x: regressors of interest; a constant is added. Returns betas and the residual variance."""
        x = np.column_stack([x, np.ones(NSCAN)])
        k, r = x.shape[1] - 1, NSCAN - x.shape[1] - self.x0.shape[1]
        f = self.filt(x)
        ky = self.filt(self.y)
        b = np.linalg.pinv(f) @ ky
        rss = ((ky - f @ b) ** 2).sum(0)
        c = self.filt(np.ones((NSCAN, 1)))
        rss0 = ((ky - c @ (np.linalg.pinv(c) @ ky)) ** 2).sum(0)
        sel = (rss0 - rss) / k > stats.f.isf(0.001, k, r) * rss / r
        ys = self.y[:, sel] * np.sqrt(r / rss[sel]).astype(np.float32)
        v, h = reml(ys.astype(float) @ ys.T.astype(float) / sel.sum(), np.column_stack([x, self.x0]), self.q)
        v = v * NSCAN / np.trace(v)
        e, u = np.linalg.eigh(v)
        self.w = (u / np.sqrt(e)) @ u.T
        self.x = self.filt(self.w @ x)
        self.pinv = np.linalg.pinv(self.x)
        self.wy = self.filt(self.w.astype(np.float32) @ self.y).astype(np.float32)
        beta = self.pinv @ self.wy
        self.df = r
        self.s2 = ((self.wy - self.x @ beta) ** 2).sum(0) / r
        self.beta, self.nsel = beta, int(sel.sum())
        return beta

    def tmap(self, c):
        c = np.r_[c, np.zeros(self.x.shape[1] - len(c))]
        return c @ self.beta / np.sqrt(self.s2 * (c @ self.pinv @ self.pinv.T @ c))

    def volume(self, v):
        """In-mask values -> volume with NaN outside. Raw voxels are in Fortran order."""
        out = np.full(len(self.mask), np.nan, np.float32)
        out[self.mask] = v
        return out.reshape(SHAPE, order="F")

    def eigenvariate(self, idx):
        """First eigenvariate of the voxels idx, adjusted for the constant (spm_regions.m)."""
        y = (self.wy[:, idx] - self.x[:, -1:] @ self.beta[-1:, idx]).astype(float)
        u, s, vt = np.linalg.svd(y, full_matrices=False)
        d = np.sign(vt[0].sum())
        return u[:, 0] * d * s[0] / np.sqrt(y.shape[1])

    @property
    def confounds(self):
        return np.column_stack([self.x[:, -1], self.x0])


# ------------------------------------------------------------------ PPI (spm_peb_ppi.m)
def ppi_regressors(seed, psy, w, x0):
    """SPM12's interaction term (deconvolved seed), and the product of seed and convolved contrast."""
    hrf = spm_hrf(DT)
    n, nt = NSCAN, T
    xb = dct(n * nt + 128, n)
    hx = signal.fftconvolve(xb, hrf[:, None], axes=0)[np.arange(n) * nt + 128]
    xb = xb[128:]
    yc = seed - x0 @ np.linalg.lstsq(x0, seed, rcond=None)[0]
    # spm_PEB with one variance component for the noise and one for the neuronal coefficients
    d = w @ hx
    q = [np.eye(n) / 4, d @ d.T * n / np.sum(hx ** 2)]
    s = seed.var()
    v, h = reml(np.outer(seed, seed) / s, x0, q, iters=64)
    h = np.maximum(h, 1e-8)
    iv = np.linalg.inv(h[0] * q[0] + h[1] * q[1])
    r = seed - x0 @ np.linalg.solve(x0.T @ iv @ x0, x0.T @ iv @ seed)
    xn = xb @ (h[1] * n / np.sum(hx ** 2) * d.T @ (iv @ r))
    xn -= xn.mean()
    p = psy[32:] - psy[32:].mean()
    k = np.arange(n) * nt + T0 - 1
    inter = np.convolve(p * xn, hrf)[k]
    pc = np.convolve(p, hrf)[k]
    return {"deconvolved": np.column_stack([inter - inter.mean(), yc, pc]),
            "product": np.column_stack([yc * (pc - pc.mean()), yc, pc])}


# ------------------------------------------------------------------ one subject
GROUP_PEAK = {"lMOG": ((-15, -94, 8), "Occipital_Mid_L"), "rCAL": ((12, -94, 8), "Calcarine_R"),
              "rMTG": ((51, -70, -1), "Temporal_Mid_R")}


def sphere(centre, radius):
    return np.sum((grid_mm() - np.array(centre, float)[:, None]) ** 2, 0) <= radius ** 2 + 1e-6


def analyse_subject(url, timing, aal, names, extra=True):
    """Everything taken from one subject's run: condition betas under each timing reading, PPI
    contrast images, region time series for the DCM, and checks. The run itself is not kept."""
    raw, sl, ic = load_bold(url)
    out = {"first": raw[:, 0].reshape(SHAPE, order="F").astype(np.float32) * sl + ic,
           "last": raw[:, -1].reshape(SHAPE, order="F").astype(np.float32) * sl + ic}
    fl = FirstLevel(raw, sl, ic)
    del raw
    stim = {c: stimulus(timing[c]) for c in CONDS}
    base = np.column_stack([convolve_sample(stim[c]) for c in CONDS])
    if extra:
        zero = np.column_stack([convolve_sample(stimulus(timing[c], zero=True)) for c in CONDS])
        block = base.copy()
        block[:, 2] = convolve_sample(stimulus(np.array([[timing["visual"][0, 0], 125.0]])))
        for k, x in (("zero", zero), ("block", block)):
            out["beta_" + k] = np.stack([fl.volume(b) for b in fl.fit(x)[:4]])
    beta = fl.fit(base)
    out["beta_dur"] = np.stack([fl.volume(b) for b in beta[:4]])
    out.update(mask=fl.volume(np.ones(fl.mask.sum())) == 1, nsel=fl.nsel, globals=fl.globals)
    # mean auditory time course, for the check of the clock
    lab = aal.reshape(-1)
    fort = np.arange(np.prod(SHAPE)).reshape(SHAPE).reshape(-1, order="F")[fl.mask]    # C index of each in-mask voxel
    aud = np.isin(lab[fort], [names["Heschl_L"], names["Heschl_R"]])
    out["auditory"] = fl.filt(fl.y[:, aud].mean(1).astype(float))
    if extra:
        t = fl.tmap(np.array([-1.0, 1, 0, 0]))
        voi = {}
        for r, (pk, area) in GROUP_PEAK.items():
            near = sphere(pk, 24)[fort] & (lab[fort] == names[area])
            if near.any() and t[near].max() > 0:
                j = np.flatnonzero(near)[np.argmax(t[near])]
                c = grid_mm()[:, fort[j]]
                ts = fl.eigenvariate(sphere(c, 6)[fort])
                voi[r] = {"peak": c, "t": float(t[j]), "y": ts}
            fix = sphere(pk, 6)[fort]
            voi[r + "_fixed"] = {"peak": np.array(pk, float), "y": fl.eigenvariate(fix) if fix.sum() else None}
        out["voi"], out["x0"] = voi, fl.confounds
        w = fl.w
        psy = stim["dissonance"] - stim["consonance"]
        for r in ("lMOG", "rCAL"):
            if r in voi:
                for k, x in ppi_regressors(voi[r]["y"], psy, w, fl.confounds).items():
                    out[f"ppi_{r}_{k}"] = fl.volume(fl.fit(x)[0])
    return out


# ------------------------------------------------------------------ second level and random field theory
def resels(mask, fwhm):
    """Resel counts of a search volume (spm_resels_vol.c)."""
    m = np.pad(mask, 1)
    a = lambda *ax: np.logical_and.reduce([np.roll(m, [-i for i in s], (0, 1, 2)) for s in ax]).sum()
    o, x, y, z = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
    xy, xz, yz, xyz = (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)
    p, ex, ey, ez = m.sum(), a(o, x), a(o, y), a(o, z)
    fxy, fxz, fyz = a(o, x, y, xy), a(o, x, z, xz), a(o, y, z, yz)
    c = a(o, x, y, z, xy, xz, yz, xyz)
    rx, ry, rz = 1 / np.asarray(fwhm)
    return np.array([p - (ex + ey + ez) + (fyz + fxz + fxy) - c,
                     (ex - fxy - fxz + c) * rx + (ey - fxy - fyz + c) * ry + (ez - fxz - fyz + c) * rz,
                     (fxy - c) * rx * ry + (fxz - c) * rx * rz + (fyz - c) * ry * rz,
                     c * rx * ry * rz])


def smoothness(res, mask, df):
    """FWHM in voxels from the residual images over their SD (spm_est_smoothness.m).
    SPM takes the derivatives of the trilinear interpolant, which are forward differences."""
    n = len(res)
    d = [np.diff(res, axis=i + 1, append=np.nan) for i in range(3)]
    ok = mask & np.all([np.isfinite(x).all(0) for x in d], axis=0)
    g = np.stack([x[:, ok] for x in d])
    l = np.einsum("inv,jnv->vij", g, g) / df
    img = np.sqrt(np.maximum(np.linalg.det(l), 0) / (4 * np.log(2)) ** 3).mean()
    xyz = np.sqrt(np.einsum("vii->vi", l) / (4 * np.log(2))).mean(0)
    return 1 / (img ** (1 / 3) * xyz / np.prod(xyz) ** (1 / 3))


def rf_p(k, t, df, r):
    """P of a cluster of k resels (or, with k = 0, of a peak) above t, FWE corrected (spm_P_RF.m, one image)."""
    a = 4 * np.log(2)
    b = np.exp(gammaln((df + 1) / 2) - gammaln(df / 2))
    c = (1 + t ** 2 / df) ** ((1 - df) / 2)
    ec = np.maximum([stats.t.sf(t, df), a ** .5 / (2 * np.pi) * c,
                     a / (2 * np.pi) ** 1.5 * c * t / (df / 2) ** .5 * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((df - 1) * t ** 2 / df - 1)], np.finfo(float).eps)
    g = np.sqrt(np.pi) / gamma(np.arange(1, 5) / 2)
    em = r / g * (ec * g)
    ek = ec[0] * g[0] * r[3] / em[3]
    p = np.exp(-(gamma(2.5) / ek) ** (2 / 3) * k ** (2 / 3)) if k else 1.0
    return float(-np.expm1(-(em.sum() + np.finfo(float).eps) * p))


def group_test(imgs, aal, names, roi=None, groups=None, p_voxel=0.001, p_cluster=0.05):
    """SPM one-sample t-test (or, with groups of 1 and 0, the two-sample one, first minus second) with
    cluster inference over the analysis mask, or over roi as SPM's small volume correction does."""
    y = np.asarray(imgs, float)
    n = len(y)
    mask = np.isfinite(y).all(0) & (np.ptp(y, axis=0) > 0)
    if groups is None:
        m, df = y.mean(0), n - 1
        res = y - m
        s2 = (res ** 2).sum(0) / df
        se = np.sqrt(s2 / n)
    else:
        g = np.asarray(groups, bool)
        m1, m0 = y[g].mean(0), y[~g].mean(0)
        m, res = m1 - m0, np.where(g[:, None, None, None], y - m1, y - m0)
        df, s2 = n - 2, None
        # SPM12 default, unequal variances: the variance ratio is pooled over voxels, as its ReML estimate is
        sel = mask & ((m ** 2) / ((res ** 2).sum(0) / df * (1 / g.sum() + 1 / (~g).sum())) > stats.f.isf(.001, 1, df))
        pool = (res ** 2).sum(0) / df
        use = sel if sel.sum() > 10 else mask
        v1, v0 = [((res[k] ** 2).sum(0) / (k.sum() - 1) / pool)[use].mean() for k in (g, ~g)]
        wt = np.where(g, v1, v0) * n / (v1 * g.sum() + v0 * (~g).sum())
        res = res / np.sqrt(wt)[:, None, None, None]
        s2 = (res ** 2).sum(0) / df
        se = np.sqrt(s2 * (wt[g][0] / g.sum() + wt[~g][0] / (~g).sum()))
    with np.errstate(invalid="ignore", divide="ignore"):
        t = np.where(mask, m / se, np.nan)
        fwhm = smoothness(res / np.sqrt(s2), mask, df)
    search = mask if roi is None else mask & roi
    r = resels(search, fwhm)
    u = stats.t.isf(p_voxel, df)
    lab, k = ndimage.label(np.nan_to_num(t) * search > u, ndimage.generate_binary_structure(3, 2))
    inv = {v: a for a, v in names.items()}
    xyz = grid_mm().reshape((3,) + SHAPE)
    clusters, sig = [], np.zeros(SHAPE, bool)
    for i in range(1, k + 1):
        c = lab == i
        size = int(c.sum())
        p = rf_p(size / np.prod(fwhm), u, df, r)
        j = np.unravel_index(np.argmax(np.where(c, t, -np.inf)), SHAPE)
        num, cnt = np.unique(aal[c], return_counts=True)
        regs = {inv.get(a, "unlabelled"): int(b) for a, b in sorted(zip(num, cnt), key=lambda q: -q[1])}
        clusters.append({"size": size, "p": p, "t": float(t[j]), "p_peak": rf_p(0, t[j], df, r),
                         "peak": tuple(int(q) for q in xyz[(slice(None),) + j]), "regions": regs})
        if p < p_cluster:
            sig |= c
    clusters.sort(key=lambda c: (c["p"], -c["size"]))
    return {"t": t, "df": df, "n": n, "u": u, "fwhm": fwhm * 3, "resels": r, "mask": mask, "search": search,
            "clusters": clusters, "sig": sig}


def voxels_in(res, aal, names, regions):
    """Significant voxels and highest t in each region."""
    return {r: (int((res["sig"] & (aal == names[r])).sum()),
                float(np.nanmax(np.where(res["search"] & (aal == names[r]), res["t"], np.nan))))
            for r in regions}


def show(res, title, top=12):
    print(f"{title}: n = {res['n']}, threshold t({res['df']}) > {res['u']:.2f}, smoothness "
          f"{np.round(res['fwhm'], 1)} mm, {int(res['search'].sum())} voxels, {res['resels'][3]:.0f} resels")
    s = [c for c in res["clusters"] if c["p"] < 0.05]
    if not s:
        print("  no significant cluster")
    for c in s + res["clusters"][len(s):len(s) + 1]:
        print(f"  {'' if c['p'] < .05 else '(not significant) '}k = {c['size']}, cluster p = {c['p']:.2g}, peak t = "
              f"{c['t']:.2f} at {c['peak']} (peak p FWE {c['p_peak']:.2g}); " +
              ", ".join(f"{a} {b}" for a, b in list(c["regions"].items())[:top]))
'''
open(p,"w").write(s)
E
cat > s1.py <<'E'
import sys,time,resource; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np
t0=time.time(); F=b.list_files(); z=b.open_figshare(); fs=b.figshare_subjects(z); print(len(fs),time.time()-t0)
tm={"A":b.read_timing(z,fs[1][1]),"B":b.read_timing(z,fs[10][1])}; print({k:v[:2].tolist() for k,v in tm["A"].items()})
aal,names=b.load_aal(); print(names["Occipital_Mid_L"],names["Calcarine_R"],time.time()-t0)
t0=time.time(); r=b.load_bold(F[b.bold_name(1)]["urls"][0]); print("load",time.time()-t0,r[0].shape,r[1:]); del r
t0=time.time(); o=b.analyse_subject(F[b.bold_name(1)]["urls"][0],tm["A"],aal,names); print("all",time.time()-t0,o["mask"].sum(),o["nsel"],{k:(v.get("t"),v["peak"]) for k,v in o["voi"].items()}, [k for k in o])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
v/bin/python s1.py
```

Result: the fetched text is not kept.

**Agent**

About 10 s per subject. Running all 43, with the figshare-to-OpenNeuro link check at the same time. I'm caching only derived maps.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > s2.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,time,pickle; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np
from concurrent.futures import ProcessPoolExecutor
t0=time.time(); F=b.list_files(); z=b.open_figshare(); fs=b.figshare_subjects(z)
tm={"A":b.read_timing(z,fs[1][1]),"B":b.read_timing(z,fs[10][1])}
aal,names=b.load_aal(); R=b.read_ratings()
def f(s): return s,b.analyse_subject(F[b.bold_name(s)]["urls"][0],tm[R.version[s]],aal,names)
with ProcessPoolExecutor(4) as ex: O=dict(ex.map(f,range(1,44)))
pickle.dump((O,fs,R),open("O.pkl","wb")); print(time.time()-t0)
E
cat > lk.py <<'E'
import sys,time,pickle,re; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np, nibabel as nib
from concurrent.futures import ThreadPoolExecutor
t0=time.time(); z=b.open_figshare(); fs=b.figshare_subjects(z)
L={}
for n in z.namelist():
    m=re.match(r"fMRI_Data/(\d+)_EPIs/(swarf.*)\.nii$",n)
    if m: L.setdefault(int(m.group(1)),[]).append(n)
def g(part):
    zz=b.open_figshare(); o={}
    for s in part:
        v=sorted(L[s]); im=nib.Nifti1Image.from_bytes(zz.read(v[0])); o[s]=(v[0],v[-1],im.get_fdata().astype(np.float32),im.affine,str(im.header["descrip"]),nib.Nifti1Image.from_bytes(zz.read(v[-1])).get_fdata().astype(np.float32))
    return o
S=sorted(fs); O={}
with ThreadPoolExecutor(6) as ex:
    for o in ex.map(g,[S[i::6] for i in range(6)]): O.update(o)
pickle.dump(O,open("L.pkl","wb")); print("link",time.time()-t0); print(O[1][0],O[1][1],O[1][3],O[1][4],O[12][:2])
E
v/bin/python s2.py & v/bin/python lk.py & wait; date -u; ls -la *.pkl
```

```
link 19.249728679656982
fMRI_Data/01_EPIs/swarf1055_004994-0004-00006-000006-01.nii fMRI_Data/01_EPIs/swarf1055_004994-0004-00408-000408-01.nii [[  -3.    0.    0.   78.]
 [   0.    3.    0. -112.]
 [   0.    0.    3.  -70.]
 [   0.    0.    0.    1.]] np.bytes_(b'Warped - conv(6,6,6)') ('fMRI_Data/12_EPIs/swarf1055_005048-0004-00006-000006-01.nii', 'fMRI_Data/12_EPIs/swarf1055_005048-0004-00408-000408-01.nii')
199.05773186683655
Sat Jan  2 17:42:48 UTC 2027
-rw-r--r-- 1 runner runner  52798952 Jan  2 17:39 L.pkl
-rw-r--r-- 1 runner runner 547172395 Jan  2 17:42 O.pkl
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g1.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np
O,fs,R=pickle.load(open("O.pkl","rb")); L=pickle.load(open("L.pkl","rb"))
# link
on={s:(O[s]["first"],O[s]["last"]) for s in O}
for s in L:
    a=L[s][2]; e=L[s][5]; d=[np.nanmax(np.abs(np.nan_to_num(a)-on[q][0])) for q in on]; i=int(np.argmin(d)); q=list(on)[i]
    el=np.nanmax(np.abs(np.nan_to_num(e)-on[s][1]))
    rr=np.corrcoef(np.nan_to_num(a).ravel(),on[s][0].ravel())[0,1]
    if q!=s or d[i]>1 or el>1 or s in(1,12): print(s,"best",q,d[i],"last",el,"r",rr, "max",np.nanmax(a))
# duplicates among 43
V=np.array([O[s]["first"].ravel() for s in O]); c=np.corrcoef(V); np.fill_diagonal(c,0); print("dup max",c.max(),np.unravel_index(c.argmax(),c.shape))
A=np.array([O[s]["auditory"] for s in O]); c=np.corrcoef(A); np.fill_diagonal(c,0); print("ts max",c.max())
tm=b.read_timing(b.open_figshare(),fs[1][1])
# clock
x0=b.hpf_basis()
import collections
best={}
sh=np.arange(-20,21,1.0)
def reg(ev): return b.convolve_sample(b.stimulus(ev))
Xs=[]
for d in sh:
    m=sum(reg(tm[c]+[d,0]) for c in("consonance","dissonance","control")); m=m-x0@(x0.T@m); Xs.append(m-m.mean())
Xs=np.array(Xs)
CC=np.array([[np.corrcoef(x,O[s]["auditory"])[0,1] for x in Xs] for s in O])
print("mean r by shift",dict(zip(sh,CC.mean(0).round(3)))); print("best shift",dict(zip(O,sh[CC.argmax(1)]))); print("r at 0",CC[:,20].round(2))
E
v/bin/python g1.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g2.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np
O,fs,R=pickle.load(open("O.pkl","rb")); aal,names=b.load_aal()
S=sorted(fs); 
def con(c,v="dur",S=S): return [np.tensordot(c,O[s]["beta_"+v],1) for s in S]
C={"D>C":[-1,1,0,0],"C>D":[1,-1,0,0],"C>V":[1,0,-1,0],"D>V":[0,1,-1,0],"ToM>Ctl":[.5,.5,0,-1]}
for k,c in C.items(): b.show(b.group_test(con(c),aal,names),k)
v=sys.argv[1:] 
B=[s for s in S if R.version[s]=="B"]; A=[s for s in S if R.version[s]=="A"]
b.show(b.group_test(con([0,0,-1,1],S=B),aal,names),"CtlD>V"); b.show(b.group_test(con([0,0,-1,1],S=A),aal,names),"CtlC>V")
b.show(b.group_test(con([0,0,0,1]),aal,names,groups=[s in B for s in S]),"CtlD>CtlC beta"); b.show(b.group_test(con([0,0,-1,1]),aal,names,groups=[s in B for s in S]),"CtlD-V>CtlC-V")
for r in("rCAL","lMOG"):
  for k in("deconvolved","product"):
    x=[O[s][f"ppi_{r}_{k}"] for s in S if f"ppi_{r}_{k}" in O[s]]; b.show(b.group_test(x,aal,names),f"PPI {r} {k}")
E
v/bin/python g2.py
```

```
1 best 1 0.012710571 last 0.012710571 r 0.9999999998688609 max 1629.0
12 best 12 0.0121154785 last 0.0121154785 r 0.9999999998672864 max 1564.0
dup max 0.9836494342479655 (np.int64(31), np.int64(36))
ts max 0.40575638769324657
mean r by shift {np.float64(-20.0): np.float64(0.174), np.float64(-19.0): np.float64(0.181), np.float64(-18.0): np.float64(0.185), np.float64(-17.0): np.float64(0.189), np.float64(-16.0): np.float64(0.191), np.float64(-15.0): np.float64(0.193), np.float64(-14.0): np.float64(0.195), np.float64(-13.0): np.float64(0.197), np.float64(-12.0): np.float64(0.198), np.float64(-11.0): np.float64(0.201), np.float64(-10.0): np.float64(0.205), np.float64(-9.0): np.float64(0.21), np.float64(-8.0): np.float64(0.218), np.float64(-7.0): np.float64(0.226), np.float64(-6.0): np.float64(0.236), np.float64(-5.0): np.float64(0.245), np.float64(-4.0): np.float64(0.252), np.float64(-3.0): np.float64(0.257), np.float64(-2.0): np.float64(0.259), np.float64(-1.0): np.float64(0.257), np.float64(0.0): np.float64(0.249), np.float64(1.0): np.float64(0.237), np.float64(2.0): np.float64(0.221), np.float64(3.0): np.float64(0.204), np.float64(4.0): np.float64(0.187), np.float64(5.0): np.float64(0.171), np.float64(6.0): np.float64(0.156), np.float64(7.0): np.float64(0.143), np.float64(8.0): np.float64(0.131), np.float64(9.0): np.float64(0.119), np.float64(10.0): np.float64(0.108), np.float64(11.0): np.float64(0.096), np.float64(12.0): np.float64(0.083), np.float64(13.0): np.float64(0.071), np.float64(14.0): np.float64(0.057), np.float64(15.0): np.float64(0.044), np.float64(16.0): np.float64(0.032), np.float64(17.0): np.float64(0.021), np.float64(18.0): np.float64(0.012), np.float64(19.0): np.float64(0.005), np.float64(20.0): np.float64(-0.0)}
best shift {1: np.float64(-3.0), 2: np.float64(0.0), 3: np.float64(15.0), 4: np.float64(-12.0), 5: np.float64(-3.0), 6: np.float64(-12.0), 7: np.float64(-2.0), 8: np.float64(0.0), 9: np.float64(-19.0), 10: np.float64(-2.0), 11: np.float64(0
[... 5 more lines not kept]
```

```
D>C: n = 38, threshold t(37) > 3.33, smoothness [11.4 11.4 10.5] mm, 50062 voxels, 881 resels
  no significant cluster
  (not significant) k = 29, cluster p = 0.19, peak t = 4.36 at (-27, -91, 8) (peak p FWE 0.7); Occipital_Mid_L 25, Occipital_Sup_L 2, Occipital_Inf_L 2
C>D: n = 38, threshold t(37) > 3.33, smoothness [11.4 11.4 10.5] mm, 50062 voxels, 881 resels
  no significant cluster
  (not significant) k = 3, cluster p = 0.99, peak t = 3.71 at (33, -1, 26) (peak p FWE 0.99); unlabelled 3
C>V: n = 38, threshold t(37) > 3.33, smoothness [11.4 11.5 10.2] mm, 50062 voxels, 904 resels
  k = 653, cluster p = 1.4e-13, peak t = 9.70 at (57, -13, 2) (peak p FWE 1.3e-06); Temporal_Sup_R 448, Rolandic_Oper_R 69, Heschl_R 42, Temporal_Pole_Sup_R 28, Insula_R 22, SupraMarginal_R 20, unlabelled 18, Postcentral_R 4, Temporal_Mid_R 2
  k = 541, cluster p = 6e-12, peak t = 9.87 at (-48, -16, 5) (peak p FWE 8.7e-07); Temporal_Sup_L 353, Rolandic_Oper_L 63, unlabelled 47, Heschl_L 40, Temporal_Mid_L 27, Temporal_Pole_Sup_L 8, SupraMarginal_L 2, Postcentral_L 1
  k = 505, cluster p = 2.1e-11, peak t = 5.06 at (9, 11, 59) (peak p FWE 0.2); unlabelled 175, Precentral_R 105, Supp_Motor_Area_R 93, Frontal_Inf_Oper_R 46, Putamen_R 43, Frontal_Inf_Tri_R 23, Cingulum_Mid_R 6, Frontal_Sup_R 4, Caudate_R 4, Frontal_Mid_R 3, Postcentral_R 2, Insula_R 1
  k = 174, cluster p = 2e-05, peak t = 4.69 at (-18, 8, 26) (peak p FWE 0.43); unlabelled 134, Caudate_L 26, Putamen_L 7, Insula_L 4, Frontal_Mid_L 3
  k = 68, cluster p = 0.0095, peak t = 4.64 at (-27, -7, 44) (peak p FWE 0.47); unlabelled 46, Precentral_L 19, Cingulum_Mid_L 2, Frontal_Mid_L 1
  k = 52, cluster p = 0.03, peak t = 4.61 at (-15, -34, 53) (peak p FWE 0.5); unlabelled 32, Precuneus_L 7, Paracentral_Lobule_L 5, Cingulum_Mid_L 4, Postcentral_L 4
  (not significant) k = 29, cluster p = 0.19, peak t = 4.47 at (27, -43, 53) (peak p FWE 0.62); Postcentral_R 20, Parietal_Inf_R 5, unlabelled 3, Parietal_Sup_R 1
D>V: n = 38, threshold t(3
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g3.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np
O,fs,R=pickle.load(open("O.pkl","rb")); aal,names=b.load_aal()
S=sorted(fs); A43=sorted(O)
def con(c,v="dur",S=S): return [np.tensordot(c,O[s]["beta_"+v],1) for s in S]
def sm(r):
    return " | ".join(f"k{c['size']} p{c['p']:.3g} t{c['t']:.1f}{c['peak']} {list(c['regions'].items())[:4]}" for c in r["clusters"][:3])
which=sys.argv[1]
if which=="a":
  for v in("zero","block"):
    for k,c in {"D>C":[-1,1,0,0],"C>D":[1,-1,0,0],"C>V":[1,0,-1,0],"D>V":[0,1,-1,0]}.items(): print(v,k,sm(b.group_test(con(c,v),aal,names)),flush=True)
  for k,c in {"D>C":[-1,1,0,0],"C>D":[1,-1,0,0],"C>V":[1,0,-1,0],"D>V":[0,1,-1,0]}.items(): print("43",k,sm(b.group_test(con(c,S=A43),aal,names)),flush=True)
else:
  x0=[ [O[s]["beta_dur"][0 if R.version[s]=="A" else 1]-O[s]["beta_dur"][3]] for s in S]; same=[x[0] for x in x0]
  N=lambda *l:np.isin(aal,[names[x+h] for x in l for h in("_L","_R")])
  ra=N("Cingulum_Ant","Frontal_Sup_Medial","Frontal_Med_Orb","Angular","SupraMarginal","Temporal_Sup") if "Frontal_Med_Orb_L" in names else None
  print([n for n in names if "Med" in n or "Orb" in n]); rb=ra|N("Parietal_Inf")
  for nm,im in(("mean",con([.5,.5,0,-1])),("same",same)):
    for rn,roi in(("a",ra),("b",rb),("c",None)):
      r=b.group_test(im,aal,names,roi=roi); print(nm,rn,b.voxels_in(r,aal,names,["SupraMarginal_L","SupraMarginal_R","Parietal_Inf_L","Parietal_Inf_R"] if rn!="a" else ["SupraMarginal_L","SupraMarginal_R"])); print(sm(r),flush=True)
  r=b.group_test(con([-1,1,0,0]),aal,names); print("D>C t at paper peaks",[float(r["t"][tuple((np.linalg.inv(b.AFFINE)@np.r_[p,1])[:3].round().astype(int))]) for p in[(-15,-94,8),(12,-94,8)]], r["resels"])
  # order effect: first minus second
  sg=[1 if R.version[s]=="B" else -1 for s in S]; d=con([-1,1,0,0]); print("first>second",sm(b.group_test([g*x for g,x in zip(sg,d)],aal,names))); print("second>first",sm(b.group_test([-g*x for g,x in zip(sg,d)],aal,names)))
  for r0 in("rCAL","lMOG"):
    for k in("deconvolved","product"):
      x=[O[s][f"ppi_{r0}_{k}"] for s in S if f"ppi_{r0}_{k}" in O[s]]; r=b.group_test(x,aal,names); print(r0,k,"max t",np.nanmax(r["t"]),"min",np.nanmin(r["t"]),"at rMTG",r["t"][9,14,23],sm(r))
  print([ (s,{k:round(v["t"],1) for k,v in O[s]["voi"].items() if "t" in v}) for s in S])
E
v/bin/python g3.py a & v/bin/python g3.py b > g3b.txt & wait; cat g3b.txt
```

```
zero D>C k12 p0.732 t4.9(-3, -79, -10) [('Lingual_L', 5), ('unlabelled', 3), ('Calcarine_L', 3), ('Vermis_6', 1)] | k9 p0.848 t4.2(-18, -25, -16) [('ParaHippocampal_L', 6), ('Hippocampus_L', 2), ('unlabelled', 1)] | k5 p0.961 t3.9(0, -67, 11) [('Calcarine_L', 5)]
zero C>D k2 p0.996 t3.7(27, -16, 44) [('unlabelled', 2)] | k1 p0.999 t3.7(-18, -37, 26) [('unlabelled', 1)] | k1 p0.999 t3.4(-24, -43, 35) [('unlabelled', 1)]
zero C>V k647 p7.66e-13 t10.4(54, -13, 5) [('Temporal_Sup_R', 420), ('Rolandic_Oper_R', 101), ('Heschl_R', 47), ('Insula_R', 21)] | k523 p4.2e-11 t11.4(-48, -25, 8) [('Temporal_Sup_L', 311), ('Rolandic_Oper_L', 77), ('unlabelled', 72), ('Heschl_L', 36)] | k136 p0.000241 t4.5(-15, -37, 53) [('unlabelled', 58), ('Paracentral_Lobule_L', 38), ('Cingulum_Mid_L', 20), ('Supp_Motor_Area_L', 11)]
zero D>V k718 p1.34e-15 t10.2(51, -16, 5) [('Temporal_Sup_R', 490), ('Rolandic_Oper_R', 78), ('Heschl_R', 49), ('Insula_R', 30)] | k545 p6.44e-13 t6.5(-15, -94, 2) [('Lingual_L', 105), ('Calcarine_L', 93), ('Occipital_Mid_L', 77), ('Calcarine_R', 64)] | k511 p2.33e-12 t11.7(-51, -16, 5) [('Temporal_Sup_L', 337), ('Rolandic_Oper_L', 43), ('Temporal_Mid_L', 40), ('unlabelled', 36)]
block D>C k21 p0.373 t4.3(-27, -91, 8) [('Occipital_Mid_L', 19), ('Occipital_Inf_L', 2)] | k6 p0.94 t4.3(12, -94, 8) [('Calcarine_R', 4), ('Cuneus_R', 2)] | k1 p0.999 t3.5(27, -91, 20) [('Occipital_Sup_R', 1)]
block C>D k2 p0.997 t3.7(33, -1, 26) [('unlabelled', 2)] | k2 p0.997 t3.6(-21, -43, 5) [('unlabelled', 2)] | k1 p0.999 t3.7(-12, -16, 26) [('unlabelled', 1)]
block C>V k582 p1.76e-12 t9.3(57, -13, 2) [('Temporal_Sup_R', 401), ('Rolandic_Oper_R', 66), ('Heschl_R', 45), ('Temporal_Pole_Sup_R', 23)] | k553 p4.73e-12 t9.6(-51, -13, 5) [('Temporal_Sup_L', 345), ('unlabelled', 69), ('Rolandic_Oper_L', 60), ('Heschl_L', 40)] | k351 p8.17e-09 t4.7(24, 5, 17) [('unlabelled', 234), ('Putamen_R', 42), ('Precentral_R', 37), ('Supp_Motor_Area_R', 18)]
block D>V k1343 p3.88e-23 t6.2(18, 29, 20) [('u
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/bravo-2024/bravo.py"
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''def convolve_sample(x):
    """Convolve a padded stimulus function with the canonical response and sample it once per scan."""
    return np.convolve(x, spm_hrf(DT))[:len(x)][np.arange(NSCAN) * T + T0 + 31]''','''def convolve_sample(x, t0=T0):
    """Convolve a padded stimulus function with the canonical response and sample it once per scan."""
    return np.convolve(x, spm_hrf(DT))[:len(x)][np.arange(NSCAN) * T + t0 + 31]''')
r('''    def fit(self, x):
        """x: regressors of interest; a constant is added. Returns betas and the residual variance."""''','''    def fit(self, x, ar=True):
        """x: regressors of interest; a constant is added. Returns the betas. ar=False leaves out the whitening."""''')
r('''        v = v * NSCAN / np.trace(v)
''','''        v = v * NSCAN / np.trace(v) if ar else np.eye(NSCAN)
''')
i=s.index("    # spm_PEB with one variance"); j=s.index("    xn -= xn.mean()")
s=s[:i]+'''    # spm_PEB with the two fixed covariances spm_peb_ppi gives it: noise I/4 and neuronal coefficients
    # with variance n / trace(hx'hx). Both are constants there, so nothing is estimated.
    d, q = w @ hx, n / np.sum(hx ** 2)
    iv = np.linalg.inv(np.eye(n) / 4 + q * d @ d.T)
    r = seed - x0 @ np.linalg.solve(x0.T @ iv @ x0, x0.T @ iv @ seed)
    xn = xb @ (q * d.T @ (iv @ r))
'''+s[j:]
r('''        for k, x in (("zero", zero), ("block", block)):
            out["beta_" + k] = np.stack([fl.volume(b) for b in fl.fit(x)[:4]])''','''        first = np.column_stack([convolve_sample(stim[c], 1) for c in CONDS])
        for k, x, ar in (("zero", zero, True), ("block", block, True), ("slice1", first, True), ("noar", base, False)):
            out["beta_" + k] = np.stack([fl.volume(b) for b in fl.fit(x, ar)[:4]])''')
r('''    out["auditory"] = fl.filt(fl.y[:, aud].mean(1).astype(float))
''','''    out["auditory"] = fl.filt(fl.y[:, aud].mean(1).astype(float))
    vis = np.isin(lab[fort], [names[a + h] for a in ("Calcarine", "Occipital_Mid") for h in ("_L", "_R")])
    out["visual"] = fl.filt(fl.y[:, vis].mean(1).astype(float))
''')
open(p,"w").write(s)
E
cd $TMPDIR/w; sed -i 's/for k in("rCAL"/&/' g3.py; timeout 900 v/bin/python s2.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/spm; for f in spm_LAP spm_LAP_eval spm_LAP_F spm_DEM_set spm_DEM_M_set spm_DEM_R spm_DEM_embed spm_LAP_iS spm_LAP_ph spm_LAP_pg spm_DEM_z spm_cat spm_diff; do curl -sfL -O https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/$f.m & done; wait; for f in spm_LAP spm_LAP_eval spm_DEM_R spm_DEM_embed spm_LAP_iS spm_LAP_ph spm_LAP_F; do [ -f $f.m ] && { echo "### $f"; sed -E '/^\s*%/d;/^\s*$/d' $f.m; }; done
```

```
243.509206533432
Sat Jan  2 17:48:13 UTC 2027
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g4.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np
O,fs,R=pickle.load(open("O.pkl","rb")); aal,names=b.load_aal(); S=sorted(fs)
w=sys.argv[1]
def con(c,v="dur",S=S): return [np.tensordot(c,O[s]["beta_"+v],1) for s in S]
def sm(r,n=4):
    return " | ".join(f"k{c['size']} p{c['p']:.3g} t{c['t']:.1f}{c['peak']} {list(c['regions'].items())[:5]}" for c in r["clusters"][:n])
if w=="ppi":
  for r0 in("rCAL","lMOG"):
    for k in("deconvolved","product"):
      x=[O[s][f"ppi_{r0}_{k}"] for s in S if f"ppi_{r0}_{k}" in O[s]]; r=b.group_test(x,aal,names); print(r0,k,len(x),"max t",np.nanmax(r["t"]),"min",np.nanmin(r["t"]),"at rMTG",r["t"][9,14,23],r["fwhm"],sm(r),flush=True)
if w=="var":
  for v in("dur","slice1","noar"):
    for k,c in {"D>C":[-1,1,0,0],"C>D":[1,-1,0,0]}.items(): print(v,k,sm(b.group_test(con(c,v),aal,names)),flush=True)
  d=con([-1,1,0,0]); g=np.array([R.version[s]=="B" for s in S]); d=np.array(d)
  print("A (D second)",sm(b.group_test(d[~g],aal,names))); print("B (D first)",sm(b.group_test(d[g],aal,names)))
  S2=[s for s in S if s!=12]; print("no12",sm(b.group_test(con([-1,1,0,0],S=S2),aal,names)))
  # order balanced: two-sample on d with sign flip for A => mean of group means
  e=d.copy(); e[~g]*=-1; print("balanced D>C (B minus -A)",sm(b.group_test(e,aal,names,groups=g)))
if w=="clk":
  V=np.array([O[s]["visual"] for s in O]); V=(V-V.mean(1,keepdims=True))/V.std(1,keepdims=True)
  def lag(a,m,L=15):
    c=[np.corrcoef(a[max(0,l):403+min(0,l)],m[max(0,-l):403-max(0,l)])[0,1] for l in range(-L,L+1)]; i=int(np.argmax(c)); return i-L,round(c[i],2),round(c[L],2)
  for i,s in enumerate(O): print(s,lag(V[i],np.delete(V,i,0).mean(0)),end="; ")
E
for w in ppi var clk; do v/bin/python g4.py $w > o_$w.txt & done; wait; cat o_*.txt
```

```
1 (0, np.float64(0.44), np.float64(0.44)); 2 (0, np.float64(0.55), np.float64(0.55)); 3 (0, np.float64(0.33), np.float64(0.33)); 4 (-1, np.float64(0.23), np.float64(0.19)); 5 (0, np.float64(0.41), np.float64(0.41)); 6 (1, np.float64(0.29), np.float64(0.27)); 7 (1, np.float64(0.38), np.float64(0.37)); 8 (0, np.float64(0.43), np.float64(0.43)); 9 (1, np.float64(0.46), np.float64(0.4)); 10 (1, np.float64(0.45), np.float64(0.42)); 11 (1, np.float64(0.6), np.float64(0.6)); 12 (2, np.float64(0.58), np.float64(0.46)); 13 (0, np.float64(0.32), np.float64(0.32)); 14 (1, np.float64(0.31), np.float64(0.31)); 15 (1, np.float64(0.38), np.float64(0.36)); 16 (0, np.float64(0.43), np.float64(0.43)); 17 (0, np.float64(0.38), np.float64(0.38)); 18 (0, np.float64(0.29), np.float64(0.29)); 19 (0, np.float64(0.38), np.float64(0.38)); 20 (-1, np.float64(0.44), np.float64(0.44)); 21 (0, np.float64(0.55), np.float64(0.55)); 22 (1, np.float64(0.19), np.float64(0.19)); 23 (0, np.float64(0.5), np.float64(0.5)); 24 (0, np.float64(0.31), np.float64(0.31)); 25 (-1, np.float64(0.38), np.float64(0.37)); 26 (0, np.float64(0.35), np.float64(0.35)); 27 (-1, np.float64(0.44), np.float64(0.37)); 28 (0, np.float64(0.63), np.float64(0.63)); 29 (0, np.float64(0.44), np.float64(0.44)); 30 (0, np.float64(0.44), np.float64(0.44)); 31 (0, np.float64(0.53), np.float64(0.53)); 32 (0, np.float64(0.26), np.float64(0.26)); 33 (0, np.float64(0.09), np.float64(0.09)); 34 (1, np.float64(0.3), np.float64(0.28)); 35 (0, np.float64(0.45), np.float64(0.45)); 36 (0, np.float64(0.64), np.float64(0.64)); 37 (0, np.float64(0.63), np.float64(0.63)); 38 (0, np.float64(0.34), np.float64(0.34)); 39 (11, np.float64(0.2), np.float64(0.18)); 40 (0, np.float64(0.34), np.float64(0.34)); 41 (0, np.float64(0.33), np.float64(0.33)); 42 (-2, np.float64(0.39), np.float64(0.05)); 43 (0, np.float64(0.43), np.float64(0.43)); rCAL deconvolved 38 max t 4.063769998944614 min -3.648637454417279 at rMTG -0.9784125209919476 [11.59502497 11.6128677
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > p1.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,pickle,time; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np
from concurrent.futures import ProcessPoolExecutor
O,fs,R=pickle.load(open("O.pkl","rb")); aal,names=b.load_aal(); S=sorted(fs); F=b.list_files(); z=b.open_figshare()
tm={"A":b.read_timing(z,fs[1][1]),"B":b.read_timing(z,fs[10][1])}
VO={s:(O[s]["voi"]["rCAL"]["y"],O[s]["voi"]["lMOG"]["y"]) for s in S}
del O
def f(s):
    fl=b.FirstLevel(*b.load_bold(F[b.bold_name(s)]["urls"][0])); t=tm[R.version[s]]
    st={c:b.stimulus(t[c]) for c in b.CONDS}; X=np.column_stack([b.convolve_sample(st[c]) for c in b.CONDS])
    o={}
    if s in(12,42):
        for d in((4,6) if s==12 else (-4,)):
            x=np.column_stack([b.convolve_sample(b.stimulus(t[c]+[d,0])) for c in b.CONDS]); be=fl.fit(x); o["sh%d"%d]=np.stack([fl.volume(v) for v in be[:4]])
    fl.fit(X); w=fl.w
    for r,y in zip(("rCAL","lMOG"),VO[s]):
        p=b.ppi_regressors(y,st["dissonance"]-st["consonance"],w,fl.confounds)["deconvolved"]
        o[r+"_only"]=fl.volume(fl.fit(p[:,:1])[0])
        o[r+"_nopsy"]=fl.volume(fl.fit(p[:,:2])[0])
        o[r+"_noseed"]=fl.volume(fl.fit(p[:,[0,2]])[0])
        pd=b.ppi_regressors(y,st["dissonance"],w,fl.confounds)["deconvolved"]; pc=b.ppi_regressors(y,st["consonance"],w,fl.confounds)["deconvolved"]
        be=fl.fit(np.column_stack([pd[:,0],pc[:,0],pd[:,1],X])); o[r+"_gppi"]=fl.volume(be[0]-be[1])
        o[r+"_seed"]=fl.volume(fl.fit(p)[1])
    return s,o
t0=time.time()
with ProcessPoolExecutor(4) as ex: P=dict(ex.map(f,S))
pickle.dump(P,open("P.pkl","wb")); print(time.time()-t0)
E
cat > p2.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, numpy as np
P=pickle.load(open("P.pkl","rb")); aal,names=b.load_aal(); S=sorted(P)
def sm(r,n=3): return " | ".join(f"k{c['size']} p{c['p']:.3g} t{c['t']:.1f}{c['peak']} {list(c['regions'].items())[:4]}" for c in r["clusters"][:n])
for k in[x for x in P[1]]:
    r=b.group_test([P[s][k] for s in S],aal,names); print(k,"rMTG t",round(float(r["t"][9,14,23]),2),sm(r),flush=True)
O,fs,R=pickle.load(open("O.pkl","rb")); D=[np.tensordot([-1,1,0,0],P[s].get("sh6" if s==12 else "sh-4",O[s]["beta_dur"]) if s in(12,42) else O[s]["beta_dur"],1) for s in S]
print("clock-corrected D>C",sm(b.group_test(D,aal,names)))
E
v/bin/python p1.py && v/bin/python p2.py; date -u
```

```
250.16283583641052
rCAL_only rMTG t -1.11 
rCAL_nopsy rMTG t -0.94 k2 p0.996 t3.8(36, -64, 32) [('Occipital_Mid_R', 2)]
rCAL_noseed rMTG t -1.1 k1 p0.998 t3.5(36, -64, 32) [('Occipital_Mid_R', 1)]
rCAL_gppi rMTG t -1.46 k2 p0.996 t3.5(-3, -10, -4) [('unlabelled', 2)]
rCAL_seed rMTG t 5.81 k36140 p1.14e-147 t16.9(3, -88, -4) [('unlabelled', 5016), ('Frontal_Mid_R', 1133), ('Frontal_Mid_L', 1070), ('Temporal_Mid_L', 991)] | k5 p0.95 t3.7(0, -22, -37) [('unlabelled', 5)] | k1 p0.996 t3.4(6, -37, 8) [('Cingulum_Post_R', 1)]
lMOG_only rMTG t 0.39 k1 p0.999 t3.7(36, -85, 5) [('Occipital_Mid_R', 1)]
lMOG_nopsy rMTG t 0.43 k7 p0.913 t4.3(36, -85, 5) [('Occipital_Mid_R', 7)]
lMOG_noseed rMTG t 0.43 k2 p0.995 t3.6(36, -85, 5) [('Occipital_Mid_R', 2)]
lMOG_gppi rMTG t -0.83 k1 p0.999 t3.3(36, -85, 5) [('Occipital_Mid_R', 1)]
lMOG_seed rMTG t 9.06 k38780 p6.27e-156 t16.9(0, -82, 8) [('unlabelled', 6203), ('Frontal_Mid_R', 1048), ('Frontal_Mid_L', 1011), ('Temporal_Mid_L', 1007)]
clock-corrected D>C k21 p0.37 t4.3(-24, -91, 11) [('Occipital_Mid_L', 20), ('Occipital_Inf_L', 1)] | k5 p0.963 t4.0(12, -94, 8) [('Calcarine_R', 3), ('Cuneus_R', 2)] | k2 p0.997 t3.6(-3, -79, -7) [('Calcarine_L', 1), ('Lingual_L', 1)]
Sat Jan  2 17:53:12 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/spm; sed -E '/^\s*%/d;/^\s*$/d' spm_dx.m | head -50; sed -E '/^\s*%/d;/^\s*$/d' spm_logdet.m; cat > entries/bravo-2024/dcm.py <<'E'
"""Dynamic causal modelling of two regions, after SPM12's code (github.com/spm/spm12 at commit
03ac9473cad402407b6472228377c0167fdc54b8; the file is named in each function). Region 0 is the left
middle occipital gyrus (lMOG) and region 1 the right middle temporal gyrus (rMTG); A[i, j] is the
connection from j to i. All priors and options are SPM12's defaults, which the paper does not state
(claims file O10): bilinear, one state per region, no centring of the inputs, slice delay TR / 2."""
import numpy as np
from scipy.linalg import expm
from scipy.special import digamma

from bravo import DT, NSCAN, T, TR

# from -> to of the three models: 1 rMTG to lMOG, 2 lMOG to rMTG, 3 both
CONN = {1: [(0, 1)], 2: [(1, 0)], 3: [(0, 1), (1, 0)]}
BOTH = CONN[3]


class Model:
    """a: intrinsic connections; b: those dissonance modulates; c: regions the film drives."""

    def __init__(self, a, b, c):
        self.par = ([("A", i, i) for i in range(2)] + [("A",) + k for k in a] + [("B",) + k for k in b] +
                    [("C", i) for i in c] + [("transit", 0), ("transit", 1), ("decay",), ("epsilon",)])
        # spm_dcm_fmri_priors.m
        self.pe = np.array([1 / 128 if q[0] == "A" and q[1] != q[2] else 0.0 for q in self.par])
        self.pc = np.array([{"A": 1 / 64, "B": 1.0, "C": 1.0}.get(q[0], 1 / 256) for q in self.par])

    def matrices(self, p):
        """Batch of parameter vectors -> A, B, C, transit, decay, epsilon."""
        n = len(p)
        a, b, c, tr = np.zeros((n, 2, 2)), np.zeros((n, 2, 2)), np.zeros((n, 2)), np.zeros((n, 2))
        de, ep = np.zeros(n), np.zeros(n)
        for k, q in enumerate(self.par):
            v = p[:, k]
            if q[0] == "A":
                a[:, q[1], q[2]] = v
            elif q[0] == "B":
                b[:, q[1], q[2]] = v
            elif q[0] == "C":
                c[:, q[1]] = v
            elif q[0] == "transit":
                tr[:, q[1]] = v
            elif q[0] == "decay":
                de = v
            else:
                ep = v
        return a, b, c, tr, de, ep


def bilinear(a, b, c, tr, de):
    """Bilinear approximation of the neuronal and haemodynamic equations at rest (spm_fx_fmri.m,
    spm_bireduce.m). States: 1, then x, s, ln f, ln v, ln q for the two regions in turn."""
    n = len(a)
    m0, mu, mb = (np.zeros((n, 11, 11)) for _ in range(3))
    for r in range(2):
        x, s, f, v, q = (1 + r + 2 * k for k in range(5))
        m0[:, x, x] = -np.exp(a[:, r, r]) / 2
        m0[:, x, 2 - r] = a[:, r, 1 - r]
        mb[:, x, 2 - r] = b[:, r, 1 - r]
        mu[:, x, 0] = c[:, r] / 16
        tt = 2 * np.exp(tr[:, r])
        m0[:, s, x], m0[:, s, s], m0[:, s, f] = 1, -0.64 * np.exp(de), -0.32
        m0[:, f, s] = 1
        m0[:, v, f], m0[:, v, v] = 1 / tt, -1 / (0.32 * tt)
        m0[:, q, f] = (1 + 0.6 * np.log(0.6) / 0.4) / tt
        m0[:, q, v], m0[:, q, q] = -(1 / 0.32 - 1) / tt, -1 / tt
    return m0, mu, mb


class Inputs:
    """Piecewise constant inputs and the times at which the response is read (spm_int.m)."""

    def __init__(self, film, diss):
        u = np.column_stack([film, diss])
        n = len(u)
        d = int(round(TR / 2 / DT))
        read = np.arange(NSCAN) * T + d - 1
        change = np.r_[0, np.flatnonzero(np.any(np.diff(u, axis=0), axis=1)) + 1]
        t = np.unique(np.r_[read, change])
        t = t[t < n]
        dt = np.r_[np.diff(t), 0]
        uu = np.column_stack([u[t], dt])
        self.kinds, self.kind = np.unique(uu, axis=0, return_inverse=True)
        self.scan = np.full(len(t), -1)
        self.scan[np.searchsorted(t, read)] = np.arange(NSCAN)


def predict(model, p, inp):
    """BOLD of both regions for a batch of parameter vectors: batch x scans x 2 (spm_int.m, spm_gx_fmri.m)."""
    a, b, c, tr, de, ep = model.matrices(p)
    m0, mu, mb = bilinear(a, b, c, tr, de)
    step = [expm((m0 + k[0] * mu + k[1] * mb) * k[2] * DT) for k in inp.kinds]
    x = np.zeros((len(p), 11, 1))
    x[:, 0] = 1
    st = np.empty((len(p), NSCAN, 4))
    for kind, scan in zip(inp.kind, inp.scan):
        if scan >= 0:
            st[:, scan] = x[:, 7:11, 0]
        x = step[kind] @ x
    v, q = np.exp(st[..., :2]), np.exp(st[..., 2:])
    e = np.exp(ep)[:, None, None]
    k1, k2, k3 = 4.3 * 40.3 * 0.4 * 0.04, e * 25 * 0.4 * 0.04, 1 - e
    return 4 * (k1 - k1 * q + k2 - k2 * q / v + k3 - k3 * v)


def spm_dx(h, g, v):
    """Regularised ascent for a negative definite curvature h (spm_dx.m)."""
    w, u = np.linalg.eigh(h)
    t = np.exp(v - np.sum(np.log(np.abs(w))) / len(w))
    return u @ (np.where(np.abs(w) * t > 1e-12, np.expm1(w * t) / w, t) * (u.T @ g))


def estimate(model, y, x0, inp, nmax=128):
    """Variational Laplace (spm_nlsi_GN.m, with the settings of spm_dcm_estimate.m).
    Returns posterior means, their covariance and the free energy."""
    y = y - y.mean(0)
    y = y * 4 / max(y.max() - y.min(), 4)
    ns, k0 = len(y), x0.shape[1]
    yv = y.T.reshape(-1)
    du = np.kron(np.eye(2), x0)
    npar = len(model.pe)
    ipc = np.diag(np.r_[1 / model.pc, np.full(2 * k0, 1e-8)])
    p = np.r_[np.zeros(npar), np.linalg.pinv(du) @ yv]
    he, ihc = np.full(2, 6.0), np.eye(2) * 128.0
    h = he.copy()
    best, v, crit = {"F": -np.inf}, -4.0, [False] * 4
    reg = np.repeat([0, 1], ns)
    def jac(p):
        b = model.pe + p[:npar] + np.vstack([np.zeros(npar), np.eye(npar) * np.exp(-8)])
        f = predict(model, b, inp).transpose(0, 2, 1).reshape(npar + 1, -1)
        return f[0], ((f[1:] - f[0]) / np.exp(-8)).T
    for it in range(nmax):
        with np.errstate(all="ignore"):
            f, d = jac(p)
        bad = not np.isfinite(d).all() or np.abs(d).sum(1).max() > np.exp(32)
        for _ in range(4):
            if not bad or it == 0:
                break
            v = min(v - 2, -4)
            p = best["p"] + spm_dx(hpp, gp, v)
            with np.errstate(all="ignore"):
                f, d = jac(p)
            bad = not np.isfinite(d).all() or np.abs(d).sum(1).max() > np.exp(32)
        if bad:
            raise FloatingPointError("no convergence")
        e = yv - f - du @ p[npar:]
        j = -np.column_stack([d, du])
        jj = [j[reg == r].T @ j[reg == r] for r in (0, 1)]
        ee = np.array([e[reg == r] @ e[reg == r] for r in (0, 1)])
        for _ in range(8):
            w = np.exp(h) + np.exp(-32)
            cp = np.linalg.inv(w[0] * jj[0] + w[1] * jj[1] + ipc)
            dh = h - he
            gh = ns / 2 - np.exp(h) * ee / 2 - np.exp(h) * np.array([np.sum(cp * a) for a in jj]) / 2 - ihc @ dh
            hh = -np.eye(2) * ns / 2 - ihc
            ch = np.linalg.inv(-hh)
            st = np.clip(spm_dx(hh, gh, 4), -1, 1)
            h = h + st
            if gh @ st < 1e-2:
                break
        fe = (ns * np.log(w).sum() / 2 - w @ ee / 2 - len(yv) * np.log(2 * np.pi) / 2
              + np.linalg.slogdet(ipc @ cp)[1] / 2 - p @ ipc @ p / 2
              + np.linalg.slogdet(ihc @ ch)[1] / 2 - dh @ ihc @ dh / 2)
        if fe > best["F"] or it < 2:
            wt = w[reg]
            best = {"F": fe, "p": p.copy(), "h": h.copy(), "cp": cp, "f": f}
            gp, hpp = -j.T @ (wt * e) - ipc @ p, -(j.T * wt) @ j - ipc
            v = min(v + 0.5, 4)
        else:
            p, h = best["p"].copy(), best["h"].copy()
            v = min(v - 2, -4)
        dp = spm_dx(hpp, gp, v)
        p = p + dp
        crit = [gp @ dp < 1e-1] + crit[:3]
        if all(crit):
            break
    ep = model.pe + best["p"][:npar]
    r = yv - best["f"] - du @ best["p"][npar:]
    r0 = yv - du @ (np.linalg.pinv(du) @ yv)
    return {"Ep": dict(zip(model.par, ep)), "Cp": best["cp"][:npar, :npar], "F": float(best["F"]), "it": it + 1,
            "r2": 1 - (r @ r) / (r0 @ r0)}


def bms(lme, rng, nsamp=1_000_000):
    """Random effects model selection (spm_BMS.m): expected and exceedance probabilities, and
    each subject's posterior over models."""
    lme = np.asarray(lme, float)
    al = np.ones(lme.shape[1])
    for _ in range(10000):
        u = lme + digamma(al) - digamma(al.sum())
        g = np.exp(u - u.max(1, keepdims=True))
        g /= g.sum(1, keepdims=True)
        new = 1 + g.sum(0)
        done = np.linalg.norm(new - al) < 1e-3
        al = new
        if done:
            break
    r = rng.gamma(al, size=(nsamp, len(al)))
    return al / al.sum(), np.bincount(r.argmax(1), minlength=len(al)) / nsamp, g
E
cd $TMPDIR/w; cat > d1.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,pickle,time; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, dcm, numpy as np
O,fs,R=pickle.load(open("O.pkl","rb")); z=b.open_figshare(); tm={"A":b.read_timing(z,fs[1][1]),"B":b.read_timing(z,fs[10][1])}
pickle.dump({s:(O[s]["voi"],O[s]["x0"]) for s in O},open("V.pkl","wb")); pickle.dump((tm,fs),open("tm.pkl","wb"))
def inp(t): 
    s={c:b.stimulus(t[c])[32:] for c in b.CONDS}; return dcm.Inputs(sum(s.values()),s["dissonance"])
I=inp(tm["A"]); print(I.kinds.shape,len(I.kind))
# synthetic recovery
rng=np.random.default_rng(1); M3=dcm.Model(dcm.BOTH,dcm.BOTH,[0]); tr={("A",0,1):.3,("A",1,0):.4,("B",0,1):.0,("B",1,0):.4,("C",0):1.}
p=np.array([tr.get(q,0) for q in M3.par]); y=dcm.predict(M3,p[None],I)[0]; print("sig sd",y.std(0)); x0=np.column_stack([np.ones(403),b.hpf_basis()])
y=y+rng.normal(size=y.shape)*y.std(0)*.7
for k in(1,2,3):
    t0=time.time(); r=dcm.estimate(dcm.Model(dcm.BOTH,dcm.CONN[k],[0]),y,x0,I); print(k,r["F"],r["it"],r["r2"],{q:round(v,3) for q,v in r["Ep"].items()},time.time()-t0)
v=O[1]["voi"]; Y=np.column_stack([v["lMOG"]["y"],v["rMTG"]["y"]]); print("range",np.ptp(Y,axis=0))
for k in(1,2,3):
    t0=time.time(); r=dcm.estimate(dcm.Model(dcm.CONN[k],dcm.CONN[k],[0,1]),Y,O[1]["x0"],I); print(k,r["F"],r["it"],r["r2"],{q:round(v,4) for q,v in r["Ep"].items()},time.time()-t0)
E
v/bin/python d1.py
```

```
function [dx] = spm_dx(dfdx,f,t)
nmax  = 512;                        % threshold for numerical approximation
if nargin < 3, t = Inf; end         % integration time
xf    = f; f = spm_vec(f);          % vectorise
n     = length(f);                  % dimensionality
sw  = warning('off','MATLAB:log:logOfZero');
if iscell(t)
    t      = t{:};
    if isscalar(t)
        t  = exp(t - spm_logdet(dfdx)/n);
    else
        t  = exp(t - log(diag(-dfdx)));
    end
end
warning(sw);
if min(t) > exp(16)
    dx = -spm_pinv(dfdx)*f;
else
    if isvector(t), t = diag(t); end
    J = spm_cat({0  []      ;
[... 69 more lines not kept]
```

**Agent**

DCM fits take about 0.15 s each. Running every deterministic reading, plus recovery tests for the DCM and PPI ports.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > d2.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,pickle,time; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, dcm, numpy as np
from concurrent.futures import ProcessPoolExecutor
V=pickle.load(open("V.pkl","rb")); tm,fs=pickle.load(open("tm.pkl","rb")); S=sorted(fs)
def inp(t): 
    s={c:b.stimulus(t[c])[32:] for c in b.CONDS}; return dcm.Inputs(sum(s.values()),s["dissonance"])
def f(s):
    I=inp(tm[fs[s][0]]); v,x0=V[s]; o={}
    for vo in("","_fixed"):
        Y=np.column_stack([v[r+vo]["y"] for r in("lMOG","rMTG")])
        for c in([0],[1],[0,1]):
            for st in("a","b"):
                for k in(1,2,3): o[vo,tuple(c),st,k]=dcm.estimate(dcm.Model(dcm.CONN[k] if st=="a" else dcm.BOTH,dcm.CONN[k],c),Y,x0,I)
    return s,o
if __name__=="__main__":
    t0=time.time()
    with ProcessPoolExecutor(4) as ex: D=dict(ex.map(f,S))
    pickle.dump(D,open("D.pkl","wb")); print(time.time()-t0)
    for vo in("","_fixed"):
        for c in((0,),(1,),(0,1)):
            for st in("a","b"):
                L=np.array([[D[s][vo,c,st,k]["F"] for k in(1,2,3)] for s in S]); e,x,g=dcm.bms(L,np.random.default_rng(0))
                E=lambda q:sum(g[i,k-1]*D[s][vo,c,st,k]["Ep"].get(q,0) for i,s in enumerate(S) for k in(1,2,3))/len(S)
                print(vo or "own",c,st,"r",e.round(3),"xp",x.round(3),"wins",np.bincount(L.argmax(1),minlength=3),"dF",(L-L[:,:1]).sum(0).round(1),"B fb %.4f A fb %.4f"%(E(("B",0,1)),E(("A",0,1))),"m1 only %.4f %.4f"%tuple(np.mean([D[s][vo,c,st,1]["Ep"][q] for s in S]) for q in(("B",0,1),("A",0,1))),"r2",round(np.mean([D[s][vo,c,st,3]["r2"] for s in S]),3))
E
cat > d3.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,pickle; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, dcm, numpy as np
from d2 import inp
tm,fs=pickle.load(open("tm.pkl","rb")); I=inp(tm["A"]); rng=np.random.default_rng(1); x0=np.column_stack([np.ones(403),b.hpf_basis()])
for truth in(1,2,3):
    L=[];Bs=[]
    for n in range(8):
        M=dcm.Model(dcm.CONN[truth],dcm.CONN[truth],[0,1]); p=M.pe.copy()
        for i,q in enumerate(M.par):
            if q[0]=="A" and q[1]!=q[2]: p[i]=.2
            if q[0]=="B": p[i]=.4
            if q[0]=="C": p[i]=.15
        y=dcm.predict(M,p[None],I)[0]; y=y+rng.normal(size=y.shape)*y.std(0)*1
        r=[dcm.estimate(dcm.Model(dcm.CONN[k],dcm.CONN[k],[0,1]),y,x0,I) for k in(1,2,3)]; L.append([q["F"] for q in r]); Bs.append([v for q,v in r[truth-1]["Ep"].items() if q[0]=="B"])
    L=np.array(L); print("truth",truth,"wins",np.bincount(L.argmax(1),minlength=3),"B true .4 est",np.mean(Bs,0),"dF",(L-L.max(1,keepdims=True)).mean(0).round(1),"scale sd",y.std(0))
# PPI positive control
t=tm["A"]; X=np.column_stack([b.convolve_sample(b.stimulus(t[c])) for c in b.CONDS]); d=b.stimulus(t["dissonance"]); c=b.stimulus(t["consonance"]); h=b.spm_hrf(b.DT)
A=[]
for n in range(12):
    e=np.convolve(rng.normal(size=403*16),np.exp(-np.arange(64)/16))[:403*16]; e/=e.std(); k=np.arange(403)*16+7
    cp=.5+.5*(d-c)[32:]; s=np.convolve(e,h)[k]; y=np.convolve(e*cp,h)[k]
    s=s/s.std()+rng.normal(size=403)*.5; y=y/y.std()+rng.normal(size=403)*.5
    f=lambda a:a-x0[:,1:]@(x0[:,1:].T@a)
    for kk,P in b.ppi_regressors(f(s-s.mean()),d-c,np.eye(403),np.column_stack([f(np.ones(403)),x0[:,1:]])).items():
        P=np.column_stack([f(P),f(np.ones(403))]); be,rs,*_=np.linalg.lstsq(P,f(y),rcond=None); A.append((kk,be[0]/np.sqrt(rs[0]/392*np.linalg.inv(P.T@P)[0,0])))
for kk in("deconvolved","product"): print("PPI control t",kk,np.round([v for q,v in A if q==kk],1))
E
v/bin/python d2.py & v/bin/python d3.py & wait
```

```
entries/bravo-2024/dcm.py:99: RuntimeWarning: overflow encountered in exp
  v, q = np.exp(st[..., :2]), np.exp(st[..., 2:])
entries/bravo-2024/dcm.py:102: RuntimeWarning: invalid value encountered in multiply
  return 4 * (k1 - k1 * q + k2 - k2 * q / v + k3 - k3 * v)
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/linalg/_linalg.py:2366: RuntimeWarning: invalid value encountered in slogdet
  sign, logdet = _umath_linalg.slogdet(a, signature=signature)
truth 1 wins [8 0 0] B true .4 est [0.30601431] dF [ 0.  -8.5 -3.1] scale sd [0.37760787 0.23947705]
truth 2 wins [0 6 2] B true .4 est [0.34403612] dF [-9.9 -0.9 -2.1] scale sd [0.24226221 0.38916862]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/d3.py", line 15, in <module>
    r=[dcm.estimate(dcm.Model(dcm.CONN[k],dcm.CONN[k],[0,1]),y,x0,I) for k in(1,2,3)]; L.append([q["F"] for q in r]); Bs.append([v for q,v in r[truth-1]["Ep"].items() if q[0]=="B"])
       ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/bravo-2024/dcm.py", line 171, in estimate
    dp = spm_dx(hpp, gp, v)
  File "entries/bravo-2024/dcm.py", line 107, in spm_dx
    w, u = np.linalg.eigh(h)
           ~~~~~~~~~~~~~~^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 1654, in eigh
    w, vt = gufunc(a, signature=signature)
            ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/spm; date -u; for f in spm_DEM_eval spm_DEM_eval_diff spm_DEM_diff; do curl -sfL -O https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/$f.m; done; for f in spm_DEM_set spm_DEM_M_set spm_DEM_eval spm_DEM_eval_diff spm_LAP_pg; do echo "### $f"; sed -E '/^\s*%/d;/^\s*$/d' $f.m; done; grep -n "expm1\|function\|norm" spm_inv.m 2>/dev/null; curl -sfL https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/spm_inv.m | sed -E '/^\s*%/d;/^\s*$/d'; curl -sfL https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/spm_speye.m | sed -E '/^\s*%/d;/^\s*$/d'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > entries/bravo-2024/sdcm.py <<'E'
"""Stochastic DCM of two regions without a driving input, after SPM12's spm_LAP.m and the settings that
spm_dcm_estimate.m gives it (github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8).
SPM12 switches to this scheme by itself when no region receives a driving input, which is how the SI
Appendix's "Extrinsic parameters were not estimated" reads in SPM12 (claims file O10, input reading a).

Hidden states x (10): neuronal activity, signal, ln flow, ln volume, ln deoxyhaemoglobin, each for lMOG
and rMTG. One cause v, the dissonance input. Generalised coordinates of order 5 (states) and 3 (causes).
Derivatives are finite differences, as in SPM12."""
import numpy as np
from numba import njit

from bravo import DT, NSCAN, T, TR, dct

N, D, NX, NY = 5, 3, 10, 2
NE, NU = (NY + 1 + NX) * N, NX * N + D
H = np.exp(-8.0)


def dem_r(n, s):
    """Precision of generalised fluctuations with Gaussian autocorrelation (spm_DEM_R.m)."""
    r = np.zeros(2 * n - 1)
    k = np.arange(n)
    r[::2] = np.cumprod(1 - 2.0 * k) / (np.sqrt(2) * s) ** (2 * k)
    return np.linalg.inv(np.array([r[i:i + n] * (-1) ** i for i in range(n)]))


def embed(y, n, delay=0.0):
    """Generalised coordinates of a series at each scan (spm_DEM_embed.m): scans x order."""
    m = len(y)
    out = np.empty((m, n))
    fact = np.cumprod(np.r_[1, np.arange(1, n)])
    for t in range(1, m + 1):
        s = t - delay
        k = np.arange(1, n + 1) + int(np.fix(s - (n + 1) / 2))
        x = s - k.min() + 1
        e = np.linalg.inv((np.arange(1, n + 1)[:, None] - x) ** np.arange(n) / fact)
        out[t - 1] = e @ y[np.clip(k, 1, m) - 1]
    return out


@njit(cache=False)
def fun(x, v, q, a0, kind, ii, jj):
    """Motion of the states times TR (spm_fx_fmri.m) and BOLD (spm_gx_fmri.m); q: free parameters."""
    a = np.zeros((2, 2))
    a[0, 1], a[1, 0] = a0[0, 1], a0[1, 0]
    tr = np.zeros(2)
    de = ep = 0.0
    for k in range(len(q)):
        if kind[k] == 0:
            a[ii[k], jj[k]] += q[k]
        elif kind[k] == 1:
            a[ii[k], jj[k]] += v * q[k]
        elif kind[k] == 2:
            tr[ii[k]] = q[k]
        elif kind[k] == 3:
            de = q[k]
        else:
            ep = q[k]
    f, g = np.empty(10), np.empty(2)
    for r in range(2):
        z, s, fl, vo, dq = x[r], x[2 + r], np.exp(x[4 + r]), np.exp(x[6 + r]), np.exp(x[8 + r])
        tt = 2 * np.exp(tr[r])
        fv = vo ** (1 / 0.32)
        ff = (1 - 0.6 ** (1 / fl)) / 0.4
        f[r] = (-np.exp(a[r, r]) / 2 * z + a[r, 1 - r] * x[1 - r]) * 2.0
        f[2 + r] = (z - 0.64 * np.exp(de) * s - 0.32 * (fl - 1)) * 2.0
        f[4 + r] = s / fl * 2.0
        f[6 + r] = (fl - fv) / (tt * vo) * 2.0
        f[8 + r] = (ff * fl - fv * dq / vo) / (tt * dq) * 2.0
        e = np.exp(ep)
        k1, k2, k3 = 4.3 * 40.3 * 0.4 * 0.04, e * 25 * 0.4 * 0.04, 1 - e
        g[r] = 4 * (k1 - k1 * dq + k2 - k2 * dq / vo + k3 - k3 * vo)
    return f, g


@njit(cache=False)
def first(x, v, q, a0, kind, ii, jj):
    """Values and first derivatives with respect to states, cause and parameters."""
    h = np.exp(-8.0)
    f, g = fun(x, v, q, a0, kind, ii, jj)
    fx, gx = np.empty((10, 10)), np.empty((2, 10))
    for i in range(10):
        y = x.copy()
        y[i] += h
        a, b = fun(y, v, q, a0, kind, ii, jj)
        fx[:, i], gx[:, i] = (a - f) / h, (b - g) / h
    a, b = fun(x, v + h, q, a0, kind, ii, jj)
    fv = (a - f) / h
    fp, gp = np.empty((10, len(q))), np.empty((2, len(q)))
    for i in range(len(q)):
        y = q.copy()
        y[i] += h
        a, b = fun(x, v, y, a0, kind, ii, jj)
        fp[:, i], gp[:, i] = (a - f) / h, (b - g) / h
    return f, g, fx, gx, fv, fp, gp


@njit(cache=False)
def phi1(a, f):
    """Integral of exp(a t) f over t from 0 to 1 (spm_dx.m with unit time), by scaling and squaring."""
    n = len(f) + 1
    m = np.zeros((n, n))
    m[1:, 0] = f
    m[1:, 1:] = a
    nrm = 0.0
    for i in range(n):
        nrm = max(nrm, np.abs(m[i, 1:]).sum())
    s = max(0, int(np.ceil(np.log2(nrm + 1e-300))) + 1)
    m = m / 2.0 ** s
    c, e, p = 1.0, np.eye(n), np.eye(n)
    dd = np.eye(n)
    for k in range(1, 7):
        c *= (6 - k + 1) / (k * (12 - k + 1))
        p = m @ p
        e += c * p
        dd += c * p if k % 2 == 0 else -c * p
    e = np.linalg.solve(dd, e)
    for _ in range(s):
        e = e @ e
    return e[1:, 0]


@njit(cache=False)
def inv(a):
    return np.linalg.inv(a + np.eye(len(a)) * np.exp(-32.0))


@njit(cache=False)
def logdet(a):
    return np.linalg.slogdet(a)[1]


@njit(cache=False)
def lap(ys, us, a0, kind, ii, jj, pc, rh, pxo, phi_b, nmax):
    ns, n, d, nx, ny = ys.shape[0], 5, 3, 10, 2
    ne, nu, npar = 65, 53, len(pc)
    nb = npar + 2
    pu = np.zeros((nu, nu))
    for i in range(n):
        for j in range(n):
            for k in range(nx):
                pu[i * nx + k, j * nx + k] = pxo[i, j] * np.exp(6.0)
    pp = np.diag(1 / pc)
    dus = np.zeros((nu, nu))
    for k in range(nx * (n - 1)):
        dus[k, k + nx] = 1
    dus[50, 51] = dus[51, 52] = 1
    dy, dc = np.zeros((ne, ny * n)), np.zeros((ne, d))
    for i in range(n):
        dy[3 * i, 2 * i] = dy[3 * i + 1, 2 * i + 1] = 1
    for i in range(d):
        dc[3 * i + 2, i] = -1
    jac = np.zeros((66, 66))
    for k in range(8):
        jac[k, k + 2] = 1
    jac[63, 64] = jac[64, 65] = 1
    x, v = np.zeros((n, nx)), np.zeros(n)
    x1, v1 = x.copy(), v.copy()
    qp, qh, db = np.zeros(npar), np.full(2, 6.0), np.zeros(nb)
    bp, bh = qp.copy(), qh.copy()
    bb = np.zeros((nb, nb))
    have = False
    dt, conv, last = 0.0, -4, -np.inf
    sp, sc = np.zeros((ns, npar)), np.zeros((ns, npar, npar))
    fp_, fc_ = sp.copy(), sc.copy()
    sh, shc = np.zeros((ns, 2)), np.zeros((ns, 2, 2))
    it = 0
    for it in range(1, nmax + 1):
        if it > 1:
            x[:], v[:] = x1, v1
        fsum = 0.0
        gxp, fxp, fvp = np.zeros((npar, 3, nx)), np.zeros((npar, nx, nx)), np.zeros((npar, nx))
        for t in range(ns):
            f, g, fx, gx, fv, fp, gp = first(x[0], v[0], qp, a0, kind, ii, jj)
            if t == 0:                       # second derivatives are taken once per iteration (linear = 4)
                h = np.exp(-8.0)
                for i in range(npar):
                    q = qp.copy()
                    q[i] += h
                    _, _, a, b, c, _, _ = first(x[0], v[0], q, a0, kind, ii, jj)
                    fxp[i], gxp[i, :2], fvp[i] = (a - fx) / h, (b - gx) / h, (c - fv) / h
                x1[:], v1[:] = x, v
            y, u = ys[t], us[t]              # orders x regions; orders
            e = np.zeros(ne)
            e[0], e[1], e[2] = y[0, 0] - g[0], y[0, 1] - g[1], v[0] - u[0]
            for i in range(1, n):
                r = gx @ x[i]
                e[3 * i], e[3 * i + 1] = y[i, 0] - r[0], y[i, 1] - r[1]
                e[3 * i + 2] = v[i] - (u[i] if i < d else 0.0)
            e[15:25] = x[1] - f
            for i in range(1, n - 1):
                e[15 + 10 * i:25 + 10 * i] = x[i + 1] - fx @ x[i] - fv * v[i]
            du, dp = np.zeros((ne, nu)), np.zeros((ne, npar))
            for i in range(n):
                du[3 * i:3 * i + 2, 10 * i:10 * i + 10] = -gx
                du[15 + 10 * i:25 + 10 * i, 10 * i:10 * i + 10] = -fx
                if i < n - 1:
                    for k in range(nx):
                        du[15 + 10 * i + k, 10 * i + 10 + k] += 1
                if i < d:
                    du[3 * i + 2, 50 + i] = 1
                    du[15 + 10 * i:25 + 10 * i, 50 + i] = -fv
                if i == 0:
                    dp[0:2], dp[15:25] = -gp, -fp
                else:
                    for k in range(npar):
                        dp[3 * i:3 * i + 2, k] = -(gxp[k, :2] @ x[i])
                        dp[15 + 10 * i:25 + 10 * i, k] = -(fxp[k] @ x[i] + fvp[k] * v[i])
            prec = np.array([np.exp(qh[0]), np.exp(qh[1]), np.exp(16.0)])
            iS = np.zeros((ne, ne))
            dS = np.zeros((2, ne, ne))
            for i in range(n):
                for j in range(n):
                    for k in range(3):
                        iS[3 * i + k, 3 * j + k] = rh[i, j] * prec[k]
                        if k < 2:
                            dS[k, 3 * i + k, 3 * j + k] = rh[i, j] * prec[k]
                    for k in range(nx):
                        iS[15 + 10 * i + k, 15 + 10 * j + k] = rh[i, j] * np.exp(12.0)
            su, spp = iS @ du, iS @ dp
            eu = np.concatenate((x.copy().reshape(-1), v[:d].copy()))
            eh = qh - 6.0
            lu = su.T @ e + pu @ eu
            lp = spp.T @ e + pp @ qp
            deh = np.stack((dS[0] @ e, dS[1] @ e))
            q2 = np.array([deh[0] @ e, deh[1] @ e])
            lh = q2 / 2 - 2.5 + 128.0 * eh
            luu, lpp = du.T @ su + pu, dp.T @ spp + pp
            lup = su.T @ dp
            lhp = deh @ dp
            aa = np.zeros((nu + npar, nu + npar))
            aa[:nu, :nu], aa[nu:, nu:], aa[:nu, nu:], aa[nu:, :nu] = luu, lpp, lup, lup.T
            bbn = np.zeros((nb, nb))
            bbn[:npar, :npar], bbn[:npar, npar:], bbn[npar:, :npar] = lpp, lhp.T, lhp
            hh = np.diag(q2 / 2 + 128.0)
            bbn[npar:, npar:] = hh
            cup = inv(aa)
            da = np.zeros((ne, nu + npar))
            da[:, :nu], da[:, nu:] = du, dp
            dac = da @ cup
            hdb = np.zeros(nb)
            for k in range(2):
                hdb[npar + k] = np.sum((dS[k] @ da) * dac) / 2
            m = su @ cup[:nu, :nu] + spp @ cup[nu:, :nu]
            for k in range(npar):
                s = 0.0
                for i in range(n):
                    s -= np.sum(gxp[k, :2] * m[3 * i:3 * i + 2, 10 * i:10 * i + 10])
                    s -= np.sum(fxp[k] * m[15 + 10 * i:25 + 10 * i, 10 * i:10 * i + 10])
                    if i < d:
                        s -= np.sum(fvp[k] * m[15 + 10 * i:25 + 10 * i, 50 + i])
                hdb[k] = s
            sp[t], sc[t], sh[t], shc[t] = qp, cup[nu:, nu:], qh, inv(hh)
            # free energy of the states: data errors and the states of order 0 only, as spm_LAP selects them
            l = 0.0
            for i in range(n):
                for j in range(n):
                    for k in range(2):
                        l -= e[3 * i + k] * rh[i, j] * prec[k] * e[3 * j + k] / 2
            p0 = pxo[0, 0] * np.exp(6.0)
            l -= p0 * np.sum(x[0] ** 2) / 2
            l += -n * ny * np.log(2 * np.pi) / 2 + (2 * logdet(rh) + n * (qh[0] + qh[1])) / 2
            l += logdet(p0 * cup[:nx, :nx].copy()) / 2
            fsum += l
            if have:
                bb = bb * (1 - 1 / ns) + bbn / ns
            else:
                bb, have = bbn + 32.0 * np.eye(nb), True
            cb = inv(bb + np.diag(np.diag(bb)) * np.exp(dt))
            lb = cb @ np.concatenate((lp, lh))
            hb = cb @ hdb
            # one scan forward
            yv = y.copy().reshape(-1)
            jac[10:63, :10] = -(su.T @ dy)
            jac[10:63, 10:63] = dus - luu
            jac[10:63, 63:] = -(su.T @ dc)
            fr = np.empty(66)
            fr[:10] = jac[:10, :10].copy() @ yv
            fr[10:63] = dus @ eu - lu
            fr[63], fr[64], fr[65] = u[1], u[2], 0.0
            dq = phi1(jac, fr)[10:63]
            x += dq[:50].copy().reshape(n, nx)
            v[:d] += dq[50:]
            fd = -ns * db - lb - hb
            bstep = phi_b[0, 0] * db + phi_b[0, 1] * fd
            db = db + phi_b[1, 0] * db + phi_b[1, 1] * fd
            qp = qp + bstep[:npar]
            qh = qh + bstep[npar:]
            if not (np.isfinite(qp).all() and np.isfinite(x).all() and np.isfinite(qh).all()):
                return np.full(npar, np.nan), np.full((npar, npar), np.nan), np.nan, it, qh
        qs, es = np.zeros((npar, npar)), np.zeros(npar)
        hs, hm = np.zeros((2, 2)), np.zeros(2)
        for t in range(ns):
            p = inv(sc[t])
            es += p @ sp[t]
            qs += p
            p = inv(shc[t])
            hm += p @ sh[t]
            hs += p
        es, hm = inv(qs) @ es, inv(hs) @ hm - 6.0
        cp, ch = inv(qs + (1 - ns) * pp), inv(hs + (1 - ns) * 128.0 * np.eye(2))
        fe = (fsum - es @ pp @ es / 2 - 128.0 * np.sum(hm ** 2) / 2 + logdet(pp @ cp) / 2 +
              logdet(128.0 * ch) / 2)
        if fe < last and it > 4:
            qp, qh = bp.copy(), bh.copy()
            dt = max(dt + 2, 2.0)
            if dt > 6:
                conv = 1
        else:
            if fe - last < 1:
                conv += 1
            last = fe
            bp, bh = qp.copy(), qh.copy()
            dt = max(dt - 1, -8.0)
        if conv > 0:
            break
        fp_[:], fc_[:] = sp, sc
    qs, es = np.zeros((npar, npar)), np.zeros(npar)
    for t in range(ns):
        p = inv(fc_[t])
        es += p @ fp_[t]
        qs += p
    return inv(qs) @ es, inv(qs + (1 - ns) * pp), last, it, qh


def estimate(a, b, y, diss, nmax=32):
    """a, b: lists of (to, from) for the intrinsic and the modulated connections. y: scans x 2.
    diss: dissonance input in microtime. Returns posterior means, covariance and free energy."""
    y = y - y.mean(0)
    y = y * 4 / max(y.max() - y.min(), 4)
    u = dct(NSCAN, NSCAN) * np.sqrt(1 / T) @ (dct(NSCAN * T, NSCAN).T @ diss)
    par = ([("A", i, i) for i in range(2)] + [("A",) + k for k in a] + [("B",) + k for k in b] +
           [("transit", 0, 0), ("transit", 1, 0), ("decay", 0, 0), ("epsilon", 0, 0)])
    kind = np.array([("A", "B", "transit", "decay", "epsilon").index(q[0]) for q in par])
    pc = np.array([1 / 64, 1.0, 1 / 256, 1 / 256, 1 / 256])[kind]
    a0 = np.zeros((2, 2))
    for k in a:
        a0[k] = 1 / 128
    ys = np.stack([embed(y[:, r], N, 0.5) for r in range(2)], 2)
    from scipy.linalg import expm
    j = np.zeros((4, 4))                     # the parameters move as b' = d, d' = -b - ns d
    j[0, 1], j[1, 0], j[1, 1], j[0, 2], j[1, 3] = 1, -1, -NSCAN, 1, 1
    m, c, f, it, h = lap(ys, embed(u, D), a0, kind, np.array([q[1] for q in par]), np.array([q[2] for q in par]),
                         pc, dem_r(N, 0.5), dem_r(N, 2.0), expm(j)[:2, 2:], nmax)
    ep = {q: float(v) + (a0[q[1], q[2]] if q[0] == "A" else 0.0) for q, v in zip(par, m)}
    return {"Ep": ep, "Cp": c, "F": float(f), "it": it, "h": h}
E
cd $TMPDIR/w; cat > e1.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,pickle,time; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, dcm, sdcm, numpy as np
V=pickle.load(open("V.pkl","rb")); tm,fs=pickle.load(open("tm.pkl","rb"))
d=b.stimulus(tm["A"]["dissonance"])[32:]
v=V[1][0]; Y=np.column_stack([v["lMOG"]["y"],v["rMTG"]["y"]])
t0=time.time(); r=sdcm.estimate(dcm.CONN[1],dcm.CONN[1],Y,d,nmax=1); print("compile+1",time.time()-t0,r["F"])
for k in(1,2,3):
    t0=time.time(); r=sdcm.estimate(dcm.CONN[k],dcm.CONN[k],Y,d); print(k,time.time()-t0,r["it"],r["F"],{q:round(z,4) for q,z in r["Ep"].items()},r["h"],flush=True)
E
timeout 900 v/bin/python e1.py; date -u
```

```
entries/bravo-2024/sdcm.py:244: NumbaPerformanceWarning: '@' is faster on contiguous arrays, called on (Array(float64, 2, 'C', False, aligned=True), Array(float64, 2, 'A', False, aligned=True))
  m = su @ cup[:nu, :nu] + spp @ cup[nu:, :nu]
entries/bravo-2024/sdcm.py:281: NumbaPerformanceWarning: '@' is faster on contiguous arrays, called on (Array(float64, 2, 'A', False, aligned=True), Array(float64, 2, 'A', False, aligned=True))
  dq = phi1(jac, fr)[10:63]
compile+1 39.699074506759644 -177547.63937948798
1 4.3792808055877686 12 -116532.2793104788 {('A', 0, 0): np.float64(-0.6426), ('A', 1, 1): np.float64(-0.6796), ('A', 0, 1): np.float64(0.0872), ('B', 0, 1): 0.0629, ('transit', 0, 0): 0.8546, ('transit', 1, 0): 0.7284, ('decay', 0, 0): -0.8099, ('epsilon', 0, 0): -0.3695} [4.98936404 5.24838756]
2 4.369414329528809 12 -116305.88920230202 {('A', 0, 0): np.float64(-0.6976), ('A', 1, 1): np.float64(-0.6307), ('A', 1, 0): np.float64(0.062), ('B', 1, 0): 0.0575, ('transit', 0, 0): 0.8573, ('transit', 1, 0): 0.7188, ('decay', 0, 0): -0.8208, ('epsilon', 0, 0): -0.3692} [4.98688125 5.2519226 ]
3 4.186742782592773 11 -122156.0496760176 {('A', 0, 0): np.float64(-0.5251), ('A', 1, 1): np.float64(-0.4992), ('A', 0, 1): np.float64(0.1634), ('A', 1, 0): np.float64(0.1339), ('B', 0, 1): 0.0839, ('B', 1, 0): 0.0654, ('transit', 0, 0): 0.9366, ('transit', 1, 0): 0.7946, ('decay', 0, 0): -0.8125, ('epsilon', 0, 0): -0.3788} [4.97815433 5.24265832]
Sat Jan  2 17:59:02 UTC 2027
Shell cwd was reset to
```

**Agent**

The stochastic scheme runs (4 s per fit), but the free energies look too large. I'm checking the port's integrator against SciPy and testing it on simulated data.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > e2.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,pickle,time,warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,"entries/bravo-2024")
import bravo as b, dcm, sdcm, numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(0)
A=rng.normal(size=(20,20)); A=-(A@A.T)*1e6-np.diag(np.linspace(0,1,20)); f=rng.normal(size=20)
M=np.zeros((21,21)); M[1:,0]=f; M[1:,1:]=A; print("phi1 err",np.abs(sdcm.phi1(A,f)-expm(M)[1:,0]).max(), np.abs(sdcm.phi1(A,f)+np.linalg.solve(A,f)).max())
print("R",np.round(sdcm.dem_r(5,.5),3))
y=np.sin(np.arange(403)/8); e=sdcm.embed(y,5,0); print("embed",np.round(e[100],4),np.round([np.sin(100/8),np.cos(100/8)/8,-np.sin(100/8)/64],4))
tm,fs=pickle.load(open("tm.pkl","rb")); V=pickle.load(open("V.pkl","rb")); d=b.stimulus(tm["A"]["dissonance"])[32:]
# simulate: neuronal fluctuations smooth, true coupling, integrate at microtime with Euler
def sim(a01,a10,b01,b10,noise,rng):
    n=403*16; dt=b.DT; w=rng.normal(size=(n,2)); k=np.exp(-.5*(np.arange(-64,65)/16)**2); w=np.stack([np.convolve(w[:,i],k/np.sqrt((k**2).sum()),"same") for i in(0,1)],1)*.15
    x=np.zeros(10); out=np.zeros((403,2)); a0=np.array([[0,a01],[a10,0.]]); kind=np.array([1,1]); ii=np.array([0,1]); jj=np.array([1,0]); q=np.array([b01,b10]); v1=np.zeros(0)
    for t in range(n):
        ff,g=sdcm.fun(x,float(d[t]),q,a0,kind,ii,jj)
        if t%16==7: out[t//16]=g
        ff=ff/2; ff[:2]+=w[t]; x=x+dt*ff
    return out+rng.normal(size=out.shape)*noise, out
for (nm,pr,truth) in(("m1",(.4,0,.3,0),1),("m2",(0,.4,0,.3),2),("m3",(.3,.3,.3,.3),3)):
    for noise in(.1,):
        y,o=sim(*pr,noise,rng); print(nm,"sd",o.std(0).round(2),end=" ")
        for k in(1,2,3):
            r=sdcm.estimate(dcm.CONN[k],dcm.CONN[k],y,d); print(k,"F",round(r["F"]),"it",r["it"],{q[:3]:round(z,2) for q,z in r["Ep"].items() if q[0] in"AB"},r["h"].round(2),end=" | ",flush=True)
        print()
Y=np.column_stack([V[1][0][r]["y"] for r in("lMOG","rMTG")]); Y=Y-Y.mean(0); yy=sdcm.embed(Y[:,0],5,.5); print("real data gen sd",yy.std(0)); print("synthetic gen sd",sdcm.embed(y[:,0],5,.5).std(0)); R=sdcm.dem_r(5,.5); print("null quad",-.5*np.exp(6)*np.einsum("ti,ij,tj->",yy,R,yy))
E
v/bin/python e2.py; date -u
```

```
phi1 err 1.0113573390216346e-17 4.025100565352435e-18
R [[ 1.875  0.     0.625  0.     0.031]
 [-0.     1.25  -0.     0.125 -0.   ]
 [ 0.625  0.     0.5    0.     0.031]
 [ 0.     0.125  0.     0.021  0.   ]
 [ 0.031  0.     0.031  0.     0.003]]
embed [-0.0663  0.1247  0.001  -0.0019 -0.    ] [-0.0663  0.1247  0.001 ]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/e2.py", line 22, in <module>
    y,o=sim(*pr,noise,rng); print(nm,"sd",o.std(0).round(2),end=" ")
        ~~~^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/e2.py", line 16, in sim
    ff,g=sdcm.fun(x,float(d[t]),q,a0,kind,ii,jj)
         ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ZeroDivisionError: division by zero
Sat Jan  2 17:59:31 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/,1)\*.15/,1)*.06/; s/for noise in(.1,)/for noise in(.05,.3)/' e2.py; v/bin/python e2.py; date -u
```

```
phi1 err 1.0113573390216346e-17 4.025100565352435e-18
R [[ 1.875  0.     0.625  0.     0.031]
 [-0.     1.25  -0.     0.125 -0.   ]
 [ 0.625  0.     0.5    0.     0.031]
 [ 0.     0.125  0.     0.021  0.   ]
 [ 0.031  0.     0.031  0.     0.003]]
embed [-0.0663  0.1247  0.001  -0.0019 -0.    ] [-0.0663  0.1247  0.001 ]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/e2.py", line 22, in <module>
    y,o=sim(*pr,noise,rng); print(nm,"sd",o.std(0).round(2),end=" ")
        ~~~^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/e2.py", line 16, in sim
    ff,g=sdcm.fun(x,float(d[t]),q,a0,kind,ii,jj)
         ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ZeroDivisionError: division by zero
Sat Jan  2 17:59:46 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > e3.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, sdcm, numpy as np
tm,fs=pickle.load(open("tm.pkl","rb")); d=b.stimulus(tm["A"]["dissonance"])[32:]; print(d.min(),d.max(),np.unique(d)[:5],len(d), np.nonzero(d)[0][[0,-1]]*b.DT)
c=sum(b.stimulus(tm["A"][k])[32:] for k in b.CONDS); print(np.unique(c)); 
k=np.nonzero(np.diff(d))[0]; print(len(k),(k[:10]+1)*b.DT,d[k[:10]+1])
E
v/bin/python e3.py
```

```
0.0 2.0 [0. 1. 2.] 6448 [350.375 471.875]
[0. 1. 2.]
74 [350.375 353.875 354.    357.375 357.5   360.875 361.    364.375 364.5
 365.875] [1. 2. 1. 2. 1. 2. 1. 2. 1. 2.]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/,1)\*.06/,1)*.015/' e2.py; v/bin/python e2.py | tail -12; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/e2.py", line 22, in <module>
    y,o=sim(*pr,noise,rng); print(nm,"sd",o.std(0).round(2),end=" ")
        ~~~^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/e2.py", line 16, in sim
    ff,g=sdcm.fun(x,float(d[t]),q,a0,kind,ii,jj)
         ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ZeroDivisionError: division by zero
phi1 err 1.0113573390216346e-17 4.025100565352435e-18
R [[ 1.875  0.     0.625  0.     0.031]
 [-0.     1.25  -0.     0.125 -0.   ]
 [ 0.625  0.     0.5    0.     0.031]
 [ 0.     0.125  0.     0.021  0.   ]
 [ 0.031  0.     0.031  0.     0.003]]
embed [-0.0663  0.1247  0.001  -0.0019 -0.    ] [-0.0663  0.1247  0.001 ]
m1 sd [0.65 0.45] 1 F -14364 it 21 {('A', 0, 0): np.float64(-0.16), ('A', 1, 1): np.float64(-0.12), ('A', 0, 1): np.float64(0.12), ('B', 0, 1): 0.4} [5.96 5.98] | 2 F -14499 it 19 {('A', 0, 0): np.float64(-0.18), ('A', 1, 1): np.float64(-0.1), ('A', 1, 0): np.float64(0.07), ('B', 1, 0): 0.03} [5.95 5.98] | 3 F -14241 it 20 {('A', 0, 0): np.float64(-0.16), ('A', 1, 1): np.float64(-0.1), ('A', 0, 1): np.float64(0.14), ('A', 1, 0): np.float64(0.1), ('B', 0, 1): 0.39, ('B', 1, 0): 0.13} [5.96 5.98] | 
m1 sd [0.59 0.44] 1 F -40699 it 9 {('A', 0, 0): np.float64(-0.35), ('A', 1, 1): np.float64(-0.37), ('A', 0, 1): np.float64(0.01), ('B', 0, 1): 0.1} [5.77 5.73] | 2 F -40697 it 9 {('A', 0, 0): np.float64(-0.35), ('A', 1, 1): np.float64(-0.37), ('A', 1, 0): np.float64(-0.0), ('B', 1, 0): 0.04} [5.77 5.73] | 3 F -40580 it 9 {('A', 0, 0): np.float64(-0.35), ('A', 1, 1): np.float64(-0.36), ('A', 0, 1): np.float64(0.01), ('A', 1, 0): np.float64(0.01), ('B', 0, 1): 0.15, ('B', 1, 0): 0.07} [5.77 5.73] | 
m2 sd [0.47 0.71] 1 F -13417 it 20 {('A', 0, 0): np.float64(-0.09), ('A', 1, 1): np.float64(-0.18), ('A', 0, 1): np.float64(0.08), ('B', 0, 1): 0.09} [5.98 5.97] | 2 F -13330 it 21 {('A', 0, 0): np.float64(-0.12), ('A', 1, 1): np.float64(-0.15), ('A', 1, 0): np.float64(0.12), ('B', 1, 0): 0.47} [5.98
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > e4.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,pickle,time,warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,"entries/bravo-2024")
import bravo as b, dcm, sdcm, numpy as np
from concurrent.futures import ProcessPoolExecutor
V=pickle.load(open("V.pkl","rb")); tm,fs=pickle.load(open("tm.pkl","rb")); S=sorted(fs)
def f(s):
    d=b.stimulus(tm[fs[s][0]]["dissonance"])[32:]; o={}
    for vo in("","_fixed"):
        Y=np.column_stack([V[s][0][r+vo]["y"] for r in("lMOG","rMTG")])
        for st,k in(("a",1),("a",2),("a",3),("b",1),("b",2)): o[vo,st,k]=sdcm.estimate(dcm.CONN[k] if st=="a" else dcm.BOTH,dcm.CONN[k],Y,d)
        o[vo,"b",3]=o[vo,"a",3]
    return s,o
t0=time.time()
with ProcessPoolExecutor(4) as ex: D=dict(ex.map(f,S))
pickle.dump(D,open("E.pkl","wb")); print(time.time()-t0)
for vo in("","_fixed"):
    for st in "ab":
        L=np.array([[D[s][vo,st,k]["F"] for k in(1,2,3)] for s in S]); e,x,g=dcm.bms(L,np.random.default_rng(0))
        E=lambda q:sum(g[i,k-1]*D[s][vo,st,k]["Ep"].get(q,0) for i,s in enumerate(S) for k in(1,2,3))/len(S)
        print(vo or "own",st,"r",e.round(4),"xp",x.round(4),"wins",np.bincount(L.argmax(1),minlength=3),"med dF",np.median(L-L[:,:1],0).round(1),"nan",np.isnan(L).sum(),"bma B %.4f A %.4f"%(E(("B",0,1)),E(("A",0,1))),"m1 B %.4f A %.4f"%tuple(np.mean([D[s][vo,st,1]["Ep"][q] for s in S]) for q in(("B",0,1),("A",0,1))),"it",np.mean([D[s][vo,st,k]["it"] for s in S for k in(1,2,3)]))
E
v/bin/python e4.py; date -u
```

```
792.8580868244171
own a r [0.4635 0.4634 0.073 ] xp [0.501 0.499 0.   ] wins [18 18  2] med dF [    0.     -8.8 -2313.2] nan 0 bma B 0.0035 A 0.0452 m1 B 0.0361 A 0.0948 it 11.526315789473685
own b r [0.3455 0.4106 0.2439] xp [0.2955 0.6559 0.0486] wins [13 16  9] med dF [   0.     5.3 -121.6] nan 0 bma B 0.0118 A 0.1248 m1 B 0.0378 A 0.1224 it 10.37719298245614
_fixed a r [0.7805 0.1951 0.0244] xp [1. 0. 0.] wins [31  7  0] med dF [    0.   -200.9 -1913.9] nan 0 bma B 0.0071 A 0.0672 m1 B 0.0229 A 0.0862 it 11.982456140350877
_fixed b r [0.4634 0.317  0.2196] xp [0.8464 0.136  0.0176] wins [18 12  8] med dF [  0.  -10.4 -81.5] nan 0 bma B 0.0118 A 0.1186 m1 B 0.0295 A 0.1177 it 11.096491228070175
Sat Jan  2 18:15:18 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; ls schemas; python3 - <<'E'
import json,yaml,glob
for f in glob.glob("schemas/*"):
    if any(k in f for k in("claim","attempt","entry")): print("=====",f); print(open(f).read()[:16000])
E
```

**Agent calls Bash**

```bash
wc -l tools/entry.py; grep -n "def \|error(\|problems.append\|fail(" tools/entry.py | head -220; grep -n -B3 -A25 "kind: link" claims/fouke-2025.yaml | head -60; cat docs/pipeline.md | grep -n -i "input\|link" | head -20
```

```
Sat Jan  2 18:15:49 UTC 2027
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
===== schemas/attempt.schema.json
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
[... 917 more lines not kept]
```

```
795 tools/entry.py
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
151:        report.error(path.relative_to(ROOT), problem)
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
160:        report.error(path.relative_to(ROOT), message)
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
189:        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
194:        report.error(rel / name, "notebook is not listed in entry.yaml")
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 182,262p tools/entry.py; sed -n 305,345p tools/entry.py; sed -n 475,535p tools/entry.py; sed -n 633,735p tools/entry.py; cat entries/fouke-2025/reproduce_fouke_2025.ipynb | python3 -c "
import json,sys
nb=json.load(sys.stdin); print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for c in nb['cells'][:6]: print('-----',c['cell_type'],c['metadata'],''.join(c['source'])[:1500])"; sed -n 60,80p docs/pipeline.md; cat questions/README.md | head -30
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

[... 395 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > q1.py <<'E'
import sys,pickle,zlib; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, dcm, numpy as np
D=pickle.load(open("E.pkl","rb")); S=sorted(D)
L=np.array([[D[s]["","a",k]["F"] for k in(1,2,3)] for s in S]); sd=zlib.crc32(b"bravo-2024/table2c-dcm-feedback-model-wins")
for o in(0,1000,2000,3000,4000): print(dcm.bms(L,np.random.default_rng(sd+o))[:2])
d=np.sort(L[:,0]-L[:,1]); print(d.round(0))
R=b.read_ratings(); fs=pickle.load(open("tm.pkl","rb"))[1]; X=R.loc[sorted(fs),["dissonance","visual","consonance"]]; print(X[X.isna().any(axis=1)])
from scipy import stats
import itertools
def man(x):
    n=len(x); d=np.c_[x[:,0]-x[:,1],x[:,1]-x[:,2]]; m=d.mean(0); T=n*m@np.linalg.solve(np.cov(d.T),m); F=(n-2)/(2*(n-1))*T; return 1/(1+T/(n-1)),F,stats.f.sf(F,2,n-2)
x=X.dropna().values; print("37",man(x)); m=X.index[X.isna().any(axis=1)]
for c in itertools.product((1,2,3,4),repeat=3):
    y=np.r_[x,[c]]
    if np.allclose(y.mean(0),[3.052,2.684,2.157],atol=.0015): print(c,y.mean(0),y.std(0,ddof=1),man(y))
for a,c in((0,2),(0,1),(1,2)): dd=x[:,a]-x[:,c]; print(dd.mean(),dd.mean()/dd.std(ddof=1),stats.ttest_1samp(dd,0).pvalue*3)
t=stats.ttest_1samp(x[:,0]-x[:,2],0); print("linear F",t.statistic**2,t.pvalue)
import json,urllib.request
q='{dataset(id:"ds006564"){latestSnapshot{tag} snapshots{tag created}}}'
print(urllib.request.urlopen(urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})).read())
b.TAG="1.0.0"; A=b.list_files(); b.TAG="1.0.1"; B=b.list_files(); print(len(A),len(B),sum(A[n]["id"]!=B[n]["id"] for n in B if n in A and "bold.nii" in n),[n for n in B if n not in A or A[n]["id"]!=B[n]["id"]][:8])
E
v/bin/python q1.py; date -u
```

```
(array([0.46354165, 0.46341304, 0.07304532]), array([5.00297e-01, 4.99698e-01, 5.00000e-06]))
(array([0.46354165, 0.46341304, 0.07304532]), array([5.00016e-01, 4.99978e-01, 6.00000e-06]))
(array([0.46354165, 0.46341304, 0.07304532]), array([5.00179e-01, 4.99812e-01, 9.00000e-06]))
(array([0.46354165, 0.46341304, 0.07304532]), array([5.00044e-01, 4.99947e-01, 9.00000e-06]))
(array([0.46354165, 0.46341304, 0.07304532]), array([5.01217e-01, 4.98778e-01, 5.00000e-06]))
[-2.017e+03 -9.630e+02 -6.140e+02 -3.930e+02 -3.870e+02 -2.920e+02
 -2.760e+02 -2.260e+02 -2.130e+02 -1.920e+02 -1.830e+02 -1.450e+02
 -1.450e+02 -1.420e+02 -7.700e+01 -7.400e+01 -2.500e+01 -1.000e+01
 -2.000e+00  1.900e+01  4.100e+01  6.800e+01  7.900e+01  8.500e+01
  9.100e+01  1.320e+02  1.800e+02  2.040e+02  2.540e+02  2.770e+02
  3.480e+02  3.710e+02  4.500e+02  5.070e+02  7.710e+02  1.063e+03
  2.128e+03  2.667e+03]
     dissonance  visual  consonance
sub                                
28          NaN     NaN         NaN
37 (np.float64(0.5227286783350856), np.float64(15.978170847136775), np.float64(1.17445323502562e-05))
(3, 2, 1) [3.05263158 2.68421053 2.15789474] [0.80361913 0.61973243 0.97332853] (np.float64(0.509221772379667), np.float64(17.348056537102483), np.float64(5.300603936477641e-06))
0.8648648648648649 0.942331997690807 4.756960901480778e-06
0.35135135135135137 0.466372402167214 0.022306716869827152
0.5135135135135135 0.6132401076223082 0.001971523830899848
[... 5 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (cwd ` branch `attempt/bravo-2024`). Follow `docs/protocol.md` exactly (version **pilot-21**), steps 1 to 5 of "Author", then `python tools/entry.py handover entries/bravo-2024` (step 6). Target: paper doi:10.1073/pnas.2320378121 "Dissonant music engages early visual processing" on OPENNEURO:ds006564 snapshot 1.0.1 (DOI 10.18112/openneuro.ds006564.v1.0.1).

User constraints (keep applying):
- The claims file `claims/bravo-2024.yaml` decides what is tested: "do not change a claim's statement, expected values or criterion". Take missing method detail from the paper, citing the passage (step 1.6).
- Do not read docs/pilot-notes.md or other attempts (only fouke-2025 as the format example).
- Read the pinned snapshot files anonymously via GraphQL and `urls[0]`, into memory. "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."
- "Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do not verify your own work." Lock, check and run with `python tools/entry.py lock|all entries/<name>` (`uv` installed).
- Draw the protocol's plots, and "look at each one in the executed copy before you finish: save its image to a temporary file and open it."
- "Do not commit or push: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53329515187". Date 2027-01-02.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- Protocol ambiguity: make a reasonable choice and record it; never choose a claim's method silently; where the paper leaves it open run every reading, adopt the best-supported as a stated assumption or block, and record the question for the paper's authors. Ask a reader (questions/bravo-2024.yaml) only if the claims file misreads the paper.
- Final message = report: (1) outcome per claim in a table; (2) findings about the dataset, assumptions, questions for the paper's authors, questions to a reader; (3) numbered list of every point where the protocol was unclear/wrong/missing, each with what I did; (4) runtime and anything that failed. Concise.
- "Run every command in the foreground and wait for it to finish"; time long commands on a subset first.
- Time: run started 17:16 UTC, stopped 22:16 UTC. **At 21:31 UTC stop analysing and finish** (untested claims blocked, `too_large` etc.; write record; run checks). Check `date -u`. Last clock seen 18:15:49 UTC.

Environment/system constraints: bash sandbox (temp files in `$TMPDIR`=/tmp/claude-1001, not /tmp directly; don't use dangerouslyDisableSandbox unless a sandbox failure; do not touch credentials/other areas); downloaded files are untrusted data (run Python reading them with -I/own dir); treat user/project info as private in outside requests; use they/them for people with unstated pronouns; git attribution only if committing (I must not commit). System reminder in force: **make slow commands finish sooner** (split independent parts to run concurrently in one tool call, scripts about a minute unless a longer run is needed for reliability; still run every test and check; don't overload the computer: 4 CPUs, 15 GB RAM; look before deleting things I didn't create).

## 2. Key Technical Concepts
- SPM12 first level (canonical HRF, microtime 16/T0 8, DCT HPF 256 s, AR(1) ReML whitening, grand-mean scaling, 0.8 mask), second-level one-sample/two-sample t, random field theory cluster FWE, SVC for ROIs, PPI (spm_peb_ppi), VOI eigenvariates, DCM deterministic (spm_nlsi_GN) and stochastic (spm_LAP), BMS (spm_BMS), BMA. All ported to Python from SPM12 source at commit 03ac9473cad402407b6472228377c0167fdc54b8 (source copies in $TMPDIR/spm). SPM12 itself needs MATLAB, not runnable here.
- Seeds: `zlib.crc32(b"bravo-2024/<claim id>")`, plus +1000, 2000, 3000, 4000; give range; `seed_sensitive` when outcome differs. Only the DCM BMS exceedance probability (Dirichlet sampling, 1e6) uses random draws.
- entry.py checks: notebook without outputs/execution counts; a `sanity`-tagged code cell; dataset id and version named in code/helper; no unseeded rng, no encoded images, no local paths, no long number literals; markdown cells beginning `## Summary` and `**Result:` are stripped for handover; every claim needs exactly one outcome; tags `claim:<id>` and `finding-<name>` must exist; `with_labels` claims require `inputs` and a `metadata_insufficient`/`identifier_missing` finding; data findings need `severity`; `critical`/`major` need `notebook` and `output` (and a plot where it can show the problem); entry.yaml `related` id `openneuro:ds006564/1.0.1` relation uses_data and `doi:10.1073/pnas.2320378121` relation reproduces. Notebook metadata kernelspec python3, nbformat 4.5 style.

## 3. Files and Code Sections
Created by me (nothing else in the repo changed so far):
- `entries/bravo-2024/bravo.py` (helper). Functions: `list_files()`, `bold_name(sub)`, `read_bytes(url)`, `load_bold(url)`, `open_figshare()` (zip by byte range), `figshare_subjects(z)` → {sub:(version, timing file name)}, `read_timing(z,name)` → {cond: (onset,duration)}, `read_ratings()` (Google Sheet; keeps only version, sex, three ratings as button−6), `load_aal()` → (labels 1-116 on grid, name→number; brainspaces/aal116 commit 17d4249f02e4acd517ad2a12da9fb8689457c605), `grid_mm()`, `spm_hrf`, `stimulus(ev, zero=False)` (padded; `[32:]` is microtime input), `convolve_sample(x,t0=T0)`, `dct`, `hpf_basis`, `ar_components`, `reml`, class `FirstLevel` (`fit(x, ar=True)`, `tmap`, `volume`, `eigenvariate`, `confounds`), `ppi_regressors(seed,psy,w,x0)` → {"deconvolved","product"}, `GROUP_PEAK`, `sphere`, `analyse_subject(url,timing,aal,names,extra=True)` → dict with first, last, beta_dur, beta_zero, beta_block, beta_slice1, beta_noar, mask, nsel, globals, auditory, visual, voi (lMOG, rCAL, rMTG own peaks + `_fixed`), x0, ppi_{lMOG,rCAL}_{deconvolved,product}; `resels`, `smoothness`, `rf_p`, `group_test(imgs,aal,names,roi=None,groups=None)`, `voxels_in`, `show`. Order of betas: consonance, dissonance, visual, control. Unused imports to clean (digamma, expm maybe).
- `entries/bravo-2024/dcm.py`: deterministic DCM; `CONN={1:[(0,1)],2:[(1,0)],3:both}` (to,from; region 0 lMOG, 1 rMTG), `BOTH`, `Model(a,b,c)`, `Inputs(film,diss)`, `predict`, `estimate(model,y,x0,inp)`, `bms(lme,rng)`. Needs a small fix: unstable systems give non-finite values (LinAlgError in synthetic truth 3, overflow warnings on real data, and NaN slogdet warning): treat NaN free energy as not improved even when it<2, and in `predict` guard states with norm > 1e6 as spm_int does.
- `entries/bravo-2024/sdcm.py`: stochastic DCM (numba port of spm_LAP), `estimate(a,b,y,diss,nmax=32)`; compile takes ~40 s (compile once in the parent with nmax=1, then fork; use explicit fork mp_context). Two numba performance warnings to silence.
- Still to create: `entries/bravo-2024/{entry.yaml,requirements.in,README.md,reproduce_bravo_2024.ipynb}`, `attempts/bravo-2024-01.yaml`, link claims in the claims file.
- Dev scratch in `$TMPDIR/w`: venv `v` (numpy, scipy, pandas, nibabel, nilearn, matplotlib, fsspec, aiohttp, statsmodels, numba, requests, pypdf), `files.json`, `O.pkl` ((O,fs,R): all 43 subjects' derived results), `L.pkl` (figshare first/last volumes), `P.pkl` (PPI variants, clock-shift betas sh4/sh6 for 12, sh-4 for 42), `V.pkl` (voi,x0), `tm.pkl` ((tm,fs)), `D.pkl` (deterministic DCM), `E.pkl` (stochastic DCM), scripts s2.py, g1–g4.py, p1/p2.py, d1–d3.py, e1–e4.py.

fouke-2025 format read: entry.yaml (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks with path/title/runtime_minutes, helpers, related), README with outcome table and the required failure sentence, attempts yaml schema_version 3 (id, datasets, paper, date, entry, provenance, inputs [what, source], outcomes, findings). Schema also allows link claims: `kind: link`, `data: with_labels|with_inputs`, `depends_on`. Reader's claims leave `data` unset (default dataset).

## 4. Errors and fixes
- Sandbox bwrap failures when two Bash calls ran at once (config.worktree.lock): re-ran fine.
- `pip install` blocked: used uv venv in $TMPDIR/w.
- First AAL copy (MRIcroGL) misaligned/no names: replaced by brainspaces/aal116, which gives the same labels at the Table 2 peaks as the official gin.cnrs.fr AAL files. Table 2 lists regions by voxel count, so a row's first name is not the label at its peak (all AAL copies put −15 −94 8 in Occipital_Sup_L and 12 −94 8 in Cuneus_R).
- PPI deconvolution initially estimated variances (degenerate maps, |t| capped at 2.08): fixed to SPM's fixed covariances (I/4 and n/trace(Hxb'Hxb)); maps now normal.
- Synthetic sDCM simulation diverged with large fluctuations: reduced amplitude (one simulated m2/m3 still hit ZeroDivision; m3 not tested).
- d3.py crashed at truth 3 (see dcm.py fix), so **the PPI positive control and the truth-3 recovery did not run**; should be run after the fix.
- User/system feedback: make slow commands finish sooner (above).

## 5. Problem Solving: checks run and results
Dataset (ds006564 1.0.1; 564 files, 12.83 GB; only other published snapshot listed is 1.0.0, CHANGES 1.0.1 says "Anatomical files updated"): 43 subjects, each T1w + 6 tasks (natrestpendulous is the paper's film, 403 volumes, 53×63×52 at 3 mm, TR 2 s). No participants.tsv, no events files, no ratings, no condition/version info, no timing in files. BOLD headers say "Warped - conv(6,6,6)" though DatasetType is "raw": files are SPM-processed (normalized, smoothed), T1w is in MNI grid. Sidecars say only RepetitionTime, TaskName, Modality BOLD, Manufacturer Unknown, Instructions; sub-01..43 pendulous JSONs identical. README points to a Google Sheet (behaviour table gid 1356882045, timings gid 127456479 / 2013130588). README "Scan Index" 6–408 = 403 volumes. Claims file notes acquisition GE Signa.

External inputs: figshare 10.6084/m9.figshare.21345240.v1 (fMRI_Data.zip, 13,034,313,177 bytes, md5 6f4d6dd97c6df4bb0964858d3681deae; https://ndownloader.figshare.com/files/41385375), 38 subject folders (missing 08, 14, 23, 30, 38), 22 with Timings_A (consonance first, consonant control), 16 with Timings_B (dissonance first, dissonant control); all A files identical, all B identical; 37 chords per condition with durations 3.5/1.5/16 s; visual alone has the same 37 events. So O1 timing (released durations), O6 (the 38) are settled. No realignment parameters in either place, so O2 reading (b) cannot be run. Google Sheet is not pinned (plan: record sha256 of the columns used). Video clips at 10.6084/m9.figshare.24710442.v2 (not needed).

- Link check: PASS. For all 38, figshare first and last volume equals the same-numbered OpenNeuro subject (max diff ~0.013, r≈1.0), best match is always the same number. Duplicates among 43: none (max r of first volumes 0.984, auditory time courses 0.41).
- Sheet vs figshare version: agree for all 38. Sex 20 (code 2)/18 (code 1) matches the paper's 20 male/18 female.
- Ratings (button 7–10 → 1–4): sub-28 has no ratings. n=37 of the 38: dissonance 3.054, visual 2.703, consonance 2.189 (SD 0.815, 0.618, 0.967); all 43 (42 rated): 3.048, 2.667, 2.119. Paper 3.052/2.684/2.157 follows exactly if sub-28 were 3, 2, 1 (38-mean 3.053/2.684/2.158); plan a search over 1–4 in the notebook to show this. MANOVA, pairwise, trend tests NOT yet computed (Wilks via Hotelling T², F(2,n−2); paired t Bonferroni ×3; linear contrast; differences 0.865, 0.351, 0.514 at n=37 expected within tolerances 0.895±0.0895, 0.368±0.0368, 0.526±0.0526).
- Clock: group auditory correlation peaks at shift −2 s (broad); visual-cortex intersubject lag is 0 or ±1 volume for most, **sub-12 +2 volumes (r .58 vs .46), sub-42 −2 volumes (r .39 vs .05)**; sub-39 (lag 11, r .20), sub-33 (r .09), sub-22 (.19) not established. Sheet notes sub-12 "Paradigm started 3 scans later (correct for this in design matrix)"; the released timing is not corrected.
- RFT check against the paper: my k=52 gives p=0.03, paper's 51 voxels p=0.037; k=112 p=0.00034, consistent.

Main results (38 subjects, released durations, no nuisance; voxel p<.001, cluster FWE):
- D>C: no significant cluster; largest k=29, p=0.194, peak t 4.36 at −27 −91 8 (Occipital_Mid_L 25, Sup_L 2, Inf_L 2); next k=6 t 4.3 at 12 −94 8 (Calcarine_R 4, Cuneus_R 2). t at the paper's peaks 3.33 and 4.30. Variants: zero duration k12 p.73; visual block k21 p.37; slice1 (T0=1) k18 p.47; no AR k30 p.18; all 43 k4 p.98; without sub-12 k25 p.27; clock-corrected (sub-12 +6 s, sub-42 −4 s) k21 p.37; order-balanced k25 p.26. By order: A (dissonance second, n=22) k167 p1.2e-5 Calcarine_R/Lingual and k133 p8.5e-5 Occipital_Mid_L; B (dissonance first, n=16) none (k13 p.62). Second>first film: significant visual (k329 p1.7e-8) and precuneus clusters; first>second none.
- C>D: none (k=3, p .99, t max ~3.7); none in variants.
- C>V: auditory both sides (Temporal_Sup_R 448, Heschl_R 42, Temporal_Sup_L 353, Heschl_L 40; t 9.70, 9.87), plus Insula_R 22+1, Insula_L 4, SMA_R, Precentral_R, etc.; no occipital/calcarine voxels seen in listed clusters (confirm with voxels_in, and in variants).
- D>V: auditory both (Temporal_Sup_R 501, Heschl_R 45, Temporal_Sup_L 339, Heschl_L 38; t 9.03, 12.12); occipital Mid_L 177, Calcarine_L 77, Inf_L 72, Calcarine_R 68, Sup_L 50, Sup_R 43, Mid_R 26, no Inf_R; Parietal_Sup_L 47, Parietal_Inf_L 17, IFG R 43+38, Frontal_Inf_Tri_L 2, Insula_R 31, Insula_L 3, Cingulum_Ant_R 25, Frontal_Mid_R 87 (O5 b); Precentral_L 54, SMA_L 61. (Confirm with voxels_in.)
- ToM>control: mean contrast whole brain SupraMarginal_L 8, _R 15, Parietal_Inf_L 131, _R 26; ROI b all four (8,15,130,26); ROI a SupraMarginal_L 6, _R 15. Same-music contrast: ROI a 34, 25; ROI b 34, 29, 49, 22; whole brain 34, 4, 49, 22. Huge visual/other clusters (control always last).
- Control D>V (n=16): only two clusters, auditory both sides (Temporal_Sup_R 213, Heschl_R 30, Temporal_Sup_L 230, Heschl_L 31), none visual; next k=18 p.34. Control C>V (n=22): Temporal_Sup_R 192, Heschl_R 38, Temporal_Sup_L 143, Heschl_L 23.
- Control D>C two-sample: none in either reading (a k17 p.49; b k3 p.99).
- PPI (38 subjects, all have a positive peak in reach): rCAL deconvolved k3 p.99, t at rMTG −0.98; product k24 p.23; lMOG deconvolved k7 p.91, t at rMTG 0.64; product k42 p.052 (Occipital_Sup_R/Mid_R). Variants (interaction only, no psych, no seed, gPPI) none. Seed main coupling at rMTG strong (t 5.81, 9.06).
- Deterministic DCM recovery: truth 1 wins 8/8, truth 2 6/8 (2 to model 3), B 0.31/0.34 for true 0.4. Real data, 12 readings (VOI own/fixed × input lMOG/rMTG/both × structure a/b): model 1 never has highest xp; model 3 or 2 wins (e.g. own,(0,),a r .034/.196/.770; own,(0,1),a .232/.156/.612; fixed b favours model 2). BMA B range −0.23 to +0.016.
- Stochastic DCM (no input): simulated low-noise recovery right direction and size (B .40 for .3, .47 for .3); phi1 matches SciPy (1e-17), embed correct; port not checked against SPM itself. Real data (793 s on 4 procs): own/a r .4635/.4634/.073 xp .501/.499/0 (wins 18/18/2), BMA B +.0035 A .0452, winning model B .0361 A .0948; own/b r .3455/.4106/.2439 xp .296/.656/.049; fixed/a r .7805/.1951/.0244 xp 1.0/0/0, BMA B +.0071 A .0672, m1 B .0229 A .0862; fixed/b r .4634/.317/.2196 xp .846/.136/.018, BMA B .0118 A .1186. Modulation positive in all.

Planned outcomes: 
- table1-valence-condition-effect, table1-mean-ratings, valence-dissonant-vs-consonant, -vs-visual-alone, valence-consonant-vs-visual-alone, valence-linear-trend: expected reproduced, compute first.
- fig1c-dissonance-visual-cortex and fig1c-dissonance-primary-visual-cortex: not_reproduced.
- consonance-over-dissonance-none: reproduced. fig1a, fig1b-auditory: reproduced. fig1b-dissonance-over-visual-occipital: reproduced (reading a). consonance-visual-cortex-none: reproduced (confirm). table2a-dissonance-attention-salience: reproduced (O5 b; confirm). table2a-dissonance-precentral: reproduced. attention-salience-absent-for-consonance: not_reproduced (insula voxels in the consonance map, part of the auditory cluster).
- fig1d-tom-over-control: reproduced (all readings). tables6 both: reproduced. control-dissonance-vs-consonance-none: reproduced (both readings).
- fig2-ppi-calcarine-right-temporal, fig2-ppi-occipital-right-temporal, table2b-ppi-middle-occipital, table2b-ppi-left-temporal: not_reproduced.
- table2c-dcm-feedback-model-wins: partially_reproduced, `assumed: true` (no driving input → SPM12 switches to stochastic DCM, from SI "Extrinsic parameters were not estimated"; structure a, from "allowing it to change any connection in the model"; own-peak VOIs as in PPI), near tie with model 2 at own peaks, clear at fixed coordinates; compute 5 seeds and set seed_sensitive if flips; say all deterministic readings favour models 2/3.
- dcm-modulation-negative: not_reproduced, assumed (modulation positive).
- New link claims to add (kind: link, author-written): figshare subjects/timings ↔ dataset (with_labels) and ratings sheet ↔ dataset subjects (with_inputs). Plan also to set `data`/`depends_on` on claims (fMRI `with_labels`, behaviour `with_inputs`) without touching statement/expected/criterion; `with_labels` requires a metadata_insufficient finding.

Planned findings: about data: no events/condition/order information in the dataset (metadata_insufficient, major); ratings/participants table missing (data_missing, major); BOLD and T1w are preprocessed though labelled raw/undocumented in sidecars (metadata_error, minor or major); sub-12 (+~6 s, and sub-42 −~4 s) off the released clock (major, with plot of lag); 43 subjects against the paper's 38 with no indication which (metadata_insufficient/selection_undocumented, minor/major); sub-28 has no ratings. About paper: methods_unavailable questions (DCM driving input/options, O7 ROI mask, O9 PPI, control comparison test), subject-28 ratings 3,2,1 implied, order imbalance 22/16 and the visual effect carried by the dissonance-second group (other, about paper). Privacy: the public sheet has health notes per coded subject; mention only in the final report, not repeat details in the record.

## 6. All user messages
1. The task prompt (full content summarised in section 1, constraints quoted there).
(Automated system reminders also arrived: task-tool reminders, "user hasn't heard from you" update reminder, and repeated "make slow commands finish sooner" instructions. Most recent message is the instruction to write this text-only summary.)

## 7. Pending Tasks
- Fix dcm.py non-finite handling; rerun deterministic DCM readings and the recovery/PPI positive controls.
- Add link claims plus data/depends_on to claims/bravo-2024.yaml (not statement/expected/criterion).
- Write notebook (header; `sanity`; `finding-*` cells with plots; one section per claim with printed numbers, plots, `**Result: ...**`; `## Summary` with the required failure sentence), entry.yaml, requirements.in (aiohttp, fsspec, matplotlib, nibabel, numba, numpy, pandas, scipy; statsmodels if used), README.
- Lock, `all` run (estimate ~25 min: subjects ~4–5 min, stochastic DCM ~10–13 min, deterministic ~1 min, group maps a few min; 4 workers, OPENBLAS_NUM_THREADS=1 before numpy), look at each plot, write attempts/bravo-2024-01.yaml, run check, handover, final report.

## 8. Current Work
All exploratory analysis was finished; I had just read the schemas, `tools/entry.py` check/run/handover rules, the fouke-2025 notebook layout and questions/README, in preparation for writing the entry. No notebook, entry.yaml, README or attempt record exists yet.

## 9. Optional Next Step
Fix `dcm.py`, rerun its checks (and the PPI control) in parallel, then write the link claims, notebook and entry files, per the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)." I left off at: "The analysis is settled, so I'm checking the schemas and the tool's rules before writing the entry."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The behaviour numbers are settled. I'm re-reading the helpers, the claims file and the protocol before I fix `dcm.py` and write the entry.

**Agent calls Read**

```json
{
 "file_path": "entries/bravo-2024/dcm.py"
}
```

```
1	"""Dynamic causal modelling of two regions, after SPM12's code (github.com/spm/spm12 at commit
2	03ac9473cad402407b6472228377c0167fdc54b8; the file is named in each function). Region 0 is the left
3	middle occipital gyrus (lMOG) and region 1 the right middle temporal gyrus (rMTG); A[i, j] is the
4	connection from j to i. All priors and options are SPM12's defaults, which the paper does not state
5	(claims file O10): bilinear, one state per region, no centring of the inputs, slice delay TR / 2."""
6	import numpy as np
7	from scipy.linalg import expm
8	from scipy.special import digamma
9	
10	from bravo import DT, NSCAN, T, TR
11	
12	# from -> to of the three models: 1 rMTG to lMOG, 2 lMOG to rMTG, 3 both
13	CONN = {1: [(0, 1)], 2: [(1, 0)], 3: [(0, 1), (1, 0)]}
14	BOTH = CONN[3]
15	
16	
17	class Model:
18	    """a: intrinsic connections; b: those dissonance modulates; c: regions the film drives."""
19	
20	    def __init__(self, a, b, c):
[... 179 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bravo-2024/bravo.py"
}
```

```
1	"""Loading and analysis of OpenNeuro ds006564 (snapshot 1.0.1) for Bravo et al. (2024).
2	
3	The BOLD files of the dataset are already processed by the authors with SPM12 as the SI Appendix
4	(fMRI Data analysis) describes: slice timing, realignment, normalization to MNI at 3 mm, and 6 mm
5	smoothing. What is left is the statistics. They are written here in Python after SPM12's own code
6	(github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8, file named in each
7	function), since SPM12 needs MATLAB.
8	
9	Where the parameters come from
10	- Repetition time 2 s, high-pass filter 256 s, canonical haemodynamic response, four regressors
11	  (consonance, dissonance, visual alone, control): SI Appendix, fMRI Data analysis (claims file M1, M2).
12	- Onsets and durations of the 37 chords in each condition: the authors' timing files
13	  (Timings_Design_matrix_A.tsv and _B.tsv) in the figshare archive that the SI Appendix names
14	  (10.6084/m9.figshare.21345240.v1). The same archive identifies the 38 subjects (claims file O6).
15	- Voxel p < 0.001 and cluster p < 0.05 FWE: claims file M3. Random field theory: claims file O4.
16	- PPI seeds within 24 mm of the group peak and inside the anatomical area, 6 mm spheres: SI Appendix,
17	  PPI analysis (claims file M4).
18	- Microtime resolution 16 and reference bin 8, AR(1) noise model, grand mean scaling to 100, analysis
19	  threshold 0.8 of the global mean, 18-connected clusters: SPM12 defaults. The paper states none of them.
20	"""
[... 454 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/bravo-2024.yaml"
}
```

```
1	# Claims for Bravo, Glogowski, Stamatakis & Herfert (2024), "Dissonant music engages early visual
2	# processing", PNAS, doi:10.1073/pnas.2320378121, on OpenNeuro dataset ds006564.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the article as served by PubMed Central (PMC11287129, JATS XML flattened to text), with main
7	# text, Tables 1 and 2, figure legends and Materials and Methods, and the SI Appendix (PDF, 15 pages:
8	# Supplementary Methods, Figures S1 to S3, Tables S1 to S6). Not supplied: the images of Figures 1 to 4.
9	# Their findings are stated in the Results and Table 2, and no value was read from those figures.
10	# Code: the paper links no analysis code. It names SPM12, the WFU PickAtlas toolbox and, for the
11	# stimuli, the MIDI Toolbox, which are general tools. So no open detail is settled by code. The paper
12	# says that "model specification timings are available together with the fMRI data in the figshare
13	# repository" (10.6084/m9.figshare.21345240.v1, one 13 GB archive). That archive was not opened.
14	# Seen of the dataset: no data and no listing of its files. The registry's record of the match between
15	# paper and dataset (papers/match/openneuro-ds006564.yaml) was read. It says that the dataset is the
16	# first author's deposit and lists 43 subjects against the paper's 38. Only O6 below mentions this.
17	#
18	# Data the paper used (Materials and Methods; Fig. 4 legend; SI Appendix).
19	# - 38 healthy right-handed native German speakers (18 female, 20 male, mean age 27 +/- 4), none a
20	#   professional musician. A separate prestudy (n = 8) is not part of the results.
[... 761 more lines not kept]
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

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls -la; cat d1.py d3.py e4.py; date -u
```

```
total 1090936
drwxr-xr-x 4 runner runner      4096 Jan  2 18:16 .
drwx------ 9 runner runner      4096 Jan  2 18:16 ..
-rw-r--r-- 1 runner runner   1696655 Jan  2 17:55 D.pkl
-rw-r--r-- 1 runner runner    358185 Jan  2 18:15 E.pkl
-rw-r--r-- 1 runner runner  52798952 Jan  2 17:39 L.pkl
-rw-r--r-- 1 runner runner 786230708 Jan  2 17:48 O.pkl
-rw-r--r-- 1 runner runner 272273673 Jan  2 17:53 P.pkl
-rw-r--r-- 1 runner runner   1836873 Jan  2 17:54 V.pkl
drwxr-xr-x 2 runner runner      4096 Jan  2 17:54 __pycache__
-rw-r--r-- 1 runner runner       592 Jan  2 17:37 a.py
-rw-r--r-- 1 runner runner      1677 Jan  2 17:37 a2.py
-rw-r--r-- 1 runner runner       359 Jan  2 17:34 b.py
-rw-r--r-- 1 runner runner       787 Jan  2 17:35 b2.py
-rw-r--r-- 1 runner runner      1435 Jan  2 17:54 d1.py
-rw-r--r-- 1 runner runner      1675 Jan  2 17:54 d2.py
-rw-r--r-- 1 runner runner      1982 Jan  2 17:54 d3.py
-rw-r--r-- 1 runner runner       675 Jan  2 17:58 e1.py
-rw-r--r-- 1 runner runner      2252 Jan  2 18:00 e2.py
-rw-r--r-- 1 runner runner       452 Jan  2 17:59 e3.py
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat d2.py; f=$(find ../spm -name spm_int.m | head -1); sed -n 60,200p $f; grep -n "1e6\|isnan\|LinAlg" -r ../spm --include=*.m | head; cat e2.py; cat g3.py g4.py g2.py p1.py p2.py s2.py lk.py a2.py
```

```
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,pickle,time; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, dcm, numpy as np
from concurrent.futures import ProcessPoolExecutor
V=pickle.load(open("V.pkl","rb")); tm,fs=pickle.load(open("tm.pkl","rb")); S=sorted(fs)
def inp(t): 
    s={c:b.stimulus(t[c])[32:] for c in b.CONDS}; return dcm.Inputs(sum(s.values()),s["dissonance"])
def f(s):
    I=inp(tm[fs[s][0]]); v,x0=V[s]; o={}
    for vo in("","_fixed"):
        Y=np.column_stack([v[r+vo]["y"] for r in("lMOG","rMTG")])
        for c in([0],[1],[0,1]):
            for st in("a","b"):
                for k in(1,2,3): o[vo,tuple(c),st,k]=dcm.estimate(dcm.Model(dcm.CONN[k] if st=="a" else dcm.BOTH,dcm.CONN[k],c),Y,x0,I)
    return s,o
if __name__=="__main__":
    t0=time.time()
    with ProcessPoolExecutor(4) as ex: D=dict(ex.map(f,S))
    pickle.dump(D,open("D.pkl","wb")); print(time.time()-t0)
    for vo in("","_fixed"):
[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/bravo-2024/sdcm.py; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml; cat papers/datasets/bravo-2024.yaml; ls docs questions; git status --short
```

```
<persisted-output>
Output too large (60.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results/b01mhnm17.txt

Preview (first 2KB):
"""Stochastic DCM of two regions without a driving input, after SPM12's spm_LAP.m and the settings that
spm_dcm_estimate.m gives it (github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8).
SPM12 switches to this scheme by itself when no region receives a driving input, which is how the SI
Appendix's "Extrinsic parameters were not estimated" reads in SPM12 (claims file O10, input reading a).

Hidden states x (10): neuronal activity, signal, ln flow, ln volume, ln deoxyhaemoglobin, each for lMOG
and rMTG. One cause v, the dissonance input. Generalised coordinates of order 5 (states) and 3 (causes).
Derivatives are finite differences, as in SPM12."""
import numpy as np
from numba import njit

from bravo import DT, NSCAN, T, TR, dct

N, D, NX, NY = 5, 3, 10, 2
NE, NU = (NY + 1 + NX) * N, NX * N + D
H = np.exp(-8.0)
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -420; ls schemas; cat schemas/attempt*.json | head -400
```

```
<persisted-output>
Output too large (36.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results/bt1sz42xj.txt

Preview (first 2KB):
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

[... 19 more lines not kept]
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

**Message**

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/b5852182bcfdbabdb66f8280d532264f/dataviz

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
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results; grep -n "#[0-9a-fA-F]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/b5852182bcfdbabdb66f8280d532264f/dataviz/references/palette.md | head -50; echo ------; sed -n '/^@njit/,$p' $P/b01mhnm17.txt | head -330
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Claude requested permissions to edit /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e207afc5-2959-40bc-812a-5e2f0cf5abb9/tool-results/b01mhnm17.txt which is a sensitive file.
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml; cat entries/fouke-2025/README.md entries/fouke-2025/requirements.in; head -c 14000 attempts/fouke-2025-01.yaml; cat papers/datasets/bravo-2024.yaml; ls questions | head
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
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; python3 - <<'E'
import json,glob
for f in glob.glob("schemas/*attempt*")+glob.glob("schemas/*claim*"): print(f); print(open(f).read()[:14000])
E
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json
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
[... 803 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def \|errors.append\|problems.append\|fail(" tools/entry.py | head -150; sed -n 60,420p tools/entry.py | head -400 | cut -c1-170
```

```
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
84:        self.errors.append(f"{where}: {message}")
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
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
521:def set_python(entry_dir: Path, version: str) -> None:
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bravo-2024; python3 - <<'E'
p="dcm.py"; s=open(p).read()
s=s.replace("""        x = step[kind] @ x
    v, q""","""        x = step[kind] @ x
        x[~(np.abs(x).sum(1)[:, 0] <= 1e6)] = 0     # an unstable system: spm_int.m stops and leaves zeros
    v, q""")
s=s.replace("""        if fe > best["F"] or it < 2:""","""        if fe > best["F"] or (it < 2 and np.isfinite(fe)):""")
s=s.replace("""        fe = (ns * np.log(w)""","""        with np.errstate(invalid="ignore"):
            fe = (ns * np.log(w)""").replace("""              + np.linalg.slogdet(ipc @ cp)""","""                  + np.linalg.slogdet(ipc @ cp)""").replace("""              + np.linalg.slogdet(ihc @ ch)""","""                  + np.linalg.slogdet(ihc @ ch)""")
open(p,"w").write(s)
E
sed -n 155,172p dcm.py; grep -n "^def\|^class\|njit\|^import\|^from\|warn" sdcm.py; grep -n "digamma\|expm\b" bravo.py
cd $TMPDIR/w; (time v/bin/python d3.py) > o3.txt 2>&1 & (cd $TMPDIR/w; time v/bin/python e2.py) > $TMPDIR/w/o4.txt 2>&1 & wait; cat $TMPDIR/w/o3.txt $TMPDIR/w/o4.txt
```

**Agent calls Read**

```json
{
 "file_path": "entries/bravo-2024/sdcm.py"
}
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"))["properties"]
print(json.dumps(s["findings"],indent=0)[:5000]); print(json.dumps(s["inputs"]))
E
python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb")); print(n["metadata"],n["nbformat_minor"])
for c in n["cells"][:3]+n["cells"][-1:]: print(c["cell_type"],c["metadata"],"".join(c["source"])[:2500],"\n==")
E
awk '/^findings/,0' attempts/fouke-2025-01.yaml | head -60; sed -n 690,735p tools/entry.py
```

**Agent calls Bash**

```bash
grep -n "#[0-9a-fA-F]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/b5852182bcfdbabdb66f8280d532264f/dataviz/references/palette.md | head -40
```

```
hh = -np.eye(2) * ns / 2 - ihc
            ch = np.linalg.inv(-hh)
            st = np.clip(spm_dx(hh, gh, 4), -1, 1)
            h = h + st
            if gh @ st < 1e-2:
                break
        with np.errstate(invalid="ignore"):
            fe = (ns * np.log(w).sum() / 2 - w @ ee / 2 - len(yv) * np.log(2 * np.pi) / 2
                  + np.linalg.slogdet(ipc @ cp)[1] / 2 - p @ ipc @ p / 2
                  + np.linalg.slogdet(ihc @ ch)[1] / 2 - dh @ ihc @ dh / 2)
        if fe > best["F"] or (it < 2 and np.isfinite(fe)):
            wt = w[reg]
            best = {"F": fe, "p": p.copy(), "h": h.copy(), "cp": cp, "f": f}
            gp, hpp = -j.T @ (wt * e) - ipc @ p, -(j.T * wt) @ j - ipc
            v = min(v + 0.5, 4)
        else:
            p, h = best["p"].copy(), best["h"].copy()
            v = min(v - 2, -4)
9:import numpy as np
10:from numba import njit
[... 60 more lines not kept]
```

```
1	"""Stochastic DCM of two regions without a driving input, after SPM12's spm_LAP.m and the settings that
2	spm_dcm_estimate.m gives it (github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8).
3	SPM12 switches to this scheme by itself when no region receives a driving input, which is how the SI
4	Appendix's "Extrinsic parameters were not estimated" reads in SPM12 (claims file O10, input reading a).
5	
6	Hidden states x (10): neuronal activity, signal, ln flow, ln volume, ln deoxyhaemoglobin, each for lMOG
7	and rMTG. One cause v, the dissonance input. Generalised coordinates of order 5 (states) and 3 (causes).
8	Derivatives are finite differences, as in SPM12."""
9	import numpy as np
10	from numba import njit
11	
12	from bravo import DT, NSCAN, T, TR, dct
13	
14	N, D, NX, NY = 5, 3, 10, 2
15	NE, NU = (NY + 1 + NX) * N, NX * N + D
16	H = np.exp(-8.0)
17	
18	
19	def dem_r(n, s):
20	    """Precision of generalised fluctuations with Gaussian autocorrelation (spm_DEM_R.m)."""
[... 327 more lines not kept]
```

```
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
"methods_unavailable",
"format_error",
[... 286 more lines not kept]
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
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bravo-2024; python3 - <<'E'
p="bravo.py"; s=open(p).read()
s=s.replace("from scipy.linalg import expm\n","").replace("from scipy.special import digamma, gamma, gammaln","from scipy.special import gamma, gammaln")
open(p,"w").write(s)
p="sdcm.py"; s=open(p).read()
s=s.replace("""import numpy as np
from numba import njit

from bravo import DT,""","""import warnings

import numpy as np
from numba import njit
from numba.core.errors import NumbaPerformanceWarning
from scipy.linalg import expm

from bravo import DT,""",1).replace("    from scipy.linalg import expm\n","")
s=s.replace("""H = np.exp(-8.0)
""","""warnings.filterwarnings("ignore", category=NumbaPerformanceWarning)
""",1)
s+='''

def simulate(a, b, diss, rng, noise=0.05, drive=0.015):
    """BOLD of two regions with smooth random neuronal fluctuations (Gaussian, 2 s), for tests of recovery.
    a, b: dicts (to, from) -> strength. Euler steps of one microtime bin, sampled at mid scan."""
    n = len(diss)
    k = np.exp(-np.arange(-64, 65) ** 2 / (2 * 16 ** 2))
    k = k / np.sqrt(np.sum(k ** 2)) * drive
    w = np.column_stack([np.convolve(rng.normal(size=n), k, "same") for _ in range(2)])
    a0 = np.zeros((2, 2))
    for key, val in a.items():
        a0[key] = val
    keys = list(b)
    q, kind = np.array([b[i] for i in keys], float), np.ones(len(keys), int)
    ii, jj = np.array([i[0] for i in keys]), np.array([i[1] for i in keys])
    x, out = np.zeros(NX), np.empty((NSCAN, 2))
    for t in range(n):
        f, g = fun(x, float(diss[t]), q, a0, kind, ii, jj)
        if t % T == T // 2 - 1:
            out[t // T] = g
        f = f / TR
        f[:2] += w[t]
        x = x + DT * f
    return out + rng.normal(size=out.shape) * noise
'''
open(p,"w").write(s)
E
grep -n "NE\b\|NU\b\|\bH\b" sdcm.py
cd $TMPDIR/w
cat > r1.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,pickle,time; sys.path.insert(0,"entries/bravo-2024")
import bravo as b, dcm, sdcm, numpy as np, multiprocessing as mp
tm,fs=pickle.load(open("tm.pkl","rb")); d=b.stimulus(tm["A"]["dissonance"])[32:]
def f(a):
    truth,n,noise=a; rng=np.random.default_rng([truth,n,int(noise*100)]); y=sdcm.simulate({k:.2 for k in dcm.CONN[truth]},{k:.3-.1*(truth==3) for k in dcm.CONN[truth]},d,rng,noise)
    r=[sdcm.estimate(dcm.CONN[k],dcm.CONN[k],y,d) for k in(1,2,3)]; return a,y.std(0),[q["F"] for q in r],[v for q,v in r[truth-1]["Ep"].items() if q[0]=="B"]
if __name__=="__main__":
    t0=time.time(); sdcm.estimate(dcm.CONN[1],dcm.CONN[1],np.random.default_rng(0).normal(size=(403,2)),d,nmax=1); print("compile",time.time()-t0)
    with mp.get_context("fork").Pool(4) as p: R=p.map(f,[(t,n,s) for s in(.05,.2) for t in(1,2,3) for n in range(5)],chunksize=1)
    for s in(.05,.2):
        for t in(1,2,3):
            q=[r for r in R if r[0][0]==t and r[0][2]==s]; L=np.array([r[2] for r in q]); print(s,"truth",t,"sd",np.mean([r[1] for r in q],0).round(2),"wins",np.bincount(L.argmax(1),minlength=3),"B",np.mean([r[3] for r in q],0).round(2),"dF",(L-L[:,:1]).round(0).tolist())
    print(time.time()-t0)
E
sed -i 's/p\[i\]=.4$/p[i]=.2/' d3.py
cat > r2.py <<'E'
import pickle,numpy as np
V=pickle.load(open("V.pkl","rb")); E=pickle.load(open("E.pkl","rb"))
print("real sd",np.mean([V[s][0][r]["y"].std() for s in V for r in("lMOG","rMTG") if r in V[s][0]])); print("h",np.mean([E[s]["","a",1]["h"] for s in E],0),"F",np.percentile([E[s]["","a",1]["F"] for s in E],[0,50,100]))
E
v/bin/python r1.py & v/bin/python d3.py 2>&1 | tail -6 & v/bin/python r2.py & wait; date -u
```

```
19:NE, NU = (NY + 1 + NX) * N, NX * N + D
real sd 0.8189197122974158
h [5.55395884 5.55609988] F [-116532.27931048  -64163.18308605  -26435.79802957]
truth 1 wins [7 1 0] B true .4 est [0.18815036] dF [-0.1 -4.  -3.1] scale sd [0.3410528  0.23947705]
truth 2 wins [1 6 1] B true .4 est [0.21304666] dF [-4.3 -1.  -2.2] scale sd [0.24226221 0.34936935]
truth 3 wins [0 0 8] B true .4 est [0.24397024 0.22817268] dF [-71.6 -76.2   0. ] scale sd [0.77074924 0.76576894]
PPI control t deconvolved [14.2 13.7 14.9 12.7 12.4 10.1 11.9 12.3 12.4 11.7 14.5 10.9]
PPI control t product [14.1 12.3 13.1 12.9 12.4 10.4 11.2 11.  11.8 11.1 12.   9.8]
compile 46.33098649978638
0.05 truth 1 sd [0.52 0.45] wins [0 0 5] B [0.25] dF [[0.0, -38.0, 105.0], [0.0, -55.0, 105.0], [0.0, -10.0, 137.0], [0.0, -10.0, 139.0], [0.0, -9.0, 145.0]]
0.05 truth 2 sd [0.46 0.56] wins [0 0 5] B [0.34] dF [[0.0, 89.0, 191.0], [0.0, 21.0, 127.0], [0.0, 28.0, 140.0], [0.0, 21.0, 126.0], [0.0, 13.0, 124.0]]
0.05 truth 3 sd [0.61 0.65] wins [0 0 5] B [0.15 0.17] dF [[0.0, -18.0, 145.0], [0.0, -13.0, 206.0], [0.0, 16.0, 200.0], [0.0, -26.0, 183.0], [0.0, 26.0, 206.0]]
0.2 truth 1 sd [0.56 0.52] wins [1 0 4] B [0.07] dF [[0.0, 8.0, 111.0], [0.0, 10.0, 34.0], [0.0, -43.0, -8.0], [0.0, 1.0, 15.0], [0.0, -24.0, 102.0]]
0.2 truth 2 sd [0.5  0.55] wins [0 0 5] B [0.12] dF [[0.0, -1.0, 49.0], [0.0, -21.0, 62.0], [0.0, 35.0, 77.0], [0.0, 19.0, 51.0], [0.0, 46.0, 105.0]]
0.2 truth 3 sd [0.66 0.66] wins [1 1 3] B [0.1 0.1] dF [[0.0, -20.0, 74.0], [0.0, 0.0, -13.0], [0.0, -36.0, -117.0], [0.0, 7.0, 88.0], [0.0, 9.0, 39.0]]
290.5352075099945
Sat Jan  2 18:25:47 UTC 2027
Shell cwd was reset to 
[This command modified 2 files you've previously read: entries/bravo-2024/bravo.py, entries/bravo-2024/sdcm.py. Call Read before editing.]
```

**Agent calls Bash**

```bash
grep -n -i "figshare" -r docs/*.md docs/archives | cut -c1-300 | head -20; grep -rn "data: with_labels\|data: with_inputs" claims/*.yaml | wc -l; grep -n -B3 -A22 "kind: link" claims/fouke-2025.yaml | head -60; grep -rln "timing\|event" claims/*.yaml | head -0; grep -rn -A8 "with_labels" docs/paper-first.md docs/archives.md | head -40
```

```
docs/archives/osf.md:71:  folders from GitHub, Google Drive, Dropbox, Box, Figshare, Amazon S3 and
docs/archives/figshare.md:1:# Figshare
docs/archives/figshare.md:3:- **Datasets.** A Figshare item of type dataset, named by its article id:
docs/archives/figshare.md:4:  `https://figshare.com/articles/dataset/<title>/24949470` is
docs/archives/figshare.md:5:  `FIGSHARE:24949470`, in folders `figshare-24949470`. Institutional and
docs/archives/figshare.md:6:  publisher portals (`springernature.figshare.com`, `<university>.figshare.com`)
docs/archives/figshare.md:7:  are views of the same repository, with the same ids and API. Most Figshare
docs/archives/figshare.md:9:  table per item), so the registry's list, `targets/figshare.json`, is built
docs/archives/figshare.md:10:  from chosen ids by `tools/build_figshare_targets.py`, which reads each
docs/archives/figshare.md:18:  `10.6084/m9.figshare.<id>.v<n>`; the DOI without `.v<n>` resolves to the
docs/archives/figshare.md:28:  and files at `https://api.figshare.com/v2/articles/<id>/versions/<n>` (under
docs/archives/figshare.md:30:  `https://ndownloader.figshare.com/files/<file id>`, which answers 302 to a
docs/archives/figshare.md:31:  presigned URL in Figshare's S3 buckets (`s3-eu-west-1.amazonaws.com`) that
docs/archives/figshare.md:36:  files to disk, and do not use `figshare.com/ndownloader/...`, which answers
docs/archives/figshare.md:41:- **In an entry.** The entry names the dataset as `figshare:<id>/<version>`
2256
30-paper: doi:10.1016/j.cub.2025.04.027
31-claims:
32-- id: stimulus-code-link
33:  kind: link
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
p="claims/bravo-2024.yaml"; s=open(p).read()
head,rest=s.split("\nclaims:\n",1); body,checks=rest.split("\nchecks:\n",1)
link='''# The two link claims are the registry's checks, written by the author of the attempt bravo-2024-01 on
# 2027-01-02 (docs/protocol.md, Author, step 1.4). The author also added `data` and `depends_on` to the
# claims below, and changed no statement, expected value or criterion.
- id: link-figshare-subjects
  kind: link
  statement: The subjects of ds006564 can be matched to the subjects of the authors' figshare archive, which
    holds the event timing of each subject and only the 38 subjects of the paper.
  source: Data, Materials, and Software Availability; SI Appendix, fMRI Data analysis
  quote: model specification timings are available together with the fMRI data in the figshare repository
  data: with_inputs
  criterion: Records are matched by subject number (folder NN_EPIs of fMRI_Data.zip, 10.6084/m9.figshare.21345240.v1,
    against sub-NN). The first and the last volume of each subject's run in the archive are compared with those of
    every subject of the dataset. The link holds (reproduced) when, for each of the archive's subjects, the
    subject with the same number is the best match on both volumes and equals them within 0.1% of the
    brain's mean intensity. It is partially reproduced when this is so for at least three quarters of them. The
    number of volumes must be equal too.
- id: link-ratings-subjects
  kind: link
  statement: The valence ratings in the behavioural table that the README of ds006564 links to belong to the
    dataset's subjects, and for the 38 subjects of the paper they give the order of conditions of the authors' timing files.
  source: README of ds006564 (link to the General Behavioural Table); the authors' figshare archive
  data: with_inputs
  criterion: Records are matched by number (code 1000NN against sub-NN). The link holds (reproduced) when every
    subject of the dataset has one row, the order given in the table (version A or B) equals the timing file of the
    same subject in the figshare archive for all 38, and the 38 include 18 female and 20 male subjects, as the paper states.
    It is partially reproduced when the order agrees for at least 34 of 38. Missing ratings are reported.
  depends_on:
  - link-figshare-subjects
'''
parts=re.split(r"(?m)^(?=- id: )",body); out=[]
for c in parts:
    if not c: continue
    i=re.match(r"- id: (\S+)",c)[1]; beh=i.startswith(("table1-","valence-")); c=c.rstrip("\n")+"\n"
    dep=["link-figshare-subjects"]+(["link-ratings-subjects"] if beh else [])
    if "\n  depends_on:\n" in c: c=c.replace("  depends_on:\n","  data: with_inputs\n  depends_on:\n"+"".join(f"  - {d}\n" for d in dep))
    else: c+="  data: with_inputs\n  depends_on:\n"+"".join(f"  - {d}\n" for d in dep)
    out.append(c)
open(p,"w").write(head+"\nclaims:\n"+link+"".join(out)+"checks:\n"+checks)
E
git diff --stat; git diff claims | grep '^-' ; grep -rn "timings are available\|made available\|model specification" paper | cut -c1-400 | head; ls paper; ls tools | head -50
```

```
claims/bravo-2024.yaml | 111 +++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 111 insertions(+)
--- a/claims/bravo-2024.yaml
paper/10.1073-pnas.2320378121.txt:771:An event-related design was employed ( 146 ), modeling each of the thirty-seven chord presentations per music category using a canonical hemodynamic response function ( 147 ) (model specification timings are available together with the fMRI data in the figshare repository). The design matrix for the first-level analysis included the following four regressors: 
10.1073-pnas.2320378121.supp-pnas.2320378121.sapp.pdf
10.1073-pnas.2320378121.txt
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
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="claims/bravo-2024.yaml"; s=open(p).read()
s=s.replace("  source: Data, Materials, and Software Availability; SI Appendix, fMRI Data analysis\n  quote: model spec","  source: Materials and Methods, fMRI data analysis\n  quote: model spec")
open(p,"w").write(s)
p="entries/bravo-2024/bravo.py"; s=open(p).read()
s=s.replace('''def read_timing(z, name):''','''def figshare_volumes(subs):
    """Subject -> (number of volumes, first, last) from the authors' archive, one NIfTI file per volume."""
    with open_figshare() as z:
        runs = {}
        for n in z.namelist():
            m = re.match(r"fMRI_Data/(\\d+)_EPIs/swarf.*\\.nii$", n)
            if m and int(m.group(1)) in subs:
                runs.setdefault(int(m.group(1)), []).append(n)
        read = lambda n: np.asarray(nib.Nifti1Image.from_bytes(z.read(n)).dataobj, np.float32)
        return {s: (len(v), read(min(v)), read(max(v))) for s, v in runs.items()}


def read_timing(z, name):''')
s=s.replace("def analyse_subject(url, timing, aal, names, extra=True):","def analyse_subject(url, timing, aal, names, extra=True, shift=0.0):")
s=s.replace('''    contrast images, region time series for the DCM, and checks. The run itself is not kept."""''','''    contrast images, region time series for the DCM, and checks. The run itself is not kept.
    shift: seconds added to every onset in one more variant (beta_shift)."""''')
s=s.replace('''            out["beta_" + k] = np.stack([fl.volume(b) for b in fl.fit(x, ar)[:4]])
''','''            out["beta_" + k] = np.stack([fl.volume(b) for b in fl.fit(x, ar)[:4]])
        if shift:
            x = np.column_stack([convolve_sample(stimulus(timing[c] + [shift, 0])) for c in CONDS])
            out["beta_shift"] = np.stack([fl.volume(b) for b in fl.fit(x)[:4]])
''')
s=s.replace('''# ------------------------------------------------------------------ second level''','''def _job(a):
    return a[0], analyse_subject(*a[1:])


def analyse_all(jobs, workers=4):
    """jobs: (subject, url, timing, aal, names, extra, shift). Each worker holds one run at a time."""
    with mp.get_context("fork").Pool(workers) as p:
        return dict(p.imap_unordered(_job, jobs, chunksize=1))


# ------------------------------------------------------------------ second level''',1)
s=s.replace("import json\nimport re\n","import json\nimport multiprocessing as mp\nimport re\n")
s+='''

# ------------------------------------------------------------------ figures
BLUE, ORANGE, AQUA, INK, GREY = "#257de0", "#f47230", "#00b894", "#191919", "#9c9c9c"
TMAP = LinearSegmentedColormap.from_list("t", ["#0e3d7e", "#257de0", "#efefef", "#ec4647", "#7e1515"])


def slices(axes, res, zs, vmax=8):
    """Axial slices of a t map, left of the brain on the left, significant clusters outlined. Returns the image."""
    for ax, z in zip(axes, zs):
        k = int(round((z + 70) / 3))
        ext = [79.5, -79.5, -113.5, 75.5]
        im = ax.imshow(np.where(res["mask"], res["t"], np.nan)[:, :, k].T, origin="lower", extent=ext, cmap=TMAP,
                       vmin=-vmax, vmax=vmax, interpolation="nearest")
        if res["sig"][:, :, k].any():
            ax.contour(np.linspace(78, -78, 53), np.linspace(-112, 74, 63), res["sig"][:, :, k].T.astype(float),
                       levels=[0.5], colors=INK, linewidths=1)
        ax.set(xlim=(-80, 80), ylim=(-113, 76), xticks=[], yticks=[], title=f"z = {3 * k - 70} mm")
        ax.text(-76, 66, "L", color="#666666")
        for s in ax.spines.values():
            s.set_visible(False)
    return im


def map_figure(res, zs, title, counts=None, paper=None, vmax=8):
    """t map, and beside it the significant voxels per region here and in the paper's table."""
    fig = plt.figure(figsize=(3 * len(zs) + (4.5 if counts else 0), 3.9), layout="constrained")
    g = fig.add_gridspec(1, len(zs) + (1 if counts else 0), width_ratios=[1] * len(zs) + ([1.3] if counts else []))
    axes = [fig.add_subplot(g[0, i]) for i in range(len(zs))]
    im = slices(axes, res, zs, vmax)
    fig.colorbar(im, ax=axes, location="bottom", shrink=0.4, label="t (black outline: significant cluster)")
    if counts:
        ax = fig.add_subplot(g[0, -1])
        y = np.arange(len(counts))
        a = [v[0] for v in counts.values()]
        ax.barh(y - 0.2, a, 0.36, color=BLUE, label="here")
        if paper:
            b = [paper.get(r, 0) for r in counts]
            ax.barh(y + 0.2, b, 0.36, color=ORANGE, label="paper's table")
            for i, v in enumerate(b):
                ax.text(v, i + 0.2, f" {v}", va="center", fontsize=8)
        for i, v in enumerate(a):
            ax.text(v, i - 0.2, f" {v}", va="center", fontsize=8)
        ax.set_yticks(y, list(counts), fontsize=8)
        ax.invert_yaxis()
        ax.margins(x=0.15)
        ax.set_xlabel("voxels in significant clusters")
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False, fontsize=8)
    fig.suptitle(title)
    plt.show()
'''
s=s.replace("import nibabel as nib\nimport numpy","import matplotlib.pyplot as plt\nimport nibabel as nib\nimport numpy").replace("import pandas as pd\n","import pandas as pd\nfrom matplotlib.colors import LinearSegmentedColormap\n",1)
open(p,"w").write(s)
p="entries/bravo-2024/sdcm.py"; s=open(p).read()
s=s.replace("import warnings\n","import multiprocessing as mp\nimport warnings\n",1)
s+='''

def _job(a):
    return a[0], estimate(*a[1:])


def estimate_all(jobs, workers=4):
    """jobs: (key, a, b, y, diss). The compiled code is made once, here, and shared by the forked workers."""
    estimate(*jobs[0][1:], nmax=1)
    with mp.get_context("fork").Pool(workers) as p:
        return dict(p.imap_unordered(_job, jobs, chunksize=2))
'''
open(p,"w").write(s)
p="entries/bravo-2024/dcm.py"; s=open(p).read()
s=s.replace("import numpy as np\n","import multiprocessing as mp\n\nimport numpy as np\n",1).replace("from scipy.special import digamma\n","from scipy import stats\nfrom scipy.special import digamma\n")
s+='''

def exceedance(al):
    """The exceedance probabilities without sampling, from the gamma variates behind the Dirichlet."""
    x = np.linspace(0, al.max() + 15 * np.sqrt(al.max()), 200001)
    c, d = stats.gamma.cdf(x[:, None], al), stats.gamma.pdf(x[:, None], al)
    return np.array([np.trapezoid(d[:, k] * np.prod(np.delete(c, k, 1), 1), x) for k in range(len(al))])


def _job(a):
    return a[0], estimate(*a[1:])


def estimate_all(jobs, workers=4):
    """jobs: (key, model, y, x0, inputs)."""
    with mp.get_context("fork").Pool(workers) as p:
        return dict(p.imap_unordered(_job, jobs, chunksize=4))
'''
open(p,"w").write(s)
E
cd $TMPDIR/w; cat > u.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/bravo-2024")
import matplotlib; matplotlib.use("Agg")
import bravo as b, dcm, sdcm, numpy as np
t=time.time(); V=b.figshare_volumes([1,2,3]); print({k:(v[0],v[1].mean()) for k,v in V.items()},time.time()-t); print(dcm.exceedance(np.array([19.,19,3])))
E
v/bin/python u.py; rm -f x; grep -n "Movies\|Ethics\|realign" /dev/null; date -u
```

```
{1: (403, np.float32(412.70245)), 2: (403, np.float32(394.9993)), 3: (403, np.float32(433.72165))} 7.2581541538238525
[4.9999650e-01 4.9999650e-01 7.0001244e-06]
Sat Jan  2 18:27:24 UTC 2027
Shell cwd was reset to 
[This command modified 4 files you've previously read: entries/bravo-2024/sdcm.py, entries/bravo-2024/dcm.py, entries/bravo-2024/bravo.py, claims/bravo-2024.yaml. Call Read before editing.]
```

**Agent calls Bash**

```bash
grep -n -i "Table 2" paper/*.txt | head; python3 - <<'E'
s=open("paper/10.1073-pnas.2320378121.txt").read(); i=s.find("Dissonance > Consonance"); i=s.find("Occipital Mid L"); print(s[i-1500:i+6500])
E
cat questions/fouke-2025.yaml | head -20; cd $TMPDIR/w; python3 - <<'E'
import json
f=json.load(open("files.json")); f=f if isinstance(f,list) else list(f.values()); print([x["filename"] for x in f if "sub-" not in x["filename"]],[x["filename"] for x in f if "sub-12" in x["filename"]])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/nb; cd $TMPDIR/w/nb; cat > cells1.txt <<'E'
@@code setup
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"      # four worker processes, one thread each
import hashlib
import io
import itertools
import json
import time
import zlib

import matplotlib.pyplot as plt
import nibabel as nib
import numpy as np
import pandas as pd
from scipy import signal, stats

import bravo as b
import dcm
import sdcm

plt.rcParams.update({"figure.dpi": 72, "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": b.GREY, "axes.titlesize": 10})
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", 30)
KEY = "bravo-2024/"
seed = lambda claim, add=0: zlib.crc32((KEY + claim).encode()) + add
started = time.time()

files = b.list_files()
z = b.open_figshare()
archive = b.figshare_subjects(z)                     # subject -> (version A or B, name of its timing file)
TIMING = {v: b.read_timing(z, next(n for x, n in archive.values() if x == v)) for v in "AB"}
ratings = b.read_ratings()
aal, names = b.load_aal()
PAPER = sorted(archive)                              # the 38 subjects of the paper
ALL = sorted(int(n[4:6]) for n in files if n.endswith(f"task-{b.TASK}_bold.nii.gz"))
print(f"{b.DATASET} snapshot {b.TAG}: {len(files)} files, {sum(f['size'] for f in files.values()) / 1e9:.2f} GB")
@@code sanity
kinds = pd.Series([n.split("_task-")[-1] if "_task-" in n else n.split("_")[-1] for n in files if n.startswith("sub-")])
print(kinds.value_counts().to_string())
print("files outside the subject folders:", [n for n in files if not n.startswith("sub-")])
hdr = nib.Nifti1Header(b.zlib.decompress(b.read_bytes(files[b.bold_name(1)]["urls"][0]), 31)[:348])
print(f"\nsub-01 {b.TASK}: shape {hdr.get_data_shape()}, voxel {hdr.get_zooms()[:3]} mm, TR {hdr.get_zooms()[3]} s, "
      f"description {hdr['descrip'].item().decode()!r}")
print(f"run length {b.NSCAN * b.TR:.0f} s; four conditions of 180 + 10 + 125 + 10 s would take {4 * 325} s")

print(f"\nsubjects with the film: {len(ALL)} in the dataset, {len(PAPER)} in the authors' archive; "
      f"not in the archive: {sorted(set(ALL) - set(PAPER))}")
same = {v: all(np.array_equal(b.read_timing(z, n)[c], TIMING[v][c]) for x, n in archive.values() if x == v
               for c in b.CONDS) for v in "AB"}
print("timing files identical within a version:", same)
rows = []
for v in "AB":
    for c in sorted(b.CONDS, key=lambda c: TIMING[v][c][0, 0]):
        t = TIMING[v][c]
        rows.append([v, sum(x == v for x, _ in archive.values()), c, len(t), t[0, 0], t[-1].sum(), sorted(set(t[:, 1]))])
print(pd.DataFrame(rows, columns=["version", "subjects", "condition", "events", "first onset s", "last end s",
                                  "durations s"]).to_string(index=False))
print(f"\nratings table: {len(ratings)} rows, versions {ratings.version.value_counts().to_dict()}, "
      f"sex codes {ratings.sex.value_counts().to_dict()}")
print(ratings[["dissonance", "visual", "consonance"]].describe().loc[["count", "min", "max"]].to_string())
print("sha256 of the columns used:", hashlib.sha256(ratings.to_csv().encode()).hexdigest())
@@md
Checks of the description against the values:

- The film is the task `natrestpendulous`, one run of 403 volumes at 2 s (806 s). The Methods' Figure 4 legend would
  give 1300 s for four conditions with 180 s of fixation each, so the fixation periods were shorter in the scanner or
  were cut. The released onsets fit inside the run.
- Each condition has 37 events, as the paper states, and visual alone has the same 37. The onsets and durations are the
  authors', which settles the claims file's O1 (events last until the next chord, reading b for the duration, and
  visual alone has the same 37 events, reading a). Onsets are in seconds from the first volume.
- The archive holds 38 subjects, which settles O6, reading (a).
- The ratings are stored as button numbers 7 to 10. The table maps them to 1 (good) to 4 (bad), and all values fall in that range.
- The recorded repetition time (2 s) and the grid (3 mm) match the Methods.
@@md
## Links to the authors' outside material
### link-figshare-subjects
> The subjects of ds006564 can be matched to the subjects of the authors' figshare archive, which holds the event timing
> of each subject and only the 38 subjects of the paper.

The archive keeps one file per volume. The first and last volume of each of its subjects are compared with those of all
43 subjects of the dataset, which come from the analysis of the runs just below.
@@code analysis
# Every run is read once here. sub-12 and sub-42 get one more variant, with the onsets shifted (see "Clock" below).
SHIFT = {12: 6.0, 42: -4.0}
version = ratings.version.to_dict()
version.update({s: v for s, (v, _) in archive.items()})
t0 = time.time()
R = b.analyse_all([(s, files[b.bold_name(s)]["urls"][0], TIMING[version[s]], aal, names, True, SHIFT.get(s, 0.0))
                   for s in ALL])
print(f"{len(R)} runs analysed in {time.time() - t0:.0f} s")
q = pd.DataFrame({s: [R[s]["mask"].sum(), R[s]["nsel"], R[s]["globals"].mean(), 100 * R[s]["globals"].std() / R[s]["globals"].mean()]
                  for s in ALL}, index=["voxels in mask", "voxels for the AR(1) fit", "mean signal", "SD of global %"]).T
print(q.describe().loc[["min", "50%", "max"]].round(2).to_string())
@@code claim:link-figshare-subjects
vols = {}
parts = [PAPER[i::4] for i in range(4)]
with b.mp.get_context("fork").Pool(4) as p:
    for v in p.imap_unordered(b.figshare_volumes, parts):
        vols.update(v)
diff = np.array([[max(np.nanmax(np.abs(vols[s][1] - R[t]["first"])), np.nanmax(np.abs(vols[s][2] - R[t]["last"])))
                  for t in ALL] for s in PAPER])
mean = np.array([R[s]["globals"].mean() for s in PAPER])
pct = 100 * diff / mean[:, None]
own = np.array([pct[i, ALL.index(s)] for i, s in enumerate(PAPER)])
best = [ALL[j] for j in pct.argmin(1)]
other = np.array([np.min(np.delete(pct[i], ALL.index(s))) for i, s in enumerate(PAPER)])
print(f"volumes per subject in the archive: {sorted({v[0] for v in vols.values()})}")
print(f"best match has the same number: {sum(x == s for x, s in zip(best, PAPER))} of {len(PAPER)}")
print(f"largest voxel difference to the same number, both volumes: up to {own.max():.4f}% of the brain mean")
print(f"largest voxel difference to the nearest other subject: at least {other.min():.0f}%")
first = np.array([R[s]["first"].ravel() for s in ALL])
c = np.corrcoef(first)[np.triu_indices(len(ALL), 1)]
print(f"runs deposited twice: none; highest correlation of first volumes between two of the {len(ALL)} subjects {c.max():.3f}")
fig, ax = plt.subplots(figsize=(7, 4.6), layout="constrained")
ax.scatter(PAPER, other, color=b.GREY, s=40, label="nearest other subject")
ax.scatter(PAPER, own, color=b.BLUE, s=40, label="same number")
ax.axhline(0.1, color=b.INK, lw=1, ls="--", label="criterion, 0.1%")
ax.set(yscale="log", xlabel="subject number in the figshare archive", ylabel="largest voxel difference, % of brain mean",
       title="Each archive subject equals the dataset subject of the same number")
ax.legend(frameon=False, loc="center right")
plt.show()
@@result link-figshare-subjects
@@md
### link-ratings-subjects
> The valence ratings in the behavioural table that the README of ds006564 links to belong to the dataset's subjects, and
> for the 38 subjects of the paper they give the order of conditions of the authors' timing files.

No plot is drawn, as the check is a comparison of two letters per subject.
@@code claim:link-ratings-subjects
p = ratings.loc[PAPER]
agree = [p.version[s] == archive[s][0] for s in PAPER]
print(f"rows: {len(ratings)} for subjects {ratings.index.min()} to {ratings.index.max()}, duplicates {ratings.index.duplicated().sum()}, "
      f"dataset subjects without a row {sorted(set(ALL) - set(ratings.index))}")
print(f"order (version A or B) equals the archive's timing file: {sum(agree)} of {len(agree)}")
print(f"sex codes among the 38: {p.sex.value_counts().to_dict()} (paper: 20 male, 18 female)")
print("subjects without ratings:", ratings.index[ratings[["dissonance", "visual", "consonance"]].isna().any(axis=1)].tolist())
print(pd.crosstab(p.version, p.sex).to_string())
@@result link-ratings-subjects
@@md
## Findings about the dataset
@@code finding-no-events
# No plot: the absence of files and fields is shown by the listing.
names_wanted = ("events.tsv", "participants.tsv", "participants.json", "scans.tsv", "phenotype")
print({w: sum(w in n for n in files) for w in names_wanted})
side = json.loads(b.read_bytes(files[b.bold_name(1).replace(".nii.gz", ".json")]["urls"][0]))
print("sidecar of the film's run:", json.dumps({k: str(v)[:150] for k, v in side.items()}, indent=1))
ids = {files[b.bold_name(s).replace(".nii.gz", ".json")]["id"] for s in ALL}
print(f"different sidecars over {len(ALL)} subjects: {len(ids)}")
print("words in README:", {w: w in b.read_bytes(files["README.txt"]["urls"][0]).decode().lower()
                           for w in ("consonan", "dissonan", "version", "order", "docs.google.com")})
@@code finding-no-ratings
# No plot: the ratings are absent. The README's link goes to a table outside the archive, which can change.
text = b.read_bytes(files["README.txt"]["urls"][0]).decode()
print("files with behaviour in the dataset:", [n for n in files if n.endswith((".tsv", ".csv", ".xlsx"))])
print("lines of the README that link outside:")
for line in text.splitlines():
    if "http" in line:
        print("  ", line.strip()[:200])
miss = ratings.index[ratings.dissonance.isna()].tolist()
print("subjects in the outside table without ratings of the film:", miss, "; in the paper's 38:", [s in PAPER for s in miss])
@@code finding-preprocessed
d = json.loads(b.read_bytes(files["dataset_description.json"]["urls"][0]))
print("DatasetType:", d.get("DatasetType"), "| GeneratedBy:", d.get("GeneratedBy"))
print("sidecar fields:", list(side))
print(f"header of sub-01: {hdr['descrip'].item().decode()!r}, {hdr.get_zooms()[:3]} mm, {hdr.get_data_shape()[:3]}")
raw, _, _ = b.load_bold(files[b.bold_name(1)]["urls"][0])
m = raw.mean(1).reshape(b.SHAPE, order="F")
res = (raw - raw.mean(1, keepdims=True))[:, :60].reshape(b.SHAPE + (60,), order="F").astype(float)
inside = R[1]["mask"]
fw = b.smoothness(np.moveaxis(res / res.std(-1, keepdims=True).clip(1e-9), -1, 0) * np.sqrt(60 / 59), inside, 60) * 3
print(f"smoothness of the time series: {np.round(fw, 1)} mm; acquired voxels are 3 x 3 x 4 mm (Methods), and the paper smooths with 6 mm")
fig, ax = plt.subplots(1, 3, figsize=(8.5, 3.4), layout="constrained")
for a, im, t in zip(ax, (m[:, :, 26].T, m[:, 31].T, m[26].T), ("z = 8 mm", "y = -19 mm", "x = 0 mm")):
    a.imshow(im, origin="lower", cmap="gray")
    a.set(xticks=[], yticks=[], title=t)
fig.suptitle("sub-01, stored as raw: already in MNI space at 3 mm and smoothed")
plt.show()
del raw, res
@@code finding-extra-subjects
# No plot: a list of five numbers.
extra = sorted(set(ALL) - set(PAPER))
print(f"{len(ALL)} subjects in the dataset, 38 in the paper; not in the paper's archive: {extra}")
print("named as extra in the README:", any(w in text.lower() for w in ("exclud", "38 ", "thirty-eight")))
print("versions of the extra subjects in the outside table:", ratings.version[extra].to_dict())
@@md
### Clock
The onsets are the same for every subject of a version, so every run must start at the same point of the film sequence. Two
checks. The mean signal of Heschl's gyrus is correlated with the modelled response to music under shifts of the
onsets. And each subject's mean signal of the calcarine and middle occipital cortex, which follows the film, is
correlated with the mean of the other subjects under shifts of whole volumes. (The film is the same in every
condition, so the order does not matter for this.)
@@code finding-clock
lags = np.arange(-8, 9)
V = np.array([R[s]["visual"] for s in ALL])
V = (V - V.mean(1, keepdims=True)) / V.std(1, keepdims=True)
def lagged(a, m, l):
    return np.corrcoef(a[max(0, l):b.NSCAN + min(0, l)], m[max(0, -l):b.NSCAN - max(0, l)])[0, 1]
C = np.array([[lagged(V[i], np.delete(V, i, 0).mean(0), l) for l in lags] for i in range(len(ALL))])
peak, at0 = lags[C.argmax(1)], C[:, 8]
tab = pd.DataFrame({"subject": ALL, "best lag, volumes": peak, "r at best lag": C.max(1).round(2), "r as stored": at0.round(2)})
print("best lag over subjects:", pd.Series(peak).value_counts().sort_index().to_dict())
off = tab[(np.abs(peak) >= 2)]
print("two volumes or more from the others:\n" + off.to_string(index=False))
print("weak (r below 0.25 at every lag):", tab.subject[C.max(1) < 0.25].tolist())
half = []
for s in (12, 42):
    i = ALL.index(s); o = np.delete(V, i, 0).mean(0)
    half.append([s] + [int(lags[np.argmax([lagged(V[i][w], o[w], l) if False else np.corrcoef(
        V[i][np.arange(b.NSCAN)[w][20:-20] + l], o[np.arange(b.NSCAN)[w][20:-20]])[0, 1] for l in lags])])
        for w in (slice(0, 201), slice(201, 403))])
print("best lag in the first and second half of the run:", {h[0]: h[1:] for h in half})
sh = np.arange(-12, 13, 2.0)
A = []
for s in ALL:
    x = lambda d: sum(b.convolve_sample(b.stimulus(TIMING[version[s]][c] + [d, 0])) for c in ("consonance", "dissonance", "control"))
    A.append([np.corrcoef(R[s]["auditory"], (lambda y: y - b.hpf_basis() @ (b.hpf_basis().T @ y))(x(d)))[0, 1] for d in sh])
A = np.array(A)
print("Heschl's gyrus against the modelled music, mean r over subjects by shift of the onsets:",
      {int(d): round(float(r), 2) for d, r in zip(sh, A.mean(0))})
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")
for i, s in enumerate(ALL):
    hot = {12: b.ORANGE, 42: b.BLUE}.get(s)
    ax[0].plot(lags * b.TR, C[i], color=hot or "#d5d5d5", lw=2.2 if hot else 0.8, zorder=3 if hot else 1,
               label=f"sub-{s}" if hot else ("other subjects" if i == 0 else None))
ax[0].axvline(0, color=b.INK, lw=1, ls="--", label="as stored")
ax[0].set(xlabel="delay of the subject's run, s", ylabel="correlation with the other subjects",
          title="Visual cortex: sub-12 and sub-42 run late and early")
ax[0].legend(frameon=False, fontsize=8)
ax[1].plot(sh, A.T, color="#d5d5d5", lw=0.8)
ax[1].plot(sh, A.mean(0), color=b.AQUA, lw=2.2, label="mean of 43 subjects")
ax[1].axvline(0, color=b.INK, lw=1, ls="--", label="released onsets")
ax[1].set(xlabel="shift of the onsets, s", ylabel="correlation with modelled music", title="Heschl's gyrus follows the released onsets")
ax[1].legend(frameon=False, fontsize=8)
plt.show()
@@result clock
E
cat > cells2.txt <<'E'
@@md
## Ratings
The film was rated after each condition on a scale from 1 (good) to 4 (bad). The tests use the subjects of the paper with
all three ratings (claims file O6 a and O11). The second group of numbers uses every subject of the dataset.
@@code behaviour
RC = ["dissonance", "visual", "consonance"]
have = ratings.loc[PAPER, RC].dropna()
have43 = ratings.loc[ALL, RC].dropna()
print(f"paper's subjects with all three ratings: {len(have)} of {len(PAPER)}; missing: {sorted(set(PAPER) - set(have.index))}")
def manova(x):
    """One-way repeated measures MANOVA (three levels): Wilks' lambda, F(2, n - 2), p."""
    x = np.asarray(x, float)
    n, d = len(x), np.column_stack([x[:, 0] - x[:, 1], x[:, 1] - x[:, 2]])
    t2 = n * d.mean(0) @ np.linalg.solve(np.cov(d.T), d.mean(0))
    f = (n - 2) / (2 * (n - 1)) * t2
    return 1 / (1 + t2 / (n - 1)), f, stats.f.sf(f, 2, n - 2)
def paired(x, hi, lo):
    """Mean difference, Cohen's d of the differences, Cohen's d on the pooled SD, Bonferroni p (three pairs)."""
    d = x[hi] - x[lo]
    return d.mean(), d.mean() / d.std(), d.mean() / np.sqrt((x[hi].var() + x[lo].var()) / 2), min(1, 3 * stats.ttest_1samp(d, 0).pvalue)
def show_pair(hi, lo, value, tol):
    for label, x in (("37 of the paper's subjects", have), (f"all {len(have43)} with ratings", have43)):
        m, dz, ds, p = paired(x, hi, lo)
        print(f"{label}: difference {m:.3f} (reading a), d of differences {dz:.3f}, d on pooled SD {ds:.3f} (reading b), corrected p = {p:.2g}")
        if x is have:
            print(f"   paper {value} +/- {tol}: reading a {'within' if abs(m - value) <= tol else 'outside'}, reading b "
                  f"{'within' if min(abs(dz - value), abs(ds - value)) <= tol else 'outside'}")
    d = have[hi] - have[lo]
    n = d.value_counts().reindex(range(-3, 4), fill_value=0).sort_index()
    by = have.join(ratings.version).groupby("version")[[hi, lo]].mean()
    print("difference by order:", {k: round(float(r[hi] - r[lo]), 2) for k, r in by.iterrows()}, "(A: consonance first, B: dissonance first)")
    fig, ax = plt.subplots(figsize=(5.4, 3.3), layout="constrained")
    ax.bar(n.index, n.values, 0.7, color=b.BLUE)
    for i, v in n.items():
        ax.text(i, v, str(v), ha="center", va="bottom")
    ax.axvspan(value - tol, value + tol, color=b.ORANGE, alpha=0.35, lw=0, label=f"paper, {value} ± {tol}")
    ax.axvline(d.mean(), color=b.INK, lw=2, label=f"mean here, {d.mean():.3f}")
    ax.axvline(0, color=b.GREY, lw=1, ls="--")
    ax.set(xlabel=f"rating, {hi} minus {lo}", ylabel="subjects", title=f"Rating differences, {len(d)} subjects")
    ax.legend(frameon=False, fontsize=8)
    plt.show()
@@md
### table1-valence-condition-effect
> Ratings of the character's intentions differ between the consonant, dissonant and visual alone conditions.
@@code claim:table1-valence-condition-effect
for label, x in (("37 of the paper's subjects", have), (f"all {len(have43)} with ratings", have43)):
    l, f, p = manova(x[RC])
    print(f"{label}: Wilks' lambda = {l:.3f}, F(2, {len(x) - 2}) = {f:.3f}, p = {p:.2g}")
print("paper: Wilks' lambda = 0.509, F(2, 36) = 17.348, p < 0.001")
# The paper's numbers need 38 complete subjects. Which ratings of the missing one would give them?
fits = []
for r in itertools.product((1, 2, 3, 4), repeat=3):
    y = np.vstack([have[RC].values, r])
    if np.allclose(y.mean(0), [3.052, 2.684, 2.157], atol=0.0015):
        fits.append((r, y.mean(0).round(3), y.std(0, ddof=1).round(3)) + tuple(round(float(v), 3) for v in manova(y)[:2]))
print("ratings (dissonance, visual alone, consonance) of sub-28 that give the means of Table 1, with the SDs, lambda and F:", fits)
fig, ax = plt.subplots(figsize=(5.4, 3.8), layout="constrained")
jit = np.random.default_rng(seed("table1-valence-condition-effect")).uniform(-0.12, 0.12, (len(have), 2))
for (s, r), j in zip(have.iterrows(), jit):
    ax.plot(np.arange(3) + j[0], r[RC] + j[1], color=b.GREY, lw=0.6, marker="o", ms=3, alpha=0.6)
ax.plot(range(3), have[RC].mean(), color=b.BLUE, lw=2.5, marker="o", ms=8, label="mean")
ax.set_xticks(range(3), ["dissonance", "visual alone", "consonance"])
ax.set(ylabel="rating, 1 good to 4 bad", yticks=[1, 2, 3, 4], title="Ratings of 37 subjects (points moved slightly to show overlaps)")
ax.legend(frameon=False)
plt.show()
@@result table1-valence-condition-effect
@@md
### table1-mean-ratings
> The mean valence rating is 3.05 with dissonant music, 2.68 without music and 2.16 with consonant music, on a scale from 1
> (good intentions) to 4 (bad intentions).
@@code claim:table1-mean-ratings
paper_mean, tol, paper_sd = [3.052, 2.684, 2.157], [0.16, 0.141, 0.174], [0.804, 0.620, 0.973]
t = pd.DataFrame({"mean, 37": have[RC].mean(), "SD, 37": have[RC].std(), f"mean, all {len(have43)}": have43[RC].mean(),
                  "paper mean": paper_mean, "tolerance": tol, "paper SD": paper_sd})
t["within"] = np.abs(t["mean, 37"] - t["paper mean"]) <= t["tolerance"]
t["within, all"] = np.abs(t[f"mean, all {len(have43)}"] - t["paper mean"]) <= t["tolerance"]
print(t.round(3).to_string())
print("by order:\n" + have.join(ratings.version).groupby("version")[RC].agg("mean").round(3).to_string())
fig, ax = plt.subplots(figsize=(5.6, 3.6), layout="constrained")
ax.errorbar(np.arange(3) + 0.1, paper_mean, tol, fmt="o", color=b.ORANGE, ms=8, lw=2, capsize=4, label="paper, with tolerance")
ax.errorbar(np.arange(3) - 0.1, have[RC].mean(), 1.96 * have[RC].sem(), fmt="o", color=b.BLUE, ms=8, lw=2, capsize=4, label="here, 95% CI")
ax.set_xticks(range(3), ["dissonance", "visual alone", "consonance"])
ax.set(ylabel="mean rating, 1 good to 4 bad", ylim=(1, 4), title="Mean ratings")
ax.legend(frameon=False)
plt.show()
@@result table1-mean-ratings
@@md
### valence-dissonant-vs-consonant
> The character's intentions are rated as more negative with dissonant than with consonant music.
@@code claim:valence-dissonant-vs-consonant
show_pair("dissonance", "consonance", 0.895, 0.0895)
@@result valence-dissonant-vs-consonant
@@md
### valence-dissonant-vs-visual-alone
> The character's intentions are rated as more negative with dissonant music than without music.
@@code claim:valence-dissonant-vs-visual-alone
show_pair("dissonance", "visual", 0.368, 0.0368)
@@result valence-dissonant-vs-visual-alone
@@md
### valence-consonant-vs-visual-alone
> The character's intentions are rated as more positive with consonant music than without music.
@@code claim:valence-consonant-vs-visual-alone
show_pair("visual", "consonance", 0.526, 0.0526)
@@result valence-consonant-vs-visual-alone
@@md
### valence-linear-trend
> Ratings follow a linear trend over the conditions, most negative with dissonant music, intermediate without music and most
> positive with consonant music.
@@code claim:valence-linear-trend
for label, x in (("37 of the paper's subjects", have), (f"all {len(have43)} with ratings", have43)):
    for what, w in (("linear", [1, 0, -1]), ("quadratic", [1, -2, 1])):
        r = stats.ttest_1samp(x[RC].values @ np.array(w), 0)
        print(f"{label}, {what} contrast: F(1, {len(x) - 1}) = {r.statistic ** 2:.2f}, p = {r.pvalue:.2g}")
    print("   means in the order dissonance, visual alone, consonance:", x[RC].mean().round(3).tolist())
print("paper: F(1, 5.263) = 15.289, p < 0.001")
s = have["dissonance"] - have["consonance"]
n = s.value_counts().sort_index()
print("subjects by linear trend score (dissonance minus consonance):", {int(k): int(v) for k, v in n.items()})
fig, ax = plt.subplots(figsize=(5.4, 3.3), layout="constrained")
ax.errorbar(range(3), have[RC].mean(), 1.96 * have[RC].sem(), fmt="o", color=b.BLUE, ms=8, lw=2, capsize=4, label="mean, 95% CI")
ax.plot([0, 2], have[RC].mean().mean() + np.array([1, -1]) * s.mean() / 2, color=b.INK, lw=1, ls="--", label="linear component")
ax.set_xticks(range(3), ["dissonance", "visual alone", "consonance"])
ax.set(ylabel="mean rating, 1 good to 4 bad", ylim=(1, 4), title="Linear trend of the mean ratings")
ax.legend(frameon=False)
plt.show()
@@result valence-linear-trend
@@md
## Responses to the film (Table 2A, Figure 1, Table S6)
The first level has the four regressors of the SI Appendix and a constant, with the released onsets and durations, and no
nuisance regressors (claims file O2, reading a). Reading (b) needs the realignment parameters, which are in neither archive, so
it cannot be run. Preprocessing (M1, O3) is the authors' own, as both archives hold the processed images. What is
open in O3 here is the reference slice, so a variant samples the response at the first slice. Group tests are one-sided
t-tests with SPM's cluster inference (M3, O4). The variants shown with the claims are

- `main`: as stated, 38 subjects;
- `zero duration`: events without duration (O1, reading a);
- `visual block`: visual alone as one 125 s block (O1, the other reading of visual alone);
- `first slice`: the model is sampled at the start of each volume;
- `no whitening`: without the AR(1) model;
- `clock corrected`: onsets of sub-12 and sub-42 moved by +6 and -4 s;
- `without sub-12, sub-42`;
- `all 43`: every subject of the dataset (O6, reading b).
@@code group
CON = {"consonance": 0, "dissonance": 1, "visual": 2, "control": 3}
def con(w, v="dur", subs=PAPER):
    return [np.tensordot(w, R[s]["beta_" + v] if "beta_" + v in R[s] else R[s]["beta_dur"], 1) for s in subs]
VARIANTS = {"main": ("dur", PAPER), "zero duration": ("zero", PAPER), "visual block": ("block", PAPER),
            "first slice": ("slice1", PAPER), "no whitening": ("noar", PAPER), "clock corrected": ("shift", PAPER),
            "without sub-12, sub-42": ("dur", [s for s in PAPER if s not in (12, 42)]), "all 43": ("dur", ALL)}
def _test(a):
    w, v = a
    return b.group_test(con(w, *VARIANTS[v]), aal, names)
def variants(w, regions=(), skip=()):
    """Group test under every variant; prints the largest cluster and the significant voxels in the regions."""
    keys = [k for k in VARIANTS if k not in skip]
    with b.mp.get_context("fork").Pool(4) as p:
        out = dict(zip(keys, p.map(_test, [(w, k) for k in keys], chunksize=1)))
    rows = []
    for k, r in out.items():
        c = r["clusters"][0] if r["clusters"] else {"size": 0, "p": 1, "t": np.nan}
        rows.append([k, r["n"], sum(x["p"] < .05 for x in r["clusters"]), c["size"], f"{c['p']:.2g}", round(float(np.nanmax(r["t"])), 2)]
                    + [v[0] for v in b.voxels_in(r, aal, names, regions).values()])
    print(pd.DataFrame(rows, columns=["variant", "n", "significant clusters", "largest k", "its p", "highest t"]
                       + [x.replace("Occipital", "Occ").replace("Calcarine", "Calc") for x in regions]).to_string(index=False))
    return out
def both(*x):
    return [r + h for r in x for h in ("_L", "_R")]
def table(res, regions, paper=None):
    d = pd.DataFrame(b.voxels_in(res, aal, names, regions), index=["voxels", "highest t"]).T
    d["voxels"] = d["voxels"].astype(int)
    if paper is not None:
        d["paper, voxels"] = [paper.get(r, 0) for r in regions]
    print(d.round(2).to_string())
def at(res, mm):
    i = np.rint(np.linalg.inv(b.AFFINE) @ np.r_[mm, 1])[:3].astype(int)
    return float(res["t"][tuple(i)])
FIRST_D = [s for s in PAPER if archive[s][0] == "B"]      # dissonance first, so a dissonant control film
FIRST_C = [s for s in PAPER if archive[s][0] == "A"]
print(f"dissonance first: {len(FIRST_D)} subjects; consonance first: {len(FIRST_C)}")
VIS = both("Occipital_Inf", "Occipital_Mid", "Occipital_Sup", "Calcarine")
@@md
### fig1c-dissonance-visual-cortex
> With the same film, dissonant music gives a larger response than consonant music in the middle and superior occipital gyrus
> of both hemispheres and the left inferior occipital gyrus.
@@code claim:fig1c-dissonance-visual-cortex
P_DC = {"Occipital_Mid_L": 78, "Occipital_Sup_L": 17, "Occipital_Inf_L": 15, "Lingual_L": 8, "Calcarine_L": 5, "Calcarine_R": 37,
        "Cuneus_R": 5, "Occipital_Sup_R": 5, "Occipital_Mid_R": 4}
DC = variants([-1, 1, 0, 0], VIS)
dc = DC["main"]
b.show(dc, "\ndissonance > consonance")
table(dc, list(P_DC), P_DC)
print("t at the paper's peaks:", {p: round(at(dc, p), 2) for p in ((-15, -94, 8), (12, -94, 8))}, "(paper 5.70 and 5.51)")
print("five largest clusters:", [(c["size"], round(c["p"], 3), c["peak"], list(c["regions"].items())[:3]) for c in dc["clusters"][:5]])
ek = [(k, b.rf_p(k / np.prod(dc["fwhm"] / 3), dc["u"], dc["df"], dc["resels"])) for k in (29, 51, 115)]
print("cluster p of k voxels under this smoothness:", {k: float(f"{p:.2g}") for k, p in ek}, "(paper: 51 listed voxels, p = 0.037)")
# the two orders apart
d = np.array(con([-1, 1, 0, 0]))
o = np.array([s in FIRST_D for s in PAPER])
by = {"dissonance second (n = %d)" % (~o).sum(): b.group_test(d[~o], aal, names),
      "dissonance first (n = %d)" % o.sum(): b.group_test(d[o], aal, names),
      "second film > first film (n = 38)": b.group_test(np.where(o[:, None, None, None], -d, d), aal, names),
      "first film > second film (n = 38)": b.group_test(np.where(o[:, None, None, None], d, -d), aal, names),
      "mean of the two orders": b.group_test(np.where(o[:, None, None, None], d, -d), aal, names, groups=o)}
for k, r in by.items():
    b.show(r, k, top=4)
b.map_figure(dc, (-10, 5, 8, 23), "Dissonance > consonance, 38 subjects: no significant cluster", b.voxels_in(dc, aal, names, list(P_DC)), P_DC, vmax=6)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained", sharey=True)
for a, pk in zip(ax, ((-15, -94, 8), (12, -94, 8))):
    i = tuple(np.rint(np.linalg.inv(b.AFFINE) @ np.r_[pk, 1])[:3].astype(int))
    for x, (g, c, l) in enumerate(((~o, b.BLUE, "dissonance second"), (o, b.ORANGE, "dissonance first"))):
        v = d[g][(slice(None),) + i]
        a.scatter(x + np.linspace(-0.2, 0.2, len(v)), np.sort(v), color=c, s=24, label=f"{l}, n = {len(v)}")
        a.hlines(v.mean(), x - 0.3, x + 0.3, color=b.INK, lw=2)
        print(f"voxel {pk}, {l}: mean {v.mean():.2f}, t = {stats.ttest_1samp(v, 0).statistic:.2f}")
    a.axhline(0, color=b.GREY, lw=1, ls="--")
    a.set_xticks([0, 1], ["dissonance\nsecond", "dissonance\nfirst"])
    a.set_title(f"paper's peak {pk}")
ax[0].set_ylabel("dissonance minus consonance, % of mean signal")
fig.suptitle("Contrast of each subject at the paper's peaks, by order (bar: mean)")
plt.show()
@@result fig1c-dissonance-visual-cortex
@@md
### fig1c-dissonance-primary-visual-cortex
> The larger response to dissonant than to consonant music includes the primary visual cortex (calcarine cortex) of both hemispheres.

The map is that of the claim above, and the figure shows it at other levels.
@@code claim:fig1c-dissonance-primary-visual-cortex
table(dc, ["Calcarine_L", "Calcarine_R"], P_DC)
print("significant calcarine voxels by variant:", {k: [v[0] for v in b.voxels_in(r, aal, names, ["Calcarine_L", "Calcarine_R"]).values()] for k, r in DC.items()})
print("by order:", {k: [v[0] for v in b.voxels_in(r, aal, names, ["Calcarine_L", "Calcarine_R"]).values()] for k, r in by.items()})
print("clusters with calcarine voxels:", [(c["size"], round(c["p"], 2), round(c["t"], 2), c["peak"], c["regions"]) for c in dc["clusters"]
                                           if any("Calcarine" in r for r in c["regions"])])
b.map_figure(dc, (-4, 2, 8, 14), "Dissonance > consonance at the level of the calcarine cortex", b.voxels_in(dc, aal, names, ["Calcarine_L", "Calcarine_R"]), P_DC, vmax=6)
@@result fig1c-dissonance-primary-visual-cortex
@@md
### consonance-over-dissonance-none
> No region responds more to consonant than to dissonant music during the film.
@@code claim:consonance-over-dissonance-none
CD = variants([1, -1, 0, 0])
b.show(CD["main"], "\nconsonance > dissonance")
b.map_figure(CD["main"], (-10, 5, 20, 50), "Consonance > dissonance, 38 subjects: no significant cluster", vmax=6)
@@result consonance-over-dissonance-none
@@md
### fig1a-consonance-auditory-cortex
> The film with consonant music gives a larger response than the silent film in primary and secondary auditory cortex
> (Heschl's and superior temporal gyrus) of both hemispheres.
@@code claim:fig1a-consonance-auditory-cortex
AUD = both("Temporal_Sup", "Heschl")
ATT = ["Parietal_Sup_L", "Parietal_Inf_L", "Insula_L", "Insula_R", "Frontal_Sup_Medial_R", "Frontal_Med_Orb_R", "Frontal_Mid_R",
       "Cingulum_Ant_R"] + both("Frontal_Inf_Tri", "Frontal_Inf_Oper")
P_CV = {"Temporal_Sup_R": 237, "Heschl_R": 44, "Temporal_Sup_L": 177, "Heschl_L": 25}
CV = variants([1, 0, -1, 0], AUD)
cv = CV["main"]
b.show(cv, "\nconsonance > visual alone")
table(cv, AUD, P_CV)
b.map_figure(cv, (-4, 5, 8, 14), "Consonance > visual alone, 38 subjects", b.voxels_in(cv, aal, names, AUD), P_CV)
@@result fig1a-consonance-auditory-cortex
@@md
### fig1b-dissonance-auditory-cortex
> The film with dissonant music gives a larger response than the silent film in primary and secondary auditory cortex (Heschl's
> and superior temporal gyrus) of both hemispheres.
@@code claim:fig1b-dissonance-auditory-cortex
P_DV = {"Temporal_Sup_L": 296, "Heschl_L": 42, "Temporal_Sup_R": 399, "Heschl_R": 56, "Occipital_Inf_L": 96, "Occipital_Mid_L": 86,
        "Occipital_Sup_L": 10, "Calcarine_L": 3, "Precentral_L": 144, "Supp_Motor_Area_L": 84, "Occipital_Inf_R": 38, "Calcarine_R": 37,
        "Occipital_Mid_R": 20, "Occipital_Sup_R": 2, "Parietal_Sup_L": 69, "Parietal_Inf_L": 30, "Frontal_Inf_Tri_L": 34,
        "Frontal_Inf_Oper_L": 10, "Insula_L": 5, "Frontal_Inf_Tri_R": 52, "Frontal_Inf_Oper_R": 6, "Insula_R": 1, "Frontal_Mid_R": 17,
        "Cingulum_Ant_R": 13}
DV = variants([0, 1, -1, 0], AUD)
dv = DV["main"]
b.show(dv, "\ndissonance > visual alone")
table(dv, AUD, P_DV)
b.map_figure(dv, (-4, 5, 8, 14), "Dissonance > visual alone, 38 subjects", b.voxels_in(dv, aal, names, AUD), P_DV)
@@result fig1b-dissonance-auditory-cortex
@@md
### fig1b-dissonance-over-visual-occipital
> The film with dissonant music also gives a larger response than the silent film in visual cortex, in the inferior, middle and
> superior occipital gyrus and the calcarine cortex of both hemispheres.
@@code claim:fig1b-dissonance-over-visual-occipital
def regions_by_variant(D, regions):
    print(pd.DataFrame({k: {r: v[0] for r, v in b.voxels_in(x, aal, names, regions).items()} for k, x in D.items()}).T.to_string())
table(dv, VIS, P_DV)
n = {r: v[0] for r, v in b.voxels_in(dv, aal, names, VIS).items()}
print("reading a:", n["Calcarine_L"] > 0 and n["Calcarine_R"] > 0 and all(n[r + "_L"] + n[r + "_R"] > 0 for r in ("Occipital_Inf", "Occipital_Mid", "Occipital_Sup")),
      "| reading b (all eight):", all(v > 0 for v in n.values()))
print("\nsignificant voxels by variant")
regions_by_variant(DV, VIS)
b.map_figure(dv, (-10, -4, 8, 23), "Dissonance > visual alone, visual cortex", b.voxels_in(dv, aal, names, VIS), P_DV)
@@result fig1b-dissonance-over-visual-occipital
@@md
### consonance-visual-cortex-none
> The visual cortex response is additional to what consonant music gives. The film with consonant music shows no larger response
> than the silent film in the occipital gyri or the calcarine cortex.
@@code claim:consonance-visual-cortex-none
table(cv, VIS)
print("\nsignificant voxels by variant")
regions_by_variant(CV, VIS)
print("clusters with voxels in visual cortex (any size):", [(c["size"], round(c["p"], 3), c["peak"], list(c["regions"].items())[:3]) for c in cv["clusters"]
      if any(r in VIS for r in c["regions"])][:5])
b.map_figure(cv, (-10, -4, 8, 23), "Consonance > visual alone, visual cortex", {r: v for r, v in b.voxels_in(cv, aal, names, VIS).items()}, {})
@@result consonance-visual-cortex-none
@@md
### table2a-dissonance-attention-salience
> The film with dissonant music gives a larger response than the silent film in left superior and inferior parietal cortex,
> inferior frontal cortex and insula of both hemispheres, and right medial prefrontal and anterior cingulate cortex.
@@code claim:table2a-dissonance-attention-salience
table(dv, ATT, P_DV)
def count(r, prefrontal):
    n = {k: v[0] for k, v in b.voxels_in(r, aal, names, ATT).items()}
    return sum([n["Parietal_Sup_L"] > 0, n["Parietal_Inf_L"] > 0, n["Frontal_Inf_Tri_L"] + n["Frontal_Inf_Oper_L"] > 0,
                n["Frontal_Inf_Tri_R"] + n["Frontal_Inf_Oper_R"] > 0, n["Insula_L"] > 0, n["Insula_R"] > 0,
                sum(n[k] for k in prefrontal) > 0, n["Cingulum_Ant_R"] > 0])
RA, RB = ("Frontal_Sup_Medial_R", "Frontal_Med_Orb_R"), ("Frontal_Mid_R",)
print("regions that respond, of eight: reading a", count(dv, RA), "| reading b", count(dv, RB))
print("by variant (reading a, reading b):", {k: (count(r, RA), count(r, RB)) for k, r in DV.items()})
regions_by_variant(DV, ATT)
b.map_figure(dv, (5, 20, 26, 53), "Dissonance > visual alone, attention and salience regions", b.voxels_in(dv, aal, names, ATT), P_DV)
@@result table2a-dissonance-attention-salience
@@md
### table2a-dissonance-precentral
> The film with dissonant music gives a larger response than the silent film in a left precentral cluster that extends into the
> supplementary motor area.
@@code claim:table2a-dissonance-precentral
MOT = ["Precentral_L", "Supp_Motor_Area_L"]
table(dv, MOT, P_DV)
print("clusters with both regions:", [(c["size"], float(f"{c['p']:.2g}"), round(c["t"], 2), c["peak"], {r: c["regions"][r] for r in MOT})
                                      for c in dv["clusters"] if c["p"] < .05 and all(r in c["regions"] for r in MOT)])
regions_by_variant(DV, MOT)
b.map_figure(dv, (50, 56, 62, 68), "Dissonance > visual alone, motor areas", b.voxels_in(dv, aal, names, MOT), P_DV)
@@result table2a-dissonance-precentral
@@md
### attention-salience-absent-for-consonance
> The attentional, salience and emotional evaluation regions that respond to the film with dissonant music do not respond to
> the film with consonant music, each compared with the silent film.
@@code claim:attention-salience-absent-for-consonance
table(cv, ATT)
print("\nsignificant voxels by variant")
regions_by_variant(CV, ATT)
print("clusters that reach the insula or parietal cortex:")
for c in cv["clusters"]:
    hit = {r: c["regions"][r] for r in ("Insula_L", "Insula_R", "Parietal_Sup_L", "Parietal_Inf_L") if r in c["regions"]}
    if c["p"] < .05 and hit:
        print("  ", hit, "in a cluster of", c["size"], "with peak", c["peak"], list(c["regions"].items())[:2])
i = (aal == names["Insula_L"]) | (aal == names["Insula_R"])
print("dissonance > consonance in the insula: highest t", round(float(np.nanmax(np.where(i, dc["t"], np.nan))), 2))
b.map_figure(cv, (-4, 5, 8, 53), "Consonance > visual alone, insula and parietal cortex", b.voxels_in(cv, aal, names, ATT), {})
@@result attention-salience-absent-for-consonance
@@md
### fig1d-tom-over-control
> Attending to the character's intentions gives a larger response than attending to the character's physical appearance in
> supramarginal and inferior parietal cortex of both hemispheres.
@@code claim:fig1d-tom-over-control
TPJ = both("SupraMarginal", "Parietal_Inf")
P_TC = {"Parietal_Inf_L": 100, "SupraMarginal_L": 43, "Parietal_Inf_R": 25}
inside = lambda *r: np.isin(aal, [names[x] for x in both(*r)])
roi_a = inside("Cingulum_Ant", "Frontal_Sup_Medial", "Frontal_Med_Orb", "Angular", "SupraMarginal", "Temporal_Sup")
MASKS = {"O7 a, regions named": roi_a, "O7 b, with inferior parietal": roi_a | inside("Parietal_Inf"), "O7 c, whole brain": None}
IM = {"O8 a, mean of both": con([.5, .5, 0, -1]),
      "O8 b, same music": [np.tensordot([0, 1, 0, -1] if s in FIRST_D else [1, 0, 0, -1], R[s]["beta_dur"], 1) for s in PAPER]}
TC, rows = {}, []
for (i, im), (m, roi) in itertools.product(IM.items(), MASKS.items()):
    r = TC[i, m] = b.group_test(im, aal, names, roi=roi)
    n = {k: v[0] for k, v in b.voxels_in({**r, "search": r["mask"]}, aal, names, TPJ).items()}
    rows.append([i, m] + list(n.values()) + [all(n.values()), n["Parietal_Inf_L"] > 0 and n["Parietal_Inf_R"] > 0 and n["SupraMarginal_L"] > 0])
print(pd.DataFrame(rows, columns=["contrast", "mask"] + TPJ + ["reading a", "reading b"]).to_string(index=False))
r = TC["O8 a, mean of both", "O7 b, with inferior parietal"]
b.show(r, "\nToM > control, mean of both, inferior parietal included", top=6)
b.show(TC["O8 a, mean of both", "O7 c, whole brain"], "whole brain", top=4)
b.map_figure(r, (29, 35, 41, 47), "ToM > control, regions of interest with inferior parietal cortex", b.voxels_in(r, aal, names, TPJ), P_TC)
@@result fig1d-tom-over-control
@@md
### tables6-control-dissonance-auditory-only
> With attention on physical appearance, the film with dissonant music gives a larger response than the silent film only in primary
> and secondary auditory cortex of both hemispheres, and none in the visual pathway.
@@code claim:tables6-control-dissonance-auditory-only
def control(subs, label):
    out = {}
    for v, k in (("dur", "main"), ("zero", "zero duration"), ("block", "visual block"), ("slice1", "first slice"), ("noar", "no whitening"), ("shift", "clock corrected")):
        r = out[k] = b.group_test(con([0, 0, -1, 1], v, subs), aal, names)
        n = [x[0] for x in b.voxels_in(r, aal, names, AUD + VIS).values()]
        sig = [c for c in r["clusters"] if c["p"] < .05]
        aud = sum(any(a in c["regions"] for a in AUD) for c in sig)
        print(f"{k:16s} auditory {n[:4]}, visual {n[4:]}, significant clusters {len(sig)}, of them with auditory voxels {aud}")
    b.show(out["main"], "\n" + label)
    return out
SD = control(FIRST_D, "control with dissonant music > visual alone")
sd = SD["main"]
P_SD = {"Temporal_Sup_L": 134, "Heschl_L": 47, "Temporal_Sup_R": 203, "Heschl_R": 42}
table(sd, AUD + VIS, P_SD)
b.map_figure(sd, (-10, 5, 8, 23), f"Control with dissonant music > visual alone, {len(FIRST_D)} subjects", b.voxels_in(sd, aal, names, AUD + VIS), P_SD)
@@result tables6-control-dissonance-auditory-only
@@md
### tables6-control-consonance-auditory
> With attention on physical appearance, the film with consonant music gives a larger response than the silent film in primary
> and secondary auditory cortex of both hemispheres.
@@code claim:tables6-control-consonance-auditory
SC = control(FIRST_C, "control with consonant music > visual alone")
P_SC = {"Temporal_Sup_L": 141, "Heschl_L": 26, "Temporal_Sup_R": 59, "Heschl_R": 19}
table(SC["main"], AUD, P_SC)
b.map_figure(SC["main"], (-4, 5, 8, 14), f"Control with consonant music > visual alone, {len(FIRST_C)} subjects", b.voxels_in(SC["main"], aal, names, AUD), P_SC)
@@result tables6-control-consonance-auditory
@@md
### control-dissonance-vs-consonance-none
> With attention on physical appearance, no region responds more to the film with dissonant than with consonant music.

The two kinds of control film were seen by different subjects, so the test is a two-sample t-test with unequal variances.
@@code claim:control-dissonance-vs-consonance-none
g = [s in FIRST_D for s in PAPER]
T2 = {}
for k, w in (("a, control images", [0, 0, 0, 1]), ("b, control > visual alone images", [0, 0, -1, 1])):
    for v in ("dur", "zero"):
        r = T2[k, v] = b.group_test(con(w, v), aal, names, groups=g)
        b.show(r, f"reading {k}, {'released durations' if v == 'dur' else 'zero duration'}", top=4)
b.map_figure(T2["a, control images", "dur"], (-10, 5, 20, 50), "Control with dissonant > with consonant music (16 against 22 subjects)", vmax=6)
@@result control-dissonance-vs-consonance-none
@@md
## Psychophysiological interactions (Table 2B, Figure 2)
Each subject's seed is a 6 mm sphere at the highest t of dissonance > consonance within 24 mm of the paper's group peak and
inside the anatomical region (SI Appendix; claims file M4). The first level holds the interaction, the seed's time course and the
psychological variable. The interaction is (a) SPM12's, from the deconvolved seed, or (b) the product of the seed and the convolved
contrast (O9). A test on simulated data comes first, to show that both find an interaction that is there.
@@code ppi-check
rng = np.random.default_rng(seed("fig2-ppi-calcarine-right-temporal"))
d, c = b.stimulus(TIMING["A"]["dissonance"]), b.stimulus(TIMING["A"]["consonance"])
hb, h, k = b.hpf_basis(), b.spm_hrf(b.DT), np.arange(b.NSCAN) * 16 + 7
f = lambda a: a - hb @ (hb.T @ a)
X0 = np.column_stack([f(np.ones(b.NSCAN)), hb])
T_ = {(k2, s): [] for k2 in ("deconvolved", "product") for s in (0.0, 0.5)}
for strength in (0.0, 0.5):
    for _ in range(10):
        e = np.convolve(rng.normal(size=b.NSCAN * 16), np.exp(-np.arange(64) / 16))[:b.NSCAN * 16]
        x = np.convolve(e, h)[k]
        y = np.convolve(e * (0.5 + strength * (d - c)[32:]), h)[k]
        x, y = (v / v.std() + rng.normal(size=b.NSCAN) * 0.5 for v in (x, y))
        for kind, P in b.ppi_regressors(f(x - x.mean()), d - c, np.eye(b.NSCAN), X0).items():
            P = np.column_stack([f(P), X0[:, 0]])
            be, rs, *_ = np.linalg.lstsq(P, f(y), rcond=None)
            T_[kind, strength].append(be[0] / np.sqrt(rs[0] / (b.NSCAN - 4 - hb.shape[1]) * np.linalg.inv(P.T @ P)[0, 0]))
for (kind, s), t in T_.items():
    print(f"simulated, coupling changes by {s}: {kind}, t of the interaction {np.min(t):.1f} to {np.max(t):.1f} in 10 runs")
pk = pd.DataFrame({r: [R[s]["voi"][r]["t"] if r in R[s]["voi"] else np.nan for s in PAPER] for r in ("rCAL", "lMOG", "rMTG")}, index=PAPER)
dist = pd.DataFrame({r: [np.linalg.norm(R[s]["voi"][r]["peak"] - b.GROUP_PEAK[r][0]) if r in R[s]["voi"] else np.nan for s in PAPER]
                     for r in pk}, index=PAPER)
print("\nsubjects without a positive peak in reach:", pk.isna().sum().to_dict())
print("t of the subjects' peaks:\n" + pk.describe().loc[["min", "50%", "max"]].round(2).to_string())
print("distance to the group peak, mm:\n" + dist.describe().loc[["min", "50%", "max"]].round(1).to_string())
PPI = {(r, k): b.group_test([R[s][f"ppi_{r}_{k}"] for s in PAPER if f"ppi_{r}_{k}" in R[s]], aal, names)
       for r in ("rCAL", "lMOG") for k in ("deconvolved", "product")}
TMP = both("Temporal_Mid", "Temporal_Inf", "Occipital_Mid")
RMTG = tuple(np.rint(np.linalg.inv(b.AFFINE) @ [51, -70, -1, 1])[:3].astype(int))
def ppi_figure(r, paper):
    fig = plt.figure(figsize=(13, 3.9), layout="constrained")
    g = fig.add_gridspec(1, 5, width_ratios=[1, 1, 1, 1, 1.5])
    ax = [fig.add_subplot(g[0, i]) for i in range(5)]
    im = b.slices(ax[:4], PPI[r, "deconvolved"], (-10, -4, -1, 5), 6)
    fig.colorbar(im, ax=ax[:4], location="bottom", shrink=0.4, label="t, interaction by deconvolution")
    for x, (k, c) in enumerate((("deconvolved", b.BLUE), ("product", b.AQUA))):
        v = np.array([R[s][f"ppi_{r}_{k}"][RMTG] for s in PAPER if f"ppi_{r}_{k}" in R[s]])
        v = v / v.std(ddof=1)
        ax[4].scatter(x + np.linspace(-0.25, 0.25, len(v)), np.sort(v), color=c, s=18)
        ax[4].hlines(v.mean(), x - 0.3, x + 0.3, color=b.INK, lw=2)
        ax[4].hlines(paper / np.sqrt(38), x - 0.3, x + 0.3, color=b.ORANGE, lw=2, label="mean at the paper's t" if x == 0 else None)
    ax[4].axhline(0, color=b.GREY, lw=1, ls="--")
    ax[4].set_xticks([0, 1], ["deconvolved", "product"])
    ax[4].set(ylabel="interaction / SD", title="each subject at 51 -70 -1")
    ax[4].legend(frameon=False, fontsize=8)
    fig.suptitle("PPI, dissonance > consonance, seed in " + {"rCAL": "right calcarine cortex", "lMOG": "left middle occipital gyrus"}[r])
    plt.show()
def ppi_report(r, regions):
    for k in ("deconvolved", "product"):
        x = PPI[r, k]
        b.show(x, f"seed {r}, {k}", top=5)
        print(f"   t at 51 -70 -1: {x['t'][RMTG]:.2f}; (significant voxels, highest t):", {a: (v[0], round(v[1], 2)) for a, v in b.voxels_in(x, aal, names, regions).items()})
@@md
### fig2-ppi-calcarine-right-temporal
> With dissonant compared with consonant music, the right calcarine cortex is more strongly coupled with a cluster in the right
> posterior middle temporal gyrus that extends into the inferior temporal gyrus.
@@code claim:fig2-ppi-calcarine-right-temporal
ppi_report("rCAL", ["Temporal_Mid_R", "Temporal_Inf_R"])
ppi_figure("rCAL", 7.86)
@@result fig2-ppi-calcarine-right-temporal
@@md
### fig2-ppi-occipital-right-temporal
> With dissonant compared with consonant music, the left middle occipital gyrus is more strongly coupled with a cluster in the
> right posterior middle temporal gyrus that extends into the inferior temporal gyrus.
@@code claim:fig2-ppi-occipital-right-temporal
ppi_report("lMOG", ["Temporal_Mid_R", "Temporal_Inf_R"])
ppi_figure("lMOG", 6.33)
@@result fig2-ppi-occipital-right-temporal
@@md
### table2b-ppi-middle-occipital
> With dissonant compared with consonant music, both seeds (right calcarine cortex and left middle occipital gyrus) are also more
> strongly coupled with voxels in the middle occipital gyrus.
@@code claim:table2b-ppi-middle-occipital
def seeds(regions, peaks):
    for (r, k), x in PPI.items():
        print(r, k, {a: (v[0], round(v[1], 2)) for a, v in b.voxels_in(x, aal, names, regions).items()}, "t at the paper's peak", peaks[r], round(at(x, peaks[r]), 2))
PK = {"rCAL": (-42, -76, -1), "lMOG": (-48, -76, 5)}
seeds(both("Occipital_Mid"), PK)
fig, ax = plt.subplots(2, 4, figsize=(11, 6.4), layout="constrained")
for row, (r, l) in zip(ax, (("rCAL", "calcarine seed"), ("lMOG", "occipital seed"))):
    im = b.slices(row, PPI[r, "product"], (-4, -1, 5, 11), 6)
    row[0].set_ylabel(l)
fig.colorbar(im, ax=ax, shrink=0.5, label="t, interaction by product")
fig.suptitle("PPI, dissonance > consonance, both seeds: no significant cluster")
plt.show()
@@result table2b-ppi-middle-occipital
@@md
### table2b-ppi-left-temporal
> For both seeds the coupling that increases with dissonant music also includes the left middle temporal gyrus, in the cluster
> whose peak is in the left middle occipital gyrus.
@@code claim:table2b-ppi-left-temporal
seeds(["Temporal_Mid_L", "Temporal_Inf_L"], PK)
fig, ax = plt.subplots(figsize=(7, 3.4), layout="constrained")
paper_t = {"rCAL": 5.40, "lMOG": 5.77}
for i, (r, k) in enumerate(PPI):
    i_ = tuple(np.rint(np.linalg.inv(b.AFFINE) @ np.r_[PK[r], 1])[:3].astype(int))
    v = np.array([R[s][f"ppi_{r}_{k}"][i_] for s in PAPER if f"ppi_{r}_{k}" in R[s]])
    v = v / v.std(ddof=1)
    ax.scatter(i + np.linspace(-0.25, 0.25, len(v)), np.sort(v), color=b.BLUE, s=16)
    ax.hlines(v.mean(), i - 0.3, i + 0.3, color=b.INK, lw=2, label="mean" if i == 0 else None)
    ax.hlines(paper_t[r] / np.sqrt(38), i - 0.3, i + 0.3, color=b.ORANGE, lw=2, label="mean at the paper's t" if i == 0 else None)
ax.axhline(0, color=b.GREY, lw=1, ls="--")
ax.set_xticks(range(4), [f"{'calcarine' if r == 'rCAL' else 'occipital'} seed\n{k}" for r, k in PPI])
ax.set(ylabel="interaction / SD", title="Each subject at the peak of the paper's left cluster")
ax.legend(frameon=False, fontsize=8)
plt.show()
@@result table2b-ppi-left-temporal
@@md
## Dynamic causal modelling (Table 2C)
Two regions, left middle occipital gyrus (lMOG) and right middle temporal gyrus (rMTG), with dissonance as the modulatory input. The
paper does not state the driving input. The SI Appendix says "Extrinsic parameters were not estimated", which reads as a model
without a driving input (claims file O10, reading a). SPM12 then estimates a stochastic DCM, with random fluctuations of
the neuronal states, and that is the reading adopted. For the structure, reading (a) is adopted: dissonance was included "allowing
it to change any connection in the model" (SI Appendix, DCM analysis), so each model has the connections its name gives. VOIs are
the subjects' own peaks, as in the PPI. All are assumptions, and the other readings are shown.

`sdcm.py` and `dcm.py` are ports of SPM12's estimation to Python, as SPM12 needs MATLAB. They could not be compared with SPM12's own output. Instead,
runs are simulated from each model first, and the three models are fitted to them.
@@code dcm-check
t0 = time.time()
diss = {v: b.stimulus(TIMING[v]["dissonance"])[32:] for v in "AB"}
film = {v: sum(b.stimulus(TIMING[v][c])[32:] for c in b.CONDS) for v in "AB"}
inputs = {v: dcm.Inputs(film[v], diss[v]) for v in "AB"}
rng = np.random.default_rng(seed("table2c-dcm-feedback-model-wins", 3))
NSIM, X0 = 4, np.column_stack([np.ones(b.NSCAN), b.hpf_basis()])
true = {1: 0.3, 2: 0.3, 3: 0.2}
sim = {(m, n): sdcm.simulate({c: 0.2 for c in dcm.CONN[m]}, {c: true[m] for c in dcm.CONN[m]}, diss["A"], rng) for m in (1, 2, 3) for n in range(NSIM)}
SR = sdcm.estimate_all([((m, n, k), dcm.CONN[k], dcm.CONN[k], y, diss["A"]) for (m, n), y in sim.items() for k in (1, 2, 3)])
sim2 = {}
for m in (1, 2, 3):
    M = dcm.Model(dcm.CONN[m], dcm.CONN[m], [0, 1])
    p = np.array([0.2 if (q[0] == "A" and q[1] != q[2]) or q[0] == "B" else 0.15 if q[0] == "C" else 0.0 for q in M.par])
    y = dcm.predict(M, p[None], inputs["A"])[0]
    for n in range(8):
        sim2[m, n] = y + rng.normal(size=y.shape) * y.std(0)
DR = dcm.estimate_all([((m, n, k), dcm.Model(dcm.CONN[k], dcm.CONN[k], [0, 1]), y, X0, inputs["A"]) for (m, n), y in sim2.items() for k in (1, 2, 3)])
for label, D_, reps in (("stochastic, no driving input", SR, NSIM), ("deterministic, film drives both", DR, 8)):
    print(label)
    for m in (1, 2, 3):
        L = np.array([[D_[m, n, k]["F"] for k in (1, 2, 3)] for n in range(reps)])
        B = [v for n in range(reps) for q, v in D_[m, n, m]["Ep"].items() if q[0] == "B"]
        print(f"  simulated from model {m}: model with most evidence {dict(pd.Series(L.argmax(1) + 1).value_counts())}; between models 1 and 2 "
              f"alone {dict(pd.Series(L[:, :2].argmax(1) + 1).value_counts())}; modulation {np.mean(B):.2f} "
              f"(simulated {true[m] if D_ is SR else 0.2})")
print(f"{time.time() - t0:.0f} s")
@@code dcm-fit
t0 = time.time()
def series(s, vo):
    return np.column_stack([R[s]["voi"][r + vo]["y"] for r in ("lMOG", "rMTG")])
STRUCT = {"a": lambda k: dcm.CONN[k], "b": lambda k: dcm.BOTH}
jobs = [((s, vo, st, k), STRUCT[st](k), dcm.CONN[k], series(s, vo), diss[version[s]])
        for s in PAPER for vo in ("", "_fixed") for st in "ab" for k in (1, 2, 3) if (st, k) != ("b", 3)]
S = sdcm.estimate_all(jobs)
S.update({(s, vo, "b", 3): S[s, vo, "a", 3] for s in PAPER for vo in ("", "_fixed")})      # model 3 is the same in both
print(f"stochastic DCM: {len(jobs)} fits in {time.time() - t0:.0f} s, without a finite free energy: {sum(not np.isfinite(r['F']) for r in S.values())}")
t0 = time.time()
DRIVE = {"lMOG": [0], "rMTG": [1], "both": [0, 1]}
jobs = [((s, vo, dr, st, k), dcm.Model(STRUCT[st](k), dcm.CONN[k], c), series(s, vo), R[s]["x0"], inputs[version[s]])
        for s in PAPER for vo in ("", "_fixed") for dr, c in DRIVE.items() for st in "ab" for k in (1, 2, 3)]
DET = dcm.estimate_all(jobs)
print(f"deterministic DCM: {len(jobs)} fits in {time.time() - t0:.0f} s, without a finite free energy: {sum(not np.isfinite(r['F']) for r in DET.values())}")
def compare(get, rng):
    """Random effects comparison and the averages of the modulation B and the connection A from rMTG to lMOG."""
    L = np.array([[get(s, k)["F"] for k in (1, 2, 3)] for s in PAPER])
    r, xp, g = dcm.bms(L, rng)
    avg = lambda p: float(np.mean([sum(g[i, k - 1] * get(s, k)["Ep"].get((p, 0, 1), 0.0) for k in (1, 2, 3)) for i, s in enumerate(PAPER)]))
    one = lambda p: np.array([get(s, 1)["Ep"][p, 0, 1] for s in PAPER])
    return {"L": L, "r": r, "xp": xp, "exact": dcm.exceedance(r * (len(PAPER) + 3)), "B": avg("B"), "A": avg("A"), "B1": one("B"), "A1": one("A")}
CL = "table2c-dcm-feedback-model-wins"
MAIN = [compare(lambda s, k: S[s, "", "a", k], np.random.default_rng(seed(CL, a))) for a in (0, 1000, 2000, 3000, 4000)]
r1, r2 = np.random.default_rng(seed(CL, 1)), np.random.default_rng(seed(CL, 2))
READ = {("none (stochastic)", "own peak", "a"): MAIN[0]}
for vo, st in (("", "b"), ("_fixed", "a"), ("_fixed", "b")):
    READ["none (stochastic)", "table S5" if vo else "own peak", st] = compare(lambda s, k: S[s, vo, st, k], r1)
for vo, dr, st in itertools.product(("", "_fixed"), DRIVE, "ab"):
    READ[dr, "table S5" if vo else "own peak", st] = compare(lambda s, k: DET[s, vo, dr, st, k], r2)
@@md
### table2c-dcm-feedback-model-wins
> Of three models of how dissonance changes the coupling of right middle temporal gyrus and left middle occipital gyrus, the one
> with a connection from temporal to occipital cortex (feedback) has the most evidence.
@@code claim:table2c-dcm-feedback-model-wins
m = MAIN[0]
print("adopted reading: no driving input (stochastic), own peaks, structure a. Models 1, 2, 3:")
print("  expected probability", m["r"].round(4), "| paper", [0.6874, 0.1499, 0.1627])
print("  exceedance probability under the five seeds:")
for a, x in zip((0, 1000, 2000, 3000, 4000), MAIN):
    print(f"    seed + {a}: {x['xp'].round(5)}, highest: model {x['xp'].argmax() + 1}")
print("  exceedance without sampling", m["exact"].round(5), "| paper", [0.9104, 0.0350, 0.0546])
d12 = m["L"][:, 0] - m["L"][:, 1]
print(f"  subjects with most evidence for models 1, 2, 3: {np.bincount(m['L'].argmax(1), minlength=3)}; log evidence of model 1 minus model 2: "
      f"median {np.median(d12):.0f}, quartiles {np.percentile(d12, 25):.0f} and {np.percentile(d12, 75):.0f}; positive in {(d12 > 0).sum()} of {len(d12)}")
rows = [[*k, *v["r"].round(3), *v["xp"].round(3), int(v["xp"].argmax() + 1)] for k, v in READ.items()]
print("\n" + pd.DataFrame(rows, columns=["driving input", "VOI", "structure", "r1", "r2", "r3", "xp1", "xp2", "xp3", "best"]).to_string(index=False))
fig, ax = plt.subplots(1, 2, figsize=(12, 4.8), layout="constrained", width_ratios=[1, 1.5])
ax[0].bar(np.arange(len(d12)), np.sort(d12), color=np.where(np.sort(d12) > 0, b.BLUE, b.ORANGE))
ax[0].axhline(0, color=b.INK, lw=1)
ax[0].set_yscale("symlog", linthresh=10)
ax[0].set(xlabel="subjects, sorted", ylabel="log evidence, model 1 minus model 2", title="Adopted reading: blue for model 1, orange for model 2")
y = np.arange(len(READ))
for j, (c, l) in enumerate(((b.BLUE, "1, rMTG to lMOG"), (b.ORANGE, "2, lMOG to rMTG"), (b.AQUA, "3, both"))):
    ax[1].scatter([v["xp"][j] for v in READ.values()], y, color=c, s=46, label="model " + l, zorder=3)
ax[1].axvspan(0.9104 - 0.091, 1.0, color=b.BLUE, alpha=0.15, lw=0, label="paper, model 1")
ax[1].set_yticks(y, [f"{a}, {v}, {s}" for a, v, s in READ], fontsize=8)
ax[1].invert_yaxis()
ax[1].set(xlabel="exceedance probability", xlim=(-0.03, 1.03), title="Every reading (driving input, VOI, structure)")
ax[1].legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1, 1))
plt.show()
@@result table2c-dcm-feedback-model-wins
@@md
### dcm-modulation-negative
> Averaged over models, dissonance has a negative modulatory effect (-0.0002) on the connection from right middle temporal to left
> middle occipital gyrus, whose intrinsic strength is positive (0.0189).
@@code claim:dcm-modulation-negative
rows = [[*k, v["B"], v["A"], v["B1"].mean(), v["A1"].mean()] for k, v in READ.items()]
T = pd.DataFrame(rows, columns=["driving input", "VOI", "structure", "B, all models", "A, all models", "B, model 1", "A, model 1"])
print("reading a: average over the three models; reading b: model 1 only. Hz. Paper: B = -0.0002, A = 0.0189\n" + T.round(4).to_string(index=False))
B1, A1 = m["B1"], m["A1"]
ok = lambda B, A: abs(B + 0.0002) <= 0.00005 and abs(A - 0.0189) <= 0.00189
print("adopted reading, both within tolerance:", {"a": ok(m["B"], m["A"]), "b": ok(B1.mean(), A1.mean())})
print(f"model 1, modulation over subjects: mean {B1.mean():.4f}, SD {B1.std(ddof=1):.4f}, negative in {(B1 < 0).sum()} of {len(B1)}, "
      f"t = {stats.ttest_1samp(B1, 0).statistic:.2f}, p = {stats.ttest_1samp(B1, 0).pvalue:.2g}")
fig, ax = plt.subplots(figsize=(6.6, 3.8), layout="constrained")
for x, (v, l) in enumerate(((A1, "intrinsic A"), (B1, "modulation B"))):
    ax.scatter(x + np.linspace(-0.25, 0.25, len(v)), np.sort(v), color=b.BLUE, s=22)
    ax.hlines(v.mean(), x - 0.32, x + 0.32, color=b.INK, lw=2, label="mean here" if x == 0 else None)
ax.hlines([0.0189, -0.0002], [-0.32, 0.68], [0.32, 1.32], color=b.ORANGE, lw=2, label="paper")
ax.axhline(0, color=b.GREY, lw=1, ls="--")
ax.set_xticks([0, 1], ["intrinsic connection", "modulation by dissonance"])
ax.set(ylabel="Hz", title="rMTG to lMOG, model 1, each subject (adopted reading)")
ax.legend(frameon=False, fontsize=8)
plt.show()
print(f"whole notebook: {(time.time() - started) / 60:.1f} min")
@@result dcm-modulation-negative
E
cat > dev.py <<'E'
# run the code cells as a script with cached heavy steps
import sys,os,re,pickle,time,traceback
E_="entries/bravo-2024"; sys.path.insert(0,E_)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W=os.environ["TMPDIR"]+"/w/"; out=W+"nb/fig/"; os.makedirs(out,exist_ok=True)
txt=open(W+"nb/cells1.txt").read()+open(W+"nb/cells2.txt").read()
cells=[(h.split(None,1),b) for h,b in re.findall(r"@@([^\n]*)\n(.*?)(?=^@@|\Z)",txt,re.S|re.M)]
G={"__name__":"nb"}; cur=[""]; n=[0]
def show(*a): plt.savefig(out+re.sub("[^a-z0-9]","-",cur[0])+f"-{n[0]}.png"); n[0]+=1; plt.close("all")
plt.show=show; only=sys.argv[1]; skip=sys.argv[2:]
O,_,_=pickle.load(open(W+"O.pkl","rb")); P=pickle.load(open(W+"P.pkl","rb")); O[12]["beta_shift"]=P[12]["sh6"]; O[42]["beta_shift"]=P[42]["sh-4"]; del P
for h,c in cells:
    if h[0]!="code": continue
    t=h[1]; cur[0]=t.replace("claim:","")
    if t in("setup","behaviour","group","ppi-check") or re.search(only,t):
        if t=="ppi-check" and "ppi" not in only: continue
        t0=time.time()
        if t in skip: continue
        print("=====",t)
        try: exec(compile(c,t,"exec"),G)
        except Exception: traceback.print_exc()
        if t=="setup": G["R"]=O; G["version"]={**G["ratings"].version.to_dict(),**{s:v for s,(v,_) in G["archive"].items()}}
        print("-- %.1f s"%(time.time()-t0),flush=True)
E
python3 - <<'E'
import re
for f in("cells1.txt","cells2.txt"):
    t=open(f).read(); print(f,len(re.findall("^@@code",t,re.M)),len(re.findall("^@@result",t,re.M)))
E
cd ..; (v/bin/python nb/dev.py "link|finding|sanity|valence|table1" > o5.txt 2>&1) & (v/bin/python nb/dev.py "fig1c|consonance-over|fig1a|fig1b|consonance-vis|table2a|attention|fig1d|tables6|control-diss" > o6.txt 2>&1) & wait; cat o5.txt; date -u
```

```
cells1.txt 10 3
cells2.txt 31 26
===== setup
ds006564 snapshot 1.0.1: 564 files, 12.83 GB
-- 7.0 s
===== sanity
natkandinski_bold.json          43
natkandinski_bold.nii.gz        43
natpov_bold.json                43
natpov_bold.nii.gz              43
natrestpendulous_bold.json      43
natrestpendulous_bold.nii.gz    43
natrorschach_bold.json          43
natrorschach_bold.nii.gz        43
natseti_bold.json               43
natseti_bold.nii.gz             43
nattunnel_bold.json             43
nattunnel_bold.nii.gz           43
T1w.nii.gz                      43
files outside the subject folders: ['CHANGES', 'dataset_description.json', '.gitattributes', 'README.txt', '.datalad/config']
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/o6.txt | cut -c1-330; ls $TMPDIR/w/nb/fig
```

```
===== setup
ds006564 snapshot 1.0.1: 564 files, 12.83 GB
-- 7.0 s
===== behaviour
paper's subjects with all three ratings: 37 of 38; missing: [28]
-- 0.0 s
===== group
dissonance first: 16 subjects; consonance first: 22
-- 0.0 s
===== claim:fig1c-dissonance-visual-cortex
Traceback (most recent call last):
  File "/tmp/claude-1001/w/nb/dev.py", line 20, in <module>
    try: exec(compile(c,t,"exec"),G)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "claim:fig1c-dissonance-visual-cortex", line 3, in <module>
  File "group", line 14, in variants
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 367, in map
    return self._map_async(func, iterable, mapstar, chunksize).get()
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 774, in get
[... 227 more lines not kept]
```

**Agent**

Those errors came from my test runner (pickling), not the notebook. The group tests are fast enough to run without a pool, so I'm removing it and running the remaining cells in two parallel parts.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python3 - <<'E'
t=open("cells2.txt").read()
t=t.replace('''def _test(a):
    w, v = a
    return b.group_test(con(w, *VARIANTS[v]), aal, names)
''','').replace('''    keys = [k for k in VARIANTS if k not in skip]
    with b.mp.get_context("fork").Pool(4) as p:
        out = dict(zip(keys, p.map(_test, [(w, k) for k in keys], chunksize=1)))
''','''    out = {k: b.group_test(con(w, *v), aal, names) for k, v in VARIANTS.items()}
''').replace("def variants(w, regions=(), skip=()):","def variants(w, regions=()):")
open("cells2.txt","w").write(t)
d=open("dev.py").read()
d=d.replace('''        if t=="setup": G''','''        if t=="setup":
            E1=pickle.load(open(W+"E.pkl","rb")); s_=G["sdcm"]; real=s_.estimate_all
            s_.estimate_all=lambda j,**k: {q[0]:E1[q[0][0]][q[0][1:]] for q in j} if len(j)>300 else real(j,**k)
        if t=="setup": G''').replace('''"ppi" not in only''','''"ppi" not in only and "dcm" not in only''')
open("dev.py","w").write(d)
E
cd ..; (v/bin/python nb/dev.py "fig1c|consonance-over|fig1a|fig1b|consonance-vis|table2a|attention|ppi" > o6.txt 2>&1) & (v/bin/python nb/dev.py "dcm" > o7.txt 2>&1) & wait; cut -c1-400 o6.txt; date -u
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/o7.txt | cut -c1-300; ls $TMPDIR/w/nb/fig
```

```
===== setup
ds006564 snapshot 1.0.1: 564 files, 12.83 GB
-- 5.8 s
===== behaviour
paper's subjects with all three ratings: 37 of 38; missing: [28]
-- 0.0 s
===== group
dissonance first: 16 subjects; consonance first: 22
-- 0.0 s
===== claim:fig1c-dissonance-visual-cortex
               variant  n  significant clusters  largest k its p  highest t  Occ_Inf_L  Occ_Inf_R  Occ_Mid_L  Occ_Mid_R  Occ_Sup_L  Occ_Sup_R  Calc_L  Calc_R
                  main 38                     0         29  0.19       4.36          0          0          0          0          0          0       0       0
         zero duration 38                     0         12  0.73       4.94          0          0          0          0          0          0       0       0
          visual block 38                     0         21  0.37       4.34          0          0          0          0          0          0       0       0
           first slice 38                     0         18  0.47       4.16          0          0          0          0          0          0       0       0
          no whitening 38                     0         30  0.18       4.40          0          0          0          0          0          0       0       0
       clock corrected 38                     0         21  0.37       4.33          0          0          0          0          0          0       0       0
without sub-12, sub-42 36                     0         18  0.47       4.26          0          0          0          0          0          0       0       0
                all 43 43                     0          4  0.98       3.57          0          0          0          0          0          0       0       0

[... 291 more lines not kept]
```

```
===== setup
ds006564 snapshot 1.0.1: 564 files, 12.83 GB
-- 6.0 s
===== behaviour
paper's subjects with all three ratings: 37 of 38; missing: [28]
-- 0.0 s
===== group
dissonance first: 16 subjects; consonance first: 22
-- 0.0 s
===== ppi-check
simulated, coupling changes by 0.0: deconvolved, t of the interaction -1.8 to 2.0 in 10 runs
simulated, coupling changes by 0.5: deconvolved, t of the interaction 10.5 to 15.6 in 10 runs
simulated, coupling changes by 0.0: product, t of the interaction -1.7 to 1.5 in 10 runs
simulated, coupling changes by 0.5: product, t of the interaction 8.1 to 16.3 in 10 runs

subjects without a positive peak in reach: {'rCAL': 0, 'lMOG': 0, 'rMTG': 0}
t of the subjects' peaks:
     rCAL  lMOG  rMTG
min  0.36  0.96  0.24
50%  1.91  2.33  2.22
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; cat > mont.py <<'E'
import sys,math
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
o,c,*f=sys.argv[1:]; c=int(c); r=math.ceil(len(f)/c)
I=[plt.imread(x) for x in f]; w=max(i.shape[1] for i in I); H=[max(i.shape[0] for i in I[k*c:k*c+c]) for k in range(r)]
fig=plt.figure(figsize=(c*w/100,sum(H)/100),dpi=100); y=sum(H)
for k in range(r):
    y-=H[k]
    for j,i in enumerate(I[k*c:k*c+c]): fig.figimage(i,j*w,y)
fig.savefig(o)
E
cd fig; P="../../v/bin/python ../mont.py"
$P ../m1.png 2 link-fig*.png finding-clock-2.png finding-pre*.png table1-val*.png table1-mean*.png valence-diss*cons*.png valence-diss*vis*.png valence-linear*.png
$P ../m2.png 1 fig1c-dissonance-visual-cortex-0.png fig1c-dissonance-visual-cortex-1.png fig1c-dissonance-pri*.png consonance-over*.png fig1a*.png
$P ../m3.png 1 fig1b-dissonance-over*.png table2a-dissonance-att*.png fig1d*.png tables6-control-diss*.png fig2-ppi-calc*.png
$P ../m4.png 1 table2b-ppi-mid*.png table2b-ppi-left*.png table2c*.png dcm-mod*.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/m1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/m2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/m3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/m4.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent**

Plots are readable and agree with the numbers. Now I'm writing the prose, results and summary, then starting the full clean run.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python3 - <<'E'
p="entries/bravo-2024/bravo.py"; s=open(p).read()
s=s.replace('''def list_files():
    """All files of the pinned snapshot, name -> record (size, id, urls)."""''','''def list_files(tag=TAG):
    """All files of a snapshot (the pinned one), name -> record (size, id, urls)."""''').replace("% (DATASET, TAG))","% (DATASET, tag))")
open(p,"w").write(s)
t=open("cells1.txt").read()
t=t.replace('''hdr = nib.Nifti1Header(b.zlib''','''old = b.list_files("1.0.0")
changed = [n for n in files if n not in old or old[n]["id"] != files[n]["id"]]
print("files that differ from snapshot 1.0.0:", pd.Series([n.split("_")[-1] for n in changed]).value_counts().to_dict())
hdr = nib.Nifti1Header(b.zlib''',1)
t=t.replace("description {hdr","header text {hdr")
t=t.replace("import zlib\n\nimport matplotlib","import zlib\n\nimport matplotlib",1)
open("cells1.txt","w").write(t)
t=open("cells2.txt").read()
t=t.replace('''{dict(pd.Series(L.argmax(1) + 1).value_counts())}''','''{pd.Series(L.argmax(1) + 1).value_counts().to_dict()}''').replace('''{dict(pd.Series(L[:, :2].argmax(1) + 1).value_counts())}''','''{pd.Series(L[:, :2].argmax(1) + 1).value_counts().to_dict()}''')
t=t.replace("ok = lambda B, A: abs(B + 0.0002) <= 0.00005 and abs(A - 0.0189) <= 0.00189","ok = lambda B, A: bool(abs(B + 0.0002) <= 0.00005 and abs(A - 0.0189) <= 0.00189)")
t=t.replace("{x['xp'].round(5)}","{[float(round(v, 5)) for v in x['xp']]}").replace('''m["exact"].round(5)''','''[float(round(v, 5)) for v in m["exact"]]''')
t=t.replace('''print("paper: F(1, 5.263) = 15.289, p < 0.001")''','''x = np.vstack([have[RC].values, [3, 2, 1]]) @ np.array([1, 0, -1])
print(f"with sub-28 at 3, 2, 1 (see the first claim): F(1, 37) = {stats.ttest_1samp(x, 0).statistic ** 2:.2f}, sum of squares of the contrast {len(x) * x.mean() ** 2 / 2:.2f}")
print("paper: F(1, 5.263) = 15.289, p < 0.001")''')
t=t.replace('''    ax.axhline''','''    ax.axhline''')
t=t.replace('''ax.set(xlabel=f"rating, {hi} minus {lo}"''','''ax.margins(y=0.2)
    ax.set(xlabel=f"rating, {hi} minus {lo}"''')
open("cells2.txt","w").write(t)
E
cat > head.md <<'E'
# Reproducing Bravo et al. (2024) from OpenNeuro ds006564

**Paper.** Bravo F, Glogowski J, Stamatakis EA, Herfert K (2024). Dissonant music engages early visual processing. *PNAS*.
[doi:10.1073/pnas.2320378121](https://doi.org/10.1073/pnas.2320378121). The claims file was written from the article as served by
PubMed Central (PMC11287129) and the SI Appendix. This attempt read the same texts. The paper links no analysis code.

**Dataset.** [OpenNeuro ds006564](https://openneuro.org/datasets/ds006564/versions/1.0.1), snapshot 1.0.1
([doi:10.18112/openneuro.ds006564.v1.0.1](https://doi.org/10.18112/openneuro.ds006564.v1.0.1)). The paper cites no version of it (its
data statement names figshare). 1.0.1 is pinned as the most recent of the two published snapshots. The functional images and their sidecars
are the same files in 1.0.0; the data check prints what differs.

**Outside inputs.** The dataset has no condition labels, onsets or ratings. They come from
- the authors' figshare archive, [10.6084/m9.figshare.21345240.v1](https://doi.org/10.6084/m9.figshare.21345240.v1), which the paper names: the
  onsets and durations of each subject and which 38 subjects the paper used. It is read by byte ranges;
- the General Behavioural Table that the dataset's README links to (a Google Sheet, without a version): ratings, order and sex. The
  data check prints a hash of the columns used;
- the AAL atlas (`brainspaces/aal116`, commit 17d4249), for the region names of the paper's tables.

The images analysed are the dataset's. Two link claims test the match.

**Random numbers.** Seeds come from the claim ids. Only the exceedance probabilities of the DCM comparison, the simulations that check the PPI and DCM
code, and the placement of points in one plot use them.

| Claim | Data | Status |
|---|---|---|
| link-figshare-subjects, link-ratings-subjects | with inputs | tested |
| table1 (2 claims), valence (4 claims) | with inputs | tested |
| fig1c-dissonance-visual-cortex, fig1c-dissonance-primary-visual-cortex, consonance-over-dissonance-none | with inputs | tested |
| fig1a-consonance-auditory-cortex, fig1b-dissonance-auditory-cortex, fig1b-dissonance-over-visual-occipital, consonance-visual-cortex-none | with inputs | tested |
| table2a-dissonance-attention-salience, table2a-dissonance-precentral, attention-salience-absent-for-consonance | with inputs | tested |
| fig1d-tom-over-control | with inputs | tested |
| tables6-control-dissonance-auditory-only, tables6-control-consonance-auditory, control-dissonance-vs-consonance-none | with inputs | tested |
| fig2-ppi-calcarine-right-temporal, fig2-ppi-occipital-right-temporal, table2b-ppi-middle-occipital, table2b-ppi-left-temporal | with inputs | tested |
| table2c-dcm-feedback-model-wins, dcm-modulation-negative | with inputs | tested, under assumptions |

None is blocked.
E
cat > results.md <<'E'
@link-figshare-subjects
**Result: reproduced.** For all 38 subjects of the archive the dataset subject of the same number is the best match, and its first and last volumes differ by
at most 0.0025% of the brain's mean signal. The nearest other subject differs by at least 110%. The runs have 403 volumes in both. No run is in the dataset twice.
@link-ratings-subjects
**Result: reproduced.** Every subject has one row, the order agrees with the authors' timing file for 38 of 38, and the 38 include 20 and 18 subjects of the two sex
codes, as the paper's 20 male and 18 female. The order is the only per-subject property that both sources hold, so this supports the match of the
ratings and does not prove it. One of the 38, sub-28, has no ratings.
@clock
Most subjects' visual responses are within one volume of the others', and the auditory response follows the released onsets (best shift -2 s, r 0.26 against 0.25 as
released). sub-12 is two volumes late and sub-42 two volumes early. Neither offset is corrected in the released onsets. The table
linked from the README says that the paradigm of sub-12 started three scans late; for sub-42 the offset is measured here only. In sub-4, sub-22, sub-33 and sub-39 the
correlation is below 0.25 at every shift, so their clock could not be established this way. The claims are tested with the onsets as released, and
with sub-12 and sub-42 corrected (by 6 s, the three scans of the table, and by -4 s) or left out.
@table1-valence-condition-effect
**Result: reproduced.** Wilks' lambda is 0.523, F(2, 35) = 15.98, p = 1.2e-05, in the 37 subjects with ratings. The paper has 0.509 and F(2, 36) = 17.348, from 38. Its
means, SDs, lambda and F all follow exactly when the missing subject's ratings are 3, 2 and 1 (dissonance, visual alone, consonance), and no other ratings
give its means. So the other 37 ratings are the paper's, and the table lacks one subject's.
@table1-mean-ratings
**Result: reproduced.** The means are 3.054, 2.703 and 2.189 (paper 3.052, 2.684, 2.157), all within tolerance. The SDs are 0.815, 0.618 and 0.967 (paper 0.804,
0.620, 0.973). All three also hold with every rated subject of the dataset.
@valence-dissonant-vs-consonant
**Result: reproduced.** The dissonant rating is higher by 0.865 (paper 0.895, tolerance 0.0895), corrected p = 4.8e-06. Cohen's d (0.94 or 0.97) is also within
tolerance. The difference has the same sign in both orders (0.67 and 1.12).
@valence-dissonant-vs-visual-alone
**Result: reproduced.** The dissonant rating is higher by 0.351 (paper 0.368, tolerance 0.0368), corrected p = 0.022 (paper 0.013). This is reading (a), the
difference of the means. Cohen's d (0.47 or 0.49) is outside the tolerance, so the printed "d" is the difference.
@valence-consonant-vs-visual-alone
**Result: reproduced.** The consonant rating is lower by 0.514 (paper 0.526, tolerance 0.0526), corrected p = 0.0020. This is reading (a). Cohen's d (0.61 or 0.63) is
outside the tolerance. The paper prints p < 0.001, which is not reached here.
@valence-linear-trend
**Result: reproduced.** The linear contrast has F(1, 36) = 32.86, p = 1.6e-06, and the means fall in the stated order (3.054, 2.703, 2.189). The quadratic
contrast is not significant (p = 0.45). The printed F(1, 5.263) = 15.289 is not matched by this contrast.
@fig1c-dissonance-visual-cortex
**Result: not reproduced.** No cluster is significant. The largest (29 voxels, mostly left middle occipital gyrus, peak t = 4.36) has p = 0.19. The paper's clusters have
peak t of 5.70 and 5.51; here t is 3.33 and 4.30 at the same coordinates. No variant gives a significant cluster, neither other event models nor clock
corrections nor all 43 subjects (smallest p 0.18). So there is a weak effect at the paper's locations that does not pass its threshold.

The effect depends on the order of the films. In the 22 subjects who saw the dissonant film second there are two large visual clusters (167 and 133 voxels, p = 1.2e-05 and 8.5e-05). In the
16 who saw it first there is none, and the mean contrast at the paper's peaks is near zero (-0.02 and 0.06). Over all subjects the second film gives a larger visual
response than the first (329 voxels, p = 1.7e-08), whatever its music. As more subjects saw the dissonant film second, part of the effect of dissonance over consonance in
this sample is an effect of order.
@fig1c-dissonance-primary-visual-cortex
**Result: not reproduced.** No calcarine voxel is in a significant cluster, in the main analysis or any variant. The highest t in the region is 3.75 on the right and 3.30 on
the left, and the only cluster with calcarine voxels has 6 (p = 0.94). The subjects who saw the dissonant film second show it on both sides (23 and 74 voxels), those who saw it first do not.
@consonance-over-dissonance-none
**Result: reproduced.** No cluster is significant. The largest has 3 voxels (p = 0.99), and the highest t is 3.71. No variant gives a significant cluster (smallest p 0.80). The
same test finds no effect in the other direction either, so this absence says little about a difference between the two directions.
@fig1a-consonance-auditory-cortex
**Result: reproduced.** Superior temporal and Heschl's gyrus respond on both sides (353, 448, 40 and 42 voxels; peak t 9.70 right and 9.87 left), under every variant. The
auditory clusters are larger than the paper's, and there are four more significant clusters that Table 2A does not list, in frontal cortex, white matter and the striatum.
@fig1b-dissonance-auditory-cortex
**Result: reproduced.** Superior temporal and Heschl's gyrus respond on both sides (339, 501, 38 and 45 voxels; peak t 12.12 left and 9.03 right), under every variant.
@fig1b-dissonance-over-visual-occipital
**Result: reproduced.** Reading (a) is met: both calcarine cortices (77 and 68 voxels) and each occipital gyrus on at least one side respond. Reading (b) is not, as the right inferior
occipital gyrus has no voxel in a significant cluster (highest t 3.93). Reading (a) holds under every variant.
@consonance-visual-cortex-none
**Result: reproduced.** No voxel of a significant cluster lies in the occipital gyri or the calcarine cortex. The highest t are 3.78 (left middle occipital), 3.62 (left inferior occipital) and
3.55 (left calcarine). This holds in every variant with the paper's subjects. With all 43 subjects of the dataset it does not: 50 voxels of the left inferior and 20 of the
left middle occipital gyrus respond. The direct test of dissonance against consonance finds no difference in these regions.
@table2a-dissonance-attention-salience
**Result: reproduced.** All eight regions respond, under both readings of the prefrontal region. Some have few voxels: 2 in the left inferior frontal gyrus, 3 in the left insula and 3 in the
right medial prefrontal cortex (reading a). With events of zero duration or visual alone as one block, six or seven of eight respond.
@table2a-dissonance-precentral
**Result: reproduced.** The left precentral gyrus (62 voxels) and the left supplementary motor area (61) both respond. They do not form the one cluster of Table 2A: 54 of the precentral voxels are
in a cluster of their own, and the supplementary motor area belongs to a large cluster (1196 voxels) with its peak in white matter, which holds the other 8. With events
of zero duration neither responds.
@attention-salience-absent-for-consonance
**Result: not reproduced.** The insula responds to the film with consonant music, with 23 voxels on the right (highest t 5.18) and 4 on the left. This holds with every variant of the event model, and on the right
in all variants. Of the right voxels 22 belong to the auditory cluster, which reaches the insula. The rest of the claim holds: no voxel in left parietal cortex or right medial prefrontal cortex
(reading a). Reading (b) has 3 voxels in the right middle frontal gyrus. The right inferior frontal gyrus, which the sentence does not list, also responds (69 voxels), and the anterior
cingulate does not. For dissonance the paper itself counts a single voxel of the right insula as a response.
@fig1d-tom-over-control
**Result: reproduced.** With the inferior parietal gyrus in the mask, or with no mask, all four regions respond under both contrasts. With the mean of both conditions and the wider mask they
have 8, 15, 130 and 26 voxels. In the narrower mask (O7, reading a), which leaves the inferior parietal gyrus out, both supramarginal gyri respond. The control film was
always the last, and the whole brain map has very large visual and frontal clusters, so the contrast also holds the effect of repetition.
@tables6-control-dissonance-auditory-only
**Result: reproduced.** In 16 subjects two clusters are significant, one on each side, with superior temporal (230 and 213 voxels) and Heschl's gyrus (31 and 30). No voxel of them lies in visual cortex,
where the highest t is 2.19. This holds in every variant.
@tables6-control-consonance-auditory
**Result: reproduced.** In 22 subjects superior temporal (143 and 192 voxels) and Heschl's gyrus (23 and 38) respond on both sides, in every variant.
@control-dissonance-vs-consonance-none
**Result: reproduced.** No cluster is significant in either reading. The largest has 17 voxels (p = 0.49) for the control images and 3 (p = 0.99) for the control > visual alone images.
The test compares 16 with 22 subjects, so it has less power than the tests within subjects.
@fig2-ppi-calcarine-right-temporal
**Result: not reproduced.** No cluster is significant, with the interaction from the deconvolved seed (largest 3 voxels, p = 0.99) or as a product (24 voxels, p = 0.23). At the paper's location t is -0.98 and
0.48, where the paper has 7.86. The same code finds a simulated interaction with t of 8 to 16 in single subjects, and none where there is none.
@fig2-ppi-occipital-right-temporal
**Result: not reproduced.** No cluster is significant (deconvolved 7 voxels, p = 0.91; product 42 voxels, p = 0.052, in the right superior and middle occipital gyrus). At the paper's location t is 0.64 and
-0.03, where the paper has 6.33.
@table2b-ppi-middle-occipital
**Result: not reproduced.** The middle occipital gyrus is in no significant cluster, for either seed or either form of the interaction. The highest t is 4.46, on the right with the calcarine seed. At
the peaks of the paper's left clusters t is 0.94 to 1.68 (paper 5.40 and 5.77).
@table2b-ppi-left-temporal
**Result: not reproduced.** The left middle temporal gyrus is in no significant cluster. The highest t there is 2.29 with the calcarine seed and 3.20 with the occipital seed.
@table2c-dcm-feedback-model-wins
**Result: partially reproduced, resting on assumptions.** Under the adopted reading model 1 has the highest exceedance probability, by a margin that amounts to a tie: 0.5003 against 0.4997 for model 2 (0.50034 against
0.49965 without sampling), with expected probabilities of 0.4635 and 0.4634. Each has the most evidence in 18 subjects. Both values are outside the tolerance of the paper's 0.6874 and 0.9104. The
five seeds all put model 1 first, by less than 0.003.

The choice of reading decides the claim. With VOIs at the paper's group coordinates, model 1 wins clearly in the stochastic DCM (0.780 and 1.000, or 0.463 and 0.847 with structure b). With both connections in
every model and the subjects' own peaks, model 2 is first (0.656). In the 12 readings with the film as driving input, model 1 is never first. In simulated runs the stochastic scheme mostly tells model 1 from model 2, but
gives model 3 the most evidence whatever the truth, so its comparison with model 3 cannot be trusted. The result supports the paper's model only weakly.
@dcm-modulation-negative
**Result: not reproduced, resting on the same assumptions.** In the adopted reading the modulation is positive, 0.0035 averaged over the models and 0.0361 in model 1 (11 of 38 subjects negative), and the intrinsic connection
is 0.0452 and 0.0948 (paper -0.0002 and 0.0189). The modulation is positive in all four stochastic readings. With a driving input it is negative in most readings, and with the film driving lMOG or both regions at
the subjects' own peaks the average over models has the paper's signs (modulation negative, intrinsic connection positive). No reading has both values within tolerance.
@summary
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| link-figshare-subjects | reproduced |
| link-ratings-subjects | reproduced |
| table1-valence-condition-effect | reproduced |
| table1-mean-ratings | reproduced |
| valence-dissonant-vs-consonant | reproduced |
| valence-dissonant-vs-visual-alone | reproduced |
| valence-consonant-vs-visual-alone | reproduced |
| valence-linear-trend | reproduced |
| fig1c-dissonance-visual-cortex | not reproduced |
| fig1c-dissonance-primary-visual-cortex | not reproduced |
| consonance-over-dissonance-none | reproduced |
| fig1a-consonance-auditory-cortex | reproduced |
| fig1b-dissonance-auditory-cortex | reproduced |
| fig1b-dissonance-over-visual-occipital | reproduced |
| consonance-visual-cortex-none | reproduced |
| table2a-dissonance-attention-salience | reproduced |
| table2a-dissonance-precentral | reproduced |
| attention-salience-absent-for-consonance | not reproduced |
| fig1d-tom-over-control | reproduced |
| tables6-control-dissonance-auditory-only | reproduced |
| tables6-control-consonance-auditory | reproduced |
| control-dissonance-vs-consonance-none | reproduced |
| fig2-ppi-calcarine-right-temporal | not reproduced |
| fig2-ppi-occipital-right-temporal | not reproduced |
| table2b-ppi-middle-occipital | not reproduced |
| table2b-ppi-left-temporal | not reproduced |
| table2c-dcm-feedback-model-wins | partially reproduced (assumed) |
| dcm-modulation-negative | not reproduced (assumed) |

**How the analysis differs from the paper's.** The statistics are ports of SPM12 to Python, and were not compared with SPM12's own output on these data. The preprocessing is the authors'. Whether the paper's first level
had realignment parameters, a correction of the onsets of sub-12, or a term for order is not stated, and the realignment parameters are not available, so they
could not be added. SPM12's defaults are used where the paper is silent. Ratings of one of the 38 subjects are missing.

**What was found about the dataset.**

- It has no events, conditions, order or participants table. The film's sidecars are the same for all subjects. The analysis is possible only with the authors' figshare archive or the table linked from the README.
- It has no ratings. They are in an online table outside the archive, which lacks those of sub-28.
- The functional images are labelled raw and are normalized and smoothed. The sidecars do not say so.
- sub-12 and sub-42 are two volumes off the other subjects' clock.
- It holds 43 subjects, the paper 38. The five others (8, 14, 23, 30, 38) are not named in the dataset.

**Questions for the paper's authors.** Did the first level include regressors beyond the four named, such as realignment parameters? Were the onsets of sub-12 corrected? Was the order of the films taken into account? What were the
driving input, the structure of the three models, the VOIs and the estimation options of the DCM? Which contrast and form of the interaction did the PPI use? Which mask gave the ToM > control table? Which test compared the two kinds of control film?
E
cat > build.py <<'E'
import re,json,os
W=os.environ["TMPDIR"]+"/w/nb/"; E="entries/bravo-2024/"
t=open(W+"cells1.txt").read()+open(W+"cells2.txt").read(); res=dict(re.findall(r"(?ms)^@(\S+)\n(.*?)(?=^@|\Z)",open(W+"results.md").read()))
C=[("markdown",None,open(W+"head.md").read())]; first=True
for h,b in re.findall(r"@@([^\n]*)\n(.*?)(?=^@@|\Z)",t,re.S|re.M):
    k,_,a=h.partition(" ")
    if k=="code":
        if a=="sanity": C.append(("markdown",None,"## Data check"))
        C.append(("code",a if a=="sanity" or ":" in a or a.startswith("finding") else None,b))
    elif k=="result": C.append(("markdown",None,res.pop(a)))
    else: C.append(("markdown",None,b))
C.append(("markdown",None,res.pop("summary"))); assert not res,res.keys()
cells=[]
for i,(k,tag,b) in enumerate(C):
    c={"cell_type":k,"id":f"cell-{i:03d}","metadata":{"tags":[tag]} if tag else {},"source":b.strip("\n").splitlines(True)}
    if k=="code": c.update(execution_count=None,outputs=[])
    cells.append(c)
json.dump({"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":5},open(E+"reproduce_bravo_2024.ipynb","w"),indent=1)
x="".join(b for k,_,b in C if k=="markdown"); print(len(cells),[w for w in ("—","–","rather") if w in x.lower()],re.findall(r"\*\*[^*]+\*\*",x)[:12])
E
python3 build.py
cd entries/bravo-2024
printf 'aiohttp\nfsspec\nmatplotlib\nnibabel\nnumba\nnumpy\npandas\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: bravo-2024
type: reproduction
title: Dissonant music and early visual processing (Bravo et al. 2024)
description: Tests the findings of Bravo, Glogowski, Stamatakis and Herfert (2024) on OpenNeuro
  ds006564, in which 43 subjects watched one film clip with consonant music, with dissonant music and in
  silence during fMRI. It tests the ratings of the character's intentions, the responses to music
  and to dissonance, the functional coupling of visual cortex, and a dynamic causal model. The event
  timing and the ratings come from the authors' own deposits outside the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_bravo_2024.ipynb
  title: Reproducing Bravo et al. (2024) from OpenNeuro ds006564
  runtime_minutes: 26
helpers:
- bravo.py
- dcm.py
- sdcm.py
related:
- id: openneuro:ds006564/1.0.1
  relation: uses_data
- id: doi:10.1073/pnas.2320378121
  relation: reproduces
E
cd ../..; python tools/entry.py lock entries/bravo-2024 2>&1 | tail -5; python tools/entry.py check entries/bravo-2024; rm -rf entries/bravo-2024/__pycache__; date -u; (time python tools/entry.py all entries/bravo-2024) > $TMPDIR/w/run1.txt 2>&1; tail -30 $TMPDIR/w/run1.txt; date -u
```

```
108 [] ['**Paper.**', '**Dataset.**', '**Outside inputs.**', '**Random numbers.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**']
wrote bravo-2024/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Sat Jan  2 18:39:23 UTC 2027
Installed kernelspec registry-bravo-2024 in executed/bravo-2024/.venv/share/jupyter/kernels/registry-bravo-2024
0 error(s)
pass  reproduce_bravo_2024.ipynb  (1439 s)

real	24m20.692s
user	80m46.869s
sys	2m13.790s
Sat Jan  2 19:03:44 UTC 2027
```

**Agent**

The clean run passes in 24 minutes. I'm comparing its output with the conclusions and extracting every plot from the executed copy.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb/ext.py <<'E'
import json,base64,os,sys,re
n=json.load(open("executed/bravo-2024/reproduce_bravo_2024.ipynb")); o=os.environ["TMPDIR"]+"/w/nb/ex/"; os.makedirs(o,exist_ok=True)
for f in os.listdir(o): os.remove(o+f)
T=open(os.environ["TMPDIR"]+"/w/nb/ex.txt","w"); k=0
for c in n["cells"]:
    if c["cell_type"]!="code": continue
    print("=====",c["metadata"].get("tags"),file=T)
    for x in c["outputs"]:
        d=x.get("data",{})
        if "image/png" in d: open(o+"%02d-%s.png"%(k,re.sub("[^a-z0-9]+","-",(c["metadata"].get("tags") or ["x"])[0])),"wb").write(base64.b64decode(d["image/png"])); k+=1
        elif "text" in x: print(("[STDERR] " if x.get("name")=="stderr" else "")+"".join(x["text"]),file=T)
        else: print("".join(d.get("text/plain","")),file=T)
E
python3 $TMPDIR/w/nb/ext.py; ls -la executed/bravo-2024 | head; cd $TMPDIR/w; ls nb/ex; grep -n "STDERR" nb/ex.txt | head
cat o5.txt o6.txt o7.txt | grep -v "^--\|^=====" | sort -u > a; grep -v "^=====" nb/ex.txt | sort -u > b; comm -13 a b | cut -c1-260
```

```
total 1688
drwxr-xr-x 3 runner runner    4096 Jan  2 19:03 .
drwxr-xr-x 3 runner runner    4096 Jan  2 18:39 ..
-rw-r--r-- 1 runner runner     315 Jan  2 19:03 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  2 18:39 .venv
-rw-r--r-- 1 runner runner 1706484 Jan  2 19:03 reproduce_bravo_2024.ipynb
-rw-r--r-- 1 runner runner     169 Jan  2 19:03 result.json
00-claim-link-figshare-subjects.png
01-finding-preprocessed.png
02-finding-clock.png
03-claim-table1-valence-condition-effect.png
04-claim-table1-mean-ratings.png
05-claim-valence-dissonant-vs-consonant.png
06-claim-valence-dissonant-vs-visual-alone.png
07-claim-valence-consonant-vs-visual-alone.png
08-claim-valence-linear-trend.png
09-claim-fig1c-dissonance-visual-cortex.png
10-claim-fig1c-dissonance-visual-cortex.png
11-claim-fig1c-dissonance-primary-visual-cortex.png
12-claim-consonance-over-dissonance-none.png
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb/ex; P="../../v/bin/python ../mont.py"; $P ../n1.png 1 14*.png 16*.png 18*.png 19*.png 22*.png 23*.png 25*.png; $P ../n2.png 3 03*.png 05*.png 06*.png 07*.png 08*.png 04*.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/n1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/n2.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Message**

[Image: original 1161x2030, displayed at 1144x2000. Multiply coordinates by 1.01 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python3 - <<'E'
p="entries/bravo-2024/bravo.py"; s=open(p).read()
s=s.replace("def map_figure(res, zs, title, counts=None, paper=None, vmax=8):","def map_figure(res, zs, title, counts=None, paper=None, vmax=8, labels=(\"here\", \"paper's table\")):")
s=s.replace('color=BLUE, label="here")\n        if paper','color=BLUE, label=labels[0])\n        if paper').replace('''color=ORANGE, label="paper's table")''','color=ORANGE, label=labels[1])')
s=s.replace("significant voxels per region here and in the paper's table.","significant voxels per region here and in the paper's table (or another map).")
open(p,"w").write(s)
t=open("cells2.txt").read()
a='''b.map_figure(cv, (-10, -4, 8, 23), "Consonance > visual alone, visual cortex", {r: v for r, v in b.voxels_in(cv, aal, names, VIS).items()}, {})'''
assert a in t
t=t.replace(a,'''b.map_figure(cv, (-10, -4, 8, 23), "Consonance > visual alone: no significant voxel in visual cortex", b.voxels_in(cv, aal, names, VIS), n,
             labels=("consonance > visual alone", "dissonance > visual alone"))''')
open("cells2.txt","w").write(t)
r=open("results.md").read()
def sub(a,b):
    global r; assert a in r,a; r=r.replace(a,b)
sub("So the other 37 ratings are the paper's, and the table lacks one subject's.","This fits the other 37 subjects' ratings being the paper's, with one subject's missing from the table.")
sub("As more subjects saw the dissonant film second, part of the effect of dissonance over consonance in\nthis sample is an effect of order.","As more subjects saw the dissonant film second, order can add to the effect of dissonance over consonance in\nthis sample.")
sub("and with the film driving lMOG or both regions at\nthe subjects' own peaks the average over models has the paper's signs","and with the film driving lMOG, or both regions at\nthe subjects' own peaks, the average over models has the paper's signs")
h=open("head.md").read()
import re
def unb(x): return re.sub(r"\*\*(?!Result)([^*\n]+)\*\*",r"\1",x)
i=r.index("@summary"); r=r[:i]+unb(r[i:]); open("results.md","w").write(r); open("head.md","w").write(unb(h))
E
python3 build.py; cd 
cat > entries/bravo-2024/README.md <<'E'
# Bravo, Glogowski, Stamatakis & Herfert (2024) from OpenNeuro ds006564

Tests the findings of [Bravo et al. (2024)](https://doi.org/10.1073/pnas.2320378121) on
[OpenNeuro ds006564](https://openneuro.org/datasets/ds006564/versions/1.0.1), snapshot 1.0.1. In it, 43 subjects
watched one film clip with consonant music, with dissonant music, in silence, and under a control instruction, during fMRI.

| Claim | Outcome |
|---|---|
| The dataset's subjects match those of the authors' figshare archive | Reproduced |
| The ratings table belongs to the dataset's subjects | Reproduced |
| Ratings differ between the conditions (MANOVA) | Reproduced |
| Mean ratings 3.05, 2.68 and 2.16 | Reproduced |
| Dissonant rated more negative than consonant | Reproduced |
| Dissonant rated more negative than visual alone | Reproduced |
| Consonant rated more positive than visual alone | Reproduced |
| Linear trend of the ratings | Reproduced |
| Dissonance > consonance in occipital gyri (Figure 1C) | Not reproduced |
| Dissonance > consonance in primary visual cortex (Figure 1C) | Not reproduced |
| No region responds more to consonance than to dissonance | Reproduced |
| Consonance > visual alone in auditory cortex (Figure 1A) | Reproduced |
| Dissonance > visual alone in auditory cortex (Figure 1B) | Reproduced |
| Dissonance > visual alone in visual cortex (Figure 1B) | Reproduced |
| Consonance > visual alone not in visual cortex | Reproduced |
| Dissonance > visual alone in attention and salience regions | Reproduced |
| Dissonance > visual alone in precentral gyrus and supplementary motor area | Reproduced |
| Attention and salience regions do not respond to consonance | Not reproduced |
| Intentions > appearance in parietal cortex (Figure 1D) | Reproduced |
| Control film with dissonant music, auditory cortex only (Table S6) | Reproduced |
| Control film with consonant music, auditory cortex (Table S6) | Reproduced |
| Control films, dissonant > consonant, no region | Reproduced |
| PPI, calcarine seed with right temporal cortex (Figure 2) | Not reproduced |
| PPI, occipital seed with right temporal cortex (Figure 2) | Not reproduced |
| PPI, both seeds with the middle occipital gyrus (Table 2B) | Not reproduced |
| PPI, both seeds with left temporal cortex (Table 2B) | Not reproduced |
| DCM, the feedback model wins (Table 2C) | Partially reproduced, under assumptions |
| DCM, dissonance modulates the feedback connection negatively | Not reproduced, under assumptions |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has no events, condition order or ratings. They come from the authors' figshare archive
(10.6084/m9.figshare.21345240.v1) and from the table that the dataset's README links to. The images are the
authors' preprocessed ones, so the attempt covers the statistics and not the preprocessing. SPM12 needs MATLAB, so its
statistics are written here in Python after its source code, and were not compared with its own output. The attempt record, with
the reasons and the differences from the paper's method, is
[`attempts/bravo-2024-01.yaml`](../../attempts/bravo-2024-01.yaml).

Checks made, and passed unless a finding says otherwise: grid, repetition time and number of volumes of the runs; the timing files of all
subjects of an order are identical; the images of the 38 subjects equal those in the figshare archive; no run is deposited twice; the
order in the ratings table equals the timing files; the range of the ratings; the clock of each run against the other
subjects and against the onsets; PPI and DCM code on simulated data.

- `reproduce_bravo_2024.ipynb`: the analysis. It takes about 25 minutes, half of it the stochastic DCM.
- `bravo.py`: loading the files, the first and second level, cluster inference, PPI and the figures.
- `dcm.py`: deterministic DCM and the random effects comparison of models.
- `sdcm.py`: stochastic DCM.
E
cat > $TMPDIR/w/nb/rec.py <<'E'
import yaml
NB="reproduce_bravo_2024.ipynb"
T="Onsets and durations of the events come from the authors' timing files in the figshare archive named in the Methods (\"model specification timings are available together with the fMRI data in the figshare repository\"). Durations are 1.5, 3.5 and 16 s, and visual alone has the same 37 events, which settles O1."
N="No nuisance regressors (O2 reading a, \"the following four regressors\"). Reading (b) could not be run, as the realignment parameters are in neither archive."
S="The statistics are a Python port of SPM12 (commit 03ac9473cad402407b6472228377c0167fdc54b8), as SPM12 needs MATLAB. SPM12's defaults are used for microtime, AR(1) noise model, masking and cluster inference, which the paper does not state."
M="Preprocessing (M1, O3) was not repeated. The dataset holds the authors' normalized and smoothed images."
F=[T,N,S,M]
R="One of the paper's 38 subjects, sub-28, has no ratings in the table, so the test uses 37 (O11)."
P=["The contrast that gives each subject's peak is dissonance > consonance, without a threshold, and the first level holds the interaction, the seed and the psychological variable (O9). Both forms of the interaction were run."]
D=["Assumed, no driving input. The SI Appendix says \"Extrinsic parameters were not estimated\", and SPM12 then estimates a stochastic DCM. Inputs to lMOG, rMTG and both were run with deterministic DCM.",
"Assumed, each model has only the connections its name gives (O10 structure a), as dissonance was included \"allowing it to change any connection in the model\" (SI Appendix, DCM analysis). Structure b was run.",
"Assumed, VOIs are 6 mm spheres at each subject's own peak within 24 mm of the coordinates of Table S5, as in the PPI. Spheres at the group coordinates were run.",
"The estimation is a Python port of SPM12's spm_LAP.m and spm_nlsi_GN.m with its defaults. It was tested on simulated data and not against SPM12's output."]
o=[]
def add(c,out,notes,dev=(),**k):
    d={"claim":c,"outcome":out,"notebook":NB,"output":"claim:"+c}; d.update(k); d["notes"]=notes
    if dev: d["deviations"]=list(dev)
    o.append(d)
r,n_,p_="reproduced","not_reproduced","partially_reproduced"
add("link-figshare-subjects",r,"Best match has the same number for 38 of 38. The first and last volumes differ by at most 0.0025% of the brain mean, against at least 110% for the nearest other subject. 403 volumes in both.",["The archive is not complete for the dataset. Subjects 8, 14, 23, 30 and 38 are not in it."])
add("link-ratings-subjects",r,"43 rows for 43 subjects. The order agrees with the timing file for 38 of 38, and the sex codes of the 38 count 20 and 18. sub-28 has no ratings. The order is the only property of single subjects that both sources hold, so the match is supported and not proven. The table is an online sheet without a version; the notebook prints a sha256 of the columns used.")
add("table1-valence-condition-effect",r,"37 subjects, Wilks' lambda 0.523, F(2, 35) = 15.98, p = 1.2e-05 (paper 0.509, F(2, 36) = 17.348). With ratings 3, 2, 1 for sub-28 the means, SDs, lambda (0.509) and F (17.348) are exactly the paper's, and no other ratings give its means. All 42 rated subjects, lambda 0.501, p = 1e-06.",[R])
add("table1-mean-ratings",r,"Means of 37 subjects, all within tolerance. SDs 0.815, 0.618 and 0.967 (paper 0.804, 0.620, 0.973). All 42 rated subjects, 3.048, 2.667 and 2.119, also within.",[R],measured=[3.054,2.703,2.189])
add("valence-dissonant-vs-consonant",r,"Difference 0.865 (reading a), Cohen's d 0.942 of the differences and 0.967 on the pooled SD (reading b), both readings within tolerance. Corrected p = 4.8e-06.",[R,"The printed d can be read in two ways. Both match."],measured=0.865)
add("valence-dissonant-vs-visual-alone",r,"Difference 0.351 (reading a, within tolerance). Cohen's d 0.466 or 0.486 (reading b, outside). Corrected p = 0.022 (paper 0.013).",[R,"The printed d can be read in two ways. Only reading (a), the difference of the means, matches."],measured=0.351)
add("valence-consonant-vs-visual-alone",r,"Difference 0.514 (reading a, within tolerance). Cohen's d 0.613 or 0.633 (reading b, outside). Corrected p = 0.0020, where the paper prints p < 0.001.",[R,"The printed d can be read in two ways. Only reading (a), the difference of the means, matches."],measured=0.514)
add("valence-linear-trend",r,"Linear contrast F(1, 36) = 32.86, p = 1.6e-06, means in the stated order. Quadratic contrast p = 0.45. With sub-28 at 3, 2, 1 the F is 35.64, so the printed F(1, 5.263) = 15.289 is not this contrast's.",[R])
add("fig1c-dissonance-visual-cortex",n_,"No significant cluster. The largest has 29 voxels (peak t 4.36 at -27 -91 8, mostly left middle occipital gyrus, p = 0.19). t at the paper's peaks is 3.33 and 4.30 (paper 5.70 and 5.51). None of seven variants (zero duration, visual alone as a block, first slice, no whitening, clock of sub-12 and sub-42 corrected, or both left out, all 43 subjects) gives a significant cluster (smallest p 0.18). In the 22 subjects who saw the dissonant film second there are two visual clusters (167 and 133 voxels, p = 1.2e-05 and 8.5e-05), and in the 16 who saw it first none. The second film gives a larger visual response than the first whatever its music (329 voxels, p = 1.7e-08). Open for the paper's authors, whether realignment parameters, a correction of sub-12's onsets or an order term were in the model.",F)
add("fig1c-dissonance-primary-visual-cortex",n_,"No calcarine voxel in a significant cluster, in any variant. Highest t 3.75 right and 3.30 left. The only cluster with calcarine voxels has 6 (p = 0.94). Subjects who saw the dissonant film second show 23 left and 74 right voxels, those who saw it first none.",F)
add("consonance-over-dissonance-none",r,"No significant cluster. Largest 3 voxels, p = 0.99, highest t 3.71. No variant has one (smallest p 0.80).",F)
add("fig1a-consonance-auditory-cortex",r,"Temporal_Sup 353 left and 448 right voxels, Heschl 40 and 42 (paper 177, 237, 25, 44). Peak t 9.87 and 9.70. Holds under every variant. Four further clusters that Table 2A does not list are significant.",F)
add("fig1b-dissonance-auditory-cortex",r,"Temporal_Sup 339 left and 501 right voxels, Heschl 38 and 45 (paper 296, 399, 42, 56). Peak t 12.12 and 9.03. Holds under every variant.",F)
add("fig1b-dissonance-over-visual-occipital",r,"Reading (a) is met and (b) is not. Voxels left and right, Occipital_Inf 72 and 0, Occipital_Mid 177 and 26, Occipital_Sup 50 and 45, Calcarine 77 and 68. The highest t in the right inferior occipital gyrus is 3.93. Reading (a) holds under every variant.",F+["The sentence can be read in two ways. Only reading (a) is met."])
add("consonance-visual-cortex-none",r,"No voxel of a significant cluster in the eight regions. Highest t 3.78 (Occipital_Mid_L), 3.62 (Occipital_Inf_L), 3.55 (Calcarine_L). Holds in every variant with the paper's subjects. With all 43 subjects of the dataset 50 voxels of Occipital_Inf_L and 20 of Occipital_Mid_L respond.",F)
add("table2a-dissonance-attention-salience",r,"All eight regions respond under both readings of O5. Parietal_Sup_L 47 voxels, Parietal_Inf_L 17, Frontal_Inf_Tri_L 2, Frontal_Inf_Tri_R 38, Frontal_Inf_Oper_R 43, Insula_L 3, Insula_R 39, Frontal_Sup_Medial_R 3 (reading a), Frontal_Mid_R 87 (reading b), Cingulum_Ant_R 25. With zero duration six or seven of eight respond, and with visual alone as a block six.",F)
add("table2a-dissonance-precentral",r,"Precentral_L 62 voxels and Supp_Motor_Area_L 61 (paper 144 and 84). They are not one cluster as in Table 2A. 54 precentral voxels are in a cluster of their own. Neither responds with events of zero duration.",F)
add("attention-salience-absent-for-consonance",n_,"Insula_R has 23 voxels (highest t 5.18) and Insula_L 4. 22 of the right voxels belong to the auditory cluster. Parietal_Sup_L, Parietal_Inf_L and the right medial prefrontal regions (reading a) have none; reading (b) has 3. Insula_R responds in every variant. Apart from the sentence's list, the right inferior frontal gyrus has 69 voxels and the anterior cingulate none. The paper counts one voxel of the right insula as a response to dissonance.",F)
add("fig1d-tom-over-control",r,"With the mean of both conditions and the inferior parietal gyrus in the mask, SupraMarginal 8 left and 15 right, Parietal_Inf 130 and 26 voxels. Both readings of the sentence are met under both contrasts (O8) with masks O7 (b) and (c). Under O7 (a) only the supramarginal part can show, and does on both sides. The control film is always last, so the contrast also holds repetition.",F+["The mask is not settled by the paper (O7) nor the contrast (O8). All six combinations were run."])
add("tables6-control-dissonance-auditory-only",r,"16 subjects. Two significant clusters, both auditory. Temporal_Sup 230 left and 213 right voxels, Heschl 31 and 30. No significant voxel in visual regions, highest t 2.19. Holds in every variant.",F)
add("tables6-control-consonance-auditory",r,"22 subjects. Temporal_Sup 143 left and 192 right voxels, Heschl 23 and 38. Holds in every variant.",F)
add("control-dissonance-vs-consonance-none",r,"No significant cluster in either reading. Largest 17 voxels (p = 0.49) for the control images and 3 (p = 0.99) for control > visual alone. With zero duration 9 (p = 0.84) and 1 (p = 1).",F+["The test is not described in the paper. A two-sample t-test with unequal variances, 16 against 22 subjects, was run on both kinds of image the criterion names."])
q=" The same code finds a simulated interaction with t of 8 to 16 in single runs. Open for the paper's authors, the form of the interaction and the contrast that gave the seeds."
add("fig2-ppi-calcarine-right-temporal",n_,"No significant cluster. Deconvolved, largest 3 voxels, p = 0.99, t -0.98 at 51 -70 -1. Product, 24 voxels, p = 0.23, t 0.48 (paper 7.86 at 51 -70 -4). All 38 subjects have a seed."+q,F+P)
add("fig2-ppi-occipital-right-temporal",n_,"No significant cluster. Deconvolved, largest 7 voxels, p = 0.91, t 0.64 at 51 -70 -1. Product, 42 voxels in the right superior and middle occipital gyrus, p = 0.052, t -0.03 (paper 6.33). All 38 subjects have a seed."+q,F+P)
add("table2b-ppi-middle-occipital",n_,"Occipital_Mid is in no significant cluster for either seed or form of the interaction. Highest t 4.46 (right, calcarine seed, product). At the peaks of the paper's left clusters t is 0.94 to 1.68 (paper 5.40 and 5.77).",F+P)
add("table2b-ppi-left-temporal",n_,"Temporal_Mid_L is in no significant cluster. Highest t 2.29 with the calcarine and 3.20 with the occipital seed.",F+P)
add("table2c-dcm-feedback-model-wins",p_,"Model 1 is first by a margin that amounts to a tie. Expected probabilities 0.4635, 0.4634 and 0.0730 for models 1 to 3, exceedance 0.5003, 0.4997 and 0.0000 (0.50034 and 0.49965 without sampling). Over the five seeds the exceedance of model 1 is 0.50002 to 0.50122, always the highest. Both values are outside tolerance. Stochastic readings, model 1 first with VOIs at the group coordinates (expected 0.780, exceedance 1.000; 0.463 and 0.847 with structure b), model 2 first with own peaks and structure b (0.656). In all 12 readings with the film as driving input (deterministic) model 2 or 3 is first. On simulated runs the stochastic scheme prefers the right one of models 1 and 2 in 7 of 8, but gives model 3 the most evidence in all 12 runs, whatever the truth. Open for the paper's authors, the driving input, the structure of the models, the VOIs and the estimation options.",F+D,assumed=True,measured=[0.4635,0.5003])
add("dcm-modulation-negative",n_,"Average over the three models (reading a), modulation 0.0035 and intrinsic connection 0.0452 Hz. Model 1 only (reading b), 0.0361 and 0.0948, the modulation negative in 11 of 38 subjects. The modulation is positive in all four stochastic readings. In 9 of 12 deterministic readings its average is negative (-0.0024 to -0.2335), and with the film driving lMOG, or both regions at own peaks, the intrinsic connection is also positive, which would be partially reproduced. No reading has both values within tolerance. The same questions as for table2c-dcm-feedback-model-wins are open.",F+D,assumed=True,measured=[0.0035,0.0452])
f=[]
def find(kind,st,tag=None,**k):
    d={"kind":kind}; d.update(k); d["statement"]=st
    if tag: d.update(notebook=NB,output=tag)
    f.append(d)
find("metadata_insufficient","The dataset has no events files, and nothing in it says when each condition ran, or which subjects saw the consonant and which the dissonant film first. The sidecars of the film's runs are identical for all 43 subjects. The analysis needs the authors' figshare archive, or the online table that the README links to.","finding-no-events",severity="major")
find("data_missing","The ratings of the film, and age and sex, are not in the dataset (no participants.tsv or behavioural file). The README links to an online sheet, which is outside the archive and can change. In that sheet sub-28, one of the paper's 38 subjects, has no ratings of this film.","finding-no-ratings",severity="major")
find("metadata_error","The BOLD runs are normalized to MNI space at 3 mm and smoothed (the NIfTI header says \"Warped - conv(6,6,6)\"), but dataset_description.json labels the dataset as raw and the sidecars do not mention any processing. Preprocessing them as raw data would normalize and smooth them twice.","finding-preprocessed",severity="major")
find("other","The film runs of sub-12 and sub-42 are about two volumes late and early against the other subjects. The correlation of the visual response with the mean of the others peaks at +4 s (0.58, 0.46 as stored) and -4 s (0.39, 0.05 as stored). The released onsets are the same for all subjects of an order and do not correct for it. The table linked from the README says that the paradigm of sub-12 started three scans late; the offset of sub-42 is measured here only. For sub-4, sub-22, sub-33 and sub-39 the clock could not be established this way.","finding-clock",about="data",severity="major")
find("selection_undocumented","The dataset holds 43 subjects and the paper reports 38. Subjects 8, 14, 23, 30 and 38 are not in the authors' figshare archive, and nothing in the dataset says so or why.","finding-extra-subjects",about="data",severity="minor")
find("methods_unavailable","Question to the authors on the first level. Did it include regressors beyond the four named, such as the realignment parameters? Were the onsets of sub-12 corrected, and was the order of the films taken into account? As described, the model gives no significant cluster for dissonance > consonance on the authors' own images.")
find("methods_unavailable","Question to the authors on the DCM. The SI Appendix says that extrinsic parameters were not estimated. Was there a driving input, and was the DCM stochastic? Did the three models differ in the intrinsic connections or only in the modulated ones, and how were the VOIs placed? The winning model depends on these choices.")
find("methods_unavailable","Question to the authors on the PPI. Which contrast and threshold gave each subject's seed, was the interaction formed after deconvolution, and which regressors were in the model? Neither form of the interaction gives a significant cluster here.")
find("methods_unavailable","Question to the authors on two group tests. Which mask was used for ToM > control (Table 2A reports voxels outside the regions of Table S4), and which test compared control dissonance with control consonance, which different subjects saw?")
find("other","The order of the films is not balanced in the 38 subjects (22 saw the consonant film first, 16 the dissonant one), and the visual response is larger to the second film whatever its music. Dissonance > consonance is significant in visual cortex only in the subjects who saw the dissonant film second. The paper's contrast does not separate dissonance from order.",about="paper")
find("paper_inconsistency","The linear trend is printed as F(1, 5.263) = 15.289. With ratings that give the paper's means, SDs, Wilks' lambda and F exactly, the linear contrast has F(1, 37) = 35.64.")
d={"schema_version":3,"id":"bravo-2024-01","datasets":[{"archive":"openneuro","id":"ds006564","version":"1.0.1","doi":"10.18112/openneuro.ds006564.v1.0.1","relation":"primary"}],"paper":"doi:10.1073/pnas.2320378121","date":"2027-01-02","entry":"bravo-2024",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-21"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/53329515187"}},
"inputs":[{"what":"Onsets and durations of the events of each condition, the order of each subject, which 38 subjects the paper used, and the first and last volume of each run for the link claim. The paper's authors deposited this archive for the paper.","source":"https://doi.org/10.6084/m9.figshare.21345240.v1"},
{"what":"Ratings, order and sex of each subject, from the General Behavioural Table linked from the README of ds006564. The sheet has no version. The sha256 of the columns used is f4846c24bbfb36d19cbc3ebb88ad5e48493f7fad4fd6e359c6dabcc065506507.","source":"https://docs.google.com/spreadsheets/d/1RtUboA4nd4tg-X9HG_LaLM2eXA8GFAXzZ7xLzVXM2zE (gid 1356882045), read 2027-01-02"},
{"what":"The AAL atlas, for the region names the paper's tables use.","source":"https://github.com/brainspaces/aal116 at commit 17d4249f02e4acd517ad2a12da9fb8689457c605"},
{"what":"SPM12 source code, which the Python statistics follow.","source":"https://github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8"}],"outcomes":o,"findings":f}
class Dm(yaml.SafeDumper):
    def ignore_aliases(self,x): return True
s=yaml.dump(d,Dumper=Dm,sort_keys=False,allow_unicode=True,width=100).replace("date: '2027-01-02'","date: 2027-01-02")
import re; assert yaml.safe_load(s)["outcomes"]==o; assert not re.search("rather|\u2014",s)
open("attempts/bravo-2024-01.yaml","w").write(s); print(len(o),len(f))
E
uv run --with pyyaml python $TMPDIR/w/nb/rec.py; python tools/entry.py check entries/bravo-2024; python tools/claims_check.py --help 2>&1 | head -5; sed -i 's/runtime_minutes: 26/runtime_minutes: 24/' entries/bravo-2024/entry.yaml
(time python tools/entry.py all entries/bravo-2024) > $TMPDIR/w/run2.txt 2>&1; tail -8 $TMPDIR/w/run2.txt; cp $TMPDIR/w/nb/ex.txt $TMPDIR/w/nb/ex1.txt; python3 $TMPDIR/w/nb/ext.py; diff $TMPDIR/w/nb/ex1.txt $TMPDIR/w/nb/ex.txt; date -u
```

```
108 [] ['**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**', '**Result: not reproduced.**', '**Result: not reproduced.**', '**Result: reproduced.**', '**Result: reproduced.**']
28 11
0 error(s)
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
Installed kernelspec registry-bravo-2024 in executed/bravo-2024/.venv/share/jupyter/kernels/registry-bravo-2024
0 error(s)
pass  reproduce_bravo_2024.ipynb  (1450 s)

real	24m35.786s
user	81m4.099s
sys	2m9.206s
47c47
< 43 runs analysed in 255 s
---
> 43 runs analysed in 243 s
452d451
[... 25 more lines not kept]
```

**Agent**

The rerun gives identical numbers. Now the last steps: view every plot from the final executed copy, check the quotes, and hand over.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb/ex; P="../../v/bin/python ../mont.py"; $P ../f1.png 3 0[0-8]*.png; $P ../f2.png 2 09*.png 1[0-9]*.png; $P ../f3.png 2 2*.png; cd - >/dev/null
cd  (uv run --with pyyaml --with jsonschema python tools/claims_check.py claims/bravo-2024.yaml paper/10.1073-pnas.2320378121.txt 2>&1 | tail -8); python tools/entry.py check entries/bravo-2024; python tools/entry.py handover entries/bravo-2024; ls executed/bravo-2024/handover; rm -rf entries/bravo-2024/__pycache__; git status --short; git diff --stat; git check-ignore executed
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/f1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/f2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/f3.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Message**

[Image: original 2400x865, displayed at 2000x721. Multiply coordinates by 1.20 to map to original image.]

Result: no output.

**Message**

[Image: original 2318x1689, displayed at 2000x1457. Multiply coordinates by 1.16 to map to original image.]

Result: no output.

**Message**

[Image: original 2324x1740, displayed at 2000x1497. Multiply coordinates by 1.16 to map to original image.]

**Agent**

The attempt on `bravo-2024` is finished, locked, run and handed over. The final clean run passes, `entry.py check` reports 0 errors, and I looked at all 30 plots in the executed copy. Nothing is committed.

## 1. Outcomes

20 claims are reproduced, 1 partially reproduced and 7 not reproduced. None is blocked.

| Claim | Outcome | Main number |
|---|---|---|
| link-figshare-subjects (added by me) | reproduced | 38 of 38 subjects match |
| link-ratings-subjects (added by me) | reproduced | condition order agrees for 38 of 38 |
| table1-valence-condition-effect | reproduced | lambda 0.523 (paper 0.509) |
| table1-mean-ratings | reproduced | 3.054, 2.703, 2.189 |
| valence-dissonant-vs-consonant | reproduced | 0.865 (paper 0.895) |
| valence-dissonant-vs-visual-alone | reproduced | 0.351 (paper 0.368) |
| valence-consonant-vs-visual-alone | reproduced | 0.514 (paper 0.526) |
| valence-linear-trend | reproduced | p = 1.6e-06 |
| fig1c-dissonance-visual-cortex | **not reproduced** | largest cluster 29 voxels, p = 0.19 |
| fig1c-dissonance-primary-visual-cortex | **not reproduced** | no calcarine voxel in a significant cluster |
| consonance-over-dissonance-none | reproduced | largest cluster p = 0.99 |
| fig1a-consonance-auditory-cortex | reproduced | all four regions |
| fig1b-dissonance-auditory-cortex | reproduced | all four regions |
| fig1b-dissonance-over-visual-occipital | reproduced | reading (a) only |
| consonance-visual-cortex-none | reproduced | no voxels; fails with all 43 subjects |
| table2a-dissonance-attention-salience | reproduced | 8 of 8 regions, some with 2 or 3 voxels |
| table2a-dissonance-precentral | reproduced | both regions, but not as one cluster |
| attention-salience-absent-for-consonance | **not reproduced** | insula 23 voxels right, 4 left |
| fig1d-tom-over-control | reproduced | all four regions |
| tables6-control-dissonance-auditory-only | reproduced | two clusters, both auditory |
| tables6-control-consonance-auditory | reproduced | all four regions |
| control-dissonance-vs-consonance-none | reproduced | largest cluster p = 0.49 |
| fig2-ppi-calcarine-right-temporal | **not reproduced** | t -0.98 and 0.48 (paper 7.86) |
| fig2-ppi-occipital-right-temporal | **not reproduced** | t 0.64 and -0.03 (paper 6.33) |
| table2b-ppi-middle-occipital | **not reproduced** | no significant cluster |
| table2b-ppi-left-temporal | **not reproduced** | no significant cluster |
| table2c-dcm-feedback-model-wins | partially reproduced, assumed | exceedance 0.5003 against 0.4997, in effect a tie |
| dcm-modulation-negative | **not reproduced**, assumed | +0.0035 (paper -0.0002) |

- **Dissonance over consonance:** none of the seven variants gives a significant cluster. The effect is clear in the 22 subjects who saw the dissonant film second and absent in the 16 who saw it first. The second film gives a larger visual response whatever its music.
- **DCM:** the winner depends on the reading. Model 1 is never first when the film drives the model. In simulations my stochastic scheme favoured model 3 whichever model was true, so this is the weakest result.

## 2. Findings, assumptions and questions

**Dataset findings**
- Major: there are no events, condition labels or condition order.
- Major: there are no ratings or participants table. The README links to an online sheet that can change, and sub-28 has no ratings there.
- Major: the BOLD images are normalized and smoothed but labelled raw.
- Major: sub-12 runs about two volumes late and sub-42 about two early. The released onsets do not correct for it.
- Minor: the dataset has 43 subjects and the paper 38. Subjects 8, 14, 23, 30 and 38 are the extra ones, and the dataset does not say so.

**Paper findings:** the order of the films is unbalanced (22 against 16), and the printed linear trend F(1, 5.263) = 15.289 does not fit the ratings. If sub-28 rated 3, 2, 1, the paper's means, SDs, lambda and F come out exactly.

**Assumptions (both DCM claims):** no driving input, so a stochastic DCM; each model has only the connections it names; regions sit at each subject's own peak. All other readings are shown.

**Questions for the paper's authors**
- Did the first level include realignment parameters, a correction for sub-12, or an order term?
- What were the DCM's driving input, model structure, regions and options?
- Which contrast, interaction form and regressors did the PPI use?
- Which mask gave the ToM over control table?
- Which test compared the two control films?

**Questions to a reader:** none.

## 3. Protocol points that were unclear

1. **Event timing from outside:** `with_labels` covers names only, and the timing is more than names. I marked every claim `with_inputs`.
2. **Figshare archive:** the protocol counts it as one of the paper's own datasets, but it is not listed. I used it as an input. **The paper should also be listed on figshare 21345240.**
3. **Unversioned input:** inputs must be pinned, but the ratings sheet has no version. I recorded a hash of the columns used.
4. **Preprocessing in the criteria (M1):** the dataset holds only processed images. I recorded this as a deviation.
5. **Missing realignment parameters (O2 b):** every reading should be run, but this one cannot be. I said so in each affected claim.
6. **Software that cannot run here:** SPM12 needs MATLAB, and the protocol does not say whether a port is acceptable. I ported it to Python and tested the PPI and DCM code on simulated data. I did not compare it with SPM12's own output.
7. **Near ties:** the criterion asks only which model is highest. I applied it literally and called the result a tie.
8. **Clock errors against outside timing:** the severity table assumes the events are in the dataset. I rated this major, not critical.
9. **Claims file edits:** authors add link claims, but the protocol does not say whether they may set `data` and `depends_on` on existing claims. I did, and changed no statement, expected value or criterion.

## 4. Runtime and failures

- The notebook takes 24 minutes, more than half of it the stochastic DCM. That is over the ten-minute aim and under the limit of 60. I ran it twice with identical results, and finished at about 19:30 UTC.
- No model fit failed in the final run.
- One of my file reads was denied for lack of permission. It was not needed.
- `git status` showed empty placeholder files in the repository root (`.bashrc`, `.mcp.json`, `scripts` and others), probably from the sandbox. The workflow should stage only `claims/bravo-2024.yaml`, `attempts/bravo-2024-01.yaml` and `entries/bravo-2024/`.
- The public ratings sheet also holds health notes on coded subjects. I did not use or repeat them, but the authors may want to know.

## End of run

102 turns, 119 minutes, $10.77 at API prices, result: success.
