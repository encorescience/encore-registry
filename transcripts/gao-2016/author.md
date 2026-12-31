# gao-2016 · author · run 52824820678

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts docs tools
```

```
<persisted-output>
Output too large (90KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89ea0475-d124-45eb-ad6c-6d69b44e2e7c/tool-results/b8ef96hjl.txt

Preview (first 2KB):
Wed Dec 30 19:59:00 UTC 2026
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
cat README.md docs/design.md docs/archives/openneuro.md; cat claims/gao-2016.yaml
```

```
<persisted-output>
Output too large (74.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89ea0475-d124-45eb-ad6c-6d69b44e2e7c/tool-results/bdwiidg8k.txt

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

**Agent calls Read**

```json
{
 "file_path": "claims/gao-2016.yaml",
 "allow_large": true
}
```

```
1	# Claims for Gao et al. (2016), "My Body Looks Like That Girl's: Body Mass Index Modulates Brain
2	# Activity during Body Image Self-Reflection among Young Women", PLOS ONE, tested on
3	# OPENNEURO:ds000213.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-30, protocol as stated in docs/protocol.md.
7	#
8	# Text read: the article as served by PubMed Central (PMC5072594, open access JATS, flattened),
9	# main text with Methods, and its three supplements (S1 File, the path analysis; S1 Table and S2
10	# Table, the activated areas of each group). No PDF was at hand, so the figures were not seen, only
11	# their legends; no claim rests on a value that only a figure shows. The paper links no analysis
12	# code and has none in its supplement, so every method below is from the text. The dataset's data
13	# and files were not looked at, only its title.
14	#
15	# Data the paper used: 31 women students at Southwest University, China, 26 analysed after five
16	# were excluded for head movement over 1 mm; 13 overweight (O-W, BMI 22.00 to 27.99) and 13 average
17	# weight (A-W, BMI 18.00 to 21.99). Measures: age, height and weight (BMI), body dissatisfaction
18	# (NPS-F, 11 items, mean score 0 to 4), eating behaviour (DEBQ restrained, emotional and external),
19	# appearance comparison (PACS), trait anxiety (STAI-T), and ratings of the similarity of the
20	# participant's body to the pictured bodies (no result is reported for these). One fMRI run of 280
[... 763 more lines not kept]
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

**Agent calls Bash**

```bash
ls . paper entries entries/fouke-2025 claims attempts docs tools; wc -c paper/* docs/design.md README.md claims/* | tail -40; nproc; free -g; df -h . | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper entries/fouke-2025; ls papers docs tools; ls papers/author-notes papers/datasets | grep -i gao; cat papers/datasets/gao-2016.yaml; nproc; free -g; which uv python; python --version; wc -c docs/design.md; ls targets
```

```
entries/fouke-2025:
total 152
drwxr-xr-x   2 runner runner  4096 Dec 30 19:36 .
drwxr-xr-x 748 runner runner 28672 Dec 30 19:36 ..
-rw-r--r--   1 runner runner  2144 Dec 30 19:36 README.md
-rw-r--r--   1 runner runner   907 Dec 30 19:36 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 30 19:36 omr.py
-rw-r--r--   1 runner runner 79403 Dec 30 19:36 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 30 19:36 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 30 19:36 requirements.lock.txt

paper:
total 124
drwxr-xr-x  2 runner runner  4096 Dec 30 19:58 .
drwxr-xr-x 20 runner runner  4096 Dec 30 19:59 ..
-rw-r--r--  1 runner runner 17180 Dec 30 19:58 10.1371-journal.pone.0164450.supp-pone.0164450.s001.docx
-rw-r--r--  1 runner runner 25219 Dec 30 19:58 10.1371-journal.pone.0164450.supp-pone.0164450.s002.docx
-rw-r--r--  1 runner runner 25419 Dec 30 19:58 10.1371-journal.pone.0164450.supp-pone.0164450.s003.docx
-rw-r--r--  1 runner runner 38483 Dec 30 19:58 10.1371-journal.pone.0164450.txt
docs:
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -c 24000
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
[... 428 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds000213", tag: "00002") { tag created description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds000213"){snapshots{tag created}} }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
d=json.load(urllib.request.urlopen(r))
print(d.get("errors")); json.dump(d,open(__import__("os").environ["TMPDIR"]+"/files.json","w"))
s=d["data"]["snapshot"]; print(s["tag"],s["created"],s["description"],d["data"]["dataset"])
for f in s["files"]:
    if not f["directory"]: print(f["size"],f["filename"],f["urls"][:1] if "sub" not in f["filename"] or "sub-01" in f["filename"] else "")
E
python3 $TMPDIR/ls.py
```

```
None
00002 2018-07-18T02:23:59.000Z {'Name': 'Neural mechanism underlying appearance social comparison', 'ReferencesAndLinks': ['https://www.ncbi.nlm.nih.gov/pubmed/27764116'], 'HowToAcknowledge': 'This data was obtained from the OpenfMRI database. Its accession number is ds000213'} {'snapshots': [{'tag': '00001', 'created': '2018-07-18T02:22:06.000Z'}, {'tag': '00002', 'created': '2018-07-18T02:23:59.000Z'}]}
285 CHANGES ['https://openneuro.org/crn/datasets/ds000213/objects/7926bc004311bf24ce76f6fdcf9bcf29f3e18f76?filename=CHANGES']
11315 README ['https://openneuro.org/crn/datasets/ds000213/objects/a49de305e78c20f1c639d91e865aba3e4bc4d827?filename=README']
945 dataset_description.json ['https://openneuro.org/crn/datasets/ds000213/objects/9057505a01fda9915dbe377a6154c35ccee158fa?filename=dataset_description.json']
284 .gitattributes ['https://openneuro.org/crn/datasets/ds000213/objects/9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0?filename=.gitattributes']
141 T1w.json ['https://openneuro.org/crn/datasets/ds000213/objects/c1edcdbb4ca2289fae69d019f3ae126943ebcd2d?filename=T1w.json']
731 participants.tsv ['https://openneuro.org/crn/datasets/ds000213/objects/f2e12e2e00bfc5b8ae4994ac3c689561cb939a52?filename=participants.tsv']
480 task-socialcomparison_bold.json ['https://openneuro.org/crn/datasets/ds000213/objects/ee9874a7dacb74b9985904545f20498054ab0e1c?filename=task-socialcomparison_bold.json']
664 task-socialcomparison_events.tsv ['https://openneuro.org/crn/datasets/ds000213/objects/07b629a94552a4b93829950c21b18a548cebac4e?filename=task-socialcomparison_events.tsv']
59272810 sub-28/func/sub-28_task-socialcomparison_bold.nii.gz 
13688572 sub-28/anat/sub-28_T1w.nii.gz 
58387224 sub-27/func/sub-27_task-socialcomparison_bold.nii.gz 
12619713 sub-27/anat/sub-27_T1w.nii.gz 
58894907 sub-26/func/sub-26_task-socialcomparison_bold.nii.gz 
13224618 sub-26/anat/sub-26_T1w.nii.gz 
59349504 sub-25/func/sub-25_task-socialcomparison_bold.nii.gz 
13199135 sub-25/anat/sub-25_T1w.nii.gz 

[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/small.py <<'E'
import json,urllib.request,os
d=json.load(open(os.environ["TMPDIR"]+"/files.json"))
F={f["filename"]:f for f in d["data"]["snapshot"]["files"] if not f["directory"]}
for n in ["CHANGES","README","dataset_description.json","T1w.json","participants.tsv","task-socialcomparison_bold.json","task-socialcomparison_events.tsv"]:
    print("=====",n,F[n]["id"]); print(urllib.request.urlopen(urllib.request.Request(F[n]["urls"][0],headers={"User-Agent":"Mozilla/5.0"})).read().decode())
print(urllib.request.urlopen(F["derivatives/mriqc/bold.csv"]["urls"][0]).read().decode()[:3000])
E
python3 -I $TMPDIR/small.py; cat docs/design.md | head -150
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

```
===== CHANGES 7926bc004311bf24ce76f6fdcf9bcf29f3e18f76
2.0.0	2018-04-09

	- Renamed dataset name to same as OpenfMRI

1.0.0	2018-04-09

	- Initial publish

Revision history for OpenfMRI dataset ds000213
1.0.2 2017-09-20

 - Added mriqc result
 - corrected funding field in dataset_description to string

1.0.0 2017-02-02

 - Inital release

===== README a49de305e78c20f1c639d91e865aba3e4bc4d827
[... 336 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > dx.py <<'E'
import zipfile,re,sys
from xml.etree import ElementTree as ET
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
for p in sys.argv[1:]:
    print("=====",p)
    r=ET.fromstring(zipfile.ZipFile(p).read("word/document.xml"))
    b=r[0]
    for e in b:
        if e.tag==W+'tbl':
            for tr in e.iter(W+'tr'):
                print(" | ".join("".join(t.text or "" for t in tc.iter(W+'t')) for tc in tr.iter(W+'tc')))
        else: print("".join(t.text or "" for t in e.iter(W+'t')))
E
python3 -I dx.py $OLDPWD/paper/*.docx
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89ea0475-d124-45eb-ad6c-6d69b44e2e7c/tool-results/b8473rwu3.txt; grep -n "" $F | cut -c1-90 | head -80; awk '/Materials and Methods/{p=1} /^Discussion/{p=0} p' $F | head -c 26000
```

```
1:DOI: 10.1371/journal.pone.0164450
2:Version: as served by PubMed Central
3:Source: PubMed Central (PMC5072594, JATS)
4:Stored: 2026-12-28
5:Extracted: JATS XML flattened
6:------------------------------------------------------------------------
7:My Body Looks Like That Girl’s: Body Mass Index Modulates Brain Activity during Body Ima
8:
9:Body image distress or body dissatisfaction is one of the most common consequences of ob
10:
11:## Introduction
12:
13:Obesity is becoming a worldwide problem as it is a complex condition with serious socia
14:
15:Modern western culture emphasizes extreme and unrealistic thinness, denigrates excess w
16:
17:Another important aspect underlying appearance-based social comparison is self-reflecti
18:
19:A third factor that may modulate neural response of body image processing is body dissa
20:
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/dev && cd $TMPDIR/dev && time uv venv -q -p 3.13 v && time uv pip install -q -p v numpy scipy pandas matplotlib nibabel nilearn SimpleITK antspyx requests statsmodels ipykernel nbformat 2>&1 | tail -5; v/bin/python -c "
import ants,SimpleITK,nilearn;print(ants.__version__,SimpleITK.__version__,nilearn.__version__)
from nilearn.datasets import load_mni152_template as t; i=t(resolution=2);print(i.shape,i.affine)"
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -330; python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:7]: print('-----',c['cell_type'],c.get('metadata'),c.get('id'));print(''.join(c['source'])[:2500])
print('.....')
for c in n['cells'][-2:]: print('-----',c['cell_type'],c.get('metadata'));print(''.join(c['source'])[:2500])
E
```

```
Exit code 1
Wed Dec 30 20:00:04 UTC 2026

real	0m0.043s
user	0m0.033s
sys	0m0.010s


         *** CMake configuration failed

hint: Build failures usually indicate a problem with the package or the build environment

real	1m4.540s
user	0m50.489s
sys	0m12.463s
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import ants,SimpleITK,nilearn;print(ants.__version__,SimpleITK.__version__,nilearn.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'ants'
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
[... 504 more lines not kept]
```

**Agent**

The slow step was one package compiling from source. I'll install only prebuilt wheels from now on, and test the options in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR/dev && (time uv pip install -q --only-binary :all: -p v numpy scipy pandas matplotlib nibabel nilearn SimpleITK dipy statsmodels) 2>&1 | tail -8; v/bin/python -c "
import SimpleITK,nilearn,dipy;print(SimpleITK.__version__,nilearn.__version__,dipy.__version__)
from nilearn.datasets import load_mni152_template as t; i=t(resolution=2);print(i.shape,i.affine)"; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv pip install --dry-run --only-binary :all: -p dev/v antspyx 2>&1 | tail -8
```

```
real	0m2.787s
user	0m0.312s
sys	0m1.214s
2.6.0 0.14.1 1.12.1
(99, 117, 95) [[   2.    0.    0.  -98.]
 [   0.    2.    0. -134.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]]
Wed Dec 30 20:01:20 UTC 2026
Shell cwd was reset to
```

```
Would install 5 packages
 + antspyx==0.6.3
 - numpy==2.6.0
 + numpy==2.3.5
 + pyyaml==6.0.5
 - scipy==1.18.1
 + scipy==1.15.3
 + webcolors==26.12.1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/gao-2016 && cat > entries/gao-2016/bodyimage.py <<'E'
"""Loading, preprocessing and measures for OPENNEURO:ds000213 (Gao et al. 2016), snapshot 00002.

Images are streamed into memory from the snapshot's pinned addresses; nothing is written to disk.

Where each parameter comes from:
- The claims file (criteria of `wholebrain-perceptive-both-groups` and `roi-acc-group-effect`, which cite the
  paper's "Imaging data analysis"): the order realignment, co-registration to the participant's anatomical image,
  normalisation, 3 x 3 x 3 mm voxels, 6 mm FWHM smoothing; one predictor per condition, 14 s blocks convolved with a
  canonical response; the two processing readings (a) no added step and (b) high-pass filter and six motion
  parameters; random-effects group maps, two-sided, FDR 0.05, clusters of at least 10 voxels; the ROI centres,
  the readings of "10 mm" as radius or diameter; percent signal change, z-scores as a variant.
- Standard choices (stated as such in the attempt record, as the paper does not give them): the realignment cost
  (least squares, volumes smoothed by 5 mm), mutual information for the co-registration, affine plus symmetric
  diffeomorphic normalisation to the ICBM152 2009a template that ships inside nilearn (an affine-only
  normalisation, closer to BrainVoyager's piecewise linear Talairach transform, is a variant), a 128 s cosine
  high-pass filter, the difference of two gamma functions with peaks near 5 and 15 s as canonical response, the
  Benjamini-Hochberg FDR over the brain mask, and clusters joined by faces.
- Coordinates: the paper's Talairach coordinates are converted to MNI space with the inverse of the pooled
  icbm2tal transform of Lancaster et al. (2007), Hum Brain Mapp 28:1194.
Every step is deterministic: the registrations use every voxel, not a random sample.
"""
import gzip
import json
import urllib.request

import nibabel as nib
import numpy as np
import pandas as pd
import SimpleITK as sitk
from nilearn.datasets import load_mni152_brain_mask, load_mni152_template
from scipy import ndimage, stats

DATASET, SNAPSHOT = "ds000213", "00002"
TR = 2.0
TASK = "task-socialcomparison"
CONDITIONS = ["fat", "thin", "control"]
LABELS = {"fat_image": "fat", "thin_image": "thin", "scramble_image": "control"}
FWHM = 6.0
RAS2LPS = np.diag([-1.0, -1.0, 1.0, 1.0])

# Talairach centres (Methods, Imaging data analysis), right side; the left has the opposite x.
ROI_CENTRES = {"MPFC": (6, 48, 18), "IPL": (51, -30, 40), "EBA": (45, -65, 2), "FBA": (40, -43, -17),
               "DLPFC": (48, 7, 36), "ACC": (11, 23, 23), "AMYG": (29, -7, -20), "INS": (29, 19, 7)}
ROIS = {f"{side}_{name}": np.array([sign * c[0], c[1], c[2]], float)
        for name, c in ROI_CENTRES.items() for side, sign in (("L", -1), ("R", 1))}
# Lancaster et al. (2007), pooled ("other") MNI to Talairach transform.
ICBM_TO_TAL = np.array([[0.9357, 0.0029, -0.0072, -1.0423], [-0.0065, 0.9396, -0.0726, -1.3940],
                        [0.0103, 0.0752, 0.8967, 3.6475], [0, 0, 0, 1]])


def tal_to_mni(xyz):
    return apply_affine(np.linalg.inv(ICBM_TO_TAL), np.atleast_2d(np.asarray(xyz, float)))


def apply_affine(A, pts):
    return pts @ A[:3, :3].T + A[:3, 3]


# --- reading ---------------------------------------------------------------------------------------------------

def list_files():
    """filename -> {size, id, url} for every file of the pinned snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, SNAPSHOT))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    for attempt in range(4):
        try:
            files = json.load(urllib.request.urlopen(request, timeout=60))["data"]["snapshot"]["files"]
            break
        except OSError:
            if attempt == 3:
                raise
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in files if not f["directory"]}


def read_bytes(url):
    for attempt in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                          timeout=180).read()
        except OSError:
            if attempt == 3:
                raise


def read_table(files, name):
    import io
    return pd.read_csv(io.BytesIO(read_bytes(files[name]["url"])), sep="\t")


def read_image(files, name):
    return nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(files[name]["url"])))


# --- timing ----------------------------------------------------------------------------------------------------

def block_onsets(events):
    """{condition: onsets in s} as the events file gives them."""
    return {LABELS[k]: events.onset[events.trial_type == k].to_numpy(float) for k in LABELS}


def regular_onsets(events):
    """The same block order on the paper's schedule: 20 s of rest, then a block every 30 s (14 s and 16 s)."""
    blocks = events[events.trial_type.isin(LABELS)].sort_values("onset")
    times = 20.0 + 30.0 * np.arange(len(blocks))
    return {LABELS[k]: times[(blocks.trial_type == k).to_numpy()] for k in LABELS}


def canonical_response(dt=0.1, length=32.0):
    t = np.arange(0, length, dt)
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h / h.sum()


def predictors(onsets, n, dt=0.1, duration=14.0):
    """n x conditions, each the blocks convolved with the canonical response, sampled at the volume starts."""
    out = []
    for c in onsets:
        box = np.zeros(int(round((n * TR + 40) / dt)))
        for o in onsets[c]:
            box[int(round(o / dt)):int(round((o + duration) / dt))] = 1
        out.append(np.convolve(box, canonical_response(dt))[: len(box)][(np.arange(n) * TR / dt).round().astype(int)])
    return np.column_stack(out)


def cosines(n, cutoff=128.0):
    k = int(np.floor(2 * n * TR / cutoff))
    t = np.arange(n)
    return np.column_stack([np.cos(np.pi * (2 * t + 1) * j / (2 * n)) for j in range(1, k + 1)])


# --- realignment -----------------------------------------------------------------------------------------------

def rigid(p):
    """4 x 4 from three translations (mm) and three rotations (radians)."""
    cx, cy, cz, sx, sy, sz = *np.cos(p[3:]), *np.sin(p[3:])
    M = np.eye(4)
    M[:3, :3] = (np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
                 @ np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]]))
    M[:3, 3] = p[:3]
    return M


def rigid_parameters(M):
    ry = np.arcsin(np.clip(M[0, 2], -1, 1))
    return np.array([*M[:3, 3], np.arctan2(M[1, 2], M[2, 2]), ry, np.arctan2(M[0, 1], M[0, 0])])


def realign(data, affine, iterations=12):
    """Rigid motion of every volume against the mean image, by least squares (inverse compositional
    Gauss-Newton, two passes: to the first volume, then to the mean of the realigned volumes).
    Returns 4 x 4 matrices mapping reference mm to the volume's mm, about the centre of the image."""
    n = data.shape[3]
    sigma = 5 / 2.3548 / np.sqrt((affine[:3, :3] ** 2).sum(0))
    smooth = [ndimage.gaussian_filter(data[..., t].astype(np.float32), sigma) for t in range(n)]
    centre = apply_affine(affine, (np.array(data.shape[:3]) - 1)[None] / 2)[0]
    C, Ci = np.eye(4), np.eye(4)
    C[:3, 3], Ci[:3, 3] = centre, -centre
    inv = np.linalg.inv(affine)
    mats = [np.eye(4)] * n
    reference = smooth[0]
    for sweep in range(2):
        mask = reference > 0.4 * np.percentile(reference, 95)
        mask[:2], mask[-2:], mask[:, :2], mask[:, -2:], mask[:, :, :1], mask[:, :, -1:] = [False] * 6
        ijk = np.argwhere(mask)[::3]
        mm = apply_affine(affine, ijk) - centre
        grad = np.stack([g[tuple(ijk.T)] for g in np.gradient(reference)], 1) @ inv[:3, :3]
        columns = []
        for k in range(6):
            e = np.zeros(6)
            e[k] = 1e-4
            columns.append((grad * ((apply_affine(rigid(e), mm) - mm) / 1e-4)).sum(1))
        r = reference[tuple(ijk.T)]
        J = np.column_stack(columns + [r])
        solve = np.linalg.pinv(J)
        current = np.eye(4)
        for t in range(n):
            current = mats[t] if sweep else current
            for _ in range(iterations):
                xyz = apply_affine(inv, apply_affine(current, mm) + centre)
                v = ndimage.map_coordinates(smooth[t], xyz.T, order=1, mode="nearest")
                step = solve @ (v - r)
                current = current @ np.linalg.inv(rigid(step[:6]))
                if np.abs(step[:3]).max() < 1e-3 and np.abs(step[3:6]).max() < 1e-5:
                    break
            mats[t] = current
        if sweep == 0:
            total = np.zeros(data.shape[:3])
            grid = np.indices(data.shape[:3]).reshape(3, -1).T
            for t in range(0, n, 4):
                V = inv @ C @ mats[t] @ Ci @ affine
                total += ndimage.map_coordinates(smooth[t], apply_affine(V, grid).T, order=1,
                                                 mode="nearest").reshape(total.shape)
            reference = total / len(range(0, n, 4))
    full = np.array([C @ M @ Ci for M in mats])
    return full, np.array([rigid_parameters(M) for M in mats])


def resample_mean(data, affine, motion):
    """Mean of the realigned volumes (every fourth), in the reference grid."""
    grid = np.indices(data.shape[:3]).reshape(3, -1).T
    inv, total, steps = np.linalg.inv(affine), 0, range(0, data.shape[3], 4)
    for t in steps:
        total = total + ndimage.map_coordinates(data[..., t].astype(np.float32),
                                                apply_affine(inv @ motion[t] @ affine, grid).T, order=1, mode="nearest")
    return (total / len(steps)).reshape(data.shape[:3])


# --- registration ----------------------------------------------------------------------------------------------

def to_sitk(array, affine):
    A = RAS2LPS @ affine
    spacing = np.sqrt((A[:3, :3] ** 2).sum(0))
    image = sitk.GetImageFromArray(np.asarray(array, np.float32).T)
    image.SetSpacing([float(s) for s in spacing])
    image.SetOrigin([float(o) for o in A[:3, 3]])
    image.SetDirection([float(d) for d in (A[:3, :3] / spacing).ravel()])
    return image


def orthogonal(img):
    """Array and an affine without shear, in the closest canonical orientation."""
    img = nib.as_closest_canonical(img)
    A = img.affine.copy()
    s = np.sqrt((A[:3, :3] ** 2).sum(0))
    u, _, vt = np.linalg.svd(A[:3, :3] / s)
    A[:3, :3] = (u @ vt) * s
    return img, A


def linear_register(fixed, moving, start, kind, fixed_mask=None, shrink=(4, 2, 1), blur=(4, 2, 1)):
    """RAS 4 x 4 mapping fixed mm to moving mm, by Mattes mutual information over every voxel."""
    if kind == "rigid":
        tx = sitk.Euler3DTransform()
    else:
        tx = sitk.AffineTransform(3)
    centre = fixed.TransformContinuousIndexToPhysicalPoint([(s - 1) / 2 for s in fixed.GetSize()])
    L = RAS2LPS @ start @ RAS2LPS
    tx.SetCenter(centre)
    tx.SetMatrix([float(v) for v in L[:3, :3].ravel()])
    c = np.array(centre)
    tx.SetTranslation([float(v) for v in L[:3, 3] + L[:3, :3] @ c - c])
    R = sitk.ImageRegistrationMethod()
    R.SetMetricAsMattesMutualInformation(32)
    R.SetMetricSamplingStrategy(R.NONE)
    if fixed_mask is not None:
        R.SetMetricFixedMask(fixed_mask)
    R.SetInterpolator(sitk.sitkLinear)
    R.SetOptimizerAsRegularStepGradientDescent(1.0, 1e-3, 100, 0.5, 1e-6)
    R.SetOptimizerScalesFromPhysicalShift()
    R.SetShrinkFactorsPerLevel(list(shrink))
    R.SetSmoothingSigmasPerLevel(list(blur))
    R.SmoothingSigmasAreSpecifiedInPhysicalUnitsOn()
    R.SetInitialTransform(tx, inPlace=True)
    R.Execute(fixed, moving)
    M = np.eye(4)
    M[:3, :3] = np.array(tx.GetMatrix()).reshape(3, 3)
    M[:3, 3] = np.array(tx.GetTranslation()) + c - M[:3, :3] @ c
    return RAS2LPS @ M @ RAS2LPS, R.GetMetricValue()


def sample(array, affine, mm, order=1, cval=0.0):
    return ndimage.map_coordinates(array, apply_affine(np.linalg.inv(affine), mm).T, order=order,
                                   mode="constant", cval=cval)


def grid_mm(shape, affine):
    return apply_affine(affine, np.indices(shape).reshape(3, -1).T)


def epi_mask(mean):
    """Brain in the mean functional image: above a fraction of the bright level, opened, largest part, filled."""
    s = ndimage.gaussian_filter(mean, 0.7)
    m = ndimage.binary_opening(s > 0.35 * np.percentile(s, 97), iterations=2)
    lab, k = ndimage.label(m)
    m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, k + 1)))
    return ndimage.binary_fill_holes(ndimage.binary_closing(np.pad(m, 4), iterations=3))[4:-4, 4:-4, 4:-4]


TEMPLATE = {}


def template():
    if not TEMPLATE:
        for mm in (2, 3):
            t, m = load_mni152_template(resolution=mm), load_mni152_brain_mask(resolution=mm)
            TEMPLATE[mm] = (np.asarray(t.dataobj, np.float32), np.asarray(m.dataobj) > 0, t.affine)
    return TEMPLATE


def register(mean, affine, t1_img):
    """EPI to T1 (rigid) and T1 to MNI (affine, then symmetric diffeomorphic).
    Returns {normalisation: MNI 3 mm voxel centres in the EPI reference's mm}, and quality measures."""
    from dipy.align.imwarp import SymmetricDiffeomorphicRegistration
    from dipy.align.metrics import CCMetric
    T, Tm, TA = template()[2]
    t1c, t1A = orthogonal(t1_img)
    t1 = np.asarray(t1c.dataobj, np.float32)
    # T1 on a 2 mm grid is enough for every fit
    f = 2.0 / np.sqrt((t1A[:3, :3] ** 2).sum(0))
    small = ndimage.gaussian_filter(t1, 0.4 * f)
    shape = np.floor((np.array(t1.shape) - 1) / f).astype(int) + 1
    A2 = t1A @ np.diag([*f, 1])
    t2 = sample(small, t1A, grid_mm(shape, A2)).reshape(shape).astype(np.float32)
    fixed = to_sitk(mean, affine)
    mask = epi_mask(mean)
    wide = sitk.Cast(to_sitk(ndimage.binary_dilation(mask, iterations=2), affine), sitk.sitkUInt8)
    epi2t1, mi1 = linear_register(fixed, to_sitk(t2, A2), np.eye(4), "rigid", wide, (3, 2, 1), (6, 3, 1))
    # first brain mask of the T1: the EPI mask, widened
    mm2 = grid_mm(shape, A2)
    brain = sample(mask.astype(np.float32), affine, apply_affine(np.linalg.inv(epi2t1), mm2)).reshape(shape) > 0.5
    brain = ndimage.binary_dilation(brain, iterations=2)
    # bias field
    n4 = sitk.N4BiasFieldCorrectionImageFilter()
    n4.SetMaximumNumberOfIterations([30, 30, 20])
    im = to_sitk(t2 + 1, A2)
    n4.Execute(sitk.Shrink(im, [2] * 3), sitk.Shrink(sitk.Cast(to_sitk(brain, A2), sitk.sitkUInt8), [2] * 3))
    t2 = sitk.GetArrayFromImage(im / sitk.Exp(n4.GetLogBiasFieldAsImage(im))).T
    tfix = to_sitk(T, TA)
    start = np.eye(4)
    start[:3, 3] = (mm2[brain.ravel()].mean(0) - grid_mm(T.shape, TA)[Tm.ravel()].mean(0))
    A, _ = linear_register(tfix, to_sitk(t2 * brain, A2), start, "affine", None, (4, 2), (6, 3))
    inside = sample(Tm.astype(np.float32), TA, apply_affine(np.linalg.inv(A), mm2)).reshape(shape) > 0.5
    brain = ndimage.binary_dilation(inside, iterations=2) & brain
    tmask = sitk.Cast(to_sitk(ndimage.binary_dilation(Tm, iterations=3), TA), sitk.sitkUInt8)
    A, mi2 = linear_register(tfix, to_sitk(t2 * brain, A2), A, "affine", tmask, (3, 2), (4, 2))
    # nonlinear, on the template's grid
    tm = grid_mm(T.shape, TA)
    moved = sample(t2 * brain, A2, apply_affine(A, tm)).reshape(T.shape).astype(np.float32)
    moved = moved / np.percentile(moved[Tm], 98)
    static = T * Tm / np.percentile(T[Tm], 98)
    sdr = SymmetricDiffeomorphicRegistration(CCMetric(3, sigma_diff=2.0, radius=3), [30, 20, 8])
    mapping = sdr.optimize(static.astype(np.float32), moved)
    warped = mapping.transform(moved)
    ijk = np.indices(T.shape).astype(np.float32)
    where = np.stack([mapping.transform(ijk[k] + 1000) - 1000 for k in range(3)])   # moved voxel at each voxel
    outside = where.min(0) < -5
    where = np.where(outside, ijk, where)
    _, m3, A3 = template()[3]
    mm3 = grid_mm(m3.shape, A3)
    v3 = apply_affine(np.linalg.inv(TA), mm3).T
    nonlinear = np.stack([ndimage.map_coordinates(where[k], v3, order=1, mode="nearest") for k in range(3)], 1)
    back = np.linalg.inv(epi2t1)
    points = {"nonlinear": apply_affine(back @ A @ TA, nonlinear), "affine": apply_affine(back @ A, mm3)}
    corr = lambda x: float(np.corrcoef(x[Tm], static[Tm])[0, 1])
    t1_in_epi = sample(mask.astype(np.float32), affine, points["nonlinear"]).reshape(m3.shape) > 0.5
    quality = {"r_template_affine": corr(moved), "r_template_nonlinear": corr(warped), "mi_epi_t1": -mi1,
               "epi_mask_dice": 2 * (t1_in_epi & m3).sum() / (t1_in_epi.sum() + m3.sum()),
               "affine_scale": float(np.cbrt(np.linalg.det(A[:3, :3])))}
    view = {"t1": warped, "epi": sample(mean, affine, points["nonlinear"]).reshape(m3.shape)}
    return points, quality, view


def normalise(data, affine, motion, points):
    """n x 3 mm voxels: each volume sampled once, through motion and normalisation, then smoothed 6 mm FWHM."""
    shape = template()[3][1].shape
    inv = np.linalg.inv(affine)
    out = np.empty((data.shape[3], int(np.prod(shape))), np.float32)
    for t in range(data.shape[3]):
        v = ndimage.map_coordinates(data[..., t].astype(np.float32), apply_affine(inv @ motion[t], points).T,
                                    order=3, mode="constant", cval=0.0).reshape(shape)
        out[t] = ndimage.gaussian_filter(v, FWHM / 2.3548 / 3.0).ravel()
    return out


# --- first level -----------------------------------------------------------------------------------------------

def fit(Y, onsets, motion=None, highpass=False):
    """Ordinary least squares betas (conditions x voxels)."""
    n = len(Y)
    X = [predictors(onsets, n), np.ones((n, 1))]
    if motion is not None:
        X.append(motion - motion.mean(0))
    if highpass:
        X.append(cosines(n))
    return (np.linalg.pinv(np.hstack(X)) @ Y)[: len(onsets)]


# --- group level ----------------------------------------------------------------------------------------------

def group_map(contrast, mask, q=0.05, k=10):
    """One-sample t over subjects; two-sided Benjamini-Hochberg FDR in the mask; clusters of at least k voxels,
    positive and negative apart. `contrast` is subjects x voxels in the mask. Returns t and the surviving mask,
    as volumes, and the threshold."""
    n = len(contrast)
    t = contrast.mean(0) / (contrast.std(0, ddof=1) / np.sqrt(n))
    p = 2 * stats.t.sf(np.abs(t), n - 1)
    s = np.sort(p)
    ok = np.flatnonzero(s <= q * np.arange(1, len(s) + 1) / len(s))
    pcut = s[ok[-1]] if len(ok) else 0.0
    T = np.zeros(mask.shape)
    T[mask] = t
    P = np.ones(mask.shape)
    P[mask] = p
    keep = np.zeros(mask.shape, bool)
    for sign in (1, -1):
        lab, m = ndimage.label((P <= pcut) & (T * sign > 0) & mask)
        sizes = np.bincount(lab.ravel())
        big = np.flatnonzero(sizes >= k)
        keep |= np.isin(lab, big[big > 0])
    return T, keep, (stats.t.isf(pcut / 2, n - 1) if pcut else np.inf)


def sphere(centre_mni, radius):
    """Voxels of the 3 mm grid whose centres lie within `radius` mm."""
    _, m3, A3 = template()[3]
    return (((grid_mm(m3.shape, A3) - centre_mni) ** 2).sum(1) <= radius ** 2).reshape(m3.shape)
E
cat > $TMPDIR/dev/step1.py <<'E'
import sys,os,time,numpy as np,resource
sys.path.insert(0,sys.argv[1]); import bodyimage as b
from scipy import ndimage
b.sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
f=b.list_files(); T=time.time()
def tick(s):
    global T; print(s,round(time.time()-T,1),flush=True); T=time.time()
sub=sys.argv[2]
img=b.read_image(f,f"sub-{sub}/func/sub-{sub}_{b.TASK}_bold.nii.gz"); t1=b.read_image(f,f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"); tick("read")
print(img.shape,img.header.get_zooms(),img.affine,t1.shape,t1.header.get_zooms(),t1.affine)
im,A=b.orthogonal(img); d=np.asarray(im.dataobj,np.float32); tick("load")
# synthetic motion check
g=np.indices(d.shape[:3]).reshape(3,-1).T
c=b.apply_affine(A,(np.array(d.shape[:3])-1)[None]/2)[0]; C=np.eye(4);C[:3,3]=c
P=np.array([[0,0,0,0,0,0],[.5,-.3,.8,.01,-.02,.015],[1,.5,-.5,-.01,.01,0]])
s=np.stack([ndimage.map_coordinates(d[...,0],b.apply_affine(np.linalg.inv(A)@C@np.linalg.inv(b.rigid(p))@np.linalg.inv(C)@A,g).T,order=3,mode='nearest').reshape(d.shape[:3]) for p in P],3)
m,p=b.realign(s,A); print("synthetic",np.round(p-p[0],3)); tick("syn")
m,p=b.realign(d,A); tick("realign"); print("range",np.ptp(p[:,:3],0),np.rad2deg(np.ptp(p[:,3:],0)))
mean=b.resample_mean(d,A,m); tick("mean")
pts,q,view=b.register(mean,A,t1); tick("register"); print(q)
Y=b.normalise(d,A,m,pts["nonlinear"]); tick("normalise")
np.savez(os.environ["TMPDIR"]+f"/dev/s{sub}.npz",Y=Y,p=p,t1=view["t1"],epi=view["epi"],mean=mean)
print("rss GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR/dev; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for s in 01 03 05; do v/bin/python step1.py $OLDPWD/entries/gao-2016 $s > o$s.txt 2>&1 & done; wait; cat o01.txt; tail -12 o03.txt o05.txt; date -u
```

```
read 3.9
(64, 64, 32, 280) (np.float32(3.0), np.float32(3.0), np.float32(3.99), np.float32(2.0)) [[ -3.           0.           0.          94.65059662]
 [  0.           3.           0.         -81.53009796]
 [  0.           0.           3.99000001 -40.25460052]
 [  0.           0.           0.           1.        ]] (256, 256, 176) (np.float32(0.9765625), np.float32(0.9765625), np.float32(1.0)) [[   0.            0.            1.          -87.5       ]
 [  -0.9765625     0.            0.          143.89157104]
 [   0.            0.9765625     0.         -140.21620178]
 [   0.            0.            0.            1.        ]]
load 0.1
synthetic [[ 0.     0.     0.     0.     0.     0.   ]
 [ 0.456 -0.278  0.729  0.01  -0.021  0.015]
 [ 0.987  0.578 -0.616 -0.011  0.01   0.   ]]
syn 0.2
realign 3.5
range [0.16817888 0.60027588 0.93730116] [1.30160255 0.49249425 0.2517406 ]
mean 0.8
entries/gao-2016/bodyimage.py:334: UserWarning: Pass ['level_iters'] as keyword args. From version 2.0.0 passing these as positional arguments will result in an error. 
  sdr = SymmetricDiffeomorphicRegistration(CCMetric(3, sigma_diff=2.0, radius=3), [30, 20, 8])
[2026-12-30 20:03:01][dipy] INFO: Creating scale space from the moving image. Levels: 3. Sigma factor: 0.200000.
[2026-12-30 20:03:01][dipy] INFO: Creating scale space from the static image. Levels: 3. Sigma factor: 0.200000.
[... 16 more lines not kept]
```

**Agent**

A full subject takes about 45 s, so the whole dataset should take about 5 to 10 minutes on 4 cores. Next I'll check the registration by eye and test the block timing on these three subjects.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; grep -hE "range|r_temp|Error" o*.txt
sed -i 's/CCMetric(3, sigma_diff=2.0, radius=3), \[30, 20, 8\])/CCMetric(3, sigma_diff=2.0, radius=3),\n                                           level_iters=[30, 20, 8])/' $OLDPWD/entries/gao-2016/bodyimage.py
cat > v1.py <<'E'
import sys,numpy as np; sys.path.insert(0,sys.argv[1]); import bodyimage as b
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
T,Tm,TA=b.template()[2]; _,m3,A3=b.template()[3]
fig,ax=plt.subplots(4,7,figsize=(17,11))
def row(k,v,A):
    inv=np.linalg.inv(A)
    for j,z in enumerate([-24,-10,5,30,50]): ax[k,j].imshow(v[:,:,int(round((z-A[2,3])/A[2,2]))].T,origin="lower",cmap="gray")
    ax[k,5].imshow(v[int(round((4-A[0,3])/A[0,0]))].T,origin="lower",cmap="gray"); ax[k,6].imshow(v[:,int(round((-6-A[1,3])/A[1,1]))].T,origin="lower",cmap="gray")
row(0,T,TA)
from scipy import ndimage
for k,s in enumerate(["01","03"]):
    d=np.load(f"s{s}.npz"); row(1+2*k if k==0 else 3,d["t1"],TA)
    if k==0: row(2,d["epi"]*(1-.5*(m3^ndimage.binary_erosion(m3))),A3)
[a.axis("off") for a in ax.flat]; plt.tight_layout(); plt.savefig("v1.png",dpi=60)
ev=b.read_table(b.list_files(),"task-socialcomparison_events.tsv")
A,B=b.block_onsets(ev),b.regular_onsets(ev); print(A,B)
for s in ["01","03","05"]:
    Y=np.load(f"s{s}.npz")["Y"]; mm=b.grid_mm(m3.shape,A3); vis=(m3.ravel()&(mm[:,1]<-70)&(np.abs(mm[:,2])<20))
    y=Y[:,vis]; y=y/y.mean(0)-1
    H=b.cosines(280); H=np.c_[H,np.ones(280)]; y=y-H@np.linalg.pinv(H)@y
    r=[]
    for half,(lo,hi) in {"first 125 vols":(0,125),"after":(130,280)}.items():
        for name,o in (("file",A),("regular",B)):
            X=np.c_[b.predictors(o,280),H]; X0=X[lo:hi]; e=y[lo:hi]-X0@np.linalg.pinv(X0)@y[lo:hi]
            r.append((half,name,round(float(1-(e**2).sum()/((y[lo:hi]-y[lo:hi].mean(0))**2).sum()),3)))
    print(s,Y.shape,vis.sum(),r)
    # lag of all-block regressor, late half
    g=y.mean(1); print("  lag scan (s) late", [(d,round(float(np.corrcoef(g[130:],b.predictors({"a":np.sort(np.concatenate(list(B.values())))+d},280)[130:,0])[0,1]),2)) for d in range(-12,15,2)])
    print("  lag scan early", [(d,round(float(np.corrcoef(g[:120],b.predictors({"a":np.sort(np.concatenate(list(B.values())))+d},280)[:120,0])[0,1]),2)) for d in range(-12,15,2)])
E
v/bin/python v1.py $OLDPWD/entries/gao-2016
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/dev/v1.png"
}
```

```
range [0.16817888 0.60027588 0.93730116] [1.30160255 0.49249425 0.2517406 ]
{'r_template_affine': 0.521423786065758, 'r_template_nonlinear': 0.7291715807560541, 'mi_epi_t1': 0.3511738828150843, 'epi_mask_dice': np.float64(0.9511227019358907), 'affine_scale': 0.8741813898082511}
range [0.16943778 1.28727542 1.91052028] [2.40994329 0.61679086 0.90729254]
{'r_template_affine': 0.48478988845816523, 'r_template_nonlinear': 0.7113465078592136, 'mi_epi_t1': 0.27776269876441867, 'epi_mask_dice': np.float64(0.9584139832248225), 'affine_scale': 0.8978411078076958}
range [0.13307804 0.37162049 0.58155853] [0.79872586 0.37917115 0.48317053]
{'r_template_affine': 0.5772338367602023, 'r_template_nonlinear': 0.7464248955955486, 'mi_epi_t1': 0.34337134128500973, 'epi_mask_dice': np.float64(0.9574938557125561), 'affine_scale': 0.8684828535081619}
{'fat': array([ 20., 140., 200., 300., 450., 540.]), 'thin': array([ 80., 230., 330., 390., 480., 510.]), 'control': array([ 50., 110., 170., 270., 360., 420.])} {'fat': array([ 20., 140., 200., 290., 440., 530.]), 'thin': array([ 80., 230., 320., 380., 470., 500.]), 'control': array([ 50., 110., 170., 260., 350., 410.])}
01 (280, 338752) 4427 [('first 125 vols', 'file', 0.137), ('first 125 vols', 'regular', 0.137), ('after', 'file', 0.126), ('after', 'regular', 0.11)]
  lag scan (s) late [(-12, 0.25), (-10, 0.17), (-8, 0.06), (-6, -0.06), (-4, -0.18), (-2, -0.25), (0, -0.27), (2, -0.25), (4, -0.2), (6, -0.11), (8, -0.01), (10, 0.11), (12, 0.21), (14, 0.27)]
  lag scan early [(-12, 0.18), (-10, 0.22), (-8, 0.21), (-6, 0.16), (-4, 0.14), (-2, 0.12), (0, 0.08), (2, 0.02), (4, -0.04), (6, -0.05), (8, -0.01), (10, 0.02), (12, 0.03), (14, 0.02)]
03 (280, 338752) 4427 [('first 125 vols', 'file', 0.105), ('first 125 vols', 'regular', 0.105), ('after', 'file', 0.08), ('after', 'regular', 0.073)]
  lag scan (s) late [(-12, 0.02), (-10, 0.04), (-8, 0.05), (-6, 0.06), (-4, 0.04), (-2, 0.0), (0, -0.02), (2, -0.03), (4, -0.03), (6, -0.05), (8, -0.06), (
[... 5 more lines not kept]
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
echo $TMPDIR; ls $TMPDIR/dev/*.png
```

```
/tmp/claude-1001
/tmp/claude-1001/dev/v1.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/v1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > v2.py <<'E'
import sys,numpy as np; sys.path.insert(0,sys.argv[1]); import bodyimage as b
_,m3,A3=b.template()[3]; mm=b.grid_mm(m3.shape,A3); m=m3.ravel()
for s in ["01","03","05"]:
    Y=np.load(f"s{s}.npz")["Y"][:,m]; Y=Y/Y.mean(0)*100-100; c=mm[m]
    H=np.c_[b.cosines(280),np.ones(280)]; Y=Y-H@np.linalg.pinv(H)@Y
    # power spectrum: fraction of variance at 1/30 Hz (block frequency; bins 560/30=18.67)
    for lo,hi,lab in ((0,120,"vol 0-120"),(140,275,"vol 140-275")):
        n=(hi-lo)//15*15; F=np.abs(np.fft.rfft(Y[lo:lo+n]-Y[lo:lo+n].mean(0),axis=0))**2; k=n//15; fr=F[k]/F[1:].sum(0)
        o=np.argsort(fr)[::-1][:200]; ph=np.angle(np.fft.rfft(Y[lo:lo+n],axis=0)[k][o]); 
        # peak time in s within 30 s cycle, absolute time
        pk=((-ph)/(2*np.pi)*30+lo*2)%30
        z=np.exp(2j*np.pi*pk/30).mean(); print(s,lab,"top frac",fr[o][[0,50,199]].round(2),"median xyz",np.median(c[o],0).round(),"peak time mod 30:",round(float(np.angle(z)/2/np.pi*30%30),1),"R",round(abs(z),2))
E
v/bin/python v2.py $OLDPWD/entries/gao-2016
```

```
/tmp/claude-1001/dev/v2.py:4: RuntimeWarning: invalid value encountered in divide
  Y=np.load(f"s{s}.npz")["Y"][:,m]; Y=Y/Y.mean(0)*100-100; c=mm[m]
01 vol 0-120 top frac [ nan 0.11 0.09] median xyz [-11.  -8.  -6.] peak time mod 30: nan R nan
01 vol 140-275 top frac [ nan 0.18 0.14] median xyz [ -0. -32.  21.] peak time mod 30: nan R nan
03 vol 0-120 top frac [ nan 0.18 0.14] median xyz [  1. -29.  -3.] peak time mod 30: nan R nan
03 vol 140-275 top frac [ nan 0.1  0.06] median xyz [ 10. -38.   0.] peak time mod 30: nan R nan
05 vol 0-120 top frac [ nan 0.12 0.09] median xyz [-41. -38.  -3.] peak time mod 30: nan R nan
05 vol 140-275 top frac [ nan 0.13 0.11] median xyz [ 13. -26.  18.] peak time mod 30: nan R nan
Shell cwd was reset to
```

**Agent calls Bash**

```bash
df -h $TMPDIR | tail -1; cat >> entries/gao-2016/bodyimage.py <<'E'


# --- one participant --------------------------------------------------------------------------------------------

def prepare(files, participant):
    """Stream, realign, co-register, normalise and smooth one participant's run. Returns the normalised time
    courses in the template's brain mask (volumes x voxels, one array per normalisation) and the checks."""
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    bold = f"{participant}/func/{participant}_{TASK}_bold.nii.gz"
    anat = f"{participant}/anat/{participant}_T1w.nii.gz"
    img = read_image(files, bold)
    info = {"participant": participant, "shape": img.shape, "zooms": tuple(float(z) for z in img.header.get_zooms()),
            "description": bytes(img.header["descrip"]).split(b"\0")[0].decode("latin1"),
            "slice_code": int(img.header["slice_code"]), "bold_id": files[bold]["id"], "t1_id": files[anat]["id"]}
    canonical, affine = orthogonal(img)
    data = np.asarray(canonical.dataobj, np.float32)
    info["global"] = data.reshape(-1, data.shape[3]).mean(0)
    motion, parameters = realign(data, affine)
    mean = resample_mean(data, affine, motion)
    points, quality, view = register(mean, affine, read_image(files, anat))
    mask = template()[3][1].ravel()
    Y = {k: normalise(data, affine, motion, p)[:, mask] for k, p in points.items()}
    return {**info, **quality, "motion": parameters, "Y": Y, "t1": view["t1"], "epi": view["epi"]}
E
cat > $TMPDIR/dev/all.py <<'E'
import sys,os,time,pickle,numpy as np
sys.path.insert(0,sys.argv[1]); import bodyimage as b
from concurrent.futures import ProcessPoolExecutor as P
import logging; logging.disable(logging.INFO)
F=b.list_files(); subs=sorted({n.split("/")[0] for n in F if n.startswith("sub-")})
def go(s):
    t=time.time(); r=b.prepare(F,s); pickle.dump(r,open(f"p_{s}.pkl","wb"),4); return s,round(time.time()-t),r["r_template_nonlinear"],round(r["epi_mask_dice"],3),r["shape"],r["zooms"],np.ptp(r["motion"][:,:3],0).round(2)
if __name__=="__main__":
    t=time.time()
    with P(4) as p:
        for r in p.map(go,subs): print(*r,flush=True)
    print(time.time()-t)
E
cd $TMPDIR/dev; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python all.py $OLDPWD/entries/gao-2016 2>&1 | grep -v INFO; date -u
```

```
/dev/mapper/cow-root  145G   60G   85G  42% /tmp/claude-1001
sub-01 92 0.7291715807560541 0.951 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.17 0.6  0.94]
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 204, in _process_chunk
    return [fn(*args) for args in chunk]
            ~~^^^^^^^
  File "/tmp/claude-1001/dev/all.py", line 7, in go
    t=time.time(); r=b.prepare(F,s); pickle.dump(r,open(f"p_{s}.pkl","wb"),4); return s,round(time.time()-t),r["r_template_nonlinear"],round(r["epi_mask_dice"],3),r["shape"],r["zooms"],np.ptp(r["motion"][:,:3],0).round(2)
                     ~~~~~~~~~^^^^^
  File "entries/gao-2016/bodyimage.py", line 425, in prepare
    canonical, affine = orthogonal(img)
                        ~~~~~~~~~~^^^^^
  File "entries/gao-2016/bodyimage.py", line 225, in orthogonal
    img = nib.as_closest_canonical(img)
  File "/tmp/claude-1001/dev/v/lib/python3.13/site-packages/nibabel/funcs.py", line 203, in as_closest_canonical
    img = img.as_reoriented(io_orientation(img.affine))
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/gao-2016/bodyimage.py'; s=open(p).read()
s=s.replace('''    img = nib.as_closest_canonical(img)
    A = img''','''    img = nib.as_closest_canonical(nib.Nifti1Image(img.dataobj, img.affine))   # drops a qform rounded out of range
    A = img''')
s=s.replace('''    shape = template()[3][1].shape
    inv = np.linalg.inv(affine)
    out = np.empty((data.shape[3], int(np.prod(shape))), np.float32)
''','''    brain = template()[3][1]
    near = ndimage.binary_dilation(brain, iterations=5)      # all the smoothing kernel reaches from the brain
    points = points[near.ravel()]
    inv = np.linalg.inv(affine)
    out = np.empty((data.shape[3], brain.size), np.float32)
''')
s=s.replace('''        v = ndimage.map_coordinates(data[..., t].astype(np.float32), apply_affine(inv @ motion[t], points).T,
                                    order=3, mode="constant", cval=0.0).reshape(shape)
''','''        v = np.zeros(brain.shape, np.float32)
        v[near] = ndimage.map_coordinates(data[..., t], apply_affine(inv @ motion[t], points).T,
                                          order=3, mode="constant", cval=0.0)
''')
open(p,'w').write(s)
p='/tmp/claude-1001/dev/all.py'; s=open(p).read()
s=s.replace('def go(s):','def go(s):\n    if os.path.exists(f"p_{s}.pkl"): return s,"have"\n    try: return go1(s)\n    except Exception as e: return s,"FAIL",repr(e)\ndef go1(s):')
open(p,'w').write(s)
E
cd $TMPDIR/dev; mv p_sub-01.pkl old01.pkl; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python all.py $OLDPWD/entries/gao-2016 2>&1 | grep -v INFO; v/bin/python -c "
import pickle,numpy as np
a,b=[pickle.load(open(f,'rb'))['Y']['nonlinear'] for f in ('old01.pkl','p_sub-01.pkl')]
print('max diff',np.abs(a-b).max(),a.max())"; date -u
```

```
sub-01 63 0.7291715807560541 0.951 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.17 0.6  0.94]
sub-02 63 0.7064954842117813 0.96 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.07 0.45 0.82]
sub-03 have
sub-04 have
sub-05 have
sub-06 have
sub-07 have
sub-08 have
sub-09 have
sub-10 have
sub-11 have
sub-12 have
sub-13 have
sub-14 63 0.7540992073479158 0.958 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.07 0.23 1.11]
sub-15 62 0.6937677648719855 0.96 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.07 0.32 0.55]
sub-16 62 0.722631496015908 0.962 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.26 0.67 2.32]
sub-19 60 0.7174079132996571 0.962 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.55 0.56 1.32]
sub-20 61 0.7107113770926502 0.958 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.08 0.47 0.74]
sub-21 61 0.7296784267049574 0.966 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.17 0.62 0.5 ]
sub-22 61 0.7375825160452754 0.949 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.06 0.63 0.27]
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > t1.py <<'E'
import sys,glob,pickle,numpy as np; sys.path.insert(0,sys.argv[1]); import bodyimage as b
_,m3,A3=b.template()[3]; mm=b.grid_mm(m3.shape,A3)[m3.ravel()]
ps=sorted(glob.glob("p_*.pkl")); n=280; H=np.c_[b.cosines(n),np.ones(n)]; R=np.eye(n)-H@np.linalg.pinv(H)
Z=[]
for p in ps:
    d=pickle.load(open(p,"rb")); Y=d["Y"]["nonlinear"]; print(d["participant"],round(d["r_template_affine"],2),round(d["r_template_nonlinear"],2),round(d["epi_mask_dice"],2),round(d["affine_scale"],2),round(d["mi_epi_t1"],2),d["description"],d["slice_code"],round(float(Y.mean())),np.ptp(d["motion"][:,:3],0).round(2),np.abs(np.diff(d["motion"],axis=0))[:,:3].max().round(2))
    y=R@Y; s=y.std(0); Z.append(np.where(s>0,y/np.where(s>0,s,1),0).astype(np.float32))
Z=np.array(Z); np.save("Z.npy",Z)
g=Z.sum(0); isc=np.mean([(z*((g-z)/ (1e-9+(g-z).std(0)))).mean(0) for z in Z],0)
o=np.argsort(isc)[::-1][:300]; print("ISC top",isc[o][[0,50,299]],"median xyz",np.median(mm[o],0)); print(mm[o[:12]])
y=g[:,o].mean(1)/26
F=np.abs(np.fft.rfft(y))**2; f=np.argsort(F)[::-1][:8]; print("periods s",(560/f).round(1),(F[f]/F.sum()).round(2))
np.save("shared.npy",y); print(np.array2string(y,precision=2,max_line_width=150))
per=[ (z[:,o].mean(1)@ (g[:,o].mean(1)-z[:,o].mean(1)))/280/z[:,o].mean(1).std()/(g[:,o].mean(1)-z[:,o].mean(1)).std() for z in Z]; print("per subj r with others",dict(zip([p[6:8] for p in ps],np.round(per,2))))
E
v/bin/python t1.py $OLDPWD/entries/gao-2016; cat o05.txt | head -0; date -u
```

```
sub-01 0.52 0.73 0.95 0.87 0.35 5.0.10 0 884 [0.17 0.6  0.94] 0.85
sub-02 0.52 0.71 0.96 0.91 0.34 5.0.10 0 878 [0.07 0.45 0.82] 0.74
sub-03 0.48 0.71 0.96 0.9 0.28 5.0.10 0 879 [0.17 1.29 1.91] 1.91
sub-04 0.56 0.73 0.97 0.87 0.38 5.0.10 0 817 [0.11 0.61 0.98] 0.93
sub-05 0.58 0.75 0.96 0.87 0.34 5.0.10 0 819 [0.13 0.37 0.58] 0.54
sub-06 0.55 0.73 0.96 0.87 0.31 5.0.10 0 788 [0.13 0.44 0.54] 0.48
sub-07 0.55 0.72 0.96 0.88 0.34 5.0.10 0 860 [0.09 0.25 0.38] 0.25
sub-08 0.55 0.73 0.96 0.9 0.33 5.0.10 0 870 [0.04 0.3  0.59] 0.42
sub-09 0.51 0.73 0.95 0.86 0.26 5.0.10 0 722 [1.17 4.31 4.75] 4.47
sub-10 0.58 0.74 0.96 0.87 0.35 5.0.10 0 847 [0.08 0.43 0.97] 0.65
sub-11 0.59 0.74 0.96 0.91 0.31 5.0.10 0 733 [0.08 0.62 0.71] 0.62
sub-12 0.54 0.75 0.95 0.87 0.35 5.0.10 0 867 [0.21 0.48 0.75] 0.75
sub-13 0.53 0.73 0.96 0.89 0.31 5.0.10 0 871 [0.23 0.43 0.88] 0.87
sub-14 0.61 0.75 0.96 0.86 0.33 5.0.10 0 853 [0.07 0.23 1.11] 1.11
sub-15 0.49 0.69 0.96 0.89 0.37 5.0.10 0 906 [0.07 0.32 0.55] 0.55
sub-16 0.54 0.72 0.96 0.86 0.28 5.0.10 0 916 [0.26 0.67 2.32] 2.32
sub-19 0.55 0.72 0.96 0.91 0.43 5.0.10 0 883 [0.55 0.56 1.32] 1.32
sub-20 0.52 0.71 0.96 0.91 0.41 5.0.10 0 793 [0.08 0.47 0.74] 0.4
sub-21 0.6 0.73 0.97 0.85 0.29 5.0.10 0 721 [0.17 0.62 0.5 ] 0.62
sub-22 0.53 0.74 0.95 0.89 0.21 5.0.10 0 841 [0.06 0.63 0.27] 0.63
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > t2.py <<'E'
import sys,numpy as np; sys.path.insert(0,sys.argv[1]); import bodyimage as b
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
_,m3,A3=b.template()[3]; mm=b.grid_mm(m3.shape,A3)[m3.ravel()]
Z=np.load("Z.npy"); G=Z.mean(0); n=280
H=np.c_[b.cosines(n),np.ones(n)]; R=np.eye(n)-H@np.linalg.pinv(H)
ev=b.read_table(b.list_files(),"task-socialcomparison_events.tsv")
def roi(c,r=8): return (((mm-np.array(c))**2).sum(1)<=r*r)
rois={"V1 (0,-90,0)":(0,-90,0),"R EBA (48,-72,0)":(48,-72,0),"L EBA (-46,-74,0)":(-46,-74,0),"R FFA (42,-48,-20)":(42,-48,-20),"R lingual (14,-86,-8)":(14,-86,-8),"R IPS (30,-58,50)":(30,-58,50),"PCC":(0,-54,26)}
# vascular frequency response: events design r2 vs shuffles/time shifts
on=b.block_onsets(ev); reg=b.regular_onsets(ev)
def r2(y,o,s=0):
    X=R@b.predictors({k:v+s for k,v in o.items()},n); return 1-((y-X@np.linalg.pinv(X)@y)**2).sum()/(y**2).sum()
fig,ax=plt.subplots(len(rois),1,figsize=(20,16),sharex=True)
for a,(k,c) in zip(ax,rois.items()):
    y=R@G[:,roi(c)].mean(1); iss=np.mean([np.corrcoef(R@z[:,roi(c)].mean(1),y*26-R@z[:,roi(c)].mean(1))[0,1] for z in Z])
    sh=np.arange(-40,42,2); q=[r2(y,on,s) for s in sh]; q2=[r2(y,reg,s) for s in sh]
    print(k,"ISC",round(iss,2),"R2 file",round(r2(y,on),3),"best shift",sh[np.argmax(q)],round(max(q),3),"| regular",round(r2(y,reg),3),sh[np.argmax(q2)],round(max(q2),3),"median over shifts",round(np.median(q),3))
    a.plot(np.arange(n)*2,y,"k.-"); a.set_ylabel(k)
    for cc,col in (("fat","r"),("thin","b"),("control","gray")):
        for o in on[cc]: a.axvspan(o,o+14,color=col,alpha=.25)
    a.set_xticks(range(0,561,20)); a.grid(axis="x")
plt.tight_layout(); plt.savefig("t2.png",dpi=55)
E
v/bin/python t2.py $OLDPWD/entries/gao-2016
```

**Agent calls Bash**

```bash
sleep 20; ls -la /tmp/claude-1001/dev/t2.png
```

```
V1 (0,-90,0) ISC 0.39 R2 file 0.025 best shift 28 0.054 | regular 0.029 -14 0.052 median over shifts 0.014
R EBA (48,-72,0) ISC 0.68 R2 file 0.054 best shift 28 0.113 | regular 0.073 30 0.095 median over shifts 0.025
L EBA (-46,-74,0) ISC 0.57 R2 file 0.053 best shift 28 0.123 | regular 0.064 32 0.102 median over shifts 0.031
R FFA (42,-48,-20) ISC 0.52 R2 file 0.057 best shift 28 0.137 | regular 0.049 32 0.084 median over shifts 0.031
R lingual (14,-86,-8) ISC 0.37 R2 file 0.027 best shift -4 0.049 | regular 0.02 -20 0.05 median over shifts 0.013
R IPS (30,-58,50) ISC 0.3 R2 file 0.052 best shift 28 0.17 | regular 0.031 36 0.09 median over shifts 0.034
PCC ISC 0.08 R2 file 0.07 best shift 28 0.148 | regular 0.024 -18 0.087 median over shifts 0.053
Shell cwd was reset to
```

```
-rw-r--r-- 1 runner runner 254508 Dec 30 20:13 /tmp/claude-1001/dev/t2.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/t2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > t3.py <<'E'
import sys,glob,numpy as np; sys.path.insert(0,sys.argv[1]); import bodyimage as b
_,m3,A3=b.template()[3]; mm=b.grid_mm(m3.shape,A3)[m3.ravel()]; Z=np.load("Z.npy"); n=280
H=np.c_[b.cosines(n),np.ones(n)]; R=np.eye(n)-H@np.linalg.pinv(H)
ev=b.read_table(b.list_files(),"task-socialcomparison_events.tsv")
c=b.tal_to_mni([b.ROIS["L_EBA"],b.ROIS["R_EBA"]]); print("EBA MNI",c.round())
sel=np.any([((mm-x)**2).sum(1)<=100 for x in c],0); E=np.array([R@z[:,sel].mean(1) for z in Z]); E/=E.std(1,keepdims=True)
def X(on,d): return R@np.column_stack([b.predictors({"a":[o]},n,duration=d)[:,0] for o in on])
def r2(A,y): return 1-((y-A@np.linalg.pinv(A)@y)**2).sum()/(y**2).sum()
def cv(A,Y):
    a,t=Y[::2].mean(0),Y[1::2].mean(0); return np.corrcoef(A@np.linalg.pinv(A)@a,t)[0,1],np.corrcoef(A@np.linalg.pinv(A)@t,a)[0,1],np.corrcoef(a,t)[0,1]
f=ev[ev.trial_type!="fixation"].onset.to_numpy(float); y=E.mean(0)
print("file 18 free blocks R2",round(r2(X(f,14),y),3),"cv r",np.round(cv(X(f,14),E),2)); 
best=[]
for P in (18,20,22,24,26,28,30,32):
  for s in np.arange(0,P,2):
    for d in (10,12,14,16,18):
      if d>P: continue
      on=np.arange(s,556,P); best.append((round(r2(X(on,d),y),3),P,s,d,len(on)))
best.sort(reverse=True); print(best[:8]); print("best at period 30:",[q for q in best if q[1]==30][:2])
for s in np.arange(0,20,1.):
    pass
fine=sorted([(round(r2(X(np.arange(s,556,20),d),y),4),s,d) for s in np.arange(2,14,1.) for d in np.arange(10,20,1.)],reverse=True)[:5]; print("fine",fine)
_,s,d=fine[0]; on=np.arange(s,556,20); A=X(on,d); be=np.linalg.pinv(A)@y; print("cv",np.round(cv(A,E),2)); print([(o,round(x,2)) for o,x in zip(on,be)]); print(np.sort(be).round(2))
for i,e in enumerate(E):
    o=(E.sum(0)-e); print(i,"file 3cond R2",round(1-((e-(D:=R@b.predictors(b.block_onsets(ev),n))@np.linalg.pinv(D)@e)**2).sum()/(e**2).sum(),3),"others r2",round(np.corrcoef(e,o)[0,1]**2,3),end=" | ")
E
v/bin/python t3.py $OLDPWD/entries/gao-2016 &
cat > r27.py <<'E'
import sys,numpy as np; sys.path.insert(0,sys.argv[1]); import bodyimage as b
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F=b.list_files(); i,A=b.orthogonal(b.read_image(F,"sub-27/anat/sub-27_T1w.nii.gz")); e,B=b.orthogonal(b.read_image(F,"sub-27/func/sub-27_task-socialcomparison_bold.nii.gz"))
v=np.asarray(i.dataobj,np.float32); m=np.asarray(e.dataobj[...,0],np.float32); print(v.shape,A,B)
s=v.shape; fig,ax=plt.subplots(2,3,figsize=(12,8)); k=dict(origin="lower",cmap="gray",vmax=np.percentile(v,99.5))
ax[0,0].imshow(v[s[0]//2].T,**k); ax[0,1].imshow(v[:,s[1]//2].T,**k); ax[0,2].imshow(v[:,:,s[2]//2].T,**k)
k=dict(origin="lower",cmap="gray"); g=m.shape; ms=b.epi_mask(m); ax[1,0].imshow((m*(1+ms))[g[0]//2].T,**k); ax[1,1].imshow((m*(1+ms))[:,g[1]//2].T,**k); ax[1,2].imshow((m*(1+ms))[:,:,g[2]//2].T,**k); plt.savefig("r27.png",dpi=50)
import json,urllib.request
q='{ snapshot(datasetId: "ds000213", tag: "00001") { files(recursive: true) { filename id directory } } }'
o={f["filename"]:f["id"] for f in json.load(urllib.request.urlopen(urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})))["data"]["snapshot"]["files"] if not f["directory"]}
print("differs between snapshots:",[n for n in sorted(set(o)|set(F)) if o.get(n)!=(F.get(n) or {}).get("id")])
E
v/bin/python r27.py $OLDPWD/entries/gao-2016 & wait; date -u
```

```
(176, 256, 256) [[   1.            0.            0.          -88.84939575]
 [   0.            0.9765625     0.         -118.62583923]
 [   0.            0.            0.9765625  -133.46922302]
 [   0.            0.            0.            1.        ]] [[ 3.00000000e+00  0.00000000e+00  0.00000000e+00 -9.63734970e+01]
 [ 0.00000000e+00  3.00000000e+00  6.96387628e-03 -8.70354996e+01]
 [ 0.00000000e+00 -5.23601033e-03  3.98999000e+00 -2.59235992e+01]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.00000000e+00]]
differs between snapshots: ['CHANGES', 'dataset_description.json']
EBA MNI [[-47. -68.   4.]
 [ 49. -67.   3.]]
file 18 free blocks R2 0.304 cv r [0.52 0.5  0.9 ]
[(np.float64(0.874), 20, np.int64(8), 16, 28), (np.float64(0.843), 20, np.int64(8), 14, 28), (np.float64(0.833), 20, np.int64(10), 12, 28), (np.float64(0.812), 20, np.int64(6), 18, 28), (np.float64(0.794), 20, np.int64(10), 14, 28), (np.float64(0.768), 20, np.int64(8), 18, 28), (np.float64(0.743), 20, np.int64(10), 10, 28), (np.float64(0.733), 20, np.int64(12), 10, 28)]
best at period 30: [(np.float64(0.399), 30, np.int64(26), 18, 18), (np.float64(0.385), 30, np.int64(24), 18, 18)]
fine [(np.float64(0.8761), np.float64(8.0), np.float64(15.0)), (np.float64(0.8736), np.float64(8.0), np.float64(16.0)), (np.float64(0.8691), np.float64(9.0), np.float64(14.0)), (np.float64(0.8634), np.float64(7.0), np.float64(17.0)), (np.float64(0.8532), np.float64(9.0), np.float64(13.0))]
cv [0.91 0.89 0.9 ]
[(np.float64(8.0), np.float64(1.37)), (np.float64(28.0), np.float64(0.52)), (np.float64(48.0), np.float64(1.76)), (np.float64(68.0), np.float64(1.77)), (np.float64(88.0), np.float64(0.59)), (np.float64(108.0), np.float64(1.46)), (np.float64(128.0), np.float64(1.36)), (np.float64(148.0), np.float64(1.35)), (np.float64(168.0), np.float64(0.15)), (np.float64(188.0), np.float64(0.28)), (np.float64(208.0), np.float64(1.43)), (np.float64(228.0), np.float64(1.38)), (np.float64(248.0), np.float64(1.15)), (np.float64(268
[... 5 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/r27.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/gao-2016/bodyimage.py'; s=open(p).read()
s=s.replace('''def sample(array, affine, mm, order=1''','''def best_start(fixed, moving, start, kind, fixed_mask, about, shrink, blur):
    """The best of nine coarse fits, from starts pitched by -15, 0 and 15 degrees and shifted by -25, 0 and 25 mm
    along z. The same fixed grid for every participant, so that no fit depends on how a header was positioned."""
    fits = []
    for pitch in (0.0, -0.26, 0.26):
        for dz in (0.0, -25.0, 25.0):
            C, Ci = np.eye(4), np.eye(4)
            C[:3, 3], Ci[:3, 3] = about, -np.asarray(about)
            M = start @ C @ rigid(np.array([0, 0, dz, pitch, 0, 0])) @ Ci
            try:
                fits.append(linear_register(fixed, moving, M, kind, fixed_mask, (shrink,), (blur,)))
            except RuntimeError:      # no overlap from this start
                continue
    return min(fits, key=lambda f: f[1])[0]


def sample(array, affine, mm, order=1''')
s=s.replace('''    epi2t1, mi1 = linear_register(fixed, to_sitk(t2, A2), np.eye(4), "rigid", wide, (3, 2, 1), (6, 3, 1))
''','''    middle = apply_affine(affine, np.argwhere(mask)).mean(0)
    rough = best_start(fixed, to_sitk(t2, A2), np.eye(4), "rigid", wide, middle, 4, 6)
    epi2t1, mi1 = linear_register(fixed, to_sitk(t2, A2), rough, "rigid", wide, (2, 1), (3, 1))
''')
s=s.replace('''    A, _ = linear_register(tfix, to_sitk(t2 * brain, A2), start, "affine", None, (4, 2), (6, 3))
''','''    rough = best_start(tfix, to_sitk(t2 * brain, A2), start, "affine", None, grid_mm(T.shape, TA)[Tm.ravel()].mean(0),
                       6, 6)
    A, _ = linear_register(tfix, to_sitk(t2 * brain, A2), rough, "affine", None, (4, 2), (6, 3))
''')
open(p,'w').write(s)
E
cd $TMPDIR/dev; cat > reg.py <<'E'
import sys,time,numpy as np; sys.path.insert(0,sys.argv[1]); import bodyimage as b, logging; logging.disable(20)
from concurrent.futures import ProcessPoolExecutor as P
F=b.list_files()
def go(s):
    b.sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    e,B=b.orthogonal(b.read_image(F,f"{s}/func/{s}_{b.TASK}_bold.nii.gz")); d=np.asarray(e.dataobj[...,:8],np.float32); t1=b.read_image(F,f"{s}/anat/{s}_T1w.nii.gz")
    t=time.time(); p,q,v=b.register(d.mean(3),B,t1); np.save(f"v_{s}.npy",v["t1"]); np.save(f"e_{s}.npy",v["epi"]); return s,round(time.time()-t),{k:round(float(x),2) for k,x in q.items()}
with P(4) as p:
    for r in p.map(go,["sub-27","sub-22","sub-01","sub-09"]): print(*r)
E
OMP_NUM_THREADS=1 v/bin/python reg.py $OLDPWD/entries/gao-2016 2>&1 | grep -v INFO
v/bin/python - <<'E'
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(2,5,figsize=(13,6))
for k,(f,st) in enumerate((("v_sub-27.npy",2),("e_sub-27.npy",3))):
    v=np.load(f)
    for j,z in enumerate((-24,5,40)): ax[k,j].imshow(v[:,:,int((z+72)/st)].T,origin="lower",cmap="gray")
    ax[k,3].imshow(v[int(102/st)].T,origin="lower",cmap="gray"); ax[k,4].imshow(v[:,int(128/st)].T,origin="lower",cmap="gray")
plt.savefig("r27b.png",dpi=50)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/r27b.png"
}
```

```
sub-27 40 {'r_template_affine': 0.29, 'r_template_nonlinear': 0.47, 'mi_epi_t1': 0.23, 'epi_mask_dice': 0.88, 'affine_scale': 0.91}
sub-22 36 {'r_template_affine': 0.53, 'r_template_nonlinear': 0.74, 'mi_epi_t1': 0.21, 'epi_mask_dice': 0.95, 'affine_scale': 0.89}
sub-01 35 {'r_template_affine': 0.52, 'r_template_nonlinear': 0.73, 'mi_epi_t1': 0.35, 'epi_mask_dice': 0.95, 'affine_scale': 0.87}
sub-09 37 {'r_template_affine': 0.51, 'r_template_nonlinear': 0.73, 'mi_epi_t1': 0.27, 'epi_mask_dice': 0.95, 'affine_scale': 0.86}
Shell cwd was reset to
```

Result: no output.

**Agent**

The EPI-to-T1 fit still fails for sub-27. The strong front-to-back shading in that EPI probably misleads mutual information, so I'll try correcting the EPI bias field before the fit.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > r27c.py <<'E'
import sys,time,numpy as np; sys.path.insert(0,sys.argv[1]); import bodyimage as b, SimpleITK as sitk
b.sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(4)
from scipy import ndimage
F=b.list_files(); s="sub-27"
e,B=b.orthogonal(b.read_image(F,f"{s}/func/{s}_{b.TASK}_bold.nii.gz")); m=np.asarray(e.dataobj[...,:8],np.float32).mean(3)
i,A=b.orthogonal(b.read_image(F,f"{s}/anat/{s}_T1w.nii.gz")); v=ndimage.gaussian_filter(np.asarray(i.dataobj,np.float32),.8)[::2,::2,::2]; A2=A@np.diag([2,2,2,1])
mask=b.epi_mask(m); print("mask vox",mask.sum()*36/1e3,"ml")
n4=sitk.N4BiasFieldCorrectionImageFilter(); n4.SetMaximumNumberOfIterations([40,40,30]); im=b.to_sitk(m+1,B); n4.Execute(im,sitk.Cast(b.to_sitk(mask,B),sitk.sitkUInt8)); mc=sitk.GetArrayFromImage(im/sitk.Exp(n4.GetLogBiasFieldAsImage(im))).T
c=b.apply_affine(B,np.argwhere(mask)).mean(0); print("centre",c)
mov=b.to_sitk(v,A2)
for name,x in (("raw",m),("n4",mc)):
  for dil in (2,None):
    w=None if dil is None else sitk.Cast(b.to_sitk(ndimage.binary_dilation(mask,iterations=dil),B),sitk.sitkUInt8)
    out=[]
    for pitch in (-.5,-.26,0,.26,.5):
      for dz in (-40,-20,0,20):
        C,Ci=np.eye(4),np.eye(4); C[:3,3]=c; Ci[:3,3]=-c
        try: M,q=b.linear_register(b.to_sitk(x,B),mov,C@b.rigid(np.array([0,0,dz,pitch,0,0]))@Ci,"rigid",w,(4,),(6,)); out.append((round(q,3),pitch,dz,b.apply_affine(M,c[None])[0].round()-c.round(),np.rad2deg(b.rigid_parameters(M)[3:]).round()))
        except RuntimeError as ex: pass
    out.sort(key=lambda o:o[0]); print(name,dil); [print("  ",*o) for o in out[:5]]
E
v/bin/python r27c.py $OLDPWD/entries/gao-2016; date -u
```

```
mask vox 1315.26 ml
centre [-1.44663236 -1.90133974 38.29675337]
raw 2
   -0.55 0.26 -20 [ -3.  15. -15.] [23. -2.  7.]
   -0.55 0.26 0 [ -3.  15. -15.] [23. -2.  6.]
   -0.536 0.5 -20 [ -6.  18. -15.] [27. -0.  0.]
   -0.535 0.5 0 [ -4.  17. -14.] [26. -1.  3.]
   -0.506 0 -20 [ -2.  13. -12.] [6. 2. 4.]
raw None
   -0.813 0.5 -20 [-1.  4. -3.] [ 9. -2.  2.]
   -0.813 0.5 0 [-1.  4. -3.] [ 9. -2.  2.]
   -0.812 0.26 -40 [-1.  4. -3.] [ 7. -2. -0.]
   -0.811 0 0 [-1.  4. -3.] [ 7. -1.  0.]
   -0.811 0 20 [-1.  4. -3.] [ 6. -1. -0.]
n4 2
   -0.626 0 0 [ 0.  0. -7.] [ 7.  2. -1.]
   -0.625 -0.26 -20 [ 1. -1. -7.] [ 5.  1. -1.]
   -0.625 0 -20 [ 1. -1. -7.] [ 6.  1. -1.]
   -0.624 -0.26 0 [ 1. -1. -7.] [ 5.  1. -1.]
   -0.62 0.26 0 [-1.  1. -7.] [12. -0.  1.]
[... 8 more lines not kept]
```

**Agent**

Bias-correcting the EPI fixes it: every start now converges to the same small shift. I'll build that in for all subjects, cut the starts to three pitches, and rerun the whole set.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/gao-2016/bodyimage.py'; s=open(p).read()
s=s.replace('''    """The best of nine coarse fits, from starts pitched by -15, 0 and 15 degrees and shifted by -25, 0 and 25 mm
    along z. The same fixed grid for every participant, so that no fit depends on how a header was positioned."""
    fits = []
    for pitch in (0.0, -0.26, 0.26):
        for dz in (0.0, -25.0, 25.0):
            C, Ci = np.eye(4), np.eye(4)
            C[:3, 3], Ci[:3, 3] = about, -np.asarray(about)
            M = start @ C @ rigid(np.array([0, 0, dz, pitch, 0, 0])) @ Ci
            try:
                fits.append(linear_register(fixed, moving, M, kind, fixed_mask, (shrink,), (blur,)))
            except RuntimeError:      # no overlap from this start
                continue
    return min(fits, key=lambda f: f[1])[0]
''','''    """The best of three coarse fits, from starts pitched by -15, 0 and 15 degrees, the same for everyone."""
    fits = []
    for pitch in (0.0, -0.26, 0.26):
        C, Ci = np.eye(4), np.eye(4)
        C[:3, 3], Ci[:3, 3] = about, -np.asarray(about)
        M = start @ C @ rigid(np.array([0, 0, 0, pitch, 0, 0])) @ Ci
        fits.append(linear_register(fixed, moving, M, kind, fixed_mask, (shrink,), (blur,)))
    return min(fits, key=lambda f: f[1])[0]


def unbias(array, affine, mask, shrink):
    """The image without its smooth intensity gradient (N4)."""
    n4 = sitk.N4BiasFieldCorrectionImageFilter()
    n4.SetMaximumNumberOfIterations([30, 30, 20])
    image = to_sitk(array + 1, affine)
    inside = sitk.Cast(to_sitk(mask, affine), sitk.sitkUInt8)
    n4.Execute(sitk.Shrink(image, [shrink] * 3), sitk.Shrink(inside, [shrink] * 3))
    return sitk.GetArrayFromImage(image / sitk.Exp(n4.GetLogBiasFieldAsImage(image))).T
''')
a=s.index("    # bias field\n"); z=s.index("    tfix = to_sitk(T, TA)")
s=s[:a]+"    t2 = unbias(t2, A2, brain, 2)\n"+s[z:]
s=s.replace('''    fixed = to_sitk(mean, affine)
    mask = epi_mask(mean)
''','''    mask = epi_mask(mean)
    fixed = to_sitk(unbias(mean, affine, mask, 1), affine)     # shading otherwise misleads the fit (sub-27)
''')
open(p,'w').write(s)
E
cd $TMPDIR/dev; mkdir -p old && mv p_*.pkl old01.pkl old/; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python all.py $OLDPWD/entries/gao-2016 2>&1 | grep -v INFO; date -u
```

```
sub-01 70 0.7276431617811151 0.951 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.17 0.6  0.94]
sub-02 71 0.7090789674228792 0.959 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.07 0.45 0.82]
sub-03 72 0.7146301956535548 0.958 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.17 1.29 1.91]
sub-04 70 0.7329892813402064 0.97 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.11 0.61 0.98]
sub-05 74 0.7469090372298953 0.957 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.13 0.37 0.58]
sub-06 75 0.7339851515117102 0.959 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.13 0.44 0.54]
sub-07 66 0.7250026923179828 0.961 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.09 0.25 0.38]
sub-08 65 0.7347468472770669 0.962 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.04 0.3  0.59]
sub-09 69 0.7291878682663986 0.949 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [1.17 4.31 4.75]
sub-10 67 0.7420959222781819 0.963 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.08 0.43 0.97]
sub-11 68 0.7381768654617817 0.963 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.08 0.62 0.71]
sub-12 69 0.7487720674750762 0.953 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.21 0.48 0.75]
sub-13 66 0.7350786393598202 0.957 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.23 0.43 0.88]
sub-14 66 0.7506149584920359 0.958 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.07 0.23 1.11]
sub-15 68 0.7021391686830923 0.963 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.07 0.32 0.55]
sub-16 66 0.718656172962917 0.96 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.26 0.67 2.32]
sub-19 65 0.7220052133159003 0.963 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.55 0.56 1.32]
sub-20 68 0.712620786410852 0.958 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.08 0.47 0.74]
sub-21 68 0.7284178718460373 0.965 (64, 64, 32, 280) (3.0, 3.0, 3.990000009536743, 2.0) [0.17 0.62 0.5 ]
sub-22 70
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/gao-2016/bodyimage.py <<'E'


def first_level(prepared, schedules):
    """Betas of one participant for every schedule, normalisation and processing reading.
    {(schedule, normalisation, processing): conditions x voxels, raw units}, with each normalisation's voxel mean
    and standard deviation over time, to express them as percent signal change or on z-scored time courses."""
    betas, scale = {}, {}
    for norm, Y in prepared["Y"].items():
        scale[norm] = Y.mean(0), Y.std(0)
        for name, onsets in schedules.items():
            betas[name, norm, "a"] = fit(Y, onsets)
            betas[name, norm, "b"] = fit(Y, onsets, prepared["motion"], True)
    return betas, scale


def reduce(files, participant, schedules):
    """What the notebook keeps of a participant: checks, betas, and the time courses as percent change."""
    r = prepare(files, participant)
    r["betas"], r["scale"] = first_level(r, schedules)
    Y = r.pop("Y")["nonlinear"]
    m = Y.mean(0)
    r["percent"] = np.where(m > 0, 100 * (Y / np.where(m > 0, m, 1) - 1), 0).astype(np.float16)
    r.pop("t1")
    return r


# --- schedule of the images -------------------------------------------------------------------------------------

def residual_maker(n, cutoff=128.0):
    H = np.column_stack([cosines(n, cutoff), np.ones(n)])
    return np.eye(n) - H @ np.linalg.pinv(H)


def free_blocks(onsets, duration, n):
    """One predictor per block, so that a schedule is judged on its timing alone, whatever each block showed."""
    return residual_maker(n) @ np.column_stack([predictors({"block": [o]}, n, duration=duration)[:, 0] for o in onsets])


def explained(X, y):
    return 1 - ((y - X @ (np.linalg.pinv(X) @ y)) ** 2).sum() / (y ** 2).sum()


# --- ROI statistics ---------------------------------------------------------------------------------------------

def mixed_anova(fat, thin, overweight):
    """2 (group, between) x 2 (condition, within) ANOVA on fat minus control and thin minus control.
    With two levels each F is a squared t. F and p of the group effect and of the interaction."""
    g = overweight.astype(bool)
    group = stats.ttest_ind(((fat + thin) / 2)[g], ((fat + thin) / 2)[~g])
    inter = stats.ttest_ind((fat - thin)[g], (fat - thin)[~g])
    return {"F_group": group.statistic ** 2, "p_group": group.pvalue,
            "F_inter": inter.statistic ** 2, "p_inter": inter.pvalue}


def simple_effect(fat, thin, overweight, group):
    """Fat against thin within one group: (i) paired t, 12 df; (ii) pooled error of the mixed ANOVA, 24 df."""
    d = fat - thin
    g = overweight.astype(bool)
    x = d[g] if group == "O-W" else d[~g]
    df = len(d) - 2
    pooled = np.sqrt((((d[g] - d[g].mean()) ** 2).sum() + ((d[~g] - d[~g].mean()) ** 2).sum()) / df)
    return {"diff": x.mean(), "p_i": stats.ttest_1samp(x, 0).pvalue,
            "p_ii": 2 * stats.t.sf(abs(x.mean() / (pooled / np.sqrt(len(x)))), df)}
E
cat > $TMPDIR/dev/a1.py <<'E'
import sys,glob,pickle,time,numpy as np,itertools; sys.path.insert(0,sys.argv[1]); import bodyimage as b
from concurrent.futures import ProcessPoolExecutor as P
F=b.list_files(); ev=b.read_table(F,"task-socialcomparison_events.tsv"); pt=b.read_table(F,"participants.tsv")
S={"file":b.block_onsets(ev),"paper":b.regular_onsets(ev)}
def go(p):
    r=pickle.load(open(p,"rb")); r["betas"],r["scale"]=b.first_level(r,S); Y=r.pop("Y")["nonlinear"]; m=Y.mean(0)
    r["percent"]=np.where(m>0,100*(Y/np.where(m>0,m,1)-1),0).astype(np.float16); r.pop("t1"); return r
if __name__=="__main__":
    t=time.time()
    with P(4) as p: rs=list(p.map(go,sorted(glob.glob("p_*.pkl"))))
    pickle.dump(rs,open("rs.pkl","wb"),4); print(time.time()-t)
E
cd $TMPDIR/dev; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python a1.py $OLDPWD/entries/gao-2016; ls -la rs.pkl; date -u
```

```
13.276849508285522
-rw-r--r-- 1 runner runner 1428715255 Dec 30 20:25 rs.pkl
Wed Dec 30 20:25:28 UTC 2026
Shell cwd was reset to
```

**Agent**

Now the group-level code. It evaluates every claim's criterion under every reading, so the record shows what the files give when taken as they are.

**Agent calls Bash**

```bash
cat >> entries/gao-2016/bodyimage.py <<'E'


# --- the claims' criteria, applied to one reading ----------------------------------------------------------------

# Peaks of S1 Table (O-W) and S2 Table (A-W), Talairach, for the regions that the criteria judge.
PEAKS = {
    ("O-W", "fat-control"): {
        "FFG": [(-40, -45, -17), (35, -51, -14)], "MOG": [(-33, -88, 8), (33, -85, 13)],
        "IOG": [(-32, -88, -5), (30, -88, -8)], "IPL": [(-33, -57, 48), (33, -56, 45)],
        "DLPFC": [(-48, 7, 36), (49, 4, 31)], "AMYG": [(-31, -4, -22), (30, -2, -22)]},
    ("O-W", "thin-control"): {
        "FFG": [(-40, -40, -13), (38, -37, -13)], "MOG": [(-32, -87, -1), (31, -81, 3)],
        "IOG": [(-32, -88, -5), (30, -87, -5)], "IPL": [(-33, -56, 52), (30, -56, 49)],
        "DLPFC": [(-48, 8, 30), (41, 21, 27)], "AMYG": [(-34, -2, -21), (30, -2, -20)]},
    ("A-W", "fat-control"): {
        "FFG": [(-40, -46, -18), (33, -33, -18)], "MOG": [(-39, -63, 6), (39, -63, 4)],
        "IOG": [(-39, -73, -3), (39, -73, -5)], "IPL": [(-33, -58, 47)],
        "DLPFC": [(48, 8, 31)], "AMYG": [(33, -4, -25)]},
    ("A-W", "thin-control"): {
        "DLPFC": [(-50, 6, 32), (53, 6, 32), (40, 29, 19)], "AMYG": [(-31, -2, -25), (28, -2, -24)]},
    ("A-W", "thin-fat"): {
        "MFC": [(0, 24, 43), (2, 22, 43)], "FFG": [(-30, -41, -12), (33, -33, -16)], "IPL": [(-30, -40, 39)],
        "IOG": [(-30, -86, -9)], "PCUN": [(-10, -59, 45)], "ACC": [(-4, 36, -6), (17, 39, -8)],
        "AMYG": [(-34, -7, -21), (30, -2, -25)]},
    ("O-W", "fat-thin"): {
        "SPL": [(-26, -64, 48), (30, -64, 48)], "PCUN": [(-22, -65, 37), (25, -61, 32)], "MFG46": [(47, 34, 22)]},
}
BONFERRONI = 0.003            # Methods: 0.05/16
FULL, PART, NO = "reproduced", "partially_reproduced", "not_reproduced"


def roi_criteria(fc, tc, ow):
    """Every ROI claim's criterion on one combination of readings. `fc`, `tc`: ROI -> 26 values of fat minus
    control and thin minus control. Returns {claim: outcome} and the ANOVA table."""
    ow = ow.astype(bool)
    A = pd.DataFrame({r: mixed_anova(fc[r], tc[r], ow) for r in ROIS}).T
    A["fat-thin O-W"] = [(fc[r] - tc[r])[ow].mean() for r in ROIS]
    A["fat-thin A-W"] = [(fc[r] - tc[r])[~ow].mean() for r in ROIS]
    A["group O-W minus A-W"] = [((fc[r] + tc[r]) / 2)[ow].mean() - ((fc[r] + tc[r]) / 2)[~ow].mean() for r in ROIS]
    out = {}
    direction = {r: fc[r][~ow].mean() > fc[r][ow].mean() and tc[r][~ow].mean() > tc[r][ow].mean() for r in ROIS}

    def grade(rois, p, good):
        strict = [good[r] and p[r] < BONFERRONI for r in rois]
        loose = [good[r] and p[r] < 0.05 for r in rois]
        return FULL if all(strict) else PART if any(strict) or all(loose) else NO

    out["roi-acc-group-effect"] = grade(["L_ACC", "R_ACC"], A.p_group, direction)
    larger = (A["fat-thin O-W"] > A["fat-thin A-W"]).to_dict()
    for claim, rois in {"roi-eba-interaction": ["L_EBA", "R_EBA"], "roi-fba-interaction": ["L_FBA", "R_FBA"],
                        "roi-right-ipl-interaction": ["R_IPL"], "roi-dlpfc-interaction": ["L_DLPFC", "R_DLPFC"],
                        "roi-left-amygdala-interaction": ["L_AMYG"], "roi-left-mpfc-interaction": ["L_MPFC"]}.items():
        out[claim] = grade(rois, A.p_inter, larger)
    nine = ["L_EBA", "R_EBA", "L_FBA", "R_FBA", "R_IPL", "L_DLPFC", "R_DLPFC", "L_AMYG", "L_MPFC"]
    best = lambda grades: min(grades, key=[FULL, PART, NO].index)
    aw = {r: simple_effect(fc[r], tc[r], ow, "A-W") for r in nine}
    fat = {r: simple_effect(fc[r], tc[r], ow, "O-W") for r in nine}
    grades = []
    for p in ("p_i", "p_ii"):
        k = sum(aw[r]["diff"] < 0 and aw[r][p] < BONFERRONI for r in nine)
        grades.append(FULL if k == 9 else PART if k >= 5 else NO)
    out["simple-average-weight-thin-over-fat"] = best(grades)
    grades = []
    for p in ("p_i", "p_ii"):
        k = sum(fat[r]["diff"] > 0 and fat[r][p] < BONFERRONI for r in ("L_EBA", "L_FBA"))
        grades.append([NO, PART, FULL][k])
    out["simple-overweight-fat-over-thin"] = best(grades)
    grades = []
    three = ["L_AMYG", "L_DLPFC", "R_DLPFC"]
    for p in ("p_i", "p_ii"):
        up, sig = sum(fat[r]["diff"] > 0 for r in three), any(fat[r][p] < BONFERRONI for r in three)
        grades.append(FULL if up == 3 and not sig else PART if up >= 2 else NO)
    out["overweight-amygdala-dlpfc-trend"] = best(grades)
    return out, A


def map_criteria(maps, radius, reading):
    """Every whole-brain claim's criterion on one reading. `maps`: (group, contrast) -> (t volume, surviving mask);
    contrasts fat-control, thin-control and fat-thin. reading "i": the ROI spheres; "ii": the tables' peaks."""
    def active(key, centre, sign=1, r=10):
        T, keep, _ = maps[key]
        return bool((keep & (T * sign > 0) & sphere(tal_to_mni(centre)[0], r)).any())

    def roi(key, name, sign=1):
        return [active(key, ROIS[f"{h}_{name}"], sign, radius) for h in "LR"]

    four = [(g, c) for g in ("O-W", "A-W") for c in ("fat-control", "thin-control")]
    half = lambda cells: FULL if all(cells) else PART if np.mean(cells) >= 0.5 else NO
    out = {}
    if reading == "i":
        out["wholebrain-perceptive-both-groups"] = half([x for k in four for x in (
            all(roi(k, "FBA")), any(roi(k, "EBA")), any(roi(k, "IPL")))])
        out["wholebrain-affective-both-groups"] = half([any(roi(k, n)) for k in four for n in ("DLPFC", "AMYG")])
        m = {k: roi(k, "MPFC") for k in four}
        on, absent = [m[k] for k in four if k != ("A-W", "fat-control")], not any(m["A-W", "fat-control"])
        out["wholebrain-mpfc-by-group"] = (FULL if absent and all(all(x) for x in on) else
                                           PART if absent and all(any(x) for x in on) else NO)
        k = ("A-W", "fat-thin")
        n = sum([any(roi(k, r, -1)) for r in ("MPFC", "FBA", "IPL", "EBA", "ACC", "AMYG")] + [roi(k, "DLPFC", -1)[1]])
    else:
        out["wholebrain-perceptive-both-groups"] = half([active(k, c) for k in four for r in ("FFG", "MOG", "IOG", "IPL")
                                                         for c in PEAKS[k].get(r, [])])
        out["wholebrain-affective-both-groups"] = half([any(active(k, c) for c in PEAKS[k][r])
                                                        for k in four for r in ("DLPFC", "AMYG")])
        n = sum(any(active(("A-W", "fat-thin"), c, -1) for c in v) for v in PEAKS["A-W", "thin-fat"].values())
    out["fig2-average-weight-thin-over-fat"] = FULL if n == 7 else PART if n >= 3 else NO
    P = PEAKS["O-W", "fat-thin"]
    k = ("O-W", "fat-thin")
    base = sum(active(k, c) for r in ("SPL", "PCUN") for c in P[r])
    n = base + max(active(k, ROIS["R_DLPFC"], 1, radius), active(k, P["MFG46"][0]))
    out["fig2-overweight-fat-over-thin"] = FULL if n == 5 else PART if n >= 2 else NO
    return out
E
cat > $TMPDIR/dev/a2.py <<'E'
import sys,pickle,time,numpy as np,pandas as pd; sys.path.insert(0,sys.argv[1]); import bodyimage as b
rs=pickle.load(open("rs.pkl","rb")); F=b.list_files(); ev=b.read_table(F,"task-socialcomparison_events.tsv"); pt=b.read_table(F,"participants.tsv").set_index("participant_id")
ow=np.array([pt.group[r["participant"]]=="overweight" for r in rs]); print(ow.sum(),(~ow).sum())
m3=b.template()[3][1]; mm=b.grid_mm(m3.shape,b.template()[3][2])[m3.ravel()]
good={}
for norm in("nonlinear","affine"):
    M=np.array([r["scale"][norm][0] for r in rs]); good[norm]=(M>0.3*np.median(M,1,keepdims=True)).all(0)&(np.array([r["scale"][norm][1] for r in rs])>0).all(0)
    print(norm,good[norm].sum(),len(good[norm]))
inroi={(n,R):{r:b.sphere(b.tal_to_mni(c)[0],R)[m3]&good[n] for r,c in b.ROIS.items()} for n in good for R in (10,5)}
print({r:(int(inroi["nonlinear",10][r].sum()),int(inroi["nonlinear",5][r].sum())) for r in b.ROIS})
def B(sc,n,p,scal): 
    return np.array([r["betas"][sc,n,p][:, good[n]]/(r["scale"][n][0 if scal=="percent" else 1][good[n]])*(100 if scal=="percent" else 1) for r in rs])
rows=[]; t=time.time(); pd.set_option("display.width",250)
for sc in("file","paper"):
  for n in good:
    vol=m3.copy(); vol[m3]=good[n]
    for p in "ab":
      for scal in("percent","z"):
        X=B(sc,n,p,scal); 
        for R in (10,5):
            fc={r:(X[:,0]-X[:,2])[:,i[good[n]]].mean(1) for r,i in inroi[n,R].items()}; tc={r:(X[:,1]-X[:,2])[:,i[good[n]]].mean(1) for r,i in inroi[n,R].items()}
            o,A=b.roi_criteria(fc,tc,ow); rows+=[(sc,n,p,scal,R,c,v) for c,v in o.items()]
            if n=="nonlinear" and p=="a" and scal=="percent" and R==10: print(sc); print(A.round(3).to_string())
        if scal=="percent":
            maps={(g,c):b.group_map(D[ow if g=="O-W" else ~ow],vol) for c,D in (("fat-control",X[:,0]-X[:,2]),("thin-control",X[:,1]-X[:,2]),("fat-thin",X[:,0]-X[:,1])) for g in("O-W","A-W")}
            print(sc,n,p,{k:(int((v[1]&(v[0]>0)).sum()),int((v[1]&(v[0]<0)).sum())) for k,v in maps.items()})
            for R in(10,5):
              for rd in("i","ii"): rows+=[(sc,n,p,rd,R,c,v) for c,v in b.map_criteria(maps,R,rd).items()]
D=pd.DataFrame(rows,columns="sched norm proc read R claim out".split()); D["out"]=D.out.str[:4]
print(D.groupby(["claim","sched","out"]).size().unstack(fill_value=0)); print(time.time()-t)
# recovered schedule
on=np.arange(8,556,20.); sel=(inroi["nonlinear",10]["L_EBA"]|inroi["nonlinear",10]["R_EBA"]); Rm=b.residual_maker(280)
E=np.array([Rm@r["percent"][:,sel].astype(float).mean(1) for r in rs]); E/=E.std(1,keepdims=True); y=E.mean(0); X=b.free_blocks(on,15,280); amp=np.linalg.pinv(X)@y
s=np.sort(amp); k=np.argmax(np.diff(s)); cut=(s[k]+s[k+1])/2; print("cut",cut,(amp>cut).sum(),(amp<=cut).sum())
sc={"body":on[amp>cut],"low":on[amp<=cut]}; g=good["nonlinear"]; vol=m3.copy(); vol[m3]=g
D=np.array([(lambda q:q[0]-q[1])(np.linalg.pinv(np.c_[b.predictors(sc,280,duration=15),np.ones(280)])@r["percent"][:,g].astype(np.float64)) for r in rs])
for name,q in(("O-W",ow),("A-W",~ow)):
    T,K,th=b.group_map(D[q],vol); print(name,"surv",(K&(T>0)).sum(),(K&(T<0)).sum(),round(th,2),{r:(bool((K&(T>0)&b.sphere(b.tal_to_mni(c)[0],10)).any()),round(float(D[q][:,inroi["nonlinear",10][r][g]].mean()),2)) for r,c in b.ROIS.items()})
from scipy import stats
for r in b.ROIS: 
    v=D[:,inroi["nonlinear",10][r][g]].mean(1); tt=stats.ttest_ind(v[ow],v[~ow]); print(r,"F",round(tt.statistic**2,2),"p",round(tt.pvalue,3),end="; ")
E
cd $TMPDIR/dev; v/bin/python a2.py $OLDPWD/entries/gao-2016; date -u
```

```
13 13
nonlinear 63564 69765
affine 60228 69765
{'L_MPFC': (155, 18), 'R_MPFC': (158, 18), 'L_IPL': (152, 20), 'R_IPL': (150, 17), 'L_EBA': (158, 20), 'R_EBA': (157, 20), 'L_FBA': (144, 19), 'R_FBA': (126, 18), 'L_DLPFC': (139, 20), 'R_DLPFC': (129, 20), 'L_ACC': (155, 18), 'R_ACC': (156, 21), 'L_AMYG': (147, 17), 'R_AMYG': (150, 18), 'L_INS': (151, 18), 'R_INS': (150, 18)}
file
         F_group  p_group  F_inter  p_inter  fat-thin O-W  fat-thin A-W  group O-W minus A-W
L_MPFC     0.200    0.658    0.005    0.944         0.002        -0.003                0.029
R_MPFC     0.634    0.434    0.243    0.627        -0.003         0.027                0.047
L_IPL     14.621    0.001    1.057    0.314        -0.064         0.010                0.198
R_IPL      2.776    0.109    0.348    0.561        -0.129        -0.089                0.105
L_EBA      1.334    0.259    0.635    0.433        -0.207        -0.152                0.072
R_EBA      0.254    0.619    0.587    0.451        -0.311        -0.240                0.037
L_FBA      0.828    0.372    0.965    0.336        -0.123        -0.049                0.050
R_FBA      0.880    0.358    0.214    0.648        -0.203        -0.166                0.069
L_DLPFC    1.928    0.178    0.000    0.990         0.039         0.040                0.096
R_DLPFC    0.083    0.775    0.118    0.735        -0.054        -0.084                0.026
L_ACC      0.802    0.379    0.202    0.658         0.040         0.065                0.045
R_ACC      0.755    0.394    0.347    0.561         0.038         0.066                0.044
L_AMYG     2.814    0.106    0.385    0.541        -0.037         0.009                0.158
R_AMYG     0.394    0.536    0.014    0.908         0.001         0.010                0.061
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > raw.py <<'E'
import sys,time,numpy as np; sys.path.insert(0,sys.argv[1]); import bodyimage as b
F=b.list_files(); ev=b.read_table(F,"task-socialcomparison_events.tsv"); t=time.time(); rows=[]
events=ev[ev.trial_type!="fixation"].onset.to_numpy(float)
for s in ["sub-05","sub-07","sub-10","sub-14","sub-24","sub-25"]:
    img=b.read_image(F,f"{s}/func/{s}_{b.TASK}_bold.nii.gz"); d=np.asarray(img.dataobj,np.float32); mm=b.grid_mm(d.shape[:3],img.affine)
    mean=d.mean(3).ravel(); br=mean>0.4*np.percentile(mean,97); c=mm[br]; lo,hi=np.percentile(c,1,0),np.percentile(c,99,0)
    # lateral back of the head: outer fifth in x, rear third in y, middle of z
    f=(mm-lo)/(hi-lo); box=br&((f[:,0]<.25)|(f[:,0]>.75))&(f[:,1]<.35)&(f[:,2]>.25)&(f[:,2]<.6)
    y=d.reshape(-1,280)[box].mean(0); y=b.residual_maker(280)@y; rows.append(y/y.std()); print(s,box.sum(),round(time.time()-t))
R=np.array(rows); print(np.corrcoef(R).round(2)); y=R.mean(0)
for n,(o,d) in {"events 14 s":(events,14),"30 s regular":(20+30.*np.arange(18),14),"20 s cycle":(8+20.*np.arange(28),15)}.items(): print(n,round(b.explained(b.free_blocks(o,d,280),y),3))
E
v/bin/python raw.py $OLDPWD/entries/gao-2016 &
cat > st.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,sys.argv[1]); import bodyimage as b
rs=pickle.load(open("rs.pkl","rb")); ev=b.read_table(b.list_files(),"task-socialcomparison_events.tsv")
m3=b.template()[3][1]; Rm=b.residual_maker(280); mk=lambda c,r=10:np.any([b.sphere(b.tal_to_mni(b.ROIS[h+c])[0],r)[m3] for h in("L_","R_")],0)
E=np.array([Rm@r["percent"][:,mk("EBA")].astype(float).mean(1) for r in rs]); E/=E.std(1,keepdims=True); y=E.mean(0)
on=b.block_onsets(ev)
q=[]
for k in np.arange(.3,1.51,.02):
    for s in np.arange(-60,61,2.):
        o={c:v*k+s for c,v in on.items()}; o={c:v[(v>-10)&(v<556)] for c,v in o.items()}
        if min(map(len,o.values()))==0: continue
        o={c:np.maximum(v,0) for c,v in o.items()}
        q.append((round(b.explained(Rm@b.predictors(o,280,duration=14*k),y),3),round(k,2),s))
q.sort(reverse=True); print("best stretch",q[:4]); 
D={c:v for c,v in on.items()}; print("as given",b.explained(Rm@b.predictors(D,280),y))
f=ev[ev.trial_type!="fixation"].onset.to_numpy(float)
XF,XC=b.free_blocks(f,14,280),b.free_blocks(8+20.*np.arange(28),15,280); PF,PC=[X@np.linalg.pinv(X) for X in(XF,XC)]
a=[]
for i,e in enumerate(E):
    o=np.delete(E,i,0).mean(0); r=np.corrcoef(e,o)[0,1]; null=np.array([np.corrcoef(np.roll(e,s),o)[0,1] for s in range(10,271)]); a.append((rs[i]["participant"],round(r,2),round((1+(null>=r).sum())/(1+len(null)),3),round(np.corrcoef(PF@o,e)[0,1],2),round(np.corrcoef(PC@o,e)[0,1],2)))
[print(*x) for x in a]
M=[r["motion"] for r in rs]; print("max |disp| mm from vol1",{r["participant"]:round(float(np.abs(m[:,:3]-m[0,:3]).max()),2) for r,m in zip(rs,M)}); print("deg",{r["participant"]:round(float(np.rad2deg(np.abs(m[:,3:]-m[0,3:]).max())),2) for r,m in zip(rs,M)})
s=((25.33-19.07)/((1.41**2+1.48**2)/13)**.5)**2; print("F BMI",s,"F NPSF",((2.19-1.43)/((.40**2+.41**2)/13)**.5)**2)
E
v/bin/python st.py $OLDPWD/entries/gao-2016 & wait; date -u
```

```
best stretch [(np.float64(0.213), np.float64(0.8), np.float64(-52.0)), (np.float64(0.21), np.float64(0.8), np.float64(-54.0)), (np.float64(0.198), np.float64(1.44), np.float64(-30.0)), (np.float64(0.191), np.float64(1.42), np.float64(-24.0))]
as given 0.05191132064117043
sub-01 0.71 0.004 0.37 0.7
sub-02 0.36 0.008 0.2 0.33
sub-03 0.21 0.034 0.12 0.17
sub-04 0.44 0.004 0.17 0.41
sub-05 0.68 0.004 0.47 0.65
sub-06 0.59 0.004 0.38 0.61
sub-07 0.79 0.004 0.45 0.81
sub-08 0.71 0.004 0.3 0.72
sub-09 0.27 0.004 0.16 0.26
sub-10 0.89 0.004 0.53 0.89
sub-11 0.43 0.008 0.31 0.47
sub-12 0.63 0.004 0.34 0.63
sub-13 0.55 0.004 0.21 0.53
sub-14 0.78 0.004 0.38 0.76
sub-15 0.72 0.004 0.42 0.72
sub-16 0.47 0.004 0.46 0.42
sub-19 0.19 0.031 0.14 0.13
sub-20 0.67 0.004 0.35 0.68
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/build.py <<'PYEOF'
import nbformat as nbf, sys
nb=nbf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}
C=nb.cells
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s,*tags): c=nbf.v4.new_code_cell(s.strip("\n")); c.metadata={"tags":list(tags)} if tags else {}; C.append(c)

md("""
# Reproducing Gao et al. (2016) from OpenNeuro ds000213

**Paper.** Gao X, Deng X, Wen X, She Y, Vinke PC, Chen H (2016). My Body Looks Like That Girl's: Body Mass
Index Modulates Brain Activity during Body Image Self-Reflection among Young Women. *PLOS ONE*.
[doi:10.1371/journal.pone.0164450](https://doi.org/10.1371/journal.pone.0164450). The claims file was written
from the full text in PubMed Central (PMC5072594) and its three supplements.

**Dataset.** [OPENNEURO:ds000213](https://openneuro.org/datasets/ds000213/versions/00002), snapshot 00002, DOI
10.18112/openneuro.ds000213.v00002. The paper cites no version. Snapshot 00002 is the most recent of the two
published ones; snapshot 00001 differs from it only in `CHANGES` and `dataset_description.json` (shown below). The
`id` (checksum) of every file read is printed in the data check.

**What stops the test.** The events file does not describe the images. The visual response that all 26
participants share follows blocks that start every 20 s, and the events file and the paper describe 18 blocks of
14 s, 30 s apart. No file says which blocks of the images showed fat, thin or scrambled pictures, so no
contrast of conditions can be formed. BMI and the questionnaire scores are not in the dataset either.

The analysis was still run in full, under every reading of the open details, with the events as deposited and
with the paper's schedule, so that what the files give when taken as they are can be seen. Those numbers are not
evidence about the paper. No random numbers are drawn anywhere.

| Claim | Status |
|---|---|
| table1-bmi, table1-npsf, table1-restrained-eating, table1-appearance-comparison, table1-no-other-differences | blocked: data missing |
| stimuli-ratings | blocked: data missing |
| wholebrain-perceptive-both-groups, wholebrain-affective-both-groups, wholebrain-mpfc-by-group | blocked: metadata insufficient (analysis run, shown) |
| fig2-average-weight-thin-over-fat, fig2-overweight-fat-over-thin | blocked: metadata insufficient (analysis run, shown) |
| roi-acc-group-effect, roi-eba-interaction, roi-fba-interaction, roi-right-ipl-interaction, roi-dlpfc-interaction, roi-left-amygdala-interaction, roi-left-mpfc-interaction | blocked: metadata insufficient (analysis run, shown) |
| simple-average-weight-thin-over-fat, simple-overweight-fat-over-thin, overweight-amygdala-dlpfc-trend | blocked: metadata insufficient (analysis run, shown) |
| table2-amygdala-mediation, table2-dlpfc-no-mediation, fig5-npsf-correlations, no-other-npsf-correlations | blocked: data missing |
""")
code("""
import os
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[name] = "1"          # four participants run side by side
import json
import logging
import time
import urllib.request
from concurrent.futures import ProcessPoolExecutor
from functools import partial

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import bodyimage as bi

logging.disable(logging.INFO)
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
""")
code("""
files = bi.list_files()
events = bi.read_table(files, "task-socialcomparison_events.tsv")
participants = bi.read_table(files, "participants.tsv").set_index("participant_id")
schedules = {"events file": bi.block_onsets(events), "paper": bi.regular_onsets(events)}

started = time.time()
with ProcessPoolExecutor(4) as pool:
    people = list(pool.map(partial(bi.reduce, files, schedules=schedules), participants.index))
print(f"{len(people)} participants of {bi.DATASET} snapshot {bi.SNAPSHOT} streamed and preprocessed "
      f"in {(time.time() - started) / 60:.1f} min")
""")
md("## Data check")
code("""
overweight = (participants.group == "overweight").to_numpy()
print("Participants by group:", participants.group.value_counts().to_dict(), "; gender:", participants.gender.unique().tolist())
print("Paper: 13 overweight and 13 average weight women.")
print("Functional images (x, y, z, volumes):", {p["shape"] for p in people}, "; voxel mm and TR s:",
      {tuple(round(z, 2) for z in p["zooms"]) for p in people})
print("Paper: 280 volumes of 32 slices, 3 x 3 mm in plane, 3 mm thick with a 0.99 mm gap, TR 2 s, so 560 s.")
print("Distinct functional images:", len({p["bold_id"] for p in people}), "; distinct anatomical images:", len({p["t1_id"] for p in people}))
g = np.corrcoef(np.array([p["global"] for p in people]))
print("Largest correlation between two participants' raw global time courses:", round(g[np.triu_indices(26, 1)].max(), 3))
print("Mean functional signal in the brain (arbitrary units), range over participants:",
      [round(float(f(p["scale"]["nonlinear"][0].mean() for p in people))) for f in (min, max)])

query = '{ snapshot(datasetId: "ds000213", tag: "00001") { files(recursive: true) { filename id directory } } }'
request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                 {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
first = {f["filename"]: f["id"] for f in json.load(urllib.request.urlopen(request))["data"]["snapshot"]["files"] if not f["directory"]}
print("Files that differ between snapshots 00001 and 00002:",
      [n for n in sorted(set(first) | set(files)) if first.get(n) != files.get(n, {}).get("id")])
print("\\nFiles read:")
for name in ("participants.tsv", "task-socialcomparison_events.tsv"):
    print(" ", name, files[name]["id"])
for p in people:
    print(" ", p["participant"], p["bold_id"], p["t1_id"])
""","sanity")
code("""
quality = pd.DataFrame([{"participant": p["participant"], "group": participants.group[p["participant"]],
                         "r with template, affine": p["r_template_affine"], "r, nonlinear": p["r_template_nonlinear"],
                         "EPI brain overlap (Dice)": p["epi_mask_dice"]} for p in people])
print(quality.round(3).to_string(index=False))
grid = bi.template()[3]
fig, axes = plt.subplots(3, 9, figsize=(14, 5))
for ax, p in zip(axes.flat, people):
    ax.imshow(p["epi"][:, :, 26].T, origin="lower", cmap="gray")
    ax.contour(grid[1][:, :, 26].T, [0.5], colors="tab:red", linewidths=0.7)
    ax.set_title(p["participant"], fontsize=8)
for ax in axes.flat:
    ax.axis("off")
fig.suptitle("Mean functional image of each participant in template space, with the template's brain outline")
plt.tight_layout()
plt.show()
""","sanity")
md("""
The images match the paper's description (counts, volumes, voxel size, TR), no recording is deposited twice, and every
participant's images reach the template: the correlation of each normalised T1 with the template and the overlap of the
functional brain mask with the template's are in the table, with no outlier.

### What the participants file holds
""")
code("""
import pandas as pd
import bodyimage as bi
files = bi.list_files()
table = bi.read_table(files, "participants.tsv")
print("Columns of participants.tsv:", table.columns.tolist())
other = [n for n in files if n.endswith((".tsv", ".csv", ".json", ".txt", ".xlsx")) or "phenotype" in n]
print("Every other table or sidecar in the snapshot:", other)
""","finding-no-behaviour")
md("""
Age, height, weight, BMI, NPS-F, DEBQ, PACS and STAI-T are in no file, nor are the picture ratings. The two `mriqc`
tables hold image quality measures.

### The events file against itself and the paper
""")
code("""
import numpy as np
import bodyimage as bi
events = bi.read_table(bi.list_files(), "task-socialcomparison_events.tsv")
blocks = events[events.trial_type != "fixation"]
print("Blocks:", blocks.trial_type.value_counts().to_dict(), "; onsets:", blocks.onset.tolist())
print("Seconds between block onsets:", np.diff(blocks.onset).astype(int).tolist())
end = events.onset + events.duration
gaps = [(int(a), int(b)) for a, b in zip(end[:-1], events.onset[1:]) if a != b]
print("Stretches with no event (start, end in s):", gaps)
print("Last event ends at", int(end.iloc[-1]), "s; the run has 280 volumes of 2 s, 560 s")
print("Paper: 20 s of rest, then 18 x (14 + 16) s =", 20 + 18 * 30, "s")
""","finding-events-gap")
md("""
The events file has a 40 s step after the block at 230 s where the paper has 30 s everywhere, so its later blocks come
10 s after the paper's schedule, and its last fixation ends 20 s after the last volume. The two schedules are
both run below, as "events file" and "paper".

### The schedule in the images

The next cell uses raw images, with no processing beyond a high-pass filter: the mean signal at the back and sides of the
brain, where pictures of bodies give a strong response, in six participants. Each schedule gets a free amplitude for every
block, so only its timing is judged, not its condition labels.
""")
code("""
import numpy as np
import bodyimage as bi
files = bi.list_files()
events = bi.read_table(files, "task-socialcomparison_events.tsv")
onsets = events[events.trial_type != "fixation"].onset.to_numpy(float)
rows = []
for s in ["sub-05", "sub-07", "sub-10", "sub-14", "sub-24", "sub-25"]:
    img = bi.read_image(files, f"{s}/func/{s}_task-socialcomparison_bold.nii.gz")
    data = np.asarray(img.dataobj, np.float32)
    mm, mean = bi.grid_mm(data.shape[:3], img.affine), data.mean(3).ravel()
    brain = mean > 0.4 * np.percentile(mean, 97)
    low, high = np.percentile(mm[brain], [1, 99], axis=0)
    x, y, z = ((mm - low) / (high - low)).T               # position within the brain, 0 to 1
    box = brain & (np.abs(x - 0.5) > 0.25) & (y < 0.35) & (z > 0.25) & (z < 0.6)
    course = bi.residual_maker(280) @ data.reshape(-1, 280)[box].mean(0)
    rows.append(course / course.std())
r = np.corrcoef(rows)[np.triu_indices(6, 1)]
print(f"Raw time courses correlate between participants: r {r.min():.2f} to {r.max():.2f}, so they saw one schedule")
for name, starts, duration in (("events file, 18 blocks of 14 s", onsets, 14),
                               ("paper, 18 blocks of 14 s every 30 s", 20 + 30.0 * np.arange(18), 14),
                               ("blocks of 15 s every 20 s from 8 s", 8 + 20.0 * np.arange(28), 15)):
    r2 = bi.explained(bi.free_blocks(starts, duration, 280), np.mean(rows, 0))
    print(f"{name:40s} explains {r2:.2f} of the shared signal")
""","finding-schedule")
md("""
The same in all 26 participants, after preprocessing, in the paper's EBA spheres (left and right, 10 mm radius). The period,
start and length of the blocks are found by a search over regular schedules, and checked by fitting the block amplitudes in one
half of the participants and predicting the other half.
""")
code("""
brain = bi.template()[3][1]
usable = {}
for norm in ("nonlinear", "affine"):
    m = np.array([p["scale"][norm][0] for p in people])
    usable[norm] = (m > 0.3 * np.median(m, 1, keepdims=True)).all(0)   # signal in every participant
    print(f"{norm}: {usable[norm].sum()} of {brain.sum()} brain voxels have signal in all 26 participants")
spheres = {(norm, radius): {r: bi.sphere(bi.tal_to_mni(c)[0], radius)[brain] & usable[norm] for r, c in bi.ROIS.items()}
           for norm in usable for radius in (10, 5)}
print("Voxels per ROI, radius 10 mm:", {r: int(v.sum()) for r, v in spheres["nonlinear", 10].items()})
print("Voxels per ROI, diameter 10 mm:", {r: int(v.sum()) for r, v in spheres["nonlinear", 5].items()})

N = 280
maker = bi.residual_maker(N)

def courses(roi):
    v = spheres["nonlinear", 10]["L_" + roi] | spheres["nonlinear", 10]["R_" + roi]
    y = np.array([maker @ p["percent"][:, v].astype(float).mean(1) for p in people])
    return y / y.std(1, keepdims=True)

eba = courses("EBA")
shared = eba.mean(0)
search = sorted(((bi.explained(bi.free_blocks(np.arange(s, 556, P), d, N), shared), P, s, d)
                 for P in range(16, 42, 2) for s in np.arange(0, P, 2.0) for d in (10, 12, 14, 16, 18) if d <= P), reverse=True)
print("\\nBest regular schedules (share of the EBA signal, period, start, block length in s):")
for q in search[:3]:
    print("  %.3f  period %d  start %d  length %d" % q)
q = next(q for q in search if q[1] == 30)
print("  best with the paper's period: %.3f  period %d  start %d  length %d" % q)
fine = max((bi.explained(bi.free_blocks(np.arange(s, 556, 20), d, N), shared), s, d) for s in np.arange(2.0, 15) for d in np.arange(10.0, 20))
print("Finer search at 20 s: share %.3f, start %.0f s, length %.0f s" % fine)
START, LENGTH = fine[1:]
cycle = np.arange(START, 556, 20)
given = events[events.trial_type != "fixation"].onset.to_numpy(float)
designs = {"events file": bi.free_blocks(given, 14, N), "paper": bi.free_blocks(20 + 30.0 * np.arange(18), 14, N),
           "20 s cycle": bi.free_blocks(cycle, LENGTH, N)}
project = {k: X @ np.linalg.pinv(X) for k, X in designs.items()}
print("\\nShare of the shared signal explained, and correlation of the course fitted in one half of the participants with the other half:")
a, b = eba[::2].mean(0), eba[1::2].mean(0)
for k, X in designs.items():
    print(f"  {k:12s} {X.shape[1]} blocks: {bi.explained(X, shared):.3f}; r = {np.corrcoef(project[k] @ a, b)[0, 1]:.2f}, {np.corrcoef(project[k] @ b, a)[0, 1]:.2f}")
print(f"  (the two halves themselves correlate at r = {np.corrcoef(a, b)[0, 1]:.2f})")
for roi in ("FBA", "IPL"):
    y = courses(roi).mean(0)
    print(f"  in {roi}:", {k: round(bi.explained(X, y), 2) for k, X in designs.items()})
three = lambda onsets, length=14.0: maker @ bi.predictors(onsets, N, duration=length)
print("\\nWith its three condition labels the events file explains", round(bi.explained(three(schedules["events file"]), shared), 3))
""","schedule")
code("""
# Could the events file be right up to a shift or a change of time scale?
fits = []
for k in np.arange(0.3, 1.51, 0.02):
    for s in np.arange(-60, 61, 2.0):
        moved = {c: v * k + s for c, v in schedules["events file"].items()}
        moved = {c: np.maximum(v[(v > -10) & (v < 556)], 0) for c, v in moved.items()}
        if min(len(v) for v in moved.values()):
            fits.append((bi.explained(three(moved, 14 * k), shared), k, s))
print("Best of %d shifts and stretches of the events file: share %.3f, stretch %.2f, shift %.0f s" % (len(fits), *max(fits)))

# Every participant: does she share the others' course, and which schedule predicts her from the others?
rows = []
for i, p in enumerate(people):
    others = np.delete(eba, i, 0).mean(0)
    r = np.corrcoef(eba[i], others)[0, 1]
    null = np.array([np.corrcoef(np.roll(eba[i], s), others)[0, 1] for s in range(10, 271)])
    rows.append({"participant": p["participant"], "r with others": r, "p (all time shifts)": (1 + (null >= r).sum()) / (1 + len(null)),
                 "predicted, events file": np.corrcoef(project["events file"] @ others, eba[i])[0, 1],
                 "predicted, 20 s cycle": np.corrcoef(project["20 s cycle"] @ others, eba[i])[0, 1]})
rows = pd.DataFrame(rows)
print(rows.round(3).to_string(index=False))
print("Largest p:", round(rows.iloc[:, 2].max(), 3), "; participants better predicted by the 20 s cycle:",
      int((rows.iloc[:, 4] > rows.iloc[:, 3]).sum()), "of 26")
""","schedule")
code("""
X = bi.free_blocks(cycle, LENGTH, N)
amplitude = np.linalg.pinv(X) @ shared
order = np.sort(amplitude)
k = np.argmax(np.diff(order))
cut = order[k:k + 2].mean()
strong = amplitude > cut
print("Amplitude of each 20 s cycle in EBA:", dict(zip(cycle.astype(int).tolist(), amplitude.round(2).tolist())))
print(f"Largest gap between amplitudes: {order[k]:.2f} to {order[k + 1]:.2f}; {strong.sum()} cycles above it and {(~strong).sum()} below")

t = np.arange(N) * bi.TR
fig, axes = plt.subplots(2, 1, figsize=(14, 5.5), sharex=True, sharey=True)
colours = {"fat": "tab:red", "thin": "tab:blue", "control": "tab:gray"}
for c, onsets in schedules["events file"].items():
    for j, o in enumerate(onsets):
        axes[0].axvspan(o, o + 14, color=colours[c], alpha=0.3, lw=0, label=c if j == 0 else None)
for j, (o, s) in enumerate(zip(cycle, strong)):
    axes[1].axvspan(o, o + LENGTH, color="tab:orange" if s else "tab:gray", alpha=0.3, lw=0)
axes[1].plot(t, X @ amplitude, color="tab:orange", lw=1.2, label="fit of the 20 s cycle")
for ax, title in zip(axes, ("Blocks of the events file", "Blocks every 20 s (orange: strong response, gray: weak)")):
    ax.plot(t, shared, color="black", lw=1, label="EBA, mean of 26 participants")
    ax.set_title(title, loc="left")
    ax.set_ylabel("signal (SD)")
    ax.legend(loc="upper right", ncol=4, fontsize=8)
axes[1].set_xlabel("time in the run (s)")
plt.tight_layout()
plt.show()
print("Range of the plotted signal:", shared.min().round(2), "to", shared.max().round(2))
""","schedule")
md("""
All 26 participants share one time course in the EBA, and it follows blocks of about 15 s that start every 20 s from
about 8 s. The deposited events do not explain it with any labels, nor after a shift or a stretch in time, and the paper's
schedule does no better. The images were therefore not recorded under the schedule of the events file or of the paper.
18 of the 28 cycles give a strong response, as pictures of bodies would, and 10 a weak one (two of these at the end of the run). Which of the
strong ones showed fat and which thin bodies is written nowhere, and the images cannot say.

### Head motion
""")
code("""
largest = pd.DataFrame([{"participant": p["participant"], "group": participants.group[p["participant"]],
                         "shift (mm)": np.abs(p["motion"][:, :3] - p["motion"][0, :3]).max(),
                         "rotation (deg)": np.rad2deg(np.abs(p["motion"][:, 3:] - p["motion"][0, 3:]).max()),
                         "largest step between volumes (mm)": np.abs(np.diff(p["motion"][:, :3], axis=0)).max()} for p in people])
over = largest[(largest["shift (mm)"] > 1) | (largest["rotation (deg)"] > 1)]
print("Largest displacement from the first volume over 1 mm or 1 degree, in any direction:")
print(over.round(2).to_string(index=False))
print("Median over the other participants (mm):", round(largest.drop(over.index)["shift (mm)"].median(), 2))
print("Paper: participants with head movement over 1 mm in any of six directions were excluded.")
""","finding-head-motion")
code("""
sidecar = json.loads(bi.read_bytes(files["task-socialcomparison_bold.json"]["url"]))
print("SliceTiming in the sidecar:", "SliceTiming" in sidecar, "; slice_code in the image headers:", {p["slice_code"] for p in people})
""","finding-slice-order")
md("""
## The fMRI analysis with the schedules as given

Processing and statistics follow the claims file (realignment, co-registration, normalisation, 6 mm smoothing, one predictor per condition,
random effects, FDR 0.05 and clusters of 10 voxels; 10 mm ROI spheres). The open details are run under every reading it names:
processing (a) without and (b) with high-pass filter and motion parameters; 10 mm as radius or diameter; percent signal change
or z-scored time courses. An affine-only normalisation, closer to BrainVoyager's Talairach transform, is added as a variant. The
tables below say what each criterion would give. They are not outcomes, since the conditions are not those of the images.

### Whole-brain maps

- *wholebrain-perceptive-both-groups*: in both groups, fat and thin bodies, each against control images, activate bilateral fusiform gyrus
  (FBA), superior and inferior parietal lobule, middle and inferior occipital gyrus (EBA) and precuneus.
- *wholebrain-affective-both-groups*: the same contrasts activate bilateral middle and inferior frontal gyrus, DLPFC, parahippocampal gyrus and amygdala.
- *wholebrain-mpfc-by-group*: MPFC is active for both contrasts in the overweight group, and only for thin bodies in the average weight group.
- *fig2-average-weight-thin-over-fat*: in the average weight group, thin bodies activate perceptive, affective and medial prefrontal regions more than fat bodies.
- *fig2-overweight-fat-over-thin*: in the overweight group, fat bodies activate bilateral superior parietal lobule, bilateral precuneus and right DLPFC more than thin bodies.
""")
code("""
def scaled(schedule, norm, proc, unit="percent"):
    use = usable[norm]
    return np.array([p["betas"][schedule, norm, proc][:, use] * (100 / p["scale"][norm][0][use] if unit == "percent" else 1 / p["scale"][norm][1][use])
                     for p in people])

def group_maps(schedule, norm, proc):
    beta = scaled(schedule, norm, proc)
    volume = brain.copy()
    volume[brain] = usable[norm]
    contrast = {"fat-control": beta[:, 0] - beta[:, 2], "thin-control": beta[:, 1] - beta[:, 2], "fat-thin": beta[:, 0] - beta[:, 1]}
    return {(g, c): bi.group_map(v[overweight if g == "O-W" else ~overweight], volume) for c, v in contrast.items() for g in ("O-W", "A-W")}

counts, graded = [], []
for schedule in schedules:
    for norm in usable:
        for proc in "ab":
            maps = group_maps(schedule, norm, proc)
            counts.append({"schedule": schedule, "normalisation": norm, "processing": proc,
                           **{f"{g} {c}": f"{(keep & (T > 0)).sum()} / {(keep & (T < 0)).sum()}" for (g, c), (T, keep, _) in maps.items()}})
            for reading, radius in (("i", 10), ("i", 5), ("ii", 10)):
                for claim, result in bi.map_criteria(maps, radius, reading).items():
                    graded.append({"claim": claim, "schedule": schedule, "normalisation": norm, "processing": proc,
                                   "reading": f"{reading}, sphere radius {radius}", "criterion gives": result})
print("Voxels of 27 mm3 that survive, positive / negative:")
print(pd.DataFrame(counts).to_string(index=False))
graded = pd.DataFrame(graded)
print("\\nWhat the criterion gives, number of combinations of readings:")
print(graded.groupby(["claim", "schedule", "criterion gives"]).size().unstack(fill_value=0).to_string())
""","claim:wholebrain-perceptive-both-groups","claim:wholebrain-affective-both-groups","claim:wholebrain-mpfc-by-group","claim:fig2-average-weight-thin-over-fat","claim:fig2-overweight-fat-over-thin")
md("""
**Result: blocked, metadata insufficient (all five whole-brain claims).** The condition of each block in the images is not known, so the
contrasts cannot be formed. With the events as deposited or on the paper's schedule, no combination of readings meets any of
the five criteria, even in part. In the average weight group no voxel survives for thin bodies against control under either schedule. This is what labels
unrelated to the images would give, and says nothing about the paper's maps.
""")
md("""
### ROI analysis

- *roi-acc-group-effect*: the average weight group activates left and right ACC more than the overweight group for both contrasts.
- *roi-eba-interaction*, *roi-fba-interaction*, *roi-right-ipl-interaction*, *roi-dlpfc-interaction*, *roi-left-amygdala-interaction*,
  *roi-left-mpfc-interaction*: group and condition interact, with a larger fat minus thin difference in the overweight group.
- *simple-average-weight-thin-over-fat*: within the average weight group, thin bodies activate all nine of these ROIs more than fat bodies.
- *simple-overweight-fat-over-thin*: within the overweight group, fat bodies activate left EBA and left FBA more than thin bodies.
- *overweight-amygdala-dlpfc-trend*: in the overweight group, left amygdala and bilateral DLPFC show only a trend towards fat above thin.
""")
code("""
graded = []
for schedule in schedules:
    for norm in usable:
        for proc in "ab":
            for unit in ("percent", "z"):
                beta = scaled(schedule, norm, proc, unit)
                for radius in (10, 5):
                    inside = {r: v[usable[norm]] for r, v in spheres[norm, radius].items()}
                    fat = {r: (beta[:, 0] - beta[:, 2])[:, v].mean(1) for r, v in inside.items()}
                    thin = {r: (beta[:, 1] - beta[:, 2])[:, v].mean(1) for r, v in inside.items()}
                    result, table = bi.roi_criteria(fat, thin, overweight)
                    graded += [{"claim": c, "schedule": schedule, "normalisation": norm, "processing": proc, "unit": unit, "radius": radius,
                                "criterion gives": v, "smallest interaction p": table.p_inter.min(), "ACC group p": max(table.p_group[["L_ACC", "R_ACC"]])}
                               for c, v in result.items()]
                    if (norm, proc, unit, radius) == ("nonlinear", "a", "percent", 10):
                        print(f"Schedule: {schedule}. Radius 10 mm, processing (a), percent signal change:")
                        print(table.round(3).to_string(), "\\n")
graded = pd.DataFrame(graded)
print("What the criterion gives, number of combinations of readings:")
print(graded.groupby(["claim", "schedule", "criterion gives"]).size().unstack(fill_value=0).to_string())
print("\\nOver all combinations, smallest interaction p in any of the 16 ROIs, and smallest value of the larger ACC group p:")
print(graded.groupby("schedule")[["smallest interaction p", "ACC group p"]].min().round(4).to_string())
""",*["claim:"+c for c in "roi-acc-group-effect roi-eba-interaction roi-fba-interaction roi-right-ipl-interaction roi-dlpfc-interaction roi-left-amygdala-interaction roi-left-mpfc-interaction simple-average-weight-thin-over-fat simple-overweight-fat-over-thin overweight-amygdala-dlpfc-trend".split()])
md("""
**Result: blocked, metadata insufficient (all ten ROI claims).** The fat and thin blocks of the images are not known, so fat minus control and thin
minus control cannot be measured. With the events as deposited or on the paper's schedule, no combination of readings meets the criterion for the ACC group effect,
any interaction, or either of the two simple effects, even in part. The trend claim, which asks only for signs and the absence of an effect, is met in part under some
combinations, as signs can be by chance.
""")
md("""
## What the images do hold: strong against weak blocks (exploratory)

This decides no outcome. The blocks with a strong EBA response are taken as pictures of bodies and the weak ones as the
scrambled images. That is an inference made here from the EBA itself, so the EBA result is circular; it
serves to show that the images and the processing carry a task response in both groups.
""")
code("""
use = usable["nonlinear"]
volume = brain.copy()
volume[brain] = use
design = np.column_stack([bi.predictors({"strong": cycle[strong], "weak": cycle[~strong]}, N, duration=LENGTH), np.ones(N)])
solve = np.linalg.pinv(design)
difference = np.array([(lambda b: b[0] - b[1])(solve @ p["percent"][:, use].astype(np.float64)) for p in people])
values = {r: difference[:, v[use]].mean(1) for r, v in spheres["nonlinear", 10].items()}
table = pd.DataFrame(index=bi.ROIS)
for g, who in (("O-W", overweight), ("A-W", ~overweight)):
    T, keep, limit = bi.group_map(difference[who], volume)
    print(f"{g}: {(keep & (T > 0)).sum()} voxels strong above weak, {(keep & (T < 0)).sum()} below, |t| > {limit:.2f}")
    table[f"{g} mean (%)"] = [values[r][who].mean() for r in bi.ROIS]
    table[f"{g} active"] = [bool((keep & (T > 0) & bi.sphere(bi.tal_to_mni(c)[0], 10)).any()) for c in bi.ROIS.values()]
test = {r: stats.ttest_ind(v[overweight], v[~overweight]) for r, v in values.items()}
table["group F(1,24)"] = [test[r].statistic ** 2 for r in bi.ROIS]
table["group p"] = [test[r].pvalue for r in bi.ROIS]
print(table.round(3).to_string())
""","exploratory")
md("""
Strong blocks activate bilateral EBA and FBA in both groups, so the images hold a task response of the kind the paper describes, and the
processing finds it once the timing is right. The left and right ACC are lower in the overweight than in the average weight group, the direction the paper
reports for its group effect, but neither passes the paper's threshold of 0.003. It is not a test of
that claim: the claim needs fat and thin apart, and the blocks were labelled here from the data.

## Behavioural claims

**Result: blocked, data missing (ten claims).** The five Table 1 claims need age, BMI or questionnaire scores, and `participants.tsv` holds only
gender and group. The two mediation claims and the two correlation claims need BMI or NPS-F, and also the fat minus thin responses, which are
blocked above. The claim on the picture ratings needs the ratings of 15 students who were not scanned. The paper names no other place
for these data, and the snapshot holds no other table of them.
""")
md("""
## Summary

All 25 claims are blocked.

| Claims | Outcome |
|---|---|
| Five Table 1 claims, stimuli-ratings | blocked: data missing |
| Five whole-brain claims | blocked: metadata insufficient |
| Ten ROI claims (group effect, interactions, simple effects, trend) | blocked: metadata insufficient |
| Two Table 2 claims, fig5-npsf-correlations, no-other-npsf-correlations | blocked: data missing |

**How the analysis differs from the paper's.** The paper used BrainVoyager QX 2.3 and its Talairach transform. Here realignment is a least squares
fit, registration uses SimpleITK and dipy with the ICBM152 template in nilearn, and the paper's coordinates are converted to MNI space
with the transform of Lancaster et al. (2007). The canonical response, the 128 s filter of reading (b) and the FDR procedure are standard choices.

**What was found about the dataset.**

- The events file does not describe the images. The response all participants share follows blocks every 20 s, not the 18 blocks, 30 s apart, of
  the events file and the paper. The order of the conditions in the images is not recorded anywhere.
- The events file disagrees with the paper after 244 s, leaves stretches without an event, and runs past the end of the images.
- BMI, age and the questionnaire scores, which half of the paper's findings rest on, are missing.
- Some participants moved by more than the 1 mm at which the paper excluded participants.
- The order in which slices were acquired is not given.

**Question for the paper's authors.** Which run is deposited, and what were the onset and condition of each of its blocks? With that list, and BMI and
NPS-F per participant, every fMRI claim could be tested on these images.
""")
for i,c in enumerate(C): c.id=f"cell-{i:02d}"
nbf.write(nb,sys.argv[1])
PYEOF
python $TMPDIR/dev/build.py entries/gao-2016/reproduce_gao_2016.ipynb
cat > entries/gao-2016/requirements.in <<'E'
dipy
matplotlib
nibabel
nilearn
numpy
pandas
scipy
SimpleITK
E
cat > entries/gao-2016/entry.yaml <<'E'
schema_version: 1
name: gao-2016
type: reproduction
title: Body image self-reflection in overweight and average weight women (Gao et al. 2016)
description: Tests the findings of Gao et al. (2016) on OpenNeuro ds000213, which holds one functional
  run and a T1 image of 13 overweight and 13 average weight women. The visual response in the
  images follows blocks every 20 s, which neither the events file nor the paper describes, so the
  conditions of the blocks are unknown and the fMRI claims are blocked. BMI and the questionnaire
  scores are not in the dataset. The full analysis is run with the events as given, and shown.
license: Apache-2.0
notebooks:
- path: reproduce_gao_2016.ipynb
  title: Reproducing Gao et al. (2016) from OpenNeuro ds000213
  runtime_minutes: 10
helpers:
- bodyimage.py
related:
- id: openneuro:ds000213/00002
  relation: uses_data
- id: doi:10.1371/journal.pone.0164450
  relation: reproduces
E
python tools/entry.py lock entries/gao-2016 2>&1 | tail -5; cat entries/gao-2016/entry.yaml | grep python
python tools/entry.py check entries/gao-2016 2>&1 | tail -20
python - <<'E'
import json; s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s['properties'].get('findings'))[:3000]); print(json.dumps(s['properties']['outcomes'])[:2500]); print(json.dumps(s.get('$defs',{}))[:2500])
E
date -u
```

```
wrote gao-2016/requirements.lock.txt (Python 3.13, with hashes)
python: "3.13"
0 error(s)
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.", "enum": ["data", "paper"]}, "severity": {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included. `none`: no problem, a check that passed, which attempts before pilot-20 could record and later ones may not (a check 
[... 3 more lines not kept]
```

**Agent**

The check passes with no errors. I'll fix one imprecise phrase and run the notebook from a clean environment, which takes about 10 minutes and is the needed end-to-end test.

**Agent calls Bash**

```bash
sed -i "s/BMI, age and the questionnaire scores, which half of the paper's findings rest on, are missing./BMI, age, the questionnaire scores and the picture ratings, which 10 of the 25 claims rest on, are missing./" $TMPDIR/dev/build.py && python $TMPDIR/dev/build.py entries/gao-2016/reproduce_gao_2016.ipynb && (time python tools/entry.py all entries/gao-2016) 2>&1 | tail -25; date -u
cat > $TMPDIR/dev/show.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for c in nb.cells:
    if c.cell_type!="code": continue
    print("#####",c.id,c.metadata.get("tags"))
    for o in c.outputs:
        if o.output_type=="stream": print(("[stderr] " if o.name=="stderr" else "")+o.text)
        elif "text" in str(o.get("data",{}).keys()): print(o.data.get("text/plain"))
E
python $TMPDIR/dev/show.py executed/gao-2016/reproduce_gao_2016.ipynb
```

```
Installed kernelspec registry-gao-2016 in executed/gao-2016/.venv/share/jupyter/kernels/registry-gao-2016
0 error(s)
pass  reproduce_gao_2016.ipynb  (541 s)

real	9m13.679s
user	28m20.104s
sys	0m29.862s
Wed Dec 30 20:38:42 UTC 2026
##### cell-01 None
##### cell-02 None
[stderr] executed/gao-2016/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
  from .autonotebook import tqdm as notebook_tqdm

[stderr] executed/gao-2016/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
  from .autonotebook import tqdm as notebook_tqdm

[stderr] executed/gao-2016/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
  from .autonotebook import tqdm as notebook_tqdm

[stderr] executed/gao-2016/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/dev/build.py"; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''    os.environ[name] = "1"          # four participants run side by side
''','''    os.environ[name] = "1"          # four participants run side by side
os.environ["PYTHONWARNINGS"] = "ignore:IProgress not found"     # a progress bar notice, in the workers
''')
r('''about 8 s. The deposited events do not explain it with any labels, nor after a shift or a stretch in time, and the paper's
schedule does no better. The images were therefore not recorded under the schedule of the events file or of the paper.
18 of the 28 cycles give a strong response, as pictures of bodies would, and 10 a weak one (two of these at the end of the run). Which of the
strong ones showed fat and which thin bodies is written nowhere, and the images cannot say.''','''about 8 s, which explain 88% of it and predict one half of the participants from the other as well as the halves predict each other.
The blocks of the events file explain 30% even with a free amplitude for each, which allows any condition labels, and those of the paper 26%.
No shift or stretch of the events file in time explains more than 21% with its labels; a wrong repetition time would be such a stretch.
In 24 of 26 participants the 20 s cycle predicts the time course better than the events file; the other two (sub-16, sub-19) are near even.
18 of the 28 cycles give a strong response, as pictures of bodies would, and 10 a weak one (two of these at the end of the run), where the
events file and the paper have only 12 blocks of bodies. The images were therefore not recorded under the schedule of the events file or of the paper.
Which of the strong blocks showed fat and which thin bodies is written nowhere, and the images cannot say.''')
open(p,"w").write(s)
E
python $TMPDIR/dev/build.py entries/gao-2016/reproduce_gao_2016.ipynb
cat > entries/gao-2016/README.md <<'E'
# Gao et al. (2016) from OpenNeuro ds000213

Tests the findings of [Gao et al. (2016)](https://doi.org/10.1371/journal.pone.0164450) on
[OPENNEURO:ds000213](https://openneuro.org/datasets/ds000213/versions/00002), snapshot 00002, which
holds one functional run and a T1 image of 13 overweight and 13 average weight women.

| Claims | Outcome |
|---|---|
| Whole-brain maps (five claims) | Blocked: metadata insufficient |
| ROI group effect, interactions, simple effects and trend (ten claims) | Blocked: metadata insufficient |
| Table 1, group characteristics (five claims) | Blocked: data missing |
| Ratings of the pictures | Blocked: data missing |
| Mediation and correlations with body dissatisfaction (four claims) | Blocked: data missing |

The events file does not describe the images. All 26 participants share a visual time course that
follows blocks of about 15 s every 20 s. The events file and the paper describe 18 blocks of 14 s,
30 s apart. The conditions of the blocks in the images are not recorded, so fat, thin and control
cannot be compared. This is a statement about the deposited files, not about the paper's findings.

Checks made: counts of participants, volumes, voxel size and repetition time against the paper;
that no recording is deposited twice; that every participant's images reach the template; the
schedule in the images against the events file, in raw and in preprocessed data; head motion.

- `reproduce_gao_2016.ipynb`: the checks, the full analysis with the events as given under every
  reading of the open details, and an exploratory contrast of strong and weak blocks. It takes about
  ten minutes.
- `bodyimage.py`: streaming, preprocessing (realignment, registration, smoothing), first-level
  models, group maps, ROI statistics and the claims' criteria. Other notebooks on this dataset can
  import it.

The attempt record is [`attempts/gao-2016-01.yaml`](../../attempts/gao-2016-01.yaml).
E
cat > $TMPDIR/dev/rec.py <<'E'
import textwrap
W=lambda t,i: textwrap.fill(" ".join(t.split()),100-i,break_long_words=False,break_on_hyphens=False).replace("\n","\n"+" "*i)
L=[]
L.append('''schema_version: 3
id: gao-2016-01
datasets:
- archive: openneuro
  id: ds000213
  version: "00002"
  doi: 10.18112/openneuro.ds000213.v00002
  relation: primary
paper: doi:10.1371/journal.pone.0164450
date: 2026-12-30
entry: gao-2016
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
    url: https://github.com/encorescience/encore-registry/actions/runs/52824820678
outcomes:''')
def out(c,by,cell,notes,dev=()):
    L.append(f"- claim: {c}\n  outcome: blocked\n  blocked_by: {by}\n  notebook: reproduce_gao_2016.ipynb\n  output: {cell}\n  notes: >-\n    {W(notes,4)}")
    if dev:
        L.append("  deviations:")
        for d in dev: L.append(f"  - >-\n    {W(d,4)}")
nb="finding-no-behaviour"
miss="participants.tsv holds only participant_id, gender and group, and no other file of the snapshot has {}. The paper names no other place for these data."
out("table1-bmi","data_missing",nb,miss.format("height, weight or BMI")+" The group labels give 13 overweight and 13 average weight women, as in the paper.")
out("table1-npsf","data_missing",nb,miss.format("NPS-F scores"))
out("table1-restrained-eating","data_missing",nb,miss.format("DEBQ scores"))
out("table1-appearance-comparison","data_missing",nb,miss.format("PACS scores"))
out("table1-no-other-differences","data_missing",nb,miss.format("age, DEBQ or STAI-T scores"))
out("stimuli-ratings","data_missing",nb,"The ratings of 15 students who were not scanned are not in the snapshot, nor are the pictures. The paper names no other place for them.")
why='''The condition of each block in the images is not known. The visual response shared by all 26 participants follows blocks of about 15 s every 20 s (88% of the EBA signal), not the 18 blocks of the events file (30% with a free amplitude per block, 5% with its condition labels), and no file gives the order of conditions in the images (cells finding-schedule and schedule). The analysis was run all the same, with the events as deposited and with the paper's regular schedule. '''
devw=["BrainVoyager QX was not used. Realignment is a least squares fit, registration uses SimpleITK and dipy to the ICBM152 template in nilearn, and Talairach coordinates are converted to MNI with the inverse of the pooled transform of Lancaster et al. (2007). An affine-only normalisation is shown as a variant.",
"Details the paper does not give take standard choices, a canonical response of two gamma functions, a 128 s cosine filter in reading (b), and Benjamini-Hochberg FDR in the brain mask."]
short=["Processing as in wholebrain-perceptive-both-groups."]
wb="Under 12 combinations of readings for each schedule (normalisation, processing, region reading) the criterion is never met, even in part. "
out("wholebrain-perceptive-both-groups","metadata_insufficient","claim:wholebrain-perceptive-both-groups",why+wb+"In the average weight group no voxel survives for thin against control under either schedule. An exploratory contrast of the 18 strong with the 10 weak blocks, labelled from the EBA itself, activates bilateral EBA and FBA in both groups, so the images do hold a task response.",devw)
out("wholebrain-affective-both-groups","metadata_insufficient","claim:wholebrain-affective-both-groups",why+wb,short)
out("wholebrain-mpfc-by-group","metadata_insufficient","claim:wholebrain-mpfc-by-group",why+"Under 8 combinations of readings for each schedule the criterion is never met, even in part.",short)
out("fig2-average-weight-thin-over-fat","metadata_insufficient","claim:fig2-average-weight-thin-over-fat",why+wb+"With the events as deposited and processing (a), 275 voxels show thin above fat in this group, too few of them in the listed regions to meet even the partial criterion.",short)
out("fig2-overweight-fat-over-thin","metadata_insufficient","claim:fig2-overweight-fat-over-thin",why+wb+"No voxel shows fat above thin in this group in any combination.",short)
roi="Under 16 combinations of readings for each schedule (normalisation, processing, scaling, radius) the criterion is never met, even in part. "
main="With the main readings (radius 10 mm, processing (a), percent signal change) and the events as deposited, "
devr=["Processing as in wholebrain-perceptive-both-groups. Voxels of a sphere without signal in every participant are left out."]
out("roi-acc-group-effect","metadata_insufficient","claim:roi-acc-group-effect",why+roi+main+"F(1,24) is 0.80 (left) and 0.76 (right), with the overweight group nominally higher. In the exploratory contrast of strong and weak blocks the overweight group is lower, the paper's direction (left F = 7.98, p = 0.009; right F = 3.67, p = 0.067), short of the paper's threshold of 0.003; this does not separate fat from thin and is not a test of the claim.",devr)
sh="Blocked for the reason given in roi-acc-group-effect, the conditions of the blocks in the images are not known. With the events as deposited or on the paper's schedule, none of the 16 combinations of readings for each meets the criterion, even in part. "
for c,t in (("roi-eba-interaction","the interaction has F(1,24) = 0.64 (left) and 0.59 (right)."),("roi-fba-interaction","the interaction has F(1,24) = 0.97 (left) and 0.21 (right)."),("roi-right-ipl-interaction","the interaction has F(1,24) = 0.35 in right IPL and 1.06 in left IPL."),("roi-dlpfc-interaction","the interaction has F(1,24) = 0.00 (left) and 0.12 (right)."),("roi-left-amygdala-interaction","the interaction has F(1,24) = 0.39 in the left and 0.01 in the right amygdala."),("roi-left-mpfc-interaction","the interaction has F(1,24) = 0.01 in left and 0.24 in right MPFC.")):
    out(c,"metadata_insufficient","claim:"+c,sh+main+t,devr)
out("simple-average-weight-thin-over-fat","metadata_insufficient","claim:simple-average-weight-thin-over-fat",sh+"Both error terms were run.",devr)
out("simple-overweight-fat-over-thin","metadata_insufficient","claim:simple-overweight-fat-over-thin",sh+main+"the fat minus thin difference in this group is negative in left EBA (-0.21%) and left FBA (-0.12%).",devr)
out("overweight-amygdala-dlpfc-trend","metadata_insufficient","claim:overweight-amygdala-dlpfc-trend","Blocked for the reason given in roi-acc-group-effect, the conditions of the blocks in the images are not known. The criterion asks for signs and for no significant effect, so it can be met by chance; it is met in part in 8 of 16 combinations with the events as deposited and 4 of 16 on the paper's schedule, and never in full.",devr)
b2=" The fat minus thin response it also needs is blocked, as the conditions of the blocks in the images are not known (roi-acc-group-effect)."
out("table2-amygdala-mediation","data_missing",nb,miss.format("BMI or NPS-F")+b2)
out("table2-dlpfc-no-mediation","data_missing",nb,miss.format("BMI or NPS-F")+b2)
out("fig5-npsf-correlations","data_missing",nb,miss.format("NPS-F scores")+b2)
out("no-other-npsf-correlations","data_missing",nb,miss.format("NPS-F scores")+b2)
L.append("findings:")
def f(kind,st,sev=None,cell=None,about=None,ver=False):
    x=f"- kind: {kind}\n"
    if about: x+=f"  about: {about}\n"
    if sev: x+=f"  severity: {sev}\n"
    x+=f"  statement: >-\n    {W(st,4)}"
    if cell: x+=f"\n  notebook: reproduce_gao_2016.ipynb\n  output: {cell}"
    if ver: x+='\n  versions:\n  - "00001"\n  - "00002"'
    L.append(x)
f("metadata_error","The events file does not describe the images. The visual response that all 26 participants share follows blocks of about 15 s that start every 20 s from about 8 s, with 18 strong and 10 weak responses. The events file has 18 blocks of 14 s, 30 s apart, 12 of them bodies, as the paper does. In raw images of six participants, with a free amplitude for every block, the 20 s cycle explains 0.59 of the shared signal, the events file 0.33 and the paper's schedule 0.18; in the preprocessed EBA of all 26, 0.88, 0.30 and 0.26. No shift or stretch in time of the events file explains more than 0.21 with its labels. An analysis that uses the events file compares conditions that were not shown at those times. The onsets and conditions of the blocks in the images are recorded nowhere. The files cannot say whether the wrong run or the wrong events file was deposited. The images and the events file are the same in snapshot 00001.","critical","finding-schedule",ver=True)
f("data_missing","BMI, age, height and weight, the questionnaire scores (NPS-F, DEBQ, PACS, STAI-T) and the ratings of the pictures are not in the dataset; participants.tsv holds only gender and group. 10 of the 25 claims need them, among them the mediation by body dissatisfaction.","major",nb,ver=True)
f("metadata_error","The events file disagrees with itself and the paper. The step between block onsets is 40 s after the block at 230 s and 30 s everywhere else, so the ten later blocks are 10 s later than in the paper's design; 260 to 270 s and 554 to 560 s have no event; and the last fixation ends at 580 s, where the run ends at 560 s.","major","finding-events-gap",ver=True)
f("other","Five participants moved by more than the paper's exclusion limit of 1 mm in any of six directions, by this attempt's realignment. sub-09 shifts by up to 2.8 mm and 3.3 degrees from the first volume, sub-03, sub-16 and sub-28 by 1.2 to 1.3 mm, and sub-19 turns by 1.2 degrees. The paper says such participants were excluded.","minor","finding-head-motion","data",True)
f("metadata_insufficient","The order in which slices were acquired is not given, in the sidecar (no SliceTiming) or the image headers (slice_code 0). The paper says only that it was interleaved.","minor","finding-slice-order",ver=True)
f("methods_unavailable","Question for the authors. Which run is deposited, and what were the onset and condition of each of its blocks? The paper gives the design (18 blocks of 14 s with 16 s of fixation, in a Latin square) but not the order of the blocks. It also does not say whether the 10 mm of the ROI spheres is a radius or a diameter, whether the time courses were high-pass filtered, and whether head motion was in the model. None of these three decided an outcome here.")
f("paper_inconsistency","Table 1 prints F = 35.84 for BMI and F = 771.10 for NPS-F. The means, standard deviations and group sizes in the same rows give about 121.9 and 22.9.")
open("attempts/gao-2016-01.yaml","w").write("\n".join(L)+"\n")
E
python $TMPDIR/dev/rec.py; grep -nE "rather|—|–" attempts/gao-2016-01.yaml entries/gao-2016/*.md entries/gao-2016/*.py entries/gao-2016/*.ipynb; python tools/entry.py check entries/gao-2016 | tail; python -c "
import yaml;d=yaml.safe_load(open('attempts/gao-2016-01.yaml'));c=yaml.safe_load(open('claims/gao-2016.yaml'));print(len(d['outcomes']),len(c['claims']),[f['kind'] for f in d['findings']])"
git status --short | head
(time python tools/entry.py all entries/gao-2016) 2>&1 | tail -6; python $TMPDIR/dev/show.py executed/gao-2016/reproduce_gao_2016.ipynb > $TMPDIR/dev/out2.txt; grep -c stderr $TMPDIR/dev/out2.txt; grep -E "explains|share|better predicted|cycles above|streamed|survive|^ +(events file|paper) +0" $TMPDIR/dev/out2.txt; python tools/entry.py handover entries/gao-2016; ls executed/gao-2016/handover; date -u
```

```
0 error(s)
25 25 ['metadata_error', 'data_missing', 'metadata_error', 'other', 'metadata_insufficient', 'methods_unavailable', 'paper_inconsistency']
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
0 error(s)
pass  reproduce_gao_2016.ipynb  (526 s)

real	8m59.494s
user	28m33.954s
sys	0m28.635s
4
26 participants of ds000213 snapshot 00002 streamed and preprocessed in 7.8 min
[... 16 more lines not kept]
```

**Agent**

The final clean run passes and the numbers match the record. Last, I'll check the key figure and which files changed.

**Agent calls Bash**

```bash
python - <<'E'
import nbformat,base64,os
nb=nbformat.read("executed/gao-2016/reproduce_gao_2016.ipynb",4);i=0
for c in nb.cells:
    for o in c.get("outputs",[]):
        if "image/png" in o.get("data",{}): open(os.environ["TMPDIR"]+f"/dev/fig{i}.png","wb").write(base64.b64decode(o.data["image/png"])); i+=1
print(i)
E
git status --short -- entries attempts claims questions docs tools
```

```
2
?? attempts/gao-2016-01.yaml
?? entries/gao-2016/
```

**Agent calls Bash**

```bash
rm -f $TMPDIR/dev/*.pkl $TMPDIR/dev/*.npy $TMPDIR/dev/*.npz; rm -rf $TMPDIR/dev/old; date -u
```

```
Wed Dec 30 20:49:24 UTC 2026
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig1.png"
}
```

Result: no output.

**Agent**

# Report: gao-2016 on OPENNEURO:ds000213, snapshot 00002

All 25 claims are blocked. The deposited events file does not match the images, and BMI and the questionnaire scores are not in the dataset. The entry passes its checks with 0 errors and runs from a clean environment. The handover package is built.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `table1-bmi`, `table1-npsf`, `table1-restrained-eating`, `table1-appearance-comparison`, `table1-no-other-differences` | blocked, `data_missing` |
| `stimuli-ratings` | blocked, `data_missing` |
| `wholebrain-perceptive-both-groups`, `wholebrain-affective-both-groups`, `wholebrain-mpfc-by-group` | blocked, `metadata_insufficient` |
| `fig2-average-weight-thin-over-fat`, `fig2-overweight-fat-over-thin` | blocked, `metadata_insufficient` |
| `roi-acc-group-effect`; the six `roi-*-interaction` claims (EBA, FBA, right IPL, DLPFC, left amygdala, left MPFC) | blocked, `metadata_insufficient` |
| `simple-average-weight-thin-over-fat`, `simple-overweight-fat-over-thin`, `overweight-amygdala-dlpfc-trend` | blocked, `metadata_insufficient` |
| `table2-amygdala-mediation`, `table2-dlpfc-no-mediation`, `fig5-npsf-correlations`, `no-other-npsf-correlations` | blocked, `data_missing` |

I still ran the full fMRI analysis on all 26 women under every reading in the claims file. I used both the events file as deposited and the paper's regular 30 s schedule. No criterion was met in full. Only the trend claim was met in part, in 12 of 32 combinations; it asks only for signs and no significant effect, so chance can produce that. These numbers are shown in the notebook, but they are not evidence about the paper.

## 2. What was found

**About the dataset**
1. **Critical: the events file does not describe the images.** All 26 women share a visual response that follows blocks of about 15 s, starting every 20 s. The events file and the paper have 18 blocks of 14 s, about 30 s apart.
   - **Share of the EBA (body-selective visual area) signal explained:** 88% for the 20 s cycle, 30% for the events file and 26% for the paper's schedule. Each block had its own free amplitude.
   - **Raw images of six participants:** the same order holds, at 59%, 33% and 18%.
   - **Shifting or stretching the events file:** never explains more than 21% with its labels.
   - **Block count:** 18 blocks give a strong response, but the paper has only 12 blocks of bodies.
   - The order of conditions in the images is recorded nowhere.
2. **Major:** age, BMI, all questionnaire scores and the picture ratings are missing. Ten claims need them.
3. **Major:** the events file is inconsistent. It has a 40 s step after the block at 230 s, two stretches with no event, and an end at 580 s in a 560 s run.
4. **Minor:** five participants moved more than the paper's 1 mm exclusion limit, by my realignment. The largest is sub-09, at 2.8 mm.
5. **Minor:** slice order is not given.

The images do hold a task response. In an exploratory contrast of strong against weak blocks, both groups activate bilateral EBA and FBA. The EBA part is circular, because I labelled the blocks from the EBA itself.

**About the paper:** the F values printed in Table 1 for BMI (35.84) and NPS-F (771.10) do not follow from the printed means and SDs, which give about 121.9 and 22.9.

**Assumptions:** no outcome rests on one. Standard choices, such as the template, the Talairach conversion, the 128 s filter and the response function, are recorded as deviations.

**Questions for the paper's authors**
- Which run was deposited, and what were the onset and condition of each block?
- Is the 10 mm ROI size a radius or a diameter?
- Were high-pass filtering and motion regressors used?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **Labels that are present but wrong.** The protocol does not say whether to block a claim or call it `not_reproduced` when the analysis runs but the labels are shown to be wrong. I blocked with `metadata_insufficient` and showed the results.
2. **fMRI clock check.** Step 2 gives clock checks for spikes and continuous sessions, but none for block-design fMRI. I compared time courses between participants and tested schedules with a free amplitude per block. I suggest adding this.
3. **Two reasons for one block.** The mediation and correlation claims lack scores and also depend on blocked ROI claims. I gave `data_missing` as the main reason and put the other in the notes.
4. **Sections for blocked claims.** The notebook layout covers only tested claims. I grouped the blocked claims that were run and kept their `claim:` tags.
5. **Labels inferred from the data.** The protocol does not say whether these can support a claim. I kept that contrast exploratory.
6. **Repeated loading in finding cells.** Finding cells must run on their own, so the notebook streams some files twice.
7. **Local paths and memory.** Reading into memory was enough. During development I kept derived arrays, not raw images, in the temporary folder, and have deleted them.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 9 minutes, 7.8 of them streaming and preprocessing. The work finished at 20:49 UTC, well before the 23:51 limit.
- **Fixed during development:**
  - The `antspyx` install failed because a package would not compile, so I used SimpleITK and dipy.
  - One image header had a rounding error that stopped the loader.
  - Registration failed for sub-27 until I corrected the shading in its functional image.
- **Remaining:** a harmless progress-bar warning still prints in the executed notebook.

I have not verified my own work, and nothing was committed. The new files are `entries/gao-2016/` and `attempts/gao-2016-01.yaml`.

## End of run

45 turns, 51 minutes, $4.21 at API prices, result: success.
