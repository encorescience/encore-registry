# teng-2026 · recorder · run 50750427600

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/teng-2026/; python tools/readme_row.py teng-2026; wc -w attempts/teng-2026-01.yaml claims/teng-2026.yaml transcripts/teng-2026/*
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; echo ===; cat docs/pilot-notes/knierim-2000-02.md | head -3; grep -n -B3 "^| ---" README.md | head; grep -n -B2 -A30 '"nk5z7"\|nk5z7' targets/dandisets.json | head -50
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f6c714e-c0ee-41ef-be06-99ee59617610/tool-results/b934hke39.txt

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

**Agent calls Bash**

```bash
cd  cat attempts/teng-2026-01.yaml
```

```
<persisted-output>
Output too large (57.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f6c714e-c0ee-41ef-be06-99ee59617610/tool-results/budnzdf04.txt

Preview (first 2KB):
schema_version: 3
id: teng-2026-01
datasets:
- archive: osf
  id: nk5z7
  version: "2026-07-04T15:19:47.117830"
  doi: 10.17605/OSF.IO/NK5Z7
  relation: primary
paper: doi:10.1038/s41467-026-76247-3
date: 2026-12-21
entry: teng-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f6c714e-c0ee-41ef-be06-99ee59617610/tool-results/b934hke39.txt"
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
[... 494 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rn "Dataset | Paper\|| Dataset" README.md | head -3; grep -n "nk5z7\|teng" targets/dandisets.json | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), len(d))
items = d if isinstance(d,list) else list(d.values()) if not any(k for k in d if k=='nk5z7') else [d['nk5z7']]
for x in (d if isinstance(d,list) else d.get('dandisets', d.values())):
    if 'nk5z7' in json.dumps(x) or 'teng' in json.dumps(x).lower(): print(json.dumps(x,indent=1))
E
```

```
<class 'dict'> 5
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'));print(list(d.keys()));[print(k, type(v), (len(v) if hasattr(v,'__len__') else v)) for k,v in d.items()]"; grep -n "readme_row\|Reproduced" README.md | head; sed -n 1,40p tools/readme_row.py
```

```
['schema_version', 'generated', 'source', 'counts', 'targets']
schema_version <class 'int'> 1
generated <class 'str'> 25
source <class 'str'> 32
counts <class 'dict'> 5
targets <class 'list'> 374
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f6c714e-c0ee-41ef-be06-99ee59617610/tool-results/budnzdf04.txt"
}
```

```
1	schema_version: 3
2	id: teng-2026-01
3	datasets:
4	- archive: osf
5	  id: nk5z7
6	  version: "2026-07-04T15:19:47.117830"
7	  doi: 10.17605/OSF.IO/NK5Z7
8	  relation: primary
9	paper: doi:10.1038/s41467-026-76247-3
10	date: 2026-12-21
11	entry: teng-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 958 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p claims/teng-2026.yaml; grep -n "^- id:\|^  id:\|central\|figure:\|section:" claims/teng-2026.yaml | head -80
```

```
# Claims for Teng, Wenliang & Zhang (2026), Nature Communications, "Human learning of probability
# distributions is biased toward moderate structural complexity", doi:10.1038/s41467-026-76247-3,
# on OSF:nk5z7.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13547380; main
# text, figure legends, Methods), and the Supplementary Information (41467_2026_76247_MOESM1_ESM.pdf,
# text extracted with PyMuPDF; supplementary sections 1 and 2, legends of Figures S1 to S11, Table
# S1, whose cells come out partly garbled). No PDF of the main article was supplied and no figure
# page could be opened (no renderer was available), so no number below is read from a figure. The
# Reporting Summary and the Peer Review file were not read.
#
# Code read. None. The Code availability statement links the same OSF project as the data
# (doi:10.17605/OSF.IO/NK5Z7); the archive lists it as code/code_release_2026_June8.zip next to
# data/data_for_release_exp1-8.zip. It is one of the dataset's files, which the reader does not
# open, so no detail below is settled by code. The author may read it and settle from it the
# details named as open, citing the file. The Methods say ANOVAs were run with the afex package in
# R, post hoc tests with emmeans (Tukey-corrected), models in PyTorch on GPUs, Nelder-Mead from
# NLopt. Experiment 8 was pre-registered at doi:10.17605/OSF.IO/4SHQD (not read).
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 80,90p claims/teng-2026.yaml; sed -n 564,672p claims/teng-2026.yaml; cd transcripts/teng-2026; cat author-report.md author-revise-1-report.md author-revise-2-report.md author-revise-3-report.md
```

```
#      value; AIC for comparison; protected exceedance probability from group-level Bayesian model
#      selection with -AIC/2 as the score. The deposit holds fitted parameters; readings for the
#      model claims are (a) the deposited fits, (b) a refit by the paper's procedure.
schema_version: 2
paper: doi:10.1038/s41467-026-76247-3
claims:
- id: methods-participants
  statement: The analysed samples are 21, 20, 36 (18 per scale group), 31, 33, 55, 67 and 216
    participants in Experiments 1 to 8.
  source: Methods, Participants, paragraphs 1 and 2; Figure 1, 2, 3 and 4 legends; Results,
    Validation in distribution recognition tasks, paragraphs 2 and 6
- id: fig3d-dee-best-model
  statement: The Distorted Economical Expansion (DEE) model fits the structured density reports of
    Experiments 1 to 3 better than the Chinese restaurant process (CRP) and the non-sequential
    variational Gaussian mixture model, by AIC and protected exceedance probability.
  source: Results, Modeling structure learning as a bounded-rational expansion process, paragraph
    11; Figure 3D
  quote: Model comparisons reveal that the DEE model outperforms notable alternatives ... CRP and
    non-sequential variational-GMM (Fig. 3 D
  criterion: Model fits by detail F (both readings), with the parameters of Table S1. AIC = 2k -
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/teng-2026; cat claims-report.md claims-check-report.md; head -c 4000 verifier-1-report.md; echo; head -c 2500 verifier-2-report.md; echo; cat verifier-3-report.md
```

```
I've written `claims/teng-2026.yaml`. The quote checker passes: 32 claims, 32 quotes, 55 statistical values, 0 problems. Nothing is committed.

**Text read**
- The version of record, from the open-access Europe PMC text (PMC13547380): main text, figure legends and Methods.
- The Supplementary Information PDF, as extracted text: the model, the recognition models, the task instructions and the legends of Figs. S1 to S11. Table S1 comes out partly garbled.
- No PDF of the main article was supplied and no page could be rendered, so no number comes from a figure.
- **Code was not read.** The paper's code is in the same OSF project as the data (`code/code_release_2026_June8.zip`), so it counts as one of the dataset's files. The header says so, and that the author may use it to settle the details left open.

**Claims**
- 32 claims, all with quotes. 18 record statistics, 18 have expected values, and all 32 have a criterion.
- They cover:
  - the participant counts;
  - Experiment 1: density error against a permutation baseline, the error ANOVA, the moment slopes and their order, the 2–3 cluster bias, the effect of sample size on cluster number, the Gaussian post hoc tests, the 3.03 clusters for a single Gaussian, low overlap;
  - Experiment 2: the replication, twin-trial consistency, the 54.1% figure;
  - Experiment 3: over-clustering, no effect of scale on cluster number or on normalized distance, numeric versus visual;
  - modelling: DEE best by AIC and pxp, the 11 CRP variants, r > 0 and β < 1, relative σ0 ≈ 1/3, simulated behaviour, parameter recovery;
  - Experiments 4–8: the 2–3 cluster recognition bias, accuracy rising with samples, the lure tests in Experiments 4 to 7, the recognition-model comparison, the Experiment 8 lure preference, experimental versus control trials, and the bias already in the first trial.
- When a test gives a 95% CI, the expected value is the CI midpoint with the half-width as tolerance. Where the paper gives a spread across participants (suc
[... 139 more lines not kept]
```

**Agent**

Now writing the two files.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/teng-2026-01.md",
 "content": "# teng-2026, Teng et al. 2026\n\nThirty claims reproduced on the dataset, one partially and two not reproduced,\nand none blocked; no claim uses outside data, as the paper's code, model fits\nand simulations are in the deposit's code zip, which the author read as part of\nthe dataset. No outcome rests on an assumption. The first verification round\nagreed with 32 of the 33 outcomes and would have rated\n`fig3efg-dee-reproduces-behavior` not reproduced where the record had partially\nreproduced; the author kept partially reproduced with the disagreement\nrecorded. The second round agreed with the other 32 and held the same view of\nthat claim, which the author then proposed as not reproduced, and a third round\nreviewed that one claim and agreed. It pins the OSF version of 4 July 2026\n(2026-07-04T15:19:47.117830); both files have only version 1. The paper, Teng,\nWenliang and Zhang, \"Human learning of probability distributions is biased\ntoward moderate structural complexity\" (Nature Communications,\ndoi:10.1038/s41467-026-76247-3), has participants report the clusters of a\ndistribution from its samples (Experiments 1 to 3) or recognise it among\noptions (Experiments 4 to 8), and reports that they favour two or three\nclusters, over-cluster a single Gaussian and under-report four clusters, that a\nDistorted Economical Expansion (DEE) model fits the reports better than the\nChinese restaurant process (CRP) and a variational Gaussian mixture and\nreproduces the behaviour, and that in the pre-registered Experiment 8 people\nprefer a lure the DEE model generates. The claims were written from the version\nof record and its Supplementary Information without figures and without the\npaper's code; the author read the code to settle the details left open (the\nearth mover distance, the slopes, the post hoc tests, the twin pairs, the\nExperiment 3 ANOVA design and the overlap measure). Every behavioural claim\nreproduces, many with the paper's statistics: the error reduction against\nshuffled samples is 47.71% (10,000 shuffles, where the paper's code runs 5),\nF(1,20) = 83.21 for sample size equals the code's printed output, a single\nGaussian gets 3.038 clusters, and in Experiment 8 the lure is chosen on 0.6435\nof experimental trials. Three rest on choices the paper does not make: the two\noverlap claims on the claims file's 10% threshold, the Experiment 2 one under\nreading (b) only, and the accuracy slopes of Experiments 4 to 7 on the log2 N\nreadings. The model claims were tested on the deposited fits, simulations and\nrefits, not refitted, as the code's README gives 5 to 15 hours per participant\nand model on an A100 GPU. DEE has the lowest mean delta AIC and the highest pxp\n(1.0000, 0.9970, 0.9997) in Experiments 1 to 3 and is best for recognition in\nExperiments 4 to 7, though Experiment 5 is close (pxp 0.64). Figure S6 is not\nreproduced: in Experiment 3 Distorted Only has a lower mean delta AIC than DEE\n(7.80 against 8.55), and it is significantly better than the CRP in all three\nexperiments at the legend's p < 0.05. The relative prior width is within 0.30\nto 0.37 only in the Experiment 3 SD 100 group, with medians from 0.19 to 0.31,\nand whether the tolerance of 0.033 fits the paper's \"roughly one third\" is asked\nof a reader in `questions/teng-2026.yaml`. The simulated behaviour has the human\nsign in all 7 correlations and the human sample-size direction, but only 20 of\n34 mean comparisons (58.8%) are within 2 SEM of the human mean against the 80%\nrequired, as the simulated SD and skewness slopes are steeper (SD 0.88 to 0.90\nagainst 0.62 to 0.71 in Experiment 1); the outcome rests on that measure, which\nthe claims file chose. Round 1 could not open the code zip from its sandbox,\nfound that Cohen's d differed from the paper's, that two result paragraphs were\ncopies of the section before them and that the cause of the missing trials was\nnot examined; in reply a cell now prints every code passage the notebook relies\non, d computed as the code does gives the paper's 0.74, 0.67 and 0.51, the\nparagraphs were rewritten, and the trial gaps were timed. Round 2 found\nsentences the outputs did not support, among them values called equal to the\npaper's that were only close, which were corrected. The author's session took\nabout 45 minutes (04:40 to 05:22 UTC), and the notebook ran in 87 s at first,\n30 to 40 s of it reading the 757 MB code zip, and 120 s at the end. During\ndevelopment the notebook's part files were deleted before a rebuild, which was\nredone from a merged copy with nothing lost.\n\nThe Data availability statement says the project holds raw data, but the data\nzip holds processed trial tables of the analysed participants only: the\nexcluded participants (Experiment 2 P7, 25 in Experiment 6, 13 in Experiment 7,\n27 in Experiment 8) are absent, so the exclusion rules cannot be checked, and\nthe Experiment 8 comprehension-check trial is not in the table (minor). In\nExperiments 4 to 7, 384 trials of the design are absent from the trial tables\n(134, 148, 59 and 43; up to 37 for one participant) with no note in the\nREADMEs; the response times stop at 4.95 s, and in Experiments 4 and 5 the gaps\nin the fixation onsets show the absent trials were presented and then removed,\nwhile Experiments 6 and 7 keep responses up to 6.9 s and have no onset times\n(minor). The trial tables carry many PsychoPy columns the READMEs do not\ndescribe, and `w_distance` in Experiments 1 and 2 does not equal the distance\nthe paper's code computes (correlation 0.981; minor). The deposited Experiment 3\nfits and simulations include a practice trial per participant and sample size\nthat the behavioural analyses drop. In the code, the permutation test runs 5\nshuffles, which cannot support the paper's p < 0.001; Figure S6 colours bars at\np < 0.01 where its legend says p < 0.05, which changes the colour of Distorted\nOnly in Experiment 2 (p = 0.040); and r is used without the exponential and\nbounded to [0, 10], where Table S1 lists it as fitted in log space. In the\npaper, the Methods exclude Experiment 3 participant P13 from the distance ANOVA\nfor reporting one cluster on every 10-sample trial, but P13 reported two on\nthree of the eight skewed ones, and the exclusion comes from an empty cell in\nthe code's ANOVA; and the code's test of the accuracy slope gives p = 0.0028 in\nExperiment 6, against the paper's p < 0.002 in all of Experiments 4 to 7. No\nquestion is put to the paper's authors.\n\nThe author's points on the protocol: it assumes code lives in a separate\nrepository at a commit, where here it is a file of the dataset, which was\npinned by its version and SHA-256 with no inputs listed; it does not say what\nto do when the code settles a reading the claims file did not list, which was\nadded beside the others as a deviation; `measured` does not fit a single\nexpected value tested per experiment, and Experiment 1's median was recorded;\nrecording the first reading the criterion lists conflicts with the paper's own\nprocedure being the second in `fig1c-slopes-fall-with-moment-order`, and\nreading (a) was recorded with (b) in the notes; its version step does not fit\nOSF's per-file versions; and `entry.py check` needs the OSF version quoted as a\nstring in the attempt record.\n"
}
```

```
File created successfully at: docs/pilot-notes/teng-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/teng-2026-01.md",
 "content": "The paper's behavioural findings hold up in this data: across eight experiments people favour two or three clusters when they estimate or recognise a distribution, and in the pre-registered Experiment 8 they prefer the lure the model generates. On the authors' deposited fits, not refitted, the Distorted Economical Expansion model fits the reports better than the Chinese restaurant process and a variational Gaussian mixture. Its simulated behaviour did not match the human data closely enough, with 58.8% of mean comparisons agreeing against the 80% required, under a measure the paper does not give. The fitted prior width is near one third of the distribution's spread in only one of four data sets. On a supplementary comparison, one Chinese restaurant process variant fits as well as the model.\n"
}
```

```
File created successfully at: summaries/teng-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/teng-2026-01.md; grep -c "—" docs/pilot-notes/teng-2026-01.md summaries/teng-2026-01.md; grep -il "rather" docs/pilot-notes/teng-2026-01.md summaries/teng-2026-01.md; git status --short
```

```
127 summaries/teng-2026-01.md
docs/pilot-notes/teng-2026-01.md:0
summaries/teng-2026-01.md:0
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
?? docs/pilot-notes/teng-2026-01.md
?? scripts
?? summaries/teng-2026-01.md
```

**Agent**

Over 120 words; tightening.

**Agent calls Write**

```json
{
 "file_path": "summaries/teng-2026-01.md",
 "content": "The paper's behavioural findings hold up in this data: across eight experiments people favour two or three clusters when estimating or recognising a distribution, and in the pre-registered Experiment 8 they prefer the model's lure. On the authors' deposited fits, not refitted, the Distorted Economical Expansion model fits better than the Chinese restaurant process and a variational Gaussian mixture. Its simulated behaviour did not match the human data closely enough, with 58.8% of mean comparisons agreeing against the 80% required, a measure the paper does not give. The fitted prior width is near one third of the distribution's spread in only one of four data sets. In a supplementary comparison, one Chinese restaurant process variant fits as well as the model.\n"
}
```

```
The file summaries/teng-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/teng-2026-01.md
```

```
121 summaries/teng-2026-01.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/teng-2026-01.md",
 "old_string": "Its simulated behaviour did not match the human data closely enough, with 58.8% of mean comparisons agreeing against the 80% required, a measure the paper does not give.",
 "new_string": "Its simulated behaviour did not match the human data closely enough: 58.8% of mean comparisons agree against the 80% required, a measure the paper does not give."
}
```

```
The file summaries/teng-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/teng-2026-01.md",
 "old_string": "In a supplementary comparison, one Chinese restaurant process variant fits as well as the model.",
 "new_string": "In a supplementary comparison, one process variant fits as well as the model."
}
```

```
The file summaries/teng-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/teng-2026-01.md",
 "old_string": "one process variant fits",
 "new_string": "one variant of that restaurant process fits"
}
```

```
The file summaries/teng-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/teng-2026-01.md; cat summaries/teng-2026-01.md
```

```
121 summaries/teng-2026-01.md
The paper's behavioural findings hold up in this data: across eight experiments people favour two or three clusters when estimating or recognising a distribution, and in the pre-registered Experiment 8 they prefer the model's lure. On the authors' deposited fits, not refitted, the Distorted Economical Expansion model fits better than the Chinese restaurant process and a variational Gaussian mixture. Its simulated behaviour did not match the human data closely enough: 58.8% of mean comparisons agree against the 80% required, a measure the paper does not give. The fitted prior width is near one third of the distribution's spread in only one of four data sets. In a supplementary comparison, one variant of that restaurant process fits as well as the model.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/teng-2026-01.md",
 "old_string": "The paper's behavioural findings hold up in this data: across eight experiments people favour",
 "new_string": "The behavioural findings hold up here: across eight experiments people favour"
}
```

```
The file summaries/teng-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/teng-2026-01.md
```

```
118 summaries/teng-2026-01.md
```

**Agent**

I wrote two new files, `docs/pilot-notes/teng-2026-01.md` and `summaries/teng-2026-01.md`. Nothing else changed, and nothing is committed. The OSF dataset has no entry in `targets/dandisets.json`, so there is no `catalystneuro` field, and the second paragraph does not open with the CatalystNeuro sentence. The summary is 118 words.

**Notes (`docs/pilot-notes/teng-2026-01.md`):**

# teng-2026, Teng et al. 2026

Thirty claims reproduced on the dataset, one partially and two not reproduced, and none blocked; no claim uses outside data, as the paper's code, model fits and simulations are in the deposit's code zip, which the author read as part of the dataset. No outcome rests on an assumption. The first verification round agreed with 32 of the 33 outcomes and would have rated `fig3efg-dee-reproduces-behavior` not reproduced where the record had partially reproduced; the author kept partially reproduced with the disagreement recorded. The second round agreed with the other 32 and held the same view of that claim, which the author then proposed as not reproduced, and a third round reviewed that one claim and agreed. It pins the OSF version of 4 July 2026 (2026-07-04T15:19:47.117830); both files have only version 1. The paper, Teng, Wenliang and Zhang, "Human learning of probability distributions is biased toward moderate structural complexity" (Nature Communications, doi:10.1038/s41467-026-76247-3), has participants report the clusters of a distribution from its samples (Experiments 1 to 3) or recognise it among options (Experiments 4 to 8), and reports that they favour two or three clusters, over-cluster a single Gaussian and under-report four clusters, that a Distorted Economical Expansion (DEE) model fits the reports better than the Chinese restaurant process (CRP) and a variational Gaussian mixture and reproduces the behaviour, and that in the pre-registered Experiment 8 people prefer a lure the DEE model generates. The claims were written from the version of record and its Supplementary Information without figures and without the paper's code; the author read the code to settle the details left open (the earth mover distance, the slopes, the post hoc tests, the twin pairs, the Experiment 3 ANOVA design and the overlap measure). Every behavioural claim reproduces, many with the paper's statistics: the error reduction against shuffled samples is 47.71% (10,000 shuffles, where the paper's code runs 5), F(1,20) = 83.21 for sample size equals the code's printed output, a single Gaussian gets 3.038 clusters, and in Experiment 8 the lure is chosen on 0.6435 of experimental trials. Three rest on choices the paper does not make: the two overlap claims on the claims file's 10% threshold, the Experiment 2 one under reading (b) only, and the accuracy slopes of Experiments 4 to 7 on the log2 N readings. The model claims were tested on the deposited fits, simulations and refits, not refitted, as the code's README gives 5 to 15 hours per participant and model on an A100 GPU. DEE has the lowest mean delta AIC and the highest pxp (1.0000, 0.9970, 0.9997) in Experiments 1 to 3 and is best for recognition in Experiments 4 to 7, though Experiment 5 is close (pxp 0.64). Figure S6 is not reproduced: in Experiment 3 Distorted Only has a lower mean delta AIC than DEE (7.80 against 8.55), and it is significantly better than the CRP in all three experiments at the legend's p < 0.05. The relative prior width is within 0.30 to 0.37 only in the Experiment 3 SD 100 group, with medians from 0.19 to 0.31, and whether the tolerance of 0.033 fits the paper's "roughly one third" is asked of a reader in `questions/teng-2026.yaml`. The simulated behaviour has the human sign in all 7 correlations and the human sample-size direction, but only 20 of 34 mean comparisons (58.8%) are within 2 SEM of the human mean against the 80% required, as the simulated SD and skewness slopes are steeper (SD 0.88 to 0.90 against 0.62 to 0.71 in Experiment 1); the outcome rests on that measure, which the claims file chose. Round 1 could not open the code zip from its sandbox, found that Cohen's d differed from the paper's, that two result paragraphs were copies of the section before them and that the cause of the missing trials was not examined; in reply a cell now prints every code passage the notebook relies on, d computed as the code does gives the paper's 0.74, 0.67 and 0.51, the paragraphs were rewritten, and the trial gaps were timed. Round 2 found sentences the outputs did not support, among them values called equal to the paper's that were only close, which were corrected. The author's session took about 45 minutes (04:40 to 05:22 UTC), and the notebook ran in 87 s at first, 30 to 40 s of it reading the 757 MB code zip, and 120 s at the end. During development the notebook's part files were deleted before a rebuild, which was redone from a merged copy with nothing lost.

The Data availability statement says the project holds raw data, but the data zip holds processed trial tables of the analysed participants only: the excluded participants (Experiment 2 P7, 25 in Experiment 6, 13 in Experiment 7, 27 in Experiment 8) are absent, so the exclusion rules cannot be checked, and the Experiment 8 comprehension-check trial is not in the table (minor). In Experiments 4 to 7, 384 trials of the design are absent from the trial tables (134, 148, 59 and 43; up to 37 for one participant) with no note in the READMEs; the response times stop at 4.95 s, and in Experiments 4 and 5 the gaps in the fixation onsets show the absent trials were presented and then removed, while Experiments 6 and 7 keep responses up to 6.9 s and have no onset times (minor). The trial tables carry many PsychoPy columns the READMEs do not describe, and `w_distance` in Experiments 1 and 2 does not equal the distance the paper's code computes (correlation 0.981; minor). The deposited Experiment 3 fits and simulations include a practice trial per participant and sample size that the behavioural analyses drop. In the code, the permutation test runs 5 shuffles, which cannot support the paper's p < 0.001; Figure S6 colours bars at p < 0.01 where its legend says p < 0.05, which changes the colour of Distorted Only in Experiment 2 (p = 0.040); and r is used without the exponential and bounded to [0, 10], where Table S1 lists it as fitted in log space. In the paper, the Methods exclude Experiment 3 participant P13 from the distance ANOVA for reporting one cluster on every 10-sample trial, but P13 reported two on three of the eight skewed ones, and the exclusion comes from an empty cell in the code's ANOVA; and the code's test of the accuracy slope gives p = 0.0028 in Experiment 6, against the paper's p < 0.002 in all of Experiments 4 to 7. No question is put to the paper's authors.

The author's points on the protocol: it assumes code lives in a separate repository at a commit, where here it is a file of the dataset, which was pinned by its version and SHA-256 with no inputs listed; it does not say what to do when the code settles a reading the claims file did not list, which was added beside the others as a deviation; `measured` does not fit a single expected value tested per experiment, and Experiment 1's median was recorded; recording the first reading the criterion lists conflicts with the paper's own procedure being the second in `fig1c-slopes-fall-with-moment-order`, and reading (a) was recorded with (b) in the notes; its version step does not fit OSF's per-file versions; and `entry.py check` needs the OSF version quoted as a string in the attempt record.

**Summary (`summaries/teng-2026-01.md`):**

The behavioural findings hold up here: across eight experiments people favour two or three clusters when estimating or recognising a distribution, and in the pre-registered Experiment 8 they prefer the model's lure. On the authors' deposited fits, not refitted, the Distorted Economical Expansion model fits better than the Chinese restaurant process and a variational Gaussian mixture. Its simulated behaviour did not match the human data closely enough: 58.8% of mean comparisons agree against the 80% required, a measure the paper does not give. The fitted prior width is near one third of the distribution's spread in only one of four data sets. In a supplementary comparison, one variant of that restaurant process fits as well as the model.

## End of run

22 turns, 2 minutes, $1.16 at API prices, result: success.
