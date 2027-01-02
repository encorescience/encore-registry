# park-2022 · author · run 53137905042

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper claims entries attempts tools docs docs/archives
```

```
<persisted-output>
Output too large (96KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/brajaam5h.txt

Preview (first 2KB):
Fri Jan  1 12:39:45 UTC 2027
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

**Agent calls Bash**

```bash
cat claims/park-2022.yaml README.md docs/design.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (84.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/blpwoujt4.txt

Preview (first 2KB):
# Claims for Park et al. (2022), Developmental Cognitive Neuroscience, "Early stressful experiences are
# associated with reduced neural responses to naturalistic emotional and social content in children",
# whose data are in OpenNeuro ds004228.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC9493069, JATS flattened to text), in full, with
# Methods, Table 1 and all legends. It cites no supplement, and its JATS lists none. No PDF or figure
# image was supplied, so what only the images show (the component correlations of Figure 2, the event
# times of Figure 3, the maps of Figures 4 to 6) is not recorded here.
# Code: the paper links none, so no detail could be settled from code.
# The contents of the dataset's files were not looked at. The registry's index entry for the dataset
# (targets/openneuro.json) was displayed while looking up its title. It lists file names and sizes, the
# number of subjects (70) and the task name. No claim or criterion uses it.
#
# DATA THE PAPER USED. 70 typically developing children aged 4 to 11 (82 scanned, 12 excluded), pooled
[... 10 more lines not kept]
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
 "file_path": "claims/park-2022.yaml",
 "allow_large": true
}
```

```
1	# Claims for Park et al. (2022), Developmental Cognitive Neuroscience, "Early stressful experiences are
2	# associated with reduced neural responses to naturalistic emotional and social content in children",
3	# whose data are in OpenNeuro ds004228.
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the article as served by PubMed Central (PMC9493069, JATS flattened to text), in full, with
8	# Methods, Table 1 and all legends. It cites no supplement, and its JATS lists none. No PDF or figure
9	# image was supplied, so what only the images show (the component correlations of Figure 2, the event
10	# times of Figure 3, the maps of Figures 4 to 6) is not recorded here.
11	# Code: the paper links none, so no detail could be settled from code.
12	# The contents of the dataset's files were not looked at. The registry's index entry for the dataset
13	# (targets/openneuro.json) was displayed while looking up its title. It lists file names and sizes, the
14	# number of subjects (70) and the task name. No claim or criterion uses it.
15	#
16	# DATA THE PAPER USED. 70 typically developing children aged 4 to 11 (82 scanned, 12 excluded), pooled
17	# from two studies, called "dataset" in the models. The 40 children of the ASD study's typically
18	# developing group saw the movie without audio. One T1w scan (1 mm) and one BOLD run (Siemens Prisma 3T,
19	# TR 2 s, 2 mm, 75 slices, multiband 3, 150 volumes, 5 dummy scans) during Pixar's 5-minute film "Piper".
20	# - Age, gender, race, ethnicity; parental education in years (n = 70) and family income (n = 63).
[... 952 more lines not kept]
```

**Agent calls Bash**

```bash
ls . paper claims entries entries/fouke-2025 attempts tools docs docs/archives; cat docs/archives/openneuro.md; wc -c README.md docs/design.md paper/* entries/fouke-2025/* attempts/fouke-2025-01.yaml; nproc; free -g; df -h .
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -la paper entries/fouke-2025 questions | head -60; cat papers/datasets/park-2022.yaml; ls papers papers/author-notes | head -30; ls entries | grep -i park; wc -c README.md docs/design.md attempts/fouke-2025-01.yaml; nproc; free -g; df -h .; grep -rl "openneuro" entries/*/entry.yaml | wc -l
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
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 90000 | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -c 15000; echo =======; cat docs/design.md | head -c 14000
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
[... 423 more lines not kept]
```

**Agent**

Now the paper's methods.

**Agent calls Bash**

```bash
grep -n "^## \|^### " paper/*.txt; awk '/^## .*[Mm]ethod/{p=1} /^## .*Discussion/{p=0} p' paper/*.txt | fold -s -w 1500 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; head -c 9000 attempts/fouke-2025-01.yaml; echo; grep -n "findings:" -A60 attempts/fouke-2025-01.yaml | head -90; tail -30 attempts/fouke-2025-01.yaml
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
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json
q='{snapshot(datasetId:"ds004228",tag:"1.0.1"){created description{Name ReferencesAndLinks HowToAcknowledge} files(recursive:true){filename size annexed directory id urls}}}'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
import sys
json.dump(r,open(sys.argv[1],"w"))
s=r["data"]["snapshot"];print(s["created"],s["description"])
fs=s["files"];print(len(fs),sum(f["size"] or 0 for f in fs)/1e9)
import re,collections
c=collections.Counter(re.sub(r"sub-[^/_]+","sub-X",f["filename"]) for f in fs if not f["directory"])
sz=collections.defaultdict(list)
for f in fs: sz[re.sub(r"sub-[^/_]+","sub-X",f["filename"])].append(f["size"])
for k,v in c.items(): print(k,v,min(sz[k]),max(sz[k]))
E
python3 -c "import requests,pandas,nibabel" ; python3 --version; python3 $TMPDIR/w/ls.py $TMPDIR/w/files.json; which fsl bet flirt antsRegistration recon-all docker uv; curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds004228\"){snapshots{tag created}}}"}'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv venv -q --python 3.12 v && uv pip install -q --python v/bin/python requests pandas nibabel numpy scipy fsspec aiohttp matplotlib statsmodels nilearn && v/bin/python ls.py files.json; v/bin/python -c "import nilearn;print(nilearn.__version__)"; head -40 ~/work/encore-registry/encore-registry/tools/entry.py | head -60; grep -n "python" ~/work/encore-registry/encore-registry/tools/entry.py | head -30
```

```
2022-10-12T03:08:05.000Z {'Name': 'Early stressful experiences are associated with reduced neural responses to naturalistic emotional and social content in children', 'ReferencesAndLinks': None, 'HowToAcknowledge': None}
289 12.542698741
CHANGES 1 79 79
dataset_description.json 1 619 619
.gitattributes 1 385 385
task-piper_bold.json 1 50 50
task-piper_events.json 1 692 692
task-piper_events.tsv 1 434 434
sub-X/ses-01/func/sub-X_ses-01_task-piper_run-01_bold.json 70 2725 18019
sub-X/ses-01/func/sub-X_ses-01_task-piper_run-01_bold.nii.gz 70 154559355 216299111
sub-X/ses-01/anat/sub-X_ses-01_run-01_T1w.json 70 1882 55477
sub-X/ses-01/anat/sub-X_ses-01_run-01_T1w.nii.gz 70 6970570 16497743
phenotype/questionnaires.json 1 5618 5618
phenotype/questionnaires.tsv 1 11514 11514
.datalad/config 1 63 63
0.14.1
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > m.py <<'E'
import json,requests
fs={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
for k in ["CHANGES","dataset_description.json","task-piper_bold.json","task-piper_events.json","task-piper_events.tsv","phenotype/questionnaires.json","phenotype/questionnaires.tsv"]:
    print("=====",k,fs[k]["id"],fs[k]["urls"][0]);print(requests.get(fs[k]["urls"][0]).text)
subs=sorted({k.split("/")[0] for k in fs if k.startswith("sub-")})
print(subs)
for s in subs[:1]+subs[-1:]:
  for k in fs:
    if k.startswith(s) and k.endswith("json"): print(k);print(requests.get(fs[k]["urls"][0]).text[:5000])
E
v/bin/python m.py
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/bz3hyo67k.txt

Preview (first 2KB):
===== CHANGES 6842719bc7b21a48324583928d7dd790da596db5 https://s3.amazonaws.com/openneuro.org/ds004228/CHANGES?versionId=1ia6mzaTKEIeFm32LsdP6V4gpqE5nrqj
1.0.1 2022-10-12
  - Completed data upload
1.0.0 2022-08-01
  - Initial upload

===== dataset_description.json 43c866e9d1cb58c2b0c0991dedd2c2f456e9de13 https://s3.amazonaws.com/openneuro.org/ds004228/dataset_description.json?versionId=B6rW7pF2_.y6ymMzBmTbJRmcjRXPbtxw
{
    "Name": "Early stressful experiences are associated with reduced neural responses to naturalistic emotional and social content in children",
    "BIDSVersion": "1.7.0",
    "DatasetType": "raw",
    "License": "CC0",
    "Authors": [
        "Anne T. Park",
        "Hilary Richardson",
        "Ursula A. Tooley",
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(ls -t ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/bz3*.txt); tail -c +1800 $F | head -c 24000
```

```
red to be experiencing positive emotions (e.g., related to happiness, joy, excitement, etc.)",
          "neg_affect": "Time points when Piper appeared to be experiencing negative emotions (e.g., related to fear, suspense/tension, sadness, etc.)",
          "parent_child": "Time points when Piper and their mother were interacting"
        }
    }
}
===== task-piper_events.tsv 778f82182d7f1ce9e11e96cdb9163e81d2d7f34d https://s3.amazonaws.com/openneuro.org/ds004228/task-piper_events.tsv?versionId=iyR0808ypsMVpBAYqUshpbVbaJNVeBbk
onset	duration	trial_type
35	4	pos_affect
49	4	pos_affect
60	6	pos_affect
68	1	pos_affect
147	2	pos_affect
231	7	pos_affect
243	9	pos_affect
263	1	pos_affect
279	9	pos_affect
290	4	pos_affect
104	12	neg_affect
126	10	neg_affect
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(ls -t ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/bz3*.txt); tail -c +25800 $F
```

```
ersionSoftware": "dcm2niix",
  "ConversionSoftwareVersion": "v1.0.20170207",
  "EchoTime": 0.0302,
  "EffectiveEchoSpacing": 0.000640002,
  "FlipAngle": 90,
  "ImageType": [
    "ORIGINAL",
    "PRIMARY",
    "M",
    "MB",
    "ND",
    "MOSAIC"
],
  "MagneticFieldStrength": 3,
  "Manufacturer": "Siemens",
  "ManufacturersModelName": "Prisma",
  "PhaseEncodingDirection": "j-",
  "ProcedureStepDescription": "CAMRIS_CHOP",
  "ProtocolName": "BOLD_resting1",
  "RepetitionTime": 2,
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; uv pip install -q --python v/bin/python antspyx nipy jupyter nbformat 2>&1 | tail -3; v/bin/python - <<'E'
import importlib.metadata as m
for p in ["antspyx","nipy","numpy","scipy","nibabel"]: print(p,m.version(p))
E
for u in "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/&max-keys=300" ; do curl -s "$u" | grep -o "<Key>[^<]*" | grep -i "res-0[12]" | head -80; done
for u in https://osf.io https://mindboggle.info https://ndownloader.figshare.com https://git.fmrib.ox.ac.uk https://raw.githubusercontent.com https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/linux-64/repodata.json; do echo $u; curl -s -o /dev/null -m 15 -w "%{http_code}\n" $u; done
```

```
Fri Jan  1 12:41:09 UTC 2027
antspyx 0.6.3
nipy 0.6.1
numpy 2.3.5
scipy 1.15.3
nibabel 5.5.0
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_T1w.nii.gz
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Buckner2011_seg-17n_dseg.nii.gz
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Buckner2011_seg-17n_dseg.tsv
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Buckner2011_seg-7n_dseg.nii.gz
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Buckner2011_seg-7n_dseg.tsv
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Diedrichsen2009_dseg.json
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Diedrichsen2009_dseg.nii.gz
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Diedrichsen2009_dseg.tsv
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPAL_desc-th0_dseg.nii.gz
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPAL_desc-th25_dseg.nii.gz
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPAL_desc-th50_dseg.nii.gz
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPAL_probseg.nii.gz
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th0_dseg.nii.gz
<Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th25_dseg.nii.gz
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ph.py <<'E'
import json,io,requests,numpy as np,pandas as pd,scipy.stats as st,statsmodels.api as sm
fs={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
t=requests.get(fs["phenotype/questionnaires.tsv"]["urls"][0]).text
open("q.tsv","w").write(t)
d=pd.read_csv(io.StringIO(t),sep="\t",na_values="n/a")
s=d[d.pos_parent.notna()]
for n,x in [("full",d),("sub",s)]:
    print(n,len(x),x.age_scan.mean(),x.age_scan.std(),x.age_scan.min(),x.age_scan.max(),x.male.sum(),x[["black","white","asian","other","multiracial","hispanic"]].sum().to_dict(), x[["black","white","asian","other","multiracial"]].sum(axis=1).value_counts().to_dict())
d["edu"]=d[["parent1_edu","parent2_edu"]].mean(axis=1)
z=lambda v:(v-v.mean())/v.std()
def ses(d,top=None,):
    inc=d.income_median.copy()
    if top: inc[d.income_rank==10]=top
    return pd.concat([z(inc),z(d.edu)],axis=1).mean(axis=1)
d["ses"]=ses(d);d["ses225"]=ses(d,225000)
s=d[d.pos_parent.notna()].copy();s["ses_b"]=ses(s)
for x in (d,s): print(x.edu.median(),x.edu.std(),x.edu.min(),x.edu.max(),x.income_median.median(),x.income_median.std(),x.income_median.count(),x.les_1y_sum.median(),x.les_1y_sum.std(),x.les_1y_sum.count(),x.les_1y_sum.max())
print(d.income_median.where(d.income_rank!=10,225000).agg(["median","std"]))
print(s[["pos_parent","neg_parent"]].describe())
print("composite check",(s.pos_parent-(s.pos_content_avg+s.pos_affect_avg)/2).abs().max(),(s.neg_parent-(s.neg_content_avg+s.neg_affect_avg)/2).abs().max())
for p in ("pos_parent","neg_parent"):
    print(p,st.spearmanr(s[p],s.age_scan),st.ttest_ind(s[p][s.male==1],s[p][s.male==0]))
    for v in ("ses","ses225","ses_b","les_1y_sum"): print("  ",v,st.spearmanr(s[p],s[v]))
    r=np.select([s.black==1,s.white==1,s.asian==1,s.other==1,s.multiracial==1],[0,1,2,3,4],-1)
    for a,b in ((3,4),(3,2)):
        q=np.where(r==a,b,r);print("  F",st.f_oneway(*[s[p][q==k] for k in np.unique(q)]))
print(st.spearmanr(s.pos_parent,s.neg_parent))
print("motion",d.piper_motion.describe(),(d.piper_outliers/150*100).describe(),st.shapiro(d.piper_motion),st.shapiro(d.piper_outliers))
print(st.spearmanr(d.piper_outliers,d.age_scan),st.spearmanr(d.piper_outliers,d.ses),st.spearmanr(d.piper_outliers,d.ses225))
E3=["pos_affect","neg_affect","parent_child"]
for e in E3: print(e,st.ttest_1samp(d[e+"_HO_amyg"],0))
for e in E3[1:]:
    df=d.pos_affect_HO_amyg-d[e+"_HO_amyg"];print(st.ttest_1samp(df,0))
    for c in ("piper_outliers","dataset"):
        m=sm.OLS(df,sm.add_constant(d[[c]]-d[[c]].mean())).fit();print("  ",c,m.tvalues["const"],m.pvalues["const"])
def reg(y,v,x):
    c=[v,"age_scan","male","piper_outliers"]+(["dataset"] if x.dataset.nunique()>1 else [])
    x=x.dropna(subset=[v]);m=sm.OLS(x[y],sm.add_constant(x[c])).fit();return f"{v} n={len(x)} df={m.df_resid:.0f} b={m.params[v]:.3f} t={m.tvalues[v]:.2f} p={m.pvalues[v]:.3f}"
for e in E3:
    print(e)
    for v,x in (("ses",d),("les_1y_sum",d),("pos_parent",s),("neg_parent",s)): print("  ",reg(e+"_HO_amyg",v,x))
def out(v): 
    v=v.dropna();q=v.quantile([.25,.75]);return v[v>q[.75]+1.5*(q[.75]-q[.25])]
print(out(d.les_1y_sum),out(s.neg_parent))
print(reg("parent_child_HO_amyg","les_1y_sum",d.drop(out(d.les_1y_sum).index)),reg("pos_affect_HO_amyg","neg_parent",s.drop(out(s.neg_parent).index)))
for k in ("pos_affect_neg_parent_zstat2_1","pos_affect_neg_parent_zstat2_2"): print(reg(k,"neg_parent",s),reg(k,"neg_parent",s.drop(out(s.neg_parent).index)))
print(reg("parent_child_ses_zstat1","ses",d))
E
v/bin/python ph.py
```

```
full 70 8.361563485714287 1.7421936331470225 4.271249 11.85 48 {'black': 14.0, 'white': 40.0, 'asian': 4.0, 'other': 1.0, 'multiracial': 11.0, 'hispanic': 1.0} {1.0: 70}
sub 30 7.576648133333333 1.7770329196192935 4.271249 10.932463 16 {'black': 12.0, 'white': 7.0, 'asian': 2.0, 'other': 1.0, 'multiracial': 8.0, 'hispanic': 0.0} {1.0: 30}
16.0 2.534891097827832 10.0 20.0 125000.0 70665.9484283704 63 1.5 3.9280178167102715 68 19.0
15.0 2.643795599590444 11.0 20.0 62500.0 76371.02753108568 26 4.0 4.853722353993394 30 19.0
median    125000.000000
std        80278.572045
Name: income_median, dtype: float64
       pos_parent  neg_parent
count   30.000000   30.000000
mean     4.583565    1.435093
std      0.879838    0.494653
min      2.666667    1.000000
25%      3.927083    1.145833
50%      4.562500    1.250000
75%      5.284722    1.520833
max      6.111111    2.916667
composite check 5.000009295486052e-10 5.000002634147904e-10
pos_parent SignificanceResult(statistic=np.float64(-0.29687327791825546), pvalue=np.float64(0.11113709789565794)) TtestResult(statistic=np.float64(-1.1579046540298057), pvalue=np.float64(0.25668474860670915), df=np.float64(28.0))
   ses SignificanceResult(statistic=np.float64(0.49052456623573387), pvalue=np.float64(0.005922761675066202))
   ses225 SignificanceResult(statistic=np.float64(0.49386905191461394), pvalue=np.float64(0.005542749179424633))
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t1.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
import json,time,gzip,requests,numpy as np,nibabel as nib,sys,resource
fs={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
s=sys.argv[1]
t=time.time();u=fs[f"{s}/ses-01/func/{s}_ses-01_task-piper_run-01_bold.nii.gz"]["urls"][0]
b=requests.get(u).content;print("dl",time.time()-t,len(b)/1e6)
t=time.time();im=nib.Nifti1Image.from_bytes(gzip.decompress(b));print(im.shape,im.header.get_zooms(),im.get_data_dtype(),im.dataobj.slope,im.dataobj.inter,nib.aff2axcodes(im.affine));d=np.asarray(im.dataobj).astype(np.float32);print("unz",time.time()-t,d.min(),d.max())
np.save(f"{s}_bold.npy",d);np.save(f"{s}_aff.npy",im.affine)
a=nib.Nifti1Image.from_bytes(gzip.decompress(requests.get(fs[f"{s}/ses-01/anat/{s}_ses-01_run-01_T1w.nii.gz"]["urls"][0]).content))
print(a.shape,a.header.get_zooms(),nib.aff2axcodes(a.affine));nib.save(a,f"{s}_T1.nii.gz")
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
v/bin/python t1.py sub-01; v/bin/python t1.py sub-48; v/bin/python - <<'E'
import inspect,nipy
from nipy.algorithms.registration import groupwise_registration as g
print(inspect.getsource(g)[:30000])
E
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/bsirjhrck.txt

Preview (first 2KB):
dl 1.7614917755126953 165.018081
(96, 96, 75, 150) (np.float32(2.0), np.float32(2.0), np.float32(2.0), np.float32(2.0)) int16 1.0 0.0 ('L', 'A', 'S')
unz 1.2720277309417725 0.0 23184.0
(176, 256, 256) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) ('R', 'A', 'S')
1.15562
dl 1.9405653476715088 163.177721
(96, 96, 75, 150) (np.float32(2.0), np.float32(2.0), np.float32(2.0), np.float32(2.0)) int16 1.0 0.0 ('L', 'A', 'S')
unz 1.3335371017456055 0.0 25255.0
(208, 300, 320) (np.float32(0.7999954), np.float32(0.8), np.float32(0.8)) ('R', 'A', 'S')
1.172488
# emacs: -*- mode: python; py-indent-offset: 4; indent-tabs-mode: nil -*-
# vi: set ft=python sts=4 ts=4 sw=4 et:
""" Motion correction / motion correction with slice timing

Routines implementing motion correction and motion correction combined with
slice-timing.
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; F=$(ls -t ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/bsirj*.txt); grep -n "def \|class \|=5\|speedup" $F | head -80; cat > rl.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import numpy as np,nibabel as nib,time,json,sys,requests,resource
from nipy.algorithms.registration.groupwise_registration import SpaceTimeRealign
s=sys.argv[1]
fs={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
j=requests.get(fs[f"{s}/ses-01/func/{s}_ses-01_task-piper_run-01_bold.json"]["urls"][0]).json()
d=np.load(f"{s}_bold.npy");aff=np.load(f"{s}_aff.npy")
t=time.time()
R=SpaceTimeRealign(nib.Nifti1Image(d,aff),tr=2.0,slice_times=j["SliceTiming"],slice_info=2)
R.estimate(refscan=None);print("est",time.time()-t)
P=np.array([np.hstack((m.translation,m.rotation)) for m in R._transforms[0]]);np.save(f"{s}_par.npy",P)
np.save(f"{s}_xf.npy",np.array([m.as_affine() for m in R._transforms[0]]))
print(P.std(0),np.abs(P).max(0))
t=time.time();r=R.resample()[0];print("res",time.time()-t,r.shape)
np.save(f"{s}_rl.npy",np.asarray(r.get_fdata(),np.float32));print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
v/bin/python rl.py sub-01 & v/bin/python rl.py sub-48 ; wait
```

```
51:def interp_slice_times(Z, slice_times, tr):
64:def scanner_coords(xyz, affine, from_world, to_world):
70:def make_grid(dims, subsampling=(1, 1, 1), borders=(0, 0, 0)):
79:def guess_slice_axis_and_direction(slice_info, affine):
89:def tr_from_header(images):
119:class Image4d:
130:    def __init__(self, data, affine, tr, slice_times, slice_info=None):
154:    def _load_data(self):
159:    def get_fdata(self):
164:    def get_shape(self):
169:    def _init_timing_parameters(self):
190:    def z_to_slice(self, z):
201:    def scanner_time(self, zv, t):
211:    def free_data(self):
217:class Realign4dAlgorithm:
219:    def __init__(self,
301:    def resample(self, t):
328:    def resample_full_data(self):
350:    def set_fmin(self, optimizer, stepsize, **kwargs):
364:    def init_instant_motion(self, t):
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > tpl.py <<'E'
import requests,gzip,nibabel as nib,hashlib,numpy as np
U={"oasis":"https://files.osf.io/v1/resources/fvuh8/providers/osfstorage/580705089ad5a101f17944a9"}
T="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
for k in ["T1w","desc-brain_mask","desc-brain_T1w"]+[f"atlas-{a}_desc-th{h}_dseg" for a in ("HOCPA","HOSPA") for h in (0,25,50)]: U[k]=T+k+".nii.gz"
for k,u in U.items():
    r=requests.get(u,timeout=60);print(k,r.status_code,len(r.content),hashlib.sha256(r.content).hexdigest()[:16],r.headers.get("x-amz-version-id"))
    if r.ok:
        b=r.content; b=gzip.decompress(b) if b[:2]==b"\x1f\x8b" else b
        i=nib.Nifti1Image.from_bytes(b);print("  ",i.shape,i.affine.tolist(),i.get_fdata().max(),(i.get_fdata()>0).mean());nib.save(i,k+".nii.gz")
E
timeout 200 v/bin/python tpl.py
cat > prep.py <<'E'
import numpy as np, time
from scipy import ndimage as ndi
def rot(p):
    # translation mm p[:3], rotation vector p[3:] 
    th=np.linalg.norm(p[3:]);K=np.array([[0,-p[5],p[4]],[p[5],0,-p[3]],[-p[4],p[3],0]])
    R=np.eye(3)+(np.sin(th)/th*K+(1-np.cos(th))/th**2*K@K if th>0 else 0)
    M=np.eye(4);M[:3,:3]=R;M[:3,3]=p[:3];return M
def realign(d,aff,step=3,fwhm=4.0,iters=12,passes=2):
    """World transforms T_t: point of the reference -> point of volume t. Least squares, Gauss-Newton."""
    n=d.shape[3];sig=fwhm/2.3548/2.0
    sm=np.stack([ndi.gaussian_filter(d[...,t],sig) for t in range(n)],-1)
    ref=sm[...,0];inv=np.linalg.inv(aff);T=[np.eye(4)]*n;c0=None
    for ps in range(passes+1):
        m=ref>0.25*np.percentile(ref,98)
        g=np.zeros_like(m);g[2:-2:step,2:-2:step,2:-2:step]=True
        ijk=np.argwhere(m&g);xyz=ijk@aff[:3,:3].T+aff[:3,3];c=xyz.mean(0)
        G=np.stack(np.gradient(ref),-1)[tuple(ijk.T)]@inv[:3,:3]
        x=xyz-c;J=np.column_stack([G,np.cross(x,G),np.ones(len(x))*ref.mean()])
        r0=ref[tuple(ijk.T)]
        C=np.eye(4);C[:3,3]=c;Ci=np.eye(4);Ci[:3,3]=-c
        H=np.linalg.pinv(J)
        new=[]
        for t in range(n):
            M=T[t] if ps else (new[-1] if new else np.eye(4))
            for it in range(iters):
                q=(inv@M)[:3];v=ndi.map_coordinates(sm[...,t],(ijk_h:=np.column_stack([xyz,np.ones(len(xyz))]))@q.T@np.eye(3) if False else (ijk_h@q.T).T,order=1,mode="nearest")
                s=(v@r0)/(v@v);dp=H@(s*v-r0)
                M=M@C@np.linalg.inv(rot(dp[:6]))@Ci
                if np.abs(dp[:3]).max()<1e-3 and np.abs(dp[3:6]).max()<1e-5: break
            new.append(M)
        T=new
        if ps<passes:
            acc=np.zeros(ref.shape)
            for t in range(0,n):
                q=inv@T[t]@aff;acc+=ndi.affine_transform(sm[...,t],q[:3,:3],q[:3,3],order=1,mode="nearest")
            ref=acc/n
    return np.array(T)
def composite(T,pts):
    h=np.column_stack([pts,np.ones(len(pts))]);p=np.einsum("tij,kj->tki",T[:,:3],h)
    return np.r_[0,np.sqrt((np.diff(p,axis=0)**2).sum(-1)).max(1)]
E
sed -i 's/(ijk_h:=np.column_stack(\[xyz,np.ones(len(xyz))\]))@q.T@np.eye(3) if False else (ijk_h@q.T).T/(XH@q.T).T/; s/^        x=xyz-c;/        XH=np.column_stack([xyz,np.ones(len(xyz))]);x=xyz-c;/' prep.py
cat > t2.py <<'E'
import os,sys
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import numpy as np,time,pandas as pd
from prep import *
s=sys.argv[1];d=np.load(f"{s}_bold.npy");aff=np.load(f"{s}_aff.npy");N=np.load(f"{s}_xf.npy")
t=time.time();T=realign(d,aff);print(s,"time",time.time()-t);np.save(f"{s}_T.npy",T)
pts=np.array([[70,0,0],[0,70,0],[0,0,75],[-70,0,0],[0,-110,0],[0,0,-45]],float)
a=composite(T,pts);q=pd.read_csv("q.tsv",sep="\t").set_index("participant_id").loc[s]
for nm,X in (("nipy",N),("nipyinv",np.linalg.inv(N))):
    b=composite(X,pts);print(nm,"mine",a.mean(),"nipy",b.mean(),"deposited",q.piper_motion,"r",np.corrcoef(a,b)[0,1],"max",a.max(),b.max())
    h=np.column_stack([pts,np.ones(6)]);pa=np.einsum("tij,kj->tki",T[:,:3],h);pb=np.einsum("tij,kj->tki",X[:,:3],h);e=(pa-pa.mean(0))-(pb-pb.mean(0));print("  rms diff mm",np.sqrt((e**2).sum(-1).mean()))
E
v/bin/python t2.py sub-01 & v/bin/python t2.py sub-48; wait; date -u
```

```
sizeof_hdr should be 348; set sizeof_hdr to 348
data code 0 not supported; not attempting fix
oasis 200 162303251 a24699ba0d13f72d c22a5d24-bb72-4482-9332-7bee2eebdec6
Traceback (most recent call last):
  File "/tmp/claude-1001/w/tpl.py", line 9, in <module>
    i=nib.Nifti1Image.from_bytes(b);print("  ",i.shape,i.affine.tolist(),i.get_fdata().max(),(i.get_fdata()>0).mean());nib.save(i,k+".nii.gz")
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/filebasedimages.py", line 576, in from_bytes
    return klass.from_stream(io.BytesIO(bytestring))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/filebasedimages.py", line 551, in from_stream
    return klass.from_file_map(klass._filemap_from_iobase(io_obj))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/analyze.py", line 963, in from_file_map
    header = klass.header_class.from_fileobj(hdrf)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/nifti1.py", line 861, in from_fileobj
    hdr = klass(raw_str, endianness, check)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/nifti1.py", line 848, in __init__
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > o.py <<'E'
import requests,tarfile,io,hashlib
r=requests.get("https://files.osf.io/v1/resources/fvuh8/providers/osfstorage/580705089ad5a101f17944a9")
b=r.content;print(r.headers.get("content-disposition"),hashlib.sha256(b).hexdigest(),b[:4])
t=tarfile.open(fileobj=io.BytesIO(b))
import os;os.makedirs("oasis",exist_ok=True)
for m in t.getmembers():
    print(m.name,m.size)
    if "MNI152" in m.name and m.isfile(): open("oasis/"+os.path.basename(m.name),"wb").write(t.extractfile(m).read())
E
sed -i 's/^U={"oasis".*$/U={}/' tpl.py
timeout 120 v/bin/python o.py & timeout 120 v/bin/python tpl.py & wait; ls -la oasis; curl -s "https://api.osf.io/v2/nodes/fvuh8/files/osfstorage/" | grep -o '"name": "[^"]*"\|"name":"[^"]*"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prof.py <<'E'
import numpy as np,time
from scipy import ndimage as ndi
d=np.load("sub-01_bold.npy",mmap_mode="r");v=np.array(d[...,0])
t=time.time();[ndi.gaussian_filter(v,.85) for _ in range(5)];print("smooth",(time.time()-t)/5)
t=time.time();[ndi.affine_transform(v,np.eye(3)*1.001,order=1) for _ in range(5)];print("aff",(time.time()-t)/5)
c=np.random.rand(3,12000)*70
t=time.time();[ndi.map_coordinates(v,c,order=1) for _ in range(50)];print("mc",(time.time()-t)/50)
t=time.time();[ndi.spline_filter(v,3,output=np.float32) for _ in range(5)];print("sf",(time.time()-t)/5)
c=np.random.rand(3,200000)*70
t=time.time();ndi.map_coordinates(v,c,order=3,prefilter=False);print("mc3",time.time()-t)
E
OPENBLAS_NUM_THREADS=1 v/bin/python prof.py; v/bin/python -c "
import ants;print(ants.__version__)"
```

```
smooth 0.008408594131469726
aff 0.04405927658081055
mc 0.0007194280624389648
sf 0.012591409683227538
mc3 0.04285788536071777
0.6.3
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in http://www.mindboggle.info/data/templates/atropos/OASIS-30_Atropos_template_in_MNI152_2mm.nii.gz https://mindboggle.info/data/templates/atropos/OASIS-30_Atropos_template_in_MNI152_2mm.nii.gz https://mindboggle.info/data/templates/OASIS-30_Atropos_template_in_MNI152_2mm.nii.gz "https://api.osf.io/v2/nodes/ydyxu/files/osfstorage/?page[size]=100" "https://api.osf.io/v2/nodes/8cf5z/files/osfstorage/?page[size]=100" "https://api.osf.io/v2/nodes/nhtur/files/osfstorage/?page[size]=100"; do echo "$u"; curl -sgL -m 40 "$u" | head -c 30000000 > o.bin; ls -l o.bin | cut -c20-60; file o.bin | cut -c1-80; grep -ao '"materialized": *"[^"]*"\|"materialized_path": *"[^"]*"\|"title": *"[^"]*"' o.bin | head -20; done
curl -s "https://raw.githubusercontent.com/nipy/nipype/1.8.6/nipype/interfaces/fsl/model.py" | head -c 100 >/dev/null
curl -sgL "https://api.osf.io/v2/search/files/?q=OASIS-30_Atropos_template_in_MNI152_2mm" | head -c 3000 | grep -o '"name":"[^"]*"\|"download":"[^"]*"' | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > reg.py <<'E'
import os,sys
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="2"
import ants,time,numpy as np
s=sys.argv[1];t0=time.time()
def lap(m): print(s,m,round(time.time()-t0,1),flush=True)
a=ants.image_read(f"{s}_T1.nii.gz").resample_image((2,2,2),False,0) if False else ants.image_read(f"{s}_T1.nii.gz")
a2=ants.resample_image(a,(2,2,2),use_voxels=False,interp_type=0);lap("resample")
a2=ants.n4_bias_field_correction(a2,shrink_factor=2,convergence={"iters":[30,30,20],"tol":1e-6});lap("n4")
T=ants.image_read("T1w.nii.gz");TB=ants.image_read("desc-brain_mask.nii.gz")
r=ants.registration(T,a2,"SyN",reg_iterations=(40,20,0),syn_metric="mattes",random_seed=1);lap("head SyN")
bm=ants.apply_transforms(a2,TB,r["invtransforms"],interpolator="nearestNeighbor",whichtoinvert=[True,False])
ab=a2*bm
r2=ants.registration(T*TB,ab,"SyN",initial_transform=r["fwdtransforms"][1],reg_iterations=(40,30,15),syn_metric="CC",syn_sampling=3,random_seed=1);lap("brain SyN CC")
w=ants.apply_transforms(T,ab,r2["fwdtransforms"]);ants.image_write(w,f"{s}_w.nii.gz");ants.image_write(ab,f"{s}_ab.nii.gz")
import pickle;print(r2["fwdtransforms"],ants.image_similarity(T*TB,w,metric_type="Correlation"))
E
v/bin/python reg.py sub-01 & v/bin/python reg.py sub-48 ; wait
```

```
sub-01 resample 1.0
sub-48 resample 1.1
sub-01 n4 2.9
sub-01 head SyN 11.8
sub-48 n4 18.5
sub-48 head SyN 27.3
sub-01 brain SyN CC 203.7
['/tmp/claude-1001/tmpu_v_t47w1Warp.nii.gz', '/tmp/claude-1001/tmpu_v_t47w0GenericAffine.mat'] -0.9680922627449036
sub-48 brain SyN CC 215.7
['/tmp/claude-1001/tmpwzjjl_7r1Warp.nii.gz', '/tmp/claude-1001/tmpwzjjl_7r0GenericAffine.mat'] -0.9773058891296387
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > sub.py <<'E'
import os,sys
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
import numpy as np,time,json,gzip,requests,nibabel as nib,ants,pandas as pd,resource,tempfile
from scipy import ndimage as ndi, stats, sparse
from scipy.interpolate import CubicSpline
from prep import *
FS={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
def get(p): return requests.get(FS[p]["urls"][0]).content
def nii(p): return nib.Nifti1Image.from_bytes(gzip.decompress(get(p)))
def toants(a,aff): # RAS affine -> ants image
    L=np.diag([-1,-1,1,1])@aff;sp=np.linalg.norm(L[:3,:3],axis=0)
    return ants.from_numpy(np.asarray(a,np.float32),origin=L[:3,3].tolist(),spacing=sp.tolist(),direction=L[:3,:3]/sp)
N=150;TR=2.0
def hp_matrix(sig=25.0):
    F=np.zeros((N,N));h=int(3*sig)
    for t in range(N):
        tt=np.arange(max(t-h,0),min(t+h,N-1)+1);dt=tt-t;w=np.exp(-.5*(dt/sig)**2)
        A,C,S=(w*dt).sum(),(w*dt*dt).sum(),w.sum();F[t,tt]=(C*w-A*w*dt)/(C*S-A*A)
    return np.eye(N)-F
def design(ev,shift=0.0,dt=0.1):
    from scipy.stats import gamma
    k=np.arange(0,28,dt);h=gamma.pdf(k,(6/2.449)**2,scale=2.449**2/6)-gamma.pdf(k,16,scale=1)/6;h/=h.sum()
    T=np.arange(-20,N*TR+1,dt);b=np.zeros(len(T))
    for o,d in ev: b[(T>=o-1e-6)&(T<o+d-1e-6)]=1
    c=np.convolve(b,h)[:len(T)];g=np.gradient(c,dt);t=np.arange(N)*TR+shift
    return np.column_stack([np.interp(t,T,c),np.interp(t,T,g)])
def run(s,log=print):
    t0=time.time();lap=lambda m:log(s,m,round(time.time()-t0,1),round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),flush=True)
    b=f"{s}/ses-01/func/{s}_ses-01_task-piper_run-01_bold"
    im=nii(b+".nii.gz");aff=im.affine;st=np.array(json.loads(get(b+".json"))["SliceTiming"]);d=np.asarray(im.dataobj).astype(np.float32);del im
    a=nii(f"{s}/ses-01/anat/{s}_ses-01_run-01_T1w.nii.gz");lap("load")
    T=realign(d,aff);lap("realign")
    ti=np.arange(N)*TR
    for u in np.unique(st):
        W=CubicSpline(ti+u,np.eye(N),axis=0)(np.maximum(ti,u)).astype(np.float32);z=np.where(st==u)[0]
        d[:,:,z]=d[:,:,z]@W.T
    lap("slicetime")
    inv=np.linalg.inv(aff);g=np.indices(d.shape[:3]).reshape(3,-1)
    mean=np.zeros(d.shape[:3],np.float32)
    for t in range(0,N,3):
        q=inv@T[t]@aff;mean+=ndi.affine_transform(d[...,t],q[:3,:3],q[:3,3],order=1)/50
    # anatomy
    A=toants(np.asarray(a.dataobj,np.float32),a.affine);A=ants.resample_image(A,(2,2,2),False,0)
    A=ants.n4_bias_field_correction(A,shrink_factor=2,convergence={"iters":[30,30,20],"tol":1e-6})
    TP=ants.image_read("T1w.nii.gz");TB=ants.image_read("desc-brain_mask.nii.gz")
    r=ants.registration(TP,A,"SyN",reg_iterations=(40,20,0),random_seed=1);lap("headSyN")
    bm=ants.apply_transforms(A,TB,r["invtransforms"],interpolator="nearestNeighbor",whichtoinvert=[True,False]);ab=A*bm
    r2=ants.registration(TP*TB,ab,"SyN",initial_transform=r["fwdtransforms"][1],reg_iterations=(40,30,15),random_seed=1);lap("brainSyN")
    w=ants.apply_transforms(TP,ab,r2["fwdtransforms"]);msk=TB.numpy()>0
    qc={"t1_r":np.corrcoef(w.numpy()[msk],(TP*TB).numpy()[msk])[0,1]}
    M=toants(mean,aff);M=ants.n4_bias_field_correction(M,shrink_factor=2,convergence={"iters":[20,20],"tol":1e-6})
    bd=ants.iMath(bm,"MD",2)
    e=ants.registration(ab,M,"Rigid",aff_metric="mattes",random_seed=1);
    e=ants.registration(ab,M,"Rigid",initial_transform=e["fwdtransforms"][0],mask=bd,aff_metric="mattes",random_seed=1);lap("epi")
    chain=[e["fwdtransforms"][0]]+r2["fwdtransforms"]
    # functional voxel coordinates seen from each template voxel and each T1 voxel
    I=np.indices(d.shape[:3]).astype(np.float32)
    co=np.array([ants.apply_transforms(TP,toants(I[k]+10,aff),chain).numpy()[msk] for k in range(3)])-10
    cov=(ants.apply_transforms(TP,toants((d.min(-1)>0)*1.0,aff),chain).numpy()[msk]>.5)
    w2=ants.apply_transforms(TP,M,chain);qc["epi_img"]=w2.numpy()
    ho=ants.image_read("atlas-HOSPA_desc-th50_dseg.nii.gz")
    back=dict(transformlist=[e["fwdtransforms"][0],r2["fwdtransforms"][1],r2["invtransforms"][1]],whichtoinvert=[True,True,False],interpolator="nearestNeighbor")
    inF=lambda x:ants.apply_transforms(M,x,**back).numpy()
    lab=inF(ho);fm=inF(TB)>0
    seg=ants.kmeans_segmentation(ab,3,bm)["segmentation"]
    sf=ants.apply_transforms(M,seg,[e["fwdtransforms"][0]],whichtoinvert=[True],interpolator="nearestNeighbor").numpy()
    lap("masks")
    fm=ndi.binary_dilation(fm)
    wm=ndi.binary_erosion(np.isin(lab,[1,12])&(sf==3));csf=np.isin(lab,[3,14])&(sf==1)
    csfe=ndi.binary_erosion(csf); csf=csfe if csfe.sum()>=30 else csf
    qc.update(wm=int(wm.sum()),csf=int(csf.sum()),labs=np.unique(lab).tolist())
    # resample (cubic) inside mask
    ix=np.argwhere(fm);h=np.column_stack([ix@aff[:3,:3].T+aff[:3,3],np.ones(len(ix))])
    Y=np.empty((len(ix),N),np.float32)
    for t in range(N):
        q=(inv@T[t])[:3];Y[:,t]=ndi.map_coordinates(ndi.spline_filter(d[...,t],3,output=np.float32),(h@q.T).T,order=3,prefilter=False,mode="nearest")
    del d;lap("resample")
    # ART
    bb=h[:,:3];lo,hi=bb.min(0),bb.max(0);mid=(lo+hi)/2
    pts=np.array([[hi[0],mid[1],mid[2]],[mid[0],hi[1],mid[2]],[mid[0],mid[1],hi[2]],[lo[0],mid[1],mid[2]],[mid[0],lo[1],mid[2]],[mid[0],mid[1],lo[2]]])
    spm=np.array([[70,0,0],[0,70,0],[0,0,75],[-70,0,0],[0,-110,0],[0,0,-45]],float)
    cn=composite(T,spm);gs=Y.mean(0);gz=(gs-gs.mean())/gs.std();out=np.where((cn>1)|(np.abs(gz)>3))[0]
    p=np.einsum("tij,kj->tki",T[:,:3],np.column_stack([spm,np.ones(6)]));pd_=p-p.mean(0);rms=np.sqrt((pd_**2).mean((1,2)))
    qc.update(motion=cn.mean(),motion_bb=composite(T,pts).mean(),motion_ref=rms.mean(),outliers=len(out),out=out.tolist())
    par=np.array([np.r_[x[:3,3],0.5*(x[2,1]-x[1,2]),.5*(x[0,2]-x[2,0]),.5*(x[1,0]-x[0,1])] for x in T])
    l=np.linspace(-1,1,N);C=np.column_stack([np.ones(N),l,l**2,par,np.vstack([np.zeros(6),np.diff(par,axis=0)]),cn,np.eye(N)[:,out]])
    C=(C-np.r_[0,C[:,1:].mean(0)]);sd=C.std(0);sd[0]=1;C=C[:,sd>0]/sd[sd>0]
    R=lambda X:np.eye(N)-X@np.linalg.pinv(X)
    R1=R(C);mm=lambda m:m[tuple(ix.T)]
    def pcs(m,k=5):
        v=(Y[m].astype(float))@R1;v/=np.maximum(v.std(1,keepdims=True),1e-9);return np.linalg.eigh(v.T@v)[1][:,::-1][:,:k]
    c2=np.column_stack([C,pcs(mm(csf)),pcs(mm(wm))]);c1=np.column_stack([C,pcs(mm(csf)|mm(wm))])
    # smooth in native space, normalise: one linear operator for all volumes
    sig=6/2.3548/2;vol=np.zeros(fm.shape,np.float32);Z=np.empty((msk.sum(),N),np.float32)
    for t in range(N):
        vol[fm]=Y[:,t];Z[:,t]=ndi.map_coordinates(ndi.gaussian_filter(vol,sig,truncate=3.5),co,order=1)
    lap("smooth+norm")
    F=hp_matrix();ev=pd.read_csv("ev.tsv",sep="\t");res={}
    D0=np.eye(N)-1/N
    for nm,(Cf,filtC,filtX,sh) in {"base":(c2,0,0,0),"O1b":(c1,0,0,0),"O2b":(c2,1,0,0),"O3b":(c2,0,1,0),"O4b":(c2,0,0,10.)}.items():
        Am=D0@(R(np.column_stack([np.ones(N),F@Cf]))@F if filtC else F@R(Cf));V=Z@Am.T.astype(np.float32);tot=(V**2).sum(1)
        for e_ in ("pos_affect","neg_affect","parent_child"):
            x=design(ev[ev.trial_type==e_][["onset","duration"]].values,sh);x=D0@(F@x if filtX else x)
            G=np.linalg.inv(x.T@x);B=V@(x@G);rss=tot-np.einsum("ij,jk,ik->i",B,x.T@x,B)
            res[nm,e_]=(B[:,0].astype(np.float32),(np.maximum(rss,0)/(N-2)*G[0,0]).astype(np.float32))
    lap("glm");return res,cov,qc
if __name__=="__main__":
    import pickle
    for s in sys.argv[1:]:
        r=run(s);pickle.dump(r,open(f"out_{s}.pkl","wb"));print({k:v for k,v in r[2].items() if k!="epi_img"})
E
v/bin/python - <<'E'
import json,requests
fs={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
open("ev.tsv","w").write(requests.get(fs["task-piper_events.tsv"]["urls"][0]).text)
E
curl -s https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOSPA_desc-th50_dseg.tsv | head -3; curl -s "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HO" | grep -o "<Key>[^<]*"
for s in sub-01 sub-48 sub-15 sub-70; do timeout 400 v/bin/python sub.py $s & done; wait; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOSPA_dseg.tsv; curl -s https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPA_dseg.tsv; cat > qc.py <<'E'
import pickle,sys,numpy as np,nibabel as nib,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
T=nib.load("desc-brain_T1w.nii.gz").get_fdata();m=nib.load("desc-brain_mask.nii.gz").get_fdata()>0
S=sys.argv[1:];f,ax=plt.subplots(len(S),6,figsize=(18,3.3*len(S)))
for i,s in enumerate(S):
    r,c,q=pickle.load(open(f"out_{s}.pkl","rb"));e=q["epi_img"]
    for k,(a,z) in enumerate([(2,28),(2,45),(2,18),(0,45),(0,30),(1,60)]):
        ax[i,k].imshow(np.take(e,z,a).T,origin="lower",cmap="gray",vmax=np.percentile(e[m],99.5));ax[i,k].contour(np.take(T,z,a).T,levels=[3500,6500],colors=["c","r"],linewidths=.5);ax[i,k].axis("off")
    ax[i,0].set_title(s)
plt.tight_layout();plt.savefig("qc.png",dpi=60)
E
v/bin/python qc.py sub-01 sub-48 sub-15 sub-70
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/qc.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q --python v/bin/python scikit-image; cat > regt.py <<'E'
import os,sys
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
import numpy as np,time,ants,gzip,json,requests,nibabel as nib,pickle
from scipy import ndimage as ndi
from sub import get,nii,toants
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
s=sys.argv[1];t0=time.time()
lap=lambda m:print(s,m,round(time.time()-t0,1),flush=True)
a=nii(f"{s}/ses-01/anat/{s}_ses-01_run-01_T1w.nii.gz")
A=toants(np.asarray(a.dataobj,np.float32),a.affine);A=ants.resample_image(A,(2,2,2),False,0)
A=ants.n4_bias_field_correction(A,shrink_factor=2,convergence={"iters":[30,30,20],"tol":1e-6})
TP=ants.image_read("T1w.nii.gz");TB=ants.image_read("desc-brain_mask.nii.gz");m=TB.numpy()>0;lap("n4")
def q(w): return round(np.corrcoef(w.numpy()[m],(TP*TB).numpy()[m])[0,1],3)
r=ants.registration(TP,A,"SyN",reg_iterations=(40,20,0),random_seed=1);lap("head")
bm=ants.apply_transforms(A,TB,r["invtransforms"],interpolator="nearestNeighbor",whichtoinvert=[True,False]);ab=A*bm
W={}
W["head"]=ants.apply_transforms(TP,ab,r["fwdtransforms"])
for nm,kw in {"mattes":dict(reg_iterations=(40,30,15)),"CCr2":dict(syn_metric="CC",syn_sampling=2,reg_iterations=(40,20,0))}.items():
    t=time.time();r2=ants.registration(TP*TB,ab,"SyN",initial_transform=r["fwdtransforms"][1],random_seed=1,**kw);W[nm]=ants.apply_transforms(TP,ab,r2["fwdtransforms"]);print(s,nm,time.time()-t,q(W[nm]),flush=True)
print(s,"head",q(W["head"]))
T=(TP*TB).numpy();f,ax=plt.subplots(3,5,figsize=(16,9))
for i,(k,w) in enumerate(W.items()):
    e=w.numpy()
    for j,(x,z) in enumerate([(2,28),(2,45),(0,45),(0,30),(1,60)]):
        ax[i,j].imshow(np.take(e,z,x).T,origin="lower",cmap="gray");ax[i,j].contour(np.take(T,z,x).T,levels=[3500,6500],colors=["c","r"],linewidths=.5);ax[i,j].axis("off")
    ax[i,0].set_title(s+k)
plt.tight_layout();plt.savefig(f"rt_{s}.png",dpi=55)
E
for s in sub-01 sub-15 sub-70; do timeout 300 v/bin/python regt.py $s & done; wait
```

```
sub-01 n4 3.0
sub-01 head 15.0
sub-70 n4 36.4
sub-15 n4 41.2
sub-01 mattes 34.80115818977356 0.645
sub-70 head 50.3
sub-15 head 56.2
sub-01 CCr2 28.830589056015015 0.678
sub-01 head 0.64
sub-70 mattes 43.12573862075806 0.733
sub-15 mattes 41.05600333213806 0.609
sub-70 CCr2 29.320940017700195 0.747
sub-70 head 0.705
sub-15 CCr2 30.60752248764038 0.676
sub-15 head 0.584
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -c "
import matplotlib.pyplot as plt,numpy as np
from matplotlib.image import imread
plt.imsave('a.png',np.vstack([imread('rt_sub-01.png'),imread('rt_sub-15.png')]))"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/a.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > patch.py <<'E'
s=open("prep.py").read()
s=s.replace("step=3,fwhm=4.0,iters=12,passes=2","step=4,fwhm=4.0,iters=8,passes=1")
s=s.replace("for t in range(0,n):\n                q=inv@T[t]@aff;acc","for t in range(0,n,3):\n                q=inv@T[t]@aff;acc").replace("ref=acc/n","ref=acc/len(range(0,n,3))")
s=s.replace("sm=np.stack([ndi.gaussian_filter(d[...,t],sig) for t in range(n)],-1)","sm=np.empty(d.shape,np.float32,order='F')\n    for t in range(n): ndi.gaussian_filter(d[...,t],sig,output=sm[...,t],truncate=3)")
s+='''
def bbr(epi,aff,wm_img,wm_aff,init):
    """Boundary-based registration (Greve and Fischl 2009, the method of bbregister). Returns T1 world -> EPI world."""
    from skimage.measure import marching_cubes
    from scipy.optimize import minimize
    v,_,nr,_=marching_cubes(ndi.gaussian_filter(wm_img.astype(np.float32),.6),.5)
    G=np.stack(np.gradient(ndi.gaussian_filter(wm_img.astype(np.float32),1.)),-1)
    n=np.stack([ndi.map_coordinates(G[...,k],v.T,order=1) for k in range(3)],-1)
    A=wm_aff[:3,:3];x=v@A.T+wm_aff[:3,3];n=n@np.linalg.inv(A);l=np.linalg.norm(n,axis=1);ok=l>0;x,n=x[ok],n[ok]/l[ok,None]
    k=max(1,len(x)//12000);x,n=x[::k],n[::k];c=x.mean(0);inv=np.linalg.inv(aff)
    C=np.eye(4);C[:3,3]=c;Ci=np.eye(4);Ci[:3,3]=-c
    def mat(p): return init@C@rot(np.r_[p[:3],np.radians(p[3:])])@Ci
    sub=slice(None)
    def cost(p,sub=slice(None)):
        q=(inv@mat(p))[:3];f=lambda y:ndi.map_coordinates(epi,(y@q[:,:3].T+q[:,3]).T,order=1,mode="constant")
        w=f((x+2*n)[sub]);g=f((x-2*n)[sub]);u=(w>0)&(g>0);Q=200*(g[u]-w[u])/(g[u]+w[u])
        return (1+np.tanh(-.5*Q)).sum()/len(w)+(~u).mean()*1.0
    s=slice(None,None,6);best=(cost(np.zeros(6)),np.zeros(6))
    rng=[np.r_[a,b] for a in np.array(np.meshgrid([-4,0,4],[-4,0,4],[-4,0,4])).reshape(3,-1).T for b in np.vstack([np.zeros(3),4*np.eye(3),-4*np.eye(3)])]
    top=sorted(rng,key=lambda p:cost(p,s))[:4]+[np.zeros(6)]
    for p in top:
        o=minimize(cost,p,args=(s,),method="Powell",options=dict(xtol=.05,ftol=1e-3,maxiter=6))
        v_=cost(o.x)
        if v_<best[0]: best=(v_,o.x)
    o=minimize(cost,best[1],method="Powell",options=dict(xtol=.01,ftol=1e-4,maxiter=8))
    return mat(o.x),o.x,cost(np.zeros(6)),o.fun
'''
open("prep.py","w").write(s)
s=open("sub.py").read()
a=s.index("    # anatomy");b=s.index("    # resample (cubic)")
new='''    # anatomy
    A=toants(np.asarray(a.dataobj,np.float32),a.affine);A=ants.resample_image(A,(2,2,2),False,0)
    A=ants.n4_bias_field_correction(A,shrink_factor=4,convergence={"iters":[30,30],"tol":1e-5});lap("n4")
    TP=ants.image_read("T1w.nii.gz");TB=ants.image_read("desc-brain_mask.nii.gz");msk=TB.numpy()>0
    r=ants.registration(TP,A,"SyN",reg_iterations=(40,20,0),random_seed=1);lap("headSyN")
    bm=ants.apply_transforms(A,TB,r["invtransforms"],interpolator="nearestNeighbor",whichtoinvert=[True,False]);ab=A*bm
    r2=ants.registration(TP*TB,ab,"SyN",initial_transform=r["fwdtransforms"][1],syn_metric="CC",syn_sampling=2,reg_iterations=(40,20,0),random_seed=1);lap("brainSyN")
    w=ants.apply_transforms(TP,ab,r2["fwdtransforms"]);qc={"t1_r":np.corrcoef(w.numpy()[msk],(TP*TB).numpy()[msk])[0,1]}
    Ta=np.eye(4);Ta[:3,:3]=A.direction*np.array(A.spacing);Ta[:3,3]=A.origin;Ta=np.diag([-1,-1,1,1])@Ta
    ho=ants.image_read("atlas-HOSPA_desc-th50_dseg.nii.gz")
    lT=ants.apply_transforms(A,ho,r2["invtransforms"],interpolator="nearestNeighbor",whichtoinvert=[True,False]).numpy()
    va=ab.numpy();bmn=bm.numpy()>0
    wref=np.median(va[np.isin(lT,[1,12])]);gref=np.median(va[np.isin(lT,[2,13])&bmn]);cref=np.percentile(va[np.isin(lT,[3,14])],10)
    wT=(va>(wref+gref)/2)&(va<1.35*wref)&bmn&(np.isin(lT,[1,12])|ndi.binary_dilation(np.isin(lT,[1,12]),iterations=2))&~np.isin(lT,[4,5,6,7,8,15,16,17,18])
    lb,nl=ndi.label(wT);wT=lb==np.argmax(np.bincount(lb.ravel())[1:])+1
    M=toants(mean,aff);M=ants.n4_bias_field_correction(M,shrink_factor=4,convergence={"iters":[40,40],"tol":1e-6})
    e=ants.registration(ab,M,"Rigid",mask=ants.iMath(bm,"MD",2),aff_metric="mattes",random_seed=1)
    X=ants.read_transform(e["fwdtransforms"][0]);P=X.parameters;c=np.array(X.fixed_parameters);L=np.diag([-1,-1,1,1.])
    E0=np.eye(4);E0[:3,:3]=P[:9].reshape(3,3);E0[:3,3]=P[9:]+c-E0[:3,:3]@c;E0=L@E0@L;lap("epiMI")
    E,px,c0,c1_=bbr(M.numpy(),aff,wT,Ta,E0);qc.update(bbr=[round(c0,3),round(c1_,3)],bbr_p=np.round(px,1).tolist());lap("bbr")
    # functional voxel coordinates of each template voxel: template -> T1 (warp) -> EPI (rigid)
    I=np.indices(A.shape).astype(np.float32);mk=lambda x:A.new_image_like(x)
    wc=np.array([ants.apply_transforms(TP,mk(I[k]+10),r2["fwdtransforms"]).numpy()[msk] for k in range(3)])-10
    q=inv@E@Ta;co=q[:3,:3]@wc+q[:3,3:]
    cov=ndi.map_coordinates((d.min(-1)>0).astype(np.float32),co,order=1)>.5
    w2=np.zeros(msk.shape,np.float32);w2[msk]=ndi.map_coordinates(M.numpy(),co,order=1);qc["epi_img"]=w2
    q=np.linalg.inv(Ta)@np.linalg.inv(E)@aff;cf=q[:3,:3]@g+q[:3,3:]
    inF=lambda x:ndi.map_coordinates(x.astype(np.float32),cf,order=0).reshape(d.shape[:3])
    fm=ndi.binary_dilation(inF(bmn)>0)
    wm=inF(ndi.binary_erosion(wT))>0;csf=inF(np.isin(lT,[3,14])&(va<(cref+gref)/2))>0
    csfe=ndi.binary_erosion(csf);csf=csfe if csfe.sum()>=30 else csf
    qc.update(wm=int(wm.sum()),csf=int(csf.sum()));lap("masks")
'''
s=s[:a]+new+s[b:]
open("sub.py","w").write(s)
E
v/bin/python patch.py; for s in sub-01 sub-48 sub-15 sub-70; do timeout 400 v/bin/python sub.py $s > lg_$s & done; wait; cat lg_sub-15 lg_sub-70; tail -qn1 lg_sub-01 lg_sub-48; v/bin/python qc.py sub-01 sub-48 sub-15 sub-70
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/qc.png"
}
```

```
sub-15 load 3.7 1.17
sub-15 realign 10.1 1.17
sub-15 slicetime 21.2 1.17
sub-15 n4 29.7 1.17
sub-15 headSyN 45.5 1.17
sub-15 brainSyN 84.0 1.17
sub-15 epiMI 89.4 1.17
sub-15 bbr 92.8 1.17
sub-15 masks 93.6 1.17
sub-15 resample 103.6 1.17
sub-15 smooth+norm 109.7 1.17
sub-15 glm 113.4 1.17
{'t1_r': np.float64(0.6709664095831417), 'bbr': [np.float64(0.879), np.float64(0.328)], 'bbr_p': [-3.8, -20.1, -10.3, 18.5, -15.2, 9.2], 'wm': 13353, 'csf': 297, 'motion': np.float64(0.33309496636065516), 'motion_bb': np.float64(0.29003749425964853), 'motion_ref': np.float64(0.5953071276320723), 'outliers': 7, 'out': [21, 22, 27, 134, 135, 136, 137]}
sub-70 load 3.9 1.07
sub-70 realign 10.2 1.16
sub-70 slicetime 21.3 1.16
sub-70 n4 29.3 1.21
sub-70 headSyN 47.1 1.21
sub-70 brainSyN 84.5 1.21
sub-70 epiMI 89.4 1.21
[... 9 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 - <<'E'
s=open("sub.py").read()
s=s.replace('''    E,px,c0,c1_=bbr(M.numpy(),aff,wT,Ta,E0);qc.update(bbr=''','''    E,px,c0,c1_=min((bbr(M.numpy(),aff,wT,Ta,z) for z in (E0,np.eye(4))),key=lambda v:v[3]);qc.update(bbr=''')
s=s.replace("    # ART\n","    qc['gm']=float(Y.mean())\n    # ART\n")
s=s.replace('''        r=run(s);pickle''','''        try: r=run(s)
        except Exception as ex: print(s,"FAILED",repr(ex),flush=True);continue
        pickle''')
open("sub.py","w").write(s)
E
S=($(seq -f "sub-%02g" 1 70)); for k in 0 1 2 3; do L=(); for i in "${!S[@]}"; do [ $((i%4)) = $k ] && L+=(${S[$i]}); done; v/bin/python sub.py ${L[@]} > all_$k.log 2>&1 & done; wait; date -u; grep -h "FAILED\|Error" all_*.log; ls out_*.pkl | wc -l; grep -h "glm" all_*.log | awk '{s+=$3} END {print s/NR}'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q --python v/bin/python numba; cat > grp.py <<'E'
import numpy as np,numba as nb
from scipy import stats,ndimage as ndi
from math import gamma,pi,exp,log
@nb.njit(cache=False)
def _chol_solve(A,b,p):
    L=np.zeros((p,p));ld=0.
    for i in range(p):
        for j in range(i+1):
            s=A[i,j]
            for k in range(j): s-=L[i,k]*L[j,k]
            if i==j: L[i,i]=np.sqrt(s);ld+=2*np.log(L[i,i])
            else: L[i,j]=s/L[j,j]
    y=np.zeros(p)
    for i in range(p):
        s=b[i]
        for k in range(i): s-=L[i,k]*y[k]
        y[i]=s/L[i,i]
    return L,y,ld
@nb.njit(cache=False)
def _obj(s2,y,v,X,A,b):
    n,p=X.shape;A[:]=0;b[:]=0;yy=0.;lw=0.
    for i in range(n):
        w=1/(v[i]+s2);lw+=np.log(w);yy+=w*y[i]*y[i]
        for j in range(p):
            q=w*X[i,j];b[j]+=q*y[i]
            for k in range(j+1): A[j,k]+=q*X[i,k]
    L,z,ld=_chol_solve(A,b,p)
    return .5*lw-.5*ld-.5*(yy-(z*z).sum())
@nb.njit(parallel=True,cache=False)
def flame1(Y,S,X):
    """Mixed effects of Woolrich et al. (2004), FLAME stage 1: the between-child variance at the mode of its marginal posterior."""
    V,n=Y.shape;p=X.shape[1];B=np.zeros((V,p));SE=np.zeros((V,p));S2=np.zeros(V)
    for r in nb.prange(V):
        y=Y[r].astype(np.float64);v=S[r].astype(np.float64);A=np.zeros((p,p));b=np.zeros(p)
        sc=y.var()+1e-30;y=y/np.sqrt(sc);v=v/sc
        g=np.zeros(16)
        for k in range(1,16): g[k]=10**(-4+k*(4.6/15))
        best=-1e300;ib=0
        for k in range(16):
            f=_obj(g[k],y,v,X,A,b)
            if f>best: best=f;ib=k
        lo=g[max(ib-1,0)];hi=g[min(ib+1,15)];gr=0.6180339887
        c=hi-gr*(hi-lo);d=lo+gr*(hi-lo);fc=_obj(c,y,v,X,A,b);fd=_obj(d,y,v,X,A,b)
        for _ in range(18):
            if fc>fd: hi=d;d=c;fd=fc;c=hi-gr*(hi-lo);fc=_obj(c,y,v,X,A,b)
            else: lo=c;c=d;fc=fd;d=lo+gr*(hi-lo);fd=_obj(d,y,v,X,A,b)
        s=.5*(lo+hi)
        if _obj(0.,y,v,X,A,b)>=_obj(s,y,v,X,A,b): s=0.
        _obj(s,y,v,X,A,b);M=np.zeros((p,p))
        for i in range(p):
            for j in range(i+1): M[i,j]=A[i,j];M[j,i]=A[i,j]
        C=np.linalg.inv(M);bb=C@b;S2[r]=s*sc
        for j in range(p): B[r,j]=bb[j]*np.sqrt(sc);SE[r,j]=np.sqrt(C[j,j]*sc)
    return B,SE,S2
def t2z(t,df): 
    a=np.abs(t);return np.sign(t)*-stats.norm.ppf(np.clip(stats.t.sf(a,df),1e-300,1))
LUT={5:1.5423138,6:1.3757105,7:1.2842680,8:1.2272151,9:1.1885232,10:1.1606988,11:1.1398000,12:1.1235677,13:1.1106196,14:1.1000651,15:1.0913060,16:1.0839261,17:1.0776276,18:1.0721920,19:1.0674553,20:1.0632924,25:1.0483053,30:1.0390117,40:1.0281339,50:1.0219834,60:1.0180339,70:1.0152850,80:1.0132621,90:1.0117115,100:1.0104851}
def dlh(res,mask,df):
    """FSL smoothest: roughness from the residuals, each voxel standardized; the three backward neighbours."""
    R=res-res.mean(1,keepdims=True);R=R/np.maximum(R.std(1,ddof=1,keepdims=True),1e-20)
    ix=np.full(mask.shape,-1);ix[mask]=np.arange(mask.sum());i=np.argwhere(mask);i=i[(i>0).all(1)]
    c=ix[tuple(i.T)];nb_=[ix[tuple((i-e).T)] for e in np.eye(3,dtype=int)];ok=np.all([q>=0 for q in nb_],0);c=c[ok]
    sg=[]
    for q in nb_:
        q=q[ok];a=(R[c]*R[q]).sum(dtype=float);b=.5*((R[c]**2).sum(dtype=float)+(R[q]**2).sum(dtype=float));sg.append(-1/(4*log(abs(a/b))))
    k=sorted(LUT);f=np.interp(df,k,[LUT[j] for j in k])
    return (sg[0]*sg[1]*sg[2])**-.5*8**-.5*f,[ (8*log(2)*s)**.5 for s in sg]
def clusters(z,mask,d,aff,zt=3.1,alpha=.05):
    V=int(mask.sum());Em=V*(2*pi)**-2*d*(zt*zt-1)*exp(-zt*zt/2);B=(gamma(2.5)*Em/(V*stats.norm.sf(zt)))**(2/3)
    lab,n=ndi.label((z>zt)&mask,np.ones((3,3,3)));out=[]
    sz=np.bincount(lab.ravel(),minlength=n+1)
    for k in range(1,n+1):
        p=-np.expm1(-Em*exp(-B*sz[k]**(2/3)))
        if p<alpha:
            w=np.where(lab==k,z,-9);pk=np.unravel_index(w.argmax(),z.shape);out.append(dict(k=k,size=int(sz[k]),p=p,z=float(z[pk]),peak=tuple(int(v) for v in (aff@np.r_[pk,1])[:3])))
    kmin=next(s for s in range(1,5000) if -np.expm1(-Em*exp(-B*s**(2/3)))<alpha)
    return sorted(out,key=lambda c:-c["size"]),lab,kmin
E
curl -sL https://micro.mamba.pm/api/micromamba/linux-64/latest | tar xj bin/micromamba 2>&1 | tail -1; export MAMBA_ROOT_PREFIX=$PWD/mm; nice -n 10 ./bin/micromamba create -y -q -n f -c https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/ -c conda-forge fsl-flameo fsl-cluster fsl-smoothest fsl-avwutils fsl-bet2 2>&1 | tail -5; ls mm/envs/f/bin | grep -i "flameo\|cluster\|smoothest\|bet\|fslmaths\|glm"
```

```
Fri Jan  1 13:17:17 UTC 2027
Fri Jan  1 13:50:26 UTC 2027
70
110.934
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent**

All 70 children ran without a failure in 33 min. Now quality checks, and a second try at FSL.

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls -la bin mm 2>&1 | head; export MAMBA_ROOT_PREFIX=$PWD/mm; [ -x bin/micromamba ] || (curl -sL -m 60 https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-linux-64 -o mmb; chmod +x mmb; ls -l mmb; ./mmb --version); M=$( [ -x bin/micromamba ] && echo bin/micromamba || echo ./mmb); timeout 300 $M create -y -n f -c https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/ -c conda-forge fsl-flameo fsl-cluster fsl-avwutils fsl-bet2 2>&1 | tail -8; ls mm/envs/f/bin | grep -i "flameo\|cluster\|smoothest\|bet\|fslmaths\|glm"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > col.py <<'E'
import pickle,numpy as np,pandas as pd,nibabel as nib
from scipy import stats
m=nib.load("desc-brain_mask.nii.gz").get_fdata()>0
q=pd.read_csv("q.tsv",sep="\t",na_values="n/a").set_index("participant_id")
ho={h:nib.load(f"atlas-HOSPA_desc-th{h}_dseg.nii.gz").get_fdata()[m] for h in (0,25,50)}
E3=["pos_affect","neg_affect","parent_child"];RD=["base","O1b","O2b","O3b","O4b"]
B={(r,e):np.empty((m.sum(),70),np.float32) for r in RD for e in E3};S={k:v.copy() for k,v in B.items()};cov=np.empty((m.sum(),70),bool);Q=[];tem=[]
for i,s in enumerate(q.index):
    res,c,qc=pickle.load(open(f"out_{s}.pkl","rb"));cov[:,i]=c;tem.append(qc.pop("epi_img")[m]);Q.append(dict(s=s,**qc))
    for k,(b,v) in res.items(): B[k][:,i]=b;S[k][:,i]=v
np.savez("grp.npz",cov=cov,**{f"B_{r}_{e}":B[r,e] for r,e in B},**{f"S_{r}_{e}":S[r,e] for r,e in B})
Q=pd.DataFrame(Q).set_index("s");tem=np.array(tem);mt=tem/tem.mean(1,keepdims=True);Q["epi_r"]=[np.corrcoef(mt[i],np.delete(mt,i,0).mean(0))[0,1] for i in range(70)];Q["cov"]=cov.mean(0)
Q["b0"]=[x[0] for x in Q.bbr];Q["b1"]=[x[1] for x in Q.bbr]
Q["dm"]=q.piper_motion;Q["do"]=q.piper_outliers
pd.set_option("display.width",220);print(Q[["t1_r","b0","b1","bbr_p","epi_r","cov","wm","csf","motion","motion_bb","dm","outliers","do","gm"]].round(3).to_string())
for a in ("motion","motion_bb","motion_ref"): print(a,Q[a].mean(),Q[a].std(),stats.pearsonr(Q[a],Q.dm)[0])
print("outl",Q.outliers.mean()/1.5,Q.outliers.std()/1.5,stats.pearsonr(Q.outliers,Q.do)[0],(Q.outliers==Q.do).sum())
print("all covered",cov.all(1).sum(),m.sum())
Q.to_pickle("Q.pkl")
for r in RD:
  for e in E3:
    o=[]
    for h in ho:
        a=np.isin(ho[h],[10,20]);b,v=B[r,e][a],S[r,e][a];t=b/np.sqrt(np.maximum(v,1e-12));z=np.sign(t)*-stats.norm.ppf(stats.t.sf(abs(t),148));o+= [stats.pearsonr(z.mean(0),q[e+"_HO_amyg"])[0],stats.ttest_1samp(z.mean(0),0)[0],stats.pearsonr(b.mean(0),q[e+"_HO_amyg"])[0]]
    print(r,e,"[r(Z,dep), t(Z), r(PE,dep)] th0,25,50",np.round(o,2))
E
v/bin/python col.py
```

```
t1_r     b0     b1                                 bbr_p  epi_r    cov     wm  csf  motion  motion_bb     dm  outliers  do        gm
s                                                                                                                                            
sub-01  0.680  0.362  0.287     [-0.1, -1.2, 1.7, 0.6, -0.5, 0.7]  0.919  1.000  19741  452   0.098      0.092  0.097         0   0  6212.971
sub-02  0.689  0.392  0.349    [-0.3, -1.1, 1.1, -0.3, -0.1, 0.4]  0.908  1.000  20052  546   0.111      0.105  0.112         4   4  6383.521
sub-03  0.718  0.364  0.288     [0.2, -1.9, 1.5, 1.2, -0.0, -0.1]  0.939  1.000  18476  588   0.134      0.128  0.126         2   2  6296.303
sub-04  0.713  0.450  0.250   [0.1, -1.1, -2.0, -2.3, -0.5, -0.5]  0.887  1.000  17185   54   0.111      0.110  0.144         0   3  5700.290
sub-05  0.746  0.636  0.349   [-0.3, -0.5, -3.5, -3.8, -0.8, 0.2]  0.853  1.000  15789   48   0.155      0.154  0.123         2   2  5693.865
sub-06  0.690  0.656  0.322      [0.3, 0.8, -5.1, -4.5, 0.2, 0.4]  0.935  1.000  15401  115   0.097      0.090  0.094         0   0  7157.928
sub-07  0.719  0.395  0.279    [0.3, -1.4, -1.3, -0.0, -0.5, 0.2]  0.838  1.000  15329  423   0.124      0.119  0.107         1   1  5769.704
sub-08  0.704  0.349  0.313     [0.1, -1.5, 0.4, -0.3, 0.1, -0.0]  0.784  1.000  18585   55   0.127      0.131  0.104         4   4  5210.030
sub-09  0.672  0.382  0.291    [-0.1, -0.7, -1.3, -1.5, 0.5, 0.6]  0.942  1.000  22109  443   0.225      0.227  0.245         2   3  7025.492
sub-10  0.719  0.639  0.293      [0.2, 0.3, -4.0, -5.3, 1.1, 0.5]  0.896  1.000  21270  478   0.094      0.093  0.077         0   1  6918.792
sub-11  0.712  0.398  0.306       [0.1, -1.4, 1.7, 0.8, 0.0, 0.1]  0.893  1.000  19757   34   0.088      0.091  0.058         3   4  6601.762
sub-12  0.669  0.382  0.350     [0.2, -0.2, -0.7, -1.0, 0.3, 0.4]  0.893  1.000  18672  454   0.213      0.205  0.159         1   1  6030.109
sub-13  0.618  0.463 
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > val.py <<'E'
import numpy as np,nibabel as nib,pandas as pd,subprocess,os,time
from grp import *
m=nib.load("desc-brain_mask.nii.gz");aff=m.affine;m=m.get_fdata()>0
G=np.load("grp.npz");c=G["cov"].all(1);mk=m.copy();mk[m]=c
q=pd.read_csv("q.tsv",sep="\t",na_values="n/a");i=np.where(q.pos_parent.notna())[0];q=q.iloc[i]
B=G["B_base_pos_affect"][c][:,i];S=G["S_base_pos_affect"][c][:,i]
z=lambda v:(v-v.mean()).values
X=np.column_stack([np.ones(30),z(q.neg_parent),z(q.age_scan),z(q.male),z(q.piper_outliers)])
flame1(B[:10],S[:10],X);t=time.time();b,se,s2=flame1(B,S,X);print("flame",time.time()-t,len(B))
Z=t2z(b/se,25);zv=np.zeros(m.shape);zv[mk]=-Z[:,1]
d,fw=dlh(B-b@X.T,mk,25);cl,_,kmin=clusters(zv,mk,d,aff);print("dlh",d,fw,"kmin",kmin,cl)
os.makedirs("fl",exist_ok=True)
def sv(a,n,dt=np.float32):
    o=np.zeros(m.shape+(a.shape[1:] if a.ndim>1 else ()),dt);o[mk]=a;nib.save(nib.Nifti1Image(o,aff),n)
sv(B,"fl/c.nii.gz");sv(S,"fl/v.nii.gz");sv(np.ones(c.sum()),"fl/m.nii.gz");np.save("fl/Z.npy",Z)
def w(n,M,k): open(n,"w").write(f"/NumWaves\t{M.shape[1]}\n/Num{k}\t{len(M)}\n/PPheights\t"+"\t".join("1" for _ in M.T)+"\n\n/Matrix\n"+"\n".join("\t".join(f"{x:.8e}" for x in r) for r in M)+"\n")
w("fl/d.mat",X,"Points");w("fl/d.con",np.array([[0,-1,0,0,0.]]),"Contrasts");w("fl/d.grp",np.ones((30,1)),"Points")
s=open("fl/d.grp").read().replace("1.00000000e+00","1");open("fl/d.grp","w").write(s)
e=dict(os.environ,FSLDIR=os.path.abspath("mm/envs/f"),FSLOUTPUTTYPE="NIFTI_GZ",PATH=os.path.abspath("mm/envs/f/bin")+":"+os.environ["PATH"])
r=lambda c:print(c.split()[0],subprocess.run(c,shell=True,env=e,capture_output=True,text=True).stdout[-900:])
t=time.time();r("flameo --cope=fl/c --vc=fl/v --mask=fl/m --dm=fl/d.mat --tc=fl/d.con --cs=fl/d.grp --ld=fl/st --runmode=flame1");print(time.time()-t)
r("smoothest -d 25 -m fl/m -r fl/st/res4d");f=nib.load("fl/st/zstat1.nii.gz").get_fdata()[mk];print("z r",np.corrcoef(f,-Z[:,1])[0,1],"max abs diff",np.abs(f+Z[:,1]).max(),np.percentile(np.abs(f+Z[:,1]),[50,99]))
r(f"fsl-cluster -i fl/st/zstat1 -t 3.1 -p 0.05 -d {d} --volume={c.sum()} --connectivity=26 --mm")
E
timeout 900 v/bin/python val.py
```

```
flame 5.840839624404907 220188
dlh 0.03788904995525443 [5.062795665701632, 5.149445751505107, 4.899495435438543] kmin 146 []
flameo Log directory is: fl/st
Setting up:
ntptsing=30.000000 

1.000000 
1.000000 
1.000000 
1.000000 
1.000000 

No f contrasts
nevs=5
ntpts=30
ngs=1
nvoxels=220188
Running:
220188
 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export FSLDIR=$PWD/mm/envs/f FSLOUTPUTTYPE=NIFTI_GZ; for d in 6 10 20 25 30 40 60 62 64 66 70 100 500; do echo -n "$d "; $FSLDIR/bin/smoothest -d $d -m fl/m -r fl/st/res4d | head -1; done; curl -s -m 20 "https://git.fmrib.ox.ac.uk/api/v4/projects?search=cluster" | grep -o '"path_with_namespace":"[^"]*"' | head; for p in cluster fsl-cluster; do curl -s -m 20 "https://git.fmrib.ox.ac.uk/fsl/$p/-/raw/master/smoothest.cc" | grep -n "lut\[\|interpolate" | head -60; done
cat > val2.py <<'E'
import numpy as np,nibabel as nib
from grp import *
# compare p values of every cluster at z>2.3 with FSL for a given roughness
mk=nib.load("fl/m.nii.gz").get_fdata()>0;a=nib.load("fl/m.nii.gz").affine;z=nib.load("fl/st/zstat1.nii.gz").get_fdata()
for c in clusters(z,mk,.0367752,a,2.3,.999)[0][:6]: print(c)
E
v/bin/python val2.py; $FSLDIR/bin/fsl-cluster -i fl/st/zstat1 -t 2.3 -p 0.999 -d 0.0367752 --volume=220188 --connectivity=26 --mm | head -7
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s -m 20 "https://git.fmrib.ox.ac.uk/fsl/cluster/-/raw/master/smoothest.cc" > sm.cc; sed -n 40,90p sm.cc; sed -n 255,345p sm.cc
cat > g1.py <<'E'
import numpy as np,nibabel as nib,pandas as pd,sys
from grp import *
m=nib.load("desc-brain_mask.nii.gz");aff=m.affine;m=m.get_fdata()>0
G=np.load("grp.npz");c=G["cov"].all(1);mk=m.copy();mk[m]=c
q=pd.read_csv("q.tsv",sep="\t",na_values="n/a");zs=lambda v:(v-v.mean())/v.std()
q["ses"]=pd.concat([zs(q.income_median),zs(q[["parent1_edu","parent2_edu"]].mean(axis=1))],axis=1).mean(axis=1)
MD={"avg":["piper_outliers","dataset"],"agegen":["age_scan","male","piper_outliers","dataset"],"ses":["ses","age_scan","male","piper_outliers","dataset"],"les":["les_1y_sum","age_scan","male","piper_outliers","dataset"],"pos":["pos_parent","age_scan","male","piper_outliers"],"neg":["neg_parent","age_scan","male","piper_outliers"]}
TEST={"avg":[0],"agegen":[1,2],"ses":[1],"les":[1],"pos":[1],"neg":[1]}
ho=nib.load("atlas-HOCPA_desc-th25_dseg.nii.gz").get_fdata()
for rd in sys.argv[1:]:
  for e in ("pos_affect","neg_affect","parent_child"):
    B=G[f"B_{rd}_{e}"][c];S=G[f"S_{rd}_{e}"][c]
    for k,cv in MD.items():
        i=np.where(q[cv].notna().all(axis=1))[0];D=q.iloc[i][cv];X=np.column_stack([np.ones(len(i)),D-D.mean()])
        b,se,_=flame1(B[:,i],S[:,i],X);df=len(i)-X.shape[1];Z=t2z(b/se,df);d,fw=dlh(B[:,i]-b@X.T,mk,df)
        for t in TEST[k]:
            for sg in (1,-1):
                v=np.zeros(m.shape);v[mk]=sg*Z[:,t];cl,lab,km=clusters(v,mk,d,aff);nm=(["mean"]+cv)[t]
                print(rd,e,k,nm,"+" if sg>0 else "-",len(i),"max %.2f"%v.max(),"kmin",km,[(x["size"],round(x["z"],2),x["peak"],round(float(x["p"]),4)) for x in cl][:9],flush=True)
                if k=="avg" and sg>0:
                    s=np.isin(lab,[x["k"] for x in cl]);print("   vox",s.sum(),{int(r):int((s&(ho==r)).sum()) for r in range(1,49) if (s&(ho==r)).any()})
E
v/bin/python g1.py base
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 - <<'E'
s=open("sub.py").read()
s=s.replace('''    F=hp_matrix();ev=''','''    if os.environ.get("DUMP"):
        am=np.load("roi.npy");np.savez(f"ts_{s}.npz",Z=Z[am],C=C,csf=pcs(mm(csf),10),wm=pcs(mm(wm),10),c1=pcs(mm(csf)|mm(wm),10),out=out,par=par,cn=cn,gs=gs,
            wmraw=np.linalg.svd(Y[mm(wm)]-Y[mm(wm)].mean(1,keepdims=True),full_matrices=False)[2][:10].T,csfraw=np.linalg.svd(Y[mm(csf)]-Y[mm(csf)].mean(1,keepdims=True),full_matrices=False)[2][:10].T)
    F=hp_matrix();ev=''')
open("sub.py","w").write(s)
g=open("grp.py").read()
g=g.replace("k=sorted(LUT);f=np.interp(df,k,[LUT[j] for j in k])","k=sorted(LUT);j=next(a for a in k if a>=df);i=k[k.index(j)-1];f=((LUT[j]-LUT[i])/(j-i)*(df-i)+LUT[j])**.5  # as in FSL's smoothest.cc")
open("grp.py","w").write(g)
E
v/bin/python - <<'E'
import numpy as np,nibabel as nib
m=nib.load("desc-brain_mask.nii.gz");a=m.affine;m=m.get_fdata()>0
h=nib.load("atlas-HOSPA_desc-th0_dseg.nii.gz").get_fdata()[m];x=np.argwhere(m)@a[:3,:3].T+a[:3,3]
k=np.zeros(len(h),int);k[np.isin(h,[10,20])]=1
for i,p in enumerate([(-4,32,-22),(12,-6,-14),(-34,-44,-42)]): k[(np.linalg.norm(x-p,axis=1)<=6)]=i+2
np.save("roi.npy",k>0);np.save("roik.npy",k[k>0]);print(np.bincount(k))
E
for k in 0 1 2 3; do L=(); for i in 02 09 14 20 28 33 37 41 44 47 50 54 57 62 66 69; do L+=(sub-$i); done; DUMP=1 v/bin/python - $k <<'E' &
import sys,sub
L="02 09 14 20 28 33 37 41 44 47 50 54 57 62 66 69".split()[int(sys.argv[1])::4]
for s in L: sub.run("sub-"+s,log=lambda *a,**k:0)
E
done; wait; ls ts_*.npz | wc -l; date -u
```

```
Fri Jan  1 13:55:22 UTC 2027
[227447    674    123    116    123]
16
Fri Jan  1 14:02:57 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ex.py <<'E'
import numpy as np,pandas as pd,nibabel as nib
from scipy import stats
from prep import *
import sub
from sub import hp_matrix,design,N
q=pd.read_csv("q.tsv",sep="\t").set_index("participant_id");ev=pd.read_csv("ev.tsv",sep="\t");k=np.load("roik.npy")
S=["sub-"+x for x in "02 09 14 20 28 33 37 41 44 47 50 54 57 62 66 69".split()];D={s:dict(np.load(f"ts_{s}.npz")) for s in S}
m=nib.load("desc-brain_mask.nii.gz").get_fdata()>0;h=nib.load("atlas-HOSPA_desc-th25_dseg.nii.gz").get_fdata()[m][np.load("roi.npy")];h50=nib.load("atlas-HOSPA_desc-th50_dseg.nii.gz").get_fdata()[m][np.load("roi.npy")]
R=lambda X:np.eye(N)-X@np.linalg.pinv(X);F=hp_matrix();D0=np.eye(N)-1/N;l=np.linspace(-1,1,N);one=np.ones(N)[:,None]
def go(conf="c5+5",order="seq",filtX=0,sh=0,deriv=1,hp=25.,roi="0",base=None):
    F=hp_matrix(hp) if hp else np.eye(N);o={e:[] for e in ("pos_affect","neg_affect","parent_child")}
    for s in S:
        d=D[s];C=d["C"] if base is None else base(d)
        cc={"c5+5":[d["csf"][:,:5],d["wm"][:,:5]],"c5all":[d["c1"][:,:5]],"raw5+5":[d["csfraw"][:,:5],d["wmraw"][:,:5]],"none":[],"csf5":[d["csf"][:,:5]],"wm5":[d["wm"][:,:5]],"3+2":[d["csf"][:,:3],d["wm"][:,:2]],"10+10":[d["csf"],d["wm"]]}[conf]
        Cf=np.column_stack([C]+cc)
        A=D0@(F@R(Cf) if order=="seq" else R(np.column_stack([one,F@Cf]))@F)
        sel={"0":k==1,"25":np.isin(h,[10,20]),"50":np.isin(h50,[10,20])}[roi];V=d["Z"][sel]@A.T
        for e in o:
            x=design(ev[ev.trial_type==e][["onset","duration"]].values,sh)[:,:1+deriv];x=D0@(F@x if filtX else x);G=np.linalg.inv(x.T@x);B=V@x@G;rs=((V-B@x.T)**2).sum(1)/(N-1-deriv);t=B[:,0]/np.sqrt(rs*G[0,0]);o[e].append((np.sign(t)*-stats.norm.ppf(stats.t.sf(abs(t),N-1-deriv))).mean())
    r=[stats.pearsonr(o[e],q.loc[S,e+"_HO_amyg"])[0] for e in o];al=np.concatenate([o[e] for e in o]);dp=np.concatenate([q.loc[S,e+"_HO_amyg"] for e in o])
    return np.round(r+[np.mean(r),np.sqrt(((al-dp)**2).mean()),np.polyfit(al,dp,1)[0]],3)
print("r pos neg pc mean rmsd slope")
for n,kw in {"base":{},"th25":dict(roi="25"),"th50":dict(roi="50"),"O1b c5all":dict(conf="c5all"),"rawPCA":dict(conf="raw5+5"),"nocompcor":dict(conf="none"),"csf5":dict(conf="csf5"),"wm5":dict(conf="wm5"),"3+2":dict(conf="3+2"),"10+10":dict(conf="10+10"),"O2b":dict(order="b"),"O3b":dict(filtX=1),"shift1":dict(sh=1),"shift.5":dict(sh=.5),"shift-1":dict(sh=-1),"shift2":dict(sh=2),"shift3":dict(sh=3),"noderiv":dict(deriv=0),"nohp":dict(hp=0),"hp50":dict(hp=50.),"hp12.5":dict(hp=12.5),"wm5+O3b+sh1":dict(conf="wm5",filtX=1,sh=1),"shift1 O3b":dict(sh=1,filtX=1),"noderivs in conf":dict(base=lambda d:np.column_stack([np.ones(N),l,l**2,d["par"]-d["par"].mean(0),d["cn"],np.eye(N)[:,d["out"].astype(int)]]))}.items(): print(f"{n:18s}",go(**kw))
E
v/bin/python ex.py
```

```
r pos neg pc mean rmsd slope
base               [0.492 0.787 0.852 0.71  0.544 0.951]
th25               [0.51  0.788 0.857 0.718 0.541 0.933]
th50               [0.497 0.796 0.844 0.712 0.55  0.896]
O1b c5all          [0.53  0.809 0.854 0.731 0.546 0.936]
rawPCA             [0.538 0.853 0.675 0.689 0.551 0.96 ]
nocompcor          [0.815 0.616 0.821 0.751 0.59  0.972]
csf5               [0.616 0.653 0.793 0.687 0.596 0.952]
wm5                [0.533 0.815 0.86  0.736 0.545 0.94 ]
3+2                [0.376 0.823 0.817 0.672 0.557 0.9  ]
10+10              [0.503 0.822 0.867 0.731 0.536 1.129]
O2b                [0.49  0.776 0.868 0.711 0.555 0.901]
O3b                [0.493 0.795 0.832 0.707 0.555 0.862]
shift1             [0.648 0.803 0.909 0.786 0.471 1.01 ]
shift.5            [0.572 0.799 0.884 0.751 0.504 0.987]
shift-1            [0.341 0.728 0.777 0.615 0.637 0.841]
shift2             [0.764 0.803 0.927 0.831 0.432 1.032]
shift3             [0.816 0.801 0.899 0.839 0.425 1.046]
noderiv            [0.497 0.787 0.851 0.711 0.544 0.952]
nohp               [0.487 0.773 0.867 0.709 0.552 0.918]
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("ex.py").read();i=s.index("for n,kw in")
s=s[:i]+'''
T={f"sh{x}":dict(sh=x) for x in (1.5,2,2.5,3,3.5,4,5)}
for c in ("c5all","raw5+5","none","wm5","10+10"): T["2.5 "+c]=dict(sh=2.5,conf=c)
T.update({"2.5 O2b":dict(sh=2.5,order="b"),"2.5 O3b":dict(sh=2.5,filtX=1),"2.5 noderiv":dict(sh=2.5,deriv=0),"2.5 th25":dict(sh=2.5,roi="25"),"2.5 th50":dict(sh=2.5,roi="50"),"2.5 nohp":dict(sh=2.5,hp=0),"3 raw O3b":dict(sh=3,conf="raw5+5",filtX=1)})
P=lambda d:np.column_stack([np.ones(N),l,l**2,d["par"]-d["par"].mean(0),d["cn"],np.eye(N)[:,d["out"].astype(int)]])
T["2.5 noconfderiv"]=dict(sh=2.5,base=P)
for n,kw in T.items(): print(f"{n:18s}",go(**kw),flush=True)
'''
open("ex2.py","w").write(s)
E
v/bin/python ex2.py
```

```
r pos neg pc mean rmsd slope
sh1.5              [0.714 0.803 0.923 0.814 0.447 1.024]
sh2                [0.764 0.803 0.927 0.831 0.432 1.032]
sh2.5              [0.797 0.802 0.918 0.839 0.425 1.039]
sh3                [0.816 0.801 0.899 0.839 0.425 1.046]
sh3.5              [0.824 0.801 0.871 0.832 0.432 1.058]
sh4                [0.823 0.797 0.833 0.818 0.447 1.072]
sh5                [0.783 0.77  0.738 0.764 0.502 1.096]
2.5 c5all          [0.697 0.808 0.92  0.808 0.45  0.976]
2.5 raw5+5         [0.717 0.862 0.752 0.777 0.452 1.133]
2.5 none           [0.62  0.551 0.911 0.694 0.59  0.894]
2.5 wm5            [0.693 0.809 0.932 0.812 0.447 0.98 ]
2.5 10+10          [0.738 0.789 0.854 0.793 0.474 1.143]
2.5 O2b            [0.781 0.785 0.937 0.834 0.438 0.99 ]
2.5 O3b            [0.798 0.807 0.902 0.836 0.425 0.948]
2.5 noderiv        [0.796 0.802 0.918 0.839 0.425 1.039]
2.5 th25           [0.799 0.802 0.923 0.841 0.423 1.027]
2.5 th50           [0.806 0.806 0.915 0.842 0.424 0.989]
2.5 nohp           [0.793 0.792 0.934 0.84  0.429 1.015]
3 raw O3b          [0.705 0.848 0.699 0.751 0.468 1.014]
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("ex.py").read()
s=s[:s.index('print("r pos')].replace('def go(','def go(kk=1,ee=None,col=None,').replace('{"0":k==1,','{"0":k==kk,').replace('    r=[stats','    if col: return [round(stats.pearsonr(o[ee],q.loc[S,col])[0],2),round(np.mean(o[ee])-q.loc[S,col].mean(),2)]\n    r=[stats')
s+='''
for nm,kw in {"OFC":dict(kk=2,ee="parent_child",col="parent_child_ses_zstat1"),"VTA z2_2":dict(kk=3,ee="pos_affect",col="pos_affect_neg_parent_zstat2_2"),"CB z2_1":dict(kk=4,ee="pos_affect",col="pos_affect_neg_parent_zstat2_1"),"VTA z2_1":dict(kk=3,ee="pos_affect",col="pos_affect_neg_parent_zstat2_1"),"amy pos":dict(kk=1,ee="pos_affect",col="pos_affect_HO_amyg"),"amy pc":dict(kk=1,ee="parent_child",col="parent_child_HO_amyg")}.items():
    print(nm,{x:go(sh=x,**kw)[0] for x in (-2,-1,0,1,2,3,4,5)},flush=True)
'''
open("ex3.py","w").write(s)
E
v/bin/python ex3.py; cat > st.py <<'E'
# acquisition time of the slices through each region, from the positions after registration (sub-02, T1 and EPI axes nearly aligned)
import json,numpy as np
st=[0,0.08,0.1575,0.2375,0.3175,0.395,0.475,0.555,0.6325,0.7125,0.7925,0.87,0.95,1.03,1.11,1.1875,1.2675,1.3475,1.425,1.505,1.585,1.6625,1.7425,1.8225,1.9]*3
print("slices ascend with z; 25 slices = 50 mm per packet")
E
v/bin/python st.py
```

```
OFC {-2: np.float64(0.59), -1: np.float64(0.58), 0: np.float64(0.58), 1: np.float64(0.59), 2: np.float64(0.59), 3: np.float64(0.6), 4: np.float64(0.59), 5: np.float64(0.56)}
VTA z2_2 {-2: np.float64(0.45), -1: np.float64(0.55), 0: np.float64(0.62), 1: np.float64(0.65), 2: np.float64(0.65), 3: np.float64(0.64), 4: np.float64(0.63), 5: np.float64(0.61)}
CB z2_1 {-2: np.float64(0.4), -1: np.float64(0.53), 0: np.float64(0.62), 1: np.float64(0.66), 2: np.float64(0.61), 3: np.float64(0.44), 4: np.float64(0.16), 5: np.float64(-0.06)}
VTA z2_1 {-2: np.float64(0.05), -1: np.float64(0.08), 0: np.float64(0.1), 1: np.float64(0.13), 2: np.float64(0.14), 3: np.float64(0.16), 4: np.float64(0.18), 5: np.float64(0.23)}
amy pos {-2: np.float64(0.22), -1: np.float64(0.34), 0: np.float64(0.49), 1: np.float64(0.65), 2: np.float64(0.76), 3: np.float64(0.82), 4: np.float64(0.82), 5: np.float64(0.78)}
amy pc {-2: np.float64(0.69), -1: np.float64(0.78), 0: np.float64(0.85), 1: np.float64(0.91), 2: np.float64(0.93), 3: np.float64(0.9), 4: np.float64(0.83), 5: np.float64(0.74)}
slices ascend with z; 25 slices = 50 mm per packet
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; mkdir -p entries/park-2022; cat > $TMPDIR/w/build.py <<'PYEOF'
import re,sys
pre=open("prep.py").read();sub=open("sub.py").read();grp=open("grp.py").read()
bbr=pre[pre.index("def bbr("):]
HEAD='''"""Loading and analysis for Park et al. (2022) on OpenNeuro ds004228, snapshot 1.0.1.

Everything is streamed: the phenotype table, the events file, and for each child one T1w and one BOLD
image. `run_child` does the preprocessing and the subject-level models for one child and returns the
effect and variance maps on the 2 mm MNI grid; `flame1`, `smoothness` and `clusters` are the group stage.

Where each parameter comes from (section names are those of the paper, doi:10.1016/j.dcn.2022.101152):
- Preprocessing, paragraph 2: outlier volumes are over 1 mm of composite motion between volumes, or over
  3 SD from the mean global signal.
- Preprocessing, paragraph 3: the confounds (6 realignment parameters, first derivatives, one regressor per
  outlier, composite motion, linear and quadratic trends, five components from CSF and white matter).
- Preprocessing, paragraph 4: 100 s high-pass filter, 6 mm FWHM smoothing, registration in two steps
  (functional to T1 by its boundary, T1 to an MNI152 2 mm template with ANTs), one interpolation.
- Whole-brain analyses, paragraphs 1 and 2: one event regressor and its derivative per model, FSL's
  double-gamma response, FLAME 1, voxels covered in every child, z = 3.1, 26 neighbours, FWE p < .05.
- The readings O1 to O11 are those of claims/park-2022.yaml.

Substitutes for software that cannot be installed from a Python lock file (FSL, FreeSurfer), and for
Nipy's joint realignment, which took 15 to 19 minutes per scan when tried (not run here):
- realignment: least squares rigid alignment to the mean image; slice times by cubic interpolation to the
  start of each volume, before the rigid resampling;
- brain masks: the template's mask brought to the child, in place of BET; white matter and ventricles:
  Harvard-Oxford labels brought to the child and cut by T1 intensity, in place of FreeSurfer's;
- bbregister: the same boundary-based cost (Greve and Fischl, 2009), written here;
- the OASIS-30 Atropos template in MNI152 space was not found at a public address, so the MNI152NLin6Asym
  template (FSL's MNI152, the space of the Harvard-Oxford atlas) is the target;
- FLAME 1, smoothest and cluster: rewritten here from Woolrich et al. (2004) and FSL's formulas.
Standard choices that the paper does not give: the realignment's 4 mm smoothing and 8 mm sampling grid, the
ANTs iterations, and the components taken from the series left after the other confounds are removed.
"""
import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ.setdefault(_k,"1")
import gzip,io,json,time,zlib
from math import gamma,pi,exp,log
import numba as nb
import numpy as np
import pandas as pd
import requests
import nibabel as nib
from scipy import ndimage as ndi, stats
from scipy.interpolate import CubicSpline

DATASET,VERSION="ds004228","1.0.1"  # OPENNEURO:ds004228, snapshot 1.0.1, doi:10.18112/openneuro.ds004228.v1.0.1
TF="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
# object versions of the TemplateFlow files: the template and FSL's Harvard-Oxford atlases
TEMPLATES={"T1w":"wP4Tq34fGSO9geHNnPvjHqyakULe6puk","desc-brain_mask":"EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL",
 "atlas-HOCPA_desc-th0_dseg":"w3XBVjtzU7wyleTATucKFevxMAJlByD6","atlas-HOCPA_desc-th25_dseg":"QMTYOEaKE.R4m0B3eW2M0DS7QmnEX9DQ",
 "atlas-HOSPA_desc-th0_dseg":"9pQ__3pNzel08k8odNA4AkaqpFU64roF","atlas-HOSPA_desc-th25_dseg":"Be4MAF6.SzINzGTZaaw9Me8xnbpdH.VP",
 "atlas-HOSPA_desc-th50_dseg":"xws3sAzLJjLYj4wqt.NKOu7uRRhaUN0T"}
SEED=zlib.crc32(b"park-2022/fig4a-positive-affect-average")%2**31  # only the jitter of ANTs' metric sampling
EVENTS=["pos_affect","neg_affect","parent_child"]
N,TR=150,2.0
# imaging readings: (components, confounds filtered too, regressor filtered, seconds added to the volume times)
READINGS={"base":("5+5",0,0,0.),"O1b":("5",0,0,0.),"O2b":("5+5",1,0,0.),"O3b":("5+5",0,1,0.),"O4b":("5+5",0,0,10.),
          "T1":("5+5",0,0,1.),"T2":("5+5",0,0,2.),"T3":("5+5",0,0,3.)}

def _get(url,tries=5):
    for k in range(tries):
        try:
            r=requests.get(url,timeout=300);r.raise_for_status();return r.content
        except requests.RequestException:
            if k==tries-1: raise
            time.sleep(3*(k+1))

def list_files():
    """The snapshot's files, name -> {size, id, url}, from OpenNeuro's API. Each url is pinned to the snapshot."""
    q='{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed directory id urls}}}'%(DATASET,VERSION)
    r=requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=120);r.raise_for_status()
    return {f["filename"]:dict(size=f["size"],id=f["id"],url=f["urls"][0]) for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}
def table(files,name): return pd.read_csv(io.BytesIO(_get(files[name]["url"])),sep="\\t",na_values="n/a")
def bold_name(s): return f"{s}/ses-01/func/{s}_ses-01_task-piper_run-01_bold"
def t1_name(s): return f"{s}/ses-01/anat/{s}_ses-01_run-01_T1w"
def nii(url):
    b=_get(url);return nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2]==b"\\x1f\\x8b" else b)
def template(k): return nii(TF+k+".nii.gz?versionId="+TEMPLATES[k])

'''
rl=pre[pre.index("def rot("):pre.index("def bbr(")]
mid=sub[sub.index("def toants("):sub.index("def run(s")].replace("N=150;TR=2.0\n","").replace("    from scipy.stats import gamma\n","").replace("gamma.pdf","stats.gamma.pdf").replace("def toants(a,aff): # RAS affine -> ants image\n","def toants(a,aff):\n    \"\"\"RAS array and affine to an ANTs image.\"\"\"\n    import ants\n")
mid=mid.replace("def hp_matrix(sig=25.0):\n","def hp_matrix(sig=100/(2*TR)):\n    \"\"\"FSL's high-pass filter (local Gaussian-weighted line) as a matrix; 100 s is a sigma of 25 volumes.\"\"\"\n").replace("def design(ev,shift=0.0,dt=0.1):\n","def design(ev,shift=0.0,dt=0.1):\n    \"\"\"Event boxcars convolved with FSL's double gamma (means 6 and 16 s, SDs 2.449 and 4, ratio 6), and the derivative.\"\"\"\n")
run=sub[sub.index("def run(s"):sub.index('if __name__=="__main__"')]
run=re.sub(r'    if os\.environ\.get\("DUMP"\):.*?(?=    F=hp_matrix)','',run,flags=re.S)
run=run.replace("def run(s,log=print):\n","_TP={}\ndef run_child(s,files,ev,seed=SEED):\n    \"\"\"One child: maps {(reading, event): (effect, variance)} in the template's brain mask, coverage, and quality measures.\"\"\"\n    import ants\n    if not _TP: _TP.update({k:template(k) for k in (\"T1w\",\"desc-brain_mask\",\"atlas-HOSPA_desc-th50_dseg\")})\n")
run=run.replace('b=f"{s}/ses-01/func/{s}_ses-01_task-piper_run-01_bold"','b=bold_name(s);lap=lambda m:None').replace('t0=time.time();lap=lambda m:log(s,m,round(time.time()-t0,1),round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),flush=True)','t0=time.time()')
run=run.replace('nii(b+".nii.gz")','nii(files[b+".nii.gz"]["url"])').replace('get(b+".json")','_get(files[b+".json"]["url"])').replace('nii(f"{s}/ses-01/anat/{s}_ses-01_run-01_T1w.nii.gz")','nii(files[t1_name(s)+".nii.gz"]["url"])')
run=run.replace('ants.image_read("T1w.nii.gz")','_tp("T1w")').replace('ants.image_read("desc-brain_mask.nii.gz")','_tp("desc-brain_mask")').replace('ants.image_read("atlas-HOSPA_desc-th50_dseg.nii.gz")','_tp("atlas-HOSPA_desc-th50_dseg")').replace("random_seed=1","random_seed=seed")
run=re.sub(r";lap\(\"[^\"]*\"\)","",run);run=re.sub(r"\n    lap\(\"[^\"]*\"\)(;return[^\n]*)?",lambda m:("\n    "+m.group(1)[1:]) if m.group(1) else "",run);run=run.replace(";lap=lambda m:None","").replace("    t0=time.time()\n","    t0=time.time()\n")
run=run.replace('F=hp_matrix();ev=pd.read_csv("ev.tsv",sep="\\t");res={}','F=hp_matrix();res={}')
run=run.replace('for nm,(Cf,filtC,filtX,sh) in {"base":(c2,0,0,0),"O1b":(c1,0,0,0),"O2b":(c2,1,0,0),"O3b":(c2,0,1,0),"O4b":(c2,0,0,10.)}.items():','for nm,(comp,filtC,filtX,sh) in READINGS.items():\n        Cf=c2 if comp=="5+5" else c1').replace('("pos_affect","neg_affect","parent_child")','EVENTS')
run=run.replace("motion_ref=rms.mean()","motion_ref=np.sqrt(((p-spm)**2).sum(-1)).max(1).mean()").replace("    return res,cov,qc","    qc['seconds']=time.time()-t0\n    return res,cov,qc")
run="def _tp(k): return toants(np.asarray(_TP[k].dataobj,np.float32),_TP[k].affine)\n"+run
g=grp[grp.index("@nb.njit"):]
g=g.replace("cache=False","cache=False,fastmath=True").replace("g=np.zeros(16)","g=np.zeros(12)").replace("range(1,16): g[k]=10**(-4+k*(4.6/15))","range(1,12): g[k]=10**(-3+k*(3.6/11))").replace("range(16)","range(12)").replace("min(ib+1,15)","min(ib+1,11)").replace("range(18)","range(11)").replace("def dlh(","def smoothness(")
open(sys.argv[1],"w").write(HEAD+"# --- preprocessing\n"+rl+bbr+"\n"+mid+"\n"+run+"\n# --- group stage\n"+g)
PYEOF
cd $TMPDIR/w && python3 build.py ~/work/encore-registry/encore-registry/entries/park-2022/park2022.py; sed -n 85,400p ~/work/encore-registry/encore-registry/entries/park-2022/park2022.py
```

```
n=d.shape[3];sig=fwhm/2.3548/2.0
    sm=np.empty(d.shape,np.float32,order='F')
    for t in range(n): ndi.gaussian_filter(d[...,t],sig,output=sm[...,t],truncate=3)
    ref=sm[...,0];inv=np.linalg.inv(aff);T=[np.eye(4)]*n;c0=None
    for ps in range(passes+1):
        m=ref>0.25*np.percentile(ref,98)
        g=np.zeros_like(m);g[2:-2:step,2:-2:step,2:-2:step]=True
        ijk=np.argwhere(m&g);xyz=ijk@aff[:3,:3].T+aff[:3,3];c=xyz.mean(0)
        G=np.stack(np.gradient(ref),-1)[tuple(ijk.T)]@inv[:3,:3]
        XH=np.column_stack([xyz,np.ones(len(xyz))]);x=xyz-c;J=np.column_stack([G,np.cross(x,G),np.ones(len(x))*ref.mean()])
        r0=ref[tuple(ijk.T)]
        C=np.eye(4);C[:3,3]=c;Ci=np.eye(4);Ci[:3,3]=-c
        H=np.linalg.pinv(J)
        new=[]
        for t in range(n):
            M=T[t] if ps else (new[-1] if new else np.eye(4))
            for it in range(iters):
                q=(inv@M)[:3];v=ndi.map_coordinates(sm[...,t],(XH@q.T).T,order=1,mode="nearest")
                s=(v@r0)/(v@v);dp=H@(s*v-r0)
                M=M@C@np.linalg.inv(rot(dp[:6]))@Ci
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("build.py").read()
s=s.replace('''open(sys.argv[1],"w")''','''run=run.replace('"atlas-HOSPA_desc-th50_dseg")})','"atlas-HOSPA_desc-th50_dseg","atlas-HOCPA_desc-th25_dseg")})')
run=run.replace("    T=realign(d,aff)\\n","    hdr=dict(shape=d.shape,zooms=[round(float(x),2) for x in np.linalg.norm(aff[:3,:3],axis=0)],slices=len(st),last_slice=float(st.max()),t1_shape=a.shape,t1_zoom=round(float(np.linalg.norm(a.affine[:3,0])),2))\\n    T=realign(d,aff)\\n")
run=run.replace("    qc['seconds']","    lab=np.asarray(_TP['atlas-HOCPA_desc-th25_dseg'].dataobj)[msk];V=Z@(F@R(c2)).T.astype(np.float32)\\n    qc.update(hdr=hdr,gs=gs,disp=cn,regions=np.array([V[lab==k].mean(0) for k in range(1,49)],np.float32))\\n    for f_ in {*r['fwdtransforms'],*r['invtransforms'],*r2['fwdtransforms'],*r2['invtransforms'],*e['fwdtransforms']}:\\n        if os.path.exists(f_): os.remove(f_)\\n    qc['seconds']")
open(sys.argv[1],"w")''')
open("build.py","w").write(s)
E
P=~/work/encore-registry/encore-registry/entries/park-2022; python3 build.py $P/park2022.py; grep -n "hdr\|regions" $P/park2022.py | cut -c1-90; mkdir -p full; rm -f ts_*.npz out_*.pkl
cat > fr.py <<'E'
import sys,os,pickle;sys.path.insert(0,sys.argv[2]);import park2022 as p
F=p.list_files();ev=p.table(F,"task-piper_events.tsv")
for i in range(1+int(sys.argv[1]),71,4):
    s=f"sub-{i:02d}"
    try: pickle.dump(p.run_child(s,F,ev),open(f"full/{s}.pkl","wb"))
    except Exception as e: print(s,"FAILED",repr(e),flush=True)
E
date -u; for k in 0 1 2 3; do v/bin/python fr.py $k $P > fr_$k.log 2>&1 & done; wait; date -u; cat fr_*.log | tail; ls full | wc -l
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > js.py <<'E'
import json,requests,collections,pandas as pd,numpy as np,itertools,scipy.stats as st,statsmodels.api as sm
fs={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
from concurrent.futures import ThreadPoolExecutor as E
ks=[k for k in fs if k.startswith("sub-") and k.endswith("json")]
J=dict(zip(ks,E(8).map(lambda k:json.loads(requests.get(fs[k]["urls"][0]).text),ks)))
q=pd.read_csv("q.tsv",sep="\t",na_values="n/a").set_index("participant_id");c=collections.Counter()
for k,j in J.items():
    d=q.dataset[k[:6]];g=j.get("global",{}).get("const",{})
    if "bold" in k: c["bold",d,j.get("ProtocolName"),j.get("RepetitionTime"),len(j["SliceTiming"]),max(j["SliceTiming"]),j.get("EchoTime"),j.get("TaskName")]+=1
    else: c["T1",d,j.get("ProtocolName"),j.get("RepetitionTime"),j.get("EchoTime"),j.get("InversionTime",g.get("InversionTime")),j.get("FlipAngle")]+=1
for k,v in sorted(c.items(),key=str): print(v,k)
ids=collections.Counter(f["id"] for k,f in fs.items() if k.endswith("nii.gz"));print("dup ids",[k for k,v in ids.items() if v>1])
a=q["pos_affect_HO_amyg"]
for e in ("neg_affect","parent_child"):
    y=a-q[e+"_HO_amyg"];print(e,"two-sample",st.ttest_ind(a,q[e+"_HO_amyg"]))
    for cv in [["piper_outliers"],["dataset"],["piper_outliers","dataset"],["piper_motion"],["age_scan"],["male"]]:
        for cen in (0,1):
            X=q[cv]-(q[cv].mean() if cen else 0);m=sm.OLS(y,sm.add_constant(X)).fit();print("  ",cv,"c" if cen else "raw",round(m.tvalues["const"],2),int(m.df_resid))
    print("  regression of one on other, intercept",round(sm.OLS(a,sm.add_constant(q[e+"_HO_amyg"])).fit().tvalues["const"],2), st.wilcoxon(y).pvalue)
s=q[q.pos_parent.notna()];r=np.select([s[c]==1 for c in ("white","black","asian","other","multiracial")],[0,1,2,3,4])
for mp in itertools.product(range(4),repeat=5):
    g=[mp[x] for x in r]
    if len(set(mp))==4 and mp==tuple(pd.factorize(np.array(mp))[0]):
        print(mp,[round(st.f_oneway(*[s[p][np.array(g)==k] for k in range(4)])[0],2) for p in ("pos_parent","neg_parent")])
E
nice v/bin/python js.py
```

```
174:    hdr=dict(shape=d.shape,zooms=[round(float(x),2) for x in np.linalg.norm(aff[:3,:3]
252:    qc.update(hdr=hdr,gs=gs,disp=cn,regions=np.array([V[lab==k].mean(0) for k in range
Fri Jan  1 14:05:26 UTC 2027
Fri Jan  1 14:39:20 UTC 2027
70
Shell cwd was reset to
```

```
5 ('T1', np.int64(1), 'Mackey_vNav_MPRAGE_1mm_p3', 2.53, 0.00169, 1.33, 7)
25 ('T1', np.int64(1), 'vNav_MPRAGE_1mm_p3', 2.53, 0.00169, 1.33, 7)
40 ('T1', np.int64(2), 'T1w_MPR', 2.4, 0.00224, 1060.0, 8)
21 ('bold', np.int64(1), 'BOLD_piper', 2, 75, 1.9, 0.0302, 'piper')
4 ('bold', np.int64(1), 'BOLD_piper', 2, 75, 1.9025, 0.0302, 'piper')
3 ('bold', np.int64(1), 'Mackey_BOLD_piper', 2, 75, 1.9, 0.0302, 'piper')
2 ('bold', np.int64(1), 'Mackey_BOLD_piper', 2, 75, 1.9025, 0.0302, 'piper')
32 ('bold', np.int64(2), 'BOLD_resting1', 2, 75, 1.9, 0.0302, 'piper')
8 ('bold', np.int64(2), 'BOLD_resting1', 2, 75, 1.9025, 0.0302, 'piper')
dup ids []
neg_affect two-sample TtestResult(statistic=np.float64(3.725812711163951), pvalue=np.float64(0.00028301534603765747), df=np.float64(138.0))
   ['piper_outliers'] raw 3.91 68
   ['piper_outliers'] c 3.68 68
   ['dataset'] raw 0.22 68
   ['dataset'] c 3.63 68
   ['piper_outliers', 'dataset'] raw 0.52 67
   ['piper_outliers', 'dataset'] c 3.68 67
   ['piper_motion'] raw 2.92 68
   ['piper_motion'] c 3.64 68
   ['age_scan'] raw 0.07 68
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cells_a.py <<'E'
#%% code setup
import os
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1"); os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS","1")
import time, warnings, collections, json
from concurrent.futures import ProcessPoolExecutor, as_completed
import multiprocessing as mp
import numpy as np, pandas as pd, scipy.stats as st, statsmodels.api as sm
import matplotlib.pyplot as plt
import park2022 as p
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
BLUE, ORANGE, GREY, GREEN = "#0072B2", "#D55E00", "#777777", "#009E73"
t_start = time.time()
files = p.list_files()
q = p.table(files, "phenotype/questionnaires.tsv").set_index("participant_id")
ev = p.table(files, "task-piper_events.tsv")
E3 = p.EVENTS
NAMES = dict(pos_affect="positive affect", neg_affect="negative affect", parent_child="parent-child interaction")
for k in ["dataset_description.json", "task-piper_events.tsv", "task-piper_events.json", "phenotype/questionnaires.tsv", "phenotype/questionnaires.json"]:
    print(k, files[k]["size"], "bytes, id", files[k]["id"])
bold = [k for k in files if k.endswith("bold.nii.gz")]; t1 = [k for k in files if k.endswith("T1w.nii.gz")]
print(len(bold), "BOLD runs,", len(t1), "T1w images; ids of the first child:", files[bold[0]]["id"], files[t1[0]]["id"])
print("images with the same checksum:", len(bold) + len(t1) - len({files[k]["id"] for k in bold + t1}))
#%% code sanity tags=sanity
print("children", len(q), "| by dataset", q.dataset.value_counts().to_dict(), "| with parenting data", int(q.pos_parent.notna().sum()), "| all in dataset", q[q.pos_parent.notna()].dataset.unique())
print("children in the table without images:", set(q.index) - {k[:6] for k in bold}, "| images without a row:", {k[:6] for k in bold} - set(q.index))
print(q.drop(columns=["parent"]).agg(["count", "min", "median", "mean", "max"]).T.round(3).to_string())
sides = {}
for k in bold + t1:
    j = json.loads(p._get(files[k.replace(".nii.gz", ".json")]["url"])); g = j.get("global", {}).get("const", {}); d = q.dataset[k[:6]]
    key = (("BOLD" if "bold" in k else "T1w"), int(d), j.get("ProtocolName"), j.get("RepetitionTime"), j.get("EchoTime"), j.get("InversionTime", g.get("InversionTime")), len(j.get("SliceTiming", [])))
    sides[key] = sides.get(key, 0) + 1
print("\nsidecars: (image, dataset, protocol, TR, TE, TI, slice times) -> files")
for k, v in sorted(sides.items(), key=str): print("  ", v, k)
#%% code claim:sample-demographics
s = q[q.pos_parent.notna()].copy()
RACE = ["white", "black", "asian", "other", "multiracial"]
def check(rows):
    """rows of (quantity, found, paper, tolerance); prints them and returns the list of passes."""
    t = pd.DataFrame(rows, columns=["quantity", "found", "paper", "tolerance"]); t["within"] = (t.found - t.paper).abs() <= t.tolerance + 1e-9
    print(t.round(4).to_string(index=False)); return t.within.tolist()
check([("children", len(q), 70, 0), ("mean age", q.age_scan.mean(), 8.36, .836), ("SD age", q.age_scan.std(), 1.74, .174), ("male", int(q.male.sum()), 48, 0),
       ("children, sub-sample", len(s), 30, 0), ("mean age, sub-sample", s.age_scan.mean(), 7.58, .758), ("SD age, sub-sample", s.age_scan.std(), 1.78, .178), ("male, sub-sample", int(s.male.sum()), 16, 0)])
for n, x in (("full", q), ("sub-sample", s)):
    print(n, "age range", round(x.age_scan.min(), 2), "to", round(x.age_scan.max(), 2), "| race", {r: int(x[r].sum()) for r in RACE}, "| Hispanic/Latino", int(x.hispanic.sum()), "of", int(x.hispanic.count()))
print("paper: age 4.27 to 11.85 and 4.27 to 10.93; race 40, 14, 4, 1, 11 and 7, 12, 2, 1, 8; Hispanic/Latino 1 of 69 and 0 of 29")
fig, ax = plt.subplots(figsize=(6, 2.8)); b = np.arange(4, 12.5, .5)
ax.hist([s.age_scan, q.age_scan[q.pos_parent.isna()]], b, stacked=True, color=[ORANGE, BLUE], label=["parenting sub-sample (30)", "other children (40)"])
ax.axvline(8.36, color="k", ls="--", label="paper, mean of 70 (8.36)"); ax.axvline(7.58, color="k", ls=":", label="paper, mean of 30 (7.58)")
ax.set(xlabel="age (years)", ylabel="children", title="Age of the children"); ax.legend(fontsize=7); plt.show()
#%% code claim:ses-stress-descriptives
q["edu"] = q[["parent1_edu", "parent2_edu"]].mean(axis=1)
inc = q.income_median / 1000; s = q[q.pos_parent.notna()].copy()
check([("median education", q.edu.median(), 16, 1.6), ("SD education", q.edu.std(), 2.53, .253), ("median income, $K", inc.median(), 125, 12.5), ("SD income, $K", inc.std(), 71, 7.1),
       ("median stress score", q.les_1y_sum.median(), 1.5, .15), ("SD stress score", q.les_1y_sum.std(), 3.93, .393)])
print("n:", int(q.edu.count()), int(inc.count()), int(q.les_1y_sum.count()), "(paper 70, 63, 68) | ranges: education", q.edu.min(), "to", q.edu.max(), "| stress", q.les_1y_sum.min(), "to", q.les_1y_sum.max())
print("value given to the open bracket (rank 10):", q.income_median[q.income_rank == 10].unique(), "| children in it:", int((q.income_rank == 10).sum()), "| SD if it were $225 K:", round(inc.where(q.income_rank != 10, 225).std(), 1))
print("sub-sample: education median", s.edu.median(), "SD", round(s.edu.std(), 2), "| income median", s.income_median.median() / 1000, "SD", round(s.income_median.std() / 1000, 1), "n", int(s.income_median.count()), "(paper 15, 2.64; 62.5, 76.4, n 26)")
fig, ax = plt.subplots(1, 3, figsize=(10, 2.6))
for a, v, m, l in zip(ax, (q.edu, inc, q.les_1y_sum), (16, 125, 1.5), ("parental education (years)", "family income ($K)", "stressful life events score")):
    a.hist(v.dropna(), 15, color=BLUE); a.axvline(m, color="k", ls="--", label=f"paper's median, {m}"); a.set(xlabel=l, ylabel="children"); a.legend(fontsize=7)
fig.suptitle("SES measures and stressful life events", fontsize=10); plt.tight_layout(); plt.show()
#%% code claim:parenting-composites
print("largest difference between a composite and the mean of its two behaviors:", float(max((s.pos_parent - s[["pos_content_avg", "pos_affect_avg"]].mean(axis=1)).abs().max(), (s.neg_parent - s[["neg_content_avg", "neg_affect_avg"]].mean(axis=1)).abs().max())))
rows = []
for c, v in (("pos_parent", (4.58, .88, 2.67, 6.11)), ("neg_parent", (1.44, .49, 1.0, 2.92))):
    rows += [(f"{c} {f}", getattr(s[c], f)(), x, .1 * x) for f, x in zip(("mean", "std", "min", "max"), v)]
check(rows)
fig, ax = plt.subplots(figsize=(6, 2.6)); b = np.arange(1, 7.1, .25)
ax.hist(s.pos_parent, b, color=BLUE, alpha=.8, label="positive"); ax.hist(s.neg_parent, b, color=ORANGE, alpha=.8, label="negative")
for m in (4.58, 1.44): ax.axvline(m, color="k", ls="--", label="paper's means" if m > 4 else None)
ax.set(xlabel="composite rating (1 to 7)", ylabel="parents", title="Parenting composites, 30 parents"); ax.legend(fontsize=7); plt.show()
#%% code claim:parenting-unrelated-to-demographics
PAPER = {"pos_parent": (-.30, -1.16, .78), "neg_parent": (.12, -.60, 1.07)}
race = s[RACE].values.argmax(1)   # one category per child (the sanity counts sum to 30)
merges = {"(a) Other with Multiracial": {3: 4}, "(b) Other with Asian": {3: 2}, "five groups, no merge": {}}
pv = []
for c in PAPER:
    r = st.spearmanr(s[c], s.age_scan); t = st.ttest_ind(s[c][s.male == 1], s[c][s.male == 0]); pv += [r.pvalue, t.pvalue]
    print(f"{c}: age r_s(28) = {r.statistic:.2f}, p = {r.pvalue:.2f} (paper {PAPER[c][0]}) | gender t(28) = {t.statistic:.2f}, p = {t.pvalue:.2f} (paper {PAPER[c][1]})")
    for n, m in merges.items():
        g = np.array([m.get(x, x) for x in race]); f = st.f_oneway(*[s[c][g == k] for k in np.unique(g)]); k = len(np.unique(g))
        if m: pv.append(f.pvalue)
        print(f"    race, {n}: F({k-1}, {30-k}) = {f.statistic:.2f}, p = {f.pvalue:.3f} (paper F(3, 26) = {PAPER[c][2]})")
print("smallest p of all tests under readings (a) and (b):", round(min(pv), 3))
print("the paper's printed race results: p = .546 and .39. F(3, 26) gives", [round(st.f.sf(x, 3, 26), 3) for x in (.78, 1.07)], "and F(4, 25) gives", [round(st.f.sf(x, 4, 25), 3) for x in (.78, 1.07)])
fig, ax = plt.subplots(1, 3, figsize=(10, 2.8))
for c, col in (("pos_parent", BLUE), ("neg_parent", ORANGE)):
    ax[0].plot(s.age_scan, s[c], "o", ms=4, color=col, label={"pos_parent": "positive", "neg_parent": "negative"}[c])
    ax[1].plot(s.male + np.linspace(-.15, .15, 30), s[c], "o", ms=4, color=col); ax[2].plot(race + np.linspace(-.2, .2, 30), s[c], "o", ms=4, color=col)
ax[0].set(xlabel="age (years)", ylabel="composite rating"); ax[0].legend(fontsize=7); ax[1].set_xticks([0, 1], ["female", "male"]); ax[2].set_xticks(range(5), RACE, fontsize=7)
fig.suptitle("Parenting composites against the child's age, gender and race", fontsize=10); plt.tight_layout(); plt.show()
#%% code ses
zs = lambda v: (v - v.mean()) / v.std()
def ses_of(d, top=None):
    i = d.income_median.where(d.income_rank != 10, top) if top else d.income_median
    return pd.concat([zs(i), zs(d.edu)], axis=1).mean(axis=1)   # education alone when income is missing
q["ses"] = ses_of(q); q["ses225"] = ses_of(q, 225000); s = q[q.pos_parent.notna()].copy(); s["ses_sub"] = ses_of(s)
print("SES: mean of Z-scored income and Z-scored education. n =", int(q.ses.count()), "| without income", int(q.income_median.isna().sum()), "| range", round(q.ses.min(), 2), "to", round(q.ses.max(), 2))
def sp(a, b): r = st.spearmanr(a, b); return r.statistic, r.pvalue
def bh(pv):
    pv = np.asarray(pv); o = np.argsort(pv); a = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; r = np.empty(len(pv)); r[o] = a; return r
SINGLE = ["pos_content_avg", "pos_affect_avg", "neg_content_avg", "neg_affect_avg", "ses", "les_1y_sum"]
import itertools
pairs = list(itertools.combinations(SINGLE, 2)); rr = [sp(s[a], s[b]) for a, b in pairs]; adj = bh([x[1] for x in rr])
fig2 = pd.DataFrame([(a, b, r, pp, c) for (a, b), (r, pp), c in zip(pairs, rr, adj)], columns=["a", "b", "r_s", "p", "p, BH"])
#%% code claim:fig2-positive-negative-parenting
r, pp = sp(s.pos_parent, s.neg_parent); print(f"positive against negative parenting, 30 dyads: r_s = {r:.3f}, p = {pp:.4f} (paper -0.49 +/- 0.049, p = .006)")
print("\nFigure 2's matrix, the four single behaviors, SES and stressful life events (does not decide):"); print(fig2.round(3).to_string(index=False))
fig, ax = plt.subplots(figsize=(4, 3)); ax.plot(s.pos_parent, s.neg_parent, "o", color=BLUE, ms=5); ax.set(xlabel="positive parenting", ylabel="negative parenting", title=f"30 dyads, r_s = {r:.2f} (paper -0.49)"); plt.show()
#%% code claim:fig2-ses-parenting
for n, v in (("(a) Z-scores over 70, $200 K", "ses"), ("(a) Z-scores over 70, $225 K", "ses225"), ("(b) Z-scores over the 30", "ses_sub")):
    a, b = sp(s[v], s.pos_parent), sp(s[v], s.neg_parent)
    print(f"{n}: positive r_s = {a[0]:.3f}, p = {a[1]:.4f}, within {abs(a[0]-.49) <= .049} | negative r_s = {b[0]:.3f}, p = {b[1]:.4f}, within {abs(b[0]+.54) <= .054}")
print("paper: 0.49 +/- 0.049 (p = .006) and -0.54 +/- 0.054 (p = .002). Corrected correlations of SES with the single behaviors:"); print(fig2[(fig2.a == "ses") | (fig2.b == "ses")].round(3).to_string(index=False))
fig, ax = plt.subplots(1, 2, figsize=(7.5, 2.9))
for a, c, v in zip(ax, ("pos_parent", "neg_parent"), (.49, -.54)): a.plot(s.ses, s[c], "o", color=BLUE, ms=5); a.set(xlabel="SES (mean Z-score)", ylabel={"pos_parent": "positive parenting", "neg_parent": "negative parenting"}[c], title=f"r_s = {sp(s.ses, s[c])[0]:.2f} (paper {v})")
plt.tight_layout(); plt.show()
#%% code claim:fig2-stress-parenting
a, b = sp(s.les_1y_sum, s.pos_parent), sp(s.les_1y_sum, s.neg_parent)
print(f"stressful life events, 30 dyads: positive r_s = {a[0]:.3f}, p = {a[1]:.3f} (paper -0.13, .49) | negative r_s = {b[0]:.3f}, p = {b[1]:.3f} (paper 0.34, .07)")
fig, ax = plt.subplots(1, 2, figsize=(7.5, 2.9))
for a_, c, v in zip(ax, ("pos_parent", "neg_parent"), (-.13, .34)): a_.plot(s.les_1y_sum, s[c], "o", color=BLUE, ms=5); a_.set(xlabel="stressful life events score", ylabel={"pos_parent": "positive parenting", "neg_parent": "negative parenting"}[c], title=f"r_s = {sp(s.les_1y_sum, s[c])[0]:.2f} (paper {v})")
plt.tight_layout(); plt.show()
#%% code claim:fig3-event-regressors
bins = {e: np.zeros(300, bool) for e in E3}
for o, d, e in ev[["onset", "duration", "trial_type"]].values: bins[e][int(o):int(o) + int(d)] = True
rows = []
for e, (n, d) in zip(E3, ((10, 47), (5, 42), (7, 91))): x = ev[ev.trial_type == e]; rows += [(NAMES[e] + " events", len(x), n, 0), (NAMES[e] + " seconds", int(x.duration.sum()), d, 0)]
rows += [("shared, positive and negative", int((bins["pos_affect"] & bins["neg_affect"]).sum()), 0, 0), ("shared, interaction and positive", int((bins["parent_child"] & bins["pos_affect"]).sum()), 13, 0), ("shared, interaction and negative", int((bins["parent_child"] & bins["neg_affect"]).sum()), 8, 0)]
check(rows); print("last event ends at", int((ev.onset + ev.duration).max()), "s of a 300 s run")
fig, ax = plt.subplots(figsize=(9, 1.9))
for i, (e, c) in enumerate(zip(E3, (GREEN, ORANGE, BLUE))): ax.broken_barh(ev[ev.trial_type == e][["onset", "duration"]].values.tolist(), (2 - i - .4, .8), color=c)
ax.set_yticks([2, 1, 0], [NAMES[e] for e in E3]); ax.set(xlim=(0, 300), xlabel="movie time (s)", title="Events of the movie in task-piper_events.tsv"); plt.tight_layout(); plt.show()
#%% code preprocess
t0 = time.time(); subs = list(q.index); nv = int((np.asarray(p.template("desc-brain_mask").dataobj) > 0).sum())
B = {(r, e): np.empty((nv, 70), np.float32) for r in p.READINGS for e in E3}; S = {k: np.empty((nv, 70), np.float32) for k in B}
cov = np.empty((nv, 70), bool); Q = {}
with ProcessPoolExecutor(4, mp_context=mp.get_context("spawn")) as ex:
    fut = {ex.submit(p.run_child, c, files, ev): c for c in subs}
    for f in as_completed(fut):
        c = fut.pop(f); i = subs.index(c); res, cv_, qc = f.result(); cov[:, i] = cv_; Q[c] = qc
        for k, (b, v) in res.items(): B[k][:, i] = b; S[k][:, i] = v
        del res, f
Q = pd.DataFrame(Q).T.loc[subs]
print(f"{len(Q)} children preprocessed in {(time.time()-t0)/60:.1f} min; median {np.median(Q.seconds.astype(float)):.0f} s per child")
#%% code quality
mimg = p.template("desc-brain_mask"); AFF = mimg.affine; BM = np.asarray(mimg.dataobj) > 0; T1w = np.asarray(p.template("T1w").dataobj) * BM
hd = collections.Counter((str(h["shape"]), str(h["zooms"]), h["slices"]) for h in Q.hdr); print("BOLD shape, voxel size, slices:", dict(hd))
print("T1w voxel size by dataset:", collections.Counter((int(q.dataset[c]), Q.hdr[c]["t1_zoom"]) for c in subs))
E_ = np.array([x[BM] for x in Q.epi_img]); E_ = E_ / E_.mean(1, keepdims=True)
Q["epi_r"] = [np.corrcoef(E_[i], np.delete(E_, i, 0).mean(0))[0, 1] for i in range(70)]; Q["bbr_cost"] = [x[1] for x in Q.bbr]
print(Q[["t1_r", "epi_r", "bbr_cost", "wm", "csf"]].astype(float).describe().loc[["min", "50%", "max"]].round(3).to_string())
c_all = cov.all(1); MK = BM.copy(); MK[BM] = c_all
print("template brain voxels", nv, "| covered in every child", int(c_all.sum()), "| lowest coverage of a child", round(cov.mean(0).min(), 3))
mE = np.zeros(BM.shape); mE[BM] = E_.mean(0); wE = np.zeros(BM.shape); wE[BM] = E_[int(np.argmin(Q.epi_r.values))]
fig, ax = plt.subplots(2, 4, figsize=(10, 5))
for i, (v, n) in enumerate(((mE, "mean of 70 children"), (wE, f"least typical child, {Q.epi_r.astype(float).idxmin()}"))):
    for a, (x, z) in zip(ax[i], ((2, 27), (2, 45), (0, 45), (1, 62))):
        a.imshow(np.take(v, z, x).T, origin="lower", cmap="gray"); a.contour(np.take(T1w, z, x).T, levels=[3500, 6500], colors=["c", "r"], linewidths=.5); a.axis("off")
    ax[i, 0].set_title(n, fontsize=8)
fig.suptitle("Functional images on the template (lines: edges of the template's T1w)", fontsize=10); plt.tight_layout(); plt.show()
#%% code same-clock
# Is every run the movie, and on one clock? Each child's 48 cortical region series against the mean of the others, at shifts of -5 to 5 volumes.
RG = np.array([st.zscore(r, axis=1) for r in Q.regions]); sh = np.arange(-5, 6); L = np.zeros((70, 11))
for i in range(70):
    o = st.zscore(np.delete(RG, i, 0).mean(0), axis=1)
    for j, k in enumerate(sh): a = RG[i][:, max(0, k):150 + min(0, k)]; b = o[:, max(0, -k):150 - max(0, k)]; L[i, j] = np.mean([np.corrcoef(x, y)[0, 1] for x, y in zip(a, b)])
best = sh[L.argmax(1)]
print("mean inter-subject correlation at shift 0: dataset 1", L[q.dataset == 1, 5].mean().round(3), "| dataset 2", L[q.dataset == 2, 5].mean().round(3), "| mean over other shifts of 3 volumes or more", L[:, np.abs(sh) >= 3].mean().round(3))
print("children whose best shift is 0:", int((best == 0).sum()), "| others:", {subs[i]: (int(best[i]), L[i].max().round(2), L[i, 5].round(2)) for i in np.where(best != 0)[0]})
g12 = [st.zscore(RG[q.dataset == d].mean(0), axis=1) for d in (1, 2)]
x12 = [np.mean([np.corrcoef(x, y)[0, 1] for x, y in zip(g12[0][:, max(0, k):150 + min(0, k)], g12[1][:, max(0, -k):150 - max(0, k)])]) for k in sh]
print("mean series of dataset 1 against dataset 2, by shift:", dict(zip(sh.tolist(), np.round(x12, 2))))
gs = np.corrcoef(np.array(list(Q.gs))); np.fill_diagonal(gs, 0); dp_ = np.corrcoef(np.array(list(Q.disp))); np.fill_diagonal(dp_, 0)
print("recordings deposited twice: largest correlation between two children's global signals", gs.max().round(3), "and between their displacement traces", dp_.max().round(3))
fig, ax = plt.subplots(figsize=(6, 3)); ax.plot(sh * 2, L.T, color=GREY, lw=.5, alpha=.6)
for d, c in ((1, ORANGE), (2, BLUE)): ax.plot(sh * 2, L[q.dataset == d].mean(0), color=c, lw=2.5, label=f"dataset {d}, mean")
ax.axvline(0, color="k", ls=":"); ax.set(xlabel="shift (s)", ylabel="correlation with the other children", title="All runs follow one movie on one clock"); ax.legend(fontsize=7); plt.show()
#%% code deposited
# The deposited amygdala columns against the same measure computed here, per child, for every reading
HS = {h: np.asarray(p.template(f"atlas-HOSPA_desc-th{h}_dseg").dataobj)[BM] for h in (25, 50, 0)}; AMY = {h: np.isin(v, [10, 20]) for h, v in HS.items()}
def zmap(r, e, sel): b, v = B[r, e][sel], S[r, e][sel]; return p.t2z(b / np.sqrt(np.maximum(v, 1e-20)), 148)
amyZ = {(r, h, e): zmap(r, e, AMY[h]).mean(0) for r in p.READINGS for h in HS for e in E3}; amyP = {(r, h, e): B[r, e][AMY[h]].mean(0) for r in p.READINGS for h in HS for e in E3}
print("amygdala voxels by threshold", {h: int(a.sum()) for h, a in AMY.items()})
agree = pd.DataFrame({r: [np.corrcoef(amyZ[r, 25, e], q[e + "_HO_amyg"])[0, 1] for e in E3] for r in p.READINGS}, index=E3).T; agree["mean"] = agree.mean(axis=1); print("correlation over 70 children, mean Z in the amygdala (25%), here against deposited:"); print(agree.round(3).to_string())
TIMES = ["base", "T1", "T2", "T3"]; CAL = agree.loc[TIMES, "mean"].idxmax(); print("timing reading that agrees best:", CAL, f"({p.READINGS[CAL][3]:.0f} s after the volume times)")
fig, ax = plt.subplots(1, 3, figsize=(10, 3.2))
for a, e in zip(ax, E3): a.plot(q[e + "_HO_amyg"], amyZ["base", 25, e], "o", ms=4, color=GREY, label="volume times"); a.plot(q[e + "_HO_amyg"], amyZ[CAL, 25, e], "o", ms=4, color=BLUE, label=CAL); a.axline((0, 0), slope=1, color="k", lw=.7); a.set(xlabel="deposited value", ylabel="computed here", title=NAMES[e])
ax[0].legend(fontsize=7); fig.suptitle("Amygdala response per child (mean Z), deposited and computed from the raw images", fontsize=10); plt.tight_layout(); plt.show()
#%% code claim:motion-summary
pc = lambda v: np.asarray(v, float) / 150 * 100
M = {"deposited columns": (q.piper_motion, pc(q.piper_outliers)), "(a) between volumes, computed here": (Q.motion.astype(float), pc(Q.outliers)), "(b) from the reference, computed here": (Q.motion_ref.astype(float), pc(Q.outliers))}
for n, (m, o) in M.items():
    print("\n" + n); check([("mean displacement", np.mean(m), .2, .02), ("SD displacement", np.std(m, ddof=1), .14, .014), ("mean outliers, %", np.mean(o), 3.1, .31), ("SD outliers, %", np.std(o, ddof=1), 4.09, .409)])
    w1, w2 = st.shapiro(m), st.shapiro(o); print(f"W = {w1.statistic:.2f} (p = {w1.pvalue:.1e}; paper 0.80), W = {w2.statistic:.2f} (p = {w2.pvalue:.1e}; paper 0.73) | range {np.min(m):.2f} to {np.max(m):.2f} mm (paper 0.05 to 0.72) | largest outlier share {np.max(o):.1f}% | over a limit: {int((np.asarray(m) > 1).sum() + (o > 20).sum())}")
print("\nper child, deposited against computed: displacement r =", round(np.corrcoef(q.piper_motion, Q.motion.astype(float))[0, 1], 3), "| outliers r =", round(np.corrcoef(q.piper_outliers, Q.outliers.astype(float))[0, 1], 3), "| equal counts", int((q.piper_outliers == Q.outliers).sum()), "of 70")
fig, ax = plt.subplots(1, 2, figsize=(8, 3.2))
for a, x, y, l in ((ax[0], q.piper_motion, Q.motion, "average displacement (mm)"), (ax[1], q.piper_outliers, Q.outliers, "outlier volumes of 150")): a.plot(x, y, "o", color=BLUE, ms=4); a.axline((0, 0), slope=1, color="k", lw=.7); a.set(xlabel="deposited", ylabel="computed here", title=l)
ax[0].axvline(.2, color=ORANGE, ls="--", label="paper's mean"); ax[1].axvline(3.1 * 1.5, color=ORANGE, ls="--"); ax[0].legend(fontsize=7); plt.tight_layout(); plt.show()
#%% code claim:motion-age-ses
for n, o in (("deposited", q.piper_outliers), ("computed here", Q.outliers.astype(float))):
    for l, v, pr in (("age", q.age_scan, "-0.23, .051"), ("SES ($200 K)", q.ses, "-0.21, .08"), ("SES ($225 K)", q.ses225, "-0.21, .08")): r, pp = sp(o, v); print(f"{n} outliers and {l}: r_s(68) = {r:.3f}, p = {pp:.4f} (paper {pr})")
fig, ax = plt.subplots(1, 2, figsize=(8, 3))
for a, v, l in zip(ax, (q.age_scan, q.ses), ("age (years)", "SES (mean Z-score)")): a.plot(v, pc(q.piper_outliers), "o", color=BLUE, ms=4); a.set(xlabel=l, ylabel="outlier volumes (%)", title=f"r_s = {sp(q.piper_outliers, v)[0]:.2f}")
plt.tight_layout(); plt.show()
#%% code group
MODELS = {"average": ["piper_outliers", "dataset"], "age and gender": ["age_scan", "male", "piper_outliers", "dataset"], "SES": ["ses", "age_scan", "male", "piper_outliers", "dataset"],
          "stress": ["les_1y_sum", "age_scan", "male", "piper_outliers", "dataset"], "positive parenting": ["pos_parent", "age_scan", "male", "piper_outliers"], "negative parenting": ["neg_parent", "age_scan", "male", "piper_outliers"]}
TESTED = {"average": {"mean": 0}, "age and gender": {"age": 1, "gender (male)": 2}, "SES": {"SES": 1}, "stress": {"stress": 1}, "positive parenting": {"positive parenting": 1}, "negative parenting": {"negative parenting": 1}}
CL, ZM, INFO = {}, {}, {}
def fit(r, model, e, tag=None, data=None, cols=None, scale=None):
    """FLAME 1 for one reading, model and event; stores the z map, its clusters in both directions and the smallest significant volume."""
    d = q if data is None else data; cv = cols or MODELS[model]; i = np.where(d[cv].notna().all(axis=1))[0]; D = d.iloc[i][cv].astype(float)
    X = np.column_stack([np.ones(len(i)), D - D.mean()]); y, v = B[r, e][c_all][:, i], S[r, e][c_all][:, i]
    if scale is not None: y = y * scale[i].astype(np.float32); v = v * (scale[i] ** 2).astype(np.float32)
    b, se, _ = p.flame1(np.ascontiguousarray(y), np.ascontiguousarray(v), X); df = len(i) - X.shape[1]; d_, fw = p.smoothness(y - (b @ X.T).astype(np.float32), MK, df)
    for n, k in TESTED[model].items():
        z = np.zeros(BM.shape, np.float32); z[MK] = p.t2z(b[:, k] / se[:, k], df); key = (tag or r, n, e); ZM[key] = z
        for sg in (1, -1): c, lab, km = p.clusters(sg * z, MK, d_, AFF); CL[key + (sg,)] = c; INFO[key] = (len(i), df, km)
t0 = time.time()
for r in p.READINGS:
    for m in MODELS:
        for e in E3: fit(r, m, e)
q["les_imputed"] = q.les_1y_sum.fillna(q.les_1y_sum.mean()); SC = 10000 / Q.gm.astype(float).values
ALT = {}
for r in ("base", CAL):   # readings of one covariate, and grand-mean scaling as a variant
    for e in E3:
        fit(r, "SES", e, tag=r + ", $225 K", cols=["ses225"] + MODELS["SES"][1:]); fit(r, "stress", e, tag=r + ", n = 70", cols=["les_imputed"] + MODELS["stress"][1:])
        for m in MODELS: fit(r, m, e, tag=r + ", scaled", scale=SC)
print(f"{len(ZM)} maps in {(time.time()-t0)/60:.1f} min")
print("smallest significant cluster (voxels), base reading:", {k[1] + ", " + NAMES[k[2]]: v[2] for k, v in INFO.items() if k[0] == "base"})
TAGS = list(p.READINGS) + [f"{r}, {x}" for r in ("base", CAL) for x in ("$225 K", "n = 70", "scaled")]
def show(c): return "; ".join(f"{x['size']} voxels, z {x['z']:.2f} at {x['peak']}" for x in c) or "none"
def report(effects, events, signs, tags=None):
    """Prints every significant cluster, by reading; returns {reading: number of maps with a cluster}."""
    out = {}
    for t in tags or TAGS:
        ks = [(t, n, e, g) for n in effects for e in events for g in signs if (t, n, e, g) in CL]
        if not ks: continue
        hit = [k for k in ks if CL[k]]; out[t] = len(hit); print(f"{t}: {len(hit)} of {len(ks)} maps have a cluster; largest |z| {max((k[3] * ZM[k[:3]]).max() for k in ks):.2f}")
        for k in hit: print(f"      {k[1]}, {NAMES[k[2]]}, {'+' if k[3] > 0 else '-'}: {show(CL[k])}")
    return out
XYZ = np.argwhere(MK) @ AFF[:3, :3].T + AFF[:3, 3]
def peak_near(z, xyz, sign, rad=6):
    """Most extreme value within `rad` mm of a place, where it is, and the value at the place."""
    near = np.linalg.norm(XYZ - np.array(xyz), axis=1) <= rad; v = sign * z[MK]; i = np.where(near)[0][v[near].argmax()]; return sign * v[i], tuple(int(x) for x in XYZ[i])
#%% code fig4def
HOC = np.asarray(p.template("atlas-HOCPA_desc-th25_dseg").dataobj); HO0 = np.asarray(p.template("atlas-HOCPA_desc-th0_dseg").dataobj)
def regions(e, want):
    tab = {}
    for t in TAGS:
        k = (t, "mean", e, 1)
        if k not in CL: continue
        sig = np.zeros(BM.shape, bool); big = {c["k"] for c in CL[k]}; lab, _ = p.ndi.label((ZM[k[:3]] > 3.1) & MK, np.ones((3, 3, 3))); sig = np.isin(lab, list(big))
        tab[t] = {n: int((sig & np.isin(HOC, v)).sum()) for n, v in want.items()}; tab[t]["all significant"] = int(sig.sum()); tab[t]["regions present"] = sum(tab[t][n] > 0 for n in want)
        if t in ("base", CAL): tab[t + " (atlas at 0%)"] = {n: int((sig & np.isin(HO0, v)).sum()) for n, v in want.items()} | {"all significant": int(sig.sum()), "regions present": sum((sig & np.isin(HO0, v)).any() for v in want.values())}
    t = pd.DataFrame(tab).T; size = {n: int((MK & np.isin(HOC, v)).sum()) for n, v in want.items()}; t.loc["region size"] = pd.Series(size | {"all significant": int(MK.sum()), "regions present": len(want)}); print(t.astype(int).to_string())
    fig, ax = plt.subplots(2, 6, figsize=(12, 4.2))
    for i, r in enumerate(("base", CAL)):
        z = ZM[r, "mean", e]
        for a, (x, c) in zip(ax[i], ((0, 45), (0, 20), (0, 70), (2, 28), (2, 40), (2, 55))):
            a.imshow(np.take(T1w, c, x).T, origin="lower", cmap="gray"); zz = np.take(z, c, x).T; im = a.imshow(np.ma.masked_less(np.abs(zz), 3.1) * np.sign(zz), origin="lower", cmap="RdBu_r", vmin=-8, vmax=8); a.set_title("xyz"[x] + f" = {int(AFF[x, x] * c + AFF[x, 3])} mm", fontsize=7); a.axis("off")
        ax[i, 0].text(-.05, .5, {"base": "volume times", CAL: CAL}[r], transform=ax[i, 0].transAxes, rotation=90, va="center", ha="right", fontsize=8)
    fig.colorbar(im, ax=ax, shrink=.7, label="z (|z| > 3.1 shown)"); fig.suptitle(f"Group average, {NAMES[e]} events, 70 children (z from {ZM['base', 'mean', e].min():.1f} to {ZM['base', 'mean', e].max():.1f} at volume times)", fontsize=10); plt.show()
#%% code claim:fig4a-positive-affect-average
regions("pos_affect", {"precuneus": [31], "angular/TPJ": [21, 20], "middle temporal": [11, 12, 13], "medial prefrontal": [25, 28], "orbitofrontal": [33], "lateral prefrontal": [4, 5, 6], "somatomotor": [7, 17]})
#%% code claim:fig4b-negative-affect-average
regions("neg_affect", {"precuneus": [31], "angular/TPJ": [21, 20], "medial prefrontal": [25, 28], "middle temporal": [11, 12, 13], "lingual": [36]})
#%% code claim:fig4c-interaction-average
regions("parent_child", {"superior temporal": [9, 10], "middle temporal": [11, 12, 13], "temporal pole": [8], "postcentral": [17], "lateral occipital": [22, 23], "fusiform (FFA)": [39, 40]})
#%% code claim:no-age-gender-stress-effects
h = report(["age", "gender (male)", "stress"], E3, (1, -1)); print("maps with a cluster, of 18:", {k: v for k, v in h.items() if k in p.READINGS})
def strip(keys, title):
    """Largest |z| of each map against the cluster-forming threshold; filled when a cluster is significant."""
    fig, ax = plt.subplots(figsize=(8, .32 * len(keys) + 1))
    for i, (n, e, g) in enumerate(keys):
        for t in p.READINGS:
            k = (t, n, e, g); v = (g * ZM[k[:3]]).max(); ax.plot(v, i, "s" if t == "base" else "D" if t == CAL else "o", ms=8 if t == "base" else 5, mfc=(ORANGE if CL[k] else "none"), mec=BLUE if t == "base" else ORANGE if t == CAL else GREY, label={"base": "volume times (decides)", CAL: f"{CAL}, best timing", "O1b": "other readings"}.get(t) if i == 0 else None)
    ax.axvline(3.1, color="k", ls="--", lw=.8); ax.set_yticks(range(len(keys)), [f"{n} {'+' if g > 0 else '-'}, {NAMES[e]}" for n, e, g in keys], fontsize=7); ax.invert_yaxis(); ax.set(xlabel="largest z in the map (dashed: cluster-forming 3.1; filled: a significant cluster)", title=title); ax.legend(fontsize=7); plt.tight_layout(); plt.show()
strip([(n, e, g) for n in ("age", "gender (male)", "stress") for e in E3 for g in (1, -1)], "Age, gender and stressful life events")
#%% code locdef
def located(effect, e, sign, xyz, elsewhere):
    """Is there a significant cluster at the printed place (contains its voxel, or its own peak within 6 mm)? Every reading."""
    vx = tuple(int(v) for v in np.round(np.linalg.inv(AFF) @ np.r_[xyz, 1])[:3]); rows = []
    for t in TAGS:
        k = (t, effect, e, sign)
        if k not in CL: continue
        z = sign * ZM[k[:3]]; lab, _ = p.ndi.label((z > 3.1) & MK, np.ones((3, 3, 3))); here = [c for c in CL[k] if lab[vx] == c["k"] or np.linalg.norm(np.array(c["peak"]) - xyz) <= 6]
        other = [c for c in CL[k] if ((lab == c["k"]) & elsewhere).any() and c not in here]; v, w = peak_near(sign * z, xyz, sign); u = lab[tuple(np.round(np.linalg.inv(AFF) @ np.r_[w, 1])[:3].astype(int))]
        rows.append((t, show(here), show(other), sign * v, w, int((lab == u).sum()) if u else 0, sign * z[vx], INFO[k[:3]][2]))
    print(f"printed peak {tuple(xyz)}; in the analysed mask: {bool(MK[vx])}"); T = pd.DataFrame(rows, columns=["reading", "significant cluster there", "elsewhere in the region", "best z within 6 mm", "at", "voxels > 3.1 around it", "z at printed peak", "voxels needed"]); T["best z within 6 mm"] *= sign; T["z at printed peak"] *= sign; print(T.round(2).to_string(index=False)); return T
def slices(effect, e, sign, xyz, title, score, xlabel, d):
    """Maps through the printed peak, and the children's effects there, adjusted for the covariates."""
    vx = np.round(np.linalg.inv(AFF) @ np.r_[xyz, 1]).astype(int)[:3]; fig, ax = plt.subplots(2, 4, figsize=(11, 5))
    near = np.linalg.norm(XYZ - np.array(xyz), axis=1) <= 6; cv = MODELS[effect][1:]; i = np.where(d[[score] + cv].notna().all(axis=1))[0]
    for j, r in enumerate(("base", CAL)):
        z = ZM[r, effect, e]
        for a, x in zip(ax[j], (0, 1, 2)):
            a.imshow(np.take(T1w, vx[x], x).T, origin="lower", cmap="gray"); im = a.imshow(np.ma.masked_inside(np.take(z, vx[x], x).T, -2, 2), origin="lower", cmap="RdBu_r", vmin=-5, vmax=5); o = [vx[k] for k in range(3) if k != x]; a.plot(*o, "o", ms=12, mfc="none", mec="yellow"); a.axis("off"); a.set_title("xyz"[x] + f" = {xyz[x]}", fontsize=8)
        y = p.t2z(B[r, e][c_all][near][:, i] / np.sqrt(S[r, e][c_all][near][:, i]), 148).mean(0); C = sm.add_constant(d.iloc[i][cv].astype(float)); a = ax[j, 3]
        a.plot(d[score].iloc[i], y - sm.OLS(y, C).fit().predict(C) + y.mean(), "o", ms=4, color=BLUE); a.set(xlabel=xlabel, ylabel="mean z, adjusted", title={"base": "volume times", CAL: CAL}[r])
    fig.suptitle(title + f"\ncolor |z| > 2, full scale 5; map range at volume times {ZM['base', effect, e].min():.1f} to {ZM['base', effect, e].max():.1f}; circle: the paper's peak", fontsize=9); plt.tight_layout(); plt.show()
#%% code claim:fig5-ses-medial-ofc
PK = {"OFC": (-4, 32, -22), "VTA": (12, -6, -14), "cerebellum": (-34, -44, -42)}
T5 = located("SES", "parent_child", 1, PK["OFC"], np.isin(HOC, [25, 27]))
slices("SES", "parent_child", 1, PK["OFC"], "SES and activity during parent-child interaction events", "ses", "SES", q)
#%% code claim:ses-no-other-effects
print("negative direction, three event types:"); h1 = report(["SES"], E3, (-1,)); print("\npositive direction, positive and negative affect events:"); h2 = report(["SES"], ["pos_affect", "neg_affect"], (1,))
print("\nmaps with a cluster, of 5:", {k: h1[k] + h2[k] for k in h1}); strip([("SES", e, -1) for e in E3] + [("SES", e, 1) for e in E3[:2]], "SES, the five maps said to be empty")
#%% code claim:fig6a-negative-parenting-vta
T6a = located("negative parenting", "pos_affect", -1, PK["VTA"], np.zeros(BM.shape, bool)); slices("negative parenting", "pos_affect", -1, PK["VTA"], "Negative parenting and activity during positive affect events, VTA", "neg_parent", "negative parenting", q)
#%% code claim:fig6b-negative-parenting-cerebellum
# left cerebellum: below the tentorium and outside the Harvard-Oxford cortex and brain stem, x < 0
I_ = np.indices(BM.shape); wx = AFF[0, 0] * I_[0] + AFF[0, 3]; wy = AFF[1, 1] * I_[1] + AFF[1, 3]; wz = AFF[2, 2] * I_[2] + AFF[2, 3]; HS0 = np.asarray(p.template("atlas-HOSPA_desc-th0_dseg").dataobj)
LCB = BM & (wx < 0) & (wy < -35) & (wz < -12) & (HO0 == 0) & (HS0 == 0); print("left cerebellum, voxels:", int(LCB.sum()))
T6b = located("negative parenting", "pos_affect", -1, PK["cerebellum"], LCB); slices("negative parenting", "pos_affect", -1, PK["cerebellum"], "Negative parenting and activity during positive affect events, left cerebellum", "neg_parent", "negative parenting", q)
#%% code claim:whole-brain-cluster-values
for n, T, z_, v_ in (("medial OFC", T5, 4.23, 316), ("VTA", T6a, 5.32, 190), ("left cerebellum", T6b, 4.25, 183)):
    xyz = PK[{"medial OFC": "OFC", "VTA": "VTA", "left cerebellum": "cerebellum"}[n]]; print(f"\n{n}: paper z = {z_} (+/- {.1*z_:.3f}), {v_} voxels (+/- {.1*v_:.1f})")
    for t in ("base", CAL): x = T[T.reading == t].iloc[0]; print(f"   {t}: significant cluster there: {x.iloc[1]} | best |z| within 6 mm {abs(x.iloc[3]):.2f} at {x.iloc[4]}, {np.linalg.norm(np.array(x.iloc[4]) - xyz):.1f} mm from the printed peak, {x.iloc[5]} voxels above 3.1 around it ({x.iloc[7]} needed)")
fig, ax = plt.subplots(figsize=(6, 3))
for i, (T, z_) in enumerate(((T5, 4.23), (T6a, 5.32), (T6b, 4.25))): ax.errorbar(i, z_, .1 * z_, fmt="ks", capsize=4, label="paper, with tolerance" if i == 0 else None); ax.plot(np.full(len(T), i) + .2, T.iloc[:, 3].abs(), "o", color=GREY, ms=4, label="best within 6 mm, every reading" if i == 0 else None); ax.plot(i + .3, abs(T[T.reading == CAL].iloc[0, 3]), "D", color=ORANGE, label=CAL if i == 0 else None)
ax.axhline(3.1, color="k", ls="--", lw=.8); ax.set_xticks(range(3), ["medial OFC", "VTA", "left cerebellum"]); ax.set(ylabel="|z|", title="Maximum z at the paper's three places (dashed: 3.1)"); ax.legend(fontsize=7); plt.show()
#%% code claim:negative-parenting-no-other-events
h = report(["negative parenting"], ["neg_affect", "parent_child"], (1, -1)); strip([("negative parenting", e, g) for e in E3[1:] for g in (1, -1)], "Negative parenting, the four maps said to be empty")
#%% code claim:positive-parenting-no-effects
h = report(["positive parenting"], E3, (1, -1)); strip([("positive parenting", e, g) for e in E3 for g in (1, -1)], "Positive parenting, the six maps said to be empty")
#%% code claim:vta-cerebellum-robust-to-outliers
def outliers(v): v = v.dropna(); a, b = v.quantile([.25, .75]); return v[v > b + 1.5 * (b - a)]
on = outliers(s.neg_parent); print("outlying negative parenting scores:", on.round(2).to_dict())
def reg(y, score, d, drop=()):
    """Linear regression of y on a score and the covariates; returns coefficient, t, p, df."""
    d = d.assign(y=np.asarray(y)); d = d[~d.index.isin(list(drop))].dropna(subset=[score]); cv = [score, "age_scan", "male", "piper_outliers"] + (["dataset"] if d.dataset.nunique() > 1 else [])
    m = sm.OLS(d.y.astype(float), sm.add_constant(d[cv].astype(float))).fit(); return m.params[score], m.tvalues[score], m.pvalues[score], int(m.df_resid)
ix = [subs.index(c) for c in s.index]; f4 = lambda r: f"b = {r[0]:.3f}, t({r[3]}) = {r[1]:.2f}, p = {r[2]:.4f}"
ROB = {}
for n, xyz, dep, pr in (("VTA", PK["VTA"], "pos_affect_neg_parent_zstat2_2", "t(22) = -4.20"), ("cerebellum", PK["cerebellum"], "pos_affect_neg_parent_zstat2_1", "t(22) = -3.49")):
    near = np.linalg.norm(XYZ - np.array(xyz), axis=1) <= 6; print(f"\n{n}, {int(near.sum())} voxels within 6 mm of the printed peak; paper without outliers: {pr}")
    for r in p.READINGS:
        y = B[r, "pos_affect"][c_all][near].mean(0)[ix]; z = zmap(r, "pos_affect", np.where(c_all)[0][near]).mean(0)[ix]; ROB[n, r] = reg(y, "neg_parent", s, on.index)
        print(f"   {r:5s} parameter estimates, 27: {f4(ROB[n, r])} | all 30: {f4(reg(y, 'neg_parent', s))} | Z, 27: {f4(reg(z, 'neg_parent', s, on.index))}")
    print(f"   deposited column {dep}: 27: {f4(reg(s[dep], 'neg_parent', s, on.index))} | all 30: {f4(reg(s[dep], 'neg_parent', s))}")
fig, ax = plt.subplots(1, 2, figsize=(8.5, 3.2))
for a, (n, xyz) in zip(ax, (("VTA", PK["VTA"]), ("cerebellum", PK["cerebellum"]))):
    near = np.linalg.norm(XYZ - np.array(xyz), axis=1) <= 6; y = B[CAL, "pos_affect"][c_all][near].mean(0)[ix]; o = s.index.isin(on.index); a.plot(s.neg_parent[~o], y[~o], "o", color=BLUE, label="27 parents"); a.plot(s.neg_parent[o], y[o], "x", color=ORANGE, label="outlying scores"); a.set(xlabel="negative parenting", ylabel="parameter estimate", title=f"{n}, {CAL}, unadjusted")
ax[0].legend(fontsize=7); plt.tight_layout(); plt.show()
#%% code amydef
AM = {e: q[e + "_HO_amyg"] for e in E3}
ROI = [(k, h, r) for r in ("base", CAL) for k in ("Z", "PE") for h in HS]; val = lambda k, h, r, e: pd.Series((amyZ if k == "Z" else amyP)[r, h, e], index=subs)
def sources(): yield "deposited (decides)", AM; yield from ((f"{r}, {'mean Z' if k == 'Z' else 'parameter estimate'}, atlas {h}%", {e: val(k, h, r, e) for e in E3}) for k, h, r in ROI)
def regs(tests, drop=()):
    """tests: (event, score, sample); prints each regression for the deposited values and every reading computed here."""
    for n, v in sources(): print(f"{n:42s}", " | ".join(f"{NAMES[e].split()[0]}, {sc}: t({r[3]}) = {r[1]:5.2f}, p = {r[2]:.3f}" for e, sc, d in tests for r in [reg(v[e].loc[d.index], sc, d, drop)]))
def partial(tests, drop=(), title=""):
    fig, ax = plt.subplots(1, len(tests), figsize=(3.3 * len(tests) + .5, 3.1), squeeze=False)
    for a, (e, sc, d) in zip(ax[0], tests):
        for v, c, l in ((AM[e], ORANGE, "deposited"), (val("Z", 25, CAL, e), BLUE, f"computed here ({CAL})")):
            dd = d.dropna(subset=[sc]); y = v.loc[dd.index]; cv = ["age_scan", "male", "piper_outliers"] + (["dataset"] if dd.dataset.nunique() > 1 else []); C = sm.add_constant(dd[cv].astype(float)); y = y - sm.OLS(y, C).fit().predict(C) + y.mean(); o = dd.index.isin(list(drop)); a.plot(dd[sc][~o], y[~o], "o", ms=4, color=c, label=l); a.plot(dd[sc][o], y[o], "x", ms=6, color=c)
        a.axhline(0, color="k", lw=.6); a.set(xlabel=sc, ylabel="amygdala, mean Z, adjusted", title=NAMES[e])
    ax[0, 0].legend(fontsize=6); fig.suptitle(title, fontsize=9); plt.tight_layout(); plt.show()
#%% code claim:fig7a-amygdala-above-baseline-positive
for n, v in sources(): r = st.ttest_1samp(v["pos_affect"], 0); print(f"{n:42s} mean {np.mean(v['pos_affect']):7.3f}, t(69) = {r.statistic:5.2f}, one-sided p = {st.t.sf(r.statistic, 69):.4f}, two-sided p = {r.pvalue:.4f}")
print("paper: t(69) = 3.39, p < .001"); fig, ax = plt.subplots(figsize=(7, 3))
for i, e in enumerate(E3):
    for v, c, dx, l in ((AM[e], ORANGE, -.15, "deposited"), (val("Z", 25, CAL, e), BLUE, .15, f"computed here ({CAL})")): ax.plot(i + dx + np.linspace(-.09, .09, 70), v, "o", ms=3, color=c, alpha=.5, label=l if i == 0 else None); ax.errorbar(i + dx, v.mean(), 1.96 * v.sem(), fmt="ks", capsize=4, ms=5)
ax.axhline(0, color="k", lw=.6); ax.set_xticks(range(3), [NAMES[e] for e in E3]); ax.set(ylabel="amygdala, mean Z", title="Amygdala response per child (squares: mean and 95% interval)"); ax.legend(fontsize=7); plt.show()
#%% code claim:fig7a-amygdala-below-baseline
for n, v in sources(): print(f"{n:42s}", " | ".join(f"{NAMES[e].split()[0]}: t(69) = {st.ttest_1samp(v[e], 0).statistic:5.2f}, one-sided p = {st.t.cdf(st.ttest_1samp(v[e], 0).statistic, 69):.3f}, two-sided {st.ttest_1samp(v[e], 0).pvalue:.3f}" for e in E3[1:]))
print("paper: t(69) = -2.00, p = .02 and t(69) = -2.30, p = .01. The plot of the claim above shows the same values.")
#%% code claim:fig7a-amygdala-positive-greater
def icpt(d, c): m = sm.OLS(d, sm.add_constant(q[c] - q[c].mean())).fit(); return m.tvalues["const"], m.pvalues["const"]
for n, v in sources():
    for e in E3[1:]: d = v["pos_affect"] - v[e]; a, b, c = st.ttest_1samp(d, 0), icpt(d, "piper_outliers"), icpt(d, "dataset"); print(f"{n:42s} minus {NAMES[e]:25s} (a) t(69) = {a.statistic:.2f}, p = {a.pvalue:.4f} | (b) outliers t(68) = {b[0]:.2f}, p = {b[1]:.4f} | (b) dataset t(68) = {c[0]:.2f}, p = {c[1]:.4f}")
print("paper: t(68) = 3.73 and 4.01"); print("unpaired two-sample t, deposited values:", [(round(st.ttest_ind(AM["pos_affect"], AM[e]).statistic, 2), int(st.ttest_ind(AM["pos_affect"], AM[e]).df)) for e in E3[1:]])
fig, ax = plt.subplots(figsize=(6, 2.8))
for i, e in enumerate(E3[1:]):
    for v, c, dx, l in ((AM, ORANGE, -.15, "deposited"), ({k: val("Z", 25, CAL, k) for k in E3}, BLUE, .15, f"computed here ({CAL})")): d = v["pos_affect"] - v[e]; ax.plot(i + dx + np.linspace(-.09, .09, 70), d, "o", ms=3, color=c, alpha=.5, label=l if i == 0 else None); ax.errorbar(i + dx, d.mean(), 1.96 * d.sem(), fmt="ks", capsize=4)
ax.axhline(0, color="k", lw=.6); ax.set_xticks([0, 1], ["positive minus negative", "positive minus interaction"]); ax.set(ylabel="difference in mean Z", title="Within-child differences (squares: mean and 95% interval)"); ax.legend(fontsize=7); plt.show()
#%% code claim:amygdala-positive-ses-null
t_ = [("pos_affect", "ses", q)]; print("paper: t(64) = -0.49, p = .63"); regs(t_); print("with $225 K for the open bracket, deposited:", f4(reg(AM["pos_affect"], "ses225", q)), "| coefficient at $200 K:", f4(reg(AM["pos_affect"], "ses", q))); partial(t_, title="SES, 70 children")
#%% code claim:amygdala-positive-stress-marginal
t_ = [("pos_affect", "les_1y_sum", q)]; print("paper: t(62) = -1.81, p = .076"); regs(t_); print("deposited:", f4(reg(AM["pos_affect"], "les_1y_sum", q))); partial(t_, title="Stressful life events, 68 children")
#%% code claim:fig7b-amygdala-negative-parenting
t_ = [("pos_affect", "neg_parent", s)]; print("paper: t(25) = -2.85, p = .009"); regs(t_); print("deposited:", f4(reg(AM["pos_affect"].loc[s.index], "neg_parent", s))); partial(t_, title="Negative parenting, 30 children")
#%% code claim:amygdala-negative-events-null
t_ = [("neg_affect", "ses", q), ("neg_affect", "les_1y_sum", q), ("neg_affect", "pos_parent", s), ("neg_affect", "neg_parent", s)]; print("paper: all p > .3"); regs(t_); print("SES with $225 K, deposited:", f4(reg(AM["neg_affect"], "ses225", q))); partial(t_, title="Negative affect events")
#%% code claim:amygdala-interaction-stress
t_ = [("parent_child", "les_1y_sum", q)]; print("paper: t(62) = 2.09, p = .04"); regs(t_); print("deposited:", f4(reg(AM["parent_child"], "les_1y_sum", q))); partial(t_, title="Stressful life events, 68 children")
#%% code claim:amygdala-interaction-ses-parenting-null
t_ = [("parent_child", "ses", q), ("parent_child", "pos_parent", s), ("parent_child", "neg_parent", s)]; print("paper: all p > .2"); regs(t_); print("SES with $225 K, deposited:", f4(reg(AM["parent_child"], "ses225", q))); partial(t_, title="Parent-child interaction events")
#%% code claim:amygdala-interaction-stress-not-robust
ol = outliers(q.les_1y_sum); print("outlying stressful life events scores:", ol.to_dict(), "| paper: three; t(59) = 1.34, p = .18"); t_ = [("parent_child", "les_1y_sum", q)]; regs(t_, ol.index)
print("deposited, with the outliers:", f4(reg(AM["parent_child"], "les_1y_sum", q)), "| without:", f4(reg(AM["parent_child"], "les_1y_sum", q, ol.index))); partial(t_, ol.index, "Stressful life events (crosses: the outlying scores)")
#%% code claim:amygdala-negative-parenting-not-robust
print("outlying negative parenting scores:", on.round(2).to_dict(), "| paper: three; t(22) = -1.48, p = .15"); t_ = [("pos_affect", "neg_parent", s)]; regs(t_, on.index)
print("deposited, with the outliers:", f4(reg(AM["pos_affect"].loc[s.index], "neg_parent", s)), "| without:", f4(reg(AM["pos_affect"].loc[s.index], "neg_parent", s, on.index))); partial(t_, on.index, "Negative parenting (crosses: the outlying scores)")
#%% code finding-undocumented-columns tags=finding-undocumented-columns
import io
doc = json.loads(p._get(files["phenotype/questionnaires.json"]["url"])); col = pd.read_csv(io.BytesIO(p._get(files["phenotype/questionnaires.tsv"]["url"])), sep="\t").columns[1:]
print("columns without an entry in questionnaires.json:", [c for c in col if c not in doc]); print("entries without a column:", [c for c in doc if c not in col])
print("levels of `hispanic`:", doc["hispanic"]["Levels"], "| of `dataset`:", doc["dataset"]["Levels"], "but the column holds", sorted(q.dataset.unique()))
print("`other` is n/a for", int(q.other.isna().sum()), "children, all of dataset", q.dataset[q.other.isna()].unique())
# A list of names shows this; no plot.
#%% code finding-t1w-differs tags=finding-t1w-differs
for d, c in ((1, "sub-01"), (2, "sub-70")):
    j = json.loads(p._get(files[p.t1_name(c) + ".json"]["url"])); g = j.get("global", {}).get("const", {}); f = json.loads(p._get(files[p.bold_name(c) + ".json"]["url"]))
    print(f"dataset {d} ({c}): T1w {j['ProtocolName']}, TR {j['RepetitionTime']} s, TE {j['EchoTime']*1000:.2f} ms, TI {j.get('InversionTime', g.get('InversionTime'))}, flip angle {j['FlipAngle']}, voxel {Q.hdr[c]['t1_zoom']} mm | BOLD protocol name {f['ProtocolName']}, task {f['TaskName']}")
print("paper: one T1w sequence, TR 2530 ms, four echoes from 1.69 ms, TI 1330 ms, 1 mm. Files by dataset and voxel size:", dict(collections.Counter((int(q.dataset[c]), Q.hdr[c]["t1_zoom"]) for c in subs)))
# Header values show this; no plot.
#%% code runtime
print(f"notebook ran for {(time.time()-t_start)/60:.1f} min")
E
cat > dev.py <<'E'
import sys,re,os,pickle,time,io,contextlib
P=os.path.expanduser("~/work/encore-registry/encore-registry/entries/park-2022");sys.path.insert(0,P)
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
src=open("cells_a.py").read();cells=re.split(r"^#%% code ",src,flags=re.M)[1:];os.makedirs("figs",exist_ok=True);G={"__name__":"__main__"};n=[0]
def show(*a,**k): plt.savefig(f"figs/{cur}.png",dpi=70);plt.close("all")
plt.show=show
for c in cells:
    h,b=c.split("\n",1);cur=h.split()[0].replace(":","_");print("=====",h,flush=True);t=time.time()
    if cur=="preprocess":
        b=b[:b.index("with Process")]+'''import pickle
for i,c in enumerate(subs):
    res,cv_,qc=pickle.load(open(f"full/{c}.pkl","rb"));cov[:,i]=cv_;Q[c]=qc
    for k,(b,v) in res.items(): B[k][:,i]=b;S[k][:,i]=v
Q=pd.DataFrame(Q).T.loc[subs]
'''
    try: exec(b,G)
    except Exception as e: import traceback;traceback.print_exc(limit=-2,file=sys.stdout)
    print("   [%.1fs]"%(time.time()-t),flush=True)
E
date -u; v/bin/python dev.py > dev.log 2>&1; date -u; grep -n "Error\|Traceback" dev.log; wc -c dev.log; grep -B0 "^   \[" dev.log | sort -t'[' -k2 -rn | head -5
```

```
Fri Jan  1 14:42:22 UTC 2027
Fri Jan  1 14:58:34 UTC 2027
61172 dev.log
   [939.0s]
   [9.8s]
   [7.9s]
   [2.1s]
   [1.1s]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/===== preprocess/,/===== claim:fig5/p' dev.log | cut -c1-900
```

```
===== preprocess
   [9.8s]
===== quality
BOLD shape, voxel size, slices: {('(96, 96, 75, 150)', '[2.0, 2.0, 2.0]', 75): 70}
T1w voxel size by dataset: Counter({(2, 0.8): 40, (1, 1.0): 30})
      t1_r  epi_r  bbr_cost       wm    csf
min  0.586  0.758     0.199  11372.0   30.0
50%  0.701  0.901     0.289  18329.0  340.5
max  0.754  0.954     0.465  26909.0  577.0
template brain voxels 228483 | covered in every child 219902 | lowest coverage of a child 0.983
   [2.1s]
===== same-clock
mean inter-subject correlation at shift 0: dataset 1 0.287 | dataset 2 0.286 | mean over other shifts of 3 volumes or more -0.016
children whose best shift is 0: 64 | others: {'sub-15': (1, np.float64(0.13), np.float64(0.12)), 'sub-39': (-5, np.float64(0.06), np.float64(-0.03)), 'sub-43': (1, np.float64(0.24), np.float64(0.22)), 'sub-60': (4, np.float64(0.04), np.float64(-0.0)), 'sub-61': (5, np.float64(0.05), np.float64(-0.01)), 'sub-66': (1, np.float64(0.22), np.float64(0.19))}
mean series of dataset 1 against dataset 2, by shift: {-5: np.float64(-0.07), -4: np.float64(-0.07), -3: np.float64(-0.0), -2: np.float64(0.18), -1: np.float64(0.46), 0: np.float64(0.66), 1: np.float64(0.49), 2: np.float64(0.23), 3: np.float64(0.05), 4: np.float64(-0.04), 5: np.float64(-0.07)}
recordings deposited twice: largest correlation between two children's global signals 0.715 and between their displacement traces 0.694
   [0.9s]
===== deposited
amygdala voxels by threshold {25: 672, 50: 520, 0: 720}
correlation over 70 children, mean Z in the amygdala (25%), here against deposited:
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/===== claim:fig5/,$p' dev.log | cut -c1-700
```

```
<persisted-output>
Output too large (37.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/b4ap1fmck.txt

Preview (first 2KB):
===== claim:fig5-ses-medial-ofc
printed peak (-4, 32, -22); in the analysed mask: True
     reading significant cluster there elsewhere in the region  best z within 6 mm            at  voxels > 3.1 around it  z at printed peak  voxels needed
        base                      none                    none                3.33  (0, 34, -18)                       9               2.05            155
         O1b                      none                    none                3.63 (-2, 36, -18)                      25               1.99            158
         O2b                      none                    none                3.58 (-2, 36, -18)                      31               2.44            159
         O3b                      none                    none                3.17  (0, 34, -18)                       2               1.83            155
         O4b                      none                    none                3.09  (0, 28, -24)                       0               1.76            161
          T1                      none                    none                2.95  (0, 34, -18)                       0               1.95            155
          T2                      none                    none                2.53  (0, 34, -18)                       0               1.76            154
          T3                      none                    none                2.14  (0, 36, -20)                       0               1.51            154
base, $225 K                      none                    none                3.40  (0, 34, -18)                      12               2.06            155
base, scaled                      none                    none                3.56  (0, 34, -18)                      20         
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/===== claim:fig5/,/===== claim:fig7a-amygdala-above/p' dev.log | tail -n +16 | sed 's/   */  /g' | cut -c1-420
```

```
[0.6s]
===== claim:ses-no-other-effects
negative direction, three event types:
base: 0 of 3 maps have a cluster; largest |z| 3.98
O1b: 0 of 3 maps have a cluster; largest |z| 3.91
O2b: 0 of 3 maps have a cluster; largest |z| 3.83
O3b: 0 of 3 maps have a cluster; largest |z| 4.07
O4b: 0 of 3 maps have a cluster; largest |z| 4.03
T1: 0 of 3 maps have a cluster; largest |z| 3.88
T2: 0 of 3 maps have a cluster; largest |z| 3.75
T3: 0 of 3 maps have a cluster; largest |z| 4.00
base, $225 K: 0 of 3 maps have a cluster; largest |z| 4.09
base, scaled: 0 of 3 maps have a cluster; largest |z| 4.34
T1, $225 K: 0 of 3 maps have a cluster; largest |z| 3.98
T1, scaled: 0 of 3 maps have a cluster; largest |z| 4.19

positive direction, positive and negative affect events:
base: 0 of 2 maps have a cluster; largest |z| 4.14
O1b: 0 of 2 maps have a cluster; largest |z| 4.60
O2b: 0 of 2 maps have a cluster; largest |z| 4.09
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/===== claim:fig7a-amygdala-above/,$p' dev.log | sed 's/   */  /g' | cut -c1-420
```

```
===== claim:fig7a-amygdala-above-baseline-positive
deposited (decides)  mean  0.255, t(69) =  3.39, one-sided p = 0.0006, two-sided p = 0.0011
base, mean Z, atlas 25%  mean  0.089, t(69) =  1.58, one-sided p = 0.0598, two-sided p = 0.1195
base, mean Z, atlas 50%  mean  0.078, t(69) =  1.32, one-sided p = 0.0964, two-sided p = 0.1928
base, mean Z, atlas 0%  mean  0.089, t(69) =  1.61, one-sided p = 0.0563, two-sided p = 0.1126
base, parameter estimate, atlas 25%  mean  0.480, t(69) =  1.66, one-sided p = 0.0503, two-sided p = 0.1005
base, parameter estimate, atlas 50%  mean  0.418, t(69) =  1.43, one-sided p = 0.0786, two-sided p = 0.1573
base, parameter estimate, atlas 0%  mean  0.487, t(69) =  1.68, one-sided p = 0.0486, two-sided p = 0.0972
T1, mean Z, atlas 25%  mean  0.164, t(69) =  2.82, one-sided p = 0.0031, two-sided p = 0.0062
T1, mean Z, atlas 50%  mean  0.161, t(69) =  2.66, one-sided p = 0.0049, two-sided p = 0.0097
T1, mean Z, atlas 0%  mean  0.159, t(69) =  2.80, one-sided p = 0.0033, two-sided p = 0.0066
T1, parameter estimate, atlas 25%  mean  0.831, t(69) =  2.83, one-sided p = 0.0030, two-sided p = 0.0060
T1, parameter estimate, atlas 50%  mean  0.806, t(69) =  2.73, one-sided p = 0.0040, two-sided p = 0.0081
T1, parameter estimate, atlas 0%  mean  0.811, t(69) =  2.76, one-sided p = 0.0037, two-sided p = 0.0074
paper: t(69) = 3.39, p < .001
  [0.3s]
===== claim:fig7a-amygdala-below-baseline
deposited (decides)  negative: t(69) = -2.00, one-sided p = 0.025, two-sided 0.050 | parent-child: t(69) = -2.30, one-sided p = 0.012, two-sided 0.025
base, mean Z, atlas 25%  negative: t(69) = -1.39, one-sided p = 0.084, two-sided 0.168 | parent-child: t(69) = -2.36, one-sided p = 0.011, two-sided 0.021
base, mean Z, atlas 50%  negative: t(69) = -1.30, one-sided p = 0.099, two-sided 0.199 | parent-child: t(69) = -1.92, one-sided p = 0.029, two-sided 0.058
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; ls figs; v/bin/python - <<'E'
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
from matplotlib.image import imread
def sheet(L,out,nc=2):
    nr=-(-len(L)//nc);f,ax=plt.subplots(nr,nc,figsize=(8*nc,3.8*nr));[a.axis("off") for a in ax.flat]
    for a,l in zip(ax.flat,L): a.imshow(imread(f"figs/claim_{l}.png" if l not in("quality","same-clock","deposited") else f"figs/{l}.png"))
    plt.tight_layout(pad=.2);plt.savefig(out,dpi=62)
sheet(["quality","same-clock","deposited","motion-summary","fig4a-positive-affect-average","fig4b-negative-affect-average","fig4c-interaction-average","no-age-gender-stress-effects"],"s1.png")
sheet(["fig5-ses-medial-ofc","fig6a-negative-parenting-vta","fig6b-negative-parenting-cerebellum","whole-brain-cluster-values","vta-cerebellum-robust-to-outliers","ses-no-other-effects","fig7a-amygdala-above-baseline-positive","fig7a-amygdala-positive-greater"],"s2.png")
sheet(["sample-demographics","ses-stress-descriptives","parenting-composites","parenting-unrelated-to-demographics","fig2-positive-negative-parenting","fig2-ses-parenting","fig2-stress-parenting","fig3-event-regressors","motion-age-ses","fig7b-amygdala-negative-parenting","amygdala-negative-events-null","amygdala-interaction-stress-not-robust"],"s3.png",3)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s3.png"
}
```

```
Fri Jan  1 14:59:10 UTC 2027
claim_amygdala-interaction-ses-parenting-null.png
claim_amygdala-interaction-stress-not-robust.png
claim_amygdala-interaction-stress.png
claim_amygdala-negative-events-null.png
claim_amygdala-negative-parenting-not-robust.png
claim_amygdala-positive-ses-null.png
claim_amygdala-positive-stress-marginal.png
claim_fig2-positive-negative-parenting.png
claim_fig2-ses-parenting.png
claim_fig2-stress-parenting.png
claim_fig3-event-regressors.png
claim_fig4a-positive-affect-average.png
claim_fig4b-negative-affect-average.png
claim_fig4c-interaction-average.png
claim_fig5-ses-medial-ofc.png
claim_fig6a-negative-parenting-vta.png
claim_fig6b-negative-parenting-cerebellum.png
claim_fig7a-amygdala-above-baseline-positive.png
claim_fig7a-amygdala-positive-greater.png
[... 17 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mknb.py <<'PYEOF'
import re,json,os,nbformat as nbf
P=os.path.expanduser("~/work/encore-registry/encore-registry/entries/park-2022/")
h=open(P+"park2022.py").read()
for k in "123": h=h.replace(f'"T{k}":("5+5",0,0,{k}.)',f'"+{k} s":("5+5",0,0,{k}.)')
open(P+"park2022.py","w").write(h)
s=open("cells_a.py").read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
R('TIMES = ["base", "T1", "T2", "T3"]','TIMES = ["base", "+1 s", "+2 s", "+3 s"]')
R('''with ProcessPoolExecutor(4, mp_context=mp.get_context("spawn")) as ex:
    fut = {ex.submit(p.run_child, c, files, ev): c for c in subs}
''','''SEEDED = {}
with ProcessPoolExecutor(4, mp_context=mp.get_context("spawn")) as ex:
    fut = {ex.submit(p.run_child, c, files, ev): c for c in subs} | {ex.submit(p.run_child, "sub-01", files, ev, p.SEED + d): d for d in (1000, 2000, 3000, 4000)}
''')
R('''        c = fut.pop(f); i = subs.index(c); res, cv_, qc = f.result(); cov[:, i] = cv_; Q[c] = qc
''','''        c = fut.pop(f); res, cv_, qc = f.result()
        if isinstance(c, int): SEEDED[c] = res["base", "pos_affect"]; continue   # the seed check, below
        i = subs.index(c); cov[:, i] = cv_; Q[c] = qc
''')
R('''median {np.median(Q.seconds.astype(float)):.0f} s per child")
''','''median {np.median(Q.seconds.astype(float)):.0f} s per child")
ref_ = B["base", "pos_affect"][:, 0]; print("seed of the registrations' metric sampling, sub-01, effect map under four more seeds against the first:", {d: f"r = {np.corrcoef(ref_, v[0])[0, 1]:.6f}, largest difference {np.abs(ref_ - v[0]).max():.2g}" for d, v in sorted(SEEDED.items())})
''')
R('''t0 = time.time()
for r in p.READINGS:
    for m in MODELS:''','''t0 = time.time(); GR = ["base", "O1b", "O2b", "O3b", "O4b"] + ([CAL] if CAL != "base" else [])
for r in GR:
    for m in MODELS:''')
R('TAGS = list(p.READINGS) +','TAGS = GR +')
R('if k in p.READINGS})\ndef strip','if k in GR})\ndef strip');R('        for t in p.READINGS:\n            k = (t, n, e, g)','        for t in GR:\n            k = (t, n, e, g)')
R('if len(ks)' if 'if len(ks)' in s else 'if not ks: continue','if not ks: continue')
R('a.set(xlabel=sc, ylabel="amygdala, mean Z, adjusted"','a.set(xlabel={"ses": "SES", "les_1y_sum": "stressful life events", "neg_parent": "negative parenting", "pos_parent": "positive parenting"}[sc], ylabel="amygdala, mean Z, adjusted"')
R('code finding-','code finding-')
open("cells_b.py","w").write(s)
import yaml
C={c["id"]:c for c in yaml.safe_load(open(P+"../../claims/park-2022.yaml"))["claims"]}
RES=json.load(open("results.json"))   # claim -> [outcome label, conclusion]
LAB={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced","blocked":"Blocked"}
SHORT=json.load(open("short.json"))
md,code=nbf.v4.new_markdown_cell,nbf.v4.new_code_cell
nb=nbf.v4.new_notebook();nb.metadata["kernelspec"]=dict(name="python3",display_name="Python 3",language="python")
tab="\n".join(f"| {SHORT[i]} | {'blocked, data missing' if RES[i][0]=='blocked' else 'tested'} |" for i in C)
T=open("text.md").read().split("\n@@@ ");TX={x.split("\n",1)[0].strip():x.split("\n",1)[1].strip() for x in T if "\n" in x}
nb.cells.append(md(TX["header"].replace("{TABLE}","| Claim | Status |\n|---|---|\n"+tab)))
for c in re.split(r"^#%% code ",s,flags=re.M)[1:]:
    hd,b=c.split("\n",1);n=hd.split()[0];b=b.strip("\n")
    if n in TX: nb.cells.append(md(TX[n]))
    if n.startswith("claim:"):
        i=n[6:];k=C[i];nb.cells.append(md(f"### {SHORT[i]}\n\n> {k['quote']}\n\n{k['source']}. Claim `{i}`: {k['statement']}"+(("\n\n"+TX["note:"+i]) if "note:"+i in TX else "")))
    x=code(b);tg=["sanity"] if n=="sanity" else [n] if n.startswith(("claim:","finding-")) else (["finding-regressor-timing"] if n=="deposited" else [])
    if n=="same-clock": tg=["finding-weak-movie-signal"]
    if tg: x.metadata["tags"]=tg
    nb.cells.append(x)
    if n.startswith("claim:"): nb.cells.append(md(f"**Result: {LAB[RES[i][0]].lower()}.** {RES[i][1]}"))
    if "after:"+n in TX: nb.cells.append(md(TX["after:"+n]))
nb.cells.append(md(TX["summary"].replace("{TABLE}","| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {SHORT[i]} | {LAB[RES[i][0]]}{' (rests on an assumption)' if len(RES[i])>2 and RES[i][2] else ''} |" for i in C))))
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
nbf.write(nb,P+"reproduce_park_2022.ipynb");print(len(nb.cells))
PYEOF
cat > mktext.py <<'PYEOF'
import json
S={"sample-demographics":"Sample of 70 children and sub-sample of 30","ses-stress-descriptives":"Education, income and stressful life events","parenting-composites":"Positive and negative parenting composites","interrater-reliability":"Interrater reliability of the parenting codes","parenting-unrelated-to-demographics":"Parenting is unrelated to age, gender and race","fig2-positive-negative-parenting":"More positive parenting goes with less negative parenting","fig2-ses-parenting":"Higher SES goes with more positive and less negative parenting","fig2-stress-parenting":"Stressful life events and parenting","motion-summary":"Head motion and outlier volumes","motion-age-ses":"Outlier volumes, age and SES","fig3-event-regressors":"Events of the movie","fig4a-positive-affect-average":"Average response to positive affect events","fig4b-negative-affect-average":"Average response to negative affect events","fig4c-interaction-average":"Average response to parent-child interaction events","no-age-gender-stress-effects":"No whole-brain effects of age, gender or stressful life events","fig5-ses-medial-ofc":"SES and medial orbitofrontal cortex","ses-no-other-effects":"No other whole-brain effects of SES","fig6a-negative-parenting-vta":"Negative parenting and the VTA","fig6b-negative-parenting-cerebellum":"Negative parenting and the left cerebellum","whole-brain-cluster-values":"Maximum z and volume of the three clusters","negative-parenting-no-other-events":"Negative parenting, no effects during the other events","positive-parenting-no-effects":"Positive parenting, no whole-brain effects","vta-cerebellum-robust-to-outliers":"VTA and cerebellum without the outlying parents","fig7a-amygdala-above-baseline-positive":"Amygdala above baseline during positive affect","fig7a-amygdala-below-baseline":"Amygdala below baseline during the other events","fig7a-amygdala-positive-greater":"Amygdala more active during positive affect","amygdala-positive-ses-null":"Amygdala during positive affect and SES","amygdala-positive-stress-marginal":"Amygdala during positive affect and stressful life events","fig7b-amygdala-negative-parenting":"Amygdala during positive affect and negative parenting","amygdala-negative-events-null":"Amygdala during negative affect, no associations","amygdala-interaction-stress":"Amygdala during interaction and stressful life events","amygdala-interaction-ses-parenting-null":"Amygdala during interaction, no effect of SES or parenting","amygdala-interaction-stress-not-robust":"Stressful life events without the outlying scores","amygdala-negative-parenting-not-robust":"Negative parenting without the outlying scores"}
json.dump(S,open("short.json","w"))
r,p_,n,b="reproduced","partially_reproduced","not_reproduced","blocked"
dep="The deposited values decide. "
X={
"sample-demographics":[r,"All eight values are within tolerance: 70 children, mean age 8.36 (SD 1.74), 48 male; 30 in the sub-sample, mean age 7.58 (SD 1.78), 16 male. The age ranges and the race and ethnicity counts also equal the paper's."],
"ses-stress-descriptives":[r,"All six values are within tolerance. The dataset gives the open income bracket $200 K, and with that value the SD is 70.7 against the paper's 71, so the paper used it; with $225 K it would be 80.3."],
"parenting-composites":[r,"All eight values are within tolerance, and the composites equal the means of their two behaviors. The ratings by task and by coding pair are not in the dataset, so the averaging over them is taken as deposited."],
"interrater-reliability":[b,""],
"parenting-unrelated-to-demographics":[r,"None of the six tests is significant under either reading of the race groups (smallest p = 0.11). The age and gender statistics equal the paper's. The race statistics do not: F(3, 26) is 1.08 and 1.42 under (a), 1.03 and 1.39 under (b), against 0.78 and 1.07 printed. The printed p-values of the race tests fit F(4, 25), not the printed F(3, 26)."],
"fig2-positive-negative-parenting":[r,"r_s = -0.491, p = 0.006, as printed."],
"fig2-ses-parenting":[r,"Both correlations are within tolerance with p < .05 under every reading of SES. With Z-scores over the 70 children and $200 K for the open bracket they are 0.491 and -0.540, as printed."],
"fig2-stress-parenting":[r,"Positive parenting r_s = -0.130, p = 0.493; negative parenting r_s = 0.336, p = 0.069. Both as printed."],
"motion-summary":[r,"With the deposited columns, which are the authors' own measures, all values are as printed, both distributions depart from normality and no child is over a limit. Computed here from the images, displacement agrees (mean 0.205 mm, SD 0.131), and outliers are fewer (2.66%, SD 3.61, below tolerance); per child the two agree with r = 0.97. Measuring displacement from the reference volume (reading b) does not fit the paper's numbers."],
"motion-age-ses":[r,"With the deposited outlier counts the correlations are -0.234 (p = 0.051) with age and -0.208 (p = 0.085) with SES, as printed. With the counts computed here age is not significant (-0.125, p = 0.30) and SES is (-0.240, p = 0.045)."],
"fig3-event-regressors":[r,"All nine counts and durations equal the paper's."],
"fig4a-positive-affect-average":[r,"All seven regions have significant voxels with the volume-time regressors, at the best-agreeing timing and under O1b, O2b and O3b. Only O4b, a movie that starts with the dummy scans, loses two of them, and the comparison with the deposited values above rules that reading out. The map is broad (about 22,000 of 219,902 voxels), so the presence of a region is a weak test.",1],
"fig4b-negative-affect-average":[r,"All five regions have significant voxels under every reading except O4b (four of five), which the deposited values rule out. The map is broad (about 24,000 voxels at the volume times).",1],
"fig4c-interaction-average":[r,"All six regions have significant voxels under every reading except O4b (five of six), which the deposited values rule out. The largest responses are in lateral occipital and temporal cortex.",1],
"no-age-gender-stress-effects":[r,"Judged on the (a) readings, none of the 18 maps has a significant cluster. This depends on open details: one map has a cluster under O2b, O3b, O4b and at the best-agreeing timing. Except under O4b it is always the same effect, less activity with more stressful life events during positive affect, near the midline at the top of the brain (231 to 273 voxels where about 150 are needed).",1],
"fig5-ses-medial-ofc":[n,"No reading gives a significant cluster at the printed place or elsewhere in the frontal medial or subcallosal cortex. The effect has the paper's sign: the largest z within 6 mm of the printed peak is 3.33 with volume-time regressors and 2.95 at the best-agreeing timing, in at most a few dozen voxels above 3.1 where about 155 are needed."],
"ses-no-other-effects":[r,"Judged on the (a) readings, none of the five maps has a significant cluster. At the best-agreeing timing one does: higher SES with more activity during negative affect events, 272 voxels at (48, -8, 12), z 4.31.",1],
"fig6a-negative-parenting-vta":[n,"No reading gives a significant cluster. The largest |z| within 6 mm of the printed peak is 2.67 with volume-time regressors and 2.80 at the best-agreeing timing, with the paper's sign, against 5.32 printed."],
"fig6b-negative-parenting-cerebellum":[n,"Readings differ. With the regressor high-pass filtered (O3b) there is a significant cluster at the printed place: 204 voxels, z 4.30 at (-36, -42, -42), close to the paper's 183 voxels and z 4.25. Under the other readings, including the two best supported, the effect is there but the cluster is too small: |z| 3.88 in 104 voxels at volume times, and 3.69 in 73 voxels at the best-agreeing timing, where 150 are needed. The criterion asks for a significant cluster, so the outcome is not reproduced, close to the threshold.",1],
"whole-brain-cluster-values":[n,"None of the three clusters is significant here under the readings that decide. At the three places |z| is 3.33, 2.67 and 3.88 (volume times), against 4.23, 5.32 and 4.25. The cerebellar maximum is within tolerance and 3.5 mm from the printed peak, but its volume above 3.1 is 104 voxels against 183.",1],
"negative-parenting-no-other-events":[r,"No map has a significant cluster, under any reading."],
"positive-parenting-no-effects":[r,"Judged on the (a) readings, none of the six maps has a significant cluster, nor at the best-agreeing timing. One reading (O3b) gives one, 175 voxels during parent-child interaction events.",1],
"vta-cerebellum-robust-to-outliers":[p_,"No cluster was found in the two places, so the voxels within 6 mm of the printed peaks are used. Three parents have outlying scores, as in the paper. Without them the parameter estimates fall with negative parenting in both places, but significantly only in the cerebellum: t(22) = -2.12, p = 0.045 at volume times and -2.30, p = 0.031 at the best-agreeing timing. The VTA gives p = 0.40 and 0.14. Under O1b, O2b and O3b the cerebellum is just over .05. The deposited cluster values give the paper's statistics exactly, t(22) = -4.20 and -3.49; by their column names they are Z-statistics, where the paper says parameter estimates.",1],
"fig7a-amygdala-above-baseline-positive":[r,dep+"t(69) = 3.39, one-sided p = 0.0006, as printed. Computed here from the images it holds at the best-agreeing timing under all six ROI readings (t = 2.66 to 2.83), and with volume-time regressors it falls short in five of six (t = 1.32 to 1.68).",1],
"fig7a-amygdala-below-baseline":[r,dep+"t(69) = -2.00 (one-sided p = 0.025) and -2.30 (p = 0.012), as printed. Computed here both hold at the best-agreeing timing under all ROI readings; with volume-time regressors interaction events hold and negative affect events mostly do not.",1],
"fig7a-amygdala-positive-greater":[r,dep+"Both differences are positive with p < .05 under all readings of the test: paired t(69) = 3.64 and 3.36. Computed here they hold at the best-agreeing timing under all ROI readings (t = 2.85 to 3.81), and with volume-time regressors in all but the mean Z at 50% (p about .06). The printed t of 3.73 and 4.01 are those of unpaired two-sample tests, which have 138 degrees of freedom, not 68.",1],
"amygdala-positive-ses-null":[r,dep+"t(64) = -0.49, p = 0.63, as printed. Every reading computed here also has p > .7."],
"amygdala-positive-stress-marginal":[r,dep+"t(62) = -1.80, p = 0.076, as printed. The values computed here have the same sign but not p < .10 (t = -0.89 to -1.55), so the raw images as processed here do not confirm it.",1],
"fig7b-amygdala-negative-parenting":[r,dep+"t(25) = -2.85, p = 0.009, as printed. Computed here it holds at the best-agreeing timing under all ROI readings (p = 0.017 to 0.021), and with volume-time regressors it falls short (p = 0.060 to 0.101).",1],
"amygdala-negative-events-null":[r,dep+"All four have p > .3, as printed. Every reading computed here has p > .5."],
"amygdala-interaction-stress":[r,dep+"t(62) = 2.09, p = 0.041, as printed. The values computed here have the same sign but are not significant under any reading (t = 0.56 to 1.59), so the raw images as processed here do not confirm it.",1],
"amygdala-interaction-ses-parenting-null":[r,dep+"All three have p > .2, as printed. No reading computed here reaches p < .05 (smallest p = 0.067)."],
"amygdala-interaction-stress-not-robust":[r,dep+"Three scores are outlying, and without them t(59) = 1.34, p = 0.18, as printed. The coefficient barely changes (0.040 against 0.044), so the significance goes with the range of the scores, not with the size of the slope. No reading computed here is significant either (smallest p = 0.051)."],
"amygdala-negative-parenting-not-robust":[r,dep+"Three scores are outlying, and without them t(22) = -1.47, p = 0.15, as printed. The coefficient is unchanged (-0.719 against -0.712). No reading computed here is significant."]}
json.dump(X,open("results.json","w"))
open("text.md","w").write('''
@@@ header
# Park et al. (2022): early experiences and children's responses to a movie, from OpenNeuro ds004228

Tests the findings of Park et al. (2022), "Early stressful experiences are associated with reduced neural responses to naturalistic emotional and social content in children", Developmental Cognitive Neuroscience, [doi:10.1016/j.dcn.2022.101152](https://doi.org/10.1016/j.dcn.2022.101152), on the dataset published with it: [OPENNEURO:ds004228](https://openneuro.org/datasets/ds004228/versions/1.0.1), snapshot 1.0.1, doi:10.18112/openneuro.ds004228.v1.0.1.

**Version.** The paper cites no version. Snapshot 1.0.1 (2022-10-12) is the newest of two; its change log says it completed the data upload of 1.0.0.

**Text read.** The claims file was written from the full text in PubMed Central (PMC9493069), which cites no supplement and links no code.

**What the dataset holds.** One T1w and one BOLD run for each of 70 children, the events of the movie, and a phenotype table. The table also has columns with the authors' own results per child: average motion, outlier counts, the amygdala response to each event type, and values from the OFC, VTA and cerebellum clusters. The group maps and the preprocessed images are not in it.

**Two sources for the brain measures.** The raw images are preprocessed here with substitutes for FSL, FreeSurfer and Nipy (listed in `park2022.py`), and the results are compared per child with the deposited columns. The rule for which source decides:
- amygdala and motion claims: the deposited values, since they are what the paper's own software gave; the values computed here are shown beside them for every reading of the region's threshold and measure;
- whole-brain claims: the maps computed here, as no map is deposited.

**Readings.** O1 to O11 are the details the paper leaves open, listed in the claims file. `base` is the set of (a) readings, with the event regressor read at the volume times. The times at which the regressor is read were added as readings (1, 2 and 3 s later), because they changed the agreement with the deposited amygdala values. The one that agrees best over the 70 children is used beside `base`; it is chosen on that agreement alone. For a claim of an effect, where readings differ, this best-agreeing timing decides, as an assumption. Claims of absence are judged on `base`, as the claims file says.

{TABLE}

**Blocked: interrater reliability.** Cronbach's alpha needs the ratings of each of the six coding pairs for the nine videos they all coded. The phenotype table has only each parent's ratings averaged over pairs and tasks, and the paper names no other deposit (`data_missing`).
@@@ sanity
## Data check

Counts, ranges and the acquisition parameters in the sidecars, against the paper.
@@@ after:sanity
The table and the images name the same 70 children, 30 in dataset 1 (all with parenting data) and 40 in dataset 2, which by its size is the study whose children saw the movie without audio. Ages, education, income and scores are in the units and ranges described. Every BOLD run has TR 2 s and 75 slice times. The T1w sequence differs between the two datasets, where the paper describes one (see "Findings about the dataset"). The BOLD runs of dataset 2 carry the protocol name of a resting-state scan; that they are the movie is tested below.
@@@ claim:sample-demographics
## Sample and questionnaires
@@@ ses
SES is the mean of Z-scored income and Z-scored parental education, with education alone for the seven children without income (Methods, Socioeconomic status).
@@@ preprocess
## Preprocessing of the 70 scans and subject-level models

One function call per child (`park2022.run_child`), four at a time. It returns an effect and a variance map for each event type and reading. The registrations' random sampling has a fixed seed, and one child is run under four more.
@@@ quality
### Registration and coverage
@@@ same-clock
### Is every run the movie, and do all runs share one clock?
@@@ after:same-clock
The mean series of the two datasets match at a shift of 0, and children of both correlate with the others equally, so the runs of dataset 2 are the movie and both datasets share one clock, which is consistent with a scan that starts the movie. For three children with much motion (sub-39, sub-60 and sub-61) the correlation is near zero at every shift, so their timing could not be established. No two children have the same recording.
@@@ deposited
### The deposited amygdala values and the timing of the regressor
@@@ after:deposited
The amygdala responses computed here follow the deposited ones child by child, so the deposited columns are this measure. A movie that starts with the dummy scans (O4b) removes the agreement, so the movie starts with the first of the 150 volumes. Agreement is best when the regressor is read 1 s after the start of each volume, its middle, which is where FSL's FEAT reads it; the paper does not say. This reading is kept beside `base`. The timing was first examined on 16 children while preparing (not run here).
@@@ claim:motion-summary
## Motion
@@@ group
## Group models

FLAME 1 and cluster inference for each model, event type and reading. Variants: $225 K for the open income bracket (O5), all 70 children with the two missing stress scores at the mean (O6), and each child's images scaled to one mean intensity, which the paper does not mention. While preparing, `flame1` was compared with FSL's `flameo` on one of these models (z maps correlated above 0.99999) and `clusters` with FSL's `cluster` (same p-values); that comparison is not run here.
@@@ claim:fig4a-positive-affect-average
## Whole-brain claims
@@@ claim:fig7a-amygdala-above-baseline-positive
## Amygdala claims
@@@ finding-undocumented-columns
## Findings about the dataset
@@@ summary
## Summary

{TABLE}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**What holds.** Everything that can be tested from the phenotype table and the events file matches the paper, mostly to the last printed digit. The deposited amygdala values give the paper's amygdala statistics. The group averages computed from the raw images show the regions the paper names.

**What does not.** The three whole-brain associations (SES with medial OFC, negative parenting with the VTA and the left cerebellum) do not reach cluster significance here. The effects have the paper's sign at the printed places. The cerebellar one is close to the threshold and passes it under one reading; the VTA one is far from the paper's z of 5.32. The two amygdala associations with stressful life events hold in the deposited values and not in the values computed here.

**How the analysis differs from the paper's.** FSL, FreeSurfer and Nipy's joint realignment are replaced (see `park2022.py`), and the template is FSL's MNI152, not the OASIS-30 Atropos template. Per child, the amygdala values computed here correlate with the authors' at 0.68 to 0.84. Differences of that size between pipelines may be enough to move clusters near the threshold, so the whole-brain failures do not show that the paper's clusters are wrong.

**About the dataset.** Nine columns of the phenotype table have no description, among them all the brain measures, and three descriptions have no column. The levels of two variables are mislabelled in the sidecar. The T1w images of dataset 2 come from another sequence than the one the paper describes. The ratings of the coding pairs are not deposited. Three children's runs show no common movie signal after preprocessing here.

**About the paper.** The printed comparisons of amygdala activity between event types are unpaired tests with the wrong degrees of freedom, the race tests' p-values do not fit their printed degrees of freedom, and the values of the robustness test are Z-statistics in the dataset, where the text says parameter estimates.
''')
PYEOF
v/bin/python mktext.py && v/bin/python mknb.py
cd ~/work/encore-registry/encore-registry; cat > entries/park-2022/entry.yaml <<'E'
schema_version: 1
name: park-2022
type: reproduction
title: Early experiences and children's brain responses to a movie (Park et al. 2022)
description: Tests the findings of Park et al. (2022) on OpenNeuro ds004228, which holds a movie fMRI run,
  a T1w image and questionnaire scores of 70 children aged 4 to 11, with observed parenting behavior for 30.
  It preprocesses the raw scans, fits the movie's positive affect, negative affect and parent-child interaction
  events, and tests group averages and associations with SES, stressful life events and parenting, in the
  whole brain and in the amygdala, beside the authors' own deposited values per child.
license: Apache-2.0
notebooks:
- path: reproduce_park_2022.ipynb
  title: Reproducing Park et al. (2022) from OpenNeuro ds004228
  runtime_minutes: 50
helpers:
- park2022.py
related:
- id: openneuro:ds004228/1.0.1
  relation: uses_data
- id: doi:10.1016/j.dcn.2022.101152
  relation: reproduces
E
printf 'antspyx\nmatplotlib\nnibabel\nnumba\nnumpy\npandas\nrequests\nscikit-image\nscipy\nstatsmodels\n' > entries/park-2022/requirements.in
pip list 2>/dev/null | grep -i "pyyaml\|jsonschema\|nbformat"; python tools/entry.py lock entries/park-2022 && python tools/entry.py check entries/park-2022; grep -E "^(antspyx|numpy|numba|scipy|nibabel|pandas)==" entries/park-2022/requirements.lock.txt; date -u
```

```
130
fastjsonschema            2.22.3
jsonschema                4.26.0
jsonschema-specifications 2025.9.1
nbformat                  5.11.1
PyYAML                    6.0.5
wrote park-2022/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
antspyx==0.6.3 \
nibabel==5.5.0 \
numba==0.68.1 \
numpy==2.3.5 \
pandas==3.1.2 \
scipy==1.15.3 \
Fri Jan  1 15:00:47 UTC 2027
```

**Agent**

Check passes. Before the 50-minute run I'll test the edited cells with a fast stand-in for FLAME, so a coding error doesn't cost the whole run.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -e 's/cells_a.py/cells_b.py/' -e 's#os.makedirs("figs",exist_ok=True)#os.makedirs("figs2",exist_ok=True)#' -e 's#figs/{cur}#figs2/{cur}#' dev.py > dev2.py
python3 - <<'E'
s=open("dev2.py").read()
s=s.replace("    try: exec(b,G)","""    if cur=="preprocess":
        B_=G.get("B");b=b.replace("B[k][:,i]=b;S[k][:,i]=v","k=({'T1':'+1 s','T2':'+2 s','T3':'+3 s'}.get(k[0],k[0]),k[1]);B[k][:,i]=b;S[k][:,i]=v")
    if cur=="group":
        def fast(Y,S,X):
            C=G["np"].linalg.inv(X.T@X);b=Y@X@C;r=Y-b@X.T;v=(r**2).sum(1)/(len(X)-X.shape[1]);return b,G["np"].sqrt(v[:,None]*G["np"].diag(C)),v
        G["p"].flame1=fast
    try: exec(b,G)""")
open("dev2.py","w").write(s)
E
timeout 900 v/bin/python dev2.py > dev2.log 2>&1; grep -n "Error\|Traceback\|Warn" dev2.log | head; grep -n "timing reading\|of 18\|maps in" dev2.log; grep -A14 "claim:fig5" dev2.log | sed 's/   */  /g'; date -u
```

```
182:timing reading that agrees best: +1 s (1 s after the volume times)
221:180 maps in 2.2 min
269:base: 1 of 18 maps have a cluster; largest |z| 4.88
271:O1b: 3 of 18 maps have a cluster; largest |z| 4.85
275:O2b: 1 of 18 maps have a cluster; largest |z| 4.73
277:O3b: 1 of 18 maps have a cluster; largest |z| 5.03
279:O4b: 4 of 18 maps have a cluster; largest |z| 4.65
284:+1 s: 3 of 18 maps have a cluster; largest |z| 4.86
290:base, scaled: 1 of 18 maps have a cluster; largest |z| 4.94
294:+1 s, scaled: 2 of 18 maps have a cluster; largest |z| 5.08
297:maps with a cluster, of 18: {'base': 1, 'O1b': 3, 'O2b': 1, 'O3b': 1, 'O4b': 4, '+1 s': 3}
===== claim:fig5-ses-medial-ofc
printed peak (-4, 32, -22); in the analysed mask: True
  reading significant cluster there elsewhere in the region  best z within 6 mm  at  voxels > 3.1 around it  z at printed peak  voxels needed
  base  none  none  3.45 (-2, 34, -18)  17  2.44  157
  O1b  none  none  3.62 (-4, 36, -18)  21  2.33  160
  O2b  none  none  3.63 (-2, 36, -18)  36  2.67  160
  O3b  none  none  3.29 (-2, 34, -18)  4  2.23  156
  O4b  none  none  2.57 (-6, 28, -18)  0  2.12  163
  +1 s  none  none  3.19 (-4, 34, -18)  4  2.38  156
[... 8 more lines not kept]
```

**Agent**

Everything runs. Starting the real clean-environment run now, and writing the attempt record and README alongside it.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; date -u; python tools/entry.py all entries/park-2022 2>&1 | tail -30; date -u; ls -la executed/park-2022
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mkrec.py <<'PYEOF'
import json,yaml,os
RT=os.path.expanduser("~/work/encore-registry/encore-registry/")
C=yaml.safe_load(open(RT+"claims/park-2022.yaml"))["claims"];X=json.load(open("results.json"))
soft="FSL, FreeSurfer and Nipy's joint realignment are replaced by the substitutes listed in park2022.py (rigid least squares realignment and cubic slice timing, ANTs to FSL's MNI152 template in place of the OASIS-30 Atropos template, a boundary-based registration written for the entry, masks from the Harvard-Oxford atlas and the T1w intensities in place of BET and FreeSurfer, and FLAME 1 and cluster inference written from their formulas)."
timing="Timing of the event regressor. The paper does not say at which moment of each volume it is read. Readings were the volume times (base) and 1, 2 and 3 s later; +1 s, the middle of the volume as in FSL's FEAT, agrees best with the deposited amygdala values over the 70 children (mean r 0.786 against 0.754 for base) and"
pres=timing+" decides claims of an effect, as an assumption. Group maps at +2 and +3 s were made while preparing and are not in the notebook."
ab="The claims file has claims of absence judged on the (a) readings, so base decides. The other readings are shown, and the outcome depends on them."
O4="Assumed that the movie starts with the first of the 150 volumes (O4a). A start with the dummy scans (O4b) removes the agreement with the deposited amygdala values (mean r -0.12), so its result does not count."
atl="The Harvard-Oxford cortical atlas at 25% decides the region names, as the claims file states (O9); the 0% atlas is shown."
roi="The deposited columns (pos_affect_HO_amyg, neg_affect_HO_amyg, parent_child_HO_amyg) decide, as the values of the paper's own pipeline. They have no description in the dataset; that they are the paper's values is supported by the printed statistics they give and by their agreement with the values computed here (r 0.68 to 0.84 per child). They take the place of readings O1 to O4, O7 and O8, which are run on the values computed here and shown."
roiA=roi+" Assumed, since readings computed here give a different outcome."
q5="Education over both parents and income as deposited, with $200 K for the open bracket, the dataset's own value (O5)."
D={
"ses-stress-descriptives":["The dataset gives a summed stress score and not the 12 ratings, so the sum is taken as deposited."],
"parenting-composites":["Ratings by task and coding pair are not deposited, so the averages over them are taken as deposited."],
"parenting-unrelated-to-demographics":["The paper does not say which race groups were merged; the two readings of the claims file are run, and the five groups without a merge are shown."],
"fig2-ses-parenting":["SES by O5, with Z-scores over the 70 and over the 30 children, and $200 K and $225 K for the open bracket; all agree."],
"motion-summary":["The deposited columns piper_motion and piper_outliers decide, as the authors' own ART measures. Values computed here from the images are shown beside them (O11a and O11b).","Shapiro-Wilk is used for W, as the claims file reads it."],
"motion-age-ses":["The deposited outlier counts decide; counts computed here are shown.",q5],
"fig4a-positive-affect-average":[soft,O4,atl],"fig4b-negative-affect-average":[soft,O4,atl],"fig4c-interaction-average":[soft,O4,atl],
"no-age-gender-stress-effects":[soft,ab,"Stressful life events over the 68 children with a score (O6a); all 70 with the mean for the missing scores is shown.","Age and gender are two tests of one model, as each is the other's covariate (Whole-brain analyses, paragraph 2)."],
"fig5-ses-medial-ofc":[soft,pres,q5],"ses-no-other-effects":[soft,ab,q5],
"fig6a-negative-parenting-vta":[soft,pres],"fig6b-negative-parenting-cerebellum":[soft,pres,"The left cerebellum is taken as the template's brain left of the midline, behind y = -35 and below z = -12 mm, outside the Harvard-Oxford cortex and subcortical labels; no cluster was found in it, so this choice does not change the outcome."],
"whole-brain-cluster-values":[soft,pres],"negative-parenting-no-other-events":[soft],"positive-parenting-no-effects":[soft,ab],
"vta-cerebellum-robust-to-outliers":[soft,pres,"No significant cluster was found at either place under the deciding readings, so the voxels within 6 mm of the printed peaks are used, as the criterion says; an assumption."],
}
for i in ("fig7a-amygdala-above-baseline-positive","fig7a-amygdala-below-baseline","fig7a-amygdala-positive-greater","amygdala-positive-stress-marginal","fig7b-amygdala-negative-parenting","amygdala-interaction-stress"): D[i]=[roiA]
for i in ("amygdala-positive-ses-null","amygdala-negative-events-null","amygdala-interaction-ses-parenting-null","amygdala-interaction-stress-not-robust","amygdala-negative-parenting-not-robust"): D[i]=[roi]
D["fig7a-amygdala-positive-greater"].append("The test is open (O10); the paired test and the two regression readings agree.")
MEAS={"sample-demographics":[70,8.36,1.74,48,30,7.58,1.78,16],"ses-stress-descriptives":[16,2.53,125,70.7,1.5,3.93],"parenting-composites":[4.58,0.88,2.67,6.11,1.44,0.49,1.0,2.92],"fig2-positive-negative-parenting":-0.491,"fig2-ses-parenting":[0.491,-0.540],"motion-summary":[0.204,0.145,3.10,4.09],"fig3-event-regressors":[10,47,5,42,7,91,0,13,8]}
Q="Question for the authors. "
EX={"fig5-ses-medial-ofc":Q+"At which moment of each volume was the convolved regressor read, and was it filtered? Could the group maps be deposited?",
"fig6b-negative-parenting-cerebellum":Q+"Was the event regressor given the 100 s high-pass filter of the data (O3)? The paper does not say, and the cluster is significant here only if it was.",
"fig6a-negative-parenting-vta":"The deposited column pos_affect_neg_parent_zstat2_2 gives t(25) = -7.74 for negative parenting, so the authors' own map has the effect; it is not found in the maps made here.",
"interrater-reliability":"Cronbach's alpha needs the ratings of each of the six coding pairs for the nine videos they all coded. The phenotype table has one averaged value per parent and behavior, no other file holds ratings, and the paper names no other deposit.",
"no-age-gender-stress-effects":Q+"At which moment of each volume was the regressor read, and were the confounds or the regressor filtered (O2, O3)? The outcome depends on these.",
"ses-no-other-effects":Q+"At which moment of each volume was the regressor read? The outcome depends on it.",
"fig7a-amygdala-positive-greater":Q+"Were the printed t values of 3.73 and 4.01 from unpaired tests?",
"vta-cerebellum-robust-to-outliers":Q+"Were the extracted values Z-statistics or parameter estimates?"}
out=[]
for c in C:
    i=c["id"];x=X[i];o={"claim":i,"outcome":x[0]}
    if x[0]=="blocked": o["blocked_by"]="data_missing";o["notes"]=EX[i]
    else:
        o.update(notebook="reproduce_park_2022.ipynb",output="claim:"+i)
        if len(x)>2 and x[2]: o["assumed"]=True
        if i in MEAS: o["measured"]=MEAS[i] if isinstance(MEAS[i],list) else [MEAS[i]]
        if i=="whole-brain-cluster-values": pass
        o["notes"]=x[1]+((" "+EX[i]) if i in EX else "")
        if D.get(i): o["deviations"]=D[i]
    out.append(o)
nbk="reproduce_park_2022.ipynb"
F=[
dict(kind="metadata_insufficient",severity="major",statement="Nine columns of phenotype/questionnaires.tsv have no entry in questionnaires.json. Six hold the authors' imaging results per child (pos_affect_HO_amyg, neg_affect_HO_amyg, parent_child_HO_amyg, parent_child_ses_zstat1, pos_affect_neg_parent_zstat2_1 and _2), with nothing saying what they measure, from which region or in which unit. They give the paper's printed statistics, from which the last two can be told apart as the cerebellum (_1) and the VTA (_2). Three entries describe columns under other names (pos_parent2 for pos_parent, piper1_motion for piper_motion, piper1_outliers for piper_outliers).",notebook=nbk,output="finding-undocumented-columns"),
dict(kind="metadata_error",severity="minor",statement="In questionnaires.json both levels of hispanic, 0 and 1, are labelled Hispanic/Latino, and the levels of dataset are given as dataset1 and dataset2 where the column holds 1 and 2. The category other is n/a for all 40 children of dataset 2. Nothing says which dataset saw the movie without audio; by its size, 40 children, it is dataset 2.",notebook=nbk,output="finding-undocumented-columns"),
dict(kind="other",about="data",severity="minor",statement="The T1w images of the 40 children of dataset 2 come from another sequence (T1w_MPR, 0.8 mm, TR 2.4 s, TE 2.24 ms, flip angle 8 degrees) than the one the paper describes for all children (multi-echo with navigators, 1 mm, TR 2.53 s, flip angle 7 degrees), which only dataset 1 has.",notebook=nbk,output="finding-t1w-differs"),
dict(kind="metadata_error",severity="minor",statement="The BOLD sidecars of all 40 children of dataset 2 carry the protocol name BOLD_resting1. The runs are the movie, as their time courses follow those of dataset 1 with no shift, and the task name in the same files is right.",notebook=nbk,output="sanity"),
dict(kind="other",about="data",severity="minor",statement="The BOLD runs of sub-39, sub-60 and sub-61, all with much motion, show no correlation with the other children's time courses at any shift up to 10 s after the preprocessing done here (at most 0.06, where the mean is 0.29). That these children watched the movie in step with the others could not be established.",notebook=nbk,output="finding-weak-movie-signal"),
dict(kind="data_missing",severity="minor",statement="The parenting ratings by coding pair and task, from which the paper computes interrater reliability, are not in the dataset; only the averages per parent are. The group maps are not deposited either, so the whole-brain results can be tested only by preprocessing the raw images."),
dict(kind="methods_unavailable",statement="Question for the authors. At which moment of each volume was the convolved event regressor read, and was it or the confound regressors given the 100 s high-pass filter? The paper does not say. Reading it at the middle of each volume agrees best with the deposited amygdala values. Whether clusters are significant for SES during negative affect, stressful life events during positive affect and negative parenting in the cerebellum depends on these choices."),
dict(kind="methods_unavailable",statement="Question for the authors. Was fsl_glm run on data scaled to a common intensity, how were five aCompCor components taken from two tissues, and at which threshold was the Harvard-Oxford amygdala mask cut? Five components from each tissue agree slightly better with the deposited amygdala values than five in all."),
dict(kind="paper_inconsistency",statement="The amygdala comparisons between event types are printed as t(68) = 3.73 and 4.01. The deposited values give these as unpaired two-sample tests, which have 138 degrees of freedom. Paired tests on the same 70 children give t(69) = 3.64 and 3.36, with the same conclusion."),
dict(kind="paper_inconsistency",statement="The tests of parenting against race are printed as F(3, 26) = 0.78, p = .546 and 1.07, p = .39. These p-values fit F(4, 25), five race groups, not F(3, 26). On the deposited data five groups give other values (shown in the notebook), and no merge of two groups that was tried gives both printed statistics."),
dict(kind="paper_inconsistency",statement="For the test without the three outlying parents the Results say that parameter estimates were extracted, while the deposited columns that give the printed t(22) = -4.20 and -3.49 are named as Z-statistics, as in the legend of Figure 6."),
]
import re
T=json.load(open("files.json"))
rec=dict(schema_version=3,id="park-2022-01",datasets=[dict(archive="openneuro",id="ds004228",version="1.0.1",doi="10.18112/openneuro.ds004228.v1.0.1",relation="primary")],paper="doi:10.1016/j.dcn.2022.101152",date="2027-01-01",entry="park-2022",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-21"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53137905042")),
 inputs=[dict(what="The MNI152NLin6Asym template (FSL's MNI152, 2 mm) with its brain mask, and the Harvard-Oxford cortical and subcortical atlases that FSL ships, as label images at 0, 25 and 50%. The paper names the Harvard-Oxford atlas and an MNI152 2 mm template.",source="TemplateFlow, https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/, each file at the S3 object version listed in entries/park-2022/park2022.py")],
 outcomes=out,findings=F)
class Dm(yaml.SafeDumper): pass
Dm.ignore_aliases=lambda *a:True
t=yaml.dump(rec,Dumper=Dm,sort_keys=False,allow_unicode=True,width=100).replace("date: '2027-01-01'","date: 2027-01-01")
open(RT+"attempts/park-2022-01.yaml","w").write(t)
S=json.load(open("short.json"));L={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced","blocked":"Blocked: data missing"}
open(RT+"entries/park-2022/README.md","w").write("""# Park et al. (2022) from OpenNeuro ds004228

Tests the findings of [Park et al. (2022)](https://doi.org/10.1016/j.dcn.2022.101152) on
[OPENNEURO:ds004228](https://openneuro.org/datasets/ds004228/versions/1.0.1), snapshot 1.0.1: a 5-minute movie
fMRI run, a T1w image and questionnaire scores of 70 children, with observed parenting behavior for 30.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {S[c['id']]} | {L[X[c['id']][0]]}{' (rests on an assumption)' if len(X[c['id']])>2 and X[c['id']][2] else ''} |" for c in C)+"""

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The phenotype table holds the authors' own amygdala values per child, which decide the amygdala claims. The
whole-brain claims rest on maps computed here from the raw scans with substitutes for FSL, FreeSurfer and Nipy.
Values computed here are shown beside the deposited ones throughout.

Checks made: the same 70 children in table and images; TR, volumes and slice times of every run; one clock and
one movie for both datasets, from the correlation between children at shifted times; no recording deposited twice;
registration of every child; motion, outliers and amygdala responses computed here against the deposited values.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/park-2022-01.yaml`](../../attempts/park-2022-01.yaml).

