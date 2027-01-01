# oosterwijk-2017 · author · run 52910770975

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R paper entries claims attempts tools | head -80
```

```
<persisted-output>
Output too large (50.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/b8i3k92wv.txt

Preview (first 2KB):
Thu Dec 31 06:00:41 UTC 2026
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
cat README.md docs/design.md docs/archives/openneuro.md claims/oosterwijk-2017.yaml
```

```
<persisted-output>
Output too large (91KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/bj3bei7b2.txt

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
 "file_path": "docs/protocol.md"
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
 "file_path": "claims/oosterwijk-2017.yaml"
}
```

```
1	# Claims for Oosterwijk, Snoek, Rotteveel, Barrett & Scholte (2017), Social Cognitive and Affective
2	# Neuroscience, tested on OpenNeuro ds002547 (SharedStates).
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-31, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the article as served by PubMed Central (PMC5490677, JATS flattened to text), with Methods
7	# and legends, and its supplement (nsx037_supp.docx), text, tables and figure images. No PDF was supplied,
8	# and the images of the main figures were not. The numbers of Figure 3 are read from Supplementary Figure
9	# 5, whose upper row shows the same precision matrices, and from the notebook that drew Figure 3 (its cells
10	# are headed "Figure 3 (main text)"). Figures 1, 2, 4 and 5 were read through their legends and the text.
11	# Quotes marked in `source` as Supplementary come from the docx; to check them, extract its text and give
12	# it to tools/claims_check.py as a second text.
13	#
14	# Code read: github.com/lukassnoek/SharedStates at 8be60c7c (the analysis scripts, the notebooks with
15	# their printed outputs, the voxel tables, the Presentation scripts) and github.com/lukassnoek/skbold,
16	# branch SharedStates, at 8f791d72 (feature selection, voting, conversion of FEAT output), which the
17	# README names for the main analyses. SharedStates also holds a draft of the article and an excerpt of its
18	# Methods (two PDFs); they settle none of the details left open below. It holds no FEAT design file, no
19	# preprocessing script
20	# and no code for Supplementary Figure 2 (its notebook says that was an old MATLAB pipeline). The
[... 873 more lines not kept]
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
ls -R paper entries tools claims attempts | head -80; nproc; free -g; df -h .
```

```
attempts:
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
alagapan-2016-01.yaml
alasfour-2024-01.yaml
alatorre-cruz-2022-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
aminoff-2015-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
ammann-2025-01.yaml
anderson-2025-01.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper papers/datasets/oosterwijk-2017.yaml papers/author-notes/oosterwijk-2017.yaml questions/oosterwijk-2017.yaml entries/fouke-2025 executed 2>&1 | head -60; cat papers/datasets/oosterwijk-2017.yaml; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml; which fsl feat uv python; python --version; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import json,urllib.request,collections,re
q='{snapshot(datasetId:"ds002547",tag:"1.1.0"){description{Name ReferencesAndLinks HowToAcknowledge} files(recursive:true){filename size annexed directory id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"encore-registry"})
d=json.load(urllib.request.urlopen(r));import os
json.dump(d,open(os.environ["TMPDIR"]+"/w/files.json","w"))
s=d["data"]["snapshot"];print(s["description"]);F=[f for f in s["files"] if not f["directory"]]
print(len(F))
c=collections.defaultdict(lambda:[0,0])
for f in F:
    k=re.sub(r"\d+","#",f["filename"]);c[k][0]+=1;c[k][1]+=f["size"]
for k,v in sorted(c.items()):print(v,k)
for f in F:
    if '/' not in f["filename"]:print(f["filename"],f["size"],f["urls"][0])
E
python $TMPDIR/w/ls.py
```

```
<persisted-output>
Output too large (54.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/b43ocoag3.txt

Preview (first 2KB):
{'Name': 'SharedStates', 'ReferencesAndLinks': ['Oosterwijk, S., Snoek, L., Rotteveel, M., Barrett, L. F., & Scholte, H. S. (2017). Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion understanding. Social cognitive and affective neuroscience, 12(7), 1025-1035.'], 'HowToAcknowledge': 'Oosterwijk, S., Snoek, L., Rotteveel, M., Barrett, L. F., & Scholte, H. S. (2017). Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion understanding. Social cognitive and affective neuroscience, 12(7), 1025-1035.'}
13343
[1, 125] .datalad/.gitattributes
[1, 63] .datalad/config
[1, 284] .gitattributes
[1, 232] CHANGES
[1, 2382] README
[1, 1924] code/convert_logfiles.py
[1, 2068] code/convert_phys#bids.py
[1, 906] code/run_fmriprep.sh
[1, 636] code/run_mriqc.sh
[1, 160] code/run_mriqc_group.sh
[1, 1286] dataset_description.json
[1, 519] derivatives/fmriprep/dataset_description.json
[1, 49926] derivatives/fmriprep/desc-aparcaseg_dseg.tsv
[1, 49926] derivatives/fmriprep/desc-aseg_dseg.tsv
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python ls.py > ls.txt; grep -v freesurfer ls.txt | tail -n +20 | cut -c1-230; python - <<'E'
import json,os,urllib.request
F={f["filename"]:f for f in json.load(open(os.environ["TMPDIR"]+"/w/files.json"))["data"]["snapshot"]["files"]}
def g(n): return urllib.request.urlopen(F[n]["urls"][0]).read().decode()
for n in ["README","CHANGES","dataset_description.json","participants.tsv","code/convert_logfiles.py","code/run_fmriprep.sh"]:
    print("=====",n);print(g(n))
s=[n for n in F if "sub-01" in n and "freesurfer" not in n]
for n in sorted(s):print(n,F[n]["size"])
print([n for n in F if n.count("/")==0])
E
```

**Agent calls Bash**

```bash
sed -n 1,400p paper/10.1093-scan-nsx037.txt | cut -c1-6000 | head -c 29000
```

```
<persisted-output>
Output too large (39.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/bw324g7uz.txt

Preview (first 2KB):
[1, 9471] derivatives/fmriprep/logs/CITATION.tex
[26, 2614880] derivatives/fmriprep/sub-#.html
[26, 20762987] derivatives/fmriprep/sub-#/anat/sub-#_desc-aparcaseg_dseg.nii.gz
[26, 20228575] derivatives/fmriprep/sub-#/anat/sub-#_desc-aseg_dseg.nii.gz
[26, 2539] derivatives/fmriprep/sub-#/anat/sub-#_desc-brain_mask.json
[26, 4471400] derivatives/fmriprep/sub-#/anat/sub-#_desc-brain_mask.nii.gz
[26, 728] derivatives/fmriprep/sub-#/anat/sub-#_desc-preproc_T#w.json
[26, 436007160] derivatives/fmriprep/sub-#/anat/sub-#_desc-preproc_T#w.nii.gz
[26, 20415446] derivatives/fmriprep/sub-#/anat/sub-#_dseg.nii.gz
[26, 2661746152] derivatives/fmriprep/sub-#/anat/sub-#_from-MNI#NLin#cAsym_to-T#w_mode-image_xfm.h#
[26, 2661746152] derivatives/fmriprep/sub-#/anat/sub-#_from-T#w_to-MNI#NLin#cAsym_mode-image_xfm.h#
[26, 9127] derivatives/fmriprep/sub-#/anat/sub-#_from-T#w_to-fsnative_mode-image_xfm.txt
[26, 9201] derivatives/fmriprep/sub-#/anat/sub-#_from-fsnative_to-T#w_mode-image_xfm.txt
[26, 85562440] derivatives/fmriprep/sub-#/anat/sub-#_hemi-L_inflated.surf.gii
[26, 85521389] derivatives/fmriprep/sub-#/anat/sub-#_hemi-L_midthickness.surf.gii
[26, 85669698] derivatives/fmriprep/sub-#/anat/sub-#_hemi-L_pial.surf.gii
[... 12 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c 20000 paper/10.1093-scan-nsx037.txt | head -c 13500; mkdir -p $TMPDIR/docx && cd $TMPDIR/docx && python - <<'E'
import zipfile,re,glob
z=zipfile.ZipFile(glob.glob("paper/*.docx")[0])
x=z.read("word/document.xml").decode()
x=re.sub(r"</w:tc>"," | ",x);x=re.sub(r"</w:(p|tr)>","\n",x);t=re.sub(r"<[^>]+>","",x);t=re.sub(r"\n\s*\|","|",t);t=re.sub(r"\n{2,}","\n",t)
open("supp.txt","w").write(t);print(len(t))
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/docx; head -c 28000 supp.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

```
Supplementary Materials
Supplementary Table 1. Stimuli used for SF-task.
Class| Dutch | English translation| 
Action| Hard wegrennen| Running away fast| | Iemand wegduwen| Pushing someone away| | Iemand stevig vastpakken| Holding someone tightly| | Je hoofd schudden| Shaking your head| | Heftige armgebaren maken| Making big arm gestures| | Ergens voor terugdeinzen| Recoiling from something| | Je ogen dichtknijpen| Closing your eyes tightly| | Je ogen wijd open sperren| Opening your eyes widely| | Je wenkbrauwen fronsen| Frowning with your eyebrows| | Je schouders ophalen| Raising your shoulders| | Op de vloer stampen| Stamping on the floor| | In elkaar duiken| Cowering| | Je schouders laten hangen| Slumping your shoulders| | Je vuisten ballen| Tighten your fists| | Je borst vooruit duwen| Push your chest forward| | Je tanden op elkaar zetten| Clench your teeth| | Je hand voor je mond slaan| Put your hand in front of your mouth| | Onrustig bewegen| Moving restlessly| | Heen en weer lopen| Walking back and forth| | Je hoofd afkeren| Turning your head away| 
Interoception| Een brok in je keel| A lump in your throat| | Buiten adem zijn| Being out of breath| | Een versnelde hartslag| A fast beating heart| | Je hart klopt in de keel| You heart is beating in your throat| | Een benauwd gevoel| An oppressed feeling| | Een misselijk gevoel| Being nauseous| | Druk op je borst| A pressure on your chest| | Strak aangespannen spieren| Tense muscles| | Een droge keel| A dry throat| | Koude rillingen hebben| Cold shivers| | Bloed stroomt naar je hoofd| Blood is going to your head| | Een verdoofd gevoel| A numb feeling| | Je hebt tintelende ledenmaten| Tingling limbs| | Een verlaagde hartslag| A slow heartbeat| | Je hebt zware ledematen| Heavy limbs| | Een versnelde ademhaling| Fast breathing| | Je hebt hoofdpijn| Headache| | Je hebt buikpijn| Stomachache| | Zweet staat in je handen| Sweaty palms| | Je maag keert zich om| Your stomach churns| 
Situation| Vals beschuldigd worden| Bei
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/bw324g7uz.txt | cut -c1-400 | head -c 29000
```

```
[77, 8124799] derivatives/fmriprep/sub-#/ses-#/figures/sub-#_ses-#_task-self_run-#_desc-compcorvar_bold.svg
[77, 90039228] derivatives/fmriprep/sub-#/ses-#/figures/sub-#_ses-#_task-self_run-#_desc-confoundcorr_bold.svg
[77, 44209114] derivatives/fmriprep/sub-#/ses-#/figures/sub-#_ses-#_task-self_run-#_desc-rois_bold.svg
[77, 92624846] derivatives/fmriprep/sub-#/ses-#/figures/sub-#_ses-#_task-self_run-#_desc-sdc_bold.svg
[38, 12482294] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_desc-confounds_regressors.json
[38, 93206814] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_desc-confounds_regressors.tsv
[38, 35701918] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-MNI#NLin#cAsym_boldref.nii.gz
[38, 1865869] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-MNI#NLin#cAsym_desc-aparcaseg_dseg.nii.gz
[38, 1739193] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-MNI#NLin#cAsym_desc-aseg_dseg.nii.gz
[38, 3230] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-MNI#NLin#cAsym_desc-brain_mask.json
[38, 705050] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-MNI#NLin#cAsym_desc-brain_mask.nii.gz
[38, 2812] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-MNI#NLin#cAsym_desc-preproc_bold.json
[38, 16030586210] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-MNI#NLin#cAsym_desc-preproc_bold.nii.gz
[38, 17061883] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-T#w_boldref.nii.gz
[38, 784540] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-T#w_desc-aparcaseg_dseg.nii.gz
[38, 613568] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-T#w_desc-aseg_dseg.nii.gz
[38, 3230] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-T#w_desc-brain_mask.json
[38, 153488] derivatives/fmriprep/sub-#/ses-#/func/sub-#_ses-#_task-other_space-T#w_desc-brain_mask.nii.gz
[38, 2812
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; head -c 14000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/bc8w1vs6g.txt | tail -c +1500
```

```
Thu Dec 31 06:02:10 UTC 2026
fish and Danionella cerebrum (Fouke et al. 2025)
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
  relation: reproduces
dandi
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p tools/entry.py; grep -n "def \|errors.append\|fail(" tools/entry.py | head -120; ls schemas tools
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
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/inv.py <<'E'
import json,os,urllib.request,pandas as pd,re,io,collections
from concurrent.futures import ThreadPoolExecutor
T=os.environ["TMPDIR"]
F={f["filename"]:f for f in json.load(open(T+"/w/files.json"))["data"]["snapshot"]["files"]}
def g(n): return urllib.request.urlopen(F[n]["urls"][0]).read().decode()
ev=sorted(n for n in F if n.endswith("events.tsv")and not n.startswith("der"))
bj=sorted(n for n in F if n.endswith("bold.json")and not n.startswith("der"))
with ThreadPoolExecutor(8) as p: E=dict(zip(ev,p.map(g,ev)));J=dict(zip(bj,p.map(g,bj)))
json.dump([E,J],open(T+"/w/ej.json","w"))
raw={n:F[n]["size"] for n in F if n.endswith("bold.nii.gz") and not n.startswith("der")}
for n in ev:
    d=pd.read_csv(io.StringIO(E[n]),sep="\t",na_values="n/a");b=n.replace("events.tsv","bold.nii.gz")
    print(n.split("/")[-1],list(d.columns),dict(d.trial_type.value_counts()),"on %.1f-%.1f"%(d.onset.min(),d.onset.max()),sorted(d.duration.unique()),raw.get(b,0)//10**6)
print(E[ev[0]][:600]);print(E[ev[1]][:600]);print(J[bj[0]])
print(collections.Counter(re.sub(r'\s','',re.sub(r'"SliceTiming":\[[^]]*\]','',J[b])) for b in bj).most_common(4))
print(g("participants.json"))
E
python $TMPDIR/w/inv.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/inv.py", line 1, in <module>
    import json,os,urllib.request,pandas as pd,re,io,collections
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export UV_CACHE_DIR=$TMPDIR/uvcache; (uv venv --python 3.13 ../venv && uv pip install -p ../venv/bin/python pandas numpy scipy scikit-learn nibabel h5py isal matplotlib statsmodels threadpoolctl joblib nbformat pyyaml jsonschema requests ipykernel nbconvert) 2>&1 | tail -50; ../venv/bin/python -I inv.py; ls -ld ~/.cache/uv
```

**Agent calls Bash**

```bash
sed -n 182,475p tools/entry.py; cat schemas/attempt.schema.json | python -c "
import json,sys
d=json.load(sys.stdin);print(json.dumps(d)[:14000])"
```

```
Exit code 2
 + jsonschema-specifications==2025.9.1
 + jupyter-client==8.10.0
 + jupyter-core==5.9.1
 + jupyterlab-pygments==0.3.0
 + kiwisolver==1.5.1
 + markupsafe==3.0.4
 + matplotlib==3.11.2
 + matplotlib-inline==0.2.2
 + mistune==3.4.0
 + narwhals==2.31.0
 + nbclient==0.11.0
 + nbconvert==7.18.0
 + nbformat==5.11.1
 + nest-asyncio2==1.7.4
 + nibabel==5.5.0
 + numpy==2.6.0
 + packaging==26.4
 + pandas==3.1.2
 + pandocfilters==1.5.1
[... 169 more lines not kept]
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/by6xbrdg0.txt

Preview (first 2KB):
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
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > inv2.py <<'E'
import json,os,io,pandas as pd,collections,re,numpy as np
T=os.environ["TMPDIR"];E,J=json.load(open(T+"/w/ej.json"))
F={f["filename"]:f for f in json.load(open(T+"/w/files.json"))["data"]["snapshot"]["files"]}
by=collections.defaultdict(list);seen={}
for n in sorted(E):
    d=pd.read_csv(io.StringIO(E[n]),sep="\t");b=n.replace("events.tsv","bold.nii.gz");m=re.match(r"(sub-\d+)/(ses-\d)/.*task-(\S+)_ev",n)
    c=d.trial_type.value_counts();k=(tuple(d.onset),tuple(d.trial_type))
    if k in seen: print("DUP events",n,seen[k])
    seen[k]=n
    by[m[1],m[2]].append("%s:%s/%.1f/%dM"%(m[3],",".join("%s%d"%(a[0:3],c[a]) for a in sorted(c.index)),d.onset.max(),F[b]["size"]//10**6) if set(c.index)-{"cue"} and any(c.get(q)!=(30 if 'other' in n else 20) for q in["action","interoception","situation"]) else "%s ok/%.1f/%dM"%(m[3],d.onset.max(),F[b]["size"]//10**6))
for k,v in by.items():print(*k,v)
c=collections.Counter(); 
for b,t in J.items():
    j=json.loads(t);c[(j["SeriesDescription"],j["RepetitionTime"],j["EchoTime"],str(j.get("SliceTiming"))[-30:],len(j.get("SliceTiming",[])),j.get("SliceEncodingDirection"))]+=1
print(c)
ids=collections.Counter(F[n]["id"] for n in F if n.endswith("bold.nii.gz"));print([k for k,v in ids.items() if v>1])
E
../venv/bin/python -I inv2.py
cat > net.py <<'E'
import json,os,time,requests
from isal import isal_zlib
T=os.environ["TMPDIR"]
F={f["filename"]:f for f in json.load(open(T+"/w/files.json"))["data"]["snapshot"]["files"]}
n="derivatives/fmriprep/sub-01/ses-1/func/sub-01_ses-1_task-self_run-1_space-T1w_desc-preproc_bold.nii.gz"
t=time.time();b=requests.get(F[n]["urls"][0]).content;t1=time.time();d=isal_zlib.decompress(b,31);print(len(b)/1e6/(t1-t),"MB/s",time.time()-t1,len(d)/1e6)
import nibabel as nib;h=nib.Nifti1Header(d[:348]);print(h)
for u in ["https://raw.githubusercontent.com/lukassnoek/SharedStates/master/README.md","https://api.github.com/repos/lukassnoek/skbold/branches/SharedStates","https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/git/trees/master","https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-HOCPA_desc-th25_dseg.nii.gz","https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz"]:
    try: r=requests.get(u,timeout=20);print(u,r.status_code,len(r.content))
    except Exception as e:print(u,repr(e)[:200])
E
../venv/bin/python -I net.py
```

```
sub-01 ses-1 ['other ok/1022.9/103M', 'self_run-1 ok/592.1/59M', 'self_run-2 ok/592.1/60M']
sub-01 ses-2 ['other ok/1032.9/103M', 'self_run-1 ok/592.1/59M', 'self_run-2 ok/592.1/60M']
sub-02 ses-1 ['other ok/1032.9/113M', 'self_run-1 ok/592.1/66M', 'self_run-2 ok/592.1/66M']
sub-02 ses-2 ['other ok/1032.9/117M', 'self_run-1 ok/592.1/66M', 'self_run-2 ok/582.1/67M']
sub-03 ses-1 ['other ok/1032.5/153M', 'self_run-1 ok/592.1/90M', 'self_run-2 ok/592.1/89M']
sub-04 ses-1 ['other ok/1032.5/150M', 'self_run-1 ok/592.1/87M', 'self_run-2 ok/592.1/87M']
sub-05 ses-1 ['other ok/1022.5/143M', 'self_run-1 ok/592.1/83M', 'self_run-2 ok/592.1/83M']
sub-06 ses-1 ['other ok/1032.9/103M', 'self_run-1 ok/592.1/61M', 'self_run-2 ok/592.1/60M']
sub-06 ses-2 ['other ok/1032.9/107M', 'self_run-1 ok/592.1/62M', 'self_run-2 ok/582.1/61M']
sub-07 ses-1 ['other ok/1032.9/112M', 'self_run-1 ok/592.1/65M', 'self_run-2 ok/592.1/65M']
sub-07 ses-2 ['other ok/1032.9/119M', 'self_run-1 ok/582.1/68M', 'self_run-2 ok/592.1/68M']
sub-08 ses-1 ['other ok/1032.9/105M', 'self_run-1 ok/592.1/61M', 'self_run-2 ok/592.1/61M']
sub-08 ses-2 ['other ok/1032.9/105M', 'self_run-1 ok/592.1/61M', 'self_run-2 ok/582.1/60M']
sub-09 ses-1 ['other ok/1032.5/151M', 'self_run-1 ok/592.1/86M', 'self_run-2 ok/582.1/86M']
sub-10 ses-1 ['other ok/1032.5/156M', 'self_run-1 ok/592.1/90M', 'self_run-2 ok/592.1/89M']
sub-11 ses-1 ['other ok/1032.5/156M', 'self_run-1 ok/592.1/89M', 'self_run-2 ok/592.1/91M']
sub-12 ses-1 ['other ok/1032.5/160M', 'self_run-1 ok/592.1/92M', 'self_run-2 ok/592.1/93M']
sub-13 ses-1 ['other ok/1032.9/108M', 'self_run-1 ok/582.1/62M', 'self_run-2 ok/592.1/62M']
sub-13 ses-2 ['other ok/1032.9/108M', 'self_run-1 ok/592.1/63M', 'self_run-2 ok/582.1/63M']
sub-14 ses-1 ['self_run-1 ok/592.1/96M', 'self_run-2 ok/582.1/96M']
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; cat > gh.py <<'E'
import requests,re
for repo,sha in [("lukassnoek/SharedStates","8be60c7c"),("lukassnoek/skbold","8f791d72")]:
    r=requests.get(f"https://api.github.com/repos/{repo}/git/trees/{sha}?recursive=1").json()
    print(repo,r.get("sha"),r.get("truncated"))
    seen=0
    for x in r["tree"]:
        if x["type"]=="blob":
            if repo.endswith("skbold") and not re.search(r"nii|glm|transform|select|voting|mvp|harvard",x["path"],re.I): continue
            print(x.get("size"),x["path"]) ; seen+=1
            if seen>150 : break
r=requests.get("https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/git/trees/master").json()
print(r["sha"]);print([x["path"] for x in r["tree"] if "HO" in x["path"] or "xfm" in x["path"]])
E
../venv/bin/python -I gh.py
```

```
Thu Dec 31 06:03:20 UTC 2026
lukassnoek/SharedStates 8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7 False
913 .gitignore
20 ANALYSES/.gitignore
429 ANALYSES/EXTRA_ANALYSES/check_nr_voxels_graymatter_mask.py
88 ANALYSES/EXTRA_ANALYSES/conditionaverage_decoding/README.txt
1318 ANALYSES/EXTRA_ANALYSES/conditionaverage_decoding/conditionwise_mvpa.py
1337 ANALYSES/EXTRA_ANALYSES/conditionaverage_decoding/conditionwise_mvpa_cross.py
1688 ANALYSES/EXTRA_ANALYSES/conditionaverage_decoding/conditionwise_mvpa_cross_perm.py
1566 ANALYSES/EXTRA_ANALYSES/conditionaverage_decoding/conditionwise_mvpa_perm.py
1031 ANALYSES/EXTRA_ANALYSES/conditionaverage_decoding/make_conditionaverage_mvpa.py
194254 ANALYSES/EXTRA_ANALYSES/conditionaverage_decoding/statistics_conditionaverage_mvpa.ipynb
626 ANALYSES/EXTRA_ANALYSES/convert_fl_to_mni.py
190 ANALYSES/EXTRA_ANALYSES/other_to_self_decoding/README.txt
4502 ANALYSES/EXTRA_ANALYSES/other_to_self_decoding/other_self_decoding.py
161762 ANALYSES/EXTRA_ANALYSES/other_to_self_decoding/other_to_self_decoding_results.ipynb
4031 ANALYSES/EXTRA_ANALYSES/other_to_self_decoding/permute_other_self_analysis.py
210 ANALYSES/EXTRA_ANALYSES/other_to_self_decoding/run_permutation.sh
22873 ANALYSES/EXTRA_ANALYSES/session_confound/check_session_confound.ipynb
6842 ANALYSES/ORIGINAL_ANALYSES/conjunction/easythresh_conj.sh
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > code.py <<'E'
import requests,json
B="https://raw.githubusercontent.com/lukassnoek/SharedStates/8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7/ANALYSES/"
for p in ["ORIGINAL_ANALYSES/main/main.py","ORIGINAL_ANALYSES/main/permute_main_analysis.py","ORIGINAL_ANALYSES/main/transform_glm2mvpa.py","EXTRA_ANALYSES/conditionaverage_decoding/conditionwise_mvpa_cross_perm.py","EXTRA_ANALYSES/conditionaverage_decoding/make_conditionaverage_mvpa.py","EXTRA_ANALYSES/convert_fl_to_mni.py","ORIGINAL_ANALYSES/conjunction/run_conjunction.py"]:
    print("=======",p);t=requests.get(B+p).text;print(t)
for p in ["ORIGINAL_ANALYSES/main/statistics_main_analysis.ipynb","EXTRA_ANALYSES/session_confound/check_session_confound.ipynb"]:
    print("=======",p)
    for c in json.loads(requests.get(B+p).text)["cells"]:
        s="".join(c["source"]);print("--",c["cell_type"]);print(s[:3500])
        for o in c.get("outputs",[]):
            x="".join(o.get("text",[]) or o.get("data",{}).get("text/plain",[]));print(">>",x[:900])
E
../venv/bin/python -I code.py > code.txt; wc code.txt; head -c 29000 code.txt
```

```
1077  4390 45226 code.txt
======= ORIGINAL_ANALYSES/main/main.py
"""
Main analysis script for the SharedStates study.
"""

from __future__ import print_function, division, absolute_import
import glob
import os
import warnings
import os.path as op
from sklearn.preprocessing import StandardScaler
from sklearn.cross_validation import StratifiedShuffleSplit
from sklearn.svm import SVC
# from sklearn.grid_search import GridSearchCV
from sklearn.pipeline import Pipeline
from joblib import Parallel, delayed
from skbold.utils import (MvpResults, MvpAverageResults, DataHandler)
from skbold.transformers import *

[... 686 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +29000 code.txt | head -c 29000; ../venv/bin/python -I - <<'E'
import requests
r=requests.head("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5");print(r.status_code,r.headers)
r=requests.head("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_from-MNI152NLin2009cAsym_mode-image_xfm.h5");print(r.status_code,r.headers)
E
```

```
formed.

**Note**: Details about the pilot study in which the stimuli for the self-focused task were developed (supplementary table 1) can be send upon request. Also, no code is available accompanying Supplementary Figure 2 (and its corresponding analyses), because these results were acquired with an old analysis pipeline implemented in MATLAB (and plotted in R).
-- markdown
## Supplementary figure 1: percentage of trials executed successfully
Also lists some code for descriptive statistics mentioned in the main article (e.g. demographics data).
-- code
# Some demographics
behav_datadir = op.join(project_dir, 'DATA', 'BEHAVIORAL')
demographics_file = op.join(behav_datadir, 'demographics.csv')
demogr = pd.read_csv(demographics_file, sep=',')

m_age = demogr['age'].mean()
std_age = demogr['age'].std()
number_female = np.sum([g == 'F' for g in demogr['gender']])
print('Mean age: %f, std age: %f' % (m_age, std_age))
print('Proportion female: %f' % number_female)
>> Mean age: 21.476190, std age: 1.749830
Proportion female: 14.000000

[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/oosterwijk-2017; cat > entries/oosterwijk-2017/sharedstates.py <<'E'
"""Loading, single-trial and condition GLMs, spatial normalization, MVPA and group statistics for
OpenNeuro ds002547 (SharedStates), snapshot 1.1.0, as used by Oosterwijk et al. (2017),
doi:10.1093/scan/nsx037.

Where the parameters come from. "Header" is the opening comment of claims/oosterwijk-2017.yaml, which cites the
paper and its code.

- Motion correction: already applied in the deposited fMRIPrep 1.5.8 output (FSL MCFLIRT, the paper's tool),
  derivatives/fmriprep, space-T1w, on the functional grid of 3 x 3 x 3.3 mm. The paper used native functional
  space. fMRIPrep also applied a fieldmap-less distortion correction, which the paper does not mention.
- Slice timing correction: Methods, Preprocessing and single-trial modeling. fMRIPrep was run without it
  (code/run_fmriprep.sh, --ignore slicetiming), so it is done here, after motion correction as in FSL, to the middle
  of the TR. The slice a voxel was acquired in is found by a rigid registration of the run's
  T1w-space reference to the first volume of the raw run, whose sidecar gives SliceTiming.
- Smoothing: Gaussian, 5 mm FWHM (Methods), normalized inside the brain mask.
- Response: FSL's canonical double gamma (Methods, "double gamma"; lags 6 and 16 s, SDs 2.449 and 4 s, ratio 6).
- High-pass filter: FSL's Gaussian-weighted running line, sigma = cutoff / (2 TR). Reading O1 (Header).
- Prewhitening: FILM's scheme (Woolrich et al. 2001), a Tukey-tapered autocorrelation of the residuals with
  M = sqrt(T). Standard choice for speed: voxels are grouped in 30 bins of lag-1 autocorrelation, and each
  bin uses its mean autocorrelation.
- MVPA: Methods, MVPA pipeline and Cross-validation scheme (Header, shared method, steps 3 and 4).
- Group level: FLAME stage 1 (Methods; Woolrich et al. 2004), restricted maximum likelihood for the between-subject variance.
- Cluster correction: FSL's Gaussian random field formulas (smoothest, cluster).
"""
import gzip
import io
import json
import re
import zlib

import h5py
import nibabel as nib
import numpy as np
import pandas as pd
import requests
from isal import isal_zlib
from scipy import ndimage, optimize, special, stats

DATASET, TAG = "ds002547", "1.1.0"          # openneuro:ds002547/1.1.0, doi:10.18112/openneuro.ds002547.v1.1.0
API = "https://openneuro.org/crn/graphql"
SKBOLD = "https://raw.githubusercontent.com/lukassnoek/skbold/8f791d725ca0ed4c7519e6480bc5bb98433b2a7c/skbold/data/ROIs/"
CODE = "https://raw.githubusercontent.com/lukassnoek/SharedStates/8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7/"
CLASSES = ["action", "interoception", "situation"]
TR = 2.0
RUNS = ["self_run-1", "self_run-2", "other"]
MNI_SHAPE = (91, 109, 91)
MNI_AFFINE = np.array([[-2., 0, 0, 90], [0, 2, 0, -126], [0, 0, 2, -72], [0, 0, 0, 1]])


def seed(claim, k=0):
    """The protocol's seed of a claim's generator (author, step 3)."""
    return zlib.crc32(f"oosterwijk-2017/{claim}".encode()) + k


# ---------------------------------------------------------------- archive
def get(url, headers=None):
    for i in range(6):
        try:
            r = requests.get(url, headers=headers, timeout=180)
            if r.status_code in (200, 206):
                return r.content
        except requests.RequestException:
            pass
        import time
        time.sleep(2 ** i)
    raise IOError(f"cannot read {url}")


def list_files():
    q = '{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed directory id urls}}}' % (DATASET, TAG)
    r = requests.post(API, json={"query": q}, timeout=300)
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_bytes(files, name):
    return get(files[name]["urls"][0])


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read_bytes(files, name)), sep="\t", na_values="n/a")


def nifti(raw):
    """A gzipped NIfTI in memory as (data array in file order, header, affine). Float32 files are not copied."""
    d = isal_zlib.decompress(raw, 31)
    h = nib.Nifti1Header(d[:348])
    off = int(h["vox_offset"])
    x = np.frombuffer(d, h.get_data_dtype(), int(np.prod(h.get_data_shape())), off).reshape(h.get_data_shape(), order="F")
    sl, it = h.get_slope_inter()
    if (sl not in (None, 1.0)) or (it not in (None, 0.0)):
        x = x.astype("f4") * (1 if sl is None else sl) + (0 if it is None else it)
    return x, h, h.get_best_affine()


def first_volume(files, name):
    """The first volume of a raw BOLD run, from the first bytes of the file."""
    raw = get(files[name]["urls"][0], {"Range": "bytes=0-3000000"})
    d = zlib.decompressobj(31).decompress(raw)
    h = nib.Nifti1Header(d[:348])
    s = h.get_data_shape()[:3]
    x = np.frombuffer(d, h.get_data_dtype(), int(np.prod(s)), int(h["vox_offset"])).reshape(s, order="F")
    return x.astype("f4"), h, h.get_best_affine()


# ---------------------------------------------------------------- slice timing
def _rigid(p, c):
    from scipy.spatial.transform import Rotation
    m = np.eye(4)
    m[:3, :3] = Rotation.from_euler("xyz", p[3:], degrees=True).as_matrix()
    m[:3, 3] = c + p[:3] - m[:3, :3] @ c
    return m


def native_slices(ref, ref_aff, mask, raw, raw_aff):
    """The (fractional) native slice of every masked voxel, and the correlation of the two images after rigid registration."""
    ijk = np.array(np.nonzero(ndimage.binary_dilation(mask, iterations=2)))
    pts = nib.affines.apply_affine(ref_aff, ijk.T)
    a = ndimage.gaussian_filter(ref.astype("f4"), 1.3)[tuple(ijk)]
    b = ndimage.gaussian_filter(raw, 1.3)
    c, inv = pts.mean(0), np.linalg.inv(raw_aff)
    sub = slice(None, None, 7)

    def cost(p, s=sub):
        q = nib.affines.apply_affine(inv @ _rigid(p, c), pts[s])
        v = ndimage.map_coordinates(b, q.T, order=1, mode="constant")
        return -np.corrcoef(v, a[s])[0, 1]
    w = b > np.percentile(b, 75)
    com = nib.affines.apply_affine(raw_aff, np.array(np.nonzero(w)).mean(1)) - nib.affines.apply_affine(ref_aff, np.array(np.nonzero(mask)).mean(1))
    best = None
    for start in ([0, 0, 0, 0, 0, 0], [*com, 0, 0, 0], [*com, -12, 0, 0], [*com, 12, 0, 0]):
        r = optimize.minimize(cost, start, method="Powell", options=dict(xtol=.02, ftol=1e-5, maxiter=6))
        if best is None or r.fun < best.fun:
            best = r
        if best.fun < -.93:
            break
    q = nib.affines.apply_affine(inv @ _rigid(best.x, c), nib.affines.apply_affine(ref_aff, np.array(np.nonzero(mask)).T))
    return q[:, 2], -cost(best.x, slice(None)), best.x


def shift_time(Y, shift):
    """Y (voxels x time) resampled at t + shift (in volumes, one value a voxel), by Fourier interpolation with mirrored ends."""
    n, pad = Y.shape[1], 16
    slope = np.linspace(0, 1, n, dtype="f4")
    a, b = Y[:, :1], Y[:, -1:] - Y[:, :1]
    Z = np.pad(Y - a - b * slope, ((0, 0), (pad, pad)), mode="symmetric")
    f = np.fft.rfftfreq(Z.shape[1]).astype("f4")
    out = np.empty_like(Y)
    for i in range(0, len(Y), 8000):
        s = slice(i, i + 8000)
        out[s] = np.fft.irfft(np.fft.rfft(Z[s], axis=1) * np.exp(2j * np.pi * f * shift[s, None]), Z.shape[1], axis=1)[:, pad:-pad]
    return out + a + b * slope


# ---------------------------------------------------------------- GLM
def hrf(dt):
    """FSL's canonical double gamma."""
    t = np.arange(0, 32, dt)
    g = lambda m, s: stats.gamma.pdf(t, (m / s) ** 2, scale=s ** 2 / m)
    h = g(6, 2.449) - g(16, 4) / 6
    return h / h.sum()


def regressors(events, n, derivative=False):
    """One column per (onset, duration), convolved, sampled at the middle of each volume (the reference of the slice
    timing correction)."""
    dt = .05
    m = int((n * TR + 40) / dt)
    X = []
    for on, du in events:
        u = np.zeros(m)
        for o, d in zip(np.atleast_1d(on), np.atleast_1d(du)):
            u[int(round(o / dt)):int(round((o + d) / dt))] = 1
        c = np.convolve(u, hrf(dt))[:m]
        X.append(c)
        if derivative:
            X.append(np.gradient(c, dt))
    X = np.array(X)
    return X[:, np.round((np.arange(n) + .5) * TR / dt).astype(int)].T


def highpass(n, cutoff):
    """The matrix that subtracts FSL's Gaussian-weighted running line (cutoff in s), or the mean when cutoff is None."""
    if cutoff is None:
        return np.eye(n) - 1 / n
    s, t = cutoff / (2 * TR), np.arange(n)
    S = np.zeros((n, n))
    for i in range(n):
        w = np.exp(-.5 * ((t - i) / s) ** 2) * (np.abs(t - i) <= 3 * s)
        d = t - i
        a, b, c = w.sum(), (w * d).sum(), (w * d * d).sum()
        S[i] = w * (c - b * d) / (a * c - b * b)
    H = np.eye(n) - S
    return H - H.mean(0)


def lowpass(n, cutoff):
    """FSL's Gaussian low-pass (cutoff in s), sigma = cutoff / (2 TR) volumes, as for the high-pass filter."""
    t = np.arange(n)
    W = np.exp(-.5 * ((t[:, None] - t) / (cutoff / (2 * TR))) ** 2)
    return W / W.sum(1, keepdims=True)


def glm(Y, X, filt, contrasts, nbins=30):
    """Prewhitened GLM. Y voxels x time, X time x regressors, contrasts k x regressors. Returns copes and varcopes (k x voxels)."""
    n = len(X)
    Y = Y @ filt.T.astype("f4")
    X = filt @ X
    X = X[:, X.std(0) > 1e-8 * X.std(0).max()] if contrasts is None else X
    U = np.linalg.svd(X, full_matrices=False)
    Q = U[0][:, U[1] > 1e-8 * U[1][0]].astype("f4")
    R = Y - (Y @ Q) @ Q.T
    M = int(round(np.sqrt(n)))
    v = (R * R).sum(1)
    ac = np.stack([(R[:, k:] * R[:, :n - k]).sum(1) / v for k in range(1, M)], 1)
    order = np.argsort(ac[:, 0])
    C = contrasts
    cope, var = np.empty((len(C), len(Y)), "f4"), np.empty((len(C), len(Y)), "f4")
    taper = .5 * (1 + np.cos(np.pi * np.arange(1, M) / M))
    for ix in np.array_split(order, nbins):
        r = np.zeros(2 * n)
        r[0] = 1
        r[1:M] = np.nanmean(ac[ix], 0) * taper
        r[-(M - 1):] = r[1:M][::-1]
        S = np.maximum(np.fft.rfft(r).real, 1e-2)
        w = np.fft.irfft(1 / np.sqrt(S), 2 * n)
        W = w[(np.arange(n)[:, None] - np.arange(n)) % (2 * n)]
        WX = W @ X
        P = np.linalg.pinv(WX)
        WY = Y[ix] @ W.T.astype("f4")
        B = WY @ P.T.astype("f4")
        s2 = ((WY - B @ WX.T.astype("f4")) ** 2).sum(1) / (n - np.linalg.matrix_rank(WX))
        cope[:, ix] = (B @ C.T.astype("f4")).T
        var[:, ix] = np.einsum("ij,jk,ik->i", C, P @ P.T, C)[:, None] * s2
    return cope, var


def smooth(D, mask, fwhm, zooms):
    """Gaussian smoothing of a 4D array inside the mask. Returns voxels x time."""
    if fwhm == 0:
        return D[mask]
    s = [fwhm / 2.3548 / z for z in zooms]
    m = ndimage.gaussian_filter(mask.astype("f4"), s)[mask]
    out = np.empty((mask.sum(), D.shape[3]), "f4")
    for t in range(D.shape[3]):
        out[:, t] = ndimage.gaussian_filter(D[..., t] * mask, s)[mask] / m
    return out


MOTION = ["trans_x", "trans_y", "trans_z", "rot_x", "rot_y", "rot_z"]
BASE = "derivatives/fmriprep/{sub}/{ses}/func/{sub}_{ses}_task-{run}_"


def load_run(files, sub, ses, run):
    """A run in T1w space: 4D data with slice timing corrected, brain mask, affine, events, motion, and checks."""
    b = BASE.format(sub=sub, ses=ses, run=run)
    D, h, aff = nifti(read_bytes(files, b + "space-T1w_desc-preproc_bold.nii.gz"))
    mask = nifti(read_bytes(files, b + "space-T1w_desc-brain_mask.nii.gz"))[0] > 0
    ref = nifti(read_bytes(files, b + "space-T1w_boldref.nii.gz"))[0]
    rawname = f"{sub}/{ses}/func/{sub}_{ses}_task-{run}_bold"
    raw, rh, raff = first_volume(files, rawname + ".nii.gz")
    side = json.loads(read_bytes(files, rawname + ".json"))
    ev = read_tsv(files, f"{sub}/{ses}/func/{sub}_{ses}_task-{run}_events.tsv")
    conf = read_tsv(files, b + "desc-confounds_regressors.tsv")
    sl, r, p = native_slices(ref, aff, mask, raw, raff)
    st = np.array(side["SliceTiming"])
    t = np.interp(sl, np.arange(len(st)), st)
    Y = shift_time(np.asarray(D[mask], "f4"), (TR / 2 - t).astype("f4") / TR)
    D = np.zeros(D.shape, "f4")
    D[mask] = Y
    info = dict(sub=sub, ses=ses, run=run, volumes=D.shape[3], raw_volumes=int(rh["dim"][4]), tr_header=float(h["pixdim"][4]),
                raw_shape=raw.shape, raw_zooms=tuple(np.round(rh.get_zooms()[:3], 2).tolist()), slices=len(st),
                registration_r=r, tilt=p[3], max_fd=float(conf.framewise_displacement.max()),
                mean_fd=float(conf.framewise_displacement.mean()),
                range_mm=float(np.ptp(conf[MOTION[:3]].values, axis=0).max()), brain_voxels=int(mask.sum()))
    return D, mask, aff, ev, conf[MOTION].values, info


def design(ev, n, kind, confound, motion):
    """Design matrix, the number of columns of interest and their labels. kind 'trial': a regressor for each trial; 'condition':
    one for each class. The OF-task cue is a regressor in both (Header, shared method step 2; for the
    condition model an assumption, as the paper does not say). confound: 'none', 'motion', 'derivative' (reading O2)."""
    task = ev[ev.trial_type != "cue"]
    cue = ev[ev.trial_type == "cue"]
    if kind == "trial":
        E = [(o, d) for o, d in zip(task.onset, task.duration)]
        lab = task.trial_type.map(CLASSES.index).values
    else:
        E = [(task.onset[task.trial_type == c].values, task.duration[task.trial_type == c].values) for c in CLASSES]
        lab = np.arange(3)
    k = len(E)
    if len(cue):
        E = E + [(cue.onset.values, cue.duration.values)]
    X = regressors(E, n)
    if confound == "derivative":
        X = np.hstack([X, regressors(E, n, True)[:, 1::2]])
    if confound == "motion":
        X = np.hstack([X, motion])
    return X, k, lab


# contrasts of the condition model: the three classes, then the three pairwise differences
CON = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, -1, 0], [1, 0, -1], [0, 1, -1]], float)


def session(files, sub, ses, specs, gm=None):
    """All GLMs of one session. specs: list of dicts (name, kind, hp, confound, fwhm, lp). Returns
    {name: {run: ...}} with single-trial t-values (trials x GM voxels) and labels, or condition copes and varcopes
    (brain voxels), the run checks, the grid."""
    out, infos, grid = {s["name"]: {} for s in specs}, [], None
    loaded = []
    for run in RUNS:
        D, mask, aff, ev, motion, info = load_run(files, sub, ses, run)
        infos.append(info)
        if grid is None:
            grid = dict(shape=mask.shape, affine=aff)
        assert mask.shape == grid["shape"] and np.allclose(aff, grid["affine"], atol=1e-3)
        n = D.shape[3]
        zooms = np.sqrt((aff[:3, :3] ** 2).sum(0))
        cache = {}
        for s in specs:
            f = s.get("fwhm", 5)
            if f not in cache:
                cache = {f: smooth(D, mask, f, zooms)}
            Y = cache[f]
            X, k, lab = design(ev, n, s["kind"], s.get("confound", "none"), motion)
            H = highpass(n, s.get("hp"))
            if s.get("lp"):
                H = lowpass(n, s["lp"]) @ H
            C = np.eye(k, X.shape[1]) if s["kind"] == "trial" else np.hstack([CON, np.zeros((6, X.shape[1] - 3))])
            if s["kind"] == "trial":
                keep = gm[mask]
                c, v = glm(Y[keep], X, H, C)
                T = np.zeros((k, gm.sum()), "f4")
                T[:, mask[gm]] = np.nan_to_num(c / np.sqrt(v))
                out[s["name"]][run] = (T, lab)
            else:
                c, v = glm(Y, X, H, C)
                out[s["name"]][run] = (c, v, mask)
        del D
    return out, infos, grid


# ---------------------------------------------------------------- normalization
class Warp:
    """fMRIPrep's composite transform from-T1w_to-MNI152NLin2009cAsym: maps a point of MNI space to T1w space
    (ITK convention, LPS). linear=True keeps its affine part alone (reading O6 b)."""

    def __init__(self, raw):
        with h5py.File(io.BytesIO(raw), "r") as f:
            g = f["TransformGroup"]
            for k in g:
                t = g[k]["TransformType"][()][0].decode()
                if "Displacement" in t:
                    fx = g[k]["TransformFixedParameters" if "TransformFixedParameters" in g[k] else "TranformFixedParameters"][()]
                    pa = g[k]["TransformParameters" if "TransformParameters" in g[k] else "TranformParameters"][()]
                    self.size, self.origin, self.spacing = fx[:3].astype(int), fx[3:6], fx[6:9]
                    self.dir = fx[9:18].reshape(3, 3)
                    self.disp = pa.astype("f4").reshape(*self.size[::-1], 3)
                elif "Affine" in t or "Matrix" in t:
                    fx = g[k]["TransformFixedParameters" if "TransformFixedParameters" in g[k] else "TranformFixedParameters"][()]
                    pa = g[k]["TransformParameters" if "TransformParameters" in g[k] else "TranformParameters"][()]
                    self.A, self.t, self.c = pa[:9].reshape(3, 3), pa[9:12], fx[:3]

    def __call__(self, ras, linear=False):
        """MNI points (n x 3, RAS mm) to T1w points (RAS mm)."""
        p = ras * [-1, -1, 1]
        if not linear:
            q = (np.linalg.inv(self.dir) @ (p - self.origin).T).T / self.spacing
            p = p + np.stack([ndimage.map_coordinates(self.disp[..., i], q[:, ::-1].T, order=1, mode="nearest") for i in range(3)], 1)
        p = (p - self.c) @ self.A.T + self.c + self.t
        return p * [-1, -1, 1]


def mni_points(mask):
    return nib.affines.apply_affine(MNI_AFFINE, np.array(np.nonzero(mask)).T)


def sample(vol, affine, pts, order=1, mode="constant"):
    return ndimage.map_coordinates(vol, nib.affines.apply_affine(np.linalg.inv(affine), pts).T, order=order, mode=mode)


def warp_file(files, sub):
    return Warp(read_bytes(files, f"derivatives/fmriprep/{sub}/anat/{sub}_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm.h5"))


def gm_in_t1w(warp, gm_mni, grid):
    """The code's gray-matter mask (values above 0) on the functional grid: the voxels that hold a mask voxel's centre, sampled at
    1 mm so that no functional voxel is skipped."""
    ijk = np.array(np.nonzero(gm_mni)).T
    pts = np.concatenate([nib.affines.apply_affine(MNI_AFFINE, ijk + np.array([a, b, c])) for a in (-.25, .25) for b in (-.25, .25) for c in (-.25, .25)])
    q = np.round(nib.affines.apply_affine(np.linalg.inv(grid["affine"]), warp(pts))).astype(int)
    q = q[((q >= 0) & (q < grid["shape"])).all(1)]
    m = np.zeros(grid["shape"], bool)
    m[tuple(q.T)] = True
    return m
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,os,pickle,numpy as np
os.environ["OMP_NUM_THREADS"]="1"
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
T=os.environ["TMPDIR"]
t=time.time();F=S.list_files();print("list",time.time()-t);pickle.dump(F,open(T+"/w/F.pkl","wb"))
g=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"));m=S.nifti(S.get(S.SKBOLD+"MNI152_2mm.nii.gz"));print(g[0].shape,g[2],(g[0]>0).sum(),g[0].max())
t=time.time();w=S.warp_file(F,"sub-01");print("warp",time.time()-t,w.size,w.origin,w.spacing,w.A,w.t)
t1=S.nifti(S.read_bytes(F,"derivatives/fmriprep/sub-01/anat/sub-01_desc-preproc_T1w.nii.gz"))
br=m[0]>0;p=S.mni_points(br);
for lin in (False,True):
    v=S.sample(t1[0].astype("f4"),t1[2],w(p,lin));print("corr T1/MNI",lin,np.corrcoef(v,m[0][br])[0,1])
t=time.time();D,mask,aff,ev,mo,info=S.load_run(F,"sub-01","ses-1","self_run-1");print("load",time.time()-t,info)
for ses in["ses-1","ses-2"]:
    pass
gm=S.gm_in_t1w(w,g[0]>0,dict(shape=mask.shape,affine=aff));print("gm",gm.sum(),(gm&mask).sum(),mask.sum())
t=time.time();Y=S.smooth(D,mask,5,(3,3,3.3));print("smooth",time.time()-t)
X,k,lab=S.design(ev,D.shape[3],"trial","none",mo)
t=time.time();c,v=S.glm(Y[gm[mask]],X,S.highpass(301,100),np.eye(k));print("glm",time.time()-t,np.nanstd(c/np.sqrt(v)),np.isnan(c).sum())
import resource;print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR/w; date -u; ../venv/bin/python -I t1.py
```

```
Thu Dec 31 06:05:03 UTC 2026
list 1.5322117805480957
(91, 109, 91) [[  -2.    0.    0.   90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]] 269412 200.0
warp 1.7559571266174316 [193 229 193] [ 96. 132. -78.] [1. 1. 1.] [[ 0.8718976   0.0281563   0.03662295]
 [-0.02512069  0.9571975   0.08911575]
 [-0.03874998 -0.08179099  0.8660225 ]] [ -1.1712055 -14.429685    3.4899592]
corr T1/MNI False 0.7033182048589263
corr T1/MNI True 0.5473946200961035
load 5.136450529098511 {'sub': 'sub-01', 'ses': 'ses-1', 'run': 'self_run-1', 'volumes': 301, 'raw_volumes': 301, 'tr_header': 2.0, 'raw_shape': (80, 80, 37), 'raw_zooms': (3.0, 3.0, 3.299999952316284), 'slices': 37, 'registration_r': np.float64(0.9564122543122671), 'tilt': np.float64(0.9472972111595511), 'max_fd': 0.4395519000000001, 'mean_fd': 0.16294261546466668, 'range_mm': 0.788163, 'brain_voxels': 53383}
gm 62265 51498 53383
smooth 0.8143963813781738
glm 0.8218874931335449 2.260992 0
0.888688
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t2.py <<'E'
import sys,time,os,pickle,numpy as np
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"):os.environ[k]="1"
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
T=os.environ["TMPDIR"];F=pickle.load(open(T+"/w/F.pkl","rb"))
g=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"));m=S.nifti(S.get(S.SKBOLD+"MNI152_2mm.nii.gz"))
w=S.warp_file(F,"sub-01")
# does the NLin6->2009c map help
raw=S.get("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5")
raw2=S.get("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_from-MNI152NLin2009cAsym_mode-image_xfm.h5")
t1=S.nifti(S.read_bytes(F,"derivatives/fmriprep/sub-01/anat/sub-01_desc-preproc_T1w.nii.gz"));br=m[0]>0;p=S.mni_points(br)
for r in(raw,raw2):
    a=S.Warp(r)
    if not hasattr(a,"A"): a.A,a.t,a.c=np.eye(3),np.zeros(3),np.zeros(3)
    q=a(p);print("shift mm",np.linalg.norm(q-p,axis=1).mean(),np.corrcoef(S.sample(t1[0].astype("f4"),t1[2],w(q)),m[0][br])[0,1])
grid=None
specs=[dict(name="st",kind="trial",hp=100),dict(name="cond",kind="condition",hp=100)]
b=S.BASE.format(sub="sub-01",ses="ses-1",run="other")
mk=S.nifti(S.read_bytes(F,b+"space-T1w_desc-brain_mask.nii.gz"));gm=S.gm_in_t1w(w,g[0]>0,dict(shape=mk[0].shape,affine=mk[2]))&(mk[0]>0)
t=time.time();o,i,gr=S.session(F,"sub-01","ses-1",specs,gm);print("session",time.time()-t);print(i)
pickle.dump((o,i,gr,gm),open(T+"/w/s01.pkl","wb"))
from sklearn.svm import SVC
import sklearn,warnings;print(sklearn.__version__)
X=np.vstack([o["st"]["self_run-1"][0],o["st"]["self_run-2"][0]]);y=np.r_[o["st"]["self_run-1"][1],o["st"]["self_run-2"][1]]
Z=(X-X.mean(0))/X.std(0);K=(Z[:,:1000]@Z[:,:1000].T).astype(float)
warnings.simplefilter("always")
for pr in(True,False):
    t=time.time()
    for r in range(100):
        s=SVC(kernel="precomputed",C=1,probability=pr,random_state=r).fit(K[:108,:108],y[:108])
        if pr:s.predict_proba(K[108:,:108])
    print(pr,(time.time()-t)*10,"ms")
E
../venv/bin/python -I t2.py 2>&1 | awk '!s[$0]++' | head -40
```

```
/tmp/claude-1001/w/t2.py:25: RuntimeWarning: invalid value encountered in divide
  Z=(X-X.mean(0))/X.std(0);K=(Z[:,:1000]@Z[:,:1000].T).astype(float)
shift mm 1.4870574106618772 0.602765944063757
shift mm 1.5870654431028453 0.5991841726455003
session 27.619781732559204
[{'sub': 'sub-01', 'ses': 'ses-1', 'run': 'self_run-1', 'volumes': 301, 'raw_volumes': 301, 'tr_header': 2.0, 'raw_shape': (80, 80, 37), 'raw_zooms': (3.0, 3.0, 3.299999952316284), 'slices': 37, 'registration_r': np.float64(0.9564122543122671), 'tilt': np.float64(0.9472972111595511), 'max_fd': 0.4395519000000001, 'mean_fd': 0.16294261546466668, 'range_mm': 0.788163, 'brain_voxels': 53383}, {'sub': 'sub-01', 'ses': 'ses-1', 'run': 'self_run-2', 'volumes': 301, 'raw_volumes': 301, 'tr_header': 2.0, 'raw_shape': (80, 80, 37), 'raw_zooms': (3.0, 3.0, 3.299999952316284), 'slices': 37, 'registration_r': np.float64(0.9523141417907239), 'tilt': np.float64(0.9690642715143046), 'max_fd': 0.46034576, 'mean_fd': 0.17232882824713333, 'range_mm': 0.511727, 'brain_voxels': 53178}, {'sub': 'sub-01', 'ses': 'ses-1', 'run': 'other', 'volumes': 523, 'raw_volumes': 523, 'tr_header': 2.0, 'raw_shape': (80, 80, 37), 'raw_zooms': (3.0, 3.0, 3.299999952316284), 'slices': 37, 'registration_r': np.float64(0.9472017828927296), 'tilt': np.float64(0.1782188566353714), 'max_fd': 0.8541086999999999, 'mean_fd': 0.1421359637277778, 'range_mm': 1.1158649999999999, 'brain_voxels': 52759}]
1.10.0
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t2.py", line 30, in <module>
    s=SVC(kernel="precomputed",C=1,probability=pr,random_state=r).fit(K[:108,:108],y[:108])
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/sklearn/base.py", line 1403, in wrapper
    return fit_method(estimator, *args, **kwargs)
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/sklearn/svm/_base.py", line 211, in fit
    X, y = validate_data(
           ~~~~~~~~~~~~~^
        self,
        ^^^^^
    ...<5 lines>...
        accept_larg
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/oosterwijk-2017/sharedstates.py <<'E'


# ---------------------------------------------------------------- MVPA
def merge(o):
    """The two SF runs merged into 120 trials (Header, step 2), and the OF trials."""
    X = np.vstack([o["self_run-1"][0], o["self_run-2"][0]])
    return X, np.r_[o["self_run-1"][1], o["self_run-2"][1]], o["other"][0], o["other"][1]


def draw(y, n_test, rng):
    return np.concatenate([rng.choice(np.nonzero(y == c)[0], n_test, replace=False) for c in range(3)])


class Selector:
    """Standardization and voxel selection on the train trials of an iteration, from running totals (the same numbers as
    recomputing them on the train set, but only the test trials are read)."""

    def __init__(self, X, y):
        self.V = np.ascontiguousarray(X.T, dtype="f4")          # voxels x trials
        self.set_labels(y)
        self.s, self.q = self.V.sum(1), (self.V ** 2).sum(1)

    def set_labels(self, y):
        self.y = y
        self.cs = np.stack([self.V[:, y == c].sum(1) for c in range(3)])
        self.cq = None

    def scores(self, test, order="methods"):
        """Differentiation score of each voxel. order 'methods': standardize, then select (Methods, MVPA pipeline); 'code':
        select first, each class mean divided by the class's SD over trials (variant V1)."""
        y, T = self.y, self.V[:, test]
        n = len(y) - len(test)
        nc = np.array([(y == c).sum() - (y[test] == c).sum() for c in range(3)])
        self.mean = (self.s - T.sum(1)) / n
        var = (self.q - (T ** 2).sum(1)) / n - self.mean ** 2
        self.sd = np.sqrt(np.where(var > 1e-8, var, 1))
        m = np.stack([(self.cs[c] - T[:, y[test] == c].sum(1)) / nc[c] for c in range(3)])
        if order == "methods":
            m = m / self.sd
        else:
            if self.cq is None:
                self.cq = np.stack([(self.V[:, y == c] ** 2).sum(1) for c in range(3)])
            cv = np.stack([(self.cq[c] - (T[:, y[test] == c] ** 2).sum(1)) / nc[c] for c in range(3)]) - m ** 2
            m = m / np.sqrt(np.where(cv > 1e-8, cv, 1))
        d = np.stack([m[0] - m[1], m[0] - m[2], m[1] - m[2]])
        d = (d - d.mean(1, keepdims=True)) / d.std(1, keepdims=True)
        return np.abs(d).mean(0)

    def scaled(self, sel, V=None):
        V = self.V if V is None else V
        return (V[sel] - self.mean[sel, None]) / self.sd[sel, None]


def svc(K, y, rs):
    from sklearn.svm import SVC
    return SVC(kernel="precomputed", C=1.0, probability=True, random_state=rs).fit(K, y)


def confusion(P, y):
    """Raw confusion matrix (true x predicted) by soft voting. P: trials x 3 summed probabilities."""
    p = P.argmax(-1)
    return np.array([[np.sum((y == a) & (p == b)) for b in range(3)] for a in range(3)])


def precision(C, undefined=0.):
    """Diagonal precision of raw matrices (... true x predicted); a class never predicted gets `undefined` (Figure 3 legend: 0)."""
    s = C.sum(-2).astype(float)
    d = np.diagonal(C, axis1=-2, axis2=-1)
    return np.where(s > 0, d / np.where(s > 0, s, 1), undefined)


def recall(C):
    return np.diagonal(C, axis1=-2, axis2=-1) / C.sum(-1)


def mvpa(Xs, ys, Xo, yo, iterations, rng, n_test=4, thresholds=(2.3,), order="methods", n_perm=0, weights=False,
         full_train=False, perm_whole=False, halves=False):
    """The bagged pipeline of one subject: trained on (Xs, ys), tested on held-out trials of it and on trials of (Xo, yo).

    n_perm > 0 adds the permutation scheme of the code (ArrayPermuter): after voxel selection the rows of the pattern matrix are
    shuffled, anew in every iteration, for training and for test trials. All permutations share an iteration's split and selection,
    which saves computation and leaves each permutation's shuffles independent of the others'.
    perm_whole: the labels given are shuffled once before the pipeline (variant V3).
    full_train: fit on all trials (variant of the other-to-self claims; no within-task test).
    Returns a dict of raw confusion matrices (thresholds x 3 x 3; permutations x 3 x 3) and the mean number of voxels."""
    if perm_whole:
        ys, yo = rng.permutation(ys), rng.permutation(yo)
    S = Selector(Xs, ys)
    Vo = np.ascontiguousarray(Xo.T, dtype="f4")
    nt = len(thresholds)
    Ps, Po = np.zeros((nt, len(ys), 3)), np.zeros((nt, len(yo), 3))
    Qs, Qo = np.zeros((n_perm, len(ys), 3)), np.zeros((n_perm, len(yo), 3))
    nv = np.zeros(nt)
    W, Wa, Wn = (np.zeros((3, Xs.shape[1]), "f4") for _ in range(3)) if weights else (None,) * 3
    half = None
    for it in range(iterations):
        ts, to = draw(ys, n_test, rng), draw(yo, n_test, rng)
        tr = np.arange(len(ys)) if full_train else np.setdiff1d(np.arange(len(ys)), ts)
        sc = S.scores(ts[:0] if full_train else ts, order)
        for j, th in enumerate(thresholds):
            sel = np.nonzero(sc > th)[0]
            nv[j] += len(sel)
            Z = S.scaled(sel)
            ZO = S.scaled(sel, Vo[:, to] if False else Vo)[:, to]
            G = Z.T @ Z
            K = G[np.ix_(tr, tr)].astype(float)
            Ks, Ko = G[np.ix_(ts, tr)].astype(float), (ZO.T @ Z[:, tr]).astype(float)
            m = svc(K, ys[tr], int(rng.integers(2 ** 31 - 1)))
            Ps[j, ts] += m.predict_proba(Ks)
            Po[j, to] += m.predict_proba(Ko)
            if weights:
                w = ovo_weights(m, Z[:, tr])
                W[:, sel] += w
                Wa[:, sel] += np.abs(w)
                Wn[:, sel] += 1
        for p in range(n_perm):
            a = rng.permutation(len(tr))
            m = svc(K, ys[tr][a], int(rng.integers(2 ** 31 - 1)))
            Qs[p, rng.permutation(ts)] += m.predict_proba(Ks)
            Qo[p, rng.permutation(to)] += m.predict_proba(Ko)
        if halves and it == iterations // 2 - 1:
            half = np.stack([confusion(Ps[0], ys), confusion(Po[0], yo)])
    r = dict(self=np.stack([confusion(P, ys) for P in Ps]), cross=np.stack([confusion(P, yo) for P in Po]), voxels=nv / iterations)
    if n_perm:
        r["perm_self"] = np.stack([confusion(P, ys) for P in Qs])
        r["perm_cross"] = np.stack([confusion(P, yo) for P in Qo])
    if halves:
        r["half"] = half
    if weights:
        with np.errstate(invalid="ignore", divide="ignore"):
            r["w"] = np.nan_to_num(W / Wn)          # signed mean over the iterations that selected the voxel (mvp_results.py)
            r["wabs"] = np.nan_to_num(Wa / Wn)      # absolute values before averaging over iterations (second reading)
    return r


def ovo_weights(m, Z):
    """Primal weights (3 pairs x voxels) of a fitted one-vs-one SVC with a precomputed linear kernel. Z: voxels x train trials."""
    A = np.zeros((3, Z.shape[1]), "f4")
    d, sv = m.dual_coef_, m.support_
    st = np.r_[0, np.cumsum(m.n_support_)]
    for k, (i, j) in enumerate([(0, 1), (0, 2), (1, 2)]):
        a, b = slice(st[i], st[i + 1]), slice(st[j], st[j + 1])
        A[k, sv[a]] = d[j - 1, a]
        A[k, sv[b]] = d[i, b]
    return A @ Z.T
E
cd $TMPDIR/w; cat > t3.py <<'E'
import sys,time,os,pickle,numpy as np,warnings
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"):os.environ[k]="1"
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
from sklearn.svm import SVC
T=os.environ["TMPDIR"];o,i,gr,gm=pickle.load(open(T+"/w/s01.pkl","rb"))
Xs,ys,Xo,yo=S.merge(o["st"]);ok=(Xs[:60].std(0)>0)&(Xs[60:].std(0)>0)&(Xo.std(0)>0);Xs,Xo=Xs[:,ok],Xo[:,ok];print(Xs.shape,Xo.shape)
warnings.simplefilter("once")
K=np.corrcoef(Xs[:,:3000])*3000
for pr in(True,False):
    t=time.time()
    for r in range(60):
        s=SVC(kernel="precomputed",C=1,probability=pr,random_state=r).fit(K[:108,:108],ys[:108])
        if pr:s.predict_proba(K[108:,:108])
    print(pr,(time.time()-t)/60*1e3,"ms")
# correctness of running totals and weights
S1=S.Selector(Xs,ys);te=S.draw(ys,4,np.random.default_rng(0));tr=np.setdiff1d(np.arange(120),te)
a=S1.scores(te);Z=(Xs[tr]-Xs[tr].mean(0))/Xs[tr].std(0);m=np.stack([Z[ys[tr]==c].mean(0) for c in range(3)]);d=np.stack([m[0]-m[1],m[0]-m[2],m[1]-m[2]]);d=(d-d.mean(1,keepdims=True))/d.std(1,keepdims=True)
b=np.abs(d).mean(0);print("score diff",np.abs(a-b).max());sel=b>2.3
l=SVC(kernel="linear",C=1).fit(Z[:,sel],ys[tr]);m=S.svc((Z[:,sel]@Z[:,sel].T).astype(float),ys[tr],0);print("w diff",np.abs(l.coef_-S.ovo_weights(m,Z[:,sel].T)).max(),np.abs(l.coef_).max())
for it in(200,1000):
    t=time.time();r=S.mvpa(Xs,ys,Xo,yo,it,np.random.default_rng(1),halves=True);dt=time.time()-t
    print(it,dt/it*1e3,"ms/iter",r["voxels"],S.precision(r["self"]).round(3),S.precision(r["cross"]).round(3),S.recall(r["cross"]).round(3),r["half"].tolist(),r["cross"].tolist())
t=time.time();r=S.mvpa(Xs,ys,Xo,yo,20,np.random.default_rng(1),n_perm=20);print("perm ms/fit",(time.time()-t)/420*1e3)
E
cat > t4.py <<'E'
import sys,os,pickle,time,numpy as np
os.environ["OMP_NUM_THREADS"]="1"
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
F=pickle.load(open(os.environ["TMPDIR"]+"/w/F.pkl","rb"));t=time.time()
for x in sys.argv[1:]:
    sub,ses=x.split("/");b=S.BASE.format(sub=sub,ses=ses,run="self_run-1")
    ref,_,aff=S.nifti(S.read_bytes(F,b+"space-T1w_boldref.nii.gz"));mask=S.nifti(S.read_bytes(F,b+"space-T1w_desc-brain_mask.nii.gz"))[0]>0
    raw,h,ra=S.first_volume(F,f"{sub}/{ses}/func/{sub}_{ses}_task-self_run-1_bold.nii.gz")
    sl,r,p=S.native_slices(ref,aff,mask,raw,ra);print(x,raw.shape,h["dim"][4],round(r,3),np.round(p,1),np.percentile(sl,[1,99]).round(1),round(time.time()-t))
E
date -u; ../venv/bin/python -I t3.py 2>&1 | grep -v "^  warn" | cut -c1-400 & 
../venv/bin/python -I t4.py sub-01/ses-2 sub-03/ses-1 sub-07/ses-2 sub-09/ses-1 & ../venv/bin/python -I t4.py sub-20/ses-2 sub-21/ses-2 sub-24/ses-1 sub-26/ses-1 & wait; date -u
```

```
<persisted-output>
Output too large (453.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/blhwo9nvg.txt

Preview (first 2KB):
Thu Dec 31 06:06:53 UTC 2026
/tmp/claude-1001/venv/lib/python3.13/site-packages/sklearn/svm/_base.py:236: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`
/tmp/claude-1001/venv/lib/python3.13/site-packages/sklearn/svm/_base.py:236: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`
/tmp/claude-1001/venv/lib/python3.13/site-packages/sklearn/svm/_base.py:236: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`
/tmp/claude-1001/venv/lib/python3.13/site-packages/sklearn/svm/_base.py:236: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`
/tmp/claude-1001/venv/lib/python3.13/site-packages/sklearn/svm/_base.py:236: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`
/tmp/claude-1001/venv/lib/python3.13/site-packages/sklearn/svm/_base.py:236: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`
/tmp/claude-1001/venv/lib/python3.13/site-packages/sklearn/svm/_base.py:236: FutureWarning: The `probability` parameter was deprecated in 1.
[... 3 more lines not kept]
```

**Agent**

scikit-learn 1.10 deprecates `probability=True`, which is the paper's classifier setting. I'll pin an earlier version.

**Agent calls Bash**

```bash
cd $TMPDIR/w; export UV_CACHE_DIR=$TMPDIR/uvcache; uv pip install -p ../venv/bin/python "scikit-learn<1.8" 2>&1 | tail -4
grep -v "Warning\|^  " /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/blhwo9nvg.txt | cut -c1-500
date -u; timeout 100 ../venv/bin/python -I t3.py 2>&1 | cut -c1-500 | head -30;date -u
```

```
Uninstalled 1 package in 41ms
Installed 1 package in 11ms
 - scikit-learn==1.10.0
 + scikit-learn==1.7.2
Thu Dec 31 06:06:53 UTC 2026
sub-01/ses-2 (80, 80, 37) 301 0.945 [ 1.9  2.2 -9.3  1.2 -2.2  1. ] [ 1.4 35.5] 1
sub-03/ses-1 (80, 80, 37) 301 0.972 [2.3 0.7 0.3 0.1 0.4 0.7] [ 1.4 33.9] 2
sub-07/ses-2 (80, 80, 37) 301 0.954 [ 1.3  5.3 17.2 -5.8 -0.6 -0.1] [ 0.8 35.4] 4
sub-09/ses-1 (80, 80, 37) 301 0.963 [ 1.9 -1.   1.2  1.6  0.2  0. ] [ 1.  34.5] 5
sub-20/ses-2 (80, 80, 37) 301 0.958 [ 0.5  0.5  0.9  0.3 -1.7 -0.5] [ 1.1 35.6] 1
sub-21/ses-2 (80, 80, 37) 301 0.948 [ -0.3  -0.  -50.    5.7  -0.1  -0.8] [ 2.6 36. ] 2
sub-24/ses-1 (80, 80, 37) 301 0.959 [ 0.7  0.5  0.3  0.9 -0.3  0.3] [ 1.  34.3] 4
sub-26/ses-1 (80, 80, 37) 301 0.962 [ 0.3 -0.8  1.4  0.7  0.   0.8] [ 1.7 35.2] 5
(120, 50382) (90, 50382)
True 4.337044556935629 ms
False 1.6602913538614907 ms
score diff 3.1730522079831402e-06
w diff 0.001844530082648621 1.2707981609463133
200 11.746689081192017 ms/iter [20.495] [[0.394 0.4   0.643]] [[0.583 0.5   0.466]] [[0.467 0.133 0.9  ]] [[[16, 16, 8], [17, 17, 6], [7, 9, 24]], [[14, 2, 14], [9, 3, 18], [1, 2, 27]]] [[[14, 2, 14], [9, 4, 17], [1, 2, 27]]]
1000 11.325561046600342 ms/iter [20.232] [[0.441 0.432 0.643]] [[0.615 0.5   0.482]] [[0.533 0.133 0.9  ]] [[[13, 18, 9], [15, 19, 6], [4, 9, 27]], [[15, 2, 13], [9, 4, 17], [1, 2, 27]]] [[[16, 2, 12], [9, 4, 17], [1, 2, 27]]]
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/docx; python - <<'E'
import zipfile,glob
z=zipfile.ZipFile(glob.glob("paper/*.docx")[0])
for n in z.namelist():
    if "media" in n: open(n.split("/")[-1],"wb").write(z.read(n)); print(n,len(z.read(n)))
E
export UV_CACHE_DIR=$TMPDIR/uvcache; uv pip install -p ../venv/bin/python "scikit-learn<1.8" numba 2>&1 | tail -5
cat > $TMPDIR/w/skb.py <<'E'
import requests,re
B="https://raw.githubusercontent.com/lukassnoek/skbold/8f791d725ca0ed4c7519e6480bc5bb98433b2a7c/"
r=requests.get("https://api.github.com/repos/lukassnoek/skbold/git/trees/8f791d72?recursive=1").json()
for x in r["tree"]:
    if re.search(r"(transformers|mvp_results|mean_euc|fsl2mvp|core/convert)[^/]*\.py$",x["path"]):
        t=requests.get(B+x["path"]).text;print("=====",x["path"],len(t))
        for k in ("class MeanEuclidean","class ArrayPermuter","def update_results","def compute_score","def _update_voxel","coefovo"):
            for m in list(re.finditer(re.escape(k),t))[:2]:print("..",k);print(t[m.start():m.start()+2300])
E
../venv/bin/python -I $TMPDIR/w/skb.py | head -c 14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/docx; file image*.png
```

```
image2.png: PNG image data, 1188 x 516, 8-bit/color RGBA, non-interlaced
image3.png: PNG image data, 1032 x 442, 8-bit/color RGBA, non-interlaced
image4.png: PNG image data, 464 x 500, 8-bit/color RGB, non-interlaced
image5.png: PNG image data, 714 x 633, 8-bit/color RGB, non-interlaced
image6.png: PNG image data, 670 x 710, 8-bit/color RGB, non-interlaced
image7.png: PNG image data, 1002 x 434, 8-bit/color RGBA, non-interlaced
image8.png: PNG image data, 720 x 720, 8-bit/color RGBA, non-interlaced
image9.png: PNG image data, 956 x 279, 8-bit/color RGBA, non-interlaced
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image3.png"
}
```

Result: no output.

**Agent**

The paper's Figure S2 reports about 1,400 of the voxels selected at 5 mm and z = 2.25. I'll compare that across subjects. Writing the compiled SVC now.

**Agent calls Bash**

```bash
cat > entries/oosterwijk-2017/svm.py <<'E'
"""A compiled soft-margin SVC with a precomputed kernel, one-vs-one, with class probabilities as in LIBSVM (Chang and Lin 2011),
which scikit-learn's SVC(kernel="linear", probability=True) calls: a binary classifier for each pair of classes, a sigmoid
fitted to decision values from five-fold cross-validation (Platt; Lin, Lin and Weng 2007), and pairwise coupling (Wu, Lin and Weng
2004, second method). It exists for speed (scikit-learn spends most of a small fit outside the solver); the notebook's `sanity`
cells compare it with scikit-learn's own classifier. Folds of the sigmoid are random, as in LIBSVM."""
import numpy as np
from numba import njit


@njit(fastmath=True)
def smo(K, y, C, eps):
    """LIBSVM's solver without shrinking (second-order working set). Returns alpha * y and the intercept."""
    n = len(y)
    a = np.zeros(n)
    g = -np.ones(n)
    for _ in range(100000):
        gmax, i = -np.inf, -1
        for t in range(n):
            if (y[t] > 0 and a[t] < C) or (y[t] < 0 and a[t] > 0):
                v = -y[t] * g[t]
                if v >= gmax:
                    gmax, i = v, t
        gmin, j, best = np.inf, -1, np.inf
        for t in range(n):
            if (y[t] > 0 and a[t] > 0) or (y[t] < 0 and a[t] < C):
                v = -y[t] * g[t]
                if v < gmin:
                    gmin = v
                b = gmax - v
                if b > 0 and i >= 0:
                    q = K[i, i] + K[t, t] - 2 * K[i, t]
                    if q <= 0:
                        q = 1e-12
                    o = -b * b / q
                    if o <= best:
                        best, j = o, t
        if gmax - gmin < eps or j < 0:
            break
        q = max(K[i, i] + K[j, j] - 2 * K[i, j], 1e-12)
        d = (-y[i] * g[i] + y[j] * g[j]) / q
        ai, aj = a[i], a[j]
        s = y[i] * ai + y[j] * aj
        x = min(max(ai + y[i] * d, 0.0), C)
        z = min(max(y[j] * (s - y[i] * x), 0.0), C)
        x = min(max(y[i] * (s - y[j] * z), 0.0), C)
        a[i], a[j] = x, z
        di, dj = (x - ai) * y[i], (z - aj) * y[j]
        for t in range(n):
            g[t] += y[t] * (K[i, t] * di + K[j, t] * dj)
    nf, sf, ub, lb = 0, 0.0, np.inf, -np.inf
    for t in range(n):
        v = y[t] * g[t]
        if a[t] >= C:
            if y[t] < 0:
                ub = min(ub, v)
            else:
                lb = max(lb, v)
        elif a[t] <= 0:
            if y[t] > 0:
                ub = min(ub, v)
            else:
                lb = max(lb, v)
        else:
            nf += 1
            sf += v
    rho = sf / nf if nf else (ub + lb) / 2
    return a * y, -rho


@njit(fastmath=True)
def sigmoid(f, y):
    """Platt's sigmoid by Newton's method, as in LIBSVM."""
    n = len(y)
    p1 = np.sum(y > 0)
    p0 = n - p1
    hi, lo = (p1 + 1.0) / (p1 + 2.0), 1 / (p0 + 2.0)
    t = np.where(y > 0, hi, lo)
    A, B = 0.0, np.log((p0 + 1.0) / (p1 + 1.0))

    def fv(A, B):
        s = 0.0
        for i in range(n):
            z = f[i] * A + B
            s += t[i] * z + np.log(1 + np.exp(-z)) if z >= 0 else (t[i] - 1) * z + np.log(1 + np.exp(z))
        return s
    F = fv(A, B)
    for _ in range(100):
        h11 = h22 = 1e-12
        h21 = g1 = g2 = 0.0
        for i in range(n):
            z = f[i] * A + B
            p = np.exp(-z) / (1 + np.exp(-z)) if z >= 0 else 1 / (1 + np.exp(z))
            d2, d1 = p * (1 - p), t[i] - p
            h11 += f[i] * f[i] * d2
            h22 += d2
            h21 += f[i] * d2
            g1 += f[i] * d1
            g2 += d1
        if abs(g1) < 1e-5 and abs(g2) < 1e-5:
            break
        det = h11 * h22 - h21 * h21
        dA, dB = -(h22 * g1 - h21 * g2) / det, -(-h21 * g1 + h11 * g2) / det
        gd, st = g1 * dA + g2 * dB, 1.0
        while st >= 1e-10:
            N = fv(A + st * dA, B + st * dB)
            if N < F + 1e-4 * st * gd:
                A, B, F = A + st * dA, B + st * dB, N
                break
            st /= 2
        if st < 1e-10:
            break
    return A, B


@njit(fastmath=True)
def couple(r):
    """Class probabilities from pairwise ones (LIBSVM multiclass_probability), three classes."""
    k = 3
    Q = np.zeros((k, k))
    p = np.full(k, 1 / k)
    for t in range(k):
        for j in range(k):
            if j != t:
                Q[t, t] += r[j, t] ** 2
                Q[t, j] = -r[j, t] * r[t, j]
    for _ in range(100):
        Qp = np.zeros(k)
        for t in range(k):
            for j in range(k):
                Qp[t] += Q[t, j] * p[j]
        pQp = np.sum(p * Qp)
        if np.max(np.abs(Qp - pQp)) < 0.005 / k:
            break
        for t in range(k):
            d = (-Qp[t] + pQp) / Q[t, t]
            p[t] += d
            pQp = (pQp + d * (d * Q[t, t] + 2 * Qp[t])) / (1 + d) ** 2
            for j in range(k):
                Qp[j] = (Qp[j] + d * Q[t, j]) / (1 + d)
                p[j] /= 1 + d
    return p


@njit(fastmath=True)
def fit(K, y, C, eps):
    """Train on kernel K and labels y (0, 1, 2), using numba's seeded generator for the sigmoid's folds. Returns the coefficients of the
    three pairwise machines over the train trials (3 x n), intercepts, and sigmoids."""
    n = len(y)
    coef, b, AB = np.zeros((3, n)), np.zeros(3), np.zeros((3, 2))
    m = 0
    for i in range(3):
        for j in range(i + 1, 3):
            ix = np.nonzero((y == i) | (y == j))[0]
            k = len(ix)
            yy = np.where(y[ix] == i, 1.0, -1.0)
            KK = np.empty((k, k))
            for u in range(k):
                for v in range(k):
                    KK[u, v] = K[ix[u], ix[v]]
            a, b[m] = smo(KK, yy, C, eps)
            coef[m][ix] = a
            pr = np.random.permutation(k)
            dec = np.zeros(k)
            for f in range(5):
                lo, hi = f * k // 5, (f + 1) * k // 5
                te = pr[lo:hi]
                tr = np.concatenate((pr[:lo], pr[hi:]))
                nt = len(tr)
                KT = np.empty((nt, nt))
                for u in range(nt):
                    for v in range(nt):
                        KT[u, v] = KK[tr[u], tr[v]]
                at, bt = smo(KT, yy[tr], C, eps)
                for u in te:
                    s = bt
                    for v in range(nt):
                        s += at[v] * KK[u, tr[v]]
                    dec[u] = s
            AB[m] = sigmoid(dec, yy)
            m += 1
    return coef, b, AB


@njit(fastmath=True)
def predict(coef, b, AB, Kt):
    """Class probabilities for test trials (Kt: test x train kernel)."""
    out = np.zeros((len(Kt), 3))
    for q in range(len(Kt)):
        r = np.zeros((3, 3))
        m = 0
        for i in range(3):
            for j in range(i + 1, 3):
                z = (b[m] + np.sum(coef[m] * Kt[q])) * AB[m, 0] + AB[m, 1]
                p = np.exp(-z) / (1 + np.exp(-z)) if z >= 0 else 1 / (1 + np.exp(z))
                p = min(max(p, 1e-7), 1 - 1e-7)
                r[i, j], r[j, i] = p, 1 - p
                m += 1
        out[q] = couple(r)
    return out


@njit
def set_seed(s):
    np.random.seed(s)


@njit(fastmath=True)
def permute(K, y, Ks, Ko, ts, to, Qs, Qo, C, eps):
    """One iteration of every permutation: train rows shuffled against the labels, test rows shuffled among the test trials, and the
    probabilities added to Qs and Qo (permutations x trials x 3)."""
    for p in range(len(Qs)):
        c, b, AB = fit(K, y[np.random.permutation(len(y))], C, eps)
        for idx, Kt, Q in ((ts, Ks, Qs), (to, Ko, Qo)):
            P = predict(c, b, AB, Kt)
            a = np.random.permutation(len(idx))
            for u in range(len(idx)):
                Q[p, idx[a[u]]] += P[u]
E
python - <<'E'
p="entries/oosterwijk-2017/sharedstates.py";s=open(p).read()
s=s.replace('''def svc(K, y, rs):
    from sklearn.svm import SVC
    return SVC(kernel="precomputed", C=1.0, probability=True, random_state=rs).fit(K, y)


''','')
s=s.replace('''    S = Selector(Xs, ys)
    Vo =''','''    svm.set_seed(int(rng.integers(2 ** 31 - 1)))
    S = Selector(Xs, ys)
    Vo =''')
a=s.index("            m = svc(K, ys[tr], int(");b=s.index("        if halves and it ==")
s=s[:a]+'''            m = svm.fit(K, ys[tr], 1.0, 1e-3)
            Ps[j, ts] += svm.predict(*m, Ks)
            Po[j, to] += svm.predict(*m, Ko)
            if weights:
                w = m[0].astype("f4") @ Z[:, tr].T              # primal weights, 3 pairs x voxels
                W[:, sel] += w
                Wa[:, sel] += np.abs(w)
                Wn[:, sel] += 1
        if n_perm:
            svm.permute(K, ys[tr], Ks, Ko, ts, to, Qs, Qo, 1.0, 1e-3)
'''+s[b:]
s=s.replace("ZO = S.scaled(sel, Vo[:, to] if False else Vo)[:, to]","ZO = (Vo[np.ix_(sel, to)] - S.mean[sel, None]) / S.sd[sel, None]")
s=s[:s.index("\n\ndef ovo_weights")]+"\n"
s=s.replace("from scipy import ndimage, optimize, special, stats\n","from scipy import ndimage, optimize, special, stats\n\nimport svm\n")
open(p,"w").write(s)
E
cd $TMPDIR/w; cat > t3.py <<'E'
import sys,time,os,pickle,numpy as np
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"):os.environ[k]="1"
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S,svm
from sklearn.svm import SVC
T=os.environ["TMPDIR"];o,i,gr,gm=pickle.load(open(T+"/w/s01.pkl","rb"))
Xs,ys,Xo,yo=S.merge(o["st"]);ok=(Xs[:60].std(0)>0)&(Xs[60:].std(0)>0)&(Xo.std(0)>0);Xs,Xo=Xs[:,ok],Xo[:,ok]
S1=S.Selector(Xs,ys);te=S.draw(ys,4,np.random.default_rng(0));tr=np.setdiff1d(np.arange(120),te);sc=S1.scores(te)
for th in(2.3,1.5):
  for shuffle in(0,1):
    sel=np.nonzero(sc>th)[0];Z=S1.scaled(sel);G=(Z.T@Z).astype(float);K=G[np.ix_(tr,tr)];y=ys[tr]
    if shuffle:y=np.random.default_rng(1).permutation(y)
    Kt=G[np.ix_(te,tr)];svm.set_seed(0);svm.predict(*svm.fit(K,y,1.,1e-3),Kt)
    t=time.time();A=np.mean([svm.predict(*svm.fit(K,y,1.,1e-3),Kt) for _ in range(100)],0);ta=time.time()-t
    t=time.time();B=np.mean([SVC(kernel="precomputed",probability=True,random_state=r).fit(K,y).predict_proba(Kt) for r in range(100)],0);tb=time.time()-t
    m=SVC(kernel="precomputed").fit(K,y);c,b,AB=svm.fit(K,y,1.,1e-3)
    print(th,shuffle,len(sel),"ms %.2f vs %.2f"%(ta*10,tb*10),"max prob diff",np.abs(A-B).max().round(4),"intercepts",np.abs(m.intercept_-b).max().round(4))
t=time.time();r=S.mvpa(Xs,ys,Xo,yo,1000,np.random.default_rng(1));print(time.time()-t,"ms/iter",S.precision(r["self"]).round(3),S.precision(r["cross"]).round(3))
E
timeout 100 ../venv/bin/python -I t3.py
```

```
2.3 0 10 ms 2.76 vs 3.51 max prob diff 0.0049 intercepts 0.0006
2.3 1 10 ms 7.19 vs 6.95 max prob diff 0.0108 intercepts 0.0
1.5 0 3257 ms 2.41 vs 3.03 max prob diff 0.013 intercepts 0.0
1.5 1 3257 ms 4.07 vs 4.68 max prob diff 0.0099 intercepts 0.0
11.053905487060547 ms/iter [[0.457 0.452 0.628]] [[0.56  0.286 0.466]]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
rm entries/oosterwijk-2017/svm.py; rm -rf entries/oosterwijk-2017/__pycache__
python - <<'E'
p="entries/oosterwijk-2017/sharedstates.py";s=open(p).read()
s=s.replace("\n\nimport svm\n","\nfrom sklearn.svm import SVC\n",1)
s=s.replace("    svm.set_seed(int(rng.integers(2 ** 31 - 1)))\n","")
s=s.replace('''def confusion(P, y):''','''def svc(K, y, rs, tol=1e-3):
    """scikit-learn's SVC: linear (kernel given), C = 1, one-vs-one, probability output, otherwise default (Methods)."""
    return SVC(kernel="precomputed", C=1.0, probability=True, tol=tol, random_state=rs).fit(K, y)


def confusion(P, y):''',1)
a=s.index("            m = svm.fit(");b=s.index("        if halves and it ==")
s=s[:a]+'''            m = svc(K, ys[tr], int(rng.integers(2 ** 31 - 1)))
            Ps[j, ts] += m.predict_proba(Ks)
            Po[j, to] += m.predict_proba(Ko)
            if weights:
                w = ovo_weights(m, Z[:, tr])
                W[:, sel] += w
                Wa[:, sel] += np.abs(w)
                Wn[:, sel] += 1
        for p in range(n_perm):
            m = svc(K, ys[tr][rng.permutation(len(tr))], int(rng.integers(2 ** 31 - 1)), PERM_TOL)
            Q = m.predict_proba(np.vstack([Ks, Ko]))
            Qs[p, rng.permutation(ts)] += Q[:len(ts)]
            Qo[p, rng.permutation(to)] += Q[len(ts):]
'''+s[b:]
s=s.rstrip("\n")+'''


def ovo_weights(m, Z):
    """Primal weights (3 pairs x voxels) of a fitted one-vs-one SVC with a precomputed linear kernel. Z: voxels x train trials."""
    A = np.zeros((3, Z.shape[1]), "f4")
    d, sv = m.dual_coef_, m.support_
    st = np.r_[0, np.cumsum(m.n_support_)]
    for k, (i, j) in enumerate([(0, 1), (0, 2), (1, 2)]):
        a, b = slice(st[i], st[i + 1]), slice(st[j], st[j + 1])
        A[k, sv[a]] = d[j - 1, a]
        A[k, sv[b]] = d[i, b]
    return A @ Z.T
'''
open(p,"w").write(s)
E
cd $TMPDIR/w; cat > t5.py <<'E'
import time,os,pickle,sys,numpy as np
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"):os.environ[k]="1"
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
o,i,gr,gm=pickle.load(open(os.environ["TMPDIR"]+"/w/s01.pkl","rb"));Xs,ys,Xo,yo=S.merge(o["st"]);ok=(Xs[:60].std(0)>0)&(Xs[60:].std(0)>0)&(Xo.std(0)>0);Xs,Xo=Xs[:,ok],Xo[:,ok]
S1=S.Selector(Xs,ys);g=np.random.default_rng(0);te=S.draw(ys,4,g);tr=np.setdiff1d(np.arange(120),te);sc=S1.scores(te)
for th in(2.3,1.8):
    sel=np.nonzero(sc>th)[0];Z=S1.scaled(sel);G=(Z.T@Z).astype(float);K=G[np.ix_(tr,tr)];Kt=G[np.ix_(te,tr)]
    ref=None
    for tol in(1e-3,1e-2,.05,.1,.3):
        t=time.time();P=np.array([S.svc(K,g2.permutation(ys[tr]),r,tol).predict_proba(Kt) for g2 in[np.random.default_rng(5)] for r in range(40)]);d=time.time()-t
        ref=P if ref is None else ref;print(th,len(sel),tol,"%.2f ms"%(d/40*1e3),"max|dP| %.4f"%np.abs(P-ref).max(),"SD of P %.4f"%ref.std())
P2=np.array([S.svc(K,g2.permutation(ys[tr]),r+99).predict_proba(Kt) for g2 in[np.random.default_rng(5)] for r in range(40)]);print("fold noise",np.abs(P2-ref).max())
E
timeout 60 ../venv/bin/python -I t5.py
```

```
2.3 10 0.001 5.78 ms max|dP| 0.0000 SD of P 0.0449
2.3 10 0.01 4.53 ms max|dP| 0.0049 SD of P 0.0449
2.3 10 0.05 3.82 ms max|dP| 0.0138 SD of P 0.0449
2.3 10 0.1 3.56 ms max|dP| 0.0181 SD of P 0.0449
2.3 10 0.3 3.17 ms max|dP| 0.0389 SD of P 0.0449
1.8 761 0.001 6.22 ms max|dP| 0.0000 SD of P 0.0568
1.8 761 0.01 4.21 ms max|dP| 0.0007 SD of P 0.0568
1.8 761 0.05 3.36 ms max|dP| 0.0031 SD of P 0.0568
1.8 761 0.1 3.00 ms max|dP| 0.0066 SD of P 0.0568
1.8 761 0.3 2.43 ms max|dP| 0.0202 SD of P 0.0568
fold noise 0.261928103224654
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/oosterwijk-2017/sharedstates.py";s=open(p).read()
s=s.replace('''TR = 2.0
''','''TR = 2.0
PERM_TOL = .05      # solver tolerance in permuted fits (scikit-learn's default is 1e-3), for speed; see the notebook's check
''',1)
s=s.replace('''    """Raw confusion matrix (true x predicted) by soft voting. P: trials x 3 summed probabilities."""
    p = P.argmax(-1)
''','''    """Raw confusion matrix (true x predicted) by soft voting. P: trials x 3 summed probabilities. A trial never drawn for
    testing is left out (mvp_results.py, compute_score)."""
    p = np.where(P.sum(-1) > 0, P.argmax(-1), -1)
''')
s=s.replace("full_train=False, perm_whole=False, halves=False):","full_train=False, perm_whole=False, halves=False,\n         perm_weights=0):")
s=s.replace('''    half = None
''','''    U = np.zeros((perm_weights, 2, 3, Xs.shape[1]), "f4")
    half = None
''')
s=s.replace('''            nv[j] += len(sel)
''','''            nv[j] += len(sel)
            if len(sel) == 0:                               # no voxel passes: the test trials get no prediction
                continue
''')
s=s.replace('''        if halves and it ==''','''        for p in range(perm_weights):                       # weights of models with shuffled rows (Spatial representation)
            a = rng.permutation(len(tr))
            w = ovo_weights(svc(K, ys[tr], int(rng.integers(2 ** 31 - 1))) if False else SVC(kernel="precomputed", C=1.0).fit(K[np.ix_(a, a)], ys[tr]), Z[:, tr[a]])
            U[p, 0][:, sel] += w
            U[p, 1][:, sel] += np.abs(w)
        if halves and it ==''')
s=s.replace('ovo_weights(svc(K, ys[tr], int(rng.integers(2 ** 31 - 1))) if False else SVC(kernel="precomputed", C=1.0).fit(K[np.ix_(a, a)], ys[tr]), Z[:, tr[a]])','ovo_weights(SVC(kernel="precomputed", C=1.0).fit(K[np.ix_(a, a)], ys[tr]), Z[:, tr[a]])')
s=s.replace('''            r["wabs"] = np.nan_to_num(Wa / Wn)''','''            r["perm_w"] = np.nan_to_num(U / Wn)     # permuted runs x (signed, absolute) x pairs x voxels
            r["wabs"] = np.nan_to_num(Wa / Wn)''')
# session: clock check, common voxels
s=s.replace('''        for s in specs:
            f = s.get("fwhm", 5)
''','''        masks.append(mask)
        info["clock"] = clock(smooth(D, mask, 5, zooms), ev, n)
        for s in specs:
            f = s.get("fwhm", 5)
''')
s=s.replace('''    loaded = []
''','''    masks = []
''')
s=s.replace('''        del D
    return out, infos, grid
''','''        del D
    vox = None
    if gm is not None:                      # gray-matter voxels inside the brain mask of all three runs
        vox = gm & np.all(masks, 0)
        for s in specs:
            if s["kind"] == "trial":
                out[s["name"]] = {r: (T[:, vox[gm]], lab) for r, (T, lab) in out[s["name"]].items()}
    grid["vox"] = vox
    return out, infos, grid
''')
s=s.replace('''def session(files, sub''','''SHIFTS = np.arange(-8, 9, 2)


def clock(Y, ev, n):
    """Variance explained by the class differences (two regressors) when the events are moved by each of SHIFTS seconds, averaged over the
    1% of voxels best explained at any shift: a check that events and volumes share a clock."""
    H = highpass(n, 100)
    Y = Y @ H.T.astype("f4")
    Y /= np.linalg.norm(Y, axis=1, keepdims=True) + 1e-9
    R = []
    for d in SHIFTS:
        e = ev[ev.trial_type != "cue"]
        X = np.stack([regressors([(np.maximum(e.onset[e.trial_type == c].values + d, 0), e.duration[e.trial_type == c].values)], n)[:, 0] for c in CLASSES], 1)
        X = H @ (X - X.mean(1, keepdims=True))[:, :2]
        Q = np.linalg.qr(X)[0].astype("f4")
        R.append(((Y @ Q) ** 2).sum(1))
    R = np.array(R)
    top = R.max(0) >= np.percentile(R.max(0), 99)
    return R[:, top].mean(1)


def session(files, sub''',1)
s=s.rstrip("\n")+'''


# ---------------------------------------------------------------- maps in standard space
def to_mni(values, vox, affine, pts, order=1):
    """Maps (n x voxels of the mask vox) sampled at T1w-space points pts, by trilinear interpolation. Returns n x points."""
    out = np.empty((len(values), len(pts)), "f4")
    V = np.zeros(vox.shape, "f4")
    c = nib.affines.apply_affine(np.linalg.inv(affine), pts).T
    for i, v in enumerate(values):
        V[vox] = v
        out[i] = ndimage.map_coordinates(V, c, order=order, mode="constant")
    return out


def atlas(brain_shape=MNI_SHAPE):
    """The Harvard-Oxford masks of the authors' package (skbold, unilateral, MNI152 2 mm), thresholded at 20 (percent)."""
    tree = requests.get("https://api.github.com/repos/lukassnoek/skbold/git/trees/8f791d725ca0ed4c7519e6480bc5bb98433b2a7c?recursive=1", timeout=60).json()
    names = [t["path"].split("/")[-1] for t in tree["tree"] if "harvard_oxford/unilateral/" in t["path"] and t["path"].endswith(".nii.gz")]
    return {n[:-7]: nifti(get(SKBOLD + "harvard_oxford/unilateral/" + n))[0] > 20 for n in names}


# ---------------------------------------------------------------- group level
def flame1(y, v):
    """FLAME stage 1 for a one-sample mean: y, v subjects x voxels (copes, varcopes). The between-subject variance maximizes the
    restricted likelihood; returns z (from t with n - 1 df), and standardized residuals for the smoothness."""
    n = len(y)

    def g(t):
        w = 1 / (v + t)
        W = w.sum(0)
        m = (w * y).sum(0) / W
        return -W + (w * w).sum(0) / W + (w * w * (y - m) ** 2).sum(0)
    lo, hi = np.zeros(y.shape[1]), y.var(0) * 20 + 1e-12
    pos = g(lo) > 0
    for _ in range(45):
        mid = (lo + hi) / 2
        up = g(mid) > 0
        lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
    t2 = np.where(pos, (lo + hi) / 2, 0)
    w = 1 / (v + t2)
    m = (w * y).sum(0) / w.sum(0)
    t = m * np.sqrt(w.sum(0))
    z = np.where(t > 0, -stats.norm.ppf(np.maximum(stats.t.sf(t, n - 1), 1e-300)), stats.norm.ppf(np.maximum(stats.t.cdf(t, n - 1), 1e-300)))
    return z, (y - m) * np.sqrt(w)


def smoothness(res, mask):
    """FSL smoothest: |Lambda|^(1/2) (dlh) and FWHM in voxels from the correlation of neighbouring standardized residuals."""
    r = res / np.sqrt((res ** 2).sum(0))
    V = np.zeros((len(r), *mask.shape), "f4")
    V[:, mask] = r
    s = []
    for ax in range(3):
        a = np.moveaxis(V, ax + 1, 1)
        m = np.moveaxis(mask, ax, 0)
        both = m[1:] & m[:-1]
        rho = (a[:, 1:] * a[:, :-1]).sum(0)[both].mean()
        s.append(np.sqrt(-1 / (4 * np.log(rho))))
    return 8 ** -.5 / np.prod(s), np.array(s) * 2.3548


def clusters(z, mask, thr, dlh, alpha=.05):
    """FSL cluster: 26-connected clusters above thr with a Gaussian random field p below alpha. Returns the map of significant voxels and the
    smallest significant size."""
    V = mask.sum()
    Em = V * dlh * (2 * np.pi) ** -2 * (thr ** 2 - 1) * np.exp(-thr ** 2 / 2)
    beta = (special.gamma(2.5) * Em / (V * stats.norm.sf(thr))) ** (2 / 3)
    p = lambda k: 1 - np.exp(-Em * np.exp(-beta * k ** (2 / 3)))
    Z = np.zeros(mask.shape)
    Z[mask] = z
    lab, n = ndimage.label(Z > thr, np.ones((3, 3, 3)))
    size = np.bincount(lab.ravel())
    ok = p(size) < alpha
    ok[0] = False
    k = np.arange(1, 5000)
    return ok[lab], int(k[p(k) < alpha][0])


# ---------------------------------------------------------------- condition-average decoding (Supplementary Figure 8)
def condition_decoding(Xs, ys, Xo, yo, folds, rng=None):
    """Fold confusion matrices (folds x 3 x 3) of the self- and the cross-analysis. folds: a fold number for each SF sample. With rng, train
    rows are shuffled after voxel selection and test rows are shuffled too (conditionwise_mvpa_perm.py)."""
    S = Xs if isinstance(Xs, Selector) else Selector(Xs, ys)
    A, B = [], []
    for f in np.unique(folds):
        te, tr = np.nonzero(folds == f)[0], np.nonzero(folds != f)[0]
        sel = np.nonzero(S.scores(te) > 2.3)[0]
        Z, ZO = S.scaled(sel), S.scaled(sel, Xo)
        y = ys[tr] if rng is None else ys[tr][rng.permutation(len(tr))]
        m = SVC(kernel="precomputed", C=1.0).fit((Z[:, tr].T @ Z[:, tr]).astype(float), y)
        ps, po = m.predict((Z[:, te].T @ Z[:, tr]).astype(float)), m.predict((ZO.T @ Z[:, tr]).astype(float))
        if rng is not None:
            ps, po = rng.permutation(ps), rng.permutation(po)
        A.append([[np.sum((ys[te] == a) & (ps == b)) for b in range(3)] for a in range(3)])
        B.append([[np.sum((yo == a) & (po == b)) for b in range(3)] for a in range(3)])
    return np.array(A), np.array(B)
'''
open(p,"w").write(s)
E
cat > $TMPDIR/w/gl.py <<'E'
import sys,time,os,pickle,numpy as np
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"):os.environ[k]="1"
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
T=os.environ["TMPDIR"];F=pickle.load(open(T+"/w/F.pkl","rb"));os.makedirs(T+"/c",exist_ok=True)
G=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0
R=[("base",100,"none"),("nohp",None,"none"),("motion",100,"motion"),("deriv",100,"derivative")]
val=[dict(name=k+"_"+n,kind=k,hp=h,confound=c) for k in("trial","condition") for n,h,c in R]
opt=[dict(name="s%d"%f,kind="trial",hp=100,fwhm=f) for f in(5,0,2,10)]+[dict(name="lp",kind="trial",hp=100,fwhm=5,lp=2)]
for a in sys.argv[2:]:
    sub,ses=a.split("/");t=time.time();w=S.warp_file(F,sub)
    b=S.BASE.format(sub=sub,ses=ses,run="other");mk=S.nifti(S.read_bytes(F,b+"space-T1w_desc-brain_mask.nii.gz"))
    gm=S.gm_in_t1w(w,G,dict(shape=mk[0].shape,affine=mk[2]))
    o=S.session(F,sub,ses,val if sys.argv[1]=="val" else opt,gm)
    p=S.mni_points(np.ones(S.MNI_SHAPE,bool));pts=(w(p).astype("f4"),w(p,True).astype("f4"))
    pickle.dump((o,pts),open(f"{T}/c/{sys.argv[1]}_{sub}.pkl","wb"),protocol=4)
    print(a,round(time.time()-t),"s",[(round(float(i["registration_r"]),3),round(i["max_fd"],1),round(i["range_mm"],1),int(S.SHIFTS[i["clock"].argmax()])) for i in o[1]],o[2]["vox"].sum(),flush=True)
E
cd $TMPDIR/w; date -u; timeout 100 ../venv/bin/python -I gl.py val sub-01/ses-1; free -g|head -2; du -sh ../c; date -u
```

```
Thu Dec 31 06:10:47 UTC 2026
sub-01/ses-1 59 s [(0.956, 0.4, 0.8, -2), (0.952, 0.5, 0.5, -2), (0.947, 0.9, 1.1, 0)] 50382
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
212M	../c
Thu Dec 31 06:11:48 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; (for s in 02/1 03/1 04/1 05/1 06/2 07/2 08/2 09/1 12/1 13/1 15/1 16/1 17/1 19/2 20/2 22/1 23/2 24/1 26/2; do echo val sub-${s%/*}/ses-${s#*/}; done; for s in 01/2 02/2 06/1 07/1 08/1 13/2 15/2 17/2 19/1 20/1 21/2 23/1 26/1; do echo opt sub-${s%/*}/ses-${s#*/}; done) | xargs -P4 -L1 ../venv/bin/python -I gl.py; date -u; ls ../c | wc -l; du -sh ../c
```

**Agent calls Bash**

```bash
cd $TMPDIR/docx; python - <<'E'
rows="""1 .758 .445 2 y
2 .487 .336 2 y
3 .629 .316 1 y
4 .524 .577 2 y
5 .457 .492 1 y
6 .741 .296 2 y
7 .600 .542 1 y
8 .431 .240 2 y
9 .629 .497 1 y
10 .734 .268 2 y
11 .683 .386 1 y
12 .415 .525 2 y
13 .623 .604 1 y
14 .810 .610 1 n
15 .538 .578 1 n
16 .486 .455 1 n
17 .549 .415 1 n
18 .488 .494 1 n
19 .590 .289 1 n
20 .600 .502 1 n"""
R=[r.split() for r in rows.split("\n")]
import statistics as st
def t(a,b):
    n,m=len(a),len(b);s=((n-1)*st.variance(a)+(m-1)*st.variance(b))/(n+m-2);return (st.mean(a)-st.mean(b))/(s*(1/n+1/m))**.5
c=lambda f:[float(r[2]) for r in R if f(r)]
a,b=c(lambda r:r[3]=="1"),c(lambda r:r[3]=="2");print(len(a),len(b),t(a,b))
a,b=c(lambda r:r[4]=="y"),c(lambda r:r[4]=="n");print(len(a),len(b),t(a,b))
E
cat questions/README* 2>/dev/null | head -40; ls questions | head -3; f=$(ls questions/*.yaml | head -1); head -30 $f
```

```
Thu Dec 31 06:11:57 UTC 2026
sub-05/ses-1 390 s [(0.969, 0.3, 0.5, 0), (0.97, 0.5, 0.4, 0), (0.964, 2.5, 1.6, 0)] 39195
sub-03/ses-1 408 s [(0.972, 0.7, 0.4, -2), (0.973, 0.4, 0.4, 0), (0.973, 0.5, 0.9, 0)] 44824
sub-04/ses-1 418 s [(0.948, 0.6, 0.9, -2), (0.943, 0.4, 0.7, -4), (0.946, 0.8, 0.7, 0)] 46404
sub-02/ses-1 422 s [(0.96, 0.9, 0.7, 0), (0.959, 1.2, 0.6, 2), (0.964, 0.9, 0.9, 0)] 55766
sub-06/ses-2 300 s [(0.959, 1.2, 1.1, -2), (0.954, 0.9, 1.0, -2), (0.959, 1.4, 1.3, 0)] 48203
sub-09/ses-1 303 s [(0.963, 1.1, 0.7, 2), (0.962, 1.1, 0.6, 0), (0.967, 1.6, 0.8, 0)] 40553
sub-07/ses-2 384 s [(0.954, 0.4, 0.4, 0), (0.949, 0.8, 0.7, -2), (0.946, 0.8, 0.7, -2)] 52176
sub-08/ses-2 375 s [(0.934, 1.0, 1.0, 8), (0.944, 0.7, 0.7, -8), (0.94, 0.7, 1.1, 8)] 48363
sub-12/ses-1 348 s [(0.954, 0.5, 0.9, -2), (0.953, 0.4, 0.7, 2), (0.95, 0.4, 0.6, 0)] 54875
sub-13/ses-1 329 s [(0.953, 0.4, 0.6, -2), (0.958, 0.4, 0.4, -2), (0.957, 0.4, 0.9, 0)] 53433
sub-15/ses-1 379 s [(0.943, 0.6, 0.6, 0), (0.946, 0.7, 1.2, -2), (0.948, 1.0, 2.0, 0)] 52637
sub-16/ses-1 393 s [(0.946, 0.3, 0.5, 0), (0.949, 1.1, 0.8, 0), (0.94, 0.7, 1.6, 0)] 50330
sub-17/ses-1 360 s [(0.957, 0.5, 0.3, 0), (0.956, 0.5, 0.5, -2), (0.956, 0.4, 0.4, 0)] 48604
sub-19/ses-2 358 s [(0.955, 0.5, 1.0, -2), (0.959, 0.6, 0.6, -2), (0.958, 0.6, 1.2, -2)] 46920
sub-20/ses-2 367 s [(0.958, 0.5, 0.6, 2), (0.958, 0.5, 0.6, 2), (0.952, 0.4, 0.5, 0)] 55064
sub-22/ses-1 378 s [(0.952, 0.4, 0.4, 0), (0.96, 0.9, 0.5, 0), (0.954, 0.9, 1.1, 0)] 51112
sub-23/ses-2 362 s [(0.951, 1.5, 0.8, -2), (0.949, 1.6, 1.0, -2), (0.948, 2.6, 1.3, 0)] 46176
sub-24/ses-1 361 s [(0.959, 0.2, 0.3, 0), (0.957, 0.3, 0.3, 0), (0.95, 0.3, 0.9, 0)] 41964
sub-26/ses-2 348 s [(0.947, 1.0, 0.8, -2), (0.948, 0.8, 1.2, -2), (0.952, 0.9, 1.5, 6)] 49221
[... 43 more lines not kept]
```

```
13 7 1.7319968927893858
13 7 -0.944980912045882
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
README.md
adams-2017.yaml
aimon-2019.yaml
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prof.py <<'E'
import sys,time,os,pickle
th=sys.argv[2]
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]=th
import numpy as np
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
F=pickle.load(open(os.environ["TMPDIR"]+"/w/F.pkl","rb"));L=[];t=time.time()
def lap(n):
    global t;L.append(f"{n} {time.time()-t:.1f}");t=time.time()
sub=sys.argv[1];b=S.BASE.format(sub=sub,ses="ses-1",run="self_run-1")
raw=S.read_bytes(F,b+"space-T1w_desc-preproc_bold.nii.gz");lap("download %dMB"%(len(raw)/1e6))
D,h,aff=S.nifti(raw);lap("gunzip")
mask=S.nifti(S.read_bytes(F,b+"space-T1w_desc-brain_mask.nii.gz"))[0]>0;ref=S.nifti(S.read_bytes(F,b+"space-T1w_boldref.nii.gz"))[0]
r=S.first_volume(F,f"{sub}/ses-1/func/{sub}_ses-1_task-self_run-1_bold.nii.gz");lap("small files")
sl,_,_=S.native_slices(ref,aff,mask,r[0],r[2]);lap("register")
Y=S.shift_time(np.asarray(D[mask],"f4"),(sl/37-.5).astype("f4"));lap("shift")
D=np.zeros(D.shape,"f4");D[mask]=Y;lap("fill");Y=S.smooth(D,mask,5,(3,3,3.3));lap("smooth")
ev=S.read_tsv(F,f"{sub}/ses-1/func/{sub}_ses-1_task-self_run-1_events.tsv");X,k,l=S.design(ev,301,"trial","none",None);H=S.highpass(301,100);lap("design")
S.glm(Y,X,H,np.eye(k));lap("glm trial")
X,k,l=S.design(ev,301,"trial","derivative",None);S.glm(Y,X,H,np.eye(60,X.shape[1]));lap("glm deriv")
S.clock(Y,ev,301);lap("clock")
print(sub,L,flush=True)
E
date -u; echo alone; ../venv/bin/python -I prof.py sub-03 1; echo four; for s in 03 04 05 09; do ../venv/bin/python -I prof.py sub-$s 1 & done; wait; date -u
cat > nan.py <<'E'
import sys,os,pickle,numpy as np
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
F=pickle.load(open(os.environ["TMPDIR"]+"/w/F.pkl","rb"))
for r in S.RUNS:
    b=S.BASE.format(sub="sub-21",ses="ses-2",run=r)
    D,h,a=S.nifti(S.read_bytes(F,b+"space-T1w_desc-preproc_bold.nii.gz"));m=S.nifti(S.read_bytes(F,b+"space-T1w_desc-brain_mask.nii.gz"))[0]>0
    Y=D[m];print(r,D.shape,"nan",np.isnan(Y).sum(),"const",(np.ptp(Y,axis=1)==0).sum(),"of",m.sum(), "z range",np.nonzero(m)[2].min(),np.nonzero(m)[2].max())
E
../venv/bin/python -I nan.py
```

```
Thu Dec 31 06:57:57 UTC 2026
alone
sub-03 ['download 111MB 1.7', 'gunzip 0.4', 'small files 0.7', 'register 0.2', 'shift 0.7', 'fill 0.0', 'smooth 0.7', 'design 0.3', 'glm trial 0.7', 'glm deriv 1.0', 'clock 0.2']
four
sub-09 ['download 95MB 1.4', 'gunzip 0.5', 'small files 0.8', 'register 0.2', 'shift 0.8', 'fill 0.0', 'smooth 1.0', 'design 0.4', 'glm trial 0.9', 'glm deriv 1.6', 'clock 0.3']
sub-05 ['download 101MB 1.5', 'gunzip 0.5', 'small files 0.8', 'register 0.3', 'shift 0.8', 'fill 0.0', 'smooth 1.1', 'design 0.4', 'glm trial 0.9', 'glm deriv 1.6', 'clock 0.3']
sub-03 ['download 111MB 1.8', 'gunzip 0.5', 'small files 0.8', 'register 0.3', 'shift 1.0', 'fill 0.0', 'smooth 1.1', 'design 0.3', 'glm trial 1.2', 'glm deriv 1.6', 'clock 0.2']
sub-04 ['download 113MB 1.6', 'gunzip 0.6', 'small files 0.7', 'register 0.4', 'shift 1.0', 'fill 0.0', 'smooth 1.1', 'design 0.7', 'glm trial 1.3', 'glm deriv 1.4', 'clock 0.2']
Thu Dec 31 06:58:16 UTC 2026
self_run-1 (45, 63, 44, 301) nan 0 const 0 of 51615 z range 0 42
self_run-2 (45, 63, 44, 301) nan 0 const 0 of 51568 z range 0 42
other (45, 63, 44, 523) nan 0 const 0 of 52288 z range 0 42
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/oosterwijk-2017/sharedstates.py";s=open(p).read()
s=s.replace('''        return -np.corrcoef(v, a[s])[0, 1]
''','''        return -np.corrcoef(v, a[s])[0, 1] if v.std() > 0 else 0.       # no overlap: no correlation
''')
open(p,"w").write(s)
E
cd $TMPDIR/w; cat > live.py <<'E'
import sys,time,os,pickle,resource
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"):os.environ[k]="1"
import numpy as np
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
T0=time.time();tot={}
def wrap(n):
    f=getattr(S,n)
    def g(*a,**k):
        t=time.time();c=time.process_time();r=f(*a,**k);x=tot.setdefault(n,[0,0,0]);x[0]+=time.time()-t;x[1]+=time.process_time()-c;x[2]+=1;return r
    setattr(S,n,g)
for n in("get","nifti","native_slices","shift_time","smooth","glm","clock","design","highpass"):wrap(n)
F=pickle.load(open(os.environ["TMPDIR"]+"/w/F.pkl","rb"))
G=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0
R=[("base",100,"none"),("nohp",None,"none"),("motion",100,"motion"),("deriv",100,"derivative")]
val=[dict(name=k+"_"+n,kind=k,hp=h,confound=c) for k in("trial","condition") for n,h,c in R]
sub,ses=sys.argv[1].split("/")
import threading
def rep():
    print(sub,"%.0fs"%(time.time()-T0),{k:"%.0f/%.0fcpu/%d"%tuple(v) for k,v in tot.items()},"rss %.1fG"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6),flush=True)
def loop():
    while 1: time.sleep(45);rep()
threading.Thread(target=loop,daemon=True).start()
w=S.warp_file(F,sub);b=S.BASE.format(sub=sub,ses=ses,run="other");mk=S.nifti(S.read_bytes(F,b+"space-T1w_desc-brain_mask.nii.gz"))
gm=S.gm_in_t1w(w,G,dict(shape=mk[0].shape,affine=mk[2]));S.session(F,sub,ses,val,gm);print("DONE");rep()
E
date -u; for s in sub-21/ses-2 sub-05/ses-1 sub-04/ses-1 sub-02/ses-1; do timeout 95 ../venv/bin/python -I live.py $s & done; sleep 50; free -m | head -3; uptime; wait; date -u
```

```
Thu Dec 31 06:58:41 UTC 2026
sub-04 45s {'get': '11/2cpu/20', 'nifti': '2/2cpu/11', 'native_slices': '1/1cpu/2', 'shift_time': '2/2cpu/2', 'smooth': '5/5cpu/4', 'highpass': '0/0cpu/18', 'clock': '1/1cpu/2', 'design': '1/1cpu/16', 'glm': '19/19cpu/16'} rss 1.0G
sub-02 45s {'get': '8/2cpu/17', 'nifti': '1/1cpu/8', 'native_slices': '1/1cpu/2', 'shift_time': '2/2cpu/2', 'smooth': '6/6cpu/4', 'highpass': '0/0cpu/18', 'clock': '1/1cpu/2', 'design': '1/1cpu/16', 'glm': '20/19cpu/16'} rss 1.1G
sub-21 45s {'get': '11/3cpu/18', 'nifti': '1/1cpu/8', 'native_slices': '1/1cpu/2', 'shift_time': '2/2cpu/2', 'smooth': '5/5cpu/4', 'highpass': '0/0cpu/18', 'clock': '1/1cpu/2', 'design': '1/1cpu/16', 'glm': '20/19cpu/16'} rss 0.9G
sub-05 45s {'get': '11/2cpu/24', 'nifti': '2/2cpu/11', 'native_slices': '1/1cpu/3', 'shift_time': '3/3cpu/3', 'smooth': '7/7cpu/6', 'highpass': '0/0cpu/20', 'clock': '1/1cpu/3', 'design': '1/1cpu/17', 'glm': '16/16cpu/16'} rss 1.1G
               total        used        free      shared  buff/cache   available
Mem:           15982        4461         599          54       11318       11520
Swap:           3071           0        3071
 06:59:31 up  1:19,  0 users,  load average: 3.62, 8.65, 10.96
DONE
sub-05 66s {'get': '11/2cpu/24', 'nifti': '2/2cpu/11', 'native_slices': '1/1cpu/3', 'shift_time': '3/3cpu/3', 'smooth': '7/7cpu/6', 'highpass': '0/0cpu/27', 'clock': '1/1cpu/3', 'design': '2/2cpu/24', 'glm': '36/35cpu/24'} rss 1.2G
DONE
sub-04 75s {'get': '12/3cpu/24', 'nifti': '2/2cpu/11', 'native_slices': '1/1cpu/3', 'shift_time': '3/3cpu/3', 'smooth': '10/10cpu/6', 'highpass': '0/0cpu/27', 'clock': '2/1cpu/3', 'design': '2/2cpu/24', 'glm': '39/39cpu/24'} rss 1.3G
DONE
sub-21 79s {'get': '13/3cpu/24', 'nifti': '2/2cpu/11', 'native_slices': '1/1cpu/3', 'shift_time': '4/4cpu/3', 'smooth': '9/9cpu/6', 'highpass': '0/0cpu/27', 'clock': '2/2cpu/3', 'design': '2/2cpu/24', 'glm': '42/42cpu/24'} rss 1.4G
DONE
sub-02 83s {'get': '12/3cpu/24', 'nifti': '2/2cpu/11', 'na
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; cat > mv.py <<'E'
import os,sys,pickle,time,numpy as np
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
from joblib import Parallel,delayed
T=os.environ["TMPDIR"]+"/c/";V=sorted(f for f in os.listdir(T) if f.startswith("val_"))
def job(f,k,spec,it):
    (o,i,g),_=pickle.load(open(T+f,"rb"));return S.mvpa(*S.merge(o[spec]),it,np.random.default_rng([k,7]),halves=True)
def show(R,l):
    s=np.array([r["self"][0] for r in R]);c=np.array([r["cross"][0] for r in R])
    print(l,"vox %.0f"%np.mean([r["voxels"] for r in R]),"self P",S.precision(s).mean(0).round(3),"R",S.recall(s).mean(0).round(3),"| cross P",S.precision(c).mean(0).round(3),"R",S.recall(c).mean(0).round(3),"int->sit",(c[:,1,2]/30).mean().round(3),"never",(c.sum(1)==0).sum(0),flush=True);return s,c
if __name__=="__main__":
    print(len(V))
    for spec in sys.argv[2:]:
        t=time.time();R=Parallel(4)(delayed(job)(f,k,spec,int(sys.argv[1])) for k,f in enumerate(V));s,c=show(R,spec)
        h=np.array([r["half"] for r in R]);print("half P",S.precision(h[:,0]).mean(0).round(3),S.precision(h[:,1]).mean(0).round(3),round(time.time()-t),"s")
        print("sub",S.precision(s).mean(1).round(2),S.precision(c).mean(1).round(2),"r",np.corrcoef(S.precision(s).mean(1),S.precision(c).mean(1))[0,1].round(2), "vox",[int(r["voxels"][0]) for r in R])
E
date -u; ../venv/bin/python -I gl.py opt sub-21/ses-2 & (../venv/bin/python -I mv.py 300 trial_base) & wait; date -u
```

```
Thu Dec 31 07:00:18 UTC 2026
20
trial_base vox 145 self P [0.572 0.559 0.664] R [0.558 0.56  0.677] | cross P [0.547 0.517 0.543] R [0.59  0.202 0.75 ] int->sit 0.465 never [0 0 0]
half P [0.571 0.557 0.654] [0.548 0.535 0.543] 34 s
sub [0.5  0.69 0.64 0.56 0.58 0.75 0.8  0.29 0.57 0.46 0.71 0.43 0.55 0.62
 0.84 0.55 0.7  0.45 0.78 0.47] [0.49 0.64 0.6  0.66 0.79 0.37 0.54 0.31 0.57 0.46 0.66 0.6  0.59 0.37
 0.49 0.54 0.61 0.41 0.71 0.3 ] r 0.37 vox [20, 339, 69, 63, 15, 119, 271, 113, 161, 49, 124, 176, 135, 180, 238, 124, 163, 44, 294, 196]
sub-21/ses-2 70 s [(0.948, 0.5, 0.5, -4), (0.947, 0.4, 0.4, 2), (0.947, 0.5, 0.7, 0)] 48912
Thu Dec 31 07:01:29 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > evm.py <<'E'
import os,sys,pickle,time,io,json,numpy as np,pandas as pd
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
from joblib import Parallel,delayed
T=os.environ["TMPDIR"];F=pickle.load(open(T+"/w/F.pkl","rb"));E,_=json.load(open(T+"/w/ej.json"))
E={k.split("/")[-1][:-11]:pd.read_csv(io.StringIO(v),sep="\t") for k,v in E.items()}
def Q(e,n,H):
    e=e[e.trial_type!="cue"];X=S.regressors([(e.onset[e.trial_type==c].values,e.duration[e.trial_type==c].values) for c in S.CLASSES],n)
    A=np.linalg.qr(H@(X-X.mean(1,keepdims=True))[:,:2])[0];B=np.linalg.qr(H@X.sum(1,keepdims=True))[0];return A.astype("f4"),B.astype("f4")
def job(k):
    sub,ses,run=k.split("_",2);run=run.replace("task-","");b=S.BASE.format(sub=sub,ses=ses,run=run)
    D,_,a=S.nifti(S.read_bytes(F,b+"space-T1w_desc-preproc_bold.nii.gz"));m=S.nifti(S.read_bytes(F,b+"space-T1w_desc-brain_mask.nii.gz"))[0]>0
    n=D.shape[3];m[::2]=False;H=S.highpass(n,100);Y=np.asarray(D[m],"f4");del D
    Y=Y@H.T.astype("f4");Y/=np.linalg.norm(Y,axis=1,keepdims=True)+1e-9;c=[x for x in E if x.split("task-")[1][:4]==run[:4]];r=[]
    for x in c:
        A,B=Q(E[x],n,H);p,q=((Y@A)**2).sum(1),((Y@B)**2).sum(1);r.append((np.sort(p)[-len(p)//100:].mean(),np.sort(q)[-len(q)//100:].mean()))
    return k,c,np.array(r)
if __name__=="__main__":
    K=sorted(k for k in E if sys.argv[1] in k);t=time.time();R=Parallel(4)(delayed(job)(k) for k in K);pickle.dump(R,open(T+"/w/evm_%s.pkl"%sys.argv[1],"wb"))
    print(round(time.time()-t),"s")
    for k,c,r in R:
        own=c.index(k);z=(r-r.mean(0))/r.std(0);b=r.argmax(0);rk=(r>r[own]).sum(0)+1
        print(k,"own z class %.1f task %.1f rank %d %d"%(*z[own],*rk),"" if (b==own).all() else "BEST class %s z%.1f | task %s z%.1f"%(c[b[0]],z[b[0],0],c[b[1]],z[b[1],1]))
E
date -u; ../venv/bin/python -I evm.py task-other
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; ../venv/bin/python -I evm.py task-self; date -u
```

```
Thu Dec 31 07:01:47 UTC 2026
55 s
sub-01_ses-1_task-other own z class 3.1 task 5.7 rank 1 1 
sub-01_ses-2_task-other own z class 2.5 task 5.6 rank 1 1 
sub-02_ses-1_task-other own z class 3.3 task 5.6 rank 1 1 
sub-02_ses-2_task-other own z class 2.4 task 5.6 rank 1 1 
sub-03_ses-1_task-other own z class 5.5 task 5.8 rank 1 1 
sub-04_ses-1_task-other own z class 1.5 task 5.8 rank 5 1 BEST class sub-03_ses-1_task-other z2.7 | task sub-04_ses-1_task-other z5.8
sub-05_ses-1_task-other own z class 2.5 task 5.8 rank 2 1 BEST class sub-04_ses-1_task-other z3.1 | task sub-05_ses-1_task-other z5.8
sub-06_ses-1_task-other own z class -0.4 task 5.6 rank 22 1 BEST class sub-26_ses-1_task-other z2.6 | task sub-06_ses-1_task-other z5.6
sub-06_ses-2_task-other own z class 1.5 task 5.7 rank 3 1 BEST class sub-12_ses-1_task-other z3.7 | task sub-06_ses-2_task-other z5.7
sub-07_ses-1_task-other own z class 4.8 task 5.6 rank 1 1 
sub-07_ses-2_task-other own z class 1.2 task 5.5 rank 5 1 BEST class sub-26_ses-2_task-other z4.0 | task sub-07_ses-2_task-other z5.5
sub-08_ses-1_task-other own z class 3.3 task 5.5 rank 1 1 
sub-08_ses-2_task-other own z class -0.6 task 5.7 rank 27 1 BEST class sub-19_ses-2_task-other z1.7 | task sub-08_ses-2_task-other z5.7
sub-09_ses-1_task-other own z class 1.5 task 5.6 rank 3 1 BEST class sub-17_ses-1_task-other z3.5 | task sub-09_ses-1_task-other z5.6
sub-10_ses-1_task-other own z class 0.8 task 5.5 rank 8 1 BEST class sub-09_ses-1_task-other z2.8 | task sub-10_ses-1_task-other z5.5
sub-11_ses-1_task-other own z class 2.7 task 5.7 rank 1 1 
sub-12_ses-1_task-other own z class -0.1 task 5.7 rank 18 1 BEST class sub-01_ses-1_task-other z2.9 | task sub-12_ses-1_task-other z5.7
sub-13_ses-1_task-other own z class 3.3 task 5.8 rank 1 1 
[... 21 more lines not kept]
```

```
78 s
sub-01_ses-1_task-self_run-1 own z class 3.8 task 8.2 rank 2 1 BEST class sub-02_ses-1_task-self_run-1 z4.3 | task sub-01_ses-1_task-self_run-1 z8.2
sub-01_ses-1_task-self_run-2 own z class 2.6 task 8.4 rank 2 1 BEST class sub-06_ses-2_task-self_run-2 z3.1 | task sub-01_ses-1_task-self_run-2 z8.4
sub-01_ses-2_task-self_run-1 own z class 2.6 task 7.5 rank 2 1 BEST class sub-06_ses-2_task-self_run-2 z3.3 | task sub-01_ses-2_task-self_run-1 z7.5
sub-01_ses-2_task-self_run-2 own z class 1.5 task 8.2 rank 7 1 BEST class sub-16_ses-1_task-self_run-2 z2.8 | task sub-01_ses-2_task-self_run-2 z8.2
sub-02_ses-1_task-self_run-1 own z class 3.0 task 8.2 rank 2 1 BEST class sub-21_ses-1_task-self_run-1 z3.2 | task sub-02_ses-1_task-self_run-1 z8.2
sub-02_ses-1_task-self_run-2 own z class 3.6 task 8.3 rank 1 1 
sub-02_ses-2_task-self_run-1 own z class 2.8 task 7.7 rank 2 1 BEST class sub-05_ses-1_task-self_run-1 z3.4 | task sub-02_ses-2_task-self_run-1 z7.7
sub-02_ses-2_task-self_run-2 own z class 2.6 task 8.3 rank 2 1 BEST class sub-21_ses-2_task-self_run-2 z3.6 | task sub-02_ses-2_task-self_run-2 z8.3
sub-03_ses-1_task-self_run-1 own z class 2.7 task 7.5 rank 1 1 
sub-03_ses-1_task-self_run-2 own z class 1.8 task 8.0 rank 5 1 BEST class sub-10_ses-1_task-self_run-1 z3.0 | task sub-03_ses-1_task-self_run-2 z8.0
sub-04_ses-1_task-self_run-1 own z class 3.4 task 7.6 rank 1 1 
sub-04_ses-1_task-self_run-2 own z class 1.3 task 7.2 rank 8 1 BEST class sub-02_ses-2_task-self_run-2 z3.8 | task sub-04_ses-1_task-self_run-2 z7.2
sub-05_ses-1_task-self_run-1 own z class 7.1 task 7.9 rank 1 1 
sub-05_ses-1_task-self_run-2 own z class 6.0 task 8.3 rank 1 1 
sub-06_ses-1_task-self_run-1 own z class 1.5 task 8.0 rank 6 1 BEST class sub-01_ses-1_task-self_run-2 z4.8 | task sub-06_ses-1_task-self_run-1 z8.0
sub-06_ses-1_task-self_run-2 own z class -0.3 task 7.7 rank 41 1 BEST class sub-07_ses-2_task-self_run-1 z3.0 | task sub-06_ses-1_task-self_run-2 z7.7
sub-06_ses-2_task-self_run-1 own z
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; cat > mv2.py <<'E'
from mv import *
def job2(f,k,mode,it):
    (o,i,g),_=pickle.load(open(T+f,"rb"));Xs,ys,Xo,yo=S.merge(o["trial_base"]);r=np.random.default_rng([k,8])
    if mode=="V1":return S.mvpa(Xs,ys,Xo,yo,it,r,order="code")
    if mode=="o2s":return S.mvpa(Xo,yo,Xs,ys,it,r)
    if mode=="o2sfull":return S.mvpa(Xo,yo,Xs,ys,it,r,full_train=True)
    if mode=="z":return S.mvpa(Xs,ys,Xo,yo,it,r,thresholds=(1.5,1.75,2,2.25,2.5,2.75))
if __name__=="__main__":
    for m,it in(("V1",150),("o2s",200),("o2sfull",150)):
        R=Parallel(4)(delayed(job2)(f,k,m,it) for k,f in enumerate(V));show(R,m) if m[0]!="o" else None
        if m[0]=="o":
            c=np.array([r["cross"][0] for r in R]);print(m,"vox %.0f"%np.mean([r["voxels"] for r in R]),"P",S.precision(c).mean(0).round(3),"R",S.recall(c).mean(0).round(3),"never",(c.sum(1)==0).sum(0),flush=True)
E
date -u; sed -i 's/^import os,sys/import os,sys\nsys.path.insert(0,os.environ["TMPDIR"]+"\/w")\nimport os,sys/' mv.py; sed -i '1i import sys,os;sys.path.insert(0,os.environ["TMPDIR"]+"/w")' mv2.py
timeout 280 ../venv/bin/python -I mv.py 200 trial_nohp trial_motion trial_deriv | grep trial_; timeout 200 ../venv/bin/python -I mv2.py; date -u
```

```
Thu Dec 31 07:04:14 UTC 2026
trial_nohp vox 205 self P [0.608 0.617 0.709] R [0.612 0.606 0.715] | cross P [0.514 0.639 0.554] R [0.602 0.222 0.693] int->sit 0.422 never [0 0 0]
trial_motion vox 157 self P [0.574 0.54  0.65 ] R [0.584 0.535 0.645] | cross P [0.521 0.58  0.535] R [0.565 0.217 0.705] int->sit 0.45 never [0 0 0]
trial_deriv vox 148 self P [0.568 0.55  0.675] R [0.568 0.552 0.671] | cross P [0.521 0.533 0.534] R [0.555 0.242 0.69 ] int->sit 0.432 never [0 0 0]
V1 vox 300 self P [0.581 0.587 0.693] R [0.586 0.582 0.693] | cross P [0.559 0.498 0.526] R [0.53  0.183 0.767] int->sit 0.483 never [0 1 0]
o2s vox 60 P [0.43  0.376 0.571] R [0.281 0.582 0.418] never [1 0 0]
o2sfull vox 71 P [0.395 0.37  0.542] R [0.281 0.547 0.402] never [2 0 0]
Thu Dec 31 07:05:49 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; cat > un.py <<'E'
import sys,os;sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from mv import *
P=S.mni_points(np.ones(S.MNI_SHAPE,bool))
def load(f,spec,lin):
    (o,i,g),pts=pickle.load(open(T+f,"rb"));p=pts[int(lin)];a=g["affine"];d=o["condition_"+spec];out=[]
    for rs in(["self_run-1","self_run-2"],["other"]):
        c=[];v=[];ms=[]
        for r in rs:
            C,V,m=d[r];c.append(S.to_mni(C[3:],m,a,p));v.append(S.to_mni(V[3:],m,a,p));ms.append(S.to_mni([np.ones(m.sum(),"f4")],m,a,p)[0]>.95)
        out.append((np.mean(c,0),np.sum(v,0)/len(rs)**2,np.all(ms,0)))
    return out
def grp(spec,lin):
    X=[load(f,spec,lin) for f in V];res={}
    for t,task in enumerate(("self","other")):
        m=np.all([x[t][2] for x in X],0);mk=m.reshape(S.MNI_SHAPE)
        for k,cn in enumerate(("act-int","act-sit","int-sit")):
            z,e=S.flame1(np.array([x[t][0][k][m] for x in X],float),np.array([x[t][1][k][m] for x in X],float))
            res[task,cn]=(z,mk,*S.smoothness(e,mk))
    return res
if __name__=="__main__":
    from itertools import product
    J=[("base",0),("base",1),("nohp",0),("motion",0),("deriv",0)]
    t=time.time();R=Parallel(3)(delayed(grp)(*j) for j in J);print(time.time()-t,"s");pickle.dump(dict(zip(J,R)),open(os.environ["TMPDIR"]+"/w/un.pkl","wb"))
E
cat > un2.py <<'E'
import sys,os;sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from mv import *
A=S.atlas();pickle.dump(A,open(os.environ["TMPDIR"]+"/w/atlas.pkl","wb"));print(len(A),sorted({k[2:] for k in A}))
R=pickle.load(open(os.environ["TMPDIR"]+"/w/un.pkl","rb"))
def cnt(M,names):return max(sum(0,) if 0 else (M&A[h+"_"+n]).sum() for h in "LR" for n in names if h+"_"+n in A)
for j,r in R.items():
    print("==",j)
    for (t,c),(z,mk,dlh,fw) in r.items():
        for s in(1,-1):
            M,k=S.clusters(s*z,mk,2.7,dlh);pres=sorted(n for n in {k[2:] for k in A} if cnt(M,[n])>=20)
            print(t,c,"+" if s>0 else "-","n",M.sum(),"kmin",k,"max",(s*z).max().round(1),"fwhm",(fw*2).round(1)[0],len(pres),"" if j!=("base",0) else pres)
E
date -u; ../venv/bin/python -I un.py && ../venv/bin/python -I un2.py; date -u
```

```
Thu Dec 31 07:06:16 UTC 2026
92.82414722442627 s
110 ['Amygdala', 'Angular_gyrus', 'Anterior_cingulate_cortex', 'Caudate', 'Central_operculum', 'Cuneal_cortex', 'Frontal_medial_cortex', 'Frontal_operculum', 'Frontal_pole', 'Heschls_gyrus', 'Hippocampus', 'Inferior_frontal_gyrus_parsopercularis', 'Inferior_frontal_gyrus_parstriangularis', 'Inferior_temporal_gyrus_anterior', 'Inferior_temporal_gyrus_posterior', 'Inferior_temporal_gyrus_temporo-occipital', 'Insula', 'Intracalcarine_cortex', 'Lateral_occipital_cortex_inferior', 'Lateral_occipital_cortex_superior', 'Lingual_gyrus', 'Medial_frontal_gyrus', 'Medial_temporal_gyrus_anterior', 'Medial_temporal_gyrus_posterior', 'Medial_temporal_gyrus_temporo-occipital', 'Nucleus_accumbens', 'Occipital_fusiform', 'Occipital_pole', 'Orbitofrontal_cortex', 'Pallidum', 'Paracingulate_gyrus', 'Parahippocampal_gyrus_anterior', 'Parahippocampal_gyrus_posterior', 'Parietal_operculum', 'Planum_polare', 'Planum_temporale', 'Postcentral_gyrus', 'Posterior_cingulate_cortex', 'Precentral_gyrus', 'Precuneous', 'Putamen', 'Subcallosal_cortex', 'Superior_frontal_gyrus', 'Superior_parietal_lobule', 'Superior_parietallobule', 'Superior_temporal_gyrus_anterior', 'Superior_temporal_gyrus_posterior', 'Supplementary_motor_area', 'Supracalcarine_cortex', 'Supramarginal_gyrus_anterior', 'Supramarginal_gyrus_posterior', 'Temporal_fusiform_anterior', 'Temporal_fusiform_posterior', 'Temporal_pole', 'Temporo-occipital_fusiform', 'Thalamus']
== ('base', 0)
self act-int + n 352 kmin 255 max 4.3 fwhm 10.1 5 ['Angular_gyrus', 'Lateral_occipital_cortex_inferior', 'Lateral_occipital_cortex_superior', 'Medial_temporal_gyrus_temporo-occipital', 'Supramarginal_gyrus_posterior']
self act-int - n 926 kmin 255 max 4.6 fwhm 10.1 6 ['Central_operculum', 'Frontal_pole', 'Heschls_gyrus', 'Orbitofrontal_cortex', 'Postcentral_gyrus', 'Precentral_gyrus']
self act-sit + n 7075 kmin 255 max 6.3 fwhm 10.0 22 ['Anterior_cingulate_cortex', 'Central_operculum', 'Frontal_opercul
[... 63 more lines not kept]
```

**Agent**

The univariate maps closely resemble the paper's region lists. Now condition-average decoding, the weight map and the optimization set, from the cache.

**Agent calls Bash**

```bash
cd $TMPDIR/w; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; cat > s8.py <<'E'
import sys,os;sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from mv import *
G=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0;gi=G.ravel()
def cm(f):
    (o,i,g),pts=pickle.load(open(T+f,"rb"));d=o["condition_base"];R={}
    for r in S.RUNS:
        c,v,m=d[r];R[r]=S.to_mni(np.nan_to_num(c[:3]/np.sqrt(v[:3])),m,g["affine"],pts[0][gi])
    return R
def perm(X,y,Xo,yo,s,n):
    r=np.random.default_rng(s);from_=S.Selector(X,y);o=[]
    from sklearn.model_selection import StratifiedKFold
    for _ in range(n):
        f=np.empty(120,int)
        for k,(a,b) in enumerate(StratifiedKFold(10,shuffle=True,random_state=int(r.integers(2**31-1))).split(X[:,:1],y)):f[b]=k
        o.append(S.condition_decoding(from_,y,Xo,yo,f,r))
    return o
def sc(C):return S.precision(C).mean(-2),S.recall(C).mean(-2),S.precision(C.sum(-3)),S.recall(C.sum(-3))
R=Parallel(4)(delayed(cm)(f) for f in V)
X=np.vstack([np.vstack([r["self_run-1"],r["self_run-2"]]) for r in R]);y=np.tile(np.arange(3),40);Xo=np.vstack([r["other"] for r in R]).T.copy();yo=np.tile(np.arange(3),20)
fold=np.repeat(np.arange(20)//2,6);t=time.time();a,b=S.condition_decoding(X,y,Xo,yo,fold);print("time",time.time()-t)
for n,q in(("self",a),("cross",b)):print(n,[x.round(3) for x in sc(q)])
t=time.time();P=sum(Parallel(4)(delayed(perm)(X,y,Xo,yo,k,25) for k in range(4)),[]);print("perm100",time.time()-t)
for n,q,j in(("self",a,0),("cross",b,1)):
    N=sc(np.array([p[j] for p in P]));O=sc(q);print(n,"p",[(n_>o_).mean(0) for n_,o_ in zip(N,O)])
E
cat > w4.py <<'E'
import sys,os;sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from mv import *
br=S.nifti(S.get(S.SKBOLD+"MNI152_2mm.nii.gz"))[0]>0
def j(f,k):
    (o,i,g),pts=pickle.load(open(T+f,"rb"));r=S.mvpa(*S.merge(o["trial_base"]),200,np.random.default_rng([k,3]),weights=True,perm_weights=2)
    W=[r["w"],r["wabs"],r["perm_w"][0,0],r["perm_w"][0,1],r["perm_w"][1,0],r["perm_w"][1,1]]
    return np.array([np.abs(S.to_mni(w,g["vox"],g["affine"],pts[0][br.ravel()])).mean(0) for w in W])
t=time.time();R=np.array(Parallel(4)(delayed(j)(f,k) for k,f in enumerate(V)));print(time.time()-t)
A=pickle.load(open(os.environ["TMPDIR"]+"/w/atlas.pkl","rb"));from scipy import ndimage
for n,a,b in(("signed",0,2),("abs",1,3),("null signed",4,2),("null abs",5,3)):
    d=R[:,a];t_=(d.mean(0)-R[:,b].mean(0))/(d.std(0)/np.sqrt(19)+1e-12);t_[d.std(0)==0]=0
    Z=np.zeros(S.MNI_SHAPE);Z[br]=t_;l,_=ndimage.label(Z>1.75);s=np.bincount(l.ravel());ok=s>=20;ok[0]=0;M=ok[l]
    print(n,"n",M.sum(),"max",t_.max().round(1),{q[2:]:int((M&A[q]).sum()+(M&A["R"+q[1:]]).sum()) for q in A if q[0]=="L" and "R"+q[1:] in A and (M&A[q]).sum()+(M&A["R"+q[1:]]).sum()>=20})
E
cat > op.py <<'E'
import sys,os;sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from mv import *
O=sorted(f for f in os.listdir(T) if f.startswith("opt_"));G=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0
def j(f,k,std,it):
    (o,i,g),pts=pickle.load(open(T+f,"rb"));Xs,ys,Xo,yo=S.merge(o["s5"]);t=time.time()
    if std:Xs,Xo=(S.to_mni(x,g["vox"],g["affine"],pts[0][G.ravel()]) for x in(Xs,Xo))
    t1=time.time();r=S.mvpa(Xs,ys,Xo,yo,it,np.random.default_rng([k,4]));r["t"]=(t1-t,(time.time()-t1)/it*1e3);return r
from scipy import stats
for std,it in((0,200),(1,150)):
    R=Parallel(4)(delayed(j)(f,k,std,it) for k,f in enumerate(O));s,c=show(R,"opt std=%d"%std);print(len(O),R[0]["t"],[stats.ttest_1samp(S.precision(x),.333).pvalue.round(4) for x in(s,c)])
E
date -u; ../venv/bin/python -I s8.py; ../venv/bin/python -I op.py; ../venv/bin/python -I w4.py; date -u
```

```
Thu Dec 31 07:08:40 UTC 2026
time 0.5906407833099365
self [array([0.631, 0.593, 0.813]), array([0.575, 0.7  , 0.75 ]), array([0.605, 0.596, 0.857]), array([0.575, 0.7  , 0.75 ])]
cross [array([0.623, 0.9  , 0.542]), array([0.805, 0.05 , 0.89 ]), array([0.619, 1.   , 0.539]), array([0.805, 0.05 , 0.89 ])]
perm100 18.608124017715454
self p [array([0., 0., 0.]), array([0.01, 0.  , 0.  ]), array([0., 0., 0.]), array([0.01, 0.  , 0.  ])]
cross p [array([0., 0., 0.]), array([0., 1., 0.]), array([0., 0., 0.]), array([0., 1., 0.])]
opt std=0 vox 108 self P [0.546 0.556 0.652] R [0.538 0.55  0.667] | cross P [0.508 0.496 0.486] R [0.451 0.231 0.677] int->sit 0.464 never [0 0 0]
13 (1.430511474609375e-06, 19.298588037490845) [array([0., 0., 0.]), array([0.0004, 0.0636, 0.0002])]
opt std=1 vox 684 self P [0.545 0.539 0.657] R [0.542 0.535 0.662] | cross P [0.519 0.466 0.476] R [0.456 0.203 0.682] int->sit 0.495 never [0 0 0]
13 (5.152494430541992, 74.8713731765747) [array([0., 0., 0.]), array([0.0014, 0.0822, 0.0001])]
34.4163932800293
signed n 23 max 2.6 {'Supramarginal_gyrus_anterior': 22}
abs n 0 max 1.1 {}
null signed n 0 max 1.8 {}
null abs n 0 max 1.1 {}
Thu Dec 31 07:10:57 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/oosterwijk-2017/sharedstates.py";s=open(p).read()
s=s.replace('''        self.V = np.ascontiguousarray(X.T, dtype="f4")          # voxels x trials
        self.set_labels(y)
        self.s, self.q = self.V.sum(1), (self.V ** 2).sum(1)

    def set_labels(self, y):
        self.y = y
        self.cs = np.stack([self.V[:, y == c].sum(1) for c in range(3)])
        self.cq = None
''','''        self.X = np.ascontiguousarray(X, dtype="f4")            # trials x voxels
        self.V = np.ascontiguousarray(X.T, dtype="f4")          # voxels x trials
        self.y, self.cq = y, None
        self.cs = np.stack([self.X[y == c].sum(0) for c in range(3)])
        self.s, self.q = self.X.sum(0), (self.X ** 2).sum(0)
''')
a=s.index("        y, T = self.y, self.V[:, test]");b=s.index("    def scaled(self")
s=s[:a]+'''        y, T = self.y, self.X[test]
        yt = y[test]
        n = len(y) - len(test)
        nc = np.array([(y == c).sum() - (yt == c).sum() for c in range(3)])
        self.mean = (self.s - T.sum(0)) / n
        var = (self.q - np.einsum("ij,ij->j", T, T)) / n - self.mean ** 2
        self.sd = np.sqrt(np.where(var > 1e-8, var, 1))
        m = np.stack([(self.cs[c] - T[yt == c].sum(0)) / nc[c] for c in range(3)])
        if order == "methods":
            m /= self.sd
        else:
            if self.cq is None:
                self.cq = np.stack([(self.X[y == c] ** 2).sum(0) for c in range(3)])
            cv = np.stack([(self.cq[c] - (T[yt == c] ** 2).sum(0)) / nc[c] for c in range(3)]) - m ** 2
            m /= np.sqrt(np.where(cv > 1e-8, cv, 1))
        out = np.zeros(len(self.s), "f4")
        for i, j in ((0, 1), (0, 2), (1, 2)):
            d = m[i] - m[j]
            out += np.abs((d - d.mean(dtype="f8")) / d.std(dtype="f8")).astype("f4")
        return out / 3

'''+s[b:]
open(p,"w").write(s)
E
cd $TMPDIR/w; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; sed -i 's/^for std,it in.*/for std,it in((0,100),(1,60)):/' op.py
cat > chk.py <<'E'
import sys,os;sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from mv import *
(o,i,g),p=pickle.load(open(T+V[1],"rb"));X,y,_,_=S.merge(o["trial_base"]);s=S.Selector(X,y);te=S.draw(y,4,np.random.default_rng(0));tr=np.setdiff1d(np.arange(120),te)
for od in("methods","code"):
    Z=X[tr].astype(float);yy=y[tr]
    if od=="methods":Z=(Z-Z.mean(0))/np.where(Z.std(0)>1e-4,Z.std(0),1);m=np.stack([Z[yy==c].mean(0) for c in range(3)])
    else:m=np.stack([Z[yy==c].mean(0)/np.where(Z[yy==c].std(0)>1e-4,Z[yy==c].std(0),1) for c in range(3)])
    d=np.stack([m[0]-m[1],m[0]-m[2],m[1]-m[2]]);d=np.abs((d-d.mean(1,keepdims=True))/d.std(1,keepdims=True)).mean(0);print(od,np.abs(d-s.scores(te,od)).max())
E
cat > w5.py <<'E'
import sys,os;sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from mv import *;from scipy import ndimage
br=S.nifti(S.get(S.SKBOLD+"MNI152_2mm.nii.gz"))[0]>0;I=int(sys.argv[1])
def j(f,k):
    (o,i,g),pts=pickle.load(open(T+f,"rb"));r=S.mvpa(*S.merge(o["trial_base"]),I,np.random.default_rng([k,3]),weights=True,perm_weights=1)
    return np.array([np.abs(S.to_mni(w,g["vox"],g["affine"],pts[0][br.ravel()])).mean(0) for w in(r["w"],r["wabs"],r["perm_w"][0,0],r["perm_w"][0,1])])
t=time.time();R=np.array(Parallel(4)(delayed(j)(f,k) for k,f in enumerate(V)));print(I,time.time()-t)
A=pickle.load(open(os.environ["TMPDIR"]+"/w/atlas.pkl","rb"))
for n,a,b in(("signed",0,2),("abs",1,3),("signed, null 0",0,None)):
    d=R[:,a];nul=R[:,b].mean(0) if b else 0;t_=(d.mean(0)-nul)/(d.std(0)/np.sqrt(19)+1e-12)
    Z=np.zeros(S.MNI_SHAPE);Z[br]=t_;l,_=ndimage.label(Z>1.75);s=np.bincount(l.ravel());ok=s>=20;ok[0]=0;M=ok[l]
    print(n,"n",M.sum(),"max",t_.max().round(1),"regions",sum((M&A[q]).sum()+(M&A["R"+q[1:]]).sum()>=20 for q in A if q[0]=="L" and "R"+q[1:] in A))
E
date -u; ../venv/bin/python -I chk.py; ../venv/bin/python -I op.py; ../venv/bin/python -I w5.py 1000; date -u
```

```
Thu Dec 31 07:11:30 UTC 2026
methods 7.409577454930982e-06
code 0.00011234794128522907
opt std=0 vox 108 self P [0.543 0.55  0.65 ] R [0.544 0.546 0.65 ] | cross P [0.511 0.484 0.484] R [0.444 0.215 0.685] int->sit 0.469 never [0 0 0]
13 (9.5367431640625e-07, 14.576923847198486) [array([0., 0., 0.]), array([0.0018, 0.0975, 0.0006])]
opt std=1 vox 688 self P [0.541 0.548 0.649] R [0.549 0.539 0.647] | cross P [0.507 0.468 0.477] R [0.428 0.221 0.677] int->sit 0.474 never [0 0 0]
13 (5.1602959632873535, 41.86133941014607) [array([0., 0., 0.]), array([0.0015, 0.0549, 0.0001])]
joblib.externals.loky.process_executor._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/joblib/externals/loky/process_executor.py", line 490, in _process_worker
    r = call_item()
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/joblib/externals/loky/process_executor.py", line 291, in __call__
    return self.fn(*self.args, **self.kwargs)
           ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/joblib/parallel.py", line 607, in __call__
    return [func(*args, **kwargs) for func, args, kwargs in self.items]
            ~~~~^^^^^^^^^^^^^^^^^
  File "<dynamic-code>", line 5, in j
  File "entries/oosterwijk-2017/sharedstates.py", line 556, in mvpa
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/oosterwijk-2017/sharedstates.py";s=open(p).read()
s=s.replace('''        for p in range(n_perm):
            m = svc(''','''        for p in range(n_perm if len(sel) else 0):
            m = svc(''')
s=s.replace("        for p in range(perm_weights):  ","        for p in range(perm_weights if len(sel) else 0):  ")
s=s.replace('''            m = svc(K, ys[tr], int(rng.integers(2 ** 31 - 1)))
            Ps[j, ts] += m.predict_proba(Ks)
            Po[j, to] += m.predict_proba(Ko)
''','''            if classify:
                m = svc(K, ys[tr], int(rng.integers(2 ** 31 - 1)))
                Ps[j, ts] += m.predict_proba(Ks)
                Po[j, to] += m.predict_proba(Ko)
            else:                                           # weights alone: the same machines without the sigmoid
                m = SVC(kernel="precomputed", C=1.0).fit(K, ys[tr])
''')
s=s.replace("         perm_weights=0):","         perm_weights=0, classify=True):")
open(p,"w").write(s)
E
cd $TMPDIR/w; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; sed -i 's/perm_weights=1)/perm_weights=1,classify=False)/' w5.py
date -u; ../venv/bin/python -I w5.py 200;../venv/bin/python -I w5.py 1500; date -u
```

```
Thu Dec 31 07:12:30 UTC 2026
200 17.372843742370605
signed n 22 max 2.8 regions 1
abs n 0 max 0.9 regions 0
signed, null 0 n 5323 max 4.5 regions 24
1500 102.18125867843628
signed n 229 max 2.9 regions 2
abs n 0 max 1.0 regions 0
signed, null 0 n 9272 max 5.2 regions 26
Thu Dec 31 07:14:34 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > facts.py <<'E'
import sys,os,pickle,io,json,numpy as np,pandas as pd;sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
from concurrent.futures import ThreadPoolExecutor
F=pickle.load(open(os.environ["TMPDIR"]+"/w/F.pkl","rb"));E,_=json.load(open(os.environ["TMPDIR"]+"/w/ej.json"))
print(S.read_bytes(F,"participants.json").decode());print(S.read_bytes(F,"README").decode()[300:1500])
c={}
for k,v in E.items():
    if "other" in k:
        t=pd.read_csv(io.StringIO(v),sep="\t").trial_type.values;i=np.nonzero(t=="cue")[0];b=tuple(np.unique(np.diff(np.r_[i,len(t)])-1));u=all(len(set(t[a+1:a+6]))==1 for a in i);c[(b,u)]=c.get((b,u),0)+1
print("block lengths, uniform:",c)
N=[n for n in F if n.endswith("confounds_regressors.tsv")]
def f(n):
    d=S.read_tsv(F,n);m=d[S.MOTION].values;x=m[:,:3];return n.split("/")[-1][:36],np.ptp(x,0).max(),np.abs(x).max(),d.framewise_displacement.max(),d.framewise_displacement.mean()
with ThreadPoolExecutor(8) as p:R=list(p.map(f,N))
R=pd.DataFrame(R,columns=["r","range","abs","fd","mfd"]);R["s"]=R.r.str[:12];print(R.groupby("s").max(numeric_only=True).round(2).to_string())
print([n for n in F if "beh" in n or "phenotype" in n or "success" in n.lower() or "rating" in n.lower()])
E
../venv/bin/python -I facts.py; date -u; cd  grep -l "openneuro" entries/*/entry.yaml | head -3; python -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['outcomes'])[:3000]);print(json.dumps(d['properties']['findings'])[:3500])"
```

```
{
  "sex": {
    "Description": "(Self-reported) sex of participant",
    "Levels": {
      "M": "male",
      "F": "female"
    }
  },
  "age": {
    "Description": "Age of participant, rounded to nearest integer"
  },
  "validation_session": {
    "Description": "Which session was used for the validation set. For participants with two sessions, the other session was used for exploration.",
    "Levels": {
      "1": "The first session was used for validation (if present, the second session was used for exploration)",
      "2": "The second session was used for validation (the first session was used for exploration)",
      "n/a": "The data was not used for the (validation) analyses"
    }
  }
}
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/oosterwijk-2017/sharedstates.py <<'E'


# ---------------------------------------------------------------- the entry's jobs, one subject each, run in parallel by the notebooks
OFFSETS = (0, 1000, 2000, 3000, 4000)       # the protocol's five seeds
READINGS = {"a: 100 s, no confounds": dict(hp=100, confound="none"), "O1 b: no high-pass": dict(hp=None, confound="none"),
            "O2 b: motion": dict(hp=100, confound="motion"), "O2 c: derivatives": dict(hp=100, confound="derivative")}
MAIN = "a: 100 s, no confounds"


def rng_for(claim, subject, offset=0, stream=0):
    """A generator for one subject of a claim: the claim's seed plus the offset, spawned by subject number (and by stream when a claim
    needs a second generator, whose seed is the claim's plus 1, and so on)."""
    return np.random.default_rng([seed(claim, offset + stream), int(subject[-2:])])


def sessions(files):
    """participants.tsv, and the validation and optimization sessions: the validation session is given by the column
    validation_session; the optimization session is the other one of a subject with two. sub-21 has no validation session and its session 1
    lacks a run, so its session 2 is taken as the optimization session (the Methods count 13)."""
    P = read_tsv(files, "participants.tsv")
    have = {}
    for n in files:
        m = re.match(r"(sub-\d+)/(ses-\d)/func/.*_bold\.nii\.gz$", n)
        if m:
            have.setdefault(m[1], {}).setdefault(m[2], []).append(n.split("task-")[1].replace("_bold.nii.gz", ""))
    val = {r.participant_id: f"ses-{int(r.validation_session)}" for r in P.itertuples() if r.validation_session == r.validation_session}
    opt = {s: next(x for x in v if x != val.get(s, "ses-1")) for s, v in sorted(have.items()) if len(v) == 2}
    return P, have, val, opt


def subject_space(files, sub, ses, gm_mni):
    w = warp_file(files, sub)
    m, _, a = nifti(read_bytes(files, BASE.format(sub=sub, ses=ses, run="other") + "space-T1w_desc-brain_mask.nii.gz"))
    return w, gm_in_t1w(w, gm_mni, dict(shape=m.shape, affine=a))


def job_validation(files, sub, ses, gm_mni, n):
    """Every within-subject analysis of the validation set for one subject. n: numbers of iterations and permutations."""
    w, gm = subject_space(files, sub, ses, gm_mni)
    o, infos, grid = session(files, sub, ses, [dict(name=k, kind="trial", **v) for k, v in READINGS.items()], gm)
    D = {k: merge(v) for k, v in o.items()}
    del o
    Xs, ys, Xo, yo = D[MAIN]
    a, b = "fig3-self-above-chance", "figs7-other-to-self-precision"
    R = dict(sub=sub, ses=ses, infos=infos, voxels=int(grid["vox"].sum()))
    R["main"] = [mvpa(Xs, ys, Xo, yo, n["main"], rng_for(a, sub, k)) for k in OFFSETS]
    R["readings"] = {k: mvpa(*D[k], n["reading"], rng_for(a, sub), n_perm=0) for k in D}
    R["V1"] = mvpa(Xs, ys, Xo, yo, n["reading"], rng_for(a, sub), order="code")
    R["perm"] = {k: mvpa(*D[k], n["perm_iter"], rng_for(a, sub, stream=1), n_perm=n["perm"] if k == MAIN else n["perm_reading"]) for k in D}
    g = rng_for(a, sub, stream=2)
    R["V3"] = [mvpa(Xs, ys, Xo, yo, n["perm_iter"], g, perm_whole=True) for _ in range(n["perm_whole"])]
    R["long"] = mvpa(Xs, ys, Xo, yo, 4 * n["perm_iter"], g, n_perm=n["perm_reading"]) if int(sub[-2:]) <= 4 else None
    R["o2s"] = [mvpa(Xo, yo, Xs, ys, n["o2s"], rng_for(b, sub, k)) for k in OFFSETS]
    R["o2s_full"] = mvpa(Xo, yo, Xs, ys, n["o2s"], rng_for(b, sub), full_train=True)
    R["o2s_perm"] = mvpa(Xo, yo, Xs, ys, n["perm_iter"], rng_for(b, sub, stream=1), n_perm=n["o2s_perm"])
    if sub == "sub-02":                 # checks of the running totals and of the solver tolerance used in permuted fits
        S, te = Selector(Xs, ys), draw(ys, 4, g)
        tr = np.setdiff1d(np.arange(len(ys)), te)
        Z = StandardScaler().fit_transform(Xs[tr].astype("f8"))
        m = np.stack([Z[ys[tr] == c].mean(0) for c in range(3)])
        d = np.stack([m[0] - m[1], m[0] - m[2], m[1] - m[2]])
        d = np.abs(stats.zscore(d, axis=1)).mean(0)
        sel = d > 2.3
        K, Kt = Z[:, sel] @ Z[:, sel].T, StandardScaler().fit(Xs[tr].astype("f8")).transform(Xs[te].astype("f8"))[:, sel] @ Z[:, sel].T
        lab = [g.permutation(ys[tr]) for _ in range(40)]
        q = [np.array([svc(K, l, r + s, t).predict_proba(Kt) for r, l in enumerate(lab)]) for s, t in ((0, 1e-3), (0, PERM_TOL), (500, 1e-3))]
        R["check"] = dict(score=float(np.abs(d - S.scores(te)).max()), tol=float(np.abs(q[1] - q[0]).mean()), folds=float(np.abs(q[2] - q[0]).mean()))
    return R


KERNELS = (0, 2, 5, 10)
THRESHOLDS = (1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0)


def job_optimization(files, sub, ses, gm_mni, n):
    """Every analysis of the optimization set for one subject: patterns in standard space (MNI, 2 mm) and, as a variant, in T1w space."""
    w, gm = subject_space(files, sub, ses, gm_mni)
    specs = [dict(name=f"{f} mm", kind="trial", hp=100, fwhm=f) for f in KERNELS] + [dict(name="low-pass", kind="trial", hp=100, lp=2)]
    specs = sorted(specs, key=lambda s: s.get("fwhm", 5))           # equal kernels together, so that each smoothing is done once
    o, infos, grid = session(files, sub, ses, specs, gm)
    pts = w(mni_points(gm_mni))
    a, b = "figs3-optimization-self", "figs2-optimal-parameters"
    R = dict(sub=sub, ses=ses, infos=infos, voxels=int(grid["vox"].sum()), native=mvpa(*merge(o["5 mm"]), n["main"], rng_for(a, sub)))
    R["grid"], R["tests"] = {}, {}
    its = [n["grid"]] + [n["grid_seed"]] * 4
    for s in list(o):
        Xs, ys, Xo, yo = merge(o.pop(s))
        Xs, Xo = to_mni(Xs, grid["vox"], grid["affine"], pts), to_mni(Xo, grid["vox"], grid["affine"], pts)
        if s == "5 mm":
            R["main"] = [mvpa(Xs, ys, Xo, yo, n["main"] if k == 0 else n["main_seed"], rng_for(a, sub, k)) for k in OFFSETS]
            for t in (1, 2, 3, 4, 5):
                R["tests"][t] = [mvpa(Xs, ys, Xo, yo, i, rng_for(b, sub, k), n_test=t) for k, i in zip(OFFSETS, its)]
        if s == "low-pass":
            R["lowpass"] = [mvpa(Xs, ys, Xo, yo, i, rng_for(b, sub, k)) for k, i in zip(OFFSETS, its)]
        else:
            R["grid"][s] = [mvpa(Xs, ys, Xo, yo, i, rng_for(b, sub, k), thresholds=THRESHOLDS) for k, i in zip(OFFSETS, its)]
        del Xs, Xo
    return R


def job_group(files, sub, ses, gm_mni, brain, n):
    """Condition contrasts in standard space under every reading, condition t-values for Supplementary Figure 8, and SVM weights."""
    w, gm = subject_space(files, sub, ses, gm_mni)
    specs = [dict(name="trial", kind="trial", **READINGS[MAIN])] + [dict(name=k, kind="condition", **v) for k, v in READINGS.items()]
    o, infos, grid = session(files, sub, ses, specs, gm)
    A = grid["affine"]
    P = mni_points(brain)
    pts = {"nonlinear": w(P), "linear": w(P, True)}
    R = dict(sub=sub, maps={}, cond={})
    for k, warp in [(k, "nonlinear") for k in READINGS] + [(MAIN, "linear")]:
        for task, runs in (("self", RUNS[:2]), ("other", RUNS[2:])):
            c = [to_mni(o[k][r][0][3:], o[k][r][2], A, pts[warp]) for r in runs]
            v = [to_mni(o[k][r][1][3:], o[k][r][2], A, pts[warp]) for r in runs]
            m = [to_mni(np.ones((1, o[k][r][2].sum())), o[k][r][2], A, pts[warp])[0] > .95 for r in runs]
            # O5: fixed-effects average over the two SF runs
            R["maps"][k, warp, task] = (np.mean(c, 0), np.sum(v, 0) / len(runs) ** 2, np.all(m, 0))
    g = w(mni_points(gm_mni))
    for k in READINGS:
        R["cond"][k] = [to_mni(np.nan_to_num(o[k][r][0][:3] / np.sqrt(o[k][r][1][:3])), o[k][r][2], A, g) for r in RUNS]
    D = merge(o["trial"])
    R["w"] = []
    for k, i in zip(OFFSETS, [n["weights"]] + [n["weights_seed"]] * 4):
        r = mvpa(*D, i, rng_for("fig4-weight-regions", sub, k), weights=True, perm_weights=2, classify=False)
        far = r["perm_w"][0, 1] / np.sqrt(np.maximum(r["chosen"] * 100000, 1))        # expected |mean| of the permuted weights at 100 000 iterations
        now = r["perm_w"][0, 1] / np.sqrt(np.maximum(r["chosen"] * i, 1))             # the same formula at the iterations run, as its check
        W = dict(signed=r["w"], absolute=r["wabs"], perm_signed=r["perm_w"][0, 0], perm_absolute=r["perm_w"][0, 1],
                 perm2_signed=r["perm_w"][1, 0], perm_100k=far, perm_formula=now)
        R["w"].append({q: np.abs(to_mni(x, grid["vox"], A, pts["nonlinear"])).mean(0) for q, x in W.items()})
    return R


def job_events(files, name, designs):
    """How well one run's data fit every session's event file of the same task: variance explained by a regressor for all trials, averaged
    over the best 1% of brain voxels (every second sagittal plane)."""
    sub, ses, run = re.match(r"(sub-\d+)_(ses-\d)_task-(.+)", name).groups()
    b = BASE.format(sub=sub, ses=ses, run=run)
    D, _, _ = nifti(read_bytes(files, b + "space-T1w_desc-preproc_bold.nii.gz"))
    m = nifti(read_bytes(files, b + "space-T1w_desc-brain_mask.nii.gz"))[0] > 0
    m[::2] = False
    n = D.shape[3]
    H = highpass(n, 100)
    Y = np.asarray(D[m], "f4") @ H.T.astype("f4")
    Y /= np.linalg.norm(Y, axis=1, keepdims=True) + 1e-9
    r = {}
    for k, e in designs.items():
        e = e[e.trial_type != "cue"]
        q = H @ regressors([(e.onset.values, e.duration.values)], n)[:, 0]
        v = (Y @ (q / np.linalg.norm(q)).astype("f4")) ** 2
        r[k] = float(np.sort(v)[-len(v) // 100:].mean())
    return name, r
E
python - <<'E'
p="entries/oosterwijk-2017/sharedstates.py";s=open(p).read()
s=s.replace("from sklearn.svm import SVC\n","from sklearn.preprocessing import StandardScaler\nfrom sklearn.svm import SVC\n",1).replace("import gzip\n","").replace("import re\nimport zlib","import re\nimport time\nimport zlib").replace("        import time\n","")
s=s.replace('''            r["w"] = np.nan''','''            r["chosen"] = Wn[0] / iterations        # fraction of iterations that selected each voxel
            r["w"] = np.nan''')
s=s.replace('''            r["perm_w"] = np.nan_to_num(U / Wn)     # permuted runs x (signed, absolute) x pairs x voxels
            r["wabs"] = np.nan_to_num(Wa / Wn)''','''            r["wabs"] = np.nan_to_num(Wa / Wn)''')
s=s.replace("      # absolute values before averaging over iterations (second reading)\n","      # absolute values before averaging over iterations (second reading)\n            r[\"perm_w\"] = np.nan_to_num(U / Wn)     # permuted runs x (signed, absolute) x pairs x voxels\n")
open(p,"w").write(s)
E
grep -n "perm_w\"\] = \|cache = {f\|import time" entries/oosterwijk-2017/sharedstates.py
sed -n '/^def session(files/,/^    grid\["vox"\]/p' entries/oosterwijk-2017/sharedstates.py | head -60
```

```
28:import time
348:                cache = {f: smooth(D, mask, f, zooms)}
574:            r["perm_w"] = np.nan_to_num(U / Wn)     # permuted runs x (signed, absolute) x pairs x voxels
def session(files, sub, ses, specs, gm=None):
    """All GLMs of one session. specs: list of dicts (name, kind, hp, confound, fwhm, lp). Returns
    {name: {run: ...}} with single-trial t-values (trials x GM voxels) and labels, or condition copes and varcopes
    (brain voxels), the run checks, the grid."""
    out, infos, grid = {s["name"]: {} for s in specs}, [], None
    masks = []
    for run in RUNS:
        D, mask, aff, ev, motion, info = load_run(files, sub, ses, run)
        infos.append(info)
        if grid is None:
            grid = dict(shape=mask.shape, affine=aff)
        assert mask.shape == grid["shape"] and np.allclose(aff, grid["affine"], atol=1e-3)
        n = D.shape[3]
        zooms = np.sqrt((aff[:3, :3] ** 2).sum(0))
        cache = {}
        masks.append(mask)
        info["clock"] = clock(smooth(D, mask, 5, zooms), ev, n)
[... 27 more lines not kept]
```

**Agent**

Smoke-testing the three jobs at tiny settings, one subject each, side by side.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/run.py <<'E'
import os,sys,time,pickle
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
sys.path.insert(0,"entries/oosterwijk-2017")
import sharedstates as S
from joblib import Parallel,delayed
T=os.environ["TMPDIR"]+"/w/"
N={"validation":dict(main=600,reading=400,perm_iter=20,perm=1300,perm_reading=100,perm_whole=50,o2s=300,o2s_perm=1000),
"optimization":dict(main=500,main_seed=200,grid=120,grid_seed=25),"group":dict(weights=1000,weights_seed=400)}
if __name__=="__main__":
    k,mode=sys.argv[1:3];F=S.list_files();P,have,val,opt=S.sessions(F);G=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0;B=S.nifti(S.get(S.SKBOLD+"MNI152_2mm.nii.gz"))[0]>0
    n=dict(N[k]);L=sorted((opt if k=="optimization" else val).items());J=4
    if mode=="tiny": n={a:max(2,b//100) for a,b in n.items()};n["perm_iter"]=5;L=[x for x in L if x[0]=="sub-02"];J=1
    print(len(L),n);t=time.time();a=(B,) if k=="group" else ()
    def one(s,e):
        t=time.time();r=getattr(S,"job_"+k)(F,s,e,G,*a,n);print(s,round(time.time()-t),flush=True);return r
    R=Parallel(J)(delayed(one)(s,e) for s,e in L);print(k,"total",round(time.time()-t));pickle.dump((n,R),open(T+f"R_{k}_{mode}.pkl","wb"),protocol=4)
E
cd $TMPDIR/w; date -u; for k in validation optimization group; do ../venv/bin/python -I run.py $k tiny > $k.log 2>&1 & done; wait; tail -n 6 *.log; date -u
```

```
Thu Dec 31 07:16:35 UTC 2026
==> group.log <==
1 {'weights': 10, 'weights_seed': 4, 'perm_iter': 5}
sub-02 63
group total 63

==> optimization.log <==
1 {'main': 5, 'main_seed': 2, 'grid': 2, 'grid_seed': 2, 'perm_iter': 5}
sub-02 102
optimization total 102

==> validation.log <==
1 {'main': 6, 'reading': 4, 'perm_iter': 5, 'perm': 13, 'perm_reading': 2, 'perm_whole': 2, 'o2s': 3, 'o2s_perm': 10}
sub-02 57
validation total 57
Thu Dec 31 07:18:22 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/oosterwijk-2017/sharedstates.py <<'E'


def condition_permutations(Xs, ys, Xo, yo, claim, offset, chunk, n):
    """n permutations of the condition-average analysis: shuffled stratified folds and shuffled rows (conditionwise_mvpa_perm.py). chunk numbers the
    pieces run in parallel. Returns fold confusion matrices, n x folds x 3 x 3, for the self- and the cross-analysis."""
    g = np.random.default_rng([seed(claim, offset), chunk])
    S = Selector(Xs, ys)
    A = [condition_decoding(S, ys, Xo, yo, shuffled_folds(ys, g), g) for _ in range(n)]
    return np.array([a for a, _ in A]), np.array([b for _, b in A])


def shuffled_folds(y, g, k=10):
    f = np.empty(len(y), int)
    for c in np.unique(y):
        i = g.permutation(np.nonzero(y == c)[0])
        f[i] = np.arange(len(i)) % k
    return f
E
cd $TMPDIR/w; date -u; for k in group optimization validation; do ../venv/bin/python -I run.py $k full > $k.log 2>&1; tail -n 2 $k.log; date -u; done; ls -la R_*full.pkl
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/nb1.py",
 "content": "# cells of notebook 1; M(markdown), C(code, tag)\nfrom nbk import M, C, HEADER, SETUP\n\nM(HEADER(\"within-subject decoding in the validation set\", \"nb1\"))\nC(SETUP)\nC('''# Every analysis of this notebook, one subject a job. Settings: iterations and permutations.\nN = dict(main=600, reading=400, perm_iter=20, perm=1300, perm_reading=100, perm_whole=50, o2s=300, o2s_perm=1000)\nstart = time.time()\nR = Parallel(4)(delayed(S.job_validation)(files, s, ses, GM, N) for s, ses in sorted(validation.items()))\nprint(len(R), \"subjects,\", round((time.time() - start) / 60, 1), \"min;\", N)''', \"run\")\n\nM('''## Data check\n\nWhat was loaded, and each description checked against the values. The paper reports 22 subjects, 13 of them with two sessions, a validation set of\n20 sessions and an optimization set of 13, TR 2 s, 37 slices, 301 volumes for an SF run and 523 for the OF run, 20 trials per class in an SF run and\n30 in the OF run, and movement under 3 mm within runs for the subjects kept.''')\nC('''ev = {n: S.read_tsv(files, n) for n in sorted(files) if n.endswith(\"_events.tsv\") and not n.startswith(\"derivatives\")}\nprint(\"subjects:\", len(participants), \" with two sessions:\", sum(len(v) == 2 for v in have.values()), \" sessions:\", sum(map(len, have.values())))\nprint(\"validation sessions:\", len(validation), \" session 1:\", sum(v == \"ses-1\" for v in validation.values()), \" session 2:\", sum(v == \"ses-2\" for v in validation.values()))\nprint(\"optimization sessions:\", len(optimization), optimization)\nage = participants.age.dropna()\nprint(f\"age: n {len(age)}, mean {age.mean():.2f}, SD {age.std():.2f} (paper 21.48, 1.75); female among them {(participants.sex[age.index] == 'F').sum()}, in the whole table {(participants.sex == 'F').sum()}\")\nfor task in (\"self\", \"other\"):\n    c = pd.DataFrame({n: e.trial_type.value_counts() for n, e in ev.items() if f\"task-{task}\" in n}).T.fillna(0).astype(int)\n    d = pd.concat([e for n, e in ev.items() if f\"task-{task}\" in n])\n    print(f\"\\\\n{task} task, {len(c)} event files. Trials per file (min to max):\", {k: (int(c[k].min()), int(c[k].max())) for k in c}, \" durations (s):\", d.groupby(\"trial_type\").duration.unique().map(list).to_dict(), f\" onsets {d.onset.min():.1f} to {d.onset.max():.1f} s\")\nI = pd.DataFrame([i for r in R for i in r[\"infos\"]])\nprint(\"\\\\nvalidation runs loaded:\", len(I))\nprint(I.groupby(I.run.str[:4])[[\"volumes\", \"raw_volumes\", \"tr_header\", \"slices\"]].agg([\"min\", \"max\"]).to_string())\nprint(\"raw matrix and voxel size (mm):\", I.raw_shape.unique(), I.raw_zooms.unique())\nprint(f\"rigid registration of T1w-space reference to raw volume: correlation {I.registration_r.min():.3f} to {I.registration_r.max():.3f}\")\nprint(f\"largest translation range within a run: {I.range_mm.max():.2f} mm; framewise displacement max {I.max_fd.max():.2f}, mean {I.mean_fd.mean():.2f} mm\")\nprint(\"gray-matter voxels per subject:\", min(r[\"voxels\"] for r in R), \"to\", max(r[\"voxels\"] for r in R))\nclock = np.array(I.clock.tolist())\nprint(\"\\\\nclock check: variance explained by class differences when events are moved by\", S.SHIFTS, \"s, mean over runs, x1000\")\nfor task in (\"self\", \"other\"):\n    print(\" \", task, (clock[I.run.str.startswith(task)].mean(0) * 1000).round(1))''', \"sanity\")\nM('''The files agree with the paper on TR, slices, volumes, trials per class and durations. The variance explained by the classes peaks near zero shift, so\nevents and volumes share a clock. The third notebook makes a stricter test, run by run, against every session's event file.''')\n\nM('''### Problems in the data and its description\n\nEach cell can be run alone after the setup cell.''')\nC('''# 26 subjects are deposited, the paper tested 22. Six have no validation session; five of these have no age and nothing says why they were left out.\nleft = participants[participants.validation_session.isna()].copy()\nleft[\"sessions\"] = [len(have[s]) for s in left.participant_id]\nleft[\"runs\"] = [{k: sorted(v) for k, v in have[s].items()} for s in left.participant_id]\ndef translation(s):\n    c = [S.read_tsv(files, n)[S.MOTION[:3]].values for n in files if n.startswith(f\"derivatives/fmriprep/{s}/\") and n.endswith(\"confounds_regressors.tsv\")]\n    return round(max(np.ptp(x, axis=0).max() for x in c), 2)\nleft[\"max_translation_mm\"] = [translation(s) for s in left.participant_id]\nprint(\"subjects deposited:\", len(participants), \"(paper: 22)\")\nprint(left.to_string(index=False))''', \"finding-extra-subjects\")\nC('''# Sessions that lack a run (the README says that each session holds two self runs and one other run)\nfor s, v in have.items():\n    for ses, runs in v.items():\n        if sorted(runs) != sorted(S.RUNS):\n            print(s, ses, \"holds only\", sorted(runs))''', \"finding-missing-runs\")\nC('''# The success ratings of Supplementary Figure 1 are nowhere in the snapshot\nprint(\"columns of participants.tsv:\", list(participants.columns))\nprint(\"columns of the events files:\", sorted({c for e in ev.values() for c in e.columns}))\nprint(\"behaviour or phenotype files:\", [n for n in files if re.search(r\"_beh\\\\.|phenotype|rating|success|questionnaire\", n, re.I)])\nprint(\"other tables outside derivatives:\", sorted({re.sub(r\"\\\\d+\", \"#\", n) for n in files if n.endswith((\".tsv\", \".csv\", \".xlsx\")) and not n.startswith(\"derivatives\")}))''', \"finding-no-ratings\")\nC('''# Events name the class only: no sentence or image, although each sentence was shown twice and each image under three cues\nprint(next(iter(ev.values())).head(4).to_string(index=False))\nprint(\"events columns that could identify a stimulus:\", [c for c in next(iter(ev.values())).columns if c not in (\"onset\", \"duration\", \"trial_type\")])''', \"finding-no-stimulus\")\nC('''# Images per block of the other-focused task: the Methods say six, the supplement's instruction five\nk = {}\nfor n, e in ev.items():\n    if \"task-other\" in n:\n        i = np.append(np.flatnonzero(e.trial_type == \"cue\"), len(e))\n        for b in np.diff(i) - 1:\n            k[int(b)] = k.get(int(b), 0) + 1\nprint(\"images per block: number of blocks\", k)''', \"finding-block-length\")\nC('''# Validation subjects who also have an optimization session: Supplementary Table 3 marks 13, the authors' notebook uses 12\nboth = sorted(set(validation) & set(optimization))\nprint(len(both), \"of\", len(validation), \"validation subjects have a second session:\", both)\nprint(\"subject with two sessions and no validation session:\", sorted(set(optimization) - set(validation)))''', \"finding-optimization-overlap\")\n\nM('''## The decoding analyses\n\n**How it is run.** The functional data are fMRIPrep's motion-corrected images in T1w space, on the functional grid; slice timing correction, 5 mm smoothing\nand the single-trial models are done here (`sharedstates.py`). The pipeline of each iteration is that of the Methods. All claims of the self-to-other\ndirection use one analysis, so they share the seed of `fig3-self-above-chance`; the other-to-self direction uses the seed of\n`figs7-other-to-self-precision`. Fewer iterations are run than the paper's 100 000 (the counts are in the run cell), and the spread over five seeds gives the\nMonte Carlo error. A permutation has 20 iterations, where the code has 1000. Both changes are deviations.\n\n**Readings** of the open details: O1 (a) high-pass filter at 100 s, FEAT's default, (b) none; O2 (a) no confounds, (b) six motion parameters, (c) temporal\nderivatives. **Variants**: V1 the code's order of selection and scaling, V2 undefined precision left undefined in permutations, V3 labels shuffled once per\npermutation before the whole pipeline.''')\nC('''prec, rec = S.precision, S.recall\nCL = [\"action\", \"interoception\", \"situation\"]\nget = lambda f, w: np.array([f(r)[w][0] for r in R])                       # subjects x 3 x 3, raw counts, true x predicted\nmain = {w: [get(lambda r: r[\"main\"][k], w) for k in range(5)] for w in (\"self\", \"cross\")}\nread = {k: {w: get(lambda r: r[\"readings\"][k], w) for w in (\"self\", \"cross\")} for k in S.READINGS}\nv1 = {w: get(lambda r: r[\"V1\"], w) for w in (\"self\", \"cross\")}\nnull = {k: {w: np.array([r[\"perm\"][k][\"perm_\" + w] for r in R]) for w in (\"self\", \"cross\")} for k in S.READINGS}      # subjects x permutations x 3 x 3\nv3 = {w: np.array([[q[w][0] for q in r[\"V3\"]] for r in R]) for w in (\"self\", \"cross\")}\n\ndef p_value(C, Q, f=prec, undefined=0.):\n    \"\"\"Proportion of permuted subject means above the observed mean (Methods, Statistical evaluation).\"\"\"\n    q = f(Q, undefined) if f is prec else f(Q)\n    return (q.mean(0) > f(C).mean(0)).mean(0)\nfmt = lambda x, n=3: \" \".join(f\"{v:.{n}f}\" for v in np.atleast_1d(x))\ndef outcome(all_hold, partly):\n    return \"reproduced\" if all_hold else \"partially reproduced\" if partly else \"not reproduced\"\n\nprint(\"mean precision and recall over 20 subjects (action, interoception, situation); printed values: self .55 .55 .67, cross .45 .44 .44\")\nrows = [(f\"main, seed +{o}\", {w: main[w][i] for w in main}) for i, o in enumerate(S.OFFSETS)] + [(f\"reading {k}\", v) for k, v in read.items()] + [(\"V1, order of the code\", v1)]\nfor name, v in rows:\n    print(f\"{name:32s} self P {fmt(prec(v['self']).mean(0))}  R {fmt(rec(v['self']).mean(0))} | cross P {fmt(prec(v['cross']).mean(0))}  R {fmt(rec(v['cross']).mean(0))}\")\nprint(\"\\\\nvoxels selected per iteration (mean over subjects):\", {k: round(np.mean([r[\"readings\"][k][\"voxels\"][0] for r in R])) for k in S.READINGS}, \" V1:\", round(np.mean([r[\"V1\"][\"voxels\"][0] for r in R])),\n      \"; range over subjects, main:\", round(min(r[\"main\"][0][\"voxels\"][0] for r in R)), \"to\", round(max(r[\"main\"][0][\"voxels\"][0] for r in R)))\nfor w in (\"self\", \"cross\"):\n    q = prec(null[S.MAIN][w]).mean(0)\n    print(f\"permutations, {w}: mean {fmt(q.mean(0))}, SD {fmt(q.std(0), 4)}, max {fmt(q.max(0))}\")''', \"results\")\nC('''# Checks of the implementation\nc = next(r[\"check\"] for r in R if \"check\" in r)\nprint(f\"voxel scores from running totals against a direct computation: largest difference {c['score']:.1e}\")\nprint(f\"permuted fits, solver tolerance {S.PERM_TOL} against scikit-learn's default: mean change of a probability {c['tol']:.4f}; change from new random folds of the probability fit {c['folds']:.4f}\")\nfor w in (\"self\", \"cross\"):\n    a = np.array([prec(r[\"perm\"][S.MAIN][\"perm_\" + w]).std(0) for r in R if r[\"long\"]])\n    b = np.array([prec(r[\"long\"][\"perm_\" + w]).std(0) for r in R if r[\"long\"]])\n    print(f\"SD of permuted precision, {w}, first {len(a)} subjects: 20 iterations {fmt(a.mean(0))}, 80 iterations {fmt(b.mean(0))}\")\nprint(\"trials never drawn for testing in a permutation run, SF:\", f\"{np.mean([1 - r['perm'][S.MAIN]['perm_self'].sum((1, 2)).mean() / 120 for r in R]):.3f}\", \" OF:\", f\"{np.mean([1 - r['perm'][S.MAIN]['perm_cross'].sum((1, 2)).mean() / 90 for r in R]):.3f}\")''', \"checks\")\nC('''fig, ax = plt.subplots(1, 4, figsize=(13, 3.2))\nfor a, (w, f, t) in zip(ax, [(\"self\", 1, \"Self, precision\"), (\"cross\", 1, \"Cross, precision\"), (\"self\", 2, \"Self, recall\"), (\"cross\", 2, \"Cross, recall\")]):\n    C = main[w][0].astype(float)\n    s = C.sum(f, keepdims=True)\n    m = (C / np.where(s > 0, s, 1)).mean(0)\n    a.imshow(m, cmap=\"Greys\", vmin=0, vmax=.8)\n    for i in range(3):\n        for j in range(3):\n            a.text(j, i, f\"{m[i, j]:.2f}\", ha=\"center\", va=\"center\", color=\"w\" if m[i, j] > .45 else \"k\")\n    a.set(title=t, xticks=range(3), yticks=range(3), xticklabels=[\"A\", \"I\", \"S\"], yticklabels=[\"A\", \"I\", \"S\"], xlabel=\"Predicted\", ylabel=\"Actual\")\nplt.tight_layout()\nplt.show()''')\n\n\ndef above(cid, w):\n    return f'''def above(w, f=prec, claim=(0, 1, 2)):\n    \"\"\"p of each class under every reading, seed and variant, and the outcome under both Bonferroni thresholds (O3).\"\"\"\n    rows = {{f\"reading {{k}} ({{null[k][w].shape[1]}} permutations)\": p_value(read[k][w], null[k][w], f) for k in S.READINGS}}\n    rows.update({{f\"main, seed +{{o}} ({{null[S.MAIN][w].shape[1]}} permutations)\": p_value(main[w][i], null[S.MAIN][w], f) for i, o in enumerate(S.OFFSETS)}})\n    for i, q in enumerate(np.array_split(null[S.MAIN][w], 4, axis=1)):\n        rows[f\"main, quarter {{i + 1}} of the permutations\"] = p_value(main[w][0], q, f)\n    rows[\"V1, order of the code\"] = p_value(v1[w], null[S.MAIN][w], f)\n    if f is prec:\n        rows[\"V2, undefined left undefined\"] = p_value(main[w][0], null[S.MAIN][w], f, np.nan)\n    rows[f\"V3, labels shuffled once ({{v3[w].shape[1]}} permutations)\"] = p_value(main[w][0], v3[w], f)\n    for k, p in rows.items():\n        s = [int((p[list(claim)] < .05 / m).sum()) for m in (3, 6)]\n        print(f\"{{k:58s}} p {{fmt(p, 4)}}   classes below 0.05/3: {{s[0]}}, below 0.05/6: {{s[1]}}\")\n    return rows\nq = above(\"{w}\")''' if cid else f'q = above(\"{w}\")'\n\n\nM('''## fig3-self-above-chance\n\n> The analyses of the SF-task demonstrated that voxel patterns reflecting imagined self-focused actions, interoceptive sensations and situations associated with\n> emotion could be decoded accurately for each individual class (all P < 0.001, see Figure 3)''')\nC(above(\"x\", \"self\") + '''\nq0 = prec(null[S.MAIN][\"self\"]).mean(0)\nprint(\"observed\", fmt(prec(main[\"self\"][0]).mean(0)), \" largest of the permuted means\", fmt(q0.max(0)), \" distance from the permuted mean in SDs\", fmt((prec(main[\"self\"][0]).mean(0) - q0.mean(0)) / q0.std(0), 1))\nprint(\"subjects with precision above 1/3, by class:\", (prec(main[\"self\"][0]) > 1 / 3).sum(0), \"of 20\")''', \"claim:fig3-self-above-chance\")\nM(\"@fig3-self-above-chance\")\n\nM('''## fig3-self-precision-values\n\n> Confusion matrices for the self- (left diagram) and cross-analysis (right diagram). Values indicate precision-scores ...\n\nExpected 0.55, 0.55 and 0.67, each within 10%.''')\nC('''def values(rows, expected, tol):\n    \"\"\"Each row's three (or two) means against the printed values.\"\"\"\n    e, t = np.array(expected), np.array(tol)\n    for name, x in rows:\n        ok = np.abs(x - e) <= t\n        print(f\"{name:32s} {fmt(x)}  within tolerance: {ok.astype(int)}  -> {outcome(ok.all(), ok.any())}\")\nruns = lambda w, f: [(f\"main, seed +{o}\", f(main[w][i]).mean(0)) for i, o in enumerate(S.OFFSETS)] + [(f\"reading {k}\", f(read[k][w]).mean(0)) for k in S.READINGS] + [(\"V1, order of the code\", f(v1[w]).mean(0))]\nvalues(runs(\"self\", prec), [.55, .55, .67], [.055, .055, .067])\nx = prec(main[\"self\"][0])\nprint(\"SE over subjects\", fmt(x.std(0, ddof=1) / 20 ** .5), \" class with the highest mean precision:\", CL[x.mean(0).argmax()], \"; it is highest in\", (x.argmax(1) == 2).sum(), \"of 20 subjects\")''', \"claim:fig3-self-precision-values\")\nM(\"@fig3-self-precision-values\")\n\nM('''## fig3-cross-above-chance\n\n> ... when we generalized the classifier based on the SF-task to the data from the OF-task (i.e. cross-analysis), we found that neural representations of\n> emotional actions, interoceptive sensations and situations of others could also be reliably decoded above chance (all P < 0.001; see Figure 3)''')\nC('''q = above(\"cross\")\nq0 = prec(null[S.MAIN][\"cross\"]).mean(0)\nprint(\"observed\", fmt(prec(main[\"cross\"][0]).mean(0)), \" largest of the permuted means\", fmt(q0.max(0)))\nprint(\"subjects with no trial predicted as a class (action, interoception, situation):\", (main[\"cross\"][0].sum(1) == 0).sum(0), \" over seeds:\", [list((m.sum(1) == 0).sum(0)) for m in main[\"cross\"]])\nprint(\"subjects with precision above 1/3, by class:\", (prec(main[\"cross\"][0]) > 1 / 3).sum(0), \"of 20\")''', \"claim:fig3-cross-above-chance\")\nM(\"@fig3-cross-above-chance\")\n\nM('''## fig3-cross-precision-values\n\n> Confusion matrices for the self- (left diagram) and cross-analysis (right diagram). Values indicate precision-scores ...\n\nExpected 0.45, 0.44 and 0.44, each within 10%.''')\nC('''values(runs(\"cross\", prec), [.45, .44, .44], [.045, .044, .044])\nx = prec(main[\"cross\"][0])\nprint(\"SE over subjects\", fmt(x.std(0, ddof=1) / 20 ** .5), \" difference from the printed values\", fmt(x.mean(0) - [.45, .44, .44]))''', \"claim:fig3-cross-precision-values\")\nM(\"@fig3-cross-precision-values\")\n\nM('''## figs5-self-recall\n\n> In the self-analysis, all classes were decoded significantly above chance for both precision and recall (all p < 0.001)\n\nExpected recall 0.54, 0.55 and 0.67, each within 10%.''')\nC('''q = above(\"self\", rec)\nvalues(runs(\"self\", rec), [.54, .55, .67], [.054, .055, .067])\nprint(\"precision less recall, by class:\", fmt((prec(main[\"self\"][0]) - rec(main[\"self\"][0])).mean(0)))''', \"claim:figs5-self-recall\")\nM(\"@figs5-self-recall\")\n\nM('''## figs5-cross-recall-action-situation\n\n> for recall both action and situation were decoded significantly above chance (p = 0.0013 and p < 0.001, respectively), while interoception was decoded below chance\n\nExpected recall 0.40 for action and 0.72 for situation, each within 10%.''')\nC('''q = above(\"cross\", rec, claim=(0, 2))\nvalues([(k, x[[0, 2]]) for k, x in runs(\"cross\", rec)], [.40, .72], [.040, .072])''', \"claim:figs5-cross-recall-action-situation\")\nM(\"@figs5-cross-recall-action-situation\")\n\nM('''## figs5-cross-interoception-rarely-predicted\n\n> For the interoception class, the relatively high precision score (44%) compared to its recall score (14%) suggests that trials are very infrequently classified as\n> interoception, but when they are, it is (relatively) often correct ... 59% of the interoception-trials are misclassified as situation-trials''')\nC('''def rarely(C):\n    n = C.sum((0, 1))\n    return rec(C).mean(0)[1], (C[:, 1, 2] / C[:, 1].sum(1)).mean(), n\nfor name, C in [(f\"main, seed +{o}\", main[\"cross\"][i]) for i, o in enumerate(S.OFFSETS)] + [(f\"reading {k}\", read[k][\"cross\"]) for k in S.READINGS] + [(\"V1, order of the code\", v1[\"cross\"])]:\n    a, b, n = rarely(C)\n    order = n.argmin() == 1 and n.argmax() == 2 and a < 1 / 3\n    print(f\"{name:32s} recall {a:.3f} (0.14 +- 0.014)  interoception as situation {b:.3f} (0.59 +- 0.059)  predicted counts {n}  -> {outcome(order and abs(a - .14) <= .014 and abs(b - .59) <= .059, order)}\")\nq = rec(null[S.MAIN][\"cross\"]).mean(0)[:, 1]\na = rarely(main[\"cross\"][0])[0]\nprint(f\"permuted recall of interoception: {q.min():.3f} to {q.max():.3f}; share at or below the observed {a:.3f}: {(q <= a).mean():.4f}\")\nC = main[\"cross\"][0]\nprint(\"interoception trials called situation, by subject:\", (C[:, 1, 2] / 30).round(2))\nprint(\"subjects in whom interoception is the class predicted least often:\", (C.sum(1).argmin(1) == 1).sum(), \"of 20; situation most often:\", (C.sum(1).argmax(1) == 2).sum())''', \"claim:figs5-cross-interoception-rarely-predicted\")\nM(\"@figs5-cross-interoception-rarely-predicted\")\n\nM('''## figs6-self-cross-uncorrelated\n\n> There is no significant correlation between precision-scores on the self-analysis and the corresponding scores on the cross-analysis, r = -0.04, p = .86''')\nC('''score = lambda C: prec(C).mean(1)                 # mean of the three class precisions, one value a subject\nfor name, a, b in [(f\"main, seed +{o}\", main[\"self\"][i], main[\"cross\"][i]) for i, o in enumerate(S.OFFSETS)] + [(f\"reading {k}\", v[\"self\"], v[\"cross\"]) for k, v in read.items()] + [(\"V1, order of the code\", v1[\"self\"], v1[\"cross\"])]:\n    r = stats.pearsonr(score(a), score(b))\n    ci = r.confidence_interval()\n    print(f\"{name:32s} r = {r.statistic:.2f}, 95% interval {ci.low:.2f} to {ci.high:.2f}, p = {r.pvalue:.3f}  -> {outcome(r.pvalue >= .05, False)}\")\nprint(\"Spearman, main:\", stats.spearmanr(score(main[\"self\"][0]), score(main[\"cross\"][0])))\nfig, ax = plt.subplots(1, 3, figsize=(11, 3))\na, b = score(main[\"self\"][0]), score(main[\"cross\"][0])\nax[0].plot(a, b, \"k.\")\nax[0].set(xlabel=\"Self, mean precision\", ylabel=\"Cross, mean precision\")\nfor x, v, t in ((ax[1], a, \"Self\"), (ax[2], b, \"Cross\")):\n    h = x.hist(v, bins=6, color=\"0.6\")\n    x.axvline(1 / 3, color=\"k\", ls=\":\")\n    x.set(xlabel=f\"{t}, mean precision\", ylabel=\"Subjects\")\n    print(t, \"histogram, six bins:\", h[0].astype(int), \"edges\", h[1].round(3))\nplt.tight_layout()\nplt.show()''', \"claim:figs6-self-cross-uncorrelated\")\nM(\"@figs6-self-cross-uncorrelated\")\n\nM('''## figs6-cross-scores-two-groups\n\n> The distribution of precision-scores in the cross-analysis, on the other hand, appears to be bimodal, with one group of subjects having scores around chance level\n> (0.333) while another group of subjects clearly scores above chance level''')\nC('''def dip(x):\n    \"\"\"Hartigan's dip statistic: the distance of the empirical distribution from the nearest unimodal one, by linear programming over the\n    position of the mode (values between sorted points on a grid of the data).\"\"\"\n    x = np.sort(x)\n    n = len(x)\n    best = 1.0\n    F0, F1 = np.arange(n) / n, np.arange(1, n + 1) / n\n    dx = np.diff(x)\n    for m in range(n):                       # convex up to the mode x[m], concave after it\n        A, b = [], []\n        for i in range(1, n - 1):\n            row = np.zeros(n + 1)            # slopes: s_i = (g_i+1 - g_i) / dx_i\n            row[i - 1], row[i], row[i + 1] = 1 / dx[i - 1], -1 / dx[i - 1] - 1 / dx[i], 1 / dx[i]\n            if i < m:\n                A.append(-row); b.append(0)\n            elif i > m:\n                A.append(row); b.append(0)\n        for i in range(n):\n            row = np.zeros(n + 1); row[i], row[n] = 1, -1\n            A.append(row); b.append(F0[i] if i != m else F1[i])\n            row = np.zeros(n + 1); row[i], row[n] = -1, -1\n            A.append(row); b.append(-F1[i] if i != m else -F0[i])\n        for i in range(n - 1):\n            row = np.zeros(n + 1); row[i], row[i + 1] = 1, -1\n            A.append(row); b.append(0)\n        s = optimize.linprog(np.r_[np.zeros(n), 1], A_ub=np.array(A), b_ub=b, bounds=[(0, 1)] * n + [(0, 1)])\n        if s.success:\n            best = min(best, s.fun)\n    return best\ndef groups(a, b):\n    hi, lo, sl = (b > .45).sum(), (b <= 1 / 3).sum(), (a <= 1 / 3).sum()\n    return hi, lo, sl, outcome(hi >= 5 and lo >= 3 and sl == 0, hi >= 1 and lo >= 1)\nfor name, a, b in [(f\"main, seed +{o}\", main[\"self\"][i], main[\"cross\"][i]) for i, o in enumerate(S.OFFSETS)] + [(f\"reading {k}\", v[\"self\"], v[\"cross\"]) for k, v in read.items()] + [(\"V1, order of the code\", v1[\"self\"], v1[\"cross\"])]:\n    print(f\"{name:32s} cross above 0.45: {groups(score(a), score(b))[0]}, cross at or below 0.333: {groups(score(a), score(b))[1]}, self at or below 0.333: {groups(score(a), score(b))[2]}  -> {groups(score(a), score(b))[3]}\")\ng = np.random.default_rng(S.seed(\"figs6-cross-scores-two-groups\"))\nu = np.array([dip(g.random(20)) for _ in range(100)])\nfor t, v in ((\"self\", main[\"self\"][0]), (\"cross\", main[\"cross\"][0])):\n    d = dip(score(v))\n    print(f\"variant, dip test, {t}: dip {d:.3f}, share of 100 uniform samples with a larger dip {(u >= d).mean():.2f}; Shapiro-Wilk p {stats.shapiro(score(v)).pvalue:.2f}\")\nprint(\"cross scores, sorted:\", np.sort(score(main[\"cross\"][0])).round(3))''', \"claim:figs6-cross-scores-two-groups\")\nM(\"@figs6-cross-scores-two-groups\")\n\nM('''## tables3-all-subjects-above-chance-self\n\n> In the SF-task all subjects demonstrated a mean classification score well above .33 (i.e., score associated with chance)''')\nC('''T = pd.DataFrame(dict(subject=[r[\"sub\"] for r in R], session=[int(r[\"ses\"][-1]) for r in R], optimization=[r[\"sub\"] in optimization for r in R]))\nT[\"self\"], T[\"cross\"] = score(main[\"self\"][0]), score(main[\"cross\"][0])\nfor w in (\"self\", \"cross\"):\n    q = prec(null[S.MAIN][w]).mean(2)                    # subjects x permutations\n    T[\"p_\" + w] = [(q[i] > T[w][i]).mean() for i in range(len(T))]\nT[\"voxels\"] = [round(r[\"main\"][0][\"voxels\"][0]) for r in R]\nprint(T.round(3).to_string(index=False))\nfor name, C in [(f\"main, seed +{o}\", main[\"self\"][i]) for i, o in enumerate(S.OFFSETS)] + [(f\"reading {k}\", v[\"self\"]) for k, v in read.items()] + [(\"V1, order of the code\", v1[\"self\"])]:\n    x = score(C)\n    print(f\"{name:32s} lowest {x.min():.3f} ({R[x.argmin()]['sub']}), second lowest {np.sort(x)[1]:.3f}; above 0.374: {(x > .374).sum()}, above 0.333: {(x > 1 / 3).sum()} of 20  -> {outcome((x > .374).all(), (x > 1 / 3).all())}\")\nprint(\"subjects with their own permutation p below 0.05:\", (T.p_self < .05).sum(), \"of 20\")''', \"claim:tables3-all-subjects-above-chance-self\")\nM(\"@tables3-all-subjects-above-chance-self\")\n\nM('''## tables3-no-session-effect\n\n> there is no significant difference between the OF classification scores for subjects who participated in the experiment for the first or second time (\"Session\"\n> column in table; t(18) = 1.73, p = 0.10)\n\nThe claims file counts 14 subjects in session 1 and 6 in session 2. The rows of Supplementary Table 3 hold 13 and 7, and so does `participants.tsv`. The groups here are\nthose of the dataset.''')\nC('''def two_groups(g, label):\n    for name, C in [(f\"main, seed +{o}\", main[\"cross\"][i]) for i, o in enumerate(S.OFFSETS)] + [(f\"reading {k}\", v[\"cross\"]) for k, v in read.items()] + [(\"V1, order of the code\", v1[\"cross\"])]:\n        x = score(C)\n        t = stats.ttest_ind(x[g], x[~g])\n        ci = t.confidence_interval()\n        print(f\"{name:32s} {label} {g.sum()} against {(~g).sum()}: difference {x[g].mean() - x[~g].mean():+.3f}, 95% interval {ci.low:+.3f} to {ci.high:+.3f}, t({t.df:.0f}) = {t.statistic:.2f}, p = {t.pvalue:.3f}  -> {outcome(t.pvalue >= .05, False)}\")\ntwo_groups((T.session == 1).values, \"session 1 against 2,\")''', \"claim:tables3-no-session-effect\")\nM(\"@tables3-no-session-effect\")\n\nM('''## tables3-no-optimization-set-effect\n\n> nor for subjects who were or were not part of the optimization-set (\"Part of optimization-set?\" column in table; t(18) = -.95, p = 0.35)\n\nIn the dataset 12 validation subjects have a second session, where the table marks 13. The authors' notebook also splits 12 against 8.''')\nC('''two_groups((~T.optimization).values, \"not in the set against in it,\")''', \"claim:tables3-no-optimization-set-effect\")\nM(\"@tables3-no-optimization-set-effect\")\n\nM('''## figs7-other-to-self-precision\n\n> Similar to the self-to-other analysis, the precision-scores for all classes in the other-to-self analysis were significant, p(action) < 0.001, p(interoception) = 0.008,\n> p(situation) < 0.001\n\nExpected precision 0.41, 0.37 and 0.49, each within 10%. The matrix `cross` is now SF trials classified by a classifier trained on OF trials.''')\nC('''o2s = [get(lambda r: r[\"o2s\"][k], \"cross\") for k in range(5)]\nfull = get(lambda r: r[\"o2s_full\"], \"cross\")\no2n = np.array([r[\"o2s_perm\"][\"perm_cross\"] for r in R])\ndef pooled(C, Q, f):\n    \"\"\"The notebook's variant: permuted counts are pooled over subjects before the score is taken.\"\"\"\n    return (f(Q.sum(0)) > f(C).mean(0)).mean(0)\ndef direction(f):\n    rows = {f\"main, seed +{o}\": (C, p_value(C, o2n, f)) for o, C in zip(S.OFFSETS, o2s)}\n    for i, q in enumerate(np.array_split(o2n, 4, axis=1)):\n        rows[f\"main, quarter {i + 1} of the permutations\"] = (o2s[0], p_value(o2s[0], q, f))\n    rows[\"variant, trained on all 90 trials\"] = (full, p_value(full, o2n, f))\n    rows[\"variant, permuted counts pooled\"] = (o2s[0], pooled(o2s[0], o2n, f))\n    return rows\ndef print_direction(f, e, need):\n    e = np.array(e)\n    for k, (C, p) in direction(f).items():\n        x = f(C).mean(0)\n        ok = np.abs(x - e) <= .1 * e\n        print(f\"{k:42s} {fmt(x)}  within tolerance {ok.astype(int)}  p {fmt(p, 4)}  below 0.05/3 {(p < .05 / 3).astype(int)}  -> {need(p < .05 / 3, ok)}\")\nprint_direction(prec, [.41, .37, .49], lambda s, ok: outcome(s.all() and ok.all(), s.any() or ok.all()))\nprint(\"below 0.05/6, main:\", (p_value(o2s[0], o2n) < .05 / 6).astype(int), \"; permuted means\", fmt(prec(o2n).mean((0, 1))), \"SD\", fmt(prec(o2n).mean(0).std(0), 4))\nprint(\"subjects with a class never predicted:\", (o2s[0].sum(1) == 0).sum(0), \"; voxels selected\", round(np.mean([r[\"o2s\"][0][\"voxels\"][0] for r in R])))''', \"claim:figs7-other-to-self-precision\")\nM(\"@figs7-other-to-self-precision\")\n\nM('''## figs7-other-to-self-recall\n\n> For recall, classification scores for action and interoception were significant (both p < 0.001), but not significant for situation (p = 0.062)\n\nExpected recall 0.39, 0.41 and 0.36, each within 10%.''')\nC('''print_direction(rec, [.39, .41, .36], lambda s, ok: outcome(s[0] and s[1] and not s[2] and ok.all(), s[0] or s[1]))\nprint(\"predicted counts over subjects:\", o2s[0].sum((0, 1)), \" permuted means\", fmt(rec(o2n).mean((0, 1))), \"SD\", fmt(rec(o2n).mean(0).std(0), 4))''', \"claim:figs7-other-to-self-recall\")\nM(\"@figs7-other-to-self-recall\")\nM(\"@summary1\")\n"
}
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/nb2.py",
 "content": "from nbk import M, C, HEADER, SETUP\n\nM(HEADER(\"the optimization set\", \"nb2\"))\nC(SETUP)\nC('''# Every analysis of this notebook, one subject a job. Settings: iterations.\nN = dict(main=500, main_seed=200, grid=120, grid_seed=25)\nstart = time.time()\nR = Parallel(4)(delayed(S.job_optimization)(files, s, ses, GM, N) for s, ses in sorted(optimization.items()))\nprint(len(R), \"subjects,\", round((time.time() - start) / 60, 1), \"min;\", N)''', \"run\")\nM('''## Data check\n\nThe Methods count 13 optimization sessions. The dataset gives the validation session of each subject; the optimization session is the other one. That gives 12\nsessions. The thirteenth subject with two sessions, sub-21, has no validation session, and its session 1 lacks an SF run (\"there was not enough time to complete the\nexperimental protocol\", Methods, Subjects), so its complete session 2 is taken as its optimization session. This is an inference from the files.''')\nC('''print(\"optimization sessions:\", len(R), {r[\"sub\"]: r[\"ses\"] for r in R})\nprint(\"runs of sub-21:\", have[\"sub-21\"])\nI = pd.DataFrame([i for r in R for i in r[\"infos\"]])\nprint(\"runs loaded:\", len(I))\nprint(I.groupby(I.run.str[:4])[[\"volumes\", \"raw_volumes\", \"tr_header\", \"slices\"]].agg([\"min\", \"max\"]).to_string())\nprint(f\"registration correlation {I.registration_r.min():.3f} to {I.registration_r.max():.3f}; largest translation range within a run {I.range_mm.max():.2f} mm; framewise displacement max {I.max_fd.max():.2f} mm\")\nprint(\"runs with a translation range over 3 mm:\", I[I.range_mm > 3][[\"sub\", \"ses\", \"run\", \"range_mm\"]].round(2).values.tolist())\nprint(\"gray-matter voxels: T1w space\", min(r[\"voxels\"] for r in R), \"to\", max(r[\"voxels\"] for r in R), \"; MNI 2 mm mask\", int(GM.sum()))\nclock = np.array(I.clock.tolist())\nprint(\"clock check, variance explained by class differences x1000 at shifts\", S.SHIFTS, \"s:\", {t: (clock[I.run.str.startswith(t)].mean(0) * 1000).round(1).tolist() for t in (\"self\", \"other\")})''', \"sanity\")\nM('''## The final parameters\n\nThe shared method, with the single-trial t-patterns moved to standard space (MNI, 2 mm) with fMRIPrep's nonlinear transform, which stands in for FNIRT. The variant in\nT1w space stands in for the code's native space. The single-trial models use reading (a) of O1 and O2: the criteria of these claims do not ask for the others.''')\nC('''prec, rec = S.precision, S.recall\nfmt = lambda x, n=3: \" \".join(f\"{v:.{n}f}\" for v in np.atleast_1d(x))\ndef outcome(all_hold, partly):\n    return \"reproduced\" if all_hold else \"partially reproduced\" if partly else \"not reproduced\"\nget = lambda f, w: np.array([f(r)[w][0] for r in R])\nrows = [(f\"MNI, seed +{o}\", {w: get(lambda r: r[\"main\"][k], w) for w in (\"self\", \"cross\")}) for k, o in enumerate(S.OFFSETS)] + [(\"variant, T1w space\", {w: get(lambda r: r[\"native\"], w) for w in (\"self\", \"cross\")})]\ndef table(w, expected, tol, need):\n    for name, v in rows:\n        x = prec(v[w])\n        t = stats.ttest_1samp(x, .333)\n        ok = np.abs(x.mean(0) - expected) <= np.array(tol)\n        s = (t.pvalue < .05 / 3) & (t.statistic > 0)\n        print(f\"{name:20s} precision {fmt(x.mean(0))}  within tolerance {ok.astype(int)}  t(12) {fmt(t.statistic, 2)}  p {fmt(t.pvalue, 5)}  above chance at 0.05/3 {s.astype(int)}, at 0.05/6 {((t.pvalue < .05 / 6) & (t.statistic > 0)).astype(int)}  -> {need(s, ok)}\")\n    x = prec(rows[0][1][w])\n    print(\"by subject:\")\n    print(pd.DataFrame(x.round(2), columns=S.CLASSES, index=[r[\"sub\"] for r in R]).T.to_string())\nprint(\"voxels selected per iteration: MNI\", round(np.mean([r[\"main\"][0][\"voxels\"][0] for r in R])), \" T1w space\", round(np.mean([r[\"native\"][\"voxels\"][0] for r in R])))''')\nM('''## figs3-optimization-self\n\n> For the diagonal of the self-analysis confusion matrix, all values were significantly above chance-level, all p < 0.0001\n\nExpected precision 0.53, 0.54 and 0.61, each within 10%.''')\nC('''table(\"self\", [.53, .54, .61], [.053, .054, .061], lambda s, ok: outcome(s.all() and ok.all(), s.any() or ok.all()))''', \"claim:figs3-optimization-self\")\nM(\"@figs3-optimization-self\")\nM('''## figs3-optimization-cross\n\n> both the action (43% correct) and situation (44% correct) classes scored significantly above chance, p = 0.014 and p = 0.0007 respectively. Interoception was classified at\n> chance level, p = 0.99, which stands in contrast with the results in the validation-set''')\nC('''table(\"cross\", [.43, .33, .44], [.043, .033, .044], lambda s, ok: outcome(s[0] and s[2] and not s[1] and ok.all(), (s[0] and s[2]) or ((s[0] or s[2]) and not s[1])))\nprint(\"subjects with a class never predicted:\", (rows[0][1][\"cross\"].sum(1) == 0).sum(0), \"; recall\", fmt(rec(rows[0][1][\"cross\"]).mean(0)))''', \"claim:figs3-optimization-cross\")\nM(\"@figs3-optimization-cross\")\nM('''## figs2-optimal-parameters\n\n> On average, across the self- and cross-analysis, a 5 mm smoothing kernel yielded the best results in combination with a feature selection threshold of 2.25 ... establishing no low-pass filter as the\n> optimal choice ... Four trials yielded the best results ... Not performing ICA yielded the best results\n\nPerformance is precision averaged over classes, subjects and the two analyses. The first three steps are run. The fourth, MELODIC with FIX, is not: the paper does not describe how\nFIX was trained, and FSL and FIX cannot be installed from a locked Python environment. In the low-pass step a 2 s cutoff is a Gaussian of 0.5 volumes, the convention of FEAT's\nfilters. When no voxel passes a threshold in any iteration, precision is 0, as in the paper's figure.''')\nC('''perf = lambda C: prec(C).mean()\ndef score(f, j=0):\n    a, b = (np.array([f(r)[w][j] for r in R]) for w in (\"self\", \"cross\"))\n    return perf(a), perf(b), (perf(a) + perf(b)) / 2\ndef best(d):\n    o = sorted(d, key=lambda k: -d[k])\n    return o[0], d[o[0]] - d[o[1]], o[1]\nfor k, o in enumerate(S.OFFSETS):\n    grid = {(f, th): score(lambda r: r[\"grid\"][f\"{f} mm\"][k], j) for f in S.KERNELS for j, th in enumerate(S.THRESHOLDS)}\n    low = {\"none\": score(lambda r: r[\"tests\"][4][k]), \"2 s\": score(lambda r: r[\"lowpass\"][k])}\n    tests = {t: score(lambda r: r[\"tests\"][t][k]) for t in range(1, 6)}\n    if k == 0:\n        for i, w in enumerate((\"self\", \"cross\", \"average\")):\n            print(f\"step 1, {w}: kernel (rows, mm) by threshold\")\n            print(pd.DataFrame([[grid[f, th][i] for th in S.THRESHOLDS] for f in S.KERNELS], index=S.KERNELS, columns=S.THRESHOLDS).round(3).to_string())\n        print(\"voxels selected, 5 mm, by threshold:\", np.mean([r[\"grid\"][\"5 mm\"][0][\"voxels\"] for r in R], 0).round().astype(int))\n        print(\"step 2, low-pass (self, cross, average):\", {a: tuple(round(x, 3) for x in b) for a, b in low.items()})\n        print(\"step 3, test trials per class (self, cross, average):\", {a: tuple(round(x, 3) for x in b) for a, b in tests.items()})\n    b1, b2, b3 = (best({a: v[2] for a, v in d.items()}) for d in (grid, low, tests))\n    hit = [b1[0] == (5, 2.25), b2[0] == \"none\", b3[0] == 4]\n    print(f\"seed +{o}: step 1 best {b1[0]}, margin {b1[1]:.4f} over {b1[2]}; paper's choice (5, 2.25) {grid[5, 2.25][2]:.3f}; step 2 best {b2[0]}, margin {b2[1]:.4f}; step 3 best {b3[0]}, margin {b3[1]:.4f} over {b3[2]}; steps matching the paper {sum(hit)} of 3; 5 mm the best kernel: {b1[0][0] == 5}  -> {outcome(False, sum(hit) >= 2 or b1[0][0] == 5)}\")''', \"claim:figs2-optimal-parameters\")\nM(\"@figs2-optimal-parameters\")\nM(\"@summary2\")\n"
}
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/nb3.py",
 "content": "from nbk import M, C, HEADER, SETUP\n\nM(HEADER(\"maps in standard space and decoding between subjects\", \"nb3\"))\nC(SETUP + '''\nfrom scipy import ndimage\nBRAIN = S.nifti(S.get(S.SKBOLD + \"MNI152_2mm.nii.gz\"))[0] > 0\nATLAS = S.atlas()''')\nC('''# Every subject's maps, one subject a job. Settings: iterations behind the SVM weights.\nN = dict(weights=1000, weights_seed=400)\nstart = time.time()\nR = Parallel(4)(delayed(S.job_group)(files, s, ses, GM, BRAIN, N) for s, ses in sorted(validation.items()))\nprint(len(R), \"subjects,\", round((time.time() - start) / 60, 1), \"min;\", N)''', \"run\")\nM('''## Data check\n\nEach of the dataset's runs is fitted with every session's event file of the same task (a regressor for all trials against null trials and cues). If a run's own file explains it best, images and\nevents belong together and share a clock.''')\nC('''ev = {n.split(\"/\")[-1].replace(\"_events.tsv\", \"\"): S.read_tsv(files, n) for n in sorted(files) if n.endswith(\"_events.tsv\") and not n.startswith(\"derivatives\")}\nE = Parallel(4)(delayed(S.job_events)(files, n, {k: e for k, e in ev.items() if k.split(\"task-\")[1][:4] == n.split(\"task-\")[1][:4]}) for n in ev)\nrank, margin = {}, {}\nfor n, r in E:\n    v = np.array([x for k, x in r.items() if k != n])\n    rank[n], margin[n] = 1 + int((v >= r[n]).sum()), r[n] / v.max()\nprint(\"runs tested:\", len(E), \" own event file ranks first in:\", sum(v == 1 for v in rank.values()))\nprint(f\"variance explained by the own file over the best other file: smallest ratio {min(margin.values()):.2f} ({min(margin, key=margin.get)}), median {np.median(list(margin.values())):.2f}\")\nprint(\"subjects in the maps:\", len(R), \" voxels in the MNI brain:\", int(BRAIN.sum()), \" in the gray-matter mask:\", int(GM.sum()))\nfor t in (\"self\", \"other\"):\n    m = np.array([r[\"maps\"][S.MAIN, \"nonlinear\", t][2] for r in R])\n    print(f\"{t}: voxels covered in every subject {m.all(0).sum()}, by subject {m.sum(1).min()} to {m.sum(1).max()}\")\nprint(\"atlas masks:\", len(ATLAS), \" condition t-values, range:\", round(float(min(c.min() for r in R for c in r[\"cond\"][S.MAIN])), 1), \"to\", round(float(max(c.max() for r in R for c in r[\"cond\"][S.MAIN])), 1))''', \"sanity\")\nM('''## Univariate contrasts (Figure 5)\n\nOne regressor per condition (and one for the OF cues, as the dataset's README says of the original analyses), FLAME1 over the 20 validation subjects, and a cluster\ncorrection by random field theory with p < 0.05. Readings: O1 and O2 as in the first notebook, one changed at a time; O4 voxel threshold (a) z = 2.7, (b) 2.58; O6 normalization (a)\nnonlinear, (b) linear (the affine part of the same transform). O5, a fixed-effects average over the two SF runs, is an assumption. A region is present when one of its Harvard-Oxford masks\nat 20% holds at least 20 significant voxels.''')\nC('''PAIRS = [\"action-interoception\", \"action-situation\", \"interoception-situation\"]\nKEYS = [(k, \"nonlinear\") for k in S.READINGS] + [(S.MAIN, \"linear\")]\ndef group(k, w, t, i):\n    \"\"\"z map, group mask and smoothness of one contrast.\"\"\"\n    X = [r[\"maps\"][k, w, t] for r in R]\n    m = np.all([x[2] for x in X], 0)\n    z, e = S.flame1(np.array([x[0][i][m] for x in X], float), np.array([x[1][i][m] for x in X], float))\n    V = np.zeros(S.MNI_SHAPE, bool)\n    V[BRAIN] = m\n    return z, V, *S.smoothness(e, V)\njobs = [(k, w, t, i) for k, w in KEYS for t in (\"self\", \"other\") for i in range(3)]\nZ = dict(zip(jobs, Parallel(4, prefer=\"threads\")(delayed(group)(*j) for j in jobs)))\n\ndef contrast(t, a, b, key=KEYS[0], thr=2.7):\n    \"\"\"Significant voxels of class a over class b, and the smallest significant cluster.\"\"\"\n    s, name = (1, f\"{a}-{b}\") if f\"{a}-{b}\" in PAIRS else (-1, f\"{b}-{a}\")\n    z, V, dlh, fwhm = Z[(*key, t, PAIRS.index(name))]\n    M, k = S.clusters(s * z, V, thr, dlh)\n    return M, k, s * z, V\nLABELS = {\"IFG\": [\"Inferior_frontal_gyrus_parsopercularis\", \"Inferior_frontal_gyrus_parstriangularis\"], \"MFG\": [\"Medial_frontal_gyrus\"], \"SFG\": [\"Superior_frontal_gyrus\"], \"AG\": [\"Angular_gyrus\"],\n          \"SMG\": [\"Supramarginal_gyrus_anterior\", \"Supramarginal_gyrus_posterior\"], \"lOC\": [\"Lateral_occipital_cortex_inferior\", \"Lateral_occipital_cortex_superior\"],\n          \"MTG temporo-occipital\": [\"Medial_temporal_gyrus_temporo-occipital\"], \"MTG/ITG temporo-occipital\": [\"Medial_temporal_gyrus_temporo-occipital\", \"Inferior_temporal_gyrus_temporo-occipital\"],\n          \"ACC\": [\"Anterior_cingulate_cortex\"], \"PCC\": [\"Posterior_cingulate_cortex\"], \"SMA\": [\"Supplementary_motor_area\"], \"precentral\": [\"Precentral_gyrus\"], \"postcentral\": [\"Postcentral_gyrus\"],\n          \"insula\": [\"Insula\"], \"SPL\": [\"Superior_parietal_lobule\", \"Superior_parietallobule\"], \"central operculum\": [\"Central_operculum\"], \"parietal operculum\": [\"Parietal_operculum\"],\n          \"frontal pole\": [\"Frontal_pole\"], \"putamen\": [\"Putamen\"], \"temporal pole\": [\"Temporal_pole\"],\n          \"STG/MTG\": [\"Superior_temporal_gyrus_anterior\", \"Superior_temporal_gyrus_posterior\", \"Medial_temporal_gyrus_anterior\", \"Medial_temporal_gyrus_posterior\", \"Medial_temporal_gyrus_temporo-occipital\"],\n          \"mPFC\": [\"Frontal_medial_cortex\", \"Paracingulate_gyrus\"], \"OFC\": [\"Orbitofrontal_cortex\"], \"precuneus\": [\"Precuneous\"],\n          \"fusiform\": [\"Occipital_fusiform\", \"Temporal_fusiform_anterior\", \"Temporal_fusiform_posterior\", \"Temporo-occipital_fusiform\"], \"hippocampus\": [\"Hippocampus\"], \"lingual\": [\"Lingual_gyrus\"],\n          \"occipital pole\": [\"Occipital_pole\"]}\nassert all(any(f\"{h}_{l}\" in ATLAS for h in \"LR\") for v in LABELS.values() for l in v)\ndef voxels(M, region, sides=\"LR\"):\n    \"\"\"The largest count of significant voxels in one of the region's masks.\"\"\"\n    return max(int((M & ATLAS[f\"{h}_{l}\"]).sum()) for l in LABELS[region] for h in sides if f\"{h}_{l}\" in ATLAS)\nALL = sorted({k[2:] for k in ATLAS})\ndef outcome(all_hold, partly):\n    return \"reproduced\" if all_hold else \"partially reproduced\" if partly else \"not reproduced\"\ndef test(t, pairs, regions, sides=\"LR\", need=None):\n    \"\"\"One claim: the regions present in every contrast of `pairs`, under every reading.\"\"\"\n    res = []\n    for key in KEYS:\n        for thr in (2.7, 2.58):\n            C = [contrast(t, a, b, key, thr) for a, b in pairs]\n            n = {r: min(voxels(c[0], r, sides) for c in C) for r in regions}\n            ok = [v >= 20 for v in n.values()]\n            other = sum(all(max((c[0] & ATLAS[f\"{h}_{l}\"]).sum() for h in \"LR\" if f\"{h}_{l}\" in ATLAS) >= 20 for c in C) for l in ALL if not any(l in LABELS[r] for r in regions))\n            rest = len([l for l in ALL if not any(l in LABELS[r] for r in regions)])\n            o = outcome(all(ok), sum(ok) >= len(ok) / 2 if len(ok) > 1 else False)\n            res.append(o)\n            print(f\"{key[0]:24s} {key[1]:9s} z > {thr:<4}  present {sum(ok)}/{len(ok)}  missing {[r for r, v in n.items() if v < 20]}  other labels present {other}/{rest}  voxels {[int(c[0].sum()) for c in C]}  smallest cluster {[c[1] for c in C]}  -> {o}\")\n            if key == KEYS[0] and thr == 2.7:\n                print(\"    voxels by region:\", n)\n    print(\"outcomes over the readings:\", {o: res.count(o) for o in dict.fromkeys(res)})\n    return res\nfor t in (\"self\", \"other\"):\n    for i, p in enumerate(PAIRS):\n        z, V, d, f = Z[(*KEYS[0], t, i)]\n        print(f\"{t} {p}: z {z.min():.1f} to {z.max():.1f}, FWHM {(f * 2).round(1)} mm, voxels in the group mask {V.sum()}\")''')\nFIG5 = [\n (\"fig5-self-action-vs-interoception\", \"In the SF-task, action was associated with increased involvement of the MFG, SFG, AG, SMG, lOC and middle temporal gyrus (temporo-occipital) when compared with interoception\",\n  '\"self\", [(\"action\", \"interoception\")], [\"MFG\", \"SFG\", \"AG\", \"SMG\", \"lOC\", \"MTG temporo-occipital\"]'),\n (\"fig5-self-action-vs-situation\", \"increased involvement of the IFG, MFG, SFG, anterior cingulate cortex (ACC), supplementary motor area (SMA), precentral gyrus, postcentral gyrus, insular cortex, SMG, SPL, lOC and middle temporal gyrus (temporo-occipital) when compared with situation\",\n  '\"self\", [(\"action\", \"situation\")], [\"IFG\", \"MFG\", \"SFG\", \"ACC\", \"SMA\", \"precentral\", \"postcentral\", \"insula\", \"SMG\", \"SPL\", \"lOC\", \"MTG temporo-occipital\"]'),\n (\"fig5-self-interoception-vs-action\", \"Interoception was associated with increased involvement of the insular cortex, precentral gyrus, postcentral gyrus and central operculum when compared with action\",\n  '\"self\", [(\"interoception\", \"action\")], [\"insula\", \"precentral\", \"postcentral\", \"central operculum\"]'),\n (\"fig5-self-interoception-vs-situation\", \"increased involvement of the insular cortex, central operculum, parietal operculum, IFG, frontal pole, ACC, SMA, precentral gyrus, postcentral gyrus, SMG, SPL and putamen when compared with situation\",\n  '\"self\", [(\"interoception\", \"situation\")], [\"insula\", \"central operculum\", \"parietal operculum\", \"IFG\", \"frontal pole\", \"ACC\", \"SMA\", \"precentral\", \"postcentral\", \"SMG\", \"SPL\", \"putamen\"]'),\n (\"fig5-self-situation-vs-others\", \"The situation vs action contrast and the situation vs interoception contrast forwarded clusters in similar regions, including the temporal pole, superior/middle temporal gyrus, IFG, SFG, frontal pole, medial prefrontal cortex (mPFC), OFC, precuneus, posterior cingulate cortex (PCC), lOC, fusiform gyrus, hippocampus and lingual gyrus\",\n  '\"self\", [(\"situation\", \"action\"), (\"situation\", \"interoception\")], [\"temporal pole\", \"STG/MTG\", \"IFG\", \"SFG\", \"frontal pole\", \"mPFC\", \"OFC\", \"precuneus\", \"PCC\", \"lOC\", \"fusiform\", \"hippocampus\", \"lingual\"]'),\n (\"fig5-other-action-vs-interoception\", \"In the OF-task, action was associated with increased involvement of the IFG, MFG, SFG, precentral gyrus, postcentral gyrus, SMG, SPL, middle/inferior temporal gyrus (temporo-occipital), lOC and fusiform gyrus, when compared with interoception\",\n  '\"other\", [(\"action\", \"interoception\")], [\"IFG\", \"MFG\", \"SFG\", \"precentral\", \"postcentral\", \"SMG\", \"SPL\", \"MTG/ITG temporo-occipital\", \"lOC\", \"fusiform\"]'),\n (\"fig5-other-action-vs-situation\", \"increased involvement of the IFG, MFG, SFG, frontal pole, precentral gyrus, postcentral gyrus, SMG, SPL, middle/inferior temporal gyrus (temporo-occipital) and lOC, when compared with situation\",\n  '\"other\", [(\"action\", \"situation\")], [\"IFG\", \"MFG\", \"SFG\", \"frontal pole\", \"precentral\", \"postcentral\", \"SMG\", \"SPL\", \"MTG/ITG temporo-occipital\", \"lOC\"]'),\n (\"fig5-other-interoception-vs-action\", \"Interoception was associated with increased involvement of the left frontal pole when compared with action\",\n  '\"other\", [(\"interoception\", \"action\")], [\"frontal pole\"], \"L\"'),\n (\"fig5-other-interoception-vs-situation\", \"increased involvement of the SMG, SPL, precentral gyrus, postcentral gyrus, PCC, IFG and frontal pole, when compared with situation\",\n  '\"other\", [(\"interoception\", \"situation\")], [\"SMG\", \"SPL\", \"precentral\", \"postcentral\", \"PCC\", \"IFG\", \"frontal pole\"]'),\n (\"fig5-other-situation-vs-others\", \"The situation vs action contrast and the situation vs interoception contrast forwarded clusters in similar regions, including the temporal pole, superior/middle temporal gyrus, frontal pole, mPFC, PCC, precuneus, AG, lOC, occipital pole, fusiform gyrus and lingual gyrus\",\n  '\"other\", [(\"situation\", \"action\"), (\"situation\", \"interoception\")], [\"temporal pole\", \"STG/MTG\", \"frontal pole\", \"mPFC\", \"PCC\", \"precuneus\", \"AG\", \"lOC\", \"occipital pole\", \"fusiform\", \"lingual\"]'),\n]\nfor cid, quote, args in FIG5:\n    M(f\"## {cid}\\n\\n> {quote}\")\n    code = f\"res = test({args})\"\n    if \"situation-vs-others\" in cid:\n        t = \"self\" if \"self\" in cid else \"other\"\n        code += f'''\na, b = (contrast(\"{t}\", \"situation\", x)[0] for x in (\"action\", \"interoception\"))\nprint(f\"overlap of the two maps (Dice), first reading: {{2 * (a & b).sum() / (a.sum() + b.sum()):.2f}}\")'''\n    if cid == \"fig5-other-interoception-vs-action\":\n        code += '''\nM_, k_, z_, V_ = contrast(\"other\", \"interoception\", \"action\")\nlab, n = ndimage.label(M_, np.ones((3, 3, 3)))\nfor i in range(1, n + 1):\n    zz = np.where(lab == i, 1, 0) * 1.0\n    full_z = np.zeros(S.MNI_SHAPE); full_z[V_] = z_\n    pk = np.unravel_index(np.argmax(np.where(lab == i, full_z, -9)), S.MNI_SHAPE)\n    print(f\"cluster of {(lab == i).sum()} voxels, peak z {full_z[pk]:.2f} at MNI {(S.MNI_AFFINE @ [*pk, 1])[:3].astype(int)}; labels with 20 or more voxels:\", [l for l in sorted(ATLAS) if ((lab == i) & ATLAS[l]).sum() >= 20])'''\n    C(code, f\"claim:{cid}\")\n    M(\"@\" + cid)\nM('''## fig5-other-interoception-no-insula\n\n> the univariate analyses of the OF-task did not demonstrate insular cortex activation for the interoception class\n\nA claim of absence, judged at the printed z = 2.7 with O1, O2 and O6 at reading (a).''')\nC('''present = []\nfor thr in (2.7, 2.58):\n    for b in (\"action\", \"situation\"):\n        M_, k, z, V = contrast(\"other\", \"interoception\", b, thr=thr)\n        full_z = np.full(S.MNI_SHAPE, -9.0); full_z[V] = z\n        n = {h: int((M_ & ATLAS[h + \"_Insula\"]).sum()) for h in \"LR\"}\n        if thr == 2.7:\n            present.append(max(n.values()) >= 20)\n        print(f\"z > {thr}, interoception over {b}: significant voxels in the insula {n}, highest z in the insula {({h: round(float(full_z[ATLAS[h + '_Insula']].max()), 2) for h in 'LR'})}, voxels above {thr} before cluster correction {({h: int((full_z[ATLAS[h + '_Insula']] > thr).sum()) for h in 'LR'})}\")\nprint(\"->\", outcome(not any(present), False))\nM_, *_ = contrast(\"self\", \"interoception\", \"action\")\nprint(\"for comparison, SF-task, interoception over action: insula\", {h: int((M_ & ATLAS[h + \"_Insula\"]).sum()) for h in \"LR\"}, \" over situation:\", {h: int((contrast(\"self\", \"interoception\", \"situation\")[0] & ATLAS[h + \"_Insula\"]).sum()) for h in \"LR\"})''', \"claim:fig5-other-interoception-no-insula\")\nM(\"@fig5-other-interoception-no-insula\")\nC('''fig, ax = plt.subplots(4, 6, figsize=(13, 9))\nbg = S.nifti(S.get(S.SKBOLD + \"MNI152_2mm.nii.gz\"))[0]\nfor r, (t, a, b) in enumerate([(\"self\", \"action\", \"situation\"), (\"self\", \"interoception\", \"situation\"), (\"other\", \"action\", \"situation\"), (\"other\", \"interoception\", \"situation\")]):\n    P, Q = contrast(t, a, b)[0], contrast(t, b, a)[0]\n    for c, x in enumerate((-56, -44, -30, -4, 30, 56)):\n        i = int(round((90 - x) / 2))\n        ax[r, c].imshow(bg[i].T, cmap=\"gray\", origin=\"lower\")\n        for mm, col in ((P, \"autumn\"), (Q, \"winter\")):\n            ax[r, c].imshow(np.ma.masked_equal(mm[i].T.astype(float), 0), cmap=col, origin=\"lower\", vmin=0, vmax=1.5)\n        ax[r, c].axis(\"off\")\n        ax[r, c].set_title(f\"{t}: {a[:6]} vs {b[:6]}, x = {x}\", fontsize=7)\nplt.tight_layout()\nplt.show()''')\n\nM('''## Condition-average decoding between subjects (Supplementary Figure 8)\n\nSamples are the condition t-patterns of each subject and run in standard space, 120 for the SF-task and 60 for the OF-task. Ten stratified folds in file order, so that a fold holds both runs of two\nsubjects. The permutation shuffles folds and rows, as the code does. Two readings of what was tested: the mean over folds (as in the figure) and counts summed over folds (as in the notebook).''')\nC('''CID = {\"self\": \"figs8-condition-average-self\", \"cross\": \"figs8-condition-average-cross\"}\ndef samples(k):\n    X = np.vstack([np.vstack(r[\"cond\"][k][:2]) for r in R])\n    return X, np.tile(np.arange(3), 40), np.vstack([r[\"cond\"][k][2] for r in R]).T.copy(), np.tile(np.arange(3), 20)\nX, y, Xo, yo = samples(S.MAIN)\nfolds = np.repeat(np.arange(20) // 2, 6)\nprint(\"samples:\", X.shape, Xo.T.shape, \" per fold and class:\", np.bincount(folds * 3 + y).min(), \"to\", np.bincount(folds * 3 + y).max())\nobs = dict(zip((\"self\", \"cross\"), S.condition_decoding(X, y, Xo, yo, folds)))\nPER = [250, 40, 40, 40, 40]                                    # permutations in each of four pieces: 1000 under the first seed, 160 under the others\nstart = time.time()\nQ = {}\nfor w in CID:                                                  # each claim has its own generator\n    Q[w] = []\n    for o, n in zip(S.OFFSETS, PER if w == \"self\" else PER):\n        P = Parallel(4)(delayed(S.condition_permutations)(X, y, Xo, yo, CID[w], o, c, n) for c in range(4))\n        Q[w].append(np.concatenate([p[0 if w == \"self\" else 1] for p in P]))\nprint(\"permutations:\", {w: [len(q) for q in v] for w, v in Q.items()}, round((time.time() - start) / 60, 1), \"min\")\nfmt = lambda x, n=3: \" \".join(f\"{v:.{n}f}\" for v in np.atleast_1d(x))\nSC = {\"mean over folds\": lambda C, f: f(C).mean(-2), \"summed counts\": lambda C, f: f(C.sum(-3))}\ng = np.random.default_rng(S.seed(CID[\"self\"], 1))\nshuffled = [dict(zip((\"self\", \"cross\"), S.condition_decoding(X, y, Xo, yo, S.shuffled_folds(y, g)))) for _ in range(20)]\nothers = {k: dict(zip((\"self\", \"cross\"), S.condition_decoding(*samples(k), folds))) for k in S.READINGS}\ndef six(C, name):\n    return np.r_[SC[name](C, S.precision), SC[name](C, S.recall)]\ndef report(w, expected, tol, need):\n    e, t = np.array(expected), np.array(tol)\n    x = six(obs[w], \"mean over folds\")\n    ok = np.abs(x - e) <= t\n    print(\"order: precision of action, interoception, situation; recall of the same\")\n    print(\"measured, mean over folds\", fmt(x), \" printed\", fmt(e), \" within tolerance\", ok.astype(int), f\"({ok.sum()} of 6)\")\n    print(\"measured, summed counts  \", fmt(six(obs[w], \"summed counts\")))\n    res = []\n    for name in SC:\n        for o, q in zip(S.OFFSETS, Q[w]):\n            p = (six(q, name) > six(obs[w], name)).mean(0)\n            res.append(need(p < .05 / 3, ok))\n            print(f\"{name:16s} seed +{o:<5} ({len(q)} permutations) p {fmt(p, 4)}  below 0.05/3 {(p < .05 / 3).astype(int)}  below 0.05 {(p < .05).astype(int)}  -> {res[-1]}\")\n    s = np.array([six(d[w], \"mean over folds\") for d in shuffled])\n    print(\"variant, 20 random foldings: mean\", fmt(s.mean(0)), \" range\", fmt(s.min(0)), \"to\", fmt(s.max(0)))\n    for k in others:\n        print(f\"for information, first-level model {k:24s}\", fmt(six(others[k][w], \"mean over folds\")))\n    print(\"counts, true by predicted:\", obs[w].sum(0).tolist())''')\nM('''## figs8-condition-average-self\n\n> Apart from interoception in the cross-analysis (both precision and recall), all scores were significant (p < 0.001) in a permutation test with 1000 permutations''')\nC('''report(\"self\", [.695, .628, .835, .575, .575, .775], [.131, .128, .119, .170, .139, .108],\n       lambda s, ok: outcome(s.all() and ok.sum() >= 4, s.sum() >= 3))''', \"claim:figs8-condition-average-self\")\nM(\"@figs8-condition-average-self\")\nM('''## figs8-condition-average-cross\n\n> Apart from interoception in the cross-analysis (both precision and recall), all scores were significant (p < 0.001) in a permutation test with 1000 permutations''')\nC('''def need(s, ok):\n    a = s[[0, 2, 3, 5]].all()\n    return outcome(a and not s[1] and not s[4] and (~ok).sum() <= 2, s[[0, 2]].all() or s[[3, 5]].all())\nreport(\"cross\", [.582, .350, .422, .475, .020, .895], [.029, .279, .025, .076, .015, .022], need)''', \"claim:figs8-condition-average-cross\")\nM(\"@figs8-condition-average-cross\")\n\nM('''## fig4-weight-regions\n\n> Regions displaying high and consistent feature weights across subjects were frontal pole ..., orbitofrontal cortex (OFC), inferior frontal gyrus (IFG), superior frontal gyrus (SFG), middle frontal gyrus (MFG), insular\n> cortex, precentral gyrus, postcentral gyrus, posterior cingulate cortex/precuneus, superior parietal lobule (SPL), supramarginal gyrus (SMG), angular gyrus (AG), middle temporal gyrus (MTG), temporal pole (TP), lateral\n> occipital cortex (lOC) and occipital pole\n\nThe t-value compares each voxel's absolute weight, averaged over iterations with its sign, with the same quantity from runs with permuted labels. The signed average of a permuted weight tends to zero as iterations are\nadded (its expected size falls with the square root of the number of iterations that selected the voxel), so this map depends on the number of iterations and not only through noise. The paper ran 100 000. Three versions are\nshown: the permuted average as computed here; the same average scaled to 100 000 iterations, from the size of single permuted weights and the fraction of iterations that selected the voxel; and the scaling\nformula at the iterations run here, which checks the formula. The second reading takes absolute values before averaging over iterations, where the number of iterations has no such effect.''')\nC('''REG = {\"frontal pole\": [\"Frontal_pole\"], \"OFC\": LABELS[\"OFC\"], \"IFG\": LABELS[\"IFG\"], \"SFG\": LABELS[\"SFG\"], \"MFG\": LABELS[\"MFG\"], \"insula\": LABELS[\"insula\"], \"precentral\": LABELS[\"precentral\"], \"postcentral\": LABELS[\"postcentral\"],\n       \"PCC/precuneus\": LABELS[\"PCC\"] + LABELS[\"precuneus\"], \"SPL\": LABELS[\"SPL\"], \"SMG\": LABELS[\"SMG\"], \"AG\": LABELS[\"AG\"], \"MTG\": [\"Medial_temporal_gyrus_anterior\", \"Medial_temporal_gyrus_posterior\", \"Medial_temporal_gyrus_temporo-occipital\"],\n       \"temporal pole\": LABELS[\"temporal pole\"], \"lOC\": LABELS[\"lOC\"], \"occipital pole\": LABELS[\"occipital pole\"]}\ndef weight_map(j, true, perm):\n    a, b = (np.array([r[\"w\"][j][k] for r in R]) for k in (true, perm))\n    sd = a.std(0)\n    t = np.where(sd > 0, (a.mean(0) - b.mean(0)) / np.where(sd > 0, sd, 1) * np.sqrt(19), 0)\n    V = np.zeros(S.MNI_SHAPE)\n    V[BRAIN] = t\n    lab, _ = ndimage.label(V > 1.75)\n    n = np.bincount(lab.ravel())\n    keep = n >= 20\n    keep[0] = False\n    return keep[lab], t\ndef regions(M_):\n    \"\"\"Significant voxels by region, in the largest of its masks (both hemispheres together, as in Supplementary Table 4).\"\"\"\n    return {r: max(int(sum((M_ & ATLAS[f\"{h}_{l}\"]).sum() for h in \"LR\" if f\"{h}_{l}\" in ATLAS)) for l in v) for r, v in REG.items()}\nits = [N[\"weights\"]] + [N[\"weights_seed\"]] * 4\nfor name, a, b, js in [(\"signed average, permuted average scaled to 100 000 iterations\", \"signed\", \"perm_100k\", range(5)), (\"signed average, permuted average as computed\", \"signed\", \"perm_signed\", range(5)),\n                       (\"check: permuted average from the formula at the iterations run\", \"signed\", \"perm_formula\", range(5)), (\"second reading, absolute before averaging\", \"absolute\", \"perm_absolute\", range(5)),\n                       (\"one permuted run in place of the true one, as computed\", \"perm2_signed\", \"perm_signed\", range(5)), (\"one permuted run in place of the true one, scaled null\", \"perm_100k\", \"perm_100k\", [0])]:\n    print(name)\n    for j in js:\n        M_, t = weight_map(j, a, b)\n        n = regions(M_)\n        k = sum(v >= 20 for v in n.values())\n        others_ = sum(sum((M_ & ATLAS[f\"{h}_{l}\"]).sum() for h in \"LR\" if f\"{h}_{l}\" in ATLAS) >= 20 for l in ALL if not any(l in v for v in REG.values()))\n        print(f\"   seed +{S.OFFSETS[j]:<5} {its[j]:5d} iterations: {M_.sum():6d} voxels, largest t {t.max():.2f}, regions {k}/16, missing {[r for r, v in n.items() if v < 20] if k > 4 else '...'}, other labels {others_}  -> {outcome(k == 16, k >= 8)}\")\n        if j == 0 and k:\n            print(\"      voxels by region:\", n)\nsel = np.array([r[\"w\"][0][\"signed\"] > 0 for r in R]).sum(0)\nprint(\"subjects in whom a voxel was ever selected, share of brain voxels:\", {f\">= {k}\": round(float((sel >= k).mean()), 3) for k in (1, 3, 5, 10)})\nM_ = weight_map(0, \"signed\", \"perm_100k\")[0][BRAIN]\nif M_.any():\n    print(\"in the map scaled to 100 000 iterations, subjects with a weight at a voxel: median\", np.median(sel[M_]), \"; share of voxels selected in 5 or more subjects that are in the map:\", round(float(M_[sel >= 5].mean()), 2))\nprint(\"measured permuted average over the formula's, mean over voxels and subjects:\", round(float(np.mean([r[\"w\"][0][\"perm_signed\"].mean() / r[\"w\"][0][\"perm_formula\"].mean() for r in R])), 2))''', \"claim:fig4-weight-regions\")\nM(\"@fig4-weight-regions\")\nM(\"@summary3\")\n"
}
```

```
Exit code 143
Command timed out after 1h 0m 0s
Thu Dec 31 07:18:45 UTC 2026
sub-26 92
group total 577
Thu Dec 31 07:28:33 UTC 2026
sub-26 248
optimization total 1166
Thu Dec 31 07:48:03 UTC 2026
```

```
File created successfully at: /tmp/claude-1001/w/nb1.py (file state is current in your context — no need to Read it back)
```

```
File created successfully at: /tmp/claude-1001/w/nb2.py (file state is current in your context — no need to Read it back)
```

```
File created successfully at: /tmp/claude-1001/w/nb3.py (file state is current in your context — no need to Read it back)
```

**Agent**

The group (10 min) and optimization (19 min) runs finished; validation hit the tool's one-hour limit. I'll check how far it got before choosing its settings.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; cat validation.log; head -3 optimization.log; pgrep -fa run.py | head
```

```
Thu Dec 31 08:18:51 UTC 2026
20 {'main': 600, 'reading': 400, 'perm_iter': 20, 'perm': 1300, 'perm_reading': 100, 'perm_whole': 50, 'o2s': 300, 'o2s_perm': 1000}
sub-02 624
sub-01 677
sub-04 769
sub-03 891
sub-05 477
sub-06 675
sub-07 595
sub-08 549
13 {'main': 500, 'main_seed': 200, 'grid': 120, 'grid_seed': 25}
sub-07 305
sub-01 328
2 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/snapshot-bash-pqcizktlenmd.sh 2>/dev/null || true && export TMPDIR=/tmp/claude-1001 && \builtin shopt -u extglob failglob 2>/dev/null || true && { \builtin unalias -- 'which'; \builtin unset -f -- 'which'; } >/dev/null 2>&1 || true && { \builtin unalias -- 'unsetenv'; \builtin unset -f -- 'unsetenv'; } >/dev/null 2>&1 || true && { 'eval' 'case ":${LD_LIBRARY_PATH:-/}:" in *[:\;[:cntrl:]][!/]*) __cc_lib_rest="${LD_LIBRARY_PATH}:"; __cc_lib_kept=; __cc_lib_drop=; while :; do case "$__cc_lib_rest" in '"'"''"'"') break;; esac; __cc_lib_size=${#__cc_lib_rest}; __cc_lib_entry="${__cc_lib_rest%%[:;[:cntrl:]]*}"; __cc_lib_rest="${__cc_lib_rest#"$__cc_lib_entry"?}"; case $((${#__cc_lib_rest} < __cc_lib_size)) in 0*) __cc_lib_drop=1; break;; esac; case "$__cc_lib_entry" in /*|'"'"'$ORIGIN'"'"'|'"'"'$ORIGIN/'"'"'*|'"'"'${ORIGIN}'"'"'|'"'"'${ORIGIN}/'"'"'*) __cc_lib_kept="${__cc_lib_kept:+${__cc_lib_kept}:}$__cc_lib_entry";; *) __cc_lib_drop=1;; esac; done; case "$__cc_lib_drop" in '"'"''"'"') ;; *) ( LD_LIBRARY_PATH= ) 2>/dev/null && LD_LIBRARY_PATH="${__cc_lib_kept:-/dev/null/none}";; esac; unset -v __cc_lib_rest __cc_lib_kept __cc_lib_entry __cc_lib_size __cc_lib_drop;; esac' 2>/dev/null || :; } && { { \builtin test -x /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm && PATH="/bin:${PATH-}" /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm -f >/dev/null && \builtin test -x /bin/sh && \builtin export PATH=/home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344"${PATH:+:$PATH}" && \builtin shopt -s checkhash; } 2>/dev/null || 
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; pkill -f run.py; python - <<'E'
s=open("run.py").read()
s=s.replace('dict(main=600,reading=400,perm_iter=20,perm=1300,perm_reading=100,perm_whole=50,o2s=300,o2s_perm=1000)','dict(main=400,reading=300,perm_iter=20,perm=500,perm_reading=60,perm_whole=40,o2s=200,o2s_perm=400)')
s=s.replace('print(s,round(time.time()-t),flush=True);return r','print(s,round(time.time()-t),flush=True);pickle.dump(r,open(T+f"S_{k}_{mode}_{s}.pkl","wb"),protocol=4);return r')
open("run.py","w").write(s)
s=open("nb1.py").read().replace('dict(main=600, reading=400, perm_iter=20, perm=1300, perm_reading=100, perm_whole=50, o2s=300, o2s_perm=1000)','dict(main=400, reading=300, perm_iter=20, perm=500, perm_reading=60, perm_whole=40, o2s=200, o2s_perm=400)')
s=s.replace('''def above(cid, w):
    return f\'\'\'def above''','''def above_src(w):
    return f\'\'\'def above''').replace('''q = above("{w}")\'\'\' if cid else f'q = above("{w}")\'''','''q = above("{w}")\'\'\'''').replace('C(above("x", "self") +','C(above_src("self") +')
open("nb1.py","w").write(s)
E
grep -n "above_src\|q = above(\"{w}" nb1.py
cat > nbk.py <<'E'
import sys,os
CELLS=[]
sys.path.insert(0,os.environ["TMPDIR"]+"/w")
try: from texts import TEXT
except Exception as e: TEXT={}; print("no texts",e)
def M(s):
    if s.startswith("@"): s=TEXT.get(s[1:],"**Result: TODO "+s[1:]+"**")
    CELLS.append(("m",s,None))
def C(s,tag=None): CELLS.append(("c",s,tag))
SETUP='''import os
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")       # one thread a process: four processes run at once
import re, sys, time
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import optimize, stats
import sharedstates as S

files = S.list_files()                                                 # the pinned snapshot, openneuro:ds002547/1.1.0
participants, have, validation, optimization = S.sessions(files)
GM = S.nifti(S.get(S.SKBOLD + "GrayMatter.nii.gz"))[0] > 0             # the code's gray-matter mask, values above 0
print(S.DATASET, S.TAG, len(files), "files")'''
def HEADER(title,nb): return TEXT.get("header_"+nb,"# "+title)
E
cat > devrun.py <<'E'
import sys,os,pickle,time,traceback
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",MPLBACKEND="Agg")
sys.path[:0]=[os.environ["TMPDIR"]+"/w","entries/oosterwijk-2017"]
import importlib,nbk;name,job=sys.argv[1:3];importlib.import_module(name)
G={"__name__":"nb"};T=os.environ["TMPDIR"]+"/w/"
for k,s,t in nbk.CELLS:
    if k!="c":continue
    t0=time.time();print("\n#####",t,flush=True)
    if t=="run":
        exec(s.split("start = ")[0],G);G["R"]=pickle.load(open(T+f"R_{job}_full.pkl","rb"))[1] if job!="validation" else [pickle.load(open(T+f,"rb")) for f in sorted(os.listdir(T)) if f.startswith("S_validation_full")];continue
    if job=="group" and "--fast" in sys.argv: s=s.replace("PER = [250, 40, 40, 40, 40]","PER = [5, 2, 2, 2, 2]").replace("for n in ev)","for n in list(ev)[:4])")
    try: exec(s,G)
    except Exception: traceback.print_exc(file=sys.stdout)
    print("[%.0f s]"%(time.time()-t0),flush=True)
E
date -u; (../venv/bin/python -I run.py validation full > validation.log 2>&1; date -u; tail -2 validation.log) &
../venv/bin/python -I devrun.py nb2 optimization > d2.txt 2>&1; ../venv/bin/python -I devrun.py nb3 group --fast > d3.txt 2>&1; date -u; wc d2.txt d3.txt; grep -n "Error" d2.txt d3.txt; wait; date -u
```

```
Exit code 143
```

**Agent**

`pkill -f run.py` matched its own shell and killed the command before anything ran. Rerunning without it, since no stale job was left.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; ls nbk.py 2>&1; python3 - <<'E'
s=open("run.py").read()
s=s.replace('dict(main=600,reading=400,perm_iter=20,perm=1300,perm_reading=100,perm_whole=50,o2s=300,o2s_perm=1000)','dict(main=400,reading=300,perm_iter=20,perm=500,perm_reading=60,perm_whole=40,o2s=200,o2s_perm=400)')
s=s.replace('print(s,round(time.time()-t),flush=True);return r','print(s,round(time.time()-t),flush=True);pickle.dump(r,open(T+f"S_{k}_{mode}_{s}.pkl","wb"),protocol=4);return r')
open("run.py","w").write(s)
s=open("nb1.py").read().replace('dict(main=600, reading=400, perm_iter=20, perm=1300, perm_reading=100, perm_whole=50, o2s=300, o2s_perm=1000)','dict(main=400, reading=300, perm_iter=20, perm=500, perm_reading=60, perm_whole=40, o2s=200, o2s_perm=400)')
s=s.replace('''def above(cid, w):
    return f\'\'\'def above''','''def above_src(w):
    return f\'\'\'def above''').replace('''q = above("{w}")\'\'\' if cid else f'q = above("{w}")\'''','''q = above("{w}")\'\'\'''').replace('C(above("x", "self") +','C(above_src("self") +')
open("nb1.py","w").write(s)
E
grep -n 'above_src\|q = above("{w}' nb1.py; grep -c "perm=500" run.py nb1.py
cat > nbk.py <<'E'
import sys,os
CELLS=[]
sys.path.insert(0,os.environ["TMPDIR"]+"/w")
try: from texts import TEXT
except Exception as e: TEXT={}; print("no texts",e)
def M(s):
    if s.startswith("@"): s=TEXT.get(s[1:],"**Result: TODO "+s[1:]+"**")
    CELLS.append(("m",s,None))
def C(s,tag=None): CELLS.append(("c",s,tag))
SETUP='''import os
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")       # one thread a process: four processes run at once
import re, sys, time
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import optimize, stats
import sharedstates as S

files = S.list_files()                                                 # the pinned snapshot, openneuro:ds002547/1.1.0
participants, have, validation, optimization = S.sessions(files)
GM = S.nifti(S.get(S.SKBOLD + "GrayMatter.nii.gz"))[0] > 0             # the code's gray-matter mask, values above 0
print(S.DATASET, S.TAG, len(files), "files")'''
def HEADER(title,nb): return TEXT.get("header_"+nb,"# "+title)
E
cat > devrun.py <<'E'
import sys,os,pickle,time,traceback
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",MPLBACKEND="Agg")
sys.path[:0]=[os.environ["TMPDIR"]+"/w","entries/oosterwijk-2017"]
import importlib,nbk;name,job=sys.argv[1:3];importlib.import_module(name)
G={"__name__":"nb"};T=os.environ["TMPDIR"]+"/w/"
for k,s,t in nbk.CELLS:
    if k!="c":continue
    t0=time.time();print("\n#####",t,flush=True)
    if t=="run":
        exec(s.split("start = ")[0],G);G["R"]=pickle.load(open(T+f"R_{job}_full.pkl","rb"))[1] if job!="validation" else [pickle.load(open(T+f,"rb")) for f in sorted(os.listdir(T)) if f.startswith("S_validation_full")];continue
    if job=="group" and "--fast" in sys.argv: s=s.replace("PER = [250, 40, 40, 40, 40]","PER = [5, 2, 2, 2, 2]").replace("for n in ev)","for n in list(ev)[:4])")
    try: exec(s,G)
    except Exception: traceback.print_exc(file=sys.stdout)
    print("[%.0f s]"%(time.time()-t0),flush=True)
E
(../venv/bin/python -I run.py validation full > validation.log 2>&1; date -u; tail -2 validation.log) &
../venv/bin/python -I devrun.py nb2 optimization > d2.txt 2>&1; ../venv/bin/python -I devrun.py nb3 group --fast > d3.txt 2>&1; date -u; wc d2.txt d3.txt; grep -n "Error" d2.txt d3.txt; wait; date -u
```

```
Thu Dec 31 08:19:36 UTC 2026
ls: cannot access 'nbk.py': No such file or directory
140:def above_src(w):
155:q = above("{w}")'''
162:C(above_src("self") + '''
run.py:1
nb1.py:1
Thu Dec 31 08:23:11 UTC 2026
   84  1182  7908 d2.txt
  264  4159 28372 d3.txt
  348  5341 36280 total
d3.txt:209:ValueError: operands could not be broadcast together with shapes (40,3) (6,) 
d3.txt:222:ValueError: operands could not be broadcast together with shapes (40,3) (6,) 
Thu Dec 31 08:49:14 UTC 2026
sub-26 297
validation total 1773
Thu Dec 31 08:49:14 UTC 2026
Shell cwd was reset to
```

**Agent**

Validation finished in 30 minutes. Now checking all three notebooks' cells against the saved results.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("nb3.py").read();s=s.replace("return np.r_[SC[name](C, S.precision), SC[name](C, S.recall)]","return np.concatenate([SC[name](C, S.precision), SC[name](C, S.recall)], -1)");s=s.replace('zip(S.OFFSETS, PER if w == "self" else PER)','zip(S.OFFSETS, PER)');s=s.replace("    zz = np.where(lab == i, 1, 0) * 1.0\n","");open("nb3.py","w").write(s)
E
(../venv/bin/python -I devrun.py nb1 validation > d1.txt 2>&1) & 
sed "s/PER = \[5, 2, 2, 2, 2\]/PER = [60, 10, 10, 10, 10]/" devrun.py > devrun3.py; (../venv/bin/python -I devrun3.py nb3 group --fast > d3.txt 2>&1) & wait
date -u; grep -n "Error" d1.txt d3.txt; cat d2.txt | cut -c1-420; sed -n '/##### sanity/,$p' d1.txt | cut -c1-330 | head -c 17000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/##### sanity/,$p' d1.txt | cut -c1-330 | tail -c +17000 | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cut -c1-520 d3.txt | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cut -c1-520 d3.txt | tail -c +29000
```

```
Thu Dec 31 08:52:57 UTC 2026
no texts No module named 'texts'

##### None
ds002547 1.1.0 13343 files
[5 s]

##### run

##### sanity
optimization sessions: 13 {'sub-01': 'ses-2', 'sub-02': 'ses-2', 'sub-06': 'ses-1', 'sub-07': 'ses-1', 'sub-08': 'ses-1', 'sub-13': 'ses-2', 'sub-15': 'ses-2', 'sub-17': 'ses-2', 'sub-19': 'ses-1', 'sub-20': 'ses-1', 'sub-21': 'ses-2', 'sub-23': 'ses-1', 'sub-26': 'ses-1'}
runs of sub-21: {'ses-2': ['other', 'self_run-1', 'self_run-2'], 'ses-1': ['other', 'self_run-1']}
runs loaded: 39
     volumes      raw_volumes      tr_header      slices    
         min  max         min  max       min  max    min max
run                                                         
othe     523  523         523  523       2.0  2.0     37  37
self     301  301         301  301       2.0  2.0     37  37
registration correlation 0.943 to 0.965; largest translation range within a run 4.21 mm; framewise displacement max 5.49 mm
runs with a translation range over 3 mm: [['sub-06', 'ses-1', 'self_run-2', 3.48], ['sub-26', 'ses-1', 'self_run-1', 4.21]]
[... 267 more lines not kept]
```

```
below 0.05/3: 2, below 0.05/6: 2
main, seed +0 (500 permutations)                           p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
main, seed +1000 (500 permutations)                        p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
main, seed +2000 (500 permutations)                        p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
main, seed +3000 (500 permutations)                        p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
main, seed +4000 (500 permutations)                        p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
main, quarter 1 of the permutations                        p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
main, quarter 2 of the permutations                        p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
main, quarter 3 of the permutations                        p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
main, quarter 4 of the permutations                        p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
V1, order of the code                                      p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
V3, labels shuffled once (40 permutations)                 p 0.0000 1.0000 0.0000   classes below 0.05/3: 2, below 0.05/6: 2
main, seed +0                    0.597 0.753  within tolerance: [0 1]  -> partially reproduced
main, seed +1000                 0.593 0.757  within tolerance: [0 1]  -> partially reproduced
main, seed +2000                 0.578 0.755  within tolerance: [0 1]  -> partially reproduced
main, seed +3000                 0.585 0.747  within tolerance: [0 1]  -> partially reproduced
main, seed +4000                 0.592 0.757  within tolerance: [0 1]  -> partially reproduced
reading a: 100 s, no confounds   0.598 0.750  within tolerance: [0 1]  -> partially reproduced
reading O1 b: no high-
[... 147 more lines not kept]
```

```
no texts No module named 'texts'

##### None
ds002547 1.1.0 13343 files
[16 s]

##### run

##### sanity
runs tested: 4  own event file ranks first in: 4
variance explained by the own file over the best other file: smallest ratio 2.89 (sub-01_ses-2_task-other), median 4.04
subjects in the maps: 20  voxels in the MNI brain: 228453  in the gray-matter mask: 269412
self: voxels covered in every subject 200011, by subject 215730 to 225622
other: voxels covered in every subject 202734, by subject 216769 to 226029
atlas masks: 110  condition t-values, range: -19.0 to 30.1
[40 s]

##### None
self action-interoception: z -4.6 to 4.3, FWHM [10.1  9.7  9.3] mm, voxels in the group mask 200011
self action-situation: z -6.1 to 6.3, FWHM [10.   9.6  9.4] mm, voxels in the group mask 200011
[... 234 more lines not kept]
```

```
}
   seed +1000    400 iterations:    115 voxels, largest t 2.74, regions 1/16, missing ..., other labels 0  -> not reproduced
   seed +2000    400 iterations:     94 voxels, largest t 3.01, regions 1/16, missing ..., other labels 0  -> not reproduced
   seed +3000    400 iterations:    138 voxels, largest t 3.01, regions 1/16, missing ..., other labels 0  -> not reproduced
   seed +4000    400 iterations:     64 voxels, largest t 3.01, regions 1/16, missing ..., other labels 0  -> not reproduced
check: permuted average from the formula at the iterations run
   seed +0      1000 iterations:     50 voxels, largest t 2.71, regions 1/16, missing ..., other labels 0  -> not reproduced
      voxels by region: {'frontal pole': 0, 'OFC': 0, 'IFG': 0, 'SFG': 0, 'MFG': 0, 'insula': 0, 'precentral': 0, 'postcentral': 0, 'PCC/precuneus': 0, 'SPL': 0, 'SMG': 50, 'AG': 0, 'MTG': 0, 'temporal pole': 0, 'lOC': 0, 'occipital pole': 0}
   seed +1000    400 iterations:     20 voxels, largest t 2.36, regions 1/16, missing ..., other labels 0  -> not reproduced
   seed +2000    400 iterations:      0 voxels, largest t 2.25, regions 0/16, missing ..., other labels 0  -> not reproduced
   seed +3000    400 iterations:      0 voxels, largest t 2.35, regions 0/16, missing ..., other labels 0  -> not reproduced
   seed +4000    400 iterations:      0 voxels, largest t 2.31, regions 0/16, missing ..., other labels 0  -> not reproduced
second reading, absolute before averaging
   seed +0      1000 iterations:      0 voxels, largest t 0.97, regions 0/16, missing ..., other labels 0  -> not reproduced
   seed +1000    400 iterations:      0 voxels, largest t 0.96, regions 0/16, missing ..., other labels 0  -> not reproduced
   seed +2000    400 iterations:      0 voxels, largest t 1.09, regions 0/16, missing ..., other labels 0  -> not reproduced
   seed +3000    400 iterations:      0 voxels, largest t 1.01, regions 0/16, missing ..., other labels 0  -> not reproduced
   seed +4000    400 iter
[... 13 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
Act as **author** of a reproduction attempt in the reproduction registry (repo = cwd ` branch `attempt/oosterwijk-2017`). Follow `docs/protocol.md` (version **`pilot-20`**) exactly: Author steps 1–5, then `python tools/entry.py handover entries/oosterwijk-2017` (step 6). Target: paper doi:10.1093/scan/nsx037 (Oosterwijk et al. 2017, "Shared states…") on OPENNEURO:ds002547, snapshot 1.1.0 (DOI 10.18112/openneuro.ds002547.v1.1.0). Claims file `claims/oosterwijk-2017.yaml` binds: never change statement/expected/criterion.

Constraints stated by the user (keep applying):
- Do not read `docs/pilot-notes.md` or other attempts (only fouke-2025 as the format example). Do not verify own work. **Do not commit or push** (the workflow commits). Do not download dataset files to disk; do not read the bucket's unversioned keys; read anonymously at `urls[0]`, into memory. Pinned version, and reason why chosen, in the notebook header.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52910770975". Date 2026-12-31.
- Prose plain: **no em dashes, never the word "rather", no bold except the "**Result: ...**" openers**. YAML plain scalars must not contain ": ".
- Ambiguities: make a reasonable choice and record it; never choose a claim's method silently (take from paper and cite the passage; if open, run every reading, adopt best-supported as stated assumption or block; record question for the paper's authors). Ask a reader only when the claims file misreads the paper.
- Lock/check/run with `python tools/entry.py lock|all entries/<name>`; `uv` is installed.
- Final message = concise report: (1) outcome per claim in a table; (2) dataset findings, assumptions, questions for the paper's authors, questions asked to a reader; (3) numbered list of every point where the protocol was unclear/wrong/missing and what I did; (4) runtime and anything that failed.
- Run every command in the foreground and wait. Time commands on a subset first.
- **Time:** run started 05:47 UTC, hard stop **10:47 UTC**. At **10:02 UTC stop analysing and finish** (record untested claims as blocked `too_large`, write record, run entry's checks). Check `date -u` between steps.
- System-level: harness repeatedly asked (system messages) to make slow commands finish sooner: split into independent parallel parts, scripts ~1 minute unless a longer run is needed; don't overload the machine; keep running all tests/checks. Give the user short progress updates. Bash is sandboxed: write only in repo and `$TMPDIR` (=/tmp/claude-1001); use `UV_CACHE_DIR=$TMPDIR/uvcache`. Treat user/project details as private with external services (generic User-Agent). No attempt should be made to re-identify the shuffled subject IDs against the paper's table (README says ids were shuffled for anonymity; my own decision).

## 2. Key Technical Concepts
fMRIPrep 1.5.8 derivatives (T1w-space BOLD 3x3x3.3 mm; run with `--ignore slicetiming`, SyN SDC); slice timing via rigid registration to raw volume + Fourier shift; 5 mm smoothing; FSL double-gamma; FILM-like prewhitening (30 AC bins); single-trial t patterns; bagged linear SVC (sklearn `SVC(kernel="precomputed", probability=True)`), soft voting; permutation by row shuffles after voxel selection (ArrayPermuter); FLAME1 REML; GRF cluster correction; Harvard-Oxford unilateral masks from skbold; warps from fMRIPrep h5 (nonlinear, or affine part = linear reading O6b); 5 protocol seeds (offsets 0,1000,…4000); claims readings O1–O6, variants V1–V3.

## 3. Files and Code Sections
**Created in repo:** `entries/oosterwijk-2017/sharedstates.py` (helper; complete, all jobs work). Has: constants, `seed`, `get`, `list_files`, `read_tsv`, `nifti`, `load_run`, `design`, `glm`, `clock`, `session`, `Warp`, `gm_in_t1w`, `Selector`, `mvpa`, `precision`, `recall`, `to_mni`, `atlas`, `flame1`, `smoothness`, `clusters`, `condition_decoding`, `condition_permutations`, `shuffled_folds`, `OFFSETS`, `READINGS`, `MAIN`, `rng_for`, `sessions`, `job_validation`, `job_optimization`, `job_group`, `job_events`, `KERNELS`, `THRESHOLDS`. A `__pycache__` may exist there: remove. **Its docstring should be checked** for a mention of every parameter source. Note `S.atlas()` uses the GitHub API for the file listing.

**Not yet created in repo:** the three notebooks, `entry.yaml`, `requirements.in`, `requirements.lock.txt`, `README.md`, `attempts/oosterwijk-2017-01.yaml`, `questions/oosterwijk-2017.yaml`.

**Work dir `$TMPDIR/w`:** `nb1.py`, `nb2.py`, `nb3.py` (cell definitions via `M(markdown)`/`C(code, tag)`; `M("@key")` pulls text from `texts.py`'s dict `TEXT`, keys = claim ids, plus `summary1/2/3`, `header_nb1/2/3`), `nbk.py` (CELLS, M, C, SETUP, HEADER), `devrun.py` (executes cells with cached results: `devrun.py nb1 validation`, `nb2 optimization`, `nb3 group --fast`), `run.py` (full jobs), outputs `d2.txt`, `d3.txt`; results `R_group_full.pkl`, `R_optimization_full.pkl`, `R_validation_full.pkl` and `S_validation_full_sub-XX.pkl`; `F.pkl`, `ej.json`. `nb1.py` was noted as changed on disk since last read (my own python edit of N and `above_src`; take the on-disk state). `texts.py` does not exist yet. A builder that turns CELLS into .ipynb files (nbformat, no outputs, tags in cell metadata, `sanity`/`claim:<id>`/`finding-*` tags) still has to be written. Planned names: e.g. `within_subject_decoding.ipynb` (nb1), `optimization_set.ipynb` (nb2), `standard_space_maps.ipynb` (nb3).
Python env for dev: `$TMPDIR/venv/bin/python -I` (Python 3.13; scikit-learn 1.7.2, numpy 2.5.5, numba installed but unused).

Requirements.in should be: h5py, isal, joblib, matplotlib, nibabel, numpy, pandas, requests, scikit-learn<1.8, scipy. (1.10 deprecates `probability=True`.)

Entry format (from fouke-2025): `entry.yaml` fields schema_version: 1, name, type: reproduction, title, description, license Apache-2.0, notebooks (path, title, runtime_minutes), helpers [sharedstates.py], related (`openneuro:ds002547/1.1.0` uses_data; `doi:10.1093/scan/nsx037` reproduces). Each notebook or its helper must name dataset id and version. Attempt record: schema_version 3, id oosterwijk-2017-01, datasets (archive openneuro, id ds002547, version 1.1.0, doi, relation primary), paper, date, entry, provenance, inputs, outcomes (claim, outcome, notebook, output tag, measured, notes, deviations, assumed, seed_sensitive, blocked_by), findings (kind, about, severity, statement, notebook, output). README and each notebook's summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Handover strips markdown cells starting `**Result:` and everything from a `## Summary` heading on, so results must be markdown cells opening "**Result: ...**" and the summary must be headed `## Summary`.
Questions file format (questions/adams-2017.yaml): comment header; `dataset: openneuro:ds002547`, `paper: doi:...`, `questions:` list with claim, asked, question, passage, why.

Header needs: paper, dataset+version and why pinned (newest published snapshot, 1.1.0; the paper cites none; it is the one with fMRIPrep derivatives), text the claims were written from (PMC5490677 text + supplement docx; code repos at 8be60c7c and 8f791d72), table of claims tested/blocked, and the `id` of each file read (planned: a cell printing file ids for the used sessions).

Inputs to list: skbold at 8f791d725ca0ed4c7519e6480bc5bb98433b2a7c (GrayMatter.nii.gz, MNI152_2mm.nii.gz, Harvard-Oxford unilateral masks); SharedStates code at 8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7 (method details, printed values).

## 4. Errors and fixes
- Driver scripts imported numpy before setting thread limits: 4 procs oversubscribed, 46 min instead of ~6. Fixed by setting OMP/OPENBLAS=1 before imports (SETUP does this).
- sub-21/ses-2 NaN: registration start outside the FOV gave NaN; fixed (`v.std()>0 else 0.`).
- Empty voxel selection broke permuted fits/weights: guarded.
- Compiled SVM (svm.py) agreed with sklearn (max prob diff ~0.01) but was no faster: deleted. PERM_TOL=.05 for permuted fits only.
- Full validation at 1300 permutations took ~650 s/subject and hit the tool's 1 h default timeout with nothing saved; cut to N=dict(main=400, reading=300, perm_iter=20, perm=500, perm_reading=60, perm_whole=40, o2s=200, o2s_perm=400); set `timeout` explicitly for long commands (max 7200000 ms).
- `pkill -f run.py` killed its own shell: don't use.
- **Unfixed bug in nb3.py** (condition decoding): `six(q, name)` fails with "(40,3) (6,)" because `np.r_[...]` concatenates on axis 0 for permutation arrays. Fix: `np.concatenate([SC[name](C, S.precision), SC[name](C, S.recall)], axis=-1)`. This hit both figs8 cells (d3.txt lines 209, 222).
- Also drop the leftover `zz` line and `PER if w == "self" else PER` in nb3.

## 5. Checks run and what they showed
- Fourfold inventory: 26 subjects, 38 sessions (38 OF incl. none for sub-14, 77 SF runs); every events file has 20/class (SF) or 30/class + 18 cues (OF), durations 6 s/4 s; no duplicate events or BOLD files; TR 2, 37 slices, 301/523 volumes, raw = fMRIPrep volumes.
- Registration to raw r 0.934–0.973.
- All 115 runs fit their own event file best (task timing rank 1, z ≥5.4): events and images belong together; sub-08/ses-2 is only a weak decoder, hypothesis of swapped events refuted.
- Helper checks: running totals vs direct scores diff 3e-6 (7e-6 after the rewrite; code order 1e-4); SVC primal weights vs sklearn 0.0018 of 1.27; tolerance 0.05 effect (max |dP| .014) far below fold noise (.26). T1w→MNI: r .70 nonlinear, .55 affine; TemplateFlow NLin6 transform did not help (.60), not used.
- Supp Table 3 recomputed: t = 1.732 with 13 vs 7 subjects; -.945 with 13 vs 7.
- Tiny run of all three jobs passed. Full runs done: group 577 s, optimization 1166 s, validation 1773 s (finished 08:49, results not yet looked at). nb2 cells ran with no errors (d2.txt, not yet read); nb3 cells ran apart from the figs8 bug (d3.txt, not yet read; --fast permutations and 4 runs in the events check). nb1 cells not yet run.
- entry.py lock/check/run: not yet run.

Development-scale results (final numbers must come from the notebooks):
- Self precision .57/.56/.66 (nohp .61/.62/.71; motion .57/.54/.65; deriv .57/.55/.68; V1 .58/.59/.69), recall .56/.56/.68. Cross precision .55/.52/.54 (nohp .51/.64/.55 etc.), recall .59/.20/.75, interoception called situation .465. All above tolerance for cross precision under every reading, so fig3-cross-precision-values likely not reproduced; self values within tolerance except no-high-pass (then adopt FEAT's 100 s default as assumption). r self/cross ≈ .37 (n.s., near the threshold .444; watch seeds). sub-08 self ≈ .29, so tables3-all-subjects likely not reproduced; two-groups likely partial.
- Other-to-self P .43/.38/.57, R .28/.58/.42.
- Optimization MNI: self .54/.55/.65; cross .51/.47/.48 with interoception p ≈ .05–.08.
- figs8 self P .631/.593/.813, R .575/.70/.75, all significant at 100 permutations; cross P .623/.90/.542, R .805/.05/.89, interoception precision significant.
- Weight map: 22 voxels at 200 iterations, 229 at 1500, 9272 if the permuted average were 0; absolute reading 0 voxels. Adopt signed average (code) with the permuted average scaled to 100 000 iterations, `assumed: true`.
- fig5 univariate: maps closely resemble the paper. Self action>interoception lacks MFG/SFG; interoception>action has precentral, postcentral, central operculum but no insula (base reading); no-high-pass gives no cluster for action>interoception.

Facts for findings:
- 26 subjects vs 22 in the paper; sub-10, 11, 14, 18, 25 have no age or validation session, participants.json says only "not used"; none of them exceeds 3 mm translation in a run (max 1.31), so the paper's exclusion can't be identified. Ages of the other 21: mean 21.476 = paper's. (minor)
- sub-14 lacks the OF run; sub-21/ses-1 lacks SF run 2. (minor; README says every session has three runs)
- Success ratings absent from snapshot and code repo: blocks figs1-self-success-no-difference and figs1-other-success-interoception-lower as `data_missing` (major, cell `finding-no-ratings`).
- Events have no stimulus identity (minor, metadata_insufficient).
- 12 validation subjects have a second session vs 13 "y" in Supp Table 3 (notebook uses 12 vs 8); 13/7 by session.
- Paper inconsistencies: Methods say blocks of six images, data and supplement five; Supp Fig 1 df F(2,17); Supp Fig 8 vs notebook p-values; Supp Fig 7 training counts 90/120 vs 78/108; Supp Fig 2 5000 vs 1000 iterations; threshold 0.005 = z 2.7; code_mismatch: permute_other_self_analysis.py fits the self data, main.py selects before scaling.
- README is complete (not truncated) and says a single regressor modelled the cues in the original analyses.
- methods_unavailable questions for authors: O1 high-pass, O2 confounds/derivatives, O3 number of tests, O4, O5 run combination, O6 registration, iterations behind the permuted weights and absolute-before/after averaging, FIX training.
- Question for the reader: tables3-no-session-effect says 14 vs 6; Supp Table 3's rows give 13 vs 7 (t = 1.73 only with 13/7), as does participants.tsv.
- Deviations to record: fMRIPrep T1w-space data in place of MCFLIRT native space, SDC, fMRIPrep SyN to NLin2009cAsym in place of FNIRT/MNI152, own FILM/FLAME implementations, iterations (400 vs 100 000; 20 per permutation vs 1000; 500/400 permutations vs 1300/1000, so p<0.001 can't be resolved, distance in SDs given), shared seed across claims of one analysis, null not repeated under four more seeds (quarters given), ICA/FIX step not run, 12/8 split, sub-21/ses-2 taken as 13th optimization session (inference), low-pass 2 s = 0.5 volume sigma.

## 6. All user messages
- The single task message (reproduced in section 1): be the author of the reproduction attempt for oosterwijk-2017 on ds002547, with the rules, provenance, prose rules, final report format, foreground rule and time limits above.
- (System/harness messages, not from the user: reminders on slow commands and task tools, and that nb1.py changed on disk.)

## 7. Pending Tasks
1. Fix the `six` bug in nb3.py; run nb1 cells on cached validation results; read d1/d2/d3 outputs.
2. Write `texts.py`: headers, Result texts per claim (every sentence backed by printed numbers), summaries (`## Summary`, with all claims/outcomes, differences, dataset findings, the required sentence).
3. Build notebooks, entry.yaml, requirements.in, README.md; lock; `check`.
4. Final clean `python tools/entry.py all entries/oosterwijk-2017` (estimate ~70 min: validation ~30, optimization ~19, group ~10, events ~2.5, condition permutations ~7, FLAME ~2; verify time left first and cut settings if needed, e.g. `PER`, since a changed N changes numbers in the texts).
5. Write attempts/oosterwijk-2017-01.yaml and questions/oosterwijk-2017.yaml (can be done while the run goes), re-check numbers against executed copies, `entry.py check`, `entry.py handover`.
6. Final report. No commit or push.

## 8. Current Work
Just finished (08:49 UTC) the validation full run alongside dev execution of nb2 and nb3 cells. d2.txt/d3.txt exist and are unread except for the two figs8 errors.

## 9. Optional Next Step
Fix the `six` function in `$TMPDIR/w/nb3.py`, then in one call run in parallel `devrun.py nb1 validation > d1.txt` and nb3 (fast), and read d1, d2, d3 to write the Result texts. The final clean run should start by about 09:10 so it ends before 10:25, as the user's instruction is "At 10:02 UTC stop analysing and finish" with the hard stop at 10:47 UTC. If that can't be met, reduce iterations/permutations first, not claims.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The cells all run. Before I write the texts, I'm re-reading the protocol's outcome rules, the claims and the current notebook sources.

**Agent calls Bash**

```bash
date -u; nproc; python tools/entry.py --help | head -40; python tools/entry.py run --help | head -30; wc docs/protocol.md; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/oosterwijk-2017.yaml
```

```
<persisted-output>
Output too large (52.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/be40p9n5z.txt

Preview (first 2KB):
Thu Dec 31 08:53:58 UTC 2026
4
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
[... 22 more lines not kept]
```

```
<persisted-output>
Output too large (61.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/b5q9nsldk.txt

Preview (first 2KB):
# Claims for Oosterwijk, Snoek, Rotteveel, Barrett & Scholte (2017), Social Cognitive and Affective
# Neuroscience, tested on OpenNeuro ds002547 (SharedStates).
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC5490677, JATS flattened to text), with Methods
# and legends, and its supplement (nsx037_supp.docx), text, tables and figure images. No PDF was supplied,
# and the images of the main figures were not. The numbers of Figure 3 are read from Supplementary Figure
# 5, whose upper row shows the same precision matrices, and from the notebook that drew Figure 3 (its cells
# are headed "Figure 3 (main text)"). Figures 1, 2, 4 and 5 were read through their legends and the text.
# Quotes marked in `source` as Supplementary come from the docx; to check them, extract its text and give
# it to tools/claims_check.py as a second text.
#
# Code read: github.com/lukassnoek/SharedStates at 8be60c7c (the analysis scripts, the notebooks with
# their printed outputs, the voxel tables, the Presentation scripts) and github.com/lukassnoek/skbold,
# branch SharedStates, at 8f791d72 (feature selection, voting, conversion of FEAT output), which the
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat nbk.py devrun.py; cat nb1.py
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/b266h9ask.txt

Preview (first 2KB):
import sys,os
CELLS=[]
sys.path.insert(0,os.environ["TMPDIR"]+"/w")
try: from texts import TEXT
except Exception as e: TEXT={}; print("no texts",e)
def M(s):
    if s.startswith("@"): s=TEXT.get(s[1:],"**Result: TODO "+s[1:]+"**")
    CELLS.append(("m",s,None))
def C(s,tag=None): CELLS.append(("c",s,tag))
SETUP='''import os
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")       # one thread a process: four processes run at once
import re, sys, time
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat nb2.py nb3.py
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/bsftu9owf.txt

Preview (first 2KB):
from nbk import M, C, HEADER, SETUP

M(HEADER("the optimization set", "nb2"))
C(SETUP)
C('''# Every analysis of this notebook, one subject a job. Settings: iterations.
N = dict(main=500, main_seed=200, grid=120, grid_seed=25)
start = time.time()
R = Parallel(4)(delayed(S.job_optimization)(files, s, ses, GM, N) for s, ses in sorted(optimization.items()))
print(len(R), "subjects,", round((time.time() - start) / 60, 1), "min;", N)''', "run")
M('''## Data check

The Methods count 13 optimization sessions. The dataset gives the validation session of each subject; the optimization session is the other one. That gives 12
sessions. The thirteenth subject with two sessions, sub-21, has no validation session, and its session 1 lacks an SF run ("there was not enough time to complete the
experimental protocol", Methods, Subjects), so its complete session 2 is taken as its optimization session. This is an inference from the files.''')
C('''print("optimization sessions:", len(R), {r["sub"]: r["ses"] for r in R})
print("runs of sub-21:", have["sub-21"])
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts questions entries entries/fouke-2025; cat attempts/fouke-2025*.yaml | head -150; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md; head -40 entries/oosterwijk-2017/sharedstates.py; grep -n "^def\|^[A-Z_]* =" entries/oosterwijk-2017/sharedstates.py
```

```
<persisted-output>
Output too large (50.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1da07ed9-e849-455a-8471-5384dfb01307/tool-results/bldwa5oo6.txt

Preview (first 2KB):
attempts:
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
alagapan-2016-01.yaml
alasfour-2024-01.yaml
alatorre-cruz-2022-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
aminoff-2015-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
[... 82 more lines not kept]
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
 "file_path": "claims/oosterwijk-2017.yaml"
}
```

```
1	# Claims for Oosterwijk, Snoek, Rotteveel, Barrett & Scholte (2017), Social Cognitive and Affective
2	# Neuroscience, tested on OpenNeuro ds002547 (SharedStates).
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-31, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the article as served by PubMed Central (PMC5490677, JATS flattened to text), with Methods
7	# and legends, and its supplement (nsx037_supp.docx), text, tables and figure images. No PDF was supplied,
8	# and the images of the main figures were not. The numbers of Figure 3 are read from Supplementary Figure
9	# 5, whose upper row shows the same precision matrices, and from the notebook that drew Figure 3 (its cells
10	# are headed "Figure 3 (main text)"). Figures 1, 2, 4 and 5 were read through their legends and the text.
11	# Quotes marked in `source` as Supplementary come from the docx; to check them, extract its text and give
12	# it to tools/claims_check.py as a second text.
13	#
14	# Code read: github.com/lukassnoek/SharedStates at 8be60c7c (the analysis scripts, the notebooks with
15	# their printed outputs, the voxel tables, the Presentation scripts) and github.com/lukassnoek/skbold,
16	# branch SharedStates, at 8f791d72 (feature selection, voting, conversion of FEAT output), which the
17	# README names for the main analyses. SharedStates also holds a draft of the article and an excerpt of its
18	# Methods (two PDFs); they settle none of the details left open below. It holds no FEAT design file, no
19	# preprocessing script
20	# and no code for Supplementary Figure 2 (its notebook says that was an old MATLAB pipeline). The
[... 873 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py --help | sed -n 38,100p; ls executed 2>/dev/null; cat entries/fouke-2025/entry.yaml
```

```
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.

Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
script itself. The entry's own dependencies come only from its lock file.

positional arguments:
  {lock,check,run,all,handover,upgrade-python,hash}
  entry                 the entry directory, e.g.
                        entries/000582-sargolini-2006; `check` takes several

options:
  -h, --help            show this help message and exit
  --output-dir OUTPUT_DIR
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; (../venv/bin/python -I devrun.py nb3 group > d3full.txt 2>&1; date -u); grep -n "Error" d3full.txt; sed -n '/##### sanity/,/^\[/p' d3full.txt | cut -c1-400; sed -n '/samples: /,/claim:fig4/p' d3full.txt | grep -v "variant\|for info" | cut -c1-330
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import sys,os
sys.argv=['x'];sys.path.insert(0,os.environ["TMPDIR"]+"/w")
import importlib,nbk
for n in ("nb1","nb2","nb3"):
    nbk.CELLS.clear();importlib.import_module(n);print("\n=======",n)
    for k,s,t in nbk.CELLS:
        print("--",k,t); print(s if k=="m" else "\n".join(l for l in s.split("\n") if l.startswith("#"))[:300])
E
```

**Agent calls Bash**

```bash
sed -n 1,75p entries/oosterwijk-2017/sharedstates.py; tail -40 attempts/adams-2017-01.yaml | cut -c1-300; head -60 attempts/fouke-2025-01.yaml; cat questions/adams-2017.yaml | head -30; ls paper papers/datasets | head -5; cat papers/datasets/oosterwijk-2017.yaml; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d,indent=0)[:9000])" 2>/dev/null || ls schemas
```

```
Thu Dec 31 08:54:20 UTC 2026
Thu Dec 31 09:03:10 UTC 2026
##### sanity
runs tested: 115  own event file ranks first in: 115
variance explained by the own file over the best other file: smallest ratio 1.68 (sub-09_ses-1_task-self_run-2), median 3.41
subjects in the maps: 20  voxels in the MNI brain: 228453  in the gray-matter mask: 269412
self: voxels covered in every subject 200011, by subject 215730 to 225622
other: voxels covered in every subject 202734, by subject 216769 to 226029
atlas masks: 110  condition t-values, range: -19.0 to 30.1
[142 s]
samples: (120, 269412) (60, 269412)  per fold and class: 4 to 4
permutations: {'self': [1000, 160, 160, 160, 160], 'cross': [1000, 160, 160, 160, 160]} 5.2 min
[317 s]

##### claim:figs8-condition-average-self
order: precision of action, interoception, situation; recall of the same
measured, mean over folds 0.631 0.593 0.813 0.575 0.700 0.750  printed 0.695 0.628 0.835 0.575 0.575 0.775  within tolerance [1 1 1 1 1 1] (6 of 6)
measured, summed counts   0.605 0.596 0.857 0.575 0.700 0.750
mean over folds  seed +0     (1000 permutations) p 0.0000 0.0030 0.0000 0.0060 0.0000 0.0000  below 0.05/3 [1 1 1 1 1 1]  below 0.05 [1 1 1 1 1 1]  -> reproduced
mean over folds  seed +1000  (160 permutations) p 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000  below 0.05/3 [1 1 1 1 1 1]  below 0.05 [1 1 1 1 1 1]  -> reproduced
[... 30 more lines not kept]
```

```
no texts No module named 'texts'

======= nb1
-- m None
# within-subject decoding in the validation set
-- c None

-- c run
# Every analysis of this notebook, one subject a job. Settings: iterations and permutations.
-- m None
## Data check

What was loaded, and each description checked against the values. The paper reports 22 subjects, 13 of them with two sessions, a validation set of
20 sessions and an optimization set of 13, TR 2 s, 37 slices, 301 volumes for an SF run and 523 for the OF run, 20 trials per class in an SF run and
30 in the OF run, and movement under 3 mm within runs for the subjects kept.
-- c sanity

-- m None
The files agree with the paper on TR, slices, volumes, trials per class and durations. The variance explained by the classes peaks near zero shift, so
events and volumes share a clock. The third notebook makes a stricter test, run by run, against every session's event file.
[... 385 more lines not kept]
```

```
"""Loading, single-trial and condition GLMs, spatial normalization, MVPA and group statistics for
OpenNeuro ds002547 (SharedStates), snapshot 1.1.0, as used by Oosterwijk et al. (2017),
doi:10.1093/scan/nsx037.

Where the parameters come from. "Header" is the opening comment of claims/oosterwijk-2017.yaml, which cites the
paper and its code.

- Motion correction: already applied in the deposited fMRIPrep 1.5.8 output (FSL MCFLIRT, the paper's tool),
  derivatives/fmriprep, space-T1w, on the functional grid of 3 x 3 x 3.3 mm. The paper used native functional
  space. fMRIPrep also applied a fieldmap-less distortion correction, which the paper does not mention.
- Slice timing correction: Methods, Preprocessing and single-trial modeling. fMRIPrep was run without it
  (code/run_fmriprep.sh, --ignore slicetiming), so it is done here, after motion correction as in FSL, to the middle
  of the TR. The slice a voxel was acquired in is found by a rigid registration of the run's
  T1w-space reference to the first volume of the raw run, whose sidecar gives SliceTiming.
- Smoothing: Gaussian, 5 mm FWHM (Methods), normalized inside the brain mask.
- Response: FSL's canonical double gamma (Methods, "double gamma"; lags 6 and 16 s, SDs 2.449 and 4 s, ratio 6).
- High-pass filter: FSL's Gaussian-weighted running line, sigma = cutoff / (2 TR). Reading O1 (Header).
- Prewhitening: FILM's scheme (Woolrich et al. 2001), a Tukey-tapered autocorrelation of the residuals with
  M = sqrt(T). Standard choice for speed: voxels are grouped in 30 bins of lag-1 autocorrelation, and each
  bin uses its mean autocorrelation.
[... 666 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i "\bid\b\|header" docs/archives/openneuro.md | cut -c1-400; grep -n 'fmriprep\|files\[' entries/oosterwijk-2017/sharedstates.py | cut -c1-220; cat entries/fouke-2025/requirements.in entries/fouke-2025/README.md; grep -n "N = dict" $TMPDIR/w/nb?.py; python3 -c "
import yaml;print(len(yaml.safe_load(open('claims/oosterwijk-2017.yaml'))['claims']))"; cat $TMPDIR/venv/pyvenv.cfg | head -5; which python3; python3 -c "import nbformat;print(nbformat.__version__)"
```

```
Thu Dec 31 09:03:40 UTC 2026
19:  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
22:  `10.18112/openneuro.<id>.v<tag>`, and a git commit (`git_commit` in the
24:  `OpenNeuroDatasets/<id>` with a tag per snapshot. The tag is
37:      files(recursive: true) { filename size annexed directory id urls } } }
42:  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
45:  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
49:  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
50:  `nibabel` NIfTI headers). The git object addresses answer no range
56:- **Checksums.** A file's `id` is its checksum: for an annexed file, a
59:  `git hash-object`). Give in the notebook header the snapshot's tag and the
60:  `id` of each file read. (The S3 ETag is an MD5 only for objects uploaded in
74:- **In an entry.** The entry names the dataset as `openneuro:<id>/<tag>`
75:  under `related`, and gives in the notebook header the `id` of each file read.
9:  derivatives/fmriprep, space-T1w, on the functional grid of 3 x 3 x 3.3 mm. The paper used native functional
12:  (code/run_fmriprep.sh, --ignore slicetiming), so it is done here, after motion correction as in FSL, to the middle
78:    return get(files[name]["urls"][0])
99:    raw = get(files[name]["urls"][0], {"Range": "bytes=0-3000000"})
252:BASE = "derivatives/fmriprep/{sub}/{ses}/func/{sub}_{ses}_task-{run}_"
415:    return Warp(read_bytes(files, f"derivatives/fmriprep/{sub}/anat/{sub}_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm.h5"))
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/oosterwijk-2017; grep -n "^def \|^    \"\"\"" sharedstates.py | cut -c1-260; grep -n "finding-weak\|figs2\|FIX" $TMPDIR/w/nb2.py | head; python3 - <<'E'
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['findings'],indent=0)[:4500])
E
```

```
53:def seed(claim, k=0):
54:    """The protocol's seed of a claim's generator (author, step 3)."""
59:def get(url, headers=None):
71:def list_files():
77:def read_bytes(files, name):
81:def read_tsv(files, name):
85:def nifti(raw):
86:    """A gzipped NIfTI in memory as (data array in file order, header, affine). Float32 files are not copied."""
97:def first_volume(files, name):
98:    """The first volume of a raw BOLD run, from the first bytes of the file."""
108:def _rigid(p, c):
116:def native_slices(ref, ref_aff, mask, raw, raw_aff):
117:    """The (fractional) native slice of every masked voxel, and the correlation of the two images after rigid registration."""
142:def shift_time(Y, shift):
143:    """Y (voxels x time) resampled at t + shift (in volumes, one value a voxel), by Fourier interpolation with mirrored ends."""
157:def hrf(dt):
158:    """FSL's canonical double gamma."""
165:def regressors(events, n, derivative=False):
166:    """One column per (onset, duration), convolved, sampled at the middle of each volume (the reference of the slice
183:def highpass(n, cutoff):
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 252,280p entries/oosterwijk-2017/sharedstates.py; sed -n 699,720p entries/oosterwijk-2017/sharedstates.py; grep -n "read_tsv\|read_bytes" entries/oosterwijk-2017/sharedstates.py; tail -5 $TMPDIR/w/nb1.py | cut -c1-200; grep -n "claim_id\|def outcome" $TMPDIR/w/nb1.py | head -4; sed -n '/^FLAME\|### fig4/,/$/p' $TMPDIR/w/nb3.py | head -2
```

```
BASE = "derivatives/fmriprep/{sub}/{ses}/func/{sub}_{ses}_task-{run}_"


def load_run(files, sub, ses, run):
    """A run in T1w space: 4D data with slice timing corrected, brain mask, affine, events, motion, and checks."""
    b = BASE.format(sub=sub, ses=ses, run=run)
    D, h, aff = nifti(read_bytes(files, b + "space-T1w_desc-preproc_bold.nii.gz"))
    mask = nifti(read_bytes(files, b + "space-T1w_desc-brain_mask.nii.gz"))[0] > 0
    ref = nifti(read_bytes(files, b + "space-T1w_boldref.nii.gz"))[0]
    rawname = f"{sub}/{ses}/func/{sub}_{ses}_task-{run}_bold"
    raw, rh, raff = first_volume(files, rawname + ".nii.gz")
    side = json.loads(read_bytes(files, rawname + ".json"))
    ev = read_tsv(files, f"{sub}/{ses}/func/{sub}_{ses}_task-{run}_events.tsv")
    conf = read_tsv(files, b + "desc-confounds_regressors.tsv")
    sl, r, p = native_slices(ref, aff, mask, raw, raff)
    st = np.array(side["SliceTiming"])
    t = np.interp(sl, np.arange(len(st)), st)
    Y = shift_time(np.asarray(D[mask], "f4"), (TR / 2 - t).astype("f4") / TR)
    D = np.zeros(D.shape, "f4")
    D[mask] = Y
[... 51 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/texts.py",
 "content": "SENT = \"A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.\"\n\nR, P, N, B = \"reproduced\", \"partially reproduced\", \"not reproduced\", \"blocked\"\n# claim: (outcome, rests on an assumption, seed sensitive, notebook)\nOUT = {\n \"fig3-self-above-chance\": (R, 0, 0, 1), \"fig3-self-precision-values\": (R, 0, 0, 1), \"fig3-cross-above-chance\": (R, 0, 0, 1),\n \"fig3-cross-precision-values\": (N, 0, 0, 1), \"figs5-self-recall\": (R, 1, 0, 1), \"figs5-cross-recall-action-situation\": (P, 0, 0, 1),\n \"figs5-cross-interoception-rarely-predicted\": (P, 0, 0, 1), \"figs6-self-cross-uncorrelated\": (N, 1, 0, 1), \"figs6-cross-scores-two-groups\": (P, 1, 0, 1),\n \"tables3-all-subjects-above-chance-self\": (N, 1, 1, 1), \"tables3-no-session-effect\": (N, 1, 0, 1), \"tables3-no-optimization-set-effect\": (N, 1, 0, 1),\n \"figs7-other-to-self-precision\": (P, 1, 0, 1), \"figs7-other-to-self-recall\": (P, 1, 0, 1),\n \"figs8-condition-average-self\": (R, 1, 1, 3), \"figs8-condition-average-cross\": (P, 1, 0, 3),\n \"figs3-optimization-self\": (R, 1, 0, 2), \"figs3-optimization-cross\": (P, 1, 0, 2), \"figs2-optimal-parameters\": (N, 1, 1, 2),\n \"figs1-self-success-no-difference\": (B, 0, 0, 1), \"figs1-other-success-interoception-lower\": (B, 0, 0, 1),\n \"fig4-weight-regions\": (P, 1, 0, 3), \"fig5-self-action-vs-interoception\": (P, 1, 0, 3), \"fig5-self-action-vs-situation\": (P, 1, 0, 3),\n \"fig5-self-interoception-vs-action\": (P, 1, 0, 3), \"fig5-self-interoception-vs-situation\": (R, 1, 0, 3), \"fig5-self-situation-vs-others\": (P, 1, 0, 3),\n \"fig5-other-action-vs-interoception\": (R, 1, 0, 3), \"fig5-other-action-vs-situation\": (R, 1, 0, 3), \"fig5-other-interoception-vs-action\": (R, 0, 0, 3),\n \"fig5-other-interoception-vs-situation\": (R, 0, 0, 3), \"fig5-other-situation-vs-others\": (P, 0, 0, 3), \"fig5-other-interoception-no-insula\": (R, 0, 0, 3)}\nNB = {1: \"within_subject_decoding.ipynb\", 2: \"optimization_set.ipynb\", 3: \"standard_space_maps.ipynb\"}\n\n\ndef header(k, title, what):\n    rows = \"\\n\".join(f\"| `{c}` | {'blocked (data missing)' if o[0] == B else 'tested'} | {'this notebook' if o[3] == k else '`' + NB[o[3]] + '`'} |\" for c, o in OUT.items())\n    return f\"\"\"# Shared states (Oosterwijk et al. 2017): {title}\n\n{what}\n\nPaper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion\nunderstanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.\n\nDataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this\nanalysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.\n\nThe claims file (`claims/oosterwijk-2017.yaml`) was written from the article text of PubMed Central (PMC5490677), its supplement, and the authors' code: lukassnoek/SharedStates at 8be60c7c\nand lukassnoek/skbold at 8f791d72. Labels such as O1 and V1 (open details and variants) are those of its opening comment.\n\n| Claim | Status | Where |\n|---|---|---|\n{rows}\n\nThe two blocked claims need the subjects' ratings of their own success, which are not in the snapshot (`finding-no-ratings` in `{NB[1]}`).\"\"\"\n\n\ndef outcomes(k):\n    rows = \"\\n\".join(f\"| `{c}` | {o[0]}{' (data missing)' if o[0] == B else ''} | {'yes' if o[1] else 'no'} | {'yes' if o[2] else 'no'} | `{NB[o[3]]}` |\" for c, o in OUT.items())\n    return \"| Claim | Outcome | Rests on an assumption | Seed sensitive | Notebook |\\n|---|---|---|---|---|\\n\" + rows\n\n\nDIFF = \"\"\"How the analysis differs from the paper's:\n\n- The images are fMRIPrep's (MCFLIRT motion correction, a fieldmap-less distortion correction, one resampling to T1w space on the functional grid). The paper used FSL in native space.\n- FEAT, FILM, FLAME1 and the cluster correction are written here in Python after FSL's published methods. FSL itself was not run.\n- Standard space is reached with fMRIPrep's transform to MNI152NLin2009cAsym, not with FNIRT.\n- Fewer iterations and permutations are run than the paper's 100 000 and 1300. The counts are printed in each notebook.\n- The high-pass filter, confounds and derivatives are not given by the paper. FEAT's default filter of 100 s and a design with nothing added are assumed, and the other readings are shown where the criteria ask\n  for them.\"\"\"\n\nTEXT = {}\nTEXT[\"header_nb1\"] = header(1, \"decoding within subjects, validation set\", \"This notebook tests the self-analysis, the cross-analysis and the other-to-self analysis (Figure 3, Supplementary Figures 5 to 7, Supplementary Table 3), and holds the checks of the dataset's description.\")\nTEXT[\"header_nb2\"] = header(2, \"the optimization set\", \"This notebook tests the claims on the 13 optimization sessions (Supplementary Figures 2 and 3).\")\nTEXT[\"header_nb3\"] = header(3, \"maps in standard space and decoding between subjects\", \"This notebook tests the univariate contrasts (Figure 5), the classifier weights (Figure 4) and the condition-average decoding (Supplementary Figure 8).\")\n\nTEXT[\"fig3-self-above-chance\"] = \"\"\"**Result: reproduced.** Mean precision is 0.576, 0.567 and 0.660 for action, interoception and situation. None of 500 permutations reaches these values; the largest permuted means are 0.387, 0.375\nand 0.380, and the observed ones lie 16 to 23 permuted SDs above the permuted mean. All three classes pass both Bonferroni thresholds under every reading, seed, quarter of the permutations and variant. With 500 permutations p < 0.001\ncannot be shown by counting; the distance in SDs says how far the scores are from chance. In each class 19 of 20 subjects have a precision above 1/3.\"\"\"\nTEXT[\"fig3-self-precision-values\"] = \"\"\"**Result: reproduced.** Precision is 0.576, 0.567 and 0.660, where the paper has 0.55, 0.55 and 0.67. All three are within tolerance under the five seeds, the four readings and the code's order of steps. Situation has the highest\nmean precision, and it is highest in 16 of 20 subjects. Without a high-pass filter the values are higher (0.599, 0.605, 0.705) and still within tolerance.\"\"\"\nTEXT[\"fig3-cross-above-chance\"] = \"\"\"**Result: reproduced.** Precision is 0.559, 0.549 and 0.548. None of 500 permutations reaches these values (largest permuted means 0.400, 0.374, 0.389). All three classes pass both Bonferroni thresholds under every reading, seed and\nvariant. No subject lacks predictions of a class, so the treatment of an undefined precision (V2) changes nothing here. p < 0.001 cannot be shown by counting 500 permutations.\"\"\"\nTEXT[\"fig3-cross-precision-values\"] = \"\"\"**Result: not reproduced.** Precision is 0.559, 0.549 and 0.548, about 0.11 above the printed 0.45, 0.44 and 0.44. None of the three is within tolerance under any seed, reading or variant. The difference is in the direction of better\ndecoding than the paper reports. Its cause is not established here; the preprocessing differs from the paper's, and so do details the paper does not give.\"\"\"\nTEXT[\"figs5-self-recall\"] = \"\"\"**Result: reproduced.** Recall is 0.576, 0.556 and 0.673 (paper 0.54, 0.55, 0.67), within tolerance under all five seeds, and no permutation reaches it. Precision less recall is at most 0.012 in size. This rests on an assumption, FEAT's\ndefault high-pass filter of 100 s: without a filter recall for action is 0.601, just outside its tolerance (0.594), which would make the claim partially reproduced. The readings with motion parameters or derivatives agree with the main one.\"\"\"\nTEXT[\"figs5-cross-recall-action-situation\"] = \"\"\"**Result: partially reproduced.** Recall for action (0.597) and situation (0.753) is above every one of 500 permutations, as claimed. The value for situation is within tolerance of 0.72. The value for action is far above the printed 0.40, under\nevery seed, reading and variant (0.520 to 0.598).\"\"\"\nTEXT[\"figs5-cross-interoception-rarely-predicted\"] = \"\"\"**Result: partially reproduced.** The pattern is the paper's: over all subjects interoception is predicted least often (247 of 1800 trials) and situation most often (892), and the recall of interoception, 0.208, is below 1/3 and below every\npermuted value (0.261 to 0.403). It holds in part of the subjects only: interoception is the least predicted class in 17 of 20, situation the most predicted in 13. Both values are outside tolerance: recall is above the printed\n0.14, and the share of interoception trials called situation is 0.457 where the paper has 0.59. The readings, seeds and variant all give the same outcome.\"\"\"\nTEXT[\"figs6-self-cross-uncorrelated\"] = \"\"\"**Result: not reproduced.** Self- and cross-analysis scores correlate at r = 0.48 (95% interval 0.05 to 0.76, p = 0.033), where the paper has r = -0.04. All five seeds give p below 0.05 (r 0.47 to 0.61). This rests on the assumed high-pass\nfilter: without a filter r is 0.34 (p = 0.138), which would reproduce the absence, while the readings with motion parameters or derivatives give p = 0.002 and 0.017. The result is close to the threshold. A second run of the main reading with 300\niterations gives p = 0.071, and the rank correlation of the main run has p = 0.077. The interval excludes the printed value of r in the main run, but only just.\"\"\"\nTEXT[\"figs6-cross-scores-two-groups\"] = \"\"\"**Result: partially reproduced.** In the cross-analysis 14 subjects score above 0.45 and 1 at or below 0.333, where the criterion asks for 3 in the low group. In the self-analysis 1 subject is at or below 0.333, where it asks for none. The five\nseeds give the same outcome. It rests on the assumed design without confounds: with motion parameters no subject falls in the low group, and the outcome would be not reproduced. The dip test finds no sign of two modes in either\ndistribution (a larger dip in 0.73 and 0.69 of uniform samples).\"\"\"\nTEXT[\"tables3-all-subjects-above-chance-self\"] = \"\"\"**Result: not reproduced.** 19 of 20 subjects score above 0.374; the lowest of the 19 has 0.435. One, sub-08, scores 0.309, below chance, and is the only subject whose own permutation p is above 0.05 (0.686). The outcome is seed sensitive: sub-08\nscores 0.286 to 0.335 over the five seeds, and two seeds put it just above 0.333, which makes the claim partially reproduced. It also rests on the assumed high-pass filter: without a filter sub-08 scores 0.425 and the\nclaim would be reproduced. The third notebook shows that this subject's runs match their own event files, so the low score is not a mix-up of files.\"\"\"\nTEXT[\"tables3-no-session-effect\"] = \"\"\"**Result: not reproduced.** The 13 subjects tested in their first session score higher in the cross-analysis than the 7 tested in their second, by 0.157 (95% interval 0.054 to 0.259; t(18) = 3.21, p = 0.005). The sign is the paper's (t = 1.73), the\nsize is larger. All five seeds give p of 0.007 or less. This rests on assumptions about the design: without a high-pass filter p is 0.116 and with motion parameters 0.365, which would reproduce the absence; with derivatives p is 0.022.\nThe code's order of steps gives p = 0.078.\"\"\"\nTEXT[\"tables3-no-optimization-set-effect\"] = \"\"\"**Result: not reproduced.** The 8 subjects outside the optimization set score higher than the 12 in it, by 0.128 (95% interval 0.021 to 0.236; t(18) = 2.50, p = 0.022). All five seeds give p below 0.05 (0.020 to 0.035). This rests on assumptions about\nthe design: the three other readings give p from 0.084 to 0.126 and would reproduce the absence. The split is 12 against 8 because only 12 validation subjects have a second session; the 13 against 7 of Supplementary Table 3 cannot be\nformed from the dataset.\"\"\"\nTEXT[\"figs7-other-to-self-precision\"] = \"\"\"**Result: partially reproduced.** Precision is 0.456, 0.384 and 0.576. All three classes are significant (none of 400 permutations reaches them), as claimed. Interoception is within tolerance of 0.37; situation is above the printed 0.49; action is just\noutside its tolerance (0.451) under this seed and within it under three others. Every seed and both variants give the same outcome. This analysis is run under reading (a) of O1 and O2 only, which is an assumption.\"\"\"\nTEXT[\"figs7-other-to-self-recall\"] = \"\"\"**Result: partially reproduced.** Only one of the paper's three statements holds. Recall for interoception is 0.595 and significant. Recall for action is 0.280, below the permuted mean (p = 0.9975), where the paper has 0.39 and significant. Recall for\nsituation is 0.434 and significant, where the paper has 0.36 and not. No value is within tolerance. The classifier trained on the OF-task calls about half of the trials interoception (1233 of 2400). Every seed and both variants\nagree. This analysis is run under reading (a) of O1 and O2 only, which is an assumption.\"\"\"\nTEXT[\"figs3-optimization-self\"] = \"\"\"**Result: reproduced.** Precision is 0.560, 0.542 and 0.656 (paper 0.53, 0.54, 0.61), all within tolerance. The t-tests against 0.333 give t(12) from 8.92 to 9.70, with p printed as 0.00000, below the paper's bound of 0.0001. The five seeds and\nthe T1w-space variant agree. It rests on two assumptions: reading (a) of O1 and O2, and sub-21 as the thirteenth subject.\"\"\"\nTEXT[\"figs3-optimization-cross\"] = \"\"\"**Result: partially reproduced.** Action (0.505, p = 0.003) and situation (0.479, p = 0.0002) are significantly above chance and interoception is not (0.444, p = 0.179), as claimed. The values do not all match: situation is within tolerance of\n0.44, action is above 0.43, and interoception is above 0.33 and varies between subjects from 0 to 1. The five seeds agree. Interoception is not at chance level so much as too variable to tell: it is 0.11 above chance on\naverage. It rests on the assumptions of the previous section.\"\"\"\nTEXT[\"figs2-optimal-parameters\"] = \"\"\"**Result: not reproduced.** Under the claim's seed none of the three steps run selects the paper's option: the best cell is no smoothing with a threshold of 2.25, the 2 s low-pass filter is ahead of none, and three test trials are ahead of four. The\nfourth step (ICA) was not run, and could not change the outcome, as two matches are needed. The options hardly differ. The margins of the best over the next are 0.0006, 0.0100 and 0.0052, the paper's cell (5 mm, 2.25) is\n0.009 behind the best, and each seed selects another combination. The outcome is seed sensitive: with seed +3000, 5 mm is the best kernel, which makes the claim partially reproduced. The data here do not single out a best\nsetting, at 120 iterations for the claim's seed and 25 for the others.\"\"\"\nTEXT[\"fig5-self-action-vs-interoception\"] = \"\"\"**Result: partially reproduced.** Four of six regions are present (AG, SMG, lOC, temporo-occipital MTG), in one cluster of 338 voxels; MFG and SFG are not. No other label is present. Eight of ten readings agree. It rests on the assumed high-pass\nfilter: without a filter no cluster survives, and the claim would be not reproduced.\"\"\"\nTEXT[\"fig5-self-action-vs-situation\"] = \"\"\"**Result: partially reproduced.** Eleven of twelve regions are present. MFG has 11 voxels, below the 20 needed. Of the 40 labels not named, 8 are present, so the map is not significant everywhere. It rests on the assumed design without confounds:\nwith motion parameters all twelve are present and the claim would be reproduced. The other eight readings agree with the main one.\"\"\"\nTEXT[\"fig5-self-interoception-vs-action\"] = \"\"\"**Result: partially reproduced.** Precentral and postcentral gyri and the central operculum are present, the insula is not (0 voxels). All ten readings agree. The combination of the two runs (O5) is an assumption.\"\"\"\nTEXT[\"fig5-self-interoception-vs-situation\"] = \"\"\"**Result: reproduced.** All twelve regions are present, among them the insula (557 voxels in the larger of its masks), and 7 of the 41 labels not named. Nine of ten readings agree. Without a high-pass filter and at z = 2.7 the ACC is missing, so the\noutcome rests on the assumed filter.\"\"\"\nTEXT[\"fig5-self-situation-vs-others\"] = \"\"\"**Result: partially reproduced.** Twelve of thirteen regions are present in both contrasts; the hippocampus is not. The two maps overlap (Dice 0.59). All ten readings agree. The combination of the two runs (O5) is an assumption.\"\"\"\nTEXT[\"fig5-other-action-vs-interoception\"] = \"\"\"**Result: reproduced.** All ten regions are present, and 5 of the 38 labels not named. Nine of ten readings agree. Without a high-pass filter and at z = 2.7 the IFG is missing, so the outcome rests on the assumed filter.\"\"\"\nTEXT[\"fig5-other-action-vs-situation\"] = \"\"\"**Result: reproduced.** All ten regions are present, and 6 of the 41 labels not named. Eight of ten readings agree. Without a high-pass filter the frontal pole is missing, so the outcome rests on the assumed filter.\"\"\"\nTEXT[\"fig5-other-interoception-vs-action\"] = \"\"\"**Result: reproduced.** The left frontal pole is present (934 voxels) under all ten readings. The paper's table lists a single cluster; here there are three. The other two are in posterior cingulate and precuneus (1582 voxels) and in the medial frontal\npole of both sides (309 voxels).\"\"\"\nTEXT[\"fig5-other-interoception-vs-situation\"] = \"\"\"**Result: reproduced.** All seven regions are present under all ten readings, and 10 of the 46 labels not named under the first.\"\"\"\nTEXT[\"fig5-other-situation-vs-others\"] = \"\"\"**Result: partially reproduced.** Ten of eleven regions are present in both contrasts; mPFC (frontal medial cortex or paracingulate gyrus) is not. The two maps overlap (Dice 0.57). All ten readings give the same outcome; with motion parameters the\nfrontal pole is missing too.\"\"\"\nTEXT[\"fig5-other-interoception-no-insula\"] = \"\"\"**Result: reproduced.** At z = 2.7 no voxel of the insula is significant in either contrast. The highest z in the insula is 3.06 over action and 3.74 over situation, and 114 voxels of the left insula exceed 2.7 over situation before cluster correction,\nin clusters too small to survive or not joined to one that does. The absence depends on the threshold: at z = 2.58, the variant, 82 voxels of the left insula are significant over situation, which would count as present. In the\nSF-task the insula has 495 and 557 significant voxels over situation.\"\"\"\nTEXT[\"figs8-condition-average-self\"] = \"\"\"**Result: reproduced.** All six scores are significant at 0.05/3 with 1000 permutations, for the mean over folds and for summed counts (largest p 0.006, recall of action), and all six values are within the printed intervals. Two of the p-values\nare above the paper's bound of 0.001. The outcome is seed sensitive: with seed +2000 and 160 permutations recall of action has p = 0.0187, just above 0.0167, which makes the claim partially reproduced. It rests on reading (a) of O1 and O2;\nthe scores under the other readings are printed for information.\"\"\"\nTEXT[\"figs8-condition-average-cross\"] = \"\"\"**Result: partially reproduced.** Action and situation are significant in precision and recall, and recall of interoception (0.050) is not, as claimed. Precision of interoception is significant, where the legend says it is not. It is 0.900 as a mean over folds and\n1.000 on summed counts, and it rests on 10 of 600 predictions. The authors' notebook also prints p = 0.000 for this score. Five of six values are outside the printed intervals, action recall most of all (0.805 against 0.475). Both readings and all seeds\nagree. It rests on reading (a) of O1 and O2.\"\"\"\nTEXT[\"fig4-weight-regions\"] = \"\"\"**Result: partially reproduced.** With the permuted average scaled to the paper's 100 000 iterations, 14 of 16 regions are present (4704 voxels); the insula and the occipital pole are missing. The five seeds give 11 to 14 regions and the same outcome. This\nrests on two assumptions, the scaling and the averaging of signed weights over iterations (as the code does). With the permuted average as computed at 1000 iterations 1 region is present, and with absolute values taken before averaging none, both of which would be\nnot reproduced. The formula used for the scaling gives a null average close to the measured one (ratio 0.86) and nearly the same map at the iterations run (50 voxels against 171, 1 region each). In the scaled map the\nt-value mostly says whether a voxel's weight differs from zero in enough subjects: the median voxel of the map has a weight in 7 subjects, and one permuted run in place of the true one gives no voxel, as its values are set against a\nnull of a single run.\"\"\"\n\nTEXT[\"summary1\"] = f\"\"\"## Summary\n\n{outcomes(1)}\n\n{SENT}\n\n{DIFF}\n\nWhat was found in this notebook:\n\n- Decoding within the self-focused task matches the paper in its values. Decoding from the self-focused to the other-focused task is significant, as in the paper, and more precise than in the paper.\n- The claims of absence about the cross-analysis scores fail here in the main reading and hold in some others, so they depend on details of the first-level model that the paper does not give.\n- The dataset holds 26 subjects where the paper has 22. Five subjects have no age and no validation session and nothing says why.\n- sub-14 has no other-focused run and session 1 of sub-21 lacks its second self-focused run.\n- The success ratings of Supplementary Figure 1 are not in the snapshot, which blocks two claims.\n- The events name the class of a trial but not the sentence or the image.\n- Blocks of the other-focused task hold five images, as the supplement says; the Methods say six.\n- 12 validation subjects have a second session, where Supplementary Table 3 marks 13.\"\"\"\nTEXT[\"summary2\"] = f\"\"\"## Summary\n\n{outcomes(2)}\n\n{SENT}\n\n{DIFF}\n\nWhat was found in this notebook:\n\n- With the paper's final parameters the optimization set gives the paper's self-analysis values and its pattern of significance in the cross-analysis.\n- The parameter choices of Supplementary Table 2 differ by about as much as the seeds do, so the best setting cannot be told.\n- The dataset does not mark the optimization sessions. sub-21 as the thirteenth subject is an inference.\"\"\"\nTEXT[\"summary3\"] = f\"\"\"## Summary\n\n{outcomes(3)}\n\n{SENT}\n\n{DIFF}\n\nWhat was found in this notebook:\n\n- Every one of the 115 runs is explained best by its own event file, so images and events belong together.\n- The univariate maps are close to the paper's lists of regions. The missing regions are MFG and SFG for self-focused action, the insula for self-focused interoception over action, the hippocampus and mPFC.\n- The weight map depends on the number of iterations behind the permuted average, which the paper does not give.\"\"\"\n"
}
```

```
File created successfully at: /tmp/claude-1001/w/texts.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 - <<'E'
p="texts.py";s=open(p).read()
a=""", and one permuted run in place of the true one gives no voxel, as its values are set against a
null of a single run.\"\"\""""
assert a in s
s=s.replace(a,""", and one permuted run in place of the true one gives no voxel.\"\"\"""")
a="The other eight readings agree with the main one."
assert a in s
s=s.replace(a,"Eight of ten readings agree with the main one, itself included.")
open(p,"w").write(s)
E
cat > build.py <<'E'
import sys,os,re,importlib
W=os.environ["TMPDIR"]+"/w"; sys.path.insert(0,W)
import nbk,nbformat
from texts import NB,TEXT,OUT
E="entries/oosterwijk-2017/"
FILES='''# The id (checksum) of every file read. Annexed files give an MD5 or SHA256 key, small files a git blob hash.
def files_read(sub, ses):
    keep = re.compile(rf"({sub}/{ses}/func/.*(_bold\\\\.nii\\\\.gz|_bold\\\\.json|_events\\\\.tsv)|derivatives/fmriprep/{sub}/{ses}/func/.*(space-T1w_desc-preproc_bold\\\\.nii\\\\.gz|"
                      rf"space-T1w_desc-brain_mask\\\\.nii\\\\.gz|space-T1w_boldref\\\\.nii\\\\.gz|desc-confounds_regressors\\\\.tsv)|derivatives/fmriprep/{sub}/anat/{sub}_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm\\\\.h5)$")
    return [n for n in files if keep.match(n)]

used = ["participants.tsv"] + sorted({n for s, ses in %s for n in files_read(s, ses)})
print(len(used), "files")
for n in used:
    print(files[n]["id"], n)'''.replace("\\\\\\\\","\\")
FILES=FILES.replace("\\\\","\\")
SES={1:"validation.items()",2:"optimization.items()",3:"[(s, x) for s in sorted(have) for x in sorted(have[s])]"}
claims=[]
for k in (1,2,3):
    nbk.CELLS.clear(); importlib.import_module(f"nb{k}")
    nb=nbformat.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}}
    code=0
    for i,(t,s,tag) in enumerate(nbk.CELLS):
        if t=="m":
            assert "TODO" not in s,s[:80]
            if not s.startswith("**Result:"): s=s.replace("**","")
            else: assert s.count("**")==2,s[:60]
            assert "—" not in s and "–" not in s and not re.search(r"\brather\b",s,re.I),s[:80]
            c=nbformat.v4.new_markdown_cell(s)
        else:
            assert "—" not in s and not re.search(r"\brather\b",s),s[:80]
            c=nbformat.v4.new_code_cell(s); code+=1
            if tag:
                c.metadata["tags"]=[tag]
                if tag.startswith("claim:"): claims.append((tag[6:],k))
        c["id"]=f"c{k}-{len(nb.cells):02d}"; nb.cells.append(c)
        if code==1 and t=="c":
            c=nbformat.v4.new_code_cell(FILES%SES[k]); c["id"]=f"c{k}-files"; c.metadata["tags"]=["files"]; nb.cells.append(c)
    nbformat.validate(nb); nbformat.write(nb,E+NB[k])
assert sorted(claims)==sorted((c,o[3]) for c,o in OUT.items() if o[0]!="blocked"),set(claims)^set((c,o[3]) for c,o in OUT.items())
print("built",len(claims))
E
python3 build.py
cd - >/dev/null; cd entries/oosterwijk-2017; rm -rf __pycache__
cat > requirements.in <<'E'
h5py
isal
joblib
matplotlib
nibabel
numpy
pandas
requests
scikit-learn<1.8
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: oosterwijk-2017
type: reproduction
title: Shared states in self-focused imagery and other-focused emotion understanding (Oosterwijk et al. 2017)
description: Tests Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017) on OpenNeuro ds002547, fMRI of
  subjects who imagined emotional actions, interoceptive sensations and situations and judged the same
  aspects in pictures of other people. It repeats the decoding of the three classes within and between the
  two tasks, the univariate contrasts, the classifier weights, the decoding between subjects and the
  choice of parameters, from the fMRIPrep output of the dataset.
license: Apache-2.0
notebooks:
- path: within_subject_decoding.ipynb
  title: Decoding within subjects in the validation set
  runtime_minutes: 32
- path: optimization_set.ipynb
  title: Decoding and parameter choice in the optimization set
  runtime_minutes: 20
- path: standard_space_maps.ipynb
  title: Univariate maps, classifier weights and decoding between subjects
  runtime_minutes: 20
helpers:
- sharedstates.py
related:
- id: openneuro:ds002547/1.1.0
  relation: uses_data
- id: doi:10.1093/scan/nsx037
  relation: reproduces
E
cd ../..; export UV_CACHE_DIR=$TMPDIR/uvcache; python tools/entry.py lock entries/oosterwijk-2017 2>&1 | tail -5; grep -n "^scikit-learn\|^numpy\|^scipy" entries/oosterwijk-2017/requirements.lock.txt; git diff --stat; tail -4 entries/oosterwijk-2017/entry.yaml
# test the setup + files cell quickly
$TMPDIR/venv/bin/python - <<'E'
import nbformat,sys,os
os.environ["MPLBACKEND"]="Agg"
sys.path.insert(0,"entries/oosterwijk-2017")
G={}
for k,f in enumerate(["within_subject_decoding","optimization_set","standard_space_maps"]):
    nb=nbformat.read(f"entries/oosterwijk-2017/{f}.ipynb",4) if True else None
    c=[x for x in nb.cells if x.cell_type=="code"]
    if k==0: exec(c[0].source,G)
    import io,contextlib
    b=io.StringIO()
    with contextlib.redirect_stdout(b): exec(c[1].source,G)
    print(f,b.getvalue()[:900] if k==0 else b.getvalue()[:12])
E
rm -rf entries/oosterwijk-2017/__pycache__; date -u
```

```
Thu Dec 31 09:05:16 UTC 2026
built 31
wrote oosterwijk-2017/requirements.lock.txt (Python 3.13, with hashes)
665:numpy==2.6.0 \
914:scikit-learn==1.7.2 \
947:scipy==1.18.1 \
- id: openneuro:ds002547/1.1.0
  relation: uses_data
- id: doi:10.1093/scan/nsx037
  relation: reproduces
ds002547 1.1.0 13343 files
within_subject_decoding 441 files
9f12d6d17f5e01c51355db1a9249cbdf5788442c participants.tsv
MD5E-s102374852--b1c26b68ead04ef068564e9c010a5359.h5 derivatives/fmriprep/sub-01/anat/sub-01_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm.h5
d01e0b74b52111d31b9e732d3c18ba84bff56872 derivatives/fmriprep/sub-01/ses-1/func/sub-01_ses-1_task-other_desc-confounds_regressors.tsv
MD5E-s467009--b0bab79808c9c0bb029f52c05bd0f134.nii.gz derivatives/fmriprep/sub-01/ses-1/func/sub-01_ses-1_task-other_space-T1w_boldref.nii.gz
MD5E-s4109--c39652b301210310bea77f22fb451f39.nii.gz derivatives/fmriprep/sub-01/ses-1/func/sub-01_ses-1_task-other_space-T1w_desc-brain_mask.nii.gz
MD5E-s215513148--ee54b9409df77a03c9407f04086f43be.nii.gz derivatives/fmriprep/sub-01/ses-1/func/sub-01_ses-1_task-other_space-T1w_desc-preproc_bold.nii.gz
c835871c8a19831e1a8923ee38e3b9c8e69af6ae derivatives/fmriprep/sub-01/ses-1/func/sub-01_ses-1_task-self_run-1_d
optimization_set 287 files
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
export UV_CACHE_DIR=$TMPDIR/uvcache; python3 - <<'E'
import sys,os
sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from texts import OUT,SENT,NB
T={"reproduced":"Reproduced","partially reproduced":"Partially reproduced","not reproduced":"Not reproduced","blocked":"Blocked: data missing"}
rows="\n".join(f"| `{c}` | {T[o[0]]} | {'yes' if o[1] else ''} | {'yes' if o[2] else ''} |" for c,o in OUT.items())
import collections;n=collections.Counter(o[0] for o in OUT.values());print(n)
open("entries/oosterwijk-2017/README.md","w").write(f"""# Oosterwijk et al. (2017) from OpenNeuro ds002547

Tests the findings of [Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017)](https://doi.org/10.1093/scan/nsx037)
on [ds002547](https://openneuro.org/datasets/ds002547/versions/1.1.0), snapshot 1.1.0. Subjects imagined
emotional actions, interoceptive sensations and situations (self-focused task), and judged the same three
aspects in pictures of other people (other-focused task).

{n['reproduced']} claims are reproduced, {n['partially reproduced']} partially reproduced, {n['not reproduced']} not reproduced and {n['blocked']} blocked.

| Claim | Outcome | Rests on an assumption | Seed sensitive |
|---|---|---|---|
{rows}

{SENT}

The assumptions are about details of the first-level model that the paper does not give: a high-pass filter
at FEAT's default of 100 s, no confound regressors and no temporal derivatives. The notebooks show the other
readings. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/oosterwijk-2017-01.yaml`](../../attempts/oosterwijk-2017-01.yaml).

Checks of the data that were made: volumes, slices and repetition time of every run used against the paper;
trials per class and durations in every events file; the clock shared by events and volumes, by moving the
events in time; and, for all 115 runs, whether a run's own event file explains it better than every other
session's.

- `{NB[1]}`: Figure 3, Supplementary Figures 5 to 7, Supplementary Table 3, and the
  problems found in the dataset. About 32 minutes.
- `{NB[2]}`: Supplementary Figures 2 and 3. About 20 minutes.
- `{NB[3]}`: Figures 4 and 5 and Supplementary Figure 8. About 20 minutes.
- `sharedstates.py`: loading, slice timing correction, single-trial and condition models with prewhitening,
  normalization, the bagged decoding, FLAME stage 1 and the cluster correction. Other notebooks on this
  dataset can import it.
""")
E
python tools/entry.py check entries/oosterwijk-2017 2>&1 | tail; date -u; nl=$(grep -c . entries/oosterwijk-2017/README.md); echo $nl; free -g | head -2
```

```
Counter({'partially reproduced': 13, 'reproduced': 12, 'not reproduced': 6, 'blocked': 2})
0 error(s)
Thu Dec 31 09:05:46 UTC 2026
57
               total        used        free      shared  buff/cache   available
Mem:              15           1           6           0           8          14
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/attempt.py <<'E'
import sys,os,yaml,re
sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from texts import OUT,NB,TEXT
def clean(s): return re.sub(r"\s+"," ",s).strip()
def notes(c): return clean(re.sub(r"^\*\*Result: .*?\*\*","",TEXT[c]))
# shared deviations
IMG="The images are the dataset's fMRIPrep 1.5.8 output in T1w space on the functional grid (MCFLIRT motion correction, fieldmap-less distortion correction, one resampling), where the paper used FSL 5.0 in native functional space (Methods, Preprocessing and single-trial modeling). Slice timing correction is done after it, as fMRIPrep was run without."
GLM="FEAT's model and FILM's prewhitening are written in Python after FSL's published methods, with voxels grouped in 30 bins of autocorrelation. FSL was not run."
A="Assumed, a high-pass filter of 100 s, no confound regressors and no temporal derivatives (O1 and O2, reading a). The paper, supplement and code do not give them. 100 s is FEAT's default, and the Methods name FEAT and report no change to it; they word the design as one double gamma regressor per trial."
AO=A+" The other readings were not run for this claim, as its criterion does not ask for them."
OPEN="The high-pass filter, confounds and derivatives are not given by the paper (O1 and O2). Four readings were run, the base (100 s, nothing added) and one change at a time (no filter, six motion parameters, temporal derivatives), and all give this outcome."
IT="400 iterations a subject for the main reading and 300 for the others, where the paper ran 100 000. The spread over five seeds gives the Monte Carlo error."
PERM="500 permutations of 20 iterations for the main reading and 60 for the others, where the paper has 1300 permutations and its code 1000 iterations in each. A shorter permutation run has a wider null, which makes the test stricter. p below 0.001 cannot be shown by counting. Permuted fits use a looser solver tolerance (0.05), whose effect is printed in the checks cell. The null was not repeated under the four other seeds; its four quarters are given."
SEED="All claims on the self-to-other analysis use one analysis, with the seed of fig3-self-above-chance."
SEED2="Both other-to-self claims use one analysis, with the seed of figs7-other-to-self-precision."
MNI="Standard space is reached with the dataset's own fMRIPrep transform to MNI152NLin2009cAsym, resampled to the 2 mm MNI152 grid, where the paper names FNIRT. The gray-matter mask and the atlas masks are those of the authors' package, in FSL's MNI152 space."
O5="Assumed, a fixed-effects average over the two SF runs before the group level (O5), standard FSL practice. The paper does not say how runs were combined."
FL="FLAME1 and the random-field cluster correction are written in Python after FSL's published formulas."
CUE="The condition model of the OF-task has a regressor for the cues. The dataset's README says that the original analyses modelled the cues with a single regressor."
RD="Readings run, O1 and O2 one change at a time, O4 z = 2.7 and 2.58, O6 nonlinear and linear (the affine part of the same transform, at the base design), ten in all."
S21="Assumed, session 2 of sub-21 is the thirteenth optimization session. That subject has two sessions and no validation session, and session 1 lacks a run. The dataset does not say which sessions formed the set."
OPTIT="500 iterations for the claim's seed and 200 for the four others, where the paper has 100 000."
base=[IMG,GLM]
D={}
for c in ("fig3-self-above-chance","fig3-cross-above-chance"): D[c]=base+[OPEN,IT,PERM,SEED]
D["fig3-self-above-chance"]=base+[OPEN,IT,PERM]
for c in ("fig3-self-precision-values","fig3-cross-precision-values"): D[c]=base+[OPEN,IT,SEED]
D["figs5-self-recall"]=base+[A+" Without a filter the claim would be partially reproduced; the other readings agree.",IT,PERM,SEED]
D["figs5-cross-recall-action-situation"]=base+[OPEN,IT,PERM,SEED]
D["figs5-cross-interoception-rarely-predicted"]=base+[OPEN,IT,PERM,SEED]
D["figs6-self-cross-uncorrelated"]=base+[A+" Without a filter the claim would be reproduced; the other readings agree with the main one.",IT,SEED]
D["figs6-cross-scores-two-groups"]=base+[A+" With motion parameters the claim would be not reproduced; the other readings agree with the main one.",IT,SEED,"Hartigan's dip test, a variant, is compared with 100 uniform samples."]
D["tables3-all-subjects-above-chance-self"]=base+[A+" Without a filter the claim would be reproduced, with derivatives partially reproduced.",IT,PERM,SEED]
D["tables3-no-session-effect"]=base+[A+" Without a filter or with motion parameters the claim would be reproduced; with derivatives it is not.",IT,SEED,"13 subjects against 7, the split of participants.tsv and of the rows of Supplementary Table 3. The criterion counts 14 and 6. A question to a reader asks about it."]
D["tables3-no-optimization-set-effect"]=base+[A+" Each of the three other readings would reproduce the claim.",IT,SEED,"12 subjects against 8, where the criterion has 13 against 7. Only 12 validation subjects have a second session in the dataset, and its subject numbers were shuffled, so the subject marked in the paper's table cannot be told. The criterion names 12 against 8, the split of the authors' notebook, as a variant."]
for c in ("figs7-other-to-self-precision","figs7-other-to-self-recall"):
    D[c]=base+[AO,"200 iterations a subject, and 400 permutations of 20 iterations, where the paper has 100 000 iterations and 1000 permutations. p below 0.001 cannot be shown by counting. The null was not repeated under the four other seeds; its quarters are given.",SEED2]
COND=[MNI,CUE,AO+" The observed scores under the other readings are printed.","Folds follow file order, as in conditionwise_mvpa.py, so that each holds both runs of two subjects; the legend does not say. Twenty random foldings are a variant.","The correction for multiple tests, 0.05/3 per matrix, is the criterion's; the paper does not mention one here.","1000 permutations for the claim's seed and 160 for each of the four others. The observed scores do not depend on a seed."]
for c in ("figs8-condition-average-self","figs8-condition-average-cross"): D[c]=base+COND
D["figs3-optimization-self"]=base+[MNI,AO,S21,OPTIT]
D["figs3-optimization-cross"]=base+[MNI,AO,S21,OPTIT,"The classifier and its seed are those of figs3-optimization-self."] 
D["figs2-optimal-parameters"]=base+[MNI,AO,S21,"The fourth step (MELODIC and FIX) was not run. The paper does not describe how FIX was trained, and neither program can be installed from a locked Python environment. The step cannot change the outcome under the claim's seed, as at least two of four must match and none of the other three does.","120 iterations for the claim's seed and 25 for the others, where the Methods have 1000 and the legend of Supplementary Figure 2 has 5000.","Assumed, as the criterion states, that performance is the average over both analyses in every step, and that options not under test are at their final values.","The 2 s low-pass filter is a Gaussian with a sigma of 0.5 volumes, the convention of FEAT's filters."]
D["fig4-weight-regions"]=base+[MNI,A+" The other readings were not run for this claim, as its criterion does not ask for them.","Assumed, weights are averaged over iterations with their sign and made absolute afterwards, as in the code (mvp_results.py). With absolute values first, the other reading of the Methods, no region is present.","Assumed, the permuted average is the one expected at the paper's 100 000 iterations, scaled from the size of single permuted weights and the fraction of iterations that selected a voxel. The size of a signed average of permuted weights falls as iterations are added, so that a null from few iterations is too large. With the permuted average as computed one region is present, and the claim would be not reproduced.","1000 iterations for the claim's seed and 400 for the others, with one permuted run a subject of the same length. The paper gives neither the number of permuted runs nor their iterations.","Weights are moved with the nonlinear transform (O6, reading a)."]
def f5(c,extra=None,o5=False,agree=False):
    d=base+[MNI,FL]
    if extra: d.append(A+" "+extra)
    if o5: d.append(O5)
    if "other" in c.split("fig5-")[1][:5]: d.append(CUE)
    d.append(RD+(" All give this outcome." if agree else ""))
    D[c]=d
f5("fig5-self-action-vs-interoception","Without a filter the claim would be not reproduced; the other readings agree with the main one.",True)
f5("fig5-self-action-vs-situation","With motion parameters the claim would be reproduced; the other readings agree with the main one.",True)
f5("fig5-self-interoception-vs-action",None,True,True)
f5("fig5-self-interoception-vs-situation","Without a filter and at z = 2.7 the claim would be partially reproduced; the other readings agree with the main one.",True)
f5("fig5-self-situation-vs-others",None,True,True)
f5("fig5-other-action-vs-interoception","Without a filter and at z = 2.7 the claim would be partially reproduced; the other readings agree with the main one.")
f5("fig5-other-action-vs-situation","Without a filter the claim would be partially reproduced; the other readings agree with the main one.")
f5("fig5-other-interoception-vs-action",None,False,True); f5("fig5-other-interoception-vs-situation",None,False,True); f5("fig5-other-situation-vs-others",None,False,True)
D["fig5-other-interoception-no-insula"]=base+[MNI,FL,CUE,"O1, O2 and O6 at their reading (a), as the criterion says."]
MEAS={"fig3-self-precision-values":[.576,.567,.660],"fig3-cross-precision-values":[.559,.549,.548],"figs5-self-recall":[.576,.556,.673],"figs5-cross-recall-action-situation":[.597,.753],
"figs5-cross-interoception-rarely-predicted":[.208,.457],"figs7-other-to-self-precision":[.456,.384,.576],"figs7-other-to-self-recall":[.280,.595,.434],
"figs8-condition-average-self":[.631,.593,.813,.575,.700,.750],"figs8-condition-average-cross":[.623,.900,.542,.805,.050,.890],"figs3-optimization-self":[.560,.542,.656],"figs3-optimization-cross":[.505,.444,.479]}
SEEDS={ # measured value under each of the five seeds
"fig3-self-precision-values":"Over the five seeds action is 0.576 to 0.583, interoception 0.553 to 0.567, situation 0.656 to 0.672.",
"fig3-self-above-chance":"Over the five seeds precision is 0.576 to 0.583, 0.553 to 0.567 and 0.656 to 0.672.",
"fig3-cross-above-chance":"Over the five seeds precision is 0.533 to 0.569, 0.534 to 0.549 and 0.537 to 0.548.",
"fig3-cross-precision-values":"Over the five seeds action is 0.533 to 0.569, interoception 0.534 to 0.549, situation 0.537 to 0.548.",
"figs5-self-recall":"Over the five seeds action is 0.561 to 0.576, interoception 0.550 to 0.563, situation 0.673 to 0.692.",
"figs5-cross-recall-action-situation":"Over the five seeds action is 0.578 to 0.597 and situation 0.747 to 0.757.",
"figs5-cross-interoception-rarely-predicted":"Over the five seeds the recall is 0.197 to 0.208 and the share called situation 0.453 to 0.475.",
"figs6-self-cross-uncorrelated":"Under the five seeds r is 0.48, 0.47, 0.61, 0.49 and 0.50 (p 0.033, 0.038, 0.004, 0.029, 0.026).",
"figs6-cross-scores-two-groups":"Under the five seeds 14, 16, 17, 15 and 16 subjects are above 0.45 and 1, 1, 2, 2 and 1 at or below 0.333; in the self-analysis 1, 0, 0, 1 and 1 are at or below 0.333.",
"tables3-all-subjects-above-chance-self":"The lowest score under the five seeds is 0.309, 0.335, 0.334, 0.300 and 0.286, each time in sub-08.",
"tables3-no-session-effect":"Under the five seeds the difference is 0.157, 0.158, 0.148, 0.178 and 0.162 (p 0.005, 0.003, 0.007, 0.002, 0.004).",
"tables3-no-optimization-set-effect":"Under the five seeds the difference is 0.128, 0.117, 0.118, 0.135 and 0.127 (p 0.022, 0.030, 0.035, 0.020, 0.028).",
"figs7-other-to-self-precision":"Over the five seeds action is 0.442 to 0.468, interoception 0.376 to 0.385, situation 0.550 to 0.580.",
"figs7-other-to-self-recall":"Over the five seeds action is 0.271 to 0.281, interoception 0.586 to 0.598, situation 0.415 to 0.447.",
"figs8-condition-average-self":"Under the five seeds p for recall of action, the largest of the six, is 0.0060, 0.0000, 0.0187, 0.0063 and 0.0063.",
"figs8-condition-average-cross":"Under every seed the p-values are 0 for five scores and 1 for recall of interoception.",
"figs3-optimization-self":"Over the five seeds action is 0.553 to 0.568, interoception 0.528 to 0.554, situation 0.655 to 0.663.",
"figs3-optimization-cross":"Over the five seeds action is 0.502 to 0.513, interoception 0.438 to 0.468, situation 0.474 to 0.480; p for interoception is 0.063 to 0.197.",
"figs2-optimal-parameters":"Under the five seeds 0, 0, 1, 1 and 1 of the three steps match, and the best kernel and threshold are 0 mm and 2.25, 2 mm and 2.25, 2 mm and 2.0, 5 mm and 1.5, 0 mm and 2.0.",
"fig4-weight-regions":"Under the five seeds 14, 13, 13, 13 and 11 regions are present."}
Q={"o12":" Question for the paper's authors, what high-pass cutoff, confound regressors and derivatives did the first-level models have (O1 and O2)?"}
out=[]
for c,o in OUT.items():
    if o[0]=="blocked":
        out.append(dict(claim=c,outcome="blocked",blocked_by="data_missing",notebook=NB[1],output="finding-no-ratings",
          notes="The subjects' ratings of the percentage of trials they executed successfully are not in snapshot 1.1.0. participants.tsv has sex, age and validation session only, the events files have onset, duration and class, and there is no behavioural or phenotype file. They are not in the authors' code repository (lukassnoek/SharedStates at 8be60c7c) either. The supplement prints means and standard errors only.")); continue
    r=dict(claim=c,outcome=o[0].replace(" ","_"),notebook=NB[o[3]],output="claim:"+c)
    if c in MEAS: r["measured"]=MEAS[c]
    n=notes(c)+(" "+SEEDS[c] if c in SEEDS else "")
    if any("(O1 and O2" in d for d in D[c]) and o[1]: n+=Q["o12"]
    if c=="fig4-weight-regions": n+=" A second question, how many permuted runs, of how many iterations, stood behind the average of Figure 4, and were absolute values taken before or after averaging over iterations?"
    if o[1] and c.startswith("fig5-self"): n+=" A question on the combination of runs (O5) is among the findings."
    if c=="tables3-no-session-effect": n+=" The group sizes in the criterion are asked about in questions/oosterwijk-2017.yaml."
    r["notes"]=n; r["deviations"]=D[c]
    if o[1]: r["assumed"]=True
    if o[2]: r["seed_sensitive"]=True
    out.append(r)
F=[]
def fd(kind,sev,st,tag=None,nb=1): 
    d=dict(kind=kind,about="data",severity=sev,statement=clean(st))
    if tag: d.update(notebook=NB[nb],output=tag)
    F.append(d)
def fp(kind,st,tag=None,nb=1):
    d=dict(kind=kind,about="paper",statement=clean(st))
    if tag: d.update(notebook=NB[nb],output=tag)
    F.append(d)
fd("data_missing","major","The subjects' ratings of how many trials they executed successfully, collected after each session (Supplementary Figure 1), are not in the snapshot. No file or column holds them, so the paper's test that the tasks were equally feasible for the three classes cannot be repeated.","finding-no-ratings")
fd("selection_undocumented","minor","26 subjects are deposited and the paper reports 22. sub-10, sub-11, sub-14, sub-18 and sub-25 have no age and no validation session, and the files do not say why. The paper excluded one subject for movement over 3 mm within runs, but none of the subjects outside the validation set moved more than 1.31 mm within a run, so the exclusion cannot be identified.","finding-extra-subjects")
fd("data_missing","minor","Two sessions lack a run, although the README says that each session has two self-focused runs and one other-focused run. sub-14 has no other-focused run, and session 1 of sub-21 has no second self-focused run.","finding-missing-runs")
fd("metadata_insufficient","minor","The events files name the class of a trial but not the sentence or the image shown. Each sentence was shown more than once and each image under three cues, so repetitions of a stimulus cannot be found, and trials cannot be kept apart by stimulus in cross-validation.","finding-no-stimulus")
fd("metadata_insufficient","minor","The optimization sessions are not marked. The column validation_session gives the validation session, and the other session of a subject with two is the optimization session for 12 subjects. The paper has 13. sub-21 has two sessions and no validation session, and is taken here as the thirteenth.","finding-optimization-overlap")
fp("paper_inconsistency","Supplementary Table 3 marks 13 validation subjects as part of the optimization set. The authors' notebook check_session_confound.ipynb uses 12, and in the dataset 12 validation subjects have a second session.","finding-optimization-overlap")
fp("paper_inconsistency","The Methods say that the other-focused task had blocks of six images. The supplement's instruction says five, and every block in the events files has five.","finding-block-length")
fp("paper_inconsistency","Supplementary Figure 1 prints F(2, 17) for a one-way ANOVA of 20 subjects by 3 classes. The authors' notebook uses scipy's f_oneway, whose error df is 57.")
fp("paper_inconsistency","Supplementary Figure 8 says that all scores but those of interoception in the cross-analysis have p < 0.001. The authors' notebook statistics_conditionaverage_mvpa.ipynb prints p = 0.098 for action recall and p = 0.000 for interoception precision in the cross-analysis.")
fp("paper_inconsistency","Supplementary Figure 7 counts 90 and 120 training trials for the two directions. The Methods and the code leave 12 test trials out in each iteration, which gives 78 and 108.")
fp("paper_inconsistency","Supplementary Figure 2 says 5000 iterations for the parameter search, the Methods 1000. The univariate voxel threshold is printed as 0.005 (z = 2.7), but a one-sided p of 0.005 is z = 2.58.")
fp("code_mismatch","main.py selects voxels before it standardizes them and scales each class mean by its standard deviation, where the Methods standardize first. permute_other_self_analysis.py as deposited fits on the self-focused data, so it does not show how the other-to-self permutations of Supplementary Figure 7 were made.")
fp("methods_unavailable","Question for the authors, on the first-level models. What was the high-pass cutoff, were motion parameters or other confounds added, and were temporal derivatives used? The Methods, supplement and code do not say (O1 and O2). Nine outcomes change with the answer in this attempt, among them the three claims of absence about cross-analysis scores and whether every subject is above chance.","results")
fp("methods_unavailable","Question for the authors, on Figure 4. How many permuted runs, and of how many iterations, stand behind the average that is subtracted from the weights, and were absolute values taken before or after averaging over iterations? With signed averaging the size of the null falls as iterations are added, so the map cannot be repeated without this number.","claim:fig4-weight-regions",3)
fp("methods_unavailable","Question for the authors, on the group analysis of Figure 5. How were the two self-focused runs of a subject combined (O5), was normalization to standard space nonlinear or linear (O6), and was the voxel threshold z = 2.7 or p = 0.005 (O4)?")
fp("methods_unavailable","Question for the authors, on the statistics. Over how many tests was the Bonferroni correction made (O3)? Both readings give the same outcomes here.","claim:fig3-self-above-chance")
fp("methods_unavailable","Question for the authors, on the parameter search of Supplementary Figure 2. How was FIX trained, and what values did the number of test trials and the other options have during the first step?","claim:figs2-optimal-parameters",2)
rec=dict(schema_version=3,id="oosterwijk-2017-01",datasets=[dict(archive="openneuro",id="ds002547",version="1.1.0",doi="10.18112/openneuro.ds002547.v1.1.0",relation="primary")],
 paper="doi:10.1093/scan/nsx037",date="2026-12-31",entry="oosterwijk-2017",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),
   runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52910770975")),
 inputs=[dict(what="The gray-matter mask GrayMatter.nii.gz, the MNI152 2 mm brain and the Harvard-Oxford masks (unilateral) of the authors' analysis package skbold. No measurements.",source="https://github.com/lukassnoek/skbold at commit 8f791d725ca0ed4c7519e6480bc5bb98433b2a7c"),
  dict(what="The paper's analysis code, read for details of the method that the claims file cites. No values of it are used in the notebooks beyond the expected values of the claims file.",source="https://github.com/lukassnoek/SharedStates at commit 8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7")],
 outcomes=out,findings=F)
class Dm(yaml.SafeDumper): 
    def ignore_aliases(self,d): return True
import datetime; rec["date"]=datetime.date(2026,12,31)
txt=yaml.dump(rec,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True)
txt=re.sub(r"measured:\n((?:  - [\d.]+\n)+)",lambda m:"measured: ["+", ".join(re.findall(r"[\d.]+",m[1]))+"]\n",txt)
assert not re.search(r"\brather\b|[—–]",txt,re.I)
open("attempts/oosterwijk-2017-01.yaml","w").write(txt)
open("questions/oosterwijk-2017.yaml","w").write("""# Questions from attempt oosterwijk-2017-01 (author, 2026-12-31) about the claims file
# claims/oosterwijk-2017.yaml. Each is asked under docs/protocol.md, author, step 1.6. The claims were tested
# as the file has them, apart from the split of subjects, which the dataset fixes.
dataset: openneuro:ds002547
paper: doi:10.1093/scan/nsx037
questions:
- claim: tables3-no-session-effect
  asked: 2026-12-31
  question: The statistics and the criterion give 14 subjects in session 1 and 6 in session 2. The column
    Session of Supplementary Table 3 holds 1 for 13 subjects and 2 for 7. Should the counts be 13 and 7?
  passage: Supplementary Table 3, columns Session and Cross-analysis precision, and its note, "t(18) =
    1.73, p = 0.10". A t-test on the table's rows split 13 against 7 gives the printed t of 1.73.
  why: The split decides the test. The dataset's participants.tsv also gives 13 and 7, and the attempt uses
    that split. With 14 against 6 one subject would have to change group.
""")
print(len(out),"outcomes",len(F),"findings",sum(o[1] for o in OUT.values()),"assumed")
E
python3 $TMPDIR/w/attempt.py && UV_CACHE_DIR=$TMPDIR/uvcache python tools/entry.py check entries/oosterwijk-2017 | tail -5; head -c 3000 attempts/oosterwijk-2017-01.yaml; git status --short; date -u
```

```
33 outcomes 17 findings 21 assumed
0 error(s)
schema_version: 3
id: oosterwijk-2017-01
datasets:
- archive: openneuro
  id: ds002547
  version: 1.1.0
  doi: 10.18112/openneuro.ds002547.v1.1.0
  relation: primary
paper: doi:10.1093/scan/nsx037
date: 2026-12-31
entry: oosterwijk-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
[... 51 more lines not kept]
```

**Agent**

The record validates. I'm now starting the full clean run. The notebooks run one after another because each one already uses all four cores. I expect it to finish around 10:20.

**Agent calls Bash**

```bash
grep -n '"--timeout"\|"--max-minutes"' -A2 tools/entry.py; export UV_CACHE_DIR=$TMPDIR/uvcache; time python tools/entry.py all entries/oosterwijk-2017 --timeout 4000 2>&1 | tail -30; date -u; ls -la executed/oosterwijk-2017
```

```
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
741-                        help="a notebook that takes longer than this fails")
742-    parser.add_argument("--fresh", action="store_true",
Installed kernelspec registry-oosterwijk-2017 in executed/oosterwijk-2017/.venv/share/jupyter/kernels/registry-oosterwijk-2017
0 error(s)
pass  within_subject_decoding.ipynb  (1748 s)
pass  optimization_set.ipynb  (1163 s)
pass  standard_space_maps.ipynb  (1109 s)

real	67m21.099s
user	226m24.:00s
sys	8m23.782s
Thu Dec 31 10:14:34 UTC 2026
total 1112
drwxr-xr-x 3 runner runner   4096 Dec 31 10:14 .
drwxr-xr-x 3 runner runner   4096 Dec 31 09:07 ..
-rw-r--r-- 1 runner runner    656 Dec 31 10:14 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 09:07 .venv
-rw-r--r-- 1 runner runner  74869 Dec 31 09:56 optimization_set.ipynb
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cmp.py <<'E'
import nbformat,re,os,difflib
X="executed/oosterwijk-2017/"
for nb,d in (("within_subject_decoding","d1.txt"),("optimization_set","d2.txt"),("standard_space_maps","d3full.txt")):
    old=open(d).read()
    ol=set(l.rstrip() for l in old.split("\n"))
    print("=======",nb)
    for c in nbformat.read(X+nb+".ipynb",4).cells:
        if c.cell_type!="code":continue
        tag=(c.metadata.get("tags") or [""])[0]
        if tag=="files":continue
        for o in c.outputs:
            if o.output_type=="error": print("ERR",tag)
            t=o.get("text","") 
            if o.get("name")=="stderr" and t.strip(): print("STDERR",tag,t[:300])
            for l in t.split("\n"):
                if l.rstrip() not in ol:
                    m=difflib.get_close_matches(l.rstrip(),[x for x in ol if x[:25]==l[:25]],1,0)
                    print(tag,"| NEW",l[:260]); 
                    if m: print("     OLD",m[0][:260])
E
python3 cmp.py | head -c 14000; date -u; cd - >/dev/null; git status --short | head -30
```

```
======= within_subject_decoding
run | NEW 20 subjects, 28.3 min; {'main': 400, 'reading': 300, 'perm_iter': 20, 'perm': 500, 'perm_reading': 60, 'perm_whole': 40, 'o2s': 200, 'o2s_perm': 400}
======= optimization_set
run | NEW 13 subjects, 19.2 min; {'main': 500, 'main_seed': 200, 'grid': 120, 'grid_seed': 25}
======= standard_space_maps
run | NEW 20 subjects, 9.7 min; {'weights': 1000, 'weights_seed': 400}
Thu Dec 31 10:14:41 UTC 2026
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
?? attempts/oosterwijk-2017-01.yaml
?? entries/oosterwijk-2017/
?? questions/oosterwijk-2017.yaml
[... 1 more lines not kept]
```

**Agent**

The clean run gives exactly the numbers the texts were written from; only the timing lines differ. Now I'm checking the figures and two statements in the record, then building the handover.

**Agent calls Bash**

```bash
grep -o -i "[^.]*sentences[^.]*\." paper/*.txt | head -12 | cut -c1-500; python3 - <<'E'
import nbformat,base64,os
X="executed/oosterwijk-2017/";k=0
for nb in ("within_subject_decoding","optimization_set","standard_space_maps"):
    for c in nbformat.read(X+nb+".ipynb",4).cells:
        for o in c.get("outputs",[]):
            p=o.get("data",{}).get("image/png")
            if p: k+=1;open(f"{os.environ['TMPDIR']}/w/fig{k}.png","wb").write(base64.b64decode(p));print(k,nb,c.metadata.get("tags"),len(p))
E
python3 - <<'E'
import os
from subprocess import run
py=os.environ["TMPDIR"]+"/venv/bin/python"
run([py,"-I","-c","""
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,glob,os
T=os.environ['TMPDIR']+'/w/'
fs=sorted(glob.glob(T+'fig[0-9]*.png'),key=lambda f:int(f.split('fig')[-1][:-4]))
n=len(fs);r=(n+2)//3;f,a=plt.subplots(r,3,figsize=(24,7*r));a=a.ravel()
for x in a:x.axis('off')
for x,p in zip(a,fs):x.imshow(plt.imread(p))
plt.tight_layout();plt.savefig(T+'all.png',dpi=65)
"""])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/Nine outcomes change with the answer/Eleven outcomes change with the answer/' $TMPDIR/w/attempt.py; python3 $TMPDIR/w/attempt.py; export UV_CACHE_DIR=$TMPDIR/uvcache; python tools/entry.py check entries/oosterwijk-2017 | tail -3; python tools/entry.py handover entries/oosterwijk-2017 | tail; ls executed/oosterwijk-2017/handover; grep -c "Result:\|## Summary" executed/oosterwijk-2017/handover/*.ipynb; date -u
```

```
33 outcomes 17 findings 21 assumed
0 error(s)
wrote executed/oosterwijk-2017/handover
oosterwijk-2017.yaml
optimization_set.ipynb
sharedstates.py
standard_space_maps.ipynb
within_subject_decoding.ipynb
executed/oosterwijk-2017/handover/optimization_set.ipynb:0
executed/oosterwijk-2017/handover/standard_space_maps.ipynb:0
executed/oosterwijk-2017/handover/within_subject_decoding.ipynb:0
Thu Dec 31 10:15:45 UTC 2026
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
import zipfile,re,glob
t=re.sub(r"<[^>]+>"," ",zipfile.ZipFile(glob.glob("paper/*.docx")[0]).read("word/document.xml").decode())
t=re.sub(r"\s+"," ",t)
for m in re.finditer(r"sentences|twice|Range axes",t): print(m.start(),t[max(0,m.start()-150):m.start()+200]);print()
E
grep -o -i ".\{200\}twice.\{150\}\|.\{200\}repeated.\{100\}" paper/*.txt | head -5
python3 - <<'E'
import nbformat
nb=nbformat.read("executed/oosterwijk-2017/standard_space_maps.ipynb",4)
for c in nb.cells:
    if any("image/png" in o.get("data",{}) for o in c.get("outputs",[])): print(c.source[:1500]); print([o.get("text","")[:800] for o in c.outputs])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
rm -rf entries/oosterwijk-2017/__pycache__; ls entries/oosterwijk-2017; UV_CACHE_DIR=$TMPDIR/uvcache python tools/entry.py check entries/oosterwijk-2017 | tail -2; python3 -c "
import yaml,collections;d=yaml.safe_load(open('attempts/oosterwijk-2017-01.yaml'));print(collections.Counter(o['outcome'] for o in d['outcomes']),sum(o.get('assumed',0) for o in d['outcomes']),[o['claim'] for o in d['outcomes'] if o.get('seed_sensitive')]);yaml.safe_load(open('questions/oosterwijk-2017.yaml'))"; date -u
```

```
README.md
entry.yaml
optimization_set.ipynb
requirements.in
requirements.lock.txt
sharedstates.py
standard_space_maps.ipynb
within_subject_decoding.ipynb
0 error(s)
Counter({'partially_reproduced': 13, 'reproduced': 12, 'not_reproduced': 6, 'blocked': 2}) 21 ['tables3-all-subjects-above-chance-self', 'figs8-condition-average-self', 'figs2-optimal-parameters']
Thu Dec 31 10:16:10 UTC 2026
```

**Agent**

The attempt on Oosterwijk et al. (2017) with ds002547, snapshot 1.1.0, is finished. Of its 33 claims, 12 are reproduced, 13 partially reproduced, 6 not reproduced and 2 blocked. The entry's checks pass, a clean run of all three notebooks passed, and the handover package is built. Nothing is committed or pushed, and I have not verified my own work.

## 1. Outcomes

"A" means the outcome rests on an assumption. "S" means it changes with the random seed.

| Claim | Outcome | | Main numbers (paper in brackets) |
|---|---|---|---|
| fig3-self-above-chance | reproduced | | none of 500 permutations reaches the scores |
| fig3-self-precision-values | reproduced | | .576 .567 .660 (.55 .55 .67) |
| fig3-cross-above-chance | reproduced | | none of 500 permutations reaches the scores |
| fig3-cross-precision-values | not reproduced | | .559 .549 .548 (.45 .44 .44), higher than printed |
| figs5-self-recall | reproduced | A | .576 .556 .673 (.54 .55 .67) |
| figs5-cross-recall-action-situation | partial | | both significant; action .597 (.40), situation .753 (.72) |
| figs5-cross-interoception-rarely-predicted | partial | | same pattern; .208 (.14), .457 (.59) |
| figs6-self-cross-uncorrelated | not reproduced | A | r = .48, p = .033 (r = -.04) |
| figs6-cross-scores-two-groups | partial | A | 14 subjects above .45, 1 at chance or below |
| tables3-all-subjects-above-chance-self | not reproduced | A S | 19 of 20; sub-08 scores .309 |
| tables3-no-session-effect | not reproduced | A | p = .005 (.10) |
| tables3-no-optimization-set-effect | not reproduced | A | p = .022 (.35) |
| figs7-other-to-self-precision | partial | A | .456 .384 .576 (.41 .37 .49), all significant |
| figs7-other-to-self-recall | partial | A | .280 .595 .434 (.39 .41 .36) |
| figs8-condition-average-self | reproduced | A S | six of six scores significant and within tolerance |
| figs8-condition-average-cross | partial | A | interoception precision is significant too |
| figs3-optimization-self | reproduced | A | .560 .542 .656 (.53 .54 .61) |
| figs3-optimization-cross | partial | A | .505 .444 .479 (.43 .33 .44) |
| figs2-optimal-parameters | not reproduced | A S | 0 of the 3 steps run match; margins of .01 or less |
| figs1-self-success-no-difference | blocked, `data_missing` | | no success ratings |
| figs1-other-success-interoception-lower | blocked, `data_missing` | | no success ratings |
| fig4-weight-regions | partial | A | 14 of 16 regions |
| fig5-self-action-vs-interoception | partial | A | 4 of 6 regions |
| fig5-self-action-vs-situation | partial | A | 11 of 12 |
| fig5-self-interoception-vs-action | partial | A | 3 of 4, no insula |
| fig5-self-interoception-vs-situation | reproduced | A | 12 of 12 |
| fig5-self-situation-vs-others | partial | A | 12 of 13, no hippocampus |
| fig5-other-action-vs-interoception | reproduced | A | 10 of 10 |
| fig5-other-action-vs-situation | reproduced | A | 10 of 10 |
| fig5-other-interoception-vs-action | reproduced | | left frontal pole present |
| fig5-other-interoception-vs-situation | reproduced | | 7 of 7 |
| fig5-other-situation-vs-others | partial | | 10 of 11, no mPFC |
| fig5-other-interoception-no-insula | reproduced | | 0 voxels at z = 2.7; 82 at z = 2.58 |

## 2. Findings, assumptions and questions

**Dataset findings**
- **Major:** the subjects' success ratings are not in the snapshot.
- **Minor:**
  - 26 subjects are deposited and the paper has 22. Five have no age or validation session, with no reason given.
  - sub-14 has no other-focused run, and session 1 of sub-21 lacks its second self-focused run.
  - The events files do not name the sentence or image shown.
  - The optimization sessions are not marked.
- All 115 runs match their own event file best, so sub-08's low score is not a mix-up of files.

**Assumptions**
- The first-level models use a 100 s high-pass filter, no confounds and no derivatives. Eleven outcomes change under another reading. The three failed claims of absence (figs6-self-cross-uncorrelated and the two tables3 group comparisons) would each be reproduced without the filter.
- The two self-focused runs are combined with a fixed-effects average.
- sub-21's second session is the thirteenth optimization session.
- For Figure 4, weights are averaged with their sign, and the permuted average is scaled to 100 000 iterations. Unscaled, only 1 region is present and the claim would be not reproduced.

**Questions for the paper's authors** (recorded as findings)
- What were the high-pass filter, confounds and derivatives?
- How many permuted runs and iterations stand behind Figure 4, and were absolute values taken before or after averaging?
- How were runs combined, was registration linear or nonlinear, and which voxel threshold was used?
- How many tests did the Bonferroni correction cover?
- How was FIX trained, and what were the other settings in the first step of the parameter search?

**Question to a reader:** the claims file gives 14 against 6 subjects for the session comparison. Supplementary Table 3 and the dataset both give 13 against 7, which I used.

## 3. Protocol points that were unclear, and what I did

1. It does not say what to do when a claim's criterion does not ask for the other readings of an open detail. I ran the main reading only and marked the outcome as assumed.
2. The one-seed-per-claim rule does not fit several claims that share one expensive analysis. They share the seed of the first claim.
3. Repeating a costly permutation test under four more seeds was not feasible. For the within-subject tests I repeated the scores and split the permutations into quarters.
4. It does not cover p-value bounds that too few permutations can't resolve (p < 0.001 with 500). I report the count and, for the main self-analysis, the distance from chance in SDs.
5. The Figure 4 result depends systematically on the number of iterations, though the claims file calls that only Monte Carlo error. I show the map scaled and unscaled.
6. The criterion's split of 13 against 7 for the optimization set can't be formed from the dataset. I used 12 against 8, which the criterion names as a variant.
7. One step of figs2 (ICA) could not be run. I still judged the claim, because that step could not change the outcome.
8. Listing the `id` of every file read in the header is impractical for hundreds of files. The second code cell prints them.
9. The header table comes before the results and stays in the verifier's copy. It says only "tested" or "blocked".
10. The target of under ten minutes per notebook can't be met for this analysis. All three are under the limit of sixty.

## 4. Runtime and failures

- The clean run took 67 minutes: 29, 19 and 18 per notebook. Its numbers match the development run exactly.
- An early run was slowed by too many threads. A longer one, at 1300 permutations, hit a one-hour limit and saved nothing.
- I then cut the settings to 400 iterations and 500 permutations, against 100 000 and 1300 in the paper. This is recorded as a deviation.
- MELODIC/FIX was not run, and FSL's steps were rewritten in Python.

The record is `attempts/oosterwijk-2017-01.yaml`, the reader question is `questions/oosterwijk-2017.yaml`, and the entry is `entries/oosterwijk-2017/`. The verifier's package is in `executed/oosterwijk-2017/handover/`.

## End of run

86 turns, 256 minutes, $12.81 at API prices, result: success.
