# mascalchi-2018 · author · run 52885568211

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts tools docs
```

**Agent calls Bash**

```bash
cat claims/mascalchi-2018.yaml; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (90.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b34b5f1b-9d89-4403-9140-bd95ecf07993/tool-results/b352l38z7.txt

Preview (first 2KB):
Thu Dec 31 02:40:17 UTC 2026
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
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b34b5f1b-9d89-4403-9140-bd95ecf07993/tool-results/b352l38z7.txt",
 "allow_large": true
}
```

```
1	Thu Dec 31 02:40:17 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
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
[... 3253 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/mascalchi-2018.yaml
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b34b5f1b-9d89-4403-9140-bd95ecf07993/tool-results/b1yq0ecwp.txt

Preview (first 2KB):
# Claims for Mascalchi et al. (2018), "Histogram analysis of DTI-derived indices reveals
# pontocerebellar degeneration and its progression in SCA2", PLOS ONE, doi:10.1371/journal.pone.0200258.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC6042729, JATS flattened to text), with
# the Methods, Table 1 and the legends, and the supplement S1 Appendix (gray and white matter
# segmentation). No PDF was supplied, so Figures 1, 2 and 3 were read as images on the publisher's
# site. S1 Fig (an example segmentation in one patient) was not supplied and not seen; no claim
# rests on it. The dataset was not looked at beyond its title and description on OpenNeuro
# ("SCA2 Diffusion Tensor Imaging", which repeats the subjects and the MRI protocol).
#
# Code: the paper links no code. It names FreeSurfer 5.3, FSL 5.0.8, CAMINO, DTI-TK 2.3.1 and
# "in-house Bash shell scripts", which are not shared. Nothing below is settled by code.
#
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -la paper
```

```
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
  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
  citations. The builder reads DOIs, PubMed ids and Nature links from all of
  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 60 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/mascalchi-2018.yaml",
 "allow_large": true
}
```

```
1	# Claims for Mascalchi et al. (2018), "Histogram analysis of DTI-derived indices reveals
2	# pontocerebellar degeneration and its progression in SCA2", PLOS ONE, doi:10.1371/journal.pone.0200258.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC6042729, JATS flattened to text), with
8	# the Methods, Table 1 and the legends, and the supplement S1 Appendix (gray and white matter
9	# segmentation). No PDF was supplied, so Figures 1, 2 and 3 were read as images on the publisher's
10	# site. S1 Fig (an example segmentation in one patient) was not supplied and not seen; no claim
11	# rests on it. The dataset was not looked at beyond its title and description on OpenNeuro
12	# ("SCA2 Diffusion Tensor Imaging", which repeats the subjects and the MRI protocol).
13	#
14	# Code: the paper links no code. It names FreeSurfer 5.3, FSL 5.0.8, CAMINO, DTI-TK 2.3.1 and
15	# "in-house Bash shell scripts", which are not shared. Nothing below is settled by code.
16	#
17	# Data the paper used
18	# - 9 patients with genetically determined SCA2 (3 women, 6 men; 48.7 +/- 12.9 years) and 16 healthy
19	#   controls (7 women, 9 men; 50.3 +/- 18.8 years).
20	# - Each examined twice on one 1.5 T Philips Intera, patients 3.6 +/- 0.7 years apart (range 2.2 to
[... 436 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0200258.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
strings -n 20 paper/*.doc | head -60; strings -el -n 20 paper/*.doc | head; wc README.md docs/design.md; ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls papers papers/datasets | grep -n mascal; cat papers/datasets/mascalchi-2018.yaml; ls papers/author-notes questions | grep mascal
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 28000; nproc; free -g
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
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json,os
def q(s):
    r=requests.post("https://openneuro.org/crn/graphql",json={"query":s},timeout=120);return r.json()
print(json.dumps(q('{ dataset(id:"ds001378"){ snapshots{tag created} } snapshot(datasetId:"ds001378",tag:"00003"){ description{Name ReferencesAndLinks HowToAcknowledge} } }')))
for t in ["00001","00002","00003"]:
    d=q('{ snapshot(datasetId: "ds001378", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'%t)
    json.dump(d,open(os.environ["TMPDIR"]+f"/w/f{t}.json","w"))
    if not d.get("data",{}).get("snapshot"): print(t,str(d)[:200]);continue
    F=d["data"]["snapshot"]["files"]; print(t,len(F),sum(f["size"] or 0 for f in F)/1e9)
    if t=="00003":
        for f in F[:40]: print(f["filename"],f["size"],f["annexed"],f["id"],f["urls"][:1])
E
which uv python python3 docker conda fslmaths recon-all; python --version; python -c "import requests" || pip list | head; python $TMPDIR/w/ls.py
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -150; cat docs/archives.md | head -60; df -h .
```

```
Exit code 1
Thu Dec 31 02:40:35 UTC 2026
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/docker
Python 3.13.18
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
Package                   Version
------------------------- ---------
attrs                     26.1.0
fastjsonschema            2.22.3
jsonschema                4.26.0
jsonschema-specifications 2025.9.1
jupyter_core              5.9.1
nbformat                  5.11.1
pip                       26.3.1
[... 6 more lines not kept]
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
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q -p 3.13 v 2>&1 | tail -2; time uv pip install -q -p v/bin/python requests numpy scipy pandas nibabel dipy matplotlib antspyx fsspec aiohttp statsmodels 2>&1 | tail -5; v/bin/python -I ls.py; v/bin/pip list 2>/dev/null; uv pip list -p v/bin/python | egrep -i "dipy|ants|nib|numpy|numba"
```

```
*** CMake configuration failed

hint: Build failures usually indicate a problem with the package or the build environment

real	1m19.288s
user	1m6.187s
sys	0m25.323s
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json,os
ModuleNotFoundError: No module named 'requests'
Using Python 3.13.18 environment at: v
```

**Agent**

The dev environment failed because `antspyx` has no wheel here. I'm installing the rest now and checking separately which packages have wheels for this Python version.

**Agent calls Bash**

```bash
cd $TMPDIR/w; time uv pip install -q -p v/bin/python requests numpy scipy pandas nibabel dipy matplotlib fsspec aiohttp statsmodels 2>&1 | tail -5; v/bin/python -I ls.py; uv pip list -p v/bin/python 2>/dev/null | egrep -i "dipy|nib|numpy|numba"
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for p in antspyx antspynet itk itk-elastix SimpleITK brainchop surfa torch onnxruntime tinygrad hd-bet fslpy tensorflow deepbet monai; do printf "%s: " $p; curl -s https://pypi.org/pypi/$p/json | python -c "
import json,sys
d=json.load(sys.stdin);print(d['info']['version'],[u['filename'] for u in d['urls'] if ('manylinux' in u['filename'] and 'x86' in u['filename'] and ('313' in u['filename'] or 'abi3' in u['filename'])) or 'none-any' in u['filename']][:2])"; done; grep -n "python" tools/entry.py | sed -n 1,60p
```

```
real	0m1.089s
user	0m0.101s
sys	0m1.731s
{"data": {"dataset": {"snapshots": [{"tag": "00003", "created": "2018-07-18T14:04:55.000Z"}]}, "snapshot": {"description": {"Name": "SCA2 Diffusion Tensor Imaging", "ReferencesAndLinks": [], "HowToAcknowledge": "Mascalchi M, Marzi C, Giannelli M, Ciulli S, Bianchi A, Ginestroni A, Tessa C, Nicolai E, Aiello M, Salvatore E, Soricelli A, Diciotti S. DTI histogram analysis reveals progression of pontocerebellar degeneration in SCA2. DOI: 10.1371/journal.pone.0200258\n"}}}, "extensions": {"openneuro": {"version": "5.14.0"}}}
00001 {'errors': [{'message': 'Failed to fetch snapshot "00001" for dataset "ds001378": 404 Not Found', 'locations': [{'line': 1, 'column': 3}], 'path': ['snapshot'], 'extensions': {'code': 'INTERNAL_SERVER
00002 {'errors': [{'message': 'Failed to fetch snapshot "00002" for dataset "ds001378": 404 Not Found', 'locations': [{'line': 1, 'column': 3}], 'path': ['snapshot'], 'extensions': {'code': 'INTERNAL_SERVER
00003 257 0.645365163
CHANGES 117 False 93c9b492bacf58a340a0f73ed57a76ea5128c258 ['https://openneuro.org/crn/datasets/ds001378/objects/93c9b492bacf58a340a0f73ed57a76ea5128c258?filename=CHANGES']
README 1038 False 2427633cf7dfa18aed68c2b85a795b30d9df82e3 ['https://openneuro.org/crn/datasets/ds001378/objects/2427633cf7dfa18aed68c2b85a795b30d9df82e3?filename=README']
dataset_description.json 511 False 5dd935ad208b7e906502c03df97a3d50494ebd21 ['https://openneuro.org/crn/datasets/ds001378/objects/5dd935ad208b7e906502c03df97a3d50494ebd21?filename=dataset_description.json']
.gitattributes 284 False 9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0 ['https://openneuro.org/crn/datasets/ds001378/objects/9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0?filename=.gitattributes']
participants.tsv 893 False db83feae9d46102f457cd5f829332dff7ed1888f ['https://openneuro.org/crn/datasets/ds001378/objects/db83feae9d46102f457cd5f829332dff7ed1888f?filename=participants.tsv']
sub-control16/ses-02/dwi/sub-control16_ses-02_dwi.bval 78 False 82
[... 38 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; (time uv pip install -p v/bin/python "antspyx==0.6.3" 2>&1 | tail -15); cat > meta.py <<'E'
import requests,json,collections
F=json.load(open("f00003.json"))["data"]["snapshot"]["files"]
U={f["filename"]:f for f in F}
g=lambda n:requests.get(U[n]["urls"][0],timeout=60).text
for n in ["CHANGES","README","dataset_description.json","participants.tsv",".gitattributes"]: print("==",n);print(g(n))
c=collections.Counter()
import re
for n,f in U.items(): c[re.sub(r"sub-\w+?\d+","S",n)]+=1
for k in c.items(): print(k)
print([ (n) for n in U if "/" not in n])
for suf in ["T1w.json","dwi.json","dwi.bval","dwi.bvec"]:
    ids=collections.defaultdict(list)
    for n,f in U.items():
        if n.endswith(suf): ids[f["id"]].append(n)
    for i,l in ids.items(): print(suf,i[:8],len(l),l[0].split("/")[-1]); 
    for i,l in list(ids.items())[:4]: print(g(l[0])[:900])
ids=collections.Counter(f["id"] for f in F if f["annexed"]); print("dup annex",[i for i,k in ids.items() if k>1])
E
v/bin/python -I meta.py
```

```
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 9 packages in 546ms
 + antspyx==0.6.3
 + cloudpickle==3.1.3
 + joblib==1.6.0
 - numpy==2.6.0
 + numpy==2.3.5
 + pyyaml==6.0.5
 + scikit-learn==1.10.0
 - scipy==1.18.1
 + scipy==1.15.3
 + threadpoolctl==3.8.0
 + webcolors==26.12.1

real	0m1.501s
user	0m0.920s
sys	0m1.293s
== CHANGES
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in "https://api.github.com/repos/BBillot/SynthSeg/contents/models" "https://api.github.com/repos/neuroneural/brainchop/contents/public/models" "https://api.github.com/repos/neuroneural/brainchop-models/contents" "https://api.github.com/repos/Deep-MI/FastSurfer/contents/FastSurferCNN/config" "https://zenodo.org/api/records/10390573" "https://huggingface.co/api/models?search=synthseg" "https://api.figshare.com/v2/articles/14766102" "https://raw.githubusercontent.com/Deep-MI/FastSurfer/stable/FastSurferCNN/config/checkpoint_paths.yaml"; do echo "== $u"; curl -sS -m 30 -L "$u" 2>&1 | python -c "
import sys,json
t=sys.stdin.read()
try:
  d=json.loads(t)
  if isinstance(d,list): print([(x.get('name') or x.get('id'),x.get('size')) for x in d][:40])
  else: print({k:(v if k!='files' else [(f.get('key') or f.get('name'),f.get('size'),f.get('links')) for f in v]) for k,v in d.items() if k in('message','files','doi','title')})
except Exception as e: print(t[:1200])"; done
```

```
== https://api.github.com/repos/BBillot/SynthSeg/contents/models
[('synthseg_1.0.h5', 53079056)]
== https://api.github.com/repos/neuroneural/brainchop/contents/public/models
{'message': 'Not Found'}
== https://api.github.com/repos/neuroneural/brainchop-models/contents
[('.gitignore', 19), ('LICENSE', 1085), ('README.md', 991), ('meshnet', 0), ('mindgrab_tinygrad.py', 2600), ('multiaxial', 0), ('sae', 0), ('subcortical', 0), ('t1_crop.nii.gz', 3068922), ('tiny_meshnet.py', 6100), ('tools', 0)]
== https://api.github.com/repos/Deep-MI/FastSurfer/contents/FastSurferCNN/config
[('FastSurferVINN.yaml', 600), ('FastSurferVINN_axial.yaml', 1301), ('FastSurferVINN_coronal.yaml', 1313), ('FastSurferVINN_sagittal.yaml', 1319), ('FastSurfer_ColorLUT.tsv', 2958), ('FreeSurferColorLUT.txt', 115191), ('checkpoint_paths.yaml', 1351), ('defaults.py', 6692), ('global_var.py', 8029)]
== https://zenodo.org/api/records/10390573
{'doi': '10.5281/zenodo.10390573', 'title': 'FastSurferVINN Checkpoints', 'files': [('aparc_vinn_coronal_v2.0.0.pkl', 22399783, {'self': 'https://zenodo.org/api/records/10390573/files/aparc_vinn_coronal_v2.0.0.pkl/content'}), ('aparc_cnn_axial_v1.0.0.pkl', 21677617, {'self': 'https://zenodo.org/api/records/10390573/files/aparc_cnn_axial_v1.0.0.pkl/content'}), ('aparc_cnn_sagittal_v2.0.0.pkl', 19363182, {'self': 'https://zenodo.org/api/records/10390573/files/aparc_cnn_sagittal_v2.0.0.pkl/content'}), ('aparc_cnn_sagittal_v1.0.0.pkl', 21655777, {'self': 'https://zenodo.org/api/records/10390573/files/aparc_cnn_sagittal_v1.0.0.pkl/content'}), ('aparc_cnn_coronal_v1.0.0.pkl', 21677617, {'self': 'https://zenodo.org/api/records/10390573/files/aparc_cnn_coronal_v1.0.0.pkl/content'}), ('aparc_cnn_coronal_v2.0.0.pkl', 19386908, {'self': 'https://zenodo.org/api/records/10390573/files/aparc_cnn_coronal_v2.0.0.pkl/content'}), ('aparc_cnn_axial_v2.0.0.pkl', 19387352, {'self': 'https://zenodo.org/api/records/10390573/files/aparc_cnn_axial_v2.0.0.pkl/content'}), ('aparc_vinn_sagi
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,110p README.md; sed -n 1,120p docs/design.md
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
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; lscpu | egrep "Model name|Flags" | cut -c1-60; lscpu | grep -o "avx512[a-z_0-9]*\|amx[a-z_0-9]*" | sort -u | tr '\n' ' '
curl -s "https://api.github.com/repos/BBillot/SynthSeg/commits?per_page=1&path=models/synthseg_1.0.h5" | grep -m1 '"sha"'; curl -s "https://api.github.com/repos/BBillot/SynthSeg/commits?per_page=1" | grep -m1 '"sha"'; curl -s "https://api.github.com/repos/BBillot/SynthSeg/contents/data/labels_classes_priors" | grep '"name"'
curl -s https://pypi.org/pypi/brainextractor/json | python -c "import json,sys;d=json.load(sys.stdin);print(d['info']['version'],d['info']['requires_dist'],[u['filename'] for u in d['urls']])"
time uv pip install -q -p v/bin/python h5py SimpleITK torch==2.16.0+cpu --extra-index-url https://download.pytorch.org/whl/cpu 2>&1 | tail -5; uv pip list -p v/bin/python 2>/dev/null| egrep -i "torch|h5py|simpleitk"; grep -n "index" tools/entry.py | head; ls entries/*/requirements.in | xargs grep -l torch | head -3
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hdr.py <<'E'
import requests,json,io,gzip,nibabel as nib,numpy as np
from concurrent.futures import ThreadPoolExecutor
F=json.load(open("f00003.json"))["data"]["snapshot"]["files"]
U={f["filename"]:f["urls"][0] for f in F}
def load(n):
    b=gzip.decompress(requests.get(U[n],timeout=300).content); return nib.Nifti1Image.from_bytes(b)
def h(n):
    i=load(n); d=np.asarray(i.dataobj); 
    return n.split("/")[-1],i.shape,tuple(np.round(i.header.get_zooms(),2)),"".join(nib.aff2axcodes(i.affine)),i.get_data_dtype(),float(d.min()),float(d.max()),i.header["scl_slope"],[round(float(d[...,k].mean()),1) for k in range(d.shape[3])] if d.ndim==4 else round(float(d.mean()),1)
ns=sorted(n for n in U if n.endswith(".nii.gz"))
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(h,ns): print(*r)
E
time v/bin/python -I hdr.py
```

Result: the fetched text is not kept.

```
sub-SCA201_ses-01_T1w.nii.gz (256, 256, 160) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) LAS int16 0.0 2763.2317615672946 nan 176.2
sub-SCA201_ses-01_dwi.nii.gz (128, 128, 50, 16) (np.float32(2.0), np.float32(2.0), np.float32(3.0), np.float32(9.48)) LAS int16 0.0 4307.031849622726 nan [143.2, 34.6, 35.2, 34.6, 34.2, 35.3, 35.1, 34.3, 35.0, 34.0, 34.9, 35.4, 35.3, 35.7, 35.3, 34.9]
sub-SCA201_ses-02_T1w.nii.gz (256, 256, 160) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) LAS int16 0.0 2627.5250920839608 nan 174.2
sub-SCA201_ses-02_dwi.nii.gz (128, 128, 50, 16) (np.float32(2.0), np.float32(2.0), np.float32(3.0), np.float32(9.45)) LAS int16 0.0 3853.7664806842804 nan [158.9, 41.1, 41.0, 41.5, 41.8, 42.1, 41.0, 39.8, 41.4, 41.7, 41.6, 41.4, 40.5, 41.0, 41.1, 41.2]
sub-SCA202_ses-01_T1w.nii.gz (256, 256, 160) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) LAS int16 0.0 2537.393899038434 nan 197.1
sub-SCA202_ses-01_dwi.nii.gz (128, 128, 50, 16) (np.float32(2.0), np.float32(2.0), np.float32(3.0), np.float32(9.43)) LAS int16 0.0 3550.728298187256 nan [133.4, 35.1, 34.5, 34.8, 35.4, 35.4, 35.1, 35.0, 34.6, 35.1, 35.2, 35.1, 33.9, 34.6, 34.2, 34.6]
sub-SCA202_ses-02_T1w.nii.gz (256, 256, 160) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) LAS int16 0.0 2470.907364729792 nan 189.5
sub-SCA202_ses-02_dwi.nii.gz (128, 128, 50, 16) (np.float32(2.0), np.float32(2.0), np.float32(3.0), np.float32(9.45)) LAS int16 0.0 4423.982444763184 nan [140.5, 37.7, 37.9, 37.8, 38.7, 38.6, 38.5, 38.1, 38.3, 38.2, 38.5, 38.2, 38.2, 37.8, 37.8, 38.0]
sub-SCA203_ses-01_T1w.nii.gz (256, 256, 160) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) LAS int16 0.0 2832.332757934928 nan 149.2
sub-SCA203_ses-01_dwi.nii.gz (128, 128, 50, 16) (np.float32(2.0), np.float32(2.0), np.float32(3.0), np.float32(9.7)) LAS int16 0.0 4703.543439865112 nan [124.4, 28.7, 28.9, 29.0, 29.5, 29.2, 29.1, 29.3, 29.0, 29.2, 29.2, 28.8, 29.0, 29.0, 28.5, 28.5]
sub-SCA203_ses-02_T1w.nii.gz (256, 256, 160
[... 94 more lines not kept]
```

**Agent**

Loading is fast: all 100 images take about 12 s. Next I'm porting the SynthSeg network to torch and checking whether the Python BET works.

**Agent calls Bash**

```bash
cd $TMPDIR/w; C=2a2aa3bbfccb83f8253a51ca8b329b9938a2646d; for f in SynthSeg/predict.py ext/neuron/models.py; do curl -s https://raw.githubusercontent.com/BBillot/SynthSeg/$C/$f -o $(basename $f); done
cat > ss.py <<'E'
import requests,io,h5py,numpy as np
C="2a2aa3bbfccb83f8253a51ca8b329b9938a2646d"
b=requests.get(f"https://github.com/BBillot/SynthSeg/raw/{C}/models/synthseg_1.0.h5").content
print(len(b)); f=h5py.File(io.BytesIO(b))
def v(n,o):
    if isinstance(o,h5py.Dataset): print(n,o.shape)
f.visititems(v)
for n in ["synthseg_segmentation_labels.npy","synthseg_topological_classes.npy"]:
    print(n,np.load(io.BytesIO(requests.get(f"https://github.com/BBillot/SynthSeg/raw/{C}/data/labels_classes_priors/{n}").content)))
E
v/bin/python -I ss.py; grep -n "def preprocess" -A75 predict.py; grep -n "def build_model" -A75 predict.py; grep -n "def postprocess" -A60 predict.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "def conv_enc" -A110 models.py; grep -n "def conv_dec" -A130 models.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; (time uv pip install -q -p v/bin/python brainextractor 2>&1 | tail -5); v/bin/python - <<'E'
import brainextractor,inspect
print(brainextractor.__file__)
E
ls v/lib/python3.13/site-packages/brainextractor; wc -l v/lib/python3.13/site-packages/brainextractor/*.py; cat v/lib/python3.13/site-packages/brainextractor/main.py | head -330
```

Result: the fetched text is not kept.

```
256:def conv_enc(nb_features,
257-             input_shape,
258-             nb_levels,
259-             conv_size,
260-             name=None,
261-             prefix=None,
262-             feat_mult=1,
263-             pool_size=2,
264-             dilation_rate_mult=1,
265-             padding='same',
266-             activation='elu',
267-             layer_nb_feats=None,
268-             use_residuals=False,
269-             nb_conv_per_level=2,
270-             conv_dropout=0,
271-             batch_norm=None,
272-             input_model=None):
273-    """Fully Convolutional Encoder"""
274-
275-    # naming
[... 223 more lines not kept]
```

```
real	0m4.280s
user	0m2.715s
sys	0m2.073s
/tmp/claude-1001/w/v/lib/python3.13/site-packages/brainextractor/__init__.py
__init__.py
__pycache__
helpers.py
main.py
scripts
    3 v/lib/python3.13/site-packages/brainextractor/__init__.py
  166 v/lib/python3.13/site-packages/brainextractor/helpers.py
  486 v/lib/python3.13/site-packages/brainextractor/main.py
  655 total
"""
Main BrainExtractor class
"""

import os
import warnings

[... 325 more lines not kept]
```

**Agent**

Both look workable. Now I'm timing the ported network on one scan and checking its labels.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "unique\|n_neutral\|flip\|sigma_smoothing=\|crop=\|topology" predict.py | head -60
cat > seg.py <<'E'
import io,time,requests,h5py,numpy as np,torch,torch.nn.functional as F,nibabel as nib
from scipy import ndimage as ndi
C="2a2aa3bbfccb83f8253a51ca8b329b9938a2646d"
def weights():
    f=h5py.File(io.BytesIO(requests.get(f"https://github.com/BBillot/SynthSeg/raw/{C}/models/synthseg_1.0.h5").content))
    W={}
    f.visititems(lambda n,o: W.__setitem__(n.split("/")[0]+"."+n.split("/")[-1][:-2],torch.from_numpy(o[()])) if isinstance(o,h5py.Dataset) else None)
    for k in list(W):
        if k.endswith("kernel"): W[k]=W[k].permute(4,3,0,1,2).contiguous()
    return W
def net(x,W):
    conv=lambda x,n,a=True:(lambda y:F.elu(y,inplace=True) if a else y)(F.conv3d(x,W[n+".kernel"],W[n+".bias"],padding="same"))
    bn=lambda x,n:F.batch_norm(x,W[n+".moving_mean"],W[n+".moving_variance"],W[n+".gamma"],W[n+".beta"],False,0,1e-3)
    sk=[]
    for l in range(5):
        x=conv(conv(x,f"unet_conv_downarm_{l}_0"),f"unet_conv_downarm_{l}_1")
        if l<4: sk.append(x)
        x=bn(x,f"unet_bn_down_{l}")
        if l<4: x=F.max_pool3d(x,2)
    for l in range(4):
        x=torch.cat([sk.pop(),F.interpolate(x,scale_factor=2,mode="nearest")],1)
        x=conv(conv(x,f"unet_conv_uparm_{5+l}_0"),f"unet_conv_uparm_{5+l}_1"); x=bn(x,f"unet_bn_up_{l}")
    return torch.softmax(conv(x,"unet_likelihood",False),1)
LAB=np.array([0,2,3,4,5,7,8,10,11,12,13,14,15,16,17,18,26,28,41,42,43,44,46,47,49,50,51,52,53,54,58,60])
if __name__=="__main__":
    import json,sys
    from hdr import load
    W=weights(); 
    i=nib.as_closest_canonical(load(sys.argv[1])); d=i.get_fdata(dtype=np.float32); print(d.shape,nib.aff2axcodes(i.affine))
    lo,hi=np.percentile(d[d>0] if 0 else d,[.5,99.5]); x=np.clip((d-lo)/(hi-lo),0,1)
    # crop
    y0=int(sys.argv[2]);z0=int(sys.argv[3]); c=x[:,y0:y0+192,z0:z0+192]
    t=time.time()
    with torch.inference_mode(): p=net(torch.from_numpy(c.copy())[None,None],W)[0]
    print("time",time.time()-t)
    s=LAB[p.argmax(0).numpy()]
    print({int(l):int((s==l).sum()) for l in LAB})
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    f,a=plt.subplots(2,3,figsize=(15,10))
    for k,(sl) in enumerate([np.s_[80,:,:],np.s_[:,60,:],np.s_[:,:,60]]):
        a[0,k].imshow(c[sl].T,origin="lower",cmap="gray"); a[1,k].imshow(np.unique(LAB,return_inverse=True)[0].searchsorted(s[sl]).T,origin="lower",cmap="nipy_spectral")
    plt.tight_layout(); plt.savefig("seg.png",dpi=60)
    import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
sed -i 's/^ns=sorted/if __name__=="__main__":\n  ns=sorted/; s/^with Thread/  with Thread/; s/^    for r in ex.map(h,ns)/      for r in ex.map(h,ns)/' hdr.py
v/bin/python seg.py sub-SCA201/ses-01/anat/sub-SCA201_ses-01_T1w.nii.gz 32 40
```

```
Exit code 1
40:            n_neutral_labels=None,
49:            flip=True,
50:            topology_classes=None,
51:            sigma_smoothing=0.5,
75:    :param n_neutral_labels: (optional) if the label maps contain some right/left specific labels and if test-time
76:    flipping is applied (see parameter 'flip'), please provide the number of non-sided labels (including background).
98:    :param flip: (optional) whether to perform test-time augmentation, where the input image is segmented along with
99:    a right/left flipped version on it. If set to True (default), be careful because this requires more memory.
100:    :param topology_classes: List of classes corresponding to all segmentation labels, in order to group them into
107:    This is applied independently of topology_classes, and it is applied to the whole segmentation
120:    numpy 1d array. Default is np.unique(segmentation_labels).
133:    path_images, path_segmentations, path_posteriors, path_resampled, path_volumes, compute, unique_vol_file = \
138:    if (n_neutral_labels is not None) & flip:
139:        labels_segmentation, flip_indices, unique_idx = get_flip_indices(labels_segmentation, n_neutral_labels)
141:        labels_segmentation, unique_idx = np.unique(labels_segmentation, return_index=True)
142:        flip_indices = None
146:        names_segmentation = utils.load_array_if_path(names_segmentation)[unique_idx]
147:    if topology_classes is not None:
148:        topology_classes = utils.load_array_if_path(topology_classes, load_as_numpy=True)[unique_idx]
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 558,590p predict.py; cat > look.py <<'E'
from hdr import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f,a=plt.subplots(3,6,figsize=(24,12))
for c,s in enumerate(["sub-SCA201/ses-01","sub-control15/ses-01"]):
    b=s.replace("/","_")
    for j,(k,n) in enumerate([("T1","anat/%s_T1w.nii.gz"%b),("b0","dwi/%s_dwi.nii.gz"%b)]):
        i=nib.as_closest_canonical(load(s+"/"+n)); d=np.asarray(i.dataobj); d=d[...,0] if d.ndim==4 else d
        print(s,k,i.affine,i.header["qform_code"],i.header["sform_code"])
        for r in range(3):
            q=np.take(d,d.shape[r]//2,axis=r); a[r,c*3+j].imshow(q.T,origin="lower",cmap="gray",vmax=np.percentile(d,99.5)); a[r,c*3+j].set_title(f"{b} {k} ax{r} {q.shape}")
plt.tight_layout(); plt.savefig("look.png",dpi=45)
E
v/bin/python look.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/look.png"
}
```

```
def get_flip_indices(labels_segmentation, n_neutral_labels):

    # get position labels
    n_sided_labels = int((len(labels_segmentation) - n_neutral_labels) / 2)
    neutral_labels = labels_segmentation[:n_neutral_labels]
    left = labels_segmentation[n_neutral_labels:n_neutral_labels + n_sided_labels]

    # get correspondence between labels
    lr_corresp = np.stack([labels_segmentation[n_neutral_labels:n_neutral_labels + n_sided_labels],
                           labels_segmentation[n_neutral_labels + n_sided_labels:]])
    lr_corresp_unique, lr_corresp_indices = np.unique(lr_corresp[0, :], return_index=True)
    lr_corresp_unique = np.stack([lr_corresp_unique, lr_corresp[1, lr_corresp_indices]])
    lr_corresp_unique = lr_corresp_unique[:, 1:] if not np.all(lr_corresp_unique[:, 0]) else lr_corresp_unique

    # get unique labels
    labels_segmentation, unique_idx = np.unique(labels_segmentation, return_index=True)

    # get indices of corresponding labels
    lr_indices = np.zeros_like(lr_corresp_unique)
    for i in range(lr_corresp_unique.shape[0]):
[... 30 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/x=np.clip((d-lo)\/(hi-lo),0,1)/x=np.clip((d-lo)\/(hi-lo),0,1).astype(np.float32)/; s/c=x\[:,y0:y0+192,z0:z0+192\]/c=x[y0:y0+192,z0:z0+192,:]/; s/for k,(sl) in enumerate.*/for k,(sl) in enumerate([np.s_[92,:,:],np.s_[:,60,:],np.s_[:,:,60]]):/' seg.py; date -u
timeout 300 v/bin/python seg.py sub-SCA201/ses-01/anat/sub-SCA201_ses-01_T1w.nii.gz 32 32; date -u
```

```
Thu Dec 31 02:44:31 UTC 2026
(256, 256, 160) ('R', 'A', 'S')
time 17.664353370666504
{0: 4676451, 2: 240981, 3: 256149, 4: 26299, 5: 1255, 7: 11742, 8: 42583, 10: 6347, 11: 3223, 12: 4713, 13: 1823, 14: 3076, 15: 3338, 16: 11025, 17: 3759, 18: 1303, 26: 519, 28: 3495, 41: 248086, 42: 258584, 43: 24548, 44: 1122, 46: 7053, 47: 35953, 49: 5966, 50: 3326, 51: 4549, 52: 1750, 53: 3748, 54: 1537, 58: 522, 60: 3415}
4.434604
Thu Dec 31 02:44:53 UTC 2026
Shell cwd was reset to
```

**Agent**

About 18 s per pass, so all 50 scans fit in one notebook. Checking the result by eye:

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/seg.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; for h in synthseg_2.0.h5 synthseg_robust_2.0.h5; do curl -s -m 20 https://raw.githubusercontent.com/freesurfer/freesurfer/dev/mri_synthseg/$h | head -c 400; echo; done; curl -s "https://api.github.com/repos/freesurfer/freesurfer/contents/mri_synthseg?ref=dev" | grep '"name"\|"size"' | paste - - ; curl -s "https://api.github.com/repos/freesurfer/freesurfer/contents/models?ref=dev" | grep '"name"' | head -60; for m in MedMLX/synthseg-mlx Babzo/synthseg_onnx_converts SaiChandKasoju/SynthSeg_Robust; do echo "== $m"; curl -s "https://huggingface.co/api/models/$m?blobs=true" | python -c "import json,sys;d=json.load(sys.stdin);print(d.get('sha'),d.get('cardData'),[(s['rfilename'],s.get('size')) for s in d['siblings']])"; done
```

Result: the fetched text is not kept.

**Agent**

The weights are pinned by SHA-256 in FreeSurfer's own repository, so I can verify any copy against that. Trying the official annex server first.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
import hashlib
for k in ["SHA256E-s53079152--f190bfd742f450ef3ca2c9df9ed4d2e0232b3a74471da5e51b7770bacdf80c3e.0.h5","SHA256E-s214606800--7bc30bf5c3d204f20c4a6cb5a283aedbcab6af1de927cda783f59b67d19cb01c.0.h5"]:
    m=hashlib.md5(k.encode()).hexdigest(); print(f"https://surfer.nmr.mgh.harvard.edu/pub/dist/freesurfer/repo/annex.git/annex/objects/{m[:3]}/{m[3:6]}/{k}/{k}")
E
for u in $(python - <<'E'
import hashlib
for k in ["SHA256E-s53079152--f190bfd742f450ef3ca2c9df9ed4d2e0232b3a74471da5e51b7770bacdf80c3e.0.h5"]:
    m=hashlib.md5(k.encode()).hexdigest(); print(f"https://surfer.nmr.mgh.harvard.edu/pub/dist/freesurfer/repo/annex.git/annex/objects/{m[:3]}/{m[3:6]}/{k}/{k}")
E
); do curl -sSI -m 20 "$u" | head -5; done
curl -sIL "https://huggingface.co/SaiChandKasoju/SynthSeg_Robust/resolve/6f79c8c477d9aa1ddfb38bd67d59817ec06def5b/synthseg_robust_2.0.h5" | grep -i "etag\|content-length\|HTTP"
```

Result: the fetched text is not kept.

**Agent**

The official server works. Comparing 1.0 and 2.0, with and without flip averaging, on a patient and a control:

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cmp.py <<'E'
import seg,sys,time,io,h5py,requests,hashlib,torch,numpy as np,nibabel as nib,os
from hdr import load
K="SHA256E-s53079152--f190bfd742f450ef3ca2c9df9ed4d2e0232b3a74471da5e51b7770bacdf80c3e.0.h5"; m=hashlib.md5(K.encode()).hexdigest()
b=requests.get(f"https://surfer.nmr.mgh.harvard.edu/pub/dist/freesurfer/repo/annex.git/annex/objects/{m[:3]}/{m[3:6]}/{K}/{K}").content
assert hashlib.sha256(b).hexdigest() in K
f=h5py.File(io.BytesIO(b)); W2={}
f.visititems(lambda n,o: W2.__setitem__(n.split("/")[0]+"."+n.split("/")[-1][:-2],torch.from_numpy(o[()])) if isinstance(o,h5py.Dataset) else None)
for k in W2:
    if k.endswith("kernel"): W2[k]=W2[k].permute(4,3,0,1,2).contiguous()
print(sorted({k.split(".")[0] for k in W2})[:3],W2["unet_likelihood.bias"].shape)
L2=np.array([0,2,3,4,5,7,8,10,11,12,13,14,15,16,17,18,24,26,28,41,42,43,44,46,47,49,50,51,52,53,54,58,60]); L1=L2[L2!=24]
R=dict(zip([2,3,4,5,7,8,10,11,12,13,17,18,26,28],[41,42,43,44,46,47,49,50,51,52,53,54,58,60])); R.update({v:k for k,v in R.items()})
def run(x,W,L,flip):
    x=torch.from_numpy(x)[None,None]
    with torch.inference_mode():
        p=seg.net(x,W)[0]
        if flip:
            idx=[list(L).index(R.get(l,l)) for l in L]; q=seg.net(x.flip(2),W)[0].flip(1); p=(p+q[idx])/2
    return L[p.argmax(0).numpy()]
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
for s in sys.argv[1:]:
    b=s.replace("/","_"); i=nib.as_closest_canonical(load(f"{s}/anat/{b}_T1w.nii.gz")); d=i.get_fdata(dtype=np.float32)
    v=d.mean((1,2)); cx=int((v*np.arange(256)).sum()/v.sum()); x0=min(max(cx-96,0),64); u=np.where(d.mean((0,2))>20)[0][0]; y0=min(max(u-6,0),64)
    c=np.pad(d[x0:x0+192,y0:y0+192],((0,0),(0,0),(16,16))); lo,hi=np.percentile(c,[.5,99.5]); c=np.clip((c-lo)/(hi-lo),0,1).astype(np.float32)
    S={}
    for n,W,L,fl in [("v1pad",seg.weights(),L1,0),("v2",W2,L2,0),("v2flip",W2,L2,1)]:
        t=time.time(); S[n]=run(c,W,L,fl); print(s,n,round(time.time()-t,1),{k:int(np.isin(S[n],v).sum()) for k,v in dict(cbm=[7,8,46,47],bs=[16],cer=[2,3,41,42]).items()})
    print("dice v2/v2flip",[round(2*(np.isin(S["v2"],v)&np.isin(S["v2flip"],v)).sum()/(np.isin(S["v2"],v).sum()+np.isin(S["v2flip"],v).sum()),4) for v in ([7,8,46,47,16],[2,3,41,42])])
    f,a=plt.subplots(3,4,figsize=(20,15))
    for r,sl in enumerate([np.s_[100,:,:],np.s_[:,62,:],np.s_[70,:,:]]):
        a[r,0].imshow(c[sl].T,origin="lower",cmap="gray")
        for k,n in enumerate(S): a[r,k+1].imshow(c[sl].T,origin="lower",cmap="gray"); q=L2.searchsorted(S[n][sl]).astype(float); q[q==0]=np.nan; a[r,k+1].imshow(q.T,origin="lower",cmap="nipy_spectral",alpha=.7); a[r,k+1].set_title(n)
    plt.tight_layout(); plt.savefig(b+".png",dpi=50)
E
timeout 400 v/bin/python cmp.py sub-SCA201/ses-01 sub-control15/ses-01; date -u
```

```
['unet_bn_down_0', 'unet_bn_down_1', 'unet_bn_down_2'] torch.Size([33])
sub-SCA201/ses-01 v1pad 21.8 {'cbm': 97524, 'bs': 11653, 'cer': 999014}
sub-SCA201/ses-01 v2 22.4 {'cbm': 99116, 'bs': 12719, 'cer': 987556}
sub-SCA201/ses-01 v2flip 46.0 {'cbm': 92888, 'bs': 12580, 'cer': 985055}
dice v2/v2flip [np.float64(0.9133), np.float64(0.9755)]
sub-control15/ses-01 v1pad 22.5 {'cbm': 139833, 'bs': 21800, 'cer': 947775}
sub-control15/ses-01 v2 22.4 {'cbm': 140711, 'bs': 21847, 'cer': 931495}
sub-control15/ses-01 v2flip 46.1 {'cbm': 139419, 'bs': 21825, 'cer': 933182}
dice v2/v2flip [np.float64(0.9878), np.float64(0.9865)]
Thu Dec 31 02:48:43 UTC 2026
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sub-SCA201_ses-01.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sub-control15_ses-01.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; C=2a2aa3bbfccb83f8253a51ca8b329b9938a2646d; curl -s https://raw.githubusercontent.com/BBillot/SynthSeg/$C/SynthSeg/predict_synthseg.py -o ps.py; grep -n "def build_model" -A150 ps.py; cat > rw.py <<'E'
import hashlib,requests,h5py,io,os
K="SHA256E-s214606800--7bc30bf5c3d204f20c4a6cb5a283aedbcab6af1de927cda783f59b67d19cb01c.0.h5"; m=hashlib.md5(K.encode()).hexdigest()
b=requests.get(f"https://surfer.nmr.mgh.harvard.edu/pub/dist/freesurfer/repo/annex.git/annex/objects/{m[:3]}/{m[3:6]}/{K}/{K}").content
assert hashlib.sha256(b).hexdigest() in K; open("robust.h5","wb").write(b)
f=h5py.File(io.BytesIO(b)); f.visititems(lambda n,o: print(n.split("/")[-2],n.split("/")[-1],o.shape) if isinstance(o,h5py.Dataset) and "kernel" in n else None)
E
time v/bin/python -I rw.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "def preprocess" -A60 ps.py; grep -n "def postprocess" -A75 ps.py
```

Result: the fetched text is not kept.

```
426:def preprocess(path_image, ct, target_res=1., n_levels=5, crop=None, min_pad=None, path_resample=None):
427-
428-    # read image and corresponding info
429-    im, _, aff, n_dims, n_channels, h, im_res = utils.get_volume_info(path_image, True)
430-    if n_dims == 2 and 1 < n_channels < 4:
431-        raise Exception('either the input is 2D with several channels, or is 3D with at most 3 slices. '
432-                        'Either way, results are going to be poor...')
433-    elif n_dims == 2 and 3 < n_channels < 11:
434-        print('warning: input with very few slices')
435-        n_dims = 3
436-    elif n_dims < 3:
437-        raise Exception('input should have 3 dimensions, had %s' % n_dims)
438-    elif n_dims == 4 and n_channels == 1:
439-        n_dims = 3
440-        im = im[..., 0]
441-    elif n_dims > 3:
442-        raise Exception('input should have 3 dimensions, had %s' % n_dims)
443-    elif n_channels > 1:
444-        print('WARNING: detected more than 1 channel, only keeping the first channel.')
445-        im = im[..., 0]
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > rob.py <<'E'
import sys,time,h5py,torch,torch.nn.functional as F,numpy as np,nibabel as nib,requests,io
from hdr import load
def getw(p):
    f=h5py.File(p); W={}
    f.visititems(lambda n,o: W.__setitem__(n.split("/")[-2]+"."+n.split("/")[-1][:-2],torch.from_numpy(o[()])) if isinstance(o,h5py.Dataset) else None)
    for k in W:
        if k.endswith("kernel"): W[k]=W[k].permute(4,3,0,1,2).contiguous()
    return W
def unet(x,W,p,nskip=0):
    def conv(x,n,a=True):
        x=F.conv3d(x,W[f"{p}_{n}.kernel"],W[f"{p}_{n}.bias"],padding="same"); return F.elu(x,inplace=True) if a else x
    bn=lambda x,n:F.batch_norm(x,W[f"{p}_{n}.moving_mean"],W[f"{p}_{n}.moving_variance"],W[f"{p}_{n}.gamma"],W[f"{p}_{n}.beta"],False,0,1e-3)
    sk=[]
    for l in range(5):
        x=conv(conv(x,f"conv_downarm_{l}_0"),f"conv_downarm_{l}_1")
        if l<4: sk.append(x if l>=nskip else None)
        x=bn(x,f"bn_down_{l}")
        if l<4: x=F.max_pool3d(x,2)
    for l in range(4):
        x=F.interpolate(x,scale_factor=2,mode="nearest"); s=sk.pop()
        if s is not None: x=torch.cat([s,x],1)
        del s
        x=conv(conv(x,f"conv_uparm_{5+l}_0"),f"conv_uparm_{5+l}_1"); x=bn(x,f"bn_up_{l}")
    return conv(x,"likelihood",False)
oh=lambda a,n:F.one_hot(a.argmax(1),n).permute(0,4,1,2,3).float()
L2=np.array([0,2,3,4,5,7,8,10,11,12,13,14,15,16,17,18,24,26,28,41,42,43,44,46,47,49,50,51,52,53,54,58,60])
def robust(c,W,T=None):
    x=torch.from_numpy(c)[None,None]
    with torch.inference_mode():
        t=time.time(); a=oh(unet(x,W,"unet"),5); t1=time.time(); b=oh(unet(a,W,"l2l",2),5); t2=time.time()
        q=torch.softmax(unet(torch.cat([x,b],1),W,"unet2"),1)[0]; print("times",t1-t,t2-t1,time.time()-t2)
    return L2[q.argmax(0).numpy()],a[0].argmax(0).numpy(),b[0].argmax(0).numpy()
def crop(s,X=192,Y=192,pad=16):
    b=s.replace("/","_"); i=nib.as_closest_canonical(load(f"{s}/anat/{b}_T1w.nii.gz")); d=i.get_fdata(dtype=np.float32)
    v=d.mean((1,2)); cx=int((v*np.arange(256)).sum()/v.sum()); x0=min(max(cx-X//2,0),256-X); u=np.where(d.mean((0,2))>20)[0][0]; y0=min(max(u-6,0),64)
    c=np.pad(d[x0:x0+X,y0:y0+192],((0,0),(0,0),(pad,pad))); lo,hi=np.percentile(c,[.5,99.5]); return np.clip((c-lo)/(hi-lo),0,1).astype(np.float32)
if __name__=="__main__":
    W=getw("robust.h5"); s=sys.argv[1]; b=s.replace("/","_")
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    f,a=plt.subplots(3,4,figsize=(20,15)); cb=[7,8,46,47,16]
    for r0,(X,p) in enumerate([(192,16),(160,0)]):
        c=crop(s,X,192,p); S,A,B=robust(c,W); print(c.shape,np.isin(S,[7,8,46,47]).sum(),(S==16).sum(),np.isin(S,[2,3,41,42]).sum())
        for r,sl in enumerate([np.s_[X//2+4,:,:],np.s_[:,62,:],np.s_[X//2-26,:,:]]):
            if r0==0:
                a[r,0].imshow(c[sl].T,origin="lower",cmap="gray"); a[r,1].imshow(B[sl].T,origin="lower")
            q=L2.searchsorted(S[sl]).astype(float); q[q==0]=np.nan
            a[r,2+r0].imshow(c[sl].T,origin="lower",cmap="gray");a[r,2+r0].imshow(q.T,origin="lower",cmap="nipy_spectral",alpha=.7)
    plt.tight_layout(); plt.savefig("rob_"+b+".png",dpi=50)
E
timeout 600 v/bin/python rob.py sub-SCA201/ses-01; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/rob_sub-SCA201_ses-01.png"
}
```

```
times 20.84591507911682 26.28134799003601 21.69029450416565
(192, 192, 192) 143254 15948 1061073
times 14.734208345413208 22.350619792938232 15.44453477859497
(160, 192, 160) 143151 15956 1061788
Thu Dec 31 02:51:34 UTC 2026
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; uv pip install -q -p v/bin/python openvino 2>&1 | tail -3; cat > ovt.py <<'E'
import time,torch,numpy as np,openvino as ov,rob
W=rob.getw("robust.h5")
class U(torch.nn.Module):
    def __init__(s,p,n=0): super().__init__(); s.p,s.n=p,n; [s.register_buffer(k.replace(".","__"),v) for k,v in W.items() if k.startswith(p+"_")]
    def forward(s,x):
        w={k.replace("__","."):v for k,v in s.named_buffers()}; return rob.unet(x,w,s.p,s.n)
c=rob.crop("sub-SCA201/ses-01",160,192,0); x=torch.from_numpy(c)[None,None]
core=ov.Core(); print(ov.__version__)
M={}
t=time.time()
for p,n,ch in [("unet",0,1),("l2l",2,5),("unet2",0,6)]:
    m=ov.convert_model(U(p,n).eval(),example_input=torch.zeros(1,ch,32,32,32)); m.reshape([1,ch,160,192,160])
    M[p]=core.compile_model(m,"CPU",{"INFERENCE_PRECISION_HINT":"f32"})
print("compile",time.time()-t)
def run(p,a): return torch.from_numpy(M[p](a.numpy())[0])
for _ in range(2):
    t=time.time(); a=rob.oh(run("unet",x),5); t1=time.time(); b=rob.oh(run("l2l",a),5); t2=time.time(); q=run("unet2",torch.cat([x,b],1)); print(t1-t,t2-t1,time.time()-t2)
S=rob.L2[q[0].argmax(0).numpy()]; np.save("ov.npy",S)
print(np.isin(S,[7,8,46,47]).sum(),(S==16).sum(),np.isin(S,[2,3,41,42]).sum())
import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
timeout 500 v/bin/python ovt.py; date -u
```

```
Thu Dec 31 02:51:46 UTC 2026
2026.5.1-23908-ab249a03430-releases/2026/5.1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/openvino/frontend/pytorch/ts_decoder.py", line 78, in __init__
    pt_module = self._get_scripted_model(
        pt_module, example_input, skip_freeze, trace_kwargs)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/openvino/frontend/pytorch/ts_decoder.py", line 189, in _get_scripted_model
    scripted = torch.jit.trace(
               ^^^^^^^^^^^^^^^
AttributeError: module 'torch.jit' has no attribute 'trace'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/w/ovt.py", line 12, in <module>
    m=ov.convert_model(U(p,n).eval(),example_input=torch.zeros(1,ch,32,32,32)); m.reshape([1,ch,160,192,160])
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/openvino/tools/ovc/convert.py", line 115, in convert_model
    ov_model, _ = _convert(cli_parser, params, True)
                  ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/openvino/tools/ovc/convert_impl.py", line 587, in _convert
[... 21 more lines not kept]
```

**Agent**

This torch build has no tracing, so I'll build the graph directly with OpenVINO operations. That also removes the torch dependency.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ovt.py <<'E'
import time,numpy as np,openvino as ov,openvino.opset13 as op,rob
W={k:v.numpy() for k,v in rob.getw("robust.h5").items()}
def graph(p,ch,shape,nskip=0):
    C=lambda a:op.constant(np.ascontiguousarray(a),dtype=np.float32)
    def conv(x,n,act=True):
        k=W[f"{p}_{n}.kernel"]; r=k.shape[2]//2
        x=op.convolution(x,C(k),[1]*3,[r]*3,[r]*3,[1]*3); x=op.add(x,C(W[f"{p}_{n}.bias"].reshape(1,-1,1,1,1))); return op.elu(x,1.0) if act else x
    def bn(x,n):
        g,b,m,v=(W[f"{p}_{n}.{q}"].reshape(1,-1,1,1,1) for q in ("gamma","beta","moving_mean","moving_variance")); s=g/np.sqrt(v+1e-3)
        return op.add(op.multiply(x,C(s)),C(b-m*s))
    inp=x=op.parameter([1,ch,*shape],np.float32); sk=[]
    for l in range(5):
        x=conv(conv(x,f"conv_downarm_{l}_0"),f"conv_downarm_{l}_1"); sk.append(x); x=bn(x,f"bn_down_{l}")
        if l<4: x=op.max_pool(x,[2]*3,[1]*3,[0]*3,[0]*3,[2]*3).output(0)
    for l in range(4):
        s=[d//2**(3-l) for d in shape]
        x=op.interpolate(x,np.array(s,np.int64),"nearest","sizes",axes=np.array([2,3,4],np.int64),coordinate_transformation_mode="asymmetric",nearest_mode="floor")
        if 3-l>=nskip: x=op.concat([sk[3-l],x],1)
        x=bn(conv(conv(x,f"conv_uparm_{5+l}_0"),f"conv_uparm_{5+l}_1"),f"bn_up_{l}")
    return ov.Model([conv(x,"likelihood",False)],[inp])
if __name__=="__main__":
    c=rob.crop("sub-SCA201/ses-01",160,192,0); sh=c.shape; core=ov.Core(); t=time.time()
    M={p:core.compile_model(graph(p,ch,sh,n),"CPU",{"INFERENCE_PRECISION_HINT":"f32"}) for p,ch,n in [("unet",1,0),("l2l",5,2),("unet2",6,0)]}; print("compile",time.time()-t)
    oh=lambda a:np.eye(5,dtype=np.float32)[a[0].argmax(0)].transpose(3,0,1,2)[None].copy()
    x=c[None,None]
    for _ in range(2):
        t=time.time(); a=oh(M["unet"](x)[0]); t1=time.time(); b=oh(M["l2l"](a)[0]); t2=time.time(); q=M["unet2"](np.concatenate([x,b],1))[0]; print(t1-t,t2-t1,time.time()-t2)
    S=rob.L2[q[0].argmax(0)]
    print(np.isin(S,[7,8,46,47]).sum(),(S==16).sum(),np.isin(S,[2,3,41,42]).sum())
    T=rob.robust(c,rob.getw("robust.h5"))[0]; print("agreement with torch",(S==T).mean(),(S!=T).sum())
    import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
timeout 500 v/bin/python ovt.py; date -u
```

```
compile 0.6188700199127197
9.416440963745117 17.17856454849243 10.572376251220703
8.960447788238525 16.541454076766968 9.426911354064941
143151 15956 1061789
times 15.091407775878906 21.753862142562866 15.346564769744873
agreement with torch 0.9999997965494791 1
13.015632
Thu Dec 31 02:54:14 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/mascalchi-2018; cat > entries/mascalchi-2018/sca2.py <<'E'
"""Loading and measures for OpenNeuro ds001378, snapshot 00003 (Mascalchi et al. 2018, SCA2 and controls).

Where each choice comes from. M1 to M7 are the shared methods in the opening comment of
claims/mascalchi-2018.yaml, which cite the paper; "assumption" and "standard choice" are the author's.

- Regions (M1). The paper used FreeSurfer 5.3 and edited brainstem and cerebellum by hand. Neither can be run
  here, so the labels come from SynthSeg 2.0 robust (Billot et al. 2023), the network FreeSurfer ships as
  `mri_synthseg --robust`, which gives FreeSurfer's label numbers. Its weights are read from FreeSurfer's own
  server by their SHA-256. ASSUMPTION: these labels stand in for the edited FreeSurfer ones.
- Head motion and eddy currents (M2). Affine, 12 degrees of freedom, each volume to the b0 image, as FDT's
  eddy_correct does, with SimpleITK and mutual information in place of FLIRT. Linear interpolation
  (eddy_correct's default). Gradient directions are rotated by the rotational part (Methods, DTI processing).
- Brain mask (M2). BET at its default threshold 0.5, in the Python version `brainextractor`, on the b0 image
  resampled to 2 mm cubes, which that version needs.
- Tensor (M2). RESTORE (Chang et al. 2005): nonlinear least squares, Geman-McClure reweighting where a residual
  passes 3 noise SDs, exclusion of those measurements, refit. Written here for all voxels at once.
- Noise level (M2, open). Main: from the air around the head in the b0 image. Second: from the residuals of a
  linear fit in the brain. Both are the subject's own images, as M2 asks.
- T1 to b0 (M4). Affine, 12 degrees of freedom, SimpleITK with mutual information in place of FLIRT.
- Histograms (M5). Bin widths and centers as M5 gives them.
"""
import gzip
import hashlib
import io
import os

import numpy as np
import requests

DATASET, TAG = "ds001378", "00003"          # OPENNEURO:ds001378, snapshot 00003
DOI = "10.18112/openneuro.ds001378.v00003"
API = "https://openneuro.org/crn/graphql"
ANNEX = "https://surfer.nmr.mgh.harvard.edu/pub/dist/freesurfer/repo/annex.git/annex/objects"
WEIGHTS = "SHA256E-s214606800--7bc30bf5c3d204f20c4a6cb5a283aedbcab6af1de927cda783f59b67d19cb01c.0.h5"

# FreeSurfer label numbers, in the order of the network's 33 outputs (synthseg_segmentation_labels_2.0.npy, sorted)
LABELS = np.array([0, 2, 3, 4, 5, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 24, 26, 28,
                   41, 42, 43, 44, 46, 47, 49, 50, 51, 52, 53, 54, 58, 60])
CORTEX_WM = [2, 3, 41, 42]
DEEP = [10, 11, 12, 13, 17, 18, 26, 28, 49, 50, 51, 52, 53, 54, 58, 60]   # with hippocampus, amygdala, ventral DC (M1 a)
CEREBELLUM, BRAINSTEM = [7, 8, 46, 47], [16]
REGIONS = {"cerebrum": CORTEX_WM + DEEP, "brainstem-cerebellum": CEREBELLUM + BRAINSTEM,
           "cerebrum, no deep GM": CORTEX_WM}

INDICES = ["MD", "FA", "AD", "RD", "MO"]
METRICS = ["median", "peak location", "peak height"]
CENTERS = {"MD": np.linspace(0, 5, 100), "AD": np.linspace(0, 5, 100), "RD": np.linspace(0, 5, 100),
           "FA": np.linspace(0, 1, 34), "MO": np.linspace(-1, 1, 25)}      # M5


# ---------------------------------------------------------------- reading
def get(url, tries=4):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise


def list_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
         % (DATASET, TAG))
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def path(sub, ses, kind):
    folder = "anat" if kind.startswith("T1w") else "dwi"
    return f"{sub}/{ses}/{folder}/{sub}_{ses}_{kind}"


def nifti(files, name):
    import nibabel as nib
    img = nib.Nifti1Image.from_bytes(gzip.decompress(get(files[name]["urls"][0])))
    return nib.as_closest_canonical(img)


def gradients(files, sub, ses):
    t = lambda k: np.loadtxt(io.StringIO(get(files[path(sub, ses, k)]["urls"][0]).decode()))
    return t("dwi.bval"), t("dwi.bvec").T


# ---------------------------------------------------------------- registration
def to_sitk(a, affine):
    """A SimpleITK image in nibabel's RAS world. The affine's columns are orthogonal for these files."""
    import SimpleITK as sitk
    im = sitk.GetImageFromArray(np.ascontiguousarray(a.T.astype(np.float32)))
    zoom = np.linalg.norm(affine[:3, :3], axis=0)
    im.SetSpacing(zoom.tolist())
    im.SetDirection((affine[:3, :3] / zoom).ravel().tolist())
    im.SetOrigin(affine[:3, 3].tolist())
    return im


def register(fixed, moving, mask, dof=12, shrink=(4, 2, 1), smooth=(4, 2, 0), start=None):
    """Affine from fixed to moving world points that maximises Mattes mutual information over a mask.

    Every voxel of the mask is used, so there is no random sampling."""
    import SimpleITK as sitk
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    tx = sitk.AffineTransform(3) if dof == 12 else sitk.Euler3DTransform()
    idx = np.argwhere(sitk.GetArrayViewFromImage(mask) > 0).mean(0)[::-1]
    tx.SetCenter(fixed.TransformContinuousIndexToPhysicalPoint(idx.tolist()))
    if start is not None:
        tx.SetMatrix(start.GetMatrix())
        tx.SetCenter(start.GetCenter())
        tx.SetTranslation(start.GetTranslation())
    r = sitk.ImageRegistrationMethod()
    r.SetMetricAsMattesMutualInformation(32)
    r.SetMetricSamplingStrategy(r.NONE)
    r.SetMetricFixedMask(mask)
    r.SetInterpolator(sitk.sitkLinear)
    r.SetOptimizerAsRegularStepGradientDescent(1.0, 0.005, 100, relaxationFactor=0.5)
    r.SetOptimizerScalesFromPhysicalShift()
    r.SetShrinkFactorsPerLevel(list(shrink))
    r.SetSmoothingSigmasPerLevel(list(smooth))
    r.SmoothingSigmasAreSpecifiedInPhysicalUnitsOn()
    r.SetInitialTransform(tx, inPlace=True)
    r.Execute(fixed, moving)
    return tx, r.GetMetricValue()


def matrix(tx):
    """The 4 x 4 matrix of a SimpleITK affine or rigid transform."""
    m = np.array(tx.GetMatrix()).reshape(3, 3)
    c, t = np.array(tx.GetCenter()), np.array(tx.GetTranslation())
    out = np.eye(4)
    out[:3, :3], out[:3, 3] = m, t + c - m @ c
    return out


def rotation_of(m):
    """The rotational part of a 3 x 3 matrix (polar decomposition)."""
    u, _, v = np.linalg.svd(m)
    return u @ v


# ---------------------------------------------------------------- brain mask and noise
def bet(b0, affine):
    """BET at threshold 0.5 on the b0 image, on 2 mm cubes, brought back to the image's grid."""
    import contextlib
    import nibabel as nib
    from brainextractor import BrainExtractor
    from scipy import ndimage as ndi
    zoom = np.linalg.norm(affine[:3, :3], axis=0)
    n = np.round((np.array(b0.shape) - 1) * zoom / 2).astype(int) + 1
    grid = np.meshgrid(*[np.arange(k) * 2 / z for k, z in zip(n, zoom)], indexing="ij")
    iso = np.clip(ndi.map_coordinates(b0, grid, order=1), 0, None)
    with contextlib.redirect_stdout(io.StringIO()):
        ex = BrainExtractor(nib.Nifti1Image(iso.astype(np.float32), np.diag([2., 2, 2, 1])))
        ex.run()
        m = ex.compute_mask()
    back = np.meshgrid(*[np.arange(k) * z / 2 for k, z in zip(b0.shape, zoom)], indexing="ij")
    return ndi.map_coordinates(np.asarray(m, np.float32), back, order=1) >= 0.5


def noise_from_air(b0, mask):
    """Noise SD from the air: the voxels further than 20 mm from the brain mask with a signal above zero, in the
    lower half of their values. In air the magnitude is Rayleigh distributed, with median sigma * sqrt(2 ln 2);
    the median is taken after leaving out values above 3 times the first median (skin, eyes, ghosts)."""
    from scipy import ndimage as ndi
    far = ~ndi.binary_dilation(mask, iterations=10)
    v = b0[far & (b0 > 0)]
    v = v[v < 3 * np.median(v)]
    return float(np.median(v) / np.sqrt(2 * np.log(2)))


# ---------------------------------------------------------------- tensor
def design(bval, bvec):
    g, b = bvec, bval / 1000.0                                   # diffusivities in 10^-3 mm2/s
    return np.column_stack([np.ones(len(b)), -b * g[:, 0]**2, -b * g[:, 1]**2, -b * g[:, 2]**2,
                            -2 * b * g[:, 0] * g[:, 1], -2 * b * g[:, 0] * g[:, 2], -2 * b * g[:, 1] * g[:, 2]])


def _solve(X, y, w, p, iters=30):
    """Weighted Levenberg-Marquardt fit of y = exp(X p), for all voxels at once."""
    lam = np.full(len(y), 1e-3)
    f = np.exp(np.clip(p @ X.T, -50, 50))
    cost = (w * (y - f)**2).sum(1)
    live = np.ones(len(y), bool)
    for _ in range(iters):
        i = np.flatnonzero(live)
        if not len(i):
            break
        J = f[i][:, :, None] * X[None]
        JW = J * w[i][:, :, None]
        A = np.einsum("nij,nik->njk", JW, J)
        g = np.einsum("nij,ni->nj", JW, y[i] - f[i])
        d = np.einsum("njj->nj", A)
        A[:, np.arange(7), np.arange(7)] += lam[i][:, None] * d + 1e-9 * d.max(1, keepdims=True) + 1e-12
        step = np.linalg.solve(A, g[..., None])[..., 0]
        q = p[i] + step
        fq = np.exp(np.clip(q @ X.T, -50, 50))
        cq = (w[i] * (y[i] - fq)**2).sum(1)
        ok = cq <= cost[i]
        done = ok & (cost[i] - cq <= 1e-7 * cost[i])
        j = i[ok]
        p[j], f[j], cost[j] = q[ok], fq[ok], cq[ok]
        lam[i] = np.where(ok, lam[i] / 10, lam[i] * 10)
        live[i[done | (lam[i] > 1e8)]] = False
    return p, f


def linear_fit(X, y):
    """Weighted log-linear fit: the start of RESTORE, and the variant that decides nothing (M2)."""
    y = np.maximum(y, 1e-3)
    p = np.log(y) @ np.linalg.pinv(X).T
    w = np.exp(2 * np.clip(p @ X.T, -50, 50))
    A = np.einsum("ni,ij,ik->njk", w, X, X)
    A[:, np.arange(7), np.arange(7)] *= 1 + 1e-9
    return np.linalg.solve(A, np.einsum("ni,ij,ni->nj", w, X, np.log(y))[..., None])[..., 0]


def restore(X, y, sigma, start=None, rounds=10):
    """RESTORE (Chang, Jones and Pierpaoli 2005). Returns the parameters and the measurements left out per voxel."""
    p = (linear_fit(X, y) if start is None else start).copy()
    one = np.ones_like(y)
    p, f = _solve(X, y, one, p)
    out = np.zeros(len(y), int)
    bad = np.flatnonzero((np.abs(y - f) > 3 * sigma).any(1))
    if len(bad):
        yb, pb, fb = y[bad], p[bad].copy(), f[bad]
        for _ in range(rounds):                                  # Geman-McClure weights
            r = yb - fb
            c = 1.4826 * np.median(np.abs(r - np.median(r, 1, keepdims=True)), 1, keepdims=True)
            w = 1 / (r**2 + np.maximum(c, 1e-3)**2)
            w /= w.max(1, keepdims=True)
            old = fb
            pb, fb = _solve(X, yb, w, pb, 10)
            if np.abs(fb - old).max() < 0.01 * sigma:
                break
        keep = (np.abs(yb - fb) <= 3 * sigma).astype(float)
        keep[:, 0] = 1                                           # the only b0 image cannot be left out
        few = keep.sum(1) < 7                                    # too few left for a tensor: keep all
        keep[few] = 1
        p[bad], _ = _solve(X, yb, keep, pb)
        out[bad] = (keep == 0).sum(1)
    return p, out


def indices_of(p):
    """MD, FA, AD, RD and MO from tensor parameters (M3), with NaN where the fit failed."""
    D = p[:, [1, 4, 5, 4, 2, 6, 5, 6, 3]].reshape(-1, 3, 3)
    good = np.isfinite(D).all((1, 2))
    ev = np.full((len(p), 3), np.nan)
    ev[good] = np.linalg.eigvalsh(D[good])[:, ::-1]
    md = ev.mean(1)
    dev = ev - md[:, None]
    norm = np.sqrt((dev**2).sum(1))
    fa = np.clip(np.sqrt(1.5) * norm / np.sqrt((ev**2).sum(1)), 0, 1)
    mo = np.clip(3 * np.sqrt(6) * np.prod(dev / norm[:, None], axis=1), -1, 1)
    return dict(MD=md, FA=fa, AD=ev[:, 0], RD=ev[:, 1:].mean(1), MO=mo)


# ---------------------------------------------------------------- one session's diffusion data
def process_dwi(files, sub, ses):
    """Diffusion maps of one session, and the affine from its b0 image to its T1 image."""
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
    import SimpleITK as sitk
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        img = nifti(files, path(sub, ses, "dwi.nii.gz"))
        d, A = np.clip(img.get_fdata(dtype=np.float32), 0, None), img.affine
        bval, bvec = gradients(files, sub, ses)
        b0 = d[..., 0]
        mask = bet(b0, A)
        sigma = noise_from_air(b0, mask)
        fixed = to_sitk(b0, A)
        m = to_sitk(mask, A)
        m = sitk.Cast(m > 0.5, sitk.sitkUInt8)
        moved, mats = [b0], [np.eye(4)]
        g = bvec.copy()
        g[:, 0] *= -1 if np.linalg.det(A[:3, :3]) > 0 else 1     # bvecs are in FSL's radiological voxel axes
        R0 = rotation_of(A[:3, :3])
        for k in range(1, d.shape[3]):
            mov = to_sitk(d[..., k], A)
            tx, _ = register(fixed, mov, m, shrink=(4, 2), smooth=(4, 2))
            M = matrix(tx)
            mats.append(M)
            moved.append(np.clip(sitk.GetArrayFromImage(
                sitk.Resample(mov, fixed, tx, sitk.sitkLinear, 0.0)).T, 0, None))
            g[k] = R0.T @ rotation_of(M[:3, :3]).T @ R0 @ g[k]   # moving frame to b0 frame
        Y = np.stack(moved, -1)[mask].astype(float)
        X = design(bval, g)
        lin = linear_fit(X, Y)
        res = Y - np.exp(np.clip(lin @ X.T, -50, 50))
        sigma2 = float(1.4826 * np.median(np.abs(res[:, 1:])) * np.sqrt(len(bval) / (len(bval) - 7)))
        fits = {}
        dropped = {}
        for name, s in (("restore", sigma), ("restore, residual noise", sigma2)):
            p, o = restore(X, Y, s, lin)
            fits[name], dropped[name] = p, o
        fits["linear"] = lin
        maps = {k: {n: v.astype(np.float32) for n, v in indices_of(p).items()} for k, p in fits.items()}
        t1 = nifti(files, path(sub, ses, "T1w.nii.gz"))
        t1d = np.clip(t1.get_fdata(dtype=np.float32), 0, None)
        mt = to_sitk(t1d, t1.affine)
        tr, mi0 = register(fixed, mt, m, dof=6)
        ta, mi = register(fixed, mt, m, start=tr)
        T = matrix(ta)
    return dict(sub=sub, ses=ses, affine=A, shape=b0.shape, mask=mask, maps=maps, b0_to_t1=T, mi=mi,
                rigid=matrix(tr), sigma=sigma, sigma_residual=sigma2, n_dir=int((bval > 0).sum()),
                dropped={k: float((v > 0).mean()) for k, v in dropped.items()}, mats=np.array(mats), b0=b0)


# ---------------------------------------------------------------- segmentation
class Segmenter:
    """SynthSeg 2.0 robust: a U-Net to five tissue groups, a U-Net that cleans them, and a U-Net to 33 labels
    from the image and the cleaned groups (SynthSeg/predict_synthseg.py, build_model). Run in OpenVINO."""
    SHAPE = (160, 192, 160)

    def __init__(self):
        import h5py
        import openvino as ov
        md5 = hashlib.md5(WEIGHTS.encode()).hexdigest()
        raw = get(f"{ANNEX}/{md5[:3]}/{md5[3:6]}/{WEIGHTS}/{WEIGHTS}")
        assert hashlib.sha256(raw).hexdigest() in WEIGHTS, "the weights are not the file FreeSurfer names"
        self.w = {}

        def visit(name, o):
            if isinstance(o, h5py.Dataset):
                a = o[()]
                self.w[".".join(name[:-2].split("/")[-2:])] = a.transpose(4, 3, 0, 1, 2) if a.ndim == 5 else a
        with h5py.File(io.BytesIO(raw)) as f:
            f.visititems(visit)
        core = ov.Core()
        self.nets = [core.compile_model(self._graph(p, ch, skip), "CPU", {"INFERENCE_PRECISION_HINT": "f32"})
                     for p, ch, skip in (("unet", 1, 0), ("l2l", 5, 2), ("unet2", 6, 0))]
        self.w = None

    def _graph(self, p, channels, no_skip):
        import openvino as ov
        import openvino.opset13 as op
        W = self.w
        C = lambda a: op.constant(np.ascontiguousarray(a), dtype=np.float32)

        def conv(x, n, act=True):
            k = W[f"{p}_{n}.kernel"]
            r = [k.shape[2] // 2] * 3
            x = op.add(op.convolution(x, C(k), [1] * 3, r, r, [1] * 3), C(W[f"{p}_{n}.bias"].reshape(1, -1, 1, 1, 1)))
            return op.elu(x, 1.0) if act else x

        def norm(x, n):
            g, b, m, v = (W[f"{p}_{n}.{q}"].reshape(1, -1, 1, 1, 1)
                          for q in ("gamma", "beta", "moving_mean", "moving_variance"))
            s = g / np.sqrt(v + 1e-3)
            return op.add(op.multiply(x, C(s)), C(b - m * s))
        inp = x = op.parameter([1, channels, *self.SHAPE], np.float32)
        skips = []
        for l in range(5):
            x = conv(conv(x, f"conv_downarm_{l}_0"), f"conv_downarm_{l}_1")
            skips.append(x)
            x = norm(x, f"bn_down_{l}")
            if l < 4:
                x = op.max_pool(x, [2] * 3, [1] * 3, [0] * 3, [0] * 3, [2] * 3).output(0)
        for l in range(4):
            size = np.array([d // 2**(3 - l) for d in self.SHAPE], np.int64)
            x = op.interpolate(x, size, "nearest", "sizes", axes=np.array([2, 3, 4], np.int64),
                               coordinate_transformation_mode="asymmetric", nearest_mode="floor")
            if 3 - l >= no_skip:
                x = op.concat([skips[3 - l], x], 1)
            x = norm(conv(conv(x, f"conv_uparm_{5 + l}_0"), f"conv_uparm_{5 + l}_1"), f"bn_up_{l}")
        return ov.Model([conv(x, "likelihood", False)], [inp])

    def __call__(self, t1):
        """FreeSurfer labels on the T1 image's grid (closest canonical orientation, 1 mm)."""
        from scipy import ndimage as ndi
        d = t1.get_fdata(dtype=np.float32)
        X, Y, Z = self.SHAPE
        v = d.mean((1, 2))
        x0 = int(np.clip(round((v * np.arange(len(v))).sum() / v.sum()) - X // 2, 0, d.shape[0] - X))
        back = np.flatnonzero(d.mean((0, 2)) > 20)[0]            # back of the head
        y0 = int(np.clip(back - 6, 0, d.shape[1] - Y))
        c = d[x0:x0 + X, y0:y0 + Y, :Z]
        lo, hi = np.percentile(c, [0.5, 99.5])
        c = np.clip((c - lo) / (hi - lo), 0, 1).astype(np.float32)[None, None]
        hot = lambda a: np.eye(5, dtype=np.float32)[a[0].argmax(0)].transpose(3, 0, 1, 2)[None].copy()
        groups = hot(self.nets[1](hot(self.nets[0](c)[0]))[0])
        lab = LABELS[self.nets[2](np.concatenate([c, groups], 1))[0][0].argmax(0)]
        # the largest connected piece of each region, as SynthSeg's own postprocessing keeps it
        for ids in (REGIONS["cerebrum"] + [4, 5, 43, 44, 14], CEREBELLUM + BRAINSTEM):
            m = np.isin(lab, ids)
            cc, n = ndi.label(m)
            if n > 1:
                lab[m & (cc != np.bincount(cc[m]).argmax())] = 0
        out = np.zeros(d.shape, np.int16)
        out[x0:x0 + X, y0:y0 + Y, :Z] = lab
        return out


def region_masks(labels, t1_affine, s):
    """Region masks on the b0 grid: (a) nearest neighbour, (b) trilinear kept at 0.5 or more (M4)."""
    from scipy import ndimage as ndi
    vox = np.linalg.inv(t1_affine) @ s["b0_to_t1"] @ s["affine"]
    ijk = np.indices(s["shape"]).reshape(3, -1)
    xyz = (vox[:3, :3] @ ijk + vox[:3, 3:])
    near = ndi.map_coordinates(labels, xyz, order=0, cval=0).reshape(s["shape"])
    out = {}
    for name, ids in REGIONS.items():
        m = np.isin(labels, ids)
        out[name] = {"nearest": np.isin(near, ids),
                     "trilinear": ndi.map_coordinates(m.astype(np.float32), xyz, order=1).reshape(s["shape"]) >= 0.5}
    return out


# ---------------------------------------------------------------- histograms
def histogram(v, index):
    """Fraction of voxels in each bin; values beyond the ends go to the end bins (M5)."""
    c = CENTERS[index]
    k = np.clip(np.round((v - c[0]) / (c[1] - c[0])), 0, len(c) - 1).astype(int)
    return np.bincount(k, minlength=len(c)) / len(v)


def region_values(s, region_mask, fit, index, voxels):
    """The voxel values of a region. voxels: 'all' (M5 a), 'tensor' (M5 b) or 'mixed' (M5 c)."""
    vals = np.zeros(s["shape"], np.float32)
    vals[s["mask"]] = np.nan_to_num(s["maps"][fit][index])
    if voxels == "tensor":
        return vals[region_mask & s["mask"]]
    v = vals[region_mask]
    return v[v > 0] if voxels == "mixed" and index in ("MD", "AD", "RD") else v


def metrics(v, index):
    h = histogram(v, index)
    k = int(h.argmax())
    return float(np.median(v)), float(CENTERS[index][k]), float(h[k]), h
E
cd $TMPDIR/w; uv pip install -q -p v/bin/python threadpoolctl; cat > t1.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,sys.argv[1]); import sca2,numpy as np
np.set_printoptions(precision=4,suppress=True)
F=sca2.list_files(); t=time.time(); s=sca2.process_dwi(F,sys.argv[2],sys.argv[3]); print(sys.argv[2:],"time",round(time.time()-t,1),"rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print("mask ml",s["mask"].sum()*12/1000,"sigma",s["sigma"],s["sigma_residual"],"dropped",s["dropped"],"mi",s["mi"])
print("T1 affine\n",s["b0_to_t1"]); 
for M in s["mats"][[1,4,8,11]]: print(np.linalg.svd(M[:3,:3])[1],M[:3,3], np.degrees(np.arccos((np.trace(sca2.rotation_of(M[:3,:3]))-1)/2)))
for f in s["maps"]: print(f,{k:round(float(np.nanmedian(v)),3) for k,v in s["maps"][f].items()})
pickle.dump(s,open(f"s_{sys.argv[2]}_{sys.argv[3]}.pkl","wb"))
E
R=entries/mascalchi-2018
export OMP_NUM_THREADS=1
(timeout 900 v/bin/python t1.py $R sub-SCA201 ses-01 > a.log 2>&1 & timeout 900 v/bin/python t1.py $R sub-control15 ses-01 > b.log 2>&1 & timeout 900 v/bin/python t1.py $R sub-SCA206 ses-02 > c.log 2>&1 & wait); cat a.log b.log c.log; date -u
```

```
['sub-SCA201', 'ses-01'] time 85.2 rss 1.3516
mask ml 1697.484 sigma 5.446237489470887 13.017982796733486 dropped {'restore': 0.6968690131983571, 'restore, residual noise': 0.06861449062259202} mi -0.5125522227011979
T1 affine
 [[ 0.994   0.0001  0.003  -1.6488]
 [ 0.0053  0.9947 -0.0331 -1.2155]
 [-0.0017  0.0057  0.9866  2.0899]
 [ 0.      0.      0.      1.    ]]
[1.0269 1.0008 0.9974] [-0.4851 -0.3723 -0.5027] 1.6470113694042317
[1.018  0.9903 0.9896] [-0.5238 -0.1705 -0.6155] 1.2227440371478273
[1.0203 0.996  0.9904] [-0.7968  2.1816 -0.8029] 1.7324351933175586
[1.0306 1.0074 0.9991] [-1.6618  1.4699 -0.9945] 2.329141100837639
restore {'MD': 1.106, 'FA': 0.174, 'AD': 1.362, 'RD': 1.003, 'MO': 0.232}
restore, residual noise {'MD': 1.105, 'FA': 0.162, 'AD': 1.35, 'RD': 1.009, 'MO': 0.226}
linear {'MD': 1.11, 'FA': 0.163, 'AD': 1.353, 'RD': 1.014, 'MO': 0.223}
['sub-control15', 'ses-01'] time 81.2 rss 1.355976
mask ml 1612.464 sigma 4.6877585909003425 10.169144604933582 dropped {'restore': 0.5966123894859048, 'restore, residual noise': 0.05754174976929718} mi -0.37324158848710626
T1 affine
 [[ 1.0007  0.0095 -0.0137 -1.7754]
 [-0.0074  0.9946 -0.0141 -1.1518]
 [ 0.0152  0.028   0.9974 -1.5795]
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; unset OMP_NUM_THREADS; cat > t2.py <<'E'
import sys,time,pickle; sys.path.insert(0,sys.argv[1]); import sca2,numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F=sca2.list_files(); S=sca2.Segmenter()
f,ax=plt.subplots(3,4,figsize=(22,14))
for r,(a,b) in enumerate([("sub-SCA201","ses-01"),("sub-control15","ses-01"),("sub-SCA206","ses-02")]):
    s=pickle.load(open(f"s_{a}_{b}.pkl","rb")); t1=sca2.nifti(F,sca2.path(a,b,"T1w.nii.gz")); t=time.time(); L=S(t1); t=time.time()-t
    M=sca2.region_masks(L,t1.affine,s); print(a,b,"seg s",round(t,1),{k:(int(v["nearest"].sum()),int(v["trilinear"].sum()),round(float((v["nearest"]&~s["mask"]).sum()/v["nearest"].sum()),4)) for k,v in M.items()})
    for reg in ["cerebrum","brainstem-cerebellum"]:
      for fit in s["maps"]:
        print("  ",reg,fit,{i:tuple(round(x,3) for x in sca2.metrics(sca2.region_values(s,M[reg]["nearest"],fit,i,"all"),i)[:3]) for i in sca2.INDICES})
    bc=M["brainstem-cerebellum"]["nearest"]; ce=M["cerebrum"]["nearest"]; md=np.zeros(s["shape"]); md[s["mask"]]=s["maps"]["restore"]["MD"]
    c=np.argwhere(bc).mean(0).astype(int)
    for k,(im,sl) in enumerate([(s["b0"],np.s_[c[0]-8,:,:]),(s["b0"],np.s_[:,c[1]-8,:]),(s["b0"],np.s_[:,:,c[2]]),(md,np.s_[:,:,c[2]])]):
        q=ax[r,k]; q.imshow(im[sl].T,origin="lower",cmap="gray",vmax=np.percentile(im,99.3) if k<3 else 2.5,aspect=1.5 if k<2 else 1)
        q.contour(bc[sl].T,[.5],colors="r",linewidths=.8); q.contour(ce[sl].T,[.5],colors="c",linewidths=.5); q.contour(s["mask"][sl].T,[.5],colors="y",linewidths=.6)
plt.tight_layout(); plt.savefig("ov.png",dpi=48)
import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
v/bin/python t2.py $R; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t2.py", line 1, in <module>
    import sys,time,pickle; sys.path.insert(0,sys.argv[1]); import sca2,numpy as np
                                              ~~~~~~~~^^^
IndexError: list index out of range
Thu Dec 31 02:57:32 UTC 2026
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ov.png"
}
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=entries/mascalchi-2018; v/bin/python t2.py $R; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=entries/mascalchi-2018; OMP_NUM_THREADS=1 v/bin/python -c "
import sys;sys.path.insert(0,'$R');import sca2,cProfile,pstats
F=sca2.list_files();cProfile.run('sca2.process_dwi(F,\"sub-control01\",\"ses-02\")','p.prof')
pstats.Stats('p.prof').sort_stats('cumtime').print_stats('sca2|main.py')" | head -40
```

```
sub-SCA201 ses-01 seg s 37.3 {'cerebrum': (95470, 95548, 0.0053), 'brainstem-cerebellum': (13446, 13508, 0.0046), 'cerebrum, no deep GM': (90933, 91072, 0.0056)}
   cerebrum restore {'MD': (0.883, 0.758, 0.091), 'FA': (0.196, 0.091, 0.112), 'AD': (1.15, 1.061, 0.065), 'RD': (0.77, 0.657, 0.085), 'MO': (0.252, 0.917, 0.072)}
   cerebrum restore, residual noise {'MD': (0.882, 0.808, 0.093), 'FA': (0.185, 0.091, 0.119), 'AD': (1.143, 1.01, 0.066), 'RD': (0.774, 0.657, 0.085), 'MO': (0.25, 0.917, 0.073)}
   cerebrum linear {'MD': (0.885, 0.808, 0.094), 'FA': (0.184, 0.091, 0.12), 'AD': (1.145, 1.01, 0.066), 'RD': (0.777, 0.657, 0.086), 'MO': (0.248, 0.917, 0.073)}
   brainstem-cerebellum restore {'MD': (1.726, 1.01, 0.027), 'FA': (0.131, 0.121, 0.201), 'AD': (1.957, 1.263, 0.027), 'RD': (1.615, 0.909, 0.026), 'MO': (0.214, 0.917, 0.063)}
   brainstem-cerebellum restore, residual noise {'MD': (1.729, 0.96, 0.027), 'FA': (0.123, 0.091, 0.217), 'AD': (1.947, 1.313, 0.026), 'RD': (1.621, 1.566, 0.025), 'MO': (0.224, 0.917, 0.065)}
   brainstem-cerebellum linear {'MD': (1.733, 0.96, 0.027), 'FA': (0.123, 0.091, 0.218), 'AD': (1.952, 1.313, 0.025), 'RD': (1.628, 0.859, 0.026), 'MO': (0.227, 0.917, 0.067)}
sub-control15 ses-01 seg s 35.9 {'cerebrum': (87750, 87844, 0.0067), 'brainstem-cerebellum': (14210, 14213, 0.0132), 'cerebrum, no deep GM': (82732, 82795, 0.0071)}
   cerebrum restore {'MD': (0.818, 0.758, 0.134), 'FA': (0.193, 0.091, 0.115), 'AD': (1.061, 0.96, 0.088), 'RD': (0.71, 0.606, 0.101), 'MO': (0.296, 0.917, 0.081)}
   cerebrum restore, residual noise {'MD': (0.817, 0.758, 0.134), 'FA': (0.185, 0.091, 0.122), 'AD': (1.055, 0.96, 0.089), 'RD': (0.712, 0.657, 0.102), 'MO': (0.307, 0.917, 0.082)}
   cerebrum linear {'MD': (0.819, 0.758, 0.134), 'FA': (0.184, 0.091, 0.123), 'AD': (1.056, 0.96, 0.09), 'RD': (0.713, 0.657, 0.103), 'MO': (0.309, 0.917, 0.083)}
   brainstem-cerebellum restore {'MD': (0.818, 0.707, 0.109), 'FA': (0.193, 0.152, 0.139), 'AD': (1.049, 0.909, 
[... 12 more lines not kept]
```

```
Thu Dec 31 03:00:42 2026    p.prof

         1930424 function calls (1877215 primitive calls) in 62.470 seconds

   Ordered by: cumulative time
   List reduced from 8374 to 28 due to restriction <'sca2|main.py'>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.033    0.033   62.461   62.461 entries/mascalchi-2018/sca2.py:260(process_dwi)
       17    0.002    0.000   34.945    2.056 entries/mascalchi-2018/sca2.py:99(register)
        2    0.121    0.061   14.031    7.016 entries/mascalchi-2018/sca2.py:218(restore)
       24    3.502    0.146   13.298    0.554 entries/mascalchi-2018/sca2.py:179(_solve)
        1    0.001    0.001   11.244   11.244 entries/mascalchi-2018/sca2.py:143(bet)
        1    5.792    5.792    9.010    9.010 /tmp/claude-1001/w/v/lib/python3.13/site-packages/brainextractor/main.py:256(run)
     1002    2.529    0.003    3.236    0.003 /tmp/claude-1001/w/v/lib/python3.13/site-packages/brainextractor/main.py:226(update_surface_attributes)
        1    0.021    0.021    0.900    0.900 /tmp/claude-1001/w/v/lib/python3.13/site-packages/brainextractor/main.py:25(__init__)
        1    0.000    0.000    0.826    0.826 /tmp/claude-1001/w/v/lib/python3.13/site-packages/brainextractor/main.py:1(<module>)
        4    0.000    0.000    0.763    0.191 entries/mascalchi-2018/sca2.py:52(get)
        2    0.001    0.001    0.746    0.373 entries/mascalchi-2018/sca2.py:76(nifti)
     1002    0.485    0.000    0.658    0.001 /tmp/claude-1001/w/v/lib/python3.13/site-packages/brainextractor/main.py:142(compute_face_angles)
[... 17 more lines not kept]
```

**Agent**

Values already look close to Table 1 in the control (MD median 0.82, against 0.80 in the paper). They're higher in these two patients. Checking alignment:

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ov.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/mascalchi-2018; python - <<'E'
s=open("sca2.py").read()
s=s.replace('''- Noise level (M2, open). Main: from the air around the head in the b0 image. Second: from the residuals of a
  linear fit in the brain. Both are the subject's own images, as M2 asks.
''','''- Noise level (M2, open). Main: from the residuals of a linear fit in the brain. Second: from the air around the
  head in the b0 image. Both are the subject's own images, as M2 asks. ASSUMPTION: the first is the main one,
  because with the second RESTORE leaves out a measurement in most voxels, while its premise is that outliers are
  rare; air is also a poor guide to the noise in the brain with a phased-array coil. Fixed before any group result.
- CSF inside the labels. The network's labels of a shrunken cerebellum hold the CSF between its folia. Main: the
  labels as they are. Variant "without CSF": voxels darker on the T1 image than halfway between the medians of the
  lateral ventricles and the cerebral cortex are taken out. It shows how much the regions matter, as the paper's
  own were edited by hand.
''')
s=s.replace('''        for name, s in (("restore", sigma), ("restore, residual noise", sigma2)):''','''        for name, s in (("restore", sigma2), ("restore, air noise", sigma)):''')
s=s.replace("rigid=matrix(tr), sigma=sigma, sigma_residual=sigma2","rigid=matrix(tr), sigma=sigma2, sigma_air=sigma")
s=s.replace("RegularStepGradientDescent(1.0, 0.005, 100,","RegularStepGradientDescent(1.0, 0.01, 60,")
s=s.replace('''def region_masks(labels, t1_affine, s):
    """Region masks on the b0 grid: (a) nearest neighbour, (b) trilinear kept at 0.5 or more (M4)."""''','''def region_masks(labels, t1, s):
    """Region masks on the b0 grid: (a) nearest neighbour, (b) trilinear kept at 0.5 or more (M4), and the
    nearest-neighbour masks without the voxels that look like CSF on the T1 image."""''')
s=s.replace("vox = np.linalg.inv(t1_affine)","vox = np.linalg.inv(t1.affine)")
s=s.replace('''    out = {}
    for name, ids in REGIONS.items():
        m = np.isin(labels, ids)''','''    d = t1.get_fdata(dtype=np.float32)
    cut = (np.median(d[np.isin(labels, [4, 43])]) + np.median(d[np.isin(labels, [3, 42])])) / 2
    near_tissue = ndi.map_coordinates(np.where(d > cut, labels, 0), xyz, order=0, cval=0).reshape(s["shape"])
    out = {}
    for name, ids in REGIONS.items():
        m = np.isin(labels, ids)''')
s=s.replace('''out[name] = {"nearest": np.isin(near, ids),
''','''out[name] = {"nearest": np.isin(near, ids), "without CSF": np.isin(near_tissue, ids),
''')
s=s.replace('''# ---------------------------------------------------------------- histograms
''','''# ---------------------------------------------------------------- everything
def _job(a):
    return process_dwi(*a)


def all_dwi(files, sessions, workers=4):
    """process_dwi for every (subject, session), four at a time."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return {(r["sub"], r["ses"]): r for r in ex.map(_job, [(files, *k) for k in sessions])}


def add_regions(files, data):
    """Segments every T1 image and adds the region masks and label volumes (ml) to each session, in place."""
    seg = Segmenter()
    for (sub, ses), s in data.items():
        t1 = nifti(files, path(sub, ses, "T1w.nii.gz"))
        lab = seg(t1)
        s["regions"] = region_masks(lab, t1, s)
        ml = np.bincount(lab[lab > 0], minlength=61) * float(np.prod(t1.header.get_zooms()[:3])) / 1000
        s["volumes"] = {"cerebrum": ml[REGIONS["cerebrum"]].sum(), "cerebellum": ml[CEREBELLUM].sum(),
                        "brainstem": ml[BRAINSTEM].sum(), "ventricles": ml[[4, 5, 43, 44]].sum(),
                        "intracranial": ml.sum()}


# ---------------------------------------------------------------- histograms
''')
open("sca2.py","w").write(s)
E
cd $TMPDIR/w; R=$OLDPWD; cat > st1.py <<'E'
import sys,time,pickle; sys.path.insert(0,sys.argv[1]); import sca2
if __name__=="__main__":
    F=sca2.list_files(); K=sorted({tuple(n.split("/")[:2]) for n in F if n.startswith("sub-")}); a,b=int(sys.argv[2]),int(sys.argv[3]); t=time.time()
    D=sca2.all_dwi(F,K[a:b]); pickle.dump(D,open(f"D_{a}.pkl","wb")); print(a,b,len(K),round(time.time()-t))
E
cat > rchk.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); import sca2,numpy as np
from dipy.reconst.dti import TensorModel; from dipy.core.gradients import gradient_table
F=sca2.list_files(); i=sca2.nifti(F,sca2.path("sub-control01","ses-01","dwi.nii.gz")); d=i.get_fdata(); bv,bc=sca2.gradients(F,"sub-control01","ses-01")
y=d[40:90:3,40:90:3,15:35:4].reshape(-1,16); y=y[y[:,0]>300]; print(len(y))
g=gradient_table(bv,bvecs=bc); X=sca2.design(bv,bc)
for sg in (5.,12.):
    m=sca2.indices_of(sca2.restore(X,y,sg)[0]); f=TensorModel(g,fit_method="RESTORE",sigma=sg).fit(np.maximum(y,1e-3)); 
    for k,v in (("MD",f.md*1e3),("FA",f.fa),("AD",f.ad*1e3),("MO",f.mode)): print(sg,k,"median abs diff",np.nanmedian(abs(m[k]-v)),"p95",np.nanpercentile(abs(m[k]-v),95),"medians",np.nanmedian(m[k]),np.nanmedian(v))
E
v/bin/python rchk.py $R 2>&1 | grep -v Warn; date -u; v/bin/python st1.py $R 0 24; date -u
```

```
1432
5.0 MD median abs diff 0.009545876149783195 p95 0.049598520069821773 medians 0.8025454293767315 0.8001413163325475
5.0 FA median abs diff 0.018662966656291913 p95 0.07612055084629817 medians 0.2847192218687069 0.2656075423104609
5.0 AD median abs diff 0.027022430173063938 p95 0.15210853022598486 medians 1.1143853389460694 1.1064976342695916
5.0 MO median abs diff 0.12786468003937856 p95 0.721822557986767 medians 0.41201420387391574 0.410218445651814
12.0 MD median abs diff 1.7772501192947487e-08 p95 0.034175407592112315 medians 0.7988756595233693 0.7987220870308247
12.0 FA median abs diff 1.7850930631585493e-07 p95 0.04800215949508224 medians 0.2704291625089989 0.26213258135242146
12.0 AD median abs diff 2.223917939803144e-07 p95 0.102426804767859 medians 1.1040517737564688 1.1011088312967914
12.0 MO median abs diff 1.3391493299281382e-06 p95 0.4147393186209333 medians 0.41031869108868413 0.4011900918773176
Thu Dec 31 03:01:29 UTC 2026
0 24 50 445
Thu Dec 31 03:08:55 UTC 2026
Shell cwd was reset to
```

**Agent**

My RESTORE matches dipy where there are no outliers. The first 24 sessions took 7.4 min, so all 50 need about 15 min. Running the other 26:

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python st1.py entries/mascalchi-2018 24 50; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > st2.py <<'E'
import sys,time,pickle; sys.path.insert(0,sys.argv[1]); import sca2,resource
F=sca2.list_files(); D={**pickle.load(open("D_0.pkl","rb")),**pickle.load(open("D_24.pkl","rb"))}
K=sorted(D)[int(sys.argv[2]):int(sys.argv[3])]; D={k:D[k] for k in K}; t=time.time(); sca2.add_regions(F,D); pickle.dump(D,open(f"E_{sys.argv[2]}.pkl","wb")); print(len(D),round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
v/bin/python st2.py entries/mascalchi-2018 0 25; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python st2.py entries/mascalchi-2018 25 50; date -u
```

```
24 50 50 493
Thu Dec 31 03:17:14 UTC 2026
Shell cwd was reset to
```

```
25 933 10.247336
Thu Dec 31 03:32:48 UTC 2026
Shell cwd was reset to
```

```
25 932 10.240052
Thu Dec 31 03:48:21 UTC 2026
Shell cwd was reset to
```

**Agent**

All 50 sessions are processed. The whole computation took about 47 min, inside the notebook limit, and memory peaked at 10 GB. Now the group analysis functions and a first look at the results.

**Agent calls Bash**

```bash
cat >> entries/mascalchi-2018/sca2.py <<'E'


# ---------------------------------------------------------------- the readings of the open details, and the tests
# M1 to M5: the first is the main one; the others change one thing each. The last two decide no outcome.
READINGS = {
    "main": {},
    "M1 b, cerebrum without deep GM": dict(cerebrum="cerebrum, no deep GM"),
    "M2, noise level from air": dict(fit="restore, air noise"),
    "M4 b, trilinear masks": dict(mask="trilinear"),
    "M5 b, voxels with a tensor": dict(voxels="tensor"),
    "M5 c, MD AD RD above zero": dict(voxels="mixed"),
    "variant, linear fit": dict(fit="linear"),
    "variant, without CSF": dict(mask="without CSF"),
}
DECIDING = [r for r in READINGS if not r.startswith("variant")]
BC, CER = "brainstem-cerebellum", "cerebrum"
ALL30 = [(r, i, m) for r in (CER, BC) for i in INDICES for m in METRICS]


def measure(data, fit="restore", mask="nearest", voxels="all", cerebrum=CER):
    """One row per session with the 30 metrics, and the histograms, under one reading."""
    import pandas as pd
    rows, hists = {}, {}
    for key, s in data.items():
        for region in (CER, BC):
            m = s["regions"][cerebrum if region == CER else region][mask]
            for i in INDICES:
                *three, h = metrics(region_values(s, m, fit, i, voxels), i)
                hists[(*key, region, i)] = h
                for name, v in zip(METRICS, three):
                    rows.setdefault(key, {})[(region, i, name)] = v
    t = pd.DataFrame.from_dict(rows, orient="index")
    t.index = pd.MultiIndex.from_tuples(t.index, names=["sub", "ses"])
    return t[ALL30], hists


def change(t, years=None):
    """Follow-up minus baseline, per year when the years between are given (M6)."""
    d = t.xs("ses-02", level="ses") - t.xs("ses-01", level="ses")
    return d if years is None else d.div(years.reindex(d.index), axis=0)


def mann_whitney(a, b):
    """Two-sided; exact where there are no ties, otherwise the normal approximation corrected for ties (M6)."""
    from scipy.stats import mannwhitneyu
    a, b = np.asarray(a), np.asarray(b)
    both = np.concatenate([a, b])
    if np.ptp(both) == 0:
        return 1.0
    return float(mannwhitneyu(a, b, method="exact" if len(np.unique(both)) == len(both) else "asymptotic").pvalue)


def holm(p):
    """Holm-Bonferroni adjusted p-values."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum(np.maximum.accumulate(p[o] * (len(p) - np.arange(len(p)))), 1)
    out = np.empty(len(p))
    out[o] = q
    return out


def group_tests(base, rate, patients):
    """Group medians and Mann-Whitney tests of the 30 baseline values and the 30 rates, corrected in the three
    families of M6: (a) the 30 of one analysis, (b) the 15 of one region in one analysis, (c) all 60."""
    import pandas as pd
    out = []
    for name, t in (("baseline", base), ("rate", rate)):
        for c in ALL30:
            x = t[c]
            sca = x.index.isin(patients)
            out.append(dict(analysis=name, region=c[0], index=c[1], metric=c[2], controls=x[~sca].median(),
                            SCA2=x[sca].median(), p=mann_whitney(x[sca], x[~sca])))
    r = pd.DataFrame(out)
    r["a"] = r.groupby("analysis")["p"].transform(holm)
    r["b"] = r.groupby(["analysis", "region"])["p"].transform(holm)
    r["c"] = holm(r["p"])
    return r.set_index(["analysis", "region", "index", "metric"])
E
cd $TMPDIR/w; cat > an.py <<'E'
import sys,pickle,io; sys.path.insert(0,sys.argv[1]); import sca2,numpy as np,pandas as pd
pd.set_option("display.width",220,"display.max_rows",500,"display.max_columns",50)
F=sca2.list_files(); D={**pickle.load(open("E_0.pkl","rb")),**pickle.load(open("E_25.pkl","rb"))}
P=pd.read_csv(io.BytesIO(sca2.get(F["participants.tsv"]["urls"][0])),sep="\t").set_index("participant_id")
yr=P["days_interval_between_ses01_and_ses02"]/365.25; pat=list(P.index[P.group=="SCA2"]); print(yr.groupby(P.group).agg(["mean","std","min","max"]),P.groupby("group").age_exam_ses01.agg(["mean","std"]),pd.crosstab(P.group,P.gender))
v=pd.DataFrame({k:s["volumes"] for k,s in D.items()}).T; q=v.unstack(); 
for c in v: print(c,"r",round(np.corrcoef(q[c]["ses-01"],q[c]["ses-02"])[0,1],3),"max rel diff",round((abs(q[c]["ses-02"]/q[c]["ses-01"]-1)).max(),3))
print(q.round(0))
print(pd.DataFrame({k:dict(sig=s["sigma"],air=s["sigma_air"],mi=s["mi"],drop=s["dropped"]["restore"],dropair=s["dropped"]["restore, air noise"],outside=(s["regions"][sca2.BC]["nearest"]&~s["mask"]).sum()/s["regions"][sca2.BC]["nearest"].sum(),low=(s["regions"][sca2.BC]["nearest"][:,:,0]).sum(),mask=s["mask"].sum()*.012,sc=np.linalg.det(s["b0_to_t1"][:3,:3]),mot=np.abs(s["mats"][:,:3,3]).max(),neg=(s["maps"]["restore"]["RD"]<0).mean(),big=(s["maps"]["restore"]["AD"]>5).mean()) for k,s in D.items()}).T.round(4))
R={}
for n,o in sca2.READINGS.items():
    t,h=sca2.measure(D,**o); R[n]=(t,h)
    g=sca2.group_tests(t.xs("ses-01",level="ses"),sca2.change(t,yr),pat)
    if n=="main": print(g.round(4).to_string())
    else:
        print("==",n); print(g.xs(sca2.BC,level="region").xs("median",level="metric").round(4)); print("sig a",[k for k in g.index if g.loc[k,"a"]<.05 and not(k[0]=="baseline" and k[1]==sca2.BC)])
    d=sca2.change(t)[(sca2.BC,"MD","median")][pat]; e=d/yr[pat]; print("SRM",d.mean()/d.std(),e.mean()/e.std())
pickle.dump((R,P),open("R.pkl","wb"))
E
v/bin/python an.py entries/mascalchi-2018; date -u
```

```
mean       std       min       max
group                                          
CONTROL  3.292779  1.072157  1.639973  4.605065
SCA2     3.400715  0.559334  2.108145  4.005476               mean        std
group                        
CONTROL  49.828125  19.001868
SCA2     48.708889  13.092430 gender   f  m
group        
CONTROL  7  9
SCA2     3  6
cerebrum r 0.996 max rel diff 0.024
cerebellum r 0.964 max rel diff 0.121
brainstem r 0.99 max rel diff 0.082
ventricles r 0.974 max rel diff 0.565
intracranial r 0.996 max rel diff 0.022
              cerebrum         cerebellum        brainstem        ventricles        intracranial        
                ses-01  ses-02     ses-01 ses-02    ses-01 ses-02     ses-01 ses-02       ses-01  ses-02
sub-SCA201      1113.0  1112.0      143.0  150.0      16.0   17.0       49.0   61.0       1596.0  1617.0
sub-SCA202      1064.0  1065.0      126.0  123.0      15.0   16.0       54.0   62.0       1555.0  1575.0
sub-SCA203       852.0   840.0      109.0  118.0      12.0   13.0       28.0   34.0       1267.0  1295.0
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > neg.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1]); import sca2,numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F=sca2.list_files(); f,ax=plt.subplots(2,5,figsize=(26,10))
D=pickle.load(open("E_25.pkl","rb"))
import requests,nibabel as nib,gzip
for r,(a,b) in enumerate([("sub-control01","ses-01"),("sub-control01","ses-02"),("sub-control10","ses-01"),("sub-control10","ses-02"),("sub-control14","ses-01"),("sub-control14","ses-02")]):
    raw=nib.Nifti1Image.from_bytes(gzip.decompress(sca2.get(F[sca2.path(a,b,"dwi.nii.gz")]["urls"][0]))); h=raw.header; st=np.asarray(raw.dataobj.get_unscaled())
    i=nib.as_closest_canonical(raw); d=i.get_fdata(dtype=np.float32); s=D[(a,b)]
    m=s["mask"]; rd=np.zeros(m.shape); rd[m]=s["maps"]["restore"]["RD"]; n=(rd<0)&m
    print(a,b,"raw dtype",st.dtype,"range",st.min(),st.max(),"unique",len(np.unique(st)),"slope/inter",raw.dataobj.slope,raw.dataobj.inter,"descrip",h["descrip"],"zeros in mask dwi %.4f b0 %.4f"%((d[m][:,1:]==0).mean(),(d[m][:,0]==0).mean()),"zeros overall %.3f"%(d==0).mean(),"b0>dwi viol %.4f"%((d[m][:,1:].max(1)>d[m][:,0]).mean()),"neg per slice",[round(float(x),3) for x in (n.sum((0,1))/np.maximum(m.sum((0,1)),1))[::4]],"neg in bc %.3f cer %.3f"%(n[s["regions"][sca2.BC]["nearest"]].mean(),n[s["regions"]["cerebrum"]["nearest"]].mean()))
    if r<2:
        for k,im in enumerate([d[:,:,25,0],d[:,:,25,1],d[:,:,25,5],n[:,:,25],n[:,:,8]]): ax[r,k].imshow(im.T,origin="lower",cmap="gray",vmax=[1500,400,400,1,1][k])
plt.tight_layout(); plt.savefig("neg.png",dpi=45)
E
v/bin/python neg.py entries/mascalchi-2018
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/neg.png"
}
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/neg.py", line 8, in <module>
    i=nib.as_closest_canonical(raw); d=i.get_fdata(dtype=np.float32); s=D[(a,b)]
                                                                        ~^^^^^^^
KeyError: ('sub-control01', 'ses-01')
```

```
File does not exist. Note: your current working directory is  Did you mean /tmp/claude-1001/w/neg.py?
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/^D=pickle.load.*/D={**pickle.load(open("E_0.pkl","rb")),**pickle.load(open("E_25.pkl","rb"))}/' neg.py; v/bin/python neg.py entries/mascalchi-2018
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/neg.png"
}
```

```
sub-control01 ses-01 raw dtype int16 range 0 1756 unique 1052 slope/inter 2.1697192192077637 0.0 descrip np.bytes_(b'AGNOLONI SAMUELE') zeros in mask dwi 0.0081 b0 0.0104 zeros overall 0.403 b0>dwi viol 0.0300 neg per slice [0.012, 0.058, 0.048, 0.049, 0.02, 0.02, 0.02, 0.022, 0.016, 0.02, 0.024, 0.028, 0.0] neg in bc 0.009 cer 0.005
sub-control01 ses-02 raw dtype int16 range 0 1325 unique 1021 slope/inter 2.3623929023742676 0.0 descrip np.bytes_(b'SAMUELE AGNOLONI') zeros in mask dwi 0.0000 b0 0.0000 zeros overall 0.315 b0>dwi viol 0.0153 neg per slice [0.231, 0.042, 0.014, 0.015, 0.012, 0.006, 0.005, 0.003, 0.002, 0.002, 0.008, 0.012, 0.021] neg in bc 0.004 cer 0.003
sub-control10 ses-01 raw dtype int16 range 0 2100 unique 1169 slope/inter 2.3396825790405273 0.0 descrip np.bytes_(b'GINESTRONI ANDREA ') zeros in mask dwi 0.0074 b0 0.0105 zeros overall 0.374 b0>dwi viol 0.0303 neg per slice [0.117, 0.136, 0.047, 0.055, 0.028, 0.021, 0.017, 0.016, 0.016, 0.015, 0.021, 0.014, 0.0] neg in bc 0.012 cer 0.006
sub-control10 ses-02 raw dtype int16 range 0 1532 unique 1081 slope/inter 2.625885009765625 0.0 descrip np.bytes_(b'GINESTRONI ANDREA ') zeros in mask dwi 0.0000 b0 0.0000 zeros overall 0.287 b0>dwi viol 0.0155 neg per slice [0.011, 0.026, 0.007, 0.02, 0.017, 0.006, 0.004, 0.002, 0.002, 0.002, 0.003, 0.003, 0.0] neg in bc 0.005 cer 0.002
sub-control14 ses-01 raw dtype int16 range 0 2326 unique 1274 slope/inter 2.049572706222534 0.0 descrip np.bytes_(b'MARIANI GRAZIELLA ') zeros in mask dwi 0.0096 b0 0.0143 zeros overall 0.397 b0>dwi viol 0.0348 neg per slice [0.075, 0.055, 0.034, 0.073, 0.033, 0.027, 0.023, 0.02, 0.017, 0.016, 0.017, 0.012, 0.019] neg in bc 0.009 cer 0.004
sub-control14 ses-02 raw dtype int16 range 0 2100 unique 1320 slope/inter 2.0251526832580566 0.0 descrip np.bytes_(b'MORIANI GRAZIELLA ') zeros in mask dwi 0.0000 b0 0.0000 zeros overall 0.247 b0>dwi viol 0.0104 neg per slice [0.073, 0.008, 0.003, 0.01, 0.007, 0.003, 0.004, 0.001, 0.001, 0.001, 0.
[... 1 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > chk.py <<'E'
import sys,pickle,hashlib,gzip; sys.path.insert(0,sys.argv[1]); import sca2,numpy as np,pandas as pd,nibabel as nib
from concurrent.futures import ThreadPoolExecutor
F=sca2.list_files()
f=F["sub-control16/ses-02/anat/sub-control16_ses-02_T1w.json"]
for k in range(2):
    c=sca2.get(f["urls"][0]); print(len(c),f["size"],hashlib.sha1(b"blob %d\0"%len(c)+c).hexdigest()==f["id"]); 
if hashlib.sha1(b"blob %d\0"%len(c)+c).hexdigest()==f["id"]: print(c.decode())
def one(n):
    im=nib.Nifti1Image.from_bytes(gzip.decompress(sca2.get(F[n]["urls"][0]))); h=im.header; r=dict(text=any(len(bytes(h[k].tobytes()).strip(b"\0 "))>0 for k in ("descrip","aux_file","intent_name","db_name")),ext=len(h.extensions))
    if "dwi" in n: d=np.asarray(im.dataobj.get_unscaled()); r.update(TR=float(h.get_zooms()[3]),zero_all=(d==0).mean())
    return n,r
with ThreadPoolExecutor(3) as ex: T=pd.DataFrame(dict(ex.map(one,[n for n in F if n.endswith("nii.gz")]))).T
print("files with free text",T.text.sum(),"of",len(T),"with extensions",(T.ext>0).sum())
q=T.dropna(subset=["TR"]); q=q.assign(ses=[n.split("/")[1] for n in q.index]); print(q.groupby("ses")[["TR","zero_all"]].agg(["min","median","max"]))
D={**pickle.load(open("E_0.pkl","rb")),**pickle.load(open("E_25.pkl","rb"))}
r=pd.Series({k:s["regions"][sca2.BC]["nearest"].sum()*.012/((s["volumes"]["cerebellum"]+s["volumes"]["brainstem"])/np.linalg.det(s["b0_to_t1"][:3,:3])) for k,s in D.items()}).unstack().astype(float); print("share of T1 region inside dwi FOV\n",r.round(3).to_string())
E
v/bin/python chk.py entries/mascalchi-2018; date -u; cat ~/work/encore-registry/encore-registry/schemas/attempt.schema.json 2>/dev/null | head -c 6000; ls .gitignore && grep -n executed .gitignore
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/chk.py", line 6, in <module>
    c=sca2.get(f["urls"][0]); print(len(c),f["size"],hashlib.sha1(b"blob %d\0"%len(c)+c).hexdigest()==f["id"]);
  File "entries/mascalchi-2018/sca2.py", line 62, in get
    r.raise_for_status()
    ~~~~~~~~~~~~~~~~~~^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/requests/models.py", line 1167, in raise_for_status
    raise HTTPError(http_error_msg, response=self)
requests.exceptions.HTTPError: 500 Server Error: Internal Server Error for url: https://openneuro.org/crn/datasets/ds001378/objects/2692390c63288bac3d26d5747373ef023df7e610?filename=sub-control16_ses-02_T1w.json
Thu Dec 31 03:50:03 UTC 2026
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
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in "https://raw.githubusercontent.com/OpenNeuroDatasets/ds001378/00003/sub-control16/ses-02/anat/sub-control16_ses-02_T1w.json" "https://raw.githubusercontent.com/OpenNeuroDatasets/ds001378/00003/participants.tsv"; do curl -s -m 20 -w "\n%{http_code}\n" "$u" | head -c 500; done
python - <<'E'
s=open("chk.py").read().split("\n"); s=[l for i,l in enumerate(s) if not (2<=i<=5)]; open("chk.py","w").write("\n".join(s))
E
head -5 chk.py; v/bin/python chk.py entries/mascalchi-2018; date -u
```

```
{"ReceiveCoilActiveElements":"6","MagneticFieldStrength":"1.5","GradientSetType":"33mT/m ","InversionTime":"764 ms","PulseSequenceType":"T1-weighted turbo gradient echo","EchoTime":"3.7 ms","Manufacturer":"Philips, Intera, Best, The Nederlands","ReceiveCoilName":"SENSE","FlipAngle":"8�"}
200
participant_id	group	age_exam_ses01	gender	days_interval_between_ses01_and_ses02
sub-control01	CONTROL	25.07	m	1557
sub-control02	CONTROL	61.33	f	1433
sub-control03	CONTROL	69.58	f	749
sub-control04	CONTROL	61.11	m	784
sub-control05	CONTROL	72.43	f	754
sub-control06	CONTROL	31.94	m	1459
sub-control07	CONTROL	64.78	m	1431
sub-control08	CONTROL	29.84	f	1386
sub-control09	CONTROL	25.29	f	1682
sub-control10	CONTROL	37.37	m	1512
sub-control11	CONTROL	36.95	m	1452
sub-control12	CONTROL	65.01	f	599
subimport sys,pickle,hashlib,gzip; sys.path.insert(0,sys.argv[1]); import sca2,numpy as np,pandas as pd,nibabel as nib
from concurrent.futures import ThreadPoolExecutor
if hashlib.sha1(b"blob %d\0"%len(c)+c).hexdigest()==f["id"]: print(c.decode())
def one(n):
    im=nib.Nifti1Image.from_bytes(gzip.decompress(sca2.get(F[n]["urls"][0]))); h=im.header; r=dict(text=any(len(bytes(h[k].tobytes()).strip(b"\0 "))>0 for k in ("descrip","aux_file","intent_name","db_name")),ext=len(h.extensions))
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open("schemas/attempt.schema.json"))
print(json.dumps(d["properties"]["outcomes"],indent=0)[:4500]); print(json.dumps(d["properties"]["findings"],indent=0)[:4500]); print(json.dumps(d["properties"]["provenance"]["properties"].get("runner"))); 
E
cat schemas/entry.schema.json | head -120; cat entries/fouke-2025/README.md; ls questions | head -3; sed -n 150,330p tools/entry.py
```

```
{
"description": "One per claim attempted.",
"type": "array",
"minItems": 1,
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"claim",
"outcome"
],
"properties": {
"claim": {
"description": "Claim id from the target's claims file.",
"type": "string"
},
"outcome": {
"enum": [
"reproduced",
"partially_reproduced",
[... 508 more lines not kept]
```

**Agent**

The sidecars can't be served because they contain a Latin-1 degree sign, which isn't valid UTF-8. That's a real, minor file error. Re-running the remaining checks:

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i '3s/.*/F=sca2.list_files()/' chk.py; v/bin/python chk.py entries/mascalchi-2018 | sed 's/^sub-/sub-/'; date -u
```

```
files with free text 100 of 100 with extensions 0
              TR                      zero_all                    
             min    median       max       min    median       max
ses                                                               
ses-01  9.152955   9.43435  9.703045  0.236064  0.385194  0.543695
ses-02  9.371434  9.445275   9.49875  0.182606  0.294765  0.530107
share of T1 region inside dwi FOV
                ses-01  ses-02
sub-SCA201      0.988   1.000
sub-SCA202      0.998   1.001
sub-SCA203      1.000   1.000
sub-SCA204      1.001   0.999
sub-SCA205      1.000   0.998
sub-SCA206      0.998   0.997
sub-SCA207      1.000   1.000
sub-SCA208      1.002   0.998
sub-SCA209      1.000   0.999
sub-control01   0.997   0.998
sub-control02   1.000   0.998
sub-control03   0.990   0.949
[... 15 more lines not kept]
```

**Agent**

Now I have what I need to build the notebook. Each claim is judged by code under every deciding reading and every correction family, with the two variants shown but not deciding.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cat > $TMPDIR/w/build.py <<'E'
import nbformat as nbf,sys,json,os
cells=[]; md=lambda s:cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip("\n")); c.metadata["tags"]=list(tags); cells.append(c)
C=json.load(open(os.path.join(os.path.dirname(__file__),"concl.json"))) if os.path.exists(os.path.join(os.path.dirname(__file__),"concl.json")) else {}
def result(k): md(C.get(k,"**Result: TODO**"))
md(C.get("header","TODO header"))
code('''
import io, time, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
import sca2
from sca2 import BC, CER, INDICES, METRICS, READINGS, DECIDING
warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
files = sca2.list_files()
people = pd.read_csv(io.BytesIO(sca2.get(files["participants.tsv"]["urls"][0])), sep="\\t").set_index("participant_id")
patients = list(people.index[people.group == "SCA2"]); controls = list(people.index[people.group == "CONTROL"])
years = people["days_interval_between_ses01_and_ses02"] / 365.25
sessions = sorted({tuple(n.split("/")[:2]) for n in files if n.startswith("sub-")})
print(len(files), "files;", len(patients), "patients,", len(controls), "controls,", len(sessions), "sessions")
print("columns of participants.tsv:", list(people.reset_index().columns))
''')
md('''
## Processing

Every session goes through the paper's steps in `sca2.py`: motion and eddy current correction, BET, RESTORE, and the
registration of the T1 image to the b0 image. Every T1 image is then segmented. This cell takes about 47 minutes.
''')
code('''
t0 = time.time()
data = sca2.all_dwi(files, sessions)
print(f"diffusion maps of {len(data)} sessions: {(time.time() - t0) / 60:.1f} min")
t0 = time.time()
sca2.add_regions(files, data)
print(f"segmentation: {(time.time() - t0) / 60:.1f} min")
''',"compute")
md('''
## Data check

The metadata against the paper and against the files, then what the processing gave.
''')
code('''
print(pd.crosstab(people.group, people.gender))
print(people.groupby("group").age_exam_ses01.agg(["mean", "std", "min", "max"]).round(1))
print("The paper: SCA2 3 women and 6 men, 48.7 +/- 12.9 years; controls 7 women and 9 men, 50.3 +/- 18.8 years")
images = [f for n, f in files.items() if n.endswith(".nii.gz")]
print(len(images), "images,", len({f["id"] for f in images}), "distinct checksums")
print("grids of the b0 images:", {s["shape"] for s in data.values()}, "voxel mm:",
      {tuple(np.round(np.linalg.norm(s["affine"][:3, :3], axis=0), 2)) for s in data.values()})
print("diffusion directions per session:", pd.Series([s["n_dir"] for s in data.values()]).value_counts().to_dict())
small = np.array([s["b0"][::4, ::4, ::2].ravel() for s in data.values()])
r = np.corrcoef(small) - np.eye(len(small)); i, j = np.unravel_index(r.argmax(), r.shape); keys = list(data)
print("most similar pair of b0 images:", keys[i], keys[j], "r =", r.max().round(3), "(1 would be a copy)")
v = pd.DataFrame({k: s["volumes"] for k, s in data.items()}).T.astype(float)
v.index.names = ["sub", "ses"]; w = v.unstack()
for c in v:
    a, b = w[c]["ses-01"], w[c]["ses-02"]
    print(f"{c:13s} median ml: controls {a[controls].median():6.0f}, SCA2 {a[patients].median():6.0f} | between visits "
          f"r = {np.corrcoef(a, b)[0, 1]:.3f}, largest change {100 * (b / a - 1).abs().max():.0f}%")
near = [min(w.index, key=lambda q: abs(np.log(w["cerebrum"]["ses-01"][q] / w["cerebrum"]["ses-02"][p]))
            + abs(np.log(w["intracranial"]["ses-01"][q] / w["intracranial"]["ses-02"][p]))) == p for p in w.index]
print(f"{sum(near)} of {len(near)} follow-up scans have their own subject's baseline as the nearest in cerebral and intracranial volume")
''',"sanity")
code('''
q = pd.DataFrame({k: dict(noise=s["sigma"], air_noise=s["sigma_air"], brain_mask_ml=s["mask"].sum() * 0.012,
    voxels_with_dropped=s["dropped"]["restore"], same_air_noise=s["dropped"]["restore, air noise"],
    largest_shift_mm=np.abs(s["mats"][:, :3, 3]).max(), bc_voxels=s["regions"][BC]["nearest"].sum(),
    cerebrum_voxels=s["regions"][CER]["nearest"].sum(),
    bc_outside_mask=(s["regions"][BC]["nearest"] & ~s["mask"]).sum() / s["regions"][BC]["nearest"].sum(),
    MD_below_0=(s["maps"]["restore"]["MD"] < 0).mean(), MD_above_5=(s["maps"]["restore"]["MD"] > 5).mean(),
    not_finite=1 - np.isfinite(s["maps"]["restore"]["MD"]).mean()) for k, s in data.items()}).T.astype(float)
print("per session, over the 50 sessions"); print(q.agg(["min", "median", "max"]).T.round(4))
print("\\nRESTORE leaves out at least one measurement in", f"{100 * q.voxels_with_dropped.median():.0f}% of voxels with the main noise",
      f"level and in {100 * q.same_air_noise.median():.0f}% with the noise level from air (medians over sessions)")
''',"sanity")
code('''
# RESTORE on made-up voxels with known tensors: with no outlier, and with one measurement at half its value
rng = np.random.default_rng(sca2.zlib_seed("sanity"))
bval, bvec = sca2.gradients(files, "sub-control01", "ses-02")
X = sca2.design(bval, bvec); n = 3000
ev = np.sort(rng.uniform(0.3, 1.8, (n, 3)), 1)[:, ::-1]; Q = np.linalg.qr(rng.normal(size=(n, 3, 3)))[0]
T = np.einsum("nij,nj,nkj->nik", Q, ev, Q)
truth = np.column_stack([np.full(n, np.log(600.)), T[:, 0, 0], T[:, 1, 1], T[:, 2, 2], T[:, 0, 1], T[:, 0, 2], T[:, 1, 2]])
y = np.exp(truth @ X.T) + rng.normal(0, 10, (n, len(bval))); bad = y.copy(); bad[np.arange(n), rng.integers(1, len(bval), n)] *= 0.5
want = sca2.indices_of(truth)
for name, z in (("no outlier", y), ("one outlier", bad)):
    fit, lin = sca2.indices_of(sca2.restore(X, z, 10.)[0]), sca2.indices_of(sca2.linear_fit(X, z))
    print(name, {i: f"RESTORE {np.median(np.abs(fit[i] - want[i])):.3f}, linear {np.median(np.abs(lin[i] - want[i])):.3f}" for i in INDICES})
print("(median absolute error against the known tensor)")
''')
code('''
# Outlines of the two regions on b0 images: a control and two patients
fig, ax = plt.subplots(2, 3, figsize=(12, 7))
for k, sub in enumerate(["sub-control15", "sub-SCA201", "sub-SCA206"]):
    s = data[(sub, "ses-01")]; b, c = (s["regions"][r]["nearest"] for r in (BC, CER))
    x, y, z = np.argwhere(b).mean(0).astype(int)
    for a, sl, asp in ((ax[0, k], np.s_[x - 8, :, :], 1.5), (ax[1, k], np.s_[:, :, z], 1)):
        a.imshow(s["b0"][sl].T, origin="lower", cmap="gray", vmax=np.percentile(s["b0"], 99.3), aspect=asp)
        a.contour(b[sl].T, [0.5], colors="tab:red", linewidths=1); a.contour(c[sl].T, [0.5], colors="tab:cyan", linewidths=0.7)
        a.set_title(f"{sub}, baseline"); a.axis("off")
fig.suptitle("Brainstem-cerebellum (red) and cerebrum (cyan) on the b0 image"); plt.tight_layout(); plt.show()
''')
md('''
### Problems found in the data

Each cell loads what it needs, so that it can be copied and run on its own with `sca2.py`.
''')
code('''
import io, pandas as pd, sca2
files = sca2.list_files()
print("not an image or a gradient file:", sorted({n.split("/")[-1] if "/" not in n else n.split("_")[-1] for n in files
      if not n.endswith((".nii.gz", ".bval", ".bvec")) and not n.startswith(".")}))
print(pd.read_csv(io.BytesIO(sca2.get(files["participants.tsv"]["urls"][0])), sep="\\t").columns.tolist())
''',"finding-no-clinical-data")
code('''
import numpy as np, sca2
files = sca2.list_files()
for sub, ses in (("sub-SCA206", "ses-01"), ("sub-SCA206", "ses-02")):
    b, g = sca2.gradients(files, sub, ses)
    print(sub, ses, "image", sca2.nifti(files, sca2.path(sub, ses, "dwi.nii.gz")).shape, "| weighted volumes:", int((b > 0).sum()))
''',"finding-missing-directions")
code('''
import io, pandas as pd, sca2
p = pd.read_csv(io.BytesIO(sca2.get(sca2.list_files()["participants.tsv"]["urls"][0])), sep="\\t")
y = p["days_interval_between_ses01_and_ses02"] / 365.25
print(y.groupby(p.group).agg(["mean", "std", "min", "max"]).round(2))
print("The paper: SCA2 3.6 +/- 0.7 (2.2 to 4.0) years, controls 3.3 +/- 1.0 (1.9 to 4.7) years")
print("intervals shared by several subjects:", p.groupby("days_interval_between_ses01_and_ses02").participant_id.apply(list)[lambda s: s.str.len() > 1].to_dict())
''',"finding-intervals")
code('''
import hashlib, requests, sca2
files = sca2.list_files(); side = [n for n in files if n.endswith("_T1w.json")]; n = side[0]; f = files[n]
print(len(side), "sidecars,", len({files[k]["id"] for k in side}), "distinct; the archive answers", requests.get(f["urls"][0], timeout=60).status_code)
raw = sca2.get(f"https://raw.githubusercontent.com/OpenNeuroDatasets/{sca2.DATASET}/{sca2.TAG}/{n}")
print("the same blob in the archive's GitHub mirror at this tag:", hashlib.sha1(b"blob %d\\0" % len(raw) + raw).hexdigest() == f["id"])
try: raw.decode("utf-8"); print("valid UTF-8")
except UnicodeDecodeError as e: print("not valid UTF-8:", e)
print("sidecars of diffusion images:", sum(k.endswith("_dwi.json") for k in files))
''',"finding-sidecars")
code('''
import numpy as np, pandas as pd, sca2
from concurrent.futures import ThreadPoolExecutor
files = sca2.list_files()
def look(n):
    im = sca2.nifti(files, n); d = np.asarray(im.dataobj); inside = d[..., 0] > 0.25 * np.percentile(d[..., 0], 99)
    near = d[32:96, 32:96, 10:40, 1:]                            # a block in the middle of the head
    return dict(ses=n.split("/")[1], TR_s=float(im.header.get_zooms()[3]), zero_share=(d == 0).mean(), any_zero_in_head=(near == 0).any(-1).mean())
with ThreadPoolExecutor(3) as ex: t = pd.DataFrame(ex.map(look, [n for n in files if n.endswith("_dwi.nii.gz")]))
print(t.groupby("ses").agg(["min", "median", "max"]).T.round(4)); print("The paper and the README give TR = 9.394 s for all")
''',"finding-visits-differ")
code('''
share = pd.Series({k: s["regions"][BC]["nearest"].sum() * 0.012 * np.linalg.det(s["b0_to_t1"][:3, :3])
                   / (s["volumes"]["cerebellum"] + s["volumes"]["brainstem"]) for k, s in data.items()}).unstack()
print("share of the brainstem-cerebellum of the T1 image that lies inside the diffusion image")
print(share[(share < 0.98).any(axis=1)].round(3)); print("all other subjects: at least", share[(share >= 0.98).all(axis=1)].min().min().round(3))
''',"finding-field-of-view")
md('''
## Measures and tests under every reading

The claims file lists what the paper leaves open and the readings to run. Each is changed alone, with everything else
at its main reading. Every reading is judged with the three families of the Holm-Bonferroni correction (M6): (a) the 30
comparisons of one analysis, (b) the 15 of one region in one analysis, (c) all 60. The last two rows of the readings,
an ordinary linear fit and the masks without CSF-like voxels, are variants and decide nothing.
''')
code('''
res = {}
for name, how in READINGS.items():
    t, h = sca2.measure(data, **how)
    base, follow = t.xs("ses-01", level="ses"), t.xs("ses-02", level="ses")
    rate = sca2.change(t, years)
    res[name] = dict(t=t, h=h, base=base, follow=follow, rate=rate, tests=sca2.group_tests(base, rate, patients))

def judge(name, analysis, region, items, direction, family):
    """The outcome of a claim of difference: all tests and values, all tests, some tests, none."""
    g = res[name]["tests"]; ok, near = [], []
    for (i, m), (c, tc, s, ts) in items.items():
        r = g.loc[(analysis, region, i, m)]; x = res[name]["base" if analysis == "baseline" else "rate"][(region, i, m)]
        diff = r.SCA2 - r.controls or x[patients].mean() - x[controls].mean()
        ok.append(r[family] < 0.05 and np.sign(diff) == direction[i, m] if isinstance(direction, dict) else r[family] < 0.05 and np.sign(diff) == direction)
        near += [abs(r.controls - c) <= tc + 1e-9, abs(r.SCA2 - s) <= ts + 1e-9]
    label = "reproduced" if all(ok) and all(near) else "partially_reproduced" if any(ok) else "not_reproduced"
    return label, sum(ok), sum(near)

def show(analysis, region, items, direction):
    g = res["main"]["tests"].loc[[(analysis, region, i, m) for i, m in items]].droplevel([0, 1])
    g = g.assign(paper_controls=[f"{v[0]} +/- {v[1]}" for v in items.values()], paper_SCA2=[f"{v[2]} +/- {v[3]}" for v in items.values()])
    print("main reading"); print(g[["controls", "paper_controls", "SCA2", "paper_SCA2", "p", "a", "b", "c"]].round(5).to_string()); print()
    rows = []
    for n in READINGS:
        j = {f: judge(n, analysis, region, items, direction, f) for f in "abc"}
        G = res[n]["tests"].loc[[(analysis, region, i, m) for i, m in items]]
        rows.append({"reading": n, **{f: f"{j[f][0]} ({j[f][1]}/{len(items)} tests)" for f in "abc"}, "values within": f"{j['a'][2]}/{2 * len(items)}",
                     "medians, controls": " ".join(f"{x:.3f}" for x in G.controls), "medians, SCA2": " ".join(f"{x:.3f}" for x in G.SCA2)})
    print(pd.DataFrame(rows).set_index("reading").to_string())

print(res["main"]["tests"].round(4).to_string())
''',"all-tests")
quote=lambda i:C.get("q:"+i,"")
def claim(i,title,src,**k):
    md(f"## {title}\n\nClaim `{i}`. {quote(i)}"); code(src,f"claim:{i}"); result(i)
claim("baseline-bc-diffusivity-medians","Baseline medians of MD, AD and RD",'''
items = {("MD", "median"): (0.80, 0.03, 1.11, 0.12), ("AD", "median"): (1.00, 0.05, 1.30, 0.12), ("RD", "median"): (0.70, 0.03, 1.03, 0.11)}
show("baseline", BC, items, +1)
b = res["main"]["base"][BC]["MD"]["median"]
print("\\nMD median per subject. controls:", np.sort(b[controls]).round(2), "| SCA2:", np.sort(b[patients]).round(2))
''')
claim("baseline-bc-fa-median","Baseline median of FA",'''
show("baseline", BC, {("FA", "median"): (0.20, 0.02, 0.14, 0.02)}, -1)
''')
claim("baseline-bc-mo-median","Baseline median of MO",'''
show("baseline", BC, {("MO", "median"): (0.41, 0.11, 0.19, 0.13)}, -1)
''')
claim("baseline-bc-diffusivity-peak-locations","Baseline peak locations of MD, AD and RD",'''
items = {("MD", "peak location"): (0.71, 0.05, 0.91, 0.10), ("AD", "peak location"): (0.91, 0.05, 1.11, 0.18), ("RD", "peak location"): (0.63, 0.05, 0.81, 0.13)}
show("baseline", BC, items, +1)
for i in ("MD", "AD", "RD"):
    x = res["main"]["base"][BC][i]["peak location"]
    print(i, "peak per subject. controls:", np.sort(x[controls]).round(2), "| SCA2:", np.sort(x[patients]).round(2))
''')
claim("baseline-bc-fa-peak-location","Baseline peak location of FA",'''
show("baseline", BC, {("FA", "peak location"): (0.18, 0.03, 0.12, 0.03)}, -1)
print("\\nbin centers near the peaks:", sca2.CENTERS["FA"][2:8].round(4))
''')
claim("baseline-bc-fa-peak-height","Baseline peak height of FA",'''
show("baseline", BC, {("FA", "peak height"): (0.15, 0.02, 0.20, 0.03)}, +1)
''')
claim("baseline-bc-diffusivity-mo-peak-heights","Baseline peak heights of MD, AD, RD and MO",'''
items = {("MD", "peak height"): (0.14, 0.02, 0.07, 0.02), ("AD", "peak height"): (0.11, 0.02, 0.06, 0.01),
         ("RD", "peak height"): (0.12, 0.02, 0.07, 0.01), ("MO", "peak height"): (0.09, 0.02, 0.07, 0.01)}
show("baseline", BC, items, -1)
''')
claim("baseline-bc-mo-peak-location-same","Baseline peak location of MO does not differ",'''
for n in READINGS:
    r = res[n]["tests"].loc[("baseline", BC, "MO", "peak location")]; near = max(abs(r.controls - 0.92), abs(r.SCA2 - 0.92)) <= 0.08
    print(f"{n:32s} controls {r.controls:.3f}, SCA2 {r.SCA2:.3f}, p = {r.p:.3f}, corrected {r.a:.2f} {r.b:.2f} {r.c:.2f}:",
          "not_reproduced" if min(r.a, r.b, r.c) < 0.05 else "reproduced" if near else "partially_reproduced")
x = res["main"]["base"][BC]["MO"]["peak location"]
print("peak per subject. controls:", np.sort(x[controls]).round(2), "| SCA2:", np.sort(x[patients]).round(2))
''')
claim("baseline-cerebrum-no-difference","No baseline difference in the cerebrum",'''
paper = dict(zip([(i, m) for i in ("MD", "FA", "AD", "RD", "MO") for m in METRICS],
    ["0.81/0.82", "0.76/0.76", "0.14/0.13", "0.21/0.21", "0.09/0.09", "0.11/0.10", "1.05/1.06", "0.96/1.01", "0.10/0.09",
     "0.69/0.71", "0.63/0.66", "0.11/0.11", "0.37/0.35", "0.92/0.92", "0.09/0.09"]))
g = res["main"]["tests"].loc[("baseline", CER)]
print(g.assign(paper=[paper[k] for k in g.index]).round(4).to_string()); print()
for n in READINGS:
    g = res[n]["tests"].loc[("baseline", CER)]; k = g.p.idxmin()
    print(f"{n:32s} significant of 15: (a) {(g.a < .05).sum()} (b) {(g.b < .05).sum()} (c) {(g.c < .05).sum()} | smallest p {g.p.min():.4f} ({' '.join(k)}), corrected {g.a.min():.3f} {g.b.min():.3f} {g.c.min():.3f}; uncorrected below 0.05: {(g.p < .05).sum()}")
''')
claim("fig3b-mo-negative-values","MO histogram at negative values",'''
def mo_bins(n, ses):
    H = {g: np.median([res[n]["h"][(p, ses, BC, "MO")] for p in who], axis=0) for g, who in (("controls", controls), ("SCA2", patients))}
    c = sca2.CENTERS["MO"]; below = c + (c[1] - c[0]) / 2 <= 1e-9
    return c, H, below
for ses in ("ses-01", "ses-02"):
    for n in READINGS:
        c, H, b = mo_bins(n, ses); d = (H["SCA2"] - H["controls"])[b]
        print(ses, f"{n:32s} SCA2 higher in {(d > 0).sum()} of {b.sum()} bins below 0, smallest difference {d.min():+.4f}; sums {H['controls'][b].sum():.3f} controls, {H['SCA2'][b].sum():.3f} SCA2:",
              "reproduced" if (d > 0).all() else "partially_reproduced" if d.sum() > 0 else "not_reproduced")
fig, ax = plt.subplots(1, 5, figsize=(18, 3.4))
for a, i in zip(ax, INDICES):
    for who, col, lab in ((controls, "tab:blue", "controls"), (patients, "tab:red", "SCA2")):
        h = np.array([res["main"]["h"][(p, "ses-01", BC, i)] for p in who]); x = sca2.CENTERS[i]
        a.plot(x, np.median(h, 0), color=col, label=lab); a.fill_between(x, *np.percentile(h, [25, 75], axis=0), color=col, alpha=0.2, lw=0)
    a.set_title(i); a.set_xlabel("10$^{-3}$ mm$^2$/s" if i in ("MD", "AD", "RD") else i); a.set_ylim(0)
ax[0].set_ylabel("fraction of voxels"); ax[0].legend(frameon=False)
fig.suptitle("Brainstem-cerebellum at baseline, median and interquartile range (as Figure 3b)"); plt.tight_layout(); plt.show()
print("full range of each axis shown; tallest group median bin:", {i: round(max(np.median([res["main"]["h"][(p, "ses-01", BC, i)] for p in who], 0).max() for who in (controls, patients)), 3) for i in INDICES})
''')
claim("followup-same-pattern","The same pattern at follow-up",'''
up = {(i, "median"): +1 for i in ("MD", "AD", "RD")} | {(i, "peak location"): +1 for i in ("MD", "AD", "RD")} | {("FA", "peak height"): +1}
down = {("FA", "median"): -1, ("MO", "median"): -1, ("FA", "peak location"): -1} | {(i, "peak height"): -1 for i in ("MD", "AD", "RD", "MO")}
want = up | down
def follow_table(n):
    f = res[n]["follow"][BC]; g = pd.DataFrame({k: dict(controls=f[k][controls].median(), SCA2=f[k][patients].median(), expected=s, p=sca2.mann_whitney(f[k][patients], f[k][controls])) for k, s in want.items()}).T
    al = [sca2.mann_whitney(res[n]["follow"][k][patients], res[n]["follow"][k][controls]) for k in sca2.ALL30]
    g["corrected (30)"] = [dict(zip(sca2.ALL30, sca2.holm(al)))[(BC, *k)] for k in g.index]; g["as expected"] = np.sign(g.SCA2 - g.controls) == g.expected
    return g
print(follow_table("main").to_string(float_format="%.4f")); print()
for n in READINGS:
    k = int(follow_table(n)["as expected"].sum()); print(f"{n:32s} {k} of {len(want)} in the expected direction:", "reproduced" if k == 14 else "partially_reproduced" if k >= 8 else "not_reproduced")
''')
claim("rate-bc-md-median","Rate of change of the MD median",'''
item = {("MD", "median"): (-0.003, 0.006, 0.010, 0.014)}
show("rate", BC, item, +1)
x = res["main"]["rate"][(BC, "MD", "median")]
print("\\nrate per subject. controls:", np.sort(x[controls]).round(4), "| SCA2:", np.sort(x[patients]).round(4))
for label, drop in (("without sub-SCA206 (11 directions at follow-up)", ["sub-SCA206"]), ("without controls 03, 07 and 16 (region cut at follow-up)", ["sub-control03", "sub-control07", "sub-control16"])):
    P, K = [p for p in patients if p not in drop], [p for p in controls if p not in drop]
    print(label, f"controls {x[K].median():.4f}, SCA2 {x[P].median():.4f}, uncorrected p = {sca2.mann_whitney(x[P], x[K]):.5f}")
y = res["variant, without CSF"]["rate"][(BC, "MD", "median")]
print("masks without CSF, SCA2 per subject:", np.sort(y[patients]).round(4))
''')
claim("rate-other-metrics-no-difference","No other rate of change differs",'''
rest = [(r, i, m) for r, i, m in sca2.ALL30 if (r, i, m) != (BC, "MD", "median")]
for n in READINGS:
    g = res[n]["tests"].loc["rate"].loc[rest]
    sig = {f: [f"{r[:3]} {i} {m}" for (r, i, m) in g.index[g[f] < 0.05]] for f in "abc"}
    print(f"{n}: " + "; ".join(f"({f}) {len(s)} {s}" for f, s in sig.items()), "->", ["reproduced" if not s else "not_reproduced" for s in sig.values()])
print(); print(res["main"]["tests"].loc["rate"].loc[rest].sort_values("p").head(8).round(5).to_string())
print("\\nTable 1, brainstem-cerebellum, controls and SCA2: AD median -0.002 (0.011), 0.010 (0.018); RD median -0.004 (0.008), 0.011 (0.018)")
g = res["main"]["tests"].loc["rate"]; print("\\nall rates, main reading"); print(g[["controls", "SCA2", "p"]].round(4).to_string())
''')
claim("srm-bc-md-median","Standardised response mean of the MD median",'''
def srm(x): return x.mean() / x.std(ddof=1)
for n in READINGS:
    d = sca2.change(res[n]["t"])[(BC, "MD", "median")][patients]; a, b = srm(d), srm(d / years[patients])
    print(f"{n:32s} (a) change {a:.3f}  (b) rate per year {b:.3f}:", "reproduced" if min(abs(a - 1.2), abs(b - 1.2)) <= 0.12 + 1e-9 else "not_reproduced")
d = sca2.change(res["main"]["t"])[(BC, "MD", "median")][patients]
one = [srm(d.drop(p)) for p in patients]
print("change per patient:", d.round(3).to_dict()); print(f"leaving out one patient, reading (a): {min(one):.2f} to {max(one):.2f}; without sub-SCA206 {srm(d.drop('sub-SCA206')):.2f}")
''')
md(C.get("summary","## Summary\n\nTODO"))
nb=nbf.v4.new_notebook(cells=cells); nb.metadata["kernelspec"]={"name":"python3","display_name":"Python 3","language":"python"}
for k,c in enumerate(nb.cells): c["id"]=f"cell-{k:02d}"
nbf.write(nb,sys.argv[1])
E
cat >> entries/mascalchi-2018/sca2.py <<'E'


def zlib_seed(claim, plus=0):
    """The protocol's seed for a claim of this paper. Only the made-up voxels of the data check use one."""
    import zlib
    return zlib.crc32(f"mascalchi-2018/{claim}".encode()) + plus
E
cat > $TMPDIR/w/dev.py <<'E'
import sys,os,nbformat,pickle,matplotlib; matplotlib.use("Agg")
R=sys.argv[1]; W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R)
nb=nbformat.read(R+"/reproduce_mascalchi_2018.ipynb",4); g={}
for c in nb.cells:
    if c.cell_type!="code": continue
    t=c.metadata.get("tags",[]); print("\n#####",t,flush=True)
    if "compute" in t: g["data"]={**pickle.load(open(W+"/E_0.pkl","rb")),**pickle.load(open(W+"/E_25.pkl","rb"))}; g["data"]=dict(sorted(g["data"].items())); continue
    exec(c.source,g)
E
R=$PWD/entries/mascalchi-2018; python $TMPDIR/w/build.py $R/reproduce_mascalchi_2018.ipynb && uv pip install -q -p $TMPDIR/w/v/bin/python nbformat && cd $TMPDIR/w && v/bin/python dev.py $R > dev.log 2>&1; wc dev.log; head -c 24000 dev.log; date -u
```

```
475  4680 43417 dev.log

##### []
257 files; 9 patients, 16 controls, 50 sessions
columns of participants.tsv: ['participant_id', 'group', 'age_exam_ses01', 'gender', 'days_interval_between_ses01_and_ses02']

##### ['compute']

##### ['sanity']
gender   f  m
group        
CONTROL  7  9
SCA2     3  6
         mean   std   min   max
group                          
CONTROL  49.8  19.0  25.1  72.4
SCA2     48.7  13.1  28.4  67.8
The paper: SCA2 3 women and 6 men, 48.7 +/- 12.9 years; controls 7 women and 9 men, 50.3 +/- 18.8 years
100 images, 100 distinct checksums
grids of the b0 images: {(128, 128, 50)} voxel mm: {(np.float64(2.0), np.float64(2.0), np.float64(3.0))}
[... 264 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
s=open("dev.log").read(); i=s.index("##### ['claim:baseline-bc-diffusivity-mo-peak-heights']"); print(s[i:i+27000])
E
```

```
##### ['claim:baseline-bc-diffusivity-mo-peak-heights']
main reading
                   controls paper_controls     SCA2     paper_SCA2    p        a        b        c
index metric                                                                                      
MD    peak height   0.10043  0.14 +/- 0.02  0.04775  0.07 +/- 0.02  0.0  0.00005  0.00002  0.00011
AD    peak height   0.07204  0.11 +/- 0.02  0.04105  0.06 +/- 0.01  0.0  0.00005  0.00002  0.00011
RD    peak height   0.08708  0.12 +/- 0.02  0.04520  0.07 +/- 0.01  0.0  0.00009  0.00003  0.00020
MO    peak height   0.09210  0.09 +/- 0.02  0.07079  0.07 +/- 0.01  0.0  0.00005  0.00002  0.00011

                                                               a                                 b                                 c values within        medians, controls            medians, SCA2
reading                                                                                                                                                                                             
main                            partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.100 0.072 0.087 0.092  0.048 0.041 0.045 0.071
M1 b, cerebrum without deep GM  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.100 0.072 0.087 0.092  0.048 0.041 0.045 0.071
M2, noise level from air        partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.099 0.071 0.088 0.087  0.048 0.040 0.044 0.067
M4 b, trilinear masks           partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.101 0.072 0.087 0.093  0.048 0.041 0.045 0.071
M5 b, voxels with a tensor      partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.102 
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > z.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1]); import sca2,numpy as np
D={**pickle.load(open("E_0.pkl","rb")),**pickle.load(open("E_25.pkl","rb"))}
hs={"c":[],"p":[]}
for k in sorted(D):
    s=D[k]; b=s["regions"][sca2.BC]["nearest"]; v=sca2.region_values(s,b,"restore","MD","all"); t=sca2.region_values(s,b,"restore","MD","tensor"); h=sca2.histogram(v,"MD"); 
    if k[1]=="ses-01": hs["p" if "SCA" in k[0] else "c"].append(h)
    if "SCA" in k[0] or h[0]>.03: print(k,"outside mask %.4f"%((b&~s["mask"]).sum()/b.sum()),"neg MD %.4f"%((t<0).mean()),"0<=MD<.025 %.4f"%(((t>=0)&(t<.025)).mean()),"bin0 %.4f"%h[0],"max other %.4f"%h[1:].max(),"b0==0 in bc %.4f"%((s["b0"]==0)&b).mean())
for g in hs: print(g,"group median MD histogram, first bins",np.median(hs[g],0)[:4].round(4))
E
v/bin/python z.py entries/mascalchi-2018
```

```
('sub-SCA201', 'ses-01') outside mask 0.0045 neg MD 0.0174 0<=MD<.025 0.0000 bin0 0.0218 max other 0.0267 b0==0 in bc 0.0002
('sub-SCA201', 'ses-02') outside mask 0.0070 neg MD 0.0008 0<=MD<.025 0.0000 bin0 0.0078 max other 0.0278 b0==0 in bc 0.0000
('sub-SCA202', 'ses-01') outside mask 0.0002 neg MD 0.0127 0<=MD<.025 0.0002 bin0 0.0131 max other 0.0602 b0==0 in bc 0.0001
('sub-SCA202', 'ses-02') outside mask 0.0000 neg MD 0.0026 0<=MD<.025 0.0003 bin0 0.0029 max other 0.0539 b0==0 in bc 0.0000
('sub-SCA203', 'ses-01') outside mask 0.0151 neg MD 0.0220 0<=MD<.025 0.0004 bin0 0.0372 max other 0.0360 b0==0 in bc 0.0002
('sub-SCA203', 'ses-02') outside mask 0.0127 neg MD 0.0028 0<=MD<.025 0.0004 bin0 0.0158 max other 0.0286 b0==0 in bc 0.0000
('sub-SCA204', 'ses-01') outside mask 0.0069 neg MD 0.0068 0<=MD<.025 0.0001 bin0 0.0137 max other 0.0380 b0==0 in bc 0.0001
('sub-SCA204', 'ses-02') outside mask 0.0062 neg MD 0.0009 0<=MD<.025 0.0003 bin0 0.0074 max other 0.0288 b0==0 in bc 0.0000
('sub-SCA205', 'ses-01') outside mask 0.0010 neg MD 0.0058 0<=MD<.025 0.0000 bin0 0.0068 max other 0.0703 b0==0 in bc 0.0000
('sub-SCA205', 'ses-02') outside mask 0.0006 neg MD 0.0010 0<=MD<.025 0.0005 bin0 0.0020 max other 0.0592 b0==0 in bc 0.0000
('sub-SCA206', 'ses-01') outside mask 0.0291 neg MD 0.0131 0<=MD<.025 0.0003 bin0 0.0421 max other 0.0534 b0==0 in bc 0.0001
('sub-SCA206', 'ses-02') outside mask 0.0099 neg MD 0.0040 0<=MD<.025 0.0003 bin0 0.0142 max other 0.0472 b0==0 in bc 0.0000
('sub-SCA207', 'ses-01') outside mask 0.0160 neg MD 0.0151 0<=MD<.025 0.0001 bin0 0.0310 max other 0.0495 b0==0 in bc 0.0002
('sub-SCA207', 'ses-02') outside mask 0.0041 neg MD 0.0007 0<=MD<.025 0.0003 bin0 0.0052 max other 0.0434 b0==0 in bc 0.0000
('sub-SCA208', 'ses-01') outside mask 0.0116 neg MD 0.0018 0<=MD<.025 0.0001 bin0 0.0135 max other 0.0416 b0==0 in bc 0.0000
('sub-SCA208', 'ses-02') outside mask 0.0091 neg MD 0.0019 0<=MD<.025 0.0002 bin0 0.0111 max other 0.0393 b0==0 in bc 0.0000

[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > vis.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1]); import sca2,numpy as np,pandas as pd
from scipy import ndimage as ndi
from concurrent.futures import ThreadPoolExecutor
F=sca2.list_files(); D={**pickle.load(open("E_0.pkl","rb")),**pickle.load(open("E_25.pkl","rb"))}
def f(k):
    s=D[k]; m=s["mask"]; d=sca2.nifti(F,sca2.path(*k,"dwi.nii.gz")).get_fdata(dtype=np.float32); b0=s["b0"]; dw=d[...,1:]
    full=np.zeros(m.shape); full[m]=s["maps"]["restore"]["MD"]; ref=np.median(b0[m]); core=ndi.binary_erosion(m,iterations=5); csf=core&(b0>np.percentile(b0[core],97)); tis=core&(b0<np.percentile(b0[core],70))
    neg=m&(full<0); edge=m&~ndi.binary_erosion(m,iterations=1); bc=s["regions"][sca2.BC]["nearest"]
    return dict(sub=k[0],ses=k[1],csf_md=np.median(full[csf]),csf_dwi_over_tissue=np.median(dw[csf].mean(1))/np.median(dw[tis].mean(1)),csf_zero=(dw[csf]==0).mean(),tis_zero=(dw[tis]==0).mean(),tis_md=np.median(full[tis]),neg_edge=(neg&edge).sum()/max(neg.sum(),1),neg_bc=(neg&bc).sum()/bc.sum(),negbc_b0=np.median(b0[neg&bc])/ref if (neg&bc).any() else np.nan,negbc_dwi=np.median(dw[neg&bc].mean(1))/ref if (neg&bc).any() else np.nan, edgebc=((bc&edge).sum()/bc.sum()))
with ThreadPoolExecutor(3) as ex: t=pd.DataFrame(ex.map(f,sorted(D)))
t["grp"]=t["sub"].str[4:7]; print(t.groupby(["grp","ses"]).median(numeric_only=True).T.round(4))
p=t.pivot(index="sub",columns="ses",values="csf_md"); print((p["ses-02"]-p["ses-01"]).describe().round(3))
E
v/bin/python vis.py entries/mascalchi-2018; date -u
```

```
grp                     SCA             con        
ses                  ses-01  ses-02  ses-01  ses-02
csf_md               3.1972  3.0118  3.0011  2.8572
csf_dwi_over_tissue  0.3530  0.4300  0.3449  0.4164
csf_zero             0.0323  0.0000  0.0226  0.0000
tis_zero             0.0002  0.0000  0.0002  0.0000
tis_md               0.7900  0.8033  0.7627  0.7684
neg_edge             0.6525  0.7692  0.6941  0.7403
neg_bc               0.0128  0.0010  0.0107  0.0024
negbc_b0             0.0000  0.0583  0.0000  0.0659
negbc_dwi            0.0220  0.0656  0.0153  0.0708
edgebc               0.0264  0.0269  0.0395  0.0331
count    25.000
mean     -0.177
std       0.114
min      -0.445
25%      -0.262
50%      -0.184
75%      -0.082
max       0.005
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p="entries/mascalchi-2018/sca2.py"; s=open(p).read()
s=s.replace('''        maps = {k: {n: v.astype(np.float32) for n, v in indices_of(p).items()} for k, p in fits.items()}
''','''        for p in fits.values():
            p[b0[mask] <= 0] = np.nan                            # no b0 signal, so no tensor: no value
        maps = {k: {n: v.astype(np.float32) for n, v in indices_of(p).items()} for k, p in fits.items()}
''')
s=s.replace('''    vals = np.zeros(s["shape"], np.float32)
    vals[s["mask"]] = np.nan_to_num(s["maps"][fit][index])
    if voxels == "tensor":
        return vals[region_mask & s["mask"]]
''','''    vals = np.zeros(s["shape"], np.float32)
    vals[s["mask"]] = np.nan_to_num(s["maps"][fit][index])       # no value (outside BET, or no b0 signal) is zero
    if voxels == "tensor":
        has = np.zeros(s["shape"], bool)
        has[s["mask"]] = np.isfinite(s["maps"][fit]["MD"])
        return vals[region_mask & has]
''')
s=s.replace('''    good = np.isfinite(D).all((1, 2))''','''    good = np.isfinite(D).all((1, 2))''')
open(p,"w").write(s)
w=os.environ["TMPDIR"]+"/w/"
b=open(w+"build.py").read()
b=b.replace('''# RESTORE on made-up voxels''','''# Are the two visits comparable? Signal in CSF and in tissue, well inside the brain mask
from scipy import ndimage as ndi
def visit_signal(k):
    s = data[k]; b0, m = s["b0"], ndi.binary_erosion(s["mask"], iterations=5); md = np.zeros(s["shape"]); md[s["mask"]] = s["maps"]["restore"]["MD"]
    dw = sca2.nifti(files, sca2.path(*k, "dwi.nii.gz")).get_fdata(dtype=np.float32)[..., 1:]
    csf, tissue = m & (b0 > np.percentile(b0[m], 97)), m & (b0 < np.percentile(b0[m], 70)); bc = s["regions"][BC]["nearest"]
    return {"group": people.group[k[0]], "ses": k[1], "MD of CSF": np.nanmedian(md[csf]), "MD of tissue": np.nanmedian(md[tissue]),
            "weighted signal, CSF over tissue": np.median(dw[csf].mean(1)) / np.median(dw[tissue].mean(1)), "zeros in weighted CSF signal": (dw[csf] == 0).mean(),
            "region voxels with b0 = 0": (bc & (b0 <= 0)).sum() / bc.sum(), "region voxels with MD < 0": (bc & (md < 0)).sum() / bc.sum(), "region voxels outside BET": (bc & ~s["mask"]).sum() / bc.sum()}
vs = pd.DataFrame([visit_signal(k) for k in data])
print("medians over sessions"); print(vs.groupby(["group", "ses"]).median().T.round(4).to_string())
x = np.array(vs["MD of CSF"]).reshape(-1, 2); print("MD of CSF falls from the first visit to the second in", (x[:, 1] < x[:, 0]).sum(), "of", len(x), "subjects; mean change", (x[:, 1] - x[:, 0]).mean().round(3))
\'\'\',"visits")
code(\'\'\'
# RESTORE on made-up voxels''',1)
b=b.replace('''any_zero_in_head=(near == 0).any(-1).mean())''','''zero_near_middle=(near == 0).any(-1).mean())''')
b=b.replace('''    not_finite=1 - np.isfinite''','''    no_tensor=1 - np.isfinite''')
b=b.replace('''res = {}
for name''','''warnings.filterwarnings("ignore", category=pd.errors.PerformanceWarning)
res = {}
for name''')
b=b.replace('''for i in ("MD", "AD", "RD"):
    x = res["main"]["base"][BC][i]["peak location"]''','''h = {w: np.median([res["main"]["h"][(p, "ses-01", BC, "MD")][0] for p in g]) for w, g in (("controls", controls), ("SCA2", patients))}
print("\\\\nshare of the region in the bin at MD = 0, main reading, group medians:", {k: round(v, 4) for k, v in h.items()})
for i in ("MD", "AD", "RD"):
    x = res["main"]["base"][BC][i]["peak location"]''')
b=b.replace('''{", ".join''','''{", ".join''')
b=b.replace('''[f"{r[:3]} {i} {m}" for''','''[f"{'cerebrum' if r == CER else 'bc'} {i} {m}" for''')
b=b.replace(''': round(max(np.median(''',''': round(float(max(np.median(''').replace('''for who in (controls, patients)), 3) for i in INDICES})''','''for who in (controls, patients))), 3) for i in INDICES})''')
open(w+"build.py","w").write(b)
d=open(w+"dev.py").read()
d=d.replace('''g["data"]=dict(sorted(g["data"].items())); continue''','''g["data"]=dict(sorted(g["data"].items()))
        for s in g["data"].values():
            z=s["b0"][s["mask"]]<=0
            for m in s["maps"].values():
                for v in m.values(): v[z]=float("nan")
        continue''')
open(w+"dev.py","w").write(d)
E
R=$PWD/entries/mascalchi-2018; python $TMPDIR/w/build.py $R/reproduce_mascalchi_2018.ipynb; cd $TMPDIR/w && v/bin/python dev.py $R > dev2.log 2>&1; tail -3 dev2.log; python - <<'E'
s=open("dev2.log").read(); 
import re
for blk in s.split("\n#####")[1:]:
    t=blk.split("\n")[0]
    if "visits" in t or "sanity" in t and "voxels_with" in blk: print(blk[:3000])
    if "claim:" in t: print("###",t); print("\n".join(l[:235] for l in blk.split("\n")[1:] if re.match(r"(main|M\d|variant|ses-0|share|MD |AD |RD |FA |MO |leaving|change|rate per|without|masks|peak)",l)))
E
```

```
File "/tmp/claude-1001/w/dev.py", line 8
    for s in g["data"].values():
IndentationError: unexpected indent
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > dev.py <<'E'
import sys,os,nbformat,pickle,matplotlib; matplotlib.use("Agg")
R=sys.argv[1]; W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R)
nb=nbformat.read(R+"/reproduce_mascalchi_2018.ipynb",4); g={}
for c in nb.cells:
    if c.cell_type!="code": continue
    t=c.metadata.get("tags",[]); print("\n#####",t,flush=True)
    if "compute" in t:
        D={**pickle.load(open(W+"/E_0.pkl","rb")),**pickle.load(open(W+"/E_25.pkl","rb"))}; g["data"]=dict(sorted(D.items()))
        for s in D.values():
            z=s["b0"][s["mask"]]<=0
            for m in s["maps"].values():
                for v in m.values(): v[z]=float("nan")
        continue
    exec(c.source,g)
E
cat > sm.py <<'E'
import re
s=open("dev2.log").read()
for blk in s.split("\n#####")[1:]:
    t=blk.split("\n")[0]
    if "visits'" in t or ("sanity" in t and "voxels_with" in blk): print(blk[:3000])
    if "claim:" in t: print("###",t); print("\n".join(l[:235] for l in blk.split("\n")[1:] if re.match(r"(main|M\d|variant|ses-0|share|MD |AD |RD |FA |MO |leaving|change|rate per|without|masks|peak)",l)))
E
v/bin/python dev.py entries/mascalchi-2018 > dev2.log 2>&1; tail -2 dev2.log; python sm.py; date -u
```

```
change per patient: {'sub-SCA201': 0.062, 'sub-SCA202': 0.014, 'sub-SCA203': 0.161, 'sub-SCA204': 0.273, 'sub-SCA205': 0.094, 'sub-SCA206': 0.098, 'sub-SCA207': 0.201, 'sub-SCA208': 0.048, 'sub-SCA209': 0.057}
leaving out one patient, reading (a): 1.22 to 1.55; without sub-SCA206 1.28
 ['sanity']
per session, over the 50 sessions
                            min      median          max
noise                    8.3329     11.7270      16.6853
air_noise                3.3541      6.3404      15.7750
brain_mask_ml         1282.1520   1598.5440    1812.8520
voxels_with_dropped      0.0326      0.0641       0.1465
same_air_noise           0.0116      0.4006       0.9042
largest_shift_mm         0.5289      1.1575       4.0142
bc_voxels            10241.0000  13227.0000   16240.0000
cerebrum_voxels      70383.0000  89766.0000  102836.0000
bc_outside_mask          0.0000      0.0095       0.0439
MD_below_0               0.0014      0.0092       0.0194
MD_above_5               0.0000      0.0002       0.0056
no_tensor                0.0000      0.0033       0.0144

RESTORE leaves out at least one measurement in 6% of voxels with the main noise level and in 40% with the noise level from air (medians over sessions)

[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
w=os.environ["TMPDIR"]+"/w/"; b=open(w+"build.py").read()
b=b.replace('''h = {w: np.median([res["main"]["h"][(p, "ses-01", BC, "MD")][0] for p in g]) for w, g in (("controls", controls), ("SCA2", patients))}
print("\\\\nshare of the region in the bin at MD = 0, main reading, group medians:", {k: round(v, 4) for k, v in h.items()})
''','''adopted = "M5 c, MD AD RD above zero"
print("\\\\nthe adopted reading,", adopted); print(res[adopted]["tests"].loc[[("baseline", BC, *k) for k in items]].droplevel([0, 1]).round(5).to_string())
for i in ("MD", "RD", "FA"):
    print(f"share of the region in the bin at {i} = 0, group medians:", {n: {w: round(float(np.median([res[n]["h"][(p, "ses-01", BC, i)][0] for p in g])), 4) for w, g in (("controls", controls), ("SCA2", patients))} for n in ("main", adopted)})
''')
assert "adopted reading" in b
open(w+"build.py","w").write(b)
E
cat > entries/mascalchi-2018/requirements.in <<'E'
brainextractor
h5py
matplotlib
nibabel
numpy
openvino
pandas
requests
scipy
SimpleITK
threadpoolctl
E
cat > entries/mascalchi-2018/entry.yaml <<'E'
schema_version: 1
name: mascalchi-2018
type: reproduction
title: Histograms of diffusion tensor indices in SCA2 (Mascalchi et al. 2018)
description: Tests the findings of Mascalchi and colleagues (2018) on OpenNeuro ds001378, which holds the T1 and
  diffusion-weighted images of 9 patients with spinocerebellar ataxia type 2 and 16 controls, each examined
  twice. It fits the diffusion tensor, segments the cerebrum and the brainstem with the cerebellum, and compares
  the histograms of MD, FA, AD, RD and MO between the groups and over time. The clinical scores are not in the
  dataset.
license: Apache-2.0
notebooks:
- path: reproduce_mascalchi_2018.ipynb
  title: Reproducing Mascalchi et al. (2018) from OpenNeuro ds001378
  runtime_minutes: 50
helpers:
- sca2.py
related:
- id: openneuro:ds001378/00003
  relation: uses_data
- id: doi:10.1371/journal.pone.0200258
  relation: reproduces
E
R=$PWD/entries/mascalchi-2018; python $TMPDIR/w/build.py $R/reproduce_mascalchi_2018.ipynb; (python tools/entry.py lock entries/mascalchi-2018 2>&1 | tail -5); grep -E "^(numpy|scipy|openvino|numba|brainextractor|simpleitk|nibabel)==" entries/mascalchi-2018/requirements.lock.txt
cd $TMPDIR/w && v/bin/python dev.py $R > dev2.log 2>&1; grep -A12 "the adopted reading" dev2.log; date -u
```

```
wrote mascalchi-2018/requirements.lock.txt (Python 3.13, with hashes)
brainextractor==0.3.0 \
nibabel==5.5.0 \
numba==0.68.1 \
numpy==2.5.5 \
openvino==2026.5.1 \
scipy==1.18.1 \
simpleitk==2.6.0 \
the adopted reading, M5 c, MD AD RD above zero
                     controls     SCA2        p        a        b        c
index metric                                                              
MD    peak location   0.70707  0.85859  0.00002  0.00032  0.00009  0.00077
AD    peak location   0.90909  1.11111  0.00019  0.00344  0.00057  0.00918
RD    peak location   0.60606  0.80808  0.00004  0.00078  0.00016  0.00201
share of the region in the bin at MD = 0, group medians: {'main': {'controls': 0.0262, 'SCA2': 0.0174}, 'M5 c, MD AD RD above zero': {'controls': 0.0001, 'SCA2': 0.0001}}
share of the region in the bin at RD = 0, group medians: {'main': {'controls': 0.0294, 'SCA2': 0.0188}, 'M5 c, MD AD RD above zero': {'controls': 0.0004, 'SCA2': 0.0004}}
share of the region in the bin at FA = 0, group medians: {'main': {'controls': 0.0214, 'SCA2': 0.0133}, 'M5 c, MD AD RD above zero': {'controls': 0.0214, 'SCA2': 0.0133}}
MD peak per subject. controls: [0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71
 0.71 0.86] | SCA2: [0.   0.81 0.81 0.81 0.86 0.86 0.91 0.96 0.96]
AD peak per subject. controls: [0.86 0.86 0.86 0.86 0.86 0.91 0.91 0.91 0.91 0.91 0.91 0.91 0.91 0.91
[... 3 more lines not kept]
```

**Agent**

Writing the conclusions, header, summary, README and attempt record now, then the full clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/concl.py <<'E'
import json,os,re
D={}
D["header"]='''# Histograms of diffusion tensor indices in SCA2: Mascalchi et al. (2018) from OpenNeuro ds001378

**Paper.** Mascalchi M et al. (2018), "Histogram analysis of DTI-derived indices reveals pontocerebellar degeneration and
its progression in SCA2", PLOS ONE, [doi:10.1371/journal.pone.0200258](https://doi.org/10.1371/journal.pone.0200258).

**Dataset.** [OPENNEURO:ds001378](https://openneuro.org/datasets/ds001378), snapshot 00003, doi:10.18112/openneuro.ds001378.v00003.
The paper cites no version. 00003 is the only snapshot the archive lists, so it is the most recent one. Files are read from
the addresses pinned to it, into memory. The cell after the setup prints the archive's checksum (`id`) of every image read.

**Claims.** `claims/mascalchi-2018.yaml`, written from the full text served by PubMed Central (PMC6042729) and the supplement
S1 Appendix. M1 to M7 below are the shared methods in its opening comment.

| Claim | Here |
|---|---|
| `baseline-bc-diffusivity-medians` | tested |
| `baseline-bc-fa-median` | tested |
| `baseline-bc-mo-median` | tested |
| `baseline-bc-diffusivity-peak-locations` | tested |
| `baseline-bc-fa-peak-location` | tested |
| `baseline-bc-fa-peak-height` | tested |
| `baseline-bc-diffusivity-mo-peak-heights` | tested |
| `baseline-bc-mo-peak-location-same` | tested |
| `baseline-cerebrum-no-difference` | tested |
| `fig3b-mo-negative-values` | tested |
| `followup-same-pattern` | tested |
| `rate-bc-md-median` | tested |
| `rate-other-metrics-no-difference` | tested |
| `srm-bc-md-median` | tested |
| `rate-clinical-no-correlation` | blocked, the clinical data are not in the dataset |
| `srm-md-between-clinical-scales` | blocked, the clinical scores are not in the dataset |

**How this differs from the paper's method.** The images are processed from the start, with these substitutes. Each is
explained in `sca2.py`.

- Regions. The paper used FreeSurfer 5.3 and then edited brainstem and cerebellum by hand (S1 Appendix). FreeSurfer 5.3
  takes hours per scan and cannot be installed from a Python lock file, and the edits cannot be repeated from the paper.
  SynthSeg 2.0 robust, the network FreeSurfer ships, gives the same label numbers and is used here with no editing. This is
  an assumption, and the variant "without CSF" shows how much depends on it.
- Registration by mutual information in SimpleITK, in place of FSL FDT and FLIRT, with the same 12 degrees of freedom.
- BET in the Python version `brainextractor`, at the default threshold.
- RESTORE written in NumPy, in place of CAMINO.
'''
D["baseline-bc-diffusivity-medians"]='''**Result: partially reproduced.** All three medians are higher in SCA2 than in controls (MD 1.34 against 0.85, AD 1.55
against 1.09, RD 1.24 against 0.75 x 10^-3 mm2/s; corrected p of 0.0001 or less in every family), but none of the six values
is within tolerance under any deciding reading. All are above the paper's. With CSF-like voxels taken out of the masks five of
the six are within tolerance (MD 0.82 and 1.06), and only the AD of controls (1.061) stays outside. The excess therefore goes
with CSF inside the automatic labels, which the paper's hand edits may have removed.'''
D["baseline-bc-fa-median"]='''**Result: reproduced.** The FA median is 0.141 in SCA2 and 0.192 in controls, both within tolerance, and the corrected
p is below 0.001 in every family. Every reading and both variants give the same outcome.'''
D["baseline-bc-mo-median"]='''**Result: reproduced.** The MO median is 0.21 in SCA2 and 0.38 in controls, both within tolerance, with a corrected p of
0.007 (a), 0.002 (b) and 0.017 (c). The paper's p < 0.001 after correction is not reached in the main reading. Every reading
and both variants give the same outcome.'''
D["baseline-bc-diffusivity-peak-locations"]='''**Result: reproduced, resting on an assumption.** The six group medians are within tolerance under every deciding reading
(MD 0.71 and 0.86, AD 0.91 and 1.11, RD 0.61 and 0.81 in the main one). The tests depend on what is done with voxels that have no value. If they
count as zeros (M5 a), the highest bin of one patient is the one at 0, and AD fails the correction in families (a) and (c), which
would make the claim partially reproduced. If they are left out (M5 b or c), all three tests hold in every family (corrected p of
0.009 or less under c). Reading (c) is adopted, because Figure 3b of the paper shows the MD and RD histograms empty at 0 (claims
file, M5), while (a) puts 2.6% of the controls' voxels in the MD bin at 0. This choice was made after the results of all readings
were seen.'''
D["baseline-bc-fa-peak-location"]='''**Result: reproduced.** The FA peak is at 0.121 in SCA2 and 0.152 in controls, with a corrected p below 0.001 in every
family. The controls' value is one bin below the paper's 0.18, which is just inside the tolerance of one bin. Every reading and both
variants give the same outcome.'''
D["baseline-bc-fa-peak-height"]='''**Result: reproduced.** The FA peak holds 18.5% of the voxels in SCA2 and 14.3% in controls, both within tolerance, with
a corrected p below 0.001 in every family. Every reading and both variants give the same outcome.'''
D["baseline-bc-diffusivity-mo-peak-heights"]='''**Result: partially reproduced.** All four peaks are lower in SCA2 (corrected p below 0.001 in every family). The two MO heights are
within tolerance (0.070 and 0.092). The six heights of MD, AD and RD are below the paper's and out of tolerance (for example MD
0.048 and 0.100, against 0.07 and 0.14), so the histograms here are flatter. Without CSF-like voxels five of the eight values are
within tolerance.'''
D["baseline-bc-mo-peak-location-same"]='''**Result: reproduced.** The group medians are both 0.917, a difference of zero, and the test is not significant under any
reading (smallest corrected p 0.10). One control has its peak at 0 and one patient at 0.83 or lower; all others are at 0.92.'''
D["baseline-cerebrum-no-difference"]='''**Result: reproduced.** None of the 15 cerebral metrics differs after correction, in any family, reading or variant
(smallest corrected p 0.16). Four or five of the 15 have an uncorrected p below 0.05, and the MD median is 0.858 in SCA2
against 0.829 in controls, so the absence rests on the correction and is not evidence that the cerebrum is the same.'''
D["fig3b-mo-negative-values"]='''**Result: reproduced.** The median MO histogram of SCA2 is above that of controls in all 12 bins below 0, at baseline and
at follow-up, under every reading and variant. At baseline those bins sum to 0.35 in SCA2 and 0.29 in controls.'''
D["followup-same-pattern"]='''**Result: reproduced.** At follow-up all 14 metrics differ in the direction Table 1 gives for baseline, under every
reading and variant. In the main reading all 14 are also significant after correction (largest corrected p 0.008).'''
D["rate-bc-md-median"]='''**Result: partially reproduced, resting on an assumption.** The MD median rises faster in SCA2 (0.025 x 10^-3 mm2/s per year)
than in controls (0.004), with a corrected p of 0.003 or less in the main reading, and the test holds in every family under every
deciding reading. The values are not both within tolerance: the rise in patients is about 2.5 times the paper's 0.010. The
paper's p < 0.001 after correction is met only in family (b). It holds without the patient who has 11
directions at follow-up, and without the three controls whose region is cut by the image at follow-up. It does depend on the masks:
without CSF-like voxels both values match the paper (0.011 and 0.001) but the test no longer passes the correction in any family.
The assumption is that the unedited automatic labels stand in for the paper's.'''
D["rate-other-metrics-no-difference"]='''**Result: not reproduced, resting on an assumption.** The rates of change of the AD and RD medians in the
brainstem-cerebellum also differ (AD 0.027 against 0.003, corrected p 0.011 to 0.039; RD 0.023 against 0.004, corrected p 0.001 to
0.005). RD is significant in every family under every deciding reading. The other 27 metrics, all those of the cerebrum among them,
do not differ. MD is made of AD and RD, so the three rise together. The outcome depends on the masks: without CSF-like voxels
neither is significant in families (a) and (c), and only AD is in (b). Table 1 has the same direction for both (AD 0.010 and RD
0.011 in SCA2 against -0.002 and -0.004), so the disagreement is about significance.'''
D["srm-bc-md-median"]='''**Result: reproduced, resting on an assumption.** Under reading (c) of the voxels counted (M5), adopted here as for the peak
locations, the SRM is 1.19 for the change and 1.27 for the rate, both within 1.2 +/- 0.12. The outcome depends on that choice. In the main
reading the values are 1.34 and 1.43 and the claim would not be reproduced; readings M4 b and M5 b give a value within tolerance,
M1 b and M2 do not. With nine patients the value is loose: leaving out one patient moves it from 1.22 to 1.55 in the main
reading. Mean change and spread are both larger here than the paper's rates suggest, so the match is in their ratio only.'''
D["summary"]='''## Summary

| Claim | Outcome |
|---|---|
| Baseline medians of MD, AD and RD higher in SCA2, brainstem-cerebellum | Partially reproduced |
| Baseline median of FA lower | Reproduced |
| Baseline median of MO lower | Reproduced |
| Baseline peak locations of MD, AD and RD higher | Reproduced (assumption) |
| Baseline peak location of FA lower | Reproduced |
| Baseline peak height of FA higher | Reproduced |
| Baseline peak heights of MD, AD, RD and MO lower | Partially reproduced |
| Baseline peak location of MO the same | Reproduced |
| No baseline difference in the cerebrum | Reproduced |
| MO histogram higher at negative values in SCA2 | Reproduced |
| Same pattern at follow-up | Reproduced |
| MD median rises faster in SCA2 | Partially reproduced (assumption) |
| No other rate of change differs | Not reproduced (assumption) |
| SRM of the MD median is 1.2 | Reproduced (assumption) |
| Rates do not correlate with clinical data | Blocked: data missing |
| SRM of MD lies between those of ICARS and IACRS | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

**What the outcomes rest on.** The regions matter most. The paper's were edited by hand and are not shared. The unedited
automatic labels used here hold more CSF, which raises the diffusivities of the shrunken cerebellum. With CSF-like voxels
removed the baseline values come close to Table 1, and the faster change of MD, AD and RD mostly loses its significance. The
second choice is whether voxels with no value count as zeros. It decides the peak locations and the SRM.

**The dataset.**

- No clinical data: no triplet number, disease duration, IACRS or ICARS.
- `sub-SCA206` has 11 of the 15 diffusion directions at follow-up, with no note.
- The two visits differ in their diffusion images. At the first, weighted signal in CSF is lower and partly cut to zero, and the MD of
  CSF is higher in 24 of 25 subjects (by 0.18 x 10^-3 mm2/s on average). It is so in both groups, and why is not said.
- The intervals between visits differ from the paper's summary, mostly at the short end (1.64 years against 1.9 in controls).
- The bottom of the cerebellum is outside the diffusion image in three controls at follow-up (up to 11% of the region).
- The T1 sidecar files are not valid UTF-8, and the archive does not serve them.
'''
import yaml
for c in yaml.safe_load(open(os.path.join(os.environ["REPO"],"claims/mascalchi-2018.yaml")))["claims"]:
    q=c.get("quote"); D["q:"+c["id"]]=" ".join(c["statement"].split())+("\n\n> "+" ".join(q.split()) if q else "\n\nNo sentence of the paper states it; it is read from Table 1.")
json.dump(D,open(os.path.join(os.environ["TMPDIR"],"w/concl.json"),"w"))
E
export REPO=$PWD; python - <<'E'
import os
w=os.environ["TMPDIR"]+"/w/"; b=open(w+"build.py").read()
b=b.replace("""md('''
## Processing
""","""code('''
ids = pd.DataFrame({k: {kind: files[sca2.path(*k, f"{kind}.nii.gz")]["id"].split("--")[1][:32] for kind in ("T1w", "dwi")} for k in sessions}).T
print("MD5 of each image in the snapshot (the archive's id)"); print(ids.to_string())
print("participants.tsv:", files["participants.tsv"]["id"])
''')
md('''
## Processing
""",1)
open(w+"build.py","w").write(b)
E
python $TMPDIR/w/concl.py && python $TMPDIR/w/build.py entries/mascalchi-2018/reproduce_mascalchi_2018.ipynb && python - <<'E'
import json,os,re
D=json.load(open(os.environ["TMPDIR"]+"/w/concl.json"))
for k,v in D.items():
    if "—" in v or re.search(r"\brather\b",v): print("style",k)
E
cat > entries/mascalchi-2018/README.md <<'E'
# Mascalchi et al. (2018) from OpenNeuro ds001378

Tests the findings of [Mascalchi et al. (2018)](https://doi.org/10.1371/journal.pone.0200258) on
[OPENNEURO:ds001378](https://openneuro.org/datasets/ds001378), snapshot 00003. It holds the T1 and
diffusion-weighted images of 9 patients with SCA2 and 16 controls, each examined twice.

| Claim | Outcome |
|---|---|
| Baseline medians of MD, AD and RD are higher in SCA2 (brainstem-cerebellum) | Partially reproduced |
| Baseline median of FA is lower in SCA2 | Reproduced |
| Baseline median of MO is lower in SCA2 | Reproduced |
| Baseline peak locations of MD, AD and RD are higher in SCA2 | Reproduced, on an assumption |
| Baseline peak location of FA is lower in SCA2 | Reproduced |
| Baseline peak height of FA is higher in SCA2 | Reproduced |
| Baseline peak heights of MD, AD, RD and MO are lower in SCA2 | Partially reproduced |
| Baseline peak location of MO does not differ | Reproduced |
| No baseline difference in the cerebrum | Reproduced |
| The MO histogram is higher at negative values in SCA2 | Reproduced |
| The same pattern is present at follow-up | Reproduced |
| The MD median rises faster in SCA2 | Partially reproduced, on an assumption |
| No other rate of change differs | Not reproduced, on an assumption |
| The SRM of the MD median is 1.2 | Reproduced, on an assumption |
| Rates of change do not correlate with clinical data | Blocked: data missing |
| The SRM of MD lies between those of ICARS and IACRS | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper segmented the T1 images with FreeSurfer 5.3 and edited brainstem and cerebellum by hand. That
cannot be repeated here, so the regions come from SynthSeg 2.0 robust, the network FreeSurfer ships, with no
editing. The regions decide much of the result, and the notebook shows it with a second set of masks that leaves out
voxels that look like CSF.

Checks made on the data: group sizes, ages and sex against the paper; grid, voxel size and number of
directions of every image; copies among the images; volumes of the same subject at the two visits; whether the
signal in CSF and tissue is comparable between visits; and how much of each region lies inside the diffusion image.

- `reproduce_mascalchi_2018.ipynb`: the analysis. It takes about 50 minutes on 4 CPUs and 10 GB of memory, most of it
  the diffusion processing (16 minutes) and the segmentation (31 minutes).
- `sca2.py`: reading the files, the diffusion processing, the segmentation, and the histogram metrics and tests.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mascalchi-2018-01.yaml`](../../attempts/mascalchi-2018-01.yaml).
E
(cd $TMPDIR/w && v/bin/python dev.py $REPO/entries/mascalchi-2018 > dev3.log 2>&1; tail -1 dev3.log); python tools/entry.py check entries/mascalchi-2018 2>&1 | tail -8; date -u
```

```
leaving out one patient, reading (a): 1.22 to 1.55; without sub-SCA206 1.28
0 error(s)
Thu Dec 31 03:57:58 UTC 2026
```

**Agent**

The check passes. I'm tightening a few roundings against the log, then doing the full clean run (about 50 min, single run).

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/concl.py"; s=open(p).read()
for a,b in [("corrected p of 0.0001 or less in every family","corrected p below 0.001 in every family"),
 ("(corrected p of\n0.009 or less under c)","(corrected p\nbelow 0.01 under c)"),
 ("with a corrected p of 0.003 or less in the main reading","with a corrected p of 0.0033 or less in the main reading")]:
    assert a in s,a; s=s.replace(a,b)
open(p,"w").write(s)
E
export REPO=$PWD; python $TMPDIR/w/concl.py && python $TMPDIR/w/build.py entries/mascalchi-2018/reproduce_mascalchi_2018.ipynb
grep -A3 "peak per subject. controls: \[0.   0.92" $TMPDIR/w/dev3.log; sed -n '/visits.\]/,/subjects; mean/p' $TMPDIR/w/dev3.log; free -g | sed -n 2p
time python tools/entry.py all entries/mascalchi-2018 2>&1 | tail -15; date -u
```

```
peak per subject. controls: [0.   0.92 0.92 0.92 0.92 0.92 0.92 0.92 0.92 0.92 0.92 0.92 0.92 0.92
 0.92 0.92] | SCA2: [0.   0.83 0.92 0.92 0.92 0.92 0.92 0.92 0.92]

##### ['claim:baseline-cerebrum-no-difference']
##### ['visits']
medians over sessions
group                            CONTROL            SCA2        
ses                               ses-01  ses-02  ses-01  ses-02
MD of CSF                         3.0011  2.8572  3.1972  3.0118
MD of tissue                      0.7627  0.7684  0.7900  0.8033
weighted signal, CSF over tissue  0.3449  0.4164  0.3530  0.4300
zeros in weighted CSF signal      0.0226  0.0000  0.0323  0.0000
region voxels with b0 = 0         0.0068  0.0000  0.0093  0.0000
region voxels with MD < 0         0.0051  0.0024  0.0052  0.0010
region voxels outside BET         0.0145  0.0090  0.0069  0.0062
MD of CSF falls from the first visit to the second in 24 of 25 subjects; mean change -0.177
Mem:              15           1          10           0           4          14
Installed kernelspec registry-mascalchi-2018 in executed/mascalchi-2018/.venv/share/jupyter/kernels/registry-mascalchi-2018
0 error(s)
pass  reproduce_mascalchi_2018.ipynb  (2919 s)
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dump.py <<'E'
import nbformat,sys,base64,os
nb=nbformat.read(sys.argv[1],4); n=0
for c in nb.cells:
    if c.cell_type!="code": continue
    print("\n#####",c.metadata.get("tags",[]))
    for o in c.outputs:
        if o.output_type=="stream": print(o.name if o.name!="stdout" else "",o.text)
        elif "image/png" in o.get("data",{}): n+=1; open(f"{os.environ['TMPDIR']}/w/fig{n}.png","wb").write(base64.b64decode(o.data["image/png"]))
        elif o.output_type=="error": print("ERR",o.evalue)
E
P=$TMPDIR/w/v/bin/python; ls executed/mascalchi-2018; $P $TMPDIR/w/dump.py executed/mascalchi-2018/reproduce_mascalchi_2018.ipynb > $TMPDIR/w/exec.log; diff <(grep -v "^ *$" $TMPDIR/w/dev3.log) <(grep -v "^ *$" $TMPDIR/w/exec.log) | cut -c1-230 | head -150
```

```
reproduce_mascalchi_2018.ipynb
result.json
2c2
< 257 files; 9 patients, 16 controls, 50 sessions
---
>  257 files; 9 patients, 16 controls, 50 sessions
5c5
< MD5 of each image in the snapshot (the archive's id)
---
>  MD5 of each image in the snapshot (the archive's id)
58a59,60
>  diffusion maps of 50 sessions: 16.8 min
>  segmentation: 30.8 min
60c62
< gender   f  m
---
>  gender   f  m
72c74
< most similar pair of b0 images: ('sub-control14', 'ses-01') ('sub-control14', 'ses-02') r = 0.835 (1 would be a copy)
---
[... 125 more lines not kept]
```

**Agent**

The clean run matches the development numbers exactly, so the pipeline is deterministic. Checking the figures:

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n '/claim:rate-bc-md-median/,/claim:srm/p' $TMPDIR/w/exec.log | cut -c1-200 | head -40; sed -n '/finding-intervals/,/all-tests/p' $TMPDIR/w/exec.log
```

```
##### ['claim:rate-bc-md-median']
 main reading
              controls    paper_controls     SCA2      paper_SCA2        p        a        b        c
index metric                                                                                         
MD    median   0.00355  -0.003 +/- 0.006  0.02515  0.01 +/- 0.014  0.00007  0.00197  0.00098  0.00328

                                                               a                                 b                                 c values within medians, controls medians, SCA2
reading                                                                                                                                                                           
main                            partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)           0/2             0.004         0.025
M1 b, cerebrum without deep GM  partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)           0/2             0.004         0.025
M2, noise level from air        partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)           0/2             0.003         0.025
M4 b, trilinear masks           partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)           0/2             0.004         0.025
M5 b, voxels with a tensor      partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)           1/2             0.002         0.024
M5 c, MD AD RD above zero       partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)           1/2             0.002         0.024
variant, linear fit             partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)  partially_reproduced (1/1 tests)           0/2             0.004         0.025
variant, without CSF              
[... 64 more lines not kept]
```

**Agent**

Figures look right, and the small MO bump at 0 matches the one described for the paper's Figure 3b. Now fixing the two sentences and writing the attempt record. After that comes the final clean run.

**Agent calls Bash**

```bash
python - <<'E'
import os
w=os.environ["TMPDIR"]+"/w/"
s=open(w+"concl.py").read()
a="One control has its peak at 0 and one patient at 0.83 or lower; all others are at 0.92."
assert a in s; s=s.replace(a,"One control and one patient have their peak at 0 (voxels with no value count as 0 here), and one patient at 0.83; all\nothers are at 0.92."); open(w+"concl.py","w").write(s)
b=open(w+"build.py").read()
a="Each cell loads what it needs, so that it can be copied and run on its own with `sca2.py`."
assert a in b; b=b.replace(a,"Each cell loads what it needs, so that it can be copied and run on its own with `sca2.py`. The last one is the exception, as\nit uses the regions computed above."); open(w+"build.py","w").write(b)
E
cat > $TMPDIR/w/att.py <<'E'
import yaml
NB="reproduce_mascalchi_2018.ipynb"
SEG=("Regions come from SynthSeg 2.0 robust with no manual editing. The paper used FreeSurfer 5.3 and edited brainstem and cerebellum by hand "
     "(S1 Appendix, last sentence of the text), which cannot be repeated from the paper.")
