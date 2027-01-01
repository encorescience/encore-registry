# singh-2018 · verifier-2 · run 53027755743

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | grep -v '^./\.' | xargs ls -la; cat round-1-report.md
```

```
-rw-r--r-- 1 runner runner   11984 Dec 31 20:28 ./README.md
-rw-r--r-- 1 runner runner   52345 Dec 31 20:43 ./paper/10.1016-j.neuropsychologia.2018.05.020.txt
-rw-r--r-- 1 runner runner 1656752 Dec 31 20:28 ./reproduce_singh_2018.ipynb
-rw-r--r-- 1 runner runner   14558 Dec 31 20:28 ./round-1-report.md
-rw-r--r-- 1 runner runner   24462 Dec 31 20:28 ./simon.py
-rw-r--r-- 1 runner runner  121127 Dec 31 20:28 ./singh-2018-01.yaml
-rw-r--r-- 1 runner runner   72817 Dec 31 20:28 ./singh-2018.yaml
-rw-r--r-- 1 runner runner    9433 Dec 31 20:28 ./stats_simon.py
-rw-r--r-- 1 runner runner    9435 Dec 31 20:28 ./study.py
-rw-r--r-- 1 runner runner   32259 Dec 31 20:28 ./variant_script_epochs.ipynb
## A. Outcomes

The claims file has 55 claims, and the notebook tests all of them. My outcomes are 43 reproduced, 8 partially_reproduced, 4 not_reproduced and 0 blocked.

"Adopted" means the reading `veog, fill, tsv`. For post-error claims it also means reading (a), the previous kept response.

