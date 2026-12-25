# mannino-2024 · claims · run 51804920879

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims tools | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-024-70996-1.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; for i in 1 2 3; do f=$(ls *MOESM$i*); echo "=== $f"; python3 -I - "$f" <<'E'
import sys,zipfile,re
z=zipfile.ZipFile(sys.argv[1])
print([ (n.filename,n.file_size) for n in z.infolist() if 'media' in n.filename or 'embed' in n.filename])
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:p>','\n',x)
print(re.sub(r'<[^>]+>','',x))
E
done; cd ..; ls papers papers/datasets | head -20; cat papers/datasets/mannino-2024.yaml; sed -n 1,60p tools/claims_check.py
```

```
<persisted-output>
Output too large (59.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7d9ac543-e537-47e2-a538-38fdebd30e17/tool-results/b2j0s4j0o.txt

Preview (first 2KB):
=== 10.1038-s41598-024-70996-1.supp-41598_2024_70996_MOESM1_ESM.docx
[('word/media/image1.tiff', 147046)]

SUPPLEMENTARY INFORMATION S1
To determine the sample size needed for this study, we conducted a power analysis for percentage sleep (NREM and REM) and wake (WAKE) using simulation from a beta distribution, which restricts values to the 0-1 interval and therefore appropriately accommodates percentages (Ferrari and Cribari-Neto, 2004). We relied on previously published percentage sleep and wake values for C57BL/6 mice from the four EEG-based studies that were summarized by Olivadoti and Opp (2008), which are presented in Table S2.1 of Supplementary Information S2, to serve as the ‘control’ groups. The following means and standard deviations (SD) among those four studies were: NREM – 0.536 (SD = 0.10); REM – 0.064 (SD = 0.007); WAKE – 0.401 (SD = 0.08). We designed our study with the intent of being able to detect a 5% difference or change in percentage sleep between sexes, so we used the following means and SD as the ‘treatment’ groups for comparison to the ‘control’ groups, assuming equal variances within the same sleep and wake types: NREM – 0.51 (SD = 0.1); REM – 0.061 (SD = 0.007); WAKE – 0.382 (SD = 0.08). The null hypothesis for this power analysis was that the means for the ‘control’ and ‘treatment’ groups within each sleep and wake type were equal.
...
</persisted-output>
```

**Agent calls Bash**

```bash
grep -l "archive: dryad" -r claims | head; ls docs
```

```
claims/didion-gency-2024.yaml
claims/ihlefeld-2019.yaml
claims/zemel-2023.yaml
claims/wang-2024.yaml
claims/dias-2025.yaml
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/mannino-2024.yaml; head -70 claims/didion-gency-2024.yaml; cat tools/claims_check.py; ls schema* ; ls claims | grep -i mannino
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-024-70996-1
title: The importance of including both sexes in preclinical sleep studies and analyses
datasets:
- archive: dryad
  id: 76hdr7t39
  relation: primary
# Claims for Didion-Gency, Vitasse, Buchmann, Gessler, Gisler, Schaub & Grossiord (2024), Plant
# Physiology 194, doi:10.1093/plphys/kiad565, on Dryad dataset 4j0zpc8hz (doi:10.5061/dryad.4j0zpc8hz).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-10-27,
# protocol pilot-10 as stated in docs/protocol.md (Reader).
#
# Text read: the version of record from Europe PMC (PMC10828195, full-text XML) as supplied under
# paper/, with Results, Discussion, Materials and methods, the legends of Figures 1 to 7, and the
# supplement (kiad565_supplementary_data.pdf as extracted text) with the legends of Supplemental
# Figures S1 to S7, Supplemental Tables S1 to S6 and Supplemental Methods S1 to S4. No PDF was
# supplied, so the figures were not seen. The R2 and P values printed inside Figures 1, 2 and S1
# are therefore not recorded. Equations 3 and 4 of Supplemental Methods S4 (complementarity and
# selection effects) are garbled in the extracted text (an averaging bar is lost). The paper links
[... 175 more lines not kept]
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7d9ac543-e537-47e2-a538-38fdebd30e17/tool-results/b2j0s4j0o.txt; grep -n "^===\|image\|xlsx" $f; grep -n -A45 "Table S2.1: Pub" $f | cut -c1-400; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.76hdr7t39" | python3 -I -c "
import json,sys;d=json.load(sys.stdin)
for k in('title','abstract','versionNumber','publicationDate','relatedWorks'):print(k,d.get(k))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd paper; mkdir -p $TMPDIR/sup; for i in 1 2 3; do python3 -I - *MOESM$i* $TMPDIR/sup $i <<'E'
import sys,zipfile,os
z=zipfile.ZipFile(sys.argv[1])
for n in z.namelist():
  if 'media/' in n: 
    p=os.path.join(sys.argv[2],sys.argv[3]+'_'+os.path.basename(n)); open(p,'wb').write(z.read(n)); print(p)
E
done; python3 -c "import PIL; print(PIL.__version__)"; which convert
```

```
Exit code 1
/tmp/claude-1001/sup/1_image1.tiff
/tmp/claude-1001/sup/2_image1.png
/tmp/claude-1001/sup/2_image2.png
/tmp/claude-1001/sup/3_image.jpg
/tmp/claude-1001/sup/3_image2.jpg
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL; print(PIL.__version__)
    ^^^^^^^^^^
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/3_image2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/2_image2.png"
}
```

Result: no output.

**Agent**

The full text and all three supplements are present, and the paper links no analysis code. I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.txt <<'E'
E
cat > claims/mannino-2024.yaml <<'E'
# Claims for Mannino et al. (2024), Scientific Reports, doi:10.1038/s41598-024-70996-1, "The importance
# of including both sexes in preclinical sleep studies and analyses", on Dryad dataset 76hdr7t39
# (doi:10.5061/dryad.76hdr7t39, "Data from: Biological sex differences in sleep of male and female
# c57bl/6 mice").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol pilot-20 as stated in docs/protocol.md (Reader).
#
# Text read: the version of record from Europe PMC (PMC11480430, open access JATS, flattened to text)
# as supplied under paper/, with the Methods, Results, Table 1, all figure legends, and the text of
# Supplementary Information S1 (power analysis, with its R script), S2 (piezo validation, Tables S2.1
# and S2.2) and S3 (simulated distributions). No PDF was supplied, so main Figures 1 to 8 were not
# seen. Figures S2.2 and S3.2 were seen in the supplement files. The only code in the paper is the R
# script for the power analysis in S1. The paper links no code for the mixed models or for the
# simulation exercise, so none was read. Of the dataset only the title, abstract, version number,
# publication date and related work on Dryad were read.
#
# Data the paper used. C57BL/6J mice, 10 to 20 weeks old, 140 males and 127 females (267), in 17
# sex-specific cohorts (about 16 mice each), singly housed, 12 h light and 12 h dark, females
# naturally cycling with no estrous staging. After at least 5 days of acclimation, 48 h (day 1 and
# day 2) in piezoelectric cages (Signal Solutions), scored in 10 s windows every 2 s. A two-state
# algorithm gives total sleep, and a three-state algorithm (Sleep Stats Data Explorer Version 4)
# gives NREM, REM-like sleep and WAKE. Variables per mouse, day and hour (ZT 0 to 23, light ZT 0 to
# 11, dark ZT 12 to 23) are the percentage of recording time in total sleep, NREM, REM-like sleep and
# WAKE, and the mean bout length in seconds of each (a bout is at least two consecutive epochs).
# Minutes in each state per 24 h day are the sums over all ZT of the day (Methods, Statistical
# analyses, paragraph 2). Each row needs the mouse, its sex, its cohort, the day and the ZT.
#
# Data that are not the paper's deposited recordings. The validation of the three-state algorithm (S2)
# uses simultaneous EEG/EMG and piezo recordings made at the University of Kentucky. The paper names no
# deposit for them. Published EEG values for male C57BL/6 mice (Table S2.1) are from four studies cited
# there and are printed in that table. The power analysis and the simulation exercise use numbers
# printed in the paper, not the recordings, and are marked with_inputs so that they are counted apart.
#
# Procedures used by the criteria below, each from the paper as cited. Details that the paper leaves
# open are named with their readings, and each reading is run.
#
# HOURLY MODEL (Methods, Statistical analyses, paragraphs 1 and 2). One model per outcome and state in
# R with glmmTMB, outcome ~ sex * day * bs(ZT) + (1 | cohort/animal), with sex and day categorical, ZT
# continuous, all mice, both days. Percentages, as proportions, have a Beta error distribution and a
# three-knot basis spline. Bout lengths have a negative-binomial error distribution and a five-knot
# basis spline. The link is not stated; glmmTMB's defaults (logit and log) are standard.
#   Open, what "three-knot" and "five-knot" mean. (K1) a cubic B-spline with three (five) interior
#   knots at quantiles of ZT; (K2) bs(ZT, df = 3) and bs(ZT, df = 5). The paper's description of knots
#   as points between which polynomials are fitted, and its search from two to seven knots, support K1.
#   Open, percentages of exactly 0 or 1, which a Beta distribution excludes and the paper does not
#   mention. (Z1) all proportions y moved inside the interval by (y (n - 1) + 0.5) / n, n the number of
#   rows, a standard choice; (Z2) those rows dropped. If there are none, Z does not apply.
#   Open, the negative-binomial form. (N1) nbinom2, variance mu + mu^2/theta; (N2) nbinom1, variance
#   proportional to mu. The paper's simulation with rnegbin() in MASS uses the N1 form, which supports N1.
#   Hours without a bout have no bout length and are left out (standard).
# DAILY MODEL (same paragraphs). One model per state with glmmTMB, minutes per day ~ sex * day +
#   (1 | cohort/animal), negative-binomial errors, read as N1 or N2.
# SEX CONTRAST. Female against male estimated conditional means from the model with emmeans, within each
#   day (and at each ZT for the hourly model), Tukey adjustment, alpha 0.05 (Methods, Statistical
#   analyses, paragraph 2; Figures 1, 3 and 5 legends).
#   Open, the family that Tukey's adjustment covers. (A1) the two sexes within one day (and ZT), where
#   it changes nothing; (A2) the four sex by day means (at one ZT). "Within and between days" in the
#   Methods allows A2.
# HOUR PATTERN RULE. The paper reports hours that differ and hours that do not. Each of the 24 ZT on
#   each of the 2 days is one test. An hour the paper calls different matches when p < 0.05 with the
#   sign the paper gives; an hour it calls similar matches when p >= 0.05. The pattern is reproduced
#   when at least 90% of the tests match in each group of hours the claim names, partially reproduced
#   when that fails but at least half of the tests in the "different" hours match, and not reproduced
#   otherwise. The 90% is the registry's usual 10% margin, not the paper's.
# READINGS. The outcome is the one that all the readings named for a claim give. When they differ, the
#   protocol's rule applies (Reader, step 3).
schema_version: 2
paper: doi:10.1038/s41598-024-70996-1
claims:
- id: table1-days-similar-percent
  statement: The hourly percentages of total sleep, NREM, REM-like sleep and WAKE do not differ
    between recording day 1 and day 2 for either sex.
  source: Results, Sleep-wake behavior was similar between day 1 and day 2, paragraph 1; Table 1,
    rows 1 to 4
  quote: No statistically significant differences existed between days, for either sex, for any outcome
    measure assessed in this study
  statistics:
  - about: total sleep (%), sex by day coefficient
    test: hierarchical generalized linear mixed model, Beta errors
    statistic: β = -0.02
    p: 0.87
    n: 140 male and 127 female mice
  - about: NREM sleep (%), sex by day coefficient
    test: hierarchical generalized linear mixed model, Beta errors
    statistic: β = -0.01
    p: 0.95
    n: 140 male and 127 female mice
  - about: REM sleep (%), sex by day coefficient
    test: hierarchical generalized linear mixed model, Beta errors
    statistic: β = -0.09
    p: 0.18
    n: 140 male and 127 female mice
  - about: WAKE (%), sex by day coefficient
    test: hierarchical generalized linear mixed model, Beta errors
    statistic: β = 0.03
    p: 0.82
    n: 140 male and 127 female mice
  criterion: A claim of absence, judged on the paper's test, the coefficient of the sex by day
    interaction in each state's hourly model (Table 1, footnote a) at p < 0.05 (Table 1 note).
    Reproduced when none of the four is significant, partially reproduced when one is, not
    reproduced when two or more are. Readings K and Z of the opening comment apply. The contrast
    coding is open, and in a model with sex by day by spline terms it decides what this coefficient
    means. The readings are (C1) R's default treatment coding, where it is the interaction at the
    lower end of the spline, ZT 0, and (C2) sum-to-zero coding of sex and day. C1 is what glmmTMB
    gives unless told otherwise. Report each β beside the paper's, and as a variant the day 1
    against day 2 contrasts within each sex at each ZT, as the statement speaks of either sex.
- id: table1-days-similar-minutes
  statement: The daily minutes of total sleep, NREM, REM-like sleep and WAKE do not differ between
    recording day 1 and day 2 for either sex.
  source: Results, Sleep-wake behavior was similar between day 1 and day 2, paragraph 1; Table 1,
    rows 5 to 8
  quote: No statistically significant differences existed between days, for either sex, for any outcome
    measure assessed in this study
  statistics:
  - about: total sleep (min), sex by day coefficient
    test: hierarchical generalized linear mixed model, negative-binomial errors
    statistic: β = -0.01
    p: 0.22
    n: 140 male and 127 female mice
  - about: NREM sleep (min), sex by day coefficient
    test: hierarchical generalized linear mixed model, negative-binomial errors
    statistic: β = 0.004
    p: 0.77
    n: 140 male and 127 female mice
  - about: REM sleep (min), sex by day coefficient
    test: hierarchical generalized linear mixed model, negative-binomial errors
    statistic: β = 0.04
    p: 0.07
    n: 140 male and 127 female mice
  - about: WAKE (min), sex by day coefficient
    test: hierarchical generalized linear mixed model, negative-binomial errors
    statistic: β = 0.0006
    p: 0.94
    n: 140 male and 127 female mice
  criterion: A claim of absence, judged on the paper's test, the coefficient of the sex by day
    interaction in each state's daily model (Table 1, footnote a) at p < 0.05 (Table 1 note).
    Reproduced when none of the four is significant, partially reproduced when one is, not
    reproduced when two or more are. Reading N of the opening comment applies. The coding of sex and
    day changes the size of β but not its p-value here. Report each β beside the paper's, and as a
    variant the day 1 against day 2 contrast within each sex.
- id: table1-days-similar-bouts
  statement: The mean bout lengths of total sleep, NREM, REM-like sleep and WAKE do not differ between
    recording day 1 and day 2 for either sex.
  source: Results, Sleep-wake behavior was similar between day 1 and day 2, paragraph 1; Table 1,
    rows 9 to 12
  quote: No statistically significant differences existed between days, for either sex, for any outcome
    measure assessed in this study
  statistics:
  - about: total sleep bout length, sex by day coefficient
    test: hierarchical generalized linear mixed model, negative-binomial errors
    statistic: β = -0.04
    p: 0.59
    n: 140 male and 127 female mice
  - about: NREM sleep bout length, sex by day coefficient
    test: hierarchical generalized linear mixed model, negative-binomial errors
    statistic: β = 0.10
    p: 0.16
    n: 140 male and 127 female mice
  - about: REM sleep bout length, sex by day coefficient
    test: hierarchical generalized linear mixed model, negative-binomial errors
    statistic: β = 0.003
    p: 0.95
    n: 140 male and 127 female mice
  - about: WAKE bout length, sex by day coefficient
    test: hierarchical generalized linear mixed model, negative-binomial errors
    statistic: β = 0.03
    p: 0.85
    n: 140 male and 127 female mice
  criterion: As table1-days-similar-percent, on the four hourly bout length models, with readings K
    and N of the opening comment and C1 and C2 of that claim.
- id: fig1a-total-sleep-percent
  statement: Females have a lower hourly percentage of total sleep than males in the first five hours
    of the light period (ZT 0 to 4) and the last nine of the dark period (ZT 15 to 23), and the
    sexes are similar from ZT 5 to ZT 14.
  source: Results, Sex differences in hourly sleep-wake behavior, paragraph 1; Figure 1A
  quote: female mice exhibited significantly less total sleep, determined with the two-state
    discriminator, than did males during the first five hours of the light period ... and the last nine
    hours of the dark period ... Total hourly percent sleep was similar between sexes within each day
    from ZT = 5 to ZT = 14
  statistics:
  - about: female against male, ZT 0 to 4, largest p of the reported range 0.0001 to 0.03
    test: contrast of estimated conditional means from the mixed model
    p: 0.03
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 15 to 23, largest p of the reported range 0.0001 to 0.02
    test: contrast of estimated conditional means from the mixed model
    p: 0.02
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 5 to 14, smallest p of the reported range 0.05 to 0.93
    test: contrast of estimated conditional means from the mixed model
    p: 0.05
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Hourly model of total sleep percentage (two-state algorithm), sex contrast at each ZT
    within each day, judged by the hour pattern rule of the opening comment. Different, female
    lower, at ZT 0 to 4 and 15 to 23; similar at ZT 5 to 14. Readings K, Z and A apply.
- id: fig1b-nrem-percent
  statement: Females have a lower hourly percentage of NREM sleep than males at every hour of the light
    and dark periods.
  source: Results, Sex differences in hourly sleep-wake behavior, paragraph 2; Figure 1B
  quote: Within each day, females exhibited significantly less hourly percent NREM sleep than males
    across the entire light ... and dark ... periods
  statistics:
  - about: female against male, ZT 0 to 11, largest p of the reported range 0.0001 to 0.04
    test: contrast of estimated conditional means from the mixed model
    p: 0.04
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 12 to 23, largest p of the reported range 0.0001 to 0.02
    test: contrast of estimated conditional means from the mixed model
    p: 0.02
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Hourly model of NREM percentage, sex contrast at each ZT within each day, judged by the
    hour pattern rule of the opening comment. Different, female lower, at ZT 0 to 23; no similar
    hours. Readings K, Z and A apply.
- id: fig1c-rem-percent
  statement: Females have a higher hourly percentage of REM-like sleep than males throughout the light
    period, and the sexes are similar throughout the dark period.
  source: Results, Sex differences in hourly sleep-wake behavior, paragraph 3; Figure 1C
  quote: Female mice exhibited significantly more REM-like hourly percent sleep than male mice across
    the entire light period ... In contrast, REM-like hourly percent sleep was similar between sexes
    during the entire dark period within each day
  statistics:
  - about: female against male, ZT 0 to 11, largest p of the reported range 0.0001 to 0.02
    test: contrast of estimated conditional means from the mixed model
    p: 0.02
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 12 to 23, smallest p of the reported range 0.07 to 0.97
    test: contrast of estimated conditional means from the mixed model
    p: 0.07
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Hourly model of REM-like percentage, sex contrast at each ZT within each day, judged by
    the hour pattern rule of the opening comment. Different, female higher, at ZT 0 to 11; similar at
    ZT 12 to 23. Readings K, Z and A apply.
- id: fig1d-wake-percent
  statement: Females have a higher hourly percentage of WAKE than males in the first five hours of the
    light period (ZT 0 to 4) and the last ten of the dark period (ZT 14 to 23), and the sexes are
    similar from ZT 5 to ZT 13.
  source: Results, Sex differences in hourly sleep-wake behavior, paragraph 4; Figure 1D
  quote: Female mice exhibited significantly more hourly percent WAKE than male mice during the first
    five hours of the light period ... and the last ten hours of the dark period ... Hourly percent
    WAKE was similar between sexes within each day from ZT 5 to ZT 13
  statistics:
  - about: female against male, ZT 0 to 4, largest p of the reported range 0.0003 to 0.04
    test: contrast of estimated conditional means from the mixed model
    p: 0.04
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 14 to 23, largest p of the reported range 0.0001 to 0.04
    test: contrast of estimated conditional means from the mixed model
    p: 0.04
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 5 to 13, smallest p of the reported range 0.05 to 0.99
    test: contrast of estimated conditional means from the mixed model
    p: 0.05
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Hourly model of WAKE percentage, sex contrast at each ZT within each day, judged by the
    hour pattern rule of the opening comment. Different, female higher, at ZT 0 to 4 and 14 to 23;
    similar at ZT 5 to 13. Readings K, Z and A apply.
- id: hourly-percent-effect-sizes
  statement: The standardized effect sizes of the significant sex differences in hourly percentages are
    small, at most 0.11 for total sleep, 0.10 for NREM, 0.01 for REM-like sleep and 0.10 for WAKE.
  source: Results, Sex differences in hourly sleep-wake behavior, last sentence of each of paragraphs
    1 to 4
  quote: Standardized effect sizes for supported differences in total hourly percent sleep between
    sexes were small ... Standardized effect sizes for supported differences in NREM hourly percent
    sleep between sexes were small at all ZTs ... Standardized effect sizes for supported
    differences in REM-like hourly percent sleep between sexes were small at all ZTs ... Standardized
    effect sizes for supported differences in hourly percent WAKE between sexes were small at all ZT
  depends_on:
  - fig1a-total-sleep-percent
  - fig1b-nrem-percent
  - fig1c-rem-percent
  - fig1d-wake-percent
  expected:
  - quantity: largest d, total sleep percentage
    value: 0.11
    tolerance: 0.011
  - quantity: largest d, NREM percentage
    value: 0.10
    tolerance: 0.01
  - quantity: largest d, REM-like percentage
    value: 0.01
    tolerance: 0.005
  - quantity: largest d, WAKE percentage
    value: 0.10
    tolerance: 0.01
  criterion: For each state, the largest absolute d over the ZT and days where the sex contrast has
    p < 0.05. The paper obtained d with emmeans (Methods, Statistical analyses, paragraph 2) and does
    not say what the difference is divided by. The readings are (E1) emmeans eff_size() on the link
    scale contrast with sigma = sigma(model), which in glmmTMB is the dispersion parameter for these
    families, and (E2) Cohen's d of the observed values, female against male at each ZT and day, over
    their pooled standard deviation. E1 follows the named package. Reproduced when all four maxima are
    within tolerance under one reading; partially reproduced when they are not, but all are at most
    0.20, the upper end of the paper's class "small". The tolerance is 10%, or half of the last
    printed digit where that is larger. Readings K, Z and A apply.
- id: fig2-cohorts-percent
  statement: Hourly percentages vary little among the 17 cohorts. No cohort's random intercept is
    significant for total sleep, NREM or WAKE, and for REM-like sleep only cohort 8's is, which is
    positive.
  source: Results, Sex differences in hourly sleep-wake behavior, paragraph 5; Figure 2
  quote: Variation in total sleep time, NREM sleep, and WAKE among cohorts was nominal and not
    statistically significant. Variation in REM-like sleep among cohorts was nominal and not
    statistically significant, except for cohort 8 that exhibited a positive effect
  criterion: From the four hourly percentage models, the cohort random intercepts with 95% confidence
    intervals, as Figure 2 shows (legend). A cohort is significant when its interval excludes zero
    on the link scale. The paper does not say how the intervals were made; the conditional mode plus
    or minus 1.96 conditional standard deviations from glmmTMB's ranef is the standard choice.
    Reproduced when no interval excludes zero for total sleep, NREM and WAKE, and for REM-like sleep
    only cohort 8's does, above zero. Partially reproduced when cohort 8 has a positive interval for
    REM-like sleep and at most three other cohort and state pairs of the 68 are significant. Not
    reproduced otherwise. If the dataset numbers its cohorts differently, the one significant cohort
    is reported under the dataset's label. Readings K and Z apply.
- id: fig3a-total-sleep-minutes
  statement: Females have less total sleep per day than males on both days.
  source: Results, Sex differences in daily sleep-wake behavior, paragraph 1; Figure 3A
  quote: Female mice exhibited less daily total sleep ( p < 0.0001; Fig. 3 A)
  statistics:
  - test: contrast of estimated conditional means from the mixed model
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Daily model of total sleep minutes (two-state algorithm), sex contrast within each day.
    Reproduced when females are lower at p < 0.05 on both days (Figure 3 legend's threshold),
    partially reproduced on one day only. Say whether p < 0.0001 holds. Readings N and A apply.
- id: fig3b-nrem-minutes
  statement: Females have less NREM sleep per day than males on both days.
  source: Results, Sex differences in daily sleep-wake behavior, paragraph 1; Figure 3B
  quote: less daily NREM sleep time ( p < 0.0001; Fig. 3 B) than male mice
  statistics:
  - test: contrast of estimated conditional means from the mixed model
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Daily model of NREM minutes, sex contrast within each day. Reproduced when females are
    lower at p < 0.05 on both days, partially reproduced on one day only. Say whether p < 0.0001
    holds. Readings N and A apply.
- id: fig3c-rem-minutes
  statement: Females have more REM-like sleep per day than males on both days.
  source: Results, Sex differences in daily sleep-wake behavior, paragraph 1; Figure 3C
  quote: Female mice exhibited more daily REM-like sleep time than male mice
  statistics:
  - about: female against male within a day, smaller p of the reported range
    test: contrast of estimated conditional means from the mixed model
    p: 0.01
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male within a day, larger p of the reported range
    test: contrast of estimated conditional means from the mixed model
    p: 0.04
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Daily model of REM-like minutes, sex contrast within each day. Reproduced when females
    are higher at p < 0.05 on both days, partially reproduced on one day only. Readings N and A
    apply.
- id: fig3d-wake-minutes
  statement: Females have more minutes of WAKE per day than males on both days.
  source: Results, Sex differences in daily sleep-wake behavior, paragraph 1; Figure 3D
  quote: Within each day, female mice exhibited significantly more minutes of WAKE than did male mice
  statistics:
  - test: contrast of estimated conditional means from the mixed model
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Daily model of WAKE minutes, sex contrast within each day. Reproduced when females are
    higher at p < 0.05 on both days, partially reproduced on one day only. Say whether p < 0.0001
    holds. Readings N and A apply.
- id: fig3-daily-effect-sizes
  statement: The standardized effect sizes of the sex differences in daily minutes are large for
    REM-like sleep (1.72 to 2.23) and small for total sleep and NREM (at most 0.06) and WAKE (0.07).
  source: Results, Sex differences in daily sleep-wake behavior, paragraph 1
  quote: although the standardized effect sizes were small ( d ≤ 0.06). Female mice exhibited more daily
    REM-like sleep time than male mice ... and the standardized effect sizes were large ( d =
    1.72–2.23) ... although the standardized effect sizes were small ( d = 0.07)
  depends_on:
  - fig3a-total-sleep-minutes
  - fig3b-nrem-minutes
  - fig3c-rem-minutes
  - fig3d-wake-minutes
  expected:
  - quantity: smaller d of the two days, REM-like minutes
    value: 1.72
    tolerance: 0.172
  - quantity: larger d of the two days, REM-like minutes
    value: 2.23
    tolerance: 0.223
  - quantity: largest d, total sleep and NREM minutes
    value: 0.06
    tolerance: 0.006
  - quantity: d, WAKE minutes
    value: 0.07
    tolerance: 0.007
  criterion: Absolute d of the female against male contrast within each day, from the daily models. The
    divisor is not stated; the readings are E1 and E2 of hourly-percent-effect-sizes, with E2 on
    minutes per mouse within a day. Reproduced when all four values are within tolerance under one
    reading. Partially reproduced when, under one reading, d exceeds 0.8 for REM-like sleep on both
    days and is at most 0.20 for the other three, the paper's classes "large" and "small" (Methods,
    Statistical analyses, paragraph 2). Readings N and A apply.
- id: fig4-cohorts-minutes
  statement: Daily minutes vary little among cohorts. No cohort's random intercept is significant for
    total sleep, NREM or WAKE, and for REM-like sleep only cohort 8's is, which is positive.
  source: Results, Sex differences in daily sleep-wake behavior, paragraph 2; Figure 4
  quote: Variation in daily total sleep time, NREM sleep time, and WAKE time was nominal and not
    statistically significant. Similar to hourly percent sleep, the variation in daily REM-like sleep
    among cohorts, was nominal and not statistically significant, except for cohort 8 that exhibited
    a positive effect
  criterion: As fig2-cohorts-percent, from the four daily models (Figure 4 legend), with reading N in
    place of K and Z.
- id: table-s2-1-percent-by-period
  statement: Averaged over the light and the dark period, males spend 59.8% and 21.1% of recording time
    in NREM, 6.8% and 4.6% in REM-like sleep and 33.4% and 74.3% in WAKE; females spend 54.2% and
    18.3%, 8.7% and 4.9%, and 37.1% and 76.8%.
  source: Supplementary Information S2, Table S2.1, rows "This study (males)" and "This study (females)"
  inferred: The numbers are only in Table S2.1; no sentence states them.
  expected:
  - quantity: NREM, light period, males
    value: 59.8
    tolerance: 0.8
    unit: "%"
  - quantity: NREM, dark period, males
    value: 21.1
    tolerance: 1.0
    unit: "%"
  - quantity: NREM, light period, females
    value: 54.2
    tolerance: 1.0
    unit: "%"
  - quantity: NREM, dark period, females
    value: 18.3
    tolerance: 1.0
    unit: "%"
  - quantity: REM-like, light period, males
    value: 6.8
    tolerance: 0.2
    unit: "%"
  - quantity: REM-like, dark period, males
    value: 4.6
    tolerance: 0.2
    unit: "%"
  - quantity: REM-like, light period, females
    value: 8.7
    tolerance: 0.4
    unit: "%"
  - quantity: REM-like, dark period, females
    value: 4.9
    tolerance: 0.2
    unit: "%"
  - quantity: WAKE, light period, males
    value: 33.4
    tolerance: 0.8
    unit: "%"
  - quantity: WAKE, dark period, males
    value: 74.3
    tolerance: 1.0
    unit: "%"
  - quantity: WAKE, light period, females
    value: 37.1
    tolerance: 1.0
    unit: "%"
  - quantity: WAKE, dark period, females
    value: 76.8
    tolerance: 1.2
    unit: "%"
  criterion: Mean percentage of recording time over ZT 0 to 11 (light) and ZT 12 to 23 (dark) by sex.
    The table gives mean and standard error; each tolerance is twice the printed standard error, about
    a 95% confidence interval. The table does not say which days enter. The readings are (V1) both days
    pooled, each mouse averaged first, (V2) day 1 only and (V3) day 2 only. Reproduced when all twelve
    values are within tolerance under one reading; partially reproduced when at least six are.
- id: table-s2-1-males-like-eeg
  statement: The percentages of NREM, REM-like sleep and WAKE of the male mice are similar to those that
    published EEG studies found in male C57BL/6 mice.
  source: Discussion, paragraph 8 (on classification of REM-like sleep); Supplementary Information S2,
    Table S2.1
  quote: our reported results for NREM sleep, REM-like sleep, and WAKE for male mice are similar to
    published results from other studies that used EEG to determine sleep in male C57BL/6 mice
  data: with_inputs
  depends_on:
  - table-s2-1-percent-by-period
  criterion: The paper gives no test or threshold for "similar". The comparison is the one Table S2.1
    makes, the male means against the four EEG studies' means printed there (Franken 1998, Veasey 2000,
    Toth and Opp 2001, Morrow and Opp 2005). Their ranges are NREM 49.3 to 56.9% light and 22.0 to
    32.4% dark, REM 5.4 to 7.0% light and 1.8 to 3.2% dark, WAKE 37.6 to 43.6% light and 64.3 to 75.3%
    dark. A male mean is similar when it lies inside the range widened by 10% of each bound, the
    registry's rule for a range. Reproduced when all six are, partially reproduced when three to five
    are. By this rule the paper's own printed male means give four of six (REM dark and WAKE light fall
    outside), so a partial outcome says as much about the word "similar" as about the data; say so in
    the notes. Readings V1 to V3 of table-s2-1-percent-by-period apply.
- id: fig5a-total-sleep-bouts
  statement: Females have shorter total sleep bouts than males throughout the light period (ZT 0 to 11)
    and from ZT 17 to ZT 22, and the sexes are similar from ZT 12 to ZT 16.
  source: Results, Sex differences in sleep architecture, paragraph 1; Figure 5A
  quote: For total sleep, female mice exhibited significantly shorter bout lengths than male mice across
    the entire light period ... and between ZT 17 and ZT 22 during the dark period ... In contrast, bout
    lengths for total sleep were similar between sexes from ZT 12 to ZT 16 within each day
  statistics:
  - about: female against male, ZT 0 to 11, largest p of the reported range 0.0001 to 0.01
    test: contrast of estimated conditional means from the mixed model
    p: 0.01
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 17 to 22, largest p of the reported range 0.0001 to 0.007
    test: contrast of estimated conditional means from the mixed model
    p: 0.007
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 12 to 16, smallest p of the reported range 0.18 to 0.79
    test: contrast of estimated conditional means from the mixed model
    p: 0.18
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Hourly model of total sleep bout length, sex contrast at each ZT within each day, judged by
    the hour pattern rule of the opening comment. Different, female shorter, at ZT 0 to 11 and 17 to
    22; similar at ZT 12 to 16. The paper does not say what holds at ZT 23, so it is reported and not
    counted. Readings K, N and A apply.
- id: fig5b-nrem-bouts
  statement: Females have shorter NREM bouts than males at every hour except ZT 23, where the sexes are
    similar.
  source: Results, Sex differences in sleep architecture, paragraph 2; Figure 5B
  quote: Female mice had shorter NREM sleep bout lengths than male mice during the light period ... and
    during most of the dark period (ZT 12–22; p < 0.0001), except at ZT = 23
  statistics:
  - about: female against male, ZT 0 to 22
    test: contrast of estimated conditional means from the mixed model
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 23
    test: contrast of estimated conditional means from the mixed model
    p: 0.89
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Hourly model of NREM bout length, sex contrast at each ZT within each day, judged by the
    hour pattern rule of the opening comment. Different, female shorter, at ZT 0 to 22; similar at ZT
    23, where both days must match. Say whether p < 0.0001 holds at ZT 0 to 22. Readings K, N and A
    apply.
- id: fig5c-rem-bouts
  statement: Females have longer REM-like bouts than males in the first hours of the dark period, from
    ZT 12, and the sexes are similar throughout the light period and in the last seven hours of the
    dark period.
  source: Results, Sex differences in sleep architecture, paragraph 3; Figure 5C
  quote: REM-like sleep bout lengths were similar between sexes across the entire light period ... and
    during the last seven hours of the dark period (ZT 17–23; p = 0.07–0.87). In contrast, female mice
    exhibited significantly longer REM-like sleep bouts during the first five hours of the dark period
    (ZT 12–17; p = 0.0002–0.02
  statistics:
  - about: female against male, first five hours of the dark period, largest p of the reported range
      0.0002 to 0.02
    test: contrast of estimated conditional means from the mixed model
    p: 0.02
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 0 to 11, smallest p of the reported range 0.05 to 0.89
    test: contrast of estimated conditional means from the mixed model
    p: 0.05
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 17 to 23, smallest p of the reported range 0.07 to 0.87
    test: contrast of estimated conditional means from the mixed model
    p: 0.07
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Hourly model of REM-like bout length, sex contrast at each ZT within each day, judged by the
    hour pattern rule of the opening comment. The paper puts ZT 17 in both groups. The readings are
    (W1) different, female longer, at ZT 12 to 16, the "first five hours", and similar at ZT 0 to 11
    and 17 to 23, the "last seven hours"; (W2) different at ZT 12 to 17 and similar at ZT 0 to 11 and
    18 to 23. This is one reported range read two ways, so a match under either W1 or W2 counts.
    Readings K, N and A apply.
- id: fig5d-wake-bouts
  statement: Females have longer WAKE bouts than males during the dark period, except at ZT 16 and ZT
    22, and the sexes are similar throughout the light period.
  source: Results, Sex differences in sleep architecture, paragraph 4; Figure 5D
  quote: WAKE bout lengths were similar between sexes during the light period ... but differed between
    sexes during the dark period (ZT 12–23; p = 0.0001–0.03), except at ZT = 16 and ZT = 22 ... Female
    mice exhibited longer WAKE bouts during the dark period
  statistics:
  - about: female against male, ZT 12 to 23 without 16 and 22, largest p of the reported range 0.0001 to
      0.03
    test: contrast of estimated conditional means from the mixed model
    p: 0.03
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 0 to 11, smallest p of the reported range 0.05 to 0.96
    test: contrast of estimated conditional means from the mixed model
    p: 0.05
    corrected: Tukey
    n: 140 male and 127 female mice
  - about: female against male, ZT 16 and 22, smallest p of the reported range 0.11 to 0.85
    test: contrast of estimated conditional means from the mixed model
    p: 0.11
    corrected: Tukey
    n: 140 male and 127 female mice
  criterion: Hourly model of WAKE bout length, sex contrast at each ZT within each day, judged by the
    hour pattern rule of the opening comment. Different, female longer, at ZT 12 to 15, 17 to 21 and
    23; similar at ZT 0 to 11, 16 and 22. Readings K, N and A apply.
- id: fig5-bout-effect-sizes
  statement: The standardized effect sizes of the sex differences in bout length are small for total
    sleep (at most 0.01), NREM (at most 0.02) and WAKE (at most 0.01), and small to medium for
    REM-like sleep (0.15 to 0.28).
  source: Results, Sex differences in sleep architecture, last sentence of each of paragraphs 1 to 4
  quote: Standardized effect sizes for supported differences in total bout lengths between sexes were
    small at all ZTs ... Standardized effect sizes for sex differences in NREM sleep bout lengths were
    small at all time points ... Standardized effect sizes for sex differences in REM-like sleep bout
    lengths were small to medium ( d = 0.15–0.28) ... Standardized effect sizes for sex differences in
    WAKE bout length were small at all time points
  depends_on:
  - fig5a-total-sleep-bouts
  - fig5b-nrem-bouts
  - fig5c-rem-bouts
  - fig5d-wake-bouts
  expected:
  - quantity: largest d, total sleep bout length
    value: 0.01
    tolerance: 0.005
  - quantity: largest d, NREM bout length
    value: 0.02
    tolerance: 0.005
  - quantity: smallest d, REM-like bout length
    value: 0.15
    tolerance: 0.015
  - quantity: largest d, REM-like bout length
    value: 0.28
    tolerance: 0.028
  - quantity: largest d, WAKE bout length
    value: 0.01
    tolerance: 0.005
  criterion: As hourly-percent-effect-sizes, with its readings E1 and E2, on the hourly bout length
    models, over the ZT and days with p < 0.05 (the paper says "supported differences" for total
    sleep, and its range for REM-like sleep is read the same way). Reproduced when all five values are
    within tolerance under one reading. Partially reproduced when, under one reading, d is at most 0.20
    for total sleep, NREM and WAKE and the largest d for REM-like sleep exceeds each of theirs. The
    tolerance is 10%, or half of the last printed digit where that is larger. Readings K, N and A apply.
- id: fig6-cohorts-bouts
  statement: Bout lengths vary little among cohorts. No cohort's random intercept is significant, except
    cohort 4's for total sleep bout length, which is strongly positive.
  source: Results, Sex differences in sleep architecture, paragraph 5; Figure 6
  quote: Variation in total bout lengths among cohorts, which the model accounted for via random
    intercepts, was nominal and not statistically significant, except for cohort 4 that exhibited a
    strong positive effect ... Variation in NREM bout lengths (Fig. 6 B), REM-like bout lengths (Fig. 6
    C), and WAKE bout lengths (Fig. 6 D) was nominal and not statistically significant
  criterion: Intervals and significance as in fig2-cohorts-percent, from the four hourly bout length
    models (Figure 6 legend). Reproduced when only cohort 4's interval for total sleep excludes zero,
    above it. Partially reproduced when that holds and at most three other cohort and state pairs of
    the 68 are significant. Not reproduced otherwise. The text and the legend of Figure 6 disagree on
    which of panels B and C is NREM, which does not matter here as neither has a significant cohort.
    Readings K and N apply.
- id: dark-period-largest-differences
  statement: The sex differences in time spent asleep and in bout length are greatest during the dark
    period.
  source: Discussion, paragraph 3
  quote: sex differences in the amount of time spent sleeping, and the duration of bout lengths are
    greatest during the dark period
  criterion: The paper reports no test and no measure of "greatest". Two parts are compared between the
    dark period (ZT 12 to 23) and the light period (ZT 0 to 11), both days, (i) total sleep percentage
    and (ii) total sleep, NREM, REM-like and WAKE bout lengths. The readings of the size of the
    difference are (G1) the absolute difference between the sexes' observed means over the period; (G2)
    G1 divided by the male mean; (G3) the number of ZT and day tests with p < 0.05 in fig1a and fig5a to
    fig5d. Part (i) holds when the dark value is larger, part (ii) when it is larger for at least three
    of the four bout lengths. Reproduced when both parts hold, partially reproduced when one does.
    Numbers printed in the paper already bear on this. Table S2.1 gives a larger absolute sex difference
    in NREM in the light (5.6 points) than in the dark (2.8 points), while Results count nine dark and
    five light hours for total sleep.
  depends_on:
  - fig1a-total-sleep-percent
  - fig5a-total-sleep-bouts
  - fig5b-nrem-bouts
  - fig5c-rem-bouts
  - fig5d-wake-bouts
- id: figs1-1-power-analysis
  statement: To detect a 5% difference between two groups with a power of 0.80, 240 individuals are
    needed for the percentage of NREM, 90 for REM and 260 for WAKE; for 0.90, 270 are needed for NREM,
    110 for REM and more than 300 for WAKE.
  source: Supplementary Information S1, paragraph 3; Figure S1.1
  quote: For percentage NREM sleep, a sample size of 240 individuals were necessary to achieve the
    minimum power of 0.80, whereas 270 individuals were necessary to achieve 0.90 power. For percentage
    REM sleep, a minimum sample size of 90 individuals were necessary to achieve the minimum power of
    0.80, whereas 110 individuals were necessary to achieve 0.90 power. For percentage WAKE, a minimum
    sample size of 260 individuals were necessary
  data: with_inputs
  expected:
  - quantity: sample size for 0.80 power, NREM
    value: 240
    tolerance: 24
    unit: individuals
  - quantity: sample size for 0.80 power, REM
    value: 90
    tolerance: 10
    unit: individuals
  - quantity: sample size for 0.80 power, WAKE
    value: 260
    tolerance: 26
    unit: individuals
  - quantity: sample size for 0.90 power, NREM
    value: 270
    tolerance: 27
    unit: individuals
  - quantity: sample size for 0.90 power, REM
    value: 110
    tolerance: 11
    unit: individuals
  criterion: Run the R script printed in S1 as it stands (BetaPASS 1.1-2, betapower(), 100 trials, sample
    sizes 10 to 300 by 10, seed = 1, logit link, alpha 0.05). It uses no recordings; its means and
    standard deviations come from the four EEG studies of Table S2.1. The sample size needed is the
    smallest on the grid at which the script's beta regression power reaches 0.80 or 0.90. The paper
    does not say how a power curve that dips again is read; that smallest size is the literal reading.
    Reproduced when all five are within tolerance and WAKE does not reach 0.90 by 300, partially
    reproduced when the three for 0.80 are. The tolerance is 10%, or one grid step of 10 where that is
    larger. The seed is the script's own; the protocol's five seeds are shown as a variant. Say whether
    betapower() counts individuals per group or in all, since the paper uses the number as a total.
- id: fig7a-equal-interaction-model
  statement: In simulated data with equal numbers of females and males and a treatment that acts only on
    females, a model with a sex by treatment interaction detects both the sex difference and the
    female treatment effect, and its 95% confidence intervals all include the true means.
  source: Results, Simulation exercise, paragraph 1; Figure 7A
  quote: the statistical model that included a sex × treatment interaction accurately estimated
    differences in the simulated sleep time between sexes ( p = 0.0001) and the true female-specific
    treatment response ( p = 0.03; Fig. 7 A). All sex × treatment-specific 95% confidence intervals
    estimated by that model included the true means
  statistics:
  - about: difference between sexes
    test: generalized linear model, negative-binomial errors, sex by treatment interaction
    p: 0.0001
    n: 200 simulated mice, 50 per sex and treatment
  - about: treatment against control in females
    test: generalized linear model, negative-binomial errors, sex by treatment interaction
    p: 0.03
    n: 200 simulated mice, 50 per sex and treatment
  data: with_inputs
  criterion: Simulation as Methods, Simulation exercise, paragraphs 2 and 4. Total minutes slept per
    group from rnegbin() (R package MASS) with mean and variance 615 and 3137 (female control), 645 and
    3419 (female treatment), 665 and 3613 (male control), 670 and 3663 (male treatment), which all
    correspond to theta = mean^2 / (variance - mean) of about 150; 50 mice per group; glmmTMB, minutes ~
    sex * treatment, negative-binomial errors (nbinom2, the form rnegbin draws from), estimated marginal
    means with 95% intervals. A draw shows the finding when female and male controls differ and female
    treatment and control differ, both at p < 0.05, and all four intervals include the true means. The
    paper does not give the seed or the number of simulated datasets. The readings are (D1) one dataset
    per scenario, as Figure 7 shows, drawn with the claim's seed; (D2) 1000 datasets, the finding
    holding when more than half show both effects and the intervals' mean coverage is at least 90%. The
    adjustment of the contrasts is open, (T1) none or (T2) Tukey over the four group means, which the
    Methods use for the empirical data. Reproduced when all of it holds, partially reproduced when one
    of the two effects is detected.
- id: fig7b-equal-mixed-sex-model
  statement: On the same simulated data with equal numbers of females and males, a model with a treatment
    effect only (a mixed sex analysis) fails to detect the treatment effect.
  source: Results, Simulation exercise, paragraph 1; Figure 7B
  quote: the statistical model that only included a treatment fixed effect (i.e., a ‘mixed sex’ analysis)
    failed to detect the true effects ( p = 0.23; Fig. 7 B)
  statistics:
  - about: treatment against control, sexes combined
    test: generalized linear model, negative-binomial errors, treatment only
    p: 0.23
    n: 200 simulated mice, 100 per treatment
  data: with_inputs
  criterion: The datasets of fig7a-equal-interaction-model (same seed), glmmTMB, minutes ~ treatment,
    negative-binomial errors. A claim of absence, judged on the treatment effect at p < 0.05. Reproduced
    when it is not significant, not reproduced when it is. Under reading D1 this is one dataset, under
    D2 the finding holds when more than half of 1000 datasets give p >= 0.05. Report which true means the
    two intervals include; the paper says only the female treatment mean.
- id: fig8a-unequal-interaction-model
  statement: In simulated data with fewer females than males, the model with a sex by treatment
    interaction detects neither the baseline sex difference nor the female treatment effect, although
    its 95% confidence intervals all include the true means.
  source: Results, Simulation exercise, paragraph 2; Figure 8A
  quote: the greater uncertainty induced by the smaller female sample size resulted in the model not
    detecting the true significant baseline difference in total minutes slept or the true
    female-specific treatment response ( p ≥ 0.27; Fig. 8 A). All sex × treatment-specific 95% confidence
    intervals estimated by that model included the true means
  statistics:
  - about: baseline sex difference and female treatment effect, the smaller of the p-values (printed as
      p ≥ 0.27)
    test: generalized linear model, negative-binomial errors, sex by treatment interaction
    p: 0.27
    p_relation: ">"
    n: 200 simulated mice in the Methods (50 females, 150 males), 150 in the Figure 8 legend
  data: with_inputs
  criterion: As fig7a-equal-interaction-model, with its true means and variances and its readings D and T,
    and unequal groups. The paper gives two group sizes. The readings are (U1) 25 females and 75 males
    per treatment, 200 in all (Methods, Simulation exercise, paragraph 3), and (U2) 25 females and 50
    males per treatment, 150 in all (Figure 8 and Figure S3.2 legends). A claim of absence with two
    tests, female against male controls and female treatment against female control, at p < 0.05.
    Reproduced when neither is significant and the four intervals include the true means (under D2,
    each test not significant in more than half of the datasets and mean coverage at least 90%),
    partially reproduced when one of the two is not significant, not reproduced when both are
    significant.
- id: fig8b-unequal-mixed-sex-model
  statement: On the same simulated data with fewer females than males, the model with a treatment effect
    only fails to detect the treatment effect.
  source: Results, Simulation exercise, paragraph 2; Figure 8B
  quote: The model that only included a treatment fixed effect (i.e., a ‘mixed sex’ analysis) failed to
    detect the true effects ( p = 0.46; Fig. 8 B)
  statistics:
  - about: treatment against control, sexes combined
    test: generalized linear model, negative-binomial errors, treatment only
    p: 0.46
    n: 200 simulated mice in the Methods (50 females, 150 males), 150 in the Figure 8 legend
  data: with_inputs
  criterion: As fig7b-equal-mixed-sex-model, on the datasets of fig8a-unequal-interaction-model, with
    readings D, U1 and U2. Report which true means the two intervals include; the paper says two of the
    four.
- id: simulation-bias
  statement: Estimates from the mixed sex model are more biased from the true means (25.00% for control
    and 12.50% for treatment with equal groups, 28.00% and 15.50% with unequal groups) than those of the
    interaction model (3.39% and 2.61%).
  source: Results, Simulation exercise, paragraphs 1 and 2
  quote: marginal mean point estimates were nominally biased relative to the true means (bias = 3.39%)
    ... The average bias between the marginal mean point estimates from this model and the true means was
    25.00% and 12.50% for the control and treatment groups, respectively ... (bias = 2.61%) ... The
    average bias between the marginal mean point estimates from this model and the true means was 28.00%
    and 15.50% for the control and treatment groups, respectively
  data: with_inputs
  depends_on:
  - fig7a-equal-interaction-model
  - fig7b-equal-mixed-sex-model
  - fig8a-unequal-interaction-model
  - fig8b-unequal-mixed-sex-model
  expected:
  - quantity: mixed sex model, control, equal groups
    value: 25.0
    tolerance: 2.5
    unit: "%"
  - quantity: mixed sex model, treatment, equal groups
    value: 12.5
    tolerance: 1.25
    unit: "%"
  - quantity: mixed sex model, control, unequal groups
    value: 28.0
    tolerance: 2.8
    unit: "%"
  - quantity: mixed sex model, treatment, unequal groups
    value: 15.5
    tolerance: 1.55
    unit: "%"
  criterion: Bias of the estimated marginal means (minutes) of the four models against the true means the
    Methods list, averaged over the two sexes' true means for the mixed sex model and over the four
    groups for the interaction model. The Methods say "point estimate relative bias" from the R package
    SimDesign and do not say how it was averaged. The readings are (B1) mean absolute difference as a
    percentage of the true mean; (B2) mean absolute difference in minutes, printed as a percentage. The
    true means themselves speak for B2, as the middle of 615 and 665 lies 25 minutes from each, and that
    of 645 and 670 lies 12.5 minutes from each, about 4% and 2% of the means. Reproduced when, under one
    of B1 and B2, the four mixed sex values are within tolerance and exceed the interaction model's
    value of the same scenario; partially reproduced when they exceed it but are not all within
    tolerance. The interaction model's 3.39 and 2.61 depend on the draw, whose seed is not given, so
    they are reported and not matched. Readings D, U1 and U2 apply.
- id: table-s2-2-piezo-against-eeg
  statement: Scored every 2 s against human-scored EEG/EMG, the piezo three-state algorithm has a recall
    of 91% for WAKE, 92% for NREM and 42% for REM, and a precision of 92%, 88% and 55%.
  source: Supplementary Information S2, paragraphs 2 and 3; Table S2.2
  quote: For sleep and wake (combining NREM and REM), agreement with EEG/EMG is in the 90% range for both
    precision and recall, which is close to the human scored results. However, the REM classification
    drops to a 50% agreement
  expected:
  - quantity: recall, WAKE
    value: 91
    tolerance: 9.1
    unit: "%"
  - quantity: recall, NREM
    value: 92
    tolerance: 9.2
    unit: "%"
  - quantity: recall, REM
    value: 42
    tolerance: 4.2
    unit: "%"
  - quantity: precision, WAKE
    value: 92
    tolerance: 9.2
    unit: "%"
  - quantity: precision, NREM
    value: 88
    tolerance: 8.8
    unit: "%"
  - quantity: precision, REM
    value: 55
    tolerance: 5.5
    unit: "%"
  criterion: Needs the simultaneous 24 h EEG/EMG and piezo recordings of the University of Kentucky, for
    which the paper names no deposit. EEG/EMG scores of two human scorers on 4 s intervals, up-sampled to
    the piezo algorithm's 2 s intervals, only intervals where the scorers agree (S2, paragraph 2).
    Reproduced when all six values are within tolerance. Recomputing them from the counts printed in
    Table S2.2 is not a test of the finding.
- id: figs2-2-rem-bland-altman
  statement: For REM percentages over 1 h intervals, the piezo algorithm differs from human scoring by a
    smaller bias than two human scorers differ from each other (-0.17% against 0.88%), with limits of
    agreement about twice as wide (about 7% against 3.5% around the bias).
  source: Supplementary Information S2, paragraph 5; Figure S2.2
  quote: This results in a smaller bias, but the level of agreement range compared to the human scored
    range nearly doubles to about 7% around the bias
  expected:
  - quantity: bias between the two human scorers
    value: 0.88
    tolerance: 0.088
    unit: "%"
  - quantity: bias of the piezo algorithm against the human scorers
    value: -0.17
    tolerance: 0.017
    unit: "%"
  - quantity: half-width of the limits of agreement, human scorers
    value: 3.5
    tolerance: 0.35
    unit: "%"
  - quantity: half-width of the limits of agreement, piezo algorithm
    value: 7
    tolerance: 0.7
    unit: "%"
  criterion: Needs the recordings of table-s2-2-piezo-against-eeg. Bias is the mean difference, and the
    half-width is 1.97 times the standard deviation of the differences (Figure S2.2 legend), over 1 h
    intervals. The biases are the values printed in Figure S2.2. The step between intervals is given only
    for Figure S2.1 (5 min); for Figure S2.2 it is open, (I1) 5 min steps or (I2) separate hours.
    Reproduced when all four values are within tolerance.
E
python tools/claims_check.py claims/mannino-2024.yaml paper/*.txt; grep -n "—\|[Rr]ather" claims/mannino-2024.yaml; python -c "
import yaml;c=yaml.safe_load(open('claims/mannino-2024.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','expected','criterion')])
ids={x['id'] for x in c};print([d for x in c for d in x.get('depends_on',[]) if d not in ids])"; git status --short
```