SEGA=("Assumed that the unedited SynthSeg labels stand in for the paper's hand-edited FreeSurfer labels, because they use the same label numbers and "
      "are the segmentation FreeSurfer itself ships. A variant without voxels that look like CSF on the T1 image gives another outcome, stated in the notes.")
PROC=("Affine registrations use mutual information in SimpleITK in place of FSL FDT and FLIRT, BET is the Python version brainextractor at threshold 0.5, and RESTORE is "
      "written in NumPy in place of CAMINO.")
NOISE=("The paper does not give the noise level for RESTORE (Methods, DTI processing). The main one is estimated from the residuals of a linear fit in the brain, the second "
       "from air; with the second, outliers would be found in 40% of voxels. Both are run.")
M5=("Assumed that voxels with no value are left out of the MD, AD and RD histograms (reading c of M5). The Methods say only that histograms are normalized over the total number of voxels "
    "(Histogram analysis, paragraph 2), but Figure 3b shows MD and RD empty at 0, where counting them would put 2.6% of the controls' voxels for MD. The choice was made after the results of all readings were seen.")
D11="One patient (sub-SCA206) has 11 diffusion directions at follow-up, where the paper states 15."
O=[]
def o(c,out,notes,measured=None,dev=(),assumed=False,**k):
    r=dict(claim=c,outcome=out,**k)
    if out!="blocked": r.update(notebook=NB,output="claim:"+c)
    if measured: r["measured"]=measured
    if assumed: r["assumed"]=True
    r["notes"]=notes
    if out!="blocked": r["deviations"]=[SEG,PROC,NOISE,*dev]
    O.append(r)
