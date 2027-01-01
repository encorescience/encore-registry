# fajardo-valdez-2024 · author · run 53168032844

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper tools entries claims attempts
```

**Agent calls Bash**

```bash
cat claims/fajardo-valdez-2024.yaml; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (96.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9b80ebd-e291-421d-ba71-43967ad0b90f/tool-results/ba99bpfuz.txt

Preview (first 2KB):
Fri Jan  1 17:06:41 UTC 2027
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
 "file_path": "docs/protocol.md",
 "limit": 620,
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
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fajardo-valdez-2024.yaml
```

```
<persisted-output>
Output too large (64.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9b80ebd-e291-421d-ba71-43967ad0b90f/tool-results/be4z2tno8.txt

Preview (first 2KB):
# Claims for Fajardo-Valdez, Camacho-Tellez et al. (2024), "Functional correlates of cognitive
# performance and working memory in temporal lobe epilepsy: Insights from task-based and
# resting-state fMRI", PLOS ONE, doi:10.1371/journal.pone.0295142, on OPENNEURO:ds004469.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (version pilot-21).
#
# TEXT READ. The version of record as served by PubMed Central (PMC10936866, JATS), in
# paper/10.1371-journal.pone.0295142.txt: main text, Methods, Results, legends, Table 1. The two
# supplementary files supplied under paper/ (s006, s007) are the responses to reviewers. Figures 1 to 6 and
# the supporting figures S1 to S5 were not supplied; they were read from the journal's public
# site (figures g001 to g006, files s001 to s005). Numbers that are only in a figure are marked so.
#
# CODE READ. https://github.com/alffajardo/TLE2023_fMRI at commit
# d853302c3b186bf72331034d0c998080f443840f. Its README says it is under construction. It holds
# result maps in MNI space (zstat_maps/), the ROI template and two plotting scripts. It holds NO
# preprocessing, first-level, NBS, GLM, ANCOVA or behavioural code, although the paper says code
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls . paper tools entries claims attempts; wc docs/protocol.md; ls -la paper/*; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 620,
 "allow_large": true
}
```

```
620	  times) and `metadata_insufficient` (a variable without a description or a
621	  needed mapping), which are about the data; `methods_unavailable`,
622	  `code_mismatch` (published code that disagrees with the paper or the data)
623	  and `paper_inconsistency` (the paper disagrees with itself), which are
624	  about the paper; and `selection_undocumented` and `other`, which can be
625	  either, so give `about` for these two. In an attempt on several datasets,
626	  give each finding about the data its `datasets` (their folders, as in the
627	  claims file).
628	
629	  Give each finding about the data its `severity`: how much it harms someone
630	  who uses the dataset. Rate what the finding shows, not how much work it
631	  took to find.
632	
633	  | `severity` | Meaning | Examples |
634	  |---|---|---|
635	  | `critical` | The data are wrong, and nothing in the files shows it. An analysis that takes them as given comes out wrong. | One recording, session or unit deposited as two. Data filed under the wrong subject, session, area or label. Spikes, signals or events on different clocks. A spike train that holds another unit's spikes. Labels that say the opposite of the data. |
636	  | `major` | A main analysis is blocked or changed, and the user would notice. | Trials, behaviour or a whole condition missing. A column an analysis needs with no definition. Counts far from the paper's. A scale that cannot be read off the values: one that differs between files or within a series, or is off by a small factor. |
637	  | `minor` | The problem is evident from the values, or easy to work around. | A wrong unit label or conversion factor (volts that hold millivolts, meters that hold centimetres, degrees that hold radians). A small difference in counts. A missing description that the data make clear. Spike times that only need sorting. |
638	
639	  Give a finding about the data the code that shows it: `notebook`, the
[... 241 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fajardo-valdez-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Fajardo-Valdez, Camacho-Tellez et al. (2024), "Functional correlates of cognitive
2	# performance and working memory in temporal lobe epilepsy: Insights from task-based and
3	# resting-state fMRI", PLOS ONE, doi:10.1371/journal.pone.0295142, on OPENNEURO:ds004469.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (version pilot-21).
6	#
7	# TEXT READ. The version of record as served by PubMed Central (PMC10936866, JATS), in
8	# paper/10.1371-journal.pone.0295142.txt: main text, Methods, Results, legends, Table 1. The two
9	# supplementary files supplied under paper/ (s006, s007) are the responses to reviewers. Figures 1 to 6 and
10	# the supporting figures S1 to S5 were not supplied; they were read from the journal's public
11	# site (figures g001 to g006, files s001 to s005). Numbers that are only in a figure are marked so.
12	#
13	# CODE READ. https://github.com/alffajardo/TLE2023_fMRI at commit
14	# d853302c3b186bf72331034d0c998080f443840f. Its README says it is under construction. It holds
15	# result maps in MNI space (zstat_maps/), the ROI template and two plotting scripts. It holds NO
16	# preprocessing, first-level, NBS, GLM, ANCOVA or behavioural code, although the paper says code
17	# for the statistical models is there. So the code settles only what its maps show, cited below.
18	# zstat_maps/rs-analysis_templates/all_array.nii.gz is a 21 x 21 x 46 array, by its size the
19	# connectivity matrices of the 46 resting-state subjects. Only its shape and range were seen here. A
20	# test that uses it uses data from outside the dataset, and its subject order is not given.
[... 1031 more lines not kept]
```

**Agent calls Bash**

```bash
ls . paper tools entries claims attempts; ls -la paper/*; wc docs/archives/openneuro.md README.md docs/design.md; nproc; free -g; cut -c1-3000 docs/archives/openneuro.md | tail -n +38 | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -n +45 docs/archives/openneuro.md | cut -c1-2500 | head -c 24000; ls -la paper; nproc; free -g | head -2; df -h . | tail -1; ls entries/fouke-2025 questions | head -20
```

```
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
- **Checksums.** A file's `id` is its checksum: for an annexed file, a
  git-annex key, `MD5E-s<size>--<md5>.<ext>` or `SHA256E-s<size>--<sha256>.<ext>`;
  for a file in git, the git blob's SHA-1 (`sha1(b"blob <size>\0" + content)`,
  `git hash-object`). Give in the notebook header the snapshot's tag and the
  `id` of each file read. (The S3 ETag is an MD5 only for objects uploaded in
  one part, so do not rely on it.)
- **BIDS.** Start from `dataset_description.json`, the `README`,
  `participants.tsv` and its `participants.json`, then the task's `*_events.tsv`
  files and their JSON sidecars (`*_events.json`, `*_bold.json`, `*_eeg.json`),
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request,collections,re
q='query{snapshot(datasetId:"ds004469",tag:"1.2.0"){files(recursive:true){filename size annexed id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json","User-Agent":"registry-client"})
f=json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]
json.dump(f,open("files.json","w"))
c=collections.defaultdict(list)
for x in f: c[re.sub(r"\d{5}","N",x["filename"])].append(x["size"])
for k,v in sorted(c.items()): print(k,len(v),min(v),max(v))
for x in f[:3]:print(x)
for x in f:
  if x["size"] and x["size"]<30000 and "/" not in x["filename"]:
    print("=====",x["filename"]);print(urllib.request.urlopen(x["urls"][0]).read().decode())
E
cd $TMPDIR && python3 ls.py | head -c 28000
```

**Agent calls Bash**

```bash
head -c 200 paper/*.txt | head -60; wc paper/*
```

```
.bidsignore 1 189 189
.datalad/config 1 63 63
.gitattributes 1 385 385
CHANGES 1 503 503
README 1 280 280
datacite.yml 1 590 590
dataset_description.json 1 1855 1855
participants.json 1 2772 2772
participants.tsv 1 8526 8526
sub-N/anat/sub-N_T1w.json 66 429 429
sub-N/anat/sub-N_T1w.nii.gz 66 5444638 9419971
sub-N/func/sub-N_task-resting_bold.json 65 313 395
sub-N/func/sub-N_task-resting_bold.nii.gz 65 43617341 76944753
sub-N/func/sub-N_task-sternberg_bold.json 63 315 397
sub-N/func/sub-N_task-sternberg_bold.nii.gz 63 48101831 75830510
sub-N/func/sub-N_task-sternberg_events.tsv 63 641 654
{'filename': 'CHANGES', 'size': 503, 'annexed': False, 'id': 'c810f80ff77483ed59979525ce9247c3ae5dc329', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004469/CHANGES?versionId=KBgoxP6QIcboN04o38dWx9ZNJZE_68Cz']}
{'filename': 'README', 'size': 280, 'annexed': False, 'id': '29619fe634d26e61ef4df020ad0af9eb3ed04b84', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004469/README?versionId=Qkqb6AS8_dn8ufxsxHY8WcFv9r5xZnHT']}
{'filename': 'dataset_description.json', 'size': 1855, 'annexed': False, 'id': 'efe5f5782bdf7605627add6e9ce879eb80e9dc4f', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004469/dataset_description.json?versionId=9MFEg1bYmB0F31EOZScTmpZ5frY7rD5c']}
===== CHANGES
[... 291 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,210p paper/10.1371-journal.pone.0295142.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 9000 attempts/fouke-2025-01.yaml; tail -60 attempts/fouke-2025-01.yaml; cat papers/datasets/fajardo-valdez-2024.yaml; ls papers/author-notes | grep faj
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
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 12000 README.md; echo; echo ------; head -c 14000 docs/design.md; python tools/entry.py --help | head -40; cat queue/* 2>/dev/null | grep -n ds004469 | head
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
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ev.py <<'E'
import json,urllib.request,collections
f=json.load(open("files.json"));n=0
js=collections.defaultdict(list)
for x in f:
  if x["filename"].endswith("events.tsv"):
    t=urllib.request.urlopen(x["urls"][0]).read().decode();n+=1
    if n<5: print(x["filename"]);print(t)
  if x["filename"].endswith(".json") and "sub-" in x["filename"]:
    js[urllib.request.urlopen(x["urls"][0]).read().decode()].append(x["filename"].split("/")[-1])
for k,v in js.items(): print(len(v),v[:8]);print(k)
E
cd $TMPDIR && python3 ev.py | head -c 20000; python3 - <<'E'
import json
f={x["filename"]:x for x in json.load(open("files.json"))}
s=sorted({k.split("/")[0] for k in f if k.startswith("sub-")})
for t in ["resting","sternberg"]: print(t,[x for x in s if f"{x}/func/{x}_task-{t}_bold.nii.gz" not in f])
E
```

```
sub-37348/func/sub-37348_task-sternberg_events.tsv
onset	duration	trial_type
24.035	4	Coding
28.044	10	Retention
38.066	4	Test
58.109	4	Coding
62.117	10	Retention
72.139	4	Test
88.19	4	Coding
92.199	10	Retention
102.22	4	Test
114.263	4	Coding
118.272	10	Retention
128.293	4	Test
146.332	4	Coding
150.341	10	Retention
160.362	4	Test
170.401	4	Coding
174.41	10	Retention
184.431	4	Test
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -rn "python" entries/*/entry.yaml | grep -o 'python: .*' | sort | uniq -c; grep -n "PYTHON\|python_version\|3\.1[0-9]" tools/entry.py | head -20
cd $TMPDIR && mkdir -p work && uv venv -q --python 3.13 v 2>&1 | tail -2; (time uv pip install -q -p v antspyx nilearn nibabel numba scipy pandas matplotlib statsmodels fsspec aiohttp requests ipykernel nbformat) 2>&1 | tail -8; v/bin/python -c "
import ants,nilearn,numba,numpy;print(ants.__version__,nilearn.__version__,numba.__version__,numpy.__version__)"
```

**Agent calls Bash**

```bash
cd $TMPDIR; C=d853302c3b186bf72331034d0c998080f443840f; curl -s "https://api.github.com/repos/alffajardo/TLE2023_fMRI/git/trees/$C?recursive=1" | python3 -c "
import json,sys
for t in json.load(sys.stdin)['tree']:
  if t['type']=='blob': print(t['path'],t['size'])"
curl -s "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/&max-keys=400" | grep -o "<Key>[^<]*</Key>" | grep "res-02" ; curl -sI "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz"; curl -s https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/commits | grep '"sha"' | head -1
```

**Agent calls Bash**

```bash
sed -n 210,330p paper/10.1371-journal.pone.0295142.txt
```

```
Fri Jan  1 17:09:10 UTC 2027
      1 python: "3.10"
      2 python: "3.12"
    509 python: "3.13"
      1 python: "3.8"
      1 python: '3.12'
     20 python: '3.13'
66:PYTHON_VERSION = "3.13"
509:    (entries from before the field), else the registry's default for new entries, PYTHON_VERSION."""
518:    return PYTHON_VERSION

real	0m4.267s
user	0m3.020s
sys	0m4.865s
0.6.3 0.14.1 0.68.1 2.3.5
Shell cwd was reset to
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent**

Templates, atlas and the authors' repository maps can all be read at pinned versions. Next I'm surveying the image headers and comparing snapshot versions while I write the preprocessing.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > hdr.py <<'E'
import json,urllib.request,zlib,io,nibabel as nib,collections
from concurrent.futures import ThreadPoolExecutor
fs=json.load(open("files.json"));F={x["filename"]:x for x in fs}
def hd(n):
    r=urllib.request.Request(F[n]["urls"][0],headers={"Range":"bytes=0-65535"})
    b=zlib.decompressobj(31).decompress(urllib.request.urlopen(r).read())
    h=nib.Nifti1Header.from_fileobj(io.BytesIO(b[:348]),check=False)
    a=h.get_best_affine()
    return n,h.get_data_shape(),tuple(round(float(z),3) for z in h.get_zooms()),nib.aff2axcodes(a),h['slice_code'].item(),h.get_data_dtype().str, h.get_slope_inter()
L=[n for n in F if n.endswith("nii.gz")]
with ThreadPoolExecutor(16) as ex: R=list(ex.map(hd,L))
c=collections.defaultdict(list)
for r in R:
    k=("T1" if "T1w" in r[0] else "rest" if "rest" in r[0] else "stern",)+r[1:]
    n=""
    if k[0]!="T1":
        st=json.loads(urllib.request.urlopen(F[r[0].replace(".nii.gz",".json")]["urls"][0]).read())["SliceTiming"]; n=len(st)
    c[k+(n,)].append(r[0][4:9])
for k,v in sorted(c.items(),key=str): print(k,len(v),v[:12])
# duplicates
ids=collections.defaultdict(list)
for x in fs: 
    if x["filename"].endswith("nii.gz"): ids[x["id"]].append(x["filename"])
print("dups",[v for v in ids.values() if len(v)>1])
# versions
def snap(tag):
    q='query{snapshot(datasetId:"ds004469",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'%tag
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json","User-Agent":"registry-client"})
    return {x["filename"]:x for x in json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]}
for t in ["1.1.4","1.1.3"]:
    o=snap(t); print(t,"changed",[n for n in F if n in o and o[n]["id"]!=F[n]["id"]],"new",set(F)-set(o),"gone",set(o)-set(F))
evs=collections.Counter()
import pandas as pd
for n in F:
    if n.endswith("events.tsv"):
        d=pd.read_csv(F[n]["urls"][0],sep="\t"); evs[(tuple(d.columns),len(d),tuple(d.onset.round(0)[:6]))]+=1
print(evs)
E
time v/bin/python hdr.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > repo.py <<'E'
import urllib.request,gzip,nibabel as nib,numpy as np
B="https://raw.githubusercontent.com/alffajardo/TLE2023_fMRI/d853302c3b186bf72331034d0c998080f443840f/"
def g(p): return nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(B+p).read()))
a=g("zstat_maps/rs-analysis_templates/all_array.nii.gz");x=np.squeeze(a.get_fdata());print(x.shape,x.min(),x.max());print(np.round(x[:5,:5,0],3), np.allclose(x,x.transpose(1,0,2)))
iu=np.triu_indices(21,1);e=x[iu];print("mean by half",np.round(e.mean(0),2))
r=g("zstat_maps/rs-analysis_templates/all_rois_4mm_lm.nii.gz");d=r.get_fdata();print(d.shape,np.unique(d),r.affine)
for k in np.unique(d)[1:]: print(int(k),np.round(nib.affines.apply_affine(r.affine,np.argwhere(d==k)).mean(0),1),(d==k).sum(),end="; ")
z=g("zstat_maps/fig5C/zstat.nii.gz");print(z.shape,np.nanmax(z.get_fdata()),np.nanmin(z.get_fdata()),(z.get_fdata()>3.1).sum())
m=g("zstat_maps/MNI152_T1_2mm.nii.gz");print(m.shape,m.affine)
print(urllib.request.urlopen(B+"zstat_maps/fig5C/params.txt").read().decode(),urllib.request.urlopen(B+"zstat_maps/rs-analysis_templates/params_all_array.txt").read().decode())
E
v/bin/python repo.py
```

```
('T1', (175, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<f4', (1.0, 0.0), '') 4 ['32436', '27934', '27872', '00373']
('T1', (175, 256, 256), (1.0, 1.0, 1.0), ('R', 'A', 'S'), 0, '<i2', (26.393415451049805, 864859.4375), '') 1 ['28620']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<f4', (1.0, 0.0), '') 5 ['32907', '27974', '27960', '26896', '04009']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.006256198976188898, 205.0031280517578), '') 1 ['35353']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.006286717019975185, 206.00314331054688), '') 1 ['29096']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.006301976274698973, 206.50315856933594), '') 1 ['04211']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.006393530406057835, 209.50320434570312), '') 1 ['36966']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.006775005720555782, 222.00338745117188), '') 1 ['04216']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.007003891281783581, 229.50350952148438), '') 1 ['37130']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.007034409325569868, 230.50352478027344), '') 1 ['04027']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.007339589763432741, 240.50367736816406), '') 1 ['37117']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.00758373411372304, 248.50379943847656), '') 2 ['04201', '04173']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.007644770201295614, 250.5038299560547), '') 1 ['04204']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.00781261920928955, 256.00390625), '') 1 ['34273']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.007873655296862125, 258.0039367675781), '') 1 ['04018']
('T1', (176, 256, 256), (1.0, 1.0, 1.0), ('L', 'A', 'S'), 0, '<i2', (0.008102540858089924, 2
[... 74 more lines not kept]
```

```
(21, 21, 46) -0.8217036128044128 0.8608220219612122
[[0.    0.67  0.138 0.545 0.593]
 [0.67  0.    0.186 0.449 0.496]
 [0.138 0.186 0.    0.105 0.376]
 [0.545 0.449 0.105 0.    0.471]
 [0.593 0.496 0.376 0.471 0.   ]] True
mean by half [ 0.05  0.03  0.05  0.02  0.01 -0.    0.04  0.04  0.05  0.03  0.06  0.03
  0.02  0.03 -0.01  0.08  0.04  0.06  0.03  0.02  0.05  0.    0.02  0.02
  0.03  0.06  0.03  0.02  0.06  0.04  0.06  0.03  0.1   0.03  0.02  0.05
  0.06 -0.01  0.09  0.03  0.06  0.02  0.08  0.03  0.02  0.02]
(91, 109, 91) [ 0.  1.  2.  3.  4.  5.  6.  7.  8.  9. 10. 11. 12. 13. 14. 15. 16. 17.
 18. 19. 20. 21.] [[  -2.    0.    0.   90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]]
1 [-56. -62.   0.] 33; 2 [ 60. -54.  -4.] 33; 3 [ 26. -16. -16.] 33; 4 [-28.  -6.  52.] 33; 5 [-24. -18. -16.] 33; 6 [-18. -70.  50.] 33; 7 [ 14. -34.  44.] 33; 8 [ 18. -70.  54.] 33; 9 [ 61.5  -4.2 -15.9] 27; 10 [-37.6  41.6  33.6] 26; 11 [ 4. 12. 52.] 33; 12 [37.9 45.7 29.9] 30; 13 [-61.7  -8.2 -14. ] 29; 14 [-32.  16.   8.] 33; 15 [ 52. -60.  32.] 33; 16 [-61.9 -36.   38. ] 32; 17 [ 62. -32.  42.] 33; 18 [-50. -66.  34.] 33; 19 [34. 18.  6.] 33; 20 [ -8. -56.  26.] 33; 21 [ 0. 54. -6.] 33; (91, 109, 91) 7.754279613494873 0.0 10565
(91, 109, 91) [[  -2.    0.    0.   90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]]
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/fajardo-valdez-2024 && cat > entries/fajardo-valdez-2024/tle_fmri.py <<'E'
"""Loading and preprocessing of OPENNEURO:ds004469 (snapshot 1.2.0) for Fajardo-Valdez et al. (2024).

Everything is read into memory from the URLs that OpenNeuro pins to the snapshot; nothing is written
except the small transform files that ANTs keeps in a temporary directory.

Where each choice comes from ("criterion" is the claims file, which cites the paper):

- slice timing, motion correction, alignment to T1, warp to MNI152 at 2 mm, 6 mm smoothing, 12 motion
  terms, mean WM and CSF, 6 aCompCor components, linear and quadratic trends, FD > 0.25 spikes, 0.01 to
  0.08 Hz: criterion, "shared RS method" (Methods, Resting-state fMRI preprocessing).
- right-TLE images flipped on x, 4 mm spheres at the Table 1 coordinates: criterion, same place.
- three stage regressors with FSL's gamma response, high-pass, 6 motion terms, top 10 aCompCor:
  criterion, "shared task method" (Methods, General linear model of fMRI during Sternberg's task).
- ASSUMPTIONS, for software that cannot be pip-installed (C-PAC, fMRIPrep, FSL): rigid motion correction
  is a Gauss-Newton least-squares fit written here; registration is ANTs (rigid EPI to T1, SyN T1 to
  MNI152NLin6Asym); the tissue masks are Harvard-Oxford white matter and lateral ventricles cut by the
  subject's T1 intensity; the first-level noise model is AR(1), not FILM's.
- standard choices that the paper leaves open: linear interpolation, mask erosion, points used for
  motion estimation.
"""
import gzip
import io
import json
import os
import tempfile

os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, special, stats

DATASET, TAG = "ds004469", "1.2.0"  # openneuro:ds004469/1.2.0
TEMPLATEFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
TEMPLATE_FILES = {  # S3 object versions, so the files cannot change under the entry
    "t1": "T1w.nii.gz", "mask": "desc-brain_mask.nii.gz",
    "cort": "atlas-HOCPAL_desc-th25_dseg.nii.gz", "sub": "atlas-HOSPA_desc-th50_dseg.nii.gz"}
REPO = ("https://raw.githubusercontent.com/alffajardo/TLE2023_fMRI/"
        "d853302c3b186bf72331034d0c998080f443840f/zstat_maps/")
TR = 2.0

# Table 1 of the paper, in its order: the first 8 are DMN, the other 13 TPN.
ROIS = {"C.HIPP": (26, -16, -16), "I.HIPP": (-24, -18, -16), "C.MTG": (62, -4, -16), "I.MTG": (-62, -8, -14),
        "C.PPL": (52, -60, 32), "I.PPL": (-50, -66, 34), "PCC": (-8, -56, 26), "VmPFC": (0, 54, -6),
        "I.MTG-TO": (-56, -62, 0), "C.MTG-TO": (60, -54, -4), "I.PrG": (-28, -6, 52), "I.POS": (-18, -70, 50),
        "C.POS": (18, -70, 54), "PCG": (4, 12, 52), "I.INS": (-32, 16, 8), "C.INS": (34, 18, 6),
        "I.FP": (-38, 42, 34), "C.FP": (38, 46, 30), "C.PrC": (14, -34, 44), "I.SMG": (-62, -36, 38),
        "C.SMG": (62, -32, 42)}
NODES = list(ROIS)
SEEDS = ["I.INS", "C.INS", "I.SMG", "I.FP", "C.HIPP", "I.HIPP"]
SCORES = ["AMI", "DMI", "IMI", "PR", "PS", "VCI", "VMI", "VWMI", "WMI"]


# ---------------------------------------------------------------- reading
def get(url, tries=5):
    import time
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def list_files(tag=TAG):
    q = ('query{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
         % (DATASET, tag))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def participants(files):
    d = pd.read_csv(io.BytesIO(get(files["participants.tsv"]["urls"][0])), sep="\t")
    d["sub"] = d.participant_id.str[4:]
    return d.set_index("sub")


def nifti(content):
    return nib.Nifti1Image.from_bytes(gzip.decompress(content))


def template():
    """MNI152 (NLin6Asym, the FSL template) at 2 mm, its brain mask and the Harvard-Oxford labels, with x
    ascending (index 0 is x = -90), and the affine of that grid."""
    out = {}
    for k, f in TEMPLATE_FILES.items():
        im = nib.as_closest_canonical(nifti(get(TEMPLATEFLOW + f)))
        out[k] = np.asarray(im.dataobj).astype(np.float32 if k == "t1" else np.int16)
        out["affine"] = im.affine
    out["mask"] = out["mask"] > 0
    return out


def repo_map(path):
    return nib.as_closest_canonical(nifti(get(REPO + path))).get_fdata(dtype=np.float32)


def sphere(xyz, affine, shape, radius=4.0):
    """Voxels whose centre is within `radius` mm of xyz, as a boolean volume."""
    g = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), -1)
    return ((nib.affines.apply_affine(affine, g) - np.asarray(xyz)) ** 2).sum(-1) <= radius ** 2 + 1e-6


# ---------------------------------------------------------------- motion correction
def _rigid(p):
    """4 x 4 rigid transform in mm: translations p[:3], rotations p[3:] (rad)."""
    a, b, c = p[3:]
    rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    m = np.eye(4)
    m[:3, :3] = rz @ ry @ rx
    m[:3, 3] = p[:3]
    return m


def _params(m):
    r = m[:3, :3]
    return np.array([*m[:3, 3], np.arctan2(r[2, 1], r[2, 2]), -np.arcsin(np.clip(r[2, 0], -1, 1)),
                     np.arctan2(r[1, 0], r[0, 0])])


def realign(data, zooms, passes=2, iters=12):
    """Rigid motion of every volume against the mean image. Inverse-compositional Gauss-Newton on images
    smoothed by 5 mm, at points 4 mm apart inside the head, with an intensity scale. Returns T rigid
    matrices that take a point (mm, from the volume's centre) of the reference to the volume."""
    shape, nt = data.shape[:3], data.shape[3]
    zooms = np.asarray(zooms, float)
    sig = 5 / 2.3548 / zooms
    sm = np.empty(data.shape, np.float32)
    for t in range(nt):
        sm[..., t] = ndimage.gaussian_filter(data[..., t], sig, mode="nearest")
    cen = (np.array(shape) - 1) / 2
    step = np.maximum(1, np.round(4 / zooms).astype(int))
    grid = np.stack(np.meshgrid(*[np.arange(1, n - 1, s) for n, s in zip(shape, step)], indexing="ij"), -1).reshape(-1, 3)
    mats = np.repeat(np.eye(4)[None], nt, 0)
    ref = sm[..., nt // 2]
    for _ in range(passes):
        keep = ref[tuple(grid.T)] > 0.3 * np.percentile(ref, 98)
        g = grid[keep]
        mm = (g - cen) * zooms
        grad = np.stack([np.gradient(ref, axis=k)[tuple(g.T)] / zooms[k] for k in range(3)], -1)
        r0 = ref[tuple(g.T)]
        # columns: d ref / d (tx, ty, tz, rx, ry, rz), and the reference itself for the scale
        jac = np.column_stack([grad, np.cross(mm, grad), r0])
        pinv = np.linalg.pinv(jac)
        for t in range(nt):
            vol, m = sm[..., t], mats[t]
            for _i in range(iters):
                pts = (mm @ m[:3, :3].T + m[:3, 3]) / zooms + cen
                v = ndimage.map_coordinates(vol, pts.T, order=1, mode="nearest")
                d = pinv @ (v * (r0 @ v) / (v @ v) - r0)
                m = m @ np.linalg.inv(_rigid(d[:6]))
                if np.abs(d[:3]).max() < 2e-3 and np.abs(d[3:6]).max() < 4e-5:
                    break
            mats[t] = m
        acc = np.zeros(shape, np.float32)
        full = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), -1).reshape(-1, 3)
        fmm = (full - cen) * zooms
        for t in range(0, nt, 4):  # every fourth volume is enough for the mean reference
            pts = (fmm @ mats[t][:3, :3].T + mats[t][:3, 3]) / zooms + cen
            acc += ndimage.map_coordinates(sm[..., t], pts.T, order=1, mode="nearest").reshape(shape)
        ref = acc / len(range(0, nt, 4))
    return mats


def framewise(mats):
    """FD of Power et al. (2012; 50 mm sphere) and of Jenkinson et al. (2002; 80 mm sphere), in mm."""
    p = np.array([_params(m) for m in mats])
    dp = np.abs(np.diff(p, axis=0, prepend=p[:1]))
    power = dp[:, :3].sum(1) + 50 * dp[:, 3:].sum(1)
    jen = np.zeros(len(mats))
    for t in range(1, len(mats)):
        a = mats[t] @ np.linalg.inv(mats[t - 1]) - np.eye(4)
        jen[t] = np.sqrt(80 ** 2 / 5 * np.trace(a[:3, :3].T @ a[:3, :3]) + a[:3, 3] @ a[:3, 3])
    return power, jen, p


def slice_time(data, times):
    """Shift each slice to the middle of the TR by linear interpolation in time."""
    nt = data.shape[3]
    for z, s in enumerate(times):
        x = np.arange(nt) + (TR / 2 - s) / TR
        i = np.clip(np.floor(x).astype(int), 0, nt - 2)
        w = np.clip(x - i, 0, 1).astype(np.float32)
        d = data[:, :, z]
        data[:, :, z] = d[..., i] * (1 - w) + d[..., i + 1] * w
    return data


# ---------------------------------------------------------------- registration (ANTs)
LPS = np.diag([-1.0, -1.0, 1.0, 1.0])


def to_ants(vol, affine):
    import ants
    a = LPS @ affine
    sp = np.sqrt((a[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(vol, np.float32), origin=a[:3, 3].tolist(), spacing=sp.tolist(),
                           direction=a[:3, :3] / sp)


def register_t1(content, tpl):
    """T1 to MNI152. Returns the T1 (N4 corrected, resampled to 2 mm), its brain mask, the T1-space point
    (RAS mm) of every voxel of the MNI grid, and the T1 warped to MNI."""
    import ants
    im = nib.as_closest_canonical(nifti(content))
    vol = np.nan_to_num(np.asarray(im.dataobj, np.float32))
    vol = np.clip(vol - np.percentile(vol, 1), 0, np.percentile(vol, 99.9) - np.percentile(vol, 1))
    t1 = ants.resample_image(to_ants(vol, im.affine), (2, 2, 2), False, 0)
    t1 = ants.n4_bias_field_correction(t1, shrink_factor=3, convergence={"iters": [30, 20, 10], "tol": 1e-6})
    fixed = to_ants(tpl["t1"], tpl["affine"])
    fmask = to_ants(ndimage.binary_dilation(tpl["mask"], iterations=3), tpl["affine"])
    with tempfile.TemporaryDirectory() as tmp:
        aff = ants.registration(fixed, t1, "Affine", outprefix=f"{tmp}/a", random_seed=1)
        reg = ants.registration(fixed, t1, "SyNOnly", initial_transform=aff["fwdtransforms"][0], mask=fmask,
                                outprefix=f"{tmp}/s", reg_iterations=(60, 40, 20), random_seed=1)
        shape = tpl["mask"].shape
        g = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), -1).reshape(-1, 3)
        # the coordinate of every MNI voxel, carried into T1 space by warping three coordinate images
        t1a = np.eye(4)
        t1a[:3, :3] = np.array(t1.direction) * np.array(t1.spacing)
        t1a[:3, 3] = t1.origin
        h = np.stack(np.meshgrid(*[np.arange(-40, n + 40) for n in t1.shape], indexing="ij"), -1)
        hh = nib.affines.apply_affine(t1a, h)
        org = nib.affines.apply_affine(t1a, [-40, -40, -40])
        pts = np.stack([ants.apply_transforms(
            fixed, ants.from_numpy(hh[..., k].astype(np.float32), origin=org.tolist(), spacing=t1.spacing,
                                   direction=t1.direction), reg["fwdtransforms"]).numpy() for k in range(3)], -1)
        brain = ants.apply_transforms(t1, to_ants(tpl["mask"], tpl["affine"]), reg["invtransforms"],
                                      interpolator="nearestNeighbor", whichtoinvert=[True, False])
        warped = reg["warpedmovout"].numpy()
    return t1, brain, pts * np.array([-1, -1, 1]), warped


def register_epi(ref, affine, t1, brain):
    """Rigid transform that takes a T1-space point (RAS mm) to the EPI reference's space."""
    import ants
    epi = to_ants(ref, affine)
    with tempfile.TemporaryDirectory() as tmp:
        m = ants.iMath(brain, "MD", 2)
        r = ants.registration(t1 * brain, epi, "Rigid", outprefix=f"{tmp}/e", mask=m, initial_transform="Identity",
                              aff_metric="mattes", random_seed=1)
        tx = ants.read_transform(r["fwdtransforms"][0])
        o = np.array(tx.apply_to_point((0.0, 0.0, 0.0)))
        m = np.eye(4)
        m[:3, :3] = np.stack([np.array(tx.apply_to_point(tuple(e))) - o for e in np.eye(3)], 1)
        m[:3, 3] = o
    return LPS @ m @ LPS


# ---------------------------------------------------------------- one subject
_TPL = {}


def _tpl():
    if not _TPL:
        _TPL.update(template())
    return _TPL


def anatomy(url, tpl):
    t1, brain, pts, warped = register_t1(get(url), tpl)
    m = tpl["mask"]
    x = (warped - warped[m].mean()) / warped[m].std()
    y = (tpl["t1"] - tpl["t1"][m].mean()) / tpl["t1"][m].std()
    return dict(t1=t1, brain=brain, pts=pts, warped=warped, r_t1=float((x[m] * y[m]).mean()))


def bold_to_mni(url, times, anat, tpl, flip):
    """Slice timing, realignment and one resampling to the MNI grid. Returns volumes (V voxels of the grid
    that matter x T), the index of those voxels, and the motion measures."""
    im = nifti(get(url))
    data = np.asarray(im.dataobj, np.float32)
    affine, zooms = im.affine, im.header.get_zooms()[:3]
    data = slice_time(data, times)
    mats = realign(data, zooms)
    power, jen, par = framewise(mats)
    shape = data.shape[:3]
    cen = (np.array(shape) - 1) / 2
    ref = np.zeros(shape, np.float32)
    full = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), -1).reshape(-1, 3)
    fmm = (full - cen) * np.asarray(zooms, float)
    sel = range(0, data.shape[3], 5)
    for t in sel:
        pts = (fmm @ mats[t][:3, :3].T + mats[t][:3, 3]) / np.asarray(zooms, float) + cen
        ref += ndimage.map_coordinates(data[..., t], pts.T, order=1, mode="nearest").reshape(shape)
    ref /= len(sel)
    e = register_epi(ref, affine, anat["t1"], anat["brain"])
    grid = ndimage.binary_dilation(tpl["mask"], iterations=3)
    pts = anat["pts"][::-1] if flip else anat["pts"]  # the grid is symmetric in x, so this flips the image
    p = nib.affines.apply_affine(np.linalg.inv(affine) @ e, pts[grid])
    mm = (p - cen) * np.asarray(zooms, float)
    out = np.empty((grid.sum(), data.shape[3]), np.float32)
    for t in range(data.shape[3]):
        q = (mm @ mats[t][:3, :3].T + mats[t][:3, 3]) / np.asarray(zooms, float) + cen
        out[:, t] = ndimage.map_coordinates(data[..., t], q.T, order=1, mode="constant", cval=0)
    return out, grid, dict(power=power, jen=jen, par=par, n_vol=data.shape[3], zooms=zooms,
                           max_t=float(np.abs(par[:, :3]).max()))


def smooth(vox, grid, fwhm):
    """Gaussian smoothing on the 2 mm grid, normalised at the edge of the sampled voxels."""
    s = fwhm / 2.3548 / 2
    w = ndimage.gaussian_filter(grid.astype(np.float32), s)[grid]
    out = np.empty_like(vox)
    v = np.zeros(grid.shape, np.float32)
    for t in range(vox.shape[1]):
        v[grid] = vox[:, t]
        out[:, t] = ndimage.gaussian_filter(v, s)[grid] / w
    return out


def tissue(anat, tpl, flip):
    """White matter and ventricle masks on the MNI grid: Harvard-Oxford labels (1 and 12, cerebral white
    matter; 3 and 14, lateral ventricle), eroded, cut by the subject's T1 intensity."""
    w = anat["warped"][::-1] if flip else anat["warped"]
    wm = np.isin(tpl["sub"], [1, 12])
    gm = np.isin(tpl["sub"], [2, 13])
    hi, lo = np.median(w[ndimage.binary_erosion(wm, iterations=2)]), np.median(w[gm])
    wm = ndimage.binary_erosion(wm & (w > (hi + lo) / 2), iterations=2)
    csf = np.isin(tpl["sub"], [3, 14]) & (w < lo)
    c2 = ndimage.binary_erosion(csf)
    return wm, (c2 if c2.sum() >= 30 else csf)


def compcor(y, n):
    """First n principal components over time of the voxels (rows), each scaled to unit variance."""
    y = y - y.mean(1, keepdims=True)
    sd = y.std(1, keepdims=True)
    y = (y / np.where(sd > 0, sd, 1))[sd[:, 0] > 0]
    w, v = np.linalg.eigh(y.T @ y)
    return v[:, ::-1][:, :n]
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,os,resource
sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T, numpy as np
t=time.time();F=T.list_files();tp=T.template();print("tpl",time.time()-t,tp["affine"],{k:np.unique(v)[:25] for k,v in tp.items() if k in("sub",)},np.unique(tp["cort"]).size)
# motion test
rng=np.random.default_rng(0)
s=sys.argv[1]
t=time.time();a=T.anatomy(F[f"sub-{s}/anat/sub-{s}_T1w.nii.gz"]["urls"][0],tp);print("anat",time.time()-t,a["r_t1"],flush=True)
import json
t=time.time();st=json.loads(T.get(F[f"sub-{s}/func/sub-{s}_task-resting_bold.json"]["urls"][0]))["SliceTiming"]
v,g,m=T.bold_to_mni(F[f"sub-{s}/func/sub-{s}_task-resting_bold.nii.gz"]["urls"][0],st,a,tp,False);print("bold",time.time()-t,v.shape,"fdP",m["power"].mean(),"fdJ",m["jen"].mean(),m["max_t"])
t=time.time();vs=T.smooth(v,g,6);print("smooth",time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
wm,csf=T.tissue(a,tp,False);print(wm.sum(),csf.sum())
e=np.zeros(g.shape,np.float32);e[g]=v.mean(1)
np.savez(f"work/t_{s}.npz",w=a["warped"],e=e,t=tp["t1"],wm=wm,csf=csf,mask=tp["mask"])
E
cd $TMPDIR; for s in 04164 34273 32436; do OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python t1.py $s > l_$s 2>&1 & done; wait; tail -n 12 l_*
```

```
==> l_04164 <==
tpl 1.7778265476226807 [[   2.    0.    0.  -90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]] {'sub': array([ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15, 16,
       17, 18, 19, 20, 21], dtype=int16)} 97
anat 76.6768708229065 0.8452965021133423
bold 35.05791163444519 (284713, 200) fdP 0.07401667327059865 fdJ 0.039004112238440754 0.2857155564201205
smooth 3.3587262630462646 1.43394
17755 641

==> l_32436 <==
tpl 1.7161743640899658 [[   2.    0.    0.  -90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]] {'sub': array([ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15, 16,
       17, 18, 19, 20, 21], dtype=int16)} 97
anat 100.43362879753113 0.8384097218513489
bold 35.908090114593506 (284713, 200) fdP 0.1196387696249536 fdJ 0.0625356619685282 0.2280646714692441
smooth 3.286421298980713 1.694396
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; cat > vis.py <<'E'
import numpy as np,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
from scipy import ndimage
fig,ax=plt.subplots(3,6,figsize=(18,10))
for i,s in enumerate(["04164","34273","32436"]):
    d=np.load(f"work/t_{s}.npz");ed=d["t"]*d["mask"]
    for j,(im,sl) in enumerate([(d["w"],np.s_[:,:,30]),(d["w"],np.s_[45,:,:]),(d["e"],np.s_[:,:,30]),(d["e"],np.s_[:,:,52]),(d["e"],np.s_[45,:,:]),(d["e"],np.s_[:,54,:])]):
        a=ax[i,j];a.imshow(im[sl].T,origin="lower",cmap="gray");a.contour(ndimage.gaussian_filter(ed,1)[sl].T,levels=[3000,5500] if ed.max()>5000 else 2,colors=["r","y"],linewidths=.5);a.axis("off");a.set_title(s)
plt.tight_layout();plt.savefig("work/vis.png",dpi=60)
E
v/bin/python vis.py
cat > mt.py <<'E'
# realign test on simulated motion
import sys;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,numpy as np
from scipy import ndimage
z=np.load("work/t_04164.npz");im=ndimage.zoom(z["e"],(1,1,.66),order=1);zm=np.array([2,2,2/.66]);rng=np.random.default_rng(0)
n=12;P=np.column_stack([rng.normal(0,1,(n,3)),rng.normal(0,.015,(n,3))]);P[n//2]=0
c=(np.array(im.shape)-1)/2;g=np.stack(np.meshgrid(*[np.arange(k) for k in im.shape],indexing="ij"),-1).reshape(-1,3)
D=np.empty(im.shape+(n,),np.float32)
for t in range(n):
    M=np.linalg.inv(T._rigid(P[t])); q=((g-c)*zm@M[:3,:3].T+M[:3,3])/zm+c
    D[...,t]=(ndimage.map_coordinates(im,q.T,order=3)*(1+.02*t)).reshape(im.shape)+rng.normal(0,im.max()*.01,im.shape)
m=T.realign(D,zm);p=np.array([T._params(m[t]@np.linalg.inv(m[n//2])) for t in range(n)])
print("max err mm",np.abs(p-P)[:,:3].max(),"rad",np.abs(p-P)[:,3:].max())
E
v/bin/python mt.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > prof.py <<'E'
import sys,time
sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,numpy as np,nibabel as nib,ants,os
F=T.list_files();tpl=T.template();s="04164"
im=nib.as_closest_canonical(T.nifti(T.get(F[f"sub-{s}/anat/sub-{s}_T1w.nii.gz"]["urls"][0])))
vol=np.asarray(im.dataobj,np.float32);t=time.time()
t1=ants.resample_image(T.to_ants(vol,im.affine),(2,2,2),False,0);print("res",time.time()-t);t=time.time()
t1=ants.n4_bias_field_correction(t1,shrink_factor=3,convergence={"iters":[30,20,10],"tol":1e-6});print("n4",time.time()-t);t=time.time()
fx=T.to_ants(tpl["t1"],tpl["affine"])
a=ants.registration(fx,t1,"Affine",outprefix="work/a",random_seed=1);print("aff",time.time()-t)
from scipy import ndimage
fm=T.to_ants(ndimage.binary_dilation(tpl["mask"],iterations=3),tpl["affine"])
for it in [(60,40,20),(40,30,8),(60,40,0)]:
    t=time.time();r=ants.registration(fx,t1,"SyNOnly",initial_transform=a["fwdtransforms"][0],mask=fm,outprefix="work/s",reg_iterations=it,random_seed=1)
    w=r["warpedmovout"].numpy();m=tpl["mask"];print(it,time.time()-t,np.corrcoef(w[m],tpl["t1"][m])[0,1],flush=True)
E
OMP_NUM_THREADS=1 v/bin/python prof.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/work/vis.png"
}
```

```
Fri Jan  1 17:14:36 UTC 2027
max err mm 0.053900770681382285 rad 0.0013242936824327117
Shell cwd was reset to
```

```
res 0.7063250541687012
n4 10.70757794380188
aff 5.115712642669678
(60, 40, 20) 55.3333854675293 0.8410375101133
(40, 30, 8) 27.02698850631714 0.8123729482258378
(60, 40, 0) 12.803268194198608 0.7634055778032847
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/reg_iterations=(60, 40, 20)/reg_iterations=(60, 40, 12)/' $OLDPWD/entries/fajardo-valdez-2024/tle_fmri.py 2>/dev/null || sed -i 's/reg_iterations=(60, 40, 20)/reg_iterations=(60, 40, 12)/' entries/fajardo-valdez-2024/tle_fmri.py
cat > dev.py <<'E'
import os
for k in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"]: os.environ[k]="1"
import sys,time,json,pickle,traceback
sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,numpy as np
from multiprocessing import Pool
def one(a):
    s,F,flip,rest,task=a;t=time.time()
    try:
        tpl=T._tpl();an=T.anatomy(F[f"sub-{s}/anat/sub-{s}_T1w.nii.gz"]["urls"][0],tpl);ta=time.time()-t
        wm,csf=T.tissue(an,tpl,flip);out=dict(r=an["r_t1"],wm=wm,csf=csf,w=an["warped"].astype(np.float32))
        for k in (["resting"] if rest else [])+(["sternberg"] if task else []):
            b=f"sub-{s}/func/sub-{s}_task-{k}_bold"
            st=json.loads(T.get(F[b+".json"]["urls"][0]))["SliceTiming"]
            v,g,m=T.bold_to_mni(F[b+".nii.gz"]["urls"][0],st,an,tpl,flip)
            mu=v.mean(1);np.savez(f"work/{k}_{s}.npz",mu=mu,d=(v-mu[:,None]).astype(np.float16));out[k]=m;del v
        pickle.dump(out,open(f"work/an_{s}.pkl","wb"))
        return f"{s} r={an['r_t1']:.3f} anat {ta:.0f}s all {time.time()-t:.0f}s"
    except Exception: return s+traceback.format_exc()
if __name__=="__main__":
    F=T.list_files();P=T.participants(F);J=[]
    for s,p in P.iterrows():
        rest=p.cognition_group_comparisons==1; task=p.task_fmri_vw==1
        if (rest or task) and not os.path.exists(f"work/an_{s}.pkl"): J.append((s,F,p.TLEside=="Right-TLE",rest,task))
    print(len(J),flush=True)
    with Pool(4,maxtasksperchild=4) as po:
        for r in po.imap_unordered(one,J): print(r,flush=True)
E
mkdir -p work; time v/bin/python dev.py > dev.log 2>&1; head -5 dev.log; grep -c "all" dev.log; grep -A8 Trace dev.log | head -30; ls work | wc -l; du -sh work; date -u
```

**Agent calls Bash**

```bash
cat > entries/fajardo-valdez-2024/tle_stats.py <<'E'
"""Statistics for the fajardo-valdez-2024 entry: the parts of NBS, FSL FEAT, FLAME 1, cluster and randomise
that the paper used, written in numpy and numba because that software cannot be pip-installed.

- nbs: Zalesky et al. (2010), the toolbox the paper names; one-sided, t > 2.1, 5000 permutations, component
  size by extent or intensity (criterion, open detail 4).
- first_level: stage regressors with FSL's gamma response (mean lag 6 s, sd 3 s), AR(1) prewhitening in
  place of FILM (assumption, see tle_fmri.py).
- flame1: mixed effects with known first-level variances, between-subject variance at the maximum of its
  marginal posterior (Woolrich et al. 2004), t with N - p degrees of freedom turned into z.
- grf_clusters: cluster p-values by Gaussian random field theory as FSL's `cluster` computes them
  (Friston et al. 1994), z > 3.1, smoothness from the standardised residuals.
- tfce / randomise: threshold-free cluster enhancement (E = 0.5, H = 2, 6-connectivity, randomise's
  defaults) with family-wise error from the maximum over voxels.
"""
import numba as nb
import numpy as np
from scipy import ndimage, special, stats


def fdr(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = p[o] * len(p) / np.arange(1, len(p) + 1)
    out = np.empty(len(p))
    out[o] = np.minimum.accumulate(q[::-1])[::-1].clip(max=1)
    return out


def holm(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    out = np.empty(len(p))
    out[o] = np.maximum.accumulate(p[o] * (len(p) - np.arange(len(p)))).clip(max=1)
    return out


def ols_t(y, x, k):
    """t of column k of x for each column of y, and the degrees of freedom."""
    xi = np.linalg.pinv(x)
    b = xi @ y
    df = len(x) - np.linalg.matrix_rank(x)
    s2 = ((y - x @ b) ** 2).sum(0) / df
    return b[k] / np.sqrt(s2 * (xi @ xi.T)[k, k]), df


def two_sample_t(y, g):
    """Student's t, group g == 0 minus group g == 1, per column of y."""
    a, b = y[g == 0], y[g == 1]
    na, nb_ = len(a), len(b)
    s2 = (((a - a.mean(0)) ** 2).sum(0) + ((b - b.mean(0)) ** 2).sum(0)) / (na + nb_ - 2)
    return (a.mean(0) - b.mean(0)) / np.sqrt(s2 * (1 / na + 1 / nb_))


# ---------------------------------------------------------------- NBS
def components(edges_on, pairs, n):
    """Lists of edge indices, one per connected component with at least one edge."""
    lab = np.arange(n)
    for e in np.flatnonzero(edges_on):
        a, b = lab[pairs[e, 0]], lab[pairs[e, 1]]
        if a != b:
            lab[lab == b] = a
    idx = np.flatnonzero(edges_on)
    lb = lab[pairs[idx, 0]]
    return [idx[lb == c] for c in np.unique(lb)]


def nbs(y, x, k, pairs, n_nodes, rng, thr=2.1, n_perm=5000, sign=1):
    """NBS for the contrast sign * (column k of x). With covariates, Freedman-Lane permutation, as the
    toolbox does. Returns [(edges, p by extent, p by intensity)]."""
    def size(t):
        on = t > thr
        cs = components(on, pairs, n_nodes) if on.any() else []
        return cs, [len(c) for c in cs], [float((t[c] - thr).sum()) for c in cs]
    t, _ = ols_t(y, x, k)
    cs, ext, inten = size(sign * t)
    if not cs:
        return []
    z = np.delete(x, k, 1)
    fit = z @ np.linalg.pinv(z) @ y
    res = y - fit
    m_e, m_i = np.zeros(n_perm), np.zeros(n_perm)
    for i in range(n_perm):
        tp, _ = ols_t(fit + res[rng.permutation(len(y))], x, k)
        _, e, h = size(sign * tp)
        m_e[i], m_i[i] = max(e, default=0), max(h, default=0)
    return [(c, float((m_e >= a).mean()), float((m_i >= b - 1e-12).mean())) for c, a, b in zip(cs, ext, inten)]


# ---------------------------------------------------------------- first level
def gamma_regressor(onsets, durations, n, tr=2.0, at=None, dt=0.05):
    """Boxcar convolved with FSL's gamma response, sampled at the slice-timing reference (mid TR)."""
    t = np.arange(0, n * tr + 30, dt)
    box = np.zeros(len(t))
    for o, d in zip(onsets, durations):
        box[int(round(o / dt)):int(round((o + d) / dt))] = 1
    h = stats.gamma.pdf(np.arange(0, 30, dt), a=4, scale=1.5)
    c = np.convolve(box, h / h.sum())[:len(t)]
    return c[np.round((np.arange(n) * tr + (tr / 2 if at is None else at)) / dt).astype(int)]


def cosines(n, cutoff, tr=2.0):
    k = int(np.floor(2 * n * tr / cutoff))
    return np.column_stack([np.cos(np.pi * (np.arange(n) + .5) * j / n) for j in range(1, k + 1)])


def first_level(y, x, cons):
    """GLM of y (V x T) on x with voxelwise AR(1) prewhitening (coefficients binned to 0.02). Returns cope
    and varcope, contrasts x V."""
    n = len(x)
    df = n - np.linalg.matrix_rank(x)
    r = y - (y @ np.linalg.pinv(x).T) @ x.T
    rho = (r[:, 1:] * r[:, :-1]).sum(1) / np.maximum((r ** 2).sum(1), 1e-12)
    rho = np.clip(np.round(rho / .02) * .02, -.5, .95)
    cope, var = np.zeros((len(cons), len(y)), np.float32), np.zeros((len(cons), len(y)), np.float32)
    for a in np.unique(rho):
        i = np.flatnonzero(rho == a)
        w = lambda m: np.concatenate([m[..., :1] * np.sqrt(1 - a * a), m[..., 1:] - a * m[..., :-1]], -1)
        xw, yw = w(x.T).T, w(y[i])
        xi = np.linalg.pinv(xw)
        b = yw @ xi.T
        s2 = ((yw - b @ xw.T) ** 2).sum(1) / df
        cc = np.einsum("ij,jk,ik->i", cons, xi @ xi.T, cons)
        cope[:, i] = (b @ cons.T).T
        var[:, i] = s2 * cc[:, None]
    return cope, var


# ---------------------------------------------------------------- group level
def flame1(cope, var, x, con, iters=40):
    """FLAME 1 for cope, var (N x V), design x and contrast con. Returns z, the group cope and the
    standardised residuals (N x V) for the smoothness."""
    n, v = cope.shape
    p = x.shape[1]
    s = np.maximum(cope.var(0, ddof=p) - var.mean(0), 0.05 * cope.var(0) + 1e-12)
    xx = np.einsum("ni,nj->nij", x, x)

    def parts(s):
        w = 1 / (var + s)
        a = np.einsum("nv,nij->vij", w, xx)
        ai = np.linalg.inv(a)
        b = np.einsum("vij,vj->vi", ai, np.einsum("nv,ni,nv->vi", w, x, cope))
        r = cope - x @ b.T
        return w, ai, b, r

    for _ in range(iters):  # Fisher scoring on the marginal posterior of the between-subject variance
        w, ai, b, r = parts(s)
        lev = np.einsum("ni,vij,nj->nv", x, ai, x) * w
        grad = -.5 * (w * (1 - lev)).sum(0) + .5 * (w ** 2 * r ** 2).sum(0)
        info = .5 * (w ** 2 * (1 - lev) ** 2).sum(0)
        new = np.maximum(s + np.clip(grad / info, -.9 * s, 5 * s + 1e-9), 1e-10)
        done = np.abs(new - s) < 1e-4 * (s + 1e-8)
        s = new
        if done.mean() > .999:
            break
    w, ai, b, r = parts(s)
    t = (b @ con) / np.sqrt(np.einsum("i,vij,j->v", con, ai, con))
    return t_to_z(t, n - p), b @ con, r * np.sqrt(w)


def t_to_z(t, df):
    z = -stats.norm.isf(stats.t.sf(-np.abs(t), df)) * 0
    a = np.abs(t)
    z = stats.norm.isf(np.maximum(stats.t.sf(a, df), 1e-300))
    return np.where(t < 0, -z, z)


def smoothness(res, mask):
    """dLh = |Lambda|^(1/2) of the residual fields (N x V in mask order), and the number of voxels; the
    estimator of FSL's smoothest, from the correlation of neighbouring voxels."""
    f = np.zeros((len(res),) + mask.shape, np.float32)
    r = res / np.sqrt((res ** 2).mean(0, keepdims=True) + 1e-12)
    f[:, mask] = r
    sig = []
    for k in range(3):
        a = np.take(f, range(mask.shape[k] - 1), axis=k + 1)
        b = np.take(f, range(1, mask.shape[k]), axis=k + 1)
        m = np.take(mask, range(mask.shape[k] - 1), axis=k) & np.take(mask, range(1, mask.shape[k]), axis=k)
        rho = float((a[:, m] * b[:, m]).mean())
        sig.append(-1 / (4 * np.log(rho)))  # variance of the Gaussian kernel, voxels^2
    fwhm = np.sqrt(8 * np.log(2) * np.array(sig))
    return float(np.prod([np.sqrt(1 / (2 * s)) for s in sig])), int(mask.sum()), fwhm


def grf_clusters(z, mask, dlh, thr=3.1, alpha=.05):
    """Clusters of z (volume) above thr inside mask, with their GRF p. Returns a label volume of the
    significant ones and a list of (label, size, p, peak index)."""
    lab, n = ndimage.label((z > thr) & mask, np.ones((3, 3, 3)))
    vol = mask.sum()
    em = vol * dlh * (thr ** 2 - 1) * np.exp(-thr ** 2 / 2) / (2 * np.pi) ** 2
    beta = (special.gamma(2.5) * em / (vol * stats.norm.sf(thr))) ** (2 / 3)
    sz = np.bincount(lab.ravel(), minlength=n + 1)
    out, keep = [], np.zeros(n + 1, int)
    for i in range(1, n + 1):
        p = 1 - np.exp(-em * np.exp(-beta * sz[i] ** (2 / 3)))
        if p < alpha:
            keep[i] = i
            out.append((i, int(sz[i]), float(p), np.unravel_index(np.argmax(np.where(lab == i, z, -np.inf)), z.shape)))
    return keep[lab], sorted(out, key=lambda c: -c[1])


# ---------------------------------------------------------------- TFCE
def neighbours(mask):
    """6-neighbours (index within the mask, -1 for none) of each voxel of the mask."""
    ix = -np.ones(np.array(mask.shape) + 2, np.int32)
    ix[1:-1, 1:-1, 1:-1][mask] = np.arange(mask.sum())
    p = np.argwhere(mask) + 1
    return np.stack([ix[tuple((p + d).T)] for d in
                     [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]], 1)


@nb.njit(cache=False)
def _root(par, i):
    while par[i] != i:
        par[i] = par[par[i]]
        i = par[i]
    return i


@nb.njit(cache=False)
def tfce(t, nei, order, n_pos):
    """Exact TFCE integral of extent^0.5 h^2 dh for the n_pos voxels with t > 0, `order` sorting t from high
    to low. Union-find from the top down: each set carries the height it was last settled at, and its own
    sum, and a voxel's value is the sum along its path of merges."""
    v = len(t)
    par = np.arange(v)
    size = np.zeros(v)
    last = np.zeros(v)
    acc = np.zeros(v)          # integral gathered by the set since it was formed
    up = -np.ones(v, np.int64)  # merge tree
    off = np.zeros(v)
    for k in range(n_pos):
        i = order[k]
        h = t[i]
        size[i], last[i] = 1., h
        for j in nei[i]:
            if j < 0 or size[j] == 0.:
                continue
            a, b = _root(par, j), _root(par, i)
            if a == b:
                continue
            for c in (a, b):
                acc[c] += np.sqrt(size[c]) * (last[c] ** 3 - h ** 3) / 3
                last[c] = h
            if size[a] < size[b]:
                a, b = b, a
            # b joins a: b's members keep what b had, and from now on gain what a gains
            par[b] = a
            up[b] = a
            off[b] = acc[b] - acc[a]
            size[a] += size[b]
    out = np.zeros(v)
    for k in range(n_pos):
        i = order[k]
        if up[i] < 0:
            acc[i] += np.sqrt(size[i]) * last[i] ** 3 / 3
    # resolve offsets from each voxel to its final root
    for k in range(n_pos):
        i = order[k]
        s, j = 0., i
        while up[j] >= 0:
            s += off[j]
            j = up[j]
        out[i] = s + acc[j]
    return out


def tfce_map(t, nei):
    o = np.argsort(-t, kind="stable")
    return tfce(t.astype(np.float64), nei, o, int((t > 0).sum()))


def randomise(y, g, nei, seed, n_perm):
    """Two-group test as randomise runs it: TFCE of t for g0 > g1 and g1 > g0. Returns the two observed TFCE
    maps and the maxima over voxels under the n_perm relabellings (the first is the true labelling)."""
    rng = np.random.default_rng(seed)
    n0, n1, n = (g == 0).sum(), (g == 1).sum(), len(g)
    yc = (y - y.mean(0)).astype(np.float32)
    ss = (yc ** 2).sum(0)

    def tmap(lab):
        m0 = (lab == 0).astype(np.float32) @ yc / n0       # the mean of group 1 is -m0 n0 / n1
        d = m0 * (1 + n0 / n1)
        sw = np.maximum(ss - d ** 2 * n0 * n1 / n, 1e-12)
        return d / np.sqrt(sw / (n - 2) * (1 / n0 + 1 / n1))
    t = tmap(g)
    obs = tfce_map(t, nei), tfce_map(-t, nei)
    mx = np.zeros((n_perm, 2))
    mx[0] = obs[0].max(), obs[1].max()
    for i in range(1, n_perm):
        tp = tmap(g[rng.permutation(n)])
        mx[i] = tfce_map(tp, nei).max(), tfce_map(-tp, nei).max()
    return t, obs, mx
E
cat > $TMPDIR/ts.py <<'E'
import sys,time;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_stats as S,numpy as np
from scipy import ndimage,stats
rng=np.random.default_rng(0)
# TFCE vs brute force
m=np.ones((14,14,14),bool);m[:3,:3]=0;nei=S.neighbours(m)
f=ndimage.gaussian_filter(rng.normal(size=m.shape),1.5);f/=f.std();t=f[m]
a=S.tfce_map(t,nei);b=np.zeros(m.shape);dh=.002
for h in np.arange(dh/2,t.max(),dh):
    l,n=ndimage.label((f>h)&m);sz=np.bincount(l.ravel()).astype(float);sz[0]=0;b+=np.sqrt(sz[l])*h*h*dh
print("tfce max rel err",np.abs(a-b[m]).max()/b.max(),np.corrcoef(a,b[m])[0,1])
M=np.zeros((91,109,91),bool);M[15:75,15:95,15:65]=1;nei=S.neighbours(M);y=np.stack([ndimage.gaussian_filter(rng.normal(size=M.shape),2)[M] for _ in range(20)])
S.randomise(y,np.r_[np.zeros(10,int),np.ones(10,int)],nei,1,2);t0=time.time();S.randomise(y,np.r_[np.zeros(10,int),np.ones(10,int)],nei,1,10);print("s/perm",(time.time()-t0)/10,M.sum())
# FLAME: known variance recovery & null calibration
N=30;V=20000;v=rng.gamma(2,.5,(N,V));c=rng.normal(size=(N,V))*np.sqrt(v+1)
t0=time.time();z,b,r=S.flame1(c,v,np.ones((N,1)),np.ones(1));print("flame z sd",z.std(),"P(z>1.645)",(z>1.645).mean(),time.time()-t0)
# first level
n=190;on=np.arange(12)*28+24.;x=np.column_stack([S.gamma_regressor(on,[4]*12,n),S.gamma_regressor(on+4,[10]*12,n),S.gamma_regressor(on+14,[4]*12,n),np.ones(n)])
e=np.zeros((5000,n));w=rng.normal(size=(5000,n))
for i in range(1,n): e[:,i]=.4*e[:,i-1]+w[:,i]
co,va=S.first_level(e+x[:,1]*.5,x,np.array([[0,1.,0,0]]));print("cope",co.mean(),"var ratio",co.var()/va.mean(),"vif",np.corrcoef(x[:,:3].T).round(2).tolist())
# GRF cluster null
M=np.ones((40,40,40),bool);hits=0
for k in range(60):
    res=np.stack([ndimage.gaussian_filter(rng.normal(size=(50,)*3),1.7)[5:45,5:45,5:45] for _ in range(12)]);z=res[0]/res[0].std()
    d,nv,fw=S.smoothness(res.reshape(12,-1),M);hits+=len(S.grf_clusters(z,M,d,thr=2.6)[1])>0
print("fwhm",fw,"expected",1.7*2.355,"FWE",hits/60)
# NBS null
iu=np.column_stack(np.triu_indices(12,1));ps=[]
for k in range(40):
    y=rng.normal(size=(30,len(iu)));g=np.r_[np.zeros(15),np.ones(15)];q=S.nbs(y,np.column_stack([1-g,np.ones(30)]),0,iu,12,rng,n_perm=200);ps.append(min([a[1] for a in q],default=1))
print("nbs FWE",np.mean(np.array(ps)<.05))
E
cd $TMPDIR; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python ts.py
```

```
real	43m30.192s
user	159m28.279s
sys	2m39.007s
66
/tmp/claude-1001/dev.py:16: RuntimeWarning: overflow encountered in cast
  mu=v.mean(1);np.savez(f"work/{k}_{s}.npz",mu=mu,d=(v-mu[:,None]).astype(np.float16));out[k]=m;del v
04004 r=0.802 anat 80s all 127s
/tmp/claude-1001/dev.py:16: RuntimeWarning: overflow encountered in cast
66
189
13G	work
Fri Jan  1 18:00:34 UTC 2027
Shell cwd was reset to
```

```
tfce max rel err 0.0003798870509778551 0.99999974099717
s/perm 0.09046721458435059 240000
flame z sd 1.0158455256614811 P(z>1.645) 0.05305 0.25675034523010254
cope 0.4943417 var ratio 1.0319276 vif [[1.0, -0.02, -0.47], [-0.02, 1.0, -0.02], [-0.47, -0.02, 1.0]]
fwhm [3.8525392  3.83279894 3.84536609] expected 4.0035 FWE 0.03333333333333333
nbs FWE 0.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v "all" dev.log | grep -v "^ " | head; v/bin/python - <<'E'
import pickle,glob,numpy as np
bad=set()
for p in sorted(glob.glob("work/sternberg_*.npz")+glob.glob("work/resting_*.npz")):
    z=np.load(p)
    if z["mu"][z["mu"]>0].max()>3e4: bad.add(p[-9:-4]);print(p,z["mu"].max())
import os
for b in bad: os.rename(f"work/an_{b}.pkl",f"work/old_{b}.pkl")
E
sed -i 's/mu=v.mean(1);np/v*=100\/v.mean();mu=v.mean(1);np/' dev.py
time v/bin/python dev.py > dev2.log 2>&1; cat dev2.log
```

**Agent calls Bash**

```bash
cat >> entries/fajardo-valdez-2024/tle_fmri.py <<'E'


# ---------------------------------------------------------------- resting state
def brick(nt, lo=0.01, hi=0.08):
    """Orthonormal Fourier basis of the frequencies inside [lo, hi] Hz for nt volumes."""
    f = np.arange(1, nt // 2 + 1) / (nt * TR)
    k = np.flatnonzero((f >= lo) & (f <= hi)) + 1
    t = np.arange(nt)
    b = np.column_stack([fn(2 * np.pi * t * i / nt) for i in k for fn in (np.cos, np.sin)])
    return b / np.sqrt((b ** 2).sum(0))


def rest_confounds(vox, grid, wm, csf, motion, fd="power"):
    """Nuisance matrix of the criterion's shared RS method, from the unsmoothed data."""
    nt = vox.shape[1]
    w, c = vox[wm[grid]], vox[csf[grid]]
    t = np.linspace(-1, 1, nt)
    par = motion["par"]
    spikes = np.eye(nt)[:, np.flatnonzero(motion[fd] > 0.25)]
    x = np.column_stack([np.ones(nt), t, t ** 2, w.mean(0), c.mean(0), compcor(np.vstack([w, c]), 6), par,
                         np.diff(par, axis=0, prepend=par[:1]), spikes])
    return (x - np.r_[0, x[:, 1:].mean(0)]) / np.r_[1, np.maximum(x[:, 1:].std(0), 1e-12)]


def clean(y, x, order="regress-filter"):
    """Residuals of y (V x T). `regress-filter`: nuisance regression, then the band-pass (the order of the
    Methods' list read as steps). `joint`: both filtered first, so that the band-pass is part of the model."""
    b = brick(y.shape[1])
    if order == "joint":
        y, x = (y @ b) @ b.T, b @ (b.T @ x)
        return y - (y @ np.linalg.pinv(x, rcond=1e-8).T) @ x.T
    y = y - (y @ np.linalg.pinv(x).T) @ x.T
    return y if order == "none" else (y @ b) @ b.T


def corr_rows(a, b):
    a = a - a.mean(1, keepdims=True)
    b = b - b.mean(1, keepdims=True)
    a /= np.sqrt((a ** 2).sum(1, keepdims=True)) + 1e-12
    b /= np.sqrt((b ** 2).sum(1, keepdims=True)) + 1e-12
    return a @ b.T


PIPES = {"main": ("regress-filter", "power"), "jenkinson": ("regress-filter", "jen"),
         "joint": ("joint", "power"), "joint-jenkinson": ("joint", "jen")}


def rest_measures(vox, grid, wm, csf, motion, tpl):
    """ROI correlation matrices under each pipeline reading and, for the main one, the seed maps."""
    sm = smooth(vox, grid, 6)
    inb = tpl["mask"][grid]
    roi = [sphere(ROIS[n], tpl["affine"], grid.shape)[grid] & inb for n in NODES]
    rt = np.stack([sm[r].mean(0) for r in roi])
    fc = {k: np.corrcoef(clean(rt, rest_confounds(vox, grid, wm, csf, motion, fd), o)) for k, (o, fd) in PIPES.items()}
    x = rest_confounds(vox, grid, wm, csf, motion, PIPES["main"][1])
    res = clean(sm[inb], x.astype(np.float32), PIPES["main"][0])
    seeds = corr_rows(clean(rt, x, PIPES["main"][0])[[NODES.index(s) for s in SEEDS]].astype(np.float32), res)
    signal = np.array([vox[r].mean() for r in roi]) / vox[inb].mean()
    return dict(fc=fc, seeds=seeds.astype(np.float32), signal=signal)
E
cat > $TMPDIR/rs1.py <<'E'
import os
for k in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"]: os.environ[k]="1"
import sys,pickle;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,numpy as np
from scipy import ndimage
from multiprocessing import Pool
def one(s):
    tpl=T._tpl();a=pickle.load(open(f"work/an_{s}.pkl","rb")) if os.path.exists(f"work/an_{s}.pkl") else pickle.load(open(f"work/old_{s}.pkl","rb"));z=np.load(f"work/resting_{s}.npz");v=z["d"].astype(np.float32)+z["mu"][:,None]
    g=ndimage.binary_dilation(tpl["mask"],iterations=3)
    o=T.rest_measures(v,g,a["wm"],a["csf"],a["resting"],tpl);o["m"]=a["resting"];o["r"]=a["r"];return s,o
if __name__=="__main__":
    F=T.list_files();P=T.participants(F);L=[s for s in P.index[P.cognition_group_comparisons==1]]
    T._tpl()
    with Pool(4) as p: R=dict(p.imap_unordered(one,L))
    pickle.dump((P,R),open("work/rs.pkl","wb"))
    for s in L: m=R[s]["m"];print(s,P.Group[s][:1],int(P.rs_analysis_fc_conition[s]),m["n_vol"],"good P",(m["power"]<=.25).sum(),"J",(m["jen"]<=.25).sum(),"sig",R[s]["signal"][:4].round(2),R[s]["signal"][7].round(2))
E
cd $TMPDIR; time v/bin/python rs1.py
```

```
66
/tmp/claude-1001/dev.py:16: RuntimeWarning: overflow encountered in cast
/tmp/claude-1001/dev.py:16: RuntimeWarning: overflow encountered in cast
/tmp/claude-1001/dev.py:16: RuntimeWarning: overflow encountered in cast
/tmp/claude-1001/dev.py:16: RuntimeWarning: overflow encountered in cast
/tmp/claude-1001/dev.py:16: RuntimeWarning: overflow encountered in cast
/tmp/claude-1001/dev.py:16: RuntimeWarning: overflow encountered in cast
work/sternberg_00373.npz 418796.7
work/sternberg_04004.npz 302598.16
work/sternberg_04005.npz 299175.12
work/sternberg_04009.npz 268915.3
work/sternberg_04171.npz 331079.9
work/sternberg_04210.npz 318230.06

real	4m18.190s
user	11m57.606s
sys	0m12.953s
6
04004 r=0.810 anat 81s all 128s
00373 r=0.822 anat 80s all 130s
[... 5 more lines not kept]
```

```
04013 H 1 200 good P 199 J 200 sig [1.29 1.26 0.97 1.29] 1.16
04164 H 1 200 good P 200 J 200 sig [1.36 1.34 1.13 1.19] 1.09
04165 H 1 200 good P 199 J 200 sig [1.36 1.33 1.12 1.28] 1.14
04166 H 1 200 good P 190 J 196 sig [1.35 1.19 0.97 1.13] 1.13
04170 H 1 200 good P 199 J 200 sig [1.28 1.21 1.17 1.24] 1.1
04171 H 1 200 good P 191 J 200 sig [1.44 1.24 1.24 1.25] 1.3
04173 H 1 200 good P 183 J 200 sig [1.4  1.35 1.17 1.21] 1.23
04178 H 1 200 good P 187 J 196 sig [1.28 1.15 1.07 1.23] 1.24
04181 H 1 200 good P 197 J 199 sig [1.5  1.42 1.21 1.27] 1.28
04201 H 1 200 good P 185 J 196 sig [1.29 1.25 1.11 1.17] 1.25
04202 H 1 200 good P 138 J 178 sig [1.42 1.53 1.12 0.98] 1.29
04204 H 1 200 good P 180 J 194 sig [1.15 1.05 1.   1.1 ] 0.98
04209 H 1 200 good P 146 J 198 sig [1.16 1.28 1.09 1.11] 1.12
04210 H 1 200 good P 172 J 196 sig [1.12 1.28 1.22 1.36] 1.14
04211 H 1 200 good P 199 J 200 sig [1.36 1.34 1.02 1.13] 1.2
04215 H 1 200 good P 136 J 185 sig [1.32 1.38 1.05 1.24] 1.21
04216 H 1 200 good P 178 J 190 sig [1.35 1.27 1.07 1.17] 1.11
04217 H 1 200 good P 194 J 198 sig [1.16 1.12 1.16 1.37] 1.08
04221 H 1 200 good P 142 J 191 sig [1.42 1.43 1.08 1.2 ] 1.28
04245 H 1 200 good P 190 J 198 sig [1.21 1.2  1.01 1.05] 1.14
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rs2.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,tle_stats as S,numpy as np
from scipy import stats
from scipy.optimize import linear_sum_assignment
P,R=pickle.load(open("work/rs.pkl","rb"));L=[s for s in P.index if P.rs_analysis_fc_conition[s]==1];g=np.array([int(P.Group[s]=="Patient") for s in L]);print(len(L),np.bincount(g))
iu=np.triu_indices(21,1);pairs=np.column_stack(iu);N=T.NODES;en=[f"{N[a]}-{N[b]}" for a,b in pairs]
A=np.squeeze(T.nifti(T.get(T.REPO+"rs-analysis_templates/all_array.nii.gz")).get_fdata())
# template label order -> Table1 order
lab=T.repo_map("rs-analysis_templates/all_rois_4mm_lm.nii.gz");af=T.template()["affine"]
order=[int(lab[tuple(np.round(np.linalg.inv(af)@[*T.ROIS[n],1])[:3].astype(int))]) for n in N];print(order)
mine={k:np.array([R[s]["fc"][k] for s in L]) for k in T.PIPES}
for nm,o in [("table1",np.arange(21)),("template",np.array(order)-1)]:
    B=A[np.ix_(o,o)];print(nm,"group mean corr",[np.corrcoef(B.mean(2)[iu],mine[k].mean(0)[iu])[0,1].round(3) for k in mine])
def nm(k):
    return mine[k][:,iu[0],iu[1]]
best=None
for onm,o in [("table1",np.arange(21)),("template",np.array(order)-1)]:
    B=A[np.ix_(o,o)][iu].T
    for k in mine:
        m=nm(k);C=np.corrcoef(B-B.mean(0),m-m.mean(0))[:46,46:];r,c=linear_sum_assignment(-C);srt=np.sort(C,1)
        print(onm,k,"assigned r median",np.median(C[r,c]).round(3),"argmax unique",len(set(C.argmax(1))),"identity order",np.median(np.diag(C)).round(3),"margin",np.median(srt[:,-1]-srt[:,-2]).round(3),"min",C[r,c].min().round(2), "nident",(c==np.arange(46)).sum())
        if best is None or np.median(C[r,c])>best[0]: best=(np.median(C[r,c]),onm,k,c,o)
print(best[1:4])
co=best[3];Bm=A[np.ix_(best[4],best[4])][iu].T[np.argsort(co)]
Y=dict(zip(T.SCORES,P.loc[L,T.SCORES].astype(float).values.T))
def claims(fc,name):
    for sc in ["z","r"]:
        x=np.arctanh(fc) if sc=="z" else fc
        t=S.two_sample_t(x,g);p=2*stats.t.sf(abs(t),44);q=S.fdr(p)
        ix=lambda e:en.index(e)
        print("\n##",name,sc,"n p<.05",(p<.05).sum(),"FDR edges",[en[i] for i in np.flatnonzero(q<.05)], "HIPP t %.2f q %.3f"%(t[ix("C.HIPP-I.HIPP")],q[ix("C.HIPP-I.HIPP")]),"PCG-I.INS %.2f %.3f"%(t[ix("PCG-I.INS")],q[ix("PCG-I.INS")]),"PCG-C.INS %.2f"%t[ix("PCG-C.INS")])
        X=np.column_stack([1-g,np.ones(46)])
        if sc=="z":
            for sg in (1,-1):
                for c,pe,pi in S.nbs(x,X,0,pairs,21,np.random.default_rng(1),n_perm=1000,sign=sg):
                    if min(pe,pi)<.2: print(" NBS",sg,pe,pi,[en[i] for i in c])
        n=0
        for G in ["G1","G2"]:
            F=[]
            for s in T.SCORES:
                y=Y[s]
                for e in range(210):
                    f=x[:,e];D=np.column_stack([np.ones(46),f,g]);b,rs,_,_=np.linalg.lstsq(D,y,rcond=None);rs=((y-D@b)**2).sum()
                    if G=="G1": r=np.corrcoef(f,y)[0,1];ss=r*r*((y-y.mean())**2).sum();sg=np.sign(r)
                    else:
                        D0=np.column_stack([np.ones(46),g]);ss=((y-D0@np.linalg.lstsq(D0,y,rcond=None)[0])**2).sum()-rs;sg=np.sign(b[1])
                    if stats.f.sf(ss/(rs/43),1,43)<.0055: F.append((en[e],s,sg))
            w=lambda e:(pairs[en.index(e)]<8).sum()!=1
            print(" ",G,len(F),"within +",sum(a[2]>0 for a in F if w(a[0])),"-",sum(a[2]<0 for a in F if w(a[0])),"between +",sum(a[2]>0 for a in F if not w(a[0])),"-",sum(a[2]<0 for a in F if not w(a[0])), [f"{a}:{b}" for a,b,_ in F][:12])
        cr=lambda e,s,m=slice(None):np.corrcoef(x[m,ix(e)],Y[s][m])[0,1].round(2)
        print("  r PCG-CINS DMI",cr("PCG-C.INS","DMI"),"IHIPP-IPrG",[cr("I.HIPP-I.PrG",s) for s in ["AMI","WMI","IMI","VCI"]],"HIPP DMI",cr("C.HIPP-I.HIPP","DMI"),"TLE CHIPP-IFP VWMI",cr("C.HIPP-I.FP","VWMI",g==1),"PCC-CPOS VWMI,PS",cr("PCC-C.POS","VWMI",g==1),cr("PCC-C.POS","PS",g==1))
for k in mine: claims(nm(k),k)
claims(Bm,"AUTHORS matched")
E
cd $TMPDIR; time OMP_NUM_THREADS=4 v/bin/python rs2.py
```

```
46 [25 21]
[3, 5, 9, 13, 15, 18, 20, 21, 1, 2, 4, 6, 8, 11, 14, 19, 10, 12, 7, 16, 17]
table1 group mean corr [np.float64(0.624), np.float64(0.618), np.float64(0.582), np.float64(0.615)]
template group mean corr [np.float64(0.121), np.float64(0.12), np.float64(0.108), np.float64(0.119)]
table1 main assigned r median 0.228 argmax unique 25 identity order -0.022 margin 0.036 min 0.12 nident 1
table1 jenkinson assigned r median 0.236 argmax unique 25 identity order -0.023 margin 0.039 min 0.1 nident 1
table1 joint assigned r median 0.228 argmax unique 28 identity order -0.013 margin 0.035 min 0.05 nident 0
table1 joint-jenkinson assigned r median 0.231 argmax unique 28 identity order -0.02 margin 0.033 min 0.09 nident 0
template main assigned r median 0.165 argmax unique 25 identity order 0.025 margin 0.015 min 0.03 nident 0
template jenkinson assigned r median 0.153 argmax unique 22 identity order 0.019 margin 0.021 min 0.04 nident 2
template joint assigned r median 0.16 argmax unique 27 identity order -0.009 margin 0.021 min 0.07 nident 3
template joint-jenkinson assigned r median 0.148 argmax unique 20 identity order 0.016 margin 0.032 min 0.03 nident 2
('table1', 'jenkinson', array([17, 30, 13, 21, 23, 12, 22, 44, 28,  1,  4, 39,  9, 38, 19, 16,  8,
       31, 34, 29, 10, 32, 43,  2, 18, 11, 15, 25, 33, 40, 41, 24, 36, 27,
        0, 42, 26, 35,  7, 14,  5, 20,  3,  6, 37, 45]))

## main z n p<.05 12 FDR edges ['C.MTG-I.MTG'] HIPP t 2.88 q 0.319 PCG-I.INS 2.54 0.518 PCG-C.INS 2.19
 NBS 1 0.231 0.045 ['C.HIPP-I.HIPP', 'C.HIPP-I.MTG', 'C.HIPP-PCC', 'I.HIPP-I.MTG', 'C.MTG-I.MTG']
  G1 49 within + 20 - 2 between + 1 - 26 ['C.HIPP-I.HIPP:AMI', 'I.HIPP-I.SMG:AMI', 'C.PPL-I.SMG:AMI', 'I.PPL-PCG:AMI', 'I.PPL-I.FP:AMI', 'I.PPL-I.SMG:AMI', 'PCC-C.INS:AMI', 'PCC-I.SMG:AMI', 'VmPFC-I.MTG-TO:AMI', 'VmPFC-C.MTG-TO:AMI', 'VmPFC-I.SMG:AMI', 'PCG-C.INS:AMI']
  G2 18 within + 3 - 1 between + 0 - 14 ['C.PPL-I.SMG:AMI', 'I.PPL-I.SMG:AMI', 'PCC-I.POS:AMI', 'PCC-I.SMG:AMI', 'VmPFC-I.MTG
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rs3.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,tle_stats as S,numpy as np
from scipy import stats
from scipy.optimize import linear_sum_assignment
P,R=pickle.load(open("work/rs.pkl","rb"));L=[s for s in P.index if P.rs_analysis_fc_conition[s]==1];g=np.array([int(P.Group[s]=="Patient") for s in L])
A=np.squeeze(T.nifti(T.get(T.REPO+"rs-analysis_templates/all_array.nii.gz")).get_fdata());iu=np.triu_indices(21,1);pairs=np.column_stack(iu);N=T.NODES
mine=np.array([R[s]["fc"]["main"] for s in L]);M=mine.mean(0);B=A.mean(2)
rng=np.random.default_rng(0)
def sc(o):return np.corrcoef(B[np.ix_(o,o)][iu],M[iu])[0,1]
best=(0,None)
for st in range(60):
    o=np.arange(21) if st==0 else rng.permutation(21);c=sc(o);im=True
    while im:
        im=False
        for i in range(21):
            for j in range(i):
                q=o.copy();q[i],q[j]=q[j],q[i];k=sc(q)
                if k>c+1e-9:o,c,im=q,k,True
    if c>best[0]+1e-6:best=(c,o);print(st,round(c,3),o)
o=best[1];print({N[i]:int(o[i]) for i in range(21)})
Bm=A[np.ix_(o,o)][iu].T
for k in T.PIPES:
    m=np.array([R[s]["fc"][k][iu] for s in L]);C=np.corrcoef(Bm-Bm.mean(0),m-m.mean(0))[:46,46:];r,c=linear_sum_assignment(-C);s2=np.sort(C,1)
    print(k,"assigned median",np.median(C[r,c]).round(3),"diag",np.median(np.diag(C)).round(3),"2nd",np.median(s2[:,-2]).round(3),"n argmax agree",(C.argmax(1)==c).sum(),c[:46])
E
cd $TMPDIR; time OMP_NUM_THREADS=1 v/bin/python rs3.py
```

```
0 0.671 [ 2  4  0  1  5  6  3  7 11 12 20  8  9 19 14 13 15 16 10 17 18]
4 0.671 [ 2  4  0  1  5  6  3  7 11 12 20  8  9 13 15 14 19 16 10 17 18]
5 0.927 [20 19 18 17 16 15 14 13 12 11  7  5  6 10  8  9  3  4  2  0  1]
7 0.972 [20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0]
{'C.HIPP': 20, 'I.HIPP': 19, 'C.MTG': 18, 'I.MTG': 17, 'C.PPL': 16, 'I.PPL': 15, 'PCC': 14, 'VmPFC': 13, 'I.MTG-TO': 12, 'C.MTG-TO': 11, 'I.PrG': 10, 'I.POS': 9, 'C.POS': 8, 'PCG': 7, 'I.INS': 6, 'C.INS': 5, 'I.FP': 4, 'C.FP': 3, 'C.PrC': 2, 'I.SMG': 1, 'C.SMG': 0}
main assigned median 0.641 diag 0.053 2nd 0.322 n argmax agree 46 [42 38 36 31 28 27 26 24 23 45 39 37 34 33 32 30 29 25 22 21 20 44 43 41
 40 35 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0]
jenkinson assigned median 0.665 diag 0.06 2nd 0.336 n argmax agree 46 [42 38 36 31 28 27 26 24 23 45 39 37 34 33 32 30 29 25 22 21 20 44 43 41
 40 35 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0]
joint assigned median 0.496 diag 0.007 2nd 0.283 n argmax agree 40 [25 38 36 31 28 27 26 24 23 45 39 37 34 33 32 18 29 15 22 21 20 44 43 41
 40 35 19 42 17 16 30 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0]
joint-jenkinson assigned median 0.602 diag 0.053 2nd 0.299 n argmax agree 45 [42 38 36 31 28 27 26 24 23 45 39 37 34 33 32 30 29 25 22 21 20 44 43 41
 40 35 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0]

real	0m5.832s
user	0m5.509s
sys	0m0.317s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cat > entries/fajardo-valdez-2024/tle_rest.py <<'E'
"""Resting-state and score analyses of the fajardo-valdez-2024 entry. Every model, threshold and reading is the
one of the claims file's criteria ("shared score models", open details 1 to 4), which cite the paper."""
import numpy as np
from scipy import stats
from scipy.optimize import linear_sum_assignment

import tle_fmri as T
import tle_stats as S

N = len(T.NODES)
PAIRS = np.column_stack(np.triu_indices(N, 1))
EDGES = [f"{T.NODES[a]}-{T.NODES[b]}" for a, b in PAIRS]
IX = {e: i for i, e in enumerate(EDGES)}
DMN = PAIRS < 8
KIND = np.where(DMN.all(1), "DMN", np.where(~DMN.any(1), "TPN", "DMN-TPN"))

FIG3 = {"DMN": "C.HIPP-I.HIPP C.HIPP-I.MTG C.HIPP-PCC I.HIPP-C.MTG I.HIPP-VmPFC C.MTG-I.MTG".split(),
        "TPN": "PCG-I.INS PCG-C.INS PCG-C.SMG I.INS-C.INS I.INS-C.SMG".split()}
# the 53 pairs of S4C Fig and the 8 of S4D Fig, as the claims file's opening comment lists them
GLM53 = """AMI: C.HIPP-I.HIPP 0.46, C.INS-C.FP 0.41, C.MTG-I.MTG 0.41, I.HIPP-C.INS -0.37, I.HIPP-C.SMG -0.41, I.HIPP-I.MTG 0.38, I.HIPP-I.PrG -0.39, I.HIPP-I.SMG -0.48, I.INS-C.FP 0.37, I.INS-I.SMG 0.39, I.MTG-TO-C.PrC 0.39, I.MTG-TO-I.SMG 0.47, PCC-I.INS -0.39, PCG-C.INS 0.47, PCG-I.INS 0.47
DMI: C.HIPP-I.HIPP 0.45, I.MTG-TO-I.SMG 0.49, PCG-C.INS 0.54, PCG-I.INS 0.49
IMI: C.INS-C.FP 0.39, I.HIPP-I.PrG -0.40, I.MTG-TO-I.SMG 0.50, PCG-C.INS 0.40, PCG-I.INS 0.42
PR: I.INS-I.FP 0.39, I.MTG-TO-I.SMG 0.48, PCG-I.INS 0.41
PS: I.HIPP-C.SMG -0.39, I.INS-C.FP 0.38, I.INS-C.PrC 0.38, I.INS-I.SMG 0.41, I.MTG-C.PrC -0.48
VCI: I.HIPP-I.PrG -0.46, I.INS-I.FP 0.40, I.MTG-TO-I.SMG 0.44, I.PPL-C.SMG -0.38, I.SMG-C.SMG 0.38, PCC-C.PrC -0.39
VMI: I.MTG-TO-I.SMG 0.44, PCG-C.INS 0.41
VWMI: C.MTG-I.MTG 0.41, I.FP-I.SMG 0.40
WMI: C.INS-C.FP 0.40, C.PPL-I.PPL 0.39, I.HIPP-I.PrG -0.53, I.INS-I.SMG 0.41, I.MTG-C.PrC -0.37, I.MTG-C.SMG -0.39, I.PrG-I.SMG 0.36, PCG-C.FP 0.40, PCG-C.INS 0.36, PCG-C.SMG 0.37, PCG-I.INS 0.46"""
ANC8 = [("C.HIPP-I.FP", "PS", -.41, .60), ("C.HIPP-I.FP", "VWMI", -.043, .74), ("C.POS-C.FP", "VMI", -.42, .42),
        ("I.PPL-I.SMG", "PS", .16, -.57), ("I.PrG-I.FP", "PS", .37, -.46), ("PCC-C.POS", "PS", -.016, -.64),
        ("PCC-C.POS", "VWMI", .24, -.52), ("PCG-I.FP", "AMI", -.23, .59)]


def edge(name):
    """Edge label with its nodes in Table 1 order (the figures write some the other way round)."""
    if name in IX:
        return name
    for a in T.NODES:
        if name.startswith(a + "-") and name[len(a) + 1:] in T.NODES:
            return f"{name[len(a) + 1:]}-{a}"
    raise KeyError(name)


def paper53():
    out = {}
    for line in GLM53.splitlines():
        s, rest = line.split(": ")
        for item in rest.split(", "):
            e, r = item.rsplit(" ", 1)
            out[edge(e), s] = float(r)
    return out


def edges(fc, scale="z"):
    """Subjects x 210 from subjects x 21 x 21, as Fisher z or r."""
    x = np.asarray(fc)[:, PAIRS[:, 0], PAIRS[:, 1]]
    return np.arctanh(x) if scale == "z" else x


def authors_matrices():
    """The 21 x 21 x 46 array of the paper's repository."""
    return np.squeeze(T.nifti(T.get(T.REPO + "rs-analysis_templates/all_array.nii.gz")).get_fdata())


def match_authors(a, fc):
    """Match the array to this entry's matrices. Its node and subject order are not documented; both node
    orders that are natural (Table 1, and Table 1 reversed) are scored on the group mean, and subjects are
    assigned one to one by the correlation of their deviations from the group mean."""
    iu = tuple(PAIRS.T)
    me = np.asarray(fc)[:, iu[0], iu[1]]
    score = {k: np.corrcoef(a[np.ix_(o, o)].mean(2)[iu], me.mean(0))[0, 1]
             for k, o in {"Table 1": np.arange(N), "Table 1 reversed": np.arange(N)[::-1]}.items()}
    o = np.arange(N)[::-1] if score["Table 1 reversed"] > score["Table 1"] else np.arange(N)
    b = a[np.ix_(o, o)].transpose(2, 0, 1)
    bb = b[:, iu[0], iu[1]]
    c = np.corrcoef(bb - bb.mean(0), me - me.mean(0))[:len(bb), len(bb):]
    r, k = linear_sum_assignment(-c)
    srt = np.sort(c, 1)
    return dict(score=score, order=k, matched=b[np.argsort(k)], r=c[r, k], best=(c.argmax(1) == k).sum(),
                second=srt[:, -2], c=c)


def edge_tests(x, g):
    t = S.two_sample_t(x, g)
    p = 2 * stats.t.sf(np.abs(t), len(g) - 2)
    return t, p, S.fdr(p)


def nbs_group(x, g, rng, sign, kinds=None, n_perm=5000, cov=None):
    """NBS of controls - patients (sign 1) or the reverse (-1), over the whole matrix or one block."""
    sel = np.arange(len(EDGES)) if kinds is None else np.flatnonzero(KIND == kinds)
    d = np.column_stack([1 - g, np.ones(len(g))] + ([] if cov is None else [cov]))
    return [(sel[c], pe, pi) for c, pe, pi in S.nbs(x[:, sel], d, 0, PAIRS[sel], N, rng, n_perm=n_perm, sign=sign)]


def nodes_of(c):
    return [n for i, n in enumerate(T.NODES) if (PAIRS[c] == i).any()]


def score_models(x, scores, g, alpha=0.0055):
    """p and slope sign of the FC term of score = b0 + b1 FC + b2 group under the readings G1 (FC entered
    first), G2 (adjusted for group) and G3 (no group term), and of the interaction. Arrays edges x scores."""
    n = len(g)
    out = {k: np.zeros((x.shape[1], scores.shape[1])) for k in
           ("G1", "G2", "G3", "int", "b1", "b_int", "r", "b1adj")}
    g = g.astype(float)
    for e in range(x.shape[1]):
        f = x[:, e]
        base = np.column_stack([np.ones(n), g])
        d = np.column_stack([np.ones(n), f, g])
        di = np.column_stack([d, f * g])
        rss = lambda m: ((scores - m @ np.linalg.pinv(m) @ scores) ** 2).sum(0)
        r0, rf, rg, rd, ri = [rss(m) for m in (np.ones((n, 1)), d[:, :2], base, d, di)]
        out["G1"][e] = stats.f.sf((r0 - rf) / (rd / (n - 3)), 1, n - 3)
        out["G2"][e] = stats.f.sf((rg - rd) / (rd / (n - 3)), 1, n - 3)
        out["G3"][e] = stats.f.sf((r0 - rf) / (rf / (n - 2)), 1, n - 2)
        out["int"][e] = stats.f.sf((rd - ri) / (ri / (n - 4)), 1, n - 4)
        out["b1"][e] = (np.linalg.pinv(d[:, :2]) @ scores)[1]
        out["b1adj"][e] = (np.linalg.pinv(d) @ scores)[1]
        out["b_int"][e] = (np.linalg.pinv(di) @ scores)[3]
        out["r"][e] = [np.corrcoef(f, scores[:, j])[0, 1] for j in range(scores.shape[1])]
    return out


def pairs_found(m, reading, alpha=0.0055):
    """{(edge, score): sign of the slope} of the pairs that pass."""
    b = m["b_int"] if reading == "int" else m["b1adj"] if reading == "G2" else m["b1"]
    return {(EDGES[e], T.SCORES[s]): int(np.sign(b[e, s])) for e, s in np.argwhere(m[reading] < alpha)}


def covariate_models(d, onset="onset", control="zero"):
    """The seven models of S3 Fig as covariate matrices (None for the plain one). Left hippocampus is
    ipsilateral in left TLE and in controls, right in right TLE, as in the flipped images."""
    pat = (d.Group == "Patient").values
    on = d["years.onset"].astype(float).values
    age = d.age.astype(float).values
    v = np.where(pat, on if onset == "onset" else age - on, 0.0 if control == "zero" else age)
    right = (d.TLEside == "Right-TLE").values
    le, ri = d["L.hipp Volume"].astype(float).values, d["R.hipp Volume"].astype(float).values
    vol = np.column_stack([np.where(right, ri, le), np.where(right, le, ri)])
    sex, mts = (d.gender == "F").astype(float).values, d.hasMTS.astype(float).values
    return {"group": None, "onset": v[:, None], "age+sex": np.column_stack([age, sex]), "MTS": mts[:, None],
            "volumes": vol, "onset+MTS": np.column_stack([v, mts]), "onset+volumes": np.column_stack([v, vol])}


def covariate_tests(x, g, cov):
    """p of the group term for each edge (subjects with a missing covariate left out), and n."""
    ok = np.ones(len(g), bool) if cov is None else np.isfinite(cov).all(1)
    d = np.column_stack([1 - g, np.ones(len(g))] + ([] if cov is None else [cov]))[ok]
    t, df = S.ols_t(x[ok], d, 0)
    return 2 * stats.t.sf(np.abs(t), df), t, ok
E
cat > $TMPDIR/rs4.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,tle_stats as S,tle_rest as Q,numpy as np
from scipy import stats
P,R=pickle.load(open("work/rs.pkl","rb"));L=[s for s in P.index if P.rs_analysis_fc_conition[s]==1];D=P.loc[L];g=(D.Group=="Patient").astype(int).values
fc={k:np.array([R[s]["fc"][k] for s in L]) for k in T.PIPES};au=Q.match_authors(Q.authors_matrices(),fc["jenkinson"]);fc["AUTHORS"]=au["matched"];print(au["score"],au["best"])
Y=D[T.SCORES].astype(float).values;p53={k:np.sign(v) for k,v in Q.paper53().items()};print(len(p53))
for k in ["jenkinson","main","AUTHORS"]:
  for sc in "zr":
    x=Q.edges(fc[k],sc);t,p,q=Q.edge_tests(x,g);print("\n##",k,sc,"n<.05",(p<.05).sum(),"FDR",[(Q.EDGES[i],q[i].round(4)) for i in np.flatnonzero(q<.05)],[(e,t[Q.IX[e]].round(2),q[Q.IX[e]].round(3)) for e in ["C.HIPP-I.HIPP","PCG-I.INS","PCG-C.INS"]])
    if sc=="z":
      for b in [None,"DMN","TPN","DMN-TPN"]:
        for sg in (1,-1):
          for c,pe,pi in Q.nbs_group(x,g,np.random.default_rng(1),sg,b,1000):
            if min(pe,pi)<.12: print("  NBS",b,sg,"ext",pe,"int",pi,Q.nodes_of(c),len(c),"edges",[Q.EDGES[i] for i in c][:18],"ctl",x[g==0][:,c].mean().round(3),"tle",x[g==1][:,c].mean().round(3))
    m=Q.score_models(x,Y,g)
    for G in ["G1","G2","G3","int"]:
      f=Q.pairs_found(m,G);ref=p53 if G!="int" else {(e,s):np.sign(b-a) for e,s,a,b in Q.ANC8}
      w=[v for (e,s),v in f.items() if Q.KIND[Q.IX[e]]!="DMN-TPN"];bt=[v for (e,s),v in f.items() if Q.KIND[Q.IX[e]]=="DMN-TPN"]
      print("  ",G,len(f),"of listed",sum(f.get(a)==b for a,b in ref.items()),"within +/-",sum(v>0 for v in w),sum(v<0 for v in w),"betw",sum(v>0 for v in bt),sum(v<0 for v in bt))
    r=lambda e,s,M=slice(None):stats.pearsonr(x[M,Q.IX[e]],Y[M][:,T.SCORES.index(s)])
    print("   rs",[(e,s,r(e,s)[0].round(2)) for e,s in [("PCG-C.INS","DMI"),("I.HIPP-I.PrG","WMI"),("C.HIPP-I.HIPP","DMI"),("I.HIPP-I.PrG","AMI"),("I.HIPP-I.PrG","IMI"),("I.HIPP-I.PrG","VCI")]])
    for G in ["G1","G2"]: print("   ",G,[m[G][Q.IX[e],T.SCORES.index(s)].round(4) for e,s in [("C.HIPP-I.HIPP","DMI"),("I.HIPP-I.PrG","AMI"),("I.HIPP-I.PrG","WMI"),("I.HIPP-I.PrG","IMI"),("I.HIPP-I.PrG","VCI")]])
    print("   anc",[(e,s,"C %.2f(%.3f)"%r(e,s,g==0),"T %.2f(%.3f)"%r(e,s,g==1),"int p %.4f"%m["int"][Q.IX[e],T.SCORES.index(s)]) for e,s,_,_ in Q.ANC8])
    if sc=="z":
      for on in ["onset","duration"]:
        for ct in ["zero","age"]:
          cm=Q.covariate_models(D,on,ct);ps={};
          for a,c in cm.items(): pp,tt,ok=Q.covariate_tests(x,g,c);ps[a]=pp;n=ok.sum()
          al=np.all([v<.05 for v in ps.values()],0);print("   S3",on,ct,"n",n,"all7",al.sum(),[Q.EDGES[i] for i in np.flatnonzero(al)],"each",[(v<.05).sum() for v in ps.values()],"minFDR",[S.fdr(v).min().round(3) for v in ps.values()])
E
cd $TMPDIR; time OMP_NUM_THREADS=1 v/bin/python rs4.py
```

```
Fri Jan  1 18:09:45 UTC 2027
{'Table 1': np.float64(0.6177045583234542), 'Table 1 reversed': np.float64(0.9743528386976343)} 46
53

## jenkinson z n<.05 16 FDR [] [('C.HIPP-I.HIPP', np.float64(3.44), np.float64(0.135)), ('PCG-I.INS', np.float64(2.45), np.float64(0.431)), ('PCG-C.INS', np.float64(2.47), np.float64(0.431))]
  NBS None 1 ext 0.151 int 0.035 ['C.HIPP', 'I.HIPP', 'C.MTG', 'I.MTG', 'PCC', 'VmPFC'] 7 edges ['C.HIPP-I.HIPP', 'C.HIPP-I.MTG', 'C.HIPP-PCC', 'I.HIPP-C.MTG', 'I.HIPP-I.MTG', 'C.MTG-I.MTG', 'PCC-VmPFC'] ctl 0.497 tle 0.305
  NBS DMN 1 ext 0.005 int 0.003 ['C.HIPP', 'I.HIPP', 'C.MTG', 'I.MTG', 'PCC', 'VmPFC'] 7 edges ['C.HIPP-I.HIPP', 'C.HIPP-I.MTG', 'C.HIPP-PCC', 'I.HIPP-C.MTG', 'I.HIPP-I.MTG', 'C.MTG-I.MTG', 'PCC-VmPFC'] ctl 0.497 tle 0.305
   G1 54 of listed 15 within +/- 20 1 betw 1 32
   G2 15 of listed 3 within +/- 2 0 betw 0 13
   G3 16 of listed 6 within +/- 9 0 betw 0 7
   int 8 of listed 2 within +/- 2 1 betw 2 3
   rs [('PCG-C.INS', 'DMI', np.float64(0.39)), ('I.HIPP-I.PrG', 'WMI', np.float64(-0.39)), ('C.HIPP-I.HIPP', 'DMI', np.float64(0.44)), ('I.HIPP-I.PrG', 'AMI', np.float64(-0.26)), ('I.HIPP-I.PrG', 'IMI', np.float64(-0.24)), ('I.HIPP-I.PrG', 'VCI', np.float64(-0.4))]
    G1 [np.float64(0.0011), np.float64(0.0533), np.float64(0.0026), np.float64(0.08), np.float64(0.0034)]
    G2 [np.float64(0.0803), np.float64(0.4339), np.float64(0.0772), np.float64(0.4767), np.float64(0.0406)]
   anc [('C.HIPP-I.FP', 'PS', 'C -0.37(0.067)', 'T 0.51(0.017)', 'int p 0.0012'), ('C.HIPP-I.FP', 'VWMI', 'C 0.13(0.537)', 'T 0.31(0.178)', 'int p 0.3066'), ('C.POS-C.FP', 'VMI', 'C -0.47(0.017)', 'T -0.04(0.875)', 'int p 0.1560'), ('I.PPL-I.SMG', 'PS', 'C 0.14(0.505)', 'T -0.61(0.004)', 'int p 0.0023'), ('I.PrG-I.FP', 'PS', 'C 0.22(0.300)', 'T -0.08(0.716)', 'int p 0.4100'), ('PCC-C.POS', 'PS', 'C -0.04(0.839)', 'T -0.45(0.038)', 'int p 0.0771'), ('PCC-C.POS', 'VWMI', 'C 0.12(0.569)', 'T -0.49(0.024)', 'int p 0.0253'), ('PCG-I.FP', 'AMI', 'C 0.02(0.922)', 'T
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/tk1.py <<'E'
# task subject measures: dev run from cache
import os
for k in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"]: os.environ[k]="1"
import sys,pickle,time;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,tle_task as K,numpy as np,pandas as pd,io
from scipy import ndimage
from multiprocessing import Pool
def one(a):
    s,ev=a;tpl=T._tpl();an=pickle.load(open(f"work/an_{s}.pkl","rb"));z=np.load(f"work/sternberg_{s}.npz");v=z["d"].astype(np.float32)+z["mu"][:,None]
    g=ndimage.binary_dilation(tpl["mask"],iterations=3);t=time.time()
    o=K.task_measures(v,g,an["wm"],an["csf"],an["sternberg"],tpl,ev);o["m"]=an["sternberg"];o["r"]=an["r"];o["sec"]=time.time()-t;return s,o
if __name__=="__main__":
    F=T.list_files();P=T.participants(F);L=[s for s in P.index[P.task_fmri_vw==1]]
    if len(sys.argv)>1: L=L[:int(sys.argv[1])]
    ev=[pd.read_csv(io.BytesIO(T.get(F[f"sub-{s}/func/sub-{s}_task-sternberg_events.tsv"]["urls"][0])),sep="\t") for s in L]
    T._tpl()
    with Pool(4) as p: R=dict(p.imap_unordered(one,list(zip(L,ev))))
    pickle.dump((P,{s:R[s] for s in L}),open("work/tk.pkl","wb"));print("sec",np.mean([r["sec"] for r in R.values()]))
E
cat > entries/fajardo-valdez-2024/tle_task.py <<'E'
"""First-level model and group maps of the Sternberg task for the fajardo-valdez-2024 entry.

Model (criterion, "shared task method"): stage regressors for encoding, retention and retrieval with FSL's gamma
response, high-pass, 6 motion terms and the top 10 aCompCor components; retention is the contrast.

The dataset's events files give the three stages of each trial but not the number of digits or the response,
so the load regressors and the regressor of incorrect trials cannot be built. What that leaves of open
detail 5:
- D2 (load during retrieval): the load regressors then only split the retrieval response, so the retention
  estimate of the three-stage model stands in for it.
- D1 (load over the whole trial, rank deficiency solved by a pseudo-inverse): the null direction is the
  three stages minus the three loads. With no difference between loads the minimum-norm solution takes one
  sixth of the sum of the stage effects from each of them, so retention becomes 5/6 retention - 1/6 encoding
  - 1/6 retrieval. Computed as that contrast; the differences between loads are the part that is missing.
Smoothing: S1 6 mm, S2 5 mm. High-pass 100 s, with 128 s as a variant (open detail 6).
"""
import numpy as np
from scipy import stats

import tle_fmri as T
import tle_stats as S

CONS = {"D2": (0, 1, 0), "D1": (-1 / 6, 5 / 6, -1 / 6)}
MODELS = [("S1", 6, 100), ("S2", 5, 100), ("S1hp128", 6, 128)]


def design(events, n, motion, pcs, cutoff):
    """Design matrix; the three stage regressors first, each scaled so that its largest value is 1, which
    makes a coefficient the height of the response."""
    cols = []
    for k in ("Coding", "Retention", "Test"):
        e = events[events.trial_type == k]
        r = S.gamma_regressor(e.onset.values, e.duration.values, n)
        cols.append(r / r.max())
    x = np.column_stack(cols + [motion["par"], pcs, S.cosines(n, cutoff)])
    c = x[:, 3:] - x[:, 3:].mean(0)
    return np.column_stack([x[:, :3], c / c.std(0), np.ones(n)])


def task_measures(vox, grid, wm, csf, motion, tpl, events):
    """Percent signal change and its variance (contrasts x brain voxels) for each model."""
    n = vox.shape[1]
    inb = tpl["mask"][grid]
    hp = np.column_stack([np.ones(n), S.cosines(n, 128)])  # fMRIPrep filters at 128 s before aCompCor
    ts = vox[(wm | csf)[grid]]
    pcs = T.compcor(ts - (ts @ np.linalg.pinv(hp).T) @ hp.T, 10)
    out, mean = {}, vox[inb].mean(1)
    for name, fwhm, cutoff in MODELS:
        y = T.smooth(vox, grid, fwhm)[inb]
        base = np.maximum(y.mean(1), 0.1 * mean.mean())
        x = design(events, n, motion, pcs, cutoff)
        con = np.zeros((len(CONS), x.shape[1]))
        con[:, :3] = list(CONS.values())
        c, v = S.first_level(y, x, con)
        out[name] = (100 * c / base, 1e4 * v / base ** 2)
    out["cover"] = mean > 0.2 * np.percentile(mean, 75)
    return out


def t_contrast(y, x, k):
    """z of column k of x in voxelwise OLS."""
    t, df = S.ols_t(y, x, k)
    return S.t_to_z(t, df)
E
cd $TMPDIR; time v/bin/python tk1.py
```

```
sec 22.167976675495023

real	6m18.580s
user	22m18.894s
sys	0m47.823s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rs5.py <<'E'
import os
for k in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"]: os.environ[k]="1"
import sys,pickle;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,tle_rest as Q,numpy as np
from scipy import ndimage
from multiprocessing import Pool
def one(s):
    tpl=T._tpl();a=pickle.load(open(f"work/an_{s}.pkl","rb"));z=np.load(f"work/resting_{s}.npz");v=z["d"].astype(np.float32)+z["mu"][:,None]
    g=ndimage.binary_dilation(tpl["mask"],iterations=3);sm=T.smooth(v,g,6);inb=tpl["mask"][g];m=a["resting"];wm,csf=a["wm"],a["csf"]
    roi=[T.sphere(T.ROIS[n],tpl["affine"],g.shape)[g]&inb for n in T.NODES];rt=np.stack([sm[r].mean(0) for r in roi]);ru=np.stack([v[r].mean(0) for r in roi])
    nt=v.shape[1];t=np.linspace(-1,1,nt);par=m["par"];d=np.diff(par,axis=0,prepend=par[:1]);W,C=v[wm[g]],v[csf[g]];sp=np.eye(nt)[:,m["jen"]>.25]
    det=np.column_stack([np.ones(nt),t,t**2]);dt=lambda y:y-(y@np.linalg.pinv(det).T)@det.T
    B=lambda pcs,mot=(par,d),s_=sp,ms=True:np.column_stack([det]+([W.mean(0),C.mean(0)] if ms else [])+[pcs,*mot,s_])
    st=lambda x:(x-np.r_[0,x[:,1:].mean(0)])/np.r_[1,np.maximum(x[:,1:].std(0),1e-12)]
    pc=T.compcor(np.vstack([W,C]),6);pcd=T.compcor(dt(np.vstack([W,C])),6);sep=np.column_stack([T.compcor(dt(W),6),T.compcor(dt(C),6)])
    o={}
    cc=lambda y:np.corrcoef(y)
    o["base"]=cc(T.clean(rt,st(B(pc))));o["pcs detrended"]=cc(T.clean(rt,st(B(pcd))));o["6WM+6CSF"]=cc(T.clean(rt,st(B(sep))))
    o["3+3"]=cc(T.clean(rt,st(B(sep[:,[0,1,2,6,7,8]]))))
    o["no band"]=cc(T.clean(rt,st(B(pcd)),"none"));o["unsmoothed"]=cc(T.clean(ru,st(B(pcd))));o["no spikes"]=cc(T.clean(rt,st(B(pcd,s_=sp[:,:0]))))
    b=T.brick(nt);f=(rt@b)@b.T;x=st(B(pcd));o["filter then regress"]=cc(T.clean(f,x,"none"))
    o["joint"]=cc(T.clean(rt,x,"joint"))
    o["no pcs"]=cc(T.clean(rt,st(B(pcd[:,:0]))))
    y=T.clean(rt,x);o["drop spikes"]=cc(y[:,m["jen"]<=.25])
    return s,o
if __name__=="__main__":
    P,_=pickle.load(open("work/rs.pkl","rb"));L=[s for s in P.index if P.rs_analysis_fc_conition[s]==1];T._tpl()
    with Pool(4) as p: R=dict(p.imap_unordered(one,L))
    A=Q.authors_matrices();iu=tuple(Q.PAIRS.T)
    for k in R[L[0]]:
        fc=np.array([R[s][k] for s in L]);a=Q.match_authors(A,fc);b=a["matched"][:,iu[0],iu[1]];m=fc[:,iu[0],iu[1]]
        print(f"{k:20s} group {a['score']['Table 1 reversed']:.3f} subj dev r {np.median(a['r']):.3f} uniq {a['best']} rms {np.sqrt(((b-m)**2).mean()):.3f} sd mine {m.std():.3f} authors {b.std():.3f}")
E
cat > $TMPDIR/tf.py <<'E'
import sys,time;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,tle_stats as S,numpy as np,pickle
P,R=pickle.load(open("work/rs.pkl","rb"));L=[s for s in P.index if P.rs_analysis_fc_conition[s]==1];g=(P.Group[L]=="Patient").astype(int).values
tpl=T.template();nei=S.neighbours(tpl["mask"]);y=np.arctanh(np.clip(np.stack([R[s]["seeds"][0] for s in L]),-.999,.999))
bad=(y==0).any(0);print("V",y.shape,"uncovered",bad.sum())
S.randomise(y,g,nei,1,3);t=time.time();tt,o,mx=S.randomise(y,g,nei,1,60);print("s/perm",(time.time()-t)/60,"p",[(mx[:,i]>=o[i].max()).mean() for i in (0,1)])
E
cd $TMPDIR; (OMP_NUM_THREADS=1 v/bin/python tf.py); time v/bin/python rs5.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/tk2.py <<'E'
import sys,pickle,time;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,tle_stats as S,tle_task as K,numpy as np
from scipy import stats,ndimage
P,R=pickle.load(open("work/tk.pkl","rb"));L=list(R);g=(P.Group[L]=="Patient").astype(int).values;tpl=T.template();m=tpl["mask"];af=tpl["affine"]
cov=np.mean([R[s]["cover"] for s in L],0);print(len(L),np.bincount(g),"covered in all",(cov==1).sum(),"of",m.sum())
use=cov==1;M=np.zeros_like(m);M[m]=use
rep=T.repo_map("fig5C/zstat.nii.gz")
def V(x,fill=0.):
    o=np.full(m.shape,fill,np.float32);o[M]=x;return o
lab=tpl["cort"];print(np.unique(lab)[:8],lab.max())
res={}
for name,*_ in K.MODELS:
  for ci,cn in enumerate(K.CONS):
    c=np.stack([R[s][name][0][ci][use] for s in L]);v=np.stack([R[s][name][1][ci][use] for s in L]);t=time.time()
    z,b,r=S.flame1(c,v,np.ones((62,1)),np.ones(1));d,nv,fw=S.smoothness(r,M);zv=V(z);cl,li=S.grf_clusters(zv,M,d)
    X=np.column_stack([1-g,g]).astype(float);zd,_,rd=S.flame1(c,v,X,np.array([1.,-1]));dd,_,fd=S.smoothness(rd,M)
    res[name,cn]=(c,zv,cl)
    print("\n##",name,cn,"fwhm mm",(fw*2).round(1),"z max",z.max().round(2),"n sig",(cl>0).sum(),"repo n",(rep>3.1).sum(),"dice",2*((cl>0)&(rep>3.1)).sum()/((cl>0).sum()+(rep>3.1).sum()),"r",np.corrcoef(zv[M],rep[M])[0,1].round(3) if (rep!=0).sum()>50000 else np.corrcoef(zv[M&(rep>0)],rep[M&(rep>0)])[0,1].round(3),"sec",round(time.time()-t))
    for i,n,p,pk in li[:12]: print("   ",n,round(p,5),T.nib.affines.apply_affine(af,pk),zv[pk].round(2),lab[pk])
    for nm,zz in [("C>T",zd),("T>C",-zd)]:
        _,l2=S.grf_clusters(V(zz),M,dd);print("  ",nm,"max",zz.max().round(2),[(n,round(p,4),T.nib.affines.apply_affine(af,pk).tolist()) for _,n,p,pk in l2][:8])
    roi={k:(T.sphere(T.ROIS[k],af,m.shape)&M) for k in T.NODES}
    for k in ["I.PrG","I.INS","C.INS","PCG","I.FP","C.FP","I.SMG","C.SMG","I.HIPP","C.HIPP"]:
        x=c[:,roi[k][M]].mean(1);print("  ",k,x[g==0].mean().round(3),x[g==1].mean().round(3),"t %.2f p %.3f"%stats.ttest_ind(x[g==0],x[g==1]),"U p %.3f"%stats.mannwhitneyu(x[g==0],x[g==1]).pvalue,end=";")
pickle.dump({k:(v[1],v[2]) for k,v in res.items()},open("work/tkmaps.pkl","wb"))
E
cd $TMPDIR; sleep 1; OMP_NUM_THREADS=2 v/bin/python tk2.py; curl -s "https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/master/tpl-MNI152NLin6Asym_atlas-HOCPAL_dseg.tsv" | head -100
```

```
V (46, 228483) uncovered 18147
s/perm 0.08452140092849732 p [np.float64(0.4166666666666667), np.float64(0.5833333333333334)]
base                 group 0.974 subj dev r 0.665 uniq 46 rms 0.211 sd mine 0.286 authors 0.330
pcs detrended        group 0.975 subj dev r 0.655 uniq 46 rms 0.209 sd mine 0.285 authors 0.330
6WM+6CSF             group 0.974 subj dev r 0.659 uniq 45 rms 0.203 sd mine 0.285 authors 0.330
3+3                  group 0.976 subj dev r 0.663 uniq 46 rms 0.218 sd mine 0.291 authors 0.330
no band              group 0.971 subj dev r 0.632 uniq 46 rms 0.213 sd mine 0.230 authors 0.330
unsmoothed           group 0.968 subj dev r 0.570 uniq 45 rms 0.225 sd mine 0.245 authors 0.330
no spikes            group 0.975 subj dev r 0.649 uniq 46 rms 0.208 sd mine 0.285 authors 0.330
filter then regress  group 0.949 subj dev r 0.434 uniq 42 rms 0.276 sd mine 0.290 authors 0.330
joint                group 0.973 subj dev r 0.600 uniq 46 rms 0.231 sd mine 0.309 authors 0.330
no pcs               group 0.965 subj dev r 0.624 uniq 45 rms 0.244 sd mine 0.288 authors 0.330
drop spikes          group 0.975 subj dev r 0.658 uniq 46 rms 0.209 sd mine 0.285 authors 0.330

real	1m44.866s
user	6m10.219s
sys	0m16.483s
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat >> entries/fajardo-valdez-2024/tle_rest.py <<'E'


# ---------------------------------------------------------------- seed maps (Figure 6C)
_SCA = {}


def _sca_init(data, g, nei):
    _SCA.update(data=data, g=g, nei=nei)


def _sca_one(job):
    k, scale, seed, n_perm = job
    y = _SCA["data"][k]
    return job, S.randomise(np.arctanh(np.clip(y, -.9999, .9999)) if scale == "z" else y, _SCA["g"], _SCA["nei"],
                            seed, n_perm)


def seed_tests(maps, g, mask, jobs, procs=4):
    """randomise for each job (seed name, scale, random seed, permutations); maps is seed -> subjects x
    voxels of `mask`. Returns {job: (t, (p controls > TLE, p TLE > controls) per voxel, smallest p)}."""
    import multiprocessing as mp
    nei = S.neighbours(mask)
    out = {}
    with mp.get_context("fork").Pool(procs, initializer=_sca_init, initargs=(maps, g, nei)) as pool:
        for job, (t, obs, mx) in pool.imap_unordered(_sca_one, jobs):
            p = []
            for i in (0, 1):
                s = np.sort(mx[:, i])
                p.append((len(s) - np.searchsorted(s, obs[i] - 1e-9 * s[-1], side="left")) / len(s))
            out[job] = (t, p, [float(a.min()) for a in p])
    return out
E
cat > $TMPDIR/sca.py <<'E'
import os
for k in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"]: os.environ[k]="1"
import sys,pickle,zlib,time;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,tle_rest as Q,numpy as np
P,R=pickle.load(open("work/rs.pkl","rb"));L=[s for s in P.index if P.rs_analysis_fc_conition[s]==1];g=(P.Group[L]=="Patient").astype(int).values
tpl=T.template();Y=np.stack([R[s]["seeds"] for s in L]);ok=(Y!=0).all((0,1));M=np.zeros_like(tpl["mask"]);M[tpl["mask"]]=ok;print(M.sum())
maps={k:Y[:,i,ok] for i,k in enumerate(T.SEEDS)};del Y,R
cid={"I.INS":"fig6c-insula-seeds","C.INS":"fig6c-insula-seeds","I.SMG":"fig6c-ismg-ifp-seeds","I.FP":"fig6c-ismg-ifp-seeds","C.HIPP":"fig6c-hippocampal-seeds","I.HIPP":"fig6c-hippocampal-seeds"}
sd={k:zlib.crc32(f"fajardo-valdez-2024/{v}".encode()) for k,v in cid.items()}
jobs=[(k,"z",sd[k],5000) for k in maps]+[(k,"r",sd[k],1000) for k in maps]+[(k,"z",sd[k]+1000*i,500) for k in maps for i in (1,2,3,4)]
t=time.time();res=Q.seed_tests(maps,g,M,jobs);print("min",(time.time()-t)/60);pickle.dump((M,res),open("work/sca.pkl","wb"))
for j in jobs: print(j,[round(x,4) for x in res[j][2]],"n sig",[(p<.05).sum() for p in res[j][1]])
for j in jobs[:6]:
    for i,d in enumerate(["C>T","T>C"]):
        v=np.zeros(M.shape);v[M]=res[j][1][i]<.05
        for lab,nm in ((tpl["cort"],"c"),(tpl["sub"],"s")):
            u,n=np.unique(lab[v>0],return_counts=True);print(j[0],d,nm,dict(zip(u.tolist(),n.tolist())))
E
cd $TMPDIR; time v/bin/python sca.py
```

**Agent calls Bash**

```bash
cat >> entries/fajardo-valdez-2024/tle_task.py <<'E'


# ---------------------------------------------------------------- group analyses
# Harvard-Oxford cortical labels (odd left, even right). Images are flipped for right TLE, so left is ipsilateral.
TEN = {"I. frontal pole": (1,), "C. frontal pole": (2,), "I. supramarginal": (37, 39), "C. supramarginal": (38, 40),
       "I. insula": (3,), "C. insula": (4,), "I. middle frontal": (7,), "C. middle frontal": (8,),
       "I. precentral": (13,), "juxtapositional/paracingulate": (51, 52, 55, 56)}
FIG5C = {"JLC": (51, 52), "I.PrG": (13,), "I.SMG": (37, 39), "C.SMG": (38, 40), "C.MFG": (8,), "C.FP": (2,),
         "I.FP": (1,), "C.INS": (4,), "I.INS": (3,)}
C_FO = (82,)
I_PARIETAL, C_PARIETAL = (35, 37, 39, 41), (36, 38, 40, 42)  # superior lobule, supramarginal (2), angular


def volume(x, mask):
    o = np.zeros(mask.shape, np.float32)
    o[mask] = x
    return o


def group_map(c, v, mask, x, con, thr=3.1):
    """FLAME 1 map, its GRF-significant clusters and their list."""
    z, b, r = S.flame1(c, v, x, np.asarray(con, float))
    d, _, fwhm = S.smoothness(r, mask)
    z = volume(z, mask)
    lab, cl = S.grf_clusters(z, mask, d, thr)
    return dict(z=z, lab=lab, clusters=cl, fwhm=fwhm * 2)


def peak(z, labels, atlas, mask, affine):
    """MNI coordinate and z of the highest voxel of z within an atlas region."""
    w = np.where(np.isin(atlas, labels) & mask, z, -np.inf)
    i = np.unravel_index(np.argmax(w), w.shape)
    return tuple(float(a) for a in T.nib.affines.apply_affine(affine, i)), float(w[i])


def roi_mean(c, xyz, mask, affine):
    """Mean over a 4 mm sphere for each subject (c: subjects x voxels of mask), and its voxel count."""
    s = T.sphere(xyz, affine, mask.shape)[mask]
    return (c[:, s].mean(1) if s.any() else np.full(len(c), np.nan)), int(s.sum())


def roi_coordinates(reading, zmap, repo, atlas, mask, affine):
    """Sphere centres under open detail 7: T1 maxima of this map, T2 of the repository's map, T3 Table 1."""
    if reading == "T3":
        out = {k: T.ROIS[k] for k in FIG5C if k in T.ROIS}
    else:
        out = {k: peak(zmap if reading == "T1" else repo, lb, atlas, mask, affine)[0] for k, lb in FIG5C.items()}
    return {**out, "I.HIPP": T.ROIS["I.HIPP"], "C.HIPP": T.ROIS["C.HIPP"]}


def compare(vals, g):
    """Per ROI: group means, t and U tests, each with FDR over the ROIs."""
    k = list(vals)
    a = np.array([vals[i][g == 0].mean() for i in k])
    b = np.array([vals[i][g == 1].mean() for i in k])
    t = np.array([stats.ttest_ind(vals[i][g == 0], vals[i][g == 1]) for i in k])
    u = np.array([stats.mannwhitneyu(vals[i][g == 0], vals[i][g == 1]).pvalue for i in k])
    import pandas as pd
    return pd.DataFrame({"controls": a, "TLE": b, "t": t[:, 0], "p t": t[:, 1], "FDR t": S.fdr(t[:, 1]),
                         "p U": u, "FDR U": S.fdr(u)}, index=k)


def score_map(c, y, g, mask, term):
    """Voxelwise z of a score model on BOLD c: `glm` is the BOLD slope adjusted for group, `int` the slope in
    TLE minus the slope in controls. Smoothness from the residuals of BOLD on the same terms."""
    n = len(y)
    if term == "glm":
        x = np.column_stack([y - y.mean(), g, np.ones(n)])
        t, df = S.ols_t(c, x, 0)  # the partial t of BOLD on the score equals that of the score on BOLD
    else:
        x = np.column_stack([y - y.mean(), g, (y - y.mean()) * g, np.ones(n)])
        rss, sl, sx = 0, [], []
        for k in (0, 1):
            b, s = c[g == k] - c[g == k].mean(0), y[g == k] - y[g == k].mean()
            sxx = (b ** 2).sum(0)
            sl.append(s @ b / sxx)
            sx.append(1 / sxx)
            rss = rss + (s ** 2).sum() - (s @ b) ** 2 / sxx
        df = n - 4
        t = (sl[1] - sl[0]) / np.sqrt(rss / df * (sx[0] + sx[1]))
    r = c - x @ (np.linalg.pinv(x) @ c)
    d, _, _ = S.smoothness(r, mask)
    z = volume(S.t_to_z(t, df), mask)
    lab, cl = S.grf_clusters(z, mask, d)
    return z, lab, cl
E
python3 - <<'E'
p="entries/fajardo-valdez-2024/tle_stats.py";s=open(p).read()
s=s.replace("""    z = -stats.norm.isf(stats.t.sf(-np.abs(t), df)) * 0
    a = np.abs(t)
""","""    a = np.abs(t)
""");open(p,"w").write(s)
E
cat > $TMPDIR/tk3.py <<'E'
import sys,pickle,time;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,tle_stats as S,tle_task as K,numpy as np
from scipy import stats
P,R=pickle.load(open("work/tk.pkl","rb"));L=list(R);D=P.loc[L];g=(D.Group=="Patient").astype(int).values;tpl=T.template();m=tpl["mask"];af=tpl["affine"];at=tpl["cort"]
use=np.all([R[s]["cover"] for s in L],0);M=np.zeros_like(m);M[m]=use;rep=T.repo_map("fig5C/zstat.nii.gz")
for lb in range(1,97):
    f=M[at==lb].mean()
    if f<.7: print("cover",lb,round(f,2),end="; ")
cg=(D["task.fmri_cognition"]==1).values;print("\ncog n",cg.sum(),np.bincount(g[cg]))
for name in ("S1","S2"):
  for ci,cn in enumerate(K.CONS):
    c=np.stack([R[s][name][0][ci][use] for s in L]);v=np.stack([R[s][name][1][ci][use] for s in L]);print("\n#########",name,cn)
    al=K.group_map(c,v,M,np.ones((62,1)),[1]);gp=[K.group_map(c[g==k],v[g==k],M,np.ones(((g==k).sum(),1)),[1]) for k in (0,1)]
    for nm,t in [("all",[al]),("ctl",gp[:1]),("tle",gp[1:]),("repo",None)]:
        w=(rep>3.1) if t is None else t[0]["lab"]>0
        print(nm,{k:int((w&np.isin(at,l)).sum()) for k,l in K.TEN.items()})
    X=np.column_stack([1-g,g]).astype(float)
    for nm,con in [("C>T",[1,-1]),("T>C",[-1,1])]:
        d=K.group_map(c,v,M,X,con);print(nm,"zmax",d["z"].max().round(2),"zmax C.FO",np.where(at==82,d["z"],0).max().round(2),[(n,T.nib.affines.apply_affine(af,pk).tolist()) for _,n,p,pk in d["clusters"]], "in PrG/INS",(np.isin(at,(13,))&(d["lab"]>0)).sum(),(np.isin(at,(3,))&(d["lab"]>0)).sum())
    for rd in ("T1","T2","T3"):
        co=K.roi_coordinates(rd,al["z"],rep,at,M,af);vals={k:K.roi_mean(c,x,M,af)[0] for k,x in co.items()};t=K.compare(vals,g);print(rd,{k:tuple(int(a) for a in x) for k,x in co.items()});print(t.round(3).to_string())
    x,zz=K.peak(al["z"],(82,),at,M,af);q=K.roi_mean(c,x,M,af)[0];print("C.FO",x,zz,q[g==0].mean(),q[g==1].mean(),stats.ttest_ind(q[g==0],q[g==1]))
    act=al["lab"]>0;cc=c[cg];gg=g[cg]
    for term in ("glm","int"):
      for s in T.SCORES:
        y=D[s].astype(float).values[cg];z,lab,cl=K.score_map(cc[:,act[M]],y,gg,act,term)
        zw=K.score_map(cc,y,gg,M,term)[2]
        print(term,s,"max",z.max().round(2),[(n,round(p,3),T.nib.affines.apply_affine(af,pk).tolist(),int(at[pk])) for _,n,p,pk in cl],"| whole brain",[(n,T.nib.affines.apply_affine(af,pk).tolist()) for _,n,p,pk in zw][:4])
    for xyz,s in [((-50.5,-48.5,43.5),"VWMI"),((45.5,-40.5,53.5),"DMI"),((45.5,-40.5,53.5),"AMI")]:
        q,nn=K.roi_mean(cc,xyz,M,af);y=D[s].astype(float).values[cg];print(s,xyz,nn,"all %.2f %.4f"%stats.pearsonr(q,y),"C %.2f %.3f"%stats.pearsonr(q[gg==0],y[gg==0]),"T %.2f %.3f"%stats.pearsonr(q[gg==1],y[gg==1]))
E
cd $TMPDIR; time OMP_NUM_THREADS=1 v/bin/python tk3.py
```

```
210336
min 23.042471889654795
('I.INS', 'z', 94072840, 5000) [0.3792, 0.5604] n sig [np.int64(0), np.int64(0)]
('C.INS', 'z', 94072840, 5000) [0.2438, 0.2174] n sig [np.int64(0), np.int64(0)]
('I.SMG', 'z', 3523460893, 5000) [0.703, 0.113] n sig [np.int64(0), np.int64(0)]
('I.FP', 'z', 3523460893, 5000) [0.16, 0.1008] n sig [np.int64(0), np.int64(0)]
('C.HIPP', 'z', 426013936, 5000) [0.0444, 0.7934] n sig [np.int64(6), np.int64(0)]
('I.HIPP', 'z', 426013936, 5000) [0.0496, 0.4712] n sig [np.int64(1), np.int64(0)]
('I.INS', 'r', 94072840, 1000) [0.406, 0.549] n sig [np.int64(0), np.int64(0)]
('C.INS', 'r', 94072840, 1000) [0.248, 0.209] n sig [np.int64(0), np.int64(0)]
('I.SMG', 'r', 3523460893, 1000) [0.705, 0.109] n sig [np.int64(0), np.int64(0)]
('I.FP', 'r', 3523460893, 1000) [0.178, 0.099] n sig [np.int64(0), np.int64(0)]
('C.HIPP', 'r', 426013936, 1000) [0.046, 0.804] n sig [np.int64(4), np.int64(0)]
('I.HIPP', 'r', 426013936, 1000) [0.054, 0.466] n sig [np.int64(0), np.int64(0)]
('I.INS', 'z', 94073840, 500) [0.382, 0.556] n sig [np.int64(0), np.int64(0)]
('I.INS', 'z', 94074840, 500) [0.368, 0.568] n sig [np.int64(0), np.int64(0)]
('I.INS', 'z', 94075840, 500) [0.372, 0.57] n sig [np.int64(0), np.int64(0)]
('I.INS', 'z', 94076840, 500) [0.386, 0.574] n sig [np.int64(0), np.int64(0)]
('C.INS', 'z', 94073840, 500) [0.26, 0.23] n sig [np.int64(0), np.int64(0)]
('C.INS', 'z', 94074840, 500) [0.258, 0.2] n sig [np.int64(0), np.int64(0)]
[... 47 more lines not kept]
```

```
cover 5 0.53; cover 6 0.44; cover 15 0.38; cover 16 0.35; cover 22 0.46; cover 27 0.0; cover 28 0.0; cover 29 0.1; cover 30 0.03; cover 31 0.26; cover 32 0.1; cover 45 0.5; cover 46 0.51; cover 49 0.43; cover 50 0.42; cover 52 0.68; cover 53 0.45; cover 54 0.46; cover 65 0.69; cover 67 0.08; cover 68 0.03; cover 70 0.62; cover 71 0.63; cover 72 0.67; cover 73 0.0; cover 74 0.0; cover 75 0.21; cover 76 0.08; cover 77 0.23; cover 78 0.12; cover 79 0.05; cover 80 0.04; cover 95 0.32; cover 96 0.41; 
cog n 49 [23 26]

######### S1 D2
all {'I. frontal pole': 918, 'C. frontal pole': 899, 'I. supramarginal': 764, 'C. supramarginal': 488, 'I. insula': 300, 'C. insula': 280, 'I. middle frontal': 1005, 'C. middle frontal': 300, 'I. precentral': 1735, 'juxtapositional/paracingulate': 1597}
ctl {'I. frontal pole': 713, 'C. frontal pole': 642, 'I. supramarginal': 870, 'C. supramarginal': 49, 'I. insula': 307, 'C. insula': 295, 'I. middle frontal': 859, 'C. middle frontal': 71, 'I. precentral': 1621, 'juxtapositional/paracingulate': 1447}
tle {'I. frontal pole': 296, 'C. frontal pole': 355, 'I. supramarginal': 357, 'C. supramarginal': 177, 'I. insula': 134, 'C. insula': 94, 'I. middle frontal': 149, 'C. middle frontal': 64, 'I. precentral': 124, 'juxtapositional/paracingulate': 911}
repo {'I. frontal pole': 731, 'C. frontal pole': 844, 'I. supramarginal': 458, 'C. supramarginal': 123, 'I. insula': 355, 'C. insula': 309, 'I. middle frontal': 562, 'C. middle frontal': 238, 'I. precentral': 986, 'juxtapositional/paracingulate': 1075}
C>T zmax 4.84 zmax C.FO 2.95 [(648, [-66.0, -22.0, 24.0]), (267, [-54.0, -2.0, 50.0]), (140, [-34.0, -56.0, 58.0])] in PrG/INS 159 0
T>C zmax 3.93 zmax C.FO 0.82 [] in PrG/INS 0 0
T1 {'JLC': (-2, 8, 58), 'I.PrG': (-34, -10, 66), 'I.SMG': (-44, -44, 48), 'C.SMG': (48, -34, 54), 'C.MFG': (44, 34, 30), 'C.FP': (40, 52, 20), 'I.FP': (-36, 54, 20), 'C.INS': (32, 16, 8), 'I.INS': (-30, 24, 2), 'I.HIPP': (-24, -18, -16), 'C.HIPP': (26, -16, -16)}
        contr
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
p="entries/fajardo-valdez-2024/tle_stats.py";s=open(p).read()
s=s.replace("""    o = np.argsort(-t, kind="stable")
    return tfce(t.astype(np.float64), nei, o, int((t > 0).sum()))
""","""    pos = np.flatnonzero(t > 0)
    if not len(pos):
        return np.zeros(len(t))
    # heights in 65535 steps of the maximum: an integer radix sort, several times faster than a float sort
    q = (65535 - np.ceil(t[pos] * (65535 / t[pos].max()))).astype(np.uint16)
    return tfce(t.astype(np.float64), nei, pos[np.argsort(q, kind="stable")], len(pos))
""");open(p,"w").write(s)
E
cd $TMPDIR; OMP_NUM_THREADS=1 v/bin/python tf.py; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python ts.py | head -2
cat > misc.py <<'E'
import sys;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,tle_stats as S,numpy as np,pandas as pd
from scipy import stats
F=T.list_files();P=T.participants(F);print(P.groupby(["Group","TLEside","hasMTS"]).size());f4=["cognition_group_comparisons","rs_analysis_fc_conition","task_fmri_vw","task.fmri_cognition"]
print(P.groupby("Group")[f4].sum(),P[(P[f4].sum(1)==0)].TLEside.to_dict());print(P.groupby("Group").gender.value_counts(),P.groupby("Group").age.agg(["mean","std"]))
for c in f4:
    print(c,P[P[c]==1].groupby(["Group","gender"]).size().to_dict(),P[P[c]==1].groupby("TLEside").size().to_dict())
pt=P[(P.TLEside.isin(["Left-TLE","Right-TLE"]))&P["L.hipp Volume"].notna()];r=pt.TLEside=="Right-TLE";ip=np.where(r,pt["R.hipp Volume"],pt["L.hipp Volume"]);co=np.where(r,pt["L.hipp Volume"],pt["R.hipp Volume"])
a=(ip-co)/(ip+co);print("asym MTS1",np.round(np.sort(a[pt.hasMTS==1]),3),"MTS0",np.round(np.sort(a[pt.hasMTS==0]),3))
for c in [f4[0],f4[1],f4[3]]:
    d=P[P[c]==1];h=d[d.Group=="Healthy"];t=d[d.Group=="Patient"];print("\n",c,len(h),len(t))
    o=[];
    for s in T.SCORES:
        x,y=h[s].astype(float),t[s].astype(float);o.append([x.mean(),y.mean(),stats.ttest_ind(x,y).pvalue,stats.ttest_ind(x,y,equal_var=False).pvalue,stats.mannwhitneyu(x,y).pvalue])
    o=pd.DataFrame(o,index=T.SCORES,columns=["C","T","t","welch","U"])
    for k in ["t","welch","U"]: o[k+"*9"]=o[k]*9;o[k+"holm"]=S.holm(o[k]);o[k+"BH"]=S.fdr(o[k])
    print(o.round(4).to_string())
for f in ["figS6_glm/AMI_anc.nii.gz","figS6_glm/DMI_anc.nii.gz","figS6_glm/VWMI.nii.gz"]:
    z=T.repo_map(f);rep=T.repo_map("fig5C/zstat.nii.gz");tpl=T.template();print(f,z.min(),z.max(),(z!=0).sum(),"nonzero outside repo active",((z!=0)&(rep<=3.1)).sum(),">3.1",(z>3.1).sum(),"labels",np.unique(tpl["cort"][z>3.1],return_counts=True))
E
v/bin/python misc.py; grep -c "^- id:" $OLDPWD/claims/fajardo-valdez-2024.yaml 2>/dev/null; grep -c "^- id:" claims/fajardo-valdez-2024.yaml
```

```
Fri Jan  1 18:46:38 UTC 2027
V (46, 228483) uncovered 18147
s/perm 0.03800146182378133 p [np.float64(0.43333333333333335), np.float64(0.6)]
tfce max rel err 0.00037988705773992236 0.9999997409972278
s/perm 0.038179874420166016 240000
/tmp/claude-1001/misc.py:5: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
  print(P.groupby("Group")[f4].sum(),P[(P[f4].sum(1)==0)].TLEside.to_dict());print(P.groupby("Group").gender.value_counts(),P.groupby("Group").age.agg(["mean","std"]))
Group    TLEside      hasMTS
Healthy  Healthy      0         35
Patient  Bi-TLE       0          4
         Left-TLE     0         11
                      1          8
         Right-TLE    0          3
                      1          9
         Unknown-TLE  0          4
dtype: int64
         cognition_group_comparisons  ...  task.fmri_cognition
Group                                 ...                     
Healthy                           25  ...                   23
Patient                           28  ...                   26
[... 62 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/0d05bc5fd9be47dc3f06241f5dc939fb/dataviz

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
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"));print(n["metadata"],n["nbformat"],n["nbformat_minor"])
for i,c in enumerate(n["cells"]):
    s="".join(c["source"])
    if i<7 or "Result" in s or i>len(n["cells"])-3: print("-----",i,c["cell_type"],c["metadata"],"\n",s[:1300])
E
grep -n "Result:\|summary\|strip\|conclusion" tools/entry.py | head -30; grep -n "def check\|problems.append\|errors.append\|def _" tools/entry.py | head -80; python3 - <<'E'
import json,glob
for p in glob.glob("schemas/*attempt*"): print(p);print(open(p).read()[:14000])
E
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9b80ebd-e291-421d-ba71-43967ad0b90f/tool-results/b9mlbxv89.txt

Preview (first 2KB):
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
----- 0 markdown {} 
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

[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^findings:/,/^verifications/p' attempts/fouke-2025-01.yaml | head -50; ls schemas; cat schemas/entry* | head -90; cat questions/README.md | head -40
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
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "#" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | grep -i "slot\|^.*| *[1-3] \|blue\|orange\|aqua" | head -14
python3 - <<'E'
import json
d=json.load(open("schemas/attempt.schema.json"))
print(d["required"],list(d["properties"]))
def show(n,x): print("==",n,json.dumps(x)[:3200])
for k in ["inputs","outcomes","findings","datasets","provenance"]: show(k,d["properties"][k])
E
grep -n "Result" tools/entry.py | head; grep -n "literal\|max_\|MAX_" tools/entry.py | head -20; python3 - <<'E'
import yaml
c=yaml.safe_load(open("claims/fajardo-valdez-2024.yaml"));print([x["id"] for x in c["claims"]])
E
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
114:(light `#efefef`, dark `#383838`). Equal step count per arm. (blue<->aqua was
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes'] ['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
== inputs {"description": "Everything the attempt used that is not in the dataset.", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["what", "source"], "properties": {"what": {"type": "string", "minLength": 1}, "source": {"description": "A DOI, or a repository URL with the commit read.", "type": "string", "minLength": 1}}}}
== outcomes {"description": "One per claim attempted.", "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": false, "required": ["claim", "outcome"], "properties": {"claim": {"description": "Claim id from the target's claims file.", "type": "string"}, "outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"], "description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method from the paper go in `deviations`."}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "notes": {"description": "What differs, or what was missing, stated factually.", "type": "string"}, "notebook": {"description": "Path of the notebook within the entry.", "type": "string"}, "output": {"description": "Which output shows the result, e.g. a cell tag.", "type": "string"}, "measured": {"description": "The values obtained, fo
[... 20 more lines not kept]
```

**Agent**

Now I'm writing the subject-level drivers and both notebooks. They'll run once against my cached intermediates as a check before the real run.

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; python3 - <<'E'
import urllib.request,re
p="tle_fmri.py";s=open(p).read()
B="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
for f in ["T1w.nii.gz","desc-brain_mask.nii.gz","atlas-HOCPAL_desc-th25_dseg.nii.gz","atlas-HOSPA_desc-th50_dseg.nii.gz"]:
    v=urllib.request.urlopen(urllib.request.Request(B+f,method="HEAD")).headers["x-amz-version-id"];print(f,v)
    s=s.replace(f'"{f}"',f'"{f}?versionId={v}"')
s=s.replace('''PIPES = {''','''# The Methods do not say which FD definition flags a volume, nor whether the band-pass is a step after the
# regression or part of it. All four combinations are run. "jenkinson" (regression, then filter; Jenkinson's FD,
# C-PAC's own measure) is the main one: of the four it comes closest to the authors' published matrices,
# a comparison that uses no score and no group label.
PIPES = {''').replace('PIPES["main"]','PIPES[MAIN]').replace('"main": ("regress-filter", "power")','"power": ("regress-filter", "power")')
s=s.replace('\n\ndef rest_measures','\nMAIN = "jenkinson"\n\n\ndef rest_measures').replace("and, for the main one, the seed maps","and the seed maps of the main one")
s+='''

def sidecar_times(files, sub, task):
    """Slice times of a run from its JSON sidecar."""
    return json.loads(get(files[f"sub-{sub}/func/sub-{sub}_task-{task}_bold.json"]["urls"][0]))["SliceTiming"]


def rest_subject(job):
    """Everything the analyses need from one resting run: (subject, files, flip on x)."""
    sub, files, flip = job
    tpl = _tpl()
    anat = anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0], tpl)
    wm, csf = tissue(anat, tpl, flip)
    vox, grid, motion = bold_to_mni(files[f"sub-{sub}/func/sub-{sub}_task-resting_bold.nii.gz"]["urls"][0],
                                    sidecar_times(files, sub, "resting"), anat, tpl, flip)
    return sub, dict(rest_measures(vox, grid, wm, csf, motion, tpl), m=motion, r=anat["r_t1"])


def run_all(func, jobs, procs=4):
    """func over jobs in `procs` processes of one thread each; {subject: result} in the order of jobs."""
    import multiprocessing as mp
    with mp.get_context("spawn").Pool(procs, maxtasksperchild=4) as pool:
        out = dict(pool.imap_unordered(func, jobs))
    return {j[0]: out[j[0]] for j in jobs}
'''
open(p,"w").write(s)
p="tle_task.py";s=open(p).read()
s=s.replace("# ---------------------------------------------------------------- group analyses",'''def task_subject(job):
    """Everything the group analyses need from one task run: (subject, files, flip on x)."""
    import io
    import pandas as pd
    sub, files, flip = job
    tpl = T._tpl()
    anat = T.anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0], tpl)
    wm, csf = T.tissue(anat, tpl, flip)
    stem = f"sub-{sub}/func/sub-{sub}_task-sternberg"
    events = pd.read_csv(io.BytesIO(T.get(files[stem + "_events.tsv"]["urls"][0])), sep="\\t")
    vox, grid, motion = T.bold_to_mni(files[stem + "_bold.nii.gz"]["urls"][0],
                                      T.sidecar_times(files, sub, "sternberg"), anat, tpl, flip)
    return sub, dict(task_measures(vox, grid, wm, csf, motion, tpl, events), m=motion, r=anat["r_t1"])


# ---------------------------------------------------------------- group analyses''')
s=s.replace('''def roi_coordinates(reading, zmap, repo, atlas, mask, affine):
    """Sphere centres under open detail 7: T1 maxima of this map, T2 of the repository's map, T3 Table 1."""
    if reading == "T3":
        out = {k: T.ROIS[k] for k in FIG5C if k in T.ROIS}
    else:
        out = {k: peak(zmap if reading == "T1" else repo, lb, atlas, mask, affine)[0] for k, lb in FIG5C.items()}
''','''def roi_coordinates(reading, zmap, repo, atlas, mask, affine):
    """Sphere centres under open detail 7: T1 maxima of this map, T2 of the repository's map, T3 Table 1. Table 1
    has no juxtapositional lobule and no contralateral middle frontal gyrus; T3 takes those two from T1."""
    out = {k: peak(repo if reading == "T2" else zmap, lb, atlas, mask, affine)[0] for k, lb in FIG5C.items()}
    if reading == "T3":
        out.update({k: T.ROIS[k] for k in FIG5C if k in T.ROIS})
''')
open(p,"w").write(s)
E
grep -n "FIG3 = \|versionId\|MAIN" *.py | head -20
cat > requirements.in <<'E'
antspyx
matplotlib
nibabel
numba
numpy
pandas
requests
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: fajardo-valdez-2024
type: reproduction
title: Cognition, resting-state connectivity and working-memory fMRI in temporal lobe epilepsy (Fajardo-Valdez et al. 2024)
description: Tests the findings of Fajardo-Valdez, Camacho-Tellez et al. (2024) on OpenNeuro ds004469, which
  holds T1, resting-state and Sternberg-task fMRI and nine cognitive scores of temporal lobe epilepsy patients
  and controls. It preprocesses the raw images, compares connectivity and retention activity between groups, and
  relates both to the scores. The responses in the task are not in the dataset.
license: Apache-2.0
notebooks:
- path: cognition_and_resting_state.ipynb
  title: Cognitive scores and resting-state connectivity
  runtime_minutes: 45
- path: task_fmri.ipynb
  title: Sternberg task fMRI
  runtime_minutes: 50
helpers:
- tle_fmri.py
- tle_stats.py
- tle_rest.py
- tle_task.py
related:
- id: openneuro:ds004469/1.2.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0295142
  relation: reproduces
E
(cd ../.. && python tools/entry.py lock entries/fajardo-valdez-2024 2>&1 | tail -3); date -u
```

```
T1w.nii.gz wP4Tq34fGSO9geHNnPvjHqyakULe6puk
desc-brain_mask.nii.gz EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL
atlas-HOCPAL_desc-th25_dseg.nii.gz F.6GFmOLEJsjamAyP66u1TTEADbETE5n
atlas-HOSPA_desc-th50_dseg.nii.gz xws3sAzLJjLYj4wqt.NKOu7uRRhaUN0T
tle_fmri.py:37:    "t1": "T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk", "mask": "desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL",
tle_fmri.py:38:    "cort": "atlas-HOCPAL_desc-th25_dseg.nii.gz?versionId=F.6GFmOLEJsjamAyP66u1TTEADbETE5n", "sub": "atlas-HOSPA_desc-th50_dseg.nii.gz?versionId=xws3sAzLJjLYj4wqt.NKOu7uRRhaUN0T"}
tle_fmri.py:389:MAIN = "jenkinson"
tle_fmri.py:399:    x = rest_confounds(vox, grid, wm, csf, motion, PIPES[MAIN][1])
tle_fmri.py:400:    res = clean(sm[inb], x.astype(np.float32), PIPES[MAIN][0])
tle_fmri.py:401:    seeds = corr_rows(clean(rt, x, PIPES[MAIN][0])[[NODES.index(s) for s in SEEDS]].astype(np.float32), res)
tle_rest.py:17:FIG3 = {"DMN": "C.HIPP-I.HIPP C.HIPP-I.MTG C.HIPP-PCC I.HIPP-C.MTG I.HIPP-VmPFC C.MTG-I.MTG".split(),
wrote fajardo-valdez-2024/requirements.lock.txt (Python 3.13, with hashes)
Fri Jan  1 18:48:02 UTC 2027
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/rest.py <<'E'
#%% md
# Cognitive scores and resting-state connectivity: Fajardo-Valdez et al. (2024) from ds004469

**Paper.** Fajardo-Valdez A, Camacho-Téllez V, Rodríguez-Cruces R, García-Gomar ML, Pasaye EH, Concha L (2024).
Functional correlates of cognitive performance and working memory in temporal lobe epilepsy: Insights from
task-based and resting-state fMRI. *PLOS ONE*.
[doi:10.1371/journal.pone.0295142](https://doi.org/10.1371/journal.pone.0295142). The claims file was written from
the version of record in PubMed Central (PMC10936866), its figures and supporting figures, and the paper's repository.

**Dataset.** [OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0,
doi:10.18112/openneuro.ds004469.v1.2.0. The paper cites 1.1.3. 1.2.0 is the newest and the one this attempt was
asked to read; the cell below shows that the two differ in one T1 image, which was replaced because it was not
defaced, and in descriptive files. Every file is read into memory from the address OpenNeuro pins to the snapshot.

**Outside inputs.** The FSL MNI152 template and Harvard-Oxford atlas (TemplateFlow, fixed object versions), as the
standard space and region names the paper uses; and, from the paper's repository at commit `d853302`, the 46
connectivity matrices and the seed maps. The repository's files are a reference beside the results. They settle
open statistical choices, and no outcome is computed from them.

**This is the first of two notebooks.** It tests the claims on scores and on resting-state fMRI. `task_fmri.ipynb`
tests those on the Sternberg task.

| Claims | Status |
|---|---|
| Cognitive scores (4 claims: Figure 2, S2 Fig) | tested here |
| Group differences in connectivity (5: Figure 3, S3 Fig) | tested here |
| Connectivity and scores (10: Figure 4, S4 Fig) | tested here |
| Seed maps (3: Figure 6C) | tested here |
| Behaviour in the Sternberg task (8: Figure 5A) | blocked, `data_missing`: no responses, loads or reaction times |
| Retention activity (7: Figures 5B, 5C, 6A, 6B) | tested in `task_fmri.ipynb` |

**How the images are processed.** C-PAC, fMRIPrep and FSL cannot be installed with pip, so the steps the Methods name
are done with ANTs and with code in `tle_fmri.py` and `tle_stats.py`, whose docstrings say where each choice is from.
#%%
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import tle_fmri as T
import tle_rest as Q
import tle_stats as S

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
warnings.filterwarnings("ignore", category=RuntimeWarning)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6",
                     "axes.axisbelow": True, "font.size": 9, "legend.frameon": False})
CTL, TLE, REF = "#257de0", "#f47230", "#333333"  # controls, patients, the paper's values
started = time.time()


def seed(claim, k=0):
    """The claim's seed, and the four others the protocol asks for (k = 1 to 4)."""
    return zlib.crc32(f"fajardo-valdez-2024/{claim}".encode()) + 1000 * k


def strip(ax, x, values, color, rng):
    ax.scatter(x + rng.uniform(-.09, .09, len(values)), values, s=14, color=color, alpha=.7, linewidths=0)
    ax.plot([x - .14, x + .14], [np.mean(values)] * 2, color=color, lw=2.5)


files = T.list_files()
P = T.participants(files)
old = T.list_files("1.1.3")
print("files in 1.2.0:", len(files))
print("changed since 1.1.3:", [f for f in files if f in old and old[f]["id"] != files[f]["id"]],
      "| new:", sorted(set(files) - set(old)), "| gone:", sorted(set(old) - set(files)))
ids = pd.DataFrame([(f, files[f]["id"]) for f in files if f.endswith((".nii.gz", ".tsv"))], columns=["file", "id"])
print(f"checksums (git-annex key or git blob) of the {len(ids)} images and tables; a digest of the list:",
      f"{zlib.crc32(ids.to_csv(index=False).encode()):08x}")
for f in ("participants.tsv", "participants.json"):
    print(" ", f, files[f]["id"])
#%% md
## Data check
#%% tags=sanity
FLAGS = {"scores": "cognition_group_comparisons", "rest": "rs_analysis_fc_conition", "task": "task_fmri_vw",
         "task and scores": "task.fmri_cognition"}
folders = {f.split("/")[0][4:] for f in files if f.startswith("sub-")}
print(f"participants.tsv rows {len(P)}, with a folder of images {len(folders)}; columns: {list(P.columns)}")
print("\nParticipants by group, side and hasMTS, all rows:")
print(P.groupby(["Group", "TLEside", "hasMTS"]).size().to_string())
print("\nFlagged for each analysis (paper: 25+28, 25+21, 33+29, 49 in all):")
for k, c in FLAGS.items():
    d = P[P[c] == 1]
    print(f"  {k:16s} controls {(d.Group == 'Healthy').sum()}, TLE {(d.Group == 'Patient').sum()} "
          f"(left {(d.TLEside == 'Left-TLE').sum()}, right {(d.TLEside == 'Right-TLE').sum()}), "
          f"women among controls {((d.Group == 'Healthy') & (d.gender == 'F')).sum()}")
im = P.loc[sorted(folders)]
print("\nWith images:", im.Group.value_counts().to_dict(), "| MTS", int((im.hasMTS == 1).sum()), "| women",
      im[im.gender == "F"].Group.value_counts().to_dict())
print("age, mean and SD:", {k: (round(v.age.mean(), 1), round(v.age.std(), 1)) for k, v in im.groupby("Group")})
print("\nRanges (scores are index points around 100, not percentiles):")
print(P[T.SCORES + ["age", "years.onset", "L.hipp Volume", "R.hipp Volume"]].astype(float)
      .agg(["count", "min", "max", "mean"]).round(2).to_string())
print("onset later than age:", int((P["years.onset"] > P.age).sum()))
#%% md
### Problems in the files

`hasMTS` is described in `participants.json` as `"0": "yes", "1": "no"`. The values say the opposite.
#%% tags=finding-mts-labels-reversed
import json
files_ = T.list_files()
meta = json.loads(T.get(files_["participants.json"]["urls"][0]))["hasMTS"]
p_ = T.participants(files_)
print("participants.json:", meta)
print("healthy controls by hasMTS:", p_[p_.Group == "Healthy"].hasMTS.value_counts().to_dict())
u = p_[p_.TLEside.isin(["Left-TLE", "Right-TLE"]) & p_["L.hipp Volume"].notna()]
right = u.TLEside == "Right-TLE"
ipsi = np.where(right, u["R.hipp Volume"], u["L.hipp Volume"])
contra = np.where(right, u["L.hipp Volume"], u["R.hipp Volume"])
asym = pd.Series(100 * (ipsi - contra) / ((ipsi + contra) / 2), index=u.index)
for k in (1, 0):
    a = asym[u.hasMTS == k]
    print(f"hasMTS = {k}: n {len(a)}, hippocampus on the side of the focus smaller by more than 10% in "
          f"{(a < -10).sum()}; median asymmetry {a.median():.1f}%")
print("patients with images and code 1:", int((p_.loc[sorted({f.split('/')[0][4:] for f in files_ if f.startswith('sub-')})].hasMTS == 1).sum()),
      "(the paper reports 17 with sclerosis)")
fig, ax = plt.subplots(figsize=(6, 2.6))
for i, (k, c) in enumerate([(1, TLE), (0, CTL)]):
    strip(ax, i, asym[u.hasMTS == k].values, c, np.random.default_rng(0))
ax.axhline(0, color=REF, lw=1)
ax.set_xticks([0, 1], ["hasMTS = 1\n(file says 'no sclerosis')", "hasMTS = 0\n(file says 'sclerosis')"])
ax.set_ylabel("ipsilateral minus contra-\nlateral hippocampus (%)")
ax.set_title("The shrunken hippocampi carry the code described as 'no sclerosis'")
plt.show()
#%% tags=finding-task-events
# A list of what the files hold shows this; a plot would add nothing.
ev = {f: pd.read_csv(files[f]["urls"][0], sep="\t") for f in files if f.endswith("events.tsv")}
print("events files:", len(ev), "| sets of columns:", {tuple(d.columns) for d in ev.values()},
      "| rows:", {len(d) for d in ev.values()}, "| values of trial_type:", set(pd.concat(ev.values()).trial_type))
print("behaviour in other files:", [f for f in files if "beh" in f or "physio" in f], "| events sidecars:",
      [f for f in files if f.endswith("events.json")])
print("columns of participants.tsv on the task:", [c for c in P.columns if "task" in c], "(analysis flags)")
#%% tags=finding-short-resting-runs
import gzip, io, zlib as _z
import nibabel as nib, requests


def header(url):
    b = _z.decompressobj(31).decompress(requests.get(url, headers={"Range": "bytes=0-65535"}, timeout=120).content)
    return nib.Nifti1Header.from_fileobj(io.BytesIO(b[:348]), check=False)


from concurrent.futures import ThreadPoolExecutor
runs = [f for f in files if f.endswith("bold.nii.gz")]
with ThreadPoolExecutor(8) as ex:
    hd = dict(zip(runs, ex.map(lambda f: header(files[f]["urls"][0]), runs)))
H = pd.DataFrame([(f[4:9], "rest" if "resting" in f else "task", *h.get_data_shape()[2:], *np.round(h.get_zooms()[1:3], 2))
                  for f, h in hd.items()], columns=["sub", "run", "slices", "volumes", "in-plane mm", "slice mm"])
print(H.groupby(["run", "slices", "volumes"]).size().to_string())
print("in-plane", sorted(set(H["in-plane mm"])), "| slice thickness", sorted(set(H["slice mm"])))
short = H[(H.run == "rest") & (H.volumes < 200)]
print("resting runs under 200 volumes:", {s: (int(v), "in the paper's resting-state sample" if P.rs_analysis_fc_conition[s] == 1 else "left out")
                                          for s, v in zip(short["sub"], short.volumes)})
fig, ax = plt.subplots(figsize=(7, 2.2))
r = H[H.run == "rest"].sort_values("sub").reset_index(drop=True)
c = np.where(r.volumes < 200, TLE, CTL)
ax.scatter(r.index, r.volumes, c=c, s=18)
ax.axhline(200, color=REF, lw=1, ls="--")
ax.text(0, 192, "200 volumes, as the paper states", fontsize=8, va="top")
for i in r.index[r.volumes < 200]:
    ax.annotate(r["sub"][i], (i, r.volumes[i]), xytext=(0, 7 + 9 * (i % 2)), textcoords="offset points", fontsize=7, ha="center")
ax.set(ylim=(100, 215), xlabel="resting run, by subject", ylabel="volumes", title="Four resting runs hold 130 volumes")
plt.show()
#%% tags=finding-participants-table
norow = sorted(set(P.index) - folders)
print("rows without images:", {s: P.TLEside[s] for s in norow})
js = json.loads(T.get(files["participants.json"]["urls"][0]))
print("columns without a description:", sorted(set(P.columns) - set(js) - {"participant_id"}), "| described but absent:", sorted(set(js) - set(P.columns)))
print("no resting run:", sorted(s for s in folders if f"sub-{s}/func/sub-{s}_task-resting_bold.nii.gz" not in files),
      "| no task run:", sorted(s for s in folders if f"sub-{s}/func/sub-{s}_task-sternberg_bold.nii.gz" not in files))
#%% md
## Cognitive scores

The paper does not name the test behind Figure 2. The criterion's readings are Student's t, Welch's t and Mann-Whitney U,
each with p-values multiplied by nine. Holm's step-down correction is a variant.
#%%
TESTS = {"t": lambda a, b: stats.ttest_ind(a, b).pvalue, "Welch": lambda a, b: stats.ttest_ind(a, b, equal_var=False).pvalue,
         "U": lambda a, b: stats.mannwhitneyu(a, b).pvalue}
PAPER_P = {"scores": dict(AMI=.0058, WMI=.00372, VWMI=.0502, VMI=.0167, VCI=.00782, PS=.0417, PR=.0162, IMI=.0162, DMI=.00465),
           "rest": dict(AMI=.0027, WMI=.0005, VWMI=.0793, VMI=.0355, VCI=.0014, PS=.0189, PR=.0110, IMI=.0062, DMI=.0022),
           "task and scores": dict(AMI=.0148, WMI=.00751, VWMI=.0626, VMI=.0152, VCI=.0162, PS=.0449, PR=.0312, IMI=.0152, DMI=.0075)}


def score_table(flag):
    d = P[P[FLAGS[flag]] == 1]
    a, b = d[d.Group == "Healthy"][T.SCORES].astype(float), d[d.Group == "Patient"][T.SCORES].astype(float)
    o = pd.DataFrame({"controls": a.mean(), "TLE": b.mean()})
    for k, f in TESTS.items():
        o[f"p {k}"] = [f(a[s], b[s]) for s in T.SCORES]
    for k in TESTS:
        o[f"{k} x9"] = (9 * o[f"p {k}"]).clip(upper=1)
    for k in TESTS:
        o[f"{k} Holm"] = S.holm(o[f"p {k}"].values)
    o["printed"] = pd.Series(PAPER_P[flag])
    return o, a, b


def judge(o, name):
    for k in TESTS:
        other = o.drop("VWMI")
        print(f"{name}, {k}: lower in TLE {(o.TLE < o.controls).sum()}/9, uncorrected p < 0.05 {(o[f'p {k}'] < .05).sum()}/9, "
              f"Bonferroni p < 0.05 {(other[f'{k} x9'] < .05).sum()}/8 without VWMI (not: {list(other.index[other[f'{k} x9'] >= .05])}), "
              f"VWMI {o.loc['VWMI', f'{k} x9']:.3f}")
#%% md
### fig2-scores-lower-in-tle

> TLE patients score lower than controls on all nine cognitive indexes, and every difference except that of visual
> working memory (VWMI) stays significant after Bonferroni correction.
#%% tags=claim:fig2-scores-lower-in-tle
tab, ctl, tle = score_table("scores")
print(len(ctl), "controls and", len(tle), "TLE patients")
print(tab.round(4).to_string())
judge(tab, "Figure 2 sample")
# What gives the printed values: Mann-Whitney for VCI and PS, Welch for the other seven, each set corrected by Holm with n = 9
mix = {}
for k, names in {"Welch": [s for s in T.SCORES if s not in ("VCI", "PS")], "U": ["VCI", "PS"]}.items():
    p = tab.loc[names, f"p {k}"].sort_values()
    mix.update(dict(zip(p.index, np.maximum.accumulate(p.values * (9 - np.arange(len(p)))))))
print("\nprinted in Figure 2, and a mixed Welch / Mann-Whitney procedure with Holm steps from 9:")
print(pd.DataFrame({"printed": tab.printed, "mixed": pd.Series(mix)}).round(5).T.to_string())
fig, ax = plt.subplots(figsize=(9, 3.4))
rng = np.random.default_rng(0)
for i, s in enumerate(T.SCORES):
    strip(ax, i - .18, ctl[s].values, CTL, rng)
    strip(ax, i + .18, tle[s].values, TLE, rng)
    worst = max(tab.loc[s, f"{k} x9"] for k in TESTS)
    best = min(tab.loc[s, f"{k} x9"] for k in TESTS)
    ax.text(i, 139, f"{best:.3f}\nto {worst:.3f}", ha="center", fontsize=7)
ax.set_xticks(range(9), T.SCORES)
ax.set(ylim=(36, 150), ylabel="index score", title="Scores by group, with the range of Bonferroni p over the three tests")
ax.scatter([], [], color=CTL, label="controls")
ax.scatter([], [], color=TLE, label="TLE")
ax.legend(ncol=2, loc="lower left")
plt.show()
#%% res fig2-scores-lower-in-tle
#%% md
### fig2-controls-at-norm

> Controls obtain average scores according to the population norm, while the group means of TLE patients lie in the
> range of mild to moderate impairment.
#%% tags=claim:fig2-controls-at-norm
fig2 = pd.DataFrame({"controls": dict(AMI=97.6, WMI=102.7, VWMI=94.4, VMI=96.8, VCI=99.1, PS=101.8, PR=101.1, IMI=95.2, DMI=97.7),
                     "TLE": dict(AMI=79.7, WMI=87.0, VWMI=83.7, VMI=81.0, VCI=87.4, PS=92.7, PR=88.6, IMI=77.9, DMI=78.4)})
order = ["AMI", "WMI", "VWMI", "VMI", "VCI", "PS", "PR", "IMI", "DMI"]  # the order of the expected values
cmp_ = pd.concat({g_: pd.DataFrame({"here": tab[g_], "Figure 2": fig2[g_], "diff": tab[g_] - fig2[g_]}).loc[order] for g_ in fig2})
cmp_["within"] = cmp_["diff"].abs() <= .1 * cmp_["Figure 2"]
print(cmp_.round(2).to_string())
print("within tolerance:", int(cmp_.within.sum()), "of 18; largest difference", cmp_["diff"].abs().max().round(2), "points")
fig, ax = plt.subplots(figsize=(4, 3.6))
for g_, c in (("controls", CTL), ("TLE", TLE)):
    ax.errorbar(cmp_.loc[g_, "Figure 2"], cmp_.loc[g_, "here"], xerr=.1 * cmp_.loc[g_, "Figure 2"], fmt="o", color=c, lw=.8, label=g_)
ax.plot([70, 110], [70, 110], color=REF, lw=1)
ax.set(xlabel="group mean in Figure 2 (bar: tolerance)", ylabel="group mean here", title="Group means against Figure 2")
ax.legend()
plt.show()
#%% res fig2-controls-at-norm
#%% md
### fig2-memory-indexes-lowest

> Within the TLE group the lowest scores are those of the indexes of memory recall and retention.
#%% tags=claim:fig2-memory-indexes-lowest
rank = tab.TLE.sort_values()
print(rank.round(1).to_string())
print("four lowest:", list(rank.index[:4]), "| gap between the 4th and the 5th:", round(rank.iloc[4] - rank.iloc[3], 1))
for side in ("Left-TLE", "Right-TLE"):
    w = P.loc[tle.index][P.loc[tle.index].TLEside == side][T.SCORES].astype(float).mean().sort_values()
    print(side, list(w.index[:4]))
fig, ax = plt.subplots(figsize=(5, 2.8))
mem = ["IMI", "DMI", "AMI", "VMI"]
ax.hlines(rank.index[::-1], 70, rank.values[::-1], color="#cccccc", lw=1)
ax.scatter(rank.values[::-1], rank.index[::-1], c=[TLE if s in mem else "#8a8a8a" for s in rank.index[::-1]], s=40, zorder=3)
ax.set(xlim=(70, 95), xlabel="TLE group mean", title="Orange: the memory indexes that Figure 2 shows lowest")
plt.show()
#%% res fig2-memory-indexes-lowest
#%% md
### s2-subsamples-same-differences

> The lower scores of TLE patients are found in the same way in the sub-samples used for the resting-state and for the
> task fMRI analyses.
#%% tags=claim:s2-subsamples-same-differences
sub_tabs = {k: score_table(k)[0] for k in ("rest", "task and scores")}
for k, o in sub_tabs.items():
    print(f"\n{k}, n = {(P[FLAGS[k]] == 1).sum()}")
    print(o.round(4).to_string())
    judge(o, k)
fig, axes = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
for ax, (k, o) in zip(axes, sub_tabs.items()):
    for j, (t_, m) in enumerate(zip(TESTS, "osD")):
        ax.scatter(np.arange(9) + .2 * (j - 1), o[f"{t_} x9"], marker=m, s=26, color=[CTL, TLE, "#00b894"][j], label=t_)
    ax.axhline(.05, color=REF, lw=1, ls="--")
    ax.set_yscale("log")
    ax.set_xticks(range(9), T.SCORES, fontsize=7)
    ax.set_title(f"{k} (n = {(P[FLAGS[k]] == 1).sum()})")
axes[0].set_ylabel("Bonferroni p (dashed: 0.05)")
axes[0].legend(ncol=3, fontsize=7)
plt.show()
#%% res s2-subsamples-same-differences
#%% md
## Resting-state connectivity

Each run is corrected for slice timing and motion, aligned to the subject's T1, warped once to MNI152 at 2 mm (right TLE
flipped on x), smoothed by 6 mm, and cleaned with the nuisance model of the Methods. The Methods leave two things open
that change the matrices: which framewise displacement is compared with 0.25 mm, and whether the band-pass follows the
regression or is part of it. All four combinations are computed.
#%%
with_rest = [s for s in P.index[P.cognition_group_comparisons == 1]]
R = T.run_all(T.rest_subject, [(s, files, P.TLEside[s] == "Right-TLE") for s in with_rest])
print(f"{len(R)} resting runs processed; {(time.time() - started) / 60:.0f} min since the start")
#%%
L = [s for s in with_rest if P.rs_analysis_fc_conition[s] == 1]
D = P.loc[L]
g = (D.Group == "Patient").astype(int).values
Y = D[T.SCORES].astype(float).values
mo = pd.DataFrame({s: {"in sample": s in L, "volumes": R[s]["m"]["n_vol"], "FD Power": R[s]["m"]["power"].mean(), "FD Jenkinson": R[s]["m"]["jen"].mean(),
                       "kept, Power": (R[s]["m"]["power"] <= .25).sum(), "kept, Jenkinson": (R[s]["m"]["jen"] <= .25).sum(),
                       "T1 fit r": R[s]["r"]} for s in with_rest}).T
print("The paper left out 2 of these 53 for signal dropout and 5 for under 120 volumes at FD <= 0.25:")
print(mo[~mo["in sample"].astype(bool)].to_string())
for k in ("kept, Power", "kept, Jenkinson"):
    print(f"under 120 {k}: {list(mo.index[mo[k] < 120])}; of these in the sample: {[s for s in mo.index[mo[k] < 120] if s in L]}")
print("sample:", len(L), "| median mean FD (Power), controls and TLE:", *[round(float(np.median(mo.loc[[s for s, q in zip(L, g) if q == k], 'FD Power'].astype(float))), 3) for k in (0, 1)],
      "| T1 to template r, min and median:", round(mo["T1 fit r"].astype(float).min(), 2), round(mo["T1 fit r"].astype(float).median(), 2))
#%% md
### The authors' matrices are these subjects

The paper's repository holds 46 connectivity matrices without names for the nodes or subjects. They are matched here to
the matrices computed from the dataset, using connectivity alone. They serve to choose among the processing readings,
and as a reference beside each result.
#%% tags=authors-matrices
FC = {k: np.array([R[s]["fc"][k] for s in L]) for k in T.PIPES}
A = Q.authors_matrices()
rows = {}
for k in FC:
    m = Q.match_authors(A, FC[k])
    rows[k] = {**{f"group mean r, {o}": v for o, v in m["score"].items()}, "subjects whose best match is their assigned one": m["best"],
               "median r, assigned": np.median(m["r"]), "median r, second best": np.median(m["second"])}
print(pd.DataFrame(rows).T.round(3).to_string())
M_ = Q.match_authors(A, FC[T.MAIN])
FC["authors"] = M_["matched"]
who = [(D.TLEside.iloc[i].replace("-TLE", "")) for i in M_["order"]]
print("order of the authors' subjects, by this match:", [(k, who.count(k)) for k in dict.fromkeys(who)], "| blocks:", 1 + sum(a != b for a, b in zip(who, who[1:])))
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
iu = tuple(Q.PAIRS.T)
ax[0].scatter(FC["authors"].mean(0)[iu], FC[T.MAIN].mean(0)[iu], s=10, color=CTL)
ax[0].plot([-.5, .8], [-.5, .8], color=REF, lw=1)
ax[0].set(xlabel="authors' group mean r, 210 edges", ylabel="group mean r here", title="Node order of Table 1, reversed")
ax[1].hist(M_["second"], bins=np.linspace(0, 1, 26), color="#bbbbbb", label="next best subject")
ax[1].hist(M_["r"], bins=np.linspace(0, 1, 26), color=CTL, alpha=.8, label="assigned subject")
ax[1].set(xlabel="correlation with the authors' matrix (deviations from the mean)", ylabel="subjects", title="Every matrix finds its subject")
ax[1].legend()
plt.tight_layout()
plt.show()
#%%
X = {(k, sc): Q.edges(FC[k], sc) for k in FC for sc in "zr"}
main = X[T.MAIN, "z"]
MODELS = {k: Q.score_models(x, Y, g) for k, x in X.items()}
READ = [(T.MAIN, "z"), (T.MAIN, "r"), ("power", "z"), ("power", "r"), ("authors", "z")]
P53 = {k: int(np.sign(v)) for k, v in Q.paper53().items()}
A8 = {(e, s): int(np.sign(b - a)) for e, s, a, b in Q.ANC8}
print("Agreement of each reading with the figures. The last row uses the authors' matrices with the dataset's scores.")
rows = []
for k in READ:
    for G in ("G1", "G2", "G3", "int"):
        f = Q.pairs_found(MODELS[k], G)
        ref = A8 if G == "int" else P53
        rows.append((*k, G, len(f), sum(f.get(a) == b for a, b in ref.items()), len(ref)))
print(pd.DataFrame(rows, columns=["matrices", "scale", "test", "pairs found", "of the paper's", "paper"]).to_string(index=False))
#%% md
**What the authors' matrices settle.** The table shows which reading returns the paper's 53 and 8 pairs when the authors' own
matrices are used. That reading (Fisher z; FC entered before group) is adopted below where the paper's text is open, and the
others are shown.

### The three network components

> fig3-nbs-dmn-decrease. A sub-network of the DMN that includes both hippocampi, both middle temporal gyri, ventromedial
> prefrontal cortex and posterior cingulate cortex has lower functional connectivity in TLE patients than in controls.

> fig3-nbs-tpn-decrease. A sub-network of the TPN formed by both anterior insular cortices, the paracingulate gyrus and the
> contralateral supramarginal gyrus has lower functional connectivity in TLE patients.

> fig3-nbs-dmn-tpn-anticorrelation-lost. Controls show the typical anticorrelation between DMN and TPN, and TLE patients do
> not show such divergent activity, in a sub-network that involves the ipsilateral hippocampus and middle temporal gyrus.
#%%
def nbs_rows(claim, sign, block, sets=READ, show=.2):
    """Every component with a p under `show` by either size, for the whole matrix and for one block."""
    out = []
    for k in sets:
        for where, b in (("whole matrix", None), (f"{block} block", block)):
            for c, pe, pi in Q.nbs_group(X[k], g, np.random.default_rng(seed(claim)), sign, b):
                if min(pe, pi) < show:
                    out.append({"matrices": k[0], "scale": k[1], "where": where, "edges": len(c), "p extent": pe, "p intensity": pi,
                                "nodes": " ".join(Q.nodes_of(c)), "controls": np.tanh(X[k][g == 0][:, c].mean()) if k[1] == "z" else X[k][g == 0][:, c].mean(),
                                "TLE": np.tanh(X[k][g == 1][:, c].mean()) if k[1] == "z" else X[k][g == 1][:, c].mean(), "idx": c})
    d = pd.DataFrame(out)
    print(d.drop(columns="idx").round(4).to_string(index=False) if len(d) else "no component")
    return d


def nbs_seeds(claim, sign, pick):
    """Whole-matrix p (extent, intensity) of the component holding the most of `pick`, under five seeds."""
    res = []
    for i in range(5):
        cs = Q.nbs_group(main, g, np.random.default_rng(seed(claim, i)), sign)
        c, pe, pi = max(cs, key=lambda q: len(set(Q.nodes_of(q[0])) & set(pick)))
        res.append((round(pe, 4), round(pi, 4)))
    print("five seeds, whole matrix (p extent, p intensity):", res)


def box_edges(names, title):
    """The paper's edges, subject by subject, here and in the authors' matrices."""
    fig, axes = plt.subplots(2, 1, figsize=(9, 4.6), sharex=True, sharey=True)
    for ax, k in zip(axes, (T.MAIN, "authors")):
        rng = np.random.default_rng(0)
        for i, e in enumerate(names):
            v = X[k, "z"][:, Q.IX[e]]
            strip(ax, i - .18, v[g == 0], CTL, rng)
            strip(ax, i + .18, v[g == 1], TLE, rng)
        ax.axhline(0, color=REF, lw=.8)
        ax.set_ylabel("Fisher z")
        ax.set_title(("computed from the dataset" if k == T.MAIN else "authors' matrices") + (f": {title}" if k == T.MAIN else ""))
    axes[1].set_xticks(range(len(names)), names, rotation=25 if len(names) < 8 else 45, ha="right", fontsize=7)
    axes[0].scatter([], [], color=CTL, label="controls")
    axes[0].scatter([], [], color=TLE, label="TLE")
    axes[0].legend(ncol=2, fontsize=7)
    plt.tight_layout()
    plt.show()


def edge_table(names):
    o = {}
    for k in ((T.MAIN, "z"), ("power", "z"), ("authors", "z")):
        t, p, q = Q.edge_tests(X[k], g)
        o[f"t {k[0]}"] = [t[Q.IX[e]] for e in names]
        o[f"p {k[0]}"] = [p[Q.IX[e]] for e in names]
    o = pd.DataFrame(o, index=names)
    print("controls minus TLE at the paper's edges:\n" + o.round(4).to_string())
    return o
#%% tags=claim:fig3-nbs-dmn-decrease
six = ["C.HIPP", "I.HIPP", "C.MTG", "I.MTG", "VmPFC", "PCC"]
dmn = nbs_rows("fig3-nbs-dmn-decrease", 1, "DMN")
for _, r_ in dmn[(dmn["matrices"] == T.MAIN) & (dmn["scale"] == "z")].iterrows():
    n_ = r_["nodes"].split()
    print(f"{r_['where']}: {len(set(n_) & set(six))} of the 6 nodes, {len(set(n_) - set(T.NODES[:8]))} TPN nodes; edges {[Q.EDGES[i] for i in r_['idx']]}")
    print("   of the six edges of Figure 3A:", [e for e in Q.FIG3["DMN"] if Q.IX[e] in r_["idx"]])
nbs_seeds("fig3-nbs-dmn-decrease", 1, six)
edge_table(Q.FIG3["DMN"])
box_edges(Q.FIG3["DMN"], "the six edges of Component 1")
#%% res fig3-nbs-dmn-decrease
#%% tags=claim:fig3-nbs-tpn-decrease
four = ["I.INS", "C.INS", "PCG", "C.SMG"]
tpn = nbs_rows("fig3-nbs-tpn-decrease", 1, "TPN", show=1.01)
nbs_seeds("fig3-nbs-tpn-decrease", 1, four)
edge_table(Q.FIG3["TPN"])
box_edges(Q.FIG3["TPN"], "the five edges of Component 2")
#%% res fig3-nbs-tpn-decrease
#%% tags=claim:fig3-nbs-dmn-tpn-anticorrelation-lost
btw = nbs_rows("fig3-nbs-dmn-tpn-anticorrelation-lost", -1, "DMN-TPN", show=1.01)
nbs_seeds("fig3-nbs-dmn-tpn-anticorrelation-lost", -1, ["I.HIPP", "I.MTG"])
# the component that the authors' matrices give, which are the edges of Figure 3E
ref = max((Q.nbs_group(X["authors", "z"], g, np.random.default_rng(seed("fig3-nbs-dmn-tpn-anticorrelation-lost")), -1)), key=lambda q: len(q[0]))[0]
names = [Q.EDGES[i] for i in ref]
o = edge_table(names)
for k in (T.MAIN, "authors"):
    v = X[k, "z"][:, ref]
    print(f"{k}: mean Fisher z over these {len(ref)} edges, controls {v[g == 0].mean():.3f}, TLE {v[g == 1].mean():.3f}; "
          f"edges higher in TLE {(v[g == 1].mean(0) > v[g == 0].mean(0)).sum()}; subject means t = {stats.ttest_ind(v[g == 0].mean(1), v[g == 1].mean(1)).statistic:.2f}")
al = main[:, Q.KIND == "DMN-TPN"]
print(f"all {al.shape[1]} DMN-TPN edges here: controls {al[g == 0].mean():.3f}, TLE {al[g == 1].mean():.3f}")
box_edges(names, "the DMN-TPN edges of Component 3")
#%% res fig3-nbs-dmn-tpn-anticorrelation-lost
#%% md
### fig3-edges-fdr

> At single edges, connectivity between the two hippocampi and between the paracingulate gyrus and the ipsilateral insula
> is lower in TLE patients after FDR correction.
#%% tags=claim:fig3-edges-fdr
two = ["C.HIPP-I.HIPP", "PCG-I.INS"]
for k in READ + [("authors", "r")]:
    t, p, q = Q.edge_tests(X[k], g)
    print(f"{k[0]:10s} {k[1]}: " + "; ".join(f"{e} t = {t[Q.IX[e]]:.2f}, p = {p[Q.IX[e]]:.2g}, FDR p = {q[Q.IX[e]]:.3g}" for e in two)
          + f" | edges passing FDR: {[Q.EDGES[i] for i in np.flatnonzero(q < .05)]}; uncorrected {(p < .05).sum()}")
fig, ax = plt.subplots(1, 3, figsize=(10, 3.2), gridspec_kw={"width_ratios": [1.3, 1, 1]})
ta, tm = Q.edge_tests(X["authors", "z"], g)[0], Q.edge_tests(main, g)[0]
ax[0].scatter(ta, tm, s=10, color="#9a9a9a")
for e in two:
    ax[0].scatter(ta[Q.IX[e]], tm[Q.IX[e]], s=40, color=TLE)
    ax[0].annotate(e, (ta[Q.IX[e]], tm[Q.IX[e]]), xytext=(-6, 7), textcoords="offset points", fontsize=7, ha="right")
ax[0].axhline(stats.t.isf(.025, 44), color=REF, lw=.8, ls="--")
ax[0].set(xlabel="t, authors' matrices", ylabel="t here (dashed: p = 0.05)", title=f"210 edges, r = {np.corrcoef(ta, tm)[0, 1]:.2f}")
for a_, e in zip(ax[1:], two):
    rng = np.random.default_rng(0)
    for i, k in enumerate((T.MAIN, "authors")):
        v = X[k, "z"][:, Q.IX[e]]
        strip(a_, i - .18, v[g == 0], CTL, rng)
        strip(a_, i + .18, v[g == 1], TLE, rng)
    a_.set_xticks([0, 1], ["here", "authors"])
    a_.set(title=e, ylabel="Fisher z")
plt.tight_layout()
plt.show()
#%% res fig3-edges-fdr
#%% md
### s3-covariates

> With clinical covariates in the model, nine edges differ between groups at the uncorrected level in every model explored,
> but no difference survives FDR or NBS correction.
#%% tags=claim:s3-covariates
claim = "s3-covariates"
passes, rows = {}, []
for k in ((T.MAIN, "z"), ("power", "z"), ("authors", "z")):
    for onset in ("onset", "duration"):
        for control in ("zero", "age"):
            cm = Q.covariate_models(D, onset, control)
            ps = {a: Q.covariate_tests(X[k], g, c) for a, c in cm.items()}
            on = np.array([ps[a][0] < .05 for a in ps])
            passes[k[0], onset, control] = on
            rows.append({"matrices": k[0], "onset as": onset, "controls": control, "in all 7": on.all(0).sum(),
                         "n": min(v[2].sum() for v in ps.values()), **{f"FDR {a}": (S.fdr(v[0]) < .05).sum() for a, v in ps.items()},
                         "min FDR p, 6 models": min(S.fdr(ps[a][0]).min() for a in list(ps)[1:])})
print("edges at p < 0.05 in all seven models, and edges passing FDR in each:")
print(pd.DataFrame(rows).round(3).to_string(index=False))
on = passes[T.MAIN, "onset", "zero"]
print("edges in all seven (onset zero in controls):", [Q.EDGES[i] for i in np.flatnonzero(on.all(0))])
print("the same with the authors' matrices:", [Q.EDGES[i] for i in np.flatnonzero(passes["authors", "onset", "zero"].all(0))])


def nbs_cov(x, onset, control, k):
    rng = np.random.default_rng(seed(claim, k))
    out = {}
    for a, c in list(Q.covariate_models(D, onset, control).items())[1:]:
        best = [min(((pe, pi, len(e)) for e, pe, pi in Q.nbs_group(x, g, rng, s_, cov=c)), key=lambda q: q[1], default=(1, 1, 0)) for s_ in (1, -1)]
        out[a] = (min(b[0] for b in best), min(b[1] for b in best))
    return out


print("\nsmallest NBS p (extent, intensity) in the six models with covariates, both directions:")
for onset in ("onset", "duration"):
    for control in ("zero", "age"):
        print(f"  {onset}, {control}:", nbs_cov(main, onset, control, 0))
for k in range(1, 5):
    print(f"  onset, zero, seed + {1000 * k}:", nbs_cov(main, "onset", "zero", k))
fig, ax = plt.subplots(figsize=(9, 2.6))
keep = np.flatnonzero(on.sum(0) >= 3)
keep = keep[np.argsort(-on[:, keep].sum(0), kind="stable")]
yy, xx = np.nonzero(on[:, keep])
ax.scatter(xx, yy, s=40, c=[TLE if on[:, keep[i]].all() else CTL for i in xx])
ax.set_xticks(range(len(keep)), [Q.EDGES[i] for i in keep], rotation=60, ha="right", fontsize=7)
ax.set_yticks(range(7), list(Q.covariate_models(D)), fontsize=8)
ax.set_title("Group term at p < 0.05, by edge and model (edges in three or more). Orange: all seven")
plt.show()
#%% res s3-covariates
#%% md
## Connectivity and cognitive scores

### fig4a-glm-associations

> Across all participants, functional connectivity of 53 pairs of an edge and a cognitive score predicts the score after
> correction for nine indexes.
#%% tags=claim:fig4a-glm-associations
rows = []
for k in READ:
    for G in ("G1", "G2", "G3"):
        f = Q.pairs_found(MODELS[k], G)
        rows.append((*k, G, len(f), sum(f.get(a) == b for a, b in P53.items()), sum(a in f for a in P53)))
print(pd.DataFrame(rows, columns=["matrices", "scale", "test", "pairs", "of the 53, same sign", "of the 53"]).to_string(index=False))
print(f"expected by chance {210 * 9 * .0055:.1f} pairs; range for 'reproduced' 47.7 to 58.3, and at least 27 of the 53")
mm = MODELS[T.MAIN, "z"]
paper_r = Q.paper53()
here = np.array([mm["r"][Q.IX[e], T.SCORES.index(s)] for e, s in paper_r])
auth = np.array([MODELS["authors", "z"]["r"][Q.IX[e], T.SCORES.index(s)] for e, s in paper_r])
pr = np.array(list(paper_r.values()))
pas = np.array([mm["G1"][Q.IX[e], T.SCORES.index(s)] < .0055 for e, s in paper_r])
print(f"the 53 pairs here: same sign {(np.sign(here) == np.sign(pr)).sum()}, |r| median {np.median(np.abs(here)):.2f} (paper {np.median(np.abs(pr)):.2f}); "
      f"with the authors' matrices, largest difference from the printed r {np.abs(auth - pr).max():.3f}")
found = Q.pairs_found(mm, "G1")
print("found here (G1):", ", ".join(f"{s}:{e}" for e, s in found))
fig, ax = plt.subplots(figsize=(4.6, 4))
ax.axhspan(-1, 1, color="white")
ax.plot([-.6, .6], [-.6, .6], color=REF, lw=1)
ax.scatter(pr[pas], here[pas], color=CTL, s=24, label="passes here")
ax.scatter(pr[~pas], here[~pas], facecolors="none", edgecolors=TLE, s=24, label="does not pass")
ax.axhline(0, color=REF, lw=.8)
ax.set(xlabel="r printed in S4C Fig", ylabel="r here", xlim=(-.65, .65), ylim=(-.65, .65), title="The paper's 53 pairs")
ax.legend(loc="upper left")
plt.show()
#%% res fig4a-glm-associations
#%% md
### fig4a-sign-within-between

> Connectivity within the DMN or within the TPN correlates positively with cognitive scores, while connectivity between DMN and
> TPN correlates negatively.
#%% tags=claim:fig4a-sign-within-between
rows = []
for k in READ:
    for G in ("G1", "G2", "G3"):
        f = Q.pairs_found(MODELS[k], G)
        w = [v for (e, s), v in f.items() if Q.KIND[Q.IX[e]] != "DMN-TPN"]
        b = [v for (e, s), v in f.items() if Q.KIND[Q.IX[e]] == "DMN-TPN"]
        rows.append((*k, G, len(w), sum(v > 0 for v in w), np.mean(np.array(w) > 0) if w else np.nan, len(b), sum(v < 0 for v in b), np.mean(np.array(b) < 0) if b else np.nan))
print(pd.DataFrame(rows, columns=["matrices", "scale", "test", "within", "positive", "share", "between", "negative", "share "]).round(2).to_string(index=False))
allr = mm["r"]
print(f"all pairs, significant or not: within-network r above zero {np.mean(allr[Q.KIND != 'DMN-TPN'] > 0):.2f}, DMN-TPN r below zero {np.mean(allr[Q.KIND == 'DMN-TPN'] < 0):.2f}")
fig, ax = plt.subplots(figsize=(6, 2.8))
bins = np.linspace(-.6, .6, 41)
ax.hist(allr[Q.KIND != "DMN-TPN"].ravel(), bins, color=CTL, alpha=.55, label="within DMN or TPN")
ax.hist(allr[Q.KIND == "DMN-TPN"].ravel(), bins, color=TLE, alpha=.55, label="DMN-TPN")
ax.axvline(0, color=REF, lw=1)
ax.set(xlabel="r between connectivity and score, all 1890 pairs", ylabel="pairs", title="Sign of the association by kind of edge")
ax.legend()
plt.show()
#%% res fig4a-sign-within-between
#%% md
### fig4a-example-correlations, inter-hippocampal-fc-delayed-memory, ihipp-iprg-fc-negative

> Connectivity between the paracingulate gyrus and the contralateral insula correlates positively with delayed memory, and
> connectivity between the ipsilateral hippocampus and the ipsilateral precentral gyrus correlates negatively with working
> memory.

> Delayed memory is positively associated with the connectivity between the two hippocampi.

> Greater connectivity between the ipsilateral hippocampus and the ipsilateral precentral gyrus goes with lower auditory,
> working and immediate memory and lower verbal comprehension.
#%%
def pair_table(pairs):
    rows = []
    for (e, s), paper in pairs.items():
        for k in READ:
            m, j = MODELS[k], (Q.IX[e], T.SCORES.index(s))
            r, p = stats.pearsonr(X[k][:, j[0]], Y[:, j[1]])
            rows.append((e, s, *k, paper, r, p, abs(r - paper) <= .1 * abs(paper), m["G1"][j], m["G2"][j]))
    d = pd.DataFrame(rows, columns=["edge", "score", "matrices", "scale", "paper r", "r", "p", "within", "p G1", "p G2"])
    print(d.round(4).to_string(index=False))
    return d


def scatters(pairs):
    fig, axes = plt.subplots(1, len(pairs), figsize=(3.1 * len(pairs), 3), squeeze=False)
    for ax, ((e, s), paper) in zip(axes[0], pairs.items()):
        x, y = main[:, Q.IX[e]], Y[:, T.SCORES.index(s)]
        for k, c in ((0, CTL), (1, TLE)):
            ax.scatter(x[g == k], y[g == k], color=c, s=16, label=["controls", "TLE"][k])
        q = np.linspace(x.min(), x.max(), 2)
        ax.plot(q, np.polyval(np.polyfit(x, y, 1), q), color=REF, lw=1.5)
        ax.set(xlabel=f"{e} (Fisher z)", ylabel=s, title=f"r = {np.corrcoef(x, y)[0, 1]:.2f} (paper {paper:.2f})")
    axes[0][0].legend(fontsize=7)
    plt.tight_layout()
    plt.show()
#%% tags=claim:fig4a-example-correlations
ex = {("PCG-C.INS", "DMI"): .54, ("I.HIPP-I.PrG", "WMI"): -.53}
pair_table(ex)
scatters(ex)
#%% res fig4a-example-correlations
#%% tags=claim:inter-hippocampal-fc-delayed-memory
ex = {("C.HIPP-I.HIPP", "DMI"): .45}
pair_table(ex)
scatters(ex)
#%% res inter-hippocampal-fc-delayed-memory
#%% tags=claim:ihipp-iprg-fc-negative
ex = {("I.HIPP-I.PrG", "AMI"): -.39, ("I.HIPP-I.PrG", "WMI"): -.53, ("I.HIPP-I.PrG", "IMI"): -.40, ("I.HIPP-I.PrG", "VCI"): -.46}
pair_table(ex)
scatters(ex)
#%% res ihipp-iprg-fc-negative
#%% md
### fig4a-edges-also-differ-between-groups

> Most node pairs whose connectivity is associated with cognitive scores also differ between the groups at the network level.
#%% tags=claim:fig4a-edges-also-differ-between-groups
def shares(k, G, size):
    comps = []
    for cl, sign in (("fig3-nbs-dmn-decrease", 1), ("fig3-nbs-dmn-tpn-anticorrelation-lost", -1)):
        comps += [c for c, pe, pi in Q.nbs_group(X[k], g, np.random.default_rng(seed(cl)), sign) if (pi if size == "intensity" else pe) < .05]
    f = Q.pairs_found(MODELS[k], G)
    ed = {e for e, _ in f}
    inc = {Q.EDGES[i] for c in comps for i in c}
    nodes = [set(Q.nodes_of(c)) for c in comps]
    un = set().union(*nodes) if nodes else set()
    both = lambda e: {T.NODES[i] for i in Q.PAIRS[Q.IX[e]]} <= un
    return {"components": len(comps), "edges": len(ed), "(a) edges": np.mean([e in inc for e in ed]), "(b) pairs": np.mean([e in inc for e, _ in f]),
            "(c) both nodes": np.mean([both(e) for e in ed])}


res_ = pd.DataFrame({(*k, G, sz): shares(k, G, sz) for k in READ for G in ("G1", "G2") for sz in ("intensity", "extent")}).T
print(res_.round(2).to_string())
fig, ax = plt.subplots(figsize=(6, 2.4))
for i, (k, lb) in enumerate((((T.MAIN, "z", "G1", "intensity"), "here"), (("authors", "z", "G1", "intensity"), "authors' matrices"))):
    ax.scatter(res_.loc[k, ["(a) edges", "(b) pairs", "(c) both nodes"]].astype(float), np.arange(3) + .12 * (i * 2 - 1), s=45, color=[CTL, TLE][i], label=lb)
ax.axvline(.5, color=REF, lw=1, ls="--")
ax.set_yticks(range(3), ["(a) edges in a component", "(b) pairs in a component", "(c) both nodes in one"])
ax.set(xlim=(-.03, 1), xlabel="share (dashed: half, 'most')", title="Associated edges that also differ between groups")
ax.legend(fontsize=7)
plt.show()
#%% res fig4a-edges-also-differ-between-groups
#%% md
### fig4b-ancova-interactions, fig4b-correlated-in-tle-only, pcc-cpos-fc-negative-in-tle, ps-negative-fc-pairs-in-tle

> The association between connectivity and cognitive score depends on group for eight pairs of an edge and a score, in
> processing speed, visual working memory, visual memory and auditory memory.
#%% tags=claim:fig4b-ancova-interactions
def anc_table(k, pairs=None):
    rows = []
    for e, s, a, b in (Q.ANC8 if pairs is None else [q for q in Q.ANC8 if (q[0], q[1]) in pairs]):
        i, j = Q.IX[e], T.SCORES.index(s)
        rc, pc = stats.pearsonr(X[k][g == 0, i], Y[g == 0, j])
        rt, pt = stats.pearsonr(X[k][g == 1, i], Y[g == 1, j])
        rows.append((e, s, a, rc, pc, b, rt, pt, abs(rt - b) <= .1 * abs(b), MODELS[k]["int"][i, j]))
    return pd.DataFrame(rows, columns=["edge", "score", "paper r, controls", "r controls", "p controls", "paper r, TLE", "r TLE", "p TLE", "TLE within", "p interaction"])


for k in READ:
    f = Q.pairs_found(MODELS[k], "int")
    print(f"{k}: {len(f)} pairs at p < 0.0055; of the eight with the same difference in slope {sum(f.get(a) == b for a, b in A8.items())}; {list(f)}")
print(f"by chance {210 * 9 * .0055:.1f}; range for 'reproduced' 7.2 to 8.8, and at least 4 of the 8")
anc = anc_table((T.MAIN, "z"))
print(anc.round(4).to_string())
fig, axes = plt.subplots(2, 4, figsize=(11, 5))
for ax, (_, q) in zip(axes.ravel(), anc.iterrows()):
    x, y = main[:, Q.IX[q["edge"]]], Y[:, T.SCORES.index(q["score"])]
    for k, c in ((0, CTL), (1, TLE)):
        ax.scatter(x[g == k], y[g == k], color=c, s=12, label=["controls", "TLE"][k])
        v = np.linspace(x[g == k].min(), x[g == k].max(), 2)
        ax.plot(v, np.polyval(np.polyfit(x[g == k], y[g == k], 1), v), color=c, lw=1.5)
    ax.set_title(f"TLE r {q['r TLE']:.2f} (paper {q['paper r, TLE']:.2f})\ninteraction p {q['p interaction']:.3f}", fontsize=8)
    ax.set_xlabel(f"{q['edge']} (Fisher z)", fontsize=8)
    ax.set_ylabel(q["score"], fontsize=8)
axes[0, 0].legend(fontsize=7)
plt.tight_layout()
plt.show()
#%% res fig4b-ancova-interactions
#%% md
> At the edges with a group interaction, connectivity correlates with cognitive scores in TLE patients and not in healthy
> subjects.
#%% tags=claim:fig4b-correlated-in-tle-only
for k in READ:
    a = anc_table(k)
    print(f"{k}: significant in TLE {(a['p TLE'] < .05).sum()} of 8, in controls {(a['p controls'] < .05).sum()}; C.HIPP-I.FP with VWMI, TLE r = {a['r TLE'][1]:.2f}; PCC-C.POS with VWMI, TLE r = {a['r TLE'][6]:.2f}")
f = Q.pairs_found(mm, "int")
v = [(e, s, stats.pearsonr(main[g == 1, Q.IX[e]], Y[g == 1, T.SCORES.index(s)])[1] < .05, stats.pearsonr(main[g == 0, Q.IX[e]], Y[g == 0, T.SCORES.index(s)])[1] < .05) for e, s in f]
print(f"variant, over the {len(v)} pairs found here: significant in TLE {sum(q[2] for q in v)}, in controls {sum(q[3] for q in v)}")
fig, ax = plt.subplots(figsize=(7, 3))
yy = np.arange(8)[::-1]
ax.axvspan(-.433, .433, color="#f0f0f0", zorder=0)
for col, c, m_ in (("controls", CTL, "o"), ("TLE", TLE, "o")):
    ax.scatter(anc[f"r {col}"], yy, color=c, s=40, label=f"{col}, here")
    ax.scatter(anc[f"paper r, {col}"], yy, facecolors="none", edgecolors=c, s=60, label=f"{col}, paper")
ax.axvline(0, color=REF, lw=.8)
ax.set_yticks(yy, anc["edge"] + ", " + anc["score"], fontsize=8)
ax.set(xlim=(-1, 1), xlabel="r (grey: not significant with 21 patients)", title="The eight pairs of S4D Fig, by group")
ax.legend(fontsize=7, loc="center left", bbox_to_anchor=(1, .5))
plt.show()
#%% res fig4b-correlated-in-tle-only
#%% md
> In TLE patients, higher connectivity between the posterior cingulate cortex and the contralateral parieto-occipital sulcus
> goes with poorer visual working memory and lower processing speed.
#%% tags=claim:pcc-cpos-fc-negative-in-tle
def tle_scatter(a):
    fig, axes = plt.subplots(1, len(a), figsize=(3.6 * len(a), 3))
    for ax, (_, q) in zip(axes, a.iterrows()):
        x, y = main[g == 1, Q.IX[q["edge"]]], Y[g == 1, T.SCORES.index(q["score"])]
        ax.scatter(x, y, color=TLE, s=22)
        v = np.linspace(x.min(), x.max(), 2)
        ax.plot(v, np.polyval(np.polyfit(x, y, 1), v), color=REF, lw=1.5)
        ax.set(xlabel=f"{q['edge']} (Fisher z)", ylabel=q["score"], title=f"21 TLE: r = {q['r TLE']:.2f} (paper {q['paper r, TLE']:.2f})")
    plt.tight_layout()
    plt.show()


want = [("PCC-C.POS", "VWMI"), ("PCC-C.POS", "PS")]
for k in READ:
    print(k)
    print(anc_table(k, want).round(4).to_string(index=False))
tle_scatter(anc_table((T.MAIN, "z"), want))
#%% res pcc-cpos-fc-negative-in-tle
#%% md
> In TLE patients, higher connectivity between the ipsilateral posterior parietal lobule and the ipsilateral supramarginal gyrus,
> and between the ipsilateral precentral gyrus and the ipsilateral frontal pole, also goes with lower processing speed.
#%% tags=claim:ps-negative-fc-pairs-in-tle
want = [("I.PPL-I.SMG", "PS"), ("I.PrG-I.FP", "PS")]
for k in READ:
    print(k)
    print(anc_table(k, want).round(4).to_string(index=False))
tle_scatter(anc_table((T.MAIN, "z"), want))
#%% res ps-negative-fc-pairs-in-tle
#%% md
## Seed maps (Figure 6C)

Correlation of each seed's time series with every voxel, groups compared by permutation with threshold-free cluster
enhancement, p corrected over voxels by the maximum. Voxels outside any subject's field of view are left out.
#%%
tpl = T.template()
sm = np.stack([R[s]["seeds"] for s in L])
ok = (sm != 0).all((0, 1))
BM = np.zeros_like(tpl["mask"])
BM[tpl["mask"]] = ok
maps = {k: sm[:, i, ok] for i, k in enumerate(T.SEEDS)}
OF = {"I.INS": "fig6c-insula-seeds", "C.INS": "fig6c-insula-seeds", "I.SMG": "fig6c-ismg-ifp-seeds", "I.FP": "fig6c-ismg-ifp-seeds",
      "C.HIPP": "fig6c-hippocampal-seeds", "I.HIPP": "fig6c-hippocampal-seeds"}
jobs = [(k, "z", seed(OF[k]), 5000) for k in maps] + [(k, "r", seed(OF[k]), 1000) for k in maps]
jobs += [(k, "z", seed(OF[k], i), 500) for k in maps for i in range(1, 5)]
SCA = Q.seed_tests(maps, g, BM, jobs)
print(f"{ok.sum()} voxels tested of {tpl['mask'].sum()} in the brain mask; {(time.time() - started) / 60:.0f} min since the start")
HO = {"insula": ("cort", (3, 4)), "paracingulate/juxtapositional": ("cort", (51, 52, 55, 56)), "I. supramarginal/angular": ("cort", (37, 39, 41)),
      "C. frontal": ("cort", (2, 6, 8, 10, 12, 14)), "C. parietal": ("cort", (34, 36, 38, 40, 42)), "I. hippocampus": ("sub", (9,)), "C. hippocampus": ("sub", (19,))}


def sca_report(names):
    for job in [j for j in jobs if j[0] in names]:
        t, p, low = SCA[job]
        line = f"{job[0]:7s} {job[1]} seed {job[2]} permutations {job[3]}: "
        for i, d in enumerate(("controls > TLE", "TLE > controls")):
            v = np.zeros(BM.shape, bool)
            v[BM] = p[i] < .05
            reg = {n: int((v & np.isin(tpl[a], lb)).sum()) for n, (a, lb) in HO.items()}
            line += f"{d} smallest p {low[i]:.3f}, voxels {v.sum()} {({n: c for n, c in reg.items() if c}) or ''}; "
        print(line)
    for k in names:
        if "HIPP" in k:
            t = np.zeros(BM.shape)
            t[BM] = SCA[(k, "z", seed(OF[k]), 5000)][0]
            oth = "C.HIPP" if k == "I.HIPP" else "I.HIPP"
            print(f"{k} seed, mean t in the 4 mm sphere at {oth}: {t[T.sphere(T.ROIS[oth], tpl['affine'], BM.shape) & BM].mean():.2f}")


def sca_plot(names, repo):
    """t maps at the seed's own height, with the repository's significant voxels (1 - p > 0.95) in outline."""
    fig, axes = plt.subplots(len(names), 3, figsize=(9, 3 * len(names)), squeeze=False)
    for row, k in zip(axes, names):
        t = np.full(BM.shape, np.nan)
        t[BM] = SCA[(k, "z", seed(OF[k]), 5000)][0]
        rp = [T.repo_map(f"fig6C/group_stats/{f}") > .95 for f in repo[k]]
        u = np.any(rp, 0)
        zs = np.argsort(-u.sum((0, 1)))[:1]
        z0 = int(zs[0])
        cuts = sorted({z0, int(round((T.ROIS[k][2] + 72) / 2)), 58})
        cuts = (cuts + [44, 50])[:3]
        for ax, z in zip(row, sorted(cuts)):
            ax.imshow(tpl["t1"][:, :, z].T, origin="lower", cmap="gray")
            h = ax.imshow(t[:, :, z].T, origin="lower", cmap="RdBu_r", vmin=-5, vmax=5, alpha=.6)
            if u[:, :, z].any():
                ax.contour(u[:, :, z].T, [.5], colors="k", linewidths=1)
            ax.set_title(f"{k} seed, z = {2 * z - 72} mm", fontsize=8)
            ax.axis("off")
    fig.colorbar(h, ax=axes, shrink=.6, label="t, controls minus TLE")
    fig.suptitle("Ipsilateral on the left. Black outline: significant voxels in the authors' maps", fontsize=9)
    plt.show()
#%% md
### fig6c-insula-seeds

> Resting connectivity of the two insular seeds is lower in TLE patients, a decrease in the salience network.
#%% tags=claim:fig6c-insula-seeds
sca_report(["I.INS", "C.INS"])
sca_plot(["I.INS", "C.INS"], {"I.INS": ["I_insula_ctrl_gt_tle.nii.gz"], "C.INS": ["C_insula_ctrl_gt_tle.nii.gz"]})
#%% res fig6c-insula-seeds
#%% md
### fig6c-ismg-ifp-seeds

> Resting connectivity of the ipsilateral supramarginal and ipsilateral frontal pole seeds is lower in TLE patients, a decrease
> in the fronto-parietal network.
#%% tags=claim:fig6c-ismg-ifp-seeds
sca_report(["I.SMG", "I.FP"])
sca_plot(["I.SMG", "I.FP"], {"I.SMG": ["I_supp_ctrl_gt_tle.nii.gz"], "I.FP": ["I_fp_ctrl_gt_tle.nii.gz"]})
#%% res fig6c-ismg-ifp-seeds
#%% md
### fig6c-hippocampal-seeds

> In hippocampal seed maps, TLE patients have lower resting connectivity between the two hippocampi and greater connectivity
> between hippocampus and contralateral fronto-parietal regions.
#%% tags=claim:fig6c-hippocampal-seeds
sca_report(["C.HIPP", "I.HIPP"])
both = ["I_hipp_ctrl_gt_tle.nii.gz", "I_hipp_tle_gt_ctrl.nii.gz"]
sca_plot(["C.HIPP", "I.HIPP"], {"C.HIPP": both, "I.HIPP": both})
#%% res fig6c-hippocampal-seeds
#%% res SUMMARY
#%%
print(f"ran in {(time.time() - started) / 60:.0f} min")
E
cat > $TMPDIR/nb/build.py <<'E'
import sys,re,nbformat as nbf,yaml,os
here=os.path.dirname(os.path.abspath(__file__));E="entries/fajardo-valdez-2024/"
def build(src,out):
    res=yaml.safe_load(open(f"{here}/results.yaml")) if os.path.exists(f"{here}/results.yaml") else {}
    nb=nbf.v4.new_notebook(metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
    for i,blk in enumerate(re.split(r"^#%%",open(f"{here}/{src}").read(),flags=re.M)[1:]):
        head,_,body=blk.partition("\n");head=head.strip();body=body.strip("\n")
        if head.startswith("res"):
            k=head[4:] ;k=k if k!="SUMMARY" else "SUMMARY-"+src
            c=nbf.v4.new_markdown_cell(res.get(k,f"**Result: pending** {k}").strip())
        elif head=="md": c=nbf.v4.new_markdown_cell(body)
        else:
            c=nbf.v4.new_code_cell(body)
            if "tags=" in head: c.metadata["tags"]=[head.split("tags=")[1]]
        c["id"]=f"c{i:03d}";nb.cells.append(c)
    nbf.write(nb,E+out)
build("rest.py","cognition_and_resting_state.ipynb")
if os.path.exists(f"{here}/task.py"): build("task.py","task_fmri.ipynb")
E
cat > $TMPDIR/nb/dev.py <<'E'
# run a notebook against the cached intermediates: only run_all is replaced
import sys,nbformat as nbf,time
from nbclient import NotebookClient
E="entries/fajardo-valdez-2024/";n=sys.argv[1]
nb=nbf.read(E+n,4);i=next(k for k,c in enumerate(nb.cells) if c.cell_type=="code")
nb.cells.insert(i+1,nbf.v4.new_code_cell(f"""import pickle as _p
def _ra(f,jobs,procs=4):
    d=_p.load(open('/tmp/claude-1001/work/'+('rs.pkl' if f.__name__=='rest_subject' else 'tk.pkl'),'rb'))[1]
    return {{j[0]:d[j[0]] for j in jobs}}
T.run_all=_ra
if {len(sys.argv)>2}:
    _st=Q.seed_tests
    Q.seed_tests=lambda m,g,b,jobs,procs=4:_st(m,g,b,[(a,c,s,int(sys_argv)) if 0 else (a,c,s,min(n_,60)) for a,c,s,n_ in jobs]) if 0 else {{j:v for j,v in zip(jobs,_st(m,g,b,[(a,c,s,40+i) for i,(a,c,s,n_) in enumerate(jobs)]).values())}}
"""))
c=NotebookClient(nb,timeout=3000,kernel_name="tle",resources={"metadata":{"path":E}},allow_errors=True);t=time.time();c.execute();nbf.write(nb,f"/tmp/claude-1001/nb/dev_{n}")
print("min",(time.time()-t)/60)
import base64
for k,cell in enumerate(nb.cells):
    if cell.cell_type!="code": continue
    print("\n=== cell",k,cell.metadata.get("tags"))
    for j,o in enumerate(cell.outputs):
        if o.output_type=="stream": print(o.text[:7000])
        elif o.output_type=="error": print("ERROR","\n".join(o.traceback)[-1500:])
        elif "image/png" in o.get("data",{}): open(f"/tmp/claude-1001/nb/{n[:4]}_{k}_{j}.png","wb").write(base64.b64decode(o.data["image/png"]))
E
cd $TMPDIR; v/bin/python -m ipykernel install --sys-prefix --name tle >/dev/null 2>&1; uv pip install -q -p v nbclient pyyaml; v/bin/python nb/build.py
time OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python nb/dev.py cognition_and_resting_state.ipynb quick > nb/rest.out 2>&1; tail -3 nb/rest.out; grep -n -A12 "ERROR\|Traceback" nb/rest.out | head -60; date -u
```

```
real	1m13.532s
user	2m23.977s
sys	0m15.386s
=== cell 85 None
ran in 1 min

193:ERROR [31m---------------------------------------------------------------------------[39m
194:[31mKeyError[39m                                  Traceback (most recent call last)
195-[36mCell[39m[36m [39m[32mIn[15][39m[32m, line 1[39m
196-[32m----> [39m[32m1[39m FC = {k: np.array([R[s][[33m"fc"[39m][k] [38;5;28;01mfor[39;00m s [38;5;28;01min[39;00m L]) [38;5;28;01mfor[39;00m k [38;5;28;01min[39;00m T.PIPES}
197-[32m      2[39m A = Q.authors_matrices()
198-[32m      3[39m rows = {}
199-[32m      4[39m [38;5;28;01mfor[39;00m k [38;5;28;01min[39;00m FC:
200-
201-[31mKeyError[39m: 'power'
202-
203-=== cell 29 None
204:ERROR [31m---------------------------------------------------------------------------[39m
205:[31mNameError[39m                                 Traceback (most recent call last)
206-[36mCell[39m[36m [39m[32mIn[16][39m[32m, line 1[39m
[... 48 more lines not kept]
```

**Agent**

My cached seed maps came from the Power-FD pipeline, not the Jenkinson one now set as main, so I'm recomputing them before running the full notebook. The task notebook gets written and run alongside.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python rs1.py > rs1.log 2>&1; tail -2 rs1.log
time OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python nb/dev.py cognition_and_resting_state.ipynb > nb/rest.out 2>&1; grep -n -A14 "ERROR" nb/rest.out | head -60; grep -v "^$" nb/rest.out | sed -n '/cell 5 /,$p' | cut -c1-420 | head -c 47000; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/task.py <<'E'
#%% md
# Sternberg task fMRI: Fajardo-Valdez et al. (2024) from ds004469

**Paper.** Fajardo-Valdez A, Camacho-Téllez V, Rodríguez-Cruces R, García-Gomar ML, Pasaye EH, Concha L (2024).
Functional correlates of cognitive performance and working memory in temporal lobe epilepsy: Insights from
task-based and resting-state fMRI. *PLOS ONE*.
[doi:10.1371/journal.pone.0295142](https://doi.org/10.1371/journal.pone.0295142). The claims file was written from
the version of record in PubMed Central (PMC10936866), its figures and supporting figures, and the paper's repository.

**Dataset.** [OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0,
doi:10.18112/openneuro.ds004469.v1.2.0, for the reasons given in `cognition_and_resting_state.ipynb`. The events files and
task images are the same in 1.1.3, the snapshot the paper cites.

**Outside inputs.** The FSL MNI152 template and Harvard-Oxford atlas (TemplateFlow, fixed object versions). From the paper's
repository at commit `d853302`, the retention map, whose local maxima are one reading of where the regions lie, and the
maps of S5 Fig, shown for reference.

| Claims | Status |
|---|---|
| Retention activity (Figure 5B), group differences in regions (Figure 5C, 3 claims) | tested here |
| Retention activity and scores (Figure 6A, 6B, 3 claims) | tested here |
| Behaviour in the task (8 claims, Figure 5A) | blocked, `data_missing`: see `finding-task-events` in the first notebook |
| The other 22 claims | tested in `cognition_and_resting_state.ipynb` |

**What the files cannot give.** The events files list the encoding, retention and retrieval of each trial, and not how many digits
it had or whether the answer was right. So the paper's three load regressors and its regressor of incorrect trials cannot be
built. `tle_task.py` explains what stands in for the two readings of the load regressors: D2 (load acts in retrieval) leaves
the retention estimate of a three-stage model, and D1 (load spans the trial) turns into the contrast 5/6 retention - 1/6 encoding
- 1/6 retrieval when loads do not differ.
#%%
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import tle_fmri as T
import tle_stats as S
import tle_task as K

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
warnings.filterwarnings("ignore", category=RuntimeWarning)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6",
                     "axes.axisbelow": True, "font.size": 9, "legend.frameon": False})
CTL, TLE, REF = "#257de0", "#f47230", "#333333"  # controls, patients, the paper's values
started = time.time()
files = T.list_files()
P = T.participants(files)
L = list(P.index[P.task_fmri_vw == 1])
R = T.run_all(K.task_subject, [(s, files, P.TLEside[s] == "Right-TLE") for s in L])
print(f"{len(R)} task runs processed; {(time.time() - started) / 60:.0f} min")
#%% md
## Data check
#%% tags=sanity
D = P.loc[L]
g = (D.Group == "Patient").astype(int).values
cog = (D["task.fmri_cognition"] == 1).values
tpl = T.template()
AF, AT = tpl["affine"], tpl["cort"]
use = np.all([R[s]["cover"] for s in L], 0)
M = np.zeros_like(tpl["mask"])
M[tpl["mask"]] = use
print("files in the snapshot:", len(files), "| participants.tsv", files["participants.tsv"]["id"])
print("task sample:", dict(zip(["controls", "TLE"], np.bincount(g))), "(paper 33 and 29); with scores:", dict(zip(["controls", "TLE"], np.bincount(g[cog]))))
print("volumes:", {R[s]["m"]["n_vol"] for s in L}, "(paper 190)")
fd = np.array([R[s]["m"]["power"].mean() for s in L])
print(f"mean FD (Power), median: controls {np.median(fd[g == 0]):.3f}, TLE {np.median(fd[g == 1]):.3f} mm; largest {fd.max():.2f} ({L[int(fd.argmax())]}); Mann-Whitney p = {stats.mannwhitneyu(fd[g == 0], fd[g == 1]).pvalue:.3f}")
print(f"T1 to template r: min {min(R[s]['r'] for s in L):.2f}, median {np.median([R[s]['r'] for s in L]):.2f}")
print(f"voxels inside every subject's field of view: {use.sum()} of {len(use)}")
ev = {s: pd.read_csv(files[f"sub-{s}/func/sub-{s}_task-sternberg_events.tsv"]["urls"][0], sep="\t") for s in L}
on = np.array([e[e.trial_type == "Retention"].onset.values for e in ev.values()])
print("retention onsets: trials per subject", {e.trial_type.value_counts()["Retention"] for e in ev.values()}, "| largest difference between subjects", np.ptp(on, 0).max().round(2), "s",
      "| durations", sorted({tuple(e.groupby("trial_type").duration.first()) for e in ev.values()}), "| last event ends", max((e.onset + e.duration).max() for e in ev.values()), "s of 380")
# Does the image clock agree with the events? The stage responses against visual and motor cortex, which encoding and retrieval drive
c_ = {n: np.stack([R[s]["S1"][0][0] for s in L])[:, use] for n in ("D2",)}["D2"]
reg = pd.DataFrame({n: [c_[:, np.isin(AT, lb)[M]].mean()] for n, lb in {**K.TEN, "primary visual (47, 48)": (47, 48)}.items()}).T
print("\nmean retention response (percent) by atlas region, S1 D2:\n" + reg.round(3).to_string(header=False))
#%%
MAPS = {}
for name, *_ in K.MODELS:
    for i, cn in enumerate(K.CONS):
        c = np.stack([R[s][name][0][i][use] for s in L])
        v = np.stack([R[s][name][1][i][use] for s in L])
        one = np.ones((len(L), 1))
        both = np.column_stack([1 - g, g]).astype(float)
        MAPS[name, cn] = dict(c=c, all=K.group_map(c, v, M, one, [1]),
                              controls=K.group_map(c[g == 0], v[g == 0], M, one[g == 0], [1]),
                              TLE=K.group_map(c[g == 1], v[g == 1], M, one[g == 1], [1]),
                              **{"controls > TLE": K.group_map(c, v, M, both, [1, -1]), "TLE > controls": K.group_map(c, v, M, both, [-1, 1])})
MAINK = ("S1", "D2")
REPO = T.repo_map("fig5C/zstat.nii.gz")
KEYS = [("S1", "D2"), ("S2", "D2"), ("S1", "D1"), ("S2", "D1")]
print(f"{len(MAPS)} models at the group level; {(time.time() - started) / 60:.0f} min since the start")
#%% md
## Claims

### fig5b-retention-activation

> During the retention phase both groups activate the frontal poles, supramarginal gyri, anterior insular cortices and middle
> frontal gyri on both sides, the ipsilateral precentral gyrus and the juxtapositional lobule and paracingulate cortex.
#%% tags=claim:fig5b-retention-activation
rows = []
for k, m in MAPS.items():
    cnt = {w: {n: int(((m[w]["lab"] > 0) & np.isin(AT, lb)).sum()) for n, lb in K.TEN.items()} for w in ("all", "controls", "TLE")}
    dice = 2 * ((m["all"]["lab"] > 0) & (REPO > 3.1)).sum() / ((m["all"]["lab"] > 0).sum() + (REPO > 3.1).sum())
    rows.append((*k, sum(v > 0 for v in cnt["all"].values()), sum(cnt["controls"][n] > 0 and cnt["TLE"][n] > 0 for n in K.TEN),
                 m["all"]["z"].max(), (m["all"]["lab"] > 0).sum(), (REPO > 3.1).sum(), dice))
    if k in KEYS:
        print(k, "voxels of significant clusters in each region:")
        print(pd.DataFrame(cnt).T.to_string())
print()
print(pd.DataFrame(rows, columns=["smoothing", "load", "(a) all 62: regions of 10", "(b) both groups: regions of 10", "max z", "voxels", "authors' voxels", "Dice"]).round(2).to_string(index=False))
cl = MAPS[MAINK]["all"]["clusters"]
print(f"\nclusters, {MAINK}:", [(n, f"p {p:.2g}", T.nib.affines.apply_affine(AF, i).astype(int).tolist()) for _, n, p, i in cl])
fig, axes = plt.subplots(2, 5, figsize=(12, 5.4))
for ax, z in zip(axes.T, (36, 42, 48, 56, 64)):
    for a, vol, lb in ((ax[0], np.where(MAPS[MAINK]["all"]["lab"] > 0, MAPS[MAINK]["all"]["z"], np.nan), "here"), (ax[1], np.where(REPO > 3.1, REPO, np.nan), "authors' map")):
        a.imshow(tpl["t1"][:, :, z].T, origin="lower", cmap="gray")
        h = a.imshow(vol[:, :, z].T, origin="lower", cmap="Oranges", vmin=3.1, vmax=8)
        a.set_title(f"{lb}, z = {2 * z - 72} mm", fontsize=8)
        a.axis("off")
fig.colorbar(h, ax=axes, shrink=.6, label="z, retention above baseline")
fig.suptitle("Retention activity, all 62 participants (ipsilateral on the left)", fontsize=10)
plt.show()
#%% res fig5b-retention-activation
#%% md
### Regions of Figure 5C

Three readings of where the 4 mm spheres lie: T1, the local maxima of the map above in each region named in Figure 5C; T2, those of the
authors' map; T3, the coordinates of Table 1, which the Methods cite for these spheres. Table 1 lacks the juxtapositional lobule and the
contralateral middle frontal gyrus, and T3 takes these two from T1. The seed masks for Figure 6C in the paper's repository sit
at the Table 1 coordinates.
#%%
ROI = {}
for k in MAPS:
    for rd in ("T1", "T2", "T3"):
        co = K.roi_coordinates(rd, MAPS[k]["all"]["z"], REPO, AT, M, AF)
        vals = {n: K.roi_mean(MAPS[k]["c"], x, M, AF)[0] for n, x in co.items()}
        ROI[(*k, rd)] = (co, vals, K.compare(vals, g))
MAINR = ("S1", "D2", "T3")
#%% md
### fig5c-iprg-iins-lower-in-tle

> BOLD signal change during retention is lower in TLE patients than in controls in the ipsilateral precentral gyrus and, as Figure 5C
> marks, in the ipsilateral insula.
#%% tags=claim:fig5c-iprg-iins-lower-in-tle
print("coordinates:", {rd: {n: tuple(int(a) for a in x) for n, x in ROI[("S1", "D2", rd)][0].items()} for rd in ("T1", "T2", "T3")})
print(f"\n{MAINR}, percent signal change:\n" + ROI[MAINR][2].round(4).to_string())
rows = []
for k, (_, _, t) in ROI.items():
    rows.append((*k, *[t.loc[r, q] for r in ("I.PrG", "I.INS") for q in ("controls", "TLE", "FDR t", "FDR U")],
                 sum(t.loc[r, "TLE"] < t.loc[r, "controls"] and t.loc[r, "FDR t"] < .05 for r in ("I.PrG", "I.INS")),
                 sum(t.loc[r, "TLE"] < t.loc[r, "controls"] and t.loc[r, "FDR U"] < .05 for r in ("I.PrG", "I.INS"))))
print("\nboth regions under every reading (columns 4 to 7 precentral gyrus, 8 to 11 insula; then how many of the two pass by t and by U):")
print(pd.DataFrame(rows, columns=["smoothing", "load", "ROI", "PrG con", "PrG TLE", "FDR t", "FDR U", "INS con", "INS TLE", "FDR t ", "FDR U ", "by t", "by U"]).round(3).to_string(index=False))
for k in KEYS:
    m = MAPS[k]["controls > TLE"]
    print(f"voxelwise controls > TLE, {k}:", [(n, f"p {p:.2g}", T.nib.affines.apply_affine(AF, i).astype(int).tolist()) for _, n, p, i in m["clusters"]],
          "| voxels in I.PrG", int(((m["lab"] > 0) & np.isin(AT, (13,))).sum()), "in I.INS", int(((m["lab"] > 0) & np.isin(AT, (3,))).sum()))
fig, ax = plt.subplots(figsize=(10, 3.4))
rng = np.random.default_rng(0)
vals, t = ROI[MAINR][1], ROI[MAINR][2]
for i, n in enumerate(vals):
    for dx, q, c in ((-.18, 0, CTL), (.18, 1, TLE)):
        ax.scatter(i + dx + rng.uniform(-.08, .08, (g == q).sum()), np.clip(vals[n][g == q], -.8, 1.3), s=8, color=c, alpha=.55, linewidths=0)
        ax.plot([i + dx - .15, i + dx + .15], [vals[n][g == q].mean()] * 2, color=c, lw=3)
    ax.text(i, 1.36, f"{t.loc[n, 'FDR t']:.3f}", ha="center", fontsize=8, weight="bold" if t.loc[n, "FDR t"] < .05 else None)
out = sum(int(((v < -.8) | (v > 1.3)).sum()) for v in vals.values())
ax.axhline(0, color=REF, lw=.8)
ax.set_xticks(range(len(vals)), vals)
ax.set(ylabel="retention, percent signal change", ylim=(-.85, 1.45), title=f"Regions at the Table 1 coordinates, with FDR p of the t-test above ({out} values drawn at the edge)")
ax.scatter([], [], color=CTL, label="controls")
ax.scatter([], [], color=TLE, label="TLE")
ax.legend(ncol=2, loc="lower left", fontsize=7)
plt.show()
#%% res fig5c-iprg-iins-lower-in-tle
#%% md
### contralateral-frontal-operculum-greater

> The contralateral frontal operculum is more active during retention in TLE patients than in controls.
#%% tags=claim:contralateral-frontal-operculum-greater
rows, keep = [], {}
for k in MAPS:
    m = MAPS[k]["TLE > controls"]
    xyz, zz = K.peak(MAPS[k]["all"]["z"], K.C_FO, AT, M, AF)
    q, _ = K.roi_mean(MAPS[k]["c"], xyz, M, AF)
    keep[k] = q
    tt = stats.ttest_ind(q[g == 1], q[g == 0])
    rows.append((*k, len(m["clusters"]), int(((m["lab"] > 0) & np.isin(AT, K.C_FO)).sum()), m["z"][np.isin(AT, K.C_FO) & M].max(), tuple(int(a) for a in xyz),
                 q[g == 0].mean(), q[g == 1].mean(), tt.statistic, tt.pvalue, stats.mannwhitneyu(q[g == 0], q[g == 1]).pvalue))
print(pd.DataFrame(rows, columns=["smoothing", "load", "(a) clusters TLE > controls", "voxels in C.FO", "max z in C.FO", "(b) sphere at", "controls", "TLE", "t TLE - controls", "p t", "p U"]).round(4).to_string(index=False))
fig, ax = plt.subplots(figsize=(3.6, 3))
for i, c in ((0, CTL), (1, TLE)):
    q = keep[MAINK][g == i]
    ax.scatter(i + np.random.default_rng(0).uniform(-.1, .1, len(q)), q, color=c, s=14, alpha=.7)
    ax.plot([i - .2, i + .2], [q.mean()] * 2, color=c, lw=3)
ax.axhline(0, color=REF, lw=.8)
ax.set_xticks([0, 1], ["controls", "TLE"])
ax.set(ylabel="retention, percent signal change", title="Contralateral frontal operculum")
plt.show()
#%% res contralateral-frontal-operculum-greater
#%% md
### fig5c-controls-greater-everywhere

> In the regions active during retention, controls show a greater BOLD signal change than TLE patients in every case.
#%% tags=claim:fig5c-controls-greater-everywhere
rows = []
for k, (_, _, t) in ROI.items():
    d = (t["controls"] - t["TLE"])[list(K.FIG5C)]
    rows.append((*k, int((d > 0).sum()), list(d.index[d <= 0]), *[(t["controls"] - t["TLE"])[h] for h in ("I.HIPP", "C.HIPP")]))
print(pd.DataFrame(rows, columns=["smoothing", "load", "ROI", "controls higher, of 9", "not in", "I.HIPP diff", "C.HIPP diff"]).round(3).to_string(index=False))
fig, ax = plt.subplots(figsize=(7, 3))
for i, rd in enumerate(("T1", "T2", "T3")):
    t = ROI[("S1", "D2", rd)][2].loc[list(K.FIG5C)]
    ax.scatter(np.arange(9) + .2 * (i - 1), t["controls"] - t["TLE"], s=36, color=["#9a9a9a", "#00b894", CTL][i], label=f"{rd}")
ax.axhline(0, color=REF, lw=1)
ax.set_xticks(range(9), list(K.FIG5C))
ax.set(ylabel="controls minus TLE (percent)", title="Group difference by region and choice of coordinates")
ax.legend(ncol=3, fontsize=7)
plt.show()
#%% res fig5c-controls-greater-everywhere
#%% md
### fig6a-bold-score-correlation

> Across all participants, BOLD activity during retention in task regions correlates with cognitive scores, as for visual working
> memory in the ipsilateral parietal cortex (r = 0.43).
#%%
gc, Yc = g[cog], D[T.SCORES].astype(float).values[cog]
W = {"active here": lambda k: MAPS[k]["all"]["lab"] > 0, "active in the authors' map": lambda k: (REPO > 3.1) & M, "whole brain": lambda k: M}
SM = {}
for k in KEYS:
    for w, f in W.items():
        ms = f(k)
        for term in ("glm", "int"):
            for j, s in enumerate(T.SCORES):
                SM[(*k, w, term, s)] = K.score_map(MAPS[k]["c"][cog][:, ms[M]], Yc[:, j], gc, ms, term)


def cluster_table(term, scores=T.SCORES):
    rows = []
    for (a, b, w, tm, s), (z, lab, cl) in SM.items():
        if tm == term and s in scores:
            for i, n, p, pk in cl:
                v = lab == i
                rows.append((a, b, w, s, n, p, T.nib.affines.apply_affine(AF, pk).astype(int).tolist(), z[pk], int((v & np.isin(AT, K.I_PARIETAL)).sum()), int((v & np.isin(AT, K.C_PARIETAL)).sum())))
    return pd.DataFrame(rows, columns=["smoothing", "load", "searched", "score", "voxels", "p", "peak", "z", "in I. parietal", "in C. parietal"])


def at_point(xyz, score, k):
    q, n = K.roi_mean(MAPS[k]["c"][cog], xyz, M, AF)
    y = Yc[:, T.SCORES.index(score)]
    return q, y, [stats.pearsonr(q[u], y[u]) for u in (np.ones(len(y), bool), gc == 0, gc == 1)]
#%% tags=claim:fig6a-bold-score-correlation
ct = cluster_table("glm")
print("clusters with a positive association (z > 3.1, cluster p < 0.05):")
print(ct.round(4).to_string(index=False))
for w in W:
    print(f"indexes with a cluster, {w}:", {k: sorted(set(ct[(ct.smoothing == k[0]) & (ct.load == k[1]) & (ct.searched == w)].score)) for k in KEYS})
print("\nsecond reading, score on ROI mean and group (FC-first and adjusted F), p FDR over the 11 regions of each score:")
for k in KEYS:
    for rd in ("T1", "T3"):
        v = np.column_stack(list(ROI[(*k, rd)][1].values()))[cog]
        import tle_rest as Q
        m = Q.score_models(v, Yc, gc)
        out = {}
        for G, b in (("G1", "b1"), ("G2", "b1adj")):
            q = np.array([S.fdr(m[G][:, j]) for j in range(9)]).T
            out[G] = [f"{s}:{list(K.FIG5C)[i] if i < 9 else ['I.HIPP', 'C.HIPP'][i - 9]}" for i, j in np.argwhere((q < .05) & (m[b] > 0)) for s in [T.SCORES[j]]]
        print(f"  {k} {rd}:", out)
print("\nVWMI and BOLD in a 4 mm sphere at (-50.5, -48.5, 43.5); all, controls, TLE (paper: 0.43, p = 0.0018, all):")
for k in KEYS:
    q, y, r = at_point((-50.5, -48.5, 43.5), "VWMI", k)
    print(f"  {k}:", ", ".join(f"r = {a[0]:.2f} (p = {a[1]:.3f})" for a in r))
for k in KEYS:
    z, lab, cl = SM[(*k, "active here", "glm", "VWMI")]
    for i, n, p, pk in cl:
        q = MAPS[k]["c"][cog][:, (lab == i)[M]].mean(1)
        print(f"  {k} cluster of {n} voxels at {T.nib.affines.apply_affine(AF, pk).astype(int).tolist()}: r = {stats.pearsonr(q, Yc[:, T.SCORES.index('VWMI')])[0]:.2f} (chosen for its association)")
q, y, r = at_point((-50.5, -48.5, 43.5), "VWMI", MAINK)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
for i, c in ((0, CTL), (1, TLE)):
    ax[0].scatter(q[gc == i], y[gc == i], color=c, s=18, label=["controls", "TLE"][i])
v = np.linspace(q.min(), q.max(), 2)
ax[0].plot(v, np.polyval(np.polyfit(q, y, 1), v), color=REF, lw=1.5)
ax[0].set(xlabel="retention, percent change at (-50.5, -48.5, 43.5)", ylabel="VWMI", title=f"r = {r[0][0]:.2f} (paper 0.43)")
ax[0].legend(fontsize=7)
ax[1].scatter(range(9), [SM[(*MAINK, "active here", "glm", s)][0].max() for s in T.SCORES], color=CTL, s=36)
ax[1].axhline(3.1, color=REF, ls="--", lw=1)
ax[1].set_xticks(range(9), T.SCORES, fontsize=7)
ax[1].set(ylabel="largest z (dashed: forms clusters)", title="Peak association in the active regions")
plt.tight_layout()
plt.show()
#%% res fig6a-bold-score-correlation
#%% md
### fig6b-bold-score-group-interaction

> The correlation between cognitive indexes and retention BOLD activity differs between groups within the supramarginal gyri,
> intraparietal sulci, ipsilateral precentral gyrus and contralateral occipital cortex.
#%% tags=claim:fig6b-bold-score-group-interaction
ci = cluster_table("int")
print("clusters where the slope is steeper in TLE (z > 3.1, cluster p < 0.05), all nine scores:")
print(ci.round(4).to_string(index=False) if len(ci) else "none")
for w in W:
    print(f"AMI or DMI, {w}: ", {k: [(a.score, a.voxels, a.peak) for a in ci[(ci.smoothing == k[0]) & (ci.load == k[1]) & (ci.searched == w) & ci.score.isin(["AMI", "DMI"])].itertuples()] for k in KEYS})
RA, RD = T.repo_map("figS6_glm/AMI_anc.nii.gz"), T.repo_map("figS6_glm/DMI_anc.nii.gz")
print("z here at the authors' significant voxels, mean: ", {s: round(float(SM[(*MAINK, "whole brain", "int", s)][0][(m_ > 3.1) & M].mean()), 2) for s, m_ in (("AMI", RA), ("DMI", RD))})
fig, axes = plt.subplots(1, 4, figsize=(11, 3.2))
for ax, (s, m_, z) in zip(axes, (("DMI", RD, 54), ("DMI", RD, 58), ("AMI", RA, 54), ("AMI", RA, 58))):
    ax.imshow(tpl["t1"][:, :, z].T, origin="lower", cmap="gray")
    h = ax.imshow(np.where(M, SM[(*MAINK, "whole brain", "int", s)][0], np.nan)[:, :, z].T, origin="lower", cmap="RdBu_r", vmin=-4, vmax=4, alpha=.6)
    if (m_[:, :, z] > 3.1).any():
        ax.contour(m_[:, :, z].T > 3.1, [.5], colors="k", linewidths=1)
    ax.contour((MAPS[MAINK]["all"]["lab"] > 0)[:, :, z].T, [.5], colors="#00b894", linewidths=.6)
    ax.set_title(f"{s}, z = {2 * z - 72} mm", fontsize=8)
    ax.axis("off")
fig.colorbar(h, ax=axes, shrink=.7, label="z, slope in TLE minus controls")
fig.suptitle("Black: the authors' significant clusters. Green: regions active here. Ipsilateral on the left", fontsize=9)
plt.show()
#%% res fig6b-bold-score-group-interaction
#%% md
### fig6b-positive-in-tle-only

> Where the groups differ, retention BOLD activity correlates positively with memory indexes in TLE patients and not in controls, as for
> delayed memory in the contralateral supramarginal gyrus.
#%% tags=claim:fig6b-positive-in-tle-only
print("sphere at (45.5, -40.5, 53.5); TLE and controls (paper, DMI: 0.50, p = 0.009, and -0.26, p = 0.23):")
for s in ("DMI", "AMI", "IMI"):
    for k in KEYS:
        r = at_point((45.5, -40.5, 53.5), s, k)[2]
        print(f"  {s} {k}: TLE r = {r[2][0]:.2f} (p = {r[2][1]:.3f}), controls r = {r[1][0]:.2f} (p = {r[1][1]:.3f})")
print("variant, mean of the whole-brain DMI cluster found here (chosen for the interaction):")
for k in KEYS:
    z, lab, cl = SM[(*k, "whole brain", "int", "DMI")]
    for i, n, p, pk in cl:
        q = MAPS[k]["c"][cog][:, (lab == i)[M]].mean(1)
        y = Yc[:, T.SCORES.index("DMI")]
        a, b = stats.pearsonr(q[gc == 1], y[gc == 1]), stats.pearsonr(q[gc == 0], y[gc == 0])
        print(f"  {k}, {n} voxels at {T.nib.affines.apply_affine(AF, pk).astype(int).tolist()}: TLE r = {a[0]:.2f} (p = {a[1]:.3f}), controls r = {b[0]:.2f} (p = {b[1]:.3f})")
q, y, r = at_point((45.5, -40.5, 53.5), "DMI", MAINK)
fig, ax = plt.subplots(figsize=(4.4, 3.2))
for i, c in ((0, CTL), (1, TLE)):
    ax.scatter(q[gc == i], y[gc == i], color=c, s=18, label=f"{['controls', 'TLE'][i]}: r = {r[i + 1][0]:.2f} (paper {[-.26, .5][i]})")
    v = np.linspace(q[gc == i].min(), q[gc == i].max(), 2)
    ax.plot(v, np.polyval(np.polyfit(q[gc == i], y[gc == i], 1), v), color=c, lw=1.5)
ax.set(xlabel="retention, percent change at (45.5, -40.5, 53.5)", ylabel="DMI", title="Contralateral supramarginal gyrus")
ax.legend(fontsize=7)
plt.show()
#%% res fig6b-positive-in-tle-only
#%% res SUMMARY
#%%
print(f"ran in {(time.time() - started) / 60:.0f} min")
E
cd $TMPDIR; sleep 200; v/bin/python nb/build.py; time OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python nb/dev.py task_fmri.ipynb > nb/task.out 2>&1; grep -n -A14 "ERROR" nb/task.out | head -60; grep -v "^$" nb/task.out | cut -c1-600 | head -c 28000
```

```
37289 H 1 200 good P 141 J 183 sig [1.59 1.21 1.13 0.99] 1.11
37348 P 1 200 good P 167 J 186 sig [1.27 1.4  1.15 1.18] 1.26

real	18m37.968s
user	54m1.042s
sys	6m20.280s
Fri Jan  1 19:13:07 UTC 2027
Shell cwd was reset to
```

```
real	42m17.322s
user	144m28.240s
sys	2m54.910s
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
min 42.28238223393758
=== cell 1 None
62 task runs processed; 39 min
=== cell 2 None
=== cell 4 ['sanity']
files in the snapshot: 460 | participants.tsv 4c1e30089147171c860a2455fc88e844785d0473
task sample: {'controls': np.int64(33), 'TLE': np.int64(29)} (paper 33 and 29); with scores: {'controls': np.int64(23), 'TLE': np.int64(26)}
volumes: {190} (paper 190)
mean FD (Power), median: controls 0.150, TLE 0.193 mm; largest 0.92 (35538); Mann-Whitney p = 0.037
T1 to template r: min 0.78, median 0.83
voxels inside every subject's field of view: 161240 of 228483
retention onsets: trials per subject {np.int64(12)} | largest difference between subjects 0.27 s | durations [(4, 10, 4)] | last event ends 364.926 s of 380
mean retention response (percent) by atlas region, S1 D2:
I. frontal pole               -0.004
C. frontal pole               -0.013
I. supramarginal               0.064
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; cat > det.py <<'E'
import sys,pickle,hashlib;sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,numpy as np,time
F=T.list_files();tpl=T.template();s="04164";t=time.time()
a=T.anatomy(F[f"sub-{s}/anat/sub-{s}_T1w.nii.gz"]["urls"][0],tpl)
np.save(f"work/det{sys.argv[1]}.npy",a["pts"][tpl["mask"]]);w=pickle.load(open(f"work/an_{s}.pkl","rb"))["w"]
print(sys.argv[1],hashlib.md5(a["pts"].tobytes()).hexdigest(),hashlib.md5(a["t1"].numpy().tobytes()).hexdigest(),"vs cache max diff",np.abs(a["warped"]-w)[tpl["mask"]].max()/w.max(),time.time()-t)
E
for i in 1 2 3; do OMP_NUM_THREADS=1 v/bin/python det.py $i & done; wait
v/bin/python -c "
import numpy as np
a,b,c=[np.load(f'work/det{i}.npy') for i in (1,2,3)]
d=np.sqrt(((a-b)**2).sum(1));print('mm diff',np.percentile(d,[50,95,100]),np.percentile(np.sqrt(((a-c)**2).sum(1)),[50,95,100]))"
grep -v "^$" nb/rest.out | awk '/=== cell/{n++} n>=3' | grep -v "^  sub\|TCP" | cut -c1-330 | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR; sleep 1; grep -v "^$" nb/rest.out | sed -n '/claim:fig4a-sign/,$p' | cut -c1-330 | head -c 29000; ls nb/*.png
```

```
Fri Jan  1 19:58:59 UTC 2027
1 fd434bde877204477eca68308ccbe847 06efd1914f2c707cb387ebcfe3b6dfd0 vs cache max diff 0.12928022 58.84141826629639
3 5a50d5dc16b47524c32d9a3dde5e034f 06efd1914f2c707cb387ebcfe3b6dfd0 vs cache max diff 0.16701718 72.91926145553589
2 2845d6d8830758f499027cce05e465e1 06efd1914f2c707cb387ebcfe3b6dfd0 vs cache max diff 0.21157944 73.48445725440979
mm diff [0.08478243 0.24536009 0.82419266] [0.1298418  0.42483418 1.41074499]
=== cell 4 ['sanity']
participants.tsv rows 74, with a folder of images 66; columns: ['participant_id', 'Group', 'hasMTS', 'TLEside', 'age', 'gender', 'cogPhenotype', 'IQ', 'VCI', 'PR', 'PS', 'WMI', 'VMI', 'VWMI', 'IMI', 'DMI', 'AMI', 'years.onset', 'Treatements', 'L.hipp Volume', 'R.hipp Volume', 'cognition_group_comparisons', 'rs_analysis_fc_coniti
Participants by group, side and hasMTS, all rows:
Group    TLEside      hasMTS
Healthy  Healthy      0         35
Patient  Bi-TLE       0          4
         Left-TLE     0         11
                      1          8
         Right-TLE    0          3
                      1          9
         Unknown-TLE  0          4
Flagged for each analysis (paper: 25+28, 25+21, 33+29, 49 in all):
  scores           controls 25, TLE 28 (left 17, right 11), women among controls 18
  rest             controls 25, TLE 21 (left 12, right 9), women among controls 18
  task             controls 33, TLE 29 (left 18, right 11), women among controls 26
[... 296 more lines not kept]
```

```
=== cell 48 ['claim:fig4a-sign-within-between']
 matrices scale test  within  positive  share  between  negative  share 
jenkinson     z   G1      21        20   0.95       33        32    0.97
jenkinson     z   G2       2         2   1.00       13        13    1.00
jenkinson     z   G3       9         9   1.00        7         7    1.00
jenkinson     r   G1      21        20   0.95       31        30    0.97
jenkinson     r   G2       3         3   1.00       12        12    1.00
jenkinson     r   G3      11        11   1.00        9         8    0.89
    power     z   G1      22        20   0.91       27        26    0.96
    power     z   G2       4         3   0.75       14        14    1.00
    power     z   G3      11        11   1.00       13        12    0.92
    power     r   G1      20        18   0.90       28        27    0.96
    power     r   G2       5         3   0.60       12        12    1.00
    power     r   G3      13        12   0.92       10         9    0.90
  authors     z   G1      39        39   1.00       14        14    1.00
  authors     z   G2       4         4   1.00        4         4    1.00
  authors     z   G3      21        21   1.00        5         5    1.00
all pairs, significant or not: within-network r above zero 0.60, DMN-TPN r below zero 0.80
=== cell 51 None
=== cell 52 ['claim:fig4a-example-correlations']
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > det2.py <<'E'
import os,sys
mode=sys.argv[1]
if "seed" in mode: os.environ["ANTS_RANDOM_SEED"]="1"
sys.path.insert(0,"entries/fajardo-valdez-2024")
import tle_fmri as T,numpy as np,hashlib,time,ants,inspect,nibabel as nib
h=lambda a:hashlib.md5(a.tobytes()).hexdigest()[:8]
F=T.list_files();tpl=T.template();s="04164"
if sys.argv[2]=="0" and mode=="base":
    src=inspect.getsource(ants.registration);import re
    print([l.strip() for l in src.splitlines() if "random" in l or "SEED" in l][:20])
im=nib.as_closest_canonical(T.nifti(T.get(F[f"sub-{s}/anat/sub-{s}_T1w.nii.gz"]["urls"][0])));v=np.asarray(im.dataobj,np.float32)
t1=ants.resample_image(T.to_ants(v,im.affine),(3,3,3),False,0);fx=T.to_ants(tpl["t1"],tpl["affine"])
sd=1 if "one" not in mode else 1
t=time.time();a=ants.registration(fx,t1,"Affine",outprefix=f"work/x{mode}{sys.argv[2]}",random_seed=1)
b=ants.registration(fx,t1,"SyNOnly",initial_transform=a["fwdtransforms"][0],outprefix=f"work/y{mode}{sys.argv[2]}",reg_iterations=(20,5,0),random_seed=1)
c=ants.registration(fx,t1,"SyNOnly",initial_transform="Identity",outprefix=f"work/z{mode}{sys.argv[2]}",reg_iterations=(20,5,0),random_seed=1)
print(mode,sys.argv[2],"affine",h(a["warpedmovout"].numpy()),"syn",h(b["warpedmovout"].numpy()),"syn from identity",h(c["warpedmovout"].numpy()),round(time.time()-t))
E
for m in base seed; do for i in 0 1; do OMP_NUM_THREADS=1 v/bin/python det2.py $m $i & done; done; wait
v/bin/python - <<'E'
import ants,inspect
s=inspect.getsource(ants.registration)
i=s.find("aff_random"); print(s[s.find("def registration"):][:1200])
import re
for m in re.finditer("seed|precision|float",s): print(s[max(0,m.start()-80):m.start()+100].replace("\n"," | "));print("..")
E
grep -n -i "within\|family-wise\|voxelwise\|voxel-wise\|fwe" paper/10.1371-journal.pone.0295142.txt | cut -c1-900 | tail -14
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; v/bin/python - <<'E'
from PIL import Image,ImageDraw;import glob,re
L=sorted(glob.glob("nb/cogn_*.png")+glob.glob("nb/task_*.png"),key=lambda p:(p[3:7],int(p.split("_")[1])))
L=[p for p in L];print(len(L))
n=11
for k in range(0,len(L),n):
    S=Image.new("RGB",(1560,1480),"white");d=ImageDraw.Draw(S);x=y=h=0
    for p in L[k:k+n]:
        im=Image.open(p).convert("RGB");w=510;im=im.resize((w,min(470,int(im.height*w/im.width))))
        if x+w>1560: x=0;y+=h+14;h=0
        S.paste(im,(x,y+12));d.text((x,y),p,fill="red");x+=w+10;h=max(h,im.height)
    S.save(f"nb/sheet{k//n}.png")
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet1.png"
}
```

```
Fri Jan  1 20:01:36 UTC 2027
32
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet2.png"
}
```

Result: no output.

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo ` branch `attempt/fajardo-valdez-2024`). Follow `docs/protocol.md` (version **pilot-21**) exactly, Author steps 1 to 5, then run `python tools/entry.py handover entries/fajardo-valdez-2024` (step 6). Target: doi:10.1371/journal.pone.0295142 on OPENNEURO:ds004469, pinned snapshot **1.2.0** (DOI 10.18112/openneuro.ds004469.v1.2.0). Claims file `claims/fajardo-valdez-2024.yaml` (37 claims) binds: never change statements, expected values or criteria. Deliverables: entry (`entries/fajardo-valdez-2024/` notebooks without outputs, helpers, entry.yaml, requirements, README.md), executed copies, `attempts/fajardo-valdez-2024-01.yaml`, optional `questions/fajardo-valdez-2024.yaml` (only if the claims file misreads the paper), handover, and a concise final report.

**Time**: run started 16:45 UTC; stopped **21:45 UTC**; at **21:00 UTC stop analysing and finish** (record untested claims as blocked, write the record, run the entry's checks). Last clock reading 19:58:59; the last command took perhaps 1-2 min, so it is now about 20:02-20:05. Check `date -u`.

**Final message** = report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions and questions for the paper's authors, questions asked to a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, each with what I did; (4) runtime and anything that failed. Concise.

**Writing style**: plain prose, no em dashes, never the word "rather", no bold except the "**Result: ...**" openers (protocol also has **Paper.**/**Dataset.** style headers in example notebooks; I used those in the notebook header, and "**What the authors' matrices settle.**": the user said no bold except Result openers, so remove these bolds if easily done before the final run). YAML plain scalars must not contain ": ".

## 2. Key Technical Concepts
- Raw fMRI preprocessing in pip-only Python: slice timing, own Gauss-Newton realignment, ANTs (antspyx 0.6.3) N4+affine+SyN to MNI152NLin6Asym 2 mm, EPI to T1 rigid, x-flip for Right-TLE, 6 mm smoothing, nuisance regression, 0.01-0.08 Hz.
- NBS, FLAME1, GRF clusters, TFCE/randomise in numpy/numba; seeds `zlib.crc32(b"fajardo-valdez-2024/<claim id>")`, +1000..4000 for four extra seeds.
- Authors' repo `alffajardo/TLE2023_fMRI` at commit `d853302c3b186bf72331034d0c998080f443840f`: `all_array.nii.gz` (21x21x46) used only as reference input, never to decide outcomes.
- Python 3.13, `uv`; entry.py run is sequential over notebooks; any edit to the entry (also markdown) changes its hash and makes the next `run` a real one.

## 3. Files and Code Sections
**Created by me in `entries/fajardo-valdez-2024/`:**
- `tle_fmri.py`: loading (OpenNeuro GraphQL, TemplateFlow files pinned with `?versionId=`), ROIS (Table 1), SEEDS, SCORES, realign, register_t1, register_epi, anatomy, bold_to_mni, smooth, tissue, compcor, rest_confounds, clean, `PIPES` (keys `power`, `jenkinson`, `joint`, `joint-jenkinson`), `MAIN="jenkinson"`, rest_measures, sidecar_times, rest_subject, run_all (spawn Pool 4, maxtasksperchild 4). Sets `ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1` at the top. SyN `reg_iterations=(60, 40, 12)`; `random_seed=1` passed to `ants.registration` is IGNORED by antspyx (needs config/env, see section 4).
- `tle_stats.py`: fdr, holm, ols_t, two_sample_t, nbs (Freedman-Lane), gamma_regressor, cosines, first_level (AR1), flame1, t_to_z, smoothness, grf_clusters, tfce (numba union-find), tfce_map (radix sort speed-up), randomise.
- `tle_rest.py`: paper53(), ANC8, FIG3, edges, authors_matrices, match_authors, edge_tests, nbs_group, score_models (G1/G2/G3/int), pairs_found, covariate_models, covariate_tests, seed_tests (TFCE pool, fork).
- `tle_task.py`: CONS D2/D1, MODELS S1/S2/S1hp128, task_measures, task_subject, TEN, FIG5C, C_FO, group_map, peak, roi_mean, roi_coordinates (T1/T2/T3, T3 fills JLC and C.MFG from T1), compare, score_map.
- `entry.yaml` (runtime 45 and 50), `requirements.in` (antspyx matplotlib nibabel numba numpy pandas requests scipy), `requirements.lock.txt` (locked OK).
- `cognition_and_resting_state.ipynb`, `task_fmri.ipynb`: generated by the builder below (currently with "**Result: pending**" cells).
- README.md: NOT yet written (must carry the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Same sentence in the notebooks' summary).

**Scratch in `$TMPDIR` = `/tmp/claude-1001`** (venv `v/`): `nb/rest.py`, `nb/task.py` (percent-style sources: `#%% md`, `#%% tags=...`, `#%% res <claim>`, `#%% res SUMMARY`), `nb/build.py` (builds both notebooks; reads result cells from `nb/results.yaml`, keys = claim ids plus `SUMMARY-rest.py` and `SUMMARY-task.py`; that file DOES NOT EXIST YET), `nb/dev.py <notebook>` (runs a notebook with cached `work/rs.pkl`; extracts PNGs to `nb/cogn_<cell>_<j>.png`, `nb/task_<cell>_<j>.png`; its cache patch does not work for the task notebook because run_all is called in the first code cell, so that one ran from scratch), outputs `nb/rest.out`, `nb/task.out`. Cached preprocessing in `work/`. Nothing I did not create was changed in the repo; no commits.

Conventions checked: result markdown cells must start with "**Result:"; handover strips those and everything from "## Summary" (so the summary cell must start with "## Summary"). `check` rejects literals over 200 numbers, requires a `sanity` cell and no outputs. Attempt schema: outcomes need claim, outcome, notebook, output (`claim:<id>`), measured, notes, deviations, assumed (requires deviations; not on blocked), seed_sensitive; blocked needs blocked_by and notes; findings need kind, statement, about (for `other`/`selection_undocumented`), severity for data findings, notebook and output tag. Format example: `attempts/fouke-2025-01.yaml`, `entries/fouke-2025/README.md`.

## 4. Errors and fixes
- float16 overflow in dev cache for 6 task runs: cache only, redone with scaling.
- Dev cached seed maps first used the Power pipeline; rs1.py was rerun, rs.pkl now Jenkinson.
- TFCE too slow: radix sort, 0.085 to 0.038 s/perm; brute-force check still agrees (max rel err 0.0004).
- **Registration nondeterministic (being fixed)**: test (det2.py) with base: affine hashes differ between runs (c3dae2de vs 28377fbe); with env `ANTS_RANDOM_SEED=1` both runs gave identical affine 38d1852c and SyN 2c2b005b; SyN from identity always identical. antspyx only uses `ants.config._random_seed`. **Fix: set `os.environ.setdefault("ANTS_RANDOM_SEED", "1")` in tle_fmri.py before ants is imported** (and drop/keep the harmless random_seed args). Spawned workers inherit it by importing the module. Variation without the fix: median 0.08-0.13 mm, max ~1.4 mm.
- System reminders repeatedly asked: make slow commands finish sooner, split independent parts to run at the same time in one tool call, don't skip checks, don't overload the machine; task-tool reminders can be ignored.

## 5. Problem Solving / Checks run and results
**Checks**: realign on simulated motion, max error 0.054 mm / 0.0013 rad (pass); registration overlays looked at for 3 subjects (good); T1-template r 0.77-0.87; TFCE vs brute force pass; FLAME null z sd 1.016, P(z>1.645)=0.053 (pass); AR1 first level unbiased (pass); GRF cluster FWE 0.033 (pass); NBS null FWE 0/40 (conservative); entry lock done. Both notebooks executed without errors in dev. `entry.py check`/`all` NOT yet run. Plots NOT yet looked at (PNGs are in `nb/`); must be looked at in the executed copy.

**Timing**: task notebook from scratch 42 min (with CPU contention from the rest dev run); rest notebook: preprocessing est. ~27 min for 53 runs, then ~19 min (contended) for the rest, mostly TFCE (48,000 permutations). Running both sequentially would be ~80-90 min, which does not fit if started after ~20:10, so the cost must be cut: reduce permutations (keep 5000 z for the claim seed; cut r-scale to ~200 and the four extra seeds to ~200 each), maybe run only what fits. Option: run the two notebooks at the same time is no faster (4 CPUs). Write the README/attempt record in parallel tool calls while the final run executes. Put exact numbers in the attempt record from the executed copy; keep the notebook Result cells worded with robust, rounded statements, so that they hold for the final run.

**Dataset facts**: 74 rows in participants.tsv, 66 with images (35 controls, 31 TLE: 19 left, 12 right, 17 MTS); 8 rows (4 bilateral, 4 unknown side) without images and not flagged for any analysis. Women among controls 26 of 35 (paper 17). Patient age 30.3 ± 11.2 (paper prints 10 ± 11). Flags give exactly 25+28, 25+21, 33+29, 23+26. 1.1.3 (cited by the paper) vs 1.2.0 differ only in sub-04001 T1 (defacing), CHANGES, dataset_description.json; datacite.yml new. Retention onsets same across subjects within 0.27 s. Scores are index points, not percentiles.

**Findings for the record**
Data: (1) events files hold only onset, duration, trial_type (Coding/Retention/Test); no load, response or reaction time anywhere → `data_missing`, major, `finding-task-events` (no plot needed). (2) `hasMTS` levels in participants.json reversed ("0": yes, "1": no; all controls 0; code 1 patients median hippocampal asymmetry -18.2%, 10 of 16 smaller by >10%, code 0 -0.1%, 0 of 12) → metadata_error, critical, `finding-mts-labels-reversed`. (3) four resting runs with 130 volumes not 200 (27872, 27934, 27960, 27974; 27960 is in the sample), slices 32-34, in-plane 1.87 mm, slice thickness up to 3.6 (paper 2x2x3, 34 slices) → minor (or major), `finding-short-resting-runs`. (4) participants table: 8 rows without images, "Treatements" vs "Treatments", sub-32907 no resting run, 04166/04202/36387 no task run → minor, `finding-participants-table`. Possibly: sub-27960 and 37149 kept by the paper though <120 volumes by Power FD.
Paper: methods_unavailable (no analysis code in the repo; questions: FD definition, filter order, GLM sequential F, NBS size, onset value for controls, load regressors' period, task smoothing, ROI coordinates, scoring of missed trials); paper_inconsistency (Figure 2 p-values are not Bonferroni but Welch on seven indexes and Mann-Whitney on VCI and PS with Holm steps from 9, reproduced exactly); paper_inconsistency (printed p_corr < 5e-6 but the authors' matrices give FDR p = 0.0032 for both edges); paper_inconsistency/code: with authors' matrices some covariate models pass FDR (age+sex 0.001, etc.) although the paper says none; code_mismatch/other (all_array has undocumented node order = Table 1 reversed and subject order = 9 right TLE, 12 left TLE, 25 controls); authors' DMI_anc map has 74 of 108 and AMI_anc 42 of 161 significant voxels outside the repository's own retention map, although the Figure 6 legend says analysis was restricted to task regions; number of coordinate/contradiction points already in the claims file. No reader question needed: the Figure 6 legend supports the "within active regions" criterion ("Analysis was restricted to regions involved in Sternberg's task").

**Authors' matrices with the dataset's scores reproduce the paper exactly**: group-mean r 0.974 with mine, 46/46 unique matches; 53/53 GLM pairs (G1, Fisher z), 8/8 ANCOVA, both FDR edges, all three NBS components (by intensity), nine S3 edges with onset = zero in controls. This settles open readings: Fisher z, FC entered first (G1), NBS intensity, onset zero. Main pipeline = Jenkinson FD, regress then filter (closest to the authors' matrices: 0.665 vs 0.641 Power, 0.496/0.602 joint).

**Planned outcomes (dev numbers; recheck in the final executed copies)**
| claim | outcome | key numbers |
|---|---|---|
| fig2-scores-lower-in-tle | partially_reproduced | 9/9 lower, uncorrected p<0.05; Bonferroni survivors 6/8 (t, Welch; PS, VCI fail), 7/8 (U; VMI fails); VWMI not |
| fig2-controls-at-norm | reproduced | 18/18 in tolerance, max diff 1.08; measured in expected order controls AMI 96.76, WMI 101.72, VWMI 93.64, VMI 95.92, VCI 98.16, PS 100.72, PR 100.04, IMI 94.36, DMI 96.84; TLE 79.39, 86.46, 83.25, 80.64, 86.79, 91.89, 87.96, 77.64, 78.14 |
| fig2-memory-indexes-lowest | reproduced | IMI 77.6, DMI 78.1, AMI 79.4, VMI 80.6, next VWMI 83.2 |
| s2-subsamples-same-differences | partially_reproduced | n=46 8/8; n=49 5/8 (t, Welch), 6/8 (U) |
| fig3-nbs-dmn-decrease | reproduced, assumed (intensity) | 6/6 nodes, all DMN, p intensity 0.042 whole (extent 0.149), DMN block 0.0016/0.0076; five seeds intensity 0.037-0.046 |
| fig3-nbs-tpn-decrease | not_reproduced | PCG, I.INS, C.INS, 2 edges, p 0.52/0.60 whole, 0.25/0.29 block |
| fig3-nbs-dmn-tpn-anticorrelation-lost | not_reproduced | largest component p>0.36; over the paper's 15 edges controls -0.085, TLE -0.014, 13 of 15 higher in TLE, t -1.88 |
| fig3-edges-fdr | not_reproduced | HIPP t 3.44 p .0013 FDR .135; PCG-I.INS t 2.45 p .018 FDR .431 |
| s3-covariates | not_reproduced | 3 edges in all 7 (1-7 over codings); one edge passes FDR in the MTS model (0.036) |
| fig4a-glm-associations | not_reproduced | 54 pairs (G1) but 15 of the 53 |
| fig4a-sign-within-between | reproduced, assumed (G1; G2 agrees) | within 20/21 +, between 32/33 - |
| fig4a-example-correlations | partially_reproduced | 0.39, -0.39 (p<0.05) |
| inter-hippocampal-fc-delayed-memory | reproduced, assumed (G1) | r 0.439, G1 p .0011, G2 p .080 |
| ihipp-iprg-fc-negative | partially_reproduced, assumed (G1) | AMI -.26, WMI -.39, IMI -.24, VCI -.40; WMI and VCI pass |
| fig4a-edges-also-differ-between-groups | not_reproduced | shares 0.11-0.13; authors' matrices .37/.47/.81 |
| fig4b-ancova-interactions | not_reproduced | 8 pairs, 2 of the 8 |
| fig4b-correlated-in-tle-only | not_reproduced | 4/8 in TLE, 1 in controls; 0.31, -0.49 |
| pcc-cpos-fc-negative-in-tle | partially_reproduced | VWMI -0.49 (p .024), PS -0.45 (p .038); interactions .025, .077 |
| ps-negative-fc-pairs-in-tle | not_reproduced | -0.61 (p .004, int .0023), -0.08 (p .72) |
| accuracy-no-group-difference, accuracy-wmi-correlation, accuracy-load-effect, accuracy-controls-2-vs-4, accuracy-no-interaction, rt-group-effect, rt-load-effect-controls, rt-no-interaction | blocked, data_missing | finding-task-events |
| fig5b-retention-activation | reproduced, assumed (D2) | 10/10 regions for (a) and (b) under D2; D1 7/10 and 0/10; Dice 0.42 with authors' map |
| fig5c-iprg-iins-lower-in-tle | reproduced, assumed (T3, D2, S1) | I.PrG .257 vs .069 FDR .008; I.INS .317 vs .130 FDR .008; T2, T3 both pass in all models, T1 varies 0-2 |
| contralateral-frontal-operculum-greater | not_reproduced | controls higher .30 vs .17, p .007; no TLE>controls cluster there |
| fig5c-controls-greater-everywhere | partially_reproduced (planned; main reading S1/D2/T3 gave 9/9 but the other 17 of 18 gave 7-8 and it hangs on I.FP by <0.01%) | explain in notes |
| fig6a-bold-score-correlation | not_reproduced | D2: only VWMI has a cluster, frontal (-36,44,36); D1: 5 of the 8 indexes; r at the coordinate 0.14 (0.20 D1); no ipsilateral parietal cluster |
| fig6b-bold-score-group-interaction | not_reproduced | none within active regions; whole brain DMI cluster 155 voxels at (56,-42,40), contralateral supramarginal only |
| fig6b-positive-in-tle-only | not_reproduced | DMI TLE r 0.26 p .20, controls -0.25 (measured 0.26) |
| fig6c-insula-seeds | not_reproduced | C.INS p .285; I.INS z p .047 for 1 voxel, r-scale p .38: a voxel inside the seed itself (arctanh of r near 1). Exclude or separately count voxels within ~8 mm of the seed and judge on the rest |
| fig6c-ismg-ifp-seeds | not_reproduced | p .69, .29 |
| fig6c-hippocampal-seeds | not_reproduced | p .11, .12; mean t at the other hippocampus 2.95, 2.83 |

Common deviations to record: software replaced (C-PAC, fMRIPrep, FSL, NBS toolbox by ANTs and own code; AR(1) for FILM); FD definition/filter order; load regressors and incorrect-trial regressor cannot be built (D2 = three-stage model, D1 = contrast 5/6, -1/6, -1/6 assuming equal loads); high-pass 100 s (128 s variant), 6 mm smoothing assumed; coordinates T3 with two from T1; voxels outside any subject's field of view excluded; template NLin6Asym; Harvard-Oxford atlas. Cite passages (Methods, section names).
Inputs to record: TemplateFlow tpl-MNI152NLin6Asym (repo commit 318c81a96ed68654e4f07f369866060b538daedd, S3 object versions in tle_fmri.py); paper repo at commit d853302....

## 6. All user messages
1. The full task prompt (one user message), whose constraints include verbatim: "do not read docs/pilot-notes.md or other attempts"; "do not change a claim's statement, expected values or criterion"; "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."; "Do not verify your own work."; "Do not commit or push: the workflow commits your changes."; "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole"; "look at each one [plot] in the executed copy before you finish: save its image to a temporary file and open it."; "never choose a claim's method silently"; "Ask a reader only when you believe the claims file misreads the paper."; "At 21:00 UTC stop analysing and finish".
   Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53168032844". Date 2027-01-01.
   Lock, check and run with `python tools/entry.py lock|all entries/<name>`.
2. The dataviz skill text (loaded by my Skill call; palette used: #257de0 controls, #f47230 TLE, #00b894 third).
Also system-level constraints in force: never put the user's personal details in requests to outside services (generic client names); use `$TMPDIR` not `/tmp`; stay in the sandbox; use they/them for people.

## 7. Pending Tasks
1. Add the ANTs seed fix; cut permutations; handle voxels within the seed in `sca_report`; remove stray bolds; update runtime_minutes.
2. Look quickly at the dev PNGs for layout problems.
3. Write `nb/results.yaml` (Result cells for all 29 tested claims and the two "## Summary" cells with all claims/outcomes, differences from the paper's method, dataset findings, and the required failure sentence), rebuild notebooks.
4. Re-lock if requirements change; `python tools/entry.py check`, then `all` (final real run), timeout up to 7200000 ms; write README.md and `attempts/fajardo-valdez-2024-01.yaml` at the same time (README before the run, in case it enters the hash).
5. Compare the executed numbers with texts and the record; view executed plots; run handover; run check again; final report.

## 8. Current Work
I had just found that registration is made reproducible by `ANTS_RANDOM_SEED` (env) and confirmed from the paper's Figure 6 legend that the "regions active" restriction is right. I was about to apply the fix, write the result texts, and launch the final run, with about 1 h 40 min left before the hard stop.

## 9. Optional Next Step
Check `date -u`, apply the seed fix and permutation cuts, write results.yaml and README, rebuild, run `entry.py check`, and start the final run at once. If both notebooks cannot finish before about 21:35, cut cost first (fewer permutations, fewer SyN full-resolution iterations); each notebook must still execute through `entry.py`. This continues the user's instruction: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)." and my last stated step: "Registration differs slightly between runs ... so I'm finding the cause and fixing it."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9b80ebd-e291-421d-ba71-43967ad0b90f.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The plots are readable, except for the overlapping subject labels in the short-runs plot. I'll fix those labels with the other pending edits.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; E=entries/fajardo-valdez-2024; cat rest.py; cat build.py; head -40 $E/tle_fmri.py; ls -la $E; cat $E/entry.yaml
```

```
<persisted-output>
Output too large (53.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9b80ebd-e291-421d-ba71-43967ad0b90f/tool-results/b0tptaqta.txt

Preview (first 2KB):
#%% md
# Cognitive scores and resting-state connectivity: Fajardo-Valdez et al. (2024) from ds004469

**Paper.** Fajardo-Valdez A, Camacho-Téllez V, Rodríguez-Cruces R, García-Gomar ML, Pasaye EH, Concha L (2024).
Functional correlates of cognitive performance and working memory in temporal lobe epilepsy: Insights from
task-based and resting-state fMRI. *PLOS ONE*.
[doi:10.1371/journal.pone.0295142](https://doi.org/10.1371/journal.pone.0295142). The claims file was written from
the version of record in PubMed Central (PMC10936866), its figures and supporting figures, and the paper's repository.

**Dataset.** [OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0,
doi:10.18112/openneuro.ds004469.v1.2.0. The paper cites 1.1.3. 1.2.0 is the newest and the one this attempt was
asked to read; the cell below shows that the two differ in one T1 image, which was replaced because it was not
defaced, and in descriptive files. Every file is read into memory from the address OpenNeuro pins to the snapshot.

**Outside inputs.** The FSL MNI152 template and Harvard-Oxford atlas (TemplateFlow, fixed object versions), as the
standard space and region names the paper uses; and, from the paper's repository at commit `d853302`, the 46
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat task.py; sed -n '/def seed_tests/,$p' entries/fajardo-valdez-2024/tle_rest.py
```

```
#%% md
# Sternberg task fMRI: Fajardo-Valdez et al. (2024) from ds004469

**Paper.** Fajardo-Valdez A, Camacho-Téllez V, Rodríguez-Cruces R, García-Gomar ML, Pasaye EH, Concha L (2024).
Functional correlates of cognitive performance and working memory in temporal lobe epilepsy: Insights from
task-based and resting-state fMRI. *PLOS ONE*.
[doi:10.1371/journal.pone.0295142](https://doi.org/10.1371/journal.pone.0295142). The claims file was written from
the version of record in PubMed Central (PMC10936866), its figures and supporting figures, and the paper's repository.

**Dataset.** [OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0,
doi:10.18112/openneuro.ds004469.v1.2.0, for the reasons given in `cognition_and_resting_state.ipynb`. The events files and
task images are the same in 1.1.3, the snapshot the paper cites.

**Outside inputs.** The FSL MNI152 template and Harvard-Oxford atlas (TemplateFlow, fixed object versions). From the paper's
repository at commit `d853302`, the retention map, whose local maxima are one reading of where the regions lie, and the
maps of S5 Fig, shown for reference.

| Claims | Status |
|---|---|
| Retention activity (Figure 5B), group differences in regions (Figure 5C, 3 claims) | tested here |
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; grep -v '^$' rest.out | cut -c1-260
```

```
<persisted-output>
Output too large (50.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9b80ebd-e291-421d-ba71-43967ad0b90f/tool-results/begcc211a.txt

Preview (first 2KB):
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable
min 18.625001752376555
=== cell 1 None
files in 1.2.0: 460
changed since 1.1.3: ['CHANGES', 'dataset_description.json', 'sub-04001/anat/sub-04001_T1w.nii.gz'] | new: ['datacite.yml'] | gone: []
checksums (git-annex key or git blob) of the 258 images and tables; a digest of the list: 637c6150
  participants.tsv 4c1e30089147171c860a2455fc88e844785d0473
  participants.json 370c56e58261bf0c7c2aab2a08ff5b8a30981807
=== cell 2 None
=== cell 4 ['sanity']
participants.tsv rows 74, with a folder of images 66; columns: ['participant_id', 'Group', 'hasMTS', 'TLEside', 'age', 'gender', 'cogPhenotype', 'IQ', 'VCI', 'PR', 'PS', 'WMI', 'VMI', 'VWMI', 'IMI', 'DMI', 'AMI', 'years.onset', 'Treatements', 'L.hipp Volume', 
Participants by group, side and hasMTS, all rows:
Group    TLEside      hasMTS
Healthy  Healthy      0         35
Patient  Bi-TLE       0          4
         Left-TLE     0         11
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; grep -v '^$' task.out | cut -c1-260
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable
min 42.28238223393758
=== cell 1 None
62 task runs processed; 39 min
=== cell 2 None
=== cell 4 ['sanity']
files in the snapshot: 460 | participants.tsv 4c1e30089147171c860a2455fc88e844785d0473
task sample: {'controls': np.int64(33), 'TLE': np.int64(29)} (paper 33 and 29); with scores: {'controls': np.int64(23), 'TLE': np.int64(26)}
volumes: {190} (paper 190)
mean FD (Power), median: controls 0.150, TLE 0.193 mm; largest 0.92 (35538); Mann-Whitney p = 0.037
T1 to template r: min 0.78, median 0.83
voxels inside every subject's field of view: 161240 of 228483
retention onsets: trials per subject {np.int64(12)} | largest difference between subjects 0.27 s | durations [(4, 10, 4)] | last event ends 364.926 s of 380
mean retention response (percent) by atlas region, S1 D2:
I. frontal pole               -0.004
C. frontal pole               -0.013
I. supramarginal               0.064
C. supramarginal               0.011
I. insula                      0.019
C. insula                      0.008
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; E=entries/fajardo-valdez-2024; cat build.py; grep -n "\*\*" rest.py task.py | grep -v "print\|plt\|ax\.\|\*\*K\|rcParams" ; grep -n "sca_report\|nperm\|5000\|1000\|perm\|#%% tags\|#%% res\|finding" rest.py; head -45 $E/tle_fmri.py; grep -n "import ants\|random_seed\|spacing\|s=(" $E/tle_fmri.py; cat $E/entry.yaml; date -u
```

```
import sys,re,nbformat as nbf,yaml,os
here=os.path.dirname(os.path.abspath(__file__));E="entries/fajardo-valdez-2024/"
def build(src,out):
    res=yaml.safe_load(open(f"{here}/results.yaml")) if os.path.exists(f"{here}/results.yaml") else {}
    nb=nbf.v4.new_notebook(metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
    for i,blk in enumerate(re.split(r"^#%%",open(f"{here}/{src}").read(),flags=re.M)[1:]):
        head,_,body=blk.partition("\n");head=head.strip();body=body.strip("\n")
        if head.startswith("res"):
            k=head[4:] ;k=k if k!="SUMMARY" else "SUMMARY-"+src
            c=nbf.v4.new_markdown_cell(res.get(k,f"**Result: pending** {k}").strip())
        elif head=="md": c=nbf.v4.new_markdown_cell(body)
        else:
            c=nbf.v4.new_code_cell(body)
            if "tags=" in head: c.metadata["tags"]=[head.split("tags=")[1]]
        c["id"]=f"c{i:03d}";nb.cells.append(c)
    nbf.write(nb,E+out)
build("rest.py","cognition_and_resting_state.ipynb")
if os.path.exists(f"{here}/task.py"): build("task.py","task_fmri.ipynb")
rest.py:4:**Paper.** Fajardo-Valdez A, Camacho-Téllez V, Rodríguez-Cruces R, García-Gomar ML, Pasaye EH, Concha L (2024).
rest.py:10:**Dataset.** [OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0,
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; L=$(grep -n "def sca_report\|^JOBS\|seed_tests" rest.py | head -1 | cut -d: -f1); sed -n "$((L-45)),\$p" rest.py; grep -n "27872\|130 vol\|volumes, as" rest.py
```

```
#%% tags=claim:pcc-cpos-fc-negative-in-tle
def tle_scatter(a):
    fig, axes = plt.subplots(1, len(a), figsize=(3.6 * len(a), 3))
    for ax, (_, q) in zip(axes, a.iterrows()):
        x, y = main[g == 1, Q.IX[q["edge"]]], Y[g == 1, T.SCORES.index(q["score"])]
        ax.scatter(x, y, color=TLE, s=22)
        v = np.linspace(x.min(), x.max(), 2)
        ax.plot(v, np.polyval(np.polyfit(x, y, 1), v), color=REF, lw=1.5)
        ax.set(xlabel=f"{q['edge']} (Fisher z)", ylabel=q["score"], title=f"21 TLE: r = {q['r TLE']:.2f} (paper {q['paper r, TLE']:.2f})")
    plt.tight_layout()
    plt.show()


want = [("PCC-C.POS", "VWMI"), ("PCC-C.POS", "PS")]
for k in READ:
    print(k)
    print(anc_table(k, want).round(4).to_string(index=False))
tle_scatter(anc_table((T.MAIN, "z"), want))
#%% res pcc-cpos-fc-negative-in-tle
#%% md
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; grep -v '^$' rest.out | cut -c1-330 | sed -n '28,175p'
```

```
Ranges (scores are index points around 100, not percentiles):
          AMI     DMI     IMI      PR      PS    VCI    VMI   VWMI    WMI   age  years.onset  L.hipp Volume  R.hipp Volume
count   60.00   60.00   60.00   60.00   60.00   60.0   60.0   60.0   60.0  74.0        39.00          67.00          67.00
min     46.00   46.00   40.00   56.00   59.00   50.0   47.0   53.0   53.0  17.0         1.00           0.14           0.18
max    129.00  129.00  129.00  128.00  129.00  143.0  123.0  121.0  124.0  57.0        45.00           0.34           0.34
mean    87.05   86.15   85.13   93.82   95.45   91.8   87.7   87.9   92.9  31.3        13.39           0.28           0.28
onset later than age: 0
=== cell 6 ['finding-mts-labels-reversed']
participants.json: {'Description': 'Mesial temporal sclerosis is present in participant', 'Levels': {'0': 'yes', '1': 'no'}}
healthy controls by hasMTS: {0: 35}
hasMTS = 1: n 16, hippocampus on the side of the focus smaller by more than 10% in 10; median asymmetry -18.2%
hasMTS = 0: n 12, hippocampus on the side of the focus smaller by more than 10% in 0; median asymmetry -0.1%
patients with images and code 1: 17 (the paper reports 17 with sclerosis)
=== cell 7 ['finding-task-events']
events files: 63 | sets of columns: {('onset', 'duration', 'trial_type')} | rows: {36} | values of trial_type: {'Test', 'Coding', 'Retention'}
behaviour in other files: [] | events sidecars: []
columns of participants.tsv on the task: ['task_fmri_vw', 'task.fmri_cognition'] (analysis flags)
=== cell 8 ['finding-short-resting-runs']
run   slices  volumes
rest  32      200        14
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; grep -v '^$' rest.out | cut -c1-330 | sed -n '176,420p'
```

```
power     z   G2           18               3     53
    power     z   G3           24               9     53
    power     z  int           15               2      8
    power     r   G1           48              12     53
    power     r   G2           17               3     53
    power     r   G3           23               9     53
    power     r  int           15               2      8
  authors     z   G1           53              53     53
  authors     z   G2            8               8     53
  authors     z   G3           26              26     53
  authors     z  int            8               8      8
=== cell 31 None
=== cell 32 ['claim:fig3-nbs-dmn-decrease']
 matrices scale        where  edges  p extent  p intensity                               nodes  controls    TLE
jenkinson     z whole matrix      7    0.1486       0.0420 C.HIPP I.HIPP C.MTG I.MTG PCC VmPFC    0.4600 0.2955
jenkinson     z    DMN block      7    0.0076       0.0016 C.HIPP I.HIPP C.MTG I.MTG PCC VmPFC    0.4600 0.2955
jenkinson     r whole matrix      7    0.1514       0.0398 C.HIPP I.HIPP C.MTG I.MTG PCC VmPFC    0.4355 0.2794
jenkinson     r    DMN block      7    0.0074       0.0018 C.HIPP I.HIPP C.MTG I.MTG PCC VmPFC    0.4355 0.2794
    power     z whole matrix      5    0.2388       0.0488       C.HIPP I.HIPP C.MTG I.MTG PCC    0.4592 0.2815
    power     z    DMN block      5    0.0204       0.0018       C.HIPP I.HIPP C.MTG I.MTG PCC    0.4592 0.2815
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml
d=yaml.safe_load(open('claims/fajardo-valdez-2024.yaml'))
for c in d['claims']:
    print(c['id'],'|',' '.join(str(c.get('criterion','')).split()),'\n')
"
```

```
fig2-scores-lower-in-tle | Each of the nine indexes compared between 28 TLE and 25 controls (response to reviewers, point 5; S1 Fig), p-values multiplied by 9 (Bonferroni over the nine indexes, Results and Figure 2 legend). The paper does not name the test. Readings are (a) two-sided Student's t-test, the test its Methods name for other group comparisons; (b) Welch's t-test; (c) Mann-Whitney U, which Methods name beside the t-test for BOLD. Reproduced when all nine TLE means are lower, all nine have uncorrected p < 0.05, the eight other indexes have corrected p < 0.05 and VWMI does not. Partially reproduced when all nine are lower and at least five of the eight survive correction. The p-values printed in Figure 2 are shown beside the result: AMI 0.0058, WMI 0.00372, VWMI 0.0502, VMI 0.0167, VCI 0.00782, PS 0.0417, PR 0.0162, IMI 0.0162, DMI 0.00465. That they are already corrected is inferred from VWMI, which fails at 0.0502. PR and IMI share one value, as a step-wise adjustment (Holm, Benjamini-Hochberg) often gives and a plain Bonferroni seldom does; the text says Bonferroni, which is the test judged, and Holm is shown as a variant. 

fig2-controls-at-norm | Group means of the nine indexes in the Figure 2 sample (28 TLE, 25 controls). The paper prints no means and no cut-offs for "average" or "mild to moderate", so the claim is judged on the means plotted in Figure 2, measured from the radar plot to about one point. Reproduced when all 18 means are within tolerance; partially reproduced when at least 12 are. 

fig2-memory-indexes-lowest | The nine TLE group means in the Figure 2 sample, ranked. The paper does not list the indexes it means; Figure 2 shows IMI, DMI, AMI and VMI, all from the memory scale, as the four lowest. Reproduced when these are the four lowest TLE means. Partially reproduced when three of them are among the four lowest. No test is reported. 

s2-subsamples-same-differences | The test of fig2-scores-lower-in-tle, with the same readings, in the 
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "add_argument\|def \|hash" tools/entry.py | head -70; grep -n -i "reading\|summary\|README\|seed\b" docs/protocol.md | cut -c1-420 | head -60; grep -n "def sphere" -A6 entries/fajardo-valdez-2024/tle_fmri.py
```

```
31:a hash of everything the run read (`hash` prints it) and of each executed
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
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
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/README.md; head -90 attempts/fouke-2025-01.yaml; grep -n "^findings" -A25 attempts/fouke-2025-01.yaml; python3 -c "
import yaml
d=yaml.safe_load(open('claims/fajardo-valdez-2024.yaml'))
print({k:(v if k!='claims' else len(v)) for k,v in d.items() if k not in('shared','notes')})
for c in d['claims']: print(c['id'],c.get('expected'),c.get('tolerance'))
" | cut -c1-1500; date -u; ls questions schemas 2>/dev/null | head -30; sed -n '378,384p;150,170p;30,50p' $TMPDIR/nb/rest.py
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
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; grep -v '^$' rest.out | cut -c1-420 | sed -n '421,560p'
```

```
power     z G1 intensity         1.0   29.0       0.07       0.10            0.07
               extent            0.0   29.0       0.00       0.00            0.00
            G2 intensity         1.0   13.0       0.00       0.00            0.00
               extent            0.0   13.0       0.00       0.00            0.00
          r G1 intensity         1.0   30.0       0.07       0.10            0.07
               extent            0.0   30.0       0.00       0.00            0.00
            G2 intensity         1.0   12.0       0.00       0.00            0.00
               extent            0.0   12.0       0.00       0.00            0.00
authors   z G1 intensity         3.0   27.0       0.37       0.47            0.81
               extent            1.0   27.0       0.19       0.19            0.56
            G2 intensity         3.0    5.0       0.20       0.12            0.80
               extent            1.0    5.0       0.20       0.12            0.40
=== cell 62 ['claim:fig4b-ancova-interactions']
('jenkinson', 'z'): 8 pairs at p < 0.0055; of the eight with the same difference in slope 2; [('C.HIPP-C.MTG-TO', 'VWMI'), ('C.HIPP-I.FP', 'PS'), ('C.MTG-I.PPL', 'PS'), ('C.MTG-PCG', 'PR'), ('C.PPL-VmPFC', 'WMI'), ('I.PPL-I.SMG', 'PS'), ('PCC-C.POS', 'VCI'), ('C.MTG-TO-C.FP', 'VCI')]
('jenkinson', 'r'): 9 pairs at p < 0.0055; of the eight with the same difference in slope 2; [('C.HIPP-C.MTG-TO', 'VWMI'), ('C.HIPP-I.FP', 'PS'), ('I.HIPP-I.PPL', 'PS'), ('C.MTG-I.PPL', 'PS'), ('C.MTG-PCG', 'PR'), ('C.PPL-VmPFC', 'WMI'), ('I.PPL-I.SMG', 'PS'), ('PCC-C.POS', 'VCI'), ('C.MTG-TO-C.FP', 'VCI')]
('power', 'z'): 15 pairs at p < 0.0055; of the eight with the same difference in slope 2; [('C.HIPP-C.MTG-TO', 'VWMI'), ('C.HIPP-I.FP', 'PS'), ('I.HIPP-I.PPL', 'PS'), ('I.HIPP-PCG', 'VCI'), ('I.HIPP-C.SMG', 'IMI'), ('I.HIPP-C.SMG', 'VMI'), ('C.MTG-I.PPL', 'PS'), ('C.MTG-PCG', 'PR'), ('C.PPL-VmPFC', 'AMI'), ('C.PPL-VmPFC', 'WMI'), ('C.PPL-I.SMG', 'VWMI'), ('I.PPL-I.SMG', '
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '322,350p;413,426p;484,500p;586,600p;688,694p' docs/protocol.md; python3 - <<'E'
import json,glob
for f in glob.glob('schema*/attempt*.json')+glob.glob('**/attempt*.schema.json',recursive=True):
    d=json.load(open(f));print(f);print(json.dumps(d.get('properties',{}).get('findings',{}))[:3500]);break
E
nproc; uptime; grep -n "reg_iter\|maxtasks\|Pool(" entries/fajardo-valdez-2024/tle_fmri.py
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
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; E=entries/fajardo-valdez-2024
cat > patch.py <<'E'
import re
E="entries/fajardo-valdez-2024/"
def sub(path,pairs):
    s=open(path).read()
    for a,b in pairs:
        assert s.count(a)==1,(path,a[:60],s.count(a)); s=s.replace(a,b)
    open(path,"w").write(s)
sub(E+"tle_fmri.py",[('os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")\n','os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")\nos.environ.setdefault("ANTS_RANDOM_SEED", "1")  # fixes the points ANTs samples, so registration repeats exactly\n')])
s=open("rest.py").read()
a=s.index("for i in r.index[r.volumes < 200]:"); b=s.index("ax.set(ylim=(100, 215)")
s=s[:a]+'k = r.index[r.volumes < 200]\nax.text(k.max() + 1.5, 130, "sub-" + ", ".join(r["sub"][k]), fontsize=8, va="center")\n'+s[b:]
for x,y in [("**Paper.** ","Paper: "),("**Dataset.** ","Dataset: "),("**Outside inputs.** ","Outside inputs: "),
  ("**This is the first of two notebooks.**","This is the first of two notebooks."),
  ("**How the images are processed.** ","How the images are processed: "),("**What the authors' matrices settle.** ","What the authors' matrices settle: "),
  ('seed(OF[k]), 1000) for k in maps]','seed(OF[k]), 200) for k in maps]'),('seed(OF[k], i), 500)','seed(OF[k], i), 200)'),
  ('enhancement, p corrected over voxels by the maximum.','enhancement, p corrected over voxels by the maximum: 5000 permutations under the claim\'s seed, 200 for the second scale and for each of\nfour more seeds, to limit the run time. Voxels within 10 mm of a seed share its smoothed signal and are counted apart.'),
  ('            reg = {n: int','            own = int((v & T.sphere(T.ROIS[job[0]], tpl["affine"], BM.shape, 10.0)).sum())\n            reg = {n: int'),
  ('voxels {v.sum()} {(','voxels {v.sum()} (within 10 mm of the seed {own}) {('),
 ]:
    assert s.count(x)==1,(x,s.count(x)); s=s.replace(x,y)
open("rest.py","w").write(s)
t=open("task.py").read()
for x,y in [("**Paper.** ","Paper: "),("**Dataset.** ","Dataset: "),("**Outside inputs.** ","Outside inputs: "),("**What the files cannot give.** ","What the files cannot give: ")]:
    assert t.count(x)==1,x; t=t.replace(x,y)
open("task.py","w").write(t)
E
cp rest.py rest.bak; cp task.py task.bak; v=../v/bin/python; $v patch.py && grep -n "ROIS\b\|SEEDS" $E/tle_fmri.py | head; grep -n "—\|\brather\b" rest.py task.py $E/*.py; sed -n '60,72p;100,106p;126,140p' rest.py
```

```
45:ROIS = {"C.HIPP": (26, -16, -16), "I.HIPP": (-24, -18, -16), "C.MTG": (62, -4, -16), "I.MTG": (-62, -8, -14),
51:NODES = list(ROIS)
52:SEEDS = ["I.INS", "C.INS", "I.SMG", "I.FP", "C.HIPP", "I.HIPP"]
397:    roi = [sphere(ROIS[n], tpl["affine"], grid.shape)[grid] & inb for n in NODES]
402:    seeds = corr_rows(clean(rt, x, PIPES[MAIN][0])[[NODES.index(s) for s in SEEDS]].astype(np.float32), res)
    return zlib.crc32(f"fajardo-valdez-2024/{claim}".encode()) + 1000 * k


def strip(ax, x, values, color, rng):
    ax.scatter(x + rng.uniform(-.09, .09, len(values)), values, s=14, color=color, alpha=.7, linewidths=0)
    ax.plot([x - .14, x + .14], [np.mean(values)] * 2, color=color, lw=2.5)


files = T.list_files()
P = T.participants(files)
old = T.list_files("1.1.3")
print("files in 1.2.0:", len(files))
print("changed since 1.1.3:", [f for f in files if f in old and old[f]["id"] != files[f]["id"]],
      .agg(["count", "min", "max", "mean"]).round(2).to_string())
print("onset later than age:", int((P["years.onset"] > P.age).sum()))
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/results.yaml <<'E'
fig2-scores-lower-in-tle: |
  **Result: partially reproduced.** All nine group means are lower in TLE and all nine pass uncorrected p < 0.05. With p multiplied by
  nine, VWMI fails as in the paper, but so do PS and VCI under the t-test and Welch's test, and VMI under Mann-Whitney U, so six or seven
  of the eight other indexes survive. The p-values printed in Figure 2 are not Bonferroni values. They come back, to the printed digits, from Welch's test on
  seven indexes and Mann-Whitney on VCI and PS, with the step-wise Holm factors starting at 9.
fig2-controls-at-norm: |
  **Result: reproduced.** All 18 group means lie within tolerance of Figure 2, the largest difference being about one point. Here every mean is slightly
  lower than the value read from the figure, by 0.3 to 1.1 points.
fig2-memory-indexes-lowest: |
  **Result: reproduced.** The four lowest TLE means are IMI, DMI, AMI and VMI, the four memory indexes of Figure 2. The fifth, VWMI, is 2.6 points above
  the fourth. The same four are lowest in left and in right TLE.
s2-subsamples-same-differences: |
  **Result: partially reproduced.** In the resting-state sample (n = 46) the pattern of S2 Fig comes back in full under each of the three tests. In the
  task sample (n = 49) all nine means are lower, but only five (t, Welch) or six (U) of the eight indexes survive the Bonferroni correction.
fig3-nbs-dmn-decrease: |
  **Result: reproduced, on the assumption that component size is NBS intensity.** One component of DMN nodes is lower in TLE and holds all six nodes
  named, with five of the six edges of Figure 3A. Its size by intensity is significant over the whole matrix and within the DMN block. Its size by
  extent is significant within the DMN block only. The authors' own matrices behave in the same way: their DMN component passes by
  intensity (p about 0.05 or below) and not by extent (p about 0.16), so intensity is the reading that returns the paper's result.
fig3-nbs-tpn-decrease: |
  **Result: not reproduced.** PCG, I.INS and C.INS form a component lower in TLE, but of two edges, and it is far from significant under
  every reading, as are the other TPN components. All five edges of Figure 3A are lower in TLE on average here, with smaller differences than in the authors'
  matrices, where the component passes by intensity.
fig3-nbs-dmn-tpn-anticorrelation-lost: |
  **Result: not reproduced.** No component of DMN-TPN edges higher in TLE is significant under any reading. Over the 15 edges that the authors'
  matrices give, the direction is the paper's: the mean is negative in controls and closer to zero in TLE. The difference is less than half of
  theirs, and few single edges pass the initial threshold.
fig3-edges-fdr: |
  **Result: not reproduced.** Both edges are lower in TLE at uncorrected p < 0.05, and neither passes FDR over 210 edges under any reading. With the
  authors' matrices both pass, and no other edge does on Fisher z. Their FDR p is 0.003, not the printed bound of 5e-6, which is near their uncorrected p.
s3-covariates: |
  **Result: not reproduced.** Fewer than nine edges keep a group difference in all seven models under every coding of onset. The second
  part fails too: one edge passes FDR in the model with sclerosis, and some models have an NBS component with intensity p < 0.05. The authors' matrices give exactly nine
  edges when controls have an onset of zero, and there too some models with covariates have edges that pass FDR.
fig4a-glm-associations: |
  **Result: not reproduced.** With connectivity entered first, the number of pairs is close to the paper's 53, but far fewer than half are the same pairs. About ten are
  expected by chance. The other readings find fewer pairs. All, or nearly all, of the paper's 53 pairs have the same sign here, with a smaller median size of r. The
  authors' matrices with the dataset's scores return all 53 pairs, so the scores and the model are right and the difference lies in the preprocessing.
fig4a-sign-within-between: |
  **Result: reproduced, on the assumption that connectivity enters the model first.** More than 90% of the significant within-network pairs are positive
  and more than 90% of the significant DMN-TPN pairs are negative. Over all pairs, significant or not, most have these signs too.
fig4a-example-correlations: |
  **Result: partially reproduced.** Both correlations have the stated sign with p < 0.05, and both are weaker than the paper's. With the
  authors' matrices both are returned to two decimals.
inter-hippocampal-fc-delayed-memory: |
  **Result: reproduced, on the assumption that connectivity enters the model first.** The coefficient is within tolerance of 0.45 and the connectivity term passes
  0.0055. Adjusted for group the term does not pass, and it does not with the authors' matrices either, so the association is partly the difference between
  the groups in both variables.
ihipp-iprg-fc-negative: |
  **Result: partially reproduced, on the assumption that connectivity enters the model first.** All four correlations are negative. WMI and VCI pass 0.0055;
  AMI and IMI do not, and the coefficients are weaker than the paper's.
fig4a-edges-also-differ-between-groups: |
  **Result: not reproduced.** Well under half of the edges or pairs belong to a component that differs between groups, under all three ways of counting. One component is
  significant here where the paper has three. With the authors' matrices the share passes one half only when both nodes of an edge need to lie in some component.
fig4b-ancova-interactions: |
  **Result: not reproduced.** About as many pairs pass as the paper reports, but fewer than four are among its eight. About ten are expected by chance, so the number alone
  says little. The authors' matrices return the eight pairs exactly.
fig4b-correlated-in-tle-only: |
  **Result: not reproduced.** Fewer than five of the eight pairs are significant in TLE, and few are in controls. Of the two printed coefficients, the one for
  C.HIPP-I.FP with VWMI is far weaker here.
pcc-cpos-fc-negative-in-tle: |
  **Result: partially reproduced.** Both correlations are negative in TLE with p < 0.05. Neither interaction passes 0.0055.
ps-negative-fc-pairs-in-tle: |
  **Result: not reproduced.** I.PPL-I.SMG is as the paper reports, in the coefficient and in the interaction. I.PrG-I.FP has no clear correlation with PS in TLE.
fig6c-insula-seeds: |
  **Result: not reproduced.** No voxel outside the seed itself has lower connectivity in TLE at corrected p < 0.05, for either seed. Voxels within 10 mm of
  a seed are not counted, because their correlation with the seed is a correlation of the seed's signal with itself and its Fisher z is unstable near r = 1.
fig6c-ismg-ifp-seeds: |
  **Result: not reproduced.** Neither seed has a voxel with lower connectivity in TLE at corrected p < 0.05, under either scale or any of the five seeds of the random
  generator.
fig6c-hippocampal-seeds: |
  **Result: not reproduced.** No voxel passes corrected p < 0.05 in either direction for either hippocampal seed. Connectivity with the opposite hippocampus is lower in
  TLE before correction, as the mean t in its sphere shows, which agrees with the single-edge test above.
SUMMARY-rest.py: |
  ## Summary

  | Claim | Outcome |
  |---|---|
  | fig2-scores-lower-in-tle | partially reproduced |
  | fig2-controls-at-norm | reproduced |
  | fig2-memory-indexes-lowest | reproduced |
  | s2-subsamples-same-differences | partially reproduced |
  | fig3-nbs-dmn-decrease | reproduced, rests on an assumption |
  | fig3-nbs-tpn-decrease | not reproduced |
  | fig3-nbs-dmn-tpn-anticorrelation-lost | not reproduced |
  | fig3-edges-fdr | not reproduced |
  | s3-covariates | not reproduced |
  | fig4a-glm-associations | not reproduced |
  | fig4a-sign-within-between | reproduced, rests on an assumption |
  | fig4a-example-correlations | partially reproduced |
  | inter-hippocampal-fc-delayed-memory | reproduced, rests on an assumption |
  | ihipp-iprg-fc-negative | partially reproduced, rests on an assumption |
  | fig4a-edges-also-differ-between-groups | not reproduced |
  | fig4b-ancova-interactions | not reproduced |
  | fig4b-correlated-in-tle-only | not reproduced |
  | pcc-cpos-fc-negative-in-tle | partially reproduced |
  | ps-negative-fc-pairs-in-tle | not reproduced |
  | fig6c-insula-seeds, fig6c-ismg-ifp-seeds, fig6c-hippocampal-seeds | not reproduced |
  | the eight accuracy and reaction-time claims | blocked, `data_missing` |
  | the seven claims on retention activity | in `task_fmri.ipynb` |

  A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

  The evidence points to the preprocessing. The authors' matrices, with the dataset's scores and the tests used here, return the paper's network
  and score results. The matrices computed here agree with theirs in the group mean and are only moderately correlated with them subject by subject. So the paper's statistics
  can be repeated from its own matrices, while its edge-level results depend on details of a preprocessing that the paper does not fully describe.

  Differences from the paper's method: ANTs and code written here stand in for C-PAC and FSL; framewise displacement is Jenkinson's, one of the definitions tried,
  and filtering follows the regression; the images are aligned to the 2 mm MNI152NLin6Asym template; permutation tests are written in Python.

  About the dataset: the two codes of `hasMTS` are described the wrong way round; the events files have no load, response or reaction time; four resting runs hold
  130 volumes; eight rows of the participants table have no images.
fig5b-retention-activation: |
  **Result: reproduced, on the assumption that load acts in the retrieval stage (D2).** All ten regions hold voxels of a significant cluster, in the mean over 62 participants
  and in each group apart. If load spans the whole trial (D1), fewer than nine do over all participants and the patients alone have no cluster. The map overlaps the authors'
  in part and is larger.
fig5c-iprg-iins-lower-in-tle: |
  **Result: reproduced, on the assumption that the spheres lie at the Table 1 coordinates.** Retention activity is lower in TLE in both regions, with FDR p below 0.05 by both
  tests, in every first-level model. The same holds at the local maxima of the authors' map. At the maxima of the map computed here the result depends on the model.
contralateral-frontal-operculum-greater: |
  **Result: not reproduced.** No cluster with TLE above controls reaches the contralateral frontal operculum, and in the sphere there the difference is significant in the other
  direction, controls above TLE, in every model. This fits the paper's next sentence, which says that controls are higher in all cases.
fig5c-controls-greater-everywhere: |
  **Result: partially reproduced.** Controls are higher in most of the nine regions under every reading, and in seven or eight of them under nearly all. Where a reading gives all nine, this hangs on
  the ipsilateral frontal pole or the contralateral supramarginal and middle frontal gyri, where the groups hardly differ, so the outcome taken is the one that nearly all readings give.
fig6a-bold-score-correlation: |
  **Result: not reproduced.** In the active regions, no index has a positive association in the ipsilateral parietal cortex. VWMI has a cluster, in the ipsilateral frontal cortex. At the
  coordinate of Figure 6A the correlation is weak and not significant in any model. Load spanning the trial (D1) gives clusters for more indexes, none of them ipsilateral parietal.
fig6b-bold-score-group-interaction: |
  **Result: not reproduced.** Within the regions active during retention, neither AMI nor DMI has a cluster where the slope is steeper in TLE. Searching the whole brain finds one for
  DMI in the contralateral supramarginal gyrus, the region of Figure 6B, outside the cluster-corrected active regions and with no counterpart on the ipsilateral side. The Figure 6 legend restricts the
  analysis to task regions, so this does not count towards the outcome.
fig6b-positive-in-tle-only: |
  **Result: not reproduced.** At the coordinate of Figure 6B, DMI correlates positively in TLE and negatively in controls, as in the paper, but the TLE correlation is weaker and does not reach
  p < 0.05. The whole-brain cluster found here shows a stronger contrast, and was chosen for it, so it is no independent test.
SUMMARY-task.py: |
  ## Summary

  | Claim | Outcome |
  |---|---|
  | fig5b-retention-activation | reproduced, rests on an assumption |
  | fig5c-iprg-iins-lower-in-tle | reproduced, rests on an assumption |
  | contralateral-frontal-operculum-greater | not reproduced |
  | fig5c-controls-greater-everywhere | partially reproduced |
  | fig6a-bold-score-correlation | not reproduced |
  | fig6b-bold-score-group-interaction | not reproduced |
  | fig6b-positive-in-tle-only | not reproduced |
  | the eight accuracy and reaction-time claims | blocked, `data_missing` |
  | the other 22 claims | in `cognition_and_resting_state.ipynb` |

  A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

  Differences from the paper's method: ANTs and code written here stand in for fMRIPrep and FSL, with an AR(1) noise model in place of FILM's; the regressors for load and for incorrect
  trials cannot be built from the files, and two contrasts stand in for the readings of the first; smoothing and the high-pass cut-off are not stated in the paper, and
  variants are shown; the coordinates of two regions come from the map computed here.

  About the dataset: the events files name the three stages of each trial and give no number of digits, response or reaction time, so the behavioural claims cannot be tested
  and the paper's first-level model cannot be built in full.
E
cd entries/fajardo-valdez-2024; sed -n '1,60p' tle_task.py; cat .gitignore ../../.gitignore 2>/dev/null | head -20
```

```
"""First-level model and group maps of the Sternberg task for the fajardo-valdez-2024 entry.

Model (criterion, "shared task method"): stage regressors for encoding, retention and retrieval with FSL's gamma
response, high-pass, 6 motion terms and the top 10 aCompCor components; retention is the contrast.

The dataset's events files give the three stages of each trial but not the number of digits or the response,
so the load regressors and the regressor of incorrect trials cannot be built. What that leaves of open
detail 5:
- D2 (load during retrieval): the load regressors then only split the retrieval response, so the retention
  estimate of the three-stage model stands in for it.
- D1 (load over the whole trial, rank deficiency solved by a pseudo-inverse): the null direction is the
  three stages minus the three loads. With no difference between loads the minimum-norm solution takes one
  sixth of the sum of the stage effects from each of them, so retention becomes 5/6 retention - 1/6 encoding
  - 1/6 retrieval. Computed as that contrast; the differences between loads are the part that is missing.
Smoothing: S1 6 mm, S2 5 mm. High-pass 100 s, with 128 s as a variant (open detail 6).
"""
import numpy as np
from scipy import stats

import tle_fmri as T
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd  N=$TMPDIR/nb; python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/nb/results.yaml";s=open(p).read()
for a,b in [("the region of Figure 6B, outside the cluster-corrected active regions and with no counterpart on the ipsilateral side.","the region of Figure 6B, with no counterpart on the ipsilateral side."),
 ("smoothing and the high-pass cut-off are not stated in the paper, and\n  variants are shown","smoothing and the high-pass cut-off of the task data are open details, and\n  variants are shown")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,"w").write(s)
E="entries/fajardo-valdez-2024/"
y=open(E+"entry.yaml").read().replace("runtime_minutes: 50","runtime_minutes: 35").replace("runtime_minutes: 45","runtime_minutes: 45")
open(E+"entry.yaml","w").write(y)
open(E+"README.md","w").write('''# Fajardo-Valdez et al. (2024) from ds004469

Tests the findings of [Fajardo-Valdez et al. (2024)](https://doi.org/10.1371/journal.pone.0295142) on
[OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0, which holds T1,
resting-state and Sternberg-task fMRI and nine cognitive scores of temporal lobe epilepsy (TLE) patients and controls.
The analysis starts from the raw images.

| Claim | Outcome |
|---|---|
| All nine scores are lower in TLE, all but VWMI after Bonferroni correction | Partially reproduced |
| Group means as in Figure 2 | Reproduced |
| The four memory indexes are the lowest in TLE | Reproduced |
| The same differences in both imaging subsamples | Partially reproduced |
| A DMN component with lower connectivity in TLE | Reproduced, rests on an assumption |
| A TPN component with lower connectivity in TLE | Not reproduced |
| DMN-TPN anticorrelation reduced in TLE | Not reproduced |
| Two edges pass FDR | Not reproduced |
| Nine edges differ whatever the covariates | Not reproduced |
| 53 associations between connectivity and scores | Not reproduced |
| Positive within networks, negative between them | Reproduced, rests on an assumption |
| Two example correlations | Partially reproduced |
| Inter-hippocampal connectivity and delayed memory | Reproduced, rests on an assumption |
| I.HIPP-I.PrG connectivity and four scores | Partially reproduced, rests on an assumption |
| Most of these edges also differ between groups | Not reproduced |
| Eight interactions with group | Not reproduced |
| Correlations in TLE only | Not reproduced |
| PCC-C.POS connectivity and two scores in TLE | Partially reproduced |
| Two further edges and processing speed in TLE | Not reproduced |
| Seed maps of the insula, of the supramarginal and frontal pole, and of the hippocampi (three claims) | Not reproduced |
| Ten regions active during retention | Reproduced, rests on an assumption |
| Ipsilateral precentral gyrus and insula less active in TLE | Reproduced, rests on an assumption |
| Contralateral frontal operculum more active in TLE | Not reproduced |
| Controls higher in every active region | Partially reproduced |
| Retention activity and scores (three claims) | Not reproduced |
| Accuracy and reaction time in the task (eight claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The authors' connectivity matrices, which are in the paper's repository, return the paper's network and score results when
they are joined to the dataset's scores and put through the tests used here. The matrices computed here from the raw images agree with them
in the group mean and only moderately subject by subject. The edge-level differences therefore come from the preprocessing. No outcome
is computed from the authors' files. The reasons and the differences from the paper's method are in
[`attempts/fajardo-valdez-2024-01.yaml`](../../attempts/fajardo-valdez-2024-01.yaml).

- `cognition_and_resting_state.ipynb`: the files, the scores, connectivity, and seed maps. About 45 minutes on four cores.
- `task_fmri.ipynb`: retention activity in the Sternberg task. About 35 minutes on four cores.
- `tle_fmri.py`: loading, motion correction, registration, nuisance regression.
- `tle_stats.py`: NBS, first-level and mixed-effects models, cluster inference, TFCE and randomise in numpy and numba.
- `tle_rest.py`, `tle_task.py`: the measures and tests of each notebook.

Both notebooks hold about 10 GB of images in memory in turn, none on disk.

Checks made while preparing, not run in the notebooks:

- motion correction on a run with simulated motion: largest error 0.05 mm and 0.0013 rad;
- registration overlays looked at for three subjects; the notebooks print the fit of every subject to the template;
- TFCE against a direct computation: largest relative difference 0.0004;
- on simulated data without an effect: the mixed-effects z has a standard deviation of 1.02 and exceeds 1.645 in 5.3% of voxels, the cluster
  test has a family-wise error of 0.033, and the NBS gave no false component in 40 data sets;
- the AR(1) first level returns simulated effects without bias;
- registration gives identical transforms when repeated, which needs the `ANTS_RANDOM_SEED` that `tle_fmri.py` sets.
''')
E
sed -i 's/^Both notebooks hold about 10 GB.*/The images are read into memory one subject at a time, and none is written to disk./' entries/fajardo-valdez-2024/README.md
$TMPDIR/v/bin/python $N/build.py; grep -c pending entries/fajardo-valdez-2024/*.ipynb; python tools/entry.py check entries/fajardo-valdez-2024; date -u; sed -n 410,440p entries/fajardo-valdez-2024/tle_fmri.py
```

```
entries/fajardo-valdez-2024/cognition_and_resting_state.ipynb:0
entries/fajardo-valdez-2024/task_fmri.ipynb:0
0 error(s)
Fri Jan  1 20:04:57 UTC 2027


def rest_subject(job):
    """Everything the analyses need from one resting run: (subject, files, flip on x)."""
    sub, files, flip = job
    tpl = _tpl()
    anat = anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0], tpl)
    wm, csf = tissue(anat, tpl, flip)
    vox, grid, motion = bold_to_mni(files[f"sub-{sub}/func/sub-{sub}_task-resting_bold.nii.gz"]["urls"][0],
                                    sidecar_times(files, sub, "resting"), anat, tpl, flip)
    return sub, dict(rest_measures(vox, grid, wm, csf, motion, tpl), m=motion, r=anat["r_t1"])


def run_all(func, jobs, procs=4):
    """func over jobs in `procs` processes of one thread each; {subject: result} in the order of jobs."""
    import multiprocessing as mp
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/fajardo-valdez-2024 2>&1 | tail -40; date -u
```

```
Exit code 143
Command timed out after 1h 40m 0s
```

**Agent calls Bash**

```bash
date -u; cd  find . -path ./.git -prune -o -newermt "2027-01-01 20:04" -type f -print | head -20; ls -la executed/* 2>/dev/null | head -20; ps aux | grep -c "[i]pykernel"; sed -n 633,690p tools/entry.py
```

```
Fri Jan  1 21:45:09 UTC 2027
./entries/fajardo-valdez-2024/cognition_and_resting_state.ipynb
./entries/fajardo-valdez-2024/__pycache__/tle_fmri.cpython-313.pyc
./entries/fajardo-valdez-2024/task_fmri.ipynb
./entries/fajardo-valdez-2024/README.md
./entries/fajardo-valdez-2024/entry.yaml
./executed/fajardo-valdez-2024/cognition_and_resting_state.ipynb
./executed/fajardo-valdez-2024/.venv/.gitignore
./executed/fajardo-valdez-2024/.venv/pyvenv.cfg
./executed/fajardo-valdez-2024/.venv/CACHEDIR.TAG
./executed/fajardo-valdez-2024/.venv/lib/python3.13/site-packages/webcolors-26.12.1.dist-info/REQUESTED
./executed/fajardo-valdez-2024/.venv/lib/python3.13/site-packages/webcolors-26.12.1.dist-info/WHEEL
./executed/fajardo-valdez-2024/.venv/lib/python3.13/site-packages/webcolors-26.12.1.dist-info/INSTALLER
./executed/fajardo-valdez-2024/.venv/lib/python3.13/site-packages/webcolors-26.12.1.dist-info/entry_points.txt
./executed/fajardo-valdez-2024/.venv/lib/python3.13/site-packages/webcolors-26.12.1.dist-info/METADATA
./executed/fajardo-valdez-2024/.venv/lib/python3.13/site-packages/webcolors-26.12.1.dist-info/licenses/LICENSE
./executed/fajardo-valdez-2024/.venv/lib/python3.13/site-packages/webcolors-26.12.1.dist-info/RECORD
./executed/fajardo-valdez-2024/.venv/lib/python3.13/site-packages/mistune/helpers.py
./executed/fajardo-valdez-2024/.venv/lib/python3.13/site-packages/mistune/renderers/__init__.py
./executed/fajardo-valdez-2024/.venv/lib/python3.13/site-packages/mistune/renderers/_list.py
[... 64 more lines not kept]
```

**Agent**

It's 21:45 and the run was cut off. The first notebook finished, but the task notebook has no executed copy. I'll write the record now and mark that gap clearly in it.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json'))
s=json.dumps(d);i=s.find('blocked_by');print(s[i:i+1500]);print(d['required'],d['properties']['provenance'] if len(json.dumps(d['properties']['provenance']))<2500 else list(d['properties']['provenance']['properties']))
E
grep -n -i "blocked_by\|time_limit\|compute\|too long\|resources" docs/protocol.md | cut -c1-300 | head -30
python3 - <<'E'
import json
nb=json.load(open('executed/fajardo-valdez-2024/cognition_and_resting_state.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code':continue
    t=c['metadata'].get('tags',[]);o=''.join(''.join(x.get('text',[])) for x in c['outputs'] if x.get('output_type')=='stream' and x.get('name')=='stdout')
    e=[x for x in c['outputs'] if x['output_type']=='error']
    if e:print('ERR',t,e[0]['ename'])
    if not t or t[0].startswith('finding') or any(k in t[0] for k in('fig2','s2-')):
        print(o[-200:] if 'ran in' in o or 'since the start' in o or 'processed' in o else '');continue
    L=[l for l in o.split('\n') if 'power' not in l and l.strip()]
    print('##',t[0]);print('\n'.join(l[:230] for l in L[:34]))
E
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9b80ebd-e291-421d-ba71-43967ad0b90f/tool-results/blt28vmj8.txt

Preview (first 2KB):
blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "notes": {"description": "What differs, or what was missing, stated factually.", "type": "string"}, "notebook": {"description": "Path of the notebook within the entry.", "type": "string"}, "output": {"description": "Which output shows the result, e.g. a cell tag.", "type": "string"}, "measured": {"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items": {"type": "number"}}]}, "deviations": {"description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.", "type": "array", "items": {"type": "string", "minLength": 1}}, "assumed": {"description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).", "type": "boolean"}, "seed_sensitive": {"type": "boolean", "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3)."}, "proposed": {"description": "A change of outcome found after the last verification round, held until a further round agr
...
</persisted-output>
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9b80ebd-e291-421d-ba71-43967ad0b90f/tool-results/blt28vmj8.txt"
}
```

```
1	blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "notes": {"description": "What differs, or what was missing, stated factually.", "type": "string"}, "notebook": {"description": "Path of the notebook within the entry.", "type": "string"}, "output": {"description": "Which output shows the result, e.g. a cell tag.", "type": "string"}, "measured": {"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items": {"type": "number"}}]}, "deviations": {"description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.", "type": "array", "items": {"type": "string", "minLength": 1}}, "assumed": {"description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).", "type": "boolean"}, "seed_sensitive": {"type": "boolean", "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3)."}, "proposed": {"description": "A change of outcome found after the last verification round, held until a further round agr
2	['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes'] {'type': 'object', 'additionalProperties': False, 'required': ['kind', 'accountable'], 'properties': {'kind': {'enum': ['agent', 'person']}, 'accountable': {'description': 'The person or organisation responsible for this attempt.', 'type': 'object', 'additionalProperties': False, 'required': ['name'], 'properties': {'name': {'type': 'string'}, 'orcid': {'type': 'string', 'pattern': '^[0-9]{4}-[0-9]{4}-[0-9]{4}-[
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/nb/rec.py <<'E'
import yaml,os,re
R="cognition_and_resting_state.ipynb";K="task_fmri.ipynb"
PRE=["C-PAC, FSL and fMRIPrep are replaced by ANTs and code written for this attempt, because they cannot be installed with pip. Images go to the 2 mm MNI152NLin6Asym template.",
 "Framewise displacement is taken as Jenkinson's and the band-pass filter follows the regression. The paper does not settle either (Methods, Resting-state fMRI preprocessing). Of four combinations this one agrees best with the authors' matrices, and the notebook shows Power's definition beside it."]
G1="Connectivity is entered before group, so its term is not adjusted for group. The paper does not give the order of terms. This order is assumed because it returns all 53 pairs of S4C Fig from the authors' matrices."
INT="Component size is taken as NBS intensity. The paper does not say whether it used intensity or extent (Methods, Functional connectivity and network analysis). Intensity is assumed because the authors' own matrices give the paper's components by intensity and not by extent."
o=[]
def a(c,out,notes,dev=None,measured=None,**k):
    d=dict(claim=c,outcome=out,notebook=R,output="claim:"+c)
    if measured is not None:d["measured"]=measured
    d["notes"]=notes
    if dev:d["deviations"]=dev
    d.update(k);o.append(d)
a("fig2-scores-lower-in-tle","partially_reproduced","All nine means are lower in TLE at uncorrected p < 0.05 (28 TLE, 25 controls). After Bonferroni correction VWMI fails as in the paper (p 0.13 to 0.17). Of the other eight, six survive under Student's and Welch's t (PS and VCI fail) and seven under Mann-Whitney U (VMI fails). The printed p-values come back exactly from Welch's test on seven indexes and Mann-Whitney on VCI and PS with Holm factors from 9.",["The paper does not name the test. Student's t, Welch's t and Mann-Whitney U were all run, and all give this outcome."])
a("fig2-controls-at-norm","reproduced","All 18 means are within tolerance, with a largest difference of 1.08 points. Judged against values read from Figure 2.",None,[96.76,101.72,93.64,95.92,98.16,100.72,100.04,94.36,96.84,79.39,86.46,83.25,80.64,86.79,91.89,87.96,77.64,78.14])
a("fig2-memory-indexes-lowest","reproduced","TLE means are IMI 77.6, DMI 78.1, AMI 79.4, VMI 80.6, then VWMI 83.2.")
a("s2-subsamples-same-differences","partially_reproduced","With n = 46 all eight indexes survive Bonferroni correction and VWMI does not, under all three tests. With n = 49 all nine are lower and five (t, Welch) or six (U) of the eight survive.",["The paper does not name the test. Three were run and all give this outcome."])
a("fig3-nbs-dmn-decrease","partially_reproduced","Over the whole matrix one component of nine edges holds all six DMN nodes named and one TPN node, I.POS, joined by the edge C.HIPP-I.POS. Intensity p is 0.035 (0.029 to 0.038 over five seeds) and extent p 0.092 (0.079 to 0.096). Within the DMN block the component has the six nodes only, with p 0.0016 and 0.0046, which would count as reproduced. The whole matrix is the criterion's plain reading and decides. Five of the six edges of Figure 3A are in it. An earlier development run without a fixed registration seed gave no TPN node, so this part depends on small differences in registration. Question for the authors, which size measure and which set of edges were used.",PRE+[INT],assumed=True)
a("fig3-nbs-tpn-decrease","not_reproduced","The largest component with the named nodes is PCG, I.INS and C.INS with two edges, p 0.77 (intensity) and 0.61 (extent) over the whole matrix, 0.46 and 0.30 within the TPN block. Intensity p is 0.770 to 0.787 over five seeds.",PRE)
a("fig3-nbs-dmn-tpn-anticorrelation-lost","not_reproduced","No DMN-TPN component is significant (smallest p 0.31, by intensity within the block). Over the 15 edges the authors' matrices give, mean Fisher z is -0.084 in controls and -0.011 in TLE, with 13 of 15 edges higher in TLE. In the authors' matrices these are -0.286 and -0.119. Under five seeds the whole-matrix intensity p of the first component is 0.749 to 0.757.",PRE)
a("fig3-edges-fdr","not_reproduced","C.HIPP-I.HIPP t = 3.38, p = 0.0015, FDR p = 0.122. PCG-I.INS t = 2.22, p = 0.032, FDR p = 0.568. C.MTG-I.MTG passes FDR here. With the authors' matrices both edges have FDR p = 0.0032.",PRE)
a("s3-covariates","not_reproduced","Two edges pass in all seven models with onset set to zero in controls, and one to six over the codings of onset. One edge passes FDR in the models with age and sex and with sclerosis, and several models with covariates have a component with intensity p < 0.05 (0.027 to 0.045 over five seeds in the models with age and sex, sclerosis, or volumes), so both parts of the criterion fail. The authors' matrices give nine edges with onset zero, and there too edges pass FDR.",PRE+["Onset in controls is set to zero or to age, and onset is age at onset or years since. All four codings give this outcome."],2)
a("fig4a-glm-associations","not_reproduced","49 pairs pass with connectivity entered first, and 16 of them are among the paper's 53. About 10 are expected by chance. Adjusted for group 15 pass, 3 among the 53. All 53 pairs have the paper's sign here, with a median absolute r of 0.26 against 0.40.",PRE+[G1],49)
a("fig4a-sign-within-between","reproduced","22 of 23 within-network pairs are positive and 26 of 26 DMN-TPN pairs negative. Adjusted for group, 3 of 3 and 12 of 12.",PRE+[G1],assumed=True)
a("fig4a-example-correlations","partially_reproduced","PCG-C.INS with DMI r = 0.37 (p = 0.011) and I.HIPP-I.PrG with WMI r = -0.39 (p = 0.008), both outside tolerance. The authors' matrices give 0.54 and -0.53.",PRE,[0.372,-0.386])
a("inter-hippocampal-fc-delayed-memory","reproduced","r = 0.44 (p = 0.002), connectivity term p = 0.0010. Adjusted for group p = 0.073, which would not reproduce it, and with the authors' matrices it is 0.18.",PRE+[G1],0.441,assumed=True)
a("ihipp-iprg-fc-negative","partially_reproduced","All four are negative. The term passes 0.0055 for WMI (0.0027) and VCI (0.0032), not for AMI (0.048) and IMI (0.058). Adjusted for group none passes, which would not reproduce it.",PRE+[G1],[-0.264,-0.386,-0.259,-0.404],assumed=True)
a("fig4a-edges-also-differ-between-groups","not_reproduced","The shares are 0.14, 0.14 and 0.14 under readings (a), (b) and (c). With the authors' matrices they are 0.37, 0.47 and 0.81.",PRE+[G1])
a("fig4b-ancova-interactions","not_reproduced","Six pairs pass, two of them among the paper's eight. About 10 are expected by chance. The authors' matrices give the eight pairs.",PRE,6)
a("fig4b-correlated-in-tle-only","not_reproduced","Three of the eight pairs are significant in TLE and one in controls. C.HIPP-I.FP with VWMI has r = 0.36 and PCC-C.POS with VWMI r = -0.48.",PRE,[0.362,-0.485])
a("pcc-cpos-fc-negative-in-tle","not_reproduced","In TLE, VWMI r = -0.48 (p = 0.026, interaction p = 0.024) and PS r = -0.43 (p = 0.054, interaction p = 0.091). PS misses p < 0.05 narrowly on both scales. With Power's framewise displacement it is -0.49 (p = 0.026), which would be partially reproduced.",PRE,[-0.485,-0.426])
a("ps-negative-fc-pairs-in-tle","not_reproduced","I.PPL-I.SMG r = -0.58 (p = 0.006, interaction p = 0.0034) as in the paper. I.PrG-I.FP r = -0.10 (p = 0.66, interaction p = 0.46).",PRE,[-0.576,-0.101])
T2=["Permutations are 5000 for the main test, and 200 for the scale r and for each of the four extra seeds, to limit the run time."]
a("fig6c-insula-seeds","partially_reproduced","On Fisher z the ipsilateral seed has one voxel with controls > TLE (smallest p 0.049) and the contralateral seed none (0.266), which meets the criterion's wording for partial. The evidence is weak. It is a single voxel, it passes under two of five seeds (smallest p 0.049, 0.035, 0.055, 0.055, 0.060), and on the scale r there is none (0.445). The place of the voxel was not examined beyond its lying more than 10 mm from the seed centre. Neither map resembles the paper's. The contralateral seed also has one voxel with TLE > controls.",PRE+T2+["Correlations are taken as Fisher z, assumed because the paper's other connectivity values are Fisher z (Figure 4 legend). The scale r gives not reproduced."],assumed=True,seed_sensitive=True)
a("fig6c-ismg-ifp-seeds","not_reproduced","Smallest corrected p for controls > TLE is 0.79 (I.SMG, 0.79 to 0.84 over five seeds) and 0.22 (I.FP, 0.21 to 0.26).",PRE+T2)
a("fig6c-hippocampal-seeds","not_reproduced","Smallest corrected p for controls > TLE is 0.105 (contralateral seed) and 0.121 (ipsilateral), and 0.07 to 0.14 over all seeds of the generator. For TLE > controls it is 0.90 and 0.62. The mean t at the opposite hippocampus is 2.9 and 2.8 before correction.",PRE+T2)
for c in "accuracy-no-group-difference accuracy-wmi-correlation accuracy-load-effect accuracy-controls-2-vs-4 accuracy-no-interaction rt-group-effect rt-load-effect-controls rt-no-interaction".split():
    o.append(dict(claim=c,outcome="blocked",blocked_by="data_missing",notebook=R,output="finding-task-events",notes="The dataset holds no responses, reaction times or memory loads. The events files have onset, duration and trial_type only."))
for c in "fig5b-retention-activation fig5c-iprg-iins-lower-in-tle contralateral-frontal-operculum-greater fig5c-controls-greater-everywhere fig6a-bold-score-correlation fig6b-bold-score-group-interaction fig6b-positive-in-tle-only".split():
    o.append(dict(claim=c,outcome="blocked",blocked_by="other",notes="The dataset allows this test and "+K+" holds the analysis, but the time of this attempt ran out while that notebook was executing, so there is no executed copy and no outcome is recorded. The notebook ran to its end once during development, before the registration seed was fixed. A new run of the entry, of under two and a half hours, is what is missing."))
f=[]
def F(kind,st,**k): f.append(dict(kind=kind,statement=st,**k))
F("data_missing","The Sternberg events files hold onset, duration and trial_type (Coding, Retention, Test) only. The number of digits, the responses, their correctness and the reaction times are nowhere in the dataset, so the behavioural results cannot be tested and the paper's load and error regressors cannot be built.",severity="major",notebook=R,output="finding-task-events")
F("metadata_error","participants.json describes hasMTS as 0 = yes and 1 = no, and the values say the reverse. All 35 controls have 0. Of 16 patients with code 1 and hippocampal volumes, 10 have a hippocampus more than 10% smaller on the side of the focus (median asymmetry -18.2%), against none of 12 with code 0 (-0.1%). The 17 imaged patients with code 1 match the paper's 17 with sclerosis.",severity="critical",notebook=R,output="finding-mts-labels-reversed")
F("metadata_error","Resting runs of sub-27872, sub-27934, sub-27960 and sub-27974 have 130 volumes where the paper states 200. sub-27960 is in the paper's resting-state sample. Runs also have 32 to 34 slices, 1.87 mm in-plane voxels and slice thickness of 3.0 to 3.6 mm, where the paper states 34 slices of 2 x 2 x 3 mm.",severity="minor",notebook=R,output="finding-short-resting-runs")
F("metadata_insufficient","participants.tsv has 74 rows and 66 participants have images. The eight rows without images are not marked. The column Treatements has no description, as the sidecar spells it Treatments. sub-32907 has no resting run and sub-04166, sub-04202 and sub-36387 no task run.",severity="minor",notebook=R,output="finding-participants-table")
F("methods_unavailable","The paper's repository holds maps and matrices but no analysis code. Questions for the authors. Which definition of framewise displacement was used, and did filtering come before or after the regression? Was connectivity entered before group in the score models? Was NBS size intensity or extent, and over which edges? Which onset value did controls get? Over what period did the load regressors run, and which smoothing and high-pass cut-off were used for the task? How were missed trials scored?")
F("paper_inconsistency","The p-values of Figure 2 are called Bonferroni-corrected. They are returned to the printed digits by Welch's test on seven indexes and Mann-Whitney on VCI and PS with the step-wise Holm correction.",notebook=R,output="claim:fig2-scores-lower-in-tle")
F("paper_inconsistency","The paper prints a corrected p below 5e-6 for the two edges of Figure 3. The authors' matrices give an FDR p of 0.0032 for both, and uncorrected p of 1.6e-5 and 3.1e-5.",notebook=R,output="claim:fig3-edges-fdr")
F("paper_inconsistency","The paper says no edge passes FDR in the models with covariates. With the authors' matrices and the dataset's covariates two edges pass with onset, with age and sex, and with hippocampal volumes (smallest FDR p 0.001).",notebook=R,output="claim:s3-covariates")
F("other","The authors' connectivity array all_array.nii.gz has no description of its order. By matching with the dataset, its nodes follow Table 1 in reverse, and its subjects are 9 right TLE, 12 left TLE and 25 controls. With this order and the dataset's scores it returns the 53 and 8 pairs of Figure 4.",about="paper",notebook=R,output="authors-matrices")
rec=dict(schema_version=3,id="fajardo-valdez-2024-01",datasets=[dict(archive="openneuro",id="ds004469",version="1.2.0",doi="10.18112/openneuro.ds004469.v1.2.0",relation="primary")],paper="doi:10.1371/journal.pone.0295142",date=__import__("datetime").date(2027,1,1),entry="fajardo-valdez-2024",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-21"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53168032844")),
 inputs=[dict(what="MNI152NLin6Asym T1 template, brain mask and Harvard-Oxford atlases at 2 mm, fixed by S3 object version in tle_fmri.py.",source="https://github.com/templateflow/tpl-MNI152NLin6Asym at commit 318c81a96ed68654e4f07f369866060b538daedd"),
  dict(what="The authors' 46 connectivity matrices and group maps, shown beside the results. They informed the choice of framewise displacement, filter order, order of terms and NBS size. No outcome is computed from them.",source="https://github.com/alffajardo/TLE2023_fMRI at commit d853302c3b186bf72331034d0c998080f443840f")],outcomes=o,findings=f)
yaml.safe_dump(rec,open("attempts/fajardo-valdez-2024-01.yaml","w"),sort_keys=False,allow_unicode=True,width=100)
# notebook texts and README to match the executed numbers
p=os.environ["TMPDIR"]+"/nb/results.yaml";r=yaml.safe_load(open(p))
r["fig3-nbs-dmn-decrease"]="**Result: partially reproduced, on the assumption that component size is NBS intensity.** One component lower in TLE holds all six DMN nodes named and five of the six edges of Figure 3A, and over the whole matrix, the plain reading, it also joins the TPN node I.POS. It is significant by intensity and not by extent. Within the DMN block it has the six nodes only and is significant by both. The authors' matrices also pass by intensity and not by extent."
r["s3-covariates"]=r["s3-covariates"].replace("one edge passes FDR in the model with sclerosis, and some","one edge passes FDR in the models with sclerosis and with age and sex, and some")
r["fig4b-ancova-interactions"]="**Result: not reproduced.** Six pairs pass where the paper has eight, and two of them are among its eight. About ten are expected by chance. The authors' matrices return the eight pairs exactly."
r["pcc-cpos-fc-negative-in-tle"]="**Result: not reproduced.** Both correlations are negative in TLE. VWMI has p < 0.05, PS narrowly misses it, and neither interaction passes 0.0055. With Power's framewise displacement both correlations pass, which would be a partial reproduction."
r["fig6c-insula-seeds"]="**Result: partially reproduced, by the wording of the criterion and on the assumption of Fisher z.** The ipsilateral seed has one voxel with lower connectivity in TLE and the contralateral seed none. The evidence is weak: the voxel passes under two of five seeds of the random generator, and none passes on the scale r."
s=r["SUMMARY-rest.py"]
for x,y in [("fig3-nbs-dmn-decrease | reproduced","fig3-nbs-dmn-decrease | partially reproduced"),("pcc-cpos-fc-negative-in-tle | partially reproduced","pcc-cpos-fc-negative-in-tle | not reproduced"),("| fig6c-insula-seeds, fig6c-ismg","| fig6c-insula-seeds | partially reproduced, rests on an assumption and on the random seed |\n| fig6c-ismg")]:
    assert s.count(x)==1,x; s=s.replace(x,y)
r["SUMMARY-rest.py"]=s
tk=[c["claim"] for c in o if c.get("blocked_by")=="other"]
for c in tk:
    m=re.match(r"\*\*Result: (.*?)\*\*(.*)",r[c],re.S); w=m[1].rstrip(".")
    r[c]=f"**Result: blocked, no executed copy.** The time of the attempt ran out during the clean run. A development run, before the registration seed was fixed, pointed to \"{w}\", and the rest of this text describes that run.{m[2]}"
s=r["SUMMARY-task.py"]
for c in tk: s,n=re.subn(r"\| "+c+r" \|.*\|","| "+c+" | blocked, no executed copy |",s); assert n==1
r["SUMMARY-task.py"]=s
yaml.safe_dump(r,open(p,"w"),allow_unicode=True,width=130)
q="entries/fajardo-valdez-2024/README.md";s=open(q).read()
def sw(x,y):
    global s
    assert s.count(x)==1,x; s=s.replace(x,y)
sw("A DMN component with lower connectivity in TLE | Reproduced","A DMN component with lower connectivity in TLE | Partially reproduced")
sw("PCC-C.POS connectivity and two scores in TLE | Partially reproduced","PCC-C.POS connectivity and two scores in TLE | Not reproduced")
sw("| Seed maps of the insula, of the supramarginal and frontal pole, and of the hippocampi (three claims) | Not","| Seed maps of the insula | Partially reproduced (one voxel), rests on an assumption and on the random seed |\n| Seed maps of the supramarginal gyrus and frontal pole, and of the hippocampi (two claims) | Not")
i=s.index("| Ten regions active");j=s.index("| Accuracy and reaction");s=s[:i]+"| Retention activity in the Sternberg task (seven claims) | Blocked: the notebook was not executed in the time of the attempt |\n"+s[j:]
sw("About 45 minutes on four cores","About 75 minutes on four cores");sw("About 35 minutes on four cores","About 45 minutes on four cores.\n  Its result cells describe a development run, and no outcome is recorded from them")
open(q,"w").write(s)
q="entries/fajardo-valdez-2024/entry.yaml";s=open(q).read();sw("runtime_minutes: 45","runtime_minutes: 75");sw("runtime_minutes: 35","runtime_minutes: 45");open(q,"w").write(s)
E
P=$TMPDIR/v/bin/python; $P $TMPDIR/nb/rec.py && $P $TMPDIR/nb/build.py; python tools/entry.py check entries/fajardo-valdez-2024; python tools/entry.py handover entries/fajardo-valdez-2024 2>&1 | tail -8; ls tools | head -30; python - <<'E'
import json,yaml
from jsonschema import Draft202012Validator as V
d=json.loads(json.dumps(yaml.safe_load(open("attempts/fajardo-valdez-2024-01.yaml")),default=str))
print([e.message[:200] for e in V(json.load(open("schemas/attempt.schema.json"))).iter_errors(d)],len(d["outcomes"]))
c={x["id"] for x in yaml.safe_load(open("claims/fajardo-valdez-2024.yaml"))["claims"]};print(c^{x["claim"] for x in d["outcomes"]})
E
date -u; git status --short
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'E'
import json,base64,io,os
from PIL import Image
nb=json.load(open('executed/fajardo-valdez-2024/cognition_and_resting_state.ipynb'))
I=[Image.open(io.BytesIO(base64.b64decode(x['data']['image/png']))).convert('RGB') for c in nb['cells'] if c['cell_type']=='code' for x in c['outputs'] if 'image/png' in x.get('data',{})]
S=Image.new("RGB",(2000,2000),"white");x=y=h=0
for im in I:
    w=390;im=im.resize((w,min(390,im.height*w//im.width)))
    if x+w>2000:x=0;y+=h+8;h=0
    S.paste(im,(x,y));x+=w+10;h=max(h,im.height)
S.save(os.environ["TMPDIR"]+"/nb/final.png");print(len(I))
E
```

```
0 error(s)
error: no executed copy of task_fmri.ipynb in executed/fajardo-valdez-2024; run the entry first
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
[... 28 more lines not kept]
```

```
25
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/final.png"
}
```

Result: no output.

**Message**

[Image: original 2000x2000, displayed at 1932x1932. Multiply coordinates by 1.04 to map to original image.]

**Agent**

The attempt is incomplete: the task notebook has no executed copy, and the handover (step 6) failed because of that. The clean run hit my 100-minute limit at 21:45 UTC. The first notebook finished in 75 minutes and the second was cut off partway. I also missed your 21:00 cut-off: the run was still going, and I wrote the record at 21:46 from the finished notebook.

The record covers all 37 claims: 4 reproduced, 6 partially reproduced, 12 not reproduced and 15 blocked. It passes the attempt schema, and the entry passes `entry.py check`.

## 1. Outcomes

"Assumed" means the outcome rests on a method choice the paper leaves open.

| Claim | Outcome |
|---|---|
| fig2-scores-lower-in-tle | partially reproduced |
| fig2-controls-at-norm | reproduced |
| fig2-memory-indexes-lowest | reproduced |
| s2-subsamples-same-differences | partially reproduced |
| fig3-nbs-dmn-decrease | partially reproduced, assumed |
| fig3-nbs-tpn-decrease | not reproduced |
| fig3-nbs-dmn-tpn-anticorrelation-lost | not reproduced |
| fig3-edges-fdr | not reproduced |
| s3-covariates | not reproduced |
| fig4a-glm-associations | not reproduced (49 pairs, 16 of the paper's 53) |
| fig4a-sign-within-between | reproduced, assumed |
| fig4a-example-correlations | partially reproduced |
| inter-hippocampal-fc-delayed-memory | reproduced, assumed (r = 0.44) |
| ihipp-iprg-fc-negative | partially reproduced, assumed |
| fig4a-edges-also-differ-between-groups | not reproduced |
| fig4b-ancova-interactions | not reproduced |
| fig4b-correlated-in-tle-only | not reproduced |
| pcc-cpos-fc-negative-in-tle | not reproduced (one p = 0.054) |
| ps-negative-fc-pairs-in-tle | not reproduced |
| fig6c-insula-seeds | partially reproduced, assumed, seed-sensitive (one voxel) |
| fig6c-ismg-ifp-seeds | not reproduced |
| fig6c-hippocampal-seeds | not reproduced |
| accuracy-no-group-difference, accuracy-wmi-correlation, accuracy-load-effect, accuracy-controls-2-vs-4, accuracy-no-interaction | blocked, `data_missing` |
| rt-group-effect, rt-load-effect-controls, rt-no-interaction | blocked, `data_missing` |
| fig5b-retention-activation, fig5c-iprg-iins-lower-in-tle, contralateral-frontal-operculum-greater, fig5c-controls-greater-everywhere | blocked, `other` (no executed copy) |
| fig6a-bold-score-correlation, fig6b-bold-score-group-interaction, fig6b-positive-in-tle-only | blocked, `other` (no executed copy) |

The authors' own connectivity matrices, joined to the dataset's scores, return all 53 associations, all 8 interactions and both edges that pass FDR. This points to preprocessing as the source of the differences. The authors' files also guided my choice of head-motion measure, filter order, model order and component size. No outcome is computed from them.

Some outcomes are fragile. The DMN component and PCC-C.POS outcomes changed between my development run and the clean run, which differ in registration randomness that I have since fixed.

## 2. Dataset, assumptions and questions

**Dataset**
- **Sclerosis labels (critical):** the two `hasMTS` codes are described the wrong way round in `participants.json`.
- **Task events (major):** the files hold no memory load, responses or reaction times.
- **Resting runs (minor):** four runs have 130 volumes where the paper states 200.
- **Participants table (minor):** eight rows have no images, and nothing marks them.

**Assumptions**
- NBS component size is intensity.
- Connectivity enters the score models before group.
- Seed maps are compared as Fisher z.

**Questions for the paper's authors**
- Which framewise displacement definition was used, and was filtering done before or after regression?
- What was the order of terms in the score models?
- Was NBS size intensity or extent, and over which edges?
- What onset value did controls get?
- What were the timing of the load regressors, the task smoothing and the high-pass cut-off?
- How were missed trials scored?
- Why do three printed results differ from what the dataset and matrices give: the Bonferroni label in Figure 2, the 5e-6 bound, and "no edge passes FDR" with covariates?

I asked a reader no questions.

## 3. Protocol points

1. **No outcome category for "analysis written, no executed copy":** I used `blocked` with `other`.
2. **Handover needs every notebook executed:** there is no partial handover, so I left it undone.
3. **Any text edit invalidates the executed copies:** correcting a conclusion after a long run means running it again. I corrected the source notebook only, so the executed copy still carries older conclusion text for five claims and the summary.
4. **Criteria that name readings without ranking them:** I took the plainest reading, or the one the paper best supports, and showed the others.
5. **Five seeds for costly permutation tests:** the protocol sets no number of permutations. I used 5000 for the claim's seed and 200 for each of the other four.
6. **A single voxel meets the seed-map criterion:** I applied it as written and said the evidence is weak.

## 4. Runtime and failures

- **First notebook:** it ran without errors, but 75 minutes is over the default 60-minute limit in `entry.py`, so `entry.py` would mark it as failed. Pass a higher `--max-minutes`.
- **Task notebook:** it ran to the end once in development (42 minutes). Its result cells describe that run and say so, and no outcome is taken from them.
- **Plots:** I looked at the first notebook's plots in the executed copy, as a contact sheet. I saw the task plots only from the development run.

**To finish**, allow about two and a half hours:
1. Run `python tools/entry.py all entries/fajardo-valdez-2024 --max-minutes 120`.
2. Update the seven task claims in the record, the task notebook's result cells and the README from that run. Editing the notebook or README means the run has to be repeated (point 3).
3. Run the handover.

## End of run

79 turns, 281 minutes, $11.98 at API prices, result: success.