**Agent calls Bash**

```bash
awk '/^## Discussion/{f=1;next}/^## Supp/{f=0} f&&NF{n++; print n": "substr($0,1,70)}' paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/3_image.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/mannino-2024.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("source: Discussion, paragraph 8 (on classification","source: Discussion, paragraph 10 (on classification")
r("""    males per treatment, 150 in all (Figure 8 and Figure S3.2 legends). A claim""","""    males per treatment, 150 in all (Figure 8 and Figure S3.2 legends). The male panels of Figures S3.1
    and S3.2 look the same, as if the 50 males per group of the equal scenario were used again, which
    supports U2. A claim""")
r("""# simulation exercise, so none was read. Of""","""# simulation exercise, so none was read. Figures S3.1 and S3.2 draw the "true mean" at about 657 min for
# treated females and 678 min for control males, where the Methods state 645 and 665; the criteria
# follow the Methods. Of""")
r("# seen. Figures S2.2 and S3.2 were seen","# seen. Figures S2.2, S3.1 and S3.2 were seen")
open(p,'w').write(s)
E
python tools/claims_check.py claims/mannino-2024.yaml paper/*.txt; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mannino-2024.yaml`. The checker passes with 0 problems, and nothing is committed.

**Text read**
- I read the version of record (Europe PMC, PMC11480430, flattened XML): main text, Methods, Table 1 and legends.
- I also read Supplementary Information S1 (power analysis and its R script), S2 (piezo validation) and S3 (simulated distributions).
- The paper links no code for the mixed models or the simulation. The S1 script is the only code.
- Of the dataset, I saw only the Dryad landing metadata, including its title and abstract.

