# reddy-2024 · author · run 53233735945

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries entries/fouke-2025 docs claims attempts; cat docs/protocol.md
```

```
<persisted-output>
Output too large (96.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b491f2a8-b8a2-414a-80c8-f6bd3c07306e/tool-results/bkgvrw8te.txt

Preview (first 2KB):
Sat Jan  2 02:22:15 UTC 2027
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
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/reddy-2024.yaml; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc docs/protocol.md README.md docs/design.md docs/archives/openneuro.md; head -c 30000 docs/protocol.md
```

**Agent calls Bash**

```bash
head -c 24000 claims/reddy-2024.yaml
```

```
# Claims for Reddy, Clements, Brooks & Bright (2024), Cerebral Cortex, "Simultaneous cortical,
# subcortical, and brainstem mapping of sensory activation", doi:10.1093/cercor/bhae273, with data
# in OPENNEURO:ds005009.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md (Reader), version pilot-21.
#
# Text read: the article as served by PubMed Central (PMC11212354, JATS XML flattened to text), in
# paper/10.1093-cercor-bhae273.txt (main text, Methods, figure legends), and the supplement as a PDF
# (Supplementary Table 1, Figures 1 to 5, the tSNR methods), read in full. The main figures were not
# supplied. Figures 2 and 3 were read as images from the same PMC deposit, through Europe PMC.
# Figure 4 was seen only as a thumbnail, so the claims on it rest on its legend and the Results. The
# second reader saw Figures 2 to 4 at 800 pixels wide (PMC), and Figure 4 agrees with those claims.
#
# Code read.
# - BrightLab-ANVIL/Reddy_SensoryWholeBrain at b4f5aac35459b076f20a72baab2b8d0aebf1c84a (2024-04-15):
#   the subject-level model (x.GLM_REML_ICA.sh), 3dMEMA (x.GLM_Group_WholeBrain.sh) and randomise
#   (x.GLM_Group_Brainstem.sh). It has no script for clustering, the paired tests, tSNR, the
#   regressor or the medulla mask, and no component labels.
# - BrightLab-ANVIL/PreProc_BRAIN at 4cbe1dc3b704b6532ba6435cc17a8406333581f0 (2025-10-08): a shared
#   preprocessing library. It holds no script for the tedana call or the percent signal change. Its
[... 326 more lines not kept]
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b491f2a8-b8a2-414a-80c8-f6bd3c07306e/tool-results/baat1edv6.txt

Preview (first 2KB):
  879  9012 53984 docs/protocol.md
  158  1429 10245 README.md
  300  2355 15114 docs/design.md
   75   686  4925 docs/archives/openneuro.md
 1412 13482 84268 total
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 claims/reddy-2024.yaml; ls -la paper
```

```
he putamen of the Harvard-Oxford subcortical atlas at
    50% (legend of Figure 2). Reproduced when all three stimuli have significant voxels in the
    contralateral putamen. Partially reproduced when one or two have. Open details O1 to O4.
- id: putamen-somatotopy
  statement: In the contralateral putamen, foot activity is superior to hand activity.
  source: Results, Subcortical activation, paragraph 3; Figure 3
  quote: Foot putamen activity was located superior to hand putamen activity
  criterion: Significant voxels (M1 to M4) of the right hand and the right foot, the stimuli of Figure 3,
    inside the left putamen (Harvard-Oxford, 50%). Reproduced when the right-foot position has a larger
    MNI z than the right-hand position under both readings of O7. In Figure 3 the foot cluster
    runs above the outline of the putamen, so the result for the whole clusters that touch the
    putamen is shown as a variant. Open details O1 to O4 and O7.
  depends_on:
  - putamen-contralateral
- id: insula-foot-only
  statement: The foot stimulus, and neither hand stimulus, activates the left posterior insular cortex, in
    a region close to but distinct from S2.
  source: Results, Subcortical activation, paragraph 3; Supplementary Figure 1
  quote: For the foot stimulus only, activity was additionally detected in the left posterior insular
    cortex ( Supplementary Fig. 1 ) in a region close to, but distinct from, the secondary somatosensory
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,330p docs/protocol.md
```

**Agent calls Bash**

```bash
sed -n 331,620p docs/protocol.md
```

```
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
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 271 more lines not kept]
```

```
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
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
     (`claim`, `question`, the passage of the paper, and why the misreading
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 620,879p docs/protocol.md; cat docs/archives/openneuro.md
```

```
times) and `metadata_insufficient` (a variable without a description or a
  needed mapping), which are about the data; `methods_unavailable`,
  `code_mismatch` (published code that disagrees with the paper or the data)
  and `paper_inconsistency` (the paper disagrees with itself), which are
  about the paper; and `selection_undocumented` and `other`, which can be
  either, so give `about` for these two. In an attempt on several datasets,
  give each finding about the data its `datasets` (their folders, as in the
  claims file).

  Give each finding about the data its `severity`: how much it harms someone
  who uses the dataset. Rate what the finding shows, not how much work it
  took to find.

  | `severity` | Meaning | Examples |
  |---|---|---|
  | `critical` | The data are wrong, and nothing in the files shows it. An analysis that takes them as given comes out wrong. | One recording, session or unit deposited as two. Data filed under the wrong subject, session, area or label. Spikes, signals or events on different clocks. A spike train that holds another unit's spikes. Labels that say the opposite of the data. |
  | `major` | A main analysis is blocked or changed, and the user would notice. | Trials, behaviour or a whole condition missing. A column an analysis needs with no definition. Counts far from the paper's. A scale that cannot be read off the values: one that differs between files or within a series, or is off by a small factor. |
  | `minor` | The problem is evident from the values, or easy to work around. | A wrong unit label or conversion factor (volts that hold millivolts, meters that hold centimetres, degrees that hold radians). A small difference in counts. A missing description that the data make clear. Spike times that only need sorting. |

  Give a finding about the data the code that shows it: `notebook`, the
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -160; nproc; free -g; df -h . $TMPDIR; which fsl afni docker apptainer singularity conda mamba tcsh
```

```
Exit code 1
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

[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 42000 | tail -c +4000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds005009", tag: "1.0.0") { description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed directory id urls } } datasetv: dataset(id:"ds005009"){ snapshots { tag created } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r,timeout=120))
json.dump(d,open("files.json","w"))
print(d.get("errors"),d["data"]["snapshot"]["description"],d["data"].get("datasetv"))
f=[x for x in d["data"]["snapshot"]["files"] if not x["directory"]]
print(len(f),sum(x["size"] for x in f)/1e9)
import re,collections
for x in f:
    if "sub-" not in x["filename"] or "sub-01" in x["filename"] or "sub-06" in x["filename"] : print(x["size"],x["filename"])
E
python3 ls.py; which pdftotext
```

```
Exit code 1
None {'Name': 'Simultaneous cortical, subcortical, and brainstem mapping of sensory activation', 'ReferencesAndLinks': None, 'HowToAcknowledge': 'Please cite this paper: Neha A. Reddy, Rebecca G. Clements, Jonathan C. W. Brooks, Molly G. Bright (2024) Simultaneous cortical, subcortical, and brainstem mapping of sensory activation; bioRxiv 2024.04.11.589099; doi: https://doi.org/10.1101/2024.04.11.589099', 'DatasetDOI': 'doi:10.18112/openneuro.ds005009.v1.0.0'} {'snapshots': [{'tag': '1.0.0', 'created': '2024-04-15T16:46:52.000Z'}]}
1121 37.349871528
36 CHANGES
833 dataset_description.json
427 .gitattributes
341 README.md
247 participants.json
217 participants.tsv
191 task-lefthand_events.tsv
191 task-rightfoot_events.tsv
191 task-righthand_events.tsv
3120 sub-06/func/sub-06_task-lefthand_run-1_echo-1_bold.json
189173789 sub-06/func/sub-06_task-lefthand_run-1_echo-1_bold.nii.gz
3086 sub-06/func/sub-06_task-lefthand_run-1_echo-1_sbref.json
821778 sub-06/func/sub-06_task-lefthand_run-1_echo-1_sbref.nii.gz
3124 sub-06/func/sub-06_task-lefthand_run-1_echo-2_bold.json
172652090 sub-06/func/sub-06_task-lefthand_run-1_echo-2_bold.nii.gz
3090 sub-06/func/sub-06_task-lefthand_run-1_echo-2_sbref.json
756242 sub-06/func/sub-06_task-lefthand_run-1_echo-2_sbref.nii.gz
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la entries/fouke-2025 ; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -150; ls papers/datasets | grep reddy; cat papers/datasets/reddy-2024.yaml; ls papers/author-notes | grep reddy
```

```
total 160
drwxr-xr-x   2 runner runner  4096 Jan  2 02:14 .
drwxr-xr-x 803 runner runner 36864 Jan  2 02:14 ..
-rw-r--r--   1 runner runner  2144 Jan  2 02:14 README.md
-rw-r--r--   1 runner runner   907 Jan  2 02:14 entry.yaml
-rw-r--r--   1 runner runner 16218 Jan  2 02:14 omr.py
-rw-r--r--   1 runner runner 79403 Jan  2 02:14 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Jan  2 02:14 requirements.in
-rw-r--r--   1 runner runner  5989 Jan  2 02:14 requirements.lock.txt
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
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('paper/10.1093-cercor-bhae273.txt').read()
i=t.find('Materials and methods'); print(i)
import re
for m in re.finditer(r'\n(#+ .*|[A-Z][^\n.]{5,80})\n',t): print(m.start(),m.group(1)[:80])
print(t[6000:22500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('paper/10.1093-cercor-bhae273.txt').read()
print(t[22500:47500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 -m pip --version; which uv; uv venv v -p 3.12 2>&1 | tail -1; uv pip install -p v numpy scipy pandas nibabel matplotlib pypdf requests nilearn 2>&1 | tail -2; cat > small.py <<'E'
import json,requests,io,pypdf,glob
d=json.load(open("files.json"))["data"]["snapshot"]["files"]
u={x["filename"]:x for x in d}
for k in ["README.md","CHANGES","participants.json","participants.tsv","dataset_description.json","task-lefthand_events.tsv","task-rightfoot_events.tsv","task-righthand_events.tsv",".bidsignore","sub-01/func/sub-01_task-righthand_run-1_echo-1_bold.json","sub-01/func/sub-01_task-righthand_run-1_echo-1_sbref.json","sub-01/fmap/sub-01_run-1_phasediff.json","derivatives/manual_ica/sub-01/sub-01_task-righthand_run-1_desc-icaclassification.tsv","derivatives/manual_ica/sub-01/sub-01_task-righthand_run-2_desc-icaclassification.tsv"]:
    if k in u: print("==",k,u[k]["urls"][0][:150]);print(requests.get(u[k]["urls"][0]).text)
t=requests.get(u["derivatives/ica_components/sub-01/sub-01_task-righthand_run-1_desc-ica.tsv"]["urls"][0]).text
print(t[:600],len(t.splitlines()))
for x in d:
  if x["filename"].startswith("derivatives") and "sub-" not in x["filename"]: print(x["filename"],x["size"])
for f in glob.glob("paper/*.pdf"):
  r=pypdf.PdfReader(f)
  for p in r.pages: print("---");print(p.extract_text())
E
v/bin/python small.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > bw.py <<'E'
import json,requests,time,io,gzip,numpy as np,nibabel as nib
from concurrent.futures import ThreadPoolExecutor
u={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
def get(k,n=4):
    url=u[k]["urls"][0];s=u[k]["size"]
    step=s//n+1
    with ThreadPoolExecutor(n) as ex:
        return b"".join(ex.map(lambda a: requests.get(url,headers={"Range":f"bytes={a}-{min(s,a+step)-1}"}).content,range(0,s,step)))
def load(k):
    b=get(k); t=time.time(); 
    try: b=gzip.decompress(b)
    except Exception as e: print("notgz",e)
    im=nib.Nifti1Image.from_bytes(b); return im
for k in ["sub-06/func/sub-06_task-righthand_run-1_echo-1_bold.nii.gz","derivatives/optimally_combined/sub-06/sub-06_task-righthand_run-1_desc-oc.nii.gz","derivatives/optimally_combined/sub-06/sub-06_task-righthand_run-2_desc-oc.nii.gz","sub-06/func/sub-06_task-righthand_run-1_echo-1_sbref.nii.gz","sub-06/func/sub-06_task-righthand_run-2_echo-1_sbref.nii.gz","sub-06/fmap/sub-06_run-1_phasediff.nii.gz","sub-06/fmap/sub-06_run-1_magnitude1.nii.gz","sub-06/anat/sub-06_T1w.nii.gz","derivatives/medulla_mask/space-MNI152NLin6ASym_desc-lowermedulla_mask.gz"]:
    for n in ((1,8) if "echo-1_bold" in k else (8,)):
        t=time.time(); b=get(k,n); dt=time.time()-t; print(k,len(b)/1e6,"MB",round(dt,2),"s",n)
    t=time.time(); im=load(k); print(im.shape,im.get_data_dtype(),im.header.get_zooms(),im.header["descrip"],im.header["scl_slope"],round(time.time()-t,1)); print(np.round(im.affine,3))
    d=np.asanyarray(im.dataobj); print(d.min(),d.max(),d.mean(), (d!=0).mean())
E
v/bin/python bw.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for h in https://github.com/BrightLab-ANVIL/Reddy_SensoryWholeBrain https://github.com/BrightLab-ANVIL/PreProc_BRAIN; do git clone -q $h 2>&1|tail -2; done; ls -R Reddy_SensoryWholeBrain PreProc_BRAIN | head -60; for c in "https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/repodata.json" "https://zenodo.org/api/records/5499504" "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym&max-keys=5" "https://raw.githubusercontent.com/afni/afni/AFNI_23.2.12/src/R_scripts/3dMEMA.R" "https://afni.nimh.nih.gov/pub/dist/tgz/" ; do curl -sL -m 60 -o /dev/null -w "%{http_code} %{size_download} $c\n" "$c"; done
```

```
Sat Jan  2 02:23:39 UTC 2027
sub-06/func/sub-06_task-righthand_run-1_echo-1_bold.nii.gz 189.734316 MB 2.13 s 1
sub-06/func/sub-06_task-righthand_run-1_echo-1_bold.nii.gz 189.734316 MB 0.69 s 8
(104, 104, 44, 235) uint16 (np.float32(1.7307693), np.float32(1.7307693), np.float32(4.0), np.float32(2.2)) np.bytes_(b'TE=13;Time=92839.560;phase=1;mb=2') nan 1.7
[[-1.72800e+00 -4.50000e-02 -2.14000e-01  1.02918e+02]
 [-4.70000e-02  1.73000e+00  8.70000e-02 -9.00930e+01]
 [-9.20000e-02 -4.00000e-02  3.99300e+00 -8.24850e+01]
 [ 0.00000e+00  0.00000e+00  0.00000e+00  1.00000e+00]]
0 38049 3832.620179199381 0.9900592771079166
derivatives/optimally_combined/sub-06/sub-06_task-righthand_run-1_desc-oc.nii.gz 105.392566 MB 0.45 s 8
(104, 104, 44, 225) float32 (np.float32(1.7307693), np.float32(1.7307693), np.float32(4.0), np.float32(2.2)) np.bytes_(b'2203.10-dirty 2023-07-12T15:42:32+01:00') nan 1.3
[[-1.72800e+00 -4.50000e-02 -2.14000e-01  1.02918e+02]
 [-4.70000e-02  1.73000e+00  8.70000e-02 -9.00930e+01]
 [-9.20000e-02 -4.00000e-02  3.99300e+00 -8.24850e+01]
 [ 0.00000e+00  0.00000e+00  0.00000e+00  1.00000e+00]]
0.0 22799.945 1754.4817 0.27025618612157076
derivatives/optimally_combined/sub-06/sub-06_task-righthand_run-2_desc-oc.nii.gz 105.135816 MB 0.56 s 8
(104, 104, 44, 225) float32 (np.float32(1.7307693), np.float32(1.7307693), np.float32(3.9999998), np.float32(2.2)) np.bytes_(b'2203.10-dirty 2023-07-12T15:42:32+01:00') nan 1.4
[[-1.7280e+00  9.0000e-03 -2.0500e-01  9.9212e+01]
 [ 1.0000e-03  1.7250e+00  3.2800e-01 -9.4040e+01]
[... 47 more lines not kept]
```

```
PreProc_BRAIN:
DistortCorrect_singleTE_GE-bold.mov
README.md
topup_datain_example.txt
x.PreProc_BET-3D
x.PreProc_BET-4D
x.PreProc_DistortCorrect
x.PreProc_DistortCorrect_FUGUE_ME.sh
x.PreProc_DistortCorrect_ME.sh
x.PreProc_MEANTS-4D
x.PreProc_ME_Conservative_Model.sh
x.PreProc_Mask-4D
x.PreProc_RUN_Template
x.PreProc_SEG-anat
x.PreProc_TissueReg_anat2stand.sh
x.PreProc_TissueReg_func2anat.sh
x.PreProc_TissueReg_func2anat_fmap.sh
x.PreProc_TissueReg_func2stand.sh
x.PreProc_TissueReg_func2standConcat.sh
x.PreProc_Transform_lin.sh
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat Reddy_SensoryWholeBrain/x.* Reddy_SensoryWholeBrain/README.md; cd PreProc_BRAIN; cat x.PreProc_DistortCorrect_FUGUE_ME.sh x.PreProc_fmapPrep.sh x.PreProc_TissueReg_func2anat_fmap.sh x.PreProc_TissueReg_anat2stand.sh x.PreProc_VolReg-4D_ME.sh x.PreProc_Transform_nonlin.sh| grep -v '^#' | grep -v '^$'
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b491f2a8-b8a2-414a-80c8-f6bd3c07306e/tool-results/by9tlftyn.txt

Preview (first 2KB):
#!/bin/bash
#This script uses subject-level beta coefficient maps to create a group-level general linear model using FSl randomise.

#Check if the inputs are correct
if [ $# -ne 8 ]
then
  echo "Insufficient inputs"
  echo "Input 1 should be the input folder for the beta coef maps in MNI space"
  echo "Input 2 should be the beta coef file suffixes"
  echo "Input 3 should be maximum number of permutations"
  echo "Input 4 should be the brainstem mask"
  echo "Input 5 should be the subject IDs"
  echo "Input 6 should be the output prefix"
  echo "Input 7 should be the output directory"
  echo "Input 8 should be the sensory stimulus tested"
  exit
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s https://raw.githubusercontent.com/afni/afni/AFNI_23.2.12/src/R_scripts/3dMEMA.R > 3dMEMA.R; python3 - <<'E'
import json,urllib.request
d=json.load(urllib.request.urlopen("https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/repodata.json"))
for k,v in {**d["packages"],**d.get("packages.conda",{})}.items():
    if v["name"] in("fsl-data_atlases","fsl-data_standard","fsl-atlasquery") or "atlas" in k: print(k,v["size"],v.get("sha256"))
z=json.load(urllib.request.urlopen("https://zenodo.org/api/records/5499504"))
print(z["metadata"]["title"],z["metadata"]["description"][:500])
for f in z["files"]: print(f["key"],f["size"],f["checksum"],f["links"]["self"])
import urllib.parse
for q in ["Saranathan thalamic atlas","brainstem atlas Adil","Adil brainstem connectome atlas 2021","cuneate gracile nucleus atlas MNI"]:
    r=json.load(urllib.request.urlopen("https://zenodo.org/api/records?size=6&q="+urllib.parse.quote(q)))
    print("##",q)
    for h in r["hits"]["hits"]: print(h["id"],h["metadata"]["title"][:110],[ (f["key"],f["size"]) for f in h.get("files",[])][:5])
E
grep -n "function\|knha\|KHtest\|max_zeros\|nNonzero\|tau\b" 3dMEMA.R | head -120
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1484,1735p 3dMEMA.R; sed -n 2020,2075p 3dMEMA.R; cat Reddy_SensoryWholeBrain/x.GLM_REML_ICA.sh | sed -n 20,200p
```

```
rmaB <- function( yi, vi, n, p, X, resOut, lapMod, 
                  knha=FALSE, con=list(thr=10^-8, maxiter=200, thrZ=1.3)) {

# yi: vector of dependent variable values
# vi: corresponding variances of yi 
# n: number of rows
# p: number of regressors (columns in design matrix X) including covariates   
# X: fixed effects matrix including covariates 
# knha: adopting knha t-test?
# con$thr: converging threshold for REML
# con$maxiter: maximum # of converging iterations for REML

	Y <- as.matrix(yi)
	   
	tr <- function(X) sum(diag(X))

   W0     <- diag(1/vi)
   tmp0   <- t(X) %*% W0
   #P0     <- W0 - t(tmp0) %*% solve(tmp0 %*% X) %*% tmp0
   # catch the case when matrix tmp0 %*% X is singular 
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "3dMEMA" -A25 Reddy_SensoryWholeBrain/x.GLM_Group_WholeBrain.sh | tail -40;cd PreProc_BRAIN; for f in x.PreProc_DistortCorrect_FUGUE_ME.sh x.PreProc_fmapPrep.sh x.PreProc_TissueReg_func2anat_fmap.sh x.PreProc_TissueReg_anat2stand.sh x.PreProc_TissueReg_func2standConcat.sh x.PreProc_Transform_nonlin.sh; do echo "=== $f"; grep -E '(fugue|fsl_|epi_reg|flirt|fnirt|applywarp|convertwarp|fslmaths|bet|convert_xfm) ' $f; done
```

```
34:if [ ! -f ${output_dir}/"3dMEMA_${output_prefix}_${stim}.nii.gz" ]
35-then
36-
37:    run3dMEMA="3dMEMA -prefix ${output_dir}/3dMEMA_${output_prefix}_${stim}"
38:    run3dMEMA="${run3dMEMA} -set ${stim}"
39-    for subject in ${sub_IDs}
40-    do
41-      bcoef="${input_prefix}/${sub_ID}_${beta_suffix}.nii.gz"
42-      tstat="${input_prefix}/${sub_ID}_${tstat_suffix}.nii.gz"
43:      run3dMEMA="${run3dMEMA} ${subject} ${bcoef} ${tstat}"
44-    done
45-
46:    run3dMEMA="${run3dMEMA} -unequal_variance -verb 1"
47:    run3dMEMA="${run3dMEMA} -max_zeros 0.25 -model_outliers"
48:    run3dMEMA="${run3dMEMA} -mask ${brain_mask}"
49-
50:    eval ${run3dMEMA}
51-
52-else
53-  echo "** ALREADY RUN: ${output_prefix}_${stim} **"
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p at; cd at; time curl -s -O https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/fsl-data_atlases-2103.0-0.tar.bz2; sha256sum *.bz2; tar tjf *.bz2 | grep -iE "harvard|juelich|cereb" | head -60; tar xjf *.bz2; python3 - <<'E'
import json,urllib.request
z=json.load(urllib.request.urlopen("https://zenodo.org/api/records/5499504"))
print(z.get("files"), z["metadata"].get("access_right"), z["links"])
v=json.load(urllib.request.urlopen("https://zenodo.org/api/records/5499504/versions?size=20"))
for h in v["hits"]["hits"]: print(h["id"],h["metadata"]["title"],h["metadata"]["publication_date"],[ (f["key"],f["size"],f["checksum"]) for f in h.get("files",[])])
E
```

Result: the fetched text is not kept.

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

Result: no output.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; python3 - <<'E'
import json,urllib.request,urllib.parse
def g(u):
    try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-client"}),timeout=30))
    except Exception as e: return {"err":str(e)}
for q in ["THOMAS thalamus atlas MNI","saranathan thalamic atlas","Atlas-Thalamus_space-MNI","hips_thomas","brainstem atlas MNI cuneate gracile","Adil brainstem atlas"]:
    r=g("https://api.github.com/search/repositories?per_page=8&q="+urllib.parse.quote(q)); print("##",q,r.get("err"),[(i["full_name"],i["description"]) for i in r.get("items",[])])
E
ls at/data/atlases; head -60 at/data/atlases/Juelich.xml | grep -n GM; cat at/data/atlases/Juelich.xml | grep -iE "OP[1-4]|somatos"; grep label at/data/atlases/Cerebellum_MNIfnirt.xml; grep label at/data/atlases/HarvardOxford-Subcortical.xml; grep -iE "gyrus|insular" at/data/atlases/HarvardOxford-Cortical.xml | grep -iE "central|insul"
```

```
Sat Jan  2 02:24:40 UTC 2027
## THOMAS thalamus atlas MNI None []
## saranathan thalamic atlas None []
## Atlas-Thalamus_space-MNI None []
## hips_thomas None [('thalamicseg/hipsthomasdocker', 'Docker version of HIPS-THOMAS'), ('AartiLakshmi/fluffy-octo-eureka', 'About us Miranda\'s Rescue Board of Directors      Shannon Miranda - President / Founder \u200b     Brian Paris - Treasurer / DM  Large Animal & Exotic Animal Adoption/Rescue      Shannon Miranda  Dog & Cat Adoption/Rescue      Manager - Shannon Miranda       Office Manager - Maria  Website      Chris      Dog Training      Shannon      Kimber  Ranch Hands       James       Mikayla       Blake        Logan       Dylan        Stephanie       Thomas       Mike - (handyman)       Curtis  Equine       Mikayla       Roseann \u200b      Thomas       Stephanie       Dylan  Cute Little Critter Foster Care       Granny  Puppy & Kitten Foster Moms       Kat       Laney  Farriers       Roy Equine       Ian - Equine / Large Livestock       Jessica - Mini\'s / Goats  Shearer       Shannon       Kevin   Veterinarians       Riverwalk Veterinary Hospital       Ferndale Vet & Fortuna Vet  We bid a fond farewell to our Rescue Mascot Skyy, a 180lb Harlequin Great Dane. Skyy could be found wagging his tail all day long around the rescue grounds. He was just a big happy-go-lucky guy who loved everyone! We miss you terribly big boy and our lives will never be the same without you. Shown below was one of his favorite things...getting a massage from our friend Kimber; and he loved to curl up in small dogs beds. That was Skyy, a silly goofy good boy. Dear sweet ole\' buddy, now you have no more pain in your hips and now you can jump and play all you want in Doggie Paradise. Much love from your Miranda Rescue Family. Rest in Peace 2007 - 2015. Miranda\'s Rescue For Large & Small Animals is a no-kill rescue, adoption & sanctuary facility that brings relief to hundreds of distressed, neglected, abused & discarded animals, large & smal
[... 150 more lines not kept]
```

**Agent calls WebSearch**

```json
{
 "query": "Saranathan thalamic nuclei atlas MNI \"Atlas-Thalamus_space-MNI_hemi-left_label-AllNuclei_desc-MaxProb.nii.gz\" download github OR figshare OR osf"
}
```

**Agent calls WebSearch**

```json
{
 "query": "Adil 2021 high resolution human brainstem atlas MNI space cuneate nucleus gracile nucleus NIfTI download Duke CIVM Lead-DBS"
}
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in "https://api.github.com/search/code?q=THOMAS+thalamus" "https://api.github.com/repos/thalamicseg/hipsthomasdocker/git/trees/main?recursive=1" "https://api.github.com/repos/thalamicseg/hipsthomasdocker/git/trees/master?recursive=1" "https://zenodo.org/api/records/5499504/files"; do curl -s -m 30 -A research-client "$u" | head -c 700; echo; done; python3 - <<'E'
import json,urllib.request,urllib.parse
for base in ["https://zenodo.org/api/records?size=10&q=","https://api.figshare.com/v2/articles?page_size=10&search_for="]:
  for q in ["thalamus nuclei atlas MNI pulvinar VPL THOMAS","medulla atlas cuneate","brainstem nuclei atlas"]:
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(base+urllib.parse.quote(q),headers={"User-Agent":"research-client"}),timeout=40))
        L=r["hits"]["hits"] if "zenodo" in base else r
        print("##",q,[(x["id"],(x.get("metadata") or x)["title"][:90]) for x in L])
    except Exception as e: print(q,e)
E
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

```
{"message":"API rate limit exceeded for 3.41.210.68. (But here's the good news: Authenticated requests get a higher rate limit. Check out the documentation for more details.)","documentation_url":"https://docs.github.com/rest/overview/resources-in-the-rest-api#rate-limiting"}

{"message":"API rate limit exceeded for 3.41.210.68. (But here's the good news: Authenticated requests get a higher rate limit. Check out the documentation for more details.)","documentation_url":"https://docs.github.com/rest/overview/resources-in-the-rest-api#rate-limiting"}

{"message":"API rate limit exceeded for 3.41.210.68. (But here's the good news: Authenticated requests get a higher rate limit. Check out the documentation for more details.)","documentation_url":"https://docs.github.com/rest/overview/resources-in-the-rest-api#rate-limiting"}

{"status": 403, "message": "Permission denied."}
## thalamus nuclei atlas MNI pulvinar VPL THOMAS [(5044472, 'Data used to create the atlas for In vivo structural MRI-based atlas of human thalamic nuc'), (5499504, 'Data for In vivo structural MRI-based atlas of human thalamic nuclei'), (1405484, 'Dataset In-vivo probabilistic atlas of human thalamic nuclei based on diffusion weighted m'), (1229145, 'The primate mediodorsal (MD) nucleus and its projection to the frontal lobe'), (20473972, 'Revisiting the Role of Structural Connectivity-Based Parcellation in Thalamic Nuclei Segme'), (24297306, 'μBrain - a 3D volumetric reconstruction of the mid-fetal brain'), (11107219, 'Thalamocortical interactions shape hierarchical neural variability  during stimulus percep'), (10635659, 'Calcium-binding proteins as markers of layer-I projecting vs. deep layer-projecting thalam'), (16939708, 'Causal Cortical and Thalamic Connections in the Human Brain'), (8400882, 'MERFISH on developing thalamus')]
## medulla atlas cuneate [(1714089, 'An Atlas of the Medulla and Midbrain'), (13754962, 'The Atlas-Medulla Nexus: Bridging Ancient Wisdom and Modern Neuroscience'), (81
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for r in 5499504/files/Atlas-Thalamus_space-MNI_hemi-left_label-AllNuclei_desc-MaxProb.nii.gz 3952827/files/MNIMaxProb_left.nii.gz 5044766/files/Atlas-Thalamus_space-MNI_hemi-left_label-AllNuclei_desc-MaxProb.nii.gz 3966531/files/MNIMaxProb_left.nii.gz; do curl -sL -m 30 -o /dev/null -w "%{http_code} %{size_download} $r\n" "https://zenodo.org/records/$r?download=1"; done
for r in netstim/leaddbs thalamicseg/hipsthomasdocker thalamicseg/thomas_new PennLINC/AtlasPack; do d=$(basename $r); GIT_TERMINAL_PROMPT=0 timeout 300 git clone -q --filter=blob:none --no-checkout --depth 1 https://github.com/$r g_$d 2>&1 | tail -1; echo "== $r $(git -C g_$d rev-parse HEAD)"; git -C g_$d ls-tree -r --name-only HEAD | grep -iE "thomas|saranath|cuneat|gracil|adil|thalam" | head -40; done; git -C g_leaddbs ls-tree -d -r --name-only HEAD | grep -i "atlases/" | cut -d/ -f1-5 | sort -u | head -60; date -u
```

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8480283/",
 "prompt": "How can the atlas data be accessed/downloaded (URLs, login)? Is there an MNI-space version? Quote statements on data availability."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.lead-dbs.org/helpsupport/knowledge-base/atlasesresources/atlases-2/",
 "prompt": "List every atlas containing Saranathan / THOMAS thalamic nuclei or brainstem/medulla nuclei (cuneate, gracile), with download URLs."
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p th; for s in left right; do curl -sL "https://zenodo.org/records/3966531/files/MNIMaxProb_$s.nii.gz?download=1" -o th/$s.nii.gz; done; file th/*; curl -s https://zenodo.org/api/records/3966531 | python3 -c "
import json,sys,re;d=json.load(sys.stdin);print(d['metadata'].get('access_right'),d['metadata'].get('license'),re.sub('<[^>]+>',' ',d['metadata']['description']))"
cd g_leaddbs; git show HEAD:ext_libs/dsi_studio/atlas/human/THOMAS.txt; git show HEAD:ext_libs/dsi_studio/atlas/human/THOMAS_license.txt | head; git show HEAD:ext_libs/dsi_studio/atlas/human/THOMAS.nii.gz > ../th/dsi.nii.gz; cd ..
v/bin/python - <<'E'
import nibabel as nib,numpy as np,glob
for f in glob.glob("th/*.nii.gz"):
    try: im=nib.load(f)
    except Exception as e: print(f,e);continue
    d=np.asanyarray(im.dataobj);print(f,im.shape,im.affine.round(2).tolist());
    for l in np.unique(d):
        if l: ijk=np.argwhere(d==l); print(int(l),len(ijk),nib.affines.apply_affine(im.affine,ijk.mean(0)).round(1))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; uv pip install -p v antspyx numba scikit-image statsmodels threadpoolctl 2>&1 | tail -3
curl -s "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01" | tr '>' '\n' | grep "</Key" | head -60; curl -sI "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_T1w.nii.gz" | grep -iE "version|length"; curl -sI "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_desc-brain_mask.nii.gz" | grep -iE "version|length"
v/bin/python - <<'E'
import json,re
u={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"] if not x["directory"]}
for s in range(1,16):
    k=[f for f in u if f"/sub-{s:02d}_" in f]
    print(s,len(k),sorted({re.search(r"task-(\w+)_run-(\d)",f).group(0) for f in k if f.endswith("echo-1_bold.nii.gz")}),[f.split("/")[-1] for f in k if "phasediff.nii" in f],len([f for f in k if "desc-oc" in f]),len([f for f in k if "desc-ica." in f]),len([f for f in k if "classif" in f]))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > lab.py <<'E'
import json,io,re,requests,collections,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
fl=json.load(open("files.json"))["data"]["snapshot"]["files"];u={x["filename"]:x for x in fl if not x["directory"]}
ids=collections.defaultdict(list)
for k,x in u.items(): ids[x["id"]].append(k)
for v in ids.values():
    if len(v)>1: print("DUP",v)
def rd(k): return pd.read_csv(io.BytesIO(requests.get(u[k]["urls"][0]).content),sep="\t")
ks=sorted(k for k in u if "icaclass" in k)
with ThreadPoolExecutor(8) as ex:
    C=list(ex.map(rd,ks)); I=list(ex.map(lambda k: rd(k.replace("manual_ica","ica_components").replace("icaclassification","ica")),ks))
dof=[]
for k,c,i in zip(ks,C,I):
    r=(c.classification=="rejected").sum(); dof.append(213-r)
    print(k.split("/")[-1][:34],len(c),r,i.shape,set(c.classification),list(i.columns)==list(c.Component), i.isna().sum().sum())
print(np.percentile(dof,[0,25,50,75,100]))
js=[k for k in u if k.endswith("bold.json") and "echo-1" in k]
with ThreadPoolExecutor(8) as ex: J=list(ex.map(lambda k:requests.get(u[k]["urls"][0]).json(),js))
for k,j in zip(js,J): print(k.split("/")[-1][:34],j["AcquisitionTime"],j["EchoTime"],j["RepetitionTime"],j["EffectiveEchoSpacing"],j["PhaseEncodingDirection"],j["ProtocolName"],j["TaskName"],j["ReceiveCoilName"])
E
v/bin/python lab.py
```

```
DUP ['task-lefthand_events.tsv', 'task-rightfoot_events.tsv', 'task-righthand_events.tsv']
DUP ['sub-15/fmap/sub-15_run-1_magnitude1.json', 'sub-15/fmap/sub-15_run-2_magnitude1.json']
DUP ['sub-15/fmap/sub-15_run-1_magnitude1.nii.gz', 'sub-15/fmap/sub-15_run-2_magnitude1.nii.gz']
DUP ['sub-15/fmap/sub-15_run-1_magnitude2.json', 'sub-15/fmap/sub-15_run-2_magnitude2.json']
DUP ['sub-15/fmap/sub-15_run-1_magnitude2.nii.gz', 'sub-15/fmap/sub-15_run-2_magnitude2.nii.gz']
DUP ['sub-15/fmap/sub-15_run-1_phasediff.json', 'sub-15/fmap/sub-15_run-2_phasediff.json']
DUP ['sub-15/fmap/sub-15_run-1_phasediff.nii.gz', 'sub-15/fmap/sub-15_run-2_phasediff.nii.gz']
DUP ['sub-14/fmap/sub-14_run-1_magnitude1.json', 'sub-14/fmap/sub-14_run-2_magnitude1.json']
DUP ['sub-14/fmap/sub-14_run-1_magnitude1.nii.gz', 'sub-14/fmap/sub-14_run-2_magnitude1.nii.gz']
DUP ['sub-14/fmap/sub-14_run-1_magnitude2.json', 'sub-14/fmap/sub-14_run-2_magnitude2.json']
DUP ['sub-14/fmap/sub-14_run-1_magnitude2.nii.gz', 'sub-14/fmap/sub-14_run-2_magnitude2.nii.gz']
DUP ['sub-14/fmap/sub-14_run-1_phasediff.json', 'sub-14/fmap/sub-14_run-2_phasediff.json']
DUP ['sub-14/fmap/sub-14_run-1_phasediff.nii.gz', 'sub-14/fmap/sub-14_run-2_phasediff.nii.gz']
DUP ['sub-13/fmap/sub-13_run-1_magnitude1.json', 'sub-13/fmap/sub-13_run-2_magnitude1.json']
DUP ['sub-13/fmap/sub-13_run-1_magnitude1.nii.gz', 'sub-13/fmap/sub-13_run-2_magnitude1.nii.gz']
DUP ['sub-13/fmap/sub-13_run-1_magnitude2.json', 'sub-13/fmap/sub-13_run-2_magnitude2.json']
DUP ['sub-13/fmap/sub-13_run-1_magnitude2.nii.gz', 'sub-13/fmap/sub-13_run-2_magnitude2.nii.gz']
DUP ['sub-13/fmap/sub-13_run-1_phasediff.json', 'sub-13/fmap/sub-13_run-2_phasediff.json']
DUP ['sub-13/fmap/sub-13_run-1_phasediff.nii.gz', 'sub-13/fmap/sub-13_run-2_phasediff.nii.gz']
DUP ['sub-12/fmap/sub-12_run-1_magnitude1.json', 'sub-12/fmap/sub-12_run-2_magnitude1.json']
[... 133 more lines not kept]
```

**Agent**

The component labels already reproduce the paper's degrees of freedom exactly (quartiles 171, 181 and 191), so this is the authors' own classification. Writing the pipeline module now.

**Agent calls Bash**

```bash
mkdir -p entries/reddy-2024; cd entries/reddy-2024; cat > sensory.py <<'E'
"""Loading and analysis of OPENNEURO:ds005009 (Reddy et al. 2024, doi:10.1093/cercor/bhae273).

The paper's tools (AFNI 23.2.12, FSL 6.0.7.2) cannot be installed from a Python lock file, so their
methods are written here. Where each part comes from:

- realign: rigid realignment of echo 1 to the scan's Single Band reference (Methods, Functional MRI
  preprocessing; AFNI 3dvolreg). Least squares, cubic interpolation.
- shift_map, unwarp: distortion correction from the field map (Methods; fsl_prepare_fieldmap and
  fugue). Used only for what the dataset does not hold already corrected (echo images).
- gls: 3dREMLfit, that is, restricted maximum likelihood of an ARMA(1,1) noise model per voxel on
  AFNI's default grid (a from 0 to 0.8, b from -0.8 to 0.8, step 0.1, lag-1 correlation not
  negative), noise independent between runs (Methods, Subject-level model; x.GLM_REML_ICA.sh).
- design: x.GLM_REML_ICA.sh, run by run Legendre polynomials to order 4, motion, rejected components
  padded with zeros, and the task.
- bbr: boundary-based registration, the method of FSL's epi_reg (Methods, Whole-brain analysis).
- anat_to_mni: ANTs affine and SyN in place of flirt and fnirt (a deviation: fnirt is not in Python).
- mema: port of the one-sample path of AFNI's 3dMEMA.R (rmaB, AFNI_23.2.12) with the options of
  x.GLM_Group_WholeBrain.sh (-max_zeros 0.25 -model_outliers, Knapp-Hartung on by default).
- tfce, randomise: FSL randomise -1 -T -n 1024 (x.GLM_Group_Brainstem.sh): H = 2, E = 0.5,
  neighbours by faces, edges or corners as in randomise's 3D default (connectivity 6, faces, is run
  too), 100 steps, all 1024 sign flips of ten subjects.
- acf_params, clustsim: 3dFWHMx and 3dClustSim.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS",
           "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_k, "1")
import bz2, gzip, hashlib, io, json, math, resource, tarfile, tempfile, time, zlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd
import requests
import nibabel as nib
import numba as nb
from scipy import ndimage, optimize, stats, fft as sfft
from nibabel.affines import apply_affine

DATASET, TAG = "ds005009", "1.0.0"
TR, NDROP, NVOL = 2.2, 10, 225
STIMS = {"RH": "righthand", "LH": "lefthand", "RF": "rightfoot"}
HAND = [f"sub-{i:02d}" for i in range(1, 11)]
FOOT = [f"sub-{i:02d}" for i in range(6, 16)]
SUBJECTS = {"RH": HAND, "LH": HAND, "RF": FOOT}
ALL = [f"sub-{i:02d}" for i in range(1, 16)]

# ---------------------------------------------------------------- reading
_files = None
_session = requests.Session()


def _http(url, headers=None, tries=5, post=None):
    for i in range(tries):
        try:
            r = _session.post(url, json=post, timeout=120) if post else \
                _session.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            return r
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 ** i)


def files():
    """Files of the pinned snapshot: path -> {size, id, url}."""
    global _files
    if _files is None:
        q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
        d = _http("https://openneuro.org/crn/graphql", post={"query": q}).json()
        _files = {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
                  for f in d["data"]["snapshot"]["files"] if not f["directory"]}
    return _files


def fetch(path, parts=4):
    """One file of the snapshot, into memory, checked against its size."""
    f = files()[path]
    url, size = f["url"], f["size"]
    if size < 2 ** 22:
        b = _http(url).content
    else:
        step = size // parts + 1
        with ThreadPoolExecutor(parts) as ex:
            b = b"".join(ex.map(lambda a: _http(
                url, {"Range": f"bytes={a}-{min(size, a + step) - 1}"}).content, range(0, size, step)))
    assert len(b) == size, path
    return b


def nifti(b):
    return nib.Nifti1Image.from_bytes(gzip.decompress(b))


def image(path):
    return nifti(fetch(path))


def series(path, skip=0):
    """4D image as float32, time first and volumes in C order (t, z, y, x)."""
    im = image(path)
    a = np.asarray(im.dataobj.get_unscaled() if hasattr(im.dataobj, "get_unscaled") else im.dataobj)
    return a.transpose(3, 2, 1, 0)[skip:].astype(np.float32), im.affine


def volume(path):
    im = image(path)
    return np.asarray(im.dataobj, dtype=np.float32), im.affine


def tsv(path):
    return pd.read_csv(io.BytesIO(fetch(path)), sep="\t")


def scans(sub):
    return [(st, r) for st in STIMS for r in (1, 2)
            if f"{sub}/func/{sub}_task-{STIMS[st]}_run-{r}_echo-1_bold.nii.gz" in files()]


def func_path(sub, st, run, echo, kind="bold"):
    return f"{sub}/func/{sub}_task-{STIMS[st]}_run-{run}_echo-{echo}_{kind}.nii.gz"


def oc_path(sub, st, run):
    return f"derivatives/optimally_combined/{sub}/{sub}_task-{STIMS[st]}_run-{run}_desc-oc.nii.gz"


def components(sub, st, run):
    """(time courses of rejected components, number of components)."""
    stem = f"{sub}/{sub}_task-{STIMS[st]}_run-{run}_desc-"
    lab = tsv(f"derivatives/manual_ica/{stem}icaclassification.tsv")
    ts = tsv(f"derivatives/ica_components/{stem}ica.tsv")
    assert list(ts.columns) == list(lab.Component) and len(ts) == NVOL
    return ts.loc[:, (lab.classification == "rejected").values].values, len(lab)


# ---------------------------------------------------------------- outside inputs (places, no measurements)
FSL_ATLASES = ("https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/"
               "fsl-data_atlases-2103.0-0.tar.bz2",
               "3ac89f5f67de84054e1e576c9ad5f7ef6f562cef7b2504a3fa992c079cf72f8c")
TEMPLATE = ("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_%s"
            ".nii.gz?versionId=%s")
TEMPLATE_V = {"T1w": "NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS",
              "desc-brain_mask": "NrTjeufazpyuZm_OD1NIUQeWkaVWM4hr"}
THOMAS = ("https://raw.githubusercontent.com/netstim/leaddbs/8f6c40057a9c5094ef5ef2a9333c4eda7d7e2e69/"
          "ext_libs/dsi_studio/atlas/human/THOMAS.nii.gz")


def template(which):
    im = nifti(_http(TEMPLATE % (which, TEMPLATE_V[which])).content)
    im = nib.as_closest_canonical(im)
    return np.asarray(im.dataobj, dtype=np.float32), im.affine


def atlases():
    """Region masks on the 1 mm MNI152 grid (182 x 218 x 182, x increasing to the right)."""
    b = _http(FSL_ATLASES[0]).content
    assert hashlib.sha256(b).hexdigest() == FSL_ATLASES[1]
    want = {"cort": "HarvardOxford/HarvardOxford-cort-prob-1mm.nii.gz",
            "sub": "HarvardOxford/HarvardOxford-sub-prob-1mm.nii.gz",
            "jul": "Juelich/Juelich-prob-1mm.nii.gz",
            "cblprob": "Cerebellum/Cerebellum-MNIfnirt-prob-1mm.nii.gz",
            "cblmax": "Cerebellum/Cerebellum-MNIfnirt-maxprob-thr0-1mm.nii.gz"}
    R = {}
    with tarfile.open(fileobj=io.BytesIO(bz2.decompress(b))) as tf:
        def get(k, idx=None):
            im = nib.as_closest_canonical(nifti(tf.extractfile("data/atlases/" + want[k]).read()))
            d = im.dataobj
            return (np.asarray(d) if idx is None else {i: np.asarray(d[..., i]) for i in idx}), im.affine
        cort, aff = get("cort", (1, 6, 16))
        sub, _ = get("sub", (3, 5, 7, 14, 16))
        jul, _ = get("jul", range(58, 66))
        cp, _ = get("cblprob", range(0, 28))
        cm, _ = get("cblmax")
    pre, post = cort[6], cort[16]
    R["S1"] = (post >= 25) & (post >= pre)          # a voxel in both gyri counts for the likelier one
    R["M1"] = (pre >= 25) & (pre > post)
    R["S1all"], R["M1all"] = post >= 25, pre >= 25
    R["insula"] = cort[1] >= 50
    R["S2"] = np.any([jul[i] >= 50 for i in jul], 0)              # each OP area at 50%
    R["S2sum"] = np.sum([jul[i].astype(int) for i in jul], 0) >= 50   # the four areas together at 50%
    R["putamen"] = (sub[5] >= 50) | (sub[16] >= 50)
    R["HOthal"] = (sub[3] >= 50) | (sub[14] >= 50)
    R["brainstem50"] = sub[7] >= 50
    names = {"I-IV": (0, 1), "V": (2, 3), "VI": (4, 6), "VIIIa": (16, 18), "VIIIb": (19, 21)}
    for n, (l, r) in names.items():
        R["cbl_a_" + n] = (cm == l + 1) | (cm == r + 1)
        R["cbl_b_" + n] = (cp[l] >= 50) | (cp[r] >= 50)
    shape = post.shape
    th = nib.as_closest_canonical(nifti(_http(THOMAS).content))
    grid = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), 0).reshape(3, -1)
    ijk = apply_affine(np.linalg.inv(th.affine) @ aff, grid.T).T
    lab = ndimage.map_coordinates(np.asarray(th.dataobj).astype(np.float32), ijk, order=0).reshape(shape)
    lab = lab.astype(int)
    R["thal"] = lab > 0
    R["VPL"] = np.isin(lab, (9, 10))
    R["pulvinar"] = np.isin(lab, (11, 12))
    X = apply_affine(aff, np.c_[np.arange(shape[0]), np.zeros((shape[0], 2))])[:, 0]
    R["_left"] = np.broadcast_to((X < 0)[:, None, None], shape)
    R["_right"] = np.broadcast_to((X > 0)[:, None, None], shape)
    im = nib.as_closest_canonical(image(
        "derivatives/medulla_mask/space-MNI152NLin6ASym_desc-lowermedulla_mask.gz"))
    assert np.allclose(im.affine, aff)
    R["medulla"] = np.asarray(im.dataobj) > 0
    return R, aff


# ---------------------------------------------------------------- task, motion, design
def hrf(dt=0.1, kind="spm"):
    """Canonical double gamma. SPM: gamma(6, 1) - gamma(16, 1) / 6 over 32 s. FSL: gamma with mean lag 6 s and
    sd 2.449 s minus a gamma with mean 16 s and sd 4 s, divided by 6."""
    t = np.arange(0, 32 + dt / 2, dt)
    if kind == "spm":
        h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    else:
        a = lambda m, s: stats.gamma.pdf(t, (m / s) ** 2, scale=s ** 2 / m)
        h = a(6, 2.449) - a(16, 4) / 6
    return h / h.sum()


def task(events, kind="spm", dt=0.1, n=NVOL):
    """Task regressor of one run, sampled at the start of each kept volume (the 10 removed volumes are 22 s)."""
    T = np.arange(0, (NDROP + n) * TR + 40, dt)
    box = np.zeros(len(T))
    for o, d in zip(events.onset, events.duration):
        box[(T >= o - 1e-6) & (T < o + d - 1e-6)] = 1
    y = np.convolve(box, hrf(dt, kind))[:len(T)]
    return np.interp((np.arange(n) + NDROP) * TR, T, y)


def design(tasks, motions, rejected):
    """Design of x.GLM_REML_ICA.sh; the task is column 0."""
    n = [len(t) for t in tasks]
    N, s = sum(n), np.cumsum([0] + n)
    cols = [np.concatenate(tasks) - np.mean(np.concatenate(tasks))]
    for k in range(6):
        cols.append(np.concatenate([m[:, k] - m[:, k].mean() for m in motions]))
    for r in range(len(n)):
        x = np.linspace(-1, 1, n[r])
        for p in range(5):
            c = np.zeros(N); c[s[r]:s[r + 1]] = np.polynomial.legendre.Legendre.basis(p)(x); cols.append(c)
        for j in range(rejected[r].shape[1] if rejected is not None else 0):
            c = np.zeros(N); c[s[r]:s[r + 1]] = rejected[r][:, j]; cols.append(c)
    X = np.array(cols).T
    return X


def _rigid(p):
    """Rotations (rad) about x, y, z and translations (mm) -> 4 x 4."""
    cx, sx, cy, sy, cz, sz = np.cos(p[0]), np.sin(p[0]), np.cos(p[1]), np.sin(p[1]), np.cos(p[2]), np.sin(p[2])
    M = np.eye(4)
    M[:3, :3] = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array(
        [[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    M[:3, 3] = p[3:]
    return M


@nb.njit(fastmath=True, cache=True)
def _cubic(vol, z, y, x, out):
    """Cubic (Lagrange) interpolation at points, the default final interpolation of 3dAllineate."""
    nz, ny, nx = vol.shape
    for i in range(len(z)):
        iz, iy, ix = int(np.floor(z[i])), int(np.floor(y[i])), int(np.floor(x[i]))
        fz, fy, fx = z[i] - iz, y[i] - iy, x[i] - ix
        wz = (-fz * (fz - 1) * (fz - 2) / 6, (fz + 1) * (fz - 1) * (fz - 2) / 2,
              -(fz + 1) * fz * (fz - 2) / 2, (fz + 1) * fz * (fz - 1) / 6)
        wy = (-fy * (fy - 1) * (fy - 2) / 6, (fy + 1) * (fy - 1) * (fy - 2) / 2,
              -(fy + 1) * fy * (fy - 2) / 2, (fy + 1) * fy * (fy - 1) / 6)
        wx = (-fx * (fx - 1) * (fx - 2) / 6, (fx + 1) * (fx - 1) * (fx - 2) / 2,
              -(fx + 1) * fx * (fx - 2) / 2, (fx + 1) * fx * (fx - 1) / 6)
        s = 0.0
        for a in range(4):
            jz = min(max(iz + a - 1, 0), nz - 1)
            for b in range(4):
                jy = min(max(iy + b - 1, 0), ny - 1)
                w = wz[a] * wy[b]
                for c in range(4):
                    jx = min(max(ix + c - 1, 0), nx - 1)
                    s += w * wx[c] * vol[jz, jy, jx]
        out[i] = s
    return out


def realign(ts, ref, aff, iters=6, step=2):
    """Rigid parameters (t x 6) that map reference to volume coordinates in scanner mm about the center of the reference.

    Gauss-Newton on the intensity difference, with the gradient of the reference and its smoothed
    intensity as weight (3dvolreg's scheme). `ts` is (t, z, y, x), `ref` (z, y, x)."""
    w = ndimage.gaussian_filter(ref, 1.5)
    sel = np.zeros(ref.shape, bool)
    sel[2:-2, 4:-4:step, 4:-4:step] = True
    sel &= w > 0.25 * np.percentile(w, 98)
    idx = np.argwhere(sel)                                   # z, y, x
    xyz = apply_affine(aff, idx[:, ::-1].astype(float))
    c = xyz.mean(0)
    r = xyz - c
    g = np.stack(np.gradient(ref), -1)[sel][:, ::-1]           # d/di, d/dj, d/dk
    g = g @ np.linalg.inv(aff[:3, :3])                         # per mm
    J = np.c_[g[:, 2] * r[:, 1] - g[:, 1] * r[:, 2], g[:, 0] * r[:, 2] - g[:, 2] * r[:, 0],
              g[:, 1] * r[:, 0] - g[:, 0] * r[:, 1], g]
    b = ref[sel]
    W = w[sel]
    A = np.c_[J, b]                                          # the last column takes the overall intensity scale
    pinv = np.linalg.solve(A.T @ (W[:, None] * A), (A * W[:, None]).T)
    inv = np.linalg.inv(aff)
    M, out, buf = np.eye(4), np.zeros((len(ts), 6)), np.zeros(len(idx))
    for t in range(len(ts)):
        for _ in range(iters):
            ijk = apply_affine(inv, apply_affine(M, r) + c)
            _cubic(ts[t], ijk[:, 2], ijk[:, 1], ijk[:, 0], buf)
            d = pinv @ (buf - b)
            M = M @ np.linalg.inv(_rigid(d[:6]))
            if np.abs(d[:3]).max() < 2e-5 and np.abs(d[3:6]).max() < 2e-3:
                break
        R = M[:3, :3]
        out[t] = [np.arctan2(-R[1, 2], R[2, 2]), np.arcsin(np.clip(R[0, 2], -1, 1)),
                  np.arctan2(-R[0, 1], R[0, 0]), *M[:3, 3]]
    return out, c


def resample_series(ts, aff, params, c, shift=None):
    """Apply realignment (cubic), then the distortion correction (linear along y), to every volume."""
    nz, ny, nx = ts.shape[1:]
    K, J, I = np.meshgrid(np.arange(nz), np.arange(ny), np.arange(nx), indexing="ij")
    ijk = np.stack([I.ravel(), J.ravel(), K.ravel()], 0).astype(float)
    inv = np.linalg.inv(aff)
    C, D = np.eye(4), np.eye(4)
    C[:3, 3], D[:3, 3] = c, -c
    out = np.empty_like(ts)
    buf = np.zeros(ijk.shape[1])
    for t in range(len(ts)):
        M = inv @ C @ _rigid(params[t]) @ D @ aff
        q = M[:3, :3] @ ijk + M[:3, 3:4]
        out[t] = _cubic(ts[t], q[2], q[1], q[0], buf).reshape(nz, ny, nx)
    return out if shift is None else unwarp(out, shift)


def unwarp(ts, shift):
    """Sample each column at y + shift (voxels), linearly."""
    ny = shift.shape[1]
    y = np.clip(np.arange(ny)[None, :, None] + shift, 0, ny - 1.001)
    y0 = np.floor(y).astype(int)
    f = (y - y0).astype(np.float32)
    ts = ts if ts.ndim == 4 else ts[None]
    o = np.empty_like(ts)
    for t in range(len(ts)):
        o[t] = np.take_along_axis(ts[t], y0, 1) * (1 - f) + np.take_along_axis(ts[t], y0 + 1, 1) * f
    return o


def shift_map(sub, run, aff, shape, esp, sign=1):
    """Voxel shift along the phase-encoding axis from the field map (phase difference over 2.46 ms),
    on the functional grid (x, y, z shape); returned as (z, y, x)."""
    from skimage.restoration import unwrap_phase
    ph, fa = volume(f"{sub}/fmap/{sub}_run-{run}_phasediff.nii.gz")
    mag, _ = volume(f"{sub}/fmap/{sub}_run-{run}_magnitude1.nii.gz")
    m = ndimage.gaussian_filter(mag, 1)
    brain = ndimage.binary_opening(m > 0.35 * np.percentile(m, 95), iterations=1)
    lab, n = ndimage.label(brain)
    brain = lab == 1 + np.argmax(np.bincount(lab.ravel())[1:])
    rad = ph / 4096 * np.pi
    un = unwrap_phase(np.ma.array(rad, mask=~brain), rng=0).filled(0)
    un -= 2 * np.pi * np.round(np.median(un[brain]) / (2 * np.pi))
    hz = un / (2 * np.pi * 0.00246)
    hz -= np.median(hz[brain])
    i = ndimage.distance_transform_edt(~brain, return_distances=False, return_indices=True)
    hz = ndimage.gaussian_filter(hz[tuple(i)], 0.7)           # extended past the brain edge, lightly smoothed
    g = np.stack(np.meshgrid(*[np.arange(s) for s in shape], indexing="ij"), 0).reshape(3, -1)
    q = apply_affine(np.linalg.inv(fa) @ aff, g.T).T
    s = ndimage.map_coordinates(hz, q, order=1, mode="nearest").reshape(shape) * esp * shape[1] * sign
    return s.transpose(2, 1, 0).astype(np.float32)


# ---------------------------------------------------------------- 3dREMLfit
@nb.njit(fastmath=True, cache=True)
def _whiten(Y, a, b, starts, out):
    """Exact ARMA(1,1) prewhitening by the innovations recursion, each run on its own; returns log det."""
    n, V = Y.shape
    g0 = (1 + 2 * a * b + b * b) / (1 - a * a)
    ld = 0.0
    prev = np.zeros(V, Y.dtype)                                # innovation at t - 1
    for s in range(len(starts) - 1):
        r = g0
        th = 0.0
        for t in range(starts[s], starts[s + 1]):
            if t == starts[s]:
                r = g0
                k = 1 / np.sqrt(r / g0)
                for v in range(V):
                    prev[v] = Y[t, v]; out[t, v] = prev[v] * k
            else:
                th = b / r
                rn = 1 + b * b - th * th * r
                k = 1 / np.sqrt(rn / g0)
                for v in range(V):
                    e = Y[t, v] - a * Y[t - 1, v] - th * prev[v]
                    prev[v] = e; out[t, v] = e * k
                r = rn
            ld += np.log(r / g0)
    return ld


class _Point:
    def __init__(self, X, a, b, starts):
        self.a, self.b = a, b
        W = np.empty_like(X)
        ld = _whiten(X, a, b, starts, W)
        self.Q, R = np.linalg.qr(W)
        self.Ri = np.linalg.inv(R)
        self.const = ld + 2 * np.log(np.abs(np.diag(R))).sum()


def gls(Y, X, starts=(0, NVOL), chunk=4096, want=("t",)):
    """ARMA(1,1) REML fit per voxel. Y is (time, voxels) float32. Returns the task (column 0) beta and t,
    the residuals (`resid`, in place of Y's shape) if wanted, and the chosen (a, b)."""
    n, V = Y.shape
    p = X.shape[1]
    st = np.array(starts)
    grid = {}
    ok = lambda a, b: (b + a) * (1 + a * b) >= -1e-9
    def pt(i, j):                                             # a = i / 10, b = j / 10
        if (i, j) not in grid:
            grid[i, j] = _Point(X, i / 10, j / 10, st)
        return grid[i, j]
    coarse = [(i, j) for i in range(0, 9, 2) for j in range(-8, 9, 2) if ok(i / 10, j / 10)]
    beta, tv = np.zeros(V, np.float32), np.zeros(V, np.float32)
    ab = np.zeros((V, 2), np.int8)
    res = np.empty_like(Y) if "resid" in want else None
    for s in range(0, V, chunk):
        y = Y[:, s:s + chunk]
        m = y.shape[1]
        best = np.full(m, np.inf); arg = np.zeros((m, 2), int)
        buf = np.empty_like(y)
        def evaluate(i, j, idx):
            P = pt(i, j)
            yy = y if idx is None else np.ascontiguousarray(y[:, idx])
            w = buf if idx is None else np.empty_like(yy)
            _whiten(yy, P.a, P.b, st, w)
            q = P.Q.T.astype(np.float32) @ w
            ss = np.einsum("ij,ij->j", w, w, dtype=np.float64) - np.einsum("ij,ij->j", q, q, dtype=np.float64)
            L = (n - p) * np.log(np.maximum(ss, 1e-30)) + P.const
            k = np.arange(m) if idx is None else idx
            b = L < best[k] - 1e-9
            best[k[b]] = L[b]; arg[k[b]] = (i, j)
        for i, j in coarse:
            evaluate(i, j, None)
        c0 = arg.copy()
        todo = {}
        for (i, j) in np.unique(c0, axis=0):
            v = np.flatnonzero((c0 == (i, j)).all(1))
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    a, b = i + di, j + dj
                    if (di or dj) and 0 <= a <= 8 and -8 <= b <= 8 and ok(a / 10, b / 10):
                        todo.setdefault((a, b), []).append(v)
        for (a, b), v in todo.items():
            evaluate(a, b, np.concatenate(v))
        for (i, j) in np.unique(arg, axis=0):
            v = np.flatnonzero((arg == (i, j)).all(1))
            P = pt(i, j)
            yy = np.ascontiguousarray(y[:, v]).astype(np.float64)
            w = np.empty_like(yy)
            _whiten(yy, P.a, P.b, st, w)
            B = P.Ri @ (P.Q.T @ w)
            r = yy - X @ B
            s2 = ((w ** 2).sum(0) - ((P.Q.T @ w) ** 2).sum(0)) / (n - p)
            beta[s + v] = B[0]
            tv[s + v] = B[0] / np.sqrt(np.maximum(s2, 1e-30) * (P.Ri[0] ** 2).sum())
            if res is not None:
                res[:, s + v] = r
        ab[s:s + chunk] = arg
    return dict(beta=beta, t=tv, resid=res, ab=ab, dof=n - p)


# ---------------------------------------------------------------- registration
def _ants(vol, aff):
    import ants
    return ants.from_nibabel_nifti(nib.Nifti1Image(np.asarray(vol, np.float32), aff)) if hasattr(
        ants, "from_nibabel_nifti") else ants.from_nibabel(nib.Nifti1Image(np.asarray(vol, np.float32), aff))


LPS = np.diag([-1, -1, 1, 1.0])


def itk_affine(M, path):
    """Write a RAS matrix that maps fixed to moving points as an ITK affine (LPS)."""
    A = LPS @ M @ LPS
    with open(path, "w") as f:
        f.write("#Insight Transform File V1.0\n#Transform 0\nTransform: AffineTransform_double_3_3\n")
        f.write("Parameters: " + " ".join(repr(float(v)) for v in [*A[:3, :3].ravel(), *A[:3, 3]]) +
                "\nFixedParameters: 0 0 0\n")
    return path


def read_itk(path):
    """ITK linear transform (.mat) -> RAS matrix mapping fixed to moving points."""
    import ants
    tx = ants.read_transform(path)
    p, c = np.asarray(tx.parameters), np.asarray(tx.fixed_parameters)
    A = np.eye(4)
    if len(p) == 12:
        A[:3, :3] = p[:9].reshape(3, 3); t = p[9:]
    else:
        raise ValueError(len(p))
    A[:3, 3] = t + c - A[:3, :3] @ c
    return LPS @ A @ LPS


def anat_to_mni(t1, aff, tpl, tpl_aff, tpl_mask, tmp):
    """Bias correction, affine and SyN registration of the T1 to the MNI152 template (both with skull,
    the metric inside the dilated template brain), down to 2 mm."""
    import ants
    im = nib.as_closest_canonical(nib.Nifti1Image(t1, aff))
    t1, aff = np.asarray(im.dataobj, np.float32), im.affine
    mov = ants.n4_bias_field_correction(_ants(t1, aff), shrink_factor=4,
                                        convergence={"iters": [50, 50, 30], "tol": 1e-6})
    fix, msk = _ants(tpl, tpl_aff), _ants(ndimage.binary_dilation(tpl_mask > 0, iterations=6), tpl_aff)
    a = ants.registration(fix, mov, "Affine", outprefix=tmp + "aff", aff_random_sampling_rate=0.3)
    s = ants.registration(fix, mov, "SyNOnly", initial_transform=a["fwdtransforms"][0], mask=msk,
                          outprefix=tmp + "syn", syn_metric="CC", syn_sampling=3,
                          reg_iterations=(60, 50, 0), grad_step=0.15)
    return dict(n4=mov.numpy(), aff=aff, fwd=s["fwdtransforms"], inv=s["invtransforms"], mov=mov, fix=fix)


def to_mni(vol, aff, A, func2t1, fix, tmp, interp="linear"):
    """Move a functional-space map to the 1 mm template through the concatenated transforms."""
    import ants
    f = itk_affine(np.linalg.inv(func2t1), tmp + "f2t.txt")
    return ants.apply_transforms(fix, _ants(vol, aff), A["fwd"] + [f], interpolator=interp).numpy()


def from_mni(vol, tpl_aff, A, func2t1, ref, ref_aff, tmp, interp="linear"):
    import ants
    f = itk_affine(func2t1, tmp + "t2f.txt")
    return ants.apply_transforms(_ants(ref, ref_aff), _ants(vol, tpl_aff), [f] + A["inv"],
                                 whichtoinvert=[False, True, False], interpolator=interp).numpy()


def wm_points(n4, aff, brain, n=40000):
    """White matter boundary of the T1: points, and unit normals that point out of the white matter."""
    from skimage.filters import threshold_multiotsu
    v = n4[brain]
    lo, hi = np.percentile(v, [1, 99.5])
    th = threshold_multiotsu(np.clip(v, lo, hi), 3)[1]
    wm = ndimage.binary_opening((n4 > th) & ndimage.binary_erosion(brain, iterations=3))
    lab, _ = ndimage.label(wm)
    wm = lab == 1 + np.argmax(np.bincount(lab.ravel())[1:])
    wm = ndimage.binary_fill_holes(wm)
    sm = ndimage.gaussian_filter(wm.astype(np.float32), 1)
    edge = wm & ~ndimage.binary_erosion(wm)
    idx = np.argwhere(edge)
    idx = idx[::max(1, len(idx) // n)]
    g = -np.stack([ndimage.map_coordinates(d, idx.T, order=1) for d in np.gradient(sm)], 1)
    g = g @ np.linalg.inv(aff[:3, :3])
    l = np.linalg.norm(g, axis=1)
    k = l > 0.05
    return apply_affine(aff, idx[k]), g[k] / l[k][:, None], wm


def bbr(epi, eaff, pts, nrm, init, d=2.0):
    """Boundary-based registration: returns the RAS matrix functional -> T1 and the cost before and after."""
    inv = np.linalg.inv(eaff)
    c = pts.mean(0)
    e = epi.astype(np.float32)
    lim = np.array(epi.shape) - 1
    def cost(p, step=1):
        P = _rigid(np.r_[np.radians(p[:3]), p[3:]])
        T = np.linalg.inv(init)
        q = lambda x: apply_affine(inv @ T, apply_affine(P, x - c) + c)
        w, g = q(pts[::step] - 0.5 * d * nrm[::step] * 1.5), q(pts[::step] + 0.5 * d * nrm[::step] * 1.5)
        ok = ((w > 0) & (w < lim) & (g > 0) & (g < lim)).all(1)
        W = ndimage.map_coordinates(e, w[ok].T, order=1); G = ndimage.map_coordinates(e, g[ok].T, order=1)
        k = (W > 0) & (G > 0)
        Q = 200 * (G[k] - W[k]) / (G[k] + W[k])
        return float(np.mean(1 + np.tanh(-0.5 * Q / 10 * 1.0)))
    p = np.zeros(6)
    c0 = cost(p)
    best = (cost(p, 8), p)
    for rx in (-3, 0, 3):
        for ty in (-3, 0, 3):
            for tz in (-3, 0, 3):
                q = np.array([rx, 0, 0, 0, ty, tz], float)
                v = cost(q, 8)
                if v < best[0]:
                    best = (v, q)
    r = optimize.minimize(cost, best[1], args=(4,), method="Powell", options=dict(xtol=1e-2, ftol=1e-5, maxiter=20))
    r = optimize.minimize(cost, r.x, args=(1,), method="Powell", options=dict(xtol=5e-3, ftol=1e-6, maxiter=10))
    P = _rigid(np.r_[np.radians(r.x[:3]), r.x[3:]])
    C, D = np.eye(4), np.eye(4)
    C[:3, 3], D[:3, 3] = c, -c
    t2f = np.linalg.inv(init) @ C @ P @ D                     # T1 -> functional
    return np.linalg.inv(t2f), c0, float(r.fun), r.x
E
date -u
```

```
Sat Jan  2 02:28:25 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ln -sf entries/reddy-2024/sensory.py sensory.py; cat > t1.py <<'E'
import sensory as S, numpy as np, time, tempfile, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy import ndimage
def T(l,t=[time.time()]): n=time.time(); print(f"{n-t[0]:.1f}s",l,flush=True); t[0]=n
sub="sub-06"; cc=lambda a,b,m: np.corrcoef(a[m],b[m])[0,1]
oc={};sb={};af={}
for r in (1,2):
    y,a=S.series(S.oc_path(sub,"RH",r)); oc[r]=y; af[r]=a; sb[r]=S.volume(S.func_path(sub,"RH",r,2,"sbref"))[0].transpose(2,1,0)
    T(f"oc{r}")
m1,m2=oc[1].mean(0),oc[2].mean(0); mk=(m1>0)&(m2>0)
print("mask",(m1>0).sum(),(m2>0).sum()); print("oc1-oc2",cc(m1,m2,mk),"oc1-sb1",cc(m1,sb[1],mk),"oc2-sb2",cc(m2,sb[2],mk),"oc2-sb1",cc(m2,sb[1],mk),"oc1-sb2",cc(m1,sb[2],mk))
e1,a=S.series(S.func_path(sub,"RH",1,1),S.NDROP);T("echo1")
ref=S.volume(S.func_path(sub,"RH",1,1,"sbref"))[0].transpose(2,1,0)
p,c=S.realign(e1,ref,a);T("realign"); print(np.ptp(p[:,:3],0)*57.3,np.ptp(p[:,3:],0))
e2,a=S.series(S.func_path(sub,"RH",1,2),S.NDROP);T("echo2")
sh=S.shift_map(sub,1,a,(104,104,44),0.000324998);T("shift");print(np.percentile(sh[m1>0],[0,1,5,50,95,99,100]))
raw=S.resample_series(e2,a,p,c);T("resample")
mr=raw.mean(0);mk=m1>0
for s in (-1,0,1): 
    u=S.unwarp(mr,s*sh)[0]; print(s,"echo2 mean vs OC",cc(u,m1,mk), "tsd corr")
# volumewise temporal check: first difference corr of OC and echo2
for s in (-1,0,1):
    u=S.unwarp(raw,s*sh); d=lambda x:(x-x.mean(0))[:,mk]; A,B=d(u),d(oc[1]); print(s,"median temporal corr",np.median((A*B).sum(0)/np.sqrt((A**2).sum(0)*(B**2).sum(0)+1e-9)))
T("check")
np.savez("t1.npz",m1=m1,m2=m2,a1=af[1],a2=af[2],sh=sh,mr=mr,p=p,c=c)
mk=(m1>0); Y=oc[1][:,mk]; Y=Y/Y.mean(0)*100
ev=S.tsv("task-righthand_events.tsv"); rej,_=S.components(sub,"RH",1)
X=S.design([S.task(ev)],[p],[rej]);print(X.shape,np.linalg.cond(X/np.linalg.norm(X,axis=0)))
S.gls(Y[:,:500],X);T("compile");g=S.gls(Y,X,want=("t","resid"));T("gls1 "+str(Y.shape)); print(np.percentile(g["t"],[1,50,99,99.9]),g["ab"].mean(0))
import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
tm=np.zeros(mk.shape);tm[mk]=g["t"]; f,ax=plt.subplots(2,8,figsize=(20,5))
for i,z in enumerate(range(4,44,5)): ax[0,i].imshow(m1[z],origin="lower",cmap="gray");ax[1,i].imshow(tm[z],origin="lower",cmap="RdBu_r",vmin=-8,vmax=8);ax[0,i].set_title(z)
plt.savefig("t1.png")
E
v/bin/python t1.py; date -u
```

```
2.4s oc1
2.0s oc2
mask 128616 128375
oc1-oc2 0.3458690401443825 oc1-sb1 0.7039684504531474 oc2-sb2 0.658163657368717 oc2-sb1 0.2624568699273275 oc1-sb2 0.35200151684355835
1.9s echo1
2.8s realign
[0.47306887 0.47566972 0.26552394] [0.28282969 0.16639866 0.49208232]
2.0s echo2
0.2s shift
[-4.34693909 -2.49590863 -1.43526912  0.09194767  1.01842862  2.22494265
  6.6083746 ]
5.0s resample
-1 echo2 mean vs OC 0.6759686491006525 tsd corr
0 echo2 mean vs OC 0.7156959703775986 tsd corr
1 echo2 mean vs OC 0.7160688447637665 tsd corr
-1 median temporal corr 0.6752163
0 median temporal corr 0.70317584
1 median temporal corr 0.7761668
5.1s check
(225, 33) 75.36515550351257
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; pwd; cat > t2.py <<'E'
import sensory as S, numpy as np, time, tempfile,sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, nibabel as nib
from scipy import ndimage
def T(l,t=[time.time()]): n=time.time(); print(f"{n-t[0]:.1f}s",l,flush=True); t[0]=n
sub="sub-06"; d=np.load("t1.npz"); import os; os.makedirs("tmp6",exist_ok=True); tmp="tmp6/"
tpl,ta=S.template("T1w");tm,_=S.template("desc-brain_mask");T("tpl")
t1,a1=S.volume(f"{sub}/anat/{sub}_T1w.nii.gz")
A=S.anat_to_mni(t1,a1,tpl,ta,tm,tmp);T("anat")
import ants
w=ants.apply_transforms(A["fix"],A["mov"],A["fwd"]).numpy()
b=ants.apply_transforms(A["mov"],S._ants(tm,ta),A["inv"],whichtoinvert=[True,False],interpolator="nearestNeighbor").numpy()>0
T("apply"); print("corr T1-template in brain",np.corrcoef(w[tm>0],tpl[tm>0])[0,1],b.sum())
pts,nrm,wm=S.wm_points(A["n4"],A["aff"],b);T("wm");print(len(pts),wm.sum())
m1=d["m1"].transpose(2,1,0)
t0=time.time();r=ants.registration(ants.mask_image(A["mov"],ants.from_nibabel_nifti(nib.Nifti1Image(b.astype(np.float32),A["aff"]))) if False else S._ants(A["n4"]*b,A["aff"]),S._ants(m1,d["a1"]),"Rigid",outprefix=tmp+"r1",aff_metric="mattes");print(r["fwdtransforms"])
init=np.linalg.inv(S.read_itk(r["fwdtransforms"][0]));T("rigid init")
M,c0,c1,x=S.bbr(m1,d["a1"],pts,nrm,init);T("bbr");print(c0,c1,x)
M2,c0h,c1h,x2=S.bbr(m1,d["a1"],pts,nrm,np.eye(4));T("bbr from header");print(c0h,c1h,x2, np.abs(S.apply_affine(M,pts)-S.apply_affine(M2,pts)).max())
e=S.to_mni(m1,d["a1"],A,M,A["fix"],tmp);T("tomni")
f,ax=plt.subplots(3,6,figsize=(20,11))
for i,z in enumerate((10,20,35,60,90,130)):
    ax[0,i].imshow(tpl[:,:,z].T,origin="lower",cmap="gray");ax[1,i].imshow(w[:,:,z].T,origin="lower",cmap="gray");ax[2,i].imshow(e[:,:,z].T,origin="lower",cmap="gray")
    for k in range(3): ax[k,i].contour(ndimage.gaussian_filter(tpl,1)[:,:,z].T,levels=[5200],colors="r",linewidths=.6)
plt.tight_layout();plt.savefig("t2.png")
f,ax=plt.subplots(1,3,figsize=(20,9))
for k,v in enumerate((tpl,w,e)): ax[k].imshow(v[91].T,origin="lower",cmap="gray");ax[k].contour(ndimage.gaussian_filter(tpl,1)[91].T,levels=[5200],colors="r",linewidths=.6)
plt.savefig("t2b.png")
E
v/bin/python t2.py
```

```
/tmp/claude-1001/w
0.3s tpl
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
615.2s anat
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
2.5s apply
corr T1-template in brain 0.7489533928167338 1436363
1.5s wm
47775 529575
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
['tmp6/r10GenericAffine.mat']
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t3.py <<'E'
import sensory as S, numpy as np, time, sys, os, nibabel as nib
from scipy import ndimage
def T(l,t=[time.time()]): n=time.time(); print(sys.argv[1],f"{n-t[0]:.1f}s",l,flush=True); t[0]=n
import warnings,logging; logging.disable(50)
import ants
v=sys.argv[1]; tmp=f"tmp3{v}/"; os.makedirs(tmp,exist_ok=True)
tpl,ta=S.template("T1w");tm,_=S.template("desc-brain_mask")
t1,a1=S.volume("sub-06/anat/sub-06_T1w.nii.gz")
im=nib.as_closest_canonical(nib.Nifti1Image(t1,a1)); t1=np.asarray(im.dataobj,np.float32);a1=im.affine
mov0=S._ants(t1,a1);T("load")
mov=ants.n4_bias_field_correction(mov0,shrink_factor=4,convergence={"iters":[50,50,30],"tol":1e-6});T("n4")
fix=S._ants(tpl,ta);msk=S._ants(ndimage.binary_dilation(tm>0,iterations=6),ta)
f2=ants.resample_image(fix,(2,2,2),False,0);m2=ants.resample_image(mov,(2,2,2),False,0);k2=ants.resample_image(msk,(2,2,2),False,1);T("resample")
a=ants.registration(f2,m2,"Affine",outprefix=tmp+"a");T("affine2mm")
kw=dict(A=dict(syn_metric="CC",syn_sampling=2,reg_iterations=(60,40,15)),B=dict(syn_metric="mattes",syn_sampling=32,reg_iterations=(60,50,30)),C=dict(syn_metric="CC",syn_sampling=3,reg_iterations=(60,50,0)))[v]
s=ants.registration(f2,m2,"SyNOnly",initial_transform=a["fwdtransforms"][0],mask=k2,outprefix=tmp+"s",grad_step=0.15,**kw);T("syn "+str(kw))
w=ants.apply_transforms(fix,mov,s["fwdtransforms"]).numpy();T("apply");b=tm>0
print(v,"corr",np.corrcoef(w[b],tpl[b])[0,1],"brainstem box",np.corrcoef(w[70:112,75:110,0:60].ravel(),tpl[70:112,75:110,0:60].ravel())[0,1])
E
for v in A B C; do timeout 200 v/bin/python t3.py $v 2>&1 | grep -v Warn & done; wait; date -u
```

```
B 1.6s load
B 63.4s n4
B 1.9s resample
B 5.2s affine2mm
B 82.6s syn {'syn_metric': 'mattes', 'syn_sampling': 32, 'reg_iterations': (60, 50, 30)}
B 1.0s apply
B corr 0.779132037406636 brainstem box 0.8976784750137122
C 1.7s load
C 63.5s n4
C 1.9s resample
C 5.2s affine2mm
C 83.8s syn {'syn_metric': 'CC', 'syn_sampling': 3, 'reg_iterations': (60, 50, 0)}
C 0.8s apply
C corr 0.6906705381487918 brainstem box 0.912223996646603
A 1.5s load
A 41.0s n4
A 1.6s resample
A 3.6s affine2mm
A 113.8s syn {'syn_metric': 'CC', 'syn_sampling': 2, 'reg_iterations': (60, 40, 15)}
A 0.8s apply
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "nMaxzero\|nNonzero" 3dMEMA.R | head -20; sed -n 1149,1158p 3dMEMA.R; grep -n "nNonzero <-" -A8 3dMEMA.R | sed -n 1,60p; sed -n 2200,2212p 3dMEMA.R; grep -n "tolL\b" 3dMEMA.R | head; grep -n "lapMod" 3dMEMA.R | head -5
```

```
195:   lop$nNonzero <- 
939:      lop$nNonzero <- -1
940:      lop$nMaxzero <- -1
978:             n_nonzero = lop$nNonzero <- ops[[i]],
979:             max_zeros = lop$nMaxzero <- ops[[i]],
1149:   if (lop$nNonzero >= 0 && lop$nMaxzero >= 0) {
2021:                     mema, lapMod, KHtest, nNonzero, 
2027:   #tryCatch(sum(abs(Y)>tol) >= nNonzero, error = browser())
2028:   if(sum(abs(Y)>tol) >= nNonzero) {  # run only when there are more than 2 non-zeros in both Y and V
2322:   if(!is.null(lop$missing_dataFN)) nNonzero <- 1+lop$nGrp+lop$nCov else 
2323:      nNonzero <- lop$nNonzero
2352:               nNonzero=nNonzero, nCov=lop$nCov, nBrick=nBrick,
2360:               nNonzero=nNonzero, nCov=lop$nCov, nBrick=nBrick, 
2379:                  nNonzero=nNonzero, nCov=lop$nCov, nBrick=nBrick, 
2392:               KHtest=lop$KHtest, nNonzero=nNonzero, nCov=lop$nCov,
2400:               KHtest=lop$KHtest, nNonzero=nNonzero, nCov=lop$nCov, 
2420:                  KHtest=lop$KHtest, nNonzero=nNonzero, nCov=lop$nCov, 
   if (lop$nNonzero >= 0 && lop$nMaxzero >= 0) {
      warn.AFNI('Cannot set both of -n_nonzero and -max_zeros');
      return(NULL)
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for p in "fsl/randomise/-/raw/2203.2/randomise.cc" "fsl/randomise/-/raw/master/randomise.cc" "fsl/newimage/-/raw/master/newimagefns.h"  "fsl/fugue/-/raw/master/fugue.cc"; do f=$(basename $p); curl -sL -m 30 -o $f -w "%{http_code} %{size_download} $p\n" "https://git.fmrib.ox.ac.uk/$p"; done; grep -n "tfce" randomise.cc | head -50; grep -n -A55 "void tfce" newimagefns.h | head -120; grep -n -i "tfce\|connectivity" randomise.h 2>/dev/null | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "tolU *<-" 3dMEMA.R; sed -n 255,320p randomise.cc; sed -n 2468,2506p newimagefns.h; curl -sL "https://git.fmrib.ox.ac.uk/fsl/randomise/-/raw/master/ranopts.h" | grep -n -i "tfce" ; grep -n "unwarpdir\|dwell\|y-" fugue.cc | head -30; cat PreProc_BRAIN/x.PreProc_MEANTS-4D | tail -15
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/reddy-2024; python3 - <<'E'
s=open('sensory.py').read()
# faster anat
a=s.index("def anat_to_mni"); b=s.index("def to_mni")
s=s[:a]+'''def anat_to_mni(t1, aff, tpl, tpl_aff, tpl_mask, tmp):
    """Bias correction, affine and SyN registration of the T1 to the MNI152 template, both with skull and at
    2 mm, the SyN metric (local cross-correlation) inside the dilated template brain. Maps are moved
    to the 1 mm template."""
    import ants
    im = nib.as_closest_canonical(nib.Nifti1Image(t1, aff))
    t1, aff = np.asarray(im.dataobj, np.float32), im.affine
    raw = _ants(t1, aff)
    low = ants.resample_image(raw, (2, 2, 2), False, 0)
    cor = ants.n4_bias_field_correction(low, shrink_factor=2, convergence={"iters": [50, 50, 30], "tol": 1e-6})
    l, c = low.numpy(), cor.numpy()
    bias = np.where((l > 0) & (c > 0), l / np.where(c > 0, c, 1), 1).astype(np.float32)
    bias = ants.from_numpy(ndimage.gaussian_filter(bias, 2), origin=low.origin, spacing=low.spacing,
                           direction=low.direction)
    full = ants.resample_image_to_target(bias, raw, interp_type="linear").numpy()
    mov = raw.new_image_like(raw.numpy() / np.where(full > 0.05, full, 1))
    fix = _ants(tpl, tpl_aff)
    f2 = ants.resample_image(fix, (2, 2, 2), False, 0)
    k2 = ants.resample_image(_ants(ndimage.binary_dilation(tpl_mask > 0, iterations=6), tpl_aff), (2, 2, 2), False, 1)
    a = ants.registration(f2, cor, "Affine", outprefix=tmp + "aff", random_seed=1)
    s = ants.registration(f2, cor, "SyNOnly", initial_transform=a["fwdtransforms"][0], mask=k2,
                          outprefix=tmp + "syn", syn_metric="CC", syn_sampling=2, grad_step=0.15,
                          reg_iterations=(60, 40, 15), random_seed=1)
    return dict(n4=mov.numpy(), aff=aff, fwd=s["fwdtransforms"], inv=s["invtransforms"], mov=mov, fix=fix)


'''+s[b:]
# realign init + compiled resample
s=s.replace('def realign(ts, ref, aff, iters=6, step=2):','def realign(ts, ref, aff, iters=6, step=2, init=None):')
s=s.replace('''    M, out, buf = np.eye(4), np''','''    M, out, buf = np.eye(4) if init is None else init(c), np''')
# drop ITK reader
a=s.index("def read_itk"); b=s.index("def anat_to_mni"); s=s[:a]+s[b:]
s+='''

def grid_matrix_resample(ts, M, shape):
    """Cubic resampling of every volume through one voxel matrix (target voxel -> source voxel, x, y, z order)."""
    nz, ny, nx = shape
    K, J, I = np.meshgrid(np.arange(nz), np.arange(ny), np.arange(nx), indexing="ij")
    q = M[:3, :3] @ np.stack([I.ravel(), J.ravel(), K.ravel()], 0) + M[:3, 3:4]
    buf = np.zeros(q.shape[1])
    return np.stack([_cubic(v, q[2], q[1], q[0], buf).reshape(shape).astype(np.float32) for v in ts])


# ---------------------------------------------------------------- smoothness and cluster sizes
def _acf_model(r, a, b, c):
    return a * np.exp(-r ** 2 / (2 * b ** 2)) + (1 - a) * np.exp(-r / c)


def smoothness(vols, mask, vox, rmax=14):
    """3dFWHMx on a few volumes of residuals (t, 3 axes): the (a, b, c) of the ACF model and the classic
    Gaussian FWHM (geometric mean over axes), in mm. Volumes are scaled to unit variance per voxel first (-unif)."""
    m = mask.astype(np.float32)
    off = [(i, j, k) for i in range(0, int(rmax / vox[0]) + 1) for j in range(0, int(rmax / vox[1]) + 1)
           for k in range(0, int(rmax / vox[2]) + 1) if 0 < np.linalg.norm(np.multiply((i, j, k), vox)) <= rmax
           and (min(vox) > 1.2 or (i % 2 == j % 2 == k % 2 == 0) or i + j + k <= 2)]
    r, rho = [], []
    fw = []
    V = [(v - v[mask].mean()) * m for v in vols]
    v0 = np.mean([(v[mask] ** 2).mean() for v in V])
    for o in off:
        A = tuple(slice(0, n - d) for n, d in zip(mask.shape, o)); B = tuple(slice(d, None) for d in o)
        both = mask[A] & mask[B]
        r.append(np.linalg.norm(np.multiply(o, vox)))
        rho.append(np.mean([(v[A] * v[B])[both].mean() for v in V]) / v0)
        if sum(o) == 1:
            ax = int(np.argmax(o))
            d2 = np.mean([((v[B] - v[A])[both] ** 2).mean() for v in V]) / v0
            fw.append((ax, 2.35482 * vox[ax] * np.sqrt(-1 / (4 * np.log(max(1 - 0.5 * d2, 1e-3))))))
    r, rho = np.array(r), np.array(rho)
    p, _ = optimize.curve_fit(_acf_model, r, rho, p0=(0.7, 1.5, 4), bounds=([0, 0.3, 0.3], [1, 20, 40]))
    return p, float(np.exp(np.mean([np.log(f) for _, f in fw]))), (r, rho)


def clustsim(mask, kernels, tcrit_p, n, seed, pad=14):
    """Largest cluster of smooth noise in the mask, per kernel, iteration and neighbour rule (1, 2, 3), at a one-sided
    voxel threshold. A kernel is ("acf", a, b, c) or ("fwhm", f). One noise field serves all kernels (3dClustSim)."""
    rng = np.random.default_rng(seed)
    idx = np.argwhere(mask); lo, hi = idx.min(0), idx.max(0) + 1
    m = mask[tuple(slice(a, b) for a, b in zip(lo, hi))]
    shape = [sfft.next_fast_len(s + pad, real=True) for s in m.shape]
    ax = [np.minimum(np.arange(s), s - np.arange(s)) for s in shape]
    R = np.sqrt(sum(np.square(a).astype(float) for a in np.ix_(*ax)))
    filt = []
    for k in kernels:
        acf = _acf_model(R, *k[1:]) if k[0] == "acf" else np.exp(-R ** 2 / (4 * (k[1] / 2.35482) ** 2))
        filt.append(np.sqrt(np.maximum(sfft.rfftn(acf).real, 0)).astype(np.float32))
    zc = stats.norm.isf(tcrit_p)
    st = [ndimage.generate_binary_structure(3, j) for j in (1, 2, 3)]
    out = np.zeros((len(kernels), n, 3), int)
    sl = tuple(slice(0, s) for s in m.shape)
    for i in range(n):
        F = sfft.rfftn(rng.standard_normal(shape, dtype=np.float32))
        for k, f in enumerate(filt):
            x = sfft.irfftn(F * f, s=shape)[sl]
            b = (x > zc * x[m].std()) & m
            for j in range(3):
                lab, nl = ndimage.label(b, st[j])
                out[k, i, j] = np.bincount(lab.ravel())[1:].max() if nl else 0
    return out


def extent(maxsizes, alpha=0.05):
    """Smallest cluster size whose chance of being reached by the largest noise cluster is below alpha."""
    s = np.sort(maxsizes)
    return int(s[int(np.ceil(len(s) * (1 - alpha))) - 1] + 1)


def clusters(tmap, mask, tcrit, size, nn):
    """Labels of the clusters of t > tcrit with at least `size` voxels (1 mm), 0 elsewhere."""
    lab, n = ndimage.label((tmap > tcrit) & mask, ndimage.generate_binary_structure(3, nn))
    c = np.bincount(lab.ravel())
    keep = c >= size
    keep[0] = False
    new = np.zeros(len(c), int); new[keep] = np.arange(1, keep.sum() + 1)
    return new[lab]


# ---------------------------------------------------------------- group tests
@nb.njit(cache=True)
def _mema1(y, v):
    n = len(y)
    def finish(tau2):
        w = 1 / (v + tau2); s = w.sum(); b = (w * y).sum() / s
        q = (w * (y - b) ** 2).sum()
        se = math.sqrt(max(q / (n - 1), 0) / s)
        return b, (b / se if se > 1e-8 else 0.0), w, s
    w = 1 / v; s = w.sum(); b0 = (w * y).sum() / s
    QE = (w * (y - b0) ** 2).sum()
    tau2 = max(0.0, (QE - (n - 1)) / (s - (w * w).sum() / s))
    b, t, w, s = finish(tau2)
    rz = np.abs(w * (y - b)) / np.sqrt(np.maximum(w - w * w / s, 1e-300))
    out = (b, t)
    if not (abs(t) > 1.3 or (rz > 1.3).any()):
        return out
    vy = ((y - y.mean()) ** 2).sum() / (n - 1)
    nu = math.sqrt(max(0.0, vy - v.mean())) / math.sqrt(2)
    if nu < 1e-10:
        nu = math.sqrt(max(0.0, vy - v.mean() / 3))
    w = 1 / (v + 2 * nu * nu); b = (w * y).sum() / w.sum()
    conv = nu > 1e-10
    it = 0
    while conv:
        it += 1
        if it > 200:
            conv = False; break
        h11 = h12 = h22 = g1 = g2 = 0.0
        for i in range(n):
            sd = math.sqrt(v[i]); e = y[i] - b
            E = math.exp(min(max(e / nu, -700), 700))
            t1, t2 = sd / nu, e / sd
            P1 = 0.5 * math.erfc((t1 + t2) / math.sqrt(2)); P2 = 0.5 * math.erfc((t1 - t2) / math.sqrt(2))
            d1 = math.exp(-0.5 * (t1 + t2) ** 2) / math.sqrt(2 * math.pi)
            d2 = math.exp(-0.5 * (t2 - t1) ** 2) / math.sqrt(2 * math.pi)
            G = P1 * E + P2 / E
            if not (G > 0):
                conv = False; break
            lb = (d1 * E / sd - E * P1 / nu + P2 / E / nu - d2 / sd / E) / G
            ln = -1 / nu - v[i] / nu ** 3 + (E * e * P1 / nu ** 2 + sd * E * d1 / nu ** 2
                                             - e * P2 / E / nu ** 2 + sd * d2 / E / nu ** 2) / G
            h11 += lb * lb; h12 += lb * ln; h22 += ln * ln; g1 += lb; g2 += ln
        det = h11 * h22 - h12 * h12
        if not conv or not np.isfinite(det) or abs(det) < 1e-16 * h11 * h22 or det == 0:
            conv = False; break
        a1, a2 = (h22 * g1 - h12 * g2) / det, (h11 * g2 - h12 * g1) / det
        b += a1; nu += a2
        if not (np.isfinite(b) and np.isfinite(nu)) or nu == 0:
            conv = False; break
        if abs(a1) / (abs(b) + 1e-6) <= 0.01:
            break
    if conv:
        b, t, w, s = finish(2 * nu * nu)
        return b, t
    if abs(t) > 1.3:                                        # REML, as 3dMEMA does when the Laplace model fails
        tau2 = max(0.0, vy - v.mean()); ok = True; it = 0; ch = 1e3
        while abs(ch) > 1e-3:
            it += 1
            if it > 200:
                ok = False; break
            w = 1 / (v + tau2); s = w.sum(); m = (w * y).sum() / s
            trP = s - (w * w).sum() / s
            w2, w3 = (w * w).sum(), (w ** 3).sum()
            trPP = w2 - 2 * w3 / s + (w2 / s) ** 2
            adj = (((w * (y - m)) ** 2).sum() - trP) / trPP
            while tau2 + adj < 0:
                adj /= 2
            tau2 += adj; ch = abs(adj) / (abs(tau2) + 1e-8)
        if ok:
            b, t, w, s = finish(tau2)
            return b, t
    return out


@nb.njit(cache=True)
def _mema(Y, V, need):
    n, N = Y.shape
    out = np.zeros((2, N))
    for j in range(N):
        y, v = Y[:, j].astype(np.float64), V[:, j].astype(np.float64)
        if (np.abs(y) > 1e-16).sum() >= need:
            out[0, j], out[1, j] = _mema1(y, v)
    return out


def mema(betas, ts, mask, max_zeros=0.25):
    """One-sample 3dMEMA on beta and t maps (subjects first) in the mask. Returns beta and t volumes (df = n - 1)."""
    Y = np.stack([b[mask] for b in betas]); T = np.stack([t[mask] for t in ts])
    bad = (np.abs(Y) < 1e-16) | (np.abs(T) < 1e-16)
    V = np.where(bad, 1e8, (Y / np.where(bad, 1, T)) ** 2)
    V[V < 1e-16] = 1e8
    n = len(Y)
    need = n - int(np.floor(max_zeros * n)) if max_zeros is not None else 1
    r = _mema(Y, V, need)
    out = [np.zeros(mask.shape, np.float32) for _ in range(2)]
    out[0][mask], out[1][mask] = r
    return out


@nb.njit(cache=True)
def _tfce(t, nbr, delta):
    """TFCE in a masked voxel list (H = 2, E = 0.5); nbr holds neighbour indices, -1 for none."""
    n = len(t)
    out = np.zeros(n); lab = np.zeros(n, np.int32); stack = np.empty(n, np.int32)
    mx = t.max(); k = 0
    while True:
        k += 1
        h = k * delta
        if h >= mx:
            break
        lab[:] = 0
        for s in range(n):
            if t[s] > h and lab[s] == 0:
                lab[s] = 1; stack[0] = s; top = 1; cnt = 0
                while cnt < top:
                    q = stack[cnt]; cnt += 1
                    for a in nbr[q]:
                        if a >= 0 and lab[a] == 0 and t[a] > h:
                            lab[a] = 1; stack[top] = a; top += 1
                e = math.sqrt(top) * h * h
                for i in range(top):
                    out[stack[i]] += e
    return out


@nb.njit(cache=True)
def _flips(Y, nbr):
    n, N = Y.shape
    K = 2 ** n
    ss = np.zeros(N)
    for i in range(n):
        ss += Y[i] ** 2
    mx = np.zeros(K); obs = np.zeros(N); tobs = np.zeros(N); cnt = np.zeros(N); d = 0.0
    for p in range(K):
        m = np.zeros(N)
        for i in range(n):
            m += -Y[i] if (p >> i) & 1 else Y[i]
        m /= n
        t = m / np.sqrt(np.maximum((ss / n - m * m) / (n - 1), 1e-30))
        for v in range(N):
            if ss[v] == 0:
                t[v] = 0
        if p == 0:
            tobs = t; d = t.max() / 100
            if d <= 0:
                break
        e = _tfce(t, nbr, d)
        if p == 0:
            obs = e
        mx[p] = e.max()
    return tobs, obs, mx


def randomise(maps, mask, connectivity=6):
    """FSL randomise -1 -T on maps (subjects first): t, and FWE-corrected p (TFCE) over all sign flips."""
    Y = np.stack([m[mask] for m in maps]).astype(np.float64)
    idx = np.argwhere(mask); num = -np.ones(np.add(mask.shape, 2), np.int32)
    num[tuple((idx + 1).T)] = np.arange(len(idx))
    lim = {6: 1, 18: 2, 26: 3}[connectivity]
    o = [(i, j, k) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1) if 0 < abs(i) + abs(j) + abs(k) <= lim]
    nbr = np.stack([num[tuple((idx + 1 + np.array(d)).T)] for d in o], 1)
    t, obs, mx = _flips(Y, nbr)
    p = (mx[None, :] >= obs[:, None] * (1 - 1e-9)).mean(1)
    T, P = np.zeros(mask.shape), np.ones(mask.shape)
    T[mask], P[mask] = t, p
    return T, P


def fdr(t, dof):
    """Benjamini-Hochberg q of two-sided p values (AFNI's convention for a t map)."""
    p = 2 * stats.t.sf(np.abs(t), dof)
    o = np.argsort(p); q = np.empty(len(p))
    q[o] = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    return np.minimum(q, 1)


def t2star(e, tes=(13.4, 39.5, 65.6)):
    """T2* (ms) from the log-linear fit of three echoes, as tedana does by default. e is (echo, ...) mean signal."""
    x = -np.asarray(tes); x = x - x.mean()
    y = np.log(np.maximum(e, 0) + 1)
    r2 = np.tensordot(x, y - y.mean(0), 1) / (x ** 2).sum()
    return np.where(r2 > 1 / 500, 1 / np.maximum(r2, 1 / 500), 500).astype(np.float32)


# ---------------------------------------------------------------- one subject
def subject(sub, work):
    """Everything computed from one subject's recordings. `work` holds the template, and the brainstem mask."""
    import warnings, logging
    logging.disable(logging.WARNING); warnings.filterwarnings("ignore")
    t0 = time.time()
    tpl, ta, tm = work["tpl"], work["aff"], work["brain"]
    ev = {k: tsv(f"task-{v}_events.tsv") for k, v in STIMS.items()}
    out = dict(sub=sub, qc=[], tsnr=[], maps={}, native={}, t2s=[], smooth=[], time={})
    with tempfile.TemporaryDirectory() as td:
        tmp = td + "/"
        t1, a1 = volume(f"{sub}/anat/{sub}_T1w.nii.gz")
        import ants
        A = anat_to_mni(t1, a1, tpl, ta, tm, tmp)
        brain = ants.apply_transforms(A["mov"], _ants(tm, ta), A["inv"], whichtoinvert=[True, False],
                                      interpolator="nearestNeighbor").numpy() > 0
        pts, nrm, _ = wm_points(A["n4"], A["aff"], brain)
        w = ants.apply_transforms(A["fix"], A["mov"], A["fwd"]).numpy()
        out["t1_mni"] = w[91].astype(np.float32)
        out["t1_corr"] = float(np.corrcoef(w[tm > 0], tpl[tm > 0])[0, 1])
        out["time"]["anat"] = time.time() - t0
        S = {}
        for st, run in scans(sub):
            t1_ = time.time()
            oc, aff = series(oc_path(sub, st, run))
            mean = oc.mean(0); mk = (oc > 0).all(0)
            shp = mk.shape
            e1, af1 = series(func_path(sub, st, run, 1), NDROP)
            sb1 = volume(func_path(sub, st, run, 1, "sbref"))[0].transpose(2, 1, 0)
            par, c = realign(e1, sb1, af1)
            js = json.loads(fetch(func_path(sub, st, run, 1).replace(".nii.gz", ".json")))
            sh = shift_map(sub, run, af1, shp[::-1], js["EffectiveEchoSpacing"])
            e1m = unwarp(resample_series(e1, af1, par, c).mean(0), sh)[0]; del e1
            e2, _ = series(func_path(sub, st, run, 2), NDROP)
            raw2 = resample_series(e2, af1, par, c); del e2
            e3, _ = series(func_path(sub, st, run, 3), NDROP)
            e3m = unwarp(resample_series(e3, af1, par, c).mean(0), sh)[0]; del e3
            f2t, c0, c1, _ = bbr(mean.transpose(2, 1, 0), aff, pts, nrm, np.eye(4))
            # which sign of the distortion correction the deposited series carries, and which fits the anatomy
            d = lambda x: (x - x.mean(0))[:, mk]
            o = d(oc); so = np.sqrt((o ** 2).sum(0)) + 1e-9
            tc, cost = {}, {}
            for s in (-1, 0, 1):
                u = unwarp(raw2, s * sh) if s else raw2
                x = d(u); tc[s] = float(np.median((x * o).sum(0) / (np.sqrt((x ** 2).sum(0)) + 1e-9) / so))
                cost[s] = bbr(np.where(mk, u.mean(0), 0).transpose(2, 1, 0), aff, pts, nrm, f2t)[2]
            se = u; del raw2, o
            X0 = [task(ev[st])], [par]
            rej, nc = components(sub, st, run)
            bs = from_mni(work["brainstem"].astype(np.float32), ta, A, f2t, mean.transpose(2, 1, 0), aff, tmp,
                          "nearestNeighbor").transpose(2, 1, 0) > 0
            row = dict(sub=sub, stim=st, run=run, n_comp=nc, n_rej=rej.shape[1])
            for name, y, r in (("SE", se, None), ("ME-OC", oc, None), ("ME-ICA", oc, [rej])):
                yy = y[:, mk]; mu = yy.mean(0); good = mu > 0
                X = design(*X0, r)
                g = gls(yy[:, good] / mu[good] * 100, X, want=("t", "resid"))
                v = np.zeros(mk.sum()); v[good] = 100 / np.maximum(g["resid"].std(0), 1e-6)
                row[name + " brain"] = float(np.median(v)); row[name + " brainstem"] = float(np.median(v[bs[mk]]))
                row[name + " dof"] = g["dof"]
                if name == "ME-ICA":
                    row["run_t99"] = float(np.percentile(g["t"], 99))
            out["tsnr"].append(row)
            del se, g, yy
            ts = t2star(np.stack([e1m, unwarp(u, 0 * sh).mean(0) if False else u.mean(0), e3m])) * mk; del u
            out["t2s"].append((st, run, to_mni(ts.transpose(2, 1, 0), aff, A, f2t, A["fix"], tmp).astype(np.float32)))
            out["qc"].append(dict(sub=sub, stim=st, run=run, voxels=int(mk.sum()), vols=len(oc), bbr_start=c0, bbr=c1,
                                  **{f"tcorr{s:+d}": tc[s] for s in tc}, **{f"bbr{s:+d}": cost[s] for s in cost},
                                  rot=float(np.degrees(np.ptp(par[:, :3], 0).max())), trans=float(np.ptp(par[:, 3:], 0).max()),
                                  bs_vox=int((bs & mk).sum()), bs_all=int(bs.sum()), shift99=float(np.percentile(np.abs(sh[mk]), 99)),
                                  seconds=time.time() - t1_))
            S[st, run] = dict(oc=oc, mk=mk, aff=aff, f2t=f2t, par=par, rej=rej, mean=mean)
        for st in dict.fromkeys(k[0] for k in S):
            a, b = S[st, 1], S[st, 2]
            inv_a, inv_b = np.linalg.inv(a["aff"]), np.linalg.inv(b["aff"])
            R = np.linalg.inv(b["f2t"]) @ a["f2t"]               # run-1 scanner mm -> run-2 scanner mm, through the T1
            def init(c, R=R, aa=a["aff"], ib=inv_b, ba=b["aff"]):
                return R
            # refine on the two mean images, run 2 resampled to run 1
            first = grid_matrix_resample([b["mean"]], inv_b @ R @ a["aff"], a["mk"].shape)
            p, c = realign(first, a["mean"], a["aff"], iters=15)
            C, D = np.eye(4), np.eye(4); C[:3, 3], D[:3, 3] = c, -c
            R2 = R @ C @ _rigid(p[0]) @ D
            M = inv_b @ R2 @ a["aff"]
            y2 = grid_matrix_resample(b["oc"], M, a["mk"].shape)
            m2 = grid_matrix_resample([b["mk"].astype(np.float32)], M, a["mk"].shape)[0] > 0.99
            mk = a["mk"] & m2
            m2mean = y2.mean(0)
            mk &= m2mean > 0
            Y = np.concatenate([x[:, mk] / x[:, mk].mean(0) * 100 for x in (a["oc"], y2)]).astype(np.float32); del y2
            X = design([task(ev[st])] * 2, [a["par"], b["par"]], [a["rej"], b["rej"]])
            g = gls(Y, X, (0, NVOL, 2 * NVOL), want=("t", "resid"))
            full = lambda v: np.where(mk, 0, 0).astype(np.float32) if v is None else _fill(mk, v)
            bm, tmn = full(g["beta"]), full(g["t"])
            q = lambda v, it="linear": to_mni(v.transpose(2, 1, 0), a["aff"], A, a["f2t"], A["fix"], tmp, it).astype(np.float32)
            out["maps"][st] = (q(bm), q(tmn))
            z = g["resid"] / g["resid"].std(0)
            pick = np.linspace(5, len(z) - 6, 6).astype(int)
            vols = [full(z[i]) for i in pick]
            vox = np.abs(nib.affines.voxel_sizes(a["aff"]))[::-1]
            sn = smoothness(vols, mk, vox)
            mv = [q(v) for v in vols[:3]]; mm = (q(mk.astype(np.float32)) > 0.99) & (tm > 0)
            sm = smoothness(mv, mm, (1, 1, 1))
            out["smooth"].append(dict(sub=sub, stim=st, **{f"native_{k}": v for k, v in zip("abc", sn[0])}, native_fwhm=sn[1],
                                      **{f"mni_{k}": v for k, v in zip("abc", sm[0])}, mni_fwhm=sm[1]))
            disp = apply_affine(R2, pts) - apply_affine(R, pts)
            out["native"][st] = dict(t=tmn, beta=bm, mask=mk, aff=a["aff"], f2t=a["f2t"], dof=g["dof"], npar=X.shape[1],
                                     run2_corr=(float(np.corrcoef(a["mean"][mk], b["mean"][mk])[0, 1]),
                                                float(np.corrcoef(a["mean"][mk], first[0][mk])[0, 1]),
                                                float(np.corrcoef(a["mean"][mk], m2mean[mk])[0, 1])),
                                     run2_refine=float(np.linalg.norm(disp, axis=1).max()))
            del Y, g, z
        # subject maps and atlas regions in the right-hand functional space (legend of Supplementary Figure 5)
        ref = "RH" if "RH" in out["native"] else None
        if ref and "RF" in out["native"]:
            N = out["native"][ref]
            sh_ = N["mask"].shape
            for st in ("LH", "RF"):
                P = out["native"][st]
                T = np.linalg.inv(P["aff"]) @ np.linalg.inv(P["f2t"]) @ N["f2t"] @ N["aff"]
                K, J, I = np.meshgrid(*[np.arange(n) for n in sh_], indexing="ij")
                ijk = T[:3, :3] @ np.stack([I.ravel(), J.ravel(), K.ravel()]) + T[:3, 3:4]
                P["near"] = ijk.round().astype(np.int16)
            N["regions"] = {k: from_mni(v.astype(np.float32), ta, A, N["f2t"], np.zeros(sh_[::-1]), N["aff"], tmp,
                                        "nearestNeighbor").transpose(2, 1, 0) > 0.5 for k, v in work["regions"].items()}
            x = from_mni(work["x"], ta, A, N["f2t"], np.zeros(sh_[::-1]), N["aff"], tmp).transpose(2, 1, 0)
            N["x"] = x
    out["time"]["all"] = time.time() - t0
    out["rss"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    return out


def _fill(mask, v):
    o = np.zeros(mask.shape, np.float32); o[mask] = v
    return o


def to_reference(native, values):
    """Move a functional map of another stimulus to the right-hand functional grid, nearest voxel."""
    q = native["near"]; sh = native["mask"].shape
    ok = ((q >= 0) & (q < np.array(sh[::-1])[:, None])).all(0)
    o = np.zeros(q.shape[1], values.dtype)
    o[ok] = values[q[2, ok], q[1, ok], q[0, ok]]
    return o


_work = None


def _init(w):
    global _work
    _work = w


def _run(sub):
    return subject(sub, _work)


def run_subjects(subs, work, procs=4):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(procs, mp_context=mp.get_context("spawn"), initializer=_init, initargs=(work,)) as ex:
        for r in ex.map(_run, subs):
            yield r


def _sim(a):
    return clustsim(*a)
'''
# cleanup leftovers
s=s.replace("unwarp(u, 0 * sh).mean(0) if False else u.mean(0)","u.mean(0)")
s=s.replace("full = lambda v: np.where(mk, 0, 0).astype(np.float32) if v is None else _fill(mk, v)","full = lambda v: _fill(mk, v)")
s=s.replace('''            def init(c, R=R, aa=a["aff"], ib=inv_b, ba=b["aff"]):
                return R
''','').replace('''            inv_a, inv_b = np.linalg.inv(a["aff"]), np.linalg.inv(b["aff"])''','''            inv_b = np.linalg.inv(b["aff"])''')
s=s.replace(", init=None):",'):').replace("np.eye(4) if init is None else init(c), np","np.eye(4), np")
s=s.replace('''  neighbours by faces, edges or corners as in randomise's 3D default (connectivity 6, faces, is run
  too), 100 steps, all 1024 sign flips of ten subjects.''','''  neighbours by faces (randomise's default), steps of a hundredth of the observed maximum, all 1024
  sign flips of ten subjects.''')
open('sensory.py','w').write(s)
E
cd $TMPDIR/w; cat > t4.py <<'E'
import sensory as S,numpy as np,time,sys,pickle
def work():
    R,aff=S.atlases(); tpl,ta=S.template("T1w"); tm,_=S.template("desc-brain_mask"); assert np.allclose(ta,aff),(ta,aff)
    bsx=R["brainstem50"]|R["medulla"]
    reg={k:R[k] for k in("S1","M1","S2","thal","putamen","medulla","VPL","pulvinar")}; reg["brainstem"]=bsx
    for v in "ab": reg["cbl_"+v]=np.any([R[f"cbl_{v}_{n}"] for n in("I-IV","V","VI","VIIIa","VIIIb")],0)
    X=np.broadcast_to(S.apply_affine(aff,np.c_[np.arange(182),np.zeros((182,2))])[:,0][:,None,None],tpl.shape).astype(np.float32)
    return dict(tpl=tpl,aff=ta,brain=tm>0,brainstem=bsx,regions=reg,x=np.ascontiguousarray(X)),R
if __name__=="__main__":
    t=time.time();w,R=work();print("atlas",time.time()-t); print({k:int(v.sum()) for k,v in R.items()})
    z=np.flatnonzero(R["medulla"].any((0,1)));print("medulla z",z.min()-72,z.max()-72,"bs50 z",np.flatnonzero(R["brainstem50"].any((0,1)))[[0,-1]]-72, "medulla outside bs50 above its bottom",(R["medulla"]&~R["brainstem50"]).sum((0,1))[:30],R["medulla"].sum((0,1))[:30])
    r=S.subject(sys.argv[1],w);pickle.dump(r,open(f"res_{sys.argv[1]}.pkl","wb"))
    import pandas as pd; pd.set_option("display.width",250,"display.max_columns",50)
    print(pd.DataFrame(r["qc"]).round(3).T);print(pd.DataFrame(r["tsnr"]).round(1).T);print(pd.DataFrame(r["smooth"]).round(2).T);print(r["time"],r["rss"],r["t1_corr"]);print({k:(v["run2_corr"],v["run2_refine"],v["dof"]) for k,v in r["native"].items()})
E
(timeout 900 v/bin/python t4.py sub-11 2>&1 | grep -v Warn) ; date -u
```

```
atlas 13.651244401931763
{'S1': 59496, 'M1': 74190, 'S1all': 63984, 'M1all': 78964, 'insula': 13909, 'S2': 12504, 'S2sum': 19826, 'putamen': 12291, 'HOthal': 18335, 'brainstem50': 30721, 'cbl_a_I-IV': 17964, 'cbl_b_I-IV': 7376, 'cbl_a_V': 16748, 'cbl_b_V': 8342, 'cbl_a_VI': 34538, 'cbl_b_VI': 20311, 'cbl_a_VIIIa': 19089, 'cbl_b_VIIIa': 9686, 'cbl_a_VIIIb': 17066, 'cbl_b_VIIIb': 8046, 'thal': 12295, 'VPL': 786, 'pulvinar': 4501, '_left': 3610516, '_right': 3570840, 'medulla': 4532}
medulla z -72 -48 bs50 z [-67  -1] medulla outside bs50 above its bottom [ 96  98 116 118 127  90  37  16   1   0   0   0   0   0   0   0   0   0
   0   0   0   0   0   0   0   0   0   0   0   0] [ 96  98 116 118 127 125 146 167 180 196 214 227 254 262 272 281 291 302
 265 229 198 165 120  61  22   0   0   0   0   0]
                0       1
sub        sub-11  sub-11
stim           RF      RF
run             1       2
voxels     111346  111541
vols          225     225
bbr_start   1.013   1.011
bbr         0.973   0.972
tcorr-1     0.709   0.703
tcorr+0     0.735    0.73
tcorr+1     0.794   0.796
bbr-1       0.984   0.988
bbr+0       0.986   0.992
bbr+1       0.992   0.995
rot         0.583   1.015
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t5.py <<'E'
import sensory as S,numpy as np,time,sys,os,logging,warnings,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
logging.disable(50);warnings.filterwarnings("ignore")
import ants
from scipy import ndimage
sub,st=sys.argv[1:3]; os.makedirs("tmp5"+sub,exist_ok=True);tmp="tmp5"+sub+"/"
tpl,ta=S.template("T1w");tm,_=S.template("desc-brain_mask")
t1,a1=S.volume(f"{sub}/anat/{sub}_T1w.nii.gz");t=time.time()
A=S.anat_to_mni(t1,a1,tpl,ta,tm,tmp);print(sub,"anat",time.time()-t)
b=ants.apply_transforms(A["mov"],S._ants(tm,ta),A["inv"],whichtoinvert=[True,False],interpolator="nearestNeighbor").numpy()>0
pts,nrm,wm=S.wm_points(A["n4"],A["aff"],b);print(len(pts),wm.sum(),b.sum())
oc,aff=S.series(S.oc_path(sub,st,1));m=oc.mean(0);mk=(oc>0).all(0);del oc
sh=S.shift_map(sub,1,aff,m.shape[::-1],0.000324998)
e=S.image(S.func_path(sub,st,1,2));raw=np.asarray(e.dataobj[...,100:110],np.float32).mean(-1).transpose(2,1,0)*ndimage.binary_dilation(mk)
def hs(f2t,img,cut):
    inv=np.linalg.inv(aff)@np.linalg.inv(f2t);q=lambda x:S.apply_affine(inv,x);ij=q(pts);s=ndimage.map_coordinates(sh.transpose(2,1,0),ij.T,order=1);k=np.abs(s)>cut
    w=ndimage.map_coordinates(img,q(pts-1.5*nrm)[k].T,order=1);g=ndimage.map_coordinates(img,q(pts+1.5*nrm)[k].T,order=1);ok=(w>0)&(g>0);Q=200*(g-w)[ok]/(g+w)[ok];return np.mean(1+np.tanh(-.05*Q)),k.sum(),np.median(Q)
for nm,img in(("OC",m),("echo2",raw)):
  for al in (-3,-2.5,-2,-1.5,-1,-.5,0,.5,1,1.5):
    u=S.unwarp(img,al*sh)[0].transpose(2,1,0); f,c0,c1,x=S.bbr(u,aff,pts[::4],nrm[::4],np.eye(4)); print(sub,nm,al,round(c1,4),[np.round(v,3) for v in hs(f,u,1.2)],x.round(1))
f,c0,c1,x=S.bbr(m.transpose(2,1,0),aff,pts,nrm,np.eye(4));print(c0,c1,x)
g=ants.apply_transforms(A["mov"],S._ants(m.transpose(2,1,0),aff),[S.itk_affine(np.linalg.inv(f),tmp+"q.txt")]).numpy()
fig,ax=plt.subplots(2,5,figsize=(20,9))
n=A["n4"].shape
for i,z in enumerate(np.linspace(n[2]*.35,n[2]*.85,5).astype(int)):
    ax[0,i].imshow(A["n4"][:,:,z].T,origin="lower",cmap="gray",vmax=np.percentile(A["n4"][b],99.5));ax[1,i].imshow(g[:,:,z].T,origin="lower",cmap="gray")
    for k in(0,1):ax[k,i].contour(wm[:,:,z].T,levels=[.5],colors="r",linewidths=.5)
plt.tight_layout();plt.savefig(f"t5_{sub}.png",dpi=70)
E
for a in "sub-11 RF" "sub-06 RH" "sub-14 RF" "sub-02 RH"; do (v/bin/python t5.py $a 2>&1 | grep -v Warn > t5_${a%% *}.log) & done; wait; cat t5_*.log; date -u
```

```
sub-02 anat 229.20984315872192
48018 509101 1531923
sub-02 OC -3 0.7879 [np.float32(0.864), np.int64(2986), np.float32(3.797)] [-2.1  0.7 -2.3  0.6 -0.3  0.5]
sub-02 OC -2.5 0.7798 [np.float32(0.816), np.int64(2969), np.float32(5.082)] [-2.   0.8 -2.3  0.6 -0.4  0.5]
sub-02 OC -2 0.7779 [np.float32(0.825), np.int64(2943), np.float32(5.193)] [-1.9  0.8 -2.3  0.6 -0.6  0.5]
sub-02 OC -1.5 0.7787 [np.float32(0.858), np.int64(2906), np.float32(4.756)] [-1.8  0.8 -2.3  0.6 -0.8  0.6]
sub-02 OC -1 0.7846 [np.float32(0.911), np.int64(2868), np.float32(3.668)] [-1.7  0.8 -2.3  0.6 -0.9  0.6]
sub-02 OC -0.5 0.7919 [np.float32(0.942), np.int64(2835), np.float32(2.97)] [-1.7  0.8 -2.3  0.6 -1.1  0.7]
sub-02 OC 0 0.7971 [np.float32(0.972), np.int64(2799), np.float32(1.713)] [-1.7  0.8 -2.3  0.6 -1.2  0.7]
sub-02 OC 0.5 0.8079 [np.float32(1.003), np.int64(2792), np.float32(1.05)] [-1.5  0.8 -2.3  0.6 -1.2  0.7]
sub-02 OC 1 0.8192 [np.float32(1.032), np.int64(2781), np.float32(0.518)] [-1.6  0.8 -2.3  0.6 -1.3  0.8]
sub-02 OC 1.5 0.8298 [np.float32(1.06), np.int64(2783), np.float32(-0.118)] [-1.6  0.8 -2.3  0.6 -1.3  0.8]
sub-02 echo2 -3 0.8024 [np.float32(0.966), np.int64(3003), np.float32(2.435)] [-2.4  0.6 -2.4  0.7 -0.3  0.6]
sub-02 echo2 -2.5 0.7892 [np.float32(0.903), np.int64(3010), np.float32(4.663)] [-2.4  0.7 -2.4  0.7 -0.5  0.5]
sub-02 echo2 -2 0.781 [np.float32(0.877), np.int64(2974), np.float32(6.134)] [-2.3  0.7 -2.4  0.7 -0.5  0.5]
sub-02 echo2 -1.5 0.7746 [np.float32(0.878), np.int64(2966), np.float32(7.232)] [-2.2  0.7 -2.4  0.7 -0.7  0.5]
sub-02 echo2 -1 0.7722 [np.float32(0.884), np.int64(2925), np.float32(7.399)] [-2.1  0.8 -2.4  0.7 -0.9  0.6]
sub-02 echo2 -0.5 0.7726 [np.float32(0.919), np.int64(2860), np.float32(6.441)] [-2.1  0.8 -2.3  0.7 -1.1  0.8]
sub-02 echo2 0 0.7748 [np.float32(0.993), np.int64(2848), np.float32(3.889)] [-1.9  0.9 -2.4  0.7 -1.2  0.7]
sub-02 echo2 0.5 0.7911 [np.float32(1.069), np.int64(2824), np.float32(0.794)] [-1.9  0.8 -2.4  0.7 
[... 74 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t5_sub-11.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t6.py <<'E'
import sensory as S,numpy as np,time,sys,os,logging,warnings,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt,nibabel as nib
logging.disable(50);warnings.filterwarnings("ignore")
import ants
from scipy import ndimage
sub,st=sys.argv[1:3]; os.makedirs("tmp6"+sub,exist_ok=True);tmp="tmp6"+sub+"/"
tpl,ta=S.template("T1w");tm,_=S.template("desc-brain_mask")
t1,aff=S.volume(f"{sub}/anat/{sub}_T1w.nii.gz");t=time.time()
im=nib.as_closest_canonical(nib.Nifti1Image(t1,aff));t1=np.asarray(im.dataobj,np.float32);aff=im.affine
raw=S._ants(t1,aff);low=ants.resample_image(raw,(2,2,2),False,0);f2=ants.resample_image(S._ants(tpl,ta),(2,2,2),False,0);k2=ants.resample_image(S._ants(tm,ta),(2,2,2),False,1)
ones=low.new_image_like((ndimage.gaussian_filter(low.numpy(),1)>0.1*np.percentile(low.numpy(),98)).astype(np.float32))
c1=ants.n4_bias_field_correction(low,mask=ones,shrink_factor=2,convergence={"iters":[50,50],"tol":1e-5});print("n4a",time.time()-t);t=time.time()
a=ants.registration(f2,c1,"Affine",outprefix=tmp+"a",random_seed=1);print("aff",time.time()-t);t=time.time()
b2=ants.apply_transforms(low,k2,a["fwdtransforms"],whichtoinvert=[True],interpolator="nearestNeighbor")
er=low.new_image_like(ndimage.binary_erosion(b2.numpy()>0,iterations=1).astype(np.float32))
bias=ants.n4_bias_field_correction(low,mask=er,shrink_factor=2,convergence={"iters":[60,60,60,40],"tol":1e-7},spline_param=120,return_bias_field=True);print("n4b",time.time()-t);t=time.time()
full=ants.resample_image_to_target(bias,raw,interp_type="linear").numpy();print("bias range",np.percentile(full[full>0],[1,50,99]))
n4=t1/np.maximum(full,.05)
b=ants.apply_transforms(raw,S._ants(tm,ta),a["fwdtransforms"],whichtoinvert=[True],interpolator="nearestNeighbor").numpy()>0
pts,nrm,wm=S.wm_points(n4,aff,b);print(len(pts),wm.sum(),b.sum())
oc=S.image(S.oc_path(sub,st,1));m=np.asarray(oc.dataobj[...,::20],np.float32).mean(-1);
f,c0,c1_,x=S.bbr(m,oc.affine,pts,nrm,np.eye(4));print(sub,c0,c1_,x);print("bbr",time.time()-t)
g=ants.apply_transforms(raw,S._ants(m,oc.affine),[S.itk_affine(np.linalg.inv(f),tmp+"q.txt")]).numpy()
fig,ax=plt.subplots(2,6,figsize=(20,8));n=t1.shape;zz=np.flatnonzero(b.any((0,1)))
for i,z in enumerate(np.linspace(zz[0]+8,zz[-1]-8,6).astype(int)):
    ax[0,i].imshow(n4[:,:,z].T,origin="lower",cmap="gray",vmin=0,vmax=np.percentile(n4[b],99.8));ax[1,i].imshow(g[:,:,z].T,origin="lower",cmap="gray")
    for k in(0,1):ax[k,i].contour(wm[:,:,z].T,levels=[.5],colors="r",linewidths=.5)
plt.tight_layout();plt.savefig(f"t6_{sub}.png",dpi=60)
E
for a in "sub-11 RF" "sub-15 RF" "sub-13 RF" "sub-02 RH"; do (v/bin/python t6.py $a 2>&1 | grep -v Warn > t6_${a%% *}.log) & done; wait; cat t6_*.log; date -u
```

```
n4a 20.257626056671143
aff 4.736199855804443
n4b 22.142361402511597
bias range [0.20430745 0.57830989 0.97243006]
46239 567236 1552758
sub-02 0.8975698947906494 0.7772948145866394 [-1.52204117  0.73883677 -2.30967899  0.90265093 -0.63804808  0.26391317]
bbr 9.79426646232605
n4a 16.26578640937805
aff 5.860052108764648
n4b 19.97570300102234
bias range [0.19400919 0.67501479 1.04895186]
47739 451259 1239276
sub-11 1.029726505279541 0.9784907102584839 [-4.23036221  4.31217881 -3.2089496   0.27569177 -6.42509928 -6.93641323]
bbr 18.514644145965576
n4a 17.214868545532227
aff 5.042452335357666
n4b 20.783634901046753
bias range [0.1426188  0.57344854 0.98213761]
41049 576986 1354287
sub-13 1.029606819152832 0.6863367557525635 [  2.68705625   1.1118224   -0.83874621   1.58333509  -4.78344012
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('t6.py').read()
i=s.index("f,c0,c1_,x=")
j=s.index("g=ants.apply")
s=s[:i]+'''t=time.time()
def rd(p):
    T=ants.read_transform(p);q=np.array(T.parameters);c=np.array(T.fixed_parameters);A=np.eye(4);A[:3,:3]=q[:9].reshape(3,3);A[:3,3]=q[9:]+c-A[:3,:3]@c;return S.LPS@A@S.LPS
br2=ants.resample_image(raw.new_image_like((n4*b).astype(np.float32)),(2,2,2),False,0)
r=ants.registration(br2,S._ants(m,oc.affine),"Rigid",outprefix=tmp+"r",random_seed=1);ini=np.linalg.inv(rd(r["fwdtransforms"][0]));print("rigid",time.time()-t,ants.read_transform(r["fwdtransforms"][0]).type)
best=None
for nm,M0 in(("header",np.eye(4)),("MI",ini)):
    R=S.bbr(m,oc.affine,pts,nrm,M0);print(sub,nm,R[1:])
    if best is None or R[2]<best[2]:best=R
f=best[0]
'''+s[j:]
open('t6.py','w').write(s)
E
for a in "sub-11 RF" "sub-12 RF" "sub-13 RF" "sub-14 RF"; do (v/bin/python t6.py $a 2>&1 | grep -v Warn > t6_${a%% *}.log) & done; wait; cat t6_sub-1[1-4].log; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -c "
import matplotlib.pyplot as p,numpy as n
a=[p.imread(f't6_sub-1{i}.png') for i in(1,3)];p.imsave('t6.png',n.vstack(a))"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t6.png"
}
```

```
n4a 16.495076656341553
aff 5.387392520904541
n4b 19.78610849380493
bias range [0.19295751 0.67635217 1.04804067]
47838 453292 1235375
rigid 7.1833977699279785 AffineTransform
sub-11 header (1.0305404663085938, 0.9702478647232056, array([ -8.50070808,   6.72021949,   0.95188225,  -2.63643887,
        -5.27783327, -11.48629801]))
sub-11 MI (0.8251775503158569, 0.7636271715164185, array([-2.32878561,  1.46786153,  0.56063935,  0.49269086, -0.44076376,
        0.33587668]))
n4a 19.71778154373169
aff 4.983308792114258
n4b 22.512621879577637
bias range [0.16778558 0.55929679 0.97030676]
45403 632842 1619883
rigid 5.666283130645752 AffineTransform
sub-12 header (1.0041788816452026, 0.7079695463180542, array([-3.77851645, -3.04156982,  3.60920581, -2.41890162, -0.67104672,
        6.35509707]))
sub-12 MI (0.7264612317085266, 0.7079694271087646, array([-1.11701432, -0.166878  ,  0.30612856,  0.08050702, -0.758065  ,
       -0.10069751]))
[... 22 more lines not kept]
```

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/reddy-2024; python3 - <<'E'
s=open('sensory.py').read()
a=s.index("def anat_to_mni"); b=s.index("def to_mni")
s=s[:a]+'''def _ants_matrix(path):
    """Linear transform written by ants.registration -> RAS matrix mapping fixed to moving points."""
    import ants
    tx = ants.read_transform(path)
    p, c = np.asarray(tx.parameters), np.asarray(tx.fixed_parameters)
    A = np.eye(4)
    A[:3, :3] = p[:9].reshape(3, 3)
    A[:3, 3] = p[9:] + c - A[:3, :3] @ c
    return LPS @ A @ LPS


def anat_to_mni(t1, aff, tpl, tpl_aff, tpl_mask, tmp):
    """Bias correction, affine and SyN registration of the T1 to the MNI152 template, both with skull and at
    2 mm, the SyN metric (local cross-correlation) inside the dilated template brain. The bias field
    is estimated twice, the second time inside the brain mask the affine gives (fsl_anat iterates in the same
    way; the 64-channel coil of sub-11 to sub-14 needs it). Maps are moved to the 1 mm template."""
    import ants
    im = nib.as_closest_canonical(nib.Nifti1Image(t1, aff))
    t1, aff = np.asarray(im.dataobj, np.float32), im.affine
    two = lambda v, a, k=0: ants.resample_image(_ants(v, a), (2, 2, 2), False, k)
    raw, low, f2 = _ants(t1, aff), two(t1, aff), two(tpl, tpl_aff)
    head = low.new_image_like((ndimage.gaussian_filter(low.numpy(), 1) > 0.1 * np.percentile(low.numpy(), 98))
                              .astype(np.float32))
    c1 = ants.n4_bias_field_correction(low, mask=head, shrink_factor=3, convergence={"iters": [50, 50], "tol": 1e-5})
    a = ants.registration(f2, c1, "Affine", outprefix=tmp + "aff", random_seed=1)
    lin = a["fwdtransforms"]
    b2 = ants.apply_transforms(low, two(tpl_mask.astype(np.float32), tpl_aff, 1), lin, whichtoinvert=[True],
                               interpolator="nearestNeighbor")
    inner = low.new_image_like(ndimage.binary_erosion(b2.numpy() > 0).astype(np.float32))
    bias = ants.n4_bias_field_correction(low, mask=inner, shrink_factor=2, spline_param=120, return_bias_field=True,
                                         convergence={"iters": [60, 60, 60, 40], "tol": 1e-7})
    full = ants.resample_image_to_target(bias, raw, interp_type="linear").numpy()
    mov = raw.new_image_like((t1 / np.maximum(full, 0.05)).astype(np.float32))
    k2 = two(ndimage.binary_dilation(tpl_mask > 0, iterations=6).astype(np.float32), tpl_aff, 1)
    s = ants.registration(f2, ants.resample_image(mov, (2, 2, 2), False, 0), "SyNOnly", initial_transform=lin[0],
                          mask=k2, outprefix=tmp + "syn", syn_metric="CC", syn_sampling=2, grad_step=0.15,
                          reg_iterations=(60, 40, 15), random_seed=1)
    return dict(n4=mov.numpy(), aff=aff, fwd=s["fwdtransforms"], inv=s["invtransforms"], mov=mov,
                fix=_ants(tpl, tpl_aff))


def rigid_start(epi, eaff, brain2, tmp):
    """Mutual-information rigid registration, the start of the boundary-based one: functional -> T1 (RAS)."""
    import ants
    r = ants.registration(brain2, _ants(epi, eaff), "Rigid", outprefix=tmp + "rig", random_seed=1)
    return np.linalg.inv(_ants_matrix(r["fwdtransforms"][0]))


'''+s[b:]
s=s.replace('''    inv = np.linalg.inv(eaff)
    c = pts.mean(0)
    e = epi''','''    inv = np.linalg.inv(eaff)
    c = pts.mean(0)
    T = np.linalg.inv(init)
    e = epi''').replace('''        T = np.linalg.inv(init)
        q = lambda x: apply''','''        q = lambda x: apply''')
s=s.replace('''def series(path, skip=0):
    """4D image as float32, time first and volumes in C order (t, z, y, x)."""
    im = image(path)
    a = np.asarray(im.dataobj.get_unscaled() if hasattr(im.dataobj, "get_unscaled") else im.dataobj)
    return a.transpose(3, 2, 1, 0)[skip:].astype(np.float32), im.affine
''','''def series(path, skip=0, step=1):
    """4D image as float32, time first and volumes in C order (t, z, y, x)."""
    im = image(path)
    a = np.asarray(im.dataobj.get_unscaled() if hasattr(im.dataobj, "get_unscaled") else im.dataobj)
    return a.transpose(3, 2, 1, 0)[skip::step].astype(np.float32), im.affine
''')
a=s.index("        S = {}\n        for st, run in scans(sub):"); b=s.index("            bm, tmn = full(g")
s=s[:a]+'''        import ants
        brain2 = ants.resample_image(A["mov"].new_image_like((A["n4"] * brain).astype(np.float32)), (2, 2, 2), False, 0)
        S = {}
        seen = set()
        for st, run in scans(sub):
            t1_ = time.time()
            oc, aff = series(oc_path(sub, st, run))
            mean = oc.mean(0); mk = (oc > 0).all(0); shp = mk.shape
            oc = oc[:, mk]                                       # (time, voxels)
            e1, af1 = series(func_path(sub, st, run, 1), NDROP)
            sb1 = volume(func_path(sub, st, run, 1, "sbref"))[0].transpose(2, 1, 0)
            par, c = realign(e1, sb1, af1)
            js = json.loads(fetch(func_path(sub, st, run, 1).replace(".nii.gz", ".json")))
            sh = shift_map(sub, run, af1, shp[::-1], js["EffectiveEchoSpacing"])
            # the mean echo images for T2* use every fifth volume
            e1m = unwarp(resample_series(e1[::5], af1, par[::5], c).mean(0), sh)[0]; del e1
            e3, _ = series(func_path(sub, st, run, 3), NDROP, 5)
            e3m = unwarp(resample_series(e3, af1, par[::5], c).mean(0), sh)[0]; del e3
            e2, _ = series(func_path(sub, st, run, 2), NDROP)
            e2 = resample_series(e2, af1, par, c)
            img = np.where(mk, mean, 0).transpose(2, 1, 0)
            f2t, c0, c1, _ = bbr(img, aff, pts, nrm, rigid_start(img, aff, brain2, tmp))
            # sign of the distortion correction: which one the deposited series carries
            tc = {}
            vx = np.flatnonzero(mk.ravel())[::5]
            z = lambda x: (x - x.mean(0)) / (x.std(0) + 1e-9)
            o = z(oc[:, ::5])
            for s in (-1, 0, 1):
                u = unwarp(e2, s * sh)
                tc[s] = float(np.median((z(u.reshape(len(u), -1)[:, vx]) * o).mean(0)))
            # ... and which one the anatomy supports (first scan of each session): boundary cost against extra shift
            if run not in seen:
                seen.add(run)
                big = ndimage.binary_dilation(mk, iterations=2)
                em = np.where(big, e2.mean(0), 0)
                for name, im_, als in (("deposited", mean, (-3, -2.5, -2, -1.5, -1, -0.5, 0, 0.5, 1)),
                                       ("echo 2", em, (-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2))):
                    for al in als:
                        u_ = unwarp(im_, al * sh)[0].transpose(2, 1, 0)
                        out["warp"].append(dict(sub=sub, run=run, image=name, alpha=al,
                                                cost=bbr(u_, aff, pts[::4], nrm[::4], f2t)[2]))
            del e2
            e2m = u.mean(0); se = u[:, mk]; del u                  # sign +1, the deposited one (checked in the notebook)
            rej, nc = components(sub, st, run)
            bs = from_mni(work["brainstem"].astype(np.float32), ta, A, f2t, mean.transpose(2, 1, 0), aff, tmp,
                          "nearestNeighbor").transpose(2, 1, 0) > 0
            row = dict(sub=sub, stim=st, run=run, n_comp=nc, n_rej=rej.shape[1])
            for name, yy, r in (("SE", se, None), ("ME-OC", oc, None), ("ME-ICA", oc, [rej])):
                mu = yy.mean(0); good = mu > 0
                g = gls(yy[:, good] / mu[good] * 100, design([task(ev[st])], [par], r), want=("t", "resid"))
                v = np.zeros(mk.sum()); v[good] = 100 / np.maximum(g["resid"].std(0), 1e-6)
                row[name + " brain"] = float(np.median(v)); row[name + " brainstem"] = float(np.median(v[bs[mk]]))
                row[name + " dof"] = g["dof"]
            row["clock"] = _clock(oc, ev[st], par, rej, g["t"])
            out["tsnr"].append(row)
            del se, g, yy
            ts = t2star(np.stack([e1m, e2m, e3m])) * mk
            out["t2s"].append((st, run, to_mni(ts.transpose(2, 1, 0), aff, A, f2t, A["fix"], tmp).astype(np.float16)))
            out["qc"].append(dict(sub=sub, stim=st, run=run, voxels=int(mk.sum()), vols=len(oc), bbr_start=c0, bbr=c1,
                                  **{f"tcorr{s:+d}": tc[s] for s in tc},
                                  rot=float(np.degrees(np.ptp(par[:, :3], 0).max())), trans=float(np.ptp(par[:, 3:], 0).max()),
                                  bs_vox=int((bs & mk).sum()), bs_all=int(bs.sum()),
                                  shift99=float(np.percentile(np.abs(sh[mk]), 99)),
                                  sb_own=float(np.corrcoef(mean[mk], e2m[mk])[0, 1]), seconds=time.time() - t1_))
            S[st, run] = dict(oc=oc, mk=mk, aff=aff, f2t=f2t, par=par, rej=rej, mean=mean)
            if run == 1:
                continue
            a, b = S.pop((st, 1)), S.pop((st, 2))
            inv_b = np.linalg.inv(b["aff"])
            R = np.linalg.inv(b["f2t"]) @ a["f2t"]               # run-1 mm -> run-2 mm, through the T1
            first = grid_matrix_resample([b["mean"]], inv_b @ R @ a["aff"], shp)   # then refined on the mean images
            p, c = realign(first, a["mean"], a["aff"], iters=15)
            C, D = np.eye(4), np.eye(4); C[:3, 3], D[:3, 3] = c, -c
            R2 = R @ C @ _rigid(p[0]) @ D
            M = inv_b @ R2 @ a["aff"]
            m2 = grid_matrix_resample([b["mk"].astype(np.float32)], M, shp)[0] > 0.99
            m2mean = grid_matrix_resample([b["mean"]], M, shp)[0]
            mk = a["mk"] & m2 & (m2mean > 0)
            y2 = np.stack([grid_matrix_resample([_fill(b["mk"], v)], M, shp)[0][mk] for v in b["oc"]])
            y1 = a["oc"][:, mk[a["mk"]]]
            Y = np.concatenate([x / x.mean(0) * 100 for x in (y1, y2)]).astype(np.float32); del y1, y2
            X = design([task(ev[st])] * 2, [a["par"], b["par"]], [a["rej"], b["rej"]])
            g = gls(Y, X, (0, NVOL, 2 * NVOL), want=("t", "resid"))
            full = lambda v: _fill(mk, v)
'''+s[b:]
s=s.replace('''dict(sub=sub, qc=[], tsnr=[],''','''dict(sub=sub, qc=[], tsnr=[], warp=[],''')
s=s.replace('''def _fill(mask, v):''','''def _clock(oc, ev, par, rej, t, shifts=range(-20, 21, 2)):
    """Variance the task explains (median t over the 500 voxels that respond most) against a shift (s) of the events.
    The voxels are taken from the first half of the run and the shifted fit uses the second half."""
    h = NVOL // 2
    def fit(sel, sh, vox=None):
        e = ev.assign(onset=ev.onset + sh)
        X = design([task(e)[sel]], [par[sel]], [rej[sel][:, :20]])
        y = oc[sel] if vox is None else oc[sel][:, vox]
        Q, R = np.linalg.qr(X); B = np.linalg.solve(R, Q.T @ y)
        s2 = ((y - X @ B) ** 2).sum(0) / (len(X) - X.shape[1])
        return B[0] / np.sqrt(s2 * (np.linalg.inv(R)[0] ** 2).sum() + 1e-12)
    vox = np.argsort(-fit(np.arange(h), 0))[:500]
    return {int(s): float(np.median(fit(np.arange(h, NVOL), s, vox))) for s in shifts}


def _fill(mask, v):''')
open('sensory.py','w').write(s)
E
grep -n "S\[st, 1\]\|for st in dict.fromkeys" sensory.py
cd $TMPDIR/w; sed -i 's/print(pd.DataFrame(r\["tsnr"\])/print(r["tsnr"][0].pop("clock"),r["tsnr"][1].pop("clock"));print(pd.DataFrame(r["warp"]).pivot_table(index=["image","alpha"],columns="run",values="cost").round(3));print(pd.DataFrame(r["tsnr"])/' t4.py
(timeout 1200 v/bin/python t4.py sub-11 2>&1 | grep -v Warn >l11.log)& (timeout 1200 v/bin/python t4.py sub-13 2>&1 | grep -v Warn > l13.log)& wait; cat l11.log; tail -25 l13.log; date -u
```

```
atlas 13.680229187011719
{'S1': 59496, 'M1': 74190, 'S1all': 63984, 'M1all': 78964, 'insula': 13909, 'S2': 12504, 'S2sum': 19826, 'putamen': 12291, 'HOthal': 18335, 'brainstem50': 30721, 'cbl_a_I-IV': 17964, 'cbl_b_I-IV': 7376, 'cbl_a_V': 16748, 'cbl_b_V': 8342, 'cbl_a_VI': 34538, 'cbl_b_VI': 20311, 'cbl_a_VIIIa': 19089, 'cbl_b_VIIIa': 9686, 'cbl_a_VIIIb': 17066, 'cbl_b_VIIIb': 8046, 'thal': 12295, 'VPL': 786, 'pulvinar': 4501, '_left': 3610516, '_right': 3570840, 'medulla': 4532}
medulla z -72 -48 bs50 z [-67  -1] medulla outside bs50 above its bottom [ 96  98 116 118 127  90  37  16   1   0   0   0   0   0   0   0   0   0
   0   0   0   0   0   0   0   0   0   0   0   0] [ 96  98 116 118 127 125 146 167 180 196 214 227 254 262 272 281 291 302
 265 229 198 165 120  61  22   0   0   0   0   0]
                0       1
sub        sub-11  sub-11
stim           RF      RF
run             1       2
voxels     111346  111541
vols          225     225
bbr_start   0.848   0.821
bbr         0.764    0.76
tcorr-1     0.707   0.703
tcorr+0     0.734   0.731
tcorr+1     0.794   0.796
rot         0.583   1.015
trans       0.328   0.696
bs_vox       1920    1920
bs_all       1920    1920
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/reddy-2024; python3 - <<'E'
s=open('sensory.py').read()
s=s.replace('''            out["t2s"].append((st, run, to_mni(ts.transpose(2, 1, 0), aff, A, f2t, A["fix"], tmp).astype(np.float16)))''','''            out["t2s"].append((st, run, to_mni(ts.transpose(2, 1, 0), aff, A, f2t, A["fix"], tmp)[keep].astype(np.float32)))''')
s=s.replace('''            out["maps"][st] = (q(bm), q(tmn))''','''            out["maps"][st] = (q(bm)[keep], q(tmn)[keep])''')
s=s.replace('''    tpl, ta, tm = work["tpl"], work["aff"], work["brain"]
''','''    tpl, ta, tm, keep = work["tpl"], work["aff"], work["brain"], work["keep"]
''')
s=s.replace('''    """Everything computed from one subject's recordings. `work` holds the template, and the brainstem mask."""''','''    """Everything computed from one subject's recordings. `work` holds the template, its brain mask, the voxels to
    return (`keep`), the brainstem mask extended down, and the regions to move to functional space."""''')
s=s.replace('''def _sim(a):''','''def workspace(R, aff):
    """What the subject runs need from the template and the atlases."""
    tpl, ta = template("T1w"); tm, _ = template("desc-brain_mask")
    assert np.allclose(ta, aff)
    tm = tm > 0
    bsx = R["brainstem50"] | R["medulla"]
    reg = {k: R[k] for k in ("S1", "M1", "S2", "thal", "HOthal", "putamen", "medulla", "insula")}
    reg["brainstem"] = bsx
    for v in "ab":
        reg["cbl_" + v] = np.any([R[f"cbl_{v}_{n}"] for n in ("I-IV", "V", "VI", "VIIIa", "VIIIb")], 0)
    x = apply_affine(aff, np.c_[np.arange(tpl.shape[0]), np.zeros((tpl.shape[0], 2))])[:, 0]
    return dict(tpl=tpl, aff=ta, brain=tm, keep=tm | bsx, brainstem=bsx, regions=reg,
                x=np.ascontiguousarray(np.broadcast_to(x[:, None, None], tpl.shape).astype(np.float32)))


def _sim(a):''')
open('sensory.py','w').write(s)
E
cd $TMPDIR/w; cat > full.py <<'E'
import sensory as S,pickle,time
if __name__=="__main__":
    t=time.time();R,aff=S.atlases();w=S.workspace(R,aff);pickle.dump((R,aff,w),open("work.pkl","wb"));del R
    order=[f"sub-{i:02d}" for i in (6,7,8,9,10,1,2,3,4,5,11,12,13,14,15)]
    for r in S.run_subjects(order,w): pickle.dump(r,open(f"res_{r['sub']}.pkl","wb")); print(r["sub"],r["time"],round(r["rss"],2),round(r["t1_corr"],3),round(time.time()-t),flush=True)
E
cat > syn.py <<'E'
import sensory as S,numpy as np,time
from scipy import stats,signal
rng=np.random.default_rng(0)
# gls: recover ARMA(1,1), calibrated t, against statsmodels-like dense GLS
n=225;X=S.design([S.task(S.pd.DataFrame(dict(onset=np.arange(12)*40+30.,duration=20.)))],[np.cumsum(rng.normal(size=(n,6)),0)],[rng.normal(size=(n,20))])
V=20000;a,b=.6,-.3;e=rng.normal(size=(n+100,V));x=signal.lfilter([1,b],[1,-a],e,axis=0)[100:].astype(np.float32)+100
g=S.gls(x,X);print("ab",g["ab"].mean(0)/10,"t sd",g["t"].std(),"theory",np.sqrt(g["dof"]/(g["dof"]-2)),"fp",(stats.t.sf(g["t"],g["dof"])<.001).mean())
i,j=g["ab"][0]/10;k=np.arange(n);lam=(j+i)*(1+i*j)/(1+2*i*j+j*j);r=np.where(k==0,1,lam*i**np.maximum(k-1,0));import scipy.linalg as L
C=L.toeplitz(r);Ci=np.linalg.inv(C);B=np.linalg.solve(X.T@Ci@X,X.T@Ci@x[:,0]);res=x[:,0]-X@B;s2=res@Ci@res/(n-X.shape[1]);print("dense",B[0],B[0]/np.sqrt(s2*np.linalg.inv(X.T@Ci@X)[0,0]),"gls",g["beta"][0],g["t"][0])
# mema null and effect
N=200000;v=rng.chisquare(20,size=(10,N))/20*.04;y=rng.normal(size=(10,N))*np.sqrt(v+.05);m=np.ones(N,bool)
t=time.time();bm,tm=S.mema(list(y),list(y/np.sqrt(v)),m);print("mema null fp@.001",(tm>stats.t.isf(.001,9)).mean(),"fp@.05",(tm>stats.t.isf(.05,9)).mean(),time.time()-t)
# tfce vs scipy on small volume
mask=np.zeros((14,14,14),bool);mask[2:12,2:12,2:12]=True;from scipy import ndimage
Y=[ndimage.gaussian_filter(rng.normal(size=mask.shape),1) for _ in range(10)];
for q in Y:q[4:7,4:7,4:7]+=.15
t=time.time();T,P=S.randomise(Y,mask);print("randomise",time.time()-t,T.max(),P.min(),(P<.05).sum())
idx=np.argwhere(mask);d=T.max()/100;E=np.zeros(mask.shape)
for k in range(1,100):
    lab,nl=ndimage.label((T>k*d)&mask);c=np.bincount(lab.ravel());c[0]=0;E+=np.sqrt(c)[lab]*(k*d)**2
num=-np.ones(np.add(mask.shape,2),np.int32);num[tuple((idx+1).T)]=np.arange(len(idx));nb=np.stack([num[tuple((idx+1+np.array(o)).T)] for o in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],1)
print("tfce max diff",np.abs(S._tfce(T[mask],nb,d)-E[mask]).max(),E.max())
print("hrf corr",np.corrcoef(S.hrf(.1,"spm"),S.hrf(.1,"fsl"))[0,1])
E
(v/bin/python syn.py > syn.log 2>&1)& (timeout 3600 v/bin/python full.py 2>&1 | grep -v Warn)  ; wait; cat syn.log; date -u
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(nb["metadata"],nb["nbformat"],nb["nbformat_minor"]); 
for c in nb["cells"][:7]+nb["cells"][-2:]: print("-----",c["cell_type"],c.get("id"),c["metadata"],"\n","".join(c["source"])[:1800])
E
sed -n 1,80p schemas/attempt*.json | head -5; ls schemas; grep -n "def check\|fail(\|err(" tools/entry.py | head -60
```

```
sub-08 {'anat': 201.73562479019165, 'all': 866.8655862808228} 3.59 0.78 914
sub-09 {'anat': 201.0851480960846, 'all': 838.0462260246277} 3.59 0.796 914

sub-01 {'anat': 198.46181464195251, 'all': 619.244948387146} 3.59 0.798 1625
sub-02 {'anat': 203.05459189414978, 'all': 655.7850704193115} 3.59 0.747 1625
sub-03 {'anat': 198.91344618797302, 'all': 627.6481838226318} 3.59 0.786 1625

sub-05 {'anat': 196.83098936080933, 'all': 612.6632237434387} 3.59 0.769 2152
sub-11 {'anat': 199.65388226509094, 'all': 430.53212904930115} 3.59 0.777 2152
sub-12 {'anat': 199.78769183158875, 'all': 448.49676036834717} 3.59 0.774 2152
sub-13 {'anat': 192.4791386127472, 'all': 401.5962646007538} 3.59 0.79 2374

sub-15 {'anat': 175.495121717453, 'all': 369.99189734458923} 3.59 0.75 2484




ab [ 0.53989  -0.241975] t sd 1.0574269 theory 1.0052219676213217 fp 0.00185
dense 0.10007359517579724 0.47470810631954785 gls 0.1000736 0.4747081
mema null fp@.001 0.0012 fp@.05 0.05305 5.24872899055481
[... 5 more lines not kept]
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
----- markdown 55a2264c {} 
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

[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls res_*.pkl | wc -l; cat > qc.py <<'E'
import pickle,glob,numpy as np,pandas as pd
pd.set_option("display.width",250,"display.max_columns",50,"display.max_rows",100)
R=[pickle.load(open(f,"rb")) for f in sorted(glob.glob("res_*.pkl"))]
q=pd.concat([pd.DataFrame(r["qc"]) for r in R]);print(q.round(3).to_string())
t=pd.concat([pd.DataFrame(r["tsnr"]) for r in R]);print(t.drop(columns=["clock","sub","stim"]).describe().round(1).to_string())
c=pd.DataFrame(list(t.clock));print("clock peak per scan",c.idxmax(axis=1).value_counts().to_dict());print(c.median().round(2).to_dict()); print(t[c.idxmax(axis=1).abs().values>6][["sub","stim","run"]])
w=pd.concat([pd.DataFrame(r["warp"]) for r in R]);p=w.pivot_table(index=["sub","run"],columns=["image","alpha"],values="cost")
for im in("deposited","echo 2"): print(im,p[im].mean().round(4).to_dict(),p[im].idxmin(axis=1).value_counts().to_dict())
print("echo2 -1<+1:",(p["echo 2"][-1]<p["echo 2"][1]).sum(),"-1<0",(p["echo 2"][-1]<p["echo 2"][0]).sum(),len(p))
s=pd.concat([pd.DataFrame(r["smooth"]) for r in R]);print(s.groupby("stim").mean(numeric_only=True).round(3).to_string())
for r in R: print(r["sub"],round(r["t1_corr"],3),{k:([round(x,3) for x in v["run2_corr"]],round(v["run2_refine"],2),v["dof"],v["npar"]) for k,v in r["native"].items()})
E
v/bin/python qc.py
```

```
15
      sub stim  run  voxels  vols  bbr_start    bbr  tcorr-1  tcorr+0  tcorr+1    rot  trans  bs_vox  bs_all  shift99  sb_own  seconds
0  sub-01   RH    1  108344   225      0.867  0.811    0.631    0.669    0.731  0.307  0.351    1736    1736    3.349   0.648   94.160
1  sub-01   RH    2  108549   225      0.888  0.813    0.656    0.697    0.772  0.735  0.412    1723    1723    3.386   0.623   89.543
2  sub-01   LH    1  107723   225      0.882  0.810    0.624    0.665    0.728  0.396  0.359    1737    1737    3.471   0.592   66.985
3  sub-01   LH    2  108768   225      0.882  0.813    0.636    0.674    0.744  0.515  0.326    1723    1723    3.531   0.642   66.809
0  sub-02   RH    1  133777   225      0.790  0.774    0.682    0.704    0.760  0.408  0.354    2181    2181    2.974   0.693   95.397
1  sub-02   RH    2  134410   225      0.787  0.758    0.756    0.788    0.836  0.731  0.900    2221    2221    2.931   0.688   95.804
2  sub-02   LH    1  133716   225      0.815  0.773    0.699    0.724    0.785  0.446  0.439    2165    2165    2.974   0.711   70.672
3  sub-02   LH    2  140632   225      0.782  0.753    0.705    0.737    0.786  1.031  0.221    2209    2209    2.901   0.803   73.283
0  sub-03   RH    1  117274   225      0.883  0.846    0.724    0.760    0.809  2.407  0.897    1717    1717    3.566   0.678   86.459
1  sub-03   RH    2  120924   225      0.877  0.854    0.740    0.777    0.822  1.874  1.198    1723    1723    3.537   0.711   93.727
2  sub-03   LH    1  117030   225      0.871  0.844    0.722    0.757    0.808  1.842  0.769    1703    1703    3.567   0.656   61.348
3  sub-03   LH    2  119888   225      0.883  0.865    0.767    0.803    0.845  1.972  2.265    1733    1733    2.978   0.750   75.448
0  sub-04   RH    1  118067   225      0.757  0.735    0.705    0.729    0.771  0.875  0.607    1912    1912    2.833   0.726   92.952
1  sub-04   RH    2  117518   225      0.742  0.729    0.699    0.733    0.767  0.868  0.508    1908    190
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > grp.py <<'E'
import sensory as S,pickle,glob,numpy as np,pandas as pd,time,zlib
from scipy import stats
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    AT,aff,w=pickle.load(open("work.pkl","rb"));R={f[4:10]:pickle.load(open(f,"rb")) for f in sorted(glob.glob("res_*.pkl"))}
    keep,tm=w["keep"],w["brain"];vol=lambda v:S._fill(keep,v)
    t=time.time();G={}
    for st in S.STIMS:
        B=[vol(R[s]["maps"][st][0]) for s in S.SUBJECTS[st]];T=[vol(R[s]["maps"][st][1]) for s in S.SUBJECTS[st]]
        b,z=S.mema(B,T,tm);_,z2=S.mema(B,T,tm,None);print(st,"mema",round(time.time()-t),"tmax",z.max(),(z>stats.t.isf(.001,9)).sum(),(z2>stats.t.isf(.001,9)).sum())
        rt,rp=S.randomise(B,AT["medulla"]);print("  randomise",round(time.time()-t),rt.max(),rp.min(),(rp<.05).sum());G[st]=dict(b=b,t=z,t2=z2,rt=rt,rp=rp)
    D=[vol(R[s]["maps"]["RH"][0]-R[s]["maps"]["LH"][0]) for s in S.HAND]
    Y=np.stack([d[tm] for d in D]);p=Y.mean(0)/(Y.std(0,ddof=1)/np.sqrt(10)+1e-12);G["pair"]=S._fill(tm,p)
    for nm,sg in(("R-L",1),("L-R",-1)):
        rt,rp=S.randomise([sg*d for d in D],AT["medulla"]);G[nm]=dict(rt=rt,rp=rp);print(nm,rt.max(),rp.min(),(rp<.05).sum())
    sm=pd.concat([pd.DataFrame(r["smooth"]) for r in R.values()]).mean(numeric_only=True)
    K=[("acf",sm.native_a,sm.native_b,sm.native_c),("fwhm",sm.native_fwhm),("acf",sm.mni_a,sm.mni_b,sm.mni_c),("fwhm",sm.mni_fwhm)]
    seed=zlib.crc32(b"reddy-2024/s1-contralateral");t=time.time()
    with ProcessPoolExecutor(4) as ex: M=np.concatenate(list(ex.map(S._sim,[(tm,K,.001,50,(seed,i)) for i in range(4)])),1)
    print("clustsim 200 it",time.time()-t);print([[S.extent(M[k,:,j]) for j in range(3)] for k in range(4)])
    G["K"]=K;G["M"]=M;pickle.dump(G,open("grp.pkl","wb"))
E
v/bin/python grp.py;date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/grp.py", line 10, in <module>
    b,z=S.mema(B,T,tm);_,z2=S.mema(B,T,tm,None);print(st,"mema",round(time.time()-t),"tmax",z.max(),(z>stats.t.isf(.001,9)).sum(),(z2>stats.t.isf(.001,9)).sum())
                            ^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/sensory.py", line 790, in mema
    r = _mema(Y, V, need)
        ^^^^^^^^^^^^^^^^^
ZeroDivisionError: division by zero
Sat Jan  2 03:48:52 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i '/^def _mema1\|^def _mema(/{x;s/.*//;x}' sensory.py; python3 - <<'E'
p='entries/reddy-2024/sensory.py'
s=open(p).read()
for f in("_mema1(y, v)","_mema(Y, V, need)"): s=s.replace("@nb.njit(cache=True)\ndef "+f,"@nb.njit(cache=True, error_model=\"numpy\")\ndef "+f)
open(p,"w").write(s)
E
ls -la sensory.py; v/bin/python grp.py;date -u
```

```
-rw-r--r-- 1 runner runner 52212 Jan  2 03:48 sensory.py
Traceback (most recent call last):
  File "/tmp/claude-1001/w/grp.py", line 10, in <module>
    b,z=S.mema(B,T,tm);_,z2=S.mema(B,T,tm,None);print(st,"mema",round(time.time()-t),"tmax",z.max(),(z>stats.t.isf(.001,9)).sum(),(z2>stats.t.isf(.001,9)).sum())
                            ^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/sensory.py", line 790, in mema
    r = _mema(Y, V, need)
        ^^^^^^^^^^^^^^^^^
ZeroDivisionError: division by zero
Sat Jan  2 03:49:15 UTC 2027
Shell cwd was reset to
```

**Agent**

My `sed -i` had turned the symlink into a stale copy, so the fix wasn't picked up. Relinking and rerunning.

**Agent calls Bash**

```bash
cd $TMPDIR/w; ln -sf entries/reddy-2024/sensory.py sensory.py; grep -c 'error_model' sensory.py; v/bin/python grp.py;date -u
```

```
Exit code 143
Command timed out after 1h 0m 0s
2
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; python3 - <<'E'
p='entries/reddy-2024/sensory.py'
s=open(p).read()
old='''            while tau2 + adj < 0:
                adj /= 2
'''
assert old in s
s=s.replace(old,'''            if not np.isfinite(adj):
                ok = False; break
            if tau2 < 1e-12 and adj < 0:                      # the limit of halving the step at the bound
                adj = 0.0
            while tau2 + adj < 0:
                adj /= 2
''')
open(p,"w").write(s)
E
timeout 240 v/bin/python grp.py;date -u
```

```
Sat Jan  2 04:49:28 UTC 2027
RH mema 33 tmax 13.13107 11333 14963
  randomise 35 8.02622097146557 0.0029296875 251
LH mema 64 tmax 20.475992 14928 18244
  randomise 64 10.812863195582976 0.0029296875 60
RF mema 93 tmax 17.559406 6290 8525
  randomise 95 6.914384552609156 0.0107421875 37
R-L 6.865337944637585 0.00390625 119
L-R 9.790882213173475 0.001953125 10
clustsim 200 it 49.901729106903076
[[56, 57, 60], [51, 51, 51], [170, 177, 177], [86, 86, 86]]
Sat Jan  2 04:51:57 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/reddy-2024; python3 - <<'E'
s=open('sensory.py').read()
s=s.replace('(-3, -2.5, -2, -1.5, -1, -0.5, 0, 0.5, 1)','(-3, -2, -1, 0, 1)').replace('(-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2)','(-2, -1, 0, 1, 2)')
s+='''

def _job(a):
    name, args = a
    return {"mema": mema, "randomise": randomise, "clustsim": clustsim}[name](*args)


def run_jobs(jobs, procs=4):
    """Group tests and noise simulations side by side; jobs are (name, arguments)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(procs, mp_context=mp.get_context("spawn")) as ex:
        return list(ex.map(_job, jobs))


class Maps:
    """Significant voxels of the whole-brain maps under each reading of the cluster settings (O4)."""
    SMOOTH = ("native ACF", "native FWHM", "MNI ACF", "MNI FWHM")

    def __init__(self, tmaps, mask, maxsizes, aff, tcrit):
        self.t, self.mask, self.aff, self.tcrit, self.M = tmaps, mask, aff, tcrit, maxsizes
        self.cache = {}

    def size(self, smooth=0, nn=1, seed=0):
        return extent(self.M[seed][smooth][:, nn - 1])

    def lab(self, key, r=(0, 1, 0)):
        k = (key, r[1], self.size(*r))
        if k not in self.cache:
            self.cache[k] = clusters(self.t[key], self.mask, self.tcrit, k[2], r[1]).astype(np.int16)
        return self.cache[k]

    def n(self, key, region, r=(0, 1, 0)):
        return int((self.lab(key, r)[region] > 0).sum())

    def pos(self, key, region, r=(0, 1, 0), within=None):
        return position(self.t[key], (self.lab(key, r) > 0) & region if within is None else within & region, self.aff)


def position(t, sel, aff):
    """MNI position of the selected voxels: center of mass, and the voxel with the highest t (None if empty)."""
    if not sel.any():
        return None
    ijk = np.argwhere(sel)
    return apply_affine(aff, ijk.mean(0)), apply_affine(aff, ijk[np.argmax(t[sel])])


READINGS = [(s, n, 0) for s in range(4) for n in (1, 2, 3)]
'''
open('sensory.py','w').write(s)
E
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/build.py <<'PYEOF'
import json,sys,hashlib
cells=[]
def md(s): cells.append(("markdown",s.strip("\n"),[]))
def code(s,*tags): cells.append(("code",s.strip("\n"),list(tags)))
exec(open(__import__("os").environ["TMPDIR"]+"/w/cells.py").read())
nb=dict(nbformat=4,nbformat_minor=5,metadata=dict(kernelspec=dict(display_name="Python 3",language="python",name="python3")),cells=[])
for i,(k,s,t) in enumerate(cells):
    c=dict(cell_type=k,id=hashlib.sha1(f"{i}{k}".encode()).hexdigest()[:8],metadata=({"tags":t} if t else {}),source=s.splitlines(True))
    if k=="code": c.update(execution_count=None,outputs=[])
    nb["cells"].append(c)
json.dump(nb,open("entries/reddy-2024/reproduce_reddy_2024.ipynb","w"),indent=1)
PYEOF
cat > $TMPDIR/w/cells.py <<'PYEOF'
md("HEADER")
code('''
import time, zlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
import sensory as S

pd.set_option("display.width", 220); pd.set_option("display.max_columns", 60); pd.set_option("display.max_rows", 200)
COL = {"RH": "#D55E00", "LH": "#0072B2", "RF": "#009E73"}
NAME = {"RH": "right hand", "LH": "left hand", "RF": "right foot"}
started = time.time()
AT, aff = S.atlases()
W = S.workspace(AT, aff)
keep, brain = W["keep"], W["brain"]
L, Rt = AT["_left"], AT["_right"]
print("snapshot files:", len(S.files()), "; atlas region volumes (mm3):")
print({k: int(v.sum()) for k, v in AT.items() if not k.startswith("_")})
''')
code('''
order = [f"sub-{i:02d}" for i in (6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 11, 12, 13, 14, 15)]
SUB = {r["sub"]: r for r in S.run_subjects(order, W)}
SUB = {s: SUB[s] for s in S.ALL}
print(f"{len(SUB)} subjects in {(time.time() - started) / 60:.1f} min; seconds per subject:",
      {s: round(r["time"]["all"]) for s, r in SUB.items()})
''')
md('''
## Data check

Each check of the metadata against the values is stated under its output.
''')
code('''
part = S.tsv("participants.tsv")
print("participants:", len(part), part.sex.value_counts().to_dict(), f"age {part.age.mean():.1f} +/- {part.age.std():.1f}")
ev = {k: S.tsv(f"task-{v}_events.tsv") for k, v in S.STIMS.items()}
print("events: the three files are one file:", len({S.files()[f"task-{v}_events.tsv"]["id"] for v in S.STIMS.values()}) == 1,
      "; onsets", ev["RH"].onset.tolist(), "durations", ev["RH"].duration.unique().tolist())
qc = pd.concat([pd.DataFrame(r["qc"]) for r in SUB.values()], ignore_index=True)
ts = pd.concat([pd.DataFrame(r["tsnr"]) for r in SUB.values()], ignore_index=True)
print("scans per stimulus:", qc.groupby("stim").sub.agg(["count", "nunique"]).to_dict("index"), "; total", len(qc))
print("volumes of every combined series:", qc.vols.unique())
print(qc.drop(columns=["vols"]).round(3).to_string(index=False))
ids = {}
for k, f in S.files().items():
    ids.setdefault(f["id"], []).append(k)
dup = [v for v in ids.values() if len(v) > 1 and any("nii" in x for x in v)]
print("image files stored twice (one file id):", len(dup), "pairs, all field maps:", all("fmap" in x for v in dup for x in v),
      "; subjects", sorted({v[0].split("/")[0] for v in dup}))
print("bold or combined series stored twice:", sum("bold" in v[0] or "desc-oc" in v[0] for v in dup))
''', "sanity")
code('''
# Clock: does the response follow the events? Median t of responding voxels (chosen in the first half of a run,
# tested in the second half) against a shift of the events.
ck = pd.DataFrame(list(ts.clock)); ck.columns = [int(c) for c in ck.columns]
best = ck.idxmax(axis=1)
print("best shift (s), scans:", best.value_counts().sort_index().to_dict())
print("median t by shift:", ck.median().round(2).to_dict())
far = best.abs() > 4
print("scans with a best shift beyond 4 s:"); print(ts[far][["sub", "stim", "run"]].assign(best=best[far], t_at_0=ck[0][far].round(2)).to_string(index=False))
r2 = pd.DataFrame([dict(sub=s, stim=k, same_voxels=v["run2_corr"][0], through_T1=v["run2_corr"][1], refined=v["run2_corr"][2],
                        refine_mm=v["run2_refine"], dof=v["dof"], regressors=v["npar"]) for s, r in SUB.items() for k, v in r["native"].items()])
print("\\nRun 1 and run 2 of the combined series, correlation of their mean images:"); print(r2.round(3).to_string(index=False))
h1, h2 = S.hrf(0.1, "spm"), S.hrf(0.1, "fsl")
x1, x2 = S.task(ev["RH"], "spm"), S.task(ev["RH"], "fsl")
print(f"\\nO2: SPM and FSL double gamma, correlation of the functions {np.corrcoef(h1, h2)[0, 1]:.6f}, of the regressors {np.corrcoef(x1, x2)[0, 1]:.6f}")
z = np.flatnonzero(AT["medulla"].any((0, 1))) - 72
print("medulla mask of the dataset: voxels", int(AT["medulla"].sum()), "z from", z.min(), "to", z.max(), "; inside the 50% brainstem from z = -64 up:",
      bool((~AT["medulla"] | AT["brainstem50"])[:, :, 9:].all()))
fig, ax = plt.subplots(1, 2, figsize=(11, 3.4))
ax[0].plot(ck.columns, ck.T, color="0.8", lw=0.7); ax[0].plot(ck.columns, ck.median(), color="k", lw=2, label="median of 60 scans")
ax[0].axvline(0, color=COL["RH"], ls="--", label="stored onsets"); ax[0].legend()
ax[0].set(title="Response of task voxels against a shift of the events", xlabel="shift of the events (s)", ylabel="median t, second half of run")
ax[1].plot(r2.same_voxels, r2.refined, "o", mfc="none", color="k"); ax[1].plot([0, 1], [0, 1], "k:", lw=0.8)
ax[1].set(title="Mean images of runs 1 and 2, before and after registration", xlabel="correlation, same voxels", ylabel="correlation, registered", xlim=(0, 1), ylim=(0, 1))
plt.tight_layout(); plt.show()
''', "sanity")
md("SANITYTEXT")
code('''
# finding: which direction of distortion correction do the deposited combined images carry, and which does the anatomy support?
# alpha is an extra shift along the phase-encoding axis in units of the field map's shift. The cost is that of boundary-based
# registration to the T1 (lower is better). sign "+1" is the direction of fugue's default (unwarpdir y); BIDS says "j-".
wp = pd.concat([pd.DataFrame(r["warp"]) for r in SUB.values()], ignore_index=True)
pv = wp.pivot_table(index=["sub", "run"], columns=["image", "alpha"], values="cost")
d, e = pv["deposited"], pv["echo 2"]
print("volume-by-volume correlation of corrected echo 2 with the deposited series, mean over 60 scans:",
      {c: round(qc[c].mean(), 3) for c in ("tcorr-1", "tcorr+0", "tcorr+1")}, "; highest for +1 in", int((qc["tcorr+1"] > qc[["tcorr-1", "tcorr+0"]].max(axis=1)).sum()), "of 60")
print("sessions:", len(pv))
print("mean cost, deposited image against extra shift:", d.mean().round(4).to_dict(), "; best:", d.idxmin(axis=1).value_counts().to_dict())
print("mean cost, uncorrected echo 2 against shift:", e.mean().round(4).to_dict(), "; best:", e.idxmin(axis=1).value_counts().to_dict())
print("uncorrected echo 2: -1 fits better than +1 in", int((e[-1] < e[1]).sum()), "sessions, no shift better than +1 in", int((e[0] < e[1]).sum()))
print("99th percentile of the absolute shift in the brain (voxels of 1.73 mm):", round(qc.shift99.median(), 2), "range", qc.shift99.min().round(2), qc.shift99.max().round(2))
fig, ax = plt.subplots(1, 2, figsize=(11, 3.4), sharey=True)
for a, q, ttl, right in ((ax[0], d, "Deposited combined image", "where a correct image would be lowest"), (ax[1], e, "Uncorrected echo 2", "sign of the deposited correction")):
    a.plot(q.columns, q.sub(q.mean(axis=1), axis=0).T, color="0.8", lw=0.7); a.plot(q.columns, q.sub(q.mean(axis=1), axis=0).mean(), "k-o", lw=2, label="mean of 30 sessions")
    a.axvline(0 if a is ax[0] else 1, color=COL["RH"], ls="--", label=right); a.legend(fontsize=8)
    a.set(title=ttl, xlabel="extra shift (multiples of the field-map shift)")
ax[0].set_ylabel("boundary cost, less session mean"); plt.tight_layout(); plt.show()
''', "finding-distortion-direction")
md("DISTORTTEXT")
md('''
## Group maps

3dMEMA (M4), randomise (M5), the paired tests and the cluster sizes (O4), used by the sections below.
''')
code('''
vol = lambda v: S._fill(keep, v)
SEED = zlib.crc32(b"reddy-2024/s1-contralateral")
seeds = [SEED + k for k in (0, 1000, 2000, 3000, 4000)]
sm = pd.concat([pd.DataFrame(r["smooth"]) for r in SUB.values()], ignore_index=True)
print("smoothness of the residuals, mean per stimulus (ACF a, b, c and Gaussian FWHM, mm):")
print(sm.groupby("stim").mean(numeric_only=True).round(3).to_string())
m_ = sm.mean(numeric_only=True)
K = [("acf", m_.native_a, m_.native_b, m_.native_c), ("fwhm", m_.native_fwhm), ("acf", m_.mni_a, m_.mni_b, m_.mni_c), ("fwhm", m_.mni_fwhm)]
B = {st: [vol(SUB[s]["maps"][st][0]) for s in S.SUBJECTS[st]] for st in S.STIMS}
T = {st: [vol(SUB[s]["maps"][st][1]) for s in S.SUBJECTS[st]] for st in S.STIMS}
diff = [a - b for a, b in zip(B["RH"], B["LH"])]
med = AT["medulla"]
zz = np.arange(med.shape[2]) - 72
top = med.copy(); top[:, :, zz > z.max() - 4] = False                    # top 4 mm lower
ext = med | (AT["brainstem50"] & ((zz > z.max() - 9) & (zz <= z.max() + 4))[None, None, :])  # 4 mm higher, with the full brainstem section
jobs = [("mema", (B[s], T[s], brain)) for s in S.STIMS] + [("mema", (B[s], T[s], brain, None)) for s in S.STIMS]
jobs += [("randomise", (B[s], k)) for k in (med, top, ext) for s in S.STIMS]
jobs += [("randomise", ([q * x for x in diff], med)) for q in (1, -1)]
jobs += [("clustsim", (brain, K, 0.001, 50, (sd, p))) for sd in seeds for p in range(4)]
t0 = time.time(); J = S.run_jobs(jobs); print(f"group tests in {(time.time() - t0) / 60:.1f} min")
GB = {s: J[i][0] for i, s in enumerate(S.STIMS)}; GT = {s: J[i][1] for i, s in enumerate(S.STIMS)}
GTall = {s: J[3 + i][1] for i, s in enumerate(S.STIMS)}
RM = {(m, s): J[6 + 3 * k + i] for k, m in enumerate(("mask", "top -4 mm", "top +4 mm")) for i, s in enumerate(S.STIMS)}
RP = {"R-L": J[15], "L-R": J[16]}
MX = [np.concatenate(J[17 + 4 * k: 21 + 4 * k], 1) for k in range(5)]
tc = stats.t.isf(0.001, 9)
Y = np.stack([x[brain] for x in diff]); pt = S._fill(brain, Y.mean(0) / np.maximum(Y.std(0, ddof=1) / np.sqrt(10), 1e-9))
GT["R-L"], GT["L-R"] = pt, -pt
GM = S.Maps(GT, brain, MX, aff, tc)
print(f"threshold t > {tc:.3f} (right-sided p < 0.001, df 9)")
print("smallest significant cluster (1 mm voxels), by seed (rows) and reading (smoothness, neighbours 1 to 3):")
print(pd.DataFrame([[GM.size(a, n, k) for a in range(4) for n in (1, 2, 3)] for k in range(5)], index=seeds,
                   columns=[f"{S.Maps.SMOOTH[a]} NN{n}" for a in range(4) for n in (1, 2, 3)]).to_string())
print("significant voxels (main reading: native ACF, faces):", {k: int((GM.lab(k) > 0).sum()) for k in GT}, "; voxels above the threshold before clustering:", {k: int((GT[k] > tc).sum()) for k in GT})

def judge(f, seeds_too=True, show=True):
    """Apply a criterion under the 12 readings of O4 and, for the main one, under five seeds."""
    by = {r: f(r) for r in S.READINGS}
    sd = [f((0, 1, k)) for k in range(5)]
    c = pd.Series(list(by.values())).value_counts().to_dict()
    print(f"OUTCOME main reading: {by[(0, 1, 0)]} | 12 cluster readings: {c} | five seeds: {pd.Series(sd).value_counts().to_dict()}")
    if show and len(c) > 1:
        print("  by reading:", {f"{S.Maps.SMOOTH[a]} NN{n} (k={GM.size(a, n)})": v for (a, n, _), v in by.items()})
    return by[(0, 1, 0)]

def table(rows, regions):
    """Significant voxels per stimulus, region and side (main reading, then the strictest)."""
    strict = max(S.READINGS, key=lambda r: GM.size(*r))
    print(pd.DataFrame([dict(map=k, region=g, left=GM.n(k, AT[g] & L), right=GM.n(k, AT[g] & Rt), left_strict=GM.n(k, AT[g] & L, strict),
                             right_strict=GM.n(k, AT[g] & Rt, strict), tmax_left=GT[k][AT[g] & L].max(), tmax_right=GT[k][AT[g] & Rt].max())
                        for k in rows for g in regions]).round(2).to_string(index=False))

def show(keys, slices, regions, title, thr=None):
    """t maps (significant voxels in color) with atlas outlines. slices: list of (axis, mm)."""
    fig, ax = plt.subplots(len(keys), len(slices), figsize=(2.9 * len(slices), 2.9 * len(keys)), squeeze=False)
    for i, k in enumerate(keys):
        sig = GM.lab(k) > 0 if thr is None or thr.get(k) is None else (GT[k] > thr[k]) & brain
        for j, (a, mm) in enumerate(slices):
            n = int(round(mm - aff[a, 3])); cut = lambda v: np.take(v, n, a).T
            o = [q for q in range(3) if q != a]; E = [aff[o[0], 3], aff[o[0], 3] + W["tpl"].shape[o[0]], aff[o[1], 3], aff[o[1], 3] + W["tpl"].shape[o[1]]]
            ax[i, j].imshow(cut(W["tpl"]), origin="lower", cmap="gray", extent=E)
            m = np.ma.array(cut(GT[k]), mask=~cut(sig)); h = ax[i, j].imshow(m, origin="lower", cmap="autumn", vmin=4, vmax=10, extent=E)
            for g, c in zip(regions, ("cyan", "lime", "magenta", "white")):
                if cut(AT[g]).any():
                    ax[i, j].contour(cut(AT[g]).astype(float), levels=[0.5], colors=c, linewidths=0.8, extent=E)
            ax[i, j].set_title(f"{NAME.get(k, k)}, {'xyz'[a]} = {mm}", fontsize=9); ax[i, j].tick_params(labelsize=6)
    fig.suptitle(title + "  (outlines: " + ", ".join(f"{g} {c}" for g, c in zip(regions, ("cyan", "green", "magenta", "white"))) + ")", fontsize=10)
    fig.colorbar(h, ax=ax, shrink=0.7, label="t (df 9)"); plt.show()

def far(p): return None if p is None else [np.round(q, 1).tolist() for q in p]
CON = {"RH": L, "LH": Rt, "RF": L}; IPS = {"RH": Rt, "LH": L, "RF": Rt}
''')
md('## Claims\n\n### s1-contralateral\n\n> significant group-level cortical activation was found in the contralateral S1 for all sensory stimuli')
code('''
table(S.STIMS, ["S1", "S1all"])
def f(r, g="S1all"):
    k = sum(GM.n(s, AT[g] & CON[s], r) > 0 for s in S.STIMS)
    return {3: "reproduced", 0: "not reproduced"}.get(k, "partially reproduced")
judge(f)
print("t over subjects at the group peak in the contralateral gyrus (beta, % signal change, per subject):")
for s in S.STIMS:
    g = AT["S1all"] & CON[s]; i = np.unravel_index(np.argmax(np.where(g, GT[s], -99)), g.shape)
    print(" ", NAME[s], "peak MNI", S.apply_affine(aff, i).astype(int).tolist(), f"t = {GT[s][i]:.1f}; betas", [round(float(b[i]), 2) for b in B[s]])
print("with 3dMEMA as coded (voxels missing in more than 25% of subjects kept), voxels above t threshold:", {s: int((GTall[s] > tc).sum()) for s in S.STIMS})
show(["RH", "LH", "RF"], [(2, 62), (2, 55), (0, -6), (0, -40), (0, 40)], ["S1", "M1"], "Significant voxels in the pre- and postcentral gyri")
''', "claim:s1-contralateral")
md("R:s1-contralateral")
md('### s1-somatotopy\n\n> Right-foot activity was located next to the inter-hemispheric fissure, with right-hand activity found laterally, aligning with the respective regions of the sensory homunculus')
code('''
def split_hand(region, r, cut=10):
    """Right-hand voxels in a left region without clusters of the hand at the fissure: clusters apart from the lateral
    (largest in the region) cluster that reach within `cut` mm of the midline."""
    lab = GM.lab("RH", r); c = np.bincount(lab[region])[1:]
    if not c.any(): return np.zeros_like(region), np.zeros_like(region)
    main = 1 + np.argmax(c)
    near = np.broadcast_to((np.abs(np.arange(182) * aff[0, 0] + aff[0, 3]) <= cut)[:, None, None], region.shape)
    drop = [q for q in np.unique(lab[region & near]) if q and q != main]
    d = np.isin(lab, drop)
    return (lab > 0) & ~d, d
def f(r, g="S1all", full=False):
    lat, fis = split_hand(AT[g] & L, r)
    h, ft = GM.pos("RH", AT[g] & L, r, lat), GM.pos("RF", AT[g] & L, r)
    if full: return h, ft, GM.pos("RH", AT[g] & L, r), int((fis & AT[g] & L).sum())
    if h is None or ft is None: return "not reproduced"
    return "reproduced" if all(abs(b[0]) < abs(a[0]) for a, b in zip(h, ft)) else "not reproduced"
h, ft, hall, nf = f((0, 1, 0), full=True)
print("left postcentral gyrus, MNI position (center of mass, peak): right hand", far(h), "; right foot", far(ft), "; right hand with its fissure cluster", far(hall), f"({nf} voxels left out)")
print("distance from the midline (mm), center of mass and peak: hand", [round(abs(float(q[0])), 1) for q in h], "foot", [round(abs(float(q[0])), 1) for q in ft])
judge(f)
xs = np.abs(aff[0, 3] + aff[0, 0] * np.argwhere((GM.lab("RH") > 0) & AT["S1all"] & L)[:, 0]); xf = np.abs(aff[0, 3] + aff[0, 0] * np.argwhere((GM.lab("RF") > 0) & AT["S1all"] & L)[:, 0])
fig, ax = plt.subplots(figsize=(6, 3)); bins = np.arange(0, 72, 3)
ax.hist(xs, bins, color=COL["RH"], alpha=0.6, label="right hand"); ax.hist(xf, bins, color=COL["RF"], alpha=0.6, label="right foot")
ax.set(title="Left S1: distance of significant voxels from the midline", xlabel="distance from the midline (mm)", ylabel="voxels (1 mm)"); ax.legend(); plt.show()
''', "claim:s1-somatotopy")
md("R:s1-somatotopy")
md('### s2-activation\n\n> Secondary somatosensory cortex (S2) activity was also seen for all stimuli; hand stimuli demonstrated bilateral activity, and the foot stimulus demonstrated only contralateral activity')
code('''
table(S.STIMS, ["S2", "S2sum"])
def f(r, g="S2"):
    n = {s: (GM.n(s, AT[g] & L, r), GM.n(s, AT[g] & Rt, r)) for s in S.STIMS}
    if min(n["RH"]) > 0 and min(n["LH"]) > 0 and n["RF"][0] > 0 and n["RF"][1] == 0: return "reproduced"
    return "partially reproduced" if n["RH"][0] and n["LH"][1] and n["RF"][0] else "not reproduced"
print("each OP area at 50%:"); judge(f)
print("sum of the four OP areas at 50%:"); judge(lambda r: f(r, "S2sum"))
show(["RH", "LH", "RF"], [(2, 16), (2, 20), (1, -24), (1, -18)], ["S2sum", "S2"], "Significant voxels and S2")
''', "claim:s2-activation")
md("R:s2-activation")
md('### s2-somatotopy\n\n> Foot activation was observed medial to hand activation in S2')
code('''
def f(r, g="S2", full=False):
    h, ft = GM.pos("RH", AT[g] & L, r), GM.pos("RF", AT[g] & L, r)
    if full: return h, ft
    if h is None or ft is None: return "not reproduced"
    k = [abs(b[0]) < abs(a[0]) for a, b in zip(h, ft)]
    return "reproduced" if all(k) else "not reproduced"
for g in ("S2", "S2sum"):
    h, ft = f((0, 1, 0), g, True); print(g, "MNI (center of mass, peak): right hand", far(h), "; right foot", far(ft)); judge(lambda r: f(r, g))
fig, ax = plt.subplots(figsize=(5, 3.6))
for s in ("RH", "RF"):
    q = S.apply_affine(aff, np.argwhere((GM.lab(s) > 0) & AT["S2sum"] & L)); ax.plot(q[:, 0] , q[:, 2], ".", ms=3, color=COL[s], alpha=0.4, label=NAME[s])
ax.set(title="Left S2: significant voxels, all y (medial is right)", xlabel="MNI x (mm)", ylabel="MNI z (mm)"); ax.legend(); plt.show()
''', "claim:s2-somatotopy")
md("R:s2-somatotopy")
md('### right-hand-fissure-cluster\n\n> For the right-hand task, a small region of activation was also seen next to the inter-hemispheric fissure')
code('''
xa = np.abs(np.arange(182) * aff[0, 0] + aff[0, 3])
def f(r, cut=10, full=False):
    g = (AT["S1all"] | AT["M1all"]) & L; near = g & np.broadcast_to((xa <= cut)[:, None, None], g.shape)
    lab = GM.lab("RH", r); lateral = np.bincount(lab[g & ~np.broadcast_to((xa <= 20)[:, None, None], g.shape)], minlength=2)[1:]
    main = 1 + np.argmax(lateral) if lateral.any() else -1
    q = {int(c): int((lab[near] == c).sum()) for c in np.unique(lab[near]) if c}
    if full: return q, main, {c: int((lab == c).sum()) for c in q}, {c: int(((lab == c) & (GM.lab("RF", r) > 0)).sum()) for c in q}, near
    return "reproduced" if any(c != main for c in q) else "partially reproduced" if q else "not reproduced"
for cut in (5, 10, 15):
    q, main, size, ov, near = f((0, 1, 0), cut, True)
    print(f"within {cut} mm: clusters with voxels there {q}; lateral hand cluster is {main}; cluster sizes {size}; voxels shared with the right-foot map {ov}")
    print("   highest t there", round(float(GT["RH"][near].max()), 2), "at", S.apply_affine(aff, np.unravel_index(np.argmax(np.where(near, GT["RH"], -99)), near.shape)).tolist(), "; voxels above p < 0.001", int((GT["RH"][near] > tc).sum())); judge(lambda r: f(r, cut))
show(["RH", "RF"], [(0, -4), (0, -8), (2, 66), (2, 58)], ["S1", "M1"], "Medial wall")
''', "claim:right-hand-fissure-cluster")
md("R:right-hand-fissure-cluster")
md('### m1-contralateral\n\n> all stimuli had significant activation in the contralateral primary motor cortex (M1) in the precentral gyrus')
code('''
table(S.STIMS, ["M1"])
def f(r):
    k = sum(GM.n(s, AT["M1"] & CON[s], r) > 0 for s in S.STIMS); return {3: "reproduced", 0: "not reproduced"}.get(k, "partially reproduced")
judge(f)
fig, ax = plt.subplots(figsize=(6, 2.8)); w = 0.35
for i, (g, c) in enumerate((("M1", "#56B4E9"), ("S1", "#E69F00"))):
    ax.bar(np.arange(3) + i * w, [GM.n(s, AT[g] & CON[s]) for s in S.STIMS], w, color=c, label=g)
ax.set_xticks(np.arange(3) + w / 2, [NAME[s] for s in S.STIMS]); ax.set(ylabel="significant voxels (1 mm)", title="Contralateral precentral (M1) and postcentral (S1) gyri"); ax.legend(); plt.show()
''', "claim:m1-contralateral")
md("R:m1-contralateral")
md('### m1-somatotopy\n\n> Similar to somatosensory cortex activity, locations of M1 activity aligned with regions of the motor homunculus, just anterior to S1 activity')
code('''
def f(r, full=False):
    P = {}
    for s in S.STIMS:
        for g in ("M1", "S1"):
            w_ = split_hand((AT["S1all"] | AT["M1all"]) & L, r)[0] if s == "RH" else None
            P[s, g] = GM.pos(s, AT[g] & CON[s], r, w_)
    if full: return P
    if any(v is None for v in P.values()): return "not reproduced"
    ant = all(P[s, "M1"][k][1] > P[s, "S1"][k][1] for s in S.STIMS for k in (0, 1))
    med_ = all(abs(P["RF", "M1"][k][0]) < abs(P["RH", "M1"][k][0]) for k in (0, 1))
    return {2: "reproduced", 1: "partially reproduced", 0: "not reproduced"}[ant + med_]
P = f((0, 1, 0), True)
for (s, g), v in P.items(): print(f"{NAME[s]:11s} {g}: center of mass, peak (MNI)", far(v))
judge(f)
fig, ax = plt.subplots(figsize=(5.5, 3.6))
for (s, g), v in P.items():
    if v: ax.plot(*v[0][:2], "o" if g == "M1" else "s", color=COL[s], ms=9, label=f"{NAME[s]} {g}"); ax.plot(*v[1][:2], "o" if g == "M1" else "s", mfc="none", color=COL[s], ms=6)
ax.axvline(0, color="0.6", lw=0.8); ax.legend(fontsize=7, loc="center left", bbox_to_anchor=(1, 0.5)); ax.set(title="M1 (circles) and S1 (squares): filled center of mass, open peak", xlabel="MNI x (mm)", ylabel="MNI y (mm)"); plt.show()
''', "claim:m1-somatotopy")
md("R:m1-somatotopy")
md('### thalamus-hands\n\n> Both hand stimuli demonstrated significant activation in the contralateral thalamus, in a region roughly aligning with the pulvinar nucleus')
code('''
table(S.STIMS, ["thal", "pulvinar", "VPL", "HOthal"])
def f(r):
    q = [(GM.n(s, AT["pulvinar"] & CON[s], r), GM.n(s, AT["VPL"] & CON[s], r), GM.n(s, AT["thal"] & CON[s], r)) for s in ("RH", "LH")]
    if all(p > 0 and p > v for p, v, _ in q): return "reproduced"
    return "partially reproduced" if any(t_ for *_, t_ in q) else "not reproduced"
judge(f)
for s in ("RH", "LH"): print(NAME[s], "contralateral thalamus, center of mass and peak:", far(GM.pos(s, AT["thal"] & CON[s])))
show(["RH", "LH", "RF"], [(2, 2), (2, 6), (2, 10), (1, -24)], ["pulvinar", "VPL"], "Significant voxels and thalamic nuclei")
''', "claim:thalamus-hands")
md("R:thalamus-hands")
md('### thalamus-foot-subthreshold\n\n> While it did not pass the clustering threshold, the foot stimulus also showed activity in the contralateral thalamus, medial to the hand stimuli and aligning with the ventral posterolateral nucleus')
code('''
t5 = stats.t.isf(0.005, 9); low = (GT["RF"] > t5) & brain
def f(r):
    a, b = GM.n("RF", AT["thal"] & L, r) == 0, (low & AT["VPL"] & L).sum() > 0
    return "reproduced" if a and b else "partially reproduced" if b else "not reproduced"
print("right foot, voxels of a significant cluster in the left thalamus:", GM.n("RF", AT["thal"] & L), "; highest t in left thalamus", round(float(GT["RF"][AT["thal"] & L].max()), 2))
for nme, g in (("left VPL", AT["VPL"] & L), ("right VPL", AT["VPL"] & Rt), ("left thalamus", AT["thal"] & L), ("left pulvinar", AT["pulvinar"] & L), ("whole brain", brain)):
    print(f"  p < 0.005 (t > {t5:.2f}) in {nme}: {int((low & g).sum())} of {int(g.sum())} voxels ({100 * (low & g).sum() / g.sum():.2f}%)")
judge(f)
fig, ax = plt.subplots(figsize=(6, 3))
for g, c, n_ in ((AT["VPL"] & L, COL["RF"], "left VPL"), (AT["VPL"] & Rt, "0.5", "right VPL")):
    ax.hist(GT["RF"][g], np.arange(-4, 8, 0.4), histtype="step", lw=2, color=c, label=n_)
ax.axvline(t5, color="k", ls="--", label="p = 0.005"); ax.set(title="Right-foot t values in the ventral posterolateral nuclei", xlabel="t (df 9)", ylabel="voxels (1 mm)"); ax.legend(); plt.show()
''', "claim:thalamus-foot-subthreshold")
md("R:thalamus-foot-subthreshold")
md('### thalamus-hand-medial-to-foot\n\n> While right-foot activity aligned with the VPL when compared to the Saranathan thalamic atlas ... right-hand and left-hand activity were medial to the VPL')
code('''
def f(r, full=False):
    h = GM.pos("RH", AT["thal"] & L, r); ft = S.position(GT["RF"], low & AT["thal"] & L, aff)
    if full: return h, ft
    if h is None or ft is None: return "not reproduced"
    return "reproduced" if all(abs(a[0]) < abs(b[0]) for a, b in zip(h, ft)) else "not reproduced"
h, ft = f((0, 1, 0), True); print("left thalamus, center of mass and peak (MNI): right hand", far(h), "; right foot at p < 0.005", far(ft)); judge(f)
fig, ax = plt.subplots(figsize=(5, 3.6))
for s, m in (("RH", (GM.lab("RH") > 0) & AT["thal"] & L), ("RF", low & AT["thal"] & L)):
    q = S.apply_affine(aff, np.argwhere(m)); ax.plot(q[:, 0], q[:, 1], ".", ms=4, alpha=0.5, color=COL[s], label=NAME[s])
q = S.apply_affine(aff, np.argwhere(AT["VPL"] & L)); ax.plot(q[:, 0], q[:, 1], ",", color="0.7", zorder=0, label="VPL")
ax.set(title="Left thalamus: voxels of both maps (medial is right)", xlabel="MNI x (mm)", ylabel="MNI y (mm)"); ax.legend(); plt.show()
''', "claim:thalamus-hand-medial-to-foot")
md("R:thalamus-hand-medial-to-foot")
CB='''
LOB = ("I-IV", "V", "VI", "VIIIa", "VIIIb")
def lob(k, side, names, r, v): return sum(GM.n(k, AT[f"cbl_{v}_{n}"] & side, r) for n in names)
'''
md('### cerebellum-hands\n\n> Both hand stimuli demonstrated activity in the ipsilateral cerebellum, in lobules V/VI and VIIIa/b')
code(CB+'''
for v, ttl in (("a", "maximum-probability labels"), ("b", "each lobule at 50%")):
    print("O6", v, ttl); print(pd.DataFrame([dict(stimulus=NAME[s], side=sd, **{n: lob(s, m, (n,), (0, 1, 0), v) for n in LOB}) for s in S.STIMS for sd, m in (("left", L), ("right", Rt))]).to_string(index=False))
def f(r, v="a"):
    k = [lob(s, IPS[s], p, r, v) > 0 for s in ("RH", "LH") for p in (("V", "VI"), ("VIIIa", "VIIIb"))]
    return "reproduced" if all(k) else "partially reproduced" if any(k) else "not reproduced"
for v in "ab": print("O6", v); judge(lambda r: f(r, v))
show(["RH", "LH", "RF"], [(2, -20), (2, -48), (2, -54), (1, -52)], ["cbl_a_V", "cbl_a_VI", "cbl_a_VIIIa", "cbl_a_VIIIb"], "Cerebellum")
''', "claim:cerebellum-hands")
md("R:cerebellum-hands")
md('### cerebellum-foot\n\n> The foot stimulus demonstrated ipsilateral activity in lobules I to IV and VIIIb')
code('''
def f(r, v="a"):
    k = [lob("RF", Rt, (n,), r, v) > 0 for n in ("I-IV", "VIIIb")]
    return "reproduced" if all(k) else "partially reproduced" if any(k) else "not reproduced"
for v in "ab":
    print("O6", v, "right lobules, significant voxels:", {n: lob("RF", Rt, (n,), (0, 1, 0), v) for n in LOB}, "; highest t:", {n: round(float(GT["RF"][AT[f"cbl_{v}_{n}"] & Rt].max()), 1) for n in LOB}); judge(lambda r: f(r, v))
fig, ax = plt.subplots(figsize=(6, 2.8))
for i, sd in enumerate((Rt, L)): ax.bar(np.arange(5) + 0.35 * i, [lob("RF", sd, (n,), (0, 1, 0), "a") for n in LOB], 0.35, color=(COL["RF"], "0.6")[i], label=("right (ipsilateral)", "left")[i])
ax.set_xticks(np.arange(5) + 0.17, LOB); ax.set(title="Right foot: significant voxels per cerebellar lobule", ylabel="voxels (1 mm)"); ax.legend(); plt.show()
''', "claim:cerebellum-foot")
md("R:cerebellum-foot")
md('### cerebellum-right-hand-contralateral\n\n> The right-hand stimulus additional demonstrated activity in contralateral lobules VIIIa/b')
code('''
OPP = {"RH": L, "LH": Rt, "RF": L}; V8 = ("VIIIa", "VIIIb")
def f(r, v="a"):
    n = {s: lob(s, OPP[s], V8, r, v) for s in S.STIMS}
    return "not reproduced" if n["RH"] == 0 else "reproduced" if n["LH"] == n["RF"] == 0 else "partially reproduced"
for v in "ab":
    print("O6", v, "contralateral lobules VIIIa/b, significant voxels:", {NAME[s]: lob(s, OPP[s], V8, (0, 1, 0), v) for s in S.STIMS}, "; highest t", {NAME[s]: round(float(GT[s][(AT[f"cbl_{v}_VIIIa"] | AT[f"cbl_{v}_VIIIb"]) & OPP[s]].max()), 2) for s in S.STIMS},
          "; voxels above p < 0.001 before clustering", {NAME[s]: int((GT[s][(AT[f"cbl_{v}_VIIIa"] | AT[f"cbl_{v}_VIIIb"]) & OPP[s]] > tc).sum()) for s in S.STIMS}); judge(lambda r: f(r, v))
fig, ax = plt.subplots(figsize=(6, 3))
for s in S.STIMS: ax.hist(GT[s][(AT["cbl_a_VIIIa"] | AT["cbl_a_VIIIb"]) & OPP[s]], np.arange(-5, 10, 0.5), histtype="step", lw=2, color=COL[s], label=NAME[s])
ax.axvline(tc, color="k", ls="--", label="p = 0.001"); ax.set_yscale("log"); ax.set(title="t values in contralateral lobules VIIIa/b", xlabel="t (df 9)", ylabel="voxels (1 mm, log)"); ax.legend(); plt.show()
''', "claim:cerebellum-right-hand-contralateral")
md("R:cerebellum-right-hand-contralateral")
md('### putamen-contralateral\n\n> activity was also detected in the contralateral putamen for all stimuli')
code('''
table(S.STIMS, ["putamen"])
def f(r):
    k = sum(GM.n(s, AT["putamen"] & CON[s], r) > 0 for s in S.STIMS); return {3: "reproduced", 0: "not reproduced"}.get(k, "partially reproduced")
judge(f)
show(["RH", "LH", "RF"], [(2, 2), (2, 8), (1, -4), (1, -10)], ["putamen"], "Putamen")
''', "claim:putamen-contralateral")
md("R:putamen-contralateral")
md('### putamen-somatotopy\n\n> Foot putamen activity was located superior to hand putamen activity')
code('''
def f(r, whole=False, full=False):
    g = AT["putamen"] & L; P = []
    for s in ("RH", "RF"):
        if whole:
            lab = GM.lab(s, r); w_ = np.isin(lab, [q for q in np.unique(lab[g]) if q]); P.append(S.position(GT[s], w_, aff))
        else: P.append(GM.pos(s, g, r))
    if full: return P
    if P[0] is None or P[1] is None: return "not reproduced"
    return "reproduced" if all(b[2] > a[2] for a, b in zip(*P)) else "not reproduced"
for w_ in (False, True):
    h, ft = f((0, 1, 0), w_, True); print("whole clusters touching the putamen (variant):" if w_ else "inside the left putamen:", "right hand", far(h), "; right foot", far(ft)); judge(lambda r: f(r, w_))
fig, ax = plt.subplots(figsize=(5, 3.6)); q = S.apply_affine(aff, np.argwhere(AT["putamen"] & L)); ax.plot(q[:, 1], q[:, 2], ",", color="0.8", zorder=0)
for s in ("RH", "RF"): q = S.apply_affine(aff, np.argwhere((GM.lab(s) > 0) & AT["putamen"] & L)); ax.plot(q[:, 1], q[:, 2], ".", ms=4, alpha=0.5, color=COL[s], label=NAME[s])
ax.set(title="Left putamen (gray): significant voxels, all x", xlabel="MNI y (mm)", ylabel="MNI z (mm)"); ax.legend(); plt.show()
''', "claim:putamen-somatotopy")
md("R:putamen-somatotopy")
md('### insula-foot-only\n\n> For the foot stimulus only, activity was additionally detected in the left posterior insular cortex ( Supplementary Fig. 1 ) in a region close to, but distinct from, the secondary somatosensory cortex')
code('''
ya = np.arange(218) * aff[1, 1] + aff[1, 3]
yi = ya[np.flatnonzero((AT["insula"] & L).any((0, 2)))]; ymid = (yi.min() + yi.max()) / 2
post_ = np.broadcast_to((ya < ymid)[None, :, None], AT["insula"].shape)
def f(r, full=False):
    g = AT["insula"]; n = {s: {sd + " " + ap: GM.n(s, g & m & q, r) for sd, m in (("left", L), ("right", Rt)) for ap, q in (("posterior", post_), ("anterior", ~post_))} for s in S.STIMS}
    p = GM.pos("RF", g & L, r)
    if full: return n, p
    foot = p is not None and p[0][1] < ymid
    hands = n["RH"]["left posterior"] + n["LH"]["left posterior"] + n["LH"]["right posterior"]
    return "not reproduced" if not foot else "reproduced" if hands == 0 else "partially reproduced"
n, p = f((0, 1, 0), True); print(f"left insula y from {yi.min():.0f} to {yi.max():.0f}, middle {ymid:.1f}"); print(pd.DataFrame(n).T.to_string()); print("right foot in left insula, center of mass and peak:", far(p)); judge(f)
lab = GM.lab("RF"); ci, c2 = {int(q) for q in np.unique(lab[AT["insula"] & L]) if q}, {int(q) for q in np.unique(lab[AT["S2"] & L]) if q}
print("right-foot clusters in the left insula", ci, "and in left S2", c2, "; shared", ci & c2, "; highest hand t in the posterior insula:", {NAME[s]: {sd: round(float(GT[s][AT["insula"] & m & post_].max()), 2) for sd, m in (("left", L), ("right", Rt))} for s in ("RH", "LH")})
show(["RF", "RH", "LH"], [(0, -36), (0, 36), (2, 14), (2, 8)], ["insula", "S2"], "Insula")
''', "claim:insula-foot-only")
md("R:insula-foot-only")
md('### whole-brain-medulla-hands\n\n> In the whole-brain group analysis, brainstem activation was detected in the ipsilateral medulla for right- and left-hand stimuli ... However, areas of significant activation encompassed a large region, not specific to the cuneate nuclei associated with hand sensation')
code('''
bsx = W["brainstem"]; above = bsx & ~med & (zz > z.max())[None, None, :]
rows = []
for s in S.STIMS:
    rows.append(dict(stimulus=NAME[s], medulla_ipsi=GM.n(s, med & IPS[s]), medulla_contra=GM.n(s, med & CON[s]), brainstem_above_mask=GM.n(s, above), brainstem_all=GM.n(s, bsx),
                     tmax_medulla_ipsi=GT[s][med & IPS[s]].max(), tmax_medulla_contra=GT[s][med & CON[s]].max(), above_threshold_ipsi=int((GT[s][med & IPS[s]] > tc).sum())))
print(f"the mask's slices hold all of the cuneate and gracile nuclei (Results, Brainstem activation, paragraph 2), so brainstem voxels above z = {z.max()} are outside them"); print(pd.DataFrame(rows).round(2).to_string(index=False))
def f(r):
    k = [(GM.n(s, med & IPS[s], r) > 0, GM.n(s, above, r) + GM.n(s, med & CON[s], r) > 0) for s in ("RH", "LH")]
    return "reproduced" if all(a and b for a, b in k) else "partially reproduced" if any(a for a, _ in k) else "not reproduced"
judge(f)
for s in ("RH", "LH"):
    lab = GM.lab(s); print(NAME[s], "clusters with brainstem voxels: size, voxels in brainstem:", {int(q): (int((lab == q).sum()), int((lab[bsx] == q).sum())) for q in np.unique(lab[bsx]) if q}, "; z range of brainstem voxels", (np.argwhere((lab > 0) & bsx)[:, 2][[0]] if False else [int(v) - 72 for v in np.percentile(np.argwhere((lab > 0) & bsx)[:, 2], [0, 100])] if ((lab > 0) & bsx).any() else None))
print("3dMEMA as coded, ipsilateral medulla voxels above p < 0.001 (no clustering):", {NAME[s]: int((GTall[s][med & IPS[s]] > tc).sum()) for s in S.STIMS})
AT["brainstem (ext.)"] = bsx
show(["RH", "LH", "RF"], [(2, -60), (2, -54), (2, -46), (1, -44)], ["medulla", "brainstem (ext.)"], "Lower brainstem")
''', "claim:whole-brain-medulla-hands")
md("R:whole-brain-medulla-hands")
md('### whole-brain-no-foot-brainstem\n\n> At the whole-brain level, no significant cluster of activation related to stimulation of the right foot was detected in the brainstem')
code('''
lab = GM.lab("RF"); q = [int(c) for c in np.unique(lab[bsx]) if c]
print("right foot: significant voxels in the brainstem:", GM.n("RF", bsx), "; clusters:", [dict(size=int((lab == c).sum()), in_brainstem=int((lab[bsx] == c).sum()), center=far(S.position(GT["RF"], lab == c, aff))[0]) for c in q])
print("highest t in the right medulla", round(float(GT["RF"][med & Rt].max()), 2), ", left medulla", round(float(GT["RF"][med & L].max()), 2), "; voxels above p < 0.001 in the brainstem, no clustering:", int((GT["RF"][bsx] > tc).sum()))
f = lambda r: "reproduced" if GM.n("RF", bsx, r) == 0 else "not reproduced"
judge(f)
ok_ = {r: GM.n("RF", bsx, r) for r in S.READINGS}; print("brainstem voxels by reading:", {f"{S.Maps.SMOOTH[a]} NN{n}": v for (a, n, _), v in ok_.items()})
fig, ax = plt.subplots(figsize=(6, 3)); ax.hist(GT["RF"][bsx & Rt], np.arange(-6, 8, 0.4), histtype="step", lw=2, color=COL["RF"], label="right brainstem"); ax.hist(GT["RF"][bsx & L], np.arange(-6, 8, 0.4), histtype="step", lw=2, color="0.5", label="left brainstem")
ax.axvline(tc, color="k", ls="--", label="p = 0.001"); ax.set(title="Right foot: t values in the brainstem", xlabel="t (df 9)", ylabel="voxels (1 mm)"); ax.legend(); plt.show()
''', "claim:whole-brain-no-foot-brainstem")
md("R:whole-brain-no-foot-brainstem")
md('### brainstem-ipsilateral-clusters\n\n> Significant clusters of activation related to the right-hand, left-hand, and right-foot stimuli were detected in the medulla ( Fig. 4 ). For all stimuli, significant activation was found ipsilateral to the stimulus')
code('''
def bs(m, s): return RM[m, s][1] < 0.05
def verdict(m):
    k = 0
    for s in S.STIMS:
        p = S.position(RM[m, s][0], bs(m, s), aff)
        k += p is not None and all((q[0] > 0) == (s != "LH") and q[0] != 0 for q in p)
    return {3: "reproduced", 0: "not reproduced"}.get(k, "partially reproduced")
for m in ("mask", "top -4 mm", "top +4 mm"):
    rows = []
    for s in S.STIMS:
        q = bs(m, s); p = S.position(RM[m, s][0], q, aff)
        rows.append(dict(stimulus=NAME[s], voxels=int(q.sum()), ipsilateral=int((q & IPS[s]).sum()), share=round((q & IPS[s]).sum() / max(q.sum(), 1), 2), lowest_p=round(float(RM[m, s][1].min()), 4), tmax=round(float(RM[m, s][0].max()), 2), center_and_peak=far(p)))
    print("the dataset's mask:" if m == "mask" else f"variant, {m}:"); print(pd.DataFrame(rows).to_string(index=False)); print("OUTCOME", verdict(m))
fig, ax = plt.subplots(2, 6, figsize=(14, 5)); zs = np.linspace(-71, -50, 12).astype(int)
for a, zc in zip(ax.ravel(), zs):
    k = zc + 72; sl = (slice(70, 112), slice(60, 100), k); E = [-20, 22, -66, -26]
    a.imshow(W["tpl"][sl].T, origin="lower", cmap="gray", extent=E); a.contour(med[sl].T.astype(float), levels=[0.5], colors="w", linewidths=0.6, extent=E)
    for s in S.STIMS: a.imshow(np.ma.array(np.ones_like(W["tpl"][sl].T), mask=~bs("mask", s)[sl].T), origin="lower", cmap=plt.matplotlib.colors.ListedColormap([COL[s]]), alpha=0.75, extent=E)
    a.axvline(0, color="w", lw=0.4, ls=":"); a.set_title(f"z = {zc}", fontsize=8); a.tick_params(labelsize=6)
fig.suptitle("Significant voxels in the medulla mask (white): right hand orange, left hand blue, right foot green; right is right"); plt.show()
''', "claim:brainstem-ipsilateral-clusters")
md("R:brainstem-ipsilateral-clusters")
md('### brainstem-clusters-distinct\n\n> There was one voxel of overlap between significant activation clusters found for right-hand and right-foot stimuli. Otherwise, significant activation clusters were distinct between stimuli')
code('''
def overlap(m, pr=True):
    n = {s: int(bs(m, s).sum()) for s in S.STIMS}; o = {(a, b): int((bs(m, a) & bs(m, b)).sum()) for a, b in (("RH", "RF"), ("RH", "LH"), ("LH", "RF"))}
    if pr: print(m, "| sizes", n, "| shared", {f"{NAME[a]} and {NAME[b]}": v for (a, b), v in o.items()})
    if min(n.values()) == 0: return "not reproduced"
    if o["RH", "RF"] <= 2 and o["RH", "LH"] == o["LH", "RF"] == 0: return "reproduced"
    return "partially reproduced" if all(v < 0.5 * min(n[a], n[b]) for (a, b), v in o.items()) else "not reproduced"
for m in ("mask", "top -4 mm", "top +4 mm"): print("  OUTCOME", overlap(m))
fig, ax = plt.subplots(figsize=(5, 3.8))
for s in S.STIMS: q = S.apply_affine(aff, np.argwhere(bs("mask", s))); ax.plot(q[:, 0] + {"RH": 0, "LH": 0, "RF": 0.3}[s], q[:, 2], "s", ms=4, alpha=0.5, color=COL[s], label=NAME[s])
ax.axvline(0, color="0.6", lw=0.8); ax.set(title="Significant medulla voxels, all y (foot drawn 0.3 mm to the right)", xlabel="MNI x (mm)", ylabel="MNI z (mm)"); ax.legend(); plt.show()
''', "claim:brainstem-clusters-distinct")
md("R:brainstem-clusters-distinct")
md('### brainstem-hand-foot-position\n\n> Right-hand activation in the cuneate nucleus was lateral and inferior to right-foot activation in the gracile nucleus, aligning with brainstem atlases of these nuclei')
code('''
for m in ("mask", "top -4 mm", "top +4 mm"):
    h, ft = (S.position(RM[m, s][0], bs(m, s), aff) for s in ("RH", "RF"))
    if h is None or ft is None: print(m, "no significant voxels for one stimulus: OUTCOME not reproduced"); continue
    lat = [abs(a[0]) > abs(b[0]) for a, b in zip(h, ft)]; inf = [a[2] < b[2] for a, b in zip(h, ft)]
    print(m, "| right hand (center, peak)", far(h), "| right foot", far(ft), "| hand lateral", [bool(x) for x in lat], "| hand inferior", [bool(x) for x in inf], "| OUTCOME", {2: "reproduced", 1: "partially reproduced", 0: "not reproduced"}[all(lat) + all(inf)])
fig, ax = plt.subplots(figsize=(5, 3.8))
for s in ("RH", "RF"):
    q = S.apply_affine(aff, np.argwhere(bs("mask", s))); p = S.position(RM["mask", s][0], bs("mask", s), aff)
    ax.plot(q[:, 0], q[:, 2], "s", ms=4, alpha=0.25, color=COL[s], label=NAME[s]); ax.plot(p[0][0], p[0][2], "P", ms=13, color=COL[s], mec="k"); ax.plot(p[1][0], p[1][2], "*", ms=15, color=COL[s], mec="k")
ax.axvline(0, color="0.6", lw=0.8); ax.set(title="Medulla: center of mass (plus) and peak t (star)", xlabel="MNI x (mm)", ylabel="MNI z (mm)"); ax.legend(); plt.show()
''', "claim:brainstem-hand-foot-position")
md("R:brainstem-hand-foot-position")
md('### paired-hands-whole-brain\n\n> we additionally performed paired t -tests for the right- versus left-hand stimuli, which yielded similar results to those described below')
code('''
REG = [("S1", "S1all", 0), ("M1", "M1", 0), ("S2", "S2", 0), ("thalamus", "thal", 0), ("putamen", "putamen", 0), ("lobules V/VI", ("V", "VI"), 1), ("lobules VIIIa/b", ("VIIIa", "VIIIb"), 1)]
def count(k, hand, r, v="a"):
    o = {}
    for n, g, ips in REG:
        side = (IPS if ips else CON)[hand]
        o[n] = lob(k, side, g, r, v) if ips else GM.n(k, AT[g] & side, r)
    return o
def f(r, v="a"):
    a, b = (sum(x > 0 for x in count(k, h, r, v).values()) for k, h in (("R-L", "RH"), ("L-R", "LH")))
    return "reproduced" if a == b == 7 else "partially reproduced" if min(a, b) >= 4 else "not reproduced"
print(pd.DataFrame({"right - left": count("R-L", "RH", (0, 1, 0)), "left - right": count("L-R", "LH", (0, 1, 0)), "right hand > rest": count("RH", "RH", (0, 1, 0)), "left hand > rest": count("LH", "LH", (0, 1, 0))}).T.to_string())
for v in "ab": print("O6", v); judge(lambda r: f(r, v))
show(["R-L", "L-R"], [(2, 55), (2, 18), (2, 4), (2, -20), (2, -52)], ["S1", "M1", "S2", "putamen"], "Paired tests")
''', "claim:paired-hands-whole-brain")
md("R:paired-hands-whole-brain")
md('### paired-hands-brainstem\n\n> we performed brainstem-specific paired t -tests for the right- versus left-hand stimuli; these analyses yielded significant activation for the right-hand stimulus, but subthreshold activation for the left-hand stimulus')
code('''
k = {}
for n in ("R-L", "L-R"):
    t_, p_ = RP[n]; q = p_ < 0.05; k[n] = (q, S.position(t_, q, aff)); print(n, "voxels with corrected p < 0.05:", int(q.sum()), "; right half", int((q & Rt).sum()), "left half", int((q & L).sum()), "; lowest corrected p", round(float(p_.min()), 4), "; center and peak", far(k[n][1]))
a = k["R-L"][1] is not None and all(q[0] > 0 for q in k["R-L"][1]); b = not k["L-R"][0].any()
print("right > left significant and on the right:", a, "; left > right not significant:", b, "| OUTCOME", {2: "reproduced", 1: "partially reproduced", 0: "not reproduced"}[a + b])
fig, ax = plt.subplots(figsize=(6, 3)); [ax.hist(RP[n][1][med], np.linspace(0, 1, 41), histtype="step", lw=2, color=c, label=l) for n, c, l in (("R-L", COL["RH"], "right - left"), ("L-R", COL["LH"], "left - right"))]
ax.axvline(0.05, color="k", ls="--"); ax.set(title="Corrected p in the medulla mask (dashed: 0.05)", xlabel="TFCE corrected p", ylabel="voxels (1 mm)"); ax.legend(); plt.show()
''', "claim:paired-hands-brainstem")
md("R:paired-hands-brainstem")
md('### tsnr-improvement\n\n> both multi-echo acquisition and ME-ICA denoising provided significant and distinct improvements in tSNR compared to a simulated single-echo approach')
code('''
MOD = ["SE", "ME-OC", "ME-ICA"]; ok = []; allup = []
for reg, ref in (("brain", (59, 87, 113)), ("brainstem", (33, 53, 69))):
    lg = ts.melt(id_vars=["sub", "stim", "run"], value_vars=[f"{m} {reg}" for m in MOD], var_name="m", value_name="tsnr"); lg["m"] = lg.m.str.replace(" " + reg, "")
    print(reg, "median tSNR over 60 scans:", {m: round(float(ts[f"{m} {reg}"].median()), 1) for m in MOD}, "; read by eye in Supplementary Figure 3A:", ref)
    fit = smf.mixedlm("tsnr ~ C(m, levels=['SE', 'ME-OC', 'ME-ICA'])", lg, groups=lg["sub"]).fit(reml=True); b_ = fit.fe_params.values; V_ = fit.cov_params().values[:3, :3]
    for n, c in (("ME-OC - SE", [0, 1, 0]), ("ME-ICA - ME-OC", [0, -1, 1]), ("ME-ICA - SE", [0, 0, 1])):
        c = np.array(c); est, se = c @ b_, np.sqrt(c @ V_ @ c); p = 2 * stats.norm.sf(abs(est / se)); x, y = n.split(" - ")
        up = (ts[f"{x} {reg}"] > ts[f"{y} {reg}"]); ok.append(min(1, 6 * p) < 1e-4 and est > 0); allup.append(est > 0)
        print(f"   {n}: {est:.1f} (SE {se:.2f}), z = {est / se:.1f}, p x 3 = {min(1, 3 * p):.1e}, p x 6 = {min(1, 6 * p):.1e}; higher in {int(up.sum())} of 60 scans")
print("OUTCOME (both Bonferroni counts):", "reproduced" if all(ok) else "partially reproduced" if all(allup) else "not reproduced")
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
for a, reg, ref in zip(ax, ("brain", "brainstem"), ((59, 87, 113), (33, 53, 69))):
    a.plot(range(3), ts[[f"{m} {reg}" for m in MOD]].T, color="0.75", lw=0.7); a.plot(range(3), ts[[f"{m} {reg}" for m in MOD]].median(), "ko-", label="median of 60 scans"); a.plot(range(3), ref, "r_", ms=25, mew=2, label="paper (by eye)")
    a.set_xticks(range(3), MOD); a.set(title=f"Median tSNR, {reg}", ylabel="tSNR"); a.legend(fontsize=8)
plt.tight_layout(); plt.show()
''', "claim:tsnr-improvement")
md("R:tsnr-improvement")
md('### me-ica-degrees-of-freedom\n\n> A limitation in ME-ICA analysis is that the increase in subject-level model regressors decreases the degrees of freedom ( Supplementary Fig. 4 )')
code('''
d = ts["ME-ICA dof"]; q = np.percentile(d, [50, 25, 75]); tol = [18.1, 17.1, 19.1]; ref = [181, 171, 191]
print("SE and ME-OC degrees of freedom:", sorted(set(ts["SE dof"]) | set(ts["ME-OC dof"])), "; ME-ICA median, lower and upper quartile:", q, "; range", d.min(), d.max(), "; median rejected components", ts.n_rej.median(), "of", ts.n_comp.median())
ok = set(ts["SE dof"]) | set(ts["ME-OC dof"]) == {213}; w_ = [abs(a - b) <= c for a, b, c in zip(q, ref, tol)]
print("within tolerance:", ok, [bool(x) for x in w_], "| OUTCOME", "reproduced" if ok and all(w_) else "partially reproduced" if w_[0] else "not reproduced")
fig, ax = plt.subplots(figsize=(7, 3)); ax.plot(np.arange(60), d, "ko", ms=4, label="scan"); ax.axhline(213, color=COL["LH"], label="SE and ME-OC")
for v, r_ in zip(q, ref): ax.axhline(v, color="k", lw=1); ax.axhline(r_, color=COL["RH"], ls="--", lw=1, label="paper" if r_ == 181 else None)
ax.set(title="Degrees of freedom of the ME-ICA models", xlabel="scan", ylabel="degrees of freedom"); ax.legend(fontsize=8); plt.show()
''', "claim:me-ica-degrees-of-freedom")
md("R:me-ica-degrees-of-freedom")
md('### optimal-echo-time\n\n> In our data, the optimal echo time for the relevant regions ranged from ~50 to 60 ms')
code('''
first = {s: next(m for k in ("LH", "RF", "RH") for st, r, m in SUB[s]["t2s"] if st == k and r == 1) for s in S.ALL}
t2 = {"a: first scan of each subject": np.mean([first[s] for s in S.ALL], 0), "b: all scans": np.mean([np.mean([m for *_, m in SUB[s]["t2s"]], 0) for s in S.ALL], 0)}
cb = {v: np.any([AT[f"cbl_{v}_{n}"] for n in LOB], 0) for v in "ab"}; rg = {"S1": AT["S1all"], "S2": AT["S2"], "thalamus": AT["thal"], "putamen": AT["putamen"], "cerebellum": None, "medulla": med}
res = {}
for k, m in t2.items():
    v = vol(m)
    for o in "ab": res[k + f" (O6 {o})"] = {n: float(np.median(v[cb[o] if g is None else g])) for n, g in rg.items()}
T2 = pd.DataFrame(res).T; print(T2.round(1).to_string()); inn = ((T2 >= 45) & (T2 <= 66)).sum(axis=1); print("regions in 45 to 66 ms:", inn.to_dict(), "; in 50 to 60 ms:", ((T2 >= 50) & (T2 <= 60)).sum(axis=1).to_dict())
print("OUTCOME", {k: "reproduced" if n == 6 else "partially reproduced" if n >= 4 else "not reproduced" for k, n in inn.items()})
v = vol(t2["a: first scan of each subject"]); per = pd.DataFrame([{n: np.median(vol(first[s])[cb["a"] if g is None else g]) for n, g in rg.items()} for s in S.ALL], index=S.ALL); print("per subject (reading a):"); print(per.round(1).describe().loc[["min", "50%", "max"]].to_string())
fig, ax = plt.subplots(figsize=(7, 3)); ax.axhspan(45, 66, color="0.92", label="widened range"); ax.axhspan(50, 60, color="0.82", label="paper, about 50 to 60 ms")
ax.plot(range(6), per.T, ".", color="0.5", ms=4); ax.plot(range(6), T2.iloc[0], "D", color=COL["RH"], label="group map, reading a"); ax.plot(np.arange(6) + 0.12, T2.iloc[2], "D", mfc="none", color=COL["LH"], label="reading b")
ax.set_xticks(range(6), list(rg)); ax.set(title="Median T2* per region (small points: subjects)", ylabel="T2* (ms)"); ax.legend(fontsize=7, ncol=2); plt.show()
''', "claim:optimal-echo-time")
md("R:optimal-echo-time")
md('### subject-level-hand-lateralization\n\n> We found that lateralization of cuneate nucleus activity from right-hand and left-hand stimulation was possible')
code('''
FIVE = [f"sub-{i:02d}" for i in range(6, 11)]
def sigmap(sub, st, fam):
    """Significant positive voxels (FDR q < 0.001) in right-hand functional space, and the t map there. fam: 'a' the model's
    mask, 'b' the medulla mask."""
    N = SUB[sub]["native"]; ref, n = N["RH"], N[st]
    mv = (lambda v: v.ravel()) if st == "RH" else (lambda v: S.to_reference(n, v))
    t_ = mv(n["t"]); inb = mv(n["mask"].astype(np.uint8)) > 0
    sig = np.zeros(t_.shape, bool)
    if fam == "a":
        q = np.ones(n["mask"].shape, np.float32); q[n["mask"]] = S.fdr(n["t"][n["mask"]], n["dof"]); q_ = mv(q); sig = inb & (q_ < 0.001) & (t_ > 0)
    else:
        g = inb & ref["regions"]["medulla"].ravel()
        q = S.fdr(t_[g], n["dof"]); sig[np.flatnonzero(g)] = (q < 0.001) & (t_[g] > 0)
    return sig, t_, inb
rows = []
for s in FIVE:
    N = SUB[s]["native"]["RH"]; m = N["regions"]["medulla"].ravel(); x_ = N["x"].ravel()
    for st in ("RH", "LH"):
        side = x_ > 0 if st == "RH" else x_ < 0
        for fam in "ab":
            sg, t_, inb = sigmap(s, st, fam); rows.append(dict(sub=s, stimulus=NAME[st], fdr=fam, ipsi=int((sg & m & side).sum()), contra=int((sg & m & ~side).sum()), mask_voxels=int((m & inb).sum()), tmax_ipsi=t_[m & inb & side].max(), tmax_contra=t_[m & inb & ~side].max()))
H = pd.DataFrame(rows); print(H.round(2).to_string(index=False))
for fam in "ab":
    k = {s: bool(((H.sub == s) & (H.fdr == fam) & (H.ipsi > H.contra)).sum() == 2) if False else bool((H[(H["sub"] == s) & (H.fdr == fam)].ipsi > H[(H["sub"] == s) & (H.fdr == fam)].contra).all()) for s in FIVE}
    c = k["sub-06"] + k["sub-10"]; print("FDR over", {"a": "the brain mask", "b": "the medulla mask"}[fam], k, "| OUTCOME", {2: "reproduced", 1: "partially reproduced", 0: "not reproduced"}[c])
fig, ax = plt.subplots(1, 5, figsize=(14, 3), sharey=True)
for a, s in zip(ax, FIVE):
    N = SUB[s]["native"]["RH"]; m = N["regions"]["medulla"].ravel(); x_ = N["x"].ravel()
    for st in ("RH", "LH"): _, t_, inb = sigmap(s, st, "a"); a.plot(x_[m & inb], t_[m & inb], ".", ms=4, color=COL[st], alpha=0.6, label=NAME[st])
    a.axvline(0, color="0.6", lw=0.8); a.set(title=s, xlabel="MNI x (mm)")
ax[0].set_ylabel("t, medulla voxels"); ax[0].legend(fontsize=7); fig.suptitle("Single subjects: t values across the medulla mask", y=1.04); plt.show()
''', "claim:subject-level-hand-lateralization")
md("R:subject-level-hand-lateralization")
md('### subject-level-no-foot-brainstem\n\n> right-foot stimulation did not yield significant clusters in any individual subject')
code('''
from scipy import ndimage
worst = {}
for s in FIVE:
    N = SUB[s]["native"]["RH"]; shp = N["mask"].shape; m = N["regions"]["medulla"]; x_ = N["x"]
    for fam in "ab":
        sg, t_, inb = sigmap(s, "RF", fam); g = sg.reshape(shp) & m & (x_ > 0); cl = {}
        for n in (1, 3):
            lab, c = ndimage.label(g, ndimage.generate_binary_structure(3, n)); cl[n] = sorted(np.bincount(lab.ravel())[1:].tolist(), reverse=True)
        vox = np.argwhere(g); print(s, "FDR", fam, "| right half of the medulla mask: significant voxels", int(g.sum()), "| clusters by faces", cl[1], "any neighbour", cl[3], "| left half", int((sg.reshape(shp) & m & (x_ < 0)).sum()),
              "| highest t right", round(float(t_.reshape(shp)[m & (x_ > 0)].max()), 2), "| MNI x and t of each voxel", [(round(float(x_[tuple(v)]), 1), round(float(t_.reshape(shp)[tuple(v)]), 1)) for v in vox][:12])
        worst[s, fam] = max(cl[3] + [0])
print("largest cluster (any neighbour) in the right half:", worst)
fig, ax = plt.subplots(figsize=(7, 3))
for i, s in enumerate(FIVE):
    N = SUB[s]["native"]["RH"]; m = N["regions"]["medulla"].ravel() & (N["x"].ravel() > 0); sg, t_, inb = sigmap(s, "RF", "a"); k = m & inb; ax.plot(i + np.linspace(-0.3, 0.3, k.sum()), np.sort(t_[k]), ".", color="0.5", ms=4); ax.plot(np.full((sg & m).sum(), i), t_[sg & m], "*", color=COL["RF"], ms=10)
ax.set_xticks(range(5), FIVE); ax.set(title="Right foot: t values in the right half of the medulla mask (stars: FDR q < 0.001)", ylabel="t"); plt.show()
''', "claim:subject-level-no-foot-brainstem")
md("R:subject-level-no-foot-brainstem")
md('### subject-level-overlap\n\n> Though subject-level results were variable and demonstrated increased overlap between stimulus activation regions, we observed roughly similar patterns of activation to the group results')
code('''
VIEW = (("S1", "S1", 0), ("S2", "S2", 0), ("thalamus", "thal", 0), ("putamen", "putamen", 0), ("cerebellum", "cbl", 1))
def share(a, b): i, u, m = (a & b).sum(), (a | b).sum(), min(a.sum(), b.sum()); return (i / u if u else 0.0, i / m if m else 0.0)
for o in "ab":
    gr = np.any([(W["regions"][g + "_" + o] if g == "cbl" else W["regions"][g]) & (Rt if c else L) for _, g, c in VIEW], 0); rows = []
    for s in FIVE:
        N = SUB[s]["native"]["RH"]; x_ = N["x"].ravel(); h, *_ = sigmap(s, "RH", "a"); ft, *_ = sigmap(s, "RF", "a"); u = np.zeros(h.shape, bool); row = dict(sub=s)
        for n, g, c in VIEW:
            m = N["regions"][g + "_" + o if g == "cbl" else g].ravel() & ((x_ > 0) if c else (x_ < 0)); u |= m; row[n + " hand/foot/shared"] = f"{(h & m).sum()}/{(ft & m).sum()}/{(h & ft & m).sum()}"
        row["of either"], row["of smaller"] = share(h & u, ft & u); rows.append(row)
    D_ = pd.DataFrame(rows); print("O6", o); print(D_.round(3).to_string(index=False))
    gh = {r: share((GM.lab("RH", r) > 0) & gr, (GM.lab("RF", r) > 0) & gr) for r in S.READINGS}; md_ = D_[["of either", "of smaller"]].median()
    print("median over subjects", md_.round(3).to_dict(), "; group, main reading", np.round(gh[(0, 1, 0)], 3), "; group per region hand/foot/shared", {n: "/".join(str(int(v.sum())) for v in ((GM.lab("RH") > 0) & q, (GM.lab("RF") > 0) & q, (GM.lab("RH") > 0) & (GM.lab("RF") > 0) & q)) for n, g, c in VIEW for q in [(W["regions"][g + "_" + o] if g == "cbl" else W["regions"][g]) & (Rt if c else L)]})
    def f(r):
        g = share((GM.lab("RH", r) > 0) & gr, (GM.lab("RF", r) > 0) & gr); k = (md_["of either"] > g[0]) + (md_["of smaller"] > g[1]); return {2: "reproduced", 1: "partially reproduced", 0: "not reproduced"}[int(k)]
    judge(f)
    if o == "a": D0, G0 = D_, gh[(0, 1, 0)]
fig, ax = plt.subplots(figsize=(5.5, 3))
for i, k in enumerate(("of either", "of smaller")): ax.plot(np.full(5, i), D0[k], "ko", mfc="none", label="subjects" if i == 0 else None); ax.plot(i, D0[k].median(), "k_", ms=30, mew=2, label="their median" if i == 0 else None); ax.plot(i, G0[i], "D", color=COL["RH"], label="group" if i == 0 else None)
ax.set_xticks([0, 1], ["share of voxels active for either", "share of the smaller set"]); ax.set(title="Voxels shared by right hand and right foot", ylabel="share", xlim=(-0.5, 1.5)); ax.legend(fontsize=8); plt.show()
''', "claim:subject-level-overlap")
md("R:subject-level-overlap")
md("BLOCKED")
md("SUMMARY")
code('''
print(f"whole notebook: {(time.time() - started) / 60:.1f} min")
''')
PYEOF
cat > $TMPDIR/w/dev.py <<'E'
import os,sys,pickle,glob,io,traceback,time
os.chdir(os.environ["TMPDIR"]+"/w")
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
cells=[]
def md(s):pass
def code(s,*t):cells.append((s,t))
exec(open("cells.py").read())
if __name__=="__main__":
    import sensory as S
    AT,aff,W=pickle.load(open("work.pkl","rb"))
    res={f[4:10]:pickle.load(open(f,"rb")) for f in sorted(glob.glob("res_*.pkl"))}
    ns={"__name__":"nb"};n=[0];tag=[""]
    def sh():
        plt.savefig(f"fig_{tag[0].replace('claim:','') or 'x'}_{n[0]}.png",dpi=60,bbox_inches="tight");plt.close("all");n[0]+=1
    plt.show=sh
    c0=cells[0][0].replace("AT, aff = S.atlases()","").replace("W = S.workspace(AT, aff)","")
    ns.update(AT=AT,aff=aff,W=W);exec(c0,ns)
    ns["SUB"]=res
    G=None
    for s,t in cells[2:]:
        tag[0]=t[0] if t else "x"; print("=====",t,flush=True)
        if "run_jobs(jobs)" in s:
            if os.path.exists("J.pkl"): s=s.replace("J = S.run_jobs(jobs)","import pickle; J = pickle.load(open('J.pkl','rb'))")
            else: s=s.replace("J = S.run_jobs(jobs)","J = S.run_jobs(jobs); import pickle; pickle.dump(J,open('J.pkl','wb'))")
        try: exec(s,ns)
        except Exception: traceback.print_exc(file=sys.stdout);plt.close("all")
E
cd $TMPDIR/w; timeout 900 v/bin/python dev.py > dev.log 2>&1; date -u; wc dev.log; grep -n "Error" dev.log | head -20; head -c 14000 dev.log
```

```
Sat Jan  2 05:02:17 UTC 2027
  432  6623 48674 dev.log
snapshot files: 1121 ; atlas region volumes (mm3):
{'S1': 59496, 'M1': 74190, 'S1all': 63984, 'M1all': 78964, 'insula': 13909, 'S2': 12504, 'S2sum': 19826, 'putamen': 12291, 'HOthal': 18335, 'brainstem50': 30721, 'cbl_a_I-IV': 17964, 'cbl_b_I-IV': 7376, 'cbl_a_V': 16748, 'cbl_b_V': 8342, 'cbl_a_VI': 34538, 'cbl_b_VI': 20311, 'cbl_a_VIIIa': 19089, 'cbl_b_VIIIa': 9686, 'cbl_a_VIIIb': 17066, 'cbl_b_VIIIb': 8046, 'thal': 12295, 'VPL': 786, 'pulvinar': 4501, 'medulla': 4532}
===== ('sanity',)
participants: 15 {'F': 9, 'M': 6} age 25.5 +/- 2.6
events: the three files are one file: True ; onsets [30, 70, 110, 150, 190, 230, 270, 310, 350, 390, 430, 470] durations [20]
scans per stimulus: {'LH': {'count': 20, 'nunique': 10}, 'RF': {'count': 20, 'nunique': 10}, 'RH': {'count': 20, 'nunique': 10}} ; total 60
volumes of every combined series: [225]
   sub stim  run  voxels  bbr_start   bbr  tcorr-1  tcorr+0  tcorr+1   rot  trans  bs_vox  bs_all  shift99  sb_own  seconds
sub-01   RH    1  108344      0.867 0.811    0.631    0.669    0.731 0.307  0.351    1736    1736    3.349   0.648   94.160
sub-01   RH    2  108549      0.888 0.813    0.656    0.697    0.772 0.735  0.412    1723    1723    3.386   0.623   89.543
sub-01   LH    1  107723      0.882 0.810    0.624    0.665    0.728 0.396  0.359    1737    1737    3.471   0.592   66.985
sub-01   LH    2  108768      0.882 0.813    0.636    0.674    0.744 0.515  0.326    1723    1723    3.531   0.642   66.809
sub-02   RH    1  133777      0.790 0.774    0.682    0.704    0.760 0.408  0.354    2181    2181    2.974   0.693   95.397
sub-02   RH    2  134410      0.787 0.758    0.756    0.788    0.836 0.731  0.900    2221    2221    2.931   0.688   95.804
sub-02   LH    1  133716      0.815 0.773    0.699    0.724    0.785 0.446  0.439    2165    2165    2.974   0.711   70.672
sub-02   LH    2  140632      0.782 0.753    0.705    0.737    0.786 1.031  0.221    2209    2209    2.
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
t=open("dev.log").read();i=t.index("2070059507");print(t[i:i+27000])
E
```

```
2070059507              56              62              64               46               46               46          179          200          200            77            77            77
2070060507              51              57              58               49               51               52          140          147          151            81            81            81
significant voxels (main reading: native ACF, faces): {'RH': 9547, 'LH': 13501, 'RF': 5030, 'R-L': 11429, 'L-R': 16376} ; voxels above the threshold before clustering: {'RH': 11333, 'LH': 14928, 'RF': 6290, 'R-L': 13160, 'L-R': 18036}
===== ('claim:s1-contralateral',)
map region  left  right  left_strict  right_strict  tmax_left  tmax_right
 RH     S1  1503      0         1583             0      10.96        4.31
 RH  S1all  1549      0         1631             0      10.96        4.31
 LH     S1    74   2474            0          2354       8.59       13.00
 LH  S1all    74   2913            0          2793       8.59       13.00
 RF     S1  1081      0         1105             0      12.54        4.64
 RF  S1all  1153      0         1177             0      12.75        4.64
OUTCOME main reading: reproduced | 12 cluster readings: {'reproduced': 12} | five seeds: {'reproduced': 5}
t over subjects at the group peak in the contralateral gyrus (beta, % signal change, per subject):
  right hand peak MNI [-33, -25, 66] t = 11.0; betas [0.15, 1.32, 1.12, 1.05, 1.22, 1.74, 0.94, 1.13, 1.51, 0.06]
  left hand peak MNI [46, -22, 56] t = 13.0; betas [0.32, 0.36, 0.65, 0.49, 0.68, 0.66, 0.55, 0.38, 0.26, 0.6]
  right foot peak MNI [-2, -35, 66] t = 12.8; betas [1.03, 1.15, 1.02, 1.2, 2.01, 0.86, 1.41, 1.19, 1.32, 0.06]
with 3dMEMA as coded (voxels missing in more than 25% of subjects kept), voxels above t threshold: {'RH': 14963, 'LH': 18244, 'RF': 8525}
===== ('claim:s1-somatotopy',)
left postcentral gyrus, MNI position (center of mass, peak): right hand [[-44.9, -25.4, 54.3], [-33.0, -25.0, 66.0]] ; 
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
t=open("dev.log").read();i=t.index("claim:optimal-echo-time");print(t[i:])
E
ls fig_*.png | head -60; v/bin/python - <<'E'
import matplotlib.pyplot as p,glob
fs=sorted(glob.glob("fig_*.png"),key=lambda f:int(f.split("_")[-1][:-4]));n=len(fs);print(n)
for k in range(0,n,9):
    f,a=p.subplots(3,3,figsize=(24,18))
    for x in a.ravel():x.axis("off")
    for x,q in zip(a.ravel(),fs[k:k+9]):x.imshow(p.imread(q));x.set_title(q)
    p.tight_layout();p.savefig(f"sheet{k//9}.png",dpi=70);p.close()
E
```

```
claim:optimal-echo-time',)
                                        S1    S2  thalamus  putamen  cerebellum  medulla
a: first scan of each subject (O6 a)  53.1  54.1      45.4     39.7        46.6     65.3
a: first scan of each subject (O6 b)  53.1  54.1      45.4     39.7        48.5     65.3
b: all scans (O6 a)                   53.2  54.0      45.5     39.7        46.6     65.1
b: all scans (O6 b)                   53.2  54.0      45.5     39.7        48.5     65.1
regions in 45 to 66 ms: {'a: first scan of each subject (O6 a)': 5, 'a: first scan of each subject (O6 b)': 5, 'b: all scans (O6 a)': 5, 'b: all scans (O6 b)': 5} ; in 50 to 60 ms: {'a: first scan of each subject (O6 a)': 2, 'a: first scan of each subject (O6 b)': 2, 'b: all scans (O6 a)': 2, 'b: all scans (O6 b)': 2}
OUTCOME {'a: first scan of each subject (O6 a)': 'partially reproduced', 'a: first scan of each subject (O6 b)': 'partially reproduced', 'b: all scans (O6 a)': 'partially reproduced', 'b: all scans (O6 b)': 'partially reproduced'}
per subject (reading a):
            S1         S2   thalamus    putamen  cerebellum    medulla
min  45.099998  50.200001  42.200001  35.700001   35.099998  55.799999
50%  52.500000  54.000000  45.599998  39.500000   49.200001  62.900002
max  57.700001  59.000000  49.799999  47.700001   52.000000  75.000000
===== ('claim:subject-level-hand-lateralization',)
   sub   stimulus fdr  ipsi  contra  mask_voxels  tmax_ipsi  tmax_contra
sub-06 right hand   a     7       0          331       6.84         2.37
sub-06 right hand   b     6       0          331       6.84         2.37
sub-06  left hand   a     5       0          331       5.75         3.04
sub-06  left hand   b     2       0          331       5.75         3.04
sub-07 right hand   a     0       0          345       3.15         2.89
[... 84 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
d=json.load(open("schemas/attempt.schema.json"))
def w(s,p="",dep=0):
    if dep>6: return
    for k,v in s.get("properties",{}).items():
        print(" "*dep+k,v.get("type"),v.get("enum",v.get("const","")),"REQ" if k in s.get("required",[]) else "",(v.get("description","")[:110]))
        w(v,p,dep+1)
        if "items" in v: w(v["items"],p,dep+2)
w(d)
for k,v in d.get("$defs",{}).items(): print("##",k,v.get("enum",""));w(v,dep=1)
E
sed -n 182,420p tools/entry.py
```

```
schema_version None 3 REQ 
id string  REQ 
datasets array  REQ Every dataset the attempt used (docs/protocol.md, "Record the attempt").
  archive string  REQ The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so o
  id string  REQ The dataset's identifier in that archive, e.g. 000003 on DANDI.
  version string  REQ The version the attempt read, e.g. 0.220127.0436, or draft.
  modified string   For a version that can still change, such as a draft, when the archive says it was last modified. A published 
  doi string   The DOI of the version read, when it has one: an identifier that holds across archives.
  relation None ['primary', 'reuses'] REQ primary: the data the paper was published with; reuses: data the paper reuses from another study.
missing_datasets array   Datasets the paper's claims rest on that this attempt could not use; claims that need one are blocked with dat
  archive string   
  id string   
  name string   
  why string  REQ 
paper string  REQ 
date string  REQ 
entry string   The entry this attempt produced (its name), if any.
deprecated object   Set when the attempt no longer stands, for example because its claims were written without the paper's full te
 date string  REQ 
 reason string  REQ 
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("cells.py").read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80]
    s=s.replace(a,b)
r('''    c = pd.Series(list(by.values())).value_counts().to_dict()
    print(f"OUTCOME main reading: {by[(0, 1, 0)]} | 12 cluster readings: {c} | five seeds: {pd.Series(sd).value_counts().to_dict()}")
    if show and len(c) > 1:
        print("  by reading:", {f"{S.Maps.SMOOTH[a]} NN{n} (k={GM.size(a, n)})": v for (a, n, _), v in by.items()})''','''    cnt = lambda z_: pd.Series(list(z_)).value_counts().to_dict()
    dec, var = {k: v for k, v in by.items() if k[0] < 2}, {k: v for k, v in by.items() if k[0] >= 2}
    print(f"OUTCOME: {by[(0, 1, 0)]} | the six readings of O4: {cnt(dec.values())} | five seeds: {cnt(sd)} | variant, smoothness of the residuals after resampling to MNI: {cnt(var.values())}")
    if show and len(set(by.values())) > 1:
        print("  by reading (k: smallest cluster):", {f"{S.Maps.SMOOTH[a]} NN{n} k={GM.size(a, n)}": v for (a, n, _), v in by.items() if v != by[(0, 1, 0)]})''')
r('''"""Apply a criterion under the 12 readings of O4 and, for the main one, under five seeds."""''','''"""Apply a criterion under the six readings of O4 (residuals as the paper's script writes them, in functional space),
    under five seeds for the first one, and under six stricter variants."""''')
r('''            ax[i, j].set_title(f"{NAME''','''            lim_ = [np.flatnonzero(np.any([cut(AT[g]).any(q) for g in regions], 0)) for q in (0, 1)]
            if all(len(q) for q in lim_):
                ax[i, j].set_xlim(E[0] + lim_[0][0] - 12, E[0] + lim_[0][-1] + 12); ax[i, j].set_ylim(E[2] + lim_[1][0] - 12, E[2] + lim_[1][-1] + 12)
            ax[i, j].set_title(f"{NAME''')
r('''k = (md_["of either"] > g[0]) + (md_["of smaller"] > g[1])''','''k = int(md_["of either"] > g[0]) + int(md_["of smaller"] > g[1])''')
# medulla hands
r('''above = bsx & ~med & (zz > z.max())[None, None, :]
''','''above = bsx & ~med & (zz > z.max())[None, None, :]
ventral = np.zeros_like(med)                                # front half of each slice of the mask; the dorsal column nuclei are at the back
for k in np.flatnonzero(med.any((0, 1))):
    yy = np.flatnonzero(med[:, :, k].any(0)); ventral[:, yy[0] + len(yy) // 2 + 1:, k] = med[:, yy[0] + len(yy) // 2 + 1:, k]
''')
r('''medulla_contra=GM.n(s, med & CON[s]), brainstem''','''medulla_contra=GM.n(s, med & CON[s]), medulla_front_half=GM.n(s, ventral), brainstem''')
r('''GM.n(s, above, r) + GM.n(s, med & CON[s], r) > 0)''','''GM.n(s, above, r) + GM.n(s, med & CON[s], r) + GM.n(s, ventral, r) > 0)''')
r('''(np.argwhere((lab > 0) & bsx)[:, 2][[0]] if False else [int(v) - 72 for v in np.percentile(np.argwhere((lab > 0) & bsx)[:, 2], [0, 100])] if ((lab > 0) & bsx).any() else None))''','''[int(v) - 72 for v in np.percentile(np.argwhere((lab > 0) & bsx)[:, 2], [0, 100])] if ((lab > 0) & bsx).any() else None)''')
# foot
r('''f = lambda r: "reproduced" if GM.n("RF", bsx, r) == 0 else "not reproduced"
judge(f)''','''from scipy import ndimage
depth = ndimage.distance_transform_edt(bsx); cb_ = np.any([AT[f"cbl_a_{n}"] for n in LOB], 0)
for c in q:
    g = (lab == c) & bsx; i = tuple(np.round(np.argwhere(lab == c).mean(0)).astype(int))
    print(f"  cluster {c}: {int(g.sum())} of {int((lab == c).sum())} voxels in the brainstem, up to {depth[g].max():.1f} mm inside its edge, {int((g & (depth > 2)).sum())} more than 2 mm inside; z from {np.argwhere(g)[:, 2].min() - 72} to {np.argwhere(g)[:, 2].max() - 72}; in cerebellar lobules I to VI, VIIIa/b {int(((lab == c) & cb_).sum())}; center in a lobule {bool(cb_[i])}; highest t in the brainstem {GT['RF'][g].max():.1f}")
f = lambda r: "reproduced" if GM.n("RF", bsx, r) == 0 else "not reproduced"
judge(f)
def f2(r):
    lb = GM.lab("RF", r); return "not reproduced" if any(((lb == c) & bsx & (depth > 2)).any() for c in np.unique(lb[bsx]) if c) else "reproduced"
print("variant, counting only voxels more than 2 mm inside the brainstem's edge:"); judge(f2)
print("variant, medulla mask only: significant voxels", GM.n("RF", med), "in clusters", {int(c): int((lab[med] == c).sum()) for c in np.unique(lab[med]) if c})''')
r('''k = {s: bool(((H.sub == s) & (H.fdr == fam) & (H.ipsi > H.contra)).sum() == 2) if False else bool((H''','''k = {s: bool((H''')
r('''.ipsi > H[(H["sub"] == s) & (H.fdr == fam)].contra).all()) for s in FIVE}''','''.ipsi > H[(H["sub"] == s) & (H.fdr == fam)].contra).all()) for s in FIVE}''')
r('''print("largest cluster (any neighbour) in the right half:", worst)''','''print("largest cluster (any neighbour) in the right half:", worst)
print("OUTCOME (the right gracile nucleus lies in this half, so no cluster here means none in it):", "reproduced" if max(worst.values()) < 2 else "undecided without the nucleus")''')
r('''print(f"whole notebook: {(time''','''rows = [p for s in S.ALL for st, r in S.scans(s) for p in [S.oc_path(s, st, r)] + [S.func_path(s, st, r, e) for e in (1, 2, 3)] + [S.func_path(s, st, r, 1, "sbref"), S.func_path(s, st, r, 1).replace(".nii.gz", ".json"),
        f"derivatives/manual_ica/{s}/{s}_task-{S.STIMS[st]}_run-{r}_desc-icaclassification.tsv", f"derivatives/ica_components/{s}/{s}_task-{S.STIMS[st]}_run-{r}_desc-ica.tsv"]]
rows += [f"{s}/anat/{s}_T1w.nii.gz" for s in S.ALL] + [f"{s}/fmap/{s}_run-{r}_{k}.nii.gz" for s in S.ALL for r in (1, 2) for k in ("phasediff", "magnitude1")]
rows += ["participants.tsv", "derivatives/medulla_mask/space-MNI152NLin6ASym_desc-lowermedulla_mask.gz"] + [f"task-{v}_events.tsv" for v in S.STIMS.values()]
print(len(rows), "files read, with their ids in snapshot", S.TAG); print("\\n".join(f"{p} {S.files()[p]['id']}" for p in rows))
print(f"whole notebook: {(time''')
open("cells.py","w").write(s)
d=open("dev.py").read()
d=d.replace('    for s,t in cells[2:]:','    only=sys.argv[1:]\n    for s,t in cells[2:]:\n        if only and t and t[0].startswith("claim:") and t[0][6:] not in only: continue')
open("dev.py","w").write(d)
E
timeout 600 v/bin/python dev.py whole-brain-medulla-hands whole-brain-no-foot-brainstem subject-level-overlap subject-level-no-foot-brainstem subject-level-hand-lateralization cerebellum-hands insula-foot-only right-hand-fissure-cluster> dev2.log 2>&1; grep -n "Error" -B5 dev2.log|head -30; python3 - <<'E'
t=open("dev2.log").read()
i=t.index("claim:right-hand-fiss");j=t.index("files read, with");x=t[i:j]
print(x[:11000]); print(t[-200:])
E
date -u
```

```
264-    try: exec(s,ns)
265-         ^^^^^^^^^^
266-  File "<string>", line 6
267-    print(len(rows), "files read, with their ids in snapshot", S.TAG); print("
268-                                                                             ^
269:SyntaxError: unterminated string literal (detected at line 6)
claim:right-hand-fissure-cluster',)
within 5 mm: clusters with voxels there {7: 25}; lateral hand cluster is 3; cluster sizes {7: 152}; voxels shared with the right-foot map {7: 0}
   highest t there 5.8 at [-5.0, -21.0, 47.0] ; voxels above p < 0.001 26
OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'not reproduced': 3, 'reproduced': 3}
  by reading (k: smallest cluster): {'MNI ACF NN1 k=170': 'not reproduced', 'MNI ACF NN2 k=177': 'not reproduced', 'MNI ACF NN3 k=177': 'not reproduced'}
within 10 mm: clusters with voxels there {7: 102}; lateral hand cluster is 3; cluster sizes {7: 152}; voxels shared with the right-foot map {7: 0}
   highest t there 9.73 at [-7.0, -28.0, 45.0] ; voxels above p < 0.001 109
OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'not reproduced': 3, 'reproduced': 3}
  by reading (k: smallest cluster): {'MNI ACF NN1 k=170': 'not reproduced', 'MNI ACF NN2 k=177': 'not reproduced', 'MNI ACF NN3 k=177': 'not reproduced'}
within 15 mm: clusters with voxels there {7: 102}; lateral hand cluster is 3; cluster sizes {7: 152}; voxels shared with the right-foot map {7: 0}
   highest t there 9.73 at [-7.0, -28.0, 45.0] ; voxels above p < 0.001 111
OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'not reproduced': 3, 'reproduced': 3}
  by reading (k: smallest cluster): {'MNI ACF NN1 k=170': 'not reproduced', 'MNI ACF
[... 93 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo ` branch `attempt/reddy-2024`). Follow `docs/protocol.md` (version `pilot-21`) exactly: do Author steps 1 to 5, then `python tools/entry.py handover entries/reddy-2024` (step 6).

**Target**: doi:10.1093/cercor/bhae273 (Reddy, Clements, Brooks & Bright 2024, "Simultaneous cortical, subcortical, and brainstem mapping of sensory activation"), dataset OPENNEURO:ds005009 snapshot 1.0.0 (DOI 10.18112/openneuro.ds005009.v1.0.0). Claims file `claims/reddy-2024.yaml` (28 claims) is binding: do not change any statement, expected value or criterion.

User rules (keep applying):
- Do not read `docs/pilot-notes.md` or other attempts (only `fouke-2025` is allowed as format example).
- Read dataset files anonymously at `urls[0]` of the snapshot query, in memory. "Do not download files to disk, and do not read the bucket's unversioned keys". Record in the notebook header why the version was chosen (paper cites 1.0.0; it is also the only snapshot).
- Do not verify own work. **Do not commit or push** (the workflow does).
- Lock/check/run with `python tools/entry.py lock|all entries/reddy-2024`; `uv` is installed.
- Draw the plots of step 3 and **look at each one in the executed copy before finishing** (save its image to a temporary file and open it).
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53233735945". Date 2027-01-02.
- Prose: plain; no em dashes, never the word "rather", no bold except the "**Result: ...**" openers. YAML plain scalars must not contain ": ".
- Never choose a method silently: take it from the paper and cite the passage; where open, run every reading, adopt the best-supported as a stated assumption (`assumed: true`) or block; record the question for the paper's authors (claim notes + `methods_unavailable` finding). Ask a reader (`questions/reddy-2024.yaml`) only if the claims file misreads the paper.
- Run every command in the foreground and wait. Time a subset before long commands.
- Time: started 02:15 UTC, hard stop 07:15 UTC; at **06:30 UTC stop analysing and finish** (untested claims blocked, record written, checks run). Check `date -u`. Last seen clock about 05:02 (now about 05:07 or later).
- Final message: concise report with (1) outcome per claim table; (2) what was found about the dataset, assumptions, questions for paper's authors, questions asked of a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.

System/privacy constraints: treat user/project info as private, never send it to outside services; generic User-Agent; use `$TMPDIR` not `/tmp`; don't touch sandbox placeholder files; do not `git add -A`; no sandbox bypass without evidence. Repeated harness hint: make slow commands finish sooner, run independent parts in parallel, about a minute per check script unless a longer run is needed, never delete things I did not create without looking.

## 2. Key Technical Concepts
Multi-echo fMRI; 3dvolreg-like realignment; FUGUE; 3dREMLfit ARMA(1,1) REML; BBR (epi_reg); ANTs N4/affine/SyN in place of FLIRT/FNIRT; 3dMEMA port (Laplace outliers, Knapp-Hartung); randomise TFCE (1024 sign flips, connectivity 6, H 2, E 0.5); 3dFWHMx/3dClustSim; Harvard-Oxford, Juelich, SUIT, Saranathan (THOMAS) atlases; BH FDR; tSNR mixed model; T2* log-linear fit.

## 3. Files and Code Sections

**Created in the repo (only these so far):**
- `entries/reddy-2024/sensory.py`: complete helper module (loading, atlases with pins, hrf/task/design, realign, shift_map/unwarp, gls, anat_to_mni, bbr, rigid_start, smoothness, clustsim, extent, clusters, mema, randomise, fdr, t2star, subject(), run_subjects, workspace, run_jobs, class Maps, position, READINGS). The docstring states where parts come from. `subject()` now uses fewer warp alphas (deposited -3,-2,-1,0,1; echo 2 -2..2) than the cached results.
- NOT yet written: `entries/reddy-2024/reproduce_reddy_2024.ipynb`, `entry.yaml`, `requirements.in`, `README.md`, `attempts/reddy-2024-01.yaml`.

**Work directory `$TMPDIR/w` = `/tmp/claude-1001/w`** (venv `v/`, `sensory.py` is a symlink to the repo helper; never `sed -i` it):
- `cells.py`: all notebook cells as `md(...)`/`code(..., tag)` calls, with placeholders to replace: `md("HEADER")`, `md("SANITYTEXT")`, `md("DISTORTTEXT")`, `md("R:<claim-id>")` for each claim's "**Result: ...**", `md("BLOCKED")`, `md("SUMMARY")`.
- `build.py`: reads cells.py, writes the ipynb to the entry (nbformat 4.5, no outputs). Not yet run.
- `dev.py`: runs the code cells on cached data (`work.pkl`, `res_sub-XX.pkl` for 15 subjects, `J.pkl` cached group jobs), output in `dev.log`, figures `fig_*.png` (sheets sheet0..3.png). Run with `timeout 900 v/bin/python dev.py > dev.log 2>&1`. With J.pkl cached it takes about 1 to 2 min.
- Code repos read: `BrightLab-ANVIL/Reddy_SensoryWholeBrain`, `PreProc_BRAIN` clones; `3dMEMA.R` (AFNI_23.2.12); `randomise.cc`, `newimagefns.h`, `fugue.cc`.

**Entry format** (from fouke-2025): entry.yaml has schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks (path, title, runtime_minutes), helpers, related (`openneuro:ds005009/1.0.0` relation uses_data; `doi:10.1093/cercor/bhae273` relation reproduces). Attempt record: schema_version 3, id reddy-2024-01, datasets [archive openneuro, id ds005009, version 1.0.0, doi 10.18112/openneuro.ds005009.v1.0.0, relation primary], paper, date, entry, provenance (kind, accountable.name, agent {harness, model, protocol}, runner {platform, url}), inputs [{what, source}], outcomes [{claim, outcome, notebook, output: claim:<id>, measured, notes, deviations, assumed, blocked_by, data}], findings. Check `schemas/attempt.schema.json` and `entry.schema.json` for exact fields (kinds, about, severity, notebook, output). requirements.in needs: antspyx, matplotlib, nibabel, numba, numpy, pandas, requests, scikit-image, scipy, statsmodels.

**Outside inputs to record (pinned):** FSL atlases conda package fsl-data_atlases-2103.0-0.tar.bz2, sha256 3ac89f5f67de84054e1e576c9ad5f7ef6f562cef7b2504a3fa992c079cf72f8c; TemplateFlow MNI152NLin6Asym res-01 T1w (versionId NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS) and brain mask (NrTjeufazpyuZm_OD1NIUQeWkaVWM4hr); Saranathan atlas via netstim/leaddbs commit 8f6c40057a9c5094ef5ef2a9333c4eda7d7e2e69 `ext_libs/dsi_studio/atlas/human/THOMAS.nii.gz` (CC0, MNI 2009b grid; Zenodo 5499504 is restricted, files 403/404); paper's code commits b4f5aac35459b076f20a72baab2b8d0aebf1c84a and 4cbe1dc3b704b6532ba6435cc17a8406333581f0. Also method sources: AFNI_23.2.12 3dMEMA.R and FSL randomise source.

## 4. Errors and fixes
- N4 failed for 64-channel-coil T1 (sub-11): fixed by a second pass inside the affine brain mask. Header start unsafe (sub-13 about 13 mm off): MI rigid start before BBR.
- mema ZeroDivisionError: added `error_model="numpy"`. `sed -i` had replaced the symlink with a stale copy; relinked.
- REML step halving looped forever on infinite step: a command hung 1 h (03:49 to 04:49). Fixed with an isfinite guard; always use `timeout`.
- Overlap claim bug (NOT YET FIXED in cells.py): `(md_["of either"] > g[0]) + (md_["of smaller"] > g[1])` adds numpy booleans and gives 1; wrap each in `int(...)`; outcome then is `reproduced`.

## 5. Problem Solving: checks run and what they showed
- Files: 1121, 37.3 GB, only snapshot 1.0.0. 15 participants (6 M, 25.5 +/- 2.6 y), 60 scans, 20 per stimulus, all expected files present. Derivatives hold combined series (225 volumes), ICA components, manual labels, medulla mask. Labels match component tables, no NaN. All combined series have 225 volumes.
- Events: one file for all three tasks, onsets 30 to 470 s every 40 s, 20 s. Field maps of sub-11 to sub-15 stored twice (15 pairs; one session, harmless). No duplicate bold.
- Medulla mask: 4532 voxels, z -72 to -48.
- Synthetic tests passed: gls equals dense GLS; null t SD 1.057 (theory 1.005), false positives 0.00185 at 0.001; mema null 0.0012 at 0.001, 0.053 at 0.05; TFCE equals scipy version (diff 2e-13); SPM and FSL HRF correlation 1.000000 (O2 readings are identical).
- Clock: best shift -2 s in 33 scans, 0 in 15, -4 in 7; beyond 4 s in sub-08 RF run 1 (-8), sub-10 RH run 2 (-10), sub-15 RF run 2 (+14), where timing could not be established by this test.
- O3: deposited run 2 is on its own grid (same-voxel correlation 0.06 to 0.71 in sub-01 to sub-10, 0.84 to 0.97 after registration), so reading (b) is what the deposit shows; (a) cannot be run on it.
- O1: authors' labels are in the dataset and decide.
- Realignment, BBR, SyN visually good (T1 to template correlation 0.75 to 0.80).
- **Distortion finding**: deposited combined images carry the field-map correction with sign +1 (fugue default `y`, whereas BIDS says `j-`): temporal correlation with corrected echo 2 highest for +1 in 60/60 scans (0.79 vs 0.734 none vs 0.704 for -1). BBR cost of the deposited image is lowest at extra shift -1 to -2 in 30/30 sessions; uncorrected echo 2 fits better with -1 than +1 in 30/30, and no shift beats +1 in 30/30. 99th percentile shift 3.05 voxels (2.32 to 3.83). So the correction seems applied in the wrong direction, about doubling the distortion. Planned severity `major`, about data, output tag `finding-distortion-direction`. The analysis keeps deposited images as the paper used them.
- 3dMEMA 23.2.12: `-max_zeros` appears to be read but never used (line 979, 2323); variant "as coded" run. This is about AFNI, mention in deviations.
- Group scripts never set `sub_ID` (noted in claims file; possible code_mismatch finding).
- Full subject stage took 41 min with 4 processes; group 5.2 min; all rest about 1 min. Expected whole notebook about 45 to 50 min (limit 60).

**Results from dev run (main reading: native residual ACF, faces, smallest cluster 56; 9547/13501/5030 significant voxels RH/LH/RF). Five seeds gave the same outcome for every claim. The claims file's O4 readings are residuals of the subject models (native; the script writes them with -Rerrts and only beta/t are moved to MNI): 6 readings (ACF or FWHM x NN1 to 3), all agree on every claim. MNI-space smoothness readings (clusters 170 to 177 ACF, 86 FWHM) are my variants, do not decide:**
- s1-contralateral: reproduced (S1all contra 1549/2913/1153; all 12).
- s1-somatotopy: reproduced (hand 44.9/33.0 mm, foot 7.5/2.0 mm from midline; all 12).
- s2-activation: reproduced (RH 533 L/46 R; LH 104 L/264 R; RF 61 L/0 R); MNI ACF variants not reproduced, MNI FWHM NN1 partial.
- s2-somatotopy: reproduced (hand x -47.6/-49, foot -32.8/-33); MNI ACF not.
- right-hand-fissure-cluster: reproduced (separate 152-voxel cluster, 102 within 10 mm, 25 within 5; peak t 9.73 at -7,-28,45, lower than paper's S1 foot area; no overlap with foot); MNI ACF not.
- m1-contralateral: reproduced (227/1269/1038; all 12). m1-somatotopy: reproduced (all 12).
- thalamus-hands: reproduced (pulvinar 358 vs VPL 165; LH 242 vs 206; all 12).
- thalamus-foot-subthreshold: partially_reproduced (81 significant left thalamus voxels; VPL p<0.005 118/401 = 29.4%, right VPL 0/385, brain 0.80%); MNI ACF variants reproduced.
- thalamus-hand-medial-to-foot: reproduced (hand -14.6/-14.0, foot -16.5/-16.0; all 12).
- cerebellum-hands: reproduced; cerebellum-foot: reproduced (I-IV 1726, VIIIb 387; O6 b 839/299); all 12, both O6.
- cerebellum-right-hand-contralateral: not_reproduced (0 voxels in clusters; 60 above p<0.001 unclustered for RH, 17 LH, 0 RF; peak t 13.13), all 12.
- putamen-contralateral: reproduced (147/529/93). putamen-somatotopy: reproduced (hand z -1.8/-2, foot 9.5/11). MNI ACF NN1/NN2 fall short on both.
- insula-foot-only: partially_reproduced (foot 50 left posterior, RH 52 left posterior, LH 0; foot insula cluster is the same cluster as S2); MNI FWHM variants reproduced, MNI ACF not.
- whole-brain-medulla-hands: partially_reproduced at present (RH 221 ipsi, 2 contra; LH 60 ipsi, 0 contra, none above mask). Planned addition below.
- whole-brain-no-foot-brainstem: not_reproduced (431 brainstem voxels; cluster of 1485 centered 18.3,-31.9,-27.0 with 418 in brainstem, others 428/9 and 393/4; 4 in right medulla, highest t 6.86), all 12.
- brainstem-ipsilateral-clusters: partially_reproduced (RH 251 voxels 97% ipsi, LH 60 93%, RF 37 only 22% ipsi, center -1.2,-37,-59.3, peak -1,-35,-62); variants same.
- brainstem-nuclei: **blocked, data_missing** (Adil 2021 atlas needs login credentials at civmvoxport.vm.duke.edu; Paxinos is a book; no public MNI version found on Zenodo, figshare, GitHub or Lead-DBS). No cell yet beyond the "BLOCKED" text.
- brainstem-clusters-distinct: reproduced (RH and RF share 2 voxels, others 0; measured 2).
- brainstem-hand-foot-position: reproduced (hand 3.9/6.0, z -65.8/-66; foot |1.2|/|1.0|, z -59.3/-62), note foot is on the left.
- paired-hands-whole-brain: reproduced (7/7 both contrasts); MNI ACF partial.
- paired-hands-brainstem: partially_reproduced (R-L 119 voxels, all right, lowest p 0.0039; L-R 10 voxels, lowest p 0.002).
- tsnr-improvement: reproduced (brain 60.8/88.7/114.3, brainstem 35.1/54.1/71.3; paper 59/87/113, 33/53/69; all p far below 1e-4; 60/60 scans each).
- me-ica-degrees-of-freedom: reproduced (213; 181, 170.75, 190.5; 32 rejected median).
- optimal-echo-time: partially_reproduced (S1 53.1, S2 54.1, thalamus 45.4, putamen 39.7, cerebellum 46.6/48.5, medulla 65.3 ms; 5 of 6 in 45 to 66; same for all readings).
- subject-level-hand-lateralization: reproduced (sub-06 7/0 and 5/0; sub-10 5/0 and 5/4; both FDR families).
- subject-level-no-foot-brainstem: reproduced (no cluster of 2+ voxels anywhere in the right half of the mask, so true wherever the gracile borders are; sub-10 has one voxel at x=2.0, t=5.3, as in Supplementary Figure 5).
- subject-level-overlap: reproduced after the bool fix (medians 0.040/0.192 vs group 0/0; sub-10 no thalamus or putamen activity, as the paper says).

Claims using atlases keep `data` as the claims file (default dataset).

## 6. All user messages
- The opening task message (full instructions summarised in section 1).
- "Tool loaded." (automatic, after ToolSearch.)
- This summary request (text only, no tools; record each check run and anything changed that I did not create).
No other user feedback. Harness notes repeatedly asked for faster commands.

Nothing that I did not create was changed: in the repo only `entries/reddy-2024/` was added.

## 7. Pending Tasks
1. Edit `cells.py`: 
   - fix the overlap bool sum (`int()`);
   - `judge`: report the 6 native readings as deciding and the 6 MNI ones as variants;
   - whole-brain-medulla-hands: add count of significant voxels in the ventral half of the medulla mask (outside the dorsal nuclei) per hand, and use it in the "outside" test, stated as an assumption about anatomy;
   - whole-brain-no-foot-brainstem: print whether the cluster's center is in a cerebellar label and how deep its brainstem voxels lie from the mask's edge, and excluding cerebellum-centered clusters;
   - remove leftover `if False else` code; simplify group plots if time (t-map panels are small; consider cropping slices);
   - add a short brainstem-nuclei blocked section.
   Re-run dev.py and check.
2. Write all markdown placeholders (header with file ids/version reason and claims table, sanity text, distortion text, Results, blocked, summary with the required sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.").
3. Run build.py; write entry.yaml, requirements.in, README.md (same sentence, which checks were made); `python tools/entry.py lock`, `check`.
4. Start the full `python tools/entry.py all entries/reddy-2024` as soon as possible (about 50 min; must finish well before 07:15), in the foreground with a timeout. Write `attempts/reddy-2024-01.yaml` in a parallel tool call in the same message.
5. After the run: confirm numbers against conclusions (ANTs may vary slightly), extract and view every figure, update the record, re-check, then `python tools/entry.py handover entries/reddy-2024`.
6. Final report. Protocol points to mention: seed of a simulation shared by many claims (used s1-contralateral's); paper's tools not installable from a lock file, so ported; clash between "foreground" and run length; O4 input space not settled; field-map finding severity; where the nuclei atlas is missing; criterion wording on cerebellar clusters "reported apart".

Findings to record: distortion direction (data, major); three scans with unconfirmed timing (data, minor or major at most); deposited run 2 not in run 1 space / derivatives undocumented, motion parameters and T2* maps not deposited, no README description of derivatives (metadata_insufficient, minor); thalamus Results/Discussion contradiction (paper_inconsistency); group scripts' `sub_ID` and no fugue direction (code_mismatch); open cluster settings/nuclei method (methods_unavailable, as a question to the authors).

## 8. Current Work
I had just viewed the four contact sheets of dev figures. All plots rendered and agree with the printed numbers; group t-map panels are small, sanity and finding plots are clear. I was about to apply the edits of item 1 and write the text.

## 9. Optional Next Step
Check `date -u`, apply the cells.py edits, re-run dev.py with the cached pickles (under 2 min), fill in the text, build, lock, and start the full run. From my last messages: "Found one bug: numpy booleans added together gave 1 where it should be 2 in the overlap claim, so that claim is reproduced." and "test it on the cached results, and start the full run by about 05:30."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b491f2a8-b8a2-414a-80c8-f6bd3c07306e.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("cells.py").read()
i=s.index('print(len(rows), "files read'); j=s.index('print(f"whole notebook',i)
print(repr(s[i:j]))
s=s[:i]+'print(len(rows), "files read, with their ids in snapshot", S.TAG)\nfor p in rows: print(p, S.files()[p]["id"])\n'+s[j:]
open("cells.py","w").write(s)
E
grep -n "whole-brain-medulla-hands" cells.py; grep -n 'md(' cells.py; grep -n -A45 'ventral = np.zeros' cells.py; cat build.py
cd -; python3 - <<'E'
import re
t=open("claims/reddy-2024.yaml").read(); i=t.index("whole-brain-medulla-hands"); print(t[i-10:i+3000])
E
```

```
'print(len(rows), "files read, with their ids in snapshot", S.TAG); print("\\n".join(f"{p} {S.files()[p][\'id\']}" for p in rows))\n'
436:md('### whole-brain-medulla-hands\n\n> In the whole-brain group analysis, brainstem activation was detected in the ipsilateral medulla for right- and left-hand stimuli ... However, areas of significant activation encompassed a large region, not specific to the cuneate nuclei associated with hand sensation')
456:''', "claim:whole-brain-medulla-hands")
457:md("R:whole-brain-medulla-hands")
1:md("HEADER")
29:md('''
79:md("SANITYTEXT")
101:md("DISTORTTEXT")
102:md('''
185:md('## Claims\n\n### s1-contralateral\n\n> significant group-level cortical activation was found in the contralateral S1 for all sensory stimuli')
199:md("R:s1-contralateral")
200:md('### s1-somatotopy\n\n> Right-foot activity was located next to the inter-hemispheric fissure, with right-hand activity found laterally, aligning with the respective regions of the sensory homunculus')
227:md("R:s1-somatotopy")
228:md('### s2-activation\n\n> Secondary somatosensory cortex (S2) activity was also seen for all stimuli; hand stimuli demonstrated bilateral activity, and the foot stimulus demonstrated only contralateral activity')
239:md("R:s2-activation")
240:md('### s2-somatotopy\n\n> Foot activation was observed medial to hand activation in S2')
255:md("R:s2-somatotopy")
256:md('### right-hand-fissure-cluster\n\n> For the right-hand task, a small region of activation was also seen next to the inter-hemispheric fissure')
272:md("R:right-hand-fissure-cluster")
273:md('### m1-contralateral\n\n> all stimuli had significant activation in the contralateral primary motor cortex (M1) in the precentral gyrus')
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md; head -c 5000 attempts/fouke-2025-01.yaml; grep -n -i "severity\|critical" docs/protocol.md | head -30; grep -n -i "handover" docs/protocol.md | head; sed -n 1,60p claims/reddy-2024.yaml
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
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; (timeout 600 v/bin/python dev.py > dev.log 2>&1; grep -n "Error" dev.log|head; python3 - <<'E'
import re
t=open("dev.log").read()
for m in re.finditer(r"===== \(?(.*?)\)?\n(.*?)(?=\n=====|\Z)",t,re.S):
    o=[l[:330] for l in m[2].split("\n") if "OUTCOME" in l]
    print(m[1]); print("\n".join("   "+x for x in o))
i=t.index("===== ('sanity") if "===== ('sanity" in t else 0
print(t[i:i+7000]); print(t[-700:])
E
date -u)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1,184p cells.py | cut -c1-400; sed -n 1,45p sensory.py
```

**Agent calls Bash**

```bash
cd  sed -n 60,140p claims/reddy-2024.yaml; sed -n 570,665p docs/protocol.md; grep -n "def \|hash\|sha" tools/entry.py | sed -n 1,80p
```

```
'sanity',

'sanity',

'finding-distortion-direction',



'claim:s1-contralateral',
   OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'reproduced': 6}
'claim:s1-somatotopy',
   OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'reproduced': 6}
'claim:s2-activation',
   OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'not reproduced': 3, 'reproduced': 2, 'partially reproduced': 1}
   OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'not reproduced': 3, 'reproduced': 2, 'partially reproduced': 1}
'claim:s2-somatotopy',
   OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'not reproduced': 3, 'reproduced': 3}
   OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'not reproduced': 3, 'reproduced': 3}
'claim:right-hand-fissure-cluster',
   OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'not reproduced': 3, 'reproduced': 3}
[... 136 more lines not kept]
```

```
md("HEADER")
code('''
import time, zlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
import sensory as S

pd.set_option("display.width", 220); pd.set_option("display.max_columns", 60); pd.set_option("display.max_rows", 200)
COL = {"RH": "#D55E00", "LH": "#0072B2", "RF": "#009E73"}
NAME = {"RH": "right hand", "LH": "left hand", "RF": "right foot"}
started = time.time()
AT, aff = S.atlases()
W = S.workspace(AT, aff)
keep, brain = W["keep"], W["brain"]
L, Rt = AT["_left"], AT["_right"]
print("snapshot files:", len(S.files()), "; atlas region volumes (mm3):")
print({k: int(v.sum()) for k, v in AT.items() if not k.startswith("_")})
[... 209 more lines not kept]
```

```
#   difference of 2.46 ms; fugue with its default direction.
# - M2, subject model (Subject-level model; x.GLM_REML_ICA.sh). One model per subject and stimulus over
#   both runs, 3dREMLfit: Legendre polynomials to order 4 per run (-polort 4), six motion parameters
#   demeaned per run and stacked over runs, each run's rejected components as they are, padded with
#   zeros in the other run, and the demeaned task regressor, which is the brushing blocks convolved
#   with the canonical double-gamma HRF (O2). It gives one beta and one t map.
# - M3, standard space (Whole-brain group analysis; the PreProc_BRAIN scripts). epi_reg with the field
#   map, flirt (12 parameters) and fnirt (T1_2_MNI152_2mm), the transforms concatenated, beta and t
#   maps resampled to the 1 mm MNI template by applywarp at its default interpolation.
# - M4, whole-brain group (same section; x.GLM_Group_WholeBrain.sh). 3dMEMA on beta and t maps, one
#   sample, 10 subjects per stimulus, -max_zeros 0.25 -model_outliers -unequal_variance. Right-sided,
#   p < 0.001, cluster-level alpha < 0.05 with 3dFWHMx, 3dClustSim and 3dClusterize (O4). "Significant
#   voxels" of a whole-brain map are those in the clusters that pass.
# - M5, brainstem group (Brainstem-specific group analysis; x.GLM_Group_Brainstem.sh). FSL randomise
#   on the beta maps inside the medulla mask, one sample (-1), TFCE (-T), 1024 permutations,
#   right-sided, family-wise corrected p < 0.05 (TFCE_corrp).
# - M6, medulla mask (same section). Harvard-Oxford brainstem at 50%, slices above the cuneate and
#   gracile nuclei removed by hand, and the mask extended down to the lower limit of the MNI
#   template (O5).
# - M7, "activity in a region". The paper judges it by eye, against atlas outlines (Figures 2 and 3).
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 688,730p tools/entry.py; python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/"+"reproduce_fouke_2025.ipynb"))
m=["".join(c["source"]) for c in n["cells"] if c["cell_type"]=="markdown"]
print(m[0][:2500]); print([x[:500] for x in m if "**Result" in x][:3]); print(m[-1][:1500])
E
python3 -c "
import yaml
for c in yaml.safe_load(open('claims/reddy-2024.yaml'))['claims']: print(c['id'],'|',c['statement'],'|',c.get('expected'),'|',c.get('data'),'|',c['criterion'][-160:] if 'pen details' in c['criterion'] else '')"
sed -n '/brainstem-nuclei/,/^- id: brainstem-clusters/p' claims/reddy-2024.yaml
```

```
# --- handover -----------------------------------------------------------------

def strip_conclusions(nb):
    """The notebook without the author's conclusions, for a verifier's first round."""
    kept = []
    for cell in nb.cells:
        text = cell.source.lstrip()
        if cell.cell_type == "markdown" and text.startswith("## Summary"):
            break
        if cell.cell_type == "markdown" and text.startswith("**Result:"):
            continue
        kept.append(cell)
    nb.cells = kept
    return nb


def handover(entry_dir: Path, output_dir: Path) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    target = output_dir / "handover"
    target.mkdir(parents=True, exist_ok=True)
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
t=open("dev.log").read()
def sec(a,n=3500):
    i=t.index("'"+a+"'"); j=t.find("\n=====",i); print(t[i:min(j,i+n)]); print('----')
for a in ["finding-distortion-direction","claim:brainstem-ipsilateral-clusters","claim:paired-hands-brainstem","claim:brainstem-clusters-distinct","claim:optimal-echo-time","claim:subject-level-overlap","claim:thalamus-foot-subthreshold","claim:cerebellum-right-hand-contralateral","claim:paired-hands-whole-brain"]: sec(a)
i=t.index("best shift (s), scans"); print(t[i:i+3800])
E
```

```
'finding-distortion-direction',)
volume-by-volume correlation of corrected echo 2 with the deposited series, mean over 60 scans: {'tcorr-1': np.float64(0.704), 'tcorr+0': np.float64(0.734), 'tcorr+1': np.float64(0.79)} ; highest for +1 in 60 of 60
sessions: 30
mean cost, deposited image against extra shift: {-3.0: 0.7605, -2.5: 0.7519, -2.0: 0.7472, -1.5: 0.7481, -1.0: 0.7529, -0.5: 0.7596, 0.0: 0.7651, 0.5: 0.7787, 1.0: 0.791} ; best: {-2.0: 20, -1.5: 9, -1.0: 1}
mean cost, uncorrected echo 2 against shift: {-2.0: 0.7514, -1.5: 0.7439, -1.0: 0.74, -0.5: 0.7403, 0.0: 0.7425, 0.5: 0.7575, 1.0: 0.7723, 1.5: 0.7862, 2.0: 0.7991} ; best: {-1.0: 15, -0.5: 12, 0.0: 3}
uncorrected echo 2: -1 fits better than +1 in 30 sessions, no shift better than +1 in 30
99th percentile of the absolute shift in the brain (voxels of 1.73 mm): 3.05 range 2.32 3.83
----
'claim:brainstem-ipsilateral-clusters',)
the dataset's mask:
  stimulus  voxels  ipsilateral  share  lowest_p  tmax                              center_and_peak
right hand     251          244   0.97    0.0029  8.03   [[3.9, -44.4, -65.8], [6.0, -43.0, -66.0]]
 left hand      60           56   0.93    0.0029 10.81 [[-2.2, -45.2, -66.2], [-3.0, -47.0, -68.0]]
right foot      37            8   0.22    0.0107  6.91 [[-1.2, -37.0, -59.3], [-1.0, -35.0, -62.0]]
OUTCOME partially reproduced
variant, top -4 mm:
  stimulus  voxels  ipsilateral  share  lowest_p  tmax                              center_and_peak
right hand     273          265   0.97    0.0029  8.03   [[3.9, -44.4, -65.7], [6.0, -43.0, -66.0]]
 left hand      60           56   0.93    0.0029 10.81 [[-2.2, -45.2, -66.2], [-3.0, -47.0, -68.0]]
right foot      37            8   0.22    0.0117  6.91 [[-1.2, -37.0, -59.3], [-1.0, -35.0, -62.0]]
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > texts.py <<'E'
import yaml
C=yaml.safe_load(open("claims/reddy-2024.yaml"))["claims"]
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the\ndifferences from the paper's method."
# outcome, text
R={
"s1-contralateral":("reproduced","Significant voxels in the contralateral postcentral gyrus: right hand 1549, left hand 2913, right foot 1153 (1 mm voxels). The six readings of the cluster settings (O4) and the variants agree."),
"s1-somatotopy":("reproduced","The right-hand activity lies 44.9 mm (center) and 33.0 mm (peak) from the midline, the right-foot activity 7.5 and 2.0 mm. Both readings of O7 and all cluster settings agree."),
"s2-activation":("reproduced","Right hand 533 voxels in left and 46 in right S2, left hand 104 left and 264 right, right foot 61 left and none right. The six readings of O4 agree. The small clusters (46 and 61 voxels in the region) do not all survive the stricter variants, in which the smoothness is taken after resampling to MNI space."),
"s2-somatotopy":("reproduced","In left S2 the hand activity is at x = -47.6 mm (center) and -49 (peak), the foot activity at -32.8 and -33. The six readings of O4 and both of O7 agree. Under the strictest variants (smallest cluster 170 voxels or more) the foot has no S2 cluster and the comparison cannot be made."),
"right-hand-fissure-cluster":("reproduced","A separate right-hand cluster of 152 voxels lies at the fissure, with 102 of its voxels in left S1 within 10 mm of the midline (25 within 5 mm). Its peak is t = 9.73 at (-7, -28, 45), and it shares no voxel with the right-foot map. All six readings of O4 keep it. It falls below the smallest cluster of the strictest variants (170 or more)."),
"m1-contralateral":("reproduced","Significant voxels in the contralateral precentral gyrus: right hand 227, left hand 1269, right foot 1038. All readings agree."),
"m1-somatotopy":("reproduced","For each stimulus the M1 activity lies in front of the S1 activity, and in M1 the foot activity is nearer the midline than the hand activity, under both readings of O7 and all cluster settings. The first part holds almost by anatomy, since the region is the gyrus in front; the distance from the midline is the informative part."),
"thalamus-hands":("reproduced","Right hand: 358 significant voxels in the left pulvinar against 165 in the left VPL. Left hand: 242 in the right pulvinar against 206 in the right VPL. All readings agree. The activity extends into the VPL, so the match to the pulvinar is rough, as the paper says."),
"thalamus-foot-subthreshold":("partially reproduced","The second part holds: at p < 0.005 without clustering, 118 of 401 voxels of the left VPL are active (29.4%), none of 385 in the right VPL, and 0.80% of the brain. The first part does not: here 81 voxels of the left thalamus belong to a cluster that passes the threshold, under all six readings of O4. The effect is stronger than the paper reports. In the strictest variants the cluster does not pass and both parts hold."),
"thalamus-hand-medial-to-foot":("reproduced","In the left thalamus the hand activity is at x = -14.6 mm (center) and -14.0 (peak), the foot activity at -16.5 and -16.0. This agrees with the Discussion and Figure 3 and not with the sentence of the Results that puts the foot medial to the hand. The difference is about 2 mm, about one acquired voxel."),
"cerebellum-hands":("reproduced","Each hand has significant voxels in the ipsilateral lobules V and VI (right hand 1919 and 1515, left hand 2479 and 1955) and VIIIa and VIIIb (556 and 1163, 440 and 1588), and none on the other side. Both readings of O6 and all cluster settings agree."),
"cerebellum-foot":("reproduced","The right foot has 1726 significant voxels in right lobules I to IV and 387 in right VIIIb (839 and 299 with the 50% regions of O6 b). All readings agree."),
"cerebellum-right-hand-contralateral":("not reproduced","No significant voxel lies in the left lobules VIIIa/b for the right hand, under any reading. The effect is there below the cluster threshold: 60 voxels are above p < 0.001 (highest t 13.13), against 17 for the left hand on its contralateral side and none for the foot. They form groups smaller than the smallest significant cluster, so a small difference in registration or cluster size could bring the paper's result back."),
"putamen-contralateral":("reproduced","Significant voxels in the contralateral putamen: right hand 147, left hand 529, right foot 93. The six readings of O4 agree. In two of the strictest variants one stimulus falls short."),
"putamen-somatotopy":("reproduced","In the left putamen the foot activity is at z = 9.5 mm (center) and 11 (peak), the hand activity at -1.8 and -2. The six readings of O4 and both of O7 agree."),
"insula-foot-only":("partially reproduced","The right foot has 50 significant voxels in the left posterior insula, as the paper says. The right hand has 52 there too (highest t 7.55), where the paper reports none, and the left hand has none. This is so under the six readings of O4. In the variants with a smallest cluster of 86 the hand voxels drop out and the claim holds; in those of 170 or more the foot voxels drop out as well. The foot voxels of the insula and of S2 are one cluster here, so \"distinct from S2\" is not seen."),
"whole-brain-medulla-hands":("partially reproduced","Both hands activate the ipsilateral medulla: 221 voxels for the right hand, 60 for the left. That part holds under every reading. The second part, voxels outside the cuneate nuclei, can be tested only in places that cannot be cuneate nucleus (the other side, above the mask, the front half of the mask), because no atlas of the nuclei could be had (see brainstem-nuclei). The right hand has such voxels (2 on the other side, 10 in the front half). The left hand has none with clusters by faces, the reading adopted here, and has some under the four readings with wider neighbours, which would give reproduced. The choice of faces is an assumption: the paper names no neighbour rule."),
"whole-brain-no-foot-brainstem":("not reproduced","The right-foot map has 431 significant voxels inside the brainstem region, under every reading at least that many. They belong to clusters centered in the cerebellum: 418 come from one cluster of 1485 voxels centered at (18, -32, -27), the others from two clusters that touch the region's edge with 9 and 4 voxels. The large one is not an edge effect only: it reaches 4.7 mm into the region, 143 voxels being more than 2 mm inside. No cluster is centered in the brainstem, and in the medulla only 4 voxels are significant, so the paper's sentence may have meant clusters of the brainstem's own; the criterion counts any significant voxel. The highest t in the right medulla is 6.86."),
"brainstem-ipsilateral-clusters":("partially reproduced","All three stimuli give significant voxels in the medulla (right hand 251, left hand 60, right foot 37). The two hands are on the side of the stimulus (97% and 93% of voxels). The foot is not: 8 of its 37 voxels are on the right, and its center (x = -1.2 mm) and peak (x = -1.0) lie just left of the midline. That offset is less than one acquired voxel (1.73 mm). Moving the top of the mask by 4 mm does not change the outcome."),
"brainstem-clusters-distinct":("reproduced","Right hand and right foot share 2 voxels (paper 1, tolerance 1), and no other pair shares any. With the top of the mask 4 mm higher they share none."),
"brainstem-hand-foot-position":("reproduced","The right-hand activity is farther from the midline than the foot activity (3.9 against 1.2 mm by center, 6.0 against 1.0 by peak) and lower (z = -65.8 against -59.3, and -66 against -62). The foot activity lies just left of the midline, as noted above."),
"paired-hands-whole-brain":("reproduced","All seven regions are active in both contrasts, under the six readings of O4 and both of O6. In the strictest variants some regions drop out."),
"paired-hands-brainstem":("partially reproduced","Right over left gives 119 significant voxels, all on the right (lowest corrected p 0.0039). Left over right, subthreshold in the paper, gives 10 significant voxels here, all on the left (lowest corrected p 0.002)."),
"tsnr-improvement":("reproduced","Mean tSNR rises from 60.8 (single echo) to 88.7 (combined) to 114.3 (ME-ICA) in the brain, and from 35.1 to 54.1 to 71.3 in the brainstem; the paper gives 59, 87, 113 and 33, 53, 69. Every step is far below p = 0.0001 after correction and is seen in all 60 scans."),
"me-ica-degrees-of-freedom":("reproduced","213 degrees of freedom without rejected components. With them the median is 181, with quartiles 170.75 and 190.5 (paper 181, 171, 191). The component labels of the dataset are therefore the ones the paper used."),
"optimal-echo-time":("partially reproduced","Median T2* is 53 ms in S1, 54 in S2, 45 in the thalamus, 40 in the putamen, 47 in the cerebellum (49 with O6 b) and 65 in the medulla. Five of six lie in the range widened by 10% (45 to 66 ms), the putamen does not, and only S1 and S2 lie within 50 to 60 ms. The paper does not name its \"relevant regions\"."),
"subject-level-hand-lateralization":("reproduced","sub-06 has 7 significant voxels on the right and none on the left for the right hand, and 5 on the left and none on the right for the left hand. sub-10 has 5 and 0, and 5 and 4. Both families for the false discovery rate agree. Of the others, sub-08 shows it, sub-09 under one family, and sub-07 has no significant voxel."),
"subject-level-no-foot-brainstem":("reproduced","No subject has two touching significant voxels for the foot anywhere in the right half of the medulla mask, under either family and either neighbour rule. The gracile nucleus on the right lies inside that half, so the result holds wherever its borders are, and the missing atlas does not matter. sub-10 has one single voxel beside the midline (x = 2.0 mm, t = 5.3), as in Supplementary Figure 5."),
"subject-level-overlap":("reproduced","The median overlap of hand and foot over the five subjects is 0.040 of the voxels active for either and 0.192 of the smaller set; in the group maps it is 0 by both measures (one shared voxel). Subjects vary (0 to 0.24). sub-10 has no significant voxel in the thalamus or putamen, as the paper says."),
}
import re,textwrap
def wrap(s): return "\n".join(textwrap.wrap(s,110,break_long_words=False,break_on_hyphens=False))
NUC="""### brainstem-nuclei

> Left- and right-hand stimuli demonstrated significant positive clusters in the ipsilateral cuneate nuclei. The right-foot stimulus demonstrated a significant positive cluster in the ipsilateral gracile nucleus"""
NUCR="**Result: blocked (data missing).** "+"The test needs the borders of the cuneate and gracile nuclei in MNI space. The paper's two sources cannot be had: the atlas of Adil et al. (2021) is served only to registered users, and Paxinos et al. (2012) is a printed book. No public version in MNI space was found on Zenodo, figshare, GitHub or in Lead-DBS. The positions of the clusters are given under brainstem-ipsilateral-clusters. The hands lie on the correct side and low in the back of the medulla; the foot activity lies at the midline, slightly left, so a gracile nucleus on the right would hold at most 8 of its 37 voxels."
HEAD=f"""# Simultaneous cortical, subcortical and brainstem mapping of sensory activation (Reddy et al. 2024)

Tests the claims of Reddy NA, Clements RG, Brooks JCW, Bright MG (2024), *Cerebral Cortex*,
[doi:10.1093/cercor/bhae273](https://doi.org/10.1093/cercor/bhae273), on
[OPENNEURO:ds005009](https://openneuro.org/datasets/ds005009/versions/1.0.0), snapshot 1.0.0
(doi:10.18112/openneuro.ds005009.v1.0.0). The claims and their criteria are in `claims/reddy-2024.yaml`.

**Version.** The paper cites snapshot 1.0.0, and it is the only snapshot. Files are read into memory at the
versioned address (`urls[0]`) that the snapshot query of OpenNeuro's API returns. The last cell lists every file
read with its id.

**What the dataset holds.** Raw multi-echo functional scans, T1 images and field maps of 15 subjects, and
derivatives: for each of the 60 scans the optimally combined series (225 volumes), the ICA components with the
authors' manual accept and reject labels, and the hand-cut medulla mask. This notebook starts from the combined
series, the components and the labels, and makes the rest: motion parameters, registration to the standard brain,
subject models, group tests, tSNR and T2*.

**Tools.** AFNI, FSL and tedana cannot be installed from a Python lock file, so their methods are written in
`sensory.py`, each with its source. The T1 is registered to the template with ANTs in place of FLIRT and FNIRT.

**Outside inputs,** all pinned in `sensory.py`: the FSL atlases (Harvard-Oxford, Juelich, SUIT; conda package
fsl-data_atlases 2103.0), the MNI152NLin6Asym template of TemplateFlow, and the thalamic atlas of Saranathan et al.
(2021) as distributed with Lead-DBS. They only name places in the brain.

**Details the paper leaves open,** and how they are settled (names as in the claims file):

- O1, component labels: the authors' own, from the dataset.
- O2, response function: the SPM and FSL double gammas are the same function here (correlation 1.000000).
- O3, the space of the two runs: the deposited series of run 2 are on their own grid, so each run is registered
  to the other through the T1 (reading b). Reading (a) cannot be run on the deposited series.
- O4, cluster settings: all six readings are run. The first, ACF smoothness of the subject residuals with
  neighbours by faces, is the one whose numbers are given, as an assumption. 3dFWHMx is run on the residuals in
  functional space, where the paper's script writes them. Taking them after resampling to MNI space gives larger
  clusters; that is a variant and does not decide.
- O5, medulla mask: the dataset's. O6 and O7: both readings are run.

**Random numbers.** Only the cluster size simulation draws any. Its seed comes from the name of the first claim,
and every claim is judged under five seeds.

| Claim | Status |
|---|---|
"""+"\n".join(f"| {c['id']} | {'blocked: no atlas of the nuclei' if c['id']=='brainstem-nuclei' else 'tested'} |" for c in C)+f"""

Each group claim is judged by voxels of the clusters that pass, with at least one voxel enough (M7). That is a low
bar, so read each outcome with its voxel counts."""
SAN="""**What the checks show.**

- Participants: 15, 6 male, 25.5 +/- 2.6 years. The paper has 15 (6 male, 26 +/- 3).
- Scans: 20 per stimulus from 10 subjects each, 60 in all, as in the paper. Every combined series has 225 volumes, the
  235 acquired less the 10 removed.
- Events: one file serves all three tasks, 12 blocks of 20 s, the first at 30 s. Of the 60 scans, 55 respond best
  within 4 s of these times, and 2 more at -4 or 4 s. In three scans (sub-08 right foot run 1, sub-10 right hand run 2,
  sub-15 right foot run 2) the response does not follow the stored times and another shift fits better. These scans
  respond weakly, so the test cannot tell a wrong clock from a weak response. They are kept, as in the paper.
- Field maps: for sub-11 to sub-15 the two runs hold the same field map files, which fits two runs in one session.
- Runs 1 and 2 of a combined series do not share a space. In sub-01 to sub-10, scanned on two days, the mean images
  correlate at 0.06 to 0.71 voxel by voxel and at 0.85 to 0.93 once registered. The dataset does not say so, and a
  user who stacks the two runs, as the paper's model does, would mix places.
- Registration: the boundary cost falls in every scan, and head motion is small (columns `rot` and `trans`)."""
SAN=SAN.replace("Of the 60 scans, 55 respond best\n  within 4 s of these times, and 2 more at -4 or 4 s. In three","Of the 60 scans, 57 respond best\n  within 4 s of these times. In three")
DIST="""**What this shows.** The deposited combined series were corrected for distortion with the field map, in the direction
that `fugue` uses by default: of the three possibilities, the echo 2 images corrected that way match them best in all 60
scans. The anatomy says the direction is the other one. The uncorrected images fit the T1 better when they are moved in
the opposite direction than in the deposited one in all 30 sessions, and they fit better with no correction at all
than with the deposited one, also in all 30. The deposited images fit best when 1 to 2 times the shift is taken back.
The json files give the phase-encoding direction as `j-`, which also calls for the other sign. So the correction
appears to have added to the distortion where it should have removed it. The shift is up to about 3 voxels (5 mm) near the sinuses
and the ear canals and small in most of the brain. The analysis below uses the series as deposited, as the paper did."""
SUM="## Summary\n\n"+SENT+"\n\n| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {c['id']} | {'blocked: data missing' if c['id']=='brainstem-nuclei' else R[c['id']][0]} |" for c in C)+"""

**How the analysis differs from the paper's.** It starts from the deposited combined series. Motion is estimated here,
since the motion parameters are not deposited. AFNI and FSL tools are replaced by code written from their sources and
descriptions, and the registration to the standard brain is by ANTs. The second run is registered to the first. The
cluster settings, which the paper does not give, are run in all readings.

**What decides the partial outcomes.** Most depend on small clusters near the threshold: the foot in the
thalamus, the right hand in the insula and in the left cerebellum, the left hand in the paired test. The foot
activity in the medulla is found at the midline and not on the right.

**About the dataset.** The distortion correction of the combined series appears to be applied in the wrong direction
(cell `finding-distortion-direction`)."""
assert set(R)|{"brainstem-nuclei"}=={c["id"] for c in C}
E
cat > build.py <<'E'
import json,hashlib,os
W=os.environ["TMPDIR"]+"/w/"
exec(open(W+"texts.py").read())
cells=[]
def sub(s):
    if s=="HEADER": return HEAD
    if s=="SANITYTEXT": return SAN
    if s=="DISTORTTEXT": return DIST
    if s=="SUMMARY": return SUM
    if s=="BLOCKED": return None
    if s.startswith("R:"):
        o,t=R[s[2:]]; return wrap(f"**Result: {o}.** {t}")
    return s
def md(s):
    s=s.strip("\n")
    if s.startswith("### brainstem-clusters-distinct"):
        cells.append(("markdown",NUC,[])); cells.append(("markdown",wrap(NUCR),[]))
    s=sub(s)
    if s: cells.append(("markdown",s,[]))
def code(s,*tags): cells.append(("code",s.strip("\n"),list(tags)))
exec(open(W+"cells.py").read())
nb=dict(nbformat=4,nbformat_minor=5,metadata=dict(kernelspec=dict(display_name="Python 3",language="python",name="python3")),cells=[])
for i,(k,s,t) in enumerate(cells):
    c=dict(cell_type=k,id=hashlib.sha1(f"{i}{k}".encode()).hexdigest()[:8],metadata=({"tags":t} if t else {}),source=s.splitlines(True))
    if k=="code": c.update(execution_count=None,outputs=[])
    nb["cells"].append(c)
E_="entries/reddy-2024/"
json.dump(nb,open(E_+"reproduce_reddy_2024.ipynb","w"),indent=1)
open(E_+"requirements.in","w").write("antspyx\nmatplotlib\nnibabel\nnumba\nnumpy\npandas\nrequests\nscikit-image\nscipy\nstatsmodels\n")
open(E_+"entry.yaml","w").write("""schema_version: 1
name: reddy-2024
type: reproduction
title: Cortical, subcortical and brainstem mapping of sensory activation (Reddy et al. 2024)
description: Tests the findings of Reddy, Clements, Brooks and Bright (2024) on OpenNeuro dataset
  ds005009, multi-echo fMRI of 15 adults whose hands and right foot were brushed. From the deposited
  combined series and component labels it fits the subject models, makes the whole-brain and
  brainstem group maps, and tests where each stimulus gives activation, the gain in temporal signal
  to noise, the optimal echo time and the single-subject results. It also checks the distortion
  correction of the deposited series against the anatomy.
license: Apache-2.0
notebooks:
- path: reproduce_reddy_2024.ipynb
  title: Reproducing Reddy et al. (2024) from ds005009
  runtime_minutes: 50
helpers:
- sensory.py
related:
- id: openneuro:ds005009/1.0.0
  relation: uses_data
- id: doi:10.1093/cercor/bhae273
  relation: reproduces
""")
cap=lambda o:o[0].upper()+o[1:]
rows="\n".join(f"| {c['statement'].replace(chr(10),' ')} | {'Blocked: data missing' if c['id']=='brainstem-nuclei' else cap(R[c['id']][0])} |" for c in C)
open(E_+"README.md","w").write(f"""# Reddy, Clements, Brooks & Bright (2024) from ds005009

Tests the findings of [Reddy et al. (2024)](https://doi.org/10.1093/cercor/bhae273) on
[OPENNEURO:ds005009](https://openneuro.org/datasets/ds005009/versions/1.0.0), snapshot 1.0.0: multi-echo
fMRI of 15 adults during brushing of the right hand, the left hand and the right foot.

| Claim | Outcome |
|---|---|
{rows}

{SENT}

**Checks of the data.** Participants, scans and volumes agree with the paper. The degrees of freedom show that the
component labels are the ones the paper used. The response follows the stored block times in 57 of 60 scans; in three it
could not be established. The two runs of a stimulus are stored in different spaces. The distortion correction
of the combined series appears to be applied in the wrong direction. The notebook shows each of these.

- `reproduce_reddy_2024.ipynb`: the analysis. It takes about 50 minutes with four processes, most of it
  the subject models and registrations.
- `sensory.py`: loading the files and atlases, and the methods of AFNI and FSL that the paper uses, written in Python.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/reddy-2024-01.yaml`](../../attempts/reddy-2024-01.yaml).
""")
E
python3 - <<'E'
import json
t=open("cells.py").read(); print("PhaseEnc j- evidence in helper:", "j-" in open("sensory.py").read(), t.count('md("BLOCKED")'))
E
v/bin/python build.py && cd  && rm -rf entries/reddy-2024/__pycache__ && python tools/entry.py lock entries/reddy-2024; python tools/entry.py check entries/reddy-2024; grep -n "—\|rather\|–" entries/reddy-2024/*.md entries/reddy-2024/*.ipynb entries/reddy-2024/sensory.py | head; grep -n "timeout\|max_minutes\|max-minutes" tools/entry.py | tail -8; ls entries/reddy-2024; git status --short; nproc; date -u
```

```
PhaseEnc j- evidence in helper: True 1
wrote reddy-2024/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
README.md
entry.yaml
reproduce_reddy_2024.ipynb
requirements.in
requirements.lock.txt
sensory.py
?? .bash_profile
?? .bashrc
?? .gitconfig
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
t=open("dev.log").read()
r=[l.split() for l in t.split("\n") if re.match(r"sub-\d\d +(RH|LH|RF) +[12] +\d{5,6} ",l)]
print(len(r),"bbr falls",sum(float(x[5])<float(x[4]) for x in r),"rot",max(float(x[9]) for x in r),"trans",max(float(x[10]) for x in r))
s=open("texts.py").read()
def rp(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rp("""The shift is up to about 3 voxels (5 mm) near the sinuses
and the ear canals and small in most of the brain.""","""The 99th percentile of the shift in the
brain is about 3 voxels (5 mm).""")
rp("""These scans
  respond weakly, so the test cannot tell a wrong clock from a weak response. They are kept, as in the paper.""","""The
  test cannot tell a wrong clock from a weak response. They are kept, as in the paper.""")
rp("and head motion is small (columns `rot` and `trans`).",f"and head motion reaches at most {max(float(x[9]) for x in r):.1f} degrees and {max(float(x[10]) for x in r):.1f} mm (columns `rot` and `trans`).")
open("texts.py","w").write(s)
E
v/bin/python build.py; cd  rm -rf entries/reddy-2024/__pycache__; python tools/entry.py check entries/reddy-2024 && date -u && timeout 4500 python tools/entry.py all entries/reddy-2024 2>&1 | tail -40; date -u; ls -la executed/reddy-2024
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > record.py <<'E'
import yaml,os
exec(open(os.environ["TMPDIR"]+"/w/texts.py").read())
NB="reproduce_reddy_2024.ipynb"
BASE=["The analysis starts from the combined series and component labels of the dataset. Motion is estimated here, since the motion parameters are not deposited (Methods, Functional MRI preprocessing).",
 "AFNI's 3dREMLfit is replaced by code written for this entry that fits the same model (Methods, Subject-level model; x.GLM_REML_ICA.sh)."]
MNI="The T1 is registered to the template with ANTs (affine and SyN) in place of FLIRT and FNIRT, and FSL's epi_reg is replaced by boundary-based registration written in Python (Methods, Whole-brain group analysis)."
O3="O3, assumed. Each run is registered to run 1 of its stimulus (reading b), because the deposited series of run 2 are on their own grid. Reading (a), both runs realigned to the reference of run 1, cannot be run on the deposited series."
O4="O4, assumed. The paper names no neighbour rule and no input for 3dFWHMx. The numbers given are for the ACF of the subject residuals in functional space and neighbours by faces (smallest cluster 56 voxels). All six readings of the claims file are run. Six variants take the smoothness after resampling to MNI space and do not decide."
MEMA="3dMEMA is a Python port of the one-sample path of AFNI_23.2.12's 3dMEMA.R, and 3dClustSim is rewritten. In that version the option -max_zeros appears to be read and never applied; the port applies it as documented, and a run without it is shown."
RAND="FSL's randomise is rewritten (TFCE with H 2, E 0.5 and neighbours by faces, all 1024 sign flips)."
O6="O6. The paper gives no threshold for the SUIT lobules, and both readings are run."
O7="O7. The paper judges position by eye, and both readings (center of mass and peak) are run."
MASK="O5. The medulla mask is the dataset's. Tops 4 mm higher and lower are shown as variants."
SAR="The thalamic atlas is the copy distributed with Lead-DBS, as the files of the authors' own deposit are restricted."
Q={
"s1-contralateral":"Question for the authors on O4. Which neighbour rule (-NN) was used in 3dClustSim and 3dClusterize, which data 3dFWHMx was run on, and which cluster size resulted?",
"thalamus-hand-medial-to-foot":"Question for the authors. Is foot activity medial to hand activity (Results) or lateral (Discussion, Figure 3)?",
"brainstem-nuclei":"Question for the authors. How were the borders of the cuneate and gracile nuclei placed in MNI space, and can the labels be shared?",
"optimal-echo-time":"Question for the authors. Which are the relevant regions, and how was T2* summarized over voxels and subjects?",
"brainstem-ipsilateral-clusters":"Question for the authors. On which side of x = 0 do the voxels of the right-foot cluster of Figure 4 lie?",
"s1-somatotopy":"Question for the authors on O3. How were the two runs of a stimulus brought into one space before the two-run model?",
"cerebellum-hands":"Question for the authors on O6. Which threshold was used for the SUIT lobules?"}
WB=[c["id"] for c in C]; BS=["brainstem-ipsilateral-clusters","brainstem-clusters-distinct","brainstem-hand-foot-position","paired-hands-brainstem"]
SL=["subject-level-hand-lateralization","subject-level-no-foot-brainstem","subject-level-overlap"]; ACQ=["tsnr-improvement","me-ica-degrees-of-freedom","optimal-echo-time"]
def devs(i):
    if i=="tsnr-improvement": return ["The single-echo analysis uses echo 2 corrected for motion and distortion here, since it is not deposited.","3dREMLfit is replaced by code written for this entry that fits the same model, and the mixed model is fitted with statsmodels."]
    if i=="me-ica-degrees-of-freedom": return ["Counted from the regressors of the models fitted here, one scan at a time."]
    if i=="optimal-echo-time": return ["T2* is fitted here (log-linear over the three echoes), since tedana's T2* maps are not deposited.","Assumed. The median over voxels, then over subjects, in the six regions the criterion names. The paper names neither.",O6]
    d=list(BASE)+[O3]
    if i in BS: d+=[MNI,RAND,MASK]
    elif i in SL:
        d+=["The false discovery rate is computed over (a) the brain mask and (b) the medulla mask, as the paper does not name the family.",MNI]
        if i=="subject-level-overlap": d+=[MEMA,O4,O6]
        if i=="subject-level-no-foot-brainstem": d+=["The atlas of the gracile nucleus could not be had. The whole right half of the medulla mask, which contains the nucleus, is tested in its place, and no cluster there means none in the nucleus."]
    else:
        d+=[MNI]+([MEMA] if not i.startswith("paired") else ["The paired test is a t-test on the differences of the beta maps, and 3dClustSim is rewritten."])+[O4]
    if "cerebellum" in i or i=="paired-hands-whole-brain": d+=[O6]
    if "somatotopy" in i or i in("thalamus-hand-medial-to-foot","brainstem-hand-foot-position"): d+=[O7]
    if "thalamus" in i: d+=[SAR]
    if i=="whole-brain-medulla-hands": d+=["Assumed. Without an atlas of the nuclei, a voxel counts as outside the cuneate nuclei only where these cannot lie, on the other side, above the mask, or in the front half of each slice of the mask."]
    return d
out=[]
for c in C:
    i=c["id"]
    if i=="brainstem-nuclei":
        out.append(dict(claim=i,outcome="blocked",blocked_by="data_missing",notes=NUCR.split("** ",1)[1]+" "+Q[i],deviations=[])); del out[-1]["deviations"]; continue
    o,t=R[i]; n=t.replace(": "," are ") if False else t
    d=dict(claim=i,outcome=o.replace(" ","_"),notebook=NB,output="claim:"+i)
    if i=="brainstem-clusters-distinct": d["measured"]=2
    if i=="me-ica-degrees-of-freedom": d["measured"]=[213,181,170.75,190.5]
    d["notes"]=n+(" "+Q[i] if i in Q else ""); d["deviations"]=devs(i)
    if i not in("tsnr-improvement","me-ica-degrees-of-freedom"): d["assumed"]=True
    out.append(d)
F=[
dict(kind="other",about="data",severity="major",notebook=NB,output="finding-distortion-direction",statement="The distortion correction of the deposited combined series appears to be applied in the wrong direction. The series match echo 2 images corrected with the field map in fugue's default direction (highest of three in 60 of 60 scans). The T1 image supports the other direction. In 30 of 30 sessions the uncorrected images fit it better when moved the opposite way, and better with no correction than with the deposited one, and the deposited images fit best when 1 to 2 times the shift is taken back. The json files give the phase-encoding direction as j-. The correction seems to have added to the distortion. The 99th percentile of the shift in the brain is about 3 voxels (5 mm)."),
dict(kind="metadata_insufficient",about="data",severity="major",notebook=NB,output="sanity",statement="The combined series of the two runs of a stimulus are stored in different spaces, and nothing in the dataset says so. In sub-01 to sub-10 the mean images of runs 1 and 2 correlate at 0.06 to 0.71 voxel by voxel, and at 0.85 to 0.93 once registered. A model over both runs, as in the paper, needs this registration first. The transforms are not deposited."),
dict(kind="metadata_insufficient",about="data",severity="minor",statement="The README does not describe the derivatives, such as the processing behind the combined series, the 10 volumes removed from them and not from the raw event times, or the columns of the component tables. The motion parameters, which the subject model needs, and the T2* maps are not deposited."),
dict(kind="other",about="data",severity="minor",notebook=NB,output="sanity",statement="In three of 60 scans (sub-08 right foot run 1, sub-10 right hand run 2, sub-15 right foot run 2) the response of task voxels does not follow the stored block times, and a shift of -8, -10 or +14 s fits better. The test cannot tell a wrong clock from a weak response, so the timing of these scans is not confirmed and not shown to be wrong."),
dict(kind="paper_inconsistency",about="paper",statement="The Results say that foot activity in the thalamus is medial to the hand activity. The Discussion says hand activity is medial to the foot's, and Figure 3 shows the same. The maps made here agree with the Discussion."),
dict(kind="code_mismatch",about="paper",statement="The published group scripts (x.GLM_Group_WholeBrain.sh and x.GLM_Group_Brainstem.sh) loop over a variable named subject but build file names from sub_ID, which they never set, so they do not run as published. The preprocessing library runs fugue without an unwarping direction, so its default applies, which is not the direction of the scans' metadata (see the finding on the distortion correction)."),
dict(kind="methods_unavailable",about="paper",statement="The paper does not give the cluster settings (neighbour rule, input of 3dFWHMx, smallest cluster), how the two runs were brought into one space, the threshold of the cerebellar lobules, the family of the false discovery rate in single subjects, or how the nuclei of the medulla were outlined. The published code has no script for these steps. The neighbour rule changes the outcome of whole-brain-medulla-hands. Questions for the authors are in the notes of the claims."),
]
REC=dict(schema_version=3,id="reddy-2024-01",datasets=[dict(archive="openneuro",id="ds005009",version="1.0.0",doi="10.18112/openneuro.ds005009.v1.0.0",relation="primary")],
paper="doi:10.1093/cercor/bhae273",date="2027-01-02",entry="reddy-2024",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-21"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53233735945")),
inputs=[
dict(what="Harvard-Oxford, Juelich and SUIT atlases of FSL, from the conda package fsl-data_atlases 2103.0 (sha256 3ac89f5f67de84054e1e576c9ad5f7ef6f562cef7b2504a3fa992c079cf72f8c)",source="https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/fsl-data_atlases-2103.0-0.tar.bz2"),
dict(what="MNI152NLin6Asym template and brain mask at 1 mm, from TemplateFlow (S3 versions NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS and NrTjeufazpyuZm_OD1NIUQeWkaVWM4hr)",source="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/"),
dict(what="Thalamic atlas of Saranathan et al. (2021), pulvinar and VPL, the copy distributed with Lead-DBS (ext_libs/dsi_studio/atlas/human/THOMAS.nii.gz)",source="https://github.com/netstim/leaddbs at commit 8f6c40057a9c5094ef5ef2a9333c4eda7d7e2e69"),
dict(what="The paper's subject and group model scripts, read for the methods",source="https://github.com/BrightLab-ANVIL/Reddy_SensoryWholeBrain at commit b4f5aac35459b076f20a72baab2b8d0aebf1c84a"),
dict(what="The authors' preprocessing library, read for the methods",source="https://github.com/BrightLab-ANVIL/PreProc_BRAIN at commit 4cbe1dc3b704b6532ba6435cc17a8406333581f0"),
dict(what="Source of 3dMEMA.R, ported for the group test",source="https://github.com/afni/afni at tag AFNI_23.2.12"),
dict(what="Source of randomise and fugue, read for the permutation test and the direction of the distortion correction",source="https://git.fmrib.ox.ac.uk/fsl"),
],outcomes=out,findings=F)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
p="attempts/reddy-2024-01.yaml"
yaml.dump(REC,open(p,"w"),Dumper=D,sort_keys=False,width=110,allow_unicode=True)
E
v/bin/python record.py; grep -n "conda\|templateflow\|https" sensory.py | head; cd  python tools/entry.py check entries/reddy-2024; python3 -c "
import yaml;[print(c['id'],c['criterion'],'\n') for c in yaml.safe_load(open('claims/reddy-2024.yaml'))['claims'] if c['id'] in('tsnr-improvement','me-ica-degrees-of-freedom','optimal-echo-time','paired-hands-whole-brain','subject-level-hand-lateralization')]"
git -C $TMPDIR/w log -1 >/dev/null 2>&1; grep -n "fugue\|unwarpdir" -r $TMPDIR/w/*/ --include=*.sh | head; python3 - <<'E'
import json,re,os
t=open("/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b491f2a8-b8a2-414a-80c8-f6bd3c07306e.jsonl").read()
for k in ["fsl.fmrib.ox.ac.uk/fsldown[^\\\\\" ]*","raw.githubusercontent.com/[^\\\\\" ]*(?:MEMA|randomise|newimagefns|fugue)[^\\\\\" ]*","git.fmrib[^\\\\\" ]*"]: print(set(re.findall(k,t)))
E
```

```
60 bbr falls 60 rot 2.407 trans 2.265
0 error(s)
Sat Jan  2 05:08:50 UTC 2027
Installed kernelspec registry-reddy-2024 in executed/reddy-2024/.venv/share/jupyter/kernels/registry-reddy-2024
0 error(s)
pass  reproduce_reddy_2024.ipynb  (2828 s)
Sat Jan  2 05:56:12 UTC 2027
total 4332
drwxr-xr-x 3 runner runner    4096 Jan  2 05:56 .
drwxr-xr-x 3 runner runner    4096 Jan  2 05:09 ..
-rw-r--r-- 1 runner runner     315 Jan  2 05:56 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  2 05:09 .venv
-rw-r--r-- 1 runner runner 4415074 Jan  2 05:56 reproduce_reddy_2024.ipynb
-rw-r--r-- 1 runner runner     169 Jan  2 05:56 result.json
```

```
70:        d = _http("https://openneuro.org/crn/graphql", post={"query": q}).json()
138:FSL_ATLASES = ("https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/"
141:TEMPLATE = ("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_%s"
145:THOMAS = ("https://raw.githubusercontent.com/netstim/leaddbs/8f6c40057a9c5094ef5ef2a9333c4eda7d7e2e69/"
0 error(s)
paired-hands-whole-brain Paired right-sided t-tests with 3dttest++ on the beta maps of M1 to M3 for sub-01 to sub-10, left minus right and right minus left, p < 0.001 and cluster alpha < 0.05 (legend of Supplementary Figure 2). "Similar" is not defined. It is read from the regions outlined for both contrasts in Supplementary Figure 2A, which are, for the hand that is favoured, contralateral S1, M1, S2, thalamus and putamen and ipsilateral cerebellar lobules V/VI and VIIIa/b, by M7 (M1 and S2 are labelled for left minus right only, but outlined in both). Reproduced when all seven are active in both contrasts. Partially reproduced when at least four are in each (the registry's bound). Open details O1 to O4 and O6. 

tsnr-improvement Method from the supplement, Temporal signal-to-noise ratio (tSNR) calculation. For each of the 60 scans, SE is the second echo and ME-OC the combination, each modeled alone (3dREMLfit with motion, polynomials to order 4 and the task regressor), and ME-ICA adds the rejected components. The residuals, returned to signal units with the voxel's mean added, give mean over standard deviation per voxel, and the median is taken in the whole brain and in a brainstem mask (Harvard-Oxford at 50%, extended to the lower border of the MNI brain, moved to functional space). That each scan is modeled alone follows from the 225 time points of Supplementary Figure 4. Pairs are compared with the mixed model per region. Reproduced when ME-OC > SE, ME-ICA > ME-OC and ME-ICA > SE hold in both regions at Bonferroni-corrected p < 0.0001. Partially reproduced when all six diffe
[... 11 more lines not kept]
```

**Agent**

The full run passed in 47 minutes. Next I'm comparing its output with the written conclusions and looking at every figure.

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p figs; cat > cmp.py <<'E'
import json,base64,re,difflib
n=json.load(open("executed/reddy-2024/reproduce_reddy_2024.ipynb"))
out=[];k=0
for c in n["cells"]:
    if c["cell_type"]!="code": continue
    tag=(c["metadata"].get("tags") or [""])[0]; out.append("=== "+tag)
    for o in c["outputs"]:
        if o["output_type"]=="stream": out.append(("ERR " if o["name"]=="stderr" else "")+"".join(o["text"]))
        d=o.get("data",{}).get("image/png")
        if d: k+=1; open(f"figs/{k:02d}_{tag.replace('claim:','')}.png","wb").write(base64.b64decode(d))
t="\n".join(out); open("run.txt","w").write(t)
print("figures",k,"stderr",t.count("ERR "))
d=open("dev.log").read()
a=[l.strip() for l in d.split("\n") if l.strip()]; b=[l.strip() for l in t.split("\n") if l.strip()]
sa,sb=set(a),set(b)
only=[l for l in b if l not in sa]; print("lines only in the run",len(only),"of",len(b))
for l in only[:60]: print(l[:260])
E
v/bin/python cmp.py; ls figs; grep -n -A14 "=== claim:tsnr" run.txt
v/bin/python - <<'E'
import glob
from PIL import Image
fs=sorted(glob.glob("figs/*.png")); print(len(fs))
for s in range(0,len(fs),5):
    im=[Image.open(f).convert("RGB") for f in fs[s:s+5]]
    im=[i.resize((1100,int(i.height*1100/i.width))) for i in im]
    H=sum(i.height for i in im); S=Image.new("RGB",(1100,H),"white"); y=0
    for i in im: S.paste(i,(0,y)); y+=i.height
    S.save(f"figs/sheet{s//5}.jpg"); print(s//5,H)
E
```

```
figures 31 stderr 0
lines only in the run 1580 of 2292
===
===
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
d=open("dev.log").read(); t=open("run.txt").read()
a=set(l.strip() for l in d.split("\n"))
L=[l.strip() for l in t.split("\n") if l.strip() and "NIftI" not in l and l.strip() not in a]
print(len(L))
skip=re.compile(r"^sub-\d\d +(RH|LH|RF)")
for l in L:
    if not skip.match(l): print(l[:230])
E
python3 - <<'E'
import re
r=[l.split() for l in open("run.txt").read().split("\n") if re.match(r"sub-\d\d +(RH|LH|RF) +[12] +\d{5,6} ",l)]
print(len(r),"bbr falls",sum(float(x[5])<float(x[4]) for x in r),"rot",max(float(x[9]) for x in r),"trans",max(float(x[10]) for x in r))
E
grep -rn "spatial units\|warnings" sensory.py v/lib/python3.13/site-packages/ants --include=*.py | head
```

```
290
===
===
15 subjects in 40.7 min; seconds per subject: {'sub-01': 622, 'sub-02': 650, 'sub-03': 643, 'sub-04': 613, 'sub-05': 595, 'sub-06': 838, 'sub-07': 879, 'sub-08': 865, 'sub-09': 834, 'sub-10': 769, 'sub-11': 413, 'sub-12': 433, 'su
=== sanity
=== sanity
=== finding-distortion-direction
mean cost, deposited image against extra shift: {-3: 0.7597, -2: 0.7464, -1: 0.7526, 0: 0.7648, 1: 0.7903} ; best: {-2: 28, -1: 2}
mean cost, uncorrected echo 2 against shift: {-2: 0.7497, -1: 0.7379, 0: 0.7408, 1: 0.772, 2: 0.7979} ; best: {-1: 26, 0: 4}
===
LH       0.722     1.268     6.250        2.825  0.586  2.026  6.733     3.523
RF       0.709     1.286     6.770        2.859  0.592  1.995  7.114     3.486
RH       0.719     1.269     6.276        2.851  0.595  1.992  6.223     3.465
group tests in 5.0 min
2070057507              51              53              55               47               47               48          169          173          175            76            76            76
significant voxels (main reading: native ACF, faces): {'RH': 9573, 'LH': 13635, 'RF': 5054, 'R-L': 11526, 'L-R': 16344} ; voxels above the threshold before clustering: {'RH': 11285, 'LH': 15033, 'RF': 6287, 'R-L': 13227, 'L-R': 18
=== claim:s1-contralateral
RH     S1  1502      0         1588             0      11.50        5.33
RH  S1all  1540      0         1632             0      11.50        5.33
LH     S1    76   2444            0          2506       8.95       12.69
[... 186 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/sheet0.jpg"
}
```

Result: no output.

**Message**

[Image: original 1100x2997, displayed at 734x2000. Multiply coordinates by 1.50 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/sheet1.jpg"
}
```

Result: no output.

**Message**

[Image: original 1100x3649, displayed at 603x2000. Multiply coordinates by 1.82 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/sheet2.jpg"
}
```

Result: no output.

**Message**

[Image: original 1100x3583, displayed at 614x2000. Multiply coordinates by 1.79 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/sheet3.jpg"
}
```

Result: no output.

**Message**

[Image: original 1100x4361, displayed at 504x2000. Multiply coordinates by 2.18 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/sheet4.jpg"
}
```

Result: no output.

**Message**

[Image: original 1100x3203, displayed at 687x2000. Multiply coordinates by 1.60 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/sheet5.jpg"
}
```

Result: no output.

**Message**

[Image: original 1100x2295, displayed at 959x2000. Multiply coordinates by 1.15 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/sheet6.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; grep -n "seed\|ants\.\|THREADS\|n_jobs\|Process" sensory.py | head -50; sed -n 285,306p cells.py; grep -n -A12 "claim:m1-somatotopy" dev.log | cut -c1-250; grep -n -A14 "claim:m1-somatotopy" run.txt | cut -c1-250; ls -la --time-sort=yes *.pkl | head -20; v/bin/pip list 2>/dev/null | grep -i "ants\|numpy\|scipy\|numba"; grep -n "^antspyx\|^numpy\|^scipy\|^numba" entries/reddy-2024/requirements.lock.txt; python3 - <<'E'
import yaml
for c in yaml.safe_load(open("claims/reddy-2024.yaml"))["claims"]:
    if c["id"] in("m1-somatotopy","s1-somatotopy"): print(c["criterion"])
E
```

```
Sat Jan  2 05:56:53 UTC 2027
25:for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS",
26:           "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
478:    return ants.from_nibabel_nifti(nib.Nifti1Image(np.asarray(vol, np.float32), aff)) if hasattr(
479:        ants, "from_nibabel_nifti") else ants.from_nibabel(nib.Nifti1Image(np.asarray(vol, np.float32), aff))
496:    """Linear transform written by ants.registration -> RAS matrix mapping fixed to moving points."""
498:    tx = ants.read_transform(path)
514:    two = lambda v, a, k=0: ants.resample_image(_ants(v, a), (2, 2, 2), False, k)
518:    c1 = ants.n4_bias_field_correction(low, mask=head, shrink_factor=3, convergence={"iters": [50, 50], "tol": 1e-5})
519:    a = ants.registration(f2, c1, "Affine", outprefix=tmp + "aff", random_seed=1)
521:    b2 = ants.apply_transforms(low, two(tpl_mask.astype(np.float32), tpl_aff, 1), lin, whichtoinvert=[True],
524:    bias = ants.n4_bias_field_correction(low, mask=inner, shrink_factor=2, spline_param=120, return_bias_field=True,
526:    full = ants.resample_image_to_target(bias, raw, interp_type="linear").numpy()
529:    s = ants.registration(f2, ants.resample_image(mov, (2, 2, 2), False, 0), "SyNOnly", initial_transform=lin[0],
531:                          reg_iterations=(60, 40, 15), random_seed=1)
539:    r = ants.registration(brain2, _ants(epi, eaff), "Rigid", outprefix=tmp + "rig", random_seed=1)
547:    return ants.apply_transforms(fix, _ants(vol, aff), A["fwd"] + [f], interpolator=interp).numpy()
553:    return ants.apply_transforms(_ants(ref, ref_aff), _ants(vol, tpl_aff), [f] + A["inv"],
652:def clustsim(mask, kernels, tcrit_p, n, seed, pad=14):
655:    rng = np.random.default_rng(seed)
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "stale\|hash\|re-run\|rerun\|executed copy\|deterministic\|five seeds" docs/protocol.md | head -40; sed -n '/^def anat_to_mni/,/^def /p;/^def rigid_start/,/^def /p' entries/reddy-2024/sensory.py; sed -n 880,960p entries/reddy-2024/sensory.py
```

```
355:     re-runs the claims it changed.
443:  run. The verifier's re-run and the pull request's checks allow eighty, as a
459:  works; do not re-run whole notebooks to test a change. Time the subset and
543:`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
544:`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
598:  five seeds (step 3). The notes give the measured value under each.
704:`executed/<name>/handover/` from the executed copy. The verifier also gets the
713:After the first round, fix what it found, re-run, and hand over the full
878:re-run the whole notebook; if a check needs that, it asks for the output to be
def anat_to_mni(t1, aff, tpl, tpl_aff, tpl_mask, tmp):
    """Bias correction, affine and SyN registration of the T1 to the MNI152 template, both with skull and at
    2 mm, the SyN metric (local cross-correlation) inside the dilated template brain. The bias field
    is estimated twice, the second time inside the brain mask the affine gives (fsl_anat iterates in the same
    way; the 64-channel coil of sub-11 to sub-14 needs it). Maps are moved to the 1 mm template."""
    import ants
    im = nib.as_closest_canonical(nib.Nifti1Image(t1, aff))
    t1, aff = np.asarray(im.dataobj, np.float32), im.affine
    two = lambda v, a, k=0: ants.resample_image(_ants(v, a), (2, 2, 2), False, k)
    raw, low, f2 = _ants(t1, aff), two(t1, aff), two(tpl, tpl_aff)
    head = low.new_image_like((ndimage.gaussian_filter(low.numpy(), 1) > 0.1 * np.percentile(low.numpy(), 98))
[... 109 more lines not kept]
```

**Agent**

The outcome moved because the right-hand S1 map has two peaks of almost equal t (11.5). Next is a determinism test: the same registration twice in the locked environment, and once in my working one.

**Agent calls Bash**

```bash
cd $TMPDIR/w; X=executed/reddy-2024/.venv/bin/python
cat > det.py <<'E'
import sys,time,tempfile,hashlib,pickle,numpy as np
import sensory as S
import importlib.metadata as M
print({k:M.version(k) for k in("antspyx","numpy","scipy","numba","nibabel","scikit-image")},flush=True)
t=time.time(); AT,aff=S.atlases(); W=S.workspace(AT,aff)
with tempfile.TemporaryDirectory() as td:
    t1,a1=S.volume("sub-06/anat/sub-06_T1w.nii.gz"); A=S.anat_to_mni(t1,a1,W["tpl"],W["aff"],W["brain"],td+"/")
    import ants
    w=ants.apply_transforms(A["fix"],A["mov"],A["fwd"]).numpy()
    print(hashlib.sha1(A["n4"].tobytes()).hexdigest()[:10],hashlib.sha1(w.tobytes()).hexdigest()[:10],float(np.corrcoef(w[W["brain"]>0],W["tpl"][W["brain"]>0])[0,1]),round(time.time()-t))
E
for i in 1 2; do (timeout 400 $X det.py > det$i.txt 2>&1)& done; (timeout 400 v/bin/python det.py > det3.txt 2>&1)& wait; tail -n 3 det1.txt det2.txt det3.txt; grep -n "sub-06.*corr\|t1_corr" run.txt | head -3; v/bin/python -c "
import pickle;r=pickle.load(open('res_sub-06.pkl','rb'));print(r['t1_corr'])"; date -u
```

```
==> det1.txt <==
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
2c3a67ff39 7bfff66755 0.765200819212693 157

==> det2.txt <==
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
906b64c19c fefe819460 0.7676076600582914 196

==> det3.txt <==
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
862875ffab 9650be8b61 0.7707506633744127 197
0.7701416997519743
Sat Jan  2 06:00:23 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; X=executed/reddy-2024/.venv; P=$(ls -d $X/lib/python3*/site-packages/ants); grep -n "random_seed\|random-seed\|RANDOM_SEED\|sampling_rate" $P/registration/registration.py | head -40; grep -rn "NUMBER_OF_THREADS" $P --include=*.py | head; grep -rn "spatial units are" $P --include=*.py | head -3
cat > det2.py <<'E'
import sys,time,tempfile,hashlib,numpy as np
import sensory as S
from scipy import ndimage
import nibabel as nib
import ants
h=lambda x:hashlib.sha1(np.asarray(x).tobytes()).hexdigest()[:8]
AT,aff=S.atlases(); W=S.workspace(AT,aff)
t1,a1=S.volume("sub-06/anat/sub-06_T1w.nii.gz")
im=nib.as_closest_canonical(nib.Nifti1Image(t1,a1)); v=np.asarray(im.dataobj,np.float32)
low=ants.resample_image(S._ants(v,im.affine),(2,2,2),False,0); f2=ants.resample_image(S._ants(W["tpl"],W["aff"]),(2,2,2),False,0)
head=low.new_image_like((ndimage.gaussian_filter(low.numpy(),1)>.1*np.percentile(low.numpy(),98)).astype(np.float32))
print("low",h(low.numpy()),h(f2.numpy()),h(head.numpy()))
c=None
for k in range(2):
    t=time.time(); c1=ants.n4_bias_field_correction(low,mask=head,shrink_factor=3,convergence={"iters":[50,50],"tol":1e-5}); print("n4",h(c1.numpy()),round(time.time()-t,1),flush=True)
    c=c or c1
for k in range(2):
    with tempfile.TemporaryDirectory() as td:
        t=time.time(); a=ants.registration(f2,c,"Affine",outprefix=td+"/a",random_seed=1); print("affine",h(ants.read_transform(a["fwdtransforms"][0]).parameters),ants.read_transform(a["fwdtransforms"][0]).parameters[:3],round(time.time()-t,1),flush=True)
E
for i in 1 2; do (timeout 150 $X/bin/python det2.py 2>&1 | grep -v NIftI > d$i.txt)& done; wait; cat d1.txt; echo; cat d2.txt; date -u
```

```
34:    aff_random_sampling_rate=0.2,
105:    aff_random_sampling_rate : scalar
335:        aff_random_sampling_rate = 1.0
481:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
502:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
508:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
529:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
550:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
571:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
577:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
651:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
678:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
684:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
712:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
718:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
724:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
730:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_samp
[... 25 more lines not kept]
```

**Agent**

Found it: this version of `antspyx` ignores the `random_seed` argument and only reads a package-wide setting. My helper's "fixed" seed therefore did nothing. I'll set it properly and verify.

**Agent calls Bash**

```bash
cd $TMPDIR/w; X=executed/reddy-2024/.venv; cat $X/lib/python3.13/site-packages/ants/config.py
python3 - <<'E'
p="entries/reddy-2024/sensory.py"
s=open(p).read()
n=s.count(", random_seed=1"); s=s.replace(", random_seed=1",""); print("removed",n)
open(p,"w").write(s)
E
sed -n 470,495p sensory.py; grep -n "import ants" sensory.py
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
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/reddy-2024/sensory.py"
s=open(p).read()
a='''def _ants(vol, aff):
    import ants
    return ants.from_nibabel_nifti(nib.Nifti1Image(np.asarray(vol, np.float32), aff)) if hasattr(
        ants, "from_nibabel_nifti") else ants.from_nibabel(nib.Nifti1Image(np.asarray(vol, np.float32), aff))
'''
assert a in s
s=s.replace(a,'''def _ants(vol, aff):
    import ants
    # antspyx takes the seed of its registrations from this setting only (an argument `random_seed` is ignored)
    ants.config.set_ants_deterministic(True, 1)
    im = nib.Nifti1Image(np.asarray(vol, np.float32), aff)
    im.header.set_xyzt_units("mm", "sec")
    return ants.from_nibabel_nifti(im) if hasattr(ants, "from_nibabel_nifti") else ants.from_nibabel(im)
''')
open(p,"w").write(s)
c=open("cells.py").read()
import re
print(re.findall(r'show\(\[[^\n]*Insula[^\n]*',c))
c=c.replace("(0, -36)","(0, -33)").replace("(0, 36)","(0, 33)")
open("cells.py","w").write(c)
t=open("texts.py").read()
def rp(k,new):
    global t
    m=re.search(r'^"'+k+r'":\("(.*?)","(.*)"\),$',t,re.M); assert m,k
    o,x=new if isinstance(new,tuple) else (m[1],new)
    t=t[:m.start()]+f'"{k}":("{o}","{x}"),'+t[m.end():]
rp("s1-contralateral","Significant voxels (1 mm) in the contralateral postcentral gyrus: about 1540 for the right hand, 2900 for the left hand and 1150 for the right foot. The six readings of the cluster settings (O4) and the variants agree.")
rp("s1-somatotopy","The center of the right-hand activity lies about 45 mm from the midline, that of the right-foot activity about 8 mm. By peak the foot is at 2 mm and the hand at 33 mm or 58 mm: the hand map has two peaks of nearly equal t, and which one is higher depends on small differences in registration. Either way the hand is lateral. Both readings of O7 and all cluster settings agree.")
rp("s2-activation","Right hand about 540 voxels in left and 50 in right S2, left hand about 110 left and 270 right, right foot about 60 left and none right. The six readings of O4 agree. The small clusters do not all survive the stricter variants, in which the smoothness is taken after resampling to MNI space.")
rp("s2-somatotopy","In left S2 the center of the hand activity is at x = -48 mm and its peak at -46 or -49, the foot activity at -33 by both. The six readings of O4 and both of O7 agree. Under the strictest variants (smallest cluster about 170 voxels or more) the foot has no S2 cluster and the comparison cannot be made.")
rp("right-hand-fissure-cluster","A separate right-hand cluster of about 150 voxels lies at the fissure, with about 100 of its voxels in left S1 within 10 mm of the midline (25 to 30 within 5 mm). Its peak is at (-7, -28, 45) with t above 9, and it shares no voxel with the right-foot map. All six readings of O4 keep it. It falls below the smallest cluster of the strictest variants (about 170).")
rp("m1-contralateral","Significant voxels in the contralateral precentral gyrus: about 220 for the right hand, 1300 for the left hand and 1020 for the right foot. All readings agree.")
rp("m1-somatotopy",("partially reproduced","One part holds in full: in M1 the foot is much nearer the midline than the right hand (about 3 against 34 mm by center, 2 against 31 by peak). The other part, M1 activity in front of S1 activity, holds for all three stimuli by center of mass. By peak it holds for the left hand and the foot. For the right hand it depends on which of two nearly equal S1 peaks is the higher: with the one at y = -25 it holds, with the one at y = -16 it does not. Three runs of this analysis did not all pick the same one, so the peak reading is not counted as met. The first run of this notebook gave partially reproduced, and that outcome is kept. In itself the order of the two gyri holds almost by anatomy."))
rp("thalamus-hands","Right hand: about 355 significant voxels in the left pulvinar against 165 in the left VPL. Left hand: about 245 in the right pulvinar against 205 in the right VPL. All readings agree. The activity extends into the VPL, so the match to the pulvinar is rough, as the paper says.")
rp("thalamus-foot-subthreshold","The second part holds: at p < 0.005 without clustering, about 30% of the left VPL is active, none of the right VPL, and 0.8% of the brain. The first part does not: here about 80 voxels of the left thalamus belong to a cluster that passes the threshold, under all six readings of O4. The effect is stronger than the paper reports. In the strictest variants the cluster does not pass and both parts hold.")
rp("thalamus-hand-medial-to-foot","In the left thalamus the hand activity is at x = -14.6 mm (center) and -14 (peak), the foot activity at about -16.5 and -16. This agrees with the Discussion and Figure 3 and not with the sentence of the Results that puts the foot medial to the hand. The difference is about 2 mm, about one acquired voxel.")
rp("cerebellum-hands","Each hand has significant voxels in the ipsilateral lobules V and VI (about 3400 for the right hand, 4400 for the left) and VIIIa and VIIIb (about 1700 and 2000), and none on the other side. Both readings of O6 and all cluster settings agree.")
rp("cerebellum-foot","The right foot has about 1700 significant voxels in right lobules I to IV and 390 in right VIIIb (about 840 and 300 with the 50% regions of O6 b). All readings agree.")
rp("cerebellum-right-hand-contralateral","No significant voxel lies in the left lobules VIIIa/b for the right hand, under any reading. Some voxels are above p < 0.001 there before clustering, more than for the left hand on its contralateral side and more than for the foot (counts above), but they form groups smaller than the smallest significant cluster. A small difference in registration or cluster size could bring the paper's result back.")
rp("putamen-contralateral","Significant voxels in the contralateral putamen: about 140 for the right hand, 520 for the left hand and 90 for the right foot. The six readings of O4 agree. In two of the strictest variants one stimulus falls short.")
rp("putamen-somatotopy","In the left putamen the foot activity is at z = 9.5 mm (center) and 11 (peak), the hand activity between -1 and -2 by both. The six readings of O4 and both of O7 agree.")
rp("insula-foot-only","The right foot has about 50 significant voxels in the left posterior insula, as the paper says. The right hand has about 50 there too (highest t 7.5), where the paper reports none, and the left hand has none. This is so under the six readings of O4. In the variants with larger smallest clusters the hand voxels drop out first, where the claim holds, and then the foot voxels as well. The foot voxels of the insula and of S2 are one cluster here, so 'distinct from S2' is not seen.")
m=re.search(r'"whole-brain-medulla-hands":\(.*',t); 
rp("whole-brain-medulla-hands","Both hands activate the ipsilateral medulla: about 220 to 240 voxels for the right hand, 60 to 100 for the left. That part holds under every reading. The second part, voxels outside the cuneate nuclei, can be tested only in places that cannot be cuneate nucleus (the other side, above the mask, the front half of the mask), because no atlas of the nuclei could be had (see brainstem-nuclei). The right hand has a few such voxels. The left hand has none with clusters by faces, the reading adopted here; readings with wider neighbours can give it some (see the line of outcomes above), which would give reproduced. The choice of faces is an assumption: the paper names no neighbour rule.")
rp("whole-brain-no-foot-brainstem","The right-foot map has more than 400 significant voxels inside the brainstem region, under every reading. They belong to clusters centered in the cerebellum: about 420 come from one cluster of nearly 1500 voxels centered at (18, -32, -27), the few others from two clusters that touch the region's edge. The large one is not an edge effect only: it reaches 4.7 mm into the region, with about 145 voxels more than 2 mm inside. No cluster is centered in the brainstem, and in the medulla only 4 voxels are significant, so the paper's sentence may have meant clusters of the brainstem's own; the criterion counts any significant voxel. The highest t in the right medulla is about 7 to 8.")
rp("brainstem-ipsilateral-clusters","All three stimuli give significant voxels in the medulla (about 240 for the right hand, 55 for the left hand, 35 for the right foot). The two hands are on the side of the stimulus (more than 90% of voxels). The foot is not: less than a quarter of its voxels are on the right, and its center (x between -1 and -2 mm) and peak (x = -1) lie just left of the midline. That offset is about one acquired voxel (1.73 mm) or less. Moving the top of the mask by 4 mm does not change the outcome.")
rp("brainstem-clusters-distinct","Right hand and right foot share 1 or 2 voxels (paper 1, tolerance 1; the number is printed above and differs between runs), and no other pair shares any. With the top of the mask 4 mm higher they share none.")
rp("brainstem-hand-foot-position","The right-hand activity is farther from the midline than the foot activity (4 against less than 2 mm by center, 6 against 1 by peak) and lower (z = -66 against -59, and -66 against -62). The foot activity lies just left of the midline, as noted above.")
rp("paired-hands-brainstem","Right over left gives about 120 significant voxels, all on the right (lowest corrected p 0.004). Left over right, subthreshold in the paper, gives 7 to 10 significant voxels here, all on the left (lowest corrected p below 0.01).")
t=t.replace("Mean tSNR rises from 60.8 (single echo) to 88.7 (combined) to 114.3 (ME-ICA) in the brain, and from 35.1 to 54.1 to 71.3","Median tSNR rises from 61 (single echo) to 89 (combined) to 114 (ME-ICA) in the brain, and from 35 to 54 to 71")
rp("subject-level-hand-lateralization","In sub-06 the right hand has 6 or 7 significant voxels on the right and at most 1 on the left, the left hand 5 on the left and none on the right. In sub-10 the right hand has 4 or 5 on the right and none on the left, the left hand 5 on the left and 4 on the right. Both families for the false discovery rate agree. Of the others, sub-08 shows it, sub-09 under one family, and sub-07 has no significant voxel.")
t=t.replace("is 0.040 of the voxels active for either and 0.192 of the smaller set","is 0.04 of the voxels active for either and 0.19 of the smaller set")
t=t.replace("would hold at most 8 of its 37 voxels","would hold few of its voxels")
t=t.replace("""**Random numbers.** Only the cluster size simulation draws any. Its seed comes from the name of the first claim,
and every claim is judged under five seeds.""","""**Random numbers.** The cluster size simulation draws random numbers; its seed comes from the name of the first
claim, and every claim is judged under five seeds. The linear registrations of ANTs sample the images at random, with a
fixed seed here. Two earlier full analyses without that seed are the measure of what it does: voxel counts moved by a few
percent (up to 70% for the smallest clusters), and one outcome changed, that of m1-somatotopy. The counts in the
results below are rounded for this reason; the exact ones are in the output above each.""")
open("texts.py","w").write(t)
# build tolerates; cap check
E
sed -i 's/distinct from S2.. is not/&/' texts.py
X=executed/reddy-2024/.venv
v/bin/python build.py && grep -c "36)" cells.py
for i in 1 2; do (timeout 400 $X/bin/python det.py > det$i.txt 2>&1)& done; wait; tail -n 3 det1.txt det2.txt; date -u
```

```
['show(["RF", "RH", "LH"], [(0, -36), (0, 36), (2, 14), (2, 8)], ["insula", "S2"], "Insula")']
0
==> det1.txt <==
{'antspyx': '0.6.3', 'numpy': '2.3.5', 'scipy': '1.15.3', 'numba': '0.68.1', 'nibabel': '5.5.0', 'scikit-image': '0.26.0'}
353cb64cbc 398a5b7d86 0.7694661085092032 153

==> det2.txt <==
{'antspyx': '0.6.3', 'numpy': '2.3.5', 'scipy': '1.15.3', 'numba': '0.68.1', 'nibabel': '5.5.0', 'scikit-image': '0.26.0'}
353cb64cbc 398a5b7d86 0.7694661085092032 153
Sat Jan  2 06:04:32 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  rm -rf entries/reddy-2024/__pycache__; grep -n "—\|–\| rather" entries/reddy-2024/*.ipynb entries/reddy-2024/README.md entries/reddy-2024/sensory.py | head -5; python tools/entry.py check entries/reddy-2024 && date -u && timeout 3900 python tools/entry.py all entries/reddy-2024 2>&1 | tail -20; date -u; cd $TMPDIR/w && cp run.txt run1.txt && mkdir -p figs1 && cp figs/*.png figs1/ && v/bin/python cmp.py | head -3; grep -n "OUTCOME" run.txt > o2; grep -n "OUTCOME" run1.txt > o1; diff <(sed 's/^[0-9]*://' o1) <(sed 's/^[0-9]*://' o2); tail -2 run.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("record.py").read()
def rp(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rp('    return d\nout=[]','    if i=="m1-somatotopy": d+=["Assumed. The peak reading of O7 counts as met only when it is met in every analysis. The right-hand S1 map has two peaks of nearly equal t, and analyses that differ only in the random sampling of the ANTs registration do not all pick the same one."]\n    return d\nout=[]')
rp('"Counted from the regressors','"Counted from the regressors')
rp('MNI="The T1','SEEDN="The linear registrations sample the images at random, with one fixed seed. Five seeds were run for the cluster simulation only, as a full analysis takes 47 minutes."\nMNI="The T1')
rp('else ["The paired test is a t-test','else ["The paired test is a t-test')
rp('        d+=[MNI]+([MEMA]','        d+=[MNI,SEEDN]+([MEMA]')
rp('d+=[MNI,RAND,MASK]','d+=[MNI,SEEDN,RAND,MASK]')
open("record.py","w").write(s)
E
v/bin/python record.py; cd  python tools/entry.py check entries/reddy-2024; grep -n "—\|–\| rather\|\*\*" attempts/reddy-2024-01.yaml | head; wc -l attempts/reddy-2024-01.yaml; grep -n "j-\|PhaseEncodingDirection" entries/reddy-2024/sensory.py | head -5; sed -n 1,30p docs/archives/openneuro.md >/dev/null; python tools/entry.py hash entries/reddy-2024
```

```
0 error(s)
Sat Jan  2 06:04:51 UTC 2027
Installed kernelspec registry-reddy-2024 in executed/reddy-2024/.venv/share/jupyter/kernels/registry-reddy-2024
0 error(s)
pass  reproduce_reddy_2024.ipynb  (2800 s)
Sat Jan  2 06:51:46 UTC 2027
figures 31 stderr 0
lines only in the run 293 of 1001
===
13c13
< OUTCOME: partially reproduced | the six readings of O4: {'partially reproduced': 6} | five seeds: {'partially reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'reproduced': 3, 'partially reproduced': 3}
---
> OUTCOME: partially reproduced | the six readings of O4: {'partially reproduced': 6} | five seeds: {'partially reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'partially reproduced': 6}
25c25
< OUTCOME: partially reproduced | the six readings of O4: {'reproduced': 4, 'partially reproduced': 2} | five seeds: {'partially reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'partially reproduced': 4, 'reproduced': 2}
---
> OUTCOME: reproduced | the six readings of O4: {'reproduced': 6} | five seeds: {'reproduced': 5} | variant, smoothness of the residuals after resampling to MNI: {'partially reproduced': 4, 'reproduced': 2}
34,36c34,36
< mask | right hand (center, peak) [[4.0, -44.4, -65.9], [6.0, -43.0, -66.0]] | right foot [[-1.8, -36.0, -59.0], [-1.0, -35.0, -62.0]] | hand lateral [True, True] | hand inferior [True, True] | OUTCOME reproduced
< top -4 mm | right hand (center, peak) [[3.9, -44.4, -65.8], [6.0, -43.0, -66.0]] | right foot [[-1.8, -36.0, -59.0], [-1.0, -35.0, -62.0]] | hand lateral [True, True] | hand inferior [True, True] | OUTCOME reproduced
[... 8 more lines not kept]
```

```
0 error(s)
830 attempts/reddy-2024-01.yaml
440:            ss = np.einsum("ij,ij->j", w, w, dtype=np.float64) - np.einsum("ij,ij->j", q, q, dtype=np.float64)
0bb5c5173f93a497fb03cd97a505b9eddff2395a9f54ace6acb9d9688ab658dc
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
t=open("run.txt").read()
def sec(a,n):
    i=t.index("=== claim:"+a); print("\n".join(x[:260] for x in t[i:t.find("\n=== ",i+5)].split("\n")[:n]))
for a,n in [("s1-contra",9),("s1-somato",4),("s2-act",9),("s2-som",4),("right-hand-f",9),("m1-contra",6),("m1-som",9),("thalamus-hands",12),("thalamus-foot",9),("thalamus-hand-m",3),("cerebellum-hands",18),("cerebellum-right",6),("putamen-c",6),("putamen-s",4),("insula",10),("whole-brain-med",14),("whole-brain-no",16),("brainstem-ips",18),("brainstem-clusters",7),("paired-hands-w",8),("paired-hands-b",4),("tsnr",11),("me-ica",3),("optimal",8),("subject-level-hand",25),("subject-level-o",9)]: sec(a,n)
i=t.index("best shift (s), scans"); print(t[i:i+700])
i=t.index("mean cost, dep"); print(t[i-250:i+800])
E
v/bin/python - <<'E'
import glob,hashlib
from PIL import Image
fs=sorted(glob.glob("figs/[0-9]*.png"))
for s in range(0,len(fs),8):
    im=[Image.open(f).convert("RGB") for f in fs[s:s+8]]
    w=760; im=[i.resize((w,int(i.height*w/i.width))) for i in im]
    c=[im[::2],im[1::2]]; H=max(sum(i.height for i in k) for k in c); S=Image.new("RGB",(2*w,H),"white")
    for x,k in enumerate(c):
        y=0
        for i in k: S.paste(i,(x*w,y)); y+=i.height
    S.save(f"figs/t{s//8}.jpg")
E
```

```
=== claim:s1-contralateral
map region  left  right  left_strict  right_strict  tmax_left  tmax_right
 RH     S1  1534      0         1651             0      11.39        4.45
 RH  S1all  1580      0         1697             0      11.39        4.45
 LH     S1    74   2464            0          2517       8.42       13.65
 LH  S1all    74   2910            0          2964       8.42       13.65
 RF     S1  1093      0         1112             0      12.94        5.13
 RF  S1all  1163      0         1182             0      12.94        5.13

=== claim:s1-somatotopy
left postcentral gyrus, MNI position (center of mass, peak): right hand [[-44.8, -25.5, 54.3], [-56.0, -14.0, 44.0]] ; right foot [[-7.4, -40.2, 69.7], [-1.0, -37.0, 65.0]] ; right hand with its fissure cluster [[-44.8, -25.5, 54.3], [-56.0, -14.0, 44.0]] (0 v
distance from the midline (mm), center of mass and peak: hand [44.8, 56.0] foot [7.4, 1.0]

=== claim:s2-activation
map region  left  right  left_strict  right_strict  tmax_left  tmax_right
 RH     S2   522     62          506             0      13.24        7.21
 RH  S2sum   618     93          600             0      13.24        7.93
 LH     S2   102    293            0           313       7.36        7.45
 LH  S2sum   125    341            0           364       8.42        7.64
 RF     S2    59      0            0             0       9.12        4.11
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
t=open("texts.py").read()
def rp(a,b):
    global t
    assert a in t,a[:60]; t=t.replace(a,b)
m=re.search(r'^"whole-brain-medulla-hands":.*$',t,re.M)
t=t[:m.start()]+'''"whole-brain-medulla-hands":("partially reproduced","Both hands activate the ipsilateral medulla: 234 voxels for the right hand, 68 for the left (60 to 102 in two earlier analyses). That part holds in every analysis and under the six readings of O4. The second part, voxels outside the cuneate nuclei, can be tested only in places that cannot be cuneate nucleus (the other side, above the mask, the front half of the mask), because no atlas of the nuclei could be had (see brainstem-nuclei). The right hand has 12 such voxels. The left hand has 4 in this run, so the line above says reproduced, but it had none in two earlier analyses that differ only in the random sampling of the registration. As for m1-somatotopy, a part counts as met only when it is met in every analysis, so the outcome is partial: only the ipsilateral part is firm."),'''+t[m.end():]
rp("By peak the foot is at 2 mm and the hand at 33 mm or 58 mm","By peak the foot is at 1 to 2 mm and the hand at 33 mm or at 56 to 58 mm")
rp("2 against 31 by peak","2 to 4 against 31 by peak"); rp("with the one at y = -16 it does not","with the one at y = -14 to -16 it does not")
rp("The first run of this notebook gave partially reproduced, and that outcome is kept. ","This run gives partially reproduced. ")
rp("the foot activity at about -16.5 and -16.","the foot activity at -16.4 (center) and -23 (peak; -16 in two earlier analyses).")
rp("The difference is about 2 mm, about one acquired voxel.","By center the difference is about 2 mm, about one acquired voxel.")
rp("In the strictest variants the cluster does not pass and both parts hold.","In the strictest variants the cluster can fall below the smallest cluster (it did in two earlier analyses), and then both parts hold.")
rp("In two of the strictest variants one stimulus falls short.","In some of the strictest variants a stimulus falls short.")
rp("about 240 for the right hand, 55 for the left hand, 35 for the right foot","233 for the right hand, 74 for the left hand, 24 for the right foot")
open("texts.py","w").write(t)
r=open("record.py").read()
a='    if i=="m1-somatotopy": d+='
assert a in r
r=r.replace(a,'''    if i=="whole-brain-medulla-hands": d+=["Assumed. A part of the criterion counts as met only when it is met in every analysis. The executed copy prints reproduced, because the left hand has 4 voxels in the front half of the mask. Two earlier analyses, which differ only in the random sampling of the ANTs registration, found none and gave partially reproduced."]
'''+a)
r=r.replace("The neighbour rule changes the outcome of whole-brain-medulla-hands. ","")
open("record.py","w").write(r)
E
v/bin/python build.py && v/bin/python record.py; cd  rm -rf entries/reddy-2024/__pycache__; python tools/entry.py check entries/reddy-2024; python tools/entry.py handover entries/reddy-2024; ls executed/reddy-2024/handover
python3 - <<'E'
import json
a=json.load(open("entries/reddy-2024/reproduce_reddy_2024.ipynb"))["cells"];b=json.load(open("executed/reddy-2024/reproduce_reddy_2024.ipynb"))["cells"]
print(len(a),len(b)); d=[(x["cell_type"],"".join(x["source"])[:50]) for x,y in zip(a,b) if "".join(x["source"])!="".join(y["source"])]; print(len(d)); print(*d,sep="\n")
E
date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/t0.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/t1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/t2.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/t3.jpg"
}
```

```
0 error(s)
wrote executed/reddy-2024/handover
reddy-2024.yaml
reproduce_reddy_2024.ipynb
sensory.py
102 102
7
('markdown', '**Result: reproduced.** The center of the right-ha')
('markdown', '**Result: partially reproduced.** One part holds i')
('markdown', '**Result: partially reproduced.** The second part ')
('markdown', '**Result: reproduced.** In the left thalamus the h')
('markdown', '**Result: reproduced.** Significant voxels in the ')
('markdown', '**Result: partially reproduced.** Both hands activ')
('markdown', '**Result: partially reproduced.** All three stimul')
Sat Jan  2 06:53:11 UTC 2027
```

Result: no output.

Result: no output.

Result: no output.

**Message**

[Image: original 1520x2167, displayed at 1403x2000. Multiply coordinates by 1.08 to map to original image.]

Result: no output.

**Message**

[Image: original 1520x2217, displayed at 1371x2000. Multiply coordinates by 1.11 to map to original image.]

**Agent**

The figures match the output. One number in the text is out of date: the overlap median is 0.21 in this run, not 0.19. I'll fix it and run the last checks.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/is 0.04 of the voxels active for either and 0.19 of the smaller set/is 0.04 of the voxels active for either and about 0.2 of the smaller set/' texts.py; grep -c "about 0.2 of the smaller" texts.py; v/bin/python build.py && v/bin/python record.py; cd  rm -rf entries/reddy-2024/__pycache__; python tools/entry.py check entries/reddy-2024; python tools/entry.py handover entries/reddy-2024; python3 -c "
import yaml,collections
a=yaml.safe_load(open('attempts/reddy-2024-01.yaml'));print(collections.Counter(o['outcome'] for o in a['outcomes']),len(a['findings']))"; git status --short entries attempts executed claims questions docs tools; git diff --stat; date -u
```

```
1
0 error(s)
wrote executed/reddy-2024/handover
Counter({'reproduced': 20, 'partially_reproduced': 7, 'not_reproduced': 2, 'blocked': 1}) 7
?? attempts/reddy-2024-01.yaml
?? entries/reddy-2024/
Sat Jan  2 06:54:00 UTC 2027
```

**Agent**

The reproduction of `reddy-2024` is finished and handed over: of 30 claims, 20 are reproduced, 7 partially, 2 not, and 1 is blocked. The final check gives 0 errors, and I committed nothing.

**The executed copy is slightly behind the source.** After the last run I corrected eight "Result" texts in the notebook. Code and outputs are unchanged, and the handover leaves those texts out. The entry's hash has changed, though, so the workflow will run the notebook again (about 47 minutes). I had no time for another run before 07:15.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| s1-contralateral | reproduced |
| s1-somatotopy | reproduced |
| s2-activation | reproduced |
| s2-somatotopy | reproduced |
| right-hand-fissure-cluster | reproduced |
| m1-contralateral | reproduced |
| m1-somatotopy | partially: the right-hand peak reading is unstable |
| thalamus-hands | reproduced |
| thalamus-foot-subthreshold | partially: the foot cluster passes the threshold here |
| thalamus-hand-medial-to-foot | reproduced |
| cerebellum-hands | reproduced |
| cerebellum-foot | reproduced |
| cerebellum-right-hand-contralateral | **not reproduced**: active voxels only in groups below the cluster size |
| putamen-contralateral | reproduced |
| putamen-somatotopy | reproduced |
| insula-foot-only | partially: the right hand is active there too |
| whole-brain-medulla-hands | partially: only the ipsilateral part is firm |
| whole-brain-no-foot-brainstem | **not reproduced**: 449 voxels, from clusters centered in the cerebellum |
| brainstem-ipsilateral-clusters | partially: the foot activity lies at the midline, slightly left |
| brainstem-nuclei | blocked, data missing: no atlas of the nuclei could be obtained |
| brainstem-clusters-distinct | reproduced (2 shared voxels; paper 1) |
| brainstem-hand-foot-position | reproduced |
| paired-hands-whole-brain | reproduced |
| paired-hands-brainstem | partially: left over right is also significant (8 voxels) |
| tsnr-improvement | reproduced |
| me-ica-degrees-of-freedom | reproduced (213; median 181, quartiles 170.75 and 190.5) |
| optimal-echo-time | partially: the putamen is at 40 ms |
| subject-level-hand-lateralization | reproduced |
| subject-level-no-foot-brainstem | reproduced |
| subject-level-overlap | reproduced |

Two outcomes changed between three full analyses that differed mainly in the random sampling of the ANTs registration: `m1-somatotopy` and `whole-brain-medulla-hands`. I count a part as met only if it held in all three, so both are partial. For `whole-brain-medulla-hands` the executed notebook itself prints "reproduced"; the record explains why I did not take that.

## 2. Dataset, assumptions and questions

**Findings about the dataset**
- **Distortion correction (major):** the correction in the deposited combined series appears to be applied in the wrong direction. The T1 images support the opposite direction in all 30 sessions. I analysed the series as deposited, as the paper did.
- **Runs in different spaces (major):** the two runs of a stimulus are stored in different spaces, and the dataset does not say so.
- **Derivatives (minor):** they are not described, and the motion parameters and T2* maps are not deposited.
- **Timing (minor):** in three of 60 scans the response does not follow the stored block times. The check cannot tell a wrong clock from a weak response.

**Findings about the paper**
- The Results and Discussion contradict each other on the thalamus.
- The group scripts use a variable they never set, and the distortion step gives no direction.
- Several method settings are not given.

**Main assumptions**
- Clusters join by faces, and smoothness comes from the subject residuals in functional space.
- Run 2 is registered to run 1.
- "Outside the cuneate nuclei" is tested only where those nuclei cannot lie.

**Questions for the paper's authors** (in the claim notes)
- Which cluster settings were used?
- How were the two runs aligned?
- Which threshold was used for the cerebellar lobules?
- How were the medullary nuclei outlined?
- Which regions are the "relevant regions" for echo time?
- Is foot activity medial or lateral to hand activity in the thalamus?
- On which side of the midline is the foot cluster in Figure 4?

I asked no questions of a reader.

## 3. Where the protocol was unclear, wrong or missing

1. **Random registration:** the five-seed rule does not fit a 47-minute pipeline. I ran five seeds for the cluster simulation only and used the three full analyses as evidence for the rest.
2. **Outcomes that change between full runs:** there is no rule for these, and `seed_sensitive` covers only the five seeds. I used the "met in every analysis" rule above.
3. **Text corrections after the last run:** any edit to the notebook's text changes the hash and calls for a full rerun. I corrected the source and report the difference here.
4. **One simulation shared by many claims:** the protocol does not say whose seed to use. I took the one from `s1-contralateral`.
5. **Tools that cannot be locked:** AFNI and FSL cannot be installed from a Python lock file. I rewrote their methods and recorded this as a deviation.
6. **Open detail O4 in the claims file:** it does not say in which space smoothness is measured. I ran the functional-space readings as deciding and the MNI-space ones as variants.
7. **Severity of a wrong correction in derived data:** it falls between `critical` and `major`. I chose `major`.
8. **Missing outside atlas:** no `blocked_by` value fits this exactly. I used `data_missing`.
9. **Cerebellar clusters reaching into the brainstem:** the criterion says both "any voxel" and "reported apart". I let any voxel decide and reported the clusters separately.

## 4. Runtime and failures

- The final run took 2,800 s (47 minutes) with four processes and passed. An earlier full run also passed (2,828 s).
- `antspyx` ignores its `random_seed` argument, so my first runs were not repeatable. I fixed this, and a test registration was then identical in two separate processes.
- One command hung for an hour earlier because of an endless loop in my model fitting, now fixed.

## End of run

110 turns, 272 minutes, $9.85 at API prices, result: success.
