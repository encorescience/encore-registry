# ammann-2025 · claims · run 52069985965

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; cat tools/claims_check.py
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls schemas; ls claims | grep -i ammann
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "schemas/claims.schema.json"
}
```

```
1	{
2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
3	  "title": "Claims proposed for one target (a dataset and one of its papers)",
4	  "description": "Draft. To be revised after the pilot.",
5	  "type": "object",
6	  "additionalProperties": false,
7	  "required": [
8	    "schema_version",
9	    "paper",
10	    "claims"
11	  ],
12	  "properties": {
13	    "schema_version": {
14	      "const": 2
15	    },
16	    "dataset": {
17	      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
18	      "type": "object",
19	      "additionalProperties": false,
20	      "required": [
[... 334 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-mds.30171.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > "$TMPDIR/d.py" <<'E'
import zipfile,re,sys
for f in sys.argv[1:]:
    z=zipfile.ZipFile(f); print("=====",f,[ (i.filename,i.file_size) for i in z.infolist() if 'media' in i.filename or 'embed' in i.filename])
    x=z.read('word/document.xml').decode()
    x=re.sub(r'<w:tab/>','\t',x); x=re.sub(r'</w:tc>',' | ',x); x=re.sub(r'</w:tr>','\n',x); x=re.sub(r'</w:p>(?! \| )','\n',x)
    import html; print(html.unescape(re.sub(r'<[^>]+>','',x)))
E
python3 -I "$TMPDIR/d.py" paper/*.docx; ls papers/datasets | grep -i ammann; cat papers/datasets/ammann-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - paper/*s003.docx <<'E'
import zipfile,sys
z=zipfile.ZipFile(sys.argv[1])
for i in z.infolist(): print(i.filename,i.file_size)
E
mkdir -p "$TMPDIR/x"; cd "$TMPDIR/x" && unzip -qo "$OLDPWD"/paper/*s003.docx; cd - >/dev/null; ls "$TMPDIR/x/word"; echo $TMPDIR; which libreoffice soffice inkscape convert; ls papers/datasets 2>/dev/null | head -3; grep -rli ammann --include=*.yaml --include=*.md --include=*.json . | head
```

**Agent calls Bash**

```bash
python3 -I "$TMPDIR/d.py" paper/*s003.docx | head -c 14000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent**

The supplement text and Methods are all there. Table S2 is an image inside the .docx, so I'll read that directly.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/word/media/image1.png"
}
```

Result: no output.

## Prompt

[Image: original 2284x918, displayed at 2000x804. Multiply coordinates by 1.14 to map to original image.]

**Agent calls Bash**

```bash
grep -n -B3 -A12 -i ammann papers/keys.yaml | head -40; git log -1 --stat | head -20; which python3; python3 -c "
from PIL import Image
im=Image.open('/tmp/claude-1001/x/word/media/image1.png');print(im.size)"; grep -l "Bayes" claims/*.yaml | head; curl -s -m 30 https://zenodo.org/api/records/15053174 | python3 -c "
import sys,json;m=json.load(sys.stdin)['metadata'];print(m['title'],m['description'],m.get('version'),m.get('related_identifiers'))"
```

Result: the fetched text is not kept.

**Agent**

Table S2 is legible and complete, so nothing the results rest on is missing. The paper links no analysis code. Before writing, I'll check how existing files handle tolerances and Bayes factors.

**Agent calls Bash**

```bash
grep -n "claims_check" -r .github docs/*.md | head; grep -n -i "bayes factor\|BF10\|BF_" claims/*.yaml | cut -c1-260 | head -30; grep -n -i "tolerance.*\(confidence\|half\|interval\|spread\)" claims/*.yaml | cut -c1-240 | head -25; grep -n "image\b" claims/*.yaml | grep -i "table\|supp" | cut -c1-220| head
```

```
docs/protocol.md:177:quote is word for word (the quote checker, `tools/claims_check.py`, does this
claims/baratham-2022.yaml:83:#   "maximally drives activity on that electrode"; the code (tone_power_spectrum.py, bf_tone) takes
claims/berg-2018.yaml:81:#   one-sided and BF01 a two-sided Bayes factor. Any program for the same default (JZS) Bayes factor
claims/berg-2018.yaml:82:#   gives the same number. The `statistics` field has no place for a Bayes factor without a p-value
claims/berg-2018.yaml:83:#   or interval, so Bayes factors are stated in the statement and the criterion.
claims/berg-2018.yaml:387:    (40 subjects). Two one-sided Bayesian paired t-tests [B], 3 above 1 and 3 above 6. A Bayes factor
claims/bierlich-2024.yaml:104:    factors BF10 of -1.240, -0.202 and -0.259, none supporting a group difference.
claims/bierlich-2024.yaml:110:  - quantity: log BF10, age (Bayesian Mann-Whitney U)
claims/bierlich-2024.yaml:113:  - quantity: log BF10, CFT-20-R (Bayesian t-test)
claims/bierlich-2024.yaml:116:  - quantity: log BF10, MWT-B (Bayesian Mann-Whitney U)
claims/bierlich-2024.yaml:130:    0.707) are a standard choice. The Mann-Whitney Bayes factor is estimated by sampling (data
claims/bierlich-2024.yaml:132:    and 10% elsewhere. Reproduced when all three log BF10 are below zero and within tolerance;
claims/bierlich-2024.yaml:136:    coordination (ADC, 58.92 against 18), with log BF10 of 7.298 and 25.115.
claims/bierlich-2024.yaml:142:  - quantity: log BF10, AQ (Bayesian Mann-Whitney U)
claims/bierlich-2024.yaml:145:  - quantity: log BF10, ADC (Bayesian t-test)
claims/bierlich-2024.yaml:161:    t-test for ADC, JASP defaults as a standard choice). Reproduced when both log BF10 and the
claims/bierlich-2024.yaml:162:    four means are within tolerance; partially reproduced when both log BF10 exceed 2.303 (BF10
claims/bierlich-2024.yaml:604:  - table1-groups-differ-aq-adc. The partial criterion called log BF10 above 1 strong evidence on the Jeffreys scheme; strong 
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/ammann-2025.yaml <<'EOF'
# Claims for Ammann et al. (2025), "Motor Cortex Disinhibition Correlates with Olfactory
# Dysfunction in Parkinson's Disease", Movement Disorders, doi:10.1002/mds.30171.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the open access full text of the published article from Europe PMC (PMC12160977, JATS
# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
# available as images; only their legends were read. The dataset's title and description on Zenodo
# were read; none of its files was opened or listed.
#
# Code: the paper links none. It says only that the MEP analysis was automated in MATLAB and the
# statistics were run in JASP 0.18.
#
# Data the paper used: 45 patients with early to mid-stage Parkinson's disease (PD; 17 women, 58.0
# +/- 10.3 years), of whom 20 were levodopa-naive, and 35 healthy controls (15 women, 57.4 +/- 12.0
# years). Patients were tested levodopa-naive or OFF medication for at least 12 h. For each hemisphere, EMG of
# the contralateral first dorsal interosseous (FDI) muscle at 5 kHz during TMS: test stimulus alone
# (TS, target 1 mV, 12 to 14 trials), SICI (conditioning stimulus at 80% of resting motor threshold,
# RMT, 2 or 3 ms before the test stimulus, a median of 6 to 7 trials per interval), ICF (10 ms) and
# SICF (1.2, 1.4 and 1.6 ms), in random order. Per subject: SST-12 odour identification score (0 to
# 12), its 12 subitems (33 patients, 35 controls), MDS-UPDRS-III (total and lateralized), RMT, age,
# gender, more-affected side, levodopa status.
# The archive's description names the bilateral raw recordings (.mat) of the 80 subjects and a
# spreadsheet with the SST-12 results, total UPDRS III and RMT. It does not mention age, gender, the more-affected
# side, levodopa status, SST-12 subitems or lateralized UPDRS III; whether they are there is for the
# author to find.
#
# METHODS SHARED BY THE CRITERIA (a criterion names them by letter)
# [M] SICI. Methods, Data Analysis: MEP amplitude is the peak-to-peak EMG from 10 to 60 ms after the
#     test stimulus. Per subject and hemisphere, amplitudes are averaged per condition; the 2 and 3
#     ms intervals are pooled as an average weighted by the available trials of each. SICI (%) = 100 x
#     (MEP_CS - MEP_TS) / MEP_TS; negative is inhibition, less negative is disinhibition. A subject's
#     SICI is the plain mean of the two hemispheres' SICI (Results, Cortical Disinhibition, paragraph
#     1; Table S2 agrees, as the hemisphere means average to the group means). ICF and SICF are
#     measured the same way (Data S1), SICF pooled over its three intervals.
#     Open: trial rejection. The paper states none, and its Figure 2 legend speaks of "all" trials,
#     so every available trial is used.
# [T] Bayesian t-test. Data S1, Statistical analyses 1: JASP default, zero-centred Cauchy prior on
#     effect size, scale 0.707. BF+0 and BF-0 are one-tailed, BF10 two-tailed. The unpaired test is
#     Student's with pooled variance (df = 78 in Table S2).
# [C] Bayesian correlation. Data S1, Statistical analyses 1: Pearson's r and Kendall's tau with
#     default flat priors (uniform from -1 to 1), one-tailed or two-tailed as each claim says.
# [P] Partial correlation for age. Data S1: Bayes factors "estimated from partial summary
#     statistics, decreasing the sample size by the number of confounders", here the partial
#     coefficient with n - 1, then as [C].
# [A] Bayesian ANOVA. Data S1: fixed-effect prior scale 0.5; BFincl across matched models without the
#     effect. Open: how the repeated-measures subject terms enter. The readings are (a) random slopes for the
#     repeated factors, (b) a random intercept per subject only. Sampling error of the Bayes factor
#     is reported.
# [R] Bayesian linear regression. Data S1, Statistical analyses 2: JZS prior, scale 0.354, uniform
#     model prior, group coded 1 for patients and 0 for controls, BFincl across matched models.
#     Open: which terms besides the tested ones compete. Readings for age, called a
#     "confounder": (a) in every model, null included; (b) a candidate predictor like the others.
#     Readings for "including interaction terms": (i) only the named predictor x group term; (ii) all
#     two-way terms among predictor, age and group.
# [D] Mediation. Data S1, Statistical analyses 2: group (1/0) is the mediator, age a background
#     confounder. The z-value of the direct and of the indirect effect is treated as the t of a
#     one-sided Bayesian paired t-test (BF-0, prior as [T]) with n the total sample (80, or 79
#     without the outlier). BF model 1 vs. model 2 is the ratio of the two models' BF-0.
#     Open: the standard errors behind z. Readings are (a) maximum-likelihood standard errors with the
#     delta method for the indirect effect; (b) bootstrap standard errors.
# [O] The outlier. One patient with SICI = 137.7% and SST-12 = 9 (Figure 4 legend). The paper names
#     the subject and gives no rule. It is left out of the Pearson correlations of SICI with SST-12
#     (all subjects n = 79, patients n = 44) and kept for Kendall's tau (n = 80 and 45).
#
# HOW BAYES FACTORS ARE JUDGED. The paper reads them by level (Methods, Statistical Analysis): below
# 1 favours the null, 1/3 to 3 anecdotal, above 3 (below 1/3) moderate, above 10 (1/10) strong, above
# 30 (1/30) very strong, above 100 (1/100) extreme. The criteria use these levels. The printed values
# are given in the statistics or the criterion and must be shown beside the computed ones. They are
# not in `expected`, except for the model ratios that are themselves the finding, since a Bayes
# factor moves by far more than 10% for a small change in the coefficient. The `statistics` field
# needs a p-value or an interval, so it holds the equivalent frequentist p from Table S2, with the
# Bayes factor in `statistic`. Where Table S2 has no p, the Bayes factor is in the criterion only.
#
# Tolerances. For a correlation with a 95% confidence interval in Table S2, the distance from the
# coefficient to the nearer bound, as the protocol asks. Otherwise 10% of the value. The +/- values
# are SDs between subjects, not the uncertainty of a mean, so means get 10%.
# For claims of absence the coefficients are compared and shown, but the test alone decides.
#
# Disagreements inside the paper: (1) moderation without the outlier, SICI x group, BFincl is 0.07 in
# the Results and Table S2 and 0.05 in the Figure 5 legend; (2) the controls' partial tau is -0.17 in
# the Results and -0.18 in Table S2; (3) the SICI group test is BF+0 in the Results and Table S2 and
# BF-0 in the Figure 2 legend, with the same value; (4) 9.3% of controls with anosmia is not a whole
# number of 35 subjects; (5) the Results write model 2's direct effect as SICI -> SST-12, where
# Table S2 has SST-12 -> SICI. Table S2 is followed.
#
# Quote check: every quote is found by tools/claims_check.py. It reports the p-values read from the
# Table S2 picture as "VALUE NOT FOUND", since that table is not in the text; each was confirmed by
# reading the picture.
schema_version: 2
paper: doi:10.1002/mds.30171
claims:
- id: tables1-groups-matched
  statement: Patients and healthy controls were matched for age (58.0 against 57.4 years) and gender
    (17 of 45 against 15 of 35 women).
  source: Methods, Subjects, paragraph 1; Table S1; Table S2, rows Gender and Age
  quote: We studied 45 patients (17 females; age [mean ± standard deviation], 58.0 ± 10.3 years] with
    early‐to‐mid‐stage PD (UK Brain Bank criteria) and 35 age‐matched and gender‐matched healthy
    controls (15 females; age, 57.4 ± 12.0 years)
  statistics:
  - about: age, patients against controls
    test: unpaired t-test
    statistic: t(78) = -0.27, BF10 = 0.24
    p: 0.789
    n: 45 patients and 35 controls
  - about: gender, patients against controls
    test: unpaired t-test
    statistic: t(78) = 0.46, BF10 = 0.26
    p: 0.65
    n: 45 patients and 35 controls
  expected:
  - quantity: mean age, patients
    value: 58.0
    tolerance: 5.8
    unit: years
  - quantity: mean age, controls
    value: 57.4
    tolerance: 5.7
    unit: years
  criterion: A claim of absence. Two-tailed unpaired tests [T] on age and on gender as a 0/1 variable
    (Data S1, Statistical analyses 1, says binary variables were compared with t-tests). Reproduced
    when BF10 is below 1 for both; partially reproduced when it is for one; not reproduced
    otherwise.
- id: tables2-rmt-test-amplitude-similar
  statement: Resting motor threshold and the amplitude of the MEP to the test stimulus alone did not
    differ between patients and controls (RMT 47.1 against 46.3% of stimulator output; test MEP 1.47
    against 1.35 mV).
  source: Table S2, rows RMT mean and TEST 1mV mean
  inferred: Read from two rows of Table S2, which label them moderate and anecdotal evidence of
    absence; no sentence of the paper states it.
  statistics:
  - about: RMT, patients against controls
    test: unpaired t-test
    statistic: t(78) = -0.49 as printed, BF+0 = 0.26
    p: 0.623
    n: 45 patients and 35 controls
  - about: test MEP amplitude, patients against controls
    test: unpaired t-test
    statistic: t(78) = 0.92, BF+0 = 0.54
    p: 0.36
    n: 45 patients and 35 controls
  expected:
  - quantity: mean RMT, patients
    value: 47.14
    tolerance: 4.7
    unit: "% of maximum stimulator output"
  - quantity: mean RMT, controls
    value: 46.3
    tolerance: 4.6
    unit: "% of maximum stimulator output"
  - quantity: mean test MEP amplitude, patients
    value: 1.47
    tolerance: 0.15
    unit: mV
  - quantity: mean test MEP amplitude, controls
    value: 1.35
    tolerance: 0.14
    unit: mV
  criterion: A claim of absence. Per subject, RMT and the mean TS-alone MEP amplitude [M]. Table S2
    calls both "mean" without saying of what; they are read as the mean of the two hemispheres, as
    for SICI. One-tailed unpaired tests [T], patients higher (BF+0). Reproduced when both Bayes
    factors are below 1; partially reproduced when one is; not reproduced otherwise.
- id: fig2ab-isi-similar
  statement: SICI was similar with the conditioning stimulus 2 or 3 ms before the test stimulus, in
    patients (BFincl = 0.22) and in controls (BFincl = 0.25).
  source: Results, Cortical Disinhibition, paragraph 1; Figure 2A and 2B; Table S2, rows SICI 2ms/3ms
  quote: 'both in the patient group (two‐way repeated‐measures ANOVA: 2 ms vs. 3 ms, F (1, 44)<0.1,
    BF incl = 0.22 ... and in healthy controls (2 ms vs. 3 ms, F (1, 34)=0.1, BF incl = 0.25'
  statistics:
  - about: 2 ms against 3 ms, patients
    test: two-way repeated-measures ANOVA
    statistic: F(1, 44) = 8.16E-04, BFincl = 0.22
    p: 0.977
    n: 45 patients
  - about: 2 ms against 3 ms, controls
    test: two-way repeated-measures ANOVA
    statistic: F(1, 34) = 0.12, BFincl = 0.25
    p: 0.732
    n: 35 controls
  expected:
  - quantity: mean SICI at 2 ms, patients
    value: -40.09
    tolerance: 4.0
    unit: "%"
  - quantity: mean SICI at 3 ms, patients
    value: -39.89
    tolerance: 4.0
    unit: "%"
  - quantity: mean SICI at 2 ms, controls
    value: -59.63
    tolerance: 6.0
    unit: "%"
  - quantity: mean SICI at 3 ms, controls
    value: -57.48
    tolerance: 5.7
    unit: "%"
  criterion: A claim of absence. SICI [M] per interval and hemisphere, not pooled; in each group, a
    two-way repeated-measures ANOVA [A] with interval (2, 3 ms) and hemisphere (more against less
    affected in patients, dominant against non-dominant in controls), both readings of the subject
    terms. The effect is the main effect of interval. Reproduced when BFincl is below 1 in both
    groups; partially reproduced when it is in one; not reproduced otherwise. If the hemisphere
    labels are not available, left and right stand in for them; the main effect of interval averages
    over hemispheres, so its F does not depend on the labels.
- id: fig2-hemispheres-similar
  statement: SICI did not differ between hemispheres, in patients (more-affected -35.2%, less-affected
    -44.7%) or in controls (dominant against non-dominant), with anecdotal evidence of absence.
  source: Results, Cortical Disinhibition, paragraphs 1 and 3; Table S2, rows SICI ND/D HC and SICI
    MA/LA PD
  quote: 'more‐affected vs. less‐affected, F (1, 44)=1.4, BF incl = 0.41 ... dominant vs.
    non‐dominant, F (1, 34)=2.8, BF incl = 0.78 ... There was anecdotal evidence of absence of
    difference between SICI on the more‐affected hemisphere (−35.2 ± 48.2%) compared with the
    less‐affected hemisphere (−44.7 ± 57.7%; paired t ‐test BF +0 = 0.54'
  statistics:
  - about: more-affected against less-affected hemisphere, patients
    test: two-way repeated-measures ANOVA
    statistic: F(1, 44) = 1.39, BFincl = 0.41
    p: 0.245
    n: 45 patients
  - about: dominant against non-dominant hemisphere, controls
    test: two-way repeated-measures ANOVA
    statistic: F(1, 34) = 2.77, BFincl = 0.78
    p: 0.105
    n: 35 controls
  expected:
  - quantity: mean SICI, more-affected hemisphere, patients
    value: -35.15
    tolerance: 3.5
    unit: "%"
  - quantity: mean SICI, less-affected hemisphere, patients
    value: -44.65
    tolerance: 4.5
    unit: "%"
  - quantity: mean SICI, dominant hemisphere, controls
    value: -53.99
    tolerance: 5.4
    unit: "%"
  - quantity: mean SICI, non-dominant hemisphere, controls
    value: -62.97
    tolerance: 6.3
    unit: "%"
  criterion: A claim of absence. The main effect of hemisphere in the ANOVAs of fig2ab-isi-similar
    [A], and in patients a one-tailed paired t-test [T] of SICI pooled over intervals [M],
    more-affected less inhibited (BF+0, printed 0.54). The more-affected hemisphere is read as the
    one contralateral to the more-affected body side, as MEPs are recorded from the contralateral
    FDI (Figure 1 legend). Reproduced when the three Bayes factors are below 1; partially
    reproduced when they are in one group only; not reproduced otherwise.
- id: fig2c-sici-reduced-in-pd
  statement: Patients had less short-interval intracortical inhibition than healthy controls (-39.9
    against -58.5%), with moderate evidence (BF+0 = 3.3).
  source: Results, Cortical Disinhibition, paragraph 2; Figure 2C; Table S2, row SICI mean
  quote: 'We confirmed with moderate evidence the expected difference in SICI between patients (−39.9 ±
    45.8%) and healthy controls (−58.5 ± 25.4%; t ‐test: BF +0 = 3.3'
  statistics:
  - test: unpaired t-test
    statistic: t(78) = 2.16, BF+0 = 3.33
    p: 0.034
    n: 45 patients and 35 controls
  expected:
  - quantity: mean SICI, patients
    value: -39.9
    tolerance: 4.0
    unit: "%"
  - quantity: mean SICI, controls
    value: -58.5
    tolerance: 5.9
    unit: "%"
  criterion: Subject SICI [M], one-tailed unpaired t-test [T], patients less inhibited (BF+0), all 80
    subjects (the outlier [O] included, as n = 45 and 35). Reproduced when both means are within
    tolerance and BF+0 is above 3; partially reproduced when patients are less inhibited and BF+0
    is above 1 but one of these fails; not reproduced otherwise.
- id: fig2d-sici-updrs-no-correlation
  statement: Cortical disinhibition did not correlate with motor severity (MDS-UPDRS-III) in patients
    (r = 0.15, tau = 0.13).
  source: Results, Cortical Disinhibition, paragraph 3; Figure 2D; Table S2, row SICI - UPDRS
  quote: In our patients we did not find evidence of correlation between cortical disinhibition and the
    severity of motor features, as measured by MDS‐UPDRS‐III scores (Pearson r = 0.15, BF +0 = 0.49;
    Kendall's tau = 0.13, BF +0 = 0.73
  statistics:
  - about: Pearson
    test: Pearson correlation
    statistic: r = 0.15, BF+0 = 0.49
    p: 0.328
    ci:
      level: 0.95
      low: -0.15
      high: 0.42
    n: 45 patients
  - about: Kendall
    test: Kendall correlation
    statistic: tau = 0.13, BF+0 = 0.73
    p: 0.221
    ci:
      level: 0.95
      low: -0.03
      high: 0.29
    n: 45 patients
  expected:
  - quantity: Pearson r, SICI and MDS-UPDRS-III
    value: 0.15
    tolerance: 0.27
  - quantity: Kendall tau, SICI and MDS-UPDRS-III
    value: 0.13
    tolerance: 0.16
  criterion: A claim of absence. Subject SICI [M] against total MDS-UPDRS-III in the 45 patients, one-tailed
    positive [C], outlier included (n = 45 in Table S2). "No evidence" is a Bayes factor that does
    not pass 3, the paper's bound for moderate evidence. Reproduced when both BF+0 are at most 3;
    not reproduced when either is above 3. Whether each is below 1, as printed, is reported.
- id: sici-lateralized-updrs-no-correlation
  statement: SICI of the more-affected or the less-affected hemisphere did not correlate clearly with
    the lateralized MDS-UPDRS-III score, the evidence running from moderate for absence to anecdotal
    for presence.
  source: Results, Cortical Disinhibition, paragraph 3; Data S1, Supplementary Results, Correlations
    between hemispheric SICI and lateralized MDS-UPDRS-III
  quote: The correlation ranged between moderate‐evidence‐of‐absence and anecdotal‐evidence‐of‐presence
    when separately correlating cortical disinhibition and lateralized MDS‐UPDRS‐III scores for either
    the more‐affected hemisphere (Pearson r = 0.06, BF +0 = 0.26; Kendall's tau = −0.02, BF +0 = 0.17;
    n = 45) or the less‐affected hemisphere (Pearson r = 0.15, BF +0 = 0.48; Kendall's tau = 0.19, BF
    +0 = 1.99; n = 45)
  criterion: A claim of absence. Per hemisphere, SICI pooled over intervals [M] against the lateralized
    MDS-UPDRS-III, 45 patients, one-tailed positive [C]. The paper does not define the lateralized
    score. The readings are (a) a lateralized score as deposited; (b) the sum of the side-scored items
    of Part III for the body side contralateral to the hemisphere. Reproduced when all four BF+0
    are at most 3; not reproduced when any is above 3. The coefficients are shown beside the
    printed ones.
- id: fig3a-sst12-lower-in-pd
  statement: Patients had lower SST-12 olfactory scores than controls (6.6 against 9.3), with extreme
    evidence (BF-0 = 8.0 x 10^4).
  source: Results, Olfactory Dysfunction, paragraph 2; Figure 3A; Table S2, row STT-12
  quote: 'We found the expected olfactory dysfunction in PD, observing with extreme evidence lower
    SST‐12 scores in patients (6.6 ± 2.5) compared with controls (9.3 ± 1.6; t ‐test: BF −0 = 8.0 × 10
    4'
  statistics:
  - test: unpaired t-test
    statistic: t(78) = -5.60, BF-0 = 7.98E+04
    p: 0.001
    p_relation: "<"
    n: 45 patients and 35 controls
  expected:
  - quantity: mean SST-12 score, patients
    value: 6.6
    tolerance: 0.66
    unit: points
  - quantity: mean SST-12 score, controls
    value: 9.3
    tolerance: 0.93
    unit: points
  criterion: One-tailed unpaired t-test [T] on the total scores, patients lower. Reproduced when both
    means are within tolerance and BF-0 is above 100; partially reproduced when BF-0 is above 3 but
    one of these fails; not reproduced otherwise.
- id: fig3b-deficit-not-item-specific
  statement: Some SST-12 odours were harder than others for both groups, and patients scored lower
    overall, but the deficit was not specific to individual odours (group x items BFincl = 0.007).
  source: Results, Olfactory Dysfunction, paragraph 2; Figure 3B; Table S2, rows Sniff sub-items
  quote: 'Even though some subitems were clearly more challenging to discriminate than others for both
    groups (two‐way ANOVA, items [repeated measures]: F(11,726) = 7.5, BF incl = 4.2 × 10 9 ), the
    overall effect of the disease (group [independent measures]: F (1, 66)=31.4, BF incl = 8.2 × 10 3 )
    was not specific for individual subitems (group × items: F(11,726) = 0.8, BF incl = 0.007)'
  statistics:
  - about: items
    test: two-way ANOVA
    statistic: F(11, 726) = 7.511, BFincl = 4.23E+09
    p: 0.001
    p_relation: "<"
    n: 33 patients and 35 controls
  - about: group
    test: two-way ANOVA
    statistic: F(1, 66) = 31.42, BFincl = 8.23E+03
    p: 0.001
    p_relation: "<"
    n: 33 patients and 35 controls
  - about: group x items
    test: two-way ANOVA
    statistic: F(11, 726) = 0.82, BFincl = 0.007
    p: 0.625
    n: 33 patients and 35 controls
  criterion: Correct (1) or wrong (0) per odour for the subjects with subitems (33 patients, 35
    controls); two-way ANOVA [A] with items repeated and group between subjects. Reproduced when
    BFincl is above 100 for items and for group and below 1/3 for the interaction; partially
    reproduced when the interaction is below 1/3 and only one main effect passes 100; not reproduced
    otherwise. The interaction is a claim of absence, judged on this test alone.
- id: anosmia-proportions
  statement: Anosmia (SST-12 of 6 or less) was present in 51.1% of patients and 9.3% of controls.
  source: Discussion, Olfactory Dysfunction, paragraph 1
  quote: a substantial subset of our patients (51.1%) displayed anosmia (SST‐12 ≤ 6) 27 compared with
    only 9.3% of our healthy subjects
  expected:
  - quantity: patients with SST-12 of 6 or less
    value: 51.1
    tolerance: 5.1
    unit: "%"
  - quantity: controls with SST-12 of 6 or less
    value: 9.3
    tolerance: 0.93
    unit: "%"
  criterion: Share of all 45 patients and all 35 controls with a total score of 6 or less. The
    printed 9.3% is no whole number of 35 controls; 3 of 35 is 8.6%, inside the tolerance.
    Reproduced when both shares are within tolerance; partially reproduced when only the patients'
    share is; not reproduced otherwise.
- id: fig3c-sst12-updrs-no-correlation
  statement: Olfactory scores did not correlate with motor severity (MDS-UPDRS-III) in patients (r =
    -0.16, tau = -0.07).
  source: Results, Olfactory Dysfunction, paragraph 3; Figure 3C; Table S2, row SST-12 - UPDRS
  quote: We did not find evidence of correlation between olfactory dysfunction and the severity of motor
    features (Pearson r = −0.16, BF −0 = 0.55; Kendall's tau = −0.07, BF −0 = 0.35
  statistics:
  - about: Pearson
    test: Pearson correlation
    statistic: r = -0.16, BF-0 = 0.55
    p: 0.284
    ci:
      level: 0.95
      low: -0.44
      high: 0.14
    n: 45 patients
  - about: Kendall
    test: Kendall correlation
    statistic: tau = -0.07, BF-0 = 0.35
    p: 0.54
    ci:
      level: 0.95
      low: -0.28
      high: 0.14
    n: 45 patients
  expected:
  - quantity: Pearson r, SST-12 and MDS-UPDRS-III
    value: -0.16
    tolerance: 0.28
  - quantity: Kendall tau, SST-12 and MDS-UPDRS-III
    value: -0.07
    tolerance: 0.21
  criterion: A claim of absence. SST-12 against total MDS-UPDRS-III in the 45 patients, one-tailed
    negative [C]. Reproduced when both BF-0 are at most 3; not reproduced when either is above 3,
    as in fig2d-sici-updrs-no-correlation. Whether each is below 1, as printed, is reported.
- id: fig4a-sici-sst12-all
  statement: Across all subjects, greater cortical disinhibition went with lower olfactory scores (r =
    -0.50 without one outlier, tau = -0.34 with it), with extreme evidence.
  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 1;
    Figure 4A; Table S2, row SICI - SST-12, All
  quote: we found strong‐to‐extreme evidence that SICI and SST‐12 scores were negatively correlated,
    namely that greater disinhibition corresponded to greater olfactory dysfunction, both considering
    all subjects (Pearson's r = −0.50, BF −0 = 1.2 × 10 4 , excluding one outlier; Kendall's tau =
    −0.34, BF −0 = 3.9 × 10 3 , with the outlier
  statistics:
  - about: Pearson, without the outlier
    test: Pearson correlation
    statistic: r = -0.50, BF-0 = 1.18E+04
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -0.65
      high: -0.31
    n: 79 subjects
  - about: Kendall, with the outlier
    test: Kendall correlation
    statistic: tau = -0.34, BF-0 = 3.92E+03
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -0.46
      high: -0.21
    n: 80 subjects
  expected:
  - quantity: Pearson r, SICI and SST-12, all subjects without the outlier
    value: -0.5
    tolerance: 0.15
  - quantity: Kendall tau, SICI and SST-12, all subjects
    value: -0.34
    tolerance: 0.12
  criterion: Subject SICI [M] against SST-12, one-tailed negative [C], outlier as in [O]. Reproduced
    when both coefficients are within tolerance and both BF-0 are above 100; partially reproduced
    when both are negative with BF-0 above 3; not reproduced otherwise. Pearson's r with the outlier
    is shown as a variant.
- id: fig4b-sici-sst12-patients
  statement: In patients alone, greater cortical disinhibition went with lower olfactory scores (r =
    -0.45 without the outlier, tau = -0.32 with it), with very strong evidence.
  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 1;
    Figure 4B; Table S2, row SICI - SST-12, PD
  quote: we found strong‐to‐extreme evidence that SICI and SST‐12 scores were negatively correlated ...
    only patients (Pearson's r = −0.45 without outlier, BF −0 = 35.2; Kendall's tau = −0.32 with
    outlier, BF −0 = 41.6
  statistics:
  - about: Pearson, without the outlier
    test: Pearson correlation
    statistic: r = -0.45, BF-0 = 35.18
    p: 0.002
    ci:
      level: 0.95
      low: -0.66
      high: -0.18
    n: 44 patients
  - about: Kendall, with the outlier
    test: Kendall correlation
    statistic: tau = -0.32, BF-0 = 41.57
    p: 0.003
    ci:
      level: 0.95
      low: -0.52
      high: -0.12
    n: 45 patients
  expected:
  - quantity: Pearson r, SICI and SST-12, patients without the outlier
    value: -0.45
    tolerance: 0.21
  - quantity: Kendall tau, SICI and SST-12, patients
    value: -0.32
    tolerance: 0.2
  criterion: As fig4a-sici-sst12-all, in patients. Reproduced when both coefficients are within
    tolerance and both BF-0 are above 10 (the "strong" of the quoted sentence); partially
    reproduced when both are negative with BF-0 above 3; not reproduced otherwise.
- id: fig4c-sici-sst12-controls
  statement: In healthy controls alone, less cortical inhibition went with lower olfactory scores (r =
    -0.50, tau = -0.30).
  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 1;
    Figure 4C; Table S2, row SICI - SST-12, HC
  quote: we found strong‐to‐extreme evidence that SICI and SST‐12 scores were negatively correlated ...
    or only healthy controls (Pearson's r = −0.50, BF −0 = 34.9; Kendall's tau = −0.30, BF −0 = 9.9
  statistics:
  - about: Pearson
    test: Pearson correlation
    statistic: r = -0.50, BF-0 = 34.92
    p: 0.002
    ci:
      level: 0.95
      low: -0.71
      high: -0.2
    n: 35 controls
  - about: Kendall
    test: Kendall correlation
    statistic: tau = -0.30, BF-0 = 9.86
    p: 0.017
    ci:
      level: 0.95
      low: -0.55
      high: -0.05
    n: 35 controls
  expected:
  - quantity: Pearson r, SICI and SST-12, controls
    value: -0.5
    tolerance: 0.21
  - quantity: Kendall tau, SICI and SST-12, controls
    value: -0.3
    tolerance: 0.25
  criterion: Subject SICI [M] against SST-12 in the 35 controls, one-tailed negative [C]. The paper
    calls the evidence strong, but its Kendall value, 9.9, is just under its own bound of 10.
    Reproduced when both coefficients are within tolerance, BF-0 is above 10 for Pearson and above 3
    for Kendall; partially reproduced when both are negative and one BF-0 is above 3; not
    reproduced otherwise.
- id: fig4d-sici-sst12-levodopa-naive
  statement: In the 20 levodopa-naive patients, greater cortical disinhibition went with lower
    olfactory scores (r = -0.52, tau = -0.42), with moderate to strong evidence.
  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 3;
    Figure 4D; Table S2, row SICI - SST-12, LN-PD
  quote: The correlation between cortical disinhibition and olfactory dysfunction was also confirmed,
    with moderate‐to‐strong evidence, when considering only levodopa‐naïve patients ( n = 20; Pearson's
    r = −0.52, BF −0 = 7.0; Kendall's tau = −0.42, BF −0 = 13.9
  statistics:
  - about: Pearson
    test: Pearson correlation
    statistic: r = -0.52, BF-0 = 6.96
    p: 0.02
    ci:
      level: 0.95
      low: -0.78
      high: -0.01
    n: 20 levodopa-naive patients
  - about: Kendall
    test: Kendall correlation
    statistic: tau = -0.42, BF-0 = 13.91
    p: 0.012
    ci:
      level: 0.95
      low: -0.68
      high: -0.16
    n: 20 levodopa-naive patients
  expected:
  - quantity: Pearson r, SICI and SST-12, levodopa-naive patients
    value: -0.52
    tolerance: 0.26
  - quantity: Kendall tau, SICI and SST-12, levodopa-naive patients
    value: -0.42
    tolerance: 0.26
  criterion: Subject SICI [M] against SST-12 in the 20 levodopa-naive patients, one-tailed negative
    [C]; all 20 are used for both coefficients (n = 20 in Table S2). Reproduced when both
    coefficients are within tolerance and both BF-0 are above 3; partially reproduced when both are
    negative and one BF-0 is above 3; not reproduced otherwise.
- id: figs1a-sst12-age-controls
  statement: In healthy controls, olfactory scores fell with age (r = -0.68, tau = -0.52), with extreme
    evidence.
  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 2;
    Figure S1A; Table S2, row SST-12 - Age, HC
  quote: Expectedly, we found extreme evidence for a negative correlation between SST‐12 scores and age
    in healthy subjects (Pearson's r = −0.68, BF −0 = 5.7 × 10 3 ; Kendall's tau = −0.52, BF −0 = 4.7 ×
    10 3
  statistics:
  - about: Pearson
    test: Pearson correlation
    statistic: r = -0.68, BF-0 = 5.69E+03
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -0.82
      high: -0.42
    n: 35 controls
  - about: Kendall
    test: Kendall correlation
    statistic: tau = -0.52, BF-0 = 4.74E+03
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -0.69
      high: -0.35
    n: 35 controls
  expected:
  - quantity: Pearson r, SST-12 and age, controls
    value: -0.68
    tolerance: 0.14
  - quantity: Kendall tau, SST-12 and age, controls
    value: -0.52
    tolerance: 0.17
  criterion: SST-12 against age, one-tailed negative [C]. Reproduced when both coefficients are within
    tolerance and both BF-0 are above 100; partially reproduced when both are negative with BF-0
    above 3; not reproduced otherwise.
- id: figs1b-sst12-age-patients
  statement: In patients there was no evidence that olfactory scores fell with age (r = -0.24, tau =
    -0.17).
  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 2;
    Figure S1B; Table S2, row SST-12 - Age, PD
  quote: but there was absence of evidence in patients (Pearson's r = −0.24, BF −0 = 1.2; Kendall's tau
    = −0.17, BF −0 = 1.5
  statistics:
  - about: Pearson
    test: Pearson correlation
    statistic: r = -0.24, BF-0 = 1.15
    p: 0.116
    ci:
      level: 0.95
      low: -0.5
      high: 0.06
    n: 45 patients
  - about: Kendall
    test: Kendall correlation
    statistic: tau = -0.17, BF-0 = 1.46
    p: 0.111
    ci:
      level: 0.95
      low: -0.39
      high: 0.04
    n: 45 patients
  expected:
  - quantity: Pearson r, SST-12 and age, patients
    value: -0.24
    tolerance: 0.26
  - quantity: Kendall tau, SST-12 and age, patients
    value: -0.17
    tolerance: 0.21
  criterion: A claim of absent evidence, not of evidence for absence. SST-12 against age in the 45
    patients, one-tailed negative [C]. Reproduced when both BF-0 are at most 3; not reproduced when
    either is above 3.
- id: figs1c-sici-age-controls
  statement: In healthy controls, SICI weakened slightly with age (r = 0.41, tau = 0.30), with moderate
    evidence.
  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 2;
    Figure S1C; Table S2, row SICI - Age, HC
  quote: SICI did slightly correlate with age in the control group (Pearson's r = 0.41, BF 10 = 4.0;
    Kendall's tau = 0.30, BF 10 = 4.9
  statistics:
  - about: Pearson
    test: Pearson correlation
    statistic: r = 0.41, BF10 = 3.99
    p: 0.013
    ci:
      level: 0.95
      low: 0.09
      high: 0.66
    n: 35 controls
  - about: Kendall
    test: Kendall correlation
    statistic: tau = 0.30, BF10 = 4.86
    p: 0.013
    ci:
      level: 0.95
      low: 0.06
      high: 0.54
    n: 35 controls
  expected:
  - quantity: Pearson r, SICI and age, controls
    value: 0.41
    tolerance: 0.25
  - quantity: Kendall tau, SICI and age, controls
    value: 0.3
    tolerance: 0.24
  criterion: Subject SICI [M] against age, two-tailed [C]. Reproduced when both coefficients are within
    tolerance and both BF10 are above 3; partially reproduced when both are positive and one BF10 is
    above 3; not reproduced otherwise.
- id: figs1d-sici-age-patients
  statement: In patients SICI did not correlate with age (r = 0.15, tau = 0.23).
  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 2;
    Figure S1D; Table S2, row SICI - Age, PD
  quote: SICI did slightly correlate with age in the control group ... but not in patients (Pearson's r
    = 0.15, BF 10 = 0.29; Kendall's tau = 0.23, BF 10 = 2.0
  statistics:
  - about: Pearson
    test: Pearson correlation
    statistic: r = 0.15, BF10 = 0.29
    p: 0.331
    ci:
      level: 0.95
      low: -0.15
      high: 0.42
    n: 45 patients
  - about: Kendall
    test: Kendall correlation
    statistic: tau = 0.23, BF10 = 1.95
    p: 0.031
    ci:
      level: 0.95
      low: 0.02
      high: 0.43
    n: 45 patients
  expected:
  - quantity: Pearson r, SICI and age, patients
    value: 0.15
    tolerance: 0.27
  - quantity: Kendall tau, SICI and age, patients
    value: 0.23
    tolerance: 0.2
  criterion: A claim of absence. Subject SICI [M] against age in the 45 patients, two-tailed [C],
    outlier included (n = 45 in Table S2). Judged on the Bayes factors, the paper's test, though the
    frequentist p of Kendall's tau in Table S2 is 0.031. Reproduced when both BF10 are at most 3;
    not reproduced when either is above 3.
- id: partial-age-sici-sst12-all-and-patients
  statement: The correlation between cortical disinhibition and olfactory scores held after
    partialling out age, across all subjects (r = -0.44, tau = -0.29) and in patients (r = -0.41, tau
    = -0.29).
  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 2;
    Table S2, rows SICI - SST-12 (partializing for age), All and PD
  quote: the correlation between cortical disinhibition and olfactory dysfunction was maintained, with
    strong‐to‐extreme evidence, when partializing for age, both for all subjects (Pearson's r = −0.44,
    BF −0 = 727.2 without outlier; Kendall's tau = −0.29, BF −0 = 307.1 with outlier) and only patients
    (Pearson's r = −0.41, BF −0 = 15.1 without outlier; Kendall's tau = −0.29, BF −0 = 17.9 with
    outlier)
  statistics:
  - about: all subjects, partial Pearson, without the outlier
    test: Pearson partial correlation
    statistic: r = -0.44, BF-0 = 727.16
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -0.6
      high: -0.27
    n: 79 subjects
  - about: all subjects, partial Kendall, with the outlier
    test: Kendall partial correlation
    statistic: tau = -0.29, BF-0 = 307.07
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -0.42
      high: -0.15
    n: 80 subjects
  - about: patients, partial Pearson, without the outlier
    test: Pearson partial correlation
    statistic: r = -0.41, BF-0 = 15.07
    p: 0.006
    ci:
      level: 0.95
      low: -0.64
      high: -0.16
    n: 44 patients
  - about: patients, partial Kendall, with the outlier
    test: Kendall partial correlation
    statistic: tau = -0.29, BF-0 = 17.92
    p: 0.005
    ci:
      level: 0.95
      low: -0.49
      high: -0.09
    n: 45 patients
  expected:
  - quantity: partial Pearson r, all subjects without the outlier
    value: -0.44
    tolerance: 0.16
  - quantity: partial Kendall tau, all subjects
    value: -0.29
    tolerance: 0.13
  - quantity: partial Pearson r, patients without the outlier
    value: -0.41
    tolerance: 0.23
  - quantity: partial Kendall tau, patients
    value: -0.29
    tolerance: 0.2
  criterion: Partial correlations of subject SICI [M] and SST-12 given age [P], one-tailed negative,
    outlier as in [O]. Reproduced when the four coefficients are within tolerance and BF-0 is above
    100 for all subjects and above 10 for patients; partially reproduced when all four are negative
    with BF-0 above 3; not reproduced otherwise.
- id: partial-age-sici-sst12-controls
  statement: In healthy controls the evidence for the correlation became anecdotal after partialling
    out age (r = -0.32, tau = -0.17).
  source: Results, Correlation between Cortical Disinhibition and Olfactory Dysfunction, paragraph 2;
    Table S2, row SICI - SST-12 (partializing for age), HC
  quote: whereas the evidence became anecdotal in healthy controls (Pearson's r = −0.32, BF −0 = 2.2;
    Kendall's tau = −0.17, BF −0 = 1.2)
  statistics:
  - about: partial Pearson
    test: Pearson partial correlation
    statistic: r = -0.32, BF-0 = 2.18
    p: 0.063
    ci:
      level: 0.95
      low: -0.58
      high: 0.04
    n: 35 controls
  - about: partial Kendall
    test: Kendall partial correlation
    statistic: tau = -0.18 (-0.17 in the Results), BF-0 = 1.19
    p: 0.139
    ci:
      level: 0.95
      low: -0.42
      high: 0.07
    n: 35 controls
  expected:
  - quantity: partial Pearson r, controls
    value: -0.32
    tolerance: 0.26
  - quantity: partial Kendall tau, controls
    value: -0.17
    tolerance: 0.24
  criterion: As partial-age-sici-sst12-all-and-patients, in the 35 controls. Reproduced when both
    coefficients are within tolerance and both BF-0 lie between 1/3 and 3 (anecdotal); partially
    reproduced when one BF-0 does; not reproduced otherwise.
- id: fig5a-pd-not-moderator-sici-predicts-sst12
  statement: Disease status did not moderate the prediction of olfactory scores from SICI (SICI x group
    BFincl = 0.14 with the outlier, 0.07 without).
  source: Results, Moderation and Mediation Analyses, paragraph 2; Figure 5A; Table S2, row Moderation
  quote: 'The disease did not act as a moderator for the ability of SICI to predict SST‐12 scores, with
    moderate‐to‐strong evidence of absence (SICI × group: with outlier, BF incl = 0.14; without outlier,
    BF incl = 0.07)'
  statistics:
  - about: SICI x group, with the outlier
    test: linear regression, interaction term
    statistic: t = 0.18, BFincl = 0.14
    p: 0.86
    n: 80 subjects
  - about: SICI x group, without the outlier
    test: linear regression, interaction term
    statistic: t = 0.03, BFincl = 0.07
    p: 0.98
    n: 79 subjects
  criterion: A claim of absence. Regression [R] of SST-12 on subject SICI [M], age, group and SICI x
    group, with and without the outlier [O], under each reading of the model set. Reproduced when
    BFincl of SICI x group is below 1/3 in both samples; partially reproduced when both are below 1
    but one is not below 1/3; not reproduced when either is above 1. If the readings of [R] disagree,
    the author adopts the one the paper best supports. The Figure 5 legend prints 0.05 without the
    outlier.
- id: fig5b-pd-not-moderator-sst12-predicts-sici
  statement: Disease status did not moderate the prediction of SICI from olfactory scores (SST-12 x
    group BFincl = 0.12 with the outlier, 0.11 without).
  source: Results, Moderation and Mediation Analyses, paragraph 2; Figure 5B; Table S2, row Moderation
  quote: 'Similar evidence was obtained when SST‐12 scores were used to predict SICI (SST‐12 × group:
    with outlier, BF incl = 0.12; without outlier, BF incl = 0.11'
  statistics:
  - about: SST-12 x group, with the outlier
    test: linear regression, interaction term
    statistic: t = -0.28, BFincl = 0.12
    p: 0.78
    n: 80 subjects
  - about: SST-12 x group, without the outlier
    test: linear regression, interaction term
    statistic: t = -0.56, BFincl = 0.11
    p: 0.58
    n: 79 subjects
  criterion: As fig5a-pd-not-moderator-sici-predicts-sst12, with subject SICI [M] as the outcome and
    SST-12, age, group and SST-12 x group as predictors [R], judged on BFincl of SST-12 x group by the
    same levels.
- id: fig5cd-indirect-effect-favours-model-1
  statement: The indirect effect through disease status favoured the model SICI to PD to SST-12 over the
    model SST-12 to PD to SICI, by a Bayes factor of 8.3 with the outlier and 11.9 without.
  source: Results, Moderation and Mediation Analyses, paragraph 3; Figure 5C and 5D; Table S2, row
    Mediation, Indirect effect
  quote: For the indirect effect, we obtained moderate‐to‐strong evidence favoring model 1 (ie, SICI −>
    PD −> SST‐12) compared with model 2 (ie, SST‐12 −> PD −> SICI) (with outlier, BF model1 vs. model2 =
    8.3; without outlier, BF model1 vs. model2 = 11.9)
  statistics:
  - about: model 1 indirect effect, with the outlier
    test: mediation analysis
    statistic: z = -2.02, BF-0 = 1.65
    p: 0.043
    n: 80 subjects
  - about: model 1 indirect effect, without the outlier
    test: mediation analysis
    statistic: z = -1.84, BF-0 = 1.19
    p: 0.066
    n: 79 subjects
  - about: model 2 indirect effect, with the outlier
    test: mediation analysis
    statistic: z = -0.52, BF-0 = 0.20
    p: 0.61
    n: 80 subjects
  - about: model 2 indirect effect, without the outlier
    test: mediation analysis
    statistic: z = 0.34, BF-0 = 0.10
    p: 0.73
    n: 79 subjects
  expected:
  - quantity: BF model 1 vs. model 2, indirect effect, with the outlier
    value: 8.3
    tolerance: 0.83
  - quantity: BF model 1 vs. model 2, indirect effect, without the outlier
    value: 11.9
    tolerance: 1.2
  criterion: Mediation [D] with subject SICI [M], with and without the outlier [O], under both readings
    of the standard errors. Reproduced when, under one reading, both ratios are within tolerance;
    partially reproduced when both ratios are above 3 (moderate evidence for model 1) but one is
    out of tolerance; not reproduced otherwise. The four z-values and BF-0 are shown beside the
    printed ones.
- id: fig5cd-direct-effect-equal
  statement: For the direct effect between SICI and SST-12 the data were equally likely under the two
    models (Bayes factor 1.0).
  source: Results, Moderation and Mediation Analyses, paragraph 3; Table S2, row Mediation, Direct
    effect
  quote: For the direct effect, the data were equally likely (ie, BF model1 vs. model2 = 1.0) under model
    1 (ie, SICI −> SST‐12) and model 2
  statistics:
  - about: direct effect, with the outlier, the same in both models
    test: mediation analysis
    statistic: z = -2.42 in both models, BF-0 = 3.76 in both
    p: 0.015
    n: 80 subjects
  - about: direct effect, without the outlier, both models
    test: mediation analysis
    statistic: z = -3.77 (model 1) and -3.76 (model 2), BF-0 = 134.4 and 138.7
    p: 0.001
    p_relation: "<"
    n: 79 subjects
  expected:
  - quantity: BF model 1 vs. model 2, direct effect, with the outlier
    value: 1.0
    tolerance: 0.1
  - quantity: BF model 1 vs. model 2, direct effect, without the outlier
    value: 0.97
    tolerance: 0.1
  criterion: Mediation [D], direct effects of SICI on SST-12 (model 1) and of SST-12 on SICI (model 2),
    with and without the outlier [O]. Reproduced when, under one reading of the standard errors, both
    ratios are within tolerance; partially reproduced when both lie between 1/3 and 3; not
    reproduced otherwise.
- id: supp-facilitation-not-increased
  statement: Intracortical facilitation (ICF) and short-interval intracortical facilitation (SICF) were
    not increased in patients (BF+0 = 0.22 and 0.11).
  source: Data S1, Supplementary Results, Analysis of ICF and SICF, paragraph 1
  quote: 'facilitation did not increase in PD patients compared to healthy controls, with moderate
    evidence of absence, for both ICF (t-test: BF+0=0.22) and SICF (BF+0=0.11)'
  criterion: A claim of absence. Subject ICF and SICF [M], averaged over hemispheres as SICI is, one-tailed
    unpaired t-test [T], patients higher. Reproduced when both BF+0 are below 1/3; partially
    reproduced when both are below 1 but one is not below 1/3; not reproduced when either is above 1.
- id: supp-icf-sst12-correlation
  statement: ICF correlated negatively with olfactory scores in patients (r = -0.39, tau = -0.24), with
    only anecdotal evidence across all subjects and none in controls.
  source: Data S1, Supplementary Results, Analysis of ICF and SICF, paragraph 2
  quote: For ICF, we found anecdotal evidence of correlation with olfactory dysfunction when considering
    all subjects (Pearson’s r=-0.25, BF-0=2.9; Kendall’s tau=-0.16, BF-0=2.2), moderate-to-strong
    evidence of correlation in patients (Pearson’s r=-0.39, BF-0=12.0; Kendall’s tau=-0.24, BF-0=5.5),
    and anecdotal evidence of absence of correlation in healthy controls (Pearson’s r=-0.14, BF-0=0.45;
    Kendall’s tau=-0.10, BF-0=0.47)
  expected:
  - quantity: Pearson r, ICF and SST-12, all subjects
    value: -0.25
    tolerance: 0.025
  - quantity: Kendall tau, ICF and SST-12, all subjects
    value: -0.16
    tolerance: 0.016
  - quantity: Pearson r, ICF and SST-12, patients
    value: -0.39
    tolerance: 0.039
  - quantity: Kendall tau, ICF and SST-12, patients
    value: -0.24
    tolerance: 0.024
  - quantity: Pearson r, ICF and SST-12, controls
    value: -0.14
    tolerance: 0.014
  - quantity: Kendall tau, ICF and SST-12, controls
    value: -0.1
    tolerance: 0.01
  criterion: Subject ICF [M] against SST-12, one-tailed negative [C]. The paper does not say whether the
    SICI outlier [O] was left out here. The readings are (a) all subjects for both coefficients; (b)
    without that patient for Pearson only, as for SICI; (c) without that patient for both.
    Reproduced when, under one reading, the six coefficients are within tolerance, both BF-0 are above
    3 in patients, between 1/3 and 3 across all subjects, and below 1 in controls; partially
    reproduced when these levels hold in patients and controls but another condition fails; not
    reproduced otherwise.
- id: supp-sicf-sst12-correlation
  statement: SICF did not correlate with olfactory scores across all subjects or in controls, with
    anecdotal to moderate evidence of a negative correlation in patients (r = -0.27, tau = -0.22).
  source: Data S1, Supplementary Results, Analysis of ICF and SICF, paragraph 3
  quote: For SICF, we found moderate evidence of absence of correlation with olfactory dysfunction when
    considering all subjects (Pearson’s r=-0.08, BF-0=0.27; Kendall’s tau=-0.05, BF-0=0.28),
    anecdotal-to-moderate evidence of correlation in patients (Pearson’s r=-0.27, BF-0=1.7; Kendall’s
    tau=-0.22, BF-0=3.5), and moderate evidence of absence of correlation in healthy controls
    (Pearson’s r=-0.01, BF-0=0.22; Kendall’s tau=-0.03, BF-0=0.27)
  criterion: Subject SICF [M] against SST-12, one-tailed negative [C], with the three readings of the
    outlier in supp-icf-sst12-correlation. Reproduced when, under one reading, both BF-0 are below 1/3
    across all subjects and in controls, and both are above 1 in patients with at least one above 3;
    partially reproduced when the two absences hold at BF-0 below 1 and the patients' coefficients are
    negative; not reproduced otherwise. The coefficients are shown beside the printed ones.
- id: supp-pd-not-moderator-facilitation
  statement: There was no evidence that disease status moderated the relation of ICF or SICF with
    olfactory scores, in either direction (BFincl from 0.39 to 0.91).
  source: Data S1, Supplementary Results, Analysis of ICF and SICF, paragraphs 2 and 3
  quote: moderation analysis did not provide evidence that the disease affected the ability of ICF to
    predict SST-12 scores (ICF×group, BFincl=0.91) or viceversa (SST-12×group, BFincl=0.39) ...
    moderation analysis did not provide evidence that the disease affected the ability of SICF to
    predict SST-12 scores (SICF×group, BFincl=0.53) or vice versa (SST-12×group, BFincl=0.45)
  criterion: A claim of absence. Four regressions [R] as in fig5a and fig5b, with ICF or SICF [M] in
    place of SICI, judged on the interaction with group. Whether the SICI outlier [O] was left out is
    not stated; both readings are run. Reproduced when all four BFincl are at most 3; not reproduced
    when any is above 3. Whether each is below 1, as printed, is reported.
- id: supp-only-sici-predicts-sst12
  statement: With SICI, ICF and SICF together as predictors, only SICI predicted olfactory scores
    (BFincl = 1.8 x 10^3, against 0.78 for ICF and 0.65 for SICF), also with age and with group added.
  source: Data S1, Supplementary Results, Analysis of ICF and SICF, paragraph 4
  quote: SICI was the only neurophysiological variable that could predict SST-12, with extreme evidence
    (BFincl=1.8*103), whereas anecdotal evidence of absence of predictive ability was observed for ICF
    (BFincl =0.78) and SICF (BFincl=0.65). Adding age as a confounder, the evidence for SICI remained
    extreme (BFincl=363.4), while the evidence for ICF (BFincl=1.0) and SICF (BFincl=0.78) remained in
    the anecdotal range. Similarly, adding also group as a moderator (including the two-way interactions
    with the neurophysiological variables), the evidence for SICI remained very strong (BFincl=40.8),
    while the evidence for ICF (BFincl=2.7) and SICF (BFincl=0.9) remained in the anecdotal range
  criterion: Three regressions [R] of SST-12 in the 79 subjects without the outlier [O]. (1) SICI, ICF
    and SICF [M]; (2) the same with age; (3) the same with age, group and the products of group with
    each of the three measures. Age is run under both readings of [R]; for group in (3) the same two
    readings apply. Reproduced when, under one reading, BFincl of SICI is above 100 in (1) and (2) and
    above 30 in (3), and those of ICF and SICF are between 1/3 and 3 in all three; partially
    reproduced when SICI is above 3 in all three and ICF and SICF are at most 3 in all; not reproduced
    otherwise.
EOF
python tools/claims_check.py claims/ammann-2025.yaml paper/10.1002-mds.30171.txt
grep -nP "—|[Rr]ather" claims/ammann-2025.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/ammann-2025.yaml'))['claims']
for k in('quote','inferred','statistics','criterion','expected'):print(k,sum(k in x for x in c))
print(len(c),sum(len(x.get('statistics',[]))for x in c))
import re
ids={x['id'] for x in c}
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

All 29 quotes pass. The 64 flags are values that exist only in the Table S2 picture. I'll zoom into that picture to confirm them, and check each correlation tolerance against its interval.

**Agent calls Bash**

```bash
cat > "$TMPDIR/crop.py" <<'E'
import zlib,struct,os
T='/tmp/claude-1001/'
d=open(T+'x/word/media/image1.png','rb').read()
p=8;idat=b'';plte=None
while p<len(d):
    n,=struct.unpack('>I',d[p:p+4]);t=d[p+4:p+8];b=d[p+8:p+8+n];p+=12+n
    if t==b'IHDR':w,h,bd,ct,_,_,il=struct.unpack('>IIBBBBB',b)
    if t==b'IDAT':idat+=b
    if t==b'PLTE':plte=b
print(w,h,bd,ct,il)
bpp={0:1,2:3,3:1,4:2,6:4}[ct]; assert bd==8 and il==0
r=zlib.decompress(idat);s=w*bpp;prev=bytearray(s);rows=[]
for y in range(h):
    o=y*(s+1);f=r[o];c=bytearray(r[o+1:o+1+s])
    for i in range(s):
        a=c[i-bpp] if i>=bpp else 0;u=prev[i];q=prev[i-bpp] if i>=bpp else 0
        if f==1:c[i]=(c[i]+a)&255
        elif f==2:c[i]=(c[i]+u)&255
        elif f==3:c[i]=(c[i]+(a+u)//2)&255
        elif f==4:
            e=a+u-q;x,y_,z=abs(e-a),abs(e-u),abs(e-q);c[i]=(c[i]+(a if x<=y_ and x<=z else u if y_<=z else q))&255
    rows.append(c);prev=c
def crop(name,x0,x1,y0,y1,k=2):
    out=b''
    for y in range(y0,y1):
        l=b''
        for x in range(x0,x1):
            v=bytes(rows[y][x*bpp:x*bpp+bpp]); 
            if ct==3:v=plte[v[0]*3:v[0]*3+3]
            l+=v*k
        out+=(b'\0'+l)*k
    C=2 if ct==3 else ct
    ch=lambda t,b:struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
    open(T+name,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',(x1-x0)*k,(y1-y0)*k,8,C,0,0,0))+ch(b'IDAT',zlib.compress(out))+ch(b'IEND',b''))
X=w/2284
crop('a.png',int(620*X),int(1300*X),0,int(325*X))
crop('b.png',int(620*X),int(1300*X),int(335*X),int(650*X))
crop('c.png',int(620*X),int(1900*X),int(660*X),int(840*X),1)
E
python3 -I "$TMPDIR/crop.py"
python - <<'E'
import yaml
for c in yaml.safe_load(open('claims/ammann-2025.yaml'))['claims']:
    ci=[s for s in c.get('statistics',[]) if 'ci' in s]
    if ci:
        for s,e in zip(ci,c['expected']):
            n=min(e['value']-s['ci']['low'],s['ci']['high']-e['value'])
            if abs(n-e['tolerance'])>.0051: print(c['id'],e,round(n,3))
E
```

```
2284 918 8 2 0
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.png"
}
```

Result: no output.

**Agent**

The zoomed picture confirms every value. One last correction to the header wording.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/ammann-2025.yaml';s=open(p).read()
for a,b in [("It reports the p-values read from the\n# Table S2 picture","It reports p-values and interval\n# bounds read from the Table S2 picture"),
("The paper names\n#     the subject and gives no rule.","The paper gives\n#     these values and no rule for the exclusion.")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/ammann-2025.yaml paper/10.1002-mds.30171.txt | grep -v "VALUE NOT"; rm -r "$TMPDIR"/x "$TMPDIR"/[abc].png "$TMPDIR"/*.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The block was on the temp-file cleanup, which isn't needed, so I'll leave those files. I'll make only the header edit.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/ammann-2025.yaml';s=open(p).read()
for a,b in [("It reports the p-values read from the\n# Table S2 picture","It reports p-values and interval\n# bounds read from the Table S2 picture"),
("The paper names\n#     the subject and gives no rule.","The paper gives\n#     these values and no rule for the exclusion.")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/ammann-2025.yaml paper/10.1002-mds.30171.txt | grep -v "VALUE NOT"
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/ammann-2025.yaml` with 30 claims, and nothing a claim needed was missing from the paper. The quote checker finds all 29 quotes, but it still exits non-zero with 64 "VALUE NOT FOUND" flags. Those are p-values and interval bounds from Table S2, which exists only as a picture in the supplement. I confirmed each one against an enlarged copy of the picture.

**Text read**
- I read the published open-access article (PMC12160977), including the Methods, Data S1 and Tables S1 and S2.
- The main figures were not supplied as images, so I read only their legends.
- The paper links no code. I read the dataset's Zenodo title and description, and opened none of its files.

**Counts**

| Item | Claims |
|---|---|
| Total | 30 |
| With a quote | 29 |
| Marked `inferred` (motor threshold and test pulse size, Table S2 only) | 1 |
| With statistics (49 entries) | 23 |
| With expected values | 22 |
| With a criterion | 30 |

Bayes factors are judged by the paper's own evidence levels, except the mediation model ratios, which have expected values. The statistics hold the equivalent p-values from Table S2.

**Details the paper leaves open, with the readings named**
- **Bayesian ANOVA:** random slopes, or a random intercept only.
- **Regressions:** age in every model or as a candidate predictor (group too, in the joint regression). For the moderation models, only the tested interaction or all two-way interactions.
- **Mediation:** delta-method or bootstrap standard errors.
- **Lateralized UPDRS-III:** the deposited score, or the sum of side-scored items.
- **ICF and SICF (facilitation) analyses:** whether the SICI outlier was excluded.
- **One reading only:** no trial rejection is stated, so all trials are used. "Mean" motor threshold and test pulse size are read as the average of both hemispheres. The more-affected hemisphere is read as contralateral to the more-affected side.

**Inconsistencies in the paper, recorded in the file**
- The moderation Bayes factor without the outlier is 0.07 in the Results and Table S2, but 0.05 in the Figure 5 legend.
- The controls' partial tau is -0.17 in the Results and -0.18 in Table S2.
- The 9.3% of controls with anosmia is not a whole number out of 35 (3 of 35 is 8.6%).
- The direction label on the SICI group test differs between the Results and the Figure 2 legend.
- The direct effect for model 2 is written the wrong way round in the Results.

**For the author to check:** the Zenodo description does not mention age, gender, levodopa status, more-affected side, SST-12 subitems or lateralized UPDRS-III. Several claims need them.

A command to delete my temporary files was blocked, so they remain in `/tmp/claude-1001`, outside the repository.

## End of run

24 turns, 5 minutes, $1.69 at API prices, result: success.