**Claims: 32**

| Field | Claims |
|---|---|
| Quote | 31 (one is `inferred`: Table S2.1) |
| Statistics | 19 |
| Expected values | 8 |
| Criterion | 32 |

Seven claims are marked `with_inputs`: the power analysis, the five simulation claims and the comparison with published EEG values. The paper reports p-values as ranges over hours, so I recorded the bound nearest 0.05 and gave the range beside it.

**Details the paper leaves open, with the readings named**
- **Spline knots:** interior knots, or `df` of 3 and 5.
- **Percentages of exactly 0 or 1 in Beta models:** moved inside the interval, or dropped.
- **Negative-binomial form:** nbinom2 or nbinom1.
- **Tukey family:** the two sexes, or the four sex-by-day means.
- **Contrast coding for the Table 1 coefficients:** treatment or sum-to-zero.
- **Divisor of the effect size d:** the model's sigma through emmeans, or the pooled SD.
- **Days behind Table S2.1:** both days, day 1 or day 2.
- **"Greatest during the dark period":** absolute difference, relative difference, or number of significant hours.
- **Simulation:** one dataset or many, and contrasts adjusted or not.
- **Meaning of "bias":** percent, or minutes printed as percent. The stated true means favour minutes.
- **Interval step for Figure S2.2:** 5 min or separate hours.

**Margins that are not the paper's**
- The hour-by-hour pattern counts as reproduced when 90% of the hours match.
- "Similar to EEG" uses the published range widened by 10%. By that rule the paper's own printed male means meet only four of six ranges. The criterion says so.

**Inconsistencies in the paper, noted in the file**
- ZT 17 is listed as both different and similar for REM-like bouts. Both readings are named.
- The unequal simulation has 200 mice in the Methods but 150 in the legends. Both readings are named.
- The "true means" drawn in Figures S3.1 and S3.2 differ from the Methods for two groups. The criteria follow the Methods.
- The Figure 6 text and legend swap panels B and C.

**Missing**
- No PDF was supplied, so I did not see main Figures 1 to 8. No claim depends on a value readable only there.
- The paper names no deposit for the EEG/EMG validation recordings, which two claims need (Table S2.2 and Figure S2.2).
- The simulation seed and number of simulated datasets are not given.

## End of run

17 turns, 5 minutes, $1.70 at API prices, result: success.
