# cera-2014 · author · run 53056015368

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper docs docs/archives entries tools claims
```

```
<persisted-output>
Output too large (73.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6b4363b-f37a-4bcf-a8a9-19af81a6c997/tool-results/bsmboj9nz.txt

Preview (first 2KB):
Thu Dec 31 23:41:23 UTC 2026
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
cat claims/cera-2014.yaml; cat docs/archives/openneuro.md; ls -la paper
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6b4363b-f37a-4bcf-a8a9-19af81a6c997/tool-results/b1j9tf20b.txt

Preview (first 2KB):
# Claims for Cera, Tartaro & Sensi (2014), "Modafinil Alters Intrinsic Functional Connectivity of the
# Right Posterior Insula: A Pharmacological Resting State fMRI Study", PLoS ONE 9(9), e107145.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC4169531, JATS flattened to text),
# main text, Methods, Tables 1 and 2, figure legends. Both supplementary files were read. S001 is the
# CONSORT checklist. S002 (Protocol S1, in Italian, scanned) is the 2009 study protocol and
# ethics approval. It has no seed analysis and fixes no detail left open below.
# No PDF of the article was supplied, so the figures were read from their legends only.
# The Methods send the reader to the original study (their reference 14, Esposito et al. 2013, PLoS
# ONE 8(7), e69224) for the study group, design and acquisition. Its Methods were read online for
# those details alone, and are cited below as "original study".
#
# CODE. The paper links none. The analysis was made in BrainVoyager QX 2.3.
#
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md | head -c 40000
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
sed -n 25,330p docs/protocol.md | head -c 29000
```

```
comes from the paper. Where the paper leaves a method open, the choice made is
stated as an assumption, and the outcome is marked as resting on it.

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

[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,2000p docs/protocol.md | tail -c +29001 | head -c 29000
```

```
ith its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
`executed/<name>/` and confirm the conclusions still match the numbers: counts
near a threshold can move when a random split changes.

`run` keeps a stamp of what it ran from beside the executed copies in
`executed/<name>/`. When nothing it reads has changed since (the entry's files,
which name its Python and its datasets' versions), `run` and `all` reuse those
copies, say so, and execute nothing; `--fresh` executes all the same. A run of
yours starts with the executed copies of the entry as it is, when a run of it
was kept, so a session that changes nothing in the entry need not run it
again. Any edit to the entry makes the next `run` a real one.

### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,2000p docs/protocol.md | tail -c +58001
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 28000 claims/cera-2014.yaml
```

```
# Claims for Cera, Tartaro & Sensi (2014), "Modafinil Alters Intrinsic Functional Connectivity of the
# Right Posterior Insula: A Pharmacological Resting State fMRI Study", PLoS ONE 9(9), e107145.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC4169531, JATS flattened to text),
# main text, Methods, Tables 1 and 2, figure legends. Both supplementary files were read. S001 is the
# CONSORT checklist. S002 (Protocol S1, in Italian, scanned) is the 2009 study protocol and
# ethics approval. It has no seed analysis and fixes no detail left open below.
# No PDF of the article was supplied, so the figures were read from their legends only.
# The Methods send the reader to the original study (their reference 14, Esposito et al. 2013, PLoS
# ONE 8(7), e69224) for the study group, design and acquisition. Its Methods were read online for
# those details alone, and are cited below as "original study".
#
# CODE. The paper links none. The analysis was made in BrainVoyager QX 2.3.
#
# WHAT WAS SEEN OF THE DATASET. Title and description, and, from the registry's own index
# (targets/openneuro.json), its counts of subjects (26), sessions (pre, post) and files by type. No
# data, participants table, README or sidecar was opened. No criterion uses the counts.
#
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/cera-2014.yaml;  cat docs/archives/openneuro.md; ls -laR paper | head -40
```

```
antity: putamen R, mean y
    value: 9
    tolerance: 6
    unit: mm (Talairach)
  - quantity: putamen R, mean z
    value: 1.1
    tolerance: 6
    unit: mm (Talairach)
  - quantity: putamen R, cluster size
    value: 197
    tolerance: 19.7
    unit: voxels of 1 mm
  - quantity: precuneus R, mean x
    value: 18.1
    tolerance: 6
    unit: mm (Talairach)
  - quantity: precuneus R, mean y
    value: -55.9
    tolerance: 6
    unit: mm (Talairach)
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,2000p docs/protocol.md > $TMPDIR/p.md; grep -n "When the readings give different outcomes" $TMPDIR/p.md; grep -n "^### 5. Record the attempt" $TMPDIR/p.md; awk 'NR>=300 && /When the readings give different outcomes/{f=1} f' $TMPDIR/p.md | awk '/^### 5. Record the attempt/{exit} {print}' | head -c 28000
```

```
306:   - When the readings give different outcomes, or the paper does not settle
479:### 5. Record the attempt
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
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | sed -n '/ntroduction/,$p' | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls entries tools claims docs docs/archives; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat entries/fouke-2025/README.md; head -c 9000 attempts/fouke-2025-01.yaml; ls papers/datasets | head; cat papers/datasets/cera-2014.yaml; nproc; free -g; df -h . $TMPDIR
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6b4363b-f37a-4bcf-a8a9-19af81a6c997/tool-results/bh8nl1js1.txt

Preview (first 2KB):
claims:
abadchi-2020.yaml
abramson-2023.yaml
adams-2017.yaml
aerts-2018.yaml
agarwal-2018.yaml
aimon-2019.yaml
aksenov-2026.yaml
alagapan-2016.yaml
alasfour-2024.yaml
alatorre-cruz-2022.yaml
ali-2023.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
aminoff-2015.yaml
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls entries | tail -5; ls -R entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat entries/fouke-2025/README.md; cat papers/datasets/cera-2014.yaml; nproc; free -g; df -h . $TMPDIR; ls schemas
```

```
Thu Dec 31 23:41:34 UTC 2026
zhu-2022
zhu-2023
zhu-2026
zhuang-2025
zynudheen-2026
entries/fouke-2025:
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
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 14000 attempts/fouke-2025-01.yaml; tail -c 6000 attempts/fouke-2025-01.yaml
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
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json
q='{ snapshot(datasetId: "ds000133", tag: "00001") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
s=r["data"]["snapshot"]; print(s["description"])
fs=[f for f in s["files"] if not f["directory"]]
print(len(fs), sum(f["size"] for f in fs)/1e9)
for f in fs:
    if f["size"]<20000 and not f["filename"].startswith("sub-"):
        print("==",f["filename"],f["size"],f["id"]); print(requests.get(f["urls"][0]).text[:6000])
for f in fs: print(f["filename"],f["size"],f["annexed"])
E
python3 -c "import requests" ; python3 $TMPDIR/ls.py | head -330; curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds000133\"){snapshots{tag created}}}"}'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.12 v && uv pip install -q --python v/bin/python requests nibabel numpy scipy pandas matplotlib nilearn antspyx fsspec aiohttp nbformat 2>&1 | tail -3; v/bin/python -I ls.py | head -330
```

```
{'Name': 'Modafinil alters intrinsic functional connectivity of the right posterior insula: a pharmacological resting state fMRI study', 'ReferencesAndLinks': ['http://journals.plos.org/plosone/article?id=10.1371/journal.pone.0107145'], 'HowToAcknowledge': None}
635 2.844323588
== CHANGES 35 ef9e29aa51629940c5bbcb760bd9e6db6417ca00
1.0.0 20160411
	- Initial Release


== README 1024 aa96187d8efb2bc54a333c795963d3f75f521bab
This dataset was obtained from the OpenfMRI project (http://www.openfmri.org).

Accession #: ds000133
Description: Modafinil alters intrinsic functional connectivity of the right posterior insula: a pharmacological resting state fMRI study

Please cite the following references if you use these data:

	http://journals.plos.org/plosone/article?id=10.1371/journal.pone.0107145

mriqc (https://pypi.python.org/pypi/mriqc) was run during OpenfMRI curation on
this dataset and the outputs are included in the derivatives/mriqc directory.

[... 317 more lines not kept]
```

**Agent**

The dataset holds all 26 subjects (13 per group) with pre and post sessions. Next I'm surveying every image header and checking for duplicate files.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > hdr.py <<'E'
import requests,json,collections,gzip,io,struct
from concurrent.futures import ThreadPoolExecutor
import nibabel as nib,fsspec,zlib,re
q='{ snapshot(datasetId: "ds000133", tag: "00001") { files(recursive: true) { filename size annexed directory id urls } } }'
fs=[f for f in requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()["data"]["snapshot"]["files"] if not f["directory"]]
json.dump(fs,open("files.json","w"))
c=collections.Counter(re.sub(r"\d\d+","N",f["filename"]) for f in fs)
for k,v in c.items(): print(v,k)
n=[f for f in fs if f["filename"].endswith(".nii.gz")]
ids=collections.defaultdict(list)
for f in n: ids[f["id"]].append(f["filename"])
print("DUP",[v for v in ids.values() if len(v)>1])
def h(f):
    r=requests.get(f["urls"][0],headers={"Range":"bytes=0-4000"},stream=True)
    b=r.raw.read(4000)
    d=zlib.decompressobj(31).decompress(b)[:348]
    H=nib.Nifti1Header.from_fileobj(io.BytesIO(d),check=False)
    return f["filename"],H.get_data_shape(),tuple(round(float(x),3) for x in H["pixdim"][:5]),int(H["sform_code"]),int(H["qform_code"]),"".join(nib.aff2axcodes(H.get_best_affine())),H["descrip"].item(),H.get_xyzt_units(),H.get_data_dtype(),H.get_slope_inter(),int(H['slice_code']),H["srow_x"].round(2).tolist()
with ThreadPoolExecutor(16) as ex: R=list(ex.map(h,n))
g=collections.defaultdict(list)
for r in R: g[str((("bold" if "bold" in r[0] else "T1"),)+r[1:-1])].append(r[0])
for k,v in g.items(): print(len(v),k,v[:4])
for r in R[:8]:print(r)
E
v/bin/python -I hdr.py
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6b4363b-f37a-4bcf-a8a9-19af81a6c997/tool-results/bkfvcnt2t.txt

Preview (first 2KB):
1 CHANGES
1 README
1 dataset_description.json
1 .gitattributes
1 T1w.json
1 participants.tsv
1 task-rest_bold.json
78 sub-N/ses-pre/func/sub-N_ses-pre_task-rest_run-N_bold.json
78 sub-N/ses-pre/func/sub-N_ses-pre_task-rest_run-N_bold.nii.gz
26 sub-N/ses-pre/anat/sub-N_ses-pre_T1w.json
26 sub-N/ses-pre/anat/sub-N_ses-pre_T1w.nii.gz
78 sub-N/ses-post/func/sub-N_ses-post_task-rest_run-N_bold.json
78 sub-N/ses-post/func/sub-N_ses-post_task-rest_run-N_bold.nii.gz
25 sub-N/ses-post/anat/sub-N_ses-post_T1w.json
25 sub-N/ses-post/anat/sub-N_ses-post_T1w.nii.gz
1 derivatives/mriqc/aMRIQC.csv
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/for r in R\[:8\]:print(r)/pass/; s/r\[1:-1\]/(r[1],r[2],r[3],r[4],r[5],r[6],r[7],r[10])/; s/^for k,v in c.items.*$//' hdr.py && cat >> hdr.py <<'E'
S={f["filename"] for f in fs}
print([f"{s:02d}" for s in range(1,27) if f"sub-{s:02d}/ses-post/anat/sub-{s:02d}_ses-post_T1w.nii.gz" not in S])
for fn in ["sub-01/ses-pre/func/sub-01_ses-pre_task-rest_run-01_bold.json","sub-01/ses-pre/anat/sub-01_ses-pre_T1w.json"]:
    print(requests.get([f for f in fs if f["filename"]==fn][0]["urls"][0]).text)
js=collections.Counter()
def gj(f): return re.sub(r"\s+"," ",requests.get(f["urls"][0]).text)
with ThreadPoolExecutor(16) as ex:
    for t in ex.map(gj,[f for f in fs if f["filename"].endswith("bold.json") and "sub" in f["filename"]]): js[t]+=1
print(len(js)); [print(v,k[:600]) for k,v in js.most_common(5)]
print(requests.get([f for f in fs if f["filename"].endswith("fMRIQC.csv")][0]["urls"][0]).text[:1500])
print([ (f["size"]) for f in fs if f["filename"].endswith("T1w.nii.gz")][:5])
E
v/bin/python -I hdr.py; date -u
```

```
DUP []
120 ('bold', (64, 64, 30, 145), (-1.0, 4.0, 4.0, 4.0, 1.671), 1, 1, 'LAS', b'TE=35;Time=0.000', ('mm', 'sec'), 0) ['sub-26/ses-pre/func/sub-26_ses-pre_task-rest_run-01_bold.nii.gz', 'sub-26/ses-pre/func/sub-26_ses-pre_task-rest_run-02_bold.nii.gz', 'sub-26/ses-pre/func/sub-26_ses-pre_task-rest_run-03_bold.nii.gz', 'sub-26/ses-post/func/sub-26_ses-post_task-rest_run-01_bold.nii.gz']
51 ('T1', (256, 256, 180), (-1.0, 0.977, 0.977, 1.0, 0.008), 1, 1, 'PSR', b'FreeSurfer May 13 2013', ('mm', 'sec'), 0) ['sub-26/ses-pre/anat/sub-26_ses-pre_T1w.nii.gz', 'sub-26/ses-post/anat/sub-26_ses-post_T1w.nii.gz', 'sub-25/ses-pre/anat/sub-25_ses-pre_T1w.nii.gz', 'sub-25/ses-post/anat/sub-25_ses-post_T1w.nii.gz']
15 ('bold', (64, 64, 30, 145), (-1.0, 4.0, 4.0, 4.0, 1.672), 1, 1, 'LAS', b'TE=35;Time=0.000', ('mm', 'sec'), 0) ['sub-24/ses-pre/func/sub-24_ses-pre_task-rest_run-01_bold.nii.gz', 'sub-24/ses-pre/func/sub-24_ses-pre_task-rest_run-02_bold.nii.gz', 'sub-24/ses-pre/func/sub-24_ses-pre_task-rest_run-03_bold.nii.gz', 'sub-24/ses-post/func/sub-24_ses-post_task-rest_run-01_bold.nii.gz']
18 ('bold', (64, 64, 30, 145), (-1.0, 4.0, 4.0, 4.0, 1.67), 1, 1, 'LAS', b'TE=35;Time=0.000', ('mm', 'sec'), 0) ['sub-21/ses-post/func/sub-21_ses-post_task-rest_run-01_bold.nii.gz', 'sub-21/ses-post/func/sub-21_ses-post_task-rest_run-02_bold.nii.gz', 'sub-21/ses-post/func/sub-21_ses-post_task-rest_run-03_bold.nii.gz', 'sub-19/ses-pre/func/sub-19_ses-pre_task-rest_run-01_bold.nii.gz']
3 ('bold', (64, 64, 30, 145), (-1.0, 4.0, 4.0, 4.0, 1.673), 1, 1, 'LAS', b'TE=35;Time=0.000', ('mm', 'sec'), 0) ['sub-05/ses-pre/func/sub-05_ses-pre_task-rest_run-01_bold.nii.gz', 'sub-05/ses-pre/func/sub-05_ses-pre_task-rest_run-02_bold.nii.gz', 'sub-05/ses-pre/func/sub-05_ses-pre_task-rest_run-03_bold.nii.gz']
['08']
{
    "EchoTime": 0.035, 
    "RepetitionTime": 1.67065, 
    "EPIFactor": 39, 
    "PreparationDirection": "Anterior-Posterior", 
    "ScanMode": "MS", 
    "NumberOfEchoes": 1, 
    "ScanOptions
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0069224&type=manuscript" -o esp.xml; ls -la esp.xml; v/bin/python -I - <<'E'
import re
t=re.sub(r"<[^>]+>"," ",open("esp.xml",encoding="utf8",errors="ignore").read()); t=re.sub(r"\s+"," ",t)
i=t.find("1671"); print(t[i-3500:i+5000])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > look.py <<'E'
import json,requests,gzip,io,numpy as np,nibabel as nib
fs={f["filename"]:f for f in json.load(open("files.json"))}
def get(fn): return nib.Nifti1Image.from_bytes(gzip.decompress(requests.get(fs[fn]["urls"][0]).content))
for s,ses,r in [(1,"pre",1),(10,"post",2),(20,"pre",3)]:
    im=get(f"sub-{s:02d}/ses-{ses}/func/sub-{s:02d}_ses-{ses}_task-rest_run-{r:02d}_bold.nii.gz"); d=np.asarray(im.dataobj,np.float32)
    m=d.mean(3); mask=m>m.max()*.25
    g=d[mask].mean(0); print(s,ses,r,mask.sum(),"global first 8 / mean",(g[:8]/g[20:].mean()).round(4))
    # lag of each slice's signal relative to neighbours: cross-spectrum phase in the cardiac/resp band is aliased; use high-variance global
    from scipy.signal import detrend
    ts=np.array([detrend(d[:,:,z][mask[:,:,z]].mean(0)) if mask[:,:,z].sum()>100 else np.zeros(145) for z in range(30)])
    ts/=ts.std(1,keepdims=True)+1e-9
    gl=ts[mask.sum((0,1))>100].mean(0)
    # slice-to-slice correlation by separation
    C=np.corrcoef(ts+1e-9*np.random.default_rng(0).normal(size=ts.shape)); print("corr by slice sep",[round(np.mean([C[i,i+k] for i in range(4,26-k)]),2) for k in range(1,9)])
print(im.affine)
a=get("sub-01/ses-pre/anat/sub-01_ses-pre_T1w.nii.gz"); print(a.affine,a.shape,np.asarray(a.dataobj).max())
E
v/bin/python -I look.py
```

```
1 pre 1 18511 global first 8 / mean [1.0071 1.0008 0.9992 1.0002 0.9993 1.0001 0.9999 1.0001]
corr by slice sep [np.float64(0.67), np.float64(0.52), np.float64(0.6), np.float64(0.54), np.float64(0.53), np.float64(0.55), np.float64(0.47), np.float64(0.5)]
10 post 2 18718 global first 8 / mean [0.9996 0.9979 0.9963 0.9982 0.9972 0.9965 0.9967 0.9965]
corr by slice sep [np.float64(0.84), np.float64(0.72), np.float64(0.73), np.float64(0.71), np.float64(0.66), np.float64(0.63), np.float64(0.61), np.float64(0.59)]
20 pre 3 19733 global first 8 / mean [1.002  0.9993 0.998  0.9965 0.9675 0.9678 0.9997 1.002 ]
corr by slice sep [np.float64(0.94), np.float64(0.92), np.float64(0.9), np.float64(0.89), np.float64(0.87), np.float64(0.85), np.float64(0.83), np.float64(0.81)]
[[-3.99777842e+00  6.07083924e-02  1.18664958e-01  1.25001068e+02]
 [ 4.60408404e-02  3.97078800e+00 -4.80335832e-01 -1.05985229e+02]
 [ 1.25088453e-01  4.78703231e-01  3.96928144e+00 -5.83130188e+01]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.00000000e+00]]
[[ 0.00000000e+00  0.00000000e+00  1.00000000e+00 -8.72050018e+01]
 [-9.76999044e-01 -1.36414880e-03  0.00000000e+00  1.37430298e+02]
 [-1.36414880e-03  9.76999044e-01  0.00000000e+00 -1.37933441e+02]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.00000000e+00]] (256, 256, 180) 3.267701e+06
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > order.py <<'E'
# slice acquisition order from the phase of 0.2-0.29 Hz signals between slices
import json,requests,gzip,numpy as np,nibabel as nib
from concurrent.futures import ProcessPoolExecutor
fs={f["filename"]:f for f in json.load(open("files.json"))}
def cs(fn):
    d=np.asarray(nib.Nifti1Image.from_bytes(gzip.decompress(requests.get(fs[fn]["urls"][0]).content)).dataobj,np.float32)
    m=d.mean(3); mask=m>m.max()*.25
    t=np.arange(145)-72.
    ts=np.array([d[:,:,z][mask[:,:,z]].mean(0) if mask[:,:,z].sum()>150 else np.full(145,np.nan) for z in range(30)])
    ts=ts-ts.mean(1,keepdims=True); ts-=np.outer(ts@t,t)/(t@t); ts/=ts.std(1,keepdims=True)
    F=np.fft.rfft(ts*np.hanning(145),axis=1); f=np.fft.rfftfreq(145,1.671)
    b=(f>.18)&(f<.29); X=np.nan_to_num(F[:,b]); return X@X.conj().T
fn=[f"sub-{s:02d}/ses-{e}/func/sub-{s:02d}_ses-{e}_task-rest_run-01_bold.nii.gz" for s in range(1,27) for e in ("pre",)]
with ProcessPoolExecutor(4) as ex: C=list(ex.map(cs,fn))
C=np.array(C); S=C.sum(0)
f0=.235
print("mean lag (s) of slice z+k vs z")
for k in range(1,11):
    v=[S[z+k,z] for z in range(3,27-k)]; print(k,round(np.angle(sum(v))/(2*np.pi*f0),3), [round(np.angle(x)/(2*np.pi*f0),2) for x in v][:12])
orders={"asc":np.arange(30),"desc":np.arange(30)[::-1]}
def ranks(seq): r=np.empty(30);r[list(seq)]=np.arange(30);return r
orders["int_even_first"]=ranks(list(range(0,30,2))+list(range(1,30,2)))
orders["int_odd_first"]=ranks(list(range(1,30,2))+list(range(0,30,2)))
for st in (3,5,6): orders[f"philips_step{st}"]=ranks([i for o in range(st) for i in range(o,30,st)])
for k,r in list(orders.items()):
    tau=r*1.671/30
    def sc(S,sg): 
        ph=np.exp(1j*2*np.pi*f0*sg*(tau[:,None]-tau[None])); w=np.triu(np.ones((30,30)),1)*(np.abs(np.subtract.outer(range(30),range(30)))<=6)
        return (S*ph*w).real.sum()/(np.abs(S)*w).sum()
    print(k,"sg+",round(sc(S,1),3),"sg-",round(sc(S,-1),3),"n runs best sign-:")
E
v/bin/python -I order.py; for u in http://www.talairach.org/talairach.nii https://www.talairach.org/talairach.nii; do curl -sIL $u | head -5; done; v/bin/python -I - <<'E'
import nilearn,inspect
from nilearn import datasets
import nilearn.datasets.atlas as a
print(nilearn.__version__); import re
print(re.findall(r"https?://[^\"' ]*alairach[^\"' ]*",inspect.getsource(a)))
t=datasets.load_mni152_template(resolution=2); d=t.get_fdata(); print(d.shape,t.affine,(d>0).mean())
import os; print(os.listdir(os.path.dirname(nilearn.__file__)+"/datasets/data"))
E
date -u
```

```
mean lag (s) of slice z+k vs z
1 0.029 [np.float64(0.14), np.float64(0.07), np.float64(0.08), np.float64(0.05), np.float64(-0.02), np.float64(0.1), np.float64(0.05), np.float64(0.1), np.float64(0.01), np.float64(-0.03), np.float64(-0.0), np.float64(0.04)]
2 -0.039 [np.float64(0.13), np.float64(0.14), np.float64(0.11), np.float64(-0.19), np.float64(-0.11), np.float64(-0.09), np.float64(-0.04), np.float64(0.1), np.float64(-0.17), np.float64(-0.12), np.float64(-0.13), np.float64(0.06)]
3 -0.101 [np.float64(0.21), np.float64(-0.02), np.float64(0.05), np.float64(-0.19), np.float64(-0.32), np.float64(-0.08), np.float64(-0.03), np.float64(-0.14), np.float64(-0.2), np.float64(-0.24), np.float64(-0.07), np.float64(0.03)]
4 -0.132 [np.float64(0.22), np.float64(0.03), np.float64(-0.01), np.float64(-0.1), np.float64(-0.38), np.float64(-0.15), np.float64(-0.16), np.float64(-0.15), np.float64(-0.28), np.float64(-0.12), np.float64(-0.01), np.float64(-0.02)]
5 -0.152 [np.float64(0.22), np.float64(0.04), np.float64(-0.33), np.float64(-0.1), np.float64(-0.44), np.float64(-0.46), np.float64(-0.07), np.float64(-0.03), np.float64(-0.12), np.float64(0.06), np.float64(-0.0), np.float64(-0.13)]
6 -0.216 [np.float64(0.29), np.float64(-0.09), np.float64(-0.75), np.float64(0.16), np.float64(-0.58), np.float64(-0.98), np.float64(-0.47), np.float64(0.41), np.float64(0.17), np.float64(0.08), np.float64(-0.36), np.float64(-0.14)]
7 -0.424 [np.float64(0.56), np.float64(0.9), np.float64(1.77), np.float64(-1.95), np.float64(-1.12), np.float64(-1.86), np.float64(2.11), np.float64(0.7), np.float64(1.99), np.float64(-1.99), np.float64(-0.42), np.float64(-0.37)]
8 -1.06 [np.float64(1.64), np.float64(2.01), np.float64(-2.01), np.float64(-2.0), np.float64(-1.75), np.float64(-1.89), np.float64(1.72), np.float64(-1.06), np.float64(-2.1), np.float64(1.74), np.float64(-0.62), np.float64(-0.56)]
9 -1.569 [np.float64(-1.67), np.float64(-2.05), np.float64(-1.99), np.float64(-2.11), np.float64(-1.53), np.float64(
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/cera-2014 && cat > entries/cera-2014/insula_fc.py <<'E'
"""Streaming, preprocessing and group maps for OpenNeuro ds000133 (Cera, Tartaro & Sensi 2014).

Where each parameter comes from is given in brackets.

  [P] [S] [F] [W] [B] [R]  the shared details of claims/cera-2014.yaml, which cite the paper
  [paper: ...]             a passage of the paper, or of the original study it refers to for the
                           acquisition (Esposito et al. 2013, doi:10.1371/journal.pone.0069224)
  [assumption]             a choice the paper leaves open that could matter
  [standard choice]        a choice that is not expected to change an outcome

The paper's analysis was made in BrainVoyager QX 2.3. This module does the same steps with ANTs
(registration, segmentation) and numpy/scipy (everything else).
"""

import gzip
import hashlib
import io
import os
import re
import tempfile
import time
import zlib

os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import nibabel as nib
import numpy as np
import requests
from scipy import ndimage, stats
from scipy.interpolate import CubicSpline

DATASET, TAG = "ds000133", "00001"
API = "https://openneuro.org/crn/graphql"
SEED = zlib.crc32(b"cera-2014/t0-no-group-difference")  # the preprocessing's seed (registration)

SUBJECTS = [f"{i:02d}" for i in range(1, 27)]
SESSIONS = ["pre", "post"]  # T0 and T1 of the paper
RUNS = [1, 2, 3]

# [S] seeds, Talairach mm, and the radius of the sphere
SEEDS = {"AIlh": (-38, 15, -2), "AIrh": (37, 16, 3), "PIlh": (-42, -9, 4), "PIrh": (39, -9, 9)}
SEED_RADIUS = 2.5

# [P] 3 mm voxels, 6 mm FWHM. The box holds the whole brain in Talairach space.
VOX = 3.0
FWHM = 6.0
GRID_X = np.arange(-75, 76, 3.0)
GRID_Y = np.arange(-111, 79, 3.0)
GRID_Z = np.arange(-54, 85, 3.0)
SHAPE = (len(GRID_X), len(GRID_Y), len(GRID_Z))
GRID = np.stack(np.meshgrid(GRID_X, GRID_Y, GRID_Z, indexing="ij"), -1).reshape(-1, 3)

# MNI (FSL/ICBM152) to Talairach, Lancaster et al. 2007, Hum Brain Mapp 28:1194 (doi:10.1002/hbm.20345),
# the "icbm_fsl2tal" matrix of the authors' icbm2tal transform. [P] asks for the conversion to be stated.
MNI2TAL = np.array(
    [
        [0.9464, 0.0034, -0.0026, -1.0680],
        [-0.0083, 0.9479, -0.0580, -1.0239],
        [0.0053, 0.0617, 0.9010, 3.1883],
        [0, 0, 0, 1],
    ]
)
LPS = np.diag([-1.0, -1.0, 1.0, 1.0])

ATLAS_URL = "https://www.talairach.org/talairach.nii"
ATLAS_SHA256 = None  # set below, checked when the atlas is read


# ---------------------------------------------------------------- reading


def _get(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=180)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def list_files():
    """The files of the pinned snapshot: {name: {size, id, urls}}."""
    q = (
        '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
        "{ filename size annexed directory id urls } } }" % (DATASET, TAG)
    )
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    files = r.json()["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def bold_name(sub, ses, run):
    return f"sub-{sub}/ses-{ses}/func/sub-{sub}_ses-{ses}_task-rest_run-{run:02d}_bold.nii.gz"


def t1_name(sub, ses):
    return f"sub-{sub}/ses-{ses}/anat/sub-{sub}_ses-{ses}_T1w.nii.gz"


def read_text(files, name):
    return _get(files[name]["urls"][0]).decode()


def read_nifti(files, name):
    """A NIfTI file of the snapshot, read into memory. Returns the image and the file's checksum."""
    raw = _get(files[name]["urls"][0])
    md5 = hashlib.md5(raw).hexdigest()
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw)), md5


# ---------------------------------------------------------------- atlas


def load_atlas():
    """Talairach Daemon labels [R], at the voxel each 3 mm grid point falls in.

    Returns a dict of string arrays over GRID: hemisphere, gyrus (level 3), cell (level 5, the
    Brodmann area or nucleus).
    """
    raw = _get(ATLAS_URL)
    sha = hashlib.sha256(raw).hexdigest()
    if ATLAS_SHA256 and sha != ATLAS_SHA256:
        raise ValueError(f"the atlas has changed: sha256 {sha}")
    img = nib.Nifti1Image.from_bytes(raw)
    text = img.header.extensions[0].get_content().decode("iso-8859-1").strip("\x00")
    lab = [l.split("\t")[1] for l in text.split("\n") if "\t" in l]
    lab = np.array([(l.strip("\r").split(".") + ["*"] * 5)[:5] for l in lab])
    vol = np.asarray(img.dataobj).squeeze().astype(int)
    ijk = np.rint(nib.affines.apply_affine(np.linalg.inv(img.affine), GRID)).astype(int)
    ok = np.all((ijk >= 0) & (ijk < vol.shape), axis=1)
    idx = np.zeros(len(GRID), int)
    idx[ok] = vol[tuple(ijk[ok].T)]
    return {"sha256": sha, "hemisphere": lab[idx, 0], "lobe": lab[idx, 1], "gyrus": lab[idx, 2],
            "tissue": lab[idx, 3], "cell": lab[idx, 4]}


# ---------------------------------------------------------------- anatomy


def _template():
    import ants
    from nilearn import datasets

    t = datasets.load_mni152_template(resolution=2)  # ICBM152 2009a, bundled with nilearn
    m = datasets.load_mni152_brain_mask(resolution=2)
    return ants.from_nibabel(t), ants.from_nibabel(m)


def _n4_2mm(img):
    import ants

    a = ants.from_nibabel(nib.Nifti1Image(np.asarray(img.dataobj, np.float32), img.affine))
    a = ants.resample_image(a, (2, 2, 2), False, 0)
    return ants.n4_bias_field_correction(a, shrink_factor=3)


def _lps(p):
    return p * [-1, -1, 1]


def _apply_points(points_ras, transforms, invert=None):
    """Map points (RAS mm) from the fixed image of a registration to its moving image."""
    import ants
    import pandas as pd

    q = _lps(points_ras)
    df = pd.DataFrame(q, columns=["x", "y", "z"])
    kw = {} if invert is None else {"whichtoinvert": invert}
    out = ants.apply_transforms_to_points(3, df, transforms, **kw)
    return _lps(out[["x", "y", "z"]].to_numpy())


def anatomy(files, sub, ses):
    """Normalization and tissue masks from one T1w image.

    Normalization is an affine and a SyN warp to the ICBM152 template, then the conversion to
    Talairach. The paper's was piecewise affine [deviation, see P].
    """
    import ants

    os.environ["ANTS_RANDOM_SEED"] = str(SEED % (2**31))
    img, md5 = read_nifti(files, t1_name(sub, ses))
    t1 = _n4_2mm(img)
    fixed, fmask = _template()
    reg = ants.registration(fixed=fixed, moving=t1, type_of_transform="SyN", random_seed=SEED % (2**31),
                            outprefix=tempfile.mkdtemp() + "/n")
    mni = nib.affines.apply_affine(np.linalg.inv(MNI2TAL), GRID)
    in_t1 = _apply_points(mni, reg["fwdtransforms"])  # grid point -> T1 (RAS mm)
    # tissue classes: k-means on the brain voxels of the subject's own image [paper: FC analysis,
    # masks "generated by the segmentation process of each subject brain"; method: standard choice]
    bmask = ants.apply_transforms(t1, fmask, reg["invtransforms"], whichtoinvert=[True, False],
                                  interpolator="nearestNeighbor")
    seg = ants.atropos(a=t1, x=bmask, i="kmeans[3]", m="[0.2,1x1x1]", c="[5,0]")["segmentation"]
    seg = seg.to_nibabel()
    sd, sa = np.asarray(seg.dataobj), seg.affine
    prob = {}
    for name, k in (("csf", 1), ("gm", 2), ("wm", 3)):
        f = ndimage.gaussian_filter((np.rint(sd) == k).astype(np.float32), 0.6)
        prob[name] = _sample(f, sa, in_t1, 1)
    t1n = _sample(np.asarray(t1.to_nibabel().dataobj, np.float32), t1.to_nibabel().affine, in_t1, 1)
    r = np.corrcoef(ants.apply_transforms(fixed, t1, reg["fwdtransforms"]).numpy()[fmask.numpy() > 0],
                    fixed.numpy()[fmask.numpy() > 0])[0, 1]
    return {"t1": t1, "bmask": bmask, "in_t1": in_t1, "prob": prob, "t1_norm": t1n, "md5": md5, "r_template": r}


def _sample(vol, affine, pts, order):
    ijk = nib.affines.apply_affine(np.linalg.inv(affine), pts).T
    return ndimage.map_coordinates(vol, ijk, order=order, mode="constant", cval=0.0, prefilter=order > 1)


# ---------------------------------------------------------------- functional runs


def slice_time(d, tr, order):
    """Shift every slice to the middle of the volume, with a cubic spline in time (d: x, y, z, t).

    `order` is "descending", "ascending" or "none". The files do not give the order [assumption].
    """
    if order == "none":
        return d
    n, nt = d.shape[2], d.shape[3]
    rank = np.arange(n) if order == "ascending" else np.arange(n)[::-1]
    t = np.arange(nt)
    out = np.empty_like(d)
    for z in range(n):
        shift = 0.5 - (rank[z] + 0.5) / n  # in volumes; the slice was read at rank/n of the volume
        tq = np.clip(t + shift, 0, nt - 1)
        out[:, :, z] = CubicSpline(t, d[:, :, z], axis=-1)(tq)
    return out


def _rot(rx, ry, rz):
    cx, sx, cy, sy, cz, sz = np.cos(rx), np.sin(rx), np.cos(ry), np.sin(ry), np.cos(rz), np.sin(rz)
    return (np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
            @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]))


def _rigid(p):
    M = np.eye(4)
    M[:3, :3] = _rot(*p[:3])
    M[:3, 3] = p[3:]
    return M


def _params(M):
    R = M[:3, :3]
    ry = np.arcsin(R[0, 2])
    return np.array([np.arctan2(-R[1, 2], R[2, 2]), ry, np.arctan2(-R[0, 1], R[0, 0]), *M[:3, 3]])


class Realigner:
    """Six-parameter least-squares realignment to a reference volume (inverse compositional).

    Works in scanner mm about the centre of the brain. [paper: MRI/fMRI data analysis, "three-dimensional
    motion correction"; the algorithm is a standard choice]
    """

    SMOOTH = 0.6  # voxels, applied to both images for the estimate only

    def __init__(self, ref, affine):
        self.inv = np.linalg.inv(affine)
        ref = ndimage.gaussian_filter(ref, self.SMOOTH)
        self.mask = ref > 0.25 * np.percentile(ref, 99)
        ijk = np.argwhere(self.mask)
        self.xyz = nib.affines.apply_affine(affine, ijk)
        self.c = self.xyz.mean(0)
        self.p = self.xyz - self.c
        g = np.stack(np.gradient(ref), -1)[self.mask] @ self.inv[:3, :3]  # d ref / d mm
        self.r = ref[self.mask]
        x, y, z = self.p.T
        gx, gy, gz = g.T
        J = np.column_stack([gz * y - gy * z, gx * z - gz * x, gy * x - gx * y, gx, gy, gz, self.r])
        self.pinv = np.linalg.pinv(J)

    def fit(self, vol, M, n=6):
        co = ndimage.spline_filter(ndimage.gaussian_filter(vol, self.SMOOTH), order=3, output=np.float32)
        for _ in range(n):
            q = self.p @ M[:3, :3].T + M[:3, 3] + self.c
            v = ndimage.map_coordinates(co, nib.affines.apply_affine(self.inv, q).T, order=3, mode="nearest", prefilter=False)
            v = v * (self.r.mean() / v.mean())
            d = self.pinv @ (v - self.r)
            M = M @ np.linalg.inv(_rigid(d[:6]))
            if np.abs(d[3:6]).max() < 0.002 and np.abs(d[:3]).max() < 5e-5:
                break
        return M


def _seed_weights():
    """[S] weights that average the 3 mm data, interpolated linearly at the 1 mm points of each sphere."""
    r = np.arange(-3, 4)
    b = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3)
    b = b[(b**2).sum(1) <= SEED_RADIUS**2]
    W = {}
    o = np.array([GRID_X[0], GRID_Y[0], GRID_Z[0]])
    for name, c in SEEDS.items():
        w = np.zeros(SHAPE)
        for p in (np.array(c) + b - o) / VOX:
            i = np.floor(p).astype(int)
            f = p - i
            for k in np.ndindex(2, 2, 2):
                w[tuple(i + k)] += np.prod(np.where(k, f, 1 - f))
        W[name] = (w / len(b)).ravel()
    return W


def _z(x):
    x = x - x.mean(0)
    return x / x.std(0)


def seed_maps(Y, nuis, seeds, runs, drop=0):
    """[F] the maps of each reading, for one session.

    Y (time x voxels) is in percent of each run's mean, linearly detrended. nuis is time x 8, seeds
    is time x 4, runs gives the run of each volume. Returns {(F, K): seeds x voxels}.
    F1 is Fisher z of the correlation after the nuisance covariates are regressed out of both time
    courses. F2 is the weight of the z-normalized seed, in percent signal change (BrainVoyager's
    usual scaling of the data; the paper gives no scale [assumption]).
    """
    vol = np.concatenate([np.arange((runs == r).sum()) for r in np.unique(runs)])
    keep = vol >= drop
    Y, nuis, seeds, runs = Y[keep], nuis[keep], seeds[keep], runs[keep]

    def fit(parts):
        y = np.concatenate([Y[p] - Y[p].mean(0) for p in parts])
        n = np.concatenate([_z(nuis[p]) for p in parts])  # z within run; the run's constant is removed
        s = np.concatenate([_z(seeds[p]) for p in parts])
        q, _ = np.linalg.qr(n)
        y = y - q @ (q.T @ y)
        sr = s - q @ (q.T @ s)
        cov = sr.T @ y
        ss = (sr**2).sum(0)[:, None]
        with np.errstate(invalid="ignore", divide="ignore"):
            r = cov / np.sqrt(ss * (y**2).sum(0))
            return np.arctanh(np.clip(r, -0.999999, 0.999999)), cov / ss

    parts = [np.flatnonzero(runs == r) for r in np.unique(runs)]
    z1, b1 = fit([p for p in parts])
    k2 = [fit([p]) for p in parts]
    z2, b2 = np.mean([k[0] for k in k2], 0), np.mean([k[1] for k in k2], 0)
    return {("F1", "K1"): z1, ("F2", "K1"): b1, ("F1", "K2"): z2, ("F2", "K2"): b2}


def slice_spectrum(d, tr):
    """Cross-spectrum between the slices' mean signals at 0.18 to 0.29 Hz (breathing), to tell the slice order."""
    m = d.mean(3)
    mask = m > 0.25 * m.max()
    nt = d.shape[3]
    t = np.arange(nt) - (nt - 1) / 2
    ts = np.zeros((d.shape[2], nt))
    for z in range(d.shape[2]):
        if mask[:, :, z].sum() > 150:
            x = d[:, :, z][mask[:, :, z]].mean(0)
            x = x - x.mean()
            x = x - (x @ t) / (t @ t) * t
            ts[z] = x / x.std()
    F = np.fft.rfft(ts * np.hanning(nt), axis=1)
    f = np.fft.rfftfreq(nt, tr)
    b = (f > 0.18) & (f < 0.29)
    return F[:, b] @ F[:, b].conj().T


def session(files, sub, ses, orders=("descending",), voxels=None):
    """Preprocess one session [P] and return its seed maps and quality measures.

    Steps: slice timing; realignment of the three runs to the first volume of run 1; rigid
    coregistration of the mean image to the session's T1w image; normalization; one cubic
    resampling to the 3 mm Talairach grid; 6 mm smoothing; linear detrending; nuisance regression.
    """
    import ants

    t0 = time.time()
    anat_ses = ses if t1_name(sub, ses) in files else "pre"  # sub-08 has no post T1w image
    A = anatomy(files, sub, anat_ses)
    t_anat = time.time() - t0
    raw, info = [], []
    for run in RUNS:
        img, md5 = read_nifti(files, bold_name(sub, ses, run))
        d = np.asarray(img.dataobj, np.float32)
        raw.append((d, img.affine, float(img.header["pixdim"][4])))
        info.append({"sub": sub, "ses": ses, "run": run, "md5": md5, "shape": d.shape, "tr": raw[-1][2],
                     "data_md5": hashlib.md5(d.tobytes()).hexdigest(),
                     "affine_same": bool(np.allclose(img.affine, raw[0][1])),
                     "first5": (d[..., :5].mean() / d[..., 5:].mean()),
                     "global": d.mean((0, 1, 2)), "spectrum": slice_spectrum(d, raw[-1][2])})
    aff = raw[0][1]
    W = _seed_weights()
    wm, csf = A["prob"]["wm"], A["prob"]["csf"]
    maps, motion, seeds_out = {}, None, {}
    for order in orders:
        st = [slice_time(d, tr, order) for d, _, tr in raw]
        ra = Realigner(st[0][..., 0], aff)
        Ms = []
        for d in st:
            M, L = np.eye(4) if not Ms else Ms[-1][-1], []
            for k in range(d.shape[3]):
                M = ra.fit(d[..., k], M)
                L.append(M)
            Ms.append(L)
        par = np.array([_params(M) for L in Ms for M in L])
        # mean realigned image, for the coregistration
        g = nib.affines.apply_affine(aff, np.argwhere(np.ones(st[0].shape[:3], bool)))
        mean = np.zeros(len(g), np.float32)
        ks = range(0, 145, 12)
        for d, L in zip(st, Ms):
            for k in ks:
                q = (g - ra.c) @ L[k][:3, :3].T + L[k][:3, 3] + ra.c
                mean += _sample(d[..., k], aff, q, 1)
        mean = (mean / (3 * len(ks))).reshape(st[0].shape[:3])
        epi = ants.from_nibabel(nib.Nifti1Image(mean, aff))
        reg = ants.registration(fixed=epi, moving=A["t1"], type_of_transform="Rigid",
                                initial_transform="Identity", random_seed=SEED % (2**31),
                                outprefix=tempfile.mkdtemp() + "/c")
        in_epi = _apply_points(A["in_t1"], reg["fwdtransforms"], [True])  # T1 -> EPI
        shift = np.linalg.norm(in_epi - A["in_t1"], axis=1)
        epi_n = _sample(mean, aff, in_epi, 1)
        Y = []
        for d, L in zip(st, Ms):
            nt = d.shape[3]
            out = np.empty((nt, len(GRID)), np.float32)
            for k in range(nt):
                q = (in_epi - ra.c) @ L[k][:3, :3].T + L[k][:3, 3] + ra.c
                v = _sample(d[..., k], aff, q, 3).reshape(SHAPE)
                out[k] = ndimage.gaussian_filter(v, FWHM / 2.3548 / VOX).ravel()
            t = np.arange(nt) - (nt - 1) / 2
            mu = out.mean(0)
            out -= np.outer(t, (t @ out) / (t @ t)).astype(np.float32)
            with np.errstate(invalid="ignore", divide="ignore"):
                out = (out / mu - 1) * 100
            Y.append(np.nan_to_num(out, nan=0, posinf=0, neginf=0))
        Y = np.concatenate(Y)
        inbrain = epi_n > 0.25 * np.percentile(epi_n[epi_n > 0], 95)
        mw, mc = (wm > 0.9) & inbrain, (csf > 0.9) & inbrain  # [standard choice] voxels of one tissue
        nuis = np.column_stack([Y[:, mw].mean(1), Y[:, mc].mean(1), par])
        S = np.column_stack([Y @ W[s].astype(np.float32) for s in SEEDS])
        runs = np.repeat(RUNS, [d.shape[3] for d in st])
        vox = np.arange(len(GRID)) if voxels is None else voxels
        for drop in (0, 5):
            for key, m in seed_maps(Y[:, vox], nuis, S, runs, drop).items():
                maps[(order, drop) + key] = m.astype(np.float32)
        if motion is None:
            motion = {"params": par, "n_wm": int(mw.sum()), "n_csf": int(mc.sum()), "shift": float(np.median(shift)),
                      "epi_norm": epi_n.astype(np.float32), "inbrain": inbrain,
                      "seed_r": np.corrcoef(S.T), "tsnr_seed": [float(epi_n @ W[s]) for s in SEEDS]}
        del st, Y
    return {"sub": sub, "ses": ses, "anat_ses": anat_ses, "t1_md5": A["md5"], "r_template": A["r_template"],
            "t1_norm": A["t1_norm"].astype(np.float32), "gm": A["prob"]["gm"].astype(np.float32), "maps": maps, "info": info, "seconds": time.time() - t0,
            "seconds_anat": t_anat, **motion}
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,resource,pickle; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f, numpy as np
A=f.load_atlas(); print(A["sha256"], sorted(set(A["gyrus"])), sorted(set(A["cell"])), sorted(set(A["hemisphere"])))
for s in f.SEEDS:
    i=np.argmin(((f.GRID-f.SEEDS[s])**2).sum(1)); print(s,[A[k][i] for k in ("hemisphere","gyrus","cell")])
files=f.list_files(); r=f.session(files,"01","pre")
print({k:v for k,v in r.items() if k in("seconds","seconds_anat","r_template","n_wm","n_csf","shift")}, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(r["seed_r"].round(2)); print(r["params"][[0,1,144,145,434]].round(4)); print(np.abs(r["params"]).max(0))
pickle.dump(r,open(sys.argv[1],"wb"))
E
time $TMPDIR/v/bin/python $TMPDIR/t1.py $TMPDIR/r.pkl; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 3, in <module>
    A=f.load_atlas(); print(A["sha256"], sorted(set(A["gyrus"])), sorted(set(A["cell"])), sorted(set(A["hemisphere"])))
      ^^^^^^^^^^^^^^
  File "entries/cera-2014/insula_fc.py", line 139, in load_atlas
    return {"sha256": sha, "hemisphere": lab[idx, 0], "lobe": lab[idx, 1], "gyrus": lab[idx, 2],
                                         ~~~^^^^^^^^
IndexError: too many indices for array: array is 1-dimensional, but 2 were indexed

real	0m3.233s
user	0m0.726s
sys	0m0.137s
Thu Dec 31 23:45:11 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p dl; curl -s https://www.talairach.org/talairach.nii -o dl/tal.nii; v/bin/python -I - <<'E'
import nibabel as nib
i=nib.load("dl/tal.nii"); print(i.shape,i.affine); e=i.header.extensions; print(len(e)); c=e[0].get_content(); print(type(c),c[:500])
E
for u in https://www.brainmap.org/icbm2tal/icbm_fsl2tal.m http://www.brainmap.org/icbm2tal/icbm_fsl2tal.m https://raw.githubusercontent.com/neurosynth/neurosynth/master/neurosynth/base/transformations.py https://raw.githubusercontent.com/neurostuff/NiMARE/main/nimare/utils.py; do echo "== $u"; curl -sL $u | grep -n -i -A6 "0\.9464" | head -12; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cera-2014/insula_fc.py";s=open(p).read()
s=s.replace('''    lab = [l.split("\\t")[1] for l in text.split("\\n") if "\\t" in l]
    lab = np.array([(l.strip("\\r").split(".") + ["*"] * 5)[:5] for l in lab])
''','''    lab = np.array([(l.strip().split(".") + ["*"] * 5)[:5] for l in text.strip().split("\\n")])
''')
open(p,"w").write(s)
E
time $TMPDIR/v/bin/python $TMPDIR/t1.py $TMPDIR/r.pkl; date -u
```

```
/tmp/claude-1001/v/lib/python3.12/site-packages/ants/utils/mni2tal.py:28: SyntaxWarning: invalid escape sequence '\%'
  http://bioimagesuite.yale.edu/mni2tal/501_95733_More\%20Accurate\%20Talairach\%20Coordinates\%20SLIDES.pdf
2c8a842d9106fe0b1785c2544527187424600e587e1cc338e84462102a0fb71f [np.str_('*'), np.str_('Angular Gyrus'), np.str_('Anterior Cingulate'), np.str_('Caudate'), np.str_('Cerebellar Lingual'), np.str_('Cerebellar Tonsil'), np.str_('Cingulate Gyrus'), np.str_('Claustrum'), np.str_('Culmen'), np.str_('Culmen of Vermis'), np.str_('Cuneus'), np.str_('Declive'), np.str_('Declive of Vermis'), np.str_('Extra-Nuclear'), np.str_('Fastigium'), np.str_('Fourth Ventricle'), np.str_('Fusiform Gyrus'), np.str_('Inferior Frontal Gyrus'), np.str_('Inferior Occipital Gyrus'), np.str_('Inferior Parietal Lobule'), np.str_('Inferior Semi-Lunar Lobule'), np.str_('Inferior Temporal Gyrus'), np.str_('Insula'), np.str_('Lateral Ventricle'), np.str_('Lentiform Nucleus'), np.str_('Lingual Gyrus'), np.str_('Medial Frontal Gyrus'), np.str_('Middle Frontal Gyrus'), np.str_('Middle Occipital Gyrus'), np.str_('Middle Temporal Gyrus'), np.str_('Nodule'), np.str_('Orbital Gyrus'), np.str_('Paracentral Lobule'), np.str_('Parahippocampal Gyrus'), np.str_('Postcentral Gyrus'), np.str_('Posterior Cingulate'), np.str_('Precentral Gyrus'), np.str_('Precuneus'), np.str_('Pyramis'), np.str_('Pyramis of Vermis'), np.str_('Rectal Gyrus'), np.str_('Sub-Gyral'), np.str_('Subcallosal Gyrus'), np.str_('Superior Frontal Gyrus'), np.str_('Superior Occipital Gyrus'), np.str_('Superior Parietal Lobule'), np.str_('Superior Temporal Gyrus'), np.str_('Supramarginal Gyrus'), np.str_('Thalamus'), np.str_('Third Ventricle'), np.str_('Transverse Temporal Gyrus'), np.str_('Tuber'), np.str_('Tuber of Vermis'), np.str_('Uncus'), np.str_('Uvula'), np.str_('Uvula of Vermis')] [np.str_('*'), np.str_('Amygdala'), np.str_('Anterior Nucleus'), np.str_('Brodmann area 1'), np.str_('Brodmann area 10'), np.str_('Brodm
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -W ignore -I - <<'E'
import ants,importlib.metadata as m,inspect
print(m.version("antspyx"),[x for x in dir(ants) if "nib" in x.lower() or "nifti" in x.lower()],[x for x in dir(ants) if "to_ants" in x])
print(inspect.signature(ants.registration)); 
s=inspect.getsource(ants.registration); i=s.find('type_of_transform == "Rigid"'); print(s[i-200:i+2500])
i=s.find('type_of_transform == "SyN"'); print(s[i-200:i+4500])
E
```

```
0.5.3 ['nifti_to_ants'] ['nifti_to_ants']
(fixed, moving, type_of_transform='SyN', initial_transform=None, outprefix='', mask=None, moving_mask=None, mask_all_stages=False, grad_step=0.2, flow_sigma=3, total_sigma=0, aff_metric='mattes', aff_sampling=32, aff_random_sampling_rate=0.2, syn_metric='mattes', syn_sampling=32, reg_iterations=(40, 20, 0), aff_iterations=(2100, 1200, 1200, 10), aff_shrink_factors=(6, 4, 2, 1), aff_smoothing_sigmas=(3, 2, 1, 0), write_composite_transform=False, random_seed=None, verbose=False, multivariate_extras=None, restrict_transformation=None, smoothing_in_mm=False, **kwargs)
         "-o",
            "[%s,%s,%s]" % (outprefix, wmo, wfo),
            "-x",
            maskopt
        ]
    # ------------------------------------------------------------
    elif (
        (type_of_transform == "Rigid")
        or (type_of_transform == "Similarity")
        or (type_of_transform == "Translation")
        or (type_of_transform == "Affine")
    ):
        args = [
            "-d",
            str(fixed.dimension),
            "-r"
        ] + initx + [
            "-m",
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cera-2014/insula_fc.py";s=open(p).read()
s=s.replace('''def _template():
''','''def _to_ants(vol, affine):
    """An ANTs image from an array and its RAS affine (ANTs works in LPS)."""
    import ants

    a = LPS @ affine
    sp = np.sqrt((a[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.ascontiguousarray(vol, np.float32), origin=[float(x) for x in a[:3, 3]],
                           spacing=[float(x) for x in sp], direction=a[:3, :3] / sp)


def _affine(img):
    a = np.eye(4)
    a[:3, :3] = np.asarray(img.direction) * np.asarray(img.spacing)
    a[:3, 3] = img.origin
    return LPS @ a


def _template():
''')
s=s.replace('''    import ants
    from nilearn import datasets

    t = ''','''    from nilearn import datasets

    t = ''').replace("return ants.from_nibabel(t), ants.from_nibabel(m)","return _to_ants(t.get_fdata(), t.affine), _to_ants(m.get_fdata(), m.affine)")
s=s.replace("ants.from_nibabel(nib.Nifti1Image(np.asarray(img.dataobj, np.float32), img.affine))","_to_ants(np.asarray(img.dataobj, np.float32), img.affine)")
s=s.replace('type_of_transform="SyN"','type_of_transform="SyNRA"')
s=s.replace('''    seg = seg.to_nibabel()
    sd, sa = np.asarray(seg.dataobj), seg.affine
''','''    sd, sa = seg.numpy(), _affine(seg)
''')
s=s.replace("np.asarray(t1.to_nibabel().dataobj, np.float32), t1.to_nibabel().affine","t1.numpy(), _affine(t1)")
s=s.replace("ants.from_nibabel(nib.Nifti1Image(mean, aff))","_to_ants(mean, aff)")
open(p,"w").write(s)
E
time $TMPDIR/v/bin/python -W ignore $TMPDIR/t1.py $TMPDIR/r.pkl 2>&1 | grep -v np.str_; date -u
```

```
{'r_template': np.float64(0.3885252145864655), 'seconds': 149.6102876663208, 'seconds_anat': 114.65320801734924, 'n_wm': 8907, 'n_csf': 421, 'shift': 5.828501643038477} 2.874156
[[ 1.    0.47 -0.01  0.  ]
 [ 0.47  1.    0.13  0.15]
 [-0.01  0.13  1.    0.49]
 [ 0.    0.15  0.49  1.  ]]
[[-1.000e-04 -3.000e-04  0.000e+00  5.100e-03  1.730e-02  1.180e-02]
 [ 4.000e-04 -1.000e-04 -2.000e-04  1.990e-02 -6.700e-03  2.000e-04]
 [-3.100e-03 -1.000e-03 -2.800e-03  1.176e-01  4.780e-02 -5.620e-02]
 [-4.300e-03 -2.000e-04 -2.200e-03  1.030e-01  6.510e-02  9.920e-02]
 [-4.700e-03 -5.900e-03 -1.900e-03 -3.030e-02 -7.000e-03  3.405e-01]]
[0.00524626 0.00653242 0.00355211 0.1433093  0.21715254 0.58536977]

real	2m34.250s
user	2m28.814s
sys	0m2.062s
Thu Dec 31 23:48:19 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys,time; sys.path.insert(0,"entries/cera-2014"); T=[time.time()]
def tick(n): T.append(time.time()); print(sys.argv[1:],n,round(T[-1]-T[-2],1),flush=True)
import insula_fc as f,numpy as np,ants,nibabel as nib,tempfile
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sub,ses,kind=sys.argv[1:4]
files=f.list_files(); img,_=f.read_nifti(files,f.t1_name(sub,ses)); tick("read")
t1=f._n4_2mm(img); tick("n4"); fx,fm=f._template(); tick("template")
kw=dict(random_seed=1,outprefix=tempfile.mkdtemp()+"/n")
if kind=="full": reg=ants.registration(fixed=fx,moving=t1,type_of_transform="SyNRA",**kw); tick("synra")
if kind=="split":
    a=ants.registration(fixed=fx,moving=t1,type_of_transform="Affine",aff_iterations=(500,250,100),aff_shrink_factors=(6,4,2),aff_smoothing_sigmas=(3,2,1),**kw); tick("affine")
    m=ants.iMath(fm,"MD",3); 
    kw["outprefix"]=tempfile.mkdtemp()+"/n"
    reg=ants.registration(fixed=fx,moving=t1,type_of_transform="SyNOnly",initial_transform=a["fwdtransforms"][0],mask=m,**kw); tick("synonly"); print(reg["fwdtransforms"],reg["invtransforms"])
w=ants.apply_transforms(fx,t1,reg["fwdtransforms"]).numpy(); F=fx.numpy(); M=fm.numpy()>0; tick("apply")
print(sub,kind,"r brain",np.corrcoef(w[M],F[M])[0,1], fx.shape, t1.shape)
bm=ants.apply_transforms(t1,fm,reg["invtransforms"],whichtoinvert=[True,False],interpolator="nearestNeighbor"); tick("inv"); print("brain ml",bm.numpy().sum()*8/1000)
ants.atropos(a=t1,x=bm,i="kmeans[3]",m="[0.2,1x1x1]",c="[5,0]"); tick("atropos")
fig,ax=plt.subplots(2,3,figsize=(12,8))
for j,(ix) in enumerate([(49,slice(None),slice(None)),(slice(None),60,slice(None)),(slice(None),slice(None),42)]):
    ax[0,j].imshow(w[ix].T,origin="lower",cmap="gray"); ax[1,j].imshow(F[ix].T,origin="lower",cmap="gray")
    for r in (0,1): ax[r,j].contour(M[ix].T,[.5],colors="r",linewidths=.6)
plt.savefig(f"{sys.argv[4]}/{sub}{kind}.png",dpi=60)
E
P="$TMPDIR/v/bin/python -W ignore $TMPDIR/t2.py"
($P 01 pre full $TMPDIR & $P 01 pre split $TMPDIR & $P 14 post split $TMPDIR & wait); date -u
```

```
['01', 'pre', 'split', '/tmp/claude-1001'] read 2.2
['14', 'post', 'split', '/tmp/claude-1001'] read 2.6
['01', 'pre', 'full', '/tmp/claude-1001'] read 2.8
['14', 'post', 'split', '/tmp/claude-1001'] n4 73.7
['14', 'post', 'split', '/tmp/claude-1001'] template 0.7
['14', 'post', 'split', '/tmp/claude-1001'] affine 4.8
['01', 'pre', 'split', '/tmp/claude-1001'] n4 83.9
['01', 'pre', 'full', '/tmp/claude-1001'] n4 84.2
['01', 'pre', 'split', '/tmp/claude-1001'] template 1.0
['01', 'pre', 'full', '/tmp/claude-1001'] template 1.0
['01', 'pre', 'split', '/tmp/claude-1001'] affine 9.5
['14', 'post', 'split', '/tmp/claude-1001'] synonly 19.9
['/tmp/claude-1001/tmp20vyzkwu/n1Warp.nii.gz', '/tmp/claude-1001/tmp20vyzkwu/n0GenericAffine.mat'] ['/tmp/claude-1001/tmp20vyzkwu/n0GenericAffine.mat', '/tmp/claude-1001/tmp20vyzkwu/n1InverseWarp.nii.gz']
['14', 'post', 'split', '/tmp/claude-1001'] apply 0.4
14 split r brain 0.43255181373203666 (99, 117, 95) (125, 125, 90)
['14', 'post', 'split', '/tmp/claude-1001'] inv 0.5
brain ml 2620.464
['14', 'post', 'split', '/tmp/claude-1001'] atropos 10.2
['01', 'pre', 'split', '/tmp/claude-1001'] synonly 25.0
['/tmp/claude-1001/tmpix4u2n_w/n1Warp.nii.gz', '/tmp/claude-1001/tmpix4u2n_w/n0GenericAffine.mat'] ['/tmp/claude-1001/tmpix4u2n_w/n0GenericAffine.mat', '/tmp/claude-1001/tmpix4u2n_w/n1InverseWarp.nii.gz']
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/01full.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/14split.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t3.py <<'E'
import sys,time,io,gzip,hashlib,requests; sys.path.insert(0,"entries/cera-2014"); T=[time.time()]
def tick(n): T.append(time.time()); L.append((n,round(T[-1]-T[-2],1)))
L=[]
import insula_fc as f,numpy as np,ants,nibabel as nib,tempfile
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sub,ses,seed=sys.argv[1:4]
B="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
def g(n):
    b=requests.get(B+n,timeout=60).content
    if sub=="01": print(n,len(b),hashlib.sha256(b).hexdigest())
    i=nib.Nifti1Image.from_bytes(gzip.decompress(b)); return f._to_ants(np.asarray(i.dataobj,np.float32),i.affine)
fx,fm=g("T1w.nii.gz"),g("desc-brain_mask.nii.gz"); tick("tpl")
files=f.list_files(); img,_=f.read_nifti(files,f.t1_name(sub,ses)); tick("read")
a=f._to_ants(np.asarray(img.dataobj,np.float32),img.affine); a=ants.resample_image(a,(2,2,2),False,0)
t1=ants.n4_bias_field_correction(a,shrink_factor=4,convergence={"iters":[20,20,10],"tol":1e-6}); tick("n4")
o=tempfile.mkdtemp()
m=ants.iMath(fm,"MD",4)
reg=ants.registration(fixed=fx,moving=t1,type_of_transform="SyNRA",mask=m,random_seed=int(seed),outprefix=o+"/n"); tick("synra")
w=ants.apply_transforms(fx,t1,reg["fwdtransforms"]).numpy(); F=fx.numpy(); M=fm.numpy()>0
bm=ants.apply_transforms(t1,fm,reg["invtransforms"],whichtoinvert=[True,False],interpolator="nearestNeighbor")
seg=ants.atropos(a=t1,x=bm,i="kmeans[3]",m="[0.2,1x1x1]",c="[5,0]")["segmentation"].numpy(); tick("atropos")
print(sub,ses,seed,"r brain",round(np.corrcoef(w[M],F[M])[0,1],3),"brain ml",bm.numpy().sum()*.008,"csf/gm/wm",[(seg==k).sum()*.008 for k in (1,2,3)],L)
p=f._apply_points(f.nib.affines.apply_affine(np.linalg.inv(f.MNI2TAL),np.array(list(f.SEEDS.values()),float)),reg["fwdtransforms"]); print(p.round(2).tolist())
fig,ax=plt.subplots(2,3,figsize=(9,6))
for j,ix in enumerate([(49,slice(None),slice(None)),(slice(None),60,slice(None)),(slice(None),slice(None),42)]):
    ax[0,j].imshow(w[ix].T,origin="lower",cmap="gray",vmax=np.percentile(w[M],99.5)); ax[1,j].imshow(F[ix].T,origin="lower",cmap="gray")
    for r in (0,1): ax[r,j].contour(M[ix].T,[.5],colors="r",linewidths=.6)
plt.tight_layout();plt.savefig(f"{sys.argv[4]}/h{sub}{seed}.png",dpi=50)
E
P="$TMPDIR/v/bin/python -W ignore $TMPDIR/t3.py"
(for a in "01 pre 1" "01 pre 2" "14 post 1" "20 pre 1"; do timeout 200 $P $a $TMPDIR & done; wait); cd $TMPDIR; v/bin/python -c "
from PIL import Image
i=[Image.open(f'h{n}.png') for n in ('011','141','201')];W=Image.new('RGB',(i[0].width,sum(x.height for x in i)));y=0
for x in i: W.paste(x.convert('RGB'),(0,y));y+=x.height
W.save('h.png')"; date -u
```

```
T1w.nii.gz 1959119 e7e3fbdd4ea56da4bfb0eed3aaab6cf0b689b3dee7a22cf02bad19b5cf7c4a4f
desc-brain_mask.nii.gz 11280 b9c0c51465ed3a8aac2878923ca3fde123d100ee1e4ac05d127f5e16803722b2
01 pre 1 r brain 0.714 brain ml 1338.1201 csf/gm/wm [np.float64(282.632), np.float64(547.224), np.float64(508.264)] [('tpl', 2.4), ('read', 1.0), ('n4', 10.7), ('synra', 51.6), ('atropos', 10.8)]
[[-34.39, 34.78, 14.96], [41.69, 30.66, 19.35], [-38.91, 11.78, 16.42], [43.71, 9.64, 16.88]]
T1w.nii.gz 1959119 e7e3fbdd4ea56da4bfb0eed3aaab6cf0b689b3dee7a22cf02bad19b5cf7c4a4f
desc-brain_mask.nii.gz 11280 b9c0c51465ed3a8aac2878923ca3fde123d100ee1e4ac05d127f5e16803722b2
01 pre 2 r brain 0.71 brain ml 1336.92 csf/gm/wm [np.float64(284.79200000000003), np.float64(545.168), np.float64(506.96000000000004)] [('tpl', 2.4), ('read', 0.8), ('n4', 10.9), ('synra', 52.9), ('atropos', 10.7)]
[[-34.42, 34.87, 14.93], [41.58, 30.92, 19.12], [-38.98, 11.78, 16.51], [43.74, 9.92, 16.8]]
14 post 1 r brain 0.701 brain ml 1294.6161 csf/gm/wm [np.float64(279.096), np.float64(510.68), np.float64(504.84000000000003)] [('tpl', 2.4), ('read', 0.8), ('n4', 10.9), ('synra', 55.6), ('atropos', 10.0)]
[[-36.91, 27.48, 26.36], [35.14, 30.97, 32.1], [-39.17, 4.44, 27.2], [39.78, 8.92, 32.78]]
20 pre 1 r brain 0.686 brain ml 1371.4401 csf/gm/wm [np.float64(299.904), np.float64(557.04), np.float64(514.496)] [('tpl', 2.4), ('read', 1.0), ('n4', 10.8), ('synra', 56.1), ('atropos', 9.5)]
[[-36.65, 34.48, -4.82], [39.22, 34.08, -3.48], [-40.41, 12.05, -1.7], [41.49, 10.02, -0.94]]
Thu Dec 31 23:52:32 UTC 2026
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/h.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -W ignore -I - <<'E'
import ants,inspect
s=inspect.getsource(ants.registration)
i=s.find("get_pointer_string("); print(s[i-3000:i+800]); i=s.rfind("processed_args"); print(s[i-1800:i+3000])
E
```

```
tions = "100x20"
    if type_of_transform == "QuickRigid":
        type_of_transform = "Rigid"
        myiterations = "20x20x0x0"
    if type_of_transform == "DenseRigid":
        type_of_transform = "Rigid"
        aff_random_sampling_rate = 1.0
    if type_of_transform == "BOLDRigid":
        type_of_transform = "Rigid"
        myf_aff = "2x1"
        mys_aff = "1x0"
        myiterations = "100x20"

    if smoothing_in_mm:
        mys_aff = mys_aff + 'mm'

    mysyn = "SyN[%f,%f,%f]" % (grad_step, flow_sigma, total_sigma)
    if type_of_transform == "Elastic":
        mysyn = "GaussianDisplacementField[%f,%f,%f]" % (grad_step, flow_sigma, total_sigma)
    itlen = len(reg_iterations)  # NEED TO CHECK THIS
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cera-2014/insula_fc.py";s=open(p).read()
s=s.replace('SEED = zlib.crc32(b"cera-2014/t0-no-group-difference")  # the preprocessing\'s seed (registration)\n','').replace("import time\nimport zlib\n","import time\n")
s=s.replace("ATLAS_SHA256 = None  # set below, checked when the atlas is read",'''ATLAS_SHA256 = "2c8a842d9106fe0b1785c2544527187424600e587e1cc338e84462102a0fb71f"

# The target of the normalization: MNI152NLin2009cAsym with the head, from TemplateFlow. The paper
# normalized by landmarks and needs no template [deviation].
TEMPLATE_URL = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
TEMPLATE_SHA256 = {
    "T1w.nii.gz": "e7e3fbdd4ea56da4bfb0eed3aaab6cf0b689b3dee7a22cf02bad19b5cf7c4a4f",
    "desc-brain_mask.nii.gz": "b9c0c51465ed3a8aac2878923ca3fde123d100ee1e4ac05d127f5e16803722b2",
}''')
a=s.index("def _template():"); b=s.index("def _n4_2mm"); 
s=s[:a]+'''def load_template():
    """The template and its brain mask, as (array, RAS affine) pairs, checked against their SHA-256."""
    out = []
    for name, sha in TEMPLATE_SHA256.items():
        raw = _get(TEMPLATE_URL + name)
        if hashlib.sha256(raw).hexdigest() != sha:
            raise ValueError(f"{name} has changed")
        img = nib.Nifti1Image.from_bytes(gzip.decompress(raw))
        out.append((np.asarray(img.dataobj, np.float32), img.affine))
    return out


def tal2mni(points):
    return nib.affines.apply_affine(np.linalg.inv(MNI2TAL), points)


def brain_voxels(template):
    """Grid points (indices into GRID) inside the template's brain mask."""
    mask, aff = template[1]
    return np.flatnonzero(_sample(mask, aff, tal2mni(GRID), 1) > 0.5)


def _register(fixed, moving, stages, mask=None):
    """antsRegistration with every voxel sampled, so that the result has no random part.

    (ants.registration always samples the linear stages at random.) Returns the output prefix.
    """
    import ants
    from ants.internal import get_lib_fn, get_pointer_string, process_arguments

    fixed, moving = fixed.clone("float"), moving.clone("float")
    out = tempfile.mkdtemp() + "/r"
    f, m = get_pointer_string(fixed), get_pointer_string(moving)
    a, b = moving.clone(), fixed.clone()
    args = ["-d", "3", "-r", f"[{f},{m},1]"]
    for transform, iterations, sigmas, shrink in stages:
        args += ["-m", f"mattes[{f},{m},1,32]", "-t", transform, "-c", f"[{iterations},1e-6,8]", "-s", sigmas,
                 "-f", shrink]
    args += ["-u", "1", "-z", "1", "-o", f"[{out},{get_pointer_string(b)},{get_pointer_string(a)}]"]
    if mask is not None:
        mask = mask.clone("float")
        args += ["-x", f"[{get_pointer_string(mask)},NA]"]
    args += ["--float", "1"]
    if get_lib_fn("antsRegistration")(process_arguments(args)) != 0:
        raise RuntimeError("registration failed")
    return out


'''+s[b:]
s=s.replace("    return ants.n4_bias_field_correction(a, shrink_factor=3)",'    return ants.n4_bias_field_correction(a, shrink_factor=4, convergence={"iters": [20, 20, 10], "tol": 1e-6})')
a=s.index("def anatomy("); b=s.index("    # tissue classes:")
s=s[:a]+'''def anatomy(files, sub, ses, template):
    """Normalization and tissue masks from one T1w image.

    Normalization is an affine and a SyN warp to the MNI template, then the conversion to
    Talairach. The paper's was piecewise affine [deviation, see P].
    """
    import ants

    img, md5 = read_nifti(files, t1_name(sub, ses))
    t1 = _n4_2mm(img)
    fixed, fmask = (_to_ants(*t) for t in template)
    out = _register(fixed, t1, [("Rigid[0.25]", "200x100x50", "3x2x1", "6x4x2"),
                                ("Affine[0.25]", "200x100x50", "3x2x1", "6x4x2"),
                                ("SyN[0.2,3,0]", "40x20", "2x1", "4x2")], ants.iMath(fmask, "MD", 4))
    fwd = [out + "1Warp.nii.gz", out + "0GenericAffine.mat"]
    inv = [out + "0GenericAffine.mat", out + "1InverseWarp.nii.gz"]
    in_t1 = _apply_points(tal2mni(GRID), fwd)  # grid point -> T1 (RAS mm)
'''+s[b:]
s=s.replace('reg["invtransforms"]','inv').replace('reg["fwdtransforms"]).numpy()','fwd).numpy()').replace('c="[5,0]"','c="[3,0]"')
s=s.replace('''        reg = ants.registration(fixed=epi, moving=A["t1"], type_of_transform="Rigid",
                                initial_transform="Identity", random_seed=SEED % (2**31),
                                outprefix=tempfile.mkdtemp() + "/c")
        in_epi = _apply_points(A["in_t1"], reg["fwdtransforms"], [True])  # T1 -> EPI
''','''        out = _register(epi, A["t1"], [("Rigid[0.1]", "200x100x50", "2x1x0", "3x2x1")])
        in_epi = _apply_points(A["in_t1"], [out + "0GenericAffine.mat"], [True])  # T1 -> EPI
''')
s=s.replace('def session(files, sub, ses, orders=("descending",), voxels=None):','def session(files, sub, ses, template, orders=("descending", "ascending")):')
s=s.replace("A = anatomy(files, sub, anat_ses)","A = anatomy(files, sub, anat_ses, template)\n    vox = brain_voxels(template)")
s=s.replace("        vox = np.arange(len(GRID)) if voxels is None else voxels\n","")
s=s.replace("    y = x","    y = x")
s=s.replace('''            for key, m in seed_maps(Y[:, vox]''','''            for key, m in seed_maps(Yv''').replace("        for drop in (0, 5):\n","        Yv = Y[:, vox]\n        del Y, st\n        for drop in (0, 5):\n").replace("        del st, Y\n","")
s=s.replace('''"epi_norm": epi_n.astype(np.float32), "inbrain": inbrain,''','''"epi_norm": epi_n[vox].astype(np.float32), "inbrain": inbrain[vox],''')
s=s.replace('A["t1_norm"].astype(np.float32), "gm": A["prob"]["gm"].astype(np.float32), "maps"','A["t1_norm"][vox].astype(np.float32), "maps"')
s=s.replace("runs = np.repeat(RUNS, [d.shape[3] for d in st])","runs = np.repeat(RUNS, [d.shape[3] for d in st])")
s=s.replace("    return x / x.std(0)","    return (x / x.std(0)).astype(np.float32)")
s=s.replace('"tsnr_seed": [float(epi_n @ W[s]) for s in SEEDS]','"epi_seed": [float(epi_n @ W[s]) for s in SEEDS]')
s=s.replace('''  [standard choice]        a choice that is not expected to change an outcome
''','''  [deviation]              a step that differs from the paper's
  [standard choice]        a choice that is not expected to change an outcome
''')
open(p,"w").write(s)
E
grep -n "SEED %\|reg\[" entries/cera-2014/insula_fc.py
cat > $TMPDIR/run1.py <<'E'
import sys,time,resource,pickle; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np
t=f.load_template(); r=f.session(f.list_files(),sys.argv[1],sys.argv[2],t)
print(sys.argv[1:3],{k:np.round(v,2) for k,v in r.items() if k in("seconds","seconds_anat","r_template","n_wm","n_csf","shift","epi_seed")},"GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,len(f.brain_voxels(t)),r["inbrain"].mean(),"motion",np.abs(r["params"]).max(0).round(3), r["seed_r"].round(2).tolist())
pickle.dump(r,open(f"{sys.argv[3]}/s{sys.argv[1]}{sys.argv[2]}.pkl","wb"))
E
P="$TMPDIR/v/bin/python -W ignore $TMPDIR/run1.py"
(for a in "01 pre" "14 post" "08 post"; do $P $a $TMPDIR 2>&1 | tail -8 & done; wait); date -u
```

```
['14', 'post'] {'r_template': np.float64(0.6), 'seconds': np.float64(150.9), 'seconds_anat': np.float64(52.85), 'n_wm': np.int64(10994), 'n_csf': np.int64(763), 'shift': np.float64(5.76), 'epi_seed': array([1654494.03, 1524552.91, 1656420.17, 1566137.09])} GB 1.506028 56467 0.9023323357004976 motion [0.012 0.002 0.002 0.275 0.465 0.402] [[1.0, 0.7, 0.6, 0.42], [0.7, 1.0, 0.4, 0.4], [0.6, 0.4, 1.0, 0.59], [0.42, 0.4, 0.59, 1.0]]
['08', 'post'] {'r_template': np.float64(0.6), 'seconds': np.float64(174.86), 'seconds_anat': np.float64(46.56), 'n_wm': np.int64(10697), 'n_csf': np.int64(538), 'shift': np.float64(13.34), 'epi_seed': array([1461728.69, 1363063.45, 1523209.1 , 1399579.69])} GB 1.511392 56467 0.8948943630793207 motion [0.012 0.002 0.004 0.332 0.618 0.484] [[1.0, 0.58, 0.47, 0.44], [0.58, 1.0, 0.38, 0.45], [0.47, 0.38, 1.0, 0.17], [0.44, 0.45, 0.17, 1.0]]
['01', 'pre'] {'r_template': np.float64(0.61), 'seconds': np.float64(184.07), 'seconds_anat': np.float64(55.12), 'n_wm': np.int64(10230), 'n_csf': np.int64(735), 'shift': np.float64(4.67), 'epi_seed': array([1652196.97, 1517982.61, 1601054.57, 1448359.88])} GB 1.52032 56467 0.9004551330865815 motion [0.005 0.007 0.004 0.143 0.217 0.585] [[1.0, 0.52, 0.15, -0.34], [0.52, 1.0, 0.32, -0.02], [0.15, 0.32, 1.0, 0.19], [-0.34, -0.02, 0.19, 1.0]]
Thu Dec 31 23:56:23 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cera-2014/insula_fc.py";s=open(p).read()
s=s.replace('{iterations},1e-6,8]','{iterations},1e-7,8]')
s=s.replace('''        Y = []
        for d, L in zip(st, Ms):''','''        near = np.zeros(SHAPE, bool)
        near.ravel()[vox] = True
        near = ndimage.binary_dilation(near, iterations=4).ravel()  # beyond the reach of the smoothing kernel
        Y = []
        for d, L in zip(st, Ms):''')
s=s.replace('''            out = np.empty((nt, len(GRID)), np.float32)
''','''            out = np.zeros((nt, len(GRID)), np.float32)
            v = np.zeros(len(GRID), np.float32)
''')
s=s.replace('''                q = (in_epi - ra.c) @ L[k][:3, :3].T + L[k][:3, 3] + ra.c
                v = _sample(d[..., k], aff, q, 3).reshape(SHAPE)
                out[k] = ndimage.gaussian_filter(v, FWHM / 2.3548 / VOX).ravel()
''','''                q = (in_epi[near] - ra.c) @ L[k][:3, :3].T + L[k][:3, 3] + ra.c
                v[near] = _sample(d[..., k], aff, q, 3)
                out[k] = ndimage.gaussian_filter(v.reshape(SHAPE), FWHM / 2.3548 / VOX).ravel()
''')
s=s.replace('''        in_epi = _apply_points(A["in_t1"], [out + "0GenericAffine.mat"], [True])  # T1 -> EPI
''','''        in_epi = _apply_points(A["in_t1"], [out + "0GenericAffine.mat"], [True])  # T1 -> EPI
        if check is not None:
            check.update(epi=mean, affine=aff, t1=A["t1"], bmask=A["bmask"], coreg=out + "0GenericAffine.mat")
''').replace('orders=("descending", "ascending")):','orders=("descending", "ascending"), check=None):')
open(p,"w").write(s)
E
cat > $TMPDIR/cg.py <<'E'
import sys,time,cProfile,pstats; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np,ants
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sub,ses,o=sys.argv[1:]; c={}; pr=cProfile.Profile(); pr.enable()
r=f.session(f.list_files(),sub,ses,f.load_template(),orders=("descending",),check=c); pr.disable()
print(sub,ses,{k:np.round(r[k],2) for k in ("seconds","seconds_anat","r_template","shift","n_csf","n_wm")},r["inbrain"].mean())
if sub=="01": pstats.Stats(pr).sort_stats("tottime").print_stats(9)
e=f._to_ants(c["epi"],c["affine"]); 
import scipy.io
w=ants.apply_transforms(e,c["t1"],[c["coreg"]]).numpy(); m=ants.apply_transforms(e,c["bmask"],[c["coreg"]]).numpy()
h=ants.apply_transforms(e,c["bmask"],[]) if False else ants.resample_image_to_target(c["bmask"],e).numpy()
fig,ax=plt.subplots(2,4,figsize=(12,6))
for j,ix in enumerate([(32,slice(None),slice(None)),(slice(None),32,slice(None)),(slice(None),slice(None),13),(slice(None),slice(None),20)]):
    ax[0,j].imshow(c["epi"][ix].T,origin="lower",cmap="gray"); ax[1,j].imshow(w[ix].T,origin="lower",cmap="gray")
    for a in ax[:,j]: a.contour(m[ix].T,[.5],colors="r",linewidths=.8)
    ax[0,j].contour(h[ix].T,[.5],colors="c",linewidths=.8)
plt.tight_layout(); plt.savefig(f"{o}/c{sub}{ses}.png",dpi=55)
E
P="$TMPDIR/v/bin/python -W ignore $TMPDIR/cg.py"
(for a in "01 pre" "08 post" "20 pre"; do $P $a $TMPDIR 2>&1 | tail -30 & done; wait); cd $TMPDIR; v/bin/python -c "
from PIL import Image
i=[Image.open(f'c{n}.png').convert('RGB') for n in ('01pre','08post','20pre')];W=Image.new('RGB',(i[0].width,sum(x.height for x in i)));y=0
for x in i: W.paste(x,(0,y));y+=x.height
W.save('c.png')"; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.png"
}
```

```
20 pre {'seconds': np.float64(83.87), 'seconds_anat': np.float64(42.19), 'r_template': np.float64(0.61), 'shift': np.float64(6.8), 'n_csf': np.int64(502), 'n_wm': np.int64(10587)} 0.9080347813767333
08 post {'seconds': np.float64(111.88), 'seconds_anat': np.float64(55.6), 'r_template': np.float64(0.59), 'shift': np.float64(13.35), 'n_csf': np.int64(540), 'n_wm': np.int64(10665)} 0.8942745320275559
01 pre {'seconds': np.float64(116.21), 'seconds_anat': np.float64(60.48), 'r_template': np.float64(0.6), 'shift': np.float64(4.82), 'n_csf': np.int64(769), 'n_wm': np.int64(10255)} 0.9028282005419095
         657548 function calls (657233 primitive calls) in 116.916 seconds

   Ordered by: internal time
   List reduced from 1380 to 9 due to restriction <9>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        2   55.601   27.800   55.688   27.844 entries/cera-2014/insula_fc.py:191(_register)
     1954   22.766    0.012   22.766    0.012 {built-in method scipy.ndimage._nd_image.geometric_transform}
        1    9.749    9.749    9.876    9.876 /tmp/claude-1001/v/lib/python3.12/site-packages/ants/segmentation/atropos.py:19(atropos)
        1    9.168    9.168    9.203    9.203 /tmp/claude-1001/v/lib/python3.12/site-packages/ants/ops/bias_correction.py:163(n4_bias_field_correction)
       90    2.576    0.029    2.579    0.029 /tmp/claude-1001/v/lib/python3.12/site-packages/scipy/linalg/_basic.py:477(_solve_banded)
     2610    2.394    0.001    2.394    0.001 {built-in method scipy.ndimage._nd_image.spline_filter1d}
     2622    1.440    0.001    1.440    0.001 {built-in method scipy.ndimage._nd_image.correlate1d}
        1    1.303    1.303  116.207  116.207 entries/cera-2014/insula_fc.py:431(session)
    10847    1.032    0.000    1.032    0.000 {method 'read' of '_ssl._SSLSocket' objects}


[... 3 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/prep.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np
from scipy import ndimage
sub,ses,o=sys.argv[1:]; files=f.list_files()
a=ses if f.t1_name(sub,ses) in files else "pre"
t1=f._n4_2mm(f.read_nifti(files,f.t1_name(sub,a))[0])
im,_=f.read_nifti(files,f.bold_name(sub,ses,1)); d=np.asarray(im.dataobj,np.float32)
pickle.dump((t1.numpy(),f._affine(t1),d[...,::12].mean(3),im.affine),open(f"{o}/p{sub}{ses}.pkl","wb"))
E
cat > $TMPDIR/reg.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np,ants
from scipy import ndimage
k,o,mode=sys.argv[1:]
t,ta,e,ea=pickle.load(open(f"{o}/p{k}.pkl","rb")); t1=f._to_ants(t,ta); T=f.load_template(); fx,fm=(f._to_ants(*x) for x in T)
M=fm.numpy()>0; t0=time.time()
S=("SyN[0.2,3,0]","40x20","2x1","4x2")
L={"a":("200x100x50","3x2x1","6x4x2"),"b":("1000x500x250","3x2x1","4x2x2")}[mode[0]]
mask=ants.iMath(fm,"MD",4) if mode[1]=="m" else None
out=f._register(fx,t1,[("Rigid[0.25]",)+L,("Affine[0.25]",)+L,S],mask)
w=ants.apply_transforms(fx,t1,[out+"1Warp.nii.gz",out+"0GenericAffine.mat"]).numpy()
wa=ants.apply_transforms(fx,t1,[out+"0GenericAffine.mat"]).numpy(); F=fx.numpy()
c=lambda x:round(np.corrcoef(x[M],F[M])[0,1],3)
print(k,mode,"r affine",c(wa),"r syn",c(w),"s",round(time.time()-t0),flush=True)
if mode=="bm":
    bm=ants.apply_transforms(t1,fm,[out+"0GenericAffine.mat",out+"1InverseWarp.nii.gz"],whichtoinvert=[True,False],interpolator="nearestNeighbor")
    pickle.dump(bm.numpy(),open(f"{o}/bm{k}.pkl","wb"))
E
cd  Q="$TMPDIR/v/bin/python -W ignore"
(for a in "01 pre" "08 post" "20 pre" "14 post"; do $Q $TMPDIR/prep.py $a $TMPDIR & done; wait)
(for a in "01pre $TMPDIR am" "01pre $TMPDIR an" "01pre $TMPDIR bm" "20pre $TMPDIR bm"; do $Q $TMPDIR/reg.py $a & done; wait); date -u
```

```
01pre am r affine 0.521 r syn 0.603 s 40
20pre bm r affine 0.538 r syn 0.611 s 83
01pre an r affine 0.531 r syn 0.669 s 96
01pre bm r affine 0.529 r syn 0.608 s 101
Fri Jan  1 00:00:59 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/reg2.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np,ants
o,name,syn,mm=sys.argv[1:]
t,ta,e,ea=pickle.load(open(f"{o}/p01pre.pkl","rb")); t1=f._to_ants(t,ta); fx,fm=(f._to_ants(*x) for x in f.load_template())
M=fm.numpy()>0; t0=time.time(); L=("200x100x50","3x2x1","6x4x2")
it,sg,sh=syn.split("/")
out=f._register(fx,t1,[("Rigid[0.25]",)+L,("Affine[0.25]",)+L,("SyN[0.2,3,0]",it,sg,sh)],None)
w=ants.apply_transforms(fx,t1,[out+"1Warp.nii.gz",out+"0GenericAffine.mat"]).numpy()
print(name,syn,round(np.corrcoef(w[M],fx.numpy()[M])[0,1],3),round(time.time()-t0),flush=True)
E
cat > $TMPDIR/coreg.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np,ants
from scipy import ndimage
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import ants.internal as I
k,o=sys.argv[1:]
t,ta,e,ea=pickle.load(open(f"{o}/p{k}.pkl","rb")); bm=pickle.load(open(f"{o}/bm{k}.pkl","rb"))
E=f._to_ants(e,ea); em=ndimage.binary_dilation(ndimage.binary_opening(e>.25*np.percentile(e,99)),iterations=1); EM=f._to_ants(em.astype(np.float32),ea)
T=f._to_ants(t,ta); TB=f._to_ants(t*bm,ta)
pts=np.array([[0,0,0],[40,0,0],[-40,0,0],[0,50,0],[0,-50,0],[0,0,40]],float)+nib_c if False else f.nib.affines.apply_affine(ea,np.array([[32,32,13],[20,32,13],[44,32,13],[32,45,13],[32,18,13],[32,32,24]]))
import types
def reg(fixed,moving,init,mask):
    src=f._register
    if init: return src(fixed,moving,[("Rigid[0.1]","200x100x50","2x1x0","3x2x1")],mask)
    # no initial transform
    g=dict(f.__dict__); import inspect
    s=inspect.getsource(src).replace('args = ["-d", "3", "-r", f"[{f},{m},1]"]','args = ["-d", "3"]'); exec(s,g); return g["_register"](fixed,moving,[("Rigid[0.1]","200x100x50","2x1x0","3x2x1")],mask)
R={}
for n,a in {"head_com":(E,T,1,None),"head_id":(E,T,0,None),"brain_com":(E,TB,1,None),"brain_id":(E,TB,0,None),"brain_com_mask":(E,TB,1,EM),"brain_id_mask":(E,TB,0,EM)}.items():
    out=reg(*a); p=f._apply_points(pts,[out+"0GenericAffine.mat"]); R[n]=out
    print(k,n,"displacement at centre",(p-pts)[0].round(1),"max",np.abs(p-pts).max().round(1),flush=True)
B=f._to_ants(bm,ta)
fig,ax=plt.subplots(3,5,figsize=(15,9))
for r,n in enumerate(["head_id","brain_id","brain_id_mask"]):
    w=ants.apply_transforms(E,T,[R[n]+"0GenericAffine.mat"]).numpy(); m=ants.apply_transforms(E,B,[R[n]+"0GenericAffine.mat"]).numpy()
    for j,z in enumerate((10,13,16)): ax[r,j].imshow(w[:,:,z].T,origin="lower",cmap="gray"); ax[r,j].set_title(n+str(z))
    ax[r,3].imshow(e[32].T,origin="lower",cmap="gray",aspect="equal"); ax[r,3].contour(m[32].T,[.5],colors="r")
    ax[r,4].imshow(e[:,:,(10,13,16)[r]].T,origin="lower",cmap="gray"); ax[r,4].set_title("EPI %d"%(10,13,16)[r])
plt.tight_layout(); plt.savefig(f"{o}/co{k}.png",dpi=45)
E
(for a in "A 40x20x0/2x1x0/4x2x1 -" "B 60x40/2x1/4x2 -"; do $Q $TMPDIR/reg2.py $TMPDIR $a & done; for k in 01pre 20pre; do $Q $TMPDIR/coreg.py $k $TMPDIR & done; wait); date -u
```

```
/bin/bash: line 43: /tmp/claude-1001/reg2.py: Permission denied
/bin/bash: line 43: /tmp/claude-1001/reg2.py: Permission denied
/bin/bash: line 43: /tmp/claude-1001/coreg.py: Permission denied
/bin/bash: line 43: /tmp/claude-1001/coreg.py: Permission denied
Fri Jan  1 00:01:16 UTC 2027
```

**Agent**

`$Q` doesn't carry over between shell calls, so those commands never ran. Re-running with it defined.

**Agent calls Bash**

```bash
Q="$TMPDIR/v/bin/python -W ignore"
(for a in "A 40x20x0/2x1x0/4x2x1 -" "B 60x40/2x1/4x2 -"; do $Q $TMPDIR/reg2.py $TMPDIR $a & done; for k in 01pre 20pre; do $Q $TMPDIR/coreg.py $k $TMPDIR 2>&1 | tail -12 & done; wait); date -u; ls $TMPDIR/*.pkl
```

```
01pre head_com displacement at centre [-0.7 -0.8 -6.2] max 7.1
01pre head_id displacement at centre [-2.1 -1.8 -4.8] max 5.1
01pre brain_com displacement at centre [-1.8 -1.8 -5.6] max 6.9
01pre brain_id displacement at centre [-1.9 -1.8 -5.6] max 6.9
01pre brain_com_mask displacement at centre [-2.7 -1.6 -6.2] max 6.9
01pre brain_id_mask displacement at centre [-2.8 -1.6 -6.1] max 7.0
20pre head_com displacement at centre [ 1.4 -1.9 -6.6] max 8.0
20pre head_id displacement at centre [ 0.9 -2.3 -5.8] max 6.8
20pre brain_com displacement at centre [ 0.6 -2.9 -6.2] max 8.6
20pre brain_id displacement at centre [ 0.4 -2.4 -6.6] max 7.8
20pre brain_com_mask displacement at centre [ 1.9 -1.3 -7.9] max 8.7
20pre brain_id_mask displacement at centre [ 0.4 -0.5 -9.2] max 10.1
A 40x20x0/2x1x0/4x2x1 0.67 101
B 60x40/2x1/4x2 0.672 105
Fri Jan  1 00:03:06 UTC 2027
/tmp/claude-1001/bm01pre.pkl
/tmp/claude-1001/bm20pre.pkl
/tmp/claude-1001/p01pre.pkl
/tmp/claude-1001/p08post.pkl
/tmp/claude-1001/p14post.pkl
[... 5 more lines not kept]
```

**Agent**

All six initial and mask variants agree on a z offset of about 5 to 9 mm. That suggests the offset is in the image headers and not an error in my fit. I'll check by eye.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/co01pre.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/co20pre.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/reg3.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np,ants,tempfile
from ants.internal import get_lib_fn,get_pointer_string as gp,process_arguments
o,name,k=sys.argv[1:]
t,ta,e,ea=pickle.load(open(f"{o}/p{k}.pkl","rb")); t1=f._to_ants(t,ta); fx,fm=(f._to_ants(*x) for x in f.load_template())
M=fm.numpy()>0; t0=time.time(); md=ants.iMath(fm,"MD",4).clone("float")
cheap=[("Rigid[0.25]","200x100","3x2","8x4"),("Affine[0.25]","200x100x10","3x2x1","8x4x2")]
full=[("Rigid[0.25]","200x100x50","3x2x1","6x4x2"),("Affine[0.25]","200x100x50","3x2x1","6x4x2")]
st,masks={"C":(cheap+[("SyN[0.2,3,0]","40x20","2x1","4x2")],"nnn"),"D":(cheap+[("SyN[0.2,3,0]","40x20","2x1","4x2")],"nnm"),"G":(cheap+[("SyN[0.2,3,0]","60x40x5","2x1x0","4x2x1")],"nnn")}[name]
a,b=t1.clone(),fx.clone(); out=tempfile.mkdtemp()+"/r"; F,Mv=gp(fx),gp(t1)
args=["-d","3","-r",f"[{F},{Mv},1]"]
for (tr,it,sg,sh),m in zip(st,masks): args+=["-m",f"mattes[{F},{Mv},1,32]","-t",tr,"-c",f"[{it},1e-7,8]","-s",sg,"-f",sh,"-x",f"[{gp(md)},NA]" if m=="m" else "[NA,NA]"]
args+=["-u","1","-z","1","-o",f"[{out},{gp(b)},{gp(a)}]","--float","1"]
assert get_lib_fn("antsRegistration")(process_arguments(args))==0
w=ants.apply_transforms(fx,t1,[out+"1Warp.nii.gz",out+"0GenericAffine.mat"]).numpy()
print(k,name,round(np.corrcoef(w[M],fx.numpy()[M])[0,1],3),round(time.time()-t0),flush=True)
E
Q="$TMPDIR/v/bin/python -W ignore"
(for a in "C 01pre" "D 01pre" "G 01pre" "D 14post"; do timeout 150 $Q $TMPDIR/reg3.py $TMPDIR $a & done; wait); date -u
```

```
01pre D 0.608 46
14post D 0.599 46
01pre C 0.669 49
01pre G 0.695 86
Fri Jan  1 00:04:56 UTC 2027
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cera-2014/insula_fc.py";s=open(p).read()
s=s.replace('''[("Rigid[0.25]", "200x100x50", "3x2x1", "6x4x2"),
                                ("Affine[0.25]", "200x100x50", "3x2x1", "6x4x2"),
                                ("SyN[0.2,3,0]", "40x20", "2x1", "4x2")], ants.iMath(fmask, "MD", 4))''','''[("Rigid[0.25]", "200x100", "3x2", "8x4"),
                                ("Affine[0.25]", "200x100x10", "3x2x1", "8x4x2"),
                                ("SyN[0.2,3,0]", "40x20", "2x1", "4x2")])''')
s=s.replace("def _register(fixed, moving, stages, mask=None):","def _register(fixed, moving, stages):")
a=s.index("    if mask is not None:\n        mask = mask.clone"); b=s.index('    args += ["--float", "1"]')
s=s[:a]+s[b:]
# motion and coregistration once per session
a=s.index("    maps, motion, seeds_out = {}, None, {}"); b=s.index("        near = np.zeros(SHAPE, bool)")
s=s[:a]+'''    # motion and coregistration, estimated once, on the data corrected with the first order
    st = [slice_time(d, tr, orders[0]) for d, _, tr in raw]
    ra = Realigner(st[0][..., 0], aff)
    Ms = []
    for d in st:
        M, L = Ms[-1][-1] if Ms else np.eye(4), []
        for k in range(d.shape[3]):
            M = ra.fit(d[..., k], M)
            L.append(M)
        Ms.append(L)
    par = np.array([_params(M) for L in Ms for M in L])

    def moved(p, M):
        return (p - ra.c) @ M[:3, :3].T + M[:3, 3] + ra.c

    g = nib.affines.apply_affine(aff, np.argwhere(np.ones(st[0].shape[:3], bool)))
    mean = np.mean([_sample(d[..., k], aff, moved(g, L[k]), 1) for d, L in zip(st, Ms)
                    for k in range(0, d.shape[3], 12)], axis=0).reshape(st[0].shape[:3]).astype(np.float32)
    brain = _to_ants(A["t1"].numpy() * A["bmask"].numpy(), _affine(A["t1"]))
    out = _register(_to_ants(mean, aff), brain, [("Rigid[0.1]", "200x100x50", "2x1x0", "3x2x1")])
    in_epi = _apply_points(A["in_t1"], [out + "0GenericAffine.mat"], [True])  # T1 -> EPI
    if check is not None:
        check.update(epi=mean, affine=aff, t1=A["t1"], bmask=A["bmask"], coreg=out + "0GenericAffine.mat")
    shift = np.median((in_epi - A["in_t1"])[vox], axis=0)  # where the headers disagree
    epi_n = _sample(mean, aff, in_epi, 1)
    inbrain = epi_n > 0.25 * np.percentile(epi_n[vox], 95)
    mw, mc = (wm > 0.9) & inbrain, (csf > 0.9) & inbrain  # [standard choice] voxels of one tissue
    runs = np.repeat(RUNS, [d.shape[3] for d in st])
    near = np.zeros(SHAPE, bool)
    near.ravel()[vox] = True
    near = ndimage.binary_dilation(near, iterations=4).ravel()  # beyond the reach of the smoothing kernel
    maps = {}
    for order in orders:
        if order != orders[0]:
            st = [slice_time(d, tr, order) for d, _, tr in raw]
'''+s[s.index("        Y = []\n        for d, L in zip(st, Ms):"):]
s=s.replace("                q = (in_epi[near] - ra.c) @ L[k][:3, :3].T + L[k][:3, 3] + ra.c\n                v[near] = _sample(d[..., k], aff, q, 3)","                v[near] = _sample(d[..., k], aff, moved(in_epi[near], L[k]), 3)")
a=s.index("        inbrain = epi_n > 0.25 * np.percentile(epi_n[epi_n > 0], 95)"); b=s.index("        nuis = np.column_stack")
s=s[:a]+s[b:]
s=s.replace("        runs = np.repeat(RUNS, [d.shape[3] for d in st])\n        Yv","        Yv").replace("        del Y, st\n","        del Y\n")
a=s.index("        if motion is None:"); b=s.index('    return {"sub": sub, "ses": ses, "anat_ses"')
s=s[:a]+'''        if order == orders[0]:
            seed_r = np.corrcoef(S.T)
'''+s[b:]
s=s.replace('"seconds_anat": t_anat, **motion}','''"seconds_anat": t_anat, "params": par, "n_wm": int(mw.sum()), "n_csf": int(mc.sum()), "shift": shift,
            "epi_norm": epi_n[vox].astype(np.float32), "inbrain": inbrain[vox], "seed_r": seed_r,
            "epi_seed": [float(epi_n @ W[s]) for s in SEEDS]}''')
open(p,"w").write(s)
E
sed -n '/^def session/,$p' entries/cera-2014/insula_fc.py
sed -i 's/"shift","epi_seed"/"epi_seed"/; s/pickle.dump(r/print(r["shift"].round(1)); pickle.dump(r/' $TMPDIR/run1.py
time $TMPDIR/v/bin/python -W ignore $TMPDIR/run1.py 01 pre $TMPDIR
```

```
def session(files, sub, ses, template, orders=("descending", "ascending"), check=None):
    """Preprocess one session [P] and return its seed maps and quality measures.

    Steps: slice timing; realignment of the three runs to the first volume of run 1; rigid
    coregistration of the mean image to the session's T1w image; normalization; one cubic
    resampling to the 3 mm Talairach grid; 6 mm smoothing; linear detrending; nuisance regression.
    """
    import ants

    t0 = time.time()
    anat_ses = ses if t1_name(sub, ses) in files else "pre"  # sub-08 has no post T1w image
    A = anatomy(files, sub, anat_ses, template)
    vox = brain_voxels(template)
    t_anat = time.time() - t0
    raw, info = [], []
    for run in RUNS:
        img, md5 = read_nifti(files, bold_name(sub, ses, run))
        d = np.asarray(img.dataobj, np.float32)
        raw.append((d, img.affine, float(img.header["pixdim"][4])))
        info.append({"sub": sub, "ses": ses, "run": run, "md5": md5, "shape": d.shape, "tr": raw[-1][2],
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/syn.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np
o=sys.argv[1]; _,_,e,ea=pickle.load(open(o+"/p01pre.pkl","rb")); rng=np.random.default_rng(0)
ra=f.Realigner(e,ea); g=f.nib.affines.apply_affine(ea,np.argwhere(np.ones(e.shape,bool)))
for p in ([.02,-.01,.015,.8,-.5,1.2],[-.005,.004,0,.1,.2,-.1]):
    T=f._rigid(np.array(p)); Ti=np.linalg.inv(T)  # volume v(x)=ref(Ti x) ; fit should give v(M x)=ref(x) -> M=T
    v=f._sample(e,ea,(g-ra.c)@Ti[:3,:3].T+Ti[:3,3]+ra.c,3).reshape(e.shape)*1.03+rng.normal(0,5000,e.shape)
    print("true",p,"fit",f._params(ra.fit(v.astype(np.float32),np.eye(4),12)).round(4))
# slice timing: a slow sine sampled slice by slice
n,nt=30,145;t=np.arange(nt)
for od,rk in (("ascending",np.arange(n)),("descending",np.arange(n)[::-1])):
    d=np.stack([np.sin(2*np.pi*.1*(t+(r+.5)/n)) for r in rk])[None,None].astype(float)
    print(od,"err",np.abs(f.slice_time(d,1,od)-np.sin(2*np.pi*.1*(t+.5)))[...,5:-5].max().round(4),"uncorrected",np.abs(d-np.sin(2*np.pi*.1*(t+.5)))[...,5:-5].max().round(3))
# maps against an explicit regression
T=435;runs=np.repeat([1,2,3],145);N=rng.normal(size=(T,8));S=rng.normal(size=(T,4))+N[:,:1];Y=(S@rng.normal(size=(4,20))+N@rng.normal(size=(8,20))+rng.normal(size=(T,20))*2).astype(np.float32)
m=f.seed_maps(Y,N,S,runs)
D=np.column_stack([np.concatenate([(S[runs==r,0]-S[runs==r,0].mean())/S[runs==r,0].std() for r in (1,2,3)])]+[np.concatenate([(N[runs==r,j]-N[runs==r,j].mean())/N[runs==r,j].std() for r in (1,2,3)]) for j in range(8)]+[(runs==r)*1. for r in (1,2,3)])
b,rss,*_=np.linalg.lstsq(D,Y,rcond=None); print("F2K1 err",np.abs(b[0]-m[("F2","K1")][0]).max())
se=np.sqrt(rss/(T-12)*np.linalg.inv(D.T@D)[0,0]); tt=b[0]/se; r=tt/np.sqrt(tt**2+T-12); print("F1K1 err",np.abs(np.arctanh(r)-m[("F1","K1")][0]).max())
W=f._seed_weights(); print({k:(w.sum().round(6),(f.GRID*w[:,None]).sum(0).round(3).tolist()) for k,w in W.items()})
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/syn.py $TMPDIR
```

```
true [0.02, -0.01, 0.015, 0.8, -0.5, 1.2] fit [ 0.0224 -0.0105  0.015   0.7894 -0.5273  1.0037]
true [-0.005, 0.004, 0, 0.1, 0.2, -0.1] fit [-0.0012 -0.0032  0.0016  0.1586  0.3052 -0.185 ]
ascending err 0.0004 uncorrected 0.299
descending err 0.0004 uncorrected 0.299
F2K1 err 1.106262802696989e-06
F1K1 err 3.833212582904366e-07
{'AIlh': (np.float64(1.0), [-38.0, 15.0, -2.0]), 'AIrh': (np.float64(1.0), [37.0, 16.0, 3.0]), 'PIlh': (np.float64(1.0), [-42.0, -9.0, 4.0]), 'PIrh': (np.float64(1.0), [39.0, -9.0, 9.0])}
```

**Agent**

The time-series maths and slice timing are exact. Realignment has an avoidable error of about 0.2 mm, probably from brain voxels at the cut edge of the field of view. I'll exclude those and re-test.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cera-2014/insula_fc.py";s=open(p).read()
s=s.replace('''        ijk = np.argwhere(self.mask)
''','''        edge = np.zeros(ref.shape, bool)
        edge[3:-3, 3:-3, 3:-3] = True  # a voxel near the edge can leave the image
        self.mask &= edge
        ijk = np.argwhere(self.mask)
''').replace("SMOOTH = 0.6","SMOOTH = 1.0")
open(p,"w").write(s)
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/syn.py $TMPDIR | head -2
```

```
true [0.02, -0.01, 0.015, 0.8, -0.5, 1.2] fit [ 0.0201 -0.01    0.015   0.8    -0.5013  1.1979]
true [-0.005, 0.004, 0, 0.1, 0.2, -0.1] fit [-0.005   0.0039  0.      0.0987  0.2004 -0.101 ]
```

**Agent**

Realignment now recovers the known motion to within 0.002 mm. I'm launching the full run on four processes, saving each session as it finishes so that an interruption loses nothing.

**Agent calls Bash**

```bash
cat > $TMPDIR/all.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f
from concurrent.futures import ProcessPoolExecutor
o=sys.argv[1]+"/full"; os.makedirs(o,exist_ok=True)
def go(a):
    s,e,files,t=a; p=f"{o}/{s}{e}.pkl"
    if not os.path.exists(p):
        r=f.session(files,s,e,t); pickle.dump(r,open(p+".tmp","wb")); os.rename(p+".tmp",p); print(s,e,round(r["seconds"]),round(r["r_template"],2),r["shift"].round(1),flush=True)
if __name__=="__main__":
    files,t=f.list_files(),f.load_template(); t0=time.time()
    with ProcessPoolExecutor(4) as ex: list(ex.map(go,[(s,e,files,t) for s in f.SUBJECTS for e in f.SESSIONS]))
    print("total min",(time.time()-t0)/60)
E
date -u; $TMPDIR/v/bin/python -W ignore $TMPDIR/all.py $TMPDIR; date -u
```

```
Fri Jan  1 00:07:39 UTC 2027
02 pre 165 0.62 [2.9 1.4 2.9]
01 pre 168 0.67 [2.5 2.  7. ]
01 post 169 0.66 [2.5 2.  6.9]
02 post 172 0.63 [2.2 1.9 2.9]
03 pre 164 0.65 [1.9 1.5 2.9]
04 pre 172 0.65 [3.6 3.1 7.7]
03 post 174 0.63 [2.5 1.4 4.3]
04 post 173 0.66 [2.9 1.2 7.8]
05 pre 167 0.65 [1.9 2.2 8.2]
05 post 163 0.64 [2.1 1.9 7.1]
06 pre 170 0.66 [2.3 2.6 8.5]
06 post 173 0.66 [2.3 2.6 8.6]
07 pre 169 0.64 [2.4 2.7 5. ]
07 post 171 0.66 [2.7 2.3 7.4]
08 pre 171 0.65 [ 2.7 -0.2  6. ]
08 post 170 0.65 [ 1.6  0.8 12.4]
09 pre 163 0.63 [2.5 1.4 6.6]
09 post 162 0.64 [3.6 2.3 6.1]
10 post 167 0.65 [1.7 2.8 4.4]
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/cera-2014/insula_fc.py <<'E'


# ---------------------------------------------------------------- group maps

F_READINGS, K_READINGS, B_READINGS = ("F1", "F2"), ("K1", "K2"), ("B1", "B2")
FK = [(f, k) for f in F_READINGS for k in K_READINGS]
Q_FDR, T_CUT, P_BONF = 0.02, 3.93, 0.05  # [B], [W]


class Group:
    """The sessions' seed maps and the group tests on them, over the voxels every session covers."""

    def __init__(self, results, participants, atlas, vox):
        cover = np.all([r["inbrain"] for r in results], axis=0)
        self.keep = cover
        self.vox = vox[cover]
        self.xyz = GRID[self.vox]
        self.atlas = {k: v[self.vox] for k, v in atlas.items() if k != "sha256"}
        self.maps = {(r["sub"], r["ses"]): r["maps"] for r in results}
        g = participants.set_index("participant_id")["study_group"]
        self.groups = {n: [s for s in SUBJECTS if g[f"sub-{s}"] == n] for n in ("MODAFINIL", "PLACEBO")}

    def z(self, group, ses, seed, fk, order="descending", drop=0, exclude=()):
        i = list(SEEDS).index(seed)
        return np.array([self.maps[s, ses][(order, drop) + fk][i][self.keep] for s in self.groups[group]
                         if s not in exclude], dtype=float)

    def within(self, group, ses, seed, fk, **kw):
        """[W] one-sample t, and the threshold at p < 0.05, two-sided, Bonferroni over the mask."""
        return one_sample(self.z(group, ses, seed, fk, **kw))

    def drug_effect(self, seed, fk, **kw):
        """[B] t of T1(drug>placebo) > T0(drug>placebo), the group by time interaction."""
        d = [self.z(g, "post", seed, fk, **kw) - self.z(g, "pre", seed, fk, **kw) for g in ("MODAFINIL", "PLACEBO")]
        return two_sample(*d)

    def baseline(self, seed, fk, pooled=True, **kw):
        """T0(drug>placebo). pooled: against the ANOVA's between-subject and interaction errors together."""
        a, b = (self.z(g, "pre", seed, fk, **kw) for g in ("MODAFINIL", "PLACEBO"))
        if not pooled:
            return two_sample(a, b)
        a1, b1 = (self.z(g, "post", seed, fk, **kw) for g in ("MODAFINIL", "PLACEBO"))
        ss = sum(((x - x.mean(0)) ** 2).sum(0) for x in (a, b, a1, b1))
        df = 2 * (len(a) + len(b) - 2)  # = the two error terms' df; in a balanced design their SS add to ss
        return (a.mean(0) - b.mean(0)) / np.sqrt(ss / df * (1 / len(a) + 1 / len(b))), df


def one_sample(x):
    n = len(x)
    return x.mean(0) / (x.std(0, ddof=1) / np.sqrt(n)), n - 1


def two_sample(a, b):
    na, nb = len(a), len(b)
    s2 = (((a - a.mean(0)) ** 2).sum(0) + ((b - b.mean(0)) ** 2).sum(0)) / (na + nb - 2)
    return (a.mean(0) - b.mean(0)) / np.sqrt(s2 * (1 / na + 1 / nb)), na + nb - 2


def bonferroni_t(df, n):
    return stats.t.isf(P_BONF / n / 2, df)


def fdr_t(t, df, q=Q_FDR):
    """The |t| of the Benjamini-Hochberg threshold at q, two-sided; inf when nothing passes."""
    p = np.sort(2 * stats.t.sf(np.abs(t), df))
    ok = np.flatnonzero(p <= q * np.arange(1, len(p) + 1) / len(p))
    return np.inf if len(ok) == 0 else stats.t.isf(p[ok[-1]] / 2, df)


def cut(t, df, b):
    """[B] the |t| cut under B1 (FDR) or B2 (the printed t > 3.93)."""
    return fdr_t(t, df) if b == "B1" else T_CUT


def above(t, c):
    """Voxels whose |t| passes the cut c, by sign."""
    return (t >= c, t <= -c) if np.isfinite(c) else (np.zeros(len(t), bool),) * 2


def regions(g):
    """[R] the regions the criteria name, as masks over a Group's voxels."""
    a, xyz = g.atlas, g.xyz
    gy = lambda *n: np.isin(a["gyrus"], n)
    ba = lambda *n: np.isin(a["cell"], [f"Brodmann area {k}" for k in n])
    side = {"L": a["hemisphere"] == "Left Cerebrum", "R": a["hemisphere"] == "Right Cerebrum"}
    cing = gy("Cingulate Gyrus")
    base = {
        "IFG": gy("Inferior Frontal Gyrus"),
        "ant insula": gy("Insula") & (xyz[:, 1] >= 3),
        "post insula": gy("Insula") & (xyz[:, 1] < 3),
        "ACC": ba(24, 32),
        "dACC": ba(24),
        "aMCC": cing & ba(24, 32),
        "MCC": cing & ba(24, 31),
        "SFG": gy("Superior Frontal Gyrus"),
        "SFG BA6": gy("Superior Frontal Gyrus") & ba(6),
        "BA6": ba(6),
        "putamen": a["cell"] == "Putamen",
        "precentral": gy("Precentral Gyrus"),
        "postcentral": gy("Postcentral Gyrus"),
        "STG": ba(22, 41, 42),
        "dlPFC": ba(9),
        "PHG": gy("Parahippocampal Gyrus"),
        "PHG BA34": ba(34),
        "SPL": gy("Superior Parietal Lobule") & ba(7),
        "MTG": gy("Middle Temporal Gyrus"),
        "BA22": ba(22),
        "temporal pole": ba(38),
        "precuneus": gy("Precuneus"),
        "dPCC": ba(31),
        "aPFC": ba(10),
    }
    out = {}
    for n, m in base.items():
        m = m & (side["L"] | side["R"])
        out[n] = m
        out[n + " L"], out[n + " R"] = m & side["L"], m & side["R"]
    return out


def clusters(g, mask, diagonal=False):
    """Clusters of the voxels in mask: mean coordinates, number of 3 mm voxels, size in 1 mm voxels."""
    vol = np.zeros(len(GRID), bool)
    vol[g.vox[mask]] = True
    lab, n = ndimage.label(vol.reshape(SHAPE), np.ones((3, 3, 3)) if diagonal else None)
    lab = lab.ravel()
    return [(GRID[lab == i].mean(0), int((lab == i).sum()), int((lab == i).sum() * VOX**3)) for i in range(1, n + 1)]
E
cat > $TMPDIR/grp.py <<'E'
import sys,pickle,glob; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np,pandas as pd,io
R=[pickle.load(open(p,"rb")) for p in sorted(glob.glob(sys.argv[1]+"/full/*.pkl"))]; print(len(R))
files=f.list_files(); P=pd.read_csv(io.StringIO(f.read_text(files,"participants.tsv")),sep="\t"); A=f.load_atlas(); t=f.load_template(); vox=f.brain_voxels(t)
G=f.Group(R,P,A,vox); rg=f.regions(G); n=len(G.vox); print("mask",len(vox),"covered",n,"bonf t",f.bonferroni_t(12,n)); print({k:int(v.sum()) for k,v in rg.items()})
for d in ("descending","ascending"):
  for dr in (0,5):
    print("=====",d,dr)
    for s in f.SEEDS:
        for fk in f.FK:
            x,df=G.drug_effect(s,fk,order=d,drop=dr); c=f.fdr_t(x,df); b,d2=G.baseline(s,fk,order=d,drop=dr); b2,d3=G.baseline(s,fk,False,order=d,drop=dr)
            print(s,fk,"drug max/min t",x.max().round(2),x.min().round(2),"FDR n+/-",[int(m.sum()) for m in f.above(x,c)],"t>3.93 n",[int(m.sum()) for m in f.above(x,3.93)],"| T0 absmax",np.abs(b).max().round(2),"n",int((np.abs(b)>=f.fdr_t(b,d2)).sum()),"two-sample n",int((np.abs(b2)>=f.fdr_t(b2,d3)).sum()))
names=lambda S,o:dict(AI=[f"IFG {S}",f"post insula {S}","aMCC","ACC","SFG",f"ant insula {o}",f"post insula {o}"],PI=["putamen L","putamen R","dACC","precentral","postcentral",f"ant insula {o}",f"post insula {o}"],PI1=[f"post insula {o}","putamen","PHG","MCC","precentral","postcentral","SPL"],AI1=["STG","dlPFC"])
for fk in f.FK:
    print("==",fk)
    for s in f.SEEDS:
        S="L" if s[2]=="l" else "R"; o="R" if S=="L" else "L"; N=names(S,o)
        for g in G.groups:
            for e in f.SESSIONS:
                x,df=G.within(g,e,s,fk); c=f.bonferroni_t(df,n); pos=x>=c
                print(s,g[:4],e,int(pos.sum()),int((x<=-c).sum()),{r:int((pos&rg[r]).sum()) for r in N[s[:2]]+(N["AI1"] if s[0]=="A" else N["PI1"])})
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/grp.py $TMPDIR
```

```
Exit code 1
52
Traceback (most recent call last):
  File "/tmp/claude-1001/grp.py", line 2, in <module>
    import insula_fc as f,numpy as np,pandas as pd,io
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/__init__.py", line 46, in <module>
    from pandas.core.api import (
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/api.py", line 46, in <module>
    from pandas.core.groupby import (
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/groupby/__init__.py", line 1, in <module>
    from pandas.core.groupby.generic import (
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/groupby/generic.py", line 62, in <module>
    from pandas.core.frame import DataFrame
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/frame.py", line 150, in <module>
    from pandas.core.generic import NDFrame
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/generic.py", line 123, in <module>
    from pandas.core.methods.describe import describe_ndframe
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/methods/describe.py", line 38, in <module>
    from pandas.io.formats.format import format_percentiles
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/io/formats/format.py", line 89, in <module>
[... 9 more lines not kept]
```

**Agent**

My script's name, `grp.py`, shadows a standard-library module. Renaming it and moving the results out of the script directory.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; mv $TMPDIR/grp.py $TMPDIR/w/groupmaps.py; $TMPDIR/v/bin/python -W ignore $TMPDIR/w/groupmaps.py $TMPDIR
```

```
52
mask 56467 covered 44196 bonf t 8.979251558481858
{'IFG': 1414, 'IFG L': 777, 'IFG R': 637, 'ant insula': 357, 'ant insula L': 181, 'ant insula R': 176, 'post insula': 777, 'post insula L': 399, 'post insula R': 378, 'ACC': 641, 'ACC L': 314, 'ACC R': 327, 'dACC': 298, 'dACC L': 143, 'dACC R': 155, 'aMCC': 377, 'aMCC L': 183, 'aMCC R': 194, 'MCC': 431, 'MCC L': 210, 'MCC R': 221, 'SFG': 1646, 'SFG L': 840, 'SFG R': 806, 'SFG BA6': 226, 'SFG BA6 L': 114, 'SFG BA6 R': 112, 'BA6': 1123, 'BA6 L': 596, 'BA6 R': 527, 'putamen': 451, 'putamen L': 227, 'putamen R': 224, 'precentral': 1660, 'precentral L': 923, 'precentral R': 737, 'postcentral': 1293, 'postcentral L': 717, 'postcentral R': 576, 'STG': 458, 'STG L': 282, 'STG R': 176, 'dlPFC': 436, 'dlPFC L': 231, 'dlPFC R': 205, 'PHG': 921, 'PHG L': 454, 'PHG R': 467, 'PHG BA34': 29, 'PHG BA34 L': 10, 'PHG BA34 R': 19, 'SPL': 231, 'SPL L': 118, 'SPL R': 113, 'MTG': 1769, 'MTG L': 1052, 'MTG R': 717, 'BA22': 314, 'BA22 L': 202, 'BA22 R': 112, 'temporal pole': 177, 'temporal pole L': 87, 'temporal pole R': 90, 'precuneus': 1937, 'precuneus L': 976, 'precuneus R': 961, 'dPCC': 408, 'dPCC L': 198, 'dPCC R': 210, 'aPFC': 330, 'aPFC L': 163, 'aPFC R': 167}
===== descending 0
AIlh ('F1', 'K1') drug max/min t 5.66 -4.71 FDR n+/- [0, 0] t>3.93 n [9, 22] | T0 absmax 4.15 n 0 two-sample n 0
AIlh ('F1', 'K2') drug max/min t 4.43 -4.6 FDR n+/- [0, 0] t>3.93 n [13, 15] | T0 absmax 4.39 n 0 two-sample n 0
AIlh ('F2', 'K1') drug max/min t 5.51 -4.94 FDR n+/- [0, 0] t>3.93 n [8, 11] | T0 absmax 4.26 n 0 two-sample n 0
AIlh ('F2', 'K2') drug max/min t 4.71 -4.9 FDR n+/- [0, 0] t>3.93 n [12, 19] | T0 absmax 4.33 n 0 two-sample n 0
AIrh ('F1', 'K1') drug max/min t 4.11 -4.37 FDR n+/- [0, 0] t>3.93 n [1, 5] | T0 absmax 4.97 n 0 two-sample n 0
AIrh ('F1', 'K2') drug max/min t 4.39 -4.43 FDR n+/- [0, 0] t>3.93 n [13, 2] | T0 absmax 5.14 n 0 two-sample n 0
AIrh ('F2', 'K1') drug max/min t 3.95 -4.15 FDR n+/- [0, 0] t>3.93 n [1, 2] | T0 absmax 4
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/qc.py <<'E'
import sys,pickle,glob; sys.path.insert(0,"entries/cera-2014")
import io,pandas as pd,insula_fc as f,numpy as np
R=[pickle.load(open(p,"rb")) for p in sorted(glob.glob(sys.argv[1]+"/full/*.pkl"))]
files=f.list_files(); P=pd.read_csv(io.StringIO(f.read_text(files,"participants.tsv")),sep="\t"); A=f.load_atlas(); vox=f.brain_voxels(f.load_template())
G=f.Group(R,P,A,vox); rg=f.regions(G)
cov=np.array([r["inbrain"].mean() for r in R]); i=np.argsort(cov)[:8]; print("coverage",cov.min(),np.median(cov),[(R[j]["sub"],R[j]["ses"],cov[j].round(3)) for j in i])
lost=~G.keep; x=f.GRID[vox]; print("lost by z",{int(z):round(lost[x[:,2]==z].mean(),2) for z in range(-54,80,9)})
T=np.array([r["t1_norm"][G.keep] for r in R]); C=np.corrcoef(T); np.fill_diagonal(C,0); k=[(r["sub"],r["ses"]) for r in R]
print("T1 best match other session same subject:",sum(k[C[j].argmax()][0]==k[j][0] for j in range(52)),[ (k[j],k[C[j].argmax()],C[j].max().round(3)) for j in range(52) if k[C[j].argmax()][0]!=k[j][0]][:6])
print("run hash unique",len({q["data_md5"] for r in R for q in r["info"]}))
S=sum(q["spectrum"] for r in R for q in r["info"]); 
for lag in (1,2,3,5): print("lag",lag,np.angle(sum(S[z+lag,z] for z in range(4,26-lag)))/(2*np.pi*.235))
z=np.array([[r["maps"][("descending",0,"F1","K1")][s][G.keep] for s in range(4)] for r in R])
print("mean z brain",z.mean((0,2)).round(3),"per session sd of brain mean",z.mean(2).std(0).round(3)); 
for s,n in enumerate(f.SEEDS):
    t,_=f.one_sample(z[::1,s]); print(n,"mean z / max t (52 sessions):",{r:(z[:,s][:,rg[r]].mean().round(2),t[rg[r]].max().round(1)) for r in ("ant insula L","ant insula R","post insula L","post insula R","putamen L","putamen R","dACC","ACC","SFG","precentral","STG")})
fd=np.array([np.abs(np.diff(r["params"],axis=0)*[50,50,50,1,1,1]).sum(1).mean() for r in R]); print("FD mean",fd.mean().round(3),fd.max().round(3))
print("wm,csf n",np.percentile([r["n_wm"] for r in R],[0,50,100]),np.percentile([r["n_csf"] for r in R],[0,50,100]),"epi at seeds rel",np.median([np.array(r["epi_seed"])/r["epi_norm"].max() for r in R],0).round(2))
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/w/qc.py $TMPDIR
```

```
coverage 0.8889439849823791 0.9186693112791542 [('21', 'post', np.float64(0.889)), ('21', 'pre', np.float64(0.891)), ('02', 'post', np.float64(0.896)), ('07', 'post', np.float64(0.899)), ('02', 'pre', np.float64(0.9)), ('15', 'pre', np.float64(0.901)), ('13', 'pre', np.float64(0.901)), ('07', 'pre', np.float64(0.902))]
lost by z {-54: np.float64(1.0), -45: np.float64(1.0), -36: np.float64(0.91), -27: np.float64(0.45), -18: np.float64(0.36), -9: np.float64(0.2), 0: np.float64(0.08), 9: np.float64(0.09), 18: np.float64(0.09), 27: np.float64(0.1), 36: np.float64(0.1), 45: np.float64(0.11), 54: np.float64(0.13), 63: np.float64(0.21), 72: np.float64(1.0)}
T1 best match other session same subject: 52 []
run hash unique 156
lag 1 0.0008159978751216108
lag 2 -0.03607425175886761
lag 3 -0.06870781277286289
lag 5 -0.10182188026532162
mean z brain [0.025 0.025 0.028 0.024] per session sd of brain mean [0.024 0.022 0.024 0.025]
AIlh mean z / max t (52 sessions): {'ant insula L': (np.float32(0.49), np.float64(61.8)), 'ant insula R': (np.float32(0.28), np.float64(20.4)), 'post insula L': (np.float32(0.07), np.float64(22.6)), 'post insula R': (np.float32(0.09), np.float64(11.9)), 'putamen L': (np.float32(0.12), np.float64(15.2)), 'putamen R': (np.float32(0.09), np.float64(12.9)), 'dACC': (np.float32(0.09), np.float64(9.4)), 'ACC': (np.float32(0.09), np.float64(11.8)), 'SFG': (np.float32(0.03), np.float64(8.8)), 'precentral': (np.float32(0.06), np.float64(23.0)), 'STG': (np.float32(0.13), np.float64(27.9))}
AIrh mean z / max t (52 sessions): {'ant insula L': (np.float32(0.24), np.float64(16.0)), 'ant insula R': (np.float32(0.6), np.float64(64.7)), 'post insula L': (np.float32(0.06), np.float64(15.6)), 'post insula R': (np.float32(0.18), np.float64(13.8)), 'putamen L': (np.float32(0.03), np.float64(5.9)), 'putamen R': (np.float32(0.15), np.float64(15.8)), 'dACC': (np.float32(0.1), np.float64(11.4)), 'ACC': (np.float32(0.09), np.float64(11.4)), 'SFG': (np.float32(0.01), np.float64(10
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/seg.py <<'E'
import sys,pickle,glob; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np
R=[pickle.load(open(p,"rb")) for p in sorted(glob.glob(sys.argv[1]+"/full/*.pkl"))]
print(sorted([(r["n_wm"],r["n_csf"],r["sub"],r["ses"]) for r in R])[:5]); print(sorted([(r["n_csf"],r["n_wm"],r["sub"],r["ses"]) for r in R])[-5:])
import ants
b=min(R,key=lambda r:r["n_wm"]); files=f.list_files(); T=f.load_template()
for s,e in ((b["sub"],b["ses"]),("01","pre")):
    t1=f._n4_2mm(f.read_nifti(files,f.t1_name(s,e))[0]); fx,fm=(f._to_ants(*t) for t in T)
    out=f._register(fx,t1,[("Rigid[0.25]","200x100","3x2","8x4"),("Affine[0.25]","200x100x10","3x2x1","8x4x2"),("SyN[0.2,3,0]","40x20","2x1","4x2")])
    bm=ants.apply_transforms(t1,fm,[out+"0GenericAffine.mat",out+"1InverseWarp.nii.gz"],whichtoinvert=[True,False],interpolator="nearestNeighbor")
    x=t1.numpy()[bm.numpy()>0]; print(s,e,"brain ml",len(x)*.008,"pct",np.percentile(x,[0,1,5,25,50,75,95,99,99.9,100]).round(0))
    sg=ants.atropos(a=t1,x=bm,i="kmeans[3]",m="[0.2,1x1x1]",c="[3,0]")["segmentation"].numpy()[bm.numpy()>0]
    print("atropos",[((sg==k).mean().round(3),x[sg==k].mean().round(0)) for k in (1,2,3)])
    from scipy.cluster.vq import kmeans2
    y=np.clip(x,*np.percentile(x,[0.5,99.5])); c=np.percentile(y,[5,40,80])
    for _ in range(50): l=np.abs(y[:,None]-c).argmin(1); c=np.array([y[l==k].mean() for k in range(3)])
    print("clipped kmeans",[((l==k).mean().round(3),c[k].round(0)) for k in range(3)])
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/w/seg.py $TMPDIR; date -u
```

```
[(120, 11694, '05', 'post'), (9583, 749, '02', 'pre'), (9635, 202, '02', 'post'), (9900, 1721, '12', 'pre'), (10063, 398, '18', 'post')]
[(1343, 11201, '04', 'post'), (1451, 10225, '12', 'post'), (1721, 9900, '12', 'pre'), (2215, 10677, '04', 'pre'), (11694, 120, '05', 'post')]
05 post brain ml 1566.672 pct [   6073.   64712.  153511.  346089.  467933.  613998.  744537.  811312.
  897594. 1917585.]
atropos [(np.float64(0.536), np.float32(331799.0)), (np.float64(0.45), np.float32(621781.0)), (np.float64(0.014), np.float32(846423.0))]
clipped kmeans [(np.float64(0.208), np.float64(212808.0)), (np.float64(0.419), np.float64(429757.0)), (np.float64(0.372), np.float64(656425.0))]
01 pre brain ml 1369.672 pct [   5566.   93299.  198739.  394238.  521758.  675031.  809416.  875433.
  933221. 1683715.]
atropos [(np.float64(0.211), np.float32(263984.0)), (np.float64(0.412), np.float32(480626.0)), (np.float64(0.376), np.float32(716796.0))]
clipped kmeans [(np.float64(0.208), np.float64(261286.0)), (np.float64(0.416), np.float64(479963.0)), (np.float64(0.376), np.float64(717320.0))]
Fri Jan  1 00:47:20 UTC 2027
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cera-2014/insula_fc.py";s=open(p).read()
a=s.index('    seg = ants.atropos('); b=s.index("    prob = {}")
s=s[:a]+'''    sd, sa = tissue_classes(t1.numpy(), bmask.numpy() > 0), _affine(t1)
'''+s[b:]
s=s.replace("(np.rint(sd) == k)","(sd == k)")
s=s.replace('''def anatomy(files,''','''def tissue_classes(x, brain):
    """k-means with three classes (1 CSF, 2 grey, 3 white matter) on the brain's T1w intensities.

    Intensities are clipped to their 0.5th and 99.5th percentiles, so that a few bright voxels at the
    brain's edge cannot take a class of their own. Started from fixed percentiles: nothing is random.
    """
    v = x[brain]
    v = np.clip(v, *np.percentile(v, [0.5, 99.5]))
    c = np.percentile(v, [5, 40, 80])
    for _ in range(100):
        k = np.abs(v[:, None] - c).argmin(1)
        new = np.array([v[k == i].mean() for i in range(3)])
        if np.abs(new - c).max() < 1e-4 * c[2]:
            break
        c = new
    out = np.zeros(x.shape, np.uint8)
    out[brain] = k + 1
    return out


def anatomy(files,''')
s=s.replace('"md5": md5, "r_template": r}','"md5": md5, "r_template": r,\n            "fractions": [float((sd == k).sum() / (sd > 0).sum()) for k in (1, 2, 3)], "brain_ml": float((sd > 0).sum() * 0.008)}')
s=s.replace('"anat_ses": anat_ses, "t1_md5"','"anat_ses": anat_ses, "fractions": A["fractions"], "brain_ml": A["brain_ml"], "t1_md5"')
s=s.replace('''    runs = np.repeat(RUNS, [d.shape[3] for d in st])
    near =''','''    mw2 = ndimage.binary_erosion(mw.reshape(SHAPE)).ravel()  # N2, see seed_maps
    runs = np.repeat(RUNS, [d.shape[3] for d in st])
    near =''')
s=s.replace('''        Y = []
        for d, L in zip(st, Ms):''','''        Y, raw_tissue = [], []
        for d, L in zip(st, Ms):''')
s=s.replace('''            v = np.zeros(len(GRID), np.float32)
''','''            v = np.zeros(len(GRID), np.float32)
            tis = np.empty((nt, 2))
''')
s=s.replace('''moved(in_epi[near], L[k]), 3)
''','''moved(in_epi[near], L[k]), 3)
                tis[k] = v[mw2].mean(), v[mc].mean()
''')
s=s.replace('''            Y.append(np.nan_to_num(''','''            tis = tis / tis.mean(0) * 100
            raw_tissue.append(tis - np.outer(t, (t @ tis) / (t @ t)))
            Y.append(np.nan_to_num(''')
s=s.replace('''        nuis = np.column_stack([Y[:, mw].mean(1), Y[:, mc].mean(1), par])
''','''        nuis = {"N1": np.column_stack([Y[:, mw].mean(1), Y[:, mc].mean(1), par]),
                "N2": np.column_stack([np.concatenate(raw_tissue), par])}
''')
a=s.index("        for drop in (0, 5):\n"); b=s.index("        if order == orders[0]:\n            seed_r")
s=s[:a]+'''        # the main reading, and each variant on its own
        for drop, n in ((0, "N1"), (5, "N1"), (0, "N2")) if order == orders[0] else ((0, "N1"),):
            for key, m in seed_maps(Yv, nuis[n], S, runs, drop).items():
                maps[(order, drop, n) + key] = m.astype(np.float32)
        if check is not None:
            check[order] = {"Y": Yv, "nuis": nuis, "S": S, "runs": runs}
'''+s[b:]
s=s.replace('''"n_csf": int(mc.sum()), "shift"''','''"n_wm2": int(mw2.sum()), "n_csf": int(mc.sum()), "shift"''')
s=s.replace('''    F1 is Fisher z''','''    nuis holds the mean WM and CSF signals and the six motion parameters. The paper averages "voxel time
    courses in each subject whole brain WM/CSF masks" (FC analysis) and does not say whether before or
    after smoothing. N1 takes them from the preprocessed, smoothed data, as the seeds are (main
    reading); N2 takes them before smoothing, with the WM mask eroded by a voxel, so that they carry
    less grey matter signal. Both are run [assumption].
    F1 is Fisher z''')
s=s.replace('def z(self, group, ses, seed, fk, order="descending", drop=0, exclude=()):','def z(self, group, ses, seed, fk, order="descending", drop=0, nuis="N1", exclude=()):').replace("[(order, drop) + fk]","[(order, drop, nuis) + fk]")
open(p,"w").write(s)
E
grep -n "atropos\|ANTS_RANDOM" entries/cera-2014/insula_fc.py
mkdir -p $TMPDIR/w; sed -e 's#/full"#/full2"#' -e 's/r=f.session(files,s,e,t);/c={}; r=f.session(files,s,e,t,check=c); import numpy as np; np.savez(f"{o}\/{s}{e}.npz",Y=c["descending"]["Y"],S=c["descending"]["S"],runs=c["descending"]["runs"],N1=c["descending"]["nuis"]["N1"],N2=c["descending"]["nuis"]["N2"]);/' -e 's/round(r\["r_template"\],2)/r["n_wm"],r["n_wm2"],r["n_csf"],np.round(r["fractions"],2),round(r["brain_ml"])/' $TMPDIR/all.py > $TMPDIR/w/all2.py
sed 's/f.SUBJECTS for e in f.SESSIONS/["05"] for e in ["post"]/' $TMPDIR/w/all2.py > $TMPDIR/w/one.py; $TMPDIR/v/bin/python -W ignore $TMPDIR/w/one.py $TMPDIR
```

```
05 post 99 10021 3609 333 [0.21 0.42 0.37] 1567 [2.1 1.9 7.1]
total min 1.6682072599728903
```

**Agent calls Bash**

```bash
date -u; $TMPDIR/v/bin/python -W ignore $TMPDIR/w/all2.py $TMPDIR | sort; date -u
```

```
Fri Jan  1 00:49:29 UTC 2027
01 post 157 9293 3310 468 [0.2  0.42 0.38] 1380 [2.5 2.  6.9]
01 pre 157 9397 3264 440 [0.21 0.42 0.38] 1370 [2.5 2.  7. ]
02 post 161 8522 2926 67 [0.18 0.46 0.36] 1399 [2.2 1.9 2.9]
02 pre 154 8285 2837 231 [0.22 0.43 0.35] 1386 [2.9 1.4 2.9]
03 post 162 9584 3682 433 [0.23 0.4  0.37] 1312 [2.5 1.4 4.3]
03 pre 154 9612 3567 156 [0.2  0.42 0.38] 1315 [1.9 1.5 2.9]
04 post 163 9988 3923 663 [0.23 0.4  0.37] 1344 [2.9 1.2 7.8]
04 pre 161 9394 3696 1177 [0.26 0.39 0.35] 1345 [3.6 3.1 7.7]
05 pre 155 10064 3658 357 [0.21 0.41 0.38] 1557 [1.9 2.2 8.2]
06 post 157 9835 3581 454 [0.19 0.42 0.39] 1507 [2.3 2.6 8.6]
06 pre 160 9988 3683 484 [0.2  0.41 0.39] 1487 [2.3 2.6 8.5]
07 post 161 9844 3776 136 [0.18 0.44 0.38] 1383 [2.7 2.3 7.4]
07 pre 159 9589 3729 229 [0.21 0.44 0.36] 1390 [2.4 2.7 5. ]
08 post 161 9448 3644 286 [0.22 0.42 0.36] 1367 [ 1.6  0.8 12.4]
08 pre 162 9490 3652 283 [0.22 0.42 0.36] 1367 [ 2.7 -0.2  6. ]
09 post 151 10623 4214 314 [0.21 0.41 0.38] 1358 [3.6 2.3 6.1]
09 pre 153 10325 4033 394 [0.22 0.4  0.38] 1351 [2.5 1.4 6.6]
10 post 158 10729 4304 333 [0.21 0.4  0.39] 1341 [1.7 2.8 4.4]
10 pre 163 10487 4263 536 [0.23 0.39 0.37] 1351 [2.7 2.4 4.5]
[... 34 more lines not kept]
```

**Agent**

Every session now segments normally (WM 34–40%, brain volumes consistent between a subject's sessions). Recomputing the group results compactly across all readings.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/g2.py <<'E'
import sys,pickle,glob; sys.path.insert(0,"entries/cera-2014")
import io,pandas as pd,insula_fc as f,numpy as np
R=[pickle.load(open(p,"rb")) for p in sorted(glob.glob(sys.argv[1]+"/full2/*.pkl"))]
files=f.list_files(); P=pd.read_csv(io.StringIO(f.read_text(files,"participants.tsv")),sep="\t"); A=f.load_atlas(); vox=f.brain_voxels(f.load_template())
G=f.Group(R,P,A,vox); rg=f.regions(G); n=len(G.vox); print("n vox",n)
V={"main":{},"asc":dict(order="ascending"),"drop5":dict(drop=5),"N2":dict(nuis="N2")}
print("DRUG: max t, min t, FDR+,FDR-,cut+,cut- | T0 |t|max, n pooled, n two-sample")
for v,kw in V.items():
    for s in f.SEEDS:
        for fk in f.FK:
            x,df=G.drug_effect(s,fk,**kw); b,d2=G.baseline(s,fk,**kw); b2,d3=G.baseline(s,fk,False,**kw)
            print(v,s,*fk,x.max().round(2),x.min().round(2),*[int(m.sum()) for m in f.above(x,f.fdr_t(x,df))],*[int(m.sum()) for m in f.above(x,3.93)],"|",np.abs(b).max().round(2),int((np.abs(b)>=f.fdr_t(b,d2)).sum()),int((np.abs(b2)>=f.fdr_t(b2,d3)).sum()))
names=["SFG BA6 L","SFG BA6 R","BA6 L","BA6 R","putamen L","putamen R","dACC L","dACC R","MTG L","MTG R","BA22 L","BA22 R","post insula L","temporal pole L","PHG L","PHG BA34 L","MCC","precuneus R","dPCC R","aPFC L"]
print("PIrh positive voxels per region at t>3.93")
for v,kw in V.items():
    for fk in f.FK:
        x,df=G.drug_effect("PIrh",fk,**kw); print(v,*fk,{r:int((rg[r]&(x>=3.93)).sum()) for r in names if (rg[r]&(x>=3.93)).sum()}, "clusters",[(c[0].round(0).tolist(),c[1]) for c in f.clusters(G,x>=3.93)][:8])
print("within, voxels positive / negative")
for v,kw in V.items():
    for fk in f.FK:
        print(v,*fk,{(s,g[0],e):(int((t>=f.bonferroni_t(d,n)).sum()),int((t<=-f.bonferroni_t(d,n)).sum())) for s in f.SEEDS for g in G.groups for e in f.SESSIONS for t,d in [G.within(g,e,s,fk,**kw)]})
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/w/g2.py $TMPDIR
```

```
n vox 44196
DRUG: max t, min t, FDR+,FDR-,cut+,cut- | T0 |t|max, n pooled, n two-sample
main AIlh F1 K1 5.69 -4.73 0 0 9 12 | 4.11 0 0
main AIlh F1 K2 4.35 -4.39 0 0 11 6 | 4.24 0 0
main AIlh F2 K1 5.55 -4.86 0 0 7 6 | 4.1 0 0
main AIlh F2 K2 4.53 -4.87 0 0 9 14 | 4.17 0 0
main AIrh F1 K1 4.24 -4.18 0 0 1 4 | 4.97 0 0
main AIrh F1 K2 4.63 -4.39 0 0 12 2 | 5.34 0 0
main AIrh F2 K1 4.07 -4.15 0 0 1 1 | 4.68 0 0
main AIrh F2 K2 4.49 -4.73 0 0 9 2 | 5.6 0 0
main PIlh F1 K1 5.17 -6.58 0 0 5 85 | 4.76 0 0
main PIlh F1 K2 5.63 -4.78 0 0 12 27 | 4.24 0 0
main PIlh F2 K1 4.67 -5.36 0 0 4 59 | 4.43 0 0
main PIlh F2 K2 5.09 -4.36 0 0 10 12 | 3.97 0 0
main PIrh F1 K1 4.86 -5.29 0 0 2 21 | 4.03 0 0
main PIrh F1 K2 4.64 -5.45 0 0 7 8 | 4.19 0 0
main PIrh F2 K1 5.14 -4.73 0 0 2 14 | 4.05 0 0
main PIrh F2 K2 4.84 -4.87 0 0 8 4 | 4.37 0 0
asc AIlh F1 K1 5.05 -4.91 0 0 24 36 | 4.05 0 0
asc AIlh F1 K2 4.81 -4.81 0 0 15 18 | 4.37 0 0
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ghost.py <<'E'
import sys; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np
from scipy import ndimage
from concurrent.futures import ThreadPoolExecutor
files=f.list_files()
def go(a):
    s,e=a; im,_=f.read_nifti(files,f.bold_name(s,e,1)); v=np.asarray(im.dataobj[...,0:3],np.float32).mean(3); aff=im.affine
    m=v>.25*np.percentile(v,99); m=ndimage.binary_opening(m); near=ndimage.binary_dilation(m,iterations=3)
    out=[]
    for ax in (0,1):
        g=np.roll(m,32,axis=ax)&~near; o=~near&~np.roll(near,32,axis=0)&~np.roll(near,32,axis=1); out.append(v[g].mean()/v[o].mean() if g.any() else np.nan)
    # MI of EPI with the T1w sampled at a z offset from the header position
    t,_=f.read_nifti(files,f.t1_name(s,e)) if f.t1_name(s,e) in files else (None,0)
    if t is None: return s,e,out,None,None
    T=ndimage.gaussian_filter(np.asarray(t.dataobj,np.float32),1.7); p=f.nib.affines.apply_affine(aff,np.argwhere(near)); y=v[near]
    def mi(d):
        x=f._sample(T,t.affine,p+d,1); h=np.histogram2d(x,y,32)[0]; h/=h.sum(); q=h.sum(1,keepdims=True)*h.sum(0,keepdims=True); k=h>0; return (h[k]*np.log(h[k]/q[k])).sum()
    dz=np.arange(-12,13,1.); c=[mi([0,0,d]) for d in dz]; return s,e,out,dz[int(np.argmax(c))],(round(c[12],3),round(max(c),3))
with ThreadPoolExecutor(4) as ex: R=list(ex.map(go,[(s,e) for s in f.SUBJECTS[::2] for e in f.SESSIONS]))
g=np.array([r[2] for r in R]); print("ghost ratio i axis median",np.nanmedian(g[:,0]).round(2),"j axis",np.nanmedian(g[:,1]).round(2),"j>i in",(g[:,1]>g[:,0]).sum(),"of",len(g))
print("best dz",[(r[0],r[1],r[3]) for r in R])
E
cat > $TMPDIR/w/thr.py <<'E'
import sys,pickle,glob; sys.path.insert(0,"entries/cera-2014")
import io,pandas as pd,insula_fc as f,numpy as np
R=[pickle.load(open(p,"rb")) for p in sorted(glob.glob(sys.argv[1]+"/full2/*.pkl"))]
files=f.list_files(); P=pd.read_csv(io.StringIO(f.read_text(files,"participants.tsv")),sep="\t"); A=f.load_atlas(); G=f.Group(R,P,A,f.brain_voxels(f.load_template())); rg=f.regions(G); fk=("F1","K1")
tab={("AIlh","MODAFINIL"):113859,("AIrh","MODAFINIL"):139025,("PIlh","MODAFINIL"):111224,("PIrh","MODAFINIL"):97364}
for (s,g),mm in tab.items():
    t,df=G.within(g,"pre",s,fk); k=round(mm/27); c=np.sort(t)[::-1][k]; print(s,g,"Table 2 mm3",mm,"=",k,"voxels; t that gives as many",c.round(2),"p two-sided",2*f.stats.t.sf(c,df))
x,df=G.drug_effect("PIrh",fk)
T1=[("SFG R lat",55.3,-4.1,23.1),("MTG R",46.9,-40.7,15.8),("put R",27.8,9,1.1),("precun R",18.1,-55.9,28.5),("ACC R",10.2,-20,31.5),("SFG R med",.6,-13.9,55.4),("dPCC R",2.7,-20,37.9),("ACC L",-12.7,-2.9,31.7),("put L",-22.8,1,-4.7),("PI/TP L",-45.4,-4,-.1),("aPFC L",-33.2,26.9,20.2)]
for n,*c in T1:
    d=np.linalg.norm(G.xyz-np.array(c),axis=1); m=d<=6; print(n,"nearest dist",d.min().round(1),"t nearest",x[d.argmin()].round(2),"max within 6 mm",x[m].max().round(2) if m.any() else None,"mean",x[m].mean().round(2) if m.any() else None)
d=G.z("MODAFINIL","post","PIrh",fk)-G.z("MODAFINIL","pre","PIrh",fk)
for F in f.FK:
    d=G.z("MODAFINIL","post","PIrh",F)-G.z("MODAFINIL","pre","PIrh",F); t,df=f.one_sample(d); print(F,"paired drug max",t.max().round(2),"FDR n",int((np.abs(t)>=f.fdr_t(t,df)).sum()),"t>3.93 pos",int((t>3.93).sum()),"in MCC",int((t[rg["MCC"]]>3.93).sum()),"MCC max",t[rg["MCC"]].max().round(2))
E
($TMPDIR/v/bin/python -W ignore $TMPDIR/w/ghost.py & $TMPDIR/v/bin/python -W ignore $TMPDIR/w/thr.py $TMPDIR; wait); date -u
```

```
AIlh MODAFINIL Table 2 mm3 113859 = 4217 voxels; t that gives as many 3.39 p two-sided 0.005378028990380899
AIrh MODAFINIL Table 2 mm3 139025 = 5149 voxels; t that gives as many 3.13 p two-sided 0.008772539080307732
PIlh MODAFINIL Table 2 mm3 111224 = 4119 voxels; t that gives as many 3.48 p two-sided 0.004506627223868139
PIrh MODAFINIL Table 2 mm3 97364 = 3606 voxels; t that gives as many 3.11 p two-sided 0.009021916788040193
SFG R lat nearest dist 1.9 t nearest -0.9 max within 6 mm 0.31 mean -0.65
MTG R nearest dist 1.9 t nearest 0.41 max within 6 mm 0.84 mean -0.26
put R nearest dist 1.4 t nearest -1.04 max within 6 mm 0.34 mean -0.86
precun R nearest dist 1.9 t nearest -0.8 max within 6 mm 0.7 mean -0.58
ACC R nearest dist 2.2 t nearest -1.36 max within 6 mm -0.12 mean -1.14
SFG R med nearest dist 1.9 t nearest -0.16 max within 6 mm 0.89 mean 0.04
dPCC R nearest dist 1.5 t nearest -0.78 max within 6 mm -0.22 mean -1.01
ACC L nearest dist 1.5 t nearest 0.4 max within 6 mm 1.3 mean -0.3
put L nearest dist 2.0 t nearest -0.72 max within 6 mm 1.08 mean -0.36
PI/TP L nearest dist 1.1 t nearest 0.41 max within 6 mm 1.17 mean 0.11
aPFC L nearest dist 0.8 t nearest -2.16 max within 6 mm -0.15 mean -2.04
('F1', 'K1') paired drug max 6.69 FDR n 0 t>3.93 pos 56 in MCC 0 MCC max 2.79
('F1', 'K2') paired drug max 7.81 FDR n 0 t>3.93 pos 87 in MCC 0 MCC max 2.3
('F2', 'K1') paired drug max 7.24 FDR n 0 t>3.93 pos 47 in MCC 0 MCC max 2.35
('F2', 'K2') paired drug max 6.78 FDR n 0 t>3.93 pos 69 in MCC 0 MCC max 2.47
ghost ratio i axis median 0.6 j axis 1.45 j>i in 26 of 26
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb")); print(nb["metadata"],nb["nbformat"],nb["nbformat_minor"],len(nb["cells"]))
for c in nb["cells"][:6]+nb["cells"][-2:]: print("-----",c["cell_type"],c["metadata"],c.get("id")); print("".join(c["source"])[:2500])
E
grep -n "def check\|errors.append\|problem(" tools/entry.py | head -80; cat schemas/entry.schema.json | head -c 5000
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5 59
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

[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/record.schema.json')) ; print(json.dumps(s)[:200])
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s)[:14000])"
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "The record of one Encore check", "description": "What `encore check` writes as record.json beside report.md: which paper file and 
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "p
[... 1 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/96e37260eabf630f2e03835b148e5e53/dataviz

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
sed -n 60,420p tools/entry.py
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
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/cera-2014/insula_fc.py <<'E'


def _one(job):
    return session(*job)


def load_all(files, template, workers=4):
    """Every session, preprocessed in parallel processes (about 1.6 GB of memory each)."""
    import multiprocessing
    from concurrent.futures import ProcessPoolExecutor

    jobs = [(files, sub, ses, template) for sub in SUBJECTS for ses in SESSIONS]
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as pool:
        return list(pool.map(_one, jobs))
E
cat > $TMPDIR/w/build.py <<'PY'
import nbformat as N, sys, json, os
C=[]
def md(s): C.append(N.v4.new_markdown_cell(s.strip()))
def code(s,*t): C.append(N.v4.new_code_cell(s.strip(),metadata={"tags":list(t)} if t else {}))
T=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
def concl(k): md(T.get(k,"**Result: TODO.** "+k))

md(T.get("header","# header"))
code('''
import insula_fc as fc  # first: it sets one linear-algebra thread per process

import io
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from scipy import ndimage

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)

started = time.time()
files = fc.list_files()
participants = pd.read_csv(io.StringIO(fc.read_text(files, "participants.tsv")), sep="\\t")
template, atlas = fc.load_template(), fc.load_atlas()
results = fc.load_all(files, template)
G = fc.Group(results, participants, atlas, fc.brain_voxels(template))
REG = fc.regions(G)
NVOX = len(G.vox)
print(f"{len(results)} sessions of {fc.DATASET} snapshot {fc.TAG} preprocessed in {(time.time() - started) / 60:.0f} min")
''')
md('''
## Data check

What was loaded, and each description checked against the files.
''')
code('''
runs = pd.DataFrame([{k: v for k, v in i.items() if k not in ("global", "spectrum")} for r in results for i in r["info"]])
print("Participants by group:", participants.study_group.value_counts().to_dict(), "; sex:", participants.gender.unique().tolist(),
      "; handedness:", participants.handedness.unique().tolist())
print("Runs per session:", runs.groupby(["sub", "ses"]).size().unique().tolist(), "; runs in all:", len(runs))
print("Image shapes:", runs["shape"].value_counts().to_dict())
print(f"TR in the headers: {runs.tr.min():.4f} to {runs.tr.max():.4f} s (original study: 1671 ms)")
print("Runs with the same voxel data as another run:", int(runs.data_md5.duplicated().sum()))
print("All runs of a session share one affine:", bool(runs.affine_same.all()))
print(f"Mean signal of the first 5 volumes over the rest: {runs.first5.min():.4f} to {runs.first5.max():.4f}")
md5_ok = all(files[fc.bold_name(r.sub, r.ses, r.run)]["id"].endswith(f"--{r.md5}.nii.gz") for r in runs.itertuples())
print("Every BOLD file matches the MD5 in its snapshot id:", md5_ok)

q = pd.DataFrame([{"sub": r["sub"], "ses": r["ses"], "anat": r["anat_ses"], "r_template": r["r_template"], "brain_ml": r["brain_ml"],
                   "csf": r["fractions"][0], "gm": r["fractions"][1], "wm": r["fractions"][2], "n_wm": r["n_wm"], "n_wm_eroded": r["n_wm2"],
                   "n_csf": r["n_csf"], "covered": r["inbrain"].mean(),
                   "fd_mm": np.abs(np.diff(r["params"], axis=0) * [50, 50, 50, 1, 1, 1]).sum(1).mean(),
                   "max_shift_mm": np.abs(r["params"][:, 3:]).max()} for r in results])
q["group"] = q["sub"].map(lambda s: participants.set_index("participant_id").study_group[f"sub-{s}"])
print("\\nPreprocessing, per session:")
print(q.round(3).to_string(index=False))
print("\\nFramewise displacement (mm), mean by group and session:")
print(q.groupby(["group", "ses"]).fd_mm.mean().round(3).to_string())
print(f"\\nVoxels: {len(G.keep)} in the template's brain mask, {NVOX} covered by every session and analysed")

t1 = np.array([r["t1_norm"][G.keep] for r in results])
cc = np.corrcoef(t1)
np.fill_diagonal(cc, 0)
same = [results[i]["sub"] == results[cc[i].argmax()]["sub"] for i in range(len(results))]
print("Sessions whose T1w image is most like the same subject's other session:", sum(same), "of", len(same),
      "(sub-08 uses one image twice)")
''',"sanity")
md(T.get("sanity","sanity text"))
code('''
# The order of the slices is not in the files. Breathing (0.18 to 0.29 Hz) is sampled without aliasing at this TR,
# so a slice read later shows it later. Interleaved reading would put neighbours about half a TR apart.
S = sum(i["spectrum"] for r in results for i in r["info"])
per_slice = 1.671 / 30
for lag in (1, 2, 3, 5):
    got = np.angle(sum(S[z + lag, z] for z in range(4, 26 - lag))) / (2 * np.pi * 0.235)
    print(f"slices {lag} apart: {got:+.3f} s; expected ascending {lag * per_slice:+.3f}, descending {-lag * per_slice:+.3f}"
          + (", odd then even about +/-0.84" if lag % 2 else ""))
sidecar = eval(fc.read_text(files, fc.bold_name("01", "pre", 1).replace(".nii.gz", ".json")))
print("SliceTiming in the sidecar:", "SliceTiming" in sidecar, "; in task-rest_bold.json:", "SliceTiming" in fc.read_text(files, "task-rest_bold.json"))
''',"sanity","finding-slice-timing")
md(T.get("slice","slice text"))
code('''
have = [(s, e) for s in fc.SUBJECTS for e in fc.SESSIONS if fc.t1_name(s, e) in files]
print("Sessions without a T1w image:", [(s, e) for s in fc.SUBJECTS for e in fc.SESSIONS if (s, e) not in have])
''',"finding-missing-t1w")
code('''
shapes = {i["shape"][3] for r in results for i in r["info"]}
print("Volumes per run in the files:", shapes, "; original study, Rs-fMRI acquisition: 140")
print("README or sidecar explains the difference:", any("volume" in fc.read_text(files, n).lower() for n in ("README", "task-rest_bold.json")))
''',"finding-volumes")
code('''
# Where the T1w header puts the brain against the EPI header of the same session, without any registration:
# the mutual information of the first EPI volume and the T1w image read at the same scanner position plus dz.
def best_dz(sub, ses):
    epi, _ = fc.read_nifti(files, fc.bold_name(sub, ses, 1))
    t1w, _ = fc.read_nifti(files, fc.t1_name(sub, ses))
    v = np.asarray(epi.dataobj[..., 0], np.float32)
    near = ndimage.binary_dilation(v > 0.25 * np.percentile(v, 99), iterations=3)
    xyz = fc.nib.affines.apply_affine(epi.affine, np.argwhere(near))
    smooth = ndimage.gaussian_filter(np.asarray(t1w.dataobj, np.float32), 1.7)
    mi = []
    for dz in range(-14, 15):
        h = np.histogram2d(fc._sample(smooth, t1w.affine, xyz + [0, 0, dz], 1), v[near], 32)[0]
        h /= h.sum()
        e, k = h.sum(1, keepdims=True) * h.sum(0, keepdims=True), h > 0
        mi.append((h[k] * np.log(h[k] / e[k])).sum())
    return range(-14, 15)[int(np.argmax(mi))]


dz = {(s, e): best_dz(s, e) for s in fc.SUBJECTS[::3] for e in fc.SESSIONS}
print("dz (mm) that best matches the two headers, every third subject:", dz)
sh = np.array([r["shift"] for r in results if r["anat_ses"] == r["ses"]])
print("Shift found by the rigid coregistration, 51 sessions with their own T1w image, EPI minus T1w position:")
print(pd.DataFrame(sh, columns=["x", "y", "z"]).describe().loc[["mean", "std", "min", "max"]].round(1).to_string())
''',"finding-header-offset")
code('''
# The N/2 ghost of an EPI lies half a field of view away along the phase-encoding axis.
def ghost(sub, ses):
    epi, _ = fc.read_nifti(files, fc.bold_name(sub, ses, 1))
    v = np.asarray(epi.dataobj[..., :3], np.float32).mean(3)
    head = ndimage.binary_opening(v > 0.25 * np.percentile(v, 99))
    near = ndimage.binary_dilation(head, iterations=3)
    air = ~near & ~np.roll(near, 32, 0) & ~np.roll(near, 32, 1)
    return [v[np.roll(head, 32, axis) & ~near].mean() / v[air].mean() for axis in (0, 1)]


gh = np.array([ghost(s, "pre") for s in fc.SUBJECTS])
print("Sidecar PhaseEncodingDirection:", sidecar["PhaseEncodingDirection"], "; PreparationDirection:", sidecar["PreparationDirection"])
print(f"Signal at the ghost's place over other air, median of 26 runs: along i {np.median(gh[:, 0]):.2f}, along j {np.median(gh[:, 1]):.2f}; "
      f"larger along j in {(gh[:, 1] > gh[:, 0]).sum()} of 26")
''',"finding-phase-encoding")
code('''
print("Columns of participants.tsv:", participants.columns.tolist())
readme = fc.read_text(files, "README") + fc.read_text(files, "dataset_description.json") + fc.read_text(files, "task-rest_bold.json")
print("The metadata gives the dose in mg:", "mg" in readme.replace("mgh", ""), "; the delay of three hours:", "three hours" in readme or "3 h" in readme)
print("participants.json present:", "participants.json" in files, "; sessions files:", [f for f in files if f.endswith("sessions.tsv")])
''',"finding-participants")
md(T.get("findings","findings text"))
md('''
## How the claims are tested

Each claim is a function that applies its criterion to one reading. Readings F (F1, F2), K (K1, K2)
and, for between-group maps, B (B1, B2) are those of the claims file; F1, K1, B1 is the main one.
Three choices that the paper leaves open and the claims file does not list are varied one at a time,
each with every F, K and B reading:

- `ascending`: slices read from the bottom up (the main setting is descending);
- `drop5`: the first five volumes of each run left out, for the 140 volumes the original study reports;
- `N2`: WM and CSF signals taken before smoothing, with an eroded WM mask.
''')
code('''
SETTINGS = {"main": {}, "ascending": {"order": "ascending"}, "drop5": {"drop": 5}, "N2": {"nuis": "N2"}}
GROUPS = ("MODAFINIL", "PLACEBO")
IPSI = {"AIlh": "L", "AIrh": "R", "PIlh": "L", "PIrh": "R"}
CONTRA = {"AIlh": "R", "AIrh": "L", "PIlh": "R", "PIrh": "L"}
OUT = {}


def graded(found, total, half=True):
    return "reproduced" if found == total else "partially_reproduced" if half and found >= total / 2 else "not_reproduced"


def run_readings(claim, judge, between=True):
    """judge(fk, b, kw) -> (outcome, detail); prints every reading and keeps the main one."""
    rows = []
    for name, kw in SETTINGS.items():
        for fk in fc.FK:
            for b in fc.B_READINGS if between else ("",):
                outcome, detail = judge(fk, b, kw)
                rows.append({"setting": name, "F": fk[0], "K": fk[1], **({"B": b} if between else {}), "outcome": outcome, **detail})
    t = pd.DataFrame(rows)
    OUT[claim] = t.outcome[0]
    print(t.to_string(index=False))
    print(f"\\nMain reading: {t.outcome[0]}; outcomes over the claims file's readings:", t[t.setting == "main"].outcome.value_counts().to_dict(),
          "; over all settings:", t.outcome.value_counts().to_dict())
    return t


def within_map(group, ses, seed, fk, **kw):
    """Voxels of a positive within-group map that pass the Bonferroni threshold, and the t map."""
    t, df = G.within(group, ses, seed, fk, **kw)
    return t >= fc.bonferroni_t(df, NVOX), t


def found_in(mask, names):
    return {n: int((mask & REG[n]).sum()) for n in names}


print(f"Bonferroni: p < 0.05 two-sided over {NVOX} voxels is t(12) > {fc.bonferroni_t(12, NVOX):.2f}")
print("Voxels of each region in the analysed mask:")
print({n: int(m.sum()) for n, m in REG.items()})
''')
md('''
## Before treatment: no difference between the groups

> At T0, no differences were found in the two groups as far as FC of the four insular subregions with a p<0.02 FDR corrected

`t0-no-group-difference`
''')
code('''
def judge(fk, b, kw):
    d, n = {}, 0
    for s in fc.SEEDS:
        t, df = G.baseline(s, fk, **kw)
        k = int((np.abs(t) >= fc.cut(t, df, b)).sum())
        t2, df2 = G.baseline(s, fk, pooled=False, **kw)
        d[s + " max|t|"], d[s + " n"] = round(np.abs(t).max(), 2), k
        d[s + " n two-sample"] = int((np.abs(t2) >= fc.cut(t2, df2, b)).sum())
        n += k
    return ("reproduced" if n == 0 else "not_reproduced"), d


_ = run_readings("t0-no-group-difference", judge)
''',"claim:t0-no-group-difference")
concl("t0-no-group-difference")
md('''
## Within-group maps at T0

> AIlh and AIrh showed significant FC with the ipsilateral inferior frontal gyrus (IFG), the posterior insular cortex, the anterior middle cingulate cortex (aMCC), the ACC, the superior frontal gyrus (SFG), the contralateral anterior and posterior insula.

`t0-anterior-insula-fc`
''')
code('''
def anterior_regions(s):
    return [f"IFG {IPSI[s]}", f"post insula {IPSI[s]}", "aMCC", "ACC", "SFG", f"ant insula {CONTRA[s]}", f"post insula {CONTRA[s]}"]


def posterior_regions(s):
    return ["putamen L", "putamen R", "dACC", "precentral", "postcentral", f"ant insula {CONTRA[s]}", f"post insula {CONTRA[s]}"]


def judge_regions(seeds, names, ses):
    def judge(fk, b, kw):
        n = {(s, g): sum(v > 0 for v in found_in(within_map(g, ses, s, fk, **kw)[0], names(s)).values()) for s in seeds for g in GROUPS}
        total = sum(len(names(s)) for s in seeds) * 2
        return graded(sum(n.values()), total), {f"{s} {g[:4]}": v for (s, g), v in n.items()} | {"pairs found": sum(n.values()), "of": total}
    return judge


def show_regions(seeds, names, ses, fk=("F1", "K1")):
    """Voxels above the threshold in each region, and the region's largest t, main setting."""
    for s in seeds:
        for g in GROUPS:
            m, t = within_map(g, ses, s, fk)
            print(f"{s} {g:9} {ses}: {int(m.sum())} voxels ({int(m.sum() * 27)} mm3);",
                  ", ".join(f"{n} {k} (max t {t[REG[n]].max():.1f})" for n, k in found_in(m, names(s)).items()))


show_regions(("AIlh", "AIrh"), anterior_regions, "pre")
print()
_ = run_readings("t0-anterior-insula-fc", judge_regions(("AIlh", "AIrh"), anterior_regions, "pre"), between=False)
''',"claim:t0-anterior-insula-fc")
concl("t0-anterior-insula-fc")
md('''
> For PIlh and PIrh, FC was found with the putamen bilaterally, the dorsal ACC and the precentral and postcentral gyri as well as with the contralateral anterior and posterior insulae.

`t0-posterior-insula-fc`
''')
code('''
show_regions(("PIlh", "PIrh"), posterior_regions, "pre")
print()
_ = run_readings("t0-posterior-insula-fc", judge_regions(("PIlh", "PIrh"), posterior_regions, "pre"), between=False)
''',"claim:t0-posterior-insula-fc")
concl("t0-posterior-insula-fc")
md('''
### How the map sizes compare with Table 2

The paper's clusters are far larger than these. This is not part of a criterion. It asks which
threshold would give maps as large as those of Table 2 (T0, drug group; its clusters summed here, read
as 1 mm voxels), and what the seeds are connected with when all 52 sessions are pooled.
''')
code('''
table2 = {"AIlh": 44739 + 186 + 8517 + 10995 + 49422, "AIrh": 70971 + 23859 + 5600 + 2167 + 30606 + 5522,
          "PIlh": 44235 + 4060 + 62929, "PIrh": 55307 + 122 + 6387 + 8458 + 26362 + 728}
for s, mm3 in table2.items():
    m, t = within_map("MODAFINIL", "pre", s, ("F1", "K1"))
    c = np.sort(t)[::-1][round(mm3 / 27)]
    print(f"{s}: Table 2 {mm3} mm3, here {int(m.sum()) * 27} mm3 at t > {fc.bonferroni_t(12, NVOX):.2f}; the same size needs t > {c:.2f} "
          f"(uncorrected two-sided p = {2 * fc.stats.t.sf(c, 12):.4f})")
print("\\nAll 52 sessions in one test (sessions of a subject are not independent; shown for the pattern only), largest t in each region:")
for s in fc.SEEDS:
    z = np.concatenate([G.z(g, e, s, ("F1", "K1")) for g in GROUPS for e in fc.SESSIONS])
    t, _ = fc.one_sample(z)
    print(s, {n: round(float(t[REG[n]].max()), 1) for n in ("IFG L", "IFG R", "ant insula L", "ant insula R", "post insula L", "post insula R", "ACC",
                                                    "SFG", "putamen L", "putamen R", "precentral", "postcentral")})
''')
code('''
DIV = LinearSegmentedColormap.from_list("div", ["#184f95", "#6da7ec", "#e6e6e3", "#ec835a", "#a32e12"])


def slices(maps, zs, vmax, title, label):
    """t maps on axial slices, left of the brain on the left; grey is t = 0, white is not analysed."""
    fig, ax = plt.subplots(len(maps), len(zs), figsize=(1.55 * len(zs), 1.95 * len(maps) + 0.5), squeeze=False)
    for r, (name, t) in enumerate(maps.items()):
        vol = np.full(len(fc.GRID), np.nan)
        vol[G.vox] = t
        vol = vol.reshape(fc.SHAPE)
        for c, z in enumerate(zs):
            a = ax[r, c]
            im = a.imshow(vol[:, :, int(np.argmin(np.abs(fc.GRID_Z - z)))].T, origin="lower", cmap=DIV, vmin=-vmax, vmax=vmax,
                          extent=[-76.5, 76.5, -112.5, 79.5], interpolation="nearest")
            a.set_xticks([])
            a.set_yticks([])
            a.spines[:].set_visible(False)
            if r == 0:
                a.set_title(f"z = {z}", fontsize=8, color="#52514e")
            if c == 0:
                a.set_ylabel(name, fontsize=8, color="#0b0b0b")
    fig.suptitle(title, fontsize=10, x=0.02, ha="left")
    fig.colorbar(im, ax=ax, shrink=0.6, label=label)
    plt.show()
    for name, t in maps.items():
        print(f"{name}: t from {t.min():.1f} to {t.max():.1f}; {int((np.abs(t) > vmax).sum())} of {len(t)} voxels beyond the colour scale")


slices({f"{s} {g[:4].lower()}.": within_map(g, "pre", s, ("F1", "K1"))[1] for s in fc.SEEDS for g in GROUPS}, [-12, -3, 3, 9, 30, 42, 54], 9,
       "Within-group maps at T0 (the Bonferroni threshold is the end of the colour scale)", "t (12 df)")
''')
md('''
## Anterior and posterior patterns

> Posterior and anterior insular cortices showed differential functional behavior

`anterior-posterior-patterns-differ`
''')
code('''
FRONTAL = REG["IFG"] | REG["SFG"]
SENSORIMOTOR = REG["putamen"] | REG["precentral"] | REG["postcentral"]


def shares(fk, kw, ses):
    rows = []
    for h in ("lh", "rh"):
        for g in GROUPS:
            a, p = (within_map(g, ses, x + h, fk, **kw)[0] for x in ("AI", "PI"))
            rows.append({"hemisphere": h, "group": g, "frontal, anterior seed": a[FRONTAL].mean(), "frontal, posterior seed": p[FRONTAL].mean(),
                         "sensorimotor, anterior seed": a[SENSORIMOTOR].mean(), "sensorimotor, posterior seed": p[SENSORIMOTOR].mean()})
    return pd.DataFrame(rows)


def judge(fk, b, kw):
    d = {}
    for ses in fc.SESSIONS:
        t = shares(fk, kw, ses)
        d[ses + " frontal"] = int((t.iloc[:, 2] > t.iloc[:, 3]).sum())
        d[ses + " sensorimotor"] = int((t.iloc[:, 5] > t.iloc[:, 4]).sum())
    return graded(d["pre frontal"] + d["pre sensorimotor"], 8), d


for ses in fc.SESSIONS:
    print(f"Percent of the region set above the threshold, {ses}, main reading:")
    t = shares(("F1", "K1"), {}, ses)
    t.iloc[:, 2:] *= 100
    print(t.round(2).to_string(index=False), "\\n")
print("Comparisons that go the stated way, of 4 each (T0, 'pre', decides):")
_ = run_readings("anterior-posterior-patterns-differ", judge, between=False)
''',"claim:anterior-posterior-patterns-differ")
concl("anterior-posterior-patterns-differ")
md('''
## Within-group maps at T1

> At T1, both study groups showed FC maps for AIlh and AIrh that were largely similar to the ones found at T0.

`t1-anterior-insula-largely-similar`
''')
code('''
def judge(fk, b, kw):
    at0 = kept = 0
    d = {}
    for s in ("AIlh", "AIrh"):
        for g in GROUPS:
            a, b_ = (found_in(within_map(g, e, s, fk, **kw)[0], anterior_regions(s)) for e in fc.SESSIONS)
            first = [n for n in a if a[n]]
            k = [n for n in first if b_[n]]
            at0, kept = at0 + len(first), kept + len(k)
            d[f"{s} {g[:4]}"] = f"{len(k)}/{len(first)}"
    return graded(kept, at0), d | {"kept": kept, "of": at0}


for s in ("AIlh", "AIrh"):
    for g in GROUPS:
        (m0, t0), (m1, t1_) = (within_map(g, e, s, ("F1", "K1")) for e in fc.SESSIONS)
        z0, z1 = (G.z(g, e, s, ("F1", "K1")).mean(0) for e in fc.SESSIONS)
        print(f"{s} {g:9}: Dice {2 * (m0 & m1).sum() / (m0.sum() + m1.sum()):.2f}, spatial correlation of the mean z maps {np.corrcoef(z0, z1)[0, 1]:.3f}")
print("\\nRegions found at T0 that are found at T1:")
_ = run_readings("t1-anterior-insula-largely-similar", judge, between=False)
show_regions(("AIlh", "AIrh"), anterior_regions, "post")
''',"claim:t1-anterior-insula-largely-similar")
concl("t1-anterior-insula-largely-similar")
md('''
> AIlh and AIrh showed significant FC with the above listed T0 regions with the addition of the superior temporal gyrus (STG) and the dorsolateral prefrontal cortex (dlPFC).

`t1-anterior-insula-adds-stg-dlpfc`
''')
code('''
def judge(fk, b, kw):
    a = new = 0
    d = {}
    for s in ("AIlh", "AIrh"):
        for g in GROUPS:
            m0, m1 = (found_in(within_map(g, e, s, fk, **kw)[0], ["STG", "dlPFC"]) for e in fc.SESSIONS)
            a += sum(v > 0 for v in m1.values())
            new += sum(m1[n] > 0 and m0[n] == 0 for n in m1)
            d[f"{s} {g[:4]} STG,dlPFC T0>T1"] = f"{m0['STG']},{m0['dlPFC']}>{m1['STG']},{m1['dlPFC']}"
    best = max(a, new)
    return graded(best, 8), d | {"(a) pairs": a, "(b) pairs": new}


_ = run_readings("t1-anterior-insula-adds-stg-dlpfc", judge, between=False)
show_regions(("AIlh", "AIrh"), lambda s: ["STG", "dlPFC"], "post")
''',"claim:t1-anterior-insula-adds-stg-dlpfc")
concl("t1-anterior-insula-adds-stg-dlpfc")
md('''
> At T1, maps for PIlh and PIrh indicated FC with the contralateral posterior/middle insula, the putamen, the parahyppocampus, the MCC, the precentral/postcentral gyri, and the superior parietal lobule (SPL).

`t1-posterior-insula-fc`
''')
code('''
def t1_regions(s):
    return [f"post insula {CONTRA[s]}", "putamen", "PHG", "MCC", "precentral", "postcentral", "SPL"]


def judge(fk, b, kw):
    f = {(s, g): {n for n, v in found_in(within_map(g, "post", s, fk, **kw)[0], t1_regions(s)).items() if v} for s in ("PIlh", "PIrh") for g in GROUPS}
    pairs = sum(len(v) for v in f.values())
    either = sum(len(f[s, "MODAFINIL"] | f[s, "PLACEBO"]) for s in ("PIlh", "PIrh"))
    return ("reproduced" if either == 14 else graded(pairs, 28)), {"pairs in both groups": pairs, "of": 28, "regions in either group": either, "of ": 14}


show_regions(("PIlh", "PIrh"), t1_regions, "post")
print()
_ = run_readings("t1-posterior-insula-fc", judge, between=False)
''',"claim:t1-posterior-insula-fc")
concl("t1-posterior-insula-fc")
md('''
## The effect of modafinil

The contrast T1(drug>placebo) > T0(drug>placebo) for each seed.

> AIlh, AIrh and PIlh showed no significant differences.

`no-drug-effect-other-seeds`
''')
code('''
def effect(seed, fk, b, kw):
    """The drug effect's t map, and its positive and negative voxels above the cut."""
    t, df = G.drug_effect(seed, fk, **kw)
    return (t, *fc.above(t, fc.cut(t, df, b)))


def judge(fk, b, kw):
    d, n = {}, 0
    for s in ("AIlh", "AIrh", "PIlh"):
        t, pos, neg = effect(s, fk, b, kw)
        d[s + " t range"] = f"{t.min():.2f}..{t.max():.2f}"
        d[s + " +"], d[s + " -"] = int(pos.sum()), int(neg.sum())
        n += pos.sum() + neg.sum()
    return ("reproduced" if n == 0 else "not_reproduced"), d


_ = run_readings("no-drug-effect-other-seeds", judge)
''',"claim:no-drug-effect-other-seeds")
concl("no-drug-effect-other-seeds")
md('''
> The only significant difference was observed for PIrh. The regions showed, bilaterally, a significant FC increase

`drug-effect-pirh`
''')
code('''
def judge(fk, b, kw):
    t, pos, neg = effect("PIrh", fk, b, kw)
    others = sum(int(p.sum() + n.sum()) for s in ("AIlh", "AIrh", "PIlh") for _, p, n in [effect(s, fk, b, kw)])
    holds = pos.sum() > neg.sum()
    p = 2 * fc.stats.t.sf(np.abs(t), 24)
    q_min = (np.sort(p) * len(p) / np.arange(1, len(p) + 1)).min()
    return ("not_reproduced" if not holds else "reproduced" if others == 0 and OUT["no-drug-effect-other-seeds"] == "reproduced" else "partially_reproduced"), {
        "PIrh t range": f"{t.min():.2f}..{t.max():.2f}", "PIrh +": int(pos.sum()), "PIrh -": int(neg.sum()), "smallest q": round(q_min, 3), "other seeds' voxels": others}


_ = run_readings("drug-effect-pirh", judge)
''',"claim:drug-effect-pirh")
code('''
slices({s: G.drug_effect(s, ("F1", "K1"))[0] for s in fc.SEEDS}, [-12, -3, 3, 9, 30, 42, 54], fc.T_CUT,
       "Drug effect, T1(drug>placebo) > T0(drug>placebo) (colour scale ends at the paper's t = 3.93)", "t (24 df)")
''')
concl("drug-effect-pirh")
md('''
### Where the drug effect was reported

The regions of the next claims, for PIrh. First, all of them at once: the largest t in each, main setting.
''')
code('''
names = ["SFG BA6 L", "SFG BA6 R", "BA6 L", "BA6 R", "putamen L", "putamen R", "dACC L", "dACC R", "MTG L", "MTG R", "BA22 L", "BA22 R", "post insula L",
         "temporal pole L", "PHG L", "PHG BA34 L", "MCC", "precuneus R", "dPCC R", "aPFC L"]
pd.DataFrame({f"{f} {k}": {n: G.drug_effect("PIrh", (f, k))[0][REG[n]].max() for n in names} for f, k in fc.FK}).round(2)
''')


def simple(cid,quote,body,judge):
    md(f"> {quote}\n\n`{cid}`"); code(body.replace("JUDGE",judge).strip()+f'\n\n\n_ = run_readings("{cid}", judge)',f"claim:{cid}"); concl(cid)
simple("pirh-sfg-putamen-acc-bilateral","The regions showed, bilaterally, a significant FC increase in the SFG, putamen, and dorsal ACC.",'''
def judge(fk, b, kw):
    pos = effect("PIrh", fk, b, kw)[1]
    f = found_in(pos, ["SFG BA6 L", "SFG BA6 R", "putamen L", "putamen R", "dACC L", "dACC R"])
    n = sum(v > 0 for v in f.values())
    one_side = (f["SFG BA6 L"] or f["SFG BA6 R"]) and all(f[k] for k in f if not k.startswith("SFG"))
    return ("reproduced" if n == 6 or one_side else "partially_reproduced" if n >= 3 else "not_reproduced"), f | {"BA6 (any gyrus)": int((pos & REG["BA6"]).sum())}
''',"")
simple("pirh-right-mtg","A lateralized effect was found in the right hemisphere with significant differences in the middle temporal gyrus",'''
def judge(fk, b, kw):
    f = found_in(effect("PIrh", fk, b, kw)[1], ["MTG R", "MTG L", "BA22 R", "BA22 L"])
    grade = [("reproduced" if not f[k + " L"] else "partially_reproduced") if f[k + " R"] else "not_reproduced" for k in ("MTG", "BA22")]
    return next(g for g in ("reproduced", "partially_reproduced", "not_reproduced") if g in grade), f
''',"")
simple("pirh-left-insula-temporal-pole","significant between-group differences were observed, at T1>T0, for the left posterior insula and left temporal pole up to the parahippocampal region",'''
def judge(fk, b, kw):
    f = found_in(effect("PIrh", fk, b, kw)[1], ["post insula L", "temporal pole L", "PHG L"])
    n = sum(v > 0 for v in f.values())
    return ("reproduced" if n == 3 else "partially_reproduced" if n else "not_reproduced"), f | found_in(effect("PIrh", fk, b, kw)[1], ["PHG BA34 L"])
''',"")
simple("pirh-mcc-increase","After modafinil administration, we found increased FC levels in the putamen, left parahippocampus, left posterior insula and MCC",'''
def judge(fk, b, kw):
    a = int((effect("PIrh", fk, b, kw)[1] & REG["MCC"]).sum())
    t, df = fc.one_sample(G.z("MODAFINIL", "post", "PIrh", fk, **kw) - G.z("MODAFINIL", "pre", "PIrh", fk, **kw))
    pos = fc.above(t, fc.cut(t, df, b))[0]
    k = int((pos & REG["MCC"]).sum())
    return ("reproduced" if a or k else "not_reproduced"), {"(a) contrast, MCC voxels": a, "(b) paired, MCC voxels": k,
        "(b) largest t in MCC": round(t[REG["MCC"]].max(), 2), "(b) voxels anywhere": int(pos.sum())}
''',"")
md("> Table 1: Precuneus (right), dorsal PCC (right), Anterior prefrontal cortex (left)\n\n`pirh-table1-only-regions`")
code('''
def judge(fk, b, kw):
    f = found_in(effect("PIrh", fk, b, kw)[1], ["precuneus R", "dPCC R", "aPFC L"])
    n = sum(v > 0 for v in f.values())
    return ("reproduced" if n == 3 else "partially_reproduced" if n else "not_reproduced"), f


_ = run_readings("pirh-table1-only-regions", judge)
''',"claim:pirh-table1-only-regions"); concl("pirh-table1-only-regions")
md("> Table 1: eleven clusters with their mean Talairach coordinates and number of voxels\n\n`pirh-table1-clusters`")
code('''
TABLE1 = pd.DataFrame([("SFG R, lateral", 55.3, -4.1, 23.1, 60), ("MTG R", 46.9, -40.7, 15.8, 1053), ("putamen R", 27.8, 9, 1.1, 197),
                       ("precuneus R", 18.1, -55.9, 28.5, 159), ("ACC R", 10.2, -20, 31.5, 317), ("SFG R, medial", 0.6, -13.9, 55.4, 2643),
                       ("dorsal PCC R", 2.7, -20, 37.9, 137), ("ACC L", -12.7, -2.9, 31.7, 855), ("putamen L", -22.8, 1, -4.7, 118),
                       ("posterior insula/temporal pole L", -45.4, -4, -0.1, 2836), ("anterior prefrontal L", -33.2, 26.9, 20.2, 68)],
                      columns=["cluster", "x", "y", "z", "size"])


def judge(fk, b, kw):
    d = {}
    pos = effect("PIrh", fk, b, kw)[1]
    for diagonal in (False, True):
        cl = fc.clusters(G, pos, diagonal)
        place = full = 0
        for r in TABLE1.itertuples():
            near = [c for c in cl if np.all(np.abs(c[0] - [r.x, r.y, r.z]) <= 6)]
            place += bool(near)
            full += any(abs(size - r.size) <= 0.1 * r.size for c in near for size in c[1:])
        key = "edges+corners" if diagonal else "faces"
        d |= {f"{key}: clusters L/R": f"{sum(c[0][0] < 0 for c in cl)}/{sum(c[0][0] > 0 for c in cl)}", f"{key}: in place": place, f"{key}: place and size": full}
    return ("reproduced" if d["faces: place and size"] == 11 else "partially_reproduced" if d["faces: in place"] >= 6 else "not_reproduced"), d


_ = run_readings("pirh-table1-clusters", judge)

print("\\nClusters of positive voxels at t > 3.93 (B2), F1 and K1: mean x, y, z and voxels of 3 mm:",
      [(c[0].round(1).tolist(), c[1]) for c in fc.clusters(G, effect("PIrh", ("F1", "K1"), "B2", {})[1])])
''',"claim:pirh-table1-clusters")
code('''
# The effect at the places Table 1 lists, without a threshold: Fisher z (F1, K1) averaged within 6 mm of each coordinate.
t = G.drug_effect("PIrh", ("F1", "K1"))[0]
near = {r.cluster: np.linalg.norm(G.xyz - [r.x, r.y, r.z], axis=1) <= 6 for r in TABLE1.itertuples()}
change = {g: G.z(g, "post", "PIrh", ("F1", "K1")) - G.z(g, "pre", "PIrh", ("F1", "K1")) for g in GROUPS}
rows = []
for n, m in near.items():
    a, b = (change[g][:, m].mean(1) for g in GROUPS)
    tt, df = fc.two_sample(a[:, None], b[:, None])
    rows.append({"place": n, "voxels": int(m.sum()), "largest voxel t": t[m].max(), "change, drug": a.mean(), "change, placebo": b.mean(),
                 "t of the mean": tt[0], "p": 2 * fc.stats.t.sf(abs(tt[0]), df)})
print(pd.DataFrame(rows).round(3).to_string(index=False))
allm = np.any(list(near.values()), axis=0)
print("\\nChange (T1 minus T0) averaged over all eleven places, per subject:")
for g in GROUPS:
    print(g, dict(zip(G.groups[g], change[g][:, allm].mean(1).round(3).tolist())))
''')
concl("pirh-table1-clusters")
md('''
## The paper's threshold and Table 1

The paper prints "q<0.02 corresponding to t>3.93 and p<0.001 at voxel level". Under FDR the share of
voxels that pass is the voxel p at the cut divided by q, which can be compared with Table 1.
''')
code('''
p = 2 * fc.stats.t.sf(fc.T_CUT, 24)
share = p / fc.Q_FDR
print(f"t = 3.93 with 24 df is p = {p:.5f} two-sided, {p / 2:.5f} one-sided; share of voxels that pass: {share:.3f} or {share / 2:.3f}")
print(f"In the {NVOX} voxels of 3 mm analysed here that is {share * NVOX * 27:.0f} mm3, or {share / 2 * NVOX * 27:.0f} mm3 one-sided")
print(f"Table 1's eleven clusters sum to {TABLE1['size'].sum()} mm3 if its voxels are 1 mm, {TABLE1['size'].sum() * 27} mm3 if 3 mm")
''',"paper-threshold")
md(T.get("threshold","threshold text"))
code('''
print(pd.Series(OUT).to_string())
print(f"\\nWhole notebook: {(time.time() - started) / 60:.0f} min")
''')
md(T.get("summary","## Summary"))
nb=N.v4.new_notebook(cells=C,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
for i,c in enumerate(nb.cells): c["id"]=f"cell{i:03d}"
N.write(nb,sys.argv[1])
PY
cat > $TMPDIR/w/dev.py <<'E'
import sys,nbformat,glob,pickle,os,io,contextlib
sys.path.insert(0,"entries/cera-2014"); import matplotlib; matplotlib.use("Agg")
import insula_fc as fc, matplotlib.pyplot as plt, pandas as pd
o=sys.argv[2]; n=[0]
def show(): n[0]+=1; plt.savefig(f"{o}/fig{n[0]}.png",dpi=70); plt.close()
plt.show=show
fc.load_all=lambda f,t,workers=4:[pickle.load(open(p,"rb")) for p in sorted(glob.glob(o+"/full2/*.pkl"),key=lambda p:(os.path.basename(p)[:2],"post" in p))]
ns={}
for c in nbformat.read(sys.argv[1],4).cells:
    if c.cell_type=="code": print("\n#####",c.metadata.get("tags"),flush=True); exec(c.source,ns)
E
V="$TMPDIR/v/bin/python -W ignore"; $V $TMPDIR/w/build.py $TMPDIR/dev.ipynb && time $V $TMPDIR/w/dev.py $TMPDIR/dev.ipynb $TMPDIR > $TMPDIR/dev.out 2>&1; tail -5 $TMPDIR/dev.out; wc $TMPDIR/dev.out; date -u
```

```
real	0m51.403s
user	0m32.524s
sys	0m4.496s
pirh-mcc-increase                           not_reproduced
pirh-table1-only-regions                    not_reproduced
pirh-table1-clusters                        not_reproduced

Whole notebook: 1 min
  692  7844 70233 /tmp/claude-1001/dev.out
Fri Jan  1 01:27:31 UTC 2027
```

**Agent**

The whole analysis runs against the saved sessions in 51 s. Reading every output before I write any conclusions.

**Agent calls Bash**

```bash
cut -c1-330 $TMPDIR/dev.out | sed -n 1,300p | head -c 29500
```

```
##### None
52 sessions of ds000133 snapshot 00001 preprocessed in 0 min

##### ['sanity']
Participants by group: {'MODAFINIL': 13, 'PLACEBO': 13} ; sex: ['Male'] ; handedness: ['Right']
Runs per session: [3] ; runs in all: 156
Image shapes: {(64, 64, 30, 145): 156}
TR in the headers: 1.6699 to 1.6726 s (original study: 1671 ms)
Runs with the same voxel data as another run: 0
All runs of a session share one affine: True
Mean signal of the first 5 volumes over the rest: 0.9922 to 1.0130
Every BOLD file matches the MD5 in its snapshot id: True

Preprocessing, per session:
sub  ses anat  r_template  brain_ml   csf    gm    wm  n_wm  n_wm_eroded  n_csf  covered  fd_mm  max_shift_mm     group
 01  pre  pre       0.669  1369.672 0.207 0.416 0.376  9397         3264    440    0.927  0.169         0.634 MODAFINIL
 01 post post       0.662  1379.552 0.203 0.422 0.375  9293         3310    468    0.918  0.166         0.476 MODAFINIL
 02  pre  pre       0.618  1386.000 0.225 0.430 0.346  8285         2837    231    0.900  0.099         0.486 MODAFINIL
 02 post post       0.626  1398.808 0.182 0.458 0.360  8522         2926     67    0.896  0.111         0.653 MODAFINIL
 03  pre  pre       0.648  1314.616 0.202 0.415 0.382  9612         3567    156    0.913  0.207         1.108 MODAFINIL
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-330 $TMPDIR/dev.out | tail -c +29501 | head -c 29500
```

**Agent calls Bash**

```bash
cut -c1-330 $TMPDIR/dev.out | tail -c +59001
```

```
x t 13.0), post insula R 0 (max t 6.8)
AIrh MODAFINIL post: 291 voxels (7857 mm3); IFG R 47 (max t 20.6), post insula R 1 (max t 9.1), aMCC 1 (max t 9.7), ACC 1 (max t 9.7), SFG 0 (max t 7.8), ant insula L 3 (max t 9.4), post insula L 0 (max t 7.2)
AIrh PLACEBO   post: 409 voxels (11043 mm3); IFG R 82 (max t 25.4), post insula R 0 (max t 8.2), aMCC 4 (max t 11.1), ACC 4 (max t 11.1), SFG 0 (max t 7.0), ant insula L 25 (max t 14.2), post insula L 5 (max t 10.1)

##### ['claim:t1-anterior-insula-adds-stg-dlpfc']
  setting  F  K              outcome AIlh MODA STG,dlPFC T0>T1 AIlh PLAC STG,dlPFC T0>T1 AIrh MODA STG,dlPFC T0>T1 AIrh PLAC STG,dlPFC T0>T1  (a) pairs  (b) pairs
     main F1 K1 partially_reproduced                 16,0>21,0                 16,0>14,0                   5,0>8,0                  18,0>8,0          4          0
     main F1 K2 partially_reproduced                 18,0>22,0                 20,0>15,0                  5,0>11,0                 19,0>10,0          4          0
     main F2 K1       not_reproduced                  7,0>11,0                   0,0>3,0                   1,0>0,0                   2,0>2,0          3          1
     main F2 K2       not_reproduced                  9,0>10,0                   0,0>3,0                   1,0>0,0                   2,0>1,0          3          1
ascending F1 K1 partially_reproduced                 18,0>22,0                 16,0>15,0                  4,0>11,0                  20,0>8,0          4          0
ascending F1 K2 partially_reproduced                 19,0>23,0                 22,0>19,0                  5,0>14,0                  23,0>9,0          4          0
ascending F2 K1       not_reproduced                  6,0>11,0                   0,0>5,0                   1,0>0,0                   2,0>1,0          3          1
ascending F2 K2       not_reproduced                  8,0>11,0                   0,0>6,0                   1,0>0,0                   2,0>0,0          2          1
    drop5 F1 K1 p
[... 290 more lines not kept]
```

```
0       0       0
    drop5 F1 K2 B1       not_reproduced            0       0       0
    drop5 F1 K2 B2       not_reproduced            0       0       0
    drop5 F2 K1 B1       not_reproduced            0       0       0
    drop5 F2 K1 B2       not_reproduced            0       0       0
    drop5 F2 K2 B1       not_reproduced            0       0       0
    drop5 F2 K2 B2       not_reproduced            0       0       0
       N2 F1 K1 B1       not_reproduced            0       0       0
       N2 F1 K1 B2       not_reproduced            0       0       0
       N2 F1 K2 B1       not_reproduced            0       0       0
       N2 F1 K2 B2       not_reproduced            0       0       0
       N2 F2 K1 B1       not_reproduced            0       0       0
       N2 F2 K1 B2       not_reproduced            0       0       0
       N2 F2 K2 B1       not_reproduced            0       0       0
       N2 F2 K2 B2       not_reproduced            0       0       0

Main reading: not_reproduced; outcomes over the claims file's readings: {'not_reproduced': 8} ; over all settings: {'not_reproduced': 31, 'partially_reproduced': 1}

##### ['claim:pirh-table1-clusters']
  setting  F  K  B        outcome faces: clusters L/R  faces: in place  faces: place and size edges+corners: clusters L/R  edges+corners: in place  edges+corners: place and size
[... 78 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/build.py"; s=open(p).read()
s=s.replace("sidecar = eval(fc.read_text(","sidecar = json.loads(fc.read_text(").replace("import io\nimport time\n\nimport matplotlib","import io\nimport json\nimport time\n\nimport matplotlib")
s=s.replace("squeeze=False)","squeeze=False, layout=\"constrained\")").replace('fig.suptitle(title, fontsize=10, x=0.02, ha="left")','fig.suptitle(title, fontsize=10)').replace("1.95 * len(maps) + 0.5","1.75 * len(maps) + 0.5")
s=s.replace('''code(\'\'\'
DIV =''','''md(\'\'\'
The regions found also depend on the threshold, whose number of voxels and sides the paper does not
give. The table counts the region and map pairs found (of 28) for the three region claims, under the
main F and K, as the threshold is relaxed. Only the first row is the criterion's.
\'\'\')
code(\'\'\'
def pairs_at(seeds, names, ses, cut):
    n = 0
    for s in seeds:
        for g in GROUPS:
            t, df = G.within(g, ses, s, ("F1", "K1"))
            n += sum(bool((t[REG[r]] >= cut(t, df)).any()) for r in names(s))
    return n


def t1_contra(s):
    return [f"post insula {CONTRA[s]}", "putamen", "PHG", "MCC", "precentral", "postcentral", "SPL"]


cuts = {"Bonferroni, two-sided, all voxels (the criterion)": lambda t, df: fc.bonferroni_t(df, NVOX),
        "Bonferroni, one-sided": lambda t, df: fc.stats.t.isf(0.05 / NVOX, df),
        "Bonferroni over 5000 voxels": lambda t, df: fc.bonferroni_t(df, 5000),
        "FDR q < 0.05": lambda t, df: fc.fdr_t(t, df, 0.05),
        "uncorrected p < 0.001": lambda t, df: fc.stats.t.isf(0.0005, df)}
pd.DataFrame([{"threshold": n, "t": round(float(c(G.within("MODAFINIL", "pre", "AIlh", ("F1", "K1"))[0], 12)), 2),
               "T0 anterior": pairs_at(("AIlh", "AIrh"), anterior_regions, "pre", c), "T0 posterior": pairs_at(("PIlh", "PIrh"), posterior_regions, "pre", c),
               "T1 posterior": pairs_at(("PIlh", "PIrh"), t1_contra, "post", c)} for n, c in cuts.items()]).rename(columns={"t": "t (AIlh, drug, T0)"})
\'\'\')
code(\'\'\'
DIV =''')
s=s.replace('''_ = run_readings("drug-effect-pirh", judge)
\'\'\'''','''_ = run_readings("drug-effect-pirh", judge)
print(f"\\\\nWith 13 subjects per group, t = {fc.T_CUT} is a group difference of {fc.T_CUT * np.sqrt(2 / 13):.2f} standard deviations of the change")
\'\'\'''')
open(p,"w").write(s)
E
cat > entries/cera-2014/requirements.in <<'E'
antspyx
matplotlib
nibabel
numpy
pandas
requests
scipy
E
cat > entries/cera-2014/entry.yaml <<'E'
schema_version: 1
name: cera-2014
type: reproduction
title: Modafinil and the resting connectivity of the insula (Cera, Tartaro and Sensi 2014)
description: Tests the findings of Cera, Tartaro and Sensi (2014) on OpenNeuro ds000133, resting-state fMRI
  of 13 men given modafinil and 13 given placebo, before and after the pill. It preprocesses all 156 runs
  from the archive, maps the connectivity of four insular seeds, and tests the change with the drug against
  placebo.
license: Apache-2.0
notebooks:
- path: reproduce_cera_2014.ipynb
  title: Reproducing Cera, Tartaro and Sensi (2014) from OpenNeuro ds000133
  runtime_minutes: 40
helpers:
- insula_fc.py
related:
- id: openneuro:ds000133/00001
  relation: uses_data
- id: doi:10.1371/journal.pone.0107145
  relation: reproduces
E
$TMPDIR/v/bin/python - <<'E'
import importlib.metadata as m; print({p:m.version(p) for p in ("antspyx","numpy","scipy","nibabel","pandas")})
E
python3 -c "import yaml,jsonschema,nbformat" ; python3 tools/entry.py lock entries/cera-2014 2>&1 | tail -3; grep -E "^(antspyx|numpy|scipy|nibabel|pandas)=" entries/cera-2014/requirements.lock.txt; cat entries/cera-2014/entry.yaml | grep python
V="$TMPDIR/v/bin/python -W ignore"; $V $TMPDIR/w/build.py $TMPDIR/dev.ipynb && $V $TMPDIR/w/dev.py $TMPDIR/dev.ipynb $TMPDIR > $TMPDIR/dev.out 2>&1; tail -2 $TMPDIR/dev.out
uv venv -q --python 3.13 $TMPDIR/v13 && uv pip install -q --python $TMPDIR/v13/bin/python -r entries/cera-2014/requirements.lock.txt && $TMPDIR/v13/bin/python -W ignore - <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/cera-2014")
import insula_fc as f,numpy as np
r=f.session(f.list_files(),"05","post",f.load_template()); d=pickle.load(open(os.environ["TMPDIR"]+"/full2/05post.pkl","rb"))
for k in list(d["maps"])[:5]: print(k,np.abs(r["maps"][k]-d["maps"][k]).max())
E
date -u
```

```
{'antspyx': '0.5.3', 'numpy': '2.6.0', 'scipy': '1.18.1', 'nibabel': '5.5.0', 'pandas': '3.1.2'}
wrote cera-2014/requirements.lock.txt (Python 3.13, with hashes)
antspyx==0.6.3 \
nibabel==5.5.0 \
numpy==2.3.5 \
pandas==3.1.2 \
scipy==1.15.3 \
python: "3.13"

Whole notebook: 1 min
('descending', 0, 'N1', 'F1', 'K1') nan
('descending', 0, 'N1', 'F2', 'K1') 0.0
('descending', 0, 'N1', 'F1', 'K2') nan
('descending', 0, 'N1', 'F2', 'K2') 0.0
('descending', 5, 'N1', 'F1', 'K1') nan
Fri Jan  1 01:30:27 UTC 2027
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/w/dev.py <<'E'
print(ns["pairs_at"] and ns["pd"].DataFrame([{"thr":n,"t":float(c(ns["G"].within("MODAFINIL","pre","AIlh",("F1","K1"))[0],12)),"a":ns["pairs_at"](("AIlh","AIrh"),ns["anterior_regions"],"pre",c),"b":ns["pairs_at"](("PIlh","PIrh"),ns["posterior_regions"],"pre",c),"c":ns["pairs_at"](("PIlh","PIrh"),ns["t1_contra"],"post",c)} for n,c in ns["cuts"].items()]).to_string())
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/w/dev.py $TMPDIR/dev.ipynb $TMPDIR > $TMPDIR/dev.out 2>&1; tail -7 $TMPDIR/dev.out; grep -n "standard deviations" $TMPDIR/dev.out; python3 -c "
import jsonschema"; git status --short | head
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

```
Whole notebook: 1 min
                                                 thr         t   a   b   c
0  Bonferroni, two-sided, all voxels (the criterion)  8.979252  12   8   8
1                              Bonferroni, one-sided  8.403960  13  12  10
2                        Bonferroni over 5000 voxels  7.260634  19  15  17
3                                       FDR q < 0.05  3.270886  28  26  28
4                              uncorrected p < 0.001  4.317791  28  24  24
422:With 13 subjects per group, t = 3.93 is a group difference of 1.54 standard deviations of the change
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
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'PY'
import json,sys
T={}
T["header"]="""
# Reproducing Cera, Tartaro and Sensi (2014) from OpenNeuro ds000133

**Paper.** Cera N, Tartaro A, Sensi SL (2014). Modafinil Alters Intrinsic Functional Connectivity of the
Right Posterior Insula: A Pharmacological Resting State fMRI Study. *PLoS ONE* 9(9): e107145.
[doi:10.1371/journal.pone.0107145](https://doi.org/10.1371/journal.pone.0107145). The claims file was
written from the full text of the version of record and its two supplementary files.

**Dataset.** [OpenNeuro ds000133](https://openneuro.org/datasets/ds000133/versions/00001), snapshot
00001 ([doi:10.18112/openneuro.ds000133.v00001](https://doi.org/10.18112/openneuro.ds000133.v00001)).
The paper cites no version, and this is the only snapshot. Files are read into memory at the addresses
the archive pins to the snapshot. The `id` (checksum) of each file read is printed below.

**What it holds.** Resting-state fMRI of 26 men, 13 given modafinil and 13 placebo, in a session
before (`pre`, T0) and one after (`post`, T1) the pill, with three runs and a T1w image per session.

**Outside inputs.** The Talairach Daemon label volume (talairach.org), which names the regions, as the
claims file asks; the MNI152NLin2009cAsym template and brain mask (TemplateFlow), the target of the
normalization; the MNI to Talairach matrix of Lancaster et al. (2007). None holds measurements of these
subjects. The first two are checked against their SHA-256.

**Method.** The paper used BrainVoyager QX 2.3. The same steps are made here with ANTs and numpy, in
`insula_fc.py`, which says where each parameter comes from. Nothing in this notebook is random: the
registrations sample every voxel and no seed is used.

| Claim | Status |
|---|---|
| t0-no-group-difference | tested |
| t0-anterior-insula-fc | tested |
| t0-posterior-insula-fc | tested |
| anterior-posterior-patterns-differ | tested |
| t1-anterior-insula-largely-similar | tested |
| t1-anterior-insula-adds-stg-dlpfc | tested |
| t1-posterior-insula-fc | tested |
| no-drug-effect-other-seeds | tested |
| drug-effect-pirh | tested |
| pirh-sfg-putamen-acc-bilateral | tested |
| pirh-right-mtg | tested |
| pirh-left-insula-temporal-pole | tested |
| pirh-mcc-increase | tested |
| pirh-table1-only-regions | tested |
| pirh-table1-clusters | tested |

No claim is blocked.
"""
T["sanity"]="""
- Groups, sex and handedness match the paper: 13 and 13 right-handed men. Age is not given.
- All 156 runs are there, none is a copy of another, and every BOLD file has the checksum the snapshot lists.
- The TR agrees with the 1671 ms of the original study. The runs have 145 volumes, not 140.
- The first five volumes are within 1.3% of the later ones, so the signal is already steady.
- Each T1w image is most like the image of the same subject's other session, which is consistent with
  correct subject labels. Nothing in the files can show which session came first or who had the drug.
- Head motion is small (mean framewise displacement 0.18 to 0.20 mm) and similar between groups and sessions.
- Of the template's brain voxels, 22% are left out because some session's EPI does not cover them or has
  little signal there, mostly in the lowest and the highest slices.
"""
T["slice"]="""
The lag between slices grows slowly with their distance and is far from the half TR that interleaved
reading would give between neighbours, so the slices were most likely read in sequence. The sign leans to
descending, but the lags are about a third of those expected, and breathing need not reach all slices at
once. Descending order is assumed for the main setting, and every claim is also run with ascending order.
"""
T["findings"]="""
The T1w and EPI headers of a session disagree by about 7 mm along z, always the same way, by two
methods: matching the images at their header positions, and the coregistration. Which of the two is
wrong cannot be told. The analysis is not affected, as it coregisters the images.

The ghost lies along the second image axis (j, anterior to posterior) in every subject, so the
`PhaseEncodingDirection` of `i` in the sidecars does not fit the images. The analysis does not use it.
"""
T["t0-no-group-difference"]="""
**Result: reproduced.** No voxel passes FDR q < 0.02 for any seed, with the ANOVA's pooled error or with
the two-sample test. The largest |t| are 4.11 (AIlh), 4.97 (AIrh), 4.76 (PIlh) and 4.03 (PIrh). With the
fixed cut t > 3.93 in place of FDR (B2), 2 to 21 voxels per seed pass under F1 and K1. The paper states FDR for this
test, and the criterion judges absence on it.
"""
T["t0-anterior-insula-fc"]="""
**Result: not reproduced.** At the Bonferroni threshold (t > 8.98) 12 of the 28 region and map pairs are
found, below the 14 that would count as partial. The four readings of the claims file give 9 to 12. The ipsilateral IFG
and the contralateral anterior insula are found in all four maps, and the posterior insula in some. The
cingulate regions and the SFG are found in none, with largest t from 5.3 to 7.6. Three of the twelve
variant readings reach 15 to 17 pairs, which would be partial. The table under "How the map sizes compare
with Table 2" shows that the outcome rests on the threshold.
"""
T["t0-posterior-insula-fc"]="""
**Result: not reproduced.** 8 of the 28 pairs are found at the Bonferroni threshold, and 3 to 12 over all
readings. The precentral gyrus is found in all four maps and the right putamen for PIrh. The dorsal ACC
is found in none (largest t 6.1).
"""
T["anterior-posterior-patterns-differ"]="""
**Result: partially reproduced.** The anterior seed has the larger share of the frontal set (IFG and SFG) in
all four comparisons, under every reading. The posterior seed has the larger share of the sensorimotor
set (putamen, precentral and postcentral gyri) in 2 of 4, both in the left hemisphere, under the main
reading, and in 0 to 3 under the others. In total 6 of 8 comparisons go the stated way.
"""
T["t1-anterior-insula-largely-similar"]="""
**Result: reproduced.** All 12 region and map pairs found at T0 are found again at T1. With the regression
weight (F2) 9 of 10 (K1) or 8 of 9 (K2) are, which would be partial. The Dice overlap of the
thresholded maps is 0.51 to 0.60 and the mean z maps correlate at 0.91 to 0.93. The test covers only the
regions found at T0, which leave out the ACC and the SFG.
"""
T["t1-anterior-insula-adds-stg-dlpfc"]="""
**Result: partially reproduced.** The STG is found in all four maps at T1 and the dlPFC in none (largest t
7.9), so 4 of 8 pairs are found under reading (a). The STG is also found in all four maps at T0, so it is
not an addition at T1, as Table 2 also shows. With the regression weight (F2) 3 of 8 pairs are found,
which would not be reproduced.
"""
T["t1-posterior-insula-fc"]="""
**Result: not reproduced.** 8 of the 28 pairs are found, and 5 to 13 over all readings. Counting a region found in
either group, 5 of 14 are found. The precentral gyrus is found in all four maps and the putamen for PIrh.
The parahippocampal gyrus, MCC and SPL are found in none; the largest t in the SPL is 4.2.
"""
T["no-drug-effect-other-seeds"]="""
**Result: reproduced.** No voxel passes FDR q < 0.02 for AIlh, AIrh or PIlh, under any F and K reading or setting.
The largest |t| are 5.69, 4.24 and 6.58. With the fixed cut t > 3.93 (B2) some voxels pass for every one
of them, most for PIlh, where 85 of 90 are decreases under F1 and K1.
"""
T["drug-effect-pirh"]="""
**Result: not reproduced.** No voxel passes FDR q < 0.02 for PIrh under the main setting; the smallest q is
0.505. With the fixed cut t > 3.93, 2 voxels are positive and 21 negative under F1 and K1. Of the eight
readings of the claims file, seven give no increase and one (F2, K2, B2: 8 positive and 4 negative) would be partial, as
the other seeds then have 56 voxels. With ascending slice order, one voxel passes FDR under F2 and K1, in the left
parahippocampal gyrus. The test can only find large effects: t = 3.93 is a difference of
1.54 standard deviations between the groups.
"""
T["pirh-sfg-putamen-acc-bilateral"]="""
**Result: not reproduced.** No positive voxel passes in the SFG, the putamen or the dorsal ACC of either side,
under any of the 32 readings, the uncorrected cut t > 3.93 included.
"""
T["pirh-right-mtg"]="""
**Result: not reproduced.** No positive voxel passes in the right middle temporal gyrus or in right BA 22,
under any of the 32 readings.
"""
T["pirh-left-insula-temporal-pole"]="""
**Result: not reproduced.** No voxel passes FDR in the three regions under the main setting. With the fixed cut t >
3.93 (B2), 2 voxels pass in the left parahippocampal gyrus, which would be partial. None passes in the
left posterior insula or the left temporal pole under any reading.
"""
T["pirh-mcc-increase"]="""
**Result: not reproduced.** No positive voxel passes in the MCC, neither in the contrast against placebo (a)
nor in the change within the modafinil group (b), under any reading. The largest t of (b) in the MCC is
2.79 under F1 and K1, and 3.39 over all readings.
"""
T["pirh-table1-only-regions"]="""
**Result: not reproduced.** No positive voxel passes in the right precuneus, the right dorsal PCC or the left
anterior prefrontal cortex under the main setting. One of the 32 readings has one voxel in the precuneus.
"""
T["pirh-table1-clusters"]="""
**Result: not reproduced.** There is no cluster under FDR, and under the fixed cut none lies within 6 mm of a
Table 1 coordinate on each axis, in any reading. Without a threshold, the change averaged within 6 mm of each coordinate
does not favour the drug. At nine of the eleven places it is smaller with modafinil than with placebo or
equal within 0.01, and the one difference with p < 0.05 (left anterior prefrontal, p = 0.011, not
corrected) goes against the paper.
"""
T["threshold"]="""
The printed threshold and Table 1 are hard to fit together. An FDR of 0.02 that puts the cut at t = 3.93
means that 1.6% to 3.1% of the tested voxels pass, which is 19 to 38 cm3 of a brain mask like this one. Table 1's
clusters add up to 8.4 cm3 if its voxels are 1 mm, or 228 cm3 if they are 3 mm. Either the FDR was
taken over a smaller volume, or Table 1 leaves clusters out, or the cut was not set this way. This is why both B1 and B2 are
run.
"""
T["summary"]="""
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

| Claim | Outcome |
|---|---|
| t0-no-group-difference | reproduced |
| t0-anterior-insula-fc | not reproduced |
| t0-posterior-insula-fc | not reproduced |
| anterior-posterior-patterns-differ | partially reproduced |
| t1-anterior-insula-largely-similar | reproduced |
| t1-anterior-insula-adds-stg-dlpfc | partially reproduced |
| t1-posterior-insula-fc | not reproduced |
| no-drug-effect-other-seeds | reproduced |
| drug-effect-pirh | not reproduced |
| pirh-sfg-putamen-acc-bilateral | not reproduced |
| pirh-right-mtg | not reproduced |
| pirh-left-insula-temporal-pole | not reproduced |
| pirh-mcc-increase | not reproduced |
| pirh-table1-only-regions | not reproduced |
| pirh-table1-clusters | not reproduced |

**The drug effect.** No increase of the right posterior insula's connectivity with modafinil is found under the paper's
FDR threshold, and none at the places of Table 1 without one. The two claims of absence hold, but all four seeds
give the same answer here, so they do not single out the right posterior insula.

**The within-group maps.** The maps have the anatomy the paper describes, and are much smaller at its
threshold. With FDR q < 0.05 in place of Bonferroni, 28, 26 and 28 of the 28 pairs of the three region claims are
found. Maps as large as those of Table 2 would need t of about 3.1 to 3.5 (p about 0.005 to 0.009
uncorrected). These three outcomes say that the published threshold does not give the published maps
here. They do not say that the connections are absent.

**How the analysis differs from the paper's.** ANTs and numpy replace BrainVoyager. Normalization is an
affine and nonlinear warp to an MNI template, converted to Talairach, not a piecewise affine one. Images are
resampled once. The slice order, the use of 145 or 140 volumes, where the tissue signals are taken, the
value taken to the group level and how runs are combined are not given by the paper or the files, and
every one was varied. The regions, their borders and the bounds for a partial outcome are those of the claims file.

**What was found about the dataset.**

- The T1w and EPI headers of each session disagree by about 7 mm along z.
- The sidecars give the phase-encoding direction as `i`; the ghosts show it is `j`.
- There is no slice timing or slice order.
- The runs have 145 volumes, and the original study reports 140, with no word on which to drop.
- sub-08 has no T1w image in the `post` session.
- The metadata does not give the participants' ages, the dose, or the time between pill and scan.
"""
json.dump(T,open(sys.argv[1],"w"))
PY
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/build.py"; s=open(p).read()
s=s.replace('''md(T.get("sanity","sanity text"))''','''md(T.get("sanity","sanity text"))
code(\'\'\'
# The id (checksum) of every file read, as the snapshot lists it.
used = ["participants.tsv", "README", "dataset_description.json", "task-rest_bold.json", fc.bold_name("01", "pre", 1).replace(".nii.gz", ".json")]
used += [fc.t1_name(s, e) for s in fc.SUBJECTS for e in fc.SESSIONS if fc.t1_name(s, e) in files]
used += [fc.bold_name(s, e, r) for s in fc.SUBJECTS for e in fc.SESSIONS for r in fc.RUNS]
for n in used:
    print(n.split("/")[-1], files[n]["id"])
\'\'\')''')
open(p,"w").write(s)
E
V="$TMPDIR/v/bin/python -W ignore"; python3 $TMPDIR/w/text.py $TMPDIR/text.json; grep -nE "—| rather" $TMPDIR/w/text.py
$V $TMPDIR/w/build.py entries/cera-2014/reproduce_cera_2014.ipynb $TMPDIR/text.json; python3 tools/entry.py check entries/cera-2014 | tail -5
grep -n "^AIrh PLACEBO   pre\|^AIlh.*pre:" $TMPDIR/dev.out | cut -c1-330; date -u
```

```
0 error(s)
155:AIlh MODAFINIL pre: 263 voxels (7101 mm3); IFG L 57 (max t 44.9), post insula L 4 (max t 9.5), aMCC 0 (max t 6.9), ACC 0 (max t 6.9), SFG 0 (max t 7.1), ant insula R 10 (max t 11.6), post insula R 0 (max t 5.6)
156:AIlh PLACEBO   pre: 322 voxels (8694 mm3); IFG L 59 (max t 40.3), post insula L 15 (max t 12.2), aMCC 0 (max t 7.6), ACC 0 (max t 7.6), SFG 0 (max t 6.3), ant insula R 25 (max t 15.3), post insula R 0 (max t 7.4)
158:AIrh PLACEBO   pre: 328 voxels (8856 mm3); IFG R 74 (max t 18.1), post insula R 0 (max t 8.8), aMCC 0 (max t 7.5), ACC 0 (max t 7.5), SFG 0 (max t 6.2), ant insula L 20 (max t 11.1), post insula L 26 (max t 12.9)
Fri Jan  1 01:32:31 UTC 2027
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/text.py"; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("""At nine of the eleven places it is smaller with modafinil than with placebo or
equal within 0.01, and""","""At nine of the eleven places it is smaller with modafinil than with placebo, and
at the other two it is larger by less than 0.01 (Fisher z). The""".replace(" The",""))
r("0.01 (Fisher z).","0.01 (Fisher z).") if False else None
s=s.replace("by less than 0.01 (Fisher z). the one difference","by less than 0.01 (Fisher z). The one difference").replace("(Fisher z). the","(Fisher z). The")
r("0.18 to 0.20 mm","0.18 to 0.21 mm"); r("seven give no increase and one","seven have no net increase and one"); r("but the lags are about a third of those expected","but the lags are less than half of those expected")
open(p,"w").write(s)
E
grep -n -A3 "At nine of" $TMPDIR/w/text.py
python3 $TMPDIR/w/text.py $TMPDIR/text.json; $TMPDIR/v/bin/python $TMPDIR/w/build.py entries/cera-2014/reproduce_cera_2014.ipynb $TMPDIR/text.json; date -u; python3 tools/entry.py all entries/cera-2014 2>&1 | tail -15; date -u; ls executed/cera-2014
```

```
153:does not favour the drug. At nine of the eleven places it is smaller with modafinil than with placebo, and
154-at the other two it is larger by less than 0.01 (Fisher z). The one difference with p < 0.05 (left anterior prefrontal, p = 0.011, not
155-corrected) goes against the paper.
156-"""
Fri Jan  1 01:32:45 UTC 2027
Installed kernelspec registry-cera-2014 in executed/cera-2014/.venv/share/jupyter/kernels/registry-cera-2014
0 error(s)
pass  reproduce_cera_2014.ipynb  (1731 s)
Fri Jan  1 02:01:55 UTC 2027
reproduce_cera_2014.ipynb
result.json
```

**Agent**

The clean run passed in 29 min. I'm comparing its text output line by line with the dev output my conclusions were written from, and checking the spots the dev run didn't print.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/cmp.py <<'E'
import nbformat,sys,re
nb=nbformat.read("executed/cera-2014/reproduce_cera_2014.ipynb",4); dev=set(l.rstrip() for l in open(sys.argv[1]))
n=0
for c in nb.cells:
    if c.cell_type!="code": continue
    for o in c.get("outputs",[]):
        if o.output_type=="error": print("ERR",o.ename)
        t=o.get("text") or o.get("data",{}).get("text/plain","")
        if o.output_type=="stream" and o.name=="stderr": print("STDERR",t[:300])
        for l in t.split("\n"):
            n+=1
            if l.rstrip() not in dev and not re.search(r"(MD5E|^\S+\.(tsv|json|nii\.gz|README)? ?[0-9a-f]{40}$|^README|Figure)",l): print("DIFF",l[:230])
print(n,"lines")
E
$TMPDIR/v/bin/python $TMPDIR/w/cmp.py $TMPDIR/dev.out; python3 tools/entry.py handover entries/cera-2014 | tail -3; ls executed/cera-2014/handover; grep -c "Result:" executed/cera-2014/handover/*.ipynb; git status --short --ignored | grep -v "^??" | head; cat .gitignore | head -20
```

```
DIFF 52 sessions of ds000133 snapshot 00001 preprocessed in 28 min
DIFF                                            threshold  t (AIlh, drug, T0)  T0 anterior  T0 posterior  T1 posterior
DIFF 0  Bonferroni, two-sided, all voxels (the criterion)                8.98           12             8             8
DIFF 1                              Bonferroni, one-sided                8.40           13            12            10
DIFF 2                        Bonferroni over 5000 voxels                7.26           19            15            17
DIFF 3                                       FDR q < 0.05                3.27           28            26            28
DIFF 4                              uncorrected p < 0.001                4.32           28            24            24
DIFF ascending F2 K1 B1       not_reproduced  -4.86..7.67       0       0       0.003                    0
DIFF Main reading: not_reproduced; outcomes over the claims file's readings: {'not_reproduced': 7, 'partially_reproduced': 1} ; over all settings: {'not_reproduced': 27, 'partially_reproduced': 5}
DIFF                  F1 K1  F1 K2  F2 K1  F2 K2
DIFF SFG BA6 L         1.62   1.82   1.63   1.78
DIFF SFG BA6 R         1.41   2.47   1.62   2.34
DIFF BA6 L             2.22   2.17   2.38   2.55
DIFF BA6 R             2.89   3.09   2.36   3.14
DIFF putamen L         1.06   1.37   1.48   1.68
DIFF putamen R         2.61   3.13   2.87   3.23
DIFF dACC L            3.00   3.40   2.64   2.97
DIFF dACC R            3.17   3.33   3.56   3.40
DIFF MTG L             2.49   2.90   2.22   2.77
DIFF MTG R             3.17   2.63   3.24   2.74
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cera-2014/insula_fc.py"; s=open(p).read()
a=s.index("def fdr_t("); b=s.index("def cut(")
s=s[:a]+'''def fdr_t(t, df, q=Q_FDR):
    """The smallest |t| that passes Benjamini-Hochberg at q, two-sided; inf when nothing passes.

    The observed |t| itself is returned, not one computed back from its p, which rounding can put just
    above the voxel that sets it.
    """
    a = np.sort(np.abs(t))[::-1]
    ok = np.flatnonzero(2 * stats.t.sf(a, df) <= q * np.arange(1, len(a) + 1) / len(a))
    return np.inf if len(ok) == 0 else a[ok[-1]]


'''+s[b:]
open(p,"w").write(s)
E
cat > $TMPDIR/w/fdr.py <<'E'
import sys; sys.path.insert(0,"entries/cera-2014"); import insula_fc as f,numpy as np
# BH against a direct textbook count, on maps with and without signal, with the edge voxel included
rng=np.random.default_rng(0); bad=0
for i in range(300):
    t=rng.standard_t(24,5000); k=rng.integers(0,60); t[:k]+=rng.uniform(0,9)*rng.choice([-1,1]); p=2*f.stats.t.sf(abs(t),24); o=np.sort(p); m=[j for j in range(5000) if o[j]<=.02*(j+1)/5000]
    n=(p<=o[m[-1]]).sum() if m else 0; bad+= n!=sum(x.sum() for x in f.above(t,f.fdr_t(t,24)))
print("BH mismatches of 300:",bad)
E
for e in v v13; do $TMPDIR/$e/bin/python $TMPDIR/w/fdr.py; done
($TMPDIR/v/bin/python -W ignore $TMPDIR/w/dev.py entries/cera-2014/reproduce_cera_2014.ipynb $TMPDIR > $TMPDIR/d1.out 2>&1 & 
 mkdir -p $TMPDIR/o13 && ln -sfn $TMPDIR/full2 $TMPDIR/o13/full2 && $TMPDIR/v13/bin/python -W ignore $TMPDIR/w/dev.py entries/cera-2014/reproduce_cera_2014.ipynb $TMPDIR/o13 > $TMPDIR/d2.out 2>&1; wait)
echo "between environments:"; diff $TMPDIR/d1.out $TMPDIR/d2.out | head -20; echo "against earlier dev:"; diff $TMPDIR/dev.out $TMPDIR/d2.out | grep -v "MD5E" | grep "^<\|^>" | cut -c1-200 | grep -vE "[0-9a-f]{40}$" | head -60; date -u
```

```
BH mismatches of 300: 0
BH mismatches of 300: 0
between environments:
1,916c1,4
< 
< ##### None
< 52 sessions of ds000133 snapshot 00001 preprocessed in 0 min
< 
< ##### ['sanity']
< Participants by group: {'MODAFINIL': 13, 'PLACEBO': 13} ; sex: ['Male'] ; handedness: ['Right']
< Runs per session: [3] ; runs in all: 156
< Image shapes: {(64, 64, 30, 145): 156}
< TR in the headers: 1.6699 to 1.6726 s (original study: 1671 ms)
< Runs with the same voxel data as another run: 0
< All runs of a session share one affine: True
< Mean signal of the first 5 volumes over the rest: 0.9922 to 1.0130
< Every BOLD file matches the MD5 in its snapshot id: True
< 
< Preprocessing, per session:
< sub  ses anat  r_template  brain_ml   csf    gm    wm  n_wm  n_wm_eroded  n_csf  covered  fd_mm  max_shift_mm     group
[... 65 more lines not kept]
```

**Agent**

The FDR fix matches a textbook count in both environments. The Python 3.13 rerun stopped immediately, though, so that diff means nothing. I'll look at why and compare properly.

**Agent calls Bash**

```bash
cat $TMPDIR/d2.out | tail -3; uv pip install -q --python $TMPDIR/v13/bin/python nbformat; $TMPDIR/v13/bin/python -W ignore $TMPDIR/w/dev.py entries/cera-2014/reproduce_cera_2014.ipynb $TMPDIR/o13 > $TMPDIR/d2.out 2>&1; wc -l $TMPDIR/d?.out; echo env diff; diff $TMPDIR/d1.out $TMPDIR/d2.out | cut -c1-200| head; echo old-dev diff; diff $TMPDIR/dev.out $TMPDIR/d2.out | grep "^[<>]" | grep -vE "[0-9a-f]{32}" | cut -c1-200 | head -20; grep "ascending F2 K1 B1" $TMPDIR/d2.out | cut -c1-150; ls -d /tmp/claude-1001/w
```

```
File "/tmp/claude-1001/w/dev.py", line 1, in <module>
    import sys,nbformat,glob,pickle,os,io,contextlib
ModuleNotFoundError: No module named 'nbformat'
   916 /tmp/claude-1001/d1.out
   916 /tmp/claude-1001/d2.out
  1832 total
env diff
old-dev diff
> ##### None
> 
< ascending F1 K1 B1       not_reproduced  -5.71..7.04       0       0       0.012                    0
> ascending F1 K1 B1           reproduced  -5.71..7.04       1       0       0.012                    0
< Main reading: not_reproduced; outcomes over the claims file's readings: {'not_reproduced': 7, 'partially_reproduced': 1} ; over all settings: {'not_reproduced': 26, 'partially_reproduced': 5, 'repro
> Main reading: not_reproduced; outcomes over the claims file's readings: {'not_reproduced': 7, 'partially_reproduced': 1} ; over all settings: {'not_reproduced': 25, 'partially_reproduced': 5, 'repro
< ascending F1 K1 B1       not_reproduced              0                0      0           0
> ascending F1 K1 B1 partially_reproduced              0                0      1           0
< Main reading: not_reproduced; outcomes over the claims file's readings: {'not_reproduced': 4, 'partially_reproduced': 4} ; over all settings: {'not_reproduced': 16, 'partially_reproduced': 16}
> Main reading: not_reproduced; outcomes over the claims file's readings: {'not_reproduced': 4, 'partially_reproduced': 4} ; over all settings: {'partially_reproduced': 17, 'not_reproduced': 15}
< ascending F1 K1 B1 not_reproduced                 0/0                0                      0                         0/0                        0                              0
> ascending F1 K1 B1 not_reproduced                 1/0                0                      0                         1/0                        0                              0
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ord.py <<'E'
import sys,glob,pickle,numpy as np
R=[pickle.load(open(p,"rb")) for p in sorted(glob.glob(sys.argv[1]+"/full2/*.pkl"))]
tau=np.arange(30)*1.671/30; f0=.235
for zlo,zhi in ((4,26),(8,24),(4,15),(14,26)):
    L=[]
    for s in sorted({r["sub"] for r in R}):
        S=sum(i["spectrum"] for r in R if r["sub"]==s for i in r["info"]); L.append([np.angle(sum(S[z+k,z] for z in range(zlo,zhi-k)))/(2*np.pi*f0) for k in (1,3,5)])
    L=np.array(L); print("slices",zlo,zhi,"subjects with negative (descending) lag at 1,3,5:",(L<0).sum(0),"of 26; median",np.median(L,0).round(3),"expected desc",[round(-k*.0557,3) for k in (1,3,5)])
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/w/ord.py $TMPDIR; date -u
```

```
slices 4 26 subjects with negative (descending) lag at 1,3,5: [14 15 12] of 26; median [-0.003 -0.031  0.004] expected desc [-0.056, -0.167, -0.278]
slices 8 24 subjects with negative (descending) lag at 1,3,5: [12 17 13] of 26; median [ 0.011 -0.035  0.01 ] expected desc [-0.056, -0.167, -0.278]
slices 4 15 subjects with negative (descending) lag at 1,3,5: [13 14 15] of 26; median [ 0.008 -0.034 -0.042] expected desc [-0.056, -0.167, -0.278]
slices 14 26 subjects with negative (descending) lag at 1,3,5: [13 18 16] of 26; median [-0.002 -0.043 -0.091] expected desc [-0.056, -0.167, -0.278]
Fri Jan  1 02:05:14 UTC 2027
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
T=os.environ["TMPDIR"]
p=T+"/w/build.py"; s=open(p).read()
a='''sidecar = json.loads('''
assert s.count(a)==1
s=s.replace(a,'''lags = []
for sub in fc.SUBJECTS:
    one = sum(i["spectrum"] for r in results if r["sub"] == sub for i in r["info"])
    lags.append([np.angle(sum(one[z + k, z] for z in range(4, 26 - k))) / (2 * np.pi * 0.235) for k in (1, 3, 5)])
print("Subjects whose lag is negative (descending), at 1, 3 and 5 slices:", (np.array(lags) < 0).sum(0).tolist(), "of 26; median lag (s):",
      np.median(lags, axis=0).round(3).tolist())
sidecar = json.loads(''')
open(p,"w").write(s)
p=T+"/w/text.py"; s=open(p).read()
def sec(k,new):
    global s
    i=s.index(f'T["{k}"]="""'); j=s.index('"""',i+len(k)+9); s=s[:i]+f'T["{k}"]="""\n{new.strip()}\n'+s[j:]
sec("slice","""
The lag between neighbouring slices is near zero, far from the half TR that interleaved reading would give,
so the slices were most likely read in sequence. The direction cannot be told. The pooled lags are
negative, as in descending order, but are less than half of those expected, and only 12 to 15 of the 26
subjects have a negative lag. Descending order is an assumption. It was made from the pooled lags, before any group
map was computed, and was kept. Every claim is also run with ascending order.
""")
sec("drug-effect-pirh","""
**Result: not reproduced, resting on the assumed slice order.** No voxel passes FDR q < 0.02 for PIrh under
the main setting; the smallest q is 0.505. With the fixed cut t > 3.93, 2 voxels are positive and 21 negative
under F1 and K1. Of the eight readings of the claims file, seven have no net increase and one (F2, K2, B2: 8 positive
and 4 negative) would be partial, as the other seeds then have 56 voxels.

With ascending slice order, one positive voxel passes FDR under K1, with F1 (q = 0.012) and with F2
(q = 0.003), and no voxel of another seed does. By the letter of the criterion those two readings reproduce the claim. The
voxel is in the left parahippocampal gyrus, and under K2 none passes. The files do not say which order is
right. The outcome follows the order assumed before the group maps were seen, which 15 of the 16 FDR
readings outside these two... 
""")
s=s.replace("""The outcome follows the order assumed before the group maps were seen, which 15 of the 16 FDR
readings outside these two... ""","""The outcome follows the order assumed before the group maps were seen. The
other 14 of the 16 FDR readings find no voxel.

The test can only find large effects: t = 3.93 is a difference of 1.54 standard deviations between the
groups.""")
sec("pirh-left-insula-temporal-pole","""
**Result: not reproduced, resting on the assumed slice order and on FDR.** No voxel passes FDR in the three regions under the main
setting. With the fixed cut t > 3.93 (B2), 2 voxels pass in the left parahippocampal gyrus, which would be
partial, and with ascending slice order one voxel there passes FDR under K1. None passes in the left
posterior insula or the left temporal pole under any reading.
""")
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("There is no cluster under FDR, and under the fixed cut none lies","There is no cluster under FDR in the main setting. No cluster lies")
r("**The drug effect.** No increase of the right posterior insula's connectivity with modafinil is found under the paper's\nFDR threshold, and none at the places of Table 1 without one. The two claims of absence hold, but all four seeds\ngive the same answer here, so they do not single out the right posterior insula.",
"""**The drug effect.** Under the main setting no change of the right posterior insula's connectivity passes the paper's FDR
threshold, and at the places of Table 1 there is no increase without a threshold either. This rests on the
slice order, which the files do not give. With ascending order, one voxel in the left parahippocampal
gyrus passes in two of four readings. The two claims of absence hold in every FDR reading.""")
open(p,"w").write(s)
E
python3 $TMPDIR/w/text.py $TMPDIR/text.json; $TMPDIR/v13/bin/python $TMPDIR/w/build.py entries/cera-2014/reproduce_cera_2014.ipynb $TMPDIR/text.json
$TMPDIR/v13/bin/python -W ignore $TMPDIR/w/dev.py entries/cera-2014/reproduce_cera_2014.ipynb $TMPDIR/o13 > $TMPDIR/d3.out 2>&1; grep "Subjects whose lag" $TMPDIR/d3.out; grep -A14 "claim:drug-effect" $TMPDIR/d3.out | head -3
python3 tools/entry.py check entries/cera-2014|tail -2; date -u; python3 tools/entry.py run entries/cera-2014 2>&1 | tail -4; date -u
```

```
Subjects whose lag is negative (descending), at 1, 3 and 5 slices: [14, 15, 12] of 26; median lag (s): [-0.003, -0.031, 0.004]
##### ['claim:drug-effect-pirh']
  setting  F  K  B              outcome PIrh t range  PIrh +  PIrh -  smallest q  other seeds' voxels
     main F1 K1 B1       not_reproduced  -5.29..4.86       0       0       0.505                    0
0 error(s)
Fri Jan  1 02:06:50 UTC 2027
Installed kernelspec registry-cera-2014 in executed/cera-2014/.venv/share/jupyter/kernels/registry-cera-2014
pass  reproduce_cera_2014.ipynb  (1735 s)
Fri Jan  1 02:35:49 UTC 2027
```

**Agent**

The clean run passed again. I'm comparing it with the dev output, then writing the attempt record and README.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python $TMPDIR/w/cmp.py $TMPDIR/d3.out | grep -v "^DIFF [0-9]  \|^DIFF [A-Za-z0-9 ]* \+-\?[0-9.]\+  \+-\?[0-9.]\+  \+-\?[0-9.]\+  \+-\?[0-9.]\+$"
cat > attempts/cera-2014-01.yaml <<'E'
schema_version: 3
id: cera-2014-01
datasets:
- archive: openneuro
  id: ds000133
  version: "00001"
  doi: 10.18112/openneuro.ds000133.v00001
  relation: primary
paper: doi:10.1371/journal.pone.0107145
date: 2026-12-31
entry: cera-2014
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
    url: https://github.com/encorescience/encore-registry/actions/runs/53056015368
inputs:
- what: Talairach Daemon label volume, which names the gyrus and Brodmann area of each voxel. The claims
    file asks for a Talairach atlas to find the regions.
  source: https://www.talairach.org/talairach.nii, SHA-256
    2c8a842d9106fe0b1785c2544527187424600e587e1cc338e84462102a0fb71f (checked when read)
- what: MNI152NLin2009cAsym T1w template and brain mask at 2 mm, the target of the normalization. They hold
    no data of this study.
  source: https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/, files res-02_T1w.nii.gz (SHA-256
    e7e3fbdd4ea56da4bfb0eed3aaab6cf0b689b3dee7a22cf02bad19b5cf7c4a4f) and res-02_desc-brain_mask.nii.gz
    (SHA-256 b9c0c51465ed3a8aac2878923ca3fde123d100ee1e4ac05d127f5e16803722b2), checked when read
- what: The matrix from MNI (FSL) to Talairach coordinates, icbm_fsl2tal.
  source: doi:10.1002/hbm.20345 (Lancaster et al. 2007), values as in
    https://www.brainmap.org/icbm2tal/icbm_fsl2tal.m
outcomes:
- claim: t0-no-group-difference
  outcome: reproduced
  assumed: true
  notebook: reproduce_cera_2014.ipynb
  output: claim:t0-no-group-difference
  notes: &absent >-
    No voxel passes FDR q < 0.02 for any seed, under F1 or F2, K1 or K2, either slice order, 145 or 140
    volumes and either source of the tissue signals. The largest |t| (48 df) are 4.11 (AIlh), 4.97
    (AIrh), 4.76 (PIlh) and 4.03 (PIrh). The two-sample test on the T0 maps (24 df) also finds none. With
    the printed cut t > 3.93 in place of FDR (B2) 5, 21, 5 and 2 voxels pass. The criterion judges
    absence on FDR.
  deviations: &common
  - Preprocessing and statistics with ANTs and numpy in place of BrainVoyager QX 2.3.
  - Normalization by an affine and a nonlinear (SyN) warp to an MNI template, converted to Talairach with the
    matrix of Lancaster et al. 2007, where the paper used a "piecewise affine and continuous
    transformation" (MRI/fMRI data analysis). All spatial steps are made in one resampling.
  - Assumed, slices read in descending order. The paper names "slice scan time correction" without the
    order, and the files do not give it. The images speak against interleaved reading and do not tell the
    direction. Ascending order is run for every claim.
  - Assumed, WM and CSF signals averaged from the smoothed data, as the seeds are. The paper averages "voxel
    time courses in each subject whole brain WM/CSF masks" (FC analysis) without saying at which step.
    Signals taken before smoothing with an eroded WM mask are run for every claim.
  - All 145 volumes of each run are used, as the claims file says. The original study reports 140 (Rs-fMRI
    acquisition). Leaving out the first five is run for every claim.
  - Tests cover the 44196 voxels of 3 mm that every session's EPI covers, 78% of the template's brain mask.
  - sub-08 has no T1w image after treatment, so the image from before is used.
- claim: t0-anterior-insula-fc
  outcome: not_reproduced
  assumed: true
  notebook: reproduce_cera_2014.ipynb
  output: claim:t0-anterior-insula-fc
  notes: At the Bonferroni threshold, t(12) > 8.98, 12 of 28 region and map pairs are found (14 would be partial), and 9 to
    12 under the four readings of the claims file. The ipsilateral IFG and the contralateral anterior insula are found in all four maps.
    The aMCC, ACC and SFG are found in none, with largest t from 5.3 to 7.6. Three of the twelve variant
    readings (140 volumes with F1 and K1, and tissue signals from before smoothing with F1) find 15 to 17, which would be partial. The outcome is
    about the threshold, not about absent connections. At FDR q < 0.05 all 28 pairs are found. Maps as large as
    those of Table 2 (T0, drug group) would need t > 3.39 (AIlh) and t > 3.13 (AIrh). Question for the paper's authors, what number of
    voxels the Bonferroni correction used, and whether the maps of Table 2 are from the random-effects test.
  deviations: *common
- claim: t0-posterior-insula-fc
  outcome: not_reproduced
  notebook: reproduce_cera_2014.ipynb
  output: claim:t0-posterior-insula-fc
  notes: At the Bonferroni threshold 8 of 28 pairs are found, and 3 to 12 over all 16 readings. The
    precentral gyrus is found in all four maps and the right putamen for PIrh. The dorsal ACC is found in none (largest t 6.1). At FDR q
    < 0.05 26 of 28 are found, so this outcome too is about the threshold. See t0-anterior-insula-fc for
    the question to the authors.
  deviations: *common
- claim: anterior-posterior-patterns-differ
  outcome: partially_reproduced
  notebook: reproduce_cera_2014.ipynb
  output: claim:anterior-posterior-patterns-differ
  notes: 6 of 8 comparisons go the stated way at T0. The anterior seed has the larger share of the IFG and SFG
    in all four, under every reading. The posterior seed has the larger share of the putamen and the
    precentral and postcentral gyri in 2 of 4 (left hemisphere, both groups), and in 0 to 3 under the
    other readings. Every reading gives a partial outcome. At T1 it is also 4 and 2 of 4.
  deviations: *common
- claim: t1-anterior-insula-largely-similar
  outcome: reproduced
  assumed: true
  notebook: reproduce_cera_2014.ipynb
  output: claim:t1-anterior-insula-largely-similar
  notes: All 12 region and map pairs found at T0 are found at T1 under F1 and K1, and 11 of 11 under F1 and K2.
    Under F2 it is 9 of 10 and 8 of 9, which would be partial. F1 is the claims file's main reading. Dice
    overlap 0.51 to 0.60; spatial correlation of the mean z maps 0.91 to 0.93. The test covers only the regions found
    at T0, which leave out the ACC, aMCC and SFG.
  deviations: *common
- claim: t1-anterior-insula-adds-stg-dlpfc
  outcome: partially_reproduced
  assumed: true
  notebook: reproduce_cera_2014.ipynb
  output: claim:t1-anterior-insula-adds-stg-dlpfc
  notes: Under reading (a) 4 of 8 pairs are found, the STG in all four maps and the dlPFC in none (largest t 7.9).
    Under reading (b) none is, as the STG is found at T0 in all four maps too. With F2 3 of 8 are found, which
    would not be reproduced. F1 is the claims file's main reading.
  deviations: *common
- claim: t1-posterior-insula-fc
  outcome: not_reproduced
  notebook: reproduce_cera_2014.ipynb
  output: claim:t1-posterior-insula-fc
  notes: 8 of 28 pairs are found at the Bonferroni threshold, and 5 to 13 over all 16 readings. Counting regions
    found in either group, 5 of 14. The precentral gyrus is found in all four maps and the putamen for PIrh. The
    parahippocampal gyrus, MCC and SPL are found in none. At FDR q < 0.05 all 28 are found. See t0-anterior-insula-fc for the
    question to the authors.
  deviations: *common
- claim: no-drug-effect-other-seeds
  outcome: reproduced
  assumed: true
  notebook: reproduce_cera_2014.ipynb
  output: claim:no-drug-effect-other-seeds
  notes: No voxel passes FDR q < 0.02 for AIlh, AIrh or PIlh, under F1 or F2, K1 or K2 and every variant. The
    largest |t| (24 df) are 5.69, 4.24 and 6.58. With the printed cut t > 3.93 (B2) 21, 5 and 90 voxels
    pass, 85 of the 90 for PIlh as decreases. The criterion judges absence on FDR.
  deviations: *common
- claim: drug-effect-pirh
  outcome: not_reproduced
  assumed: true
  notebook: reproduce_cera_2014.ipynb
  output: claim:drug-effect-pirh
  notes: No voxel passes FDR q < 0.02 for PIrh (t from -5.29 to 4.86, smallest q 0.505). With t > 3.93 (B2) 2
    voxels are positive and 21 negative. Of the eight readings of the claims file seven have no net increase, and F2 with
    K2 and B2 (8 positive, 4 negative) would be partial. The outcome rests on the slice order. With ascending
    order one positive voxel (27 mm3, left parahippocampal gyrus) passes FDR under K1, with F1 (q = 0.012) and F2 (q = 0.003), and no
    other seed has one, which by the letter of the criterion would be reproduced; under K2 none passes.
    Descending order was assumed before any group map was computed, and was kept. At the eleven places of
    Table 1 the change is not larger with the drug, without a threshold. With 13 per group, t = 3.93 is a difference of 1.54 standard
    deviations, so a smaller effect would be missed. Questions for the paper's authors, the order in which the slices were acquired, the value
    taken to the group level (correlation or regression weight), how the three runs were combined, and
    over which voxels the FDR was taken.
  deviations: *common
- claim: pirh-sfg-putamen-acc-bilateral
  outcome: not_reproduced
  notebook: reproduce_cera_2014.ipynb
  output: claim:pirh-sfg-putamen-acc-bilateral
  notes: No positive voxel in any of the six regions under any of the 32 readings, the cut t > 3.93 included.
    The largest t over the four F and K readings of the main setting are 1.82 and 2.47 in the left and right SFG (BA 6), 1.68 and 3.23 in the left and right putamen, and 3.40 and 3.56 in the left and right
    BA 24.
  deviations: *common
- claim: pirh-right-mtg
  outcome: not_reproduced
  notebook: reproduce_cera_2014.ipynb
  output: claim:pirh-right-mtg
  notes: No positive voxel in the right MTG or in right BA 22 under any of the 32 readings. The largest t over the
    four F and K readings of the main setting are 3.24 and 2.47.
  deviations: *common
- claim: pirh-left-insula-temporal-pole
  outcome: not_reproduced
  assumed: true
  notebook: reproduce_cera_2014.ipynb
  output: claim:pirh-left-insula-temporal-pole
  notes: No voxel passes FDR in the three regions. With t > 3.93 (B2) 2 voxels pass in the left parahippocampal
    gyrus, which would be partial. FDR (B1) is adopted, as every result and legend states "p<0.02 FDR corrected". With ascending
    slice order one voxel there passes FDR under K1 (partial). None passes in the left posterior insula or temporal pole
    under any reading.
  deviations: *common
- claim: pirh-mcc-increase
  outcome: not_reproduced
  notebook: reproduce_cera_2014.ipynb
  output: claim:pirh-mcc-increase
  notes: No positive voxel in the MCC, in the contrast against placebo (a) or in the paired test within the
    modafinil group (b), under any of the 32 readings. The largest t of (b) in the MCC is 2.79 in the main
    reading and 3.39 over all.
  deviations: *common
- claim: pirh-table1-only-regions
  outcome: not_reproduced
  assumed: true
  notebook: reproduce_cera_2014.ipynb
  output: claim:pirh-table1-only-regions
  notes: No positive voxel in the three regions in any reading of the claims file. One of the 32 readings
    (ascending order, F2, K2, B2) has one voxel in the right precuneus, which would be partial.
  deviations: *common
- claim: pirh-table1-clusters
  outcome: not_reproduced
  notebook: reproduce_cera_2014.ipynb
  output: claim:pirh-table1-clusters
  notes: No cluster passes FDR in the main setting, so there are no coordinates or sizes to give under `measured`. In no reading does a
    cluster lie within 6 mm of a Table 1 coordinate on each axis, with voxels joined by faces or by edges and corners. Averaged within 6 mm of each
    coordinate, the change is smaller with modafinil than with placebo at nine of the eleven places and larger by less than 0.01
    (Fisher z) at the other two. The one difference with p < 0.05 (left anterior prefrontal, t = -2.74, p = 0.011, uncorrected)
    goes against the paper.
  deviations: *common
findings:
- kind: metadata_error
  severity: major
  statement: The T1w and EPI headers of a session disagree by about 7 mm. In the 51 sessions with their own T1w
    image, a rigid coregistration moves positions by 2.6, 1.9 and 7.0 mm on average along x, y and z, and by 2.9 to
    11.2 mm along z, always in the same direction. Matching the two images at their header positions, without
    registration, gives an offset of the same sign and size. Which header is wrong cannot be told from the files. An
    analysis that overlays the images by their headers is off by nearly two EPI slices; one that coregisters them is not affected.
  notebook: reproduce_cera_2014.ipynb
  output: finding-header-offset
- kind: metadata_error
  severity: major
  statement: The BOLD sidecars give PhaseEncodingDirection as `i` (left to right). The ghost of the EPI lies along `j`
    (anterior to posterior) in all 26 subjects checked, one run each. A distortion correction that takes the field as
    given would work along the wrong axis. The sidecars' PreparationDirection says Anterior-Posterior.
  notebook: reproduce_cera_2014.ipynb
  output: finding-phase-encoding
- kind: metadata_insufficient
  severity: major
  statement: The BOLD sidecars have no SliceTiming, and nothing else gives the order of the slices, which the paper's
    slice timing correction needs. The images speak against interleaved reading but do not tell ascending from
    descending. The choice decides whether one voxel passes the paper's test of the drug effect.
  notebook: reproduce_cera_2014.ipynb
  output: finding-slice-timing
- kind: other
  about: data
  severity: minor
  statement: Every BOLD run has 145 volumes, where the original study the paper refers to (Esposito et al. 2013,
    doi:10.1371/journal.pone.0069224) reports 140 per run. Nothing says whether five volumes were to be left out, or which.
  notebook: reproduce_cera_2014.ipynb
  output: finding-volumes
- kind: data_missing
  severity: minor
  statement: sub-08 has no T1w image in the post session. All other sessions have one.
  notebook: reproduce_cera_2014.ipynb
  output: finding-missing-t1w
- kind: metadata_insufficient
  severity: minor
  statement: The metadata gives neither the participants' ages (25 to 35 years in the original study) nor the dose
    (100 mg) nor the time between the pill and the post session (three hours). There is no participants.json or
    sessions file to describe the columns and the two sessions.
  notebook: reproduce_cera_2014.ipynb
  output: finding-participants
- kind: methods_unavailable
  statement: The paper leaves open details that decide outcomes here. Questions for its authors are the order in which the slices
    were acquired; whether the group tests were made on Fisher z correlations or on regression weights; how the
    three runs of a session were combined; whether WM and CSF signals were taken before or after smoothing; whether 140 or 145
    volumes were used; the number of voxels of the Bonferroni correction; and the voxels over which the FDR was taken.
- kind: paper_inconsistency
  statement: The printed threshold, "q<0.02 corresponding to t>3.93", and Table 1 are hard to fit together. An FDR of 0.02 with its cut
    at t(24) = 3.93 means that 1.6% (one-sided) to 3.1% (two-sided) of the tested voxels pass, which is 19 to 38 cm3 of the brain
    volume tested here. Table 1's clusters sum to 8.4 cm3 if its voxels are 1 mm and 228 cm3 if they are 3 mm. Table 1 may not list every
    cluster, or the FDR may have been taken over a smaller volume; the paper does not say.
- kind: paper_inconsistency
  statement: The tables' voxel counts cannot be in the 3 mm voxels of the Methods, as Table 2 has a single cluster of 91610 voxels,
    which would be 2.5 litres. Table 1 also prints the y coordinate of the right middle temporal cluster as "-407.", read here as -40.7.
E
cat > entries/cera-2014/README.md <<'E'
# Cera, Tartaro & Sensi (2014) from OpenNeuro ds000133

Tests the findings of [Cera et al. (2014)](https://doi.org/10.1371/journal.pone.0107145) on
[OpenNeuro ds000133](https://openneuro.org/datasets/ds000133/versions/00001), resting-state fMRI of 26 men
before and after modafinil (13) or placebo (13).

| Claim | Outcome |
|---|---|
| No group difference before treatment | Reproduced |
| Regions connected with the anterior insula seeds at T0 | Not reproduced |
| Regions connected with the posterior insula seeds at T0 | Not reproduced |
| Anterior and posterior seeds have distinct patterns | Partially reproduced |
| Anterior seeds' maps are similar at T1 | Reproduced |
| Anterior seeds are also connected with STG and dlPFC at T1 | Partially reproduced |
| Regions connected with the posterior insula seeds at T1 | Not reproduced |
| No drug effect for the other three seeds | Reproduced |
| Modafinil increases the connectivity of the right posterior insula | Not reproduced |
| The regions and clusters of that increase (six claims) | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Two points bear on how to read these outcomes.

- The drug effect rests on the order in which the slices were read, which the files do not give. With
  the order assumed here no voxel passes the paper's threshold. With the opposite order one voxel does, in
  two of four readings.
- The regions connected with each seed are in the data. At FDR q < 0.05 nearly all are found. At the
  paper's Bonferroni threshold the maps are far smaller than the published ones.

The data were checked for the counts of subjects, sessions and runs, duplicated runs, checksums, TR,
steady signal, head motion, EPI coverage, and whether each subject's two T1w images are of the same
person. These checks passed. The problems found are in the attempt record,
[`attempts/cera-2014-01.yaml`](../../attempts/cera-2014-01.yaml).

- `reproduce_cera_2014.ipynb`: the analysis. It takes about 30 minutes on four CPUs, most of it
  preprocessing, and about 1.6 GB of memory per process.
- `insula_fc.py`: reading the files, preprocessing, seed maps, group tests and atlas regions. Other
  notebooks on this dataset can import it.
E
sed -i 's/runtime_minutes: 40/runtime_minutes: 30/; ' entries/cera-2014/entry.yaml
sed -i 's/  notes: &absent >-/  notes: >-/' attempts/cera-2014-01.yaml
grep -nE "—|\brather\b" attempts/cera-2014-01.yaml entries/cera-2014/{README.md,insula_fc.py,reproduce_cera_2014.ipynb}
python3 tools/entry.py check entries/cera-2014 | tail; date -u
```

```
DIFF 52 sessions of ds000133 snapshot 00001 preprocessed in 28 min
DIFF                                            threshold  t (AIlh, drug, T0)  T0 anterior  T0 posterior  T1 posterior
DIFF                  F1 K1  F1 K2  F2 K1  F2 K2
DIFF Whole notebook: 29 min
912 lines
0 error(s)
Fri Jan  1 02:37:06 UTC 2027
```

**Agent calls Bash**

```bash
grep -n -A32 "def entry_hash" tools/entry.py; cat executed/cera-2014/.clean-run.json | head -c 600; cat executed/cera-2014/result.json | head -c 400; sed -i 's/runtime_minutes: 30/runtime_minutes: 40/' entries/cera-2014/entry.yaml
timeout 60 python3 tools/entry.py all entries/cera-2014 2>&1 | tail -4; python3 tools/entry.py handover entries/cera-2014; ls -la executed/cera-2014 executed/cera-2014/handover
python3 - <<'E'
import json
n=json.load(open("executed/cera-2014/handover/reproduce_cera_2014.ipynb")); t=" ".join("".join(c["source"]) for c in n["cells"]); print(len(n["cells"]),"Result:" in t,"## Summary" in t, "not reproduced" in t, [l[:160] for c in n["cells"] if c["cell_type"]=="markdown" for l in "".join(c["source"]).split("\n") if "found at" in l or "outcome" in l][:8])
E
git status --short | grep -v "^?? \.\(bash\|git\|idea\|mcp\|prof\|rip\|vsc\|z\)"; rm -rf entries/cera-2014/__pycache__; date -u
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head -5; sed -i 's/runtime_minutes: 40/runtime_minutes: 30/' entries/cera-2014/entry.yaml; cp executed/cera-2014/reproduce_cera_2014.ipynb $TMPDIR/prev.ipynb
python3 tools/entry.py all entries/cera-2014 2>&1 | tail -4; python3 tools/entry.py handover entries/cera-2014; rm -rf entries/cera-2014/__pycache__; ls -a executed/cera-2014 entries/cera-2014; date -u
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import nbformat,os
def tx(p): return [l for c in nbformat.read(p,4).cells if c.cell_type=="code" for o in c.outputs for l in (o.get("text") or o.get("data",{}).get("text/plain","")).split("\n")]
a,b=tx(os.environ["TMPDIR"]+"/prev.ipynb"),tx("executed/cera-2014/reproduce_cera_2014.ipynb")
print(len(a),len(b),[(x,y) for x,y in zip(a,b) if x!=y])
E
python3 tools/entry.py check entries/cera-2014; git status --short | grep -E "cera|scripts|claims"; git diff --stat; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 23:32 scripts
Installed kernelspec registry-cera-2014 in executed/cera-2014/.venv/share/jupyter/kernels/registry-cera-2014
0 error(s)
pass  reproduce_cera_2014.ipynb  (1736 s)
wrote executed/cera-2014/handover
entries/cera-2014:
.
..
README.md
entry.yaml
insula_fc.py
reproduce_cera_2014.ipynb
requirements.in
requirements.lock.txt

executed/cera-2014:
.
..
.clean-run.json
.venv
[... 4 more lines not kept]
```

```
912 912 [("AIlh {'IFG L': 72.0, 'IFG R': 20.4, 'ant insula L': 61.8, 'ant insula R': 20.1, 'post insula L': 21.9, 'post insula R': 11.7, 'ACC': 11.2, 'SFG': 8.4, 'putamen L': 14.5, 'putamen R': 12.3, 'precentral': 22.6, 'postcentral': 6.7}", ''), ('', "AIlh {'IFG L': 72.0, 'IFG R': 20.4, 'ant insula L': 61.8, 'ant insula R': 20.1, 'post insula L': 21.9, 'post insula R': 11.7, 'ACC': 11.2, 'SFG': 8.4, 'putamen L': 14.5, 'putamen R': 12.3, 'precentral': 22.6, 'postcentral': 6.7}")]
0 error(s)
?? attempts/cera-2014-01.yaml
?? entries/cera-2014/
?? scripts
Fri Jan  1 03:10:27 UTC 2027
```

**Agent**

All 15 claims were tested and none is blocked. The paper's main finding, that modafinil increases connectivity of the right posterior insula (PIrh), was not reproduced, though that outcome depends on a slice order the files don't give. The entry passes its check and a clean-environment run, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| t0-no-group-difference | reproduced | yes |
| t0-anterior-insula-fc | not reproduced (12 of 28 region/map pairs) | yes |
| t0-posterior-insula-fc | not reproduced (8 of 28) | |
| anterior-posterior-patterns-differ | partially reproduced (6 of 8 comparisons) | |
| t1-anterior-insula-largely-similar | reproduced (12 of 12) | yes |
| t1-anterior-insula-adds-stg-dlpfc | partially reproduced (4 of 8) | yes |
| t1-posterior-insula-fc | not reproduced (8 of 28) | |
| no-drug-effect-other-seeds | reproduced | yes |
| drug-effect-pirh | not reproduced (smallest q 0.505) | yes |
| pirh-sfg-putamen-acc-bilateral | not reproduced | |
| pirh-right-mtg | not reproduced | |
| pirh-left-insula-temporal-pole | not reproduced | yes |
| pirh-mcc-increase | not reproduced | |
| pirh-table1-only-regions | not reproduced | yes |
| pirh-table1-clusters | not reproduced | |

Two cautions on reading these:
- **Drug effect:** with ascending slice order, one voxel passes FDR in two of four readings, which formally meets the "reproduced" criterion. I assumed descending before seeing any group map and kept it. At the Table 1 locations there is no increase with the drug even without a threshold.
- **The three region claims:** these outcomes reflect the strict Bonferroni threshold, not missing connections. At FDR q < 0.05, 28, 26 and 28 of the 28 pairs are found.

## 2. Dataset, assumptions and questions

**Findings about the data**
- **Major:**
  - The T1w and EPI headers disagree by about 7 mm in z, in the same direction in every session.
  - The sidecars give phase encoding as `i`, but the image ghosts run along `j` in 26 of 26 subjects.
  - There is no slice timing or slice order.
- **Minor:**
  - Runs have 145 volumes, where the original study reports 140.
  - sub-08 has no post-session T1w image.
  - Ages, dose and pill-to-scan delay are not given.

**Findings about the paper**
- The printed threshold (q < 0.02, t > 3.93) is hard to reconcile with the cluster sizes in Table 1.
- The tables' voxel counts cannot be in 3 mm voxels.

**Assumptions:** slices were read in descending order, and white-matter and CSF signals were taken from the smoothed data. I ran the alternative to each for every claim, and also a version using 140 volumes.

**Questions for the paper's authors**
- What was the slice order?
- Were correlations or regression weights taken to the group level?
- How were the three runs combined?
- Were the tissue signals taken before or after smoothing?
- Were 140 or 145 volumes used?
- Which voxels did the Bonferroni and FDR corrections cover?

I asked a reader no questions.

## 3. Protocol points

1. **Assumptions that flip an outcome.** Step 1.6 doesn't say how to choose when the data can't settle a detail and one option changes the outcome. I kept the choice made before seeing results and disclosed the other.
2. **Absence claims.** They are judged on the main reading only, yet "an outcome that differs between readings rests on an assumption". I marked both as assumed.
3. **Initial volumes.** The claims file says no volumes were removed, but its own count (140) doesn't match the files (145). I followed the instruction and ran 140 as a variant.
4. **Outside inputs.** A normalization template and an atlas are needed, but the rules only cover data the paper relies on. The atlas and template have no DOI or commit, so I pinned them by SHA-256 and listed them as inputs.
5. **`measured`.** There is no guidance for when no cluster exists to measure. I left it out and said so in the notes.
6. **Run stamp.** The README counts towards the stamp, so editing it after a run forces another 30-minute run. The protocol could say to write the README first.
7. **Severity of missing metadata.** The table doesn't clearly place a missing field that only sometimes matters. I rated slice timing major because it changes an outcome.

## 4. Runtime and failures

The notebook takes 29 minutes on four processes. The work finished at 03:10 UTC.

I found and fixed these problems along the way:
- **Registration:** the first template had no skull, so the fits were wrong. I switched to a full-head template.
- **Tissue segmentation:** it failed for sub-05 post. I replaced the method and reprocessed all sessions.
- **FDR cutoff:** rounding could drop the voxel exactly at the threshold. The fix matches a textbook calculation in 300 simulated maps, and it is what revealed the second ascending-order voxel.

An untracked `scripts` item in the repository root is a sandbox placeholder and should not be committed.

## End of run

78 turns, 209 minutes, $7.14 at API prices, result: success.
