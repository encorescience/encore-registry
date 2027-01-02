# shao-2024 · author · run 53273675616

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . entries claims paper docs docs/archives attempts
```

**Agent calls Bash**

```bash
cat claims/shao-2024.yaml docs/archives/openneuro.md; wc paper/*
```

```
<persisted-output>
Output too large (96.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80d7bfa0-2187-48ba-9e71-b5d42943812e/tool-results/bqtlcy3g2.txt

Preview (first 2KB):
Sat Jan  2 08:51:31 UTC 2027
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 30,420p docs/protocol.md | cut -c1-1500 | head -c 29000
```

```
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

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/protocol.md claims/shao-2024.yaml docs/archives/openneuro.md; ls . entries claims paper docs docs/archives attempts; grep -n '^#' docs/protocol.md
```

```
<persisted-output>
Output too large (44.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80d7bfa0-2187-48ba-9e71-b5d42943812e/tool-results/bwqn5oy4w.txt

Preview (first 2KB):
   879   9012  53984 docs/protocol.md
  1673  12675  79930 claims/shao-2024.yaml
    75    686   4925 docs/archives/openneuro.md
  2627  22373 138839 total
.:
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
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 418,660p docs/protocol.md
```

```
has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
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
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 660,879p docs/protocol.md
```

```
could not settle whether something is wrong (a clock that could not be
  established, say), rate what was shown, at most `major`.

  A `critical` rating is a public statement about someone's data, so the
  verifier reviews each one in round 2. The revision records what it said
  under that round's `findings`: the finding's number in the record (from 1),
  `agrees`, the `severity` the verifier would give where it differs, and its
  `reason`. Where the verifier did not agree, the revision changes the rating
  to the verifier's, or keeps it and says why under `response`. Findings keep
  their order from then on, and a new one goes at the end. The site presents
  a critical finding as one only when a verifier agreed.

  Attempts made before `pilot-21` were not asked for plots.

  Attempts made before `pilot-20` could also record a check that passed, as
  a finding rated `none`. Such a finding stays in its record and is not
  shown with the problems.

  Attempts made before `pilot-19` were not asked for a finding's code or
  versions, and a finding without `versions` is about the version its attempt
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,420p claims/shao-2024.yaml
```

```
# (missing demographics or severe artifacts), 186 analysed, one scan each, aged 8 to 92 years, 89 males
# and 97 females. Race is 65 White (29 M, 36 F), 27 Latinx (11 M, 16 F), 47 African American (21 M,
# 26 F) and 47 Asian (28 M, 19 F). Cohorts are USC MarkVCID, USC sickle cell trait, University
# of Maryland and University of Kentucky. 3T Siemens Prisma, DP-pCASL at 3.5 x 3.5 x 8 mm, 12 slices
# (96 mm), T1w MPRAGE at 1 mm. Measures are kw (min-1), CBF (ml/100 g/min) and ATT (ms).
#
# METHOD BLOCKS, cited by the criteria.
#
# M1 Maps (Methods, "Image preprocessing"). ATT from the PLD 0.9 s data (FEAST), CBF from the PLD 1.8 s
# data (Buxton model), kw from the TGV-regularized SPA model. All are coregistered to the T1w image
# and normalized to MNI space at 2 mm isotropic with SPM12. The authors' maps are used as given. Steps
# already applied to them are not repeated.
#
# M2 Regional values (Methods, "Regional analysis using MARS"). The mean of each map in each of 14 regions
# from the AAL template: GM, WM, frontal, temporal and parietal lobes, ACC, PCC, precuneus,
# caudate, putamen, amygdala, hippocampus, PHG, MTL. (The Methods list omits the putamen; the legends and
# tables have it.)
# OPEN in M2:
# - GM and WM, which AAL does not define as single regions (it has no WM). Readings: (a) the SPM12 tissue
#   segmentation of the participant, or the SPM tissue map in MNI space; (b) for GM only, the
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,830p claims/shao-2024.yaml
```

```
value: -0.12
    tolerance: 0.17
    unit: min-1 per year
  - quantity: male slope after the threshold, hippocampal kw
    value: -0.26
    tolerance: 0.17
    unit: min-1 per year
  criterion: M1 to M3. Reproduced when, under one reading of M2 and M3, MARS keeps an age x sex term
    (step A), its refitted estimate is negative with p < 0.05 and within tolerance (the half-width
    of the printed CI), and the age knot is within tolerance (10%). Partially reproduced when the
    age x sex term meets this with another knot, or in step B only (the knot fixed at 19). Not
    reproduced otherwise. The slopes of each sex are reported beside the expected values and do not
    decide the outcome, as their printed CI is doubtful (opening comment).
- id: fig2e-phg-kw-age-by-sex
  statement: In the parahippocampal gyrus (PHG), kw declines faster with age in males than in females,
    with an age x sex term of -0.15 min-1 per year. Females show no significant decline.
  source: Results, Age and sex-dependent trajectories, paragraph 3; Figure 2E; Supplementary file 1a (estimates)
  quote: parahippocampal gyrus (PHG) ... p=0.006) ... In these regions, kw decline with age was more pronounced
    in males than females
  statistics:
[... 391 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 830,1250p claims/shao-2024.yaml
```

```
p_relation: <
    ci:
      level: 0.95
      low: 42.21
      high: 140.03
      unit: ms
  - about: sex effect on ATT, ACC
    test: linear model refit of the MARS basis functions
    statistic: estimate = 95.01
    p: 0.001
    p_relation: <
    ci:
      level: 0.95
      low: 43.55
      high: 146.46
      unit: ms
  - about: sex effect on ATT, putamen
    test: linear model refit of the MARS basis functions
    statistic: estimate = 80.03
    p: 0.001
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1250,1673p claims/shao-2024.yaml
```

```
test: GLM2, voxel-wise T of age x sex, AlphaSim cluster correction
    statistic: T = -2.24
    p: 0.03
    corrected: AlphaSim, clusters over 501 voxels
  criterion: GLM2 of M5 with kw as Y and the age x sex term tested. Judged on the three regions of Supplementary
    file 1e (lateral prefrontal cortex, parietal lobe, lateral and medial temporal lobe). A region is
    found when a cluster of more than 501 voxels with T < -1.90 for males relative to females overlaps
    its AAL labels. Reproduced when all three are found, partially reproduced for one or two, not reproduced
    for none (cut-offs set here). Cluster sizes and T are reported beside table 1e (1055, 1375 and 1517
    voxels).
- id: fig5b-cbf-age-by-sex-clusters
  statement: CBF declines faster with age in males than in females in clusters around the supramarginal
    gyrus, hippocampus and frontal lobe.
  source: Results, Sex effect, paragraph 1; Figure 5B; Supplementary file 1e (T and P)
  quote: We found a pronounced decline in CBF with advancing age in males relative to females in specific
    clusters located around the supramarginal gyrus, hippocampus, and frontal lobe
  statistics:
  - about: age x sex effect on CBF, supramarginal gyrus
    test: GLM2, voxel-wise T of age x sex, AlphaSim cluster correction
    statistic: T = -2.27
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -la paper entries/fouke-2025 questions/shao* papers/datasets/shao* targets/*shao* 2>&1; cat papers/datasets/shao-2024.yaml; wc README.md docs/design.md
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
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/{entry.yaml,README.md,requirements.in}; cat attempts/fouke-2025-01.yaml | head -c 16000; sed -n 1,80p README.md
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
[... 389 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/10.7554-elife.96155.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import json,urllib.request,collections,os
q='{ snapshot(datasetId: "ds005529", tag: "1.0.1") { created description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds005529"){snapshots{tag created}} }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r));json.dump(d,open(os.environ["TMPDIR"]+"/w/files.json","w"))
s=d["data"]["snapshot"];print(s["created"],s["description"],d["data"]["dataset"])
f=[x for x in s["files"] if not x["directory"]];print(len(f),sum(x["size"] or 0 for x in f)/1e6)
for x in f[:14]+f[-5:]:print(x["filename"],x["size"],x["id"],x["urls"][0][:150])
import re
print(collections.Counter(re.sub(r"\d+","#",x["filename"]) for x in f).most_common(40))
for x in f:
  if "sub-" not in x["filename"] and x["size"]<20000:
    print("=====",x["filename"]);print(urllib.request.urlopen(x["urls"][0]).read().decode()[:9000])
E
python3 $TMPDIR/w/ls.py; date -u; python3 -V; nproc; free -g|head -2
```

```
2024-09-25T08:36:09.000Z {'Name': 'DP-pCASL data (CBF, ATT, BBB kw) from 186 cognitively normal participants (8-92 years).', 'ReferencesAndLinks': None, 'HowToAcknowledge': 'Please consider citing the following paper if you think the data is useful: Shao et al., Age-Related Decline in Blood-Brain Barrier Function is More Pronounced in Males than Females in Parietal and Temporal Regions eLife 13:RP96155'} {'snapshots': [{'tag': '1.0.0', 'created': '2024-09-25T08:20:08.000Z'}, {'tag': '1.0.1', 'created': '2024-09-25T08:36:09.000Z'}]}
1495 996.758872
CHANGES 132 8bbfcc5f73025d4418d7ae296c3abd6ea738df49 https://s3.amazonaws.com/openneuro.org/ds005529/CHANGES?versionId=pNV6rVhc_7x.wBiIqd7laScT8z6OjUWN
README 1124 a735b1ee912f4ee5ad20f3ce03088d8eac355ae9 https://s3.amazonaws.com/openneuro.org/ds005529/README?versionId=g.jKPhabfvtiRuo1_tkZJAIYGXd5fHHo
dataset_description.json 2009 dd5f4c540d48539abf96eb12cdade43649c23846 https://s3.amazonaws.com/openneuro.org/ds005529/dataset_description.json?versionId=Dj8pwAvI7LSnJfsIU8ivNHna4Bfgw7M2
.bidsignore 24 38d0ed5ecdd786c300e502f49a64e1da1bd2ccd6 https://s3.amazonaws.com/openneuro.org/ds005529/.bidsignore?versionId=hbsHwP0fbIqfxyKw1bHauUFUMtoZWudP
.gitattributes 427 a8599a8e5fdb959624a4c8684c1aa55fb69f5522 https://s3.amazonaws.com/openneuro.org/ds005529/.gitattributes?versionId=eBrf6NqS6btgx9.TDIVtnTCIl6JgvqSq
README.txt 1126 02e83665b84b182f9265b82097796b4bf608953a https://s3.amazonaws.com/openneuro.org/ds005529/README.txt?versionId=72PrTEAfsafCX6MYe7DfEq.bWcyoyD6e
sub-186/anat/sub-186_T1w.nii.gz 6138963 SHA256E-s6138963--c12d241ad87adfe37e7b4668f9bf3958f309e2c478b5a26f6318fc53484bcf6d.nii.gz https://s3.amazonaws.com/openneuro.org/ds005529/sub-186/anat/sub-186_T1w.nii.gz?versionId=z_T4s2FPXH.NNeeups_T_7Dp16Zs8TbZ
sub-186/BBB_data/sub-186_ATT.nii 193888 SHA256E-s193888--f4f4679289fd30d2927ae68764187f81977f68f84bb52ee7aff32e186626e731.nii https://s3.amazonaws.com/openneuro.org/ds005529/sub-186/BBB_data/sub-186_ATT.nii?versionId=iA
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 paper/10.7554-elife.96155.txt | head -c 38100 | grep -n "" | sed -n '/^[0-9]*:/p' | cut -c1-4500 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/docx.py <<'E'
import zipfile,re,sys
import xml.etree.ElementTree as ET
x=ET.fromstring(zipfile.ZipFile(sys.argv[1]).read("word/document.xml"))
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
for el in x.find(W+"body"):
    if el.tag==W+"p": print("".join(t.text or "" for t in el.iter(W+"t")))
    elif el.tag==W+"tbl":
        for r in el.iter(W+"tr"): print(" | ".join("".join(t.text or "" for t in c.iter(W+"t")) for c in r.iter(W+"tc")))
E
python3 -I $TMPDIR/w/docx.py paper/*.docx
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q v --python 3.13 && . v/bin/activate && uv pip install -q nibabel scipy numpy pandas matplotlib nilearn antspyx statsmodels 2>&1 | tail -5; cat > insp.py <<'E'
import json,os,urllib.request,io,gzip,nibabel as nib,numpy as np,scipy.io as sio
T=os.environ["TMPDIR"]+"/w/"
F={x["filename"]:x for x in json.load(open(T+"files.json"))["data"]["snapshot"]["files"]}
g=lambda n:urllib.request.urlopen(F[n]["urls"][0]).read()
def nii(n):
    b=g(n); b=gzip.decompress(b) if n.endswith("gz") else b
    return nib.Nifti1Image.from_bytes(b)
for s in ["001","100"]:
  for k in ["ATT","CBF","kw","M0"]:
    i=nii(f"sub-{s}/BBB_data/sub-{s}_{k}.nii");d=i.get_fdata();h=i.header
    print(s,k,d.shape,h.get_zooms(),h.get_data_dtype(),h["scl_slope"],int(h["qform_code"]),int(h["sform_code"]),"nan",np.isnan(d).sum(),"zero",(d==0).mean(),np.nanpercentile(d[d!=0],[0,5,50,95,100]))
  print(i.affine, h["descrip"])
  i=nii(f"sub-{s}/anat/sub-{s}_T1w.nii.gz");d=i.get_fdata();print("T1",d.shape,i.header.get_zooms(),i.header.get_data_dtype(),i.affine,d.min(),d.max())
  for k in ["ICV","age_gender","race"]: print({a:(b.shape,b) for a,b in sio.loadmat(io.BytesIO(g(f"sub-{s}/BBB_data/sub-{s}_{k}.mat"))).items() if a[0]!="_"})
E
python insp.py; date -u
```

```
*** CMake configuration failed

hint: Build failures usually indicate a problem with the package or the build environment
Traceback (most recent call last):
  File "/tmp/claude-1001/w/insp.py", line 1, in <module>
    import json,os,urllib.request,io,gzip,nibabel as nib,numpy as np,scipy.io as sio
ModuleNotFoundError: No module named 'nibabel'
Sat Jan  2 08:53:29 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; (uv pip install -q nibabel scipy numpy pandas matplotlib nilearn statsmodels scikit-learn 2>&1 | tail -3); for p in antspyx dipy SimpleITK itk-elastix pyearth; do echo "$p"; curl -s https://pypi.org/pypi/$p/json | python -c "
import json,sys
try:
  d=json.load(sys.stdin);print(d['info']['version'],[u['filename'] for u in d['urls'] if 'manylinux' in u['filename'] and 'x86' in u['filename']])
except Exception as e: print(e)"; done; python insp.py; date -u
```

**Agent calls Bash**

```bash
grep -n "python" tools/entry.py | head -60; for u in https://www.gin.cnrs.fr/wp-content/uploads/AAL3v2_for_SPM12.tar.gz https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz https://github.com/spm/spm12/raw/r7771/tpm/TPM.nii https://raw.githubusercontent.com/neurolabusc/spmScripts/master/README.md; do echo $u; curl -sIL -m 20 $u | grep -iE "^HTTP|content-length|location"; done; grep -rlE "AAL|aal_for_SPM|antspyx|TPM.nii" entries/*/requirements.in entries/*/*.py 2>/dev/null | head
```

Result: the fetched text is not kept.

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
209:        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
211:                         f"says {entry['python']}; run `tools/entry.py lock`")
504:LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
507:def python_of(entry_dir: Path) -> str:
508:    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
511:    if entry.get("python"):
512:        return str(entry["python"])
521:def set_python(entry_dir: Path, version: str) -> None:
522:    """Write `python: "<version>"` into entry.yaml, replacing the field or adding it after `license`."""
525:    line = f'python: "{version}"'
526:    if re.search(r"^python:.*$", text, re.M):
527:        text = re.sub(r"^python:.*$", line, text, count=1, flags=re.M)
537:    version = version or python_of(entry_dir)
538:    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; uv pip install --only-binary :all: antspyx 2>&1 | tail -4; python -c "import ants;print(ants.__version__)"; cat > insp2.py <<'E'
exec(open("insp.py").read().split("for s in")[0])
from concurrent.futures import ThreadPoolExecutor as P
import re,pandas as pd
mat=lambda n:[v for k,v in sio.loadmat(io.BytesIO(g(n))).items() if k[0]!="_"][0].ravel()
def one(i):
    s=f"{i:03d}";b=f"sub-{s}/BBB_data/sub-{s}_"
    ag=mat(b+"age_gender.mat");r=mat(b+"race.mat");icv=mat(b+"ICV.mat")
    m=[nii(b+k+".nii") for k in ["kw","CBF","ATT","M0"]]
    d=[x.get_fdata() for x in m];k=d[0]!=0
    off=np.linalg.inv(m[0].affine)@m[3].affine
    o=dict(s=s,age=int(ag[0]),sex=int(ag[1]),nag=len(ag),race=int(r[0]),icv=float(icv[0]),shape=d[0].shape,m0shape=d[3].shape,zoom=tuple(np.round(m[0].header.get_zooms(),2)),sameaff=all(np.allclose(x.affine,m[0].affine,atol=1e-3) for x in m[1:3]),m0rot=np.abs(off[:3,:3]-np.eye(3)).max().round(3),m0off=tuple(np.round(off[:3,3],2)),maskeq=bool(((d[1]!=0)==k).all() and ((d[2]!=0)==k).all()),nvox=int(k.sum()),nanv=int(sum(np.isnan(x).sum() for x in d)),neg=int(sum((x<0).sum() for x in d)))
    for a,x in zip(["kw","cbf","att"],d): o.update({a:x[k].mean(),a+"min":x[k].min(),a+"max":x[k].max()})
    return o
df=pd.DataFrame(list(P(16).map(one,range(1,187))));df.to_pickle("meta.pkl")
pd.set_option("display.width",250,"display.max_columns",50)
print(df.describe().T)
for c in ["sex","race","nag","shape","m0shape","zoom","sameaff","m0rot","m0off","maskeq","nanv","neg"]: print(df[c].value_counts().head(8))
print(pd.crosstab(df.race,df.sex))
for lim in [(35,61),(35,63),(36,61),(35,60)]:
    gr=np.digitize(df.age,[lim[0]+.5,lim[1]+.5]);print(lim,pd.crosstab(gr,df.sex).values.tolist()); print(df.groupby([df.sex,gr])[["kw","cbf","att","age"]].agg(["mean","std"]).round(1))
E
time python insp2.py
python - <<'E'
import json,os,collections
f=json.load(open(os.environ["TMPDIR"]+"/w/files.json"))["data"]["snapshot"]["files"]
c=collections.defaultdict(list)
for x in f:
    if x["filename"].endswith((".nii",".gz")): c[x["id"]].append(x["filename"])
print([v for v in c.values() if len(v)>1])
E
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

```
+ pyyaml==6.0.5
 - scipy==1.18.1
 + scipy==1.15.3
 + webcolors==26.12.1
0.6.3
        count          mean            std           min           25%           50%           75%           max
age     186.0  5.020430e+01      21.962897  8.000000e+00  3.000000e+01  5.300000e+01  7.000000e+01  9.200000e+01
sex     186.0  4.784946e-01       0.500886  0.000000e+00  0.000000e+00  0.000000e+00  1.000000e+00  1.000000e+00
nag     186.0  2.000000e+00       0.000000  2.000000e+00  2.000000e+00  2.000000e+00  2.000000e+00  2.000000e+00
race    186.0  2.317204e+00       1.252640  0.000000e+00  1.000000e+00  2.000000e+00  3.000000e+00  4.000000e+00
icv     186.0  1.496067e+06  163482.772001  1.141707e+06  1.373121e+06  1.485354e+06  1.615077e+06  2.047144e+06
m0rot   186.0  5.667204e-02       0.263815  0.000000e+00  0.000000e+00  0.000000e+00  0.000000e+00  2.156000e+00
nvox    186.0  1.653369e+04    1336.834838  1.268900e+04  1.557350e+04  1.644300e+04  1.751350e+04  2.025400e+04
nanv    186.0  0.000000e+00       0.000000  0.000000e+00  0.000000e+00  0.000000e+00  0.000000e+00  0.000000e+00
neg     186.0  0.000000e+00       0.000000  0.000000e+00  0.000000e+00  0.000000e+00  0.000000e+00  0.000000e+00
kw      186.0  1.150497e+02      23.882599  3.427702e+01  1.023635e+02  1.184814e+02  1.302364e+02  1.711966e+02
kwmin   186.0  3.449393e+01      15.491667  1.000032e-01  2.404264e+01  3.430101e+01  4.463883e+01  7.318735e+01
kwmax   186.0  1.897141e+02      20.154784  7.557935e+01  1.867353e+02  2.000000e+02  2.000000e+02  2.546437e+02
cbf     186.0  4.564873e+01      13.833666  1.795160e+01  3.539148e+01  4.476911e+01  5.583296e+01  8.046874e+01
cbfmin  186.0  7.315243e+00       3.697478  0.000000e+00  4.837525e+00  6.543257e+00  9.065455e+00  2.096988e+01
[... 114 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > dup.py <<'E'
exec(open("insp2.py").read().split("df=pd.DataFrame(")[0])
import warnings;warnings.filterwarnings("ignore")
df=pd.read_pickle("meta.pkl").set_index("s")
pd.set_option("display.width",220,"display.max_columns",50)
print(df.loc["165":"186",["age","sex","race","icv","kw","cbf","att","nvox","zoom","m0rot"]])
print("odd M0",df[df.m0rot>0][["age","m0rot","m0off"]]); print("race0",df[df.race==0][["age","sex"]]); print("zoom",df[[z[0]>3.6 for z in df.zoom]].index.tolist()); print("maskneq",df[~df.maskeq].index.tolist())
print("icv dups:",df[df.duplicated("icv",keep=False)].sort_values("icv")[["age","sex","race","icv"]])
V=dict(zip(df.index,P(16).map(lambda s:{k:nii(f"sub-{s}/BBB_data/sub-{s}_{k}.nii").get_fdata().ravel() for k in ["kw","CBF","ATT","M0"]},df.index)))
for k in ["kw","CBF","ATT","M0"]:
    X=np.array([V[s][k] for s in df.index]);C=np.corrcoef(X);np.fill_diagonal(C,0);i,j=np.where(np.triu(C)>np.sort(np.triu(C).ravel())[-12]);print(k,sorted([(round(C[a,b],4),df.index[a],df.index[b]) for a,b in zip(i,j)],reverse=True))
ids=df.index.tolist()
for a,b in [("185","186"),("183","184"),("183","185"),("181","182"),("179","180"),("177","178"),("175","176"),("173","174"),("171","172"),("169","170")]: print(a,b,{k:round(np.corrcoef(V[a][k],V[b][k])[0,1],3) for k in V[a]},"absaffdiff", np.abs(nii(f"sub-{a}/BBB_data/sub-{a}_kw.nii").affine-nii(f"sub-{b}/BBB_data/sub-{b}_kw.nii").affine).max().round(2))
E
time python dup.py
```

**Agent calls WebFetch**

```json
{
 "url": "https://support.sas.com/documentation/onlinedoc/stat/141/adaptivereg.pdf",
 "prompt": "What do CVMETHOD=, DFPERKNOT=, MAXBASIS=, MAXORDER=, ALPHA= options of the MODEL statement do and what are their defaults? Quote the text. Is cross validation used to estimate the degrees of freedom per knot in GCV? Also quote the GCV formula and fast forward selection defaults."
}
```

**Agent calls WebSearch**

```json
{
 "query": "Shao 2019 \"Mapping water exchange across the blood-brain barrier using 3D diffusion-prepared arterial spin labeled perfusion MRI\" PMC single pass approximation kw equation A1 A2 tissue fraction R1b"
}
```

```
age  sex  race           icv          kw        cbf          att   nvox             zoom  m0rot
s                                                                                                   
165   26    1     4  1.336920e+06  117.045364  32.139962  1467.226748  16935  (3.5, 3.5, 8.0)  0.523
166   24    1     4  1.660149e+06  116.268579  39.849661  1537.827737  18586  (3.5, 3.5, 8.0)  0.000
167   49    0     4  1.371123e+06  129.448014  56.696616  1276.470807  15992  (3.5, 3.5, 8.0)  0.000
168   39    1     4  1.560700e+06  136.349443  58.442695  1109.263385  17415  (3.5, 3.5, 8.0)  0.000
169   37    0     4  1.399612e+06  116.719820  64.815951  1102.808726  15870  (3.5, 3.5, 8.0)  0.000
170   37    0     4  1.399612e+06  138.677867  61.397023  1097.679937  15782  (3.5, 3.5, 8.0)  0.000
171   35    0     4  1.428186e+06  115.885990  57.449627  1062.223226  17751  (3.5, 3.5, 8.0)  0.803
172   35    0     4  1.428186e+06  114.148778  62.247642  1068.077020  17595  (3.5, 3.5, 8.0)  2.156
173   47    1     4  1.520199e+06  116.204863  50.133619  1198.739246  16685  (3.5, 3.5, 8.0)  0.000
174   47    1     4  1.520199e+06  111.708319  47.612746  1255.867014  16784  (3.5, 3.5, 8.0)  0.525
175   38    1     4  1.545229e+06   95.816582  60.812536  1233.999342  17772  (3.5, 3.5, 8.0)  0.000
176   38    1     4  1.545229e+06  118.616012  55.835211  1311.304860  17740  (3.5, 3.5, 8.0)  0.000
177   57    1     4  1.722464e+06  150.622840  51.569154  1364.896182  19282  (3.5, 3.5, 8.0)  0.227
178   57    1     4  1.722464e+06  113.576558  41.309192  1210.698779  19114  (3.5, 3.5, 8.0)  0.663
179   53    0     4  1.380843e+06   82.888890  60.556299  1122.717971  16091  (3.5, 3.5, 8.0)  0.000
180   53    0     4  1.380843e+06  102.037393  60.307687  1207.662757  16101  (3.5, 3.5, 8.0)  0.000
181   45    1     4  1.540285e+06  148.633108  45.380693  1057.563817  16049  (3.5, 3.5, 8.0)  0.000
182   45    1     4  1.540285e+06  105.567505  53.210285  1031.654525  15973  (3.5, 3.
[... 69 more lines not kept]
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; uv pip install -q pypdf; cat > sas.py <<'E'
import sys,pypdf,re
r=pypdf.PdfReader(sys.argv[1]);print(len(r.pages))
t=[p.extract_text() for p in r.pages]
for i,x in enumerate(t):
    for k in ["CVMETHOD","DFPERKNOT","MAXBASIS=","MAXORDER=","VARPENALTY","ALPHA=","degrees of freedom per knot","cross validation"]:
        for m in re.finditer(k,x): print(i,k,"::",x[max(0,m.start()-60):m.start()+420].replace("\n"," "))
E
timeout 250 python sas.py /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80d7bfa0-2187-48ba-9e71-b5d42943812e/tool-results/webfetch-*.pdf > sas.txt; wc sas.txt; grep -v "^.\{0,3\}0 " sas.txt | cut -c1-520 | head -60
```

```
33  2357 15411 sas.txt
grep: sas.txt: binary file matches
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sL -m 40 https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2020.571480/xml -o fr.xml; curl -sL -m 40 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1002/mrm.27632%20OR%20DOI:10.1002/mrm.29581&format=json" | python3 -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print(r.get('pmcid'),r.get('isOpenAccess'),r['title'])"; for p in PMC6408981 ; do curl -sL -m 40 "https://www.ebi.ac.uk/europepmc/webservices/rest/$p/fullTextXML" | head -c 300; done; wc fr.xml; python3 - <<'E'
import re
t=open("fr.xml",errors="replace").read();t=re.sub(r"<[^>]+>"," ",t);t=re.sub(r"\s+"," ",t)
for m in re.finditer(r"SPA|single-pass|R 1b|T 1b",t): print(t[max(0,m.start()-300):m.start()+700],"\n--")
E
```

**Agent calls WebSearch**

```json
{
 "query": "diffusion-prepared pCASL kw \"single pass approximation\" equation \"R1b\" \"R1a\" \"ATT\" tissue signal capillary signal exp kw labeling duration St Lawrence 2012 \"A2\" b=50 s/mm2 open access full text TGV"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6414249/",
 "prompt": "Quote exactly the single-pass approximation (SPA) model equations for capillary and tissue signal (ΔMc, ΔMb), kw, the meaning of each symbol, assumptions on w vs ATT, and the values used for R1a, R1b (T1 blood, tissue), labeling duration, and what happens at b=50 s/mm2."
}
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -a -vE "^[0-9]{1,3} (ALPHA=|VARP)" sas.txt | cut -c1-560 | head -40; grep -a -E "ALPHA=" sas.txt | head -3|cut -c1-500
```

Result: the fetched text is not kept.

```
66
3 cross validation :: tion, and testing roles  provides leave-one-out and k-fold cross validation  produces a graphical representation of the selection process, model ﬁt, functional components, and ﬁt diagnostics  produces an output data set that contains predicted values and residuals  produces an output data set that contains the design matrix of formed basis functions  supports multiple SCORE statements Getting Started: ADAPTIVEREG Procedure This example concerns city-cycle fuel efﬁciency 
4 MAXORDER= :: odels with even higher interaction orders by specifying the MAXORDER= option in the MODEL statement. For this particular data set, the sample size is relatively small. Restricting model complexity by specifying an additive model can both improve model interpretability and reduce model variance without sacriﬁcing much predictive power. The additive model consists of terms of nonparametric transformations of variables. The transformation of each variable and the selection of tr
18 cross validation ::  used to start the pseudorandom number generator for random cross validation and random partitioning of data for training, testing, and validation. If you do not specify a seed, or if you specify a value less than or equal to 0, the seed is generated from the time of day, which is read from the computer’s clock. SELFUZZ=number SELECTFUZZ=number sets the fuzzy comparison criterion when PROC ADAPTIVEREG examines candidate basis functions in forward and backward selection stages
22 CVMETHOD :: equests an additive model ALPHA Controls the knot selection CVMETHOD= Speciﬁes how subsets for cross validation are formed DFPERBASIS Speciﬁes degrees of freedom per basis function DIST= Speciﬁes the distribution family FAST Controls the fast-forward selection algorithm FORWARDONLY Requests that the backward selection process be skipped KEEP= Speciﬁes effects to be included in the ﬁnal model LINEAR= Speciﬁes linear effects to be examined in model selection LINK= Speciﬁes the
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import urllib.request,io,tarfile,hashlib,nibabel as nib,numpy as np
b=urllib.request.urlopen("https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz").read();print(hashlib.sha256(b).hexdigest(),len(b))
t=tarfile.open(fileobj=io.BytesIO(b));
for m in t: print(m.name,m.size)
for m in t.getmembers():
    if m.name.endswith((".nii",".nii.gz",".img")): 
        i=nib.Nifti1Image.from_bytes(t.extractfile(m).read() if m.name.endswith("nii") else __import__("gzip").decompress(t.extractfile(m).read()));print(m.name,i.shape,i.affine,len(np.unique(i.dataobj)))
    if m.name.endswith((".txt",".xml")) : print(t.extractfile(m).read().decode(errors="replace")[:1200])
b=urllib.request.urlopen("https://raw.githubusercontent.com/spm/spm12/r7771/tpm/TPM.nii").read();print(hashlib.sha256(b).hexdigest());i=nib.Nifti1Image.from_bytes(b);print(i.shape,i.affine,i.get_data_dtype());open("TPM.nii","wb").write(b)
import nilearn;print(nilearn.__version__)
E
curl -s https://api.github.com/repos/spm/spm12/git/ref/tags/r7771 | head -12
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > m0.py <<'E'
exec(open("insp2.py").read().split("df=pd.DataFrame(")[0])
from scipy.ndimage import affine_transform
df=pd.read_pickle("meta.pkl").set_index("s")
def f(s):
    b=f"sub-{s}/BBB_data/sub-{s}_";k=nii(b+"kw.nii");m=nii(b+"M0.nii");K=k.get_fdata()>0;M=m.get_fdata()
    thr=.25*np.percentile(M,97);vox=M[:,:,1:13]
    A=np.linalg.inv(m.affine)@k.affine;h=affine_transform(M,A[:3,:3],A[:3,3],K.shape,order=1)
    d=lambda x:2*(x&K).sum()/(x.sum()+K.sum())
    return s,df.m0rot[s]>0,round(d(vox>thr),3),round(d(h>thr),3)
r=pd.DataFrame(list(P(16).map(f,df.index)),columns=["s","odd","vox","hdr"]);print(r.groupby("odd")[["vox","hdr"]].describe().T);print(r[r.odd])
E
python m0.py
```

```
odd             False      True 
vox count  172.000000  14.000000
    mean     0.890953   0.910143
    std      0.034068   0.020026
    min      0.765000   0.871000
    25%      0.880000   0.897250
    50%      0.899000   0.907500
    75%      0.914000   0.928000
    max      0.949000   0.939000
hdr count  172.000000  14.000000
    mean     0.891006   0.629929
    std      0.034048   0.193067
    min      0.765000   0.196000
    25%      0.880000   0.583000
    50%      0.899000   0.688000
    75%      0.914000   0.759750
    max      0.949000   0.836000
       s   odd    vox    hdr
20   021  True  0.891  0.836
29   030  True  0.918  0.817
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > reg.py <<'E'
import os
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1";os.environ["OMP_NUM_THREADS"]="1"
import warnings;warnings.filterwarnings("ignore")
import time,json,io,gzip,urllib.request,numpy as np,nibabel as nib,ants,sys
from nibabel.processing import resample_from_to
T=os.environ["TMPDIR"]+"/w/"
F={x["filename"]:x for x in json.load(open(T+"files.json"))["data"]["snapshot"]["files"]}
def nii(n):
    b=urllib.request.urlopen(F[n]["urls"][0]).read();b=gzip.decompress(b) if n.endswith("gz") else b
    return nib.Nifti1Image.from_bytes(b)
def toants(d,A):
    # NIfTI RAS affine -> ITK LPS
    L=np.diag([-1,-1,1.])@A[:3,:3];sp=np.linalg.norm(L,axis=0);o=np.diag([-1,-1,1.])@A[:3,3]
    U,_,V=np.linalg.svd(L/sp);return ants.from_numpy(np.asarray(d,"float32"),origin=list(o),spacing=list(sp),direction=U@V)
GRID=nib.Nifti1Image(np.zeros((91,109,91)),np.array([[-2.,0,0,90],[0,2,0,-126],[0,0,2,-72],[0,0,0,1]]))
def tpm():
    t=nib.load(T+"TPM.nii");d=t.get_fdata(dtype="float32")
    return np.stack([resample_from_to(nib.Nifti1Image(d[...,i],t.affine),GRID,order=1).get_fdata(dtype="float32") for i in range(6)],-1)
TP=tpm();W=np.array([.65,1,.25,.15,.55,0],"float32")
HEAD=toants(TP@W,GRID.affine);PR=[toants(TP[...,i],GRID.affine) for i in range(6)]
BR=toants((TP[...,:3].sum(-1)>.5).astype("float32"),GRID.affine)
def segment(img,pri,it=25,ng=(2,2,2,3,4,2)):
    """EM of a Gaussian mixture with warped tissue priors (the model of unified segmentation, bias by N4)."""
    x=np.log(img+1).ravel() if False else img.ravel();P=np.stack([p.ravel() for p in pri],-1)+1e-4;P/=P.sum(1,keepdims=True)
    lab=np.repeat(np.arange(6),ng);K=len(lab);r=np.random.default_rng(0)
    R=P[:,lab]/np.array(ng)[lab];mu=np.zeros(K)
    for k in range(6):
        w=P[:,k];o=np.argsort(x[::7]);c=np.cumsum(w[::7][o]);c/=c[-1];q=(np.arange(ng[k])+1)/(ng[k]+1)
        mu[lab==k]=x[::7][o][np.searchsorted(c,q)]
    va=np.full(K,np.var(x)/20);mg=1/np.array(ng)[lab]
    for _ in range(it):
        L=mg*P[:,lab]*np.exp(-.5*(x[:,None]-mu)**2/va)/np.sqrt(va)+1e-30;L/=L.sum(1,keepdims=True)
        n=L.sum(0)+1e-6;mu=(L*x[:,None]).sum(0)/n;va=(L*(x[:,None]-mu)**2).sum(0)/n+1e-3*np.var(x)
        for k in range(6): mg[lab==k]=n[lab==k]/n[lab==k].sum()
    return [L[:,lab==k].sum(1).reshape(img.shape).astype("float32") for k in range(6)]
def norm(s,log=None):
    t=[time.time()];i=nii(f"sub-{s}/anat/sub-{s}_T1w.nii.gz");t.append(time.time())
    im=ants.resample_image(toants(i.get_fdata(dtype="float32"),i.affine),(2,2,2),False,0)
    im=ants.threshold_image(im,-1,1e9)*0+ants.iMath(im,"TruncateIntensity",0.001,0.999)
    n4=ants.n4_bias_field_correction(im,shrink_factor=3,convergence={"iters":[30,30,20],"tol":1e-6});t.append(time.time())
    tr=ants.registration(HEAD,n4,"TRSAA" if 0 else "Affine",random_seed=1,aff_metric="mattes");t.append(time.time())
    r1=ants.registration(HEAD,n4,"SyNOnly",initial_transform=tr["fwdtransforms"][0],syn_metric="mattes",reg_iterations=(40,20,0),random_seed=1);t.append(time.time())
    pri=[ants.apply_transforms(n4,p,r1["invtransforms"],whichtoinvert=[True,False]).numpy() for p in PR]
    seg=segment(n4.numpy(),pri);t.append(time.time())
    S=[n4.new_image_like(x) for x in seg]
    r2=ants.registration(PR[0],S[0],"SyNOnly",initial_transform=tr["fwdtransforms"][0],syn_metric="meansquares",reg_iterations=(40,20,10),multivariate_extras=[("meansquares",PR[1],S[1],1,0)],random_seed=1);t.append(time.time())
    return i,n4,S,tr,r1,r2,np.diff(t).round(1)
if __name__=="__main__":
    s=sys.argv[1];i,n4,S,tr,r1,r2,t=norm(s);o={}
    for nme,r in [("aff",tr["fwdtransforms"]),("syn1",r1["fwdtransforms"]),("syn2",r2["fwdtransforms"])]:
        g,w=[ants.apply_transforms(PR[0],x,r).numpy() for x in S[:2]];d=lambda a,b:2*((a>.5)&(b>.5)).sum()/((a>.5).sum()+(b>.5).sum())
        o[nme]=(round(d(g,TP[...,0]),3),round(d(w,TP[...,1]),3))
    brain=(S[0]+S[1]+S[2]).numpy();print(s,t,o,"ICV est",round(float(brain.sum())*8/1e6,3))
    np.savez(T+f"r_{s}.npz",t1=ants.apply_transforms(PR[0],n4,r2["fwdtransforms"]).numpy(),t1a=ants.apply_transforms(PR[0],n4,r1["fwdtransforms"]).numpy(),gm=ants.apply_transforms(PR[0],S[0],r2["fwdtransforms"]).numpy())
E
time (for s in 001 100 186 120; do python reg.py $s & done; wait)
```

```
186 [ 0.6 17.   7.2 11.9 22.5 50.8] {'aff': (np.float64(0.0), np.float64(0.0)), 'syn1': (np.float64(0.0), np.float64(0.0)), 'syn2': (np.float64(0.0), np.float64(0.0))} ICV est 4.357
001 [ 0.4 18.3  8.8 12.  25.8 48.6] {'aff': (np.float64(0.001), np.float64(0.0)), 'syn1': (np.float64(0.0), np.float64(0.001)), 'syn2': (np.float64(0.001), np.float64(0.006))} ICV est 5.157
120 [ 0.4 18.4 11.4 12.7 25.8 50.2] {'aff': (np.float64(0.0), np.float64(0.0)), 'syn1': (np.float64(0.0), np.float64(0.0)), 'syn2': (np.float64(0.0), np.float64(0.0))} ICV est 4.907
100 [ 0.3 18.6  8.3 11.7 25.3 59.5] {'aff': (np.float64(0.714), np.float64(0.823)), 'syn1': (np.float64(0.747), np.float64(0.881)), 'syn2': (np.float64(0.859), np.float64(0.934))} ICV est 3.776

real	2m8.904s
user	7m39.230s
sys	0m16.895s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > patch.py <<'E'
s=open("reg.py").read()
a=s.index("def segment");b=s.index("def norm(")
s=s[:a]+'''def segment(img,pri,it=20,ng=(2,2,2,3,4,2)):
    """EM of a Gaussian mixture with warped tissue priors; fitted on every 5th voxel, applied to all."""
    X=img.ravel().astype("float32");PP=np.stack([p.ravel() for p in pri],-1).astype("float32")+1e-4;PP/=PP.sum(1,keepdims=True)
    sub=slice(0,None,5);x=X[sub];P=PP[sub];lab=np.repeat(np.arange(6),ng);K=len(lab);N=np.array(ng)[lab]
    mu=np.zeros(K,"float32");o=np.argsort(x)
    for k in range(6):
        c=np.cumsum(P[o,k]);c/=c[-1];mu[lab==k]=x[o][np.searchsorted(c,(np.arange(ng[k])+1)/(ng[k]+1))]
    v0=np.var(x);va=np.full(K,v0/20,"float32");mg=(1/N).astype("float32")
    def post(x,P):
        L=mg*P[:,lab]*np.exp(-.5*(x[:,None]-mu)**2/va)/np.sqrt(va)+1e-30;return L/L.sum(1,keepdims=True)
    for _ in range(it):
        L=post(x,P);n=L.sum(0)+1e-6;mu=((L*x[:,None]).sum(0)/n).astype("float32");va=((L*(x[:,None]-mu)**2).sum(0)/n+1e-3*v0).astype("float32")
        for k in range(6): mg[lab==k]=n[lab==k]/n[lab==k].sum()
    L=post(X,PP)
    return [L[:,lab==k].sum(1).reshape(img.shape).astype("float32") for k in range(6)]
'''+s[b:]
s=s.replace('{"iters":[30,30,20],"tol":1e-6}','{"iters":[25,25],"tol":1e-5}').replace("shrink_factor=3","shrink_factor=4")
s=s.replace('''"TRSAA" if 0 else "Affine",random_seed=1''','''"Affine",initial_transform=IDT,mask=FM,mask_all_stages=True,random_seed=1''')
s=s.replace("def segment(",'''IDT=T+"id.mat"
if not os.path.exists(IDT): ants.write_transform(ants.create_ants_transform(transform_type="AffineTransform",dimension=3),IDT)
FM=ants.iMath(BR,"MD",6)
def segment(''',1).replace("reg_iterations=(40,20,10)","reg_iterations=(40,20,int(os.environ.get('LAST','4')))")
open("reg.py","w").write(s)
E
python patch.py; (for s in 001 100 186 120; do timeout 170 python reg.py $s & done; wait)
```

```
186 [ 0.5  4.4  3.9  8.4  3.9 34.1] {'aff': (np.float64(0.685), np.float64(0.746)), 'syn1': (np.float64(0.781), np.float64(0.833)), 'syn2': (np.float64(0.819), np.float64(0.869))} ICV est 2.743
100 [ 0.3  6.   4.2  8.2  4.4 34.1] {'aff': (np.float64(0.67), np.float64(0.717)), 'syn1': (np.float64(0.753), np.float64(0.79)), 'syn2': (np.float64(0.802), np.float64(0.852))} ICV est 3.722
001 [ 0.3  5.9  4.8  8.2  4.4 33.6] {'aff': (np.float64(0.623), np.float64(0.744)), 'syn1': (np.float64(0.664), np.float64(0.832)), 'syn2': (np.float64(0.744), np.float64(0.889))} ICV est 3.664
120 [ 0.4  6.   5.4 11.7  4.8 33.9] {'aff': (np.float64(0.662), np.float64(0.659)), 'syn1': (np.float64(0.741), np.float64(0.806)), 'syn2': (np.float64(0.808), np.float64(0.865))} ICV est 3.666
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/pri=\[ants.apply_transforms(n4,p,r1\["invtransforms"\],whichtoinvert=\[True,False\]).numpy() for p in PR\]/pri=[ants.apply_transforms(n4,p,r1["invtransforms"],whichtoinvert=[True,False],defaultvalue=float(j==5)).numpy() for j,p in enumerate(PR)]/' reg.py
python - <<'E'
s=open("reg.py").read()
s=s.replace('''    i,n4,S,tr,r1,r2,t=norm(s)''','''    i,n4,S,tr,r1,r2,t=norm(s)''')
s=s.replace('''    for nme,r in [''','''    import time
    EX=[("meansquares",PR[1],S[1],1,0)]
    alt={}
    for nm,init,its in [("b",r1["fwdtransforms"],(20,10,0)),("c",tr["fwdtransforms"][0],(40,20,0)),("d",r1["fwdtransforms"],(20,10,4))]:
        t0=time.time();alt[nm]=ants.registration(PR[0],S[0],"SyNOnly",initial_transform=init,syn_metric="meansquares",reg_iterations=its,multivariate_extras=EX,random_seed=1)["fwdtransforms"];print(nm,round(time.time()-t0,1))
    for nme,r in list(alt.items())+[''')
open("reg2.py","w").write(s)
E
(for s in 001 100 186 120; do timeout 170 python reg2.py $s & done; wait)
```

```
b 10.1
c 14.7
d 30.4
186 [ 0.5  4.3  3.9  8.3  3.9 33.7] {'b': (np.float64(0.795), np.float64(0.836)), 'c': (np.float64(0.787), np.float64(0.83)), 'd': (np.float64(0.809), np.float64(0.853)), 'aff': (np.float64(0.689), np.float64(0.739)), 'syn1': (np.float64(0.771), np.float64(0.814)), 'syn2': (np.float64(0.801), np.float64(0.847))} ICV est 1.636
b 9.9
c 15.2
d 29.9
100 [ 0.3  5.9  4.2  8.6  4.2 35.5] {'b': (np.float64(0.781), np.float64(0.825)), 'c': (np.float64(0.775), np.float64(0.819)), 'd': (np.float64(0.797), np.float64(0.842)), 'aff': (np.float64(0.652), np.float64(0.701)), 'syn1': (np.float64(0.722), np.float64(0.776)), 'syn2': (np.float64(0.795), np.float64(0.837))} ICV est 1.388
b 10.8
c 14.9
d 30.3
001 [ 0.3  6.1  5.4  7.7  4.3 35.1] {'b': (np.float64(0.848), np.float64(0.867)), 'c': (np.float64(0.845), np.float64(0.866)), 'd': (np.float64(0.86), np.float64(0.88)), 'aff': (np.float64(0.688), np.float64(0.748)), 'syn1': (np.float64(0.813), np.float64(0.823)), 'syn2': (np.float64(0.859), np.float64(0.88))} ICV est 1.73
b 10.4
c 15.0
d 29.9
120 [ 0.4  6.   5.1 11.5  5.  34.8] {'b': (np.float64(0.786), np.float64(0.844)), 'c': (np.float64(0.783), np.float64(0.84)), 'd': (np.float64(0.801), np.float64(0.859)), 'aff': (np.float64(0.601), np.float64(0.669)), 'syn1': (np.float64(0.738), np.float64(0.804)), 'syn2': (np.float64(0.8), np.float64(0.858))} ICV est 2.021
Shell cwd was reset to
```

**Agent**

"b" is good enough at about 38 s per subject, so roughly 28 min for everyone. I'll put this in the entry's helper module, adding coregistration of the maps to the T1, and check it on four subjects.

**Agent calls Bash**

```bash
mkdir -p entries/shao-2024; cat > entries/shao-2024/bbb.py <<'E'
"""Loading, normalization and measures for OPENNEURO:ds005529 (Shao et al. 2024, doi:10.7554/elife.96155).

Where the choices come from. "M1" to "M6" are the method blocks at the head of claims/shao-2024.yaml, which
cite the paper.

- Normalization (M1; Methods, "Image preprocessing"). The maps are coregistered to the T1w image through M0
  and normalized to MNI space at 2 mm. The paper used SPM12, which needs MATLAB and cannot be installed in
  a locked Python environment. ANTs does both steps here, driven by SPM12's own tissue priors (TPM.nii), so
  that the target space is SPM12's. Tissue classes come from a Gaussian mixture with the warped priors, the
  model of SPM12's segmentation, with SPM12's numbers of Gaussians except for soft tissue and air.
  This substitution is a deviation.
- Interpolation (standard choice). Linear, normalized by the interpolated brain mask, so that the zeros
  outside the slices do not enter the values. A voxel with under half of its weight in the mask is missing.
- M0 alignment. In 14 subjects the M0 header does not agree with the headers of the maps, while voxel
  (i, j, k) of a map is voxel (i, j, k + 1) of M0 in every subject. M0 is therefore placed by the
  header of the maps (see the notebook's finding cell).
"""
import os

for _v in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import gzip
import hashlib
import io
import json
import tarfile
import tempfile
import time
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
from scipy.io import loadmat

DATASET, TAG = "ds005529", "1.0.1"
MAPS = ("kw", "CBF", "ATT")
RACE = {0: "undocumented (0)", 1: "White", 2: "Latinx", 3: "African American", 4: "Asian"}
AAL_URL = "https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz"
AAL_SHA = "1a2817b2745ceae8e92f97a82b8a8390965d8b636dd890348de7c908da18975b"
TPM_URL = "https://raw.githubusercontent.com/spm/spm12/3085dac00ac804adb190a7e82c6ef11866c8af02/tpm/TPM.nii"
TPM_SHA = "259527f0d92ca5eb0c21684f854e9d8cd7104f9f6a7ebf17ee98de420d9fc68f"
SHAPE = (91, 109, 91)
AFF = np.array([[-2.0, 0, 0, 90], [0, 2, 0, -126], [0, 0, 2, -72], [0, 0, 0, 1]])


# ---------------------------------------------------------------- reading

def fetch(url, tries=5):
    """The bytes at a URL, in memory."""
    for n in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if n == tries - 1:
                raise
            time.sleep(2 ** n)


def list_files(tag=TAG):
    """Files of the pinned snapshot, by name, each with size, checksum (`id`) and pinned URL."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=120) as f:
        d = json.load(f)
    return {x["filename"]: x for x in d["data"]["snapshot"]["files"] if not x["directory"]}


def nifti(files, name):
    b = fetch(files[name]["urls"][0])
    return nib.Nifti1Image.from_bytes(gzip.decompress(b) if name.endswith(".gz") else b)


def mat(files, name):
    m = loadmat(io.BytesIO(fetch(files[name]["urls"][0])))
    return next(v for k, v in m.items() if not k.startswith("_")).ravel()


def load_subject(files, s):
    """Demographics and native maps of one subject ("001" to "186")."""
    b = f"sub-{s}/BBB_data/sub-{s}_"
    age, sex = mat(files, b + "age_gender.mat")
    im = {k: nifti(files, b + k + ".nii") for k in MAPS + ("M0",)}
    return dict(s=s, age=int(age), sex=int(sex), race=int(mat(files, b + "race.mat")[0]),
                icv=float(mat(files, b + "ICV.mat")[0]), t1_id=files[f"sub-{s}/anat/sub-{s}_T1w.nii.gz"]["id"],
                affine=im["kw"].affine, m0_affine=im["M0"].affine, zooms=im["kw"].header.get_zooms(),
                M0=im["M0"].get_fdata(dtype="float32"),
                **{k: im[k].get_fdata(dtype="float32") for k in MAPS})


def load_all(files):
    """Every subject's native maps, and a table of demographics with `scan_of`, the person each scan is of."""
    ids = [f"{i:03d}" for i in range(1, 187)]
    with ThreadPoolExecutor(16) as ex:
        subs = list(ex.map(lambda s: load_subject(files, s), ids))
    t = pd.DataFrame([{k: d[k] for k in ("s", "age", "sex", "race", "icv", "t1_id")} for d in subs])
    t["scan_of"] = t.groupby("t1_id").s.transform("min")
    return subs, t


# ---------------------------------------------------------------- atlas and priors

def load_aal():
    """AAL for SPM12: label volume on the 2 mm MNI grid, and {code: name}."""
    b = fetch(AAL_URL)
    assert hashlib.sha256(b).hexdigest() == AAL_SHA, "the AAL archive has changed"
    t = tarfile.open(fileobj=io.BytesIO(b))
    im = nib.Nifti1Image.from_bytes(t.extractfile("aal/ROI_MNI_V4.nii").read())
    assert im.shape == SHAPE and np.allclose(im.affine, AFF)
    rows = [r.split() for r in t.extractfile("aal/ROI_MNI_V4.txt").read().decode().splitlines() if r.strip()]
    return np.asarray(im.dataobj).astype(int), {int(r[2]): r[1] for r in rows}


def load_tpm():
    """SPM12 tissue priors on the 2 mm grid: GM, WM, CSF, bone, soft tissue, air."""
    from nibabel.processing import resample_from_to
    b = fetch(TPM_URL)
    assert hashlib.sha256(b).hexdigest() == TPM_SHA
    t = nib.Nifti1Image.from_bytes(b)
    d = t.get_fdata(dtype="float32")
    return np.stack([resample_from_to(nib.Nifti1Image(d[..., i], t.affine), (SHAPE, AFF), order=1)
                     .get_fdata(dtype="float32") for i in range(6)], -1)


# ---------------------------------------------------------------- normalization

def _ants_image(d, A):
    import ants
    L = np.diag([-1, -1, 1.0]) @ A[:3, :3]
    sp = np.linalg.norm(L, axis=0)
    U, _, V = np.linalg.svd(L / sp)
    return ants.from_numpy(np.asarray(d, "float32"), origin=list(np.diag([-1, -1, 1.0]) @ A[:3, 3]),
                           spacing=list(map(float, sp)), direction=U @ V)


def segment(img, priors, n_iter=20, ng=(2, 2, 2, 3, 4, 2)):
    """Tissue posteriors by EM of a Gaussian mixture with spatial priors, fitted on every 5th voxel."""
    X = img.ravel().astype("float32")
    PP = np.stack([p.ravel() for p in priors], -1).astype("float32") + 1e-4
    PP /= PP.sum(1, keepdims=True)
    x, P = X[::5], PP[::5]
    lab = np.repeat(np.arange(6), ng)
    N = np.array(ng)[lab]
    mu, o = np.zeros(len(lab), "float32"), np.argsort(x, kind="stable")
    for k in range(6):
        c = np.cumsum(P[o, k])
        c /= c[-1]
        mu[lab == k] = x[o][np.searchsorted(c, (np.arange(ng[k]) + 1) / (ng[k] + 1))]
    v0 = np.var(x)
    va, mg = np.full(len(lab), v0 / 20, "float32"), (1 / N).astype("float32")

    def post(x, P):
        L = mg * P[:, lab] * np.exp(-0.5 * (x[:, None] - mu) ** 2 / va) / np.sqrt(va) + 1e-30
        return L / L.sum(1, keepdims=True)

    for _ in range(n_iter):
        L = post(x, P)
        n = L.sum(0) + 1e-6
        mu = ((L * x[:, None]).sum(0) / n).astype("float32")
        va = ((L * (x[:, None] - mu) ** 2).sum(0) / n + 1e-3 * v0).astype("float32")
        for k in range(6):
            mg[lab == k] = n[lab == k] / n[lab == k].sum()
    L = post(X, PP)
    return [L[:, lab == k].sum(1).reshape(img.shape).astype("float32") for k in range(6)]


def _dice(a, b):
    return float(2 * (a & b).sum() / (a.sum() + b.sum()))


_G = {}


def _init(tpm, mask):
    """Worker set-up: the registration targets, built once."""
    import ants
    warnings.filterwarnings("ignore")
    # A T1-like head image made from the priors (a contrast for mutual information only).
    _G["head"] = _ants_image(tpm @ np.array([0.65, 1, 0.25, 0.15, 0.55, 0], "float32"), AFF)
    _G["pri"] = [_ants_image(tpm[..., i], AFF) for i in range(6)]
    _G["fm"] = ants.iMath(_ants_image((tpm[..., :3].sum(-1) > 0.5).astype("float32"), AFF), "MD", 6)
    _G["tpm"], _G["mask"] = tpm, mask


def normalize(job):
    """One T1w image and the scans that carry it, to MNI space.

    Returns, for each scan, kw, CBF and ATT in the voxels of the analysis mask (NaN where missing) and the
    person's gray and white matter probabilities there, with measures of how well the steps worked.
    """
    import ants
    url, scans = job
    G, out, old = _G, [], tempfile.tempdir
    with tempfile.TemporaryDirectory() as tmp:
        tempfile.tempdir = tmp
        try:
            t1 = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(url)))
            im = ants.resample_image(_ants_image(t1.get_fdata(dtype="float32"), t1.affine), (2, 2, 2), False, 0)
            im = ants.iMath(im, "TruncateIntensity", 0.001, 0.999)
            im = ants.n4_bias_field_correction(im, shrink_factor=4, convergence={"iters": [25, 25], "tol": 1e-5})
            idt = os.path.join(tmp, "identity.mat")
            ants.write_transform(ants.create_ants_transform(transform_type="AffineTransform", dimension=3), idt)
            # Affine from the header's position (as SPM12 starts), then a coarse nonlinear step on the head.
            a = ants.registration(G["head"], im, "Affine", initial_transform=idt, mask=G["fm"],
                                  mask_all_stages=True, random_seed=1)
            r = ants.registration(G["head"], im, "SyNOnly", initial_transform=a["fwdtransforms"][0],
                                  syn_metric="mattes", reg_iterations=(40, 20, 0), random_seed=1)
            pri = [ants.apply_transforms(im, p, r["invtransforms"], whichtoinvert=[True, False],
                                         defaultvalue=float(j == 5)).numpy() for j, p in enumerate(G["pri"])]
            seg = [im.new_image_like(x) for x in segment(im.numpy(), pri)]
            # Final step on gray and white matter against the priors.
            r2 = ants.registration(G["pri"][0], seg[0], "SyNOnly", initial_transform=r["fwdtransforms"],
                                   syn_metric="meansquares", reg_iterations=(20, 10, 0),
                                   multivariate_extras=[("meansquares", G["pri"][1], seg[1], 1, 0)], random_seed=1)
            fwd = r2["fwdtransforms"]
            warp = lambda x, tr: ants.apply_transforms(G["pri"][0], x, tr).numpy()
            gm, wm = warp(seg[0], fwd), warp(seg[1], fwd)
            q = dict(dice_gm=_dice(gm > 0.5, G["tpm"][..., 0] > 0.5), dice_wm=_dice(wm > 0.5, G["tpm"][..., 1] > 0.5),
                     icv_est=float(sum(s.numpy().sum() for s in seg[:3]) * 8))
            brain = im.new_image_like((sum(s.numpy() for s in seg[:3]) > 0.5).astype("float32"))
            for d in scans:
                A = d["affine"].copy()
                A0 = A.copy()
                A0[:3, 3] -= A[:3, 2]  # M0 has one more slice below
                m0 = _ants_image(d["M0"], A0)
                c = ants.registration(im, m0, "Rigid", initial_transform=idt, random_seed=1, aff_metric="mattes",
                                      aff_sampling=32)["fwdtransforms"]
                k = d["kw"] > 0
                e = dict(s=d["s"], **q)
                for nm, tr in (("header", []), ("coreg", c)):
                    b = ants.apply_transforms(im, _ants_image(k.astype("float32"), A), tr or [idt]).numpy()
                    f = ants.apply_transforms(im, _ants_image(d["CBF"], A), tr or [idt]).numpy()
                    w = b > 0.5
                    e["r_" + nm] = float(np.corrcoef(f[w], seg[0].numpy()[w])[0, 1])
                    e["in_" + nm] = float(brain.numpy()[w].mean())
                p = np.array(ants.read_transform(c[0]).parameters)
                R = p[:9].reshape(3, 3)
                e["rot_deg"] = float(np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))))
                # displacement of the middle of the slab
                mid = (np.diag([-1, -1, 1.0]) @ (A @ [32, 32, 6, 1])[:3])
                x = ants.apply_ants_transform_to_point(ants.invert_ants_transform(ants.read_transform(c[0])), mid)
                e["shift_mm"] = float(np.linalg.norm(np.array(x) - mid))
                kk = warp(_ants_image(k.astype("float32"), A), fwd + c)
                ok = kk > 0.5
                for m in MAPS:
                    v = warp(_ants_image(d[m] * k, A), fwd + c)
                    e[m] = np.where(ok, v / np.maximum(kk, 1e-3), np.nan)[G["mask"]].astype("float32")
                e["gm"], e["wm"] = gm[G["mask"]].astype("float32"), wm[G["mask"]].astype("float32")
                out.append(e)
        finally:
            tempfile.tempdir = old
    return out


def normalize_all(files, subs, tpm, mask, workers=4):
    """All scans. Scans that carry the same T1w file share its segmentation and warp."""
    by = {}
    for d in subs:
        by.setdefault(d["t1_id"], []).append(d)
    jobs = [(files[f"sub-{v[0]['s']}/anat/sub-{v[0]['s']}_T1w.nii.gz"]["urls"][0], v) for v in by.values()]
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(tpm, mask)) as ex:
        res = sorted((e for r in ex.map(normalize, jobs) for e in r), key=lambda e: e["s"])
    arr = {k: np.stack([e.pop(k) for e in res]) for k in MAPS + ("gm", "wm")}
    return arr, pd.DataFrame(res)
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,os,time,pickle;sys.path.insert(0,"entries/shao-2024")
import bbb,numpy as np
from concurrent.futures import ThreadPoolExecutor
F=bbb.list_files();tpm=bbb.load_tpm();mask=tpm[...,:3].sum(-1)>.5;print(mask.sum())
subs=[bbb.load_subject(F,s) for s in sys.argv[1:]]
t=time.time();a,q=bbb.normalize_all(F,subs,tpm,mask);print(time.time()-t);print(q.round(3).T)
pickle.dump((a,q,mask),open(os.environ["TMPDIR"]+"/w/t1.pkl","wb"))
E
cd $TMPDIR/w; . v/bin/activate; timeout 280 python t1.py 001 100 172 120
```

```
236204
46.527414083480835
                   0            1          2            3
s                001          100        120          172
dice_gm        0.858        0.785      0.786        0.806
dice_wm        0.876        0.826      0.843        0.839
icv_est    1730014.5  1387089.625  2025838.0  1636405.375
r_header       0.283        0.117      0.245         0.31
in_header      0.804         0.75      0.754        0.737
r_coreg        0.273        0.089      0.208        0.242
in_coreg       0.816        0.773      0.823        0.747
rot_deg        1.648        1.382      3.608       21.913
shift_mm       3.774         7.28     10.471       18.361
Shell cwd was reset to
```

**Agent**

Coregistration made the fit worse: the CBF–gray matter correlation drops, and sub-172 rotates by 22°. The maps' headers may already be coregistered to the T1, so I'll look at it directly.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/v1.py <<'E'
import sys,os;sys.path.insert(0,"entries/shao-2024")
import bbb,numpy as np,nibabel as nib,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
from nibabel.processing import resample_from_to
F=bbb.list_files();ids=sys.argv[1:]
fig,ax=plt.subplots(len(ids),4,figsize=(15,3.6*len(ids)))
for r,s in enumerate(ids):
    d=bbb.load_subject(F,s);t=bbb.nifti(F,f"sub-{s}/anat/sub-{s}_T1w.nii.gz")
    c=(d["affine"]@[32,31,6,1])[:3]
    # grids in scanner axes around slab centre
    def grid(axis):
        A=np.eye(4)*1.5;A[3,3]=1;sh=[160,160,120];sh[axis]=1;A[:3,3]=c-[120,120,90];A[axis,3]=c[axis];return tuple(sh),A
    Am=d["affine"].copy();Am[:3,3]-=Am[:3,2]
    for j,(axis,im) in enumerate([(2,"M0"),(0,"M0"),(2,"CBF"),(0,"CBF")]):
        g=grid(axis);T=resample_from_to(t,g,order=1).get_fdata().squeeze();X=resample_from_to(nib.Nifti1Image(d[im],Am if im=="M0" else d["affine"]),g,order=1).get_fdata().squeeze()
        a=ax[r,j];a.imshow(T.T,origin="lower",cmap="gray",vmax=np.percentile(T,99));a.contour(X.T,levels=[np.percentile(d["M0"],97)*.3] if im=="M0" else [3,55],colors=["r","y"][:1 if im=="M0" else 2],linewidths=.8);a.set_title(f"{s} {im} in header space");a.axis("off")
plt.tight_layout();plt.savefig(os.environ["TMPDIR"]+"/w/v1.png",dpi=60)
E
cd $TMPDIR/w; . v/bin/activate; python v1.py 001 100 172 120; echo $TMPDIR
```

```
/tmp/claude-1001
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/v1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > strip.py <<'E'
import sys;sys.path.insert(0,"entries/shao-2024")
import bbb,numpy as np,pandas as pd,os
from nibabel.processing import resample_from_to
from concurrent.futures import ProcessPoolExecutor
F=bbb.list_files();df=pd.read_pickle("meta.pkl").set_index("s")
def f(s):
    t=bbb.nifti(F,f"sub-{s}/anat/sub-{s}_T1w.nii.gz");d=t.get_fdata(dtype="float32");k=bbb.nifti(F,f"sub-{s}/BBB_data/sub-{s}_kw.nii")
    v=abs(np.linalg.det(t.affine[:3,:3]));b=d>.05*np.percentile(d[d>0],95)
    K=k.get_fdata()>0;i,j,l=np.where(K);p=np.linalg.inv(t.affine)@k.affine@np.vstack([i,j,l,np.ones(len(i))]);p=np.round(p[:3]).astype(int)
    ok=((p>=0)&(p.T<d.shape).T).all(0);ins=np.zeros(len(i));ins[ok]=b[tuple(p[:,ok])]
    return s,b.sum()*v/1e6,df.icv[s]/1e6,d.shape,np.round(t.header.get_zooms(),2).tolist(),ins.mean(),(d<0).sum(),t.affine[:3,:3]@(np.array(d.shape)/2)+t.affine[:3,3]
if __name__=="__main__":
    with ProcessPoolExecutor(4) as e:r=pd.DataFrame(list(e.map(f,df.index,chunksize=4)),columns="s vol icv shape zoom inside neg ctr".split())
    r["ratio"]=r.vol/r.icv;print(r.describe());print(r["shape"].value_counts().head(8));print(r.zoom.astype(str).value_counts().head());print(r.sort_values("ratio").iloc[[0,1,2,3,-6,-5,-4,-3,-2,-1]]);print(r.sort_values("inside").head(12))
    c=np.stack(r.ctr);print(np.percentile(c,[0,5,50,95,100],axis=0).round(0))
E
time timeout 280 python strip.py
```

```
vol         icv      inside    neg       ratio
count  186.000000  186.000000  186.000000  186.0  186.000000
mean     1.751619    1.496067    0.748333    0.0    1.184626
std      0.513527    0.163483    0.051376    0.0    0.374647
min      1.109659    1.141707    0.602804    0.0    0.679661
25%      1.409757    1.373121    0.714657    0.0    0.963309
50%      1.598126    1.485354    0.754847    0.0    1.053636
75%      1.889163    1.615077    0.784030    0.0    1.262547
max      3.467755    2.047144    0.955070    0.0    2.434466
shape
(176, 256, 256)    50
(256, 256, 176)    37
(300, 320, 208)    25
(208, 300, 320)    19
(176, 240, 256)    18
(192, 240, 256)    14
(240, 256, 192)    13
(240, 256, 176)     6
Name: count, dtype: int64
zoom
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/    r\["ratio"\]=r.vol\/r.icv;/    r["ratio"]=r.vol\/r.icv;r.to_pickle("strip.pkl");/' strip.py; cat > v2.py <<'E'
import sys,os;sys.path.insert(0,"entries/shao-2024")
import bbb,numpy as np,pandas as pd,nibabel as nib,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
from nibabel.processing import resample_from_to
from concurrent.futures import ThreadPoolExecutor
r=pd.read_pickle("strip.pkl");print(np.histogram(r.ratio,np.arange(.6,2.6,.1)))
F=bbb.list_files();q=r[(r.ratio>1.15)].sort_values("ratio");print(len(q));q=q.iloc[::max(1,len(q)//28)][:28]
q=pd.concat([q.iloc[:28]])
def g(s):
    t=bbb.nifti(F,f"sub-{s}/anat/sub-{s}_T1w.nii.gz");A=np.eye(4)*3;A[3,3]=1;A[:3,3]=[0,-130,-110];return resample_from_to(t,((1,80,70),A),order=1).get_fdata()[0]
im=list(ThreadPoolExecutor(4).map(g,q.s));fig,ax=plt.subplots(4,7,figsize=(14,8))
for a,i,s,x in zip(ax.ravel(),im,q.s,q.ratio): a.imshow(i.T,origin="lower",cmap="gray",vmax=np.percentile(i,99)+1);a.set_title(f"{s} {x:.2f}");a.axis("off")
plt.tight_layout();plt.savefig("v2.png",dpi=60)
E
python strip.py >/dev/null; python v2.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/v2.png"
}
```

```
(array([ 4, 10, 13, 35, 48, 21, 13,  2,  7,  4,  3,  4,  5,  9,  3,  1,  2,
        1,  1]), array([0.6, 0.7, 0.8, 0.9, 1. , 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8,
       1.9, 2. , 2.1, 2.2, 2.3, 2.4, 2.5]))
62
Shell cwd was reset to
```

Result: no output.

**Agent**

Every T1w is skull-stripped, some with neck left in. So: a brain-only target, and the maps placed by their headers. Retesting, including the hard cases.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/p2.py <<'E'
p="entries/shao-2024/bbb.py";s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60];s=s.replace(a,b)
i=s.index('- M0 alignment.');j=s.index('"""\nimport os')
s=s[:i]+'''- Coregistration. The headers of the maps already place them on the T1w image (checked in the notebook's
  sanity cell), so this step of M1 is not repeated. M0 is not needed.
- The T1w images are skull-stripped, many with part of the neck left. The target is therefore a brain
  made from the priors, and a fourth class takes what is left outside the brain.
'''+s[j:]
rep('''- Normalization (M1; Methods, "Image preprocessing"). The maps are coregistered to the T1w image through M0
  and normalized to MNI space at 2 mm.''','''- Normalization (M1; Methods, "Image preprocessing"). The maps are normalized to MNI space at 2 mm through
  the T1w image.''')
rep('''ANTs does both steps here, driven by''','''ANTs does it here, driven by''')
rep('''model of SPM12's segmentation, with SPM12's numbers of Gaussians except for soft tissue and air.''','''model of SPM12's segmentation.''')
a=s.index("def segment(");b=s.index("def _dice")
s=s[:a]+'''def segment(img, priors, n_iter=20, ng=(2, 2, 2, 3)):
    """Tissue posteriors (GM, WM, CSF, other) by EM of a Gaussian mixture with spatial priors.

    Fitted on every 3rd voxel of the stripped image and applied to all of them; zero outside it.
    """
    full = img.ravel().astype("float32")
    inside = full > 0.02 * np.percentile(full[full > 0], 95)
    X = full[inside]
    PP = np.stack([p.ravel()[inside] for p in priors], -1).astype("float32") + 1e-4
    PP /= PP.sum(1, keepdims=True)
    x, P = X[::3], PP[::3]
    lab = np.repeat(np.arange(len(ng)), ng)
    N = np.array(ng)[lab]
    mu, o = np.zeros(len(lab), "float32"), np.argsort(x, kind="stable")
    for k in range(len(ng)):
        c = np.cumsum(P[o, k])
        c /= c[-1]
        mu[lab == k] = x[o][np.searchsorted(c, (np.arange(ng[k]) + 1) / (ng[k] + 1))]
    v0 = np.var(x)
    va, mg = np.full(len(lab), v0 / 20, "float32"), (1 / N).astype("float32")

    def post(x, P):
        L = mg * P[:, lab] * np.exp(-0.5 * (x[:, None] - mu) ** 2 / va) / np.sqrt(va) + 1e-30
        return L / L.sum(1, keepdims=True)

    for _ in range(n_iter):
        L = post(x, P)
        n = L.sum(0) + 1e-6
        mu = ((L * x[:, None]).sum(0) / n).astype("float32")
        va = ((L * (x[:, None] - mu) ** 2).sum(0) / n + 1e-3 * v0).astype("float32")
        for k in range(len(ng)):
            mg[lab == k] = n[lab == k] / n[lab == k].sum()
    L, out = post(X, PP), []
    for k in range(len(ng)):
        v = np.zeros(full.shape, "float32")
        v[inside] = L[:, lab == k].sum(1)
        out.append(v.reshape(img.shape))
    return out


'''+s[b:]
rep('''    # A T1-like head image''','''    # A T1-like brain image''')
rep('''[0.65, 1, 0.25, 0.15, 0.55, 0]''','''[0.65, 1, 0.25, 0, 0, 0]''')
rep('''    _G["pri"] = [_ants_image(tpm[..., i], AFF) for i in range(6)]''','''    _G["pri"] = [_ants_image(x, AFF) for x in (tpm[..., 0], tpm[..., 1], tpm[..., 2], tpm[..., 3:].sum(-1))]''')
rep('''syn_metric="mattes", reg_iterations=(40, 20, 0),''','''mask=G["fm"], mask_all_stages=True, syn_metric="mattes",
                                  reg_iterations=(40, 20, 0),''')
rep("then a coarse nonlinear step on the head","then a coarse nonlinear step")
rep("float(j == 5)","float(j == 3)")
a=s.index('            brain = im.new_image_like(');b=s.index('                kk = warp(')
s=s[:a]+'''            inv = [ants.apply_transforms(seg[0], G["pri"][j], r2["invtransforms"],
                                         whichtoinvert=[True, False, False][:len(r2["invtransforms"])]) for j in ()]
            for d in scans:
                A, k = d["affine"], d["kw"] > 0
                e = dict(s=d["s"], **q)
'''+s[b:]
s=s.replace('''            inv = [ants.apply_transforms(seg[0], G["pri"][j], r2["invtransforms"],
                                         whichtoinvert=[True, False, False][:len(r2["invtransforms"])]) for j in ()]
''','')
rep("A), fwd + c)","A), fwd)")
rep('''                e["gm"], e["wm"] =''','''                w = ok & (gm + wm > 0.5)
                e["r_cbf_gm"] = float(np.corrcoef((warp(_ants_image(d["CBF"], A), fwd))[w], gm[w])[0, 1])
                e["covered"] = float(ok[G["mask"]].mean())
                e["gm"], e["wm"] =''')
rep("seg[:3]) * 8))","seg[:3]) * 8 / 1e6))")
open(p,"w").write(s)
E
cd $TMPDIR/w; . v/bin/activate; python p2.py; sed -i 's/,open(os.environ\["TMPDIR"\]+"\/w\/t1.pkl"/,open(os.environ["TMPDIR"]+"\/w\/t1.pkl"/' t1.py; timeout 280 python t1.py 001 124 165 067; cat > v3.py <<'E'
import pickle,numpy as np,matplotlib,sys;matplotlib.use("Agg");import matplotlib.pyplot as plt
sys.path.insert(0,"entries/shao-2024");import bbb
a,q,mask=pickle.load(open("t1.pkl","rb"));aal,_=bbb.load_aal();n=len(q);fig,ax=plt.subplots(n,6,figsize=(15,3.2*n))
def vol(v): x=np.full(bbb.SHAPE,np.nan);x[mask]=v;return x
for r in range(n):
    for c,(k,ix) in enumerate([("gm",36),("gm","s"),("CBF",36),("CBF","s"),("kw",36),("ATT",36)]):
        v=vol(a[k][r]);f=(lambda z:z[:,:,36]) if ix==36 else (lambda z:z[44])
        ax[r,c].imshow(f(v).T,origin="lower",cmap="viridis");ax[r,c].contour(f(aal>0).T,[.5],colors="w",linewidths=.6);ax[r,c].set_title(q.s[r]+k);ax[r,c].axis("off")
plt.tight_layout();plt.savefig("v3.png",dpi=60)
E
python v3.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/v3.png"
}
```

```
236204
39.984001874923706
              0      1      2      3
s           001    067    124    165
dice_gm   0.765  0.802   0.79  0.783
dice_wm   0.839  0.837  0.816  0.842
icv_est   1.604  1.577  2.246  1.255
r_cbf_gm  0.287   0.22  0.272  0.344
covered   0.849   0.91  0.901  0.949
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/full.py <<'E'
import sys,os,time,pickle;sys.path.insert(0,"entries/shao-2024")
import bbb,numpy as np,resource
if __name__=="__main__":
    F=bbb.list_files();tpm=bbb.load_tpm();mask=tpm[...,:3].sum(-1)>.5
    subs,tab=bbb.load_all(F);t=time.time();a,q=bbb.normalize_all(F,subs,tpm,mask);print("min",(time.time()-t)/60,"peak GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    np.savez(os.environ["TMPDIR"]+"/w/norm.npz",mask=mask,**a);q.to_pickle(os.environ["TMPDIR"]+"/w/q.pkl");tab.to_pickle(os.environ["TMPDIR"]+"/w/tab.pkl")
    print(q.describe().round(3).T);print(q.sort_values("r_cbf_gm").head(8).round(3));print(q.sort_values("dice_gm").head(8).round(3));print(tab.scan_of.nunique())
E
cp entries/shao-2024/bbb.py $TMPDIR/w/bbb_snapshot.py; cd $TMPDIR/w; . v/bin/activate; python full.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/part2.py <<'E'


# ---------------------------------------------------------------- regions (M2)

FRONTAL = ("Precentral", "Frontal_", "Rolandic_Oper", "Supp_Motor_Area", "Olfactory", "Rectus", "Paracentral_Lobule")
PARIETAL = ("Postcentral", "Parietal_", "SupraMarginal", "Angular", "Precuneus")
LAT_TEMPORAL = ("Heschl", "Temporal_")
TEMPORAL = LAT_TEMPORAL + ("Fusiform", "Hippocampus", "ParaHippocampal", "Amygdala")
OCCIPITAL = ("Calcarine", "Cuneus", "Lingual", "Occipital_")
REGIONS = ("Gray matter", "White matter", "Frontal lobe", "Temporal lobe", "Parietal lobe", "ACC", "PCC", "Precuneus",
           "Caudate", "Putamen", "Amygdala", "Hippocampus", "PHG", "MTL")


def label_mask(aal, names, prefixes, drop=()):
    """Voxels of the AAL labels whose name starts with one of `prefixes` (and none of `drop`)."""
    c = [k for k, n in names.items() if n.startswith(tuple(prefixes)) and not (drop and n.startswith(tuple(drop)))]
    assert c, prefixes
    return np.isin(aal, c)


def region_masks(aal, names, lobes, mtl):
    """AAL masks of the 12 regions AAL defines. lobes: "all" labels of the lobe, or "apart", without the labels
    the paper reports on their own. mtl: "2" hippocampus and PHG, "3" with the amygdala."""
    f = lambda *p, drop=(): label_mask(aal, names, p, drop)
    own = ("Precuneus", "Hippocampus", "ParaHippocampal", "Amygdala") if lobes == "apart" else ()
    return {"Frontal lobe": f(*FRONTAL), "Temporal lobe": f(*TEMPORAL, drop=own), "Parietal lobe": f(*PARIETAL, drop=own),
            "ACC": f("Cingulum_Ant"), "PCC": f("Cingulum_Post"), "Precuneus": f("Precuneus"), "Caudate": f("Caudate"),
            "Putamen": f("Putamen"), "Amygdala": f("Amygdala"), "Hippocampus": f("Hippocampus"),
            "PHG": f("ParaHippocampal"), "MTL": f(*(("Hippocampus", "ParaHippocampal") + (("Amygdala",) if mtl == "3" else ())))}


def regional_values(arr, mask, aal, names, tpm, tissue, voxels, lobes, mtl):
    """{measure: table of subjects by region}. Missing voxels (outside the slices) are left out of the means.

    tissue: what GM and WM are. "subject" (the person's own segmentation > 0.5), "tpm" (SPM12's tissue map > 0.5)
    or "aal" (GM only: the union of the AAL regions, without the cerebellum; WM as "tpm").
    voxels: "all" voxels of an AAL region, or "gm", those with the person's gray matter probability > 0.5.
    """
    rm = {k: v[mask] for k, v in region_masks(aal, names, lobes, mtl).items()}
    cereb = label_mask(aal, names, ("Cerebelum", "Vermis"))
    gm, wm = arr["gm"] > 0.5, arr["wm"] > 0.5
    g = {"subject": gm, "tpm": tpm[..., 0][mask] > 0.5, "aal": ((aal > 0) & ~cereb)[mask]}[tissue]
    w = wm if tissue == "subject" else tpm[..., 1][mask] > 0.5
    out = {}
    for m in MAPS:
        x = arr[m]
        ok = np.isfinite(x)
        x0 = np.where(ok, x, 0)
        mean = lambda sel: (x0 * sel).sum(1) / (ok & sel).sum(1)
        d = {"Gray matter": mean(g), "White matter": mean(w)}
        for k, v in rm.items():
            v = np.where(v)[0]
            s = ok[:, v] & gm[:, v] if voxels == "gm" else ok[:, v]
            n = s.sum(1)
            d[k] = np.where(n > 0, (x0[:, v] * s).sum(1) / np.maximum(n, 1), np.nan)
        out[m] = pd.DataFrame(d)[list(REGIONS)]
    return out


# ---------------------------------------------------------------- MARS (M3)
# Friedman (1991), as the SAS 9.4 ADAPTIVEREG manual describes it, with its defaults where the paper gives none: at most
# 21 basis functions, interaction order 2, knots spaced by Friedman's rule with alpha = 0.05, and a penalty of
# 2 degrees of freedom per basis function. A term is a tuple of factors: ("age", knot, +1 or -1) for a hinge,
# ("age",) for a linear age, ("sex",) for the male indicator, ("race", levels) for a set of race codes.

def _factor(f, age, sex, race):
    if f[0] == "age":
        return age if len(f) == 1 else np.maximum(f[2] * (age - f[1]), 0.0)
    if f[0] == "sex":
        return (sex == (f[1] if len(f) > 1 else 1)).astype(float)
    return np.isin(race, f[1]).astype(float)


def design(terms, age, sex, race):
    age, sex, race = (np.asarray(v, float) for v in (age, sex, race))
    X = np.ones((len(age), len(terms)))
    for j, t in enumerate(terms):
        for f in t:
            X[:, j] *= _factor(f, age, sex, race)
    return X


def _knots(age, n_var, alpha=0.05):
    """Candidate knots: observed ages, spaced by Friedman's rule as in the SAS manual (option ALPHA=)."""
    a = np.sort(age)
    n = len(a)
    L = max(1, int(-np.log2(-np.log(1 - alpha) / (n_var * n)) / 2.5))
    e = max(1, int(3 - np.log2(alpha / n_var)))
    return np.unique(a[e:n - e:L])


def _race_sets(race):
    lv = sorted(set(race.astype(int)))
    sets = []
    for b in range(1, 2 ** (len(lv) - 1)):
        sets.append((tuple(x for i, x in enumerate(lv) if b >> i & 1), tuple(x for i, x in enumerate(lv) if not b >> i & 1)))
    return sets


def _forward(y, age, sex, race, use_race, forced, max_basis):
    n = len(y)
    kn = _knots(age, 3 if use_race else 2)
    terms = [()] + forced
    X = design(terms, age, sex, race)
    Q = np.linalg.qr(X)[0]
    fpairs = [(("age", float(k), 1), ("age", float(k), -1)) for k in kn] + [(("sex", 1), ("sex", 0))]
    if use_race:
        fpairs += [(("race", a), ("race", b)) for a, b in _race_sets(race)]
    FP = np.stack([np.stack([_factor(f, age, sex, race) for f in p]) for p in fpairs])  # pairs x 2 x n
    r = y - Q @ (Q.T @ y)
    parents = [0]
    while len(terms) + 1 <= max_basis:
        best = (0, None)
        for p in parents:
            t = terms[p]
            if len(t) >= 2:
                continue
            use = [i for i, fp in enumerate(fpairs) if not any(f[0] == fp[0][0] for f in t)]
            C = FP[use] * design([t], age, sex, race)[:, 0]
            C = C - (C @ Q) @ Q.T
            a, b = C[:, 0], C[:, 1]
            saa, sbb, sab = (a * a).sum(1), (b * b).sum(1), (a * b).sum(1)
            ay, by = a @ r, b @ r
            tol = 1e-8 * n
            one = np.maximum(np.where(saa > tol, ay ** 2 / np.maximum(saa, tol), 0), np.where(sbb > tol, by ** 2 / np.maximum(sbb, tol), 0))
            det = saa * sbb - sab ** 2
            two = np.where(det > 1e-8 * np.maximum(saa * sbb, tol), (ay ** 2 * sbb - 2 * ay * by * sab + by ** 2 * saa) / np.where(det > 0, det, 1), one)
            j = int(np.argmax(two))
            if two[j] > best[0] * (1 + 1e-12):
                best = (two[j], (p, fpairs[use[j]]))
        if best[1] is None or best[0] < 1e-6 * (r @ r):
            break
        p, pair = best[1]
        for f in pair:
            c = design([terms[p] + (f,)], age, sex, race)[:, 0]
            e = c - Q @ (Q.T @ c)
            e -= Q @ (Q.T @ e)
            if e @ e > 1e-8 * n:  # a column already spanned is not added
                terms.append(terms[p] + (f,))
                parents.append(len(terms) - 1)
                Q = np.column_stack([Q, e / np.sqrt(e @ e)])
        r = y - Q @ (Q.T @ y)
    return terms


def _backward(y, X, keep):
    """Best submodel of each size by stepwise deletion: [(columns, RSS)]. The first `keep` columns stay."""
    cols, seq = list(range(X.shape[1])), []
    while True:
        Z = X[:, cols]
        G = np.linalg.pinv(Z.T @ Z)
        b = G @ (Z.T @ y)
        seq.append((list(cols), float(((y - Z @ b) ** 2).sum())))
        if len(cols) <= keep:
            return seq
        inc = b ** 2 / np.maximum(np.diag(G), 1e-300)
        cols.pop(keep + int(np.argmin(inc[keep:])))


def mars(y, age, sex, race, race_mode="candidate", penalty=2.0, cv_rng=None, folds=10, max_basis=21):
    """Terms MARS selects. Size by GCV with `penalty` per basis function, or, when `cv_rng` is given, by 10-fold
    cross-validation of the whole procedure. race_mode: "candidate" predictor, or "forced" indicators always in."""
    y, age, sex, race = (np.asarray(v, float) for v in (y, age, sex, race))
    lv = sorted(set(race.astype(int)))
    forced = [(("race", (l,)),) for l in lv[1:]] if race_mode == "forced" else []
    keep = 1 + len(forced)

    def path(i):
        t = _forward(y[i], age[i], sex[i], race[i], race_mode == "candidate", forced, max_basis)
        return t, _backward(y[i], design(t, age[i], sex[i], race[i]), keep)

    n = len(y)
    T, seq = path(np.arange(n))
    if cv_rng is None:
        C = np.array([len(c) + penalty * (len(c) - 1) / 2 for c, _ in seq])
        score = np.array([s for _, s in seq]) / n / (1 - C / n) ** 2
        score[C >= n] = np.inf
    else:
        fold = cv_rng.permutation(n) % folds
        err = {}
        for f in range(folds):
            tr, te = np.where(fold != f)[0], np.where(fold == f)[0]
            t, sq = path(tr)
            A, B = design(t, age[tr], sex[tr], race[tr]), design(t, age[te], sex[te], race[te])
            for c, _ in sq:
                b = np.linalg.lstsq(A[:, c], y[tr], rcond=None)[0]
                err.setdefault(len(c), []).append(((y[te] - B[:, c] @ b) ** 2).sum())
        score = np.array([np.sum(err[len(c)]) if len(err.get(len(c), [])) == folds else np.inf for c, _ in seq])
    c = seq[int(np.argmin(score))][0]
    return [T[j] for j in c]


class Refit:
    """Linear model refit of basis functions, with contrasts for slopes and sex differences."""

    def __init__(self, terms, y, age, sex, race, sex_main=False):
        from scipy import stats
        ok = np.isfinite(y)
        self.race = np.asarray(race, float)[ok]
        t = list(terms)
        if sex_main and any(_has(x, "age") and _has(x, "sex") for x in t) and not any(len(x) == 1 and _has(x, "sex") for x in t):
            t.append((("sex", 1),))
        self.terms, self.age, self.sex = t, np.asarray(age, float)[ok], np.asarray(sex, float)[ok]
        y = np.asarray(y, float)[ok]
        X = design(t, self.age, self.sex, self.race)
        self.G = np.linalg.pinv(X.T @ X)
        self.b = self.G @ X.T @ y
        self.dof = len(y) - np.linalg.matrix_rank(X)
        self.s2 = ((y - X @ self.b) ** 2).sum() / self.dof
        self.r2 = 1 - ((y - X @ self.b) ** 2).sum() / ((y - y.mean()) ** 2).sum()
        self._t = stats.t
        self.knots = sorted({f[1] for x in t for f in x if f[0] == "age" and len(f) > 1})
        self.sex_knots = sorted({f[1] for x in t if _has(x, "sex") for f in x if f[0] == "age" and len(f) > 1})
        self.age_terms = [x for x in t if _has(x, "age")]
        self.axs = [x for x in t if _has(x, "age") and _has(x, "sex")]
        self.sex_terms = [x for x in t if _has(x, "sex")]

    def contrast(self, c):
        """Estimate, 95% CI and p of a linear combination of the coefficients."""
        c = np.asarray(c, float)
        if not np.any(np.abs(c) > 1e-12):
            return dict(est=0.0, lo=0.0, hi=0.0, p=1.0)
        e, se = float(c @ self.b), float(np.sqrt(max(self.s2 * (c @ self.G @ c), 0)))
        h = self._t.ppf(0.975, self.dof) * se
        return dict(est=e, lo=e - h, hi=e + h, p=float(2 * self._t.sf(abs(e) / se, self.dof)))

    def row(self, age, sex):
        """Design row at an age and sex, averaged over the races of the sample."""
        n = len(self.race)
        return design(self.terms, np.full(n, float(age)), np.full(n, float(sex)), self.race).mean(0)

    def slope(self, a, sex):
        return self.contrast((self.row(a + 0.01, sex) - self.row(a - 0.01, sex)) / 0.02)

    def slope_diff(self, a):
        d = lambda s: (self.row(a + 0.01, s) - self.row(a - 0.01, s)) / 0.02
        return self.contrast(d(1) - d(0))

    def sex_diff(self, a=50.0):
        return self.contrast(self.row(a, 1) - self.row(a, 0))

    def segments(self):
        """Mid-points of the age ranges between knots."""
        e = [self.age.min()] + [k for k in self.knots if self.age.min() < k < self.age.max()] + [self.age.max()]
        return [(a, b, (a + b) / 2) for a, b in zip(e[:-1], e[1:]) if b - a > 0.05]


def _has(term, var):
    return any(f[0] == var for f in term)


def name(term):
    """A term in words."""
    f = {"age": lambda x: "age" if len(x) == 1 else (f"(age-{x[1]:g})+" if x[2] > 0 else f"({x[1]:g}-age)+"),
         "sex": lambda x: "male" if len(x) == 1 or x[1] == 1 else "female",
         "race": lambda x: "race in {" + ",".join(map(str, x[1])) + "}"}
    return " x ".join(f[x[0]](x) for x in term) or "1"


# ---------------------------------------------------------------- voxel-wise GLM (M5)

def voxel_glm(Y, Z, gm, base, cols, test, ok, chunk=8000):
    """T of regressor `test` at each voxel. Y, each of Z and gm are subjects x voxels; base is subjects x q."""
    n, V = Y.shape
    q = base.shape[1]
    p = 1 + q + 1 + len(Z)
    T, D = np.full(V, np.nan, "float32"), np.zeros(V, int)
    b0 = (base - base.mean(0)) / base.std(0)
    use = np.where(ok)[0]
    for i in range(0, len(use), chunk):
        v = use[i:i + chunk]
        y = Y[:, v].astype(float)
        w = np.isfinite(y)
        for z in Z:
            w &= np.isfinite(z[:, v])
        X = np.zeros((len(v), n, p))
        X[..., 0] = 1
        X[..., 1:1 + q] = b0
        for j, z in enumerate([gm] + list(Z)):
            u = np.where(w, z[:, v], np.nan).astype(float)
            X[..., 1 + q + j] = np.nan_to_num(((u - np.nanmean(u, 0)) / (np.nanstd(u, 0) + 1e-9))).T
        X *= w.T[..., None]
        y = np.where(w, y, 0).T
        G = np.linalg.pinv(np.einsum("vni,vnj->vij", X, X, optimize=True), hermitian=True)
        b = np.einsum("vij,vj->vi", G, np.einsum("vni,vn->vi", X, y))
        d = w.sum(0) - p
        s2 = ((y - np.einsum("vni,vi->vn", X, b)) ** 2).sum(1) / d
        k = 1 + cols.index(test)
        T[v], D[v] = b[:, k] / np.sqrt(s2 * G[:, k, k]), d
    return T, D


def clusters(T, mask, thr, sign, min_size=501, connectivity=1):
    """Clusters of more than `min_size` voxels with sign * T > thr: a label volume and {label: size}."""
    from scipy.ndimage import generate_binary_structure, label
    v = np.zeros(SHAPE)
    v[mask] = np.nan_to_num(T)
    L, n = label(sign * v > thr, generate_binary_structure(3, connectivity))
    size = np.bincount(L.ravel())
    keep = {i: int(size[i]) for i in range(1, n + 1) if size[i] > min_size}
    return np.where(np.isin(L, list(keep)), L, 0), keep


# ---------------------------------------------------------------- the kw model (figure 3-figure supplement 1C)

def tissue_fraction(kw, att, r1b, t1a=1.66, pld=1.8, tau=1.5):
    """Share of the labeled water that is in the tissue at the readout.

    Single-pass approximation (St Lawrence et al. 2012, cited by the Methods): water arrives in the capillaries from
    ATT to ATT + tau, crosses into the tissue at rate kw and does not return, and decays with R1a in blood and R1b in
    tissue. tau and pld are the paper's (Methods). T1a = 1.66 s is the value the same group gives with this model
    (doi:10.3389/fnins.2020.571480). kw in 1/min, att in ms, r1b in 1/s.
    """
    k, r1a = np.asarray(kw, float) / 60, 1 / t1a
    J = k + r1a
    a = np.maximum(pld - np.asarray(att, float) / 1000, 0)
    b = pld + tau - np.asarray(att, float) / 1000
    ea, eb = np.exp(-J * a), np.exp(-J * b)
    cap = (ea - eb) / J
    tis = k / (J - r1b) * ((np.exp(-r1b * a) - np.exp(-r1b * b)) / r1b - cap)
    return tis / (tis + cap)


def solve_kw(frac, att, r1b, lo=0.0, hi=3000.0, n=60):
    """kw that gives a tissue fraction at an ATT, by bisection (the fraction rises with kw)."""
    lo, hi = np.full(np.shape(frac), lo), np.full(np.shape(frac), hi)
    for _ in range(n):
        m = (lo + hi) / 2
        up = tissue_fraction(m, att, r1b) < frac
        lo, hi = np.where(up, m, lo), np.where(up, hi, m)
    return (lo + hi) / 2
E
cd $TMPDIR/w; . v/bin/activate; cat part2.py >> bbb_snapshot.py; cp bbb_snapshot.py bbbt.py
cat > ts.py <<'E'
import bbbt as B,numpy as np,pandas as pd,time
df=pd.read_pickle("meta.pkl");a,s,r=df.age.values,df.sex.values,df.race.values
rng=np.random.default_rng(0)
def show(y,**k):
    t=time.time();m=B.mars(y,a,s,r,**k);f=B.Refit(m,y,a,s,r);print(k.get("race_mode"),"cv" if "cv_rng" in k else "gcv",[B.name(x) for x in m],"knots",f.knots,round(time.time()-t,2));return f
print(B._knots(a.astype(float),3))
print("synthetic hinge at 62 + axs");y=100-.9*np.maximum(a-62,0)-.25*a*s+rng.normal(0,8,186);show(y);show(y,cv_rng=np.random.default_rng(1));
print("noise");y=rng.normal(0,8,186);show(y);show(y,cv_rng=np.random.default_rng(1))
for m in ["kw","cbf","att"]:
  for rm in ["candidate","forced"]:
    f=show(df[m].values,race_mode=rm);show(df[m].values,race_mode=rm,cv_rng=np.random.default_rng(1))
    print(m,[(round(x[0]),round(x[1]),{k:round(v,3) for k,v in f.slope(x[2],0).items()}) for x in f.segments()],"M-F",f.sex_diff())
import statsmodels.api as sm
X=B.design(f.terms,a,s,r);o=sm.OLS(df.att.values,X).fit();print("ols check",np.allclose(o.params,f.b),np.allclose(o.pvalues[1],f.contrast(np.eye(len(f.b))[1])["p"]))
# glm check
Y=rng.normal(0,1,(186,5));Z=[rng.normal(0,1,(186,5)) for _ in range(2)];g=rng.random((186,5));Y[3,2]=np.nan
base=np.column_stack([a,s]).astype(float);T,D=B.voxel_glm(Y,Z,g,base,["age","sex"],"age",np.ones(5,bool));k=np.isfinite(Y[:,2])
print(T[2],D[2],sm.OLS(Y[k,2],sm.add_constant(np.column_stack([base,g[:,2],Z[0][:,2],Z[1][:,2]]))[k]).fit().tvalues[1])
print("SPA",[(R,round(float(B.solve_kw(B.tissue_fraction(k0,1470,1/R),1530,1/R)),1)) for R in (.8,1.2,1.5) for k0 in (115.,)],B.tissue_fraction(np.array([50,115,200]),1470,1/1.3))
E
python ts.py
```

```
min 27.53281415303548 peak GB 2.048172 1.285
          count   mean    std    min    25%    50%    75%    max
dice_gm   186.0  0.787  0.041  0.392  0.783  0.793  0.798  0.856
dice_wm   186.0  0.828  0.032  0.594  0.823  0.835  0.843  0.906
icv_est   186.0  1.483  0.375  0.414  1.260  1.394  1.529  2.866
r_cbf_gm  185.0  0.205  0.098 -0.082  0.149  0.221  0.272  0.419
covered   186.0  0.865  0.104  0.000  0.853  0.891  0.908  0.961
       s  dice_gm  dice_wm  icv_est  r_cbf_gm  covered
95   096    0.392    0.594    2.128    -0.082    0.118
176  177    0.767    0.806    1.517    -0.024    0.852
89   090    0.803    0.847    1.404    -0.023    0.881
104  105    0.773    0.817    1.512    -0.015    0.871
87   088    0.779    0.827    1.372    -0.007    0.889
105  106    0.810    0.842    1.321     0.001    0.844
93   094    0.780    0.824    1.177     0.002    0.929
81   082    0.826    0.845    1.126     0.011    0.961
       s  dice_gm  dice_wm  icv_est  r_cbf_gm  covered
95   096    0.392    0.594    2.128    -0.082    0.118
151  152    0.453    0.609    0.414       NaN    0.000
82   083    0.742    0.801    1.245     0.046    0.923
[... 7 more lines not kept]
```

```
[14. 15. 19. 22. 24. 25. 27. 28. 32. 34. 36. 37. 39. 40. 46. 47. 52. 53.
 57. 60. 62. 64. 65. 66. 67. 69. 70. 72. 73. 75. 76. 79.]
synthetic hinge at 62 + axs
None gcv ['1', '(age-62)+', '(62-age)+', 'male x (age-14)+', '(age-14)+', '(age-15)+', 'race in {1}'] knots [14.0, 15.0, 62.0] 0.28
None cv ['1', '(age-62)+', '(62-age)+', 'male x (age-14)+', '(age-14)+', '(age-15)+', 'race in {1}'] knots [14.0, 15.0, 62.0] 0.36
noise
None gcv ['1'] knots [] 0.03
None cv ['1'] knots [] 0.32
candidate gcv ['1', '(age-34)+ x race in {3}', '(age-34)+ x male', '(age-76)+ x race in {2,3}', '(age-79)+ x male'] knots [34.0, 76.0, 79.0] 0.02
candidate cv ['1', '(age-34)+ x race in {3}', '(age-34)+ x male', '(age-76)+ x race in {2,3}', '(age-79)+ x male'] knots [34.0, 76.0, 79.0] 0.27
kw [(8, 34, {'est': 0.0, 'lo': 0.0, 'hi': 0.0, 'p': 1.0}), (34, 76, {'est': -0.082, 'lo': np.float64(-0.144), 'hi': np.float64(-0.019), 'p': 0.011}), (76, 79, {'est': -2.669, 'lo': np.float64(-3.973), 'hi': np.float64(-1.364), 'p': 0.0}), (79, 92, {'est': -2.669, 'lo': np.float64(-3.973), 'hi': np.float64(-1.364), 'p': 0.0})] M-F {'est': -8.583316678483774, 'lo': np.float64(-12.411097087041444), 'hi': np.float64(-4.755536269926103), 'p': 1.6656738862697263e-05}
forced gcv ['1', 'race in {1}', 'race in {2}', 'race in {3}', 'race in {4}', '(age-60)+ x male', '(age-62)+ x male', '(age-53)+ x male', '(age-52)+ x male'] knots [52.0, 53.0, 60.0, 62.0] 0.01
forced cv ['1', 'race in {1}', 'race in {2}', 'race in {3}', 'race in {4}', '(age-60)+ x male'] knots [60.0] 0.17
kw [(8, 52, {'est': 0.0, 'lo': 0.0, 'hi': 0.0, 'p': 1.0}), (52, 53, {'est': 0.0, 'lo': 0.0, 'hi': 0.0, 'p': 1.0}), (53, 60, {'est': 0.0, 'lo': 0.0, 'hi': 0.0, 'p': 1.0}), (60, 62, {'est': 0.0, 'lo': 0.0, 'hi': 0.0, 'p': 1.0}), (62, 92, {'est': 0.0, 'lo': 0.0, 'hi': 0.0, 'p': 1.0})] M-F {'est': 0.0, 'lo': 0.0, 'hi': 0.0, 'p': 1.0}
candidate gcv ['1', 'male x (age-24)+', 'race in {0,2}', 'race in {0,2} x (age-62)+', 'male x race in {1,3}', 'race in 
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > bad.py <<'E'
import bbbt as B,numpy as np,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
F=B.list_files();fig,ax=plt.subplots(2,4,figsize=(14,7))
for r,s in enumerate(["096","152"]):
    t=B.nifti(F,f"sub-{s}/anat/sub-{s}_T1w.nii.gz");d=t.get_fdata();k=B.nifti(F,f"sub-{s}/BBB_data/sub-{s}_kw.nii");m=B.nifti(F,f"sub-{s}/BBB_data/sub-{s}_M0.nii")
    i=np.argwhere(d>.1*np.percentile(d[d>0],95));print(s,d.shape,t.affine.round(2).tolist(),"\n brain ctr",(t.affine@np.r_[i.mean(0),1]).round(),"kw ctr",(k.affine@np.r_[np.argwhere(k.get_fdata()>0).mean(0),1]).round(),"M0 ctr",(m.affine@np.array([32,32,7,1])).round(),k.affine.round(2).tolist())
    for c in range(3): ax[r,c].imshow(np.take(d,d.shape[c]//2,c).T,origin="lower",cmap="gray");ax[r,c].set_title(f"{s} T1 axis {c}")
    ax[r,3].imshow(k.get_fdata()[:,:,6].T,origin="lower")
plt.savefig("bad.png",dpi=50)
E
python bad.py; python - <<'E'
import pandas as pd
q=pd.read_pickle("/tmp/claude-1001/w/q.pkl");print(q.sort_values("icv_est").iloc[[0,1,2,-5,-4,-3,-2,-1]].round(2));print(q.sort_values("covered").head(12).round(2)); m=pd.read_pickle("/tmp/claude-1001/w/meta.pkl");import numpy as np;print("corr icv",np.corrcoef(q.icv_est,m.icv)[0,1])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/bad.png"
}
```

```
096 (176, 256, 256) [[1.0, 0.0, 0.0, -78.72], [0.0, 1.0, 0.0, -107.46], [0.0, 0.0, 1.0, -193.2], [0.0, 0.0, 0.0, 1.0]] 
 brain ctr [ 10.   6. -51.   1.] kw ctr [  9.  14. -64.   1.] M0 ctr [ 10. 100. -86.   1.] [[3.49, 0.19, 0.47, -113.5], [-0.14, 3.42, -1.62, -65.81], [-0.24, 0.7, 7.82, -119.43], [0.0, 0.0, 0.0, 1.0]]
152 (192, 240, 256) [[1.0, 0.0, 0.0, -95.5], [0.0, 1.0, 0.0, -104.76], [0.0, 0.0, 1.0, -131.31], [0.0, 0.0, 0.0, 1.0]] 
 brain ctr [  0.   6. -37.   1.] kw ctr [-2.  1. -5.  1.] M0 ctr [-0. 24.  2.  1.] [[3.5, 0.05, -0.01, -113.44], [-0.05, 3.48, -0.81, -81.19], [-0.0, 0.35, 7.96, -57.05], [0.0, 0.0, 0.0, 1.0]]
       s  dice_gm  dice_wm  icv_est  r_cbf_gm  covered
151  152     0.45     0.61     0.41       NaN     0.00
54   055     0.79     0.83     0.89      0.19     0.87
153  154     0.78     0.85     1.10      0.19     0.93
146  147     0.79     0.77     2.67      0.31     0.80
144  145     0.80     0.78     2.67      0.26     0.88
138  139     0.80     0.76     2.83      0.04     0.85
139  140     0.80     0.76     2.83      0.24     0.85
121  122     0.80     0.74     2.87      0.26     0.88
       s  dice_gm  dice_wm  icv_est  r_cbf_gm  covered
151  152     0.45     0.61     0.41       NaN     0.00
95   096     0.39     0.59     2.13     -0.08     0.12
164  165     0.86     0.90     2.48      0.24     0.48
114  115     0.85     0.91     2.31      0.16     0.59
69   070     0.78     0.85     1.72      0.38     0.67
127  128     0.79     0.73     1.69      0.22     0.72
[... 8 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > odd.py <<'E'
import bbbt as B,numpy as np,pandas as pd,sys
from concurrent.futures import ProcessPoolExecutor
F=B.list_files();df=pd.read_pickle("meta.pkl").set_index("s")
def f(s):
    t=B.nifti(F,f"sub-{s}/anat/sub-{s}_T1w.nii.gz");d=t.get_fdata(dtype="float32");b=d>.05*np.percentile(d[d>0],95)
    k=B.nifti(F,f"sub-{s}/BBB_data/sub-{s}_kw.nii");m=B.nifti(F,f"sub-{s}/BBB_data/sub-{s}_M0.nii");K=k.get_fdata()>0;S=np.eye(4);S[2,3]=1
    o=[s]
    for A in (k.affine,m.affine@S):
        # all voxels of the slab: agreement of 'map mask' with 'brain in T1'
        g=np.stack(np.meshgrid(*map(np.arange,K.shape),indexing="ij"),-1).reshape(-1,3);p=(np.linalg.inv(t.affine)@A@np.c_[g,np.ones(len(g))].T)[:3];p=np.round(p).astype(int)
        ok=((p>=0)&(p.T<d.shape).T).all(0);v=np.zeros(len(g),bool);v[ok]=b[tuple(p[:,ok])];k1=K.ravel();o.append(round(2*(v&k1).sum()/(v.sum()+k1.sum()),3))
    return o
if __name__=="__main__":
    ids=df.index[df.m0rot>0].tolist()+["115","070","128","133","132","001","010","050","100","120"]
    with ProcessPoolExecutor(4) as e: print(pd.DataFrame(list(e.map(f,ids)),columns=["s","maps hdr","M0 hdr"]).to_string())
E
python odd.py; python v1.py 165 115 096 177;
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/v1.png"
}
```

```
s  maps hdr  M0 hdr
0   021     0.884   0.787
1   030     0.853   0.849
2   031     0.853   0.800
3   032     0.731   0.748
4   033     0.773   0.743
5   034     0.830   0.735
6   035     0.792   0.305
7   096     0.800   0.319
8   165     0.831   0.839
9   171     0.832   0.644
10  172     0.841   0.358
11  174     0.870   0.794
12  177     0.825   0.626
13  178     0.834   0.622
14  115     0.813   0.813
15  070     0.855   0.855
16  128     0.813   0.813
17  133     0.780   0.780
18  132     0.814   0.814
[... 6 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cp bbb_snapshot.py /tmp/claude-1001/w/bbbt.py; cat > det.py <<'E'
import bbbt as B,numpy as np,sys,warnings,ants,tempfile,gzip,nibabel as nib
warnings.filterwarnings("ignore")
if __name__=="__main__":
    F=B.list_files();tpm=B.load_tpm();mask=tpm[...,:3].sum(-1)>.5
    subs=[B.load_subject(F,s) for s in sys.argv[1:]]
    B._init(tpm,mask)
    for d in subs:
        r=B.normalize((F[f"sub-{d['s']}/anat/sub-{d['s']}_T1w.nii.gz"]["urls"][0],[d]))[0]
        print(d["s"],{k:round(r[k],4) for k in ("dice_gm","dice_wm","icv_est","covered","r_cbf_gm")},flush=True)
E
python det.py 165 115 165 & python det.py 115 165 & python det.py 165 001 165 & wait
python - <<'E'
import pandas as pd
q=pd.read_pickle("/tmp/claude-1001/w/q.pkl");print(q[q.s.isin(["001","067","115","124","165"])].round(4))
E
```

```
165 {'dice_gm': 0.827, 'dice_wm': 0.9298, 'icv_est': 2.4174, 'covered': 0.5243, 'r_cbf_gm': 0.303}
165 {'dice_gm': 0.7834, 'dice_wm': 0.8426, 'icv_est': 1.2542, 'covered': 0.9488, 'r_cbf_gm': 0.3437}
115 {'dice_gm': 0.8445, 'dice_wm': 0.9019, 'icv_est': 2.3289, 'covered': 0.5766, 'r_cbf_gm': 0.1643}
001 {'dice_gm': 0.7639, 'dice_wm': 0.841, 'icv_est': 1.6043, 'covered': 0.8489, 'r_cbf_gm': 0.2871}
165 {'dice_gm': 0.8272, 'dice_wm': 0.9111, 'icv_est': 2.4017, 'covered': 0.5301, 'r_cbf_gm': 0.3167}
115 {'dice_gm': 0.8244, 'dice_wm': 0.906, 'icv_est': 2.5797, 'covered': 0.5275, 'r_cbf_gm': 0.1137}
165 {'dice_gm': 0.7834, 'dice_wm': 0.8415, 'icv_est': 1.2545, 'covered': 0.9487, 'r_cbf_gm': 0.3443}
165 {'dice_gm': 0.7836, 'dice_wm': 0.842, 'icv_est': 1.2558, 'covered': 0.9485, 'r_cbf_gm': 0.3434}
       s  dice_gm  dice_wm  icv_est  r_cbf_gm  covered
0    001   0.7642   0.8400   1.6042    0.2867   0.8495
66   067   0.8020   0.8375   1.5771    0.2211   0.9108
114  115   0.8511   0.9060   2.3058    0.1612   0.5858
123  124   0.7901   0.8170   2.2458    0.2715   0.9010
164  165   0.8560   0.8974   2.4750    0.2363   0.4783
Shell cwd was reset to
```

**Agent**

Two causes: leftover neck can trap the affine step, and at least one step uses unseeded randomness. Finding which one.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > det2.py <<'E'
import bbbt as B,numpy as np,sys,warnings,ants,tempfile,gzip,nibabel as nib,hashlib,os,time
warnings.filterwarnings("ignore");h=lambda x:hashlib.md5(np.ascontiguousarray(x).tobytes()).hexdigest()[:6]
if len(sys.argv)>1 and sys.argv[1]=="env": os.environ["ANTS_RANDOM_SEED"]="1"
F=B.list_files();tpm=B.load_tpm();B._init(tpm,None);G=B._G;s="165"
t=B.nifti(F,f"sub-{s}/anat/sub-{s}_T1w.nii.gz");im=ants.resample_image(B._ants_image(t.get_fdata(dtype="float32"),t.affine),(2,2,2),False,0);o=[h(im.numpy())]
im=ants.iMath(im,"TruncateIntensity",0.001,0.999);o.append(h(im.numpy()))
im=ants.n4_bias_field_correction(im,shrink_factor=4,convergence={"iters":[25,25],"tol":1e-5});o.append("n4 "+h(im.numpy()))
i0=ants.from_numpy(np.round(im.numpy(),1),origin=im.origin,spacing=im.spacing,direction=im.direction)
idt=f"/tmp/claude-1001/w/id{os.getpid()}.mat";ants.write_transform(ants.create_ants_transform(transform_type="AffineTransform",dimension=3),idt)
P=lambda f:np.array(ants.read_transform(f).parameters)
t0=time.time()
for nm,k in [("default",{}),("dense",dict(aff_random_sampling_rate=1.0))]:
    a=ants.registration(G["head"],i0,"Affine",initial_transform=idt,mask=G["fm"],mask_all_stages=True,random_seed=1,**k);o+=[nm,h(i0.numpy()),P(a["fwdtransforms"][0])[:4].round(5).tolist(),round(time.time()-t0,1)];t0=time.time()
r=ants.registration(G["head"],i0,"SyNOnly",initial_transform=idt,syn_metric="mattes",reg_iterations=(20,0,0),random_seed=1);o.append("syn "+h(r["warpedmovout"].numpy()))
print(o)
E
python det2.py& python det2.py & python det2.py env & python det2.py env& wait; python -c "
import ants,inspect;s=inspect.getsource(ants.registration);import re
for l in s.splitlines():
    if 'seed' in l.lower() or 'sampling' in l: print(l)" | head -40
```

```
['9c0250', 'c7ff16', 'n4 4b067e', 'default', '45dc42', [1.17675, -0.03149, -0.0633, -0.03572], 4.8, 'dense', '45dc42', [0.98122, -0.00646, -0.04511, -0.04715], 15.2, 'syn ceff54']
['9c0250', 'c7ff16', 'n4 4b067e', 'default', '45dc42', [1.1561, -0.06726, -0.01406, 0.03762], 5.3, 'dense', '45dc42', [0.98273, -0.00658, -0.04289, -0.04859], 15.7, 'syn ceff54']
['9c0250', 'c7ff16', 'n4 4b067e', 'default', '45dc42', [1.1561, -0.06726, -0.01406, 0.03762], 5.5, 'dense', '45dc42', [0.98273, -0.00658, -0.04289, -0.04859], 15.5, 'syn ceff54']
['9c0250', 'c7ff16', 'n4 4b067e', 'default', '45dc42', [1.15877, -0.06885, -6e-05, 0.05307], 5.1, 'dense', '45dc42', [1.17869, -0.07701, -0.02711, 0.03828], 23.4, 'syn ceff54']
    aff_sampling=32,
    aff_random_sampling_rate=0.2,
    syn_sampling=32,
    aff_sampling : scalar
    aff_random_sampling_rate : scalar
    syn_sampling : scalar
        samplingParam. the list of lists should be of the form ( (
                        Employs dense sampling during metric estimation.'
        aff_random_sampling_rate = 1.0
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/p3.py <<'E'
p="entries/shao-2024/bbb.py";s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
rep('''def _dice(a, b):''','''def fit_affine(im):
    """12-parameter affine from MNI to the scanner coordinates of a stripped T1w image: a 4 x 4 matrix.

    Maximizes the correlation with the T1-like brain at 4 mm. Written here because the affine step of ANTs draws
    its sample points at random and gives another result at each run.
    """
    from scipy.ndimage import affine_transform, gaussian_filter
    from scipy.optimize import minimize
    sub = (slice(None, None, 2),) * 3
    T = gaussian_filter(_G["head_np"], 1.5)[sub]
    w = _G["fm_np"][sub]
    A4 = AFF @ np.diag([2, 2, 2, 1.0])
    F = np.diag([-1, -1, 1.0])
    Am = np.eye(4)
    Am[:3, :3], Am[:3, 3] = F @ im.direction @ np.diag(im.spacing), F @ np.array(im.origin)
    d = im.numpy()
    i = np.argwhere(d > 0.1 * np.percentile(d[d > 0], 95))
    xyz = i @ Am[:3, :3].T + Am[:3, 3]
    top = np.percentile(xyz[:, 2], 99.9)
    up = xyz[:, 2] > top - 140  # leaves out most of the neck
    d = d.copy()
    low = i[~up]
    d[tuple(low.T)] = 0
    d = gaussian_filter(d, 1.5)
    inv = np.linalg.inv(Am)
    t = T[w] - T[w].mean()
    t /= np.sqrt(t @ t)
    c0 = np.array([0.0, -18.0, 10.0])  # about the middle of the MNI brain

    def matrix(q):
        rx, ry, rz = q[3:6] / 30
        cx, sx, cy, sy, cz, sz = np.cos(rx), np.sin(rx), np.cos(ry), np.sin(ry), np.cos(rz), np.sin(rz)
        R = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) \\
            @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
        K = np.eye(3)
        K[0, 1], K[0, 2], K[1, 2] = q[9:12] / 30
        M = np.eye(4)
        M[:3, :3] = R @ K @ np.diag(np.exp(q[6:9] / 30))
        M[:3, 3] = q[:3] + c0 - M[:3, :3] @ c0
        return M

    def cost(q):
        B = inv @ matrix(q) @ A4
        v = affine_transform(d, B[:3, :3], B[:3, 3], T.shape, order=1)[w]
        v = v - v.mean()
        return -float(t @ v) / (np.sqrt(v @ v) + 1e-9)

    mid = np.r_[(xyz[up].min(0)[:2] + xyz[up].max(0)[:2]) / 2, top]
    starts = [np.zeros(12), np.r_[mid - np.array([0, -18, 80.0]), np.zeros(9)]]
    q = min(starts, key=cost)
    for free in (6, 9, 12):
        f = lambda z: cost(np.r_[z, q[free:]])
        q = np.r_[minimize(f, q[:free], method="Powell", options=dict(xtol=0.05, ftol=1e-4, maxiter=6)).x, q[free:]]
    return matrix(q), -cost(q)


def _dice(a, b):''')
rep('''    _G["tpm"], _G["mask"] = tpm, mask''','''    _G["tpm"], _G["mask"] = tpm, mask
    _G["head_np"], _G["fm_np"] = _G["head"].numpy(), _G["fm"].numpy() > 0''')
a=s.index('            idt = os.path');b=s.index('            r = ants.registration(G["head"]')
s=s[:a]+'''            M, ncc = fit_affine(im)
            F = np.diag([-1, -1, 1.0])
            aff = os.path.join(tmp, "affine.mat")
            ants.write_transform(ants.create_ants_transform(transform_type="AffineTransform", dimension=3,
                                                            matrix=F @ M[:3, :3] @ F, offset=F @ M[:3, 3]), aff)
            # What lies more than 12 mm outside the brain of the priors (the neck) is removed.
            near = ants.apply_transforms(im, G["fm"], [aff], whichtoinvert=[True], interpolator="nearestNeighbor")
            im = im * near
'''+s[b:]
rep('initial_transform=a["fwdtransforms"][0],','initial_transform=aff,')
rep("q = dict(dice_gm","q = dict(affine_r=ncc, dice_gm")
open(p,"w").write(s)
open("/tmp/claude-1001/w/bbbt.py","w").write(s)
E
cd $TMPDIR/w; . v/bin/activate; python p3.py; sed -i 's/for k in ("dice_gm"/for k in ("affine_r","dice_gm"/; s/print(d\["s"\],/import hashlib;print(d["s"],hashlib.md5(r["kw"].tobytes()).hexdigest()[:6],/' det.py
time (python det.py 165 115 & python det.py 096 165 & python det.py 152 001 & python det.py 139 122 & wait)
```

```
152 b5834a {'affine_r': np.float32(0.9053), 'dice_gm': 0.7995, 'dice_wm': 0.8507, 'icv_est': 1.189, 'covered': 0.8819, 'r_cbf_gm': -0.0006}
165 d18940 {'affine_r': np.float32(0.7415), 'dice_gm': 0.8746, 'dice_wm': 0.8755, 'icv_est': 2.2546, 'covered': 0.6072, 'r_cbf_gm': 0.3554}
139 e80519 {'affine_r': np.float32(0.8819), 'dice_gm': 0.7949, 'dice_wm': 0.8438, 'icv_est': 1.4821, 'covered': 0.8488, 'r_cbf_gm': 0.0398}
096 84aedd {'affine_r': np.float32(0.8803), 'dice_gm': 0.8769, 'dice_wm': 0.8851, 'icv_est': 1.141, 'covered': 0.8646, 'r_cbf_gm': 0.2223}
001 f6609f {'affine_r': np.float32(0.8982), 'dice_gm': 0.764, 'dice_wm': 0.8392, 'icv_est': 1.6188, 'covered': 0.8447, 'r_cbf_gm': 0.2893}
165 d18940 {'affine_r': np.float32(0.7415), 'dice_gm': 0.8746, 'dice_wm': 0.8755, 'icv_est': 2.2546, 'covered': 0.6072, 'r_cbf_gm': 0.3554}
115 3b8e41 {'affine_r': np.float32(0.7475), 'dice_gm': 0.8382, 'dice_wm': 0.9146, 'icv_est': 2.5473, 'covered': 0.5669, 'r_cbf_gm': 0.1384}
122 bf8b60 {'affine_r': np.float32(0.7458), 'dice_gm': 0.8418, 'dice_wm': 0.8458, 'icv_est': 1.7998, 'covered': 0.748, 'r_cbf_gm': 0.2347}

real	1m40.008s
user	6m3.524s
sys	0m9.592s
Shell cwd was reset to
```

**Agent**

Now deterministic, and both failures are fixed. Sub-165, 115 and 122, which have a large bright neck, still settle on a wrong scale. I'll compare a few variants of the affine on those.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > af.py <<'E'
import sys,re,warnings,gzip;warnings.filterwarnings("ignore")
src=open("bbbt.py").read()
V={"base":lambda s:s,
"allw":lambda s:s.replace('w = _G["fm_np"][sub]','w = np.ones(T.shape,bool)'),
"allw+reg":lambda s:s.replace('w = _G["fm_np"][sub]','w = np.ones(T.shape,bool)').replace("return -float(t @ v) / (np.sqrt(v @ v) + 1e-9)","return -float(t @ v) / (np.sqrt(v @ v) + 1e-9) + 0.005*float(((q[6:9]/30-0.08)/0.1)@((q[6:9]/30-0.08)/0.1)+ (q[9:12]/3)@(q[9:12]/3))"),
"allw+reg+cap":lambda s:V["allw+reg"](s).replace("    d = gaussian_filter(d, 1.5)\n","    d = np.minimum(d, np.percentile(d[tuple(i[xyz[:, 2] > top - 70].T)], 90))\n    d = gaussian_filter(d, 1.5)\n")}
import numpy as np,ants,time
def run(s):
    out=[]
    import bbbt as B0
    F=B0.list_files();t=B0.nifti(F,f"sub-{s}/anat/sub-{s}_T1w.nii.gz");tpm=B0.load_tpm()
    im=None
    for n,f in V.items():
        g={"__name__":"x"};exec(compile(f(src),"x","exec"),g);g["_init"](tpm,None)
        if im is None:
            im=ants.resample_image(g["_ants_image"](t.get_fdata(dtype="float32"),t.affine),(2,2,2),False,0);im=ants.iMath(im,"TruncateIntensity",0.001,0.999);im=ants.n4_bias_field_correction(im,shrink_factor=4,convergence={"iters":[25,25],"tol":1e-5})
        t0=time.time();M,r=g["fit_affine"](im);out.append(f"{s} {n:13s} r={r:.3f} scales={np.linalg.svd(M[:3,:3])[1].round(2)} det={np.linalg.det(M[:3,:3]):.2f} shift={M[:3,3].round(0)} {time.time()-t0:.0f}s")
    return "\n".join(out)
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as e: print("\n".join(e.map(run,sys.argv[1:])))
E
timeout 290 python af.py 165 115 122 001
```

```
165 base          r=0.741 scales=[1.22 1.2  1.01] det=1.47 shift=[11. 32. 20.] 12s
165 allw          r=0.839 scales=[1.25 1.08 0.94] det=1.27 shift=[-6. 27. 13.] 17s
165 allw+reg      r=0.826 scales=[1.16 1.11 1.02] det=1.30 shift=[-1. 29. 11.] 13s
165 allw+reg+cap  r=0.844 scales=[1.14 1.09 1.02] det=1.27 shift=[11. 31. 21.] 13s
115 base          r=0.748 scales=[1.21 1.19 1.01] det=1.44 shift=[-9. 25.  8.] 15s
115 allw          r=0.859 scales=[1.2  1.16 1.03] det=1.43 shift=[ -6.  21. -13.] 14s
115 allw+reg      r=0.852 scales=[1.16 1.13 1.06] det=1.39 shift=[ -6.  22. -13.] 15s
115 allw+reg+cap  r=0.863 scales=[1.16 1.14 1.06] det=1.39 shift=[ -6.  22. -13.] 11s
122 base          r=0.746 scales=[1.07 0.93 0.83] det=0.83 shift=[ 4. 14.  0.] 15s
122 allw          r=0.817 scales=[1.24 1.05 0.98] det=1.28 shift=[-21.  10. -34.] 17s
122 allw+reg      r=0.807 scales=[1.16 1.06 1.04] det=1.28 shift=[-20.  13. -34.] 14s
122 allw+reg+cap  r=0.827 scales=[1.16 1.05 1.03] det=1.26 shift=[-19.  12. -33.] 12s
001 base          r=0.898 scales=[1.04 1.02 0.93] det=0.98 shift=[ 8. 19.  1.] 11s
001 allw          r=0.941 scales=[1.04 1.01 0.92] det=0.97 shift=[ 8. 19.  1.] 15s
001 allw+reg      r=0.927 scales=[1.03 1.02 0.97] det=1.02 shift=[ 8. 19.  1.] 13s
001 allw+reg+cap  r=0.935 scales=[1.03 1.02 0.97] det=1.02 shift=[ 9. 19.  1.] 12s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open("af.py").read()
a=s.index("V={");b=s.index("import numpy as np,ants")
s=s[:a]+'''V0=lambda s:s.replace("return -float(t @ v) / (np.sqrt(v @ v) + 1e-9)","return -float(t @ v) / (np.sqrt(v @ v) + 1e-9) + 0.005*float(((q[6:9]/30)/0.1)@((q[6:9]/30)/0.1)+ (q[9:12]/3)@(q[9:12]/3))").replace("    d = gaussian_filter(d, 1.5)\\n","    d = np.minimum(d, np.percentile(d[tuple(i[xyz[:, 2] > top - 70].T)], 90))\\n    d = gaussian_filter(d, 1.5)\\n")
U=lambda z:(lambda s:V0(s).replace('w = _G["fm_np"][sub]','w = np.ones(T.shape,bool);w[:,:,:int((%d+72)/4)]=False'%z))
V={"up-20":U(-20),"up0":U(0)}
'''+s[b:]
open("af.py","w").write(s)
E
timeout 290 python af.py 165 115 122 001 096 152 140 145
```

```
165 up-20         r=0.931 scales=[1.01 0.94 0.87] det=0.83 shift=[ 9. 27. 32.] 15s
165 up0           r=0.958 scales=[1.01 0.94 0.92] det=0.88 shift=[ 9. 30. 27.] 13s
115 up-20         r=0.904 scales=[1.08 1.   0.96] det=1.03 shift=[-2.  7. 20.] 9s
115 up0           r=0.934 scales=[0.97 0.96 0.87] det=0.81 shift=[-2. 19. 23.] 12s
122 up-20         r=0.906 scales=[1.03 1.01 0.95] det=0.99 shift=[-2. 10. -2.] 8s
122 up0           r=0.958 scales=[0.96 0.93 0.89] det=0.80 shift=[-2. 17.  2.] 14s
001 up-20         r=0.961 scales=[1.01 1.   0.96] det=0.97 shift=[ 9. 17.  0.] 14s
001 up0           r=0.967 scales=[1.02 0.99 0.97] det=0.98 shift=[ 9. 15.  2.] 11s
096 up-20         r=0.534 scales=[1. 1. 1.] det=1.00 shift=[-2.  2.  1.] 6s
096 up0           r=0.829 scales=[1.14 1.01 1.  ] det=1.15 shift=[-28. -26.  -4.] 12s
152 up-20         r=0.948 scales=[0.95 0.89 0.85] det=0.71 shift=[ -3.  18. -17.] 10s
152 up0           r=0.958 scales=[0.95 0.91 0.91] det=0.79 shift=[ -2.  21. -23.] 11s
140 up-20         r=0.937 scales=[1.04 0.97 0.9 ] det=0.91 shift=[ 0. 18. 11.] 15s
140 up0           r=0.956 scales=[1.03 0.95 0.93] det=0.91 shift=[ 0. 21.  8.] 10s
145 up-20         r=0.924 scales=[0.99 0.94 0.85] det=0.79 shift=[-1. 14. 13.] 14s
145 up0           r=0.954 scales=[0.99 0.93 0.88] det=0.81 shift=[-1. 17.  9.] 6s
Shell cwd was reset to
```

**Agent**

Fitting on the upper brain only solves it (r is now 0.93–0.97). I'll run both starting points through the rigid stage and recheck the hard cases end to end.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/p4.py <<'E'
p="entries/shao-2024/bbb.py";s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
rep('''    w = _G["fm_np"][sub]
    A4''','''    w = np.ones(T.shape, bool)
    w[:, :, :18] = False  # compared above z = 0 only, where there is no neck
    A4''')
rep('''    d = gaussian_filter(d, 1.5)
''','''    d = np.minimum(d, np.percentile(d[tuple(i[xyz[:, 2] > top - 70].T)], 90))
    d = gaussian_filter(d, 1.5)
''')
rep('''        return -float(t @ v) / (np.sqrt(v @ v) + 1e-9)
''','''        # a weak penalty on scaling (SD 10%) and shear (SD 0.1)
        return -float(t @ v) / (np.sqrt(v @ v) + 1e-9) + 0.005 * float((q[6:] / 3) @ (q[6:] / 3))
''')
a=s.index("    q = min(starts, key=cost)");b=s.index("    return matrix(q), -cost(q)")
s=s[:a]+'''
    def fit(q, free):
        f = lambda z: cost(np.r_[z, q[free:]])
        return np.r_[minimize(f, q[:free], method="Powell", options=dict(xtol=0.05, ftol=1e-4, maxiter=6)).x, q[free:]]

    q = min((fit(q, 6) for q in starts), key=cost)
    for free in (9, 12):
        q = fit(q, free)
'''+s[b:]
rep("q = dict(affine_r=ncc, dice_gm","q = dict(affine_r=float(ncc), det=float(np.linalg.det(M[:3, :3])), dice_gm")
rep('''_G["head_np"], _G["fm_np"] = _G["head"].numpy(), _G["fm"].numpy() > 0''','''_G["head_np"] = _G["head"].numpy()''')
open(p,"w").write(s);open("/tmp/claude-1001/w/bbbt.py","w").write(s)
E
cd $TMPDIR/w; . v/bin/activate; python p4.py; sed -i 's/("affine_r",/("affine_r","det",/' det.py
time (python det.py 165 115 & python det.py 096 165 & python det.py 152 001 & python det.py 139 122 & wait)
```

```
096 aa0390 {'affine_r': 0.8286, 'det': 1.1515, 'dice_gm': 0.8478, 'dice_wm': 0.9068, 'icv_est': 2.1795, 'covered': 0.1369, 'r_cbf_gm': 0.1629}
152 9eabc8 {'affine_r': 0.958, 'det': 0.7895, 'dice_gm': 0.7988, 'dice_wm': 0.8551, 'icv_est': 1.3669, 'covered': 0.8744, 'r_cbf_gm': 0.0026}
165 5b7d39 {'affine_r': 0.9577, 'det': 0.8753, 'dice_gm': 0.7901, 'dice_wm': 0.8506, 'icv_est': 1.4654, 'covered': 0.92, 'r_cbf_gm': 0.3346}
139 bf4b1e {'affine_r': 0.9579, 'det': 0.8404, 'dice_gm': 0.8069, 'dice_wm': 0.8369, 'icv_est': 1.6463, 'covered': 0.8466, 'r_cbf_gm': 0.0513}
001 8a9697 {'affine_r': 0.9666, 'det': 0.9758, 'dice_gm': 0.7648, 'dice_wm': 0.8453, 'icv_est': 1.6184, 'covered': 0.8379, 'r_cbf_gm': 0.3086}
165 5b7d39 {'affine_r': 0.9577, 'det': 0.8753, 'dice_gm': 0.7901, 'dice_wm': 0.8506, 'icv_est': 1.4654, 'covered': 0.92, 'r_cbf_gm': 0.3346}
115 5a5047 {'affine_r': 0.9339, 'det': 0.8128, 'dice_gm': 0.7994, 'dice_wm': 0.8519, 'icv_est': 1.4416, 'covered': 0.902, 'r_cbf_gm': 0.179}
122 3b8478 {'affine_r': 0.9584, 'det': 0.7961, 'dice_gm': 0.7948, 'dice_wm': 0.8434, 'icv_est': 1.4163, 'covered': 0.8793, 'r_cbf_gm': 0.2406}

real	1m42.276s
user	6m13.717s
sys	0m9.552s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > d96.py <<'E'
src=open("bbbt.py").read().replace("    q = min((fit(q, 6) for q in starts), key=cost)","    print('top',top,'mid',mid,'start',[s[:3] for s in starts],[cost(s) for s in starts]);fs=[fit(q,6) for q in starts];print([(f[:6].round(1),cost(f)) for f in fs]);q=min(fs,key=cost)")
g={"__name__":"x"};exec(compile(src,"x","exec"),g);import ants,numpy as np
F=g["list_files"]();g["_init"](g["load_tpm"](),None);t=g["nifti"](F,"sub-096/anat/sub-096_T1w.nii.gz")
im=ants.resample_image(g["_ants_image"](t.get_fdata(dtype="float32"),t.affine),(2,2,2),False,0);im=ants.iMath(im,"TruncateIntensity",0.001,0.999);im=ants.n4_bias_field_correction(im,shrink_factor=4,convergence={"iters":[25,25],"tol":1e-5})
M,r=g["fit_affine"](im);print(r,M.round(2))
E
python d96.py
```

```
top 60.79783630371094 mid [ 8.2841568  19.53686523 60.7978363 ] start [array([0., 0., 0.]), array([  8.2841568 ,  37.53686523, -19.2021637 ])] [np.float32(-0.5145333), np.float32(-0.35855678)]
[(array([-25.4, -29. , -10.4,  26.9, -20.5,  11.3]), np.float32(-0.79719985)), (array([  6.1,  42.6, -18.2,   0.2,   0.1,   0.1]), np.float32(-0.39909637))]
0.82857424 [[  0.31  -0.59  -0.76 -27.71]
 [ -0.12   0.77  -0.64 -26.32]
 [  1.09   0.27   0.16  -4.39]
 [  0.     0.     0.     1.  ]]
Shell cwd was reset to
```

**Agent**

Stray bright voxels above the head throw off the top-of-brain estimate in sub-096. Keeping only the largest connected component should fix that.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/p5.py <<'E'
p="entries/shao-2024/bbb.py";s=open(p).read()
a='''    i = np.argwhere(d > 0.1 * np.percentile(d[d > 0], 95))
'''
assert s.count(a)==1
s=s.replace(a,'''    L = label(binary_erosion(d > 0.1 * np.percentile(d[d > 0], 95)))[0]
    L = L == 1 + np.argmax(np.bincount(L.ravel())[1:])  # the head, without stray voxels elsewhere
    d = np.where(binary_dilation(L, iterations=2), d, 0)
    i = np.argwhere(L)
''').replace("    from scipy.ndimage import affine_transform, gaussian_filter\n","    from scipy.ndimage import affine_transform, binary_dilation, binary_erosion, gaussian_filter, label\n")
open(p,"w").write(s);open("/tmp/claude-1001/w/bbbt.py","w").write(s)
E
cd $TMPDIR/w; . v/bin/activate; python p5.py; python d96.py & python det.py 096 & python det.py 165 & wait; date -u
```

```
top 58.79783630371094 mid [ 8.2841568  19.53686523 58.7978363 ] start [array([0., 0., 0.]), array([  8.2841568 ,  37.53686523, -21.2021637 ])] [np.float32(-0.5145331), np.float32(-0.35859418)]
[(array([-24.8, -27.7,  -6.5,  22.2, -15.1,   7.2]), np.float32(-0.7859369)), (array([  6. ,  42.7, -22.9,   0.1,   0. ,  -0. ]), np.float32(-0.37319198))]
0.8230481 [[  0.36  -0.58  -0.77 -25.91]
 [ -0.17   0.74  -0.67 -26.5 ]
 [  1.07   0.31   0.16  -4.68]
 [  0.     0.     0.     1.  ]]
096 e53c91 {'affine_r': 0.823, 'det': 1.1741, 'dice_gm': 0.849, 'dice_wm': 0.9008, 'icv_est': 2.1103, 'covered': 0.1487, 'r_cbf_gm': 0.1609}
165 13c236 {'affine_r': 0.9575, 'det': 0.876, 'dice_gm': 0.7877, 'dice_wm': 0.8484, 'icv_est': 1.4615, 'covered': 0.9205, 'r_cbf_gm': 0.3333}
Sat Jan  2 09:47:40 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > d97.py <<'E'
import bbbt as g,numpy as np,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
F=g.list_files();t=g.nifti(F,"sub-096/anat/sub-096_T1w.nii.gz");d=t.get_fdata();h=t.header
print(d.shape,h["qform_code"],h["sform_code"],t.affine,t.get_qform(),h.get_zooms());p=np.percentile(d[d>0],95);print("p95",p,(d>.1*p).sum(axis=(0,1))[::10])
fig,ax=plt.subplots(1,3,figsize=(12,4))
for c in range(3): ax[c].imshow((d>.1*p).sum(c).T,origin="lower")
plt.savefig("d97.png",dpi=50)
E
python d97.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/d97.png"
}
```

```
(176, 256, 256) 1 1 [[   1.            0.            0.          -78.7158432 ]
 [   0.            1.            0.         -107.46313477]
 [   0.            0.            1.         -193.2021637 ]
 [   0.            0.            0.            1.        ]] [[   1.            0.            0.          -78.7158432 ]
 [   0.            1.            0.         -107.46313477]
 [   0.            0.            1.         -193.2021637 ]
 [   0.            0.            0.            1.        ]] (np.float32(1.0), np.float32(1.0), np.float32(1.0))
p95 442.0 [    0     0     0     0     0     0     0     0  1742  4240  5509 10130
 12083 15000 16390 16350 15172 12743  9230  4972   144     0     0     0
     0     0]
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > d98.py <<'E'
import bbbt as g,numpy as np,ants
F=g.list_files();t=g.nifti(F,"sub-096/anat/sub-096_T1w.nii.gz")
a=g._ants_image(t.get_fdata(dtype="float32"),t.affine);print(a.origin,a.spacing,a.direction)
def d(n,x): x=x.numpy();print(n,x.min(),np.percentile(x,[1,50,90,99]),(x>0).mean(),x[:,:,-3].mean())
d("raw",a);im=ants.resample_image(a,(2,2,2),False,0);d("res",im);im=ants.iMath(im,"TruncateIntensity",0.001,0.999);d("trunc",im)
im=ants.n4_bias_field_correction(im,shrink_factor=4,convergence={"iters":[25,25],"tol":1e-5});d("n4",im);x=im.numpy();print([x[:,:,k].max().round(1) for k in range(0,128,8)])
E
python d98.py
```

```
(78.7158432006836, 107.463134765625, -193.20216369628906) (1.0, 1.0, 1.0) [[-1.  0.  0.]
 [ 0. -1.  0.]
 [ 0.  0.  1.]]
raw 0.0 [  0.   0. 127. 406.] 0.1075448989868164 0.0
res 0.0 [  0.   0. 127. 406.] 0.10763757879083807 0.0
trunc 32.410004 [ 32.41000366  32.41000366 127.         406.        ] 1.0 32.410004
n4 31.920778 [ 31.93777084  32.00009918 125.31091614 401.46472687] 1.0 32.00743
[np.float32(32.1), np.float32(32.1), np.float32(32.0), np.float32(32.1), np.float32(32.1), np.float32(334.8), np.float32(412.7), np.float32(531.9), np.float32(577.4), np.float32(590.8), np.float32(590.5), np.float32(551.6), np.float32(371.7), np.float32(32.1), np.float32(32.0), np.float32(32.1)]
Shell cwd was reset to
```

**Agent**

Found it: `TruncateIntensity` fills the empty background with a nonzero value. That touches every subject, and was fatal for this one. I'll use a plain upper clip instead.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
p="entries/shao-2024/bbb.py";s=open(p).read()
a='''            im = ants.iMath(im, "TruncateIntensity", 0.001, 0.999)
'''
assert a in s
s=s.replace(a,'''            x = im.numpy()
            im = im.new_image_like(np.minimum(x, np.percentile(x[x > 0], 99.9)))
''');open(p,"w").write(s);open("bbbt.py","w").write(s)
E
(python det.py 096 165 & python det.py 115 122 & python det.py 152 001 & python det.py 139 067 & wait)
```

```
115 b3c5b5 {'affine_r': 0.9343, 'det': 0.8111, 'dice_gm': 0.8001, 'dice_wm': 0.8501, 'icv_est': 1.4334, 'covered': 0.9026, 'r_cbf_gm': 0.1809}
139 dbeac4 {'affine_r': 0.958, 'det': 0.841, 'dice_gm': 0.7859, 'dice_wm': 0.8387, 'icv_est': 1.3761, 'covered': 0.846, 'r_cbf_gm': 0.046}
152 c17733 {'affine_r': 0.9597, 'det': 0.7936, 'dice_gm': 0.7955, 'dice_wm': 0.848, 'icv_est': 1.1804, 'covered': 0.879, 'r_cbf_gm': 0.0059}
096 ceea1d {'affine_r': 0.9715, 'det': 0.882, 'dice_gm': 0.796, 'dice_wm': 0.8241, 'icv_est': 1.2043, 'covered': 0.8542, 'r_cbf_gm': 0.1469}
001 e1fd4d {'affine_r': 0.9664, 'det': 0.9757, 'dice_gm': 0.7654, 'dice_wm': 0.8444, 'icv_est': 1.6162, 'covered': 0.8379, 'r_cbf_gm': 0.3081}
165 b6b385 {'affine_r': 0.9574, 'det': 0.8723, 'dice_gm': 0.7885, 'dice_wm': 0.8491, 'icv_est': 1.4574, 'covered': 0.9214, 'r_cbf_gm': 0.3346}
122 987809 {'affine_r': 0.9602, 'det': 0.7967, 'dice_gm': 0.7893, 'dice_wm': 0.8385, 'icv_est': 1.3104, 'covered': 0.881, 'r_cbf_gm': 0.2403}
067 ec1e43 {'affine_r': 0.9669, 'det': 0.8415, 'dice_gm': 0.8028, 'dice_wm': 0.8337, 'icv_est': 1.2689, 'covered': 0.8996, 'r_cbf_gm': 0.2146}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cp norm.npz norm_old.npz; cp q.pkl q_old.pkl; cat part2.py >> entries/shao-2024/bbb.py; python full.py && date -u && python - <<'E'
import pandas as pd,numpy as np
q=pd.read_pickle("/tmp/claude-1001/w/q.pkl");t=pd.read_pickle("/tmp/claude-1001/w/tab.pkl")
print("icv corr",np.corrcoef(q.icv_est,t.icv/1e6)[0,1],"det corr",np.corrcoef(q.det,t.icv)[0,1]);print(q.sort_values("affine_r").head(8).round(3));print(q.sort_values("covered").head(8).round(3))
r=q.icv_est/(t.icv/1e6);print(r.describe());print(q.assign(r=r).sort_values("r").iloc[[0,1,2,-3,-2,-1]].round(2))
E
```

**Agent calls Bash**

```bash
cat > entries/shao-2024/claims.py <<'E'
"""How the claims of claims/shao-2024.yaml are judged on the regional values (method blocks M2, M3 and M6).

READINGS. Every open detail that M2 and M3 list is run under each of its readings. A reading of the regions is
(tissue, voxels, lobes, mtl), see `bbb.regional_values`. A reading of the model is (size, race, sex main effect):
size "gcv" (Friedman's criterion, penalty 2, the SAS default) or "cv" (10-fold cross-validation); race "candidate" or
"forced"; the refit without or with a sex main effect beside an age x sex term.

ADOPTED. Where readings disagree on a claim of absence, the criterion asks for the one the paper best supports. It
was fixed before any result was seen: "cv", because the Methods say 10-fold cross-validation and that is the only
10-fold option of the SAS procedure; race "forced", because the Results say race "was included as a covariate in
the following statistical analyses"; no added sex main effect, because the Methods refit "the basis functions
selected by MARS"; GM and WM from each person's segmentation, the only tissue segmentation in the Methods; all
voxels and all labels, because the Methods name no restriction; and the amygdala in the MTL, as the same group
lists it (doi:10.3389/fnins.2020.571480, "MTL (amygdala, hippocampus and parahippocampal gyrus)").
"""
import zlib
from concurrent.futures import ProcessPoolExecutor
from itertools import product

import numpy as np
import pandas as pd

import bbb

TISSUE, VOXELS, LOBES, MTLS = ("subject", "tpm", "aal"), ("all", "gm"), ("all", "apart"), ("3", "2")
ROI = list(product(TISSUE, VOXELS, LOBES, MTLS))
MODEL = list(product(("cv", "gcv"), ("forced", "candidate"), (False, True)))
ADOPTED_ROI, ADOPTED_MODEL = ("subject", "all", "all", "3"), ("cv", "forced", False)
SEEDS = (0, 1000, 2000, 3000, 4000)

# Supplementary file 1a to 1c: threshold ages (None for N.A.), and the terms the tables report.
KW_KNOT = {"Gray matter": 62, "White matter": 62, "Frontal lobe": None, "Temporal lobe": None, "Parietal lobe": 19,
           "ACC": 36, "PCC": 19, "Precuneus": 19, "Caudate": 62, "Putamen": None, "Amygdala": None,
           "Hippocampus": 19, "PHG": None, "MTL": None}
KW_AXS = ("Temporal lobe", "Parietal lobe", "Hippocampus", "PHG", "MTL")
CBF_KNOT = {r: 22 for r in bbb.REGIONS} | {"Caudate": 29, "Amygdala": 52, "PHG": 52, "MTL": 52}
ATT_KNOT = {r: 36 for r in bbb.REGIONS} | {"Temporal lobe": 69, "Parietal lobe": 43, "Hippocampus": 52, "MTL": 52}
ATT_SEX = ("Gray matter", "White matter", "Frontal lobe", "Temporal lobe", "ACC", "Putamen", "Amygdala")


def seed(claim, add=0):
    return zlib.crc32(f"shao-2024/{claim}".encode()) + add


def variant(region, roi):
    """The part of a region reading that bears on a region."""
    tissue, voxels, lobes, mtl = roi
    if region == "Gray matter":
        return (tissue,)
    if region == "White matter":
        return ("subject" if tissue == "subject" else "tpm",)
    if region in ("Temporal lobe", "Parietal lobe"):
        return (voxels, lobes)
    return (voxels, mtl) if region == "MTL" else (voxels,)


def all_regional_values(arr, mask, aal, names, tpm):
    """{(measure, region, variant): values of the 186 scans}."""
    V = {}
    for roi in ROI:
        if all((m, r, variant(r, roi)) in V for m in bbb.MAPS for r in bbb.REGIONS):
            continue
        t = bbb.regional_values(arr, mask, aal, names, tpm, *roi)
        for m in bbb.MAPS:
            for r in bbb.REGIONS:
                V.setdefault((m, r, variant(r, roi)), t[m][r].to_numpy())
    return V


# ---------------------------------------------------------------- free models (step A)

def _fit(job):
    key, y, age, sex, race, size, race_mode, sd = job
    ok = np.isfinite(y)
    return key, bbb.mars(y[ok], age[ok], sex[ok], race[ok], race_mode, cv_rng=np.random.default_rng(sd) if size == "cv" else None)


class Models:
    """MARS fits by (measure, region, variant, size, race, claim seed), made in parallel once and kept."""

    def __init__(self, V, tab, workers=4):
        self.V, self.tab, self.terms, self.workers = V, tab, {}, workers
        self.v = (tab.age.to_numpy(float), tab.sex.to_numpy(float), tab.race.to_numpy(float))

    def _key(self, claim, m, r, roi, size, race, add):
        return (m, r, variant(r, roi), size, race, seed(claim, add) if size == "cv" else None)

    def prepare(self, wants):
        """wants: [(claim, measure, region)]. Fits every reading and, for cross-validation, the five seeds."""
        jobs = {}
        for c, m, r in wants:
            for roi, (size, race), add in product(ROI, product(("cv", "gcv"), ("forced", "candidate")), SEEDS):
                k = self._key(c, m, r, roi, size, race, add)
                if k not in self.terms and k not in jobs:
                    jobs[k] = (k, self.V[k[:3]], *self.v, size, race, k[5])
        with ProcessPoolExecutor(self.workers) as ex:
            self.terms.update(ex.map(_fit, jobs.values(), chunksize=8))
        return len(jobs)

    def get(self, claim, m, r, roi, model, add=0):
        size, race, sex_main = model
        k = self._key(claim, m, r, roi, size, race, add)
        return bbb.Refit(self.terms[k], self.V[k[:3]], *self.v, sex_main=sex_main)


# ---------------------------------------------------------------- fixed models (step B)

def fixed(y, tab, measure, region, race=True, axs=None, sex=None, sex_main=False, keep=None):
    """The refit with the terms and the threshold age of Supplementary file 1a to 1c put in.

    axs: None as the table, "linear" sex x age, or a knot for sex x (age - knot)+. sex: None as the table, True to add a
    sex main effect. race: with or without the race indicators.
    """
    H = lambda k, s: ("age", float(k), s)
    S = ("sex",)
    t = [()]
    if measure == "kw":
        k = KW_KNOT[region]
        if k:
            t.append((H(k, 1),))
        if axs is None and region in KW_AXS:
            axs = k or "linear"
        main = bool(sex)
    elif measure == "CBF":
        k = CBF_KNOT[region]
        t += [(H(k, -1),), (H(k, 1),)]
        if axs is None and region == "Hippocampus":
            axs = "linear"
        main = region != "Hippocampus" if sex is None else sex
    else:
        k = ATT_KNOT[region]
        t += [(H(k, -1),)] if region == "Temporal lobe" else [(H(k, 1),)]
        if region == "Amygdala":
            t.append((H(k, -1),))
        main = region in ATT_SEX if sex is None else sex
    if axs is not None:
        t.append((("age",), S) if axs == "linear" else (H(axs, 1), S))
    if main or sex_main:
        t.append((S,))
    if race:
        t += [(("race", (l,)),) for l in sorted(set(tab.race))[1:]]
    return bbb.Refit(t, y, tab.age, tab.sex, tab.race)


# ---------------------------------------------------------------- what the criteria ask of a model

def within(x, v, tol):
    return abs(x - v) <= tol + 1e-12


def term_p(fit, which):
    """p of every refitted coefficient whose term is in `which`: {term in words: (estimate, p)}."""
    out = {}
    for j, t in enumerate(fit.terms):
        if t in which:
            c = np.zeros(len(fit.terms))
            c[j] = 1
            r = fit.contrast(c)
            out[bbb.name(t)] = (r["est"], r["p"])
    return out


def knee(fit, age, tol_age, slope, tol, before="none", slope_before=None, tol_before=None):
    """Does the model change course at `age` as the claim says? Returns (holds, description of the nearest knot).

    before: "none", no age term acts below the knot; "ns", none is significant there; "slope", the slope just below
    is `slope_before` within `tol_before`. The slopes of both sexes must comply.
    """
    if not fit.knots:
        return False, dict(knot=np.nan)
    seg, best = fit.segments(), None
    for k in fit.knots:
        aft, bef = [s for s in seg if abs(s[0] - k) < 1e-9], [s for s in seg if s[1] <= k + 1e-9]
        if not aft:
            continue
        a = [fit.slope(aft[0][2], s) for s in (0, 1)]
        b = [fit.slope(x[2], s) for x in bef for s in (0, 1)]
        good = lambda r, v, t: r["p"] < 0.05 and np.sign(r["est"]) == np.sign(v) and within(r["est"], v, t)
        if before == "none":
            okb = all(r["est"] == 0 for r in b)
        elif before == "ns":
            okb = all(r["p"] >= 0.05 for r in b)
        else:
            okb = bool(bef) and all(good(fit.slope(bef[-1][2], s), slope_before, tol_before) for s in (0, 1))
        near = within(k, age, tol_age)
        d = dict(knot=k, slope_f=a[0]["est"], p_f=a[0]["p"], slope_m=a[1]["est"], p_m=a[1]["p"],
                 before_f=fit.slope(bef[-1][2], 0)["est"] if bef else np.nan, near=near, before_ok=okb,
                 slope_ok=all(good(r, slope, tol) for r in a))
        score = (near and okb and d["slope_ok"], near, -abs(k - age))
        if best is None or score > best[0]:
            best = (score, d)
    return (bool(best[0][0]), best[1]) if best else (False, dict(knot=np.nan))


def interaction(fit, value, tol, sign=-1):
    """Age x sex terms of a model: the sex difference in slope where each acts. Returns (holds, the best one)."""
    best = None
    for t in fit.axs:
        h = next(f for f in t if f[0] == "age")
        lo, hi = fit.age.min(), fit.age.max()
        rng = (lo, hi) if len(h) == 1 else ((h[1], hi) if h[2] > 0 else (lo, h[1]))
        for a, b, mid in fit.segments():
            if mid < rng[0] or mid > rng[1]:
                continue
            d = fit.slope_diff(mid)
            ok = d["p"] < 0.05 and np.sign(d["est"]) == sign and within(d["est"], value, tol)
            r = dict(diff=d["est"], p=d["p"], lo=d["lo"], hi=d["hi"], start=a, end=b, knot=h[1] if len(h) > 1 else np.nan,
                     slope_f=fit.slope(mid, 0)["est"], p_f=fit.slope(mid, 0)["p"], slope_m=fit.slope(mid, 1)["est"])
            s = (ok, -abs(d["est"] - value))
            if best is None or s > best[0]:
                best = (s, r)
    return (bool(best[0][0]), best[1]) if best else (False, None)


def female_decline(fit):
    """Smallest p of a negative slope of females, over the age ranges of a model (1 when there is none)."""
    r = [fit.slope(m, 0) for _, _, m in fit.segments()]
    return min([x["p"] for x in r if x["est"] < 0], default=1.0)


def sex_level(fit):
    """Male minus female, when the model holds sex without an age x sex term; None otherwise."""
    return fit.sex_diff() if fit.sex_terms and not fit.axs else None


# ---------------------------------------------------------------- regional regressions (M6)

def regress(y, x, sex, race=None):
    """Coefficient of y on x with sex (and race) as covariates: estimate, 95% CI, p."""
    from scipy import stats
    X = [np.ones(len(y)), x, sex] + ([] if race is None else [(race == l).astype(float) for l in sorted(set(race))[1:]])
    X = np.column_stack(X)
    ok = np.isfinite(y) & np.isfinite(x)
    X, y = X[ok], y[ok]
    G = np.linalg.pinv(X.T @ X)
    b = G @ X.T @ y
    d = len(y) - np.linalg.matrix_rank(X)
    se = np.sqrt(((y - X @ b) ** 2).sum() / d * G[1, 1])
    h = stats.t.ppf(0.975, d) * se
    return dict(est=b[1], lo=b[1] - h, hi=b[1] + h, p=2 * stats.t.sf(abs(b[1]) / se, d), n=len(y))
E
cat > $TMPDIR/w/dry.py <<'E'
import sys,time,os
sys.path.insert(0,"entries/shao-2024")
import bbb,claims as C,numpy as np,pandas as pd,pickle
if __name__=="__main__":
    which=sys.argv[1];z=np.load(f"norm{which}.npz");tab=pd.read_pickle("tab.pkl") if os.path.exists("tab.pkl") else None
    arr={k:z[k] for k in ("kw","CBF","ATT","gm","wm")};mask=z["mask"];aal,names=bbb.load_aal();tpm=bbb.load_tpm();t=time.time()
    V=C.all_regional_values(arr,mask,aal,names,tpm);print("roi",len(V),round(time.time()-t,1));t=time.time()
    M=C.Models(V,tab);n=M.prepare([("fig1b-gm-kw-decline-after-62","kw","Gray matter"),("fig2a-parietal-kw-age-by-sex","kw","Parietal lobe")]);print(n,"fits",round(time.time()-t,1))
    f=M.get("fig1b-gm-kw-decline-after-62","kw","Gray matter",C.ADOPTED_ROI,C.ADOPTED_MODEL);print([bbb.name(x) for x in f.terms],C.knee(f,62,6.2,-.82,.535))
    g=M.get("fig2a-parietal-kw-age-by-sex","kw","Parietal lobe",C.ADOPTED_ROI,C.ADOPTED_MODEL);print([bbb.name(x) for x in g.terms],C.interaction(g,-.2,.155),C.female_decline(g))
    b=C.fixed(V[("kw","Parietal lobe",("all","all"))],tab,"kw","Parietal lobe");print([bbb.name(x) for x in b.terms],C.interaction(b,-.2,.155))
    t=time.time();base=np.column_stack([tab.age,tab.sex]+[(tab.race==l) for l in (1,2,3,4)]+[tab.icv]).astype(float);ok=np.isfinite(arr["kw"]).sum(0)>93
    T,D=bbb.voxel_glm(arr["kw"],[arr["CBF"],arr["ATT"]],arr["gm"],base,["age","sex"],"age",ok);print("glm",round(time.time()-t,1),ok.sum());t=time.time();L,k=bbb.clusters(T,mask,1.97,-1);print(k,round(time.time()-t,1))
E
cd $TMPDIR/w; . v/bin/activate; sleep 20; python dry.py _old
```

```
min 35.664244922002155 peak GB 2.06574 1.234516
          count   mean    std    min    25%    50%    75%    max
affine_r  186.0  0.967  0.012  0.891  0.960  0.968  0.975  0.987
det       186.0  0.877  0.057  0.694  0.840  0.872  0.914  1.061
dice_gm   186.0  0.789  0.012  0.750  0.782  0.790  0.795  0.834
dice_wm   186.0  0.834  0.014  0.741  0.827  0.836  0.842  0.870
icv_est   186.0  1.354  0.129  1.030  1.258  1.353  1.444  1.780
r_cbf_gm  186.0  0.204  0.096 -0.046  0.141  0.222  0.276  0.419
covered   186.0  0.874  0.045  0.723  0.851  0.885  0.903  0.951
       s  affine_r    det  dice_gm  dice_wm  icv_est  r_cbf_gm  covered
81   082     0.944  0.830    0.802    0.839    1.110    -0.046    0.951
176  177     0.977  0.944    0.765    0.806    1.525    -0.027    0.849
89   090     0.891  1.061    0.807    0.850    1.418    -0.023    0.849
104  105     0.953  0.984    0.775    0.815    1.479    -0.009    0.870
87   088     0.956  0.928    0.784    0.823    1.342    -0.004    0.884
151  152     0.960  0.794    0.796    0.848    1.180     0.006    0.879
105  106     0.954  0.915    0.813    0.843    1.291     0.007    0.836
103  104     0.960  0.833    0.792    0.841    1.178     0.011    0.896
       s  affine_r    det  dice_gm  dice_wm  icv_est  r_cbf_gm  covered
82   083     0.971  0.867    0.750    0.803    1.218     0.049    0.918
[... 45 more lines not kept]
```

```
entries/shao-2024/bbb.py:384: RuntimeWarning: invalid value encountered in divide
  mean = lambda sel: (x0 * sel).sum(1) / (ok & sel).sum(1)
roi 105 7.5
84 fits 7.0
['1', 'race in {1}', 'race in {2}', 'race in {3}', 'race in {4}', '(age-57)+ x male'] (False, {'knot': 57.0, 'slope_f': 0.0, 'p_f': 1.0, 'slope_m': -1.08624672869118, 'p_m': 0.0005656070013262877, 'before_f': 0.0, 'near': True, 'before_ok': True, 'slope_ok': False})
['1', 'race in {1}', 'race in {2}', 'race in {3}', 'race in {4}', '(age-60)+ x male'] (False, {'diff': -1.6817825942430753, 'p': 0.00020715567679461188, 'lo': np.float64(-2.5577984920379873), 'hi': np.float64(-0.8057666964481635), 'start': 60.0, 'end': np.float64(87.0), 'knot': 60.0, 'slope_f': 0.0, 'p_f': 1.0, 'slope_m': -1.6817825942430753}) 1.0
['1', '(age-19)+', '(age-19)+ x male', 'race in {1}', 'race in {2}', 'race in {3}', 'race in {4}'] (True, {'diff': -0.3345079228335377, 'p': 0.003080827602529312, 'lo': np.float64(-0.5544895670704336), 'hi': np.float64(-0.11452627859664175), 'start': 19.0, 'end': np.float64(87.0), 'knot': 19.0, 'slope_f': -0.22126094369148863, 'p_f': 0.054290775595106866, 'slope_m': -0.5557688665250263})
glm 15.1 213169
{1: 3890, 18: 41859} 0.0
Shell cwd was reset to
```

**Agent**

Normalization now succeeds for all 186 (affine r ≥ 0.89, with every scan covering at least 72% of the brain). Next, a draft of every claim test on the real data.

**Agent calls Bash**

```bash
cat >> entries/shao-2024/claims.py <<'E'


# ---------------------------------------------------------------- running every reading

def survey(M, claim, measure, region, test, add=0):
    """`test(fit)` -> (holds, details) for a region under every reading that bears on it: one row per reading.

    The sex main effect readings are run only where they make a different model, and cross-validated rows use the claim's
    seed plus `add`."""
    rows, seen = [], set()
    for roi, model in product(ROI, MODEL):
        k = (variant(region, roi), model)
        if k in seen:
            continue
        seen.add(k)
        f = M.get(claim, measure, region, roi, model, add)
        if model[2] and f.terms == M.get(claim, measure, region, roi, model[:2] + (False,), add).terms:
            continue
        ok, d = test(f)
        rows.append(dict(region=region, roi=" ".join(variant(region, roi)), size=model[0], race=model[1], sex_main=model[2],
                         holds=bool(ok), **(d or {}), model=" + ".join(bbb.name(t) for t in f.terms if t and t[0][0] != "race" or len(t) > 1),
                         adopted=variant(region, roi) == variant(region, ADOPTED_ROI) and model == ADOPTED_MODEL))
    return pd.DataFrame(rows)


def bundles(M, claim, measure, tests, add=0):
    """For claims on several regions, where one reading must serve all: how many regions hold under each reading.

    tests: {region: test}. Returns a table of reading by region."""
    rows, cache = [], {}
    for roi, model in product(ROI, MODEL):
        row = {}
        for r, t in tests.items():
            k = (r, variant(r, roi), model)
            if k not in cache:
                cache[k] = bool(t(M.get(claim, measure, r, roi, model, add))[0])
            row[r] = cache[k]
        rows.append(dict(roi=" ".join(roi), size=model[0], race=model[1], sex_main=model[2],
                         adopted=roi == ADOPTED_ROI and model == ADOPTED_MODEL, **row, n=sum(row.values())))
    return pd.DataFrame(rows)
E
cat > $TMPDIR/w/draft.py <<'E'
import sys,time,os
sys.path.insert(0,"entries/shao-2024")
import bbb,claims as C,numpy as np,pandas as pd,pickle
pd.set_option("display.width",250,"display.max_columns",40,"display.max_colwidth",70,"display.max_rows",400)
W=[("fig1b-gm-kw-decline-after-62","kw",["Gray matter"]),("fig1b-gm-kw-no-sex-difference","kw",["Gray matter"]),("fig1c-gm-att-longer-in-males","ATT",["Gray matter"]),("fig1c-gm-att-rise-after-36","ATT",["Gray matter"]),("fig1d-gm-cbf-higher-in-females","CBF",["Gray matter"]),("fig1d-gm-cbf-decline-slows-after-22","CBF",["Gray matter"]),
("fig2a-parietal-kw-age-by-sex","kw",["Parietal lobe"]),("fig2b-temporal-kw-age-by-sex","kw",["Temporal lobe"]),("fig2c-mtl-kw-age-by-sex","kw",["MTL"]),("fig2d-hippocampus-kw-age-by-sex","kw",["Hippocampus"]),("fig2e-phg-kw-age-by-sex","kw",["PHG"]),
("supp1a-other-regions-kw-no-sex-difference","kw",[r for r in bbb.REGIONS if r not in C.KW_AXS]),("supp1a-regional-kw-decline-onset-varies","kw",["White matter","Caudate","ACC","PCC","Precuneus"]),("supp1a-frontal-putamen-amygdala-kw-stable","kw",["Frontal lobe","Putamen","Amygdala"]),
("fig2f-hippocampus-cbf-age-by-sex","CBF",["Hippocampus"]),("fig2-cbf-att-rates-similar-between-sexes","CBF",[r for r in bbb.REGIONS if r!="Hippocampus"]),("fig2-cbf-att-rates-similar-between-sexes","ATT",list(bbb.REGIONS)),("supp1b-regional-cbf-lower-in-males","CBF",[r for r in bbb.REGIONS if r not in("Gray matter","Hippocampus")]),("supp1c-regional-att-longer-in-males","ATT",[r for r in bbb.REGIONS if r!="Gray matter"])]
if __name__=="__main__":
    z=np.load("norm.npz");tab=pd.read_pickle("tab.pkl");arr={k:z[k] for k in ("kw","CBF","ATT","gm","wm")};mask=z["mask"];aal,names=bbb.load_aal();tpm=bbb.load_tpm()
    V=C.all_regional_values(arr,mask,aal,names,tpm);M=C.Models(V,tab);t=time.time();n=M.prepare([(c,m,r) for c,m,rs in W for r in rs]);print(n,"fits",time.time()-t)
    pickle.dump((V,tab,M.terms),open("models.pkl","wb"))
E
cd $TMPDIR/w; . v/bin/activate; python draft.py; date -u
```

```
2220 fits 204.5085165500641
Sat Jan  2 10:31:24 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/shao-2024; python3 - <<'E'
s=open("claims.py").read()
s=s.replace('''    def prepare(self, wants):
        """wants: [(claim, measure, region)]. Fits every reading and, for cross-validation, the five seeds."""''','''    def prepare(self, wants, seeds=SEEDS):
        """wants: [(claim, measure, region)]. Fits every reading and, for cross-validation, each seed."""''').replace('("forced", "candidate")), SEEDS):','("forced", "candidate")), seeds):')
s+='''

def outcome(a, b):
    return "reproduced" if a else "partially_reproduced" if b else "not_reproduced"


def table(df, drop=()):
    """A table as text, with short numbers."""
    d = df.drop(columns=[c for c in drop if c in df])
    return d.to_string(index=False, float_format=lambda x: f"{x:.3g}", na_rep="-", max_colwidth=90)


def fixed_table(V, tab, measure, region, value, races=(True, False), **kw):
    """Step B for a region under each region reading, with and without race. value(fit) -> details with `holds`."""
    rows = []
    for v in dict.fromkeys(variant(region, r) for r in ROI):
        for race in races:
            f = fixed(V[(measure, region, v)], tab, measure, region, race=race, **kw)
            rows.append(dict(region=region, roi=" ".join(v), race=race, **value(f)))
    return pd.DataFrame(rows)


def report(M, M1, claim, measure, region, test, step_b, rows=12):
    """Print steps A and B of a claim on one region, over readings, seeds, and with one scan per person.

    step_b: a table from `fixed_table`. Returns the outcome, the survey and whether the outcome is the same at all seeds."""
    s = survey(M, claim, measure, region, test)
    print(f"Step A, MARS free. {int(s.holds.sum())} of {len(s)} readings meet the criterion. Those that do, then the adopted one:")
    print(table(pd.concat([s[s.holds].head(rows), s[s.adopted & ~s.holds]]), drop=("region", "near", "before_ok", "slope_ok")))
    print("\\nBy reading (number that hold / number run):")
    for c in ("roi", "size", "race", "sex_main"):
        print("  " + c + ": " + ", ".join(f"{k} {int(g.holds.sum())}/{len(g)}" for k, g in s.groupby(c, sort=False)))
    print("\\nStep B, the paper's terms and threshold put in:")
    print(table(step_b, drop=("region",)))
    b = bool(step_b.holds.any())
    by = {a: survey(M, claim, measure, region, test, a) for a in SEEDS}
    out = {a: outcome(x.holds.any(), b) for a, x in by.items()}
    print("\\nFive seeds (readings that hold, outcome): " + "; ".join(f"+{a}: {int(x.holds.sum())}, {out[a]}" for a, x in by.items()))
    x = survey(M1, claim, measure, region, test)
    print(f"One scan per person ({len(M1.tab)} scans): step A holds under {int(x.holds.sum())} of {len(x)} readings.")
    print("Outcome by the criterion:", out[0])
    return out[0], s, len(set(out.values())) == 1
'''
open("claims.py","w").write(s)
E
cat > $TMPDIR/w/see.py <<'E'
import sys;sys.path.insert(0,"entries/shao-2024")
import bbb,claims as C,numpy as np,pandas as pd,pickle
from draft import W
if __name__=="__main__":
    V,tab,terms=pickle.load(open("models.pkl","rb"));M=C.Models(V,tab);M.terms=terms
    # persons-only
    k=(tab.scan_of==tab.s).values;t1=tab[k].reset_index(drop=True);M1=C.Models({a:b[k] for a,b in V.items()},t1)
    import os
    if os.path.exists("m1.pkl"): M1.terms=pickle.load(open("m1.pkl","rb"))
    else: M1.prepare([(c,m,r) for c,m,rs in W for r in rs],seeds=(0,));pickle.dump(M1.terms,open("m1.pkl","wb"))
    B=lambda mid,v,tol,sg=None:(lambda f:(lambda a:dict(slope=a["est"],lo=a["lo"],hi=a["hi"],p=a["p"],holds=a["p"]<.05 and C.within(a["est"],v,tol)))(f.slope(mid,0)))
    def go(cl,m,r,test,val,**k): print("\n#######",cl);print(C.report(M,M1,cl,m,r,test,C.fixed_table(V,tab,m,r,val,**k))[0::2])
    go("fig1b-gm-kw-decline-after-62","kw","Gray matter",lambda f:C.knee(f,62,6.2,-.82,.535),B(75,-.82,.535))
    go("fig1c-gm-att-rise-after-36","ATT","Gray matter",lambda f:C.knee(f,36,3.6,5.55,1.72,"ns"),B(60,5.55,1.72))
    def b2(f): x,y=f.slope(15,0),f.slope(50,0);return dict(before=x["est"],p_before=x["p"],after=y["est"],p=y["p"],holds=x["p"]<.05 and y["p"]<.05 and C.within(x["est"],-1.39,.62) and C.within(y["est"],-.39,.08))
    go("fig1d-gm-cbf-decline-slows-after-22","CBF","Gray matter",lambda f:C.knee(f,22,2.2,-.39,.08,"slope",-1.39,.62),b2)
    def lev(v,t):
        def g(f):
            a=C.sex_level(f);return (False,{}) if a is None else (a["p"]<.05 and C.within(a["est"],v,t),dict(diff=a["est"],p=a["p"]))
        return g
    def lb(v,t): return lambda f:(lambda a:dict(diff=a["est"],lo=a["lo"],hi=a["hi"],p=a["p"],holds=a["p"]<.05 and C.within(a["est"],v,t)))(f.sex_diff())
    go("fig1c-gm-att-longer-in-males","ATT","Gray matter",lev(83.15,45.965),lb(83.15,45.965))
    go("fig1d-gm-cbf-higher-in-females","CBF","Gray matter",lev(-8.91,3.03),lb(-8.91,3.03))
E
cd $TMPDIR/w; . v/bin/activate; python see.py
```

```
####### fig1b-gm-kw-decline-after-62
Step A, MARS free. 0 of 21 readings meet the criterion. Those that do, then the adopted one:
    roi size   race  sex_main  holds  knot  slope_f  p_f  slope_m      p_m  before_f            model  adopted
subject   cv forced     False  False    57        0    1   -0.992 0.000552         0 (age-57)+ x male     True

By reading (number that hold / number run):
  roi: subject 0/7, tpm 0/7, aal 0/7
  size: cv 0/9, gcv 0/12
  race: forced 0/12, candidate 0/9
  sex_main: False 0/12, True 0/9

Step B, the paper's terms and threshold put in:
    roi  race  slope    lo     hi       p  holds
subject  True -0.818 -1.38 -0.255 0.00466   True
subject False -0.838 -1.38 -0.297 0.00256   True
    tpm  True -0.819 -1.38 -0.255 0.00464   True
    tpm False -0.839 -1.38 -0.298 0.00254   True
    aal  True -0.859 -1.43 -0.284 0.00365   True
    aal False -0.893 -1.44 -0.341 0.00167   True

[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/shao-2024; python3 - <<'E'
s=open("claims.py").read()
s=s.replace('''def report(M, M1,''','''def gcv(fit, penalty=2.0):
    """Friedman's criterion of a refitted model, as `bbb.mars` uses it."""
    n, k = len(fit.age), len(fit.terms)
    return fit.s2 * fit.dof / n / (1 - (k + penalty * (k - 1) / 2) / n) ** 2


def compare_gcv(M, claim, measure, region, roi=ADOPTED_ROI):
    """GCV of the terms MARS selects by GCV, and of the terms of the paper's table, both with race in."""
    a = M.get(claim, measure, region, roi, ("gcv", "forced", False))
    b = fixed(M.V[(measure, region, variant(region, roi))], M.tab, measure, region)
    return gcv(a), gcv(b)


def report(M, M1,''').replace('''    b = bool(step_b.holds.any())
''','''    a, p = compare_gcv(M, claim, measure, region)
    print(f"GCV of the terms MARS selects {a:.5g}, of the paper's terms {p:.5g} (lower is better).")
    b = bool(step_b.holds.any())
''')
open("claims.py","w").write(s)
E
cat > $TMPDIR/w/see2.py <<'E'
exec(open("see.py").read().split('    go("fig1b')[0].replace('if __name__=="__main__":','if 1:'))
def ia(v,t,female=False):
    def f(m):
        ok,d=C.interaction(m,v,t)
        if d is None: return False,{}
        fd=C.female_decline(m);return ok and (not female or fd>=.05),dict(d,female_p=fd)
    return f
def iaknot(v,t):
    def f(m):
        ok,d=C.interaction(m,v,t)
        if d is None: return False,{}
        return ok and any(C.within(k,19,1.9) for k in m.knots),dict(d,knots=",".join(f"{k:g}" for k in m.knots))
    return f
def bval(v,t):
    return lambda f:(lambda a,x:dict(diff=a["est"],lo=a["lo"],hi=a["hi"],p=a["p"],slope_f=x["est"],p_f=x["p"],slope_m=f.slope(60,1)["est"],holds=a["p"]<.05 and C.within(a["est"],v,t)))(f.slope_diff(60),f.slope(60,0))
if __name__=="__main__":
  for cl,m,r,v,t,kn in [("fig2a-parietal-kw-age-by-sex","kw","Parietal lobe",-.2,.155,1),("fig2b-temporal-kw-age-by-sex","kw","Temporal lobe",-.22,.12,0),("fig2c-mtl-kw-age-by-sex","kw","MTL",-.15,.11,0),("fig2d-hippocampus-kw-age-by-sex","kw","Hippocampus",-.14,.12,1),("fig2e-phg-kw-age-by-sex","kw","PHG",-.15,.11,0),("fig2f-hippocampus-cbf-age-by-sex","CBF","Hippocampus",-.1,.045,2)]:
    print("\n########",cl);tb=pd.concat([C.fixed_table(V,tab,m,r,bval(v,t),sex_main=sm).assign(sex_main=sm) for sm in (False,True)])
    o=C.report(M,M1,cl,m,r,iaknot(v,t) if kn==1 else ia(v,t,kn==0),tb,rows=8);print(o[0],o[2])
    if kn==0 or kn==1:
        s=C.survey(M,cl,m,r,ia(v,t));print("interaction in tol, other parts ignored:",s.holds.sum(),"of",len(s));print(C.table(s[s.holds].head(6)))
E
cd $TMPDIR/w; . v/bin/activate; python see2.py > see2.txt; cut -c1-230 see2.txt
```

```
######## fig2a-parietal-kw-age-by-sex
Step A, MARS free. 0 of 29 readings meet the criterion. Those that do, then the adopted one:
    roi size   race  sex_main  holds  diff        p   lo     hi  start  end  knot  slope_f  p_f  slope_m knots            model  adopted
all all   cv forced     False  False -1.23 0.000335 -1.9 -0.567     57   92    57        0    1    -1.23    57 (age-57)+ x male     True

By reading (number that hold / number run):
  roi: all all 0/7, all apart 0/7, gm all 0/8, gm apart 0/7
  size: cv 0/13, gcv 0/16
  race: forced 0/16, candidate 0/13
  sex_main: False 0/16, True 0/13

Step B, the paper's terms and threshold put in:
      roi  race   diff     lo      hi       p  slope_f     p_f  slope_m  holds  sex_main
  all all  True -0.305  -0.52 -0.0901 0.00568   -0.213  0.0612   -0.519   True     False
  all all False -0.293 -0.506 -0.0787  0.0076   -0.272 0.00976   -0.565   True     False
all apart  True -0.315 -0.531    -0.1 0.00427   -0.216  0.0576   -0.532   True     False
all apart False -0.304 -0.517 -0.0904 0.00552    -0.27  0.0103   -0.574   True     False
   gm all  True -0.302  -0.52 -0.0845 0.00678   -0.216  0.0608   -0.519   True     False
   gm all False  -0.29 -0.507  -0.074 0.00881   -0.276 0.00974   -0.566   True     False
 gm apart  True -0.315 -0.531 -0.0979 0.00467   -0.213  0.0635   -0.528   True     False
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/see3.py <<'E'
exec(open("see.py").read().split('    B=lambda mid')[0].replace('if __name__=="__main__":','if 1:'))
AD=C.ADOPTED_ROI
def noterm(which):
    def f(m):
        tp=C.term_p(m,getattr(m,which) if which!="both" else m.age_terms);sig={k:v for k,v in tp.items() if v[1]<.05};return not sig,dict(sig="; ".join(f"{k} {v[0]:.3g} (p={v[1]:.2g})" for k,v in sig.items()))
    return f
def summ(cl,m,regs,test,MM=M,adds=C.SEEDS):
    for a in adds:
        b=C.bundles(MM,cl,m,{r:test(r) for r in regs},a);ad=b[b.adopted].iloc[0]
        print(f"+{a} adopted {ad.n}/{len(regs)}", "range",b.n.min(),b.n.max(),b.n.value_counts().to_dict(),"fail adopted:",[r for r in regs if not ad[r]] if a==0 else "")
    return b
if __name__=="__main__":
    print("== no sex GM");s=C.survey(M,"fig1b-gm-kw-no-sex-difference","kw","Gray matter",noterm("sex_terms"));print(s.holds.sum(),len(s));print(C.table(s.head(40)))
    print([ (a,C.survey(M,"fig1b-gm-kw-no-sex-difference","kw","Gray matter",noterm("sex_terms"),a).query("adopted").holds.tolist()) for a in C.SEEDS])
    for cl,m,rs in W:
        if cl.startswith("supp1a-other"): print(cl);summ(cl,m,rs,lambda r:noterm("axs"))
        if cl.startswith("supp1a-frontal"): print(cl);summ(cl,m,rs,lambda r:noterm("both"))
        if cl.startswith("fig2-cbf"): print(cl,m);summ(cl,m,rs,lambda r:noterm("axs"))
        if cl.startswith("supp1a-regional"):
            T={"White matter":(-.87,.545),"Caudate":(-.83,.585),"ACC":(-.35,.24),"PCC":(-.41,.225),"Precuneus":(-.36,.205)}
            print(cl);summ(cl,m,rs,lambda r:(lambda f:C.knee(f,C.KW_KNOT[r],C.KW_KNOT[r]*.1,*T[r])))
            for r in rs: print(C.table(C.fixed_table(V,tab,m,r,lambda f:dict(f.slope(85,0),holds=f.slope(85,0)["p"]<.05 and C.within(f.slope(85,0)["est"],*T[r])))))
    def lev(E):
        def g(r):
            def h(f):
                a=C.sex_level(f);return (a is not None and a["p"]<.05 and C.within(a["est"],*E[r]),{})
            return h
        return g
    E1={"White matter":(-7.81,2.755),"Frontal lobe":(-8.43,3.175),"Temporal lobe":(-9.36,3.2),"Parietal lobe":(-10.77,3.34),"ACC":(-8.01,3.425),"PCC":(-10.97,4.19),"Precuneus":(-10.65,3.49),"Caudate":(-5.28,2.24),"Putamen":(-4.75,2.575),"Amygdala":(-5.35,2.815),"PHG":(-5.75,2.705),"MTL":(-5.59,2.575)}
    E2={"White matter":(73.93,45.75),"Frontal lobe":(84.99,46.33),"Temporal lobe":(91.12,48.91),"ACC":(95.01,51.455),"Putamen":(80.03,48.155),"Amygdala":(61.81,45.345)}
    for cl,m,E in [("supp1b-regional-cbf-lower-in-males","CBF",E1),("supp1c-regional-att-longer-in-males","ATT",E2)]:
        print(cl);summ(cl,m,list(E),lev(E));tb=pd.concat([C.fixed_table(V,tab,m,r,lambda f:(lambda a:dict(a,paper=E[r][0],holds=a["p"]<.05 and C.within(a["est"],*E[r])))(f.sex_diff())) for r in E]);print(C.table(tb[tb.race]))
        print("raceF holds",tb[~tb.race].groupby("region").holds.all().to_dict())
    # M6
    old=tab.age.values>=62
    for nm,age,x in [("8-61 CBF",~old,"CBF"),("62+ CBF",old,"CBF"),("8-61 ATT",~old,"ATT"),("62+ ATT",old,"ATT")]:
        rr=[dict(r=r,**C.regress(V[("kw",r,C.variant(r,AD))][age],V[(x,r,C.variant(r,AD))][age],tab.sex.values[age].astype(float)),p_race=C.regress(V[("kw",r,C.variant(r,AD))][age],V[(x,r,C.variant(r,AD))][age],tab.sex.values[age].astype(float),tab.race.values[age])["p"]) for r in bbb.REGIONS];print(nm);print(C.table(pd.DataFrame(rr)))
E
cd $TMPDIR/w; . v/bin/activate; python see3.py > see3.txt 2>&1; cut -c1-240 see3.txt
```

```
== no sex GM
0 24
     region     roi size      race  sex_main  holds                                                                                        sig                                                                                      model  adopt
Gray matter subject   cv    forced     False  False                       (age-57)+ x male -2.02 (p=2.8e-05); (age-70)+ x male 2.99 (p=0.0074)                                                        (age-57)+ x male + (age-70)+ x male     Tr
Gray matter subject   cv    forced      True  False                       (age-57)+ x male -2.09 (p=0.00012); (age-70)+ x male 3.08 (p=0.0078)                                                 (age-57)+ x male + (age-70)+ x male + male    Fal
Gray matter subject   cv candidate     False  False                                                        (age-19)+ x male -0.316 (p=0.00018)                                               (age-19)+ x male + race in {0,3} x (age-72)+    Fal
Gray matter subject   cv candidate      True  False                                                         (age-19)+ x male -0.374 (p=0.0016)                                        (age-19)+ x male + race in {0,3} x (age-72)+ + male    Fal
Gray matter subject  gcv    forced     False  False                       (age-57)+ x male -2.02 (p=2.8e-05); (age-70)+ x male 2.99 (p=0.0074)                                                        (age-57)+ x male + (age-70)+ x male    Fal
Gray matter subject  gcv    forced      True  False                       (age-57)+ x male -2.09 (p=0.00012); (age-70)+ x male 3.08 (p=0.0078)                                                 (age-57)+ x male + (age-70)+ x male + male    Fal
Gray matter subject  gcv candidate     False  False                       (age-19)+ x male -0.376 (p=2.2e-05); (age-79)+ x male 7.1 (p=0.0013)  (age-19)+ x male + race in {0,3} x (age-72)+ + (age-76)+ x race in {2} + (age-79)+ x male    Fal
Gray matter subject  gcv candidate      True  False   
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/glm.py <<'E'
import sys,os;sys.path.insert(0,"entries/shao-2024")
import bbb,numpy as np,pandas as pd,time
from concurrent.futures import ThreadPoolExecutor
if __name__=="__main__":
    z=np.load("norm.npz");tab=pd.read_pickle("tab.pkl");arr={k:z[k] for k in ("kw","CBF","ATT","gm","wm")};mask=z["mask"];aal,names=bbb.load_aal()
    cov=np.isfinite(arr["kw"]).sum(0);A=aal[mask];print("all",(cov==186).sum(),"half",(cov>93).sum(),mask.sum())
    R={"prefrontal":("Frontal_",),"cingulate":("Cingulum",),"precuneus":("Precuneus",),"lat temporal":bbb.LAT_TEMPORAL,"occipital":bbb.OCCIPITAL,"insula":("Insula",),"med temporal":("Hippocampus","ParaHippocampal","Amygdala"),"parietal":bbb.PARIETAL,"lat prefrontal":("Frontal_Sup_L","Frontal_Sup_R","Frontal_Sup_Orb","Frontal_Mid","Frontal_Inf"),"supramarginal":("SupraMarginal",),"hippocampus":("Hippocampus",),"frontal":bbb.FRONTAL,"calcarine":("Calcarine",)}
    RM={k:bbb.label_mask(aal,names,v) for k,v in R.items()};RM["post temporal"]=RM["lat temporal"]&(((np.arange(109)*2-126)< -35)[None,:,None])
    for who in ("all186","persons"):
        k=np.ones(186,bool) if who=="all186" else (tab.scan_of==tab.s).values
        base=np.column_stack([tab.age,tab.sex]+[(tab.race==l) for l in (1,2,3,4)]+[tab.icv,(tab.age-50)*tab.sex]).astype(float)[k]
        for g,test,thr in (("GLM1","age",1.97),("GLM2","axs",1.90)):
            for y in bbb.MAPS:
                Z=[arr[m][k] for m in bbb.MAPS if m!=y];B=base if g=="GLM2" else base[:,:-1]
                ok=np.isfinite(arr[y][k]).sum(0)>k.sum()/2
                T,D=bbb.voxel_glm(arr[y][k],Z,arr["gm"][k],B,["age","sex","r1","r2","r3","r4","icv","axs"],test,ok);np.save(f"T_{who}_{g}_{y}.npy",T)
                for mk in ("all","half"):
                    t=np.where(cov==186,T,np.nan) if mk=="all" else T
                    for s in (-1,1):
                        L,c=bbb.clusters(t,mask,thr,s);hit={r:int(((L>0)&m).sum()) for r,m in RM.items() if ((L>0)&m).any()}
                        v=L[mask]>0;print(who,g,y,mk,"sign",s,"sizes",sorted(c.values(),reverse=True)[:8],"tot",v.sum(),"gmfrac",round(v[np.isfinite(t)&(arr["gm"].mean(0)>.5)].mean(),2),hit if who=="all186" or g=="GLM2" else "",flush=True)
E
cd $TMPDIR/w; . v/bin/activate; python glm.py
```

```
all 98859 half 212441 236204
all186 GLM1 kw all sign -1 sizes [19979, 2285] tot 22264 gmfrac 0.23 {'prefrontal': 1911, 'cingulate': 1760, 'precuneus': 170, 'lat temporal': 2605, 'occipital': 1637, 'insula': 1564, 'med temporal': 271, 'parietal': 807, 'lat prefrontal': 1241, 'supramarginal': 30, 'hippocampus': 237, 'frontal': 4058, 'calcarine': 418, 'post temporal': 891}
all186 GLM1 kw all sign 1 sizes [] tot 0 gmfrac 0.0 {}
all186 GLM1 kw half sign -1 sizes [49581] tot 49581 gmfrac 0.22 {'prefrontal': 7620, 'cingulate': 1779, 'precuneus': 880, 'lat temporal': 6008, 'occipital': 6811, 'insula': 1572, 'med temporal': 771, 'parietal': 4503, 'lat prefrontal': 6824, 'supramarginal': 34, 'hippocampus': 551, 'frontal': 14458, 'calcarine': 996, 'post temporal': 1924}
all186 GLM1 kw half sign 1 sizes [] tot 0 gmfrac 0.0 {}
all186 GLM1 CBF all sign -1 sizes [94975] tot 94975 gmfrac 0.99 {'prefrontal': 16321, 'cingulate': 7566, 'precuneus': 3437, 'lat temporal': 7727, 'occipital': 4588, 'insula': 3574, 'med temporal': 1098, 'parietal': 9921, 'lat prefrontal': 13510, 'supramarginal': 1741, 'hippocampus': 762, 'frontal': 23038, 'calcarine': 1698, 'post temporal': 2488}
all186 GLM1 CBF all sign 1 sizes [] tot 0 gmfrac 0.0 {}
all186 GLM1 CBF half sign -1 sizes [205246] tot 205246 gmfrac 0.98 {'prefrontal': 37138, 'cingulate': 7644, 'precuneus': 6702, 'lat temporal': 23725, 'occipital': 20412, 'insula': 3604, 'med temporal': 3833, 'parietal': 27314, 'lat prefrontal': 30508, 'supramarginal': 3104, 'hippocampus': 1556, 'frontal': 54588, 'calcarine': 3974, 'post temporal': 8779}
all186 GLM1 CBF half sign 1 sizes [] tot 0 gmfrac 0.0 {}
all186 GLM1 ATT all sign -1 sizes [] tot 0 gmfrac 0.0 {}
all186 GLM1 ATT all sign 1 sizes [56898] tot 56898 gmfrac 0.52 {'prefrontal': 9013, 'cingulate': 3974, 'precuneus': 1776, 'lat temporal': 4950, 'occipital': 1676, 'insula': 1271, 'med temporal': 851, 'parietal': 5526, 'lat prefrontal': 7292, 'supramarginal': 1401, 'hippocampus': 530, 'frontal': 120
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/misc.py <<'E'
import sys;sys.path.insert(0,"entries/shao-2024")
import bbb,claims as C,numpy as np,pandas as pd,pickle,itertools
F=bbb.list_files();F0=bbb.list_files("1.0.0");print("v1.0.0 diff",[k for k in set(F)|set(F0) if F.get(k,{}).get("id")!=F0.get(k,{}).get("id")],len(F0))
subs,tab=bbb.load_all(F);pickle.dump((subs,tab),open("subs.pkl","wb"))
k=[d["kw"][d["kw"]>0] for d in subs];f=np.array([(x==200).mean() for x in k]);g=np.array([(np.abs(x-200)<.01).mean() for x in k]);print("exact200",(f>0).sum(),np.sort(f)[-5:],"near",np.sort(g)[-5:],"gt200",[(d["s"],round(float(x.max()),1),round((x>200).mean(),4)) for d,x in zip(subs,k) if x.max()>200.01][:12])
print("other round values",[(d["s"],np.unique(x,return_counts=True)[1].max()) for d,x in zip(subs,k)][:5])
print("age>60 cap mean", f[tab.age>61].mean(), f[tab.age<36].mean())
z=np.load("norm.npz");mask=z["mask"];cov=np.isfinite(z["kw"]).sum(0);v=np.zeros(bbb.SHAPE);v[mask]=cov
zz=np.where((v==186).any((0,1)))[0]*2-72;print("all-mask z range",zz.min(),zz.max());zz=np.where((v>93).any((0,1)))[0]*2-72;print("half z",zz.min(),zz.max())
for n,l in [("prefrontal",(120,122,124)),("cing",(90,160,66)),("precun",(92,64,118)),("lat temp",(108,48,82)),("occ",(110,48,86)),("insula",(48,128,74)),("kw latPFC",(34,118,124)),("kw parietal",(128,82,122)),("kw temp",(144,66,80)),("cbf smg",(144,86,100)),("cbf hip",(126,110,56)),("cbf fr",(142,142,84)),("att smg",(122,74,122)),("att pt",(144,70,82)),("att calc",(110,56,82))]:
    i=np.array(l)//2;aal,nm=(bbb.load_aal() if n=="prefrontal" else (aal,nm));
    print(n,"voxidx",i,"n cov",int(v[tuple(i)]),"AAL",nm.get(int(aal[tuple(i)])),"| flipped x",nm.get(int(aal[90-i[0],i[1],i[2]])))
V,tab2,_=pickle.load(open("models.pkl","rb"));sx=tab.sex.values.astype(float)
R={"cbf":["Putamen","Amygdala","Hippocampus","PHG","MTL"],"att":["Gray matter","Temporal lobe","Precuneus"]}
E={"Putamen":(-.54,.465),"Amygdala":(-.57,.405),"Hippocampus":(-.59,.375),"PHG":(-.5,.345),"MTL":(-.54,.36)}
y=tab.age.values<62
for race in (None,1):
  for vx in ("all","gm"):
    for mt in "32": print("M6 cbf",race,vx,mt,[(r,round(a["est"],2),round(a["p"],3)) for r in R["cbf"] for a in [C.regress(V[("kw",r,C.variant(r,("subject",vx,"all",mt)))][y],V[("CBF",r,C.variant(r,("subject",vx,"all",mt)))][y],sx[y],None if race is None else tab.race.values[y])]])
mn={}
for roi in C.ROI:
    for r in bbb.REGIONS:
        w=C.variant(r,roi);mn[(r,w)]=C.regress(V[("kw",r,w)][~y],V[("CBF",r,w)][~y],sx[~y])["p"]
print("62+ min p",sorted(mn.items(),key=lambda t:t[1])[:5])
for r in bbb.REGIONS:
    w=C.variant(r,C.ADOPTED_ROI);f=C.fixed(V[("ATT",r,w)],tab,"ATT",r,axs="linear",sex=True);print(r,{a:round(float(b),3) for a,b in f.slope_diff(60).items()})
E
cd $TMPDIR/w; . v/bin/activate; python misc.py
```

```
v1.0.0 diff ['dataset_description.json', 'CHANGES', 'README'] 1495
exact200 104 [0.02548504 0.03902292 0.04691689 0.04698683 0.15545654] near [0.02553984 0.03908323 0.04691689 0.04709055 0.15570068] gt200 [('021', 254.6, np.float64(0.293))]
other round values [('001', np.int64(2)), ('002', np.int64(2)), ('003', np.int64(2)), ('004', np.int64(2)), ('005', np.int64(24))]
age>60 cap mean 0.0020399499795222403 0.0028965539605625657
all-mask z range -26 56
half z -44 82
prefrontal voxidx [60 61 62] n cov 184 AAL Frontal_Mid_L | flipped x Frontal_Mid_R
cing voxidx [45 80 33] n cov 186 AAL Cingulum_Ant_L | flipped x Cingulum_Ant_L
precun voxidx [46 32 59] n cov 186 AAL Precuneus_L | flipped x Precuneus_L
lat temp voxidx [54 24 41] n cov 186 AAL None | flipped x Calcarine_R
occ voxidx [55 24 43] n cov 186 AAL None | flipped x Calcarine_R
insula voxidx [24 64 37] n cov 186 AAL Insula_R | flipped x Insula_L
kw latPFC voxidx [17 59 62] n cov 185 AAL Frontal_Mid_R | flipped x None
kw parietal voxidx [64 41 61] n cov 186 AAL Parietal_Inf_L | flipped x Parietal_Inf_R
kw temp voxidx [72 33 40] n cov 185 AAL Temporal_Mid_L | flipped x Temporal_Mid_R
cbf smg voxidx [72 43 50] n cov 186 AAL SupraMarginal_L | flipped x SupraMarginal_R
cbf hip voxidx [63 55 28] n cov 186 AAL Hippocampus_L | flipped x Hippocampus_R
cbf fr voxidx [71 71 42] n cov 186 AAL Frontal_Inf_Oper_L | flipped x Frontal_Inf_Oper_R
att smg voxidx [61 37 61] n cov 185 AAL Parietal_Inf_L | flipped x Parietal_Inf_R
att pt voxidx [72 35 41] n cov 186 AAL Temporal_Mid_L | flipped x Temporal_Mid_R
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/shao-2024/claims.py <<'E'


# ---------------------------------------------------------------- plots

COLORS = {0: "#D55E00", 1: "#0072B2"}  # females, males


def scatter_fit(ax, tab, y, fits, title, unit):
    """Regional values against age by sex, with model curves. fits: [(Refit, line style, label)]."""
    for s, n, k in ((0, "females", "o"), (1, "males", "^")):
        i = (tab.sex == s).to_numpy()
        ax.scatter(tab.age[i], y[i], s=12, marker=k, color=COLORS[s], alpha=0.5, label=n)
        for f, ls, lab in fits:
            g = np.linspace(tab.age.min(), tab.age.max(), 169)
            ax.plot(g, [f.row(a, s) @ f.b for a in g], ls, color=COLORS[s], lw=2, label=f"{n}, {lab}")
    ax.set(title=title, xlabel="age (years)", ylabel=unit)


def forest(ax, labels, est, lo, hi, paper, tol, title, unit):
    """Estimates with 95% CI beside the paper's values and their tolerance."""
    y = np.arange(len(labels))[::-1]
    for i, (v, t) in enumerate(zip(paper, tol)):
        ax.fill_betweenx([y[i] - 0.35, y[i] + 0.35], v - t, v + t, color="0.85", lw=0, label="paper, within tolerance" if i == 0 else None)
    ax.plot(paper, y, "k|", ms=12, mew=2, label="paper")
    est, lo, hi = map(np.asarray, (est, lo, hi))
    ax.errorbar(est, y, xerr=[est - lo, hi - est], fmt="o", color="#0072B2", ms=5, label="here, 95% CI")
    ax.axvline(0, color="k", lw=0.6)
    ax.set_yticks(y, labels)
    ax.set(title=title, xlabel=unit)
    ax.legend(fontsize=7)
E
cat > $TMPDIR/w/build.py <<'E'
import nbformat as nbf,yaml,sys
R=""
C=[];md=lambda s:C.append(("md",[],s.strip("\n")));code=lambda s,*t:C.append(("code",list(t),s.strip("\n")))
exec(open(sys.argv[1] if len(sys.argv)>1 else "cells.py").read())
nb=nbf.v4.new_notebook();nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}}
for i,(k,t,s) in enumerate(C):
    c=nbf.v4.new_markdown_cell(s) if k=="md" else nbf.v4.new_code_cell(s);c.id=f"c{i:03d}"
    if t:c.metadata["tags"]=t
    nb.cells.append(c)
nbf.write(nb,R+"entries/shao-2024/reproduce_shao_2024.ipynb");print(len(C),"cells")
E
cat > $TMPDIR/w/cells.py <<'E'
md("""HEADER""")
code('''
import time
T0 = time.time()
import warnings
import bbb
import claims as C
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
warnings.filterwarnings("ignore", category=RuntimeWarning)
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
files = bbb.list_files()
subs, tab = bbb.load_all(files)
aal, names = bbb.load_aal()
tpm = bbb.load_tpm()
print(len(files), "files in", bbb.DATASET, bbb.TAG)
print("id of every file read, by kind (the first subject's; the others are read by the same pattern):")
for n in files:
    if n.startswith("sub-001/"):
        print("  ", n, files[n]["id"])
import hashlib
read = sorted(n for n in files if n.startswith("sub-") and not n.endswith("M0.nii") or n.endswith("M0.nii"))
print("SHA-256 over 'name id' of all", len(read), "subject files:", hashlib.sha256("\\n".join(f"{n} {files[n]['id']}" for n in read).encode()).hexdigest())
''')
md("""## Normalization to MNI space

The maps are in each person's own space. This step segments the T1w image and brings the maps to the 2 mm MNI grid of SPM12's tissue priors (`bbb.normalize`), in place of SPM12, which needs MATLAB. It takes most of the run time.""")
code('''
mask = tpm[..., :3].sum(-1) > 0.5
t = time.time()
arr, q = bbb.normalize_all(files, subs, tpm, mask)
print(f"{len(q)} scans normalized in {(time.time() - t) / 60:.0f} min; {mask.sum()} voxels of 2 mm in the brain of the priors")
''')
md("""## Data check""")
code('''
print("Scans:", len(tab), "| females", (tab.sex == 0).sum(), "males", (tab.sex == 1).sum(), "| age", tab.age.min(), "to", tab.age.max(), "| paper: 186, 97 F, 89 M, 8 to 92")
print("Persons with a T1w image of their own:", tab.scan_of.nunique())
print("\\nRace by sex (columns 0 female, 1 male). Paper: White 36 F 29 M, Latinx 16 F 11 M, African American 26 F 21 M, Asian 19 F 28 M")
print(pd.crosstab(tab.race.map(bbb.RACE), tab.sex).to_string())
r = pd.DataFrame([{**{k: d[k][d["kw"] > 0].mean() for k in bbb.MAPS}, **{k + "_max": d[k].max() for k in bbb.MAPS},
                   **{k + "_min": d[k][d["kw"] > 0].min() for k in bbb.MAPS}} for d in subs])
print("\\nNative maps, over scans. kw in 1/min, CBF in ml/100 g/min, ATT in ms, the units of dataset_description.json:")
print(r.describe().loc[["min", "50%", "max"]].round(1).to_string())
print("\\nICV (mm3):", tab.icv.min().round(), "to", tab.icv.max().round())
print("\\nNormalization. affine_r: fit of the affine step; dice: overlap of the warped tissue with the priors; r_cbf_gm: correlation of CBF")
print("with gray matter probability over brain voxels (the maps lie on the T1w image); covered: share of the brain with data.")
print(q.drop(columns="s").describe().loc[["min", "25%", "50%", "75%", "max"]].round(3).to_string())
print("Correlation of ICV given with the brain volume found here:", round(np.corrcoef(tab.icv, q.icv_est)[0, 1], 2))
print("Scans where CBF follows gray matter (r > 0):", (q.r_cbf_gm > 0).sum(), "of", len(q))

vol = lambda v, fill=np.nan: (lambda x: (x.__setitem__(mask, v), x)[1])(np.full(bbb.SHAPE, fill))
fig, ax = plt.subplots(1, 4, figsize=(12, 3.2))
for a, (v, n, lim) in zip(ax, [(arr["gm"].mean(0), "gray matter probability", (0, 1)), (np.nanmean(arr["kw"], 0), "kw (1/min)", (80, 150)),
                          (np.nanmean(arr["CBF"], 0), "CBF (ml/100 g/min)", (20, 70)), (np.nanmean(arr["ATT"], 0), "ATT (ms)", (1100, 1700))]):
    im = a.imshow(vol(v)[:, :, 40].T, origin="lower", vmin=lim[0], vmax=lim[1], cmap="viridis")
    a.contour((aal[:, :, 40] > 0).T, [0.5], colors="w", linewidths=0.7)
    a.set_title("Mean of 186 scans, z = 8 mm\\n" + n)
    a.axis("off")
    plt.colorbar(im, ax=a, shrink=0.7)
plt.tight_layout(); plt.show()
''',"sanity")
md("""### Problems in the data

Each cell below loads only what it needs and can be run on its own after the first cell.""")
code('''
# Ten of the 186 "participants" are repeat scans: groups of subjects share one T1w file, byte for byte, and age, sex, race and ICV.
g = tab.groupby("t1_id").filter(lambda x: len(x) > 1)
for _, x in g.groupby("scan_of"):
    same = all(x[c].nunique() == 1 for c in ("age", "sex", "race", "icv"))
    m0 = np.corrcoef([subs[int(s) - 1]["M0"].ravel() for s in x.s])[0, 1:]
    kw = np.corrcoef([subs[int(s) - 1]["kw"].ravel() for s in x.s])[0, 1:]
    print("sub-" + ", sub-".join(x.s), "| same T1w checksum, same age, sex, race, ICV:", same, "| age", x.age.iloc[0], "sex", x.sex.iloc[0],
          "| r with the first scan, M0", m0.round(3), "kw", kw.round(3))
print(len(g), "scans of", g.scan_of.nunique(), "persons;", tab.scan_of.nunique(), "persons in all. The maps differ, so these are repeat scans, not copies.")
iu = np.triu_indices(168, 1)
M = np.corrcoef([d["M0"].ravel() for d in subs])
pairs = [(i, j) for i in range(186) for j in range(i) if tab.scan_of[i] == tab.scan_of[j]]
print("M0 correlation between different persons (sub-001 to sub-168): highest", M[:168, :168][iu].max().round(3), "; within the groups: lowest", min(M[i, j] for i, j in pairs).round(3))
fig, ax = plt.subplots(1, 3, figsize=(11, 3))
ax[0].hist(M[:168, :168][iu], 60, color="0.6", label="different persons")
ax[0].hist([M[i, j] for i, j in pairs], 10, color="#D55E00", label="pairs that share a T1w file")
ax[0].set(yscale="log", xlabel="correlation of two M0 images", ylabel="pairs of subjects", title="Subjects that share a T1w also share an M0"); ax[0].legend(fontsize=7)
for a, s in zip(ax[1:], ("183", "184")):
    a.imshow(subs[int(s) - 1]["kw"][:, :, 6].T, origin="lower", vmin=0, vmax=200); a.set_title(f"kw of sub-{s}, slice 7"); a.axis("off")
plt.tight_layout(); plt.show()
''',"finding-repeat-scans")
code('''
# In 14 subjects the header of M0 places it elsewhere than the headers of the kw, CBF and ATT maps, although the voxels correspond.
from scipy.ndimage import affine_transform
S = np.eye(4); S[2, 3] = 1  # map slice k is M0 slice k + 1
rows = []
for d in subs:
    off = np.linalg.inv(d["affine"]) @ d["m0_affine"] @ S
    c = np.array([32, 31, 6, 1.0])
    mm = np.linalg.norm((d["affine"] @ c - d["m0_affine"] @ S @ c)[:3])
    K, hi = d["kw"] > 0, d["M0"] > 0.25 * np.percentile(d["M0"], 97)
    A = np.linalg.inv(d["m0_affine"]) @ d["affine"]
    h = affine_transform(hi.astype(float), A[:3, :3], A[:3, 3], K.shape, order=1) > 0.5
    dice = lambda a: 2 * (a & K).sum() / (a.sum() + K.sum())
    rows.append(dict(s=d["s"], shift_mm=mm, by_voxel=dice(hi[:, :, 1:13]), by_header=dice(h), rot=np.abs(off[:3, :3] - np.eye(3)).max()))
h = pd.DataFrame(rows)
odd = h[(h.rot > 1e-3) | (h.shift_mm > 0.1)]
print(len(odd), "subjects. shift_mm: distance between the two headers at the middle of the slab. Overlap (Dice) of the brain in M0 with the maps, by voxel and by header:")
print(odd.drop(columns="rot").round(2).to_string(index=False))
ok = h.drop(odd.index)
print("the other", len(ok), ": by voxel", ok.by_voxel.mean().round(3), "by header", ok.by_header.mean().round(3))
fig, ax = plt.subplots(figsize=(4.2, 3.4))
ax.scatter(ok.by_voxel, ok.by_header, s=10, color="0.6", label=f"{len(ok)} subjects, headers agree")
ax.scatter(odd.by_voxel, odd.by_header, s=22, color="#D55E00", label=f"{len(odd)} subjects, M0 header differs")
ax.plot([0.1, 1], [0.1, 1], "k-", lw=0.6)
ax.set(xlabel="overlap of M0 and maps, by voxel index", ylabel="overlap, by header", title="M0 and the maps match by voxel, not by header"); ax.legend(fontsize=7)
plt.show()
''',"finding-m0-header")
code('''
# Six subjects have race code 0, which dataset_description.json does not define (1 White, 2 Latinx, 3 African American, 4 Asian).
# No plot: the codes say it.
print(tab[tab.race == 0][["s", "age", "sex", "race"]].to_string(index=False))
paper = {1: (36, 29), 2: (16, 11), 3: (26, 21), 4: (19, 28)}
for r, (f, m) in paper.items():
    print(f"{bbb.RACE[r]:17s} paper {f} F {m} M | files {((tab.race == r) & (tab.sex == 0)).sum()} F {((tab.race == r) & (tab.sex == 1)).sum()} M")
''',"finding-race-zero")
code('''
# kw is cut at exactly 200 per minute, which is not documented; sub-021 alone is not cut.
cap = pd.DataFrame([dict(s=d["s"], at_200=(d["kw"] == 200).sum() / (d["kw"] > 0).sum(), above=(d["kw"] > 200.01).sum() / (d["kw"] > 0).sum(), max=d["kw"].max()) for d in subs])
print((cap.at_200 > 0).sum(), "scans have voxels at exactly 200; the largest shares:")
print(cap.sort_values("at_200", ascending=False).head(4).round(3).to_string(index=False))
print("scans with values above 200:"); print(cap[cap.above > 0].round(3).to_string(index=False))
''',"finding-kw-ceiling")
code('''
# Voxel size, skull-stripping and where the demographics are.
z = pd.Series([" x ".join(f"{v:.2f}" for v in d["zooms"]) for d in subs], index=tab.s)
print("voxel size (mm):", z.value_counts().to_dict(), "| not 3.5 x 3.5 x 8:", list(z[z != "3.50 x 3.50 x 8.00"].index), "| paper: 3.5 x 3.5 x 8")
print("participants.tsv in the dataset:", "participants.tsv" in files, "| age, sex, race and ICV are in MATLAB files:", [n for n in files if n.startswith("sub-001") and n.endswith(".mat")])
t1 = bbb.nifti(files, "sub-001/anat/sub-001_T1w.nii.gz").get_fdata()
print(f"sub-001_T1w: {100 * (t1 == 0).mean():.0f}% of voxels are exactly 0 (the skull is removed; no file says so)")
''',"finding-metadata")
md("""## Regional models

Mean kw, CBF and ATT in the 14 regions, under each reading of the regions (M2), then MARS under each reading of the model (M3). `claims.py` says what each reading is and which one is adopted, and why. Cross-validated fits are made with the claim's seed and four more. Step B puts the terms and the threshold age of Supplementary file 1a to 1c into the refit.""")
code('''
V = C.all_regional_values(arr, mask, aal, names, tpm)
persons = (tab.scan_of == tab.s).to_numpy()
tab1 = tab[persons].reset_index(drop=True)
REG, OTHER9 = bbb.REGIONS, [r for r in bbb.REGIONS if r not in C.KW_AXS]
ONSET = ["White matter", "Caudate", "ACC", "PCC", "Precuneus"]
CBF12, ATT6 = [r for r in REG if r not in ("Gray matter", "Hippocampus")], ["White matter", "Frontal lobe", "Temporal lobe", "ACC", "Putamen", "Amygdala"]
WANT = [("fig1b-gm-kw-decline-after-62", "kw", ["Gray matter"]), ("fig1b-gm-kw-no-sex-difference", "kw", ["Gray matter"]),
        ("fig1c-gm-att-longer-in-males", "ATT", ["Gray matter"]), ("fig1c-gm-att-rise-after-36", "ATT", ["Gray matter"]),
        ("fig1d-gm-cbf-higher-in-females", "CBF", ["Gray matter"]), ("fig1d-gm-cbf-decline-slows-after-22", "CBF", ["Gray matter"]),
        ("fig2a-parietal-kw-age-by-sex", "kw", ["Parietal lobe"]), ("fig2b-temporal-kw-age-by-sex", "kw", ["Temporal lobe"]),
        ("fig2c-mtl-kw-age-by-sex", "kw", ["MTL"]), ("fig2d-hippocampus-kw-age-by-sex", "kw", ["Hippocampus"]),
        ("fig2e-phg-kw-age-by-sex", "kw", ["PHG"]), ("supp1a-other-regions-kw-no-sex-difference", "kw", OTHER9),
        ("supp1a-regional-kw-decline-onset-varies", "kw", ONSET), ("supp1a-frontal-putamen-amygdala-kw-stable", "kw", ["Frontal lobe", "Putamen", "Amygdala"]),
        ("fig2f-hippocampus-cbf-age-by-sex", "CBF", ["Hippocampus"]), ("fig2-cbf-att-rates-similar-between-sexes", "CBF", [r for r in REG if r != "Hippocampus"]),
        ("fig2-cbf-att-rates-similar-between-sexes", "ATT", list(REG)), ("supp1b-regional-cbf-lower-in-males", "CBF", CBF12), ("supp1c-regional-att-longer-in-males", "ATT", ATT6)]
t = time.time()
M = C.Models(V, tab)
n = M.prepare([(c, m, r) for c, m, rs in WANT for r in rs])
M1 = C.Models({k: v[persons] for k, v in V.items()}, tab1)
n1 = M1.prepare([(c, m, r) for c, m, rs in WANT for r in rs], seeds=(0,))
print(f"{n} MARS fits on 186 scans and {n1} on {len(tab1)} scans, one per person (the first), in {(time.time() - t) / 60:.1f} min")
print("Candidate knots in age (SAS spacing rule):", bbb._knots(tab.age.to_numpy(float), 3).astype(int))

# A test of the MARS code on made-up data with a known answer.
rng = np.random.default_rng(C.seed("mars-check"))
a, s, r = (tab[c].to_numpy(float) for c in ("age", "sex", "race"))
for lab, y in [("100 - 0.9 (age-62)+", 100 - 0.9 * np.maximum(a - 62, 0)), ("100 - 0.5 (age-36)+ - 8 male", 100 - 0.5 * np.maximum(a - 36, 0) - 8 * s), ("noise only", 0 * a)]:
    f = bbb.Refit(bbb.mars(y + rng.normal(0, 4, 186), a, s, r, cv_rng=np.random.default_rng(C.seed("mars-check", 1))), y, a, s, r)
    print(f"made-up data, {lab}, noise SD 4: MARS selects", [bbb.name(x) for x in f.terms[1:]])

OUT, SEED_OK = {}, {}
def value(mid, v, tol):
    """Slope at an age, both sexes alike, against the paper's."""
    def g(f):
        r = f.slope(mid, 0)
        return dict(slope=r["est"], lo=r["lo"], hi=r["hi"], p=r["p"], holds=r["p"] < 0.05 and C.within(r["est"], v, tol))
    return g
def level(v, tol):
    """Male minus female in the free model: a sex term without an age x sex term."""
    def g(f):
        r = C.sex_level(f)
        return (False, {}) if r is None else (r["p"] < 0.05 and C.within(r["est"], v, tol), dict(male_minus_female=r["est"], p=r["p"]))
    return g
def level_b(v, tol):
    def g(f):
        r = f.sex_diff()
        return dict(male_minus_female=r["est"], lo=r["lo"], hi=r["hi"], p=r["p"], holds=r["p"] < 0.05 and C.within(r["est"], v, tol))
    return g
def two_fits(claim, measure, region, unit, title):
    """Data with the free model (adopted reading, left) and the paper's terms (right)."""
    y = V[(measure, region, C.variant(region, C.ADOPTED_ROI))]
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.2), sharey=True)
    C.scatter_fit(ax[0], tab, y, [(M.get(claim, measure, region, C.ADOPTED_ROI, C.ADOPTED_MODEL), "-", "MARS")], title + ": MARS, adopted reading", unit)
    C.scatter_fit(ax[1], tab, y, [(C.fixed(y, tab, measure, region), "-", "fit")], title + ": the paper's terms and threshold", "")
    ax[1].legend(fontsize=6)
    plt.tight_layout(); plt.show()
    print(f"plotted values: {np.nanmin(y):.3g} to {np.nanmax(y):.3g}")
''')
def cl(i,title): md(f"### {title}\n\n`{i}`. {ST[i]}")
d=yaml.safe_load(open(R+"claims/shao-2024.yaml"));ST={c["id"]:"> "+" ".join(c["statement"].split()) for c in d["claims"]}
RES={}
import os
if os.path.exists("results.py"): exec(open("results.py").read())
def res(i): md("**Result: "+RES.get(i,"TODO.** TODO"))
def simple(i,title,src):
    cl(i,title);code(src,"claim:"+i);res(i)
simple("fig1b-gm-kw-decline-after-62","Gray matter kw falls after 62 (Figure 1B)",'''
c = "fig1b-gm-kw-decline-after-62"
OUT[c], _, SEED_OK[c] = C.report(M, M1, c, "kw", "Gray matter", lambda f: C.knee(f, 62, 6.2, -0.82, 0.535),
                                 C.fixed_table(V, tab, "kw", "Gray matter", value(75, -0.82, 0.535)))
two_fits(c, "kw", "Gray matter", "kw (1/min)", "Gray matter kw")
''')
simple("fig1b-gm-kw-no-sex-difference","No sex difference in gray matter kw (Figure 1B)",'''
c = "fig1b-gm-kw-no-sex-difference"
def no_term(which):
    """Holds when no term of a kind has a refitted coefficient with p < 0.05."""
    def g(f):
        sig = {k: v for k, v in C.term_p(f, getattr(f, which)).items() if v[1] < 0.05}
        return not sig, dict(significant="; ".join(f"{k}: {v[0]:.3g}, p = {v[1]:.1g}" for k, v in sig.items()))
    return g
s = C.survey(M, c, "kw", "Gray matter", no_term("sex_terms"))
print(f"{int(s.holds.sum())} of {len(s)} readings hold no significant sex or age x sex term. The adopted reading and the first of each kind:")
print(C.table(pd.concat([s[s.adopted], s[~s.adopted].groupby(["size", "race"], sort=False).head(1)]), drop=("region", "model")))
ad = {a: bool(C.survey(M, c, "kw", "Gray matter", no_term("sex_terms"), a).query("adopted").holds.iloc[0]) for a in C.SEEDS}
print("adopted reading holds at each seed:", ad)
x = C.survey(M1, c, "kw", "Gray matter", no_term("sex_terms")); print(f"One scan per person: {int(x.holds.sum())} of {len(x)} readings hold.")
y = V[("kw", "Gray matter", ("subject",))]
e = lambda r, u: f"{r['est']:.3g} [{r['lo']:.3g}, {r['hi']:.3g}] {u}, p = {r['p']:.2g}"
print("\\nSize of the effects, added to the step B model (knot 62, race in):")
print("  sex:", e(C.fixed(y, tab, "kw", "Gray matter", sex=True).sex_diff(), "1/min (male minus female)"))
print("  sex x (age-62)+:", e(C.fixed(y, tab, "kw", "Gray matter", axs=62).slope_diff(75), "1/min per year"))
print("  sex x age, with a sex main effect:", e(C.fixed(y, tab, "kw", "Gray matter", axs="linear", sex=True).slope_diff(50), "1/min per year"))
OUT[c], SEED_OK[c] = ("reproduced" if ad[0] else "not_reproduced"), len(set(ad.values())) == 1
print("Outcome by the criterion:", OUT[c])
fig, ax = plt.subplots(figsize=(5.5, 3.2))
C.scatter_fit(ax, tab, y, [(M.get(c, "kw", "Gray matter", C.ADOPTED_ROI, C.ADOPTED_MODEL), "-", "MARS")], "Gray matter kw: MARS separates the sexes (adopted reading)", "kw (1/min)")
ax.legend(fontsize=6); plt.show()
''')
simple("fig1c-gm-att-longer-in-males","Gray matter ATT is longer in males (Figure 1C)",'''
c = "fig1c-gm-att-longer-in-males"
OUT[c], _, SEED_OK[c] = C.report(M, M1, c, "ATT", "Gray matter", level(83.15, 45.965), C.fixed_table(V, tab, "ATT", "Gray matter", level_b(83.15, 45.965)))
two_fits(c, "ATT", "Gray matter", "ATT (ms)", "Gray matter ATT")
''')
simple("fig1c-gm-att-rise-after-36","Gray matter ATT lengthens after 36 (Figure 1C)",'''
c = "fig1c-gm-att-rise-after-36"
OUT[c], s, SEED_OK[c] = C.report(M, M1, c, "ATT", "Gray matter", lambda f: C.knee(f, 36, 3.6, 5.55, 1.72, "ns"), C.fixed_table(V, tab, "ATT", "Gray matter", value(60, 5.55, 1.72)))
print("Readings with a knot within 3.6 years of 36:", int(s.near.fillna(False).sum()), "of", len(s), "| with the slope of females after it within tolerance:",
      int((s.near.fillna(False) & ((s.slope_f - 5.55).abs() <= 1.72)).sum()), "| of males:", int((s.near.fillna(False) & ((s.slope_m - 5.55).abs() <= 1.72)).sum()))
y = V[("ATT", "Gray matter", ("subject",))]
H = lambda k, s: (("age", float(k), s),)
b = bbb.Refit([(), H(36, -1), H(36, 1), (("sex",),)] + [(("race", (l,)),) for l in (1, 2, 3, 4)], y, tab.age, tab.sex, tab.race).slope(20, 0)
print(f"Slope before 36 when it is allowed in step B: {b['est']:.2f} [{b['lo']:.2f}, {b['hi']:.2f}] ms per year, p = {b['p']:.2g}")
fig, ax = plt.subplots(figsize=(5.5, 3))
k = np.arange(14, 76); rss = [(lambda f: f.s2 * f.dof)(bbb.Refit([(), H(x, 1), (("sex",),)] + [(("race", (l,)),) for l in (1, 2, 3, 4)], y, tab.age, tab.sex, tab.race)) for x in k]
ax.plot(k, rss, color="#0072B2"); ax.axvline(36, color="k", ls="--", lw=1, label="paper, 36"); ax.axvspan(32.4, 39.6, color="0.88", label="tolerance")
print("single knot with the least residual, step B form:", k[int(np.argmin(rss))], "years")
ax.set(xlabel="knot put into the step B model (years)", ylabel="residual sum of squares (ms$^2$)", title="Where a single knot fits gray matter ATT best"); ax.legend(fontsize=7); plt.show()
''')
simple("fig1d-gm-cbf-higher-in-females","Gray matter CBF is higher in females (Figure 1D)",'''
c = "fig1d-gm-cbf-higher-in-females"
OUT[c], _, SEED_OK[c] = C.report(M, M1, c, "CBF", "Gray matter", level(-8.91, 3.03), C.fixed_table(V, tab, "CBF", "Gray matter", level_b(-8.91, 3.03)))
two_fits(c, "CBF", "Gray matter", "CBF (ml/100 g/min)", "Gray matter CBF")
''')
simple("fig1d-gm-cbf-decline-slows-after-22","Gray matter CBF falls steeply until 22 (Figure 1D)",'''
c = "fig1d-gm-cbf-decline-slows-after-22"
def two(f):
    a, b = f.slope(15, 0), f.slope(50, 0)
    return dict(before=a["est"], p_before=a["p"], after=b["est"], p_after=b["p"],
                holds=a["p"] < 0.05 and b["p"] < 0.05 and C.within(a["est"], -1.39, 0.62) and C.within(b["est"], -0.39, 0.08))
OUT[c], s, SEED_OK[c] = C.report(M, M1, c, "CBF", "Gray matter", lambda f: C.knee(f, 22, 2.2, -0.39, 0.08, "slope", -1.39, 0.62), C.fixed_table(V, tab, "CBF", "Gray matter", two))
print("Readings with a knot within 2.2 years of 22:", int(s.near.fillna(False).sum()), "of", len(s))
y = V[("CBF", "Gray matter", ("subject",))]
fig, ax = plt.subplots(figsize=(5.5, 3))
k = np.arange(14, 76); rss = [(lambda f: f.s2 * f.dof)(bbb.Refit([(), H(x, 1), H(x, -1), (("sex",),)] + [(("race", (l,)),) for l in (1, 2, 3, 4)], y, tab.age, tab.sex, tab.race)) for x in k]
ax.plot(k, rss, color="#0072B2"); ax.axvline(22, color="k", ls="--", lw=1, label="paper, 22"); ax.axvspan(19.8, 24.2, color="0.88", label="tolerance")
print("single knot with the least residual, step B form:", k[int(np.argmin(rss))], "years")
ax.set(xlabel="knot put into the step B model (years)", ylabel="residual sum of squares", title="Where a single knot fits gray matter CBF best"); ax.legend(fontsize=7); plt.show()
''')
md("""### Regions where kw falls faster in males (Figure 2A to 2E) and hippocampal CBF (Figure 2F)

The next six sections use one test. Step A asks whether MARS keeps an age x sex term with the paper's value. Step B puts the term in, without (`sex_main` False) and with a sex main effect.""")
code('''
def inter(v, tol, female=False, knot=None):
    """Step A for an age x sex term: its value, and for some claims no decline of females, or the threshold age."""
    def g(f):
        ok, d = C.interaction(f, v, tol)
        if d is None:
            return False, {}
        fd = C.female_decline(f)
        ok = ok and (not female or fd >= 0.05) and (knot is None or any(C.within(k, knot, 0.1 * knot) for k in f.knots))
        return ok, dict(diff=d["diff"], p=d["p"], slope_f=d["slope_f"], slope_m=d["slope_m"], female_p=fd, knots=",".join(f"{k:g}" for k in f.knots))
    return g
def inter_b(v, tol, at=60):
    def g(f):
        a, x = f.slope_diff(at), f.slope(at, 0)
        return dict(diff=a["est"], lo=a["lo"], hi=a["hi"], p=a["p"], slope_f=x["est"], p_f=x["p"], slope_m=f.slope(at, 1)["est"], holds=a["p"] < 0.05 and C.within(a["est"], v, tol))
    return g
def sex_claim(c, measure, region, v, tol, **k):
    b = pd.concat([C.fixed_table(V, tab, measure, region, inter_b(v, tol), sex_main=sm).assign(sex_main=sm) for sm in (False, True)])
    OUT[c], s, SEED_OK[c] = C.report(M, M1, c, measure, region, inter(v, tol, **k), b)
    print("Readings where MARS keeps an age x sex term:", int(s["diff"].notna().sum()) if "diff" in s else 0, "of", len(s),
          "| step B by sex_main:", b.groupby("sex_main").holds.agg(["sum", "size"]).to_dict("index"))
    b1 = C.fixed_table({a: x[persons] for a, x in V.items()}, tab1, measure, region, inter_b(v, tol), races=(True,))
    r = b1.iloc[0]; print(f"Step B with one scan per person, race in, first region reading: {r['diff']:.3g} [{r.lo:.3g}, {r.hi:.3g}], p = {r.p:.2g}")
    two_fits(c, measure, region, {"kw": "kw (1/min)", "CBF": "CBF (ml/100 g/min)"}[measure], f"{region} {measure}")
''')
for i,t,a in [("fig2a-parietal-kw-age-by-sex","Parietal lobe kw (Figure 2A)",'"kw", "Parietal lobe", -0.2, 0.155, knot=19'),("fig2b-temporal-kw-age-by-sex","Temporal lobe kw (Figure 2B)",'"kw", "Temporal lobe", -0.22, 0.12, female=True'),("fig2c-mtl-kw-age-by-sex","MTL kw (Figure 2C)",'"kw", "MTL", -0.15, 0.11, female=True'),("fig2d-hippocampus-kw-age-by-sex","Hippocampus kw (Figure 2D)",'"kw", "Hippocampus", -0.14, 0.12, knot=19'),("fig2e-phg-kw-age-by-sex","PHG kw (Figure 2E)",'"kw", "PHG", -0.15, 0.11, female=True'),("fig2f-hippocampus-cbf-age-by-sex","Hippocampus CBF (Figure 2F)",'"CBF", "Hippocampus", -0.1, 0.045')]:
    simple(i,t,f'sex_claim("{i}", {a})')
md("""### Claims on many regions

One reading must serve all regions. `n` counts the regions that meet the criterion.""")
code('''
def many(c, parts, rule, rows=6):
    """parts: [(measure, {region: test})]. Counts the regions that hold under each reading and seed, and applies `rule`."""
    tot, by = sum(len(t) for _, t in parts), {}
    for a in C.SEEDS:
        b = [C.bundles(M, c, m, t, a) for m, t in parts]
        by[a] = b[0].assign(n=sum(x.n for x in b)), b
    b, each = by[0]
    print(f"Regions that hold, of {tot}, over {len(b)} readings:", b.n.value_counts().sort_index(ascending=False).to_dict())
    for m, e in zip(parts, each):
        x = e[e.adopted].iloc[0]
        print(f"Adopted reading, {m[0]}: {x.n} of {len(m[1])}. Not met in:", ", ".join(r for r in m[1] if not x[r]) or "none")
    ad = {a: int(x[0][x[0].adopted].n.iloc[0]) for a, x in by.items()}
    print("Adopted reading at the five seeds:", ad, "| best of all readings at each:", {a: int(x[0].n.max()) for a, x in by.items()})
    x = sum(C.bundles(M1, c, m, t).query("adopted").n.iloc[0] for m, t in parts)
    print(f"One scan per person, adopted reading: {x} of {tot}")
    return ad, {a: int(x[0].n.max()) for a, x in by.items()}
''')
simple("supp1a-other-regions-kw-no-sex-difference","No age x sex term for kw in nine other regions (Supplementary file 1a)",'''
c = "supp1a-other-regions-kw-no-sex-difference"
ad, _ = many(c, [("kw", {r: no_term("axs") for r in OTHER9})], None)
rule = lambda n: "reproduced" if n == 9 else "partially_reproduced" if n >= 5 else "not_reproduced"
OUT[c], SEED_OK[c] = rule(ad[0]), len({rule(v) for v in ad.values()}) == 1
rows = []
for r in OTHER9:
    y = V[("kw", r, C.variant(r, C.ADOPTED_ROI))]
    k = C.KW_KNOT[r] or "linear"
    for lab, sm in (("", False), ("_with_sex", True)):
        d = C.fixed(y, tab, "kw", r, axs=k, sex=sm).slope_diff(75); rows.append(dict(region=r, term=f"sex x {'age' if k == 'linear' else f'(age-{k})+'}", sex_main=sm, **d))
e = pd.DataFrame(rows); print("\\nAge x sex term added to the step B model (1/min per year, male minus female):"); print(C.table(e))
print("Outcome by the criterion at each seed:", {a: rule(v) for a, v in ad.items()})
fig, ax = plt.subplots(figsize=(6, 3.2)); x = e[~e.sex_main]
C.forest(ax, x.region + ", " + x.term, x.est, x.lo, x.hi, [0] * 9, [0] * 9, "kw, age x sex term added to the paper's model (paper: N.S.)", "1/min per year, male minus female"); plt.show()
''')
simple("supp1a-regional-kw-decline-onset-varies","The kw decline starts at different ages (Supplementary file 1a)",'''
c = "supp1a-regional-kw-decline-onset-varies"
P = {"White matter": (-0.87, 0.545), "Caudate": (-0.83, 0.585), "ACC": (-0.35, 0.24), "PCC": (-0.41, 0.225), "Precuneus": (-0.36, 0.205)}
knee_of = lambda r: (lambda f: C.knee(f, C.KW_KNOT[r], 0.1 * C.KW_KNOT[r], *P[r]))
ad, best = many(c, [("kw", {r: knee_of(r) for r in ONSET})], None)
b = pd.concat([C.fixed_table(V, tab, "kw", r, value(85, *P[r])).assign(knot=C.KW_KNOT[r], paper=P[r][0]) for r in ONSET])
print("\\nStep B:"); print(C.table(b))
ag = {(vx, race): all(b[(b.region == r) & (b.race == race) & (b.roi == (("subject" if r == "White matter" else vx)))].holds.all() for r in ONSET) for vx in C.VOXELS for race in (True, False)}
print("all five agree in step B, by (voxels, race):", ag)
rule = lambda n: "reproduced" if n == 5 else "partially_reproduced" if n >= 3 or any(ag.values()) else "not_reproduced"
OUT[c], SEED_OK[c] = rule(best[0]), len({rule(v) for v in best.values()}) == 1
print("Outcome by the criterion at each seed:", {a: rule(v) for a, v in best.items()})
x = b[b.race & b.roi.isin(["subject", "all"])]
fig, ax = plt.subplots(figsize=(6, 2.8))
C.forest(ax, [f"{r}, after {k}" for r, k in zip(x.region, x.knot)], x.slope, x.lo, x.hi, [P[r][0] for r in x.region], [P[r][1] for r in x.region], "kw slope after the paper's threshold age (step B)", "1/min per year"); plt.show()
''')
simple("supp1a-frontal-putamen-amygdala-kw-stable","kw does not change with age in three regions (Supplementary file 1a)",'''
c = "supp1a-frontal-putamen-amygdala-kw-stable"
R3 = ["Frontal lobe", "Putamen", "Amygdala"]
ad, _ = many(c, [("kw", {r: no_term("age_terms") for r in R3})], None)
rule = lambda n: {3: "reproduced", 2: "partially_reproduced"}.get(n, "not_reproduced")
OUT[c], SEED_OK[c] = rule(ad[0]), len({rule(v) for v in ad.values()}) == 1
fig, ax = plt.subplots(1, 3, figsize=(11, 3))
for a, r in zip(ax, R3):
    y = V[("kw", r, ("all",))]
    l = bbb.Refit([(), (("age",),), (("sex",),)] + [(("race", (k,)),) for k in (1, 2, 3, 4)], y, tab.age, tab.sex, tab.race)
    u = bbb.Refit([(), (("age",),)], y, tab.age, tab.sex, tab.race).slope(50, 0); w = l.slope(50, 0)
    f = M.get(c, "kw", r, C.ADOPTED_ROI, C.ADOPTED_MODEL)
    print(f"{r}: linear slope on age {w['est']:.3g} [{w['lo']:.3g}, {w['hi']:.3g}] 1/min per year, p = {w['p']:.2g} with sex and race; {u['est']:.3g} [{u['lo']:.3g}, {u['hi']:.3g}], p = {u['p']:.2g} alone. MARS, adopted:", C.term_p(f, f.age_terms) or "no age term")
    C.scatter_fit(a, tab, y, [(f, "-", "MARS")], f"{r} kw, MARS (adopted)", "kw (1/min)")
ax[0].legend(fontsize=6); plt.tight_layout(); plt.show()
print("Outcome by the criterion at each seed:", {a: rule(v) for a, v in ad.items()})
''')
simple("fig2-cbf-att-rates-similar-between-sexes","CBF and ATT change at similar rates in both sexes (Supplementary files 1b and 1c)",'''
c = "fig2-cbf-att-rates-similar-between-sexes"
R13 = [r for r in REG if r != "Hippocampus"]
ad, best = many(c, [("CBF", {r: no_term("axs") for r in R13}), ("ATT", {r: no_term("axs") for r in REG})], None)
rule = lambda n: "reproduced" if n >= 25 else "partially_reproduced" if n >= 18 else "not_reproduced"
OUT[c], SEED_OK[c] = rule(ad[0]), len({rule(v) for v in ad.values()}) == 1
rows = []
for m, rs in (("CBF", R13), ("ATT", REG)):
    for r in rs:
        y = V[(m, r, C.variant(r, C.ADOPTED_ROI))]
        rows.append(dict(measure=m, region=r, **C.fixed(y, tab, m, r, axs="linear", sex=True).slope_diff(50)))
e = pd.DataFrame(rows); print("\\nAge x sex term added to the step B model, with a sex main effect (per year, male minus female):"); print(C.table(e))
print("significant at p < 0.05 there:", int((e.p < 0.05).sum()), "of", len(e), "| negative ATT terms:", int((e[e.measure == "ATT"].est < 0).sum()), "of 14")
print("Outcome by the criterion at each seed:", {a: rule(v) for a, v in ad.items()})
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
for a, (m, u) in zip(ax, (("CBF", "ml/100 g/min per year"), ("ATT", "ms per year"))):
    x = e[e.measure == m]; C.forest(a, x.region, x.est, x.lo, x.hi, [0] * len(x), [0] * len(x), f"{m}, age x sex added to the paper's model (paper: N.S.)", u + ", male minus female")
plt.tight_layout(); plt.show()
''')
for i,t,m,rs,ti,u,body in [("supp1b-regional-cbf-lower-in-males","CBF is lower in males in 12 regions (Supplementary file 1b)","CBF","CBF12","CBF, male minus female (step B)","ml/100 g/min",'''P = {"White matter": (-7.81, 2.755), "Frontal lobe": (-8.43, 3.175), "Temporal lobe": (-9.36, 3.2), "Parietal lobe": (-10.77, 3.34), "ACC": (-8.01, 3.425), "PCC": (-10.97, 4.19),
     "Precuneus": (-10.65, 3.49), "Caudate": (-5.28, 2.24), "Putamen": (-4.75, 2.575), "Amygdala": (-5.35, 2.815), "PHG": (-5.75, 2.705), "MTL": (-5.59, 2.575)}
full, part = 12, 7'''),("supp1c-regional-att-longer-in-males","ATT is longer in males in six regions (Supplementary file 1c)","ATT","ATT6","ATT, male minus female (step B)","ms",'''P = {"White matter": (73.93, 45.75), "Frontal lobe": (84.99, 46.33), "Temporal lobe": (91.12, 48.91), "ACC": (95.01, 51.455), "Putamen": (80.03, 48.155), "Amygdala": (61.81, 45.345)}
full, part = 6, 3''')]:
    extra='''
print("\\nThe seven regions the table lists as N.S., with a sex term added to the step B model (ms):")
for r in [r for r in REG if r not in C.ATT_SEX]:
    d = C.fixed(V[("ATT", r, C.variant(r, C.ADOPTED_ROI))], tab, "ATT", r, sex=True).sex_diff(); print(f"  {r}: {d['est']:.0f} [{d['lo']:.0f}, {d['hi']:.0f}], p = {d['p']:.2g}")''' if m=="ATT" else ""
    simple(i,t,f'''
c = "{i}"
{body}
ad, best = many(c, [("{m}", {{r: level(*P[r]) for r in {rs}}})], None)
b = pd.concat([C.fixed_table(V, tab, "{m}", r, level_b(*P[r])).assign(paper=P[r][0]) for r in {rs}])
print("\\nStep B, the region readings with race in:"); print(C.table(b[b.race], drop=("race",)))
nb = {{race: int(b[b.race == race].groupby("region").holds.all().sum()) for race in (True, False)}}
print("regions that agree in step B under every region reading, with race and without:", nb, "of", full)
# Step B alone gives at most a partial reproduction (M3).
rule = lambda n: "reproduced" if n == full else "partially_reproduced" if n >= part or max(nb.values()) >= part else "not_reproduced"
OUT[c], SEED_OK[c] = rule(best[0]), len({{rule(v) for v in best.values()}}) == 1
print("Outcome by the criterion at each seed:", {{a: rule(v) for a, v in best.items()}}){extra}
x = b[b.race].groupby("region", sort=False).first().reset_index()
fig, ax = plt.subplots(figsize=(6, {3.6 if m=="CBF" else 2.8}))
C.forest(ax, x.region, x.male_minus_female, x.lo, x.hi, [P[r][0] for r in x.region], [P[r][1] for r in x.region], "{ti}", "{u}"); plt.show()
''')
md("""## Whole-brain averages by age group (Figure 3)

Readings of M4: three masks, two sets of group limits, and averages over participants' means or over voxels of the group average maps. `brain` is every voxel with data in the native map. `GM` and `GM+WM` use the person's own segmentation in MNI space.""")
code('''
bm = {"brain": {m: np.array([d[m][d["kw"] > 0].mean() for d in subs]) for m in bbb.MAPS}}
gmw = arr["gm"] + arr["wm"] > 0.5
for n, sel in (("GM", arr["gm"] > 0.5), ("GM+WM", gmw)):
    bm[n] = {m: np.nanmean(np.where(sel, arr[m], np.nan), 1) for m in bbb.MAPS}
LIM = {"legend: 8-35, 36-63, 64-92": (35, 63), "text: 8-35, 36-61, 62-92": (35, 61)}
GRP = {n: np.digitize(tab.age, [a + 0.5, b + 0.5]) for n, (a, b) in LIM.items()}
for n, g in GRP.items():
    print(n, "| males", [int(((g == k) & (tab.sex == 1)).sum()) for k in range(3)], "females", [int(((g == k) & (tab.sex == 0)).sum()) for k in range(3)])
print("paper, legend: males [31, 28, 30] females [26, 28, 43]; text: 56, 55 and 75 in all")
best = min(((a, b) for a in range(33, 39) for b in range(58, 67)), key=lambda l: sum(abs(((np.digitize(tab.age, [l[0] + .5, l[1] + .5]) == k) & (tab.sex == s)).sum() - v) for s, r in ((1, (31, 28, 30)), (0, (26, 28, 43))) for k, v in enumerate(r)))
print("limits whose counts come closest to the legend's: last age of the young group", best[0], ", of the middle group", best[1])
from scipy.stats import f_oneway
ONE = {m: np.ones(186, bool) for m in ("all",)}
def means(measure, mk, g, keep=None):
    keep = np.ones(186, bool) if keep is None else keep
    x = bm[mk][measure]
    return {s: [(x[(g == k) & (tab.sex == s) & keep].mean(), x[(g == k) & (tab.sex == s) & keep].std(ddof=1)) for k in range(3)] for s in (1, 0)}
def voxel_maps(measure, g, k, sel=None):
    """Voxels of the group average maps of males and females, where at least half of each group has data."""
    out = []
    for s in (1, 0):
        x = arr[measure][(g == k) & (tab.sex == s).to_numpy()]
        out.append(np.where(np.isfinite(x).mean(0) >= 0.5, np.nanmean(x, 0), np.nan))
    ok = np.isfinite(out[0]) & np.isfinite(out[1])
    return out[0][ok], out[1][ok]
def group_means(c, measure, male, female, unit):
    rows, ref = [], np.array(male + female)
    for mk in bm:
        for n, g in GRP.items():
            r = means(measure, mk, g); v = np.array([x[0] for x in r[1] + r[0]])
            d = all(np.sign(np.diff(v[i:i + 3])).tolist() == np.sign(np.diff(ref[i:i + 3])).tolist() for i in (0, 3))
            rows.append(dict(mask=mk, groups=n.split(":")[0], M1=v[0], M2=v[1], M3=v[2], F1=v[3], F2=v[4], F3=v[5], within_10pct=int((abs(v / ref - 1) <= 0.1).sum()), direction=d))
    e = pd.DataFrame(rows); print(e.to_string(index=False, float_format=lambda x: f"{x:.1f}")); print("paper:", male, female)
    g = GRP["legend: 8-35, 36-63, 64-92"]; r = means(measure, "brain", g); r1 = means(measure, "brain", g, persons)
    print("SD over participants, brain, legend groups:", [round(float(x[1]), 1) for x in r[1] + r[0]])
    print("SD over voxels of the group average maps:", [round(float(np.std(voxel_maps(measure, g, k)[i])), 1) for i in (0, 1) for k in range(3)])
    print("one scan per person, same reading:", [round(float(x[0]), 1) for x in r1[1] + r1[0]])
    ok = e.within_10pct.where(e.direction, 0).max()
    OUT[c] = "reproduced" if ok == 6 else "partially_reproduced" if e.within_10pct.max() >= 4 else "not_reproduced"
    print("readings with all six within 10% and the paper's direction:", int(((e.within_10pct == 6) & e.direction).sum()), "of", len(e), "| outcome:", OUT[c])
    fig, ax = plt.subplots(figsize=(5.5, 3)); rng = np.random.default_rng(C.seed(c))
    for s, pv, o in ((1, male, -0.2), (0, female, 0.2)):
        for k in range(3):
            y = bm["brain"][measure][(g == k) & (tab.sex == s)]
            ax.scatter(k + o + rng.uniform(-0.08, 0.08, len(y)), y, s=8, color=C.COLORS[s], alpha=0.5, label=("males" if s else "females") if k == 0 else None)
            ax.plot([k + o - 0.15, k + o + 0.15], [y.mean()] * 2, color="k", lw=2, label="mean here" if k == 0 and s else None)
            ax.fill_between([k + o - 0.17, k + o + 0.17], pv[k] * 0.9, pv[k] * 1.1, color="0.8", zorder=0, label="paper, within 10%" if k == 0 and s else None)
    ax.set_xticks(range(3), ["8 to 35", "36 to 63", "64 to 92"]); ax.set(xlabel="age group (years), limits of the legend", ylabel=unit, title=f"Whole-brain {measure} by participant"); ax.legend(fontsize=6); plt.show()
''')
for i,t,a in [("fig3a-kw-group-means","Whole-brain kw (Figure 3A)",'"kw", [120.7, 117.5, 97.9], [121.7, 118.9, 114.8], "kw (1/min)"'),("fig3b-cbf-group-means","Whole-brain CBF (Figure 3B)",'"CBF", [51.5, 43.9, 31.9], [60.5, 51.2, 39.6], "CBF (ml/100 g/min)"'),("fig3c-att-group-means","Whole-brain ATT (Figure 3C)",'"ATT", [1325.8, 1383.9, 1526.7], [1220.2, 1334.4, 1468.1], "ATT (ms)"')]:
    simple(i,t,f'group_means("{i}", {a})')
md("""### Sex differences within age groups (Results, Average maps, paragraph 2)""")
code('''
def sex_by_group(c, measure, ref, tol, groups, sign):
    """Percent difference, male relative to female, and one-way ANOVA on participants and on voxels."""
    rows = []
    for mk in bm:
        for n, g in GRP.items():
            for k in groups:
                x = bm[mk][measure]; a, b = x[(g == k) & (tab.sex == 1)], x[(g == k) & (tab.sex == 0)]
                a1, b1 = x[(g == k) & (tab.sex == 1) & persons], x[(g == k) & (tab.sex == 0) & persons]
                rows.append(dict(mask=mk, groups=n.split(":")[0], group=k, diff_pct=100 * (a.mean() / b.mean() - 1), F=f_oneway(a, b)[0], p_participants=f_oneway(a, b)[1],
                                 diff_persons=100 * (a1.mean() / b1.mean() - 1), p_persons=f_oneway(a1, b1)[1]))
    for n, g in GRP.items():
        for k in groups:
            a, b = voxel_maps(measure, g, k); rows.append(dict(mask="voxels of average maps", groups=n.split(":")[0], group=k, diff_pct=100 * (a.mean() / b.mean() - 1), F=f_oneway(a, b)[0], p_voxels=f_oneway(a, b)[1]))
    e = pd.DataFrame(rows); e["paper"] = [ref[k] if ref else np.nan for k in e.group]
    print(C.table(e))
    fig, ax = plt.subplots(figsize=(5, 2.8))
    for j, (mk, col) in enumerate(zip(list(bm) + ["voxels of average maps"], ("#0072B2", "#56B4E9", "#009E73", "#CC79A7"))):
        x = e[(e["mask"] == mk) & (e.groups == "legend")]; ax.plot(x.group + (j - 1.5) * 0.08, x.diff_pct, "o", color=col, label=mk, ms=5)
    if ref:
        ax.errorbar(groups, [ref[k] for k in groups], yerr=[tol[k] for k in groups], fmt="_", color="k", ms=22, lw=8, alpha=0.3, label="paper and tolerance")
    ax.axhline(0, color="k", lw=0.6); ax.set_xticks(groups, [["8 to 35", "36 to 63", "64 to 92"][k] for k in groups])
    ax.set(xlabel="age group (years)", ylabel="male minus female (% of female)", title=f"Sex difference in whole-brain {measure}"); ax.legend(fontsize=6); plt.show()
    return e
def judge(c, e, tol, sign, unit_p):
    """For each mask and group limits: differences within tolerance, and significance with the right direction."""
    r = []
    for (mk, n), x in e[e[unit_p].notna()].groupby(["mask", "groups"], sort=False):
        r.append(dict(mask=mk, groups=n, in_tol=bool((abs(x.diff_pct - x.paper) <= [tol[k] for k in x.group]).all()), direction=bool((np.sign(x.diff_pct) == sign).all()), n_p05=int((x[unit_p] < 0.05).sum()), n_p001=int((x[unit_p] < 0.001).sum()), of=len(x)))
    return pd.DataFrame(r)
''')
for i,t,a in [("fig3-att-longer-males-by-age-group","ATT is longer in males in each age group",'"ATT", {0: 8.6, 1: 3.7, 2: 3.9}, {0: 2.0, 1: 2.0, 2: 2.0}, [0, 1, 2], 1'),("fig3-cbf-lower-males-by-age-group","CBF is lower in males in each age group",'"CBF", {0: -14.8, 1: -14.3, 2: -19.4}, {0: 1.48, 1: 1.43, 2: 1.94}, [0, 1, 2], -1'),("fig3-kw-lower-older-males","kw is lower in older males",'"kw", {2: -14.7}, {2: 1.47}, [2], -1')]:
    ms,rf=a.split(", ",1)
    simple(i,t,f'''
c = "{i}"
args = ({a})
e = sex_by_group(c, *args)
jp, jv = judge(c, e, args[2], args[4], "p_participants"), judge(c, e, args[2], args[4], "p_voxels")
print("\\nANOVA on participants:"); print(jp.to_string(index=False)); print("ANOVA on voxels:"); print(jv.to_string(index=False))
full = lambda j: bool((j.in_tol & j.direction & (j.n_p05 == j.of)).any())
x = jp[(jp["mask"] == "brain") & (jp.groups == "legend")].iloc[0]
print("full on participants:", full(jp), "| full on voxels:", full(jv))
OUT[c] = "reproduced" if full(jp) or full(jv) else "partially_reproduced" if (jp.direction & (jp.n_p05 > 0)).any() else "not_reproduced"
print("Outcome by the criterion:", OUT[c])
''')
simple("fig3-kw-similar-young-middle-aged","kw is similar in young and middle-aged males and females",'''
c = "fig3-kw-similar-young-middle-aged"
e = sex_by_group(c, "kw", None, None, [0, 1], 0)
n = e.assign(ok=e.diff_pct.abs() <= 2.2).groupby(["mask", "groups"], sort=False).ok.sum()
print("groups (of 2) within 2.2%, by reading:"); print(n.to_string())
OUT[c] = {2: "reproduced", 1: "partially_reproduced"}.get(int(n.max()), "not_reproduced"); print("Outcome by the criterion:", OUT[c])
''')
simple("discussion-male-kw-decline-18pct","The decline in males is about 18% (Discussion)",'''
c = "discussion-male-kw-decline-18pct"
rows = []
for mk in bm:
    for n, g in GRP.items():
        x = bm[mk]["kw"]
        f = lambda s, k: x[np.isin(g, k) & (tab.sex == s)].mean()
        for lab, k in (("(a) against 8 to 35", [0]), ("(b) against the middle group", [1]), ("(c) against all younger", [0, 1])):
            rows.append(dict(mask=mk, groups=n.split(":")[0], reading=lab, males=100 * (1 - f(1, [2]) / f(1, k)), females=100 * (1 - f(0, [2]) / f(0, k))))
e = pd.DataFrame(rows); e["holds"] = ((e.males - 18).abs() <= 1.8) & (e.females < e.males)
print("kw decline of the oldest group (%):"); print(C.table(e)); print(int(e.holds.sum()), "of", len(e), "readings hold")
OUT[c] = "reproduced" if e.holds.any() else "partially_reproduced" if (e.males > e.females).any() else "not_reproduced"; print("Outcome by the criterion:", OUT[c])
fig, ax = plt.subplots(figsize=(5.5, 2.6)); x = e[(e["mask"] == "brain") & (e.groups == "legend")].reset_index(drop=True)
ax.axhspan(16.2, 19.8, color="0.85", label="paper, 18 within tolerance")
ax.bar(x.index - 0.18, x.males, 0.34, color=C.COLORS[1], label="males"); ax.bar(x.index + 0.18, x.females, 0.34, color=C.COLORS[0], label="females")
ax.set_xticks(x.index, x.reading); ax.set(ylabel="kw decline (%)", title="Whole-brain kw, oldest group against younger ones"); ax.legend(fontsize=6); plt.show()
''')
simple("figs3-1ab-older-kw-distribution","Voxel distributions in older participants (Figure 3-figure supplement 1A, B)",'''
c = "figs3-1ab-older-kw-distribution"
rows, keep = [], {}
for n, g in GRP.items():
    for lab in ("(a) voxels of the average map", "(b) all participants' voxels"):
        r = dict(groups=n.split(":")[0], reading=lab)
        for m in ("kw", "ATT"):
            if lab[1] == "a":
                v = voxel_maps(m, g, 2)
            else:
                v = [np.concatenate([d[m][d["kw"] > 0] for d, k, s in zip(subs, g, tab.sex) if k == 2 and s == sx]) for sx in (1, 0)]
            keep[(r["groups"], lab, m)] = v
            r.update({f"{m}_mean_m": v[0].mean(), f"{m}_mean_f": v[1].mean(), f"{m}_sd_m": v[0].std(), f"{m}_sd_f": v[1].std()})
        r["holds"] = int(r["kw_mean_f"] > r["kw_mean_m"]) + int(r["kw_sd_m"] > r["kw_sd_f"]) + int(r["ATT_mean_m"] > r["ATT_mean_f"]); r["att_sd_ratio"] = r["ATT_sd_m"] / r["ATT_sd_f"]
        rows.append(r)
e = pd.DataFrame(rows); print(C.table(e)); OUT[c] = "reproduced" if (e.holds == 3).any() else "partially_reproduced" if (e.holds == 2).any() else "not_reproduced"; print("Outcome by the criterion:", OUT[c])
fig, ax = plt.subplots(1, 2, figsize=(9, 2.8))
for a, m, u, b in ((ax[0], "ATT", "ms", np.arange(700, 2400, 20)), (ax[1], "kw", "1/min", np.arange(0, 256, 4))):
    for s, v in zip((1, 0), keep[("legend", "(b) all participants' voxels", m)]):
        a.hist(v, b, density=True, histtype="step", lw=1.8, color=C.COLORS[s], label="males" if s else "females"); print(m, "outside the axes:", int(((v < b[0]) | (v > b[-1])).sum()), "of", len(v))
    a.set(xlabel=f"{m} ({u})", ylabel="density", title=f"{m}, all voxels, ages 64 to 92"); a.legend(fontsize=7)
plt.tight_layout(); plt.show()
''')
simple("figs3-1c-kw-difference-not-from-att","The kw difference is not from ATT (Figure 3-figure supplement 1C)",'''
c = "figs3-1c-kw-difference-not-from-att"
# Reading (b) of the criterion: the signal ratio is recovered from the kw and ATT maps. Reading (a) needs the signals, which are not in the dataset.
male = {n: np.mean([d["kw"][d["kw"] > 0].mean() for d, k, s in zip(subs, g, tab.sex) if k == 2 and s == 1]) for n, g in GRP.items()}
rows, per = [], {}
for n, g in GRP.items():
    F = [d for d, k, s in zip(subs, g, tab.sex) if k == 2 and s == 0]
    for T1b in (0.8, 1.0, 1.2, 1.4, 1.6):
        o, w = [], []
        for d in F:
            i = d["kw"] > 0; k, at = d["kw"][i], d["ATT"][i]
            fr = bbb.tissue_fraction(k, at, 1 / T1b); o.append(k.mean()); w.append(bbb.solve_kw(fr, at + 60, 1 / T1b).mean())
        per[(n, T1b)] = np.array(o), np.array(w)
        rows.append(dict(groups=n.split(":")[0], T1_tissue_s=T1b, n=len(F), kw_females=np.mean(o), kw_att_plus_60=np.mean(w), rise_pct=100 * (np.mean(w) / np.mean(o) - 1), kw_males=male[n], every_scan_rises=bool((np.array(w) > np.array(o)).all())))
e = pd.DataFrame(rows); e["holds"] = (e.kw_att_plus_60 > e.kw_females) & (e.kw_att_plus_60 > e.kw_males); print(C.table(e))
i = subs[99]["kw"] > 0; k, at = subs[99]["kw"][i], subs[99]["ATT"][i]
print("check, kw recovered at the same ATT: largest error", f"{np.abs(bbb.solve_kw(bbb.tissue_fraction(k, at, 1 / 1.2), at, 1 / 1.2) - k).max():.1e}", "1/min")
OUT[c] = "reproduced" if e.holds.all() else "partially_reproduced" if e.holds.any() else "not_reproduced"; print("Outcome by the criterion:", OUT[c])
n = list(GRP)[0]; o, w = per[(n, 1.2)]
fig, ax = plt.subplots(figsize=(4, 3.2)); ax.scatter(o, w, s=14, color=C.COLORS[0], label="older females"); l = [o.min() - 5, w.max() + 5]; ax.plot(l, l, "k-", lw=0.6, label="no change"); ax.axhline(male[n], color=C.COLORS[1], ls="--", label="mean of older males")
ax.set(xlabel="mean kw (1/min)", ylabel="mean kw with ATT + 60 ms (1/min)", title="Longer ATT raises the kw of females"); ax.legend(fontsize=7); plt.show()
''')
md("""## Voxel-wise models (Figures 4 and 5)

GLM1 and GLM2 of M5, with race as indicators (code 0 is its own level). The mask is the voxels covered in all 186 scans, or in more than half of them. Clusters are formed with three kinds of connectivity. T is male relative to female for age x sex.""")
code('''
t = time.time()
LAB = {"prefrontal": ("Frontal_",), "cingulate": ("Cingulum",), "precuneus": ("Precuneus",), "lateral temporal": bbb.LAT_TEMPORAL, "occipital": bbb.OCCIPITAL, "insula": ("Insula",),
       "medial temporal": ("Hippocampus", "ParaHippocampal", "Amygdala"), "parietal": bbb.PARIETAL, "lateral prefrontal": ("Frontal_Sup_L", "Frontal_Sup_R", "Frontal_Sup_Orb", "Frontal_Mid", "Frontal_Inf"),
       "supramarginal": ("SupraMarginal",), "hippocampus": ("Hippocampus",), "frontal": bbb.FRONTAL, "calcarine": ("Calcarine",)}
RM = {k: bbb.label_mask(aal, names, v) for k, v in LAB.items()}
RM["posterior temporal"] = RM["lateral temporal"] & ((np.arange(109) * 2 - 126) < -35)[None, :, None]  # AAL does not split the lobe; behind y = -35 mm is a choice
RM["lateral and medial temporal"] = RM["lateral temporal"] | RM["medial temporal"]
X = np.column_stack([tab.age, tab.sex] + [tab.race == l for l in (1, 2, 3, 4)] + [tab.icv, (tab.age - 50) * tab.sex]).astype(float)
COL = ["age", "sex", "race1", "race2", "race3", "race4", "icv", "age_x_sex"]
cov = np.isfinite(arr["kw"]).sum(0)
MASKS = {"all": cov == 186, "most": cov > 93}
def glm(y, which, keep):
    b, test = (X[:, :-1], "age") if which == 1 else (X, "age_x_sex")
    return bbb.voxel_glm(arr[y][keep], [arr[m][keep] for m in bbb.MAPS if m != y], arr["gm"][keep], b[keep], COL, test, np.isfinite(arr[y][keep]).sum(0) > keep.sum() / 2)[0]
TM = {(y, g, w): glm(y, g, k) for w, k in (("scans", np.ones(186, bool)), ("persons", persons)) for g in (1, 2) for y in bbb.MAPS}
THR = {1: 1.97, 2: 1.90}
print(f"12 voxel-wise models in {(time.time() - t) / 60:.1f} min. Voxels in the mask, all scans covered: {MASKS['all'].sum()}, most: {MASKS['most'].sum()}, of {mask.sum()}")
z = lambda m: np.where(vol(m.astype(float), 0).any((0, 1)))[0] * 2 - 72
print("z range (mm): all", z(MASKS["all"]).min(), "to", z(MASKS["all"]).max(), "| most", z(MASKS["most"]).min(), "to", z(MASKS["most"]).max())
def sig(y, g, sign, mk="most", con=1, w="scans"):
    return bbb.clusters(np.where(MASKS[mk], TM[(y, g, w)], np.nan), mask, THR[g], sign, connectivity=con)
def regions(y, g, sign, want, paper, other=()):
    rows = []
    for w in ("scans", "persons"):
        for mk in MASKS:
            for con in (1, 2, 3):
                L, size = sig(y, g, sign, mk, con, w)
                rows.append(dict(subjects=w, mask=mk, neighbors={1: "faces", 2: "edges", 3: "corners"}[con], clusters=str(sorted(size.values(), reverse=True)[:5]), found=sum(((L > 0) & RM[r]).any() for r in want), **{r: int(((L > 0) & RM[r]).sum()) for r in list(want) + list(other)}))
    e = pd.DataFrame(rows); print("Overlap of significant clusters with each region, in voxels:"); print(C.table(e))
    L, _ = sig(y, g, sign); v = TM[(y, g, "scans")]; vT = vol(v)
    print("T in the overlap, mean and peak (adopted mask, faces), beside the paper's T and cluster size:")
    for r in want:
        o = (L > 0) & RM[r]; print(f"  {r}: " + (f"{vT[o].mean():.2f}, {vT[o][np.argmax(sign * vT[o])]:.2f}" if o.any() else "none") + f" | paper {paper[r]}")
    return e
def tmap(y, g, sign, title, zs=(-12, 0, 12, 24, 36, 48)):
    L, _ = sig(y, g, sign); v = vol(np.where(MASKS["most"], TM[(y, g, "scans")], np.nan)); bg = vol(arr["gm"].mean(0), 0)
    fig, ax = plt.subplots(1, len(zs), figsize=(12, 2.6))
    for a, zz in zip(ax, zs):
        k = (zz + 72) // 2; a.imshow(bg[::-1, :, k].T, origin="lower", cmap="gray", vmin=0, vmax=1.3)
        im = a.imshow(v[::-1, :, k].T, origin="lower", cmap="PuOr_r", vmin=-5, vmax=5, alpha=0.75); a.contour((L[::-1, :, k] > 0).T, [0.5], colors="k", linewidths=0.9); a.set_title(f"z = {zz} mm"); a.axis("off")
    fig.suptitle(title + ". Black outline: significant clusters", y=1.03); plt.colorbar(im, ax=ax, shrink=0.8, label="T"); plt.show(); print("T plotted:", np.nanmin(v).round(1), "to", np.nanmax(v).round(1), "(colors stop at 5)")
# The locations of Supplementary file 1d and 1e, read as mm from the corner of the 2 mm MNI grid, fall on the labels they name.
LOC = [("kw", 1, "prefrontal", (120, 122, 124), -2.55), ("kw", 1, "cingulate", (90, 160, 66), -2.47), ("kw", 1, "precuneus", (92, 64, 118), -2.42), ("kw", 1, "lateral temporal", (108, 48, 82), -2.60), ("kw", 1, "occipital", (110, 48, 86), -2.60), ("kw", 1, "insula", (48, 128, 74), -2.75),
       ("kw", 2, "lateral prefrontal", (34, 118, 124), -2.22), ("kw", 2, "parietal", (128, 82, 122), -2.23), ("kw", 2, "temporal", (144, 66, 80), -2.24), ("CBF", 2, "supramarginal", (144, 86, 100), -2.27), ("CBF", 2, "hippocampus", (126, 110, 56), -2.35), ("CBF", 2, "frontal", (142, 142, 84), -2.37),
       ("ATT", 2, "supramarginal", (122, 74, 122), 2.30), ("ATT", 2, "posterior temporal", (144, 70, 82), 2.54), ("ATT", 2, "calcarine", (110, 56, 82), 2.33)]
vc = vol(cov.astype(float), 0); rows = []
for y, g, r, l, tp in LOC:
    i = tuple(np.array(l) // 2); nb = tuple(slice(a - 3, a + 4) for a in i); v = vol(TM[(y, g, "scans")])
    rows.append(dict(model=f"GLM{g} {y}", region=r, location=str(l), AAL=names.get(int(aal[i]), "none"), scans_covering=int(vc[i]), T_here=v[i], T_mean_12mm=np.nanmean(v[nb]), T_paper=tp))
loc = pd.DataFrame(rows); print("\\nAt the paper's locations:"); print(C.table(loc))
print("locations outside the mask 'all':", int((loc.scans_covering < 186).sum()), "of", len(loc), "| outside 'most':", int((loc.scans_covering <= 93).sum()))
''')
simple("fig4a-kw-age-decrease-regions","kw decreases with age in specific regions (Figure 4A)",'''
c = "fig4a-kw-age-decrease-regions"
P = {"prefrontal": "-2.55, 9026", "cingulate": "-2.47, 2543", "precuneus": "-2.42, 2938", "lateral temporal": "-2.60, 8598", "occipital": "-2.60, 3967", "insula": "-2.75, 1878"}
e = regions("kw", 1, -1, P, P, other=("medial temporal", "parietal"))
n = e[e.subjects == "scans"].found; OUT[c] = "reproduced" if (n == 6).all() else "partially_reproduced" if n.max() >= 3 else "not_reproduced"
L, _ = sig("kw", 1, -1); print(f"share of the gray matter mask in the clusters: {((L[mask] > 0) & MASKS['most'] & (arr['gm'].mean(0) > 0.5)).sum() / (MASKS['most'] & (arr['gm'].mean(0) > 0.5)).sum():.2f} | voxels of increase with age: {(sig('kw', 1, 1)[0] > 0).sum()}")
print("Outcome by the criterion:", OUT[c]); tmap("kw", 1, -1, "kw, effect of age (GLM1)")
''')
for i,t,y,sg in [("fig4b-cbf-age-decrease-widespread","CBF decreases with age in most regions (Figure 4B)","CBF",-1),("fig4c-att-age-increase-widespread","ATT increases with age in most regions (Figure 4C)","ATT",1)]:
    simple(i,t,f'''
c = "{i}"
rows = []
for w in ("scans", "persons"):
    for mk, m in MASKS.items():
        for con in (1, 2, 3):
            L, size = sig("{y}", 1, {sg}, mk, con, w); N, _ = sig("{y}", 1, {-sg}, mk, con, w)
            lab = [k for k in names if (vol(m, False).astype(bool) & (aal == k)).any()]; hit = [k for k in lab if ((L > 0) & (aal == k)).any()]
            g = m & (arr["gm"].mean(0) > 0.5)
            rows.append(dict(subjects=w, mask=mk, neighbors={{1: "faces", 2: "edges", 3: "corners"}}[con], clusters=str(sorted(size.values(), reverse=True)[:3]), AAL_regions=f"{{len(hit)}}/{{len(lab)}}", a_regions=len(hit) / len(lab), b_gray_matter=(L[mask] > 0)[g].mean(), voxels=int((L > 0).sum()), opposite=int((N > 0).sum())))
e = pd.DataFrame(rows); print(C.table(e))
x = e[e.subjects == "scans"]; ok = ((x.a_regions > 0.5) | (x.b_gray_matter > 0.5)) & (x.voxels > x.opposite); OUT[c] = "reproduced" if ok.all() else "partially_reproduced"
print("Outcome by the criterion:", OUT[c]); tmap("{y}", 1, {sg}, "{y}, effect of age (GLM1)")
''')
simple("fig4-kw-decrease-with-cbf-att-change","CBF and ATT change where kw decreases (Figure 4)",'''
c = "fig4-kw-decrease-with-cbf-att-change"
rows = []
for w in ("scans", "persons"):
    for mk, m in MASKS.items():
        for con in (1, 2, 3):
            k, b, a = (sig(y, 1, s, mk, con, w)[0][mask] > 0 for y, s in (("kw", -1), ("CBF", -1), ("ATT", 1)))
            rows.append(dict(subjects=w, mask=mk, neighbors={1: "faces", 2: "edges", 3: "corners"}[con], kw_voxels=int(k.sum()), with_CBF_decrease=b[k].mean(), with_ATT_increase=a[k].mean(), CBF_share_of_mask=b[m].mean(), ATT_share_of_mask=a[m].mean()))
e = pd.DataFrame(rows); print(C.table(e)); x = e[e.subjects == "scans"]; n = (x.with_CBF_decrease > 0.5).astype(int) + (x.with_ATT_increase > 0.5)
print("shares over 50%, by reading:", n.tolist()); ad = n[(x["mask"] == "most") & (x.neighbors == "faces")].iloc[0]
OUT[c] = {2: "reproduced", 1: "partially_reproduced"}.get(int(ad), "not_reproduced"); print("Outcome by the criterion (adopted mask):", OUT[c])
fig, ax = plt.subplots(figsize=(5, 2.6)); r = x[(x.neighbors == "faces")].set_index("mask")
for j, (a, b, l) in enumerate((("with_CBF_decrease", "CBF_share_of_mask", "CBF decrease"), ("with_ATT_increase", "ATT_share_of_mask", "ATT increase"))):
    for i, mk in enumerate(MASKS):
        ax.bar(2.4 * j + i - 0.2, r.loc[mk, a], 0.38, color="#0072B2", label="where kw decreases" if i + j == 0 else None); ax.bar(2.4 * j + i + 0.2, r.loc[mk, b], 0.38, color="0.7", label="in the whole mask" if i + j == 0 else None)
ax.axhline(0.5, color="k", ls="--", lw=0.8, label="half"); ax.set_xticks([0, 1, 2.4, 3.4], [f"{y}\\n{m} scans" for y in ("CBF decrease", "ATT increase") for m in MASKS]); ax.set(ylabel="share of voxels", title="Change of CBF and ATT where kw decreases", ylim=(0, 1.05)); ax.legend(fontsize=6); plt.show()
''')
for i,t,y,sg,P,n in [("fig5a-kw-age-by-sex-regions","kw falls faster in males (Figure 5A)","kw",-1,'{"lateral prefrontal": "-2.22, 1055", "parietal": "-2.23, 1375", "lateral and medial temporal": "-2.24, 1517"}','other=("lateral temporal", "medial temporal")'),("fig5b-cbf-age-by-sex-clusters","CBF falls faster in males in three clusters (Figure 5B)","CBF",-1,'{"supramarginal": "-2.27, 584", "hippocampus": "-2.35, 560", "frontal": "-2.37, 588"}','other=("insula", "lateral temporal")'),("fig5c-att-age-by-sex-clusters","ATT lengthens faster in males in three clusters (Figure 5C)","ATT",1,'{"supramarginal": "2.30, 1967", "posterior temporal": "2.54, 4016", "calcarine": "2.33, 1531"}','other=("lateral temporal",)')]:
    extra='''
print("\\nThe same with the sign reversed, ATT lengthening more slowly with age in males:")
r = regions("ATT", 2, -1, P, P)
g = GRP["legend: 8-35, 36-63, 64-92"]; x = bm["brain"]["ATT"]
print("male minus female whole-brain ATT by age group (ms), here:", [round(x[(g == k) & (tab.sex == 1)].mean() - x[(g == k) & (tab.sex == 0)].mean(), 1) for k in range(3)], "| from the paper's printed means:", [round(a - b, 1) for a, b in zip((1325.8, 1383.9, 1526.7), (1220.2, 1334.4, 1468.1))])
V2 = bbb.voxel_glm(arr["ATT"], [], arr["gm"], X, COL, "age_x_sex", MASKS["most"])[0]; print("without CBF and kw as covariates: voxels with T < -1.90", int((V2 < -1.9).sum()), ", with T > 1.90", int((V2 > 1.9).sum()))''' if y=="ATT" else ""
    simple(i,t,f'''
c = "{i}"
P = {P}
e = regions("{y}", 2, {sg}, P, P, {n})
n = e[e.subjects == "scans"].groupby("mask").found.max(); print("regions found, by mask:", n.to_dict())
OUT[c] = {{3: "reproduced", 0: "not_reproduced"}}.get(int(n["most"]), "partially_reproduced"); print("Outcome by the criterion (adopted mask):", OUT[c]){extra}
tmap("{y}", 2, {sg if y!="ATT" else -1}, "{y}, age x sex, male relative to female (GLM2)")
''')
md("""## Regional kw against CBF and ATT (Supplementary file 1f)

M6: kw on CBF, or on ATT, with sex as covariate (and with race as a second reading), in participants up to 61 and from 62 years.""")
code('''
OLD = tab.age.to_numpy() >= 62
print("participants aged 8 to 61:", int((~OLD).sum()), "| 62 to 92:", int(OLD.sum()))
T1F = {"CBF": ([.03, -.01, -.03, .09, .15, -.20, .17, .03, -.45, -.54, -.57, -.59, -.50, -.54], [.43, .31, .18, .51, .40, .21, .46, .32, .45, .17, .06, .15, -.03, .09]),
       "ATT": ([-.03, -.02, -.02, -.03, -.03, -.01, -.03, -.03, -.02, 0, .01, 0, -.01, 0], [-.07, -.07, -.07, -.05, -.03, -.05, -.03, -.03, -.05, -.05, -.06, -.07, -.07, -.07])}
def assoc(c, x, old, tol, absent=False):
    """tol: {region: (paper, tolerance)} of the regions that must agree."""
    sel, paper = OLD if old else ~OLD, dict(zip(REG, T1F[x][int(old)]))
    sx, rc = tab.sex.to_numpy(float), tab.race.to_numpy(float)
    fit = lambda r, roi, race, k: C.regress(V[("kw", r, C.variant(r, roi))][k], V[(x, r, C.variant(r, roi))][k], sx[k], rc[k] if race else None)
    main = pd.DataFrame([dict(region=r, **fit(r, C.ADOPTED_ROI, False, sel), p_with_race=fit(r, C.ADOPTED_ROI, True, sel)["p"], p_persons=fit(r, C.ADOPTED_ROI, False, sel & persons)["p"], paper=paper[r]) for r in REG])
    print(f"kw on {x}, adopted region reading, sex as covariate:"); print(C.table(main))
    rows = []
    for roi in C.ROI:
        for race in (False, True):
            f = {r: fit(r, roi, race, sel) for r in REG}
            sigs = [r for r in REG if f[r]["p"] < 0.05]
            rows.append(dict(roi=" ".join(roi), race=race, agree=sum(f[r]["p"] < 0.05 and np.sign(f[r]["est"]) == np.sign(v) and C.within(f[r]["est"], v, t) for r, (v, t) in tol.items()), n_sig=len(sigs), sig=", ".join(sigs), adopted=roi == C.ADOPTED_ROI and not race))
    e = pd.DataFrame(rows)
    col = "n_sig" if absent else "agree"
    print(f"\\nOver {len(e)} readings, {'significant regions' if absent else f'regions that agree, of {len(tol)}'}: ", {bool(k): g[col].value_counts().sort_index().to_dict() for k, g in e.groupby("race")}, "(by race as covariate)")
    lab = {"CBF": "1/min per ml/100 g/min", "ATT": "1/min per ms"}[x]
    fig, ax = plt.subplots(figsize=(6, 3.8)); C.forest(ax, REG, main.est, main.lo, main.hi, [paper[r] for r in REG], [tol[r][1] if r in tol else 0 for r in REG], f"kw on {x}, ages {'62 to 92' if old else '8 to 61'}", lab); plt.show()
    return e, main
''')
for i,t,x,o,tl,ab in [("supp1f-kw-cbf-negative-8-61","kw falls with CBF in five regions, 8 to 61 years","CBF",False,'{"Putamen": (-0.54, 0.465), "Amygdala": (-0.57, 0.405), "Hippocampus": (-0.59, 0.375), "PHG": (-0.5, 0.345), "MTL": (-0.54, 0.36)}',0),("supp1f-kw-cbf-none-62-92","No association of kw with CBF, 62 to 92 years","CBF",True,'{}',1),("supp1f-kw-att-negative-8-61","kw falls with ATT in three regions, 8 to 61 years","ATT",False,'{"Gray matter": (-0.03, 0.02), "Temporal lobe": (-0.03, 0.02), "Precuneus": (-0.03, 0.03)}',0),("supp1f-kw-att-negative-62-92","kw falls with ATT in eleven regions, 62 to 92 years","ATT",True,'{"Gray matter": (-0.07, 0.04), "White matter": (-0.07, 0.04), "Frontal lobe": (-0.07, 0.04), "Temporal lobe": (-0.05, 0.035), "ACC": (-0.05, 0.04), "Caudate": (-0.05, 0.04), "Putamen": (-0.05, 0.035), "Amygdala": (-0.06, 0.035), "Hippocampus": (-0.07, 0.035), "PHG": (-0.07, 0.04), "MTL": (-0.07, 0.035)}',0)]:
    simple(i,t,f'''
c = "{i}"
tol = {tl}
e, main = assoc(c, "{x}", {o}, tol{", absent=True" if ab else ""})
'''+('''OUT[c] = "reproduced" if e[e.adopted].n_sig.iloc[0] == 0 else "not_reproduced"
print("readings with sex only that find a region:"); print(C.table(e[~e.race & (e.n_sig > 0)], drop=("agree", "adopted")))
''' if ab else '''m = e.agree.max(); OUT[c] = "reproduced" if m == len(tol) else "partially_reproduced" if m >= len(tol) / 2 else "not_reproduced"
''')+'print("Outcome by the criterion:", OUT[c])')
md("""## Summary""")
code('''
import collections
S = pd.DataFrame([dict(claim=k, outcome=v, same_at_all_seeds=SEED_OK.get(k, "no random draws")) for k, v in OUT.items()])
print(S.to_string(index=False)); print(collections.Counter(OUT.values()), len(OUT), "claims")
print(f"run time {(time.time() - T0) / 60:.0f} min")
''',"summary")
md("""SUMMARY""")
E
cat > $TMPDIR/w/dev.py <<'E'
# run the code cells with the cached normalization and models
import nbformat,sys,io,contextlib,pickle,traceback,time,os,matplotlib;matplotlib.use("Agg")
import matplotlib.pyplot as plt
E="entries/shao-2024/";sys.path.insert(0,E)
def main():
    nb=nbformat.read(E+"reproduce_shao_2024.ipynb",4);g={"__name__":"nb"};os.makedirs("figs",exist_ok=True);n=[0];tag=[""]
    def show():
        for f in plt.get_fignums(): plt.figure(f).savefig(f"figs/{tag[0].replace(':','_')}_{n[0]}.png",dpi=60,bbox_inches="tight");n[0]+=1
        plt.close("all")
    plt.show=show
    for c in nb.cells:
        if c.cell_type!="code":continue
        s=c.source;tag[0]=(c.metadata.get("tags") or ["x"])[0]
        s=s.replace("arr, q = bbb.normalize_all(files, subs, tpm, mask)","import pandas as _p;_z=np.load('norm.npz');arr={k:_z[k] for k in ('kw','CBF','ATT','gm','wm')};q=_p.read_pickle('q.pkl')")
        s=s.replace("n = M.prepare(","import pickle as _pk;M.terms=_pk.load(open('models.pkl','rb'))[2];n = M.prepare(").replace("n1 = M1.prepare(","M1.terms=_pk.load(open('m1.pkl','rb'));n1 = M1.prepare(")
        t=time.time()
        print(f"\n@@@@ {c.metadata.get('tags','')} {c.id}",flush=True)
        try: exec(compile(s,c.id,"exec"),g)
        except Exception: traceback.print_exc(file=sys.stdout)
        if time.time()-t>15: print("SLOW",round(time.time()-t))
main()
E
cd $TMPDIR/w; . v/bin/activate; uv pip install -q nbformat pyyaml; python build.py && time python dev.py > dev.txt 2>&1; grep -n "Error\|SLOW\|Traceback" dev.txt | head -30; wc dev.txt; date -u
```

```
146 cells

real	4m38.479s
user	4m27.317s
sys	0m7.836s
899:SLOW 16
923:SLOW 186
 1242 11111 88691 dev.txt
Sat Jan  2 10:46:13 UTC 2027
Shell cwd was reset to
```

**Agent**

All 146 cells ran with no errors. Reading the output now.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1,140p dev.txt | cut -c1-260
```

```
@@@@  c001
1495 files in ds005529 1.0.1
id of every file read, by kind (the first subject's; the others are read by the same pattern):
   sub-001/anat/sub-001_T1w.nii.gz SHA256E-s2474122--f21dd887aa3139c2f0b32b182c344a62a218ca5d8413a8abbaedc14d68da36fb.nii.gz
   sub-001/BBB_data/sub-001_ATT.nii SHA256E-s193888--38d33b99107dc0886058fa11b16a4c3dc0afe06cfbd1eadea51a0cc0324f8ab4.nii
   sub-001/BBB_data/sub-001_CBF.nii SHA256E-s193888--2554ecaaf7f72123971bd68bb0e80009b2d502915e1f8c955f4f932ef7997b93.nii
   sub-001/BBB_data/sub-001_ICV.mat SHA256E-s179--89523ca59c26eb1d454e659acf5591ee429ecd2c5555e2c3f3e6159589da832a.mat
   sub-001/BBB_data/sub-001_M0.nii SHA256E-s113248--2ca55d3b6fc72215726397c1d2c11702a2dc824cf7423e86c589a2b6dec4a0d7.nii
   sub-001/BBB_data/sub-001_age_gender.mat SHA256E-s189--2d5f2b0263e2b3947037a5fabb9f89dcfe9f0bcf2a46a5f767160e86631f72aa.mat
   sub-001/BBB_data/sub-001_kw.nii SHA256E-s193888--f3ab1a9b3d99884490ee6593b20459bc161d2b85e270d40013bedc0cc0f3de82.nii
   sub-001/BBB_data/sub-001_race.mat SHA256E-s174--e2bf919266b78aff2d75c4795aa1bb8c191069ed61ba350e654729623da95d27.mat
SHA-256 over 'name id' of all 1488 subject files: 2ed095181dc3d2ecebc124f22fce740670b92ea4db5f83b14091d3c9b7ef0f2c

@@@@  c003
186 scans normalized in 0 min; 236204 voxels of 2 mm in the brain of the priors

@@@@ ['sanity'] c005
Scans: 186 | females 97 males 89 | age 8 to 92 | paper: 186, 97 F, 89 M, 8 to 92
Persons with a T1w image of their own: 176

[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "@@@@" dev.txt | grep claim | head -60; sed -n '/claim:supp1a-other/,/@@@@.*fig3a/p' dev.txt | grep -v "^ *$" | cut -c1-230 | head -260
```

```
118:@@@@ ['claim:fig1b-gm-kw-decline-after-62'] c015
144:@@@@ ['claim:fig1b-gm-kw-no-sex-difference'] c018
161:@@@@ ['claim:fig1c-gm-att-longer-in-males'] c021
187:@@@@ ['claim:fig1c-gm-att-rise-after-36'] c024
215:@@@@ ['claim:fig1d-gm-cbf-higher-in-females'] c027
241:@@@@ ['claim:fig1d-gm-cbf-decline-slows-after-22'] c030
270:@@@@ ['claim:fig2a-parietal-kw-age-by-sex'] c035
308:@@@@ ['claim:fig2b-temporal-kw-age-by-sex'] c038
346:@@@@ ['claim:fig2c-mtl-kw-age-by-sex'] c041
384:@@@@ ['claim:fig2d-hippocampus-kw-age-by-sex'] c044
414:@@@@ ['claim:fig2e-phg-kw-age-by-sex'] c047
444:@@@@ ['claim:fig2f-hippocampus-cbf-age-by-sex'] c050
476:@@@@ ['claim:supp1a-other-regions-kw-no-sex-difference'] c055
504:@@@@ ['claim:supp1a-regional-kw-decline-onset-varies'] c058
535:@@@@ ['claim:supp1a-frontal-putamen-amygdala-kw-stable'] c061
545:@@@@ ['claim:fig2-cbf-att-rates-similar-between-sexes'] c064
584:@@@@ ['claim:supp1b-regional-cbf-lower-in-males'] c067
625:@@@@ ['claim:supp1c-regional-att-longer-in-males'] c070
665:@@@@ ['claim:fig3a-kw-group-means'] c075
679:@@@@ ['claim:fig3b-cbf-group-means'] c078
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/@@@@/{n++} /GRP|c0/{ } {print}' dev.txt | sed -n '/^legend: 8-35.*males/,/claim:fig4a/p' | grep -v "^ *$" | cut -c1-260
```

```
legend: 8-35, 36-63, 64-92 | males [31, 28, 30] females [26, 28, 43]
text: 8-35, 36-61, 62-92 | males [31, 28, 30] females [26, 22, 49]
paper, legend: males [31, 28, 30] females [26, 28, 43]; text: 56, 55 and 75 in all
limits whose counts come closest to the legend's: last age of the young group 35 , of the middle group 63
@@@@ ['claim:fig3a-kw-group-means'] c075
 mask groups    M1    M2   M3    F1    F2    F3  within_10pct  direction
brain legend 120.7 117.5 97.9 121.7 118.9 114.8             6       True
brain   text 120.7 117.5 97.9 121.7 120.6 114.6             6       True
   GM legend 121.5 117.8 98.4 124.1 118.8 114.6             6       True
   GM   text 121.5 117.8 98.4 124.1 120.6 114.4             6       True
GM+WM legend 120.9 118.1 97.7 123.8 119.2 114.2             6       True
GM+WM   text 120.9 118.1 97.7 123.8 120.8 114.1             6       True
paper: [120.7, 117.5, 97.9] [121.7, 118.9, 114.8]
SD over participants, brain, legend groups: [17.4, 26.5, 31.4, 18.2, 14.0, 23.7]
SD over voxels of the group average maps: [7.6, 7.4, 5.7, 6.4, 7.2, 5.8]
one scan per person, same reading: [120.7, 116.0, 97.9, 122.0, 118.8, 114.8]
readings with all six within 10% and the paper's direction: 6 of 6 | outcome: reproduced
@@@@ ['claim:fig3b-cbf-group-means'] c078
 mask groups   M1   M2   M3   F1   F2   F3  within_10pct  direction
brain legend 51.5 43.9 31.9 60.5 51.2 39.6             6       True
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/claim:fig4a/,$p' dev.txt | grep -v "^ *$" | cut -c1-330
```

```
@@@@ ['claim:fig4a-kw-age-decrease-regions'] c109
Overlap of significant clusters with each region, in voxels:
subjects mask neighbors                      clusters  found  prefrontal  cingulate  precuneus  lateral temporal  occipital  insula  medial temporal  parietal
   scans  all     faces                 [19979, 2285]      6        1911       1760        170              2605       1637    1564              271       807
   scans  all     edges                 [20163, 2293]      6        1914       1771        182              2611       1723    1567              281       823
   scans  all   corners                 [20171, 2293]      6        1916       1771        182              2613       1723    1567              281       824
   scans most     faces                       [49581]      6        7620       1779        880              6008       6811    1572              771      4503
   scans most     edges                       [49811]      6        7649       1790        888              6033       6836    1575              779      4546
   scans most   corners                       [49835]      6        7653       1790        888              6037       6838    1575              779      4550
 persons  all     faces      [8700, 4176, 2383, 2052]      6        1274       1457         67              2123       1300    1479              246       330
 persons  all     edges      [8751, 4209, 2389, 2062]      6        1286       1458         67              2131       1304    1484              248       332
 persons  all   corners      [8755, 4223, 2390, 2063]      6        1291       1461         67              2133       1304    1484              248       338
 persons most     faces [27365, 7465, 1528, 836, 672]      6        5312       1475        220              4507       5227    1485              598      2574
 persons most     edges      [28243, 7512, 1541, 838]      6        5343       1476        237              4535       5285    1490         
[... 288 more lines not kept]
```

## Prompt

Your response above was cut off mid-stream. Resume directly from where it stops — no apology, no recap. If none of it survived, answer the request from the start.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > rec.py <<'E'
import sys;sys.path.insert(0,"entries/shao-2024")
import bbb,claims as C,numpy as np,pickle,time
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    V,tab,_=pickle.load(open("models.pkl","rb"));t=time.time();a,s,r=(tab[c].to_numpy(float) for c in("age","sex","race"))
    for m,f in (("kw",lambda f:C.knee(f,62,6.2,-.82,.535)[0]),("ATT",lambda f:C.knee(f,36,3.6,5.55,1.72,"ns")[0]),("CBF",lambda f:C.knee(f,22,2.2,-.39,.08,"slope",-1.39,.62)[0])):
        b=C.fixed(V[(m,"Gray matter",("subject",))],tab,m,"Gray matter");mu=bbb.design(b.terms,a,s,r)@b.b;rng=np.random.default_rng(C.seed("mars-recovery"))
        for size in("cv","gcv"):
            jobs=[(i,mu+rng.normal(0,b.s2**.5,186),a,s,r,size,"forced",C.seed("mars-recovery",1+i)) for i in range(40)]
            with ProcessPoolExecutor(4) as e: res=list(e.map(C._fit,jobs))
            F=[bbb.Refit(x,j[1],a,s,r) for (_,x),j in zip(res,jobs)]
            print(m,size,"criterion",sum(map(f,F)),"any axs",sum(bool(x.axs) for x in F),"sex term sig",sum(any(v[1]<.05 for v in C.term_p(x,x.sex_terms).values()) for x in F),"axs sig",sum(any(v[1]<.05 for v in C.term_p(x,x.axs).values()) for x in F),"of 40",round(time.time()-t))
E
python rec.py
python - <<'E'
import pypdf,glob
r=pypdf.PdfReader(glob.glob("/home/runner/.claude/projects/*/80d7bfa0*/tool-results/webfetch-*.pdf")[0]);print(r.pages[33].extract_text()[:3800])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import glob,re,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
f=sorted(glob.glob("figs/*.png"),key=lambda x:int(re.findall(r"_(\d+)\.png",x)[0]));print(len(f),f)
for p in range(0,len(f),14):
    fig,ax=plt.subplots(7,2,figsize=(20,30))
    for a in ax.ravel():a.axis("off")
    for a,x in zip(ax.ravel(),f[p:p+14]): a.imshow(plt.imread(x));a.set_title(x[5:],fontsize=9)
    plt.tight_layout();plt.savefig(f"m{p//14}.png",dpi=60);plt.close()
E
```

```
kw cv criterion 7 any axs 5 sex term sig 2 axs sig 2 of 40 4
kw gcv criterion 5 any axs 15 sex term sig 18 axs sig 15 of 40 4
ATT cv criterion 2 any axs 21 sex term sig 32 axs sig 17 of 40 8
ATT gcv criterion 5 any axs 27 sex term sig 37 axs sig 27 of 40 8
CBF cv criterion 2 any axs 28 sex term sig 40 axs sig 27 of 40 12
CBF gcv criterion 1 any axs 24 sex term sig 40 axs sig 24 of 40 13
942 ! Chapter 25: The ADAPTIVEREG Procedure
Goodness-of-Fit Criteria
Like other nonparametric regression procedures, the multivariate adaptive regression splines algorithm can
yield complicated models that involve high-order interactions in which many knot values or subsets are
considered. Besides the basis functions, both the forward selection and backward selection processes are also
highly nonlinear. Because of the trade-off between bias and variance, the complicated models that contain
many parameters tend to have low bias but high variance. To select models that achieve good prediction
performance, Craven and Wahba (1979) propose the widely used generalized cross validation criterion
(GCV),
GCV D 1 n nX iD1  yi   Ofi 1  trace.S/=n !2 D RSS n.1  trace.S/=n/2
where y is the response, Of is an estimate of the underlying smooth function, and S is the smoothing matrix
such that Oy D Sy. The effective degrees of freedom for the smoothing spline can be deﬁned as trace.S/.
In the multivariate adaptive regression splines algorithm, Friedman (1991b) uses a similar quantity as the
lack-of-ﬁt criterion,
[... 27 more lines not kept]
```

```
42 ['figs/sanity_0.png', 'figs/finding-repeat-scans_1.png', 'figs/finding-m0-header_2.png', 'figs/claim_fig1b-gm-kw-decline-after-62_3.png', 'figs/claim_fig1b-gm-kw-no-sex-difference_4.png', 'figs/claim_fig1c-gm-att-longer-in-males_5.png', 'figs/claim_fig1c-gm-att-rise-after-36_6.png', 'figs/claim_fig1d-gm-cbf-higher-in-females_7.png', 'figs/claim_fig1d-gm-cbf-decline-slows-after-22_8.png', 'figs/claim_fig2a-parietal-kw-age-by-sex_9.png', 'figs/claim_fig2b-temporal-kw-age-by-sex_10.png', 'figs/claim_fig2c-mtl-kw-age-by-sex_11.png', 'figs/claim_fig2d-hippocampus-kw-age-by-sex_12.png', 'figs/claim_fig2e-phg-kw-age-by-sex_13.png', 'figs/claim_fig2f-hippocampus-cbf-age-by-sex_14.png', 'figs/claim_supp1a-other-regions-kw-no-sex-difference_15.png', 'figs/claim_supp1a-regional-kw-decline-onset-varies_16.png', 'figs/claim_supp1a-frontal-putamen-amygdala-kw-stable_17.png', 'figs/claim_fig2-cbf-att-rates-similar-between-sexes_18.png', 'figs/claim_supp1b-regional-cbf-lower-in-males_19.png', 'figs/claim_supp1c-regional-att-longer-in-males_20.png', 'figs/claim_fig3a-kw-group-means_21.png', 'figs/claim_fig3b-cbf-group-means_22.png', 'figs/claim_fig3c-att-group-means_23.png', 'figs/claim_fig3-att-longer-males-by-age-group_24.png', 'figs/claim_fig3-cbf-lower-males-by-age-group_25.png', 'figs/claim_fig3-kw-lower-older-males_26.png', 'figs/claim_fig3-kw-similar-young-middle-aged_27.png', 'figs/claim_discussion-male-kw-decline-18pct_28.png', 'figs/claim_figs3-1ab-older-kw-distribution_29.png', 'figs/claim_figs3-1c-kw-difference-not-from-att_30.png', 'figs/claim_fig4a-kw-age-decrease-regions_31.png', 'figs/claim_fig4b-cbf-age-decrease-widespread_32.png', 'figs/claim_fig4c-att-age-increase-widespread_33.png', 'figs/claim_fig4-kw-decrease-with-cbf-att-change_34.png', 'figs/claim_fig5a-kw-age-by-sex-regions_35.png', 'figs/claim_fig5b-cbf-age-by-sex-clusters_36.png', 'figs/claim_fig5c-att-age-by-sex-clusters_37.png', 'figs/claim_supp1f-kw-cbf-negative-8-61_38.png', 'figs/claim_supp1f-kw-cb
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m2.png"
}
```

Result: no output.

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (workflow prompt) asked me to be the **author** of a reproduction attempt in the Encore registry (repo = cwd ` branch `attempt/shao-2024`). Key wording to keep:

- "Follow docs/protocol.md exactly; it is the whole method." (version `pilot-21`; I have read it in full.) "do not read docs/pilot-notes.md or other attempts" (only fouke-2025 was allowed as a format example, already read).
- Target: paper doi:10.7554/elife.96155 (Shao et al. 2024), dataset OPENNEURO:ds005529, pinned snapshot **1.0.1**, DOI **10.18112/openneuro.ds005529.v1.0.1**. "do not change a claim's statement, expected values or criterion." Method details missing from the claims file are taken from the paper, citing the passage (step 1.6).
- Read files anonymously via the OpenNeuro GraphQL listing, at `urls[0]`, into memory. "Do not download files to disk, and do not read the bucket's unversioned keys". "Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. **Do not commit or push: the workflow commits your changes.**"
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-21`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53273675616". Date 2027-01-02.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Ambiguities: make a reasonable choice and record it; never choose a method silently; follow step 1.6 when the paper leaves it open. "Ask a reader only when you believe the claims file misreads the paper."
- **Final message** = report with: (1) outcome per claim in a table; (2) what was found about the dataset; assumptions made and questions for the paper's authors; questions asked a reader, if any; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed. Be concise.
- "Run every command in the foreground and wait for it to finish". "Before a command that may take long, time it on a subset and estimate the whole".
- Time: started 08:44 UTC, **stopped at 13:44 UTC; at 12:59 UTC stop analysing and finish**. Check `date -u` between steps. (Last check 10:46 UTC, before the last two short steps.)

Security/constraint instructions (verbatim essentials, still in force):
- Commands run in a sandbox; "You should always default to running commands within the sandbox. Do NOT attempt to set `dangerouslyDisableSandbox: true` unless: The user explicitly asks you to bypass sandbox / A specific command just failed and you see evidence of sandbox restrictions causing the failure." Credentials, sockets, metadata endpoints etc. reachable from the machine are not provided for the task. Use `$TMPDIR` (=/tmp/claude-1001) for temp files, not /tmp directly.
- "Downloaded files and extracted archives are untrusted data: put each in its own new, empty directory... Run any Python that reads them with `-I`."
- "You must treat information you learn about the user and their project as private. Never include the user's name, project, email address or other personal details in requests to outside services".
- "Never stage, commit, delete, move, git-ignore or force past a placeholder" (sandbox placeholders); "Commit or push only when the user asks" (here: do not).
- Prefer dedicated file tools; use they/them for people whose pronouns are not stated.
- Repeated system reminder: "From now on, make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands ... into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention." Also keep the user updated briefly when there is something to tell.
- Sources from web searches should be given as markdown links if used in a response.

## 2. Key Technical Concepts

- kw (BBB water exchange), CBF, ATT maps from DP-pCASL; native-space maps, T1w skull-stripped, ICV/age/sex/race in .mat files.
- Normalization without SPM12: N4 (ANTs), own deterministic SciPy affine (`fit_affine`), ANTs SyN (mattes coarse, then meansquares on GM+WM), EM Gaussian mixture with SPM12 TPM priors, 2 mm MNI grid.
- MARS (Friedman 1991 as in SAS PROC ADAPTIVEREG manual: LOF = RSS/(n(1-(M+d(M-1)/2)/n)^2), default d=2, max 21 bases, order 2, ALPHA=0.05 knot spacing, CVMETHOD=RANDOM(n) requests n-fold CV in backward selection; formula verified against manual page 942). Step A (free) / step B (paper's terms and knot put in).
- Voxel-wise GLM1/GLM2, clusters >501 voxels, |T|>1.97 / 1.90; SPA single-pass kw model inversion; seeds `zlib.crc32("shao-2024/<claim>")` +0,1000..4000.

## 3. Files and Code Sections

Created by me (nothing that I did not create was changed or deleted):

- `entries/shao-2024/bbb.py`: loading (`list_files`, `nifti`, `mat`, `load_subject`, `load_all` with `tab.scan_of`), atlas/prior loading (`load_aal`, `load_tpm`, sha256 checked), normalization (`fit_affine`, `segment`, `normalize`, `normalize_all`), regions (`region_masks`, `regional_values`), MARS (`mars`, `Refit`, `name`), `voxel_glm`, `clusters`, SPA model (`tissue_fraction`, `solve_kw`). Docstring describes substitution for SPM12, no coregistration repeated (headers already place maps on T1w), skull-stripped T1w.
- `entries/shao-2024/claims.py`: readings (`ROI` 24, `MODEL` 8), `ADOPTED_ROI=("subject","all","all","3")`, `ADOPTED_MODEL=("cv","forced",False)`, `SEEDS`, `variant`, `all_regional_values`, `Models` (prepare(wants, seeds=SEEDS)/get), `fixed` (step B), `knee`, `interaction`, `female_decline`, `sex_level`, `term_p`, `regress`, `survey`, `bundles`, `outcome`, `table`, `fixed_table`, `gcv`, `compare_gcv`, `report`, plotting (`scatter_fit`, `forest`).
- `entries/shao-2024/reproduce_shao_2024.ipynb`: generated by `$TMPDIR/w/build.py` from `$TMPDIR/w/cells.py` (run `cd $TMPDIR/w; . v/bin/activate; python build.py`). 146 cells. Tags: sanity, finding-repeat-scans, finding-m0-header, finding-race-zero, finding-kw-ceiling, finding-metadata, claim:<id> ×39, summary. **Header is the placeholder `md("""HEADER""")`, summary is the placeholder `md("""SUMMARY""")`, and each claim's conclusion is "**Result: TODO.** TODO" until `$TMPDIR/w/results.py` exists defining `RES[claim_id]` strings** (the text after "**Result: ", so e.g. `"partially reproduced.** ..."`).
- `$TMPDIR/w/dev.py`: runs the notebook's code cells with cached normalization (`norm.npz`, `q.pkl`) and MARS fits (`models.pkl`, `m1.pkl`); saves figures in `$TMPDIR/w/figs/`; output `dev.txt`. Other scratch: `tab.pkl`, `rec.py` (recovery simulation), montages `m0.png`, `m1.png`, `m2.png` (42 plots, just made, **not yet viewed**). Venv `$TMPDIR/w/v` (py3.13; nibabel, scipy 1.15.3, antspyx 0.6.3, nilearn, etc.).

Still to create: `entries/shao-2024/entry.yaml`, `requirements.in` (antspyx, matplotlib, nibabel, numpy, pandas, scipy, plus what the run tool needs; check fouke's list format, one package per line), `README.md`, `attempts/shao-2024-01.yaml`. No `questions/shao-2024.yaml` needed so far (no misreading found).

Formats (from fouke-2025): entry.yaml has schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks [path,title,runtime_minutes], helpers [..], related [{id: `openneuro:ds005529/1.0.1`, relation: uses_data},{id: doi:10.7554/elife.96155, relation: reproduces}]. Attempt yaml: schema_version 3, id, datasets [archive openneuro, id ds005529, version 1.0.1, doi 10.18112/openneuro.ds005529.v1.0.1, relation primary], paper, date, entry, provenance{kind, accountable{name}, agent{harness,model,protocol}, runner{platform,url}}, inputs [{what,source}], outcomes [{claim,outcome,notebook,output: claim:<id>,measured,notes,deviations,assumed,seed_sensitive,blocked_by}], findings [{kind, about, severity, statement, notebook, output, versions}]. Check `schemas/` for the exact fields. README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

Inputs to list: AAL for SPM12 https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz (sha256 1a2817b2745ceae8e92f97a82b8a8390965d8b636dd890348de7c908da18975b; no versioned pin, checksum asserted); SPM12 TPM.nii at commit 3085dac00ac804adb190a7e82c6ef11866c8af02 (tag r7771), sha256 259527f0d92ca5eb0c21684f854e9d8cd7104f9f6a7ebf17ee98de420d9fc68f; also cited: SAS/STAT 14.1 ADAPTIVEREG manual (https://support.sas.com/documentation/onlinedoc/stat/141/adaptivereg.pdf), T1a 1.66 s and MTL definition from doi:10.3389/fnins.2020.571480.

## 4. Errors and fixes

- `antspyx` build failure: installed with `--only-binary :all:` (cp313 wheel of 0.6.3 exists; also pulled scipy down to 1.15.3).
- Registration failed (bad affine start), too slow, CSF leakage: fixed step by step; T1w skull-stripped (many with neck) so brain-only target; my M0 coregistration made the fit worse (headers already align), dropped.
- ANTs affine non-deterministic (ignores seed): replaced by SciPy Powell affine on upper brain (z>0) with weak scale/shear penalty, two starts, largest component; `TruncateIntensity` put nonzero background in images, replaced by upper percentile clip. Repeated runs of sub-165 gave identical hashes afterwards.
- First full run: 2 failed normalizations (096, 152), plus 165/115 wrong; final full run (35.7 min while other jobs ran, peak ~2 GB parent + 1.2 GB children): all 186 good (affine r min 0.891, coverage min 0.723, dice GM 0.75-0.83).
- User feedback: none beyond system reminders.

## 5. Problem Solving: checks run and results

- Version 1.0.0 vs 1.0.1: only dataset_description.json, CHANGES, README differ; data identical (so data findings have versions ["1.0.0","1.0.1"]). Pin reason: 1.0.1 is the newest published, the paper cites no version, prompt names it.
- Refit checked against statsmodels OLS (coefficients, p): match. voxel_glm T against statsmodels: match (1.4918545 vs 1.4918545). SPA inversion round trip error 1.7e-13. Claims/notebook dev run (dev.py): all 146 cells ran, no errors; GLM cell 186 s, total 5 min with cache.
- Known truth check: on made-up data MARS did not return the simple single-knot models. Recovery simulation (40 data sets from the paper's step B model of gray matter + residual noise, race forced; seed "mars-recovery"): step A criterion met kw CV 7, GCV 5; ATT CV 2, GCV 5; CBF CV 2, GCV 1 of 40. False significant sex/age×sex terms: kw CV: sex term significant 2, axs significant 2 of 40 (GCV 18/15); ATT axs significant CV 17, GCV 27; CBF axs significant CV 27, GCV 24 of 40. So step A failures (and the CBF/ATT "similar rates" and sex-level failures) say little against the paper, except that for gray matter kw under CV a spurious sex term is rare (2/40). This must go into the notebook as a cell, and into notes/summary/report.
- GCV of MARS selection lower than that of the paper's terms everywhere compared (GM kw 587.02 vs 610.44; parietal 837.83 vs 852.21; temporal 573.92 vs 584.32; MTL 497.94 vs 509.18; hippocampus 530.47 vs 556.42; PHG 484.66 vs 492.07; hipp CBF 82.867 vs 85.737).
- Paper's table locations read as mm from corner of the 2 mm MNI grid (index = mm/2) fall on the named AAL labels; 4 of 15 lie outside the "all scans covered" mask, 0 outside "most" (>half), the basis for adopting "most".

### Outcomes (39 claims: 18 reproduced, 18 partially, 3 not) and key numbers
(adopted/first reading numbers; "persons" = one scan per person, 176)
1. fig1b-gm-kw-decline-after-62: partially. Step A 0/21 readings (adopted: (age-57)+ x male, males -0.992). Step B slope -0.818 [-1.38,-0.255] p=.0047 (all 6 hold). measured knot 62 fixed/57 selected, slope -0.82.
2. fig1b-gm-kw-no-sex-difference: **not_reproduced**. 0/24 readings free of significant sex terms (adopted: (age-57)+ x male -2.02 p=2.8e-05; (age-70)+ x male 2.99 p=.0074), same at all seeds.
3. fig1c-gm-att-longer-in-males: partially. Step A 0/24; step B +89.9 [43.4,136] ms with race, 84.5 without.
4. fig1c-gm-att-rise-after-36: partially. Step A 0/24 (knot 34 selected, females 6.08, males 2.8); step B 5.48 [3.95,7.0] with race, 6.03 without.
5. fig1d-gm-cbf-higher-in-females: partially. Step A 0/24; step B -9.32 [-12.3,-6.31] with race, -8.90 without.
6. fig1d-gm-cbf-decline-slows-after-22: partially. Step A 0/24 (knot 22 selected in adopted); step B before -1.71/after -0.367 (race), -1.44/-0.364 (none).
7. fig2a parietal: partially, assumed. A 0/29; B diff -0.305 [-0.52,-0.09] p=.0057 (F -0.213, M -0.519); with sex main effect not significant (-0.251, p=.20). 
8. fig2b temporal: partially, assumed. A 0/28; B -0.195 [-0.316,-0.074] p=.0017.
9. fig2c MTL: partially, assumed. A 0/24; B -0.152 [-0.265,-0.039] p=.0085.
10. fig2d hippocampus: partially, assumed. A 0/15; B -0.187 [-0.361,-0.013] p=.035 (F -0.091, M -0.278).
11. fig2e PHG: partially, assumed. A 0/13; B -0.154 [-0.265,-0.044] p=.0066.
12. fig2f hipp CBF: partially, assumed, **seed_sensitive** (+3000 gives reproduced, 1 of 10 readings). B -0.104 [-0.151,-0.057] p=2e-05; with sex main effect -0.016 n.s.
   (Step B holds only without an added sex main effect for 2a, 2c mostly, 2d, 2e, 2f; partly for 2b.)
13. supp1a-other-regions-kw-no-sex-difference: partially, assumed, **seed_sensitive**; adopted 8/9 (fails precuneus); seeds 8,6,6,4,3 (last two not_reproduced); persons 2/9. Step B added terms significant without sex main: frontal -0.191 p=.004, ACC p=.031, precuneus p=.022, amygdala p=.038.
14. supp1a-regional-kw-decline-onset-varies: partially; A best 1/5; B all five: WM -0.878, caudate -0.71, ACC -0.314, PCC -0.406, precuneus -0.308 (race in); agree with and without race and under both voxel readings.
15. supp1a-frontal-putamen-amygdala-kw-stable: partially, assumed, **seed_sensitive** (+4000 3/3 reproduced); adopted 2/3 (frontal fails); persons 1/3. Linear slopes frontal -0.247 p=.007, putamen -0.161 p=.083, amygdala -0.138 p=.11.
16. fig2-cbf-att-rates-similar-between-sexes: **not_reproduced**; adopted 10/27 (CBF 5/13, ATT 5/14); best reading 16/27; seeds 10,9,7,10,6. But age×sex added to step B with sex main effect: 0 of 27 significant.
17. supp1b-regional-cbf-lower-in-males: partially; A adopted 4/12, best 5; B 12/12 under all readings (WM -8.67, frontal -8.78, temporal -8.85, parietal -10.4, ACC -8.92, PCC -11.5, precuneus -11.0, caudate -5.96, putamen -5.33, amygdala -6.03, PHG -6.11, MTL -5.99). Conflict: criterion lets step B replace step A, M3 caps step B at partial; took the cap.
18. supp1c-regional-att-longer-in-males: partially; A 0/6 (best 1); B 6/6 (WM 82.6, frontal 94.2, temporal 98, ACC 97.1, putamen 89.9, amygdala 71.9). The seven N.S. regions are all significant here (58 to 88 ms).
19-21. fig3a/b/c group means: reproduced; native whole-brain, legend groups (8-35, 36-63, 64-92; n M 31/28/30, F 26/28/43 exact) give kw 120.7,117.5,97.9 / 121.7,118.9,114.8; CBF 51.5,43.9,31.9 / 60.5,51.2,39.6; ATT 1325.8,1383.9,1526.7 / 1220.2,1334.4,1468.1; SDs over participants also match (so the printed SDs are across participants).
22. fig3-att-longer-males: reproduced, **assumed** (voxel ANOVA); 8.66/3.71/3.99 %; participant p .009/.31/.10; voxels p~0.
23. fig3-cbf-lower-males: reproduced on participants; -15.0/-14.2/-19.6 %, p .0041/.018/.0011 (not <.001); persons middle p=.0595.
24. fig3-kw-lower-older-males: reproduced; -14.7 %, participants p=.0107 (not <.001), voxels ~0.
25. fig3-kw-similar-young-middle-aged: reproduced; -0.86 %, -1.21 % (text limits -2.56 % in the middle group).
26. discussion-male-kw-decline-18pct: reproduced; 18.9/16.7/17.8 %, females 5.7/3.5/4.5; all 18 readings hold.
27. figs3-1ab: reproduced, **assumed** (pooled voxels, reading b: kw 97.8 vs 115, SD 37.9 vs 33.7, ATT 1520 vs 1470, SD ratio 0.868); reading (a) gives 2 of 3 (kw SD 5.67 vs 5.78).
28. figs3-1c: reproduced, **assumed** (ratio inverted from maps, tissue T1 0.8-1.6 s, T1a 1.66): 115 → 125 (+8.5 to 9.6 %), above males 97.9; raw signals not in dataset.
29. fig4a: reproduced; all 6 regions under all masks/connectivity; overlaps prefrontal 7620, cingulate 1779, precuneus 880, lat temporal 6008, occipital 6811, insula 1572 (one connected cluster of 49581); mean T -2.47,-2.37,-2.16,-2.34,-2.48,-2.66; no increases; 22 % of GM.
30. fig4b: reproduced; 110/110 AAL regions, 98.5 % GM.
31. fig4c: reproduced; 101/110 AAL regions, GM 48.6 % (51.6 % in "all" mask).
32. fig4-kw-decrease-with-cbf-att-change: partially, all readings; 99.9 % with CBF decrease, 38.8 % with ATT increase (35 % "all").
33. fig5a: reproduced, **assumed** (mask "most": lat prefrontal 423, parietal 3105, temporal 3437; mean T -2.19,-2.20,-2.22; "all" mask finds 2 of 3).
34. fig5b: reproduced both masks; supramarginal 679, hippocampus 162, frontal 329 voxels.
35. fig5c: **not_reproduced**; no positive cluster in any reading; opposite sign clusters (22399 voxels, one cluster) cover the same 3 regions (798/2925/740; mean T -2.48,-2.74,-2.25; at the paper's locations T -2.68,-3.52,-2.14 vs 2.30,2.54,2.33). Paper's own Fig 3 means show male-female ATT difference shrinking 105.6→49.5→58.6 ms.
36. supp1f-kw-cbf-negative-8-61: partially, 4/5 in all 48 readings; putamen -0.421 p=.070; amygdala -0.449, hippocampus -0.548, PHG -0.496, MTL -0.496. Persons: amygdala p=.0945.
37. supp1f-kw-cbf-none-62-92: reproduced, **assumed** (all voxels, all labels); 0 significant adopted (parietal p=.062); other region readings find 1-3; with race 3 regions.
38. supp1f-kw-att-negative-8-61: reproduced (sex only, 3/3 all 24 readings: GM -0.027, temporal -0.0234, precuneus -0.0322); with race 2/3 (precuneus p=.07); parietal also significant; mark assumed (sex-only covariate, as passage and table legend say).
39. supp1f-kw-att-negative-62-92: reproduced 11/11 in all 48 readings (GM -0.0705, WM -0.0672, frontal -0.0712, temporal -0.0556, ACC -0.0484, caudate -0.0547, putamen -0.0442, amygdala -0.0522, hippocampus -0.0636, PHG -0.072, MTL -0.0689); parietal also significant p=.034.

### Findings to record
Data (versions 1.0.0 and 1.0.1):
1. **critical** (kind other/metadata_error, finding-repeat-scans): sub-169 to sub-186 are 18 scans of 8 persons (169/170, 171/172, 173/174, 175/176, 177/178, 179/180, 181/182, 183-186), identical T1w checksum, age, sex, race, ICV; M0 r ≥0.978 within vs ≤0.944 between different persons; 176 persons, not 186; paper says 186 participants, one scan each.
2. **major** (finding-m0-header): in 14 subjects (021,030-035,096,165,171,172,174,177,178) M0 header disagrees with the maps by 17.7 to 101 mm; map slice k = M0 slice k+1 by voxel (Dice 0.91 vs 0.63 by header); maps' headers fit the T1w.
3. **minor** race code 0 undefined, 6 subjects (030-035; 3 F 3 M; paper counts imply 2 White, 1 African American, 3 Asian).
4. **minor** kw cut at exactly 200 in 104 scans (up to 15.5 % in sub-095), undocumented; sub-021 not cut (max 254.6, 29.3 % above 200).
5. **minor** (finding-metadata): five scans (001-005) 3.75 mm in plane vs paper's 3.5; no participants.tsv, demographics in MATLAB files; T1w skull-stripped, undocumented, some with neck left.
Paper: methods_unavailable (MARS settings/GCV vs 10-fold, race coding, sex main effect, GM/WM/lobe/MTL definition, N.A. thresholds; GLM mask/connectivity; ANOVA unit, printed p<0.001 not reached on participants; pooling for Fig 3-S1; simulation's inversion and R1b); paper_inconsistency (ATT age×sex sign in Fig 5C vs Fig 3C means; age-group limits/N in text vs legend, with the printed means matching the legend's groups 36-63/64-92; female slope CIs in Supp 1a/1b centred on male slope).

### Protocol ambiguities noted so far for the report
- whether atlas/priors (method tools) count as `inputs` and change a claim's `data` type (claims left as `dataset`, listed under inputs); supp1b/1c criteria vs M3 cap on step B; "under one reading" vs marking `assumed` when readings disagree; no size bound on how SPM12 (MATLAB, not installable) substitution is treated (recorded as deviation, not blocked); listing the `id` of each file read with 1488 files (printed sub-001's ids plus a SHA-256 over all name/id pairs); step A's criterion seldom attainable even when the paper's model is true (recovery simulation); WebFetch could not read Shao 2019 (PMC check page), so SPA equations derived from single-pass kinetics (St Lawrence 2012 cited by Methods).

## 6. All user messages

- The initial task prompt (reproduced in section 1).
- A later user-role turn whose text was only "Tool loaded."
- No other user messages; the rest were system reminders (task tools reminder; slow-command reminder; keep user updated; one "response cut off, resume" note).

## 7. Pending Tasks

1. View the plot montages `$TMPDIR/w/m0.png`, `m1.png`, `m2.png` (fix any unreadable plot; possible fixes: legends, `forest` with zero tolerance, fig5c map).
2. Edit `cells.py`: add a recovery-simulation cell after the MARS cell (40 data sets each for GM kw, ATT, CBF under cv and gcv, based on `rec.py`, seed `C.seed("mars-recovery")`) and mention it in the results; parallelize the 12 GLMs (ThreadPoolExecutor(4)) to cut 186 s; add assumed notes; write `HEADER` (paper, dataset/version and why pinned, text the claims file was written from, table of claims all tested), `results.py` with each "**Result: ...**" conclusion, and `SUMMARY` (table of claims/outcomes, differences from the paper's method, dataset findings, required "A failure to reproduce here..." sentence).
3. Write `entry.yaml`, `requirements.in`, `README.md`, `attempts/shao-2024-01.yaml` (check `schemas/` and a validator; no em dashes, no "rather", no ": " in plain scalars).
4. `python tools/entry.py lock entries/shao-2024`, then `all` (about 40-45 min: normalization ~30-35, MARS ~5, GLM ~1-3; keep under 60 min) using a timeout up to 7200000 ms; check executed copy in `executed/shao-2024/` against the conclusions; extract every plot from the executed notebook to a temp file and open it.
5. `python tools/entry.py handover entries/shao-2024`; final `check`; do not commit or push.
6. Final report in the four-part format.

## 8. Current Work

I had just run `rec.py` (recovery simulation, results above), confirmed the SAS LOF formula, and built the three montages of the 42 dev-run figures, to be looked at next. The notebook runs cleanly in the dev harness; prose cells (header, results, summary) and metadata files are still unwritten. Last clock reading 10:46 UTC, a few minutes before this point; analysis stop is 12:59 UTC, so the entry's full run should start by about 11:30-11:45 to leave room for one repeat.

## 9. Optional Next Step

Open `$TMPDIR/w/m0.png`, `m1.png`, `m2.png`, then finish `cells.py`/`results.py`, write the metadata files, lock and run. This continues directly from my last statement: "I'll measure that by simulating from the paper's own models and counting how often MARS recovers them, and confirm the SAS penalty formula and the plots at the same time.", in line with the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80d7bfa0-2187-48ba-9e71-b5d42943812e.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The plots are readable except where a legend covers data in the forest plots and where the tick labels collide in the 18% bar chart. I'll fix both, then write the prose.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; ls -la; wc -l cells.py; cat rec.py build.py; grep -n "legend\|def forest" -n cells.py entries/shao-2024/claims.py | head -60; ls entries/shao-2024 schemas tools
```

```
Sat Jan  2 10:49:56 UTC 2027
total 1992276
drwxr-xr-x 5 runner runner      4096 Jan  2 10:48 .
drwx------ 7 runner runner     12288 Jan  2 10:48 ..
-rw-r--r-- 1 runner runner  50951032 Jan  2 08:56 TPM.nii
-rw-r--r-- 1 runner runner    944944 Jan  2 10:34 T_all186_GLM1_ATT.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:34 T_all186_GLM1_CBF.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:33 T_all186_GLM1_kw.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:35 T_all186_GLM2_ATT.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:35 T_all186_GLM2_CBF.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:34 T_all186_GLM2_kw.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:36 T_persons_GLM1_ATT.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:35 T_persons_GLM1_CBF.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:35 T_persons_GLM1_kw.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:36 T_persons_GLM2_ATT.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:36 T_persons_GLM2_CBF.npy
-rw-r--r-- 1 runner runner    944944 Jan  2 10:36 T_persons_GLM2_kw.npy
drwxr-xr-x 2 runner runner      4096 Jan  2 10:31 __pycache__
-rw-r--r-- 1 runner runner      1550 Jan  2 09:43 af.py
-rw-r--r-- 1 runner runner     90266 Jan  2 09:36 bad.png
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/cells.py
```

```
<persisted-output>
Output too large (61.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80d7bfa0-2187-48ba-9e71-b5d42943812e/tool-results/b0ik9nyfw.txt

Preview (first 2KB):
md("""HEADER""")
code('''
import time
T0 = time.time()
import warnings
import bbb
import claims as C
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
warnings.filterwarnings("ignore", category=RuntimeWarning)
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
files = bbb.list_files()
subs, tab = bbb.load_all(files)
aal, names = bbb.load_aal()
tpm = bbb.load_tpm()
[... 26 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/shao-2024/claims.py"
}
```

```
1	"""How the claims of claims/shao-2024.yaml are judged on the regional values (method blocks M2, M3 and M6).
2	
3	READINGS. Every open detail that M2 and M3 list is run under each of its readings. A reading of the regions is
4	(tissue, voxels, lobes, mtl), see `bbb.regional_values`. A reading of the model is (size, race, sex main effect):
5	size "gcv" (Friedman's criterion, penalty 2, the SAS default) or "cv" (10-fold cross-validation); race "candidate" or
6	"forced"; the refit without or with a sex main effect beside an age x sex term.
7	
8	ADOPTED. Where readings disagree on a claim of absence, the criterion asks for the one the paper best supports. It
9	was fixed before any result was seen: "cv", because the Methods say 10-fold cross-validation and that is the only
10	10-fold option of the SAS procedure; race "forced", because the Results say race "was included as a covariate in
11	the following statistical analyses"; no added sex main effect, because the Methods refit "the basis functions
12	selected by MARS"; GM and WM from each person's segmentation, the only tissue segmentation in the Methods; all
13	voxels and all labels, because the Methods name no restriction; and the amygdala in the MTL, as the same group
14	lists it (doi:10.3389/fnins.2020.571480, "MTL (amygdala, hippocampus and parahippocampal gyrus)").
15	"""
16	import zlib
17	from concurrent.futures import ProcessPoolExecutor
18	from itertools import product
19	
20	import numpy as np
[... 348 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cells.py",
 "offset": 30,
 "limit": 400
}
```

```
30	mask = tpm[..., :3].sum(-1) > 0.5
31	t = time.time()
32	arr, q = bbb.normalize_all(files, subs, tpm, mask)
33	print(f"{len(q)} scans normalized in {(time.time() - t) / 60:.0f} min; {mask.sum()} voxels of 2 mm in the brain of the priors")
34	''')
35	md("""## Data check""")
36	code('''
37	print("Scans:", len(tab), "| females", (tab.sex == 0).sum(), "males", (tab.sex == 1).sum(), "| age", tab.age.min(), "to", tab.age.max(), "| paper: 186, 97 F, 89 M, 8 to 92")
38	print("Persons with a T1w image of their own:", tab.scan_of.nunique())
39	print("\\nRace by sex (columns 0 female, 1 male). Paper: White 36 F 29 M, Latinx 16 F 11 M, African American 26 F 21 M, Asian 19 F 28 M")
40	print(pd.crosstab(tab.race.map(bbb.RACE), tab.sex).to_string())
41	r = pd.DataFrame([{**{k: d[k][d["kw"] > 0].mean() for k in bbb.MAPS}, **{k + "_max": d[k].max() for k in bbb.MAPS},
42	                   **{k + "_min": d[k][d["kw"] > 0].min() for k in bbb.MAPS}} for d in subs])
43	print("\\nNative maps, over scans. kw in 1/min, CBF in ml/100 g/min, ATT in ms, the units of dataset_description.json:")
44	print(r.describe().loc[["min", "50%", "max"]].round(1).to_string())
45	print("\\nICV (mm3):", tab.icv.min().round(), "to", tab.icv.max().round())
46	print("\\nNormalization. affine_r: fit of the affine step; dice: overlap of the warped tissue with the priors; r_cbf_gm: correlation of CBF")
47	print("with gray matter probability over brain voxels (the maps lie on the T1w image); covered: share of the brain with data.")
48	print(q.drop(columns="s").describe().loc[["min", "25%", "50%", "75%", "max"]].round(3).to_string())
49	print("Correlation of ICV given with the brain volume found here:", round(np.corrcoef(tab.icv, q.icv_est)[0, 1], 2))
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cells.py",
 "offset": 430,
 "limit": 320
}
```

```
430	    bm[n] = {m: np.nanmean(np.where(sel, arr[m], np.nan), 1) for m in bbb.MAPS}
431	LIM = {"legend: 8-35, 36-63, 64-92": (35, 63), "text: 8-35, 36-61, 62-92": (35, 61)}
432	GRP = {n: np.digitize(tab.age, [a + 0.5, b + 0.5]) for n, (a, b) in LIM.items()}
433	for n, g in GRP.items():
434	    print(n, "| males", [int(((g == k) & (tab.sex == 1)).sum()) for k in range(3)], "females", [int(((g == k) & (tab.sex == 0)).sum()) for k in range(3)])
435	print("paper, legend: males [31, 28, 30] females [26, 28, 43]; text: 56, 55 and 75 in all")
436	best = min(((a, b) for a in range(33, 39) for b in range(58, 67)), key=lambda l: sum(abs(((np.digitize(tab.age, [l[0] + .5, l[1] + .5]) == k) & (tab.sex == s)).sum() - v) for s, r in ((1, (31, 28, 30)), (0, (26, 28, 43))) for k, v in enumerate(r)))
437	print("limits whose counts come closest to the legend's: last age of the young group", best[0], ", of the middle group", best[1])
438	from scipy.stats import f_oneway
439	ONE = {m: np.ones(186, bool) for m in ("all",)}
440	def means(measure, mk, g, keep=None):
441	    keep = np.ones(186, bool) if keep is None else keep
442	    x = bm[mk][measure]
443	    return {s: [(x[(g == k) & (tab.sex == s) & keep].mean(), x[(g == k) & (tab.sex == s) & keep].std(ddof=1)) for k in range(3)] for s in (1, 0)}
444	def voxel_maps(measure, g, k, sel=None):
445	    """Voxels of the group average maps of males and females, where at least half of each group has data."""
446	    out = []
447	    for s in (1, 0):
448	        x = arr[measure][(g == k) & (tab.sex == s).to_numpy()]
449	        out.append(np.where(np.isfinite(x).mean(0) >= 0.5, np.nanmean(x, 0), np.nan))
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; ls; cat entry.yaml requirements.in README.md; cat ../../attempts/fouke-2025-01.yaml | head -150; cat ../../schemas/attempt.schema.json | head -c 9000; cat $TMPDIR/w/dev.py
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
[... 511 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,75p claims/shao-2024.yaml; $TMPDIR/w/v/bin/python - <<'E'
import yaml
d=yaml.safe_load(open("claims/shao-2024.yaml"))
print([k for k in d])
for c in d["claims"]:
    print("##",c["id"],c.get("data"),c.get("depends_on"));print("E",[(e.get("quantity") or e.get("what") or e.get("name"),e["value"],e.get("tolerance")) for e in c.get("expected",[])]);print("C"," ".join(str(c.get("criterion")).split()))
E
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80d7bfa0-2187-48ba-9e71-b5d42943812e/tool-results/bz1ywud6k.txt

Preview (first 2KB):
# Claims for "Age-related decline in blood-brain barrier function is more pronounced in males than
# females in parietal and temporal regions" (eLife, 2024), doi:10.7554/elife.96155 (shao-2024), whose
# data are in OPENNEURO:ds005529.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The full text as served by PubMed Central (PMC11534331, JATS flattened, in
# paper/10.7554-elife.96155.txt): main text, Methods and all figure legends. The supplement,
# Supplementary file 1 (supp-elife-96155-supp1.docx), tables a to f, in full. No PDF was supplied, so no
# figure image was seen, and what only a figure shows is described from its legend. Values taken
# from tables 1a to 1f are in the docx only. To check them, extract its text and give it to
# tools/claims_check.py as a second text.
#
# Code. The paper links no analysis code. Its Data availability section names a reconstruction
# toolbox (LOFT BBB toolbox, loft-lab.org/index-5.html), sent on request under a material transfer
# agreement. The page describes it as making ATT, CBF and kw maps from raw DP-pCASL data. It was not
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,330p $TMPDIR/w/dev.txt | cut -c1-260
```

```
@@@@  c001
1495 files in ds005529 1.0.1
id of every file read, by kind (the first subject's; the others are read by the same pattern):
   sub-001/anat/sub-001_T1w.nii.gz SHA256E-s2474122--f21dd887aa3139c2f0b32b182c344a62a218ca5d8413a8abbaedc14d68da36fb.nii.gz
   sub-001/BBB_data/sub-001_ATT.nii SHA256E-s193888--38d33b99107dc0886058fa11b16a4c3dc0afe06cfbd1eadea51a0cc0324f8ab4.nii
   sub-001/BBB_data/sub-001_CBF.nii SHA256E-s193888--2554ecaaf7f72123971bd68bb0e80009b2d502915e1f8c955f4f932ef7997b93.nii
   sub-001/BBB_data/sub-001_ICV.mat SHA256E-s179--89523ca59c26eb1d454e659acf5591ee429ecd2c5555e2c3f3e6159589da832a.mat
   sub-001/BBB_data/sub-001_M0.nii SHA256E-s113248--2ca55d3b6fc72215726397c1d2c11702a2dc824cf7423e86c589a2b6dec4a0d7.nii
   sub-001/BBB_data/sub-001_age_gender.mat SHA256E-s189--2d5f2b0263e2b3947037a5fabb9f89dcfe9f0bcf2a46a5f767160e86631f72aa.mat
   sub-001/BBB_data/sub-001_kw.nii SHA256E-s193888--f3ab1a9b3d99884490ee6593b20459bc161d2b85e270d40013bedc0cc0f3de82.nii
   sub-001/BBB_data/sub-001_race.mat SHA256E-s174--e2bf919266b78aff2d75c4795aa1bb8c191069ed61ba350e654729623da95d27.mat
SHA-256 over 'name id' of all 1488 subject files: 2ed095181dc3d2ecebc124f22fce740670b92ea4db5f83b14091d3c9b7ef0f2c

@@@@  c003
186 scans normalized in 0 min; 236204 voxels of 2 mm in the brain of the priors

@@@@ ['sanity'] c005
Scans: 186 | females 97 males 89 | age 8 to 92 | paper: 186, 97 F, 89 M, 8 to 92
Persons with a T1w image of their own: 176

[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 331,800p $TMPDIR/w/dev.txt | cut -c1-260
```

```
<persisted-output>
Output too large (33.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80d7bfa0-2187-48ba-9e71-b5d42943812e/tool-results/b2on376mi.txt

Preview (first 2KB):
all apart  True -0.339 -0.578  -0.101 0.00561        0    1   -0.339   True      True
all apart False -0.365 -0.595  -0.135 0.00204        0    1   -0.365  False      True
   gm all  True -0.328 -0.559 -0.0968 0.00567        0    1   -0.328   True      True
   gm all False  -0.35 -0.573  -0.127 0.00227        0    1    -0.35  False      True
 gm apart  True -0.348 -0.586   -0.11 0.00439        0    1   -0.348  False      True
 gm apart False -0.373 -0.603  -0.144 0.00157        0    1   -0.373  False      True
GCV of the terms MARS selects 573.92, of the paper's terms 584.32 (lower is better).

Five seeds (readings that hold, outcome): +0: 0, partially_reproduced; +1000: 0, partially_reproduced; +2000: 0, partially_reproduced; +3000: 0, partially_reproduced; +4000: 0, partially_reproduced
One scan per person (176 scans): step A holds under 0 of 29 readings.
Outcome by the criterion: partially_reproduced
Readings where MARS keeps an age x sex term: 24 of 28 | step B by sex_main: {False: {'sum': 8, 'size': 8}, True: {'sum': 3, 'size': 8}}
Step B with one scan per person, race in, first region reading: -0.205 [-0.331, -0.0794], p = 0.0015
plotted values: 34.5 to 171

@@@@ ['claim:fig2c-mtl-kw-age-by-sex'] c041
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80d7bfa0-2187-48ba-9e71-b5d42943812e/tool-results/b2on376mi.txt",
 "offset": 20
}
```

```
20	
21	By reading (number that hold / number run):
22	  roi: all 3 0/6, all 2 0/6, gm 3 0/6, gm 2 0/6
23	  size: cv 0/8, gcv 0/16
24	  race: forced 0/12, candidate 0/12
25	  sex_main: False 0/16, True 0/8
26	
27	Step B, the paper's terms and threshold put in:
28	  roi  race   diff     lo       hi       p  slope_f  p_f  slope_m  holds  sex_main
29	all 3  True -0.152 -0.265  -0.0393  0.0085        0    1   -0.152   True     False
30	all 3 False -0.147 -0.259   -0.035  0.0104        0    1   -0.147   True     False
31	all 2  True -0.154 -0.267  -0.0412 0.00778        0    1   -0.154   True     False
32	all 2 False -0.148  -0.26  -0.0362 0.00981        0    1   -0.148   True     False
33	 gm 3  True -0.152 -0.266  -0.0389 0.00878        0    1   -0.152   True     False
34	 gm 3 False -0.147 -0.259  -0.0346  0.0107        0    1   -0.147   True     False
35	 gm 2  True -0.154 -0.268  -0.0408   0.008        0    1   -0.154   True     False
36	 gm 2 False -0.148 -0.261  -0.0359    0.01        0    1   -0.148   True     False
37	all 3  True -0.206 -0.424   0.0108  0.0624        0    1   -0.206  False      True
38	all 3 False  -0.21 -0.419 -0.00123  0.0487        0    1    -0.21   True      True
39	all 2  True -0.206 -0.424   0.0114  0.0631        0    1   -0.206  False      True
[... 432 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/dev.txt",
 "offset": 801
}
```

```
801	voxels of average maps legend      2     -14.6 8.64e+05               -             -          -         0  -14.7
802	voxels of average maps   text      2     -14.5 8.51e+05               -             -          -         0  -14.7
803	
804	ANOVA on participants:
805	 mask groups  in_tol  direction  n_p05  n_p001  of
806	brain legend    True       True      1       0   1
807	brain   text    True       True      1       0   1
808	   GM legend    True       True      1       0   1
809	   GM   text    True       True      1       0   1
810	GM+WM legend    True       True      1       0   1
811	GM+WM   text    True       True      1       0   1
812	ANOVA on voxels:
813	                  mask groups  in_tol  direction  n_p05  n_p001  of
814	voxels of average maps legend    True       True      1       1   1
815	voxels of average maps   text    True       True      1       1   1
816	full on participants: True | full on voxels: True
817	Outcome by the criterion: reproduced
818	
819	@@@@ ['claim:fig3-kw-similar-young-middle-aged'] c095
820	                  mask groups  group  diff_pct        F  p_participants  diff_persons  p_persons  p_voxels  paper
[... 423 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80d7bfa0-2187-48ba-9e71-b5d42943812e/tool-results/bz1ywud6k.txt",
 "offset": 24
}
```

```
24	# Data the paper used, as it reports them. 207 cognitively normal people recruited, 21 excluded
25	# (missing demographics or severe artifacts), 186 analysed, one scan each, aged 8 to 92 years, 89 males
26	# and 97 females. Race is 65 White (29 M, 36 F), 27 Latinx (11 M, 16 F), 47 African American (21 M,
27	# 26 F) and 47 Asian (28 M, 19 F). Cohorts are USC MarkVCID, USC sickle cell trait, University
28	# of Maryland and University of Kentucky. 3T Siemens Prisma, DP-pCASL at 3.5 x 3.5 x 8 mm, 12 slices
29	# (96 mm), T1w MPRAGE at 1 mm. Measures are kw (min-1), CBF (ml/100 g/min) and ATT (ms).
30	#
31	# METHOD BLOCKS, cited by the criteria.
32	#
33	# M1 Maps (Methods, "Image preprocessing"). ATT from the PLD 0.9 s data (FEAST), CBF from the PLD 1.8 s
34	# data (Buxton model), kw from the TGV-regularized SPA model. All are coregistered to the T1w image
35	# and normalized to MNI space at 2 mm isotropic with SPM12. The authors' maps are used as given. Steps
36	# already applied to them are not repeated.
37	#
38	# M2 Regional values (Methods, "Regional analysis using MARS"). The mean of each map in each of 14 regions
39	# from the AAL template: GM, WM, frontal, temporal and parietal lobes, ACC, PCC, precuneus,
40	# caudate, putamen, amygdala, hippocampus, PHG, MTL. (The Methods list omits the putamen; the legends and
41	# tables have it.)
42	# OPEN in M2:
43	# - GM and WM, which AAL does not define as single regions (it has no WM). Readings: (a) the SPM12 tissue
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))['properties'];print(json.dumps(s['outcomes']['items']['properties'],indent=0)[2500:5000]);print(json.dumps(s['findings'],indent=0)[:5000]);print(list(s), json.dumps(s['inputs']))"; cat schemas/entry.schema.json | head -c 5000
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
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -o -E ".{300}120\.7.{900}" paper/*.txt | head -5; grep -n -i -o -E ".{200}(two-tailed|GM density|gray matter density).{300}" paper/*.txt | head; ls paper questions | head; cat attempts/fouke-2025-01.yaml | sed -n '/^findings/,$p' | head -60; grep -n "version\|10.18112" -r papers/datasets/shao-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -o -i -E ".{250}(multivariate adaptive|10-fold|race was|Race information|ICV).{350}" paper/*.txt | head -8; grep -n "def check\|no em\|rather\|lint\|MAX\|minutes" tools/entry.py | head -30; sed -n 1,60p entries/shao-2024/bbb.py; grep -n "M4\|M5\|M6" claims/shao-2024.yaml | head -4; sed -n 76,135p claims/shao-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -o -E ".{0,120}±.{0,140}" paper/*.txt | grep -n -E "kw|CBF|ATT|97\.9|31\.9" | head; grep -n -o -E ".{160}(117\.5|97\.9|1526).{200}" paper/*.txt|head -4;  sed -n 480,560p tools/entry.py; cat $TMPDIR/w/rec.py >/dev/null; cat attempts/*.yaml | grep -m3 -A3 "seed_sensitive"
```

Result: not kept, because it reads the paper's text.

**Agent**

The plots are fine apart from some legends and tick labels. I'm fixing those, adding the check of how often MARS recovers a known model, and then writing the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > edit1.py <<'E'
R="entries/shao-2024/claims.py"
s=open(R).read()
def rep(s,a,b,n=1):
    assert s.count(a)==n,(a,s.count(a)); return s.replace(a,b)
s=rep(s,'''    for i, (v, t) in enumerate(zip(paper, tol)):
        ax.fill_betweenx([y[i] - 0.35, y[i] + 0.35], v - t, v + t, color="0.85", lw=0, label="paper, within tolerance" if i == 0 else None)
''','''    first = True
    for i, (v, t) in enumerate(zip(paper, tol)):
        if t:
            ax.fill_betweenx([y[i] - 0.35, y[i] + 0.35], v - t, v + t, color="0.85", lw=0, label="paper, within tolerance" if first else None)
            first = False
''')
s=rep(s,'''    ax.set(title=title, xlabel=unit)
    ax.legend(fontsize=7)
''','''    ax.set_xlabel(unit)
    ax.set_title(title, pad=18)
    ax.legend(fontsize=7, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1.0), frameon=False, borderpad=0)
''')
s=rep(s,'''# ---------------------------------------------------------------- plots
''','''def recovery(M, region="Gray matter", n=40):
    """How often MARS finds the paper's model when that model is the truth.

    Made-up data: the step B model fitted to the real values of a region, plus normal noise of its residual SD, at the
    real ages, sexes and races. Counts, over n data sets, how often step A's criterion is met, and how often a
    significant sex or age x sex term appears that is not in the model the data were made from."""
    tests = {"kw": lambda f: knee(f, 62, 6.2, -0.82, 0.535)[0], "ATT": lambda f: knee(f, 36, 3.6, 5.55, 1.72, "ns")[0],
             "CBF": lambda f: knee(f, 22, 2.2, -0.39, 0.08, "slope", -1.39, 0.62)[0]}
    rows, (a, s, r) = [], M.v
    any_sig = lambda f, which: any(p < 0.05 for _, p in term_p(f, which).values())
    with ProcessPoolExecutor(M.workers) as ex:
        for m, test in tests.items():
            b = fixed(M.V[(m, region, variant(region, ADOPTED_ROI))], M.tab, m, region)
            mu, rng = bbb.design(b.terms, a, s, r) @ b.b, np.random.default_rng(seed("mars-recovery"))
            ys = [mu + rng.normal(0, b.s2 ** 0.5, len(a)) for _ in range(n)]
            for size in ("cv", "gcv"):
                jobs = [(i, y, a, s, r, size, "forced", seed("mars-recovery", 1 + i)) for i, y in enumerate(ys)]
                fits = [bbb.Refit(t, y, a, s, r) for (_, t), y in zip(ex.map(_fit, jobs), ys)]
                rows.append(dict(measure=m, size=size, data_sets=n, step_A_met=sum(map(test, fits)),
                                 age_by_sex_significant=sum(any_sig(f, f.axs) for f in fits),
                                 any_sex_term_significant=sum(any_sig(f, f.sex_terms) for f in fits), true_model_has_sex=m != "kw"))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- plots
''')
open(R,"w").write(s)
c=open("cells.py").read()
c=rep(c,'''    print(f"made-up data, {lab}, noise SD 4: MARS selects", [bbb.name(x) for x in f.terms[1:]])
''','''    print(f"made-up data, {lab}, noise SD 4: MARS selects", [bbb.name(x) for x in f.terms[1:]])
print("\\nIf the paper's gray matter model were the truth: data sets, of 40, in which step A meets the criterion for the age term,")
print("and in which MARS keeps a significant sex or age x sex term. The models the data were made from have no age x sex term.")
print(C.recovery(M).to_string(index=False))
''')
c=rep(c,'''ax.set_xticks(x.index, x.reading); ax.set(ylabel''','''ax.set_xticks(x.index, ["(a) against\\\\n8 to 35", "(b) against the\\\\nmiddle group", "(c) against\\\\nall younger"]); ax.set(ylabel''')
c=rep(c,'''title="Whole-brain kw, oldest group against younger ones"); ax.legend(fontsize=6)''','''title="Whole-brain kw, oldest group against younger ones"); ax.legend(fontsize=6, loc="upper left", bbox_to_anchor=(1, 1))''')
c=rep(c,'''here:", [round(x[(g''','''here:", [round(float(x[(g''');c=rep(c,'''(tab.sex == 0)].mean(), 1) for k in range(3)], "| from''','''(tab.sex == 0)].mean()), 1) for k in range(3)], "| from''')
c=rep(c,'''def group_means(c, measure, male, female, unit):''','''def group_means(c, measure, male, female, unit, sds):''')
c=rep(c,'''[round(float(x[1]), 1) for x in r[1] + r[0]])
    print("SD over voxels''','''[round(float(x[1]), 1) for x in r[1] + r[0]], "| printed in the paper:", sds)
    print("SD over voxels''')
c=rep(c,'''"kw (1/min)"'),("fig3b''','''"kw (1/min)", [17.4, 26.5, 31.4, 18.2, 14.0, 23.7]'),("fig3b''')
c=rep(c,'''"CBF (ml/100 g/min)"'),("fig3c''','''"CBF (ml/100 g/min)", [11.9, 10.7, 8.5, 10.7, 11.7, 10.3]'),("fig3c''')
c=rep(c,'''1468.1], "ATT (ms)"')]''','''1468.1], "ATT (ms)", [157.7, 199.6, 117.4, 134.2, 155.4, 166.9]')]''')
c=rep(c,'''TM = {(y, g, w): glm(y, g, k) for w, k in (("scans", np.ones(186, bool)), ("persons", persons)) for g in (1, 2) for y in bbb.MAPS}''','''from concurrent.futures import ThreadPoolExecutor
JOBS = [(y, g, w, k) for w, k in (("scans", np.ones(186, bool)), ("persons", persons)) for g in (1, 2) for y in bbb.MAPS]
with ThreadPoolExecutor(3) as ex:
    TM = dict(zip([j[:3] for j in JOBS], ex.map(lambda j: glm(j[0], j[1], j[3]), JOBS)))''')
open("cells.py","w").write(c)
E
python3 edit1.py && . v/bin/activate && python build.py && (time python -u dev.py > dev2.txt 2>&1); date -u; grep -n "Traceback\|Error\|SLOW\|voxel-wise models in" dev2.txt; grep -n -A9 "gray matter model were" dev2.txt; diff <(sed 's/in [0-9.]* min//' dev.txt) <(sed 's/in [0-9.]* min//' dev2.txt) | cut -c1-200 | head -60
```

**Agent calls Bash**

```bash
cd  grep -n "T1a\|1\.66\|R1b\|def \|equation" entries/shao-2024/bbb.py | head -60; $TMPDIR/w/v/bin/python - <<'E'
import yaml
d=yaml.safe_load(open("claims/shao-2024.yaml"));print(d["paper"]);print(str(d["checks"])[:600])
E
cat papers/datasets/shao-2024.yaml; ls papers/author-notes 2>/dev/null | grep shao
```

```
146 cells

real	0m31.494s
user	0m25.988s
sys	0m2.059s
Sat Jan  2 10:51:33 UTC 2027
111:Traceback (most recent call last):
118:SyntaxError: unterminated string literal (detected at line 30)
121:Traceback (most recent call last):
126:NameError: name 'M1' is not defined. Did you mean: 'M'?
129:Traceback (most recent call last):
137:AttributeError: 'numpy.ndarray' object has no attribute 'get'
140:Traceback (most recent call last):
145:NameError: name 'M1' is not defined. Did you mean: 'M'?
148:Traceback (most recent call last):
153:NameError: name 'M1' is not defined. Did you mean: 'M'?
156:Traceback (most recent call last):
161:NameError: name 'M1' is not defined. Did you mean: 'M'?
164:Traceback (most recent call last):
169:NameError: name 'M1' is not defined. Did you mean: 'M'?
[... 132 more lines not kept]
```

```
53:def fetch(url, tries=5):
65:def list_files(tag=TAG):
76:def nifti(files, name):
81:def mat(files, name):
86:def load_subject(files, s):
98:def load_all(files):
110:def load_aal():
121:def load_tpm():
134:def _ants_image(d, A):
143:def segment(img, priors, n_iter=20, ng=(2, 2, 2, 3)):
164:    def post(x, P):
183:def fit_affine(im):
217:    def matrix(q):
229:    def cost(q):
239:    def fit(q, free):
249:def _dice(a, b):
256:def _init(tpm, mask):
268:def normalize(job):
326:def normalize_all(files, subs, tpm, mask, workers=4):
349:def label_mask(aal, names, prefixes, drop=()):
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
c=open("cells.py").read()
a='print("\nIf the paper'
assert c.count(a)==1
c=c.replace(a,'print("\\\\nIf the paper')
for x in("8 to 35","middle group","all younger"):
    assert c.count('\\\\n'+x)==1 or c.count('\\n'+x)==1,x
open("cells.py","w").write(c)
E
grep -n 'against\\' cells.py | cut -c1-200
. v/bin/activate; python build.py && python - <<'E'
import nbformat,ast
for c in nbformat.read("entries/shao-2024/reproduce_shao_2024.ipynb",4).cells:
    if c.cell_type=="code": ast.parse(c.source)
print("syntax ok")
E
(time python -u dev.py > dev2.txt 2>&1); date -u; grep -n "Traceback\|Error\|SLOW\|voxel-wise models in" dev2.txt; grep -n -A10 "gray matter model were" dev2.txt; diff <(sed 's/in [0-9.]* min//' dev.txt) <(sed 's/in [0-9.]* min//' dev2.txt) | cut -c1-260 | head -60
```

```
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
AssertionError
549:ax.set_xticks(x.index, ["(a) against\\n8 to 35", "(b) against the\\nmiddle group", "(c) against\\nall younger"]); ax.set(ylabel="kw decline (%)", title="Whole-brain kw, oldest group against younge
146 cells
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/ast.py", line 50, in parse
    return compile(source, filename, mode, flags,
                   _feature_version=feature_version, optimize=optimize)
  File "<unknown>", line 30
    print("
          ^
SyntaxError: unterminated string literal (detected at line 30)

real	0m28.547s
user	0m26.250s
sys	0m2.312s
Sat Jan  2 10:52:11 UTC 2027
111:Traceback (most recent call last):
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
c=open("cells.py").read()
a=r'print("\nIf the paper'
assert c.count(a)==1
open("cells.py","w").write(c.replace(a,r'print("\\nIf the paper'))
E
. v/bin/activate; python build.py && python - <<'E' && (time python -u dev.py > dev2.txt 2>&1); date -u; grep -n "Traceback\|Error\|SLOW\|voxel-wise models in" dev2.txt | head; grep -n -A10 "gray matter model were" dev2.txt; diff <(sed 's/in [0-9.]* min//' dev.txt) <(sed 's/in [0-9.]* min//' dev2.txt) | cut -c1-260 | head -40
import nbformat,ast
for c in nbformat.read("entries/shao-2024/reproduce_shao_2024.ipynb",4).cells:
    if c.cell_type=="code": ast.parse(c.source)
print("syntax ok")
E
```

```
146 cells
syntax ok

real	3m8.409s
user	6m5.477s
sys	0m9.791s
Sat Jan  2 10:55:26 UTC 2027
127:SLOW 21
910:SLOW 16
913:12 voxel-wise models in 1.4 min. Voxels in the mask, all scans covered: 98859, most: 212441, of 236204
934:SLOW 86
118:If the paper's gray matter model were the truth: data sets, of 40, in which step A meets the criterion for the age term,
119-and in which MARS keeps a significant sex or age x sex term. The models the data were made from have no age x sex term.
120-measure size  data_sets  step_A_met  age_by_sex_significant  any_sex_term_significant  true_model_has_sex
121-     kw   cv         40           7                       2                         2               False
122-     kw  gcv         40           5                       9                        10               False
123-    ATT   cv         40           2                      17                        32                True
124-    ATT  gcv         40           3                      20                        38                True
125-    CBF   cv         40           2                      27                        40                True
126-    CBF  gcv         40           2                      29                        40                True
[... 39 more lines not kept]
```

**Agent**

The recovery check works: even when the paper's gray matter model is the truth, MARS finds it in at most 7 of 40 made-up data sets. Next I'm writing the conclusions, header, summary and metadata.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > results.py <<'E'
_P="partially reproduced.** ";_Y="reproduced.** ";_N="not reproduced.** "
RES={
"fig1b-gm-kw-decline-after-62":_P+"With the paper's terms and the knot at 62 put in (step B), gray matter kw falls by 0.82 per year after 62 (95% CI -1.38 to -0.26, p = 0.0047), the paper's -0.82, and all six readings of the gray matter mask and of race agree. Left free (step A), MARS gives no reading, of 21, with the paper's model. The adopted reading puts a knot at 57 and lets only males decline after it (-0.99 per year). This is weak evidence against the paper: when the paper's model is the truth, this MARS code meets the criterion in 7 of 40 made-up data sets.",
"fig1b-gm-kw-no-sex-difference":_N+"In all 24 readings, and at all five seeds of the adopted one, the gray matter kw model holds a significant age x sex term. In the adopted reading kw falls in males after 57 (-2.02 per year, p = 3e-05) and the fall ends after 70 (+2.99, p = 0.007). When the paper's model without sex is the truth, a significant sex term appears in 2 of 40 made-up data sets with cross-validation, so chance selection is an unlikely cause. The effects are smaller when added to the paper's model: sex -7.5 per minute (95% CI -14.3 to -0.6, p = 0.033), sex x (age-62)+ -0.85 per year (-1.76 to 0.06, p = 0.067). With one scan per person 4 of 20 readings hold no significant sex term.",
"fig1c-gm-att-longer-in-males":_P+"In step B gray matter ATT is 90 ms longer in males (95% CI 43 to 136, p = 0.0002; 84 ms without race), against 83 in the paper, in all six readings. In step A no reading of 24 holds a sex term free of an age x sex term within tolerance. MARS puts the sex difference into age x sex terms. In made-up data from the paper's own model it does so too, with a significant age x sex term in 17 of 40 data sets, so step A says little against the paper.",
"fig1c-gm-att-rise-after-36":_P+"In step B ATT rises by 5.5 ms per year after 36 (95% CI 3.9 to 7.0), against 5.55 in the paper, in all six readings. In step A 20 of 24 readings put a knot within 3.6 years of 36, but the slopes of the two sexes differ and none has both within tolerance. In the adopted reading the knot is 34 and the slopes are 6.1 in females and 2.8 in males. The threshold is not well determined by the data: the residual of the single-knot model is nearly flat from 14 to 40 years, and is least at 14.",
"fig1d-gm-cbf-higher-in-females":_P+"In step B gray matter CBF is 9.3 ml/100 g/min lower in males (95% CI 6.3 to 12.3, p = 6e-09; 8.9 without race), against 8.91 in the paper, in all six readings. In step A no reading of 24 holds a sex term free of an age x sex term within tolerance. In made-up data from the paper's model, which has no age x sex term, MARS keeps a significant one in 27 of 40 data sets, so step A says little against the paper.",
"fig1d-gm-cbf-decline-slows-after-22":_P+"In step B CBF falls by 1.71 ml/100 g/min per year before 22 and by 0.37 after it (1.44 and 0.36 without race), against 1.39 and 0.39 in the paper, in all six readings. The knot is well determined: all 24 readings of step A put one within 2.2 years of 22, and a single knot fits best at 21. No step A reading has both slopes of both sexes within tolerance, because MARS adds age x sex terms and later knots.",
"fig2a-parietal-kw-age-by-sex":_P+"In step B parietal kw falls faster in males after 19 by 0.31 per year (95% CI 0.09 to 0.52, p = 0.006), against 0.20 in the paper, under every reading of the region and of race. The slopes are -0.21 in females and -0.52 in males (paper -0.33 and -0.53). This needs the refit without a sex main effect, as the Methods describe it. With one, the difference is -0.25 (95% CI -0.64 to 0.14, p = 0.20). In step A 26 of 29 readings keep an age x sex term, none with the paper's value and knot. The adopted reading has males declining after 57.",
"fig2b-temporal-kw-age-by-sex":_P+"In step B temporal kw falls with age in males and not in females, by 0.20 per year (95% CI 0.07 to 0.32, p = 0.002), against 0.22 in the paper, under every reading of the region and of race. With a sex main effect the term stays significant (-0.32, p = 0.007) and is within tolerance in 3 of 8 readings. In step A 24 of 28 readings keep an age x sex term, and none is within tolerance. The adopted reading has males declining by 0.44 per year after 34.",
"fig2c-mtl-kw-age-by-sex":_P+"In step B MTL kw falls with age in males and not in females, by 0.15 per year (95% CI 0.04 to 0.27, p = 0.009), the paper's 0.15, under every reading of the region and of race. With a sex main effect the term is -0.21 and is significant in 1 of 8 readings. In step A 16 of 24 readings keep an age x sex term, none within tolerance, and the adopted reading keeps no age term at all.",
"fig2d-hippocampus-kw-age-by-sex":_P+"In step B hippocampal kw falls faster in males after 19 by 0.19 per year (95% CI 0.01 to 0.36, p = 0.035), against 0.14 in the paper, in all four readings without a sex main effect. The slopes are -0.09 in females and -0.28 in males (paper -0.12 and -0.26). With a sex main effect the difference is -0.12 (p = 0.46). In step A 14 of 15 readings keep an age x sex term, none with the paper's value and knot.",
"fig2e-phg-kw-age-by-sex":_P+"In step B parahippocampal kw falls with age in males and not in females, by 0.15 per year (95% CI 0.04 to 0.27, p = 0.007), the paper's 0.15, in all four readings without a sex main effect. With one, the term is -0.20 (p = 0.07). In step A 10 of 13 readings keep an age x sex term, none within tolerance. The adopted reading has males declining by 0.93 per year after 62.",
"fig2f-hippocampus-cbf-age-by-sex":_P+"In step B hippocampal CBF falls faster in males by 0.10 ml/100 g/min per year (95% CI 0.06 to 0.15, p = 2e-05), the paper's 0.10, in all four readings without a sex main effect. With one, nothing is left of it (-0.016, 95% CI -0.13 to 0.10, p = 0.78): the data do not tell a level difference from a difference in slope. In step A 5 of 10 readings keep an age x sex term, and none meets the criterion at the claim's seed. One does at the seed plus 3000, which would make the claim reproduced, so the outcome depends on the seed.",
"supp1a-other-regions-kw-no-sex-difference":_P+"In the adopted reading 8 of the 9 regions hold no significant age x sex term, and the precuneus does. The count depends on the cross-validation folds: 8, 6, 6, 4 and 3 over the five seeds, the last two below the claim's cut-off of five. Over readings it runs from 1 to 9. When an age x sex term is added to the paper's model without a sex main effect, it is significant in the frontal lobe (-0.19 per year, p = 0.004), ACC (p = 0.031), precuneus (p = 0.022) and amygdala (p = 0.038). With a sex main effect only the frontal lobe stays (p = 0.006).",
"supp1a-regional-kw-decline-onset-varies":_P+"In step B all five slopes agree with the paper under every reading of the regions and of race: -0.88 in white matter and -0.71 in the caudate after 62, -0.31 in the ACC after 36, -0.41 in the PCC and -0.31 in the precuneus after 19 (paper -0.87, -0.83, -0.35, -0.41 and -0.36). In step A at most one region agrees under any reading, at every seed. So the slopes after the paper's threshold ages are confirmed, and the threshold ages themselves are not.",
"supp1a-frontal-putamen-amygdala-kw-stable":_P+"In the adopted reading MARS keeps no age term in the putamen and the amygdala, and keeps significant ones for males in the frontal lobe. At four of the five seeds two regions hold, and at the seed plus 4000 all three do, so the outcome depends on the seed. A straight line with sex and race falls by 0.25 per year in the frontal lobe (95% CI 0.07 to 0.43, p = 0.007), 0.16 in the putamen (p = 0.083) and 0.14 in the amygdala (p = 0.11).",
"fig2-cbf-att-rates-similar-between-sexes":_N+"In the adopted reading 10 of 27 models hold no significant age x sex term (5 of 13 for CBF, 5 of 14 for ATT), and 6 to 10 over the five seeds. The best of 192 readings gives 16, below the 18 needed for a partial reproduction. The test itself is the likely cause. In made-up data without any age x sex term MARS keeps a significant one in 27 of 40 data sets for CBF and 17 of 40 for ATT, because it can code a level difference as a difference in slope. When an age x sex term is added to the paper's models beside a sex main effect, none of the 27 is significant, which agrees with the paper's statement.",
"supp1b-regional-cbf-lower-in-males":_P+"In step B CBF is lower in males in all 12 regions, each within the paper's interval and with p below 1e-4, under every reading of the regions and with and without race. The differences run from -5.3 ml/100 g/min in the putamen to -11.5 in the PCC. In step A the best reading has 5 regions with a sex term of that size, and the adopted one 4. Step B alone counts as a partial reproduction (method block M3).",
"supp1c-regional-att-longer-in-males":_P+"In step B ATT is longer in males in all six regions, each within the paper's interval, by 72 ms in the amygdala to 98 ms in the temporal lobe (p of 0.003 or less), under every reading of the regions and with and without race. In step A the best reading has one region. The seven regions that the table lists as not significant are significant here as well (58 to 88 ms), which fits the legend's \"consistently\" better than the table.",
"fig3a-kw-group-means":_Y+"With whole-brain means in native space and the legend's groups, all six mean kw values equal the printed ones to the decimal given (males 120.7, 117.5, 97.9; females 121.7, 118.9, 114.8 per minute). The printed SDs are those over participants. All six readings of the mask and the group limits are within 10%.",
"fig3b-cbf-group-means":_Y+"With whole-brain means in native space and the legend's groups, all six mean CBF values equal the printed ones to the decimal given (males 51.5, 43.9, 31.9; females 60.5, 51.2, 39.6 ml/100 g/min), and so do the SDs over participants. Five of six readings are within 10% for all six means.",
"fig3c-att-group-means":_Y+"With whole-brain means in native space and the legend's groups, all six mean ATT values equal the printed ones to the decimal given (males 1325.8, 1383.9, 1526.7; females 1220.2, 1334.4, 1468.1 ms), and the SDs over participants match to 0.1 ms. All six readings are within 10%.",
"fig3-att-longer-males-by-age-group":_Y+"ATT is longer in males by 8.7, 3.7 and 4.0% in the three groups, against 8.6, 3.7 and 3.9% in the paper. The outcome rests on an assumption, that the ANOVA was run on the voxels of the group average maps, where every p is below 0.001 (differences 8.7, 4.1 and 4.2%). Across participants only the youngest group differs (p = 0.009, 0.31 and 0.10), so the data do not show that older and middle-aged males in general have a longer ATT.",
"fig3-cbf-lower-males-by-age-group":_Y+"CBF is lower in males by 15.0, 14.2 and 19.6%, against 14.8, 14.3 and 19.4% in the paper, and the ANOVA across participants is significant in each group (p = 0.004, 0.018 and 0.001). The printed p < 0.001 is reached only on voxels. With one scan per person the middle group gives -13.1%, p = 0.06.",
"fig3-kw-lower-older-males":_Y+"In the oldest group kw is 14.7% lower in males, the paper's value, and the ANOVA across participants gives p = 0.011. The printed p < 0.001 is reached only on voxels. Every reading of the mask and the group limits agrees.",
"fig3-kw-similar-young-middle-aged":_Y+"With the legend's groups whole-brain kw differs by 0.9% in the youngest and 1.2% in the middle group, both under the 2.2% bound, and neither difference is significant across participants (p = 0.83 and 0.80). With the limits of the text the middle group differs by 2.6%, so that reading gives one of two.",
"discussion-male-kw-decline-18pct":_Y+"Male kw in the oldest group is 18.9% below the youngest group, 16.7% below the middle group and 17.8% below all younger males. All three are within 1.8 points of 18%, in every mask and with both sets of limits. The declines of females are 5.7, 3.5 and 4.5%.",
"figs3-1ab-older-kw-distribution":_Y+"With the voxels of all participants of a sex pooled (reading b), females have the higher mean kw (115 against 98), males the wider kw distribution (SD 37.9 against 33.7) and the longer ATT (1520 against 1470 ms). The outcome rests on this pooling. In the voxels of the average maps (reading a) the kw SDs are 5.7 and 5.8, so two of the three parts hold. ATT widths are similar, with a male to female ratio of 0.87 (b) or 1.00 (a).",
"figs3-1c-kw-difference-not-from-att":_Y+"With ATT lengthened by 60 ms, the mean kw of older females rises from 115 to about 125 per minute (8.5 to 9.6% over tissue T1 from 0.8 to 1.6 s), and stays above the 98 of older males. The rise is not small, but it goes away from the male value, as the paper argues. The outcome rests on an assumption: the signals are not in the dataset, so their ratio was recovered from the kw and ATT maps by inverting the model.",
"fig4a-kw-age-decrease-regions":_Y+"All six regions overlap a cluster of decreasing kw under both masks, all three kinds of connectivity, and with one scan per person. In the adopted mask the clusters join into one of 49581 voxels, where the paper lists separate ones, and it covers 22% of the gray matter. The mean T in the overlaps is -2.2 to -2.7 (paper -2.4 to -2.8). The clusters also reach the medial temporal lobe (771 voxels) and the parietal lobe (4503), as the text and the legend say. No cluster of increasing kw is found.",
"fig4b-cbf-age-decrease-widespread":_Y+"Significant clusters of decreasing CBF reach all 110 AAL regions in the coverage and 98% of the gray matter, and none of increasing CBF is found. Both readings of \"majority\" hold, under every mask and connectivity.",
"fig4c-att-age-increase-widespread":_Y+"Significant clusters of increasing ATT reach 101 of 110 AAL regions, and none of decreasing ATT is found. By the other reading of \"majority\", the clusters hold 49% of the gray matter in the adopted mask and 52% in the mask covered by all scans, so that reading is near its limit.",
"fig4-kw-decrease-with-cbf-att-change":_P+"Where kw decreases, CBF decreases in 99.9% of voxels and ATT increases in 39% (35% in the mask covered by all scans). One of the two shares is over half in every reading. CBF decreases in 97% of the whole mask, so its overlap is not specific to where kw decreases, and ATT increases less often there than in the whole mask (51%).",
"fig5a-kw-age-by-sex-regions":_Y+"In the adopted mask, clusters where kw falls faster in males overlap the lateral prefrontal cortex (423 voxels), the parietal lobe (3105) and the temporal lobe (3437, of which 33 medial), with a mean T of -2.2 in each, as in the paper. The outcome rests on the choice of mask. In the smaller mask covered by all scans one cluster is left, and it misses the prefrontal region. The mask of most scans is adopted because 4 of the paper's 15 locations lie outside the smaller one.",
"fig5b-cbf-age-by-sex-clusters":_Y+"Clusters where CBF falls faster in males overlap the supramarginal gyrus (679 voxels), the hippocampus (162) and the frontal lobe (329), under both masks, all kinds of connectivity and with one scan per person. Mean T is -2.5, -2.3 and -2.4 (paper -2.27, -2.35, -2.37). The largest overlap is with the lateral temporal lobe (1211 voxels), which the paper does not name.",
"fig5c-att-age-by-sex-clusters":_N+"No cluster is found where ATT lengthens faster with age in males, in any reading. The opposite is found: in all three regions of the table, significant clusters show ATT lengthening more slowly in males (798, 2925 and 740 voxels, mean T -2.5, -2.7 and -2.3), and at the paper's locations T is -2.68, -3.52 and -2.14 where the table has 2.30, 2.54 and 2.33. The paper's own whole-brain means point the same way: males exceed females by 105.6 ms in the youngest group, 49.5 in the middle and 58.6 in the oldest. Without CBF and kw as covariates the sign is the same. The size and place of the effect match the paper and its sign does not, so a reversed sign in the paper's table or contrast is possible.",
"supp1f-kw-cbf-negative-8-61":_P+"Four of the five regions agree in all 48 readings: amygdala -0.45, hippocampus -0.55, PHG -0.50 and MTL -0.50 (paper -0.57, -0.59, -0.50 and -0.54). In the putamen the coefficient is within tolerance and not significant (-0.42, 95% CI -0.88 to 0.04, p = 0.07). With one scan per person the amygdala is not significant either (p = 0.09). None of the other nine regions is significant.",
"supp1f-kw-cbf-none-62-92":_Y+"With sex as covariate and the adopted reading of the regions, no region is significant. The outcome rests on that reading. The coefficients of the cortical regions are positive and close to significance (parietal lobe 0.56, 95% CI -0.03 to 1.15, p = 0.06), as in the paper (0.40), and under 18 of the 24 readings of the regions one to three regions pass 0.05. With race added, three do.",
"supp1f-kw-att-negative-8-61":_Y+"With sex as covariate, kw falls with ATT in gray matter (-0.027 per minute per ms), the temporal lobe (-0.023) and the precuneus (-0.032), all significant and close to the paper's -0.03, under every reading of the regions. The outcome rests on sex being the only covariate, as the Discussion and the table's legend say. With race added the precuneus has p = 0.07 and two of three agree. The parietal lobe is significant too (p = 0.023), and is not in the paper.",
"supp1f-kw-att-negative-62-92":_Y+"All 11 regions agree in all 48 readings, with coefficients from -0.044 to -0.072 per minute per ms, each within 0.01 of the printed value and with p of 0.01 or less. The parietal lobe is also significant here (-0.048, p = 0.034) and is not in the paper.",
}
E
python3 - <<'E'
import re
s=open("results.py").read()
exec(s)
print(len(RES)); print([k for k,v in RES.items() if re.search("rather|—|–",v)])
E
sed -n 335,400p dev2.txt | grep -n "9 of 27\|best" ; awk '/fig4a-kw/{f=1} f' dev2.txt | grep -n "insula:" | head -2; python3 - <<'E'
# nearest checks
a={"GM":(-.0705,-.07),"WM":(-.0672,-.07),"Fr":(-.0712,-.07),"T":(-.0556,-.05),"ACC":(-.0484,-.05),"Ca":(-.0547,-.05),"Pu":(-.0442,-.05),"Am":(-.0522,-.06),"Hi":(-.0636,-.07),"PHG":(-.072,-.07),"MTL":(-.0689,-.07)}
print(max(abs(x-y) for x,y in a.values()))
E
```

```
39
[]
22:  insula: -2.66, -4.00 | paper -2.75, 1878
0.0077999999999999944
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > edit2.py <<'E'
def rep(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
r=open("results.py").read()
r=rep(r,"each within the paper's interval and with p below 1e-4, under every reading of the regions and with and without race.","each within the paper's interval, under every reading of the regions and with and without race (p below 1e-4 in all with race in).")
r=rep(r,"to 98 ms in the temporal lobe (p of 0.003 or less), under every reading of the regions and with and without race.","to 98 ms in the temporal lobe, under every reading of the regions and with and without race (p of 0.003 or less with race in).")
r=rep(r,"the residual of the single-knot model is nearly flat from 14 to 40 years, and is least at 14.","the residual sum of squares of the single-knot model is within 2% of its least value, at 14 years, for every knot from 14 to 40.")
open("results.py","w").write(r)
c=open("cells.py").read()
c=rep(c,'''print("single knot with the least residual, step B form:", k[int(np.argmin(rss))], "years")
ax.set(xlabel="knot put into the step B model (years)", ylabel="residual sum of squares (ms''','''print("single knot with the least residual, step B form:", k[int(np.argmin(rss))], "years | residual relative to the least, by knot:", {int(a): round(float(v / min(rss)), 4) for a, v in zip(k, rss) if a in (14, 20, 25, 30, 36, 40, 45, 50, 60)}, "| largest from 14 to 40:", round(float(max(v for a, v in zip(k, rss) if a <= 40) / min(rss)), 4))
ax.set(xlabel="knot put into the step B model (years)", ylabel="residual sum of squares (ms''')
c=rep(c,'''def cl(i,title): md(''','''TI={}
def cl(i,title): TI[i]=title; md(''')
c=rep(c,'md("""HEADER""")\n','HEAD=len(C);md("x")\n')
c=rep(c,'md("""SUMMARY""")','''exec(open("prose.py").read())''')
open("cells.py","w").write(c)
E
python3 edit2.py
cat > prose.py <<'E'
word=lambda i:RES[i].split(".**")[0].capitalize() if i in RES else "TODO"
n={w:sum(word(i)==w for i in TI) for w in ("Reproduced","Partially reproduced","Not reproduced")}
C[HEAD]=("md",[],f"""# Reproducing Shao et al. (2024) from OpenNeuro ds005529

**Paper.** Age-related decline in blood-brain barrier function is more pronounced in males than females in parietal and temporal regions. eLife, 2024. [doi:10.7554/elife.96155](https://doi.org/10.7554/elife.96155).

**Dataset.** [OpenNeuro ds005529](https://openneuro.org/datasets/ds005529/versions/1.0.1), version 1.0.1, [doi:10.18112/openneuro.ds005529.v1.0.1](https://doi.org/10.18112/openneuro.ds005529.v1.0.1). For each of 186 scans it holds maps of the water exchange rate across the blood-brain barrier (kw), cerebral blood flow (CBF) and arterial transit time (ATT), an M0 image, a T1w image, and age, sex, race and intracranial volume.

**Why this version.** The paper cites no version, so the newest published one is used. Version 1.0.0 was compared with it by file listing: only `dataset_description.json`, `CHANGES` and `README` differ, so the maps and the demographics are the same.

**Claims.** From `claims/shao-2024.yaml`, written from the full text of the version of record (PubMed Central, PMC11534331) and Supplementary file 1. The method blocks M1 to M6 cited below are in its opening comment.

**How the files are read.** The files are listed through OpenNeuro's GraphQL interface at the pinned version and read into memory. Two tools of the paper's method come from elsewhere and are checked by SHA-256: the AAL atlas for SPM12, and SPM12's tissue priors.

All {len(TI)} claims are tested, and none is blocked.

| Claim | Finding | |
|---|---|---|
"""+"\n".join(f"| `{i}` | {t} | tested |" for i,t in TI.items()))
md(f"""### Outcomes

{n['Reproduced']} claims are reproduced, {n['Partially reproduced']} partially reproduced and {n['Not reproduced']} not reproduced.

| Claim | Finding | Outcome |
|---|---|---|
"""+"\n".join(f"| `{i}` | {t} | {word(i)} |" for i,t in TI.items())+"""

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

### What the outcomes say

- **The data are the paper's.** Whole-brain means and SDs by age group and sex equal the printed ones.
- **The slopes and sex differences of the regional models hold** when the paper's terms and threshold ages are put in. This covers every region the paper lists for them.
- **The models that MARS selects are not the paper's.** No free fit meets the criterion for a threshold age or a sex level in gray matter. The paper does not give its settings, and when its own models are the truth this code recovers them in at most 7 of 40 made-up data sets. Most of the partial outcomes therefore do not count against the paper.
- **Two findings of absence do not hold by the paper's test.** Gray matter kw has an age x sex term in every reading. CBF and ATT have them in most regions, but that test finds them as well in made-up data that have none.
- **The age x sex effect on ATT has the opposite sign** to the one in Figure 5C and Supplementary file 1e, in the regions they name.

### Differences from the paper's method

- SPM12 needs MATLAB and is replaced: ANTs for the normalization, and a Gaussian mixture with SPM12's tissue priors for the segmentation. Coregistration is not repeated, as the maps lie on the T1w image by their headers.
- MARS is written in Python after Friedman (1991) and the manual of SAS's ADAPTIVEREG procedure, with that procedure's defaults, in place of SAS 9.4.
- The paper leaves these open, and each reading is run: how the size of the MARS model is chosen, how race enters, whether a sex main effect is in the refit, which AAL labels and voxels form a region, the limits of the age groups, the unit of the ANOVA, and the mask and connectivity of the voxel-wise clusters. `claims.py` and the sections say which is adopted where they disagree.
- The cluster threshold of 501 voxels is the paper's, from AlphaSim. It is not computed again.
- All 186 scans are used, as in the paper, although ten are repeat scans. Each claim on regional models, the voxel-wise models, the whole-brain differences and the regressions also shows the result with one scan per person.

### What was found about the dataset

- Ten of the 186 participants are repeat scans. sub-169 to sub-186 are 18 scans of 8 persons, so the dataset holds 176 persons.
- In 14 subjects the header of the M0 image places it 18 to 101 mm away from the maps. The voxels correspond, one slice apart.
- Race code 0, in 6 subjects, is not defined.
- kw is cut at 200 per minute in 104 scans, which no file says. sub-021 is not cut.
- sub-001 to sub-005 have voxels of 3.75 mm in plane, not 3.5. The T1w images are skull-stripped, which no file says. Age, sex, race and volume are in MATLAB files, and there is no `participants.tsv`.""")
E
. v/bin/activate; python build.py; python - <<'E'
import nbformat
nb=nbformat.read("entries/shao-2024/reproduce_shao_2024.ipynb",4)
s="\n".join(c.source for c in nb.cells)
import re
for w in ("—","–","rather","TODO"): print(w,len(re.findall(w,s)))
print(nb.cells[0].source[-900:]); print(len(nb.cells))
E
grep -n "1.0.0\|versions" ../w/*.py | head -5; date -u
```

```
146 cells
— 0
– 0
rather 0
TODO 0
gions (Figure 4B) | tested |
| `fig4c-att-age-increase-widespread` | ATT increases with age in most regions (Figure 4C) | tested |
| `fig4-kw-decrease-with-cbf-att-change` | CBF and ATT change where kw decreases (Figure 4) | tested |
| `fig5a-kw-age-by-sex-regions` | kw falls faster in males (Figure 5A) | tested |
| `fig5b-cbf-age-by-sex-clusters` | CBF falls faster in males in three clusters (Figure 5B) | tested |
| `fig5c-att-age-by-sex-clusters` | ATT lengthens faster in males in three clusters (Figure 5C) | tested |
| `supp1f-kw-cbf-negative-8-61` | kw falls with CBF in five regions, 8 to 61 years | tested |
| `supp1f-kw-cbf-none-62-92` | No association of kw with CBF, 62 to 92 years | tested |
| `supp1f-kw-att-negative-8-61` | kw falls with ATT in three regions, 8 to 61 years | tested |
| `supp1f-kw-att-negative-62-92` | kw falls with ATT in eleven regions, 62 to 92 years | tested |
146
../w/misc.py:3:F=bbb.list_files();F0=bbb.list_files("1.0.0");print("v1.0.0 diff",[k for k in set(F)|set(F0) if F.get(k,{}).get("id")!=F0.get(k,{}).get("id")],len(F0))
../w/prose.py:7:**Dataset.** [OpenNeuro ds005529](https://openneuro.org/datasets/ds005529/versions/1.0.1), version 1.0.1, [doi:10.18112/openneuro.ds005529.v1.0.1](https://doi.org/10.18112/openneuro.ds005529.v1.0.1). For each of 186 scans it holds maps of the water exchange rate across the blood-brain barrier (kw), cerebral blood flow (CBF) and arterial transit time (ATT), an M0 image, a T1w image, and age, sex, race and intracranial volume.
../w/prose.py:9:**Why this version.** The paper cites no version, so the newest published one is used. Version 1.0.0 was compared with it by file listing: only `dataset_description.json`, `CHANGES` and `README` differ, so the maps and the demographics are the same.
Sat Jan  2 10:56:57 UTC 2027
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > edit3.py <<'E'
import re
def rep(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
p=open("prose.py").read()
p=re.sub(r"\*\*(.+?)\*\*(?!\")",r"\1",p)
p=rep(p,"This covers every region the paper lists for them.","This covers every region tested for them.")
p=rep(p,"Each claim on regional models, the voxel-wise models, the whole-brain differences and the regressions also shows the result with one scan per person.","Most sections also show the result with one scan per person.")
p=rep(p,"Version 1.0.0 was compared with it by file listing: only `dataset_description.json`, `CHANGES` and `README` differ, so the maps and the demographics are the same.","Version 1.0.0 holds the same maps, images and demographics: only `dataset_description.json`, `CHANGES` and `README` differ (shown under \"Problems in the data\").")
open("prose.py","w").write(p)
c=open("cells.py").read()
c=rep(c,'''# Voxel size, skull-stripping and where the demographics are.
''','''# Voxel size, skull-stripping and where the demographics are, and what differs between the two published versions.
''')
c=rep(c,'''(the skull is removed; no file says so)")
''','''(the skull is removed; no file says so)")
old = bbb.list_files("1.0.0")
print("files that differ between versions 1.0.0 and 1.0.1:", sorted(n for n in set(files) | set(old) if files.get(n, {}).get("id") != old.get(n, {}).get("id")), "| so every problem shown here is in both versions")
''')
open("cells.py","w").write(c)
E
python3 edit3.py; head -12 prose.py | cut -c1-200; grep -n "\*\*" prose.py | head; . v/bin/activate; python build.py
cd entries/shao-2024
cat > entry.yaml <<'E'
schema_version: 1
name: shao-2024
type: reproduction
title: Blood-brain barrier water exchange, blood flow and transit time across age and sex (Shao et al. 2024)
description: Tests 39 findings of Shao and colleagues (eLife 2024) on OpenNeuro ds005529, which holds
  maps of water exchange across the blood-brain barrier (kw), cerebral blood flow and arterial transit
  time from 186 MRI scans of people aged 8 to 92. It repeats the regional spline models of age, sex and
  race, the averages by age group, the voxel-wise models and the regional regressions of kw on blood
  flow and transit time.
license: Apache-2.0
notebooks:
- path: reproduce_shao_2024.ipynb
  title: Reproducing Shao et al. (2024) from OpenNeuro ds005529
  runtime_minutes: 40
helpers:
- bbb.py
- claims.py
related:
- id: openneuro:ds005529/1.0.1
  relation: uses_data
- id: doi:10.7554/elife.96155
  relation: reproduces
E
printf 'antspyx\nmatplotlib\nnibabel\nnumpy\npandas\nscipy\n' > requirements.in
cat > README.md <<'E'
placeholder
E
cd ../..; python tools/entry.py lock entries/shao-2024; grep -n "^antspyx\|^scipy\|^numpy\|^nibabel" entries/shao-2024/requirements.lock.txt; cat entries/shao-2024/entry.yaml | grep python; python tools/entry.py check entries/shao-2024
```

```
word=lambda i:RES[i].split(".**")[0].capitalize() if i in RES else "TODO"
n={w:sum(word(i)==w for i in TI) for w in ("Reproduced","Partially reproduced","Not reproduced")}
C[HEAD]=("md",[],f"""# Reproducing Shao et al. (2024) from OpenNeuro ds005529

Paper. Age-related decline in blood-brain barrier function is more pronounced in males than females in parietal and temporal regions. eLife, 2024. [doi:10.7554/elife.96155](https://doi.org/10.7554/eli

Dataset. [OpenNeuro ds005529](https://openneuro.org/datasets/ds005529/versions/1.0.1), version 1.0.1, [doi:10.18112/openneuro.ds005529.v1.0.1](https://doi.org/10.18112/openneuro.ds005529.v1.0.1). For 

Why this version. The paper cites no version, so the newest published one is used. Version 1.0.0 holds the same maps, images and demographics: only `dataset_description.json`, `CHANGES` and `README` d

Claims. From `claims/shao-2024.yaml`, written from the full text of the version of record (PubMed Central, PMC11534331) and Supplementary file 1. The method blocks M1 to M6 cited below are in its open

1:word=lambda i:RES[i].split(".**")[0].capitalize() if i in RES else "TODO"
146 cells
wrote shao-2024/requirements.lock.txt (Python 3.13, with hashes)
3:antspyx==0.6.3 \
571:nibabel==5.5.0 \
575:numpy==2.3.5 \
956:scipy==1.15.3 \
python: "3.13"
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/^Paper\. /Paper: /;s/^Dataset\. /Dataset: /;s/^Why this version\. /Why this version: /;s/^Claims\. /Claims: /;s/^How the files are read\. /How the files are read: /' prose.py
. v/bin/activate; python build.py
sed 's/if c.cell_type!="code":continue/if c.cell_type!="code":continue\n        if int(c.id[1:])>26:break/' dev.py > dev_s.py; (time python -u dev_s.py > dev_s.txt 2>&1) 2>&1 | grep real; grep -n "Traceback\|differ between\|least residual" dev_s.txt
cat > readme.py <<'E'
exec(open("results.py").read());import re,yaml
TI=dict(re.findall(r'^\| `(.+?)` \| (.+?) \| (?:tested)',__import__("nbformat").read("entries/shao-2024/reproduce_shao_2024.ipynb",4).cells[0].source,re.M))
rows="\n".join(f"| {t} | {RES[i].split('.**')[0].capitalize()} |" for i,t in TI.items())
open("entries/shao-2024/README.md","w").write(f"""# Shao et al. (2024) from OpenNeuro ds005529

Tests 39 findings of [Shao et al. (2024)](https://doi.org/10.7554/elife.96155) on
[OpenNeuro ds005529](https://openneuro.org/datasets/ds005529/versions/1.0.1), version 1.0.1, which holds
maps of water exchange across the blood-brain barrier (kw), cerebral blood flow (CBF) and arterial
transit time (ATT) from 186 scans of people aged 8 to 92.

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Most partial outcomes have one cause. The slopes and sex differences of the regional models match the
paper when its terms and threshold ages are put in, but the MARS models selected freely are not the
paper's, and its settings are not given. When the paper's own models are the truth, this code recovers
them in at most 7 of 40 made-up data sets.

Ten of the 186 participants are repeat scans: sub-169 to sub-186 are 18 scans of 8 persons. The claims
are tested on all 186 scans, as in the paper, and most are shown with one scan per person as well.

Checks made of the data: counts by sex, age and race against the paper, ranges and units of the maps,
duplicate files and images, whether the headers of the maps, the M0 image and the T1w image agree, voxel
sizes, the fit of every normalization, and the files of version 1.0.0 against 1.0.1.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/shao-2024-01.yaml`](../../attempts/shao-2024-01.yaml).

- `reproduce_shao_2024.ipynb`: the analysis. It takes about 40 minutes, most of it the normalization of
  the 186 scans to MNI space.
- `bbb.py`: loading, normalization without SPM12, regional values, MARS, the voxel-wise model and the kw
  model. Other notebooks on this dataset can import it.
- `claims.py`: the readings of the open details, which one is adopted and why, and how the criteria are
  applied.
""")
print(len(TI))
E
python readme.py; cd  python tools/entry.py check entries/shao-2024; ls entries/shao-2024; git status --short; free -g | head -2; date -u
```

```
146 cells
real	0m36.469s
109:files that differ between versions 1.0.0 and 1.0.1: ['CHANGES', 'README', 'dataset_description.json'] | so every problem shown here is in both versions
225:single knot with the least residual, step B form: 14 years | residual relative to the least, by knot: {14: 1.0, 20: 1.0067, 25: 1.0129, 30: 1.0094, 36: 1.0065, 40: 1.0104, 45: 1.0227, 50: 1.0401, 60: 1.1024} | largest from 14 to 40: 1.0129
39
0 error(s)
README.md
__pycache__
bbb.py
claims.py
entry.yaml
reproduce_shao_2024.ipynb
requirements.in
requirements.lock.txt
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
[... 9 more lines not kept]
```

**Agent**

Everything checks. I'm starting the full clean run now and writing the attempt record while it goes.

**Agent calls Bash**

```bash
cd  (time python tools/entry.py all entries/shao-2024) > $TMPDIR/w/run1.txt 2>&1; tail -15 $TMPDIR/w/run1.txt; date -u; ls -la executed/shao-2024
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > attempt.py <<'E'
import yaml,re
exec(open("results.py").read())
NB="reproduce_shao_2024.ipynb"
NORM="SPM12 needs MATLAB and cannot be installed in the locked environment. Normalization to MNI space is done with ANTs, and tissue segmentation with a Gaussian mixture on SPM12's own tissue priors. Coregistration to the T1w image is not repeated, as the headers of the maps already place them on it."
MARS="MARS is written in Python after Friedman (1991) and the manual of SAS's ADAPTIVEREG procedure, with that procedure's defaults (at most 21 basis functions, interactions of two variables, penalty of 2 per knot), in place of SAS 9.4. The paper names no procedure and no settings."
READ="Open in the paper and run under every reading of method blocks M2 and M3: how the size of the model is chosen, how race enters, a sex main effect in the refit, the tissue masks, and which AAL labels and voxels form a region."
STEPB="The outcome rests on step B, where the paper's terms and threshold age are put into the refit."
SEXM="Assumed that the refit holds only the selected basis functions, without a sex main effect beside the age x sex term. The Methods refit \"the basis functions selected by MARS\", and Supplementary file 1a lists no sex effect for these models. With the main effect the term is mostly not significant."
ADOPT="Assumed, where readings disagree on an absence, 10-fold cross-validation for the size of the model (the Methods say 10-fold), race always in the refit (the Results say it was included as a covariate), no added sex main effect, each person's own segmentation, all voxels and all AAL labels. This was fixed before any result was seen. The reasons are at the head of claims.py."
GLMD="The paper describes no analysis mask, smoothing or connectivity. No smoothing is applied. Two masks (voxels covered in all scans, or in more than half) and three kinds of connectivity are run. The cluster threshold of 501 voxels is the paper's and is not computed again. Race is coded as indicators, with the undefined code 0 as its own level."
REGR="Method from the Discussion, paragraph 3, and the legend of Supplementary file 1f. Open and run under every reading are the regions (24 readings) and whether race is a covariate beside sex."
GROUP="The Results and the legend of Figure 3 give different limits for the age groups. Both are run. The measured values are for the legend's groups (8 to 35, 36 to 63, 64 to 92 years), whose counts match the files, over all voxels with data in the native maps."
REC="When the paper's model is the truth, step A of this code meets the criterion in {} of 40 made-up data sets with cross-validation."
Q="Question for the authors, "
def m(*a): return list(a) if len(a)>1 else a[0]
A={}
def a(i,measured=None,dev=(),assumed=None,seed=None,extra=""): A[i]=(measured,list(dev),assumed,seed,extra)
B=[NORM,MARS,READ,STEPB]
a("fig1b-gm-kw-decline-after-62",m(57,-0.82),B,None,False,"The measured knot is the one selected in the adopted reading, and the slope is that of step B. No reading holds at any of the five seeds. "+Q+"which SAS procedure and settings gave the knot at 62.")
a("fig1b-gm-kw-no-sex-difference",None,[NORM,MARS,READ],None,False)
a("fig1c-gm-att-longer-in-males",89.9,B,None,False,"Step A holds in no reading at any of the five seeds.")
a("fig1c-gm-att-rise-after-36",m(34,5.48),B,None,False,"The measured knot is the one selected in the adopted reading, and the slope is that of step B. "+REC.format(2)+" Step A holds in no reading at any of the five seeds.")
a("fig1d-gm-cbf-higher-in-females",-9.32,B,None,False,"Step A holds in no reading at any of the five seeds.")
a("fig1d-gm-cbf-decline-slows-after-22",m(22,-1.71,-0.367),B,None,False,"The measured knot is the one selected in the adopted reading, and the slopes are those of step B. "+REC.format(2)+" Step A holds in no reading at any of the five seeds.")
S="Step A holds in no reading at any of the five seeds. "+Q+"was sex in the refit as a main effect beside the age x sex term."
a("fig2a-parietal-kw-age-by-sex",m(-0.305,57,-0.213,-0.519),B+[SEXM],True,False,"The measured knot is the one selected in the adopted reading, and the rest is step B. "+S)
a("fig2b-temporal-kw-age-by-sex",-0.195,B+[SEXM],True,False,S)
a("fig2c-mtl-kw-age-by-sex",-0.152,B+[SEXM],True,False,S)
a("fig2d-hippocampus-kw-age-by-sex",m(-0.187,60,-0.0909,-0.278),B+[SEXM],True,False,"The measured knot is the first one selected in the adopted reading, and the rest is step B. "+S)
a("fig2e-phg-kw-age-by-sex",-0.154,B+[SEXM],True,False,S)
a("fig2f-hippocampus-cbf-age-by-sex",-0.104,B+[SEXM],True,True,"The step B value does not depend on the seed. Readings of step A that hold at the five seeds are 0, 0, 0, 1 and 0. "+Q+"was sex in the refit as a main effect beside the age x sex term.")
a("supp1a-other-regions-kw-no-sex-difference",None,[NORM,MARS,READ,ADOPT],True,True,Q+"how were the folds and the size of the model chosen.")
a("supp1a-regional-kw-decline-onset-varies",None,B,None,False)
a("supp1a-frontal-putamen-amygdala-kw-stable",None,[NORM,MARS,READ,ADOPT],True,True,"Regions that hold at the five seeds are 2, 2, 2, 2 and 3. With one scan per person one region holds. "+Q+"how were the folds and the size of the model chosen.")
a("fig2-cbf-att-rates-similar-between-sexes",None,[NORM,MARS,READ],None,False,"Every reading gives the same outcome.")
CAP="The criterion lets step B stand in when step A selects other knots, and method block M3 caps step B at a partial reproduction. The cap is applied."
a("supp1b-regional-cbf-lower-in-males",m(-8.67,-8.78,-8.85,-10.4,-8.92,-11.5,-11.0,-5.96,-5.33,-6.03,-6.11,-5.99),B+[CAP],None,False,"The measured values are those of step B with race in.")
a("supp1c-regional-att-longer-in-males",m(82.6,94.2,98.0,97.1,89.9,71.9),B+[CAP],None,False,"The measured values are those of step B with race in.")
a("fig3a-kw-group-means",m(120.7,117.5,97.9,121.7,118.9,114.8),[GROUP])
a("fig3b-cbf-group-means",m(51.5,43.9,31.9,60.5,51.2,39.6),[GROUP])
a("fig3c-att-group-means",m(1325.8,1383.9,1526.7,1220.2,1334.4,1468.1),[GROUP])
a("fig3-att-longer-males-by-age-group",m(8.66,3.71,3.99),[GROUP,"Assumed that the ANOVA was run on the voxels of the group average maps. The paper does not say, and only voxels give the printed p < 0.001. Voxels are not independent, so this p says nothing about people.",NORM],True,None,"The measured values are the participants' whole-brain means. "+Q+"was the one-way ANOVA run on participants or on voxels.")
a("fig3-cbf-lower-males-by-age-group",m(-15.0,-14.2,-19.6),[GROUP,"The unit of the ANOVA is open. Both participants and voxels are run, and the outcome holds on participants."])
a("fig3-kw-lower-older-males",-14.7,[GROUP,"The unit of the ANOVA is open. Both participants and voxels are run, and the outcome holds on both."])
a("fig3-kw-similar-young-middle-aged",None,[GROUP])
a("discussion-male-kw-decline-18pct",18.9,[GROUP,"The paper does not say what the 18% is taken against. The three readings of the criterion all match, and the first is given as measured."])
a("figs3-1ab-older-kw-distribution",None,[GROUP,"Assumed that the voxels of all participants of a sex are pooled. The legend does not say how they are pooled. The SDs of the average maps do not differ between the sexes."],True,None,Q+"which voxels do the distributions hold.")
a("figs3-1c-kw-difference-not-from-att",None,["Assumed that the ratio of the perfusion signals can be recovered from the kw and ATT maps by inverting the model, as the signals are not in the dataset. The model is a single-pass one derived here from the description in the Methods, with T1 of blood 1.66 s (doi:10.3389/fnins.2020.571480) and a uniform tissue T1 run from 0.8 to 1.6 s in place of the R1b map. Shao et al. (2019), which gives the equations, could not be read."],True,None,Q+"were the measured signals and R1b maps used in the simulation.")
a("fig4a-kw-age-decrease-regions",None,[NORM,GLMD])
a("fig4b-cbf-age-decrease-widespread",None,[NORM,GLMD])
a("fig4c-att-age-increase-widespread",None,[NORM,GLMD,"\"Majority of brain regions\" has two readings in the criterion. The count of AAL regions matches in both masks, the share of gray matter in one."])
a("fig4-kw-decrease-with-cbf-att-change",None,[NORM,GLMD])
MASK="Assumed the mask of voxels covered in more than half of the scans. The paper describes none. 4 of the 15 locations in Supplementary file 1d and 1e lie outside the mask covered in all scans, and none outside this one."
a("fig5a-kw-age-by-sex-regions",None,[NORM,GLMD,MASK],True,None,Q+"which mask was used in the voxel-wise models.")
a("fig5b-cbf-age-by-sex-clusters",None,[NORM,GLMD])
a("fig5c-att-age-by-sex-clusters",None,[NORM,GLMD,"AAL has no posterior temporal label. The lateral temporal labels behind y = -35 mm are used, a choice made here. No cluster of the claimed sign exists anywhere, so it cannot change the outcome."],None,None,Q+"what is the sign of the contrast behind Figure 5C.")
a("supp1f-kw-cbf-negative-8-61",m(-0.421,-0.449,-0.548,-0.496,-0.496),[NORM,REGR])
a("supp1f-kw-cbf-none-62-92",None,[NORM,REGR,"Assumed all voxels and all AAL labels for the regions, as the Methods name no restriction. Other readings of the regions find one to three significant regions."],True,None,Q+"were the AAL regions limited to gray matter voxels.")
a("supp1f-kw-att-negative-8-61",m(-0.027,-0.0234,-0.0322),[NORM,REGR,"Assumed sex as the only covariate, as the Discussion and the legend of Supplementary file 1f say. The Results say that race was a covariate in the following analyses."],True,None,Q+"was race a covariate in these regressions.")
a("supp1f-kw-att-negative-62-92",m(-0.0705,-0.0672,-0.0712,-0.0556,-0.0484,-0.0547,-0.0442,-0.0522,-0.0636,-0.072,-0.0689),[NORM,REGR])
assert list(A)==list(RES)
out=[]
for i,(me,dev,asu,seed,ex) in A.items():
    o,t=RES[i].split(".** ",1)
    d=dict(claim=i,outcome=o.replace(" ","_"),notebook=NB,output="claim:"+i)
    if me is not None: d["measured"]=me
    d["notes"]=(t+" "+ex).strip();d["deviations"]=dev
    if asu: d["assumed"]=True
    if seed is not None: d["seed_sensitive"]=seed
    out.append(d)
V=["1.0.0","1.0.1"]
def f(kind,about,st,sev=None,tag=None):
    d=dict(kind=kind,about=about)
    if sev: d["severity"]=sev
    d["statement"]=st
    if tag: d.update(notebook=NB,output=tag)
    if about=="data": d["versions"]=V
    return d
F=[
f("other","data","Ten of the 186 participants are repeat scans of others. sub-169 to sub-186 are 18 scans of 8 persons (169 and 170, 171 and 172, 173 and 174, 175 and 176, 177 and 178, 179 and 180, 181 and 182, and 183 to 186). Within each group the T1w file is the same byte for byte, and age, sex, race and intracranial volume are the same. M0 images correlate at 0.978 or more with the first scan of the group, and at most at 0.944 between different persons. The kw maps differ, so these are separate scans. The dataset holds 176 persons, where the paper reports 186 participants, and no file says that scans repeat. An analysis that counts each subject as a person counts some of them two to four times.","critical","finding-repeat-scans"),
f("metadata_error","data","In 14 subjects (021, 030 to 035, 096, 165, 171, 172, 174, 177 and 178) the header of the M0 image places it 18 to 101 mm away from the kw, CBF and ATT maps of the same scan. By voxel index the brains match, with map slice k on M0 slice k + 1, as in the other 172 subjects. Software that aligns images by their headers puts M0 in the wrong place for these subjects.","major","finding-m0-header"),
f("metadata_insufficient","data","Race code 0 is used for 6 subjects (030 to 035) and is not defined. dataset_description.json lists 1 White, 2 Latinx, 3 African American and 4 Asian. Against the paper's counts, the six would be 2 White, 1 African American and 3 Asian participants.","minor","finding-race-zero"),
f("selection_undocumented","data","kw is cut at exactly 200 per minute, which no file says. 104 scans have voxels at that value, up to 15.5% of the brain in sub-095. sub-021 alone is not cut, with a maximum of 254.6 and 29% of its voxels above 200.","minor","finding-kw-ceiling"),
f("metadata_insufficient","data","The maps of sub-001 to sub-005 have voxels of 3.75 mm in plane, where the paper gives 3.5 mm for all. The T1w images are skull-stripped and no file says so. Age, sex, race and intracranial volume are in MATLAB files for each subject, with no participants.tsv.","minor","finding-metadata"),
f("methods_unavailable","paper","The settings of the MARS models are not given, and the selected models depend on them. Questions for the authors. Which SAS procedure was used, and with what largest number of basis functions and penalty. Does \"10-fold generalized cross-validation\" mean 10-fold cross-validation or the GCV criterion. Was race a candidate of MARS or always in the model, and how were the participants of race code 0 treated. Did the refit hold a sex main effect beside the age x sex term."),
f("methods_unavailable","paper","The regions are not defined. The AAL template has no white matter and no gray matter region, and the labels that form the lobes and the medial temporal lobe are not listed. The paper does not say whether regions were limited to gray matter voxels. Questions for the authors, which labels and tissue thresholds were used."),
f("methods_unavailable","paper","The voxel-wise models have no stated mask, smoothing or connectivity for the clusters, and the origin of the locations in Supplementary file 1d and 1e is not given. Read as mm from the corner of the 2 mm MNI grid, they fall in or beside the regions they name. Questions for the authors, which mask and connectivity were used."),
f("methods_unavailable","paper","The unit of the one-way ANOVA between the sexes in each age group is not given. The printed p < 0.001 is reached on voxels of the average maps and not on participants, where p is 0.001 to 0.018 for CBF, 0.011 for kw in the oldest group and 0.009, 0.31 and 0.10 for ATT. Question for the authors, was the test run on voxels."),
f("methods_unavailable","paper","For Figure 3-figure supplement 1 the paper does not say which voxels the distributions hold, nor how the signals and the tissue R1b entered the simulation with a longer ATT. Questions for the authors, were voxels pooled over participants, and were the measured signals used."),
f("paper_inconsistency","paper","Supplementary file 1e and Figure 5C report that ATT lengthens faster with age in males. The paper's whole-brain means show the opposite, with males longer than females by 105.6 ms in the youngest group, 49.5 ms in the middle and 58.6 ms in the oldest. In the dataset the age x sex effect on ATT is significant in the same regions with the opposite sign. Question for the authors, is the sign of this contrast reversed."),
f("paper_inconsistency","paper","The Results give the age groups as 36 to 61 and 62 to 92 years with 55 and 75 participants, and the legend of Figure 3 gives 36 to 63 years for the middle group with 56. The printed means equal those of the legend's groups, with 64 to 92 years for the oldest."),
f("paper_inconsistency","paper","In Supplementary file 1a and 1b the confidence intervals of three female slopes are centred on the male slope. Parietal kw has -0.33 with an interval of -0.76 to -0.3, hippocampal kw has -0.12 with -0.43 to -0.09, and hippocampal CBF has -0.17 with -0.34 to -0.19, which does not hold the slope."),
]
rec=dict(schema_version=3,id="shao-2024-01",datasets=[dict(archive="openneuro",id="ds005529",version="1.0.1",doi="10.18112/openneuro.ds005529.v1.0.1",relation="primary")],paper="doi:10.7554/elife.96155",date=__import__("datetime").date(2027,1,2),entry="shao-2024",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-21"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53273675616")),
 inputs=[dict(what="The AAL atlas for SPM12 (Methods, \"AAL template\"), which defines the regions. The site gives no versioned copy. bbb.py checks SHA-256 1a2817b2745ceae8e92f97a82b8a8390965d8b636dd890348de7c908da18975b.",source="https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz"),
  dict(what="The tissue priors of SPM12 (tpm/TPM.nii), the target of the paper's normalization and the priors of its segmentation. bbb.py checks their SHA-256.",source="https://github.com/spm/spm12 at commit 3085dac00ac804adb190a7e82c6ef11866c8af02")],
 outcomes=out,findings=F)
class D(yaml.SafeDumper):pass
D.ignore_aliases=lambda *a:True
s=yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True,default_flow_style=False)
assert not re.search("—|–|rather",s)
open("attempts/shao-2024-01.yaml","w").write(s)
import json,jsonschema
jsonschema.validate(json.loads(json.dumps(yaml.safe_load(s),default=str)),json.load(open("schemas/attempt.schema.json")))
print("valid",len(out),len(F))
E
. v/bin/activate; python attempt.py; grep -n "AAL\|[Aa]utomated [Aa]nat" paper/*.txt | cut -c1-50 | head -3; grep -o -E ".{120}AAL.{80}" paper/*.txt | head -2; python3 -c "import jsonschema"
```

```
Installed kernelspec registry-shao-2024 in executed/shao-2024/.venv/share/jupyter/kernels/registry-shao-2024
0 error(s)
pass  reproduce_shao_2024.ipynb  (2591 s)

real	43m32.235s
user	156m18.227s
sys	3m22.211s
Sat Jan  2 11:42:27 UTC 2027
total 2516
drwxr-xr-x 3 runner runner    4096 Jan  2 11:42 .
drwxr-xr-x 3 runner runner    4096 Jan  2 10:59 ..
-rw-r--r-- 1 runner runner     313 Jan  2 11:42 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  2 10:59 .venv
-rw-r--r-- 1 runner runner 2552379 Jan  2 11:42 reproduce_shao_2024.ipynb
-rw-r--r-- 1 runner runner     167 Jan  2 11:42 result.json
```

Result: not kept, because it reads the paper's text.

**Agent**

The full run passed in 43 minutes. Next I compare its output with the run the conclusions were written from, and pull out every plot.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/quotes "AAL template"//' attempt.py; cat > ex.py <<'E'
import nbformat,base64,os,shutil,io
nb=nbformat.read("executed/shao-2024/reproduce_shao_2024.ipynb",4)
os.makedirs("xf",exist_ok=True);k=0;t=[];err=0
for c in nb.cells:
    if c.cell_type!="code":continue
    tag=(c.metadata.get("tags") or ["x"])[0];t.append(f"\n@@@@ {c.metadata.get('tags','') if c.metadata.get('tags') else ''} {c.id}")
    for o in c.outputs:
        if o.output_type=="stream": t.append(o.text.rstrip("\n"))
        if o.output_type=="error": err+=1
        if o.get("data",{}).get("image/png"):
            open(f"xf/{k:02d}_{tag.replace(':','_')}.png","wb").write(base64.b64decode(o.data["image/png"]));k+=1
open("run1_out.txt","w").write("\n".join(t));print(k,"plots",err,"errors")
from PIL import Image
fs=sorted(os.listdir("xf"));
for a in range(0,len(fs),12):
    W=1500;y=0;ims=[Image.open("xf/"+f).convert("RGB") for f in fs[a:a+12]]
    rows=[];
    for i in range(0,len(ims),2):
        p=[im.resize((int(W/2-10),int(im.height*(W/2-10)/im.width))) if im.width>W/2-10 else im for im in ims[i:i+2]];rows.append(p)
    H=sum(max(q.height for q in p)+8 for p in rows);S=Image.new("RGB",(W,H),"white")
    for p in rows:
        for j,q in enumerate(p): S.paste(q,(int(j*W/2),y))
        y+=max(q.height for q in p)+8
    S.save(f"xm{a//12}.png")
E
python ex.py; ls xm*; diff <(grep -v "SLOW\|^$" dev2.txt | sed 's/in [0-9.]* min//') <(grep -v "^$" run1_out.txt| sed 's/in [0-9.]* min//') | cut -c1-230
```

```
42 plots 0 errors
xm0.png
xm1.png
xm2.png
xm3.png
96a97
> files that differ between versions 1.0.0 and 1.0.1: ['CHANGES', 'README', 'dataset_description.json'] | so every problem shown here is in both versions
98c99
< 0 MARS fits on 186 scans and 0 on 176 scans, one per person (the first), 
---
> 2040 MARS fits on 186 scans and 576 on 176 scans, one per person (the first), 
195c196
< single knot with the least residual, step B form: 14 years
---
> single knot with the least residual, step B form: 14 years | residual relative to the least, by knot: {14: 1.0, 20: 1.0067, 25: 1.0129, 30: 1.0094, 36: 1.0065, 40: 1.0104, 45: 1.0227, 50: 1.0401, 60: 1.1024} | largest from 14 to
1141c1142
< run time 3 min
---
> run time 43 min
Shell cwd was reset to
```

**Agent**

The clean run gives exactly the same numbers as the run I wrote the conclusions from. Now I'm looking at every plot in the executed copy.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/xm0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/xm1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/xm2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/xm3.png"
}
```

Result: no output.

**Agent**

All 42 plots are readable and agree with the printed numbers. Now the handover and the final checks.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/(Methods, \\"AAL template\\")/(Methods, \\"Automated Anatomical Atlas (AAL) template\\")/' attempt.py; python attempt.py; deactivate
cd  grep -n "tempfile\|tarfile" entries/shao-2024/bbb.py; grep -n -A2 "Automated" attempts/shao-2024-01.yaml | head
python tools/entry.py handover entries/shao-2024; python tools/entry.py check entries/shao-2024; python tools/entry.py run entries/shao-2024 | tail -3; ls -la executed/shao-2024/handover; git check-ignore executed entries/shao-2024/__pycache__; git status --short | grep -v "^?? \."
python - <<'E'
import yaml,re,glob,collections
d=yaml.safe_load(open("attempts/shao-2024-01.yaml"));print(collections.Counter(o["outcome"] for o in d["outcomes"]), sum(o.get("assumed",False) for o in d["outcomes"]), sum(o.get("seed_sensitive",False) for o in d["outcomes"]))
import subprocess
out=open("/tmp/claude-1001/w/run1_out.txt").read()
t=out[out.index("same_at_all_seeds"):]
m=dict(re.findall(r"^\s*(\S+)\s+(reproduced|partially_reproduced|not_reproduced)\s",t,re.M))
print(len(m),[o["claim"] for o in d["outcomes"] if m.get(o["claim"])!=o["outcome"]])
c={x["id"]:len(x.get("expected",[])) for x in yaml.safe_load(open("claims/shao-2024.yaml"))["claims"]}
for o in d["outcomes"]:
    n=o.get("measured");k=0 if n is None else len(n) if isinstance(n,list) else 1
    if k!=c[o["claim"]]: print("measured",o["claim"],k,c[o["claim"]])
for f in ["entries/shao-2024/README.md","entries/shao-2024/bbb.py","entries/shao-2024/claims.py","attempts/shao-2024-01.yaml","entries/shao-2024/entry.yaml"]:
    s=open(f).read();print(f,re.findall("—|–|rather",s),s.count("TODO"))
E
sed -n 1,60p attempts/shao-2024-01.yaml; date -u; ls tools/*valid* tests 2>/dev/null | head
```

```
valid 39 13
28:import tarfile
29:import tempfile
114:    t = tarfile.open(fileobj=io.BytesIO(b))
276:    G, out, old = _G, [], tempfile.tempdir
277:    with tempfile.TemporaryDirectory() as tmp:
278:        tempfile.tempdir = tmp
322:            tempfile.tempdir = old
24:- what: The AAL atlas for SPM12 (Methods, "Automated Anatomical Atlas (AAL) template"), which defines
25-    the regions. The site gives no versioned copy. bbb.py checks SHA-256 1a2817b2745ceae8e92f97a82b8a8390965d8b636dd890348de7c908da18975b.
26-  source: https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz
wrote executed/shao-2024/handover
0 error(s)
pass  reproduce_shao_2024.ipynb  (2591 s, reused)
reused the executed copies of 2027-01-02 11:42 UTC: nothing the run reads has changed since (hash db92e257a5bd). Nothing was executed and no environment was built; --fresh runs it again.
total 2600
drwxr-xr-x 2 runner runner    4096 Jan  2 11:44 .
drwxr-xr-x 4 runner runner    4096 Jan  2 11:43 ..
-rw-r--r-- 1 runner runner   31368 Jan  2 11:43 bbb.py
-rw-r--r-- 1 runner runner   19536 Jan  2 11:43 claims.py
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la scripts; cd $TMPDIR/w; python3 - <<'E'
s=open("attempt.py").read()
a='a("supp1a-regional-kw-decline-onset-varies",None,B,None,False)'
assert s.count(a)==1
open("attempt.py","w").write(s.replace(a,a[:-1]+',"No measured values are listed, because the threshold ages were put in and only the slopes were measured.")'))
E
v/bin/python attempt.py; cd - >/dev/null; python tools/entry.py check entries/shao-2024; python - <<'E'
import nbformat
nb=nbformat.read("executed/shao-2024/handover/reproduce_shao_2024.ipynb",4);s="\n".join(c.source for c in nb.cells);print("Result: in handover:",s.count("**Result"), "| outcome table:", "### Outcomes" in s)
E
(timeout 600 python -m pytest -q tests 2>&1 | tail -5); date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  2 08:43 scripts
valid 39 13
0 error(s)
Result: in handover: 0 | outcome table: False
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python: No module named pytest
Sat Jan  2 11:44:54 UTC 2027
```

**Agent**

The attempt on Shao et al. (2024) is finished: all 39 claims were tested and none is blocked. 18 are reproduced, 18 partially reproduced and 3 not reproduced. The entry is locked, its clean run passed, `tools/entry.py check` gives 0 errors, and the handover is built. Nothing is committed or pushed.

## 1. Outcomes

`A` means the outcome rests on an assumption. `S` means it changes with the random seed.

| Claim | Outcome | Key numbers (paper in brackets) |
|---|---|---|
| fig1b-gm-kw-decline-after-62 | partial | -0.82 per year after 62 (-0.82) |
| fig1b-gm-kw-no-sex-difference | **not reproduced** | significant age x sex term in 24 of 24 readings |
| fig1c-gm-att-longer-in-males | partial | +90 ms (83) |
| fig1c-gm-att-rise-after-36 | partial | 5.5 ms per year (5.55) |
| fig1d-gm-cbf-higher-in-females | partial | males -9.3 (-8.9) |
| fig1d-gm-cbf-decline-slows-after-22 | partial | -1.71, then -0.37 (-1.39, -0.39) |
| fig2a-parietal-kw-age-by-sex | partial, A | -0.31 (-0.20) |
| fig2b-temporal-kw-age-by-sex | partial, A | -0.20 (-0.22) |
| fig2c-mtl-kw-age-by-sex | partial, A | -0.15 (-0.15) |
| fig2d-hippocampus-kw-age-by-sex | partial, A | -0.19 (-0.14) |
| fig2e-phg-kw-age-by-sex | partial, A | -0.15 (-0.15) |
| fig2f-hippocampus-cbf-age-by-sex | partial, A, S | -0.10 (-0.10) |
| supp1a-other-regions-kw-no-sex-difference | partial, A, S | 8 of 9 regions; 3 to 8 over seeds |
| supp1a-regional-kw-decline-onset-varies | partial | all five slopes agree, threshold ages do not |
| supp1a-frontal-putamen-amygdala-kw-stable | partial, A, S | 2 of 3 regions |
| fig2-cbf-att-rates-similar-between-sexes | **not reproduced** | 10 of 27 models without an age x sex term |
| supp1b-regional-cbf-lower-in-males | partial | 12 of 12 with the paper's terms put in |
| supp1c-regional-att-longer-in-males | partial | 6 of 6 with the paper's terms put in |
| fig3a, fig3b, fig3c group means (3 claims) | reproduced | equal the printed means |
| fig3-att-longer-males-by-age-group | reproduced, A | 8.7, 3.7, 4.0% (8.6, 3.7, 3.9) |
| fig3-cbf-lower-males-by-age-group | reproduced | -15.0, -14.2, -19.6% (-14.8, -14.3, -19.4) |
| fig3-kw-lower-older-males | reproduced | -14.7% (-14.7) |
| fig3-kw-similar-young-middle-aged | reproduced | -0.9 and -1.2% |
| discussion-male-kw-decline-18pct | reproduced | 18.9, 16.7 or 17.8%, by reading |
| figs3-1ab-older-kw-distribution | reproduced, A | mean kw 115 in females, 98 in males |
| figs3-1c-kw-difference-not-from-att | reproduced, A | 115 rises to 125 |
| fig4a, fig4b, fig4c age effects (3 claims) | reproduced | 6 of 6 regions; 110 and 101 of 110 atlas regions |
| fig4-kw-decrease-with-cbf-att-change | partial | CBF 99.9%, ATT 39% of voxels |
| fig5a-kw-age-by-sex-regions | reproduced, A | 3 of 3 regions |
| fig5b-cbf-age-by-sex-clusters | reproduced | 3 of 3 regions |
| fig5c-att-age-by-sex-clusters | **not reproduced** | same regions, opposite sign |
| supp1f-kw-cbf-negative-8-61 | partial | 4 of 5; putamen p = 0.07 |
| supp1f-kw-cbf-none-62-92 | reproduced, A | 0 of 14 significant |
| supp1f-kw-att-negative-8-61 | reproduced, A | 3 of 3 |
| supp1f-kw-att-negative-62-92 | reproduced | 11 of 11 |

- **Partial outcomes on the regional models:** the effects match once the paper's terms and threshold ages are put in, but MARS (the spline method) does not choose those models by itself. When the paper's gray matter models are the truth, this code recovers them in at most 7 of 40 made-up data sets, so these outcomes say little against the paper.
- **Similar CBF and ATT rates:** this failure is probably caused by the test. MARS also finds false age x sex terms in 17 to 29 of 40 made-up data sets that have none.

## 2. Dataset, assumptions and questions

**Problems in the dataset (both published versions)**
- **Critical:** sub-169 to sub-186 are 18 scans of 8 persons, so there are 176 persons, not 186.
- **Major:** in 14 subjects the M0 header places the image 18 to 101 mm away from the maps.
- **Minor:**
  - Race code 0 is undefined (6 subjects).
  - kw is cut at 200 without a note (104 scans).
  - Five scans have 3.75 mm voxels.
  - The T1w images are skull-stripped without a note, and there is no `participants.tsv`.

**Main assumptions**
- The refit has no added sex main effect.
- Model size is chosen by 10-fold cross-validation, with race always in the model.
- The ATT comparison by age group was run on voxels.
- The voxel-wise mask is the voxels covered in more than half of the scans.
- The perfusion signal ratio can be recovered from the kw and ATT maps.

**Questions for the paper's authors**
- Which MARS procedure and settings were used, and was sex a main effect in the refit?
- How was race coded, and how were the code 0 participants treated?
- Which atlas labels, tissue thresholds and voxel-wise mask were used?
- Was the ANOVA run on participants or voxels? The printed p < 0.001 is not reached on participants.
- Which voxels do the distributions in Figure 3-figure supplement 1 hold, and were measured signals used in its simulation?
- Is the sign in Figure 5C reversed? The paper's own means show the male excess in ATT shrinking from 105.6 to 58.6 ms with age.

No question was asked of a reader.

## 3. Protocol points

1. **Software that cannot be installed:** it is unclear when a substitute is a deviation and when the claim is `not_runnable`. I replaced SPM12 with ANTs and SPM12's own tissue priors, and recorded a deviation.
2. **Atlas and priors:** it is unclear whether such tools make a claim `with_inputs`. I left the claims as `dataset` and listed both under `inputs`.
3. **Inputs without a version:** the AAL atlas has no DOI or commit. I pinned it by checksum.
4. **supp1b and supp1c:** the criterion lets the fixed model stand in, while the method block caps it at partial. I applied the cap.
5. **`assumed`:** it is unclear whether to set it when one reading is enough to match but others disagree. I set it where the outcome depends on the choice.
6. **Criteria that a true finding would rarely meet:** nothing asks for a check of this. I added the simulation above.
7. **Repeat scans:** "count each recording once" does not cover two scans of one person. I kept all 186, as the paper did, and showed most results with one scan per person.
8. **`measured`:** nothing says what to give when the threshold was put in by hand. I gave the age MARS chose, and left the list out for supp1a-regional-kw-decline-onset-varies.
9. **File ids:** listing 1,488 of them is impractical. I printed one subject's ids and a checksum over all.

## 4. Runtime and failures

- The clean run took 43 minutes, mostly normalization, and matched my development run exactly. I looked at all 42 plots in the executed copy.
- In early attempts some normalizations failed or were wrong. After fixes, all 186 passed the checks.
- I could not read Shao et al. (2019), which holds the kw model's equations, so I derived the model from the Methods' description.
- The repository's own tests were not run, because `pytest` is not installed here.

## End of run

115 turns, 174 minutes, $11.18 at API prices, result: success.
