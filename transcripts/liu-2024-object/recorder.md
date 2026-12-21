# liu-2024-object · recorder · run 50737996337

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py liu-2024-object; ls transcripts/liu-2024-object/; wc -c attempts/liu-2024-object-01.yaml claims/liu-2024-object.yaml transcripts/liu-2024-object/*
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
| [OSF:q4yce](https://osf.io/q4yce/) | [Liu et al. 2024](https://doi.org/10.1038/s41598-024-51677-5) | 10 (+2) | 3 (+3) | 1 (+2) | 3 | [`liu-2024-object`](entries/liu-2024-object) |
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd docs/pilot-notes; for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 knierim-2000-02; do echo "=== $f"; cat $f.md; done; cd ../..; grep -n -B2 -A12 'q4yce' targets/dandisets.json
```

```
<persisted-output>
Output too large (38.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b0f99d0-46a2-42ea-9f15-ffc01b278608/tool-results/b9c84rjs6.txt

Preview (first 2KB):
=== adams-2017-01
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b0f99d0-46a2-42ea-9f15-ffc01b278608/tool-results/b9c84rjs6.txt"
}
```

```
1	=== adams-2017-01
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 531 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 -A15 'q4yce' targets/dandisets.json | head -60; cat attempts/liu-2024-object-01.yaml
```

```
<persisted-output>
Output too large (56.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b0f99d0-46a2-42ea-9f15-ffc01b278608/tool-results/b0312x6xt.txt

Preview (first 2KB):
schema_version: 3
id: liu-2024-object-01
datasets:
- archive: osf
  id: q4yce
  version: '2026-02-15T05:11:40.599639'
  doi: 10.17605/OSF.IO/Q4YCE
  relation: primary
paper: doi:10.1038/s41598-024-51677-5
date: 2026-12-21
entry: liu-2024-object
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def walk(x):
    if isinstance(x,dict):
        if any('q4yce' in str(v) for v in x.values() if not isinstance(v,(dict,list))): print(json.dumps(x,indent=1)); return
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
walk(d)
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -n -i -B5 -A20 'q4yce\|liu-2024' targets/dandisets.json | head -60
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
ls targets; grep -rn -i -l 'q4yce\|liu-2024' targets
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/osf.json
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/osf.json'))
def walk(x):
    if isinstance(x,dict):
        if any('q4yce' in str(v).lower() for v in x.values() if not isinstance(v,(dict,list))): print(json.dumps(x,indent=1)[:3000]); return
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
walk(d)
E
```

```
{
 "id": "q4yce",
 "name": "Object geometry serves humans\u2019 intuitive physics of stability",
 "url": "https://osf.io/q4yce/",
 "doi": "10.17605/osf.io/q4yce",
 "api_type": "nodes",
 "kind": "project",
 "category": "project",
 "published_version": "2026-02-15T05:11:40.599639",
 "published": "2018-08-17",
 "withdrawn": false,
 "license": {
  "name": "CC-By Attribution 4.0 International",
  "url": "https://creativecommons.org/licenses/by/4.0/legalcode"
 },
 "contributors": [
  "Yaxin Liu",
  "Vladislav Ayzenberg",
  "Stella F. Lourenco"
 ],
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/osf.json'))
def walk(x):
    if isinstance(x,dict):
        if x.get('id')=='q4yce': print({k:v for k,v in x.items() if k!='files'}); return
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
walk(d)
E
```

```
{'id': 'q4yce', 'name': 'Object geometry serves humans’ intuitive physics of stability', 'url': 'https://osf.io/q4yce/', 'doi': '10.17605/osf.io/q4yce', 'api_type': 'nodes', 'kind': 'project', 'category': 'project', 'published_version': '2026-02-15T05:11:40.599639', 'published': '2018-08-17', 'withdrawn': False, 'license': {'name': 'CC-By Attribution 4.0 International', 'url': 'https://creativecommons.org/licenses/by/4.0/legalcode'}, 'contributors': ['Yaxin Liu', 'Vladislav Ayzenberg', 'Stella F. Lourenco'], 'description': 'Published paper: https://www.nature.com/articles/s41598-024-51677-5', 'components': [], 'providers': ['osfstorage'], 'asset_count': 304, 'size_gb': 0.1645, 'data_standards': ['CSV', 'PDF', 'Python', 'html', 'jpg', 'mp4', 'png', 'rmd'], 'readme': False, 'code': [], 'species': [], 'approaches': [], 'keywords': ['cognition', 'development', 'intuitive physics', 'stability'], 'papers': [{'doi': '10.1038/s41598-024-51677-5', 'title': 'Object geometry serves humans’ intuitive physics of stability', 'relation': 'given', 'resource_type': 'JournalArticle', 'preprint': False}, {'doi': '10.31234/osf.io/p9amq', 'title': 'Object geometry serves humans’ intuitive physics of stability', 'relation': 'preprint', 'resource_type': 'JournalArticle', 'preprint': True}], 'catalystneuro': []}
```

**Agent calls Read**

```json
{
 "file_path": "attempts/liu-2024-object-01.yaml"
}
```

```
1	schema_version: 3
2	id: liu-2024-object-01
3	datasets:
4	- archive: osf
5	  id: q4yce
6	  version: '2026-02-15T05:11:40.599639'
7	  doi: 10.17605/OSF.IO/Q4YCE
8	  relation: primary
9	paper: doi:10.1038/s41598-024-51677-5
10	date: 2026-12-21
11	entry: liu-2024-object
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 945 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/liu-2024-object; for f in author-report.md claims-report.md claims-check-report.md verifier-1-report.md author-revise-1-report.md verifier-2-report.md author-revise-2-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (41.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b0f99d0-46a2-42ea-9f15-ffc01b278608/tool-results/benmdl1xt.txt

Preview (first 2KB):
=== author-report.md
I've finished steps 1 to 5 and the handover (step 6), at about 03:45 UTC. `entry.py all` passes with 0 errors, and the notebook ran in 657 s. Nothing is committed. I believe the claims file reads the paper correctly, so I asked a reader no questions.

## 1. Outcomes

| claim | outcome |
|---|---|
| fig2-humans-underestimate | reproduced |
| fig2-adults-more-accurate-than-children | reproduced |
| fig2-models-closer-and-above | not reproduced |
| fig3b-exp1a-linear-trend | partially reproduced |
| fig3b-exp1b-linear-trend | partially reproduced |
| fig3b-exp2a-no-object-difference | reproduced |
| fig3b-exp2b-object-by-age | reproduced, resting on an assumption |
| sfig1-adults-more-accurate | reproduced |
| si-exp1a-age-interaction | reproduced |
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 claims/liu-2024-object.yaml; grep -n -E '^- id:|^  id:|data:|inputs|figure:|location:|source:' claims/liu-2024-object.yaml | head -120; cat tools/readme_row.py | head -80
```

```
head: cannot open 'claims/liu-2024-object.yaml' for reading: No such file or directory
grep: claims/liu-2024-object.yaml: No such file or directory
cat: tools/readme_row.py: No such file or directory
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b0f99d0-46a2-42ea-9f15-ffc01b278608/tool-results/benmdl1xt.txt"
}
```

```
1	=== author-report.md
2	I've finished steps 1 to 5 and the handover (step 6), at about 03:45 UTC. `entry.py all` passes with 0 errors, and the notebook ran in 657 s. Nothing is committed. I believe the claims file reads the paper correctly, so I asked a reader no questions.
3	
4	## 1. Outcomes
5	
6	| claim | outcome |
7	|---|---|
8	| fig2-humans-underestimate | reproduced |
9	| fig2-adults-more-accurate-than-children | reproduced |
10	| fig2-models-closer-and-above | not reproduced |
11	| fig3b-exp1a-linear-trend | partially reproduced |
12	| fig3b-exp1b-linear-trend | partially reproduced |
13	| fig3b-exp2a-no-object-difference | reproduced |
14	| fig3b-exp2b-object-by-age | reproduced, resting on an assumption |
15	| sfig1-adults-more-accurate | reproduced |
16	| si-exp1a-age-interaction | reproduced |
17	| si-exp1b-no-age-effect | reproduced |
18	| si-exp2b-children-lower-both | reproduced |
19	| si-children-age-no-difference | blocked (data_missing) |
20	| si-adults-no-order-effect | blocked (data_missing) |
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -40 claims/liu-2024-object.yaml; grep -n -E '^- id:|^  data:|^  location:|^  figure:|^  source:|^  statement:' claims/liu-2024-object.yaml; python tools/readme_row.py liu-2024-object
```

```
# Claims for Liu, Ayzenberg & Lourenco (2024), "Object geometry serves humans' intuitive physics
# of stability", Scientific Reports, doi:10.1038/s41598-024-51677-5, on OSF:q4yce.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC10799025, JATS
# flattened to text), main text and Methods, and the Supplementary Information
# (41598_2024_51677_MOESM1_ESM.docx, from the publisher's site), whose text is appended to the
# same .txt file. No PDF was supplied; figures were not seen, only their legends.
#
# Code: the paper links no code repository. Its only code is the "supplemental scripts" for the
# centroid and critical-angle calculations, and the stimuli and data, all on OSF:q4yce (Data
# availability; SI Table 1). That project is the dataset, so its files were not opened by the
# reader; its scripts may settle details named as open below, and the author should read them.
# The archive record gives the title of the paper and the description "Published paper" with a
# link to it, so the project is meant to hold all experiments of the paper.
#
# The data the paper used. A psychophysical task: a tilted 3D object (Blender renders) on the
# edge of a table; on each trial the participant judged whether it would fall to the green mat
# (response 1) or onto the red table (response 0); responses and RTs were recorded.
[... 101 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/liu-2024-object-01.md",
 "content": "# liu-2024-object, Liu et al. 2024\n\nTen claims reproduced on the dataset, three partially, one not reproduced and\nthree blocked, all three for missing data; the seven model claims, which the\nclaims file marks `with_inputs` as needing the pretrained ImageNet weights, are\ncounted apart, with two reproduced, three partially and two not reproduced.\nThree outcomes rest on an assumption: `fig3b-exp2b-object-by-age`, that the\nmixed ANOVA used unweighted (type III) means, `fig3c-exp2b-models`, that the\npaper's model differences are means of the resample PSEs, and\n`resnet-regression-vpa`, that the ResNet-50 SVM was given the correct answer\namong its features; `fig3c-exp2a-models` and `fig4ab-vpa-centroid-height` are\nseed sensitive. The first verification round agreed with 23 of the 24 outcomes\nand gave `si-rt-proportion-of-falling` as not reproduced where the record had\npartially reproduced; the author took it. The second round agreed with all 24\nand asked that `resnet-regression-vpa` be marked assumed, which it now is;\nnothing was proposed after it, so there was no third round. It pins the OSF\nversion of 2026-02-15T05:11:40.599639, and the project's 304 files are all at\nversion 1. The paper, Liu, Ayzenberg and Lourenco, \"Object geometry serves\nhumans' intuitive physics of stability\" (Scientific Reports,\ndoi:10.1038/s41598-024-51677-5), asks adults and children aged 5 to 7 whether a\ntilted 3D object on the edge of a table will fall, in four experiments (1A, 1B,\n2A, 2B), and compares each object's point of subjective equality (PSE) with its\nground-truth critical angle and with SVM models trained on base, centroid,\nheight, top-to-base (T/B) ratio and ResNet-50 features. It reports that humans\njudge objects to fall at smaller angles than the critical angle, children more\nthan adults, that their PSEs follow the centroid across objects, that the\ncentroid explains the most unique variance of human responses, and that\nResNet-50 fits them well, its principal components correlating most with the\ncentroid. The claims were written from the version of record and its\nSupplementary Information without the figures; the paper links no code, and the\nscripts on OSF, part of the dataset, were read by the author. The safe-side\nbias, the age difference, the 2A and 2B object tests, the supplement's\nage-group analyses and the geometric regression and variance partitioning\nreproduce, the ANOVAs mostly to the printed digit. The 1A and 1B trends are\nnegative with p < 0.001 but outside tolerance under both contrast scales the\nclaims file names; the paper's coefficients are the orthonormal ones times\nsqrt(5)/2 and sqrt(2), and on that scale, shown as a variant, they are within\ntolerance. The model PSEs were retrained from the deposited feature table and\nResNet-50 components, as the dataset does not hold the paper's resamples; only\ntwo models are both above the ground truth and closer to it than humans, the\n1A base model's trend is negative (b = -1.13, p < 1e-20) where the paper has\nb = 0.19, p = 0.092, a p that 1000 or more resample PSEs per object cannot\ngive, and on the deposited aggregated PSEs `fig3c-exp2b-models` would not be\nreproduced. The ResNet-50 claims reproduce only with the correct answer among\nthe SVM's features; without it ResNet-50 fits human responses with R2 0.22. In\nthe reaction times the correct-trial effect has p = 0.011, not p < 0.001, and in\nthe high range RT falls with the proportion of falling responses (b = -0.50 to\n-1.39), where the paper finds no slope. The children's ages, the adults' order\nof 2A and 2B and the height-check trials are not deposited. Round 1 found that\nthe evidence for the blocks printed columns after a selection and left out the\nfour knitted analyses, that the trend tolerance was applied on a scale the\npaper did not use, that the tolerances of Experiment 2 were checked on the\ndeposited differences only, that `fig3b-exp2b-object-by-age` hung on type III\nmeans and `fig4ab-vpa-centroid-height` on the seed, that every ResNet-50 result\nneeded the `fall` column, and that the 1A ground truth was unsettled; in reply\nevery column and the knitted analyses were printed, the scale was run as a\nvariant and asked of a reader in `questions/liu-2024-object.yaml` (the author\nhad asked a reader nothing at first), the tolerances were checked on every\nsource, `fig3c-exp2b-models` was marked assumed, and four stimulus images were\nmeasured, which settled the 1A geometry. Round 2 found sentences the outputs\ndid not support, among them object four called a swap, p-values rounded to\n0.050 that are 0.04995, and a statement of what `Raw data/Individual plots.pdf`\nholds, which were corrected. The author's session ended at about 03:45 UTC,\nand the notebook ran in 657 s at first, 425 s after the first revision and\n562 s at the end. One development run broke on a `%` in a format string, and\nas the entry check rejects `Image.open`, the images were decoded with\n`PIL.JpegImagePlugin`.\n\n`labels_adjusted.csv` gives the wrong base and top radii for 1A objects three\nand four (critical): base_r 0.6 and top_r 1.0 for both, where the stimulus\nimages show both on the wide end (top over bottom width 0.59 and 0.80), so\nobject three has base 1 and top 0.6 and object four base 1 and top 0.8, and the\nknitted output prints bottom radius 0.8 for object four. The file's critical\nangles (38.55 and 28.36 degrees) are the wide-end-down ones and agree with the\nhuman PSEs, but the paper's base and T/B ratio models are trained on base_r and\ntop_r and so were given wrong radii for these two objects. The author rated\nthis major while it was unsettled and critical once the images settled it, and\nround 2 kept critical; the 2A cylinder's base_r of 1.41 (its height) against\nthe radius 1 of its critical angle was not settled. In the paper's code the\nResNet-50 SVM fits on `ob_feats`, a table `Computational_script.py` never\ndefines, and the deposited 90% table holds the `fall` column, the correct\nanswer, which the Methods say was appended; only so are the deposited ResNet-50\nPSEs reproduced (median difference 0.64 degrees, against 20 and 25 on the 15\ncomponents alone), and the record says the paper's ResNet-50 results do not\nshow what ResNet-50's features support. Experiment 1A has 139 trials per\nparticipant in `human_data_full.csv`, where the design has 176, with nothing to\nsay why, and the deposited 1A PSE tables were fitted from the same 139 (major).\nThe dataset holds no children's ages, no order in which the adults did 2A and\n2B, and no height-check trials, which blocks three claims (major). The 1B\nobjects were shown at 30 to 80 degrees (objects one and two) and 15 to 70\n(object three), 135 or 136 trials, where the paper gives 20 to 80 in steps of 5\nand 156 trials, and in 2A the adults saw 20 to 80 degrees and the children 10\nto 90 (minor). One 2A child, participant 303, has 204 trials where every other\nhas 156, and the deposited PSEs include all 204 (minor). The paper says the\nPSEs were bootstrapped with quickpsy, but the deposited PSE tables are logistic\npoint estimates, reproduced from the trials to 1e-5 degrees; the geometric\nmodels match the deposited PSEs only with C = 1, the default of the script's\nsecond loop; and the SI's corrected p < .001 for t(39) = -2.99 is 0.0095. The\nproject has no README, its wiki is disabled, and no code or output is deposited\nfor the PSE fits, ANOVAs, trend analyses, permutation tests or RT analyses.\nFour questions are put to the paper's authors: how the trend coefficients were\nscaled, whether the mixed ANOVAs used unweighted means, how the permutations of\nthe variance partitioning were done and on which rows and units the RT ANCOVAs\nwere run (their residual df of 2677 and 2071 match none tried), and whether the\nmodel differences of Experiment 2 are means of the resample PSEs or differences\nof the aggregated PSEs, which give different signs in 2B.\n\nThe author's points on the protocol: the PSE bootstrap and the model\nretraining feed many claims while seeds are given per claim, so each was seeded\nfrom the first claim that uses it and all five offsets were run; it has no rule\nfor a dataset that holds the authors' own fitted values, and the deposited PSE\ntables served as a check, not a reading; it does not say what outcome to give a\nclaim that reproduces only by the paper's flawed method, and\n`resnet-regression-vpa` was judged on the paper's code with the version without\nthe answer column shown; some criteria have no partial rule for a middle case,\nand the general definition was used; a count from an outside computation, the\n15 ResNet-50 components, cannot be checked and was taken from the file; the\nseverity rule is hard to apply to an inconsistency between files that the data\ncannot settle, which was rated major as the cap for an unsettled problem; and\nthe claims file names no type of sums of squares for the mixed ANOVAs.\n"
}
```

```
File created successfully at: docs/pilot-notes/liu-2024-object-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/liu-2024-object-01.md",
 "old_string": "sqrt(5)/2 and sqrt(2), and on that scale, shown as a variant, they are within\ntolerance.",
 "new_string": "sqrt(5)/2 and sqrt(2), and on that scale, shown as a variant, they are within\ntolerance under the point readings."
}
```

```
The file docs/pilot-notes/liu-2024-object-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/liu-2024-object-01.md",
 "content": "The paper's main human findings hold up in this data: people judge tilted objects to fall at smaller angles than the true critical angle, children more than adults, and their judgements follow the object's centroid. The linear trends across objects match only up to a contrast scale the paper does not state. The model comparisons hold only in part or not at all, with model estimates retrained because the paper's resamples are not deposited, and ResNet-50's fit to human responses (R2 0.79) appears to depend on the correct answer being among its inputs, falling to 0.22 without it. Minor analyses of age, test order and a height check could not be tested, as the data lack those records, and the reaction-time results reproduce only in part.\n"
}
```

```
File created successfully at: summaries/liu-2024-object-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/liu-2024-object-01.md; grep -c -E '—|rather|\*\*' summaries/liu-2024-object-01.md docs/pilot-notes/liu-2024-object-01.md; git status --short
```

```
126 summaries/liu-2024-object-01.md
summaries/liu-2024-object-01.md:0
docs/pilot-notes/liu-2024-object-01.md:0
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
?? docs/pilot-notes/liu-2024-object-01.md
?? scripts
?? summaries/liu-2024-object-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/liu-2024-object-01.md",
 "content": "The paper's main human findings hold up in this data: people judge tilted objects to fall at smaller angles than the true critical angle, children more than adults, and their judgements follow the object's centroid. The linear trends across objects match only up to a contrast scale the paper does not state. The model comparisons hold only in part or not at all, with model estimates retrained because the paper's resamples are not deposited, and ResNet-50's fit to human responses (R2 0.79) appears to depend on the correct answer being among its inputs, falling to 0.22 without it. Minor analyses of age, test order and a height check lack their data, and the reaction-time results reproduce in part.\n"
}
```

```
The file summaries/liu-2024-object-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/liu-2024-object-01.md
```

```
118 summaries/liu-2024-object-01.md
```

**Agent**

I wrote the two files: `docs/pilot-notes/liu-2024-object-01.md` and `summaries/liu-2024-object-01.md`. Nothing is committed.

The dataset has no entry in `targets/dandisets.json`, so I used its entry in `targets/osf.json` instead. Its `catalystneuro` field is empty, so the notes don't open with the CatalystNeuro sentence. The untracked dotfiles in the repository root (`.bashrc`, `.idea`, `scripts` and others) were there before I started, and I left them alone. The author's reports flagged them too, so check them before the workflow commits.

# liu-2024-object, Liu et al. 2024

Ten claims reproduced on the dataset, three partially, one not reproduced and three blocked, all three for missing data; the seven model claims, which the claims file marks `with_inputs` as needing the pretrained ImageNet weights, are counted apart, with two reproduced, three partially and two not reproduced. Three outcomes rest on an assumption: `fig3b-exp2b-object-by-age`, that the mixed ANOVA used unweighted (type III) means, `fig3c-exp2b-models`, that the paper's model differences are means of the resample PSEs, and `resnet-regression-vpa`, that the ResNet-50 SVM was given the correct answer among its features; `fig3c-exp2a-models` and `fig4ab-vpa-centroid-height` are seed sensitive. The first verification round agreed with 23 of the 24 outcomes and gave `si-rt-proportion-of-falling` as not reproduced where the record had partially reproduced; the author took it. The second round agreed with all 24 and asked that `resnet-regression-vpa` be marked assumed, which it now is; nothing was proposed after it, so there was no third round. It pins the OSF version of 2026-02-15T05:11:40.599639, and the project's 304 files are all at version 1. The paper, Liu, Ayzenberg and Lourenco, "Object geometry serves humans' intuitive physics of stability" (Scientific Reports, doi:10.1038/s41598-024-51677-5), asks adults and children aged 5 to 7 whether a tilted 3D object on the edge of a table will fall, in four experiments (1A, 1B, 2A, 2B), and compares each object's point of subjective equality (PSE) with its ground-truth critical angle and with SVM models trained on base, centroid, height, top-to-base (T/B) ratio and ResNet-50 features. It reports that humans judge objects to fall at smaller angles than the critical angle, children more than adults, that their PSEs follow the centroid across objects, that the centroid explains the most unique variance of human responses, and that ResNet-50 fits them well, its principal components correlating most with the centroid. The claims were written from the version of record and its Supplementary Information without the figures; the paper links no code, and the scripts on OSF, part of the dataset, were read by the author. The safe-side bias, the age difference, the 2A and 2B object tests, the supplement's age-group analyses and the geometric regression and variance partitioning reproduce, the ANOVAs mostly to the printed digit. The 1A and 1B trends are negative with p < 0.001 but outside tolerance under both contrast scales the claims file names; the paper's coefficients are the orthonormal ones times sqrt(5)/2 and sqrt(2), and on that scale, shown as a variant, they are within tolerance under the point readings. The model PSEs were retrained from the deposited feature table and ResNet-50 components, as the dataset does not hold the paper's resamples; only two models are both above the ground truth and closer to it than humans, the 1A base model's trend is negative (b = -1.13, p < 1e-20) where the paper has b = 0.19, p = 0.092, a p that 1000 or more resample PSEs per object cannot give, and on the deposited aggregated PSEs `fig3c-exp2b-models` would not be reproduced. The ResNet-50 claims reproduce only with the correct answer among the SVM's features; without it ResNet-50 fits human responses with R2 0.22. In the reaction times the correct-trial effect has p = 0.011, not p < 0.001, and in the high range RT falls with the proportion of falling responses (b = -0.50 to -1.39), where the paper finds no slope. The children's ages, the adults' order of 2A and 2B and the height-check trials are not deposited. Round 1 found that the evidence for the blocks printed columns after a selection and left out the four knitted analyses, that the trend tolerance was applied on a scale the paper did not use, that the tolerances of Experiment 2 were checked on the deposited differences only, that `fig3b-exp2b-object-by-age` hung on type III means and `fig4ab-vpa-centroid-height` on the seed, that every ResNet-50 result needed the `fall` column, and that the 1A ground truth was unsettled; in reply every column and the knitted analyses were printed, the scale was run as a variant and asked of a reader in `questions/liu-2024-object.yaml` (the author had asked a reader nothing at first), the tolerances were checked on every source, `fig3c-exp2b-models` was marked assumed, and four stimulus images were measured, which settled the 1A geometry. Round 2 found sentences the outputs did not support, among them object four called a swap, p-values rounded to 0.050 that are 0.04995, and a statement of what `Raw data/Individual plots.pdf` holds, which were corrected. The author's session ended at about 03:45 UTC, and the notebook ran in 657 s at first, 425 s after the first revision and 562 s at the end. One development run broke on a `%` in a format string, and as the entry check rejects `Image.open`, the images were decoded with `PIL.JpegImagePlugin`.

`labels_adjusted.csv` gives the wrong base and top radii for 1A objects three and four (critical): base_r 0.6 and top_r 1.0 for both, where the stimulus images show both on the wide end (top over bottom width 0.59 and 0.80), so object three has base 1 and top 0.6 and object four base 1 and top 0.8, and the knitted output prints bottom radius 0.8 for object four. The file's critical angles (38.55 and 28.36 degrees) are the wide-end-down ones and agree with the human PSEs, but the paper's base and T/B ratio models are trained on base_r and top_r and so were given wrong radii for these two objects. The author rated this major while it was unsettled and critical once the images settled it, and round 2 kept critical; the 2A cylinder's base_r of 1.41 (its height) against the radius 1 of its critical angle was not settled. In the paper's code the ResNet-50 SVM fits on `ob_feats`, a table `Computational_script.py` never defines, and the deposited 90% table holds the `fall` column, the correct answer, which the Methods say was appended; only so are the deposited ResNet-50 PSEs reproduced (median difference 0.64 degrees, against 20 and 25 on the 15 components alone), and the record says the paper's ResNet-50 results do not show what ResNet-50's features support. Experiment 1A has 139 trials per participant in `human_data_full.csv`, where the design has 176, with nothing to say why, and the deposited 1A PSE tables were fitted from the same 139 (major). The dataset holds no children's ages, no order in which the adults did 2A and 2B, and no height-check trials, which blocks three claims (major). The 1B objects were shown at 30 to 80 degrees (objects one and two) and 15 to 70 (object three), 135 or 136 trials, where the paper gives 20 to 80 in steps of 5 and 156 trials, and in 2A the adults saw 20 to 80 degrees and the children 10 to 90 (minor). One 2A child, participant 303, has 204 trials where every other has 156, and the deposited PSEs include all 204 (minor). The paper says the PSEs were bootstrapped with quickpsy, but the deposited PSE tables are logistic point estimates, reproduced from the trials to 1e-5 degrees; the geometric models match the deposited PSEs only with C = 1, the default of the script's second loop; and the SI's corrected p < .001 for t(39) = -2.99 is 0.0095. The project has no README, its wiki is disabled, and no code or output is deposited for the PSE fits, ANOVAs, trend analyses, permutation tests or RT analyses. Four questions are put to the paper's authors: how the trend coefficients were scaled, whether the mixed ANOVAs used unweighted means, how the permutations of the variance partitioning were done and on which rows and units the RT ANCOVAs were run (their residual df of 2677 and 2071 match none tried), and whether the model differences of Experiment 2 are means of the resample PSEs or differences of the aggregated PSEs, which give different signs in 2B.

The author's points on the protocol: the PSE bootstrap and the model retraining feed many claims while seeds are given per claim, so each was seeded from the first claim that uses it and all five offsets were run; it has no rule for a dataset that holds the authors' own fitted values, and the deposited PSE tables served as a check, not a reading; it does not say what outcome to give a claim that reproduces only by the paper's flawed method, and `resnet-regression-vpa` was judged on the paper's code with the version without the answer column shown; some criteria have no partial rule for a middle case, and the general definition was used; a count from an outside computation, the 15 ResNet-50 components, cannot be checked and was taken from the file; the severity rule is hard to apply to an inconsistency between files that the data cannot settle, which was rated major as the cap for an unsettled problem; and the claims file names no type of sums of squares for the mixed ANOVAs.

---

The paper's main human findings hold up in this data: people judge tilted objects to fall at smaller angles than the true critical angle, children more than adults, and their judgements follow the object's centroid. The linear trends across objects match only up to a contrast scale the paper does not state. The model comparisons hold only in part or not at all, with model estimates retrained because the paper's resamples are not deposited, and ResNet-50's fit to human responses (R2 0.79) appears to depend on the correct answer being among its inputs, falling to 0.22 without it. Minor analyses of age, test order and a height check lack their data, and the reaction-time results reproduce in part.

## End of run

21 turns, 2 minutes, $1.22 at API prices, result: success.