| Claim | Outcome | Reason |
|---|---|---|
| link-rest-participants | reproduced | All 50 of 50 participants match, and group, sex, age and medication order all agree (cell 20). |
| table1-groups-matched | reproduced | All five measures have p ≥ 0.41 and the means match Table 1 (cell 23). |
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat singh-2018-01.yaml | head -c 62000
```

**Agent calls Bash**

```bash
cd  cat singh-2018-01.yaml | tail -c +62001
```

```
<persisted-output>
Output too large (60.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/770dd252-6918-4f0c-a640-5ffd6ab8647c/tool-results/bmkaaoum1.txt

Preview (first 2KB):
schema_version: 3
id: singh-2018-01
datasets:
- archive: openneuro
  id: ds003509
  version: 1.1.0
  doi: 10.18112/openneuro.ds003509.v1.1.0
  relation: primary
paper: doi:10.1016/j.neuropsychologia.2018.05.020
date: 2026-12-31
entry: singh-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

```
<persisted-output>
Output too large (57.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/770dd252-6918-4f0c-a640-5ffd6ab8647c/tool-results/b39i7dgw1.txt

Preview (first 2KB):
9, p = 0.088. Question for the authors. Which trial counts as the
    one before, and why is the value of participant 827 the group mean in the script of Figure 6 and -2.21
    dB in the deposited sheet?
  deviations:
  - Blink components are chosen by the two automatic rules of APPLE_PDDys_CC.m, correlation with the VEOG
    or with a frontopolar map, as the authors' hand-made list refers to their own ICA. When the two differ
    the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones
    to the authors' own per person, although the VEOG channel is a poor record of the eyes.
  - Participant 824 has no usable ON recording (electrode Cz). Both readings of the criterion are run;
    when they differ the group mean is assumed, as in the POWER_ROI_Statistics scripts. In maps and electrode
    tests the participant is left out, as the scripts leave missing values there.
  - The sources disagree on which session of participant 820 was ON. Both are run; when they differ participants.tsv
    is assumed, the only session table that also gives the 14 patients ON first of the Methods. The authors'
    own values fit the other order better for the cue and the response, and the sources split for errors.
  - FASTER and the kurtosis rule are written in Python from their published descriptions, and the ICA
    is Picard in place of runica.
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; python3 - <<'E'
import json
for f in ['reproduce_singh_2018.ipynb','variant_script_epochs.ipynb']:
    nb=json.load(open(f)); o=open('/tmp/claude/'+f+'.txt','w') if __import__('os').path.isdir('/tmp/claude') else open(f+'.txt','w')
    for i,c in enumerate(nb['cells']):
        o.write(f"\n##### CELL {i} {c['cell_type']}\n{''.join(c['source'])}\n")
        for x in c.get('outputs',[]):
            t=x.get('text') or x.get('data',{}).get('text/plain') or x.get('traceback') or ''
            o.write('--- OUT\n'+''.join(t)+'\n')
    print(o.name, o.tell())
E
```

```
# Singh, Richardson, Narayanan & Cavanagh (2018) from OpenNeuro ds003509

Tests the findings of [Singh et al. (2018)](https://doi.org/10.1016/j.neuropsychologia.2018.05.020) on
[ds003509](https://openneuro.org/datasets/ds003509/versions/1.1.0), version 1.1.0: EEG of 28 patients with
Parkinson's disease, ON and OFF medication, and 28 controls in a Simon conflict task. Resting EEG (50 of the 56
people) and demographics come from [ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), version
1.1.0.

| Claim | Statement | Outcome |
|---|---|---|
| `link-rest-participants` | The participants of ds003490, which holds resting EEG and a table of demographics, are those of ds003509 with the same Original_ID. | Reproduced |
| `table1-groups-matched` | PD patients and controls did not differ in age, years of education, parents' education, MMSE or premorbid intelligence (NAART). | Reproduced |
| `table1-bdi-higher-in-pd` | Depression scores (BDI) were higher in PD patients than in controls (7.7 against 4.9), the only measure of Table 1 on which the groups differed. | Reproduced |
| `fig1b-rt-conflict` | Responses were slower on incongruent than on congruent trials in both groups, a main effect of conflict on reaction time. | Reproduced |
| `fig1b-rt-no-group-effect` | Reaction times did not differ between PD and controls, and the slowing on incongruent trials did not interact with group. | Reproduced |
| `fig1c-error-rates-similar` | Error rates were similar in controls and PD (5.6 ± 0.5% against 6.3 ± 0.8%). | Reproduced |
| `fig1d-post-error-slowing` | Both groups responded more slowly on correct trials after an error than on correct trials after a correct response. | Reproduced |
| `fig1d-post-error-no-group-effect` | Post-error slowing did not differ between PD and controls, and there was no group effect on these reaction times. | Reproduced |
| `rt-no-prior-congruency-effect` | The congruency of the previous trial had no effect on the reaction time of the curr
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat singh-2018.yaml
```

```
<persisted-output>
Output too large (71.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/770dd252-6918-4f0c-a640-5ffd6ab8647c/tool-results/bzm0lxwk0.txt

Preview (first 2KB):
# Claims for Singh, Richardson, Narayanan & Cavanagh (2018), Neuropsychologia,
# doi:10.1016/j.neuropsychologia.2018.05.020, "Mid-frontal theta activity is diminished during
# cognitive control in Parkinson's disease". Data in OPENNEURO:ds003509.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and README
# on the archive were read.
#
# Text read: the full text as served by PubMed Central (PMC6524769, JATS flattened), with the
# Methods, Table 1 and all figure legends. No PDF or figure image was supplied, so numbers printed
# only inside figures (the ANOVA results in Figures 7 and 8, the panels of Figure 9) are not given.
# The supplement was not supplied. It holds Table S1 (medication doses), Figure S1 (inter-trial phase
# consistency) and Figure S2 (variants of the classification). The main findings rest on the main
# text; only figs1-itpc-reduced-to-responses and figs2-classification-robust point to it.
#
# Code read: the scripts of PRED+CT accession d005, which the paper names (predictsite.com, link
# http://bit.ly/2FauZTt to a shared folder "PD Conflict Task", no version or commit). Read, from
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 30000 singh-2018-01.yaml
```

```
schema_version: 3
id: singh-2018-01
datasets:
- archive: openneuro
  id: ds003509
  version: 1.1.0
  doi: 10.18112/openneuro.ds003509.v1.1.0
  relation: primary
paper: doi:10.1016/j.neuropsychologia.2018.05.020
date: 2026-12-31
entry: singh-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +30001 singh-2018-01.yaml | head -c 30000
```

```
over participants, as in Run_Thresh_2D.m, and over the first
    50 maps only?
  deviations:
  - Blink components are chosen by the two automatic rules of APPLE_PDDys_CC.m, correlation with the VEOG
    or with a frontopolar map, as the authors' hand-made list refers to their own ICA. When the two differ
    the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones
    to the authors' own per person, although the VEOG channel is a poor record of the eyes.
  - Participant 824 has no usable ON recording (electrode Cz). Both readings of the criterion are run;
    when they differ the group mean is assumed, as in the POWER_ROI_Statistics scripts. In maps and electrode
    tests the participant is left out, as the scripts leave missing values there.
  - The sources disagree on which session of participant 820 was ON. Both are run; when they differ participants.tsv
    is assumed, the only session table that also gives the 14 patients ON first of the Methods. The authors'
    own values fit the other order better for the cue and the response, and the sources split for errors.
  - FASTER and the kurtosis rule are written in Python from their published descriptions, and the ICA
    is Picard in place of runica.
  - Conditions are swapped within participants for the paired tests, the exchange such a test allows.
    The other reading, Run_Thresh_2D.m, shuffles labels over the first 50 of the 56 maps. When they differ
    the swap is assumed, as it is the only one that keeps the pairs together and the first the criterion
    names.
  assumed: true
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +60001 singh-2018-01.yaml | head -c 30000
```

```
icipant 824 has no usable ON recording (electrode Cz). Both readings of the criterion are run;
    when they differ the group mean is assumed, as in the POWER_ROI_Statistics scripts. In maps and electrode
    tests the participant is left out, as the scripts leave missing values there.
  - The sources disagree on which session of participant 820 was ON. Both are run; when they differ participants.tsv
    is assumed, the only session table that also gives the 14 patients ON first of the Methods. The authors'
    own values fit the other order better for the cue and the response, and the sources split for errors.
  - FASTER and the kurtosis rule are written in Python from their published descriptions, and the ICA
    is Picard in place of runica.
  - Participant 827 has no usable trial after an error ON medication and is filled in with the group mean,
    as in the scripts.
  - The trial before is read as (a) the previous response among kept epochs (Step2_CC_PostCorrectError_Process.m)
    and (b) the trial shown just before. When they differ (a), the authors' code, is assumed.
  - The paper gives no measure for the words of this claim. The readings are the claims file's, and the
    outcome rests on them.
  assumed: true
- claim: fig6g-post-error-theta-disease-duration
  outcome: not_reproduced
  notebook: reproduce_singh_2018.ipynb
  output: claim:fig6g-post-error-theta-disease-duration
  measured:
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +90001 singh-2018-01.yaml | head -c 32000
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/770dd252-6918-4f0c-a640-5ffd6ab8647c/tool-results/b0xb34vdp.txt

Preview (first 2KB):
 the two automatic rules of APPLE_PDDys_CC.m, correlation with the VEOG
    or with a frontopolar map, as the authors' hand-made list refers to their own ICA. When the two differ
    the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones
    to the authors' own per person, although the VEOG channel is a poor record of the eyes.
  seed_sensitive: true
- claim: figs2-classification-robust
  outcome: partially_reproduced
  notebook: reproduce_singh_2018.ipynb
  output: claim:figs2-classification-robust
  notes: Six of the seven variants keep the mean of the two accuracies within 10% of the main 69.2% (64.1
    to 74.3%). LASSO does not (61.8%). The 10-fold variant holds out 2 of 25 people, 8%; holding out 3,
    12%, gives 65.3%, also within 10%. Under four of five seeds the count is the same, and under one all
    seven meet it. LASSO reaches a mean within 10% only under one of the five seeds. Every patient's matched
    control has resting data, so the matched variant was run.
  deviations:
  - Blink components are chosen by the two automatic rules of APPLE_PDDys_CC.m, correlation with the VEOG
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +92001 singh-2018-01.yaml | head -c 15000
```

```
other order better for the cue and the response, and the sources split for errors.
  - FASTER and the kurtosis rule are written in Python from their published descriptions, and the ICA
    is Picard in place of runica.
  - Participant 827 has no usable trial after an error ON medication and is filled in with the group mean,
    as in the scripts.
  - The trial before is read as (a) the previous response among kept epochs (Step2_CC_PostCorrectError_Process.m)
    and (b) the trial shown just before. When they differ (a), the authors' code, is assumed.
  - 25 patients and 25 controls, where the paper has 28 and 28. The resting recordings of 801, 802, 803,
    894, 908 and 8010 are not public.
  - The paper gives no measure for the words of this claim. The readings are the claims file's, and the
    outcome rests on them.
  assumed: true
  seed_sensitive: true
findings:
- kind: metadata_insufficient
  statement: The ON recording of participant 824 (sub-026, ses-02) has an unusable Cz for the first 92
    of its trials. The median SD within one second is 404 uV, against 2.6 uV in the participant's other
    session, and it settles afterwards. Cz is the electrode of the paper's analyses. The authors' scripts
    call the session bad, and nothing in the dataset's metadata does.
  severity: major
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +107001 singh-2018-01.yaml
```

```
icantly (p = 0.10, and 0.093 with the script's windows), which
      the notes now say.
  - claim: fig3c-cue-erp-no-effects
    agrees: true
    outcome: reproduced
    reason: p=0.31, 0.18 and 0.76, 8 of 8 readings (cell 57).
    response: No change of outcome.
  - claim: fig3f-cue-theta-alpha-attenuated
    agrees: true
    outcome: reproduced
    reason: One cluster (p=0.021) covers both theta and alpha, in all readings and seeds (cell 59).
    response: No change of outcome.
  - claim: fig3gh-cue-conflict-theta-both-groups
    agrees: true
    outcome: reproduced
    reason: Both groups have a significant theta cluster under both permutation schemes (cell 61).
    response: No change of outcome.
  - claim: fig3j-cue-conflict-theta
    agrees: true
    outcome: reproduced
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 29000 singh-2018.yaml
```

```
# Claims for Singh, Richardson, Narayanan & Cavanagh (2018), Neuropsychologia,
# doi:10.1016/j.neuropsychologia.2018.05.020, "Mid-frontal theta activity is diminished during
# cognitive control in Parkinson's disease". Data in OPENNEURO:ds003509.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and README
# on the archive were read.
#
# Text read: the full text as served by PubMed Central (PMC6524769, JATS flattened), with the
# Methods, Table 1 and all figure legends. No PDF or figure image was supplied, so numbers printed
# only inside figures (the ANOVA results in Figures 7 and 8, the panels of Figure 9) are not given.
# The supplement was not supplied. It holds Table S1 (medication doses), Figure S1 (inter-trial phase
# consistency) and Figure S2 (variants of the classification). The main findings rest on the main
# text; only figs1-itpc-reduced-to-responses and figs2-classification-robust point to it.
#
# Code read: the scripts of PRED+CT accession d005, which the paper names (predictsite.com, link
# http://bit.ly/2FauZTt to a shared folder "PD Conflict Task", no version or commit). Read, from
# "Scripts used in manuscript", the .m files, all dated 2018-03-05: Step1_CC_PreProcess_TASK,
# Step1_PreProcess_REST, APPLE_PDDys_CC, the Step2_CC_* scripts, Figure2 to Figure6, FigureS1_CTL_OFF
# (Figure 7 of the paper), FigureS2_ON_OFF (Figure 8), FigureS3_ITPC (Figure S1),
# POWER_ROI_Statistics_Fig3to6, _FigS1 and _FigS2, Figures3_6_ALL_ERPs_Amplitude_Statistics, anova_rm,
[... 457 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +29001 singh-2018.yaml | head -c 29000
```

```
ect of group.
  source: Results, Cue-related EEG activity; Figure 3J
  quote: The tf-ROI cue-related activity was attenuated on both congruent and incongruent trials for PD
    patients
  statistics:
  - test: ANOVA, main effect of group
    statistic: F(1, 54) = 3.8, partial eta squared 0.5
    p: 0.05
    n: 28 PD and 28 controls
  criterion: The ANOVA of fig3j-cue-conflict-theta. Reproduced when the main effect of group has p at
    most 0.05 by the rule of the header and the mean of PD is below that of controls for congruent and for
    incongruent trials; not reproduced when the effect is not found. The printed F gives a p of about
    0.056, so an F close to 3.8 with p just above 0.055 is to be described as such in the notes.
  depends_on:
  - fig3j-cue-conflict-theta
- id: fig3ij-cue-conflict-no-interaction
  statement: Conflict-related theta after the cue did not differ between PD and controls.
  source: Results, Cue-related EEG activity; Figure 3I and 3J
  quote: we did not find differences in mid-frontal theta activity specific to cue-related conflict in PD
  criterion: >-
[... 480 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +58001 singh-2018.yaml
```

```
he
    effect. The readings are (a) the medication by condition interaction, with post-error minus
    post-correct lower ON; (b) the main effect of medication, with ON lower; (c) a two-tailed test of ON
    against OFF on post-error minus post-correct theta, paired. Reproduced when one of them has p < 0.05 in
    that direction; not reproduced when none does.
  depends_on:
  - fig6e-post-error-theta
  - fig8abc-no-medication-effect
- id: off-no-correlation-disease-duration
  statement: The correlation between post-error theta and disease duration was not present OFF medication.
  source: Results, Boundary Conditions
  quote: The correlation between post-error theta and disease duration did not hold OFF medication
  criterion: A claim of absence, judged on the correlation of fig6g-post-error-theta-disease-duration with
    the PD patients' OFF sessions, two-tailed at 0.05. Reproduced when p > 0.05; not reproduced when
    p < 0.05. Rho is given either way. Both readings for participant 824 in fig3j-cue-conflict-theta are
    run; when they disagree, (a), that of the scripts, is adopted.
  depends_on:
  - fig6g-post-error-theta-disease-duration
- id: no-correlation-updrs
  statement: The theta measures did not correlate with UPDRS motor scores or other symptom variables.
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude; python3 - <<'E'
import re
t=open('reproduce_singh_2018.ipynb.txt').read()
for c in re.split(r'\n(?=##### CELL )',t): print(c.split('\n')[0] if c.strip() else '', len(c), end=' | ')
E
```

```
/bin/bash: line 1: cd: /tmp/claude: No such file or directory
 0 | ##### CELL 0 markdown 5561 | ##### CELL 1 markdown 2023 | ##### CELL 2 code 1760 | ##### CELL 3 markdown 177 | ##### CELL 4 code 1108 | ##### CELL 5 code 2206 | ##### CELL 6 code 1147 | ##### CELL 7 code 1060 | ##### CELL 8 code 1237 | ##### CELL 9 code 522 | ##### CELL 10 code 741 | ##### CELL 11 code 1899 | ##### CELL 12 markdown 183 | ##### CELL 13 code 829 | ##### CELL 14 markdown 37 | ##### CELL 15 code 17048 | ##### CELL 16 markdown 811 | ##### CELL 17 code 11639 | ##### CELL 18 code 2270 | ##### CELL 19 code 1323 | ##### CELL 20 code 4189 | ##### CELL 21 markdown 670 | ##### CELL 22 code 3737 | ##### CELL 23 markdown 535 | ##### CELL 24 markdown 78 | ##### CELL 25 markdown 282 | ##### CELL 26 code 1906 | ##### CELL 27 markdown 405 | ##### CELL 28 markdown 48 | ##### CELL 29 markdown 339 | ##### CELL 30 code 1959 | ##### CELL 31 markdown 338 | ##### CELL 32 markdown 260 | ##### CELL 33 code 548 | ##### CELL 34 markdown 154 | ##### CELL 35 markdown 179 | ##### CELL 36 markdown 357 | ##### CELL 37 code 2655 | ##### CELL 38 markdown 370 | ##### CELL 39 markdown 278 | ##### CELL 40 code 1710 | ##### CELL 41 markdown 178 | ##### CELL 42 markdown 271 | ##### CELL 43 code 2637 | ##### CELL 44 markdown 400 | ##### CELL 45 markdown 288 | ##### CELL 46 code 3326 | ##### CELL 47 markdown 236 | ##### CELL 48 markdown 340 | ##### CELL 49 code 1669 | ##### CELL 50 markdown 207 | ##### CELL 51 markdown 313 | ##### CELL 52 code 4533 | ##### CELL 53 markdown 518 | ##### CELL 54 code 1341 | ##### CELL 55 code 2244 | ##### CELL 56 markdown 255 | ##### CELL 57 markdown 62 | ##### CELL 58 markdown 253 | ##### CELL 59 code 2570 | ##### CELL 60 markdown 285 | ##### CELL 61 markdown 292 | ##### CELL 62 code 2435 | ##### CELL 63 markdown 533 | ##### CELL 64 markdown 268 | ##### CELL 65 code 3413 | ##### CELL 66 markdown 306 | ##### CELL 67 markdown 322 | ##### CELL 68 code 2742 | ##### CELL 69 markdown 432 | ##### CELL
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; head -c 29500 $F
```

```
##### CELL 0 markdown
# Reproducing Singh et al. (2018) from OpenNeuro ds003509

**Paper.** Singh A, Richardson SP, Narayanan N, Cavanagh JF (2018). Mid-frontal theta activity is diminished during
cognitive control in Parkinson's disease. *Neuropsychologia*.
[doi:10.1016/j.neuropsychologia.2018.05.020](https://doi.org/10.1016/j.neuropsychologia.2018.05.020). The claims file was
written from the full text in PubMed Central (PMC6524769) and the authors' scripts; the supplement was not available.

**Dataset.** [ds003509](https://openneuro.org/datasets/ds003509/versions/1.1.0), version 1.1.0
(10.18112/openneuro.ds003509.v1.1.0): EEG of 28 patients with Parkinson's disease (PD), each with one session ON and one
OFF medication, and 28 controls, during a Simon conflict task. The paper cites no OpenNeuro version, so the most recent
one is used. The only earlier version, 1.0.0, has the same files except `dataset_description.json` and `CHANGES`, by the
archive's checksums.

**Second dataset.** [ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), version 1.1.0
(10.18112/openneuro.ds003490.v1.1.0), from the same laboratory, also the most recent. It holds the resting EEG of 50 of
the 56 participants, under the same original numbers, and a table with the demographics of all 56. The resting claims,
Table 1 and the classifiers that use resting alpha need it. The link claim checks that the people are the same.

**How to read the outcomes.** Each claim is tested by the criterion of `claims/singh-2018.yaml`, quoted in part here. The
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +29501 $F | head -c 29500
```

```
2.0 354.0         1.0        1.0    True    0.40      26.0      8.5        1.2
sub-023 ses-02  821   OFF       4     384      320     44    20   246.0   798.0     2.0 379.0         1.0        1.0    True    0.44      39.0      7.0        1.3
sub-024 ses-01  822    ON       4     383      320     20    43   354.0   790.0     1.0 378.0         1.0        1.0    True    0.09      19.0      5.6       -0.3
sub-024 ses-02  822   OFF       4     361      320     22    19   354.0   800.0     3.0 351.0         1.0        1.0    True    0.19      16.0      3.4       -1.0
sub-025 ses-01  823   OFF       4     379      320     24    35   248.0   796.0     4.0 373.0         1.0        1.0    True    0.47      23.0      5.1       -0.2
sub-025 ses-02  823    ON       4     352      320     27     5   304.0   800.0     2.0 350.0         2.0        1.0   False    0.10      25.0      4.6        0.0
sub-026 ses-01  824   OFF       4     394      320     19    55   274.0   800.0     1.0 380.0         1.0        1.0    True    0.26      15.0      4.9       -0.5
sub-026 ses-02  824    ON       4     400      320     16    64   308.0   798.0     NaN   NaN         NaN        NaN     NaN     NaN       NaN      NaN        NaN
sub-027 ses-01  825    ON       4     411      320     37    54   316.0   800.0     3.0 409.0         1.0        1.0    True    0.23      33.0      0.4        0.6
sub-027 ses-02  825   OFF       4     409      320     38    51   368.0   796.0     2.0 405.0         2.0        1.0   False    0.24      30.0      1.5        0.4
sub-028 ses-01  826    ON       4     361      320     10    31   346.0   790.0     1.0 354.0         1.0        1.0    True    0.78      10.0      3.5        1.3
sub-028 ses-02  826   OFF       4     353      320     13    20   334.0   798.0     2.0 338.0         1.0        1.0    True    0.19      11.0      2.8        0.2
sub-029 ses-01  827   OFF       4     343      320     16     7   306.0   798.0     2.0 328.0         1.0        1.0    True    
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +59001 $F | head -c 29500
```

```
dy.ids(s)].values)]} for s in ("CTL", "ON", "OFF")})
hand = Y.read_xlsx(files, code_dir + "CC_ICAs.xlsx", header=None); hand = {int(i): [str(v) for v in q if str(v) != "nan"] for i, *q in hand.values}
rows = []
for s in ("CTL", "ON", "OFF"):
    for i in study.ids(s):
        o = study.record(i, s, Reading(p820="script"))
        if o is None or o["info"]["same"]: continue
        d = {k: np.sqrt(np.mean([(Y.db_map(o[k], x)[S.THETA][:, Y.window(x)].mean() - AUTH[c][s].loc[i].values[j]) ** 2 for c in sheets3 for j, x in enumerate(CONTRASTS[c])])) for k in ("veog", "template")}
        rows.append((s, i, len(o["info"]["ic_veog"]), len(o["info"]["ic_template"]), round(o["info"]["blink"]["veog"]["r_map"], 2), round(d["veog"], 2), round(d["template"], 2), " | ".join(hand[i])))
print("Recordings where the rules differ: components removed, distance from the authors' values in dB, and the components on the authors' own list (one entry per session):")
print(pd.DataFrame(rows, columns=["state", "id", "n veog", "n template", "r map veog", "dB veog", "dB template", "authors' list"]).to_string(index=False))
--- OUT
Region theta here against the authors', r and root mean square difference in dB:

--- OUT
  cue       {'CTL': {'veog': '0.988, 0.19', 'template': '0.872, 0.71'}, 'ON': {'veog': '0.995, 0.14', 'template': '0.996, 0.13'}, 'OFF': {'veog': '0.996, 0.10', 'template': '0.995, 0.10'}}
  response  {'CTL': {'veog': '0.989, 0.20', 'template': '0.952, 0.43'}, 'ON': {'veog': '0.995, 0.14', 'template': '0.996, 0.13'}, 'OFF': {'veog': '0.995, 0.12', 'template': '0.995, 0.12'}}
  error     {'CTL': {'veog': '0.979, 0.29', 'template': '0.914, 0.63'}, 'ON': {'veog': '0.984, 0.32', 'template': '0.984, 0.32'}, 'OFF': {'veog': '0.990, 0.21', 'template': '0.991, 0.21'}}

--- OUT
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +88501 $F | head -c 29500
```

```
up F=0.20 p=0.6599   prior incongruent minus congruent 8.9 ms, conflict effect after congruent 63.7, after incongruent 2.4 ms

--- OUT
median all     previous correct prior F=14.90 p=0.0003  prior_x_group F=0.37 p=0.5467  prior_x_current F=173.57 p=0.0000  prior_x_current_x_group F=0.12 p=0.7349   prior incongruent minus congruent 9.7 ms, conflict effect after congruent 64.1, after incongruent -0.8 ms
-> over readings: {'partially_reproduced': 16} ; F below 1 for both interactions with group in 15 of 16
-> partially_reproduced


##### CELL 53 markdown
**Result: partially reproduced.** Prior congruency does not interact with group under any of the 16 readings, and F is below 1 for both such interactions in 15 of them. The absence of any effect of prior congruency does not hold. The conflict effect is 64.5 ms after a congruent trial and 2.9 ms after an incongruent one (F = 252.6), a large Gratton effect, and the main effect of prior congruency has p = 0.0047. The paper reports only the interactions with PD (F < 1), which this agrees with.

##### CELL 54 code
fig, ax = plt.subplots(1, 3, figsize=(9, 2.8))
for a, (ti, f, lab) in zip(ax, (("Reaction time by conflict", lambda s: rt_table(s, "mean", "correct"), ["Congruent", "Incongruent"]),
                                ("Reaction time after errors", lambda s: pe_table(s, "mean", "responded"), ["Post-correct", "Post-error"]))):
    for k, (s, c, n) in enumerate((("CTL", BLUE, "Controls"), ("ON", ORANGE, "PD ON"))):
        x = f(s); a.errorbar(np.arange(2) + (k - .5) * .12, x.mean(0), stats.sem(x), fmt="o-", color=c, lw=2, ms=7, label=n)
    a.set_xticks([0, 1], lab); a.set_xlim(-.4, 1.4); a.set_title(ti); a.set_ylabel("ms (mean, SEM)")
ax[0].legend(frameon=False, loc="upper left")
g = [np.array([100 * (t.resp == 2).sum() / (t.resp > 0).sum() for t in trials(s)]) for s in ("CTL", "ON")]
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +118001 $F | head -c 29500
```

```
0.7528  means [1.29 1.41] [1.85 1.92] (df 1,54)
 veog     fill  script condition F=0.72 p=0.4003  group F=1.60 p=0.2109  interaction F=0.28 p=0.5975  means [1.29 1.41] [1.83 1.86] (df 1,54)
 veog     first tsv    condition F=1.06 p=0.3086  group F=1.73 p=0.1939  interaction F=0.10 p=0.7542  means [1.29 1.41] [1.83 1.89] (df 1,54)
 veog     first script condition F=0.73 p=0.3952  group F=1.47 p=0.2312  interaction F=0.27 p=0.6039  means [1.29 1.41] [1.81 1.84] (df 1,54)
 template fill  tsv    condition F=0.97 p=0.3282  group F=1.60 p=0.2116  interaction F=0.05 p=0.8235  means [1.32 1.43] [1.83 1.9 ] (df 1,54)
 template fill  script condition F=0.65 p=0.4235  group F=1.34 p=0.2522  interaction F=0.19 p=0.6637  means [1.32 1.43] [1.81 1.84] (df 1,54)
 template first tsv    condition F=0.98 p=0.3278  group F=1.46 p=0.2327  interaction F=0.05 p=0.8243  means [1.32 1.43] [1.81 1.88] (df 1,54)
 template first script condition F=0.66 p=0.4188  group F=1.22 p=0.2743  interaction F=0.18 p=0.6698  means [1.32 1.43] [1.79 1.83] (df 1,54)
  variant, missing left out      condition F=1.01 p=0.3184  group F=1.82 p=0.1828  interaction F=0.10 p=0.7572  means [1.29 1.41] [1.85 1.92] (df 1,53)
-> fig3c-cue-erp-no-effects: adopted reading reproduced; over 8 readings {'reproduced': 8}

--- OUT
<Figure size 1260x290 with 3 Axes>

##### CELL 81 markdown
**Result: reproduced.** The P2 minus N2 amplitude shows no effect of conflict (p = 0.31), group (p = 0.17) or interaction (p = 0.75), under all 8 readings. It is somewhat larger in patients (1.85 and 1.92 against 1.29 and 1.41 microvolts), the direction the Figure 3C legend speaks of, without significance.

##### CELL 82 markdown
### fig3f-cue-theta-alpha-attenuated

[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +147501 $F | head -c 29500
```

```
("p between 0.05 and 0.055:", [str(r) for r, a in R.items() if .05 < a["condition"][1] < .055])
--- OUT
blinks   824   820    |-55 minus 15 ms|, ('rc_con', 'rc_inc'), microvolts
*veog     fill  tsv    condition F=1.46 p=0.2321  group F=0.49 p=0.4861  interaction F=0.13 p=0.7237  means [0.9  1.01] [0.79 0.85] (df 1,54)
 veog     fill  script condition F=2.78 p=0.1010  group F=0.92 p=0.3411  interaction F=0.00 p=0.9748  means [0.9  1.01] [0.72 0.82] (df 1,54)
 veog     first tsv    condition F=1.42 p=0.2384  group F=0.50 p=0.4823  interaction F=0.14 p=0.7118  means [0.9  1.01] [0.79 0.85] (df 1,54)
 veog     first script condition F=2.68 p=0.1074  group F=0.92 p=0.3426  interaction F=0.00 p=0.9508  means [0.9  1.01] [0.72 0.82] (df 1,54)
 template fill  tsv    condition F=1.89 p=0.1745  group F=0.60 p=0.4416  interaction F=0.18 p=0.6705  means [0.92 1.04] [0.8  0.86] (df 1,54)
 template fill  script condition F=3.47 p=0.0680  group F=1.07 p=0.3067  interaction F=0.01 p=0.9164  means [0.92 1.04] [0.73 0.83] (df 1,54)
 template first tsv    condition F=1.84 p=0.1802  group F=0.61 p=0.4372  interaction F=0.20 p=0.6577  means [0.92 1.04] [0.8  0.86] (df 1,54)
 template first script condition F=3.34 p=0.0730  group F=1.06 p=0.3075  interaction F=0.02 p=0.8909  means [0.92 1.04] [0.73 0.83] (df 1,54)
  variant, missing left out      condition F=1.41 p=0.2408  group F=0.47 p=0.4942  interaction F=0.12 p=0.7286  means [0.9  1.01] [0.79 0.85] (df 1,53)
-> fig4c-response-erp-conflict: adopted reading not_reproduced; over 8 readings {'not_reproduced': 8}
p between 0.05 and 0.055: []


##### CELL 97 markdown
**Result: not reproduced.** The main effect of conflict on the response-locked amplitude is not found (F(1,54) = 1.46, p = 0.23; paper F = 4, p = 0.051). It is in the same region of small effects under the other readings (p from 0.068 to 0.24), and none reaches the limit. The amplitude is larger on incongruent trials in both groups.

##### CELL 98 markdown
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +177001 $F | head -c 29500
```

```
ta indicate that PD patients had attenuated mid-frontal theta specific to response-conflict"*

##### CELL 117 code
less = lambda a: yes(a["interaction"][1] < .05 and np.diff(a["means"][1])[0] < np.diff(a["means"][0])[0])
R = AN["response", "ON"]
for r, a in R.items(): print(r, f"interaction F={a['interaction'][0]:.2f} p={a['interaction'][1]:.4f}; conflict effect controls {np.diff(a['means'][0])[0]:.2f}, PD {np.diff(a['means'][1])[0]:.2f} dB")
settle("fig4j-response-conflict-interaction", {r: less(a) for r, a in R.items()})
d = [np.diff(study.theta(s, "response"), axis=1)[:, 0] for s in ("CTL", "ON")]
k = [ST.anova(np.delete(study.theta("CTL", "response"), i, 0), study.theta("ON", "response"))["interaction"][1] for i in range(28)] + [ST.anova(study.theta("CTL", "response"), np.delete(study.theta("ON", "response"), i, 0))["interaction"][1] for i in range(28)]
print(f"Leaving out one participant at a time, p of the interaction runs from {min(k):.3f} to {max(k):.3f}, at or above 0.05 for {sum(x >= .05 for x in k)} of 56")
print("  variant, 3 to 10 cycles: p =", round(ST.anova(study.theta("CTL", "response", cycles=10), study.theta("ON", "response", cycles=10))["interaction"][1], 4))
--- OUT
veog     fill  tsv    interaction F=4.26 p=0.0438; conflict effect controls 0.80, PD 0.41 dB
veog     fill  script interaction F=5.57 p=0.0220; conflict effect controls 0.80, PD 0.36 dB
veog     first tsv    interaction F=4.54 p=0.0376; conflict effect controls 0.80, PD 0.40 dB
veog     first script interaction F=5.84 p=0.0190; conflict effect controls 0.80, PD 0.35 dB
template fill  tsv    interaction F=4.60 p=0.0364; conflict effect controls 0.80, PD 0.42 dB
template fill  script interaction F=6.04 p=0.0172; conflict effect controls 0.80, PD 0.36 dB
template first tsv    interaction F=4.91 p=0.0309; conflict effect controls 0.80, PD 0.40 dB
template first script interaction F=6.35 p=0.0147; conflict effect controls 0.80, PD 0.35 dB
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +206501 $F | head -c 29500
```

```
8,27 points theta +1903/-0 alpha +0/-0; largest: mass 19679.1 (95% 7787) p=0.001 (1.0, 7.5) Hz (12, 1000) ms, 100% positive ; significant clusters: 1
 template fill  tsv    all    seed+0    n=28,26 points theta +979/-0 alpha +0/-0; largest: mass 11968.7 (95% 6618) p=0.010 (1.0, 7.5) Hz (330, 1000) ms, 100% positive ; significant clusters: 1
 template fill  script all    seed+0    n=28,26 points theta +1082/-0 alpha +0/-0; largest: mass 15038.3 (95% 6726) p=0.005 (1.0, 7.5) Hz (28, 1000) ms, 100% positive ; significant clusters: 1
 template first tsv    all    seed+0    n=28,27 points theta +1026/-0 alpha +0/-0; largest: mass 12828.1 (95% 6947) p=0.012 (1.0, 7.5) Hz (310, 1000) ms, 100% positive ; significant clusters: 1
 template first script all    seed+0    n=28,27 points theta +1135/-0 alpha +0/-0; largest: mass 16026.4 (95% 7715) p=0.004 (1.0, 8.1) Hz (28, 1000) ms, 100% positive ; significant clusters: 1
*veog     fill  tsv    script seed+0    n=28,26 points theta +1831/-0 alpha +0/-0; largest: mass 16617.8 (95% 6918) p=0.003 (1.0, 7.5) Hz (42, 1000) ms, 100% positive ; significant clusters: 1
 veog     fill  script script seed+0    n=28,26 points theta +1874/-0 alpha +0/-0; largest: mass 18605.8 (95% 6575) p=0.000 (1.0, 7.5) Hz (12, 1000) ms, 100% positive ; significant clusters: 1
 veog     first tsv    script seed+0    n=28,27 points theta +1861/-0 alpha +0/-0; largest: mass 17739.8 (95% 6918) p=0.002 (1.0, 7.5) Hz (40, 1000) ms, 100% positive ; significant clusters: 1
 veog     first script script seed+0    n=28,27 points theta +1903/-0 alpha +0/-0; largest: mass 19679.1 (95% 6575) p=0.000 (1.0, 7.5) Hz (12, 1000) ms, 100% positive ; significant clusters: 1
 template fill  tsv    script seed+0    n=28,26 points theta +979/-0 alpha +0/-0; largest: mass 11968.7 (95% 6590) p=0.010 (1.0, 7.5) Hz (330, 1000) ms, 100% positive ; significant clusters: 1
 template fill  script script seed+0    n=28,26 points theta +1082/-0 alpha +0/-0; largest: mass 15038.3 (95% 66
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +236001 $F | head -c 29500
```

```
c, p, t, pv = topo(nm, r, without); d = c.mean(0) - p.mean(0); g = L[d.argmax()]
    parts = (g in CEN, bool((pv[np.isin(L, CEN)] < .05).any()))
    if show: print(nm, r, f"largest at {g} ({d.max():.2f} dB); {int((pv < .05).sum())} of 60 significant, of the 9 central {int((pv[np.isin(L, CEN)] < .05).sum())}; at Cz {d[CZ]:.2f} dB p={pv[CZ]:.4f}")
    return ["not_reproduced", "partially_reproduced", "reproduced"][sum(parts)]
v = {k: central(*k) for k in P6}
settle("fig6f-post-error-topography", v, PA)
for r, nm in (PA, (ADOPTED, "post_error_b")):
    c, p, t, pv = topo(nm, r); k = np.array(study.ctl) != 895; d = c[k].mean(0) - p.mean(0); q = stats.ttest_ind(c[k], p).pvalue; o = np.argsort(-d)[:5]
    print(f"Variant without control 895 (AFz {c[~k][0][list(L).index('AFz')]:.1f} dB), {nm}: largest differences", [f"{L[i]} {d[i]:.2f}" for i in o], "; central electrodes significant", int((q[np.isin(L, CEN)] < .05).sum()))
v9 = {k: central(*k, (895,), False) for k in P6}
print("   outcome without control 895: adopted reading", v9[PA], "; over the readings with (a)", pd.Series([x for k, x in v9.items() if k[1] == "post_error"]).value_counts().to_dict(), ", with (b)", pd.Series([x for k, x in v9.items() if k[1] != "post_error"]).value_counts().to_dict())
scalp_row("post_error", "Post-error")
--- OUT
post_error veog     fill  tsv    largest at AFz (1.25 dB); 18 of 60 significant, of the 9 central 6; at Cz 0.65 dB p=0.0180
post_error veog     fill  script largest at AFz (1.26 dB); 22 of 60 significant, of the 9 central 6; at Cz 0.65 dB p=0.0171
post_error veog     first tsv    largest at AFz (1.22 dB); 21 of 60 significant, of the 9 central 6; at Cz 0.62 dB p=0.0220
post_error veog     first script largest at AFz (1.22 dB); 21 of 60 significant, of the 9 central 6; at Cz 0.62 dB p=0.0210
post_error template fill  tsv    largest at AFz (1.57 dB); 29 of 60 significant, of the 9 central 8; at Cz 0.71 dB p=0.0096
post_error template fill  script largest at AFz (1.57 dB); 30 of 60 
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +265501 $F | head -c 29500
```

```
ns [0.62 1.14] [0.66 0.99] (df 1,54)
 template first tsv    condition F=19.38 p=0.0001  group F=0.10 p=0.7484  interaction F=2.07 p=0.1561  means [0.63 1.19] [0.66 0.95] (df 1,54)
 template first script condition F=19.01 p=0.0001  group F=0.04 p=0.8391  interaction F=0.99 p=0.3253  means [0.64 1.15] [0.66 0.99] (df 1,54)
  variant, medication within participants: condition F=12.67 p=0.0014  group F=0.18 p=0.6731  interaction F=5.12 p=0.0319  means [0.6  1.17] [0.67 0.95] (df 1,27)
response, ON first, then OFF

--- OUT
blinks   824   820    
*veog     fill  tsv    condition F=17.26 p=0.0001  group F=0.00 p=0.9681  interaction F=1.12 p=0.2938  means [0.64 1.05] [0.71 0.95] (df 1,54)
 veog     fill  script condition F=16.87 p=0.0001  group F=0.00 p=0.9509  interaction F=0.17 p=0.6862  means [0.64 1.  ] [0.7  0.99] (df 1,54)
 veog     first tsv    condition F=16.43 p=0.0002  group F=0.01 p=0.9268  interaction F=0.94 p=0.3364  means [0.66 1.06] [0.71 0.95] (df 1,54)
 veog     first script condition F=16.18 p=0.0002  group F=0.00 p=0.9939  interaction F=0.11 p=0.7417  means [0.67 1.02] [0.7  0.99] (df 1,54)
 template fill  tsv    condition F=17.31 p=0.0001  group F=0.01 p=0.9200  interaction F=1.25 p=0.2679  means [0.65 1.07] [0.7  0.94] (df 1,54)
 template fill  script condition F=16.90 p=0.0001  group F=0.00 p=0.9997  interaction F=0.22 p=0.6429  means [0.66 1.02] [0.7  0.99] (df 1,54)
 template first tsv    condition F=16.47 p=0.0002  group F=0.02 p=0.8806  interaction F=1.06 p=0.3087  means [0.67 1.08] [0.7  0.94] (df 1,54)
 template first script condition F=16.19 p=0.0002  group F=0.00 p=0.9591  interaction F=0.15 p=0.6981  means [0.68 1.03] [0.7  0.99] (df 1,54)
  variant, medication within participants: condition F=12.08 p=0.0017  group F=0.01 p=0.9334  interaction F=1.97 p=0.1719  means [0.64 1.05] [0.71 0.95] (df 1,27)
error, ON first, then OFF

--- OUT
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +295001 $F | head -c 29500
```

```
tions but some findings of reduced phase consistency to responses in PD patients"*

##### CELL 191 code
print("Trials per condition, mean:", {s: {c: round(np.mean([study.record(i, s)["veog"]["n"][c] for i in study.ids(s) if study.record(i, s)]), 1) for c in ("cue_con", "cue_inc", "correct", "error", "pc_a", "pe_a")} for s in ("CTL", "ON")})
cid = "figs1-itpc-reduced-to-responses"; IT = {}
g = lambda c: (lambda m: m["itpc"][c].astype(float))
for c in ("cue_con", "cue_inc", "correct", "error", "pc_a", "pe_a"):
    IT[c] = Y.cluster_table(study, cid, g(c), quiet=True)
for a, b in (("cue_con", "cue_inc"), ("correct", "error"), ("pc_a", "pe_a")):
    IT[a, b] = Y.cluster_table(study, cid, lambda m: m["itpc"][b].astype(float) - m["itpc"][a], quiet=True)
for c, o in IT.items():
    rows, x = o[(ADOPTED, "all", 0)][0], o["maps"][(ADOPTED, "all", 0)]
    print(f"{' against '.join(c[::-1]) if isinstance(c, tuple) else c:20s}", f"95% {x['threshold']:.0f};", [f"mass {q['mass']} p={q['p']:.3f} {q['hz']} Hz {q['ms']} ms, controls higher at {q['positive']:.0%}{' *' if q['significant'] else ''}" for q in rows])
def parts(k):
    nodiff = not any(q["significant"] for c, o in IT.items() if isinstance(c, tuple) for q in o[k][0])
    red = [c for c in ("correct", "error", "pc_a", "pe_a") if any(q["significant"] and q["positive"] > .5 for q in IT[c][k][0])]
    return nodiff, red
v = {}
for k in IT["error"]:
    if k == "maps": continue
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=reproduce_singh_2018.ipynb.txt; tail -c +324501 $F | head -c 12000; echo; echo =======VARIANT; head -c 17000 variant_script_epochs.ipynb.txt
```

```
g4m-response-conflict-topography | Not reproduced |
| fig5c-error-erp | Partially reproduced |
| fig5d-error-correct-theta-alpha-attenuated | Reproduced |
| fig5f-error-theta | Reproduced |
| fig5f-error-theta-lower-in-pd | Reproduced |
| fig5ef-error-no-interaction | Not reproduced |
| fig5g-error-topography | Reproduced |
| fig6c-post-error-erp | Partially reproduced |
| fig6e-post-error-theta | Reproduced |
| fig6e-post-error-theta-lower-in-pd | Reproduced |
| fig6e-post-error-interaction | Reproduced |
| fig6f-post-error-topography | Partially reproduced |
| fig6g-post-error-theta-disease-duration | Not reproduced |
| fig7-off-group-effects | Reproduced |
| fig7-off-condition-effects | Partially reproduced |
| fig7-off-interactions | Reproduced |
| fig8abc-no-medication-effect | Reproduced |
| fig8abc-condition-effects | Reproduced |
| fig8d-post-error-on-against-off | Reproduced |
| off-no-correlation-disease-duration | Reproduced |
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +17001 variant_script_epochs.ipynb.txt
```

```
sters: 0
 veog     first script all    seed+0    n=27,28 points theta +0/-0 alpha +0/-0; largest: mass 4857.8 (95% 6362) p=0.087 (2.9, 5.4) Hz (-16, 736) ms, 100% positive ; significant clusters: 0
 template fill  tsv    all    seed+0    n=27,27 points theta +0/-0 alpha +0/-0; largest: mass 5353.2 (95% 6661) p=0.075 (3.1, 6.9) Hz (-28, 994) ms, 100% positive ; significant clusters: 0
 template fill  script all    seed+0    n=27,27 points theta +0/-0 alpha +0/-0; largest: mass 5610.8 (95% 6576) p=0.073 (2.9, 7.5) Hz (-36, 1000) ms, 100% positive ; significant clusters: 0
 template first tsv    all    seed+0    n=27,28 points theta +0/-0 alpha +0/-0; largest: mass 5590.5 (95% 5982) p=0.064 (3.1, 6.9) Hz (-30, 988) ms, 100% positive ; significant clusters: 0
 template first script all    seed+0    n=27,28 points theta +0/-0 alpha +0/-0; largest: mass 5948.9 (95% 6390) p=0.057 (2.9, 7.5) Hz (-36, 1000) ms, 100% positive ; significant clusters: 0
*veog     fill  tsv    all    seed+1000 n=27,27 points theta +0/-0 alpha +0/-0; largest: mass 4670.5 (95% 6782) p=0.107 (3.1, 5.9) Hz (-8, 752) ms, 100% positive ; significant clusters: 0
*veog     fill  tsv    all    seed+2000 n=27,27 points theta +0/-0 alpha +0/-0; largest: mass 4670.5 (95% 6802) p=0.094 (3.1, 5.9) Hz (-8, 752) ms, 100% positive ; significant clusters: 0
*veog     fill  tsv    all    seed+3000 n=27,27 points theta +0/-0 alpha +0/-0; largest: mass 4670.5 (95% 6230) p=0.111 (3.1, 5.9) Hz (-8, 752) ms, 100% positive ; significant clusters: 0
*veog     fill  tsv    all    seed+4000 n=27,27 points theta +0/-0 alpha +0/-0; largest: mass 4670.5 (95% 6506) p=0.096 (3.1, 5.9) Hz (-8, 752) ms, 100% positive ; significant clusters: 0
-> labels 'all': adopted reproduced; over readings {'reproduced': 8}; over five seeds {'reproduced': 5}
fig5ef-error-no-interaction, without patient 827

--- OUT
*veog     fill  tsv    all    seed+0    n=27,26 points theta +0/-0 alpha +0/-0; largest: mass 5075.8 (95% 6460) p=0.081 (3.1, 5.9)
[... 69 more lines not kept]
```

**Agent**

The materials are read, and I'm now cross-checking the record, README, claims file and notebook against each other by script.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/chk.py <<'E'
import yaml,json,re,collections
rec=yaml.safe_load(open('singh-2018-01.yaml'));cl=yaml.safe_load(open('singh-2018.yaml'))
nb=json.load(open('reproduce_singh_2018.ipynb'));t=open('reproduce_singh_2018.ipynb.txt').read()
ids=[c['id'] for c in cl['claims']];O={o['claim']:o for o in rec['outcomes']}
print(len(ids),len(O),set(ids)^set(O),collections.Counter(o['outcome'] for o in O.values()))
last=''.join(''.join(x.get('text','')) for x in nb['cells'][207]['outputs'])
nbo=dict(re.findall(r'^([a-z0-9\-]+)\s+(reproduced|partially_reproduced|not_reproduced)$',last,re.M))
print('nb diff',[i for i in ids if nbo.get(i)!=O[i]['outcome']])
rd=dict(re.findall(r'^\| `([a-z0-9\-]+)` \|.*\| ([A-Za-z ]+) \|$',open('README.md').read(),re.M))
print('readme diff',[i for i in ids if rd.get(i,'').lower().replace(' ','_')!=O[i]['outcome']])
su=dict(re.findall(r'^\| ([a-z0-9\-]+) \| ([A-Za-z ]+) \|$',''.join(nb['cells'][206]['source']),re.M))
print('summary diff',[i for i in ids if su.get(i,'').lower().replace(' ','_')!=O[i]['outcome']])
r1={m[0]:m[1:] for m in re.findall(r'^\| ([a-z0-9\-]+) \| (\w+) \| (.*) \|$',open('round-1-report.md').read(),re.M)}
for v in rec['verifications'][0]['results']:
    a=r1[v['claim']]
    if a[0]!=v['outcome'] or a[1].strip()!=v['reason'].strip(): print('REASON',v['claim'],a,v['reason'])
print(len(rec['verifications'][0]['results']))
print('assumed',[i for i in ids if O[i].get('assumed')]);print('seed',[i for i in ids if O[i].get('seed_sensitive')])
tags={tag:i for i,c in enumerate(nb['cells']) for tag in c['metadata'].get('tags',[])}
print({k:v for k,v in tags.items() if 'finding' in k})
print('missing tag',[i for i in ids if O[i]['output'] not in tags])
for n,f in enumerate(rec['findings'],1): print(n,f['kind'],f.get('severity'),f.get('output'),tags.get(f.get('output')),f['statement'][:60])
# notes sentences not in notebook Result
res={}
cur=None
for c in nb['cells']:
    s=''.join(c['source'])
    m=re.match(r'### ([a-z0-9\-]+)',s)
    if m: cur=m[1]
    if s.startswith('**Result'): res[cur]=s
for i in ids:
    if i in res:
        a=' '.join(res[i].split());
        for s in re.split(r'(?<=[.?]) (?=[A-Z])',a.split('**',2)[2].strip()):
            if s not in ' '.join(O[i]['notes'].split()): print('NOTINREC',i,s)
print(sum('827' in ' '.join(O[i].get('deviations',[])) for i in ids),[i for i in ids if '827' in ' '.join(O[i].get('deviations',[]))])
E
python3 $TMPDIR/chk.py; tail -c 400 reproduce_singh_2018.ipynb.txt; grep -n "found\b" -A6 stats_simon.py | head -30; grep -n "PICARD\|OPENBLAS\|environ" simon.py | head
```

```
55 55 set() Counter({'reproduced': 43, 'partially_reproduced': 7, 'not_reproduced': 5})
nb diff []
readme diff []
summary diff []
55
assumed ['fig3j-cue-theta-lower-in-pd', 'fig3m-cue-conflict-topography', 'fig4gh-response-conflict-controls-only', 'fig4m-response-conflict-topography', 'fig5c-error-erp', 'fig5g-error-topography', 'fig6c-post-error-erp', 'fig6e-post-error-theta', 'fig6f-post-error-topography', 'fig6g-post-error-theta-disease-duration', 'no-correlation-updrs', 'fig9-combined-classification', 'fig9-single-theta-classification', 'figs2-classification-robust']
seed ['fig9-alpha-classification', 'figs2-classification-robust']
{'finding-820-medication': 4, 'finding-824-cz': 5, 'finding-895-afz': 6, 'finding-half-sessions': 7, 'finding-rest-missing': 8, 'finding-duplicate-behaviour': 9, 'finding-sex-codes': 10, 'finding-veog': 11, 'finding-deadline': 19}
missing tag []
1 metadata_insufficient major finding-824-cz 5 The ON recording of participant 824 (sub-026, ses-02) has an
2 metadata_error major finding-820-medication 4 The medication state of participant 820 (sub-022) is given t
3 data_missing major finding-half-sessions 7 Two recordings hold two of the four training blocks, partici
4 data_missing major finding-rest-missing 8 The paper's resting EEG is not in ds003509. It is in ds00349
5 other major finding-duplicate-behaviour 9 Three training-block behaviour files are copies of others. 8
6 metadata_error minor finding-sex-codes 10 The sex codes in PD_CONFLICT_VARS.xlsx are reversed for pati
7 metadata_insufficient minor finding-895-afz 6 Electrode AFz of control 895 (sub-037) exceeds 200 uV in 69 
8 metadata_insufficient minor finding-deadline 19 The response deadline was doubled for some participants and 
9 metadata_insufficient minor None None The channels.tsv files give no channel types or units, and t
10 code_mismatch None None None The correlation of Figure 6G (rho = 0.4, p = .03) depends on
11 paper_inconsistency None None None In the classificatio
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "block" simon.py | head -20; grep -n -i -E "sensitivity|specificity|prior trial|0\.051|1500|P-25|clusters? |−55|visit number|central topography|few consistent|para-median|right-lateral" paper/*.txt | cut -c1-900 | head -40; grep -n "drop\|nanmean\|fill" study.py | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
t=open('reproduce_singh_2018.ipynb.txt').read()
c=t.split('##### CELL 17 code')[1].split('##### CELL 18')[0]
r=[l.split() for l in c.splitlines() if re.match(r'sub-\d+_ses',l)]
v=[float(x[5]) for x in r]; print(len(v),sum(x>=.3 for x in v),sum(x>=.5 for x in v),sorted(v)[len(v)//2],[(x[0],x[1]) for x in r if int(x[1])<1000])
c=t.split('##### CELL 15 code')[1].split('##### CELL 16')[0]
for l in c.splitlines():
    if re.match(r'sub-\d+ ses',l) and 'NaN' not in l and 'NOT' not in l:
        q=l.split()
        if abs(float(q[-1]))>2: print(q[:4],q[-2:])
c=t.split('##### CELL 198 code')[1].split('##### CELL 199')[0]
print(len(re.findall(r"'binomial'\)\"",c)))
E
sed -n 120,140p simon.py; grep -n "n_error\|\"n\"\|nan" simon.py | head; grep -n -i "adopted\|assum" study.py | head -20
```

```
83 30 13 0.19 [('sub-006_ses-01', '166'), ('sub-006_ses-02', '165'), ('sub-051_ses-01', '20')]
['sub-002', 'ses-01', '801', 'ON'] ['1.6', '3.3']
['sub-034', 'ses-01', '892', 'CTL'] ['2.8', '2.3']
['sub-036', 'ses-01', '894', 'CTL'] ['3.9', '2.5']
['sub-040', 'ses-01', '898', 'CTL'] ['2.3', '2.8']
['sub-054', 'ses-01', '912', 'CTL'] ['5.6', '-2.2']
10
    """One row per training cue: congruency, the response that follows it, RT in ms."""
    c, s = ev["code"].values, ev["sample"].values
    rows = []
    for i in np.flatnonzero(np.isin(c, CONGRUENT + INCONGRUENT)):
        nx = c[i + 1] if i + 1 < len(c) else -1
        hit = nx in CORRECT + ERROR
        rows.append((s[i], c[i], 2 if c[i] in INCONGRUENT else 1,
                     1 if nx in CORRECT else 2 if nx in ERROR else 0,
                     (s[i + 1] - s[i]) * 1000 / FS if hit else np.nan))
    d = pd.DataFrame(rows, columns=["sample", "code", "con", "resp", "rt"])
    # a block ends where the test phase (its stimuli and answers) comes between two training cues
    test = s[np.isin(c, TEST_STIM)]
    d["block"] = np.searchsorted(np.unique(np.searchsorted(d["sample"].values, test)),
[... 36 more lines not kept]
```

**Agent**

## 1. Outcomes and assumptions

The claims file has 55 claims and the attempt record has 55 outcomes: 43 reproduced, 7 partially_reproduced, 5 not_reproduced and 0 blocked. They match cell 207, the Summary (cell 206) and the README table, claim by claim.

**I agree with all 55 outcomes.** For 54 of them this is the outcome I gave in round 1.

**fig4m-response-conflict-topography:** I now agree with not_reproduced.
- In round 1 I gave partially_reproduced, because my copy had more electrodes on the right.
- Cell 120 now prints five electrodes on each side, so only part 2 holds under the adopted reading.
- The outcome is very weak evidence against the paper:
  - CP1 decides it, at p=0.0495.
  - The other 7 readings give partially_reproduced.
  - Without control 895, all 8 readings give reproduced.
  - Leaving out any one of 13 of the 28 controls changes the outcome. The Result does not say this.

**Assumptions (`assumed: true`, 14 outcomes).** All are stated and usable. These need comment:

| Claim | Comment |
|---|---|
| fig9-single-theta-classification | The binomial range is justified and is disclosed as chosen after seeing the results. However, only 6 of 16 readings reproduce the claim even with that range, and 6 of 32 overall (cell 198). Neither the Result nor the notes say so, although fig9-combined gives its own count. |
| fig3j-cue-theta-lower-in-pd, and others resting on the blink rule | The VEOG rule is reasonable as the first rule named. The second reason given is too general (see 2b). |
| fig4gh-response-conflict-controls-only | The swap within participants is stated and is the right choice for a paired test. |
| fig4m, fig5g, fig6f, fig3m, figs2 | They rest on the reader's readings of words, and say so. |
| fig5c, fig6c, fig6e-theta, fig6g, no-correlation-updrs, fig9-combined | Stated and reasonable. |

No other outcome needs the flag. The readings of the unflagged outcomes agree with each other.

**Claims file against the paper:** I found no misreading that changes an outcome.

## 2. Sentences the outputs do not support

The conclusions and the record's notes agree with each other. Every sentence of the Results is in the notes.

**a. Wrong numbers or facts**

1. **Cell 166 and the fig7-off-condition-effects notes:** "For errors it is not found (F(1,54) = 3.11, p = 0.084, and at best 0.058)".
   - The lowest p is 0.0511, with the template rule and the script's order for 820 (cells 162 and 165). That covers 4 of the 16 readings.
   - 0.058 is the lowest p with the VEOG rule only.
   - By the header's rounding rule, 0.0511 would count as found. The code uses the criterion's "p < 0.05", so the outcome stands, but the text should say this.
2. **Finding 20 (VEOG):** "Only the two recordings of sub-006 are lower, at 163 uV."
   - Cell 17 prints a VEOG SD of 20 for sub-051.
   - Cell 11 measured only 10 s per recording, and the finding does not say so.
3. **Deviation repeated under the EEG claims:** "participants.tsv is assumed, the only session table that also gives the 14 patients ON first". Cell 1 says "the only one that gives the 14 patients ON first".
   - Cell 4 shows that PDDys_4BIDS.xlsx of ds003490 also gives 14, with 820 ON first.
   - It is the only such table within ds003509. The second table supports the choice and should be cited.
4. **Cell 206:** "827 no usable trial after an error ON medication". The deviations say the same.
   - Participant 827 also has no usable error trial ON. Cell 124 shows a fewest-kept count of 0, the error maps have n=26 (cell 133), and variant cell 4 says so in a comment.
   - Their error value is therefore filled in for fig5f (both claims), fig5c and the fig5ef ANOVA, and for the error contrast of fig8abc. They are left out of the maps of fig5d, fig5ef and fig5g.
   - None of these claims lists it as a deviation.
   - The variants without missing participants keep the fig5f and fig5c outcomes (cells 124 and 130).
5. **README:** "labels shifted by a trial do not separate them". Cell 15 prints "4 above 2" for shifted labels: sub-002 ses-01, sub-034, sub-036 and sub-040.
6. **README:** "about 40 minutes" and "about 30 minutes". The main notebook prints 17 min (cell 208). The variant prints 14 min for its recordings (variant cell 1).

**b. Claims that go beyond the outputs**

7. **Cells 1 and 23, and the blink deviation:** the VEOG rule's values are "nearer the authors' own per person", "mostly in controls".
   - In cell 22 the advantage is found in controls only.
   - In patients the two rules are equal within 0.002 in r and 0.01 dB, and the template rule is slightly nearer for cue and response ON.
8. **README:** "Three outcomes rest on less".
   - Cell 206 lists more: the chance level for fig9-single, the trial before for fig6g, the blink rule for fig3j, and p=0.048 and 0.0498 for fig5c and fig6c.
   - The README should name at least fig9-single and fig6g.
9. **figs2 notes:** "LASSO reaches a mean within 10% only under one of the five seeds." Cell 204 prints only how many variants pass per seed. It does not say which one fails under the other seeds.
10. **Finding 5:** "The EEG event files are not affected." No output shows this. The session concerned, 803 session 1 (sub-004 ses-01), is itself odd in cell 15: 3 blocks but 301 correct responses, where 3 blocks should give 240. Cell 16 names it as an exception without explaining it, and no finding covers it.
11. **Cell 206 and the fig4m response:** the "0.002 dB" difference between processors is not printed anywhere. The statements about the "first run" cannot be checked from my materials either.
12. **Cell 109:** "(largest p = 0.35)" should read "the largest cluster has p = 0.35". Other readings run from 0.27 to 0.57.

**c. Omissions worth adding**

- **fig2a-rest-alpha:** log-transformed power gives p=0.026 with PD higher (cell 62). It is not the paper's test, but it supports calling the result inconclusive.
- **Control 8070:** the resting recording has 2 eyes-closed markers where others have 30 (cell 8). This appears in no note, deviation or finding.
- **fig9-single:** error theta classifies 27% of patients correctly, which is below the binomial range. Only the mean of the two groups (38%) is at chance.

**Round-1 reasons:** all 55 are quoted in my own words, unchanged. The record rightly says that their cell numbers and last digits belong to the round-1 copy.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Header rule in `main_only` | Resolved (cells 130 and 152). |
| 2. Chance level | Resolved as a stated assumption. The count of 6 of 16 readings is still missing. |
| 3. Permutation scheme | Resolved (cell 1 and the deviations). |
| 4. Control 895 | Resolved. Outcomes without 895 are printed for fig4m and fig6f (cells 120 and 155). |
| 5. fig5ef and the cleaning set | Resolved. All readings and seeds are run, with matched samples. The epochs that are cleaned decide it, not the sample. |
| 6. Six participants without rest | Resolved. Resting alpha is now called inconclusive. |
| 7. Orientation of sensitivity | Resolved. Under (b), all three classifier claims keep their outcomes with the main seed. |
| 8. Reasons for `at most 6` and `pooled` | Resolved. |
| 9. Baseline over all cleaned epochs | Resolved. Alpha is not significant there (p=0.10) and the notes say so. |
| 10. Participant 820 | Resolved in cell 21. The "only session table" wording remains (2a, item 3). |
| 11. Participants left out of maps | Accepted as disclosed. The error-trial gap for 827 remains (2a, item 4). |
| 12. 10-fold | Resolved. |
| 13. Para-median leads | Resolved (cells 92 and 93). |
| Could not check: blink components, `pop_rejchan`, 824's channels, reaction times | Resolved (cells 17, 18 and 55). |
| Could not check: event timing | Still open for the 15 recordings named, and disclosed. |

**What remains that bears on a conclusion**
- State in fig9-single that only 6 of 16 readings reproduce it with the adopted chance range.
- Correct "at best 0.058" in fig7-off-condition-effects.
- Add the filled-in or missing error value of 827 to the Figure 5 claims and the fig8abc claims.
- Correct the reason given for the blink rule, which decides fig3j-cue-theta-lower-in-pd.

None of these changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** Of the 20 findings, 5 are major, 6 are minor and 9 have no severity.

I would reconsider one rating:
- **Finding 5 (duplicate behaviour files, major; cell 9).** The output shows that 803_B4 is byte-identical to 803_B1. That is one block deposited as two, with nothing in the files to say so, which fits the definition of `critical` for anyone using the BEH files.
- The effect is limited to one block of one person, and the EEG events are a separate source, so `major` is defensible. The record should give that reason.

The other major findings (1 to 4) are shown by the cells they name (5, 4, 7 and 8), and I would keep `major`. For finding 2, the sources in the dataset disagree openly, so the problem can be seen.

The findings that list versions 1.0.0 and 1.1.0 rest on the statement in cell 0 that the files are identical by checksum. No output prints that comparison.

## End of run

32 turns, 3 minutes, $2.95 at API prices, result: success.