o("baseline-bc-diffusivity-medians","partially_reproduced","All three medians are higher in SCA2, with a corrected p below 0.001 in the three families of the correction. None of the six values is within tolerance under any deciding reading, and all are above the paper's. Without CSF-like voxels in the masks five of six are within tolerance (MD 0.824 and 1.063, AD 1.061 and 1.284, RD 0.724 and 0.970), so the excess goes with CSF inside the automatic labels. The outcome is the same under every reading and variant.",[0.851,1.340,1.089,1.546,0.755,1.236])
o("baseline-bc-fa-median","reproduced","Corrected p below 0.001 in every family. The same outcome under every reading and variant (controls 0.183 to 0.199, SCA2 0.134 to 0.157).",[0.192,0.141])
o("baseline-bc-mo-median","reproduced","Corrected p 0.007, 0.002 and 0.017 in families a, b and c, so the paper's p < 0.001 after correction is not reached in the main reading. The same outcome under every reading and variant.",[0.380,0.212])
o("baseline-bc-diffusivity-peak-locations","reproduced","The six values are within tolerance under every deciding reading. The tests depend on voxels with no value. Left out of the diffusivity histograms (M5 c, adopted), the corrected p is below 0.01 for all three indices in every family, and it is 0.0003, 0.003 and 0.0008 for MD, AD and RD in family a; M5 b also gives all three. Counted as zeros (M5 a), one patient's highest bin is the one at 0, and AD fails in families a and c (p 0.073 and 0.19), which would be partially reproduced. Question for the authors, were voxels with no diffusion value counted in the histograms and medians, and over which comparisons was the Holm-Bonferroni correction made?",[0.707,0.859,0.909,1.111,0.606,0.808],[M5],True)
o("baseline-bc-fa-peak-location","reproduced","Corrected p below 0.001 in every family. The controls' value is one bin below the paper's 0.18, just inside the tolerance. The same outcome under every reading and variant.",[0.152,0.121])
o("baseline-bc-fa-peak-height","reproduced","Corrected p below 0.001 in every family. The same outcome under every reading and variant.",[0.143,0.185])
o("baseline-bc-diffusivity-mo-peak-heights","partially_reproduced","All four peaks are lower in SCA2, with a corrected p below 0.001 in every family. The two MO values are within tolerance and the six of MD, AD and RD are below it, so the histograms are flatter than the paper's. Without CSF-like voxels five of eight values are within tolerance. The outcome is the same under every reading and variant.",[0.100,0.048,0.072,0.041,0.087,0.045,0.092,0.070])
o("baseline-bc-mo-peak-location-same","reproduced","The group medians are equal. The smallest corrected p under any reading is 0.10. The statement also says this is the only one of the 15 metrics that does not differ; in the main reading AD peak location is a second one in families a and c.",[0.917,0.917])
o("baseline-cerebrum-no-difference","reproduced","None of the 15 metrics is significant after correction in any family, reading or variant (smallest corrected p 0.16). Four or five have an uncorrected p below 0.05. The largest differences are small, for example an MD median of 0.858 in SCA2 and 0.829 in controls.",dev=["Hippocampus, amygdala and ventral diencephalon are counted with the deep gray nuclei in reading a of M1 and left out in reading b, as the claims file sets out."])
o("fig3b-mo-negative-values","reproduced","SCA2 is higher in all 12 bins below 0, at baseline and at follow-up, under every reading and variant. At baseline these bins sum to 0.352 in SCA2 and 0.286 in controls.")
o("followup-same-pattern","reproduced","All 14 metrics differ in the expected direction under every reading and variant. In the main reading all 14 are also significant after correction over the 30 comparisons at follow-up (largest corrected p 0.008).",dev=[D11])
o("rate-bc-md-median","partially_reproduced","The rate is higher in SCA2, with a corrected p of 0.0020, 0.0010 and 0.0033 in families a, b and c (uncorrected 0.00007), and the test holds under every deciding reading. The values are not both within tolerance; the rise in patients is about 2.5 times the paper's. It holds without sub-SCA206 (uncorrected p 0.0002) and without three controls whose region is cut at follow-up (0.0003). Without CSF-like voxels both values match the paper (0.001 and 0.011) but the corrected test fails in every family (0.23, 0.11 and 0.36), which would be not reproduced. Question for the authors, could the edited region masks be shared, or the rule for CSF between the folia?",[0.0035,0.0251],[SEGA,D11],True)
o("rate-other-metrics-no-difference","not_reproduced","The rates of the AD and RD medians in the brainstem-cerebellum also differ (AD 0.0270 in SCA2 and 0.0028 in controls, corrected p 0.023, 0.011 and 0.039; RD 0.0234 and 0.0039, corrected p 0.003, 0.001 and 0.005). RD is significant in every family under every deciding reading. The other 27 metrics do not differ. Without CSF-like voxels none is significant in families a and c, and AD is in family b, so the outcome rests on the masks. Table 1 has the same direction for AD and RD without significance.",dev=[SEGA,D11],assumed=True)
o("srm-bc-md-median","reproduced","Under M5 c (adopted) the SRM is 1.19 for the change and 1.27 for the rate, both within tolerance. The main reading gives 1.34 and 1.43, which would be not reproduced; M4 b (1.31) and M5 b (1.24) are within tolerance for the change, M1 b and M2 are not. Leaving out one patient moves the main value from 1.22 to 1.55. Without CSF-like voxels it is 1.08 and 1.10. The paper gives no formula for the SRM. Question for the authors, is it the mean change over its standard deviation, and of the change or of the yearly rate?",1.191,[M5,SEGA,D11,"The SRM is the mean change divided by its standard deviation, the usual definition; the paper names it and gives no formula."],True)
o("rate-clinical-no-correlation","blocked","The dataset holds no triplet number, disease duration, IACRS or ICARS. participants.tsv has group, age, gender and the days between visits only. The paper and its supplement give group means, not values per patient.",blocked_by="data_missing")
o("srm-md-between-clinical-scales","blocked","The IACRS and ICARS scores at the two visits are not in the dataset, nor per patient in the paper or its supplement. The SRM of the MD median is in srm-bc-md-median.",blocked_by="data_missing")
F=[
 dict(kind="data_missing",severity="major",statement="The clinical data of the patients are not in the dataset: number of triplets, disease duration, and the IACRS and ICARS scores at the two visits. participants.tsv has only group, age, gender and the days between visits. Two of the paper's findings cannot be tested.",notebook=NB,output="finding-no-clinical-data"),
 dict(kind="other",about="data",severity="major",statement="The diffusion images of the two visits are not equivalent, which matters for any longitudinal use. At the first visit part of the weighted signal in and around the head is cut to exactly zero (median 11% of voxels in a central block have a zero, against 0.07% at the second), the weighted signal of CSF relative to tissue is lower (0.35 against 0.42), and the MD of CSF is higher in 24 of 25 subjects, by 0.18 x 10^-3 mm2/s on average. The repetition time in the headers also varies more at the first visit (9.15 to 9.70 s, against 9.37 to 9.50 s). Both groups show it. The README and the paper describe one protocol, and the cause is not documented.",notebook=NB,output="finding-visits-differ"),
 dict(kind="data_missing",severity="minor",statement="The follow-up diffusion scan of sub-SCA206 has 11 weighted volumes, where every other scan, the README and the paper have 15. Nothing in the dataset notes it.",notebook=NB,output="finding-missing-directions"),
 dict(kind="other",about="data",severity="minor",statement="The intervals between visits in participants.tsv do not give the paper's summary. Patients have 3.40 +/- 0.56 years (2.11 to 4.01) where the paper states 3.6 +/- 0.7 (2.2 to 4.0), and controls 1.64 to 4.61 where it states 1.9 to 4.7. Three patients share an interval of 1372 days and two one of 1169 days. Rates of change divide by these values.",notebook=NB,output="finding-intervals"),
 dict(kind="format_error",severity="minor",statement="The 50 T1w.json sidecars are one identical file that is not valid UTF-8 (a degree sign stored as the byte 0xb0), so it is not valid JSON, and the archive's address for it answers with an error 500. The file can be read from the archive's GitHub mirror. The diffusion images have no sidecar.",notebook=NB,output="finding-sidecars"),
 dict(kind="other",about="data",severity="minor",statement="The diffusion images of three controls at follow-up do not cover the bottom of the cerebellum. They miss 11% (sub-control07), 5% (sub-control03) and 4% (sub-control16) of the brainstem and cerebellum seen on the T1 image, and 1% or less at baseline.",notebook=NB,output="finding-field-of-view"),
 dict(kind="methods_unavailable",statement="The region masks, edited by hand, are neither shared nor described well enough to repeat, and they decide the longitudinal results. With unedited automatic masks the MD, AD and RD medians all rise faster in patients; with CSF-like voxels removed the baseline values come close to Table 1 but the faster rise of MD is no longer significant after correction. Could the authors share the masks, or say how CSF between the cerebellar folia was treated?"),
 dict(kind="methods_unavailable",statement="The paper does not say whether voxels of a region with no diffusion value are counted in the histograms and medians. The Methods suggest that all are, and Figure 3b shows MD and RD empty at 0. The choice decides the peak location tests and the SRM here. Which was done?"),
 dict(kind="methods_unavailable",statement="The paper does not say over which comparisons the Holm-Bonferroni correction was made, what noise level RESTORE was given, or how the standardised response mean was computed (from the change or the yearly rate). Could the authors confirm these?"),
 dict(kind="paper_inconsistency",statement="The abstract gives the peak heights of the diffusivities a unit of 10^-3 mm2/s/year. A height of a normalized histogram is a fraction of voxels, as Figure 3 and Table 1 have it."),
]
R=dict(schema_version=3,id="mascalchi-2018-01",datasets=[dict(archive="openneuro",id="ds001378",version="00003",doi="10.18112/openneuro.ds001378.v00003",relation="primary")],
 paper="doi:10.1371/journal.pone.0200258",date="2026-12-31",entry="mascalchi-2018",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52885568211")),
 inputs=[dict(what="Weights of the segmentation network SynthSeg 2.0 robust (synthseg_robust_2.0.h5), used in place of FreeSurfer 5.3. Software, not measurements.",source="FreeSurfer's file server (surfer.nmr.mgh.harvard.edu, repo/annex.git), the file that github.com/freesurfer/freesurfer names in mri_synthseg/, SHA-256 7bc30bf5c3d204f20c4a6cb5a283aedbcab6af1de927cda783f59b67d19cb01c"),
  dict(what="The T1w.json sidecar, which the archive does not serve, read to show the finding on it. No claim uses it.",source="https://github.com/OpenNeuroDatasets/ds001378 at tag 00003")],
 outcomes=O,findings=F)
