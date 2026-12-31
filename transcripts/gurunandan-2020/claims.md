# gurunandan-2020 · claims · run 52961152483

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims datasets 2>/dev/null | head -80; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls -la paper claims; wc paper/*.txt
```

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

Result: not kept, because it reads the paper's text.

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
 "limit": 420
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
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls papers/datasets/ | grep -i guru; cat papers/datasets/gurunandan-2020.yaml; cat schemas/claims.schema.json | head -c 9000; grep -l "^  datasets:" claims/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.0851-20.2020.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import json;print(json.dumps(json.load(open('schemas/claims.schema.json'))['\$defs']['statistic'],indent=1))"
```

```
{
 "type": "object",
 "additionalProperties": false,
 "anyOf": [
  {
   "required": [
    "p"
   ]
  },
  {
   "required": [
    "ci"
   ]
  }
 ],
 "properties": {
  "about": {
   "description": "What the test compares or the interval bounds, when the claim has more than one, e.g. 'GPi against VLa onset times'.",
   "type": "string"
  },
[... 57 more lines not kept]
```

**Agent**

The full text and Methods are here, with no supplement cited and no PDF. I'll check the archive titles and descriptions, and whether the paper links any code.

**Agent calls Bash**

```bash
grep -n -i -E "github|osf|openneuro|code avail|data avail|extended data|supplement|zenodo|gitlab" paper/*.txt | cut -c1-300
grep -n -i -A8 "openneuro" docs/archives.md | head -60
for d in ds003545 ds003542; do curl -sS -m 40 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' --data "{\"query\":\"{dataset(id:\\\"$d\\\"){id name latestSnapshot{tag readme description{Name ReferencesAndLinks DatasetDOI}}}}\"}"; echo; done
```

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7726546/",
 "prompt": "List verbatim any data availability or code availability statement, any links to GitHub/OSF/OpenNeuro, any supplementary or extended data, and the URLs of the figure images."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -l -E "^  datasets:" claims/*.yaml | head -20; sed -n 1,75p claims/balakrishnan-2025.yaml
```

```
claims/anderson-2025.yaml
claims/arbabi-2023.yaml
claims/balakrishnan-2025.yaml
claims/bezmaternykh-2021.yaml
claims/bjerke-2021.yaml
claims/carrier-2026.yaml
claims/chowdhury-2020.yaml
claims/costabile-2023.yaml
claims/domhof-2021.yaml
claims/du-2026.yaml
claims/fujisawa-2008.yaml
claims/gao-2018.yaml
claims/garcia-2025.yaml
claims/gillespie-2024.yaml
claims/grosmark-2016.yaml
claims/hires-2015.yaml
claims/howard-2022.yaml
claims/jacobsen-2022.yaml
claims/kim-2022.yaml
claims/kim-2023.yaml
[... 75 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -rn "claims_check" .github tools docs --include=* | grep -v "^tools/claims_check.py" | cut -c1-240; grep -rn -i "garbl\|printed as\|not found by the checker\|checker" claims/*.yaml | cut -c1-260 | head -12
```

```
tools/entry.py:255:    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
tools/entry.py:260:        claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
tools/entry.py:322:        reread = str(attempt.get("date") or "") < (lookup(claims_checked, attempt) or "")
docs/agents/claims-check.md:5:1. Run `python tools/claims_check.py {claims} paper/<text>.txt`: it validates the file and checks every quote word for word and every recorded p-value and interval against the text.
docs/agents/claims.md:7:Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the pap
docs/agents/answer.md:5:For each question not yet answered: check the claim against the paper and decide whether the claims file misreads it. Where it does, amend the claim (its statement, source, quote, expected values or criterion, as the
docs/pilot-notes/bardsley-2018-01.md:100:`claims_check.py` reports seven p-values as not found that the claims file's
docs/pilot-notes/agarwal-2018-01.md:51:failed on a second image layout, both fixed, and `tools/claims_check.py`
docs/pilot-notes/cserpan-2021-01.md:57:NCBI, and `tools/claims_check.py` printed only its usage text in the author's
docs/protocol.md:177:quote is word for word (the quote checker, `tools/claims_check.py`, does this
claims/abadchi-2020.yaml:916:    p-values the checker does not find were in the file before and are in the text as powers of ten.
claims/abramson-2023.yaml:240:    distance cell k the encoded distance) and AnalyzePopulation.m. The printed assignment is shown as
claims/alagapan-2016.yaml:87:#  - The P005 eyes-open MI after stimulation at 10 Hz is printed as 0.010 +/- 0.001 with p = 0.280. An
claims/alatorre-cruz-2022.yaml:83:# - The chi-squared statistics for sex, printed as 0.91 and 0.29, do not give the printed
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import sqrt
for n in (58,76,722,361,38,19): print(n, n*(n+1)//2)
for a,b in((14,15),(28*14,30*15),(14*14,15*15)): print(a,b,a*b)
print((62.89-58)/11.73,(62.89-58)/sqrt((11.73**2+12.82**2)/2),2.98/sqrt(24),2.98/sqrt(19))
print((87.96-52.6)/sqrt((13*14.66**2+14*10.58**2)/27))
E
```

```
58 1711
76 2926
722 261003
361 65341
38 741
19 190
14 15 210
392 450 176400
196 225 44100
0.41687979539641945 0.397978600072979 0.6082899527911559 0.683658886934274
2.782277717715454
```

**Agent calls Bash**

```bash
cat > claims/gurunandan-2020.yaml <<'EOF'
# Claims for Gurunandan, Arnaez-Telleria, Carreiras & Paz-Alonso (2020), "Converging Evidence for
# Differential Specialization and Plasticity of Language Systems", Journal of Neuroscience,
# doi:10.1523/jneurosci.0851-20.2020, tested on OPENNEURO:ds003542 (Experiment I) and
# OPENNEURO:ds003545 (Experiment II).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The article as served by PubMed Central (PMC7726546, JATS), in
# paper/10.1523-jneurosci.0851-20.2020.txt, with Introduction, Methods, Table 1, Results, Discussion and
# legends of Figures 1 to 5. The text cites no supplement or extended data. No PDF and no figure images
# were supplied. Values shown only in the figures were therefore NOT READ. They are the Pearson r and
# Cohen's q of Figure 3, the Cohen's d of Figure 4, the joint distribution difference values of Figure 5,
# and the means and SDs of Figures 1, 2 and 4. The claims on them rest on what the text says.
#
# Code. The text links no analysis code, so every method below is from the Methods, Results or legends.
#
# Datasets. The titles and archive descriptions only were read. ds003542 "Adult language learners" (34
# learners, "intermediate or advanced") is Experiment I, and ds003545 "Adolescent language learners" (24
# learners, two time points 3 months apart) is Experiment II. Each description says that its derivatives
# folder contains the laterality index data for that experiment's results. The paper gives no version of
# either dataset.
#
# Data the paper used, as it reports them.
# - Experiment I, cross-sectional. 29 right-handed native Spanish adults learning Basque (Ln), basic
#   (A2, n = 14) or advanced (C1, n = 15). Five others were discarded for head motion (29 + 5 = 34).
# - Experiment II, longitudinal. 19 right-handed native Spanish adolescents, early Basque bilinguals,
#   learning English (Ln), scanned before and after a 3 month program. Five others were discarded for head
#   motion (19 + 5 = 24). The final sample is the one to analyse. If the discarded cannot be told apart
#   by a label, the Methods' rule is more than 20% of volumes needing repair (Methods, Preprocessing).
# - Comprehension task, animacy judgment on written and spoken single words, event-related, 3 runs (I) or 2
#   runs (II) per language, 48 stimuli per run, TR 2 s, 186 volumes. Production task, paced overt semantic
#   fluency against a word repetition control, blocks, 2 runs per language, TR 3 s, 240 volumes.
# - Measured variables. Picture-naming proficiency per language, comprehension accuracy and reaction time,
#   production fluency (percentage of valid answers of eight per category), and one laterality index (LI)
#   per subject x language (L1 Spanish, Ln) x modality (reading, speech, production), and x time in II.
#
# Method blocks used by the criteria, with their source.
#
# LI. (Methods, Laterality analyses.) Each subject's whole-brain t-map per task and language, masked with
#   six bilateral AAL regions (IFG orbitalis, triangularis and opercularis, superior temporal gyrus, middle
#   temporal gyrus, inferior parietal lobule), LI-toolbox bootstrapping with 10,000 indices at different
#   thresholds, giving a mean index from +1 (left) to -1 (right). The claims on laterality are about these
#   LIs, so LIs deposited by the authors as the data of these results are the paper's own measure and are
#   what the criteria start from. If LIs have to be computed from the images, the preprocessing is that of
#   Methods, Preprocessing and Subject-level analyses, and two details are open. (1) The contrast of the
#   t-maps. The readings are (a) condition against the implicit baseline (fixation) for all three
#   modalities, (b) the same for reading and speech, and fluency against the word repetition control for
#   production. (2) Which mean of the toolbox is meant by "robust mean laterality index". The readings are
#   the plain, the trimmed and the weighted mean the toolbox gives.
#
# MODTEST. Comparison of LIs between two modalities (Results, Lateralization in comprehension and
#   production, "Wilcoxon signed-rank tests of paired samples"). All groups or time points and both
#   languages are pooled, since one test is given per experiment. The text and the printed W disagree.
#   A signed-rank statistic cannot exceed 1711 with 58 pairs (29 x 2) or 2926 with 76 pairs (19 x 2 x 2),
#   but W = 1998.5 (I) and W = 3840 (II) are printed for reading against speech. The readings are (a) the
#   signed-rank test as written, pairs matched on subject, language and time, (b) the two-sample Wilcoxon
#   rank-sum test on the same values, which can give the printed W.
#
# CORR. (Methods, Laterality analyses; Results, Learning-dependent changes, paragraph 1.) Pearson's r of
#   Ln LI on L1 LI over subjects, per group (I) or time (II) and modality. Cohen's q is the difference of
#   the Fisher z-transformed r of the two groups or times (the definition of q; the paper prints no
#   formula).
#
# LDI. (Methods, Laterality analyses.) Lateralized dissociation index, |LI_L1 - LI_Ln| x hem, with hem = 1
#   when the two LIs have opposite signs and -1 when they have the same sign. A LI of exactly 0 is not
#   covered; count it as the same side, and report whether any occurs.
#
# SIZE. The paper calls effects large, medium and small without giving the bounds. Cohen's conventional
#   benchmarks are the standard choice, q of 0.1, 0.3, 0.5 and d of 0.2, 0.5, 0.8 for small, medium and
#   large. Two readings of a value between benchmarks are run, (a) the benchmark as a lower bound (medium
#   from q 0.3 or d 0.5, large from q 0.5 or d 0.8, small is anything below medium), (b) the nearest
#   benchmark (medium from q 0.2 or d 0.35, large from q 0.4 or d 0.65). Sizes are absolute values.
#
# JDD. (Methods, Laterality analyses.) Joint distribution difference between two modalities, (distance
#   between centroids / 1) x (angle between major axes / 90 degrees), the centroids being the bivariate
#   L1-Ln group means and the major axes those of the 85% data ellipses. Comprehension is reading and
#   speech together (Results, last paragraph). How the ellipse is estimated is open and can change the
#   angle. The readings are (a) the sample covariance, (b) a robust multivariate t fit, the default of
#   common plotting software. The angle is the acute one, as its maximum is 90 degrees. The ellipse level
#   does not affect centroid or axis.
#
# SEPARATION. Test of a proficiency difference in "cluster separation between modalities (Euclidean
#   distance)" (Results, last paragraph). The unit is not stated. The printed statistics exclude one
#   distance per subject (at most 14 x 15 = 210 for a Mann-Whitney U and 190 for a signed-rank V with 19
#   subjects). They fit the distances in the L1-Ln plane between every point of one modality and every point
#   of the other. That gives up to 392 and 450 distances per group for comprehension against production and
#   196 and 225 for reading against speech in I, and 722 and 361 pairs matched before and after in II. This
#   is the reading to run. One distance per subject between that subject's own points is a variant.
#
# MANOVA. One-way MANOVA of (L1 LI, Ln LI) on modality, per group or time, one point per subject and
#   modality, treated as independent (Results, last paragraph). The variant of the test is not named. Two
#   modalities and two variables give a classical MANOVA an exact F with 2 and N - 3 degrees of freedom,
#   while the printed ones are fractional (such as F(1.8,65.2)). The readings are (a) the classical MANOVA,
#   the test as named, (b) an ANOVA-type statistic with approximated degrees of freedom, as the printed
#   values suggest.
#
# BEHAVIOR. (Results, In-scanner behavioral performance.) ANOVAs as named there on one value per subject
#   and cell. Open details. (1) The printed degrees of freedom imply 28 (comprehension) and 25 (production)
#   subjects in I and 18 and 16 in II, fewer than 29 and 19; the paper does not say who is missing. Use
#   subjects with complete data for the measure and report the number. (2) Whether reaction times are of
#   correct responses only, and summarized by mean or median. The four combinations are the readings;
#   correct responses with the mean is the first. (3) Whether trials without a response count as errors.
#   Both are the readings.
#
# Tests are at p < 0.05 (Figure 1 legend) and two-sided unless the paper says one-sided. No correction for
# multiple comparisons is mentioned.
#
# Points in the paper to know of.
# - Table 1 gives paired tests for Experiment II with 23 degrees of freedom, which is 24 subjects, while the
#   final sample is 19.
# - Two p-values are misprinted with a comma, "0.00,001" (exp1-fluency-interaction) and "0.00,004"
#   (exp2-accuracy-language-modality). They are recorded as 0.00001 and 0.00004, and the checker reports
#   them as not found.
# - Many small p-values do not follow exactly from the printed statistic. They are recorded as printed, and
#   criteria use significance and direction.
# Not made into claims. The similarity of repaired volumes between groups and scans (Methods,
# Preprocessing), a quality check.
schema_version: 2
paper: doi:10.1523/jneurosci.0851-20.2020
claims:
- id: exp1-ln-proficiency
  statement: In Experiment I the advanced group has higher proficiency in Basque (Ln) on the
    picture-naming test than the basic group (87.96 against 52.6).
  source: Methods, Experiments I and II, paragraph 1; Table 1, Ln Proficiency, Experiment I
  quote: Participant groups in Experiment I differed significantly in their Basque proficiency
  statistics:
  - test: two-sample t test
    statistic: t(19.4) = -7.02, Cohen's d = 2.82
    p: 0.0000009
    n: 14 basic and 15 advanced learners
  expected:
  - quantity: mean Ln proficiency, basic group
    value: 52.6
    tolerance: 5.26
  - quantity: mean Ln proficiency, advanced group
    value: 87.96
    tolerance: 8.8
  criterion: Two-sample t test of the picture-naming scores between groups (Table 1; the fractional
    degrees of freedom are those of Welch's test). Reproduced when both means are within tolerance and
    the advanced group is higher at p < 0.05. Partially reproduced when only the test holds.
  datasets:
  - openneuro-ds003542
- id: exp1-groups-matched
  statement: In Experiment I the basic and advanced groups do not differ in age, gender or Spanish (L1)
    proficiency.
  source: Methods, Experiment I, paragraph 1; Table 1, Experiment I
  quote: The two groups of learners were matched on age, gender, IQ, and Spanish proficiency
  statistics:
  - about: age
    test: two-sample t test
    statistic: t(26.9) = 0.44
    p: 0.66
  - about: gender
    test: chi-squared test for independence
    statistic: chi2(1) = 0
    p: 1
  - about: L1 proficiency
    test: two-sample t test
    statistic: t(13.9) = 0.52
    p: 0.61
  criterion: A claim of absence, judged on the tests of Table 1, two-sample (Welch) t tests for age and L1
    proficiency and a chi-squared test for gender, at p < 0.05. Reproduced when none is significant, not
    reproduced when any is. The group means are reported (age 42.9 and 44.5 years, L1 proficiency 99.35 and
    99.64 in the paper). Table 1 gives no numbers for IQ, which is tested the same way if it is available.
  datasets:
  - openneuro-ds003542
- id: exp2-ln-proficiency
  statement: In Experiment II English (Ln) proficiency on the picture-naming test rises after training
    (58.00 to 62.89), while Spanish (L1) proficiency does not change.
  source: Methods, Experiments I and II, paragraph 1; Table 1, L1 and Ln Proficiency, Experiment II
  quote: participants in Experiment II exhibited a significant increase in English proficiency after
    language training
  statistics:
  - about: Ln proficiency, before against after
    test: paired t test
    statistic: t(23) = 2.98, Cohen's d = 0.42
    p: 0.006
  - about: L1 proficiency, before against after
    test: paired t test
    statistic: t(23) = 0.90
    p: 0.56
  expected:
  - quantity: mean Ln proficiency before training
    value: 58.0
    tolerance: 5.8
  - quantity: mean Ln proficiency after training
    value: 62.89
    tolerance: 6.29
  criterion: Paired t tests of the picture-naming scores, before against after (Table 1). The 23 degrees of
    freedom imply 24 subjects and the final sample is 19, so the readings are (a) the 19 of the final
    sample, (b) all 24 scanned. Reproduced when, under one reading, both Ln means are within tolerance, the
    Ln increase has p < 0.05 and the L1 test has p >= 0.05. Partially reproduced when only the Ln increase
    is significant.
  datasets:
  - openneuro-ds003545
- id: exp1-accuracy-interaction
  statement: In Experiment I comprehension accuracy shows a Group x Language interaction. The advanced group
    is more accurate than the basic group in Ln, and the groups do not differ in L1.
  source: Results, In-scanner behavioral performance, Experiment I, paragraph 1; Figure 1A
  quote: showed a significant Group × Language interaction ( F (1,26) = 16.18, p = 0.0004) ... the advanced
    proficiency group had significantly higher Ln task accuracy than the basic proficiency group in both
    comprehension ( t (18.08) = 3.20, p = 0.002, one-sided) ... but there was no significant difference
    between groups in L1 task accuracy
  statistics:
  - about: Group x Language interaction
    test: mixed-model ANOVA
    statistic: F(1,26) = 16.18
    p: 0.0004
  - about: Ln accuracy, advanced against basic
    test: two-sample t test, one-sided
    statistic: t(18.08) = 3.20
    p: 0.002
  - about: L1 accuracy, advanced against basic
    test: two-sample t test, two-sided
    statistic: t(25.48) = -0.93
    p: 0.36
  criterion: Mixed ANOVA of comprehension accuracy with Group between and Language and Modality within
    subjects, then Welch t tests between groups per language on accuracy averaged over modalities, one-sided
    for Ln (advanced higher) and two-sided for L1 (Results, same paragraph; the fractional degrees of
    freedom are Welch's). Open details as in block BEHAVIOR, points 1 and 3. Reproduced when the
    interaction and the Ln difference have p < 0.05 and the L1 difference does not. Partially reproduced
    when only the interaction or only the post hoc pattern holds.
  datasets:
  - openneuro-ds003542
- id: exp1-fluency-interaction
  statement: In Experiment I production fluency shows a Group x Language interaction. The advanced group is
    more fluent than the basic group in Ln, and the groups do not differ in L1.
  source: Results, In-scanner behavioral performance, Experiment I, paragraph 1; Figure 1A
  quote: The production task fluency ANOVA with between-subjects factor Group (basic, advanced) and
    within-subjects factor Language (L1, Ln) also showed a significant Group × Language interaction ...
    and production ( t (22.28) = 5.502, p = 0.000008, one-sided), but there was no significant difference
    between groups in L1 task accuracy
  statistics:
  - about: Group x Language interaction (p printed as "0.00,001")
    test: mixed-model ANOVA
    statistic: F(1,23) = 31.36
    p: 0.00001
  - about: Ln fluency, advanced against basic
    test: two-sample t test, one-sided
    statistic: t(22.28) = 5.502
    p: 0.000008
  - about: L1 fluency, advanced against basic
    test: two-sample t test, two-sided
    statistic: t(21.683) = 1.03
    p: 0.31
  criterion: Fluency is the percentage of valid answers of eight per category, repetitions, inflections and
    errors removed (Methods, Language production task). Mixed ANOVA with Group between and Language within
    subjects, then Welch t tests between groups per language, one-sided for Ln and two-sided for L1
    (Results, same paragraph). Open detail as in block BEHAVIOR, point 1. Reproduced when the interaction
    and the Ln difference have p < 0.05 and the L1 difference does not. Partially reproduced when only the
    interaction or only the post hoc pattern holds.
  datasets:
  - openneuro-ds003542
- id: exp1-rt-language
  statement: In Experiment I both groups respond more slowly in the comprehension task in Ln than in L1, a
    main effect of Language on reaction time.
  source: Results, In-scanner behavioral performance, Experiment I, paragraph 1; Figure 1A
  quote: the ANOVA for comprehension task reaction times showed a main effect of Language, and both groups
    were significantly slower in their Ln than their L1 ( F (1,26) = 40.41, p = 0.000001)
  statistics:
  - about: main effect of Language
    test: mixed-model ANOVA
    statistic: F(1,26) = 40.41
    p: 0.000001
  criterion: Mixed ANOVA of comprehension reaction times. Its factors are not listed for this measure; the
    paragraph introduces the ANOVAs as one series and the figure plots Group, Language and Modality, so
    they are taken as Group between and Language and Modality within subjects. Open details as in block
    BEHAVIOR, points 1 and 2. Reproduced when the Language effect has p < 0.05 and the mean reaction time
    is longer in Ln than in L1 in both groups. Partially reproduced when the effect holds but one group is
    not slower in Ln.
  datasets:
  - openneuro-ds003542
- id: exp2-accuracy-language-modality
  statement: In Experiment II comprehension accuracy is higher in L1 than in Ln and higher for reading than
    for speech.
  source: Results, In-scanner behavioral performance, Experiment II, paragraph 1; Figure 1B
  quote: showed the main effects of Language (L1 > Ln, F (1,17) = 338.64, p = 0.000000000001) and Modality
    (reading > speech, F (1,17) = 30.05
  statistics:
  - about: main effect of Language
    test: repeated-measures ANOVA
    statistic: F(1,17) = 338.64
    p: 1.0e-12
  - about: main effect of Modality (p printed as "0.00,004")
    test: repeated-measures ANOVA
    statistic: F(1,17) = 30.05
    p: 0.00004
  criterion: Repeated-measures ANOVA of accuracy with within-subject factors Training, Language and Modality
    (Results, same paragraph). Open details as in block BEHAVIOR, points 1 and 3. Reproduced when both main
    effects have p < 0.05 with L1 above Ln and reading above speech. Partially reproduced when one does.
  datasets:
  - openneuro-ds003545
- id: exp2-fluency-language
  statement: In Experiment II production fluency is higher in L1 than in Ln.
  source: Results, In-scanner behavioral performance, Experiment II, paragraph 1; Figure 1B
  quote: The production task fluency ANOVA with two within-subject factors Training (before, after), and
    Language (L1, Ln) showed a main effect of Language (L1 > Ln, F (1,15) = 146.01, p = 0.000000004)
  statistics:
  - about: main effect of Language
    test: repeated-measures ANOVA
    statistic: F(1,15) = 146.01
    p: 4.0e-9
  criterion: Fluency as in exp1-fluency-interaction (Methods, Language production task). Repeated-measures
    ANOVA with within-subject factors Training and Language (Results, same paragraph). Open detail as in
    block BEHAVIOR, point 1. Reproduced when the Language effect has p < 0.05 with L1 above Ln.
  datasets:
  - openneuro-ds003545
- id: exp2-rt-training
  statement: In Experiment II comprehension reaction times fall after training in Ln but not in L1, a
    Training x Language interaction.
  source: Results, In-scanner behavioral performance, Experiment II, paragraph 1; Figure 1B
  quote: The comprehension task reaction times ANOVA revealed a significant Training × Language interaction
    ( F (1,17) = 5.48, p = 0.031). Post hoc simple-effect analyses (paired t tests) showed that reaction
    times decreased significantly after training in Ln ( t (17) = 2.83, p = 0.006, one-sided), but not in L1
  statistics:
  - about: Training x Language interaction
    test: repeated-measures ANOVA
    statistic: F(1,17) = 5.48
    p: 0.031
  - about: Ln, before against after
    test: paired t test, one-sided
    statistic: t(17) = 2.83
    p: 0.006
  - about: L1, before against after
    test: paired t test, two-sided
    statistic: t(17) = 0.21
    p: 0.836
  criterion: Repeated-measures ANOVA of reaction times with within-subject factors Training, Language and
    Modality, then paired t tests before against after per language on reaction times averaged over
    modalities, one-sided for Ln (shorter after) and two-sided for L1 (Results, same paragraph). Open
    details as in block BEHAVIOR, points 1 and 2. Reproduced when the interaction and the Ln decrease have
    p < 0.05 and the L1 change does not. Partially reproduced when only the interaction or only the post hoc
    pattern holds.
  datasets:
  - openneuro-ds003545
- id: fig2a-modality-differences
  statement: In Experiment I laterality indices differ between each pair of modalities. Verbal production is
    more left lateralized than reading and than speech comprehension, and reading and speech comprehension
    also differ.
  source: Results, Lateralization in comprehension and production, paragraph 1; Figure 2A
  quote: In both experiments, Wilcoxon signed-rank tests of paired samples revealed significant differences
    between each of the modalities ... reading and verbal production (Experiment I ... W = 421, p =
    0.000000000006 ... speech comprehension and verbal production (Experiment I ... W = 824, p = 0.000002
    ... Reading and speech comprehension also differed significantly (Experiment I ... W = 1998.5, p = 0.021
  statistics:
  - about: reading against verbal production
    test: Wilcoxon signed-rank test of paired samples
    statistic: W = 421
    p: 6.0e-12
  - about: speech comprehension against verbal production
    test: Wilcoxon signed-rank test of paired samples
    statistic: W = 824
    p: 0.000002
  - about: reading against speech comprehension
    test: Wilcoxon signed-rank test of paired samples
    statistic: W = 1998.5
    p: 0.021
  criterion: LIs as in block LI, tests as in block MODTEST, whose readings are (a) signed-rank on matched
    pairs, the test as written, and (b) rank-sum, which the printed W requires. Reproduced when, under one
    reading, all three tests have p < 0.05 and production has the higher median LI in both of its
    comparisons. Partially reproduced when both comparisons with production hold and reading against speech
    does not. The direction of the reading and speech difference is not stated and is reported.
  datasets:
  - openneuro-ds003542
- id: fig2b-modality-differences
  statement: In Experiment II laterality indices differ between each pair of modalities. Verbal production is
    more left lateralized than reading and than speech comprehension, and reading and speech comprehension
    also differ.
  source: Results, Lateralization in comprehension and production, paragraph 1; Figure 2B
  quote: In both experiments, Wilcoxon signed-rank tests of paired samples revealed significant differences
    between each of the modalities ... Experiment II ... W = 1099, p = 0.0000000004 ... speech
    comprehension and verbal production ... Experiment II ... W = 729.5, p = 0.000000000000006 ... Reading
    and speech comprehension also differed significantly ... Experiment II ... W = 3840, p = 0.012
  statistics:
  - about: reading against verbal production
    test: Wilcoxon signed-rank test of paired samples
    statistic: W = 1099
    p: 4.0e-10
  - about: speech comprehension against verbal production
    test: Wilcoxon signed-rank test of paired samples
    statistic: W = 729.5
    p: 6.0e-15
  - about: reading against speech comprehension
    test: Wilcoxon signed-rank test of paired samples
    statistic: W = 3840
    p: 0.012
  criterion: As fig2a-modality-differences, on Experiment II, with pairs matched on subject, language and time
    in reading (a) and both times pooled in either reading. Reproduced when, under one reading, all three
    tests have p < 0.05 and production has the higher median LI in both of its comparisons. Partially
    reproduced when both comparisons with production hold and reading against speech does not.
  datasets:
  - openneuro-ds003545
- id: fig2a-comprehension-variable-production-left
  statement: In Experiment I lateralization of reading and of speech comprehension varies across individuals
    over the full range from left to right and is bilateral at the group level, while verbal production is
    left lateralized, in both languages.
  source: Results, Lateralization in comprehension and production, paragraph 1; Figure 2A
  quote: In reading and speech comprehension, lateralization was highly variable and indices spanned the full
    range of possible values between the two languages, while verbal production was clearly left lateralized.
    At the group level, comprehension appeared bilateral and production was left lateralized.
  criterion: The paper gives no test or bound for these words, so this rests on named readings. LIs as in
    block LI, on its scale of +1 to -1. (1) Full range, for reading and for speech with both languages and
    groups pooled, the smallest LI is at most -0.8 and the largest at least 0.8 (the possible range less 10%
    of its width at each end). (2) Bilateral and left at the group level, with the readings (a) the mean and
    SD that Figure 2 displays, bilateral when mean plus or minus SD includes 0 and left when mean minus SD
    is above 0, (b) the convention of the laterality literature, not stated in the paper, bilateral when
    the mean is within 0.2 of 0 and left when it is above 0.2. Reproduced when (1) holds for both
    comprehension modalities and, under (a) or (b), reading and speech are bilateral and production is left
    in both languages, groups pooled. Partially reproduced when production is left and more tightly
    distributed (lower SD) than reading and speech but (1) or the bilateral part fails.
  datasets:
  - openneuro-ds003542
- id: fig2b-comprehension-variable-production-left
  statement: In Experiment II lateralization of reading and of speech comprehension varies across individuals
    over the full range from left to right and is bilateral at the group level, while verbal production is
    left lateralized, in both languages.
  source: Results, Lateralization in comprehension and production, paragraph 1; Figure 2B
  quote: At the group level, comprehension appeared bilateral and production was left lateralized. This
    result was consistent across the cross-sectional and longitudinal experiments
  criterion: As fig2a-comprehension-variable-production-left, with the same readings and rules, on
    Experiment II with both times pooled in place of both groups.
  datasets:
  - openneuro-ds003545
- id: l1-laterality-differs-between-experiments
  statement: Ln laterality is similar in the two experiments, while the central tendency of L1 laterality
    differs between them.
  source: Discussion, paragraph 2; Figure 2
  quote: There were also subtle differences between the two experiments, with similar Ln lateralization but
    differing central tendencies for L1 laterality.
  criterion: The paper gives no test, does not say which modalities or times are meant, and gives no
    direction in words beyond citing work in which early bilinguals are more bilateral and monolinguals more
    left lateralized. LIs as in block LI. Compare the mean and the median LI of the experiments per language
    for reading, speech and the two pooled, with Experiment II (a) before training or (b) both times pooled.
    The claim is descriptive. Reproduced when, under one reading of the times and with comprehension pooled,
    the absolute difference between experiments is larger for L1 than for Ln in both mean and median, with
    L1 more left lateralized in Experiment I. Partially reproduced when it is larger for L1 in one of the
    two or in the other direction.
  datasets:
  - openneuro-ds003542
  - openneuro-ds003545
- id: fig3a-l1-ln-correlation-reverses
  statement: In Experiment I L1 and Ln laterality are positively associated in the basic group, and in the
    advanced group the association reverses for reading and speech comprehension but not for verbal
    production.
  source: Results, Learning-dependent changes in lateralization, paragraph 1; Figure 3A
  quote: In lower-proficiency learners, L1 and Ln lateralized similarly, regardless of left/right
    lateralization. However, with increasing proficiency, this pattern reversed for comprehension, and L1
    and Ln lateralized to opposite hemispheres. This learning-dependent change was not observed in verbal
    production
  criterion: Pearson's r per group and modality as in block CORR. The r values are printed only in Figure 3,
    which was not supplied, and the text reports no test of them, so the claim is judged on signs.
    Reproduced when r is above 0 in the basic group and below 0 in the advanced group for both reading and
    speech, and r for production does not change from positive to negative. Partially reproduced when the
    reversal holds for one of reading and speech and not for production. Each r is given with its p-value.
  datasets:
  - openneuro-ds003542
- id: fig3b-l1-ln-correlation-reverses
  statement: In Experiment II L1 and Ln laterality are positively associated before training, and after
    training the association reverses for reading and speech comprehension but not for verbal production.
  source: Results, Learning-dependent changes in lateralization, paragraph 1; Figure 3B
  quote: with increasing proficiency, this pattern reversed for comprehension, and L1 and Ln lateralized to
    opposite hemispheres. This learning-dependent change was not observed in verbal production
  criterion: As fig3a-l1-ln-correlation-reverses, with before training in place of the basic group and after
    training in place of the advanced group.
  datasets:
  - openneuro-ds003545
- id: fig3a-q-reading-speech-production
  statement: In Experiment I the proficiency-dependent change in L1-Ln correlation (Cohen's q) is large in
    reading, medium in speech comprehension and small in verbal production.
  source: Results, Learning-dependent changes in lateralization, paragraph 1; Figure 3A
  quote: Cohen's q was used to quantify the proficiency-dependent change in L1–Ln correlation for each task,
    confirming that, across both studies, learning-dependent change in lateralization was large in reading
    comprehension, medium in speech comprehension, and small in verbal production.
  criterion: Cohen's q between groups per modality as in block CORR, sizes as in block SIZE with its two
    readings. The q values are printed only in Figure 3, which was not supplied. Reproduced when the
    absolute q is ordered reading, speech, production from largest to smallest and, under one reading, the
    sizes are large, medium and small. Partially reproduced when only the order holds.
  datasets:
  - openneuro-ds003542
- id: fig3b-q-reading-speech-production
  statement: In Experiment II the change in L1-Ln correlation after training (Cohen's q) is large in reading,
    medium in speech comprehension and small in verbal production.
  source: Results, Learning-dependent changes in lateralization, paragraph 1; Figure 3B
  quote: across both studies, learning-dependent change in lateralization was large in reading comprehension,
    medium in speech comprehension, and small in verbal production.
  criterion: As fig3a-q-reading-speech-production, between before and after training. Cohen's q treats the two
    correlations as independent, which the paper applies to the repeated measures too.
  datasets:
  - openneuro-ds003545
- id: fig4a-ldi-increase
  statement: In Experiment I the dissociation between L1 and Ln lateralization is greater in the advanced than
    in the basic group across modalities, in reading and in verbal production, and does not differ
    significantly in speech comprehension.
  source: Results, Learning-dependent changes in lateralization, paragraph 2; Figure 4A
  quote: There was a significant proficiency-related increase in absolute dissociation between L1 and Ln
    lateralization across modalities (Experiment I ... W = 584.5, p = 0.013; reading comprehension ... W =
    41, p = 0.007; speech comprehension ... W = 88, p = 0.579; verbal production ... W = 53.5, p = 0.022
  statistics:
  - about: across modalities, basic against advanced
    test: Mann-Whitney U test
    statistic: W = 584.5
    p: 0.013
  - about: reading
    test: Mann-Whitney U test
    statistic: W = 41
    p: 0.007
  - about: speech comprehension
    test: Mann-Whitney U test
    statistic: W = 88
    p: 0.579
  - about: verbal production
    test: Mann-Whitney U test
    statistic: W = 53.5
    p: 0.022
  criterion: Mann-Whitney U tests between groups, two-sided, on one value per subject and modality, the three
    modalities pooled for the test across them (the pooling is not described; averaging within subject is a
    variant). The value has two readings, (a) the signed index of block LDI, which Figure 4 plots, (b) its
    absolute value, since the sentence speaks of absolute dissociation. Reproduced when, under one reading,
    the tests across modalities, in reading and in production have p < 0.05 with the advanced group higher,
    and speech has p >= 0.05. Partially reproduced when the tests across modalities and in reading hold but
    speech or production differs from the paper.
  datasets:
  - openneuro-ds003542
- id: fig4b-ldi-increase
  statement: In Experiment II the dissociation between L1 and Ln lateralization increases after training across
    modalities and in reading, and does not change significantly in speech comprehension or verbal
    production.
  source: Results, Learning-dependent changes in lateralization, paragraph 2; Figure 4B
  quote: Experiment II ... Wilcoxon signed-rank tests ... across modalities ... V = 374.5, p = 0.023; reading
    comprehension ... V = 15, p = 0.004; speech comprehension ... V = 53, p = 0.142; verbal production ...
    V = 78, p = 0.330
  statistics:
  - about: across modalities, before against after
    test: Wilcoxon signed-rank test
    statistic: V = 374.5
    p: 0.023
  - about: reading
    test: Wilcoxon signed-rank test
    statistic: V = 15
    p: 0.004
  - about: speech comprehension
    test: Wilcoxon signed-rank test
    statistic: V = 53
    p: 0.142
  - about: verbal production
    test: Wilcoxon signed-rank test
    statistic: V = 78
    p: 0.33
  criterion: Wilcoxon signed-rank tests, two-sided, before against after within subject, with the same value
    readings (a) and (b) and the same pooling of modalities as fig4a-ldi-increase. Reproduced when, under one
    reading, the tests across modalities and in reading have p < 0.05 with higher values after training, and
    speech and production have p >= 0.05. Partially reproduced when the tests across modalities and in
    reading hold but speech or production is significant.
  datasets:
  - openneuro-ds003545
- id: fig4a-d-reading-speech-production
  statement: In Experiment I the proficiency-related change in hemispheric dominance (Cohen's d of the
    lateralized dissociation index) is large in reading, medium in speech comprehension and small in verbal
    production.
  source: Results, Learning-dependent changes in lateralization, paragraph 2; Figure 4A
  quote: In both experiments, the same pattern of changes emerged ... large in reading comprehension, medium
    in speech comprehension, and small in verbal production
  criterion: Cohen's d of the index of block LDI, advanced against basic, per modality. The Methods
    (Laterality analyses) define it for Experiment I as the "difference between medians" and do not name the
    divisor. The readings are (a) the difference between group medians over the pooled SD, (b) the difference
    between group means over the pooled SD, the usual d. Sizes as in block SIZE. The d values are printed
    only in Figure 4, which was not supplied. Reproduced when, under one reading, d is ordered reading,
    speech, production from largest to smallest and the sizes are large, medium and small. Partially
    reproduced when only the order holds. The printed tests (fig4a-ldi-increase) give production a smaller
    p-value than speech, which sits badly with this order, so both are to be shown side by side.
  datasets:
  - openneuro-ds003542
- id: fig4b-d-reading-speech-production
  statement: In Experiment II the change in hemispheric dominance after training (Cohen's d of the lateralized
    dissociation index) is large in reading, medium in speech comprehension and small in verbal production.
  source: Results, Learning-dependent changes in lateralization, paragraph 2; Figure 4B
  quote: In both experiments, the same pattern of changes emerged ... large in reading comprehension, medium
    in speech comprehension, and small in verbal production
  criterion: Cohen's d of the index of block LDI, after against before, per modality. The Methods (Laterality
    analyses) define it for Experiment II as the "difference in repeated measures" and do not name the
    divisor. The readings are the mean change over (a) the SD of the changes, (b) the pooled SD of the two
    times, (c) the SD before training. The d of 0.42 in Table 1 for Ln proficiency (58.00, SD 11.73, to
    62.89, SD 12.82) agrees with (c), is near (b) and does not agree with (a). Sizes as in block SIZE. The d
    values are printed only in Figure 4, which was not supplied. Reproduced when, under one reading, d is
    ordered reading, speech, production from largest to smallest and the sizes are large, medium and small.
    Partially reproduced when only the order holds.
  datasets:
  - openneuro-ds003545
- id: exp2-hemisphere-switches
  statement: In Experiment II some learners switched from having L1 and Ln lateralized to the same hemisphere to
    opposite hemispheres after training in reading, fewer did so in speech comprehension and none in
    production.
  source: Discussion, paragraph 5; Figure 4B
  quote: learners in the longitudinal study had switched languages from same to opposite hemispheres in reading
    within a relatively short time frame, while fewer did so for speech comprehension, and none for
    production
  criterion: Per modality, count the subjects whose index (block LDI) is negative before and positive after
    training, that is, whose LIs have the same sign before and opposite signs after. The paper gives no
    counts or test. Reproduced when the count is highest in reading, lower but above 0 in speech and 0 in
    production. Partially reproduced when the order holds and production is not 0, or speech is 0.
  datasets:
  - openneuro-ds003545
- id: exp2-dissociation-maintained
  statement: In Experiment II learners with L1 and Ln in opposite hemispheres before training kept this
    dissociation after it, and learners with both in the same hemisphere tended to dissociate, to a degree
    that depended on the modality.
  source: Discussion, paragraph 5; Figure 4B
  quote: individuals who had L1 and Ln lateralized in opposite hemispheres maintained this dissociation
    post-training, and individuals who had L1 and Ln in the same hemisphere tended to dissociate
    post-training to varying degrees depending on the modality
  depends_on:
  - fig4b-ldi-increase
  criterion: The paper gives no counts or test. Subject and modality pairs are split by the sign of the index
    of block LDI before training. "Maintained" is read as the index staying positive after training. "Tended
    to dissociate" is read as (a) the median change of |LI_L1 - LI_Ln| being above 0, or (b) the median change
    of the signed index being above 0, among pairs with a negative index before. Reproduced when all pairs
    with a positive index before stay positive and, under (a) or (b), the median change of the others, all
    modalities pooled, is above 0. Partially reproduced when more than half but not all stay positive and the
    second part holds. The per-modality counts and changes are reported.
  datasets:
  - openneuro-ds003545
- id: fig5ia-comprehension-production-differ
  statement: In Experiment I the joint L1-Ln laterality distributions of comprehension and production differ in
    both the basic and the advanced group.
  source: Results, Learning-dependent changes in lateralization, paragraph 3; Figure 5IA
  quote: MANOVAs revealed significant differences between comprehension and production (Experiment I ... basic
    proficiency group ... F (1.8,65.2) = 11.73, p = 0.0005; advanced proficiency group ... F (1.9,63.8) =
    22.96, p = 0.00000002
  statistics:
  - about: basic group
    test: one-way MANOVA
    statistic: F(1.8,65.2) = 11.73
    p: 0.0005
  - about: advanced group
    test: one-way MANOVA
    statistic: F(1.9,63.8) = 22.96
    p: 2.0e-8
  criterion: One-way MANOVA per group as in block MANOVA, comprehension being the reading and speech points
    together. Reproduced when, under reading (a) or (b) of that block, both groups have p < 0.05. Partially
    reproduced when one does.
  datasets:
  - openneuro-ds003542
- id: fig5ib-comprehension-production-differ
  statement: In Experiment II the joint L1-Ln laterality distributions of comprehension and production differ
    both before and after training.
  source: Results, Learning-dependent changes in lateralization, paragraph 3; Figure 5IB
  quote: MANOVAs revealed significant differences between comprehension and production ... Experiment II ...
    before training ... F (1.7,73.2) = 21.67, p = 0.0000002, after training ... F (1.7,70.7) = 38.94, p =
    0.0000000000004
  statistics:
  - about: before training
    test: one-way MANOVA
    statistic: F(1.7,73.2) = 21.67
    p: 2.0e-7
  - about: after training
    test: one-way MANOVA
    statistic: F(1.7,70.7) = 38.94
    p: 4.0e-13
  criterion: As fig5ia-comprehension-production-differ, per time. Reproduced when, under one reading, both
    times have p < 0.05. Partially reproduced when one does.
  datasets:
  - openneuro-ds003545
- id: fig5ia-comprehension-production-dissociate
  statement: In Experiment I comprehension and production are more dissociated in the advanced than in the basic
    group, by 1042.35% in the joint distribution difference index.
  source: Results, Learning-dependent changes in lateralization, paragraph 3; Figure 5IA
  quote: the advanced proficiency group displayed 1042.35% greater comprehension–production dissociation than
    the basic proficiency group, Mann–Whitney U test of group difference in cluster separation
  statistics:
  - about: cluster separation, basic against advanced
    test: Mann-Whitney U test
    statistic: W = 67398 (printed as "67 398")
    p: 3.0e-12
  expected:
    quantity: increase of the joint distribution difference index, advanced against basic, comprehension
      against production
    value: 1042.35
    tolerance: 104.2
    unit: percent
  criterion: Index as in block JDD, percentage change as (advanced - basic) / basic (Methods, Laterality
    analyses, "percentage difference in the difference index"), test as in block SEPARATION. Reproduced when,
    under one ellipse reading, the change is within tolerance and the test has p < 0.05 with larger distances
    in the advanced group. Partially reproduced when the index is higher in the advanced group and the test
    holds but the percentage is outside tolerance. The two factors of the index are reported, since a small
    basic value makes the percentage unstable.
  datasets:
  - openneuro-ds003542
- id: fig5ib-comprehension-production-dissociate
  statement: In Experiment II the dissociation of comprehension and production increases after training, by
    47.38% in the joint distribution difference index.
  source: Results, Learning-dependent changes in lateralization, paragraph 3; Figure 5IB
  quote: participants displayed 47.38% increase in comprehension–production dissociation after training,
    Wilcoxon signed-rank test of post-training change in cluster separation
  statistics:
  - about: cluster separation, before against after
    test: Wilcoxon signed-rank test
    statistic: V = 101769
    p: 2.0e-16
  expected:
    quantity: increase of the joint distribution difference index after training, comprehension against
      production
    value: 47.38
    tolerance: 4.74
    unit: percent
  criterion: As fig5ia-comprehension-production-dissociate, with the change as (after - before) / before and the
    Wilcoxon signed-rank test on distances matched before and after (block SEPARATION). Reproduced when, under
    one ellipse reading, the change is within tolerance and the test has p < 0.05 with larger distances after
    training. Partially reproduced when the index rises and the test holds but the percentage is outside
    tolerance.
  datasets:
  - openneuro-ds003545
- id: fig5iia-reading-speech-same
  statement: In Experiment I the joint L1-Ln laterality distributions of reading and speech comprehension do not
    differ in either group.
  source: Results, Learning-dependent changes in lateralization, paragraph 3; Figure 5IIA
  quote: There were no significant differences in L1–Ln joint distribution between reading and speech
    comprehension (Experiment I ... basic proficiency group ... F (1.9,45.5) = 1.84, p = 0.18; advanced
    proficiency group ... F (1.7,41.4) = 0.32, p = 0.71
  statistics:
  - about: basic group
    test: one-way MANOVA
    statistic: F(1.9,45.5) = 1.84
    p: 0.18
  - about: advanced group
    test: one-way MANOVA
    statistic: F(1.7,41.4) = 0.32
    p: 0.71
  criterion: A claim of absence, judged on the paper's test, a one-way MANOVA per group at p < 0.05. The test
    as named is reading (a) of block MANOVA and decides; reading (b) is shown as a variant. Reproduced when
    neither group is significant, not reproduced when either is. The distance between the centroids is
    reported either way.
  datasets:
  - openneuro-ds003542
- id: fig5iib-reading-speech-same
  statement: In Experiment II the joint L1-Ln laterality distributions of reading and speech comprehension do not
    differ before or after training.
  source: Results, Learning-dependent changes in lateralization, paragraph 3; Figure 5IIB
  quote: There were no significant differences in L1–Ln joint distribution between reading and speech
    comprehension ... Experiment II ... before training ... F (1.9,71.2) = 1.98, p = 0.15; after training ...
    F (1.8,60.5) = 2.09, p = 0.13
  statistics:
  - about: before training
    test: one-way MANOVA
    statistic: F(1.9,71.2) = 1.98
    p: 0.15
  - about: after training
    test: one-way MANOVA
    statistic: F(1.8,60.5) = 2.09
    p: 0.13
  criterion: As fig5iia-reading-speech-same, per time. Reproduced when neither time is significant under the
    MANOVA as named, not reproduced when either is. Reading (b) of block MANOVA is a variant.
  datasets:
  - openneuro-ds003545
- id: fig5iia-reading-speech-converge
  statement: In Experiment I reading and speech comprehension overlap more in the advanced than in the basic
    group, by 87.27% in the joint distribution difference index, while the group difference in cluster
    separation is not significant.
  source: Results, Learning-dependent changes in lateralization, paragraph 3; Figure 5IIA
  quote: reading and speech comprehension converged further with increasing proficiency (Experiment I ... the
    advanced group displayed 87.27% greater comprehension–production overlap than the basic group,
    Mann–Whitney U test of group difference in cluster separation ... W = 18073, p = 0.177
  statistics:
  - about: cluster separation, basic against advanced
    test: Mann-Whitney U test
    statistic: W = 18073
    p: 0.177
  expected:
    quantity: greater overlap of reading and speech comprehension, advanced against basic
    value: 87.27
    tolerance: 8.73
    unit: percent
  criterion: The sentence says "comprehension-production overlap" but is about reading and speech comprehension,
    and is read so. Index as in block JDD. The overlap percentage has two readings, (a) the fall of the index,
    (basic - advanced) / basic, (b) the rise of 1 minus the index relative to the basic group. Test as in
    block SEPARATION. Reproduced when, under one combination of overlap and ellipse readings, the percentage is
    within tolerance and the test has p >= 0.05. Partially reproduced when the index is lower in the advanced
    group but the percentage is outside tolerance or the test is significant.
  datasets:
  - openneuro-ds003542
- id: fig5iib-reading-speech-converge
  statement: In Experiment II reading and speech comprehension overlap more after training, by 27.13% in the
    joint distribution difference index, with a significant fall in cluster separation.
  source: Results, Learning-dependent changes in lateralization, paragraph 3; Figure 5IIB
  quote: participants displayed 27.13% increase in comprehension–production overlap after training, Wilcoxon
    signed-rank test of post-training change in cluster separation
  statistics:
  - about: cluster separation, before against after
    test: Wilcoxon signed-rank test
    statistic: V = 39306 (printed as "39 306")
    p: 0.0005
  expected:
    quantity: increase in overlap of reading and speech comprehension after training
    value: 27.13
    tolerance: 2.71
    unit: percent
  criterion: As fig5iia-reading-speech-converge, including its reading of the misprinted "comprehension-production
    overlap", with before training in place of the basic group, and the Wilcoxon signed-rank test on distances
    matched before and after (block SEPARATION). Reproduced when, under one combination of readings, the
    percentage is within tolerance and the test has p < 0.05 with smaller distances after training. Partially
    reproduced when the index falls and the test holds but the percentage is outside tolerance.
  datasets:
  - openneuro-ds003545
EOF
python tools/claims_check.py claims/gurunandan-2020.yaml paper/*.txt
grep -n "—\|–\|[Rr]ather" claims/gurunandan-2020.yaml
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/gurunandan-2020.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])
print([type(s['p']) for c in d for s in c.get('statistics',[]) if isinstance(s['p'],str)])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re,yaml
t=open('paper/10.1523-jneurosci.0851-20.2020.txt').read()
P={float(x) for x in re.findall(r'p = (\d+(?:\.\d+)?)',t)}
for c in yaml.safe_load(open('claims/gurunandan-2020.yaml'))['claims']:
  for s in c.get('statistics',[]):
    if float(s['p']) not in P: print(c['id'],s)
E
ls -la scripts | head -3; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/gurunandan-2020.yaml` with 32 claims and did not commit it. The file validates and every quote is found in the text. `claims_check.py` still exits non-zero on two p-values the paper itself misprints ("0.00,001" and "0.00,004"). I recorded them as 0.00001 and 0.00004 and noted this in the file.

**Text read**
- I read the article as served by PubMed Central (PMC7726546): Introduction, Methods, Table 1, Results, Discussion and figure legends.
- The text cites no supplement and links no analysis code.
- On OpenNeuro I read only the titles, readmes and reference fields. They match ds003542 to Experiment I and ds003545 to Experiment II. They also say the derivatives folders hold the laterality indices behind these results.

**Counts**

| | Number |
|---|---|
| Claims | 32 (15 Experiment I, 16 Experiment II, 1 both) |
| With quotes | 32 |
| With statistics | 21 (45 p-values) |
| With criteria | 32 |
| With expected values | 6 |

**Missing from what was supplied**
- There was no PDF and no figure images, so these figure-only values were not read:
  - r and Cohen's q (Figure 3)
  - Cohen's d (Figure 4)
  - joint distribution difference (JDD) index values (Figure 5)
  - means and SDs (Figures 1, 2 and 4)
- The eight Figure 3 and Cohen's d claims are therefore judged on sign, order and size words. If the figures are supplied, their values should be added.

**Details the paper leaves open, with the readings named**
- **Modality comparisons:** the text says signed-rank, but two printed W values exceed the maximum for that test. The readings are signed-rank as written, or rank-sum.
- **Laterality index, if recomputed:**
  - The contrast is condition against baseline, or production against the repetition control.
  - The toolbox mean is plain, trimmed or weighted.
- **"Bilateral", "left" and "full range":** no bounds are given. The readings are mean ± SD against 0, or the conventional ±0.2. I set "full range" as at least -0.8 to 0.8.
- **Large, medium and small effects:** Cohen's benchmarks, used as lower bounds or as nearest values.
- **Dissociation tests:** the signed index or its absolute value.
- **Cohen's d:**
  - Experiment I uses the difference in medians or in means.
  - Experiment II has three possible divisors; Table 1 agrees best with the SD before training.
- **MANOVA:** classical, or an ANOVA-type statistic as the fractional degrees of freedom suggest. The classical test decides the "no difference" claims.
- **JDD index:** the data ellipse is a sample covariance or a robust t fit, and "overlap" is a fall in the index or a rise in 1 minus the index.
- **Cluster separation:** the unit is not stated. The printed W and V only fit all point-to-point distances, so that is the reading to run.
- **Behavior:**
  - Reaction times are from correct or all trials, by mean or median.
  - Trials without a response count as errors or not.
  - The paper does not say which subjects are missing.
- **Experiment II proficiency:** the degrees of freedom imply 24 subjects, but the final sample is 19. Both are readings.
- **Descriptive Discussion claims (three):** the paper gives no test or counts, so the criteria name their own readings.

**Inconsistencies in the paper, noted in the file**
- In Experiment I the dissociation increase is significant for production (p = 0.022) but not for speech (p = 0.579). The paper still calls the production effect small and the speech effect medium.
- The reading and speech convergence sentence prints "comprehension–production overlap". I read it as reading and speech overlap.

## End of run

17 turns, 4 minutes, $1.42 at API prices, result: success.
