# widge-2019 · author · run 51954232940

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts tools docs docs/archives; cat docs/protocol.md
```

```
<persisted-output>
Output too large (81.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c5b36dd-810f-4729-aed6-d764218d59de/tool-results/bgaece8d4.txt

Preview (first 2KB):
Sat Dec 26 13:40:30 UTC 2026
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
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md
```

**Agent calls Bash**

```bash
cat claims/widge-2019.yaml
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
[... 499 more lines not kept]
```

```
<persisted-output>
Output too large (61KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c5b36dd-810f-4729-aed6-d764218d59de/tool-results/bm266pg9u.txt

Preview (first 2KB):
# Claims for Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019),
# Nature Communications (doi:10.1038/s41467-019-09557-4), "Deep brain stimulation of the
# internal capsule enhances human cognitive control and prefrontal cortex function", on OpenNeuro
# dataset ds001784.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC6449385, open access JATS, flattened
# to text): main text, Methods, figure legends and Table 1, with the text of the one Supplementary
# Information PDF (Supplementary Figures 1 to 7, Supplementary Table 1). The supplement's pages were
# opened to read its figures. No PDF of the main text was under paper/, so the main figures were
# read from the figure files of the same Europe PMC record; the numbers of Figure 5a, 5b and 5e to
# 5h are printed only there. The quote checker therefore reports 0.86, 0.51 and 0.88 of
# fig5ab-rt-change-not-clinical as not found; they were confirmed in the figure.
# The peer review file was not read. The dataset was not looked at.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025 | head -50; wc docs/protocol.md; awk 'NR<=230' docs/protocol.md | head -c 29000
```

**Agent calls Bash**

```bash
head -c 29500 claims/widge-2019.yaml
```

```
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.1038-s41467-019-09557-4.supp-41467_2019_9557_MOESM1_ESM.pdf
10.1038-s41467-019-09557-4.txt
  819  8295 50016 docs/protocol.md
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
[... 222 more lines not kept]
```

```
# Claims for Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019),
# Nature Communications (doi:10.1038/s41467-019-09557-4), "Deep brain stimulation of the
# internal capsule enhances human cognitive control and prefrontal cortex function", on OpenNeuro
# dataset ds001784.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC6449385, open access JATS, flattened
# to text): main text, Methods, figure legends and Table 1, with the text of the one Supplementary
# Information PDF (Supplementary Figures 1 to 7, Supplementary Table 1). The supplement's pages were
# opened to read its figures. No PDF of the main text was under paper/, so the main figures were
# read from the figure files of the same Europe PMC record; the numbers of Figure 5a, 5b and 5e to
# 5h are printed only there. The quote checker therefore reports 0.86, 0.51 and 0.88 of
# fig5ab-rt-change-not-clinical as not found; they were confirmed in the figure.
# The peer review file was not read. The dataset was not looked at.
#
# Code read: https://github.com/mghneurotherapeutics/EMOTE-afMSIT at commit
# 16347125634f584175dcb16427db6a99740319fd. It holds notebooks for preprocessing
# (afMSIT_Preprocessing.ipynb), the EEG analyses (afMSIT_Primary.ipynb) and the figures
# (figures_01 original submission, figures_02 revision, figures_03 accepted version), and command
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 claims/widge-2019.yaml | head -c 29500
```

```
ingulate labels
    and SFG together or (b) SFG alone, as Results, paragraph 2 of the theta section names cingulate
    beside medial PFC. The paper's own figures show no DBS cluster in SFG and show them in left mCC
    and right rACC, so (a) is the reading used and (b) is reported. Reproduced when at least one
    medial, one dorsolateral and one ventrolateral label have such a cluster; partially reproduced
    when only one or two of the three groups do. The band is 4 to 8 Hz (Methods); the Abstract prints
    5 to 8 Hz.
  depends_on:
  - fig3ef-dbs-specific-to-theta
- id: results-aifg-largest-theta-effects
  statement: Anterior inferior frontal gyrus was the area with the largest theta effects of the task
    and of DBS.
  source: Results, Augmented conflict-evoked PFC theta is a biomarker of response to DBS, paragraph 1;
    Supplementary Figure 3
  quote: theta change in anterior inferior frontal gyrus (IFG), the area with the largest task and DBS
    theta effects, did correlate
  criterion: >-
    The paper does not say how the effects were ranked. The DBS effect is taken as the ON minus OFF
    theta power of Supplementary Figure 3, 0 to 400 ms after the MSIT onset, and the task effect as
    the theta power over the pre-picture baseline, all trials, in the same window (the window of
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 claims/widge-2019.yaml; tail -c +29001 docs/protocol.md | head -c 27000
```

```
when both have p at or above 0.05, not reproduced when either is below. The r values
    and areas under the curve are given either way. One subject without hypomania data is left out
    (Methods); the printed r and p agree with 13 subjects for response time and 7 for theta. Table 1
    does not list hypomania; the paper takes it from its reference 28.
  depends_on:
  - fig5c-theta-madrs-correlation
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, data. The picture was described as shown for 400 ms and then replaced by the numbers; the Methods say it stayed on-screen behind the MSIT stimulus for the trial. Corrected.
  - fig3ab-task-theta-peak-fz. The criterion averaged the three frequencies before the baseline; the code (figures_01, cell 15) averages over trials, normalizes each frequency, converts to dB and takes the median over frequencies. Corrected.
  - fig4c-dacc-erp-interference. The baseline step did not say that the Methods leave open whether the mean is per trial; the passage is now quoted, and the code (Preprocessing, cell 15), which subtracts it per trial and channel before source localization, settles it.
  - figs1a-valence-effect. Added what the figure's fitted line shows (a fall of about 0.08 s over the whole scale), as the arousal claim already does. The readings and the judgement are unchanged.
  - fig3d-dbs-theta-aifg-resp. The reason for the tolerance said 10% of the times is about one sample; for -199 ms it is two. Reworded, tolerance unchanged.
  - discussion-dbs-theta-medial-lateral. Added. The finding of the Abstract and the Discussion that DBS raised theta in both medial and lateral PFC had no claim.
  - results-aifg-largest-theta-effects. Added. The Results state that anterior IFG had the largest task and DBS theta effects, the ground for using it as the predictor, and no claim covered it.
  - No change. The values printed only in Figure 5a, 5b and 5e to 5h, and the clusters read from Fi
[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 docs/protocol.md
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n 225,420p docs/protocol.md
```

```
report each pair, and count each recording once. Where the analysis treats
   a unit as the same across sessions, show that it is, or state it as an
   assumption and also give results per session.
3. Choose the version to pin. Pin the version the paper cites, as the claims
   file gives it. If it cites none, pin the most recent published version,
   unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
   problem that a later version fixed matters for the paper, and no longer
   for someone who takes the dataset today.
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
   and it is pinned: a DOI, or a repository at a commit. Record each under
   `inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; cat attempts/fouke-2025-01.yaml; cat papers/datasets/widge-2019.yaml papers/datasets/fouke-2025.yaml; ls schemas questions | head -30; grep -n "widge" -r papers targets/*.yaml | head
```

```
<persisted-output>
Output too large (39.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c5b36dd-810f-4729-aed6-d764218d59de/tool-results/bo61u0n2t.txt

Preview (first 2KB):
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
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p paper/10.1038-s41467-019-09557-4.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/10.1038-s41467-019-09557-4.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json,collections,re
q='{ snapshot(datasetId: "ds001784", tag: "1.1.2") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
json.dump(r,open("/tmp/claude/files.json","w")) if False else None
import os
json.dump(r,open(os.environ["TMPDIR"]+"/files.json","w"))
s=r["data"]["snapshot"];print(s["description"])
f=[x for x in s["files"] if not x.get("directory")]
print(len(f),sum(x["size"] for x in f)/1e9)
c=collections.defaultdict(lambda:[0,0])
for x in f:
    k=re.sub(r'sub-[A-Za-z0-9]+','sub-*',x["filename"]);c[k][0]+=1;c[k][1]+=x["size"]
for k,v in sorted(c.items()):print(v[0],round(v[1]/1e6,2),k)
E
which python uv; echo $TMPDIR; python -c "import requests,mne" ; python $TMPDIR/ls.py | head -300
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/tmp/claude-1001
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests,mne
ModuleNotFoundError: No module named 'requests'
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,collections,re
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.12 v && uv pip install -q --python v/bin/python requests mne pandas scipy statsmodels matplotlib fsspec aiohttp nibabel h5py joblib nbformat && date -u && v/bin/python ls.py | head -300; nproc; free -g|head -2
```

**Agent calls Bash**

```bash
tail -c +58001 paper/10.1038-s41467-019-09557-4.txt | head -c 14000; sed -n 420,470p docs/protocol.md
```

**Agent calls Bash**

```bash
sed -n 30,400p entries/fouke-2025/README.md; cat entries/fouke-2025/{entry.yaml,requirements.in}; head -c 9000 attempts/fouke-2025-01.yaml; cat papers/datasets/widge-2019.yaml; ls questions | head -5; ls schemas
```

```
Sat Dec 26 13:40:46 UTC 2026
{'Name': 'Effects of ON/OFF deep brain stimulation on cognitive control in treatment-resistant depression (EEG)', 'ReferencesAndLinks': ['Widge, A. S., Zorowitz, S., Basu, I., Paulk, A. C., Cash, S. S., Eskandar, E. N., Deckersbach, T., Miller, E. K., Dougherty, D. D. Deep Brain Stimulation of the Internal Capsule Enhances Human Cognitive Control and Prefrontal Cortex Function. https://doi.org/10.1038/s41467-019-09557-4', 'Widge, A. S., Zorowitz, S., Link, K., Miller, E. K., Deckersbach, T., Eskandar, E. N., & Dougherty, D. D. (2016). Ventral capsule/ventral striatum deep brain stimulation does not consistently diminish occipital cross-frequency coupling. Biological psychiatry, 80(7), e59-e60. http://doi.org/10.1016/j.biopsych.2015.10.029'], 'HowToAcknowledge': "Please cite the references below and consider including the following message: 'This data was obtained from the OpenNeuro database. Its accession number is ds001784.'"}
368 11.765993024
1 0.0 .bidsignore
1 0.0 .datalad/.gitattributes
1 0.0 .datalad/config
1 0.0 .gitattributes
1 0.0 CHANGES
1 0.01 README
1 0.0 dataset_description.json
1 0.0 derivatives/eeg_derivatives/README
8 0.02 derivatives/eeg_derivatives/sub-*/eeg/sub-*_task-afmsit_acq-concat_channels.tsv
8 4854.77 derivatives/eeg_derivatives/sub-*/eeg/sub-*_task-afmsit_acq-concat_eeg.fif
8 0.01 derivatives/eeg_derivatives/sub-*/eeg/sub-*_task-afmsit_acq-concat_proj.fif
1 0.0 derivatives/freesurfer/README
8 0.27 derivatives/freesurfer/sub-*/anat/label/dacc-lh.label
8 0.29 derivatives/freesurfer/sub-*/anat/label/dacc-rh.label
8 0.51 derivatives/freesurfer/sub-*/anat/label/dlpfc_1-lh.label
8 0.51 derivatives/freesurfer/sub-*/anat/label/dlpfc_1-rh.label
8 0.49 derivatives/freesurfer/sub-*/anat/label/dlpfc_2-lh.label
[... 44 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
- `reproduce_fouke_2025.ipynb`: the analysis. It takes about five minutes, most of it streaming the
  files.
- `omr.py`: loading the files, the stimulus names, and the trial measures of the paper's code, with
  the angular acceleration of the Methods. Other notebooks on this dandiset can import it.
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
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > get.py <<'E'
import json,os,sys,requests
F={x["filename"]:x for x in json.load(open(os.environ["TMPDIR"]+"/files.json"))["data"]["snapshot"]["files"]}
for n in sys.argv[1:]:
    print("=====",n,F[n]["size"]);print(requests.get(F[n]["urls"][0]).text[:9000])
E
v/bin/python get.py README CHANGES dataset_description.json derivatives/eeg_derivatives/README derivatives/freesurfer/README participants.json participants.tsv task-afmsit_beh.json task-afmsit_eeg.json task-rest_eeg.json .bidsignore; grep -o '"filename": "[^"]*\(beh\|eeg\|channels\|T1w\|proj\)[^"]*"' files.json | cut -c14- | sort
```

```
===== README 6044
Effects of ON/OFF deep brain stimulation on cognitive control in treatment-resistant depression (EEG)

Please cite the following reference if you use the afMSIT data:

Widge, A. S., Zorowitz, S., Basu, I., Paulk, A. C., Cash, S. S., Eskandar, E. N., Deckersbach, T., Miller, E. K., Dougherty, D. D. Deep Brain Stimulation of the Internal Capsule Enhances Human Cognitive Control and Prefrontal Cortex Function. Nature Communications. https://doi.org/10.1038/s41467-019-09557-4

Please cite the following reference if you use the resting state data:

Widge, A. S., Zorowitz, S., Link, K., Miller, E. K., Deckersbach, T., Eskandar, E. N., & Dougherty, D. D. (2016). Ventral capsule/ventral striatum deep brain stimulation does not consistently diminish occipital cross-frequency coupling. Biological psychiatry, 80(7), e59-e60. http://doi.org/10.1016/j.biopsych.2015.10.029

afmsit
--------
To probe cognitive flexibility, we employed a modified version of the Multi-Source Interference Task (MSIT). The MSIT requires subjects to identify which of a set of three numbers is different than its neighbors. Subjects must keep three fingers of their right hand positioned over response keys corresponding to the digits 1-3. In Control (non-interference) trials, the target is in the same spatial position as its corresponding response key, and the flanking digits are not valid responses (i.e., they are 0s). In Interference trials, the target is out-of-position relative to its corresponding key-press and is flanked by other viable targets. MSIT has been shown to produce robust functional MRI and electrophysiologic changes, with a significant (Interference-Control) difference often detectable at the individual subject level. 

We further added an emotional interference dimension, based on a hypothesis that subjects with severe treatment-resistant illness would be attentionally biased towards negative pictures. Before each MSIT trial, an image selected from the International Aff
[... 443 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > beh.py <<'E'
import json,os,io,requests,pandas as pd
F={x["filename"]:x for x in json.load(open(os.environ["TMPDIR"]+"/files.json"))["data"]["snapshot"]["files"]}
L=[]
for n in sorted(F):
    if n.endswith("_beh.tsv"):
        d=pd.read_csv(io.StringIO(requests.get(F[n]["urls"][0]).text),sep="\t");d["file"]=n.split("/")[-1];L.append(d)
d=pd.concat(L);d.to_pickle("beh.pkl")
print(L[0].head(10).to_string());print(d.describe(include="all").T.to_string())
print(d.groupby("file").agg(["count","nunique"]).T.to_string()[:6000])
E
v/bin/python beh.py
```

```
trial  iaps  msit  valence  arousal  interference   fixOnset  IAPSOnset  MSITOnset  responseKey  responseCorrect  responseTime  responseUncertainty                                   file
0      1  8420     3     7.76     5.56             0   0.000000   3.865802   4.281712            3                1      0.611526             0.001139  sub-01_task-afmsit_acq-dbsoff_beh.tsv
1      2  9070   332     5.01     3.63             1   5.798342   9.364100   9.780390            2                1      0.728040             0.001058  sub-01_task-afmsit_acq-dbsoff_beh.tsv
2      3  8180   100     7.12     6.59             0  11.296491  14.978133  15.394793            1                1      0.481867             0.001069  sub-01_task-afmsit_acq-dbsoff_beh.tsv
3      4  3062    20     1.87     5.78             0  16.911585  20.276616  20.692996            2                1      0.512290             0.001321  sub-01_task-afmsit_acq-dbsoff_beh.tsv
4      5  8540   233     7.48     5.16             1  22.209589  25.891226  26.307851            2                1      0.656878             0.001104  sub-01_task-afmsit_acq-dbsoff_beh.tsv
5      6  9560   100     2.12     5.50             0  27.824207  30.956792  31.373681            1                1      0.502639             0.001043  sub-01_task-afmsit_acq-dbsoff_beh.tsv
6      7  2205    20     1.95     4.53             0  32.888884  36.888117  37.304233            2                1      0.565257             0.001378  sub-01_task-afmsit_acq-dbsoff_beh.tsv
7      8  2487   112     5.20     4.05             1  38.820266  42.086844  42.503095            2                1      0.773905             0.001109  sub-01_task-afmsit_acq-dbsoff_beh.tsv
8      9  9908   212     2.34     6.63             1  44.018606  47.035200  47.435080            1                1      0.762324             0.001141  sub-01_task-afmsit_acq-dbsoff_beh.tsv
9     10  2208   100     7.35     5.68             0  48.934592  52.816389  53.232169            1     
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/mghneurotherapeutics/EMOTE-afMSIT code 2>&1 | tail -2; cd code && git checkout -q 16347125634f584175dcb16427db6a99740319fd; git log --oneline | head -3; find . -type f -not -path './.git/*' | xargs ls -la | awk '{print $5,$9}'
```

```
1634712 Create LICENSE
6ac8132 added requirements file
37c729f public reorganization
95 ./.gitignore
1086 ./LICENSE
531 ./README.md
30285 ./notebooks/afMSIT_Preprocessing.ipynb
39614 ./notebooks/afMSIT_Primary.ipynb
89425 ./notebooks/figures_01.ipynb
86226 ./notebooks/figures_02.ipynb
25675 ./notebooks/figures_03.ipynb
113 ./requirements.txt
1638 ./scripts/cmdline/afMSIT_fwe.py
778 ./scripts/cmdline/afMSIT_permutations.csh
4642 ./scripts/cmdline/afMSIT_permutations.py
2573 ./scripts/cmdline/afMSIT_sloc.py
2519 ./scripts/cmdline/cmap_utils.py
579 ./scripts/cmdline/madrs_permutations.csh
3999 ./scripts/cmdline/madrs_permutations.py
580 ./scripts/cmdline/rt_permutations.csh
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import pandas as pd,numpy as np
d=pd.read_pickle("beh.pkl");d["sub"]=d.file.str[:6];d["dbs"]=d.file.str.contains("dbson").astype(int)
print(d.responseKey.astype(str).value_counts(),d.responseCorrect.value_counts(dropna=False))
print((d.responseTime<=0).sum(),d.responseTime.isna().sum(),(d.responseTime>1.75).sum())
g=d.groupby(["sub","dbs"]);print(g.apply(lambda x:pd.Series(dict(miss=(x.responseTime<=0).sum(),err=(x.responseCorrect==0).sum(),neg=(x.responseCorrect==-1).sum(),rt=x.responseTime[x.responseTime>0].mean(),mx=x.responseTime.max(),soa=(x.MSITOnset-x.IAPSOnset).median(),nint=x.interference.sum(),val=x.valence.mean(),imgs=x.iaps.nunique()))).to_string())
print(d.groupby("iaps")[["valence","arousal"]].nunique().max(), d.iaps.nunique())
print(d[d.responseTime<=0].drop(columns="file").head(10).to_string());print(d.dtypes)
E
```

```
responseKey
1     1349
2     1327
3     1323
x       27
-3       6
Name: count, dtype: int64 responseCorrect
 1    3930
 0      69
-1      33
Name: count, dtype: int64
33 0 22
            miss   err   neg        rt        mx       soa  nint       val  imgs
sub    dbs                                                                      
sub-01 0     0.0   1.0   0.0  0.651680  1.025693  0.416463  72.0  4.861806  72.0
       1     0.0   1.0   0.0  0.620716  0.972676  0.416384  72.0  4.871250  72.0
sub-02 0     0.0   0.0   0.0  0.779845  1.362233  0.416503  72.0  4.861806  72.0
       1     0.0   1.0   0.0  0.760644  1.411490  0.416540  72.0  4.871250  72.0
sub-03 0     0.0   2.0   0.0  0.747786  1.260356  0.416514  72.0  4.871250  72.0
       1     0.0   4.0   0.0  0.689232  1.100155  0.416512  72.0  4.861806  72.0
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > hdr.py <<'E'
import json,os,io,requests,mne,time,fsspec,numpy as np
mne.set_log_level("ERROR")
F={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
n="derivatives/eeg_derivatives/sub-01/eeg/sub-01_task-afmsit_acq-concat_eeg.fif"
t=time.time();b=requests.get(F[n]["urls"][0]).content;print("dl",len(b)/1e6,time.time()-t)
raw=mne.io.read_raw_fif(io.BytesIO(b),preload=False) if 0 else None
f=io.BytesIO(b)
raw=mne.io.read_raw_fif(f,preload=True);print(raw,raw.info,raw.ch_names,time.time()-t)
print(raw.info["dig"][:6],len(raw.info["dig"]));print(raw.info["dev_head_t"]);print(raw.info["bads"],raw.info["projs"],raw.annotations,raw.info["highpass"],raw.info["lowpass"])
for c in raw.ch_names[60:]:
    x=raw.get_data(c)[0];print(c,x.min(),x.max(),np.unique(x[::1000])[:8])
x=raw.get_data(raw.ch_names[:5]);print(x.std(1),x.mean(1))
n="derivatives/eeg_derivatives/sub-01/eeg/sub-01_task-afmsit_acq-concat_proj.fif"
open("p-proj.fif","wb").write(requests.get(F[n]["urls"][0]).content);print(mne.read_proj("p-proj.fif"))
E
v/bin/python hdr.py; v/bin/python get.py derivatives/eeg_derivatives/sub-01/eeg/sub-01_task-afmsit_acq-concat_channels.tsv | head -70
```

```
dl 616.670385 12.160481214523315
<Raw | 65 x 2371733 (1635.7 s), ~1.15 GiB, data loaded> <Info | 13 non-empty values
 bads: 5 items (F6, F8, C2, C6, P1)
 ch_names: GateIn, Trig1, Trig2, EOG, FP1, FPZ, FP2, AF1, AFZ, AF2, F7, F5, ...
 chs: 4 Stimulus, 1 EOG, 60 EEG
 custom_ref_applied: False
 dig: 232 items (3 Cardinal, 229 EEG)
 file_id: 4 items (dict)
 highpass: 0.0 Hz
 hpi_results: 1 item (list)
 lowpass: 725.0 Hz
 meas_date: 1970-01-05 10:08:04 UTC
 meas_id: 4 items (dict)
 nchan: 65
 projs: Average EEG reference: off
 sfreq: 1450.0 Hz
> ['GateIn', 'Trig1', 'Trig2', 'EOG', 'FP1', 'FPZ', 'FP2', 'AF1', 'AFZ', 'AF2', 'F7', 'F5', 'F1', 'FZ', 'F2', 'F6', 'F8', 'FT9', 'FT7', 'FC5', 'FC3', 'FC1', 'FCZ', 'FC2', 'FC4', 'FC6', 'FT8', 'FT10', 'T3', 'C5', 'C3', 'C1', 'CZ', 'C2', 'C4', 'C6', 'T4', 'TP9', 'TP7', 'CP5', 'CP3', 'CP1', 'CPZ', 'CP2', 'CP4', 'CP6', 'TP8', 'TP10', 'P9', 'P7', 'P3', 'P1', 'PZ', 'P2', 'P4', 'P8', 'P10', 'PO3', 'POZ', 'PO4', 'O1', 'OZ', 'O2', 'IZ', 'STI 014'] 13.165007591247559
[<DigPoint |        LPA : (-50.2, -0.0, -0.0) mm    : head frame>, <DigPoint |     Nasion : (0.0, 24.8, -0.0) mm      : head frame>, <DigPoint |        RPA : (65.5, 0.0, -0.0) mm      : head frame>, <DigPoint |     EEG #1 : (-37.2, -19.3, 51.9) mm   : head frame>, <DigPoint |     EEG #2 : (1.4, -2.3, 57.7) mm      : head frame>, <DigPoint |     EEG #3 : (46.8, -8.3, 47.1) mm     : head frame>] 232
<Transform | MEG device->head>
[[1. 0. 0. 0.]
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat > ../nb.py <<'E'
import json,sys
for i,c in enumerate(json.load(open(sys.argv[1]))["cells"]): print(f"\n#### {i} {c['cell_type']}\n"+"".join(c["source"]))
E
python ../nb.py notebooks/afMSIT_Preprocessing.ipynb
```

```
#### 0 markdown
# Section 1: Preprocessing
## Behavior Analysis
### Generate trial regressors

#### 1 code
import os
import numpy as np
from pandas import concat, read_csv
from scipy.stats import gamma
def normalize(arr): return (arr - arr.min()) / (arr.max() - arr.min())

root_dir = '/space/sophia/2/users/EMOTE-DBS/afMSIT/behavior'
subjects = ['BRTU', 'CHDR', 'CRDA', 'JADE', 'JASE', 'M5', 'MEWA', 'S2']
threshold = 0.005

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Load / Concatenate / Prepare Data.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
df = []
[... 584 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python ../nb.py notebooks/afMSIT_Primary.ipynb | head -c 29000; cat requirements.txt
```

```
#### 0 markdown
# Section 2: Primary Analyses
## Sensor Space Analysis
### Prepare time domain epochs.

#### 1 code
import os
import numpy as np
from mne import read_epochs
from mne.filter import low_pass_filter
from pandas import read_csv, concat

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Define parameters.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

## Subject level parameters.
subjects = ['BRTU', 'CHDR', 'CRDA', 'JADE', 'JASE', 'M5', 'MEWA', 'S2']
task = 'msit'
event_id = ['FN', 'FI', 'NN', 'NI']
[... 831 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat scripts/cmdline/afMSIT_permutations.py scripts/cmdline/afMSIT_sloc.py scripts/cmdline/afMSIT_fwe.py
```

```
import os, sys
import numpy as np
from pandas import read_csv
from mne.stats.cluster_level import _find_clusters as find_clusters

'''
USAGE: The following script is designed to be a command-line callable 
permutations script for the EMOTE-DBS afMSIT data. Everything must 
be defined below.
'''

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Define paramters.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

## Modeling parameters.
model = 'revised'
threshold = dict(start=0.1, step=1, h_power=2, e_power=1) # Mensen & Khatami (2013)
tail = 0
max_step = 1 
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python ../nb.py notebooks/figures_01.ipynb > ../f1.txt; python ../nb.py notebooks/figures_02.ipynb > ../f2.txt;python ../nb.py notebooks/figures_03.ipynb > ../f3.txt; wc -c ../f?.txt; awk '/^#### (13|15|16|18|28|29|30|31|46) /{p=1} /^#### (14|17|19|32|47) /{p=0} p' ../f1.txt | head -c 28000
```

```
66012 ../f1.txt
 29012 ../f2.txt
 19104 ../f3.txt
114128 total
#### 13 code
import numpy as np
from pandas import read_csv, concat

combined = []
for analysis in ['stim', 'resp']:
    
    ## Load info.
    df = read_csv('source/results/revised_%s_frequency_results.csv' %analysis)
    df = df[(df.Contrast=='DBS') & (df.Freq=='theta') & (df.FDR<0.05)]
    
    ## Define times.
    if analysis == 'stim': times = np.arange(0,1.5,1/1450.)
    elif analysis == 'resp': times = np.arange(-1,1,1/1450.)

    ## Make events mask.
[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^#### (7|8|9|14|15|16|21|23|24|25|26) /{p=1} /^#### (10|17|22|27) /{p=0} p' f2.txt | head -c 28000
```

```
#### 7 code
info

#### 8 markdown
## Figure 3

#### 9 code
import matplotlib.gridspec as gridspec
from pandas import DataFrame, Series, read_csv
from scipy.stats import pearsonr
from sklearn.metrics import auc, roc_curve
sns.set_context('notebook', font_scale=2)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Define parameters.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

## I/O parameters.
space = 'source'
model = 'revised'
[... 602 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q --python v/bin/python pypdf scikit-learn; v/bin/python -c "
import pypdf
r=pypdf.PdfReader('paper/10.1038-s41467-019-09557-4.supp-41467_2019_9557_MOESM1_ESM.pdf')
for p in r.pages: print(p.extract_text()); print('-----')"; which R Rscript; date -u; cat f3.txt | sed -n '/#### 1 /,/#### 7 /p' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > beh2.py <<'E'
import pandas as pd,numpy as np,statsmodels.api as sm
from scipy.stats import gamma
d=pd.read_pickle("beh.pkl");d["sub"]=d.file.str[:6];d["dbs"]=d.file.str.contains("dbson").astype(int)
d=d.sort_values(["sub","dbs","trial"]).reset_index(drop=True)
miss=d.responseCorrect==-1; d["RT"]=d.responseTime.where(~miss); err=(d.responseCorrect==0)
d["miss"]=miss;d["err"]=err
pe=np.zeros(len(d),bool)
for s,g in d.groupby("sub"): pe[g.index[1:]]=err[g.index[:-1]]
d["pe"]=pe;d["out"]=False;d["outlow"]=False
for s,g in d.groupby("sub"):
    x=g.RT.dropna();a,l,sc=gamma.fit(x,floc=0);c=gamma.cdf(x,a,scale=sc);d.loc[x.index,"out"]=(c<.005)|(c>.995)
    pdf=gamma.pdf(x,a,scale=sc);d.loc[x.index,"outlow"]=pdf<.005
print(d[["miss","err","pe","out","outlow"]].sum())
for o in["out","outlow"]:
    ex=d.miss|d.err|d.pe|d[o];print(o,ex.sum(),(~ex).sum())
keep=~(d.miss|d.err|d.pe|d.out)
n=lambda x:(x-x.min())/(x.max()-x.min())
def fit(q,link,extra=[]):
    X=pd.DataFrame({"int":q.interference,"dbs":q.dbs,"val":n(q.valence),"aro":n(q.arousal),"tr":n(q.trial)}).astype(float)
    for a,b in extra:X[a+b]=X[a]*X[b]
    X=pd.concat([X,pd.get_dummies(q["sub"]).astype(float)],axis=1)
    return sm.GLM(q.RT,X,family=sm.families.Gamma(link)).fit()
q=d[keep]
for nm,l in[("id",sm.families.links.Identity()),("inv",sm.families.links.InversePower())]:
    r=fit(q,l);print(nm);print(pd.DataFrame({"b":r.params,"t":r.tvalues,"p":r.pvalues}).head(5))
    r=fit(q,l,[("dbs","int")]);print(r.params["dbsint"],r.tvalues["dbsint"],r.pvalues["dbsint"])
print(q.groupby("interference").RT.mean().diff(),q.groupby("dbs").RT.mean().diff(),q.groupby(["interference","dbs"]).RT.mean())
no=q[~q["sub"].isin(["sub-06","sub-07","sub-08","sub-10"])];r=fit(no,sm.families.links.Identity());print("EEG-type 10",r.params[:5],r.tvalues[:5])
d.to_pickle("beh2.pkl")
for s,g in d.groupby("dbs"):print(s,g.err.sum(),g.miss.sum())
E
v/bin/python beh2.py
```

```
/tmp/claude-1001/beh2.py:22: DomainWarning: The Identity link function does not respect the domain of the Gamma family.
  return sm.GLM(q.RT,X,family=sm.families.Gamma(link)).fit()
/tmp/claude-1001/beh2.py:22: DomainWarning: The Identity link function does not respect the domain of the Gamma family.
  return sm.GLM(q.RT,X,family=sm.families.Gamma(link)).fit()
/tmp/claude-1001/beh2.py:22: DomainWarning: The InversePower link function does not respect the domain of the Gamma family.
  return sm.GLM(q.RT,X,family=sm.families.Gamma(link)).fit()
/tmp/claude-1001/beh2.py:22: DomainWarning: The InversePower link function does not respect the domain of the Gamma family.
  return sm.GLM(q.RT,X,family=sm.families.Gamma(link)).fit()
/tmp/claude-1001/beh2.py:22: DomainWarning: The Identity link function does not respect the domain of the Gamma family.
  return sm.GLM(q.RT,X,family=sm.families.Gamma(link)).fit()
miss      33
err       69
pe        69
out       50
outlow    11
dtype: int64
out 211 3821
outlow 175 3857
id
            b          t             p
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dig.py <<'E'
import json,io,requests,mne,fsspec,numpy as np,time
mne.set_log_level("ERROR")
F={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
import nibabel as nib,re
def B(n): return requests.get(F[n]["urls"][0]).content
for s in ["01","02","03","04","05","11","13","14"]:
    n=f"derivatives/eeg_derivatives/sub-{s}/eeg/sub-{s}_task-afmsit_acq-concat_eeg.fif"
    raw=mne.io.read_raw_fif(fsspec.open(F[n]["urls"][0],block_size=2**20).open(),preload=False)
    d=raw.info["dig"];k=[(int(x["kind"]),int(x["ident"])) for x in d]
    P=np.array([x["r"] for x in d])*1e3
    L=np.array([c["loc"][:3] for c in raw.info["chs"][4:64]])*1e3
    print("==",s,raw.n_times,raw.first_samp,"nd",len(d),{a:sum(1 for z in k if z[0]==a) for a in set(z[0] for z in k)},"fid",P[:3].round(0).tolist())
    print("  ch range",L.min(0).round(),L.max(0).round(),"CZ",L[raw.ch_names[4:64].index("CZ")].round(),"FPZ",L[1].round(),"OZ",L[raw.ch_names[4:64].index("OZ")].round(),"T3",L[raw.ch_names[4:64].index("T3")].round(),"bads",raw.info["bads"])
    print("  dig range",P[3:].min(0).round(),P[3:].max(0).round())
    open("p-proj.fif","wb").write(B(n.replace("_eeg.fif","_proj.fif")));print("  ",[p["desc"] for p in mne.read_proj("p-proj.fif")])
    a=f"derivatives/freesurfer/sub-{s}/anat/"
    v,f,m=nib.freesurfer.read_geometry(io.BytesIO(b"")) if 0 else (None,None,None)
    from mne import read_label
    for h in("lh","rh"):
        open("p.surf","wb").write(B(a+f"surf/{h}.white"));v,f=nib.freesurfer.read_geometry("p.surf")
        out=[]
        for l in("dacc","dlpfc_5","dmpfc","racc"):
            open("p.label","wb").write(B(a+f"label/{l}-{h}.label"));q=read_label("p.label",subject="x");ok=q.vertices.max()<len(v)
            out.append((l,len(q.vertices),ok,float(np.abs(v[q.vertices]-q.pos*1e3).max().round(2)) if ok else None))
        print("  ",h,len(v),out)
E
v/bin/python dig.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/dig.py", line 8, in <module>
    raw=mne.io.read_raw_fif(fsspec.open(F[n]["urls"][0],block_size=2**20).open(),preload=False)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/mne/io/fiff/raw.py", line 554, in read_raw_fif
    return Raw(
           ^^^^
  File "<decorator-gen-156>", line 12, in __init__
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/mne/io/fiff/raw.py", line 111, in __init__
    raw, next_fname, buffer_size_sec = self._read_raw_file(
                                       ^^^^^^^^^^^^^^^^^^^^
  File "<decorator-gen-157>", line 12, in _read_raw_file
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/mne/io/fiff/raw.py", line 213, in _read_raw_file
    raise ValueError("preload must be used with file-like objects")
ValueError: preload must be used with file-like objects
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/raw=mne.io.read_raw_fif(fsspec.*/raw=mne.io.read_raw_fif(io.BytesIO(B(n)),preload=True)/' dig.py; sed -i 's/^    a=f"deriv/    X=raw.get_data(picks=[1,2]);ev=mne.find_events(raw,stim_channel="Trig1",output="onset",min_duration=.25);e2=mne.find_events(raw,stim_channel="Trig2",output="onset",min_duration=.1);print("  events",len(ev),len(e2),"SOA",np.median((e2[:len(ev),0]-ev[:len(e2),0])\/1450) if len(e2)==len(ev) else None);z=raw.get_data(picks=[20]);print("  zeros",(z==0).sum()\/1450,"uV sd",raw.get_data(picks=[13,20,30]).std(1)*1e6)\n    a=f"deriv/' dig.py; time v/bin/python dig.py
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -c 28000
```

```
Exit code 1
== 01 2371733 0 nd 232 {1: 3, 3: 229} fid [[-50.0, -0.0, -0.0], [0.0, 25.0, -0.0], [66.0, 0.0, -0.0]]
  ch range [ -85. -211.  -48.] [101.  -2.  96.] CZ [  10. -139.   91.] FPZ [ 1. -2. 58.] OZ [  16. -211.  -11.] T3 [ -79. -127.    0.] bads ['F6', 'F8', 'C2', 'C6', 'P1']
  dig range [ -85. -211.  -68.] [104.  33.  96.]
   ['Average EEG reference', 'EOG-eeg--0.200-0.200-PCA-01']
  events 288 288 SOA 0.41586206896551725
  zeros 0.17103448275862068 uV sd [190.15520898 143.37914787 139.70092775]
Traceback (most recent call last):
  File "/tmp/claude-1001/dig.py", line 24, in <module>
    open("p.label","wb").write(B(a+f"label/{l}-{h}.label"));q=read_label("p.label",subject="x");ok=q.vertices.max()<len(v)
                                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<decorator-gen-290>", line 12, in read_label
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/mne/label.py", line 1183, in read_label
    raise ValueError(
ValueError: Cannot find which hemisphere it is. File should end with lh.label or rh.label: p.label

real	0m14.286s
user	0m2.300s
sys	0m1.493s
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
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/"p.label"/f"p-{h}.label"/g; s/q=read_label(f"p-{h}.label",subject="x")/q=read_label(f"p-{h}.label",subject="x")/' dig.py; time v/bin/python dig.py; date -u
```

```
== 01 2371733 0 nd 232 {1: 3, 3: 229} fid [[-50.0, -0.0, -0.0], [0.0, 25.0, -0.0], [66.0, 0.0, -0.0]]
  ch range [ -85. -211.  -48.] [101.  -2.  96.] CZ [  10. -139.   91.] FPZ [ 1. -2. 58.] OZ [  16. -211.  -11.] T3 [ -79. -127.    0.] bads ['F6', 'F8', 'C2', 'C6', 'P1']
  dig range [ -85. -211.  -68.] [104.  33.  96.]
   ['Average EEG reference', 'EOG-eeg--0.200-0.200-PCA-01']
  events 288 288 SOA 0.41586206896551725
  zeros 0.17103448275862068 uV sd [190.15520898 143.37914787 139.70092775]
   lh 154291 [('dacc', 905, np.True_, 0.0), ('dlpfc_5', 1688, np.True_, 0.0), ('dmpfc', 2494, np.True_, 102.44), ('racc', 1073, np.True_, 0.0)]
   rh 155223 [('dacc', 1062, np.True_, 0.0), ('dlpfc_5', 1183, np.True_, 0.0), ('dmpfc', 3141, np.True_, 94.56), ('racc', 716, np.True_, 0.0)]
== 02 2320344 0 nd 190 {1: 3, 3: 187} fid [[-78.0, -0.0, 0.0], [-0.0, 111.0, 0.0], [73.0, -0.0, 0.0]]
  ch range [ -85. -100.   12.] [ 81. 116. 136.] CZ [ -5.  19. 134.] FPZ [-13. 116.  47.] OZ [  3. -87.  75.] T3 [-84. -13.  52.] bads ['C2', 'C6']
  dig range [ -85. -100.  -26.] [ 81. 121. 136.]
   ['Average EEG reference', 'EOG-eeg--0.200-0.200-PCA-01', 'ECG-eeg--0.200-0.400-PCA-01']
  events 288 288 SOA 0.41586206896551725
  zeros 1.073793103448276 uV sd [303.25115015 317.35360089 318.49990987]
   lh 159449 [('dacc', 1582, np.True_, 57.99), ('dlpfc_5', 2831, np.True_, 49.4), ('dmpfc', 2293, np.True_, 79.05), ('racc', 1728, np.True_, 50.4)]
   rh 166186 [('dacc', 1616, np.True_, 56.56), ('dlpfc_5', 1771, np.True_, 56.2), ('dmpfc', 2851, np.True_, 74.06), ('racc', 1466, np.True_, 49.44)]
== 03 2329054 0 nd 173 {1: 3, 3: 170} fid [[-72.0, 0.0, -0.0], [-0.0, 115.0, -0.0], [68.0, 0.0, -0.0]]
  ch range [-84. -96.   7.] [ 79. 123. 139.] CZ [  1.  29. 138.] FPZ [ -5. 123.  46.] OZ [ -1. -81.  87.] T3 [-84.  -2.  58.] bads ['C2', 'CP1']
  dig range [-84. -96. -24.] [ 82. 123. 139.]
   ['Average EEG reference', 'EOG-eeg--0.200-0.200-PCA-01', 'EOG-eeg--0.200-0.200-PCA-02', 'EOG-eeg--0.200-0.200-PCA-03']
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p cache; cat > lab.py <<'E'
import sys,json,io,requests,mne,numpy as np,os,tempfile,nibabel as nib
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from concurrent.futures import ThreadPoolExecutor
F={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
B=lambda n:requests.get(F[n]["urls"][0]).content
L=["racc","dacc","pcc","dmpfc"]+[f"dlpfc_{i}" for i in range(1,7)]
def one(s):
    out=[];a=f"derivatives/freesurfer/sub-{s}/anat/"
    for h in("lh","rh"):
        d=tempfile.mkdtemp(dir=".");p=d+"/x.surf";open(p,"wb").write(B(a+f"surf/{h}.white"));v,f=nib.freesurfer.read_geometry(p)
        open(p,"wb").write(B(a+f"surf/{h}.sphere.reg"));sp,_=nib.freesurfer.read_geometry(p)
        e=np.r_[f[:,:2],f[:,1:],f[:,[0,2]]];owned=np.zeros(len(v),int);r=[]
        for l in L:
            q=np.loadtxt(io.StringIO(B(a+f"label/{l}-{h}.label").decode()),skiprows=2);ix=q[:,0].astype(int)
            m=np.zeros(len(v),bool);m[ix]=1;k=e[m[e].all(1)];n,c=connected_components(coo_matrix((np.ones(len(k)),(k[:,0],k[:,1])),shape=(len(v),)*2),directed=False)
            big=np.bincount(c[ix]).max()/len(ix);owned+=m
            u=sp[ix].mean(0);u/=np.linalg.norm(u)
            r.append((l,len(ix),round(big,2),v[ix].mean(0).round().astype(int).tolist(),q[:,1:4].mean(0).round().astype(int).tolist(),u.round(2).tolist()))
        out.append((h,(owned>1).sum(),r))
    return s,out
with ThreadPoolExecutor(8) as ex:
    for s,o in ex.map(one,["01","02","03","04","05","11","13","14"]):
        for h,ov,r in o:
            print(s,h,"overlap",ov); 
            for x in r: print("   ",*x)
E
cat > prep.py <<'E'
import sys,time;t=time.time()
import afmsit as A,numpy as np,resource
s=sys.argv[1];ep=A.stimulus_epochs(s,A.behavior())
np.savez(f"cache/ep{s}.npz",data=ep["data"],kept=ep["kept"]);import pickle
pickle.dump({k:v for k,v in ep.items() if k!="data"},open(f"cache/ep{s}.pkl","wb"))
print(s,ep["data"].shape,ep["log"],time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,flush=True)
E
cat > afmsit.py <<'E'
"""Loading and measures for OpenNeuro ds001784 (Widge et al. 2019)."""
import functools, io, os, tempfile
import numpy as np, pandas as pd, requests, mne
from scipy.stats import gamma
mne.set_log_level("ERROR")
DATASET, VERSION = "ds001784", "1.1.2"
EEG = ["sub-01","sub-02","sub-03","sub-04","sub-05","sub-11","sub-13","sub-14"]
SF = 1450.0
@functools.cache
def files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }' % (DATASET, VERSION))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120); r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}
def read(name):
    r = requests.get(files()[name]["urls"][0], timeout=600); r.raise_for_status()
    if len(r.content) != files()[name]["size"]: raise IOError(f"{name}: short read")
    return r.content
def tsv(name): return pd.read_csv(io.BytesIO(read(name)), sep="\t")
@functools.cache
def _beh():
    out=[]
    for n in sorted(files()):
        if n.endswith("_beh.tsv"):
            d=tsv(n); d.insert(0,"subject",n[:6]); d.insert(1,"dbs",int("dbson" in n)); out.append(d)
    return pd.concat(out).sort_values(["subject","dbs","trial"]).reset_index(drop=True)
def behavior():
    d=_beh().copy(); d["missing"]=d.responseCorrect.eq(-1); d["error"]=d.responseCorrect.eq(0)
    d["rt"]=d.responseTime.where(~d.missing)
    d["post_error"]=d.groupby("subject").error.shift(1,fill_value=False).astype(bool); d["outlier"]=False
    for s,g in d.groupby("subject"):
        x=g.rt.dropna(); a,_,sc=gamma.fit(x,floc=0); c=gamma.cdf(x,a,scale=sc); d.loc[x.index,"outlier"]=(c<.005)|(c>.995)
    d["keep"]=~d[["missing","error","post_error","outlier"]].any(axis=1)
    return d
def _tmp(b,name):
    d=tempfile.TemporaryDirectory(dir="/dev/shm" if os.path.isdir("/dev/shm") and os.access("/dev/shm",os.W_OK) else None); p=os.path.join(d.name,name); open(p,"wb").write(b); return d,p
def stimulus_epochs(sub, beh):
    base=f"derivatives/eeg_derivatives/{sub}/eeg/{sub}_task-afmsit_acq-concat_"
    raw=mne.io.read_raw_fif(io.BytesIO(read(base+"eeg.fif")),preload=True)
    d,p=_tmp(read(base+"proj.fif"),"x-proj.fif"); proj=[q for q in mne.read_proj(p) if "ref" not in q["desc"]]
    ev=mne.find_events(raw,"Trig1",output="onset",min_duration=0.25); ev2=mne.find_events(raw,"Trig2",output="onset",min_duration=0.1)
    raw.pick("eeg",exclude="bads"); raw.add_proj(proj,remove_existing=True); raw.set_eeg_reference(projection=True); raw.apply_proj()
    raw.filter(0.5,50,l_trans_bandwidth=.25,h_trans_bandwidth=1.,filter_length="20s",n_jobs=1)
    b=beh[beh.subject==sub].reset_index(drop=True); assert len(ev)==len(b)
    off=int(round(1.5*SF)); n=int(round(4.9*SF))+1; X=raw._data; good=[]; out=[]; rej=0
    t=(np.arange(n)-off)/SF; rw=(t>=-.5)&(t<=1.9); bl=(t>=-.5)&(t<=-.1)
    for i,e in enumerate(ev[:,0]-raw.first_samp):
        x=X[:,e-off:e-off+n]
        if x.shape[1]<n: rej+=1; continue
        pp=np.ptp(x[:,rw],axis=1)
        if pp.max()>150e-6 or pp.min()<5e-7: rej+=1; continue
        if not b.keep[i]: continue
        good.append(i); out.append((x-x[:,bl].mean(1,keepdims=True)).astype(np.float32))
    return dict(data=np.array(out),kept=np.array(good),trials=b.iloc[good].reset_index(drop=True),info=raw.info,times=t,
        log=dict(rejected=rej,kept=len(good)),soa=(ev2[:,0]-ev[:,0])/SF,onsets=ev[:,0]/SF)
E
v/bin/python lab.py > lab.txt & (time v/bin/python prep.py sub-01) & wait; cut -c1-150 lab.txt | head -90
```

```
sub-01 (277, 55, 7106) {'rejected': 1, 'kept': 277} 23.702630043029785 2.379012

real	0m23.820s
user	0m8.232s
sys	0m2.503s
01 lh overlap 85
    racc 1073 1.0 [-6, 35, 49] [-6, 35, 49] [0.74, 0.65, -0.16]
    dacc 905 1.0 [-4, 12, 67] [-4, 12, 67] [0.93, 0.36, 0.09]
    pcc 981 1.0 [-5, -26, 65] [-5, -26, 65] [0.98, -0.14, 0.13]
    dmpfc 2494 1.0 [-6, 13, 81] [0, 0, 0] [0.82, 0.4, 0.4]
    dlpfc_1 2231 1.0 [-26, -2, 85] [-26, -2, 85] [0.1, 0.5, 0.86]
    dlpfc_2 2158 1.0 [-34, 5, 77] [-34, 5, 77] [-0.18, 0.64, 0.75]
    dlpfc_3 1430 1.0 [-28, 26, 76] [-28, 26, 76] [0.01, 0.78, 0.62]
    dlpfc_4 1472 1.0 [-36, 30, 66] [-36, 30, 66] [-0.14, 0.9, 0.4]
    dlpfc_5 1688 1.0 [-44, 24, 55] [-44, 24, 55] [-0.33, 0.92, 0.19]
    dlpfc_6 1441 1.0 [-41, 11, 53] [-41, 11, 53] [-0.56, 0.76, 0.33]
01 rh overlap 115
    racc 716 1.0 [8, 36, 47] [8, 36, 47] [-0.63, 0.77, 0.06]
    dacc 1062 1.0 [8, 16, 65] [8, 16, 65] [-0.81, 0.51, 0.3]
    pcc 1080 1.0 [8, -22, 67] [8, -22, 67] [-0.94, 0.08, 0.34]
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat >> afmsit.py <<'E'
def unit(x): return (x-x.min())/(x.max()-x.min())
def gamma_glmm(y, X, group, link="identity", nodes=11):
    """Maximum likelihood of a gamma GLMM with a random intercept, adaptive Gauss-Hermite quadrature."""
    from scipy.optimize import minimize
    from scipy.special import gammaln, logsumexp
    from scipy.stats import norm
    from statsmodels.tools.numdiff import approx_hess3
    names=["Intercept"]+list(X.columns); D=np.column_stack([np.ones(len(X)),X.to_numpy(float)]); y=np.asarray(y,float)
    g=pd.factorize(np.asarray(group))[0]; G=g.max()+1; p=D.shape[1]; z,w=np.polynomial.hermite.hermgauss(nodes); lw=np.log(w)+z**2
    S=lambda v:np.bincount(g,v,G); ly=np.log(y); sgn=1. if link=="identity" else -1.
    def parts(eta):
        # log mu and 1/mu and the derivatives of -(y/mu+log mu) with respect to eta
        if link=="identity":
            m=np.maximum(eta,1e-3); return np.log(m),1/m,(y/m**2-1/m),(-2*y/m**3+1/m**2)
        m=np.maximum(eta,1e-3); return -np.log(m),m,(1/m-y),(-1/m**2)
    state={"u":np.zeros(G)}
    def nll(th):
        b,ls,ln=th[:p],th[p],th[p+1]; s2=np.exp(2*ls); nu=np.exp(ln); e=D@b; u=state["u"].copy()
        for _ in range(50):
            _,_,d1,d2=parts(e+u[g]); g1=nu*S(d1)-u/s2; h=nu*S(d2)-1/s2; h=np.where(h<0,h,-1/s2); st=np.clip(g1/h,-.3,.3); u=u-st
            if np.abs(st).max()<1e-10: break
        state["u"]=u; _,_,_,d2=parts(e+u[g]); sd=1/np.sqrt(np.maximum(1/s2-nu*S(d2),1e-9))
        L=[]
        for zz in z:
            uu=u+np.sqrt(2)*sd*zz; lm,im,_,_=parts(e+uu[g])
            L.append(S(nu*np.log(nu)-gammaln(nu)+(nu-1)*ly-nu*(lm+y*im))-uu**2/(2*s2)-ls-.5*np.log(2*np.pi))
        return -(logsumexp(np.array(L)+lw[:,None],axis=0)+np.log(np.sqrt(2)*sd)).sum()
    t=y if link=="identity" else 1/y; b0=np.linalg.lstsq(D,t,rcond=None)[0]; r=t-D@b0; u0=S(r)/S(np.ones(len(y)))
    th=np.r_[b0,np.log(u0.std()),np.log(25.)]; state["u"]=u0
    f=minimize(nll,th,method="BFGS",options=dict(gtol=1e-3,maxiter=500)); f=minimize(nll,f.x,method="Nelder-Mead",options=dict(maxiter=400,xatol=1e-7,fatol=1e-7)) if not np.isfinite(f.fun) else f
    H=approx_hess3(f.x,nll); se=np.sqrt(np.diag(np.linalg.inv(H)))[:p]; b=f.x[:p]; tt=b/se
    return dict(table=pd.DataFrame(dict(coef=b,se=se,t=tt,p=2*norm.sf(np.abs(tt)),lo=b-1.96*se,hi=b+1.96*se),index=names),
        aic=2*len(f.x)+2*f.fun,ll=-f.fun,sd=np.exp(f.x[p]),shape=np.exp(f.x[p+1]),grad=float(np.abs(f.jac).max()))
def design(q,ratings=True):
    d=dict(interference=q.interference,dbs=q.dbs)
    if ratings: d.update(valence=unit(q.valence),arousal=unit(q.arousal))
    d["trial"]=unit(q.trial); return pd.DataFrame(d).astype(float)
E
cat > glm.py <<'E'
import afmsit as A,time,numpy as np
b=A.behavior();q=b[b.keep];print(len(q),(~b.keep).sum())
for link in("identity","inverse"):
    t=time.time();X=A.design(q);r=A.gamma_glmm(q.rt,X,q.subject,link);print(link,r["table"].round(4).to_string(),r["aic"],r["sd"],r["shape"],r["grad"],time.time()-t)
    X["ixd"]=X.interference*X.dbs;r=A.gamma_glmm(q.rt,X,q.subject,link);print(r["table"].loc["ixd"].to_dict(),r["aic"])
print("no ratings",A.gamma_glmm(q.rt,A.design(q,False),q.subject)["table"])
E
(OMP_NUM_THREADS=1 v/bin/python glm.py > glm.txt 2>&1 &) ; time (printf '%s\n' sub-02 sub-03 sub-04 sub-05 sub-11 sub-13 sub-14 | xargs -P3 -I{} v/bin/python prep.py {}); cat glm.txt; date -u; df -h /dev/shm . | cat
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > anat.py <<'E'
import afmsit as A,numpy as np,nibabel as nib,io,sys,gzip,pickle
from concurrent.futures import ThreadPoolExecutor
from scipy.ndimage import map_coordinates
def one(s):
    b=nib.MGHImage.from_bytes(gzip.decompress(A.read(f"derivatives/freesurfer/{s}/anat/mri/brain.mgz")))
    t=nib.Nifti1Image.from_bytes(gzip.decompress(A.read(f"{s}/anat/{s}_T1w.nii.gz")))
    pickle.dump((b.get_fdata(dtype=np.float32),b.affine,b.header.get_vox2ras_tkr(),t.get_fdata(dtype=np.float32),t.affine),open(f"cache/an{s}.pkl","wb"))
    B=b.get_fdata(dtype=np.float32);ij=np.argwhere(B>30)[::500]
    sc=ij@b.affine[:3,:3].T+b.affine[:3,3];v=np.linalg.inv(t.affine);vv=(sc@v[:3,:3].T+v[:3,3]).T
    T=map_coordinates(t.get_fdata(dtype=np.float32),vv,order=1)
    return s,b.shape,t.shape,t.header.get_zooms(),np.corrcoef(T,B[tuple(ij.T)])[0,1],(B>0).sum()/1e3
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(one,A.EEG):print(*r)
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
f,ax=plt.subplots(2,8,figsize=(24,6))
for i,s in enumerate(A.EEG):
    B,ab,tk,T,at=pickle.load(open(f"cache/an{s}.pkl","rb"))
    g=np.stack(np.meshgrid(np.arange(0,256,2),np.arange(0,256,2),indexing="ij"),-1).reshape(-1,2)
    m=np.linalg.inv(at)@ab
    x=np.c_[np.full(len(g),128),g,np.ones(len(g))]@m.T;ax[0,i].imshow(map_coordinates(T,x[:,:3].T,order=1).reshape(128,128),cmap="gray");ax[0,i].set_title(s)
    x=np.c_[g[:,0],np.full(len(g),110),g[:,1],np.ones(len(g))]@m.T;ax[1,i].imshow(map_coordinates(T,x[:,:3].T,order=1).reshape(128,128),cmap="gray")
plt.savefig("anat.png",dpi=60)
E
time v/bin/python anat.py
```

```
sub-04 (282, 58, 7106) {'rejected': 0, 'kept': 282} 25.04630947113037 2.458784
sub-03 (270, 58, 7106) {'rejected': 6, 'kept': 270} 26.509501934051514 2.429432
sub-02 (251, 58, 7106) {'rejected': 34, 'kept': 251} 27.142083644866943 2.384936
sub-05 (277, 60, 7106) {'rejected': 0, 'kept': 277} 25.250452041625977 2.423292
sub-11 (273, 58, 7106) {'rejected': 10, 'kept': 273} 26.26273012161255 2.353212
sub-13 (259, 50, 7106) {'rejected': 21, 'kept': 259} 25.975513696670532 2.315244
sub-14 (259, 60, 7106) {'rejected': 19, 'kept': 259} 25.582191467285156 2.457816

real	1m16.360s
user	1m8.756s
sys	0m16.989s
/tmp/claude-1001/afmsit.py:85: RuntimeWarning: invalid value encountered in sqrt
  H=approx_hess3(f.x,nll); se=np.sqrt(np.diag(np.linalg.inv(H)))[:p]; b=f.x[:p]; tt=b/se
3821 211
identity                 coef      se        t       p      lo      hi
Intercept     0.7055  0.0364  19.4071  0.0000  0.6342  0.7767
interference  0.2239  0.0041  54.5918  0.0000  0.2158  0.2319
dbs          -0.0369  0.0039  -9.4781  0.0000 -0.0445 -0.0293
valence      -0.0097  0.0062  -1.5777  0.1146 -0.0218  0.0024
arousal       0.0314  0.0077   4.0633  0.0000  0.0163  0.0466
[... 20 more lines not kept]
```

```
sub-01 (np.int32(256), np.int32(256), np.int32(256)) (512, 512, 160) (np.float32(0.546875), np.float32(0.546875), np.float32(1.1)) 0.9833819901105615 1780.072
sub-02 (np.int32(256), np.int32(256), np.int32(256)) (512, 512, 191) (np.float32(0.5), np.float32(0.5), np.float32(1.0)) 0.8002673838595262 1760.963
sub-03 (np.int32(256), np.int32(256), np.int32(256)) (256, 256, 124) (np.float32(0.9375), np.float32(0.9375), np.float32(1.5)) 0.7300495970645 1672.767
sub-04 (np.int32(256), np.int32(256), np.int32(256)) (256, 256, 124) (np.float32(1.01562), np.float32(1.01562), np.float32(1.5)) 0.9802015706649347 1777.385
sub-05 (np.int32(256), np.int32(256), np.int32(256)) (256, 256, 124) (np.float32(1.0156), np.float32(1.0156), np.float32(1.5)) 0.6982329934108134 1614.89
sub-11 (np.int32(256), np.int32(256), np.int32(256)) (256, 256, 176) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) 0.9233742532285778 1572.181
sub-13 (np.int32(256), np.int32(256), np.int32(256)) (256, 256, 146) (np.float32(0.9375), np.float32(0.9375), np.float32(1.5)) 0.7801365148015826 1300.034
sub-14 (np.int32(256), np.int32(256), np.int32(256)) (256, 256, 176) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) 0.9061579370344693 1685.351

real	0m9.895s
user	0m7.720s
sys	0m2.806s
Shell cwd was reset to
```

**Agent**

The interaction test lands on the paper's own values (t = −1.68, p = 0.092, against a printed −1.68 and 0.093). One GLMM fit didn't converge, so I'm rescaling its optimizer. Now the head model.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/anat.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > patch.py <<'E'
s=open("afmsit.py").read()
a=s.index("    t=y if link==\"identity\" else 1/y; b0="); b=s.index("    H=approx_hess3")
s=s[:a]+'''    t=y if link=="identity" else 1/y; b0=np.linalg.lstsq(D,t,rcond=None)[0]; r=t-D@b0; u0=S(r)/S(np.ones(len(y)))
    th=np.r_[b0,np.log(u0.std()),np.log(25.)]; state["u"]=u0
    # the search runs on parameters scaled by their rough standard errors, and is restarted until it stops improving
    sc=np.r_[r.std()*np.sqrt(np.diag(np.linalg.inv(D.T@D))),.2,.03]; sc[0]=u0.std()/np.sqrt(G); last=np.inf
    for _ in range(8):
        f=minimize(lambda x:nll(th+sc*x),np.zeros(len(th)),method="BFGS",options=dict(gtol=1e-4,maxiter=300)); th=th+sc*f.x
        if last-f.fun<1e-6: break
        last=f.fun
    f.x=th
'''+s[b:].replace("H=approx_hess3(f.x,nll); se=np.sqrt(np.diag(np.linalg.inv(H)))[:p]","H=approx_hess3(np.zeros(len(th)),lambda x:nll(th+sc*x),epsilon=.02); se=(sc*np.sqrt(np.diag(np.linalg.inv(H))))[:p]")
open("afmsit.py","w").write(s)
E
v/bin/python patch.py
cat >> afmsit.py <<'E'
def mris(sub):
    import nibabel as nib, gzip
    b=nib.MGHImage.from_bytes(gzip.decompress(read(f"derivatives/freesurfer/{sub}/anat/mri/brain.mgz")))
    t=nib.Nifti1Image.from_bytes(gzip.decompress(read(f"{sub}/anat/{sub}_T1w.nii.gz")))
    return b.get_fdata(dtype=np.float32),b.affine,b.header.get_vox2ras_tkr(),t.get_fdata(dtype=np.float32),t.affine
def _sphere(grade): 
    s=mne.surface._get_ico_surface(grade); return s["rr"],s["tris"]
def _relax(r,tris,n):
    e=np.r_[tris[:,:2],tris[:,1:],tris[:,[0,2]]]
    for _ in range(n):
        a=np.bincount(e[:,0],r[e[:,1]],len(r))+np.bincount(e[:,1],r[e[:,0]],len(r)); c=np.bincount(e[:,0],minlength=len(r))+np.bincount(e[:,1],minlength=len(r)); r=.5*r+.5*a/c
    return r
def head_surfaces(m,grade=4):
    from scipy.ndimage import map_coordinates, gaussian_filter, binary_opening
    B,ab,tk,T,at=m; mask=binary_opening(B>0,iterations=2); ijk=np.argwhere(mask); c=(tk@np.r_[(ijk.min(0)+ijk.max(0))/2,1])[:3]
    d,tris=_sphere(grade); r=np.arange(20,150,.5); P=c+d[:,None]*r[:,None]
    P=np.concatenate([P,np.ones(P.shape[:2]+(1,))],-1).reshape(-1,4); v=(P@np.linalg.inv(tk).T)
    bm=map_coordinates(mask.astype(np.float32),v[:,:3].T,order=1).reshape(len(d),-1)>.5
    zo=np.sqrt((at[:3,:3]**2).sum(0)); Ts=gaussian_filter(T,1./zo); s=(v@ab.T)@np.linalg.inv(at).T
    tv=map_coordinates(Ts,s[:,:3].T,order=1,cval=0).reshape(len(d),-1)
    ref=np.median(tv[bm]); last=lambda x:np.where(x.any(1),r[x.shape[1]-1-np.argmax(x[:,::-1],1)],0)
    brain=_relax(last(bm),tris,4); skin=last(tv>.2*ref)
    inner=brain+2.; skin=np.clip(skin,inner+5,inner+28); skin=_relax(skin,tris,3); skin=np.maximum(skin,inner+6)
    outer=np.minimum(inner+6,skin-2.5)
    return dict(center=c,dirs=d,tris=tris,inner=inner,outer=outer,skin=skin)
def coregister(info,S):
    from scipy.optimize import least_squares
    from scipy.spatial import cKDTree
    from scipy.spatial.transform import Rotation as R
    p=np.array([x["r"] for x in info["dig"] if int(x["kind"])!=1])*1e3; e=np.array([c["loc"][:3] for c in info["chs"]])*1e3
    tree=cKDTree(S["dirs"]); pc=(p.min(0)+p.max(0))/2
    def rad(q):
        q=q-S["center"]; n=np.linalg.norm(q,axis=1); k,i=tree.query(q/n[:,None],3); w=1/(k+1e-6); return n-(S["skin"][i]*w).sum(1)/w.sum(1)
    top=(S["dirs"]*S["skin"][:,None])[S["dirs"][:,2]>-.2]; mid=S["center"]+(top.min(0)+top.max(0))/2
    f=lambda x:rad((p-pc)@R.from_rotvec(x[:3]).as_matrix().T+mid+x[3:6]*50)-x[6]*10
    best=None
    for pitch in np.deg2rad([-40,-20,0,20,40]):
        x0=np.r_[pitch,0,0,0,0,0,.3]; o=least_squares(f,x0,loss="soft_l1",f_scale=2.,bounds=(np.r_[-1.2,-.5,-.5,-1.5,-1.5,-1.5,0],np.r_[1.2,.5,.5,1.5,1.5,1.5,.8]))
        if best is None or o.cost<best.cost: best=o
    x=best.x; M=np.eye(4); M[:3,:3]=R.from_rotvec(x[:3]).as_matrix(); M[:3,3]=mid+x[3:6]*50-M[:3,:3]@pc; M[:3,3]/=1e3
    res=f(x); return M,dict(median=np.median(np.abs(res)),p90=np.percentile(np.abs(res),90),offset=x[6]*10,pitch=np.rad2deg(x[0]),roll=np.rad2deg(x[1]),yaw=np.rad2deg(x[2]),n=len(p))
E
cat > co.py <<'E'
import afmsit as A,pickle,numpy as np,time,sys
from scipy.ndimage import map_coordinates
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
f,ax=plt.subplots(3,8,figsize=(28,11))
for i,s in enumerate(A.EEG):
    t=time.time();m=pickle.load(open(f"cache/an{s}.pkl","rb"));info=pickle.load(open(f"cache/ep{s}.pkl","rb"))["info"]
    S=A.head_surfaces(m);M,l=A.coregister(info,S);print(s,{k:round(float(v),1) for k,v in l.items()},"skull+scalp",np.percentile(S["skin"]-S["inner"],[5,50,95]).round(1),"inner r",S["inner"].mean().round(1),round(time.time()-t,1),flush=True)
    E=np.array([c["loc"][:3] for c in info["chs"]])@M[:3,:3].T*1e3+M[:3,3]*1e3;n=info["ch_names"];fid=np.array([x["r"] for x in info["dig"][:3]])@M[:3,:3].T*1e3+M[:3,3]*1e3
    print("   fid",fid.round().tolist());c=S["center"]
    B,ab,tk,T,at=m;g=np.arange(-130,130,2.);G=np.stack(np.meshgrid(g,g,indexing="ij"),-1).reshape(-1,2)
    for k,(u,w,o) in enumerate([(1,2,0),(0,2,1),(0,1,2)]):
        P=np.ones((len(G),4));P[:,u]=G[:,0]+c[u];P[:,w]=G[:,1]+c[w];P[:,o]=c[o]
        I=map_coordinates(T,((P@(at_:=np.linalg.inv(at)@ab@np.linalg.inv(tk)).T)[:,:3]).T,order=1).reshape(130,130)
        a=ax[k,i];a.imshow(I.T,origin="lower",extent=[c[u]-130,c[u]+130,c[w]-130,c[w]+130],cmap="gray",vmax=np.percentile(I,99))
        near=np.abs(S["dirs"][:,o])<.06
        for nm,col in(("inner","y"),("outer","c"),("skin","r")):
            q=c+S["dirs"][near]*S[nm][near,None];a.plot(q[:,u],q[:,w],col+".",ms=1.5)
        a.plot(E[:,u],E[:,w],"g.",ms=3);a.plot(fid[:,u],fid[:,w],"m*",ms=6);
        for q in("CZ","FPZ","OZ","T3"):
            if q in n:a.text(E[n.index(q),u],E[n.index(q),w],q,color="w",fontsize=7)
    ax[0,i].set_title(s);pickle.dump((S,M),open(f"cache/hd{s}.pkl","wb"))
plt.tight_layout();plt.savefig("co.png",dpi=50)
E
sed -i 's/^for link in/import sys\nfor link in/' glm.py
(OMP_NUM_THREADS=1 v/bin/python glm.py > glm.txt 2>&1 &); time v/bin/python co.py; tail -7 glm.txt
```

```
sub-01 {'median': 2.5, 'p90': 5.1, 'offset': 0.0, 'pitch': 7.1, 'roll': -1.8, 'yaw': -4.7, 'n': 229.0} skull+scalp [14.5 21.5 28.7] inner r 75.1 2.3
   fid [[-50.0, 79.0, 47.0], [2.0, 99.0, 51.0], [65.0, 69.0, 50.0]]
sub-02 {'median': 1.9, 'p90': 4.2, 'offset': 1.8, 'pitch': 17.3, 'roll': 6.1, 'yaw': -1.8, 'n': 187.0} skull+scalp [11.6 18.5 29.2] inner r 72.7 2.2
   fid [[-78.0, -8.0, -18.0], [5.0, 97.0, 7.0], [73.0, -10.0, -34.0]]
sub-03 {'median': 2.5, 'p90': 5.1, 'offset': 0.0, 'pitch': 26.5, 'roll': 2.6, 'yaw': -3.5, 'n': 170.0} skull+scalp [11.4 18.2 28.7] inner r 73.2 1.5
   fid [[-71.0, -1.0, -39.0], [9.0, 97.0, 8.0], [69.0, -8.0, -47.0]]
sub-04 {'median': 1.7, 'p90': 4.6, 'offset': 0.3, 'pitch': 18.4, 'roll': 0.6, 'yaw': -3.9, 'n': 214.0} skull+scalp [ 9.3 17.8 28.8] inner r 74.4 1.7
   fid [[-75.0, -11.0, -48.0], [6.0, 95.0, -13.0], [73.0, -21.0, -51.0]]
sub-05 {'median': 3.5, 'p90': 11.3, 'offset': 0.0, 'pitch': 43.5, 'roll': -28.6, 'yaw': 23.7, 'n': 168.0} skull+scalp [24.9 27.8 29.1] inner r 71.6 1.4
   fid [[-54.0, -19.0, -75.0], [-40.0, 73.0, 40.0], [76.0, 9.0, 16.0]]
sub-11 {'median': 2.3, 'p90': 4.7, 'offset': 2.8, 'pitch': 19.7, 'roll': -0.5, 'yaw': 4.6, 'n': 175.0} skull+scalp [ 8.1 12.5 28.3] inner r 72.5 1.4
   fid [[-71.0, -0.0, -32.0], [-2.0, 101.0, 4.0], [76.0, 11.0, -28.0]]
sub-13 {'median': 2.0, 'p90': 5.3, 'offset': 1.8, 'pitch': 12.7, 'roll': -4.5, 'yaw': 2.0, 'n': 163.0} skull+scalp [ 6.3 11.1 28.6] inner r 66.9 1.2
   fid [[-70.0, -10.0, -31.0], [-0.0, 85.0, -4.0], [78.0, -6.0, -19.0]]
sub-14 {'median': 2.0, 'p90': 4.2, 'offset': 3.2, 'pitch': 14.5, 'roll': 5.0, 'yaw': -7.6, 'n': 168.0} skull+scalp [ 6.   9.9 28.3] inner r 73.8 1.3
   fid [[-64.0, 13.0, -31.0], [15.0, 101.0, -13.0], [62.0, -2.0, -44.0]]

real	0m16.201s
user	0m20.824s
sys	0m1.071s
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/co.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/tv>.2\*ref/tv>.35*ref/' afmsit.py; cat >> afmsit.py <<'E'
ROIS=[f"{r}-{h}" for r in ["racc","dacc","pcc","dmpfc","dlpfc_1","dlpfc_2","dlpfc_3","dlpfc_4","dlpfc_5","dlpfc_6"] for h in ("lh","rh")]
NAMES=dict(racc="rACC",dacc="dACC",pcc="mCC",dmpfc="SFG",dlpfc_1="pMFG 1",dlpfc_2="pMFG 2",dlpfc_3="aMFG 1",dlpfc_4="aMFG 2",dlpfc_5="aIFG",dlpfc_6="pIFG")
def label_vertices(sub,roi):
    return np.loadtxt(io.StringIO(read(f"derivatives/freesurfer/{sub}/anat/label/{roi}.label").decode()),skiprows=2,usecols=0).astype(int)
def forward(sub,info,S,M,sphere=False):
    base=f"derivatives/freesurfer/{sub}/anat/surf/"
    tmp=tempfile.TemporaryDirectory(dir="/dev/shm" if os.path.isdir("/dev/shm") and os.access("/dev/shm",os.W_OK) else None); d=os.path.join(tmp.name,sub,"surf"); os.makedirs(d)
    for h in ("lh","rh"):
        for a,b in (("white","white"),("sphere.reg","sphere")): open(os.path.join(d,f"{h}.{b}"),"wb").write(read(base+f"{h}.{a}"))
    src=mne.setup_source_space(sub,spacing="oct6",surface="white",subjects_dir=tmp.name,add_dist=False); tmp.cleanup()
    trans=mne.transforms.Transform("head","mri",M)
    if sphere:
        iv=np.linalg.inv(M); c=iv[:3,:3]@(S["center"]/1e3)+iv[:3,3]
        bem=mne.make_sphere_model(r0=c,head_radius=float(np.median(S["skin"][S["dirs"][:,2]>0]))/1e3)
    else:
        from mne.io.constants import FIFF
        ids=[("skin",FIFF.FIFFV_BEM_SURF_ID_HEAD,.3),("outer",FIFF.FIFFV_BEM_SURF_ID_SKULL,.006),("inner",FIFF.FIFFV_BEM_SURF_ID_BRAIN,.3)]
        surfs=[]
        for nm,i,sg in ids:
            s=dict(rr=(S["center"]+S["dirs"]*S[nm][:,None])/1e3,tris=S["tris"].copy(),coord_frame=np.array([FIFF.FIFFV_COORD_MRI]),id=i,sigma=sg,np=len(S["dirs"]),ntri=len(S["tris"]))
            surfs.append(mne.surface.complete_surface_info(s,copy=False))
        bem=mne.make_bem_solution(surfs)
    return mne.make_forward_solution(info,trans,src,bem,meg=False,eeg=True,mindist=1.0)
def label_operators(ep,fwd,verts):
    """For each label the dSPM kernel of its vertices (normal orientation) and the sign flip of the label."""
    info=ep["info"]; t=ep["times"]; m=(t>=-.5)&(t<=0)
    e=mne.EpochsArray(ep["data"][:,:,m].astype(float),info,tmin=-.5,verbose=False)
    cov=mne.compute_covariance(e,method="shrunk",n_jobs=1)
    inv=mne.minimum_norm.make_inverse_operator(info,fwd,cov,loose=.2,depth=.8)
    inv=mne.minimum_norm.prepare_inverse_operator(inv,1,1.,"dSPM")
    ev=mne.EvokedArray(np.eye(len(info["ch_names"])),info,tmin=0,nave=1)
    stc=mne.minimum_norm.apply_inverse(ev,inv,lambda2=1.,method="dSPM",pick_ori="normal",prepared=True)
    out=[]
    for roi in ROIS:
        h=int(roi.endswith("rh")); s=inv["src"][h]; ok=np.isin(s["vertno"],verts[roi]); K=(stc.lh_data,stc.rh_data)[h][ok]
        nn=s["nn"][s["vertno"][ok]]; u,_,vt=np.linalg.svd(nn,full_matrices=False); flip=np.sign(nn@vt[0])
        out.append((K,flip))
    return out
def label_courses(X,ops):
    """pca_flip of every trial (trials x channels x times) for every label."""
    Y=np.empty((len(X),len(ops),X.shape[2]),np.float32)
    for i,x in enumerate(X):
        C=x@x.T
        for j,(K,flip) in enumerate(ops):
            w,U=np.linalg.eigh(K@C@K.T); u=U[:,-1]; w=np.maximum(w,0)
            sg=np.sign(u@flip) or 1.
            Y[i,j]=(sg*np.sqrt(w.sum())/np.sqrt(len(K))/np.sqrt(w[-1]))*((u@K)@x)
    return Y
def response_epochs(ep):
    n=int(round(3*SF))+1; k=np.round((1.5+.4+ep["trials"].rt.to_numpy()-1.5)*SF).astype(int)
    return np.stack([x[:,a:a+n] for x,a in zip(ep["data"],k)]),(np.arange(n)-(n-1)//2)/SF
E
cat > src.py <<'E'
import afmsit as A,pickle,numpy as np,time,sys,resource
s=sys.argv[1];mode=sys.argv[2];T=[time.time()];lap=lambda k:(T.append(time.time()),print(s,k,round(T[-1]-T[-2],1),flush=True))
ep=pickle.load(open(f"cache/ep{s}.pkl","rb"));ep["data"]=np.load(f"cache/ep{s}.npz")["data"];m=pickle.load(open(f"cache/an{s}.pkl","rb"))
S=A.head_surfaces(m);M,l=A.coregister(ep["info"],S);lap("coreg");print(s,{k:round(float(v),1) for k,v in l.items()})
f=A.forward(s,ep["info"],S,M,sphere=mode=="sphere");lap("fwd")
v={r:A.label_vertices(s,r) for r in A.ROIS};lap("labels")
ops=A.label_operators(ep,f,v);lap("inv");print(s,[len(k) for k,_ in ops])
R,rt=A.response_epochs(ep);Y=A.label_courses(ep["data"],ops);Yr=A.label_courses(R,ops);lap("ltc")
np.savez(f"cache/ltc_{mode}_{s}.npz",stim=Y,resp=Yr);print(s,Y.shape,Yr.shape,Y.std(),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
(OMP_NUM_THREADS=2 v/bin/python src.py sub-05 bem & OMP_NUM_THREADS=2 v/bin/python src.py sub-01 sphere & wait) 2>&1 | grep -v Warn
```

```
sub-05 coreg 1.5
sub-01 coreg 2.4
sub-01 {'median': 2.4, 'p90': 4.6, 'offset': 0.0, 'pitch': 6.2, 'roll': -1.6, 'yaw': -4.1, 'n': 229.0}
sub-01 fwd 4.5
sub-01 labels 6.6
  w = 1.0 / d
  w = np.minimum(w / limit, 1)
Traceback (most recent call last):
  File "/tmp/claude-1001/src.py", line 7, in <module>
    ops=A.label_operators(ep,f,v);lap("inv");print(s,[len(k) for k,_ in ops])
        ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/afmsit.py", line 167, in label_operators
    inv=mne.minimum_norm.make_inverse_operator(info,fwd,cov,loose=.2,depth=.8)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<decorator-gen-357>", line 12, in make_inverse_operator
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/mne/minimum_norm/inverse.py", line 2009, in make_inverse_operator
    eigen_fields, sing, eigen_leads = _safe_svd(gain, full_matrices=False)
                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/mne/fixes.py", line 89, in _safe_svd
    return linalg.svd(A, **kwargs)
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -e 's/enumerate(A.EEG)/enumerate(["sub-05","sub-01"])/' -e 's/subplots(3,8,figsize=(28,11))/subplots(3,2,figsize=(9,13))/' -e 's/;pickle.dump((S,M).*$//' co.py > co5.py; sed -i 's/co.png",dpi=50/co5.png",dpi=70/' co5.py; v/bin/python co5.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/co5.png"
}
```

```
sub-05 {'median': 3.4, 'p90': 10.6, 'offset': 0.0, 'pitch': 44.6, 'roll': -3.2, 'yaw': 4.9, 'n': 168.0} skull+scalp [16.1 27.2 29.1] inner r 71.6 1.3
   fid [[-79.0, -9.0, -46.0], [2.0, 79.0, 43.0], [81.0, 1.0, -33.0]]
sub-01 {'median': 2.4, 'p90': 4.6, 'offset': 0.0, 'pitch': 6.2, 'roll': -1.6, 'yaw': -4.1, 'n': 229.0} skull+scalp [13.8 20.7 28.7] inner r 75.1 2.1
   fid [[-51.0, 79.0, 44.0], [0.0, 100.0, 48.0], [64.0, 71.0, 47.0]]
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
s=open("afmsit.py").read()
s=s.replace("brain=_relax(last(bm),tris,4); skin=last(tv>.35*ref)","""edge=last(bm); brain=_relax(edge,tris,4)
    air=tv[(r[None]>edge[:,None]+40)&(d[:,2:]>0)&(tv>0)]; bg=np.median(air) if len(air)>100 else 0.   # some images have a nonzero background
    skin=last(tv>np.maximum(.2*ref,2*bg))""")
s=s.replace("outer=outer,skin=skin)","outer=outer,skin=skin,bg=bg/ref)")
open("afmsit.py","w").write(s)
E
sed -i 's/^for i,s in/import sys\nfor i,s in/; s/round(time.time()-t,1)/round(float(S["bg"]),2)/' co.py; v/bin/python co.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/co.png"
}
```

```
sub-01 {'median': 2.5, 'p90': 5.1, 'offset': 0.0, 'pitch': 7.1, 'roll': -1.8, 'yaw': -4.7, 'n': 229.0} skull+scalp [14.5 21.5 28.7] inner r 75.1 0.03
   fid [[-50.0, 79.0, 47.0], [2.0, 99.0, 51.0], [65.0, 69.0, 50.0]]
sub-02 {'median': 1.9, 'p90': 4.2, 'offset': 1.8, 'pitch': 17.3, 'roll': 6.1, 'yaw': -1.8, 'n': 187.0} skull+scalp [11.6 18.5 29.2] inner r 72.7 0.07
   fid [[-78.0, -8.0, -18.0], [5.0, 97.0, 7.0], [73.0, -10.0, -34.0]]
sub-03 {'median': 2.5, 'p90': 5.1, 'offset': 0.0, 'pitch': 26.5, 'roll': 2.6, 'yaw': -3.5, 'n': 170.0} skull+scalp [11.4 18.2 28.7] inner r 73.2 0.05
   fid [[-71.0, -1.0, -39.0], [9.0, 97.0, 8.0], [69.0, -8.0, -47.0]]
sub-04 {'median': 1.7, 'p90': 4.6, 'offset': 0.3, 'pitch': 18.4, 'roll': 0.6, 'yaw': -3.9, 'n': 214.0} skull+scalp [ 9.3 17.8 28.8] inner r 74.4 0.05
   fid [[-75.0, -11.0, -48.0], [6.0, 95.0, -13.0], [73.0, -21.0, -51.0]]
sub-05 {'median': 2.1, 'p90': 4.3, 'offset': 0.8, 'pitch': 24.5, 'roll': 3.1, 'yaw': 9.4, 'n': 168.0} skull+scalp [11.5 19.7 28.9] inner r 71.6 0.32
   fid [[-83.0, -23.0, -45.0], [-9.0, 97.0, 2.0], [76.0, 5.0, -48.0]]
sub-11 {'median': 2.3, 'p90': 4.7, 'offset': 2.8, 'pitch': 19.7, 'roll': -0.5, 'yaw': 4.6, 'n': 175.0} skull+scalp [ 8.1 12.5 28.3] inner r 72.5 0.01
   fid [[-71.0, -0.0, -32.0], [-2.0, 101.0, 4.0], [76.0, 11.0, -28.0]]
sub-13 {'median': 2.0, 'p90': 5.3, 'offset': 1.8, 'pitch': 12.7, 'roll': -4.5, 'yaw': 2.0, 'n': 163.0} skull+scalp [ 6.3 11.1 28.6] inner r 66.9 0.03
   fid [[-70.0, -10.0, -31.0], [-0.0, 85.0, -4.0], [78.0, -6.0, -19.0]]
sub-14 {'median': 2.0, 'p90': 4.2, 'offset': 3.2, 'pitch': 14.5, 'roll': 5.0, 'yaw': -7.6, 'n': 168.0} skull+scalp [ 6.   9.9 28.3] inner r 73.8 0.01
   fid [[-64.0, 13.0, -31.0], [15.0, 101.0, -13.0], [62.0, -2.0, -44.0]]
Shell cwd was reset to
```

Result: no output.

**Agent**

All eight heads now fit, with median misfits of 1.7 to 2.5 mm. Next I'm running source localization for everyone on a coarser mesh, plus one subject on the fine mesh for comparison.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > src.py <<'E'
import afmsit as A,pickle,numpy as np,time,sys,resource
s=sys.argv[1];g=int(sys.argv[2]);pert=float(sys.argv[3]) if len(sys.argv)>3 else 0;T=[time.time()];lap=lambda k:(T.append(time.time()),print(s,k,round(T[-1]-T[-2],1),flush=True))
ep=pickle.load(open(f"cache/ep{s}.pkl","rb"));ep["data"]=np.load(f"cache/ep{s}.npz")["data"];m=pickle.load(open(f"cache/an{s}.pkl","rb"))
M,l=A.coregister(ep["info"],A.head_surfaces(m));S=A.head_surfaces(m,g)
f=A.forward(s,ep["info"],S,M);lap("fwd")
v={r:A.label_vertices(s,r) for r in A.ROIS}
ops=A.label_operators(ep,f,v);lap("inv")
R,rt=A.response_epochs(ep);Y=A.label_courses(ep["data"],ops);Yr=A.label_courses(R,ops);lap("ltc")
np.savez(f"cache/ltc{g}_{s}.npz",stim=Y,resp=Yr);print(s,Y.shape,Yr.shape,Y.std(),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; time ( (echo "sub-14 4"; for s in 01 02 03 04 05 11 13 14; do echo "sub-$s 3"; done) | xargs -P4 -L1 v/bin/python src.py 2>&1 | grep -v -i -e warn -e "  w =" )
v/bin/python -c "
import numpy as np
a=np.load('cache/ltc3_sub-14.npz')['stim'];b=np.load('cache/ltc4_sub-14.npz')['stim']
print([round(float(np.corrcoef(a[:,j].ravel(),b[:,j].ravel())[0,1]),3) for j in range(20)])"
```

```
sub-03 fwd 20.5
sub-01 fwd 22.3
sub-02 fwd 23.2
sub-03 inv 15.0
sub-01 inv 15.1
sub-02 inv 14.9
sub-03 ltc 6.6
sub-03 (270, 20, 7106) (270, 20, 4351) 1.2637211 1.519892
sub-01 ltc 5.6
sub-01 (277, 20, 7106) (277, 20, 4351) 1.2414664 1.721704
sub-02 ltc 6.0
sub-02 (251, 20, 7106) (251, 20, 4351) 1.3154917 1.69196
sub-04 fwd 21.3
sub-11 fwd 19.9
sub-05 fwd 21.1
sub-05 inv 15.8
sub-04 inv 16.9
sub-11 inv 17.4
sub-05 ltc 7.9
sub-05 (277, 20, 7106) (277, 20, 4351) 1.2555423 1.661488
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat >> afmsit.py <<'E'
BANDS=dict(theta=(4,8),alpha=(8,15),beta=(15,30))
TERMS=["intercept","dbs","interference","dbs_x_interference","arousal","valence","trial"]
CELLS=["dbs","interference"]
STIM_T=(np.arange(7106)-2175)/SF; RESP_T=(np.arange(4351)-2175)/SF
def _cells(df): return [np.flatnonzero((df.dbs==a)&(df.interference==b)) for a in (0,1) for b in (0,1)]
def power(stim,resp,trials,normalize="methods",avg=np.mean,remove=True):
    """Non-phase-locked band power of one subject and one signal, in dB: {(lock, band): (times, trials x times)}."""
    F=np.logspace(np.log10(2),np.log10(50),25); F=F[(F>=4)&(F<=30)]; out={}
    for lock,x,t0,(a,b) in (("stim",stim,STIM_T,(-.5,2.)),("resp",resp,RESP_T,(-1.,1.))):
        x=x.astype(float)
        if remove:
            for ix in _cells(trials): x[ix]-=avg(x[ix],axis=0)
        k=int(np.argmin(np.abs(t0-a)))%14; t=t0[k::14]
        P=mne.time_frequency.tfr_array_morlet(x[:,None,k::7],SF/7,F,n_cycles=3,output="power",decim=2,zero_mean=True)[:,0]
        if normalize=="code": P=P/np.median(P,axis=-1,keepdims=True)
        if lock=="stim":
            m=(t>=-.5-1e-9)&(t<=-.1+1e-9); f=np.mean if normalize=="methods" else np.median
            base=[f(P[trials.dbs.to_numpy()==d][:,:,m],axis=(0,2)) for d in (0,1)]
        P=10*np.log10(P/np.array(base)[trials.dbs.to_numpy()][:,:,None]); c=(t>=a-1e-9)&(t<=b+1e-9)
        for n,(lo,hi) in BANDS.items(): out[lock,n]=(t[c],P[:,(F>=lo)&(F<=hi)][:,:,c].mean(1).astype(np.float32))
    return out
def lowpass(stim,resp):
    out={}
    for lock,x,t,(a,b) in (("stim",stim,STIM_T,(-.5,2.)),("resp",resp,RESP_T,(-1.,1.))):
        y=mne.filter.filter_data(x.astype(float),SF,None,15.,n_jobs=1); c=(t>=a-1e-9)&(t<=b+1e-9); out[lock]=(t[c][::3],y[...,c][...,::3].astype(np.float32))
    return out
def eeg_design(df):
    X=np.column_stack([np.ones(len(df)),df.dbs,df.interference,df.dbs*df.interference,unit(df.arousal),unit(df.valence),unit(df.trial)]).astype(float)
    return X
def _runs(T,seg,thr):
    m=np.abs(T)>thr; m=np.pad(m,((0,0),(1,1))).astype(np.int8); dd=np.diff(m,axis=1); r,s=np.nonzero(dd==1); _,e=np.nonzero(dd==-1)
    cs=np.pad(np.cumsum(T,axis=1,dtype=np.float64),((0,0),(1,0))); return r,s,e,cs[r,e]-cs[r,s],seg[s]
def cluster_test(blocks,df,seed,n_perm=1000,add_one=True,min_len=.05):
    """blocks: {key: (times, trials x times)}. Sliding regression, cluster mass permutation test, FDR within a term and a time-lock over all blocks."""
    from mne.stats import fdr_correction
    thr=1.959963984540054; X=eeg_design(df); sub=pd.factorize(df.subject)[0]; keys=list(blocks); Y=[]; seg=[]; tm=[]
    for i,k in enumerate(keys):
        t,y=blocks[k]; y=y.astype(np.float32); y=np.concatenate([y,np.zeros((len(y),1),np.float32)],1)
        for s in np.unique(sub): y[sub==s]-=y[sub==s].mean(0)
        Y.append(y); seg.append(np.full(y.shape[1],i)); tm.append(np.r_[t,np.nan])
    Y=np.concatenate(Y,1); seg=np.concatenate(seg); tm=np.concatenate(tm); G=np.linalg.inv(X.T@X); yy=(Y.astype(np.float64)**2).sum(0); dof=X.shape[0]-X.shape[1]; gd=np.sqrt(np.diag(G))
    def tval(Xp):
        XY=(Xp.astype(np.float32).T@Y).astype(np.float64); b=G@XY; mse=(yy-(b*XY).sum(0))/dof; se=gd[:,None]*np.sqrt(np.maximum(mse,1e-30)); T=b/se; T[:,np.isnan(tm)]=0; return T
    T=tval(X); r,s,e,mass,sg=_runs(T,seg,thr); rng=np.random.default_rng(seed); null=np.zeros((n_perm,len(TERMS),len(keys))); groups=[np.flatnonzero(sub==q) for q in np.unique(sub)]
    for p in range(n_perm):
        ix=np.arange(len(X))
        for g in groups: ix[g]=rng.permutation(g)
        a,_,_,m,h=_runs(tval(X[ix]),seg,thr); np.maximum.at(null[p],(a,h),np.abs(m))
    rows=[]
    for i in range(len(r)):
        c=(np.abs(mass[i])<null[:,r[i],sg[i]]).sum(); rows.append((TERMS[r[i]],)+tuple(keys[sg[i]])+(tm[s[i]],tm[e[i]-1],mass[i],(c+1)/(n_perm+1) if add_one else c/n_perm))
    R=pd.DataFrame(rows,columns=["term","lock","label","band","start","end","mass","p"]); R=R[R.end-R.start>=min_len].reset_index(drop=True); R["q"]=1.
    for _,g in R.groupby(["term","lock"]): R.loc[g.index,"q"]=fdr_correction(g.p.to_numpy())[1]
    T={k:(blocks[k][0],T[:,seg==i][:,:-1]) for i,k in enumerate(keys)}
    return R,T
E
cat > pw.py <<'E'
import afmsit as A,pickle,numpy as np,time,sys
from concurrent.futures import ProcessPoolExecutor
s,g=sys.argv[1],sys.argv[2];t=time.time()
z=np.load(f"cache/ltc{g}_{s}.npz");Y,R=z["stim"],z["resp"];tr=pickle.load(open(f"cache/ep{s}.pkl","rb"))["trials"]
o={"tr":tr}
for nm in("methods","code"): o[nm]=[A.power(Y[:,j],R[:,j],tr,nm) for j in range(20)]
o["erp"]=A.lowpass(Y,R);pickle.dump(o,open(f"cache/pw{g}_{s}.pkl","wb"));print(s,g,round(time.time()-t,1),flush=True)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
( for s in 01 02 03 04 05 11 13; do echo sub-$s 4; done | xargs -P2 -L1 v/bin/python src.py 2>&1 | grep -e Error -e resp -e ltc ) & 
( printf '%s 3\n' sub-01 sub-02 sub-03 sub-04 sub-05 sub-11 sub-13 sub-14 | xargs -P2 -L1 v/bin/python pw.py ) & wait; date -u
```

```
sub-02 3 20.4
sub-01 3 22.3
sub-03 3 24.8
sub-04 3 25.9
sub-05 3 25.2
sub-11 3 25.1
sub-13 3 25.8
sub-14 3 25.8
sub-01 ltc 3.9
sub-02 ltc 4.0
sub-03 ltc 4.1
sub-04 ltc 4.9
sub-05 ltc 4.5
sub-11 ltc 4.2
sub-13 ltc 3.9
Sat Dec 26 14:03:22 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ct.py <<'E'
import afmsit as A,pickle,numpy as np,time,sys,pandas as pd,zlib
g,kind,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);t=time.time()
O=[pickle.load(open(f"cache/pw{g}_{s}.pkl","rb")) for s in A.EEG];df=pd.concat([o["tr"] for o in O]).reset_index(drop=True)
B={}
for l in("stim","resp"):
    for j,r in enumerate(A.ROIS):
        if kind=="erp": B[l,r,"erp"]=(O[0]["erp"][l][0],np.concatenate([o["erp"][l][1][:,j] for o in O]))
        else:
            for b in A.BANDS: B[l,r,b]=(O[0][kind][j][l,b][0],np.concatenate([o[kind][j][l,b][1] for o in O]))
R,T=A.cluster_test(B,df,1,n_perm=n);pickle.dump((R,T),open(f"cache/ct{g}_{kind}.pkl","wb"))
S=R[R.q<.05].copy()
if len(S):
    S["start"]-=np.where(S.lock=="stim",.4,0);S["end"]-=np.where(S.lock=="stim",.4,0)
print("=====",g,kind,len(df),round(time.time()-t,1));print(S[S.term!="intercept"].round(3).sort_values(["term","band","lock"]).to_string())
print("uncorrected dbs theta/erp",R[(R.term=="dbs")&(R.p<.05)&R.band.isin(["theta","erp"])].round(3).to_string())
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
time (printf '%s 4\n' sub-01 sub-02 sub-03 sub-04 sub-05 sub-11 sub-13 sub-14 | xargs -P4 -L1 v/bin/python pw.py | tail -1)
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2; time (for k in "4 methods" "3 methods" "4 code" "4 erp"; do echo $k 300; done | xargs -P2 -L1 v/bin/python ct.py > ct.txt); cat ct.txt | head -150
```

```
sub-14 4 23.0

real	0m52.347s
user	3m13.365s
sys	0m9.624s

real	0m30.607s
user	1m45.259s
sys	0m3.756s
===== 4 methods 2148 14.1
              term  lock       label   band  start    end      mass      p      q
226            dbs  stim  dlpfc_1-lh  alpha  0.336  0.606    92.281  0.003  0.045
245            dbs  stim  dlpfc_4-lh   beta  0.761  1.012   -75.472  0.003  0.045
224            dbs  stim  dlpfc_1-lh  theta  0.374  0.732   103.651  0.003  0.045
251            dbs  stim  dlpfc_5-lh  theta  0.384  0.683    93.240  0.003  0.045
334   interference  stim     dacc-rh  alpha  1.243  1.398    45.411  0.013  0.047
335   interference  stim      pcc-lh  alpha  0.722  0.886   -57.679  0.010  0.041
340   interference  stim      pcc-rh  alpha  0.741  0.983   -79.471  0.003  0.019
349   interference  stim  dlpfc_1-lh  alpha  0.577  0.751   -48.821  0.010  0.041
359   interference  stim  dlpfc_2-lh  alpha  0.635  0.828   -61.443  0.003  0.019
[... 140 more lines not kept]
```

**Agent**

Good news: with a rebuilt head model, left aIFG and pMFG 1 show positive DBS theta clusters in the decision period. Now comparing DBS and interference effects across the variants.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > show.py <<'E'
import pickle,numpy as np,sys
for g,k in((4,"methods"),(3,"methods"),(4,"code"),(4,"erp")):
    R,T=pickle.load(open(f"cache/ct{g}_{k}.pkl","rb"));R=R.copy();o=np.where(R.lock=="stim",.4,0);R["start"]-=o;R["end"]-=o
    print("==",g,k);q=R[(R.term.isin(["dbs","interference","dbs_x_interference","valence","arousal"]))&(R.q<.05)]
    if k!="erp": q=q[~((q.term=="interference")&(q.band!="theta"))]
    print(q.round(3).to_string(header=False))
    u=R[(R.term=="dbs")&(R.band!="alpha")&(R.band!="beta")&(R.p<.05)&(R.q>=.05)];print("-- unc dbs");print(u.round(3).to_string(header=False))
E
v/bin/python show.py
```

```
== 4 methods
224  dbs  stim  dlpfc_1-lh  theta  0.374  0.732  103.651  0.003  0.045
226  dbs  stim  dlpfc_1-lh  alpha  0.336  0.606   92.281  0.003  0.045
245  dbs  stim  dlpfc_4-lh   beta  0.761  1.012  -75.472  0.003  0.045
251  dbs  stim  dlpfc_5-lh  theta  0.384  0.683   93.240  0.003  0.045
-- unc dbs
209  dbs  stim     dacc-lh  theta  0.259  0.432   51.087  0.043  0.130
210  dbs  stim     dacc-lh  theta  0.510  0.703   54.018  0.033  0.106
213  dbs  stim     dacc-rh  theta  0.529  0.799   78.370  0.010  0.060
215  dbs  stim      pcc-lh  theta  0.432  0.626   57.945  0.027  0.090
217  dbs  stim    dmpfc-lh  theta -0.157  0.143   81.916  0.010  0.060
254  dbs  stim  dlpfc_5-rh  theta  0.181  0.346   51.445  0.050  0.142
256  dbs  stim  dlpfc_6-lh  theta  0.394  0.674   75.029  0.013  0.064
259  dbs  stim  dlpfc_6-rh  theta  0.123  0.374   83.301  0.013  0.064
263  dbs  resp     dacc-lh  theta -0.498 -0.189   78.552  0.013  0.135
267  dbs  resp     dacc-rh  theta -0.469  0.081  157.015  0.003  0.053
275  dbs  resp    dmpfc-lh  theta -0.508 -0.324   53.839  0.033  0.146
279  dbs  resp    dmpfc-rh  theta -0.073  0.159   57.947  0.050  0.162
313  dbs  resp  dlpfc_5-rh  theta -0.440 -0.276   49.436  0.043  0.154
320  dbs  resp  dlpfc_6-rh  theta -0.450 -0.228   75.243  0.020  0.135
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > sens.py <<'E'
import afmsit as A,pickle,numpy as np,pandas as pd,time
P={};E={};tr=[]
for s in A.EEG:
    ep=pickle.load(open(f"cache/ep{s}.pkl","rb"));ep["data"]=np.load(f"cache/ep{s}.npz")["data"];n=ep["info"]["ch_names"];t=ep["trials"];tr.append(t)
    R,_=A.response_epochs(ep)
    p=A.power(ep["data"][:,n.index("FZ")],R[:,n.index("FZ")],t);pc=A.power(ep["data"][:,n.index("FZ")],R[:,n.index("FZ")],t,"code");e=A.lowpass(ep["data"][:,n.index("FCZ")]*1e6,R[:,n.index("FCZ")]*1e6)
    for k in p:P.setdefault(k,[]).append(p[k]);P.setdefault(k+("c",),[]).append(pc[k])
    for k in e:E.setdefault(k,[]).append(e[k])
df=pd.concat(tr).reset_index(drop=True);c=lambda L:(L[0][0],np.concatenate([x[1] for x in L]))
pickle.dump((P,E,df),open("cache/sens.pkl","wb"))
def show(R,n):
    R=R.copy();o=np.where(R.lock=="stim",.4,0);R["start"]-=o;R["end"]-=o;print("==",n);print(R[R.term.isin(["dbs","interference","dbs_x_interference"])&(R.p<.1)].round(3).to_string())
t=time.time()
show(A.cluster_test({(k[0],"FZ",k[1]):c(P[k]) for k in P if len(k)==2},df,1,1000,False)[0],"Fz methods");print(time.time()-t)
show(A.cluster_test({(k[0],"FZ",k[1]):c(P[k]) for k in P if len(k)==3},df,1,1000,False)[0],"Fz code")
R,T=A.cluster_test({(k,"FCZ","erp"):c(E[k]) for k in E},df,1,1000,False);show(R,"FCz")
y=c(E["stim"]);x=y[1]
for a in(0,.2,.3,.4,.5,.6,.8):
    m=(y[0]-.4>=a)&(y[0]-.4<a+.05);print(a,[round(float(x[(df.interference==i)][:,m].mean()),2) for i in(0,1)])
R,T=pickle.load(open("cache/ct4_erp.pkl","rb"));R=R.copy();o=np.where(R.lock=="stim",.4,0);R["start"]-=o;R["end"]-=o
print(R[(R.term=="interference")&(R.p<.2)].round(3).to_string())
E
time v/bin/python sens.py
```

```
== Fz methods
            term  lock label   band  start    end     mass      p      q
18           dbs  stim    FZ  theta -0.012  0.268   72.335  0.008  0.024
19           dbs  stim    FZ  theta  0.529  0.674   43.897  0.068  0.102
20           dbs  resp    FZ  theta -0.720 -0.286  135.706  0.001  0.005
21           dbs  resp    FZ  theta -0.044  0.120   43.028  0.083  0.138
23           dbs  resp    FZ  alpha -0.459 -0.305   44.699  0.010  0.025
25  interference  stim    FZ  theta  1.070  1.243   44.583  0.067  0.100
28  interference  stim    FZ   beta  0.664  0.732  -20.246  0.046  0.100
29  interference  stim    FZ   beta  0.799  0.877  -25.418  0.015  0.090
30  interference  stim    FZ   beta  1.330  1.398   19.913  0.053  0.100
31  interference  resp    FZ  theta -1.000 -0.836   57.083  0.027  0.036
32  interference  resp    FZ  alpha  0.313  0.487   48.438  0.004  0.012
33  interference  resp    FZ  alpha  0.506  0.641   47.133  0.006  0.012
34  interference  resp    FZ   beta -0.257 -0.199  -15.513  0.088  0.088
1.2656011581420898
== Fz code
            term  lock label   band  start    end     mass      p      q
5            dbs  stim    FZ  theta -0.186  0.268  122.263  0.000  0.000
6            dbs  stim    FZ  theta  0.529  0.722   58.537  0.023  0.023
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import inspect,mne.morph as m;print(inspect.getsource(m._hemi_morph)[:2600]);print(m.grade_to_tris.__name__ if hasattr(m,"grade_to_tris") else "")
import mne;print(mne.__version__)
E
v/bin/python - <<'E'
s=open("/tmp/claude-1001/afmsit.py").read()
s=s.replace('surface="white",subjects_dir=tmp.name,add_dist=False)','surface="white",subjects_dir=tmp.name,add_dist="patch")')
s=s.replace('def label_operators(ep,fwd,verts):','''def _smoother(src,steps=25):
    """Weights that spread the values at a hemisphere's source vertices over the cortical mesh in `steps` steps and read them at the same vertices."""
    from scipy.sparse import coo_matrix
    n=src["np"]; e=np.concatenate([src["tris"][:,[a,b]] for a,b in ((0,1),(1,2),(2,0),(1,0),(2,1),(0,2))]); A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)).tocsr(); A.data[:]=1; A=A+__import__("scipy.sparse",fromlist=["eye"]).eye(n,format="csr")
    v=src["vertno"]; m=len(v); D=coo_matrix((np.ones(m),(v,np.arange(m))),shape=(n,m)).tocsr(); use=np.zeros(n); use[v]=1
    for _ in range(steps):
        c=A@use; D=A@D; D=D.multiply(np.where(c>0,1/np.maximum(c,1),0)[:,None]).tocsr(); use=(c>0).astype(float)
    return D[v]
def label_operators(ep,fwd,verts,smooth=25):''')
s=s.replace('''    out=[]
    for roi in ROIS:
        h=int(roi.endswith("rh")); s=inv["src"][h]; ok=np.isin(s["vertno"],verts[roi]); K=(stc.lh_data,stc.rh_data)[h][ok]''','''    out=[]; data=[stc.lh_data,stc.rh_data]
    if smooth: data=[_smoother(inv["src"][h],smooth)@data[h] for h in (0,1)]
    for roi in ROIS:
        h=int(roi.endswith("rh")); s=inv["src"][h]; ok=np.isin(s["vertno"],verts[roi]); K=np.asarray(data[h][ok])''')
open("/tmp/claude-1001/afmsit.py","w").write(s)
E
cat > src.py <<'E'
import afmsit as A,pickle,numpy as np,time,sys,resource
s=sys.argv[1];g=int(sys.argv[2]);T=[time.time()];lap=lambda k:(T.append(time.time()),print(s,k,round(T[-1]-T[-2],1),flush=True))
ep=pickle.load(open(f"cache/ep{s}.pkl","rb"));ep["data"]=np.load(f"cache/ep{s}.npz")["data"];m=pickle.load(open(f"cache/an{s}.pkl","rb"))
M,l=A.coregister(ep["info"],A.head_surfaces(m));S=A.head_surfaces(m,g)
f=A.forward(s,ep["info"],S,M);lap("fwd");pickle.dump(f,open(f"cache/fwd{g}_{s}.pkl","wb"))
v={r:A.label_vertices(s,r) for r in A.ROIS}
for sm,tag in((25,"s"),(0,"n")):
    ops=A.label_operators(ep,f,v,sm);lap("inv")
    R,rt=A.response_epochs(ep);np.savez(f"cache/ltc{g}{tag}_{s}.npz",stim=A.label_courses(ep["data"],ops),resp=A.label_courses(R,ops))
lap("ltc")
E
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2; for s in sub-01 sub-14; do echo $s 3; done | xargs -P2 -L1 v/bin/python src.py 2>&1 | grep -v -i warn; free -g | head -2; date -u
```

```
def _hemi_morph(tris, vertices_to, vertices_from, smooth, maps, warn):
    from scipy import sparse

    _validate_type(smooth, (str, None, "int-like"), "smoothing steps")
    if len(vertices_from) == 0:
        return sparse.csr_array((len(vertices_to), 0))
    e = mesh_edges(tris)
    e.data[e.data == 2] = 1
    n_vertices = e.shape[0]
    e += sparse.eye_array(n_vertices, format="csr")
    if isinstance(smooth, str):
        _check_option("smooth", smooth, ("nearest",), extra=" when used as a string.")
        mm = _surf_nearest(vertices_from, e).tocsr()
    elif smooth == 0:
        mm = sparse.csc_array(
            (
                np.ones(len(vertices_from)),  # data, indices, indptr
                vertices_from,
                np.arange(len(vertices_from) + 1),
            ),
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import pickle,afmsit as A,numpy as np
from mne.morph import _hemi_morph
f=pickle.load(open("cache/fwd3_sub-14.pkl","rb"));s=f["src"][0]
a=A._smoother(s).toarray();b=_hemi_morph(s["tris"],s["vertno"],s["vertno"],25,None,False).toarray();print("smoother against MNE's",a.shape,abs(a-b).max(),a.sum(1).min())
E
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2; time (printf '%s 4\n' sub-01 sub-02 sub-03 sub-04 sub-05 sub-11 sub-13 sub-14 | xargs -P2 -L1 v/bin/python src.py 2>&1 | grep -e fwd -e rror); date -u
```

```
smoother against MNE's (4098, 4098) 8.881784197001252e-16 0.9999999999999984
sub-01 fwd 104.0
sub-02 fwd 106.2
sub-03 fwd 99.6
sub-04 fwd 98.1
sub-05 fwd 98.8
sub-11 fwd 96.0
sub-14 fwd 97.3
sub-13 fwd 98.0

real	9m38.265s
user	24m57.037s
sys	0m34.073s
Sat Dec 26 14:16:41 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; time (for s in 01 02 03 04 05 11 13 14; do echo sub-$s 4s; done | xargs -P4 -L1 v/bin/python pw.py|tail -1)
sed -i 's/((4,"methods"),(3,"methods"),(4,"code"),(4,"erp"))/[(a.split(",")[0],a.split(",")[1]) for a in sys.argv[1:]]/' show.py
time (printf '%s 1000\n' "4s methods" "4s code" "4s erp" | xargs -P3 -L1 v/bin/python ct.py >ct.txt); v/bin/python show.py 4s,methods 4s,code 4s,erp
```

```
sub-14 4s 23.5

real	0m52.203s
user	3m14.123s
sys	0m9.367s

real	1m19.460s
user	3m20.611s
sys	0m3.589s
== 4s methods
217      dbs  stim     racc-lh  theta  0.085  0.529  122.425  0.002  0.018
220      dbs  stim     racc-rh  theta  0.220  0.809  161.235  0.001  0.016
221      dbs  stim     racc-rh   beta  0.761  0.838  -23.782  0.008  0.044
222      dbs  stim     dacc-lh  theta  0.249  0.539   83.615  0.009  0.044
227      dbs  stim     dacc-rh  theta  0.529  0.780   81.204  0.002  0.018
238      dbs  stim  dlpfc_1-lh  theta -0.234  0.172  132.412  0.001  0.016
239      dbs  stim  dlpfc_1-lh  theta  0.365  0.761  117.438  0.003  0.024
241      dbs  stim  dlpfc_1-lh  alpha -0.089  0.133   64.329  0.002  0.018
242      dbs  stim  dlpfc_1-lh  alpha  0.162  0.693  145.558  0.001  0.016
247      dbs  stim  dlpfc_1-rh  alpha  1.253  1.408  -53.532  0.005  0.032
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://raw.githubusercontent.com/mne-tools/mne-python/v0.12.0/mne/label.py > old_label.py; curl -s https://raw.githubusercontent.com/mne-tools/mne-python/v0.12.0/mne/source_estimate.py > old_se.py; curl -s https://raw.githubusercontent.com/mne-tools/mne-python/v0.12.0/mne/filter.py > old_f.py; wc -l old_*.py; sed -n '/^def label_sign_flip/,/^def /p' old_label.py; sed -n '/^def _gen_extract/,/^def /p' old_se.py | head -150; sed -n '/^def low_pass_filter/,/return/p' old_f.py | head -80; v/bin/python -c "
import inspect,mne;print(inspect.getsource(mne.label.label_sign_flip)[-900:])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p oldmne; cd oldmne; u=$(curl -s https://pypi.org/pypi/mne/0.12.0/json | python3 -c "import json,sys;print([x['url'] for x in json.load(sys.stdin)['urls']][0])"); echo $u; curl -sO $u; ls -la; tar xzf *.tar.gz 2>/dev/null || python3 -m zipfile -e *.whl x; cd $TMPDIR; D=$(find oldmne -path '*mne/label.py' | head -1 | xargs dirname); sed -n '/^def label_sign_flip/,/^def /p' $D/label.py; sed -n '/^def _gen_extract/,/^def /p' $D/source_estimate.py | sed -n '30,140p'; sed -n '/^def low_pass_filter/,/return/p' $D/filter.py | grep -v '^    \.\.' | tail -45; v/bin/python -c "
import inspect;from mne.label import label_sign_flip as f;print(inspect.getsource(f)[-700:])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
p="/tmp/claude-1001/afmsit.py";s=open(p).read()
a=s.index("def label_operators(");b=s.index("def label_courses(")
s=s[:a]+'''def template_points(sub,src):
    """For each of the 4098 octahedral points of the registration sphere (the fsaverage oct-6 source space), the index of the subject's source vertex there."""
    from mne.surface import _tessellate_sphere_surf
    from scipy.spatial import cKDTree
    import nibabel as nib
    P=_tessellate_sphere_surf(6)["rr"]; P=P/np.linalg.norm(P,axis=1)[:,None]; out=[]
    for h,s in zip(("lh","rh"),src):
        d,q=_tmp(read(f"derivatives/freesurfer/{sub}/anat/surf/{h}.sphere.reg"),"x.sphere"); r=nib.freesurfer.read_geometry(q)[0]; r=r/np.linalg.norm(r,axis=1)[:,None]
        out.append(cKDTree(r[s["vertno"]]).query(P)[1])
    return out
def source_kernel(sub,ep,fwd,smooth=25):
    """The dSPM kernel (normal orientation, lambda2 = 1) at the template points, with the normals and label membership there."""
    info=ep["info"]; t=ep["times"]; m=(t>=-.5)&(t<=0); mn=mne.minimum_norm
    e=mne.EpochsArray(ep["data"][:,:,m].astype(float),info,tmin=-.5)
    cov=mne.compute_covariance(e,method="shrunk",n_jobs=1); inv=mn.make_inverse_operator(info,fwd,cov,loose=.2,depth=.8); pts=template_points(sub,inv["src"])
    stc=mn.apply_inverse(mne.EvokedArray(np.eye(len(info["ch_names"])),info,tmin=0,nave=1),mn.prepare_inverse_operator(inv,1,1.,"dSPM"),lambda2=1.,method="dSPM",pick_ori="normal",prepared=True)
    data=[stc.lh_data,stc.rh_data]
    if smooth: data=[_smoother(s,smooth)@d for s,d in zip(inv["src"],data)]
    member={r:np.isin(inv["src"][int(r.endswith("rh"))]["vertno"],label_vertices(sub,r))[pts[int(r.endswith("rh"))]] for r in ROIS}
    return dict(K=[np.asarray(d)[q].astype(np.float32) for d,q in zip(data,pts)],nn=[s["nn"][s["vertno"]][q] for s,q in zip(inv["src"],pts)],member=member)
def label_operators(kernels):
    """Per subject and label the kernel of the label's template points and its sign flip. A point is in a label when it is in half of the subjects' labels;
    the flip comes from the subjects' mean normals, so that it is the same for all, as with one template surface."""
    ks=list(kernels.values()); ops={s:[] for s in kernels}
    for r in ROIS:
        h=int(r.endswith("rh")); ix=np.flatnonzero(np.mean([k["member"][r] for k in ks],0)>=.5); nn=np.mean([k["nn"][h][ix] for k in ks],0); nn/=np.linalg.norm(nn,axis=1)[:,None]
        d=nn@np.linalg.svd(nn,full_matrices=False)[2][0]; flip=np.sign(d*(np.sign(d.mean()) or 1))
        for s,k in kernels.items(): ops[s].append((k["K"][h][ix].astype(float),flip))
    return ops
'''+s[b:]
open(p,"w").write(s)
E
cat > ker.py <<'E'
import afmsit as A,pickle,numpy as np,sys
s,g,sm=sys.argv[1],sys.argv[2],int(sys.argv[3])
ep=pickle.load(open(f"cache/ep{s}.pkl","rb"));ep["data"]=np.load(f"cache/ep{s}.npz")["data"]
pickle.dump(A.source_kernel(s,ep,pickle.load(open(f"cache/fwd{g}_{s}.pkl","rb")),sm),open(f"cache/ker{g}_{sm}_{s}.pkl","wb"))
E
cat > ltc.py <<'E'
import afmsit as A,pickle,numpy as np,sys
s,g,sm,tag=sys.argv[1:5];ks={q:pickle.load(open(f"cache/ker{g}_{sm}_{q}.pkl","rb")) for q in A.EEG};ops=A.label_operators(ks)[s]
if s=="sub-01":print([len(o[1]) for o in ops],[round(float(o[1].mean()),2) for o in ops])
ep=pickle.load(open(f"cache/ep{s}.pkl","rb"));ep["data"]=np.load(f"cache/ep{s}.npz")["data"];R,_=A.response_epochs(ep)
np.savez(f"cache/ltc{tag}_{s}.npz",stim=A.label_courses(ep["data"],ops),resp=A.label_courses(R,ops))
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; S="sub-01 sub-02 sub-03 sub-04 sub-05 sub-11 sub-13 sub-14"; time (for s in $S; do echo $s 4 25; done | xargs -P4 -L1 v/bin/python ker.py 2>&1 | grep -i error); time (for s in $S; do echo $s 4 25 T; done | xargs -P4 -L1 v/bin/python ltc.py)
```

**Agent calls Bash**

```bash
cd $TMPDIR; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1;time (for s in 01 02 03 04 05 11 13 14; do echo sub-$s T; done | xargs -P4 -L1 v/bin/python pw.py|tail -1)
(printf '%s 1000\n' "T methods" "T code" "T erp" | xargs -P3 -L1 v/bin/python ct.py >ct.txt); v/bin/python show.py T,methods T,code T,erp; date -u
```

```
real	1m10.372s
user	3m11.422s
sys	0m19.337s
[40, 31, 56, 47, 63, 64, 60, 64, 71, 71, 55, 38, 42, 35, 47, 47, 52, 41, 47, 42] [0.95, 1.0, 0.96, 0.66, 0.78, 0.69, 0.97, 0.94, 0.58, 0.44, 0.89, 0.21, 0.43, -0.03, 0.53, 0.96, 0.42, 0.22, 0.15, 0.43]

real	0m17.977s
user	1m7.110s
sys	0m3.423s
Shell cwd was reset to
```

```
sub-11 T 24.6

real	0m52.420s
user	3m14.792s
sys	0m9.540s
== T methods
215      dbs  stim     racc-lh  theta  0.152  0.519   99.560  0.003  0.020
219      dbs  stim     racc-rh  theta  0.172  0.809  175.405  0.001  0.013
226      dbs  stim     dacc-rh  theta  0.529  0.780   80.697  0.002  0.020
236      dbs  stim  dlpfc_1-lh  theta -0.195  0.172  119.340  0.001  0.013
237      dbs  stim  dlpfc_1-lh  theta  0.346  0.925  163.696  0.001  0.013
239      dbs  stim  dlpfc_1-lh  alpha -0.012  0.490  137.427  0.001  0.013
240      dbs  stim  dlpfc_1-lh  alpha  0.510  0.703   61.519  0.003  0.020
245      dbs  stim  dlpfc_1-rh  alpha  1.234  1.398  -56.981  0.003  0.020
249      dbs  stim  dlpfc_2-lh   beta  1.292  1.408  -34.004  0.003  0.020
269      dbs  stim  dlpfc_5-lh  theta  0.346  0.664  109.892  0.001  0.013
290      dbs  resp     dacc-rh  theta -0.488 -0.208   92.566  0.002  0.028
291      dbs  resp     dacc-rh  theta -0.150  0.159   86.633  0.005  0.039
296      dbs  resp      pcc-rh  theta -0.401  0.014  114.099  0.001  0.018
300      dbs  resp  dlpfc_1-lh  theta -0.749 -0.334  144.101  0.001  0.018
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat >> afmsit.py <<'E'
REST=["sub-01","sub-02","sub-04","sub-09","sub-14"]
def rest_epochs(sub,state,way):
    """Fz, 1 s windows of eyes-open rest. way 'methods': the first 60 windows without artifact; 'code': the 60 windows from 1 to 61 s, 0.2 s longer, minus those with artifact."""
    b=f"{sub}/eeg/{sub}_task-rest_acq-dbs{state}_"; raw=mne.io.read_raw_fif(io.BytesIO(read(b+"eeg.fif")),preload=True)
    ch=tsv(b+"channels.tsv"); bad=sorted((set(ch.name[ch.status=="bad"])|set(raw.info["bads"]))&set(raw.ch_names)); raw.info["bads"]=bad
    dur=raw.times[-1]; raw.pick("eeg",exclude="bads"); raw.set_eeg_reference("average",projection=False)
    raw.filter(.5,50,l_trans_bandwidth=.25,h_trans_bandwidth=1.,filter_length="20s")
    X=raw._data; pre=int(.2*SF) if way=="code" else 0; n=int(SF); E=[]; rejected=0; fz=raw.ch_names.index("FZ")
    for k in range(1,61 if way=="code" else int(dur)-1):
        x=X[:,int(k*SF)-pre:int(k*SF)+n]
        if np.ptp(x,axis=1).max()>150e-6: rejected+=1; continue
        E.append(x[fz]-(x[fz,:pre].mean() if pre else 0))
        if len(E)==60: break
    P,f=mne.time_frequency.psd_array_multitaper(np.array(E),SF,fmin=.5,fmax=30.)
    return dict(psd=P,freqs=f,n=len(E),rejected=rejected,duration=dur,bads=bad)
def topography(ep):
    """Trial-averaged Morlet power at 4, 6 and 8 Hz (3 cycles) after removing the evoked response, all channels (trial sum, count)."""
    X=ep["data"]; R,_=response_epochs(ep); out={}
    for lock,x in (("stim",X),("resp",R)):
        x=x[:,:,(8 if lock=="stim" else 11)::7].astype(float)
        for ix in _cells(ep["trials"]): x[ix]-=x[ix].mean(0)
        P=0
        for c in range(0,len(x),40): P=P+mne.time_frequency.tfr_array_morlet(x[c:c+40],SF/7,np.array([4.,6.,8.]),n_cycles=3,output="power",decim=2,zero_mean=True).sum(0)
        out[lock]=P
    return out,ep["info"]["ch_names"],len(X)
E
cat > rest.py <<'E'
import afmsit as A,numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import mannwhitneyu
J=[(s,st,w) for w in("methods","code") for s in A.REST for st in("off","on")]
with ProcessPoolExecutor(4) as ex: R=dict(zip(J,ex.map(A.rest_epochs,*zip(*J))))
for w in("methods","code"):
    v=[]
    for s in A.REST:
        a,b=R[s,"off",w],R[s,"on",w];m=(a["freqs"]>=4)&(a["freqs"]<=8)
        ea,eb=a["psd"][:,m].mean(1),b["psd"][:,m].mean(1);d=lambda r:(10*np.log10(np.median(r["psd"],0)))[m].mean();v.append((d(a),d(b)))
        print(w,s,a["n"],b["n"],a["rejected"],b["rejected"],round(a["duration"]),round(b["duration"]),"dB off,on",np.round(v[-1],2),"U p",mannwhitneyu(ea,eb,alternative="two-sided").pvalue.round(4),a["bads"],b["bads"])
    v=np.array(v);print(w,mannwhitneyu(v[:,0],v[:,1],alternative="greater",method="asymptotic"),mannwhitneyu(v[:,0],v[:,1],alternative="two-sided"),"diff",(v[:,0]-v[:,1]).round(2))
E
cat > topo.py <<'E'
import afmsit as A,pickle,numpy as np
from concurrent.futures import ProcessPoolExecutor
def one(s):
    ep=pickle.load(open(f"cache/ep{s}.pkl","rb"));ep["data"]=np.load(f"cache/ep{s}.npz")["data"];return A.topography(ep)
if __name__=="__main__":
    with ProcessPoolExecutor(2) as ex:R=list(ex.map(one,A.EEG))
    ch=[c for c in R[0][1] if all(c in r[1] for r in R)];N=sum(r[2] for r in R);print(len(ch));b=None
    for l,t0,(a,z) in(("stim",A.STIM_T[8::14],(.4,.8)),("resp",A.RESP_T[11::14],(-.2,.2))):
        P=sum(r[0][l][[r[1].index(c) for c in ch]] for r in R)/N
        if b is None:b=np.median(P[:,:,(t0>=-.5)&(t0<=-.1)],-1,keepdims=True)
        d=np.median(10*np.log10(P/b),1)[:,(t0>a)&(t0<z)].mean(1);o=np.argsort(-d);print(l,[(ch[i],round(float(d[i]),2)) for i in o[:10]],"min",d.min().round(2))
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; v/bin/python topo.py & time v/bin/python rest.py; wait
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > prof.py <<'E'
import afmsit as A,pickle,cProfile,pstats
s="sub-14";m=pickle.load(open(f"cache/an{s}.pkl","rb"));info=pickle.load(open(f"cache/ep{s}.pkl","rb"))["info"];M,_=A.coregister(info,A.head_surfaces(m));S=A.head_surfaces(m,4)
p=cProfile.Profile();p.enable();A.forward(s,info,S,M);p.disable();pstats.Stats(p).sort_stats("tottime").print_stats(8)
E
OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 v/bin/python prof.py | tail -14
```

```
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
    return [fn(*args) for args in chunk]
            ^^^^^^^^^
  File "/tmp/claude-1001/afmsit.py", line 273, in rest_epochs
    ch=tsv(b+"channels.tsv"); bad=sorted((set(ch.name[ch.status=="bad"])|set(raw.info["bads"]))&set(raw.ch_names)); raw.info["bads"]=bad
                                                      ^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/generic.py", line 6434, in __getattr__
    return object.__getattribute__(self, name)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'DataFrame' object has no attribute 'status'
"""

The above exception was the direct cause of the following exception:

[... 28 more lines not kept]
```

```
Ordered by: internal time
   List reduced from 3535 to 8 due to restriction <8>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
   387726   22.014    0.000   22.014    0.000 {method 'reduce' of 'numpy.ufunc' objects}
        5   14.380    2.876   14.381    2.876 /tmp/claude-1001/v/lib/python3.12/site-packages/numpy/linalg/_linalg.py:547(inv)
    51200   12.643    0.000   44.918    0.001 /tmp/claude-1001/v/lib/python3.12/site-packages/mne/bem.py:133(_lin_pot_coeff)
   204800    5.481    0.000    5.481    0.000 /tmp/claude-1001/v/lib/python3.12/site-packages/mne/_surface_numba.py:27(_fast_cross_nd_sum)
   153600    4.487    0.000    5.179    0.000 /tmp/claude-1001/v/lib/python3.12/site-packages/mne/bem.py:122(_calc_beta)
        2    3.917    1.959   49.031   24.516 /tmp/claude-1001/v/lib/python3.12/site-packages/mne/bem.py:215(_fwd_bem_lin_pot_coeff)
   153603    3.445    0.000    3.445    0.000 {built-in method numpy._core._multiarray_umath.c_einsum}
     3885    2.475    0.001    2.475    0.001 {method 'read' of '_ssl._SSLSocket' objects}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q --python v/bin/python numba; v/bin/python get.py sub-01/eeg/sub-01_task-rest_acq-dbsoff_channels.tsv | head -5; sed -i 's/bad=sorted((set(ch.name\[ch.status=="bad"\])|set(raw.info\["bads"\]))/bad=sorted((set(ch.name[ch.status=="bad"] if "status" in ch else [])|set(raw.info["bads"]))/' afmsit.py; (OMP_NUM_THREADS=2 v/bin/python prof.py | head -3) & OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python rest.py; wait
```

```
===== sub-01/eeg/sub-01_task-rest_acq-dbsoff_channels.tsv 2251
name	type	units	sampling_frequency	low_cutoff	high_cutoff	notch
GateIn	TRIG	n/a	1450.0	n/a	n/a	n/a
Trig1	TRIG	n/a	1450.0	n/a	n/a	n/a
Trig2	TRIG	n/a	1450.0	n/a	n/a	n/a
methods sub-01 60 58 1 11 77 71 dB off,on [-90.04 -90.96] U p 0.0223 ['C6'] ['C6']
methods sub-02 60 56 2 14 78 73 dB off,on [-89.15 -89.71] U p 0.0489 ['C2'] ['C2']
methods sub-04 60 55 8 4 94 61 dB off,on [-87.51 -89.28] U p 0.0 ['C2'] ['CP3']
methods sub-09 54 54 19 19 76 75 dB off,on [-88.69 -90.42] U p 0.0 ['C2'] ['C2']
methods sub-14 60 60 14 11 93 106 dB off,on [-84.72 -83.96] U p 0.0005 [] []
methods MannwhitneyuResult(statistic=np.float64(18.0), pvalue=np.float64(0.1481349357421432)) MannwhitneyuResult(statistic=np.float64(18.0), pvalue=np.float64(0.30952380952380953)) diff [ 0.92  0.55  1.76  1.73 -0.76]
code sub-01 59 49 1 11 77 71 dB off,on [-90.48 -91.58] U p 0.0228 ['C6'] ['C6']
code sub-02 58 45 2 15 78 73 dB off,on [-89.36 -89.98] U p 0.071 ['C2'] ['C2']
code sub-04 52 56 8 4 94 61 dB off,on [-87.65 -89.92] U p 0.0 ['C2'] ['CP3']
code sub-09 45 40 15 20 76 75 dB off,on [-89.27 -90.87] U p 0.0 ['C2'] ['C2']
code sub-14 43 48 17 12 93 106 dB off,on [-84.79 -84.67] U p 0.4867 [] []
code MannwhitneyuResult(statistic=np.float64(18.0), pvalue=np.float64(0.1481349357421432)) MannwhitneyuResult(statistic=np.float64(18.0), pvalue=np.float64(0.30952380952380953)) diff [ 1.1   0.61  2.27  1.6  -0.11]
         30097695 function calls (28725478 primitive calls) in 92.132 seconds

   Ordered by: internal time
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p entries/widge-2019; cd $TMPDIR; v/bin/python - <<'E'
s=open("/tmp/claude-1001/afmsit.py").read()
s=s.replace('''"""Loading and measures for OpenNeuro ds001784 (Widge et al. 2019)."""
import functools, io, os, tempfile
''','''"""Loading and measures for OpenNeuro ds001784, snapshot 1.1.2 (Widge et al. 2019, doi:10.1038/s41467-019-09557-4).

Where the parameters come from. "Criterion" is the claims file, which cites the paper; "code" is
github.com/mghneurotherapeutics/EMOTE-afMSIT at 16347125634f584175dcb16427db6a99740319fd.
- behavior: exclusions as in the criterion of fig1c-interference-slows-rt (code, Preprocessing, cell 1).
- gamma_glmm: maximum likelihood with a random intercept (Methods, Statistical analysis, behavior). The software of the
  paper is not named; adaptive quadrature with 11 nodes is a standard choice.
- stimulus_epochs, response_epochs: filter, projections, rejection, baseline and windows of code, Preprocessing, cell 15.
  The picture-to-MSIT interval is taken as 0.4 s, as there; the triggers give 0.416 s.
- head_surfaces, coregister, forward: SUBSTITUTES. The paper's head models and coregistration are not deposited (README of
  derivatives/freesurfer). The three shells are made here from the deposited brain.mgz and defaced T1w image, and the digitized
  points are fitted to the scalp. Skull at 2 to 8 mm outside the brain mask is an assumption. Source space (oct-6, patch
  statistics) and mesh (ico-4) follow that README; loose 0.2, depth 0.8 and the shrunk covariance follow the Methods.
- source_kernel, template, label_courses: dSPM, SNR 1, normal orientation, mapping to the template with 25 smoothing steps and
  pca_flip (Methods, EEG source localization; code, Primary, cell 7, and Preprocessing, cell 17). fsaverage is not in the
  dataset; its oct-6 points are taken on the deposited registration spheres and its normals as the subjects' mean normals.
- power, lowpass, cluster_test: criterion of fig3c-dbs-theta-aifg-stim and fig4c-dacc-erp-interference. Decimation by 7
  before the wavelets (207 Hz, after the 50 Hz filter) cannot change a result.
- rest_epochs: criterion of figs4b-resting-theta-unchanged (code, figures_02, cell 14).
"""
import functools, io, os, tempfile
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_v, "1")
''')
# forward: split source space from solution
s=s.replace('''def forward(sub,info,S,M,sphere=False):
    base=''','''def source_space(sub):
    base=''')
a=s.index('    trans=mne.transforms.Transform("head","mri",M)');b=s.index("    return mne.make_forward_solution(")
s=s[:a]+'''    return src
def forward(info,src,S,M):
    """Forward solution of a three-shell boundary element model."""
    from mne.io.constants import FIFF
    ids=[("skin",FIFF.FIFFV_BEM_SURF_ID_HEAD,.3),("outer",FIFF.FIFFV_BEM_SURF_ID_SKULL,.006),("inner",FIFF.FIFFV_BEM_SURF_ID_BRAIN,.3)]; surfs=[]
    for nm,i,sg in ids:
        s=dict(rr=(S["center"]+S["dirs"]*S[nm][:,None])/1e3,tris=S["tris"].copy(),coord_frame=np.array([FIFF.FIFFV_COORD_MRI]),id=i,sigma=sg,np=len(S["dirs"]),ntri=len(S["tris"]))
        surfs.append(mne.surface.complete_surface_info(s,copy=False))
    bem=mne.make_bem_solution(surfs); trans=mne.transforms.Transform("head","mri",M)
'''+s[b:]
a=s.index("def source_kernel(");b=s.index("def label_courses(")
s=s[:a]+'''def source_kernels(ep,fwd,pts,smooths=(25,)):
    """The dSPM kernels (normal orientation, lambda2 = 1) at the template points, one per number of smoothing steps."""
    info=ep["info"]; t=ep["times"]; m=(t>=-.5)&(t<=0); mn=mne.minimum_norm
    e=mne.EpochsArray(ep["data"][:,:,m].astype(float),info,tmin=-.5)
    cov=mne.compute_covariance(e,method="shrunk",n_jobs=1); inv=mn.make_inverse_operator(info,fwd,cov,loose=.2,depth=.8)
    stc=mn.apply_inverse(mne.EvokedArray(np.eye(len(info["ch_names"])),info,tmin=0,nave=1),mn.prepare_inverse_operator(inv,1,1.,"dSPM"),lambda2=1.,method="dSPM",pick_ori="normal",prepared=True)
    data=[stc.lh_data,stc.rh_data]
    return {n:[np.asarray(_smoother(s,n)@d if n else d)[q] for s,d,q in zip(inv["src"],data,pts)] for n in smooths}
def anatomy(sub):
    """Source space, its template points, and the normals and label membership there."""
    src=source_space(sub); pts=template_points(sub,src)
    member={r:np.isin(src[int(r.endswith("rh"))]["vertno"],label_vertices(sub,r))[pts[int(r.endswith("rh"))]] for r in ROIS}
    return dict(src=src,pts=pts,nn=[s["nn"][s["vertno"]][q] for s,q in zip(src,pts)],member=member)
def template(anat):
    """The template points of each label and their sign flip. A point is in a label when it is in half of the subjects' labels; the flip
    comes from the subjects' mean normals, so that it is the same for all, as with one template surface."""
    out=[]
    for r in ROIS:
        h=int(r.endswith("rh")); ix=np.flatnonzero(np.mean([k["member"][r] for k in anat],0)>=.5); nn=np.mean([k["nn"][h][ix] for k in anat],0); nn/=np.linalg.norm(nn,axis=1)[:,None]
        d=nn@np.linalg.svd(nn,full_matrices=False)[2][0]; out.append((h,ix,np.sign(d*(np.sign(d.mean()) or 1))))
    return out
'''+s[b:]
s=s.replace("yy=(Y.astype(np.float64)**2).sum(0)",'yy=np.concatenate([(Y[:,i:i+2000].astype(np.float64)**2).sum(0) for i in range(0,Y.shape[1],2000)])')
s+='''def phase_split(x,trials,avg=np.mean):
    """Power of one label with and without removing the evoked response: per DBS state the trial median, over its baseline median (code, figures_02, cells 23 to 26)."""
    F=np.logspace(np.log10(2),np.log10(50),25); F=F[(F>=4)&(F<=8)]; t=STIM_T[8::14]; m=(t>=-.5)&(t<=-.1); out=[]
    for remove in (True,False):
        y=x.astype(float)
        if remove:
            for ix in _cells(trials): y[ix]-=avg(y[ix],axis=0)
        P=mne.time_frequency.tfr_array_morlet(y[:,None,8::7],SF/7,F,n_cycles=3,output="power",decim=2,zero_mean=True)[:,0]
        a=[np.median(P[trials.dbs.to_numpy()==d],0) for d in (0,1)]; out.append([q/np.median(q[:,m],-1,keepdims=True) for q in a])
    return t,np.array(out)          # (removed or not, state, frequency, time)
def subject(sub,beh,anat,tmpl,shift=0.):
    """Everything the notebook needs from one subject's task EEG. Models: 'main' (fine mesh), 'coarse' (1280 triangles per shell), 'unmapped' (no template smoothing)."""
    ep=stimulus_epochs(sub,beh); tr=ep["trials"]; n=ep["info"]["ch_names"]; R,_=response_epochs(ep); m=mris(sub); S3=head_surfaces(m,3); S4=head_surfaces(m,4); M,fit=coregister(ep["info"],S4)
    fit.update(shell=float(np.median(S4["skin"]-S4["inner"]))); dig=[(int(x["kind"]),x["r"]*1e3) for x in ep["info"]["dig"]]
    out=dict(trials=tr,log=ep["log"],fit=fit,soa=ep["soa"],onsets=ep["onsets"],offsets=ep["offsets"],zeros=ep["zeros"],dig=dig,M=M,channels=n,amp=float(np.median(ep["data"].std(-1))*1e6))
    out["topo"]=topography(ep)[0]; z,c=n.index("FZ"),n.index("FCZ")
    out["fz"]={w:power(ep["data"][:,z],R[:,z],tr,w) for w in ("methods","code")}; out["fcz"]=lowpass(ep["data"][:,c]*1e6,R[:,c]*1e6)
    K={}
    for g,S in ((3,S3),(4,S4)):
        k=source_kernels(ep,forward(ep["info"],anat["src"],S,M),anat["pts"],(25,0) if g==4 else (25,))
        if g==3: K["coarse"]=k[25]
        else: K["main"],K["unmapped"]=k[25],k[0]
    for name,k in K.items():
        ops=[(k[h][ix].astype(float),f) for h,ix,f in tmpl]; Y,Yr=label_courses(ep["data"],ops),label_courses(R,ops)
        out[name]={"methods":[power(Y[:,j],Yr[:,j],tr) for j in range(len(ops))],"erp":lowpass(Y,Yr)}
        if name=="main":
            out[name]["code"]=[power(Y[:,j],Yr[:,j],tr,"code") for j in range(len(ops))]; j=ROIS.index("dlpfc_5-lh")
            out["phase"]={"mean":phase_split(Y[:,j],tr),"median":phase_split(Y[:,j],tr,np.median)}
    return out
def pool(n):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    return ProcessPoolExecutor(n,mp_context=mp.get_context("fork"),max_tasks_per_child=None)
_SHARED={}
def _job(j):
    name,seed,add=j; return cluster_test(*_SHARED[name],seed=seed,add_one=add)
def run_tests(data,jobs,workers=4):
    """jobs: (key of data, seed, add_one). data: {key: (blocks, trials)}, shared with the workers by fork."""
    _SHARED.clear(); _SHARED.update(data)
    with pool(workers) as ex: return dict(zip([(a,b) for a,b,_ in jobs],ex.map(_job,jobs)))
def seeds(claim):
    import zlib
    s=zlib.crc32(f"widge-2019/{claim}".encode()); return [s+k*1000 for k in range(5)]
'''
# trigger offsets and blanked stretches
s=s.replace('''    raw.pick("eeg",exclude="bads"); raw.add_proj''','''    st=raw.get_data(["Trig1"])[0]; on=ev[:,0]-raw.first_samp; hi=(st[on+20]+st[on-20])/2; offs=np.array([a+np.argmax(st[a+20:a+5000]<h)+20 for a,h in zip(on,hi)])/SF
    flat=np.all(raw.get_data(["FZ","CZ","PZ"])==0,axis=0); zeros=float(flat.sum()/SF)
    raw.pick("eeg",exclude="bads"); raw.add_proj''',1)
s=s.replace("onsets=ev[:,0]/SF)","onsets=on/SF,offsets=offs-on/SF,zeros=zeros)")
open("/tmp/claude-1001/afmsit.py","w").write(s)
E
grep -n "def \|shift" afmsit.py | head -60; cat > t1.py <<'E'
import afmsit as A,time,resource,pickle
t=time.time();b=A.behavior()
with A.pool(4) as ex: an=list(ex.map(A.anatomy,A.EEG))
print("anat",time.time()-t,len(pickle.dumps(an[0]))/1e6);T=A.template(an);pickle.dump((an,T),open("cache/an.pkl","wb"));print([len(x[1]) for x in T])
E
time v/bin/python t1.py
```

```
Sat Dec 26 14:28:34 UTC 2026
30:def files():
34:def read(name):
38:def tsv(name): return pd.read_csv(io.BytesIO(read(name)), sep="\t")
40:def _beh():
46:def behavior():
49:    d["post_error"]=d.groupby("subject").error.shift(1,fill_value=False).astype(bool); d["outlier"]=False
54:def _tmp(b,name):
56:def stimulus_epochs(sub, beh):
77:def unit(x): return (x-x.min())/(x.max()-x.min())
78:def gamma_glmm(y, X, group, link="identity", nodes=11):
87:    def parts(eta):
93:    def nll(th):
116:def design(q,ratings=True):
120:def mris(sub):
125:def _sphere(grade): 
127:def _relax(r,tris,n):
132:def head_surfaces(m,grade=4):
147:def coregister(info,S):
153:    def rad(q):
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
p="/tmp/claude-1001/afmsit.py";s=open(p).read()
s=s.replace('''    from scipy.sparse import coo_matrix
    n=src["np"]''','''    from scipy.sparse import coo_matrix, eye
    n=src["np"]''').replace('__import__("scipy.sparse",fromlist=["eye"]).eye(n','eye(n').replace("def subject(sub,beh,anat,tmpl,shift=0.):","def subject(sub,beh,anat,tmpl):").replace(",max_tasks_per_child=None","")
open(p,"w").write(s)
E
cat > t2.py <<'E'
import afmsit as A,time,resource,pickle,sys
an,T=pickle.load(open("cache/an.pkl","rb"));b=A.behavior()
def one(s):
    t=time.time();o=A.subject(s,b,an[A.EEG.index(s)],T);pickle.dump(o,open(f"cache/S_{s}.pkl","wb"));print(s,round(time.time()-t),"s",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB",{k:round(float(v),1) for k,v in o["fit"].items()},o["log"],o["zeros"],flush=True)
if __name__=="__main__":
    t=time.time()
    with A.pool(3) as ex:list(ex.map(one,sys.argv[1:],chunksize=1))
    print("total",time.time()-t)
E
v/bin/python t2.py sub-01 sub-13 sub-14
```

```
Exit code 1
sub-14 189 s 3.359348 GB {'median': 2.0, 'p90': 4.2, 'offset': 3.2, 'pitch': 14.5, 'roll': 5.0, 'yaw': -7.6, 'n': 168.0, 'shell': 9.9} {'rejected': 19, 'kept': 259} 0.0
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
    return [fn(*args) for args in chunk]
            ^^^^^^^^^
  File "/tmp/claude-1001/t2.py", line 4, in one
    t=time.time();o=A.subject(s,b,an[A.EEG.index(s)],T);pickle.dump(o,open(f"cache/S_{s}.pkl","wb"));print(s,round(time.time()-t),"s",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB",{k:round(float(v),1) for k,v in o["fit"].items()},o["log"],o["zeros"],flush=True)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/afmsit.py", line 334, in subject
    k=source_kernels(ep,forward(ep["info"],anat["src"],S,M),anat["pts"],(25,0) if g==4 else (25,))
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/afmsit.py", line 208, in source_kernels
    return {n:[np.asarray(_smoother(s,n)@d if n else d)[q] for s,d,q in zip(inv["src"],data,pts)] for n in smooths}
               ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
p="/tmp/claude-1001/afmsit.py";s=open(p).read()
s=s.replace('def _smoother(src,steps=25):\n    """Weights that spread the values at a hemisphere\'s source vertices over the cortical mesh in `steps` steps and read them at the same vertices."""',
 'def _smoother(src,steps,at):\n    """Weights that spread the values at a hemisphere\'s source vertices over the cortical mesh in `steps` steps and read them at the vertices `at`."""')
s=s.replace("    return D[v]\n","    return D[at]\n")
s=s.replace("def source_kernels(ep,fwd,pts,smooths=(25,)):","def source_kernels(ep,fwd,anat,smooths=(25,)):")
s=s.replace('''return {n:[np.asarray(_smoother(s,n)@d if n else d)[q] for s,d,q in zip(inv["src"],data,pts)] for n in smooths}''','''# the forward solution leaves out sources within 1 mm of the inner skull; the mapping reads all template points all the same
    return {n:[np.asarray(_smoother(s,n,o["vertno"][q])@d) for s,d,o,q in zip(inv["src"],data,anat["src"],anat["pts"])] for n in smooths}''')
s=s.replace('S,M),anat["pts"],(25,0)','S,M),anat,(25,0)')
open(p,"w").write(s)
E
time v/bin/python t2.py sub-01 sub-02 sub-03 sub-04 sub-05 sub-11 sub-13 sub-14; date -u
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build.py",
 "content": "\"\"\"Builds the notebook from cells: (\"md\", text) or (\"code\", source, tags).\"\"\"\nimport nbformat, sys, yaml, os\nREPO = \" = {c[\"id\"]: c for c in yaml.safe_load(open(f\"{REPO}/claims/widge-2019.yaml\"))[\"claims\"]}\nC = []\nmd = lambda t: C.append((\"md\", t.strip(\"\\n\"), []))\ncode = lambda t, *tags: C.append((\"code\", t.strip(\"\\n\"), list(tags)))\nR = {}\nif os.path.exists(\"/tmp/claude-1001/results.yaml\"): R = yaml.safe_load(open(\"/tmp/claude-1001/results.yaml\")) or {}\ndef claim(cid, src, note=\"\"):\n    c = claims[cid]\n    md(f\"### `{cid}`\\n\\n> {c['statement']}\\n\\nSource: {c['source']}.\" + (f\"\\n\\n{note}\" if note else \"\"))\n    code(src, f\"claim:{cid}\")\n    if cid in R: md(\"**Result: \" + R[cid][\"head\"] + \"** \" + R[cid][\"text\"])\n\nexec(open(\"/tmp/claude-1001/cells.py\").read())\n\nnb = nbformat.v4.new_notebook()\nnb.metadata = {\"kernelspec\": {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"}, \"language_info\": {\"name\": \"python\"}}\nfor i, (k, t, tags) in enumerate(C):\n    c = nbformat.v4.new_markdown_cell(t) if k == \"md\" else nbformat.v4.new_code_cell(t)\n    c[\"id\"] = f\"cell-{i:03d}\"\n    if tags: c.metadata[\"tags\"] = tags\n    nb.cells.append(c)\nnbformat.validate(nb)\nnbformat.write(nb, f\"{REPO}/entries/widge-2019/reproduce_widge_2019.ipynb\")\nprint(len(C), \"cells\")\n"
}
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/cells.py",
 "content": "md(R.get(\"_header\", \"# header\"))\n\nmd(\"## 1. Loading\")\ncode('''\nimport warnings; warnings.filterwarnings(\"ignore\")\nimport time; T0 = time.time()\nimport afmsit as A\nimport json\nimport numpy as np, pandas as pd, matplotlib.pyplot as plt\nfrom scipy import stats\npd.set_option(\"display.width\", 200, \"display.max_columns\", 30, \"display.max_rows\", 200)\nF = A.files(); beh = A.behavior(); part = A.tsv(\"participants.tsv\").set_index(\"participant_id\")\nprint(A.DATASET, A.VERSION, \"|\", len(F), \"files,\", round(sum(f[\"size\"] for f in F.values())/1e9, 2), \"GB\")\nused = [n for n in F if n.endswith((\"_beh.tsv\", \"acq-concat_eeg.fif\", \"acq-concat_proj.fif\", \"T1w.nii.gz\", \"brain.mgz\", \".label\", \".white\", \".sphere.reg\", \"participants.tsv\")) or \"task-rest_acq\" in n]\nprint(\"files read:\", len(used)); print(\"\\\\n\".join(f\"  {F[n]['id']}  {n}\" for n in sorted(used) if not n.endswith(\".label\")))\n''')\ncode('''\n# Task EEG of the eight analysed subjects: epochs, substitute head models, source time courses, power (about 12 minutes).\nwith A.pool(4) as ex: anat = list(ex.map(A.anatomy, A.EEG))\ntmpl = A.template(anat)\nwith A.pool(3) as ex: subj = dict(zip(A.EEG, ex.map(A.subject, A.EEG, [beh]*8, anat, [tmpl]*8, chunksize=1)))\ndel anat\nprint(\"minutes so far:\", round((time.time()-T0)/60, 1))\n''')\n\nmd('''\n## 2. Data check\n\nEach quantity the analysis uses, against its description.\n''')\ncode('''\ng = beh.groupby([\"subject\", \"dbs\"])\ntab = g.agg(trials=(\"trial\", \"size\"), interference=(\"interference\", \"sum\"), images=(\"iaps\", \"nunique\"), missed=(\"missing\", \"sum\"), wrong=(\"error\", \"sum\"), kept=(\"keep\", \"sum\"), mean_rt=(\"rt\", \"mean\"), max_rt=(\"rt\", \"max\"))\ntab[\"picture_to_MSIT_s\"] = (beh.MSITOnset - beh.IAPSOnset).groupby([beh.subject, beh.dbs]).median(); print(tab.round(3).to_string())\nprint(\"\\\\ntrials\", len(beh), \"| subjects\", beh.subject.nunique(), \"| response time\", beh.rt.min().round(3), \"to\", beh.rt.max().round(3), \"s | valence\", beh.valence.min(), \"to\", beh.valence.max(), \"| arousal\", beh.arousal.min(), \"to\", beh.arousal.max())\nprint(\"left out:\", {k: int(beh[k].sum()) for k in (\"missing\", \"error\", \"post_error\", \"outlier\")}, \"| any:\", int((~beh.keep).sum()), \"kept:\", int(beh.keep.sum()), \"(paper: 247 and 3785)\")\nprint(\"\\\\nparticipants:\", part.gender.value_counts().to_dict(), part.dx.value_counts().to_dict(), \"| hypomania recorded for\", part.hypomania.notna().sum(), \"| at most half the baseline MADRS among the EEG subjects:\", int((part.madrs_fu <= part.madrs_bl/2)[A.EEG].sum()))\nids = pd.Series({n: f[\"id\"] for n, f in F.items() if n.endswith((\".fif\", \"_beh.tsv\", \"T1w.nii.gz\"))}); print(\"recordings, tables and images deposited twice (equal checksums):\", int(ids.duplicated().sum()))\nrows = []\nfor s in A.EEG:\n    o = subj[s]; b = beh[beh.subject == s]; r = dict(subject=s, events=len(o[\"onsets\"]), soa_ms=np.median(o[\"soa\"])*1e3)\n    for d, k in ((0, slice(0, 144)), (1, slice(144, 288))):\n        x = o[\"onsets\"][k]; own, other = (b[b.dbs == q].IAPSOnset.to_numpy() for q in (d, 1-d))\n        r[f\"clock_{'on' if d else 'off'}_ms\"] = np.std((x-own) - np.polyval(np.polyfit(own, x-own, 1), own))*1e3; r[f\"swapped_{'on' if d else 'off'}_ms\"] = np.std((x-other) - np.polyval(np.polyfit(other, x-other, 1), other))*1e3\n    m = b.rt.notna().to_numpy() & (b.rt < 1.45).to_numpy(); e = o[\"offsets\"][m] - (b.rt + b.MSITOnset - b.IAPSOnset).to_numpy()[m]\n    r.update(response_trigger_minus_rt_ms=np.median(e)*1e3, iqr=stats.iqr(e)*1e3, channels=len(o[\"channels\"]), rejected=o[\"log\"][\"rejected\"], analysed=o[\"log\"][\"kept\"], blank_s=o[\"zeros\"], epoch_sd_uV=o[\"amp\"], fit_mm=o[\"fit\"][\"median\"], fit_p90_mm=o[\"fit\"][\"p90\"], points=o[\"fit\"][\"n\"]); rows.append(r)\nprint(\"\\\\nTask EEG. clock: SD of the picture triggers about the behavior file's picture onsets, after a linear fit; swapped: with the other state's file.\")\nprint(pd.DataFrame(rows).round(2).to_string(index=False))\n''', \"sanity\")\nmd(R.get(\"_sanity\", \"\"))\n\nmd('''\n### Problems found in the data\n\nEach cell shows one, with the lines needed to see it.\n''')\ncode('''\n# The picture ratings are the published norms: every subject has the same value for a picture. The paper uses each subject's own ratings.\nb = A.behavior(); print(\"largest number of different ratings one picture has over the 14 subjects:\", b.groupby(\"iaps\")[[\"valence\", \"arousal\"]].nunique().max().to_dict())\nd = json.loads(A.read(\"task-afmsit_beh.json\")); print({k: d[k][\"Description\"] for k in (\"valence\", \"arousal\")}); print(\"columns:\", list(A.tsv(\"sub-01/beh/sub-01_task-afmsit_acq-dbson_beh.tsv\").columns))\n''', \"finding-ratings\")\ncode('''\n# Tasks and derivatives in the snapshot: no EEfRT, no source time courses, no head model or coregistration.\nimport re, collections\nprint(\"tasks:\", collections.Counter(re.findall(r\"task-([a-z]+)\", \" \".join(A.files()))).most_common())\nprint(\"names with eefrt, stc, fwd, inv, bem, trans, skull or skin:\", [n for n in A.files() if re.search(r\"eefrt|stc|fwd|-inv|bem|trans\\\\.|skull|skin\", n, re.I)])\nprint(\"kinds of derivative:\", sorted({re.sub(r\"sub-\\\\d+\", \"sub-*\", n) for n in A.files() if n.startswith(\"derivatives\") and not n.endswith(\".label\")}))\nprint(A.read(\"derivatives/freesurfer/README\").decode().split(\"NOTES\")[1].strip())\n''', \"finding-missing-parts\")\ncode('''\n# Digitized fiducials in head coordinates (mm). The nasion is about 100 mm in front of the line between the ears, except in sub-01.\nfor s in A.EEG:\n    f = {k: p.round().astype(int).tolist() for k, p in zip((\"left ear\", \"nasion\", \"right ear\"), [p for k, p in subj[s][\"dig\"] if k == 1])}\n    M = subj[s][\"M\"]; m = [(M[:3, :3]@p + M[:3, 3]*1e3).round().astype(int).tolist() for k, p in subj[s][\"dig\"] if k == 1]\n    print(s, f, \"| on the MRI (surface RAS, mm), after fitting the other points to the scalp:\", m)\n''', \"finding-fiducials\")\ncode('''\n# Points marked as EEG electrodes in the digitization, for 60 electrodes; the README describes about 100 extra head points.\nprint({s: dict(collections.Counter({1: \"fiducial\", 3: \"EEG\", 4: \"extra\"}[k] for k, _ in subj[s][\"dig\"])) for s in A.EEG})\n''', \"finding-dig-kind\")\ncode('''\n# Time from the picture to the MSIT stimulus, and the longest response time. The paper and the README give 0.4 s and at most 1.5 s.\nb = A.behavior(); print(pd.DataFrame(dict(picture_to_MSIT_s=(b.MSITOnset-b.IAPSOnset).groupby(b.subject).median(), longest_rt_s=b.groupby(\"subject\").rt.max(), over_1500_ms=(b.rt > 1.5).groupby(b.subject).sum(), mean_rt_s=b.groupby(\"subject\").rt.mean())).round(3).to_string())\n''', \"finding-picture-duration\")\ncode('''\n# Codes for missed trials: the sidecar says NaN, the tables hold -1 in responseCorrect and responseTime, and \"x\" or -3 in responseKey.\nraw = pd.concat([A.tsv(n) for n in A.files() if n.endswith(\"_beh.tsv\")]); m = raw[raw.responseCorrect == -1]\nprint(len(m), \"missed trials;\", {c: m[c].astype(str).value_counts().to_dict() for c in (\"responseKey\", \"responseCorrect\", \"responseTime\")}); print(json.loads(A.read(\"task-afmsit_beh.json\"))[\"responseTime\"], json.loads(A.read(\"task-afmsit_beh.json\"))[\"responseCorrect\"][\"Levels\"])\n''', \"finding-missing-codes\")\ncode('''\n# Stretches set to exactly zero on Fz, Cz and Pz in the concatenated recordings (seconds).\nprint({s: round(subj[s][\"zeros\"], 2) for s in A.EEG}); print(\"mentioned in the README of the derivatives:\", \"zero\" in A.read(\"derivatives/eeg_derivatives/README\").decode().lower())\n''', \"finding-blanked\")\ncode('''\n# Coordinates in the label files: mean absolute coordinate (mm); the vertex numbers are valid.\nprint({s: {r: float(np.abs(np.loadtxt(A.io.StringIO(A.read(f\"derivatives/freesurfer/{s}/anat/label/{r}.label\").decode()), skiprows=2)[:, 1:4]).mean().round(1)) for r in (\"dacc-lh\", \"dlpfc_5-lh\", \"dmpfc-lh\")} for s in A.EEG})\n''', \"finding-label-coordinates\")\n\nmd('''\n## 3. Behavior\n\nResponse times in a gamma GLMM with identity link and a random intercept for subject, all terms scaled to 0 to 1.\n''')\ncode('''\nq = beh[beh.keep]; X = A.design(q); glmm = {}\nfor link in (\"identity\", \"inverse\"):\n    glmm[link] = A.gamma_glmm(q.rt, X, q.subject, link)\n    print(f\"--- {link} link, {len(q)} trials, {q.subject.nunique()} subjects; seconds for identity, 1/s for inverse\"); print(glmm[link][\"table\"].to_string(float_format=lambda v: f\"{v:.4g}\"))\n''')\nclaim(\"fig1c-interference-slows-rt\", '''\ndef effect(col, q):\n    \"\"\"Reading (a), the coefficient, and (b), the difference of the means, in ms.\"\"\"\n    r = A.gamma_glmm(q.rt, A.design(q), q.subject)[\"table\"].loc[col]; m = q.groupby(col).rt.mean()\n    return dict(a_ms=r.coef*1e3, ci=(round(r.lo*1e3, 1), round(r.hi*1e3, 1)), t=r.t, p=r.p, b_ms=(m[1]-m[0])*1e3, n=len(q))\nbase = ~beh[[\"missing\", \"error\", \"post_error\"]].any(axis=1); low = beh.rt.notna() & False\nfor s, g in beh[beh.rt.notna()].groupby(\"subject\"):\n    a, _, sc = stats.gamma.fit(g.rt, floc=0); low.loc[g.index] = stats.gamma.pdf(g.rt, a, scale=sc) < .005\nsamples = {\"main\": beh[beh.keep], \"density below 0.005 as outlier\": beh[base & ~low], \"no outlier rule\": beh[base], \"10 subjects with the 0.4 s picture\": beh[beh.keep & ((beh.MSITOnset-beh.IAPSOnset) < .6)]}\nprint(pd.DataFrame({k: effect(\"interference\", v) for k, v in samples.items()}).T.to_string())\nr = glmm[\"inverse\"][\"table\"].loc[\"interference\"]; print(\"inverse link: coefficient\", round(r.coef, 3), \"1/s, t\", round(r.t, 1))\nprint(\"no ratings in the model:\", A.gamma_glmm(q.rt, A.design(q, False), q.subject)[\"table\"].loc[[\"interference\", \"dbs\"]].round(4).to_dict(\"index\"))\nper = q.pivot_table(index=\"subject\", columns=\"interference\", values=\"rt\")*1e3; print(\"per subject, ms:\", (per[1]-per[0]).round().astype(int).to_dict())\n''')\nclaim(\"fig1d-dbs-speeds-rt\", '''\nprint(pd.DataFrame({k: effect(\"dbs\", v) for k, v in samples.items()}).T.to_string())\nr = glmm[\"inverse\"][\"table\"].loc[\"dbs\"]; print(\"inverse link: coefficient\", round(r.coef, 3), \"1/s (positive is faster), t\", round(r.t, 2))\nper = q.pivot_table(index=\"subject\", columns=\"dbs\", values=\"rt\")*1e3; dRT = per[1]-per[0]; print(\"per subject ON - OFF, ms:\", dRT.round().astype(int).to_dict(), \"| faster with ON:\", int((dRT < 0).sum()), \"of\", len(dRT))\nfig, ax = plt.subplots(1, 3, figsize=(12, 3.2))\nfor a, c, l in ((ax[0], \"interference\", [\"control\", \"interference\"]), (ax[1], \"dbs\", [\"OFF\", \"ON\"])): a.boxplot([q.rt[q[c] == v] for v in (0, 1)], tick_labels=l); a.set_ylabel(\"response time (s)\")\nax[2].bar(range(14), dRT); ax[2].set_xticks(range(14), [s[4:] for s in dRT.index]); ax[2].set(xlabel=\"subject\", ylabel=\"ON - OFF (ms)\"); plt.tight_layout(); plt.show(); print(\"range of the box plots:\", q.rt.min().round(3), \"to\", q.rt.max().round(3), \"s\")\n''')\nclaim(\"figs1d-no-dbs-interference-interaction\", '''\nfor link in (\"identity\", \"inverse\"):\n    r = A.gamma_glmm(q.rt, X.assign(dbs_x_interference=X.dbs*X.interference), q.subject, link)[\"table\"].loc[\"dbs_x_interference\"]; print(link, \"link: coefficient\", round(r.coef, 4), \"95% interval\", round(r.lo, 4), \"to\", round(r.hi, 4), \"t\", round(r.t, 2), \"p\", round(r.p, 4))\nm = q.pivot_table(index=\"interference\", columns=\"dbs\", values=\"rt\")*1e3; print(\"ON - OFF of the means, ms: control\", round(m.loc[0, 1]-m.loc[0, 0], 1), \"| interference\", round(m.loc[1, 1]-m.loc[1, 0], 1))\n''')\nclaim(\"results-error-rate-unchanged\", '''\nfor name, e in ((\"(a) wrong responses\", beh.error), (\"(b) wrong and missed\", beh.error | beh.missing)):\n    n = e.groupby(beh.dbs).sum(); on, off = int(n[1]), int(n[0]); f = lambda alt: stats.binomtest(off, 2016, on/2016, alternative=alt).pvalue\n    one = f(\"less\") if off <= on else f(\"greater\")\n    print(name, \"| ON\", on, f\"= {on/20.16:.2f}%\", \"| OFF\", off, f\"= {off/20.16:.2f}%\", \"| one-sided p\", round(one, 4), \"| two-sided p\", round(f(\"two-sided\"), 4))\nprint(\"wrong responses per subject (OFF, ON):\", beh.pivot_table(index=\"subject\", columns=\"dbs\", values=\"error\", aggfunc=\"sum\").astype(int).apply(tuple, axis=1).to_dict())\n''')\nmd('''\n### Claims on the subjects' own ratings (blocked): `figs1a-valence-effect`, `figs1b-arousal-effect`, `figs1c-model-selection`\n\nThe three claims are about valence and arousal as each subject rated the pictures (\"subjects' individualized, self-reported emotional ratings\", Supplementary Figure 1 legend). The dataset holds only the published norms, so the claims cannot be tested. The same models with the norms are shown for information; they decide nothing.\n''')\ncode('''\nt = glmm[\"identity\"][\"table\"]\nfor c, col in ((\"valence\", q.valence), (\"arousal\", q.arousal)):\n    r = t.loc[c]; span = col.max()-col.min(); print(f\"{c} (norms, {col.min()} to {col.max()}): {r.coef*1e3:.1f} ms over the range, {r.coef*1e3/span:.2f} ms per step, {4*r.coef*1e3/span:.1f} ms for 4 steps, t {r.t:.2f}, p {r.p:.2g}\")\nZ = X.assign(arousal_x_valence=X.arousal*X.valence, dbs_x_arousal=X.dbs*X.arousal, dbs_x_valence=X.dbs*X.valence, dbs_x_interference=X.dbs*X.interference, arousal_x_interference=X.arousal*X.interference); main = list(X.columns)\nfor link in (\"identity\", \"inverse\"):\n    aic = [A.gamma_glmm(q.rt, Z[main[:k]], q.subject, link)[\"aic\"] for k in range(1, 6)]; print(link, \"link. AIC as terms are added:\", {m: round(a, 1) for m, a in zip(main, aic)})\n    for c in Z.columns[5:]:\n        f = A.gamma_glmm(q.rt, Z[main+[c]], q.subject, link); r = f[\"table\"].loc[c]; print(f\"   + {c}: AIC {f['aic']-aic[-1]:+.2f}, 95% interval {r.lo:.4f} to {r.hi:.4f}\")\n''', \"ratings-with-norms\")\nmd(R.get(\"_ratings\", \"\"))\n\nmd('''\n## 4. The regressions on the task EEG\n\nAll claims on clusters use the four families of tests run here: band power in the 20 labels, evoked potentials in the 20 labels, band power at Fz and the evoked potential at FCz. Each family is run with the seed of the claim whose criterion defines it (`fig3c-dbs-theta-aifg-stim`, `fig4c-dacc-erp-interference`, `figs4a-dbs-theta-fz`, `figs5ab-interference-erp-fcz`) and with that seed plus 1000, 2000, 3000 and 4000. The variants use the first seed:\n\n- `code`: power normalized as the paper's code does it, each trial first divided by its own median over time, and medians for the baseline.\n- `coarse`: head models of 1280 triangles per shell in place of 5120.\n- `unmapped`: without the 25 smoothing steps of the mapping to the template surface.\n\nTimes are in seconds from the MSIT onset (0.4 s after the picture) or from the response.\n''')\ncode('''\ndf = pd.concat([subj[s][\"trials\"] for s in A.EEG], ignore_index=True); BANDS = list(A.BANDS)\nname = lambda r: f\"{'left' if r.endswith('lh') else 'right'} {A.NAMES[r[:-3]]}\"\ndef join(get): return get(subj[\"sub-01\"])[0], np.concatenate([get(subj[s])[1] for s in A.EEG])\ndef pw(model, norm): return {(l, r, b): join(lambda o: o[model][norm][j][l, b]) for l in (\"stim\", \"resp\") for j, r in enumerate(A.ROIS) for b in BANDS}\ndef ep(model): return {(l, r, \"erp\"): (subj[\"sub-01\"][model][\"erp\"][l][0], np.concatenate([subj[s][model][\"erp\"][l][1][:, j] for s in A.EEG])) for l in (\"stim\", \"resp\") for j, r in enumerate(A.ROIS)}\ndata = {\"power\": pw(\"main\", \"methods\"), \"power code\": pw(\"main\", \"code\"), \"power coarse\": pw(\"coarse\", \"methods\"), \"power unmapped\": pw(\"unmapped\", \"methods\"), \"erp\": ep(\"main\"), \"erp coarse\": ep(\"coarse\"), \"erp unmapped\": ep(\"unmapped\"),\n        \"fz\": {(l, \"FZ\", b): join(lambda o: o[\"fz\"][\"methods\"][l, b]) for l in (\"stim\", \"resp\") for b in BANDS}, \"fz code\": {(l, \"FZ\", b): join(lambda o: o[\"fz\"][\"code\"][l, b]) for l in (\"stim\", \"resp\") for b in BANDS}, \"fcz\": {(l, \"FCZ\", \"erp\"): join(lambda o: o[\"fcz\"][l]) for l in (\"stim\", \"resp\")}}\nSEEDS = {\"power\": A.seeds(\"fig3c-dbs-theta-aifg-stim\"), \"erp\": A.seeds(\"fig4c-dacc-erp-interference\"), \"fz\": A.seeds(\"figs4a-dbs-theta-fz\"), \"fcz\": A.seeds(\"figs5ab-interference-erp-fcz\")}\njobs = [(k, s, k in (\"power\", \"erp\")) for k in (\"power\", \"erp\", \"fz\", \"fcz\") for s in SEEDS[k]] + [(k, SEEDS[k.split()[0]][0], not k.startswith(\"fz\")) for k in data if \" \" in k]\nres = A.run_tests({k: (v, df) for k, v in data.items()}, jobs)\ndef clusters(k, i=0):\n    \"\"\"Clusters of family k under seed i, times from the MSIT onset or the response.\"\"\"\n    c = res[k, SEEDS[k.split()[0]][i]][0].copy(); o = np.where(c.lock == \"stim\", .4, 0); c[\"start\"] -= o; c[\"end\"] -= o; return c\ndef sig(k, term, band=None, lock=None, label=None, i=0, col=\"q\"):\n    c = clusters(k, i); c = c[(c.term == term) & (c[col] < .05)]\n    for a, v in ((\"band\", band), (\"lock\", lock), (\"label\", label)): c = c[c[a] == v] if v is not None else c\n    return c\ndef show(c, col=\"q\"): print(\"   none\" if not len(c) else \"\\\\n\".join(f\"   {name(r.label) if '-' in r.label else r.label:13s} {r.band:5s} {r.lock:4s} {r.start*1e3:6.0f} to {r.end*1e3:5.0f} ms  mass {r.mass:7.1f}  p {r.p:.3f}  q {r.q:.3f}\" for r in c.itertuples()))\nVAR = {\"power\": [\"power code\", \"power coarse\", \"power unmapped\"], \"erp\": [\"erp coarse\", \"erp unmapped\"]}\nrt_mean = df.rt.mean(); print(len(df), \"trials of 8 subjects; mean response at\", round(rt_mean, 3), \"s (paper 0.727) | trials per subject:\", df.groupby(\"subject\").size().to_dict())\nprint(\"clusters of at least 50 ms in the main families (these enter the correction):\", {k: len(clusters(k)) for k in (\"power\", \"erp\", \"fz\", \"fcz\")}); print(\"minutes so far:\", round((time.time()-T0)/60, 1))\n''')\ncode('''\nfor term in (\"dbs\", \"interference\", \"dbs_x_interference\", \"valence\", \"arousal\"):\n    for k in (\"power\", \"erp\"): print(f\"--- {term}, {k}, corrected p < 0.05\"); show(sig(k, term))\n''', \"all-clusters\")\n\nmd(\"## 5. Theta power\")\nclaim(\"fig3ab-task-theta-peak-fz\", '''\nch = [c for c in subj[\"sub-01\"][\"channels\"] if all(c in subj[s][\"channels\"] for s in A.EEG)]; N = len(df); base = None; topo = {}\nfor l, t, (a, b) in ((\"stim\", A.STIM_T[8::14]-.4, (0, .4)), (\"resp\", A.RESP_T[11::14], (-.2, .2))):\n    P = sum(subj[s][\"topo\"][l][[subj[s][\"channels\"].index(c) for c in ch]] for s in A.EEG)/N\n    if base is None: base = np.median(P[:, :, (t >= -.9) & (t <= -.5)], -1, keepdims=True)\n    topo[l] = pd.Series(np.median(10*np.log10(P/base), 1)[:, (t > a) & (t < b)].mean(1), ch).sort_values(ascending=False); print(l, \"dB:\", topo[l].head(8).round(2).to_dict(), \"| Fz rank\", list(topo[l].index).index(\"FZ\")+1, \"of\", len(ch), \"| lowest\", topo[l].min().round(2))\nprint(\"channels common to all subjects:\", len(ch), \"| frontal ones missing:\", [c for c in (\"FP1\", \"FPZ\", \"FP2\", \"AF1\", \"AFZ\", \"AF2\", \"F7\", \"F5\", \"F1\", \"FZ\", \"F2\", \"F6\", \"F8\") if c not in ch])\n''', \"The paper's code draws this map on the sensors all subjects share. Fz has the neighbours AFz, AF1, AF2, F1, F2, FC1, FCz and FC2.\")\nclaim(\"fig3cd-task-theta-aifg\", '''\ndef curve(k, lock, label, band=\"theta\"):\n    t, y = data[k][lock, label, band]; t = t-(.4 if lock == \"stim\" else 0); return t, y\nAI = \"dlpfc_5-lh\"\nfor k in (\"power\", \"power code\", \"power coarse\"):\n    t, y = curve(k, \"stim\", AI); w = (t >= 0) & (t <= 1.1); b = (t >= -.9) & (t <= -.5)\n    for nm, m in ((\"(a) all trials\", np.ones(len(df), bool)), (\"(b) OFF\", df.dbs == 0), (\"(b) ON\", df.dbs == 1)):\n        c = y[m].mean(0); c = c-c[b].mean(); print(f\"{k:13s} {nm:15s} lowest {c[w].min():+.2f} dB at {t[w][c[w].argmin()]*1e3:.0f} ms, highest {c[w].max():+.2f}; above baseline at {(c[w] > 0).mean()*100:.0f}% of {w.sum()} samples; below at\", (t[w][c[w] <= 0]*1e3).round().astype(int).tolist()[:12])\nt, y = curve(\"power\", \"stim\", AI); w = (t >= 0) & (t <= 1.1); b = (t >= -.9) & (t <= -.5); print(\"per subject, mean over 0 to 1.1 s above own baseline, dB:\", {s: float((y[df.subject == s][:, w].mean()-y[df.subject == s][:, b].mean()).round(2)) for s in A.EEG})\n''')\nclaim(\"fig3c-dbs-theta-aifg-stim\", '''\ndef share(c, a, b): return sum(max(0, min(e, b)-max(s, a)) for s, e, m in zip(c.start, c.end, c.mass) if m > 0)/(b-a)\ndef judge(k, i=0):\n    c = sig(k, \"dbs\", \"theta\", \"stim\", AI, i); s = share(c, 0, .727); return s, share(c, 0, rt_mean), \"reproduced\" if s >= .9 else \"partially reproduced\" if s > 0 else \"not reproduced\"\nprint(\"main\"); show(sig(\"power\", \"dbs\", \"theta\", \"stim\", AI)); print(\"   share of 0 to 0.727 s, share to the attempt's own mean response, outcome:\", judge(\"power\")); print(\"five seeds:\", [(round(judge(\"power\", i)[0], 3), judge(\"power\", i)[2]) for i in range(5)])\nfor k in VAR[\"power\"]: print(k); show(sig(k, \"dbs\", \"theta\", \"stim\", AI)); print(\"   \", judge(k))\nt, y = curve(\"power\", \"stim\", AI); w = (t >= 0) & (t <= .727); print(\"per subject ON - OFF, 0 to 0.727 s, dB:\", {s: float((y[(df.subject == s) & (df.dbs == 1)][:, w].mean()-y[(df.subject == s) & (df.dbs == 0)][:, w].mean()).round(2)) for s in A.EEG})\nfig, ax = plt.subplots(1, 2, figsize=(12, 3.6), sharey=True)\nfor a, l, lim in ((ax[0], \"stim\", (-.65, 1.1)), (ax[1], \"resp\", (-1, 1))):\n    t, y = curve(\"power\", l, AI); b0 = curve(\"power\", \"stim\", AI); b0 = b0[1][:, (b0[0] >= -.9) & (b0[0] <= -.5)].mean()\n    for d, col in ((0, \"#2a78b5\"), (1, \"#c8402f\")):\n        z = y[df.dbs == d]; m = z.mean(0)-b0; e = z.std(0)/np.sqrt(len(z)); a.plot(t, m, color=col, label=f\"DBS {'ON' if d else 'OFF'}\"); a.fill_between(t, m-e, m+e, color=col, alpha=.2); w = (t >= lim[0]) & (t <= lim[1]); print(l, \"ON\" if d else \"OFF\", \"plotted range\", m[w].min().round(2), \"to\", m[w].max().round(2), \"dB\")\n    for r in sig(\"power\", \"dbs\", \"theta\", l, AI).itertuples(): a.axvspan(r.start, r.end, color=\"k\", alpha=.12)\n    a.axvline(0, color=\"gray\", ls=\"--\", lw=.8); a.set(xlim=lim, xlabel=\"time from MSIT onset (s)\" if l == \"stim\" else \"time from response (s)\", ylabel=\"left aIFG theta (dB)\"); a.legend(frameon=False)\nplt.tight_layout(); plt.show()\n''')\nclaim(\"fig3d-dbs-theta-aifg-resp\", '''\ndef judge(k, i=0):\n    c = sig(k, \"dbs\", \"theta\", \"resp\", AI, i); c = c[c.mass > 0]; o = c[(c.start < .12) & (c.end > -.199)]\n    if not len(o): return None, \"not reproduced\"\n    r = o.iloc[o.mass.argmax()]; return (round(r.start*1e3), round(r.end*1e3), round(r.q, 3)), \"reproduced\" if abs(r.start+.199) <= .05 and abs(r.end-.12) <= .05 else \"partially reproduced\"\nprint(\"main\"); show(sig(\"power\", \"dbs\", \"theta\", \"resp\", AI)); print(\"five seeds:\", [judge(\"power\", i) for i in range(5)])\nfor k in VAR[\"power\"]: print(k, judge(k))\nc = clusters(\"power\"); print(\"all clusters of the DBS term here, corrected or not:\"); show(c[(c.term == \"dbs\") & (c.label == AI) & (c.band == \"theta\") & (c.lock == \"resp\")])\n''')\nclaim(\"fig3ef-dbs-specific-to-theta\", '''\ndef counts(k, i=0):\n    c = sig(k, \"dbs\", i=i).drop_duplicates([\"lock\", \"label\", \"band\"]); n = c.groupby(\"band\").size().reindex(BANDS, fill_value=0); th, ab = int(n[\"theta\"]), int(n[\"alpha\"]+n[\"beta\"]); return dict(n), \"reproduced\" if th > ab and ab <= 3 else \"partially reproduced\" if th > ab else \"not reproduced\"\nprint(\"labels with a DBS cluster, over the two time-locks (paper: theta 13, alpha 1, beta 2)\"); print(\"main, five seeds:\"); [print(\"  \", *counts(\"power\", i)) for i in range(5)]\nfor k in VAR[\"power\"]: print(k, *counts(k))\nfor b in BANDS:\n    for l in (\"stim\", \"resp\"): print(b, l, [name(x)+(\" (ON lower)\" if m < 0 else \"\") for x, m in sig(\"power\", \"dbs\", b, l).drop_duplicates(\"label\")[[\"label\", \"mass\"]].itertuples(index=False)])\ndef onoff(k, r, b, l):\n    t, y = curve(k, l, r, b); w = (t >= 0) & (t <= .4) if l == \"stim\" else (t >= -.2) & (t <= .2); v = y[:, w].mean(1); return np.array([v[(df.subject == s) & (df.dbs == 1)].mean()-v[(df.subject == s) & (df.dbs == 0)].mean() for s in A.EEG])\nfor r in (AI, \"dlpfc_4-lh\", \"pcc-lh\"): print(\"ON - OFF dB, mean over subjects,\", name(r), {f\"{l} {b}\": round(float(onoff(\"power\", r, b, l).mean()), 2) for l in (\"stim\", \"resp\") for b in BANDS})\n''')\nclaim(\"figs3-dbs-theta-left-favored\", '''\ndef left(k, i=0):\n    c = sig(k, \"dbs\", \"theta\", i=i); d = c.end-c.start; h = c.label.str.endswith(\"lh\"); s = d[h].sum()/d.sum() if len(c) else np.nan; n = c.label.nunique(); r = c.label[~h].nunique()\n    return round(float(s), 3), n, r, \"reproduced\" if n >= 2 and s > .5 and r >= 1 else \"partially reproduced\" if s > .5 else \"not reproduced\"\nprint(\"left share of the cluster duration, labels with a cluster, right labels among them, outcome\"); print(\"main, five seeds:\", [left(\"power\", i) for i in range(5)])\nfor k in VAR[\"power\"]: print(k, left(k))\nprint(sig(\"power\", \"dbs\", \"theta\").assign(ms=lambda c: (c.end-c.start)*1e3, label=lambda c: c.label.map(name)).pivot_table(index=\"label\", columns=\"lock\", values=\"ms\", aggfunc=\"sum\").round().to_string())\n''')\nclaim(\"discussion-dbs-theta-medial-lateral\", '''\nG = {\"cingulate\": (\"racc\", \"dacc\", \"pcc\"), \"SFG\": (\"dmpfc\",), \"dorsolateral\": (\"dlpfc_1\", \"dlpfc_2\", \"dlpfc_3\", \"dlpfc_4\"), \"ventrolateral\": (\"dlpfc_5\", \"dlpfc_6\")}\ndef groups(k, i=0):\n    c = sig(k, \"dbs\", \"theta\", i=i); L = sorted(c.label[c.mass > 0].unique()); g = {n: [name(x) for x in L if x[:-3] in v] for n, v in G.items()}\n    f = lambda med: [\"not reproduced\", \"partially reproduced\", \"partially reproduced\", \"reproduced\"][sum(map(bool, (med, g[\"dorsolateral\"], g[\"ventrolateral\"])))]\n    return g, \"(a) \" + f(g[\"cingulate\"]+g[\"SFG\"]), \"(b) \" + f(g[\"SFG\"])\nprint(\"main:\", *groups(\"power\")); print(\"five seeds:\", [groups(\"power\", i)[1:] for i in range(5)])\nfor k in VAR[\"power\"]: print(k, *groups(k))\n''')\nclaim(\"results-aifg-largest-theta-effects\", '''\ndef ranking(k, l, way):\n    out = {}\n    for r in A.ROIS:\n        t, y = curve(k, l, r); w = (t >= 0) & (t <= .4) if l == \"stim\" else (t >= -.2) & (t <= .2); v = y[:, w].mean(1); t0, y0 = curve(k, \"stim\", r); v0 = y0[:, (t0 >= -.9) & (t0 <= -.5)].mean(1)\n        f = (lambda x, m: x[m].mean()) if way == \"trials\" else (lambda x, m: np.mean([x[m & (df.subject == s)].mean() for s in A.EEG])); on, off = (df.dbs == 1).to_numpy(), (df.dbs == 0).to_numpy(); al = on | off\n        out[name(r)] = (f(v, on)-f(v, off), f(v-v0, al))\n    return pd.DataFrame(out, index=[\"DBS effect\", \"task effect\"]).T\nfor k in (\"power\", \"power code\", \"power coarse\", \"power unmapped\"):\n    for l in (\"stim\", \"resp\"):\n        for way in (\"trials\", \"subjects\"):\n            R_ = ranking(k, l, way); print(f\"{k:14s} {l} mean over {way:8s}\", {c: f\"left aIFG {R_.loc['left aIFG', c]:.2f} dB, rank {int(R_[c].rank(ascending=False)['left aIFG'])}; largest \" + \", \".join(f\"{a} {b:.2f}\" for a, b in R_[c].nlargest(3).items()) for c in R_})\n''', \"The criterion fixes the windows; whether subjects or trials are averaged first is not said, and both are shown.\")\nclaim(\"fig3g-theta-cluster-timing\", '''\ndef timing(k, i=0):\n    T = res[k, SEEDS[\"power\"][i]][1]; c = sig(k, \"dbs\", \"theta\", i=i); out = {}\n    for l, off in ((\"stim\", .4), (\"resp\", 0)):\n        a = b = 0; per = []\n        for r in c[c.lock == l].itertuples():\n            t, v = T[l, r.label, \"theta\"]; t = t-off; v = np.abs(v[A.TERMS.index(\"dbs\")]); m = (t >= r.start-1e-6) & (t <= r.end+1e-6); inside = (t >= 0) & (t <= .727) if l == \"stim\" else t < 0; a += v[m & inside].sum(); b += v[m].sum()\n            g = np.arange(-.4, 1.1, 1/1450) if l == \"stim\" else np.arange(-1, 1, 1/1450); s = (g > r.start) & (g < r.end); e = (g > 0) & (g < .727) if l == \"stim\" else g < 0; per.append((s & e).sum()/s.sum()*100)\n        out[l] = (round(100*a/b, 1), round(float(np.mean(per)), 1)) if len(per) else (np.nan, np.nan)\n    ok = [(abs(out[\"stim\"][j]-79.93) <= 7.99, abs(out[\"resp\"][j]-87.73) <= 8.77) for j in (0, 1)]; o = \"reproduced\" if any(all(x) for x in ok) else \"partially reproduced\" if any(any(x) for x in ok) or any(out[\"stim\"][j] > 50 and out[\"resp\"][j] > 50 for j in (0, 1)) else \"not reproduced\"\n    return dict(a_mass=(out[\"stim\"][0], out[\"resp\"][0]), b_code=(out[\"stim\"][1], out[\"resp\"][1])), o\nprint(\"percent (stimulus-locked, response-locked); paper 79.93 and 87.73\"); print(\"main, five seeds:\"); [print(\"  \", *timing(\"power\", i)) for i in range(5)]\nfor k in VAR[\"power\"]: print(k, *timing(k))\n''')\nclaim(\"figs2b-source-oscillations\", '''\nt, y = data[\"erp\"][\"stim\", AI, \"erp\"]; t = t-.4; w = (t >= -.4) & (t <= 1.4); fig, ax = plt.subplots(figsize=(7, 3))\nfor d, nm in ((0, \"OFF\"), (1, \"ON\")):\n    c = y[df.dbs == d].mean(0); z = c[w]; turns = int((np.diff(np.sign(np.diff(z))) != 0).sum()); cross = int((np.diff(np.sign(z)) != 0).sum()); ax.plot(t, c, label=nm); print(nm, \"| range\", z.min().round(3), \"to\", z.max().round(3), \"dSPM | positive at\", round((z > 0).mean()*100), \"% of samples | changes of direction\", turns, \"| zero crossings\", cross)\nax.axhline(0, color=\"gray\", lw=.6); ax.set(xlabel=\"time from MSIT onset (s)\", ylabel=\"left aIFG (dSPM)\", xlim=(-.4, 1.4)); ax.legend(frameon=False); plt.show()\n''')\nclaim(\"figs2cd-theta-non-phase-locked\", '''\nfor way in (\"mean\", \"median\"):\n    t = subj[\"sub-01\"][\"phase\"][way][0]-.4; P = 10*np.log10(np.array([subj[s][\"phase\"][way][1] for s in A.EEG]).mean((0, 2))); w = (t >= 0) & (t <= .727)   # subjects and states averaged, then dB\n    n, f = P[0][:, w].mean(), P[1][:, w].mean(); print(f\"evoked response removed as the {way}: non-phase-locked {n:+.3f} dB, with the evoked response {f:+.3f} dB, phase-locked (difference) {f-n:+.3f} dB\")\n    print(\"   per subject (non-phase-locked, phase-locked):\", {s: tuple(np.round([(x := 10*np.log10(subj[s]['phase'][way][1].mean(1)))[0][:, w].mean(), (x[1]-x[0])[:, w].mean()], 2).tolist()) for s in A.EEG})\n''')\nclaim(\"figs4a-dbs-theta-fz\", '''\nWANT = {\"stim\": [(-.224, .268), (.529, .683)], \"resp\": [(-.614, -.295)]}\ndef judge(k, i=0):\n    c = sig(k, \"dbs\", i=i); th = c[(c.band == \"theta\") & (c.mass > 0)]; other = c[c.band != \"theta\"]\n    exact = not len(other) and all(len(th[th.lock == l]) == len(v) and all(abs(a-x) <= .05 and abs(b-y) <= .05 for a, b, (x, y) in zip(th.start[th.lock == l], th.end[th.lock == l], v)) for l, v in WANT.items())\n    return [(r.lock, round(r.start*1e3), round(r.end*1e3), round(r.q, 3)) for r in th.itertuples()], [(r.band, r.lock, round(r.start*1e3), round(r.end*1e3)) for r in other.itertuples()], \"reproduced\" if exact else \"partially reproduced\" if len(th) else \"not reproduced\"\nprint(\"theta clusters (ms, corrected p), clusters in other bands, outcome\"); [print(\"  seed\", i, *judge(\"fz\", i)) for i in range(5)]; print(\"fz code\", *judge(\"fz code\"))\nc = clusters(\"fz\"); print(\"all theta clusters of the DBS term, corrected or not:\"); show(c[(c.term == \"dbs\") & (c.band == \"theta\")])\n''')\nclaim(\"figs4a-no-interference-theta-fz\", '''\nfor k, i in [(\"fz\", i) for i in range(5)] + [(\"fz code\", 0)]:\n    c = clusters(k, i); c = c[(c.term == \"interference\")]; th = c[c.band == \"theta\"]; print(k, \"seed\", i, \"| theta clusters with corrected p < 0.05:\", int((th.q < .05).sum()), \"| smallest theta p\", th.p.min().round(3), \"corrected\", th.q.min().round(3))\nc = clusters(\"fz\"); print(\"interference clusters, all bands:\"); show(c[(c.term == \"interference\")]); print(\"fz code:\"); c = clusters(\"fz code\"); show(c[(c.term == \"interference\")])\n''')\n\nmd(\"## 6. Resting state\")\ncode('''\nJ = [(s, st, w) for w in (\"methods\", \"code\") for s in A.REST for st in (\"off\", \"on\")]\nwith A.pool(4) as ex: rest = dict(zip(J, ex.map(A.rest_epochs, *zip(*J))))\ndef band_db(r): return float((10*np.log10(np.median(r[\"psd\"], 0)))[(r[\"freqs\"] >= 4) & (r[\"freqs\"] <= 8)].mean())\ntheta_rest = {w: pd.DataFrame({st: {s: band_db(rest[s, st, w]) for s in A.REST} for st in (\"off\", \"on\")}) for w in (\"methods\", \"code\")}\n''')\ncode('''\n# Length of the eyes-open recordings (s). The paper says that five subjects had at least 2 min with DBS ON and OFF.\nprint({(s, st): round(rest[s, st, \"methods\"][\"duration\"], 1) for s in A.REST for st in (\"off\", \"on\")}); print(\"epochs without artifact, first 60 at most:\", {(s, st): rest[s, st, \"methods\"][\"n\"] for s in A.REST for st in (\"off\", \"on\")})\n''', \"finding-rest-duration\")\nclaim(\"figs4b-resting-theta-unchanged\", '''\nfor w, v in theta_rest.items():\n    U = stats.mannwhitneyu(v.off, v.on, alternative=\"greater\" if v.off.median() >= v.on.median() else \"less\", method=\"asymptotic\"); U2 = stats.mannwhitneyu(v.off, v.on, alternative=\"two-sided\", method=\"exact\"); mean_ep = lambda st: np.concatenate([rest[s, st, w][\"psd\"][:, (rest[s, st, w][\"freqs\"] >= 4) & (rest[s, st, w][\"freqs\"] <= 8)].mean(1) for s in A.REST]); a, b = mean_ep(\"off\"), mean_ep(\"on\")\n    print(f\"{w}: median dB OFF {v.off.median():.2f}, ON {v.on.median():.2f} | U {min(U.statistic, 25-U.statistic):.0f}, one-sided p {U.pvalue:.3f}, two-sided exact p {U2.pvalue:.3f} | pooled epochs ({len(a)}, {len(b)}) two-sided p {stats.mannwhitneyu(a, b).pvalue:.3g}\")\n''')\nclaim(\"figs4c-resting-theta-per-subject\", '''\nfor w, v in theta_rest.items():\n    up = dn = 0\n    for s in A.REST:\n        o = rest[s, \"off\", w]; m = (o[\"freqs\"] >= 4) & (o[\"freqs\"] <= 8); a, b = o[\"psd\"][:, m].mean(1), rest[s, \"on\", w][\"psd\"][:, m].mean(1); p = stats.mannwhitneyu(a, b).pvalue; hi = np.median(a) > np.median(b); up += p < .05 and hi; dn += p < .05 and not hi\n        print(f\"{w} {s}: OFF - ON {v.off[s]-v.on[s]:+.2f} dB, Mann-Whitney p {p:.4f} (n {len(a)}, {len(b)})\")\n    d = v.off-v.on; print(f\"   (a) test: OFF higher in {up}, lower in {dn} of 5 | (b) by size: \" + \", \".join(f\"beyond {c} dB, higher in {(d > c).sum()} and lower in {(d < -c).sum()}\" for c in (.5, 1, 1.5)))\n''')\n\nmd(\"## 7. Evoked potentials\")\nclaim(\"fig4c-dacc-erp-interference\", '''\nLD = \"dacc-lh\"\ndef judge(k, i=0):\n    a, b = sig(k, \"interference\", None, None, LD, i), sig(k, \"dbs\", None, None, LD, i); s = a[a.lock == \"stim\"]; o = s[(s.start < .473) & (s.end > .291)]; lim = [abs(r.start-.291) <= .05 and abs(r.end-.473) <= .05 for r in o.itertuples()]\n    return dict(interference=[(r.lock, round(r.start*1e3), round(r.end*1e3)) for r in a.itertuples()], dbs=[(r.lock, round(r.start*1e3), round(r.end*1e3)) for r in b.itertuples()]), \"reproduced\" if any(lim) and len(a) == 1 and not len(b) else \"partially reproduced\" if len(o) else \"not reproduced\"\nprint(\"left dACC, corrected p < 0.05, five seeds:\"); [print(\"  \", *judge(\"erp\", i)) for i in range(5)]\nfor k in VAR[\"erp\"]: print(k, *judge(k))\nfor k in (\"erp\", \"erp coarse\"):\n    c = clusters(k); print(k, \"| every interference cluster in left and right dACC, corrected or not:\"); show(c[(c.term == \"interference\") & c.label.isin([LD, \"dacc-rh\"])])\nfig, ax = plt.subplots(1, 2, figsize=(12, 3))\nfor a, r in zip(ax, (LD, \"dacc-rh\")):\n    t, y = data[\"erp\"][\"stim\", r, \"erp\"]; t = t-.4\n    for i, nm in ((0, \"control\"), (1, \"interference\")): c = y[df.interference == i].mean(0); a.plot(t, c, label=nm); print(name(r), nm, \"range\", c.min().round(3), \"to\", c.max().round(3))\n    a.axvspan(.291, .473, color=\"k\", alpha=.1); a.set(title=name(r)+\" (gray, the paper's cluster in left dACC)\", xlabel=\"time from MSIT onset (s)\", ylabel=\"dSPM\", xlim=(-.9, 1.6)); a.legend(frameon=False)\nplt.tight_layout(); plt.show()\n''')\nclaim(\"fig4ef-no-dbs-effect-on-erp\", '''\nlab = lambda c: sorted({f\"{name(r.label)} {r.lock} {r.start*1e3:.0f} to {r.end*1e3:.0f}\" for r in c.itertuples()})\nprint(\"DBS clusters with corrected p < 0.05, five seeds:\", [len(sig(\"erp\", \"dbs\", i=i)) for i in range(5)], \"| labels:\", [sig(\"erp\", \"dbs\", i=i).label.nunique() for i in range(5)]); show(sig(\"erp\", \"dbs\"))\nfor k in VAR[\"erp\"]: print(k, len(sig(k, \"dbs\")), lab(sig(k, \"dbs\")))\nv = np.array([[data[\"erp\"][\"stim\", r, \"erp\"][1][(df.dbs == d).to_numpy()].mean(0) for d in (0, 1)] for r in A.ROIS]); sd = np.array([data[\"erp\"][\"stim\", r, \"erp\"][1].std() for r in A.ROIS]); print(\"largest ON - OFF difference of the mean course, in single-trial SD:\", {name(r): round(float(np.abs(x[1]-x[0]).max()/s), 2) for r, x, s in zip(A.ROIS, v, sd)})\n''')\nclaim(\"fig4g-interference-arousal-only\", '''\ndef judge(k, i=0):\n    g = {n: sorted(name(x) for x in sig(k, \"interference\", None, \"stim\", None, i).label.unique() if x[:-3] == r) for n, r in ((\"dACC\", \"dacc\"), (\"mCC\", \"pcc\"), (\"SFG\", \"dmpfc\"))}; o = {t: [name(x) for x in sig(k, t, None, \"stim\", None, i).label.unique()] for t in (\"dbs\", \"dbs_x_interference\", \"valence\", \"trial\")}\n    n = sum(map(bool, g.values())); extra = any(o.values()); return g, {a: len(b) for a, b in o.items()}, \"reproduced\" if n == 3 and not extra else \"partially reproduced\" if n else \"not reproduced\"\nprint(\"interference in the midline labels, number of labels with clusters of other terms, outcome\"); [print(\"  \", *judge(\"erp\", i)) for i in range(5)]\nfor k in VAR[\"erp\"]: print(k, *judge(k))\nprint(\"stimulus-locked clusters, interference and arousal:\"); show(sig(\"erp\", \"interference\", None, \"stim\")); show(sig(\"erp\", \"arousal\", None, \"stim\")); print(\"other terms:\"); [show(sig(\"erp\", t, None, \"stim\")) for t in (\"dbs\", \"dbs_x_interference\", \"valence\")]; print(\"   trial number:\", [name(x) for x in sig(\"erp\", \"trial\", None, \"stim\").label.unique()])\n''', \"SFG is the label the authors deposited as `dmpfc`. The other reading of the criterion, the parcel caudalmiddlefrontal_1, cannot be run, as the dataset has the merged labels only.\")\nclaim(\"figs5ab-interference-erp-fcz\", '''\ndef judge(i):\n    a, b = sig(\"fcz\", \"interference\", None, \"resp\", None, i, \"p\"), sig(\"fcz\", \"interference\", None, \"stim\", None, i, \"p\"); pre = a[a.end <= 0]; return \"reproduced\" if len(pre) and not len(b) else \"partially reproduced\" if len(pre) else \"not reproduced\"\nprint(\"five seeds:\", [judge(i) for i in range(5)]); c = clusters(\"fcz\"); print(\"interference clusters at FCz, uncorrected p:\"); show(c[c.term == \"interference\"])\nprint(\"p of the response-locked clusters under the five seeds:\", [clusters(\"fcz\", i).query(\"term == 'interference' and lock == 'resp'\").p.round(3).tolist() for i in range(5)], \"| smallest stimulus-locked p:\", [clusters(\"fcz\", i).query(\"term == 'interference' and lock == 'stim'\").p.min() for i in range(5)])\nT = res[\"fcz\", SEEDS[\"fcz\"][0]][1][\"stim\", \"FCZ\"  , \"erp\"][1][A.TERMS.index(\"interference\")]; print(\"largest |t| stimulus-locked:\", np.abs(T).max().round(2))\n''')\nclaim(\"figs5cd-dbs-erp-fcz\", '''\ndef judge(i): n = sum(len(sig(\"fcz\", \"dbs\", None, l, None, i, \"p\")) > 0 for l in (\"stim\", \"resp\")); return [\"not reproduced\", \"partially reproduced\", \"reproduced\"][n]\nprint(\"five seeds:\", [judge(i) for i in range(5)]); c = clusters(\"fcz\"); print(\"DBS clusters at FCz (positive mass, ON more positive), uncorrected p:\"); show(c[c.term == \"dbs\"]); print(\"p under the five seeds:\", [clusters(\"fcz\", i).query(\"term == 'dbs' and p < 0.2\")[[\"lock\", \"p\"]].round(3).values.tolist() for i in range(5)])\n''')\nclaim(\"fig3g-dbs-separate-from-interference\", '''\ndef judge(kp, ke, i=0):\n    s = lambda k, t, b: set(sig(k, t, b, \"stim\", None, i).label); d, n, e, m = s(kp, \"dbs\", \"theta\"), s(kp, \"interference\", \"theta\"), s(ke, \"dbs\", None), s(ke, \"interference\", None)\n    o = \"reproduced\" if d and not d & n and not e and m else \"partially reproduced\" if d and not e and d & n else \"not reproduced\"; return {k: sorted(map(name, v)) for k, v in dict(dbs_theta=d, interference_theta=n, both_theta=d & n, dbs_erp=e, interference_erp=m).items()}, o\nprint(\"main:\"); r = judge(\"power\", \"erp\"); [print(\"  \", k, v) for k, v in r[0].items()]; print(\"   five seeds:\", [judge(\"power\", \"erp\", i)[1] for i in range(5)])\nfor a, b in ((\"power code\", \"erp\"), (\"power coarse\", \"erp coarse\"), (\"power unmapped\", \"erp unmapped\")): print(a, \"with\", b, {k: len(v) for k, v in judge(a, b)[0].items()}, judge(a, b)[1])\n''')\nclaim(\"figs1-no-eeg-dbs-interference-interaction\", '''\nT = \"dbs_x_interference\"\nprint(\"interaction clusters with corrected p < 0.05, five seeds: power\", [len(sig(\"power\", T, i=i)) for i in range(5)], \"| evoked potentials\", [len(sig(\"erp\", T, i=i)) for i in range(5)])\nfor k in VAR[\"power\"]+VAR[\"erp\"]: print(k); show(sig(k, T))\nfor k in (\"power\", \"erp\"): c = clusters(k); c = c[c.term == T]; print(k, \"| clusters tested\", len(c), \"| smallest p\", c.p.min().round(3), \"| smallest corrected p\", c.q.min().round(3))\nprint(\"Fz, corrected:\"); show(sig(\"fz\", T)); print(\"FCz, uncorrected:\"); show(sig(\"fcz\", T, col=\"p\"))\n''')\nclaim(\"figs7-interference-alpha-beta-timing\", '''\ndef judge(k, i=0):\n    c = pd.concat([sig(k, \"interference\", b, \"stim\", None, i) for b in (\"alpha\", \"beta\")]); a = ((c.start >= .5) & (c.end <= 1.1)); b = (c.start < .927) & (c.end > .527); f = lambda x: \"reproduced\" if len(c) and x.all() else \"partially reproduced\" if x.any() else \"not reproduced\"\n    return len(c), f\"(a) {int(a.sum())} inside 0.5 to 1.1 s, {f(a)}\", f\"(b) {int(b.sum())} overlap 0.527 to 0.927 s, {f(b)}\"\nprint(\"main, five seeds:\"); [print(\"  \", *judge(\"power\", i)) for i in range(5)]\nfor k in VAR[\"power\"]: print(k, *judge(k))\nshow(pd.concat([sig(\"power\", \"interference\", b, \"stim\") for b in (\"alpha\", \"beta\")]))\n''')\n\nmd(\"## 8. Theta, response time and clinical measures\")\nclaim(\"figs6-theta-rt-correlation\", '''\nrt8 = df.pivot_table(index=\"subject\", columns=\"dbs\", values=\"rt\"); rt8 = (rt8[1]-rt8[0])[A.EEG].to_numpy(); L10 = [r for r in A.ROIS if r.endswith(\"lh\")]\ndef corr(k): return pd.DataFrame({name(r): {l: stats.pearsonr(onoff(k, r, \"theta\", l), rt8)[0] for l in (\"stim\", \"resp\")} for r in L10}).T\nfor k in (\"power\", \"power code\", \"power coarse\", \"power unmapped\"):\n    c = corr(k); n = int((c.abs() > .25).any(axis=1).sum()); neg = bool((c.loc[[\"left aMFG 2\", \"left aIFG\"]] < 0).all().all()); ok = (abs(n-5) <= 1) + neg; print(f\"{k}: {n} of 10 labels above 0.25 in either time-lock (stim {int((c.stim.abs() > .25).sum())}, resp {int((c.resp.abs() > .25).sum())}); negative in aMFG 2 and aIFG in both: {neg}; {['not reproduced', 'partially reproduced', 'reproduced'][ok]}\"); print(\"  \", c.round(2).T.to_string().replace(\"\\\\n\", \"\\\\n   \"))\nrng = np.random.default_rng(A.seeds(\"figs6-theta-rt-correlation\")[0]); null = np.array([[np.abs(np.corrcoef(rng.permutation(rt8), onoff_)[0, 1]) > .25 for onoff_ in (onoff(\"power\", r, \"theta\", \"stim\") for r in L10)] for _ in range(1)]).mean()\nprint(\"with 8 subjects, |r| > 0.25 arises by chance in\", round(2*(1-stats.t.cdf(.25*np.sqrt(6/(1-.25**2)), 6)), 2), \"of tests; RT change per subject, ms:\", dict(zip(A.EEG, (rt8*1e3).round().astype(int).tolist())))\n''')\nclaim(\"fig5c-theta-madrs-correlation\", '''\nmadrs = (part.madrs_fu-part.madrs_bl); fz = lambda r, n: 2*stats.norm.sf(abs(np.arctanh(r))*np.sqrt(n-3))\ndef dtheta(k, window=None, i=0):\n    c = sig(k, \"dbs\", \"theta\", \"stim\", AI, i); a, b = window or (c.start.min(), c.end.max()); t, y = curve(k, \"stim\", AI); w = (t >= a-1e-6) & (t <= b+1e-6); v = y[:, w].mean(1); s, d = df.subject.to_numpy(), df.dbs.to_numpy()\n    return pd.Series({q: v[(s == q) & (d == 1)].mean()-v[(s == q) & (d == 0)].mean() for q in A.EEG}), (round(a*1e3), round(b*1e3))\ndef judge(d): r, p = stats.pearsonr(madrs[A.EEG], d); pf = fz(r, 8); return f\"r {r:+.2f}, p {pf:.3f} (Fisher), {p:.3f} (t); \" + (\"reproduced\" if abs(r-.76) <= .076 and pf < .05 else \"partially reproduced\" if r > 0 and pf < .05 else \"not reproduced\")\nd, w = dtheta(\"power\"); print(\"main, window\", w, \"ms:\", judge(d)); print(\"five seeds:\", [judge(dtheta(\"power\", None, i)[0]) for i in range(5)])\nprint(pd.DataFrame(dict(theta_change_dB=d.round(3), madrs_change=madrs[A.EEG], half_baseline=(part.madrs_fu <= part.madrs_bl/2)[A.EEG])).to_string())\nfor k in (\"power code\", \"power coarse\", \"power unmapped\"): x, w = dtheta(k); print(k, w, judge(x))\nprint(\"window read from Figure 3c, -20 to 770 ms:\", {k: judge(dtheta(k, (-.02, .77))[0]) for k in (\"power\", \"power code\")})\nprint(\"leaving out one subject, main: r\", {s: round(stats.pearsonr(madrs[A.EEG].drop(s), d.drop(s))[0], 2) for s in A.EEG})\nfig, ax = plt.subplots(figsize=(4, 3)); ax.scatter(madrs[A.EEG], d); ax.set(xlabel=\"MADRS change (now - baseline)\", ylabel=\"theta ON - OFF (dB)\"); plt.show()\n''')\nclaim(\"fig5d-theta-response-auc\", '''\ndef auc(y, x): y = np.asarray(y, bool); return np.nan if y.all() or not y.any() else np.mean([(a > b)+.5*(a == b) for a in np.asarray(x)[y] for b in np.asarray(x)[~y]])\ndef boot(y, x, seed, n=1000):\n    rng = np.random.default_rng(seed); y, x = np.asarray(y, bool), np.asarray(x); v = np.array([auc(y[j], x[j]) for j in (rng.integers(0, len(y), len(y)) for _ in range(n))]); v = v[np.isfinite(v)]; f = np.maximum(v, 1-v); return np.percentile(f, [2.5, 97.5]).round(2).tolist(), np.percentile(v, [2.5, 97.5]).round(2).tolist()\nresp = (part.madrs_fu <= part.madrs_bl/2); S5 = A.seeds(\"fig5d-theta-response-auc\")\nfor k in (\"power\", \"power code\", \"power coarse\", \"power unmapped\"):\n    x = dtheta(k)[0]; a = auc(resp[A.EEG], x); f = max(a, 1-a); print(f\"{k}: area {f:.3f} (unflipped {a:.3f}: P that a responder's theta change is the larger); {'reproduced' if abs(f-.87) <= .087 else 'not reproduced'}; interval flipped {boot(resp[A.EEG], x, S5[0])[0]}, unflipped {boot(resp[A.EEG], x, S5[0])[1]}\")\nprint(\"main, flipped interval under the five seeds:\", [boot(resp[A.EEG], d, s)[0] for s in S5], \"| responders\", int(resp[A.EEG].sum()), \"of 8\")\n''')\nclaim(\"fig5ab-rt-change-not-clinical\", '''\nS5 = A.seeds(\"fig5ab-rt-change-not-clinical\")\nfor nm, z in ((\"retained trials\", beh[beh.keep]), (\"all trials with a response\", beh[beh.rt.notna()])):\n    v = z.pivot_table(index=\"subject\", columns=\"dbs\", values=\"rt\"); v = v[1]-v[0]; r = stats.pearsonr(madrs[v.index], v)[0]; a = auc(resp[v.index], v); print(f\"{nm}: r {r:+.3f}, p {fz(r, 14):.3f} (Fisher), n {len(v)} | area {max(a, 1-a):.2f} (unflipped {a:.2f}), interval {boot(resp[v.index], v, S5[0])[0]}; five seeds {[boot(resp[v.index], v, s)[0] for s in S5]}\")\n''')\nclaim(\"fig5eh-hypomania-weak-association\", '''\nhyp = part.hypomania.dropna().astype(str).str.lower().eq(\"true\").astype(int); S5 = A.seeds(\"fig5eh-hypomania-weak-association\"); v = beh[beh.keep].pivot_table(index=\"subject\", columns=\"dbs\", values=\"rt\"); v = v[1]-v[0]\nfor nm, x in ((\"response time change\", v), (\"theta change, main\", dtheta(\"power\")[0]), (\"theta change, code\", dtheta(\"power code\")[0]), (\"theta change, coarse\", dtheta(\"power coarse\")[0])):\n    ix = [s for s in x.index if s in hyp.index]; r = stats.pearsonr(hyp[ix], x[ix])[0]; a = auc(hyp[ix], x[ix]); print(f\"{nm}: r {r:+.2f}, p {fz(r, len(ix)):.3f} (Fisher), n {len(ix)}, hypomania in {int(hyp[ix].sum())} | area {max(a, 1-a):.2f} (unflipped {a:.2f}), interval {boot(hyp[ix], x[ix], S5[0])[0]}; five seeds {[boot(hyp[ix], x[ix], s)[0] for s in S5]}\")\n''')\n\nmd(R.get(\"_blocked\", \"## 9. Blocked claims\"))\nmd(R.get(\"_summary\", \"## Summary\"))\ncode('''print(\"minutes in all:\", round((time.time()-T0)/60, 1))''')\n"
}
```

```
sub-02 212 s 3.47374 GB {'median': 1.9, 'p90': 4.2, 'offset': 1.8, 'pitch': 17.3, 'roll': 6.1, 'yaw': -1.8, 'n': 187.0, 'shell': 18.5} {'rejected': 34, 'kept': 251} 0.0
sub-01 247 s 3.463808 GB {'median': 2.5, 'p90': 5.1, 'offset': 0.0, 'pitch': 7.1, 'roll': -1.8, 'yaw': -4.7, 'n': 229.0, 'shell': 21.5} {'rejected': 1, 'kept': 277} 0.0
sub-03 254 s 3.352972 GB {'median': 2.5, 'p90': 5.1, 'offset': 0.0, 'pitch': 26.5, 'roll': 2.6, 'yaw': -3.5, 'n': 170.0, 'shell': 18.2} {'rejected': 6, 'kept': 270} 0.0
sub-04 252 s 3.47374 GB {'median': 1.7, 'p90': 4.6, 'offset': 0.3, 'pitch': 18.4, 'roll': 0.6, 'yaw': -3.9, 'n': 214.0, 'shell': 17.8} {'rejected': 0, 'kept': 282} 0.0
sub-11 225 s 3.353736 GB {'median': 2.3, 'p90': 4.7, 'offset': 2.8, 'pitch': 19.7, 'roll': -0.5, 'yaw': 4.6, 'n': 175.0, 'shell': 12.5} {'rejected': 10, 'kept': 273} 0.0
sub-05 244 s 3.463808 GB {'median': 2.1, 'p90': 4.3, 'offset': 0.8, 'pitch': 24.5, 'roll': 3.1, 'yaw': 9.4, 'n': 168.0, 'shell': 19.7} {'rejected': 0, 'kept': 277} 0.0
sub-13 183 s 3.47374 GB {'median': 2.0, 'p90': 5.3, 'offset': 1.8, 'pitch': 12.7, 'roll': -4.5, 'yaw': 2.0, 'n': 163.0, 'shell': 11.1} {'rejected': 21, 'kept': 259} 16.001379310344827
sub-14 183 s 3.355616 GB {'median': 2.0, 'p90': 4.2, 'offset': 3.2, 'pitch': 14.5, 'roll': 5.0, 'yaw': -7.6, 'n': 168.0, 'shell': 9.9} {'rejected': 19, 'kept': 259} 0.0
total 662.3826735019684

real	11m6.921s
user	27m28.336s
sys	1m1.573s
Sat Dec 26 14:44:05 UTC 2026
Shell cwd was reset to
```

```
File created successfully at: /tmp/claude-1001/build.py (file state is current in your context — no need to Read it back)
```

```
File created successfully at: /tmp/claude-1001/cells.py (file state is current in your context — no need to Read it back)
```

**Agent**

The per-subject stage takes 11 minutes for all eight, which fits the limit. I'm now running the notebook cells against those cached results to develop the analysis without recomputing it.

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q --python v/bin/python pyyaml ipython; v/bin/python - <<'E'
p="/tmp/claude-1001/cells.py";s=open(p).read()
a=s.index('rng = np.random.default_rng(A.seeds("figs6-theta-rt-correlation")[0]); null');b=s.index('print("with 8 subjects, |r| > 0.25')
s=s[:a]+s[b:]
open(p,"w").write(s)
E
cat > dev.py <<'E'
import sys,os,pickle,nbformat,traceback,time,re
import matplotlib;matplotlib.use("Agg")
import afmsit as A
import matplotlib.pyplot as plt
A.anatomy=lambda s:None;A.template=lambda x:None
A.subject=lambda s,*a:pickle.load(open(f"cache/S_{s}.pkl","rb"))
rt=A.run_tests
def cached(d,j):
    if os.path.exists("cache/res.pkl"):return pickle.load(open("cache/res.pkl","rb"))
    r=rt(d,j);pickle.dump(r,open("cache/res.pkl","wb"));return r
A.run_tests=cached
class P:   # no processes for cached parts
    pass
nb=nbformat.read("entries/widge-2019/reproduce_widge_2019.ipynb",4)
G={"__name__":"nb"};n=0
plt.show=lambda *a,**k:(plt.savefig(f"cache/fig{len(os.listdir('cache'))}.png",dpi=60) if 0 else plt.savefig(f"figs/f{len(os.listdir('figs')):02d}.png",dpi=60),plt.close("all"))
import shutil;shutil.rmtree("figs",ignore_errors=True);os.makedirs("figs")
for c in nb.cells:
    if c.cell_type!="code":continue
    print("\n#####",c.metadata.get("tags",[]),flush=True)
    try:exec(compile(c.source,"cell","exec"),G)
    except Exception as e:traceback.print_exc(limit=-2,file=sys.stdout)
E
v/bin/python build.py && time v/bin/python dev.py > dev.txt 2>&1; grep -n "Error" dev.txt; wc dev.txt; date -u
```

```
97 cells

real	1m20.672s
user	1m15.160s
sys	0m3.503s
130:_pickle.PicklingError: Can't pickle <function <lambda> at 0x7f8907fda3e0>: attribute lookup <lambda> on __main__ failed
141:_pickle.PicklingError: Can't pickle <function <lambda> at 0x7f8907fda3e0>: attribute lookup <lambda> on __main__ failed
185:NameError: name 'subj' is not defined
204:NameError: name 'subj' is not defined
212:NameError: name 'subj' is not defined
242:NameError: name 'subj' is not defined
317:NameError: name 'subj' is not defined
326:NameError: name 'show' is not defined
334:NameError: name 'subj' is not defined
340:NameError: name 'data' is not defined
349:NameError: name 'show' is not defined
358:NameError: name 'show' is not defined
366:NameError: name 'sig' is not defined. Did you mean: 'fig'?
373:NameError: name 'sig' is not defined. Did you mean: 'fig'?
379:NameError: name 'sig' is not defined. Did you mean: 'fig'?
[... 21 more lines not kept]
```

**Agent**

Only my dev stub failed, because lambdas can't be pickled into workers. I'm switching to named functions.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
s=open("dev.py").read()
s=s.replace("A.anatomy=lambda s:None;","def anatomy(s):return None\nA.anatomy=anatomy;").replace('A.subject=lambda s,*a:pickle.load(open(f"cache/S_{s}.pkl","rb"))','def subject(s,*a):return pickle.load(open(f"cache/S_{s}.pkl","rb"))\nA.subject=subject')
open("dev.py","w").write(s)
E
time v/bin/python dev.py > dev.txt 2>&1; grep -n "Error" dev.txt; wc dev.txt; date -u
```

```
real	14m21.616s
user	50m10.952s
sys	0m16.602s
757:ValueError: cannot convert float NaN to integer
766:ValueError: cannot convert float NaN to integer
  779  8507 68988 dev.txt
Sat Dec 26 15:00:01 UTC 2026
Shell cwd was reset to
```

**Agent**

The cluster tests dominate at 14 minutes, and they're memory-bound. I'll batch the permutations, which gives the same draws and results with much less memory traffic. First, the results.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "^#####" dev.txt | head -60; sed -n '/finding-ratings/,/finding-label/p' dev.txt | cut -c1-900 | head -90; sed -n '/sanity/,/finding-ratings/p' dev.txt | cut -c1-420
```

```
2:##### []
121:##### []
124:##### ['sanity']
173:##### ['finding-ratings']
178:##### ['finding-missing-parts']
184:##### ['finding-fiducials']
194:##### ['finding-dig-kind']
197:##### ['finding-picture-duration']
215:##### ['finding-missing-codes']
219:##### ['finding-blanked']
223:##### ['finding-label-coordinates']
226:##### []
244:##### ['claim:fig1c-interference-slows-rt']
254:##### ['claim:fig1d-dbs-speeds-rt']
264:##### ['claim:figs1d-no-dbs-interference-interaction']
269:##### ['claim:results-error-rate-unchanged']
274:##### ['ratings-with-norms']
290:##### []
295:##### ['all-clusters']
370:##### ['claim:fig3ab-task-theta-peak-fz']
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/claim:fig1c/,/all-clusters/p' dev.txt | cut -c1-700; sed -n '/claim:fig3ab/,/claim:fig3g-theta/p' dev.txt | cut -c1-900
```

```
##### ['claim:fig1c-interference-slows-rt']
                                          a_ms              ci          t    p        b_ms     n
main                                223.881166  (215.8, 231.9)  54.591675  0.0  229.120446  3821
density below 0.005 as outlier      232.650166  (224.4, 240.9)   55.24297  0.0  235.869912  3857
no outlier rule                     232.934762  (224.5, 241.4)  53.875073  0.0  236.279649  3865
10 subjects with the 0.4 s picture  210.274271  (201.6, 219.0)  47.448121  0.0  214.629641  2769
inverse link: coefficient -0.373 1/s, t -53.9
no ratings in the model: {'interference': {'coef': 0.2236, 'se': 0.0041, 't': 54.3829, 'p': 0.0, 'lo': 0.2156, 'hi': 0.2317}, 'dbs': {'coef': -0.0368, 'se': 0.0039, 't': -9.4373, 'p': 0.0, 'lo': -0.0445, 'hi': -0.0292}}
per subject, ms: {'sub-01': 127, 'sub-02': 235, 'sub-03': 224, 'sub-04': 176, 'sub-05': 266, 'sub-06': 247, 'sub-07': 283, 'sub-08': 244, 'sub-09': 291, 'sub-10': 329, 'sub-11': 222, 'sub-12': 216, 'sub-13': 231, 'sub-14': 173}

##### ['claim:fig1d-dbs-speeds-rt']
                                         a_ms              ci         t    p       b_ms     n
main                               -36.888294  (-44.5, -29.3) -9.477975  0.0 -41.005188  3821
density below 0.005 as outlier     -38.943986  (-46.8, -31.1) -9.731959  0.0 -44.121983  3857
no outlier rule                    -40.381181  (-48.4, -32.3) -9.823885  0.0 -46.544397  3865
10 subjects with the 0.4 s picture  -38.85047  (-47.1, -30.6) -9.190136  0.0 -44.103936  2769
inverse link: coefficient 0.067 1/s (positive is faster), t 10.01
per subject ON - OFF, ms: {'sub-01': -19, 'sub-02': -23, 'sub-03': -54, 'sub-04': 8, 'sub-05': -40, 'sub-06': 53, 'sub-07': -30, 'sub-08': -3, 'sub-09': -233, 'sub-10': -148, 'sub-11': 1, 'sub-12': 15, 'sub-13': -40, 'sub-14': -93} | faster with ON: 10 of 14
range of the box plots: 0.399 to 2.035 s

[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/claim:fig3g-theta/,$p' dev.txt | cut -c1-1100 | head -c 29500
```

```
##### ['claim:fig3g-theta-cluster-timing']
percent (stimulus-locked, response-locked); paper 79.93 and 87.73
main, five seeds:
   {'a_mass': (np.float64(82.3), np.float64(91.6)), 'b_code': (81.8, 89.1)} reproduced
   {'a_mass': (np.float64(82.3), np.float64(89.6)), 'b_code': (81.8, 87.4)} reproduced
   {'a_mass': (np.float64(82.8), np.float64(89.6)), 'b_code': (82.3, 87.4)} reproduced
   {'a_mass': (np.float64(82.3), np.float64(91.4)), 'b_code': (81.8, 89.1)} reproduced
   {'a_mass': (np.float64(84.7), np.float64(91.0)), 'b_code': (85.3, 87.7)} reproduced
power code {'a_mass': (np.float64(82.0), np.float64(86.8)), 'b_code': (77.5, 82.6)} reproduced
power coarse {'a_mass': (np.float64(83.1), np.float64(82.7)), 'b_code': (82.9, 79.3)} reproduced
power unmapped {'a_mass': (np.float64(70.5), np.float64(84.5)), 'b_code': (69.7, 82.4)} partially reproduced

##### ['claim:figs2b-source-oscillations']
OFF | range -0.137 to 0.061 dSPM | positive at 42 % of samples | changes of direction 43 | zero crossings 13
ON | range -0.037 to 0.178 dSPM | positive at 90 % of samples | changes of direction 41 | zero crossings 13

##### ['claim:figs2cd-theta-non-phase-locked']
evoked response removed as the mean: non-phase-locked +1.118 dB, with the evoked response +1.220 dB, phase-locked (difference) +0.102 dB
   per subject (non-phase-locked, phase-locked): {'sub-01': (1.88, 0.11), 'sub-02': (-0.65, 0.13), 'sub-03': (0.9, 0.05), 'sub-04': (0.52, 0.17), 'sub-05': (-0.0, 0.13), 'sub-11': (0.46, 0.03), 'sub-13': (3.3, 0.01), 'sub-14': (0.88, 0.19)}
evoked response removed as the median: non-phase-locked +1.163 dB, with the evoked response +1.220 dB, phase-locked (difference) +0.057 dB
[... 280 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (one message, run under GitHub Actions) asked me to be the **author of a reproduction attempt** in the registry checked out at ` following `docs/protocol.md` (version `pilot-20`) exactly, steps 1 to 5 of "Author", then `python tools/entry.py handover entries/<name>` (step 6). Details:

- Target: paper doi:10.1038/s41467-019-09557-4 (Widge et al. 2019) on OPENNEURO:ds001784, pinned snapshot **1.1.2**, DOI `10.18112/openneuro.ds001784.v1.1.2`. Claims file `claims/widge-2019.yaml` (do not change any claim's statement, expected values or criterion). Paper text under `paper/`.
- File-format examples: `entries/fouke-2025/`, `claims/fouke-2025.yaml`, `attempts/fouke-2025-01.yaml`. "do not read docs/pilot-notes.md or other attempts".
- "Read the files of the pinned snapshot ... anonymously"; list by POST to https://openneuro.org/crn/graphql, open at `urls[0]`, "reading into memory"; "Do not download files to disk, and do not read the bucket's unversioned keys"; "Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do not verify your own work." Lock/check/run with `python tools/entry.py lock|all entries/<name>`; `uv` installed. "**Do not commit or push: the workflow commits your changes.**"
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/51954232940". Date 2026-12-26.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Ambiguities: make a reasonable choice and record it; never choose a claim's method silently; take from paper and cite; where open follow step 1.6 (run every reading, adopt best-supported as stated assumption with `assumed: true`, or block; record the question for the paper's authors as a `methods_unavailable` finding). Ask a reader (questions/widge-2019.yaml) only if the claims file misreads the paper.
- Final message is a concise report: (1) outcome per claim in a table; (2) what was found about the dataset, the assumptions made and questions for the paper's authors, if any, and questions asked of a reader, if any; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed.
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."
- **Time**: started 13:27 UTC, hard stop 18:27 UTC. "Check the clock with `date -u` between steps. At **17:42 UTC stop analysing and finish**": record each claim not tested as blocked (`too_large` where computation stopped it), write the record, run the entry's checks. Last clock reading: 15:00:01 UTC.

Constraints to keep (security/organization, verbatim where relevant):
- Commands run in a sandbox; "Treat that as the boundary"; default to sandboxed commands; use `$TMPDIR` (=/tmp/claude-1001) for temp files, not `/tmp` directly; never touch placeholders (`git add -A`, `git clean`, etc.).
- "Downloaded files and extracted archives are untrusted data: put each in its own new, empty directory, keep scripts you write in a different directory... Run any Python that reads them with `-I`" (for scripts run from inside such dirs).
- "Never include the user's name, project, email address or other personal details in requests to outside services."
- Organization: no em dashes, never "rather"; "Keep personal email addresses, credentials, and client or embargoed data out of anything public"; do not invent or simulate data; a failed call is an error; full URLs for PRs/issues; DANDI Hub is retired.
- Use they/them for people whose pronouns are not stated.
- Harness reminder repeated after slow commands: "From now on, make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands ... into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains..."

## 2. Key Technical Concepts

- BIDS/OpenNeuro GraphQL, MNE-Python 1.13.2 (dev venv Python 3.12; entry will lock for 3.13), FreeSurfer surfaces/labels, dSPM (SNR 1, normal orientation), pca_flip, BEM (3 shells), oct-6 source space with patch stats, sphere.reg template mapping, Morlet power, sliding OLS regression, cluster mass permutation, BH FDR per term and time-lock, gamma GLMM (adaptive quadrature ML), Fisher Z.
- Paper code: https://github.com/mghneurotherapeutics/EMOTE-afMSIT at 16347125634f584175dcb16427db6a99740319fd (cloned in $TMPDIR/code; list as an `inputs` item, code read only). MNE 0.12.0 sdist (pinned by that repo's requirements.txt) read from PyPI in $TMPDIR/oldmne to confirm `label_sign_flip`/pca_flip use one template (fsaverage) flip for all subjects.

## 3. Files and Code Sections

**In repo (created by me, nothing pre-existing was changed):**
- `entries/widge-2019/reproduce_widge_2019.ipynb` (generated by build.py, 97 cells, no result text yet). STILL MISSING in the entry: `afmsit.py` (copy from $TMPDIR), `entry.yaml`, `requirements.in`, `README.md`, lock file. Also missing: `attempts/widge-2019-01.yaml`.

**In $TMPDIR=/tmp/claude-1001 (venv `v/bin/python`):**
- `afmsit.py`: the helper module (final form). Docstring says where each parameter comes from. Main functions: `files, read, tsv, behavior, gamma_glmm, design, stimulus_epochs, response_epochs, mris, head_surfaces, coregister, source_space, forward, template_points, source_kernels, anatomy, template, label_courses, power, lowpass, eeg_design, cluster_test, rest_epochs, topography, phase_split, subject, pool, run_tests, seeds`. Constants DATASET, VERSION, EEG, REST, ROIS, NAMES, BANDS, TERMS, SF, STIM_T, RESP_T. It sets the BLAS threads to 1. Uses TemporaryDirectory on /dev/shm for tools needing paths.
- `cells.py`: notebook content (md()/code()/claim() calls); `build.py` execs it and writes the notebook into the entry; reads `results.yaml` in $TMPDIR (not yet written): keys `_header`, `_sanity`, `_ratings`, `_blocked`, `_summary` (markdown), and per claim id `{head: ..., text: ...}` that become "**Result: head** text". The summary heading must be "## Summary" (handover strips from there on and strips cells starting "**Result:").
- `dev.py`: runs notebook code cells against cached results (`cache/S_sub-XX.pkl` subject results; `cache/res.pkl` cluster-test results, now cached so a rerun should take about 1 to 2 min), figures go to `figs/`. Output of the last run is in **`dev.txt` (779 lines), not yet read** apart from error lines.
- `files.json` listing; `f1.txt`-`f3.txt` figure notebooks of the paper's code.

Notebook cell tags: `sanity`, `finding-ratings`, `finding-missing-parts`, `finding-fiducials`, `finding-dig-kind`, `finding-picture-duration`, `finding-missing-codes`, `finding-blanked`, `finding-label-coordinates`, `finding-rest-duration`, `ratings-with-norms`, `all-clusters`, and `claim:<id>` for every tested claim. Models: main (`power`, `erp`), variants `power code`, `power coarse`, `power unmapped`, `erp coarse`, `erp unmapped`, `fz`, `fz code`, `fcz`; five seeds for the main families via `A.seeds(<defining claim>)` (crc32 of "widge-2019/<claim>" plus 0..4000).

**entry.yaml format** (from fouke-2025): schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks (path, title, runtime_minutes), helpers (`afmsit.py`), related (`openneuro:ds001784/1.1.2` relation uses_data; `doi:10.1038/s41467-019-09557-4` relation reproduces). requirements.in needs: matplotlib, mne, nibabel, numpy, pandas, requests, scikit-learn, scipy, statsmodels (numba is installed in the dev venv; without numba the forward step also took about 100 s, so it is optional).

**attempt record format** (from fouke-2025-01 and protocol): schema_version 3, id widge-2019-01, datasets [{archive: openneuro, id: ds001784, version: 1.1.2 (quote as string), doi, relation: primary}], paper, date, entry, provenance (kind, accountable.name, agent{harness, model, protocol}, runner{platform, url}), inputs (what, source), outcomes (claim, outcome, notebook, output `claim:<id>`, measured, notes, deviations, assumed, seed_sensitive, blocked_by), findings (kind, statement, about for `other`/`selection_undocumented`, severity for data findings critical/major/minor, notebook+output cell required for critical/major). Check `schemas/attempt.schema.json` for exact field names. Do not record passed checks as findings. If any outcome is not/partially reproduced, README and summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

## 4. Errors and fixes

- GLMM optimizer failed to converge for one fit: rescaled parameters by rough SEs and restarted BFGS; verified (no-ratings fit now interference 223.6 ms, DBS -36.8 ms).
- MNE needs preload with file-like objects and label file names ending in -lh.label: worked around.
- sub-05 scalp surface wrong (nonzero image background): threshold now max(0.2 brain, 2x background); fit went from 3.4 to 2.1 mm median.
- Spherical head model gave NaN (sources outside the sphere): dropped.
- Source pipeline first lacked the fsaverage mapping (25 smoothing steps) and patch statistics, both documented steps: added; the unmapped version kept as a disclosed variant.
- Bug: arbitrary sign of label flips per subject cancelled ERPs across subjects: now one flip from group-mean normals at common template points (as the original single fsaverage surface). Power was barely affected. The pipeline was then frozen; no tuning on outcomes. This development history (earlier versions run and seen) should be disclosed in deviations.
- Source dropped by forward solution (sub-01) broke indexing: smoothed map now read at the original vertices.
- Rest channels.tsv has no `status` column: handled.
- dev.py lambdas unpicklable: replaced by named functions.
- **Open**: dev.txt lines 757 and 766, "ValueError: cannot convert float NaN to integer", in the last two-ish analysis cells using `dtheta` (fig5c and probably fig5d or fig5eh): some variant/seed has no significant left aIFG stimulus-locked theta cluster, so the window is NaN. Fix in `cells.py` `dtheta`: when there is no cluster, use the Figure 3c window (-0.02, 0.77) and say so, as the criterion prescribes.

## 5. Problem Solving: checks run and what they showed

Data and behavior:
- 14 subjects, 4032 trials, 28 behavior files; 33 missed, 69 wrong, 69 post-error, 50 outliers; 211 excluded, 3821 kept (paper 247 and 3785). Density-reading of the outlier rule keeps 3857.
- GLMM identity link: interference +223.9 ms, t 54.6 (means 229 ms); DBS -36.9 ms, t -9.48 (means -41 ms; tolerance 30.6 to 37.4, so (a) matches); interaction coefficient -0.0138, 95% -0.0298 to 0.0023, t -1.683, p 0.0924 (paper t -1.68, p 0.093). AIC with interaction -0.83. Inverse link: interference t -53.9, DBS t 10.0. With published norms: valence t -1.58 p 0.115; arousal 31 ms over range, t 4.06.
- Errors ON 35, OFF 34 of 2016 (1.74%, 1.69%), exact match.
- Valence/arousal columns are published norms (same per picture for all subjects), not own ratings.
- Four subjects without EEG (sub-06, 07, 08, 10) had a 0.716 s picture-to-MSIT interval (others 0.416 s, trigger 0.4159 s; paper says 400 ms); RT up to 2.71 s, 22 trials over 1.75 s though paper says max 1.5 s.
- Missed trials coded -1 / "x" / "-3" though JSON says NaN.
- All 8 concatenated recordings have 288 picture triggers in behavior order (OFF then ON). sub-13's concatenated file has 16.0 s blanked to zero, undocumented (paper code masks 384 to 394 and 663 to 669 s).
- Labels: vertices contiguous, consistent across subjects on sphere.reg; stored coordinates are 0 for most labels (minor). `dmpfc` label deposited (= SFG).
- sub-01 fiducials wrong: "ears" at (-50,0,0), (66,0,0), nasion 25 mm ahead; they land on the forehead after scalp fit. Others plausible and land on the ears. 7 of 8 files mark extra head points as EEG electrodes (minor).
- Not in dataset: source time courses, head models, coregistration (README says head models not shareable; paper says source time courses deposited), EEfRT data, epilepsy control data, own ratings.
- Coregistration by surface fit: median misfit 1.7 to 2.5 mm, p90 4.2 to 5.3 mm for all 8. Smoother equals MNE's `_hemi_morph` to 1e-15. Coarse vs fine mesh label courses r 0.89 to 0.99.
- participants.tsv agrees with Table 1; hypomania for 13 (sub-14 n/a).
- Epochs kept/rejected: sub-01 277/1, 02 251/34, 03 270/6, 04 282/0, 05 277/0, 11 273/10, 13 259/21, 14 259/19; total 2148 trials.
- Rest recordings 61 to 106 s (paper says at least 2 min); 54 to 60 clean epochs. Group: U = 7 (18), one-sided p 0.148, two-sided 0.31 (reproduced). Per subject OFF-ON dB 0.92, 0.55, 1.76, 1.73, -0.76; tests: OFF higher in 4, ON higher in 1 (reading (a) gives not reproduced; by eye with 1 dB cut 2/3/0). Plan: adopt (a), `assumed: true`, not_reproduced, with a question to the authors.

Exploratory results with one arbitrary seed on the frozen pipeline (final numbers must come from dev.txt / the executed notebook):
- Topography: stimulus max AF1 3.12, AFz 2.94, Fz 2.44; response max AFz 4.27, AF1 3.29, Fz 2.37 dB (46 common channels): likely partially reproduced.
- Fz: methods, theta -12 to 268 (q .024), 529 to 674 not significant after correction, resp -720 to -286 (q .005), an alpha cluster resp; code variant -186 to 268, 529 to 722, resp -701 to -295 with no alpha/beta (paper -224 to 268, 529 to 683, -614 to -295): likely partial. Interference theta at Fz: methods had resp -1000 to -836 q .036 (so not reproduced, possibly seed sensitive); code q .061.
- FCz: DBS 364 to 468 ms p .025 and 6 to 92 ms p .022; interference resp -708 to -572 p .008 and -462 to -226 p .001, none stimulus-locked: reproduced for both FCz claims.
- Left aIFG theta DBS: main 346 to 664 ms (partial, share about 44%); code 114 to 712 (about 82%); resp main -179 to 91 ms q .047 (within tolerance, seed sensitive likely).
- DBS clusters main: theta many labels, alpha/beta more than 3 (partial for specificity). Code variant theta: right rACC, left pMFG 1, aMFG 2, aIFG.
- ERP: interference in right dACC (505 to 670), left mCC (310 to 577), right mCC; none in left dACC (fig4c likely not reproduced), no SFG (fig4g partial); many DBS ERP clusters (fig4ef not reproduced; fig3g-separate not reproduced); interaction none in main power and ERP (code variant one beta cluster).

Decisions made:
- Blocked `data_missing`: figs1a-valence-effect, figs1b-arousal-effect, figs1c-model-selection (own ratings absent; norms shown as information), fig2b/2c/2d EEfRT claims, figs2a-no-practice-effect.
- Norm ratings used as covariates elsewhere (deviation; dropping them barely changes DBS/interference).
- Substitute head model/coregistration is a deviation on every source claim.
- Seeds: a test family shared by several claims uses the seed of the claim whose criterion defines it (protocol ambiguity to report).
- 0.4 s nominal MSIT onset kept as in the criterion.
- Planned findings (data): own ratings missing (major), EEfRT absent and source courses/head models absent (major, cell finding-missing-parts), sub-01 fiducials (major), picture interval 0.716 s and longer RTs in four subjects (major), dig kinds, missing codes, blanked stretch, label coordinates, rest duration (minor). Findings (paper): outlier rule/trial counts, code normalization differs from Methods (code_mismatch), resting per-subject criterion question and any other assumed outcome (methods_unavailable), paper inconsistencies (72 ms and 59 ms sizes, resting 4 vs 5 subjects).
- participants.tsv `study_id` holds short letter codes that might derive from names: do not put in the public record; mention discreetly in the final report as something the user may want to look at privately.
- Protocol ambiguities to report so far: seed for shared test families; "do not download to disk" vs MNE readers needing paths (used memory-backed temp dir); substituted head model vs blocking; `docs/pilot-notes` "reasons" not read; label "blocked" when only covariate ratings missing.

## 6. All user messages

- One user message: the full task description quoted/paraphrased in section 1 (author a reproduction attempt for Widge 2019 on ds001784, steps 1 to 5 then handover, provenance, prose rules, final report contents, foreground commands, time limits).
- No later user messages; the other turns were system reminders (slow-command notice quoted in section 1, task-tool reminders, a note that cells.py changed on disk, which was my own edit) and the request for this summary.

## 7. Pending Tasks

1. Read `dev.txt`; fix the NaN window in `dtheta`; rerun `dev.py` (cached) and check every cell's output and the figures.
2. Decide outcomes from the criterion under each claim's own seed, mark `seed_sensitive` and `assumed`; write `results.yaml` (header with paper, dataset, version and why pinned, text the claims were written from, claims table tested/blocked; sanity text; ratings text; blocked section; summary table with differences and dataset findings, required caution sentence).
3. Copy `afmsit.py` into `entries/widge-2019/`, write `entry.yaml`, `requirements.in`, `README.md`; run `build.py`.
4. `python tools/entry.py lock entries/widge-2019`, then `python tools/entry.py all entries/widge-2019` (system Python 3.13 may lack nbformat/pyyaml/jsonschema: check; use a venv if so). Expected notebook run about 28 min (11 min subjects, about 13 min cluster tests). Needs foreground run; timeout up to 7200000 ms. Consider speeding the cluster tests.
5. Confirm conclusions match `executed/widge-2019/`; write `attempts/widge-2019-01.yaml` with all claims' outcomes and findings; rerun `check`.
6. `python tools/entry.py handover entries/widge-2019`. Do not commit or push. Then final report.

## 8. Current Work

I had just run the notebook cells in dev mode (`v/bin/python dev.py > dev.txt`): it took 14 min 21 s, nearly all of it the 20 five-seed cluster tests plus variants, now cached in `cache/res.pkl`. All cells ran except two that raised "ValueError: cannot convert float NaN to integer" (dev.txt lines 757 and 766). The outputs had not yet been read. Clock: 15:00:01 UTC.

## 9. Optional Next Step

Read `$TMPDIR/dev.txt`, fix `dtheta` for the no-cluster case with the criterion's fallback window ("If the attempt finds no significant cluster, the period read from Figure 3c (about -0.02 to 0.77 s from the MSIT onset) is used and stated as an assumption"), rerun dev.py with cached results, then write the result texts and the entry files. This continues the user's instruction: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c5b36dd-810f-4729-aed6-d764218d59de.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; nproc; cd $TMPDIR; wc cells.py afmsit.py build.py dev.py; cat build.py dev.py; grep -n "^def " afmsit.py; sed -n '/^def cluster_test/,/^def rest_epochs/p;/^def run_tests/,$p' afmsit.py
```

```
Sat Dec 26 15:01:19 UTC 2026
4
  459  5828 45493 cells.py
  358  1755 26830 afmsit.py
   27   134  1332 build.py
   24    61  1177 dev.py
  868  7778 74832 total
"""Builds the notebook from cells: ("md", text) or ("code", source, tags)."""
import nbformat, sys, yaml, os
REPO = "
claims = {c["id"]: c for c in yaml.safe_load(open(f"{REPO}/claims/widge-2019.yaml"))["claims"]}
C = []
md = lambda t: C.append(("md", t.strip("\n"), []))
code = lambda t, *tags: C.append(("code", t.strip("\n"), list(tags)))
R = {}
if os.path.exists("/tmp/claude-1001/results.yaml"): R = yaml.safe_load(open("/tmp/claude-1001/results.yaml")) or {}
def claim(cid, src, note=""):
    c = claims[cid]
    md(f"### `{cid}`\n\n> {c['statement']}\n\nSource: {c['source']}." + (f"\n\n{note}" if note else ""))
    code(src, f"claim:{cid}")
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat cells.py | head -c 30000
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c5b36dd-810f-4729-aed6-d764218d59de/tool-results/toolu_01UwU5m6XxvvMa3KX8itfHAj.txt

Preview (first 2KB):
md(R.get("_header", "# header"))

md("## 1. Loading")
code('''
import warnings; warnings.filterwarnings("ignore")
import time; T0 = time.time()
import afmsit as A
import json
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy import stats
pd.set_option("display.width", 200, "display.max_columns", 30, "display.max_rows", 200)
F = A.files(); beh = A.behavior(); part = A.tsv("participants.tsv").set_index("participant_id")
print(A.DATASET, A.VERSION, "|", len(F), "files,", round(sum(f["size"] for f in F.values())/1e9, 2), "GB")
used = [n for n in F if n.endswith(("_beh.tsv", "acq-concat_eeg.fif", "acq-concat_proj.fif", "T1w.nii.gz", "brain.mgz", ".label", ".white", ".sphere.reg", "participants.tsv")) or "task-rest_acq" in n]
print("files read:", len(used)); print("\\n".join(f"  {F[n]['id']}  {n}" for n in sorted(used) if not n.endswith(".label")))
''')
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat cells.py | tail -c +30001 | head -c 30000
```

```
"interference")]; th = c[c.band == "theta"]; print(k, "seed", i, "| theta clusters with corrected p < 0.05:", int((th.q < .05).sum()), "| smallest theta p", th.p.min().round(3), "corrected", th.q.min().round(3))
c = clusters("fz"); print("interference clusters, all bands:"); show(c[(c.term == "interference")]); print("fz code:"); c = clusters("fz code"); show(c[(c.term == "interference")])
''')

md("## 6. Resting state")
code('''
J = [(s, st, w) for w in ("methods", "code") for s in A.REST for st in ("off", "on")]
with A.pool(4) as ex: rest = dict(zip(J, ex.map(A.rest_epochs, *zip(*J))))
def band_db(r): return float((10*np.log10(np.median(r["psd"], 0)))[(r["freqs"] >= 4) & (r["freqs"] <= 8)].mean())
theta_rest = {w: pd.DataFrame({st: {s: band_db(rest[s, st, w]) for s in A.REST} for st in ("off", "on")}) for w in ("methods", "code")}
''')
code('''
# Length of the eyes-open recordings (s). The paper says that five subjects had at least 2 min with DBS ON and OFF.
print({(s, st): round(rest[s, st, "methods"]["duration"], 1) for s in A.REST for st in ("off", "on")}); print("epochs without artifact, first 60 at most:", {(s, st): rest[s, st, "methods"]["n"] for s in A.REST for st in ("off", "on")})
''', "finding-rest-duration")
claim("figs4b-resting-theta-unchanged", '''
for w, v in theta_rest.items():
    U = stats.mannwhitneyu(v.off, v.on, alternative="greater" if v.off.median() >= v.on.median() else "less", method="asymptotic"); U2 = stats.mannwhitneyu(v.off, v.on, alternative="two-sided", method="exact"); mean_ep = lambda st: np.concatenate([rest[s, st, w]["psd"][:, (rest[s, st, w]["freqs"] >= 4) & (rest[s, st, w]["freqs"] <= 8)].mean(1) for s in A.REST]); a, b = mean_ep("off"), mean_ep("on")
    print(f"{w}: median dB OFF {v.off.median():.2f}, ON {v.on.median():.2f} | U {min(U.statistic, 25-U.statistic):.0f}, one-sided p {U.pvalue:.3f}, two-sided exact p {U2.pvalue:.3f} | pooled epochs ({len(a)}, {len(b)}) two-sided p {stats.mannwhitneyu(a, b).pvalue:.3g}")
''')
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat cells.py | tail -c +60001
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cp afmsit.py afmsit_old.py; cat > ed.py <<'E'
s=open("afmsit.py").read()
a='''    def tval(Xp):
        XY=(Xp.astype(np.float32).T@Y).astype(np.float64); b=G@XY;'''
b='''    def tval(XY):
        XY=XY.astype(np.float64); b=G@XY;'''
assert a in s; s=s.replace(a,b)
a="    T=tval(X); r,s"; assert a in s; s=s.replace(a,"    cross=lambda Xs: (np.concatenate([x.T for x in Xs]).astype(np.float32)@Y).reshape(len(Xs),X.shape[1],-1)\n    T=tval(cross([X])[0]); r,s")
i=s.index("    for p in range(n_perm):\n        ix=np.arange(len(X))"); j=s.index("    rows=[]",i)
s=s[:i]+'''    def draw():
        ix=np.arange(len(X))
        for g in groups: ix[g]=rng.permutation(g)
        return X[ix]
    for p0 in range(0,n_perm,25):   # 25 permutations per matrix product
        for p,XY in enumerate(cross([draw() for _ in range(min(25,n_perm-p0))]),p0):
            a,_,_,m,h=_runs(tval(XY),seg,thr); np.maximum.at(null[p],(a,h),np.abs(m))
'''+s[j:]
open("afmsit.py","w").write(s)
E
v/bin/python ed.py
cat > bench.py <<'E'
import re,sys,time,types,pickle,numpy as np
src=open("dev.py").read().split("for c in nb.cells")[0]
exec(src)
class Stop(Exception):pass
cap={}
def rt(d,j):cap.update(d=d,j=j);raise Stop
A.run_tests=rt
import io,contextlib
for c in nb.cells:
    if c.cell_type!="code":continue
    try:
        with contextlib.redirect_stdout(io.StringIO()):exec(c.source,G)
    except Stop:break
    except Exception:pass
import afmsit_old as O
d=cap["d"];print({k:len(v[0]) for k,v in d.items()},len(cap["j"]))
for k in ("power","fz"):
    b,t=d[k]
    s=time.time();r0,_=O.cluster_test(b,t,5,50);t0=time.time()-s
    s=time.time();r1,_=A.cluster_test(b,t,5,50);t1=time.time()-s
    print(k,t0,t1,abs(r0.p-r1.p).max(),abs(r0.mass-r1.mass).max())
E
date; v/bin/python bench.py; date; sed -n '30,200p' /home/runner/.claude/projects/*/7c5b36dd*/tool-results/toolu_01UwU5m6XxvvMa3KX8itfHAj.txt | cut -c1-3000 | head -c 22000
```

**Agent calls Bash**

```bash
cd  wc docs/protocol.md claims/widge-2019.yaml; sed -n '/^## Author/,$p' docs/protocol.md | head -c 29000
```

**Agent calls Bash**

```bash
cd  head -c 29500 claims/widge-2019.yaml
```

**Agent calls Bash**

```bash
cd  tail -c +29501 claims/widge-2019.yaml | head -c 29500
```

**Agent calls Bash**

```bash
cd  tail -c +59001 claims/widge-2019.yaml | head -c 29500; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 7000 attempts/fouke-2025-01.yaml
```

```
Sat Dec 26 15:01:33 UTC 2026
{'power': 120, 'power code': 120, 'power coarse': 120, 'power unmapped': 120, 'erp': 40, 'erp coarse': 40, 'erp unmapped': 40, 'fz': 6, 'fz code': 6, 'fcz': 2} 26
power 1.7067630290985107 0.8817949295043945 0.0 0.0
fz 0.10153603553771973 0.13717055320739746 0.0 0.0
Sat Dec 26 15:02:49 UTC 2026
''')
code('''
g = beh.groupby(["subject", "dbs"])
tab = g.agg(trials=("trial", "size"), interference=("interference", "sum"), images=("iaps", "nunique"), missed=("missing", "sum"), wrong=("error", "sum"), kept=("keep", "sum"), mean_rt=("rt", "mean"), max_rt=("rt", "max"))
tab["picture_to_MSIT_s"] = (beh.MSITOnset - beh.IAPSOnset).groupby([beh.subject, beh.dbs]).median(); print(tab.round(3).to_string())
print("\\ntrials", len(beh), "| subjects", beh.subject.nunique(), "| response time", beh.rt.min().round(3), "to", beh.rt.max().round(3), "s | valence", beh.valence.min(), "to", beh.valence.max(), "| arousal", beh.arousal.min(), "to", beh.arousal.max())
print("left out:", {k: int(beh[k].sum()) for k in ("missing", "error", "post_error", "outlier")}, "| any:", int((~beh.keep).sum()), "kept:", int(beh.keep.sum()), "(paper: 247 and 3785)")
print("\\nparticipants:", part.gender.value_counts().to_dict(), part.dx.value_counts().to_dict(), "| hypomania recorded for", part.hypomania.notna().sum(), "| at most half the baseline MADRS among the EEG subjects:", int((part.madrs_fu <= part.madrs_bl/2)[A.EEG].sum()))
ids = pd.Series({n: f["id"] for n, f in F.items() if n.endswith((".fif", "_beh.tsv", "T1w.nii.gz"))}); print("recordings, tables and images deposited twice (equal checksums):", int(ids.duplicated().sum()))
rows = []
for s in A.EEG:
    o = subj[s]; b = beh[beh.subject == s]; r = dict(subject=s, events=len(o["onsets"]), soa_ms=np.median(o["soa"])*1e3)
    for d, k in ((0, slice(0, 144)), (1, slice(144, 288))):
        x = o["onsets"][k]; own, other = (b[b.dbs == q].IAPSOnset.to_numpy() for q in (d, 1-d))
        r[f"clock_{'on' if d else 'off'}_ms"] = np
[... 157 more lines not kept]
```

```
819   8295  50016 docs/protocol.md
   958   9699  62416 claims/widge-2019.yaml
  1777  17994 112432 total
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested
[... 449 more lines not kept]
```

```
ingulate labels
    and SFG together or (b) SFG alone, as Results, paragraph 2 of the theta section names cingulate
    beside medial PFC. The paper's own figures show no DBS cluster in SFG and show them in left mCC
    and right rACC, so (a) is the reading used and (b) is reported. Reproduced when at least one
    medial, one dorsolateral and one ventrolateral label have such a cluster; partially reproduced
    when only one or two of the three groups do. The band is 4 to 8 Hz (Methods); the Abstract prints
    5 to 8 Hz.
  depends_on:
  - fig3ef-dbs-specific-to-theta
- id: results-aifg-largest-theta-effects
  statement: Anterior inferior frontal gyrus was the area with the largest theta effects of the task
    and of DBS.
  source: Results, Augmented conflict-evoked PFC theta is a biomarker of response to DBS, paragraph 1;
    Supplementary Figure 3
  quote: theta change in anterior inferior frontal gyrus (IFG), the area with the largest task and DBS
    theta effects, did correlate
  criterion: >-
    The paper does not say how the effects were ranked. The DBS effect is taken as the ON minus OFF
    theta power of Supplementary Figure 3, 0 to 400 ms after the MSIT onset, and the task effect as
    the theta power over the pre-picture baseline, all trials, in the same window (the window of
[... 461 more lines not kept]
```

```
# Claims for Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019),
# Nature Communications (doi:10.1038/s41467-019-09557-4), "Deep brain stimulation of the
# internal capsule enhances human cognitive control and prefrontal cortex function", on OpenNeuro
# dataset ds001784.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC6449385, open access JATS, flattened
# to text): main text, Methods, figure legends and Table 1, with the text of the one Supplementary
# Information PDF (Supplementary Figures 1 to 7, Supplementary Table 1). The supplement's pages were
# opened to read its figures. No PDF of the main text was under paper/, so the main figures were
# read from the figure files of the same Europe PMC record; the numbers of Figure 5a, 5b and 5e to
# 5h are printed only there. The quote checker therefore reports 0.86, 0.51 and 0.88 of
# fig5ab-rt-change-not-clinical as not found; they were confirmed in the figure.
# The peer review file was not read. The dataset was not looked at.
#
# Code read: https://github.com/mghneurotherapeutics/EMOTE-afMSIT at commit
# 16347125634f584175dcb16427db6a99740319fd. It holds notebooks for preprocessing
# (afMSIT_Preprocessing.ipynb), the EEG analyses (afMSIT_Primary.ipynb) and the figures
# (figures_01 original submission, figures_02 revision, figures_03 accepted version), and command
[... 433 more lines not kept]
```

```
when both have p at or above 0.05, not reproduced when either is below. The r values
    and areas under the curve are given either way. One subject without hypomania data is left out
    (Methods); the printed r and p agree with 13 subjects for response time and 7 for theta. Table 1
    does not list hypomania; the paper takes it from its reference 28.
  depends_on:
  - fig5c-theta-madrs-correlation
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, data. The picture was described as shown for 400 ms and then replaced by the numbers; the Methods say it stayed on-screen behind the MSIT stimulus for the trial. Corrected.
  - fig3ab-task-theta-peak-fz. The criterion averaged the three frequencies before the baseline; the code (figures_01, cell 15) averages over trials, normalizes each frequency, converts to dB and takes the median over frequencies. Corrected.
  - fig4c-dacc-erp-interference. The baseline step did not say that the Methods leave open whether the mean is per trial; the passage is now quoted, and the code (Preprocessing, cell 15), which subtracts it per trial and channel before source localization, settles it.
  - figs1a-valence-effect. Added what the figure's fitted line shows (a fall of about 0.08 s over the whole scale), as the arousal claim already does. The readings and the judgement are unchanged.
  - fig3d-dbs-theta-aifg-resp. The reason for the tolerance said 10% of the times is about one sample; for -199 ms it is two. Reworded, tolerance unchanged.
  - discussion-dbs-theta-medial-lateral. Added. The finding of the Abstract and the Discussion that DBS raised theta in both medial and lateral PFC had no claim.
  - results-aifg-largest-theta-effects. Added. The Results state that anterior IFG had the largest task and DBS theta effects, the ground for using it as the predictor, and no claim covered it.
  - No change. The values printed only in Figure 5a, 5b and 5e to 5h, and the clusters read from Fi
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "SEEDS\|seed" cells.py | cut -c1-260; grep -n "TERMS\b.*=\|^_SHARED\|^def _job" -A1 afmsit.py | cut -c1-300; sed -n 1,29p afmsit.py; ls executed 2>/dev/null; cat dev.txt | sed -n '296,369p' | cut -c1-110
```

```
164:All claims on clusters use the four families of tests run here: band power in the 20 labels, evoked potentials in the 20 labels, band power at Fz and the evoked potential at FCz. Each family is run with the seed of the claim whose criterion defines it (`fi
180:SEEDS = {"power": A.seeds("fig3c-dbs-theta-aifg-stim"), "erp": A.seeds("fig4c-dacc-erp-interference"), "fz": A.seeds("figs4a-dbs-theta-fz"), "fcz": A.seeds("figs5ab-interference-erp-fcz")}
181:jobs = [(k, s, k in ("power", "erp")) for k in ("power", "erp", "fz", "fcz") for s in SEEDS[k]] + [(k, SEEDS[k.split()[0]][0], not k.startswith("fz")) for k in data if " " in k]
184:    """Clusters of family k under seed i, times from the MSIT onset or the response."""
185:    c = res[k, SEEDS[k.split()[0]][i]][0].copy(); o = np.where(c.lock == "stim", .4, 0); c["start"] -= o; c["end"] -= o; return c
223:print("main"); show(sig("power", "dbs", "theta", "stim", AI)); print("   share of 0 to 0.727 s, share to the attempt's own mean response, outcome:", judge("power")); print("five seeds:", [(round(judge("power", i)[0], 3), judge("power", i)[2]) for i in rang
240:print("main"); show(sig("power", "dbs", "theta", "resp", AI)); print("five seeds:", [judge("power", i) for i in range(5)])
247:print("labels with a DBS cluster, over the two time-locks (paper: theta 13, alpha 1, beta 2)"); print("main, five seeds:"); [print("  ", *counts("power", i)) for i in range(5)]
259:print("left share of the cluster duration, labels with a cluster, right labels among them, outcome"); print("main, five seeds:", [left("power", i) for i in range(5)])
269:print("main:", *groups("power")); print("five seeds:", [groups("power", i)[1:] for i in range(5)])
287:    T = res[k, SEEDS["power"][i]][1]; c = sig(k, "dbs", "theta", i=i); out = {}
296:print("percent (stimulus-locked, response-locked); paper 79.93 and 87.73"); print("main, five seeds:"); [print("  ", *timing("power", i)) for i in range(5)]
317:print("theta clusters (ms, corrected p), clust
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/README.md; python3 --version; python3 -c "import nbformat,yaml,jsonschema" ; sed -n 1,60p schemas/attempt.schema.json; grep -n '"kind"' -A25 schemas/attempt.schema.json | tail -60; grep -n "add_argument\|def " tools/entry.py | head -60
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
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ed2.py <<'E'
import re
s=open("cells.py").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
i=s.index("Each family is run with the seed of the claim"); j=s.index("- `code`:",i)
s=s[:i]+'''Each claim whose criterion runs such a test has its own five seeds: that of the claim and the same plus 1000, 2000, 3000 and 4000. A claim whose criterion takes the clusters of another claim uses that claim's results. The variants use the first seed of one claim per family (`fig3c-dbs-theta-aifg-stim`, `fig4c-dacc-erp-interference`, `figs4a-dbs-theta-fz`):

'''+s[j:]
i=s.index("SEEDS = {"); j=s.index("res = A.run_tests",i)
s=s[:i]+'''OWN = {"power": "fig3c-dbs-theta-aifg-stim", "erp": "fig4c-dacc-erp-interference", "fz": "figs4a-dbs-theta-fz", "fcz": "figs5ab-interference-erp-fcz"}   # the claim whose seeds a cell uses
TESTS = {"power": [OWN["power"], "fig3d-dbs-theta-aifg-resp", "fig3ef-dbs-specific-to-theta", "figs1-no-eeg-dbs-interference-interaction", "figs7-interference-alpha-beta-timing"], "erp": [OWN["erp"], "fig4ef-no-dbs-effect-on-erp", "fig4g-interference-arousal-only", "figs1-no-eeg-dbs-interference-interaction"], "fz": [OWN["fz"], "figs4a-no-interference-theta-fz"], "fcz": [OWN["fcz"], "figs5cd-dbs-erp-fcz"]}
VARSEED = {k: A.seeds(c)[0] for k, c in OWN.items()}
def seed(k, i=0): return VARSEED[k.split()[0]] if " " in k else A.seeds(OWN[k])[i]
jobs = [(k, s, k in ("power", "erp")) for k in TESTS for c in TESTS[k] for s in A.seeds(c)] + [(k, seed(k), not k.startswith("fz")) for k in data if " " in k]
'''+s[j:]
rep("res[k, SEEDS[k.split()[0]][i]][0].copy()","res[k, seed(k, i)][0].copy()")
rep('res[k, SEEDS["power"][i]][1]','res[k, seed(k, i)][1]')
rep('res["fcz", SEEDS["fcz"][0]][1]','res["fcz", seed("fcz")][1]')
use={"fig3c-dbs-theta-aifg-stim":dict(power="fig3c-dbs-theta-aifg-stim"),
"fig3d-dbs-theta-aifg-resp":dict(power="fig3d-dbs-theta-aifg-resp"),
**{c:dict(power="fig3ef-dbs-specific-to-theta") for c in ("fig3ef-dbs-specific-to-theta","figs3-dbs-theta-left-favored","discussion-dbs-theta-medial-lateral","fig3g-theta-cluster-timing")},
"figs4a-dbs-theta-fz":dict(fz="figs4a-dbs-theta-fz"),"figs4a-no-interference-theta-fz":dict(fz="figs4a-no-interference-theta-fz"),
"fig4c-dacc-erp-interference":dict(erp="fig4c-dacc-erp-interference"),"fig4ef-no-dbs-effect-on-erp":dict(erp="fig4ef-no-dbs-effect-on-erp"),"fig4g-interference-arousal-only":dict(erp="fig4g-interference-arousal-only"),
"figs5ab-interference-erp-fcz":dict(fcz="figs5ab-interference-erp-fcz"),"figs5cd-dbs-erp-fcz":dict(fcz="figs5cd-dbs-erp-fcz"),
"fig3g-dbs-separate-from-interference":dict(power="fig3ef-dbs-specific-to-theta",erp="fig4g-interference-arousal-only"),
"figs1-no-eeg-dbs-interference-interaction":dict(power="figs1-no-eeg-dbs-interference-interaction",erp="figs1-no-eeg-dbs-interference-interaction",fz="figs4a-dbs-theta-fz",fcz="figs5ab-interference-erp-fcz"),
"figs7-interference-alpha-beta-timing":dict(power="figs7-interference-alpha-beta-timing"),
"fig5c-theta-madrs-correlation":dict(power="fig3c-dbs-theta-aifg-stim")}
for c,u in use.items():
    a=f"claim(\"{c}\", '''\n"; assert s.count(a)==1,c
    s=s.replace(a,a+"OWN.update("+", ".join(f'{k}="{v}"' for k,v in u.items())+")\n")
rep('''c = sig(k, "dbs", "theta", "stim", AI, i); a, b = window or (c.start.min(), c.end.max());''','''c = sig(k, "dbs", "theta", "stim", AI, i); c = c[c.mass > 0]; a, b = window or ((c.start.min(), c.end.max()) if len(c) else (-.02, .77));   # no cluster: the period of Figure 3c, as the criterion says
   ''')
open("cells.py","w").write(s)
d=open("dev.py").read()
i=d.index("def cached"); j=d.index("A.run_tests=cached")
d=d[:i]+'''def cached(d,j):
    r=pickle.load(open("cache/res.pkl","rb")) if os.path.exists("cache/res.pkl") else {}
    miss=[x for x in j if (x[0],x[1]) not in r]; print("missing",len(miss))
    if miss:r.update(rt(d,miss));pickle.dump(r,open("cache/res.pkl","wb"))
    return r
'''+d[j:]
open("dev.py","w").write(d)
E
v/bin/python ed2.py && v/bin/python build.py && (time v/bin/python dev.py > dev2.txt) 2>&1 | tail -4; grep -n "Error" dev2.txt; date -u
```

**Agent calls Bash**

```bash
cd  E=entries/widge-2019; cp $TMPDIR/afmsit.py $E/; printf 'matplotlib\nmne\nnibabel\nnumpy\npandas\nrequests\nscikit-learn\nscipy\nstatsmodels\n' > $E/requirements.in
grep -n "^import\|^from\|  *import \|  *from .* import" $E/afmsit.py | cut -c1-160
cat > $E/entry.yaml <<'Y'
schema_version: 1
name: widge-2019
type: reproduction
title: Deep brain stimulation, cognitive control and frontal theta (Widge et al. 2019)
description: Tests the findings of Widge et al. (2019) on OpenNeuro ds001784, which holds the
  Multi-Source Interference Task of 14 people with deep brain stimulation of the internal capsule
  (ON and OFF), the task EEG and MRI of eight of them and resting EEG of five. It covers response
  times and errors, theta power and evoked potentials at the scalp and in 20 cortical labels, and
  their relation to response time and depression scores. The head models of the paper are not
  deposited, so the source analysis uses substitutes made from the deposited MRI. The subjects' own
  picture ratings, the effort task and the epilepsy control data are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_widge_2019.ipynb
  title: Reproducing Widge et al. (2019) from OpenNeuro ds001784
  runtime_minutes: 30
helpers:
- afmsit.py
related:
- id: openneuro:ds001784/1.1.2
  relation: uses_data
- id: doi:10.1038/s41467-019-09557-4
  relation: reproduces
Y
python tools/entry.py lock $E 2>&1 | tail -5; grep -n "^python" $E/entry.yaml; grep -E "^(mne|numpy|scipy|pandas|statsmodels|numba|scikit-learn)==" $E/requirements.lock.txt; $TMPDIR/v/bin/python -m pip list 2>/dev/null | grep -iE "^(mne|numpy|scipy|pandas|statsmodels) "; sed -n 182,475p tools/entry.py
```

```
97 cells

real	9m43.604s
user	32m21.605s
sys	0m20.090s
Sat Dec 26 15:13:21 UTC 2026
Shell cwd was reset to
```

```
21:import functools, io, os, tempfile
23:import numpy as np, pandas as pd, requests, mne
24:from scipy.stats import gamma
80:    from scipy.optimize import minimize
81:    from scipy.special import gammaln, logsumexp
82:    from scipy.stats import norm
83:    from statsmodels.tools.numdiff import approx_hess3
121:    import nibabel as nib, gzip
133:    from scipy.ndimage import map_coordinates, gaussian_filter, binary_opening
148:    from scipy.optimize import least_squares
149:    from scipy.spatial import cKDTree
150:    from scipy.spatial.transform import Rotation as R
176:    from mne.io.constants import FIFF
185:    from scipy.sparse import coo_matrix, eye
193:    from mne.surface import _tessellate_sphere_surf
194:    from scipy.spatial import cKDTree
195:    import nibabel as nib
270:    from mne.stats import fdr_correction
350:    import multiprocessing as mp
351:    from concurrent.futures import ProcessPoolExecutor
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; diff dev.txt dev2.txt | cut -c1-900 | head -c 28000
```

```
290a291
> missing 45
293c294
< minutes so far: 14.0
---
> minutes so far: 9.4
409,410c410,411
<    none
< five seeds: [(None, 'not reproduced'), ((-179, 91, np.float64(0.049)), 'reproduced'), ((-179, 91, np.float64(0.04)), 'reproduced'), (None, 'not reproduced'), ((-179, 91, np.float64(0.036)), 'reproduced')]
---
>    left aIFG     theta resp   -179 to    91 ms  mass    81.9  p 0.004  q 0.036
> five seeds: [((-179, 91, np.float64(0.036)), 'reproduced'), ((-179, 91, np.float64(0.042)), 'reproduced'), ((-179, 91, np.float64(0.032)), 'reproduced'), (None, 'not reproduced'), (None, 'not reproduced')]
415,417c416,418
<    left aIFG     theta resp   -739 to  -662 ms  mass    20.8  p 0.328  q 0.384
<    left aIFG     theta resp   -179 to    91 ms  mass    81.9  p 0.010  q 0.068
<    left aIFG     theta resp    863 to   999 ms  mass    37.7  p 0.109  q 0.215
---
>    left aIFG     theta resp   -739 to  -662 ms  mass    20.8  p 0.310  q 0.371
>    left aIFG     theta resp   -179 to    91 ms  mass    81.9  p 0.004  q 0.036
>    left aIFG     theta resp    863 to   999 ms  mass    37.7  p 0.087  q 0.197
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/claim:fig5c/,$p' dev2.txt | cut -c1-700; ls figs; python3 - <<'E'
import json;d=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(d["properties"]["outcomes"]["items"]["properties"],indent=0)[:3500])
print(d["properties"]["findings"]["items"]["properties"].keys(), d["properties"]["provenance"]["properties"].keys())
print(json.dumps(d["properties"]["provenance"]["properties"]["agent"])[:900])
E
```

```
##### ['claim:fig5c-theta-madrs-correlation']
main, window (365, 664) ms: r -0.24, p 0.583 (Fisher), 0.565 (t); not reproduced
five seeds: ['r -0.24, p 0.583 (Fisher), 0.565 (t); not reproduced', 'r -0.24, p 0.583 (Fisher), 0.565 (t); not reproduced', 'r -0.24, p 0.583 (Fisher), 0.565 (t); not reproduced', 'r -0.24, p 0.583 (Fisher), 0.565 (t); not reproduced', 'r -0.24, p 0.583 (Fisher), 0.565 (t); not reproduced']
        theta_change_dB  madrs_change  half_baseline
sub-01            2.717           -23           True
sub-02            0.063           -25           True
sub-03            0.687           -23           True
sub-04            0.552           -14          False
sub-05            0.537           -26           True
sub-11            1.532           -23           True
sub-13            1.209           -13          False
sub-14            0.317             1          False
power code (114, 712) r +0.58, p 0.139 (Fisher), 0.132 (t); not reproduced
power coarse (365, 674) r -0.19, p 0.664 (Fisher), 0.649 (t); not reproduced
power unmapped (-20, 770) r -0.10, p 0.817 (Fisher), 0.808 (t); not reproduced
window read from Figure 3c, -20 to 770 ms: {'power': 'r -0.15, p 0.740 (Fisher), 0.727 (t); not reproduced', 'power code': 'r +0.68, p 0.064 (Fisher), 0.064 (t); not reproduced'}
leaving out one subject, main: r {'sub-01': np.float64(-0.12), 'sub-02': np.float64(-0.42), 'sub-03': np.float64(-0.28), 'sub-04': np.float64(-0.21), 'sub-05': np.float64(-0.33), 'sub-11': np.float64(-0.2), 'sub-13': np.float64(-0.28), 'sub-14': np.float64(0.03)}

##### ['claim:fig5d-theta-response-auc']
power: area 0.600 (unflipped 0.600: P that a responder's theta change is the larger); not reproduced; interval flipped [0.5, 1.0], unflipped [0.17, 1.0]
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/claim:fig4ef/,/claim:figs5ab/p;/claim:fig3g-dbs-sep/,/claim:figs7/p' dev2.txt | cut -c1-420; v/bin/python - <<'E'
from PIL import Image
import glob
ims=[Image.open(f).convert("RGB") for f in sorted(glob.glob("figs/*.png"))]
W=max(i.width for i in ims);H=sum(i.height for i in ims);o=Image.new("RGB",(W,H),"white");y=0
for i in ims:o.paste(i,(0,y));y+=i.height
o.save("all.png");print(o.size)
E
```

```
##### ['claim:fig4ef-no-dbs-effect-on-erp']
DBS clusters with corrected p < 0.05, five seeds: [6, 11, 14, 12, 9] | labels: [4, 7, 7, 7, 6]
   left aIFG     erp   stim    -23 to   240 ms  mass   352.8  p 0.002  q 0.038
   left aIFG     erp   stim    370 to   668 ms  mass   423.6  p 0.001  q 0.038
   right rACC    erp   resp    500 to   999 ms  mass  -687.5  p 0.001  q 0.027
   right dACC    erp   resp   -133 to    86 ms  mass   293.3  p 0.005  q 0.034
   right aMFG 1  erp   resp   -177 to   138 ms  mass   465.4  p 0.004  q 0.034
   left aIFG     erp   resp   -133 to   101 ms  mass   360.5  p 0.003  q 0.034
erp coarse 7 ['left aIFG resp -129 to 103', 'left aIFG resp -642 to -450', 'right aMFG 1 resp -73 to 132', 'right dACC resp -133 to 86', 'right dACC resp 684 to 937', 'right dACC stim 362 to 660', 'right rACC resp 498 to 999']
erp unmapped 9 ['left SFG resp -133 to 74', 'left aIFG resp -119 to 53', 'left aIFG resp -638 to -458', 'right aMFG 1 resp -177 to 134', 'right aMFG 2 resp -311 to -94', 'right aMFG 2 resp -61 to 132', 'right dACC resp -139 to 90', 'right dACC stim 358 to 658', 'right rACC resp 492 to 999']
largest ON - OFF difference of the mean course, in single-trial SD: {'left rACC': 0.19, 'right rACC': 0.22, 'left dACC': 0.21, 'right dACC': 0.23, 'left mCC': 0.15, 'right mCC': 0.15, 'left SFG': 0.18, 'right SFG': 0.18, 'left pMFG 1': 0.15, 'right pMFG 1': 0.12, 'left pMFG 2': 0.15, 'right pMFG 2': 0.19, 'left aMFG 1': 0.11, 'right aMFG 1': 0.15, 'left aMFG 2': 0.15, 'right aMFG 2': 0.18, 'left aIFG': 0.22, 'right a

##### ['claim:fig4g-interference-arousal-only']
interference in the midline labels, number of labels with clusters of other terms, outcome
   {'dACC': [], 'mCC': [], 'SFG': []} {'dbs': 0, 'dbs_x_interference': 0, 'valence': 1, 'trial': 0} not reproduced
   {'dACC': [], 'mCC': [], 'SFG': []} {'dbs': 6, 'dbs_x_interference': 0, 'valence': 1, 'trial': 0} not reproduced
   {'dACC': [], 'mCC': [], 'SFG': []} {'dbs': 1, 'dbs_x_interference': 0, 'va
[... 48 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  cat papers/datasets/widge-2019.yaml; ls papers/author-notes questions 2>/dev/null | head; curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds001784\"){snapshots{tag created} latestSnapshot{tag description{DatasetDOI Name License}}}}"}'; echo; sed -n '/claim:fig3g-theta/,/claim:figs2b/p' $TMPDIR/dev2.txt; sed -n '/claim:figs2cd/,/per subj/p' $TMPDIR/dev2.txt | head -3; grep -n "2 min\|two minutes\|1,500\|1500 ms\|1.5 s\|400 ms" -r paper --include=*.txt --include=*.md --include=*.xml -oh -E ".{80}(2 min|1500 ms|400 ms).{80}" 2>/dev/null| head; ls paper; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/finding-label-coord/,/##### \[.claim:fig1c/p' dev2.txt | cut -c1-330; sed -n '/fig3ab/,/^OUT/p' cells.py | head -40 | cut -c1-700; sed -n '/fig3d-dbs-theta-aifg-resp", /,/^'"'''"'/p' cells.py | cut -c1-900
```

```
##### ['finding-label-coordinates']
{'sub-01': {'dacc-lh': 27.9, 'dlpfc_5-lh': 40.9, 'dmpfc-lh': 0.0}, 'sub-02': {'dacc-lh': 0.0, 'dlpfc_5-lh': 0.0, 'dmpfc-lh': 0.0}, 'sub-03': {'dacc-lh': 0.0, 'dlpfc_5-lh': 0.0, 'dmpfc-lh': 0.0}, 'sub-04': {'dacc-lh': 0.0, 'dlpfc_5-lh': 0.0, 'dmpfc-lh': 0.0}, 'sub-05': {'dacc-lh': 0.0, 'dlpfc_5-lh': 0.0, 'dmpfc-lh': 0.0}, 'sub-11

##### []
--- identity link, 3821 trials, 14 subjects; seconds for identity, 1/s for inverse
                  coef       se      t         p       lo       hi
Intercept       0.7055  0.03635  19.41 6.721e-84   0.6342   0.7767
interference    0.2239 0.004101  54.59         0   0.2158   0.2319
dbs           -0.03689 0.003892 -9.478 2.593e-21 -0.04452 -0.02926
valence      -0.009718  0.00616 -1.578    0.1146 -0.02179 0.002355
arousal        0.03141  0.00773  4.063 4.837e-05  0.01626  0.04656
trial         -0.04784 0.006698 -7.143 9.147e-13 -0.06097 -0.03472
--- inverse link, 3821 trials, 14 subjects; seconds for identity, 1/s for inverse
                 coef       se      t          p       lo       hi
Intercept       1.455  0.05332  27.29 5.726e-164    1.351     1.56
interference  -0.3727 0.006916  -53.9          0  -0.3863  -0.3592
dbs           0.06656 0.006652  10.01  1.425e-23  0.05352   0.0796
valence       0.02966  0.01042  2.847   0.004407 0.009245  0.05008
arousal      -0.05054  0.01328 -3.805  0.0001415 -0.07657 -0.02451
trial          0.0826  0.01147    7.2   6.01e-13  0.06012   0.1051
[... 70 more lines not kept]
```

**Agent**

Versions are settled: 1.1.2 is the newest snapshot. I'm now writing the results, attempt record and README from a single source, so they can't disagree with each other.

**Agent calls Bash**

```bash
cd  grep -n -i -A8 "data availability" paper/*.txt | cut -c1-900 | head -30; grep -n -i -E "at least 2|two min|2 min" paper/*.txt | cut -c1-300 | head; cd $TMPDIR; cat > ed3.py <<'E'
s=open("cells.py").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''for k in VAR["power"]: print(k, judge(k))
c = clusters("power"); print("all clusters of the DBS term here''','''OWN.update(power="fig3c-dbs-theta-aifg-stim"); print("the same test under the five seeds of fig3c-dbs-theta-aifg-stim:", [judge("power", i) for i in range(5)]); c = [clusters("power", i).query("term == 'dbs' and label == @AI and band == 'theta' and lock == 'resp' and start < -0.17 and end > 0") for i in range(5)]; print("   corrected p there:", [x.q.round(3).tolist() for x in c]); OWN.update(power="fig3d-dbs-theta-aifg-resp"); print("   corrected p under this claim's five seeds:", [clusters("power", i).query("term == 'dbs' and label == @AI and band == 'theta' and lock == 'resp' and start < -0.17 and end > 0").q.round(3).tolist() for i in range(5)])
for k in VAR["power"]: print(k, judge(k))
c = clusters("power"); print("all clusters of the DBS term here''')
rep('''for k in VAR["power"]+VAR["erp"]: print(k); show(sig(k, T))''','''print("under every seed that has one:"); [show(sig("erp", T, i=i)) for i in range(5) if len(sig("erp", T, i=i))]; print("corrected p of the smallest, evoked potentials, five seeds:", [clusters("erp", i).query("term == @T").q.min().round(3) for i in range(5)])
for k in VAR["power"]+VAR["erp"]: print(k); show(sig(k, T))''')
rep('''print("main, five seeds:", [left("power", i) for i in range(5)])''','''print("main, five seeds:", [left("power", i) for i in range(5)])''')
open("cells.py","w").write(s)
E
v/bin/python ed3.py && v/bin/python build.py && (time v/bin/python dev.py > dev3.txt) 2>&1 | grep real; grep -n Error dev3.txt; diff dev2.txt dev3.txt | cut -c1-700; sed -n '/claim:fig3ef/,/claim:discussion/p;/claim:figs7/,/show/p;/claim:figs4a-dbs/,/claim:figs4a-no/p' dev3.txt | cut -c1-330 | head -90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > rec.py <<'E'
import yaml, json
REPO="
NB="reproduce_widge_2019.ipynb"
ids=[c["id"] for c in yaml.safe_load(open(f"{REPO}/claims/widge-2019.yaml"))["claims"]]
O={}
LAB={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced"}
def add(cid,out,short,text,dev=(),measured=None,question=None,**kw): O[cid]=dict(out=out,short=short,text=" ".join(text.split()),dev=[" ".join(d.split()) for d in dev],measured=measured,q=" ".join(question.split()) if question else None,**kw)
R,P,N="reproduced","partially_reproduced","not_reproduced"
COV="Valence and arousal enter the model as the published norms of the pictures, the only ratings in the dataset, where the paper uses each subject's own ratings."
CNT="3821 trials are kept where the paper keeps 3785, with the outlier rule of the code (Preprocessing, cell 1)."
SRC="""The head models and electrode coregistration of the paper are not in the dataset (README of derivatives/freesurfer). They are
replaced by three-shell models made from the deposited brain.mgz and defaced T1w image, with an assumed skull 2 to 8 mm outside the brain mask, and by a
fit of the digitized points to the scalp. The template surface (fsaverage) is not in the dataset either and is built from the subjects' registration spheres and
mean normals. The software is MNE-Python 1.13 where the paper's code pins 0.12."""
DEV="""While the source analysis was being prepared, three steps were corrected after results of earlier versions had been seen (the mapping to the template,
the patch statistics, and one common sign flip per label). They follow the paper's code and its MNE version, and nothing was changed afterwards. Only the version without the mapping is
shown, as a variant."""
EEG="2148 trials of 8 subjects enter, after the behavioral exclusions and the 150 uV rejection. The paper does not give its number."
S=[SRC,DEV,COV,EEG]
FAM="""The clusters are those of the test run for fig3ef-dbs-specific-to-theta, under the seeds of that claim, as the criterion says."""

add("fig1c-interference-slows-rt",R,"interference slows responses by 224 ms",
"""The interference coefficient of the gamma GLM is 223.9 ms (95% interval 215.8 to 231.9, t = 54.6) and the difference of the means is 229.1 ms, both within
22.4 ms of 224. The slowing is present in all 14 subjects (127 to 329 ms). It is 210.3 ms in the 10 subjects whose picture preceded the task by 0.4 s, 232.7 ms when the
outlier rule is read as a density below 0.005 and 232.9 ms with no outlier rule. The inverse link gives t = -53.9.""",[COV,CNT],223.9)
add("fig1d-dbs-speeds-rt",R,"responses are 37 ms faster with DBS ON",
"""The DBS coefficient is -36.9 ms (95% interval -44.5 to -29.3, t = -9.48), within 3.4 ms of 34, so reading (a) meets the criterion. The difference of the means, reading (b), is -41.0 ms and is outside.
With the density reading of the outlier rule the coefficient is -38.9 ms and with no outlier rule -40.4 ms, both outside the tolerance, so the match in size depends on the outlier rule; the sign and the test do not (t from -9.19 to -9.82).
With ON, 10 of 14 subjects are faster, and two contribute the largest changes (sub-09 -233 ms, sub-10 -148 ms). The inverse link gives t = 10.0 for faster responses.""",[COV,CNT],36.9)
add("figs1d-no-dbs-interference-interaction",R,"no interaction of DBS and trial type",
"""The DBS x Interference coefficient is -0.0138 (95% interval -0.0298 to 0.0023, t = -1.68, p = 0.092), close to the printed t = -1.68, p = 0.093 and interval -0.031 to 0.002. The ON minus OFF difference of the means is -34.7 ms in control and -50.5 ms in interference trials.
With the inverse link t = -1.05, p = 0.29.""",[COV,CNT])
add("results-error-rate-unchanged",R,"error rates of 1.74% and 1.69%",
"""Wrong responses are 35 of 2016 with ON (1.74%) and 34 of 2016 with OFF (1.69%), and the one-sided binomial test gives p = 0.48 (two-sided p = 0.93), so reading (a) matches exactly. With missed responses counted as errors, reading (b), the rates are 1.98% and 3.08% and differ (one-sided p = 0.0007), since 28 of the 33 missed
responses were with OFF.""",[],[1.74,1.69])
B={}
rat="""The claim is about the pictures as each subject rated them (Supplementary Figure 1 legend). The snapshot holds only the published norms, one value per picture for all subjects, and the paper names no other deposit. """
B["figs1a-valence-effect"]=rat+"With the norms, shown for information, valence has a coefficient of -9.7 ms over the range of the norms (t = -1.58, p = 0.11)."
B["figs1b-arousal-effect"]=rat+"With the norms, shown for information, arousal slows responses by 31.4 ms over the range of the norms (t = 4.06), 5.9 ms per step."
B["figs1c-model-selection"]=rat+"With the norms and the identity link, shown for information, each main effect lowers the AIC. Arousal x valence (AIC -3.07) and arousal x interference (-2.03) lower it with 95% intervals that exclude zero, and DBS x interference (-0.83) with one that includes it."
ee="""The snapshot has the tasks afmsit and rest only, no file of the EEfRT effort task, and the Data availability statement names no other deposit."""
for c in ("fig2b-eefrt-press-rate-unchanged","fig2c-eefrt-choice-rt-slower","fig2d-eefrt-every-subject-slower"): B[c]=ee
B["figs2a-no-practice-effect"]="The recordings of the eight epilepsy patients are from another study. They are not in the snapshot, and the paper names no deposit of them."

add("fig3ab-task-theta-peak-fz",P,"theta rises at Fz, with the peak at its neighbours",
"""Theta at Fz is above baseline in both windows, 2.44 dB after the MSIT onset and 2.37 dB around the response, but Fz ranks third of the 46 channels that all subjects share. The maximum is at AF1 (3.12 dB) and AFz (2.94 dB) in the first window and at AFz (4.27 dB) and AF1 (3.29 dB) in the second. Both are next to Fz.""",[EEG,"The channels the map uses are the 46 left in all eight subjects. The paper does not list its own."])
add("fig3cd-task-theta-aifg",R,"theta in left aIFG stays above baseline, over all trials",
"""Over all trials left aIFG theta is above baseline at all 114 samples from the MSIT onset to 1.1 s (0.24 to 1.89 dB), reading (a). Per state, reading (b), it is above baseline throughout with ON, and with OFF it is below zero at three samples (8, 17 and 27 ms, lowest -0.06 dB). The coarser head models give the same picture.
Seven of the 8 subjects are above their own baseline on average (0.38 to 3.40 dB) and sub-02 is below (-0.51 dB).""",[*S,"Assumed that the sentence is about all trials together. The curve for OFF drawn in Figure 3c also dips below zero just after the onset, so the per-state reading would contradict the paper's own figure."],assumed=True,
question="Does the statement that theta was above baseline for the entire post-MSIT period (Results, Figure 3c) refer to all trials together or to each DBS state? The first holds here, and the second fails at three samples with DBS OFF. The first was assumed.")
add("fig3c-dbs-theta-aifg-stim",P,"DBS raises left aIFG theta over part of the decision period",
"""Left aIFG has one positive DBS theta cluster, from 365 to 664 ms after the MSIT onset (corrected p = 0.028), which covers 41.2% of the decision period against the 90% asked for. All five seeds give this cluster. With the power normalized as in the paper's code the cluster runs from 114 to 712 ms (82.3%), and with coarser head models from 365 to 674 ms. Without the mapping to the template no cluster is significant.
Mean theta over the period is higher with ON in all 8 subjects (0.06 to 2.12 dB).""",S)
add("fig3d-dbs-theta-aifg-resp",R,"DBS raises left aIFG theta from -179 to 91 ms around the response",
"""Left aIFG has a positive DBS theta cluster from -179 to 91 ms around the response, within 50 ms of the paper's limits, with corrected p = 0.036. The p-value is close to the threshold. The limits do not depend on the seed, but under the claim's five seeds the corrected p is 0.036, 0.042, 0.032, 0.053 and 0.053, so the last two give no significant cluster.
Under the five seeds of fig3c-dbs-theta-aifg-stim, which run the same test, it is 0.068, 0.049, 0.040, 0.053 and 0.036. The code's normalization (-189 to 101 ms, p = 0.042) and the coarser head models (-189 to 81 ms, p = 0.039) give the cluster, and the version without the mapping to the template does not.""",
[*S,"A first version of the notebook used the seed of fig3c-dbs-theta-aifg-stim for every claim on these tests, under which this claim is not reproduced (corrected p = 0.068). It was changed to the claim's own seed, as the protocol asks, before the result under that seed was known. Both are shown."],[-179,91],seed=True)
add("fig3ef-dbs-specific-to-theta",P,"DBS effects are mostly in theta, with more in alpha and beta than in the paper",
"""Labels with a DBS cluster, summed over the two time-locks, are 11 in theta, 4 in alpha and 4 in beta, so theta outnumbers the other bands together but these have 8 where the paper has 3. All five seeds give this outcome (theta 9 to 12, alpha 3 to 4, beta 2 to 5). All beta effects and those of alpha in right pMFG 1 are decreases with ON.
With the normalization of the paper's code there are 5 theta clusters and none in alpha or beta, which would meet the criterion. The coarser head models give 12, 4 and 5, and the version without the mapping to the template 3, 3 and 2. In left aIFG the ON minus OFF difference after the MSIT onset is 0.72 dB in theta, 0.20 in alpha and -0.20 in beta.""",S)
add("figs3-dbs-theta-left-favored",N,"DBS theta effects are spread evenly over the hemispheres",
"""Eight labels have a DBS theta cluster, five of them on the right, and the left labels hold 48.1% of the summed duration, just under the half the criterion asks for. The outcome depends on the seed. The other four seeds give 51.2, 54.2, 57.5 and 51.2%, above one half. Coarser head models give 48.1% and the version without the mapping 47.4%. With the normalization of the paper's code the left share is 86.0%, over three labels of which one is on the right.""",[*S,FAM],seed=True)
add("discussion-dbs-theta-medial-lateral",R,"theta rises in medial and lateral PFC",
"""Positive DBS theta clusters are found in the cingulate (left and right rACC, right dACC, right mCC), in dorsolateral PFC (left pMFG 1) and in ventrolateral PFC (left and right aIFG, right pIFG), so each of the three groups has one under all five seeds and all variants. SFG has none, as in the paper's figures, so with medial PFC read as SFG alone, reading (b), the claim would hold in part.""",[*S,FAM])
add("results-aifg-largest-theta-effects",P,"left aIFG has the largest DBS effect, not the largest task effect",
"""From 0 to 400 ms after the MSIT onset left aIFG has the largest ON minus OFF theta difference of the 20 labels (0.79 dB over trials, 0.72 dB over subjects), but ranks 12th for the rise over baseline (0.53 dB; left rACC, the largest, has 0.97 dB). The variants give the same first rank for DBS and ranks 10 to 17 for the task. Around the response it ranks second for DBS (0.74 dB, left pMFG 1 0.75 dB) and ninth for the task (1.49 dB).""",
[*S,"Assumed that the task effect is the theta power over baseline from 0 to 400 ms after the MSIT onset, the window of Figure 3a, as the criterion does. The paper does not say how the labels were ranked."],assumed=True,
question="How were the labels ranked to call anterior IFG the area with the largest task and DBS theta effects (Results, biomarker section, paragraph 1)? Here left aIFG is first for DBS and 12th of 20 for the task effect from 0 to 400 ms after the MSIT onset, the window assumed, and second and ninth around the response.")
add("fig3g-theta-cluster-timing",R,"most of the DBS theta effect falls in the decision period",
"""Of the significant DBS theta cluster mass, 82.3% of the stimulus-locked part lies between the MSIT onset and the mean response, and 89.6% of the response-locked part before the response, both within tolerance of 79.93 and 87.73%. Reading (b), the code's mean over clusters, gives 81.8 and 87.4%. Over the five seeds reading (a) gives 82.3 to 84.1% and 89.6 to 94.0%. The code's normalization gives 82.0 and 86.8%, the coarser head models 83.1 and 82.7%, and the version without the mapping 70.5 and 84.5%, where the first is out of tolerance.""",[*S,FAM],[82.3,89.6])
add("figs2b-source-oscillations",R,"the source time courses oscillate",
"""Between the picture onset and 1.4 s after the MSIT onset the mean time course of left aIFG changes direction 43 times with OFF and 41 times with ON, and crosses zero 13 times in each. It ranges from -0.137 to 0.061 dSPM with OFF and from -0.037 to 0.178 with ON, where it is positive at 90% of the samples.""",[SRC,DEV,EEG])
add("figs2cd-theta-non-phase-locked",R,"the theta increase is mostly not phase-locked",
"""From the MSIT onset to the mean response the non-phase-locked theta increase in left aIFG is 1.118 dB and the phase-locked change 0.102 dB. With the median evoked response, as in the code, they are 1.163 and 0.057 dB. The non-phase-locked part is the larger in 7 of the 8 subjects. In sub-05 it is about zero, and in sub-02 it is a decrease of 0.65 dB.""",[SRC,DEV,EEG])
add("figs4a-dbs-theta-fz",P,"DBS raises theta at Fz, with two of the three clusters",
"""Fz has a positive DBS theta cluster from -12 to 268 ms (corrected p = 0.024), whose end matches and whose start is 212 ms later than the paper's, and one from -720 to -286 ms before the response (corrected p below 0.001), whose start is 106 ms earlier. The second stimulus-locked cluster, 529 to 674 ms, has the paper's limits but does not survive the correction (p = 0.072, corrected 0.108). One alpha cluster is significant (-459 to -305 ms from the response), where the paper has none.
All five seeds agree. With the normalization of the paper's code there are three theta clusters, -186 to 268 ms, 529 to 722 ms and -701 to -295 ms, and none in alpha or beta. Five of the six limits are then within 50 ms.""",[COV,EEG,"The measured limits of the second stimulus-locked cluster are those of a cluster that is not significant after correction."],[-12,268,529,674,-720,-286])
add("figs4a-no-interference-theta-fz",N,"one interference theta cluster at Fz",
"""One theta cluster of the interference term is significant, from -1000 to -836 ms, at the start of the response-locked window (corrected p = 0.023, and 0.023 to 0.037 over the five seeds). No stimulus-locked theta cluster is. With the normalization of the paper's code the same cluster has a corrected p of 0.066, which would meet the criterion. In alpha there are response-locked clusters from 313 to 487 and 506 to 641 ms (corrected p = 0.010), and in beta stimulus-locked ones from 664 to 732 and 799 to 877 ms, close to those of the paper's figure, which do not survive the correction (corrected p = 0.091 and 0.066).""",[COV,EEG])
add("figs4b-resting-theta-unchanged",R,"no significant change of resting theta at Fz",
"""With one value per subject the test gives U = 7, one-sided p = 0.148 and two-sided exact p = 0.310. The paper has U = 5, p = 0.072. The median is -88.69 dB with OFF and -89.71 dB with ON. With the epochs of all subjects pooled, the other reading of the Methods, the difference is significant (294 and 283 epochs, p = 4e-05), so the absence of a change rests on five values per state.""",["The recordings last 61 to 106 s where the paper says at least 2 min, so 54 to 60 clean epochs are used per recording where the paper cut 60."])
add("figs4c-resting-theta-per-subject",N,"resting theta is higher with OFF in four subjects and lower in one",
"""By the Mann-Whitney test of the epochs of each subject, theta is higher with OFF in four subjects (sub-01 0.92 dB, sub-02 0.55, sub-04 1.76, sub-09 1.73) and lower in one (sub-14 -0.76 dB, p = 0.0005), against two and none in the paper. By size, reading (b), OFF is higher by more than 1 dB in two subjects and lower by that much in none, which are the paper's counts. With the epochs cut as in the paper's code the test gives three and none.""",
["Assumed that a change is one with p < 0.05 in a Mann-Whitney test of a subject's epochs, the only test the Methods give for these data. The paper does not say what counts as increased or unchanged.","54 to 60 epochs per recording where the paper cut 60."],[4,1],assumed=True,
question="What counted as increased or essentially unchanged resting theta in single subjects (Supplementary Figure 4C)? A test over epochs, assumed here, gives OFF higher in four and lower in one of five. A difference of more than 1 dB gives the printed counts of two and none.")
add("fig4c-dacc-erp-interference",N,"no significant interference effect in left dACC",
"""Left dACC has no interference cluster with corrected p < 0.05 under any of the five seeds or variants. The two stimulus-locked clusters there before correction, 300 to 352 ms (p = 0.200) and 501 to 554 ms (p = 0.139), lie in and just after the paper's 291 to 473 ms, where the mean curves differ in the paper's figure as well. Right dACC has one from 505 to 670 ms (p = 0.016, corrected 0.093). One of the five seeds gives a DBS cluster in left dACC, from 1237 to 1426 ms.""",S)
add("fig4ef-no-dbs-effect-on-erp",N,"DBS changes evoked potentials in four labels",
"""Six DBS clusters in four labels have a corrected p < 0.05, in left aIFG (-23 to 240 and 370 to 668 ms after the MSIT onset, -133 to 101 ms around the response), right rACC (500 to 999 ms), right dACC (-133 to 86 ms) and right aMFG 1 (-177 to 138 ms). The five seeds give 6 to 14 clusters in 4 to 7 labels, and the variants 7 and 9 clusters. The differences are small, at most 0.25 of the standard deviation of single trials in any label.""",S)
add("fig4g-interference-arousal-only",N,"no interference effect on evoked potentials survives correction",
"""No label has a stimulus-locked interference or arousal cluster with corrected p < 0.05, so none of dACC, mCC and SFG shows the effect. Valence has one, in left SFG (-27 to 211 ms, corrected p = 0.012). The five seeds agree. With the coarser head models interference has clusters in left and right mCC, which would meet the criterion in part.""",S)
add("figs5ab-interference-erp-fcz",R,"interference changes the potential at FCz before the response only",
"""At FCz interference has two response-locked clusters with p < 0.05, both before the response, from -708 to -572 ms (p = 0.011) and -462 to -226 ms (p below 0.001), close to the shading of the paper's figure. No stimulus-locked cluster reaches 50 ms (largest |t| 2.65). The five seeds agree.""",[COV,EEG])
add("figs5cd-dbs-erp-fcz",R,"DBS changes the potential at FCz in both analyses",
"""At FCz DBS has a cluster from 364 to 468 ms after the MSIT onset (p = 0.022) and one from 6 to 92 ms after the response (p = 0.022), both more positive with ON, at the times shaded in the paper's figure (p = 0.024 for both). Over the five seeds p is 0.022 to 0.025 and 0.019 to 0.029.""",[COV,EEG])
add("fig3g-dbs-separate-from-interference",N,"the evoked potential part of the separation is missing",
"""DBS has stimulus-locked theta clusters in five labels (left aIFG, left pMFG 1, left and right rACC, right dACC), interference has none in theta, so no label has both, and DBS has no stimulus-locked evoked potential cluster under the claim's seed. Interference has no evoked potential cluster either, which the criterion asks for, so the claim's second half is not found. The five seeds and the variants give the same outcome.""",
[*S,"The clusters are those of the tests run for fig3ef-dbs-specific-to-theta and fig4g-interference-arousal-only, under the seeds of those claims, as the criterion says."])
add("figs1-no-eeg-dbs-interference-interaction",R,"no significant interaction in the EEG",
"""No cluster of the DBS x Interference term has a corrected p < 0.05, among 54 clusters in band power (smallest corrected p 0.175) and 17 in evoked potentials (0.063). The variants have none, nor do Fz and FCz. The result for evoked potentials depends on the seed. Two of the five give one cluster, in right aMFG 1 from -189 to 94 ms around the response (corrected p = 0.018 and 0.027).""",S,seed=True)
add("figs7-interference-alpha-beta-timing",P,"most interference effects in alpha and beta fall around the mean response",
"""Of 14 stimulus-locked interference clusters in alpha and beta, 12 lie inside 0.5 to 1.1 s after the MSIT onset, reading (a), and 11 overlap 0.527 to 0.927 s, reading (b). The two outside (a) are in right dACC (alpha, 1128 to 1408 ms) and right SFG (beta, 1437 to 1523 ms), mostly beyond the end of the axis of the paper's figure. Both readings give the same outcome, as do the five seeds and the variants.""",S)
add("figs6-theta-rt-correlation",N,"theta and response time changes correlate the other way",
"""All ten left labels have a correlation above 0.25 in absolute size in one of the time-locks, where the paper has five, and all are positive, so subjects with more theta were less quickened. In left aIFG r is 0.53 and 0.46, and in left aMFG 2 0.66 and 0.63. With the normalization of the paper's code four labels exceed 0.25 and r is negative in left aMFG 2 (-0.47, -0.35) and aIFG (-0.06, -0.17), which would meet the criterion. With 8 subjects a correlation above 0.25 arises by chance in 55% of tests.""",S,10)
add("fig5c-theta-madrs-correlation",N,"no correlation of the theta change with the depression score",
"""Over the cluster of left aIFG (365 to 664 ms) r = -0.24 between the theta change and the MADRS change (p = 0.58 by Fisher's Z, 0.57 by the t distribution), where the paper has r = 0.76. Over the period of Figure 3c (-20 to 770 ms) r = -0.15. With the normalization of the paper's code r = 0.58 (p = 0.14) over its own cluster and 0.68 (p = 0.064) over the period of Figure 3c, positive as in the paper but not significant. Leaving out one subject at a time, r stays between -0.42 and 0.03.""",S,-0.24)
add("fig5d-theta-response-auc",N,"the theta change does not separate responders",
"""The area under the curve is 0.60 (interval 0.5 to 1.0 under all five seeds) for five responders and three others, where the paper has 0.87. With the normalization of the paper's code it is 0.867 (interval 0.57 to 1.0), the paper's values, with the larger theta change in non-responders. The coarser head models and the version without the mapping give 0.53.""",S,0.6)
add("fig5ab-rt-change-not-clinical",R,"the response time change is not related to the clinical response",
"""Over 14 subjects r = 0.10 between the response time change and the MADRS change (p = 0.74), and the area under the curve for response is 0.51 (interval 0.50 to 0.88). With all trials that have a response r = 0.07 (p = 0.81) and the area is 0.53 (0.51 to 0.88), the area and interval printed in the paper, so its means may include the excluded trials. Over the five seeds the interval runs from 0.50 or 0.51 to 0.85 or 0.88.""",["The Methods do not say which trials enter the means. Those kept for the GLM are used, and all trials with a response are shown."])
add("fig5eh-hypomania-weak-association",R,"no significant association with hypomania",
"""For the response time change r = -0.52 (p = 0.070, 13 subjects, area 0.86), close to the threshold and to the paper's r = -0.49, p = 0.09. For the theta change r = -0.07 (p = 0.89, 7 subjects, area 0.58), where the paper has r = 0.14 and the same area. With the normalization of the paper's code the theta change gives r = -0.09, and with coarser head models -0.16.""",[SRC,DEV,COV])
assert set(O)|set(B)==set(ids),set(ids)^(set(O)|set(B))

F=[
dict(kind="data_missing",severity="major",output="finding-ratings",statement="The subjects' own valence and arousal ratings of the pictures, which the paper uses in its behavioral model and as covariates of every EEG regression, are not in the dataset. The columns valence and arousal of the behavior tables hold the published norms, the same value for all 14 subjects, as the sidecar says."),
dict(kind="data_missing",severity="major",output="finding-missing-parts",statement="The source time courses that the paper's Data availability statement says are deposited are not in the snapshot, nor are the head models and the electrode coregistration needed to compute them. The README says that the head models can be shared on request. The source analysis can only be repeated with substitutes. The data of the EEfRT effort task (Figure 2) are not in the snapshot either."),
dict(kind="metadata_error",severity="major",output="finding-fiducials",statement="The digitized fiducials of sub-01 in the concatenated task recording are wrong. The nasion is 25 mm in front of the line between the ears, against 95 to 117 mm in the other seven recordings, and after a fit of the remaining points to the scalp all three points lie on the forehead. A coregistration that starts from the fiducials fails for this subject."),
dict(kind="metadata_error",severity="major",output="finding-picture-duration",statement="In four subjects (sub-06, sub-07, sub-08 and sub-10, all without task EEG) the MSIT stimulus follows the picture by 0.716 s, against 0.416 s in the other ten and the 0.4 s given in the paper and the README. Three of the four have response times above the 1.5 s that a trial is said to allow (53 trials, up to 2.7 s). The two versions of the task are not described."),
dict(kind="metadata_error",severity="minor",output="finding-dig-kind",statement="In seven of the eight concatenated task recordings the extra head points are marked as EEG electrodes, 168 to 229 points for 60 electrodes. Only sub-13 has them marked as extra points."),
dict(kind="metadata_error",severity="minor",output="finding-missing-codes",statement="Missed trials are coded -1 in responseCorrect and responseTime, and x or -3 in responseKey, where the sidecar says NaN. A mean response time that takes the column as it is comes out too low."),
dict(kind="metadata_insufficient",severity="minor",output="finding-blanked",statement="The concatenated recording of sub-13 has 16 s set to exactly zero, which the README of the derivatives does not mention. The paper's preprocessing code masks two stretches of about this length in total."),
dict(kind="metadata_error",severity="minor",output="finding-label-coordinates",statement="Most FreeSurfer label files have zero in place of the vertex coordinates. The vertex numbers are valid, so tools that read coordinates fail and tools that read vertices work."),
dict(kind="data_missing",severity="minor",output="finding-rest-duration",statement="The resting recordings last 61 to 106 s, where the paper says that each of the five subjects had at least 2 min with DBS ON and OFF. In several of them fewer than 60 epochs of 1 s are free of artifacts."),
dict(kind="code_mismatch",statement="The published code normalizes power in a way the Methods do not describe. It divides each trial by its own median over time before the baseline and takes the baseline as a median. The choice changes outcomes here. With the code's version, shown as a variant, the DBS theta cluster in left aIFG covers 82% of the decision period in place of 41%, alpha and beta have no DBS clusters, the area under the curve for clinical response is 0.867 (0.87 in the paper) in place of 0.60, and the correlations with response time have the paper's sign. Question for the authors. Was the version of the code used for the published figures?"),
dict(kind="methods_unavailable",statement="The rule for outlying response times (Methods, RT likelihood below 0.005) does not lead to the paper's number of trials. Read as in the code, it keeps 3821 trials, and read as a density 3857, where the paper keeps 3785. Question for the authors. Which rule and which order of exclusions give 3785? The size of the DBS effect on response time (37 to 40 ms here, 34 ms in the paper) depends on it."),
dict(kind="paper_inconsistency",statement="The Methods say that resting data were collected in four subjects (Experimental protocol) and analysed in five (resting-state data). Table 1, Supplementary Figure 4 and the dataset have five."),
dict(kind="paper_inconsistency",statement="The sizes printed in Supplementary Figure 1A and 1B (72 ms for the most positive or negative pictures against neutral, 59 ms per step of arousal) do not fit the lines drawn there, which change by about 0.08 s and 0.2 s over the whole scale. Question for the authors. On what scale are the two values?"),
]
for c in ids:
    if c in O and O[c]["q"]: F.append(dict(kind="methods_unavailable",statement="Question for the authors on "+c+". "+O[c]["q"]))

# attempt
outs=[]
for c in ids:
    if c in B: outs.append(dict(claim=c,outcome="blocked",blocked_by="data_missing",notes=B[c]));continue
    o=O[c]; d=dict(claim=c,outcome=o["out"],notebook=NB,output=f"claim:{c}")
    if o["measured"] is not None: d["measured"]=o["measured"]
    d["notes"]=o["text"]+(" Open question. "+o["q"] if o["q"] else "")
    if o["dev"]: d["deviations"]=o["dev"]
    if o.get("assumed"): d["assumed"]=True
    if o.get("seed"): d["seed_sensitive"]=True
    outs.append(d)
A=dict(schema_version=3,id="widge-2019-01",datasets=[dict(archive="openneuro",id="ds001784",version="1.1.2",doi="10.18112/openneuro.ds001784.v1.1.2",relation="primary")],
paper="doi:10.1038/s41467-019-09557-4",date="2026-12-26",entry="widge-2019",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/51954232940")),
inputs=[dict(what="The paper's analysis code, read for parameters the Methods leave open (epochs, rejection, source estimate, power, cluster test). No data and no results were taken from it.",source="https://github.com/mghneurotherapeutics/EMOTE-afMSIT at commit 16347125634f584175dcb16427db6a99740319fd"),
 dict(what="The source of MNE-Python 0.12.0, the version the paper's code pins, read to see how label signs are aligned. It was not run.",source="https://pypi.org/project/mne/0.12.0/")],
outcomes=outs,findings=[{**{k:f[k] for k in ("kind","statement","severity") if k in f},**(dict(notebook=NB,output=f["output"]) if "output" in f else {})} for f in F])
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
open("attempt.yaml","w").write(yaml.dump(A,Dumper=yaml.SafeDumper,sort_keys=False,width=100,allow_unicode=True))

# notebook text
CAU="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
from collections import Counter
cnt=Counter(o["out"] for o in O.values())
res={c:dict(head=LAB[o["out"]]+(" under an assumption" if o.get("assumed") else "")+(", and sensitive to the seed" if o.get("seed") else "")+".",text=o["text"]) for c,o in O.items()}
flag=lambda c: LAB[O[c]["out"]]+(" (assumption)" if O[c].get("assumed") else "")+(" (seed sensitive)" if O[c].get("seed") else "")
BL={"figs1a-valence-effect":"valence and response time","figs1b-arousal-effect":"arousal and response time","figs1c-model-selection":"model selection","fig2b-eefrt-press-rate-unchanged":"EEfRT press rate","fig2c-eefrt-choice-rt-slower":"EEfRT choice times","fig2d-eefrt-every-subject-slower":"EEfRT choice times per subject","figs2a-no-practice-effect":"no practice effect in controls"}
res["_header"]=f"""# Reproducing Widge et al. (2019) from OpenNeuro ds001784

Paper: Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019), *Deep brain stimulation of the internal capsule enhances human cognitive control and prefrontal cortex function*, Nature Communications ([doi:10.1038/s41467-019-09557-4](https://doi.org/10.1038/s41467-019-09557-4)).

Dataset: [OpenNeuro ds001784](https://openneuro.org/datasets/ds001784/versions/1.1.2), snapshot 1.1.2 ([doi:10.18112/openneuro.ds001784.v1.1.2](https://doi.org/10.18112/openneuro.ds001784.v1.1.2)). The paper cites the dataset without a version. 1.1.2 is the most recent published snapshot, so it is pinned. The files are read from their versioned addresses into memory.

The claims are those of `claims/widge-2019.yaml`, written from the version of record as served by Europe PMC (PMC6449385), its supplement, and the paper's code at [github.com/mghneurotherapeutics/EMOTE-afMSIT](https://github.com/mghneurotherapeutics/EMOTE-afMSIT), commit 1634712.

Fourteen people with deep brain stimulation (DBS) of the ventral internal capsule did the Multi-Source Interference Task (MSIT) with DBS ON and OFF. The dataset holds the behavior of all 14, the task EEG and MRI of eight and resting EEG of five. The head models of the paper are not deposited, so every claim on the cortical labels rests on substitutes made here from the deposited MRI.

| Claim | Status |
|---|---|
"""+"\n".join(f"| `{c}` | {'blocked, data missing' if c in B else 'tested'} |" for c in ids)
res["_sanity"]="""What the checks show:

- There are 14 subjects with 144 trials per state, half of them interference trials and 72 different pictures in each state. 211 trials are left out (33 missed, 69 wrong, 69 after an error, 50 outliers; a trial can count only once), and 3821 are kept, where the paper keeps 3785.
- Sex, diagnosis and the number of responders agree with Table 1 (8 women, 6 men, 12 MDD, 2 OCD, five responders among the EEG subjects). Hypomania is recorded for 13.
- Each EEG recording has 288 picture triggers. After a linear fit they follow the picture onsets of the behavior file with a spread of 0.5 to 3.0 ms, and of 0.9 to 1.8 s when the files of the two states are swapped, so the recordings hold OFF and then ON, on the clock of the behavior tables. The response triggers match the response times within 1 ms (median).
- The MSIT trigger follows the picture by 0.416 s. The analysis keeps the 0.4 s of the paper's code, so times from the MSIT onset are 16 ms late.
- The amplitudes (standard deviation 3.9 to 7.9 uV) are in the range of scalp EEG in microvolts. The digitized points fit the scalp surface with a median distance of 1.7 to 2.5 mm.
- No recording, table or image is deposited twice.
"""
res["_ratings"]="With the norms the signs are those of the paper's claims, the effect of valence is not significant with the identity link (t = -1.58) and is with the inverse link, and arousal slows responses (t = 4.06). Two interactions with arousal lower the AIC with intervals that exclude zero. These numbers say nothing about the subjects' own ratings."
res["_blocked"]="## 9. Blocked claims\n\n| Claim | Why |\n|---|---|\n"+"\n".join(f"| `{c}` | {B[c].split(' With the norms')[0]} |" for c in ids if c in B)
res["_summary"]=f"""## Summary

{cnt[R]} claims are reproduced, {cnt[P]} partially reproduced, {cnt[N]} not reproduced, and {len(B)} blocked for missing data.

| Claim | Outcome | Result |
|---|---|---|
"""+"\n".join(f"| `{c}` | "+(f"Blocked, data missing | {BL[c]}" if c in B else f"{flag(c)} | {O[c]['short']}")+" |" for c in ids)+f"""

{CAU}

**How this analysis differs from the paper's**

- The head models, the coregistration and the template surface are substitutes made from the deposited files. This bears on every claim about the cortical labels.
- The regressions use the published norms of the pictures as valence and arousal.
- 3821 behavioral trials are kept where the paper keeps 3785.
- Power follows the Methods. The paper's code normalizes each trial first, and that variant comes closer to the paper in several claims (the cluster at Fz and in left aIFG, the specificity to theta, the relation to response time and to clinical response).

**What was found about the dataset**

- The subjects' own ratings, the source time courses, the head models and the EEfRT data are not in it.
- The fiducials of sub-01 are wrong, and in seven recordings head points are marked as electrodes.
- Four subjects without EEG had a longer picture, of 0.716 s, and three of them response times beyond the stated limit of 1.5 s.
- Smaller problems are the codes for missed trials, 16 s of zeros in one recording, label files without coordinates and resting recordings shorter than stated.
"""
yaml.safe_dump(res,open("results.yaml","w"),allow_unicode=True,width=1000)
open("README.md","w").write(f"""# Widge et al. (2019) from OpenNeuro ds001784

Tests the findings of [Widge et al. (2019)](https://doi.org/10.1038/s41467-019-09557-4) on
[OpenNeuro ds001784](https://openneuro.org/datasets/ds001784/versions/1.1.2), snapshot 1.1.2, which
holds the Multi-Source Interference Task of 14 people with deep brain stimulation of the internal
capsule (ON and OFF), the task EEG and MRI of eight of them and resting EEG of five.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| `{c}` | "+("Blocked: data missing" if c in B else flag(c))+" |" for c in ids)+f"""

{CAU}

The paper's head models and source time courses are not in the dataset. The claims on cortical labels
use head models made here from the deposited MRI. The notebook also shows the power normalization of
the paper's code beside that of its Methods, because several outcomes depend on it. The reasons, the
differences from the paper's method and the problems found in the data are in
[`attempts/widge-2019-01.yaml`](../../attempts/widge-2019-01.yaml).

Checks made on the data: trial counts, conditions and value ranges of the behavior tables, Table 1
against the participants file, the EEG triggers against the behavior tables of the same and of the
other DBS state, amplitudes, the fit of the digitized points to the scalp, and repeated files.

- `reproduce_widge_2019.ipynb`: the analysis. It takes about half an hour.
- `afmsit.py`: loading the files from OpenNeuro, the behavioral model, the EEG epochs, the substitute
  head models and source estimate, power, and the cluster tests.
""")
import re
for f in ("attempt.yaml","results.yaml","README.md","cells.py"):
    t=open(f).read(); assert "—" not in t and "–" not in t,f; assert not re.search(r"\brather\b",t,re.I),f
def walk(x,p=""):
    if isinstance(x,dict): [walk(v,p+"/"+str(k)) for k,v in x.items()]
    elif isinstance(x,list): [walk(v,p+f"/{i}") for i,v in enumerate(x)]
    elif isinstance(x,str) and ": " in x: print("colon",p,x[:80])
walk(A); print(cnt,len(B),len(F))
E
v/bin/python rec.py && v/bin/python build.py; date -u
```

```
Counter({'reproduced': 16, 'not_reproduced': 10, 'partially_reproduced': 6}) 7 16
129 cells
Sat Dec 26 15:17:38 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  E=entries/widge-2019; cp $TMPDIR/afmsit.py $E/; cp $TMPDIR/README.md $E/; cp $TMPDIR/attempt.yaml attempts/widge-2019-01.yaml; ls $E; PYTHONPATH=$E $TMPDIR/v/bin/python -c "
import afmsit as A,re
for n in ('README','derivatives/freesurfer/README','task-afmsit_beh.json'):
    if n in A.files(): print(n,[m.group(0) for m in re.finditer(r'.{60}(?:400 ?ms|0\.4 ?s|1\.5 ?s|1500|1\.75|1750).{60}',A.read(n).decode())])
"; rm -rf $E/__pycache__; (time python tools/entry.py all $E) > $TMPDIR/all.txt 2>&1; tail -30 $TMPDIR/all.txt; date -u; ls executed/widge-2019; git status --short
```

```
README.md
afmsit.py
entry.yaml
reproduce_widge_2019.ipynb
requirements.in
requirements.lock.txt
README [' of the stimuli. Subjects viewed the IAPS picture alone for 400 ms, were presented with the MSIT stimulus and given up to 1500']
derivatives/freesurfer/README []
task-afmsit_beh.json []
Installed kernelspec registry-widge-2019 in executed/widge-2019/.venv/share/jupyter/kernels/registry-widge-2019
0 error(s)
pass  reproduce_widge_2019.ipynb  (1247 s)

real	21m5.013s
user	55m24.345s
sys	1m18.366s
Sat Dec 26 15:38:58 UTC 2026
reproduce_widge_2019.ipynb
result.json
?? .bash_profile
[... 12 more lines not kept]
```

**Agent**

The clean run passed in 21 minutes. Next I'll compare its outputs with the development run the texts were written from.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/cmp.py <<'E'
import nbformat,re
nb=nbformat.read("executed/widge-2019/reproduce_widge_2019.ipynb",4)
out=open("/tmp/claude-1001/exec.txt","w"); 
for c in nb.cells:
    if c.cell_type!="code":continue
    out.write(f"\n##### {c.metadata.get('tags',[])}\n"); 
    for o in c.outputs:
        if o.output_type=="stream":out.write(o.text)
        elif o.output_type=="error":out.write("ERROR "+o.evalue)
E
python $TMPDIR/cmp.py; cd $TMPDIR; grep -c . exec.txt; grep -n ERROR exec.txt; diff <(sed 's/ *$//' dev3.txt) <(sed 's/ *$//' exec.txt) | cut -c1-420 | head -c 14000
```

```
724
122c122
< minutes so far: 0.1
---
> minutes so far: 13.0
291d290
< missing 0
294c293
< minutes so far: 1.2
---
> minutes so far: 20.4
778c777
< minutes in all: 1.5
---
> minutes in all: 20.7
Shell cwd was reset to
```

**Agent**

The clean environment reproduces the development outputs exactly. Last check on the text: does every number in the conclusions appear in the output above it?

**Agent calls Bash**

```bash
cd $TMPDIR; cat > num.py <<'E'
import re,yaml
sec=re.split(r"\n##### ",open("exec.txt").read()); S={}
for s in sec:
    m=re.match(r"\['([^']+)'\]",s)
    if m:S[m[1]]=s
allnum=[float(x) for x in re.findall(r"-?\d+\.?\d*(?:e-?\d+)?",open("exec.txt").read())]
a=yaml.safe_load(open("attempt.yaml"))
def ok(x,dec,nums):
    return any(abs(abs(v)-x)<=.5001*10**-dec or abs(abs(v)*100-x)<=.5001*10**-dec for v in nums)
def chk(tag,t):
    n=[float(x) for x in re.findall(r"-?\d+\.?\d*(?:e-?\d+)?",S.get(tag,""))]
    miss=[x for x in re.findall(r"(?<![\w-])\d+\.?\d*(?!\w)",re.sub(r"sub-\d+","",t)) if not ok(float(x),len(x.split(".")[1]) if "." in x else 0,n)]
    if miss:print(tag,miss)
for o in a["outcomes"]:
    if "output" in o:chk(o["output"],o["notes"].split(" Open question")[0])
for f in a["findings"]:
    if "output" in f:chk(f["output"],f["statement"])
E
v/bin/python num.py; cd -; python tools/entry.py check entries/widge-2019; python tools/entry.py handover entries/widge-2019; ls -R executed/widge-2019/handover | head; ls -la entries/widge-2019; git status --short; date -u
```

```
claim:fig1c-interference-slows-rt ['95']
claim:fig1d-dbs-speeds-rt ['95', '3.4', '34', '82']
claim:figs1d-no-dbs-interference-interaction ['0138', '0298', '68', '68', '0.093', '031', '7', '5', '05']
claim:results-error-rate-unchanged ['2016', '2016', '28', '33']
claim:fig3c-dbs-theta-aifg-stim ['90', '8']
claim:fig3d-dbs-theta-aifg-resp ['50']
claim:fig3ef-dbs-specific-to-theta ['8']
claim:results-aifg-largest-theta-effects ['400', '20']
claim:figs2b-source-oscillations ['1.4', '137', '037']
claim:figs2cd-theta-non-phase-locked ['7']
claim:figs4a-dbs-theta-fz ['212', '0.001', '106']
claim:figs4b-resting-theta-unchanged ['5', '0.072', '69', '71']
claim:fig4c-dacc-erp-interference ['291', '473']
claim:fig4g-interference-arousal-only ['0.05']
claim:figs5ab-interference-erp-fcz ['0.05', '50']
claim:fig5c-theta-madrs-correlation ['0.76']
claim:fig5eh-hypomania-weak-association ['49']
finding-missing-parts ['2']
finding-picture-duration ['53']
finding-dig-kind ['60']
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd  rm -r entries/widge-2019/__pycache__; python tools/entry.py check entries/widge-2019; git status --short --ignored entries attempts executed | head; python - <<'E'
import nbformat
nb=nbformat.read("executed/widge-2019/handover/reproduce_widge_2019.ipynb",4)
print(len(nb.cells), sum("**Result" in c.source for c in nb.cells), any("## Summary" in c.source for c in nb.cells))
E
```

```
0 error(s)
?? attempts/widge-2019-01.yaml
?? entries/widge-2019/
!! executed/
95 0 False
```

**Agent**

The Widge 2019 attempt is written, run from a clean environment and handed over for verification. Of 39 claims, 16 are reproduced, 6 partially reproduced, 10 not reproduced and 7 blocked for missing data. `entry.py check` gives 0 errors, and nothing was committed. I have not verified my own work.

The record is `attempts/widge-2019-01.yaml` and the entry is `entries/widge-2019/`.

## 1. Outcomes

| Claim | Outcome | Main result (paper's value in brackets) |
|---|---|---|
| fig1c-interference-slows-rt | Reproduced | 223.9 ms (224) |
| fig1d-dbs-speeds-rt | Reproduced | 36.9 ms faster (34); the size depends on the outlier rule |
| figs1d-no-dbs-interference-interaction | Reproduced | t = -1.68, p = 0.092 (0.093) |
| results-error-rate-unchanged | Reproduced | 1.74 and 1.69%, exact match |
| figs1a, figs1b, figs1c | Blocked, `data_missing` | the subjects' own ratings are absent |
| fig2b, fig2c, fig2d | Blocked, `data_missing` | the EEfRT effort task is absent |
| figs2a-no-practice-effect | Blocked, `data_missing` | the epilepsy patients' data are absent |
| fig3ab-task-theta-peak-fz | Partial | the peak is at AF1 and AFz, next to Fz |
| fig3cd-task-theta-aifg | Reproduced, assumed | holds over all trials together |
| fig3c-dbs-theta-aifg-stim | Partial | the DBS cluster covers 41% of the decision period (90% needed) |
| fig3d-dbs-theta-aifg-resp | Reproduced, seed sensitive | -179 to 91 ms (-199 to 120), corrected p 0.032 to 0.053 |
| fig3ef-dbs-specific-to-theta | Partial | 11 theta labels against 8 in alpha and beta (13 against 3) |
| figs3-dbs-theta-left-favored | Not reproduced, seed sensitive | left share 48.1%; the other four seeds give 51 to 58% |
| discussion-dbs-theta-medial-lateral | Reproduced | clusters in the cingulate, dorsolateral and ventrolateral groups |
| results-aifg-largest-theta-effects | Partial, assumed | first for DBS, 12th of 20 for the task |
| fig3g-theta-cluster-timing | Reproduced | 82.3 and 89.6% (79.93 and 87.73) |
| figs2b-source-oscillations | Reproduced | 13 zero crossings in each state |
| figs2cd-theta-non-phase-locked | Reproduced | 1.12 against 0.10 dB |
| figs4a-dbs-theta-fz | Partial | two of the three clusters, and one extra in alpha |
| figs4a-no-interference-theta-fz | Not reproduced | one cluster 1.0 to 0.84 s before the response |
| figs4b-resting-theta-unchanged | Reproduced | U = 7, one-sided p = 0.148 |
| figs4c-resting-theta-per-subject | Not reproduced, assumed | OFF higher in 4 and lower in 1 (2 and 0) |
| fig4c-dacc-erp-interference | Not reproduced | no cluster in left dACC |
| fig4ef-no-dbs-effect-on-erp | Not reproduced | six DBS clusters in four labels |
| fig4g-interference-arousal-only | Not reproduced | no interference cluster survives correction |
| figs5ab-interference-erp-fcz | Reproduced | two clusters, both before the response |
| figs5cd-dbs-erp-fcz | Reproduced | p = 0.022 in both analyses (0.024) |
| fig3g-dbs-separate-from-interference | Not reproduced | the evoked potential half is missing |
| figs1-no-eeg-dbs-interference-interaction | Reproduced, seed sensitive | two of five seeds give one cluster |
| figs7-interference-alpha-beta-timing | Partial | 12 of 14 clusters fall in the window |
| figs6-theta-rt-correlation | Not reproduced | all 10 labels above 0.25, all positive (5) |
| fig5c-theta-madrs-correlation | Not reproduced | r = -0.24 (0.76) |
| fig5d-theta-response-auc | Not reproduced | area 0.60 (0.87) |
| fig5ab-rt-change-not-clinical | Reproduced | r = 0.10, p = 0.74 |
| fig5eh-hypomania-weak-association | Reproduced | p = 0.070 and 0.89 |

A failure to reproduce here may be a failure of this attempt, not of the paper. The paper's head models are not deposited, so every claim on cortical labels rests on substitutes I made from the deposited MRI.

**The power normalization matters most.** The published code normalizes each trial in a way the Methods do not describe. The claims file makes the Methods version the main analysis and the code version a variant. With the code version:
- The responder area is 0.867, against 0.87 in the paper.
- The left aIFG cluster covers 82% of the decision period.
- Alpha and beta have no DBS clusters.
- The correlations with response time meet the criterion.
- The correlation with depression scores (r = 0.58, p = 0.14) is still not significant.

## 2. Dataset, assumptions and questions

**Major problems in the data**
- The subjects' own picture ratings are absent; the files hold only the published norms.
- The source time courses the paper says are deposited are absent, as are the head models and the EEfRT data.
- The digitized fiducials of sub-01 are wrong.
- In sub-06, 07, 08 and 10 the picture precedes the task by 0.716 s, not the stated 0.4 s. Three of them have response times above the stated 1.5 s limit.

**Minor problems in the data**
- Head points are marked as EEG electrodes in seven recordings.
- Missed trials are coded differently from the sidecar.
- One recording has 16 s of undocumented zeros.
- Most label files have no coordinates.
- Resting recordings last 61 to 106 s, where the paper says at least 2 minutes.

**Assumptions, each also a question for the authors**
- Does "above baseline for the entire period" (Figure 3c) mean all trials together? I assumed so.
- How were labels ranked to call anterior IFG the largest? I used 0 to 400 ms after the task onset.
- What counted as a change in resting theta for one subject? I used a test at p < 0.05.

**Other questions for the authors**
- Was the published code's normalization used for the figures?
- Which outlier rule gives 3785 trials? The code's rule gives 3821.
- On what scale are the 72 ms and 59 ms of Supplementary Figure 1?

I asked no questions of a reader.

One column of `participants.tsv` may be worth a private look for de-identification. I left it out of the record.

## 3. Where the protocol was unclear

1. **Seeds for shared tests.** It does not say which seed applies when several claims use one test. I first used one seed per test family, then gave each claim its own, as the text says. This changed fig3d from not reproduced to reproduced. I made the change before seeing the new result, and the notebook shows both. Claims defined on another claim's clusters use that claim's seeds.
2. **No files on disk.** Some readers need a file path. I used temporary files in memory.
3. **Missing head models.** It does not say when a substitute is acceptable and when to block. I substituted and recorded it as a deviation on each claim.
4. **Missing covariates.** It does not cover a missing input that is only a covariate. I blocked the claims about ratings and used the norms elsewhere.
5. **Assumption or criterion.** It is unclear whether `assumed` applies when the criterion itself makes the choice. I set it for the three claims above.
6. **Handover.** `handover` removes conclusions but not outcomes printed by code, so the verifier can see words such as "reproduced" in my outputs. I left them in.
7. **Development history.** It gives no place for corrections made after seeing early results. Three source steps were corrected this way, and I listed them as deviations.

## 4. Runtime and failures

- **Runtime:** the notebook took 21 minutes in the clean run, and its outputs matched my development run. `entry.yaml` says 30 and the README about half an hour; I left both, since an edit to the entry forces a new run. The work ran from 13:27 to about 15:40 UTC.
- **Failures:** nothing failed in the final run. No claim was blocked for time or size.

## End of run

95 turns, 120 minutes, $9.24 at API prices, result: success.