class Dm(yaml.SafeDumper):
    def increase_indent(s,flow=False,indentless=False): return super().increase_indent(flow,True)
yaml.dump(R,open("attempts/mascalchi-2018-01.yaml","w"),Dumper=Dm,sort_keys=False,allow_unicode=True,width=100)
E
export REPO=$PWD; python $TMPDIR/w/concl.py && python $TMPDIR/w/build.py entries/mascalchi-2018/reproduce_mascalchi_2018.ipynb && python $TMPDIR/w/att.py && python tools/entry.py check entries/mascalchi-2018 | tail; grep -nE "—|\brather\b" attempts/mascalchi-2018-01.yaml entries/mascalchi-2018/*.{md,py,yaml,ipynb}; sed -n '/finding-visits/,/finding-field/p' $TMPDIR/w/exec.log | grep "near_middle" ; date -u
```

```
error: attempts/mascalchi-2018-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
zero_near_middle min     0.0010  0.0000
Thu Dec 31 04:49:30 UTC 2026
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (one message, plus automated harness reminders) asked me to be the **author** of a reproduction attempt in the reproduction registry, repo ` (branch `attempt/mascalchi-2018`), following `docs/protocol.md` (version `pilot-20`) exactly: Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/<name>`. Do not verify own work. Target: doi:10.1371/journal.pone.0200258 (Mascalchi et al. 2018, SCA2 DTI histograms) on OPENNEURO:ds001378 snapshot 00003 (DOI 10.18112/openneuro.ds001378.v00003), claims in `claims/mascalchi-2018.yaml` (must not be changed). Final message must be a concise report with: (1) outcome per claim table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked of a reader (none); (3) every point where the protocol was unclear/wrong/missing, numbered, each with what I did; (4) runtime and anything that failed.

## 2. Key Technical Concepts
- Pipeline (all in memory, streamed): affine motion/eddy correction to b0 (SimpleITK Mattes MI), BET (`brainextractor`), own vectorised RESTORE, T1-to-b0 affine, segmentation by SynthSeg 2.0 robust in OpenVINO (weights from FreeSurfer's annex server by SHA-256), region masks, histograms (M5 bins), Mann-Whitney + Holm in families a/b/c, SRM.
- Readings run: main, M1 b, M2 air noise, M4 b, M5 b, M5 c; variants that decide nothing: linear fit, without CSF.
- Assumptions: unedited SynthSeg labels stand in for hand-edited FreeSurfer 5.3; RESTORE noise from residuals of linear fit (fixed before group results; air noise makes RESTORE drop a measurement in 40% of voxels vs 6%); M5 reading (c) adopted where readings disagree (peak locations, SRM) because Figure 3b shows MD/RD empty at 0 while (a) puts 2.6% of control voxels there. That choice was made after results were seen, and this is disclosed.
- Pipeline is deterministic (clean run matched dev run exactly).

## 3. Files and Code Sections
Created by me (all under the repo unless noted):
- `entries/mascalchi-2018/sca2.py`: helper module (final; reading, DWI processing, Segmenter, region_masks, all_dwi, add_regions, measure, group_tests, READINGS, zlib_seed).
- `entries/mascalchi-2018/reproduce_mascalchi_2018.ipynb`: generated by `$TMPDIR/w/build.py <path>`; do not edit by hand, regenerate.
- `entries/mascalchi-2018/entry.yaml`, (lock added `python` field), `requirements.in`, `requirements.lock.txt` (Python 3.13), `README.md` (outcome table, failure sentence, checks made).
- `executed/mascalchi-2018/` (git-ignored): executed notebook + `result.json`; the handover folder is NOT built yet.
- NOT yet written: `attempts/mascalchi-2018-01.yaml`.
- No `questions/mascalchi-2018.yaml` needed (no misreading of the paper found).

Dev files in `$TMPDIR/w/` (= `/tmp/claude-1001/w/`): `build.py` (notebook builder), `concl.py` (conclusions/header/summary text; writes `concl.json`; needs `export REPO=$PWD`), `dev.py` (runs the notebook code against pickled processed data `E_0.pkl`,`E_25.pkl` in ~1 min), `dump.py` (extracts outputs/figures from executed notebook), `exec.log` (outputs of clean run), venv `v/`.
Rebuild: `export REPO=$PWD; python $TMPDIR/w/concl.py && python $TMPDIR/w/build.py entries/mascalchi-2018/reproduce_mascalchi_2018.ipynb`.

Notebook cell tags: `compute`, `sanity` (2), `visits`, `finding-no-clinical-data`, `finding-missing-directions`, `finding-intervals`, `finding-sidecars`, `finding-visits-differ`, `finding-field-of-view`, `all-tests`, `claim:<id>` for the 14 tested claims.

Attempt record format (schema_version 3): fields `id: mascalchi-2018-01`, `datasets` (archive openneuro, id ds001378, version "00003", doi 10.18112/openneuro.ds001378.v00003, relation primary), `paper`, `date: 2026-12-31`, `entry: mascalchi-2018`, `provenance` (kind agent; accountable name CatalystNeuro; agent harness "Claude Code", model "claude-opus-5-6", protocol pilot-20; runner platform "GitHub Actions", url https://github.com/encorescience/encore-registry/actions/runs/52885568211), `inputs` (what/source), `outcomes` (claim, outcome, notebook, output `claim:<id>`, measured in order of `expected`, notes, deviations, `assumed`, `blocked_by`), `findings` (kind, statement, about when kind is other/selection_undocumented, severity for data findings, notebook, output). Every one of 16 claims needs an outcome.

Inputs to list: SynthSeg 2.0 robust weights, `synthseg_robust_2.0.h5`, SHA-256 7bc30bf5c3d204f20c4a6cb5a283aedbcab6af1de927cda783f59b67d19cb01c, from FreeSurfer's annex server (key named in freesurfer/freesurfer dev, `mri_synthseg/`); network architecture from BBillot/SynthSeg commit 2a2aa3bbfccb83f8253a51ca8b329b9938a2646d (software, not data).

### Outcomes and numbers (main reading; from clean run)
| Claim | Outcome | Numbers |
|---|---|---|
| baseline-bc-diffusivity-medians | partially_reproduced | measured (MD c, MD s, AD c, AD s, RD c, RD s) 0.851, 1.340, 1.089, 1.546, 0.755, 1.236; corrected p<0.001 all families; 0/6 values in tolerance in every deciding reading; without CSF 5/6 (0.824/1.063, 1.061/1.284, 0.724/0.970) |
| baseline-bc-fa-median | reproduced | 0.192, 0.141; p a 0.00003 |
| baseline-bc-mo-median | reproduced | 0.380, 0.212; p 0.00035, corrected 0.0070/0.0018/0.0169 (p<0.001 not met) |
| baseline-bc-diffusivity-peak-locations | reproduced, assumed (M5 c) | 0.707, 0.859, 0.909, 1.111, 0.606, 0.808; under c corrected p MD 0.00032/0.00009/0.00077, AD 0.00344/0.00057/0.00918, RD 0.00078/0.00016/0.00201; main: a partial (AD 0.073), b reproduced, c partial (AD 0.189, RD 0.070); M2 family c 0/3; one patient's (peak at 0) decides it |
| baseline-bc-fa-peak-location | reproduced | 0.152, 0.121; corrected 0.00032/0.00009/0.00077 |
| baseline-bc-fa-peak-height | reproduced | 0.143, 0.185 |
| baseline-bc-diffusivity-mo-peak-heights | partially_reproduced | MD 0.100, 0.048; AD 0.072, 0.041; RD 0.087, 0.045; MO 0.092, 0.070; all 4 tests hold (p<0.001), 2/8 values in tolerance; without CSF 5/8 |
| baseline-bc-mo-peak-location-same | reproduced | 0.917, 0.917; p 0.292, smallest corrected 0.10 (M2, family b); one control at 0; two patients away from 0.92 (0 and 0.83) |
| baseline-cerebrum-no-difference | reproduced | 0 of 15 significant in all families/readings; smallest corrected p 0.16 (variant), 0.174 main; 4 to 5 uncorrected <0.05; MD 0.829 vs 0.858 |
| fig3b-mo-negative-values | reproduced | 12 of 12 bins at both visits; sums 0.286 vs 0.352 baseline, 0.307 vs 0.370 follow-up |
| followup-same-pattern | reproduced | 14 of 14, all readings; all significant after correction (largest 0.008) |
| rate-bc-md-median | partially_reproduced, assumed (masks) | 0.0035, 0.0251; p 0.00007, corrected 0.00197/0.00098/0.00328; both values not in tolerance (M5 b/c: 1/2); without CSF values match (0.001, 0.011) but not significant (p 0.008, corrected 0.23/0.11/0.36) → not_reproduced; without sub-SCA206 p 0.00018; without controls 03,07,16 p 0.00027 |
| rate-other-metrics-no-difference | not_reproduced, assumed (masks) | AD 0.0028 vs 0.0270 (p 0.00082; 0.023/0.011/0.039), RD 0.0039 vs 0.0234 (p 0.00009; 0.0028/0.0013/0.0047); RD significant in every family and deciding reading; other 27 not; without CSF: a none, b AD only, c none |
| srm-bc-md-median | reproduced, assumed (M5 c) | c: 1.191 (change), 1.271 (rate); main 1.343/1.430 not; M1 b same as main; M2 1.346/1.433 not; M4 b 1.312 yes; M5 b 1.237/1.321 yes; without CSF 1.077/1.101 yes; leave-one-out main 1.22 to 1.55; without sub-SCA206 1.28. measured: 1.191 |
| rate-clinical-no-correlation | blocked, data_missing | no triplets, duration, IACRS, ICARS in dataset; paper/supplement hold none per patient; only summary values in text |
| srm-md-between-clinical-scales | blocked, data_missing | same |

### Findings to record
Data: (1) `data_missing`, major, no clinical data (`finding-no-clinical-data`); (2) `data_missing`, minor, sub-SCA206 ses-02 has 11 of 15 directions, undocumented (`finding-missing-directions`); (3) `other` about data, minor, intervals differ from paper: SCA2 3.40±0.56 (2.11 to 4.01) vs 3.6±0.7 (2.2 to 4.0), controls 3.29±1.07 (1.64 to 4.61) vs 3.3±1.0 (1.9 to 4.7) (`finding-intervals`); (4) `format_error`, minor, the 50 identical T1w.json sidecars are not valid UTF-8 (byte 0xb0) and archive answers HTTP 500; no dwi sidecars (`finding-sidecars`); (5) `other` about data, major, visits differ in diffusion images: CSF weighted signal over tissue 0.34/0.35 vs 0.42/0.43, zeros in CSF at visit 1 (2 to 3%), MD of CSF falls in 24 of 25 subjects (mean -0.177), ~1% region voxels with b0=0 at visit 1 only, TR header 9.15 to 9.70 s vs 9.37 to 9.50 s against 9.394 stated; seen in both groups, cause unknown (`finding-visits-differ`, also cell `visits`); (6) `other` about data, minor, bottom of cerebellum outside diffusion image at follow-up in controls 03 (0.949), 07 (0.886), 16 (0.964) (`finding-field-of-view`).
Paper: `methods_unavailable` questions to authors: masks/hand edits and how CSF was treated (masks not shared); whether zero/no-value voxels count in histogram and median (text vs Figure 3b); Holm family; SRM formula; RESTORE noise level and BET threshold; optional `paper_inconsistency`: abstract gives peak heights a unit of diffusivity (per year).

Deviations to cite: segmentation substitute (S1 Appendix edits), SimpleITK MI instead of FDT/FLIRT, brainextractor BET, NumPy RESTORE instead of CAMINO, noise level choice, hippocampus/amygdala/ventral DC with deep GM, exact test without ties else normal approximation, voxels with b0=0 have no tensor, year = 365.25 days, bins inferred per M5.

## 4. Errors and fixes
- `antspyx` build failed in dev; dropped (not used).
- OpenVINO convert via torch failed (no torch.jit.trace): built graph with opset13; 1 voxel of 4.9M differs from torch.
- Voxels with b0=0 returned negative MD: my helper error; fixed by setting them to NaN and excluding them in the "tensor" reading. No baseline/rate outcome changed; SRM under M5 b became within tolerance.
- Local dev script typos/KeyErrors fixed.
- A bwrap lock-file error hit one read once; retry worked.

## 5. Problem Solving / checks run
- RESTORE vs dipy on 1432 voxels: identical where no outliers (sigma 12, median difference ~1e-8 to 1e-6); sigma 5 small differences (MD 0.01). This was not in the notebook; the notebook has a synthetic check (pass: RESTORE error 0.016 vs linear 0.045 for MD with an outlier).
- 100 images, 100 distinct checksums; highest b0 correlation 0.835 (same subject); demographics match paper; volumes between visits r 0.96 to 0.996; 16 of 25 follow-ups nearest to own baseline.
- `entry.py check`: 0 errors (before attempt record exists). `entry.py lock`: ok.
- `entry.py all`: PASS, 2919 s (49 min; diffusion 16.8 min, segmentation 30.8 min), finished 04:47 UTC. Outputs differ from dev only in whitespace. Peak memory about 10 GB.
- Figures 1 and 2 viewed: fine.
- Nothing pre-existing was modified; only new files under `entries/mascalchi-2018/`, plus ignored `executed/`.

## 6. All user messages
1. The task message (summarised in section 1), with these constraints verbatim or near-verbatim:
 - "Follow docs/protocol.md exactly; it is the whole method."
 - "do not read docs/pilot-notes.md or other attempts" (only fouke-2025 allowed as format example).
 - "do not change a claim's statement, expected values or criterion."
 - "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."
 - "Do not verify your own work."
 - "Do not commit or push: the workflow commits your changes."
 - "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
 - "never choose a claim's method silently"; "Ask a reader only when you believe the claims file misreads the paper."
 - "Run every command in the foreground and wait for it to finish"; "Before a command that may take long, time it on a subset and estimate the whole".
 - "this run started at 02:31 UTC and is stopped at 07:31 UTC ... Check the clock with `date -u` between steps. At 06:46 UTC stop analysing and finish".
2. System/harness constraints that still apply: treat user/project info as private and never put it in outside requests; use they/them for people; sandbox boundaries, use `$TMPDIR`; keep the user updated; make slow commands finish sooner without skipping checks or reducing reliability (automated reminder, repeated).

## 7. Pending Tasks
1. Fix conclusion `baseline-bc-mo-peak-location-same` in `$TMPDIR/w/concl.py`: replace "One control has its peak at 0 and one patient at 0.83 or lower; all others are at 0.92" with one control at 0, and two patients at 0 and 0.83. Also remove bold in the notebook header that is not a "**Result:" opener (`**Paper.**`, `**Dataset.**`, `**Claims.**`, `**How this differs...**`, `**What the outcomes rest on.**`, `**The dataset.**` in header/summary), since the user allows only Result openers in bold. Re-check wording against numbers, then rebuild.
2. Write `attempts/mascalchi-2018-01.yaml`.
3. Re-run `python tools/entry.py all entries/mascalchi-2018` (about 50 min; any notebook edit forces it; must finish before 06:46 UTC, so start by about 05:45), confirm outputs.
4. `python tools/entry.py check entries/mascalchi-2018` with the record present, then `python tools/entry.py handover entries/mascalchi-2018`.
5. Final report.

Privacy item for the final report: all 100 NIfTI files have non-empty free-text header content, and the six files whose field I printed show what appear to be real people's names. I decided not to print or use it again, and to keep it out of the notebook, README and attempt record. The final report should tell the user that image headers in the pinned snapshot appear to hold personal names, that the finding is deliberately left out of the public record, that this run's transcript contains a few printed values (output of `neg.py`) and should be redacted before publishing, and that OpenNeuro and the data owner should be told privately. Do not repeat any name.

Protocol points to report so far: (1) header asks for `id` of each file read, impractical for 200+ files, so a cell prints image ids; (2) claims file fixes first reading as "main" while protocol says adopt best-supported when readings differ, so adopted M5 c and disclosed timing; (3) no guidance on substituting unrunnable software (FreeSurfer) versus `not_runnable`, and claims file calls it a deviation, so used SynthSeg as an assumption with variant; (4) "outside data" rule does not cover pretrained model weights, listed under inputs; (5) no guidance on privacy/PII findings, handled as above; (6) large ambiguity whether `assumed` applies to substituted software, marked only where the outcome depends on it; (7) seeds rule: no claim uses random draws; (8) `ls` of attempts etc. exposed only filenames.

## 8. Current Work
Clean run finished and passed at 04:47 UTC; I had just compared executed outputs to the conclusions and viewed the figures, finding only the MO peak sentence wrong (plus the header bold noted above).

## 9. Optional Next Step
Apply pending task 1, write the attempt record, then run the final `all`, `check` and `handover`. From the last messages: "One conclusion is slightly wrong: two patients, not one, have an MO peak away from 0.92. Before the one re-run that fix needs, I'm checking the executed numbers against every conclusion and looking at the figures." Check `date -u` first.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b34b5f1b-9d89-4403-9140-bd95ecf07993.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The record has a YAML problem at line 27. I'll look at it and check the figures I quoted for the visit differences.

**Agent calls Bash**

```bash
sed -n 15,40p attempts/mascalchi-2018-01.yaml; grep -n -iE -B3 -A25 "near_middle" $TMPDIR/w/exec.log | head -90; grep -n -iE "1372|1169|same interval" $TMPDIR/w/exec.log $TMPDIR/w/concl.py| head; grep -n "yaml.safe_load\|yaml.load\|Loader\|simple key" tools/*.py | head; ls attempts
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/exec.log | head -c 45000
```

```
accountable:
name: CatalystNeuro
agent:
harness: Claude Code
model: claude-opus-5-6
protocol: pilot-20
runner:
platform: GitHub Actions
url: https://github.com/encorescience/encore-registry/actions/runs/52885568211
inputs:
-
what: Weights of the segmentation network SynthSeg 2.0 robust (synthseg_robust_2.0.h5), used in place
of FreeSurfer 5.3. Software, not measurements.
source: FreeSurfer's file server (surfer.nmr.mgh.harvard.edu, repo/annex.git), the file that github.com/freesurfer/freesurfer
names in mri_synthseg/, SHA-256 7bc30bf5c3d204f20c4a6cb5a283aedbcab6af1de927cda783f59b67d19cb01c
-
what: The T1w.json sidecar, which the archive does not serve, read to show the finding on it. No claim
uses it.
source: https://github.com/OpenNeuroDatasets/ds001378 at tag 00003
outcomes:
[... 892 more lines not kept]
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b34b5f1b-9d89-4403-9140-bd95ecf07993/tool-results/b1whdrldc.txt

Preview (first 2KB):
##### []
 257 files; 9 patients, 16 controls, 50 sessions
columns of participants.tsv: ['participant_id', 'group', 'age_exam_ses01', 'gender', 'days_interval_between_ses01_and_ses02']


##### []
 MD5 of each image in the snapshot (the archive's id)
                                                   T1w                               dwi
sub-SCA201    ses-01  4368391a496a1b4d6e46dc88d1fd382b  903c378e12dbb80097b0acf139780d22
              ses-02  0dc04e99d9d66b7f7d815a024541c6c9  8c487dd942c1390ca36c5121fbded379
sub-SCA202    ses-01  a23a826490939ca7fd0621aee05b70b7  d7e0e428eb33007e5680b8a213cbd6ef
              ses-02  34604c1c7ceda66bd36883b466df44dd  1cc3952eca4ec66eb4e73d127b519abc
sub-SCA203    ses-01  077fbe9f161f2f8e40a371bad32dd9cf  6fdc00af5d2e2b89f1a051cb5c0bccb9
              ses-02  4ed6aff741c5a324539c3ffe29605f35  c8b68c11d4f46d615ca2ef5558923b65
sub-SCA204    ses-01  ccdf35c41600288faa83638872efba31  605cdcf7da0f38433b8a618df5d853a4
              ses-02  3887927c6915e29300dab7c2175a9b9c  86e5b7c41945a980e0df47b6a4141013
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/increase_indent(flow,True)/increase_indent(flow,False)/' $TMPDIR/w/att.py; export REPO=$PWD; python $TMPDIR/w/att.py; python tools/entry.py check entries/mascalchi-2018 | tail -20; grep -nE ": .*: " attempts/mascalchi-2018-01.yaml | head; date -u; grep -nE '^#{3,}' $TMPDIR/w/exec.log; sed -n '/finding-visits/,/finding-field/p' $TMPDIR/w/exec.log
```

**Agent calls Bash**

```bash
sed -n '/claim:baseline-bc-diffusivity-medians/,$p' $TMPDIR/w/exec.log | cut -c1-210 | head -c 28000
```

```
0 error(s)
367:    statement: 'The clinical data of the patients are not in the dataset: number of triplets, disease
Thu Dec 31 04:51:12 UTC 2026
2:##### []
7:##### []
63:##### ['compute']
69:##### ['sanity']
93:##### ['sanity']
112:##### ['visits']
126:##### []
133:##### []
135:##### ['finding-no-clinical-data']
140:##### ['finding-missing-directions']
146:##### ['finding-intervals']
155:##### ['finding-sidecars']
162:##### ['finding-visits-differ']
176:##### ['finding-field-of-view']
185:##### ['all-tests']
250:##### ['claim:baseline-bc-diffusivity-medians']
273:##### ['claim:baseline-bc-fa-median']
[... 27 more lines not kept]
```

```
##### ['claim:baseline-bc-diffusivity-medians']
 main reading
              controls paper_controls     SCA2     paper_SCA2    p        a        b        c
index metric                                                                                 
MD    median   0.85130   0.8 +/- 0.03  1.34026  1.11 +/- 0.12  0.0  0.00003  0.00001  0.00006
AD    median   1.08877   1.0 +/- 0.05  1.54566   1.3 +/- 0.12  0.0  0.00005  0.00002  0.00011
RD    median   0.75494   0.7 +/- 0.03  1.23613  1.03 +/- 0.11  0.0  0.00003  0.00001  0.00006

                                                               a                                 b                                 c values within  medians, controls      medians, SCA2
reading                                                                                                                                                                                 
main                            partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)           0/6  0.851 1.089 0.755  1.340 1.546 1.236
M1 b, cerebrum without deep GM  partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)           0/6  0.851 1.089 0.755  1.340 1.546 1.236
M2, noise level from air        partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)           0/6  0.850 1.096 0.753  1.339 1.554 1.235
M4 b, trilinear masks           partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)           0/6  0.851 1.088 0.755  1.342 1.547 1.238
M5 b, voxels with a tensor      partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)           0/6  0.863 1.104 0.768  1.351 1.557 1.247
M5 c, MD AD RD above zero       partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)  partially_reproduced (3/3 tests)           0/6  0.867 1.106 0.773  1.352
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,re,glob
n=json.load(open("entries/mascalchi-2018/reproduce_mascalchi_2018.ipynb"))
x=json.load(open(glob.glob("executed/mascalchi-2018/*.ipynb")[0]))
src=lambda c:"".join(c["source"])
code=lambda b:[src(c) for c in b["cells"] if c["cell_type"]=="code"]
print("code identical:",code(n)==code(x))
for c in n["cells"]:
    if c["cell_type"]=="markdown":
        for b in re.findall(r"\*\*.+?\*\*",src(c),re.S): print(repr(b[:90]))
o=[src(c) for c in x["cells"] if c["cell_type"]=="markdown"]; m=[src(c) for c in n["cells"] if c["cell_type"]=="markdown"]
print("markdown cells changed:",sum(a!=b for a,b in zip(o,m)),len(o),len(m))
E
grep -n '\*\*' entries/mascalchi-2018/README.md
grep -nE "two patients|one patient|One patient|0\.83" entries/mascalchi-2018/README.md; git status --short; date -u
```

```
code identical: True
'**Paper.**'
'**Dataset.**'
'**Claims.**'
"**How this differs from the paper's method.**"
'**Result: partially reproduced.**'
'**Result: reproduced.**'
'**Result: reproduced.**'
'**Result: reproduced, resting on an assumption.**'
'**Result: reproduced.**'
'**Result: reproduced.**'
'**Result: partially reproduced.**'
'**Result: reproduced.**'
'**Result: reproduced.**'
'**Result: reproduced.**'
'**Result: reproduced.**'
'**Result: partially reproduced, resting on an assumption.**'
'**Result: not reproduced, resting on an assumption.**'
'**Result: reproduced, resting on an assumption.**'
'**What the outcomes rest on.**'
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  export REPO=$PWD
python - <<'E'
import os,re
w=os.environ["TMPDIR"]+"/w/"
for f in("concl.py","build.py"):
    s=open(w+f).read()
    t=re.sub(r"\*\*(Paper\.|Dataset\.|Claims\.|How this differs from the paper's method\.|What the outcomes rest on\.|The dataset\.)\*\*",r"\1",s)
    print(f,s!=t); open(w+f,"w").write(t)
E
python $TMPDIR/w/concl.py && python $TMPDIR/w/build.py entries/mascalchi-2018/reproduce_mascalchi_2018.ipynb
grep -oE '\*\*[^*]+\*\*' entries/mascalchi-2018/*.ipynb | grep -v Result
python tools/entry.py check entries/mascalchi-2018 | tail -5
head -c 2500 <(python -c "
import json;n=json.load(open('entries/mascalchi-2018/reproduce_mascalchi_2018.ipynb'));print(''.join(n['cells'][0]['source']))")
date -u
( time python tools/entry.py all entries/mascalchi-2018 ) > $TMPDIR/w/all2.log 2>&1; echo exit $?; tail -25 $TMPDIR/w/all2.log; date -u
```

```
concl.py True
build.py False
0 error(s)
# Histograms of diffusion tensor indices in SCA2: Mascalchi et al. (2018) from OpenNeuro ds001378

Paper. Mascalchi M et al. (2018), "Histogram analysis of DTI-derived indices reveals pontocerebellar degeneration and
its progression in SCA2", PLOS ONE, [doi:10.1371/journal.pone.0200258](https://doi.org/10.1371/journal.pone.0200258).

Dataset. [OPENNEURO:ds001378](https://openneuro.org/datasets/ds001378), snapshot 00003, doi:10.18112/openneuro.ds001378.v00003.
The paper cites no version. 00003 is the only snapshot the archive lists, so it is the most recent one. Files are read from
the addresses pinned to it, into memory. The cell after the setup prints the archive's checksum (`id`) of every image read.

Claims. `claims/mascalchi-2018.yaml`, written from the full text served by PubMed Central (PMC6042729) and the supplement
S1 Appendix. M1 to M7 below are the shared methods in its opening comment.

| Claim | Here |
|---|---|
| `baseline-bc-diffusivity-medians` | tested |
| `baseline-bc-fa-median` | tested |
| `baseline-bc-mo-median` | tested |
[... 33 more lines not kept]
```

**Agent**

The clean run passed in 2,923 s. Next I'll compare its outputs with the previous run, then run the final check and build the handover.

**Agent calls Bash**

```bash
cd 
python $TMPDIR/w/dump.py > $TMPDIR/w/exec2.log 2>&1; wc -l $TMPDIR/w/exec.log $TMPDIR/w/exec2.log
diff -wB $TMPDIR/w/exec.log $TMPDIR/w/exec2.log | head -30
python tools/entry.py check entries/mascalchi-2018; python tools/entry.py handover entries/mascalchi-2018; echo exit $?
ls -la executed/mascalchi-2018 | head -30; git status --short | grep -v '^?? \.'; git diff --stat; date -u
```

**Agent calls Bash**

```bash
cd  sed -n 1,40p $TMPDIR/w/dump.py; grep -n -A25 "def handover" tools/entry.py | head -60; ls -la scripts; cat executed/mascalchi-2018/result.json | head -c 1500
```

```
592 /tmp/claude-1001/w/exec.log
    5 /tmp/claude-1001/w/exec2.log
  597 total
1,592c1,5
< 
< ##### []
<  257 files; 9 patients, 16 controls, 50 sessions
< columns of participants.tsv: ['participant_id', 'group', 'age_exam_ses01', 'gender', 'days_interval_between_ses01_and_ses02']
< 
< 
< ##### []
<  MD5 of each image in the snapshot (the archive's id)
<                                                    T1w                               dwi
< sub-SCA201    ses-01  4368391a496a1b4d6e46dc88d1fd382b  903c378e12dbb80097b0acf139780d22
<               ses-02  0dc04e99d9d66b7f7d815a024541c6c9  8c487dd942c1390ca36c5121fbded379
< sub-SCA202    ses-01  a23a826490939ca7fd0621aee05b70b7  d7e0e428eb33007e5680b8a213cbd6ef
<               ses-02  34604c1c7ceda66bd36883b466df44dd  1cc3952eca4ec66eb4e73d127b519abc
< sub-SCA203    ses-01  077fbe9f161f2f8e40a371bad32dd9cf  6fdc00af5d2e2b89f1a051cb5c0bccb9
<               ses-02  4ed6aff741c5a324539c3ffe29605f35  c8b68c11d4f46d615ca2ef5558923b65
< sub-SCA204    ses-01  ccdf35c41600288faa83638872efba31  605cdcf7da0f38433b8a618df5d853a4
[... 28 more lines not kept]
```

```
import nbformat,sys,base64,os
nb=nbformat.read(sys.argv[1],4); n=0
for c in nb.cells:
    if c.cell_type!="code": continue
    print("\n#####",c.metadata.get("tags",[]))
    for o in c.outputs:
        if o.output_type=="stream": print(o.name if o.name!="stdout" else "",o.text)
        elif "image/png" in o.get("data",{}): n+=1; open(f"{os.environ['TMPDIR']}/w/fig{n}.png","wb").write(base64.b64decode(o.data["image/png"]))
        elif o.output_type=="error": print("ERR",o.evalue)
705:def handover(entry_dir: Path, output_dir: Path) -> int:
706-    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
707-    target = output_dir / "handover"
708-    target.mkdir(parents=True, exist_ok=True)
709-    for notebook in entry["notebooks"]:
710-        executed = output_dir / notebook["path"]
711-        if not executed.is_file():
712-            print(f"error: no executed copy of {notebook['path']} in {output_dir}; run the entry first",
713-                  file=sys.stderr)
714-            return 1
715-        nb = strip_conclusions(nbformat.read(executed, as_version=4))
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python $TMPDIR/w/dump.py executed/mascalchi-2018/reproduce_mascalchi_2018.ipynb > $TMPDIR/w/exec2.log; wc -l $TMPDIR/w/exec.log $TMPDIR/w/exec2.log
diff -wB $TMPDIR/w/exec.log $TMPDIR/w/exec2.log | head -40
ls -la executed/mascalchi-2018/handover; grep -c "Result: " executed/mascalchi-2018/handover/*.ipynb
grep -liE "descrip|aux_file|db_name|intent_name" entries/mascalchi-2018/* attempts/mascalchi-2018-01.yaml executed/mascalchi-2018/reproduce_mascalchi_2018.ipynb
grep -niE "descrip|db_name|aux_file" entries/mascalchi-2018/{sca2.py,README.md} attempts/mascalchi-2018-01.yaml
cat entries/mascalchi-2018/README.md; ls -la entries/mascalchi-2018; git diff --stat HEAD; date -u
```

```
592 /tmp/claude-1001/w/exec.log
  592 /tmp/claude-1001/w/exec2.log
 1184 total
64c64
<  diffusion maps of 50 sessions: 16.8 min
---
>  diffusion maps of 50 sessions: 17.0 min
66c66
<  segmentation: 30.8 min
---
>  segmentation: 31.0 min
487d486
< M2, noise level from air         14 of 14 in the expected direction: reproduced
488a488
>  M2, noise level from air         14 of 14 in the expected direction: reproduced
492d491
< M5 c, MD AD RD above zero        14 of 14 in the expected direction: reproduced
493a493
>  M5 c, MD AD RD above zero        14 of 14 in the expected direction: reproduced
total 756
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
grep -noiE ".{40}(descrip|db_name|aux_file|intent_name).{40}" executed/mascalchi-2018/reproduce_mascalchi_2018.ipynb entries/mascalchi-2018/entry.yaml | cut -c1-220
ls entries/mascalchi-2018/__pycache__; rm -r entries/mascalchi-2018/__pycache__
python tools/entry.py check entries/mascalchi-2018; git status --short | grep mascalchi
```

```
sca2.cpython-313.pyc
0 error(s)
?? attempts/mascalchi-2018-01.yaml
?? entries/mascalchi-2018/
```

**Agent**

The reproduction attempt for `mascalchi-2018` is finished: 9 claims reproduced, 3 partially reproduced, 1 not reproduced, and 2 blocked by missing clinical data. The final clean run passed, `entry.py check` gives 0 errors, and the handover is built. I have not verified my own work, and nothing is committed.

**Please deal with this before publishing:** image headers in the public snapshot appear to hold people's names. All 100 images have non-empty free-text header fields, and the six I printed look like real names.
- I left this out of the notebook, README and attempt record, because publishing it would point people to the names.
- This run's transcript contains those printed values, so redact it before sharing.
- OpenNeuro and the data owner should be told privately.

## 1. Outcomes

"Main" is the claims file's first reading of the methods. "Corrected" means after Holm-Bonferroni correction. Medians are given as controls / SCA2. "Brainstem-cerebellum" is shortened to BC.

| Claim | Outcome | Main numbers |
|---|---|---|
| `baseline-bc-diffusivity-medians` | partially reproduced | MD 0.851 / 1.340, AD 1.089 / 1.546, RD 0.755 / 1.236. All tests hold, 0 of 6 values in tolerance |
| `baseline-bc-fa-median` | reproduced | 0.192 / 0.141 |
| `baseline-bc-mo-median` | reproduced | 0.380 / 0.212. Corrected p 0.002 to 0.017, not the paper's < 0.001 |
| `baseline-bc-diffusivity-peak-locations` | reproduced, on an assumption | MD 0.707 / 0.859, AD 0.909 / 1.111, RD 0.606 / 0.808 |
| `baseline-bc-fa-peak-location` | reproduced | 0.152 / 0.121 |
| `baseline-bc-fa-peak-height` | reproduced | 0.143 / 0.185 |
| `baseline-bc-diffusivity-mo-peak-heights` | partially reproduced | All 4 tests hold, 2 of 8 values in tolerance |
| `baseline-bc-mo-peak-location-same` | reproduced | 0.917 / 0.917 |
| `baseline-cerebrum-no-difference` | reproduced | 0 of 15 metrics significant |
| `fig3b-mo-negative-values` | reproduced | SCA2 higher in 12 of 12 bins, at both visits |
| `followup-same-pattern` | reproduced | 14 of 14 metrics |
| `rate-bc-md-median` | partially reproduced, on an assumption | 0.0035 / 0.0251 per year. The test holds, but the values are out of tolerance |
| `rate-other-metrics-no-difference` | not reproduced, on an assumption | BC medians of AD and RD also rise faster in SCA2 |
| `srm-bc-md-median` | reproduced, on an assumption | 1.19 (main reading 1.34, out of tolerance) |
| `rate-clinical-no-correlation` | blocked | Clinical data missing |
| `srm-md-between-clinical-scales` | blocked | Clinical data missing |

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Clinical data (major):** triplet number, disease duration, IACRS and ICARS are absent.
- **Visits not equivalent (major):** the diffusion images differ between visits in both groups. More weighted signal is cut to zero at visit 1, and the MD of CSF is higher at visit 1 in 24 of 25 subjects. The cause is not documented.
- **Missing directions (minor):** sub-SCA206 has 11 of 15 diffusion directions at follow-up.
- **Intervals (minor):** the days between visits do not give the paper's summary (patients 3.40 ± 0.56 years, against 3.6 ± 0.7).
- **Sidecars (minor):** the 50 T1 JSON files are not valid UTF-8, and the archive returns an error for them.
- **Coverage (minor):** 4% to 11% of the brainstem and cerebellum lies outside the follow-up image in three controls.

**Assumptions**
- **Masks:** unedited SynthSeg labels stand in for the paper's hand-edited FreeSurfer labels, and this decides the longitudinal results. With CSF-like voxels removed, both MD rates match the paper, but the MD test is no longer significant after correction. That would make `rate-bc-md-median` not reproduced.
- **Voxels with no value:** I left these out of the MD, AD and RD histograms because Figure 3b shows MD and RD empty at 0. **I made this choice after seeing the results of every reading.** Under the main reading, the peak locations would be partially reproduced in two of the three correction families, and the SRM not reproduced.

**Questions for the paper's authors**
1. Can the edited masks be shared, or the rule used for CSF between the cerebellar folia?
2. Were voxels with no diffusion value counted in the histograms and medians?
3. Over which comparisons was the Holm-Bonferroni correction made?
4. What noise level was RESTORE given?
5. Was the SRM computed from the change or the yearly rate, and with what formula?

The record also notes that the abstract gives peak heights a diffusivity unit. I asked a reader no questions.

## 3. Protocol points

1. **File ids in the header:** the protocol asks for the `id` of every file read, which is impractical for over 200 files. A notebook cell prints the ids of the 100 images instead.
2. **Which reading decides:** the claims file calls the first reading "main", but the protocol says to adopt the best supported one when readings differ. I followed the protocol and disclosed the timing.
3. **Software that cannot be run:** it is unclear when to substitute and when to mark a claim not runnable. I substituted SynthSeg and ran a variant without CSF.
4. **Pretrained weights:** the outside-data rule does not mention them. I listed them under `inputs` with their checksum.
5. **Personal data in a dataset:** there is no guidance. I kept it out of the public record and reported it here.
6. **Scope of `assumed`:** it is unclear whether it covers substituted software. I marked only the claims whose outcome depends on it.
7. **Seeds:** the rule has no effect here, because no claim uses random draws.
8. **Not reading other attempts:** listing the folder shows their filenames. I opened none except the permitted example.

## 4. Runtime and failures

- **Runtime:** the final clean run took 2,923 s (49 minutes) on 4 CPUs, with about 10 GB of memory at peak. Two clean runs gave the same results. The second was needed only to correct wording.
- **`antspyx`:** it would not build, so I dropped it.
- **SynthSeg conversion:** the automatic conversion to OpenVINO failed, so I built the network by hand. In a test, 1 voxel in 4.9 million differed from the PyTorch version.
- **My own errors, both fixed:** voxels with zero b0 signal first returned negative MD, and the first draft of the attempt record was invalid YAML.

The new files are `attempts/mascalchi-2018-01.yaml` and the folder `entries/mascalchi-2018/`. The handover is in `executed/mascalchi-2018/handover`, which git ignores.

## End of run

83 turns, 184 minutes, $7.65 at API prices, result: success.
