# feng-2021 · author · run 52992731876

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . claims entries attempts paper docs docs/archives; nproc; free -g; df -h .
```

**Agent calls Bash**

```bash
cat claims/feng-2021.yaml; wc paper/* -c; cat docs/archives/openneuro.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (90.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/986704be-373c-4ccd-9718-469948232790/tool-results/bebzjbh13.txt

Preview (first 2KB):
Thu Dec 31 16:06:16 UTC 2026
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
 "file_path": "claims/feng-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Feng, Gan, Yi, Ell, Roark, Wang, Wong & Chandrasekaran (2021), "Neural dynamics
2	# underlying the acquisition of distinct auditory category structures", NeuroImage,
3	# doi:10.1016/j.neuroimage.2021.118565. Data in OpenNeuro ds003764.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-31, protocol as stated in docs/protocol.md.
7	#
8	# Text read: paper/10.1016-j.neuroimage.2021.118565.txt, the paper as served by PubMed Central
9	# (PMC8785192, an author manuscript, flattened from JATS). It holds the main text, the Methods, the
10	# legends of Figures 1 to 6 and Table 1. No PDF or figure image was supplied, so nothing is read off a
11	# plot. The figure legends stand under the heading "Supplementary Material" in the text, but they are
12	# those of the main figures.
13	#
14	# Not supplied and not read: the supplement (NIHMS1769641-supplement-Supplementary_Material.docx,
15	# Figures S1 to S6). Europe PMC did not serve it. It holds the RDM construction (S1), the behavioural
16	# RSA fits (S2), diagrams and detailed results of the strategy models (S3), the feedback maps (S4), the
17	# sound maps (S5) and the inverted-U variants (S6). The main findings, their statistics and the Methods
18	# are in the main text, so claims were written. The claims whose maps are only in the supplement
19	# (figs4a, figs4b, figs5a, figs5b, figs5cd) and brsa-increases-over-blocks rest on the sentences of the
20	# Results. The results of the inverted-U variants (Figure S6B) are not stated in the text and have no
[... 1041 more lines not kept]
```

**Agent calls Bash**

```bash
ls . claims entries attempts paper docs docs/archives; nproc; free -g; df -h .; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (46.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/986704be-373c-4ccd-9718-469948232790/tool-results/b94fr6p96.txt

Preview (first 2KB):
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
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls paper; nproc; free -g; df -h . | tail -1; ls entries/fouke-2025 questions/feng* papers/datasets/feng* papers/author-notes/feng* 2>&1; cat papers/datasets/feng-2021.yaml
```

**Agent calls Bash**

```bash
wc README.md docs/design.md; head -c 9000 README.md; head -c 14000 docs/design.md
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
[... 80 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md | head -150; head -c 15000 attempts/fouke-2025-01.yaml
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
[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request,collections
q='query{snapshot(datasetId:"ds003764",tag:"1.0.5"){created description{Name BIDSVersion License Authors DatasetDOI ReferencesAndLinks} files(recursive:true){filename size annexed id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"content-type":"application/json"})
d=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
f=d.pop("files");print(d,len(f))
json.dump(f,open("files.json","w"))
import re
c=collections.defaultdict(lambda:[0,0])
for x in f:
    k=re.sub(r'\d+','#',x["filename"]);c[k][0]+=1;c[k][1]+=x["size"]or 0
for k,v in c.items(): print(v,k)
E
cd $TMPDIR && python3 ls.py | cut -c1-200 | head -300; which uv spm octave matlab
```

```
Exit code 1
{'created': '2023-02-15T13:42:20.000Z', 'description': {'Name': 'Functional magnetic resonance imaging data for the neural dynamics underlying the acquisition of distinct auditory categories', 'BIDSVe
[1, 362] CHANGES
[1, 1991] README
[1, 1382] dataset_description.json
[1, 23] .bidsignore
[1, 284] .gitattributes
[1, 353] task-categorization_bold.json
[1, 2896] task-categorization_events.json
[317, 35504] sub-#/ses-#/func/sub-#_ses-#_task-categorization_run-#_bold.json
[359, 13219597728] sub-#/ses-#/func/sub-#_ses-#_task-categorization_run-#_bold.nii
[360, 1056841] sub-#/ses-#/func/sub-#_ses-#_task-categorization_run-#_events.tsv
[14, 322966336] sub-#/ses-#/anat/sub-#_ses-#_T#w.nii
[2, 73646784] sub-#/ses-#/anat/sub-#_ses-#_task-categorization_run-#_bold.nii
[43, 4816] sub-#/ses-#/anat/sub-#_ses-#_task-categorization_run-#_bold.json
[42, 968899008] sub-#/ses-#/func/sub-#_ses-#_T#w.nii
[1, 11123] sourcedata/Participant_info.xlsx
[1, 1354999] sourcedata/Participants_behav.xlsx
[6, 220940352] metadata/stRSA_codes/func/sub-#_ses-#_task-categorization_run-#_bold.nii
[6, 17636] metadata/stRSA_codes/func/sub-#_ses-#_task-categorization_run-#_events.tsv
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > show.py <<'E'
import json,urllib.request,sys
f={x["filename"]:x for x in json.load(open("files.json"))}
for n in f:
    if n.startswith("codes/") or n in("CHANGES","README","dataset_description.json",".bidsignore","task-categorization_bold.json","task-categorization_events.json"):
        print("=====",n); print(urllib.request.urlopen(f[n]["urls"][0]).read().decode("utf8","replace"))
E
python3 show.py
```

```
===== CHANGES
1.0.5 2023-02-15
  - Data info updated
1.0.4 2023-02-15
  - Description of the data has been updated
1.0.3 2022-12-13
  - The dataset title has been changed
1.0.2 2022-12-13
  - The event .tsv files has been added. The MATLAB code for stimulus generation has been added.
1.0.1 2021-08-11
  - The raw behavioral data has been added.
1.0.0 2021-08-10
  - ver. 1.0

===== README
How people learn and represent auditory categories in the brain is a fundamental question in auditory neuroscience. Answering this question could provide insights into our understanding of the neurobiology of speech learning and perception. However, the neural mechanisms underlying auditory category learning are far from understood. We have revealed that the neural representations of auditory categories emerge during category training, and the type of category structures drives the emerging dynamics of the representations ​[1]​. The dataset introduced here was derived from ​[1]​, where we collected to examine the neural dynamics underlying the acquisition of two distinct category structures: rule-based (RB) and information-integration (II) categories. Participants were trained to categorize these auditory categories with trial-by-trial corrective feedback. The functional magnetic resonance imaging (fMRI) technique was used to assess the neural dynamics related to the category learning process. Sixty adult Mandarin native speakers were recruited for the fMRI experiment. They were assigned to either the RB (n = 30, 19 females) or II (n = 30, 22 females) learning task. Each task consisted of six training blocks where each consisting of 40 trials. Spatiotemporal multivariate representational similarity analysis has been used to examine the emerging patterns of neural representations during learning ​[1]​. This open-access dataset could potentially be reused to investigate a range of neural mechanisms (e.g., functional network organizations underlying learning of different structures of c
[... 671 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > anom.py <<'E'
import json,collections,re
f=json.load(open("files.json"))
p=[x for x in f if x["filename"].startswith("sub-")]
subs=sorted({x["filename"].split("/")[0] for x in p});print(len(subs),subs)
ids=collections.defaultdict(list)
for x in f:
    if x["filename"].endswith(".nii"): ids[x["id"]].append(x["filename"])
print("dups", [(k,v) for k,v in ids.items() if len(v)>1][:40])
print("ndup",sum(len(v)>1 for v in ids.values()), "within sub", sum(len([a for a in v if a.startswith('sub-')])>1 for v in ids.values()))
for s in subs:
    for r in range(1,7):
        for e in ("bold.nii","bold.json","events.tsv"):
            c=[x["filename"] for x in p if x["filename"].startswith(s+"/") and re.search(rf"run-0*{r}_{e}$",x["filename"])]
            if len(c)!=1 and e!="bold.json": print(s,r,e,c)
print(collections.Counter(x["size"] for x in p if x["filename"].endswith("bold.nii")))
print(collections.Counter(len([x for x in p if x["filename"].startswith(s+"/") and "T1w" in x["filename"]]) for s in subs), collections.Counter(x["filename"][-8:]+str(x["size"]) for x in p if "w.nii" in x["filename"]))
print([x["filename"] for x in f if "derivatives/" in x["filename"]][:10]); print(p[0]["urls"],[x["urls"] for x in f if x["filename"].startswith("derivatives/stRSA")][:4])
print([x["filename"] for x in p if x["filename"].startswith(subs[0]+"/")])
E
python3 anom.py
```

```
60 ['sub-01', 'sub-02', 'sub-03', 'sub-04', 'sub-05', 'sub-06', 'sub-07', 'sub-08', 'sub-09', 'sub-10', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-15', 'sub-16', 'sub-17', 'sub-18', 'sub-19', 'sub-20', 'sub-21', 'sub-22', 'sub-23', 'sub-24', 'sub-25', 'sub-26', 'sub-27', 'sub-28', 'sub-29', 'sub-30', 'sub-31', 'sub-32', 'sub-33', 'sub-34', 'sub-35', 'sub-36', 'sub-37', 'sub-38', 'sub-39', 'sub-40', 'sub-41', 'sub-42', 'sub-43', 'sub-44', 'sub-45', 'sub-46', 'sub-47', 'sub-48', 'sub-49', 'sub-50', 'sub-51', 'sub-52', 'sub-53', 'sub-54', 'sub-55', 'sub-56', 'sub-57', 'sub-58', 'sub-59', 'sub-60']
dups [('MD5E-s36823392--77a23c0b3c3c629f764ece5812775fc4.nii', ['sub-60/ses-01/func/sub-60_ses-01_task-categorization_run-01_bold.nii', 'sub-53/ses-01/anat/sub-60_ses-01_task-categorization_run-01_bold.nii', 'sub-52/ses-01/func/sub-60_ses-01_task-categorization_run-01_bold.nii', 'sub-44/ses-01/anat/sub-60_ses-01_task-categorization_run-01_bold.nii']), ('MD5E-s36823392--c19a4666a916168ed0d95d4b8cb7cc0f.nii', ['sub-60/ses-01/func/sub-60_ses-01_task-categorization_run-02_bold.nii', 'sub-52/ses-01/func/sub-60_ses-01_task-categorization_run-02_bold.nii', 'sub-44/ses-01/func/sub-60_ses-01_task-categorization_run-02_bold.nii']), ('MD5E-s36823392--03cb74b20af444828d3a6c8a08508932.nii', ['sub-60/ses-01/func/sub-60_ses-01_task-categorization_run-03_bold.nii', 'sub-52/ses-01/func/sub-60_ses-01_task-categorization_run-03_bold.nii', 'sub-44/ses-01/func/sub-60_ses-01_task-categorization_run-03_bold.nii']), ('MD5E-s36823392--442b11a22d4ec5e485d7ab4d68e993c7.nii', ['sub-60/ses-01/func/sub-60_ses-01_task-categorization_run-04_bold.nii', 'sub-52/ses-01/func/sub-60_ses-01_task-categorization_run-04_bold.nii', 'sub-44/ses-01/func/sub-60_ses-01_task-categorization_run-04_bold.nii']), ('MD5E-s36823392--83bc21fe121f7df90807933dcabec97f.nii', ['sub-60/ses-01/func/sub-60_ses-01_task-categorization_run-05_bold.nii', 'sub-52/ses-01/func/sub-60_ses-01_task-categorization_run-05_bold.nii', 'sub-44/ses-
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > cmp.py <<'E'
import json,urllib.request,collections
f=json.load(open("files.json"))
g=json.loads(urllib.request.urlopen("https://api.github.com/repos/OpenNeuroDatasets/ds003764/git/trees/1.0.5?recursive=1").read())
print(g["truncated"],g["sha"],len(g["tree"]))
gt={t["path"]:t for t in g["tree"] if t["type"]!="tree"}
json.dump(gt,open("git.json","w"))
F={x["filename"]:x for x in f}
print(len(gt),len(F),len(set(gt)-set(F)),len(set(F)-set(gt)))
print(sorted(set(gt)-set(F))[:60]);print(sorted(set(F)-set(gt))[:10])
import re
print(collections.Counter(re.sub(r"\d+","#",k) for k in gt).most_common(60))
# how folder vs file name relate
c=collections.Counter()
for k in F:
    m=re.match(r"(sub-\d+)/ses-01/(\w+)/(sub-\d+)_",k)
    if m: c[(m[1]==m[3],m[2],k[-8:])]+=1
print(c)
for u in [x for x in f if x["filename"].startswith("sub-01/")][:3]+[x for x in f if x["filename"].startswith("sourcedata")]: print(u)
q='query{snapshot(datasetId:"ds003764",tag:"1.0.5"){files{filename id directory urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"content-type":"application/json"})
for x in json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]: 
    if x["directory"]: print(x["filename"],x["id"])
E
python3 cmp.py 2>&1 | cut -c1-6000
```

```
False 4355c14361aa084965bcaf86217a18e1ca216e93 1446
1192 1461 1023 1292
['derivatives/Brain_maps/Fig. 3B_Feedback_group-by-block_Interaction.nii', 'derivatives/Brain_maps/Fig. 4A_stRSA_group_by_block_interaction.nii', 'derivatives/Brain_maps/Fig. 4A_stRSA_main_effect_of_block.nii', 'derivatives/Brain_maps/Fig. 4A_stRSA_main_effect_of_group.nii', 'derivatives/Brain_maps/Fig. 5A_stRSA_II_increasing_effect.nii', 'derivatives/Brain_maps/Fig. 6A_stRSA_RB_decreasing_effect.nii', 'derivatives/Brain_maps/Fig. 6B_stRSA_RB_Inverted-U_v1.nii', 'derivatives/Brain_maps/Fig. 6C_stRSA_RB_increasing_effect.nii', 'derivatives/Brain_maps/Fig. S6B_stRSA_RB_Inverted-U_v2.nii', 'derivatives/Brain_maps/Fig. S6B_stRSA_RB_Inverted-U_v3.nii', 'derivatives/RDM/RDM_II.mat', 'derivatives/RDM/RDM_II.tif', 'derivatives/RDM/RDM_RB.mat', 'derivatives/RDM/RDM_RB.tif', 'derivatives/bound_modeling/4cat_fitsummary.xlsx', 'derivatives/stRSA_codes/stRSA_sl_LSS.m', 'derivatives/stRSA_codes/stRSA_sl_LSS_permutation.m', 'metadata/Brain_maps/Fig. 3B_Feedback_group-by-block_Interaction.nii', 'metadata/Brain_maps/Fig. 4A_stRSA_group_by_block_interaction.nii', 'metadata/Brain_maps/Fig. 4A_stRSA_main_effect_of_block.nii', 'metadata/Brain_maps/Fig. 4A_stRSA_main_effect_of_group.nii', 'metadata/Brain_maps/Fig. 5A_stRSA_II_increasing_effect.nii', 'metadata/Brain_maps/Fig. 6A_stRSA_RB_decreasing_effect.nii', 'metadata/Brain_maps/Fig. 6B_stRSA_RB_Inverted-U_v1.nii', 'metadata/Brain_maps/Fig. 6C_stRSA_RB_increasing_effect.nii', 'metadata/Brain_maps/Fig. S6B_stRSA_RB_Inverted-U_v2.nii', 'metadata/Brain_maps/Fig. S6B_stRSA_RB_Inverted-U_v3.nii', 'metadata/RDM/RDM_II.mat', 'metadata/RDM/RDM_II.tif', 'metadata/RDM/RDM_RB.mat', 'metadata/RDM/RDM_RB.tif', 'metadata/bound_modeling/4cat_fitsummary.xlsx', 'metadata/stRSA_codes/stRSA_sl_LSS.m', 'metadata/stRSA_codes/stRSA_sl_LSS_permutation.m', 'sub-01/ses-01/anat/sub-01_ses-01_T1w.nii', 'sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_bold.json', 'sub-01/ses-01/fu
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > tree.py <<'E'
import json,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
def q(tree):
    a=f'(tree:"{tree}")' if tree else ''
    s='query{snapshot(datasetId:"ds003764",tag:"1.0.5"){files%s{filename id size directory urls}}}'%a
    for i in range(6):
        try:
            r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":s}).encode(),headers={"content-type":"application/json"})
            return json.load(urllib.request.urlopen(r,timeout=60))["data"]["snapshot"]["files"]
        except Exception as e: err=e; time.sleep(2*i+1)
    raise err
out={}
def walk(t,p,ex):
    lv=[(t,p)]
    while lv:
        res=list(ex.map(lambda a:(a[1],q(a[0])),lv)); lv=[]
        for p,fs in res:
            for f in fs:
                if f["directory"]: lv.append((f["id"],p+f["filename"]+"/"))
                else: out[p+f["filename"]]=f
t0=time.time()
with ThreadPoolExecutor(8) as ex: walk(None,"",ex)
print(len(out),time.time()-t0)
gt=json.load(open("git.json"));print(set(gt)^set(out))
import urllib.parse
bad=[(k,v["urls"][0]) for k,v in out.items() if urllib.parse.unquote(v["urls"][0].split("ds003764/")[1].split("?")[0])!=k]
print(len(bad),bad[:8]); print([k for k,v in out.items() if not v["urls"]])
json.dump(out,open("tree.json","w"))
import collections
c=collections.defaultdict(list)
for k,v in out.items():
    if v["size"]>1000: c[v["id"]].append(k)
print([v for v in c.values() if len(v)>1])
E
python3 tree.py 2>&1 | cut -c1-5000; date -u
```

```
1461 7.705285310745239
{'sub-45/ses-01/func/sub-45_ses-01_task-categorization_run-05_events.tsv', 'derivatives/stRSA_codes/stRSA_sl_LSS.m', 'sub-18/ses-01/func/sub-18_ses-01_task-categorization_run-05_bold.nii', 'sub-10/ses-01/func/sub-26_ses-01_task-categorization_run-01_bold.nii', 'sub-40/ses-01/func/sub-56_ses-01_task-categorization_run-02_bold.json', 'sub-25/ses-01/func/sub-41_ses-01_task-categorization_run-03_events.tsv', 'sub-37/ses-01/anat/sub-53_ses-01_task-categorization_run-01_bold.json', 'sub-31/ses-01/func/sub-49_ses-01_T1w.nii', 'derivatives/Brain_maps/func/sub-12_ses-01_task-categorization_run-03_events.tsv', 'derivatives/RDM/func/sub-14_ses-01_task-categorization_run-05_events.tsv', 'sub-09/ses-01/func/sub-09_ses-01_task-categorization_run-02_bold.json', 'sub-51/ses-01/func/sub-51_ses-01_task-categorization_run-02_events.tsv', 'sub-17/ses-01/func/sub-33_ses-01_task-categorization_run-03_bold.nii', 'sub-30/ses-01/func/sub-30_ses-01_task-categorization_run-06_events.tsv', 'sub-33/ses-01/func/sub-33_ses-01_task-categorization_run-04_events.tsv', 'sub-25/ses-01/func/sub-25_ses-01_task-categorization_run-06_events.tsv', 'sub-31/ses-01/func/sub-31_ses-01_task-categorization_run-05_events.tsv', 'sub-35/ses-01/func/sub-51_ses-01_task-categorization_run-04_bold.json', 'sub-33/ses-01/func/sub-33_ses-01_task-categorization_run-06_bold.json', 'sub-27/ses-01/func/sub-43_ses-01_task-categorization_run-02_bold.nii', 'sub-05/ses-01/func/sub-05_ses-01_task-categorization_run-01_bold.nii', 'sub-44/ses-01/func/sub-60_ses-01_task-categorization_run-04_events.tsv', 'sub-14/ses-01/func/sub-30_ses-01_task-categorization_run-05_bold.json', 'derivatives/Brain_maps/Fig. S6B_stRSA_RB_Inverted-U_v2.nii', 'sub-49/ses-01/func/sub-57_ses-01_task-categorization_run-03_bold.json', 'sub-29/ses-01/func/sub-29_ses-01_task-categorization_run-01_events.tsv', 'sub-21/ses-01/func/sub-21_ses-01_task-categorization_run-02_events.tsv', 'sub-28/ses-01/func/sub-28_ses-01_task-categorization_run-
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > t2.py <<'E'
import json,urllib.request,urllib.parse
from tree import q
E
sed -i 's/^out={}/if __name__!="__main__": raise SystemExit\nout={}/' tree.py
cat > t2.py <<'E'
import json,urllib.request,urllib.parse
src=open("tree.py").read().split("if __name__")[0]; exec(src)
gt=json.load(open("git.json")); out=json.load(open("tree.json"))
real={urllib.parse.unquote(v["urls"][0].split("ds003764/")[1].split("?")[0]):v for v in out.values()}
miss=[k for k in gt if k not in real]; print(len(miss)); print([m for m in miss if not m.endswith("bold.json")])
g=json.loads(urllib.request.urlopen("https://api.github.com/repos/OpenNeuroDatasets/ds003764/git/trees/1.0.5?recursive=1").read())
T={t["path"]:t["sha"] for t in g["tree"] if t["type"]=="tree"}
for p in ["derivatives","derivatives/Brain_maps","sub-01","sub-01/ses-01","sub-01/ses-01/func"]:
    print(p,T[p]); print("   ",[(f["filename"],f["id"][:12],(f["urls"] or [""])[0][-150:]) for f in q(T[p])][:11])
E
python3 t2.py | cut -c1-3500; curl -s "https://s3.amazonaws.com/openneuro.org?versions&prefix=ds003764/derivatives/" | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > manifest.py <<'E'
import io,tarfile,urllib.request,urllib.parse,re,json,collections
import xml.etree.ElementTree as ET
tb=urllib.request.urlopen("https://codeload.github.com/OpenNeuroDatasets/ds003764/tar.gz/refs/tags/1.0.5").read()
tf=tarfile.open(fileobj=io.BytesIO(tb)); keys={}; small={}
for m in tf.getmembers():
    p=m.name.split("/",1)[1] if "/" in m.name else ""
    if m.issym(): keys[p]=m.linkname.split("/")[-1]
    elif m.isfile(): small[p]=tf.extractfile(m).read()
print(len(tb),len(keys),len(small))
ns="{http://s3.amazonaws.com/doc/2006-03-01/}"; V=[]; km=vm=""
while True:
    u="https://s3.amazonaws.com/openneuro.org?versions&prefix=ds003764/"+(f"&key-marker={urllib.parse.quote(km)}&version-id-marker={urllib.parse.quote(vm)}" if km else "")
    r=ET.fromstring(urllib.request.urlopen(u).read())
    for v in r.findall(ns+"Version"): V.append((v.find(ns+"Key").text[9:],v.find(ns+"VersionId").text,int(v.find(ns+"Size").text),v.find(ns+"ETag").text.strip('"'),v.find(ns+"LastModified").text))
    if r.find(ns+"IsTruncated").text!="true": break
    km=r.find(ns+"NextKeyMarker").text; vm=r.find(ns+"NextVersionIdMarker").text
print(len(V)); by=collections.defaultdict(list)
for v in V: by[v[0]].append(v)
st=collections.Counter(); man={}
for p,k in keys.items():
    sz,md=re.match(r"MD5E-s(\d+)--([0-9a-f]+)",k).groups()
    c=[v for v in by[p] if v[2]==int(sz)]; e=[v for v in c if v[3]==md]
    st[(len(by[p]),len(c),len(e))]+=1; man[p]=dict(key=k,cands=[v[1] for v in (e or c)])
print(st)
kk=collections.defaultdict(list)
for p,k in keys.items(): kk[k].append(p)
print("dups",[v for v in kk.values() if len(v)>1]); print([p for p in keys if "sub-" not in p],[p for p in small if "sub-" not in p])
# agree with API urls where present
json.dump(man,open("man.json","w"))
import pickle; pickle.dump(small,open("small.pkl","wb"))
E
python3 manifest.py
```

```
305506 463 729
1203
Counter({(1, 1, 1): 463})
dups [['codes/stRSA_sl_LSS.m', 'derivatives/stRSA_codes/stRSA_sl_LSS.m', 'metadata/stRSA_codes/stRSA_sl_LSS.m'], ['codes/stRSA_sl_LSS_permutation.m', 'derivatives/stRSA_codes/stRSA_sl_LSS_permutation.m', 'metadata/stRSA_codes/stRSA_sl_LSS_permutation.m'], ['derivatives/Brain_maps/Fig. 3B_Feedback_group-by-block_Interaction.nii', 'metadata/Brain_maps/Fig. 3B_Feedback_group-by-block_Interaction.nii'], ['derivatives/Brain_maps/Fig. 4A_stRSA_group_by_block_interaction.nii', 'metadata/Brain_maps/Fig. 4A_stRSA_group_by_block_interaction.nii'], ['derivatives/Brain_maps/Fig. 4A_stRSA_main_effect_of_block.nii', 'metadata/Brain_maps/Fig. 4A_stRSA_main_effect_of_block.nii'], ['derivatives/Brain_maps/Fig. 4A_stRSA_main_effect_of_group.nii', 'metadata/Brain_maps/Fig. 4A_stRSA_main_effect_of_group.nii'], ['derivatives/Brain_maps/Fig. 5A_stRSA_II_increasing_effect.nii', 'metadata/Brain_maps/Fig. 5A_stRSA_II_increasing_effect.nii'], ['derivatives/Brain_maps/Fig. 6A_stRSA_RB_decreasing_effect.nii', 'metadata/Brain_maps/Fig. 6A_stRSA_RB_decreasing_effect.nii'], ['derivatives/Brain_maps/Fig. 6B_stRSA_RB_Inverted-U_v1.nii', 'metadata/Brain_maps/Fig. 6B_stRSA_RB_Inverted-U_v1.nii'], ['derivatives/Brain_maps/Fig. 6C_stRSA_RB_increasing_effect.nii', 'metadata/Brain_maps/Fig. 6C_stRSA_RB_increasing_effect.nii'], ['derivatives/Brain_maps/Fig. S6B_stRSA_RB_Inverted-U_v2.nii', 'metadata/Brain_maps/Fig. S6B_stRSA_RB_Inverted-U_v2.nii'], ['derivatives/Brain_maps/Fig. S6B_stRSA_RB_Inverted-U_v3.nii', 'metadata/Brain_maps/Fig. S6B_stRSA_RB_Inverted-U_v3.nii'], ['derivatives/RDM/RDM_II.mat', 'metadata/RDM/RDM_II.mat'], ['derivatives/RDM/RDM_II.tif', 'metadata/RDM/RDM_II.tif'], ['derivatives/RDM/RDM_RB.mat', 'metadata/RDM/RDM_RB.mat'], ['derivatives/RDM/RDM_RB.tif', 'metadata/RDM/RDM_RB.tif'], ['derivatives/bound_modeling/4cat_fitsummary.xlsx', 'metadata/bound_modeling/4cat_fitsummary.xlsx']]
['codes/generate_sounds/four_proper_myRipple.m', 'codes/gener
[... 1 more lines not kept]
```

**Agent**

Every annexed file matches exactly one object version by MD5, and no recording was deposited twice. Now the behaviour and the derivatives.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.12 v && uv pip install -q -p v numpy scipy pandas nibabel openpyxl statsmodels nilearn scikit-learn matplotlib numba joblib && cat > d1.py <<'E'
import json,io,pickle,urllib.request,urllib.parse,hashlib,pandas as pd,numpy as np,nibabel as nib,scipy.io as sio
man=json.load(open("man.json")); small=pickle.load(open("small.pkl","rb"))
def get(p):
    m=man[p]; b=urllib.request.urlopen("https://s3.amazonaws.com/openneuro.org/ds003764/"+urllib.parse.quote(p)+"?versionId="+m["cands"][0]).read()
    assert hashlib.md5(b).hexdigest() in m["key"]; return b
pd.set_option("display.width",250,"display.max_columns",50)
for p in ["sourcedata/Participant_info.xlsx","sourcedata/Participants_behav.xlsx","derivatives/bound_modeling/4cat_fitsummary.xlsx"]:
    for n,d in pd.read_excel(io.BytesIO(get(p)),sheet_name=None).items():
        print("==",p,n,d.shape); print(d.head(8)); print(d.describe(include="all").T)
for r in ("II","RB"):
    m=sio.loadmat(io.BytesIO(get(f"derivatives/RDM/RDM_{r}.mat"))); print({k:(v.shape,v.dtype,np.nanmin(v),np.nanmax(v)) if hasattr(v,"shape") and v.dtype.kind in "fiu" else v for k,v in m.items()})
for p in man:
    if p.startswith("derivatives/Brain"):
        im=nib.Nifti1Image.from_bytes(get(p)); d=np.asarray(im.dataobj); print(p[23:],im.shape,im.header["descrip"],im.affine.tolist()[:3]); print("  nz",(np.nan_to_num(d)!=0).sum(),np.nanmin(d[d!=0]),np.nanmax(d),np.isnan(d).sum())
im=nib.Nifti1Image.from_bytes(get("sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_bold.nii")); print(im.header)
im=nib.Nifti1Image.from_bytes(get("sub-01/ses-01/anat/sub-01_ses-01_T1w.nii")); print(im.header)
print(small["sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_events.tsv"].decode()[:900]); print(small["sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_bold.json"])
E
v/bin/python d1.py
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 75000 | fold -s -w 400 | grep -n -i -A200 "2\. Methods\|Materials and methods" | head -330
```

```
== sourcedata/Participant_info.xlsx subj_info (60, 4)
      Sub CatStruct Gender  Age
0  sub-01        ii      M   20
1  sub-02        rb      M   22
2  sub-03        ii      F   20
3  sub-04        ii      F   21
4  sub-05        rb      F   20
5  sub-06        rb      F   20
6  sub-07        ii      F   20
7  sub-08        rb      M   21
          count unique     top freq       mean       std   min   25%   50%   75%   max
Sub          60     60  sub-01    1        NaN       NaN   NaN   NaN   NaN   NaN   NaN
CatStruct    60      2      ii   30        NaN       NaN   NaN   NaN   NaN   NaN   NaN
Gender       60      2       F   41        NaN       NaN   NaN   NaN   NaN   NaN   NaN
Age        60.0    NaN     NaN  NaN  21.233333  2.061484  18.0  20.0  21.0  23.0  28.0
== sourcedata/Participants_behav.xlsx rawdata (14400, 15)
  subject code  block structure  trial                        sound  item  category  stim_onset  feedback_onset  stim.RESP  stim.ACC  stim.RT  handresp   tempMod   specMod
0       sub-01      1        ii      1  stim/stim_ii_forty_2_18.wav    18         2      14.361          18.627        1.0         0      926         2  5.684172  0.781847
1       sub-01      1        ii      2  stim/stim_ii_forty_2_16.wav    16         2      21.827          25.526        2.0         1     1132         2  6.317220  1.041069
2       sub-01      1        ii      3  stim/stim_ii_forty_3_26.wav    26         3      29.326          33.309        3.0         1     1017         1  6.005396  0.328725
[... 181 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=$(ls paper/*.txt); wc $F; python3 - "$F" <<'E'
import sys,re
t=open(sys.argv[1]).read()
i=t.find("## Experimental design and Stimuli"); print(t[i:i+24000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=$(ls paper/*.txt); python3 - "$F" <<'E'
import sys,re
t=open(sys.argv[1]).read()
i=t.find("## Results"); j=t.find("## Discussion"); print(t[i:j][:21000])
i=t.find("Table 1"); 
for m in re.finditer(r"Table 1|Figure \d\.|Fig\. 3\.",t): pass
k=t.find("Supplementary Material"); print(t[k:k+9000])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -c "
from scipy import stats as s
for d in (140,143,145,116,150,115,290,240,288,232,348,300,285,235): print(d, round(s.t.ppf(.995,d),4), round(s.f.ppf(.995,1,d),4))
"
```

Result: not kept, because it reads the paper's text.

```
140 2.6114 8.1351
143 2.6106 8.1296
145 2.6102 8.1261
116 2.6189 8.1894
150 2.609 8.1177
115 2.6193 8.1922
290 2.5929 8.0014
240 2.5965 8.0271
288 2.593 8.0023
232 2.5972 8.0323
348 2.59 7.9809
300 2.5923 7.9973
285 2.5932 8.0036
235 2.5969 8.0303
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; uv pip install -q -p v antspyx templateflow 2>&1 | tail -3; v/bin/python -c "
import ants,nilearn;print(ants.__version__,nilearn.__version__)"
for u in https://www.gin.cnrs.fr/wp-content/uploads/aal2_for_SPM12.tar.gz https://www.gin.cnrs.fr/wp-content/uploads/AAL3v2_for_SPM12.tar.gz https://www.gin.cnrs.fr/AAL_files/aal2_for_SPM12.tar.gz https://www.gin.cnrs.fr/AAL_files/aal_for_SPM12.tar.gz "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_T1w.nii.gz" "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz" "https://raw.githubusercontent.com/spm/spm12/r7771/toolbox/OldNorm/T1.nii" "https://raw.githubusercontent.com/spm/spm12/r7771/tpm/TPM.nii" "https://raw.githubusercontent.com/neurolabusc/niivue-images/main/aal.nii.gz"; do echo "$(curl -sIL -m 20 -o /dev/null -w '%{http_code} %{size_download}' "$u") $(curl -sIL -m 20 "$u" | grep -i content-length | tail -1) $u"; done
curl -s "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02" | grep -o "<Key>[^<]*" | head -30
curl -s "https://api.github.com/search/repositories?q=AAL2+atlas" | grep full_name | head
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > b1.py <<'E'
import io,pickle,pandas as pd,numpy as np,scipy.io as sio
from scipy import stats
exec(open("d1.py").read().split("pd.set_option")[0])
b=pd.read_excel(io.BytesIO(get("sourcedata/Participants_behav.xlsx"))); b.to_pickle("behav.pkl")
b.columns=[c.replace("subject code","sub").replace("stim.","") for c in b.columns]
print(b.isna().sum().to_dict(), "acc consistent",((b.RESP==b.category)==(b.ACC==1)).mean(), "RT0",(b.RT==0).sum(), "RT0 & resp", ((b.RT==0)&b.RESP.notna()).sum(), b.RT[b.RT>0].min(),(b.RT>=2000).sum())
# events vs xlsx
ev=[]
for s in sorted(b["sub"].unique()):
    for r in range(1,7):
        e=pd.read_csv(io.BytesIO(small[f"{s}/ses-01/func/{s}_ses-01_task-categorization_run-0{r}_events.tsv"]),sep="\t"); e["sub"]=s;e["block"]=r; ev.append(e)
ev=pd.concat(ev); so=ev[ev.trial_type=="sound"].reset_index(drop=True); fb=ev[ev.trial_type=="feedback"].reset_index(drop=True)
bb=b.sort_values(["sub","block","stim_onset"]).reset_index(drop=True)
print(len(so),len(fb),ev.trial_type.unique(), "onset diff",abs(so.onset-bb.stim_onset).max(),abs(fb.onset-bb.feedback_onset).max(),"item",(so.item==bb.item).mean(),"resp",(so["stim.RESP"]==bb.RESP.fillna(0)).mean(),"RT",abs(so["stim.RT"]*1000-bb.RT).max(),"struct",(so.structure==bb.structure).mean())
print("onset phase in TR",(so.onset%2.5).describe().to_dict(),"isi",(fb.onset-so.onset).describe().to_dict())
print(bb.groupby(["sub","block"]).size().value_counts(), (bb.groupby(["sub","block"]).item.nunique()==40).all())
# param check
for r in ("ii","rb"):
    p=np.array([l.split() for l in small.get(f"codes/generate_sounds/stim_{r}_forty.txt",get(f"codes/generate_sounds/stim_{r}_forty.txt")).decode().splitlines() if l.strip()],float)
    it=b[b.structure==r].groupby("item")[["category","tempMod","specMod"]].first(); u=b[b.structure==r].groupby("item")[["category","tempMod","specMod"]].nunique().max()
    print(r,u.to_dict(),abs(4*(10/4)**p[:,1]-it.tempMod).max(),abs(.25*(1.33/.25)**p[:,2]-it.specMod).max(),(p[:,0]==it.category).all())
    from scipy.spatial.distance import pdist,squareform
    D=sio.loadmat(io.BytesIO(get(f"derivatives/RDM/RDM_{r.upper()}.mat")))["DSM"]; iu=np.triu_indices(40,1)
    for n,X in (("raw",it[["specMod","tempMod"]].values),("log",np.log(it[["specMod","tempMod"]].values))):
        d=pdist(X,"seuclidean",V=X.var(0,ddof=1)); print("  RDM",n,abs(d-D[iu]).max(),np.corrcoef(d,D[iu])[0,1])
def an(df,y):
    df=df.copy(); import statsmodels.formula.api as smf; import statsmodels.api as sm
    m=smf.ols(f"{y}~C(g,Sum)*C(block,Sum)",df).fit(); return sm.stats.anova_lm(m,typ=3).round(4)
acc=b.groupby(["structure","sub","block"]).agg(a=("ACC","mean")).reset_index(); v=b[b.RESP.notna()].groupby(["sub","block"]).ACC.mean(); acc["b"]=[v[(s,k)] for s,k in zip(acc["sub"],acc.block)]
rt=b[b.RT>0].groupby(["sub","block"]).RT.mean(); acc["rt"]=[rt[(s,k)] for s,k in zip(acc["sub"],acc.block)]
rc=b[(b.RT>0)&(b.ACC==1)].groupby(["sub","block"]).RT.mean(); acc["rtc"]=[rc.get((s,k),np.nan) for s,k in zip(acc["sub"],acc.block)]
acc["rt0"]=b.groupby(["structure","sub","block"]).RT.mean().values
acc["g"]=acc.structure
for y in ("a","b","rt","rtc","rt0"):
    w=acc.pivot(index="sub",columns="block",values=y); g=acc.groupby("sub").g.first()
    print("##",y,w.groupby(g).mean().round(3).to_string(),"both",w.mean()[[1,6]].round(4).tolist(),"grp",w.mean(axis=1).groupby(g).mean().tolist())
    for k in("ii","rb"): print(k,stats.ttest_rel(w[g==k][6],w[g==k][1]))
    print(an(acc,y))
f=pd.read_excel(io.BytesIO(get("derivatives/bound_modeling/4cat_fitsummary.xlsx"))); f.to_pickle("fit.pkl")
print(pd.crosstab(f.CatStruct,f.ModelType)); print(pd.crosstab([f.ModelSubType,f.ModelNum,f.nParams],f.CatStruct)); 
E
v/bin/python b1.py
```

Result: the fetched text is not kept.

```
{'sub': 0, 'block': 0, 'structure': 0, 'trial': 0, 'sound': 0, 'item': 0, 'category': 0, 'stim_onset': 0, 'feedback_onset': 0, 'RESP': 693, 'ACC': 0, 'RT': 0, 'handresp': 0, 'tempMod': 0, 'specMod': 0} acc consistent 1.0 RT0 693 RT0 & resp 0 98 0
14400 14400 <StringArray>
['sound', 'feedback']
Length: 2, dtype: str onset diff 0.0 0.0 item 1.0 resp 1.0 RT 1.1368683772161603e-13 struct 1.0
onset phase in TR {'count': 14400.0, 'mean': 1.808920763888889, 'std': 0.018563601630054365, 'min': 1.76400000000001, '25%': 1.796999999999997, '50%': 1.8059999999999974, '75%': 1.8170000000000073, 'max': 2.469999999999999} isi {'count': 14400.0, 'mean': 3.6708754861111115, 'std': 0.5476825682377869, 'min': 2.4499999999999993, '25%': 3.25, '50%': 3.75, '75%': 4.116, 'max': 4.4830000000000325}
40    360
Name: count, dtype: int64 True
ii {'category': 1, 'tempMod': 1, 'specMod': 1} 4.948734755316764e-10 4.745085990798259e-10 True
  RDM raw 8.43769498715119e-15 1.0
  RDM log 0.6721574062420697 0.9610633139211164
rb {'category': 1, 'tempMod': 1, 'specMod': 1} 4.971676403897618e-10 4.913173756726508e-10 True
  RDM raw 1.021405182655144e-14 0.9999999999999999
  RDM log 0.4493602356814046 0.9818162243688444
## a block      1      2      3      4      5     6
g                                             
ii     0.314  0.408  0.438  0.457  0.441  0.46
rb     0.282  0.371  0.387  0.418  0.439  0.45 both [0.2983, 0.455] grp [0.41958333333333336, 0.39111111111111113]
ii TtestResult(statistic=np.float64(5.3816514061360525), pvalue=np.float64(8.784707212604833e-06), df=np.int64(29))
rb TtestResult(statistic=np.float64(6.600969571657893), pvalue=np.float64(3.107625356349587e-07), df=np.int64(29))
                          sum_sq     df          F  PR(>F)
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > lme.py <<'E'
import numpy as np
from scipy import stats
from scipy.optimize import minimize
def lme(Y,g,slope=False,coding="sum"):
    """Y sub x 6, g 0/1. REML LME, F with 348 residual df."""
    n,k=Y.shape; t=np.arange(1,k+1)-(k+1)/2
    Z=np.c_[np.ones(k),t] if slope else np.ones((k,1))
    C=np.eye(k)[:,1:].copy()
    if coding=="sum": C=np.vstack([np.eye(k-1),-np.ones(k-1)])
    G=(np.where(g==1,-1.,1.) if coding=="sum" else (g==1).astype(float))
    X=np.stack([np.c_[np.ones(k),np.full(k,a),C,a*C] for a in G]); p=X.shape[2]
    def parts(th):
        if slope: L=np.array([[np.exp(th[0]),0],[th[1],np.exp(th[2])]]); V=Z@L@L.T@Z.T
        else: V=np.exp(2*th[0])*np.ones((k,k))
        V=V+np.eye(k); Vi=np.linalg.inv(V)
        A=np.einsum("nki,kl,nlj->ij",X,Vi,X); b=np.einsum("nki,kl,nl->i",X,Vi,Y); be=np.linalg.solve(A,b)
        r=Y-np.einsum("nki,i->nk",X,be); q=np.einsum("nk,kl,nl->",r,Vi,r); s2=q/(n*k-p)
        ll=(n*k-p)*np.log(s2)+n*np.linalg.slogdet(V)[1]+np.linalg.slogdet(A)[1]
        return ll,be,A,s2
    best=min((minimize(lambda th:parts(th)[0],x0,method="Nelder-Mead",options=dict(maxiter=4000,xatol=1e-7,fatol=1e-9)) for x0 in (([-.5,0,-1.5],[0,0,-3],[0,-.1,-1]) if slope else ([-.5],[0.]))),key=lambda r:r.fun)
    _,be,A,s2=parts(best.x); cov=np.linalg.inv(A)*s2; out={}
    for nme,ix in (("group",[1]),("block",range(2,k+1)),("inter",range(k+1,2*k))):
        ix=list(ix); F=be[ix]@np.linalg.solve(cov[np.ix_(ix,ix)],be[ix])/len(ix); out[nme]=(F,stats.f.sf(F,len(ix),n*k-p))
    return out
E
cat > b2.py <<'E'
import pandas as pd,numpy as np
from scipy import stats
from scipy.spatial.distance import pdist
from lme import lme
b=pd.read_pickle("behav.pkl"); b.columns=[c.replace("subject code","sub").replace("stim.","") for c in b.columns]
g=(b.groupby("sub").structure.first()=="rb").astype(int).values
pv=lambda s:s.unstack().values
M={"accA":pv(b.groupby(["sub","block"]).ACC.mean()),"accB":pv(b[b.RESP.notna()].groupby(["sub","block"]).ACC.mean()),"rt_resp":pv(b[b.RT>0].groupby(["sub","block"]).RT.mean()),"rt_corr":pv(b[(b.RT>0)&(b.ACC==1)].groupby(["sub","block"]).RT.mean()),"rt_zero":pv(b.groupby(["sub","block"]).RT.mean())}
iu=np.triu_indices(40,1); D={}
it=b.groupby(["structure","item"])[["specMod","tempMod"]].first()
for s in("ii","rb"):
    X=it.loc[s].values; D[s,"log"]=pdist(np.log(X),"seuclidean"); D[s,"raw"]=pdist(X,"seuclidean")
for k in("log","raw"): print("RDM II-RB",k,stats.pearsonr(D["ii",k],D["rb",k]),stats.spearmanr(D["ii",k],D["rb",k])[0])
for k in("log","raw"):
  for miss in("drop","cat"):
    R=np.full((60,6),np.nan)
    for (i,(s,d)) in enumerate(b.groupby("sub")):
        for bl,e in d.groupby("block"):
            r=e.sort_values("item").RESP.fillna(0).values; c=(r[iu[0]]!=r[iu[1]]).astype(float)
            ok=(r[iu[0]]>0)&(r[iu[1]]>0) if miss=="drop" else np.ones(780,bool)
            R[i,bl-1]=stats.spearmanr(c[ok],D[e.structure.iloc[0],k][ok])[0]
    M[f"brsa_{k}_{miss}"]=R; M[f"brsaz_{k}_{miss}"]=np.arctanh(R)
for n,Y in M.items():
    print("##",n,"ii",Y[g==0].mean(0).round(3),"rb",Y[g==1].mean(0).round(3))
    for sl in(0,1):
        for c in("sum","ref"):
            print("  ","slope" if sl else "int  ",c,{k:(round(v[0],3),round(v[1],4)) for k,v in lme(Y,g,sl,c).items()})
E
v/bin/python b2.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > atl.py <<'E'
import io,tarfile,urllib.request,nibabel as nib,numpy as np,hashlib,gzip
b=urllib.request.urlopen("https://www.gin.cnrs.fr/wp-content/uploads/aal2_for_SPM12.tar.gz").read(); print(hashlib.md5(b).hexdigest())
t=tarfile.open(fileobj=io.BytesIO(b)); print(t.getnames())
for m in t.getmembers():
    if m.name.endswith((".nii",".nii.gz")):
        x=t.extractfile(m).read(); x=gzip.decompress(x) if m.name.endswith("gz") else x
        i=nib.Nifti1Image.from_bytes(x); print(m.name,i.shape,i.affine,len(np.unique(i.dataobj)))
    if m.name.endswith((".txt")): print(t.extractfile(m).read().decode("latin1")[:6000])
E
v/bin/python atl.py; date -u
```

```
RDM II-RB log PearsonRResult(statistic=np.float64(0.9964766607723271), pvalue=np.float64(0.0)) 0.9963384858646028
RDM II-RB raw PearsonRResult(statistic=np.float64(0.9650160413360626), pvalue=np.float64(0.0)) 0.9657548873228058
## accA ii [0.314 0.408 0.438 0.458 0.441 0.46 ] rb [0.282 0.371 0.387 0.418 0.439 0.45 ]
   int   sum {'group': (np.float64(1.434), np.float64(0.2319)), 'block': (np.float64(26.639), np.float64(0.0)), 'inter': (np.float64(0.716), np.float64(0.6116))}
   int   ref {'group': (np.float64(1.026), np.float64(0.3118)), 'block': (np.float64(12.221), np.float64(0.0)), 'inter': (np.float64(0.716), np.float64(0.6116))}
   slope sum {'group': (np.float64(1.434), np.float64(0.2319)), 'block': (np.float64(19.933), np.float64(0.0)), 'inter': (np.float64(0.681), np.float64(0.6382))}
   slope ref {'group': (np.float64(1.443), np.float64(0.2305)), 'block': (np.float64(9.893), np.float64(0.0)), 'inter': (np.float64(0.681), np.float64(0.6382))}
## accB ii [0.351 0.419 0.454 0.469 0.454 0.473] rb [0.311 0.389 0.409 0.442 0.46  0.463]
   int   sum {'group': (np.float64(1.002), np.float64(0.3174)), 'block': (np.float64(20.48), np.float64(0.0)), 'inter': (np.float64(0.702), np.float64(0.6222))}
   int   ref {'group': (np.float64(1.575), np.float64(0.2104)), 'block': (np.float64(8.316), np.float64(0.0)), 'inter': (np.float64(0.702), np.float64(0.6222))}
   slope sum {'group': (np.float64(1.002), np.float64(0.3174)), 'block': (np.float64(15.598), np.float64(0.0)), 'inter': (np.float64(0.609), np.float64(0.6927))}
   slope ref {'group': (np.float64(2.102), np.float64(0.148)), 'block': (np.float64(6.716), np.float64(0.0)), 'inter': (np.float64(0.609), np.float64(0.6927))}
## rt_resp ii [1260.768 1211.769 1197.335 1195.986 1191.72  1180.638] rb [1295.774 1286.391 1285.028 1304.766 1290.737 1295.998]
   int   sum {'group': (np.float64(7.441), np.float64(0.0067)), 'block': (np.float64(1.647), np.float64(0.1469)), 'inter': (np.float64(1.615), np.float64(0.1552))}
   int  
[... 53 more lines not kept]
```

```
0a913bcc934dfa2d571b3f27e6bbf48d
['aal', 'aal/._.DS_Store', 'aal/.DS_Store', 'aal/aal.m', 'aal/aal2.nii.gz', 'aal/aal2.nii.lut', 'aal/aal2.nii.txt', 'aal/atlas', 'aal/gin_clusters.m', 'aal/gin_clusters_plabels.m', 'aal/gin_det_dlabels.m', 'aal/gin_det_plabels.m', 'aal/gin_dlabels.m', 'aal/gin_list_dlabels.m', 'aal/gin_rclusters.m', 'aal/readme_aal2_for_SPM12.txt', 'aal/ROI_MNI_V5.nii', 'aal/ROI_MNI_V5.txt', 'aal/ROI_MNI_V5.xml', 'aal/ROI_MNI_V5_Border.mat', 'aal/ROI_MNI_V5_List.mat', 'aal/ROI_MNI_V5_vol.mat', 'aal/ROI_MNI_V5_vol.txt', 'aal/atlas/AAL2.nii', 'aal/atlas/AAL2.xml']
aal/aal2.nii.gz (91, 109, 91) [[  -2.    0.    0.   90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]] 121
1 Precentral_L 2001
2 Precentral_R 2002
3 Frontal_Sup_2_L 2101
4 Frontal_Sup_2_R 2102
5 Frontal_Mid_2_L 2201
6 Frontal_Mid_2_R 2202
7 Frontal_Inf_Oper_L 2301
8 Frontal_Inf_Oper_R 2302
9 Frontal_Inf_Tri_L 2311
10 Frontal_Inf_Tri_R 2312
11 Frontal_Inf_Orb_2_L 2321
12 Frontal_Inf_Orb_2_R 2322
13 Rolandic_Oper_L 2331
14 Rolandic_Oper_R 2332
[... 552 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dbm.py <<'E'
import numpy as np, math, itertools
from numba import njit
from scipy.optimize import minimize
@njit(cache=True)
def Phi(z): return 0.5*math.erfc(-z/1.4142135623730951)
GX,GW=np.polynomial.hermite_e.hermegauss(31); GW=GW/GW.sum()
# midpoint nodes on [-4,4] are smoother than Gauss-Hermite for wedge-shaped regions
GX=np.linspace(-4,4,41); GW=np.exp(-GX**2/2); GW/=GW.sum()
@njit(cache=True)
def nll_uc(x,r,c,s):          # r = rank position 0..3 of the response along the dimension
    t=0.
    for i in range(len(x)):
        k=r[i]; hi=1. if k==3 else Phi((c[k]-x[i])/s); lo=0. if k==0 else Phi((c[k-1]-x[i])/s)
        t-=math.log(max(hi-lo,1e-10))
    return t
@njit(cache=True)
def nll_cc(x,y,r,cx,cy,s):    # 1 low x high y, 2 high/high, 3 low/low, 4 high x low y
    t=0.
    for i in range(len(x)):
        px=Phi((x[i]-cx)/s); py=Phi((y[i]-cy)/s)
        if r[i]==1: p=(1-px)*py
        elif r[i]==2: p=px*py
        elif r[i]==3: p=(1-px)*(1-py)
        else: p=px*(1-py)
        t-=math.log(max(p,1e-10))
    return t
@njit(cache=True)
def nll_h(x,y,r,c1,c2,d,s,lo,hi,mlo,mhi): # x in 3 regions: lo resp, middle split on y, hi resp
    t=0.
    for i in range(len(x)):
        a=Phi((c1-x[i])/s); b=1-Phi((c2-x[i])/s); m=max(1-a-b,0.); q=Phi((y[i]-d)/s)
        if r[i]==lo: p=a
        elif r[i]==hi: p=b
        elif r[i]==mhi: p=m*q
        else: p=m*(1-q)
        t-=math.log(max(p,1e-10))
    return t
@njit(cache=True)
def nll_poly(x,y,r,A,B,C,s,GX,GW):
    """response k region = intersection of half planes A[k,j]*x+B[k,j]*y<=C[k,j]; isotropic noise s."""
    t=0.
    for i in range(len(x)):
        k=r[i]-1; p=0.
        for g in range(len(GX)):
            u=x[i]+s*GX[g]; lo=-1e9; hi=1e9; ok=True
            for j in range(A.shape[1]):
                b=B[k,j]; c=C[k,j]-A[k,j]*u
                if abs(b)<1e-9:
                    if c<0: ok=False
                elif b>0: hi=min(hi,c/b)
                else: lo=max(lo,c/b)
            if ok and hi>lo: p+=GW[g]*(Phi((hi-y[i])/s)-Phi((lo-y[i])/s))
        t-=math.log(max(p,1e-10))
    return t
def planes_lc(a1,b1,a2,b2):
    """two linear bounds, y=a1 x+b1 (rising), y=a2 x+b2 (falling): 1 left, 2 top, 3 bottom, 4 right."""
    A=np.zeros((4,2));B=np.zeros((4,2));C=np.zeros((4,2))
    up=lambda a,b:(a,-1.,-b); dn=lambda a,b:(-a,1.,b)
    for k,(p,q) in enumerate(((up(a1,b1),dn(a2,b2)),(up(a1,b1),up(a2,b2)),(dn(a1,b1),dn(a2,b2)),(dn(a1,b1),up(a2,b2)))):
        A[k,0],B[k,0],C[k,0]=p; A[k,1],B[k,1],C[k,1]=q
    return A,B,C
def planes_mdc(U):
    A=np.zeros((4,3));B=np.zeros((4,3));C=np.zeros((4,3))
    for k in range(4):
        for j,m in enumerate([m for m in range(4) if m!=k]):
            A[k,j],B[k,j]=2*(U[m]-U[k]); C[k,j]=U[m]@U[m]-U[k]@U[k]
    return A,B,C
def nm(f,starts,n=500):
    best=1e9;xb=None
    for s in starts:
        r=minimize(f,s,method="Nelder-Mead",options=dict(maxfev=n,xatol=1e-4,fatol=1e-4))
        if r.fun<best: best,xb=r.fun,r.x
    return best,xb
E=math.exp; SG=[math.log(.1),math.log(.3)]
def fit_uc(x,r,perm):
    rk=np.array([perm.index(k) for k in r])
    f=lambda p:nll_uc(x,rk,np.sort(p[:3]),E(p[3]))
    q=np.cumsum([np.mean(rk==k) for k in range(3)])
    return nm(f,[[*np.quantile(x,np.clip(q,.02,.98)),s] for s in SG]+[[.3,.5,.7,s] for s in SG],400)[0]
CB=np.linalg.inv  # unused
def fit_all(x,y,r,perms,sub=True):
    """x temporal, y spectral modulation (0 to 1), r responses 1..4. Returns -2lnL and number of parameters per model."""
    n=len(r); o={}
    o["ERF"]=(2*n*math.log(4),0); c=np.bincount(r,minlength=5)[1:]; o["BRF"]=(-2*sum(k*math.log(k/n) for k in c if k),3)
    for d,(v,ps) in {"UCt":(x,perms["t"]),"UCs":(y,perms["s"])}.items(): o[d]=(2*min(fit_uc(v,r,p) for p in ps),4)
    f=lambda p:nll_cc(x,y,r,p[0],p[1],E(p[2])); o["CC"]=(2*nm(f,[[a,b,s] for a in(.35,.5,.65) for b in(.35,.5,.65) for s in SG[:1]])[0],3)
    f=lambda p:nll_cc(x,y,r,.505,.505,E(p[0])); o["CCopt"]=(2*nm(f,[[s] for s in SG],100)[0],1)
    S=[[a,b,d,SG[0]] for a,b in((.35,.65),(.25,.5),(.5,.75)) for d in(.4,.6)]
    f=lambda p:nll_h(x,y,r,min(p[0],p[1]),max(p[0],p[1]),p[2],E(p[3]),1,4,3,2); o["CC*t"]=(2*nm(f,S)[0],4)
    f=lambda p:nll_h(y,x,r,min(p[0],p[1]),max(p[0],p[1]),p[2],E(p[3]),3,2,1,4); o["CC*s"]=(2*nm(f,S)[0],4)
    f=lambda p:nll_poly(x,y,r,*planes_lc(1.,0.,-1.,1.01),E(p[0]),GX,GW); o["LCopt"]=(2*nm(f,[[s] for s in SG],100)[0],1)
    # angles about the centre; intercepts as offsets from the centre
    def lc(p):
        a1=math.tan(min(max(p[0],.02),1.55)); a2=-math.tan(min(max(p[1],.02),1.55))
        return nll_poly(x,y,r,*planes_lc(a1,.505+p[2]-a1*.505,a2,.505+p[3]-a2*.505),E(p[4]),GX,GW)
    q=math.pi/4; o["LC"]=(2*nm(lc,[[q,q,0,0,SG[0]],[.3,1.2,0,0,SG[0]],[1.2,.3,0,0,SG[0]],[q,q,.15,-.15,SG[0]],[q,q,-.15,.15,SG[0]]],600)[0],5)
    def md(p):
        U=np.array([[p[0],p[1]],[p[2],p[3]],[p[4],p[5]],[p[6],p[7]]]); return U
    # location of one unit fixed, uniform scale fixed through the noise (1 = fixed scale): 5 location parameters + noise
    def mdc(p):
        # unit 1 fixed at (0,0) of a frame, unit 4 at (1, p0); frame placed by origin; 5 locations: see planes
        U=np.array([[.2,.5+p[0]],[.5+p[1],.8+p[2]],[.5+p[3],.2+p[4]],[.8,.5]]); return nll_poly(x,y,r,*planes_mdc(U),E(p[5]),GX,GW)
    U0=[[0,0,0,0,0]]; cen=np.array([[np.mean(x[r==k]),np.mean(y[r==k])] if (r==k).any() else [.5,.5] for k in (1,2,3,4)])
    U0+=[[.15,.1,0,-.1,0],[-.15,-.1,0,.1,0],[.3,.3,0,-.3,-0.0],[0,.2,0,.2,0],[0,-.2,0,-.2,0]]
    o["MDC"]=(2*nm(mdc,[u+[SG[0]] for u in U0],900)[0],6)
    return {k:(v,m,v+m*math.log(n)) for k,(v,m) in o.items()}
E
cat > b3.py <<'E'
import pandas as pd,numpy as np,itertools,math,time
from joblib import Parallel,delayed
from dbm import *
b=pd.read_pickle("behav.pkl"); b.columns=[c.replace("subject code","sub").replace("stim.","") for c in b.columns]
f=pd.read_pickle("fit.pkl"); b=b[b.RESP.notna()]
b["x"]=np.log(b.tempMod/4)/np.log(2.5); b["y"]=np.log(b.specMod/.25)/np.log(1.33/.25)
G={(int(s[4:]),k):(d.x.values,d.y.values,d.RESP.values.astype(np.int64)) for (s,k),d in b.groupby(["sub","block"])}
print("n match",sum(len(G[s,k][2])==n for s,k,n in zip(f.Sub,f.Block,f.nTrials)))
P=list(itertools.permutations([1,2,3,4]))
def uc(row):
    x,y,r=G[row.Sub,row.Block]; n=len(r); return row.ModelNum[-2:],row.BIC,{(d,p):2*fit_uc(v,r,list(p))+4*math.log(n) for d,v in(("t",x),("s",y)) for p in P}
rows=[r for r in f.itertuples() if r.ModelSubType=="Unidimensional"][::3]
t=time.time(); R=Parallel(4)(delayed(uc)(r) for r in rows); print(time.time()-t)
for m,B,d in R:
    print(m,B,sorted([(round(v-B,2),)+k for k,v in d.items()],key=lambda a:abs(a[0]))[:2], sorted([(round(v-B,2),)+k for k,v in d.items()])[:1])
E
v/bin/python b3.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > prep0.py <<'E'
import time,io,json,sys,numpy as np,nibabel as nib,urllib.request,urllib.parse,hashlib
from concurrent.futures import ThreadPoolExecutor
man=json.load(open("man.json"))
def get(p):
    m=man[p]; b=urllib.request.urlopen("https://s3.amazonaws.com/openneuro.org/ds003764/"+urllib.parse.quote(p)+"?versionId="+m["cands"][0]).read()
    assert hashlib.md5(b).hexdigest() in m["key"]; return b
t=time.time(); s="sub-01"
with ThreadPoolExecutor(6) as ex: R=list(ex.map(get,[f"{s}/ses-01/func/{s}_ses-01_task-categorization_run-0{r}_bold.nii" for r in range(1,7)]+[f"{s}/ses-01/anat/{s}_ses-01_T1w.nii"]))
print("download",time.time()-t); ims=[nib.Nifti1Image.from_bytes(b) for b in R]
for i in ims[:6]:
    d=np.asanyarray(i.dataobj); print(i.shape,np.abs(i.affine-ims[0].affine).max(),d.mean(),np.isnan(d).sum(),d.min(),d.max())
import ants
def toants(im):
    # RAS nibabel to ants
    return ants.from_nibabel(im) if hasattr(ants,"from_nibabel") else ants.utils.convert_nibabel.from_nibabel(im)
t=time.time(); tpl=nib.Nifti1Image.from_bytes(__import__("gzip").decompress(urllib.request.urlopen("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz").read())); print(tpl.shape,time.time()-t)
t1=nib.Nifti1Image(np.asanyarray(ims[6].dataobj).astype("f4"),ims[6].affine); T=toants(t1); T=ants.reorient_image2(T,"RAS"); 
t=time.time(); N=ants.n4_bias_field_correction(ants.resample_image(T,(2,2,2),False,0),shrink_factor=3); print("n4",time.time()-t)
F=toants(nib.Nifti1Image(np.asanyarray(tpl.dataobj).astype("f4"),tpl.affine))
for typ,kw in (("SyN",dict(reg_iterations=(40,20,10))),("SyN",dict(reg_iterations=(20,10,0)))):
    t=time.time(); g=ants.registration(F,N,typ,**kw); w=g["warpedmovout"]; print(typ,kw,time.time()-t,"corr",np.corrcoef(w.numpy()[F.numpy()>2000],F.numpy()[F.numpy()>2000])[0,1])
import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=2 v/bin/python prep0.py
```

```
n match 360
46.44365620613098
34 80.71 [(np.float64(-0.92), 't', (1, 2, 3, 4)), (np.float64(-2.04), 't', (2, 1, 3, 4))] [(np.float64(-2.04), 't', (2, 1, 3, 4))]
32 97.83 [(np.float64(-1.14), 't', (1, 2, 3, 4)), (np.float64(5.9), 't', (1, 3, 2, 4))] [(np.float64(-1.14), 't', (1, 2, 3, 4))]
34 86.47 [(np.float64(0.62), 't', (2, 1, 3, 4)), (np.float64(3.79), 't', (1, 2, 3, 4))] [(np.float64(0.62), 't', (2, 1, 3, 4))]
32 96.32 [(np.float64(-0.76), 't', (1, 2, 3, 4)), (np.float64(5.02), 't', (1, 3, 2, 4))] [(np.float64(-0.76), 't', (1, 2, 3, 4))]
32 80.75 [(np.float64(2.82), 't', (2, 1, 3, 4)), (np.float64(6.74), 't', (1, 3, 2, 4))] [(np.float64(-18.25), 't', (1, 2, 3, 4))]
32 82.78 [(np.float64(1.98), 't', (1, 3, 2, 4)), (np.float64(-6.03), 't', (1, 2, 3, 4))] [(np.float64(-6.03), 't', (1, 2, 3, 4))]
32 101.99 [(np.float64(-0.23), 't', (2, 1, 3, 4)), (np.float64(-1.72), 't', (1, 2, 3, 4))] [(np.float64(-1.72), 't', (1, 2, 3, 4))]
32 89.94 [(np.float64(-2.53), 't', (1, 2, 3, 4)), (np.float64(4.58), 't', (1, 3, 2, 4))] [(np.float64(-2.53), 't', (1, 2, 3, 4))]
32 103.82 [(np.float64(-0.66), 't', (1, 2, 3, 4)), (np.float64(4.08), 't', (1, 3, 2, 4))] [(np.float64(-0.66), 't', (1, 2, 3, 4))]
32 92.72 [(np.float64(-2.77), 't', (1, 2, 3, 4)), (np.float64(4.7), 't', (1, 3, 2, 4))] [(np.float64(-2.77), 't', (1, 2, 3, 4))]
32 82.63 [(np.float64(-5.49), 't', (1, 2, 3, 4)), (np.float64(9.19), 't', (2, 1, 3, 4))] [(np.float64(-5.49), 't', (1, 2, 3, 4))]
32 100.43 [(np.float64(1.04), 't', (1, 2, 4, 3)), (np.float64(-2.8), 't', (1, 2, 3, 4))] [(np.float64(-2.8), 't', (1, 2, 3, 4))]
34 89.12 [(np.float64(-0.56), 't', (2, 1, 3, 4)), (np.float64(0.72), 't', (2, 3, 1, 4))] [(np.float64(-0.56), 't', (2, 1, 3, 4))]
32 107.59 [(np.float64(0.8), 't', (2, 1, 3, 4)), (np.float64(-1.98), 't', (1, 3, 2, 4))] [(np.float64(-5.85), 't', (1, 2, 3, 4))]
34 102.03 [(np.float64(-1.43), 't', (2, 1, 3, 4)), (np.float64(2.59), 't', (1, 2, 3, 4))] [(np.float64(-1.43), 't', (2, 1, 3, 4))]
34 105.82 [(np.float
[... 5 more lines not kept]
```

```
Exit code 1
download 2.7112250328063965
(64, 64, 31, 145) 0.0 363.26892076265295 0 0 2429
(64, 64, 31, 145) 0.4394721984863281 364.54061239919355 0 0 2434
(64, 64, 31, 145) 0.10992050170898438 365.3894037537368 0 0 2437
(64, 64, 31, 145) 0.21492767333984375 366.0463667312639 0 0 2459
(64, 64, 31, 145) 0.2213592529296875 366.02528025931593 0 0 2436
(64, 64, 31, 145) 0.5598888397216797 364.5076542295259 0 0 2494
(91, 109, 91) 0.39391374588012695
Traceback (most recent call last):
  File "/tmp/claude-1001/prep0.py", line 17, in <module>
    t1=nib.Nifti1Image(np.asanyarray(ims[6].dataobj).astype("f4"),ims[6].affine); T=toants(t1); T=ants.reorient_image2(T,"RAS"); 
                                                                                    ^^^^^^^^^^
  File "/tmp/claude-1001/prep0.py", line 15, in toants
    return ants.from_nibabel(im) if hasattr(ants,"from_nibabel") else ants.utils.convert_nibabel.from_nibabel(im)
                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: module 'ants.utils' has no attribute 'convert_nibabel'
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > b4.py <<'E'
import sys; src=open("b3.py").read().split('P=list(')[0]; exec(src)
import collections
PM={"t":[[1,2,3,4],[2,1,3,4]],"s":[[3,1,4,2],[3,4,1,2]]}
rows=list(f.itertuples())[int(sys.argv[1])::int(sys.argv[2])]
t=time.time(); R=Parallel(3)(delayed(fit_all)(*G[r.Sub,r.Block],PM) for r in rows); print("time",time.time()-t,len(rows))
MP={"Grid/SPC":"MDC","GLC":"LC","random respnder":"ERF","random responder biased":"BRF","Suboptimal Length-Orientation 1":"CC","H Length":"CC*t","H Orientation":"CC*s","Three Criteria Length 32":"UCt","Three Criteria Length 34":"UCt"}
D=collections.defaultdict(list); ct=collections.Counter()
for r,o in zip(rows,R):
    m=MP.get(r.ModelNum) or ("CCopt" if "CJ" in r.ModelSubType else "LCopt"); w=min(o,key=lambda k:o[k][2])
    D[m].append(round(o[m][2]-r.BIC,2)); ct[(r.CatStruct[:4],m,w)]+=1
for m in D: print(m,D[m][:14])
for k,v in sorted(ct.items()): print(k,v)
import pickle; pickle.dump((rows and [(r.Sub,r.Block) for r in rows],R),open(f"fits_{sys.argv[1]}_{sys.argv[2]}.pkl","wb"))
E
v/bin/python b4.py 0 5
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import re
s=open("prep0.py").read()
s=re.sub(r"def toants\(im\):.*?\nt=time",'''def toants(im):
    A=np.diag([-1,-1,1,1.])@im.affine; sp=np.linalg.norm(A[:3,:3],axis=0)
    return ants.from_numpy(np.asarray(im.dataobj,dtype="f4"),origin=list(A[:3,3]),spacing=list(sp),direction=A[:3,:3]/sp)
t=time''',s,flags=re.S)
s=s.replace('"SyN",dict(reg_iterations=(20,10,0))','"antsRegistrationSyNQuick[s]",dict()')
open("prep0.py","w").write(s)
E
ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 v/bin/python prep0.py
```

```
n match 360
time 154.93905210494995 72
LCopt [np.float64(-2.91), np.float64(3.14), np.float64(0.93), np.float64(-0.6), np.float64(-0.46), np.float64(-2.03), np.float64(1.07), np.float64(0.49), np.float64(-2.24), np.float64(1.69), np.float64(-0.4)]
UCt [np.float64(0.35), np.float64(-0.17), np.float64(-6.99), np.float64(-2.53), np.float64(1.95), np.float64(0.81), np.float64(-0.56), np.float64(-3.28), np.float64(-1.43), np.float64(-5.16), np.float64(-2.01), np.float64(-1.19), np.float64(-1.13), np.float64(-1.23)]
LC [np.float64(7.14)]
MDC [np.float64(-1.33), np.float64(17.77), np.float64(24.03), np.float64(6.25), np.float64(21.1), np.float64(29.9), np.float64(7.06), np.float64(17.49), np.float64(3.27), np.float64(24.85)]
ERF [0.0, -0.0, 0.0, 0.0, -0.0, 0.0, 0.0, 0.0, 0.0, -0.0, -0.0, 0.0, -0.0, 0.0]
CC*t [np.float64(-0.15), np.float64(1.18)]
BRF [np.float64(0.0), np.float64(-0.0)]
CCopt [np.float64(1.63), np.float64(1.91), np.float64(3.35), np.float64(-2.01), np.float64(-2.95), np.float64(1.98), np.float64(0.1), np.float64(-2.19)]
CC [np.float64(2.34), np.float64(2.09)]
('Info', 'BRF', 'BRF') 1
('Info', 'CC*t', 'UCt') 1
('Info', 'ERF', 'CCopt') 1
('Info', 'ERF', 'ERF') 7
('Info', 'LC', 'CCopt') 1
('Info', 'LCopt', 'CC*t') 1
('Info', 'LCopt', 'LCopt') 9
('Info', 'LCopt', 'UCt') 1
('Info', 'MDC', 'CC*t') 2
[... 21 more lines not kept]
```

```
download 8.282989501953125
(64, 64, 31, 145) 0.0 363.26892076265295 0 0 2429
(64, 64, 31, 145) 0.4394721984863281 364.54061239919355 0 0 2434
(64, 64, 31, 145) 0.10992050170898438 365.3894037537368 0 0 2437
(64, 64, 31, 145) 0.21492767333984375 366.0463667312639 0 0 2459
(64, 64, 31, 145) 0.2213592529296875 366.02528025931593 0 0 2436
(64, 64, 31, 145) 0.5598888397216797 364.5076542295259 0 0 2494
(91, 109, 91) 0.5170180797576904
n4 177.17661118507385
SyN {'reg_iterations': (40, 20, 10)} 159.1873950958252 corr 0.7164844447547446
antsRegistrationSyNQuick[s] {} 96.50869274139404 corr 0.6764086163144516
1.073424
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; for k in label-GM_probseg label-WM_probseg label-CSF_probseg desc-brain_mask T1w; do curl -sI -m 20 -o /dev/null -w "%{http_code} $k\n" "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_$k.nii.gz"; done
cat > norm0.py <<'E'
import time,io,json,sys,gzip,numpy as np,nibabel as nib,urllib.request,urllib.parse,ants
exec(open("prep0.py").read().split("t=time.time(); s=")[0].split("from concurrent")[0]); man=json.load(open("man.json"))
def get(p):
    return urllib.request.urlopen("https://s3.amazonaws.com/openneuro.org/ds003764/"+urllib.parse.quote(p)+"?versionId="+man[p]["cands"][0]).read()
def toants(d,aff):
    A=np.diag([-1,-1,1,1.])@aff; sp=np.linalg.norm(A[:3,:3],axis=0)
    return ants.from_numpy(np.asarray(d,dtype="f4"),origin=list(A[:3,3]),spacing=list(sp),direction=A[:3,:3]/sp)
def tf(k):
    i=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(f"https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_{k}.nii.gz").read())); return toants(i.dataobj,i.affine)
F=tf("T1w");gm=tf("label-GM_probseg");wm=tf("label-WM_probseg");bm=tf("desc-brain_mask")
F3=ants.resample_image(ants.smooth_image(F,1.),(3,3,3),False,0); gm3,wm3,bm3=[ants.resample_image_to_target(a,F3,"linear") for a in(gm,wm,bm)]
print(F.shape,F3.shape,bm.numpy().sum())
B=bm3.numpy()>.5
for s in sys.argv[1:]:
    t0=t=time.time(); i=nib.Nifti1Image.from_bytes(get(f"{s}/ses-01/anat/{s}_ses-01_T1w.nii")); print("dl",time.time()-t)
    t=time.time(); T=toants(i.dataobj,i.affine); T=ants.resample_image(ants.smooth_image(T,1.),(3,3,3),False,0); print("resamp",time.time()-t,T.shape)
    t=time.time(); N=ants.n4_bias_field_correction(T,shrink_factor=2,convergence=dict(iters=[20,20,20],tol=1e-6)); print("n4",time.time()-t)
    def q(w): 
        a=w.numpy(); return round(np.corrcoef(a[B],F3.numpy()[B])[0,1],3), round(np.corrcoef(a[B],(wm3.numpy()+.6*gm3.numpy())[B])[0,1],3)
    t=time.time(); a=ants.registration(F3,N,"Affine"); print("affine",time.time()-t,q(a["warpedmovout"]))
    for it in((30,20,0),(30,20,10)):
        t=time.time(); g=ants.registration(F3,N,"SyNOnly",initial_transform=a["fwdtransforms"][0],reg_iterations=it,syn_metric="CC",syn_sampling=2) ; print("SyN CC",it,time.time()-t,q(g["warpedmovout"]))
        t=time.time(); g=ants.registration(F3,N,"SyNOnly",initial_transform=a["fwdtransforms"][0],reg_iterations=it) ; print("SyN MI",it,time.time()-t,q(g["warpedmovout"]))
E
ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 timeout 200 v/bin/python norm0.py sub-01 sub-20
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dbm2.py <<'E'
"""Decision-bound models, compiled: likelihoods and a Nelder-Mead search."""
import numpy as np, math
from numba import njit
from dbm import Phi,nll_uc,nll_cc,nll_h,nll_poly
GX=np.linspace(-3.6,3.6,25); GW=np.exp(-GX**2/2); GW/=GW.sum(); Q=math.pi/4
@njit(cache=True)
def nll(m,p,x,y,r,GX,GW):
    if m==0: return nll_uc(x,r,np.sort(p[:3]),math.exp(p[3]))          # r = rank of the response
    if m==1: return nll_cc(x,y,r,p[0],p[1],math.exp(p[2]))
    if m==2: return nll_cc(x,y,r,.505,.505,math.exp(p[0]))
    if m==3: return nll_h(x,y,r,min(p[0],p[1]),max(p[0],p[1]),p[2],math.exp(p[3]),1,4,3,2)
    if m==4: return nll_h(y,x,r,min(p[0],p[1]),max(p[0],p[1]),p[2],math.exp(p[3]),3,2,1,4)
    if m in(5,6):
        if m==5: a1=1.;a2=-1.;b1=0.;b2=1.01;s=math.exp(p[0])
        else:
            a1=math.tan(min(max(p[0],.02),1.55)); a2=-math.tan(min(max(p[1],.02),1.55)); s=math.exp(p[4])
            b1=.505+p[2]-a1*.505; b2=.505+p[3]-a2*.505
        A=np.array([[a1,a2],[a1,-a2],[-a1,a2],[-a1,-a2]]); B=np.array([[-1.,1.],[-1.,-1.],[1.,1.],[1.,-1.]]); C=np.array([[-b1,b2],[-b1,-b2],[b1,b2],[b1,-b2]])
        return nll_poly(x,y,r,A,B,C,s,GX,GW)
    if m==7: U=np.array([[p[0],p[1]],[p[2],p[3]],[p[4],p[5]],[p[6],p[7]]]); s=math.exp(p[8])
    else: U=np.array([[.2,.5+p[0]],[.5+p[1],.8+p[2]],[.5+p[3],.2+p[4]],[.8,.5]]); s=math.exp(p[5])
    A=np.zeros((4,3));B=np.zeros((4,3));C=np.zeros((4,3))
    for k in range(4):
        j=0
        for q in range(4):
            if q!=k:
                A[k,j]=2*(U[q,0]-U[k,0]);B[k,j]=2*(U[q,1]-U[k,1]);C[k,j]=(U[q]**2).sum()-(U[k]**2).sum(); j+=1
    return nll_poly(x,y,r,A,B,C,s,GX,GW)
@njit(cache=True)
def nm(m,x0,x,y,r,GX,GW,n,step=.12):
    d=len(x0); S=np.zeros((d+1,d)); f=np.zeros(d+1); S[0]=x0
    for i in range(d): S[i+1]=x0; S[i+1,i]+=step*(1. if i%2==0 else -1.)
    S[1:,d-1]-=0; 
    for i in range(d+1): f[i]=nll(m,S[i],x,y,r,GX,GW)
    e=d+1
    while e<n:
        o=np.argsort(f); f=f[o]; S=S[o]
        if f[d]-f[0]<1e-4: break
        c=np.zeros(d)
        for i in range(d): c+=S[i]/d
        xr=c+(c-S[d]); fr=nll(m,xr,x,y,r,GX,GW); e+=1
        if fr<f[0]:
            xe=c+2*(c-S[d]); fe=nll(m,xe,x,y,r,GX,GW); e+=1
            if fe<fr: S[d]=xe;f[d]=fe
            else: S[d]=xr;f[d]=fr
        elif fr<f[d-1]: S[d]=xr;f[d]=fr
        else:
            xc=c+.5*((xr if fr<f[d] else S[d])-c); fc=nll(m,xc,x,y,r,GX,GW); e+=1
            if fc<min(fr,f[d]): S[d]=xc;f[d]=fc
            else:
                for i in range(1,d+1): S[i]=S[0]+.5*(S[i]-S[0]); f[i]=nll(m,S[i],x,y,r,GX,GW)
                e+=d
    return f.min(),S[np.argmin(f)]
def best(m,starts,x,y,r,n=600):
    b=(1e9,None)
    for s in starts:
        a=nm(m,np.array(s,float),x,y,r,GX,GW,n); a=nm(m,a[1],x,y,r,GX,GW,n)   # restart from the optimum
        if a[0]<b[0]: b=a
    return 2*b[0]
SG=[math.log(.1),math.log(.3)]; s0=SG[0]
def uc(v,r,perm):
    rk=np.array([perm.index(k) for k in r]); q=np.clip(np.cumsum([np.mean(rk==k) for k in range(3)]),.02,.98)
    return best(0,[[*np.quantile(v,q),s] for s in SG]+[[.35,.5,.65,s] for s in SG],v,v,rk)
def fit_all(x,y,r,perms):
    n=len(r); c=np.bincount(r,minlength=5)[1:]; o={"ERF":(2*n*math.log(4),0),"BRF":(-2*sum(k*math.log(k/n) for k in c if k),3)}
    for d,v,ps in(("t",x,perms["t"]),("s",y,perms["s"])):
        for p in ps: o[f"UC{d}{''.join(map(str,p))}"]=(uc(v,r,p),4)
    o["CC"]=(best(1,[[a,b,s] for a in(.35,.5,.65) for b in(.35,.5,.65) for s in SG],x,y,r),3); o["CCopt"]=(best(2,[[s] for s in SG],x,y,r),1)
    S=[[a,b,d,s] for a,b in((.35,.65),(.25,.5),(.5,.75)) for d in(.35,.5,.65) for s in SG]
    o["CC*t"]=(best(3,S,x,y,r),4); o["CC*s"]=(best(4,S,x,y,r),4); o["LCopt"]=(best(5,[[s] for s in SG],x,y,r),1)
    o["LC"]=(best(6,[[a,b,0,0,s] for a,b in((Q,Q),(.3,1.2),(1.2,.3),(.3,.3),(1.2,1.2)) for s in SG]+[[Q,Q,.15,-.15,s0],[Q,Q,-.15,.15,s0]],x,y,r),5)
    cen=np.array([[np.mean(x[r==k]),np.mean(y[r==k])] if (r==k).any() else [.5,.5] for k in(1,2,3,4)])
    ii=np.array([[.2,.5],[.5,.8],[.5,.2],[.8,.5]]); rb=np.array([[.33,.68],[.68,.68],[.33,.33],[.68,.33]])
    o["MDC"]=(best(7,[[*U.ravel(),s] for U in(cen,.5+2.5*(cen-.5),ii,rb) for s in SG],x,y,r,1500),6)
    return {k:(v,m,v+m*math.log(n)) for k,(v,m) in o.items()}
E
sed -e 's/exec(src)/exec(src); from dbm2 import */' -e 's/fits_/fitsB_/' -e 's/^MP=/MPx=/' b4.py > b5.py
v/bin/python - <<'E'
s=open("b5.py").read()
s=s.replace('D=collections','MP={"Grid/SPC":"MDC","GLC":"LC","random respnder":"ERF","random responder biased":"BRF","Suboptimal Length-Orientation 1":"CC","H Length":"CC*t","H Orientation":"CC*s","Three Criteria Length 32":"UCt1234","Three Criteria Length 34":"UCt2134"}\nD=collections')
open("b5.py","w").write(s)
E
sed -i 's/def fit_all/def fit_all_old/' dbm.py; v/bin/python b5.py 0 5 | sed 's/np.float64(\([^)]*\))/\1/g'
```

Result: the fetched text is not kept.

```
n match 360
time 160.48498630523682 72
LCopt [510.29, 454.24, 432.46, 509.32, 555.93, 378.98, 346.52, 294.82, 336.49, 474.22, 429.73]
UCt1234 [0.35, -0.17, -6.99, -2.53, -3.28, -1.19, -1.13, -1.35]
LC [29.72]
MDC [-3.13, 1.35, -0.46, -1.09, 2.6, -4.82, -0.73, 1.2, -13.52, 2.44]
ERF [0.0, -0.0, 0.0, 0.0, -0.0, 0.0, 0.0, 0.0, 0.0, -0.0, -0.0, 0.0, -0.0, 0.0]
CC*t [-0.15, 1.18]
BRF [0.0, -0.0]
UCt2134 [1.95, 0.81, -0.56, -1.43, -1.44, -2.01, 0.91, -2.28]
CCopt [1.63, 1.91, 3.35, -2.01, -2.95, 1.98, 0.1, -2.19]
CC [2.34, 2.09]
('Info', 'BRF', 'BRF') 1
('Info', 'CC*t', 'UCt1234') 1
('Info', 'ERF', 'CCopt') 1
('Info', 'ERF', 'ERF') 7
('Info', 'LC', 'MDC') 1
('Info', 'LCopt', 'CC*t') 3
('Info', 'LCopt', 'CCopt') 3
('Info', 'LCopt', 'MDC') 3
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
s=open("dbm2.py").read()
s=s.replace("A=np.array([[a1,a2],[a1,-a2],[-a1,a2],[-a1,-a2]])","A=np.array([[a1,-a2],[a1,a2],[-a1,-a2],[-a1,a2]])")
s=s.replace('''    else: U=np.array([[.2,.5+p[0]],[.5+p[1],.8+p[2]],[.5+p[3],.2+p[4]],[.8,.5]]); s=math.exp(p[5])''','''    elif m==8: U=np.array([[.26,.505],[p[0],p[1]],[p[2],p[3]],[.76,p[4]]]); s=math.exp(p[5])
    else: U=np.array([[.33,.68],[p[0],p[1]],[p[2],p[3]],[.68,p[4]]]); s=math.exp(p[5])''')
s=s.replace("for a in(.35,.5,.65) for b in(.35,.5,.65) for s in SG]","for a in(.4,.6) for b in(.4,.6) for s in SG]")
s=s.replace("for d in(.35,.5,.65) for s in SG]","for d in(.5,) for s in SG]")
s=s.replace("for a,b in((Q,Q),(.3,1.2),(1.2,.3),(.3,.3),(1.2,1.2)) for s in SG]+[[Q,Q,.15,-.15,s0],[Q,Q,-.15,.15,s0]]","for a,b in((Q,Q),(.3,1.2),(1.2,.3)) for s in SG[1:]]+[[Q,Q,.15,-.15,s0],[Q,Q,-.15,.15,s0]]")
s=s.replace("def fit_all(x,y,r,perms):","def fit_all(x,y,r,perms,struct='ii'):")
s=s.replace('''    o["MDC"]=(best(7,[[*U.ravel(),s] for U in(cen,.5+2.5*(cen-.5),ii,rb) for s in SG],x,y,r,1500),6)''','''    ii=np.array([[.26,.505],[.505,.75],[.505,.26],[.76,.505]])
    o["MDC"]=(best(8 if struct=='ii' else 9,[[*U.ravel()[2:6],U[3,1],s] for U in(ii if struct=='ii' else rb,cen) for s in SG]+[[.6,.6,.6,.4,.5,s0],[.4,.6,.4,.4,.5,s0]],x,y,r,700),6)''')
open("dbm2.py","w").write(s)
b=open("b5.py").read().replace("(*G[r.Sub,r.Block],PM)","(*G[r.Sub,r.Block],PM,'ii' if r.CatStruct[0]=='I' else 'rb')").replace("Parallel(3)","Parallel(2)"); open("b5.py","w").write(b)
s=open("norm0.py").read().replace("ants.registration(F3,N,\"Affine\")","ants.registration(F3,N,\"Affine\",aff_iterations=(200,100,50),aff_shrink_factors=(4,2,1),aff_smoothing_sigmas=(2,1,0))"); open("norm0.py","w").write(s)
E
(time timeout 170 v/bin/python b5.py 1 5 | sed 's/np.float64(\([^)]*\))/\1/g') > b5.log 2>&1 &
ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 timeout 170 v/bin/python -u norm0.py sub-01; wait; cat b5.log; date -u
```

```
(97, 115, 97) (65, 77, 65) 235840.0
dl 0.872978687286377
resamp 10.245332479476929 (85, 85, 59)
n4 55.91965460777283
affine 25.369465589523315 (np.float64(0.619), np.float64(0.653))
SyN CC (30, 20, 0) 58.591336488723755 (np.float64(0.702), np.float64(0.732))
n match 360
time 124.91107439994812 72
CC [4.03]
LCopt [1.02, 1.39, 4.41, -0.03, -3.49, 4.31, 1.51, 2.25, -1.39, 0.12, -2.67, 1.49, 1.37, -1.36]
CC*t [-0.01, -1.94, -3.56]
UCt1234 [-0.87, 0.22, -5.49, -3.94, -2.8, -1.19]
ERF [0.0, 0.0, 0.0, 0.0, -0.0, 0.0, 0.0, 0.0, 0.0, -0.0, 0.0, -0.0, 0.0, -0.0]
BRF [0.0, -0.0, -0.0, -0.0, 0.0]
MDC [-4.74, -15.4, -3.59, -0.22, 0.24, 1.54, 7.95]
CCopt [-0.21, 2.93, -3.26, 2.29, 0.39, 3.33, -2.91, 1.44, -3.98, 1.71, 2.29, -5.58, -1.69, -2.25]
LC [10.8]
('Info', 'BRF', 'BRF') 1
('Info', 'BRF', 'UCs3412') 1
('Info', 'BRF', 'UCt1234') 1
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p dev; cat > dev/imaging.py <<'E'
"""Compiled image processing for ds003764: realignment, coregistration, normalization, tissue
segmentation, GLMs, single-trial (LSS) t maps and the searchlight RSA. See the entry's README."""
import numpy as np, math
from numba import njit
from scipy import ndimage as ndi
from scipy.optimize import minimize

# ---------------------------------------------------------------- sampling
@njit(cache=True, fastmath=True)
def tri(v, c):
    """Trilinear samples of v at voxel coordinates c (N x 3); 0 outside."""
    X, Y, Z = v.shape; o = np.zeros(len(c), np.float32)
    for n in range(len(c)):
        x, y, z = c[n, 0], c[n, 1], c[n, 2]
        if x < 0 or y < 0 or z < 0 or x > X-1 or y > Y-1 or z > Z-1: continue
        i = min(int(x), X-2); j = min(int(y), Y-2); k = min(int(z), Z-2); a = x-i; b = y-j; d = z-k
        o[n] = ((v[i,j,k]*(1-d)+v[i,j,k+1]*d)*(1-b)+(v[i,j+1,k]*(1-d)+v[i,j+1,k+1]*d)*b)*(1-a) \
             + ((v[i+1,j,k]*(1-d)+v[i+1,j,k+1]*d)*(1-b)+(v[i+1,j+1,k]*(1-d)+v[i+1,j+1,k+1]*d)*b)*a
    return o

@njit(cache=True, fastmath=True)
def cub(v, M, shape):
    """Cubic B-spline samples of prefiltered v on a grid of `shape` mapped by the 4x4 matrix M."""
    X, Y, Z = v.shape; o = np.zeros(shape, np.float32); w = np.zeros((3, 4)); ix = np.zeros((3, 4), np.int64)
    for i in range(shape[0]):
        for j in range(shape[1]):
            for k in range(shape[2]):
                ok = True
                for a in range(3):
                    n = v.shape[a]; p = M[a,0]*i+M[a,1]*j+M[a,2]*k+M[a,3]
                    if p < -.5 or p > n-.5: ok = False; break
                    p = min(max(p, 0.), n-1.); f = int(p); t = p-f; u = 1-t
                    w[a,0] = u*u*u/6; w[a,1] = (4-6*t*t+3*t*t*t)/6; w[a,2] = (4-6*u*u+3*u*u*u)/6; w[a,3] = t*t*t/6
                    for q in range(4):
                        h = f+q-1
                        if h < 0: h = -h
                        if h > n-1: h = 2*(n-1)-h
                        ix[a,q] = h
                if not ok: continue
                s = 0.
                for a in range(4):
                    for b in range(4):
                        wab = w[0,a]*w[1,b]; e = 0.
                        for c in range(4): e += w[2,c]*v[ix[0,a], ix[1,b], ix[2,c]]
                        s += wab*e
                o[i,j,k] = s
    return o

def grid(shape, aff):
    g = np.indices(shape).reshape(3, -1).T.astype(np.float64)
    return g @ aff[:3,:3].T + aff[:3,3]
def ap(M, x): return x @ M[:3,:3].T + M[:3,3]
def rigid(p):
    cx, cy, cz = np.cos(p[3:6]); sx, sy, sz = np.sin(p[3:6]); M = np.eye(4)
    M[:3,:3] = np.array([[1,0,0],[0,cx,sx],[0,-sx,cx]]) @ np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]) @ np.array([[cz,sz,0],[-sz,cz,0],[0,0,1]])
    M[:3,3] = p[:3]; return M
def params(M):
    ry = math.asin(np.clip(M[0,2], -1, 1)); c = math.cos(ry)
    return np.array([*M[:3,3], math.atan2(M[1,2]/c, M[2,2]/c), ry, math.atan2(M[0,1]/c, M[0,0]/c)])

# ---------------------------------------------------------------- realignment
def realign(runs, affs):
    """Rigid registration of every volume to the first (least squares, Gauss-Newton, 5 mm smoothing).
    Returns world-to-world matrices R[run][t]: reference world -> volume world."""
    fw = lambda v, a: ndi.gaussian_filter(v.astype(np.float32), 5/2.3548/np.linalg.norm(a[:3,:3], axis=0), truncate=2.5)
    ref = fw(runs[0][..., 0], affs[0]); gr = np.stack(np.gradient(ref), -1) @ np.linalg.inv(affs[0][:3,:3])
    m = ref > .8*ref.mean(); chk = np.indices(ref.shape).sum(0) % 3 == 0; m &= chk; m[:2]=m[-2:]=0; m[:,:2]=m[:,-2:]=0; m[:,:,:1]=m[:,:,-1:]=0
    vox = np.argwhere(m).astype(float); x = ap(affs[0], vox); g = gr[m]; r0 = ref[m].astype(float)
    J = np.c_[g, *[(g * np.cross(np.eye(3)[a], x)).sum(1) for a in range(3)], r0]
    H = np.linalg.pinv(J.T @ J) @ J.T; out = []
    for run, a in zip(runs, affs):
        ia = np.linalg.inv(a); R = np.eye(4) if not out else out[-1][-1].copy(); L = []
        for t in range(run.shape[3]):
            v = fw(run[..., t], a); s = 1.
            for it in range(12):
                d = H @ (tri(v, ap(ia @ R, x)) - s*r0); s += d[6]
                w = d[3:6]; D = np.eye(4); D[:3,:3] += np.array([[0,-w[2],w[1]],[w[2],0,-w[0]],[-w[1],w[0],0]])
                U, _, V = np.linalg.svd(D[:3,:3]); D[:3,:3] = U @ V; D[:3,3] = d[:3]; R = R @ np.linalg.inv(D)
                if np.abs(d[:3]).max() < .003 and np.abs(w).max() < 5e-5: break
            L.append(R.copy())
        out.append(L)
    return out

# ---------------------------------------------------------------- coregistration (normalized mutual information)
@njit(cache=True, fastmath=True)
def jh(a, b, n):
    h = np.zeros((n, n))
    for i in range(len(a)):
        u = b[i]
        if u <= 0: continue
        k = int(u); f = u-k
        h[a[i], min(k, n-1)] += 1-f; h[a[i], min(k+1, n-1)] += f
    return h
def coreg(epi, aff_e, t1, aff_t):
    """Rigid EPI world -> T1 world that maximizes normalized mutual information (as SPM's coregister)."""
    n = 48; e = ndi.gaussian_filter(epi, .7); t = ndi.gaussian_filter(t1, 2.); t = np.clip(t/np.percentile(t[t > t.mean()], 98), 0, 1)*(n-1.01)
    ii = np.argwhere(e > .1*np.percentile(e, 98)); q = np.clip(e[tuple(ii.T)]/np.percentile(e, 99.5), 0, 1); q = (q*(n-1)).astype(np.int64)
    x = ap(aff_e, ii.astype(float)); c = x.mean(0); it = np.linalg.inv(aff_t)
    def f(p, k):
        M = rigid(np.r_[p[:3], np.asarray(p[3:])*.02]); s = tri(t, ap(it, (x[::k]-c) @ M[:3,:3].T + c + M[:3,3]))
        h = ndi.gaussian_filter(jh(q[::k], s.astype(np.float64)+1e-6, n), 1.2); h /= h.sum(); z = h[h > 0]; a = h.sum(0); b = h.sum(1); a = a[a > 0]; b = b[b > 0]
        return (a @ np.log(a) + b @ np.log(b))/-(z @ np.log(z))
    best = None
    for z0 in (0, -12, 12):
        r = minimize(f, [0, 0, z0, 0, 0, 0], args=(4,), method="Powell", options=dict(xtol=.05, ftol=1e-5, maxiter=6))
        if best is None or r.fun < best.fun: best = r
    r = minimize(f, best.x, args=(1,), method="Powell", options=dict(xtol=.02, ftol=1e-6, maxiter=5))
    M = rigid(np.r_[r.x[:3], r.x[3:]*.02]); T = np.eye(4); T[:3,:3] = M[:3,:3]; T[:3,3] = c + M[:3,3] - M[:3,:3] @ c
    return T, -r.fun, r.x

# ---------------------------------------------------------------- normalization
def affine_fit(F, aff_f, w, T, aff_t):
    """12-parameter affine template world -> T1 world, Gauss-Newton on smoothed images."""
    it = np.linalg.inv(aff_t); A = np.eye(4); g = grid(F.shape, aff_f)
    com = lambda v, a: ap(a, np.array(ndi.center_of_mass(v > v.mean()))[None])[0]
    top = lambda v, a: ap(a, np.argwhere(v > v.mean()*1.2).astype(float))
    A[:3,3] = com(T, aff_t) - com(F, aff_f); A[2,3] = np.percentile(top(T, aff_t)[:,2], 99.9) - np.percentile(top(F, aff_f)[:,2], 99.9)
    for fw, st, n in ((12, 4, 40), (8, 3, 40), (5, 2, 30)):
        vs = np.linalg.norm(aff_f[:3,:3], axis=0); f = ndi.gaussian_filter(F, fw/2.3548/vs); t = ndi.gaussian_filter(T, fw/2.3548/np.linalg.norm(aff_t[:3,:3], axis=0))
        gt = [d.astype(np.float32) for d in np.gradient(t)]; m = np.zeros(F.shape, bool); m[::st, ::st, ::st] = 1; m = (m & (w > .05)).ravel(); x = g[m]; r0 = f.ravel()[m]; ww = np.sqrt(w.ravel()[m]); s = None; e0 = 1e99
        for k in range(n):
            c = ap(it @ A, x); v = tri(t, c); G = np.stack([tri(d, c) for d in gt], 1) @ it[:3,:3]
            if s is None: s = (r0 @ v)/(v @ v)
            J = np.c_[(s*G[:, :, None]*np.c_[x, np.ones(len(x))][:, None, :]).reshape(len(x), 12), v]*ww[:, None]
            r = (r0 - s*v)*ww; e = r @ r; H = J.T @ J; d = np.linalg.solve(H + 1e-3*np.diag(np.diag(H)), J.T @ r)
            A[:3] += d[:12].reshape(3, 4); s += d[12]
            if abs(e0-e) < 1e-6*e: break
            e0 = e
    return A
def box(v, r=2): return ndi.uniform_filter(v, 2*r+1, mode="constant")
def diffeo(F, aff_f, w, T, aff_t, A, levels=((2, 45), (1, 30)), sig_u=1.6, sig_t=.5):
    """Greedy diffeomorphic registration (local cross-correlation force, compositive updates).
    Returns the displacement u (mm, template space, on the grid of F): template x -> T1 at A(x+u)."""
    it = np.linalg.inv(aff_t) @ A; u = None
    for st, n in levels:
        f = (ndi.gaussian_filter(F, .5*st)[::st, ::st, ::st] if st > 1 else F).astype(np.float32); af = aff_f.copy(); af[:3,:3] = af[:3,:3]*st
        sh = f.shape; g = grid(sh, af); inv = np.linalg.inv(af); vs = np.abs(np.diag(af)[:3]); sg = np.sign(np.diag(af)[:3]); Tm = tri(ndi.gaussian_filter(T, .4*st*3/np.linalg.norm(aff_t[:3,:3], axis=0)).astype(np.float32), ap(it, g)).reshape(sh)
        ww = w[::st, ::st, ::st]
        u = np.zeros(sh+(3,), np.float32) if u is None else np.stack([tri(ndi.gaussian_filter(u[..., a], .5), ap(inv0, g)).reshape(sh) for a in range(3)], -1)
        mf = box(f); vf = box(f*f)-mf*mf
        for k in range(n):
            m = tri(Tm, ap(inv, g+u.reshape(-1, 3))).reshape(sh); mm = box(m); vm = box(m*m)-mm*mm; c = box(f*m)-mf*mm; e = 1e-3*float(vf.mean())*float(vm.mean())+1e-12
            dn = vf*vm+e; frc = 2*c/dn*((f-mf) - c/(vm+1e-6)*(m-mm)); d = np.stack([np.gradient(m, axis=a)/vs[a]*sg[a] for a in range(3)], -1)
            v = np.stack([ndi.gaussian_filter(frc*d[..., a]*ww, sig_u, truncate=3) for a in range(3)], -1); mx = np.sqrt((v**2).sum(-1)).max(); v *= .35*vs[0]/(mx+1e-12)*(1 if k < .7*n else .5)
            y = g+v.reshape(-1, 3); cy = ap(inv, y); u = np.stack([tri(u[..., a], cy) for a in range(3)], -1).reshape(sh+(3,)) + v
            u = np.stack([ndi.gaussian_filter(u[..., a], sig_t*.6, truncate=3) for a in range(3)], -1)
        inv0 = inv
    return u
def invert(u, aff, x, n=15):
    """y with y + u(y) = x, by fixed-point iteration."""
    i = np.linalg.inv(aff); y = x.copy()
    for _ in range(n): c = ap(i, y); y = x - np.stack([tri(u[..., a], c) for a in range(3)], 1)
    return y
def segment(t, P):
    """GM, WM, CSF posteriors in template space: Gaussian mixture with the template's tissue priors and a smooth bias field."""
    b = P.sum(0) > .3; X = np.where(b, t, 0).astype(np.float32); pr = P[:, b]/P[:, b].sum(0); B = np.ones(t.shape, np.float32); post = pr.copy()
    for it in range(12):
        y = X[b]/B[b]; mu = (post*y).sum(1)/post.sum(1); sd = np.sqrt((post*(y-mu[:, None])**2).sum(1)/post.sum(1))
        L = pr*np.exp(-.5*((y-mu[:, None])/sd[:, None])**2)/sd[:, None]; post = (L+1e-12)/(L+1e-12).sum(0)
        if it > 2:
            e = np.zeros(t.shape, np.float32); e[b] = (post*mu[:, None]).sum(0); q = np.zeros_like(e); q[b] = 1/sd.mean()**2
            B = ndi.gaussian_filter(X*e, 9)/np.maximum(ndi.gaussian_filter(e*e*b, 9), 1e-6); B = np.clip(B, .3, 3); B[~b] = 1
    o = np.zeros_like(P); o[:, b] = post*np.minimum(P[:, b].sum(0), 1); return o, mu

# ---------------------------------------------------------------- first level
def hrf(dt):
    from scipy.stats import gamma
    t = np.arange(0, 32+dt/2, dt); h = gamma.pdf(t, 6)-gamma.pdf(t, 16)/6; return h/h.sum()
TR, NT = 2.5, 145
_h = hrf(TR/16)
def reg(on):
    """Canonical-HRF regressor of zero-duration events (SPM defaults: 16 bins per TR, sampled at bin 8)."""
    u = np.zeros(NT*16+16); np.add.at(u, np.clip(np.round(np.asarray(on)/(TR/16)).astype(int), 0, len(u)-1), 1.); return np.convolve(u, _h)[:NT*16][7::16]
def dct(n=NT, cut=128): k = int(2*n*TR/cut+1); t = np.arange(n); return np.stack([np.cos(math.pi*(2*t+1)*j/(2*n)) for j in range(1, k)], 1)
def nuis(mot, out):
    m = mot-mot.mean(0); m = m/(np.abs(m).max(0)+1e-9); O = np.zeros((NT, int(out.sum()))); O[np.flatnonzero(out), np.arange(O.shape[1])] = 1
    return np.c_[np.ones(NT), m, dct(), O]
def whiten(Y, X):
    """AR(1) coefficient pooled over voxels from OLS residuals, then prewhitening (Y time x voxels)."""
    r = Y - X @ (np.linalg.pinv(X) @ Y); rho = float((r[1:]*r[:-1]).sum()/(r*r).sum())
    f = lambda a: np.concatenate([a[:1]*math.sqrt(1-rho**2), a[1:]-rho*a[:-1]]); return f, rho
def lss(Y, on_s, on_all, N):
    """Least-squares-single t maps. One regressor for the trial's sound, one for all other events."""
    A = np.stack([reg([o]) for o in on_s], 1).astype(np.float32); T = reg(on_all).astype(np.float32); f, rho = whiten(Y, np.c_[reg(on_s), T, N].astype(np.float32))
    Y = f(Y); A = f(A); T = f(T); N = f(N.astype(np.float32)); Q, _ = np.linalg.qr(N); P = lambda a: a - Q @ (Q.T @ a)
    Y = P(Y); A = P(A).astype(np.float32); B = P(T)[:, None]-A; df = NT-np.linalg.matrix_rank(N)-2
    ay = A.T @ Y; by = B.T @ Y; aa = (A*A).sum(0); bb = (B*B).sum(0); ab = (A*B).sum(0); yy = (Y*Y).sum(0); D = aa*bb-ab**2
    b1 = (bb[:, None]*ay-ab[:, None]*by)/D[:, None]; b2 = (aa[:, None]*by-ab[:, None]*ay)/D[:, None]; s2 = (yy-b1*ay-b2*by)/df
    return (b1/np.sqrt(s2*(bb/D)[:, None])).astype(np.float32), rho

# ---------------------------------------------------------------- searchlight
@njit(cache=True, fastmath=True)
def rdm_fit(P, M):
    """P 40 x voxels patterns; M models x 780 (ranks, centred, unit norm). Spearman of 1 - Pearson with each model."""
    n, v = P.shape
    for i in range(n):
        m = P[i].mean(); s = 0.
        for j in range(v): P[i, j] -= m; s += P[i, j]**2
        s = 1/math.sqrt(s+1e-20)
        for j in range(v): P[i, j] *= s
    d = np.empty(n*(n-1)//2, np.float32); k = 0
    for i in range(n):
        for j in range(i+1, n):
            s = np.float32(0.)
            for q in range(v): s += P[i, q]*P[j, q]
            d[k] = 1-s; k += 1
    o = np.argsort(d); L = len(d); mu = (L-1)/2; sd = math.sqrt(L*(L*L-1)/12.); r = np.zeros(len(M))
    for q in range(len(M)):
        s = 0.
        for k in range(L): s += (k-mu)*M[q, o[k]]
        r[q] = s/sd
    return r
@njit(cache=True, fastmath=True)
def searchlight(T, idx, ijk, off, M):
    """T windows x 40 x voxels; idx volume of voxel numbers (-1 outside); returns windows x models x voxels Fisher z and sphere sizes."""
    W, n, V = T.shape; out = np.zeros((W, len(M), V), np.float32); size = np.zeros(V, np.int64); nb = np.empty(len(off), np.int64); X, Y, Z = idx.shape
    for c in range(V):
        k = 0
        for o in range(len(off)):
            i = ijk[c, 0]+off[o, 0]; j = ijk[c, 1]+off[o, 1]; q = ijk[c, 2]+off[o, 2]
            if i >= 0 and j >= 0 and q >= 0 and i < X and j < Y and q < Z and idx[i, j, q] >= 0: nb[k] = idx[i, j, q]; k += 1
        size[c] = k
        if k < 3: continue
        for w in range(W):
            P = np.empty((n, k), np.float32)
            for i in range(n):
                for q in range(k): P[i, q] = T[w, i, nb[q]]
            out[w, :, c] = np.arctanh(rdm_fit(P, M))
    return out, size
def ball(r): q = np.arange(-int(r), int(r)+1); g = np.stack(np.meshgrid(q, q, q, indexing="ij"), -1).reshape(-1, 3); return g[(g**2).sum(1) <= r*r+1e-9]
def nconv(v, m, c, thr=.5):
    """Trilinear samples of a masked map, renormalized by the mask; NaN where the mask covers less than thr."""
    w = tri(m, c); s = tri(v, c)
    with np.errstate(all="ignore"): return np.where(w >= thr, s/w, np.nan).astype(np.float32)
E
cat > dev/t1.py <<'E'
import sys,time,io,json,gzip,numpy as np,nibabel as nib,urllib.request,urllib.parse
sys.path.insert(0,"dev"); from imaging import *; from concurrent.futures import ThreadPoolExecutor
man=json.load(open("man.json"))
def get(p): return urllib.request.urlopen("https://s3.amazonaws.com/openneuro.org/ds003764/"+urllib.parse.quote(p)+"?versionId="+man[p]["cands"][0]).read()
def tf(k): return nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(f"https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_{k}.nii.gz").read()))
with ThreadPoolExecutor(5) as ex: F,g,w,c,bm=ex.map(tf,["T1w","label-GM_probseg","label-WM_probseg","label-CSF_probseg","desc-brain_mask"])
a2=F.affine; F2=np.asarray(F.dataobj,dtype="f4"); P=np.stack([np.asarray(i.dataobj,dtype="f4") for i in(g,w,c)]); BM=np.asarray(bm.dataobj,dtype="f4")
sh3=(65,77,65); a3=np.diag([3,3,3,1.]); a3[:3,3]=[-96,-132,-78]; g3=grid(sh3,a3); r3=lambda v,s=.6: tri(ndi.gaussian_filter(v,s).astype("f4"),ap(np.linalg.inv(a2),g3)).reshape(sh3)
F3=r3(F2); B3=r3(BM); W=ndi.gaussian_filter(np.clip(ndi.grey_dilation(B3,size=3),0,1),.7)+.02
print(F.affine.tolist(),F.shape)
for s in sys.argv[1:]:
    fs=[f"{s}/ses-01/func/{s}_ses-01_task-categorization_run-0{r}_bold.nii" for r in range(1,7)]+[f"{s}/ses-01/anat/{s}_ses-01_T1w.nii"]
    t=time.time()
    with ThreadPoolExecutor(7) as ex: im=[nib.Nifti1Image.from_bytes(b) for b in ex.map(get,fs)]
    print(s,"dl",round(time.time()-t,1)); t=time.time()
    T=np.asarray(im[6].dataobj,dtype="f4"); aT=im[6].affine; A=affine_fit(F3,a3,W,T,aT); print("affine",round(time.time()-t,1)); t=time.time()
    q=lambda u: np.corrcoef(tri(ndi.gaussian_filter(T,1.2),ap(np.linalg.inv(aT)@A,g3+u.reshape(-1,3)))[B3.ravel()>.5],F3[B3>.5])[0,1]
    print("  aff corr",round(q(np.zeros(sh3+(3,))),3),np.round(np.linalg.svd(A[:3,:3])[1],3))
    t=time.time(); u=diffeo(F3,a3,W,T,aT,A); print("diffeo",round(time.time()-t,1),"corr",round(q(u),3),"max u",np.abs(u).max().round(1)); 
    J=np.linalg.det(np.eye(3)+np.stack([np.stack(np.gradient(u[...,a],3.),-1) for a in range(3)],-2)); print("  jac",J[B3>.5].min().round(2),J[B3>.5].max().round(2))
    t=time.time(); runs=[np.asarray(i.dataobj) for i in im[:6]]; R=realign(runs,[i.affine for i in im[:6]]); print("realign",round(time.time()-t,1)); p=np.array([params(x) for r in R for x in r]); print("  end-of-run params",p[144::145].round(2).tolist())
    t=time.time(); mean=runs[0].mean(3).astype("f4"); C,nmi,x=coreg(mean,im[0].affine,T,aT); print("coreg",round(time.time()-t,1),nmi.round(4),x.round(2))
    np.savez(f"dev/{s}.npz",A=A,u=u,C=C,mean=mean,ae=im[0].affine,p=p,T=T[::2,::2,::2],aT=aT)
E
OMP_NUM_THREADS=1 v/bin/python -u dev/t1.py sub-01; date -u
```

```
[[2.0, 0.0, 0.0, -96.5], [0.0, 2.0, 0.0, -132.5], [0.0, 0.0, 2.0, -78.5], [0.0, 0.0, 0.0, 1.0]] (97, 115, 97)
sub-01 dl 3.3
/tmp/claude-1001/dev/imaging.py:127: RuntimeWarning: overflow encountered in cast
  if abs(e0-e) < 1e-6*e: break
affine 13.4
  aff corr 0.621 [0.993 0.831 0.811]
diffeo 18.1 corr 0.894 max u 18.5
  jac -0.0 14.1
realign 7.6
  end-of-run params [[-0.02, -0.02, -0.03, -0.0, 0.0, -0.0], [-0.02, -0.06, 0.08, 0.0, 0.0, 0.0], [0.02, -0.1, -0.05, 0.0, 0.0, -0.0], [-0.08, -0.1, -0.02, 0.01, -0.0, 0.0], [-0.01, -0.22, -0.23, 0.02, -0.0, 0.0], [-0.01, -0.01, -0.9, 0.01, 0.0, -0.0]]
coreg 9.1 1.0413 [  0.79 -14.66  -2.8    2.53  -2.23   1.01]
Thu Dec 31 16:38:37 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dev/t2.py <<'E'
import sys,time; sys.argv=["x"]+sys.argv[1:]
src=open("dev/t1.py").read().split("for s in sys.argv[1:]:")[0]; exec(src)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
s=sys.argv[1]; i=nib.Nifti1Image.from_bytes(get(f"{s}/ses-01/anat/{s}_ses-01_T1w.nii")); T=np.asarray(i.dataobj,dtype="f4"); aT=i.affine
t=time.time(); A=affine_fit(F3,a3,W,T,aT); print("affine",time.time()-t,np.linalg.svd(A[:3,:3])[1].round(3))
q=lambda im: np.corrcoef(im[B3>.5],F3[B3>.5])[0,1]
gmw=lambda u: tri(ndi.gaussian_filter(T,.8),ap(np.linalg.inv(aT)@A,g3+u.reshape(-1,3))).reshape(sh3)
rows=[F3,gmw(np.zeros(sh3+(3,)))]; ttl=["template","affine"]
for su,st in ((1.6,.5),(2.2,1.2),(2.5,2.)):
    t=time.time(); u=diffeo(F3,a3,W,T,aT,A,sig_u=su,sig_t=st); J=np.linalg.det(np.eye(3)+np.stack([np.stack(np.gradient(u[...,a],3.),-1) for a in range(3)],-2))[B3>.5]
    im=gmw(u); print(su,st,round(time.time()-t,1),"corr",round(q(im),3),"jac pct",np.percentile(J,[0,1,50,99,100]).round(2),"max",np.abs(u[B3>.5]).max().round(1)); rows.append(im); ttl.append(f"{su}/{st}")
fig,ax=plt.subplots(len(rows),5,figsize=(11,2.3*len(rows)))
for r,(v,n) in enumerate(zip(rows,ttl)):
    for c,(d,k) in enumerate(((0,32),(0,20),(1,38),(2,30),(2,42))): ax[r,c].imshow(np.take(v,k,d).T,origin="lower",cmap="gray"); ax[r,c].contour(np.take(B3,k,d).T,[.5],colors="r",linewidths=.5); ax[r,c].axis("off")
    ax[r,0].set_title(n)
plt.tight_layout(); plt.savefig(f"dev/n_{s}.png",dpi=60)
E
OMP_NUM_THREADS=1 v/bin/python -W ignore dev/t2.py sub-01 & OMP_NUM_THREADS=1 v/bin/python -W ignore dev/t2.py sub-34 & wait
```

```
[[2.0, 0.0, 0.0, -96.5], [0.0, 2.0, 0.0, -132.5], [0.0, 0.0, 2.0, -78.5], [0.0, 0.0, 0.0, 1.0]] (97, 115, 97)
affine 13.094839096069336 [0.993 0.831 0.811]
1.6 0.5 18.1 corr 0.877 jac pct [-0.    0.08  0.8   4.05 14.1 ] max 18.5
2.2 1.2 18.8 corr 0.768 jac pct [0.32 0.47 1.05 1.77 2.51] max 10.4
2.5 2.0 19.6 corr 0.716 jac pct [0.65 0.75 1.06 1.35 1.48] max 7.5
[[2.0, 0.0, 0.0, -96.5], [0.0, 2.0, 0.0, -132.5], [0.0, 0.0, 2.0, -78.5], [0.0, 0.0, 0.0, 1.0]] (97, 115, 97)
affine 13.031850337982178 [0.976 0.822 0.759]
1.6 0.5 18.0 corr 0.877 jac pct [0.03 0.1  0.85 3.96 9.04] max 20.6
2.2 1.2 18.9 corr 0.768 jac pct [0.44 0.62 1.07 1.84 2.32] max 9.6
2.5 2.0 20.2 corr 0.727 jac pct [0.71 0.78 1.09 1.44 1.61] max 8.2
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/n_sub-01.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/n_sub-34.png"
}
```

Result: no output.

**Agent**

The alignment is good. I'll use an intermediate regularisation, then write the full per-subject function covering segmentation, GLMs, LSS and searchlight.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/sig_u=1.6, sig_t=.5/sig_u=2.0, sig_t=.8/' dev/imaging.py; cat > dev/subj.py <<'E'
import sys,time,io,json,gzip,numpy as np,nibabel as nib,urllib.request,urllib.parse,pandas as pd,pickle,warnings
warnings.filterwarnings("ignore")
sys.path.insert(0,"dev"); from imaging import *; from concurrent.futures import ThreadPoolExecutor
from scipy.spatial.distance import pdist
man=json.load(open("man.json")); BASE="https://s3.amazonaws.com/openneuro.org/ds003764/"
def get(p):
    for i in range(4):
        try: return urllib.request.urlopen(BASE+urllib.parse.quote(p)+"?versionId="+man[p]["cands"][0],timeout=60).read()
        except Exception as e: err=e; time.sleep(2)
    raise err
def tf(k): return nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(f"https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_{k}.nii.gz").read()))
GSH=(53,63,46); GA=np.array([[-3,0,0,78],[0,3,0,-112],[0,0,3,-50],[0,0,0,1.]]); GX3=grid(GSH,GA)
SH3=(65,77,65); A3=np.diag([3,3,3,1.]); A3[:3,3]=[-96,-132,-78]; G3=grid(SH3,A3)
def template():
    with ThreadPoolExecutor(5) as ex: F,g,w,c,bm=ex.map(tf,["T1w","label-GM_probseg","label-WM_probseg","label-CSF_probseg","desc-brain_mask"])
    f=lambda i: np.asarray(i.dataobj,dtype="f4"); a=F.affine; r=lambda v: tri(ndi.gaussian_filter(v,.6).astype("f4"),ap(np.linalg.inv(a),G3)).reshape(SH3)
    B3=r(f(bm)); return dict(a=a,P=np.stack([f(g),f(w),f(c)]),F3=r(f(F)),B3=B3,W=(ndi.gaussian_filter(np.clip(ndi.grey_dilation(B3,size=3),0,1),.7)+.02).astype("f4"),sh=F.shape, bm=tri(f(bm),ap(np.linalg.inv(a),GX3)))
def composite(R,rel):
    """ART's composite movement: the largest displacement of six points on the head's bounding box."""
    pts=np.array([[70,0,0],[-70,0,0],[0,70,0],[0,-110,0],[0,0,75],[0,0,-45.]]); q=np.array([ap(M,pts) for M in R])
    d=q-q[0] if rel else np.diff(q,axis=0,prepend=q[:1]); return np.sqrt((d**2).sum(-1)).max(1)
def subject(s,ev,rdm,tp,gmthr=.2,keep_t=True):
    tm={}; t=time.time()
    def lap(k): nonlocal t; tm[k]=round(time.time()-t,1); t=time.time()
    fs=[f"{s}/ses-01/func/{s}_ses-01_task-categorization_run-0{r}_bold.nii" for r in range(1,7)]+[f"{s}/ses-01/anat/{s}_ses-01_T1w.nii"]
    with ThreadPoolExecutor(4) as ex: im=[nib.Nifti1Image.from_bytes(b) for b in ex.map(get,fs)]
    lap("read"); T=np.asarray(im[6].dataobj,dtype="f4"); aT=im[6].affine; A=affine_fit(tp["F3"],A3,tp["W"],T,aT); u=diffeo(tp["F3"],A3,tp["W"],T,aT,A)
    us=lambda x: x+np.stack([tri(u[...,a],ap(np.linalg.inv(A3),x)) for a in range(3)],1)
    B=tp["B3"]>.5; n3=tri(ndi.gaussian_filter(T,1.2),ap(np.linalg.inv(aT)@A,us(G3))).reshape(SH3); q=np.corrcoef(n3[B],tp["F3"][B])[0,1]; lap("norm")
    g2=grid(tp["sh"],tp["a"]); t2=tri(T,ap(np.linalg.inv(aT)@A,us(g2))).reshape(tp["sh"]); post,mu=segment(t2,tp["P"]); lap("seg")
    affs=[i.affine for i in im[:6]]; ae=affs[0]; runs=[np.asarray(i.dataobj) for i in im[:6]]; R=realign(runs,affs); lap("realign")
    mean=np.zeros(runs[0].shape[:3],"f4"); C,nmi,_=coreg(runs[0][...,::8].mean(3).astype("f4"),ae,T,aT); lap("coreg")
    # template position of every EPI voxel, and EPI voxel of every group voxel
    xe=grid(runs[0].shape[:3],ae); y=invert(u,A3,ap(np.linalg.inv(A)@C,xe)); ia=np.linalg.inv(tp["a"])
    gm=tri(ndi.gaussian_filter(post[0],3.5/2.3548/2),ap(ia,y)).reshape(runs[0].shape[:3]); br=tri(ndi.gaussian_filter(tp["P"].sum(0),.7),ap(ia,y)).reshape(gm.shape)>.5
    c3=ap(np.linalg.inv(ae)@np.linalg.inv(C)@A,us(GX3))
    sh=gm.shape; fw=6/2.3548/np.linalg.norm(ae[:3,:3],axis=0); Ys=[];Yu=[];gl=[]; ref=None
    for r,(d,a) in enumerate(zip(runs,affs)):
        us_=np.empty((NT,)+sh,"f4"); un=np.empty((NT,)+sh,"f4"); ia_=np.linalg.inv(a)
        for k in range(NT):
            v=cub(ndi.spline_filter(d[...,k].astype("f4"),3,output=np.float32,mode="mirror"),ia_@R[r][k]@ae,sh); un[k]=v; us_[k]=ndi.gaussian_filter(v,fw,truncate=3)
        if r==0: mean=un.mean(0); ok=(un.min(0)>0)
        else: ok&=(un.min(0)>0)
        gl.append(un[:,br].mean(1)); Ys.append(us_); Yu.append(un)
    M=(gm>gmthr)&br&ok&(mean>.25*mean[br].mean()); lap("reslice")
    comp={k:np.stack([composite(x,rel) for x in R]) for k,rel in(("scan",0),("ref",1))}; comp["ref"]=composite([x for r in R for x in r],1).reshape(6,NT)
    gl=np.array(gl); mot=np.array([[params(x) for x in r] for r in R]); z=np.abs(gl-gl.mean(1,keepdims=True))/gl.std(1,ddof=1,keepdims=True); out=(z>3)|(comp["scan"]>1)
    ijk=np.argwhere(M); idx=np.full(sh,-1,np.int64); idx[M]=np.arange(len(ijk)); beta=[];tt=[];rhos=[];roi=[]
    lab=tp["lab"]; yl=np.round(ap(np.linalg.inv(tp["laba"]),y)).astype(int).reshape(sh+(3,))[M]; yl=np.clip(yl,0,np.array(lab.shape)-1); nl=lab[tuple(yl.T)]
    for r in range(6):
        e=ev[r]; g0=100/gl[r].mean(); N=nuis(mot[r],out[r]); on=e["on"]; fb=e["fb"]; acc=e["acc"]; resp=e["resp"]
        Y=Ys[r][:,M]*g0; b=[]
        for nr in(1,0):
            cols=[on,fb[acc==1],fb[(acc==0)&(resp>0)]]+([fb[resp==0]] if nr and (resp==0).any() else [])
            X=np.c_[np.stack([reg(o) for o in cols],1),N]; f,rho=whiten(Y,X); bb=np.linalg.lstsq(f(X),f(Y),rcond=None)[0][:3]
            for j in(1,2):
                if len(cols[j])==0: bb[j]=np.nan
            b.append(bb)
        beta.append(np.concatenate(b)); rhos.append(rho)
        roi.append([Y[:,np.isin(nl,l)].mean(1) for l in tp["rois"]])
        tr,_=lss(Yu[r][:,M]*g0,on,np.r_[on,fb],N); tt.append(tr[np.argsort(e["item"])])   # sound order 1 to 40
    lap("glm"); tt=np.array(tt); bad=~np.isfinite(tt).all((0,1)); tt[:,:,bad]=0
    W5=np.stack([(tt[w]+tt[w+1])/2 for w in range(5)]); Mo=np.stack([rdm[k] for k in ("log","raw")]).astype("f4"); z5,size=searchlight(W5,idx,ijk,ball(3),Mo); lap("searchlight")
    mm=M.astype("f4")
    def tomni(v): f=np.zeros(sh,"f4"); f[M]=v; return nconv(f,mm,c3)
    BE=np.stack([[tomni(np.nan_to_num(v)) if np.isfinite(v).any() else np.full(len(c3),np.nan,"f4") for v in b] for b in beta]); RS=np.stack([[tomni(v) for v in w] for w in z5]); lap("tomni")
    return dict(s=s,beta=BE,rs=RS,tt=tt.astype(np.float16) if keep_t else None,pos=y[M.ravel()].astype("f4"),gl=gl,mot=mot,comp=comp,out=out,rho=rhos,q=q,nmi=nmi,nv=len(ijk),size=size.mean(),nbr=int(br.sum()),roi=np.array(roi),tm=tm,A=np.linalg.svd(A[:3,:3])[1],n3=n3.astype("f4"),gmpost=tri(post[0].astype("f4"),ap(ia,GX3)),mu=mu)
def aal():
    import tarfile
    t=tarfile.open(fileobj=io.BytesIO(urllib.request.urlopen("https://www.gin.cnrs.fr/wp-content/uploads/aal2_for_SPM12.tar.gz").read()))
    i=nib.Nifti1Image.from_bytes(gzip.decompress(t.extractfile("aal/aal2.nii.gz").read())); names={int(l.split()[0]):l.split()[1] for l in t.extractfile("aal/aal2.nii.txt").read().decode().splitlines() if l.strip()}
    return np.asarray(i.dataobj).astype(np.int16),i.affine,names
def setup():
    b=pd.read_pickle("behav.pkl"); b.columns=[c.replace("subject code","sub").replace("stim.","") for c in b.columns]; b=b.sort_values(["sub","block","stim_onset"])
    EV={s:[dict(on=e.stim_onset.values,fb=e.feedback_onset.values,acc=e.ACC.values,resp=e.RESP.fillna(0).values,item=e.item.values) for _,e in d.groupby("block")] for s,d in b.groupby("sub")}
    st=b.groupby("sub").structure.first(); it=b.groupby(["structure","item"])[["specMod","tempMod"]].first(); from scipy.stats import rankdata
    def rk(d): r=rankdata(d); r-=r.mean(); return r/np.sqrt((r**2).sum())
    RD={s:{"log":rk(pdist(np.log(it.loc[s].values),"seuclidean")),"raw":rk(pdist(it.loc[s].values,"seuclidean"))} for s in("ii","rb")}
    tp=template(); tp["lab"],tp["laba"],names=aal(); nm={v:k for k,v in names.items()}; tp["rois"]=[[nm[f"{r}_{h}"] for r in R for h in "LR"] for R in(["Heschl","Temporal_Sup"],["Calcarine","Occipital_Mid","Occipital_Inf"],["Precentral","Postcentral"])]
    return b,EV,st,RD,tp,names
if __name__=="__main__":
    b,EV,st,RD,tp,names=setup(); import resource
    for s in sys.argv[1:]:
        t=time.time(); o=subject(s,EV[s],RD[st[s]],tp); print(s,st[s],round(time.time()-t,1),o["tm"],{k:o[k] for k in("nv","nbr","size","q","nmi","rho")},"out%",100*o["out"].mean(),"mem",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,flush=True)
        pickle.dump(o,open(f"dev/o_{s}.pkl","wb"))
E
(OMP_NUM_THREADS=1 v/bin/python dev/subj.py sub-01 & OMP_NUM_THREADS=1 v/bin/python dev/subj.py sub-02 & OMP_NUM_THREADS=1 v/bin/python dev/subj.py sub-34 & wait); date -u
```

```
sub-02 rb 208.0 {'read': 8.8, 'norm': 41.2, 'seg': 15.3, 'realign': 13.6, 'coreg': 7.6, 'reslice': 49.4, 'glm': 6.6, 'searchlight': 64.5, 'tomni': 0.7} {'nv': 16565, 'nbr': 25372, 'size': np.float64(86.2173860549351), 'q': np.float64(0.8279667175838479), 'nmi': np.float64(1.0492784179362744), 'rho': [0.11938233796870402, 0.2603759388332639, 0.2890773818741551, 0.3082859902874644, 0.14924858362461454, 0.1759285165766108]} out% 2.8735632183908044 mem 1.940828
sub-01 ii 216.8 {'read': 9.2, 'norm': 41.9, 'seg': 16.2, 'realign': 13.5, 'coreg': 11.2, 'reslice': 69.9, 'glm': 6.6, 'searchlight': 47.5, 'tomni': 0.7} {'nv': 18196, 'nbr': 25943, 'size': np.float64(86.66388217190591), 'q': np.float64(0.8274511228954643), 'nmi': np.float64(1.041991411671958), 'rho': [-0.0920122426174136, -0.14279279525370756, -0.1286130758309419, -0.058609789191221756, -0.04260842795429469, -0.06920642371858282]} out% 1.3793103448275863 mem 1.925092
sub-34 ii 226.4 {'read': 12.4, 'norm': 35.2, 'seg': 10.9, 'realign': 10.3, 'coreg': 9.5, 'reslice': 70.9, 'glm': 7.1, 'searchlight': 69.3, 'tomni': 0.7} {'nv': 21173, 'nbr': 27171, 'size': np.float64(91.9223067113777), 'q': np.float64(0.820164160316559), 'nmi': np.float64(1.047115236245234), 'rho': [0.15143847623763015, 0.20209806761994029, 0.1756692135484757, 0.16360765289069515, 0.12814458783658184, 0.23734267646525917]} out% 0.8045977011494253 mem 1.945028
Thu Dec 31 16:45:01 UTC 2026
Shell cwd was reset to
```

**Agent**

All stages work, and the mean sphere holds 86 to 92 voxels, against 90 in the paper. At about 200 s per subject the notebook would take roughly 50 minutes, so I'm speeding up the slow stages.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
s=open("dev/imaging.py").read()
# masked spline sampling + fast prefilter + fast smoothing
s=s.replace('''def cub(v, M, shape):
    """Cubic B-spline samples of prefiltered v on a grid of `shape` mapped by the 4x4 matrix M."""''','''def cub(v, M, shape, mask):
    """Cubic B-spline samples of prefiltered v on the masked voxels of a grid of `shape` mapped by the 4x4 matrix M."""''')
s=s.replace("                ok = True\n                for a in range(3):\n                    n = v.shape[a]; p","                if not mask[i,j,k]: continue\n                ok = True\n                for a in range(3):\n                    n = v.shape[a]; p")
s=s.replace('''def grid(shape, aff):''','''@njit(cache=True, fastmath=True)
def prefilter(v):
    """Cubic B-spline coefficients of v (mirror boundaries)."""
    z = math.sqrt(3.)-2; o = (v*np.float32(216.)).astype(np.float32)
    for ax in range(3):
        n = o.shape[ax]; a = o if ax == 0 else (o.transpose(1, 0, 2) if ax == 1 else o.transpose(2, 0, 1)); f = np.float32(z)
        s = np.zeros(a.shape[1:], np.float32); w = 1.
        for k in range(min(n, 14)):
            for i in range(a.shape[1]):
                for j in range(a.shape[2]): s[i, j] += w*a[k, i, j]
            w *= z
        for i in range(a.shape[1]):
            for j in range(a.shape[2]): a[0, i, j] = s[i, j]
        for k in range(1, n):
            for i in range(a.shape[1]):
                for j in range(a.shape[2]): a[k, i, j] += f*a[k-1, i, j]
        g = np.float32(z/(z*z-1))
        for i in range(a.shape[1]):
            for j in range(a.shape[2]): a[n-1, i, j] = g*(a[n-1, i, j]+f*a[n-2, i, j])
        for k in range(n-2, -1, -1):
            for i in range(a.shape[1]):
                for j in range(a.shape[2]): a[k, i, j] = f*(a[k+1, i, j]-a[k, i, j])
    return o
@njit(cache=True, fastmath=True)
def smooth(v, sg):
    """Gaussian smoothing (sg in voxels per axis), kernel cut at 3 voxels, renormalized at the borders."""
    o = v.copy(); X, Y, Z = v.shape
    for ax in range(3):
        w = np.exp(-.5*(np.arange(-3, 4)/sg[ax])**2).astype(np.float32); w /= w.sum(); t = np.zeros_like(o); n = v.shape[ax]
        for i in range(X):
            for j in range(Y):
                for q in range(7):
                    if ax == 0:
                        a = min(max(i+q-3, 0), n-1)
                        for k in range(Z): t[i, j, k] += w[q]*o[a, j, k]
                    elif ax == 1:
                        a = min(max(j+q-3, 0), n-1)
                        for k in range(Z): t[i, j, k] += w[q]*o[i, a, k]
                    else:
                        for k in range(Z): t[i, j, k] += w[q]*o[i, j, min(max(k+q-3, 0), n-1)]
        o = t
    return o

def grid(shape, aff):''')
# searchlight
a=s.index("@njit(cache=True, fastmath=True)\ndef rdm_fit"); b=s.index("def ball(r)")
s=s[:a]+'''@njit(cache=True, fastmath=True)
def order(d, lo, hi):
    """Indices that sort d (bucket sort, then insertion)."""
    L = len(d); nb = 2048; f = (nb-1)/max(hi-lo, 1e-12); cnt = np.zeros(nb+1, np.int64); b = np.empty(L, np.int64); o = np.empty(L, np.int64)
    for k in range(L): b[k] = int((d[k]-lo)*f); cnt[b[k]+1] += 1
    for k in range(nb): cnt[k+1] += cnt[k]
    for k in range(L): o[cnt[b[k]]] = k; cnt[b[k]] += 1
    for k in range(1, L):
        x = o[k]; j = k-1
        while j >= 0 and d[o[j]] > d[x]: o[j+1] = o[j]; j -= 1
        o[j+1] = x
    return o
@njit(cache=True, fastmath=True)
def rdm_fit(P, M):
    """P voxels x 40 patterns; M models x 780 (ranks, centred, unit norm). Spearman of 1 - Pearson with each model."""
    v, n = P.shape; m = np.zeros(n, np.float32)
    for q in range(v):
        for i in range(n): m[i] += P[q, i]
    for q in range(v):
        for i in range(n): P[q, i] -= m[i]/v
    C = np.dot(P.T, P); d = np.empty(n*(n-1)//2, np.float32); k = 0; lo = 1e9; hi = -1e9
    for i in range(n): m[i] = 1/math.sqrt(C[i, i]+1e-20)
    for i in range(n):
        for j in range(i+1, n):
            x = 1-C[i, j]*m[i]*m[j]; d[k] = x; k += 1; lo = min(lo, x); hi = max(hi, x)
    o = order(d, lo, hi); L = len(d); mu = (L-1)/2; sd = math.sqrt(L*(L*L-1)/12.); r = np.zeros(len(M))
    for q in range(len(M)):
        s = 0.
        for k in range(L): s += (k-mu)*M[q, o[k]]
        r[q] = s/sd
    return r
@njit(cache=True, fastmath=True)
def searchlight(T, idx, ijk, off, M):
    """T voxels x windows x 40; idx volume of voxel numbers (-1 outside); returns windows x models x voxels Fisher z and sphere sizes."""
    V, W, n = T.shape; out = np.zeros((W, len(M), V), np.float32); size = np.zeros(V, np.int64); nb = np.empty(len(off), np.int64); X, Y, Z = idx.shape
    for c in range(V):
        k = 0
        for o in range(len(off)):
            i = ijk[c, 0]+off[o, 0]; j = ijk[c, 1]+off[o, 1]; q = ijk[c, 2]+off[o, 2]
            if i >= 0 and j >= 0 and q >= 0 and i < X and j < Y and q < Z and idx[i, j, q] >= 0: nb[k] = idx[i, j, q]; k += 1
        size[c] = k
        if k < 3: continue
        for w in range(W):
            P = np.empty((k, n), np.float32)
            for q in range(k):
                for i in range(n): P[q, i] = T[nb[q], w, i]
            out[w, :, c] = np.arctanh(rdm_fit(P, M))
    return out, size
'''+s[b:]
# cheaper bias field
s=s.replace("if it > 2:\n","if it in (3, 6, 9):\n").replace("range(12):\n        y = X[b]","range(11):\n        y = X[b]").replace("ndi.gaussian_filter(X*e, 9)","gf(X*e)").replace("ndi.gaussian_filter(e*e*b, 9)","gf(e*e*b)").replace("def segment(t, P):","gf = lambda a: ndi.gaussian_filter(a, 9, truncate=2.)\ndef segment(t, P):")
# affine on 2 mm image
s=s.replace('''    it = np.linalg.inv(aff_t); A = np.eye(4); g = grid(F.shape, aff_f)''','''    T = ndi.gaussian_filter(T, .8, truncate=2.5)[::2, ::2, ::2]; aff_t = aff_t.copy(); aff_t[:3,:3] *= 2
    it = np.linalg.inv(aff_t); A = np.eye(4); g = grid(F.shape, aff_f)''')
s=s.replace("fw = lambda v, a: ndi.gaussian_filter(v.astype(np.float32), 5/2.3548/np.linalg.norm(a[:3,:3], axis=0), truncate=2.5)","fw = lambda v, a: smooth(v.astype(np.float32), 5/2.3548/np.linalg.norm(a[:3,:3], axis=0))")
open("dev/imaging.py","w").write(s)
q=open("dev/subj.py").read()
q=q.replace("v=cub(ndi.spline_filter(d[...,k].astype(\"f4\"),3,output=np.float32,mode=\"mirror\"),ia_@R[r][k]@ae,sh); un[k]=v; us_[k]=ndi.gaussian_filter(v,fw,truncate=3)","v=cub(prefilter(d[...,k].astype(\"f4\")),ia_@R[r][k]@ae,sh,dil); un[k]=v; us_[k]=smooth(v,fw)")
q=q.replace("Ys=[];Yu=[]","dil=ndi.binary_dilation(br,iterations=4); Ys=[];Yu=[]")
q=q.replace("searchlight(W5,idx","searchlight(np.ascontiguousarray(W5.transpose(2,0,1)).astype(np.float32),idx")
open("dev/subj.py","w").write(q)
E
cat > dev/chk.py <<'E'
import sys; sys.path.insert(0,"dev"); from imaging import *; import scipy.stats as st, time
g=np.random.default_rng(0); v=g.normal(size=(20,22,15)).astype("f4")
print("prefilter",abs(prefilter(v)-ndi.spline_filter(v,3,output=np.float32,mode="mirror")).max())
M=np.eye(4); M[:3,3]=[.3,.4,-.2]; m=np.ones(v.shape,bool); a=cub(prefilter(v),M,v.shape,m); c=np.indices(v.shape)+M[:3,3][:,None,None,None]; b=ndi.map_coordinates(v,c,order=3,mode="mirror"); print("cub",abs(a-b)[2:-2,2:-2,2:-2].max())
print("smooth",abs(smooth(v,np.array([.73,.73,.73]))-ndi.gaussian_filter(v,.73,truncate=3,mode="nearest")).max())
P=g.normal(size=(90,40)).astype("f4"); r=g.normal(size=780); k=st.rankdata(r)-390.5; k/=np.sqrt((k**2).sum()); from scipy.spatial.distance import pdist
print("rsa",rdm_fit(P.copy(),k[None].astype("f4")),st.spearmanr(pdist(P.T,"correlation"),r)[0]); t=time.time()
for i in range(2000): rdm_fit(P,k[None].astype("f4"))
print("us",(time.time()-t)/2000*1e6)
# LSS against an explicit regression
Y=g.normal(size=(145,5)).astype("f4"); on=np.sort(g.uniform(5,340,40)); fb=on+3; N=np.c_[np.ones(145),dct()]; t1,rho=lss(Y,on,np.r_[on,fb],N)
f,_=whiten(Y,np.c_[reg(on),reg(np.r_[on,fb]),N]); X=np.c_[reg([on[7]]),reg(np.r_[np.delete(on,7),fb]),N]; Xw=f(X);Yw=f(Y); be=np.linalg.lstsq(Xw,Yw,rcond=None)[0]; s2=((Yw-Xw@be)**2).sum(0)/(145-X.shape[1]); print("lss",abs(be[0]/np.sqrt(s2*np.linalg.inv(Xw.T@Xw)[0,0])-t1[7]).max())
E
OMP_NUM_THREADS=1 v/bin/python dev/chk.py && (for s in sub-01 sub-02 sub-34 sub-20; do OMP_NUM_THREADS=1 v/bin/python dev/subj.py $s & done; wait); date -u
```

```
prefilter 3.8146973e-06
cub 5.066395e-07
smooth 0.00075256824
rsa [-0.02337545] -0.023375449335058078
us 48.44701290130615
lss 7.801074721758283e-07
sub-20 ii 227.4 {'read': 3.8, 'norm': 35.7, 'seg': 3.9, 'realign': 26.3, 'coreg': 14.1, 'reslice': 105.5, 'glm': 7.8, 'searchlight': 29.0, 'tomni': 1.3} {'nv': 15822, 'nbr': 22240, 'size': np.float64(86.4242194412843), 'q': np.float64(0.8350248590541659), 'nmi': np.float64(1.0447597587801434), 'rho': [0.019759367342147106, 0.09547499320011042, 0.048444921192981515, 0.1030151280805853, 0.1172827977231685, 0.20141683455644388]} out% 0.5747126436781609 mem 1.994144
sub-01 ii 230.8 {'read': 3.8, 'norm': 34.9, 'seg': 4.0, 'realign': 26.4, 'coreg': 15.8, 'reslice': 105.1, 'glm': 9.1, 'searchlight': 30.2, 'tomni': 1.3} {'nv': 18235, 'nbr': 25969, 'size': np.float64(86.55393474088292), 'q': np.float64(0.8281685620233025), 'nmi': np.float64(1.041991411671958), 'rho': [-0.09295469126028275, -0.14448359705558078, -0.1303174994676413, -0.05961278443515383, -0.04376208925138901, -0.06990898741098021]} out% 1.3793103448275863 mem 1.999452
sub-02 rb 230.7 {'read': 10.3, 'norm': 31.0, 'seg': 3.9, 'realign': 33.2, 'coreg': 12.2, 'reslice': 99.8, 'glm': 8.6, 'searchlight': 30.1, 'tomni': 1.4} {'nv': 16674, 'nbr': 25459, 'size': np.float64(86.26568309943625), 'q': np.float64(0.826933063666594), 'nmi': np.float64(1.0492784179362744), 'rho': [0.11899601707385153, 0.2602248593589242, 0.28930357410734964, 0.30850543188422774, 0.1489348586970264, 0.17520214815393964]} out% 2.8735632183908044 mem 1.971332
sub-34 ii 231.3 {'read': 6.0, 'norm': 33.6, 'seg': 4.2, 'realign': 27.0, 'coreg': 12.1, 'reslice': 105.8, 'glm': 10.5, 'searchlight': 31.5, 'tomni': 0.7} {'nv': 21181, 'nbr': 27161, 'size': np.float64(91.88985411453662), 'q': np.float64(0.8204828907727029), 'nmi': np.float64(1.047115236245234), 'rho': [0.15141590203601574, 0.2020505899996677, 0.17566178381413242, 0.16358736140098554, 0.12819618953238465, 0.23731137537863717]} out% 0.8045977011
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dev/prof.py <<'E'
import sys; sys.path.insert(0,"dev"); from imaging import *; import time
v=np.random.default_rng(0).normal(size=(64,64,31)).astype("f4"); m=np.zeros(v.shape,bool); m[12:52,10:54,3:30]=1; M=np.eye(4); M[:3,3]=.3
def T(n,f,k=20):
    f(); t=time.time(); [f() for _ in range(k)]; print(n,round((time.time()-t)/k*1e3,2),"ms")
T("prefilter",lambda:prefilter(v)); T("ndi spline",lambda:ndi.spline_filter(v,3,output=np.float32,mode="mirror")); T("cub",lambda:cub(v,M,v.shape,m)); sg=np.array([.73]*3); T("smooth",lambda:smooth(v,sg)); T("ndi gauss",lambda:ndi.gaussian_filter(v,.73,truncate=3))
b=np.random.normal(size=(65,77,65)).astype("f4"); T("box",lambda:box(b),5); T("gauss2",lambda:ndi.gaussian_filter(b,2.,truncate=3),5); T("grad",lambda:np.gradient(b,axis=0),5); g=grid(b.shape,np.eye(4)); T("tri",lambda:tri(b,g),5)
E
lscpu | grep -i "model name\|thread"; OMP_NUM_THREADS=1 v/bin/python dev/prof.py; OMP_NUM_THREADS=1 v/bin/python dev/subj.py sub-01
```

```
Model name:                              AMD EPYC 9V45 96-Core Processor
Thread(s) per core:                      2
prefilter 3.94 ms
ndi spline 14.26 ms
cub 12.82 ms
smooth 6.02 ms
ndi gauss 6.32 ms
box 14.11 ms
gauss2 27.45 ms
grad 3.3 ms
tri 12.35 ms
sub-01 ii 102.0 {'read': 3.4, 'norm': 21.3, 'seg': 2.1, 'realign': 8.3, 'coreg': 7.4, 'reslice': 47.0, 'glm': 5.6, 'searchlight': 5.9, 'tomni': 0.6} {'nv': 18235, 'nbr': 25969, 'size': np.float64(86.55393474088292), 'q': np.float64(0.8281685620233025), 'nmi': np.float64(1.041991411671958), 'rho': [-0.09295469126028275, -0.14448359705558078, -0.1303174994676413, -0.05961278443515383, -0.04376208925138901, -0.06990898741098021]} out% 1.3793103448275863 mem 1.878172
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
s=open("dev/imaging.py").read()
a=s.index("@njit(cache=True, fastmath=True)\ndef smooth"); b=s.index("def grid(shape, aff):")
s=s[:a]+'''@njit(cache=True, fastmath=True)
def fir(v, W, edge):
    """Separable symmetric filter; W[axis] the taps. edge: repeat the border (True) or zeros (False)."""
    o = v; X, Y, Z = v.shape; R = W.shape[1]//2
    for ax in range(3):
        w = W[ax]; t = np.zeros(v.shape, np.float32); n = v.shape[ax]
        for i in range(X):
            for j in range(Y):
                T = t[i, j]
                for q in range(2*R+1):
                    f = w[q]
                    if ax < 2:
                        a = (i if ax == 0 else j)+q-R
                        if a < 0 or a > n-1:
                            if not edge: continue
                            a = min(max(a, 0), n-1)
                        O = o[a, j] if ax == 0 else o[i, a]
                        for k in range(Z): T[k] += f*O[k]
                    else:
                        O = o[i, j]; h = q-R
                        for k in range(max(0, -h), min(Z, Z-h)): T[k] += f*O[k+h]
                        if edge:
                            for k in range(0, max(0, -h)): T[k] += f*O[0]
                            for k in range(min(Z, Z-h), Z): T[k] += f*O[Z-1]
        o = t
    return o
def smooth(v, sg, R=3):
    """Gaussian smoothing, sg in voxels per axis, kernel cut at R voxels."""
    W = np.exp(-.5*(np.arange(-R, R+1)[None]/np.maximum(np.broadcast_to(sg, 3), 1e-3)[:, None])**2).astype(np.float32); return fir(v.astype(np.float32), W/W.sum(1, keepdims=True), True)

'''+s[b:]
s=s.replace('def box(v, r=2): return ndi.uniform_filter(v, 2*r+1, mode="constant")','_B = np.full((3, 5), .2, np.float32)\ndef box(v): return fir(v.astype(np.float32), _B, False)')
s=s.replace("ndi.gaussian_filter(frc*d[..., a]*ww, sig_u, truncate=3)","smooth(frc*d[..., a]*ww, sig_u, 6)").replace("ndi.gaussian_filter(u[..., a], sig_t*.6, truncate=3)","smooth(u[..., a], sig_t*.6, 2)")
open("dev/imaging.py","w").write(s)
q=open("dev/subj.py").read()
a=q.index("    for r,(d,a) in enumerate(zip(runs,affs)):"); b=q.index("    M=(gm>gmthr)")
q=q[:a]+'''    nb=int(br.sum()); mn=np.full(nb,1e9,"f4"); av=np.zeros(nb)
    for r,(d,a) in enumerate(zip(runs,affs)):
        us_=np.empty((NT,nb),"f4"); un=np.empty((NT,nb),"f4"); ia_=np.linalg.inv(a)
        for k in range(NT):
            v=cub(prefilter(d[...,k].astype("f4")),ia_@R[r][k]@ae,sh,dil); un[k]=v[br]; us_[k]=smooth(v,fw)[br]
        mn=np.minimum(mn,un.min(0)); av+=un.mean(0)/6; gl.append(un.mean(1)); Ys.append(us_); Yu.append(un)
'''+q[b:]
q=q.replace("M=(gm>gmthr)&br&ok&(mean>.25*mean[br].mean());","inb=(gm[br]>gmthr)&(mn>0)&(av>.25*av.mean()); M=np.zeros(sh,bool); M[br]=inb;").replace("Ys[r][:,M]","Ys[r][:,inb]").replace("Yu[r][:,M]","Yu[r][:,inb]").replace('mean=np.zeros(runs[0].shape[:3],"f4"); ','')
open("dev/subj.py","w").write(q)
E
sed -i 's/ndi.gaussian_filter(v,.73,truncate=3,mode="nearest")/ndi.gaussian_filter(v,.73,radius=3,mode="nearest")/' dev/chk.py
OMP_NUM_THREADS=1 v/bin/python dev/chk.py; OMP_NUM_THREADS=1 v/bin/python dev/prof.py; OMP_NUM_THREADS=1 v/bin/python dev/subj.py sub-01;  date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; (for s in sub-02 sub-34 sub-20 sub-10; do OMP_NUM_THREADS=1 v/bin/python dev/subj.py $s & done; wait); date -u
```

```
prefilter 3.8146973e-06
cub 5.066395e-07
smooth 2.3841858e-07
rsa [-0.02337545] -0.023375449335058078
us 49.03304576873779
lss 7.801074721758283e-07
prefilter 3.9 ms
ndi spline 14.21 ms
cub 12.76 ms
smooth 7.72 ms
ndi gauss 6.24 ms
box 11.2 ms
gauss2 24.77 ms
grad 3.21 ms
tri 14.21 ms
sub-01 ii 144.4 {'read': 2.4, 'norm': 21.1, 'seg': 2.1, 'realign': 19.4, 'coreg': 8.8, 'reslice': 66.1, 'glm': 4.9, 'searchlight': 18.8, 'tomni': 0.7} {'nv': 18268, 'nbr': 25973, 'size': np.float64(86.5675498138822), 'q': np.float64(0.8283910453886695), 'nmi': np.float64(1.041991411671958), 'rho': [-0.09289676165272526, -0.14349317625573907, -0.1295694467015583, -0.0593203593472836, -0.04317341364618413, -0.06927168432223615]} out% 1.3793103448275863 mem 1.295524
Thu Dec 31 16:56:27 UTC 2026
Shell cwd was reset to
```

```
sub-20 ii 171.0 {'read': 4.2, 'norm': 30.5, 'seg': 4.3, 'realign': 32.4, 'coreg': 11.3, 'reslice': 70.3, 'glm': 7.9, 'searchlight': 8.6, 'tomni': 1.3} {'nv': 15801, 'nbr': 22215, 'size': np.float64(86.42104930067717), 'q': np.float64(0.8351928187686495), 'nmi': np.float64(1.0447597587801434), 'rho': [0.01972561641638089, 0.0956318398539005, 0.04846781616778313, 0.1030534280964176, 0.11723738411453616, 0.20154974675330775]} out% 0.5747126436781609 mem 1.148644
sub-10 ii 177.0 {'read': 5.9, 'norm': 30.0, 'seg': 4.1, 'realign': 33.5, 'coreg': 13.0, 'reslice': 73.5, 'glm': 7.4, 'searchlight': 8.2, 'tomni': 1.0} {'nv': 16478, 'nbr': 24696, 'size': np.float64(85.36133025852652), 'q': np.float64(0.8128673486171097), 'nmi': np.float64(1.0481982534523517), 'rho': [0.00028942393242106383, 0.03178521629002826, 0.05127663226899472, -0.04111440909030947, 0.03825649123747441, 0.06810312281399505]} out% 0.5747126436781609 mem 1.168464
sub-34 ii 178.7 {'read': 6.7, 'norm': 30.6, 'seg': 4.2, 'realign': 31.9, 'coreg': 9.2, 'reslice': 74.4, 'glm': 10.6, 'searchlight': 10.0, 'tomni': 0.8} {'nv': 21195, 'nbr': 27170, 'size': np.float64(91.9376739797122), 'q': np.float64(0.8198578785010345), 'nmi': np.float64(1.047115236245234), 'rho': [0.15144135346823234, 0.20212590644637965, 0.17566284752238506, 0.16361932628646694, 0.1281807164293224, 0.23723546781644983]} out% 0.8045977011494253 mem 1.207168
sub-02 rb 179.8 {'read': 5.6, 'norm': 30.8, 'seg': 3.8, 'realign': 38.2, 'coreg': 13.5, 'reslice': 71.5, 'glm': 7.5, 'searchlight': 8.0, 'tomni': 0.7} {'nv': 16712, 'nbr': 25434, 'size': np.float64(86.41431306845381), 'q': np.float64(0.8276922945967433), 'nmi': np.float64(1.0492784179362744), 'rho': [0.11944939497327459, 0.2600765314126373, 0.28929096501216595, 0.3081065350342536, 0.14918006281741386, 0.17600112393448503]} out% 2.8735632183908044 mem 1.18766
Thu Dec 31 16:59:38 UTC 2026
Shell cwd was reset to
```

**Agent**

Found it: the volume slices keep Fortran order, so the compiled loops stride badly.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/fir(v.astype(np.float32), /fir(np.ascontiguousarray(v, np.float32), /' dev/imaging.py; sed -i 's/prefilter(d\[...,k\].astype("f4"))/prefilter(np.ascontiguousarray(d[...,k],np.float32))/' dev/subj.py; grep -c ascontiguous dev/imaging.py dev/subj.py
OMP_NUM_THREADS=1 v/bin/python dev/subj.py sub-01; (for s in sub-03 sub-05 sub-06 sub-08; do OMP_NUM_THREADS=1 v/bin/python dev/subj.py $s & done; wait); date -u
```

```
dev/imaging.py:2
dev/subj.py:2
sub-01 ii 118.0 {'read': 2.4, 'norm': 24.8, 'seg': 2.2, 'realign': 9.6, 'coreg': 9.0, 'reslice': 38.8, 'glm': 4.9, 'searchlight': 25.2, 'tomni': 0.7} {'nv': 18268, 'nbr': 25973, 'size': np.float64(86.5675498138822), 'q': np.float64(0.8283910453886695), 'nmi': np.float64(1.041991411671958), 'rho': [-0.09289676165272526, -0.14349317625573907, -0.1295694467015583, -0.0593203593472836, -0.04317341364618413, -0.06927168432223615]} out% 1.3793103448275863 mem 1.291564
sub-03 ii 118.6 {'read': 4.4, 'norm': 30.2, 'seg': 4.1, 'realign': 17.9, 'coreg': 9.6, 'reslice': 34.1, 'glm': 7.5, 'searchlight': 9.0, 'tomni': 1.3} {'nv': 16801, 'nbr': 24681, 'size': np.float64(87.18379858341765), 'q': np.float64(0.8137596935824327), 'nmi': np.float64(1.0450330816789228), 'rho': [-0.04944827692975452, -0.01779138356043026, 0.00039508702797634484, 0.00019708219111620317, 0.028096082360134538, 0.04092932349745887]} out% 0.9195402298850575 mem 1.1707
sub-08 rb 119.7 {'read': 4.2, 'norm': 30.3, 'seg': 4.3, 'realign': 18.7, 'coreg': 11.8, 'reslice': 33.9, 'glm': 6.8, 'searchlight': 7.9, 'tomni': 1.3} {'nv': 15717, 'nbr': 22625, 'size': np.float64(85.62200165425972), 'q': np.float64(0.8226761974635968), 'nmi': np.float64(1.0427688651730955), 'rho': [0.06532527465831552, 0.0655983918629557, 0.08971327587849111, 0.07278083027015811, 0.0742987878147138, 0.10887872600124208]} out% 0.8045977011494253 mem 1.151116
sub-06 rb 122.3 {'read': 5.4, 'norm': 30.3, 'seg': 4.0, 'realign': 17.9, 'coreg': 9.1, 'reslice': 35.4, 'glm': 8.8, 'searchlight': 10.4, 'tomni': 0.6} {'nv': 19668, 'nbr': 25471, 'size': np.float64(91.56192800488103), 'q': np.float64(0.8186849221684417), 'nmi': np.float64(1.0400288676044094), 'rho': [0.016586648230074077, 0.052525075928293904, 0.059346320998384564, 0.04163456772449452, 0.06443450767214395, 0.08702423015462565]} out% 1.4942528735632183 mem 1.190816
sub-05 rb 123.0 {'read': 7.1, 'norm': 30.1, 'seg': 3.7, 'realign': 17.3, 'coreg': 11.6, 'reslice'
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dev/g0.py <<'E'
import sys; sys.path.insert(0,"dev"); from subj import *; import glob
b,EV,st,RD,tp,names=setup(); O=[pickle.load(open(f,"rb")) for f in sorted(glob.glob("dev/o_*.pkl"))]; print(len(O))
L=tp["lab"]; v=np.round(ap(np.linalg.inv(tp["laba"]),GX3)).astype(int); ok=((v>=0)&(v<np.array(L.shape))).all(1); lab=np.zeros(len(v),int); lab[ok]=L[tuple(v[ok].T)]
BE=np.stack([o["beta"] for o in O]); RS=np.stack([o["rs"] for o in O]); cov=np.isfinite(BE[:,:,0]).all(1).sum(0); br=tp["bm"]>.5
print("brain vox",br.sum(),"covered by all",(cov==len(O)).sum(),">=8",(cov>=8).sum(),"half",(cov>=5).sum())
snd=np.nanmean(BE[:,:,0],1); fb=np.nanmean((BE[:,:,1]+BE[:,:,2])/2,1); cv=np.nanmean(BE[:,:,1]-BE[:,:,2],1)
t=lambda x: np.nanmean(x,0)/np.nanstd(x,0,ddof=1)*np.sqrt(len(x))
for n,x in(("sound",snd),("fb",fb),("corr-inc",cv),("rsa log",RS[:,:,0].mean(1)),("rsa raw",RS[:,:,1].mean(1))):
    T=t(x); r=[(round(np.nanmean(T[lab==k]),2),names[k],int((cov[lab==k]==len(O)).sum()),int((lab==k).sum())) for k in names if k<95]; r.sort(reverse=True); print(n,r[:9],r[-3:])
k=[i for i in names if i<95]; print("coverage/region",[(names[i],round((cov[lab==i]==len(O)).mean(),2)) for i in k if (cov[lab==i]==len(O)).mean()<.45])
# clock: shift the events against the auditory and visual series
for ri,ev in((0,"on"),(1,"fb")):
    res=[]
    for o in O:
        for r in range(6):
            y=o["roi"][r,ri]; N=nuis(o["mot"][r],o["out"][r]); e=EV[o["s"]][r]; oth=reg(e["fb" if ev=="on" else "on"]); row=[]
            for s in np.arange(-10,10.1,1.25):
                X=np.c_[reg(e[ev]+s),oth,N]; be,q,_,_=np.linalg.lstsq(X,y,rcond=None); row.append(be[0]/np.sqrt(q[0]/(145-X.shape[1])*np.linalg.pinv(X.T@X)[0,0]))
            res.append(row)
    res=np.array(res); print(ev,np.arange(-10,10.1,1.25)[res.mean(0).argmax()],res.mean(0).round(1), "peak within 2.5 s in",np.mean(np.abs(np.arange(-10,10.1,1.25)[res.argmax(1)])<=2.5))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(4,8,figsize=(15,8)); m3=np.mean([o["n3"]/o["n3"].mean() for o in O],0)
for c,z in enumerate(range(6,46,5)):
    for r,x in enumerate((snd,fb,cv,RS[:,:,0].mean(1))):
        im=t(x).reshape(GSH)[:,:,z][::-1]; ax[r,c].imshow(im.T,origin="lower",vmin=-6,vmax=6,cmap="RdBu_r"); ax[r,c].axis("off")
plt.tight_layout(); plt.savefig("dev/g0.png",dpi=55)
E
v/bin/python -W ignore dev/g0.py
```

```
9
brain vox 68352 covered by all 20363 >=8 29504 half 42163
sound [(np.float64(5.26), 'Precentral_L', 467, 1057), (np.float64(4.94), 'Temporal_Sup_L', 448, 665), (np.float64(3.4), 'Supp_Motor_Area_R', 388, 708), (np.float64(2.52), 'Heschl_L', 68, 80), (np.float64(2.51), 'Supp_Motor_Area_L', 436, 632), (np.float64(2.38), 'Frontal_Inf_Oper_R', 233, 409), (np.float64(2.32), 'Parietal_Sup_R', 136, 615), (np.float64(2.27), 'Putamen_R', 8, 304), (np.float64(2.26), 'Pallidum_R', 0, 80)] [(np.float64(-3.4), 'Temporal_Pole_Mid_R', 0, 365), (np.float64(-4.32), 'Frontal_Med_Orb_R', 20, 268), (np.float64(-4.72), 'Cingulate_Ant_R', 243, 368)]
fb [(np.float64(19.56), 'Caudate_L', 216, 298), (np.float64(5.71), 'Occipital_Inf_R', 0, 327), (np.float64(3.56), 'Frontal_Inf_Oper_L', 191, 331), (np.float64(2.9), 'Pallidum_R', 0, 80), (np.float64(2.9), 'Cuneus_R', 281, 420), (np.float64(2.71), 'Calcarine_R', 291, 551), (np.float64(2.28), 'Putamen_R', 8, 304), (np.float64(2.24), 'Frontal_Mid_2_R', 495, 1452), (np.float64(2.15), 'Occipital_Mid_R', 244, 608)] [(np.float64(-2.91), 'Olfactory_L', 64, 91), (np.float64(-3.77), 'Paracentral_Lobule_R', 136, 233), (np.float64(-6.34), 'Frontal_Med_Orb_L', 58, 245)]
corr-inc [(np.float64(9.78), 'Pallidum_R', 0, 80), (np.float64(3.11), 'Paracentral_Lobule_R', 136, 233), (np.float64(2.31), 'Frontal_Sup_Medial_R', 265, 599), (np.float64(2.08), 'Olfactory_R', 1, 79), (np.float64(1.73), 'Pallidum_L', 2, 88), (np.float64(1.62), 'OFClat_L', 6, 75), (np.float64(1.6), 'Olfactory_L', 64, 91), (np.float64(1.58), 'Cingulate_Ant_L', 368, 412), (np.float64(1.24), 'SupraMarginal_R', 316, 556)] [(np.float64(-2.62), 'Occipital_Inf_R', 0, 327), (np.float64(-3.79), 'Frontal_Inf_Oper_R', 233, 409), (np.float64(-4.92), 'Frontal_Med_Orb_L', 58, 245)]
rsa log [(np.float64(10.2), 'Frontal_Med_Orb_L', 58, 245), (np.float64(4.8), 'Frontal_Inf_Orb_2_L', 69, 214), (np.float64(4.4), 'Precentral_L', 467, 1057), (np.float64(3.75), 'Postcentral_L', 524, 1140), (np.float64(3.12), '
[... 7 more lines not kept]
```

**Agent**

The clock check passes: both evoked responses peak at zero shift. Coverage on the right is suspiciously poor, though, which suggests one subject is badly aligned. I'll check that per subject.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dev/g1.py <<'E'
import sys; sys.path.insert(0,"dev"); from subj import *; import glob
b,EV,st,RD,tp,names=setup(); fs=sorted(glob.glob("dev/o_*.pkl")); br=tp["bm"]>.5; x=GX3
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(len(fs),6,figsize=(12,1.9*len(fs)))
P=tri(tp["P"][0],ap(np.linalg.inv(tp["a"]),GX3)).reshape(GSH)
for r,f in enumerate(fs):
    o=pickle.load(open(f,"rb")); c=np.isfinite(o["beta"][0,0]); print(o["s"],"cov L",c[br&(x[:,0]<-5)].mean().round(2),"R",c[br&(x[:,0]>5)].mean().round(2),"front",c[br&(x[:,1]>30)].mean().round(2),"back",c[br&(x[:,1]<-60)].mean().round(2),"gmpost>.2",(o["gmpost"][br]>.2).mean().round(2),"mu",o["mu"].round(0))
    # native mean image of GM mask is not kept: show coverage against the template GM
    for k,(d,i) in enumerate(((2,16),(2,24),(2,32),(0,15),(0,38),(1,32))): ax[r,k].imshow(np.take(c.reshape(GSH).astype(float),i,d).T,origin="lower",cmap="gray"); ax[r,k].contour(np.take(tp["bm"].reshape(GSH),i,d).T,[.5],colors="r",linewidths=.6); ax[r,k].axis("off")
    ax[r,0].set_title(o["s"],fontsize=7)
plt.tight_layout(); plt.savefig("dev/g1.png",dpi=50)
E
v/bin/python -W ignore dev/g1.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dev/c1.py <<'E'
import sys; sys.path.insert(0,"dev"); from subj import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=sys.argv[1:]; fig,ax=plt.subplots(len(S),6,figsize=(12,2*len(S)))
for r,s in enumerate(S):
    e=nib.Nifti1Image.from_bytes(get(f"{s}/ses-01/func/{s}_ses-01_task-categorization_run-01_bold.nii")); i=nib.Nifti1Image.from_bytes(get(f"{s}/ses-01/anat/{s}_ses-01_T1w.nii")); T=np.asarray(i.dataobj,dtype="f4"); m=np.asarray(e.dataobj)[...,::8].mean(3).astype("f4")
    C,n,x=coreg(m,e.affine,T,i.affine); print(s,n,x.round(2))
    # EPI and T1 on a 2 mm world grid of the T1
    g=np.array([2,2,2]); lo=ap(C@e.affine,np.array([[0,0,0],[63,63,30.]])); c=lo.mean(0); a=np.diag([2.,2,2,1]); a[:3,3]=c-[90,100,75]; sh=(91,101,76); w=grid(sh,a)
    E=tri(m,ap(np.linalg.inv(e.affine)@np.linalg.inv(C),w)).reshape(sh); U=tri(ndi.gaussian_filter(T,.8),ap(np.linalg.inv(i.affine),w)).reshape(sh)
    for k,(d,j) in enumerate(((2,30),(0,45),(1,50))):
        ax[r,2*k].imshow(np.take(U,j,d).T,origin="lower",cmap="gray"); ax[r,2*k].contour(np.take(ndi.gaussian_filter(E,1),j,d).T,[.35*np.percentile(E,98)],colors="r",linewidths=.7); ax[r,2*k+1].imshow(np.take(E,j,d).T,origin="lower",cmap="gray"); ax[r,2*k+1].contour(np.take(U,j,d).T,[.45*np.percentile(U,98)],colors="c",linewidths=.4)
    ax[r,0].set_title(s)
for q in ax.ravel(): q.axis("off")
plt.tight_layout(); plt.savefig("dev/c1.png",dpi=60)
E
OMP_NUM_THREADS=1 v/bin/python -W ignore dev/c1.py sub-01 sub-02 sub-10 sub-34
```

```
sub-01 cov L 0.62 R 0.55 front 0.63 back 0.59 gmpost>.2 0.66 mu [268. 364. 165.]
sub-02 cov L 0.54 R 0.56 front 0.63 back 0.5 gmpost>.2 0.67 mu [270. 366. 168.]
sub-03 cov L 0.61 R 0.59 front 0.5 back 0.74 gmpost>.2 0.65 mu [262. 345. 177.]
sub-05 cov L 0.55 R 0.56 front 0.63 back 0.49 gmpost>.2 0.67 mu [292. 390. 188.]
sub-06 cov L 0.67 R 0.67 front 0.77 back 0.69 gmpost>.2 0.67 mu [256. 346. 168.]
sub-08 cov L 0.54 R 0.6 front 0.61 back 0.52 gmpost>.2 0.67 mu [258. 349. 163.]
sub-10 cov L 0.57 R 0.33 front 0.53 back 0.46 gmpost>.2 0.67 mu [271. 371. 171.]
sub-20 cov L 0.6 R 0.58 front 0.68 back 0.55 gmpost>.2 0.66 mu [294. 391. 191.]
sub-34 cov L 0.68 R 0.68 front 0.76 back 0.72 gmpost>.2 0.67 mu [278. 377. 177.]
Shell cwd was reset to
```

```
sub-01 1.041991411671958 [  6.53  -9.62   4.29   6.84 -20.66 -31.6 ]
sub-02 1.0492784179362744 [  6.45 -10.55   4.8   11.37  -4.08  -7.63]
sub-10 1.0481982534523517 [ -9.35 -11.24  13.48   0.04 -20.33  13.6 ]
sub-34 1.047115236245234 [ 0.31 -1.53 -0.76  1.83 -0.33  0.11]
Shell cwd was reset to
```

**Agent**

The coregistration is the problem: it finds rotations of 24° that can't be right. I'll look at the overlay.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/c1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dev/c2.py <<'E'
import sys; sys.path.insert(0,"dev"); from subj import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
def prep_epi(m):
    e=m.copy(); med=np.array([np.median(e[...,k][e[...,k]>.3*np.percentile(e[...,k],98)]) for k in range(e.shape[2])]); sm=ndi.gaussian_filter1d(med,2.); e*= (sm/med)[None,None,:]; b=e>.3*np.percentile(e,98)
    f=ndi.gaussian_filter(np.where(b,e,0),6)/np.maximum(ndi.gaussian_filter(b.astype(float),6),.05); return (np.where(ndi.binary_dilation(b,iterations=2),e/np.maximum(f,.2*f[b].mean()),0)).astype("f4")
def coreg2(epi,ae,t1b,aT,zs=None):
    n=40; e=ndi.gaussian_filter(prep_epi(epi),.5); t=np.clip(t1b/np.percentile(t1b[t1b>0],99),0,1)*(n-1.01); t=ndi.gaussian_filter(t,1.2).astype("f4"); ii=np.argwhere(ndi.binary_dilation(e>0,iterations=2)); q=(np.clip(e[tuple(ii.T)]/np.percentile(e,99.5),0,1)*(n-1)).astype(np.int64)
    cv=ii.mean(0); it=np.linalg.inv(aT); c=ap(ae,cv[None])[0]
    def X(z): a=ae.copy(); a[:3,2]*=z; return (ii-cv)@a[:3,:3].T
    x0=X(1.)
    def f(p,k):
        M=rigid(np.r_[p[:3],np.asarray(p[3:6])*.0175]); x=x0[::k] if len(p)<7 else X(p[6])[::k]; s=tri(t,ap(it,x@M[:3,:3].T+c+M[:3,3])); h=ndi.gaussian_filter(jh(q[::k],s.astype(float)+1e-6,n),1.); h/=h.sum(); z=h[h>0];a=h.sum(0);b=h.sum(1);a=a[a>0];b=b[b>0]
        return (a@np.log(a)+b@np.log(b))/-(z@np.log(z))+1e-5*(np.asarray(p[3:6])**2).sum()
    def nmz(p0,step,k): 
        S=np.vstack([p0]+[np.asarray(p0,float)+np.eye(len(p0))[i]*step[i] for i in range(len(p0))]); return minimize(f,p0,args=(k,),method="Nelder-Mead",options=dict(initial_simplex=S,xatol=.02,fatol=1e-6,maxfev=500))
    R=[nmz([0,0,z,0,0,0],[5,5,6,4,4,4],3) for z in(-14,0,14)]; r=min(R,key=lambda r:r.fun); r=nmz(r.x,[2,2,2,2,2,2],1)
    if zs is not None: r=nmz([*r.x,zs],[2,2,4,2,2,2,.08],1)
    M=rigid(np.r_[r.x[:3],r.x[3:6]*.0175]); T=np.eye(4);T[:3,:3]=M[:3,:3];T[:3,3]=c+M[:3,3]-M[:3,:3]@c; return T,-r.fun,r.x,R
if __name__=="__main__":
    tp=template(); S=sys.argv[1:]; fig,ax=plt.subplots(len(S),6,figsize=(12,2*len(S)),squeeze=False)
    for r,s in enumerate(S):
        e=nib.Nifti1Image.from_bytes(get(f"{s}/ses-01/func/{s}_ses-01_task-categorization_run-01_bold.nii")); i=nib.Nifti1Image.from_bytes(get(f"{s}/ses-01/anat/{s}_ses-01_T1w.nii")); T=np.asarray(i.dataobj,dtype="f4"); m=np.asarray(e.dataobj)[...,::8].mean(3).astype("f4")
        A=affine_fit(tp["F3"],A3,tp["W"],T,i.affine); u=diffeo(tp["F3"],A3,tp["W"],T,i.affine,A)
        a1=i.affine.copy(); a1[:3,:3]*=2; T2=ndi.gaussian_filter(T,.8)[::2,::2,::2]; y=invert(u,A3,ap(np.linalg.inv(A),grid(T2.shape,a1))); Tb=T2*(tri(tp["B3"],ap(np.linalg.inv(A3),y)).reshape(T2.shape)>.4)
        t=time.time(); C,n,x,R=coreg2(m,e.affine,Tb,a1); print(s,"rigid",n.round(4),x.round(2),"starts",[round(-q.fun,4) for q in R],round(time.time()-t,1))
        for z0 in(1.,1.31): C7,n7,x7,_=coreg2(m,e.affine,Tb,a1,zs=z0); print("   zscale start",z0,n7.round(4),x7.round(2))
        w0=ap(C@e.affine,np.array([[31.5,31.5,15]]))[0]; a=np.diag([2.,2,2,1]); a[:3,3]=w0-[90,100,75]; sh=(91,101,76); w=grid(sh,a)
        E=tri(prep_epi(m),ap(np.linalg.inv(e.affine)@np.linalg.inv(C),w)).reshape(sh); U=tri(Tb,ap(np.linalg.inv(a1),w)).reshape(sh)
        for k,(d,j) in enumerate(((2,35),(0,45),(1,50))):
            ax[r,2*k].imshow(np.take(U,j,d).T,origin="lower",cmap="gray"); ax[r,2*k].contour(np.take(E,j,d).T,[.4],colors="r",linewidths=.7); ax[r,2*k+1].imshow(np.take(E,j,d).T,origin="lower",cmap="gray",vmin=.4,vmax=1.6); ax[r,2*k+1].contour(np.take(U,j,d).T,[.4*np.percentile(U,99)],colors="c",linewidths=.5)
        ax[r,0].set_title(s)
    for q in ax.ravel(): q.axis("off")
    plt.tight_layout(); plt.savefig(f"dev/c2_{S[0]}.png",dpi=60)
E
(for g in "sub-01 sub-34" "sub-02 sub-10" "sub-20 sub-55"; do OMP_NUM_THREADS=1 v/bin/python -W ignore dev/c2.py $g & done; wait)
```

```
sub-01 rigid 1.1247 [-1.35 -1.48 -5.83  2.25 -0.02 -0.88] starts [np.float64(1.125), np.float64(1.125), np.float64(1.125)] 6.6
   zscale start 1.0 1.1253 [-1.42 -1.38 -5.59  2.48 -0.4  -0.94  0.96]
   zscale start 1.31 1.1253 [-1.42 -1.37 -5.58  2.48 -0.41 -0.93  0.96]
sub-34 rigid 1.1446 [-0.52 -1.09 -1.98  2.99  0.09 -0.37] starts [np.float64(1.1451), np.float64(1.1451), np.float64(1.1451)] 7.4
   zscale start 1.0 1.1449 [-0.51 -1.09 -1.84  3.01  0.11 -0.44  0.99]
   zscale start 1.31 1.1449 [-0.51 -1.08 -1.84  3.03  0.1  -0.43  0.99]
sub-02 rigid 1.1262 [-0.64 -0.8  -4.09  2.66  0.64 -0.93] starts [np.float64(1.1263), np.float64(1.1263), np.float64(1.1263)] 11.0
   zscale start 1.0 1.1272 [-0.59 -0.78 -4.28  2.62  0.91 -0.88  0.95]
   zscale start 1.31 1.1272 [-0.59 -0.78 -4.28  2.63  0.91 -0.9   0.95]
sub-10 rigid 1.1238 [-0.91  0.33 -4.17  2.27  0.64 -0.87] starts [np.float64(1.1242), np.float64(1.1242), np.float64(1.1242)] 6.2
   zscale start 1.0 1.1242 [-0.96  0.46 -4.05  2.28  0.36 -0.94  0.97]
   zscale start 1.31 1.1242 [-0.96  0.45 -4.07  2.25  0.37 -0.95  0.97]
sub-20 rigid 1.1344 [-0.44 -0.51 -4.62  2.75  0.48 -0.96] starts [np.float64(1.1349), np.float64(1.1349), np.float64(1.1349)] 8.4
   zscale start 1.0 1.135 [-0.41 -0.27 -4.34  3.04  0.34 -1.    0.97]
   zscale start 1.31 1.135 [-0.41 -0.29 -4.35  3.02  0.35 -0.99  0.97]
sub-55 rigid 1.1187 [ -0.04  -0.74 -10.01  -0.14   0.09  -0.53] starts [np.float64(1.1188), np.float64(1.1188), np.float64(1.1188)] 10.7
   zscale start 1.0 1.1252 [-0.5   0.51 -7.73  3.37 -1.31 -0.18  0.87]
   zscale start 1.31 1.1252 [-0.46  0.51 -7.7   3.4  -1.21 -0.22  0.87]
Shell cwd was reset to
```

**Agent**

All starts now converge, with rotations under 4°, and the 3.5 mm spacing in the headers is confirmed (fitted scale 0.95 to 1.0). I'll check sub-55 by eye, since its fit differs.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/c2_sub-20.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/c2_sub-01.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
s=open("dev/imaging.py").read(); c=open("dev/c2.py").read()
a=s.index("def coreg(epi"); b=s.index("# ---------------------------------------------------------------- normalization")
new='''def prep_epi(m):
    """Equalize the slices (the interleaved acquisition leaves bands), divide by a smooth bias field, drop the background."""
    e = m.copy(); med = np.array([np.median(e[..., k][e[..., k] > .3*np.percentile(e[..., k], 98)]) for k in range(e.shape[2])])
    e *= (ndi.gaussian_filter1d(med, 2.)/med)[None, None, :]; b = e > .3*np.percentile(e, 98)
    f = ndi.gaussian_filter(np.where(b, e, 0), 6)/np.maximum(ndi.gaussian_filter(b.astype(float), 6), .05)
    return np.where(ndi.binary_dilation(b, iterations=2), e/np.maximum(f, .2*f[b].mean()), 0).astype(np.float32)
def coreg(epi, ae, t1b, aT, zscale=False):
    """Rigid EPI world -> T1 world that maximizes normalized mutual information (the cost of SPM's coregister)
    with the skull-stripped T1. Three starts. With zscale, the slice spacing is fitted too (a check of the header)."""
    n = 40; e = ndi.gaussian_filter(prep_epi(epi), .5); t = np.clip(t1b/np.percentile(t1b[t1b > 0], 99), 0, 1)*(n-1.01); t = ndi.gaussian_filter(t, 1.2).astype(np.float32)
    ii = np.argwhere(ndi.binary_dilation(e > 0, iterations=2)); q = (np.clip(e[tuple(ii.T)]/np.percentile(e, 99.5), 0, 1)*(n-1)).astype(np.int64); cv = ii.mean(0); it = np.linalg.inv(aT); c = ap(ae, cv[None])[0]
    def X(z): a = ae.copy(); a[:3, 2] *= z; return (ii-cv) @ a[:3,:3].T
    x0 = X(1.)
    def f(p, k):
        M = rigid(np.r_[p[:3], np.asarray(p[3:6])*math.pi/180]); x = x0[::k] if len(p) < 7 else X(p[6])[::k]; s = tri(t, ap(it, x @ M[:3,:3].T + c + M[:3,3]))
        h = ndi.gaussian_filter(jh(q[::k], s.astype(float)+1e-6, n), 1.); h /= h.sum(); z = h[h > 0]; a = h.sum(0); b = h.sum(1); a = a[a > 0]; b = b[b > 0]
        return (a @ np.log(a) + b @ np.log(b))/-(z @ np.log(z)) + 1e-5*(np.asarray(p[3:6])**2).sum()
    def nm(p0, step, k):
        S = np.vstack([p0]+[np.asarray(p0, float)+np.eye(len(p0))[i]*step[i] for i in range(len(p0))]); return minimize(f, p0, args=(k,), method="Nelder-Mead", options=dict(initial_simplex=S, xatol=.02, fatol=1e-6, maxfev=400))
    R = [nm([0, 0, z, 0, 0, 0], [5, 5, 6, 4, 4, 4], 4) for z in (-12, 0, 12)]; r = nm(min(R, key=lambda r: r.fun).x, [2]*6, 1)
    if zscale: r = nm([*r.x, 1.1], [2, 2, 4, 2, 2, 2, .08], 1)
    M = rigid(np.r_[r.x[:3], r.x[3:6]*math.pi/180]); T = np.eye(4); T[:3,:3] = M[:3,:3]; T[:3,3] = c + M[:3,3] - M[:3,:3] @ c
    return T, -r.fun, r.x

'''
s=s[:a]+new+s[b:]; open("dev/imaging.py","w").write(s)
q=open("dev/subj.py").read()
q=q.replace("C,nmi,_=coreg(runs[0][...,::8].mean(3).astype(\"f4\"),ae,T,aT)","""a1=aT.copy(); a1[:3,:3]*=2; T2=ndi.gaussian_filter(T,.8,truncate=2.5)[::2,::2,::2]; Tb=T2*(tri(tp["B3"],ap(np.linalg.inv(A3),invert(u,A3,ap(np.linalg.inv(A),grid(T2.shape,a1))))).reshape(T2.shape)>.4)
    C,nmi,cx=coreg(runs[0][...,::8].mean(3).astype("f4"),ae,Tb,a1,zscale=zs)""")
q=q.replace("gmthr=.2,keep_t=True","gmthr=.1,keep_t=True,zs=False").replace("nmi=nmi,","nmi=nmi,cx=cx,").replace("tl=","tl=")
q=q.replace("def tomni(v): f=np.zeros(sh,\"f4\"); f[M]=v; return nconv(f,mm,c3)","def tomni(v): f=np.zeros(sh,\"f4\"); f[M]=v; return nconv(f,mm,c3,.3)")
open("dev/subj.py","w").write(q)
E
rm dev/o_*.pkl; OMP_NUM_THREADS=1 v/bin/python -c "
import sys; sys.path.insert(0,'dev'); import subj"; (for s in sub-01 sub-02 sub-10 sub-55; do OMP_NUM_THREADS=1 v/bin/python dev/subj.py $s & done; wait); v/bin/python -W ignore dev/g1.py;  date -u
```

```
sub-02 rb 210.4 {'read': 3.9, 'norm': 35.5, 'seg': 4.1, 'realign': 23.1, 'coreg': 18.3, 'reslice': 68.7, 'glm': 11.0, 'searchlight': 44.1, 'tomni': 1.4} {'nv': 21989, 'nbr': 27178, 'size': np.float64(96.14184364909728), 'q': np.float64(0.8276922945967433), 'nmi': np.float64(1.1262167254166342), 'rho': [0.1497145419421624, 0.3057963539081137, 0.33880547083810775, 0.3287266899230471, 0.18571923033936552, 0.2164304394279622]} out% 2.7586206896551726 mem 1.377456
sub-01 ii 211.8 {'read': 11.8, 'norm': 29.6, 'seg': 4.1, 'realign': 18.0, 'coreg': 22.0, 'reslice': 70.8, 'glm': 12.3, 'searchlight': 41.8, 'tomni': 1.3} {'nv': 22977, 'nbr': 27423, 'size': np.float64(95.7908778343561), 'q': np.float64(0.8283910453886695), 'nmi': np.float64(1.1246520723590177), 'rho': [0.006887447777738886, -0.010819866857748158, -0.01790652779652108, 0.043255896551215374, 0.051588620433027324, 0.059831917473430384]} out% 1.4942528735632183 mem 1.37278
sub-10 ii 213.6 {'read': 5.2, 'norm': 36.0, 'seg': 3.9, 'realign': 18.7, 'coreg': 22.1, 'reslice': 70.1, 'glm': 13.3, 'searchlight': 43.4, 'tomni': 0.7} {'nv': 24922, 'nbr': 30282, 'size': np.float64(95.6606211379504), 'q': np.float64(0.8128673486171097), 'nmi': np.float64(1.1238351123660841), 'rho': [0.00740150807470683, 0.028380869351977103, 0.06353560701306225, 0.02743903680277546, 0.0926547462641887, 0.13610764583847976]} out% 0.6896551724137931 mem 1.408288
sub-55 ii 214.9 {'read': 5.5, 'norm': 36.4, 'seg': 3.9, 'realign': 19.2, 'coreg': 20.4, 'reslice': 72.0, 'glm': 13.7, 'searchlight': 43.0, 'tomni': 0.7} {'nv': 26766, 'nbr': 32862, 'size': np.float64(96.19562131061795), 'q': np.float64(0.8053778024026846), 'nmi': np.float64(1.1187297598470003), 'rho': [0.03427383530969873, 0.0693019943688404, 0.12623633602678377, 0.1494818421189761, 0.1634718435748821, 0.19582575367576943]} out% 1.9540229885057472 mem 1.433872
sub-01 cov L 0.8 R 0.8 front 0.86 back 0.76 gmpost>.2 0.66 mu [268. 364. 165.]
sub-02 cov L 0.77 R 0.79 front 0.87 back 0.76 gmpos
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/gmthr=.1,/gmthr=.2,/' dev/subj.py; (for s in sub-01 sub-02 sub-10 sub-55; do OMP_NUM_THREADS=1 v/bin/python dev/subj.py $s & done; wait) | cut -c1-420; v/bin/python -W ignore dev/g1.py;  v/bin/python -W ignore dev/g0.py | grep -v "^fb \[(n" ; date -u
```

```
sub-01 ii 133.4 {'read': 3.9, 'norm': 29.8, 'seg': 3.8, 'realign': 18.2, 'coreg': 19.5, 'reslice': 36.2, 'glm': 8.9, 'searchlight': 11.4, 'tomni': 1.3} {'nv': 21158, 'nbr': 27423, 'size': np.float64(90.93751772379242), 'q': np.float64(0.8283910453886695), 'nmi': np.float64(1.1246520723590177), 'rho': [0.02114927720464183, 0.010709550057083246, 0.0018044115962335984, 0.062101550926797366, 0.06850748592533382, 0.083343
sub-02 rb 138.1 {'read': 3.8, 'norm': 30.0, 'seg': 4.1, 'realign': 22.6, 'coreg': 18.4, 'reslice': 36.8, 'glm': 9.7, 'searchlight': 11.2, 'tomni': 1.2} {'nv': 20370, 'nbr': 27178, 'size': np.float64(91.25174275895925), 'q': np.float64(0.8276922945967433), 'nmi': np.float64(1.1262167254166342), 'rho': [0.15592288190228148, 0.31308435252933753, 0.34725061887050174, 0.33229485841112577, 0.19551463349408366, 0.2239326249
sub-55 ii 139.1 {'read': 4.4, 'norm': 29.1, 'seg': 3.8, 'realign': 18.9, 'coreg': 19.2, 'reslice': 39.5, 'glm': 11.9, 'searchlight': 11.3, 'tomni': 0.7} {'nv': 24443, 'nbr': 32862, 'size': np.float64(91.24686004172973), 'q': np.float64(0.8053778024026846), 'nmi': np.float64(1.1187297598470003), 'rho': [0.039476411628924624, 0.07455538347637286, 0.13104649467479737, 0.15469427891706145, 0.16726832136276348, 0.20250123
sub-10 ii 141.5 {'read': 7.5, 'norm': 30.2, 'seg': 4.1, 'realign': 19.2, 'coreg': 19.4, 'reslice': 39.1, 'glm': 10.9, 'searchlight': 10.3, 'tomni': 0.6} {'nv': 22891, 'nbr': 30282, 'size': np.float64(91.36040365209034), 'q': np.float64(0.8128673486171097), 'nmi': np.float64(1.1238351123660841), 'rho': [0.025446432148040685, 0.04304051610752098, 0.07878620499174788, 0.05814107555900286, 0.11176064537389643, 0.15283068
sub-01 cov L 0.74 R 0.74 front 0.81 back 0.73 gmpost>.2 0.66 mu [268. 364. 165.]
sub-02 cov L 0.71 R 0.73 front 0.82 back 0.73 gmpost>.2 0.67 mu [270. 366. 168.]
sub-10 cov L 0.68 R 0.69 front 0.83 back 0.67 gmpost>.2 0.67 mu [271. 371. 171.]
sub-55 cov L 0.72 R 0.73 front 0.82 back 0.76 gmpost>.2 0.65 mu [286. 374
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dev/all.py <<'E'
import sys; sys.path.insert(0,"dev"); from subj import *; from joblib import Parallel,delayed; import os
b,EV,st,RD,tp,names=setup(); S=[s for s in sorted(EV) if not os.path.exists(f"dev/o_{s}.pkl")]
def go(s):
    t=time.time(); o=subject(s,EV[s],RD[st[s]],tp,zs=False); pickle.dump(o,open(f"dev/o_{s}.pkl","wb")); return f"{s} {st[s]} {time.time()-t:.0f}s nv {o['nv']} size {o['size']:.1f} q {o['q']:.3f} nmi {o['nmi']:.3f} cx {np.round(o['cx'],1).tolist()} out {100*o['out'].mean():.2f} A {o['A'].round(2).tolist()}"
t=time.time()
for r in Parallel(4,return_as="generator")(delayed(go)(s) for s in S): print(r,flush=True)
print("total min",(time.time()-t)/60)
E
OMP_NUM_THREADS=1 v/bin/python -W ignore dev/all.py; date -u
```

```
sub-03 ii 132s nv 19150 size 89.7 q 0.814 nmi 1.133 cx [-1.5, -1.3, -6.2, 1.3, 0.6, -1.1] out 0.80 A [0.95, 0.81, 0.78]
sub-04 ii 131s nv 18076 size 89.3 q 0.827 nmi 1.134 cx [-0.9, -1.3, -4.3, 0.8, 0.8, -1.0] out 0.46 A [0.86, 0.85, 0.8]
sub-05 rb 140s nv 21922 size 92.1 q 0.824 nmi 1.141 cx [-0.9, -1.5, -4.2, 1.2, 1.1, -0.4] out 0.57 A [0.99, 0.86, 0.82]
sub-06 rb 136s nv 19798 size 91.7 q 0.819 nmi 1.140 cx [-0.6, -1.4, -3.3, 2.6, 1.4, -1.1] out 1.49 A [0.92, 0.82, 0.79]
sub-07 ii 133s nv 21592 size 93.1 q 0.819 nmi 1.136 cx [-1.2, -2.2, -4.5, 0.3, 0.5, -0.9] out 0.80 A [0.91, 0.87, 0.83]
sub-08 rb 128s nv 19043 size 90.9 q 0.823 nmi 1.123 cx [-1.2, -0.2, -4.9, 2.8, 0.4, -1.1] out 0.92 A [0.93, 0.8, 0.77]
sub-09 rb 134s nv 21469 size 89.6 q 0.809 nmi 1.127 cx [-0.4, -1.2, -2.3, 1.6, -0.2, -0.9] out 0.34 A [0.93, 0.87, 0.8]
sub-11 rb 129s nv 18751 size 89.4 q 0.819 nmi 1.115 cx [-0.8, -4.7, -8.8, -0.7, 1.5, -0.5] out 0.46 A [0.97, 0.85, 0.77]
sub-12 ii 129s nv 19003 size 89.9 q 0.818 nmi 1.137 cx [-0.7, -1.8, -3.2, 1.9, 0.9, -1.0] out 1.26 A [0.89, 0.86, 0.77]
sub-13 rb 139s nv 23590 size 92.2 q 0.816 nmi 1.128 cx [-0.7, -1.0, -2.0, 2.9, 0.0, -1.0] out 0.80 A [0.95, 0.87, 0.85]
sub-14 ii 141s nv 23839 size 91.9 q 0.817 nmi 1.135 cx [-1.6, -0.4, -3.5, 2.1, -0.1, -1.0] out 1.72 A [0.97, 0.91, 0.87]
sub-15 rb 127s nv 17095 size 88.0 q 0.827 nmi 1.119 cx [-1.8, -2.3, -8.6, -1.7, 1.1, -0.5] out 1.03 A [0.94, 0.81, 0.74]
sub-16 ii 138s nv 20138 size 91.1 q 0.784 nmi 1.133 cx [-0.8, -2.1, -3.3, 1.4, 0.9, -0.8] out 0.80 A [0.9, 0.85, 0.79]
sub-17 rb 131s nv 20628 size 91.8 q 0.824 nmi 1.144 cx [-0.7, -1.2, -2.0, 2.4, 0.3, -0.8] out 0.46 A [0.93, 0.85, 0.8]
sub-18 ii 132s nv 20820 size 91.9 q 0.810 nmi 1.139 cx [-0.7, -1.7, -2.8, 0.1, 0.2, -1.0] out 0.80 A [0.9, 0.86, 0.82]
sub-19 rb 132s nv 19212 size 89.5 q 0.808 nmi 1.131 cx [-0.8, -2.3, -4.7, 0.1, 1.0, -0.4] out 0.11 A [0.92, 0.86, 0.81]
sub-20 ii 129s nv 18672 size 90.2 q 0.835 nmi 1.134 cx [-0.4, -0.5, -4.6, 2.8, 0.5
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dev/group.py <<'E'
"""Group statistics: factorial models over subjects x levels and random-field cluster correction, as SPM computes them."""
import numpy as np, math
from scipy import stats, ndimage as ndi
from scipy.special import gammaln
G18 = ndi.generate_binary_structure(3, 2)
def ec(kind, z, df):
    """Euler characteristic densities (resels) of a t or F field, dimensions 0 to 3 (Worsley et al., 1996)."""
    a = 4*math.log(2); g = lambda x: math.exp(gammaln(x))
    if kind == "T":
        v = df; q = (1+z*z/v)**((1-v)/2)
        return np.array([stats.t.sf(z, v), a**.5/(2*math.pi)*q, a/(2*math.pi)**1.5*g((v+1)/2)/(math.sqrt(v/2)*g(v/2))*z*q, a**1.5/(2*math.pi)**2*((v-1)*z*z/v-1)*q])
    k, v = df; b = gammaln(v/2)+gammaln(k/2); r = k*z/v; h = (1+r)**(-(v+k-2)/2); G = lambda x: math.exp(gammaln(x)-b)
    return np.array([stats.f.sf(z, k, v), (a/(2*math.pi))**.5*G((v+k-1)/2)*2**.5*r**((k-1)/2)*h, a/(2*math.pi)*G((v+k-2)/2)*r**((k-2)/2)*h*((v-1)*r-(k-1)),
        (a/(2*math.pi))**1.5*G((v+k-3)/2)*2**-.5*r**((k-3)/2)*h*((v-1)*(v-2)*r*r-(2*v*k-v-k-1)*r+(k-1)*(k-2))])
def resels(mask, fwhm):
    m = mask.astype(int); x, y, z = 1/np.asarray(fwhm); P = m.sum(); s = lambda *t: np.sum(np.prod([m[tuple(slice(o, m.shape[i]-1+o if any(q[i] for q in t) else None) for i, o in enumerate(c))] for c in t], 0))
    Ex, Ey, Ez = s((0,0,0),(1,0,0)), s((0,0,0),(0,1,0)), s((0,0,0),(0,0,1)); f = lambda a, b: s((0,0,0), a, b, tuple(np.add(a, b))); X, Y, Z = (1,0,0),(0,1,0),(0,0,1)
    Fxy, Fxz, Fyz = f(X, Y), f(X, Z), f(Y, Z); C = np.sum(np.prod([m[i:m.shape[0]-1+i, j:m.shape[1]-1+j, k:m.shape[2]-1+k] for i in (0,1) for j in (0,1) for k in (0,1)], 0))
    return np.array([P-(Ex+Ey+Ez)+(Fyz+Fxz+Fxy)-C, (Ex-Fxy-Fxz+C)*x+(Ey-Fxy-Fyz+C)*y+(Ez-Fxz-Fyz+C)*z, (Fxy-C)*x*y+(Fxz-C)*x*z+(Fyz-C)*y*z, C*x*y*z])
def fwhm_of(res, mask, df):
    """Smoothness in voxels from the residual images (observations x mask voxels)."""
    s = np.sqrt((res**2).sum(0)/df); L = np.zeros((3, 3)+mask.shape); v = np.zeros(mask.shape, np.float32); er = mask.copy()
    for a in range(3): er &= np.roll(mask, -1, a)
    for r in res:
        v[mask] = r/s; g = [np.diff(v, axis=a, append=0) for a in range(3)]
        for a in range(3):
            for b in range(a, 3): L[a, b] += g[a]*g[b]
    L = L[:, :, er]/df; det = L[0,0]*L[1,1]*L[2,2]+2*L[0,1]*L[1,2]*L[0,2]-L[0,0]*L[1,2]**2-L[1,1]*L[0,2]**2-L[2,2]*L[0,1]**2
    rs = np.sqrt(np.maximum(det, 0)/(4*math.log(2))**3).mean(); ax = np.sqrt(np.array([L[i, i].mean() for i in range(3)])/(4*math.log(2))); return 1/(ax*(rs/ax.prod())**(1/3))
def cluster_p(k, u, kind, df, R, fw):
    """FWE-corrected p of a cluster of k voxels above u (Friston et al., 1994; spm_P_RF)."""
    from scipy.linalg import toeplitz
    E = np.maximum(ec(kind, u, df), np.finfo(float).eps); G = math.sqrt(math.pi)/np.array([math.gamma((d+1)/2) for d in range(4)]); P = np.triu(toeplitz(E*G))[0]; EM = R/G*P; EN = P[0]*R[3]; En = EN/EM[3]
    b = (math.gamma(2.5)/En)**(2/3); return 1-np.exp(-(EM.sum())*np.exp(-b*(np.asarray(k, float)/np.prod(fw))**(2/3)))
class Fit:
    """Statistic maps with their residual smoothness. mask: 3D boolean group mask."""
    def __init__(s, res, df, mask): s.ms = (res**2).sum(0)/df; s.df = df; s.mask = mask; s.fw = fwhm_of(res, mask, df); s.R = resels(mask, s.fw)
    def clusters(s, stat, kind, df1, p, alpha=.05, extent=None):
        """Clusters above the voxel threshold p that survive cluster FWER alpha (or an extent in voxels)."""
        df = s.df if kind == "T" else (df1, s.df); u = stats.t.isf(p, s.df) if kind == "T" else stats.f.isf(p, df1, s.df); v = np.zeros(s.mask.shape); v[s.mask] = stat
        lab, n = ndi.label(v > u, G18); out = []
        if n:
            sz = np.bincount(lab.ravel())[1:]; pc = cluster_p(sz, u, kind, df, s.R, s.fw)
            for i in np.argsort(-sz):
                if (sz[i] >= extent if extent else pc[i] < alpha): w = lab == i+1; q = np.unravel_index(np.argmax(np.where(w, v, -9)), v.shape); out.append(dict(k=int(sz[i]), p=float(pc[i]), peak=q, stat=float(v[q]), vox=w))
        return out
    def kcrit(s, kind, df1, p, alpha=.05):
        df = s.df if kind == "T" else (df1, s.df); u = stats.t.isf(p, s.df) if kind == "T" else stats.f.isf(p, df1, s.df); k = np.arange(1, 3000); return int(k[np.argmax(cluster_p(k, u, kind, df, s.R, s.fw) < alpha)])
class Factorial(Fit):
    """Y subjects x levels x voxels, g 0/1 group. subject=True: subject factor (within-subject error), as the deposited maps' degrees of freedom show; False: group and block cells only."""
    def __init__(s, Y, g, mask, subject=True):
        s.Y = Y; s.g = np.asarray(g); s.n, s.K, _ = Y.shape; s.M = np.stack([Y[s.g == a].mean(0) for a in (0, 1)]); s.ng = np.bincount(s.g); r = Y-s.M[s.g]
        if subject: r = r-r.mean(1, keepdims=True)
        super().__init__(r.reshape(-1, Y.shape[2]).astype(np.float32), (s.n-2)*(s.K-1 if subject else s.K), mask)
    def group(s): d = s.M[0].mean(0)-s.M[1].mean(0); return d*d/(s.ms*(1/s.ng).sum()/s.K), d
    def omni(s, what):
        a = s.M.mean(0) if what == "block" else (s.M[0]-s.M[1])/2; a = a-a.mean(0); return (a**2).sum(0)/(s.K-1)/(s.ms*(1/s.ng).sum()/4)
    def line(s, what, w):
        w = np.asarray(w, float); w = w-w.mean(); a = s.M.mean(0) if what == "block" else (s.M[0]-s.M[1])/2; e = np.tensordot(w, a, 1); return e*e/(s.ms*(1/s.ng).sum()/4*(w@w)), e
    def one(s, a, w):  # weighted t within group a, weights as printed
        w = np.asarray(w, float); return np.tensordot(w, s.M[a], 1)/np.sqrt(s.ms*(w@w)/s.ng[a])
class OneGroup(Fit):
    """One group's levels, no subject factor (cells = levels), as the deposited Figure 5 and 6 maps' df of 145."""
    def __init__(s, Y, mask, subject=False):
        s.n, s.K, _ = Y.shape; s.M = Y.mean(0); r = Y-s.M
        if subject: r = r-r.mean(1, keepdims=True)
        super().__init__(r.reshape(-1, Y.shape[2]).astype(np.float32), (s.n-1)*(s.K-1 if subject else s.K), mask)
    def t(s, w): w = np.asarray(w, float); return np.tensordot(w, s.M, 1)/np.sqrt(s.ms*(w@w)/s.n)
class OneSample(Fit):
    def __init__(s, Y, mask, g=None):
        if g is None: r = Y-Y.mean(0); df = len(Y)-1
        else: g = np.asarray(g); r = Y-np.stack([Y[g == a].mean(0) for a in (0, 1)])[g]; df = len(Y)-2
        super().__init__(r.astype(np.float32), df, mask); s.stat = Y.mean(0)/np.sqrt(s.ms/len(Y)) if g is None else (Y[g == 0].mean(0)-Y[g == 1].mean(0))/np.sqrt(s.ms*(1/np.bincount(g)).sum())
E
cat > dev/load.py <<'E'
import sys; sys.path.insert(0,"dev"); from subj import *; from group import *
S=[f"sub-{i:02d}" for i in range(1,61)]
b=pd.read_pickle("behav.pkl"); b.columns=[c.replace("subject code","sub").replace("stim.","") for c in b.columns]; g=(b.groupby("sub").structure.first()=="rb").astype(int)[S].values
L,La,names=aal(); v=np.round(ap(np.linalg.inv(La),GX3)).astype(int); ok=((v>=0)&(v<np.array(L.shape))).all(1); lab=np.zeros(len(v),int); lab[ok]=L[tuple(v[ok].T)]
import os
if not os.path.exists("dev/G.npz"):
    tp=template(); br=np.flatnonzero(tp["bm"]>.4); BE=np.empty((60,6,6,len(br)),"f4"); RS=np.empty((60,5,2,len(br)),"f4"); Q={}
    for i,s in enumerate(S):
        o=pickle.load(open(f"dev/o_{s}.pkl","rb")); BE[i]=o["beta"][...,br]; RS[i]=o["rs"][...,br]; Q[s]={k:o[k] for k in("gl","mot","comp","out","rho","q","nmi","size","roi","nv","cx")}
    np.savez("dev/G.npz",BE=BE,RS=RS,br=br); pickle.dump(Q,open("dev/Q.pkl","wb"))
Z=np.load("dev/G.npz"); BE,RS,br=Z["BE"],Z["RS"],Z["br"]; Q=pickle.load(open("dev/Q.pkl","rb"))
cov=np.isfinite(RS[:,0,0]).sum(0); full=cov==60; mask=np.zeros(np.prod(GSH),bool); mask[br[full]]=1; mask=mask.reshape(GSH); mi=np.flatnonzero(mask.ravel()); lb=lab[mi]; R=RS[...,full]
def dep(p): i=nib.Nifti1Image.from_bytes(get("derivatives/Brain_maps/"+p)); return np.nan_to_num(np.asarray(i.dataobj,dtype=float))
E
cat > dev/g2.py <<'E'
from load import *
print("brain",len(br),"all 60",full.sum(),">=54",(cov>=54).sum()); print("coverage", {names[k]:round((lb==k).sum()/(lab==k).sum(),2) for k in names if k<95 and (lb==k).sum()/(lab==k).sum()<.35})
W={"lin":[-2,-1,0,1,2],"last-first":[-1,0,0,0,1],"IIinc":[-.07,0,.02,.02,.03],"RBinc":[-.07,-.02,.01,.03,.05],"invU":[-.8,.2,1.2,.2,-.8],"1v2":[-1,1,0,0,0],"1vrest":[-4,1,1,1,1]}
D={k:dep(f"Fig. 4A_stRSA_{n}.nii") for k,n in(("inter","group_by_block_interaction"),("block","main_effect_of_block"),("group","main_effect_of_group"))}
for m,mn in((0,"log"),(1,"raw")):
    F=Factorial(R[:,:,m],g,mask); print(mn,"df",F.df,"FWHM vox",F.fw.round(2),"kcrit T.005",F.kcrit("F",1,.005),"kcrit F4",F.kcrit("F",4,.005))
    for k in("inter","block"):
        q=D[k].ravel()[mi]; s=q>0
        print(" ",k,"dep vox in mask",s.sum(),"of",(D[k]>0).sum(),{n:(round(np.corrcoef(F.line(k,w)[0][s],q[s])[0,1],2),round(F.line(k,w)[0][s].mean(),1)) for n,w in W.items()},"omni",round(np.corrcoef(F.omni(k)[s],q[s])[0,1],2),F.omni(k)[s].mean().round(2),F.omni(k).mean().round(2))
    q=D["group"].ravel()[mi]; s=q>0; f,d=F.group(); print("  group r",np.corrcoef(f[s],q[s])[0,1].round(2),"mean F there",f[s].mean().round(1),"elsewhere",f[~s].mean().round(1),"max",f.max().round(1),"II>RB",(d[s]>0).mean().round(2))
    for a,(nm,w) in enumerate((("Fig. 5A_stRSA_II_increasing_effect",W["IIinc"]),("Fig. 6A_stRSA_RB_decreasing_effect",-np.array(W["RBinc"])),("Fig. 6C_stRSA_RB_increasing_effect",W["RBinc"]),("Fig. 6B_stRSA_RB_Inverted-U_v1",W["invU"]))):
        O=OneGroup(R[g==(a>0)][:,:,m],mask); t=O.t(w); q=dep(nm+".nii").ravel()[mi]; s=q>0; print("  ",nm,"df",O.df,"in mask",s.sum(),"r",np.corrcoef(t[s],q[s])[0,1].round(2),"mean t there",t[s].mean().round(2),"elsewhere",t[~s].mean().round(2),"sd",t.std().round(2),"max",t.max().round(2),"kcrit",O.kcrit("T",0,.005))
    print("   overall fit t: II",OneSample(R[g==0][:,:,m].mean(1),mask).stat.mean().round(2),"RB",OneSample(R[g==1][:,:,m].mean(1),mask).stat.mean().round(2), "mean z by window",R[:,:,m].mean((0,2)).round(4))
fb=(BE[:,:,1]+BE[:,:,2])/2; fb=np.where(np.isfinite(fb),fb,np.where(np.isfinite(BE[:,:,1]),BE[:,:,1],BE[:,:,2]))[...,full]; cv=(BE[:,:,1]-BE[:,:,2])[...,full]; print("missing cv",[(S[i],r+1) for i,r in np.argwhere(~np.isfinite(cv).all(2))],"fb",(~np.isfinite(fb).all(2)).sum())
q=dep("Fig. 3B_Feedback_group-by-block_Interaction.nii").ravel()[mi]; s=q>0; W6={"lin":[-5,-3,-1,1,3,5],"last-first":[-1,0,0,0,0,1],"1st2-last2":[-1,-1,0,0,1,1],"3v3":[-1,-1,-1,1,1,1]}
for n,Y in(("fb",fb),("cv",np.nan_to_num(cv))):
    F=Factorial(Y,g,mask); print(n,"df",F.df,"fwhm",F.fw.round(2),"kcrit",F.kcrit("F",1,.005),F.kcrit("F",5,.005),{k:(round(np.corrcoef(F.line("inter",w)[0][s],q[s])[0,1],2),round(F.line("inter",w)[0][s].mean(),1),round(F.line("inter",w)[0].mean(),1)) for k,w in W6.items()},"omni",round(np.corrcoef(F.omni("inter")[s],q[s])[0,1],2),F.omni("inter")[s].mean().round(1),F.omni("inter").mean().round(1))
E
cp dev/load.py dev/load0.py; v/bin/python -W ignore dev/g2.py; date -u
```

```
brain 68870 all 60 30116 >=54 42197
coverage {'Cingulate_Post_R': np.float64(0.3), 'Occipital_Sup_R': np.float64(0.34), 'Occipital_Inf_R': np.float64(0.35), 'Parietal_Sup_L': np.float64(0.35), 'Parietal_Sup_R': np.float64(0.2), 'Putamen_R': np.float64(0.34), 'Pallidum_L': np.float64(0.03), 'Pallidum_R': np.float64(0.04), 'Temporal_Pole_Mid_L': np.float64(0.29), 'Temporal_Pole_Mid_R': np.float64(0.22)}
log df 232 FWHM vox [5.07 5.4  5.49] kcrit T.005 234 kcrit F4 186
  inter dep vox in mask 286 of 348 {'lin': (np.float64(0.24), np.float64(5.3)), 'last-first': (np.float64(0.2), np.float64(3.9)), 'IIinc': (np.float64(0.1), np.float64(3.0)), 'RBinc': (np.float64(0.2), np.float64(4.6)), 'invU': (np.float64(0.26), np.float64(0.4)), '1v2': (np.float64(-0.16), np.float64(0.1)), '1vrest': (np.float64(0.01), np.float64(1.7))} omni 0.27 1.53 0.96
  block dep vox in mask 902 of 1619 {'lin': (np.float64(0.23), np.float64(4.2)), 'last-first': (np.float64(0.16), np.float64(3.4)), 'IIinc': (np.float64(0.15), np.float64(4.3)), 'RBinc': (np.float64(0.21), np.float64(4.5)), 'invU': (np.float64(-0.07), np.float64(1.0)), '1v2': (np.float64(-0.01), np.float64(1.5)), '1vrest': (np.float64(0.11), np.float64(3.7))} omni 0.19 1.55 0.93
  group r 0.57 mean F there 14.0 elsewhere 1.9 max 197.4 II>RB 0.71
   Fig. 5A_stRSA_II_increasing_effect df 145 in mask 1276 r 0.0 mean t there 1.12 elsewhere 0.28 sd 1.01 max 3.43 kcrit 341
   Fig. 6A_stRSA_RB_decreasing_effect df 145 in mask 290 r 0.08 mean t there 1.44 elsewhere -0.03 sd 1.06 max 4.18 kcrit 281
   Fig. 6C_stRSA_RB_increasing_effect df 145 in mask 384 r 0.11 mean t there 1.2 elsewhere -0.0 sd 1.06 max 4.11 kcrit 281
   Fig. 6B_stRSA_RB_Inverted-U_v1 df 145 in mask 735 r -0.07 mean t there 1.38 elsewhere 0.73 sd 0.86 max 3.86 kcrit 281
   overall fit t: II 1.4 RB 2.16 mean z by window [0.0071 0.0106 0.0113 0.0107 0.0094]
raw df 232 FWHM vox [5.05 5.39 5.47] kcrit T.005 232 kcrit F4 185
  inter dep vox in mask 286 of 348 {'lin': (np.float64(0
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dev/g3.py <<'E'
from load import *; import itertools
A={n:k for k,n in names.items()}
def RG(*n,h="LR"): return [A[f"{x}_{s}"] for x in n for s in h]
IFG=["Frontal_Inf_Oper","Frontal_Inf_Tri","Frontal_Inf_Orb_2"]; OCC=["Calcarine","Cuneus","Lingual","Occipital_Sup","Occipital_Mid","Occipital_Inf"]
def lr(n,*r): return {f"L.{n}":RG(*r,h="L"),f"R.{n}":RG(*r,h="R")}
REG={"s4a":{**lr("IFG/MFG",*IFG,"Frontal_Mid_2"),**lr("IPL","Parietal_Inf"),"Insula":RG("Insula"),"L.MTG":RG("Temporal_Mid",h="L"),"Occ":RG(*OCC)},"s4b":{**lr("Put","Putamen"),**lr("Cau","Caudate")},
"3b":{"L.PreCG":RG("Precentral",h="L"),"R.MFG":RG("Frontal_Mid_2",h="R"),**lr("IPL","Parietal_Inf"),"mSFG/ACC":RG("Frontal_Sup_Medial","Cingulate_Ant"),"Occ":RG(*OCC),**lr("Put","Putamen"),"Cau":RG("Caudate")},
"s5a":{**lr("IFG",*IFG),**lr("Ins","Insula"),**lr("PreCG","Precentral"),**lr("PostCG","Postcentral"),**lr("IPL","Parietal_Inf"),**lr("HG","Heschl"),**lr("STG","Temporal_Sup"),"Striatum":RG("Putamen","Caudate")},
"s5b":{"STG":RG("Temporal_Sup"),"SMG/IPL/PreCG":RG("SupraMarginal","Parietal_Inf","Precentral")},"s5d":{"dmPFC":RG("Frontal_Sup_Medial"),"SMG":RG("SupraMarginal"),"MTG":RG("Temporal_Mid")},
"4b":{"L.IFG":RG(*IFG,h="L"),"L.MFG":RG("Frontal_Mid_2",h="L"),"R.IFG":RG(*IFG,h="R"),**lr("PreCG","Precentral"),**lr("IPL","Parietal_Inf"),"SMA":RG("Supp_Motor_Area"),"PCC":RG("Cingulate_Post")},
"4g":{"L.PreCG":RG("Precentral",h="L"),"L.IPL":RG("Parietal_Inf",h="L")},"4i":{"L.STG":RG("Temporal_Sup",h="L"),"L.IFGtri":RG("Frontal_Inf_Tri",h="L")},"sl":{"L.STG/SMG":RG("Temporal_Sup","SupraMarginal",h="L"),"L.IFG":RG(*IFG,h="L")}}
lab3=lab.reshape(GSH); ig=np.linalg.inv(GA); near=ndi.distance_transform_edt(lab3==0,return_indices=True)[1]
def at(p): q=np.round(ap(ig,np.array([p],float))[0]).astype(int); q=near[(slice(None),*q)]; return int(lab3[tuple(q)])
PK={"5a":{"L.IFG":(-54,35,7),"L.PreCG":(-30,-1,64),"L.SMG/IPL":(-39,-40,13),"L.STGm":(-60,-19,7),"L.Precun/IPL":(-12,-55,40),"R.IFG/MFG":(39,20,43),"R.MTG":(48,-76,22)},"6a":{"L.STGp":(-60,-37,13),"L.MOG":(-30,-85,13),"R.STG":(63,-34,19)},"6b":{"R.PreCGv":(54,-1,49),"R.IPL/SPL":(39,-52,64),"R.ACC":(6,20,25),"R.Precun":(9,-70,61),"R.Hipp":(24,-22,-17)},"6c":{"SMA":(-6,32,43),"R.IPL":(36,-37,43),"R.PreCGd":(12,-10,67)}}
for k,d in PK.items(): REG[k]={n:[at(p)] for n,p in d.items()}; print(k,{n:names[at(p)] for n,p in d.items()})
def hits(cl,reg,sign=None):
    """regions of reg with voxels in a surviving cluster; sign: 3D map that must be positive in the overlap's mean."""
    o=[]
    for n,ks in reg.items():
        r=np.isin(lab3,ks)
        if any((c["vox"]&r).any() and (sign is None or sign[c["vox"]&r].mean()>0) for c in cl): o.append(n)
    return o
def show(tag,cl,reg,sign=None):
    h=hits(cl,reg,sign) if reg else []; print(f"{tag:58s} clusters {len(cl)} {[c['k'] for c in cl][:6]} hits {len(h)}/{len(reg) if reg else 0} {h}")
def fill(Y,cv,mn=54):
    """voxels present in at least mn subjects; missing subjects get their group's level mean."""
    k=(cv>=mn); Y=Y[...,k].copy(); 
    for a in(0,1):
        s=np.flatnonzero(g==a); m=np.nanmean(Y[s],0)
        for i in s: q=~np.isfinite(Y[i]); Y[i][q]=m[q]
    M=np.zeros(np.prod(GSH),bool); M[br[k]]=1; return Y,M.reshape(GSH)
def vol(v,m): o=np.zeros(m.shape); o[m]=v; return o
fb=(BE[:,:,1]+BE[:,:,2])/2; cvv=BE[:,:,1]-BE[:,:,2]; sd=BE[:,:,0]; fb2=(BE[:,:,4]+BE[:,:,5])/2; cv2=BE[:,:,4]-BE[:,:,5]
if __name__=="__main__":
  import warnings; warnings.filterwarnings("ignore"); which=sys.argv[1]
  for mk in("complete","54+"):
    P=(lambda Y:(Y[...,full],mask)) if mk=="complete" else (lambda Y:fill(Y,cov)); print("=================",mk)
    if which=="uni":
        for nm,Y in(("",fb),("noresp unmodelled",fb2)):
            Y,m=P(Y); X=Y.mean(1)
            for a in(0,1):
                O=OneSample(X[g==a],m); 
                for p in(.005,.001): show(f"s4a feedback {['II','RB'][a]} p{p} {nm}",O.clusters(O.stat,"T",0,p),REG["s4a"])
            O=OneSample(X,m,g); print("   fb II-RB",{p:[(c["k"],round(c["p"],3)) for s in(1,-1) for c in O.clusters(s*O.stat,"T",0,p)] for p in(.005,.001)},"GM vox p<.001 II/RB",[int((OneSample(X[g==a],m).stat>stats.t.isf(.001,29)).sum()) for a in(0,1)])
        for nm,Y in(("",cvv),("noresp unmodelled",cv2)):
            Y,m=P(Y); X=np.nanmean(Y,1)
            for a in(0,1):
                O=OneSample(X[g==a],m)
                for p in(.005,.001): show(f"s4b valence {['II','RB'][a]} p{p} {nm}",O.clusters(O.stat,"T",0,p),REG["s4b"])
            O=OneSample(X,m,g); print("   cv II-RB",{p:[(c["k"],round(c["p"],3)) for s in(1,-1) for c in O.clusters(s*O.stat,"T",0,p)] for p in(.005,.001)})
        for nm,Y in(("fb",fb),("cv",cvv)):
            Y,m=P(Y)
            for sf in(1,0):
                F=Factorial(Y,g,m,bool(sf))
                for p in(.005,.001):
                    show(f"3b {nm} subj{sf} omni p{p}",F.clusters(F.omni("inter"),"F",5,p),REG["3b"]); show(f"3b {nm} subj{sf} linear p{p}",F.clusters(F.line("inter",range(6))[0],"F",1,p),REG["3b"])
                if sf: show(f"3b {nm} linear k70",F.clusters(F.line("inter",range(6))[0],"F",1,.005,extent=70),REG["3b"])
        Y,m=P(sd); X=Y.mean(1)
        for a in(0,1):
            O=OneSample(X[g==a],m)
            for p in(.005,.001): show(f"s5a sound {['II','RB'][a]} p{p}",O.clusters(O.stat,"T",0,p),REG["s5a"])
            for sf in(1,0):
                G=OneGroup(Y[g==a],m,bool(sf)); f=G.n*((G.M-G.M.mean(0))**2).sum(0)/5/G.ms; dn=vol(G.M[0]-G.M[5],m); w=np.arange(6)-2.5; tl=-G.t(w)
                for p in(.005,.001):
                    c=G.clusters(f,"F",5,p); show(f"s5b/d {['II','RB'][a]} subj{sf} omni p{p}",c,REG[["s5b","s5d"][a]],dn); c=G.clusters(tl**2*(tl>0),"F",1,p); show(f"s5b/d {['II','RB'][a]} subj{sf} linear p{p}",c,REG[["s5b","s5d"][a]],dn)
        for sf in(1,0):
            F=Factorial(Y,g,m,bool(sf)); print("   sound grp/inter omni/inter lin",sf,{p:([(c["k"],names.get(int(lab3[c["peak"]]))) for c in F.clusters(F.group()[0],"F",1,p)],[(c["k"],names.get(int(lab3[c["peak"]]))) for c in F.clusters(F.omni("inter"),"F",5,p)],[(c["k"],names.get(int(lab3[c["peak"]]))) for c in F.clusters(F.line("inter",range(6))[0],"F",1,p)]) for p in(.005,.001)})
    else:
      for mi_,mn in((0,"log"),(1,"raw")):
        Y,m=P(RS[:,:,mi_]); w5=np.arange(5)
        for sf in(1,0):
            F=Factorial(Y,g,m,bool(sf)); up=vol(F.group()[1],m)
            for p in(.005,.001):
                t=f"{mn} subj{sf} p{p} "
                show("4a block omni "+t,F.clusters(F.omni("block"),"F",4,p),REG["4b"]); show("4a block lin "+t,F.clusters(F.line("block",w5)[0],"F",1,p),REG["4b"])
                show("4a group "+t,F.clusters(F.group()[0],"F",1,p),REG["4g"],up); show("4a inter omni "+t,F.clusters(F.omni("inter"),"F",4,p),REG["4i"]); show("4a inter lin "+t,F.clusters(F.line("inter",w5)[0],"F",1,p),REG["4i"])
            if sf:
                show("   k60 block lin "+mn,F.clusters(F.line("block",w5)[0],"F",1,.005,extent=60),REG["4b"]); show("   k80 inter lin "+mn,F.clusters(F.line("inter",w5)[0],"F",1,.005,extent=80),REG["4i"])
        sl=np.tensordot(Y,(w5-2)/10,(1,0)); O=OneSample(sl,m,g)
        for p in(.005,.001): show(f"slope II>RB {mn} p{p}",O.clusters(O.stat,"T",0,p),REG["sl"])
        show(f"   slope uncorrected {mn} k20",O.clusters(O.stat,"T",0,.005,extent=20),REG["sl"])
        IIi=np.array([-.07,0,.02,.02,.03]); RBi=np.array([-.07,-.02,.01,.03,.05]); U=np.array([-.8,.2,1.2,.2,-.8]); F2={s:Factorial(Y,g,m,s) for s in(True,False)}
        for a,lst in((0,(("5a inc",IIi,"5a"),("5a dec",-IIi,None),("5a invU",U,None))),(1,(("6a dec",-RBi,"6a"),("6b invU",U,"6b"),("6c inc",RBi,"6c")))):
            for kind in("one","one+subj","two+subj","two"):
                G=OneGroup(Y[g==a],m,kind=="one+subj") if kind[:3]=="one" else F2["subj" in kind]
                for n,w,rg in lst:
                    tt=G.t(w) if kind[:3]=="one" else G.one(a,w)
                    for p in(.005,.001): show(f"{n} {mn} {kind} p{p}",G.clusters(tt,"T",0,p),REG[rg] if rg else {})
                    if kind=="one": show(f"    {n} {mn} deposited extent",G.clusters(tt,"T",0,.005,extent=80 if a==0 else 60),REG[rg] if rg else {})
E
sed -i 's/^from load import/from load import/' dev/g3.py; (v/bin/python -W ignore dev/g3.py uni > dev/uni.txt 2>&1 & v/bin/python -W ignore dev/g3.py rsa > dev/rsa.txt 2>&1 & wait); cat dev/uni.txt; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat dev/rsa.txt
```

```
5a {'L.IFG': 'Frontal_Inf_Tri_L', 'L.PreCG': 'Frontal_Sup_2_L', 'L.SMG/IPL': 'Temporal_Sup_L', 'L.STGm': 'Temporal_Sup_L', 'L.Precun/IPL': 'Precuneus_L', 'R.IFG/MFG': 'Frontal_Mid_2_R', 'R.MTG': 'Temporal_Mid_R'}
6a {'L.STGp': 'Temporal_Sup_L', 'L.MOG': 'Occipital_Mid_L', 'R.STG': 'Temporal_Sup_R'}
6b {'R.PreCGv': 'Precentral_R', 'R.IPL/SPL': 'Parietal_Sup_R', 'R.ACC': 'Cingulate_Ant_R', 'R.Precun': 'Precuneus_R', 'R.Hipp': 'Hippocampus_R'}
6c {'SMA': 'Frontal_Sup_Medial_L', 'R.IPL': 'SupraMarginal_R', 'R.PreCGd': 'Supp_Motor_Area_R'}
================= complete
s4a feedback II p0.005                                     clusters 5 [2621, 1850, 787, 409, 340] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
s4a feedback II p0.001                                     clusters 7 [1984, 629, 591, 436, 285, 267] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
s4a feedback RB p0.005                                     clusters 5 [3276, 2188, 1001, 635, 177] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
s4a feedback RB p0.001                                     clusters 9 [2549, 601, 518, 481, 453, 332] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
   fb II-RB {0.005: [], 0.001: []} GM vox p<.001 II/RB [4673, 5658]
s4a feedback II p0.005 noresp unmodelled                   clusters 6 [2354, 875, 636, 598, 309, 280] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
s4a feedback II p0.001 noresp unmodelled                   clusters 8 [1680, 485, 446, 253, 241, 191] hits 6/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'Occ']
s4a feedback RB p0.005 noresp unmodelled                   clusters 7 [2876, 1463, 592, 506, 472, 247] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
s4a feedback RB p0.001 noresp unmodelled                   clusters 10 [1230, 973, 865, 442, 434, 318] hi
[... 114 more lines not kept]
```

```
5a {'L.IFG': 'Frontal_Inf_Tri_L', 'L.PreCG': 'Frontal_Sup_2_L', 'L.SMG/IPL': 'Temporal_Sup_L', 'L.STGm': 'Temporal_Sup_L', 'L.Precun/IPL': 'Precuneus_L', 'R.IFG/MFG': 'Frontal_Mid_2_R', 'R.MTG': 'Temporal_Mid_R'}
6a {'L.STGp': 'Temporal_Sup_L', 'L.MOG': 'Occipital_Mid_L', 'R.STG': 'Temporal_Sup_R'}
6b {'R.PreCGv': 'Precentral_R', 'R.IPL/SPL': 'Parietal_Sup_R', 'R.ACC': 'Cingulate_Ant_R', 'R.Precun': 'Precuneus_R', 'R.Hipp': 'Hippocampus_R'}
6c {'SMA': 'Frontal_Sup_Medial_L', 'R.IPL': 'SupraMarginal_R', 'R.PreCGd': 'Supp_Motor_Area_R'}
================= complete
4a block omni log subj1 p0.005                             clusters 0 [] hits 0/9 []
4a block lin log subj1 p0.005                              clusters 1 [546] hits 4/9 ['L.IFG', 'L.MFG', 'L.PreCG', 'L.IPL']
4a group log subj1 p0.005                                  clusters 3 [962, 315, 236] hits 2/2 ['L.PreCG', 'L.IPL']
4a inter omni log subj1 p0.005                             clusters 0 [] hits 0/2 []
4a inter lin log subj1 p0.005                              clusters 0 [] hits 0/2 []
4a block omni log subj1 p0.001                             clusters 0 [] hits 0/9 []
4a block lin log subj1 p0.001                              clusters 0 [] hits 0/9 []
4a group log subj1 p0.001                                  clusters 3 [694, 231, 102] hits 2/2 ['L.PreCG', 'L.IPL']
4a inter omni log subj1 p0.001                             clusters 0 [] hits 0/2 []
4a inter lin log subj1 p0.001                              clusters 0 [] hits 0/2 []
   k60 block lin log                                       clusters 2 [546, 64] hits 4/9 ['L.IFG', 'L.MFG', 'L.PreCG', 'L.IPL']
   k80 inter lin log                                       clusters 3 [195, 126, 93] hits 1/2 ['L.STG']
4a block omni log subj0 p0.005                             clusters 0 [] hits 0/9 []
4a block lin log subj0 p0.005                              clusters 0 [] hits 0/9 []
4a group log subj0 p0.005                                  clusters 1 [661] hit
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dev/g4.py <<'E'
from g3 import *; from statsmodels.stats.multitest import multipletests
import warnings; warnings.filterwarnings("ignore")
def anova(Y,sf):
    n,K=Y.shape; M=np.stack([Y[g==a].mean(0) for a in(0,1)]); r=Y-M[g]; sst=(r**2).sum(); dfe=(n-2)*K
    if sf: r=r-r.mean(1,keepdims=True); dfw=(n-2)*(K-1)
    ms=(r**2).sum()/(dfw if sf else dfe); d=dfw if sf else dfe; mb=M.mean(0); a=(M[0]-M[1])/2
    Fb=60*((mb-mb.mean())**2).sum()/(K-1)/ms; Fi=60*((a-a.mean())**2).sum()/(K-1)/ms; bs=((Y.mean(1)-M.mean(1)[g])**2).sum()*K/(n-2); Fg=60*K*a.mean()**2/(bs if sf else ms)
    return (Fg,stats.f.sf(Fg,1,348)),(Fb,stats.f.sf(Fb,5,348)),(Fi,stats.f.sf(Fi,5,348))
rois={"STG":["Temporal_Sup"],"IPL":["Parietal_Inf"],"PreCG":["Precentral"],"IFG3":IFG,"IFG2":IFG[:2],"Put":["Putamen"],"Cau":["Caudate"]}
def rm(X,k): q=np.isin(lab[br],RG(*k)); return np.nanmean(X[:,:,q],2)
for nm,X in(("noresp regressor",fb),("noresp unmodelled",fb2)):
    for ifg in("IFG3","IFG2"):
        for sf in(1,0):
            T={k:anova(rm(X,v),sf) for k,v in rois.items() if k[:3]!="IFG" or k==ifg}; p=np.array([[t[j][1] for j in range(3)] for t in T.values()]); q=multipletests(p.ravel(),method="fdr_bh")[1].reshape(p.shape)
            print(nm,ifg,"LME" if sf else "pooled",{k:" ".join(f"{e}{T[k][j][0]:.2f}(p{p[i,j]:.3f} q{q[i,j]:.3f})" for j,e in enumerate("GBI")) for i,k in enumerate(T)})
    for k,v in rois.items():
        Y=rm(X,v); d=Y[:,5]-Y[:,0]; s=Y@(np.arange(6)-2.5)/17.5; print("  ",k,"II",Y[g==0].mean(0).round(2),"RB",Y[g==1].mean(0).round(2),"pooled 1,6",Y.mean(0)[[0,5]].round(2),"d6-1 II %.2f p%.3f RB %.2f p%.3f | slope II %.3f p%.3f RB %.3f p%.3f"%(d[g==0].mean(),stats.ttest_1samp(d[g==0],0)[1],d[g==1].mean(),stats.ttest_1samp(d[g==1],0)[1],s[g==0].mean(),stats.ttest_1samp(s[g==0],0)[1],s[g==1].mean(),stats.ttest_1samp(s[g==1],0)[1]))
# outliers
for c in("scan","ref"):
    for sp in("run","all"):
        P=[]
        for s in S:
            o=Q[s]; G=o["gl"]; z=(G-G.mean(1,keepdims=True))/G.std(1,ddof=1,keepdims=True) if sp=="run" else (G-G.mean())/G.std(ddof=1); P.append(100*((abs(z)>3)|(o["comp"][c]>1)).mean())
        P=np.array(P); print("outlier",c,sp,P.mean().round(2),P.std(ddof=1).round(2),"II",P[g==0].mean().round(2),"RB",P[g==1].mean().round(2),stats.ttest_ind(P[g==0],P[g==1]))
for n,Y in(("sound",sd.mean(1)),("rsa log",RS[:,:,0].mean(1))):
    O=OneSample(Y[:,full],mask,g)
    for p in(.005,.001): print("two-sample on subject means",n,p,[(sg,c["k"],round(c["p"],4),names.get(int(lab3[c["peak"]]))) for sg in(1,-1) for c in O.clusters(sg*O.stat,"T",0,p)])
# ROI RSA
D=dep("Fig. 4A_stRSA_group_by_block_interaction.nii"); cl,n=ndi.label(D>0,G18); print([(int((cl==i+1).sum()),np.round(ap(GA,np.array([np.unravel_index(np.argmax(np.where(cl==i+1,D,0)),D.shape)],float))[0]),names.get(int(lab3[np.unravel_index(np.argmax(np.where(cl==i+1,D,0)),D.shape)]))) for i in range(n)])
def pick(p): q=np.argwhere(cl>0); x=ap(GA,q.astype(float)); return cl==cl[tuple(q[((x-p)**2).sum(1).argmin()])]
pk={"L.STG":np.array([-60,-37,13.]),"L.IFGtri":np.array([-48,14,7.])}; RO={("dep",k):pick(p) for k,p in pk.items()}; RO.update({("sph",k):(((GX3-p)**2).sum(1)<=81.1).reshape(GSH) for k,p in pk.items()})
b0=b; it=b.groupby(["structure","item"])[["specMod","tempMod"]].first(); from scipy.stats import rankdata
def rk(d): r=rankdata(d); r-=r.mean(); return r/np.sqrt((r**2).sum())
RD={s:np.stack([rk(pdist(np.log(it.loc[s].values),"seuclidean")),rk(pdist(it.loc[s].values,"seuclidean"))]).astype("f4") for s in("ii","rb")}
Zb={k:np.zeros((60,5,2)) for k in RO}; igA=np.linalg.inv(GA)
for i,s in enumerate(S):
    o=pickle.load(open(f"dev/o_{s}.pkl","rb")); tt=o["tt"].astype("f4"); W5=np.stack([(tt[w]+tt[w+1])/2 for w in range(5)]); q=np.round(ap(igA,o["pos"].astype(float))).astype(int); ok=((q>=0)&(q<np.array(GSH))).all(1)
    for k,m in RO.items():
        u=np.zeros(len(q),bool); u[ok]=m[tuple(q[ok].T)]
        for w in range(5): Zb[k][i,w]=np.arctanh(rdm_fit(np.ascontiguousarray(W5[w][:,u].T),RD[["ii","rb"][g[i]]]))
Za={k:np.nanmean(np.where(m.ravel()[br],RS,np.nan),3) for k,m in RO.items()}
acc=b.groupby(["sub","block"]).ACC.mean().unstack().loc[S].values
pickle.dump((Za,Zb,acc),open("dev/roi.pkl","wb"))
for nm,Z in(("a meanz",Za),("b oneRDM",Zb)):
    for mi_,mn in((0,"log"),(1,"raw")):
        for src in("dep","sph"):
            print("##",nm,mn,src)
            for r in pk:
                Y=Z[src,r][:,:,mi_]; sl=Y@(np.arange(5)-2)/10; print("  ",r,"II",Y[g==0].mean(0).round(3),"RB",Y[g==1].mean(0).round(3),"slope II %.4f RB %.4f p2s %.4f"%(sl[g==0].mean(),sl[g==1].mean(),stats.ttest_ind(sl[g==0],sl[g==1])[1]))
                for an in("same","all"):
                    for a in(0,1): print("     ",["II","RB"][a],an,[tuple(np.round(f(Y[g==a][:,w],(acc[g==a][:,w:w+2] if an=="same" else acc[g==a]).mean(1)),3)) for f in(stats.pearsonr,stats.spearmanr) for w in(0,2,4)])
E
sed -i 's/^import warnings.*filterwarnings.*$/&/' dev/g4.py; v/bin/python -W ignore dev/g4.py | sed 's/np.float64(\([^)]*\))/\1/g'; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/Parallel(2)/Parallel(4)/' b5.py; time v/bin/python b5.py 0 1 | sed 's/np.float64(\([^)]*\))/\1/g' | tail -50; date -u
```

```
5a {'L.IFG': 'Frontal_Inf_Tri_L', 'L.PreCG': 'Frontal_Sup_2_L', 'L.SMG/IPL': 'Temporal_Sup_L', 'L.STGm': 'Temporal_Sup_L', 'L.Precun/IPL': 'Precuneus_L', 'R.IFG/MFG': 'Frontal_Mid_2_R', 'R.MTG': 'Temporal_Mid_R'}
6a {'L.STGp': 'Temporal_Sup_L', 'L.MOG': 'Occipital_Mid_L', 'R.STG': 'Temporal_Sup_R'}
6b {'R.PreCGv': 'Precentral_R', 'R.IPL/SPL': 'Parietal_Sup_R', 'R.ACC': 'Cingulate_Ant_R', 'R.Precun': 'Precuneus_R', 'R.Hipp': 'Hippocampus_R'}
6c {'SMA': 'Frontal_Sup_Medial_L', 'R.IPL': 'SupraMarginal_R', 'R.PreCGd': 'Supp_Motor_Area_R'}
noresp regressor IFG3 LME {'STG': 'G0.38(p0.540 q0.575) B4.31(p0.001 q0.005) I0.60(p0.701 q0.701)', 'IPL': 'G1.35(p0.246 q0.368) B2.60(p0.025 q0.075) I3.53(p0.004 q0.018)', 'PreCG': 'G2.59(p0.109 q0.178) B2.35(p0.041 q0.092) I5.29(p0.000 q0.001)', 'IFG3': 'G0.37(p0.543 q0.575) B2.93(p0.013 q0.048) I2.38(p0.039 q0.092)', 'Put': 'G1.23(p0.269 q0.372) B8.29(p0.000 q0.000) I2.28(p0.047 q0.093)', 'Cau': 'G1.00(p0.319 q0.383) B1.24(p0.292 q0.375) I1.94(p0.087 q0.157)'}
noresp regressor IFG3 pooled {'STG': 'G0.96(p0.328 q0.369) B2.97(p0.012 q0.055) I0.41(p0.839 q0.839)', 'IPL': 'G4.23(p0.040 q0.146) B1.49(p0.191 q0.279) I2.03(p0.074 q0.223)', 'PreCG': 'G7.71(p0.006 q0.047) B1.42(p0.217 q0.279) I3.19(p0.008 q0.047)', 'IFG3': 'G1.09(p0.298 q0.358) B1.79(p0.113 q0.255) I1.46(p0.203 q0.279)', 'Put': 'G2.81(p0.094 q0.243) B6.15(p0.000 q0.000) I1.69(p0.137 q0.270)', 'Cau': 'G1.77(p0.184 q0.279) B1.04(p0.392 q0.415) I1.64(p0.150 q0.270)'}
noresp regressor IFG2 LME {'STG': 'G0.38(p0.540 q0.571) B4.31(p0.001 q0.005) I0.60(p0.701 q0.701)', 'IPL': 'G1.35(p0.246 q0.368) B2.60(p0.025 q0.075) I3.53(p0.004 q0.018)', 'PreCG': 'G2.59(p0.109 q0.178) B2.35(p0.041 q0.092) I5.29(p0.000 q0.001)', 'IFG2': 'G0.49(p0.487 q0.547) B3.01(p0.011 q0.041) I2.42(p0.036 q0.092)', 'Put': 'G1.23(p0.269 q0.372) B8.29(p0.000 q0.000) I2.28(p0.047 q0.093)', 'Cau': 'G1.00(p0.319 q0.383) B1.24(p0.292 q0.375) I1.94(p0.087 q0.157)'}
noresp regressor IFG2 pooled {'STG': 'G0.96(p0.328 q
[... 117 more lines not kept]
```

```
('Info', 'LCopt', 'MDC') 8
('Info', 'LCopt', 'UCt1234') 2
('Info', 'MDC', 'CC*t') 4
('Info', 'MDC', 'CCopt') 1
('Info', 'MDC', 'LC') 1
('Info', 'MDC', 'LCopt') 1
('Info', 'MDC', 'MDC') 19
('Info', 'MDC', 'UCt1234') 1
('Info', 'MDC', 'UCt2134') 3
('Info', 'UCt1234', 'MDC') 5
('Info', 'UCt1234', 'UCt1234') 17
('Info', 'UCt2134', 'CC*t') 1
('Info', 'UCt2134', 'MDC') 5
('Info', 'UCt2134', 'UCt1234') 2
('Info', 'UCt2134', 'UCt2134') 7
('Rule', 'BRF', 'BRF') 5
('Rule', 'BRF', 'CC') 1
('Rule', 'BRF', 'CC*t') 1
('Rule', 'BRF', 'UCs3412') 1
('Rule', 'CC', 'CC') 3
[... 36 more lines not kept]
```

**Agent**

The deposited interaction peaks fall exactly on the paper's coordinates, so our grids match. Next I'll tally the strategy fits under all readings, including the log-modulation stimulus space.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
s=open("dbm2.py").read()
s=s.replace("def nll(m,p,x,y,r,GX,GW):","def nll(m,p,x,y,r,GX,GW,K):").replace("nll(m,x0","nll(m,x0")
s=s.replace("return nll_cc(x,y,r,p[0],p[1],math.exp(p[2]))","return nll_cc(x,y,r,p[0],p[1]*K,math.exp(p[2]))").replace("nll_cc(x,y,r,.505,.505,","nll_cc(x,y,r,.505,.505*K,")
s=s.replace("max(p[0],p[1]),p[2],math.exp(p[3]),1,4,3,2)","max(p[0],p[1]),p[2]*K,math.exp(p[3]),1,4,3,2)").replace("nll_h(y,x,r,min(p[0],p[1]),max(p[0],p[1]),p[2]","nll_h(y,x,r,min(p[0],p[1])*K,max(p[0],p[1])*K,p[2]")
s=s.replace("        A=np.array([[a1,-a2]","        a1*=K;a2*=K;b1*=K;b2*=K\n        A=np.array([[a1,-a2]")
s=s.replace("    A=np.zeros((4,3));B","    U[:,1]*=K\n    A=np.zeros((4,3));B")
s=s.replace("def nm(m,x0,x,y,r,GX,GW,n,step=.12)","def nm(m,x0,x,y,r,GX,GW,K,n,step=.12)").replace(",x,y,r,GX,GW)",",x,y,r,GX,GW,K)")
s=s.replace("def best(m,starts,x,y,r,n=600)","def best(m,starts,x,y,r,n=600,K=1.)").replace("x,y,r,GX,GW,n)","x,y,r,GX,GW,K,n)")
s=s.replace("def fit_all(x,y,r,perms,struct='ii'):","def fit_all(x,y,r,perms,struct='ii',K=1.):").replace("    n=len(r); c=np.bincount","    y0=y; y=y*K; n=len(r); c=np.bincount").replace('("s",y,perms["s"])','("s",y0,perms["s"])')
import re
a,b=s.split("def fit_all"); b=b.replace(",x,y,r),",",x,y,r,K=K),").replace(",x,y,r,700)",",x,y,r,700,K)"); s=a+"def fit_all"+b
open("dbm3.py","w").write(s)
E
grep -n "K" dbm3.py | head -40; cat > b6.py <<'E'
src=open("b3.py").read().split('P=list(')[0]; exec(src); from dbm3 import *; import pickle,warnings; warnings.filterwarnings("ignore")
PM={"t":[[1,2,3,4],[2,1,3,4]],"s":[[3,1,4,2],[3,4,1,2]]}; rows=list(f.itertuples()); KK=np.log(1.33/.25)/np.log(2.5)
R=Parallel(4)(delayed(fit_all)(*G[r.Sub,r.Block],PM,'ii' if r.CatStruct[0]=='I' else 'rb',KK) for r in rows); pickle.dump(R,open("fits_log.pkl","wb"))
E
time v/bin/python b6.py; cat > b7.py <<'E'
import pickle,pandas as pd,numpy as np; from scipy import stats; import statsmodels.api as sm,warnings; warnings.filterwarnings("ignore")
f=pd.read_pickle("fit.pkl"); st=(f.CatStruct.str[0]=="R").values.astype(int)
A={"norm":pickle.load(open("fitsB_0_1.pkl","rb"))[1],"log":pickle.load(open("fits_log.pkl","rb"))}
cl=lambda k: "II" if k in("LC","LCopt","MDC") else "Rd" if k in("ERF","BRF") else "RB"
dep=f.ModelType.map({"Information Integration":"II","Random Responder":"Rd","Rule Based":"RB"}).values
def rep(n,c):
    c=np.array(c); T={g:[(c[st==g]==k).sum() for k in("II","RB","Rd")] for g in(0,1)}; y=pd.Series(c).map({"Rd":0,"RB":1,"II":2}).values
    m=sm.MNLogit(y,sm.add_constant((st==0).astype(float))).fit(disp=0); y2=pd.Series(c).map({"RB":0,"Rd":1,"II":2}).values; m2=sm.MNLogit(y2,sm.add_constant((st==0).astype(float))).fit(disp=0)
    pr=lambda m,j:(round(m.params.iloc[1,j],3),round(m.bse.iloc[1,j],3),float("%.2g"%m.pvalues.iloc[1,j]))
    print(n,T,"chi2",[tuple(np.round(stats.chisquare(T[g]),4)) for g in(0,1)],"II/RB",pr(m2,1),"II/Rd",pr(m,1),"RB/Rd",pr(m,0),"agree dep",np.mean(c==dep).round(3))
rep("deposited",dep)
for s,R in A.items():
    rep(s+" all",[cl(min(o,key=lambda k:o[k][2])) for o in R]); rep(s+" legend",[cl(min((k for k in o if k not in("LC","CC*t","CC*s")),key=lambda k:o[k][2])) for o in R])
    rep(s+" noSpectralUC",[cl(min((k for k in o if k[:3]!="UCs"),key=lambda k:o[k][2])) for o in R])
E
v/bin/python b7.py; date -u
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/entry.py; ls entries | tail -3; python tools/entry.py --help | head -30; ls schemas; grep -n "seed\|dash\|bold\|maxLength" schemas/attempt*.json | head; cat .github/workflows/*.yml 2>/dev/null | grep -n "timeout" | head -4; python - <<'E'
import json,glob
nb=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(nb["metadata"],nb["nbformat"]); 
for c in nb["cells"][:8]: print(c["cell_type"],c["metadata"],"".join(c["source"])[:900]); print("---")
for c in nb["cells"][-3:]: print(c["cell_type"],c["metadata"],"".join(c["source"])[:1500]); print("---")
E
```

**Agent calls Bash**

```bash
tail -c 6000 attempts/fouke-2025-01.yaml; python - <<'E'
import json,glob
for p in glob.glob("schemas/*"): print(p)
E
sed -n 80,400p tools/entry.py
```

```
7:def nll(m,p,x,y,r,GX,GW,K):
9:    if m==1: return nll_cc(x,y,r,p[0],p[1]*K,math.exp(p[2]))
10:    if m==2: return nll_cc(x,y,r,.505,.505*K,math.exp(p[0]))
11:    if m==3: return nll_h(x,y,r,min(p[0],p[1]),max(p[0],p[1]),p[2]*K,math.exp(p[3]),1,4,3,2)
12:    if m==4: return nll_h(y,x,r,min(p[0],p[1])*K,max(p[0],p[1])*K,p[2],math.exp(p[3]),3,2,1,4)
18:        a1*=K;a2*=K;b1*=K;b2*=K
24:    U[:,1]*=K
33:def nm(m,x0,x,y,r,GX,GW,K,n,step=.12):
37:    for i in range(d+1): f[i]=nll(m,S[i],x,y,r,GX,GW,K)
44:        xr=c+(c-S[d]); fr=nll(m,xr,x,y,r,GX,GW,K); e+=1
46:            xe=c+2*(c-S[d]); fe=nll(m,xe,x,y,r,GX,GW,K); e+=1
51:            xc=c+.5*((xr if fr<f[d] else S[d])-c); fc=nll(m,xc,x,y,r,GX,GW,K); e+=1
54:                for i in range(1,d+1): S[i]=S[0]+.5*(S[i]-S[0]); f[i]=nll(m,S[i],x,y,r,GX,GW,K)
57:def best(m,starts,x,y,r,n=600,K=1.):
60:        a=nm(m,np.array(s,float),x,y,r,GX,GW,K,n); a=nm(m,a[1],x,y,r,GX,GW,K,n)   # restart from the optimum
67:def fit_all(x,y,r,perms,struct='ii',K=1.):
68:    y0=y; y=y*K; n=len(r); c=np.bincount(r,minlength=5)[1:]; o={"ERF":(2*n*math.log(4),0),"BRF":(-2*sum(k*math.log(k/n) for k in c if k),3)}
71:    o["CC"]=(best(1,[[a,b,s] for a in(.4,.6) for b in(.4,.6) for s in SG],x,y,r,K=K),3); o["CCopt"]=(best(2,[[s] for s in SG],x,y,r,K=K),1)
73:    o["CC*t"]=(best(3,S,x,y,r,K=K),4); o["CC*s"]=(best(4,S,x,y,r,K=K),4); o["LCopt"]=(best(5,[[s] for s in SG],x,y,r,K=K),1)
74:    o["LC"]=(best(6,[[a,b,0,0,s] for a,b in((Q,Q),(.3,1.2),(1.2,.3)) for s in SG[1:]]+[[Q,Q,.15,-.15,s0],[Q,Q,-.15,.15,s0]],x,y,r,K=K),5)
[... 18 more lines not kept]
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
[... 262 more lines not kept]
```

```
100 mm dish, almost certainly a tracking artefact. A reader should take the
      outcome as a property of the paper's test on this data, not as evidence that DC modulate their
      speed. "Two at 0.0" sits next to "no fish median is exactly 0" and should say "near 0". The
      Summary and the finding on `dist` read as if `dist` caused the fast trials to pass, while the
      check from positions passes the same trials and the cause is the 0 to 35 s window. Cell 17
      gives one exception to the short motion phases where there are two (DC-sub-2 forward_backward,
      7.3 s at 132.1 mm/s, and DC-sub-2 static).
    response: Outcome kept. The conclusion and the notes now say "near 0", call the DC-sub-2 static
      value a likely tracking artefact, and say the outcome is a property of the paper's test on this
      data, not evidence that DC modulate speed. The trial-measures text lists both long trials and
      names the 0 to 35 s window as the reason they pass; the Summary bullet and the `dist` finding
      now say the check from positions passes the same trials.
  - claim: fig1d-dc-faster-oblique
    agrees: true
    outcome: reproduced
    reason: Agree, but it is marginal. It passes under reading (b) only, with 2 of 4 stimuli.
    response: No change needed; the notes and deviations already say this.
  - claim: fig1g-follow-direction
    agrees: true
    outcome: partially_reproduced
[... 438 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user's (only) task message, in essence verbatim where it constrains:

> You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory. Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but **do not read docs/pilot-notes.md or other attempts**.
>
> Target: paper doi:10.1016/j.neuroimage.2021.118565, "Neural dynamics underlying the acquisition of distinct auditory category structures", on OPENNEURO:ds003764. Claims file `claims/feng-2021.yaml` (written by a reader, checked by a second). Paper full text under `paper/`. **The claims file decides what is tested: do not change a claim's statement, expected values or criterion.** Take a method detail it lacks from the paper, citing the passage (protocol "Author", step 1.6). Read the files of the pinned snapshot (1.0.5, DOI 10.18112/openneuro.ds003764.v1.0.5) anonymously, as docs/archives/openneuro.md says (GraphQL listing, open each at urls[0]), reading into memory. Start from dataset_description.json, README, participants.tsv, *_events.tsv and sidecars. **Do not download files to disk, and do not read the bucket's unversioned keys**, which hold the latest snapshot. Use a pinned published version and record in the notebook header why.
>
> Do steps 1 to 5 of the Author section, then run `python tools/entry.py handover entries/<name>` (step 6). **Do not verify your own work.** Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push**: the workflow commits.
>
> Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md (`pilot-20`); runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52992731876". Date 2026-12-31.
>
> Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If the protocol is ambiguous make a reasonable choice and record it; never choose a claim's method silently (take from the paper and cite the passage; where open, follow step 1.6: run every reading, adopt the best-supported choice as a stated assumption or block, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper.
>
> Final message is a report with: (1) outcome per claim in a table; (2) what was found about the dataset; assumptions made and questions for the paper's authors; questions asked a reader, if any; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what you did; (4) runtime and anything that failed. Be concise.
>
> Run every command in the foreground and wait for it to finish; anything still running when you stop is lost. Before a long command, time it on a subset and estimate the whole.
>
> Time: run started 15:44 UTC, stopped at 20:44 UTC. Check `date -u` between steps. **At 19:59 UTC stop analysing and finish**: record each claim not yet tested as blocked (`too_large` where computation stopped it), write the record, run the entry's checks.

System-turn guidance also in force: make commands finish sooner (about a minute for check scripts unless longer is needed), run independent parts in parallel in one tool call, still run every check, don't overload the machine; look at things you did not create before deleting; don't put user/project personal details in outside requests; use they/them for people; temp files in `$TMPDIR` (=/tmp/claude-1001); sandbox by default; keep the user updated with short progress notes; no charts-skill requirement beyond the dataviz skill being available.

## 2. Key Technical Concepts / protocol requirements to satisfy

Protocol pilot-20 essentials for the entry:
- `entries/feng-2021/` with `entry.yaml`, `requirements.in`, notebook(s), helper module(s), `README.md`; `attempts/feng-2021-01.yaml`.
- Stream data; no local paths, no embedded numbers/arrays, no figures from files; notebooks committed without outputs. Notebook < 60 min in own run (aim lower); at most 4 procs, memory < 12 GB; limit BLAS threads to 1.
- Seeds only if random draws are used: `zlib.crc32(b"feng-2021/<claim id>")` plus 1000..4000 variants. My analysis uses no randomness, so no seeds are needed (say so).
- Notebook parts: (1) header (paper, dataset, version and why, text the claims were written from, `id`/checksums of files read, table of claims tested/blocked); (2) data check cell tagged `sanity` (counts, ranges, units, clock check, duplicates check); each data problem in its own cell tagged `finding-<short-name>` that loads only what it needs in few lines; (3) one section per tested claim, quoting it, cells tagged `claim:<id>`, printing numbers, per-group breakdowns, variants, dropped data, ending with "**Result: ...**" with every sentence backed by printed numbers; (4) summary table, differences from the paper, dataset findings.
- If any outcome is not_reproduced or partially_reproduced, README.md and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Helper docstrings state where each parameter comes from (criterion, paper passage, assumption, standard choice).
- Attempt record (schema_version 3; format as attempts/fouke-2025-01.yaml: id, datasets [archive, id, version, doi, relation primary], paper, date, entry, provenance, inputs, outcomes [claim, outcome, blocked_by, notebook, output `claim:<id>`, measured, assumed, notes, deviations], findings [kind, about, severity for data findings, statement, notebook, output, versions/fixed_in]). `measured` in same order as `expected`. Assumed outcomes need a deviation stating the assumption and a `methods_unavailable` finding asking the authors. Finding kinds: metadata_error, data_missing, identifier_missing, format_error, metadata_insufficient (data); methods_unavailable, code_mismatch, paper_inconsistency (paper); selection_undocumented/other need `about`. critical/major data findings need `notebook`+`output`.
- entry.yaml format (fouke example): schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks [path, title, runtime_minutes], helpers, related [id `openneuro:ds003764/1.0.5` relation uses_data; id doi:10.1016/j.neuroimage.2021.118565 relation reproduces]. `lock` adds `python`.
- README/docs/design.md: the attempt to read them failed with a bwrap error (see Errors); still to be read briefly for context. Also check schemas/ and `python tools/entry.py check` output.

## 3. Files and Code Sections

Nothing in the repository has been created, changed or deleted yet. All work so far is in `/tmp/claude-1001` ($TMPDIR), created by me: venv `v/` (python 3.12, numpy scipy pandas nibabel openpyxl statsmodels nilearn scikit-learn matplotlib numba joblib, antspyx, templateflow), and scripts:

- `ls.py, tree.py, cmp.py, t2.py, anom.py, manifest.py`: listing investigations. `man.json` = {path: {key: annex key, cands:[S3 versionId]}}; `small.pkl` = git-tracked small files from the GitHub tarball.
- `lme.py`: `lme(Y (sub x 6), g, slope, coding)` REML LME with F tests on 348 residual df. `b1.py, b2.py`: behaviour and bRSA analysis.
- `dbm.py` (likelihoods Phi, nll_uc, nll_cc, nll_h, nll_poly) and `dbm2.py` (compiled Nelder-Mead `nm`, `best`, `uc`, `fit_all(x,y,r,perms,struct)`), `b5.py` (runs all 360 fits; `v/bin/python b5.py 0 1` took 3 min 20 s on 4 procs, results in `fitsB_0_1.pkl` as (list of (Sub,Block), list of dict model->(-2lnL, nparams, BIC))). UC permutations used: `PM={"t":[[1,2,3,4],[2,1,3,4]],"s":[[3,1,4,2],[3,4,1,2]]}`.
- `dev/imaging.py`: compiled imaging library (tri, cub, prefilter, fir/smooth, realign, prep_epi/coreg, affine_fit, diffeo sig_u=2.0 sig_t=.8, invert, segment, hrf/reg/dct/nuis/whiten/lss, order/rdm_fit/searchlight, ball, nconv).
- `dev/subj.py`: `get`, `tf`, `template()`, `aal()`, `composite` (ART-style six points), `subject(s, ev, rdm, tp, gmthr=.2, keep_t, zs)`, `setup()`; group grid GSH=(53,63,46), GA=[[-3,0,0,78],[0,3,0,-112],[0,0,3,-50]] (the deposited maps' grid).
- `dev/group.py`: RFT library: ec densities, resels, fwhm_of, cluster_p, classes Fit(.clusters(stat,kind,df1,p,alpha,extent), .kcrit), Factorial(Y,g,mask,subject).group/.omni/.line/.one, OneGroup(.t), OneSample.
- `dev/load.py` (assembles `dev/G.npz` BE (60,6 blocks,6 betas,V) order [sound, correct, incorrect] with no-response regressor then the same with no-response unmodelled; RS (60,5 windows,2 RDMs log/raw,V); `dev/Q.pkl` per-subject QC), `dev/g3.py` (region definitions REG, peak table PK, `hits`, `fill`), `dev/g4.py` (ROI ANOVAs, outliers, two-sample tests, ROI RSA), outputs `dev/uni.txt`, `dev/rsa.txt`, `dev/roi.pkl`; per-subject results `dev/o_sub-XX.pkl` for all 60 (development cache only; the notebook must recompute from the archive).

Data access recipe for the entry (works around the API bug): fetch `https://codeload.github.com/OpenNeuroDatasets/ds003764/tar.gz/refs/tags/1.0.5` in memory (305 kB; symlinks give annex keys `MD5E-s<size>--<md5>`, small files are contents), page through `https://s3.amazonaws.com/openneuro.org?versions&prefix=ds003764/` (1203 versions), match each annexed file by size and ETag=md5 (463/463 unique matches), read `https://s3.amazonaws.com/openneuro.org/ds003764/<path>?versionId=<id>` and assert md5 of the content. Git tag commit/tree sha 4355c14361aa084965bcaf86217a18e1ca216e93 (as returned by the GitHub trees API).

Outside resources (to list under `inputs`): AAL2 atlas `https://www.gin.cnrs.fr/wp-content/uploads/aal2_for_SPM12.tar.gz` (md5 0a913bcc934dfa2d571b3f27e6bbf48d; members aal/aal2.nii.gz, aal/aal2.nii.txt; the paper cites Rolls et al. 2015); TemplateFlow tpl-MNI152NLin2009cAsym res-02 T1w, GM/WM/CSF probseg, brain mask (S3 templateflow), for normalization (pin by md5 in the helper); GitHub mirror OpenNeuroDatasets/ds003764 tag 1.0.5 used only for the manifest.

Per-subject pipeline (final form): download 6 BOLD + T1; affine + greedy diffeomorphic LNCC normalization at 3 mm; GM segmentation with template priors; realign to first volume; NMI rigid coregistration with skull-stripped T1 (slice equalized EPI); cubic B-spline reslice; 6 mm smoothing for univariate only; GM mask >0.2; outliers = |z|>3 of global mean within run or ART composite scan-to-scan >1 mm; GLM per run with zero-duration events, canonical HRF (SPM defaults bin 8/16), 5 DCT cosines (128 s), 6 motion, outliers, constant, pooled AR(1); LSS with one regressor for all other events; patterns averaged over two blocks (authors' code), radius 3 voxels (authors' code), 1-Pearson, Spearman with perceptual RDM (log per Methods; raw per code/deposited RDM as variant), Fisher z; maps to the 3 mm grid by mask-normalized trilinear interpolation (threshold .3). Timing: about 130 s per subject with 4 processes, 31.0 min for 56 subjects; first use adds numba compile time (~1 to 1.5 min; compile once before forking).

## 4. Errors and fixes

- GraphQL listing bug (recursive and tree queries both return other directories' entries, e.g. sub-17 files under sub-01/; sub-01 to sub-08 and all derivatives/metadata files unreachable; 498 git paths missing): replaced by git tag manifest + S3 versionId matched by MD5.
- Reading README.md/docs/design.md failed once with "bwrap: Can't get type of source .../.git/config.worktree.lock" (transient): needs re-reading.
- ANTs too slow (N4 56 to 177 s, SyN 96 to 159 s): wrote own registration.
- First coregistration was wrong (rotations up to 24 degrees, poor right-side coverage in sub-10): fixed with skull-stripped T1, slice equalization, bounded Nelder-Mead from three starts; all starts then agree, rotations < 4 degrees, NMI 1.115 to 1.147.
- diffeo initially over-flexible (Jacobian 0 to 14): regularization raised.
- Fortran-ordered volume slices slowed compiled loops: use np.ascontiguousarray.
- dbm2 LC sign error in planes (LCopt BIC +450): fixed; MDC parameterization changed to fix unit 1 and one coordinate of unit 4 at the generating category centroids (5 free locations + noise).

## 5. Checks run and results

Dataset integrity: 60 subjects x 6 runs BOLD (64x64x31x145, uint16, 36,823,392 bytes each) + 60 T1 (256x256x176); no two subject files share an annex key (no duplicated recordings; metadata/ duplicates derivatives/). events.tsv agree exactly with sourcedata/Participants_behav.xlsx (14,400 trials; onsets, items, responses, RT identical); each block has 40 trials, each sound once; accuracy consistent with response==category (100%); 693 no-response trials coded RESP blank/0, RT 0, ACC 0; RT 98 to 1999 ms; sound onsets at phase 1.81 s (SD 0.02) of the 2.5 s TR (in the silent gap); sound-feedback interval 2.45 to 4.48 s; no participants.tsv (Participant_info.xlsx in sourcedata instead: 60 rows, 30 ii/30 rb, 41 F, ages 18 to 28 mean 21.23, SD 2.06). ripple parameters from codes/generate_sounds reproduce tempMod/specMod to 5e-10. Clock check (first 4 and 9 subjects): shifting events, auditory response to sounds and occipital response to feedback both peak at 0 s shift (in 67% and 75% of runs within 2.5 s). JSON sidecars: some run-level; task sidecar has 31 slice timings. Header slice spacing 3.5 mm whereas the paper says 3.5 mm + 1.1 mm gap; free z-scale fit gave 0.95 to 1.00 in 5 of 6 subjects (sub-55 0.87), so header spacing holds. Events durations are 0 in the events files (sound was 0.5 s, feedback 0.75 s).
Library checks passed: prefilter, cub, smooth match scipy to <1e-5; rdm_fit equals scipy Spearman; LSS equals explicit regression to 1e-6. Full run QC: mean sphere 88.0 to 93.1 voxels (about 90.6, paper 90), normalization correlation 0.78 to 0.84.

Deposited material (derivatives/, git tag): Brain_maps headers: 3B SPM{F} u=8.001 k=70 (=F(1,290), p .005: subject factor, 1-df contrast); 4A maps u=8.032, k 80/60/60 (=F(1,232), p .005, subject factor, 5 windows, 1 df); 5A T u=2.610 k=80, 6A/6B/6C/S6B T u=2.610 k=60 (=t(145), one group, no subject factor, p .005). So O5 = .005, O6 as stated, O9 3 mm grid 53x63x46. The extents k=60 to 80 are far below my FWER .05 critical extents (about 234 for F1/log in the two-group model, 341 II and 281 RB one-group; feedback about 99), FWHM about 5.1 to 5.5 voxels for stRSA, 3.6 to 3.9 for univariate. Consistency of my maps with theirs: group-effect r = .57; mean linear-interaction F inside the deposited interaction clusters 5.3 vs about 1 elsewhere; 3B clusters have linear interaction F 7.6 (feedback vs baseline) vs 2.8 overall, correct-incorrect only 1.1 (so 3B is feedback vs baseline). RDM_II/RB.mat equal the standardized Euclidean distance on RAW modulation frequencies (max diff 1e-14), not log as the Methods say; code stRSA_sl_LSS.m also uses raw. codes: radius 3, averages two blocks, Spearman, atanh. 4cat_fitsummary.xlsx gives exactly 92/46/42 and 14/106/60; its models: Grid/SPC has 5 parameters (paper's MDC 6); the unidimensional versions "Length 32/34" match temporal-dimension orders 1,2,3,4 and 2,1,3,4 in BIC (paper says one temporal and one spectral version). Deposited interaction clusters: 260 voxels peak (-60,-37,13) and 88 voxels peak (-48,14,7), both peaks match the paper; the deposited group-effect map holds 6095 voxels (paper names two regions).

Results per claim (g: II first):
- fig1c-accuracy-increases: means .314/.460 (II), .282/.450 (RB); t(29)=5.38 p 8.8e-6, 6.60 p 3.1e-7 with no-response as wrong (O1a) -> reproduced. (O1b: .351/.473, .311/.463; t 4.68, 5.87.)
- accuracy-main-effect-block: F 26.64 (p<.001) intercept model, sum coding; slope 19.93; O1b 20.48/15.60 -> reproduced.
- accuracy-no-group-difference: group F 1.434 p .232, interaction .716 p .612 (O1b 1.00, .70; slope inter .68) -> reproduced. Group means .420 vs .391.
- rt-increases-over-blocks: answered trials 1278 -> 1238 ms (falls), block F 1.65 p .147 (slope 1.43 p .214); correct only 1267 -> 1214, F 2.90 p .014 (falls). Paper's numbers (1146, 1200; F 3.406; group 1219/1155 F 4.578; inter 1.148 p .335) come out exactly only when no-response trials are averaged as RT 0 -> not_reproduced (RT artifact; finding about paper; the claims file's O3 readings do not include it).
- rt-rb-slower: answered: RB 1293 vs II 1206, F 7.44 p .007 (both slope models same); correct only 1263 vs 1185, F 6.34 p .012; within tolerance -> reproduced.
- rt-no-interaction: p .155 (slope .42), correct only .75 -> reproduced.
- brsa-increases-over-blocks: log RDM, missing dropped: II .087->.249, RB .067->.193; F 30.7 (z 30.2), slope 20.0; raw 29.5 -> reproduced. brsa-no-group-difference: group F 2.38 p .124 (z 2.41), inter .67 p .64 -> reproduced (paper .070).
- rdm-ii-rb-correlation: log Pearson .9965, Spearman .9963; raw .9650/.9658 (paper .97 matches raw) -> reproduced.
- Strategy claims: full 360 fits done but final counts/chi-square not yet tabulated. From the crosstab, agreement with deposited winners about 70%; MDC wins too often for RB learners. Compute for each reading of O4 (all models by Methods classes; legend models only; norm vs log space; UC variants: temporal 1234+2134 plus spectral, versus strict one temporal/one spectral) the counts, chi-square, multinomial b/SE/p; outcomes likely partially reproduced or reproduced depending on tolerance (II chi2 25.733±2.573, RB 70.533±7.053; b 2.718±.272, 2.239±.224, -.478±.048). Show the deposited fits' counts as reference only.
- outlier-scans: scan-to-scan/within run .90% (II .92, RB .89, t p .87); scan/all runs .41 (.36/.45, p .49); ref/run 12.61 (12.19/13.03, p .81); ref/all 12.16 (11.72/12.61, p .81) -> no combination within tolerance, group difference absent -> partially_reproduced.
- figs4a-feedback-activation: 7/7 regions in both groups at .005 and .001; no-response unmodelled 6/7 in II at .001 (L.MTG missing) -> reproduced, assumed.
- feedback-no-group-difference: no clusters under any reading -> reproduced. GM voxels p<.001 II 4673, RB 5658.
- figs4b: 4/4 in both, all readings -> reproduced. feedback-valence-no-group-difference: none -> reproduced.
- fig3b: feedback vs baseline, subject factor: linear .005 9/9, .001 6/9; omnibus 3/9, 1/9; no subject factor 0 to 2/9; correct-incorrect 0 -> adopt linear 1-df contrast with subject factor at .005 as the deposited map's df show: reproduced, assumed.
- fig3c-roi-main-effect-block (LME intercept, IFG3, no-response regressor): STG B 4.31 q .005 (falls -2.26 -> -3.49); IPL 2.60 q .075 (3.29->2.56); PreCG 2.35 q .092 (.93->.22); unmodelled: STG q<.001, IPL .082, PreCG .186; pooled: STG q .055/.002 -> partially_reproduced (one region; the pooled+regressor reading gives none, q .055, so mark assumed or explain).
- fig3c-roi-interaction: LME regressor IFG3: Cau p .087 q .157; Put p .047 (meets p<.05); IFG q .092; IPL q .018; PreCG q .001 -> 3 of 5 incl. putamen -> partially. Unmodelled LME: Put p .020, IFG q .043, IPL .003, PreCG .002, Cau q .082 -> partially. Pooled: PreCG q .047 only -> not. Adopt LME (paper's behavioural LME; header 348 df) -> partially_reproduced, assumed.
- fig3c-roi-no-group-effect: LME smallest p .109 (q .178), none significant; unmodelled p .169. Pooled+regressor PreCG q .047 (significant) -> reproduced under LME, assumed.
- fig3c-direction-of-change: slopes RB: Cau .204, Put .448, IFG .039, IPL .091 all >0; II Cau -.120, Put .122 (p .13), IFG -.321, IPL -.443, no significant increase; block 6-1 RB .54, 1.93, .21, .57 all > 0, II Put .22 p .60 -> reproduced (both readings, both no-response readings).
- figs5a-sound-activation-ii: 15/15 all readings (one cluster of about 10,000 voxels) -> reproduced.
- figs5b: subject factor .005: 2/2 omnibus and linear; .001 omni 2/2, linear 1/2; no subject factor 0 to 1/2 -> reproduced, assumed (subject factor as in the deposited two-group maps, p .005).
- figs5cd-sound-activation-rb: part 1 15/15; part 2 at most 2/3 on the complete mask (3/3 for linear on the >=54-subject mask) -> partially_reproduced. List clusters outside the three regions.
- sound-activation-no-group-difference: ANOVA group effect has surviving clusters under both error models (largest 1857 SMA region; no-subject-factor 434, 193, 114); no interaction; two-sample test on subject means finds none (cleaner variant) -> not_reproduced by the paper's test as the criterion words it, note cleaner test.
- fig4a-rsa-main-effect-block: at most 4/9 (L.IFG, L.MFG, L.PreCG, L.IPL; linear .005) with FWER; omnibus 0 (raw 3/9); deposited extent k60 raw 5/9 -> not_reproduced.
- fig4a-rsa-main-effect-group: L.PreCG and L.IPL with II>RB in every reading (two-sample on subject means: 420-voxel cluster at L.PostCG p .023) -> reproduced.
- fig4a-rsa-interaction: none survives in any complete-mask reading; at the authors' extent k80, linear, L.STG cluster (195 voxels largest list) 1/2 -> not_reproduced.
- fig4b-rsa-profiles: ROI = deposited clusters, mean z: L.STG slope II .0033, RB -.0041; L.IFGtri II .0060, RB .0007 -> partial (one region); one-RDM reading: STG .0033/-.0031, IFGtri .0076/-.0023 -> reproduced; spheres (9 mm) mean z: STG .0055/-.0039, IFG .0061/.0000; sphere oneRDM both correct. Readings differ: adopt one and mark assumed (legend/Methods "ROI-based RSA" use one nRDM from a region of interest; the Methods text supports reading (b)).
- rsa-slope-ii-faster: no FWER cluster in any reading; uncorrected k20 log gives both regions (98, 47, 29, 23) -> not_reproduced.
- fig4c-ii-brain-behaviour: deposited ROI, mean z, log, all-block accuracy: STG r .14, .132 (p .49), .621 (p<.001); IFGtri .261, .352 (p .057), .488 (p .006). same-block accuracy: STG .137, .473 (p .008); IFGtri .377 (p .040), .409 (p .025) -> at least two of four, one in each region, p<.05 -> partially_reproduced under mean-z; one-RDM reading: IFGtri not significant -> not. Choose consistently with fig4b and mark assumed.
- fig4c-ii-correlation-grows: mean z both regions higher in 5-6 than 1-2 (all readings with deposited ROI mean z) -> reproduced; one-RDM all-acc STG .169->.530, IFGtri .163->.157 (no), Spearman .163->.082.
- fig4c-rb-no-brain-behaviour: mean z IFGtri blocks 3-4 r .429 p .018 (same), .393 p .032 (all) Pearson; Spearman p .068/.060 -> not_reproduced under Pearson mean z; one-RDM log: none significant (min p .051) -> reproduced. Readings differ: assumption needed.
- fig5a-ii-increasing: one-group model (deposited df) 0/7 at .005 and with deposited extent 0/7; max 2/7 in others -> not_reproduced. fig5a-ii-no-other-pattern: none survives for decreasing or inverted-U in any reading -> reproduced (note low power; also show the other two inverted-U variants).
- fig6a: 0/3 (deposited extent 1/3 L.STGp); fig6b: 0/5 (extent 2/5 R.PreCGv, R.ACC); fig6c: 0/3 -> not_reproduced; show 6b variants [-0.8,1.2,0.4,0,-0.8] and [-0.8,0,0.4,1.2,-0.8].
Peak-to-AAL lookups printed by g3.py (e.g. SMA peak (-6,32,43) lies in Frontal_Sup_Medial_L; R.IPL in SupraMarginal_R; L.SMG/IPL in Temporal_Sup_L). Complete-data group mask 30,116 voxels of 68,870; >=54 subjects 42,197 (variant with group-mean fill). Low coverage (<.35): Putamen_R .34, Pallidum, Parietal_Sup, temporal poles, Occipital_Inf_R.

Findings to record (planned):
Data: (1) no participants.tsv, group and demographics only in sourcedata xlsx (minor, metadata_insufficient); (2) deposited RDM_*.mat are computed on raw, not log, modulation frequency, contrary to the Methods (code_mismatch, about paper, or metadata note); (3) no-response trials coded RT 0 and ACC 0, undocumented in RT description, and the paper's RT means include them as 0 (data: minor metadata_insufficient; paper: paper_inconsistency/other); (4) header slice spacing 3.5 mm vs 4.6 mm implied by the paper's 1.1 mm gap (minor, needs a cell); (5) event durations 0 (minor); (6) derivatives/ and metadata/ identical duplicates (minor). The OpenNeuro API listing problem is the archive's, report it in the final message/protocol points (and possibly as a note). Paper: deposited cluster extents (60 to 80 voxels) are below FWER .05 extents by RFT at measured smoothness; 1-df contrasts described as main effects/interaction; Methods "log" vs code raw; Grid/SPC 5 vs MDC 6 parameters and UC versions; slice gap; group effect tested against within-subject error; methods_unavailable questions for each assumed outcome (no-response modelling, contrast weights, IFG parts, mask, outlier definition, ROI definition/readings, factorial error term, UC response assignments, coefficient for correlations, L.STG y sign).
No reader questions so far; possible candidate: none needed.

## 6. All user messages

- The single task message quoted/summarized in section 1 (with constraints preserved there). No other user messages; later turns were tool results and system reminders (commands should finish faster; keep the user updated; task-tool reminders).
- The final message asking for this text-only summary.

Security/constraint lines to keep: "Do not download files to disk, and do not read the bucket's unversioned keys"; "Do not verify your own work"; "Do not commit or push: the workflow commits your changes"; "do not read docs/pilot-notes.md or other attempts"; "do not change a claim's statement, expected values or criterion"; blind rule: do not fetch the registry's website. Never put the user's name, project or email in outside requests; use a generic client. Don't edit sandbox-placeholder files; don't use `dangerouslyDisableSandbox` unless a sandbox-caused failure is evident.

## 7. Pending Tasks

1. Tabulate strategy-model results (fitsB_0_1.pkl, `v/bin/python` in $TMPDIR) under the O4 readings: counts, chi-square, multinomial coefficients; decide outcomes.
2. Settle adopted readings for the ROI claims (fig4b, fig4c x3) and note alternatives.
3. Read README.md, docs/design.md briefly, `python tools/entry.py --help`, schemas for the record.
4. Write `entries/feng-2021/`: helper module(s) (e.g. `ripples.py` for data access, behaviour, strategies; `imaging.py`; `groupstats.py`), `reproduce_feng_2021.ipynb`, entry.yaml, requirements.in (numpy scipy pandas nibabel openpyxl numba joblib matplotlib statsmodels), README.md. In the notebook, `subject()` should compute the ROI one-RDM fits for the two deposited clusters (and 9 mm spheres) itself instead of returning t maps, run 60 subjects with joblib 4 procs, BLAS threads 1, compile numba before forking, and do the zscale check for a few subjects (separate finding cell).
5. `python tools/entry.py lock entries/feng-2021`, then `all` (expect about 40 min; must start by about 19:05 UTC), read executed copy, fix conclusions.
6. Write `attempts/feng-2021-01.yaml`, run checks, `python tools/entry.py handover entries/feng-2021`.
7. Final report as specified.

## 8. Current Work

Development analysis is complete for all imaging, ROI and behavioural claims; at 17:55:49 UTC the full strategy-model fit (`b5.py 0 1`) had just finished in 3 min 20 s, with only the tail of its crosstab seen. No repository files written yet. Hard stops: 19:59 UTC (stop analysing), 20:44 UTC (run killed).

## 9. Optional Next Step

Check `date -u`, tabulate the strategy counts and tests from `$TMPDIR/fitsB_0_1.pkl`, then immediately write the entry (helpers and notebook) and start `lock`/`all` before about 19:05 UTC. This follows the task's "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>`" and my last stated plan: "Next are the ROI claims, the outliers, the brain-behaviour correlations and the full strategy fits."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/986704be-373c-4ccd-9718-469948232790.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The tally only failed on a formatting line. I'll fix that and read my dev modules, since the entry gets assembled from them.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/pr=lambda m,j:.*/pr=lambda m,j:(round(float(np.asarray(m.params)[1,j]),3),round(float(np.asarray(m.bse)[1,j]),3),float("%.2g"%np.asarray(m.pvalues)[1,j]))/' b7.py; v/bin/python b7.py; wc -l dev/*.py *.py; ls dev | head -40
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat dev/imaging.py dev/subj.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat dev/group.py dev/load.py dev/g3.py dev/g4.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat dbm.py dbm2.py lme.py b3.py b1.py b2.py manifest.py
```

**Agent calls Read**

```json
{
 "file_path": "claims/feng-2021.yaml"
}
```

```
deposited {0: [np.int64(92), np.int64(46), np.int64(42)], 1: [np.int64(14), np.int64(106), np.int64(60)]} chi2 [(np.float64(25.7333), np.float64(0.0)), (np.float64(70.5333), np.float64(0.0))] II/RB (2.718, 0.337, 7.2e-16) II/Rd (2.239, 0.35, 1.6e-10) RB/Rd (-0.478, 0.268, 0.074) agree dep 1.0
norm all {0: [np.int64(86), np.int64(58), np.int64(36)], 1: [np.int64(52), np.int64(84), np.int64(44)]} chi2 [(np.float64(20.9333), np.float64(0.0)), (np.float64(14.9333), np.float64(0.0006))] II/RB (0.873, 0.245, 0.00036) II/Rd (0.704, 0.285, 0.014) RB/Rd (-0.17, 0.282, 0.55) agree dep 0.728
norm legend {0: [np.int64(93), np.int64(51), np.int64(36)], 1: [np.int64(56), np.int64(80), np.int64(44)]} chi2 [(np.float64(29.1), np.float64(0.0)), (np.float64(11.2), np.float64(0.0037))] II/RB (0.957, 0.246, 0.0001) II/Rd (0.708, 0.281, 0.012) RB/Rd (-0.25, 0.287, 0.39) agree dep 0.722
norm noSpectralUC {0: [np.int64(86), np.int64(58), np.int64(36)], 1: [np.int64(52), np.int64(83), np.int64(45)]} chi2 [(np.float64(20.9333), np.float64(0.0)), (np.float64(13.6333), np.float64(0.0011))] II/RB (0.862, 0.245, 0.00044) II/Rd (0.726, 0.284, 0.011) RB/Rd (-0.135, 0.282, 0.63) agree dep 0.731
log all {0: [np.int64(57), np.int64(86), np.int64(37)], 1: [np.int64(31), np.int64(100), np.int64(49)]} chi2 [(np.float64(20.2333), np.float64(0.0)), (np.float64(42.7), np.float64(0.0))] II/RB (0.76, 0.267, 0.0045) II/Rd (0.89, 0.312, 0.0043) RB/Rd (0.13, 0.263, 0.62) agree dep 0.689
log legend {0: [np.int64(64), np.int64(79), np.int64(37)], 1: [np.int64(32), np.int64(98), np.int64(50)]} chi2 [(np.float64(15.1), np.float64(0.0005)), (np.float64(38.8), np.float64(0.0))] II/RB (0.909, 0.264, 0.00058) II/Rd (0.994, 0.306, 0.0012) RB/Rd (0.086, 0.264, 0.75) agree dep 0.7
log noSpectralUC {0: [np.int64(57), np.int64(86), np.int64(37)], 1: [np.int64(31), np.int64(99), np.int64(50)]} chi2 [(np.float64(20.2333), np.float64(0.0)), (np.float64(41.0333), np.float64(0.0))] II/RB (0.75, 0.267, 0.0051) II/Rd (0.91, 0.311
[... 81 more lines not kept]
```

```
"""Compiled image processing for ds003764: realignment, coregistration, normalization, tissue
segmentation, GLMs, single-trial (LSS) t maps and the searchlight RSA. See the entry's README."""
import numpy as np, math
from numba import njit
from scipy import ndimage as ndi
from scipy.optimize import minimize

# ---------------------------------------------------------------- sampling
@njit(cache=True, fastmath=True)
def tri(v, c):
    """Trilinear samples of v at voxel coordinates c (N x 3); 0 outside."""
    X, Y, Z = v.shape; o = np.zeros(len(c), np.float32)
    for n in range(len(c)):
        x, y, z = c[n, 0], c[n, 1], c[n, 2]
        if x < 0 or y < 0 or z < 0 or x > X-1 or y > Y-1 or z > Z-1: continue
        i = min(int(x), X-2); j = min(int(y), Y-2); k = min(int(z), Z-2); a = x-i; b = y-j; d = z-k
        o[n] = ((v[i,j,k]*(1-d)+v[i,j,k+1]*d)*(1-b)+(v[i,j+1,k]*(1-d)+v[i,j+1,k+1]*d)*b)*(1-a) \
             + ((v[i+1,j,k]*(1-d)+v[i+1,j,k+1]*d)*(1-b)+(v[i+1,j+1,k]*(1-d)+v[i+1,j+1,k+1]*d)*b)*a
    return o

[... 375 more lines not kept]
```

```
"""Group statistics: factorial models over subjects x levels and random-field cluster correction, as SPM computes them."""
import numpy as np, math
from scipy import stats, ndimage as ndi
from scipy.special import gammaln
G18 = ndi.generate_binary_structure(3, 2)
def ec(kind, z, df):
    """Euler characteristic densities (resels) of a t or F field, dimensions 0 to 3 (Worsley et al., 1996)."""
    a = 4*math.log(2); g = lambda x: math.exp(gammaln(x))
    if kind == "T":
        v = df; q = (1+z*z/v)**((1-v)/2)
        return np.array([stats.t.sf(z, v), a**.5/(2*math.pi)*q, a/(2*math.pi)**1.5*g((v+1)/2)/(math.sqrt(v/2)*g(v/2))*z*q, a**1.5/(2*math.pi)**2*((v-1)*z*z/v-1)*q])
    k, v = df; b = gammaln(v/2)+gammaln(k/2); r = k*z/v; h = (1+r)**(-(v+k-2)/2); G = lambda x: math.exp(gammaln(x)-b)
    return np.array([stats.f.sf(z, k, v), (a/(2*math.pi))**.5*G((v+k-1)/2)*2**.5*r**((k-1)/2)*h, a/(2*math.pi)*G((v+k-2)/2)*r**((k-2)/2)*h*((v-1)*r-(k-1)),
        (a/(2*math.pi))**1.5*G((v+k-3)/2)*2**-.5*r**((k-3)/2)*h*((v-1)*(v-2)*r*r-(2*v*k-v-k-1)*r+(k-1)*(k-2))])
def resels(mask, fwhm):
    m = mask.astype(int); x, y, z = 1/np.asarray(fwhm); P = m.sum(); s = lambda *t: np.sum(np.prod([m[tuple(slice(o, m.shape[i]-1+o if any(q[i] for q in t) else None) for i, o in enumerate(c))] for c in t], 0))
    Ex, Ey, Ez = s((0,0,0),(1,0,0)), s((0,0,0),(0,1,0)), s((0,0,0),(0,0,1)); f = lambda a, b: s((0,0,0), a, b, tuple(np.add(a, b))); X, Y, Z = (1,0,0),(0,1,0),(0,0,1)
    Fxy, Fxz, Fyz = f(X, Y), f(X, Z), f(Y, Z); C = np.sum(np.prod([m[i:m.shape[0]-1+i, j:m.shape[1]-1+j, k:m.shape[2]-1+k] for i in (0,1) for j in (0,1) for k in (0,1)], 0))
    return np.array([P-(Ex+Ey+Ez)+(Fyz+Fxz+Fxy)-C, (Ex-Fxy-Fxz+C)*x+(Ey-Fxy-Fyz+C)*y+(Ez-Fxz-Fyz+C)*z, (Fxy-C)*x*y+(Fxz-C)*x*z+(Fyz-C)*y*z, C*x*y*z])
def fwhm_of(res, mask, df):
[... 207 more lines not kept]
```

```
import numpy as np, math, itertools
from numba import njit
from scipy.optimize import minimize
@njit(cache=True)
def Phi(z): return 0.5*math.erfc(-z/1.4142135623730951)
GX,GW=np.polynomial.hermite_e.hermegauss(31); GW=GW/GW.sum()
# midpoint nodes on [-4,4] are smoother than Gauss-Hermite for wedge-shaped regions
GX=np.linspace(-4,4,41); GW=np.exp(-GX**2/2); GW/=GW.sum()
@njit(cache=True)
def nll_uc(x,r,c,s):          # r = rank position 0..3 of the response along the dimension
    t=0.
    for i in range(len(x)):
        k=r[i]; hi=1. if k==3 else Phi((c[k]-x[i])/s); lo=0. if k==0 else Phi((c[k-1]-x[i])/s)
        t-=math.log(max(hi-lo,1e-10))
    return t
@njit(cache=True)
def nll_cc(x,y,r,cx,cy,s):    # 1 low x high y, 2 high/high, 3 low/low, 4 high x low y
    t=0.
    for i in range(len(x)):
        px=Phi((x[i]-cx)/s); py=Phi((y[i]-cy)/s)
[... 300 more lines not kept]
```

```
1	# Claims for Feng, Gan, Yi, Ell, Roark, Wang, Wong & Chandrasekaran (2021), "Neural dynamics
2	# underlying the acquisition of distinct auditory category structures", NeuroImage,
3	# doi:10.1016/j.neuroimage.2021.118565. Data in OpenNeuro ds003764.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-31, protocol as stated in docs/protocol.md.
7	#
8	# Text read: paper/10.1016-j.neuroimage.2021.118565.txt, the paper as served by PubMed Central
9	# (PMC8785192, an author manuscript, flattened from JATS). It holds the main text, the Methods, the
10	# legends of Figures 1 to 6 and Table 1. No PDF or figure image was supplied, so nothing is read off a
11	# plot. The figure legends stand under the heading "Supplementary Material" in the text, but they are
12	# those of the main figures.
13	#
14	# Not supplied and not read: the supplement (NIHMS1769641-supplement-Supplementary_Material.docx,
15	# Figures S1 to S6). Europe PMC did not serve it. It holds the RDM construction (S1), the behavioural
16	# RSA fits (S2), diagrams and detailed results of the strategy models (S3), the feedback maps (S4), the
17	# sound maps (S5) and the inverted-U variants (S6). The main findings, their statistics and the Methods
18	# are in the main text, so claims were written. The claims whose maps are only in the supplement
19	# (figs4a, figs4b, figs5a, figs5b, figs5cd) and brsa-increases-over-blocks rest on the sentences of the
20	# Results. The results of the inverted-U variants (Figure S6B) are not stated in the text and have no
[... 1041 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "def entry_hash" -A45 tools/entry.py; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat entries/fouke-2025/README.md | head -60; nproc; free -g | head -2
```

**Agent calls Bash**

```bash
sed -n 1,140p attempts/fouke-2025-01.yaml; grep -n "Author" docs/protocol.md | head -20; wc docs/protocol.md docs/design.md README.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md | cut -c1-1200 | sed -n 1,420p
```

```
Thu Dec 31 18:03:45 UTC 2026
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
[... 93 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 9000; grep -n "^findings" -A60 attempts/fouke-2025-01.yaml | cut -c1-500 | head -90
```

**Agent calls Bash**

```bash
sed -n 420,640p docs/protocol.md; grep -n "def handover" -A25 tools/entry.py; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['outcomes'])[:3500]);print(json.dumps(s['properties']['findings'])[:4500]);print(json.dumps(s['properties']['inputs'])[:1500]);print(json.dumps(s['properties']['provenance'])[:2500])"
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
[... 220 more lines not kept]
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; ls; grep -n -i -o ".\{300\}ROI-based RSA.\{500\}" *.txt | head -5; grep -n -i -o ".\{300\}post hoc.\{300\}" *.txt | head -6; grep -n -i -o ".\{200\}slice gap.\{100\}\|.\{200\}1\.1 mm.\{200\}" *.txt | head -3; grep -n -i -o ".\{200\}conjunction\|.\{250\}gray matter mask.\{200\}\|.\{250\}grey matter.\{200\}" *.txt | head; cd ..; tail -40 $TMPDIR/dev/roi.txt 2>/dev/null; ls $TMPDIR/dev/*.txt
```

```
10.1016-j.neuroimage.2021.118565.txt
103: each category structure by calculating perceptual distances for each pair of sounds within the spectral and temporal modulation dimensions. The model RDM was used to correlate the neural RDM (nRDM) derived from a spherical brain area (for the searchlight-based RSA) or a region of interest (for the ROI-based RSA) using Spearman’s rank correlation (see Fig. 2B for the graphical analysis procedure). Whole-brain correlation maps were calculated using the searchlight algorithm ( Kriegeskorte et al., 2006 ) to identify brain regions that represent the category-relevant perceptual information across training blocks. To identify which training phase shows the most robust neural representations, we applied the RSA with a temporal searchlight approach where the searchlight time window was set as two blocks. Tha
25:re randomly assigned to either the RB or II group ( n = 30 each). The two groups of participants were highly similar in age ( t (58) = 0.249, P = 0.805), gender (II: 22 females; RB: 19 females: Chi-square = 0.693, P = 0.405), and years in musical training ( t (58) = 1.644, P = 0.106) confirmed with post hoc analyses. The participants received monetary compensation for their participation. The recruitment, consent, testing, and compensation procedures were approved by the South China Normal University Institutional Review Board and The Joint Chinese University of Hong Kong – New Territories East Cluste
37:repetition time (TR) = 2,500 ms with 800-ms silence gap, TE = 30 ms, flip angle = 90°, 31 slices, field of view = 224 × 224 mm 2 , in-plane resolution = 3.5 × 3.5 mm 2 , slice thickness = 3.5 mm with 1.1 mm gap]. T1-weighted high-resolution structural images were acquired with a magnetization prepared rapid acquisition gradient echo sequence (176 slices, TR = 1,900 ms, TE = 2.53 ms, flip angle = 9°, vox
/tmp/claude-1001/dev/rsa.txt
/tmp/claude-1001/dev/uni.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat d1.py | head -20; python3 - <<'E'
import pickle;s=pickle.load(open("small.pkl","rb"));print([k for k in s if "sub-" not in k]);print(s["dataset_description.json"].decode()[:1500]); print(s["README"].decode()[:1500] if "README" in s else ""); print(s["sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_events.tsv"].decode()[:500]); print([k for k in s if "sub-01/" in k])
import json; m=json.load(open("man.json")); print([k for k in m if "sub-" not in k]); print(m["sourcedata/Participants_behav.xlsx"])
E
```

```
import json,io,pickle,urllib.request,urllib.parse,hashlib,pandas as pd,numpy as np,nibabel as nib,scipy.io as sio
man=json.load(open("man.json")); small=pickle.load(open("small.pkl","rb"))
def get(p):
    m=man[p]; b=urllib.request.urlopen("https://s3.amazonaws.com/openneuro.org/ds003764/"+urllib.parse.quote(p)+"?versionId="+m["cands"][0]).read()
    assert hashlib.md5(b).hexdigest() in m["key"]; return b
pd.set_option("display.width",250,"display.max_columns",50)
for p in ["sourcedata/Participant_info.xlsx","sourcedata/Participants_behav.xlsx","derivatives/bound_modeling/4cat_fitsummary.xlsx"]:
    for n,d in pd.read_excel(io.BytesIO(get(p)),sheet_name=None).items():
        print("==",p,n,d.shape); print(d.head(8)); print(d.describe(include="all").T)
for r in ("II","RB"):
    m=sio.loadmat(io.BytesIO(get(f"derivatives/RDM/RDM_{r}.mat"))); print({k:(v.shape,v.dtype,np.nanmin(v),np.nanmax(v)) if hasattr(v,"shape") and v.dtype.kind in "fiu" else v for k,v in m.items()})
for p in man:
    if p.startswith("derivatives/Brain"):
        im=nib.Nifti1Image.from_bytes(get(p)); d=np.asarray(im.dataobj); print(p[23:],im.shape,im.header["descrip"],im.affine.tolist()[:3]); print("  nz",(np.nan_to_num(d)!=0).sum(),np.nanmin(d[d!=0]),np.nanmax(d),np.isnan(d).sum())
im=nib.Nifti1Image.from_bytes(get("sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_bold.nii")); print(im.header)
im=nib.Nifti1Image.from_bytes(get("sub-01/ses-01/anat/sub-01_ses-01_T1w.nii")); print(im.header)
print(small["sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_events.tsv"].decode()[:900]); print(small["sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_bold.json"])
['.bidsignore', '.datalad/.gitattributes', '.datalad/config', '.gitattributes', 'CHANGES', 'README', 'dataset_description.json', 'task-categorization_bold.json', 'task-categorization_events.json']
{
    "Name": "Functional magnetic resonance imaging data for the neural dynamics underlying the acquisition of distinc
[... 41 more lines not kept]
```

**Agent**

The Methods derive one nRDM per region for the "ROI-based RSA", so I'll adopt O10 (b) for all four ROI claims and show (a) beside it. Now writing the helpers from the tested dev modules.

**Agent calls Bash**

```bash
mkdir -p entries/feng-2021; cd entries/feng-2021; export D=$TMPDIR
cat > ds003764.py <<'E'
"""Streaming access to OpenNeuro ds003764, version 1.0.5 (doi:10.18112/openneuro.ds003764.v1.0.5).

The archive's API lists this snapshot wrongly (many directories return the files of another one), so the
snapshot's files are taken from its git tag instead. The tag's tree holds the small files, and for every large
file a link that names its size and MD5. The S3 object version with that size and MD5 is then read by its
versionId, never by the unversioned key, and the MD5 of what was read is checked. Everything stays in memory.

Outside resources, pinned by MD5 below: the AAL2 atlas (the paper's ROI atlas, "Rolls et al., 2015", Methods,
Univariate activation analysis, last paragraph) and the MNI152NLin2009cAsym template of TemplateFlow with its
tissue priors (a standard choice for the normalization; the paper used the MNI template of SPM12)."""
import collections, gzip, hashlib, io, re, tarfile, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
import nibabel as nib
import numpy as np
import pandas as pd

DATASET, VERSION = "ds003764", "1.0.5"
TAG = f"https://codeload.github.com/OpenNeuroDatasets/{DATASET}/tar.gz/refs/tags/{VERSION}"
BUCKET = "https://s3.amazonaws.com/openneuro.org"
AAL2 = ("https://www.gin.cnrs.fr/wp-content/uploads/aal2_for_SPM12.tar.gz", "0a913bcc934dfa2d571b3f27e6bbf48d")
TEMPLATE = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
TEMPLATE_MD5 = {#TEMPLATE_MD5#}
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 61)]

def fetch(url, md5=None, tries=5):
    """The bytes at url, with a check of their MD5."""
    for k in range(tries):
        try:
            b = urllib.request.urlopen(url, timeout=90).read()
            if md5 and hashlib.md5(b).hexdigest() != md5: raise IOError(f"MD5 differs: {url}")
            return b
        except Exception as e:
            error = e; time.sleep(3*(k+1))
    raise error

class Snapshot:
    """The files of the pinned snapshot. `large`: path -> (S3 versionId, md5, size); `small`: path -> bytes."""
    def __init__(self):
        self.large, self.small, keys = {}, {}, {}
        with tarfile.open(fileobj=io.BytesIO(fetch(TAG))) as t:
            for m in t.getmembers():
                p = m.name.partition("/")[2]
                if m.issym(): keys[p] = re.match(r"MD5E-s(\d+)--([0-9a-f]{32})", m.linkname.split("/")[-1]).groups()
                elif m.isfile(): self.small[p] = t.extractfile(m).read()
        ns = "{http://s3.amazonaws.com/doc/2006-03-01/}"; seen = collections.defaultdict(list); mark = ""; self.n_versions = 0
        while True:
            r = ET.fromstring(fetch(f"{BUCKET}?versions&prefix={DATASET}/{mark}"))
            for v in r.findall(ns+"Version"):
                g = lambda k: v.find(ns+k).text
                seen[g("Key").partition("/")[2]].append((g("VersionId"), g("ETag").strip('"'), int(g("Size")))); self.n_versions += 1
            if r.find(ns+"IsTruncated").text != "true": break
            q = urllib.parse.quote; mark = f"&key-marker={q(r.find(ns+'NextKeyMarker').text)}&version-id-marker={q(r.find(ns+'NextVersionIdMarker').text)}"
        for p, (size, md5) in keys.items():
            hit = [v for v in seen[p] if v[1] == md5 and v[2] == int(size)]
            if not hit: raise IOError(f"no S3 version of {p} has the snapshot's MD5")
            self.large[p] = hit[0]
    def url(self, path): return f"{BUCKET}/{DATASET}/{urllib.parse.quote(path)}?versionId={self.large[path][0]}"
    def read(self, path): return self.small[path] if path in self.small else fetch(self.url(path), self.large[path][1])
    def links(self, subject):
        """(url, md5) of a subject's six BOLD runs, in block order, and T1."""
        f = [f"{subject}/ses-01/func/{subject}_ses-01_task-categorization_run-0{r}_bold.nii" for r in range(1, 7)]
        return [(self.url(p), self.large[p][1]) for p in f+[f"{subject}/ses-01/anat/{subject}_ses-01_T1w.nii"]]
    def excel(self, path): return pd.read_excel(io.BytesIO(self.read(path)))
    def brain_map(self, name):
        """A deposited statistic map (derivatives/Brain_maps): data with NaN as 0, affine, header description."""
        i = nib.Nifti1Image.from_bytes(self.read(f"derivatives/Brain_maps/{name}.nii"))
        return np.nan_to_num(np.asarray(i.dataobj, dtype=float)), i.affine, i.header["descrip"].item().decode()

def events(snap):
    """One row per sound trial, from the 360 *_events.tsv files: sub, block, group (0 II, 1 RB), item (sound 1 to
    40), category, onset and feedback onset (s), resp (0 none), acc, rt (ms)."""
    rows = []
    for s in SUBJECTS:
        for r in range(1, 7):
            e = pd.read_csv(io.BytesIO(snap.small[f"{s}/ses-01/func/{s}_ses-01_task-categorization_run-0{r}_events.tsv"]), sep="\t")
            a = e[e.trial_type == "sound"].reset_index(drop=True); f = e[e.trial_type == "feedback"].reset_index(drop=True)
            if len(a) != len(f) or (a.item != f.item).any(): raise ValueError(f"{s} run {r}: sounds and feedback do not pair")
            rows.append(pd.DataFrame(dict(sub=s, block=r, group=(a.structure == "rb").astype(int), item=a.item, category=a.category, onset=a.onset,
                feedback=f.onset, resp=a["stim.RESP"].astype(int), acc=a["stim.ACC"].astype(int), rt=a["stim.RT"]*1000)))
    return pd.concat(rows, ignore_index=True)

def sounds(snap):
    """Modulation frequencies of the 40 sounds of each structure from codes/generate_sounds (item order), as the
    authors' generator computes them: temporal = 4 (10/4)^x Hz, spectral = 0.25 (1.33/0.25)^y cyc/oct, with x and y
    the coordinates on the normalized 0 to 1 space. Returns {0: II, 1: RB} tables."""
    o = {}
    for g, n in enumerate(("ii", "rb")):
        a = np.array([l.split() for l in snap.read(f"codes/generate_sounds/stim_{n}_forty.txt").decode().splitlines() if l.strip()], float)
        o[g] = pd.DataFrame(dict(category=a[:, 0].astype(int), x=a[:, 1], y=a[:, 2], temporal=4*(10/4)**a[:, 1], spectral=.25*(1.33/.25)**a[:, 2]), index=range(1, 41))
    return o

def aal2():
    """AAL2 label volume, affine and {number: name}."""
    t = tarfile.open(fileobj=io.BytesIO(fetch(*AAL2))); i = nib.Nifti1Image.from_bytes(gzip.decompress(t.extractfile("aal/aal2.nii.gz").read()))
    return np.asarray(i.dataobj).astype(np.int16), i.affine, {int(l.split()[0]): l.split()[1] for l in t.extractfile("aal/aal2.nii.txt").read().decode().splitlines() if l.strip()}

def template_image(kind): return nib.Nifti1Image.from_bytes(gzip.decompress(fetch(f"{TEMPLATE}{kind}.nii.gz", TEMPLATE_MD5[kind])))
E
python3 - <<'E'
import urllib.request,hashlib,concurrent.futures as c
k=["T1w","label-GM_probseg","label-WM_probseg","label-CSF_probseg","desc-brain_mask"]
B="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
f=lambda x:hashlib.md5(urllib.request.urlopen(B+x+".nii.gz").read()).hexdigest()
m=dict(zip(k,c.ThreadPoolExecutor(5).map(f,k))); s=open("ds003764.py").read(); s=s.replace("{#TEMPLATE_MD5#}","{"+",\n                ".join(f'"{a}": "{b}"' for a,b in m.items())+"}"); open("ds003764.py","w").write(s); print(m)
E
cat > mk.py <<'E'
import os,re; D=os.environ["D"]
# ---- behaviour
db=open(D+"/dbm.py").read(); a=db[db.index("@njit(cache=True)\ndef Phi"):db.index("GX,GW=np.poly")]+db[db.index("@njit(cache=True)\ndef nll_uc"):db.index("def planes_lc")]
d3=open(D+"/dbm3.py").read(); d3=d3[d3.index("GX=np.linspace"):]
lm=open(D+"/lme.py").read(); lm=lm[lm.index("def lme"):]
d3=d3.replace("def nll(m,p","def likelihood(m,p").replace("=nll(m,","=likelihood(m,")
head='''"""Behaviour of ds003764: the mixed model, the perceptual RDMs and the decision-bound strategy models.

Where the methods come from:
- lme: fixed effects group, block (factor of six levels) and interaction, F tests with 348 residual degrees of
  freedom (claims file, Behavioural LME). REML. The random effects are open (O2): an intercept, or an intercept and
  a block slope, per participant.
- perceptual_rdm: standardized Euclidean distance on the two modulation frequencies. log=True is the Methods'
  (Behavioral data modeling, paragraph 2); log=False is what the deposited RDM_II.mat and RDM_RB.mat hold.
- strategies: Methods, Model-Based Analyses. Each trial's percept is the stimulus plus isotropic Gaussian noise
  (one SD, the last parameter), and the response is the region of the decision bounds it falls in. Maximum
  likelihood by Nelder-Mead from several starts, BIC = r ln N - 2 ln L.
  Assumptions, for the paper does not give them (the diagrams are in Figure S3, not supplied): the unidimensional
  models put three criteria on one dimension. The response orders along a dimension are those of the category means,
  with the two categories that share a mean in either order (temporal 1234 or 2134, spectral 3142 or 3412). CC* puts
  two criteria on one dimension and one on the other. The optimal CC and LC have their bounds at the centre of the
  space. The MDC has four response units with one unit and one coordinate of a second fixed, which leaves five
  locations and the noise: the six parameters of the Methods.
  Space (O4): stretch=1 fits on the normalized 0 to 1 coordinates, stretch=log(1.33/0.25)/log(10/4) on the log
  modulation frequencies (the spectral axis is then that much longer in units of the temporal one).
No random numbers are used."""
import math
import numpy as np
from numba import njit
from scipy import stats
from scipy.optimize import minimize
from scipy.spatial.distance import pdist

STRETCH = math.log(1.33/.25)/math.log(10/4)
ORDERS = {"t": [[1,2,3,4],[2,1,3,4]], "s": [[3,1,4,2],[3,4,1,2]]}
CLASS = {"LC": "II", "LCopt": "II", "MDC": "II", "ERF": "random", "BRF": "random"}   # every other model is rule-based
NOT_IN_LEGEND = ("LC", "CC*t", "CC*s")   # Figure 3 legend: II is "optimal II or MDC", RB is "UC or CC"

def perceptual_rdm(sounds, log=True):
    """Condensed distances (780 pairs) between a structure's 40 sounds."""
    x = sounds[["spectral", "temporal"]].values; return pdist(np.log(x) if log else x, "seuclidean")
'''
tail='''
def fit_block(x, y, r, group, stretch):
    """Every model's (-2 ln L, parameters, BIC) for one learner and block. x temporal and y spectral coordinates (0 to
    1), r responses 1 to 4. `group` only sets the unit that the MDC holds fixed and its starting points."""
    return fit_all(x, y, r, ORDERS, "rb" if group else "ii", stretch)
def strategy(fit, legend=False):
    k = min((k for k in fit if not (legend and k in NOT_IN_LEGEND)), key=lambda k: fit[k][2]); return CLASS.get(k, "RB"), k
def multinomial(counts):
    """Multinomial logit of strategy on group from the counts [II, RB, random] of each group. With group as the only
    term the coefficients are log odds ratios. Returns {contrast: (b, SE, p)}, II learners against RB learners."""
    c = np.asarray(counts, float); o = {}
    for n, i, j in (("II:RB", 0, 1), ("II:random", 0, 2), ("RB:random", 1, 2)):
        b = math.log(c[0, i]/c[0, j])-math.log(c[1, i]/c[1, j]); se = math.sqrt((1/c[:, [i, j]]).sum()); o[n] = (b, se, 2*stats.norm.sf(abs(b/se)))
    return o
'''
open("behaviour.py","w").write(head+"\n"+lm+"\n"+a+d3+tail)
# ---- imaging
im=open(D+"/dev/imaging.py").read(); im=im[im.index("# ----"):]
im=im.replace('''    if zscale: r = nm([*r.x, 1.1], [2, 2, 4, 2, 2, 2, .08], 1)\n''','''    zs = nm([*r.x, 1.1], [2, 2, 4, 2, 2, 2, .08], 1).x[6] if zscale else np.nan\n''').replace("return T, -r.fun, r.x","return T, -r.fun, r.x, zs")
sj=open(D+"/dev/subj.py").read(); comp=sj[sj.index("def composite"):sj.index("def subject")]; tp=sj[sj.index("GSH="):sj.index("def composite")]
sub=sj[sj.index("def subject"):sj.index("def aal")]
tp=tp.replace("ex.map(tf,","ex.map(template_image,")
R=lambda a,b:(sub.count(a)==1 or print("MISS",sub.count(a),a[:60])) and None
def rep(a,b):
    global sub; R(a,b); sub=sub.replace(a,b)
rep('def subject(s,ev,rdm,tp,gmthr=.2,keep_t=True,zs=False):\n    tm={}; t=time.time()\n    def lap(k): nonlocal t; tm[k]=round(time.time()-t,1); t=time.time()\n','''def subject(s, links, ev, rdm, tp, gmthr=.2, zs=False):
    """All of one participant's imaging, from the raw files to maps on the group grid. links: (url, md5) of six runs
    and T1; ev: the events of the six runs; rdm: ranked perceptual RDMs (log, raw); tp: template() with atlas and regions."""
    t0 = time.time()
''')
i=sub.index("    fs=["); j=sub.index("    lap(\"read\")"); sub=sub[:i]+'    with ThreadPoolExecutor(4) as ex: im=[nib.Nifti1Image.from_bytes(b) for b in ex.map(lambda l: fetch(*l),links)]\n'+sub[j:]
sub=re.sub(r'lap\("\w+"\); ','',sub); sub=re.sub(r'; lap\("\w+"\)','',sub)
rep("C,nmi,cx=coreg","C,nmi,cx,zfit=coreg")
i=sub.index('    BE=np.stack('); sub=sub[:i]+'''    BE=np.stack([[tomni(np.nan_to_num(v)) if np.isfinite(v).any() else np.full(len(c3),np.nan,"f4") for v in b] for b in beta]); RS=np.stack([[tomni(v) for v in w] for w in z5])
    # one neural RDM per region from the voxels whose nearest group voxel lies in it
    gp=np.round(ap(np.linalg.inv(GA),y[M.ravel()])).astype(int); ok=((gp>=0)&(gp<np.array(GSH))).all(1); fit={}
    for k,m in tp["regions"].items():
        q=np.zeros(len(gp),bool); q[ok]=m[tuple(gp[ok].T)]; fit[k]=np.array([np.arctanh(rdm_fit(np.ascontiguousarray(W5[w][:,q].T),Mo)) for w in range(5)]) if q.sum()>9 else np.full((5,2),np.nan)
    return dict(beta=BE[...,tp["br"]],rs=RS[...,tp["br"]],fit=fit,gl=gl,comp=comp,rot=np.degrees(np.abs(params(C)[3:])).max(),rho=rhos,q=q0,nmi=nmi,zfit=zfit,sphere=size.mean(),nvox=len(ijk),roi=np.array(roi),
                peak_gb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,seconds=time.time()-t0)
'''
rep(",tp[\"F3\"][B])[0,1]",",tp[\"F3\"][B])[0,1]"); rep("; q=np.corrcoef(","; q0=np.corrcoef(")
sub=sub.replace("tt=np.array(tt); bad","tt=np.array(tt); bad")
head='''"""Image processing for ds003764, compiled with numba so that 60 participants fit in one notebook.

The paper used SPM12 (MATLAB). Each step below follows the Methods, with an equivalent where SPM's own code cannot run:
- Realignment to the first volume, 6 mm FWHM smoothing (univariate only), canonical HRF without derivatives, 128 s
  high pass, AR(1), six movement parameters, run mean, a regressor per outlier scan (outside 3 SD of the run's global
  mean, or composite movement above 1 mm), gray-matter mask (Methods, Univariate activation analysis, paragraphs 1, 2).
- Coregistration maximizes normalized mutual information (SPM's cost). Normalization is an affine fit and a greedy
  diffeomorphic registration with local cross-correlation to the MNI152NLin2009cAsym template at 3 mm, in place of
  SPM's unified segmentation: a substituted method. Tissue classes come from a mixture model with template priors.
- Regressors: sound; correct feedback; incorrect feedback (Methods). Events have zero duration, as the events files
  give. Feedback after no response is open: a regressor of its own (main), or unmodelled (variant). Both are returned.
- Single trials: least-squares-single GLMs on realigned unsmoothed native images, t maps, with one regressor for the
  trial's sound and one for all other events (Methods, stRSA, paragraph 2, "LSS").
- Searchlight: the t maps of a sound averaged over the two blocks of a window, radius 3 voxels, 1 - Pearson, Spearman
  with the perceptual RDM, Fisher z. The averaging and the radius are those of the authors' code in the dataset,
  derivatives/stRSA_codes/stRSA_sl_LSS.m (O7a, O8a).
- Assumptions: the gray-matter mask is P(GM) > 0.2. The scan-to-scan composite movement is the largest displacement of
  six points on the head's box (as the ART toolbox does). Global mean and SD are taken per run.
- Standard choices that cannot change a result: 16 bins per TR, sampling at bin 8 (SPM defaults), optimizer settings.
- Group grid: 3 mm, 53 x 63 x 46, the grid of the deposited maps (derivatives/Brain_maps). Native maps go there by
  trilinear interpolation, renormalized by the native mask, where the mask covers at least 0.3 of the weight.
No random numbers are used."""
import math, resource, time, warnings
from concurrent.futures import ThreadPoolExecutor
import nibabel as nib
import numpy as np
from numba import njit
from scipy import ndimage as ndi
from scipy.optimize import minimize
from ds003764 import fetch, template_image
warnings.filterwarnings("ignore", category=RuntimeWarning)

'''
open("imaging.py","w").write(head+im+"\n# ---------------------------------------------------------------- one participant\n"+tp+comp+sub)
E
python3 mk.py; sed -n '/^def template/,$p' imaging.py
```

```
{'T1w': 'fd572b03d10cc9ead895bcc0a183542a', 'label-GM_probseg': '9e38c9dbb352625abc89e23449114705', 'label-WM_probseg': 'c4124028b3829bd059722b7aa02c02d2', 'label-CSF_probseg': '7a36780a3efdb8f73fcb3c96ee101f9c', 'desc-brain_mask': '8c65c6e5da2c361baa571cb39431f34c'}
def template():
    with ThreadPoolExecutor(5) as ex: F,g,w,c,bm=ex.map(template_image,["T1w","label-GM_probseg","label-WM_probseg","label-CSF_probseg","desc-brain_mask"])
    f=lambda i: np.asarray(i.dataobj,dtype="f4"); a=F.affine; r=lambda v: tri(ndi.gaussian_filter(v,.6).astype("f4"),ap(np.linalg.inv(a),G3)).reshape(SH3)
    B3=r(f(bm)); return dict(a=a,P=np.stack([f(g),f(w),f(c)]),F3=r(f(F)),B3=B3,W=(ndi.gaussian_filter(np.clip(ndi.grey_dilation(B3,size=3),0,1),.7)+.02).astype("f4"),sh=F.shape, bm=tri(f(bm),ap(np.linalg.inv(a),GX3)))
def composite(R,rel):
    """ART's composite movement: the largest displacement of six points on the head's bounding box."""
    pts=np.array([[70,0,0],[-70,0,0],[0,70,0],[0,-110,0],[0,0,75],[0,0,-45.]]); q=np.array([ap(M,pts) for M in R])
    d=q-q[0] if rel else np.diff(q,axis=0,prepend=q[:1]); return np.sqrt((d**2).sum(-1)).max(1)
def subject(s, links, ev, rdm, tp, gmthr=.2, zs=False):
    """All of one participant's imaging, from the raw files to maps on the group grid. links: (url, md5) of six runs
    and T1; ev: the events of the six runs; rdm: ranked perceptual RDMs (log, raw); tp: template() with atlas and regions."""
    t0 = time.time()
    with ThreadPoolExecutor(4) as ex: im=[nib.Nifti1Image.from_bytes(b) for b in ex.map(lambda l: fetch(*l),links)]
    T=np.asarray(im[6].dataobj,dtype="f4"); aT=im[6].affine; A=affine_fit(tp["F3"],A3,tp["W"],T,aT); u=diffeo(tp["F3"],A3,tp["W"],T,aT,A)
    us=lambda x: x+np.stack([tri(u[...,a],ap(np.linalg.inv(A3),x)) for a in range(3)],1)
    B=tp["B3"]>.5; n3=tri(ndi.gaussian_filter(T,1.2),ap(np.linalg.inv(aT)@A,us(G3))).reshape(SH3); q0=np.corrcoef(n3[B],tp["F3"][B])[0,1]
    g2=grid(tp["sh"],tp["a"]); t2=tri(T,ap(np.lina
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
mv mk.py $TMPDIR/mk.py; cat >> $TMPDIR/mk.py <<'E'
s=open("imaging.py").read()
s+='''
PEAKS = {"L.STG": (-60, -37, 13), "L.IFGtri": (-48, 14, 7)}   # the paper's peaks of the stRSA interaction (Results; Figure 4A)
def ranked(d):
    r = rankdata(d); r -= r.mean(); return r/np.sqrt((r**2).sum())
def prepare(snap, trials, sounds):
    """What every participant's processing needs: template, atlas, regions, ranked RDMs, event timings.
    The regions of Figures 4B and 4C are the two clusters of the deposited interaction map (dep) and, as a variant,
    9 mm spheres on the paper's peaks (sph)."""
    tp = template(); tp["lab"], tp["laba"], names = aal2(); number = {v: k for k, v in names.items()}; tp["names"] = names
    tp["rois"] = [[number[f"{r}_{h}"] for r in R for h in "LR"] for R in (["Heschl", "Temporal_Sup"], ["Calcarine", "Occipital_Mid", "Occipital_Inf"])]   # for the clock check
    tp["br"] = np.flatnonzero(tp["bm"] > .4)
    D, a, _ = snap.brain_map("Fig. 4A_stRSA_group_by_block_interaction"); assert D.shape == GSH and np.allclose(a, GA)
    lab, _ = ndi.label(D > 0, ndi.generate_binary_structure(3, 2)); q = np.argwhere(lab > 0); tp["regions"] = {}
    for k, p in PEAKS.items():
        near = q[((ap(GA, q.astype(float))-p)**2).sum(1).argmin()]; tp["regions"]["dep", k] = lab == lab[tuple(near)]
        tp["regions"]["sph", k] = (((GX3-p)**2).sum(1) <= 81.1).reshape(GSH)
    rdm = {g: {n: ranked(perceptual_rdm(sounds[g], n == "log")) for n in ("log", "raw")} for g in (0, 1)}
    ev = {s: [dict(on=e.onset.values, fb=e.feedback.values, acc=e.acc.values, resp=e.resp.values, item=e.item.values) for _, e in d.groupby("block")] for s, d in trials.groupby("sub")}
    return tp, rdm, ev
def all_subjects(snap, trials, prepared, spacing=(), jobs=4):
    """subject() for all participants, `jobs` at a time. spacing: participants whose slice spacing is fitted too."""
    from joblib import Parallel, delayed
    tp, rdm, ev = prepared; group = trials.groupby("sub").group.first(); S = list(ev)
    return S, Parallel(jobs)(delayed(subject)(s, snap.links(s), ev[s], rdm[group[s]], tp, zs=s in spacing) for s in S)
'''
s=s.replace("from scipy.optimize import minimize\nfrom ds003764 import fetch, template_image\n","from scipy.optimize import minimize\nfrom scipy.stats import rankdata\nfrom behaviour import perceptual_rdm\nfrom ds003764 import aal2, fetch, template_image\n")
open("imaging.py","w").write(s)
# ---- group statistics
g=open(D+"/dev/group.py").read(); g=g[g.index("G18 ="):]
h='''"""Group statistics for ds003764: factorial models over participants x levels, cluster correction, and the region rule.

- Cluster FWER 0.05 by random-field theory as SPM12 computes it (spm_P_RF, spm_est_smoothness; Friston et al. 1994,
  Worsley et al. 1996). Methods: "cluster-level FWER ... as implemented in the SPM package".
- Factorial(subject=True) has a subject factor, so every effect is tested against the within-participant error with
  (n-2)(K-1) degrees of freedom. This is what the degrees of freedom in the headers of the deposited maps show
  (290 for six blocks, 232 for five windows; O6a). subject=False has group and block cells only (O6b).
- Both error models test the group effect on the same error as the block effect, which is not an error between
  participants. OneSample with g is the two-sample t-test on participants' means.
- The region rule (claims file, header) uses AAL2. The names map to AAL2 regions as REG lists. IFG is the opercular,
  triangular and orbital parts (IFG_Orb_2), MFG is Frontal_Mid_2, medial SFG/ACC is Frontal_Sup_Medial and
  Cingulate_Ant, dmPFC is Frontal_Sup_Medial. A Table 1 cluster is the AAL2 region that holds, or is nearest to, its peak."""
import math
import numpy as np
from scipy import ndimage as ndi, stats
from scipy.special import gammaln
from imaging import GA, GSH, GX3, ap

'''
t='''
# ---------------------------------------------------------------- region rule
IFG = ["Frontal_Inf_Oper", "Frontal_Inf_Tri", "Frontal_Inf_Orb_2"]; OCC = ["Calcarine", "Cuneus", "Lingual", "Occipital_Sup", "Occipital_Mid", "Occipital_Inf"]
both = lambda n, *r: {f"L.{n}": (r, "L"), f"R.{n}": (r, "R")}
REG = {"figs4a": {**both("IFG/MFG", *IFG, "Frontal_Mid_2"), **both("IPL", "Parietal_Inf"), "insula": (["Insula"], "LR"), "L.MTG": (["Temporal_Mid"], "L"), "occipital": (OCC, "LR")},
  "figs4b": {**both("putamen", "Putamen"), **both("caudate", "Caudate")},
  "fig3b": {"L.PreCG": (["Precentral"], "L"), "R.MFG": (["Frontal_Mid_2"], "R"), **both("IPL", "Parietal_Inf"), "mSFG/ACC": (["Frontal_Sup_Medial", "Cingulate_Ant"], "LR"), "occipital": (OCC, "LR"), **both("putamen", "Putamen"), "caudate": (["Caudate"], "LR")},
  "figs5a": {**both("IFG", *IFG), **both("insula", "Insula"), **both("PreCG", "Precentral"), **both("PostCG", "Postcentral"), **both("IPL", "Parietal_Inf"), **both("HG", "Heschl"), **both("STG", "Temporal_Sup"), "striatum": (["Putamen", "Caudate"], "LR")},
  "figs5b": {"STG": (["Temporal_Sup"], "LR"), "SMG/IPL/PreCG": (["SupraMarginal", "Parietal_Inf", "Precentral"], "LR")},
  "figs5d": {"dmPFC": (["Frontal_Sup_Medial"], "LR"), "SMG": (["SupraMarginal"], "LR"), "MTG": (["Temporal_Mid"], "LR")},
  "block": {"L.IFG": (IFG, "L"), "L.MFG": (["Frontal_Mid_2"], "L"), "R.IFG": (IFG, "R"), **both("PreCG", "Precentral"), **both("IPL", "Parietal_Inf"), "SMA": (["Supp_Motor_Area"], "LR"), "PCC": (["Cingulate_Post"], "LR")},
  "group": {"L.PreCG": (["Precentral"], "L"), "L.IPL": (["Parietal_Inf"], "L")}, "inter": {"L.STG": (["Temporal_Sup"], "L"), "L.IFGtri": (["Frontal_Inf_Tri"], "L")},
  "slope": {"L.STG/SMG": (["Temporal_Sup", "SupraMarginal"], "L"), "L.IFG": (IFG, "L")}}
PEAK = {"fig5a": {"L.IFG": (-54, 35, 7), "L.PreCG": (-30, -1, 64), "L.SMG/IPL": (-39, -40, 13), "L.STGm": (-60, -19, 7), "L.Precun/IPL": (-12, -55, 40), "R.IFG/MFG": (39, 20, 43), "R.MTG": (48, -76, 22)},
  "fig6a": {"L.STGp": (-60, -37, 13), "L.MOG": (-30, -85, 13), "R.STG": (63, -34, 19)},
  "fig6b": {"R.PreCGv": (54, -1, 49), "R.IPL/SPL": (39, -52, 64), "R.ACC": (6, 20, 25), "R.Precun": (9, -70, 61), "R.Hipp": (24, -22, -17)},
  "fig6c": {"SMA": (-6, 32, 43), "R.IPL": (36, -37, 43), "R.PreCGd": (12, -10, 67)}}   # Table 1
class Atlas:
    """AAL2 on the group grid."""
    def __init__(s, lab, aff, names):
        v = np.round(ap(np.linalg.inv(aff), GX3)).astype(int); ok = ((v >= 0) & (v < np.array(lab.shape))).all(1); f = np.zeros(len(v), int); f[ok] = lab[tuple(v[ok].T)]
        s.flat = f; s.vol = f.reshape(GSH); s.names = names; s.num = {n: k for k, n in names.items()}; s.near = ndi.distance_transform_edt(s.vol == 0, return_indices=True)[1]
    def nums(s, parts, sides="LR"): return [s.num[f"{r}_{h}"] for r in parts for h in sides]
    def at(s, p): q = np.round(ap(np.linalg.inv(GA), np.array([p], float))[0]).astype(int); return int(s.vol[tuple(s.near[(slice(None), *q)])])
    def regions(s, key): return {n: [s.at(p)] for n, p in PEAK[key].items()} if key in PEAK else {n: s.nums(*v) for n, v in REG[key].items()}
    def name(s, c): return s.names[int(s.vol[tuple(s.near[(slice(None), *c["peak"])])])]
    def mm(s, c): return tuple(int(v) for v in np.round(ap(GA, np.array([c["peak"]], float))[0]))
    def hits(s, clusters, key, sign=None):
        """Regions with voxels in a surviving cluster. sign: a map whose mean must be positive over the overlap."""
        o = []
        for n, ks in s.regions(key).items():
            r = np.isin(s.vol, ks)
            if any((c["vox"] & r).any() and (sign is None or sign[c["vox"] & r].mean() > 0) for c in clusters): o.append(n)
        return o
    def line(s, tag, clusters, key=None, sign=None):
        """Print a row: surviving clusters, their sizes and the regions of the rule that were found."""
        h = s.hits(clusters, key, sign) if key else []; t = f"  {tag:<44s} clusters {len(clusters):2d}, voxels {[c['k'] for c in clusters][:5]}"
        print(t+(f"; {len(h)}/{len(s.regions(key))} {' '.join(h)}" if key else "")); return h
    def table(s, clusters, n=6):
        for c in clusters[:n]: print(f"      {c['k']:5d} voxels, cluster p {c['p']:.4f}, peak {c['stat']:.2f} at {s.mm(c)} {s.name(c)}")
class Group:
    """Maps of all participants with the voxels that enter the group tests. maps(Y): Y participants x ... x template
    brain voxels, returned on the mask: "complete" (voxels with data in all 60, main) or "54+" (at least 54, a
    participant without data taking the mean of their group at that level)."""
    def __init__(s, br, present, g): s.br, s.cov, s.g = br, present.sum(0), np.asarray(g)
    def maps(s, Y, mask="complete"):
        k = s.cov >= (54 if mask == "54+" else len(s.g)); Y = Y[..., k]
        if mask == "54+":
            Y = Y.copy()
            for a in (0, 1):
                m = np.nanmean(Y[s.g == a], 0)
                for i in np.flatnonzero(s.g == a): q = ~np.isfinite(Y[i]); Y[i][q] = m[q]
        M = np.zeros(int(np.prod(GSH)), bool); M[s.br[k]] = 1; return Y, M.reshape(GSH)
def volume(v, m): o = np.zeros(m.shape); o[m] = v; return o
def roi_anova(Y, g, subject):
    """Group x block ANOVA of a participants x 6 table with F on 348 residual df. Not used for the mixed model."""
    n, K = Y.shape; M = np.stack([Y[g == a].mean(0) for a in (0, 1)]); r = Y-M[g]
    if subject: r = r-r.mean(1, keepdims=True)
    ms = (r**2).sum()/((n-2)*(K-1 if subject else K)); mb = M.mean(0); a = (M[0]-M[1])/2; bs = ((Y.mean(1)-M.mean(1)[g])**2).sum()*K/(n-2)
    F = dict(group=n*K*a.mean()**2/(bs if subject else ms), block=n*((mb-mb.mean())**2).sum()/(K-1)/ms, inter=n*((a-a.mean())**2).sum()/(K-1)/ms)
    return {k: (f, stats.f.sf(f, 1 if k == "group" else 5, 348)) for k, f in F.items()}
def fdr(p):
    """Benjamini-Hochberg q values."""
    p = np.asarray(p); o = np.argsort(p.ravel()); q = p.ravel()[o]*p.size/np.arange(1, p.size+1); r = np.empty(p.size); r[o] = np.minimum.accumulate(q[::-1])[::-1].clip(max=1); return r.reshape(p.shape)
'''
g=g.replace('"FWE-corrected','"FWE-corrected')
open("groupstats.py","w").write(h+g+t)
E
python3 $TMPDIR/mk.py; cat > $TMPDIR/t6.py <<'E'
import sys,os; sys.path.insert(0,os.getcwd()); os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
import time,pickle; t=time.time(); import ds003764 as d, imaging as im
s=d.Snapshot(); ev=d.events(s); so=d.sounds(s); p=im.prepare(s,ev,so); print("prep",time.time()-t,len(s.large),len(s.small),s.n_versions,flush=True)
S6=["sub-01","sub-11","sub-21","sub-31","sub-41","sub-51"]; e=ev[ev["sub"].isin(S6)]
tp,rd,E=p; S,R=im.all_subjects(s,e,(tp,rd,{k:E[k] for k in S6}),spacing=S6); pickle.dump((S,R),open(os.environ["D"]+"/t6.pkl","wb"))
for a,r in zip(S,R): print(a,round(r["zfit"],3),round(r["nmi"],3),r["cx"].round(1),round(r["seconds"]),round(r["peak_gb"],2),{k:v[:,0].round(3).tolist() for k,v in r["fit"].items()},flush=True)
print(time.time()-t)
E
time $TMPDIR/v/bin/python $TMPDIR/t6.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/mk.py", line 1, in <module>
    import os,re; D=os.environ["D"]
                    ~~~~~~~~~~^^^^^
  File "<frozen os>", line 717, in __getitem__
KeyError: 'D'
Traceback (most recent call last):
  File "/tmp/claude-1001/t6.py", line 3, in <module>
    s=d.Snapshot(); ev=d.events(s); so=d.sounds(s); p=im.prepare(s,ev,so); print("prep",time.time()-t,len(s.large),len(s.small),s.n_versions,flush=True)
                                                      ^^^^^^^^^^
AttributeError: module 'imaging' has no attribute 'prepare'

real	0m8.836s
user	0m6.668s
sys	0m0.922s
Thu Dec 31 18:06:17 UTC 2026
```

**Agent**

Only the `D` variable was lost between calls. Re-running.

**Agent calls Bash**

```bash
export D=$TMPDIR; python3 $TMPDIR/mk.py && time $TMPDIR/v/bin/python $TMPDIR/t6.py; date -u
```

**Agent calls Bash**

```bash
cat $TMPDIR/dev/uni.txt | head -150
```

**Agent calls Bash**

```bash
cat $TMPDIR/dev/rsa.txt | grep -v "p0.001" | head -150; python3 - <<'E'
import pickle,json,os;s=pickle.load(open(os.environ["TMPDIR"]+"/small.pkl","rb"));print(s["sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_bold.json"].decode()); print(s["task-categorization_bold.json"].decode()[:900]);print(s["task-categorization_events.json"].decode()[:3000])
E
```

```
prep 40.39045810699463 463 729 1203
Traceback (most recent call last):
  File "/tmp/claude-1001/t6.py", line 6, in <module>
    for a,r in zip(S,R): print(a,round(r["zfit"],3),round(r["nmi"],3),r["cx"].round(1),round(r["seconds"]),round(r["peak_gb"],2),{k:v[:,0].round(3).tolist() for k,v in r["fit"].items()},flush=True)
                                                                      ~^^^^^^
KeyError: 'cx'

real	5m52.406s
user	15m25.243s
sys	1m1.695s
Thu Dec 31 18:12:14 UTC 2026
```

```
5a {'L.IFG': 'Frontal_Inf_Tri_L', 'L.PreCG': 'Frontal_Sup_2_L', 'L.SMG/IPL': 'Temporal_Sup_L', 'L.STGm': 'Temporal_Sup_L', 'L.Precun/IPL': 'Precuneus_L', 'R.IFG/MFG': 'Frontal_Mid_2_R', 'R.MTG': 'Temporal_Mid_R'}
6a {'L.STGp': 'Temporal_Sup_L', 'L.MOG': 'Occipital_Mid_L', 'R.STG': 'Temporal_Sup_R'}
6b {'R.PreCGv': 'Precentral_R', 'R.IPL/SPL': 'Parietal_Sup_R', 'R.ACC': 'Cingulate_Ant_R', 'R.Precun': 'Precuneus_R', 'R.Hipp': 'Hippocampus_R'}
6c {'SMA': 'Frontal_Sup_Medial_L', 'R.IPL': 'SupraMarginal_R', 'R.PreCGd': 'Supp_Motor_Area_R'}
================= complete
s4a feedback II p0.005                                     clusters 5 [2621, 1850, 787, 409, 340] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
s4a feedback II p0.001                                     clusters 7 [1984, 629, 591, 436, 285, 267] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
s4a feedback RB p0.005                                     clusters 5 [3276, 2188, 1001, 635, 177] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
s4a feedback RB p0.001                                     clusters 9 [2549, 601, 518, 481, 453, 332] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
   fb II-RB {0.005: [], 0.001: []} GM vox p<.001 II/RB [4673, 5658]
s4a feedback II p0.005 noresp unmodelled                   clusters 6 [2354, 875, 636, 598, 309, 280] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
s4a feedback II p0.001 noresp unmodelled                   clusters 8 [1680, 485, 446, 253, 241, 191] hits 6/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'Occ']
s4a feedback RB p0.005 noresp unmodelled                   clusters 7 [2876, 1463, 592, 506, 472, 247] hits 7/7 ['L.IFG/MFG', 'R.IFG/MFG', 'L.IPL', 'R.IPL', 'Insula', 'L.MTG', 'Occ']
s4a feedback RB p0.001 noresp unmodelled                   clusters 10 [1230, 973, 865, 442, 434, 318] hi
[... 112 more lines not kept]
```

```
5a {'L.IFG': 'Frontal_Inf_Tri_L', 'L.PreCG': 'Frontal_Sup_2_L', 'L.SMG/IPL': 'Temporal_Sup_L', 'L.STGm': 'Temporal_Sup_L', 'L.Precun/IPL': 'Precuneus_L', 'R.IFG/MFG': 'Frontal_Mid_2_R', 'R.MTG': 'Temporal_Mid_R'}
6a {'L.STGp': 'Temporal_Sup_L', 'L.MOG': 'Occipital_Mid_L', 'R.STG': 'Temporal_Sup_R'}
6b {'R.PreCGv': 'Precentral_R', 'R.IPL/SPL': 'Parietal_Sup_R', 'R.ACC': 'Cingulate_Ant_R', 'R.Precun': 'Precuneus_R', 'R.Hipp': 'Hippocampus_R'}
6c {'SMA': 'Frontal_Sup_Medial_L', 'R.IPL': 'SupraMarginal_R', 'R.PreCGd': 'Supp_Motor_Area_R'}
================= complete
4a block omni log subj1 p0.005                             clusters 0 [] hits 0/9 []
4a block lin log subj1 p0.005                              clusters 1 [546] hits 4/9 ['L.IFG', 'L.MFG', 'L.PreCG', 'L.IPL']
4a group log subj1 p0.005                                  clusters 3 [962, 315, 236] hits 2/2 ['L.PreCG', 'L.IPL']
4a inter omni log subj1 p0.005                             clusters 0 [] hits 0/2 []
4a inter lin log subj1 p0.005                              clusters 0 [] hits 0/2 []
   k60 block lin log                                       clusters 2 [546, 64] hits 4/9 ['L.IFG', 'L.MFG', 'L.PreCG', 'L.IPL']
   k80 inter lin log                                       clusters 3 [195, 126, 93] hits 1/2 ['L.STG']
4a block omni log subj0 p0.005                             clusters 0 [] hits 0/9 []
4a block lin log subj0 p0.005                              clusters 0 [] hits 0/9 []
4a group log subj0 p0.005                                  clusters 1 [661] hits 2/2 ['L.PreCG', 'L.IPL']
4a inter omni log subj0 p0.005                             clusters 0 [] hits 0/2 []
4a inter lin log subj0 p0.005                              clusters 0 [] hits 0/2 []
slope II>RB log p0.005                                     clusters 0 [] hits 0/2 []
   slope uncorrected log k20                               clusters 4 [98, 47, 29, 23] hits 2/2 ['L.STG/SMG', 'L.IFG']
5a inc log one p0.005                                  
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp6.py <<'E'
import pickle,os,numpy as np,sys; D=os.environ["TMPDIR"]
S,R=pickle.load(open(D+"/t6.pkl","rb")); br=np.load(D+"/dev/G.npz")["br"]; Za,Zb,acc=pickle.load(open(D+"/dev/roi.pkl","rb")); print(list(Zb))
for a,r in zip(S,R):
    o=pickle.load(open(f"{D}/dev/o_{a}.pkl","rb")); i=int(a[4:])-1; m=lambda x,y:float(np.nanmax(abs(x-y)))
    print(a,"z",round(r["zfit"],3),"rot",round(r["rot"],1),"nmi",round(r["nmi"],3),round(r["seconds"]),round(r["peak_gb"],2),"diff beta",m(r["beta"],o["beta"][...,br]),"rs",m(r["rs"],o["rs"][...,br]),"nan same",(np.isnan(r["rs"])==np.isnan(o["rs"][...,br])).all(),"roi",[m(r["fit"][k],Zb[k][i]) for k in r["fit"]])
E
$TMPDIR/v/bin/python $TMPDIR/cmp6.py; date -u; grep -n "Harness\|harness" ../../docs/protocol.md | head -3; ls ../../papers/author-notes | head; ls ../../papers/datasets/feng-2021.yaml && cat ../../papers/datasets/feng-2021.yaml; cat ../../questions/feng-2021.yaml 2>/dev/null; sed -n 1,20p ../../docs/archives/openneuro.md
```

```
[('dep', 'L.STG'), ('dep', 'L.IFGtri'), ('sph', 'L.STG'), ('sph', 'L.IFGtri')]
sub-01 z 0.962 rot 2.2 nmi 1.125 217 1.36 diff beta 0.0 rs 0.0 nan same True roi [6.0060750363903626e-05, 0.0001097275597817006, 6.271709368345021e-05, 9.53612081984502e-05]
sub-11 z 0.89 rot 1.5 nmi 1.115 216 1.32 diff beta 0.0 rs 0.0 nan same True roi [7.597250681934398e-05, 6.307301888288513e-05, 3.937197314223906e-05, 7.495315346178061e-05]
sub-21 z 0.988 rot 1.7 nmi 1.133 218 1.36 diff beta 0.0 rs 0.0 nan same True roi [5.909111851172891e-05, 7.475958494750079e-05, 9.681486313831145e-05, 0.00012154191976901027]
sub-31 z 0.986 rot 1.6 nmi 1.137 214 1.34 diff beta 0.0 rs 0.0 nan same True roi [3.9686333845333904e-05, 6.688180602151816e-05, 6.737537201018107e-05, 0.00011526497481922915]
sub-41 z 0.959 rot 1.4 nmi 1.126 87 1.48 diff beta 0.0 rs 0.0 nan same True roi [9.242576737367864e-05, 8.92745755523526e-05, 4.624674916366145e-05, 0.00010469449454481028]
sub-51 z 0.954 rot 1.0 nmi 1.131 82 1.46 diff beta 0.0 rs 0.0 nan same True roi [6.221039384415178e-05, 0.0001125278853392267, 8.423496673915648e-05, 5.00074230991715e-05]
Thu Dec 31 18:12:29 UTC 2026
631:- **`provenance`**: who is accountable, and for an agent the harness, model
ls: cannot access '../../papers/author-notes': No such file or directory
../../papers/datasets/feng-2021.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.neuroimage.2021.118565
title: Neural dynamics underlying the acquisition of distinct auditory category structures
datasets:
- archive: openneuro
  id: ds003764
  relation: primary
# OpenNeuro
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'E'
import nbformat as nf, yaml, sys, os, json
C=yaml.safe_load(open("../../claims/feng-2021.yaml"))["claims"]; Q={c["id"]:c for c in C}
sys.path.insert(0,os.environ["TMPDIR"]); import texts; from importlib import reload
cells=[]
md=lambda s: cells.append(nf.v4.new_markdown_cell(s.strip()))
def code(s,*tags): c=nf.v4.new_code_cell(s.strip()); c.metadata["tags"]=list(tags) if tags else []; cells.append(c); (c.metadata.pop("tags") if not tags else None)
def claim(i,s,pre=""):
    q=" ".join(Q[i]["quote"].split()); md(f"### {i}\n\n{' '.join(Q[i]['statement'].split())}\n\n> {q}\n\n({' '.join(Q[i]['source'].split())})\n\n{pre}"); code(s,"claim:"+i); o,t=texts.R[i]; md(f"**Result: {o.replace('_',' ')}.** {t}")
md(texts.HEADER)
code('''
import os
for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"   # many small fits
import time, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from joblib import Parallel, delayed
from scipy import io as sio, ndimage as ndi, stats
import io
import behaviour as bh, ds003764 as ds, groupstats as gs, imaging as im
warnings.filterwarnings("ignore", category=RuntimeWarning); pd.set_option("display.width", 200, "display.max_columns", 40)
started = time.time(); snap = ds.Snapshot(); trials = ds.events(snap); sounds = ds.sounds(snap); S = ds.SUBJECTS
g = trials.groupby("sub").group.first()[S].values; GN = ["II", "RB"]
table = lambda col, d=trials: d.groupby(["sub", "block"])[col].mean().unstack().loc[S].values
print(f"{ds.DATASET} {ds.VERSION}: {len(snap.large)} large files matched to an S3 version by MD5 and size, among {snap.n_versions} versions; {len(snap.small)} small files from the tag; {time.time()-started:.0f} s")''')
md("## Data check")
code('''
print("participants per group:", dict(zip(GN, np.bincount(g))), "; trials", len(trials), "; trials per block", sorted(trials.groupby(["sub", "block"]).size().unique()), "; every sound once per block:", bool((trials.groupby(["sub", "block"]).item.nunique() == 40).all()))
info = snap.excel("sourcedata/Participant_info.xlsx"); print("Participant_info.xlsx:", info.shape, list(info.columns)); print(info.describe(include="all").T.iloc[:, :8].to_string())
x = snap.excel("sourcedata/Participants_behav.xlsx"); x.columns = [c.replace("subject code", "sub").replace("stim.", "") for c in x.columns]; x = x.sort_values(["sub", "block", "stim_onset"]).reset_index(drop=True)
print("events.tsv against Participants_behav.xlsx: largest onset difference %.1e s, items equal %s, responses equal %s, RT difference %.1e ms" % (abs(x.stim_onset-trials.onset).max(), (x.item == trials.item).all(), (x.RESP.fillna(0) == trials.resp).all(), abs(x.RT-trials.rt).max()))
a = trials[trials.resp > 0]; print(f"no response: {len(trials)-len(a)} trials (II {(trials[trials.group==0].resp==0).sum()}, RB {(trials[trials.group==1].resp==0).sum()}); RT of answered trials {a.rt.min():.0f} to {a.rt.max():.0f} ms; accuracy equals response == category: {bool(((trials.resp==trials.category)==(trials.acc==1)).all())}")
print(f"sound onset within the 2.5 s TR: mean {(trials.onset%2.5).mean():.3f} s, SD {(trials.onset%2.5).std():.3f} (the acquisition ends at about 1.7 s); sound to feedback {(trials.feedback-trials.onset).min():.2f} to {(trials.feedback-trials.onset).max():.2f} s")
for k in (0, 1):
    q = sounds[k]; m = trials[trials.group == k].drop_duplicates("item").set_index("item"); y = x[x.structure == ["ii", "rb"][k]].drop_duplicates("item").set_index("item").sort_index()
    print(f"{GN[k]} sounds: temporal {q.temporal.min():.2f} to {q.temporal.max():.2f} Hz, spectral {q.spectral.min():.2f} to {q.spectral.max():.2f} cyc/oct; category agrees {bool((m.category.sort_index()==q.category).all())}; generator against table: {max(abs(q.temporal-y.tempMod).max(), abs(q.spectral-y.specMod).max()):.1e}")
keys = pd.Series({p: v[1] for p, v in snap.large.items() if p.startswith("sub-")}); print(f"imaging files {len(keys)} (360 BOLD, 60 T1 expected); files with the same MD5 as another: {int(keys.duplicated(keep=False).sum())}; sizes of BOLD {sorted({v[2] for p, v in snap.large.items() if p.endswith('_bold.nii')})} bytes")''',"sanity")
md(texts.IMG)
code('''
prepared = im.prepare(snap, trials, sounds); tp = prepared[0]; atlas = gs.Atlas(tp["lab"], tp["laba"], tp["names"]); spacing = S[::10]
t0 = time.time(); names, res = im.all_subjects(snap, trials, prepared, spacing); assert names == S
print(f"{len(res)} participants in {(time.time()-t0)/60:.1f} min; largest process {max(r['peak_gb'] for r in res):.1f} GB")
BE = np.stack([r.pop("beta") for r in res]); RS = np.stack([r.pop("rs") for r in res]); grp = gs.Group(tp["br"], np.isfinite(RS[:, 0, 0]), g)
rng = lambda k: "%.3g to %.3g" % (min(np.min(r[k]) for r in res), max(np.max(r[k]) for r in res))
for k, n in (("q", "correlation of the normalized T1 with the template"), ("nmi", "normalized mutual information of EPI and T1"), ("rot", "largest coregistration rotation (degrees)"), ("rho", "AR(1) coefficient"), ("nvox", "native gray-matter voxels"), ("sphere", "mean voxels per sphere (paper 90)")): print(f"  {n}: {rng(k)}")
print("  mean over participants of the voxels per sphere: %.1f" % np.mean([r["sphere"] for r in res]))
for m in ("complete", "54+"): _, M = grp.maps(RS[:, :, 0], m); print(f"  group mask {m}: {M.sum()} of {len(tp['br'])} template brain voxels")
_, MASK = grp.maps(RS[:, :, 0]); low = {n: np.mean(MASK[atlas.vol == k]) for k, n in atlas.names.items() if (atlas.vol == k).sum() > 20 and "Cereb" not in n and "Vermis" not in n}; print("  regions least covered by the complete mask:", {k: round(v, 2) for k, v in sorted(low.items(), key=lambda t: t[1])[:12]})
print("  coverage of Putamen_L %.2f, Putamen_R %.2f, Caudate_L %.2f, Caudate_R %.2f" % tuple(low[k] for k in ("Putamen_L", "Putamen_R", "Caudate_L", "Caudate_R")))''',"sanity")
code('''
# Clock check: the fit of auditory cortex to the sounds and of occipital cortex to the feedback, with the events shifted
shifts = np.arange(-7.5, 7.6, 2.5); T = np.zeros((2, 60, 6, len(shifts)))
for i, s in enumerate(S):
    for r, (_, e) in enumerate(trials[trials["sub"] == s].groupby("block")):
        for j, on in enumerate((e.onset.values, e.feedback.values)):
            for k, d in enumerate(shifts):
                X = np.c_[im.reg(np.maximum(on+d, 0)), np.ones(im.NT), im.dct()]; y = res[i]["roi"][r, j]; b = np.linalg.lstsq(X, y, rcond=None)[0]; e_ = y-X@b
                T[j, i, r, k] = b[0]/np.sqrt(e_@e_/(im.NT-X.shape[1])*np.linalg.inv(X.T@X)[0, 0])
for j, n in enumerate(("auditory cortex, sounds", "occipital cortex, feedback")): print(f"{n}: mean t by shift", dict(zip(shifts, T[j].mean((0, 1)).round(2))), f"; largest within one TR of 0 in {np.mean(abs(shifts[T[j].argmax(-1)])<=2.5):.0%} of 360 runs, and in {np.sum(abs(shifts[T[j].mean(1).argmax(-1)])<=2.5)} of 60 participants' means")''',"sanity")
md(texts.CLOCK)
md("## Problems found in the data\n\nEach cell loads what it needs and can be run after the first cell.")
for n,src,t in texts.FINDINGS: code(src,"finding-"+n); md(t)
md("## Behaviour")
code('''
def lme_row(name, Y):
    """The mixed model under both random-effects readings (O2)."""
    for sl in (False, True): o = bh.lme(Y, g, sl); print(f"  {name:<34s} {'intercept+slope' if sl else 'intercept':<16s}", "; ".join(f"{k} F({1 if k=='group' else 5},348) = {F:.3f}, p = {p:.3g}" for k, (F, p) in o.items()))
acc = {"a, no response as wrong": table("acc"), "b, answered trials only": table("acc", trials[trials.resp > 0])}
ok = trials[trials.resp > 0]; rt = {"a, all answered trials": table("rt", ok), "b, correct trials": table("rt", ok[ok.acc == 1])}
print("missing participant-by-block cells:", {k: int(np.isnan(v).sum()) for k, v in {**acc, **rt}.items()})''')
claim("fig1c-accuracy-increases",'''
for n, Y in acc.items():
    for k in (0, 1): t = stats.ttest_rel(Y[g == k, 5], Y[g == k, 0]); print(f"{n}: {GN[k]} block means {Y[g==k].mean(0).round(3)}, block 6 against 1 t(29) = {t.statistic:.2f}, p = {t.pvalue:.2g}, {int((Y[g==k,5]>Y[g==k,0]).sum())} of 30 higher")''')
claim("accuracy-main-effect-block",'''
for n, Y in acc.items(): print(n, "means of blocks 1 and 6", Y.mean(0)[[0, 5]].round(3)); lme_row("", Y)''')
claim("accuracy-no-group-difference",'''
for n, Y in acc.items(): print(n, "group means II %.3f, RB %.3f, difference %.3f" % (Y[g==0].mean(), Y[g==1].mean(), Y[g==0].mean()-Y[g==1].mean())); lme_row("", Y)
t = stats.ttest_ind(table("acc")[g == 0].mean(1), table("acc")[g == 1].mean(1)); print(f"variant, t-test on participants' means: t(58) = {t.statistic:.2f}, p = {t.pvalue:.3f}")''')
claim("rt-increases-over-blocks",'''
for n, Y in rt.items(): print(n, "block means", Y.mean(0).round(0), f"; block 6 minus 1: {Y[:,5].mean()-Y[:,0].mean():.0f} ms"); lme_row("", Y)
Y = table("rt"); print("not a reading of the claims file: trials without a response averaged in as RT 0", Y.mean(0).round(0), "; II %.0f, RB %.0f" % (Y[g==0].mean(), Y[g==1].mean())); lme_row("", Y)
print("trials without a response per block:", trials[trials.resp == 0].groupby("block").size().tolist())''')
claim("rt-rb-slower",'''
for n, Y in rt.items(): print(n, "II %.0f ms, RB %.0f ms" % (Y[g==0].mean(), Y[g==1].mean())); lme_row("", Y)
Y = rt["a, all answered trials"].mean(1); t = stats.ttest_ind(Y[g == 1], Y[g == 0]); print(f"variant, t-test on participants' means: t(58) = {t.statistic:.2f}, p = {t.pvalue:.3f}")''')
claim("rt-no-interaction",'''
for n, Y in rt.items(): print(n, "change of block 6 from block 1: II %.0f ms, RB %.0f ms" % tuple((Y[g==k,5]-Y[g==k,0]).mean() for k in (0, 1))); lme_row("", Y)''')
code('''
iu = np.triu_indices(40, 1); RDM = {(k, n): bh.perceptual_rdm(sounds[k], n == "log") for k in (0, 1) for n in ("log", "raw")}
def brsa(n, drop=True):
    R = np.zeros((60, 6)); used = 0
    for i, s in enumerate(S):
        for b, e in trials[trials["sub"] == s].groupby("block"):
            r = e.sort_values("item").resp.values; d = (r[iu[0]] != r[iu[1]]).astype(float); q = (r[iu[0]] > 0) & (r[iu[1]] > 0) if drop else np.ones(780, bool); used += q.sum(); R[i, b-1] = stats.spearmanr(d[q], RDM[g[i], n][q])[0]
    return R, used/(360*780)
B = {"log": brsa("log"), "raw": brsa("raw"), "log, no response as a fifth answer": brsa("log", False)}; print("pairs used:", {k: f"{v[1]:.1%}" for k, v in B.items()})''')
claim("brsa-increases-over-blocks",'''
for n, (Y, _) in B.items(): print(f"RDM {n}: II {Y[g==0].mean(0).round(3)}, RB {Y[g==1].mean(0).round(3)}"); lme_row("correlation (a)", Y); lme_row("Fisher z (b)", np.arctanh(Y))''')
claim("brsa-no-group-difference",'''
for n, (Y, _) in B.items(): print(f"RDM {n}: mean II {Y[g==0].mean():.3f}, RB {Y[g==1].mean():.3f}"); lme_row("correlation (a)", Y); lme_row("Fisher z (b)", np.arctanh(Y))''')
claim("rdm-ii-rb-correlation",'''
p, q = (sounds[k][["x", "y"]].values-.505 for k in (0, 1)); U, _, V = np.linalg.svd(q.T @ p); R = U @ V; print(f"sounds paired by item number: the II set is the RB set turned by {abs(np.degrees(np.arctan2(R[0,1], R[0,0]))):.1f} degrees on the normalized space, largest residual {abs(q@R-p).max():.3f}")
for n in ("log", "raw"): print(f"RDM on {n} frequencies: Pearson {stats.pearsonr(RDM[0,n], RDM[1,n])[0]:.4f}, Spearman {stats.spearmanr(RDM[0,n], RDM[1,n])[0]:.4f} over 780 pairs")''')
md("### Strategy models\n\n"+texts.STRAT)
code('''
t0 = time.time(); blocks = [(i, b, e) for i, s in enumerate(S) for b, e in trials[(trials["sub"] == s) & (trials.resp > 0)].groupby("block")]
def fits(stretch): return Parallel(4)(delayed(bh.fit_block)(sounds[g[i]].x[e.item].values, sounds[g[i]].y[e.item].values, e.resp.values.astype(np.int64), g[i], stretch) for i, _, e in blocks)
F = {"normalized": fits(1.), "log": fits(bh.STRETCH)}; who = np.array([g[i] for i, _, _ in blocks]); print(f"{len(blocks)} learner-by-block fits in each space, {min(len(e) for *_, e in blocks)} to {max(len(e) for *_, e in blocks)} answered trials each; {(time.time()-t0)/60:.1f} min")
STRAT = {(sp, lg): np.array([bh.strategy(f, lg)[0] for f in F[sp]]) for sp in F for lg in (False, True)}
fit = snap.excel("derivatives/bound_modeling/4cat_fitsummary.xlsx"); fit = fit.sort_values(["Sub", "Block"]); dep = fit.ModelType.map({"Information Integration": "II", "Rule Based": "RB", "Random Responder": "random"}).values
count = lambda c, k: [int((c[who == k] == n).sum()) for n in ("II", "RB", "random")]
label = lambda sp, lg: f"{sp} space, {'models of the legend' if lg else 'all models'}"
print("agreement of the winning class with the deposited fits:", {label(*k): f"{np.mean(v == dep):.0%}" for k, v in STRAT.items()})
print("winning models, normalized space, all models:"); print(pd.crosstab(np.array(GN)[who], np.array([bh.strategy(f)[1][:4] if f and bh.strategy(f)[1].startswith("CC*") else bh.strategy(f)[1][:5] for f in F["normalized"]])).to_string())
def strategies(k):
    for key, c in {**STRAT, "dep": dep}.items():
        n = count(c, k); x2 = stats.chisquare(n); print(f"{GN[k]} learners, {'the deposited fits (reference)' if key == 'dep' else label(*key):<42s} II {n[0]}, RB {n[1]}, random {n[2]}: chi-square {x2.statistic:.3f}, p = {x2.pvalue:.2g}")''')
claim("fig3a-ii-learners-use-ii-strategies","strategies(0)")
claim("fig3a-rb-learners-use-rb-strategies","strategies(1)")
claim("fig3a-strategy-group-difference",'''
for key, c in {**STRAT, "dep": dep}.items(): print(f"{'the deposited fits (reference)' if key == 'dep' else label(*key):<42s}", "; ".join(f"{k} b = {b:.3f}, SE {se:.3f}, p = {p:.2g}" for k, (b, se, p) in bh.multinomial([count(c, 0), count(c, 1)]).items()))''')
md("## Head motion and intensity")
claim("outlier-scans",'''
for c, cn in (("scan", "scan to scan"), ("ref", "from the first scan")):
    for sp in ("run", "all runs"):
        P = []
        for r in res: a = r["gl"]; z = (a-a.mean(1, keepdims=True))/a.std(1, ddof=1, keepdims=True) if sp == "run" else (a-a.mean())/a.std(ddof=1); P.append(100*((abs(z) > 3) | (r["comp"][c] > 1)).mean())
        P = np.array(P); t = stats.ttest_ind(P[g == 0], P[g == 1]); print(f"movement {cn}, intensity within {sp}: all {P.mean():.2f} (SD {P.std(ddof=1):.2f}), II {P[g==0].mean():.2f}, RB {P[g==1].mean():.2f} %; t(58) = {t.statistic:.2f}, p = {t.pvalue:.2f}; range {P.min():.2f} to {P.max():.2f}")''')
md("## Feedback and sound activation\n\n"+texts.UNI)
code('''
P2 = (.005, .001); MASKS = ("complete", "54+"); lin6, w5 = np.arange(6)-2.5, np.arange(5)-2.
feedback = {"regressor for no response": (BE[:, :, 1]+BE[:, :, 2])/2, "no response unmodelled": (BE[:, :, 4]+BE[:, :, 5])/2}
valence = {"regressor for no response": BE[:, :, 1]-BE[:, :, 2], "no response unmodelled": BE[:, :, 4]-BE[:, :, 5]}; sound = BE[:, :, 0]
print("participant-by-block cells without a correct or an incorrect trial:", int(np.isnan(valence["regressor for no response"]).all(-1).sum()))
def per_group(Ys, key, groups=(0, 1)):
    for m in MASKS:
        for n, Y in Ys.items():
            X, M = grp.maps(np.nanmean(Y, 1), m)
            for k in groups:
                O = gs.OneSample(X[g == k], M)
                for p in P2: atlas.line(f"{GN[k]} p {p}, {m} mask, {n}", O.clusters(O.stat, "T", 0, p), key)
def two_sample(Ys):
    for m in MASKS:
        for n, Y in Ys.items():
            X, M = grp.maps(np.nanmean(Y, 1), m); O = gs.OneSample(X, M, g); print(f"{m} mask, {n}: largest |t| {abs(O.stat).max():.2f}, critical extents {[O.kcrit('T', 0, p, .05) for p in P2]} voxels")
            for p in P2:
                for s, d in ((1, "II > RB"), (-1, "RB > II")): c = O.clusters(s*O.stat, "T", 0, p, 1.1); print(f"  p {p}, {d}: {sum(q['p'] < .05 for q in c)} surviving clusters; largest cluster {c[0]['k'] if c else 0} voxels, p = {min([q['p'] for q in c], default=1):.3f}")''')
claim("figs4a-feedback-activation",'per_group(feedback, "figs4a")')
claim("feedback-no-group-difference",'''
two_sample(feedback); FP = [n for r in (*gs.IFG, "Frontal_Mid_2", "Parietal_Inf") for n in (atlas.num[r+"_L"], atlas.num[r+"_R"])]
X, M = grp.maps(feedback["regressor for no response"].mean(1)); q = np.isin(atlas.vol[M], FP); print("active voxels at p < 0.001 in the frontoparietal regions, and in all gray matter:", {GN[k]: (int((gs.OneSample(X[g==k], M).stat[q] > stats.t.isf(.001, 29)).sum()), int((gs.OneSample(X[g==k], M).stat > stats.t.isf(.001, 29)).sum())) for k in (0, 1)})''')
claim("figs4b-feedback-valence-striatum",'per_group(valence, "figs4b")')
claim("feedback-valence-no-group-difference",'two_sample(valence)')
claim("fig3b-feedback-group-by-block",'''
D, _, head = snap.brain_map("Fig. 3B_Feedback_group-by-block_Interaction"); print("deposited map:", head, "; F(1,290) at p 0.005 is %.3f; its voxels: %d" % (stats.f.isf(.005, 1, 290), (D > 0).sum()))
for Ys, nm in ((feedback, "feedback"), (valence, "correct-incorrect")):
    for n, Y in Ys.items():
        for m in MASKS if n[:3] == "reg" else MASKS[:1]:
            X, M = grp.maps(Y, m); X = np.where(np.isfinite(X), X, np.nanmean(X, 1, keepdims=True)); print(f"{nm}, {n}, {m} mask")
            for sf in (True, False):
                A = gs.Factorial(X, g, M, sf); L = A.line("inter", lin6)[0]
                for p in P2:
                    atlas.line(f"{'subject factor' if sf else 'no subject factor'}, F(5), p {p}", A.clusters(A.omni("inter"), "F", 5, p), "fig3b"); atlas.line(f"{'subject factor' if sf else 'no subject factor'}, linear F(1), p {p}", A.clusters(L, "F", 1, p), "fig3b")
                if sf: print(f"  mean linear interaction F inside the deposited clusters {L[D[M] > 0].mean():.2f}, elsewhere {L[D[M] == 0].mean():.2f}")''')
md("### Regions of interest\n\n"+texts.ROI)
code('''
ROI = {"STG": ["Temporal_Sup"], "IPL": ["Parietal_Inf"], "PreCG": ["Precentral"], "IFG": gs.IFG, "putamen": ["Putamen"], "caudate": ["Caudate"]}
flat = atlas.flat[tp["br"]]; roi_mean = lambda Y, parts: np.nanmean(Y[:, :, np.isin(flat, atlas.nums(parts))], 2)
RT = {}
for n, Y in feedback.items():
    for ifg in (3, 2):
        V = {k: roi_mean(Y, v[:ifg] if k == "IFG" else v) for k, v in ROI.items()}
        for model in ("mixed model", "cells only"):
            A = {k: bh.lme(v, g) if model == "mixed model" else gs.roi_anova(v, g, False) for k, v in V.items()}; p = np.array([[a[e][1] for e in ("group", "block", "inter")] for a in A.values()]); RT[n, ifg, model] = (V, A, dict(zip(V, gs.fdr(p))))
def roi_table(e, regions):
    j = ("group", "block", "inter").index(e)
    for (n, ifg, model), (V, A, q) in RT.items(): print(f"{model}, {n}, IFG of {ifg} parts:", "; ".join(f"{k} F {A[k][e][0]:.2f}, p {A[k][e][1]:.3f}, q {q[k][j]:.3f}" for k in regions))
MAIN = ("regressor for no response", 3, "mixed model")''')
claim("fig3c-roi-main-effect-block",'''
roi_table("block", ["STG", "IPL", "PreCG"])
for n in feedback: V = RT[n, 3, "mixed model"][0]; print(n, "; ".join(f"{k} blocks 1 and 6: all {V[k].mean(0)[0]:.2f} to {V[k].mean(0)[5]:.2f}, II {V[k][g==0].mean(0)[0]:.2f} to {V[k][g==0].mean(0)[5]:.2f}, RB {V[k][g==1].mean(0)[0]:.2f} to {V[k][g==1].mean(0)[5]:.2f}" for k in ("STG", "IPL", "PreCG")))''')
claim("fig3c-roi-interaction",'roi_table("inter", ["caudate", "putamen", "IFG", "IPL", "PreCG"])')
claim("fig3c-roi-no-group-effect",'roi_table("group", list(ROI))\nprint("smallest uncorrected p by model:", {k: round(min(a["group"][1] for a in v[1].values()), 3) for k, v in RT.items()})')
claim("fig3c-direction-of-change",'''
for n in feedback:
    for ifg in (3, 2):
        V = RT[n, ifg, "mixed model"][0]
        for k in ("caudate", "putamen", "IFG", "IPL"):
            o = []
            for nm, f in (("6 minus 1", lambda y: y[:, 5]-y[:, 0]), ("slope", lambda y: y@lin6/(lin6@lin6))):
                for a in (1, 0): d = f(V[k])[g == a]; o.append(f"{nm} {GN[a]} {d.mean():+.3f} (p {stats.ttest_1samp(d, 0).pvalue:.3f})")
            print(f"{n}, IFG {ifg} parts, {k:<8s}", ", ".join(o))
fig, ax = plt.subplots(1, 6, figsize=(15, 2.6), sharex=True); V = RT[MAIN][0]
for a, (k, y) in zip(ax, V.items()):
    for q, c in ((0, "#0072B2"), (1, "#D55E00")): a.errorbar(range(1, 7), y[g==q].mean(0), y[g==q].std(0, ddof=1)/30**.5, color=c, marker="o", ms=4, label=GN[q])
    a.set(title=k, xlabel="block")
ax[0].set_ylabel("feedback, % signal"); ax[0].legend(frameon=False); fig.tight_layout(); plt.show(); print("plotted means range", {k: (round(min(y[g==q].mean(0).min() for q in (0, 1)), 2), round(max(y[g==q].mean(0).max() for q in (0, 1)), 2)) for k, y in V.items()})''')
claim("figs5a-sound-activation-ii",'per_group({"sound": sound}, "figs5a", (0,))')
code('''
def decrease(k, key):
    """Main effect of block on the sound estimates of group k; the overlap must fall from block 1 to block 6."""
    for m in MASKS:
        X, M = grp.maps(sound, m)
        for sf in (True, False):
            A = gs.OneGroup(X[g == k], M, sf); f = A.n*((A.M-A.M.mean(0))**2).sum(0)/5/A.ms; fall = gs.volume(A.M[0]-A.M[5], M); tl = -A.t(lin6)
            for p in P2:
                for nm, st, df in (("F(5)", f, 5), ("falling line F(1)", tl**2*(tl > 0), 1)):
                    c = A.clusters(st, "F", df, p); atlas.line(f"{m}, {'subject factor' if sf else 'no subject factor'}, {nm}, p {p}", c, key, fall)
                    if m == "complete" and sf and p == .005: atlas.table(c, 8)''')
claim("figs5b-sound-activation-decreases-ii",'decrease(0, "figs5b")')
claim("figs5cd-sound-activation-rb",'per_group({"sound": sound}, "figs5a", (1,)); print("decrease over blocks"); decrease(1, "figs5d")')
claim("sound-activation-no-group-difference",'''
for m in MASKS:
    X, M = grp.maps(sound, m)
    for sf in (True, False):
        A = gs.Factorial(X, g, M, sf); G, d = A.group(); d = gs.volume(d, M)
        for p in P2:
            c = A.clusters(G, "F", 1, p); print(f"{m} mask, {'subject factor' if sf else 'no subject factor'}, p {p}: group effect {len(c)} clusters ({sum(d[q['peak']] < 0 for q in c)} with RB higher), {[q['k'] for q in c][:6]} voxels; interaction F(5) {len(A.clusters(A.omni('inter'), 'F', 5, p))}, linear {len(A.clusters(A.line('inter', lin6)[0], 'F', 1, p))} clusters")
            if m == "complete" and p == .005: atlas.table(c)
print("variant, two-sample t-test on participants' means (error between participants)"); two_sample({"sound": sound})''')
md("## Neural representation of perceptual distance\n\n"+texts.RSA)
code('''
RDMS = ("log", "raw"); deposited = {k: snap.brain_map(f"Fig. 4A_stRSA_{k}") for k in ("main_effect_of_block", "main_effect_of_group", "group_by_block_interaction")}
for k, (D, _, h) in deposited.items(): print(f"deposited {k}: {h}; F(1,232) at p 0.005 is {stats.f.isf(.005, 1, 232):.3f}; {(D>0).sum()} voxels")
FA = {}
for m in MASKS:
    for i, n in enumerate(RDMS):
        X, M = grp.maps(RS[:, :, i], m); FA[m, n] = (X, M, {sf: gs.Factorial(X, g, M, sf) for sf in (True, False)})
A = FA["complete", "log"][2][True]; print(f"smoothness {A.fw.round(2)} voxels; extent for cluster FWER 0.05 at p 0.005: F(1,232) {A.kcrit('F', 1, .005)} voxels, F(4,232) {A.kcrit('F', 4, .005)}")
G = A.group()[0]; M = FA["complete", "log"][1]; print("correlation over voxels of the group-effect F with the deposited map, inside it: %.2f over %d voxels" % (np.corrcoef(G[deposited["main_effect_of_group"][0][M] > 0], deposited["main_effect_of_group"][0][M][deposited["main_effect_of_group"][0][M] > 0])[0, 1], (deposited["main_effect_of_group"][0][M] > 0).sum()))
def rsa_effect(what, key, extent, sign=False):
    for (m, n), (X, M, two) in FA.items():
        for sf, A in two.items():
            up = gs.volume(A.group()[1], M) if sign else None
            for p in P2:
                tests = (("F(1)", A.group()[0], 1),) if what == "group" else (("F(4)", A.omni(what), 4), ("linear F(1)", A.line(what, w5)[0], 1))
                for nm, st, df in tests: atlas.line(f"{n} RDM, {m}, {'subject factor' if sf else 'no subject'}, {nm}, p {p}", A.clusters(st, "F", df, p), key, up)
        A = two[True]; st = A.group()[0] if what == "group" else A.line(what, w5)[0]; c = A.clusters(st, "F", 1, .005, extent=extent); atlas.line(f"  {n} RDM, {m}, F(1) at the deposited extent {extent}", c, key, gs.volume(A.group()[1], M) if sign else None)
        if m == "complete" and n == "log": atlas.table(c)''')
claim("fig4a-rsa-main-effect-block",'rsa_effect("block", "block", 60)')
claim("fig4a-rsa-main-effect-group",'''
rsa_effect("group", "group", 60, True)
for i, n in enumerate(RDMS):
    X, M = grp.maps(RS[:, :, i].mean(1)); O = gs.OneSample(X, M, g)
    for p in P2: print(f"variant, two-sample t-test on participants' means, {n} RDM, p {p}: clusters", [(q["k"], round(q["p"], 3), atlas.name(q)) for q in O.clusters(O.stat, "T", 0, p)])
print("mean fit in the two regions:", {r: {GN[k]: round(float(np.nanmean(RS[g == k][:, :, 0][..., np.isin(flat, atlas.regions("group")[r])])), 4) for k in (0, 1)} for r in ("L.PreCG", "L.IPL")})''')
claim("fig4a-rsa-interaction",'''
rsa_effect("inter", "inter", 80)
D = deposited["group_by_block_interaction"][0]; X, M, two = FA["complete", "log"]; A = two[True]; L = A.line("inter", w5)[0]; print(f"mean linear interaction F inside the deposited clusters {L[D[M] > 0].mean():.2f}, elsewhere {L[D[M] == 0].mean():.2f}")
xyz = im.GX3.reshape(im.GSH+(3,)); v = gs.volume(L, M)
for k, p in im.PEAKS.items(): r = np.isin(atlas.vol, atlas.regions("inter")[k]) & M; q = np.unravel_index(np.argmax(np.where(r, v, -1)), v.shape); print(f"{k}: largest F in the region {v[q]:.2f} (p = {stats.f.sf(v[q], 1, 232):.2g}, uncorrected) at {xyz[q].astype(int)}, {np.linalg.norm(xyz[q]-p):.0f} mm from the paper's peak")''')
code('''
FIT = {}   # participants x windows, Fisher z, by reading (O10), region source, region and RDM
for (src, r), m in tp["regions"].items():
    q = m.ravel()[tp["br"]]
    for i, n in enumerate(RDMS): FIT["b, one RDM per region", src, r, n] = np.stack([x["fit"][src, r][:, i] for x in res]); FIT["a, mean over spheres", src, r, n] = np.nanmean(RS[:, :, i][..., q], 2)
    print(f"{src} {r}: {m.sum()} voxels, centre {xyz[m].mean(0).round(0)}; participants with a fit {int(np.isfinite(FIT['b, one RDM per region', src, r, 'log']).all(1).sum())}")
VAR = [(o, src, n) for o in ("b, one RDM per region", "a, mean over spheres") for src in ("dep", "sph") for n in RDMS]; SRC = {"dep": "deposited clusters", "sph": "9 mm spheres"}''')
claim("fig4b-rsa-profiles",'''
for o, src, n in VAR:
    for r in im.PEAKS:
        y = FIT[o, src, r, n]; s = y@w5/10; print(f"({o}) {SRC[src]}, {n} RDM, {r}: slope II {s[g==0].mean():+.4f}, RB {s[g==1].mean():+.4f} (group difference p = {stats.ttest_ind(s[g==0], s[g==1]).pvalue:.3f}); II {y[g==0].mean(0).round(3)}, RB {y[g==1].mean(0).round(3)}")''')
claim("rsa-slope-ii-faster",'''
for m in MASKS:
    for i, n in enumerate(RDMS):
        X, M = grp.maps(RS[:, :, i], m); O = gs.OneSample(np.tensordot(X, w5/10, (1, 0)), M, g)
        for p in P2: atlas.line(f"{n} RDM, {m} mask, II > RB, p {p}", O.clusters(O.stat, "T", 0, p), "slope")
        c = O.clusters(O.stat, "T", 0, .005, extent=20); atlas.line(f"  uncorrected, 20 voxels or more", c, "slope"); print(f"    extent needed {O.kcrit('T', 0, .005)} voxels")
        if m == "complete": atlas.table(c)''')
code('''
ACC = table("acc")
def correlations(k):
    for o, src, n in VAR:
        for an in ("same blocks", "all blocks"):
            for cn, f in (("Pearson", stats.pearsonr), ("Spearman", stats.spearmanr)):
                t = []
                for r in im.PEAKS: t.append(r+" "+", ".join("%+.3f (p %.3f)" % tuple(f(FIT[o, src, r, n][g == k, w], (ACC[g == k][:, w:w+2] if an == "same blocks" else ACC[g == k]).mean(1))) for w in (0, 2, 4)))
                print(f"({o[0]}) {src}, {n} RDM, {an}, {cn}: "+"; ".join(t))
print("Each region: blocks 1-2, 3-4, 5-6. (b) one RDM per region, (a) mean over spheres; dep: deposited clusters, sph: 9 mm spheres.")''')
claim("fig4c-ii-brain-behaviour",'correlations(0)')
claim("fig4c-ii-correlation-grows",'''
for o, src, n in VAR:
    for an in ("same blocks", "all blocks"):
        a = lambda w: (ACC[g == 0][:, w:w+2] if an == "same blocks" else ACC[g == 0]).mean(1); t = []
        for r in im.PEAKS: y = FIT[o, src, r, n][g == 0]; t.append(f"{r} Pearson {stats.pearsonr(y[:,0], a(0))[0]:+.3f} to {stats.pearsonr(y[:,4], a(4))[0]:+.3f}, Spearman {stats.spearmanr(y[:,0], a(0))[0]:+.3f} to {stats.spearmanr(y[:,4], a(4))[0]:+.3f}")
        print(f"({o[0]}) {src}, {n} RDM, {an}, blocks 1-2 to 5-6: "+"; ".join(t))''')
claim("fig4c-rb-no-brain-behaviour",'correlations(1)')
md("### Weighted patterns over training\n\n"+texts.PAT)
code('''
II_UP, RB_UP = np.array([-.07, 0, .02, .02, .03]), np.array([-.07, -.02, .01, .03, .05])   # Methods, stRSA, last paragraph
HUMP = {"v1": np.array([-.8, .2, 1.2, .2, -.8]), "v2": np.array([-.8, 1.2, .4, 0, -.8]), "v3": np.array([-.8, 0, .4, 1.2, -.8])}
ONE = {(m, n, k, sf): gs.OneGroup(X[g == k], M, sf) for (m, n), (X, M, _) in FA.items() for k in (0, 1) for sf in (False, True)}
def pattern(k, w, key=None, extent=60, p_all=P2):
    for m, n in FA:
        for nm, A, st in (("one group", ONE[m, n, k, False], None), ("one group, subject factor", ONE[m, n, k, True], None), ("two groups", FA[m, n][2][False], k), ("two groups, subject factor", FA[m, n][2][True], k)):
            t = A.t(w) if st is None else A.one(k, w)
            for p in p_all: atlas.line(f"{n} RDM, {m}, {nm}, p {p}", A.clusters(t, "T", 0, p), key)
            if nm == "one group":
                c = A.clusters(t, "T", 0, .005, extent=extent); atlas.line(f"  same, at the deposited extent {extent}", c, key)
                if m == "complete" and n == "log": print(f"    extent needed for FWER 0.05: {A.kcrit('T', 0, .005)} voxels; largest t {t.max():.2f}"); atlas.table(c)
for f in ("Fig. 5A_stRSA_II_increasing_effect", "Fig. 6A_stRSA_RB_decreasing_effect", "Fig. 6B_stRSA_RB_Inverted-U_v1", "Fig. 6C_stRSA_RB_increasing_effect"):
    D, _, h = snap.brain_map(f); lab, n = ndi.label(D > 0, gs.G18); print(f"deposited {f}: {h}; clusters {sorted(np.bincount(lab.ravel())[1:].tolist())[::-1]}")
print(f"t(145) at p 0.005 is {stats.t.isf(.005, 145):.3f}")''')
claim("fig5a-ii-increasing",'pattern(0, II_UP, "fig5a", 80, (.005,))')
claim("fig5a-ii-no-other-pattern",'''
for nm, w in (("decreasing", -II_UP), *((f"inverted-U {k}", w) for k, w in HUMP.items())): print(nm, w); pattern(0, w, None, 80, (.005,))''')
claim("fig6a-rb-decreasing",'pattern(1, -RB_UP, "fig6a")')
claim("fig6b-rb-inverted-u",'''
pattern(1, HUMP["v1"], "fig6b")
for v in ("v2", "v3"): print("variant", v, HUMP[v]); pattern(1, HUMP[v], "fig6b", 60, (.005,))''')
claim("fig6c-rb-increasing",'pattern(1, RB_UP, "fig6c")\nprint(f"notebook time {(time.time()-started)/60:.0f} min")')
md(texts.summary(C))
nb=nf.v4.new_notebook(cells=cells); nb.metadata["kernelspec"]={"display_name":"Python 3","language":"python","name":"python3"}
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
nf.write(nb,"reproduce_feng_2021.ipynb"); print(len(cells))
E
cat > $TMPDIR/texts.py <<'E'
import collections
R=collections.defaultdict(lambda:("reproduced","TODO"))
HEADER=IMG=CLOCK=STRAT=UNI=ROI=RSA=PAT="TODO"
FINDINGS=[("rt-zero",'''
z = trials[trials.resp == 0]; print(len(z), "trials without a response; stim.RT", z.rt.unique(), "; stim.ACC", z.acc.unique()); print(snap.small["task-categorization_events.json"].decode().partition('"stim.ACC"')[2])
d = table("rt"); print("mean RT, blocks 1 and 6, with the zeros: %.0f and %.0f ms; without: %.0f and %.0f ms" % (*d.mean(0)[[0, 5]], *table("rt", trials[trials.resp > 0]).mean(0)[[0, 5]]))''',"T"),
("rdm-raw",'''
for k, n in enumerate(("II", "RB")):
    D = sio.loadmat(io.BytesIO(snap.read(f"derivatives/RDM/RDM_{n}.mat")))["DSM"][np.triu_indices(40, 1)]
    for log in (False, True): d = bh.perceptual_rdm(sounds[k], log); print(f"RDM_{n}.mat against the distance on {'log' if log else 'raw'} frequencies: largest difference {abs(D-d).max():.2g}, correlation {np.corrcoef(D, d)[0, 1]:.4f}")''',"T"),
("slice-spacing",'''
import nibabel as nib
h = nib.Nifti1Image.from_bytes(snap.read("sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_bold.nii")).header; print("header voxel size", h.get_zooms(), "mm; shape", h.get_data_shape(), "; paper: 3.5 mm slices with a 1.1 mm gap, a spacing of 4.6 mm"); print("sidecar keys:", [k for k in ("SliceThickness", "SpacingBetweenSlices") if k in snap.small["task-categorization_bold.json"].decode()])
print("slice spacing that best fits the T1, as a multiple of the header's 3.5 mm (4.6 mm would be 1.31):", {s: round(float(res[S.index(s)]["zfit"]), 2) for s in spacing})''',"T"),
("durations",'''
e = pd.read_csv(io.BytesIO(snap.small["sub-01/ses-01/func/sub-01_ses-01_task-categorization_run-01_events.tsv"]), sep="\\t"); print("durations in sub-01 run 1:", e.duration.unique(), "; files where every duration is 0:", sum((pd.read_csv(io.BytesIO(b), sep="\\t").duration == 0).all() for p, b in snap.small.items() if p.endswith("_events.tsv")), "of 360")''',"T"),
("participants",'''
print("participants.tsv in the snapshot:", "participants.tsv" in snap.small or "participants.tsv" in snap.large, "; README names Participant_info:", b"Participant_info" in snap.small["README"]); print(snap.excel("sourcedata/Participant_info.xlsx").head(3).to_string())''',"T"),
("duplicate-folders",'''
a = {p.partition("/")[2]: v[1] for p, v in snap.large.items() if p.startswith("derivatives/")}; b = {p.partition("/")[2]: v[1] for p, v in snap.large.items() if p.startswith("metadata/")}; print(len(a), "files in derivatives/,", len(b), "in metadata/; same path and MD5:", sum(a.get(p) == v for p, v in b.items()))''',"T")]
def summary(C): return "## Summary\n\nTODO"
E
$TMPDIR/v/bin/python $TMPDIR/build.py
cat > $TMPDIR/harness.py <<'E'
import sys,os,pickle,nbformat,time,io,contextlib; sys.path.insert(0,os.getcwd()); D=os.environ["TMPDIR"]
import matplotlib; matplotlib.use("Agg"); import numpy as np, imaging as im, behaviour as bh, joblib
def fake(snap,trials,prepared,spacing=(),jobs=4):
    S=list(prepared[2]); Q=pickle.load(open(D+"/dev/Q.pkl","rb")); Za,Zb,_=pickle.load(open(D+"/dev/roi.pkl","rb")); G=np.load(D+"/dev/G.npz"); assert (G["br"]==prepared[0]["br"]).all(); BE,RS=G["BE"],G["RS"]
    z=dict(zip(*[pickle.load(open(D+"/t6.pkl","rb"))[0],[r["zfit"] for r in pickle.load(open(D+"/t6.pkl","rb"))[1]]]))
    return S,[dict(beta=BE[i],rs=RS[i],fit={k:v[i] for k,v in Zb.items()},gl=Q[s]["gl"],comp=Q[s]["comp"],rot=np.abs(Q[s]["cx"][3:6]).max(),rho=Q[s]["rho"],q=Q[s]["q"],nmi=Q[s]["nmi"],zfit=z.get(s,np.nan),sphere=Q[s]["size"],nvox=Q[s]["nv"],roi=Q[s]["roi"],peak_gb=1.4) for i,s in enumerate(S)]
im.all_subjects=fake
FP=D+"/fits2.pkl"; real=joblib.Parallel
class P:   # reuse the strategy fits of the first pass
    n=0
    def __init__(s,j): s.j=j
    def __call__(s,gen):
        P.n+=1; f=f"{FP}.{P.n}"
        if os.path.exists(f): return pickle.load(open(f,"rb"))
        r=real(s.j)(gen); pickle.dump(r,open(f,"wb")); return r
joblib.Parallel=P
nb=nbformat.read("reproduce_feng_2021.ipynb",4); ns={}; o=open(D+"/dry.txt","w")
for c in nb.cells:
    if c.cell_type!="code": continue
    b=io.StringIO(); t=time.time()
    try:
        with contextlib.redirect_stdout(b): exec(compile(c.source,"cell","exec"),ns)
    except Exception as e: import traceback; b.write("\nERROR "+traceback.format_exc()); print("ERR",c.metadata.get("tags"),repr(e))
    o.write(f"\n#### {c.metadata.get('tags')} {time.time()-t:.1f}s\n{b.getvalue()}"); o.flush()
E
date -u; time $TMPDIR/v/bin/python $TMPDIR/harness.py; date -u; wc $TMPDIR/dry.txt
```

**Agent calls Bash**

```bash
curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds003764\"){snapshots{tag created}}}"}'; python3 -c "
import pickle,os;s=pickle.load(open(os.environ['TMPDIR']+'/small.pkl','rb'));print(s['CHANGES'].decode()); print(s['README'].decode()[1400:5000])"
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/build.py", line 1, in <module>
    import nbformat as nf, yaml, sys, os, json
ModuleNotFoundError: No module named 'nbformat'
Thu Dec 31 18:14:37 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/harness.py", line 1, in <module>
    import sys,os,pickle,nbformat,time,io,contextlib; sys.path.insert(0,os.getcwd()); D=os.environ["TMPDIR"]
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'nbformat'

real	0m0.103s
user	0m0.066s
sys	0m0.038s
Thu Dec 31 18:14:37 UTC 2026
wc: /tmp/claude-1001/dry.txt: No such file or directory
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
uv pip install -q --python $TMPDIR/v/bin/python nbformat pyyaml && $TMPDIR/v/bin/python $TMPDIR/build.py && time $TMPDIR/v/bin/python $TMPDIR/harness.py; date -u; wc $TMPDIR/dry.txt; grep -n "ERROR" -A25 $TMPDIR/dry.txt | head -60
```

**Agent calls Bash**

```bash
cat > entry.yaml <<'E'
schema_version: 1
name: feng-2021
type: reproduction
title: Neural dynamics of learning rule-based and information-integration sound categories (Feng et al. 2021)
description: Tests the findings of Feng, Gan, Yi, Ell, Roark, Wang, Wong and Chandrasekaran (2021) on OpenNeuro
  ds003764, fMRI of 60 adults learning four sound categories over six training blocks, half with a rule-based and
  half with an information-integration structure. It tests accuracy, response time and learning strategies, feedback
  and sound activation, and the searchlight similarity analysis of perceptual distance, from the raw images.
license: Apache-2.0
notebooks:
- path: reproduce_feng_2021.ipynb
  title: Reproducing Feng et al. (2021) from OpenNeuro ds003764
  runtime_minutes: 50
helpers:
- behaviour.py
- ds003764.py
- groupstats.py
- imaging.py
related:
- id: openneuro:ds003764/1.0.5
  relation: uses_data
- id: doi:10.1016/j.neuroimage.2021.118565
  relation: reproduces
E
printf '%s\n' joblib matplotlib nibabel numba numpy openpyxl pandas scipy > requirements.in
cd ../.. && python tools/entry.py lock entries/feng-2021; date -u; grep -E "^(numba|numpy|scipy|pandas|nibabel)==" entries/feng-2021/requirements.lock.txt; $TMPDIR/v/bin/python -c "import numba,numpy,scipy,pandas;print(numba.__version__,numpy.__version__,scipy.__version__,pandas.__version__)"
```

```
156

real	12m49.576s
user	35m48.296s
sys	0m53.466s
Thu Dec 31 18:27:36 UTC 2026
  1069  16477 102847 /tmp/claude-1001/dry.txt
```

```
wrote feng-2021/requirements.lock.txt (Python 3.13, with hashes)
Thu Dec 31 18:27:38 UTC 2026
nibabel==5.5.0 \
numba==0.68.1 \
numpy==2.5.5 \
pandas==3.1.2 \
scipy==1.18.1 \
0.68.1 2.3.5 1.15.3 3.1.2
```

**Agent**

No errors. The estimate for the real notebook is about 45 minutes. I'll hold numpy and scipy to the series I developed on, re-lock, and read the dry output.

**Agent calls Bash**

```bash
sed -i 's/^numpy$/numpy<2.4/; s/^scipy$/scipy<1.16/' entries/feng-2021/requirements.in; python tools/entry.py lock entries/feng-2021; grep -E "^(numba|numpy|scipy|pandas|joblib)==" entries/feng-2021/requirements.lock.txt; grep -n "^####" $TMPDIR/dry.txt; sed -n 1,235p $TMPDIR/dry.txt | cut -c1-900
```

```
wrote feng-2021/requirements.lock.txt (Python 3.13, with hashes)
joblib==1.6.0 \
numba==0.68.1 \
numpy==2.3.5 \
pandas==3.1.2 \
scipy==1.15.3 \
2:#### None 5.6s
5:#### ['sanity'] 4.9s
20:#### ['sanity'] 5.9s
34:#### ['sanity'] 4.7s
38:#### ['finding-rt-zero'] 0.0s
57:#### ['finding-rdm-raw'] 0.5s
63:#### ['finding-slice-spacing'] 1.3s
68:#### ['finding-durations'] 0.7s
71:#### ['finding-participants'] 0.2s
78:#### ['finding-duplicate-folders'] 0.0s
81:#### None 0.0s
84:#### ['claim:fig1c-accuracy-increases'] 0.0s
90:#### ['claim:accuracy-main-effect-block'] 7.0s
98:#### ['claim:accuracy-no-group-difference'] 7.1s
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 235,640p $TMPDIR/dry.txt | cut -c1-520 | grep -v "p 0.001.*54+"
```

**Agent calls Bash**

```bash
sed -n 641,1069p $TMPDIR/dry.txt | cut -c1-420 | grep -v "clusters  0, voxels \[\]$"
```

```
<persisted-output>
Output too large (38.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/986704be-373c-4ccd-9718-469948232790/tool-results/bte9jcgnp.txt

Preview (first 2KB):
#### ['claim:feedback-no-group-difference'] 4.2s
complete mask, regressor for no response: largest |t| 3.76, critical extents [139, 55] voxels
  p 0.005, II > RB: 0 surviving clusters; largest cluster 17 voxels, p = 0.994
  p 0.005, RB > II: 0 surviving clusters; largest cluster 19 voxels, p = 0.989
  p 0.001, II > RB: 0 surviving clusters; largest cluster 1 voxels, p = 0.994
  p 0.001, RB > II: 0 surviving clusters; largest cluster 5 voxels, p = 0.926
complete mask, no response unmodelled: largest |t| 3.59, critical extents [140, 55] voxels
  p 0.005, II > RB: 0 surviving clusters; largest cluster 13 voxels, p = 0.999
  p 0.005, RB > II: 0 surviving clusters; largest cluster 18 voxels, p = 0.992
  p 0.001, II > RB: 0 surviving clusters; largest cluster 1 voxels, p = 0.993
  p 0.001, RB > II: 0 surviving clusters; largest cluster 4 voxels, p = 0.950
54+ mask, regressor for no response: largest |t| 4.07, critical extents [138, 56] voxels
  p 0.005, II > RB: 0 surviving clusters; largest cluster 18 voxels, p = 0.996
  p 0.005, RB > II: 0 surviving clusters; largest cluster 39 voxels, p = 0.841
  p 0.001, II > RB: 0 surviving clusters; largest cluster 6 voxels, p = 0.939
  p 0.001, RB > II: 0 surviving clusters; largest cluster 15 voxels, p = 0.647
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/986704be-373c-4ccd-9718-469948232790/tool-results/bem2duylq.txt

Preview (first 2KB):
#### None 0.0s
dep L.STG: 260 voxels, centre [-54. -32.  16.]; participants with a fit 60
sph L.STG: 123 voxels, centre [-60. -37.  13.]; participants with a fit 60
dep L.IFGtri: 88 voxels, centre [-47.  18.   5.]; participants with a fit 60
sph L.IFGtri: 123 voxels, centre [-48.  14.   7.]; participants with a fit 60

#### ['claim:fig4b-rsa-profiles'] 0.1s
(b, one RDM per region) deposited clusters, log RDM, L.STG: slope II +0.0033, RB -0.0031 (group difference p = 0.092); II [0.004 0.004 0.009 0.006 0.02 ], RB [ 0.009  0.009  0.011  0.002 -0.003]
(b, one RDM per region) deposited clusters, log RDM, L.IFGtri: slope II +0.0076, RB -0.0023 (group difference p = 0.036); II [-0.008 -0.001  0.004  0.006  0.026], RB [ 0.007 -0.     0.007 -0.009  0.   ]
(b, one RDM per region) deposited clusters, raw RDM, L.STG: slope II +0.0012, RB -0.0028 (group difference p = 0.301); II [0.007 0.005 0.004 0.002 0.014], RB [ 0.009  0.008  0.01   0.002 -0.002]
(b, one RDM per region) deposited clusters, raw RDM, L.IFGtri: slope II +0.0072, RB -0.0017 (group difference p = 0.082); II [-0.007  0.001  0.008  0.004  0.028], RB [ 0.006  0.002  0.009 -0.006  0.001]
(b, one RDM per region) 9 mm spheres, log RDM, L.STG: slope II +0.0055, RB -0.0049 (group difference p = 0.032); II [-0.007 -0.005  0.002  0.01   0.013], RB [ 0.009  0.011  0.003 -0.    -0.009]
(b, one RDM per region) 9 mm spheres, log RDM, L.IFGtri: slope II +0.0062, RB -0.0016 (group difference p = 0.084); II [-0.012 -0.004  0.007 -0.005  0.019], RB [ 0.008  0.    -0.002  0.     0.   ]
(b, one RDM per region) 9 mm spheres, raw RDM, L.STG: slope II +0.0048, RB -0.0052 (group difference p = 0.044); II [-0.009 -0.004 -0.002  0.006  0.011], RB [ 0.011  0.01   0.002 -0.001 -0.009]
(b, one RDM per region) 9
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 278,460p $TMPDIR/dry.txt | cut -c1-430 | grep -v "p 0.001.*54+\|clusters  0, voxels" | head -c 29000
```

**Agent calls Bash**

```bash
sed -n 460,640p $TMPDIR/dry.txt | cut -c1-430 | grep -v "clusters  0, voxels" | head -c 29000
```

```
p 0.005, II > RB: 0 surviving clusters; largest cluster 3 voxels, p = 1.000
  p 0.005, RB > II: 0 surviving clusters; largest cluster 67 voxels, p = 0.438
  p 0.001, II > RB: 0 surviving clusters; largest cluster 1 voxels, p = 0.993
  p 0.001, RB > II: 0 surviving clusters; largest cluster 25 voxels, p = 0.329
complete mask, no response unmodelled: largest |t| 4.12, critical extents [143, 57] voxels
  p 0.005, II > RB: 0 surviving clusters; largest cluster 2 voxels, p = 1.000
  p 0.005, RB > II: 0 surviving clusters; largest cluster 74 voxels, p = 0.359
  p 0.001, II > RB: 0 surviving clusters; largest cluster 0 voxels, p = 1.000
  p 0.001, RB > II: 0 surviving clusters; largest cluster 25 voxels, p = 0.328
54+ mask, regressor for no response: largest |t| 4.05, critical extents [139, 56] voxels
  p 0.005, II > RB: 0 surviving clusters; largest cluster 6 voxels, p = 1.000
  p 0.005, RB > II: 0 surviving clusters; largest cluster 93 voxels, p = 0.199
  p 0.001, II > RB: 0 surviving clusters; largest cluster 1 voxels, p = 0.998
  p 0.001, RB > II: 0 surviving clusters; largest cluster 28 voxels, p = 0.293
54+ mask, no response unmodelled: largest |t| 4.12, critical extents [139, 56] voxels
  p 0.005, II > RB: 0 surviving clusters; largest cluster 3 voxels, p = 1.000
  p 0.005, RB > II: 0 surviving clusters; largest cluster 94 voxels, p = 0.192
  p 0.001, II > RB: 0 surviving clusters; largest cluster 1 voxels, p = 0.998
  p 0.001, RB > II: 0 surviving clusters; largest cluster 28 voxels, p = 0.292

[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 655,790p $TMPDIR/dry.txt | cut -c1-430 | grep -v "clusters  0, voxels" | head -c 29000
```

**Agent calls Bash**

```bash
sed -n 790,1069p $TMPDIR/dry.txt | cut -c1-300 | grep -v "clusters  0, voxels" | head -c 29000; date -u
```

```
decrease over blocks
  complete, subject factor, F(5), p 0.005      clusters  2, voxels [206, 156]; 0/3 
        206 voxels, cluster p 0.0001, peak 10.55 at (18, 5, -17) ParaHippocampal_R
        156 voxels, cluster p 0.0006, peak 10.63 at (-18, 5, -17) Olfactory_L
  complete, subject factor, falling line F(1), p 0.005 clusters  8, voxels [487, 301, 280, 204, 155]; 2/3 dmPFC SMG
        487 voxels, cluster p 0.0000, peak 25.58 at (-3, -49, 52) Precuneus_L
        301 voxels, cluster p 0.0000, peak 23.36 at (30, -49, -14) Fusiform_R
        280 voxels, cluster p 0.0001, peak 37.57 at (18, 5, -17) ParaHippocampal_R
        204 voxels, cluster p 0.0007, peak 40.05 at (-21, 5, -17) Olfactory_L
        155 voxels, cluster p 0.0043, peak 20.76 at (-21, -13, 73) Precentral_L
        103 voxels, cluster p 0.0355, peak 23.01 at (18, 23, 61) Frontal_Sup_2_R
        103 voxels, cluster p 0.0355, peak 17.72 at (-66, -28, 31) SupraMarginal_L
         99 voxels, cluster p 0.0422, peak 21.51 at (60, 11, 25) Frontal_Inf_Oper_R
  complete, subject factor, F(5), p 0.001      clusters  4, voxels [114, 83, 36, 35]; 2/3 dmPFC MTG
  complete, subject factor, falling line F(1), p 0.001 clusters  9, voxels [163, 158, 141, 133, 70]; 2/3 dmPFC MTG
  complete, no subject factor, F(5), p 0.005   clusters  1, voxels [93]; 0/3 
  complete, no subject factor, falling line F(1), p 0.005 clusters  2, voxels [176, 136]; 0/3 
  complete, no subject factor, F(5), p 0.001   clusters  1, voxels [40]; 0/3 
  complete, no subject factor, falling line F(1), p 0.001 clusters  3, voxels [60, 50, 46]; 0/3 
  54+, subject factor, F(5), p 0.005           clusters  4, voxels [307, 199, 94, 78]; 1/3 MTG
[... 114 more lines not kept]
```

```
(b, one RDM per region) 9 mm spheres, raw RDM, L.IFGtri: slope II +0.0054, RB -0.0019 (group difference p = 0.131); II [-0.005  0.001  0.009 -0.005  0.024], RB [ 0.01   0.003 -0.005  0.002  0.001]
(a, mean over spheres) deposited clusters, log RDM, L.STG: slope II +0.0033, RB -0.0041 (group difference p = 0.015); II [0.006 0.    0.008 0.012 0.017], RB [ 0.015  0.009  0.008  0.003 -0.003]
(a, mean over spheres) deposited clusters, log RDM, L.IFGtri: slope II +0.0060, RB +0.0007 (group difference p = 0.119); II [-0.002  0.003  0.016  0.015  0.022], RB [0.005 0.011 0.011 0.007 0.011]
(a, mean over spheres) deposited clusters, raw RDM, L.STG: slope II +0.0025, RB -0.0041 (group difference p = 0.035); II [0.008 0.001 0.003 0.012 0.015], RB [ 0.016  0.008  0.009  0.004 -0.002]
(a, mean over spheres) deposited clusters, raw RDM, L.IFGtri: slope II +0.0066, RB +0.0013 (group difference p = 0.132); II [-0.002  0.004  0.019  0.017  0.025], RB [0.003 0.012 0.01  0.007 0.012]
(a, mean over spheres) 9 mm spheres, log RDM, L.STG: slope II +0.0055, RB -0.0039 (group difference p = 0.007); II [-0.003 -0.005  0.006  0.012  0.016], RB [ 0.013  0.009  0.009  0.002 -0.002]
(a, mean over spheres) 9 mm spheres, log RDM, L.IFGtri: slope II +0.0061, RB +0.0000 (group difference p = 0.075); II [-0.002  0.002  0.014  0.013  0.023], RB [0.008 0.01  0.008 0.004 0.011]
(a, mean over spheres) 9 mm spheres, raw RDM, L.STG: slope II +0.0045, RB -0.0043 (group difference p = 0.015); II [-0.001 -0.004  0.002  0.009  0.015], RB [ 0.015  0.01   0.009  0.002 -0.002]
(a, mean over spheres) 9 mm spheres, raw RDM, L.IFGtri: slope II +0.0063, RB +0.0007 (group difference p = 0.129); II [0.    0.005 0.017 0.016 0.026], RB [0.006 0.011 0.007 0.006 0.012]

#### ['claim:rsa-slope-ii-faster'] 2.7s
    uncorrected, 20 voxels or more             clusters  4, voxels [98, 47, 29, 23]; 2/2 L.STG/SMG L.IFG
    extent needed 301 voxels
         98 voxels, cluster p 0.5825, peak 3.66 at (-39, -40, 61) Postcentral_L
   
[... 111 more lines not kept]
```

```
log RDM, complete, one group, subject factor, p 0.005 clusters  1, voxels [334]; 0/7 
  log RDM, complete, two groups, subject factor, p 0.005 clusters  1, voxels [450]; 1/7 L.PreCG
  raw RDM, complete, one group, subject factor, p 0.005 clusters  1, voxels [605]; 2/7 L.IFG L.PreCG
  raw RDM, complete, two groups, subject factor, p 0.005 clusters  1, voxels [614]; 2/7 L.IFG L.PreCG
  log RDM, 54+, one group, subject factor, p 0.005 clusters  1, voxels [673]; 1/7 L.PreCG
  log RDM, 54+, two groups, subject factor, p 0.005 clusters  1, voxels [726]; 1/7 L.PreCG
    same, at the deposited extent 80           clusters  1, voxels [115]; 0/7 
  raw RDM, 54+, one group, subject factor, p 0.005 clusters  1, voxels [921]; 2/7 L.IFG L.PreCG
  raw RDM, 54+, two groups, p 0.005            clusters  1, voxels [340]; 0/7 
  raw RDM, 54+, two groups, subject factor, p 0.005 clusters  3, voxels [1078, 294, 279]; 5/7 L.IFG L.PreCG L.SMG/IPL L.STGm R.IFG/MFG

#### ['claim:fig5a-ii-no-other-pattern'] 0.9s
decreasing [ 0.07 -0.   -0.02 -0.02 -0.03]
    same, at the deposited extent 80           clusters  1, voxels [89]
    extent needed for FWER 0.05: 341 voxels; largest t 4.02
         89 voxels, cluster p 0.6865, peak 4.02 at (-33, -40, -14) Fusiform_L
    same, at the deposited extent 80           clusters  1, voxels [92]
    same, at the deposited extent 80           clusters  1, voxels [103]
    same, at the deposited extent 80           clusters  1, voxels [109]
inverted-U v1 [-0.8  0.2  1.2  0.2 -0.8]
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/feng-2021; cat > $TMPDIR/edit.py <<'E'
import os; D=os.environ["TMPDIR"]; p=D+"/build.py"; s=open(p).read()
s=s.replace('warnings.filterwarnings("ignore", category=RuntimeWarning); pd.set','warnings.filterwarnings("ignore", category=RuntimeWarning); np.set_printoptions(legacy="1.25"); pd.set')
s=s.replace('''print("agreement of the winning class''','''print("models and parameter counts in the deposited fit table:", fit.groupby("ModelNum").nParams.first().to_dict())
print("agreement of the winning class''')
s=s.replace('from importlib import reload\n','')
open(p,"w").write(s)
E
python3 $TMPDIR/edit.py
cat > $TMPDIR/texts2.py <<'E'
exec(open(__file__.replace("texts2","texts")).read().split("R=coll")[0]); src=open(__file__.replace("texts2","texts")).read()
E
python3 - <<'E'
import os; D=os.environ["TMPDIR"]; s=open(D+"/texts.py").read()
i=s.index("FINDINGS=["); j=s.index("def summary"); f=s[i:j]
f=f.replace('print("participants.tsv in the snapshot:", "participants.tsv" in snap.small or "participants.tsv" in snap.large, "; README names Participant_info:", b"Participant_info" in snap.small["README"])','print("participants.tsv in the snapshot:", "participants.tsv" in snap.small or "participants.tsv" in snap.large)')
T=["""The 693 trials without a response have `stim.RT` 0 and `stim.ACC` 0. The sidecar explains the 0 of
`stim.RESP` ("no response") but not the other two. Averaged in as they stand, they give the paper's mean
response times of 1146 and about 1200 ms; without them the means are 1278 and 1238 ms.""",
"""The deposited perceptual RDMs are distances on the raw modulation frequencies. The Methods say the
frequencies were log-transformed. The authors' script `stRSA_sl_LSS.m` in the dataset also uses raw
values. The log RDM is the main one below, as the Methods come first, and the raw RDM is a variant.""",
"""The image headers give a slice spacing of 3.5 mm. The paper's 3.5 mm slices with a 1.1 mm gap would be
4.6 mm apart, 1.31 times that. Fitted freely to the T1, the spacing is 0.89 to 0.99 times the header's in the
six participants, so the headers are consistent with the data and are used, and the paper's gap is not.""",
"""Every event has a duration of 0, though the sidecar describes the column as the duration of the sound or
feedback. The paper gives 0.5 s for the sound and 0.75 s for the feedback.""",
"""There is no `participants.tsv`. Group, sex and age are only in `sourcedata/Participant_info.xlsx`; the group
is also in the `structure` column of every events file.""",
"""`metadata/` repeats `derivatives/` file by file."""]
k=0
while ',"T")' in f: f=f.replace(',"T")',',"""'+T[k]+'""")',1); k+=1
assert k==6
open(D+"/findings.txt","w").write(f)
E
cat > $TMPDIR/texts.py <<'E'
import os
exec(open(os.environ["TMPDIR"]+"/findings.txt").read())
LIMIT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
P="reproduced";PP="partially_reproduced";N="not_reproduced"
R={
"fig1c-accuracy-increases":(P,"With trials without a response counted as wrong, accuracy rises from 0.314 to 0.460 in II learners (t(29) = 5.38, p = 8.8e-06) and from 0.282 to 0.450 in RB learners (t(29) = 6.60, p = 3.1e-07). The four means and both t values are the paper's. Without those trials both tests stay below 0.001, but the block 1 means are 0.351 and 0.311, out of tolerance."),
"accuracy-main-effect-block":(P,"The block effect is F(5,348) = 26.64 with an intercept per participant and trials without a response as wrong, the paper's value. It is below p = 0.001 under all four readings (F 15.6 to 26.6), and accuracy is higher in block 6."),
"accuracy-no-group-difference":(P,"Neither the group effect (F(1,348) = 1.434, p = 0.232) nor the interaction (F(5,348) = 0.716, p = 0.612) is significant, with the paper's values, and none is under any reading. II learners are 0.028 more accurate on average."),
"rt-increases-over-blocks":(N,"Over answered trials the mean response time falls from 1278 to 1238 ms and the block effect is not significant (F(5,348) = 1.65, p = 0.147). Over correct trials it falls from 1267 to 1214 ms (F = 2.90, p = 0.014), the opposite direction. The paper's numbers (1146 and 1201 ms, F = 3.406, p = 0.005) come out exactly when the trials without a response are averaged in with the RT of 0 that the files give them. There are 237 of them in block 1 and 72 in block 6, so the rise reflects fewer missed responses, not slower ones."),
"rt-rb-slower":(P,"RB learners are slower: 1293 against 1206 ms over answered trials (F(1,348) = 7.44, p = 0.007) and 1263 against 1185 ms over correct trials (F = 6.34, p = 0.012), all within tolerance. The random effects do not change this, and a t-test on participants' means agrees (p = 0.008). The paper's own means, 1219 and 1155 ms, include trials without a response as 0."),
"rt-no-interaction":(P,"The interaction is not significant under any reading (p = 0.155 and 0.42 over answered trials, 0.75 and 0.77 over correct trials), and all are above the paper's bound of 0.1."),
"brsa-increases-over-blocks":(P,"The correlation with the perceptual distances rises from 0.087 to 0.249 in II and from 0.067 to 0.193 in RB learners, and the block effect is F(5,348) = 30.7 (30.2 with Fisher z), p < 0.001. This holds with a random slope (F = 20.0), the raw RDM (F = 29.5) and missing responses kept (F = 33.1). The paper reports 24.2."),
"brsa-no-group-difference":(P,"Neither the group effect (F(1,348) = 2.38, p = 0.124) nor the interaction (F(5,348) = 0.67, p = 0.64) is significant, nor under any variant (smallest p 0.104). The group F is larger than the paper's 0.070; the mean correlation is 0.186 in II and 0.145 in RB learners."),
"rdm-ii-rb-correlation":(P,"On log frequencies, as the Methods say, the two RDMs correlate at 0.9965 (Pearson) and 0.9963 (Spearman), within tolerance. On raw frequencies the values are 0.965 and 0.966, which round to the paper's 0.97, in line with the deposited RDMs being raw."),
"fig3a-ii-learners-use-ii-strategies":(PP,"On the normalized space II strategies are the most frequent (86 of 180 against 58 RB and 36 random, chi-square 20.9, p = 2.8e-05), but the chi-square is below the tolerance of 23.2 to 28.3; with the legend's models it is 29.1, above it. On log frequencies RB strategies are the most frequent, so the outcome rests on the normalized space. The deposited fits give the paper's counts exactly."),
"fig3a-rb-learners-use-rb-strategies":(PP,"RB strategies are the most frequent under every reading (84 of 180 with all models on the normalized space, p = 0.00057, and about 100 on log frequencies). The chi-square is 11.2 to about 43, below the paper's 70.5. More RB learners are best fit by the minimum distance model here (42 blocks) than there are II strategies in the deposited fits (14)."),
"fig3a-strategy-group-difference":(PP,"II learners use II strategies more, relative to RB (b = 0.873, p = 0.00036) and to random strategies (b = 0.704, p = 0.014), and RB against random does not differ (b = -0.170, p = 0.55). The first two hold at p < 0.05 under every reading, but the coefficients are about a third of the paper's 2.718 and 2.239. From the deposited counts the paper's coefficients follow, with an SE of 0.350 where it prints 0.391."),
"outlier-scans":(PP,"The groups do not differ under any combination (p 0.49 to 0.87). The means do not match: 0.90% (II 0.92, RB 0.89) for scan-to-scan movement and intensity within a run, 0.41% with intensity over all runs, and about 12% for movement from the first scan, against the paper's 1.75%."),
"figs4a-feedback-activation":(P,"All seven regions are found in both groups at p 0.005 and at 0.001 when feedback after no response has its own regressor. With it unmodelled the left MTG is missing in II learners at p 0.001 (6 of 7), so the outcome rests on that regressor or on the 0.005 threshold of the deposited maps."),
"feedback-no-group-difference":(P,"No cluster survives in either direction under any reading; the largest has 39 voxels (p = 0.84). RB learners have the larger extent, as the paper says: 1375 against 1062 active frontoparietal voxels at p < 0.001."),
"figs4b-feedback-valence-striatum":(P,"Correct feedback activates the left and right putamen and caudate more than incorrect feedback in both groups, at both thresholds, with both masks and both ways to model no response (4 of 4 each time). Only about a third of the putamen is inside the complete mask."),
"feedback-valence-no-group-difference":(P,"No cluster survives in either direction under any reading; the largest has 94 voxels (RB above II, p = 0.19)."),
"fig3b-feedback-group-by-block":(P,"With a linear interaction contrast (1 degree of freedom) and a subject factor, all nine regions are found at p 0.005 (8 of 9 with no response unmodelled) and 6 of 9 at 0.001. This model rests on the deposited map, whose threshold of 8.001 is F(1,290) at p 0.005. The interaction F test with five degrees of freedom finds 3 of 9, and without a subject factor at most 2 of 9 on the complete mask. Correct minus incorrect shows no cluster. The linear interaction is stronger inside the deposited clusters (mean F 7.60) than elsewhere (2.54)."),
"fig3c-roi-main-effect-block":(PP,"In the mixed model the block effect survives FDR in the STG (F = 4.31, q = 0.005, falling from -2.26 to -3.49) and not in the IPL (F = 2.60, q = 0.075) or PreCG (F = 2.35, q = 0.092), though all three fall. With group and block cells only, the STG has q = 0.055 with the regressor for no response, so the outcome rests on the mixed model. The fall in IPL and PreCG is in II learners only; RB learners rise (2.63 to 3.20 and 0.21 to 0.98)."),
"fig3c-roi-interaction":(PP,"In the mixed model three of five regions meet their threshold: IPL (q = 0.018), PreCG (q = 0.001) and the putamen (uncorrected p = 0.047). The IFG (q = 0.092) and caudate (q = 0.157) do not. With no response unmodelled the IFG does too (q = 0.043). With cells only, one region or none does, so the outcome rests on the mixed model."),
"fig3c-roi-no-group-effect":(P,"In the mixed model no region has a group effect (smallest p 0.109, q 0.178), above the paper's bound of 0.1. With group and block cells only and the regressor for no response, the PreCG has q = 0.047, so the outcome rests on the mixed model, whose group test uses the variation between participants."),
"fig3c-direction-of-change":(P,"In RB learners the change is above zero in all four regions by the slope (caudate 0.204, putamen 0.448, IFG 0.039, IPL 0.091) and by block 6 minus block 1. In II learners no region rises significantly (the putamen slope is 0.122, p = 0.132), and the IFG and IPL fall. Every variant agrees. In RB learners only the striatal slopes differ from zero; those of the IFG and IPL do not (p = 0.61 and 0.40)."),
"figs5a-sound-activation-ii":(P,"All 15 regions are found under every reading, in one cluster of about 10,000 voxels."),
"figs5b-sound-activation-decreases-ii":(P,"With a subject factor, clusters with lower activation in block 6 lie in the STG and in SMG/IPL/PreCG at p 0.005 for both the five-degree test and a falling line. Without a subject factor at most one of the two is found. The outcome rests on the subject factor, which the deposited two-group maps have. The largest cluster is in medial frontal cortex, outside the pathway."),
"figs5cd-sound-activation-rb":(PP,"The first part holds: all 15 regions are active in RB learners. The second does not hold in full: with the complete mask at most two of dorsal medial prefrontal cortex, SMG and middle temporal cortex show the decrease. With the 54+ mask and a falling line all three do, so the outcome rests on the mask. The decrease is not restricted to them; the largest clusters are in the precuneus, fusiform and parahippocampal gyrus."),
"sound-activation-no-group-difference":(N,"The paper's ANOVA finds surviving clusters for the group effect under every reading: nine at p 0.005 with a subject factor (the largest 1857 voxels at the SMA) and three without. No interaction survives. This ANOVA tests the group effect against variation that is not between participants. The two-sample t-test on participants' means finds no cluster (largest 31 voxels, p = 0.94), so the data do not show a reliable group difference; the outcome is a property of the test the criterion names."),
"fig4a-rsa-main-effect-block":(N,"At cluster FWER 0.05 at most four of nine regions are found (left IFG, MFG, PreCG and IPL, one cluster of 546 voxels, linear contrast), and none with the four-degree F test on log frequencies. At the 60-voxel extent of the deposited map the raw RDM gives 5 of 9, but such clusters have a corrected p of about 0.7 here. No right-hemisphere region or PCC is found."),
"fig4a-rsa-main-effect-group":(P,"Clusters with a better fit in II learners lie in the left PreCG and left IPL under every reading (962 voxels at p 0.005 with a subject factor). The two-sample t-test on participants' means also finds the cluster (420 voxels, p = 0.023). The mean fit is 0.035 against 0.025 in the left PreCG and 0.034 against 0.023 in the left IPL."),
"fig4a-rsa-interaction":(N,"No surviving cluster lies in the left STG or the left triangular IFG under any reading. The largest linear cluster reaching the deposited extent of 80 voxels has a corrected p of 0.09 and its peak is postcentral. The interaction is stronger inside the deposited clusters than elsewhere (mean F 5.26 against 1.44), so the direction agrees while the corrected test fails. The strongest voxel in the left STG is 40 mm from the paper's peak, in the IFG 10 mm."),
"fig4b-rsa-profiles":(P,"With one neural RDM per region, as the Methods describe, the slope is positive in II and negative in RB learners in the left STG (+0.0033, -0.0031) and the left triangular IFG (+0.0076, -0.0023), and also with the raw RDM and with spheres. With the mean over spheres the RB slope in the IFG is slightly positive (+0.0007), one region of two. The regions are the authors' own interaction clusters, chosen on these data for this effect, so the profiles are not independent evidence."),
"rsa-slope-ii-faster":(N,"No cluster survives under any reading. Clusters of 20 voxels or more touch the left STG/SMG and left IFG on log frequencies (98 and 23 voxels among them), far below the 301 voxels needed, and none does with the raw RDM."),
"fig4c-ii-brain-behaviour":(N,"With one neural RDM per region, the correlation is positive with p < 0.05 only in the left STG for blocks 5-6 (r = 0.372, p = 0.043; 0.530 with accuracy over all blocks). In the IFG the values are near zero (-0.034 and 0.072). With the mean over spheres in the deposited clusters, one correlation or more in each region is significant (STG blocks 5-6 0.473, IFG 0.377 and 0.409), which would be a partial reproduction. No reading gives the STG correlation of blocks 3-4 (0.52 in the paper; at most 0.173 here)."),
"fig4c-ii-correlation-grows":(PP,"With one neural RDM per region, the correlation grows from blocks 1-2 to 5-6 in the left STG (0.170 to 0.372; 0.169 to 0.530 with accuracy over all blocks) and not in the IFG (0.086 to 0.072; 0.163 to 0.157). With the mean over spheres and Pearson's r in the deposited clusters it grows in both."),
"fig4c-rb-no-brain-behaviour":(P,"With one neural RDM per region and the log RDM, none of the six correlations is significant (the closest is the IFG at blocks 1-2, r = -0.359, p = 0.051). With the raw RDM that one reaches p = 0.020, and with the mean over spheres the IFG at blocks 3-4 has r = 0.429, p = 0.018, so the outcome rests on the reading."),
"fig5a-ii-increasing":(N,"With the one-group model that the deposited map's degrees of freedom show, no region is found, with the log or the raw RDM; the largest t is 3.43 against peaks of 3.75 to 5.04 in the paper. With a subject factor one or two of seven are found, and five of seven in one of 16 combinations (raw RDM, two groups, 54+ mask)."),
"fig5a-ii-no-other-pattern":(P,"No cluster survives for the decreasing or the inverted-U pattern under any reading, nor for the two other inverted-U functions. The largest decreasing cluster has 89 voxels (p = 0.69). As the increasing pattern is not found either, the absence says little."),
"fig6a-rb-decreasing":(N,"No cluster survives under any reading. At the deposited extent of 60 voxels one cluster (124 voxels, corrected p = 0.40) reaches the left STG, and none the left MOG or the right STG."),
"fig6b-rb-inverted-u":(N,"No cluster survives on the complete mask with the log RDM. Other readings find at most the right PreCG, one of five. At the deposited extent of 60 voxels clusters lie at the right PreCG and right ACC, two of five, with corrected p of 0.55 and 0.76."),
"fig6c-rb-increasing":(N,"No surviving cluster lies in any of the three regions under any reading. At the deposited extent of 60 voxels none is found on the complete mask, and two of three on the 54+ mask with the log RDM."),
}
HEADER="""# Reproducing Feng et al. (2021) from OpenNeuro ds003764

**Paper.** Feng G, Gan Z, Yi HG, Ell SW, Roark CL, Wang S, Wong PCM, Chandrasekaran B (2021). Neural dynamics
underlying the acquisition of distinct auditory category structures. *NeuroImage* 244, 118565.
[doi:10.1016/j.neuroimage.2021.118565](https://doi.org/10.1016/j.neuroimage.2021.118565). The claims were written
from the author manuscript in PubMed Central (PMC8785192); the supplement was not available.

**Dataset.** [OpenNeuro ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5,
[doi:10.18112/openneuro.ds003764.v1.0.5](https://doi.org/10.18112/openneuro.ds003764.v1.0.5). The paper cites no
version. This is the newest published one, and the first versions lack the events files and the raw behaviour.

**Files.** The archive's API lists this snapshot wrongly, so the file list comes from the snapshot's git tag, and
each file is read from the archive by the S3 version whose size and MD5 the tag names (`ds003764.py`).

**What was run.** Everything starts from the raw images and events. The paper used SPM12; `imaging.py` does the
same steps with other software, and the normalization is a substitute. The authors' deposited maps, fits and code
(`derivatives/`, `codes/`) are used to settle open details, as the regions of Figures 4B and 4C, and as references
beside the results. They never supply an outcome. There are no random draws, so no seeds.

**Claims.** All 37 claims are tested and none is blocked. The table is in the Summary."""
IMG="""### Imaging, all participants

Each participant goes from raw files to maps on the group grid: realignment, coregistration, normalization, one
GLM per block, and single-trial maps with the searchlight. `imaging.py` states where each choice comes from. Voxels with data in all 60
participants form the complete mask (main). The 54+ mask is a variant with more coverage."""
CLOCK="""The sounds start in the silent gap after each acquisition, as the paper describes. Shifting the events shows that
the images and the events share a clock: auditory cortex follows the sounds and occipital cortex the feedback
best at a shift of 0 on average. The deposited behaviour table and the events files agree in full, and no
recording is deposited twice. The complete mask loses much of the pallidum, superior parietal cortex, temporal
poles and putamen, which limits what can be found there."""
STRAT="""Decision-bound models per learner and block (`behaviour.py`). The diagrams of the models are in Figure S3, which was
not available, so their exact form is an assumption. The normalized space is the main reading, because the authors'
sound generator (`codes/generate_sounds`) defines the sounds on it."""
UNI="""Voxel threshold (O5): 0.005 is the main reading. Figure 5 gives it, and the thresholds in the headers of the
deposited maps of Figures 3B to 6 are p 0.005 for their degrees of freedom. 0.001 is a variant. The numbers after
each row are the regions of the claim found, by the region rule of the claims file."""
ROI="""The behavioural mixed model is the main reading, as it has the 348 degrees of freedom of the paper's F(5,348) and the
paper uses it for its other group-by-block analyses. The variant has group and block cells only. Regions are averaged
over the brain voxels where each participant has data."""
RSA="""Main reading: log RDM (Methods), subject factor and p 0.005 (deposited maps), complete mask. The deposited maps have
thresholds of F(1,232), so their "main effect of block" and "interaction" are contrasts with one degree of freedom.
Their weights are not given; a linear contrast over the five windows is used beside the F test."""
PAT="""The deposited maps of Figures 5 and 6 have the threshold of t(145) at p 0.005: a model of one group without a subject
factor, which is the main reading. Their extents of 60 and 80 voxels are shown as a variant."""
def summary(C):
    names={P:"reproduced",PP:"partially reproduced",N:"not reproduced"}; n={k:sum(R[c["id"]][0]==k for c in C) for k in names}
    rows="\n".join(f"| {c['id']} | {names[R[c['id']][0]]}{' (assumption)' if c['id'] in ASSUMED else ''} |" for c in C)
    return f"""## Summary

{LIMIT}

Of {len(C)} claims, {n[P]} are reproduced, {n[PP]} partially reproduced and {n[N]} not reproduced. "Assumption" marks an
outcome that rests on a choice the paper leaves open.

| Claim | Outcome |
|---|---|
{rows}

**How the analysis differs from the paper's.** The images are processed with the code of this entry in place of SPM12, with
a different normalization and template, and the group mask needs data in all participants. The strategy models are rebuilt from the text.
Feedback after no response has a regressor of its own. Cluster correction is random-field theory, as in SPM. The extents of the
deposited stRSA maps (60 to 80 voxels) are far below what it asks for here (234 to 341 voxels), so part of the difference in the stRSA
claims is the correction and not the maps. With those extents more of the named regions appear, but not most of them.

**What was found about the dataset.** The behaviour is complete and gives the paper's accuracy statistics to the last digit.
Trials without a response carry a response time of 0, and the paper's response times include them. The deposited RDMs are on raw
and not log frequencies. The slice spacing in the headers is not the paper's. Event durations are all 0, there is no
`participants.tsv`, and `metadata/` repeats `derivatives/`."""
ASSUMED={"fig3a-ii-learners-use-ii-strategies","fig3a-rb-learners-use-rb-strategies","fig3a-strategy-group-difference","figs4a-feedback-activation","fig3b-feedback-group-by-block","fig3c-roi-main-effect-block","fig3c-roi-interaction","fig3c-roi-no-group-effect","figs5b-sound-activation-decreases-ii","figs5cd-sound-activation-rb","fig4b-rsa-profiles","fig4c-ii-brain-behaviour","fig4c-ii-correlation-grows","fig4c-rb-no-brain-behaviour","fig5a-ii-increasing"}
E
$TMPDIR/v/bin/python - <<'E'
import os,sys,yaml; sys.path.insert(0,os.environ["TMPDIR"]); import texts,collections
C=yaml.safe_load(open("../../claims/feng-2021.yaml"))["claims"]; I=[c["id"] for c in C]; print(len(I),set(I)^set(texts.R),texts.ASSUMED-set(I),collections.Counter(v[0] for v in texts.R.values()))
E
date -u; grep -n "16 comb" $TMPDIR/texts.py | wc -l
```

```
39 set() set() Counter({'reproduced': 21, 'not_reproduced': 10, 'partially_reproduced': 8})
Thu Dec 31 18:29:37 UTC 2026
1
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import os; p=os.environ["TMPDIR"]+"/texts.py"; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("With a subject factor one or two of seven are found, and five of seven in one of 16 combinations","With a subject factor up to two of seven are found, and five of seven in one of 16 combinations")
r("The largest decreasing cluster has 89 voxels (p = 0.69).","On the main reading the largest decreasing cluster has 89 voxels (p = 0.69).")
r("and none with the four-degree F test on log frequencies. At the 60-voxel extent of the deposited map the raw RDM gives 5 of 9, but such clusters have a corrected p of about 0.7 here.","and none with the four-degree F test on log frequencies and the complete mask. At the 60-voxel extent of the deposited map the raw RDM gives 5 of 9, but a cluster near that extent (64 voxels) has a corrected p of 0.73 here.")
r("More RB learners are best fit by the minimum distance model here (42 blocks) than there are II strategies in the deposited fits (14).","The minimum distance model, an II strategy, wins 42 RB learner blocks here, while the deposited fits have 14 II strategies in all.")
r("With those extents more of the named regions appear, but not most of them.","With those extents more of the named regions appear, but at most half of them on the main reading.")
r('**Claims.** All 37 claims are tested and none is blocked. The table is in the Summary."""','**Claims.** All {N} claims are tested and none is blocked. The outcomes are in the Summary.\n\n{TABLE}"""')
s+='''
import yaml
_C=yaml.safe_load(open("../../claims/feng-2021.yaml"))["claims"]
_G=(("Behaviour",("fig1c","acc","rt-","brsa","rdm","fig3a")),("Movement and intensity",("outlier",)),("Univariate activation",("figs","feedback","fig3b","fig3c","sound")),("Similarity analysis",("fig4","rsa","fig5","fig6")))
_T="| Part | Claims, all tested |\\n|---|---|\\n"+"\\n".join(f"| {a} | {', '.join(c['id'] for c in _C if c['id'].startswith(b))} |" for a,b in _G)
assert sum(c["id"].startswith(b) for c in _C for _,b in _G)==len(_C)
HEADER=HEADER.replace("{N}",str(len(_C))).replace("{TABLE}",_T)
def readme():
    names={P:"Reproduced",PP:"Partially reproduced",N:"Not reproduced"}
    rows="\\n".join(f"| {' '.join(c['statement'].split()).rstrip('.')} | {names[R[c['id']][0]]}{' (assumption)' if c['id'] in ASSUMED else ''} |" for c in _C)
    return f"""# Feng et al. (2021) from OpenNeuro ds003764

Tests the findings of [Feng et al. (2021)](https://doi.org/10.1016/j.neuroimage.2021.118565) on
[ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5: fMRI and behaviour of 60 adults who learned
four sound categories in six training blocks, 30 with an information-integration (II) and 30 with a rule-based (RB) structure.

| Claim | Outcome |
|---|---|
{rows}

"Assumption" marks an outcome that rests on a choice the paper leaves open. {LIMIT}

The behaviour gives the paper's accuracy statistics exactly. The activation maps agree in the main. Of the
similarity analysis, the group difference in the left precentral and parietal cortex is found, and the changes over training
mostly do not survive the cluster correction. The deposited maps use cluster extents far below what that correction asks for here.
The reasons and the differences from the paper's method are in
[`attempts/feng-2021-01.yaml`](../../attempts/feng-2021-01.yaml).

**Checks of the data that passed.** All 420 images are present and none is deposited twice. The events files agree with the
behaviour table, each block holds every sound once, accuracy follows from response and category, the sound parameters follow from
the authors' generator, and the images and events share a clock.

- `reproduce_feng_2021.ipynb`: the analysis, from the raw images. It takes about 45 minutes on four CPUs and up to 2 GB per process.
- `ds003764.py`: streaming the pinned snapshot, the events, the sounds, the atlas and the template.
- `behaviour.py`: the mixed model, the perceptual distances and the strategy models.
- `imaging.py`: realignment to single-trial maps and the searchlight, compiled with numba.
- `groupstats.py`: factorial models, cluster correction by random-field theory and the region rule.
"""
'''
open(p,"w").write(s)
b=os.environ["TMPDIR"]+"/build.py"; t=open(b).read()
if "readme()" not in t: t=t.replace('nf.write(nb,"repro','open("README.md","w").write(texts.readme())\nnf.write(nb,"repro'); open(b,"w").write(t)
E
python3 $TMPDIR/fix.py && $TMPDIR/v/bin/python $TMPDIR/build.py; ls -a; grep -rn "—\|\brather\b" README.md *.py *.ipynb | cut -c1-160 | head; cd ../..; python tools/entry.py check entries/feng-2021; wc -c entries/feng-2021/*; date -u
```

**Agent calls Bash**

```bash
cd entries/feng-2021; sed -i 's/ev=events/ev=events/' /dev/null; cat > $TMPDIR/lk.py <<'E'
import sys,os; sys.path.insert(0,os.getcwd()); os.environ.update(OPENBLAS_NUM_THREADS="1")
import nbformat,json; nb=nbformat.read("reproduce_feng_2021.ipynb",4)
S=[c.source for c in nb.cells if c.cell_type=="code"]; [compile(s,"c","exec") for s in S]; print(len(S),"cells compile")
E
$TMPDIR/v/bin/python $TMPDIR/lk.py; rm -rf $TMPDIR/lockenv; uv venv -q --python 3.13 $TMPDIR/lockenv && uv pip install -q --python $TMPDIR/lockenv/bin/python -r requirements.lock.txt && cat > $TMPDIR/one.py <<'E'
import os,sys,time; sys.path.insert(0,os.getcwd()); os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
import numpy as np,ds003764 as d,imaging as im,groupstats as gs,behaviour as bh,pickle; s=d.Snapshot(); e=d.events(s); so=d.sounds(s); p=im.prepare(s,e,so); T=os.environ["TMPDIR"]
S,R=pickle.load(open(T+"/t6.pkl","rb")); r=im.subject("sub-41",s.links("sub-41"),p[2]["sub-41"],p[1][e[e["sub"]=="sub-41"].group.iloc[0]],p[0]); o=R[S.index("sub-41")]
print("beta",np.nanmax(abs(r["beta"]-o["beta"])),"rs",np.nanmax(abs(r["rs"]-o["rs"])),{k:abs(r["fit"][k]-o["fit"][k]).max() for k in r["fit"]},r["seconds"])
E
time $TMPDIR/lockenv/bin/python $TMPDIR/one.py; ls; date -u
```

```
156
.
..
.claude
README.md
__pycache__
behaviour.py
ds003764.py
entry.yaml
groupstats.py
imaging.py
reproduce_feng_2021.ipynb
requirements.in
requirements.lock.txt
0 error(s)
   7647 entries/feng-2021/README.md
      0 entries/feng-2021/__pycache__
wc: entries/feng-2021/__pycache__: Is a directory
  11170 entries/feng-2021/behaviour.py
   6898 entries/feng-2021/ds003764.py
[... 8 more lines not kept]
```

```
sed: couldn't edit /dev/null: not a regular file
59 cells compile
beta 0.0 rs 0.0 {('dep', 'L.STG'): np.float64(0.0), ('sph', 'L.STG'): np.float64(0.0), ('dep', 'L.IFGtri'): np.float64(0.0), ('sph', 'L.IFGtri'): np.float64(0.0)} 121.50326299667358

real	2m36.184s
user	2m26.947s
sys	0m6.535s
README.md
__pycache__
behaviour.py
ds003764.py
entry.yaml
groupstats.py
imaging.py
reproduce_feng_2021.ipynb
requirements.in
requirements.lock.txt
Thu Dec 31 18:34:00 UTC 2026
```

**Agent**

The locked environment gives results identical to development. Before starting the 45-minute run I'll check the time limits and the stray `.claude` folder.

**Agent calls Bash**

```bash
cd  grep -n "add_argument" -A2 tools/entry.py | grep -n "timeout\|max-min" ; ls -laR entries/feng-2021/.claude 2>/dev/null | head; git status --short; df -h . | tail -1; free -g | sed -n 2p; ls executed 2>/dev/null
```

```
Exit code 2
5:739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
6:740:    parser.add_argument("--max-minutes", type=float, default=60,
entries/feng-2021/.claude:
total 12
drwxr-xr-x 3 runner runner 4096 Dec 31 18:06 .
drwxr-xr-x 4 runner runner 4096 Dec 31 18:30 ..
drwx------ 2 runner runner 4096 Dec 31 18:06 .cc-writes

entries/feng-2021/.claude/.cc-writes:
total 8
drwx------ 2 runner runner 4096 Dec 31 18:06 .
drwxr-xr-x 3 runner runner 4096 Dec 31 18:06 ..
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/feng-2021 2>&1 | tail -30; date -u; ls -la executed/feng-2021 | head
```

```
Thu Dec 31 18:34:13 UTC 2026
python: can't open file 'entries/feng-2021/tools/entry.py': [Errno 2] No such file or directory
Thu Dec 31 18:34:13 UTC 2026
ls: cannot access 'executed/feng-2021': No such file or directory
```

**Agent calls Bash**

```bash
cat > $TMPDIR/record.py <<'E'
import os,sys,yaml; os.chdir("entries/feng-2021"); sys.path.insert(0,os.environ["TMPDIR"]); import texts as t; os.chdir("../..")
C=yaml.safe_load(open("claims/feng-2021.yaml"))["claims"]; nb="reproduce_feng_2021.ipynb"
IMG="The images were processed with this entry's own code in place of SPM12, with an affine and diffeomorphic normalization to the MNI152NLin2009cAsym template in place of SPM's unified segmentation. The other steps follow the Methods (Univariate activation analysis, paragraphs 1 and 2)."
MASK="Group tests use the voxels where all 60 participants have gray-matter data (30,116 of 68,870), which leaves out much of the pallidum, putamen and superior parietal cortex. A mask of voxels with at least 54 participants is shown as a variant."
NR="Assumed that feedback after no response has a regressor of its own. The paper does not say how it was modelled; a regressor of no interest is standard practice. Leaving it unmodelled is shown."
TH="The voxel threshold is p 0.005, which the Figure 5 legend gives and the headers of the deposited maps show for Figures 3B to 6. p 0.001 is shown."
RS="The searchlight follows the Methods (stRSA, paragraphs 2 and 3), with the log-transformed RDM. The radius of 3 voxels and the averaging of a sound's t maps over the two blocks are those of the authors' script derivatives/stRSA_codes/stRSA_sl_LSS.m. The raw RDM, which that script uses, is shown."
SF="The main factorial model has a subject factor, as the degrees of freedom in the headers of the deposited maps show. The model without one is shown."
RD="Assumed reading (b) of O10, one neural RDM from the voxels of the region, because the Methods (stRSA, paragraph 3) describe the ROI-based RSA that way. The mean over spheres is shown and gives another outcome."
RG="Assumed as regions the two clusters of the deposited interaction map (derivatives/Brain_maps, Figure 4A), since no cluster survived here. 9 mm spheres on the paper's peaks are shown."
ST="Assumed the form of the models, whose diagrams are in Figure S3 (not supplied). The unidimensional models take the response orders of the category means, and the minimum distance model fixes three of its eight coordinates so that it has the six parameters of the Methods."
SP="Assumed the normalized 0 to 1 space for the fits, on which the authors' sound generator (codes/generate_sounds) defines the sounds. The log frequencies are shown."
MM="Assumed the mixed model with an intercept per participant for the ROI ANOVAs. It has the paper's 348 residual degrees of freedom and is the model of its behavioural analyses. An ANOVA with group and block cells only has the same degrees of freedom and gives another outcome; it is shown."
AAL="IFG is the opercular, triangular and orbital parts of AAL2. The first two parts alone are shown and change no outcome."
LIN="Assumed a linear contrast over the blocks for the interaction. The deposited map's threshold is that of an F test with 1 degree of freedom, but its weights are not given. The F test with 5 degrees of freedom that the text implies is shown and finds 3 of 9 regions."
ONE="Assumed the model of one group without a subject factor, whose t(145) the deposited maps' thresholds show. The two-group models and a subject factor are shown."
LW="The deposited maps of these effects have 1 degree of freedom, with weights that are not given. A linear contrast over the five windows is shown beside the F test with 4 degrees of freedom."
A={ "outlier-scans":["The composite movement is the largest displacement of six points on the head's box, as in the ART toolbox. The Methods do not define it.","Realignment is this entry's own code in place of SPM12."]}
def dev(i):
    if i in A: return A[i]
    if i.startswith("fig3a"): return [ST]+([SP] if "ii-learners" in i else ["The fits on the log modulation frequencies are shown and give the same outcome."])
    if i in("figs4a-feedback-activation",): return [IMG,MASK,NR,TH]
    if i in("feedback-no-group-difference","figs4b-feedback-valence-striatum","feedback-valence-no-group-difference"): return [IMG,MASK,TH,"Feedback after no response has a regressor of its own; leaving it unmodelled is shown and gives the same outcome."]
    if i=="fig3b-feedback-group-by-block": return [IMG,MASK,LIN,SF,TH,"Feedback against baseline is the dependent variable, reading (a) of the criterion. Correct minus incorrect shows nothing."]
    if i.startswith("fig3c"): return [IMG]+([MM] if i!="fig3c-direction-of-change" else [])+["Feedback after no response has a regressor of its own; leaving it unmodelled is shown and gives the same outcome.",AAL]
    if i=="figs5b-sound-activation-decreases-ii": return [IMG,MASK,"Assumed a subject factor in the one-group model, as the deposited two-group maps have one. Without it at most one of the two parts is found.",TH]
    if i=="figs5cd-sound-activation-rb": return [IMG,"Assumed the complete mask, voxels where all 60 participants have data. With voxels of at least 54 participants and a falling line, all three regions are found and the claim would be reproduced.",SF,TH]
    if i in("figs5a-sound-activation-ii","sound-activation-no-group-difference"): return [IMG,MASK,TH]+([SF] if i[0]=="s" else [])
    if i.startswith("fig4b") or i.startswith("fig4c"): return [IMG,RS,RD,RG]+(["Pearson and Spearman correlations, and accuracy over the same two blocks or all blocks, are all shown (criterion)."] if i[3:5]=="4c" else [])
    if i.startswith("fig5") or i.startswith("fig6"): return [IMG,MASK,RS,ONE]
    if i.startswith("fig4a") or i.startswith("rsa"): return [IMG,MASK,RS]+([SF,TH] if i[:3]=="fig" else [TH])+([LW] if i in("fig4a-rsa-main-effect-block","fig4a-rsa-interaction") else [])
    if i=="fig1c-accuracy-increases": return ["The paper does not say how trials without a response were scored. Counted as wrong they give its values; left out, two means are out of tolerance."]
    if i.startswith("acc"): return ["Trials without a response count as wrong in the main result; both readings of O1 and O2 are shown and agree."]
    if i.startswith("rt-"): return ["The paper does not say that trials without a response enter its response times. They are left out here, as the claims file says; with them as 0 the paper's numbers come out."]
    if i.startswith("brsa"): return ["Pairs with a missing response are left out (a standard choice; 90.8% of pairs are used). Keeping them is shown and gives the same outcome."]
    if i.startswith("rdm"): return ["The sounds of the two structures are paired by item number, which the check of the 45 degree rotation supports."]
    raise KeyError(i)
Q={ "fig3a":"Question for the authors, in which space were the models fitted, and what are the bounds of each model?",
 "figs4a":"Question for the authors, how was feedback after no response modelled?","fig3b":"Question for the authors, which contrast weights over the six blocks does the map of Figure 3B use?",
 "fig3c-roi-":"Question for the authors, which model and error term gave the F(5,348) of the ROI ANOVAs?","figs5b":"Question for the authors, which model gave the block effect within one group?","figs5cd":"Question for the authors, which group mask and which model gave Figure S5D?",
 "fig4b":"Question for the authors, are the ROI fits one RDM per region or the mean of the searchlight map, and in which voxels?","fig4c":"Question for the authors, are the ROI fits one RDM per region or the mean of the searchlight map, in which voxels, over which blocks is accuracy taken, and which coefficient is reported?","fig5a-ii-inc":"Question for the authors, which model and which cluster extent gave Figure 5A?"}
M={"fig1c-accuracy-increases":[.314,.460,.282,.450],"rt-increases-over-blocks":[1278,1238],"rt-rb-slower":[1293,1206],"rdm-ii-rb-correlation":.9965,"fig3a-ii-learners-use-ii-strategies":20.933,"fig3a-rb-learners-use-rb-strategies":14.933,"fig3a-strategy-group-difference":[.873,.704,-.170],"outlier-scans":[.90,.92,.89],"fig4c-ii-brain-behaviour":[-.049,.372,-.034,.072]}
out=[]
for c in C:
    i=c["id"]; o=dict(claim=i,outcome=t.R[i][0],notebook=nb,output="claim:"+i)
    if i in M: o["measured"]=M[i]
    assert ("expected" in c)==(i in M),i
    n=t.R[i][1]
    if i in t.ASSUMED: o["assumed"]=True; n+=" "+next(v for k,v in Q.items() if i.startswith(k))
    o["notes"]=n; o["deviations"]=dev(i); out.append(o)
F=[
 dict(kind="metadata_insufficient",severity="minor",statement="stim.RT is 0 and stim.ACC is 0 for the 693 trials without a response, and the sidecar explains only the 0 of stim.RESP. Averaged as they stand they lower the mean response time, most in the first block, which has 237 of them.",notebook=nb,output="finding-rt-zero"),
 dict(kind="other",about="data",severity="minor",statement="The image headers give a slice spacing of 3.5 mm, while the paper gives 3.5 mm slices with a 1.1 mm gap (4.6 mm). Fitted to the T1 the spacing is 0.89 to 0.99 times the header's in six participants, so the headers are consistent with the data and the described gap is not. No sidecar gives the slice thickness or spacing.",notebook=nb,output="finding-slice-spacing"),
 dict(kind="metadata_error",severity="minor",statement="Every event has a duration of 0 in all 360 events files, though the sidecar describes the column as the duration of the sound or feedback. The paper gives 0.5 s and 0.75 s.",notebook=nb,output="finding-durations"),
 dict(kind="metadata_insufficient",severity="minor",statement="There is no participants.tsv. Group, sex and age are only in sourcedata/Participant_info.xlsx, and the group also in the structure column of the events files.",notebook=nb,output="finding-participants"),
 dict(kind="other",about="data",severity="minor",statement="The folder metadata/ holds the same 17 files as derivatives/, with the same checksums and nothing to say which is meant.",notebook=nb,output="finding-duplicate-folders"),
 dict(kind="paper_inconsistency",statement="The paper's response times (1146 and 1200 ms in blocks 1 and 6, 1219 and 1155 ms by group, F(5,348) = 3.41, F(1,348) = 4.58) come out exactly when trials without a response are averaged in with a response time of 0. Without them response time does not rise over blocks (1278 to 1238 ms). The Results call the values mean RT and do not mention this.",notebook=nb,output="claim:rt-increases-over-blocks"),
 dict(kind="code_mismatch",statement="The Methods say the perceptual RDMs use log-transformed modulation frequencies. The deposited RDM_II.mat and RDM_RB.mat equal the distances on raw frequencies, the authors' script stRSA_sl_LSS.m uses raw values too, and the paper's correlation of 0.97 between them matches raw (0.965) and not log (0.997).",notebook=nb,output="finding-rdm-raw"),
 dict(kind="other",about="paper",statement="The deposited stRSA maps are thresholded at 60 or 80 voxels at p 0.005 and are described as cluster-level FWER 0.05. By random-field theory the extents needed are 234 (two groups), 341 (II) and 281 (RB) voxels at the smoothness found here. Smoothness of the authors' own maps could differ, but not all of the deposited clusters reach such extents. Which correction and which mask gave the extents of 60, 70 and 80 voxels?",notebook=nb,output="claim:fig4a-rsa-interaction"),
 dict(kind="other",about="paper",statement="The flexible factorial and the F(1,348) of the behavioural and ROI tests put the group effect of 60 participants on hundreds of residual degrees of freedom. For the sound activation this makes a group effect significant in nine clusters where a t-test on participants' means finds none, although the paper reports no group effect there.",notebook=nb,output="claim:sound-activation-no-group-difference"),
 dict(kind="paper_inconsistency",statement="The multinomial regression of the deposited strategy counts gives SE = 0.350 for II against random strategies, where the paper prints 0.391 beside b = 2.239 and t = 6.391. The printed b and t agree with 0.350.",notebook=nb,output="claim:fig3a-strategy-group-difference"),
 dict(kind="methods_unavailable",statement="How was feedback after no response modelled in the univariate GLM? A regressor of its own is assumed. Left unmodelled, the left MTG is missing in II learners at p 0.001 (Figure S4A)."),
 dict(kind="methods_unavailable",statement="Which contrasts are the effects of block and the interactions of Figures 3B and 4A? The deposited maps have thresholds of F(1,290) and F(1,232), so 1 degree of freedom, while the text describes ANOVA effects with 5 and 4. A linear contrast is assumed for Figure 3B; the F test finds 3 of 9 regions."),
 dict(kind="methods_unavailable",statement="Which model and error term gave the F(5,348) and F(1,348) of the ROI ANOVAs of Figure 3C? A mixed model with an intercept per participant is assumed. A model with group and block cells only has the same degrees of freedom and gives other outcomes."),
 dict(kind="methods_unavailable",statement="Which group mask and which model, with or without a subject factor, gave the block effects within one group (Figures S5B and S5D) and the patterns of Figures 5 and 6? The outcomes of figs5b, figs5cd and fig5a-ii-increasing depend on it."),
 dict(kind="methods_unavailable",statement="For Figures 4B and 4C, is the model fit of a region one neural RDM from its voxels, as the Methods describe the ROI-based RSA, or the mean of the searchlight map over it? Which voxels form the regions, over which blocks is accuracy taken, and is r Pearson's or Spearman's? One RDM per region is assumed. The mean over spheres changes the outcomes of four claims."),
 dict(kind="methods_unavailable",statement="In which stimulus space were the decision-bound models fitted, with which start values, and what are the response assignments of the two unidimensional and two CC* models and the fixed coordinates of the minimum distance model? The normalized space is assumed. The rebuilt models agree with the deposited winners in about 70% of the 360 blocks and give RB learners more II strategies."),
]
r=dict(schema_version=3,id="feng-2021-01",datasets=[dict(archive="openneuro",id="ds003764",version="1.0.5",doi="10.18112/openneuro.ds003764.v1.0.5",relation="primary")],paper="doi:10.1016/j.neuroimage.2021.118565",date="2026-12-31",entry="feng-2021",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52992731876")),
 inputs=[dict(what="The AAL2 atlas, the ROI atlas the Methods cite (Rolls et al., 2015), for the region rule and the ROI analysis. MD5 0a913bcc934dfa2d571b3f27e6bbf48d.",source="https://www.gin.cnrs.fr/wp-content/uploads/aal2_for_SPM12.tar.gz"),
  dict(what="The MNI152NLin2009cAsym template at 2 mm with its tissue priors and brain mask, for normalization and segmentation. The five files are pinned by MD5 in ds003764.py.",source="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/"),
  dict(what="The git mirror of the snapshot, for its file list, checksums and small text files. The archive's API lists this snapshot wrongly. The images and tables are read from the archive.",source="https://github.com/OpenNeuroDatasets/ds003764 at tag 1.0.5")],
 outcomes=out,findings=F)
class D(yaml.SafeDumper): pass
D.add_representer(str,lambda d,s:d.represent_scalar("tag:yaml.org,2002:str",s,style='"' if s=="1.0.5" else None))
s=yaml.dump(r,Dumper=D,sort_keys=False,width=100,allow_unicode=True).replace("date: '2026-12-31'","date: 2026-12-31"); open("attempts/feng-2021-01.yaml","w").write(s); import re
print(len(out),sum(o.get("assumed",False) for o in out),"em dash" if "—" in s else "", re.findall(r"\brather\b",s))
E
python $TMPDIR/record.py && head -60 attempts/feng-2021-01.yaml; python - <<'E'
import json,yaml,jsonschema
d=yaml.safe_load(open("attempts/feng-2021-01.yaml")); d["date"]=str(d["date"]); print([e.message[:200] for e in jsonschema.Draft202012Validator(json.load(open("schemas/attempt.schema.json"))).iter_errors(d)])
E
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/record.py", line 1, in <module>
    import os,sys,yaml; os.chdir("entries/feng-2021"); sys.path.insert(0,os.environ["TMPDIR"]); import texts as t; os.chdir("../..")
                        ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'entries/feng-2021'
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'attempts/feng-2021-01.yaml'
```

**Agent**

The working directory had stayed inside the entry folder. Same two commands again, from the repository root.

**Agent calls Bash**

```bash
cd  && rm -f entries/feng-2021/executed; date -u; python tools/entry.py all entries/feng-2021 2>&1 | tail -30; date -u; ls -la executed/feng-2021 | head
```

**Agent calls Bash**

```bash
cd  && python $TMPDIR/record.py && head -60 attempts/feng-2021-01.yaml; python - <<'E'
import json,yaml,jsonschema
d=yaml.safe_load(open("attempts/feng-2021-01.yaml")); d["date"]=str(d["date"]); print([e.message[:200] for e in jsonschema.Draft202012Validator(json.load(open("schemas/attempt.schema.json"))).iter_errors(d)])
E
date -u
```

```
Thu Dec 31 18:35:04 UTC 2026
Installed kernelspec registry-feng-2021 in executed/feng-2021/.venv/share/jupyter/kernels/registry-feng-2021
0 error(s)
pass  reproduce_feng_2021.ipynb  (2862 s)
Thu Dec 31 19:24:03 UTC 2026
total 348
drwxr-xr-x 3 runner runner   4096 Dec 31 19:24 .
drwxr-xr-x 3 runner runner   4096 Dec 31 18:36 ..
-rw-r--r-- 1 runner runner    313 Dec 31 19:24 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 18:36 .venv
-rw-r--r-- 1 runner runner 335607 Dec 31 19:24 reproduce_feng_2021.ipynb
-rw-r--r-- 1 runner runner    167 Dec 31 19:24 result.json
```

```
39 15  []
schema_version: 3
id: feng-2021-01
datasets:
- archive: openneuro
  id: ds003764
  version: "1.0.5"
  doi: 10.18112/openneuro.ds003764.v1.0.5
  relation: primary
paper: doi:10.1016/j.neuroimage.2021.118565
date: 2026-12-31
entry: feng-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 43 more lines not kept]
```

**Agent**

The run passed in 47.7 minutes. Next I'll compare its printed output with the dry run I based the conclusions on, line by line.

**Agent calls Bash**

```bash
cat > $TMPDIR/diff.py <<'E'
import nbformat,os,re,difflib
nb=nbformat.read("executed/feng-2021/reproduce_feng_2021.ipynb",4); new={}
for i,c in enumerate(nb.cells):
    if c.cell_type=="code": new[i]="".join(o.get("text","") for o in c.outputs if o.output_type=="stream" and o.name=="stdout"); 
    if c.cell_type=="code":
        e=[o for o in c.outputs if o.output_type=="error" or (o.output_type=="stream" and o.name=="stderr")]
        if e: print("STDERR",i,c.metadata.get("tags"),str(e)[:300])
dry=re.split(r"\n#### .*\n",open(os.environ["TMPDIR"]+"/dry.txt").read())[1:]
norm=lambda s: re.sub(r"np\.(float64|float32|int64)\(([^()]*)\)",r"\2",s).rstrip()
n=0
for (i,a),b in zip(new.items(),dry):
    A,B=norm(a).splitlines(),norm(b).splitlines()
    for l in difflib.unified_diff(B,A,lineterm="",n=0):
        if l[:2] not in("--","++","@@"): print(i,nb.cells[i].metadata.get("tags"),l[:330]); n+=1
print(n,len(new),len(dry))
E
$TMPDIR/v/bin/python $TMPDIR/diff.py; git status --short | grep -v "^?? \.\|scripts"
```

```
1 None -ds003764 1.0.5: 463 large files matched to an S3 version by MD5 and size, among 1203 versions; 729 small files from the tag; 5 s
1 None +ds003764 1.0.5: 463 large files matched to an S3 version by MD5 and size, among 1203 versions; 729 small files from the tag; 6 s
5 ['sanity'] -60 participants in 0.0 min; largest process 1.4 GB
5 ['sanity'] +60 participants in 34.6 min; largest process 1.5 GB
17 ['finding-participants'] -participants.tsv in the snapshot: False ; README names Participant_info: False
17 ['finding-participants'] +participants.tsv in the snapshot: False
52 None -360 learner-by-block fits in each space, 21 to 40 answered trials each; 8.8 min
52 None +360 learner-by-block fits in each space, 21 to 40 answered trials each; 8.1 min
52 None +models and parameter counts in the deposited fit table: {'GLC': 5, 'Grid/SPC': 5, 'H Length': 4, 'H Orientation': 4, 'Optimal': 1, 'Suboptimal Length-Orientation 1': 3, 'Three Criteria Length 32': 4, 'Three Criteria Length 34': 4, 'random respnder': 0, 'random responder biased': 3}
123 ['claim:fig4b-rsa-profiles'] -(b, one RDM per region) 9 mm spheres, raw RDM, L.STG: slope II +0.0048, RB -0.0052 (group difference p = 0.044); II [-0.009 -0.004 -0.002  0.006  0.011], RB [ 0.011  0.01   0.002 -0.001 -0.009]
123 ['claim:fig4b-rsa-profiles'] +(b, one RDM per region) 9 mm spheres, raw RDM, L.STG: slope II +0.0048, RB -0.0053 (group difference p = 0.044); II [-0.009 -0.004 -0.002  0.006  0.011], RB [ 0.011  0.01   0.002 -0.001 -0.009]
130 ['claim:fig4c-ii-brain-behaviour'] -(b) dep, log RDM, same blocks, Pearson: L.STG +0.170 (p 0.368), -0.049 (p 0.799), +0.372 (p 0.043); L.IFGtri +0.086 (p 0.652), -0.034 (p 0.860), +0.072 (p 0.705)
130 ['claim:fig4c-ii-brain-behaviour'] +(b) dep, log RDM, same blocks, Pearson: L.STG +0.170 (p 0.368), -0.049 (p 0.798), +0.372 (p 0.043); L.IFGtri +0.086 (p 0.653), -0.033 (p 0.861), +0.072 (p 0.705)
130 ['claim:fig4c-ii-brain-behaviour'] -(b) dep, log RDM, all blocks, Pearson: L.STG +0.
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fixrec.py <<'E'
import os; p=os.environ["TMPDIR"]+"/record.py"; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("[-.049,.372,-.034,.072]","[-.049,.372,-.033,.072]")
r("    n=t.R[i][1]\n","""    n=t.R[i][1].replace("(-0.034 and 0.072)","(-0.033 and 0.072)")
    if i=="fig3a-ii-learners-use-ii-strategies": n+=" On log frequencies the counts are 58 II, 85 RB and 37 random with all models (65, 78 and 37 with the legend's), which would not reproduce the claim."
    if i=="fig4c-ii-brain-behaviour": n+=" The notebook's conclusion prints -0.034 for the IFG at blocks 3-4 where its output has -0.033."
""")
r(" dict(kind=\"methods_unavailable\",statement=\"How was",""" dict(kind="code_mismatch",statement="The deposited table of strategy fits (4cat_fitsummary.xlsx) gives the minimum distance model (Grid/SPC) five parameters, where the Methods give six. Its two unidimensional models are both named for one dimension (Three Criteria Length 32 and 34), where the Methods describe one per dimension. BIC, and so the winning model, depends on both.",notebook=nb,output="claim:fig3a-ii-learners-use-ii-strategies"),
 dict(kind="methods_unavailable",statement="How was""")
open(p,"w").write(s)
E
grep -n -i -o ".\{250\}unidimensional.\{250\}" paper/*.txt | sed -n 1,6p; python $TMPDIR/fixrec.py && python $TMPDIR/record.py; sed -n '/^findings/,$p' attempts/feng-2021-01.yaml | head -40; python tools/entry.py all entries/feng-2021; python tools/entry.py handover entries/feng-2021; python tools/entry.py check entries/feng-2021; ls executed/feng-2021/handover; git status --short --ignored | grep -v "^?? \.\|scripts"; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

The checks pass and the handover is written. I'll use the spare time to verify the one Methods claim I cited from memory, and to read `README.md` and `docs/design.md`, which I hadn't managed earlier.

**Agent calls Bash**

```bash
grep -n -i -o ".\{0,200\}\(UC model\|two versions\|versions of the\|six parameters\|6 parameters\|free parameters\).\{0,260\}" paper/*.txt | head -12
```

**Agent calls Bash**

```bash
wc -w README.md docs/design.md; cut -c1-700 README.md | head -120
```

**Agent calls Bash**

```bash
cut -c1-600 docs/design.md | head -220
```

```
1429 README.md
 2355 docs/design.md
 3784 total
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

[... 104 more lines not kept]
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
[... 200 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/bak && cp -r entries/feng-2021 $TMPDIR/bak/entry && mkdir -p $TMPDIR/bak/exec && cp executed/feng-2021/{.clean-run.json,result.json,reproduce_feng_2021.ipynb} $TMPDIR/bak/exec/ && cp attempts/feng-2021-01.yaml $TMPDIR/bak/
python - <<'E'
import os,re; T=os.environ["TMPDIR"]; p=T+"/texts.py"; s=open(p).read()
assert s.count("(-0.034 and 0.072)")==1; s=s.replace("(-0.034 and 0.072)","(-0.033 and 0.072)")
s,n=re.subn(r"\*\*([A-Z][^*\n]*)\*\*",r"\1",s); print("bold removed",n); open(p,"w").write(s)
p=T+"/record.py"; s=open(p).read(); i=s.index('.replace("(-0.034 and 0.072)"'); j=s.index("\n",i); s=s[:i]+s[j:]
s=re.sub(r"\n    if i==\"fig4c-ii-brain-behaviour\": n\+=.*","",s); open(p,"w").write(s)
E
(cd entries/feng-2021 && $TMPDIR/v/bin/python $TMPDIR/build.py) && python $TMPDIR/record.py
grep -n '\*\*' entries/feng-2021/README.md; python - <<'E'
import nbformat,os; a=nbformat.read("entries/feng-2021/reproduce_feng_2021.ipynb",4); b=nbformat.read(os.environ["TMPDIR"]+"/bak/entry/reproduce_feng_2021.ipynb",4)
print("code unchanged",[c.source for c in a.cells if c.cell_type=="code"]==[c.source for c in b.cells if c.cell_type=="code"]); print([c.source[:60] for c in a.cells if c.cell_type=="markdown" and "**" in c.source and not c.source.startswith("**Result:")])
print("changed md",[i for i,(x,y) in enumerate(zip(a.cells,b.cells)) if x.source!=y.source])
E
grep -n "0.034" attempts/feng-2021-01.yaml; date -u; timeout 3720 python tools/entry.py all entries/feng-2021 2>&1 | tail -5; date -u
```

```
bold removed 8
156
39 15  []
code unchanged True
[]
changed md [0, 131, 155]
498:    the cluster (420 voxels, p = 0.023). The mean fit is 0.035 against 0.025 in the left PreCG and 0.034
Thu Dec 31 19:30:27 UTC 2026
Installed kernelspec registry-feng-2021 in executed/feng-2021/.venv/share/jupyter/kernels/registry-feng-2021
0 error(s)
pass  reproduce_feng_2021.ipynb  (2771 s)
Thu Dec 31 20:18:07 UTC 2026
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import nbformat,os
f=lambda p:[ "".join(o.get("text","") for o in c.outputs if o.output_type=="stream") for c in nbformat.read(p,4).cells if c.cell_type=="code"]
a=f("executed/feng-2021/reproduce_feng_2021.ipynb"); b=f(os.environ["TMPDIR"]+"/bak/exec/reproduce_feng_2021.ipynb"); d=[(x,y) for A,B in zip(a,b) for x,y in zip(A.splitlines(),B.splitlines()) if x!=y]; print(len(d)); [print(x[:150],"|",y[:150]) for x,y in d[:12]]
E
python tools/entry.py handover entries/feng-2021 && python tools/entry.py check entries/feng-2021; ls executed/feng-2021/handover; git status --short | grep -v "^?? \.\|scripts"; git log --oneline | head -1; date -u
```

```
3
60 participants in 34.7 min; largest process 1.4 GB | 60 participants in 34.6 min; largest process 1.5 GB
360 learner-by-block fits in each space, 21 to 40 answered trials each; 6.4 min | 360 learner-by-block fits in each space, 21 to 40 answered trials each; 8.1 min
notebook time 46 min | notebook time 47 min
wrote executed/feng-2021/handover
0 error(s)
behaviour.py
ds003764.py
feng-2021.yaml
groupstats.py
imaging.py
reproduce_feng_2021.ipynb
?? attempts/feng-2021-01.yaml
?? entries/feng-2021/
eb2515b2 Agent run on feng-2021: claims-check (success)
Thu Dec 31 20:22:28 UTC 2026
```

**Agent**

# Report: feng-2021, author run

I tested all 39 claims from the raw images and events: 21 are reproduced, 8 partially reproduced, 10 not reproduced and none blocked. The entry passes its checks, the final clean run passed and the handover is written. Nothing was committed, and I did not verify my own work.

- **Entry:** `entries/feng-2021/`
- **Record:** `attempts/feng-2021-01.yaml`

## 1. Outcomes

(A) marks the 15 outcomes that rest on a stated assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1c-accuracy-increases | reproduced | II .314 to .460, RB .282 to .450; t 5.38 and 6.60 |
| accuracy-main-effect-block | reproduced | F 26.64, as in the paper |
| accuracy-no-group-difference | reproduced | F 1.434, p .232; interaction p .612 |
| rt-increases-over-blocks | not reproduced | falls, 1278 to 1238 ms, p .147 |
| rt-rb-slower | reproduced | 1293 against 1206 ms, p .007 |
| rt-no-interaction | reproduced | p .155 |
| brsa-increases-over-blocks | reproduced | F 30.7 |
| brsa-no-group-difference | reproduced | p .124; interaction p .64 |
| rdm-ii-rb-correlation | reproduced | r .9965 (log), .965 (raw) |
| fig3a-ii-learners-use-ii-strategies | partially (A) | chi-square 20.9, paper 25.7 |
| fig3a-rb-learners-use-rb-strategies | partially (A) | chi-square 14.9, paper 70.5 |
| fig3a-strategy-group-difference | partially (A) | b .873, .704, -.170 |
| outlier-scans | partially | 0.90%, paper 1.75%; no group difference |
| figs4a-feedback-activation | reproduced (A) | 7 of 7 regions in both groups |
| feedback-no-group-difference | reproduced | no cluster |
| figs4b-feedback-valence-striatum | reproduced | 4 of 4 in both groups |
| feedback-valence-no-group-difference | reproduced | no cluster |
| fig3b-feedback-group-by-block | reproduced (A) | 9 of 9 with a linear contrast, 3 of 9 with F(5) |
| fig3c-roi-main-effect-block | partially (A) | STG only |
| fig3c-roi-interaction | partially (A) | putamen, IPL and PreCG |
| fig3c-roi-no-group-effect | reproduced (A) | smallest p .109 |
| fig3c-direction-of-change | reproduced | every variant agrees |
| figs5a-sound-activation-ii | reproduced | 15 of 15 |
| figs5b-sound-activation-decreases-ii | reproduced (A) | 2 of 2 |
| figs5cd-sound-activation-rb | partially (A) | network 15 of 15, decrease 2 of 3 |
| sound-activation-no-group-difference | not reproduced | 9 group clusters by the paper's test, none by a t-test on participants' means |
| fig4a-rsa-main-effect-block | not reproduced | at most 4 of 9 |
| fig4a-rsa-main-effect-group | reproduced | both regions, every reading |
| fig4a-rsa-interaction | not reproduced | 0 of 2 |
| fig4b-rsa-profiles | reproduced (A) | signs as in the paper in both regions |
| rsa-slope-ii-faster | not reproduced | no cluster |
| fig4c-ii-brain-behaviour | not reproduced (A) | only STG at blocks 5-6, r .372 |
| fig4c-ii-correlation-grows | partially (A) | STG only |
| fig4c-rb-no-brain-behaviour | reproduced (A) | smallest p .051 |
| fig5a-ii-increasing | not reproduced (A) | 0 of 7 |
| fig5a-ii-no-other-pattern | reproduced | no cluster, but low power |
| fig6a-rb-decreasing | not reproduced | 0 of 3 |
| fig6b-rb-inverted-u | not reproduced | 0 of 5 on the main reading |
| fig6c-rb-increasing | not reproduced | 0 of 3 |

## 2. Dataset, assumptions and questions

**Dataset (five minor findings)**
- `stim.RT` and `stim.ACC` are 0 for the 693 trials without a response, and the sidecar does not say so.
- The headers give 3.5 mm slice spacing; the paper's slices and gap imply 4.6 mm. A fit to the T1 supports the headers.
- Every event duration is 0.
- There is no `participants.tsv`; the same information is in a sourcedata spreadsheet.
- `metadata/` duplicates `derivatives/`.

**Paper and its code**
- **Response times:** the paper's values come out exactly only when missed trials are averaged in as 0 ms. The reported rise reflects fewer misses, not slower responses.
- **Perceptual RDMs:** the deposited ones use raw frequencies; the Methods say log.
- **Cluster extents:** the deposited stRSA maps use 60 to 80 voxels. Family-wise correction asks for 234 to 341 voxels at the smoothness I found.
- **Group effects:** they are tested against error that is not between participants.
- **Strategy fits:** the deposited table differs from the Methods in parameter counts and in its unidimensional models.
- **Misprint:** one standard error is printed as .391; the paper's counts give .350.

**Main assumptions, each also a question for the authors**
- Feedback after no response has its own regressor.
- Figure 3B uses a linear block contrast.
- The ROI ANOVAs are mixed models.
- The group mask and subject factor behind Figures S5, 5 and 6 are my choice.
- Figures 4B and 4C use one RDM per region, as the Methods describe. The mean over spheres would change all four of those outcomes.
- The strategy models were fitted on the normalized stimulus space, and I rebuilt their exact form.

**Questions to a reader:** none.

## 3. Protocol points

1. The OpenNeuro API lists files of other directories for this snapshot. I took the file list from the git tag and matched each file to its S3 version by size and MD5.
2. The protocol does not say whether deposited derivatives may settle open methods. I used them for that, as references, and as the Figure 4B and 4C regions, but never as an outcome.
3. It is unclear whether "under one combination of readings" also covers a partial outcome. I used one reading for all four ROI claims, so `fig4c-ii-brain-behaviour` is not reproduced; under the other reading it would be partial.
4. The claims file has no reading for F tests with one degree of freedom, which the deposited maps show. I ran both.
5. A claim of absence is judged on the paper's test even when its error term is wrong. I followed that and showed the cleaner test.
6. There is no rule for replacing SPM12, which needs MATLAB. I wrote equivalents and recorded normalization as a substitution.
7. Any text edit in an entry forces a full rerun. I reran once to remove bold labels and correct one digit.
8. The example entry uses bold labels, which your brief forbids. I followed the brief.

## 4. Runtime and failures

- **Runtime:** the final run took 46 minutes, 35 of them imaging, at about 1.4 GB per process. The two full runs printed identical results.
- **ANTs:** too slow for 60 participants, so I wrote the registration myself.
- **First coregistration:** it was wrong; I fixed it before any group analysis.
- **Coverage:** the mask of voxels present in all 60 participants keeps only about a third of the putamen and little of the pallidum, which limits what can be found there.

## End of run

105 turns, 257 minutes, $11.59 at API prices, result: success.