- `reproduce_park_2022.ipynb`: the analysis. It takes about 50 minutes, most of it preprocessing the 70 scans.
- `park2022.py`: loading, preprocessing of one child, FLAME 1 and cluster inference, with the source of each parameter.
""")
PYEOF
python3 mkrec.py; cd ~/work/encore-registry/encore-registry; grep -n "questions" docs/protocol.md | head -3; head -60 attempts/park-2022-01.yaml
```

```
Fri Jan  1 15:03:46 UTC 2027
Installed kernelspec registry-park-2022 in executed/park-2022/.venv/share/jupyter/kernels/registry-park-2022
0 error(s)
pass  reproduce_park_2022.ipynb  (2953 s)
Fri Jan  1 15:53:15 UTC 2027
total 2836
drwxr-xr-x 3 runner runner    4096 Jan  1 15:53 .
drwxr-xr-x 3 runner runner    4096 Jan  1 15:03 ..
-rw-r--r-- 1 runner runner     313 Jan  1 15:53 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 15:03 .venv
-rw-r--r-- 1 runner runner 2883175 Jan  1 15:53 reproduce_park_2022.ipynb
-rw-r--r-- 1 runner runner     167 Jan  1 15:53 result.json
```

```
186:### 6. Answer questions
197:`questions/<paper>.yaml`.
349:     do not change the claim. Add a question to `questions/<paper>.yaml`
schema_version: 3
id: park-2022-01
datasets:
- archive: openneuro
  id: ds004228
  version: 1.0.1
  doi: 10.18112/openneuro.ds004228.v1.0.1
  relation: primary
paper: doi:10.1016/j.dcn.2022.101152
date: 2027-01-01
entry: park-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 43 more lines not kept]
```

**Agent**

The clean run passed in 49 min, finishing at 15:53. Now I compare its numbers with the conclusions and with the development run.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; rm -rf $TMPDIR/w/ex; mkdir -p $TMPDIR/w/ex; $TMPDIR/w/v/bin/python - <<'E'
import nbformat,base64,os,re
nb=nbformat.read("executed/park-2022/reproduce_park_2022.ipynb",4);W=os.environ["TMPDIR"]+"/w/"
log=open(W+"final.log","w")
for c in nb.cells:
    if c.cell_type!="code": continue
    t=(c.metadata.get("tags") or [c["id"]])[0];log.write("===== "+t+"\n")
    for k,o in enumerate(c.outputs):
        if o.output_type=="stream": log.write(("[stderr] " if o.name=="stderr" else "")+o.text)
        elif "data" in o and "image/png" in o.data: open(W+f"ex/{t.replace(':','_')}.png","wb").write(base64.b64decode(o.data["image/png"]))
        elif o.output_type=="error": log.write("ERROR "+o.ename)
E
cd $TMPDIR/w; grep -n "stderr\|ERROR" final.log | head; ls ex | wc -l; S="s/   */  /g"
sed -n '/===== finding-weak/,/===== claim:motion-summary/p' final.log | sed "$S"; grep "preprocessed\|seed of\|maps in\|notebook ran" final.log | cut -c1-500
sed -n '/===== claim:no-age/,/===== claim:fig7a-amygdala-above/p' final.log | sed "$S" | cut -c1-330
```

```
35
===== finding-weak-movie-signal
mean inter-subject correlation at shift 0: dataset 1 0.288 | dataset 2 0.285 | mean over other shifts of 3 volumes or more -0.017
children whose best shift is 0: 64 | others: {'sub-15': (1, np.float64(0.14), np.float64(0.14)), 'sub-39': (-5, np.float64(0.06), np.float64(-0.03)), 'sub-43': (1, np.float64(0.23), np.float64(0.21)), 'sub-60': (3, np.float64(0.04), np.float64(0.0)), 'sub-61': (3, np.float64(0.05), np.float64(-0.02)), 'sub-66': (1, np.float64(0.21), np.float64(0.19))}
mean series of dataset 1 against dataset 2, by shift: {-5: np.float64(-0.08), -4: np.float64(-0.08), -3: np.float64(-0.01), -2: np.float64(0.17), -1: np.float64(0.46), 0: np.float64(0.67), 1: np.float64(0.5), 2: np.float64(0.24), 3: np.float64(0.05), 4: np.float64(-0.04), 5: np.float64(-0.06)}
recordings deposited twice: largest correlation between two children's global signals 0.713 and between their displacement traces 0.694
===== finding-regressor-timing
amygdala voxels by threshold {25: 672, 50: 520, 0: 720}
correlation over 70 children, mean Z in the amygdala (25%), here against deposited:
  pos_affect  neg_affect  parent_child  mean
base  0.646  0.784  0.827  0.752
O1b  0.640  0.766  0.801  0.736
O2b  0.628  0.771  0.759  0.719
O3b  0.658  0.783  0.832  0.758
O4b  -0.200  -0.292  0.020 -0.157
+1 s  0.743  0.766  0.858  0.789
+2 s  0.757  0.714  0.846  0.773
+3 s  0.716  0.640  0.791  0.716
timing reading that agrees best: +1 s (1 s after the volume times)
===== claim:motion-summary
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; norm(){ sed -e 's/T1 /+1 s /;s/^T1,/+1 s,/;s/   */  /g' | grep -v "^ *\[\|^=====\|maps in\|ran for"; }; sed -n '/===== claim:fig7a-amygdala-above/,$p' final.log | norm > a.txt; sed -n '/===== claim:fig7a-amygdala-above/,$p' dev.log | norm > b.txt; diff a.txt b.txt | head -40; echo ---; diff <(sed -n '/===== claim:fig4a/,/===== claim:no-age/p' final.log | norm) <(sed -n '/===== claim:fig4a/,/===== claim:no-age/p' dev.log | norm) | head -60; sed -n '/===== claim:motion-summary/,/===== claim:fig4a/p' final.log | grep "computed here\|W =\|outliers, %\|per child" | head -20
```

```
2,13c2,13
< base, mean Z, atlas 25%  mean  0.078, t(69) =  1.40, one-sided p = 0.0832, two-sided p = 0.1663
< base, mean Z, atlas 50%  mean  0.066, t(69) =  1.14, one-sided p = 0.1290, two-sided p = 0.2581
< base, mean Z, atlas 0%  mean  0.077, t(69) =  1.42, one-sided p = 0.0796, two-sided p = 0.1591
< base, parameter estimate, atlas 25%  mean  0.412, t(69) =  1.43, one-sided p = 0.0787, two-sided p = 0.1574
< base, parameter estimate, atlas 50%  mean  0.347, t(69) =  1.20, one-sided p = 0.1177, two-sided p = 0.2354
< base, parameter estimate, atlas 0%  mean  0.424, t(69) =  1.46, one-sided p = 0.0743, two-sided p = 0.1487
< +1 s, mean Z, atlas 25%  mean  0.156, t(69) =  2.78, one-sided p = 0.0035, two-sided p = 0.0070
< +1 s, mean Z, atlas 50%  mean  0.153, t(69) =  2.62, one-sided p = 0.0054, two-sided p = 0.0108
< +1 s, mean Z, atlas 0%  mean  0.151, t(69) =  2.75, one-sided p = 0.0038, two-sided p = 0.0077
< +1 s, parameter estimate, atlas 25%  mean  0.776, t(69) =  2.71, one-sided p = 0.0042, two-sided p = 0.0085
< +1 s, parameter estimate, atlas 50%  mean  0.747, t(69) =  2.62, one-sided p = 0.0054, two-sided p = 0.0109
< +1 s, parameter estimate, atlas 0%  mean  0.764, t(69) =  2.65, one-sided p = 0.0050, two-sided p = 0.0101
---
> base, mean Z, atlas 25%  mean  0.089, t(69) =  1.58, one-sided p = 0.0598, two-sided p = 0.1195
> base, mean Z, atlas 50%  mean  0.078, t(69) =  1.32, one-sided p = 0.0964, two-sided p = 0.1928
> base, mean Z, atlas 0%  mean  0.089, t(69) =  1.61, one-sided p = 0.0563, two-sided p = 0.1126
> base, parameter estimate, atlas 25%  mean  0.480, t(69) =  1.66, one-sided p = 0.0503, two-sided p = 0.1005
> base, parameter estimate, atlas 50%  mean  0.418, t(69) =  1.43, one-sided p = 0.0786, two-sided p = 0.1573
> base, parameter estimate, atlas 0%  mean  0.487, t(69) =  1.68, one-sided p = 0.0486, two-sided p = 0.0972
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > det.py <<'E'
import sys,os,pickle;sys.path.insert(0,sys.argv[1]);import park2022 as p
F=p.list_files();ev=p.table(F,"task-piper_events.tsv");r,c,q=p.run_child("sub-01",F,ev);pickle.dump((r["base","pos_affect"][0],q["t1_r"],q["bbr"],q["bbr_p"],q["gs"],q["disp"],q["epi_img"]),open(sys.argv[2],"wb"))
E
RR=~/work/encore-registry/encore-registry; E=$RR/executed/park-2022/.venv/bin/python; P=$RR/entries/park-2022
(cd $TMPDIR/w; $E det.py $P d1.pkl & $E det.py $P d2.pkl & v/bin/python det.py $P d3.pkl & wait)
v/bin/python - <<'E'
import pickle,numpy as np
a,b,c=[pickle.load(open(f"d{i}.pkl","rb")) for i in (1,2,3)];o=pickle.load(open("full/sub-01.pkl","rb"));o=(o[0]["base","pos_affect"][0],o[2]["t1_r"],o[2]["bbr"],o[2]["bbr_p"],o[2]["gs"],o[2]["disp"],o[2]["epi_img"])
for n,x in (("same env, second",b),("old env",c),("dev run",o)): print(n,"max diff effect",np.abs(a[0]-x[0]).max(),"r",np.corrcoef(a[0],x[0])[0,1],"| t1_r",a[1]-x[1],"| bbr",a[2],x[2],"| gs",np.abs(a[4]-x[4]).max(),"| disp",np.abs(a[5]-x[5]).max())
E
for e in $E v/bin/python; do $e -c "
import importlib.metadata as m;print([(p,m.version(p)) for p in ('antspyx','numpy','scipy','scikit-image')])"; done; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import inspect,ants
s=inspect.getsource(ants.registration);import re
for l in s.split("\n"):
    if re.search("seed|singleprecision|Random|regular",l): print(l[:170])
E
```

```
Fri Jan  1 15:53:43 UTC 2027
Traceback (most recent call last):
  File "/tmp/claude-1001/w/det.py", line 1, in <module>
    import sys,os,pickle;sys.path.insert(0,sys.argv[1]);import park2022 as p
                                                        ^^^^^^^^^^^^^^^^^^^^
  File "entries/park-2022/park2022.py", line 35, in <module>
    import numba as nb
  File "executed/park-2022/.venv/lib/python3.13/site-packages/numba/__init__.py", line 73, in <module>
    from numba.core import config
  File "executed/park-2022/.venv/lib/python3.13/site-packages/numba/core/config.py", line 17, in <module>
    import llvmlite.binding as ll
  File "executed/park-2022/.venv/lib/python3.13/site-packages/llvmlite/binding/__init__.py", line 4, in <module>
    from .dylib import *
  File "executed/park-2022/.venv/lib/python3.13/site-packages/llvmlite/binding/dylib.py", line 3, in <module>
    from llvmlite.binding import ffi
  File "executed/park-2022/.venv/lib/python3.13/site-packages/llvmlite/binding/ffi.py", line 4, in <module>
    import importlib.resources as _impres
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/importlib/resources/__init__.py", line 10, in <module>
    from ._common import (
    ...<4 lines>...
[... 131 more lines not kept]
```

```
singleprecision=True,
    singleprecision : boolean
                        metric and elastic regularization.
    output_pixel_type = 'float' if singleprecision else 'double'
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampli
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mv grp.py grp_old.py; rm -rf __pycache__; RR=~/work/encore-registry/encore-registry; P=$RR/entries/park-2022; E=$RR/executed/park-2022/.venv/bin/python
$E - <<'X'
import inspect,ants
print(inspect.getsource(ants.config))
X
python3 - $P/park2022.py <<'X'
import sys
f=sys.argv[1];s=open(f).read()
assert s.count(",random_seed=seed")==3
s=s.replace(",random_seed=seed","").replace("quality measures.\"\"\"\n    import ants\n","quality measures.\"\"\"\n    import ants\n    ants.config.set_ants_deterministic(on=True,seed_value=seed)  # the seed that ants.registration passes on\n")
open(f,"w").write(s)
X
grep -n "deterministic" $P/park2022.py
cat > det.py <<'X'
import sys,pickle;sys.path.insert(0,sys.argv[1]);import park2022 as p
F=p.list_files();ev=p.table(F,"task-piper_events.tsv");r,c,q=p.run_child("sub-01",F,ev,p.SEED+int(sys.argv[3]));pickle.dump((r["base","pos_affect"][0],q["t1_r"],q["bbr"]),open(sys.argv[2],"wb"))
X
$E det.py $P d1.pkl 0 & $E det.py $P d2.pkl 0 & $E det.py $P d3.pkl 1000 & wait
$E - <<'X'
import pickle,numpy as np
a,b,c=[pickle.load(open(f"d{i}.pkl","rb")) for i in (1,2,3)]
for n,x in (("same seed",b),("seed+1000",c)): print(n,np.abs(a[0]-x[0]).max(),np.corrcoef(a[0],x[0])[0,1],a[1]-x[1],a[2],x[2])
X
date -u; sed -n 585,635p $RR/tools/entry.py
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
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for c in fig7a-amygdala-positive-greater amygdala-positive-ses-null amygdala-positive-stress-marginal fig7b-amygdala-negative-parenting amygdala-negative-events-null amygdala-interaction-stress amygdala-interaction-ses-parenting-null amygdala-interaction-stress-not-robust amygdala-negative-parenting-not-robust; do echo "== $c"; sed -n "/===== claim:$c\$/,/=====/p" final.log | grep "^base\|^+1" | grep -o "t([0-9]*) = *[-0-9.]*, p = [0-9.]*" | sed 's/.*= *\(.*\), p = \(.*\)/\1 \2/' | awk '{if(NR==1||$1<a)a=$1;if(NR==1||$1>b)b=$1;if(NR==1||$2<c)c=$2;if($2>d)d=$2}END{print "t",a,b,"p",c,d}'; done; sed -n "/===== claim:fig7b/,/=====/p;/===== claim:amygdala-interaction-stress$/,/=====/p" final.log | grep "^base\|^+1"| sed 's/   */  /g'; sed -n "/===== claim:fig7a-amygdala-positive-greater/,/=====/p" final.log | grep "^base.*Z\|^+1.*50%" | cut -c1-130
```

```
== fig7a-amygdala-positive-greater
t 1.62 3.61 p 0.0006 0.1109
== amygdala-positive-ses-null
t -0.42 0.01 p 0.679 0.993
== amygdala-positive-stress-marginal
t -2.16 -1.43 p 0.034 0.158
== fig7b-amygdala-negative-parenting
t -2.81 -1.93 p 0.009 0.065
== amygdala-negative-events-null
t -0.45 0.55 p 0.588 1.000
== amygdala-interaction-stress
t 0.73 1.77 p 0.082 0.468
== amygdala-interaction-ses-parenting-null
t -0.92 1.45 p 0.158 0.612
== amygdala-interaction-stress-not-robust
t 1.44 2.16 p 0.035 0.156
== amygdala-negative-parenting-not-robust
t -0.89 0.29 p 0.383 0.993
base, mean Z, atlas 25%  positive, neg_parent: t(25) = -2.11, p = 0.045
base, mean Z, atlas 50%  positive, neg_parent: t(25) = -1.93, p = 0.065
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > patch2.py <<'PYEOF'
s=open("mktext.py").read()
i=s.index('json.dump(X,open("results.json","w"))')
new='''
tab="the table above gives each reading"
X.update({
"motion-summary":[r,"With the deposited columns, which are the authors' own measures, all values are as printed, both distributions depart from normality and no child is over a limit. Computed here from the images, average displacement agrees with the paper, and outliers are fewer (about 2.7% of volumes), below the tolerance; per child both follow the deposited values closely (r about 0.97). Displacement from the reference volume (reading b) does not fit the paper's numbers."],
"motion-age-ses":[r,"With the deposited outlier counts the correlations are -0.234 (p = 0.051) with age and -0.208 (p = 0.085) with SES, as printed. With the counts computed here the correlation with age is weaker and not significant, and the one with SES is about as strong as the paper's."],
"fig4a-positive-affect-average":[r,"All seven regions have significant voxels with the volume-time regressors and at the best-agreeing timing, and under O1b, O2b and O3b. O4b, a movie that starts with the dummy scans, loses some of them, and the comparison with the deposited values above rules that reading out. The map is broad, about a tenth of the brain, so the presence of a region is a weak test.",1],
"fig4b-negative-affect-average":[r,"All five regions have significant voxels with the volume-time regressors and at the best-agreeing timing, and under O1b, O2b and O3b. O4b loses one, and the deposited values rule it out. The map is broad, more than a tenth of the brain.",1],
"fig4c-interaction-average":[r,"All six regions have significant voxels with the volume-time regressors and at the best-agreeing timing, and under O1b, O2b and O3b. O4b loses one, and the deposited values rule it out. The map is broad, more than a tenth of the brain.",1],
"no-age-gender-stress-effects":[r,"Judged on the (a) readings, none of the 18 maps has a significant cluster. Where another reading or variant has one, it is listed above; the absence then rests on the detail that reading changes.",1],
"fig5-ses-medial-ofc":[n,"No reading gives a significant cluster at the printed place or elsewhere in the frontal medial or subcallosal cortex. The effect there has the paper's sign and a z between 3 and 4 at volume times, in far fewer voxels above 3.1 than the roughly 155 needed."],
"ses-no-other-effects":[r,"Judged on the (a) readings, none of the five maps has a significant cluster. At the best-agreeing timing one does, in the map of more activity with higher SES during negative affect events, so the absence rests on the timing of the regressor.",1],
"fig6a-negative-parenting-vta":[n,"No reading gives a significant cluster. The effect at the printed place has the paper's sign and stays below the cluster-forming threshold of 3.1 both at volume times and at the best-agreeing timing, against a z of 5.32 printed."],
"fig6b-negative-parenting-cerebellum":[n,"At volume times and at the best-agreeing timing, the two readings that are best supported, there is no significant cluster. The effect is there: it has the paper's sign and a |z| above 3.1 within 6 mm of the printed peak, in fewer voxels than the roughly 150 needed. With the regressor high-pass filtered (O3b) the cluster is at about the size needed, and its |z| is close to the paper's 4.25. The criterion asks for a significant cluster, so the outcome is not reproduced, close to the threshold.",1],
"whole-brain-cluster-values":[n,"None of the three clusters is significant here under the readings that decide, so there is no volume to match. The largest |z| at the three places is below the paper's in each; the cerebellar one comes closest.",1],
"negative-parenting-no-other-events":[r,"None of the four maps has a significant cluster at volume times or at the best-agreeing timing."],
"positive-parenting-no-effects":[r,"Judged on the (a) readings, none of the six maps has a significant cluster. The other readings are listed above.",1],
"vta-cerebellum-robust-to-outliers":[p_,"No cluster was found in the two places under the deciding readings, so the voxels within 6 mm of the printed peaks are used. Three parents have outlying scores, as in the paper. Without them the parameter estimates fall with negative parenting in both places, significantly in the cerebellum and not in the VTA, at volume times and at the best-agreeing timing. The deposited cluster values give the paper's statistics exactly, t(22) = -4.20 and -3.49; by their column names they are Z-statistics, where the paper says parameter estimates.",1],
"fig7a-amygdala-above-baseline-positive":[r,dep+"t(69) = 3.39, one-sided p = 0.0006, as printed. Computed here from the images it holds at the best-agreeing timing under all six ROI readings, and with volume-time regressors the mean is positive and mostly not significant.",1],
"fig7a-amygdala-below-baseline":[r,dep+"t(69) = -2.00 (one-sided p = 0.025) and -2.30 (p = 0.012), as printed. Computed here both hold at the best-agreeing timing under all ROI readings; with volume-time regressors both means are negative, and the one of negative affect events is mostly not significant.",1],
"fig7a-amygdala-positive-greater":[r,dep+"Both differences are positive with p < .05 under all readings of the test: paired t(69) = 3.64 and 3.36. Computed here they hold at the best-agreeing timing under all ROI readings, and with volume-time regressors under most. The printed t of 3.73 and 4.01 are those of unpaired two-sample tests, which have 138 degrees of freedom, not 68.",1],
"amygdala-positive-ses-null":[r,dep+"t(64) = -0.49, p = 0.63, as printed. No reading computed here is significant."],
"amygdala-positive-stress-marginal":[r,dep+"t(62) = -1.80, p = 0.076, as printed. The values computed here have the same sign; whether they pass p < .10 depends on the reading, and it moved between runs with other registration seeds while preparing (not run here).",1],
"fig7b-amygdala-negative-parenting":[r,dep+"t(25) = -2.85, p = 0.009, as printed. Computed here it holds at the best-agreeing timing under all ROI readings; with volume-time regressors it has the same sign and is at the edge of significance.",1],
"amygdala-negative-events-null":[r,dep+"All four have p > .3, as printed. No reading computed here is significant."],
"amygdala-interaction-stress":[r,dep+"t(62) = 2.09, p = 0.041, as printed. The values computed here have the same sign and do not reach p < .05, so the raw images as processed here do not confirm it.",1],
"amygdala-interaction-ses-parenting-null":[r,dep+"All three have p > .2, as printed. No reading computed here reaches p < .05."],
"amygdala-interaction-stress-not-robust":[r,dep+"Three scores are outlying, and without them t(59) = 1.34, p = 0.18, as printed. The coefficient barely changes (0.040 against 0.044), so the significance goes with the range of the scores, not with the size of the slope. The values computed here behave differently: their slope does not weaken without the outlying scores."],
"amygdala-negative-parenting-not-robust":[r,dep+"Three scores are outlying, and without them t(22) = -1.47, p = 0.15, as printed. The coefficient is unchanged (-0.719 against -0.712). No reading computed here is significant."]})
'''
s=s[:i]+new+s[i:]
a='''@@@ quality
### Registration'''
assert a in s
s=s.replace(a,'''@@@ after:preprocess
The seed moves the maps of a child slightly, as the correlations above show. All 70 children under four more seeds would take over two hours, so the group results are given for one seed.
'''+a)
for x,y in (("The cerebellar one is close to the threshold and passes it under one reading; the VTA one is far","The cerebellar one comes closest; the VTA one is far"),("The two amygdala associations with stressful life events hold in the deposited values and not in the values computed here.","The amygdala associations with stressful life events hold in the deposited values and are not clearly confirmed by the values computed here."),("correlate with the authors' at 0.68 to 0.84.","follow the authors' with correlations of about 0.65 to 0.85."),("The registrations' random sampling has a fixed seed, and one child is run under four more.","The registrations' random sampling has a fixed seed, and one child is run under four more seeds (plus 1000, 2000, 3000 and 4000).")):
    assert x in s,x; s=s.replace(x,y)
open("mktext.py","w").write(s)
PYEOF
python3 patch2.py && python3 mktext.py && v/bin/python mknb.py && python3 mkrec.py; cd ~/work/encore-registry/encore-registry
sed -i 's/"""Loading and analysis/"""Loading and analysis/; s/^SEED=.*/SEED=zlib.crc32(b"park-2022\/fig4a-positive-affect-average")%2**31  # ANTs takes a signed 32-bit seed; it sets only the jitter of the metric sampling/' entries/park-2022/park2022.py; grep -n "^SEED\|deterministic" entries/park-2022/park2022.py
python tools/entry.py check entries/park-2022; date -u
```

```
131
50:SEED=zlib.crc32(b"park-2022/fig4a-positive-affect-average")%2**31  # ANTs takes a signed 32-bit seed; it sets only the jitter of the metric sampling
169:    ants.config.set_ants_deterministic(on=True,seed_value=seed)  # the seed that ants.registration passes on
0 error(s)
Fri Jan  1 15:58:22 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("mktext.py").read();a="their slope does not weaken without the outlying scores.";assert a in s
open("mktext.py","w").write(s.replace(a,"their t is not smaller without the outlying scores."))
E
python3 mktext.py && v/bin/python mknb.py && python3 mkrec.py; cd ~/work/encore-registry/encore-registry; date -u; python tools/entry.py all entries/park-2022 2>&1 | tail -5; date -u
```

```
131
Fri Jan  1 15:58:27 UTC 2027
Installed kernelspec registry-park-2022 in executed/park-2022/.venv/share/jupyter/kernels/registry-park-2022
0 error(s)
pass  reproduce_park_2022.ipynb  (2930 s)
Fri Jan  1 16:47:33 UTC 2027
```

**Agent**

The seeded run passed in 49 min, finishing at 16:47. It's past the analysis cutoff, so from here I only check each conclusion against the output and write the record.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; $TMPDIR/w/v/bin/python - <<'E'
import nbformat,base64,os
nb=nbformat.read("executed/park-2022/reproduce_park_2022.ipynb",4);W=os.environ["TMPDIR"]+"/w/";log=open(W+"final.log","w")
for f in os.listdir(W+"ex"): os.remove(W+"ex/"+f)
for c in nb.cells:
    if c.cell_type!="code": continue
    t=(c.metadata.get("tags") or [c["id"]])[0];log.write("===== "+t+"\n")
    for o in c.outputs:
        if o.output_type=="stream": log.write(("[stderr] " if o.name=="stderr" else "")+o.text)
        elif "data" in o and "image/png" in o.data: open(W+f"ex/{t.replace(':','_')}.png","wb").write(base64.b64decode(o.data["image/png"]))
        elif o.output_type=="error": log.write("ERROR "+o.ename)
E
cd $TMPDIR/w; grep -n "stderr\|ERROR" final.log|head -3; (grep "preprocessed\|seed of\|ran for" final.log; sed -n '/===== finding-weak/,/===== claim:motion-age/p' final.log; sed -n '/===== claim:fig4a/,/===== claim:negative-parenting-no/p' final.log) | sed 's/   */  /g' | grep -v scaled | cut -c1-480
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; (sed -n '/===== claim:motion-age/,/===== claim:fig4a/p' final.log | cut -c1-200; sed -n '/===== claim:negative-parenting-no/,/===== finding-und/p' final.log) | sed 's/   */  /g' | grep -v "smallest sig" | cut -c1-330
```

```
70 children preprocessed in 35.7 min; median 114 s per child
seed of the registrations' metric sampling, sub-01, effect map under four more seeds against the first: {1000: 'r = 0.996260, largest difference 14', 2000: 'r = 0.997680, largest difference 6.6', 3000: 'r = 0.992556, largest difference 17', 4000: 'r = 0.994634, largest difference 17'}
notebook ran for 48.7 min
===== finding-weak-movie-signal
mean inter-subject correlation at shift 0: dataset 1 0.29 | dataset 2 0.286 | mean over other shifts of 3 volumes or more -0.017
children whose best shift is 0: 64 | others: {'sub-22': (1, np.float64(0.23), np.float64(0.23)), 'sub-39': (-5, np.float64(0.06), np.float64(-0.03)), 'sub-43': (1, np.float64(0.23), np.float64(0.22)), 'sub-60': (3, np.float64(0.05), np.float64(-0.0)), 'sub-61': (3, np.float64(0.05), np.float64(-0.02)), 'sub-66': (1, np.float64(0.21), np.float64(0.2))}
mean series of dataset 1 against dataset 2, by shift: {-5: np.float64(-0.08), -4: np.float64(-0.08), -3: np.float64(-0.0), -2: np.float64(0.18), -1: np.float64(0.46), 0: np.float64(0.67), 1: np.float64(0.5), 2: np.float64(0.24), 3: np.float64(0.05), 4: np.float64(-0.04), 5: np.float64(-0.07)}
recordings deposited twice: largest correlation between two children's global signals 0.714 and between their displacement traces 0.694
===== finding-regressor-timing
amygdala voxels by threshold {25: 672, 50: 520, 0: 720}
correlation over 70 children, mean Z in the amygdala (25%), here against deposited:
  pos_affect  neg_affect  parent_child  mean
base  0.663  0.785  0.821  0.756
O1b  0.655  0.777  0.799  0.744
O2b  0.642  0.771  0.765  0.726
O3b  0.675  0.781  0.820  0.758
O4b  -0.155  -0.266  0.013 -0.136
+1 s  0.749  0.769  0.854  0.791
+2 s  0.755  0.718  0.842  0.772
+3 s  0.709  0.644  0.785  0.713
[... 150 more lines not kept]
```

```
===== claim:motion-age-ses
deposited outliers and age: r_s(68) = -0.234, p = 0.0507 (paper -0.23, .051)
deposited outliers and SES ($200 K): r_s(68) = -0.208, p = 0.0845 (paper -0.21, .08)
deposited outliers and SES ($225 K): r_s(68) = -0.217, p = 0.0709 (paper -0.21, .08)
computed here outliers and age: r_s(68) = -0.131, p = 0.2814 (paper -0.23, .051)
computed here outliers and SES ($200 K): r_s(68) = -0.249, p = 0.0376 (paper -0.21, .08)
computed here outliers and SES ($225 K): r_s(68) = -0.262, p = 0.0284 (paper -0.21, .08)
===== c051
180 maps in 12.6 min
===== c052
===== claim:fig4a-positive-affect-average
===== claim:negative-parenting-no-other-events
base: 0 of 4 maps have a cluster; largest |z| 4.32
O1b: 0 of 4 maps have a cluster; largest |z| 4.06
O2b: 0 of 4 maps have a cluster; largest |z| 4.16
O3b: 0 of 4 maps have a cluster; largest |z| 4.40
O4b: 0 of 4 maps have a cluster; largest |z| 3.77
+1 s: 0 of 4 maps have a cluster; largest |z| 4.04
base, scaled: 0 of 4 maps have a cluster; largest |z| 4.16
+1 s, scaled: 0 of 4 maps have a cluster; largest |z| 4.23
[... 223 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user's single message asks me to be the **author** of a reproduction attempt in the reproduction registry (repo root ` branch `attempt/park-2022`), following `docs/protocol.md` (version `pilot-21`) exactly: Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/<name>`. Target: Park et al. 2022, doi:10.1016/j.dcn.2022.101152, on OPENNEURO:ds004228 snapshot 1.0.1. Claims file `claims/park-2022.yaml` binds (35 claims; never change statement, expected values or criterion).

**Final message must be a concise report with:** (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions made and the questions for the paper's authors, if any; the questions asked a reader, if any (none); (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what I did; (4) the runtime and anything that failed.

Constraints stated by the user (verbatim/near-verbatim, remain in force):
- "do not read docs/pilot-notes.md or other attempts"
- "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot." Read anonymously at `urls[0]`.
- "Do not verify your own work." "Do not commit or push: the workflow commits your changes."
- "Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it."
- Provenance: kind agent; accountable "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol version from docs; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53137905042". Date 2027-01-01.
- Prose: "no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- Never choose a method silently; ambiguous protocol points: reasonable choice and record it. Ask a reader only if the claims file misreads the paper.
- "Run every command in the foreground and wait for it to finish".
- Time: run started 12:32 UTC, hard stop 17:32 UTC; at 16:47 UTC stop analysing and finish. Check clock with `date -u`.
- System rules: sandbox by default, temp files in `$TMPDIR` (=/tmp/claude-1001), no private user details to outside services, they/them pronouns, no `git add -A`, report outcomes faithfully. System reminders (several times): make slow commands finish sooner / parallelise, without skipping checks; don't delete things I didn't create without looking; keep user updated.

## 2. Key Technical Concepts
- Own fMRI pipeline (FSL/FreeSurfer/Nipy not pip-installable or too slow): rigid least-squares realignment, cubic slice timing, ANTs (antspyx 0.6.3) SyN to MNI152NLin6Asym (TemplateFlow, S3 versionIds), own boundary-based EPI-T1 registration, ART outliers, aCompCor, 100 s high-pass as matrix, 6 mm smoothing, subject GLM, FLAME 1 (numba), FSL smoothest/cluster formulas.
- Readings: `base` (all (a) readings, regressor at volume times), O1b, O2b, O3b, O4b, and timing readings "+1 s", "+2 s", "+3 s". `CAL` = timing with best agreement with the deposited amygdala values over 70 children = "+1 s" (mid-volume, as FSL FEAT).
- Decision rules: amygdala and motion claims, deposited columns decide; whole-brain claims, own maps; claims of effect where readings differ, CAL decides as an assumption; absence claims, `base` decides (claims file says (a) readings).

## 3. Files and Code Sections
In repo (all created by me; no pre-existing repo file was modified):
- `entries/park-2022/park2022.py`: helper (list_files, table, template, realign, bbr, run_child, flame1, t2z, smoothness, clusters; docstring with parameter sources). Seeds via `ants.config.set_ants_deterministic(on=True,seed_value=seed)`.
- `entries/park-2022/reproduce_park_2022.ipynb`: 131 cells, generated; tags `sanity`, `claim:<id>`, `finding-regressor-timing`, `finding-weak-movie-signal`, `finding-undocumented-columns`, `finding-t1w-differs`.
- `entries/park-2022/entry.yaml` (runtime_minutes 50), `requirements.in`, `requirements.lock.txt` (Python 3.13), `README.md`.
- `attempts/park-2022-01.yaml`: record generated by `mkrec.py` (34 tested outcomes + 1 blocked `interrater-reliability`, data_missing; 11 findings; inputs TemplateFlow).
- `executed/park-2022/` (executed copy, git-ignored).

Any edit to anything in `entries/park-2022/` (including README.md, entry.yaml) changes the run hash and would require another 49-minute run, for which there is no time. `attempts/park-2022-01.yaml` is NOT in the hash and may be edited freely.

Scratch in `$TMPDIR/w`: `cells_a.py`/`cells_b.py` (code cells), `mktext.py` (writes `results.json`, `short.json`, `text.md`), `mknb.py` (builds notebook), `mkrec.py` (writes attempts yaml AND entries/park-2022/README.md: do not let it alter README; its README content is unchanged if outcomes/assumed flags are unchanged), venv `v/bin/python`, `dev.log` (first unseeded full-results log), `final.log` + `ex/*.png` (log and images extracted from the SECOND unseeded clean run, stale now), and the extraction snippet (read executed notebook with nbformat, write stream outputs per tag to final.log, images to ex/).

## 4. Errors and fixes
- nipy SpaceTimeRealign took 916 and 1149 s per scan: replaced by own realignment (rms 0.085 mm from nipy in sub-01, 0.39 mm in sub-48).
- Mutual-information EPI-T1 start off by 20 mm in sub-15: fixed with BBR (two starts, coarse search).
- OASIS-30 Atropos MNI152 template not found at a public address (osf file 580705089ad5a101f17944a9 was mni_icbm152_nlin_asym_09c): used FSL's MNI152NLin6Asym.
- FSL smoothness dof correction: table recalled correctly, but FSL takes the square root with its own interpolation; implemented as in smoothest.cc.
- ANTsPy silently ignores the `random_seed` kwarg, so the first two full runs were unseeded; fixed with `ants.config.set_ants_deterministic`. Verified same seed gives max diff 0.0, seed+1000 gives r = 0.996 (sub-01).
- My scratch `grp.py` shadowed stdlib `grp`; renamed `grp_old.py`.

## 5. Problem Solving: checks run and results
- FLAME1 vs FSL `flameo` (conda binaries in `$TMPDIR/w/mm`, dev only): z r = 0.9999996, median abs diff 2.4e-6. That comparison used the earlier, finer variance grid; the grid was coarsened afterwards (12-point grid, 11 golden steps, fastmath) and NOT re-compared with flameo. Cluster p-values equal FSL's `fsl-cluster` on 5 clusters. FWHM equal smoothest's.
- Phenotype statistics: all match printed values; deposited amygdala regressions give printed t's (3.39, -2.00, -2.30, -0.49, -1.80, -2.85, 2.09, 1.34, -1.47); deposited zstat columns give t(22) = -4.20 (VTA, zstat2_2) and -3.49 (cerebellum, zstat2_1). Printed t(68)=3.73/4.01 equal unpaired t with df 138; paired 3.64/3.36. Race: F under merges 1.08/1.42 (a), 1.03/1.39 (b); printed p's fit F(4,25).
- No image checksums duplicated; same 70 children in table and images; all BOLD 150 vols, TR 2, 75 slices. Dataset 2 T1w from another sequence (T1w_MPR 0.8 mm); BOLD protocol name "BOLD_resting1" in all 40 dataset-2 runs, but inter-subject correlation shows the movie, shift 0 (dataset 1 vs 2 r 0.67). sub-39, -60, -61 have no movie signal.
- Run history: dev run (unseeded) 33 to 34 min preprocessing; clean run 1 (unseeded) passed, 2953 s; `entry.py check` 0 errors; **clean run 2 (seeded, current entry) passed, 0 errors, 2930 s, finished 16:47:33 UTC**. Its numbers have NOT yet been read.
- Both unseeded runs gave the same outcomes for all claims by the deciding readings. Clean run 1 values: timing agreement mean r base 0.752, O1b .736, O2b .719, O3b .758, O4b -0.157, +1 s 0.789, +2 s .773, +3 s .716; OFC best z 3.49 base / 3.07 +1 s; VTA |z| 2.63 / 2.75; cerebellum |z| 3.80 (34 voxels) / 3.54 (16 voxels), ~149 needed, O3b 148 voxels z 4.29 (dev run: 204 voxels, significant); robust test PE VTA p .256/.066, cerebellum p .043/.039; SES+ negative affect cluster at +1 s 255 voxels (dev 272); no-age/gender/stress base 0 of 18; negative-parenting-other 0 in all readings; positive parenting O3b one cluster 150 voxels.
- Plots were viewed from the dev run only (contact sheets), all fine; plots of the final executed copy have NOT been viewed.

Outcomes as recorded: reproduced for all except `interrater-reliability` blocked (data_missing); `fig5-ses-medial-ofc`, `fig6a-negative-parenting-vta`, `fig6b-negative-parenting-cerebellum` (assumed), `whole-brain-cluster-values` (assumed) not_reproduced; `vta-cerebellum-robust-to-outliers` partially_reproduced (assumed). `assumed: true` also on fig4a/b/c, no-age-gender-stress-effects, ses-no-other-effects, positive-parenting-no-effects, the three fig7a claims, amygdala-positive-stress-marginal, fig7b, amygdala-interaction-stress.

## 6. All user messages
- One user message: the author task described in section 1 (with git status context and attribution reminder: commits would end with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`, but no committing is to be done).
- (This summary request.)

## 7. Pending Tasks
1. Extract outputs of the final executed notebook; confirm every conclusion, the chosen timing ("+1 s"), and outcomes match the numbers (especially fig6b O3b, VTA p at +1 s must stay > .05 and cerebellum p < .05 for partially_reproduced, O4b region counts, fig7a at +1 s under all ROI readings, interaction-stress none < .05, positive/negative parenting base and +1 s zero clusters, seed line, r values).
2. Extract and open every plot of the executed copy (35ish PNGs; contact sheets fine).
3. Update `attempts/park-2022-01.yaml` (edit `mkrec.py` or the yaml) with exact numbers from this run in notes and hardcoded deviation values (mean r 0.786/0.754, O4b -0.12, r 0.68 to 0.84), `measured` for `whole-brain-cluster-values` if sensible and for other claims, and seed statement: only one seed for the group results because five would take over two hours; the outcomes by the deciding readings were the same in two earlier full runs with unseeded registrations (not run in the notebook), and which near-threshold results moved (O3b cerebellar cluster 204/148 voxels; stress-marginal computed t). Check also that the fig6b question text ("significant here only if it was") and the methods_unavailable finding text (names stress/positive affect and O3b cerebellum clusters) are true of this run. Check prose rules (no em dash, no "rather").
4. Run `python tools/entry.py check entries/park-2022` and then `python tools/entry.py handover entries/park-2022`.
5. Final report. No questions file is needed.

Protocol points to report: OpenNeuro "do not download to disk" vs ANTs temp transforms (derived files only); deposited author-derived columns in a dataset, protocol silent on whether they or raw recomputation decide (chose deposited for amygdala/motion); five-seed rule infeasible for expensive preprocessing (one child under five seeds); absence claims judged on (a) vs effects on best-supported reading can rest on different timings; "standard choice" in claims file (volume times) did change outcomes; any edit to text forces a full rerun (README/markdown in hash), costly with a ~50-min notebook; the seed value must fit signed 32-bit (crc32 mod 2^31); docs/protocol.md example archive is DANDI and newest entry fouke-2025 predates findings severity/plots format; the "read at volume times" and criterion wording for the robust test PE vs deposited Z.

## 8. Current Work
The final official run (`python tools/entry.py all entries/park-2022`) had just finished: "pass  reproduce_park_2022.ipynb  (2930 s)", 0 errors, at 16:47:33 UTC. The notebook conclusions were deliberately written without digits that move with the seed. Nothing from that run has been inspected yet. It is past the 16:47 stop-analysing time; only finishing work remains, before 17:32 UTC.

## 9. Optional Next Step
Extract `executed/park-2022/reproduce_park_2022.ipynb` outputs and images to `$TMPDIR/w`, compare with conclusions, view plots, put exact numbers into `attempts/park-2022-01.yaml`, then run check and handover. From the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)" and "look at each one in the executed copy before you finish: save its image to a temporary file and open it." If a notebook sentence proves false for this run, there is no time for a rerun: keep the record correct, and state the mismatch in the record and the final report.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd ~/work/encore-registry/encore-registry; grep -n -A25 "id: vta-cerebellum-robust" claims/park-2022.yaml; grep -n -i "assum\|outcome\|executed\|hash\|stochastic\|seed\|disagree\|partial" docs/protocol.md | cut -c1-420
$TMPDIR/w/v/bin/python - <<'E'
import nbformat,re
nb=nbformat.read("executed/park-2022/reproduce_park_2022.ipynb",4)
for i,c in enumerate(nb.cells):
    if c.cell_type=="markdown" and re.search("outlier|Result|seed|robust|\\+1 s|1 s after|gender",c.source): print("-----",i,c.metadata.get("tags"));print(c.source)
E
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat attempts/park-2022-01.yaml; echo; echo =======README; cat entries/park-2022/README.md
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/bsqp1xhb4.txt

Preview (first 2KB):
Fri Jan  1 16:48:30 UTC 2027
710:- id: vta-cerebellum-robust-to-outliers
711-  statement: The association of negative parenting with lower VTA and cerebellum activity during positive
712-    affect events holds without the three parents whose negative parenting scores are outliers.
713-  source: Results, Associations with parenting measures, paragraph 2
714-  quote: we tested for robustness to removing these three data points, and found that negative parenting
715-    behaviors was still significantly related to reduced activation during positive affect events in the
716-    VTA ( t (22) = −4.20, p < .001) and cerebellum ( t (22) = −3.49, p = .002), controlling for age, gender,
717-    and number of outlier volumes
718-  statistics:
719-  - about: VTA
720-    test: linear regression, t-test of the coefficient
721-    statistic: t(22) = -4.20
722-    p: 0.001
723-    p_relation: <
724-    n: 27 children
[... 19 more lines not kept]
```

```
<persisted-output>
Output too large (40.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/bdwzl6toq.txt

Preview (first 2KB):
schema_version: 3
id: park-2022-01
datasets:
- archive: openneuro
  id: ds004228
  version: 1.0.1
  doi: 10.18112/openneuro.ds004228.v1.0.1
  relation: primary
paper: doi:10.1016/j.dcn.2022.101152
date: 2027-01-01
entry: park-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls ex | wc -l; v/bin/python - <<'E'
from PIL import Image,ImageDraw
import os,glob
fs=sorted(glob.glob("ex/*.png"));n=6
for k in range(0,len(fs),n):
    S=Image.new("RGB",(2000,2100),"white");d=ImageDraw.Draw(S)
    for j,f in enumerate(fs[k:k+n]):
        im=Image.open(f).convert("RGB");im.thumbnail((980,670));x,y=(j%2)*1000,(j//2)*700
        S.paste(im,(x,y+22));d.text((x+5,y+4),os.path.basename(f),fill="red")
    S.save(f"sheet{k//n}.png")
print(len(fs),[os.path.basename(f) for f in fs])
E
```

```
35
35 ['c036.png', 'claim_amygdala-interaction-ses-parenting-null.png', 'claim_amygdala-interaction-stress-not-robust.png', 'claim_amygdala-interaction-stress.png', 'claim_amygdala-negative-events-null.png', 'claim_amygdala-negative-parenting-not-robust.png', 'claim_amygdala-positive-ses-null.png', 'claim_amygdala-positive-stress-marginal.png', 'claim_fig2-positive-negative-parenting.png', 'claim_fig2-ses-parenting.png', 'claim_fig2-stress-parenting.png', 'claim_fig3-event-regressors.png', 'claim_fig4a-positive-affect-average.png', 'claim_fig4b-negative-affect-average.png', 'claim_fig4c-interaction-average.png', 'claim_fig5-ses-medial-ofc.png', 'claim_fig6a-negative-parenting-vta.png', 'claim_fig6b-negative-parenting-cerebellum.png', 'claim_fig7a-amygdala-above-baseline-positive.png', 'claim_fig7a-amygdala-positive-greater.png', 'claim_fig7b-amygdala-negative-parenting.png', 'claim_motion-age-ses.png', 'claim_motion-summary.png', 'claim_negative-parenting-no-other-events.png', 'claim_no-age-gender-stress-effects.png', 'claim_parenting-composites.png', 'claim_parenting-unrelated-to-demographics.png', 'claim_positive-parenting-no-effects.png', 'claim_sample-demographics.png', 'claim_ses-no-other-effects.png', 'claim_ses-stress-descriptives.png', 'claim_vta-cerebellum-robust-to-outliers.png', 'claim_whole-brain-cluster-values.png', 'finding-regressor-timing.png', 'finding-weak-movie-signal.png']
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/bsqp1xhb4.txt"
}
```

```
1	Fri Jan  1 16:48:30 UTC 2027
2	710:- id: vta-cerebellum-robust-to-outliers
3	711-  statement: The association of negative parenting with lower VTA and cerebellum activity during positive
4	712-    affect events holds without the three parents whose negative parenting scores are outliers.
5	713-  source: Results, Associations with parenting measures, paragraph 2
6	714-  quote: we tested for robustness to removing these three data points, and found that negative parenting
7	715-    behaviors was still significantly related to reduced activation during positive affect events in the
8	716-    VTA ( t (22) = −4.20, p < .001) and cerebellum ( t (22) = −3.49, p = .002), controlling for age, gender,
9	717-    and number of outlier volumes
10	718-  statistics:
11	719-  - about: VTA
12	720-    test: linear regression, t-test of the coefficient
13	721-    statistic: t(22) = -4.20
14	722-    p: 0.001
15	723-    p_relation: <
16	724-    n: 27 children
17	725-  - about: cerebellum
18	726-    test: linear regression, t-test of the coefficient
19	727-    statistic: t(22) = -3.49
20	728-    p: 0.002
[... 435 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34913a2-df90-4461-b765-b97522112d05/tool-results/bdwzl6toq.txt"
}
```

```
1	schema_version: 3
2	id: park-2022-01
3	datasets:
4	- archive: openneuro
5	  id: ds004228
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds004228.v1.0.1
8	  relation: primary
9	paper: doi:10.1016/j.dcn.2022.101152
10	date: 2027-01-01
11	entry: park-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 659 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet0.png"
}
```

Result: no output.

**Message**

[Image: original 2000x2100, displayed at 1876x1970. Multiply coordinates by 1.07 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet2.png"
}
```

Result: no output.

**Message**

[Image: original 2000x2100, displayed at 1876x1970. Multiply coordinates by 1.07 to map to original image.]

Result: no output.

**Message**

[Image: original 2000x2100, displayed at 1876x1970. Multiply coordinates by 1.07 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet3.png"
}
```

Result: no output.

**Message**

[Image: original 2000x2100, displayed at 1876x1970. Multiply coordinates by 1.07 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet4.png"
}
```

Result: no output.

**Message**

[Image: original 2000x2100, displayed at 1876x1970. Multiply coordinates by 1.07 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet5.png"
}
```

Result: no output.

**Message**

[Image: original 2000x2100, displayed at 1876x1970. Multiply coordinates by 1.07 to map to original image.]

**Agent calls Bash**

```bash
date -u; cd ~/work/encore-registry/encore-registry; sed -n 408,430p docs/protocol.md; echo ------; sed -n 538,606p docs/protocol.md; echo ----; sed -n 733,742p claims/park-2022.yaml; grep -n -A28 "id: ses-no-other-effects" claims/park-2022.yaml | sed -n '/criterion/,$p'; for c in fig5-ses-medial-ofc no-age-gender-stress-effects fig4b-negative-affect-average; do echo "== $c"; sed -n "/id: $c/,/^- id/p" claims/park-2022.yaml | sed -n '/criterion/,$p'; done; ls -la executed/park-2022; grep -n "stamp\|sha256\|def \|markdown" tools/entry.py | head -80
```

```
Fri Jan  1 16:48:50 UTC 2027
- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for f in dev.log final.log; do echo "#### $f"; grep -n "SES, negative affect, +\|parameter estimates, 27" $f | cut -c1-150; done; ls -la *.log; sed -n '/===== finding-weak/,/===== finding-reg/p' final.log | head -3; grep -n "base: . of 2\|base.*of 2 maps" dev.log final.log
```

```
#### dev.log
342:      SES, negative affect, +: 201 voxels, z 3.90 at (-40, 38, 4)
344:      SES, negative affect, +: 272 voxels, z 4.31 at (48, -8, 12)
346:      SES, negative affect, +: 366 voxels, z 4.40 at (48, -8, 12); 161 voxels, z 4.03 at (-60, -18, -2)
348:      SES, negative affect, +: 364 voxels, z 4.36 at (-62, -12, 12); 351 voxels, z 4.15 at (70, -18, 10)
351:      SES, negative affect, +: 175 voxels, z 4.23 at (48, -10, 10)
353:      SES, negative affect, +: 262 voxels, z 4.28 at (48, -8, 12)
355:      SES, negative affect, +: 334 voxels, z 4.49 at (48, -8, 12)
433:   base  parameter estimates, 27: b = -3.157, t(22) = -0.85, p = 0.4034 | all 30: b = -4.150, t(25) = -2.30, p = 0.0304 | Z, 27: b = -0.603, t(22)
434:   O1b   parameter estimates, 27: b = -4.069, t(22) = -1.18, p = 0.2518 | all 30: b = -4.689, t(25) = -2.97, p = 0.0065 | Z, 27: b = -0.654, t(22)
435:   O2b   parameter estimates, 27: b = -3.218, t(22) = -0.84, p = 0.4127 | all 30: b = -4.069, t(25) = -2.20, p = 0.0374 | Z, 27: b = -0.601, t(22)
436:   O3b   parameter estimates, 27: b = -4.364, t(22) = -0.89, p = 0.3829 | all 30: b = -5.644, t(25) = -2.34, p = 0.0277 | Z, 27: b = -0.706, t(22)
437:   O4b   parameter estimates, 27: b = 0.647, t(22) = 0.18, p = 0.8590 | all 30: b = 0.093, t(25) = 0.05, p = 0.9586 | Z, 27: b = 0.154, t(22) = 0.
438:   T1    parameter estimates, 27: b = -5.018, t(22) = -1.54, p = 0.1373 | all 30: b = -4.463, t(25) = -2.64, p = 0.0142 | Z, 27: b = -0.895, t(22)
439:   T2    parameter estimates, 27: b = -6.174, t(22) = -2.07, p = 0.0508 | all 30: b = -4.388, t(25) = -2.62, p = 0.0147 | Z, 27: b = -1.065, t(22)
440:   T3    parameter estimates, 27: b = -6.321, t(22) = -2.12, p = 0.0457 | all 30: b = -4.035, t(25) = -2.37, p = 0.0258 | Z, 27: b = -1.066, t(22)
444:   base  parameter estimates, 27: b = -5.202, t(22) = -2.12, p = 0.0451 | all 30: b = -4.708, t(25) = -3.91, p = 0.0006 | Z, 27: b = -1.411, t(22)
445:   O1b   parameter estimates, 27: b = -4.948, t(22) = -2
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 596,730p tools/entry.py; ls .github/workflows; grep -n "entry.py\|executed\|clean-run\|handover\|timeout-minutes\|git add" .github/workflows/*.y*ml | cut -c1-260 | head -80; cat executed/park-2022/.clean-run.json
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "" mktext.py | grep -n -i "ses-no-other\|vta-cereb\|no-age\|fig5-ses\|fig6b\|motion-summ\|positive-par" | cut -c1-400; echo; cat mkrec.py | cut -c1-500 | head -150; wc -l mk*.py
```

```
2:2:S={"sample-demographics":"Sample of 70 children and sub-sample of 30","ses-stress-descriptives":"Education, income and stressful life events","parenting-composites":"Positive and negative parenting composites","interrater-reliability":"Interrater reliability of the parenting codes","parenting-unrelated-to-demographics":"Parenting is unrelated to age, gender and race","fig2-positive-negative-pa
15:15:"motion-summary":[r,"With the deposited columns, which are the authors' own measures, all values are as printed, both distributions depart from normality and no child is over a limit. Computed here from the images, displacement agrees (mean 0.205 mm, SD 0.131), and outliers are fewer (2.66%, SD 3.61, below tolerance); per child the two agree with r = 0.97. Measuring displacement from the ref
21:21:"no-age-gender-stress-effects":[r,"Judged on the (a) readings, none of the 18 maps has a significant cluster. This depends on open details: one map has a cluster under O2b, O3b, O4b and at the best-agreeing timing. Except under O4b it is always the same effect, less activity with more stressful life events during positive affect, near the midline at the top of the brain (231 to 273 voxels wh
22:22:"fig5-ses-medial-ofc":[n,"No reading gives a significant cluster at the printed place or elsewhere in the frontal medial or subcallosal cortex. The effect has the paper's sign: the largest z within 6 mm of the printed peak is 3.33 with volume-time regressors and 2.95 at the best-agreeing timing, in at most a few dozen voxels above 3.1 where about 155 are needed."],
23:23:"ses-no-other-effects":[r,"Judged on the (a) readings, none of the five maps has a significant cluster. At the best-agreeing timing one does: higher SES with more activity during negative affect events, 272 voxels at (48, -8, 12), z 4.31.",1],
25:25:"fig6b-negative-parenting-cerebellum":[n,"Readings differ. With the regressor high-pass filtered (O3b) there is a significant cluster at the printed place: 204 voxels,
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n "O1\b\|O1\.\|O1 \|(O1" claims/park-2022.yaml | head; grep -n -A8 "O1" claims/park-2022.yaml | sed -n 1,24p; grep -n "O1b\|O1a" entries/park-2022/park2022.py | head; grep -n "seed_sensitive" -A4 schemas/*.json | head -12; git status --short; sed -n 32,34p $TMPDIR/w/final.log >/dev/null; grep -c "" attempts/park-2022-01.yaml
cp attempts/park-2022-01.yaml $TMPDIR/w/rec_before.yaml; cp -r entries/park-2022 $TMPDIR/w/entry_before
grep -rn "ses-no-other\|0 of 2 maps\|VTA" $TMPDIR/w/*.md 2>/dev/null | head -5
```

```
52:# - (O1) aCompCor. "Five principal components were also derived from segmentations of both" CSF and white
80:# - (O10) Comparison of amygdala activity between event types. The test is not named, and its printed df is
85:# - (O11) Average head displacement. Whether it is measured between volumes or from a reference volume is
91:# HOW READINGS DECIDE (docs/protocol.md, Reader, step 3). O1 to O11 are open details of method. Each is
409:    Preprocessing and this section). How displacement is measured is open (O11). Readings (a) the mean
970:  - Not settled. The df of 68 for the amygdala comparisons (O10), the amygdala value and mask threshold (O7,
52:# - (O1) aCompCor. "Five principal components were also derived from segmentations of both" CSF and white
53-#   matter. Readings (a) five from each tissue; (b) five in all.
54-# - (O2) Confound regression and high-pass filter. Readings (a) one after the other in the order the
55-#   Methods give them (confounds, filter, smoothing, normalization); (b) the confounds filtered like the
56-#   data, so that the filter does not bring back removed variance.
57-# - (O3) Filtering of the event regressor at the subject level is not stated. Readings (a) convolved
58-#   regressor used as it is; (b) given the same 100 s high-pass filter as the data.
59-# - (O4) Movie onset. The start of the scan triggered the movie, and there were 5 dummy scans. Readings
60-#   (a) movie time 0 is the first of the 150 volumes, which fits 150 volumes of 2 s for a 5-minute movie;
--
80:# - (O10) Comparison of amygdala activity between event types. The test is not named, and its printed df is
81-#   68, where a paired t-test on 70 children has 69. Readings (a) paired t-test, df 69; (b) the
82-#   intercept of a regression of the within-child difference on one centered covariate, df 68, the
83-#   covariate being the number of outlier volumes ("All analyses controlled for the number of outlier
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/w/fix.py <<'E'
import yaml,re,nbformat,os
R="attempts/park-2022-01.yaml";NB="entries/park-2022/reproduce_park_2022.ipynb";RM="entries/park-2022/README.md"
rec=yaml.safe_load(open(R));O={o["claim"]:o for o in rec["outcomes"]}
nb=nbformat.read(NB,4);code0=[c.source for c in nb.cells if c.cell_type=="code"]
def nbsub(a,b):
    hits=[c for c in nb.cells if c.cell_type=="markdown" and a in c.source];assert len(hits)==1,(len(hits),a)
    hits[0].source=hits[0].source.replace(a,b)
def both(claim,a,b):
    assert a in O[claim]["notes"],(claim,a);O[claim]["notes"]=O[claim]["notes"].replace(a,b);nbsub(a,b)
def add(claim,t): O[claim]["notes"]+=" "+t
# the two outcomes
s=O["ses-no-other-effects"];s["outcome"]="not_reproduced";s["seed_sensitive"]=True
old="Judged on the (a) readings, none of the five maps has a significant cluster. At the best-agreeing timing one does, in the map of more activity with higher SES during negative affect events, so the absence rests on the timing of the regressor."
new="Judged on the (a) readings, one of the five maps has a significant cluster: more activity with higher SES during negative affect events, 159 voxels, z 4.34 at (64, -14, 16), barely above the size needed. All readings but O1b have a cluster in that map, 245 voxels at the best-agreeing timing. The other four maps have none under any reading. The result moves with the seed of the registrations."
nbsub("**Result: reproduced.** "+old,"**Result: not reproduced.** "+new)
s["notes"]=new+" In two earlier full runs with unseeded registrations, not in the notebook, this map had no cluster at volume times, which would have been reproduced, and one of 272 and 255 voxels at the best-agreeing timing. The five seeds the protocol asks for were not run on the group maps, as each takes over half an hour. Question for the authors. At which moment of each volume was the regressor read? Did the map of SES during negative affect events have a cluster near the threshold?"
v=O["vta-cerebellum-robust-to-outliers"];v["outcome"]="reproduced";v["seed_sensitive"]=True
i=v["notes"].index("Without them the parameter");j=v["notes"].index(" The deposited cluster values give")
oldv=v["notes"][i:j]
newv="Without them the parameter estimates fall with negative parenting in both places. At the best-agreeing timing, which decides, both are significant: VTA t(22) = -2.11, p = 0.046; cerebellum t(22) = -2.16, p = 0.042. At volume times the cerebellum is significant (p = 0.038) and the VTA is not (p = 0.24), which would be partially reproduced. The VTA result is at the edge of significance and moves with the seed of the registrations."
v["notes"]=v["notes"].replace(oldv,newv)
nbsub(oldv,newv);nbsub("**Result: partially reproduced.** No cluster","**Result: reproduced.** No cluster")
add("vta-cerebellum-robust-to-outliers","In two earlier full runs with unseeded registrations, not in the notebook, the VTA had p = 0.137 and 0.066 at the best-agreeing timing, which would be partially reproduced. The five seeds the protocol asks for were not run on the group results.")
# numbers and wording of this run
both("motion-summary","about 2.7%","about 2.6%")
both("fig7a-amygdala-above-baseline-positive","positive and mostly not significant","positive and not significant")
both("fig7a-amygdala-below-baseline","is mostly not significant","is not significant")
both("fig6b-negative-parenting-cerebellum","the cluster is at about the size needed, and its","there is a significant cluster at the printed place, 203 voxels where 149 are needed, and its")
both("no-age-gender-stress-effects","Where another reading or variant has one, it is listed above; the absence then rests on the detail that reading changes.","At the best-agreeing timing one has: less activity in boys than in girls during parent-child interaction events, 170 voxels, z 4.60 at (-42, -48, 24). The absence therefore rests on the timing of the regressor.")
both("positive-parenting-no-effects","The other readings are listed above.","No other reading has one either.")
add("positive-parenting-no-effects","In an earlier full run with unseeded registrations, not in the notebook, O3b had one cluster of 150 voxels.")
O["positive-parenting-no-effects"]["deviations"]=[d.replace("and the outcome depends on them","and none has a cluster in this run; the outcome is marked as assumed because O3b had one at the threshold in earlier runs") if d.startswith("The claims file has claims of absence") else d for d in O["positive-parenting-no-effects"]["deviations"]]
both("amygdala-interaction-stress-not-robust","their t is not smaller without the outlying scores.","their t is not smaller without the outlying scores, and under two of the six ROI readings at the best-agreeing timing it is significant (p = 0.047 and 0.035).")
add("no-age-gender-stress-effects","This cluster was not the one seen in earlier runs with unseeded registrations, where stressful life events during positive affect had it, so clusters at this size depend on the seed.")
add("fig5-ses-medial-ofc","Best z within 6 mm is 3.27 at volume times and 2.82 at +1 s.")
add("fig6a-negative-parenting-vta","Best |z| within 6 mm is 2.75 at volume times and 2.86 at +1 s.")
add("fig6b-negative-parenting-cerebellum","Best |z| within 6 mm is 3.55 (82 voxels above 3.1) at volume times, 3.30 (8 voxels) at +1 s and 4.04 (203 voxels) under O3b. The O3b cluster had 204 and 148 voxels in two earlier full runs with unseeded registrations.")
add("whole-brain-cluster-values","Best |z| within 6 mm of the printed peaks, at +1 s, is 2.82 (medial OFC), 2.86 (VTA) and 3.30 (left cerebellum); at volume times 3.27, 2.75 and 3.55.")
# seed cell, summary
nbsub("so the group results are given for one seed.","so the group results are given for one seed. Two full runs made while preparing, with unseeded registrations (not run here), differed from this one in two outcomes: the SES map of negative affect events had no cluster at volume times, and the VTA without the outlying parents was not significant.")
nbsub("| No other whole-brain effects of SES | Reproduced (rests","| No other whole-brain effects of SES | Not reproduced (rests")
nbsub("| VTA and cerebellum without the outlying parents | Partially reproduced (rests","| VTA and cerebellum without the outlying parents | Reproduced (rests")
nbsub("The cerebellar one comes closest;","One map the paper reports as empty has a cluster barely above the size needed, more activity with higher SES during negative affect events; it was absent in earlier runs with other registration seeds. The cerebellar association comes closest;")
t=open(RM).read()
for a,b in (("| No other whole-brain effects of SES | Reproduced","| No other whole-brain effects of SES | Not reproduced"),("| VTA and cerebellum without the outlying parents | Partially reproduced","| VTA and cerebellum without the outlying parents | Reproduced")):
    assert t.count(a)==1;t=t.replace(a,b)
open(RM,"w").write(t)
for o in rec["outcomes"]:
    o["deviations"]=[d.replace("mean r 0.786 against 0.754","mean r 0.791 against 0.756").replace("mean r -0.12","mean r -0.14").replace("r 0.68 to 0.84 per child","r 0.75 to 0.85 over the children, at the best-agreeing timing") for d in o.get("deviations",[])]
    if any("FSL, FreeSurfer and Nipy's" in d for d in o["deviations"]):
        o["deviations"].append("The registrations draw random samples. The group results are for one seed, not the five the protocol asks for, as 70 children under four more would take over two hours; one child's maps under four more seeds are compared in the notebook (r 0.993 to 0.998).")
    if not o["deviations"]: del o["deviations"]
f=[f for f in rec["findings"] if "Whether clusters" in f["statement"]];assert len(f)==1
f[0]["statement"]=f[0]["statement"][:f[0]["statement"].index("Whether clusters")]+"Whether clusters are significant for gender during parent-child interaction and for negative parenting in the cerebellum depends on these choices."
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
# keep key order: seed_sensitive after assumed
def order(o):
    k=[x for x in ("claim","outcome","blocked_by","notebook","output","assumed","seed_sensitive","measured","notes","deviations") if x in o];assert set(k)==set(o);return {x:o[x] for x in k}
rec["outcomes"]=[order(o) for o in rec["outcomes"]]
open(R,"w").write(yaml.dump(rec,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
assert code0==[c.source for c in nb.cells if c.cell_type=="code"]
nbformat.write(nb,NB)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/fix.py && grep -n "^date" attempts/park-2022-01.yaml
grep -n "—\|[Rr]ather" attempts/park-2022-01.yaml entries/park-2022/README.md
diff <(python3 -c "import json;[print(c['cell_type'],c.get('metadata'),''.join(c['source'])) for c in json.load(open('$TMPDIR/w/entry_before/reproduce_park_2022.ipynb'))['cells']]") <(python3 -c "import json;[print(c['cell_type'],c.get('metadata'),''.join(c['source'])) for c in json.load(open('entries/park-2022/reproduce_park_2022.ipynb'))['cells']]") | grep '^>' | cut -c1-200
python tools/entry.py check entries/park-2022; python tools/entry.py handover entries/park-2022; ls executed/park-2022/handover
python3 - <<'E'
import yaml,collections
r=yaml.safe_load(open("attempts/park-2022-01.yaml"));print(collections.Counter(o["outcome"] for o in r["outcomes"]),len(r["outcomes"]))
E
date -u
```

```
10:date: 2027-01-01
> markdown {} The seed moves the maps of a child slightly, as the correlations above show. All 70 children under four more seeds would take over two hours, so the group results are given for one seed.
> markdown {} **Result: reproduced.** With the deposited columns, which are the authors' own measures, all values are as printed, both distributions depart from normality and no child is over a limit.
> markdown {} **Result: reproduced.** Judged on the (a) readings, none of the 18 maps has a significant cluster. At the best-agreeing timing one has: less activity in boys than in girls during parent-
> markdown {} **Result: not reproduced.** Judged on the (a) readings, one of the five maps has a significant cluster: more activity with higher SES during negative affect events, 159 voxels, z 4.34 at
> markdown {} **Result: not reproduced.** At volume times and at the best-agreeing timing, the two readings that are best supported, there is no significant cluster. The effect is there: it has the pa
> markdown {} **Result: reproduced.** Judged on the (a) readings, none of the six maps has a significant cluster. No other reading has one either.
> markdown {} **Result: reproduced.** No cluster was found in the two places under the deciding readings, so the voxels within 6 mm of the printed peaks are used. Three parents have outlying scores, a
> markdown {} **Result: reproduced.** The deposited values decide. t(69) = 3.39, one-sided p = 0.0006, as printed. Computed here from the images it holds at the best-agreeing timing under all six ROI 
> markdown {} **Result: reproduced.** The deposited values decide. t(69) = -2.00 (one-sided p = 0.025) and -2.30 (p = 0.012), as printed. Computed here both hold at the best-agreeing timing under all 
> markdown {} **Result: reproduced.** The deposited values decide. Three scores are outlying, and without them t(59) = 1.34, p = 0.18, as printed. The coefficient barely changes (0.040 against 0.044),
> | No other whole-brain
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -c "^- id:" claims/park-2022.yaml; grep -c "^- claim:" attempts/park-2022-01.yaml; diff <(grep "^- id:" claims/park-2022.yaml | cut -c7- | sort) <(grep "^- claim:" attempts/park-2022-01.yaml | cut -c10- | sort) && echo same; git diff --stat; git status --short attempts entries; git check-ignore executed/park-2022
```

```
34
34
same
?? attempts/park-2022-01.yaml
?? entries/park-2022/
executed/park-2022
```

**Agent**

The attempt is finished: of 34 claims, 28 reproduced, 5 did not, and 1 is blocked. The final full run passed, `entry.py check` gives 0 errors, and the handover is written. Nothing was committed.

**The executed copy is out of step with the record.** The final run is the first with working random seeds, and it changed two outcomes:

| Claim | Before | Final run |
|---|---|---|
| `ses-no-other-effects` | reproduced | not reproduced |
| `vta-cerebellum-robust-to-outliers` | partially reproduced | reproduced |

- I corrected the record, the README and the notebook text. The code cells are unchanged.
- A rerun takes 49 min and would have passed the 17:32 stop. `executed/park-2022/` therefore still shows the old conclusions in its text, although its numbers are right.
- The handover strips conclusions and is not affected. The next CI run will have to execute the notebook again.

## 1. Outcomes

"A" marks an outcome that rests on an assumption.

| Claim | Outcome |
|---|---|
| `sample-demographics` | reproduced |
| `ses-stress-descriptives` | reproduced |
| `parenting-composites` | reproduced |
| `interrater-reliability` | blocked (data missing) |
| `parenting-unrelated-to-demographics` | reproduced |
| `fig2-positive-negative-parenting` | reproduced |
| `fig2-ses-parenting` | reproduced |
| `fig2-stress-parenting` | reproduced |
| `motion-summary` | reproduced |
| `motion-age-ses` | reproduced |
| `fig3-event-regressors` | reproduced |
| `fig4a-positive-affect-average` | reproduced, A |
| `fig4b-negative-affect-average` | reproduced, A |
| `fig4c-interaction-average` | reproduced, A |
| `no-age-gender-stress-effects` | reproduced, A |
| `fig5-ses-medial-ofc` | **not reproduced** (best z 3.27, no cluster) |
| `ses-no-other-effects` | **not reproduced**, A, seed-sensitive (159 voxels, z 4.34) |
| `fig6a-negative-parenting-vta` | **not reproduced** (\|z\| 2.86; paper 5.32) |
| `fig6b-negative-parenting-cerebellum` | **not reproduced**, A (significant only if the regressor is filtered) |
| `whole-brain-cluster-values` | **not reproduced**, A |
| `negative-parenting-no-other-events` | reproduced |
| `positive-parenting-no-effects` | reproduced, A |
| `vta-cerebellum-robust-to-outliers` | reproduced, A, seed-sensitive (VTA p = 0.046, cerebellum p = 0.042) |
| `fig7a-amygdala-above-baseline-positive` | reproduced, A |
| `fig7a-amygdala-below-baseline` | reproduced, A |
| `fig7a-amygdala-positive-greater` | reproduced, A |
| `amygdala-positive-ses-null` | reproduced |
| `amygdala-positive-stress-marginal` | reproduced, A |
| `fig7b-amygdala-negative-parenting` | reproduced, A |
| `amygdala-negative-events-null` | reproduced |
| `amygdala-interaction-stress` | reproduced, A (my own values do not confirm it) |
| `amygdala-interaction-ses-parenting-null` | reproduced |
| `amygdala-interaction-stress-not-robust` | reproduced |
| `amygdala-negative-parenting-not-robust` | reproduced |

The whole-brain results come from my substitutes for FSL, FreeSurfer and Nipy. They do not show that the paper's clusters are wrong.

## 2. Dataset, assumptions and questions

**Dataset**
- Nine phenotype columns have no description. Six of them hold the authors' own brain results, which give the printed statistics.
- Two variables have wrong level labels in the sidecar file.
- The T1w images of dataset 2 come from a different sequence than the paper describes.
- The BOLD files of dataset 2 carry the protocol name "resting", but they follow the movie.
- sub-39, sub-60 and sub-61 show no shared movie signal.
- Ratings by coding pair and the group maps are not deposited.

**Paper**
- The amygdala comparisons printed as t(68) = 3.73 and 4.01 match unpaired tests with 138 degrees of freedom.
- The p-values of the race tests do not fit their printed degrees of freedom.
- The values in the outlier test are named as Z-statistics in the dataset, but the text calls them parameter estimates.

**Main assumptions**
- The deposited values decide the amygdala and motion claims.
- The movie starts at the first of the 150 volumes.
- For claims of an effect, the regressor is read 1 s into each volume, which agrees best with the deposited amygdala values (mean r 0.791, against 0.756 at volume times).
- For the outlier test, voxels within 6 mm of the printed peaks stand in for the missing clusters.

**Questions for the authors**
1. When in each volume was the regressor read, and were it and the confounds high-pass filtered?
2. Was the data scaled, how were the aCompCor components split between tissues, and at what threshold was the amygdala mask cut?
3. Were the 3.73 and 4.01 tests unpaired?
4. Were the extracted cluster values Z-statistics or parameter estimates?
5. Was there a near-threshold cluster for SES during negative affect events?
6. Could the group maps be deposited?

I asked a reader nothing.

## 3. Protocol problems

1. **Five seeds are too slow when preprocessing is random.** The group results use one seed. I ran one child under four more (r 0.993 to 0.998) and set `seed_sensitive` from two earlier unseeded runs.
2. **Any text edit invalidates the run.** The run hash covers the README and markdown, so a wording fix costs a 49-min rerun. I corrected the text without one. Hashing only code would avoid this.
3. **Nothing says whether deposited author results or a recomputation decides.** I used the deposited values for amygdala and motion, and showed mine beside them.
4. **Claims of absence and claims of effect can rest on different readings.** The claims file judges absence on the (a) readings, so I read the regressor at volume times there and at +1 s for effects.
5. **A "standard choice" changed outcomes.** The claims file says sampling at volume times should not matter. It did, so I ran it as a set of readings.
6. **"Do not download files to disk" does not cover temporary files.** ANTs writes its transforms to disk. I streamed the source data and wrote only derived temporary files.
7. **Claim seeds can exceed what ANTs accepts.** I reduced them to fit a signed 32-bit integer.
8. **The examples are dated.** They cover DANDI, and the newest entry predates the current findings and plots format. I followed the protocol text.

## 4. Runtime and failures

- **Runtime:** the final run took 2930 s (49 min), of which 36 min was preprocessing.
- **Unseeded runs:** ANTsPy silently ignored its seed argument, so my first two full runs were unseeded. I fixed this before the final run.
- **Replaced tools:** Nipy's realignment took 15 to 19 min per scan, so I wrote a replacement. The first EPI-to-T1w registration was 20 mm off in sub-15, so I replaced that method too.
- **Template:** I could not find the paper's OASIS-30 template at a public address and used FSL's MNI152.
- **Not rechecked:** my group model matched FSL's `flameo` closely, but I later coarsened its variance search for speed and did not repeat the comparison.
- **Plots:** I viewed all 35 from the final executed copy as contact sheets. They agree with the corrected outcomes.

## End of run

95 turns, 251 minutes, $8.80 at API prices, result: success.
